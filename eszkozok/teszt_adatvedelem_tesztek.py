#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Az `adatvedelem_tesztek.py` tesztje: hiányzó fájl nem buktat és név szerint kiíródik; a megjelenő fájl fut és buktat."""
import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import adatvedelem_tesztek as A  # noqa: E402


def ir(g, rel, szoveg):
    ut = os.path.join(g, *rel.split('/'))
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)


class AdatvedelemTeszt(unittest.TestCase):
    def fut(self, g):
        ki = io.StringIO()
        with redirect_stdout(ki):
            kod = A.main(['--gyoker', g])
        return kod, ki.getvalue()

    def test_hianyzo_nem_buktat_de_kiirodik(self):
        with tempfile.TemporaryDirectory() as g:
            kod, ki = self.fut(g)
            self.assertEqual(kod, 0, ki)
            for t in A.TESZTEK + (A.BEOLVASZTO,):
                self.assertIn('HIÁNYZIK', ki)
                self.assertIn(t, ki)

    def test_megjeleno_teszt_fut_es_buktat(self):
        with tempfile.TemporaryDirectory() as g:
            ir(g, A.TESZTEK[2], 'raise SystemExit(0)\n')
            self.assertEqual(self.fut(g)[0], 0)
            ir(g, A.TESZTEK[2], 'raise SystemExit(3)\n')
            kod, ki = self.fut(g)
            self.assertEqual(kod, 1, ki)
            self.assertIn('BUKOTT: %s' % A.TESZTEK[2], ki)

    def test_utomeres_naplonkent_fut_es_buktat(self):
        with tempfile.TemporaryDirectory() as g:
            ir(g, A.BEOLVASZTO, "import sys\nraise SystemExit(1 if sys.argv[1:] == ['utomeres', "
                                "'naplok/BEOLVASZTAS/rossz/naplo.tsv'] else 0)\n")
            kod, ki = self.fut(g)
            self.assertEqual(kod, 0, ki)
            self.assertIn('nincs beolvasztási napló', ki)
            ir(g, 'naplok/BEOLVASZTAS/jo/naplo.tsv', 'x\n')
            self.assertEqual(self.fut(g)[0], 0)
            ir(g, 'naplok/BEOLVASZTAS/rossz/naplo.tsv', 'x\n')
            kod, ki = self.fut(g)
            self.assertEqual(kod, 1, ki)
            self.assertIn('BUKOTT: utómérés: naplok/BEOLVASZTAS/rossz/naplo.tsv', ki)


if __name__ == '__main__':
    unittest.main(verbosity=1)
