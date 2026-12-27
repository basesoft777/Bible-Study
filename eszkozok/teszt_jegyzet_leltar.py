#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_jegyzet_leltar.py -- F251: a jegyzet-leltár osztályozása, kivétel-táblája, `--tol` szűrése és kapu-kilépése.

Futtatás: python eszkozok/teszt_jegyzet_leltar.py
"""
import datetime
import os
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jegyzet_leltar as J  # noqa: E402
import ideiglenes_hely as IH  # noqa: E402


class OsztalyozTest(unittest.TestCase):
    def test_osztalyok(self):
        repoban = {'meres.md': {'x'}}
        kiv = {'local_a/naplo.tsv': 'ok'}
        self.assertEqual(J.osztalyoz('local_a/meres.md', repoban, kiv, True), 'repoban')
        self.assertEqual(J.osztalyoz('local_a/meres.md', repoban, kiv, False), 'eltero')
        self.assertEqual(J.osztalyoz('local_a/naplo.tsv', repoban, kiv), 'kivetel')
        self.assertEqual(J.osztalyoz('local_a/F251_atado_2026-12-01.md', repoban, kiv), 'atado')
        self.assertEqual(J.osztalyoz('local_a/X_SOR.md', repoban, kiv), 'atado')
        # a döntésfájl nem átadó (az ellenőr lelete, F251)
        self.assertEqual(J.osztalyoz('local_a/INTEGRATOR_DONTESEK_218c.md', repoban, kiv), 'kint')
        self.assertEqual(J.osztalyoz('local_a/felmeres.md', repoban, kiv), 'kint')

    def test_kivetel_utvonalra_szol(self):
        # másik session azonos nevű fájlját nem menti fel
        self.assertEqual(J.osztalyoz('local_b/naplo.tsv', {}, {'local_a/naplo.tsv': 'ok'}), 'kint')


class NormalTest(unittest.TestCase):
    def test_sorveg_es_azonosito_nem_szamit(self):
        self.assertEqual(J.normal(b'a DT-F239a es N-F240a\r\n'), J.normal(b'a DT1011 es N249\n'))

    def test_nem_toro_kotojel_nem_szamit(self):
        self.assertEqual(J.normal('a DT‑F175vr\n'.encode('utf-8')), J.normal(b'a DT-F175vr\n'))

    def test_szoveg_elterese_szamit(self):
        self.assertNotEqual(J.normal(b'a DT-F0a\n'), J.normal(b'a dontes-helyorzo\n'))

    def test_mas_szo_nem_azonosito(self):
        self.assertEqual(J.normal(b'DTX N-gram FN12\n'), b'DTX N-gram FN12\n')


class KivetelTablaTest(unittest.TestCase):
    def tabla(self, szoveg):
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, 'adat'))
        with open(os.path.join(d, J.KIVETEL_UT), 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg)
        return J.kivetelek(d)

    def test_jo(self):
        self.assertEqual(self.tabla('fajl\tok\nlocal_a/x.txt\tindok\n'), {'local_a/x.txt': 'indok'})

    def test_hibas_fejlec(self):
        with self.assertRaises(ValueError):
            self.tabla('nev\tok\n')

    def test_ures_ok(self):
        with self.assertRaises(ValueError):
            self.tabla('fajl\tok\nlocal_a/x.txt\t\n')

    def test_puszta_nev(self):
        with self.assertRaises(ValueError):
            self.tabla('fajl\tok\nx.txt\tindok\n')


class LeltarTest(unittest.TestCase):
    def test_tol_szures_es_relativ_ut(self):
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, 'local_a', 'al'))
        uj = os.path.join(d, 'local_a', 'al', 'meres.md')
        regi = os.path.join(d, 'local_a', 'regi.md')
        kep = os.path.join(d, 'local_a', 'kep.png')
        for ut in (uj, regi, kep):
            with open(ut, 'w', encoding='utf-8') as f:
                f.write('x')
        regi_ido = datetime.datetime(2026, 1, 1).timestamp()
        os.utime(regi, (regi_ido, regi_ido))
        sorok = J.leltar(d, datetime.datetime(2026, 6, 1), set(), {})
        self.assertEqual(sorok, [('kint', 1, 'local_a/al/meres.md')])

    def test_kapu_kilepes(self):
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, 'local_a'))
        with open(os.path.join(d, 'local_a', 'felmeres_xyz_f251teszt.md'), 'w', encoding='utf-8') as f:
            f.write('x')
        self.assertEqual(J.main(['--gyoker', d, '--tol', '2000-01-01', '--alap', 'HEAD', '--kapu']), 1)
        self.assertEqual(J.main(['--gyoker', d, '--tol', '2000-01-01', '--alap', 'HEAD']), 0)


if __name__ == '__main__':
    with IH.teszt_hely():
        unittest.main()
