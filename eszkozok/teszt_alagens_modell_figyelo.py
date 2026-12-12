#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_alagens_modell_figyelo.py -- az alágens-modell jelző hook (eszkozok/alagens_modell_figyelo.py) próbái.

Modell nélkül -> jelzés; `model`-lel -> nincs; saját ügynök `model:` mezővel -> nincs; fork -> nincs; saját ügynök
`model:` nélkül -> jelzés; más eszköz -> nincs.

Futtatás: python eszkozok/teszt_alagens_modell_figyelo.py
"""
import json
import os
import sys
import tempfile
import unittest

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alagens_modell_figyelo as am  # noqa: E402


class AlagensTeszt(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        mappa = os.path.join(self.tmp.name, '.claude', 'agents')
        os.makedirs(mappa)
        with open(os.path.join(mappa, 'modellel.md'), 'w', encoding='utf-8') as f:
            f.write('---\nname: modellel\nmodel: sonnet\n---\nSzöveg\n')
        with open(os.path.join(mappa, 'modelltelen.md'), 'w', encoding='utf-8') as f:
            f.write('---\nname: modelltelen\ndescription: x\n---\nmodel: sonnet a törzsben\n')

    def tearDown(self):
        self.tmp.cleanup()

    def hiv(self, be, eszkoz='Agent'):
        return am.futtat({'tool_name': eszkoz, 'tool_input': be, 'cwd': self.tmp.name})

    def test_modell_nelkul_jelez(self):
        k = self.hiv({'prompt': 'x'})
        self.assertIsNotNone(k)
        d = json.loads(k)['hookSpecificOutput']
        self.assertEqual(d['hookEventName'], 'PreToolUse')
        self.assertIn('Alágens modell nélkül', d['additionalContext'])
        self.assertIsNotNone(self.hiv({'prompt': 'x', 'subagent_type': 'general-purpose'}))
        self.assertIsNotNone(self.hiv({'prompt': 'x'}, eszkoz='Task'))

    def test_modellel_nincs(self):
        self.assertIsNone(self.hiv({'prompt': 'x', 'model': 'sonnet'}))

    def test_sajat_ugynok_model_mezovel_nincs(self):
        self.assertIsNone(self.hiv({'prompt': 'x', 'subagent_type': 'modellel'}))

    def test_sajat_ugynok_model_nelkul_jelez(self):
        self.assertIsNotNone(self.hiv({'prompt': 'x', 'subagent_type': 'modelltelen'}))

    def test_fork_kivetel(self):
        self.assertIsNone(self.hiv({'prompt': 'x', 'subagent_type': 'fork'}))

    def test_mas_eszkoz_nincs(self):
        self.assertIsNone(self.hiv({'command': 'ls'}, eszkoz='Bash'))


if __name__ == '__main__':
    unittest.main()
