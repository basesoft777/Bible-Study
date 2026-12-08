#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/teszt_f278_b.py -- F278.B-2: a forditasok.tsv hash-csoport kapuja
(`ellenoriz.forditas_hash_csoport_jelzesek`): azonos forras_hash és azonos fordítás
több Strongnál, eltérő definicio_hu mellett JELZÉS; a valódi táblán a G1944/G2671
csoport (B-1 előtt 1) B-1 után nem jelez.

    python eszkozok/teszt_f278_b.py
"""

import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import ellenoriz as E  # noqa: E402
import general as G  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sor(strong, mezo, hu, jsz='33.474', h='aaa', allapot='kezi'):
    return {'szotar': 'UBS_DNTG', 'strong': strong, 'entry_id': 'x' + strong, 'jelentes_szam': jsz,
            'mezo': mezo, 'forras_hash': h, 'forditas_hu': hu, 'allapot': allapot}


class HashCsoportKapu(unittest.TestCase):
    def test_rossz_ket_strong_azonos_hash_elteroo_definicio(self):
        sorok = [sor('G1', 'glosszak_hu', 'átkozott'), sor('G2', 'glosszak_hu', 'átkozott'),
                 sor('G1', 'definicio_hu', 'állapotra vonatkozó'), sor('G2', 'definicio_hu', 'az, amit megátkoztak')]
        self.assertEqual(len(E.forditas_hash_csoport_jelzesek(sorok)), 1)

    def test_jo_azonos_definicio(self):
        sorok = [sor('G1', 'glosszak_hu', 'átkozott'), sor('G2', 'glosszak_hu', 'átkozott'),
                 sor('G1', 'definicio_hu', 'azonos'), sor('G2', 'definicio_hu', 'azonos')]
        self.assertEqual(E.forditas_hash_csoport_jelzesek(sorok), [])

    def test_eltero_fordites_mar_nem_csoport(self):
        sorok = [sor('G1', 'glosszak_hu', 'átkozott'), sor('G2', 'glosszak_hu', 'átkozott dolog'),
                 sor('G1', 'definicio_hu', 'a'), sor('G2', 'definicio_hu', 'b')]
        self.assertEqual(E.forditas_hash_csoport_jelzesek(sorok), [])

    def test_elavult_kimarad(self):
        sorok = [sor('G1', 'glosszak_hu', 'átkozott'), sor('G2', 'glosszak_hu', 'átkozott', allapot='elavult'),
                 sor('G1', 'definicio_hu', 'a'), sor('G2', 'definicio_hu', 'b')]
        self.assertEqual(E.forditas_hash_csoport_jelzesek(sorok), [])

    def test_valodi_b14_g2671_mar_nem_jelez(self):
        _, sorok = G.tsv_beolvas(os.path.join(ROOT, 'adat', 'forditasok.tsv'))
        self.assertEqual(E.forditas_hash_csoport_jelzesek(sorok), [])
        g = [s for s in sorok if s['strong'] == 'G2671' and s['jelentes_szam'] == '33.474' and s['mezo'] == 'glosszak_hu']
        self.assertEqual(g[0]['forditas_hu'], 'átkozott dolog; ami átok alatt áll')
        self.assertTrue(g[0]['megjegyzes'].startswith('manual'))


if __name__ == '__main__':
    unittest.main()
