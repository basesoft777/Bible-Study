"""F270, B csoport: a 4.2-es szókártya és a 2. tábla (HF30 sajtóhibás BDB-hely, HF31 a Thayer valódi jelentése,
HF-K4 a BDB-glossza első tagmondata, HF-F270b a tagolatlan Thayer-szócikk).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f270_b
"""
import sys
import unittest
from types import SimpleNamespace

import kozos  # noqa: F401  (az útvonalat állítja be)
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


if __name__ == '__main__':
    unittest.main()
