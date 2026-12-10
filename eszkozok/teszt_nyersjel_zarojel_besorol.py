"""Az F0.81 D zárójel-besoroló próbája: szakaszhatár (az angol szakasz is páratlan), fordítási hiba (az angol páros, a magyar nem)
és a DT995-szabály szerinti igazolt horgony (a „)” előtti utolsó szó nyelvfüggetlen, mindkét nyelven egyszer áll)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

import nyersjel_zarojel_besorol as B  # noqa: E402


class Besorol(unittest.TestCase):
    def test_paros_magyar_nincs_besorolva(self):
        self.assertIsNone(B.osztaly('a (b) c', 'a (b) c'))

    def test_szakaszhatar(self):
        self.assertEqual(B.osztaly('x (y', 'x (y')[0], 'szakaszhatar')           # az angol szakasz is páratlan
        self.assertEqual(B.osztaly('y) z', 'y) z')[0], 'szakaszhatar')
        # az angol is páratlan, de a magyar más számú: nem szakaszhatár
        self.assertEqual(B.osztaly('x (y (z', 'x (y z')[:2], ('eltero_a_forrastol', 'angol_is_paratlan'))

    def test_forditasi_hiba_altipusok(self):
        self.assertEqual(B.osztaly('a (b c', 'a (b c)')[:2], ('fordítási hiba', 'hianyzo_zaro'))
        self.assertEqual(B.osztaly('a b) c', '(a b) c')[:2], ('fordítási hiba', 'hianyzo_nyito'))
        self.assertEqual(B.osztaly('a (b)) c', 'a (b) c')[:2], ('fordítási hiba', 'folos_zaro'))
        self.assertEqual(B.osztaly('a ((b) c', 'a (b) c')[:2], ('fordítási hiba', 'folos_nyito'))

    def test_igazolt_horgony_csak_egyertelmuen(self):
        # nyelvfüggetlen horgony (görög szó), mindkét oldalon egyszer, az angolban „)” követi
        self.assertEqual(B.osztaly('a (θαλάσσης stb', 'a (θαλάσσης) stb')[2], ['θαλάσσης'])
        # nem nyelvfüggetlen horgony: nincs igazolás
        self.assertEqual(B.osztaly('a (sea stb', 'a (sea) stb')[2], [])
        # a horgony kétszer áll a magyarban: nincs igazolás
        self.assertEqual(B.osztaly('a (θαλ θαλ stb', 'a (θαλ) stb')[2], [])


if __name__ == '__main__':
    unittest.main()
