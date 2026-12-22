#!/usr/bin/env python
"""teszt_tanu.py — a kéttanús lista (KI22.9) ellenőrzője.

(1) A tiszta függvények mintaadaton (ítélet, rendek, átrendezés, szóhatáros Biblia-próba, hash-összevetés).
(2) A committolt kimeneten: minden `beirhato=igen` sor mindkét tanúja `igazol`, az egyik szerkesztett; a többi sor nem `igen`.
(3) Az archívum két hash-listája egyezik.
(4) Ha a repón kívüli archívum elérhető (`PARDES_TANU_BDB` vagy D:\\pardes_tanu), a Sefaria-idézetek a megnevezett fájlban
megtalálhatók, és a helyi fájlok hash-e a listával egyezik (mintán). Ha nem elérhető, ezt kiírja, és nem bukik.

Futtatás a repó gyökeréből: python eszkozok/tanu/teszt_tanu.py
"""
import collections
import hashlib
import json
import os
import random
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tanu as T  # noqa: E402

HIBAK = []


def all_(felt, uzenet):
    if not felt:
        HIBAK.append(uzenet)


def teszt_fuggvenyek():
    # igehely-ítélet
    all_(T.igehely_itel({'A'}, 'A', 'B', True, False)[2] == 'ket_tanu', 'két tanú')
    all_(T.igehely_itel({'A'}, 'A', 'B', False, False) == ('igazol', 'nem_dont', 'vegyes'), 'egy tanú: vegyes')
    all_(T.igehely_itel({'B'}, 'A', 'B', False, True)[2] == 'gyanus_magyar', 'gyanús magyar')
    all_(T.igehely_itel({'B'}, 'A', 'B', True, False)[2] == 'ellentmondo', 'ellentmondó')
    all_(T.igehely_itel({'A', 'B'}, 'A', 'B', True, False)[0] == 'nem_dont', 'mindkettőt idézi: nem dönt')
    all_(T.igehely_itel({'A'}, 'A', 'B', True, True)[1] == 'nem_dont', 'a szó mindkét versben: nem dönt')

    # jelölt-szavak
    all_(T.jelolt_szavak('אָב, בֵּן') is None, 'belső írásjel kizárva')
    all_([s[0] for s in T.jelolt_szavak('אָב־בֵּן,')] == ['אב', 'בנ'], 'maqqéf és záró írásjel')

    # rendek és átrendezés
    sz = T.jelolt_szavak('עַם מְרִי')
    f = [('a.json', [(T.vaz(w), w, i, j, 'מְרִי־עַם') for w, i, j in (('מְרִי', 0, 5), ('עַם', 6, 9))])]
    r = T.rendek(sz, f)
    all_(list(r) == [(T.vaz('מרי'), T.vaz('עם'))], 'tanú-rend')
    all_(T.atrendez(sz, list(r)[0]) == 'מְרִי עַם', 'átrendezés az eredeti szavakkal')
    g = T.jelolt_szavak('׳ז זֶרַע')
    all_(T.atrendez(g, (T.vaz('זרע'), T.vaz('ז')), ['זרע', 'ז׳']) == 'זֶרַע ז׳', 'a rövidítésjel a szó végére')

    # szórend-ítélet
    all_(T.szorend_itel(('a', 'b'), {('b', 'a'): 1}, None, ('v', 'x')) == ('mas_rend', 'igazol'), 'igazol')
    all_(T.szorend_itel(('a', 'b'), {('b', 'a'): 1}, None, ('v', 'x'), 2, ('v', 'y'))[1] == 'nem_dont', 'laza mai tiltja')
    all_(T.szorend_itel(('a', 'b'), {('b', 'a'): 1}, ('v', 'x'), None)[1] == 'cafol', 'cáfol')
    all_(T.szorend_itel(('a', 'b'), {('b', 'a'): 1}, None, ('v', 'x'), 1)[1] == 'nem_dont', 'egy teljes szó nem elég')
    all_(T.szorend_itel(('a', 'b'), {('a', 'b'): 1, ('b', 'a'): 2}, None, None)[0] == 'kettos', 'kettős')

    # szóhatáros Biblia-próba: a szóhatáron átnyúló betűegyezés nem találat
    b = T.Sorrend([('r1', 'X 1:1', 'צָ'), ('r1', 'X 1:1', 'רִי'), ('r2', 'X 1:1', 'יוֹם'), ('r3', 'X 1:1', 'הַ'),
                   ('r3', 'X 1:1', 'אָב')])
    all_(b.talal(T.jelolt_szavak('צָרִי יוֹם')) is not None, 'egymás utáni szavak')
    all_(b.talal(T.jelolt_szavak('רִייוֹם אָב')) is None, 'szóhatáron átnyúló nem talál')
    all_(b.talal(T.jelolt_szavak('יוֹם אָב')) is not None, 'prefixum leválasztva is illik')

    # hash
    x = {'a': (1, 'h'), 'b': (1, 'h')}
    all_(T.hash_kulonbseg(x, {'a': (1, 'g'), 'c': (1, 'h')}) == (['b'], ['c'], ['a']), 'hash-különbség')


def _olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return T.tsv_szoveg(f.read())


def _tanuk(s):
    return [t.split('::', 3) for t in s.split(' ;; ')]


def teszt_kimenet():
    osztalyok = {}
    for nev in ('igehely', 'szorend'):
        ut = os.path.join(T.MERES, nev + '.tsv')
        if not os.path.exists(ut):
            HIBAK.append('hiányzik: ' + ut)
            continue
        sorok = _olvas(ut)
        all_(sorok, nev + ': üres')
        for i, s in enumerate(sorok):
            t = _tanuk(s['tanuk'])
            igazol = {x[0] for x in t if x[2] == 'igazol'}
            ketto = 'SEFARIA_BDB' in igazol and bool(igazol & {'TAHOT', 'MACULA_HEBER'}) and not any(x[2] == 'cafol' for x in t)
            if s['beirhato'] == 'igen':
                all_(ketto, '%s %d. sor: beírható két tanú nélkül' % (nev, i + 1))
                all_(all(x[3] not in ('', '-') for x in t), '%s %d. sor: idézet nélkül' % (nev, i + 1))
            else:
                all_(not ketto, '%s %d. sor: két tanú, mégsem beírható' % (nev, i + 1))
        osztalyok[nev] = sorok
    return osztalyok


def teszt_archivum():
    ut_h = os.path.join(T.ARCH_KI, 'hash_helyi.tsv')
    ut_v = os.path.join(T.ARCH_KI, 'hash_vps.tsv')
    if not (os.path.exists(ut_h) and os.path.exists(ut_v)):
        HIBAK.append('hiányzik a hash-lista')
        return {}
    h, v = T.hash_olvas(ut_h), T.hash_olvas(ut_v)
    all_(h and T.hash_kulonbseg(h, v) == ([], [], []), 'a két archívum hash-listája eltér')
    return h


def teszt_forras(osztalyok, hashek):
    if not os.path.isdir(T.CACHE):
        print('megjegyzés: az archívum nem elérhető (%s), a forrás-ellenőrzés kimarad' % T.CACHE)
        return
    sorok = [s for r in osztalyok.values() for s in r if s['beirhato'] == 'igen']
    random.seed(9)
    nfc = lambda t: re.sub(r'\s+', '', unicodedata.normalize('NFC', t))
    hibas = 0
    gyors = {}
    for s in sorok:
        nev, hely, _i, idezet = next(x for x in _tanuk(s['tanuk']) if x[0] == 'SEFARIA_BDB')
        all_(len(nfc(idezet)) >= 2, 'egybetűs idézet: ' + s['strong'])
        if hely not in gyors:
            with open(os.path.join(T.CACHE, hely), encoding='utf-8') as f:
                gyors[hely] = nfc(''.join(T.CIMKE_RX.sub('', x) for x in T._szovegek(json.load(f))))
        szoveg = gyors[hely]
        hibas += nfc(idezet) not in szoveg
    all_(not hibas, '%d Sefaria-idézet nem található a megnevezett fájlban (%d beírható sorból)' % (hibas, len(sorok)))
    gyoker = os.path.dirname(os.path.dirname(T.CACHE))
    for u in random.sample(sorted(hashek), min(60, len(hashek))):
        ut = os.path.join(gyoker, u)
        if os.path.exists(ut):
            with open(ut, 'rb') as f:
                all_(hashlib.sha256(f.read()).hexdigest() == hashek[u][1], 'az archívum fájlja változott: ' + u)


def main():
    teszt_fuggvenyek()
    osztalyok = teszt_kimenet()
    hashek = teszt_archivum()
    teszt_forras(osztalyok, hashek)
    for nev, r in osztalyok.items():
        print(nev, len(r), 'sor, beírható', collections.Counter(s['beirhato'] for s in r)['igen'])
    print('archívum: %d fájl, két gépen egyező' % len(hashek))
    for h in HIBAK[:30]:
        print('HIBA:', h)
    print('OK' if not HIBAK else '%d hiba' % len(HIBAK))
    return 1 if HIBAK else 0


if __name__ == '__main__':
    sys.exit(main())
