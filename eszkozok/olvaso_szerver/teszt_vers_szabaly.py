"""F241-K45 (DT-F241z): a szabály szerinti réteg az olvasóban — a lekérdezés (`vers_szabaly`, `vers_nyelvtani`) és „A BDB besorolása”
doboz (`_ebben_html`): a szabálysor külön felirattal áll, az idézett besorolástól elválasztva; az idézett vers a régi úton marad.

Futtatás: python eszkozok/teszt_futtat.py --fajl teszt_vers_szabaly (DB nem kell: memóriabeli sqlite).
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
import lekerdezesek as q  # noqa: E402
from feliratok import F  # noqa: E402


def adatbazis():
    con = sqlite3.connect(':memory:')
    con.execute('CREATE TABLE vers_szabaly_pont (nyelv, strong, karoli_vers, token, alak, szabaly, valtozat, szerep, glossza, '
                'pont_sorszam, szakasz, resz, utvonal, bizonyitek, idezett, egyezik, bizonyossag, proveniencia)')
    con.execute('CREATE TABLE vers_nyelvtani_lista (nyelv, strong, valtozat, szerep, glossza, forras, proveniencia)')
    con.executemany('INSERT INTO vers_szabaly_pont VALUES (%s)' % ','.join('?' * 18), [
        ('H', 'H1961', '1Móz 12:14', 'o1', 'ויהי', 'wayhi', 'alpha_beta', '', '', '7', '', 'I', 'Qal/2/a', 'ויהי', 'nem', '',
         'szabaly', 'scope=wayhi:H1961 | forras=t | ts=t'),
        ('H', 'H6440', '1Móz 18:22', 'o2', 'לפני', 'nyelvtani_panim', 'lifne', 'elöljárós összetétel (lifnê)', 'előtt', '', '', '',
         '', '', 'nem', '', 'szabaly', 'scope=nyelvtani_panim:H6440 | forras=t | ts=t')])
    con.executemany('INSERT INTO vers_nyelvtani_lista VALUES (?,?,?,?,?,?,?)', [
        ('H', 'H0413', '', 'elöljáró', '-hoz, felé', 'x', 'manual'),
        ('H', 'H6440', 'lifne', 'elöljárós összetétel (lifnê)', 'előtt', 'x', 'manual')])
    return con


class Lekerdezes(unittest.TestCase):
    def test_sorok(self):
        con = adatbazis()
        r = q.vers_szabaly(con, 'H1961', '1Móz 12:14')
        self.assertEqual([(x['szabaly'], x['utvonal'], x['idezett']) for x in r], [('wayhi', 'Qal/2/a', 'nem')])
        self.assertEqual(q.vers_szabaly(con, 'H1961', '1Móz 1:1'), [])
        self.assertEqual(q.vers_nyelvtani(con, 'H0413'), ('elöljáró', '-hoz, felé'))
        self.assertIsNone(q.vers_nyelvtani(con, 'H6440'))           # csak feltétellel (versenként, a szabálytáblából)

    def test_hianyzo_tabla(self):
        con = sqlite3.connect(':memory:')
        self.assertIsNone(q.vers_szabaly(con, 'H1961', '1Móz 12:14'))
        self.assertIsNone(q.vers_nyelvtani(con, 'H0413'))


class Vj:
    """A `VersJelolo` helyett: a megjelenített bontás egy csomópontja (I. rész, Qal 2. a.), idézett sor nélkül."""
    def __init__(self, eros=()):
        self.van, self.eros, self.gyenge, self.torzs_jel, self.torzs_id = True, list(eros), [], set(), {}
        self.csp = {(blokkok._cimke({'szakasz': '', 'resz': 'I'}), 'Qal/2/a'): 'bdb-t0-2-a'}

    def pont_nev(self, r):
        return 'Qal 2. a.'


class Doboz(unittest.TestCase):
    def test_szabaly_pont_kulon_felirattal(self):
        sz = q.vers_szabaly(adatbazis(), 'H1961', '1Móz 12:14')
        h = str(blokkok._ebben_html(Vj(), '1Móz 12:14', None, sz, None))
        self.assertIn(F('szk.szabaly_pont'), h)
        self.assertIn('href="#bdb-t0-2-a"', h)
        self.assertNotIn(F('szk.besorolas_nem_idezi'), h)
        self.assertNotIn(F('szk.besorolas_pont'), h)               # nem keveredik az idézett besorolással

    def test_szabaly_nelkul_a_regi_mondat(self):
        h = str(blokkok._ebben_html(Vj(), '1Móz 12:14', None, [], None))
        self.assertIn(F('szk.besorolas_nem_idezi'), h)
        self.assertNotIn(F('szk.szabaly_pont'), h)

    def test_idezett_versnel_nincs_szabalypont(self):
        sz = [dict(x, idezett='ketes') for x in q.vers_szabaly(adatbazis(), 'H1961', '1Móz 12:14')]
        h = str(blokkok._ebben_html(Vj(), '1Móz 12:14', None, sz, None))
        self.assertNotIn(F('szk.szabaly_pont'), h)

    def test_nyelvtani_szerep(self):
        sz = q.vers_szabaly(adatbazis(), 'H6440', '1Móz 18:22')
        h = str(blokkok._ebben_html(Vj(), '1Móz 18:22', None, sz, None))
        self.assertIn(F('szk.szabaly_nyelvtani', szerep='elöljárós összetétel (lifnê)', glossza='előtt'), h)
        self.assertNotIn(F('szk.besorolas_nem_idezi'), h)
        h = str(blokkok._ebben_html(Vj(), '1Móz 1:1', None, [], ('elöljáró', '-hoz, felé')))
        self.assertIn(F('szk.szabaly_nyelvtani', szerep='elöljáró', glossza='-hoz, felé'), h)


if __name__ == '__main__':
    unittest.main(verbosity=1)
