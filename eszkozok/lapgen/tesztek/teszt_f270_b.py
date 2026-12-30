"""F270, B csoport: a 4.2-es szókártya és a 2. tábla (HF30 sajtóhibás BDB-hely, HF31 a Thayer valódi jelentése,
HF-K4 a BDB-glossza első tagmondata, HF-F270b a tagolatlan Thayer-szócikk).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f270_b
"""
import sys
import unittest
from types import SimpleNamespace

import kozos  # noqa: F401  (az útvonalat állítja be)
import szotari_glossza
from lapgen.bemenet import kartya as K
from lapgen.szoveg import Strong

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class B1_SajtohibasHely(unittest.TestCase):
    FA = ([{'szakaszok': [(('B1', '1'), None, None, None, None)]}], {})

    def _g(self, sor):
        return SimpleNamespace(
            vers_sorok=lambda strong, vers: [sor], tartomanyban=lambda strong, vers: [],
            pelda_szocikk=lambda strong, s: ('B1', None), token_szam=lambda vers, strong: 1,
            kutatoi_szakasz=lambda szotar, strong, kulcs: None)

    def test_forrasjavitas_a_cimke_a_karoli_vers(self):
        # a magyar szöveg a gondozott számot (`mt_vers`) hordozza: a forrás hibás „26:35”-je nem keresendő
        sor = {'utvonal': '1', 'sorszam': 3, 'nyers': '26:35', 'okkod': 'forras_javitas', 'vers_feloldas': '',
               'mt_vers': '1Móz 26:25'}
        p = K.bdb_pontok(self._g(sor), 'H8034', ['1Móz 26:25'], {}, self.FA)
        self.assertEqual(p.celok[('B1', '1')], [('1Móz 26:25', 3)])

    def test_kozonseges_hely_valtozatlan(self):
        sor = {'utvonal': '1', 'sorszam': 3, 'nyers': 'Jób 41:32', 'okkod': '', 'vers_feloldas': ''}
        p = K.bdb_pontok(self._g(sor), 'H8415', ['Jób 41:32'], {}, self.FA)
        self.assertEqual(p.celok[('B1', '1')], [('Jób 41:32', 3)])


class B2_ThayerIdezettJelentes(unittest.TestCase):
    def test_g1941_2_a_jelentes_az_idezojelben(self):
        hu = ('2. ἐπικαλεῖται τό ὄνομα τίνος ἐπί τινα, a héber פ עַל פ... שֵׁם נִקְרָא... mintájára, „valakinek a neve '
              'kimondatik valaki fölött, azaz az ő nevén hívják, vagy neki szenteltnek nyilvánítják” (vö. Gesenius, '
              'Thesaurus iii., o. 1232a): ApCsel 15:17 az Ámós 9:12-ből.')
        g = szotari_glossza.thayer_glossza('2', '', hu)
        self.assertTrue(g and g.startswith('valakinek a neve kimondatik valaki fölött'), g)

    def test_alakot_kozlo_szakasz_none(self):
        hu = 'ἐπικαλῶ: 1. aorisztosz ἐπεκαλεσα; (szenvedő és közép alak, jelen idő ἐπικαλοῦμαι); perfektum szenvedő ἐπικέκλημαι;'
        self.assertIsNone(szotari_glossza.thayer_glossza('fej', '', hu))

    def test_a_cimke_elsobbsege_es_a_tartalek_szurese(self):
        hu = 'ὁ λόγος, „Gyere!” és „az”: Jn 1:1'
        self.assertEqual(szotari_glossza.thayer_glossza('', 'szó', hu), 'szó')
        self.assertIsNone(szotari_glossza.thayer_glossza('', '', hu))      # egy szavas idézet, 2 betűs maradék: nem jelentés
        self.assertIsNone(szotari_glossza.thayer_glossza('', '', 'ὁ λόγος, „λόγος szó” ApCsel 1:1'))   # görög betű az idézetben

    def test_a_tobbi_thayer_glossza_valtozatlan(self):
        self.assertEqual(szotari_glossza.thayer_glossza('1', '', '1. nevet adni valakinek, elnevezni: τινα (Xenophón)'),
                         'nevet adni valakinek, elnevezni')


class B3_BdbPeldaleiras(unittest.TestCase):
    G = szotari_glossza

    def test_szam_megnevezese_utani_jelentes_es_ures_alak(self):
        cases = (
            ('1', '1 egyes szám: úr, gazda (1) emberekre vonatkozóan:', 'úr, gazda'),
            ('2', '2 többes szám: urak, királyok 5Móz 10:17;', 'urak, királyok'),
            ('2', '2 többes szám: tettek, status constructus דִּבְרֵי 1Kir 11:41;', 'tettek'),
            ('3', '3 többes szám:', None),
        )
        for jel, hu, vart in cases:
            with self.subTest(hu=hu):
                self.assertEqual(self.G.bdb_olvasoi_glossza(jel, '', hu), vart)
        self.assertEqual(self.G.bdb_olvasoi_glossza('1', 'jóváhagyott címke', cases[0][1]),
                         'jóváhagyott címke')

    def test_alak_utan_kozvetlenul_allo_jelentes(self):
        cases = (
            ("Pi\x60el", "Pi\x60el 3. hímnemű egyes szám suffixummal אֵרֲרָהּ átkozni, átok alá vetni 1Móz 5:29",
             'átkozni, átok alá vetni'),
            ("Hoph\x60al", "Hoph\x60al imperfectum יוּאָ֑ר átkozottnak lenni 4Móz 22:6",
             'átkozottnak lenni'),
            ("Niph\x60al", "Niph\x60al perfectum וְנֶאֱבַל consecutivummal 2Móz 22:5", None),
        )
        for jel, hu, vart in cases:
            with self.subTest(hu=hu):
                self.assertEqual(self.G.bdb_olvasoi_glossza(jel, '', hu), vart)

    def test_h8415_2_a_mellekmondat_nelkul(self):
        hu = '2 (mély) tenger, amely elborítja Tírust Ez 26:19 (|| הָרַבִּים הַמַּיִם), a teofániánál zúg Hab 3:10;'
        self.assertEqual(self.G.olvasoi_glossza('2', '', hu), '(mély) tenger, amely elborítja Tírust')   # az alap nem változik
        self.assertEqual(self.G.bdb_olvasoi_glossza('2', '', hu), '(mély) tenger')

    def test_h8034_1_birtokos_peldalista_none(self):
        hu = '1 folyóé 1Móz 2:11, 13, 14, állatoké 2:19; 2:20, városé 26:33 (mind J) és máshol; ׳שׁ היּוֺם Ez 24:2.'
        self.assertEqual(self.G.olvasoi_glossza('1', '', hu), 'folyóé')
        self.assertIsNone(self.G.bdb_olvasoi_glossza('1', '', hu))
        self.assertEqual(self.G.bdb_olvasoi_glossza('1', '', '1 folyóé 1Móz 2:11 és máshol'), 'folyóé')   # egy tétel nem lista

    def test_kotoszo_es_ertelmezo_valtozatlan(self):
        for hu, var in (('b. mihelyt, amikor, 3:7; 5:20; 6:11', 'mihelyt, amikor'),
                        ('onnan, ahol Józs 3:1', 'onnan, ahol'),
                        ('kiemeli, ami következik Zsolt 1:1', 'kiemeli, ami következik'),
                        ('imperfectummal) sőt, amikor JSir 3:8, még amikor Péld 22:6', 'imperfectummal) sőt, amikor JSir')):
            self.assertEqual(self.G.bdb_olvasoi_glossza('', '', hu), self.G.olvasoi_glossza('', '', hu), hu)
            self.assertEqual(self.G.bdb_olvasoi_glossza('', '', hu), var, hu)

    def test_csak_az_igehely_okozta_vagas_es_elore_mutato_nevmas_nelkul(self):
        # a vágás nem igehely (pontosvessző, zárójel): a glossza változatlan
        self.assertEqual(self.G.bdb_olvasoi_glossza('1', '', '1 oszlop, amely a házat tartja; Zsolt 1:1'),
                         'oszlop, amely a házat tartja')
        self.assertEqual(self.G.bdb_olvasoi_glossza('1', '', '1 oszlop, amely a házat tartja (vö. Zsolt 1:1)'),
                         'oszlop, amely a házat tartja')
        # előremutató névmás a maradékban: a mellékmondat a jelentés része
        self.assertEqual(self.G.bdb_olvasoi_glossza('1', '', '1 azok, akik Istent félik Zsolt 1:1'),
                         'azok, akik Istent félik')
        # csonkolt glossza és jóváhagyott címke változatlan
        self.assertEqual(self.G.bdb_olvasoi_glossza('1', 'oszlop, amely a házat tartja', 'x'), 'oszlop, amely a házat tartja')
        self.assertEqual(self.G.bdb_olvasoi_glossza('1', '', '1 oszlop, amely a házat tartja Zsolt 1:1'), 'oszlop')

    def test_rol_maradek_none_mint_az_f269(self):
        self.assertIsNone(self.G.bdb_olvasoi_glossza('2', '', '2 Istenről, aki megdorgálja a nemzeteket Zsolt 9:6'))

    def test_valodi_gerinc_szakasz_glossza(self):
        from lapgen import bemenet
        from lapgen.bemenet import gerinc as GB
        g = GB.gerinc(bemenet.Bemenet(kozos.GYOKER))
        self.assertEqual(g.szakasz_glossza('H8415', '2').ertek, '(mély) tenger')
        self.assertIsNone(g.szakasz_glossza('H8034', '1'))

    def test_a_hivok_az_uj_fuggvenyt_hivjak(self):
        import inspect
        from lapgen.bemenet import kartya_lap, gerinc as GB
        # az `_olvasoi` a közös `_szakasz_glossza`-n át hívja (DT-F241tmh: a rend és az összegzés egy szabállyal)
        self.assertIn('_szakasz_glossza(', inspect.getsource(kartya_lap._olvasoi))
        self.assertIn('bdb_olvasoi_glossza', inspect.getsource(kartya_lap._szakasz_glossza))
        # a 2. tábla token-jelentése a közös láncon (`kartya_lap.szakasz_token_glossza`: címkével a `bdb_olvasoi_glossza`, címke
        # nélkül a kibontott cím utószűrős lánca; F241-D20, a pontcim lapi mérésének K1-lelete) hívja ugyanazt a függvényt
        self.assertIn('szakasz_token_glossza(', inspect.getsource(GB.Gerinc.szakasz_glossza))
        self.assertIn('bdb_olvasoi_glossza', inspect.getsource(kartya_lap.szakasz_token_glossza))
        self.assertIn('bdb_olvasoi_glossza', inspect.getsource(kartya_lap._kibontott_cim))
        blokkok = open(kozos.GYOKER + '/eszkozok/olvaso_szerver/blokkok.py', encoding='utf-8').read()
        self.assertIn('szotari_glossza.bdb_olvasoi_glossza(', blokkok)


class B4_TagolatlanThayer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from lapgen import bemenet
        from lapgen.bemenet import gerinc as GB, ubs
        b = bemenet.Bemenet(kozos.GYOKER)
        cls.g, cls.fd = GB.gerinc(b), ubs.b14_forditasok(b)
        cls.f = SimpleNamespace(forditasok=cls.fd, szotar_thayer='Thayer', utvonal=lambda *a: 'x')

    def _token(self, strong, vers):
        from lapgen.szamitas import szotari_gerinc as SG
        from lapgen.szoveg import Igehely
        sor = SimpleNamespace(szotar=SimpleNamespace(ertek=''), jelentes_szam=SimpleNamespace(ertek=''), entry=None)
        eredeti = SG._cimke_token
        SG._cimke_token = lambda *a, **k: (None, '', [])     # a kutatói hozzárendelés nincs: csak a szó saját szócikke
        try:
            return SG.token_jelentes(self.g, self.f, sor, Strong(strong), [Igehely(vers)])
        finally:
            SG._cimke_token = eredeti

    def test_g0012_szocikk_egesze_a_fej_cimkevel(self):
        from lapgen.ertekek import JelentesFajta
        for vers in ('Luk 8:31', 'Jel 20:3'):
            t = self._token('G0012', vers)
            self.assertIs(t.fajta, JelentesFajta.SZOCIKK_EGESZE, vers)
            self.assertTrue(t.cimke._szegmensek[0][1].startswith('mélység'), vers)

    def test_a_kartya_es_a_2_tabla_ugyanazt_a_dontest_hasznalja(self):
        tagolatlan, cimke, glossza = self.g.thayer_tagolatlan('G0012', self.fd)
        self.assertTrue(tagolatlan)
        self.assertTrue(cimke is not None and glossza is None)
        import inspect
        from lapgen.bemenet import kartya_lap
        self.assertIn('thayer_tagolatlan', inspect.getsource(kartya_lap._olvasoi))

    def test_tagolt_thayer_szo_valtozatlan(self):
        from lapgen.ertekek import JelentesFajta
        self.assertEqual(self.g.thayer_tagolatlan('G1941', self.fd)[0], False)
        self.assertIsNot(self._token('G1941', 'ApCsel 2:21').fajta, JelentesFajta.SZOCIKK_EGESZE)

    def test_a_thayerben_nem_szereplo_szo_nem_tagolatlan(self):
        self.assertFalse(self.g.thayer_tagolatlan('G9999', self.fd)[0])

    def test_h2555_heber_tagolatlan_valtozatlan(self):
        from lapgen.ertekek import JelentesFajta
        self.assertTrue(self.g.tagolatlan('H2555')[0])
        self.assertIs(self._token('H2555', '1Móz 6:11').fajta, JelentesFajta.SZOCIKK_EGESZE)


class HeberPluszSzemely(unittest.TestCase):
    """fcdad130a: a „héber + személy” szerkezet a jelentés része; a héber elöljáró nem vágódik le és nem vész el
    (H7121 Qal 5.a). Régi kimenet: '+ személy' / 'hívni valakit'."""
    G = szotari_glossza

    def test_heber_eloljaro_plusz_szemely_a_glossza(self):
        cases = (
            ('a. ל + személy: 1Móz 12:18; 20:8-9', 'ל + személy'),
            ('אֶל + személy: 1Móz 3:9', 'אֶל + személy'),
        )
        for hu, vart in cases:
            with self.subTest(hu=hu):
                self.assertEqual(self.G.bdb_olvasoi_glossza('', '', hu), vart)

    def test_magyar_glossza_utan_heber_plusz_szemely_nem_vagodik(self):
        self.assertEqual(self.G.bdb_olvasoi_glossza('', '', 'hívni valakit ל + személy 1Móz 12:18'),
                         'hívni valakit ל + személy')

    def test_negativ_kontroll_heber_utan_nincs_plusz(self):
        self.assertEqual(self.G.bdb_olvasoi_glossza('', '', 'גדל nagynak lenni 1Móz 3:9'), 'nagynak lenni')


class VonzatJegyzetLe(unittest.TestCase):
    """F241-D20: a vonzat-jegyzet nem glossza; a jelentés-tag marad, a héber névtöredék üres, a szerkezet-fejléc marad."""
    G = szotari_glossza

    def test_jelentes_tag_marad(self):
        for g, vart in (('siet, igyekszik, ל + főnévi igenév követi', 'siet, igyekszik'),
                        ('biztosítani, magának biztosítani, mindig ל + suffixummal követi',
                         'biztosítani, magának biztosítani'),
                        ('szorít, sürget, עַל + infinitivus követi', 'szorít, sürget'),
                        ('befejezni valaminek a megtételét, rendszerint utána ל + infinitivus',
                         'befejezni valaminek a megtételét')):
            with self.subTest(g=g):
                self.assertEqual(self.G.vonzat_jegyzet_le(g), vart)

    def test_csak_jegyzet_vagy_nev_ures(self):
        for g in ('׳א + más szám általában megelőzi', 'rendszerint utána לְ + infinitivus'):
            with self.subTest(g=g):
                self.assertIsNone(self.G.vonzat_jegyzet_le(g))

    def test_fejlec_es_logo_plusz(self):
        self.assertEqual(self.G.vonzat_jegyzet_le('ל + személy'), 'ל + személy')
        self.assertEqual(self.G.vonzat_jegyzet_le('אֶל + személy'), 'אֶל + személy')
        self.assertEqual(self.G.vonzat_jegyzet_le('a dolgot jelölő ל +'), 'a dolgot jelölő ל')

    def test_ellenpelda_heber_nelkuli_nem_valtozik(self):
        for g in ('siet, igyekszik', 'nagynak lenni', None, 'tárgyesettel +', 'csonka, +'):   # a héber nélküli „+” nem vág
            self.assertEqual(self.G.vonzat_jegyzet_le(g), g)

    def test_nevtoredek_es_rovid_fejlec(self):    # a független ellenőr: H3460/2, H5838/9, H7651/5
        self.assertEqual(self.G.vonzat_jegyzet_le('יָהוּ+? Zebulon'), 'Zebulon')
        self.assertEqual(self.G.vonzat_jegyzet_le('׳שׁ + más szám'), '׳שׁ + más szám')
        self.assertIsNone(self.G.vonzat_jegyzet_le('׳א + más szám általában megelőzi'))
        self.assertIsNone(self.G.vonzat_jegyzet_le('rendszerint utána לְ + infinitivus'))

    def test_bdb_ag_vegen(self):
        self.assertEqual(self.G.bdb_olvasoi_glossza('3', '', '3 siet, igyekszik, ל + főnévi igenév követi Józs 10:13'),
                         'siet, igyekszik')
        self.assertEqual(self.G.bdb_olvasoi_glossza('2', '', '2 יָהוּ+? Zebulon 1Krón 27:19.'), 'Zebulon')


if __name__ == '__main__':
    unittest.main()
