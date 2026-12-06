"""F269 (241 Z20, 1. kör): a négy hibafajta generátor-javításai, kis egységeken (lapgenerálás nélkül).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f269
"""
import sys
import unittest

import kozos  # noqa: F401  (az útvonalat állítja be)
import szotari_glossza
from lapgen.bemenet import gerinc

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class Hf01PeldaMellekmondat(unittest.TestCase):
    def test_h8415_2_szakasz(self):
        szoveg = '2 (mély) tenger, amely elborítja Tírust Ez 26:19 (…), a teofániánál zúg Hab 3:10; …'
        glossza = szotari_glossza.olvasoi_glossza('2', '', szoveg)
        self.assertEqual(gerinc.pelda_mellekmondat_nelkul(glossza), '(mély) tenger')

    def test_rol_szo_marad_nincs(self):
        self.assertIsNone(gerinc.pelda_mellekmondat_nelkul('Istenről, aki megdorgálja a nemzeteket'))
        self.assertIsNone(gerinc.pelda_mellekmondat_nelkul('Istenről, aki megdorgálja a nemzeteket', ''))

    def test_valtozatlan(self):
        self.assertEqual(gerinc.pelda_mellekmondat_nelkul('tenger'), 'tenger')
        self.assertEqual(gerinc.pelda_mellekmondat_nelkul('erős tenger, amely elborítja a…'),
                         'erős tenger, amely elborítja a…')
        self.assertIsNone(gerinc.pelda_mellekmondat_nelkul(None))

    def test_jovahagyott_cimke_nem_valtozik(self):
        self.assertEqual(gerinc.pelda_mellekmondat_nelkul('a megművelt föld, amely táplál', 'a megművelt föld, amely táplál'),
                         'a megművelt föld, amely táplál')


if __name__ == '__main__':
    unittest.main()
