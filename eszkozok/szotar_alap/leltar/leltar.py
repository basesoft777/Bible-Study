#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Elemleltár a szótári szövegcellákhoz (F241-KU28.1).

A konfigurációban megadott TSV-táblák szövegcelláit hézag és átfedés nélkül elemekre bontja, és SQLite-leltárt épít
belőlük. Adattáblát nem ír; a leltár minden futáskor újraépül (a meglévő kimeneti fájlt felülírja).

    python eszkozok/szotar_alap/leltar/leltar.py --gyoker <mappa> --kimenet <db> [--konfig <json>]

A bemenet `<mappa>/adat/<tábla>`. Táblák:
    elem(cim, reteg, strong, sorszam, elemszam, tipus, kezdet, hossz, szoveg, hiv_sorszam)
    kotetlen(reteg, strong, sorszam, poz, nyers, ok)   -- a cellához nem köthető hivatkozások, név szerint
    kihagyott(reteg, strong, sorszam, kezdet, szoveg, ok)   -- a cellák `fejezet:vers` alakú számai, amelyekből nem lett elem
    reteg(reteg, szoveg_tabla, szoveg_oszlop, hivatkozas_tabla)

Az elem címe `<reteg>/<strong>/<sorszam>/<elemszam>`: a réteg a táblát és a mezőt jelöli, a (strong, sorszam) a cellát,
az elemszam a cellán belüli sorszámot (1-től). Változatlan cellaszöveg és hivatkozássor mellett a cím újraépítéskor azonos.
`kezdet` a cella kódpont-indexe; a szöveg nincs normalizálva.

A `kihagyott` tábla `sorszam` mezője a cella sorszáma (a `kotetlen` tábláé a hivatkozásé); a szám a `sima` elemben marad. Okok:
`nincs_ilyen_hivatkozas` (a szócikk hivatkozásai között ez a szám nincs), `tobb_elofordulas` (többször áll, mint ahány
hivatkozás van rá), `sorrendutkozes` (maradt kötetlen hivatkozás is ugyanerre a számra), `nem_jelolt_alak` (lánc, pl. `1:2:3`,
vagy háromnál több jegy).

Elemtípusok:
    heber       a U+0590-05F2, U+05F4-05FF, U+FB1D-FB4F karakterek leghosszabb sora (maqaf, szof paszuk, pontozás benne)
    gorog       a U+0370-03FF, U+1F00-1FFF karakterek leghosszabb sora
    jel         egy U+05F3 (geres), illetve a `[...]` kiesésjel (U+2026 zárójelben)
    hivatkozas  igehely-hivatkozás számrésze (`44:19` vagy puszta versszám); a könyvnév sima szöveg
    sima        minden más

Hivatkozáskötés: a hivatkozástábla `poz` mezője a teljes angol szócikkbeli (nem cellabeli) pozíció, ezért a cellabeli
helyet a `nyers` számrésze és a sorrend adja: szócikkenként a lehető legtöbb hivatkozás kötődik sorrendtartóan (leghosszabb
közös részsorozat) a cellák azonos kulcsú számjelöltjeihez. A kötés a helyet jelöli ki, a hivatkozás helyességét nem igazolja.
"""
import argparse
import collections
import io
import json
import os
import re
import sqlite3
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))

MINTAK = (
    ('heber', re.compile('[\u0590-\u05f2\u05f4-\u05ff\ufb1d-\ufb4f]+')),
    ('gorog', re.compile('[\u0370-\u03ff\u1f00-\u1fff]+')),
    ('jel', re.compile('\u05f3|\\[\u2026\\]')),
)
# A cella hivatkozásjelöltjei: 1. fejezet:vers; 2. vers-folytatás vessző után; 3-4. egyfejezetes könyv verse a könyvnév után.
JELOLT = re.compile(r'(?<!\d)(?<!\d:)(\d{1,3}:\d{1,3})(?!\d|:\d)'
                    r'|(?<=, )(\d{1,3})(?!\d|:\d)'
                    r'|(?<=[^\W\d_] )(\d{1,3})(?!\d|:\d)'
                    r'|(?<=[^\W\d_]\. )(\d{1,3})(?!\d|:\d)')
# Minden `fejezet:vers` alakú szám, a jelöltnek el nem fogadott alakok is: a `kihagyott` tábla ebből készül.
SZAMPAR = re.compile(r'(?<!\d)\d+(?::\d+)+')


def tsv_sorok(ut, oszlopok):
    """A `#` fejlécsorok utáni oszlopnév-sor alatti sorok, a kért oszlopok értékeivel (tuple)."""
    with io.open(ut, encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    if sorok and sorok[-1] == '':
        sorok.pop()
    i = 0
    while i < len(sorok) and sorok[i].startswith('#'):
        i += 1
    if i == len(sorok):
        raise ValueError('nincs oszlopnév-sor: %s' % ut)
    fej = sorok[i].split('\t')
    index = [fej.index(o) for o in oszlopok]
    for n, sor in enumerate(sorok[i + 1:], i + 2):
        mezok = sor.split('\t')
        if len(mezok) != len(fej):
            raise ValueError('%s %d. sor: %d mező a %d helyett' % (ut, n, len(mezok), len(fej)))
        yield tuple(mezok[j] for j in index)


def hivatkozas_kulcs(nyers):
    """A hivatkozástábla `nyers` mezőjéből: ('cv', '44:19') | ('f', '33') folytatás | ('e', '8') egyfejezetes könyv."""
    m = re.search(r'\d+:\d+$', nyers)
    if m:
        return ('cv', m.group(0))
    if nyers.startswith(','):
        return ('f', re.match(r',\s*(\d+)', nyers).group(1))
    return ('e', re.search(r'\d+$', nyers).group(0))


def jelolt_kulcs(m):
    if m.group(1):
        return ('cv', m.group(1))
    if m.group(2):
        return ('f', m.group(2))
    return ('e', m.group(3) or m.group(4))


def parosit(a, b):
    """A leghosszabb közös részsorozat (i, j) indexpárjai. Bitvektoros dinamikus programozás a fordított sorozatokon:
    a sorok[i] nulla bitjeinek száma az első j biten az első i és j elem közös részsorozatának hossza."""
    ar, br = a[::-1], b[::-1]
    helyek = collections.defaultdict(int)
    for j, x in enumerate(br):
        helyek[x] |= 1 << j
    tele = (1 << len(br)) - 1
    v = tele
    sorok = [v]
    for x in ar:
        u = v & helyek.get(x, 0)
        v = ((v + u) | (v - u)) & tele
        sorok.append(v)

    def hossz(i, j):
        return j - bin(sorok[i] & ((1 << j) - 1)).count('1')

    i, j, ki = len(a), len(b), []
    while i and j:
        if ar[i - 1] == br[j - 1] and hossz(i, j) == hossz(i - 1, j - 1) + 1:
            ki.append((len(a) - i, len(b) - j))
            i, j = i - 1, j - 1
        elif hossz(i - 1, j) >= hossz(i, j - 1):
            i -= 1
        else:
            j -= 1
    return ki


def bont(szoveg, hivatkozasok=()):
    """A cella elemei: (kezdet, szöveg, típus, hiv_sorszam); `hivatkozasok`: (kezdet, vég, hiv_sorszam) a kötött helyek."""
    jeloltek = [(m.start(), m.end(), tipus, None) for tipus, minta in MINTAK for m in minta.finditer(szoveg)]
    jeloltek += [(k, v, 'hivatkozas', h) for k, v, h in hivatkozasok]
    jeloltek.sort(key=lambda x: x[0])
    elemek, p = [], 0
    for k, v, tipus, h in jeloltek:
        if k < p:
            raise ValueError('átfedő elemek a %d. pozíción: %r' % (k, szoveg[max(0, k - 20):v + 20]))
        if k > p:
            elemek.append((p, szoveg[p:k], 'sima', None))
        elemek.append((k, szoveg[k:v], tipus, h))
        p = v
    if p < len(szoveg):
        elemek.append((p, szoveg[p:], 'sima', None))
    return elemek


def reteg_epit(gyoker, reteg):
    """Egy réteg `elem`, `kotetlen` és `kihagyott` sorai."""
    cellak = collections.defaultdict(list)
    for strong, sorszam, szoveg in tsv_sorok(os.path.join(gyoker, 'adat', reteg['szoveg_tabla']),
                                             reteg['cella_kulcs'] + [reteg['szoveg_oszlop']]):
        cellak[strong].append((int(sorszam), szoveg))
    hivatkozasok = collections.defaultdict(list)
    for strong, sorszam, poz, nyers in tsv_sorok(os.path.join(gyoker, 'adat', reteg['hivatkozas_tabla']),
                                                 reteg['hivatkozas_oszlopok']):
        hivatkozasok[strong].append((int(sorszam), int(poz), nyers))

    nev = reteg['nev']
    elemek, kotetlen, kihagyott = [], [], []
    for strong in sorted(set(cellak) | set(hivatkozasok)):
        cs = sorted(cellak.get(strong, []))
        if len(set(n for n, _ in cs)) != len(cs):
            raise ValueError('%s %s: ismétlődő cellakulcs' % (nev, strong))
        jeloltek = [(n, m.start(), m.end(), jelolt_kulcs(m)) for n, t in cs for m in JELOLT.finditer(t)]
        hs = sorted(hivatkozasok.get(strong, []))
        parok = parosit([hivatkozas_kulcs(x[2]) for x in hs], [x[3] for x in jeloltek])
        cellaban = collections.defaultdict(list)
        for i, j in parok:
            n, kezd, veg, _ = jeloltek[j]
            cellaban[n].append((kezd, veg, hs[i][0]))
        kotott = {i for i, _ in parok}
        for i, (sorszam, poz, nyers) in enumerate(hs):
            if i not in kotott:
                kotetlen.append((nev, strong, sorszam, poz, nyers, 'nem_illesztheto' if cs else 'nincs_szakasz'))
        jelolt_hely = {(n, k, v) for n, k, v, kulcs in jeloltek if kulcs[0] == 'cv'}
        van = {hivatkozas_kulcs(x[2]) for x in hs}
        maradt = {hivatkozas_kulcs(x[2]) for i, x in enumerate(hs) if i not in kotott}
        for n, szoveg in cs:
            foglalt = {(k, v) for k, v, _ in cellaban.get(n, ())}
            for m in SZAMPAR.finditer(szoveg):
                if m.span() in foglalt:
                    continue
                kulcs = ('cv', m.group(0))
                if (n,) + m.span() not in jelolt_hely:
                    ok = 'nem_jelolt_alak'
                elif kulcs in maradt:
                    ok = 'sorrendutkozes'
                else:
                    ok = 'tobb_elofordulas' if kulcs in van else 'nincs_ilyen_hivatkozas'
                kihagyott.append((nev, strong, n, m.start(), m.group(0), ok))
            for e, (kezd, resz, tipus, h) in enumerate(bont(szoveg, cellaban.get(n, ())), 1):
                elemek.append(('%s/%s/%d/%d' % (nev, strong, n, e), nev, strong, n, e, tipus, kezd, len(resz), resz, h))
    return elemek, kotetlen, kihagyott


def epit(gyoker, kimenet, konfig):
    with io.open(konfig, encoding='utf-8') as f:
        retegek = json.load(f)['retegek']
    ideiglenes = kimenet + '.epit'
    if os.path.exists(ideiglenes):
        os.remove(ideiglenes)
    db = sqlite3.connect(ideiglenes)
    try:
        db.execute('CREATE TABLE elem(cim TEXT PRIMARY KEY, reteg TEXT, strong TEXT, sorszam INTEGER, elemszam INTEGER, '
                   'tipus TEXT, kezdet INTEGER, hossz INTEGER, szoveg TEXT, hiv_sorszam INTEGER)')
        db.execute('CREATE TABLE kotetlen(reteg TEXT, strong TEXT, sorszam INTEGER, poz INTEGER, nyers TEXT, ok TEXT)')
        db.execute('CREATE TABLE kihagyott(reteg TEXT, strong TEXT, sorszam INTEGER, kezdet INTEGER, szoveg TEXT, ok TEXT)')
        db.execute('CREATE TABLE reteg(reteg TEXT PRIMARY KEY, szoveg_tabla TEXT, szoveg_oszlop TEXT, hivatkozas_tabla TEXT)')
        for reteg in retegek:
            elemek, kotetlen, kihagyott = reteg_epit(gyoker, reteg)
            db.executemany('INSERT INTO elem VALUES(?,?,?,?,?,?,?,?,?,?)', elemek)
            db.executemany('INSERT INTO kotetlen VALUES(?,?,?,?,?,?)', kotetlen)
            db.executemany('INSERT INTO kihagyott VALUES(?,?,?,?,?,?)', kihagyott)
            db.execute('INSERT INTO reteg VALUES(?,?,?,?)', (reteg['nev'], reteg['szoveg_tabla'], reteg['szoveg_oszlop'],
                                                             reteg['hivatkozas_tabla']))
            tipusok = collections.Counter(e[5] for e in elemek)
            okok = collections.Counter(k[5] for k in kihagyott)
            print('%s: %s; kötött %d, kötetlen %d, kihagyott fejezet:vers szám %d %s' % (
                reteg['nev'], dict(sorted(tipusok.items())), tipusok['hivatkozas'], len(kotetlen), len(kihagyott),
                dict(sorted(okok.items()))))
        db.commit()
    finally:
        db.close()
    os.replace(ideiglenes, kimenet)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Elemleltár építése a szótári cellákból.')
    ap.add_argument('--gyoker', required=True, help='a mappa, amelynek adat/ almappájában a táblák állnak')
    ap.add_argument('--kimenet', required=True, help='az SQLite-fájl (felülíródik)')
    ap.add_argument('--konfig', default=os.path.join(ITT, 'konfig.json'))
    a = ap.parse_args(argv)
    epit(a.gyoker, a.kimenet, a.konfig)
    return 0


if __name__ == '__main__':
    sys.exit(main())
