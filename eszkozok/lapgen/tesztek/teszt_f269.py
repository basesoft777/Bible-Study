"""F269 (241 Z20, 1. kör): a négy hibafajta generátor-javításai, kis egységeken (lapgenerálás nélkül).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f269
"""
import sys
import unittest

import kozos  # noqa: F401  (az útvonalat állítja be)
import szotari_glossza
from lapgen.bemenet import gerinc
from lapgen.bemenet.dontes import Ok
from lapgen.bemenet.konyvek import Konyvek
from lapgen.szamitas import vizsgalat
from lapgen.szoveg import Kezi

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


class Hf113Sorrend(unittest.TestCase):
    KONYVEK = Konyvek({'1Móz': 0, '2Móz': 1, 'Préd': 2}, frozenset(), {})

    def _versek(self, versek):
        ok = Ok(Kezi('Ok', 'cimke'), None)
        return [h.kod for h in vizsgalat._okcsoport(ok, len(versek), versek, self.KONYVEK).versek]

    def test_kanoni_sorrend(self):
        self.assertEqual(self._versek(['Préd 1:13', 'Préd 1:2', '1Móz 3:1']), ['1Móz 3:1', 'Préd 1:2', 'Préd 1:13'])

    def test_mar_rendezett_valtozatlan(self):
        self.assertEqual(self._versek(['1Móz 3:1', 'Préd 1:2']), ['1Móz 3:1', 'Préd 1:2'])


if __name__ == '__main__':
    unittest.main()
