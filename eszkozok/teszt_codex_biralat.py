#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_codex_biralat.py -- a codex_biralat.py egységtesztje (a codex hívás mockolt). Futtatás: python eszkozok/teszt_codex_biralat.py"""
import argparse
import json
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
        self.assertEqual(a[a.index('-m') + 1], 'gpt-6.1-sol')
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
        cb.futtat(args, run=hamis, repo=self.repo, felold=lambda p: p)
        self.assertEqual(lattott['fajlok'], ['a/x.py'])
        self.assertNotEqual(os.path.commonpath([os.path.realpath(lattott['tmp']), os.path.realpath(self.repo)]), os.path.realpath(self.repo))
        self.assertTrue(lattott['input'].startswith('Csak olvasó bíráló vagy'))
        self.assertIn('árvíztűrő', lattott['input'])
        self.assertFalse(os.path.exists(lattott['tmp']))
        s = open(ki, encoding='utf-8').read()
        self.assertTrue(s.startswith('KÜLSŐ VÉLEMÉNY (Codex, csak olvasó) | modell=gpt-6.1-sol | effort=high | fajlok=a/x.py | ts='))
        self.assertTrue(s.endswith('VÁLASZ szó szerint\n'))

    def test_hibas_codex_megall_es_torol(self):
        lattott = {}

        def hamis(parancs, **kw):
            lattott['tmp'] = parancs[parancs.index('-C') + 1]
            return type('R', (), {'returncode': 1, 'stderr': b'baj'})()

        args = argparse.Namespace(kerdes=self.kerdes, fajl=['a/x.py'], ki=os.path.join(self.repo, 'o.md'), modell=None)
        with self.assertRaises(cb.Megall):
            cb.futtat(args, run=hamis, repo=self.repo, felold=lambda p: p)
        self.assertFalse(os.path.exists(lattott['tmp']))
        self.assertFalse(os.path.exists(os.path.join(self.repo, 'o.md')))

    def test_kerdesfajl_tiltolista_es_meret(self):
        tilos = os.path.join(self.repo, 'my_token.md')
        open(tilos, 'w', encoding='utf-8').write('x')
        args = argparse.Namespace(kerdes=tilos, fajl=['a/x.py'], ki=None, modell=None)
        with self.assertRaises(cb.Megall):
            cb.futtat(args, run=None, repo=self.repo, felold=lambda p: p)
        with self.assertRaises(cb.Megall):  # a kérdés mérete is számít
            cb.ellenoriz_fajlok(['a/nagy.txt'], self.repo, extra_bajt=100 * 1024)

    def test_benne_van_masik_meghajto(self):
        self.assertTrue(cb.benne_van(os.path.join(self.repo, 'a', 'x.py'), self.repo))
        self.assertTrue(cb.benne_van(os.path.join(self.repo, 'a', 'x.py').upper(), self.repo) or os.name != 'nt')
        self.assertFalse(cb.benne_van(self.repo + '_masik', self.repo))
        if os.name == 'nt':
            self.assertFalse(cb.benne_van('Z:\\masik', self.repo))  # eltérő meghajtón nem dob

    def test_valaszfajl_hibanal_torlodik(self):
        lattott = {}

        def hamis(parancs, **kw):
            lattott['v'] = parancs[parancs.index('-o') + 1]
            open(lattott['v'], 'w').write('x')
            return type('R', (), {'returncode': 1, 'stderr': b''})()

        args = argparse.Namespace(kerdes=self.kerdes, fajl=['a/x.py'], ki=None, modell=None)
        with self.assertRaises(cb.Megall):
            cb.futtat(args, run=hamis, repo=self.repo, felold=lambda p: p)
        self.assertFalse(os.path.exists(lattott['v']))

    def test_feloldas_windows(self):
        cmd = 'C:\\n\\codex.CMD'
        belep = os.path.join('C:\\n', 'node_modules', '@openai', 'codex', 'bin', 'codex.js')
        which = lambda n: {'codex': cmd, 'node': 'C:\\node.exe'}.get(n)  # noqa: E731
        p = ['codex', 'exec', '-']
        orig = os.path.isfile
        os.path.isfile = lambda x: x == belep
        try:
            self.assertEqual(cb.feloldott(p, which, 'win32')[:2], ['C:\\node.exe', belep])
        finally:
            os.path.isfile = orig
        self.assertEqual(cb.feloldott(p, which, 'win32', 'CMD.EXE'), ['CMD.EXE', '/c', cmd, 'exec', '-'])
        self.assertEqual(cb.feloldott(p, lambda n: '/usr/bin/codex', 'linux'), ['/usr/bin/codex', 'exec', '-'])
        with self.assertRaises(cb.Megall):
            cb.feloldott(p, lambda n: None, 'linux')

    def test_json_flag_a_parancsban(self):
        self.assertIn('--json', cb.codex_parancs('T', 'V'))

    def test_parameter_ellenorzes(self):
        for m in ('a b', 'x&calc', 'm"1', 'x;y', ''):
            with self.assertRaises(cb.Megall, msg=m):
                cb.ellenoriz_parameterek(m, None)
        for e in ('extreme', 'high&x', ''):
            with self.assertRaises(cb.Megall, msg=e):
                cb.ellenoriz_parameterek(None, e)
        cb.ellenoriz_parameterek('gpt-6.1-sol', 'xhigh')
        cb.ellenoriz_parameterek(None, None)

    def test_astra_elutasitva(self):
        for m in ('gpt-6.3-astra', 'GPT-ASTRA'):
            with self.assertRaises(cb.Megall, msg=m):
                cb.ellenoriz_parameterek(m, 'high' if m != 'GPT-ASTRA' else None)

    def test_tiltolista_git_es_local(self):
        for f in ('.git/config', 'a/.git/HEAD', '.claude/settings.local.json'):
            self.assertTrue(cb.tiltott(f), f)
        self.assertFalse(cb.tiltott('.gitignore'))

    def test_szabad_ut(self):
        ut = os.path.join(self.repo, 'v.md')
        self.assertEqual(cb.szabad_ut(ut), ut)
        open(ut, 'w').close()
        self.assertEqual(cb.szabad_ut(ut), os.path.join(self.repo, 'v_2.md'))

    def test_kifele_olvasas_esemenyekbol(self):
        tmp = os.path.join(self.repo, 'tmp')

        def ev(cmd, kimenet='', uzenet=''):
            return json.dumps({'type': 'item.completed', 'item': {'type': 'command_execution', 'command': cmd, 'aggregated_output': kimenet},
                               'text': uzenet})
        jsonl = '\n'.join([ev('bash -lc "cat a/x.py"'), ev('bash -lc "cat ../kint/jelzo.txt"'), ev('type ..\\\\kint\\\\b.txt'),
                           ev('cat C:/Windows/win.ini'), ev('cat /etc/passwd'), ev('cat ' + tmp.replace('\\', '/') + '/a/x.py'),
                           'nem json', json.dumps({'type': 'agent_message', 'text': 'Kész.'})]).encode('utf-8')
        ki, db = cb.kifele_olvasas(jsonl, tmp)
        self.assertEqual(db, 7)
        self.assertTrue(any('jelzo.txt' in k for k in ki), ki)
        self.assertTrue(any('b.txt' in k for k in ki), ki)
        self.assertTrue(any('win.ini' in k for k in ki), ki)
        self.assertIn('/etc/passwd', ki)
        self.assertFalse(any('x.py' in k for k in ki), ki)
        self.assertEqual(cb.kifele_olvasas(ev('bash -lc "cat a/x.py"').encode(), tmp), ([], 1))

    def test_kifele_olvasas_jelzesek_es_kizarasok(self):
        tmp = os.path.join(self.repo, 'tmp')
        ev = lambda c, **kw: json.dumps({'item': dict({'command': c}, **kw)}).encode()  # noqa: E731
        for cmd, var in (('cd ..', '..'), ('cat %USERPROFILE%\\x', '%USERPROFILE%'), ('cat $env:USERPROFILE/x', '$env:USERPROFILE'),
                         ('cat $HOME/x', '$HOME'), ('D:', 'D:'), ('Set-Location D:', 'D:'), ('cat ~/x', '~/x')):
            self.assertIn(var, cb.kifele_olvasas(ev(cmd), tmp)[0], cmd)
        # a futtatható shell útja, a kimenet és az ügynök üzenete nem számít
        self.assertEqual(cb.kifele_olvasas(ev('"C:\\\\Windows\\\\System32\\\\WindowsPowerShell\\\\v1.0\\\\powershell.exe" -Command "cat a/x.py"'), tmp)[0], [])
        self.assertEqual(cb.kifele_olvasas(ev('cat a/x.py', aggregated_output='C:/Windows/win.ini ../x'), tmp)[0], [])
        self.assertEqual(cb.kifele_olvasas(json.dumps({'type': 'agent_message', 'text': 'olvastam ../x és /etc/passwd'}).encode(), tmp), ([], 1))
        # hosszú parancs (nincs 4000 karakteres vágás)
        self.assertIn('../kint/z', cb.kifele_olvasas(ev('echo ' + 'a' * 5000 + ' ../kint/z'), tmp)[0])

    def test_kerdesfajl_utelem_tiltolista(self):
        os.makedirs(os.path.join(self.repo, '.git'))
        k = os.path.join(self.repo, '.git', 'config')
        open(k, 'w').close()
        args = argparse.Namespace(kerdes=k, fajl=['a/x.py'], ki=None, modell=None, effort=None)
        with self.assertRaises(cb.Megall):
            cb.futtat(args, run=None, repo=self.repo, felold=lambda p: p)

    def test_naplo_hiany_es_nem_nulla_kilepes(self):
        def hamis(parancs, **kw):
            open(parancs[parancs.index('-o') + 1], 'w', encoding='utf-8').write('V\n')
            return type('R', (), {'returncode': 0, 'stderr': b'', 'stdout': b'szoveg nem json\n'})()

        ki = os.path.join(self.repo, 'o3.md')
        args = argparse.Namespace(kerdes=self.kerdes, fajl=['a/x.py'], ki=ki, modell=None, effort=None)
        _, kifele, hiany = cb.futtat(args, run=hamis, repo=self.repo, felold=lambda p: p)
        self.assertTrue(hiany)
        self.assertFalse(kifele)
        self.assertIn('NAPLÓ-HIÁNY:', open(ki, encoding='utf-8').read().split('\n')[1])

        def hibas(parancs, **kw):
            return type('R', (), {'returncode': 1, 'stderr': b'baj', 'stdout': json.dumps({'item': {'command': 'cat ../kint/q'}}).encode()})()

        with self.assertRaises(cb.Megall) as c:
            cb.futtat(argparse.Namespace(kerdes=self.kerdes, fajl=['a/x.py'], ki=None, modell=None, effort=None), run=hibas, repo=self.repo,
                      felold=lambda p: p)
        self.assertIn('KIFELÉ-OLVASÁS', str(c.exception))

    def test_kifele_olvasas_fejlecben_es_kilepeskod(self):
        def hamis(parancs, **kw):
            open(parancs[parancs.index('-o') + 1], 'w', encoding='utf-8').write('VÁLASZ\n')
            return type('R', (), {'returncode': 0, 'stderr': b'', 'stdout': json.dumps(
                {'item': {'command': 'cat ../kint/jelzo.txt'}}).encode()})()

        ki = os.path.join(self.repo, 'o2.md')
        args = argparse.Namespace(kerdes=self.kerdes, fajl=['a/x.py'], ki=ki, modell=None, effort=None)
        _, kifele, hiany = cb.futtat(args, run=hamis, repo=self.repo, felold=lambda p: p)
        self.assertTrue(kifele)
        self.assertFalse(hiany)
        sorok = open(ki, encoding='utf-8').read().split('\n')
        self.assertTrue(sorok[0].startswith('KÜLSŐ VÉLEMÉNY'))
        self.assertTrue(sorok[1].startswith('KIFELÉ-OLVASÁS: '))
        self.assertIn('VÁLASZ', sorok)
        orig = cb.futtat
        cb.futtat = lambda a: (ki, kifele, False)
        try:
            self.assertEqual(cb.main(['--kerdes', self.kerdes, '--fajl', 'a/x.py']), 3)
        finally:
            cb.futtat = orig

    def test_alap_ki(self):
        import datetime
        self.assertEqual(cb.alap_ki(['a/Ez a.py'], datetime.datetime(2026, 12, 13, 21, 5)).replace('\\', '/'), 'naplok/KULSO_CODEX_2026-12-13_2105_Ez_a.md')


if __name__ == '__main__':
    unittest.main()
