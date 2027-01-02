#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A `javitas2` jegyzék és a `foproba.py olvaso` jegyzék-kapuja kis ideiglenes repón (F241-KI23.26, DT-F241dni).

    python naplok/BEOLVASZTAS/foproba/teszt_jegyzek_javitas2.py"""
import contextlib
import hashlib
import io
import os
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import foproba as F  # noqa: E402
import jegyzek_javitas2 as J  # noqa: E402


class Javitas2(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.gy = self.tmp.name
        self.eredeti = F.GY, F.ITT
        F.GY, F.ITT = self.gy, os.path.join(self.gy, J.REL)
        self.git('init', '-q')
        self.ir('adat/a.tsv', 'lanc\n')
        self.ir('adat/regi.tsv', 'torlendo\n')
        for l in F.LEPESEK:
            sorok = '%s\tadat/a.tsv\n' % hashlib.sha256(b'lanc\n').hexdigest() if l == 'proza' else ''
            self.ir('%s/jegyzek/%s.tsv' % (J.REL, l), '# teszt\nsha256\tut\n' + sorok)
        self.alap = self.commit()
        self.ir('adat/a.tsv', 'beolvasztva\n')
        self.ir('adat/új tábla.tsv', 'uj\n')
        os.remove(os.path.join(self.gy, 'adat/regi.tsv'))
        self.fej = self.commit()
        self.f = type('Fa', (), {'git': F.Futas.git})()

    def tearDown(self):
        F.GY, F.ITT = self.eredeti
        self.tmp.cleanup()

    def git(self, *argv):
        return subprocess.run(['git', '-C', self.gy, '-c', 'user.name=teszt', '-c', 'user.email=teszt@teszt.invalid',
                               '-c', 'core.autocrlf=false', '-c', 'commit.gpgsign=false'] + list(argv),
                              check=True, capture_output=True).stdout.decode('utf-8').strip()

    def commit(self):
        self.git('add', '-A')
        self.git('commit', '-q', '-m', 'teszt')
        return self.git('rev-parse', 'HEAD')

    def ir(self, ut, szoveg):
        t = os.path.join(self.gy, ut)
        os.makedirs(os.path.dirname(t), exist_ok=True)
        with open(t, 'w', encoding='utf-8', newline='\n') as g:
            g.write(szoveg)

    def jegyzek(self, *argv):
        with contextlib.redirect_stdout(io.StringIO()):
            return J.main(list(argv), gy=self.gy, alap=self.alap)

    def test_jegyzek_nelkul_megall(self):
        with self.assertRaisesRegex(F.Allj, 'proza lépés óta változott: adat/a.tsv'):
            F.jegyzekek_ellenoriz(self.f)

    def test_jegyzekkel_atmegy(self):
        self.assertEqual(self.jegyzek('--ts', '2026-01-01'), 0)
        F.jegyzekek_ellenoriz(self.f)
        sorok = F.tsv(os.path.join(self.gy, J.CEL))
        self.assertEqual([r['ut'] for r in sorok], ['adat/a.tsv', 'adat/regi.tsv', 'adat/új tábla.tsv'])
        self.assertEqual(sorok[1]['sha256'], 'törölve')
        self.commit()
        F.jegyzekek_ellenoriz(self.f)
        self.assertEqual(self.jegyzek('--ellenoriz'), 0)

    def test_utolag_atirt_adatfajl_megallit(self):
        self.jegyzek()
        self.ir('adat/a.tsv', 'utolag\n')
        with self.assertRaisesRegex(F.Allj, 'javitas2 jegyzék óta változott: adat/a.tsv'):
            F.jegyzekek_ellenoriz(self.f)

    def test_csak_a_javitas2_ben_allo_fajl_is_merve(self):
        self.jegyzek()
        self.ir('adat/új tábla.tsv', 'utolag\n')
        with self.assertRaisesRegex(F.Allj, 'javitas2 jegyzék óta változott'):
            F.jegyzekek_ellenoriz(self.f)

    def test_sha_a_commitbol_nem_a_munkafabol(self):
        self.ir('adat/a.tsv', 'commitolatlan\n')
        self.jegyzek()
        self.assertEqual(F.tsv(os.path.join(self.gy, J.CEL))[0]['sha256'], hashlib.sha256(b'beolvasztva\n').hexdigest())

    def test_idegen_fej_a_fejlecben_megallit(self):
        self.jegyzek()
        idegen = self.git('commit-tree', self.git('rev-parse', 'HEAD^{tree}'), '-p', self.alap, '-m', 'oldalag')
        t = os.path.join(self.gy, J.CEL)
        with open(t, encoding='utf-8') as g:
            s = g.read()
        self.ir(J.CEL, s.replace('..' + self.fej[:12], '..' + idegen[:12]))
        with self.assertRaisesRegex(F.Allj, 'nem őse'):
            F.jegyzekek_ellenoriz(self.f)

    def test_nem_leszarmazott_fej_nem_ir(self):
        idegen = self.git('commit-tree', self.git('rev-parse', 'HEAD^{tree}'), '-m', 'gyoker')
        self.assertEqual(self.jegyzek('--fej', idegen), 1)
        self.assertFalse(os.path.exists(os.path.join(self.gy, J.CEL)))

    def test_ellenoriz_a_kezzel_beirt_sorra(self):
        self.jegyzek()
        with open(os.path.join(self.gy, J.CEL), 'a', encoding='utf-8', newline='\n') as g:
            g.write('0' * 64 + '\tadat/kezzel.tsv\n')
        self.assertEqual(self.jegyzek('--ellenoriz'), 1)


if __name__ == '__main__':
    unittest.main()
