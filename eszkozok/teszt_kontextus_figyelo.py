#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_kontextus_figyelo.py -- a kontextus-kapu (eszkozok/kontextus_figyelo.py) küszöbei.

Minden sessionben, az integrátorban is: 550 ezernél nincs jelzés, 600 ezer az egyetlen küszöb (egy figyelmeztetés, csere és
átadó nélkül; a szerkesztő, 2026-12-12: „nem kell átadót irni csak az én kérésemre 600 ezernél kérek figyelmeztetést ez
általános szabály”). Egy küszöbnél egyszer szól.
A küszöb a PARDES_CSERE_KUSZOB környezeti változóval felülírható; hibás vagy nem pozitív értéknél az alap marad.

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
    def setUp(self):
        # a gép környezetében beállított érték ne befolyásolja az alapértékre szóló próbákat
        self._regi = os.environ.pop(kf.KUSZOB_VALTOZO, None)

    def tearDown(self):
        os.environ.pop(kf.KUSZOB_VALTOZO, None)
        if self._regi is not None:
            os.environ[kf.KUSZOB_VALTOZO] = self._regi

    def test_egy_szint_figyelmeztetes(self):
        """600 ezer az egyetlen küszöb; az üzenet figyelmeztetés, nem kér cserét vagy átadót."""
        u = kf.uzenet(610000, 600000)
        self.assertIn('kb. 610 ezer token', u)
        self.assertIn('figyelmeztetés', u)
        self.assertIn('átadó csak a szerkesztő kérésére', u)
        self.assertIn('dolgozz tovább', u)
        self.assertNotIn('kötelező', u)
        self.assertNotIn('írd meg a teljes átadó', u)
        self.assertEqual(kf.kuszob_szint(599999), 0)
        self.assertEqual(kf.kuszob_szint(600000), 600000)
        self.assertEqual(kf.kuszob_szint(650000), 600000)  # nincs további szint
        self.assertEqual(kf.kuszob_szint(900000), 600000)

    def test_hook_egyszer_szol_nincs_masodik_szint(self):
        with tempfile.TemporaryDirectory() as d:
            sid = 'teszt-egy-%d' % os.getpid()
            try:
                for tokenek, vart in ((300000, None), (400000, None), (599000, None),
                                      (610000, 'figyelmeztetés'), (660000, None), (900000, None)):
                    ki = kf.futtat({'transcript_path': atirat(d, tokenek), 'session_id': sid, 'cwd': d})
                    if vart is None:
                        self.assertIsNone(ki, tokenek)
                    else:
                        self.assertIn(vart, json.loads(ki)['hookSpecificOutput']['additionalContext'])
            finally:
                try:
                    os.remove(kf.allapot_fajl(sid))
                except OSError:
                    pass

    def test_kornyezeti_kuszob(self):
        self.assertEqual(kf.csere_kuszob(), 600000)
        os.environ[kf.KUSZOB_VALTOZO] = '150000'
        self.assertEqual(kf.csere_kuszob(), 150000)
        self.assertEqual(kf.kuszob_szint(149999), 0)
        self.assertEqual(kf.kuszob_szint(150000), 150000)
        self.assertEqual(kf.kuszob_szint(210000), 150000)
        self.assertIn('kb. 160 ezer token', kf.uzenet(160000, 150000))
        for hibas in ('', 'abc', '0', '-5', '1.5e5'):
            os.environ[kf.KUSZOB_VALTOZO] = hibas
            self.assertEqual(kf.csere_kuszob(), 600000, hibas)

    def test_nagy_eszkozvalasz(self):
        """DT-F241ia/ib: 40000 karakter fölötti tool_response jelzést ad, a számmal; alatta nincs; az env felülírja."""
        os.environ.pop(kf.VALASZ_VALTOZO, None)
        try:
            self.assertEqual(kf.valasz_kuszob(), 40000)
            self.assertIsNone(kf.futtat({'tool_response': 'a' * 40000}))
            ki = kf.futtat({'tool_response': 'a' * 40001, 'hook_event_name': 'PostToolUse'})
            self.assertIn('Nagy eszközválasz (40001 karakter)', json.loads(ki)['hookSpecificOutput']['additionalContext'])
            # nem szöveges válasz: JSON-szerializálva mérjük
            ki = kf.futtat({'tool_response': {'k': 'b' * 50000}})
            self.assertIn('Nagy eszközválasz (', json.loads(ki)['hookSpecificOutput']['additionalContext'])
            # nincs állapot: másodszor is jelez
            self.assertIsNotNone(kf.futtat({'tool_response': 'a' * 50000}))
            os.environ[kf.VALASZ_VALTOZO] = '100'
            self.assertEqual(kf.valasz_kuszob(), 100)
            self.assertIsNone(kf.futtat({'tool_response': 'a' * 100}))
            self.assertIn('(101 karakter)', json.loads(kf.futtat({'tool_response': 'a' * 101}))
                          ['hookSpecificOutput']['additionalContext'])
            for hibas in ('', 'abc', '0', '-5'):
                os.environ[kf.VALASZ_VALTOZO] = hibas
                self.assertEqual(kf.valasz_kuszob(), 40000, hibas)
        finally:
            os.environ.pop(kf.VALASZ_VALTOZO, None)

    def test_valasz_es_kontextus_egy_uzenetben(self):
        with tempfile.TemporaryDirectory() as d:
            sid = 'teszt-vk-%d' % os.getpid()
            try:
                ki = kf.futtat({'transcript_path': atirat(d, 610000), 'session_id': sid, 'cwd': d,
                                'tool_response': 'a' * 50000})
                ctx = json.loads(ki)['hookSpecificOutput']['additionalContext']
                self.assertIn('kb. 610 ezer token', ctx)
                self.assertTrue(ctx.index('KONTEXTUS-600') < ctx.index('Nagy eszközválasz'))
            finally:
                try:
                    os.remove(kf.allapot_fajl(sid))
                except OSError:
                    pass


if __name__ == '__main__':
    unittest.main()
