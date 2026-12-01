#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_akadaly_szemle.py -- F252: a kontextus-bontás (`kontextus_bontas.py`) és a gépi akadály-jelentés (`akadaly_szemle.py`) tesztje,
ál-átiratokkal, ál-naplóval és ál-`gh`-val.

Futtatás: python eszkozok/teszt_akadaly_szemle.py
"""
import json
import os
import sys
import tempfile
import time
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import akadaly_szemle as A  # noqa: E402
import gepsor  # noqa: E402
import kontextus_bontas as K  # noqa: E402


def asszisztens(mid, kontextus, hivasok):
    return {'type': 'assistant', 'gitBranch': 'claude/218c-g13', 'cwd': 'E:/wt', 'timestamp': '2026-12-01T10:00:%02dZ' % len(hivasok),
            'message': {'id': mid, 'role': 'assistant', 'usage': {'input_tokens': 10, 'cache_read_input_tokens': kontextus - 10},
                        'content': [{'type': 'tool_use', 'id': i, 'name': n, 'input': inp} for i, n, inp in hivasok]}}


def eredmeny(i, szoveg):
    return {'type': 'user', 'message': {'role': 'user', 'content': [{'type': 'tool_result', 'tool_use_id': i, 'content': szoveg}]}}


def atirat_ir(ut, sorok):
    with open(ut, 'w', encoding='utf-8') as f:
        for s in sorok:
            f.write(json.dumps(s, ensure_ascii=False) + '\n')
        f.write('nem json sor\n')


class Teszt(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        self.d = self.td.name
        self.projekt = os.path.join(self.d, 'projects', 'E--wt')
        os.makedirs(self.projekt)

    def tearDown(self):
        self.td.cleanup()

    def _atirat(self, nev, csucs):
        ut = os.path.join(self.projekt, nev)
        atirat_ir(ut, [
            asszisztens('m1', 100000, [('t1', 'Read', {'file_path': 'x'})]),
            eredmeny('t1', 'á' * 1000),                                                     # 2000 bájt UTF-8
            asszisztens('m2', csucs, [('t2', 'Bash', {'command': 'sleep 60 && gh pr checks 5'})]),
            eredmeny('t2', [{'type': 'text', 'text': 'x' * 300}]),
            asszisztens('m3', 120000, [('t3', 'Bash', {'command': "cat > f <<'EOF'\nsleep 5\nEOF"}),
                                       ('t4', 'ScheduleWakeup', {})]),
            eredmeny('t3', ''),
            {'type': 'system', 'subtype': 'compact_boundary'},
        ])
        return ut

    def test_bontas(self):
        b = K.bontas(self._atirat('a.jsonl', 260000))
        self.assertEqual(b['fordulok'], 3)
        self.assertEqual(b['varakozo_fordulok'], 1)          # m2; az m3 heredoc-adata nem várakozás
        self.assertEqual(b['varakozo_kontextus'], 260000)
        self.assertEqual((b['csucs_kontextus'], b['utolso_kontextus']), (260000, 120000))
        self.assertEqual(b['tomorites'], 1)
        self.assertEqual(b['ag'], 'claude/218c-g13')
        self.assertEqual(b['eszkozok']['Read'], {'hivas': 1, 'bajt': 2000, 'max_bajt': 2000, 'varakozo': 0})
        self.assertEqual(b['eszkozok']['Bash']['bajt'], 300)
        self.assertEqual(b['eszkozok']['ScheduleWakeup']['varakozo'], 1)
        self.assertIsNone(K.bontas(os.path.join(self.d, 'nincs.jsonl')))

    def test_varakozo_minta(self):
        for p in ('sleep 30', 'cd x && sleep 5', 'Start-Sleep 3', 'gh run view 1 --log', 'python eszkozok/gepsor.py allapot'):
            self.assertTrue(K.varakozo('Bash', {'command': p}), p)
        for p in ('gh pr view 5', 'python eszkozok/teszt_gepsor.py', 'echo sleepy'):
            self.assertFalse(K.varakozo('Bash', {'command': p}), p)

    def test_cli(self):
        ut = self._atirat('a.jsonl', 200000)
        self.assertEqual(K.main([ut, '--json']), 0)
        self.assertEqual(K.main(['--konyvtar', os.path.join(self.d, 'projects'), '--ag', '218c']), 0)

    def test_jelentes(self):
        self._atirat('a.jsonl', 260000)
        time.sleep(0.01)
        self._atirat('b.jsonl', 150000)
        naplo = os.path.join(self.d, 'gepsor_naplo.tsv')
        kv = os.path.join(self.d, 'gepsor')
        regi = os.getcwd()
        os.chdir(self.d)
        try:
            gepsor.naplo_ir(kv, 'belep', 'j1', 'elore', '218c lapgen')
            gepsor.naplo_ir(kv, 'indul', 'j1', 'elore', '218c lapgen', vart=1200)
            gepsor.naplo_ir(kv, 'vege', 'j1', 'elore', '218c lapgen', vart=1200, futott=600)
            gepsor.naplo_ir(kv, 'belep', 'j2', 'rendes', 'F251 kapu')
            gepsor.naplo_ir(kv, 'indul', 'j2', 'rendes', 'F251 kapu', vart=60)
        finally:
            os.chdir(regi)
        buk = [{'workflowName': 'ellenorzes', 'headBranch': 'claude/x', 'displayTitle': 'X', 'createdAt': '2026-12-01T10:00:00Z'}] * 3
        j = A.jelentes(nap=1, ag='218c', naplo_ut=naplo, atirat_konyvtar=os.path.join(self.d, 'projects'), gh_fn=lambda nap: buk)
        elso = j.split('\n', 1)[0]
        self.assertIn('2 jegy 21 perc várakozással', elso)
        self.assertIn('1 session-csere, ebből 1 kontextus miatt', elso)
        self.assertIn('1 ismétlődő CI-bukás', elso)
        self.assertIn('Vég nélküli jegy', j)
        self.assertIn('elore 1 jegy, 20 perc várás', j)
        self.assertIn('lánc: 218c', j)
        j2 = A.jelentes(nap=1, naplo_ut=os.path.join(self.d, 'nincs.tsv'), atirat_konyvtar=os.path.join(self.d, 'ures'),
                        gh_fn=lambda nap: None)
        self.assertIn('0 jegy', j2.split('\n', 1)[0])
        self.assertIn('nem elérhető', j2)

    def test_gh_hiba_none(self):
        class R(object):
            returncode = 1
            stdout = ''
        self.assertIsNone(A.gh_bukasok(1, futtat=lambda argv: R()))

        def dob(argv):
            raise OSError('nincs gh')
        self.assertIsNone(A.gh_bukasok(1, futtat=dob))


if __name__ == '__main__':
    unittest.main()
