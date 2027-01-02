#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/teszt_lekerdez_sir.py -- F28 DT25 (d): a lekerdez.py a Jeremiás
siralmai „Sir” és „JSir” alakját CSAK a scope-olvasásban kezeli; az
adatbeolvasás (parse_igehely, load_*) változatlan.

Követelmény (ELLENOR_F28 1. tétel):
  - a rögzített parancsok (adat/auditok.tsv 169-171: `lxx-hid`, `tsk`,
    `karoli` a `Sir 2:8`-ra; `gerinc "Sir 2"`, `scan --szakasz "Sir 2"`)
    a rögzített / az F28 előtti (e39f145) n-nel futnak újra;
  - a „JSir” alak ugyanezeken az utakon ugyanazt az n-t adja.

A várt n-ek: auditok.tsv 169 (lxx-hid n=24), 170 (tsk n=15), 171 (karoli
n=1); a gerinc és a scan értékét az F28 előtti kód (e39f145) adta ugyanerre a
parancsra (n=38, n=10) — l. naplok/EMELES_naplo.md, DT25 (d).

N-F142a: a „Sir” 1–5. fejezeténél a stderr figyelmeztet, hogy ez a Siralmak;
a 6. fejezettől (ez csak a Sirák könyve lehet, amely nincs az adatban) hiba,
proveniencia-sor és naplóbejegyzés nélkül — minden igehelyet fogadó alparancsnál.

    python eszkozok/teszt_lekerdez_sir.py
"""

import argparse
import contextlib
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)

import lekerdez as L  # noqa: E402

LEKERDEZ = os.path.join(ITT, 'lekerdez.py')


def futtat_n(*args):
    """A lekerdez.py futtatása; a proveniencia-sor scope-ja és n-je."""
    env = dict(os.environ, PYTHONIOENCODING='utf-8')
    p = subprocess.run([sys.executable, LEKERDEZ, *args], capture_output=True,
                       text=True, encoding='utf-8', env=env)
    m = re.search(r'proveniencia: scope=([^|]*)\|.*\| n=(\d+) \|', p.stdout)
    if not m:
        raise AssertionError(f'nincs proveniencia-sor: {args}\n{p.stdout}\n{p.stderr}')
    return m.group(1).strip(), int(m.group(2))


class ScopeUtak(unittest.TestCase):
    """Minden érintett parancs, mindkét alakkal, a rögzített n-nel."""

    def _mindket_alak(self, sir_args, jsir_args, n_vart, scope_sir):
        scope, n = futtat_n(*sir_args)
        self.assertEqual(n, n_vart, sir_args)
        self.assertEqual(scope, scope_sir, 'a proveniencia a parancssori alakot rögzíti')
        _, n2 = futtat_n(*jsir_args)
        self.assertEqual(n2, n_vart, jsir_args)

    def test_lxx_hid(self):  # auditok.tsv:169
        self._mindket_alak(('lxx-hid', 'Sir 2:8'), ('lxx-hid', 'JSir 2:8'), 24, 'range:Sir 2:8')

    def test_tsk(self):  # auditok.tsv:170
        self._mindket_alak(('tsk', 'Sir 2:8'), ('tsk', 'JSir 2:8'), 15, 'range:Sir 2:8')

    def test_karoli(self):  # auditok.tsv:171
        self._mindket_alak(('karoli', 'Sir 2:8'), ('karoli', 'JSir 2:8'), 1, 'range:Sir 2:8')

    def test_gerinc(self):  # e39f145: n=38
        self._mindket_alak(('gerinc', 'Sir 2', 'Ézs 34'), ('gerinc', 'JSir 2', 'Ézs 34'), 38,
                           'range:Sir 2+Ézs 34')

    def test_scan_szakasz(self):  # e39f145: n=10
        self._mindket_alak(('scan', 'H1323', '--szakasz', 'Sir 2'),
                           ('scan', 'H1323', '--szakasz', 'JSir 2'), 10, 'range:Sir 2')


class ScopeSegedek(unittest.TestCase):
    def test_scope_adat_igehely(self):
        self.assertEqual(L.scope_adat_igehely('JSir 2:8'), 'Sir 2:8')
        self.assertEqual(L.scope_adat_igehely('Sir 2:8'), 'Sir 2:8')
        self.assertEqual(L.scope_adat_igehely('1Móz 3:16'), '1Móz 3:16')

    def test_scope_range(self):
        self.assertEqual(L.scope_range('JSir 2')[1], 'Sir')
        self.assertEqual(L.scope_range('Sir 2')[1], 'Sir')

    def test_scope_to_step(self):
        self.assertEqual(L.scope_to_step('Sir 2:8'), 'Lam.2.8')
        self.assertEqual(L.scope_to_step('JSir 2:8'), 'Lam.2.8')
        self.assertEqual(L.scope_to_step('1Móz 3:16'), 'Gen.3.16')


# alparancs -> az argumentumai egy igehellyel; minden igehelyet vagy szakaszt fogadó alparancs itt áll
ALPARANCSOK = {
    'gerinc': lambda hely: ('gerinc', 'Ézs 34', hely),
    'scan': lambda hely: ('scan', 'H1323', '--szakasz', hely),
    'lxx-hid': lambda hely: ('lxx-hid', hely),
    'tsk': lambda hely: ('tsk', hely),
    'karoli': lambda hely: ('karoli', hely),
}
TARTOMANYOS = ('gerinc', 'scan')


def futtat(*args, **naplo):
    """Folyamaton belüli futtatás: (kilépési kód, stdout, stderr)."""
    ki, hiba, kod = io.StringIO(), io.StringIO(), 0
    with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(hiba):
        try:
            L.futtat_naplozva(L.build_parser().parse_args(list(args)), **naplo)
        except SystemExit as e:
            kod = e.code or 0
    return kod, ki.getvalue(), hiba.getvalue()


class SirakKonyve(unittest.TestCase):
    """N-F142a: a „Sir” a parancssorban a Siralmak; a Sirák könyve nincs az adatban."""

    def test_minden_igehelyes_alparancs_a_listaban(self):
        alp = next(a for a in L.build_parser()._actions if isinstance(a, argparse._SubParsersAction))
        igehelyes = {nev for nev, p in alp.choices.items()
                     if any(a.dest in L.IGEHELY_ARGUMENTUMOK for a in p._actions)}
        self.assertEqual(igehelyes, set(ALPARANCSOK))
        ismert = {'help', 'naplo', 'lepes', 'strong', 'strong_a', 'strong_b', *L.IGEHELY_ARGUMENTUMOK}
        for nev, p in alp.choices.items():
            self.assertLessEqual({a.dest for a in p._actions}, ismert, f'{nev}: új argumentum; igehelyet fogad?')

    def test_1_5_fejezet_figyelmeztet_az_eredmeny_marad(self):
        for nev, args in ALPARANCSOK.items():
            with self.subTest(nev):
                kod, ki, hiba = futtat(*args('Sir 1:3'))
                kod_j, ki_j, hiba_j = futtat(*args('JSir 1:3'))
                self.assertEqual((kod, kod_j), (0, 0))
                self.assertIn('proveniencia: ', ki)
                kivonat = lambda s: re.sub(r'ts=\S+', 'ts=', s)  # noqa: E731
                self.assertEqual(kivonat(ki), kivonat(ki_j).replace('JSir 1:3', 'Sir 1:3'))
                self.assertEqual(len(hiba.splitlines()), 1, hiba)
                self.assertIn('JSir', hiba)
                self.assertIn('Sirák könyve nincs az adatban', hiba)
                self.assertEqual(hiba_j, '')

    def test_6_fejezettol_hiba_proveniencia_nelkul(self):
        for nev, args in ALPARANCSOK.items():
            for hely in ('Sir 6:1', 'Sir 24:5', 'Sir 24,5', 'Sir 24.5', 'Sir 24', 'Sir 24:5a', 'Sir 4:1-6:3',
                         'Sir 4:1–6:3', 'Sir 5–7', 'Sir.24.5', 'Sir.2.8'):
                with self.subTest(nev, hely=hely):
                    kod, ki, hiba = futtat(*args(hely))
                    self.assertNotEqual(kod, 0)
                    self.assertEqual(ki, '')
                    self.assertIn('Sirák könyve nincs az adatban', hiba)

    def test_6_fejezetig_ero_tartomany_hiba(self):
        for nev in TARTOMANYOS:
            for hely in ('Sir 24', 'Sir 24:5-7', 'Sir 4:1-6:3', 'Sir 24:1-25:2'):
                with self.subTest(nev, hely=hely):
                    kod, ki, _ = futtat(*ALPARANCSOK[nev](hely))
                    self.assertNotEqual(kod, 0)
                    self.assertEqual(ki, '')

    def test_vers_szama_nem_fejezet(self):
        """A „Sir 2:8-10” 10-e vers, nem fejezet."""
        for nev in TARTOMANYOS:
            for hely in ('Sir 2:8-10', 'Sir 1:20-2:8', 'Sir 5'):
                with self.subTest(nev, hely=hely):
                    self.assertEqual(futtat(*ALPARANCSOK[nev](hely))[0], 0)

    def test_sir_sirak(self):
        for resz, vart in (('5', False), ('6', True), ('2:8-10', False), ('2:8–10', False), ('2,17', False),
                           ('2.17', False), ('5:1-24:5', True), ('1-24', True), ('2:8-6,1', True)):
            with self.subTest(resz):
                self.assertEqual(L._sir_sirak(resz), vart)

    def test_mas_konyvet_nem_erint(self):
        self.assertEqual(futtat('tsk', 'Jób 24:5')[2], '')
        self.assertEqual(futtat('scan', 'H1323')[2], '')

    def test_naplo(self):
        for hely, vart in (('Sir 24:5', False), ('Sir 2:8', True)):
            for nev, args in ALPARANCSOK.items():
                with self.subTest(nev, hely=hely):
                    tmp = tempfile.mkdtemp()
                    self.addCleanup(shutil.rmtree, tmp)
                    kod, _, _ = futtat('--naplo', 'F999', '--lepes', 'adhoc', *args(hely), naplok_mappa=tmp)
                    self.assertEqual(kod == 0, vart)
                    self.assertEqual(os.listdir(tmp), ['F999_lekerdezesek.tsv'] if vart else [])


class AdatbeolvasasValtozatlan(unittest.TestCase):
    """A közös parse_igehely nem kap álnevet (DT25 d)."""

    def test_parse_igehely_nem_alnevesit(self):
        self.assertEqual(L.parse_igehely('Sir 2:8'), ('Sir', 2, 8))
        self.assertEqual(L.parse_igehely('JSir 2:8'), ('JSir', 2, 8))
        self.assertEqual(L.parse_igehely('1Móz 3:16'), ('1Móz', 3, 16))

    def test_nincs_regi_alnev(self):
        self.assertFalse(hasattr(L, 'REGI_ALNEV'))

    def test_tahot_sir_kulcs(self):
        sorok = [r for r in L.load_tahot() if r['_parsed'][:2] == ('Sir', 2)]
        self.assertTrue(sorok, 'a TAHOT Siralmak 2. fejezete a saját „Sir” kulcsán olvasandó')


if __name__ == '__main__':
    unittest.main(verbosity=2)
