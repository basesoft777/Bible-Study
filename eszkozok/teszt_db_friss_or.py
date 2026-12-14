#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_db_friss_or.py -- a db_friss_or.py egységtesztje (F241 DB-FRISS-OR), ideiglenes könyvtárban épített kis sqlite DB-kkel, a valódi DB nélkül.
Futtatás: python eszkozok/teszt_db_friss_or.py"""
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

MAPPA = os.path.dirname(os.path.abspath(__file__))
OR = os.path.join(MAPPA, 'db_friss_or.py')
sys.path.insert(0, os.path.join(MAPPA, 'olvaso_szerver'))
import teszt_tervor as T  # noqa: E402


def futtat(db=None, env_db=None):
    env = {k: v for k, v in os.environ.items() if k != 'PARDES_DB'}
    if env_db:
        env['PARDES_DB'] = env_db
    argv = [sys.executable, OR] + (['--db', db] if db else [])
    r = subprocess.run(argv, capture_output=True, encoding='utf-8', errors='replace', env=env)
    return r.returncode, (r.stdout or '') + (r.stderr or '')


class TestDbFrissOr(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.ut = os.path.join(self.tmp.name, 'pardes.db')
        src = T.sema_adatbazis()
        dst = sqlite3.connect(self.ut)
        src.backup(dst)
        src.close()
        self.dst = dst
        self.addCleanup(dst.close)   # Windowson a megnyitott fájl nem törölhető (LIFO: a tmp takarítása előtt)

    def test_egyezo_sema_rendben(self):
        self.dst.close()
        rc, ki = futtat(db=self.ut)
        self.assertEqual(rc, 0, ki)
        self.assertIn('RENDBEN: a DB sémája egyezik', ki)

    def test_hianyzo_index_bukas(self):
        con = self.dst
        olvaso = T.olvaso_tablak({r[0] for r in con.execute('SELECT tbl_name FROM sqlite_master')})
        idx = [n for n, tb in con.execute("SELECT name, tbl_name FROM sqlite_master WHERE type='index' AND name LIKE 'ix_%' AND sql IS NOT NULL")
               if tb in olvaso]
        self.assertTrue(idx, 'nincs az olvasó tábláján ix_ index a tárolt sémában')
        con.execute('DROP INDEX "%s"' % idx[0])
        con.commit()
        con.close()
        rc, ki = futtat(db=self.ut)
        self.assertEqual(rc, 1, ki)
        self.assertTrue(ki.startswith('BUKÁS: a DB elavult a sémához képest'), ki)
        self.assertIn(idx[0], ki)
        self.assertIn('sqlite_epit.py --mod teljes', ki)
        self.assertIn('--sema-ment', ki)
        self.assertIn('rebase', ki)

    def test_nincs_pardes_db_nem_merheto(self):
        rc, ki = futtat()
        self.assertEqual(rc, 0, ki)
        self.assertIn('nem mérhető', ki)
        rc, ki = futtat(env_db=os.path.join(self.tmp.name, 'nincs.db'))
        self.assertEqual(rc, 0, ki)
        self.assertIn('nem mérhető', ki)

    def test_serult_db_nem_merheto_kilepes_2(self):
        self.dst.close()
        with open(self.ut, 'wb') as f:
            f.write(b'ez nem sqlite adatbazis' * 200)
        rc, ki = futtat(db=self.ut)
        self.assertEqual(rc, 2, ki)
        self.assertIn('HIBA: a DB-frissesség nem mérhető', ki)
        self.assertNotIn('elavult', ki)

    def test_kornyezeti_valtozobol(self):
        self.dst.close()
        rc, ki = futtat(env_db=self.ut)
        self.assertEqual(rc, 0, ki)
        self.assertIn('RENDBEN', ki)


if __name__ == '__main__':
    unittest.main()
