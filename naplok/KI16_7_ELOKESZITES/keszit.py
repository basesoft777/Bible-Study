#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F241 KI16.7 előkészítés (D83): a Károli-háló mondatainak cserelistája. Az `adat/` tábláit NEM írja.

Bemenet: naplok/INDOK_ITELET/karoli_sorlista.jsonl (KI22.18), adat/jeloltek.tsv, adat/olvasoi_indoklasok.tsv.
Kimenet (ebben a mappában): csere.tsv, arva_olvasoi_indoklasok.tsv; `--pr1355 ALAP AG` kapcsolóval pr1355_atvitel.tsv.
Minta: D77 és a KI16.7 kérdéscsomagja (a szerkesztő, 2026-12-24: „Mind mehet, a Mt 7:16 megjegyzése maradjon”).
TSV: split('\\t'); csv modul nincs."""
import collections
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(ITT))
sys.path.insert(0, os.path.join(GY, 'naplok', 'INDOK_ITELET'))
import karoli_halo as K  # noqa: E402

TS = '2026-12-24'
# a kiosztott helyőrző az új keresési mezőben a végleges számával áll (szamkiosztas_naplo.tsv); a régi mező sha1-e változatlan
KIOSZTOTT = {'DT-F123o': 'DT564'}
FEJ = ['sorsa', 'id', 'regi_igehely', 'jelolt_tipus', 'cel_id', 'regi_sor', 'regi_indoklas_sha1', 'regi_versszam',
       'uj_igehely', 'uj_versszam', 'versek', 'fajta', 'bizonyossag', 'strong', 'magyar_szo', 'regi_indoklas',
       'uj_indoklas', 'regi_forras_kereses_sha1', 'uj_forras_kereses', 'uj_karoli_szo', 'nyitott', 'proveniencia']

# A motívumnak az adott magyar szó alatt keresett szava, nyelvenként (D77; motivumok.tsv negativ_kriterium).
MOTIVUMSZO = {
    ('HAMART-001', 'átok'): (['H0779'], ['G1944', 'G2671']),
    ('HAMART-001', 'romlás'): (['H7843'], ['G5351', 'G5356']),
    ('HAMART-001', 'erőszak'): (['H2555'], []),
    ('HAMART-001', 'tövis'): (['H6975'], []),
    ('TEREMT-001', None): (['H8415'], ['G0012']),
    ('ALVIL-001', None): (['H7585'], ['G0086']),
}
# Az alapalak és az átírás a TAHOT/TAGNT szótövéből és a kiejtes_szoveg-ből jön; eltérés csak itt, indokkal.
NEV_KIVETEL = {
    'H6009': 'עָמַק (ámak)',       # a mai jeloltek-sor (946.) alakja; a TAHOT/BDB szótöve עָמֹק
    'H5034': 'נָבֵל (nável)',       # a kérdéscsomag alakja
    'G0086': 'ᾍδης (hadész)',      # a motivumok.tsv alakja
}
ARAMI = {'H5994'}
# A szótári alakra nem vezetett szóalakok (a karoli_szotari_alak.tsv hiányai)
ALAK = [(r'^átk|^megátk|^elátk|^átok', 'átok'), (r'^erőszakos(?!kod)', 'erőszakos'), (r'^erőszak', 'erőszak'),
        (r'^tövis', 'tövis'), (r'^romolhatatlanság', 'romolhatatlanság'), (r'^romolhatatlan', 'romolhatatlan'),
        (r'^romladék', None), (r'^roml', 'romlás'), (r'^megroml|^megromol', 'megromol'), (r'^romol', 'romol'),
        (r'^megront', 'megront'), (r'^elront', 'elront'),
        (r'^mélyed', 'mélyed'), (r'^mélységes', 'mélységes'), (r'^mélység', 'mélység'), (r'^mély', 'mély'),
        (r'^örvény', 'örvény'), (r'^fenék', 'fenék'),
        (r'^koporsó', 'koporsó'), (r'^sírbolt', 'sírbolt'), (r'^síremlék', 'síremlék'), (r'^sírgöd', 'sírgödör'),
        (r'^sírdomb', 'sírdomb'), (r'^síródal', 'síródal'), (r'^sírdog', 'sírdogál'), (r'^síránkoz', 'síránkozik'),
        (r'^sírás', 'sírás'), (r'^sír', 'sír')]
SZOREND = ['romlás', 'elront', 'megront', 'romol', 'megromol', 'romolhatatlanság', 'mélység', 'mélységes', 'mélyed',
           'mély', 'örvény', 'fenék', 'sír', 'sírás', 'síránkozik', 'sírdogál', 'síródal', 'sírdomb', 'síremlék',
           'sírgödör', 'koporsó']
# az átok, az erőszak és a tövis a jóváhagyott mintában a csoport nevével áll (b, e, h)
CIMKES = {'átok', 'erőszak', 'tövis'}
# a kérdéscsomag „Nem kell róla kérdés” szakasza: a 12 „motívumszós” vers lexémája
OLVASOTT = {v: 'H0423' for v in ('4Móz 5:21', 'Dán 9:11', 'Jer 29:18', 'Jer 42:18', 'Jer 44:12', 'Neh 10:29',
                                 'Zak 5:3', 'Zsolt 10:7', '5Móz 29:20')}
OLVASOTT['Ézs 24:4'] = 'H5034'
# DT-F241keloc: a „tövis” az ἀκάνθινος fordítása (TAGNT); DT-F241kelob: a Jób 41:31 „mély” szava a מְצוֹלָה
OLVASOTT.update({'Ján 19:5': 'G0174', 'Mk 15:17': 'G0174'})
OLVASOTT_TEREMT = {'Jób 41:31': 'H4688'}
KEZI_OLVASOTT = {'Zsolt 10:7', 'Ézs 24:4', 'Jób 41:31'}
# a több régi sorban álló vers egyetlen helye: (motívum, vers) → a megtartó régi sor blokkja
MARAD = {
    ('HAMART-001', 'Jer 42:18'): ('átok|H0423', 'a kérdéscsomag döntése: a kelálá sorából kikerül'),
    ('HAMART-001', 'Jer 44:12'): ('átok|H0423', 'a kérdéscsomag döntése: a kelálá sorából kikerül'),
    ('HAMART-001', 'Hós 9:6'): ('tövis|H2336', 'a d) pont 4 verse közt van'),
    ('HAMART-001', 'Ézs 34:13'): ('tövis|H5518', 'a lexémája סִיר (szír), ennek a sora'),
    ('HAMART-001', 'Luk 6:44'): ('tövis|G0173', 'a 2. pont 9 verse közt van'),
    ('HAMART-001', 'Mt 7:16'): ('tövis|G0173', 'a 2. pont: a megjegyzés ebben a sorban marad'),
    ('HAMART-001', 'Préd 4:1'): ('erőszak|H6231', 'ott az egyetlen vers'),
    ('HAMART-001', 'Ézs 55:13'): ('tövis|H5636', 'ott az egyetlen vers'),
    ('HAMART-001', 'Ézs 7:24'): ('tövis|H8068', 'a lexéma saját sora'),
    ('HAMART-001', 'Ézs 7:25'): ('tövis|H8068', 'a lexéma saját sora'),
    ('HAMART-001', 'Ézs 9:18'): ('tövis|H8068', 'a lexéma saját sora'),
    ('HAMART-001', 'Ézs 10:17'): ('tövis|H8068', 'a lexéma saját sora'),
    ('HAMART-001', 'Ézs 27:4'): ('tövis|H8068', 'a lexéma saját sora'),
    ('TEREMT-001', 'Zsolt 69:3'): ('H2883', 'a mai sor ezt a verset név szerint tárgyalja'),
    ('TEREMT-001', 'Jób 12:22'): ('H6757', 'ott az egyetlen vers'),
    ('TEREMT-001', 'Péld 22:14'): ('H6013', 'a lexéma saját sora'),
    ('TEREMT-001', 'Péld 23:27'): ('H6013', 'a lexéma saját sora'),
    ('TEREMT-001', 'Ján 4:11'): ('G5421', 'ott az egyetlen vers'),
    ('TEREMT-001', 'Zsolt 7:16'): ('H7845', 'ott az egyetlen vers'),
    ('TEREMT-001', 'Zsolt 88:7'): ('H0953', 'az első sora'),
    ('TEREMT-001', 'Zsolt 69:16'): ('H0875', 'ott az egyetlen vers'),
}
# nyitva maradó versek: a jóváhagyott minták egyike sem fér rájuk
NYITVA = {
    ('ALVIL-001', 'Mk 7:26'): 'a „síro-fenicziai” nem a „sír” szó: egyik minta sem igaz rá; téves találat',
}
TOBBLEXEMA = 'a versben a Károli több szava más-más lexéma fordítása (%s); a jóváhagyott minta egy lexémát nevez meg'
# versek, amelyeknek a mai egyedi mondata változatlanul marad (DT-F241keloc)
MARADO = {('HAMART-001', 'Ján 7:49'):
          'scope=manual | forras=a mai mondat igaz: Thayer G1944 „Joh 7:49 R G” (R: a Textus Receptus), '
          'SBLGNT_apparatus.tsv Ján 7:49 (ἐπικατάρατοί RP), TAGNT: az ἐπάρατος a TR-ben nem áll; DT-F241keloc | ts=2026-12-24'}
# a biztos mondat után álló, jóváhagyott megjegyzések: (motívum, régi blokk, Strong) → mondat
MEGJEGYZES = {
    ('HAMART-001', 'tövis|G0173', 'G0173'):
        ' A Mt 7:16-ban a bogáncs szava is áll, de a vers nem utal vissza a láncra.',
    ('TEREMT-001', 'H4688', 'H4688'):
        ' A Jób 41:31-ben a görög fordítás erre a szóra az ἄβυσσος szót használja, de a héberben nem a tehóm áll; a többi '
        'négy versben (például a Mik 7:19 és a Neh 9:11) a görög fordítás sem az ἄβυσσος szót használja.',
    ('TEREMT-001', 'H6683', 'H6683'):
        ' A Septuaginta többlete: a görög fordítás itt az ἄβυσσος szót használja, a héber szövegben viszont nem a '
        'tehóm áll.',
}
# az elutasitasi_okok.tsv két mintája, hogy az új mondatok címkéje a mai maradjon: (sorrend, id, régi minta) → új minta
OKOK = {
    ('119', 'HAMART-001', 'chámász'): '^(?!összesítő sor).*chámász',
    ('99', 'TEREMT-001', r'^összesítő sor \d+ versre \([^)]*\): a septuaginta többlete'):
        r'^összesítő sor \d+ versre \([^)]*\): (?:itt [^.]*\. )?a septuaginta többlete',
}
BLOKKFAJL = {'HAMART-001': 'naplok/F123_teljesseg_HAMART-001_blokkok.tsv',
             'TEREMT-001': 'naplok/F239_U1_TEREMT-001_teljesseg_blokkok.tsv',
             'ALVIL-001': 'naplok/F123_teljesseg_ALVIL-001_blokkok.tsv'}


def sha1(s):
    return hashlib.sha1(s.encode('utf-8')).hexdigest()


def alapalak(szo):
    for rx, a in ALAK:
        if re.search(rx, szo.lower()):
            return a
    raise SystemExit('nincs alapalak: %s' % szo)


def nevelo(s):
    return 'az' if s[:1].lower() in 'aáeéiíoóöőuúüű' else 'a'


def nev(ad, s):
    n = NEV_KIVETEL.get(s) or re.sub(r'^az? ', '', ad.lemma_szoveg(s)).replace('\u05ab', '')
    n = unicodedata.normalize('NFC', n)      # a jeloltek.tsv héber és görög szavai NFC alakúak
    assert re.fullmatch(r'\S+ \([^)]+\)', n), (s, n)
    return n


def nevelos(ad, s):
    n = nev(ad, s)
    return '%s %s' % (nevelo(n.split('(')[1]), n)


def szavak(ad, r, versek):
    """A Károli idetartozó szavainak alapalakja, gyakoriság szerint."""
    c = collections.Counter()
    m = K.to_minta(r['motivum'], r['blokk'])
    bo = re.compile(r'^(?:sír|mélység|koporsó)')
    for v in versek:
        e = {alapalak(x) for x, _ in K.elofordulasok(ad.karoli[v], m)} - {None}
        if not e and r['motivum'] == 'ALVIL-001':       # Zsolt 103:4: a verem-blokk verse, de a szava „koporsó”
            e = {alapalak(x) for x, _ in K.elofordulasok(ad.karoli[v], bo)}
        if not e:
            raise SystemExit('nincs Károli-szó: %s %s' % (r['blokk'], v))
        c.update(e)
    return [w for w, _ in sorted(c.items(), key=lambda x: (-x[1], x[0]))]


def vagylista(l):
    l = ['»%s«' % x for x in l]
    return l[0] if len(l) == 1 else ', '.join(l[:-1]) + ' vagy ' + l[-1]


def biztos_mondat(ad, st, sz, n):
    nyelv = 'arámi' if st in ARAMI else 'görög' if st[0] == 'G' else 'héber'
    return '%s %s %s %s %s %s fordítása.' % (
        'Itt' if n == 1 else 'Ezekben a versekben', nevelo(sz[0]), ', illetve '.join('»%s«' % x for x in sz),
        nevelo(nyelv), nyelv, nev(ad, st))


def bizonytalan_mondat(ad, sts, sz, n):
    x = [nevelos(ad, s) for s in sts]
    tag = x[0] if len(x) == 1 else ', '.join('sem ' + y for y in x)
    if n == 1:
        return 'A Károliban itt is %s áll, de a versben nincs ott %s.' % (vagylista(sz), tag)
    return 'A Károliban ezekben a versekben is %s áll, de egyikben sincs ott %s.' % (vagylista(sz), tag)


def ir(nev_, fej, sorok, prov):
    for s in sorok:
        assert len(s) == len(fej) and not any('\t' in x or '\n' in x for x in s), s
    with open(os.path.join(ITT, nev_), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# GENERÁLT: naplok/KI16_7_ELOKESZITES/keszit.py — kézzel nem szerkesztendő\n# %s\n' % prov)
        f.write('\n'.join('\t'.join(s) for s in [fej] + sorok) + '\n')


def csere(ad):
    with open(os.path.join(GY, 'adat', 'jeloltek.tsv'), encoding='utf-8') as f:
        jel = [x.split('\t') for x in f.read().split('\n')]
    o = {k: i for i, k in enumerate(jel[1])}
    rend = {v: i for i, v in enumerate(ad.karoli)}
    with open(os.path.join(GY, 'naplok', 'INDOK_ITELET', 'karoli_sorlista.jsonl'), encoding='utf-8') as f:
        rs = [json.loads(x) for x in f if x.strip()]
    regi_sorok = {r['sor'] for r in rs}
    foglalt = {(m[0], m[1]) for i, m in enumerate(jel, 1)
               if len(m) > o['jelolt_tipus'] and m[o['jelolt_tipus']] == 'elofordulas' and i not in regi_sorok}
    regi_kulcsok = {(jel[r['sor'] - 1][0], jel[r['sor'] - 1][1]) for r in rs}
    hol = collections.defaultdict(list)
    for r in rs:
        for v in r['versek']:
            hol[(r['motivum'], v)].append(r['blokk'])
    tobbszoros = {k for k, b in hol.items() if len(b) > 1}
    assert tobbszoros == set(MARAD), tobbszoros ^ set(MARAD)
    ki, hasznalt = [], set()
    for r in rs:
        m, sor = r['motivum'], jel[r['sor'] - 1]
        assert (sor[0], sor[o['dontes']], sor[o['jelolt_tipus']]) == (m, 'elutasítva', 'elofordulas')
        regi, fk = sor[o['indoklas']], sor[o['forras_kereses']]
        elo = K.elotag(regi)
        versek = [v for v in sorted(r['versek'], key=rend.__getitem__)
                  if MARAD.get((m, v), (r['blokk'],))[0] == r['blokk']]
        csop = collections.OrderedDict()
        lex = {v: tuple(j['lexema']) for j in r['negativ']['javaslatok'] for v in j['versek']}
        for v in versek:
            if (m, v) in NYITVA:
                k = ('nyitva', NYITVA[(m, v)])
            elif (m, v) in MARADO:
                k = ('marad', '')
            elif m == 'TEREMT-001' and v in OLVASOTT_TEREMT:
                k = ('biztos', OLVASOTT_TEREMT[v])
            elif m == 'HAMART-001' and v in OLVASOTT:
                k = ('biztos', OLVASOTT[v])
            elif v in lex and len(lex[v]) == 1:
                k = ('biztos', lex[v][0])
            elif v in lex:
                k = ('nyitva', TOBBLEXEMA % 'több lexéma')
            else:
                k = ('bizonytalan', '')
            csop.setdefault(k, []).append(v)
        kozos = [m, sor[1], sor[o['jelolt_tipus']], sor[o['cel_id']], str(r['sor']), sha1(regi), str(len(r['versek']))]
        if not csop:
            uj = '; '.join('%s → %s' % (v, MARAD[(m, v)][0]) for v in sorted(r['versek'], key=rend.__getitem__))
            if r['blokk'] == 'tövis|G5146':
                uj += '; DT-F241keloa'
            ki.append(['megszunik'] + kozos + ['', '0', '', '', '', '', '', regi, '', sha1(fk), '', '', '',
                       'scope=manual | forras=a versek másik sorba kerülnek: %s (keszit.py MARAD) | ts=%s' % (uj, TS)])
            continue
        szeszt = len(csop) > 1
        # a régi kulcs a régi igehelyet tartalmazó csoporté; ha az kikerült, az első csoporté
        gazda = next((k for k, vs in csop.items() if sor[1] in vs), None)
        assert gazda, 'a régi kulcs verse kikerült: %s %s' % (m, sor[1])
        for k in sorted(csop, key=lambda x: x != gazda):
            b, st = k
            vs, n = csop[k], len(csop[k])
            hely = sor[1] if k == gazda else next(
                (v for v in vs if (m, v) not in foglalt | regi_kulcsok | hasznalt), None)
            assert hely, 'nincs szabad kulcs: %s %s' % (m, vs)
            hasznalt.add((m, hely))
            ny = ''
            csoport = r['blokk'].split('|')[0] if m == 'HAMART-001' else None
            strongok, sz = '', []
            if b == 'nyitva':
                if st.startswith('a versben a Károli több'):
                    st = TOBBLEXEMA % '; '.join('%s: %s' % (v, '+'.join(lex[v])) for v in vs)
                ny, szoveg = st, regi[len(elo):]        # a mai szöveg marad, csak az előtag versszáma igazodik
                pr = 'scope=manual | forras=nyitva, a mai szöveg marad (DT-F241keloc) | ts=%s' % TS
            elif b == 'marad':
                szoveg, pr = regi[len(elo):], MARADO[(m, vs[0])]
            else:
                sz = szavak(ad, r, vs)
                if csoport in CIMKES and not (b == 'biztos' and sz == ['erőszakos']):
                    sz = [csoport]
                if b == 'biztos':
                    strongok = st
                    szoveg = biztos_mondat(ad, st, sz, n)
                    szoveg += unicodedata.normalize('NFC', MEGJEGYZES.get((m, r['blokk'], st), ''))
                    kezi = [v for v in vs if v in KEZI_OLVASOTT and m != 'ALVIL-001']
                    pr = ('scope=%s + Károli „%s”, %d vers | forras=konkordancia/%s_kivonat.tsv, '
                          'konkordancia/Karoli_1908.tsv, naplok/INDOK_ITELET/karoli_sorlista.jsonl (a párosítás '
                          'modell-kimenet) | ts=%s' % (st, '/'.join(sz), n, 'TAHOT' if st[0] == 'H' else 'TAGNT', TS))
                    if kezi:
                        pr += ' · %s: scope=manual | forras=olvasás, KI16.7 kérdéscsomag | ts=%s' % (', '.join(kezi), TS)
                else:
                    sz = [x for x in SZOREND if x in sz] if csoport not in CIMKES else sz
                    sz = sz[:1] if n == 1 else sz       # egy versre a minta egy szót nevez meg (Péld 26:28)
                    h, g = MOTIVUMSZO[(m, csoport)]
                    nyelvek = {next(s for s in ad.tok[v])[0] for v in vs}
                    sts = (h if 'H' in nyelvek else []) + (g if 'G' in nyelvek else [])
                    if not sts and csoport == 'erőszak':
                        sts = h            # h) pont: az 1Tim 1:13 és az ApCsel 5:26 is a חָמָס mondatában áll
                    assert sts, (m, vs)
                    strongok = '+'.join(sts)
                    szoveg = bizonytalan_mondat(ad, sts, sz, n)
                    pr = ('scope=%s hiánya + Károli „%s”, %d vers | forras=konkordancia/TAHOT_kivonat.tsv, '
                          'konkordancia/TAGNT_kivonat.tsv, konkordancia/Karoli_1908.tsv | ts=%s'
                          % (strongok, '/'.join(sz), n, TS))
                pr += ' · minta: D77, KI16.7 kérdéscsomag (a szerkesztő, 2026-12-24)'
            uj = re.sub(r'sor \d+ versre', 'sor %d versre' % n, elo) + szoveg if szoveg else ''
            ujfk = fk
            if szeszt or n != len(r['versek']):
                veg = st if b == 'biztos' else b
                ujfk, c1 = re.subn(r'(blokk-(?:kizárás|sor)[^:|]*:\s*)\d+ vers', r'\g<1>%d vers' % n, fk, count=1)
                if szeszt:
                    ujfk, c2 = re.subn(r'(blokk=[^),\s]+)', lambda x: x.group(1) + '/' + veg, ujfk, count=1)
                    assert c2 == 1
                assert c1 == 1, fk
            ksz = sor[o['karoli_szo']]
            if m == 'TEREMT-001' and ujfk != fk:
                mm = K.to_minta(m, r['blokk'])
                ksz = '; '.join(collections.OrderedDict.fromkeys(
                    x for v in vs for x, _ in K.elofordulasok(ad.karoli[v], mm)))
            for helyorzo, szam in KIOSZTOTT.items():
                ujfk = ujfk.replace(helyorzo, szam)
            ki.append(['megmarad' if k == gazda else 'uj'] + kozos + [
                hely, str(n), '; '.join(vs), 'egyverses' if n == 1 else 'többverses', b, strongok, '; '.join(sz), regi,
                uj, sha1(fk), ujfk, ksz, ny, pr])
    ir('csere.tsv', FEJ, ki, 'scope=a Károli-háló 94 összesítő sora (HAMART-001, TEREMT-001, ALVIL-001) | '
       'forras=naplok/INDOK_ITELET/karoli_sorlista.jsonl, adat/jeloltek.tsv | ts=%s' % TS)
    return ki, jel, o


def okok_csere():
    """A két elutasítási minta teljes régi és új sora."""
    with open(os.path.join(GY, 'adat', 'elutasitasi_okok.tsv'), encoding='utf-8') as f:
        L = f.read().split('\n')
    ki = []
    for i, x in enumerate(L, 1):
        c = x.split('\t')
        if tuple(c[:3]) in OKOK:
            u = c[:2] + [OKOK[tuple(c[:3])]] + c[3:5] + [c[5].replace(
                ' | ts=', '; F241-KI16.7: a minta szűkítése, ill. bővítése, a címkék nem változnak, DT-F241kelob | ts=', 1)]
            assert u[5] != c[5]
            ki.append([str(i), sha1(x), x.replace('\t', '⇥'), '\t'.join(u).replace('\t', '⇥'), sha1('\t'.join(u))])
    assert len(ki) == len(OKOK)
    ir('okok_csere.tsv', ['tabla_sora', 'regi_sor_sha1', 'regi_sor', 'uj_sor', 'uj_sor_sha1'], ki,
       'a sorokban a ⇥ a tabulátor | scope=adat/elutasitasi_okok.tsv két mintája | forras=manual | ts=%s' % TS)


def blokk_csere(ki):
    """A három blokklista soronkénti cseréje: a vers új blokk-kulcsa, vagy törlés, ha a vers másik sorban marad."""
    uj = {}
    kulcs = re.compile(r'blokk=([^),\s]+)')
    regi = {}
    for r in ki:
        with_ = r[18]
        for v in r[10].split('; ') if r[10] else []:
            uj[(r[1], r[5], v)] = kulcs.search(with_).group(1)
        regi.setdefault((r[1], r[5]), None)
    with open(os.path.join(GY, 'adat', 'jeloltek.tsv'), encoding='utf-8') as f:
        J = f.read().split('\n')
    sorok = []
    for m, ut in BLOKKFAJL.items():
        with open(os.path.join(GY, ut), encoding='utf-8') as f:
            L = f.read().split('\n')
        fej = next(x for x in L if x and not x.startswith('#')).split('\t')
        q = {kulcs.search(J[int(s) - 1].split('\t')[2]).group(1): s for (a, s) in regi if a == m}
        with open(os.path.join(GY, 'naplok', 'INDOK_ITELET', 'karoli_sorlista.jsonl'), encoding='utf-8') as f:
            tag = {str(r['sor']): set(r['versek']) for r in map(json.loads, f)}
        for i, x in enumerate(L, 1):
            c = x.split('\t')
            if len(c) != len(fej) or c == fej or x.startswith('#') or ('halo' in fej and c[fej.index('halo')] != 'karoli'):
                continue
            b, v = c[fej.index('blokk')], c[fej.index('igehely')]
            if b not in q or K.norm_hely(v) not in tag[q[b]]:
                continue        # nem a 94 sor blokkja, vagy külön jelöltsorban álló vers (ALVIL-001)
            u = uj.get((m, q[b], K.norm_hely(v)))
            if u != b:
                sorok.append([ut, str(i), sha1(x), v, b, 'csere' if u else 'torles', u or ''])
    ir('blokk_csere.tsv', ['fajl', 'fajl_sora', 'sor_sha1', 'igehely', 'regi_blokk', 'muvelet', 'uj_blokk'], sorok,
       'scope=a három blokklista | forras=csere.tsv uj_forras_kereses | ts=%s' % TS)
    return sorok


def arvak(ki, jel, o):
    """Az adat/olvasoi_indoklasok.tsv sorai, amelyek a csere után árvák (a lapgen B76 kapuja ezeken megáll)."""
    def hashek(ind):
        fo = ind.split(' | ')[0].strip()
        return {sha1(x)[:12] for x in {fo, re.sub(r'^Összesítő sor \d+ versre \([^)]*\):\s*', '', fo)}}
    csereltek = {int(r[5]) for r in ki}
    marad, uj = collections.defaultdict(set), collections.defaultdict(set)
    for i, s in enumerate(jel, 1):
        if len(s) > o['indoklas'] and i not in csereltek:
            marad[s[0]] |= hashek(s[o['indoklas']])
    for r in ki:
        uj[r[1]] |= hashek(r[16]) if r[16] else set()
        if r[0] != 'megszunik' and not r[16]:
            marad[r[1]] |= hashek(r[15])
    regi = collections.defaultdict(list)
    for r in ki:
        for h in hashek(r[15]):
            if r[5] not in regi[(r[1], h)]:
                regi[(r[1], h)].append(r[5])
    sorok = []
    with open(os.path.join(GY, 'adat', 'olvasoi_indoklasok.tsv'), encoding='utf-8') as f:
        for i, x in enumerate(f.read().split('\n'), 1):
            c = x.split('\t')
            if len(c) >= 3 and (c[0], c[1]) in regi and c[1] not in marad[c[0]] | uj[c[0]]:
                sorok.append([c[0], c[1], str(i), ', '.join(regi[(c[0], c[1])]), sha1(x), c[2]])
    ir('arva_olvasoi_indoklasok.tsv',
       ['id', 'indoklas_hash', 'tabla_sora', 'jeloltek_regi_sorai', 'sor_sha1', 'mai_olvasoi_szoveg'], sorok,
       'scope=a csere után árva olvasói indoklások | forras=adat/olvasoi_indoklasok.tsv, csere.tsv | ts=%s' % TS)
    return sorok


# Az ISTENTISZT-001 1Móz 41:52 összesítő sorának feltétele a szerkesztő szövegével (2026-12-26: „Igen, mehet az új szöveg”;
# DT-F241kelod, a DT-F241ksj módosítása); ugyanez a feltétel a másik négy összesítő sorban (a szerkesztő, 2026-12-26: „Igen,
# mind a négy”; DT-F241kelof); a Zsolt 80:19 és az Ézs 40:26 átsorolása a 2Móz 31:2 csoportjába (DT-F241keloe, kelog).
M2_REGI = ('A motívumhoz az a vers tartozik, amelyben a név segítségül hívásának nyelvi szerkezete áll: a héberben a קָרָא (kárá) ige a '
           'בְּשֵׁם (besém, »a nevén«) vonzattal, a görögben az ἐπικαλέω (epikaleó) ige az ὄνομα (onoma) szóval. A szerkezet többnyire '
           'az Úr nevével áll; a Kármel-hegyi jelenetben (1Kir 18:25–26) Baál nevével, ellenpontként.')
M2_UJ = ('A motívumhoz az a vers tartozik, amelyben a név segítségül hívásának nyelvi szerkezete áll, és a név helyén az Úr '
         'megnevezése: a héberben a קָרָא (kárá) ige a בְּשֵׁם (besém, »a nevén«) vonzattal, a görögben az ἐπικαλέω (epikaleó) ige az '
         'ὄνομα (onoma) szóval. Ahol a név helyén csak névmási rag áll („nevedet”), az a vers nem tartozik ide. Kimondott kivétel a '
         'Kármel-hegyi jelenet (1Kir 18:25–26), ahol Baál neve áll, ellenpontként.')
# a másik négy összesítő sor mai feltétele (adat/jeloltek.tsv)
NEGY_REGI = ('A motívumhoz az a vers tartozik, amelyben a hívás az Úr nevére irányul: a héberben a קָרָא (kárá) után a בְּשֵׁם (besém) és '
             'az Úr neve, a יְהוָה (Jahve) áll, a görögben az ἐπικαλέω (epikaleó) mellett az ὄνομα (onoma) és az Úr megnevezése.')
# az elutasítási ok leírása (5. minta; a névtábla cellakezdő alakja csak a kezdőbetűben térhet el; DT-F241keloh)
LEIRAS_REGI, LEIRAS_UJ = ' besém után névmási rag vagy más név áll', ' név után névmási rag, névmás vagy más név áll, vagy egyik sem'
ATSOROLT = (('Zsolt 80:19', 'strong', 'DT-F241keloe'), ('Ézs 40:26', 'strong', 'DT-F241kelog'), ('Ézs 40:26', 'szotar', 'DT-F241kelog'))
IST_BLOKK = 'naplok/F123_teljesseg_ISTENTISZT-001_blokkok.tsv'
IST_MD = 'naplok/F123_teljesseg_ISTENTISZT-001.md'


def egyszer(s, *parok):
    for a, b in parok:
        assert s.count(a) == 1, (s.count(a), a)
        s = s.replace(a, b)
    return s


def m2(sor):
    """Az 1Móz 41:52 új sora: a szerkesztő feltétele, 21 → 19 vers."""
    return egyszer(sor, (M2_REGI, M2_UJ), ('21 vers, az első itt', '19 vers, az első itt'), ('sor 21 versre', 'sor 19 versre'),
                   ('DT-F241ksj (manual)', 'DT-F241ksj · DT-F241kelod · DT-F241keloe · DT-F241kelog (manual)'))


def m2_tobbi():
    """A másik négy összesítő sor a szerkesztő feltételével, és a két átsorolás sorai: a 2Móz 31:2 összesítő sora (12 → 14 vers,
    bővített indok), a blokklista és a mérés jegyzőkönyve."""
    ki, md = [], 'a Zsolt 80:19 és az Ézs 40:26'
    feltetel = 'feltétel (DT-F241kelof)'
    atsorol = 'átsorolás (DT-F241keloe, kelog)'
    for ut, szerep, kulcs, mezok, kezdet, parok in (
            *(('adat/jeloltek.tsv', feltetel, 'ISTENTISZT-001 / ' + hely, 'indoklas, dontes_ref', 'ISTENTISZT-001\t%s\t' % hely,
               ((NEGY_REGI, M2_UJ), ('ISTENTISZT-001_blokkok.tsv (blokk=%s)\n' % b, 'ISTENTISZT-001_blokkok.tsv (blokk=%s) · DT-F241kelof\n' % b)))
              for hely, b in (('1Móz 1:5', 'qara_nev_nelkul'), ('1Móz 2:19', 'elnevezes_nev'), ('2Móz 18:4', 'mas_lexema'))),
            ('adat/jeloltek.tsv', 'feltétel és átsorolás (DT-F241kelof, keloe, kelog)', 'ISTENTISZT-001 / 2Móz 31:2',
             'forras_kereses, indoklas, dontes_ref', 'ISTENTISZT-001\t2Móz 31:2\t',
             ((NEGY_REGI, M2_UJ), ('12 vers, az első itt', '14 vers, az első itt'), ('sor 12 versre', 'sor 14 versre'),
              ('hanem névmási rag vagy más név. ', 'hanem névmási rag vagy más név, vagy sem rag, sem név nem áll. '),
              ('nelkul) · DT829\n', 'nelkul) · DT829 · DT-F241keloe · DT-F241kelof · DT-F241kelog\n'))),
            ('adat/elutasitasi_okok.tsv', 'ok-leírás (DT-F241keloh)', '5 / ISTENTISZT-001 / ^összesítő sor.*nem az Úr neve', 'megjegyzes, proveniencia',
             '5\tISTENTISZT-001\t', (('\ta' + LEIRAS_REGI + '\t', '\ta' + LEIRAS_UJ + '\t'), (' | ts=2026-11-04\n',
              '; F241-KI16.7: a megjegyzés bővítése, DT-F241keloh (a kapitány, 2026-12-26) | ts=2026-11-04\n'))),
            ('adat/olvasoi_nevtabla.tsv', 'ok-leírás (DT-F241keloh)', 'ok_leiras_cella / nem az Úr neve áll a név után', 'olvasoi_nev',
             'ok_leiras_cella\tnem az Úr neve áll a név után\t', (('\tA' + LEIRAS_REGI + '\t', '\tA' + LEIRAS_UJ + '\t'),)),
            *((IST_BLOKK, 'átsorolás (%s)' % dt, 'kulon_kontextus / %s / %s' % (hely, halo), 'blokk',
               'kulon_kontextus\t%s\t%s\t' % (hely, halo), (('kulon_kontextus', 'besem_JHVH_nelkul'),)) for hely, halo, dt in ATSOROLT),
            (IST_MD, atsorol, '2. szakasz / besem_JHVH_nelkul', 'versszám', '| besem_JHVH_nelkul | ',
             (('| 12 |', '| 14 |'), ('kizárása) |', 'kizárása); %s kézi átsorolásával (DT-F241keloe, DT-F241kelog) |' % md))),
            (IST_MD, atsorol, '2. szakasz / kulon_kontextus', 'versszám', '| kulon_kontextus | ',
             (('| 21 |', '| 19 |'), ('szerkezetben |', 'szerkezetben; %s átsorolása után (DT-F241keloe, DT-F241kelog) |' % md)))):
        with open(os.path.join(GY, ut), encoding='utf-8') as f:
            ma = f.read().split('\n')
        hely = [i for i, x in enumerate(ma, 1) if x.startswith(kezdet)]
        assert len(hely) == 1 and ma.count(ma[hely[0] - 1]) == 1, (ut, kezdet, hely)
        r = ma[hely[0] - 1]
        u = egyszer(r + '\n', *parok)[:-1]          # a sorvég a minta része: a `dontes_ref` a sor vége
        ki.append([ut, szerep, kulcs, mezok, 'atviheto', str(hely[0]), sha1(r), r.replace('\t', '⇥'), u.replace('\t', '⇥'), sha1(u)])
    return ki


def pr1355(alap, ag):
    """A #1355 átviendő sorai: régi (közös ős) → új (a PR ága), a gyűjtőág mai értékéhez mérve. A beírás kulcsa a teljes régi
    sor (`regi_sor`); a `gyujtoag_sora` csak tájékoztató, a tábla bővülésével elavul."""
    def git_sorok(rev, ut):
        return subprocess.run(['git', '-C', GY, 'show', '%s:%s' % (rev, ut)], check=True,
                              capture_output=True).stdout.decode('utf-8').split('\n')
    import difflib
    ki, m2_kesz = [], False
    for tabla, szerep in (('jeloltek', 'a feladat táblája'), ('elutasitasi_okok', 'a feladat táblája'),
                          ('lapgen_sablonok', 'a feladat táblája'),
                          ('olvasoi_nevtabla', 'függő tábla (DT-F241ksb)'), ('nyilt_kodkonyv', 'függő tábla (DT-F241ksb)')):
        ut = 'adat/%s.tsv' % tabla
        a, b = git_sorok(alap, ut), git_sorok(ag, ut)
        with open(os.path.join(GY, ut), encoding='utf-8') as f:
            ma = f.read().split('\n')
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == 'equal':
                continue
            for n in range(max(i2 - i1, j2 - j1)):
                r = a[i1 + n] if i1 + n < i2 else ''
                u = b[j1 + n] if j1 + n < j2 else ''
                hely = [str(k) for k, x in enumerate(ma, 1) if x == r] if r else []
                if tabla == 'jeloltek' and u.startswith('ISTENTISZT-001\t1Móz 41:52\t'):
                    u, m2_kesz = m2(u), True
                if u and u in ma:
                    all_ = 'mar_bent'
                elif not r:
                    all_ = 'uj_sor'
                else:
                    all_ = 'atviheto' if len(hely) == 1 else 'ELTER'
                c = (u or r).split('\t')
                kulcs = ' / '.join(c[:2]) if tabla == 'jeloltek' else ' / '.join(c[:3] if tabla != 'lapgen_sablonok' else c[:1])
                regi_m, uj_m = r.split('\t'), u.split('\t')
                fej = next(x for x in b if x and not x.startswith('#')).split('\t')
                valt = [fej[q] for q in range(len(fej)) if r and u and regi_m[q] != uj_m[q]]
                ki.append([ut, szerep, kulcs, ', '.join(valt) or 'teljes sor', all_, ', '.join(hely), sha1(r) if r else '',
                           r.replace('\t', '⇥'), u.replace('\t', '⇥'), sha1(u)])
    assert m2_kesz, 'nincs meg az 1Móz 41:52 sora'
    ki += m2_tobbi()
    ir('pr1355_atvitel.tsv', ['tabla', 'szerep', 'kulcs', 'valtozo_mezok', 'allapot', 'gyujtoag_sora', 'regi_sor_sha1',
                              'regi_sor', 'uj_sor', 'uj_sor_sha1'], ki,
       'a sorokban a ⇥ a tabulátor | scope=#1355 három táblája és két függő táblája, az ISTENTISZT-001 összesítő sorainak feltétele, egy ok leírása és két átsorolás | forras=git %s → %s, a gyűjtőág '
       'munkafájljai | ts=%s' % (alap[:9], ag[:9], '2026-12-26; beírás: a teljes régi sor szerint (`beir_1355.py`), sorszám szerint soha'))
    return ki


def main():
    ad = K.Adat()
    ki, jel, o = csere(ad)
    a = arvak(ki, jel, o)
    okok_csere()
    print('blokk_csere:', dict(collections.Counter((r[0], r[5]) for r in blokk_csere(ki))))
    print('csere.tsv:', dict(collections.Counter(r[0] for r in ki)), '| árva olvasói indoklás:', len(a))
    if '--pr1355' in sys.argv:
        i = sys.argv.index('--pr1355')
        p = pr1355(*sys.argv[i + 1:i + 3])
        print('pr1355:', dict(collections.Counter((r[0], r[4]) for r in p)))


if __name__ == '__main__':
    main()
