#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_codex_biralat.py -- a codex_biralat.py egységtesztje (a codex hívás mockolt). Futtatás: python eszkozok/teszt_codex_biralat.py"""
import argparse
import os
import shutil
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import codex_biralat as cb  # noqa: E402


class Proba(unittest.TestCase):
    def setUp(self):
        self.repo = tempfile.mkdtemp(prefix='cbrepo_')
        os.makedirs(os.path.join(self.repo, 'a'))
        for n, t in (('a/x.py', 'print(1)\n'), ('a/.env', 'K=1'), ('a/api_token.txt', 't'), ('a/s.key', 'k'),
                     ('a/auth.json', '{}'), ('linkek_kuldeshez.txt', 'l'), ('a/my_secret.md', 's')):
            open(os.path.join(self.repo, n), 'w', encoding='utf-8').write(t)
        open(os.path.join(self.repo, 'a/nagy.txt'), 'wb').write(b'x' * (150 * 1024))
        open(os.path.join(self.repo, 'a/nagy2.txt'), 'wb').write(b'x' * (100 * 1024))
        self.kerdes = os.path.join(self.repo, 'k.md')
        open(self.kerdes, 'w', encoding='utf-8').write('Mi a hiba? árvíztűrő')

    def tearDown(self):
        shutil.rmtree(self.repo, ignore_errors=True)

    def test_tiltolista(self):
        for f in ('a/.env', 'a/api_token.txt', 'a/s.key', 'a/auth.json', 'linkek_kuldeshez.txt', 'a/my_secret.md'):
            with self.assertRaises(cb.Megall, msg=f):
                cb.ellenoriz_fajlok([f], self.repo)

    def test_korlatok(self):
        with self.assertRaises(cb.Megall):
            cb.ellenoriz_fajlok([], self.repo)
        with self.assertRaises(cb.Megall):
            cb.ellenoriz_fajlok(['a/x.py'] * 11, self.repo)
        with self.assertRaises(cb.Megall):
            cb.ellenoriz_fajlok(['a/nagy.txt', 'a/nagy2.txt'], self.repo)
        for rossz in ('../x', 'C:/Windows/win.ini', 'a/nincs.py'):
            with self.assertRaises(cb.Megall, msg=rossz):
                cb.ellenoriz_fajlok([rossz], self.repo)
        self.assertEqual(cb.ellenoriz_fajlok(['a/x.py'], self.repo)[0][0], 'a/x.py')

    def test_parancs_read_only_ephemeral(self):
        p = cb.codex_parancs('T', 'V', 'm1')
        self.assertEqual(p[:2], ['codex', 'exec'])
        self.assertEqual(p[p.index('--sandbox') + 1], 'read-only')
        for k in ('--ephemeral', '--skip-git-repo-check'):
            self.assertIn(k, p)
        self.assertEqual(p[p.index('-C') + 1], 'T')
        self.assertEqual(p[p.index('-o') + 1], 'V')
        self.assertEqual(p[p.index('-m') + 1], 'm1')
        a = cb.codex_parancs('T', 'V')
        self.assertEqual(a[a.index('-m') + 1], 'gpt-6.3-astra')
        self.assertEqual(a[a.index('-c') + 1], 'model_reasoning_effort=high')
        self.assertEqual(cb.codex_parancs('T', 'V', None, 'low')[a.index('-c') + 1], 'model_reasoning_effort=low')
        for tilos in ('workspace-write', 'danger-full-access', '--dangerously-bypass-approvals-and-sandbox', '--full-auto'):
            self.assertNotIn(tilos, p)

    def test_futtatas_mockkal(self):
        lattott = {}

        def hamis(parancs, input=None, capture_output=None, timeout=None):
            tmp = parancs[parancs.index('-C') + 1]
            lattott['tmp'] = tmp
            lattott['fajlok'] = sorted(os.path.relpath(os.path.join(d, f), tmp).replace('\\', '/')
                                       for d, _, fs in os.walk(tmp) for f in fs)
            lattott['input'] = input.decode('utf-8')
            open(parancs[parancs.index('-o') + 1], 'w', encoding='utf-8').write('VÁLASZ szó szerint\n')
            return type('R', (), {'returncode': 0, 'stderr': b''})()

        ki = os.path.join(self.repo, 'out', 'v.md')
        args = argparse.Namespace(kerdes=self.kerdes, fajl=['a/x.py'], ki=ki, modell=None)
        cb.futtat(args, run=hamis, repo=self.repo)
        self.assertEqual(lattott['fajlok'], ['a/x.py'])
        self.assertNotEqual(os.path.commonpath([os.path.realpath(lattott['tmp']), os.path.realpath(self.repo)]), os.path.realpath(self.repo))
        self.assertTrue(lattott['input'].startswith('Csak olvasó bíráló vagy'))
        self.assertIn('árvíztűrő', lattott['input'])
        self.assertFalse(os.path.exists(lattott['tmp']))
        s = open(ki, encoding='utf-8').read()
        self.assertTrue(s.startswith('KÜLSŐ VÉLEMÉNY (Codex, csak olvasó) | modell=gpt-6.3-astra | effort=high | fajlok=a/x.py | ts='))
        self.assertTrue(s.endswith('VÁLASZ szó szerint\n'))

    def test_hibas_codex_megall_es_torol(self):
        lattott = {}

        def hamis(parancs, **kw):
            lattott['tmp'] = parancs[parancs.index('-C') + 1]
            return type('R', (), {'returncode': 1, 'stderr': b'baj'})()

        args = argparse.Namespace(kerdes=self.kerdes, fajl=['a/x.py'], ki=os.path.join(self.repo, 'o.md'), modell=None)
        with self.assertRaises(cb.Megall):
            cb.futtat(args, run=hamis, repo=self.repo)
        self.assertFalse(os.path.exists(lattott['tmp']))
        self.assertFalse(os.path.exists(os.path.join(self.repo, 'o.md')))

    def test_alap_ki(self):
        import datetime
        self.assertEqual(cb.alap_ki(['a/Ez a.py'], datetime.date(2026, 12, 13)).replace('\\', '/'), 'naplok/KULSO_CODEX_2026-12-13_Ez_a.md')


if __name__ == '__main__':
    unittest.main()
