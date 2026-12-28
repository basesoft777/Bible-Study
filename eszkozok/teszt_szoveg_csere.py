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
from unittest import mock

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
        self.ir('adat/proba.tsv', 'fej\nadat\n\nnegyedik\nötödik\n'.encode('utf-8'))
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
        biz = 'adat/proba.tsv:4-5; be/uj_22/x.tsv:210; adat/proba.tsv:2–4'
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
        self.hiba([self.sor(biz='adat/proba.tsv:6')], 'fájlon kívül')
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

    def test_nem_bizonyitek(self):
        self.ir('adat/komm.tsv', '# GENERÁLT: x\nfej\nadat\n# megjegyzés\n'.encode('utf-8'))
        self.hiba([self.sor(biz=A + ':2')], 'célfájl')
        self.hiba([self.sor(biz=A + ':1')], 'célfájl')
        self.hiba([self.sor(biz=A + ':2-3')], 'célfájl')
        self.hiba([self.sor(biz='adat/proba.tsv:1')], 'fejlécsora')
        self.hiba([self.sor(biz='adat/komm.tsv:2')], 'fejlécsora')
        self.hiba([self.sor(biz='adat/komm.tsv:1')], 'kommentsor')
        self.hiba([self.sor(biz='adat/komm.tsv:4')], 'kommentsor')
        self.assertEqual(self.fut([self.sor(biz=A + ':3')])[0], 0)

    def test_minden_hivatkozas_ellenorzott(self):
        for rossz in ('forras=adat/nincs.tsv:9', 'versszöveg:adat/nincs.tsv:9', '»adat/nincs.tsv:9«',
                      '+adat/nincs.tsv:9', 'adat/nincs.tsv : 9', 'adat/meres 1/nincs.tsv:99', 'adat/proba.tsv:2—99999',
                      'ADAT/nincs.tsv:9', 'adat/nincs:9', 'adat/proba.tsv:2abc'):
            kod, ki = self.fut([self.sor(biz=JO_BIZ + '; ' + rossz)])
            self.assertEqual(kod, 1, '%s\n%s' % (rossz, ki))
            self.valtozatlan()
        kod, ki = self.fut([self.sor(biz='forras=adat/proba.tsv:2, »konkordancia/x.tsv:2«')])
        self.assertIn('nincs ilyen fájl', ki)
        self.assertEqual(self.fut([self.sor(biz='forras=adat/proba.tsv:2.')])[0], 0)

    def test_puszta_emlites_nem_hiba(self):
        biz = JO_BIZ + '; lásd adat/proba.tsv H7121: a több, és adat/proba.tsv és be/x.tsv:3'
        self.assertEqual(self.fut([self.sor(biz=biz)])[0], 0)

    def test_pontpont_a_fan_belul_is_tilos(self):
        self.hiba([self.sor(biz=JO_BIZ + '; adat/../adat/proba.tsv:2')], 'kilép a fából')

    def test_forditott_tartomany(self):
        self.hiba([self.sor(biz='adat/proba.tsv:4-2')], 'fájlon kívül')

    def test_ures_vegpont(self):
        self.hiba([self.sor(biz='adat/proba.tsv:2-3')], 'üres')
        self.hiba([self.sor(biz='adat/proba.tsv:3-4')], 'üres')

    def test_linken_at_kilepo_utvonal(self):
        kint = os.path.join(self.gy, 'kintmappa')
        os.makedirs(kint)
        with open(os.path.join(kint, 'x.tsv'), 'wb') as f:
            f.write(b'fej\nadat\n')
        link = os.path.join(self.fa, 'adat', 'link')
        if os.name == 'nt':
            import _winapi
            _winapi.CreateJunction(kint, link)
            self.addCleanup(os.rmdir, link)
        else:
            os.symlink(kint, link)
        self.hiba([self.sor(biz='adat/link/x.tsv:2')], 'kilép a fából')

    def test_tobbszor_allo_uj_nem_kesz(self):
        self.hiba([self.sor(regi='nincs ilyen', uj='s')], 'uj 3-szor')

    def test_uj_mashol_mar_all(self):
        self.hiba([self.sor(regi='Másik', uj='régi mondat')], 'második futás')

    def test_elirt_regi_kulon_kiirva(self):
        kod, ki = self.fut([self.sor(regi='elírt', uj='Másik sor', az='T9')])
        self.assertEqual(kod, 0, ki)
        self.assertIn('MÁR KÉSZ: T9', ki)
        self.valtozatlan()

    def test_lanc_es_atfedes(self):
        for elso, masodik in ((('Másik', 'Másik BBB'), ('BBB', 'CCC')),
                              (('BBB', 'CCC'), ('Másik', 'Másik BBB')),
                              (('Másik', 'negyedik'), ('negyedik', 'ötödik')),
                              (('Másik sor', 'x'), ('Másik', 'y')),
                              (('Másik s', 'x'), ('sik sor', 'y'))):
            sorok = [self.sor(regi=elso[0], uj=elso[1]), self.sor(regi=masodik[0], uj=masodik[1], az='T2')]
            kod, ki = self.fut(sorok)
            self.assertEqual(kod, 1, ki)
            self.valtozatlan()

    def test_ket_fajl(self):
        sorok = [self.sor(), self.sor(fajl=B, regi='harmadik', uj='negyedik', az='T2')]
        self.assertEqual(self.fut(sorok)[0], 0)
        self.assertEqual(self.olvas(B), B_TARTALOM.replace(b'harmadik', b'negyedik'))

    def test_irasi_hiba_visszaallit(self):
        sorok = [self.sor(), self.sor(fajl=B, regi='harmadik', uj='negyedik', az='T2')]
        valodi_csere, valodi_masol = os.replace, shutil.copymode
        for nev, modul, valodi in (('replace', SZ.os, valodi_csere), ('copymode', SZ.shutil, valodi_masol)):
            hivas = []

            def hibas(a, b, valodi=valodi):
                hivas.append(a)
                if len(hivas) == 2:
                    raise PermissionError('szimulált')
                return valodi(a, b)

            with mock.patch.object(modul, nev, hibas):
                kod, ki = self.fut(sorok)
            self.assertEqual(kod, 1, ki)
            self.assertIn('visszaállt', ki)
            self.valtozatlan()
            self.assertEqual(sorted(os.listdir(os.path.join(self.fa, 'motivumok'))), ['A.md', 'B.md'])

    def test_hamis_hivatkozas_mas_irasmodban(self):
        for rossz in ('`adat/nincs.tsv`:9', '„adat/nincs.tsv”:9', '(adat/nincs.tsv):9', 'adat/nincs ilyen.tsv:9',
                      'adat/nincs(1).tsv:9', 'adat/a b c/n.tsv:9', 'adat/nincs.tsv:L9', 'adat/nincs.tsv: 9',
                      'adat/nincs.tsv – 9999', 'nincs.tsv:9'):
            self.hiba([self.sor(biz=JO_BIZ + '; ' + rossz)], 'útvonal:sorszám, hivatkozásonként kiírva')

    def test_hivatkozas_nem_ellenorzott_folytatasa(self):
        for biz in ('adat/proba.tsv:2 – 9999', 'adat/proba.tsv:2 - 9999', 'adat/proba.tsv:2-9999x',
                    'adat/proba.tsv:2..99', 'adat/proba.tsv:2/9999', 'adat/proba.tsv:2, 99999',
                    'adat/proba.tsv:2,99999; x', 'adat/proba.tsv:2 (1Móz 3:16), 99999 (4:7)',
                    'adat/proba.tsv:2, :99999', '`adat/proba.tsv:2`, 99–100.',
                    'adat/proba.tsv:2; be/x.tsv:210, 238'):
            self.hiba([self.sor(biz=biz)], 'útvonal:sorszám, hivatkozásonként kiírva')

    def test_magyarazo_szoveg_szabad(self):
        biz = ('lekérdezés: 26 későbbi hely, lánc-szóval 21, nélküle 5; adat/proba.tsv:2 (Ézs 24:5-6), '
               'adat/proba.tsv:4 (H6975, n=1392), 26 későbbi hely, 21 lánc-szóval, 4:7, 1Móz 3:16, 3. pont; '
               'az 53:2 tárgya más szó (Gen 3:17, 23); H6975 nélkül 1382 vers')
        kod, ki = self.fut([self.sor(biz=biz)])
        self.assertEqual(kod, 0, ki)

    def test_ket_csere_egy_sorban(self):
        self.ir(A, 'Első mondat itt. Második mondat ott. Harmadik.\n'.encode('utf-8'))
        sorok = [self.sor(regi='Első mondat itt.', uj='E.'),
                 self.sor(regi='Második mondat ott.', uj='A második, hosszabban megírva.', az='T2')]
        kod, ki = self.fut(sorok)
        self.assertEqual(kod, 0, ki)
        self.assertEqual(self.olvas(A), 'E. A második, hosszabban megírva. Harmadik.\n'.encode('utf-8'))

    def test_visszaallitasi_hiba_kiirva(self):
        sorok = [self.sor(), self.sor(fajl=B, regi='harmadik', uj='negyedik', az='T2')]
        valodi_csere, hivas = os.replace, []

        def hibas_csere(a, b):
            hivas.append(a)
            if len(hivas) >= 2:
                raise PermissionError('szimulált')
            return valodi_csere(a, b)

        def hibas_nyitas(ut, mod='r', *a, **kw):
            if mod == 'wb' and str(ut).endswith('A.md'):
                raise PermissionError('szimulált')
            return open(ut, mod, *a, **kw)

        with mock.patch.object(SZ.os, 'replace', hibas_csere), \
                mock.patch.object(SZ, 'open', hibas_nyitas, create=True):
            kod, ki = self.fut(sorok)
        self.assertEqual(kod, 1, ki)
        self.assertIn('a visszaállítás is hibázott', ki)
        self.assertIn('NEM az eredeti tartalmú: motivumok/A.md', ki)
        self.assertNotIn('visszaállt', ki)
        self.assertEqual(self.olvas(B), B_TARTALOM)
        self.assertEqual(sorted(os.listdir(os.path.join(self.fa, 'motivumok'))), ['A.md', 'B.md'])


if __name__ == '__main__':
    unittest.main()
