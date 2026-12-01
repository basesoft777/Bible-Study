#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bdb_sefaria_csere.py — F0.81 B (N252, L8-D2; DT995 elve): a BDB-ből kiesett arab, etióp és szír szavak visszaállítása
a Sefaria „BDB Dictionary" szövegéből, SZIGORÚAN illesztett helyeken.

Forrás: `konkordancia/BDB_rokon_irasok.tsv` (a `eszkozok/visszhang/bdb_rokon.py` gyorsítótára: Sefaria `/api/words`,
BDB 1906, közkincs; licenc és proveniencia: `adat/kulso/LICENC.md`). A `[…]` (L8-D1 jelölő) csak akkor cserélődik a
Sefaria-tokenre, ha MINDEN alábbi feltétel gépileg teljesül (a Sefaria-szöveg OCR-hibahatárú, ezért semmi találgatás):
  1. a jelölő arab / etióp / szír nyelvnév után áll közvetlenül (`bdb_rokon_kieses.en_helyek`, mód `jelolt`);
  2. a jelölő után (írásjel/szóköz közbeiktatásával) legalább 12 latin betű/számjegy áll a szövegben, és a Sefaria-token
     után ugyanaz a latin betű/számjegy sorozat áll (kisbetűs váz; a héber és más írású szavak, írásjelek kimaradnak);
  3. a Sefaria-token az azonos nyelvű, a szócikk Strongjához kötött sorok közül EGYETLEN, a jelölőt követő szöveggel
     egyező kontextusú token; előtte közvetlenül latin szó/rövidítés áll (nyelvnév), utána a latin szövegig csak
     írásjel és szóköz (nincs másik rokon írású szó: a jelölő több szót is helyettesíthet, azokat nem emeljük be);
  4. a token minden betűje a nyelv írásrendszerébe esik (Unicode-blokk), legalább 2 betű (kombináló jelek nem számítnak);
  5. a token a szócikk más jelölőjéhez nem illeszkedik (kétszeres igény → egyik sem cserélődik).
Ami nem felel meg, `[…]` marad.

Futtatás: python eszkozok/bdb_sefaria_csere.py [--strong H4116 …]   (száraz mérés; az írást a `bdb_rokon_kieses.py --ir --sefaria` végzi)
I/O: split('\\t') (csv modul nélkül).
"""
import collections
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bdb_rokon_kieses as R  # noqa: E402

TABLA = os.path.join(R.GYOKER, 'konkordancia', 'BDB_rokon_irasok.tsv')
HOSSZ = 12          # a jelölő utáni latin váz legkisebb hossza az illesztéshez
KOZ = re.compile(r'^[\s,;:.()\[\]\-—]*')
FOLYTAT = re.compile(r'[A-Za-z0-9]')
# Kivétellista (DT-F081h, az integrátor döntése a szerkesztő felhatalmazásával, 2026-12-01): a kiadott HAMART-001 lap a két
# szócikk magyar BDB-fejét idézi „arab […]” alakban; a lap tartalma új kiadás (C5) nélkül nem változhat (E28), ezért a két
# szócikk `[…]` helyei nem cserélődnek. Feloldás: a HAMART-001 következő kiadásakor (218c; N-F081h).
KIVETEL = {
    'H0127': 'a HAMART-001 kiadott lap „A szócikk feje” (arab […], bőr; arab […] bekenni)',
    'H7843': 'a HAMART-001 kiadott lap idézi a magyar BDB-fejet (arab […])',
}


def szkel(s):
    """Kisbetűs latin váz: csak az ASCII betűk és számjegyek (a héber, arab…, írásjelek, szóköz kiesik)."""
    return ''.join(c.lower() for c in s if c < '\x80' and c.isalnum())


def betuk(tok):
    return [c for c in tok if unicodedata.category(c) not in ('Mn', 'Me')]


def irasba_esik(tok, nyelv):
    b = betuk(tok)
    return len(b) >= 2 and all(R.iras(c) == nyelv for c in b)


def sefaria_sorok(tabla=TABLA):
    """{strong: [(nyelv, token, kontextus)]}"""
    ki = collections.defaultdict(list)
    if not os.path.exists(tabla):
        return ki
    fej = None
    with open(tabla, encoding='utf-8', newline='') as f:
        for l in f.read().split('\n'):
            if not l or l.startswith('#'):
                continue
            p = l.split('\t')
            if fej is None:
                fej = p
                continue
            ki[p[0]].append((p[2], p[3], p[4]))
    return ki


def jelolt_helyek(t):
    """[(jelölő_kezdete, jelölő_vége, nyelv)]: arab/etióp/szír nyelvnév utáni ' […]' (sorrendben)."""
    ki = []
    for s, e, ny, mod in R.en_helyek(t):
        if mod == 'jelolt' and ny in ('arab', 'etióp', 'szír'):
            ki.append((e + 1, e + 1 + len(R.JELOLO), ny))
    return ki


def _illeszkedo(t, ve, ny, sorok):
    """A `ve` (jelölő vége) utáni szöveghez illeszkedő Sefaria-tokenek halmaza."""
    utana = t[ve:]
    gap = KOZ.match(utana).end()
    if not FOLYTAT.match(utana[gap:gap + 1]):
        return set()          # a jelölő után nem latin szöveg áll (héber szó, jelölő, szövegvég): nincs horgony
    van = szkel(utana[:400])
    if len(van) < HOSSZ:
        return set()
    horgony = van[:HOSSZ]
    talalat = set()
    for ny2, tok, ktx in sorok:
        if ny2 != ny or not irasba_esik(tok, ny):
            continue
        i = ktx.find(tok)
        while i >= 0:
            elotte = ktx[:i].rstrip()
            mogotte = ktx[i + len(tok):]
            g = KOZ.match(mogotte).end()
            if (elotte and re.search(r'[A-Za-z.]$', elotte) and FOLYTAT.match(mogotte[g:g + 1] or ' ')
                    and szkel(mogotte)[:HOSSZ] == horgony):
                talalat.add(tok)
            i = ktx.find(tok, i + 1)
    return talalat


def csere(strong, t, sorok):
    """(új szöveg, [(jelölő_kezdete, token)], statisztika). Csak az egyértelmű helyek cserélődnek."""
    helyek = jelolt_helyek(t)
    stat = collections.Counter()
    stat['jelolt_hely'] = len(helyek)
    if strong in KIVETEL:
        stat['kivetel'] += len(helyek)
        return t, [], stat
    if not helyek or not sorok:
        stat['nincs_sefaria'] += len(helyek)
        return t, [], stat
    igeny = []
    for hs, he, ny in helyek:
        c = _illeszkedo(t, he, ny, sorok)
        igeny.append(next(iter(c)) if len(c) == 1 else None)
        stat['tobbertelmu' if len(c) > 1 else ('nincs_illeszkedes' if not c else 'illeszkedik')] += 1
    szam = collections.Counter(x for x in igeny if x)
    ki, csereld = [], []
    for (hs, he, ny), tok in zip(helyek, igeny):
        if tok and szam[tok] == 1:
            ki.append((hs, he, tok))
            csereld.append((hs, tok))
        elif tok:
            stat['ketszeres_igeny'] += 1
    uj = t
    for hs, he, tok in reversed(ki):
        uj = uj[:hs] + tok + uj[he:]
    stat['cserelve'] = len(ki)
    return uj, csereld, stat


def meres(strongok=None):
    sorok = sefaria_sorok()
    ossz = collections.Counter()
    jelolo_ossz = 0
    for s in R.tsv_sorok()[1:]:
        if not s:
            continue
        p = s.split('\t')
        jelolo_ossz += p[2].count(R.JELOLO)
        if strongok and p[0] not in strongok:
            continue
        uj, _c, st = csere(p[0], p[2], sorok.get(p[0], []))
        ossz.update(st)
    return ossz, jelolo_ossz


if __name__ == '__main__':
    st = [R.strong_pad(a) for a in sys.argv[1:] if a != '--strong']
    o, j = meres(set(st) or None)
    print('jelölő (mind) %d; arab/etióp/szír jelölt hely %d; cserélve %d; %s' % (j, o['jelolt_hely'], o['cserelve'], dict(o)))
