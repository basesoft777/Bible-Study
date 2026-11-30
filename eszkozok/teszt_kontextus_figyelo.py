#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_kontextus_figyelo.py -- a kontextus-kapu (eszkozok/kontextus_figyelo.py) két küszöbsora.

Munkasession: 150 ezer figyelmeztet, 200 ezer a cserehatár. Integrátor (a `cwd` nevében `integrator`):
250 ezer figyelmeztet, 300 ezer a cserehatár (a szerkesztő, 2026-11-30: „300 ezernél”). Egy küszöbnél egyszer szól.

Futtatás: python eszkozok/teszt_kontextus_figyelo.py
"""
import json
import os
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kontextus_figyelo as kf  # noqa: E402


def atirat(mappa, tokenek):
    p = os.path.join(mappa, 'atirat.jsonl')
    sor = {'type': 'assistant', 'message': {'role': 'assistant', 'usage': {
        'input_tokens': 1000, 'cache_read_input_tokens': tokenek - 1000, 'cache_creation_input_tokens': 0}}}
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(sor) + '\n')
    return p


class KuszobTeszt(unittest.TestCase):
    def test_integrator_felismeres(self):
        self.assertTrue(kf.integrator_e('E:\\Claude\\Bible-Study\\integrator-1130-ejjel2-b96dae'))
        self.assertTrue(kf.integrator_e('E:/Claude/Bible-Study/Integrator-x/'))
        self.assertFalse(kf.integrator_e('E:\\Claude\\Bible-Study\\youthful-greider-838908'))
        self.assertFalse(kf.integrator_e('E:\\integrator-szulo\\munka-session'))
        self.assertFalse(kf.integrator_e(None))

    def test_munkasession_kuszobok(self):
        self.assertEqual(kf.kuszob_szint(149999), 0)
        self.assertEqual(kf.kuszob_szint(150000), 150000)
        self.assertEqual(kf.kuszob_szint(210000), 200000)
        self.assertEqual(kf.kuszob_szint(260000), 250000)

    def test_integrator_kuszobok(self):
        self.assertEqual(kf.kuszob_szint(240000, True), 0)
        self.assertEqual(kf.kuszob_szint(250000, True), 250000)
        self.assertEqual(kf.kuszob_szint(299999, True), 250000)
        self.assertEqual(kf.kuszob_szint(300000, True), 300000)
        self.assertEqual(kf.kuszob_szint(360000, True), 350000)

    def test_hook_egyszer_szol(self):
        with tempfile.TemporaryDirectory() as d:
            for cwd, tokenek, vart in (('C:/x/munka-ag', 160000, '150 ezer'),
                                       ('C:/x/integrator-proba', 160000, None),
                                       ('C:/x/integrator-proba', 310000, '300 ezres cserehatár')):
                sid = 'teszt-%s-%d-%d' % (os.path.basename(cwd), tokenek, os.getpid())
                bemenet = {'transcript_path': atirat(d, tokenek), 'session_id': sid, 'cwd': cwd,
                           'hook_event_name': 'PostToolUse'}
                try:
                    ki = kf.futtat(bemenet)
                    if vart is None:
                        self.assertIsNone(ki)
                        continue
                    self.assertIn(vart, json.loads(ki)['hookSpecificOutput']['additionalContext'])
                    self.assertIsNone(kf.futtat(bemenet))  # második hívás: nem szól újra
                finally:
                    try:
                        os.remove(kf.allapot_fajl(sid))
                    except OSError:
                        pass


if __name__ == '__main__':
    unittest.main()
