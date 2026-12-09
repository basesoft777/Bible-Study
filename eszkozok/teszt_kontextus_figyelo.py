#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_kontextus_figyelo.py -- a kontextus-kapu (eszkozok/kontextus_figyelo.py) küszöbei.

Minden sessionben, az integrátorban is: 250 ezernél nincs jelzés, 300 ezer a cserehatár (az első jelzés), utána 50 ezrenként
(a szerkesztő, 2026-11-30: „300 ezernél”; „Igen, mindenkinél”). Egy küszöbnél egyszer szól.
A cserehatár a PARDES_CSERE_KUSZOB környezeti változóval felülírható; hibás vagy nem pozitív értéknél az alap marad.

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

    def test_lezarasi_kivetel_400_ezerig(self):
        """DT-F241lz: 300 és 400 ezer között a lezárás befejezhető; 400-tól kötelező a csere."""
        u = kf.uzenet(310000, 300000)
        self.assertIn('300 ezres cserehatár', u)
        self.assertIn('csak a lezárás van hátra', u)
        self.assertIn('legfeljebb 400 ezer', u)
        self.assertNotIn('kötelező', u)
        # DT-F287a: a csere-jelzés a hátralévő munka becslését és az értelmező munka jelzését kéri
        self.assertIn('hány ezer token kell', u)
        self.assertIn('új értelmező munka', u)
        self.assertIn('100 ezer alatt', u)
        self.assertEqual(kf.kuszob_szint(399999), 350000)
        self.assertEqual(kf.kuszob_szint(400000), 400000)
        u = kf.uzenet(400000, 400000)
        self.assertIn('csere most kötelező', u)
        self.assertIn('400 ezres határ', u)
        self.assertNotIn('lezárás van hátra', u)
        # 400 ezer mindig külön szint, akkor is, ha a cserehatár nem 50 ezres rácsra esik
        os.environ[kf.KUSZOB_VALTOZO] = '320000'
        self.assertEqual(kf.kuszob_szint(405000), 400000)
        self.assertEqual(kf.kuszob_szint(425000), 420000)
        # a 400 ezres vagy nagyobb cserehatárnál (pl. a tervező gazda) nincs kivétel
        os.environ[kf.KUSZOB_VALTOZO] = '600000'
        self.assertEqual(kf.kuszob_szint(450000), 0)
        u = kf.uzenet(610000, 600000)
        self.assertIn('600 ezres határ', u)
        self.assertIn('csere most kötelező', u)

    def test_hook_400_ezernel_ujra_szol(self):
        with tempfile.TemporaryDirectory() as d:
            sid = 'teszt-lz-%d' % os.getpid()
            try:
                for tokenek, vart in ((310000, 'lezárás van hátra'), (360000, 'lezárás van hátra'),
                                      (380000, None), (400500, 'csere most kötelező')):
                    ki = kf.futtat({'transcript_path': atirat(d, tokenek), 'session_id': sid, 'cwd': d})
                    if vart is None:
                        self.assertIsNone(ki)
                    else:
                        self.assertIn(vart, json.loads(ki)['hookSpecificOutput']['additionalContext'])
            finally:
                try:
                    os.remove(kf.allapot_fajl(sid))
                except OSError:
                    pass

    def test_kornyezeti_kuszob(self):
        self.assertEqual(kf.csere_kuszob(), 300000)
        os.environ[kf.KUSZOB_VALTOZO] = '150000'
        self.assertEqual(kf.csere_kuszob(), 150000)
        self.assertEqual(kf.kuszob_szint(149999), 0)
        self.assertEqual(kf.kuszob_szint(150000), 150000)
        self.assertEqual(kf.kuszob_szint(210000), 200000)
        self.assertIn('150 ezres cserehatár', kf.uzenet(160000, 150000))
        for hibas in ('', 'abc', '0', '-5', '1.5e5'):
            os.environ[kf.KUSZOB_VALTOZO] = hibas
            self.assertEqual(kf.csere_kuszob(), 300000, hibas)

    def test_kuszobok(self):
        self.assertEqual(kf.kuszob_szint(200000), 0)
        self.assertEqual(kf.kuszob_szint(249999), 0)
        self.assertEqual(kf.kuszob_szint(250000), 0)
        self.assertEqual(kf.kuszob_szint(299999), 0)
        self.assertEqual(kf.kuszob_szint(300000), 300000)
        self.assertEqual(kf.kuszob_szint(360000), 350000)

    def test_hook_egyszer_szol(self):
        with tempfile.TemporaryDirectory() as d:
            for tokenek, vart in ((200000, None), (260000, None), (299000, None), (310000, '300 ezres cserehatár')):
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
                ki = kf.futtat({'transcript_path': atirat(d, 310000), 'session_id': sid, 'cwd': d,
                                'tool_response': 'a' * 50000})
                ctx = json.loads(ki)['hookSpecificOutput']['additionalContext']
                self.assertIn('300 ezres cserehatár', ctx)
                self.assertTrue(ctx.index('KONTEXTUS-KAPU') < ctx.index('Nagy eszközválasz'))
            finally:
                try:
                    os.remove(kf.allapot_fajl(sid))
                except OSError:
                    pass


if __name__ == '__main__':
    unittest.main()
