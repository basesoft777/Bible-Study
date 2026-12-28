#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: a `lsj_kotojel.tsv` a beadandó lista kötőjeles alakjait fedi, minden sor címszó vagy indokolt kivétel (XML nélkül).

    python naplok/BEOLVASZTAS/tobbi/teszt_lsj_kotojel.py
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
import lsj_kotojel as K  # noqa: E402

HIBAS = ('ἄλᾰβ-στρος', 'ἀπό-ττω', 'παν-χεύς', 'χείμ-ρρους', 'τετρᾰκοσι-κάτιοι')


class Kotojel(unittest.TestCase):
    def test_a_lista_a_beadando_alakokat_fedi(self):
        self.assertEqual({(r['strong'], r['alak']) for r in K.tsv(K.LISTA)}, K.beadando_alakok())

    def test_minden_sor_cimszo_vagy_indokolt_kivetel(self):
        kivetel = K.kivetelek()
        rossz = []
        for r in K.tsv(K.LISTA):
            k = (r['strong'], r['alak'])
            if not (r['eredmeny'] == 'cimszo' and r['azonosito'] or
                    r['eredmeny'] == 'atnezett' and k in kivetel and kivetel[k]['indok'].strip()):
                rossz.append('%s %s' % k)
        self.assertEqual(rossz, [])

    def test_ismeretlen_alaku_probasor_bukik(self):
        ki, hiba = K.sorok({('G0000', 'ἀβγ-δεζ')}, {'αβγ': 'x'}, {})
        self.assertEqual(ki[0][2], 'ismeretlen')
        self.assertTrue(hiba)
        self.assertEqual(K.sorok({('G0000', 'ἀβγ-δεζ')}, {'αβγδεζ': 'x'}, {})[1], [])
        self.assertTrue(K.sorok(set(), {}, {('G0000', 'ἀβγ-δεζ'): {'indok': 'x'}})[1], 'fölösleges kivétel')

    def test_az_ismert_hibas_alakok_nincsenek_a_cellakban(self):
        for r in K.tsv('lsj_csere_irhato.tsv'):
            for h in HIBAS:
                self.assertNotIn(h, r['uj'], r['kulcs'])


if __name__ == '__main__':
    unittest.main()
