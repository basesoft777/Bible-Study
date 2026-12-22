#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""itelet.py -- F241 KI22.1: az ítélet- és a tételtáblák ellenőrzése (`adatmero.py --itelet|--tetelek <mappa>`).

A mappa minden `*.tsv` fájlja egy tábla; `#` kezdetű és üres sor kimarad, az első maradó sor a fejléc. Üres vagy
hiányzó mappa, ill. adatsor nélküli ellenőrzés: bukás. A `forras_fajl`, `tanu_fajl`, `fajl` útvonal a `--gyoker`-hez
relatív.

`tanu_hely` formái: `sor:<n>` (a fájl n. sora); `a|b` (a sor minden elem szerepel mezőként); egyébként a sor valamely
mezője pontosan ez. A tanú csak szerkesztett adat lehet (`TANU_FAJLOK`), a szkennelt
és a saját, származtatott szöveg nem. Egy sor azonosítója az `ok_id` és a `kulcs` együtt; a `kez` szóköz és kis-nagybetű
nélkül számít.
"""
import collections
import glob
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITELET_FEJLEC = ['kulcs', 'ok_id', 'forras_fajl', 'forras_alak', 'itelet', 'javaslat', 'tanu_fajl', 'tanu_hely',
                 'tanu_szoveg', 'megnezett_tanuk', 'kez', 'modell', 'proveniencia']
TETEL_FEJLEC = ['tetel', 'cikk', 'strong', 'fajta', 'allapot', 'fajl', 'kulcs', 'bizonyitek', 'proveniencia']
ITELETEK = ('hiba', 'nem_hiba', 'nyitott')
FAJTAK = ('adat', 'generator', 'proza')
TETEL_ALLAPOT = ('kesz', 'nyitott')
# A szerkesztett adatok (terv, 3.2 lista 3. pont); más fájl nem tanú.
TANU_FAJLOK = re.compile(r'^konkordancia/(?:TAHOT_kivonat|TAGNT_kivonat|TAGNT_valtozatok|SBLGNT_apparatus|Macula_gorog|'
                         r'Macula_heber_\w+|LXX_OS/[^/]+|LSJ_teljes|TBESH|TBESG|Karoli_1908|Karoli_KH_MEK|'
                         r'Karoli_versmegfeleltetes)\.(?:tsv|txt)$')
MIN_IDEZET = 2      # a szóköz nélkül számolt legrövidebb elfogadott idézet


class Fajlok:
    """Fájlonként egyszer olvasott sorok, mezőkre bontva."""

    def __init__(self, gyoker):
        self.gyoker = gyoker
        self._c = {}

    def sorok(self, rel):
        if rel not in self._c:
            ut = os.path.join(self.gyoker, *rel.replace('\\', '/').split('/'))
            if not os.path.isfile(ut):
                self._c[rel] = None
            else:
                with open(ut, encoding='utf-8-sig') as f:
                    self._c[rel] = [x.rstrip('\r\n') for x in f]
        return self._c[rel]


def _strong_rx(kulcs):
    m = re.search(r'\b([GH])(\d{1,4})(?!\d)', kulcs)
    if not m:
        return None
    b, n = m.group(1), int(m.group(2))
    return re.compile(r'(?<![\w])%s0*%d[A-Z]?(?![\d])' % (b, n))


def _hely_sorai(sorok, hely):
    if re.match(r'^sor:\d+$', hely):
        n = int(hely[4:])
        return [sorok[n - 1]] if 0 < n <= len(sorok) else []
    elemek = hely.split('|')
    if len(elemek) > 1:
        return [s for s in sorok if all(e in s.split('\t') for e in elemek)]
    return [s for s in sorok if hely in s.split('\t')]


def tanu_e(rel):
    return bool(TANU_FAJLOK.match(rel.replace('\\', '/')))


def _rovid(s):
    return len(re.sub(r'\s', '', s)) < MIN_IDEZET


def _okok():
    import adatmero      # itt, mert az adatmero is importálja ezt a modult
    return set(adatmero.MINDEN_OK)


def _tablak(mappa, fejlec):
    """([(fájlnév, sorszám, dict)], [hibák]) a mappa tábláiból."""
    hibak, sorok = [], []
    if not os.path.isdir(mappa):
        return [], ['a mappa hiányzik: %s' % mappa]
    utak = sorted(glob.glob(os.path.join(mappa, '*.tsv')))
    if not utak:
        return [], ['a mappában nincs *.tsv: %s' % mappa]
    for ut in utak:
        nev = os.path.basename(ut)
        with open(ut, encoding='utf-8-sig') as f:
            s = [(i, x.rstrip('\r\n')) for i, x in enumerate(f, 1) if x.strip() and not x.startswith('#')]
        if not s:
            hibak.append('%s: üres' % nev)
            continue
        fej = s[0][1].split('\t')
        if fej != fejlec:
            hibak.append('%s: a fejléc nem %s' % (nev, '\t'.join(fejlec)))
            continue
        for i, x in s[1:]:
            m = x.split('\t')
            if len(m) != len(fejlec):
                hibak.append('%s:%d: %d mező (kell %d)' % (nev, i, len(m), len(fejlec)))
                continue
            sorok.append((nev, i, dict(zip(fejlec, m))))
        if len(s) == 1:
            hibak.append('%s: csak fejléc, nincs adatsor' % nev)
    if not sorok and not hibak:
        hibak.append('nincs adatsor')
    return sorok, hibak


def _jelent(nev, hibak, extra):
    for h in hibak:
        print('  HIBA: ' + h)
    for e in extra:
        print(e)
    print('%s: %d hiba' % (nev, len(hibak)))
    return 1 if hibak else 0


def ellenoriz_itelet(mappa, gyoker):
    sorok, hibak = _tablak(mappa, ITELET_FEJLEC)
    fajlok = Fajlok(gyoker)
    latott, csoport, okok = set(), collections.defaultdict(list), _okok()
    for nev, i, r in sorok:
        hol = '%s:%d (%s)' % (nev, i, r['kulcs'])

        def hiba(u):
            hibak.append('%s: %s' % (hol, u))

        for m in ('kulcs', 'ok_id', 'kez', 'modell', 'proveniencia', 'forras_fajl', 'forras_alak'):
            if not r[m].strip():
                hiba('üres %s' % m)
        if r['itelet'] not in ITELETEK:
            hiba('ismeretlen ítélet %r' % r['itelet'])
        if r['ok_id'] not in okok:
            hiba('ismeretlen ok_id %r' % r['ok_id'])
        r['kez'] = r['kez'].strip().lower()
        azon = (r['ok_id'], r['kulcs'].strip())
        if azon + (r['kez'],) in latott:
            hiba('ismétlődő (ok_id, kulcs, kez)')
        latott.add(azon + (r['kez'],))
        csoport[azon].append(r)
        fs = fajlok.sorok(r['forras_fajl']) if r['forras_fajl'] else None
        rx = _strong_rx(r['kulcs'])
        if r['forras_fajl'] and fs is None:
            hiba('a forras_fajl nem létezik: %s' % r['forras_fajl'])
        elif fs is not None and r['forras_alak']:
            if rx is None:
                hiba('a kulcsban nincs Strong-szám')
            elif not any(r['forras_alak'] in s for s in fs if any(rx.fullmatch(c) for c in s.split('\t'))):
                hiba('a forras_alak nem áll a forras_fajl-ban a kulcs Strongjának sorában')
        if r['itelet'] == 'hiba':
            if not r['javaslat'].strip():
                hiba('hiba ítélethez javaslat kell')
            elif r['javaslat'].strip() == r['forras_alak'].strip():
                hiba('a javaslat azonos a hibás alakkal')
            if not (r['tanu_fajl'] and r['tanu_hely'] and r['tanu_szoveg']):
                hiba('hiba ítélethez tanú kell (tanu_fajl, tanu_hely, tanu_szoveg)')
        if r['itelet'] == 'nyitott' and not r['megnezett_tanuk'].strip():
            hiba('nyitott ítélethez megnezett_tanuk kell')
        if r['tanu_fajl'] or r['tanu_hely'] or r['tanu_szoveg']:
            if r['tanu_fajl'] and not tanu_e(r['tanu_fajl']):
                hiba('a tanú nem szerkesztett adat (TANU_FAJLOK): %s' % r['tanu_fajl'])
            if r['tanu_szoveg'] and _rovid(r['tanu_szoveg']):
                hiba('a tanu_szoveg üres vagy túl rövid')
            ts = fajlok.sorok(r['tanu_fajl']) if r['tanu_fajl'] else None
            if ts is None:
                hiba('a tanu_fajl nem létezik vagy üres: %r' % r['tanu_fajl'])
            elif not r['tanu_szoveg'] or not any(r['tanu_szoveg'] in s for s in _hely_sorai(ts, r['tanu_hely'])):
                hiba('a tanu_szoveg nem áll a tanu_fajl tanu_hely sorában')
    ketszer, beirhato, ellent = 0, 0, 0
    for kulcs, l in csoport.items():
        if len({x['kez'] for x in l}) >= 2:
            if len({(x['itelet'], x['javaslat']) for x in l}) == 1:
                ketszer += 1
                beirhato += l[0]['itelet'] == 'hiba'
            else:
                ellent += 1
    return _jelent('itelet', hibak, ['sorok: %d; kulcsok: %d; kétszer igazolt: %d; ellentmondó: %d; két kézzel igazolt hiba (beírható): %d' % (
        len(sorok), len(csoport), ketszer, ellent, beirhato)])


def ellenoriz_tetelek(mappa, gyoker):
    sorok, hibak = _tablak(mappa, TETEL_FEJLEC)
    fajlok = Fajlok(gyoker)
    latott = set()
    for nev, i, r in sorok:
        hol = '%s:%d (%s)' % (nev, i, r['tetel'])

        def hiba(u):
            hibak.append('%s: %s' % (hol, u))

        for m in ('tetel', 'cikk', 'strong', 'fajl', 'kulcs', 'bizonyitek', 'proveniencia'):
            if not r[m].strip():
                hiba('üres %s' % m)
        if r['strong'].strip() and r['strong'] != '-' and not re.match(r'^[GH]\d{4}[A-Z]?$', r['strong']):
            hiba('hibás strong %r (G/H + 4 jegy, vagy „-”, ha a tétel nem szóhoz kötött)' % r['strong'])
        if r['bizonyitek'].strip() and _rovid(r['bizonyitek']):
            hiba('a bizonyitek túl rövid')
        if r['fajta'] not in FAJTAK:
            hiba('ismeretlen fajta %r' % r['fajta'])
        if r['allapot'] not in TETEL_ALLAPOT:
            hiba('ismeretlen állapot %r' % r['allapot'])
        if r['tetel'] in latott:
            hiba('ismétlődő tétel')
        latott.add(r['tetel'])
        fs = fajlok.sorok(r['fajl']) if r['fajl'] else None
        if fs is None:
            hiba('a fajl nem létezik: %r' % r['fajl'])
        else:
            hol_all = [n for n, s in enumerate(fs) if r['kulcs'] in s]
            if r['kulcs'].strip() and not hol_all:
                hiba('a kulcs nem áll a fajl-ban')
            elif not any(r['bizonyitek'] in fs[n] for n in hol_all):
                hiba('a bizonyitek nem áll a fajl kulcs szerinti sorában')
    kesz = sum(1 for _n, _i, r in sorok if r['allapot'] == 'kesz')
    return _jelent('tetelek', hibak, ['tételek: %d; kész: %d; nyitott: %d' % (len(sorok), kesz, len(sorok) - kesz)])
