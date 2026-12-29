#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/teszt_atallt_lap_eszkozok.py -- F241: az átállt motívumokat (general.ATALLT_MOTIVUMOK) érintő eszközök.

Lapot nem generál: a generáló hívást mindenhol helyettesítés pótolja; a tükör egy ideiglenes mini-gyökérből épül.

    python eszkozok/teszt_atallt_lap_eszkozok.py
"""
import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import types
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(ESZKOZOK)
sys.path.insert(0, ESZKOZOK)
import general  # noqa: E402
import generalt_nezetek as GN  # noqa: E402
import gepsor  # noqa: E402
import glossza_lexikon_forditas as GL  # noqa: E402
import lap_javit_proba as LJ  # noqa: E402
import lexikon_general as LG  # noqa: E402
import lexikon_ket_ut_meres as KM  # noqa: E402
from lapgen import fo as lapgen_fo  # noqa: E402
from lapgen.bemenet import ubs  # noqa: E402

ID = 'HAMART-001'
FORRAS = 'tematikus_lezart/proba.md'
LAP = 'lexikon/%s_TUDOMANYOS.md' % ID


def tilos(*a, **k):
    raise AssertionError('tiltott hívás (a régi generátor útja): %r %r' % (a, k))


class Alap(unittest.TestCase):
    def cserel(self, obj, nev, ertek):
        regi = getattr(obj, nev)
        setattr(obj, nev, ertek)
        self.addCleanup(setattr, obj, nev, regi)

    def tmp(self):
        t = tempfile.mkdtemp(prefix='atallt_')
        self.addCleanup(shutil.rmtree, t, True)
        return t


class LapJavit(Alap):
    def setUp(self):
        self.gy, self.ki = self.tmp(), self.tmp()
        self.ir(FORRAS, b'Bevezet\xc5\x91.\r\nA r\xc3\xa9gi mondat.\r\n')
        self.ir(LAP, '<!-- GENERÁLT: proba | ts=2026-01-02 -->\nx\n'.encode('utf-8'))
        with open(os.path.join(ROOT, *GN.JEGYZEK.split('/')), 'rb') as f:
            self.ir(GN.JEGYZEK, f.read())
        subprocess.run(['git', 'init', '-q'], cwd=self.gy, check=True)
        if hasattr(LJ, 'GYOKER'):   # a régi kódon nincs: ott a `general.main` tiltása buktat
            self.cserel(LJ, 'GYOKER', self.gy)
        self.cserel(LG, 'ROOT', self.gy)
        self.cserel(LG, '_tanulmany_szoveg_cache', {})
        self.cserel(general, 'main', tilos)
        self.cserel(LJ, 'kapu', lambda *a: ((0, 0), []))
        self.hivasok = []
        self.gk27 = False
        self.kod = 0
        self.cserel(GN, 'lexikon_general', self.hamis)

    def ir(self, rel, adat):
        ut = os.path.join(self.gy, *rel.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'wb') as f:
            f.write(adat)

    def olvas(self, gyoker, rel):
        with open(os.path.join(gyoker, *rel.split('/')), 'rb') as f:
            return f.read()

    def hamis(self, azon, kimenet, datum, gyoker):
        forras = self.olvas(gyoker, FORRAS)
        jegyzek = self.olvas(gyoker, GN.JEGYZEK)
        munka = b'--mod munka' in jegyzek
        self.hivasok.append((azon, datum, gyoker, forras, munka))
        if self.kod:
            return self.kod, 'BUKÁS: valami'
        if self.gk27 and not munka and b'\xc3\xbaj' in forras:
            return 1, '  BUKÁS (%s): Kolofon (kiadás mód, GK-27): új nézés kell' % azon
        ut = os.path.join(kimenet, *LAP.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'wb') as f:
            f.write(forras.replace(b'\r\n', b'\n'))
        return 0, ''

    def futtat(self, forras=FORRAS):
        csere = os.path.join(self.ki, 'csere.tsv')
        with io.open(csere, 'w', encoding='utf-8', newline='\n') as f:
            f.write('forras\tregi\tuj\n%s\tA régi mondat.\tAz új mondat.\n' % forras)
        self.cserel(sys, 'argv', ['x', '--id', ID, '--csere', csere, '--kimenet', os.path.join(self.ki, 'p')])
        ki = io.StringIO()
        with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(ki):
            kod = LJ.main()
        return kod, ki.getvalue()

    def test_tukor_kapja_az_uj_szoveget_a_repo_valtozatlan(self):
        elotte = self.olvas(self.gy, FORRAS)
        kod, ki = self.futtat()
        self.assertEqual(kod, 0, ki)
        self.assertEqual([(h[0], h[1]) for h in self.hivasok], [(ID, '2026-01-02')] * 2)
        alap, uj = self.hivasok
        self.assertEqual(alap[2], self.gy)
        self.assertNotEqual(uj[2], self.gy)
        self.assertEqual(uj[3], elotte.replace('A régi mondat.'.encode('utf-8'), 'Az új mondat.'.encode('utf-8')))
        self.assertEqual(self.olvas(self.gy, FORRAS), elotte)
        self.assertFalse(os.path.exists(uj[2]), 'a tükör megmaradt')
        self.assertIn('2 megváltozott lapsor', ki)

    def test_gk27_utan_munka_modu_par_es_kimondva(self):
        self.gk27 = True
        kod, ki = self.futtat()
        self.assertEqual(kod, 0, ki)
        self.assertIn('MUNKA módban', ki)
        self.assertEqual([h[4] for h in self.hivasok], [False, False, True, True])
        self.assertNotIn('új'.encode('utf-8'), self.hivasok[2][3])   # a munka módú alap csere nélkül
        self.assertIn('új'.encode('utf-8'), self.hivasok[3][3])
        self.assertIn(b'{mod}', self.olvas(self.gy, GN.JEGYZEK))

    def test_generator_hibakod_2(self):
        self.kod = 1
        kod, ki = self.futtat()
        self.assertEqual(kod, 2)
        self.assertIn('hibával állt le', ki)

    def test_repon_kivuli_forras_elutasitva(self):
        kod, ki = self.futtat('../kint.md')
        self.assertEqual(kod, 2)
        self.assertEqual(self.hivasok, [])


class Glossza(Alap):
    def test_atallt_motivum_a_lapgen_keresest_naplozza(self):
        def futtat(gyoker, azon, kimenet, mod):
            self.assertEqual((azon, mod), (ID, 'munka'))
            f = ubs.Forditasok(None, {('Thayer', 'G0026', 'G26', 'sz1', 'forditas_hu'): ('van', '')})
            self.assertIsNone(f.forditas('UBS_DBH', 'H2398', '1', '—', 'glosszak_hu', None))
            f.nyers('Thayer', 'G0026', 'G0026', 'sz1', 'forditas_hu')   # az első próba üres, a második talál
            f.nyers('Thayer', 'G0026', 'G26', 'sz1', 'forditas_hu')
            return 0

        self.cserel(lapgen_fo, 'futtat', futtat)
        self.cserel(general, 'main', tilos)
        self.cserel(gepsor, 'Sor', lambda *a, **k: contextlib.nullcontext())
        eredeti = ubs.Forditasok.forditas
        hivasok = GL.lista_keszit(ID, self.tmp())
        self.assertIs(ubs.Forditasok.forditas, eredeti)
        hianyzo = [k for k, (van, _j) in hivasok.items() if not van]
        self.assertEqual(hianyzo, [('UBS_DBH', 'H2398', '1', '—', 'glosszak_hu')])
        self.assertEqual(GL.latszo_hianyok(hivasok, 'szöveg')[0], hianyzo)


class RegiGeneratorIr(Alap):
    def setUp(self):
        self.cserel(LG, 'res_forras_teljesen_hianyzik_e', lambda i: i != ID)
        self.cserel(LG, 'render_lexikon_egy_id', tilos)

    def run_(self, azon, idk, cel='lexikon_regi'):
        args = types.SimpleNamespace(ir=True, ellenoriz=False, id=azon, cel=cel, kimenet=self.tmp())
        ki = io.StringIO()
        with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(ki):
            kod = LG.run(args, [{'id': i} for i in idk], [{'id': i} for i in idk], [], set())
        return kod, ki.getvalue()

    def test_megnevezett_atallt_megall(self):
        kod, ki = self.run_(ID, [ID])
        self.assertNotEqual(kod, 0)
        self.assertIn('nem írhatja felül', ki)

    def test_mind_kihagyja_es_folytat(self):
        for azon, cel in ((None, 'lexikon_regi'), (ID, 'mind')):
            kod, ki = self.run_(azon, [ID, 'ZZZ-001'], cel)
            self.assertEqual(kod, 0, ki)
            self.assertIn('%s: KIHAGYVA -- átállt' % ID, ki)
            self.assertIn('ZZZ-001: KIHAGYVA -- nincs egyetlen', ki)


class Uzenet(unittest.TestCase):
    def test_id_nelkul_nem_a_regi_celhoz_kuld(self):
        ki = io.StringIO()
        self.assertEqual(lapgen_fo.futtat(ROOT, None, None, ki=ki), 2)
        self.assertNotIn('lexikon_regi', ki.getvalue())
        self.assertIn('generalt_nezetek.py', ki.getvalue())


class KetUt(Alap):
    def test_atallt_lap_a_belepesi_ponton_egy_generalassal(self):
        commitolt = subprocess.run(['git', 'show', 'HEAD:' + LAP], cwd=ROOT, capture_output=True, check=True).stdout
        hivasok = []

        def hamis(azon, kimenet, datum, gyoker):
            hivasok.append(azon)
            ut = os.path.join(kimenet, *LAP.split('/'))
            os.makedirs(os.path.dirname(ut), exist_ok=True)
            with open(ut, 'wb') as f:
                f.write(commitolt)
            return 0, ''

        valodi = subprocess.run

        def csak_git(tagok, *a, **k):
            return valodi(tagok, *a, **k) if tagok[0] == 'git' else tilos(tagok)

        self.cserel(GN, 'lexikon_general', hamis)
        self.cserel(subprocess, 'run', csak_git)
        _datum, sorok = KM.meres(ID)
        self.assertEqual(hivasok, [ID])
        self.assertEqual(sorok, [('nulláról == commitolt', None)])


if __name__ == '__main__':
    unittest.main()
