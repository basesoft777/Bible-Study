"""F99 M2: a BDB igehely-hivatkozásainak feloldása (bdb_szelet.hivatkozasok, csomopont_savok, jelentespont) és a vers → jelentés tábla
(adat/bdb_vers_jelentes.tsv, bdb_vers_jelentes.py). A szabályok: DT-F99a (felhasználó, 2026-10-15). Csak olvas.

Futtatás: python eszkozok/teszt_futtat.py --fajl teszt_bdb_vers_jelentes (vagy közvetlenül; DB nem kell).
"""
import os
import sys
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)

import bdb_szelet as B  # noqa: E402
import bdb_vers_jelentes as V  # noqa: E402


def sor(sorok, **kw):
    i = {k: n for n, k in enumerate(V.FEJ)}
    return [s for s in sorok if all(s[i[k]] == v for k, v in kw.items())]


class Hivatkozasok(unittest.TestCase):
    def test_kiirt_orokolt_folytatas(self):
        h = B.hivatkozasok('H9999. x אב noun father; — 1. father Gen 18:18, 25; 22:18 (P) Exod 4:2.')
        self.assertEqual([(x['konyv'], x['c'], x['v'], x['konyv_mod']) for x in h],
                         [('1Móz', 18, 18, 'kiirt'), ('1Móz', 18, 25, 'folytatas'), ('1Móz', 22, 18, 'orokolt'), ('2Móz', 4, 2, 'kiirt')])

    def test_tartomany_utani_folytatas(self):
        # DT382 (A): a tartomány („-25”) után álló folytatás („, 26”) sor lesz; a tartományt nem bontja ki
        h = B.hivatkozasok('H9999. x אב noun call 1Kin 18:24-25, 26; 2Kin 5:11; 4:25-26 x.')
        self.assertEqual([(x['konyv'], x['c'], x['v'], x['konyv_mod'], x['nyers']) for x in h],
                         [('1Kir', 18, 24, 'kiirt', '1Kin 18:24'), ('1Kir', 18, 26, 'folytatas', ', 26'),
                          ('2Kir', 5, 11, 'kiirt', '2Kin 5:11'), ('2Kir', 4, 25, 'orokolt', '4:25')])
        h = B.hivatkozasok('H9999. x אב noun Gen 18:18-19, 25-26; 22:18.')
        self.assertEqual([(x['c'], x['v'], x['konyv_mod']) for x in h], [(18, 18, 'kiirt'), (18, 25, 'folytatas'), (22, 18, 'orokolt')])
        # a tartomány utáni „, 1 Samuel” „1”-e könyvnév, nem folytatás
        h = B.hivatkozasok('H9999. x אב noun so 16:8-9, 1 Samuel 21:16 x.')
        self.assertEqual([(x['konyv'], x['c'], x['v']) for x in h], [(None, 16, 8), ('1Sám', 21, 16)])

    def test_folytatas_nem_indul_kiirt_hivatkozas_elejen(self):
        # F102 (g): tartomány nélkül sem folytatás a következő kiírt hivatkozás kezdő száma („2Chr 10:19, 2 Chronicles 10:20”, H1004:
        # a „2” könyvnév; a javítás előtt hamis 2Krón 10:2 sor)
        h = B.hivatkozasok('H9999. x אב noun 1Kin 12:19 = 2Chr 10:19, 2 Chronicles 10:20 x.')
        self.assertEqual([(x['konyv'], x['c'], x['v'], x['konyv_mod']) for x in h],
                         [('1Kir', 12, 19, 'kiirt'), ('2Krón', 10, 19, 'kiirt'), ('2Krón', 10, 20, 'kiirt')])
        # a valódi folytatás változatlan
        h = B.hivatkozasok('H9999. x אב noun 2Chr 10:19, 21; 11:2.')
        self.assertEqual([(x['c'], x['v'], x['konyv_mod']) for x in h], [(10, 19, 'kiirt'), (10, 21, 'folytatas'), (11, 2, 'orokolt')])

    def test_sigla_tapadt_kiszurendo_nemi_tanu_bibliai(self):
        h = B.hivatkozasok('H9999. x אב noun masculine^Gen 1:27 man (see Wetzst in De^Job 34:36), Gen 2:7.')
        ok = {(x['konyv'], x['c'], x['v']): x['okkod'] for x in h}
        self.assertEqual(ok[('1Móz', 1, 27)], '')
        self.assertEqual(ok[('Jób', 34, 36)], 'sigla_tapadt')
        self.assertEqual(ok[('1Móz', 2, 7)], '')
        h = B.hivatkozasok('H0226. oth אוֺת noun masculine_79 ^Exod 4:8 (feminine).')
        self.assertEqual(h[0]['okkod'], '')

    def test_nem_bibliai_es_utana_orokolt(self):
        h = B.hivatkozasok('H9999. x אב noun so Late Hebrew Yoma 5:1; 6:2.')
        self.assertTrue(all(x['okkod'] == 'nem_bibliai' for x in h), h)

    def test_egyfejezetes_konyv(self):
        h = B.hivatkozasok('H9999. x אב noun Obad 8; Obadiah 13.')
        self.assertEqual([(x['konyv'], x['c'], x['v']) for x in h], [('Abd', 1, 8), ('Abd', 1, 13)])

    def test_egyfejezetes_konyv_atugrasa_oroklesnel(self):
        # F102 (b), seed-101 M092: az Abdiás után a nem 1. fejezetű könyv nélküli hely az Abdiás előtti könyvet örökli, okkóddal
        h = B.hivatkozasok('H9999. x אב noun 2Chr 17:2; compare 34:6; Obadiah 19; hence alone 31:1; 32:5; Obad 1:4.')
        self.assertEqual([(x['konyv'], x['c'], x['v'], x['konyv_mod'], x['okkod']) for x in h],
                         [('2Krón', 17, 2, 'kiirt', ''), ('2Krón', 34, 6, 'orokolt', ''), ('Abd', 1, 19, 'kiirt', ''),
                          ('2Krón', 31, 1, 'orokolt', 'orokles_egyfejezetes'), ('2Krón', 32, 5, 'orokolt', 'orokles_egyfejezetes'),
                          ('Abd', 1, 4, 'kiirt', '')])
        # egyfejezetes könyv előtt nincs más könyv: nincs átugrás (a generátor `orokles_hibas`-ra teszi)
        h = B.hivatkozasok('H9999. x אב noun Obadiah 6, 49:18.')
        self.assertEqual([(x['konyv'], x['okkod']) for x in h], [('Abd', ''), ('Abd', '')])

    def test_nincs_elozmeny(self):
        h = B.hivatkozasok('H9999. x אב noun see 4:5.')
        self.assertEqual((h[0]['konyv'], h[0]['okkod'], h[0]['konyv_mod']), (None, 'nincs_elozmeny', 'feloldhatatlan'))

    def test_zarojelbeli_nem_bibliai_nem_oroklodik_kifele(self):
        # F99 M2 vak minta (M040, M210): a zárójelen belüli nem bibliai könyvjelölő után a zárójel előtti könyv folytatódik
        h = B.hivatkozasok('H9999. x אב noun masculine^Ezek 24:4 piece (Ecclus אב Ecclesiasticus 50:12a); — absolute 24:4; 24:6.')
        ok = [(x['nyers'], x['konyv'], x['okkod']) for x in h]
        self.assertEqual(ok[1][2], 'nem_bibliai')
        self.assertEqual(ok[2:], [('24:4', 'Ez', ''), ('24:6', 'Ez', '')])
        h = B.hivatkozasok('H9999. x אב noun masculine^Num 10:14 standard (compare also Di 2:2); construct 2:3 7t.')
        self.assertEqual([(x['nyers'], x['okkod']) for x in h][1:], [('Di 2:2', 'nem_bibliai'), ('2:3', '')])

    def test_kozvetlen_szerzo_sigla_tapadt(self):
        # F99 M2 vak minta (M006, M036, M115, M128, M201, M204): a közvetlenül előtte álló szerző^mű sigla tapadt; a lezárt megjegyzés,
        # a szövegtanú, a könyvrész („Isa^2”) és a forráskritikai „R^D” nem
        def ok(t):
            return [x['okkod'] for x in B.hivatkozasok('H9999. x אב noun ' + t)]
        self.assertEqual(ok('loan-word, Schr^COT Gen 2:8; Schr^COT on Neh 1:1; see Schr^ib. 24:1; compare Fl^De Job 6:2.'),
                         ['sigla_tapadt'] * 4)
        # DT-F99j (seed-100): a megnevezett kommentár-siglák listája (`sigla_lista`), egy tagmondatban a hellyel; a Targum (ᵑ7)
        # szövegtanú, nincs a listán (felhasználó, 2026-10-15) — a sigla melletti sorokról a generátorban a TAHOT dönt (DT-F99k)
        self.assertEqual(ok('cuneiform KG^121 COT on Josh 17:11; compare Bae^l.c. Dr on 2Sam 8:3; so ᵑ7^Jer כ ׳הֵי Gen 26:4.'),
                         ['sigla_lista', 'sigla_lista', 'sigla_kozel'])
        # F102 (c), M223: a lezárt zárójeles megjegyzésben álló sigla („(MI^10) Jer 48:1”) után a hely bibliai, nem sigla-sor
        self.assertEqual(ok('in Moab (MI^10) Jer 48:1; compare Dr^Amos 4:9: Exod 10:13; Schr^COT Glossary and Isa 46:1.'),
                         ['', 'sigla_tapadt', 'sigla_kozel', 'sigla_kozel'])
        # ezek a közeli-sigla szabály alá esnek (bizonytalan, a táblában maradnak), a tapadt alá nem; a lezárt zárójel után (F102 (c),
        # M223: „(Kö^ii.l,74) Jer 6:13”, „(both R^D), Jer 6:24”, „Josh 23:7 (R^D), compare Hosea 2:19”) bibliai
        self.assertEqual(ok('suffix (Kö^ii.l,74) Jer 6:13; (both R^D), Jer 6:24; ᵐ5^B Ezra 10:21; Isa^3 Isa 50:9; (compare R^D Josh 13:22).'),
                         ['', '', 'sigla_kozel', 'sigla_kozel', 'sigla_kozel'])
        self.assertEqual(ok('use forbidden Exod 23:13 (E), Josh 23:7 (R^D), compare Hosea 2:19; Psa 16:4.'), ['', '', '', ''])

    def test_nem_bibliai_jelolorol_oroklodo_konyv(self):
        # F102 (c), H2623: a nem bibliai jelölő (2 Macc) után a könyv nélküli hely jelöltje a jelölő előtti utolsó bibliai könyv
        # (`alt_konyv`); a generátor TAHOT-igazolással dönt
        h = B.hivatkozasok('H9999. x אב noun Psalm 52:11; see 1Macc 2:42; 7:13; 2 Macc 14:6; so perhaps 116:15.')
        self.assertEqual([(x['nyers'], x['okkod'], x.get('alt_konyv')) for x in h][1:],
                         [('1Macc 2:42', 'nem_bibliai', None), ('7:13', 'nem_bibliai', 'Zsolt'), ('2 Macc 14:6', 'nem_bibliai', None),
                          ('116:15', 'nem_bibliai', 'Zsolt')])


class Jelentespont(unittest.TestCase):
    def test_alpont_es_fej(self):
        t = 'H9999. x אב noun father; — Gen 1:1; — 1 morning: a. of end Exod 10:13. b. of dawn Gen 29:25. 2 morrow Exod 16:19.'
        r = B.szeletel(t, 'אב')
        sav = B.csomopont_savok(t, r)
        pont = {(x['c'], x['v']): B.jelentespont(x['poz'], sav)[1] for x in B.hivatkozasok(t)}
        self.assertEqual(pont[(1, 1)], 'fej')
        self.assertEqual(pont[(10, 13)], '-/1/a')
        self.assertEqual(pont[(29, 25)], '-/1/b')
        self.assertEqual(pont[(16, 19)], '-/2')

    def test_szogletes_zarojel_utani_sorszam(self):
        # F123 (H7585): a „[…] 4 …” — a szögletes zárójellel záruló szakasz utáni szám is jelentés-sorszám
        t = 'H9999. x אב noun pit; 1 the pit Gen 1:1. 2 depth: a. of x Exod 10:13. b. [y; so Psa 88:4.] 3 figurative Isa 57:9.'
        r = B.szeletel(t, 'אב')
        sav = B.csomopont_savok(t, r)
        pont = {(x['c'], x['v']): B.jelentespont(x['poz'], sav)[1] for x in B.hivatkozasok(t)}
        self.assertEqual(pont[(88, 4)], '-/2/b')
        self.assertEqual(pont[(57, 9)], '-/3')


class SzerkezetJavitas(unittest.TestCase):
    """F99 M2: a pont nélküli angol személyszám és a könyvnév része nem jelentés-sorszám; a „2 2nd son” jelölő (aranyminta 2.3/1–2)."""

    @classmethod
    def setUpClass(cls):
        cls.en, cls.lem = {}, {}
        for d in V.tsv_sorok(V.BDB_EN):
            if d['Strong_padded'] in ('H3615', 'H0776', 'H4908', 'H0029', 'H5022', 'H0157', 'H1157', 'H1961', 'H1285', 'H2764', 'H5030',
                                      'H3117', 'H6086', 'H3581', 'H2490', 'H2803', 'H1419', 'H3220'):
                cls.en[d['Strong_padded']] = d['Teljes_szocikk']

    def jelek(self, s, torzs=None):
        r = B.szeletel(self.en[s])
        for t in r['torzsek']:
            if torzs is None or t['nev'] == torzs:
                return [(j['jel'], [a['jel'] for a in j['al']]) for j in t['jelentesek'] if j['jel']]

    def test_szemelyszam_nem_jelolo(self):
        self.assertEqual(self.jelek('H3615', 'Qal'), [('1', ['a', 'b', 'c', 'd']), ('2', ['a', 'b', 'c'])])
        self.assertTrue(B.szeletel(self.en['H0157'])['torzsek'][0]['jelentesek'][1]['szoveg'].startswith('human love'))

    def test_valodi_tobbes_jelentes_marad(self):
        self.assertIn(('5', []), self.jelek('H0776'))                           # „5 plural אֲרָצוֺת is almost wholly late”
        self.assertIn('3', [j for j, _ in self.jelek('H4908')])                 # „3 plural מִשְׁכָּנוֺת, dwellings”

    def test_konyvnev_szama_nem_jelolo_es_sorszamnev(self):
        self.assertEqual(self.jelek('H5022'), [])                                # „1 Kings 21”
        self.assertTrue(B.szeletel(self.en['H1157'])['torzsek'][0]['jelentesek'][0]['szoveg'].startswith('literal'))   # „1 plural …, Amos 9:10”
        self.assertEqual([j for j, _ in self.jelek('H0029')], [str(i) for i in range(1, 9)])   # „2 Chronicles 13:23. 2 2nd son”

    # F99 M2, a vak minta eltérései (naplok/BDB_SZELETELO_M0.md 9.5)
    def test_fo_tagolas_romai_szakaszai(self):
        # H1961: „I. 1. a. Fall out … above II. Come into being … III. Be” — a Qal-ban, a törzs öröklődik; H1285: I./II./III. glosszával
        sz = [(x['jel'], [t['nev'] for t in x['torzsek']]) for x in B.szeletel(self.en['H1961'])['szakaszok']]
        self.assertEqual(sz[:3], [('I', ['Qal']), ('II', ['Qal']), ('III', ['Qal'])])
        self.assertEqual([x['jel'] for x in B.szeletel(self.en['H1285'])['szakaszok']], ['I', 'II', 'III'])
        # H2803: „Qal … I. of man: 1 … II. of God: 1 … Niph`al …” — a tagolás a Qal-on belüli; a Niph`al a fő címszó törzse
        r = B.szeletel(self.en['H2803'])
        self.assertEqual([t['nev'] for t in r['torzsek']], ['Qal', "Niph'al", "Pi'el", "Hithpa'el"])   # a Pe`al az arámi חֲשַׁב szakasza
        self.assertEqual([(x['jel'], [t['nev'] for t in x['torzsek']]) for x in r['szakaszok']][:2], [('I', ['Qal']), ('II', ['Qal'])])

    def test_fejleci_glossza_szamozasa_nem_szerkezet(self):
        # H2764: „1 devoted thing. 2 devotion, ban; — … — thing devoted to ׳י: 1 thing hostile …”
        self.assertTrue(B.szeletel(self.en['H2764'])['torzsek'][0]['jelentesek'][0]['szoveg'].startswith('thing hostile'))

    def test_kimaradt_jelolok(self):
        self.assertEqual([j for j, _ in self.jelek('H5030')], ['1', '2', '3'])        # „… see חתם 2 false prophets”
        self.assertEqual([j for j, _ in self.jelek('H3117')], [str(i) for i in range(1, 8)])   # „… 7g below 4 Plural days”
        # „— 1 (c. 150 t.) a. a standing tree … 2 (approximately 175 times …) a. wood” (seed-100 M161)
        self.assertEqual(self.jelek('H6086')[:2], [('1', ['a', 'b', 'c']), ('2', ['a', 'b', 'c', 'd', 'e', 'f'])])
        self.assertEqual([j for j, _ in self.jelek('H1419')], [str(i) for i in range(1, 11)])  # „— great, 1 in magnitude”
        self.assertEqual([j for j, _ in self.jelek('H3220')], [str(i) for i in range(1, 10)])  # „especially 1 Mediterranean”

    def test_cimszo_alakvaltozattal(self):
        # H3581: „II. כֹּחַ and (Dan 11:6) כּוֺחַ noun masculine” — egy II. szakasz, az alakváltozat nem nyit újat
        sz = B.szeletel(self.en['H3581'])['szakaszok']
        self.assertEqual([x['jel'] for x in sz], ['II'])
        self.assertEqual([j['jel'] for j in sz[0]['torzsek'][0]['jelentesek']][:3], ['1', '2', '3'])

    def test_homonima_utalas_nem_jelolo(self):
        # H2490 II: „Polel Participle from 1. חוּל dancers” — homonima-utalás, nem jelentés-sorszám
        ii = [x for x in B.szeletel(self.en['H2490'])['szakaszok'] if x['jel'] == 'II'][0]
        self.assertEqual([j['jel'] for t in ii['torzsek'] for j in t['jelentesek'] if j['jel']], [])


class Seed100Javitas(unittest.TestCase):
    """F99 M2 (felhasználó, 2026-10-15): a seed-100 jóváhagyott szeletelő-hibái (naplok/BDB_SZELETELO_M2_seed100_iteletek.md) — a hely
    jelentéspontja (címke, útvonal) a mai szeletelővel. A címke DT-F99i szerint „<homonima>§<rész>”."""
    ESETEK = [
        ('M037', 'H8438', 832, 'h:תולעת', '-/2'),        # jelöletlen második címszó két alakkal
        ('M052', 'H7832', 497, '', 'Qal/1/a'),           # „QalPerfect” (OCR)
        ('M065', 'H7704', 2649, '', '-/1/f'),            # prezentációs „שׂ” a címszóban
        ('M076', 'H2022', 10988, '', '-/1/m'),           # OCR: „l.” → „1”, „m.” → „masculine”
        ('M098', 'H9005', 29478, '', '-/5/g'),           # „29:5 a. 6 b” nem jelölő
        ('M100', 'H9003', 2098, 'I§I', '-/2'),           # fej nélküli betű-szócikk, fő tagolás
        ('M105', 'H0905', 961, 'II', '-/1/b'),           # „II. בָּ֑ד בַּד, noun” a címszó, nem az utaló „III.”
        ('M114', 'H5973', 10544, 'h:מעם', '-/-/a'),     # szófaj nélküli alcímszó „מֵעִם_72”
        ('M129', 'H0389', 667, '', '-/1'),               # fejléc-összefoglaló gondolatjel nélkül
        ('M149', 'H4911', 1061, 'II', 'Qal/-'),          # prezentációs „שׁ” a II. címszóban
        ('M161', 'H6086', 2423, '', '-/2/a'),            # „2 (approximately 175 times …)”
        ('M195', 'H6331', 921, '', "Hiph'il/1/b"),       # „verb Hiph`il” a fejlécben
        ('M210', 'H0758', 685, '', '-/4/a'),             # „3 1Chr 2:23” jelölő
        ('M240', 'H1138', 100, '', '-/1/a'),             # „proper name, masculine 1. Levites”
    ]

    @classmethod
    def setUpClass(cls):
        kell = {e[1] for e in cls.ESETEK}
        cls.en = {d['Strong_padded']: d['Teljes_szocikk'] for d in V.tsv_sorok(V.BDB_EN) if d['Strong_padded'] in kell}
        cls.lem = {}
        with open(V.STRONG_SZOTAR, encoding='utf-8') as f:
            for i, l in enumerate(f):
                m = l.rstrip('\n').split('\t')
                if i and len(m) > 1 and m[0] in kell:
                    cls.lem.setdefault(m[0], m[1])

    def test_jelentespontok(self):
        for az, st, poz, cimke, ut in self.ESETEK:
            with self.subTest(az=az):
                t = self.en[st]
                r = B.szeletel(t, self.lem.get(st, ''))
                self.assertEqual(B.jelentespont(poz, B.csomopont_savok(t, r), B.szakasz_savok(t, r)), (cimke, ut))


class Tabla(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sorok, _ = V.general('2026-10-15', ['H1242', 'H0006', 'H0015', 'H0196', 'H0226', 'H6666', 'H5591', 'H8079', 'H5704',
                                                      'H8641', 'H0068', 'H1802', 'H0113', 'H8034', 'H7585', 'H1004', 'H0669',
                                                      'H6215', 'H8478', 'H2623', 'H4912'])

    def test_minden_sorban_jelentespont_feloldasi_mod_es_proveniencia(self):
        i = {k: n for n, k in enumerate(V.FEJ)}
        for s in self.sorok:
            self.assertEqual(len(s), len(V.FEJ))
            self.assertTrue(s[i['utvonal']], s)
            self.assertIn(s[i['konyv_feloldas']], ('kiirt', 'orokolt', 'folytatas', 'feloldhatatlan'))
            self.assertTrue(s[i['proveniencia']].startswith('scope=%s | forras=bdb_vers_jelentes.py (fejléc) | ts=' % s[0]), s)
            self.assertNotIn('@', s[i['proveniencia']])          # DT-F99g: a kód-hash csak a fejlécben
            self.assertNotIn('manual', s[i['proveniencia']])
            if s[i['szurt']] == '1':
                self.assertEqual(s[i['karoli_vers']], '')

    def test_h1242_atkulcsolas_es_alpont(self):
        x = sor(self.sorok, strong='H1242', nyers='Lev 6:2')[0]
        i = {k: n for n, k in enumerate(V.FEJ)}
        self.assertEqual((x[i['mt_vers']], x[i['karoli_vers']], x[i['vers_feloldas']], x[i['utvonal']]),
                         ('3Móz 6:2', '3Móz 6:9', 'atkulcsolt', '-/1/a'))

    def test_tagolatlan_szocikk(self):
        x = sor(self.sorok, strong='H0196')[0]
        self.assertEqual(x[V.FEJ.index('utvonal')], 'tagolatlan')
        self.assertEqual(x[V.FEJ.index('karoli_vers')], 'Zak 11:15')

    def test_orokles_nem_letezo_fejezetre_tahot_kapuval(self):
        # seed-100 M013: „Malachi 3:20 … 5:9; … 143:1” — a Malakiásnak nincs 143. fejezete: a Malakiás nem öröklődik; F202.3 (C5,
        # N141): a korábban kiírt könyvek közül az elsőre oldódik, amelynek versében a TAHOT a Strong-számot hordozza (Zsolt 143:1)
        i = {k: n for n, k in enumerate(V.FEJ)}
        x = sor(self.sorok, strong='H6666', nyers='143:1')[0]
        self.assertEqual((x[i['konyv_feloldas']], x[i['mt_vers']], x[i['okkod']], x[i['szurt']]),
                         ('orokolt', 'Zsolt 143:1', '', '0'))
        # F241-KU28.9 (sef_opus_bdb-19174): a „people 5:9” helyre a 2. adag beírta a kiesett „Psa” könyvnevet, így a 143:1 közvetlenül a
        # Zsoltárokból öröklődik; a TAHOT-kapus öröklés valós adaton a H1732 „132:17” helyén áll tovább
        x = sor(V.general('2026-10-15', ['H1732'])[0], strong='H1732', nyers='132:17')[0]
        self.assertEqual((x[i['konyv_feloldas']], x[i['mt_vers']], x[i['okkod']], x[i['szurt']]),
                         ('orokolt', 'Zsolt 132:17', 'orokles_tahot', '0'))
        # a TAHOT-igazolás nélküli hely bizonytalan marad (H0343 „Obadiah 13 … || צָרה יוֺם 46:12”: a BDB itt a párhuzamos
        # kifejezés versére utal, a Strong-szám az Abd 1:12-ben nem áll)
        for x in sor(V.general('2026-10-15', ['H0343'])[0], strong='H0343', nyers='46:12'):
            self.assertEqual((x[i['konyv_feloldas']], x[i['mt_vers']], x[i['okkod']]), ('feloldhatatlan', '', 'orokles_hibas'))

    def test_orokles_tahot_egyseg(self):
        versek = {'Mal': {3: {20}}, 'Zsolt': {143: {1}}, 'Abd': {1: set(range(1, 22))}, 'Jer': {49: {18}}}
        osz = set(versek)
        h = {'c': 143, 'v': 1, 'korabbi_konyvek': ('Mal', 'Zsolt')}
        self.assertEqual(V.orokles_tahot(h, 'H6666', lambda k, c, v: k == 'Zsolt', versek, osz), ('Zsolt', 143, 1))
        self.assertIsNone(V.orokles_tahot(h, 'H6666', lambda k, c, v: False, versek, osz))
        # az egyfejezetes könyv 1:v verse előbb, mint a korábbi könyv azonos számú verse
        h = {'c': 49, 'v': 18, 'egyfej_konyv': 'Abd', 'korabbi_konyvek': ('Jer',)}
        self.assertEqual(V.orokles_tahot(h, 'H6215', lambda k, c, v: True, versek, osz), ('Abd', 1, 18))

    def test_forras_hiba_okkod(self):
        # seed-100 M006: a forrás „Joel 1:4, 12”-t ír (a szó a Jón 1:4-ben áll); F241-D20 (D20-KONYVFELOLDAS): a 2.31 kézi hivatkozás-javítása
        # (Joel → Jón) a tábla versét javítja, az okkód a forrás hibáját és a javítást is jelzi
        i = {k: n for n, k in enumerate(V.FEJ)}
        x = sor(self.sorok, strong='H5591', poz='422')[0]
        self.assertEqual((x[i['mt_vers']], x[i['okkod']], x[i['szurt']]), ('Jón 1:4', 'forras_hiba,forras_javitas', '0'))

    def test_forras_javitas_kezi_sorbol(self):
        # DT381 (a): a 2.31 hivatkozas_kezi sora (H8034 „26:35” → 26:25) a feloldott verset javítja; a nyers a forrás alakja
        i = {k: n for n, k in enumerate(V.FEJ)}
        x = sor(self.sorok, strong='H8034', nyers='26:35')[0]
        self.assertEqual((x[i['mt_vers']], x[i['karoli_vers']], x[i['okkod']], x[i['szurt']], x[i['utvonal']]),
                         ('1Móz 26:25', '1Móz 26:25', 'forras_javitas', '0', '-/3'))
        self.assertFalse(sor(self.sorok, strong='H8034', karoli_vers='1Móz 26:35'))

    def test_forras_javitas_konyvvel(self):
        # F202.4 (N102): H1004 „1Kin 12:19 2Chr 10:19, 2 Chronicles 10:20; 2 Chronicles 10:26; 13:2; 14:8” → 1Kir 12:20, 26; 13:2;
        # 14:8 (a 2.31 kézi sorai könyvvel); a korábbi „2Kin 10:24-25, 26” folytatás („, 26”) érintetlen
        i = {k: n for n, k in enumerate(V.FEJ)}
        got = [(x[i['nyers']], x[i['karoli_vers']], x[i['okkod']]) for x in sor(self.sorok, strong='H1004')
               if 'forras_javitas' in x[i['okkod']]]
        self.assertEqual(got, [('2 Chronicles 10:20', '1Kir 12:20', 'forras_javitas'),
                               ('2 Chronicles 10:26', '1Kir 12:26', 'forras_javitas'),
                               ('13:2', '1Kir 13:2', 'forras_javitas'), ('14:8', '1Kir 14:8', 'forras_javitas')])
        self.assertEqual([x[i['karoli_vers']] for x in sor(self.sorok, strong='H1004', nyers=', 26')
                          if x[i['mt_vers']] == '2Kir 10:26'], ['2Kir 10:26'])

    def test_h7585_negyedik_pont_es_kezi_javitas(self):
        # F123: a 4. pont („NT.] 4 ׳שׁ figurative …”) példái a -/4 alatt, nem a -/3/b-ben; a „Prov 25:11” → Péld 15:11 (2.31 kézi sor)
        i = {k: n for n, k in enumerate(V.FEJ)}
        for vers in ('Ézs 57:9', 'Hós 13:14', 'Ézs 26:19'):
            self.assertEqual([x[i['utvonal']] for x in sor(self.sorok, strong='H7585', karoli_vers=vers) if x[i['utvonal']] != 'fej'],
                             ['-/4'], vers)
        x = sor(self.sorok, strong='H7585', nyers='Prov 25:11')[0]
        self.assertEqual((x[i['karoli_vers']], x[i['okkod']], x[i['utvonal']]), ('Péld 15:11', 'forras_javitas', '-/3/b'))

    def test_tartomany_utani_folytatas_a_tablaban(self):
        # DT382 (A): „1Kin 18:24-25, 26” → a 18:26 sor (folytatas); a 18:25 (tartomány) nem
        x = sor(self.sorok, strong='H8034', karoli_vers='1Kir 18:26')
        self.assertEqual([(s[V.FEJ.index('nyers')], s[V.FEJ.index('konyv_feloldas')]) for s in x], [(', 26', 'folytatas')])
        self.assertFalse(sor(self.sorok, strong='H8034', karoli_vers='1Kir 18:25'))

    def test_orokles_egyfejezetes_tahot_kapuval(self):
        # F102 (b): seed-101 M092 (H0669 „… Obadiah 19; hence … 31:1”) → 2Krón 31:1 (a TAHOT igazolja)
        i = {k: n for n, k in enumerate(V.FEJ)}
        x = sor(self.sorok, strong='H0669', nyers='31:1')[0]
        self.assertEqual((x[i['konyv_feloldas']], x[i['mt_vers']], x[i['karoli_vers']], x[i['okkod']], x[i['szurt']]),
                         ('orokolt', '2Krón 31:1', '2Krón 31:1', 'orokles_egyfejezetes', '0'))
        # H6215 „Obadiah 6, … 49:18”: a TAHOT a Jer 49:18-ban nem hordozza a szót; F202.3 (N101): a forrás az Abdiás-verset az előző
        # Jeremiás-fejezet számával írja — az Abd 1:18-ban a TAHOT hordozza, ezért oda oldódik
        xs = sor(self.sorok, strong='H6215', nyers='49:18')
        self.assertEqual(len(xs), 3)
        for x in xs:
            self.assertEqual((x[i['konyv_feloldas']], x[i['mt_vers']], x[i['okkod']]), ('orokolt', 'Abd 1:18', 'orokles_tahot'))

    def test_nem_bibliai_utan_tahot_kapuval(self):
        # F102 (c), ELLENOR_F99 12.: H2623 „2 Macc 14:6 …; so perhaps 116:15; 149:1; 149:5; 149:9” → Zsolt (TAHOT-igazolt), a „7:13”
        # (1Makk) szűrt marad; H4912 „1:1”, „1:6” → Péld
        i = {k: n for n, k in enumerate(V.FEJ)}
        for ny, vers in (('116:15', 'Zsolt 116:15'), ('149:1', 'Zsolt 149:1'), ('149:5', 'Zsolt 149:5'), ('149:9', 'Zsolt 149:9')):
            x = sor(self.sorok, strong='H2623', nyers=ny, okkod='orokles_nem_bibliai_utan')
            self.assertEqual([(y[i['mt_vers']], y[i['szurt']], y[i['konyv_feloldas']]) for y in x], [(vers, '0', 'orokolt')], ny)
        x = sor(self.sorok, strong='H2623', nyers='7:13')[0]
        self.assertEqual((x[i['okkod']], x[i['szurt']]), ('nem_bibliai', '1'))
        self.assertEqual(sorted(y[i['mt_vers']] for y in sor(self.sorok, strong='H4912', okkod='orokles_nem_bibliai_utan')),
                         ['Péld 1:1', 'Péld 1:1', 'Péld 1:6'])

    def test_maganyos_ii_fo_tagolas(self):
        # F102 (d), seed-101 M130: H8478 „— 1 as adverb … Ezek 47:1b II. as preposition; … 2 … a. … Hab 3:16” — rész II, -/2/a;
        # a II. előtti rész római szám nélküli (az „I.” nincs kiírva)
        i = {k: n for n, k in enumerate(V.FEJ)}
        x = sor(self.sorok, strong='H8478', poz='3485')[0]
        self.assertEqual((x[i['resz']], x[i['utvonal']]), ('II', '-/2/a'))
        x = sor(self.sorok, strong='H8478', nyers='Gen 49:25')[0]
        self.assertEqual((x[i['resz']], x[i['utvonal']]), ('', '-/1'))

    def test_h1004_nincs_hamis_folytatas(self):
        # F102 (g): „2Chr 10:19, 2 Chronicles 10:20” — a 2Krón 10:2 nem sor (a javítás előtt `folytatas`, sorszam 286)
        i = {k: n for n, k in enumerate(V.FEJ)}
        self.assertFalse([x for x in sor(self.sorok, strong='H1004', mt_vers='2Krón 10:2') if x[i['konyv_feloldas']] == 'folytatas'])
        # a poz 9208 („2 Chronicles 10:20”) külön sor marad; F202.4 (N102): a 2.31 kézi sora 1Kir 12:20-ra javítja
        self.assertEqual([x[i['mt_vers']] for x in sor(self.sorok, strong='H1004', poz='9227')], ['1Kir 12:20'])

    def test_sigla_tahot_szerint(self):
        # F102, DT-F102e (B): a tapadt sigla („De^Job 34:36”) mindig szűrt, akkor is, ha a TAHOT a versben hordozza a szót (אָבִי);
        # a DT-F99k TAHOT-kapuja csak a közeli siglára vonatkozik
        x = sor(self.sorok, strong='H0015', nyers='Job 34:36')[0]
        self.assertEqual((x[V.FEJ.index('okkod')], x[V.FEJ.index('szurt')], x[V.FEJ.index('karoli_vers')]), ('sigla_tapadt', '1', ''))
        # a közeli sigla a TAHOT igazolásával bibliai marad (H1242 „8:26”, Dán 8:26)
        x = sor(self.sorok, strong='H1242', poz='2899')[0]
        self.assertEqual((x[V.FEJ.index('okkod')], x[V.FEJ.index('szurt')], x[V.FEJ.index('karoli_vers')]), ('sigla_igazolt', '0', 'Dán 8:26'))
        # … és szűrt, ha nem („ᵐ5^Lev 11:30”: a שְׂמָמִית nincs a 3Móz 11:30-ban; seed-100 M075)
        x = sor(self.sorok, strong='H8079', nyers='Lev 11:30')[0]
        self.assertEqual((x[V.FEJ.index('okkod')], x[V.FEJ.index('szurt')], x[V.FEJ.index('karoli_vers')]), ('sigla_tapadt', '1', ''))

    def test_karoli_f85_es_tahot(self):
        # DT-F99h (b): az F85 fejezetszintű eltolás-táblája (seed-99 M112: 2Móz 36:6 MT → Károli 36:5) és a nincs_karoli sor azonos
        # számú Károli-versre, ha a TAHOT ott hordozza a szót (karoli_tahot)
        i = {k: n for n, k in enumerate(V.FEJ)}
        x = sor(self.sorok, strong='H8641', poz='1739')[0]
        self.assertEqual((x[i['mt_vers']], x[i['karoli_vers']], x[i['vers_feloldas']]), ('2Móz 36:6', '2Móz 36:5', 'atkulcsolt_f85'))
        x = sor(self.sorok, strong='H0068', poz='3703')[0]
        self.assertEqual((x[i['karoli_vers']], x[i['vers_feloldas']], x[i['okkod']]), ('2Móz 35:33', 'azonos_tahot', 'karoli_tahot'))
        # ELLENOR_F99 1. pont: az Ézs 3 (Károli 3:1 = MT 2:22; MT 3:n → Károli 3:(n+1)); próba: H0113 „Isa 3:1” → Ézs 3:2
        x = [y for y in sor(self.sorok, strong='H0113') if y[i['mt_vers']] == 'Ézs 3:1'][0]
        # DT-F99n: saját vers_feloldas-érték, nem keveredik az F85-ösökkel
        self.assertEqual((x[i['karoli_vers']], x[i['vers_feloldas']], x[i['okkod']]), ('Ézs 3:2', 'atkulcsolt_karoli_szoveg', ''))
        self.assertFalse(any(y[i['vers_feloldas']] == 'atkulcsolt_f85' and y[i['mt_vers']].startswith('Ézs 3:') for y in self.sorok))
        # seed-101 M049: forras_hiba
        x = sor(self.sorok, strong='H1802', poz='521')[0]
        self.assertIn('forras_hiba', x[i['okkod']].split(','))

    def test_ket_romai_szint(self):
        # DT-F99i: „H5704. ad III. עַד … I. preposition … 3 Of degree … Exod 9:7” — homonima III, rész I (seed-100 M019)
        i = {k: n for n, k in enumerate(V.FEJ)}
        x = sor(self.sorok, strong='H5704', nyers='Exod 9:7')[0]
        self.assertEqual((x[i['szakasz']], x[i['resz']], x[i['utvonal']]), ('III', 'I', '-/3'))


def _jelek(t, nyelv='en'):
    return [c['jel'] for c in B._csoportok(t, nyelv)]


class Csoportok(unittest.TestCase):
    """F103 (DT167 (1) (a), (5) (a)): a jelentésen belüli használati csoportok."""

    def test_mondatkezdo_bevezeto_vesszo_utan_nem(self):
        # H3176 Pi`el 2: a vessző utáni „followed by” a jelentés feje, a pontosvessző utáni csoport
        t = 'wait for = hope for, followed by לְ Isa 42:4; followed by ל infinitive Ezek 13:6; followed by אֶל Isa 51:5; absolute hope, Job 6:11.'
        self.assertEqual(_jelek(t), ['followed by', 'followed by', 'absolute'])

    def test_zarojelben_so_also_nem(self):
        t = 'love Gen 22:2 (absolute 3:8 & see below); so 1Sam 1:5; also Psa 1:1; with עַל Gen 2:3; & especially הבקר 5:5.'
        self.assertEqual(_jelek(t), ['with', 'especially'])

    def test_inf_abs_csak_hatarozoszoi(self):
        self.assertEqual(_jelek('finish Gen 1:1; so infinitive absolute adverb 2:2; Infinitive absolute הַבְדֵּל Isa 56:3.'),
                         ['Inf. abs. as adverb'])

    def test_zarojeles_sorozat_ocr_es_gorog(self):
        self.assertEqual(_jelek('in the hand of: -1בְּיַד נָתַן give Gen 27:17; -2into the possession 10:25; especially (3) ביד נתן Josh 6:2; '
                                '(4) בְּיַד נתן Gen 30:35.'), ['(1)', '(2)', '(3)', '(4)'])
        self.assertEqual(_jelek('of direction: (a) Gen 6:4; (β) 35:13; (γ) in אֲשֶׁר אֶל 2:2.'), ['(a)', '(β)', '(γ)'])
        # egyetlen tag nem sorozat
        self.assertEqual(_jelek('of place: (a) Gen 6:4 only.'), [])

    def test_prozai_felsorolas_nem_tagolas(self):
        t = 'according to Sperling, developed from the relative שׁ by (1) the prefixing of a merely prosthetic א, and (2) the addition of ל.'
        self.assertEqual(_jelek(t), [])

    def test_alaklista_nem_kap_csoportot(self):
        # a törzs számozott jelentései előtti alaklista („Perfect …; absolute …”) nem kap csoportot (status absolutus, nem használat)
        r = B.csoport_bont(B.szeletel('H9999. x [אבד] verb Qal Perfect אָבַד Gen 1:1; — 1 perish Gen 3:3; absolute Job 4:4. '
                                      '2 vanish Gen 5:5; with מִן Psa 6:6. Pi`el Perfect אִבֵּד Gen 7:7; absolute אִבֵּד 7:8; — 1 destroy '
                                      'Gen 8:8. 2 kill Gen 9:9.'), 'en')
        csop = {ut: [c['jel'] for c in n.get('csop') or []] for _, ut, n in B.csoport_bejar(r)}
        self.assertEqual(csop.get('Qal/1'), ['absolute'])
        self.assertEqual(csop.get('Qal/2'), ['with'])
        self.assertIn("Pi'el/-", csop)
        self.assertEqual(csop["Pi'el/-"], [])

    def test_magyar_csak_egyezo_sorozatnal(self):
        en = B.csoport_bont(B.szeletel('H9999. x אב noun — 1 day Gen 1:1; especially הבקר 2:2; figurative of end 3:3. '
                                       '2 night Gen 4:4; followed by לְ 5:5; with עַל 6:6.'), 'en')
        hu = B.csoport_bont(B.szeletel('H9999. x אב főnév — 1 nap 1Móz 1:1; különösen הבקר 2:2; képletesen a végről 3:3. '
                                       '2 éjszaka 1Móz 4:4; utána לְ 5:5; עַל-val 6:6.'), 'hu')
        B.csoport_magyar(hu, en)
        csop = {ut: [c['jel'] for c in n.get('csop') or []] for _, ut, n in B.csoport_bejar(hu)}
        self.assertEqual(csop.get('-/1'), ['especially', 'figurative'])
        self.assertEqual(csop.get('-/2'), [])  # a „with + héber” csoportnak nincs magyar bevezetője: a sorozat eltér, nincs bontás

    def test_csoport_savok_utvonal(self):
        t = 'H9999. x אב noun — 1 day Gen 1:1; especially of morning 2:2; opposed to night 3:3. 2 night Gen 4:4.'
        r = B.csoport_bont(B.szeletel(t), 'en')
        sv = B.csoport_savok(t, r)
        s = B.lapit(t)
        self.assertEqual([(x[3], x[4]) for x in sv], [('-/1/+1', 'csoport'), ('-/1/+2', 'csoport')])
        self.assertTrue(s[sv[0][0]:sv[0][1]].startswith('especially of morning'))
        self.assertTrue(s[sv[1][0]:sv[1][1]].startswith('opposed to night'))

    def test_szeletel_kimenete_valtozatlan(self):
        # a bontás kiegészítő: a szeletel() önmagában nem tesz `csop` kulcsot (a lexikon és a 2.29 bemenete változatlan)
        r = B.szeletel('H9999. x אב noun — 1 day Gen 1:1; especially of morning 2:2. 2 night Gen 4:4.')
        self.assertFalse(any('csop' in n for _, _, n in B.csoport_bejar(r)))


class CsoportAranyminta(unittest.TestCase):
    """F103: az aranyminta (adat/bdb_aranyminta.tsv) 184 csoport-sora tesztesetként. A szülő-csomópontonként illesztett jelölő-sorozatban
    csoportszintű hamis határ és hiány nincs; ami eltér, az a szeletelő szerkezeti hibája (a csoport szülője hiányzik vagy rossz),
    és ennek száma nem nőhet a F103 zárómérése fölé (naplok/F103_BDB_TAGOLAS_naplo.md)."""
    SZERKEZETI_HIANY_MAX = 20
    SZERKEZETI_HAMIS_MAX = 18

    @classmethod
    def setUpClass(cls):
        repo = os.path.dirname(os.path.dirname(D))
        cls.arany = []
        fej = None
        with open(os.path.join(repo, 'adat', 'bdb_aranyminta.tsv'), encoding='utf-8', newline='') as f:
            for s in f:
                if s.startswith('#'):
                    continue
                m = s.rstrip('\r\n').split('\t')
                if fej is None:
                    fej = m
                    continue
                cls.arany.append(dict(zip(fej, m)))
        kell = {g['strong'] for g in cls.arany}
        cls.en = {}
        with open(os.path.join(repo, 'konkordancia', 'BDB_teljes_unabridged.tsv'), encoding='utf-8', newline='') as f:
            for s in f:
                k = s[:5]
                if k in kell:
                    m = s.rstrip('\r\n').split('\t')
                    cls.en[m[0]] = m[2]
        cls.lemma = {}
        with open(os.path.join(repo, 'konkordancia', 'Strong_szotar.tsv'), encoding='utf-8', newline='') as f:
            for i, s in enumerate(f):
                m = s.rstrip('\r\n').split('\t')
                if i and not s.startswith('#') and len(m) > 1 and m[0] in kell:
                    cls.lemma.setdefault(m[0], m[1])

    @staticmethod
    def _kulcs(szak):
        import re
        import unicodedata
        if not szak or re.match(r'^(?:I{1,3}|IV|V|VI)$', szak) or szak.startswith('h:'):
            return szak
        return 'h:' + re.sub(r'[֑-ׇ]', '', unicodedata.normalize('NFC', szak))

    @staticmethod
    def _szoveg_norm(s):
        import re
        import unicodedata
        s = unicodedata.normalize('NFC', (s or '').replace('\n', ' '))
        s = re.sub('[֑-ׇ‎‏]', '', s)
        return re.sub(r'\s+', ' ', s).strip()

    @staticmethod
    def _lcs(a, b):
        """A két jelölő-sorozat leghosszabb közös részsorozata [(i, j)] — a mérőszkript `lcs`-e (naplok/F103_BDB_TAGOLAS_meres.py)."""
        n, m = len(a), len(b)
        t = [[0] * (m + 1) for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                t[i][j] = t[i + 1][j + 1] + 1 if a[i] == b[j] else max(t[i + 1][j], t[i][j + 1])
        i = j = 0
        ki = []
        while i < n and j < m:
            if a[i] == b[j]:
                ki.append((i, j))
                i += 1
                j += 1
            elif t[i + 1][j] >= t[i][j + 1]:
                i += 1
            else:
                j += 1
        return ki

    def test_aranyminta_csoportjai(self):
        # a besorolás a mérőszkript (naplok/F103_BDB_TAGOLAS_meres.py, arany()) feltételeit követi (ELLENOR_F103 2.):
        # hiány szerkezeti, ha a várt szülő a szeletelőben nincs meg; hamis határ szerkezeti, ha a kapott szülő az aranymintában
        # nincs meg, vagy ha a pár nélküli csoport egy árva (szülő-hiány miatt el nem helyezett) várt csoport horgonyával kezdődik;
        # minden más eltérés csoportszintű (a várt csoport nélküli, de az aranymintában meglévő szülő alatti bontás is)
        import collections
        import re
        vart = collections.defaultdict(list)
        szulok = set()
        kihagy = []
        for g in self.arany:
            if g['szint'] in ('jelentes', 'alpont'):
                szulok.add((g['strong'], self._kulcs(g['szakasz']), g['utvonal']))
            if g['szint'] == 'kihagy':
                kihagy.append((g['strong'], self._kulcs(g['szakasz']), g['utvonal']))
            if g['szint'] == 'csoport':
                p = g['utvonal'].rsplit('/', 1)[0]
                vart[(g['strong'], self._kulcs(g['szakasz']), p)].append(g)
        self.assertEqual(sum(len(v) for v in vart.values()), 184)
        egyezik = hiany_sz = hamis_sz = 0
        csoportszintu = []
        for strong in sorted({g['strong'] for g in self.arany}):
            r = B.csoport_bont(B.szeletel(self.en[strong], self.lemma.get(strong, '')), 'en')
            kapott = collections.defaultdict(list)
            sz_szulok = set()
            for szak, ut, n in B.csoport_bejar(r):
                a, b = B.szakasz_bont(szak)
                k = self._kulcs(a) + (' r:' + b if b else '')
                # az aranyminta a jelentés nélküli alpontot „X/a” alakban írja
                ut2 = re.sub(r'^([^/]+)/-/([a-l])$', r'\1/\2', ut)
                sz_szulok.add((k, ut2))
                kapott[(k, ut2)].extend(n.get('csop') or [])
            arva_horgony = [self._szoveg_norm(g['kezdet_en']) for k2, gs in vart.items()
                            if k2[0] == strong and k2[1:] not in sz_szulok for g in gs if g['kezdet_en']]
            for k in set(kapott) | {x[1:] for x in vart if x[0] == strong}:
                vg, kg = vart.get((strong,) + k, []), kapott.get(k, [])
                if not vg and any(kst == strong and k[0] == ksz and (k[1] == kut or k[1].startswith(kut + '/'))
                                  for kst, ksz, kut in kihagy):
                    continue
                v, kp = [g['jel'] for g in vg], [c['jel'] for c in kg]
                par = self._lcs(v, kp)
                m = len(par)
                egyezik += m
                if len(v) > m:
                    if k in sz_szulok:
                        csoportszintu.append(('hiányzik', strong, k, v, kp))
                    else:
                        hiany_sz += len(v) - m
                if len(kp) > m:
                    if (strong,) + k not in szulok:
                        hamis_sz += len(kp) - m
                        continue
                    pj = {j for _, j in par}
                    for j, c in enumerate(kg):
                        if j in pj:
                            continue
                        if any(self._szoveg_norm(c['szoveg']).startswith(h) for h in arva_horgony):
                            hamis_sz += 1
                        else:
                            csoportszintu.append(('hamis határ', strong, k, v, kp, c['jel']))
        self.assertEqual(csoportszintu, [])
        self.assertGreaterEqual(egyezik, 184 - self.SZERKEZETI_HIANY_MAX)
        self.assertLessEqual(hiany_sz, self.SZERKEZETI_HIANY_MAX)
        self.assertLessEqual(hamis_sz, self.SZERKEZETI_HAMIS_MAX)


class KaroliSzamuHely(unittest.TestCase):
    """F241-KI23.26: a név szerinti hely (`KAROLI_SZAMU_HELY`) a BDB számát tartja, akkor is, ha a Macula más verset ad."""

    def test_h2555_a_karolival_egyezo_szam_marad(self):
        self.assertEqual(V.KAROLI_SZAMU_HELY[('H2555', '1Krón 12:17')], 1)
        i = {k: n for n, k in enumerate(V.FEJ)}
        mezok = ('mt_vers', 'karoli_vers', 'vers_feloldas', 'okkod')

        def kimenet():
            sorok, _ = V.general('2026-12-26', ['H2555'])
            return [tuple(x[i[k]] for k in mezok) for x in sorok if x[i['nyers']] == '1Chr 12:17']
        self.assertEqual(kimenet(), [('1Krón 12:17', '1Krón 12:17', 'azonos_tahot', 'karoli_tahot')])
        with mock.patch.dict(V.KAROLI_SZAMU_HELY):      # ellenpróba: a kivétel nélkül a verstábla átváltja
            del V.KAROLI_SZAMU_HELY[('H2555', '1Krón 12:17')]
            self.assertEqual([x[:2] for x in kimenet()], [('1Krón 12:17', '1Krón 12:16')])


class CsoportOszlop(unittest.TestCase):
    """F103 (DT-F103a (A), orkesztrátori döntés, 2026-11-09): a 2.29 két új oszlopa; a régi oszlopok és az `utvonal` változatlan."""
    # a régi 15 oszlop (oszlopnév szerint, soronként tab-join, SHA-256) a F103 előtti main-en (94c4c2ac) és utána
    # (naplok/F103_oszlop_hash.py); szándékos újragenerálásnál (bemenet- vagy szabályváltozás) a naplóval együtt frissítendő.
    # F185 (a jelentéspont a szakasztáblából, a H7585 tételes felülírásával; naplok/F185_jelentes.md): új érték
    # F202 (naplok/F202_jelentes.md): a 2.30 szócikkhatára a zárójel-töredéknél (F202.2: 25 sor útvonala vagy szakasza) és a nem
    # létező fejezetre öröklődő hely TAHOT-igazolt feloldása (F202.3: 77 `orokles_hibas` → `orokles_tahot`), a H1004 négy
    # könyvnév-hibás helye (F202.4, a 2.31 kézi sorai): új érték
    # N212 (naplok/F197_jelentes.md 9.): a 2.30 négy ismétlődő szerkezeti hibaosztályának javítása a pont meghatározásakor
    # (633 sor szakasza/útvonala): új érték
    # F240 L3/L5: a kettőzött könyvnév törlése a forrásban (pozíció-eltolás 26 szócikkben) és a beragadt kurzor javítása
    # (1186 sor / 79 Strong jelentéspontja; naplok/LXXBDB_vers_jelentes_diff.tsv): új érték
    # F240.L7: a 19 könyvfeloldás-javítás és a fejezet:vers-fallback (a vers → jelentés tábla): új érték
    # F0.81 B6: a Sefaria-csere a TSV-szöveg karakterpozícióit tolja (a `poz` oszlop 38 151 sorban; más oszlop nem változott): új érték
    # F241-D20 (D20-KONYVFELOLDAS): a 14 kézi hivatkozás-javítás (H0215, H1369, H1389, H2530, H3032, H3603, H3808, H4103, H4480, H5193, H5352, H5591, H6605, H7043) a tábla verseit és az okkódot változtatja: új érték
    # F241 (DT-F241kf): a 6 kézi hivatkozás-javítás (H3063, H4480, H5186, H5930, H7725, H8319) a tábla verseit és az okkódot változtatja: új érték
    # F241-KI23.7: az átváltás új értéke. A régi érték a folt előtti alapon is elavult volt (a teszt ott is bukott); a
    # `test_karoli_f85_es_tahot` hibája ettől független és megmarad.
    # F241-KU28.7: 7409 Sefariával igazolt szótárjavítás; a tartalomban egyetlen sor változott (H4264, „Gen 33:816” → 1Móz 33:8,
    # addig nem létező vers), a többi eltérés a proveniencia dátuma (naplok/SZOTAR_ALAP/beiras/JELENTES.md): új érték
    # F241-KU28.9: a szótár 2. javítóadagja (7260 angol csere) és a párosítás javítása; 100 sor változott, sor nem került be és
    # nem esett ki: 54 versváltozás (42 a BDB-szöveg javításából, 12 a párosításéból: naplok/SZOTAR_ALAP/masodik/parositas_valtozas.tsv),
    # 46 egyéb (28 örökölt-könyv jelzés, ebből 1 feloldásmóddal; 12 útvonal; 6 csak szakasz-sorszám), mind szövegjavításból: új érték
    REGI_OSZLOPOK_SHA256 = '8ae471e9a617a37ec8adb2f75777be6ccd7867a2c3b9d161bfcd303e7e6a9bbd'

    @classmethod
    def setUpClass(cls):
        cls.sorok, _ = V.general('2026-11-09', ['H3176', 'H3027', 'H0157'])
        cls.i = {k: n for n, k in enumerate(V.FEJ)}

    def test_fejlec(self):
        # F185: a `bizonyossag` a `proveniencia` után (P2); F241-KI23.9: a `szakasz_sorszam` az utolsó
        self.assertEqual(V.FEJ[V.FEJ.index('szurt') + 1:],
                         ['csoport', 'csoport_jel', 'proveniencia', 'bizonyossag', 'szakasz_sorszam'])

    def test_csoport_a_jelentesponton_belul(self):
        i = self.i
        x = sor(self.sorok, strong='H3176', nyers='Job 14:14')[0]
        self.assertEqual((x[i['utvonal']], x[i['csoport']], x[i['csoport_jel']]), ("Pi'el/1", '+1', 'absolute'))
        x = sor(self.sorok, strong='H3176', nyers='Micah 5:6', utvonal="Pi'el/1")[0]
        self.assertEqual((x[i['csoport']], x[i['csoport_jel']]), ('', ''))  # a jelentés feje: nincs csoport
        x = sor(self.sorok, strong='H3176', nyers='Ezek 13:6', utvonal="Pi'el/2")[0]
        self.assertEqual((x[i['csoport']], x[i['csoport_jel']]), ('+1', 'followed by'))

    def test_utvonal_nem_kap_csoportot_es_jel_csak_csoporttal(self):
        i = self.i
        for x in self.sorok:
            self.assertNotIn('+', x[i['utvonal']])
            self.assertEqual(bool(x[i['csoport']]), bool(x[i['csoport_jel']]))

    def test_regi_oszlopok_bajtra_azonosak(self):
        import hashlib
        with open(V.KI, encoding='utf-8', newline='') as f:
            sorok = [s for s in f.read().split('\n') if s and not s.startswith('#')]
        fej = sorok[0].split('\t')
        regi = [k for k in V.FEJ if k not in ('csoport', 'csoport_jel', 'bizonyossag')]
        idx = [fej.index(k) for k in regi]
        h = hashlib.sha256()
        for s in sorok[1:]:
            m = s.split('\t')
            h.update(('\t'.join(m[j] for j in idx) + '\n').encode('utf-8'))
        self.assertEqual(h.hexdigest(), self.REGI_OSZLOPOK_SHA256)


def _t(jelolo, utvonal, szoveg, jel='', szakasz='', resz=''):
    return {'alszocikk': '0', 'szakasz': szakasz, 'resz': resz, 'utvonal': utvonal, 'jelolo': jelolo, 'jel': jel, 'szoveg': szoveg,
            'belso_fejek': ''}


def _pont(sorok, nyers, konyv_mod='kiirt'):
    tp = V.TablaPont(sorok)
    poz, illeszt = tp.keres({'nyers': nyers, 'konyv_mod': konyv_mod})
    assert illeszt, nyers
    return tp.pont(poz)[2], tp


class TablaJavitasok(unittest.TestCase):
    """N212 (DT892 mérése, naplok/F197_jelentes.md 7.): a 2.30 táblaszövegének négy ismétlődő szerkezeti hibaosztálya."""

    def test_osszefoglalo_fej(self):
        # (3) „1 skin-bottle; 2 jar, pitcher; — forms 10:3 +; —” majd a test újraindul 1-ről: az alaklista hivatkozása a fejhez tartozik
        sorok = [_t('cim', 'cim', 'H1. x'), _t('fej', 'fej', 'נֵבֶל noun masculine'),
                 _t('point', '-/1/-', 'skin-bottle, skin;'),
                 _t('point', '-/2/-', 'jar, pitcher; — absolute 1Sam 10:5 +; construct 10:3 + ; —'),
                 _t('point', '-/1/-', 'skin of wine 1Sam 1:24; 11:3 x'),
                 _t('point', '-/2/-', 'earthen jar Isa 22:24.')]
        ut, tp = _pont(sorok, '10:3')
        self.assertEqual(ut, 'fej')
        self.assertEqual(_pont(sorok, '11:3')[0], '-/1')
        self.assertEqual(tp.javitott['osszegzo'], 2)

    def test_osszefoglalo_hivatkozassal_nem(self):
        # a „1 … 2 …” sorozat tartalmas (igehely van benne), a számozás újraindulása nyelvtani kategóriaváltás: nem összefoglaló
        sorok = [_t('cim', 'cim', 'H1. x'), _t('fej', 'fej', 'אַחַר'),
                 _t('point', '-/1/-', 'adverb a. of place Gen 22:13 x'), _t('point', '-/2/-', 'preposition Exod 3:1 y'),
                 _t('point', '-/1/-', 'substantive 2Sam 2:23 z')]
        ut, tp = _pont(sorok, '2:23')
        self.assertEqual(ut, '-/1')
        self.assertEqual(_pont(sorok, '22:13')[0], '-/1')
        self.assertEqual(tp.javitott['osszegzo'], 0)

    def test_egyenlo_utan_torzs_nem_uj_torzs(self):
        # (2) „kiss = </p><p><b>Qal</b>: with …”: az „=” utáni törzsnév hivatkozás, a hely a Pi`el-ben marad
        sorok = [_t('cim', 'cim', 'H1. x'), _t('fej', 'fej', 'נשׁק verb kiss'),
                 _t('point', 'Qal/-/-', 'Perfect Gen 1:1', jel='Qal'),
                 _t('point', "Pi'el/-/-", 'Imperfect Gen 32:1; — kiss =', jel='Pi`el'),
                 _t('point', 'Qal/-/-', ': with person Gen 29:13(J), 31:28', jel='Qal'),
                 _t('point', "Hiph'il/-/-", 'Participle Ezek 3:13', jel='Hiph`il')]
        self.assertEqual(_pont(sorok, 'Gen 29:13')[0], "Pi'el/-")
        self.assertEqual(_pont(sorok, 'Ezek 3:13')[0], "Hiph'il/-")

    def test_torzsfej_rovidites_bekezdes_elejen(self):
        # (1) „Hithpa. Perfect”: a 2.30 nem ismeri fel (rövidítés), a hely az előző törzs (Po`al) pontján maradna
        sorok = [_t('cim', 'cim', 'H1. x'), _t('fej', 'fej', 'עלל verb'),
                 _t('point', "Po'al/-/-", 'Perfect Lam 1:12 me.', jel="Po`al"),
                 _t('bekezdes', "Po'al/-/-", 'Hithpa. Perfect'),
                 _t('point', "Po'al/1/-", 'busy: Exod 10:2 (J) x')]
        ut, _ = _pont(sorok, 'Exod 10:2')
        self.assertEqual(ut, "Hithpa'el/1")

    def test_torzsfej_sorban_kozbeszuro_szoval(self):
        # (1) „… 4:30 (compare … Qal 1 c). Haph`el put an end to: Imperfect … 2:44”: sorbelső törzsfej, köztes szóval és kettősponttal
        sorok = [_t('cim', 'cim', 'H1. x'), _t('fej', 'fej', 'סוף verb'),
                 _t('point', "Pe'al/-/-", 'Perfect Dan 4:30 (compare Biblical Hebrew I. Qal 1 c). Haph`el put an end to: Imperfect X 2:44 (acc.).',
                    jel='Pe`al')]
        self.assertEqual(_pont(sorok, '2:44')[0], "Haph'el/-")
        self.assertEqual(_pont(sorok, 'Dan 4:30')[0], "Pe'al/-")

    def test_torzsfej_ekezet_es_vesszo(self):
        self.assertEqual(V.torzs_fejek('xyz. Pô`lel Perfect3masculine y'), [(5, "Po'lel")])
        self.assertEqual(V.torzs_fejek('xyz; Tiph`el, Perfect1singular y'), [(5, "Tiph'el")])

    def test_torzsfej_nem_fej(self):
        # „i.e. Niph`al …”, „(c. Niph`al Imperfect)”, zárójeles mondat folytatása: nem törzsfej
        self.assertEqual(V.torzs_fejek('is תישׁבנה, i.e. Niph`al תִּוָּשַׁבְנָה (compare 36:10)'), [])
        self.assertEqual(V.torzs_fejek('Infinitive absolute כָּשׁוֺל Isa 40:30 (c. Niph`al Imperfect); Participle'), [])
        for oszlop in ({}, {'folytatas': ''}):         # az oszlop beírása előtt a régi, utána a közös szabály: ugyanaz az ítélet
            for elozo, szoveg, vart in (('x (compare Hithpa. y', 'Qal Imperfect above) 2Kin 24:15', True),
                                        ('Perfect Lam 1:12 my pain.', 'Hithpa. Perfect', False)):
                sor = dict(oszlop, szoveg=szoveg, jel='', jelolo='bekezdes')
                self.assertEqual(V._folytatas(sor, elozo, elozo), vart, (oszlop, szoveg))
        self.assertTrue(V._folytatas({'folytatas': 'utalas', 'szoveg': 'x', 'jel': '', 'jelolo': 'bekezdes'}, 'a.', 'a.'))

    def test_egyes_jelentes_a_fej_soraban(self):
        # (4) „שׁוּנִי 1. proper name … Num 26:15 … 2. adjective” — az 1. jelentést a 2.30 nem bontotta ki
        sorok = [_t('cim', 'cim', 'H1. x'), _t('fej', 'fej', 'שׁוּנִי 1. proper name, masculine in Gad, Gen 46:16; Num 26:15; Σαυν.'),
                 _t('point', '-/2/-', 'adjective, of a people of 1, with article Num 26:16.')]
        ut, tp = _pont(sorok, 'Num 26:15')
        self.assertEqual(ut, '-/1')
        self.assertEqual(tp.javitott['egyes'], 1)

    def test_egyes_nelkul_marad(self):
        # a 2. pont hiánya (nincs mit pótolni) esetén a fej sora marad fej
        sorok = [_t('cim', 'cim', 'H1. x'), _t('fej', 'fej', 'אב noun 1. father Gen 1:1'), _t('point', '-/3/-', 'y Gen 2:2')]
        ut, tp = _pont(sorok, 'Gen 1:1')
        self.assertEqual(ut, 'fej')
        self.assertEqual(tp.javitott['egyes'], 0)

    def test_javitasok_szama_a_teljes_tablan(self):
        # a gépi kapu: a javítások alkalmazásainak száma a teljes 2.30-on rögzített; ha a 2.30 újragenerálása megváltoztatja
        # (új szerkezeti hibaosztály vagy a hibaosztály eltűnése), a teszt megáll, és a szabályokat át kell nézni
        c = {}
        tabla = V.tabla_betolt()
        # F241-KU28.9 (a szótár 2. adagja): egyes 130 → 131 (H5011: „location1.” → „location 1.”, az 1. jelentés látszik), törzsfej
        # 41 → 42 (H6601: „Paul” → „Pu`al”, a Pual törzsfej látszik)
        # a `folytatas` jel beírása után (F241-KI23.21) három utalásbeli törzsnév (H6302/3, H6638/5, H6962/3: „< read | Qal …”) nem fej
        beirva = 'folytatas' in next(iter(tabla.values()))[0]
        for rows in tabla.values():
            for k, v in V.TablaPont(rows).javitott.items():
                c[k] = c.get(k, 0) + v
        self.assertEqual(c, {'egyes': 131, 'osszegzo': 76, 'torzsfej': 42 if beirva else 44, 'egyenlo': 4})

    def test_proba_sorok_a_sefaria_tanuval_egyeznek(self):
        # a N-F197a 40 soros mintájából az a 16 sor, ahol a bíráló a Sefaria pontját találta helyesnek, és az ismétlődő hibaosztályok
        # (a fej alaklistája, az „=” utáni törzs, a fel nem ismert törzsfej, az 1. jelentés a fej sorában) javítása után a tábla pontja egyezik
        import bdb_sefaria_tanu as ST
        tanu = ST.tanu_betolt(ST.KI)
        kulcs = {r['azon']: r for r in ST.tsv_sorok(os.path.join(D, '..', '..', 'naplok', 'F197_proba_kulcs.tsv'))}
        vj = {(r['strong'], r['sorszam']): r for r in ST.tsv_sorok(V.KI)}
        for azon in ('P02', 'P03', 'P08', 'P14', 'P15', 'P18', 'P19', 'P20', 'P25', 'P26', 'P27', 'P30', 'P34', 'P35', 'P37', 'P38'):
            k = kulcs[azon]
            r = vj[(k['strong'], k['sorszam'])]
            self.assertEqual(ST.itelet(tanu, r['strong'], r['sorszam'], r['mt_vers'], r['szakasz'], r['resz'], r['utvonal']), 'egyezik', azon)



class HivatkozasParositas(unittest.TestCase):
    """F241-KU28.7: a TSV-szövegből kiesett hivatkozás nem csúsztathatja el az azonos fejezet:versű szomszédok párosítását."""

    def test_eggyel_tobb_hivatkozas_a_tablaban(self):
        # F241-KU28.9, H2370: a forrás „2:41.2: 41; … 2:46”, a javított tábla „2:41. 2:41; … 2:26”: a 2:46 párja a 2:26
        ki = self._javit('Dan 2:43 +, 2:41; 1singular 2:46 +; 2:8', 'Dan 2:43 +, 2:41. 2:41; 1singular 2:26 +; 2:8')
        self.assertEqual([(c, v) for _n, _k, c, v in ki], [(2, 43), (2, 41), (2, 26), (2, 8)])
        # H8548: a „Psalm 40:109” mellett a táblában a 119:109 és a 119:117 áll: a verset tartja meg, a fejezetet javítja
        ki = self._javit('Psa 109:19; 119:44; Psalm 40:109; Psa 16:5', 'Psa 109:19; 119:44; Psalm 119:109; 119:117; Psa 16:5')
        self.assertEqual([(c, v) for _n, _k, c, v in ki], [(109, 19), (119, 44), (119, 109), (16, 5)])

    def _javit(self, tsv, tabla):
        return [(h['nyers'], h['konyv'], h['c'], h['v']) for h in V.tabla_hivatkozas_javit(
            V.B.hivatkozasok(tsv), [dict(_t('fej', 'fej', tabla), sorszam='1', eredet='')])]

    def test_kiesett_konyv(self):
        tsv = 'word Hosea 1:1; Joel 1:1; Micah; Zeph 1:1; end'
        vart = [(h['nyers'], h['konyv'], h['c'], h['v']) for h in V.B.hivatkozasok(tsv)]
        self.assertEqual(len(vart), 3)
        self.assertEqual(self._javit(tsv, 'word Hosea 1:1; Joel 1:1; Micah 1:1; Zeph 1:1; end'), vart)

    def test_a_tabla_javitott_konyve_tovabbra_is_ervenyes(self):
        ki = self._javit('word Gen 3:4; Isa 71:20; Exod 5:6; end', 'word Gen 3:4; Psa 71:20; Exod 5:6; end')
        psa = V.B.hivatkozasok('Psa 71:20')[0]['konyv']
        self.assertEqual(ki[1], ('Isa 71:20', psa) + ki[1][2:])


class BeragadtKurzor(unittest.TestCase):
    """F240 L5: ha a tábla szövege a hivatkozás könyvét másként írja („Isa 71:20” a „Psa 71:20” helyett), a kurzor nem
    ugorhat a szöveg egy későbbi, azonos hivatkozására úgy, hogy onnan minden további hely a beragadt pontot örökölje
    (a tehóm „örvény · 5” esete, H8415)."""

    def test_szintetikus(self):
        sorok = [_t('fej', 'fej', 'tehom deep; Isa 106:9; Isa 71:20 (but see 5 infra); — '),
                 _t('point', '-/1/-', 'deep, subterranean waters, Gen 49:25, Deut 33:13; Gen 7:11', jel='1'),
                 _t('point', '-/5/-', 'abyss = Sheol, Psa 71:20', jel='5.')]
        tp = V.TablaPont(sorok, len('tehom deep; Psa 106:9; Psa 71:20 (but see 5 infra); — 1 deep, subterranean waters, '
                                    'Gen 49:25, Deut 33:13; Gen 7:11 5. abyss = Sheol, Psa 71:20'))
        en = 'tehom deep; Psa 106:9; Psa 71:20 (but see 5 infra); — 1 deep, subterranean waters, Gen 49:25, Deut 33:13; Gen 7:11 '
        for nyers in ('Psa 106:9', 'Psa 71:20'):
            tp.keres({'nyers': nyers, 'konyv_mod': 'kiirt', 'poz': en.find(nyers)})
        poz, illeszt = tp.keres({'nyers': 'Gen 49:25', 'konyv_mod': 'kiirt', 'poz': en.find('Gen 49:25')})
        self.assertTrue(illeszt)
        self.assertEqual(tp.pont(poz)[2], '-/1')

    def test_tehom(self):
        sorok, _ = V.general('2026-11-24', ['H8415'])
        i = {k: n for n, k in enumerate(V.FEJ)}
        ut = {s[i['karoli_vers']]: s[i['utvonal']] for s in sorok if s[i['nyers']] in ('Gen 49:25', 'Deut 33:13', 'Ezek 26:19')}
        self.assertEqual(ut.get('1Móz 49:25'), '-/1')
        self.assertEqual(ut.get('5Móz 33:13'), '-/1')
        self.assertEqual(ut.get('Ez 26:19'), '-/2')
        otos = sum(1 for s in sorok if s[i['utvonal']] == '-/5')
        self.assertLessEqual(otos, 2, 'a H8415 5. jelentésére legfeljebb a Zsolt 71:20 esik (a fejben és az 5. pontban)')

class Ujrageneralas(unittest.TestCase):
    """ELLENOR_F99 3.: platformtól függetlenül fut (a kód- és a forrás-hash LF-re normalizált tartalomból számolódik)."""
    def test_bajtra_azonos(self):
        with open(V.KI, encoding='utf-8', newline='') as f:
            regi = f.read()
        ts = regi.split('--ts ', 1)[1].split(' ', 1)[0]
        sorok, mh = V.general(ts)
        self.assertEqual(V.kiir(sorok, mh, ts, V.SEFARIA_TANU), regi)


if __name__ == '__main__':
    unittest.main(verbosity=1)
