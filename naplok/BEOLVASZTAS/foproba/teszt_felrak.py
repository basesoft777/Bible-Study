#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A `felrak.py` hét esete ideiglenes repóban: pontos, háromutas, kulcsolt tábla, két beszúrás, soros csere, valódi ütközés (F241-KI23.26).

    python naplok/BEOLVASZTAS/foproba/teszt_felrak.py"""
import contextlib
import io
import os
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
import felrak as R  # noqa: E402

TABLA = 'adat/a.tsv'
ALAP = 'k\tv\n' + ''.join('s%d\t%d\n' % (i, i) for i in range(1, 13))


class Felrak(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.g = d.name
        self.git('init', '-q')
        self.git('config', 'core.autocrlf', 'false')
        self.ir(TABLA, ALAP)
        self.ir('eszkozok/b.py', 'x = 1\n')
        self.ment()

    def git(self, *a):
        return subprocess.run(['git', '-C', self.g, '-c', 'user.name=t', '-c', 'user.email=t@t'] + list(a), check=True,
                              capture_output=True).stdout

    def ir(self, rel, t):
        p = os.path.join(self.g, *rel.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='') as f:
            f.write(t)

    def ment(self):
        self.git('add', '-A')
        self.git('commit', '-q', '-m', 'x')

    def olvas(self, rel):
        with open(os.path.join(self.g, *rel.split('/')), encoding='utf-8', newline='') as f:
            return f.read()

    def folt(self, uj, kod='x = 1\n'):
        """A folt az alapra készül; utána a fa visszaáll."""
        self.ir(TABLA, uj)
        self.ir('eszkozok/b.py', kod)
        d = self.git('diff')
        self.git('checkout', '-q', '--', '.')
        p = os.path.join(self.g, '.git', 'f.patch')
        with open(p, 'wb') as f:
            f.write(d)
        return p

    def fut(self, p, mit='adat'):
        n = os.path.join(self.g, '.git', 'naplo.tsv')
        if os.path.exists(n):
            os.remove(n)
        with mock.patch.object(sys, 'argv', ['felrak.py', self.g, mit, n, p]), contextlib.redirect_stdout(io.StringIO()):
            kod = R.main()
        with open(n, encoding='utf-8') as f:
            return kod, [x.split('\t')[2] for x in f.read().strip().split('\n')]

    def test_pontos_es_a_kodresz_kimarad(self):
        p = self.folt(ALAP.replace('s2\t2', 's2\tuj'), 'x = 2\n')
        self.assertEqual(self.fut(p), (0, ['pontos']))
        self.assertEqual((self.olvas(TABLA), self.olvas('eszkozok/b.py')), (ALAP.replace('s2\t2', 's2\tuj'), 'x = 1\n'))
        self.assertEqual(self.fut(p, 'kod'), (0, ['pontos']))
        self.assertEqual(self.olvas('eszkozok/b.py'), 'x = 2\n')

    def ket_oldal(self, folt, mai):
        p = self.folt(folt)
        self.ir(TABLA, mai)
        self.ment()
        return self.fut(p)

    def test_haromutas(self):
        self.assertEqual(self.ket_oldal(ALAP.replace('s2\t2', 's2\tuj'), ALAP.replace('s4\t4', 's4\tmai')), (0, ['haromutas']))
        self.assertEqual(self.olvas(TABLA), ALAP.replace('s2\t2', 's2\tuj').replace('s4\t4', 's4\tmai'))

    def test_kulcsolt_szomszedos_sorok(self):
        self.assertEqual(self.ket_oldal(ALAP.replace('s2\t2', 's2\tuj'), ALAP.replace('s3\t3', 's3\tmai')), (0, ['kulcsolt']))
        self.assertEqual(self.olvas(TABLA), ALAP.replace('s2\t2', 's2\tuj').replace('s3\t3', 's3\tmai'))

    def test_ket_beszuras_a_tabla_soraihoz(self):
        self.assertEqual(self.ket_oldal(ALAP + 's12\tfolt\n', ALAP + 't\tmai1\nt\tmai2\n'), (0, ['kulcsolt']))
        self.assertEqual(self.olvas(TABLA), ALAP + 's12\tfolt\nt\tmai1\nt\tmai2\n')

    def test_soros_csere_torolt_szomszedokkal(self):
        torolt = ALAP.replace('s1\t1\n', '').replace('s3\t3\n', '').replace('s4\t4\n', '')
        self.assertEqual(self.ket_oldal(ALAP.replace('s2\t2', 's2\tuj'), torolt), (0, ['kulcsolt']))
        self.assertEqual(self.olvas(TABLA), torolt.replace('s2\t2', 's2\tuj'))

    def test_soros_csere_torolt_sorra_utkozik(self):
        self.assertEqual(self.ket_oldal(ALAP.replace('s2\t2', 's2\tuj'), ALAP.replace('s2\t2\n', '').replace('s3\t3\n', '')),
                         (1, ['UTKOZIK']))

    def test_azonos_sor_ket_valtozata_utkozik(self):
        self.assertEqual(self.ket_oldal(ALAP.replace('s2\t2', 's2\tuj'), ALAP.replace('s2\t2', 's2\tmai')), (1, ['UTKOZIK']))
        self.assertIn('<<<<<<< mai fa', self.olvas(TABLA))


if __name__ == '__main__':
    unittest.main()
