#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_szoveg_csere.py -- a `szoveg_csere.py` tesztje (F241), ideiglenes fán; a repót nem módosítja.

Futtatás: python eszkozok/teszt_szoveg_csere.py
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
import szoveg_csere as SZ  # noqa: E402

FEJ = 'azonosito\tfajl\tregi\tuj\talap\tbizonyitek'
JO_BIZ = 'versszöveg: adat/proba.tsv:2 (1Móz 3:16)'
A = 'motivumok/A.md'
B = 'motivumok/B.md'
A_TARTALOM = '【NAPLO: régi mondat】\r\nElső: régi mondat.\r\nMásik sor.\r\n'.encode('utf-8')
B_TARTALOM = 'kettős kettős\nharmadik szó\n'.encode('utf-8')


class Alap(unittest.TestCase):
    def setUp(self):
        self.gy = tempfile.mkdtemp(prefix='szoveg_csere_teszt_')
        self.addCleanup(shutil.rmtree, self.gy, ignore_errors=True)
        self.fa = os.path.join(self.gy, 'fa')
        self.ir('adat/proba.tsv', 'fej\nadat\n\nnegyedik\n'.encode('utf-8'))
        self.ir(A, A_TARTALOM)
        self.ir(B, B_TARTALOM)
        with open(os.path.join(self.gy, 'kint.tsv'), 'wb') as f:
            f.write(b'x\ny\n')

    def ir(self, rel, adat):
        ut = os.path.join(self.fa, rel)
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'wb') as f:
            f.write(adat)

    def olvas(self, rel):
        with open(os.path.join(self.fa, rel), 'rb') as f:
            return f.read()

    def fut(self, sorok, fej=FEJ, kapcsolok=()):
        tabla = os.path.join(self.gy, 'tabla.tsv')
        with open(tabla, 'w', encoding='utf-8', newline='') as f:
            f.write('\r\n'.join([fej] + ['\t'.join(s) for s in sorok]) + '\r\n')
        ki = io.StringIO()
        with contextlib.redirect_stdout(ki):
            kod = SZ.main([self.fa, tabla] + list(kapcsolok))
        return kod, ki.getvalue()

    @staticmethod
    def sor(biz=JO_BIZ, fajl=A, regi='régi mondat', uj='új mondat', az='T1'):
        return [az, fajl, regi, uj, 'DT', biz]

    def valtozatlan(self):
        self.assertEqual(self.olvas(A), A_TARTALOM)
        self.assertEqual(self.olvas(B), B_TARTALOM)

    def hiba(self, sorok, reszlet, **kw):
        kod, ki = self.fut(sorok, **kw)
        self.assertEqual(kod, 1, ki)
        self.assertIn(reszlet, ki)
        self.valtozatlan()


class Teszt(Alap):
    def test_jo_eset_es_sorveg(self):
        kod, ki = self.fut([self.sor()])
        self.assertEqual(kod, 0, ki)
        self.assertEqual(self.olvas(A), A_TARTALOM.replace('Első: régi'.encode('utf-8'), 'Első: új'.encode('utf-8')))

    def test_idempotens(self):
        self.assertEqual(self.fut([self.sor()])[0], 0)
        egyszer = self.olvas(A)
        kod, ki = self.fut([self.sor()])
        self.assertEqual(kod, 0, ki)
        self.assertIn('már kész: 1', ki)
        self.assertEqual(self.olvas(A), egyszer)

    def test_uj_tartalmazza_a_regit(self):
        s = [self.sor(uj='régi mondat bővítve')]
        self.assertEqual(self.fut(s)[0], 0)
        egyszer = self.olvas(A)
        self.assertEqual(self.fut(s)[0], 0)
        self.assertEqual(self.olvas(A), egyszer)

    def test_ellenoriz_nem_ir(self):
        kod, ki = self.fut([self.sor()], kapcsolok=['--ellenoriz'])
        self.assertEqual(kod, 0, ki)
        self.valtozatlan()

    def test_tartomany_tobb_hivatkozas_es_kulso(self):
        biz = 'adat/proba.tsv:1-2; be/uj_22/x.tsv:210; adat/proba.tsv:2–4'
        kod, ki = self.fut([self.sor(biz=biz)])
        self.assertEqual(kod, 0, ki)

    def test_hianyzo_oszlop(self):
        self.hiba([self.sor()[:5]], 'hiányzó oszlop: bizonyitek', fej=FEJ.rsplit('\t', 1)[0])

    def test_hianyzo_mezo(self):
        self.hiba([self.sor()[:5]], '5 mező')

    def test_ures_bizonyitek(self):
        self.hiba([self.sor(biz='')], 'üres mező: bizonyitek')

    def test_nincs_ellenorizheto_hivatkozas(self):
        for biz in ('manual', 'be/uj_22/elofordulasok.tsv:210', 'eszkozok/x.py:1', 'proba.tsv:2'):
            self.hiba([self.sor(biz=biz)], 'nincs ellenőrizhető')

    def test_nem_letezo_fajl(self):
        self.hiba([self.sor(biz=JO_BIZ + '; adat/nincs.tsv:1')], 'nincs ilyen fájl')

    def test_tul_nagy_sorszam(self):
        self.hiba([self.sor(biz='adat/proba.tsv:5')], 'fájlon kívül')
        self.hiba([self.sor(biz='adat/proba.tsv:2-9')], 'fájlon kívül')
        self.hiba([self.sor(biz='adat/proba.tsv:0')], 'fájlon kívül')

    def test_ures_sor(self):
        self.hiba([self.sor(biz='adat/proba.tsv:3')], 'üres')

    def test_fabol_kilepo_utvonal(self):
        kint = os.path.join(self.gy, 'kint.tsv').replace('\\', '/')
        for biz in ('adat/../../kint.tsv:1', '../kint.tsv:1', kint + ':1', '/adat/proba.tsv:2'):
            self.hiba([self.sor(biz=JO_BIZ + '; ' + biz)], 'kilép a fából')
        self.hiba([self.sor(fajl='../kint.tsv', regi='x', uj='z')], 'kilép a fából')

    def test_ketszer_allo_regi_es_semmi_nem_irodik(self):
        sorok = [self.sor(), self.sor(fajl=B, regi='kettős', uj='egyes', az='T2')]
        self.hiba(sorok, 'regi 2-szor')

    def test_egy_hibas_bizonyitek_mindent_megallit(self):
        sorok = [self.sor(), self.sor(biz='manual', fajl=B, regi='harmadik', uj='negyedik', az='T2')]
        self.hiba(sorok, 'T2')


if __name__ == '__main__':
    unittest.main()
