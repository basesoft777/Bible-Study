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
import subprocess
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
    all_(T.igehely_itel('igazol', True, False) == ('igazol', 'ket_tanu'), 'két tanú')
    all_(T.igehely_itel('igazol', False, False)[1] == 'vegyes', 'egy tanú: vegyes')
    all_(T.igehely_itel('cafol', False, True)[1] == 'gyanus_magyar', 'gyanús magyar')
    all_(T.igehely_itel('cafol', True, False)[1] == 'ellentmondo', 'ellentmondó')
    all_(T.igehely_itel('mas', True, False)[1] == 'mas_helyet_idez', 'harmadik hely')
    all_(T.igehely_itel('igazol', True, True)[1] == 'vegyes', 'a szó mindkét versben: a Biblia nem dönt')

    # a javítandó pont: a szomszédok nélkül az idézés nem tanú
    def link(vers, lathato=None, adat=None):
        t = T._vers_bont(vers)
        return ('a.json', [vers], adat or (t[1], t[2]), lathato or (t[1], t[2]), vers)

    mi = [(1, 1), (2, 2), (3, 3)]
    sor = [link('1Móz 1:1'), link('2Móz 2:5'), link('1Móz 3:3')]
    all_(T.sefaria_a_ponton(mi, [1], [sor], '2Móz 2:5', '1Móz 2:2')[::2] == ('igazol', '1/1'), 'a ponton az új')
    all_(T.sefaria_a_ponton(mi, [1], [[sor[0], link('1Móz 2:2'), sor[2]]], '2Móz 2:5', '1Móz 2:2')[0] == 'cafol', 'a ponton a régi')
    all_(T.sefaria_a_ponton(mi, [1], [[sor[0], link('1Móz 9:9'), sor[2]]], '2Móz 2:5', '1Móz 2:2')[0] == 'mas', 'harmadik')
    mas_pont = [link('5Móz 9:9'), link('2Móz 2:5'), link('5Móz 8:8')]
    all_(T.sefaria_a_ponton(mi, [1], [mas_pont], '2Móz 2:5', '1Móz 2:2')[0] == 'nem_dont', 'más ponton idézve: nem tanú')

    # jelölt-szavak
    all_(T.jelolt_szavak('אָב, בֵּן') is None, 'belső írásjel kizárva')
    all_([s[0] for s in T.jelolt_szavak('אָב־בֵּן,')] == ['אב', 'בנ'], 'maqqéf és záró írásjel')

    # rendek és átrendezés
    sz = T.jelolt_szavak('עַם מְרִי')
    f = [('a.json', [(T.vaz(w), w, i, j, 'מְרִי־עַם') for w, i, j in (('מְרִי', 0, 5), ('עַם', 6, 9))])]
    r = T.rendek(sz, f)
    rend = (T.vaz('מרי'), T.vaz('עם'))
    all_(list(r) == [rend], 'tanú-rend')
    all_(T.atrendez('עַם מְרִי,', rend, ['מְרִי', 'עַם']) == ('מְרִי עַם,', ''), 'átrendezés, záró írásjel marad')
    all_(T.atrendez('עַם־מְרִי', rend, ['מְרִי', 'עַם'])[1] == 'kotojel', 'elvesző maqqéf')
    g = (T.vaz('זרע'), T.vaz('ז'))
    all_(T.atrendez('׳ז זֶרַע', g, ['זרע', 'ז׳']) == ('זֶרַע ז׳', ''), 'a rövidítésjel a szó végére')
    all_(T.atrendez('׳ז זֶרַע', g, ['זרע', 'ז'])[1] == 'rovidites_jel', 'eltérő jelszám')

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
                all_(not ketto or s.get('akadaly') or s.get('osztaly') == 'kivetel',
                     '%s %d. sor: két tanú, ok nélkül nem beírható' % (nev, i + 1))
        osztalyok[nev] = sorok
    return osztalyok


def teszt_terv202(osztalyok):
    """A szorend_202.tsv (terv202.py) a mai szórendlistára vonatkozik: közös + új = beírható, közös + kiesett = 202."""
    ut = os.path.join(T.MERES, 'szorend_202.tsv')
    if not os.path.exists(ut):
        HIBAK.append('hiányzik: ' + ut)
        return
    mezok = ('strong', 'sorszam', 'bdb_id', 'szo_sorszam', 'elofordulas', 'mai_alak')
    sorok = _olvas(ut)
    halmaz = lambda *h: sorted(tuple(s[m] for m in mezok) for s in sorok if s['halmaz'] in h)
    beirhato = sorted(tuple(s[m] for m in mezok) for s in osztalyok.get('szorend', []) if s['beirhato'] == 'igen')
    all_(halmaz('kozos', 'uj') == beirhato, 'szorend_202: a közös + új nem a beírható lista')
    all_(len(halmaz('kozos', 'kiesett')) == 202, 'szorend_202: a közös + kiesett nem 202')


def teszt_archivum():
    ut_h = os.path.join(T.ARCH_KI, 'hash_helyi.tsv')
    ut_v = os.path.join(T.ARCH_KI, 'hash_vps.tsv')
    if not (os.path.exists(ut_h) and os.path.exists(ut_v)):
        HIBAK.append('hiányzik a hash-lista')
        return {}
    h, v = T.hash_olvas(ut_h), T.hash_olvas(ut_v)
    all_(h and T.hash_kulonbseg(h, v) == ([], [], []), 'a két archívum hash-listája eltér')
    return h


def teszt_probak(osztalyok):
    """Az ellenőr (2026-12-22) hibásnak talált sorai nem lehetnek beírhatók; a lista nem lehet üres."""
    with open(os.path.join(T.D, 'teves_proba.tsv'), encoding='utf-8', newline='') as f:
        probak = {(s['lista'], s['strong'], s['kulcs']) for s in T.tsv_szoveg(f.read())}
    all_(len(probak) >= 32, 'a regressziós próba hiányos')
    for nev, mezo in (('igehely', 'regi'), ('szorend', 'sorszam')):
        for s in osztalyok.get(nev, []):
            if s['beirhato'] == 'igen':
                all_((nev, s['strong'], s[mezo]) not in probak, '%s: ismert téves sor beírható: %s %s' % (nev, s['strong'], s[mezo]))


def teszt_forras(osztalyok, hashek):
    if not os.path.isdir(T.CACHE):
        print('megjegyzés: az archívum nem elérhető (%s), a forrás-ellenőrzés kimarad' % T.CACHE)
        return
    gyoker = os.path.dirname(os.path.dirname(T.CACHE))
    for u in random.sample(sorted(hashek), min(60, len(hashek))):
        ut = os.path.join(gyoker, u)
        if os.path.exists(ut):
            with open(ut, 'rb') as f:
                all_(hashlib.sha256(f.read()).hexdigest() == hashek[u][1], 'az archívum fájlja változott: ' + u)
    if subprocess.run(['git', 'cat-file', '-e', T.ALAP + '^{commit}'], cwd=T.REPO, capture_output=True).returncode:
        print('megjegyzés: az alap commit nincs meg (%s), az idézet-ellenőrzés kimarad' % T.ALAP[:9])
        return
    T.IDEZETTEL = True
    sef = T.sefaria_betolt()
    bib = T.Biblia()
    ujak = {'igehely': T.igehely(T.ALAP, bib=bib, sef=sef), 'szorend': T.szorend(T.ALAP, bib=bib, sef=sef)[0]}
    nfc = lambda t: re.sub(r'\s+', '', unicodedata.normalize('NFC', t))
    gyors = {}
    for nev, uj in ujak.items():
        regi = osztalyok.get(nev, [])
        all_(len(uj) == len(regi), nev + ': az újragenerált lista sorszáma eltér')
        for a, b in zip(uj, regi):
            ta, tb = _tanuk(a['tanuk']), _tanuk(b['tanuk'])
            fedve = [[x[0], x[1], x[2], T.idezet_lenyomat(x[3]) if x[0] == 'SEFARIA_BDB' and x[3] != '-' else x[3]] for x in ta]
            all_(fedve == tb and str(a['beirhato']) == b['beirhato'], '%s: a követett sor nem reprodukálható: %s' % (nev, b['strong']))
            if b['beirhato'] != 'igen':
                continue
            _n, hely, _i, idezet = next(x for x in ta if x[0] == 'SEFARIA_BDB')
            all_(len(nfc(idezet)) >= 2, 'egybetűs idézet: ' + b['strong'])
            if hely not in gyors:
                with open(os.path.join(T.CACHE, hely), encoding='utf-8') as f:
                    gyors[hely] = nfc(''.join(T.CIMKE_RX.sub('', x) for x in T._szovegek(json.load(f))))
            all_(nfc(idezet) in gyors[hely], '%s: az idézet nincs a megnevezett fájlban: %s' % (nev, b['strong']))


def main():
    teszt_fuggvenyek()
    osztalyok = teszt_kimenet()
    hashek = teszt_archivum()
    teszt_probak(osztalyok)
    teszt_terv202(osztalyok)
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
