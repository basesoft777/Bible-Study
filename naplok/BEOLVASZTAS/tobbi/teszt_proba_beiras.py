#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: a `proba_beiras.py` félbeszakadt beírásnál hangosan szól (a független ellenőr 11. tétele).

Ideiglenes repóban fut, a foltok és a beírás lépései helyettesítve; a repóba nem ír.

    python naplok/BEOLVASZTAS/tobbi/teszt_proba_beiras.py
"""
import contextlib
import io
import os
import re
import shlex
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proba_beiras as P  # noqa: E402


class FelbeszakadtBeiras(unittest.TestCase):
    def setUp(self):
        self._d = tempfile.TemporaryDirectory()
        self.addCleanup(self._d.cleanup)
        self.g = self._d.name
        self.ir('a.tsv', 'eredeti\n')
        for argv in (['init', '-q'], ['config', 'core.autocrlf', 'false'], ['add', '-A'],
                     ['-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'alap']):
            self.git(*argv)

    def git(self, *argv):
        return subprocess.run(['git', '-C', self.g] + list(argv), check=True, capture_output=True).stdout.decode()

    def ir(self, rel, szoveg):
        os.makedirs(os.path.dirname(os.path.join(self.g, rel)) or self.g, exist_ok=True)
        with open(os.path.join(self.g, rel), 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def fut(self, beir):
        """A `main` az előfeltételek és a lépések helyettesítésével. -> (kilépési kód vagy a kivétel neve, stderr)."""
        err = io.StringIO()
        with mock.patch.object(P, 'elofeltetelek', lambda g: []), mock.patch.object(P, 'beir', beir), \
                mock.patch.object(P, 'ellenoriz', lambda g: None), contextlib.redirect_stderr(err), \
                contextlib.redirect_stdout(io.StringIO()):
            try:
                kod = P.main(['--gyoker', self.g, '--ir'])
            except BaseException as e:          # a régi kód átengedte: ezt is mérni kell
                kod = type(e).__name__
        return kod, err.getvalue()

    def felbe(self, kivetel):
        def beir(g, foltok):
            self.ir('a.tsv', 'fel\n')
            self.ir('naplo/uj.tsv', 'uj\n')
            raise kivetel
        return beir

    def test_barmely_kivetelnel_figyelmeztet_es_visszaallithato(self):
        for kivetel in (P.Allj('5 elutasított sor'), RuntimeError('váratlan'), KeyboardInterrupt()):
            with self.subTest(type(kivetel).__name__):
                kod, err = self.fut(self.felbe(kivetel))
                self.assertEqual(kod, 1, err)
                self.assertIn('A FA FÉLIG ÍRT', err)
                parancsok = [shlex.split(s) for s in re.findall(r'^\s*(git -C .*)$', err, re.M)]
                self.assertEqual(len(parancsok), 2, err)
                for p in parancsok:
                    subprocess.run(p, check=True, capture_output=True)
                self.assertEqual(self.git('status', '--porcelain', '-uall'), '')

    def test_iras_elotti_megallasnal_nincs_felig_irt(self):
        def beir(g, foltok):
            raise P.Allj('a folt nem illik')
        kod, err = self.fut(beir)
        self.assertEqual(kod, 1)
        self.assertIn('a fa nem változott', err)
        self.assertNotIn('FÉLIG ÍRT', err)

    def test_nem_tiszta_fan_nem_ir(self):
        self.ir('a.tsv', 'kézi módosítás\n')
        hivas = []
        kod, err = self.fut(lambda g, foltok: hivas.append(g))
        self.assertEqual((kod, hivas), (1, []), err)
        self.assertIn('csak tiszta', err)
        self.assertNotIn('git -C', err, 'nem ajánlhatja a kézi módosítás eldobását')


if __name__ == '__main__':
    unittest.main()
