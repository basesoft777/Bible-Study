#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_bdb_szabaly.py -- F241 KI22.16: a `bdb_szabaly.py` tesztje.

(a) mesterséges jó és rossz eset minden jelre és kizárásra; (b) a commitolt táblák valós sorain az ellenpróba (a 15
VALÓDI L12-hely és Zsolt 118:12, a három VERSHIV-hely, a H0374 `אושׁ` hiánya), a Sefaria-szöveg hiánya és a
cella_hash-ek; (c) Sefaria-archívum mellett az újragenerálás bájtra egyezik, nélküle 2-es kilépés és kiírt kihagyás.

Futtatás: python eszkozok/tanu/teszt_bdb_szabaly.py   (kilépés 0 = zöld)
"""
import os
import re
import subprocess
import sys
import tempfile
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
if ITT not in sys.path:
    sys.path.insert(0, ITT)

import bdb_szabaly as S  # noqa: E402

V = S.V
HIBAK = []
ESETEK = [0]


def allit(feltetel, nev):
    ESETEK[0] += 1
    if not feltetel:
        HIBAK.append(nev)
        print('  HIBA: ' + nev)


def nfc(s):
    return unicodedata.normalize('NFC', s)


# --- (a) L12 ---------------------------------------------------------------------------------------------------------

def l12(mai, sefaria_szo, vers=(), bib=(), szomszed=('שלום', 'תקוה'), sef_szomszed=None, hiv=True, elotte='', utana=''):
    """Egy mesterséges szócikk: a `mai` szó két szomszéd között, mögötte egy hivatkozás; a Sefaria `sefaria_szo`-t hoz."""
    a, b = szomszed
    cella = '%s %s%s%s %s Gen 1:1' % (a, elotte, mai, utana, b)
    p = cella.index('Gen 1:1')
    refs = [(p, p + 7, '1Móz 1:1', 'V1')] if hiv else []
    sa, sb = sef_szomszed or szomszed
    bej = [('f.json', ['<b>%s %s %s</b>' % (sa, sefaria_szo, sb)])]
    formak = {V(x) for x in vers}
    ki = S.l12_szocikk(cella, refs, bej, lambda v: formak or None, {V(x) for x in bib})
    return [(x['jel'], x['javasolt_vaz']) for x in ki if x['mai_alak'] == mai]


def proba_l12():
    def jel(*a, **k):
        r = l12(*a, **k)
        return r[0][0] if r else None

    allit(jel('כאש', 'באש', vers=['באש']) == 'egy_csere', 'L12 egy_csere (vers)')
    allit(jel('כאש', 'באש', vers=['ובאש']) == 'egy_csere', 'L12 egy_csere (vers_elotag)')
    allit(jel('הוכר', 'חזכר', vers=['חזכר']) == 'ket_csere', 'L12 ket_csere')
    allit(jel('כאש', 'באש', bib=['באש'], hiv=False) == 'alak_biblia', 'L12 alak_biblia')
    allit(jel('קלרא', 'קרא', vers=['קרא']) == 'betoldas', 'L12 betoldas')
    allit(jel('קארא', 'קרא', vers=['קרא']) == 'slot_nelkul', 'L12 betoldas kizárás: kieső א')
    allit(jel('קרם', 'קר', vers=['קר']) == 'slot_nelkul', 'L12 betoldas kizárás: szóvégi ם')
    allit(jel('כאש', 'באש', vers=['דבר']) == 'csak_sefaria', 'L12 csak_sefaria')
    allit(jel('כאש', 'באש', vers=['באש'], sef_szomszed=('ארץ', 'מים')) == 'slot_nelkul', 'L12 slot_nelkul (más hely)')
    allit(jel('כאש', 'באש', bib=['באש'], hiv=False, sef_szomszed=('ארץ', 'מים')) == 'slot_nelkul',
          'L12 alak_biblia slot nélkül nem számít')
    allit(jel('כאש', 'כאש', vers=['באש']) is None, 'L12: a mai alak a Sefariában megvan → nem találat')
    allit(jel('כאש', 'באש', vers=['כאש', 'באש']) is None, 'L12: a mai alak a versben áll → nem találat')
    allit(jel('כאש', 'באש', bib=['כאש', 'באש'], hiv=False) is None, 'L12: a mai alak a Bibliában áll → nem találat')
    allit(jel('כאש', 'דבר', vers=['דבר']) is None, 'L12: nem betűpár → nem találat')
    allit(jel('כאש', 'באש', vers=['באש'], utana='׳') is None, 'L12: geres melletti token nem szó')
    allit([x[2] for x in S.szavak('מאתֿשמי')] == ['מא', 'תשמי'], 'L12: a rafe előtti betűnél szóhatár')
    allit([x[2] for x in S.szavak('שׁאב')] == [V('שאב')], 'L12: az összetett jel (U+FB2A) a szóhoz tartozik')
    allit(not [v for v in S.valtozatok('הוה').values() if v[0] == 2]
          and [v for v in S.valtozatok('הוהב').values() if v[0] == 2], 'L12: két csere csak ≥4 betűnél')


def proba_ketiv():
    def jel(**k):
        r = l12('כאש', 'באש', vers=['באש'], **k)
        return r[0][0] if r else None

    for elotte, utana in (('', ' Kt'), ('', ', Kt'), ('', ' [Kt'), ('Kt ', ''), ('Kt (', '')):
        allit(jel(elotte=elotte, utana=utana) == 'ketiv', 'L12 ketiv: %r … %r' % (elotte, utana))
    for elotte, utana in (('', ' Qr'), ('', ' Ktx'), ('', ' abcdef Kt'), ('', '       Kt'), ('Kt abc ', '')):
        allit(jel(elotte=elotte, utana=utana) == 'egy_csere', 'L12 nem ketiv: %r … %r' % (elotte, utana))


# --- (a) VERSHIV ------------------------------------------------------------------------------------------------------

def link(vers, idezet='x'):
    c, v = vers.rsplit(' ', 1)[1].split(':')
    return ('f.json', [vers], (int(c), int(v)), None, idezet)


def proba_pont():
    mi = [(10, '1Móz 1:1'), (20, '1Móz 2:2'), (30, '1Móz 3:3')]

    def egy(kozep, van=()):
        t, allapot, cit, szam = S.pont_szocikk(mi, [[link('1Móz 1:1'), link(kozep), link('1Móz 3:3')]],
                                               lambda v: v in van)
        x = [d for d in t if d['poz'] == 20]
        return (x[0]['jel'] if x else 'nincs'), allapot[20][0], cit, szam

    allit(egy('1Móz 2:5', van=['1Móz 2:5'])[0] == 'pont', 'pont: a Strong csak az újban')
    for van in (['1Móz 2:5', '1Móz 2:2'], ['1Móz 2:2'], []):
        allit(egy('1Móz 2:5', van=van)[0] == 'pont_ketes', 'pont_ketes: %s' % van)
    j, a, cit, _ = egy('1Móz 2:2')
    allit(j == 'nincs' and a == 'egyezik' and '1Móz 2:2' in cit, 'pont: egyező hivatkozás nem találat')
    j, a, _, szam = egy('2Móz 2:2')
    allit(j == 'nincs' and a == 'egyezik' and szam['csak_konyv'] == 1, 'pont: csak könyvben eltérő → külön szám')
    j, a, _, szam = egy('2Móz 2:5', van=['2Móz 2:5'])
    allit(j is None and szam['mas_konyv'] == 1, 'pont: más könyv → nem ide tartozik')
    t, allapot, _, _ = S.pont_szocikk(mi, [[link('1Móz 9:1'), link('1Móz 2:5'), link('1Móz 9:3')]], lambda v: True)
    allit(not [d for d in t if d['poz'] == 20], 'pont: a szomszédok eltérése → a pont nem azonosítható')


def futam(szoveg, versek, van=False, alakok=(), allapot='egyezik', cit=(), utan=False):
    """A `szoveg` futam a `65:11` hivatkozás előtt (vagy zárójelben utána); `versek`: {Károli-vers: [szavak]}."""
    cella = ('65:11 (%s), x' if utan else 'x %s 65:11') % szoveg
    d = {'poz': cella.index('65:11'), 'nyers': '65:11', 'mt_vers': 'É 65:11', 'karoli_vers': 'É 65:11'}
    halmazok = {k: {S.K._heb(w) for w in v} for k, v in versek.items()}
    ki = S.futam_szocikk(cella, [d], {d['poz']: (allapot, None)}, set(cit), lambda v: van,
                         {S.K._heb(a) for a in alakok}, halmazok.get,
                         lambda w: {k for k, h in halmazok.items() if w in h}, lambda u: {u})
    return (ki[0]['jel'], ki[0]['sefaria'], ki[0]['uj']) if ki else None


def proba_futam():
    alap = {'É 65:11': ['דבר'], 'É 65:15': ['שם', 'אחר']}
    allit(futam('אחר שם', alap) == ('futam', 'egyezik', 'É 65:15'), 'futam: két szó, egy célvers')
    allit(futam('אחר שם', alap, utan=True) == ('futam', 'egyezik', 'É 65:15'), 'futam: zárójelben a hivatkozás után')
    allit(futam('אחר שׁם', alap) == ('futam', 'egyezik', 'É 65:15'), 'futam: az összetett sín-jel nem vágja el a szót')
    allit(futam('אחר שם', alap, allapot='-', cit=['É 65:15']) == ('futam', 'cel_idezve', 'É 65:15'),
          'futam: cel_idezve')
    allit(futam('אחר שם', alap, allapot='-', cit=['É 65:15', 'É 65:11'])[0] == 'futam_tanu_nelkul',
          'futam: a mait is idézi → tanú nélkül')
    allit(futam('אחר שם', alap, allapot='-')[:2] == ('futam_tanu_nelkul', '-'), 'futam: tanú nélkül')
    allit(futam('אחר שם', dict(alap, **{'É 65:11': ['שם']})) is None, 'futam: egy szava a versben áll → nincs')
    allit(futam('אחר שם', {'É 65:11': ['דבר'], 'É 65:13': ['שם', 'אחר']}) is None, 'futam: a cél 2 versre → nincs')
    allit(futam('אחר שם', dict(alap, **{'É 65:20': ['שם', 'אחר']})) is None, 'futam: két szó, két célvers → nincs')
    allit(futam('אחר שם', {'É 65:11': ['דבר'], 'É 66:15': ['שם', 'אחר']}) is None, 'futam: más fejezet → nincs')
    harom = {'É 65:11': ['דבר'], 'É 65:2': ['שמך'], 'É 65:15': ['שמך'], 'É 65:20': ['שמך']}
    allit(futam('שמך', harom, alakok=['שמך']) == ('futam', 'egyezik', 'É 65:2 | É 65:15 | É 65:20'),
          'futam: egy szó, címszó, három célvers')
    allit(futam('שמך', dict(harom, **{'É 65:25': ['שמך']}), alakok=['שמך']) is None, 'futam: egy szó, négy célvers')
    allit(futam('שמך', harom, alakok=['שמך'], van=True) is None, 'futam: a Strong a versben áll → nincs')
    allit(futam('שמך', harom, alakok=['ארץ']) is None, 'futam: egy szó, nem a szócikk alakja → nincs')
    allit(futam('אחר שם׳', alap) is None, 'futam: a rövidítés-jeles token nem szó')
    allit(S.pont_osztaly(False, True) == 'pont', 'pont_osztaly')


def proba_szamozas():
    def egy(vers, cel):
        cella = 'x אחר שם 65:11'
        d = {'poz': cella.index('65:11'), 'nyers': '65:11', 'mt_vers': vers, 'karoli_vers': vers}
        h = {vers: {S.K._heb('דבר')}, cel: {S.K._heb('אחר'), S.K._heb('שם')}}
        ki = S.futam_szocikk(cella, [d], {d['poz']: ('egyezik', None)}, set(), lambda v: False, set(), h.get,
                             lambda w: {k for k, v in h.items() if w in v}, lambda u: {u})
        return ki[0]['jel'] if ki else None

    allit(egy('5Móz 5:17', '5Móz 5:20') == 'szamozas' and egy('2Móz 20:13', '2Móz 20:16') == 'szamozas',
          'szamozas: Tízparancsolat, +3')
    for vers, cel in (('5Móz 5:16', '5Móz 5:19'), ('2Móz 20:12', '2Móz 20:15'), ('5Móz 5:17', '5Móz 5:21'),
                      ('5Móz 6:17', '5Móz 6:20'), ('5Móz 5:23', '5Móz 5:20')):
        allit(egy(vers, cel) == 'futam', 'nem szamozas: %s → %s' % (vers, cel))


def proba_zarojel():
    t = '2Chr 34:4, 7 (אחר שם)'
    allit(S.futam_utan(t, t.index('34:4') + 4) is None, 'futam_utan: felsorolást nem ugrik át')
    allit(S.futam_utan(t, t.index(', 7') + 3) is not None, 'futam_utan: az utolsó tag zárójele az övé')
    t = '60:5 (אחר שם) \u200e60:11'
    allit(S.futam_elol(t, t.index('60:11')) is None, 'futam_elol: `)` után nincs futam')
    t = '60:5 אחר שם \u200e60:11'
    allit(S.futam_elol(t, t.index('60:11')) is not None, 'futam_elol: zárójel nélkül van')


class _Adat:
    """Mesterséges `Adat` a `vershiv_merese` lefedettség-számaihoz."""

    def __init__(self, sef):
        self.sef = sef
        self.hiv = {'H1': [{'poz': 0, 'nyers': 'x', 'mt_vers': '1Móz 1:1', 'karoli_vers': ''},
                           {'poz': 5, 'nyers': 'y', 'mt_vers': '1Móz 1:2', 'karoli_vers': ''}]}
        self.cellak, self.strong_alak = {'H1': 'x    y'}, {}
        self.m = type('M', (), {'strong_szam': staticmethod(lambda s: 1)})
        self.ref_versek = lambda r: []

    def strongok(self, st):
        return {1}

    def van(self, st, vers):
        return False


def proba_lefedettseg():
    _s, szam = S.vershiv_merese(_Adat({}), 't')
    allit(szam['nincs_szocikk'] == 2 and szam['nincs_pont'] == 0, 'nincs_szocikk: %s' % dict(szam))
    _s, szam = S.vershiv_merese(_Adat({'1': [('f', ['semmi'])]}), 't')
    allit(szam['nincs_szocikk'] == 0 and szam['nincs_pont'] == 2, 'nincs_pont: %s' % dict(szam))
    mi = [(10, '1Móz 1:1'), (20, '1Móz 2:2'), (30, '1Móz 3:3')]
    ketto = [[link('1Móz 1:1'), link('1Móz 2:5'), link('1Móz 3:3')], [link('1Móz 1:1'), link('1Móz 2:7'), link('1Móz 3:3')]]
    egyezo = [[link('1Móz 1:1'), link('1Móz 2:2'), link('1Móz 3:3')]]
    allit(S.pont_szocikk(mi, egyezo, lambda v: False)[3]['nincs_pont'] == 0
          and S.pont_szocikk(mi, ketto, lambda v: False)[3]['nincs_pont'] >= 1, 'nincs_pont: több eltérő vers')


def proba_el():
    sz = {'H1': ['abc כאש def', 'magyar']}
    allit(S.l12_el('H1', 'כאש', sz) and not S.l12_el('H1', 'באש', sz) and not S.l12_el('H2', 'כאש', sz), 'l12_el')
    for nev, szoveg, jo in (('egész token', 'x כאש, y', True), ('geres mellett is él', 'כאש׳', True),
                            ('rafe előtti határ', 'אבכאֿש', False), ('rafe utáni darab', 'אבכֿאש', True),
                            ('részszó', 'וכאש', False), ('ragozott', 'כאשר', False),
                            ('makkef', 'כאש־דבר', True)):
        allit(S.l12_el('H1', 'כאש' if nev != 'rafe utáni darab' else 'כֿאש', {'H1': [szoveg]}) == jo,
              'l12_el: ' + nev)
    h = {'H1': [(500, '1Móz 1:1')]}
    allit(S.vershiv_el('H1', 700, '1Móz 1:1', h) and not S.vershiv_el('H1', 701, '1Móz 1:1', h)
          and not S.vershiv_el('H1', 500, '1Móz 1:2', h) and not S.vershiv_el('H2', 500, '1Móz 1:1', h), 'vershiv_el')
    allit(S.cella_hash('a') == '86f7e437faa5a7fce15d1ddcb9eaeaea377667b8', 'cella_hash')


# --- (b) a táblák valós sorai -----------------------------------------------------------------------------------------

def proba_tablak():
    l = S._sorok(S.L12_TABLA)
    v = S._sorok(S.VERSHIV_TABLA)
    cellak = {d['Strong_padded']: d.get('Teljes_szocikk', '') for d in S._sorok(S.BDB)}
    with open(os.path.join(S.REPO, *S.BDB.split('/')), encoding='utf-8') as f:
        bdb_sorok = f.read().split('\n')
    meres = os.path.join(S.REPO, 'naplok', 'K54_meres', 'L12-BETUCSERE__2026-12-22_ki226.tsv')
    with open(meres, encoding='utf-8') as f:
        itelet = [x.rstrip('\n').split('\t') for x in f if x.startswith('konkordancia/')]
    helyek = [x for x in itelet if x[3] == 'VALÓDI'] + [x for x in itelet if x[3] == 'ÁLNEGATÍV']
    allit(len(helyek) == 16, 'ellenpróba: 15 VALÓDI + 1 álnegatív hely (%d)' % len(helyek))
    for x in helyek:
        st = bdb_sorok[int(x[1]) - 1].split('\t')[0]
        alak = nfc(re.search('`([^`]+)`', x[5]).group(1))
        betoldhat = alak.startswith((nfc('קְלרא'), nfc('מאת')))
        jo = [d for d in l if d['strong'] == st
              and (nfc(d['mai_alak']) in alak or alak in nfc(d['mai_alak']))
              and (d['jel'] in S.L12_SZAMITO or (betoldhat and d['jel'] == 'betoldas'))]
        allit(bool(jo), 'ellenpróba L12: %s %s' % (st, alak))
    for st, poz in (('H7843', '4549'), ('H8034', '527'), ('H7121', '8086')):
        x = [d for d in v if d['strong'] == st and d['poz'] == poz]
        allit(len(x) == 1 and x[0]['jel'] in S.VERSHIV_SZAMITO, 'ellenpróba VERSHIV: %s @%s' % (st, poz))
    vk = {(d['strong'], d['poz']): d['jel'] for d in v}
    for st, poz in (('H5707', '1285'), ('H2205', '341'), ('H7200', '14181'), ('H0183', '1484'), ('H5975', '3840')):
        allit(vk.get((st, poz)) == 'szamozas', 'valós: %s @%s szamozas (%s)' % (st, poz, vk.get((st, poz))))
    for st, poz in (('H1854', '1184'), ('H2428', '2374')):
        allit((st, poz) not in vk, 'valós: %s @%s nem találat (%s)' % (st, poz, vk.get((st, poz))))
    allit([d['jel'] for d in l if d['strong'] == 'H3622' and d['poz'] == '14'] == ['ketiv'], 'valós: H3622 @14 ketiv')
    allit(not [d for d in l if d['strong'] == 'H0374' and nfc(d['mai_alak']) == nfc('אושׁ')],
          'H0374 `אושׁ` nincs az L12 táblában')
    allit(all(re.match(r'^(sha256:[0-9a-f]{16}|-)$', d['sefaria']) for d in l), 'L12: a sefaria csak lenyomat')
    allit(all(d['sefaria'] in ('egyezik', 'elter', 'cel_idezve', '-')
              and re.match(r'^(sha256:[0-9a-f]{16}|-)$', d['sefaria_lenyomat']) for d in v),
          'VERSHIV: a sefaria csak jel és lenyomat')
    allit(all(d['jel'] in S.L12_SZAMITO + S.L12_JELOLT for d in l)
          and all(d['jel'] in S.VERSHIV_SZAMITO + S.VERSHIV_JELOLT for d in v), 'ismert jelek')
    allit(len({(d['strong'], d['poz']) for d in l}) == len(l) and len({(d['strong'], d['poz']) for d in v}) == len(v),
          'egyedi (strong, poz)')
    allit(all(S.cella_hash(cellak[d['strong']]) == d['cella_hash'] for d in l + v), 'a cella_hash-ek élnek')


# --- (c) újragenerálás ------------------------------------------------------------------------------------------------

def proba_ujra():
    env = dict(os.environ, PARDES_TANU_BDB=os.path.join(ITT, 'nincs_ilyen_archivum'))

    def olvas():
        ki = []
        for t in (S.L12_TABLA, S.VERSHIV_TABLA):
            with open(os.path.join(S.REPO, *t.split('/')), 'rb') as f:
                ki.append(f.read().replace(b'\r\n', b'\n'))
        return ki

    elotte = olvas()
    r = subprocess.run([sys.executable, os.path.join(ITT, 'bdb_szabaly.py'), '--ir'], env=env, capture_output=True)
    allit(r.returncode == 2 and r.stderr and olvas() == elotte, 'archívum nélkül 2-es kilépés, írás nélkül')
    if not os.path.isdir(S.T.CACHE):
        print('  KIHAGYVA: nincs Sefaria-archívum (%s), az újragenerálás nem ellenőrzött' % S.T.CACHE)
        return
    ts = re.search(rb'ts=(\S+)', elotte[0]).group(1).decode('ascii')
    adat = S.Adat(S.T.CACHE)
    l = S.l12_merese(adat, ts)
    v, szam = S.vershiv_merese(adat, ts)
    with tempfile.TemporaryDirectory() as d:
        S.ir(l, v, szam, ts, d)
        for i, t in enumerate((S.L12_TABLA, S.VERSHIV_TABLA)):
            with open(os.path.join(d, *t.split('/')), 'rb') as f:
                allit(f.read() == elotte[i], 'az újragenerálás bájtra egyezik: %s' % t)


def main():
    for cim, f in (('(a) L12', proba_l12), ('(a) ketiv', proba_ketiv), ('(a) pont', proba_pont), ('(a) futam', proba_futam),
                   ('(a) szamozas', proba_szamozas), ('(a) zárójel', proba_zarojel), ('(a) el', proba_el),
                   ('(a) lefedettség', proba_lefedettseg),
                   ('(b) táblák', proba_tablak), ('(c) újragenerálás', proba_ujra)):
        print(cim)
        f()
    print('teszt_bdb_szabaly: %d eset, %d hiba' % (ESETEK[0], len(HIBAK)))
    return 1 if HIBAK else 0


if __name__ == '__main__':
    sys.exit(main())
