"""241 KI23.4: a Thayer-kártyán a „[…]” jelet tartalmazó szócikk végén egyszer áll a hiányjel magyarázata.

Futtatás: python eszkozok/teszt_futtat.py --fajl teszt_thayer_hianyjel (DB nem kell: memóriabeli sqlite).
"""
import os
import sqlite3
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)

import blokkok  # noqa: E402

MONDAT = 'A […] helyen a forrásszövegből kiesett egy igehely.'


class Hianyjel(unittest.TestCase):
    def html(self, *szovegek):
        con = sqlite3.connect(':memory:')
        con.execute('CREATE TABLE forditasok (szotar TEXT, strong TEXT, jelentes_szam TEXT, forditas_hu TEXT, mezo TEXT)')
        con.execute('CREATE TABLE thayer_szakaszok (strong TEXT, sorszam TEXT, utvonal TEXT, jel TEXT, szoveg TEXT)')
        for n, t in enumerate(szovegek, 1):
            con.execute('INSERT INTO forditasok VALUES (?,?,?,?,?)', ('Thayer', 'G1311', 'sz%d' % n, t, 'x'))
            con.execute('INSERT INTO thayer_szakaszok VALUES (?,?,?,?,?)', ('G1311', str(n), '-/%d/-' % n, '%d.' % n, 'en'))

        class K:
            pass

        class Kozos:
            slug = {}
        k = K()
        k.con, k.strong, k.ig, k.kozos = con, 'G1311', None, Kozos()
        return str(blokkok._r_magyar_gorog(blokkok._f_magyar_gorog(k), k))

    def test_egyszer_a_szocikk_vegen(self):
        h = self.html('egy; […]; vége', 'kettő; […]; vége')
        self.assertEqual(h.count(MONDAT), 1)
        self.assertGreater(h.index(MONDAT), h.rindex('kettő'))

    def test_jel_nelkul_nincs(self):
        self.assertNotIn(MONDAT, self.html('egy [sic] ... vége', 'Jóel 2:32 ([…])'))


if __name__ == '__main__':
    unittest.main()
