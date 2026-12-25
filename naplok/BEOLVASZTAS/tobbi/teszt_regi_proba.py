#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: a `regi_proba.py`: a tárolt mezők újraszámolva egyeznek, az elrontott sor bukik, hiba nélküli sornál megáll.

    python naplok/BEOLVASZTAS/tobbi/teszt_regi_proba.py
"""
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import regi_proba as RP  # noqa: E402


class RegiProba(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sorok = RP.tarolt_sorok()

    def test_a_tarolt_mezok_ujraszamolva_egyeznek(self):
        self.assertEqual(RP.vizsgal(self.sorok)[0], [])

    def test_elrontott_sor_bukik(self):
        azon, tarolt, szamol = self.sorok[0]
        self.assertEqual(RP.vizsgal([(azon, tarolt + ' x', szamol)])[0], [azon])

    def test_a_meresi_tabla_a_listabol_all_elo(self):
        with open(os.path.join(RP.GY, *RP.MERES.split('/')), encoding='utf-8', newline='') as f:
            self.assertEqual(f.read(), RP.meres_szoveg())

    def test_minden_kezi_itelet_hasznalt(self):
        self.assertEqual(set(RP.iteletek()), {a for a, t, _ in self.sorok if '::kezi: ' in t})

    def test_hiba_nelkuli_sor_megall(self):
        szoveg = 'ἀβαρής, ές, without weight, light, Arist.'
        with self.assertRaises(RP.RegiProbaHiba) as h:
            RP.lsj_mezo('G0000', szoveg, szoveg)
        self.assertIn('G0000', str(h.exception))

    def test_lxx_regi_strong_a_versben_megall(self):
        sor = next(r for r in RP.tabla('lxx_kiserolap.tsv'))
        with self.assertRaises(RP.RegiProbaHiba):
            RP.lxx_mezo(dict(sor, uj=sor['regi'], regi=sor['uj']) if sor['uj'] else dict(sor, uj='G9999'))


if __name__ == '__main__':
    unittest.main()
