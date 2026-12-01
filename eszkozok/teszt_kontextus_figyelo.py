#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_kontextus_figyelo.py -- a kontextus-kapu (eszkozok/kontextus_figyelo.py) küszöbei.

Minden sessionben, az integrátorban is: 250 ezer figyelmeztet, 300 ezer a cserehatár, utána 50 ezrenként
(a szerkesztő, 2026-11-30: „300 ezernél”; „Igen, mindenkinél”). Egy küszöbnél egyszer szól.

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
    def test_kuszobok(self):
        self.assertEqual(kf.kuszob_szint(200000), 0)
        self.assertEqual(kf.kuszob_szint(249999), 0)
        self.assertEqual(kf.kuszob_szint(250000), 250000)
        self.assertEqual(kf.kuszob_szint(299999), 250000)
        self.assertEqual(kf.kuszob_szint(300000), 300000)
        self.assertEqual(kf.kuszob_szint(360000), 350000)

    def test_hook_egyszer_szol(self):
        with tempfile.TemporaryDirectory() as d:
            for tokenek, vart in ((200000, None), (260000, 'küszöb: 250 ezer'), (310000, '300 ezres cserehatár')):
                sid = 'teszt-%d-%d' % (tokenek, os.getpid())
                bemenet = {'transcript_path': atirat(d, tokenek), 'session_id': sid, 'cwd': d,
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

    def test_250_nem_hiv_cserere(self):
        # F252 (DT-F01): a 250 ezres üzenet a 300 ezres cserehatárt mondja, és nem kéri a csere előkészítését
        ki = kf.uzenet(260000, kf.ELSO_KUSZOB)
        self.assertIn('Döntések fájlba', ki)
        self.assertIn('a munka 300 ezerig folytatható, csere csak ott', ki)
        self.assertNotIn('készítsd elő', ki)
        self.assertNotIn('cserét', ki)


if __name__ == '__main__':
    unittest.main()
