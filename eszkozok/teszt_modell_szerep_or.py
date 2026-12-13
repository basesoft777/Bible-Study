#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_modell_szerep_or.py -- a modell_szerep_or.py egységtesztje. Futtatás: python eszkozok/teszt_modell_szerep_or.py"""
import json
import os
import sys
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modell_szerep_or as ms  # noqa: E402


def be(cim, modell=None, eszkoz=ms.ESZKOZ):
    m = {'title': cim, 'prompt': 'x'}
    if modell is not None:
        m['model'] = modell
    return json.dumps({'tool_name': eszkoz, 'tool_input': m}).encode('utf-8')


GAZDA = 'F296 gazda · indult 2026-12-13 14:05'
KODOLO = 'F296 kódoló · indult 2026-12-13 14:05'


class ModellSzerep(unittest.TestCase):
    def test_gazda_sonnet_deny(self):
        u, f = ms.feldolgoz(be(GAZDA, 'sonnet'))
        self.assertIsNotNone(u)
        self.assertIn('`opus`', u)
        self.assertIsNotNone(ms.feldolgoz(be(GAZDA, 'claude-sonnet-5-5'))[0])

    def test_gazda_opus_at(self):
        for m in ('opus', 'opus[1m]', 'claude-opus-5-5', '"Opus"'):
            self.assertEqual(ms.feldolgoz(be(GAZDA, m)), (None, None), m)

    def test_kodolo_sonnet_at(self):
        self.assertEqual(ms.feldolgoz(be(KODOLO, 'sonnet')), (None, None))

    def test_kodolo_opus_figyelmeztet(self):
        u, f = ms.feldolgoz(be(KODOLO, 'opus'))
        self.assertIsNone(u)
        self.assertIn('sonnet', f)

    def test_kodolo_haiku_deny(self):
        self.assertIsNotNone(ms.feldolgoz(be(KODOLO, 'haiku'))[0])

    def test_ellenor_mindig_opus(self):
        self.assertIsNotNone(ms.feldolgoz(be('F296 független ellenőr', 'sonnet'))[0])
        self.assertEqual(ms.feldolgoz(be('F296 független ellenőr', 'opus')), (None, None))
        self.assertIsNotNone(ms.feldolgoz(be('állítás-ellenőr · indult x', 'sonnet'))[0])

    def test_orkesztrator_es_utod(self):
        self.assertIsNotNone(ms.feldolgoz(be('Orkesztrátor · indult 2026-12-13 14:05 (előd után)', 'sonnet'))[0])
        self.assertIsNotNone(ms.feldolgoz(be('F241 utód · indult x', 'sonnet'))[0])
        self.assertIsNotNone(ms.feldolgoz(be('F241 generátor-gazda · indult x', 'sonnet'))[0])

    def test_hianyzo_model(self):
        u, f = ms.feldolgoz(be(GAZDA))
        self.assertIsNone(u)
        self.assertIn('1M', f)
        self.assertEqual(ms.feldolgoz(be(KODOLO)), (None, None))  # nem 1M szerep
        self.assertEqual(ms.feldolgoz(be(GAZDA, '')), ms.feldolgoz(be(GAZDA)))

    def test_ismeretlen_szerep_at(self):
        self.assertEqual(ms.feldolgoz(be('Valami más · indult x', 'sonnet')), (None, None))

    def test_masik_eszkoz_es_hibas_bemenet(self):
        self.assertEqual(ms.feldolgoz(be(GAZDA, 'sonnet', 'Bash')), (None, None))
        self.assertEqual(ms.feldolgoz(b'nem json'), (None, None))
        self.assertEqual(ms.feldolgoz(b''), (None, None))

    def test_tabla_ervenyes(self):
        for sz in ms.betolt():
            self.assertTrue(sz['kulcsszavak'] and sz['elfogadott'])
            self.assertTrue(set(sz['ajanlott']) <= set(sz['elfogadott']))


if __name__ == '__main__':
    unittest.main()
