#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/teszt_lekerdez_konyv.py -- a lekerdez.py `tsk`, `gerinc` és `scan --szakasz` parancsa
ismeretlen könyvre hibát ad (nem nulla kilépés, magyar üzenet, proveniencia-sor és naplóbejegyzés
nélkül); ismert könyv üres találata n=0 marad.

    python eszkozok/teszt_lekerdez_konyv.py
"""

import contextlib
import io
import os
import shutil
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import lekerdez as L  # noqa: E402

PARANCSOK = {
    'tsk': lambda hely: ('tsk', hely),
    'gerinc': lambda hely: ('gerinc', '1Móz 3', hely),
    'scan': lambda hely: ('scan', 'H1323', '--szakasz', hely),
}


def futtat(*args, **naplo):
    """Folyamaton belüli futtatás: (kilépési kód, stdout, stderr)."""
    ki, hiba, kod = io.StringIO(), io.StringIO(), 0
    with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(hiba):
        try:
            L.futtat_naplozva(L.build_parser().parse_args(list(args)), **naplo)
        except SystemExit as e:
            kod = e.code or 0
    return kod, ki.getvalue(), hiba.getvalue()


class IsmeretlenKonyv(unittest.TestCase):
    def _hiba(self, nev, hely):
        kod, ki, hiba = futtat(*PARANCSOK[nev](hely))
        self.assertNotEqual(kod, 0)
        self.assertEqual(ki, '')
        self.assertIn('Nem futott lekérdezés', hiba)

    def test_ismeretlen_konyv(self):
        for nev in PARANCSOK:
            for hely in ('Xyz 3:3', 'Gen 1:1', 'Gen.1.1', '1Móz3:3'):
                with self.subTest(nev, hely=hely):
                    self._hiba(nev, hely)

    def test_tsk_hibas_alak(self):
        for hely in ('1Móz 3,16', '1Móz 3', '1Móz 3:16-18', 'Sir 2,8'):
            with self.subTest(hely=hely):
                self._hiba('tsk', hely)

    def test_jo_eset(self):
        for nev in PARANCSOK:
            for hely in ('1Móz 3:15', 'Zsolt 23:1', 'Mt 24:38', 'JSir 2:8'):
                with self.subTest(nev, hely=hely):
                    kod, ki, _ = futtat(*PARANCSOK[nev](hely))
                    self.assertEqual(kod, 0)
                    self.assertIn('proveniencia: ', ki)

    def test_valodi_ures_talalat_n0(self):
        for nev in ('tsk', 'scan'):
            with self.subTest(nev):
                kod, ki, _ = futtat(*PARANCSOK[nev]('1Móz 99:99'))
                self.assertEqual(kod, 0)
                self.assertIn('| n=0 |', ki)

    def test_naplo_nem_keletkezik(self):
        for nev, args in PARANCSOK.items():
            with self.subTest(nev):
                tmp = tempfile.mkdtemp()
                self.addCleanup(shutil.rmtree, tmp)
                kod, _, _ = futtat('--naplo', 'F999', '--lepes', 'adhoc', *args('Xyz 3:3'), naplok_mappa=tmp)
                self.assertNotEqual(kod, 0)
                self.assertEqual(os.listdir(tmp), [])


if __name__ == '__main__':
    unittest.main()
