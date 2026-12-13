#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_folt_szamlalo.py -- F241-D20: a `folt_szamlalo.py` négy szűkítésének egységtesztje.

Mindegyik szűkítésre van (a) álpozitív eset, amely a szűkítés nélkül találatot adna, és (b) valódi eset, amely továbbra is
találat. Szintetikus bemenet: a függvények belső mintáit és segédeit hívja, nem a teljes adaton fut.
- SZORA (B-jegyzet 1.): `SZORA_RX`; valódi eset a D19-ben javított G1941 sz2 régi hibás alakja (az `adat/szotar_hu_javitas.tsv`
  sorából), álpozitív az ige-t tartalmazó teljes mondat.
- OCR (B-jegyzet 2.): maqaf-szóhatár (`_heber_tokenek`), szomszédos pár (`heber_forditott_parok`), egyszeres előtag
  (`heber_ismeretlen`); valódi: G2288 sz3 `יוּמָת מות`, G1286 `הִפְחִיר`.
- NEVALAK (A-jegyzet): `NEVALAK_RX`; valódi: Diodorus, klasszikus Sophocles-hely.
- KONYVFELOLDAS (D-jegyzet 2.): `konyvfeloldas_kihagy`; valódi: nem létező hivatkozás.
- NORMALIZÁLÓ-BEKÖTÉS: a `thayer_hu` a B78 után normalizál, `--nyers` nem; hiányzó modulnál jelzősor (csonk-normalizálóval).

Futtatás: python eszkozok/teszt_folt_szamlalo.py
"""
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ESZKOZOK)
import folt_szamlalo as FS  # noqa: E402

GYOKER = os.path.dirname(ESZKOZOK)


def _g1941_sz2_regi():
    """A B78 javítótábla G1941 sz2 sorának `hibas_alak` mezője (a D19 előtti, csonka szöveg)."""
    with open(os.path.join(GYOKER, 'adat', 'szotar_hu_javitas.tsv'), encoding='utf-8') as f:
        for s in f:
            m = s.rstrip('\n').split('\t')
            if len(m) > 3 and m[0] == 'Thayer' and m[1] == 'G1941' and m[2] == 'sz2':
                return m[3]
    raise AssertionError('a G1941 sz2 javítósor hiányzik')


class SzoraTeszt(unittest.TestCase):
    def test_regi_g1941_alak_tovabbra_is_talalat(self):
        regi = _g1941_sz2_regi()
        self.assertIsNotNone(FS.SZORA_RX.search(regi), regi)

    def test_csonka_elliptikus_alak_talalat(self):
        self.assertIsNotNone(FS.SZORA_RX.search('a Septuaginta a שִׁחֵת szóra;'))

    def test_teljes_mondat_igevel_nem_talalat(self):
        for s in ('a Septuaginta ezt a שִׁחֵת szóra használja;',
                  'a LXX a קָרָא szóra használja,',
                  'a Septuaginta adja a X szóra.',
                  'a LXX visszaadja a X szóra;'):
            self.assertIsNone(FS.SZORA_RX.search(s), s)


class OcrTeszt(unittest.TestCase):
    ALAKOK = {'הפחיד', 'מלך', 'ביתו', 'אלהים'}

    def test_maqaf_szohatar(self):
        tok = [FS.massalhangzo(t) for t in FS._heber_tokenek('אֱלֹהִים־בֵּיתוֹ')]
        self.assertEqual(tok, ['אלהים', 'ביתו'])
        # a két szó külön-külön ismert: a maqafos összetétel nem ismeretlen
        self.assertFalse(any(FS.heber_ismeretlen(t, self.ALAKOK) for t in tok))

    def test_valodi_fordito_par_szokozzel_talalat(self):
        parok = {('מות', 'יומת')}
        self.assertEqual(FS.heber_forditott_parok('G2288 sz3: יוּמָת מות', parok), [('יומת', 'מות')])

    def test_nem_szomszedos_par_nem_talalat(self):
        parok = {('מות', 'יומת')}
        for s in ('יוּמָת, מות', 'יוּמָת és מות', 'יוּמָת (a következőből מות', 'יוּמָת־מות', 'יוּמָת; מות'):
            self.assertEqual(FS.heber_forditott_parok(s, parok), [], s)

    def test_maqafos_egyseg_forditott_futam_talalat(self):
        # G1909 sz8: `עַל־פִּי יָקוּם` a `יָקוּם עַל־פִּי` helyett; a Macula a (יקום, על) párt ismeri
        parok = {('יקום', 'על'), ('על', 'פי')}
        self.assertEqual(FS.heber_forditott_parok('עַל־פִּי יָקוּם', parok), [('פי', 'יקום')])
        # helyes sorrendben nincs találat
        self.assertEqual(FS.heber_forditott_parok('יָקוּם עַל־פִּי', parok), [])

    def test_valodi_betu_ocr_jelolt_talalat(self):
        # G1286 sz2: הִפְחִיר a הִפְחִיד helyett (ד→ר); az alak a Maculában nincs
        self.assertTrue(FS.heber_ismeretlen('הפחיר', self.ALAKOK))
        self.assertFalse(FS.heber_ismeretlen('הפחיד', self.ALAKOK))

    def test_egyszeres_elotag_es_rovid_maradek(self):
        # egyszeres előtag (az eredeti logika) feloldja; a többszörös lánc nem (nincs bizonyított álpozitív)
        self.assertFalse(FS.heber_ismeretlen('במלך', self.ALAKOK))
        self.assertTrue(FS.heber_ismeretlen('ובמלך', self.ALAKOK))
        self.assertTrue(FS.heber_ismeretlen('שכינה', self.ALAKOK | {'ינה'}))


class K40AdatTeszt(unittest.TestCase):
    """DT-F241t (F241-K40): a B78 javítósorai után a G2288 sz3 és a G1909 sz8 magyar szövegében nincs fordított héber
    futam, és a G1286 sz2 betűhibája eltűnt (a javítósorok nélkül bukik)."""
    @classmethod
    def setUpClass(cls):
        cls.hu = FS.thayer_hu(GYOKER)
        cls.alakok, cls.parok = FS._macula_heber(GYOKER)

    def test_forditott_futam_javitva(self):
        for k in (('G2288', 'sz3'), ('G1909', 'sz8')):
            self.assertEqual(FS.heber_forditott_parok(self.hu[k], self.parok), [], k)

    def test_betu_ocr_javitva(self):
        tok = [FS.massalhangzo(t) for t in FS._heber_tokenek(self.hu[('G1286', 'sz2')])]
        self.assertNotIn('הפחיר', tok)


class NevalakTeszt(unittest.TestCase):
    def test_klasszikus_szerzo_talalat(self):
        for s in ('Diodorus 18, 46', 'Sophocles Antig. 1204', 'Aelian v. h. 5, 4', 'Euripides, Hec. 571'):
            self.assertIsNotNone(FS.NEVALAK_RX.search(s), s)

    def test_modern_szotar_nem_talalat(self):
        for s in ("Sophocles' Lexicon, a címszónál", "Sophocles' Glossary", 'Ebeling, Lex. Homer', 'Lex. Polybius',
                  'Ellendt, Lex. Sophocles', 'Sophocles professzor, bár', 'Sophocles pedig Lex.-ében',
                  'Sophocles Lex. s. v.', 'Sophocles (Lexicon, 19)'):
            self.assertIsNone(FS.NEVALAK_RX.search(s), s)


class NormalizaloBekotesTeszt(unittest.TestCase):
    """A Thayer-normalizáló bekötése: a `thayer_hu` a B78 UTÁN normalizál, a `--nyers` nem; hiányzó modulnál jelzősor."""

    def setUp(self):
        import tempfile
        self.tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.tmp, 'adat'))
        with open(os.path.join(self.tmp, 'adat', 'forditasok.tsv'), 'w', encoding='utf-8') as f:
            f.write('szotar\tstrong\tjelentes_szam\tforditas_hu\n')
            f.write('Thayer\tG0001\tsz1\tHIBAS alak\n')
        with open(os.path.join(self.tmp, 'adat', 'szotar_hu_javitas.tsv'), 'w', encoding='utf-8') as f:
            f.write('szotar\tstrong\tkulcs\thibas_alak\tjavitott_alak\n')
            f.write('Thayer\tG0001\tsz1\tHIBAS\tJAVITOTT\n')
        self.lattott = []
        self.regi = (FS.NYERS, FS._normalizalo)
        FS.NYERS = False

        def csonk(gy):
            if FS.NYERS:
                return None
            def normalizal(t):
                self.lattott.append(t)
                return t.replace('JAVITOTT', 'NORMALIZALT')
            return normalizal
        FS._normalizalo = csonk

    def tearDown(self):
        import shutil
        FS.NYERS, FS._normalizalo = self.regi
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_b78_utan_normalizal(self):
        ki = FS.thayer_hu(self.tmp)
        self.assertEqual(ki[('G0001', 'sz1')], 'NORMALIZALT alak')
        self.assertEqual(self.lattott, ['JAVITOTT alak'])   # a normalizáló a B78 UTÁNI szöveget kapta

    def test_nyers_nem_normalizal(self):
        FS.NYERS = True
        ki = FS.thayer_hu(self.tmp)
        self.assertEqual(ki[('G0001', 'sz1')], 'JAVITOTT alak')
        self.assertEqual(self.lattott, [])

    def test_hianyzo_modul_jelzosor_es_nyers_meres(self):
        import subprocess
        FS._normalizalo = self.regi[1]
        ki = subprocess.run([sys.executable, os.path.join(ESZKOZOK, 'folt_szamlalo.py'), '--ok', 'THAYER-NEVALAK-ANGOL',
                             '--gyoker', self.tmp], capture_output=True, text=True, encoding='utf-8').stdout.split('\n')
        jel = 'normalizáló: nincs (eszkozok/lapgen/bemenet/thayer_normalizalo.py hiányzik) — nyers mérés'
        self.assertIn(jel, ki)
        self.assertEqual([s for s in ki if s.strip()][-1], '0')
        self.assertTrue(ki.index(jel) < ki.index('THAYER-NEVALAK-ANGOL: 0'))


class KonyvfeloldasTeszt(unittest.TestCase):
    def test_listaszam_tapadas_kihagyva(self):
        r = {'hibatipus': 'osszeolvadt_alak', 'dt_f46': '—',
             'ok': 'jelentesszam tapadt a szamozott konyvhoz (2Chr 35:9); a konyv nem hibas'}
        self.assertTrue(FS.konyvfeloldas_kihagy(r))

    def test_nem_letezo_hivatkozas_szamit(self):
        r = {'hibatipus': 'vers_tullepes', 'dt_f46': '—', 'ok': 'nincs olyan konyv/vers, ahol a hely letezik'}
        self.assertFalse(FS.konyvfeloldas_kihagy(r))

    def test_egyedi_es_mas_osszeolvadt_szamit(self):
        # nem listaszám-tapadás: ugyanaz a hibatípus, más ok (H0371 „1Sam 01:640”) -- tovább számít
        r = {'hibatipus': 'osszeolvadt_alak', 'dt_f46': '—', 'ok': 'nincs olyan konyv/vers, ahol a hely letezik'}
        self.assertFalse(FS.konyvfeloldas_kihagy(r))
        # létező, más könyvbe eső hely (H5553-féle egyedi eset)
        r = {'hibatipus': 'mas_konyv_ervenyes_fejezettel', 'dt_f46': '—', 'ok': ''}
        self.assertFalse(FS.konyvfeloldas_kihagy(r))

    def test_csere_es_elvetve_kihagyva(self):
        self.assertTrue(FS.konyvfeloldas_kihagy({'hibatipus': 'vers_tullepes', 'dt_f46': 'csere', 'ok': ''}))
        self.assertTrue(FS.konyvfeloldas_kihagy({'hibatipus': 'vers_tullepes', 'dt_f46': 'elvetve', 'ok': ''}))


class _HamisBiz:
    """A `Bizonyitek` mása: a létező versek és a Strong-ok kézzel megadva."""
    def __init__(self, versek, strongok):
        self.mac_versek = {}
        for (k, c, v) in versek:
            self.mac_versek.setdefault(k, {}).setdefault(c, set()).add(v)
        self.tahot_versek = {}
        self.mac_strong = {kulcs: set(x) for kulcs, x in strongok.items()}
        self.tahot = {}

    def letezik(self, k, c, v):
        return v in self.mac_versek.get(k, {}).get(c, ())


class KonyvfeloldasSzukitTeszt(unittest.TestCase):
    """D20-KONYVFELOLDAS (2) (F241-D20): a BDB-KONYVFELOLDAS számláló szűkítése. Nem számít a sor, ha a forráshely létezik, és sem a vers
    egyjegyű változata, sem más könyv azonos fejezet:verse nem hordozza a Strongot; különben (jelölt hely van, vagy a hely nem
    létezik) tovább számít. A szűkítés nélküli (régi) kóddal a `konyvfeloldas_szukit` hiányzik: a teszt bukik."""
    def test_egyjegyu_valtozatok(self):
        v = FS.vers_egyjegyu_valtozatai(17)
        for x in (7, 1, 16, 27, 117, 177):
            self.assertIn(x, v)
        self.assertNotIn(17, v)
        self.assertNotIn(0, v)
        self.assertIn(19, FS.vers_egyjegyu_valtozatai(9))

    def test_alpozitiv_kizarva(self):
        # a hely létezik, a Strong sem a változatokon, sem más könyv azonos helyén nem áll
        biz = _HamisBiz([('2Krón', 5, 12), ('2Krón', 5, 1)], {('2Krón', 5, 12): {3038}, ('Zsolt', 5, 12): {777}})
        self.assertTrue(FS.konyvfeloldas_szukit(('2Krón', 5, 12), 387, biz, {}))

    def test_valodi_eset_szamit(self):
        # (a) jelölt hely: a vers egyjegyű változata hordozza (Exod 39:9 → 39:6)
        biz = _HamisBiz([('2Móz', 39, 9), ('2Móz', 39, 6)], {('2Móz', 39, 6): {6605}})
        self.assertFalse(FS.konyvfeloldas_szukit(('2Móz', 39, 9), 6605, biz, {}))
        # (b) jelölt hely: más könyv azonos fejezet:verse hordozza (Józs 4:18 → Jóel 4:18)
        biz = _HamisBiz([('Józs', 4, 18), ('Jóel', 4, 18)], {('Jóel', 4, 18): {1389}})
        self.assertFalse(FS.konyvfeloldas_szukit(('Józs', 4, 18), 1389, biz, {}))
        # (c) a Strong aliasa hordozza
        biz = _HamisBiz([('Józs', 4, 18), ('Jóel', 4, 18)], {('Jóel', 4, 18): {1390}})
        self.assertFalse(FS.konyvfeloldas_szukit(('Józs', 4, 18), 1389, biz, {1389: {1390}}))
        # (d) a hely nem létezik: tovább számít
        biz = _HamisBiz([('Jób', 41, 24)], {})
        self.assertFalse(FS.konyvfeloldas_szukit(('Jób', 42, 24), 215, biz, {}))


class KonyvfeloldasSzukitAdatTeszt(unittest.TestCase):
    """A szűkítés a valódi adaton: a 34 maradék (javítás előtt mérve) közül a 8 bizonyított álpozitív kiesik, a 16 javítható és
    a 6 nyitott tétel a számlálóban marad."""
    KIZART = {'H0387 2Chr 5:12', 'H1247 Gen 6:2', 'H2063 Job 15:17', 'H5234 Judg 4:9', 'H5591 Nahum 1:3', 'H6040 2Sam 16:12',
              'H6270 2Kin 8:26'}
    MARAD = {'H1369 Exod 9:16', 'H1389 Josh 4:18', 'H2530 Deut 10:3', 'H3032 Josh 4:3', 'H3603 2Kin 9:14', 'H4103 1Sam 22:5',
             'H5193 2Sam 17:10', 'H5352 Josh 4:21', 'H5462 Eccl 12:14', 'H5591 Joel 1:4', 'H6605 Exod 39:9',
             'H7043 Exod 21:27', 'H8319 Lev 2:15', 'H5930 Exod 29:28',
             # nem létező forráshely
             'H0215 Job 42:24', 'H3808 Genesis 13:19', 'H4480 1Ki 32:47', 'H3063 Joel 4:30', 'H4480 1 Samuel 24:28',
             'H5186 2 Samuel 9:15', 'H7725 Leviticus 5:33', 'H7760 Job 40:40',
             # a kulcsonként kivett négy: a szűkítés nem érinti
             'H5553 1Sam 23:28', 'H5647 2Sam 12:31', 'H5927 Exod 20:23'}

    def test_kizart_es_marad(self):
        f46 = FS._f46()
        m, biz, alias = FS._konyvfeloldas_adat(GYOKER)
        naplo = FS.tsv(os.path.join(GYOKER, 'naplok', 'BDB_KONYVFELOLDAS_csere.tsv'))
        fej = naplo[0]
        kizart, marad = set(), set()
        for s in naplo[1:]:
            r = dict(zip(fej, s))
            kulcs = '%s %s' % (r['strong'], r['forras_alak'])
            if kulcs not in self.KIZART | self.MARAD or FS.konyvfeloldas_kihagy(r):
                continue
            fo = f46.hu_hiv(r['forras_alak'])
            (kizart if FS.konyvfeloldas_szukit(fo, m.strong_szam(r['strong']), biz, alias) else marad).add(kulcs)
        self.assertEqual(kizart, self.KIZART)
        self.assertEqual(marad, self.MARAD)


class KonyvfeloldasNyitottTeszt(unittest.TestCase):
    """F241 (DT1165 (a) kiterjesztése, DT1166): a 7 javított tétel kiesik a számlálóból, a H5462 név szerint nyitott."""

    def test_nulla_hiba_egy_nyitott(self):
        fo, kivett, _ = FS.kivetel_szetvalaszt(FS.ok_bdb_konyvfeloldas(GYOKER), FS.kivetelek(GYOKER, 'BDB-KONYVFELOLDAS'))
        self.assertEqual((fo, len(kivett)), ([], 279))
        self.assertEqual(FS.nyitott_bdb_konyvfeloldas(GYOKER), ['H5462 Eccl 12:14'])
        self.assertIn('BDB-KONYVFELOLDAS', FS.NYITOTT)


class KivetelTeszt(unittest.TestCase):
    """DT-F241x/y (F241-K43/K44): a kivétellista (`adat/hibaok_kivetel.tsv`, SEMA 2.93). A kivételes találat nem számít a fő
    értékbe, de a kivételszám kiíródik; az elavult kivétel külön sor. A régi kóddal (kivétel nélkül) bukik."""
    def test_kivetel_nelkul_szamit_kivetellel_nem(self):
        talalat = ['H0001', 'H0002', 'H0003']
        fo, kivett, elavult = FS.kivetel_szetvalaszt(talalat, set())
        self.assertEqual((len(fo), len(kivett), elavult), (3, 0, []))
        fo, kivett, elavult = FS.kivetel_szetvalaszt(talalat, {'H0002'})
        self.assertEqual((fo, kivett, elavult), (['H0001', 'H0003'], ['H0002'], []))

    def test_kulcs_pontosan_egyezik(self):
        fo, kivett, _ = FS.kivetel_szetvalaszt(['H0001 1Ki 50:1'], {'H0001', 'H0001 1Ki 50'})
        self.assertEqual((fo, kivett), (['H0001 1Ki 50:1'], []))

    def test_ismetlodo_talalat_egy_kulccsal_kivett(self):
        fo, kivett, _ = FS.kivetel_szetvalaszt(['A', 'A', 'B'], {'A'})
        self.assertEqual((fo, kivett), (['B'], ['A', 'A']))

    def test_elavult_kivetel_kulon(self):
        fo, kivett, elavult = FS.kivetel_szetvalaszt(['H0001'], {'H0001', 'H9999'})
        self.assertEqual((fo, kivett, elavult), ([], ['H0001'], ['H9999']))

    def test_tabla_betoltes_okonkent(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'adat'))
            with open(os.path.join(d, 'adat', 'hibaok_kivetel.tsv'), 'w', encoding='utf-8', newline='') as f:
                f.write('# fejmegjegyzés\nok_id\tkulcs\tindok\tdontes_ref\tproveniencia\n'
                        'X-OK\tH0001\ti\td\tp\nY-OK\tH0002\ti\td\tp\nX-OK\tH0003 1Ki 5:1\ti\td\tp\n')
            self.assertEqual(FS.kivetelek(d, 'X-OK'), {'H0001', 'H0003 1Ki 5:1'})
            self.assertEqual(FS.kivetelek(d, 'Z-OK'), set())
        self.assertEqual(FS.kivetelek(os.path.join(GYOKER, 'nincs_ilyen'), 'X-OK'), set())

    def test_valos_adat_zarojel_kivetel_kiiras_es_nincs_elavult(self):
        import subprocess
        k = FS.kivetelek(GYOKER, 'BDB-ZAROJEL')
        self.assertIn('H4984', k)
        ki = subprocess.run([sys.executable, os.path.join(ESZKOZOK, 'folt_szamlalo.py'), '--ok', 'BDB-ZAROJEL'],
                            capture_output=True, text=True, encoding='utf-8').stdout.split('\n')
        self.assertTrue(any(s.startswith('kivétel (adat/hibaok_kivetel.tsv): ') and int(s.rsplit(' ', 1)[1]) > 0 for s in ki), ki)
        self.assertFalse(any(s.startswith('elavult kivétel') for s in ki), ki)
        self.assertEqual(int([s for s in ki if s.strip()][-1]), int([s for s in ki if s.startswith('BDB-ZAROJEL: ')][0].rsplit(' ', 1)[1]))


if __name__ == '__main__':
    unittest.main(verbosity=2)
