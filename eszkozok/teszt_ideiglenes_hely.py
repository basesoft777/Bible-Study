#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_ideiglenes_hely.py -- az `ideiglenes_hely.py` és a `push_elott.py` ideiglenes könyvtárainak tesztje (F241). A szabad hely, a
mappaméret, az óra és a folyamatlista injektált; a valódi lemezt nem tölti, a valódi `~/.pardes/tmp`-hez nem nyúl.

Futtatás: python eszkozok/teszt_ideiglenes_hely.py
"""

import glob
import inspect
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ideiglenes_hely as IH  # noqa: E402
import push_elott as PE  # noqa: E402
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'azonossag'))
import allapot  # noqa: E402

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))

REGEN = 13 * 3600


class Alap(unittest.TestCase):
    def setUp(self):
        self.gy = tempfile.mkdtemp(prefix='ideiglenes_hely_teszt_')
        self.addCleanup(shutil.rmtree, self.gy, ignore_errors=True)
        self.mappa = os.path.join(self.gy, 'kis')
        self.vissza = os.path.join(self.gy, 'nagy')
        os.makedirs(self.mappa)
        self.sorok = []

    def elem(self, nev, kor=0, fajl='a.txt', gyoker=None):
        d = os.path.join(gyoker or self.mappa, nev)
        os.makedirs(d)
        ut = os.path.join(d, fajl)
        with open(ut, 'w', encoding='utf-8') as f:
            f.write('x' * 10)
        t = time.time() - kor
        os.utime(ut, (t, t))
        os.utime(d, (t, t))
        return d

    def hely(self, szabad, meret, windows=True):
        return IH.kis_hely(self.mappa, self.vissza, lambda m: szabad, lambda: meret, windows, self.sorok.append)


class HelyTeszt(Alap):
    def test_hatarok(self):
        self.assertEqual(self.hely(8 * IH.GB, 4 * IH.GB), self.mappa)
        self.assertEqual(self.sorok, [])

    def test_keves_szabad_hely(self):
        self.assertEqual(self.hely(8 * IH.GB - 1, 0), self.vissza)
        self.assertEqual(len(self.sorok), 1)
        self.assertIn('szabad helye', self.sorok[0])
        self.assertTrue(os.path.isdir(self.vissza))

    def test_nagy_mappa(self):
        self.assertEqual(self.hely(20 * IH.GB, 4 * IH.GB + 1), self.vissza)
        self.assertEqual(len(self.sorok), 1)
        self.assertIn('mappák mérete', self.sorok[0])

    def test_nem_windows_alapertelmezes(self):
        self.assertIsNone(self.hely(0, 99 * IH.GB, windows=False))
        self.assertEqual(self.sorok, [])

    def test_visszaeses_sem_irhato(self):
        with open(self.vissza, 'w', encoding='utf-8') as f:
            f.write('nem könyvtár')
        self.assertIsNone(self.hely(0, 0))
        self.assertEqual(len(self.sorok), 1)
        self.assertIn('FIGYELEM!!!', self.sorok[0])
        self.assertIn(tempfile.gettempdir(), self.sorok[0])

    def test_visszaesesnel_a_claude_tmp_nem_valt(self):
        self.hely(0, 0)
        self.assertIn('CLAUDE_CODE_TMPDIR nem', self.sorok[0])
        self.assertIn('Csak a kapu könyvtára megy át a D:-re', IH.__doc__)

    @unittest.skipUnless(os.name == 'nt', 'a USERPROFILE csak Windowson számít')
    def test_relativ_felhasznaloi_konyvtarnal_megall(self):
        kod = 'import ideiglenes_hely as I; print(I.KIS_MAPPA)'
        for valtozas in ({'USERPROFILE': ''}, {'USERPROFILE': None}, {'USERPROFILE': 'relativ'}, {'USERPROFILE': 'C:relativ'}):
            env = {k: v for k, v in os.environ.items() if k.upper() not in ('USERPROFILE', 'HOMEPATH', 'HOMEDRIVE')}
            env.update({k: v for k, v in valtozas.items() if v is not None}, PYTHONIOENCODING='utf-8', PYTHONPATH=os.path.dirname(IH.__file__))
            r = subprocess.run([sys.executable, '-c', kod], cwd=self.gy, env=env, capture_output=True, encoding='utf-8')
            self.assertNotEqual(r.returncode, 0, valtozas)
            self.assertIn('USERPROFILE', r.stderr)
            self.assertEqual(r.stdout, '')

    def test_meret_gyorsitotar(self):
        self.elem('tmp1')
        self.assertEqual(IH.felmer_tarazva(self.mappa, most=1000), {'tmp1': 10})
        self.elem('tmp2')
        self.assertEqual(IH.felmer_tarazva(self.mappa, most=1000 + IH.GYORSITOTAR_MP - 1), {'tmp1': 10})
        self.assertEqual(IH.felmer_tarazva(self.mappa, most=1000 + IH.GYORSITOTAR_MP), {'tmp1': 10, 'tmp2': 10})


class NagyElemTeszt(Alap):
    def test_nagy_elem(self):
        self.assertEqual(IH.nagy_elemek({'a': IH.NAGY_ELEM, 'b': IH.NAGY_ELEM + 1, 'c': 2 * IH.GB}),
                         [('c', 2 * IH.GB), ('b', IH.NAGY_ELEM + 1)])

    @unittest.skipUnless(os.name == 'nt', 'csak Windowson')
    def test_push_elott_sajat_es_mas(self):
        sajat = self.elem('push_elott_1_abcdefgh')
        self.elem('tmpklon')
        with mock.patch.object(IH, 'NAGY_ELEM', 5), mock.patch.object(IH.nagy_elemek, '__defaults__', (5,)):
            s, m = PE.nagy_ideiglenes(sajat, [self.mappa])
        self.assertEqual((len(s), len(m)), (1, 1))
        self.assertIn('push_elott_1_abcdefgh', s[0])
        self.assertIn('tmpklon', m[0])
        self.assertEqual(PE.nagy_ideiglenes(sajat, [self.mappa]), ([], []))


def _hivatkozas(cel, ut):
    if os.name == 'nt':
        subprocess.run(['cmd', '/c', 'mklink', '/J', ut, cel], check=True, capture_output=True)
    else:
        os.symlink(cel, ut)


class NemSajatElemTeszt(Alap):
    """Név és kor alapján semmi nem törlődik (a régi takarító ezeket törölte). Csak a közös paraméterekkel hív."""

    def takarit(self):
        return IH.takarit(self.mappa, windows=True, kiir=self.sorok.append)

    def test_elo_git_bash_munkakonyvtara(self):
        bash = next((b for b in (r'C:\Program Files\Git\bin\bash.exe', '/bin/bash') if os.path.exists(b)), None)
        if not bash:
            self.skipTest('nincs bash')
        d = self.elem('tmp74a69cdd15', REGEN)
        # a könyvtár csak a stdin-en megy át: a parancssorban nem áll, ezért folyamatlistából sem látszik, hogy használatban van
        p = subprocess.Popen([bash], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        p.stdin.write(("cd '%s'; echo kesz\n" % d.replace('\\', '/')).encode('utf-8'))
        p.stdin.flush()
        try:
            self.assertEqual(p.stdout.readline().strip(), b'kesz')
            self.assertEqual(self.takarit(), [])
        finally:
            ki = p.communicate(b'ls\n', timeout=30)[0]
        self.assertEqual(ki.strip(), b'a.txt')

    def test_mas_eleme(self):
        for nev in ('tmp.AbC123', 'tmp_jegyzeteim', 'push_elott_77_abcdefgh', 'claude/proj/aaaaaaaa-1111-2222-3333-444444444444'):
            self.elem(nev, REGEN)
        fajl = os.path.join(self.mappa, 'tmp_fontos.md')
        with open(fajl, 'w', encoding='utf-8') as f:
            f.write('x')
        os.utime(fajl, (time.time() - REGEN,) * 2)
        self.assertEqual(self.takarit(), [])
        self.assertEqual(sorted(os.listdir(self.mappa)), ['claude', 'push_elott_77_abcdefgh', 'tmp.AbC123', 'tmp_fontos.md', 'tmp_jegyzeteim'])
        self.assertEqual(len(self.sorok), 1)
        self.assertIn('5 régi elem, a kapu nem törli', self.sorok[0])

    def test_friss_masolat_regi_idobelyeggel(self):
        eredeti = self.elem('eredeti', REGEN, gyoker=self.gy)
        shutil.copytree(eredeti, os.path.join(self.mappa, 'tmpmasolat'))
        self.assertEqual(self.takarit(), [])
        self.assertTrue(os.path.isfile(os.path.join(self.mappa, 'tmpmasolat', 'a.txt')))

    def test_nem_listazhato_mappa(self):
        def tilt(ut):
            raise PermissionError(13, 'tiltva', ut)
        with mock.patch.object(IH.os, 'listdir', tilt):
            self.assertEqual(self.takarit(), [])
            hely = IH.kis_hely(self.mappa, self.vissza, lambda m: 20 * IH.GB, lambda: IH.felmer(self.mappa), True, self.sorok.append)
        self.assertEqual(hely, self.vissza)
        self.assertEqual(len(self.sorok), 2)
        self.assertTrue(all(s.startswith('FIGYELEM') for s in self.sorok))


class SajatKonyvtarTeszt(Alap):
    """A jelölt saját könyvtár: megszakadt futás maradéka csak újraindítás után, halott piddel törlődik."""

    def setUp(self):
        super().setUp()
        self.d = IH.sajat_konyvtar(self.mappa)
        with open(os.path.join(self.d, 'a.txt'), 'w', encoding='utf-8') as f:
            f.write('x')
        self.kesobb = time.time() + 2 * 3600

    def takarit(self, halott=True, indulas=None, **kw):
        return IH.takarit(self.mappa, halott_fn=lambda p: halott, indulas=self.kesobb if indulas is None else indulas, windows=True,
                          kiir=self.sorok.append, **kw)

    def jelolo_ir(self, **valtozas):
        ut = os.path.join(self.d, IH.JELOLO)
        with open(ut, encoding='utf-8') as f:
            d = json.load(f)
        d.update(valtozas)
        with open(ut, 'w', encoding='utf-8') as f:
            json.dump(d, f)

    def marad(self, **kw):
        self.assertEqual(self.takarit(**kw), [])
        self.assertTrue(os.path.isfile(os.path.join(self.d, 'a.txt')))

    def test_ujrainditas_utan_torlodik(self):
        self.assertEqual(self.takarit(szaraz=True), [os.path.basename(self.d)])
        self.assertTrue(os.path.isdir(self.d))
        self.assertEqual(self.takarit(), [os.path.basename(self.d)])
        self.assertEqual(os.listdir(self.mappa), [])
        self.assertIn('1 megszakadt kapufutás könyvtára törölve', self.sorok[-1])

    def test_ujrainditas_nelkul_vagy_elo_piddel_marad(self):
        self.marad(indulas=time.time() - 60)
        self.marad(indulas=time.time() + 1800)   # a tartalékon belül
        self.marad(halott=False)

    def test_kulonbozo_kezdetu_azonos_pid_marad(self):   # újrahasznosult pid: él, tehát nem dönthető el
        if os.name != 'nt':
            self.skipTest('Windows')
        self.jelolo_ir(pid=os.getpid())
        self.assertEqual(IH.takarit(self.mappa, indulas=self.kesobb, windows=True, kiir=self.sorok.append), [])

    def test_hibas_jelolo_marad(self):
        for v in ({'azonosito': 'mas'}, {'azonosito': None}, {'gep': 'mas-gep-' + socket.gethostname()}, {'gep': None}):
            eredeti = IH.jelolo(self.d)
            self.jelolo_ir(**v)
            self.marad()
            self.jelolo_ir(**eredeti)
        for v in ({'pid': 0}, {'pid': '7'}, {'pid': True}, {'pid': 2 ** 40 + 7}, {'kezdet': None}, {'kezdet': 0}, {'kezdet': -1},
                  {'kezdet': float('nan')}, {'kezdet': float('inf')}, {'kezdet': float('-inf')}, {'kezdet': time.time() + 60}):
            eredeti = IH.jelolo(self.d)
            self.jelolo_ir(**v)
            self.assertIsNone(IH.jelolo(self.d), v)
            self.marad()
            self.jelolo_ir(**eredeti)
        for tartalom in ('{', '[]', '', '[' * 200000):
            with open(os.path.join(self.d, IH.JELOLO), 'w', encoding='utf-8') as f:
                f.write(tartalom)
            self.marad()
        os.remove(os.path.join(self.d, IH.JELOLO))
        self.marad()
        with self.assertRaises(ValueError):
            IH.torol_sajat(self.d)

    def test_masolat_es_atnevezett_marad(self):
        shutil.copytree(self.d, os.path.join(self.mappa, 'pardes_kapu_masolat'))
        self.assertEqual(self.takarit(), [os.path.basename(self.d)])
        self.assertEqual(os.listdir(self.mappa), ['pardes_kapu_masolat'])

    def test_hivatkozast_nem_kovet(self):
        cel = self.elem('cel', gyoker=self.gy)
        os.makedirs(os.path.join(self.d, 'al'))
        _hivatkozas(cel, os.path.join(self.d, 'link'))
        _hivatkozas(cel, os.path.join(self.d, 'al', 'link'))
        kint = IH.sajat_konyvtar(self.gy)
        _hivatkozas(kint, os.path.join(self.mappa, os.path.basename(kint)))   # érvényes jelölő, de hivatkozáson át
        self.assertEqual(self.takarit(), [os.path.basename(self.d)])
        self.assertEqual(os.listdir(cel), ['a.txt'])
        self.assertEqual(os.listdir(kint), [IH.JELOLO])
        self.assertEqual(os.listdir(self.mappa), [os.path.basename(kint)])
        self.assertEqual(IH.elem_adat(os.path.join(self.mappa, os.path.basename(kint)))[0], 0)

    def test_csak_olvashato_fajl(self):
        os.makedirs(os.path.join(self.d, 'al'))
        for ut in ('b.txt', os.path.join('al', 'c.txt')):
            with open(os.path.join(self.d, ut), 'w', encoding='utf-8') as f:
                f.write('x')
            os.chmod(os.path.join(self.d, ut), 0o444)
        IH.torol_sajat(self.d)
        self.assertEqual(os.listdir(self.mappa), [])

    @unittest.skipUnless(os.name == 'nt', 'a nyitott fájl csak Windowson véd')
    def test_felbemaradt_torles_felismerheto_marad(self):
        with open(os.path.join(self.d, 'a.txt'), encoding='utf-8'):
            for nev in ('b.txt', '0.txt'):
                with open(os.path.join(self.d, nev), 'w', encoding='utf-8') as g:
                    g.write('x')
            self.elem('al', gyoker=self.d)
            self.assertEqual(self.takarit(), [])
            self.assertIn('nem törölhető teljesen', self.sorok[-1])
            self.assertEqual(sorted(os.listdir(self.d)), [IH.JELOLO, 'a.txt'])   # a zárolt fájl a többit nem tartja vissza
        self.assertEqual(self.takarit(), [os.path.basename(self.d)])

    def test_sikertelen_rmdir_utan_a_jelolo_megmarad(self):
        eredeti = IH.jelolo(self.d)
        with mock.patch.object(IH.os, 'rmdir', side_effect=PermissionError(13, 'használatban')):
            with self.assertRaises(OSError):
                IH.torol_sajat(self.d)
        self.assertEqual(os.listdir(self.d), [IH.JELOLO])
        self.assertEqual(IH.jelolo(self.d), eredeti)
        IH.torol_sajat(self.d)
        self.assertFalse(os.path.exists(self.d))

    @unittest.skipIf(os.name == 'nt' or getattr(os, 'geteuid', lambda: 0)() == 0, 'nem olvasható könyvtár: csak nem-root Linuxon')
    def test_linuxon_nem_olvashato_konyvtar_nem_typeerror(self):
        al = self.elem('al', gyoker=self.d)
        os.chmod(al, 0)   # a shutil.rmtree itt az os.open-t adja a hibakezelőnek
        try:
            with self.assertRaises(OSError):
                IH.torol_sajat(self.d)
        finally:
            os.chmod(al, 0o700)
        self.assertIsNotNone(IH.jelolo(self.d))

    def test_egyik_hely_sem_irhato_ertheto_megallas(self):
        fajl = os.path.join(self.gy, 'fajl')
        with open(fajl, 'w', encoding='utf-8') as f:
            f.write('x')
        with self.assertRaises(SystemExit) as h:
            IH.sajat_konyvtar(fajl, os.path.join(fajl, 'al'), self.sorok.append)
        self.assertIn('HIBA ideiglenes hely: egyik hely sem írható', str(h.exception))

    @unittest.skipUnless(os.name == 'nt', 'Windows-folyamat')
    def test_biztosan_halott_es_gep_indulasa(self):
        p = subprocess.Popen([sys.executable, '-c', 'input()'], stdin=subprocess.PIPE)
        try:
            self.assertFalse(IH.biztosan_halott(p.pid))
        finally:
            p.communicate(b'\n')
        self.assertTrue(IH.biztosan_halott(p.pid))
        self.assertFalse(IH.biztosan_halott(4))   # a System folyamat
        self.assertLess(IH.gep_indulasa(), time.time())

    @unittest.skipUnless(os.name == 'nt', 'a visszaesés csak Windowson van')
    def test_nem_irhato_hely_visszaesik(self):
        fajl = os.path.join(self.gy, 'fajl')
        with open(fajl, 'w', encoding='utf-8') as f:
            f.write('x')
        d = IH.sajat_konyvtar(fajl, self.vissza, self.sorok.append)
        self.assertEqual(os.path.dirname(d), self.vissza)
        self.assertIsNotNone(IH.jelolo(d))
        self.assertIn('nem írható', self.sorok[0])


class PushElottTeszt(Alap):
    def test_ideiglenes_konyvtar_jelolt(self):
        with mock.patch.object(IH, 'kis_hely', lambda: self.mappa):
            d = PE.ideiglenes_konyvtar()
        self.assertEqual(os.path.dirname(d), self.mappa)
        self.assertEqual(IH.jelolo(d)['pid'], os.getpid())

    def test_nagy_elem_a_zold_jegyzes_elott(self):
        forras = inspect.getsource(PE._kapu_futas)
        self.assertLess(forras.index('nagy_ellenorzes('), forras.index('zold_jegyez('))

    @unittest.skipUnless(os.name == 'nt', 'csak Windowson')
    def test_sajat_nagy_elem_nem_kap_zold_jegyzest(self):
        fut, sajat = PE.Futas(), self.elem('sajat')
        eredmeny, zold = {'A': True, 'B': True}, {'A': 'regi', 'C': 'regi'}
        with mock.patch.object(PE, 'nagy_ideiglenes', lambda t, m=None: (['nagy'], ['mas'])):
            PE.nagy_ellenorzes(fut, eredmeny, sajat)
        PE.zold_jegyez(zold, eredmeny, 'uj', (0, 'uj', ''))
        self.assertEqual(zold, {'C': 'regi'})   # a --reszleges az A-t és a B-t újra futtatja
        self.assertEqual(fut.hibas, [('ideiglenes hely', 1)])

    def test_nagy_elem_adossaga_a_reszlegest_is_teljesse_teszi(self):
        ut = os.path.join(self.gy, 'zold.json')
        PE.zold_ment(ut, {PE.NAGY_KULCS: 'a' * 40})
        zold = PE.zold_beolvas(ut)
        nem_erinto = lambda honnan, fej: [('M', 'naplok/x.md')]
        futo, indokok = PE.lepesek_futtatasa(zold, 'fej', nem_erinto, alap='alap')
        self.assertNotIn(PE.L_GYOKEROK, futo)   # a diff nem érinti: adósság nélkül kimaradna
        futo, indokok = PE.nagy_adossag(zold, futo, indokok)
        self.assertEqual((futo, set(indokok)), (set(PE.LEPES_AZON), set(PE.LEPES_AZON)))
        self.assertEqual(PE.nagy_adossag({}, {'x'}, {'x': 'ok'}), ({'x'}, {'x': 'ok'}))

    @unittest.skipUnless(os.name == 'nt', 'csak Windowson')
    def test_torolt_temp_nem_kivetel(self):
        self.assertEqual(PE.nagy_ideiglenes(os.path.join(self.mappa, 'nincs'), [self.mappa]), ([], []))

    def test_generalt_fajlok_megszakadt_futasnal_is_visszaallnak(self):
        import generalt_nezetek

        def megszakad(args):
            PE.GENERALT_KEP = 'kep'
            raise FileNotFoundError('a TEMP törölve')
        with mock.patch.object(PE, '_kapu_futas', megszakad), mock.patch.object(generalt_nezetek, 'visszaallit') as v:
            with self.assertRaises(FileNotFoundError):
                PE.kapu(None)
        v.assert_called_once_with('kep', PE.ROOT)

    @unittest.skipUnless(os.name == 'nt', 'csak Windowson')
    def test_nem_listazhato_mappa_nem_allitja_le_a_kaput(self):
        with mock.patch.object(IH, 'felmer_tarazva', side_effect=PermissionError(13, 'tiltva')):
            self.assertEqual(PE.nagy_ideiglenes(os.path.join(self.gy, 'x'), [self.mappa]), ([], []))


def git_repo(mappa):
    """Egy commitos repó a `mappa`-ban: a git-objektumok csak olvashatók (Windowson ezen akadt el az `ignore_errors`)."""
    os.makedirs(mappa, exist_ok=True)
    with open(os.path.join(mappa, 'a.txt'), 'w', encoding='utf-8') as f:
        f.write('x')
    for args in (['init', '-q'], ['add', 'a.txt'], ['-c', 'user.name=x', '-c', 'user.email=x@example.invalid', 'commit', '-q', '-m', 'a']):
        subprocess.run(['git'] + args, cwd=mappa, check=True, capture_output=True)


class TorolFaTeszt(Alap):
    def test_git_repo_teljesen_torlodik(self):
        r = os.path.join(self.gy, 'repo')
        git_repo(r)
        self.assertEqual(IH.torol_fa(r), [])
        self.assertFalse(os.path.exists(r))

    def test_teszt_hely_a_blokk_vegen_urul(self):
        regi = tempfile.tempdir
        with IH.teszt_hely() as hely:
            git_repo(tempfile.mkdtemp())
            self.assertEqual(os.path.dirname(tempfile.mkdtemp()), hely)
        self.assertFalse(os.path.exists(hely))
        self.assertEqual(tempfile.tempdir, regi)

    def test_hianyzo_ut_nem_hiba(self):
        self.assertEqual(IH.torol_fa(os.path.join(self.gy, 'nincs')), [])


class GyorsitotarTeszt(Alap):
    """Az `azonossag/allapot.py` `takarit`: a `<temp>/azonossag_<sha>` mappák nem gyűlhetnek."""

    MOST = 2000000000.0

    def tar(self, jel, kor, kesz=None):
        sha = jel * 40
        d = os.path.join(self.mappa, 'azonossag_%s' % sha)
        os.makedirs(d)
        if kesz is not False:
            k = os.path.join(d, allapot.KESZ_JEL)
            with open(k, 'w', encoding='utf-8') as f:
                f.write((kesz or sha) + '\n')
            os.utime(k, (self.MOST - kor, self.MOST - kor))
        return d

    def takarit(self, megtartando):
        return allapot.takarit(megtartando, temp=self.mappa, most=self.MOST)

    def test_csak_a_legutobbiak_maradnak(self):
        uj = self.tar('a', 0)
        elozo = self.tar('b', allapot.TURELMI_MP + 10)
        regi = [self.tar(j, allapot.TURELMI_MP + 100 + i) for i, j in enumerate('cde')]
        self.assertEqual(sorted(self.takarit(uj)), sorted(regi))
        self.assertEqual(sorted(os.listdir(self.mappa)), sorted(os.path.basename(x) for x in (uj, elozo)))

    def test_turelmi_idon_belul_nem_torol(self):
        d = [self.tar(j, 60 + i) for i, j in enumerate('abcd')]
        self.assertEqual(self.takarit(d[0]), [])

    def test_a_kert_mappa_regen_is_marad(self):
        regi = self.tar('a', 10 ** 7)
        self.tar('b', 0)
        self.tar('c', 1)
        self.takarit(regi)
        self.assertTrue(os.path.isdir(regi))

    def test_idegen_es_kesz_jel_nelkuli_marad(self):
        marad = [self.tar('a', 10 ** 7, kesz=False), self.tar('b', 10 ** 7, kesz='mas')]
        for nev in ('azonossag_kezi', 'azonossag_bont_x', 'egyeb'):
            d = os.path.join(self.mappa, nev)
            os.makedirs(d)
            marad.append(d)
        self.assertEqual(self.takarit(self.tar('c', 0)), [])
        self.assertTrue(all(os.path.isdir(d) for d in marad))

    def test_felbemaradt_torles_folytatodik(self):
        d = os.path.join(self.mappa, 'azonossag_torlendo_x')
        git_repo(d)
        self.takarit(self.tar('a', 0))
        self.assertFalse(os.path.exists(d))


class MaradekKapu(Alap):
    """A tesztek és a próbaüzemek nem hagyhatnak mappát az ideiglenes helyen."""

    def test_kapitany_proba_nem_hagy_mappat(self):
        env = dict(os.environ, TMP=self.mappa, TEMP=self.mappa, TMPDIR=self.mappa)
        subprocess.run([sys.executable, os.path.join(ESZKOZOK, 'kapitany_olvasas_figyelo.py'), '--proba',
                        'Orkesztrátor · próba', '33000'], env=env, check=True, capture_output=True)
        self.assertEqual(os.listdir(self.mappa), [])

    def forras(self, ut):
        with open(ut, encoding='utf-8') as f:
            return f.read()

    def test_git_repot_epito_teszt_nem_torol_ignore_errors_szal(self):
        """A `shutil.rmtree(..., ignore_errors=True)` Windowson otthagyja a git-repót: `ideiglenes_hely.torol_fa` kell."""
        rossz = re.compile(r'rmtree\b[^\n]*(ignore_errors=True|, True\))')
        hibak = []
        for ut in glob.glob(os.path.join(ESZKOZOK, '**', '*.py'), recursive=True):
            if os.sep + 'olvaso_szerver' + os.sep in ut:   # a tesztjei WSL-ben (Linuxon) futnak: ott nincs ilyen maradék
                continue
            if not os.path.basename(ut).startswith(('teszt_', 'test_')) or os.path.abspath(ut) == os.path.abspath(__file__):
                continue
            s = self.forras(ut)
            if re.search(r'''['"]init['"]|git init''', s):
                hibak += ['%s:%d' % (os.path.relpath(ut, ESZKOZOK), i) for i, sor in enumerate(s.split('\n'), 1) if rossz.search(sor)]
        self.assertEqual(hibak, [])

    def test_mkdtemp_es_takaritas_nelkuli_teszt_nincs(self):
        takarit = re.compile(r'rmtree|torol_fa|torol_sajat|TemporaryDirectory|teszt_hely')
        hibak = []
        for ut in glob.glob(os.path.join(ESZKOZOK, '**', '*.py'), recursive=True):
            if os.path.basename(ut).startswith(('teszt_', 'test_')):
                s = self.forras(ut)
                if 'mkdtemp(' in s and not takarit.search(s):
                    hibak.append(os.path.relpath(ut, ESZKOZOK))
        self.assertEqual(hibak, [], 'takarítás nélküli mkdtemp: `with ideiglenes_hely.teszt_hely():` vagy TemporaryDirectory kell')

    def test_olvaso_tesztek_nem_hasznalnak_mkdtempet_a_pilot_kimenethez(self):
        for nev, elotag in (('olvaso_szerver/teszt_olvaso_szerver.py', 'pilot_d2_'),
                            ('olvaso_pilot/teszt_olvaso_pilot.py', 'olvaso_pilot_teszt_')):
            s = self.forras(os.path.join(ESZKOZOK, *nev.split('/')))
            self.assertNotIn("mkdtemp(prefix='%s')" % elotag, s, nev)
            self.assertIn("TemporaryDirectory(prefix='%s')" % elotag, s, nev)


if __name__ == '__main__':
    unittest.main()
