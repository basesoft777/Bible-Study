"""F278, D csoport: a bekötés vége (D-1: a HF48 ragos száma, a K19 számos „más szó” címkéje) és a 3. kör kész lapot néző
kapui (D-2).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f278_d
"""
import sys
import unittest

import kozos
from lapgen.megjelenites.md import hatastortenet as MD
from teszt_f278_c3 import cella_szoveg, cellak, modell, sorok

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class D1_Bekotes(unittest.TestCase):
    def test_istentiszt_hf48_betura(self):
        szov = ' '.join(sorok(MD._usz, modell('ISTENTISZT-001').usz))
        self.assertIn(
            'A Vulgata az újszövetségi helyeken 4/4 versben az *invoc-* szócsaládot használja; a formula azon 15 '
            'ószövetségi versében, ahol a görög fordításban ugyanez a görög szócsalád áll, a 13 ellenőrzött latin '
            'versből 12-ben (2 vershez itt nincs ellenőrzött latin adat): a latin szóválasztás a két szövetség '
            'között csak részben egyezik.', szov)

    def test_istentiszt_targum_k19_betura(self):
        self.assertEqual(
            cella_szoveg(cellak('ISTENTISZT-001')[0]).split(': nincs Targum-forrás')[0],
            'צְלָא (celá) · 5/7; két versben más szó: 2Móz 33:19: קְרָא (kerá); 2Móz 34:5: קְרָא (kerá); hat vershez itt '
            'nincs ellenőrzött adat: 1Kir 18:24, 1Kir 18:25, 1Kir 18:26, 2Kir 5:11, Jóel 2:32, Sof 3:9; Zsolt 116:4, '
            'Zsolt 116:13, Zsolt 116:17')


if __name__ == '__main__':
    unittest.main()
