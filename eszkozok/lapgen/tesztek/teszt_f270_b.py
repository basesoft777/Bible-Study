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
        sor = {'utvonal': '1', 'sorszam': 3, 'nyers': '26:35', 'okkod': 'forras_javitas', 'vers_feloldas': ''}
        p = K.bdb_pontok(self._g(sor), 'H8034', ['1Móz 26:25'], {}, self.FA)
        self.assertEqual(p.celok[('B1', '1')], [('1Móz 26:35', 3, '1Móz 26:25')])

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
                        ('6 imperfectummal) sőt, amikor JSir 3:8, még amikor Péld 22:6', 'imperfectummal) sőt, amikor JSir')):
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
        self.assertIn('bdb_olvasoi_glossza', inspect.getsource(kartya_lap._olvasoi))
        self.assertIn('bdb_olvasoi_glossza', inspect.getsource(GB.Gerinc.szakasz_glossza))
        blokkok = open(kozos.GYOKER + '/eszkozok/olvaso_szerver/blokkok.py', encoding='utf-8').read()
        self.assertIn('szotari_glossza.bdb_olvasoi_glossza(', blokkok)


if __name__ == '__main__':
    unittest.main()
