"""241 KI23.4: a Thayer-szöveg hivatkozásai az olvasóban — a „, 3Móz 13:17” 3-asa nem folytatásvers, így a következő hivatkozás
nem nyelődik el (`_TH_FOLYT`).

Futtatás: python eszkozok/teszt_futtat.py --fajl teszt_thayer_hivatkozas (DB nem kell).
"""
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)

import blokkok  # noqa: E402


class Folytatas(unittest.TestCase):
    def html(self, szoveg, sorok):
        tj = blokkok._ThayerJelolo(sorok, None, {'2Móz': '2Moz', '3Móz': '3Moz', '1Kor': '1Kor'})
        return str(tj.szoveg(szoveg, '1'))

    def test_konyvnev_elotti_szam_nem_folytatas(self):
        h = self.html('2Móz 4:6, 3Móz 13:17', [('1', '4', '6', '2Móz 4:6'), ('1', '4', '3', '2Móz 4:3'),
                                               ('1', '13', '17', '3Móz 13:17')])
        self.assertIn('/3Moz/13/17', h)
        self.assertNotIn('/2Moz/4/3', h)

    def test_szokozos_konyvnev(self):
        h = self.html('2Móz 4:6, 1 Kor 2:1', [('1', '4', '6', '2Móz 4:6'), ('1', '4', '1', '2Móz 4:1'),
                                              ('1', '2', '1', '1Kor 2:1')])
        self.assertNotIn('/2Moz/4/1', h)

    def test_folytatas_megmarad(self):
        sorok = [('1', '4', '6', '2Móz 4:6'), ('1', '4', '7', '2Móz 4:7'), ('1', '4', '9', '2Móz 4:9')]
        h = self.html('2Móz 4:6, 7, 9kk. vége', sorok)
        for v in ('7', '9'):
            self.assertIn('/2Moz/4/%s' % v, h)


if __name__ == '__main__':
    unittest.main()
