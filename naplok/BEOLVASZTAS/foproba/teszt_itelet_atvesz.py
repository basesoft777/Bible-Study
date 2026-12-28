#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_itelet_atvesz.py — az itelet_atvesz.py ellenőrzéseinek bukó és sikeres próbái saját kis mintákkal (F241).

    python naplok/BEOLVASZTAS/foproba/teszt_itelet_atvesz.py"""
import contextlib
import io
import os
import re
import shutil
import sys
import tempfile
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import itelet_atvesz as m  # noqa: E402

FEJ = '\t'.join(m.FEJ)
IFEJ = '\t'.join(m.IFEJ)


def minta(elotag):
    return [['adat/x.tsv', elotag + '|G0052', 'régi\u2028sor "idézet"', 'בְּרֵאשִׁ֖ית', '', '', '', elotag + '1', 'sonnet'],
            ['adat/x.tsv', elotag + '|G2219', 'ζύμη „régi”', 'új', '', '', '', elotag + '2', 'sonnet'],
            ['adat/y.tsv', elotag + '|H0001', 'a', 'b', '', '', '', elotag + '3', 'sonnet']]


def iteletek(elotag):
    return [[elotag + '3', 'jo', ''], [elotag + '1', 'jo', 'rendben\u2028"ἀγνοέω"'], [elotag + '2', 'jo', '']]


def tsv(fej, sorok):
    return (''.join(x + '\n' for x in [fej] + ['\t'.join(s) for s in sorok])).encode('utf-8')


class Atvetel(unittest.TestCase):

    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.d, ignore_errors=True)
        self.gy, self.vak = os.path.join(self.d, 'gy'), os.path.join(self.d, 'vak')
        self.mm = os.path.join(self.gy, 'naplok', 'MINOSEG_meres')
        os.makedirs(self.mm)
        os.makedirs(self.vak)
        for lanc in ('egy', 'ketto'):
            self.mindketto(lanc, minta(lanc))
            self.ir(self.ut('itelet', lanc), tsv(IFEJ, iteletek(lanc)))

    def ut(self, fajta, lanc):
        if fajta == 'eles':
            return os.path.join(self.mm, 'vak_%s.tsv' % lanc)
        return os.path.join(self.vak, '%s_%s.tsv' % (fajta, lanc))

    def ir(self, ut, adat):
        with open(ut, 'wb') as f:
            f.write(adat)

    def olvas(self, ut):
        with open(ut, 'rb') as f:
            return f.read()

    def mindketto(self, lanc, sorok, fej=FEJ):
        self.ir(self.ut('eles', lanc), tsv(fej, sorok))
        self.ir(self.ut('minta', lanc), tsv(fej, sorok))

    def elesek(self):
        return {x: self.olvas(os.path.join(self.mm, x)) for x in os.listdir(self.mm)}

    def fut(self, *lancok, proba=False):
        ki = io.StringIO()
        with contextlib.redirect_stdout(ki):
            kod = m.main(['--gyoker', self.gy, '--vak', self.vak] + (['--proba'] if proba else []) + list(lancok or ('egy', 'ketto')))
        return kod, ki.getvalue()

    def bukik(self, *reszek, lancok=()):
        elotte = self.elesek()
        for proba in (False, True):
            kod, ki = self.fut(*lancok, proba=proba)
            self.assertEqual(kod, 1, ki)
            for r in reszek:
                self.assertIn(r, ki)
            self.assertEqual(self.elesek(), elotte)

    def modosit_itelet(self, sorok, lanc='ketto'):
        self.ir(self.ut('itelet', lanc), tsv(IFEJ, sorok))

    # azonosság
    def test_elteres_minden_rogzitett_mezoben(self):
        for k in m.ROGZITETT:
            s = minta('ketto')
            s[1][k] += 'x'
            self.ir(self.ut('minta', 'ketto'), tsv(FEJ, s))
            self.bukik('3. sor, `%s` mező' % m.FEJ[k])

    def test_sorrend_es_sorszam(self):
        s = minta('ketto')
        self.ir(self.ut('minta', 'ketto'), tsv(FEJ, [s[1], s[0], s[2]]))
        self.bukik('2. sor, `kulcs` mező')
        self.ir(self.ut('minta', 'ketto'), tsv(FEJ, s[:2]))
        self.bukik('4. sor, sorszám')

    # formai hibák
    def test_formai_hibak(self):
        for fajta in ('eles', 'minta', 'itelet'):
            ut = self.ut(fajta, 'ketto')
            jo = self.olvas(ut)
            fej, maradek = jo.split(b'\n', 1)
            for rossz, uzenet in ((jo.replace(b'\n', b'\r\n'), '„\\r”'), (jo[:-1], 'záró újsor'), (jo + b'a\tb\n', 'mező a várt'),
                                  (b'', 'üres fájl'), (b'\xff' + jo, 'nem olvasható'), (b'x' + fej + b'\n' + maradek, 'fejléc'),
                                  (b'\xef\xbb\xbf' + jo, 'fejléc')):
                with self.subTest(fajta=fajta, uzenet=uzenet):
                    self.ir(ut, rossz)
                    self.bukik(uzenet)
            os.remove(ut)
            self.bukik('nem olvasható')
            self.ir(ut, jo)

    def test_ures_minta(self):
        self.mindketto('ketto', [])
        self.modosit_itelet([])
        self.bukik('üres az éles minta', 'üres a vak minta')

    # kitöltött éles minta
    def test_mar_kitoltott(self):
        for k in (4, 5, 6):
            s = minta('ketto')
            s[2][k] = 'ember'
            self.ir(self.ut('eles', 'ketto'), tsv(FEJ, s))
            self.bukik('4. sora már ki van töltve (%s)' % m.FEJ[k])

    # lenyomatok
    def test_dupla_lenyomat_a_mintaban(self):
        s = minta('ketto')
        s[2][7] = 'ketto1'
        self.mindketto('ketto', s)
        self.bukik('dupla lenyomat a mintában: ketto1')

    def test_itelet_lenyomatok(self):
        s = iteletek('ketto')
        self.modosit_itelet(s[1:])
        self.bukik('hiányzó ítélet, lenyomat ketto3')
        self.modosit_itelet(s + [['idegen', 'jo', '']])
        self.bukik('fölös ítélet (a mintában nincs), lenyomat idegen')
        self.modosit_itelet(s + s[:1])
        self.bukik('dupla lenyomat az ítéletfájlban: ketto3')

    # ítéletértékek
    def test_ertek_es_megjegyzes(self):
        for ertek, megj, uzenet in (('JO', '', 'ismeretlen ítélet'), ('jo ', '', 'ismeretlen ítélet'), ('hiba', '', '`hiba` ítéletnél'),
                                    ('hiba', ' ', '`hiba` ítéletnél'), ('', '', '`üres` ítéletnél')):
            s = iteletek('ketto')
            s[0][1:] = [ertek, megj]
            self.modosit_itelet(s)
            self.bukik(uzenet)

    # író
    def test_iro(self):
        for iro, uzenet in (('  ' + m.ITELO.upper() + ' ', 'azonos az ítélővel'), ('', 'üres az `iro`'), ('  ', 'üres az `iro`')):
            s = minta('ketto')
            s[1][8] = iro
            self.mindketto('ketto', s)
            self.bukik('3. sor', uzenet)

    def test_ketszer_megadott_lanc(self):
        self.bukik('egy: a lánc többször van megadva', lancok=('egy', 'egy'))

    def test_minden_hiba_kiirodik(self):
        self.modosit_itelet(iteletek('egy')[1:], 'egy')
        self.modosit_itelet(iteletek('ketto')[1:])
        self.bukik('egy: hiányzó ítélet', 'ketto: hiányzó ítélet')

    # írási hiba
    def test_iras_hiba_nem_hagy_nyomot(self):
        elotte = self.elesek()
        eredeti, n = tempfile.mkstemp, []

        def masodiknal(**kw):
            n.append(1)
            if len(n) == 2:
                raise OSError('betelt a lemez')
            return eredeti(**kw)

        with mock.patch.object(m.tempfile, 'mkstemp', masodiknal):
            kod, ki = self.fut()
        self.assertEqual(kod, 1, ki)
        self.assertEqual(self.elesek(), elotte)
        with mock.patch.object(m.os, 'replace', side_effect=OSError('nem megy')):
            kod, ki = self.fut()
        self.assertEqual(kod, 1, ki)
        self.assertEqual(self.elesek(), elotte)

    # pozitív
    def vart(self, lanc, itelet):
        s = minta(lanc)
        for x in s:
            ertek, megj = {i[0]: i[1:] for i in itelet}[x[7]]
            x[4:7] = [ertek, m.ITELO if ertek else '', megj]
        return tsv(FEJ, s)

    def test_sikeres_atvetel_es_masodik_futas(self):
        kod, ki = self.fut()
        self.assertEqual(kod, 0, ki)
        self.assertIn('egy: 3 sor, 3 jo, 0 hiba, 0 nem dönthető', ki)
        self.assertEqual(self.elesek(), {'vak_%s.tsv' % x: self.vart(x, iteletek(x)) for x in ('egy', 'ketto')})
        self.bukik('már ki van töltve')

    def test_hiba_es_nem_dontheto(self):
        s = iteletek('egy')
        s[0][1:] = ['hiba', 'rossz vers']
        s[2][1:] = ['', 'nem dönthető el']
        self.modosit_itelet(s, 'egy')
        kod, ki = self.fut('egy')
        self.assertEqual(kod, 3, ki)
        self.assertIn('egy: 3 sor, 1 jo, 1 hiba, 1 nem dönthető', ki)
        self.assertIn('hiba: adat/y.tsv | egy|H0001 | egy3 | rossz vers', ki)
        self.assertIn('nem dönthető: adat/x.tsv | egy|G2219 | egy2 | nem dönthető el', ki)
        self.assertEqual(self.olvas(self.ut('eles', 'egy')), self.vart('egy', s))
        self.assertEqual(self.olvas(self.ut('eles', 'ketto')), tsv(FEJ, minta('ketto')))
        self.bukik('már ki van töltve', lancok=('egy',))

    def test_helyorzos_sor_kihagy_jelet_kap(self):
        jel = m.szamkiosztas.KIHAGY_JELOLES
        s = minta('egy')
        s[0][2] = 'törölt sor DT-F9a'          # szamkiosztas-kihagy
        s[1][3] = 'lásd N-F9'                  # szamkiosztas-kihagy
        self.mindketto('egy', s)
        t = iteletek('egy')
        t[2][2] = 'már jelölt, ' + jel         # az egy2 sor megjegyzése
        self.modosit_itelet(t, 'egy')
        kod, ki = self.fut('egy')
        self.assertEqual(kod, 0, ki)
        sorok = self.olvas(self.ut('eles', 'egy')).decode('utf-8').split('\n')[1:-1]
        mezok = [x.split('\t') for x in sorok]
        self.assertEqual([x[6] for x in mezok], ['rendben\u2028"ἀγνοέω"; ' + jel, 'már jelölt, ' + jel, ''])
        self.assertEqual([x[2] for x in mezok], [x[2] for x in s])
        self.assertEqual(sorok[2], '\t'.join(s[2][:4] + ['jo', m.ITELO, ''] + s[2][7:]))

    def test_kihagy_jel_ures_megjegyzesnel_es_ismetelve(self):
        jel = m.szamkiosztas.KIHAGY_JELOLES
        sor = ['f', 'k', 'DT-F9a', 'u', 'jo', 'i', '', 'l', 'w']     # szamkiosztas-kihagy
        egyszer = m.kihagy_jel(sor)
        self.assertEqual(egyszer[6], jel)
        self.assertEqual(m.kihagy_jel(egyszer), egyszer)

    def test_proba_nem_ir(self):
        elotte = self.elesek()
        kod, ki = self.fut(proba=True)
        self.assertEqual(kod, 0, ki)
        self.assertEqual(self.elesek(), elotte)
        self.assertEqual(sorted(elotte), ['vak_egy.tsv', 'vak_ketto.tsv'])

    def test_hivasi_hiba(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as c:
            m.main(['egy'])
        self.assertEqual(c.exception.code, 2)

    @unittest.skipUnless(os.path.exists(os.path.join(ITT, 'foproba.py')), 'a foproba.py nincs a szkript mellett')
    def test_itelo_egyezik_a_foprobaval(self):
        with open(os.path.join(ITT, 'foproba.py'), 'rb') as f:
            talalat = re.search(r"^ITELO = '([^'\n]*)'$", f.read().decode('utf-8'), re.M)
        self.assertEqual(talalat.group(1), m.ITELO)


if __name__ == '__main__':
    unittest.main()
