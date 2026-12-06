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


if __name__ == '__main__':
    unittest.main()
