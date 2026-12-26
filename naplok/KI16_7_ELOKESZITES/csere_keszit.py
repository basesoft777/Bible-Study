#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F241 KI16.7: a szótári cellák cserelistája a közös beolvasztóhoz (csere/ki16_7.tsv). Az `adat/` tábláit NEM írja.

    python naplok/KI16_7_ELOKESZITES/csere_keszit.py --gyoker <munkafa a B, a C és a KI23.7 listája UTÁN>

A `--gyoker` tábláiból csak olvas: a régi alaknak a cellában pontosan egyszer kell állnia, a `cella_hash` ennek a
cellának az ujjlenyomata. A régi alakot a naplok/KI16_meres/KI16_7_1355_besorolas.tsv sora adja (bájtra), az új alak a
besorolásé, kivéve ahol az ellenőr két tanúval mást igazolt (5., 6., 8., 16. sor).
Csoportok (az indok eleje): „1355”: a #1355 14 héber helye; „D93”: Thayer G2671; „D94”: a H8034 megjegyzése;
„ismert hely”: a két lap ismert, két tanúval igazolt helyei. TSV: split('\\t'); csv modul nincs."""
import argparse
import collections
import hashlib
import os
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(ITT))
BESOROLAS = os.path.join(GY, 'naplok', 'KI16_meres', 'KI16_7_1355_besorolas.tsv')
KI = os.path.join(ITT, 'csere', 'ki16_7.tsv')
TS = '2026-12-26'
FEJ = ['tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia', 'regi_proba',
       'cella_hash']
SZAKASZ, FORD = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'

# a Sefaria-archívum (D:/pardes_tanu/bdb/api) szócikkfájljai
SEF = {'H0127': '00f4501d8319189624132298ecb9d798', 'H2403': 'd9ce07e80fc14733907cc26bb6ab74de',
       'H2555': '629abfe285d4d232278ff4e0ce50468b', 'H6975': '90cb4068a6b1ba33135e331a22a790bc',
       'H7121': '140a9f4e1dc1bc19aa1e4750fe225b1b', 'H7451': '39a38000f142c5f289cf646e537d8c28',
       'H8034': '3288a946c71e7ab0e3c6e95c4e1ef2e5'}

# sorszám: (ok, Sefaria-idézet, TAHOT-hely, a hely szavainak mássalhangzói, az ellenőr szavankénti javítása, indok)
HELYEK = {
    '5': ('szorend', 'עֵדֵי שֶׁקֶר וִיפֵחַ חָמָס', 'Zsolt 27:12', 'עדי שקר ויפח חמס', (2, 'ה', 'ח'),
          'szórend, és a ח helyén álló ה (וִיפֵהַ → וִיפֵחַ)'),
    '6': ('szorend', 'כְּאֵשׁ קוֹצִים', 'Zsolt 118:12', 'כאש קוצים', (0, 'ב', 'כ'),
          'szórend, és a כ helyén álló ב (בְּאֵשׁ → כְּאֵשׁ)'),
    '8': ('szorend', 'עָשָׂה רָ֔ע בְּעֵינֵי סַרְנֵי פְלִשְׁתִּים', '1Sám 29:7', 'רע בעיני סרני פלשתים', (4, 'ל', 'ל\u05b4'),
          'szórend, a ה helyén álló ח (עָשָׂח → עָשָׂה), és a פְלִשְׁתִּים kimaradt magánhangzója'),
    '11': ('szorend', 'עשׂה (כ)דבר הרע', '5Móz 13:11', 'עשות כדבר הרע', None, 'szórend (a héber 13:12 a Károli 13:11)'),
    '15': ('szorend', 'מפני רָעַת רעתכם', 'Hós 10:15', 'מפני רעת רעתכם', None,
           'szórend, a נ helyén álló ג és a két összeírt szó'),
    '16': ('szorend', 'בְּכָל־הַמָּקוֹם אֲשֶׁר אַזְכִּיר אֶת־שְׁמִי שָׁם', '2Móz 20:24', 'בכל המקום אשר אזכיר את שמי', (3, 'מאת', 'א\u05b6ת'),
           'szórend, a ז helyén álló ו, a betoldott מ (מאת → אֶת); a שָׁם a szótár idézetében áll (Sefaria), a versben nem'),
    '19': ('szorend', 'זֶה שְּׁמִי לְעֹלָם', '2Móz 3:15', 'זה שמי לעלם', None, 'szórend, és a ז helyén álló ו'),
    '21': ('szorend', 'לְשִׁמְךָ אֲזַמֵּר', '2Sám 22:50', 'לשמך אזמר', None, 'szórend, és a ז helyén álló ו'),
    '22': ('betucsere', None, '1Móz 1:25', 'רמש', None,
           'שׂ helyén ס; a Sefaria BDB-szövege is רֶמֶס-t ír, tehát ez a szótár saját alakja lehet: a javítás a DT-F241ksc '
           'döntésén és a versen áll'),
    '27': ('betucsere', 'קְרָא', 'Dán 5:7', None, None, 'betoldott ל; az arámi ige szótári alakja'),
    '28': ('betucsere', 'וְקָרָאת', 'Ézs 7:14', 'וקראת', None, 'א helyén ז'),
    '31': ('betucsere', 'הִזְכִּיר', 'Ézs 49:1', 'הזכיר שמי', None, 'ז helyén ן'),
    '33': ('betucsere', 'בְּאָזְנֵי', 'Jer 36:6', 'באזני', None, 'ז helyén ו, נ helyén ב'),
    '34': ('betucsere', 'צְבָאוֹת', 'Ámós 4:13', 'צבאות שמו', None,
           'צ helyén ע; a futam széthullott rendje és zárójele nem változik (név szerint nyitva)'),
}
DONTES = {**dict.fromkeys(('5', '8', '11', '15', '16', '19', '21'), 'DT-F241ksa'),
          **dict.fromkeys(('22', '27', '28', '31'), 'DT-F241ksc'), **dict.fromkeys(('33', '34'), 'DT-F241ksf'), '6': 'DT-F241ksa'}
KET_TANU = {'5', '6', '8', '16'}        # az ellenőr „helyes” oszlopa (M3, K6): D62, két tanú
# Ahol a rend és a betű is változik, két csere készül (előbb a puszta átrendezés, aztán a betű): egyben a beolvasztó régi-alak
# próbája az áthelyezett, a versben valóban ott álló szót eltűntnek venné, és a sort elutasítaná.
KET_LEPES = {'5', '8', '16', '19'}


def tsv(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    return s[0], s[1:]


class Tablak:
    def __init__(self, gyoker):
        self.gy, self.t = gyoker, {}

    def cella(self, ut, kulcs, mezo):
        if ut not in self.t:
            self.t[ut] = tsv(os.path.join(self.gy, ut))
        fej, sorok = self.t[ut]
        felt = [(fej.index(k), v) for k, v in (x.split('=', 1) for x in kulcs.split('|'))]
        jo = [r for r in sorok if all(r[i] == v for i, v in felt)]
        if len(jo) != 1:
            sys.exit('%s %s: %d sorra illik' % (ut, kulcs, len(jo)))
        return jo[0][fej.index(mezo)]


def massalhangzo(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if '\u05d0' <= c <= '\u05ea')


def tahot(gyoker):
    v = collections.defaultdict(list)
    for r in tsv(os.path.join(gyoker, 'konkordancia', 'TAHOT_kivonat.tsv'))[1]:
        v[r[0]].append(r[2])

    def idezet(hely, szavak):
        cel, tok = massalhangzo(szavak), v[hely]
        for i in range(len(tok)):
            for j in range(i + 1, len(tok) + 1):
                m = massalhangzo(''.join(tok[i:j]))
                if m == cel:
                    return ' '.join(tok[i:j])
                if not cel.startswith(m):
                    break
        sys.exit('a TAHOT-idézet nincs meg: %s %s' % (hely, szavak))
    return idezet


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--gyoker', required=True, help='munkafa a B, a C és a KI23.7 listájának beírása után')
    a = ap.parse_args()
    T, th = Tablak(a.gyoker), tahot(a.gyoker)
    fej, be = tsv(BESOROLAS)
    be = {r[0]: dict(zip(fej, r)) for r in be}
    ki, allapot = [], {}

    def fel(ut, kulcs, mezo, regi, uj, ok, tanuk, indok, scope, proba):
        c = T.cella(ut, kulcs, mezo)
        mai = allapot.get((ut, kulcs, mezo), c)             # a lista korábbi cseréi utáni szöveg
        if mai.count(regi) != 1:
            sys.exit('%s: a régi alak %d-szer áll: %s' % (kulcs, mai.count(regi), regi))
        allapot[ut, kulcs, mezo] = mai.replace(regi, uj)
        ki.append([ut, kulcs, mezo, '1/1', regi, uj, ok, ' ;; '.join(tanuk), indok,
                   'scope=%s | forras=naplok/KI16_7_ELOKESZITES/csere_keszit.py | ts=%s' % (scope, TS), proba,
                   hashlib.sha1(c.encode('utf-8')).hexdigest()])

    def sefaria(strong, idezet, itelet='igazol'):
        return 'SEFARIA_BDB::%s.json::%s::%s' % (SEF[strong], itelet, idezet)

    def bdb(strong, sz, ent='', mezo_hu=True):
        return ((SZAKASZ, 'strong=%s|sorszam=%s' % (strong, sz), 'szoveg'),
                (FORD, 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=teljes|mezo=forditas_hu' % (strong, ent or strong),
                 'forditas_hu'))

    for n, (ok, sef, hely, szavak, javit, indok) in HELYEK.items():
        r = be[n]
        uj = r['uj']
        if javit:
            i, mit, mire = javit
            sz = uj.split(' ')
            assert sz[i].count(mit) == 1, (n, sz[i])
            sz[i] = sz[i].replace(mit, mire)
            uj = ' '.join(sz)
        celok = []
        for x in r['celcella'].split(' ; '):
            ut, k = x.strip().split(' [', 1)
            celok.append((ut,) + tuple(k.split('] ', 1)))
        strong = dict(y.split('=', 1) for y in celok[0][1].split('|'))['strong']
        if n == '22':
            tanuk = ['TAHOT::%s::igazol::%s' % (hely, th(hely, szavak)), 'KAROLI::%s::igazol::csúszó-mászó' % hely,
                     sefaria(strong, 'רֶמֶס הָא׳ Gn 1:25', 'nem_dont')]
        else:
            tanuk = [sefaria(strong, sef), 'TAHOT::%s::igazol::%s' % (hely, th(hely, szavak) if szavak else sef)]
        proba = 'hibas::%s::gepi' % (hely + '; Ézs 33:12' if n == '6' else hely)
        cimke = '%s%s' % (DONTES[n], '; az új alak két tanú szerint, D62' if n in KET_TANU else '')
        if n in KET_LEPES:
            kozep = ' '.join(reversed(r['regi'].split(' ')))
            lepesek = [('a', r['regi'], kozep, 'szorend', 'a rend; ', cimke),
                       ('b', kozep, uj, 'betucsere', 'a betű; ', 'D62, két tanú' if n == '5' else 'DT-F241ksc' + cimke[len(DONTES[n]):])]
        else:
            lepesek = [('', r['regi'], uj, ok, '', cimke)]
        for ut, kulcs, mezo in celok:
            for jel, regi_, uj_, ok_, mi, dt in lepesek:
                fel(ut, kulcs, mezo, regi_, uj_, ok_, tanuk, '1355/%s%s (%s): %s%s' % (n, jel, dt, mi, indok),
                    'KI16.7 #1355 %s. sor' % n, proba)

    # D93 (a szerkesztő, 2026-12-24): a két Thayer-magyarázat, az ő szövegével
    kulcs = 'szotar=Thayer|strong=G2671|entry_id=G2671|jelentes_szam=sz2|mezo=forditas_hu'
    d93 = 'helyreállított szórend; a tanúk az értelmet igazolják, nem a Thayer szavait'
    fel(FORD, kulcs, 'forditas_hu', be['37']['regi'], 'szemben az εὐλογία szóval (l. ott)', 'forditas',
        ['TAGNT::Jak 3:10::igazol::εὐλογία καὶ κατάρα', 'KAROLI::Jak 3:10::igazol::áldás és átok'],
        '1355/37 (D93): ' + d93, 'KI16.7 #1355 37. sor',
        'hibas::Jak 3:10::nem_keresheto: magyar mondat, nem héber szó változik')
    fel(FORD, kulcs, 'forditas_hu', be['38']['regi'],
        'közel ahhoz, hogy Isten megátkozza, azaz hogy a terméketlenségnek adja át', 'forditas',
        ['TAGNT::Zsid 6:8::igazol::κατάρας ἐγγύς', 'KAROLI::Zsid 6:8::igazol::közel van az átokhoz'],
        '1355/38 (D93): ' + d93, 'KI16.7 #1355 38. sor',
        'hibas::Zsid 6:8::nem_keresheto: magyar mondat, nem héber szó változik')

    # D94 (a szerkesztő, 2026-12-24): a szótár adata marad, a magyar szövegbe megjegyzés kerül
    fel(*bdb('H8034', '2')[1], '1Móz 32:9 és máshol',
        '1Móz 32:9 [helyesen 32:28; a héber számozásban 32:29] és máshol', 'igehely',
        ['TAHOT::1Móz 32:28::igazol::%s' % th('1Móz 32:28', 'שמך'), 'KAROLI::1Móz 32:28::igazol::a te neved',
         sefaria('H8034', 'Gn 32:9', 'nem_dont')],
        '1355/2, 36, 40 helyett (D94): helyesbítő megjegyzés; a szótár adata marad (a Sefaria is 32:9-et ír), az angol cella nem '
        'változik', 'KI16.7 D94', 'hibas::1Móz 32:9::nem_keresheto: nem héber szó változik, a hivatkozás mellé megjegyzés kerül')

    # a két lap ismert helyei
    en, hu = bdb('H2403', '5')
    for cel in (en, hu):
        fel(*cel, 'ח׳ מגני', 'מפני ח׳', 'szorend',
            [sefaria('H2403', 'מפני ח׳'), 'TAHOT::Zsolt 38:4::igazol::%s' % th('Zsolt 38:4', 'מפני חטאתי')],
            'ismert hely: H2403 sz5, Zsolt 38:4: szórend, és a פ, נ helyén álló ג, נ', 'KI16.7 H2403 sz5',
            'hibas::Zsolt 38:4::gepi')
    for cel, regi, uj in ((en, 'Job 13:23; Job 14:23;', 'Job 13:23 (twice in verse);'),
                          (hu, 'Jób 13:23; Jób 14:23;', 'Jób 13:23 (a versben kétszer);')):
        fel(*cel, regi, uj, 'igehely',
            [sefaria('H2403', 'Jb 13:23(×2)'), 'TAHOT::Jób 13:23::igazol::%s' % th('Jób 13:23', 'חטאות')],
            'ismert hely: H2403, Jób 14:23: nincs ilyen vers; a „13:23, kétszer” jelölés torzult (F241_TAKARITAS_NYOM)',
            'KI16.7 H2403 sz5', 'hibas::Jób 13:23::nem_keresheto: a Jób 14:23 nem létezik')
    en, hu = bdb('H2403', '7')
    for cel, konyv in ((en, 'Psa'), (hu, 'Zsolt')):
        c = T.cella(*cel)
        i = c.index(' 51:4;')
        elotte = c[c.rindex(' ', 0, c.rindex(' ', 0, i)) + 1:i]
        fel(*cel, elotte + ' 51:4;', '%s %s 51:4;' % (elotte, konyv), 'igehely',
            [sefaria('H2403', 'ψ 51:4'), 'TAHOT::Zsolt 51:4::igazol::%s' % th('Zsolt 51:4', 'מחטאתי טהרני')],
            'ismert hely: H2403 sz7: a zsoltár könyvneve kimaradt, a szám a Nehémiásé lett', 'KI16.7 H2403 sz7',
            'hibas::Zsolt 51:4::nem_keresheto: nem héber szó változik, a könyvnév pótlása')
    en, hu = bdb('H7121', '20')
    for cel, regi, uj in ((en, '1 Kings 19:26', '1 Kings 1:9, 26'), (hu, '1Kir 19:26', '1Kir 1:9, 26')):
        fel(*cel, regi, uj, 'igehely',
            [sefaria('H7121', '1 K 1:9, 26'), 'TAHOT::1Kir 1:9::igazol::%s' % th('1Kir 1:9', 'יקרא')],
            'ismert hely: H7121 sz20: nem létező vers, két hivatkozás olvadt össze (F241_TAKARITAS_NYOM)', 'KI16.7 H7121 sz20',
            'hibas::1Kir 1:9::nem_keresheto: az 1Kir 19:26 nem létezik')

    os.makedirs(os.path.dirname(KI), exist_ok=True)
    with open(KI, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# GENERÁLT: naplok/KI16_7_ELOKESZITES/csere_keszit.py — kézzel nem szerkesztendő; beírás a B, a C és a KI23.7 '
                'listája UTÁN; lánc: ki16_7\n')
        f.write('# proveniencia: scope=a #1355 14 héber helye, D93, D94, a két lap ismert helyei | forras=KI16_7_1355_besorolas.tsv + '
                'a --gyoker munkafa táblái | ts=%s\n' % TS)
        f.write('\n'.join('\t'.join(s) for s in [FEJ] + ki) + '\n')
    def csoport(indok):
        return 'ismert hely' if indok.startswith('ismert hely') else next((d for d in ('D93', 'D94') if '(%s)' % d in indok), '1355 héber')
    cs = collections.Counter(csoport(r[8]) for r in ki)
    print('csere: %d | %s | cella: %d' % (len(ki), dict(cs), len({tuple(r[:3]) for r in ki})))


if __name__ == '__main__':
    main()
