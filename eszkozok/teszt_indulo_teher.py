#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_indulo_teher.py -- F243: az `indulo_teher.py` mérésének és méretkapujának tesztje (ideiglenes könyvtárban).

Futtatás a repó gyökeréből:
    python eszkozok/teszt_indulo_teher.py
"""

import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import indulo_teher as IT  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class IndudoTeher(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix='indulo_teher_')

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def ir(self, nev, adat):
        with open(os.path.join(self.d, nev), 'wb') as f:
            f.write(adat)

    def test_crlf_lf_re_normalizalva(self):
        self.ir('CLAUDE.md', 'á\r\nb\r\n'.encode('utf-8'))
        self.assertEqual(IT.meret(os.path.join(self.d, 'CLAUDE.md')), (2, 5))

    def test_kapu_alatt_es_felett(self):
        self.ir('CLAUDE.md', b'x' * IT.KAPU_BAJT)
        self.assertIsNone(IT.kapu_hiba(self.d))
        self.ir('CLAUDE.md', b'x' * (IT.KAPU_BAJT + 1))
        self.assertIn('szabályhelyére', IT.kapu_hiba(self.d))

    def test_hianyzo_claude_hiba(self):
        self.assertIsNotNone(IT.kapu_hiba(self.d))

    def test_meres_memoria_nelkul_es_vele(self):
        self.ir('CLAUDE.md', b'a\n')
        self.ir('IRANY.md', b'b\nc\n')
        self.assertEqual([n for n, _, _ in IT.meres(self.d)], ['CLAUDE.md', 'IRANY.md'])
        self.ir('MEMORY.md', b'm\n')
        self.assertEqual(IT.meres(self.d, os.path.join(self.d, 'MEMORY.md'))[-1], ('MEMORY.md', 1, 2))

    def test_a_repo_claude_md_a_kapu_alatt(self):
        self.assertIsNone(IT.kapu_hiba())


if __name__ == '__main__':
    unittest.main(verbosity=1)
