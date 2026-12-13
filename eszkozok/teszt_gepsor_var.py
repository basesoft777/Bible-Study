#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_gepsor_var.py -- a `gepsor_var.py` tesztjei: ál-logfájl és ál-jegylista, hálózat nélkül.

Futtatás a repó gyökeréből:
    python eszkozok/teszt_gepsor_var.py
"""

import os
import sys
import tempfile
import threading
import time
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)

import gepsor_var as gv  # noqa: E402


class LogTeszt(unittest.TestCase):
    def test_zaro_kod(self):
        self.assertIsNone(gv.zaro_kod(['fut', 'RENDBEN x']))
        self.assertEqual(gv.zaro_kod(['a', 'PUSHELOTT EXIT 1', '']), 1)
        self.assertEqual(gv.zaro_kod(['EXIT 0']), 0)
        self.assertIsNone(gv.zaro_kod([]))

    def test_osszesito_legfeljebb_15(self):
        sorok = ['HIBA %d' % i for i in range(30)] + ['semmi']
        ki = gv.osszesito(sorok)
        self.assertEqual(len(ki), 15)
        self.assertEqual(ki[-1], 'HIBA 29')

    def test_log_fut_majd_zaro_sor(self):
        with tempfile.TemporaryDirectory() as d:
            ut = os.path.join(d, 'x.log')
            with open(ut, 'w', encoding='utf-8') as f:
                f.write('indul\nRENDBEN E1\n')

            def zar():
                time.sleep(0.6)
                with open(ut, 'a', encoding='utf-8') as f:
                    f.write('HIBA E2 árvíztűrő\nPUSHELOTT EXIT 1\n')
            t = threading.Thread(target=zar)
            t.start()
            kod, sorok = gv.var_log(ut, False, 10, 0.2)
            t.join()
            self.assertEqual(kod, 1)
            self.assertEqual(gv.osszesito(sorok), ['RENDBEN E1', 'HIBA E2 árvíztűrő'])

    def test_log_idotullepes(self):
        with tempfile.TemporaryDirectory() as d:
            ut = os.path.join(d, 'x.log')
            with open(ut, 'w', encoding='utf-8') as f:
                f.write('fut\n')
            kod, _ = gv.var_log(ut, False, 0.5, 0.1)
            self.assertEqual(kod, 124)

    def test_main_log_kilepesi_kod(self):
        with tempfile.TemporaryDirectory() as d:
            ut = os.path.join(d, 'x.log')
            with open(ut, 'w', encoding='utf-8') as f:
                f.write('HIBA x\nEXIT 7\n')
            self.assertEqual(gv.main(['--log', ut, '--varakozas', '0.1']), 7)

    def test_main_argumentum_nelkul(self):
        self.assertEqual(gv.main([]), 2)


class JegyTeszt(unittest.TestCase):
    def test_jegy_eltunik(self):
        allapotok = [['fut pid 123, d, t óta: lapgen-tesztek'], ['fut pid 123, d, t óta: lapgen-tesztek'], []]
        it = iter(allapotok)
        kod = gv.var_jegy('lapgen', None, False, 10, 0, sorok_fn=lambda: next(it), alvas=lambda _x: None)
        self.assertEqual(kod, 0)

    def test_nincs_jegy(self):
        self.assertEqual(gv.var_jegy('nincs', None, False, 10, 0, sorok_fn=lambda: ['fut pid 1, d, t óta: más'], alvas=lambda _x: None), 3)

    def test_azonosito_es_idotullepes(self):
        ido = [0.0]
        def ora():
            ido[0] += 5
            return ido[0]
        kod = gv.var_jegy(None, '123', False, 12, 0, sorok_fn=lambda: ['fut pid 123, d, t óta: x'], alvas=lambda _x: None, ora=ora)
        self.assertEqual(kod, 124)
        self.assertEqual(gv.egyezik(['fut pid 1234, d'], None, '123'), [])


if __name__ == '__main__':
    unittest.main()
