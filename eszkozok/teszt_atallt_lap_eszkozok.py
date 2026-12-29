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
        self.git('init', '-q')
        self.git('add', GN.JEGYZEK)
        if hasattr(LJ, 'GYOKER'):   # a régi kódon nincs: ott a `general.main` tiltása buktat
            self.cserel(LJ, 'GYOKER', self.gy)
        self.cserel(LG, 'ROOT', self.gy)
        self.cserel(LG, '_tanulmany_szoveg_cache', {})
        self.cserel(general, 'main', tilos)
        self.cserel(LJ, 'kapu', lambda *a: ((0, 0), []))
        self.hivasok = []
        self.gk27 = False
        self.kod = 0
        self.tukor_hiba = None
        self.tukorben = []
        self.cserel(GN, 'lexikon_general', self.hamis)

    def ir(self, rel, adat):
        ut = os.path.join(self.gy, *rel.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'wb') as f:
            f.write(adat)

    def git(self, *args):
        subprocess.run(('git', '-c', 'core.autocrlf=false', '-c', 'user.name=t', '-c', 'user.email=t@t') + args, cwd=self.gy, check=True)

    def olvas(self, gyoker, rel):
        with open(os.path.join(gyoker, *rel.split('/')), 'rb') as f:
            return f.read()

    def hamis(self, azon, kimenet, datum, gyoker):
        forras = self.olvas(gyoker, FORRAS)
        jegyzek = self.olvas(gyoker, GN.JEGYZEK)
        munka = b'--mod munka' in jegyzek
        self.hivasok.append((azon, datum, gyoker, forras, munka))
        if gyoker != self.gy:
            self.tukorben = sorted(os.path.relpath(os.path.join(g, n), gyoker).replace(os.sep, '/')
                                   for g, _, fk in os.walk(gyoker) for n in fk)
            if self.tukor_hiba and not munka:
                return 1, self.tukor_hiba
        if self.kod:
            return self.kod, 'BUKÁS: valami'
        if self.gk27 and not munka and b'\xc3\xbaj' in forras:
            return 1, '  BUKÁS (%s): Kolofon (kiadás mód, GK-27): új nézés kell' % azon
        ut = os.path.join(kimenet, *LAP.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'wb') as f:
            f.write(forras.replace(b'\r\n', b'\n'))
        return 0, ''

    def futtat(self, forras=FORRAS, jelentes=None, kimenet=None):
        csere = os.path.join(self.ki, 'csere.tsv')
        with io.open(csere, 'w', encoding='utf-8', newline='\n') as f:
            f.write('forras\tregi\tuj\n%s\tA régi mondat.\tAz új mondat.\n' % forras)
        argv = ['x', '--id', ID, '--csere', csere, '--kimenet', kimenet or os.path.join(self.ki, 'p')]
        self.cserel(sys, 'argv', argv + (['--jelentes', jelentes] if jelentes else []))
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


    def elutasitva(self, **kw):
        kod, ki = self.futtat(**kw)
        self.assertEqual(kod, 2, ki)
        self.assertEqual(self.hivasok, [])

    def test_jelentes_a_repoban_elutasitva(self):
        elotte = self.olvas(self.gy, LAP)
        self.elutasitva(jelentes=os.path.join(self.gy, *LAP.split('/')))
        self.assertEqual(self.olvas(self.gy, LAP), elotte)
        self.assertFalse(os.path.exists(os.path.join(self.ki, 'p')))

    def test_git_kozos_konyvtar_elutasitva(self):
        kozos = os.path.join(self.tmp(), 'kozos.git')
        self.git('init', '-q', '--separate-git-dir', kozos)
        self.elutasitva(kimenet=os.path.join(kozos, 'proba'))
        self.elutasitva(jelentes=os.path.join(kozos, 'config'))

    def test_masik_munkafa_elutasitva(self):
        masik = os.path.join(self.tmp(), 'masik')
        self.git('commit', '-q', '-m', 'x')
        self.git('worktree', 'add', '-q', masik)
        self.elutasitva(kimenet=os.path.join(masik, 'proba'))
        self.elutasitva(jelentes=os.path.join(masik, 'j.md'))

    def test_tukor_nem_kovetett_fajlbol_csak_a_bemenet(self):
        self.ir('adat/res_forras.tsv', ('# x\nid\tres\tfejlec\tforras\ttanulmany\n%s\tk\tK\ttanulmany\t'
                                        'tematikus_lezart/kezi.md\n' % ID).encode('utf-8'))
        self.ir(GN.BEMENETI_JEGYZEK, b'id\tutvonal\nB49\tnaplok/KIADAS_<ID>_lektor.md\nB51\tdontesek/uj/*.md ; -\n')
        kell = ['tematikus_lezart/kezi.md', 'naplok/KIADAS_%s_lektor.md' % ID, 'dontesek/uj/a.md', FORRAS,
                'motivumok/%s.md' % ID]
        nem = ['pardes.db.uj', 'naplok/egyeb.md']
        for r in kell[:3] + kell[4:] + nem:
            self.ir(r, b'x')
        kod, ki = self.futtat()
        self.assertEqual(kod, 0, ki)
        self.assertEqual([r for r in kell if r not in self.tukorben], [])
        self.assertEqual([r for r in nem if r in self.tukorben], [])

    def test_gk27_git_hiba_nem_indit_munka_modot(self):
        self.tukor_hiba = '  BUKÁS (%s): GK-27: git log hiba (lap): fatal: rossz' % ID
        kod, ki = self.futtat()
        self.assertEqual(kod, 2, ki)
        self.assertIn('git log hiba', ki)
        self.assertNotIn('MUNKA módban', ki)
        self.assertEqual([h[4] for h in self.hivasok], [False, False])

    def test_generatorhiba_a_tukor_utan_torli_a_tukrot(self):
        self.tukor_hiba = 'BUKÁS: valami'
        kod, ki = self.futtat()
        self.assertEqual(kod, 2, ki)
        self.assertTrue(self.tukorben)
        self.assertFalse(os.path.exists(self.hivasok[-1][2]), 'a tükör megmaradt')

    def test_sikertelen_torles_kiirja_a_tukor_utjat(self):
        valodi = shutil.rmtree

        def zarolt(ut, ignore_errors=False, **kw):
            if 'lapjavit_tukor_' not in ut:
                return valodi(ut, ignore_errors, **kw)
            self.addCleanup(valodi, ut, True)
            if not ignore_errors:
                raise PermissionError('zárolt')

        self.cserel(shutil, 'rmtree', zarolt)
        kod, ki = self.futtat()
        self.assertEqual(kod, 0, ki)
        self.assertIn('nem törlődött', ki)
        self.assertIn(self.hivasok[-1][2], ki)


class GlosszaLista(Alap):
    KULCS = ('Thayer', 'G0026', 'G26', 'sz1', 'forditas_hu')

    def lista(self, allapot):
        def futtat(gyoker, azon, kimenet, mod):
            f = ubs.Forditasok(types.SimpleNamespace(forrasszoveg=lambda *a: a[2]),
                               {self.KULCS: ('van', ''), ('UBS_DBH', 'H2398', '1', '—', 'glosszak_hu'): ('van', allapot)})
            f.nyers(*self.KULCS)
            f.forditas('UBS_DBH', 'H2398', '1', '—', 'glosszak_hu', None)
            with open(os.path.join(kimenet, 'lap.md'), 'w', encoding='utf-8') as lap:
                lap.write('x')
            return 0

        self.cserel(lapgen_fo, 'futtat', futtat)
        self.cserel(general, 'main', tilos)
        self.cserel(gepsor, 'Sor', lambda *a, **k: contextlib.nullcontext())
        self.cserel(GL, 'forras_szoveg', lambda *a, **k: 'source')
        d, ki = self.tmp(), io.StringIO()
        with contextlib.redirect_stdout(ki):
            GL.lista(ID, d)
        with open(os.path.join(d, GL.LISTA_NEV), encoding='utf-8') as f:
            sorok = [s.split('\t') for s in f.read().splitlines()[1:]]
        return ki.getvalue(), sorok

    def test_nulla_hianynal_is_kiirja_a_korlatot(self):
        ki, sorok = self.lista('')
        self.assertEqual(sorok, [])
        self.assertIn('a lapon: 0', ki)
        for nev in ('B18', 'bdb_szakasz_hu', 'B15', 'glosszak_heber_hu', 'B71', 'nave_tema_hu'):
            self.assertIn(nev, ki)

    def test_elavult_nem_kesz_kulon_szamolva_es_listan(self):
        ki, sorok = self.lista('elavult')
        self.assertIn('a lapon: 0; elavult forditas (nem kesz, a listan): 1', ki)
        self.assertEqual([(s[0], s[GL.FEJLEC.index('allapot')]) for s in sorok], [('UBS_DBH', 'elavult')])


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


class GlosszaListaKulcs(Alap):
    def test_a_lista_a_tablaban_allo_kulcsot_adja(self):
        # a Thayer-keresés (gerinc.thayer_fa) előbb a kitöltött, aztán a nullák nélküli entry_id-vel próbál
        def kulcs(strong, entry_id):
            return ('Thayer', strong, entry_id, 'sz1', 'forditas_hu')

        tabla = {kulcs('G0264', 'G264'): ('regi', 'elavult'), kulcs('G0026', 'G26'): ('kesz', '')}

        def futtat(gyoker, azon, kimenet, mod):
            f = ubs.Forditasok(None, tabla)
            for strong, rovid in (('G0264', 'G264'), ('G0026', 'G26'), ('G0012', 'G12')):
                if not f.nyers(*kulcs(strong, strong)):
                    f.nyers(*kulcs(strong, rovid))
            return 0

        self.cserel(lapgen_fo, 'futtat', futtat)
        self.cserel(general, 'main', tilos)
        self.cserel(gepsor, 'Sor', lambda *a, **k: contextlib.nullcontext())
        self.assertEqual(GL.lista_keszit(ID, self.tmp()), {
            kulcs('G0264', 'G264'): (False, GL.ELAVULT),
            kulcs('G0026', 'G26'): (True, None),
            kulcs('G0012', 'G0012'): (False, None)})   # hiányzó: az első próba kulcsa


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
