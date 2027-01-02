#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_helyorzo_atiras.py -- F244: a helyorzo -> vegleges szam tabla, az atiro es az E26 uzenete.
Ideiglenes git-repokban dolgoznak (az eles repot nem erintik).

Futtatas a repo gyokerebol:
    python eszkozok/teszt_helyorzo_atiras.py
"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _ITT)
sys.path.insert(0, os.path.join(_ITT, 'ellenorzes'))

import szamkiosztas as SK  # noqa: E402
import helyorzo_atiras as HA  # noqa: E402
import kozos as K  # noqa: E402
import szabalyok as SZ  # noqa: E402

DONTESEK = ('# DONTESEK\n\n| # | Feladat |\n|---|---|\n| DT1 | regi |\n| DT5 | #5 |\n')
NYITOTT = '# Nyitott\n\n- **N7 -- regi tetel.**\n'
FELADATOK = '# Feladatok\n\n## Dontesnaplo\n\n| # | Dontes |\n|---|---|\n| D3 | regi |\n'
TABLA = (SK.NAPLO_FEJLEC + '\n'
         'DT-F77a\tDT100\t2026-12-01\tgit:aaaaaaaa\n'
         'N-F77a\tN200\t2026-12-01\tgit:aaaaaaaa\n'
         'DT-F0a\tDT101\t2026-12-01\tgit:bbbbbbbb\n'
         'DT-F0a\tDT102\t2026-12-02\tgit:cccccccc\n')


def _git(gy, *args):
    subprocess.check_call(('git', '-c', 'user.email=t@t', '-c', 'user.name=t') + args, cwd=gy,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def _ir(gy, nev, szoveg, mod='ab'):
    ut = os.path.join(gy, *nev.split('/'))
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, mod) as f:
        f.write(szoveg.encode('utf-8'))


def _olvas(gy, nev):
    with open(os.path.join(gy, *nev.split('/')), 'rb') as f:
        return f.read().decode('utf-8')


class _Repo(unittest.TestCase):
    def _repo(self, tabla=TABLA):
        """`main` (alap + tabla) es egy `ag` belole."""
        gy = tempfile.mkdtemp(prefix='ha_teszt_')
        self.addCleanup(shutil.rmtree, gy, True)
        _git(gy, 'init', '-q', '-b', 'main')
        for nev, t in (('DONTESEK.md', DONTESEK), ('NYITOTT_FELADATOK.md', NYITOTT), ('FELADATOK.md', FELADATOK)):
            _ir(gy, nev, t, 'wb')
        if tabla is not None:
            _ir(gy, SK.NAPLO_FAJL, tabla, 'wb')
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '-m', 'alap')
        _git(gy, 'checkout', '-q', '-b', 'ag')
        return gy

    def _agon(self, gy, nev, szoveg):
        _ir(gy, nev, szoveg)
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '-m', 'agon')


class NaploTeszt(unittest.TestCase):
    def test_hozzaad_idempotens_es_fejlec(self):
        gy = tempfile.mkdtemp(prefix='ha_naplo_')
        self.addCleanup(shutil.rmtree, gy, True)
        os.makedirs(os.path.join(gy, 'adat'))
        self.assertEqual(SK.naplo_hozzaad(gy, {'DT-F1a': 'DT10', 'N-F1a': 'N20'}, '2026-12-01'), 2)
        self.assertEqual(SK.naplo_hozzaad(gy, {'DT-F1a': 'DT10'}, '2026-12-02'), 0)
        self.assertEqual(SK.naplo_hozzaad(gy, {'DT-F1a': 'DT11'}, '2026-12-02'), 1)   # ujrahasznalt nev: uj par
        sorok = _olvas(gy, SK.NAPLO_FAJL).splitlines()
        self.assertEqual(sorok[0], SK.NAPLO_FEJLEC)
        self.assertEqual(len(sorok), 4)
        self.assertEqual([x[:2] for x in SK.naplo_sorok(gy)],
                         [('DT-F1a', 'DT10'), ('N-F1a', 'N20'), ('DT-F1a', 'DT11')])

    def test_kiosztas_ir_a_tablaba_es_a_tabla_nem_csereldik(self):
        gy = tempfile.mkdtemp(prefix='ha_kiosztas_')
        self.addCleanup(shutil.rmtree, gy, True)
        _git(gy, 'init', '-q', '-b', 'main')
        _ir(gy, 'DONTESEK.md', '# D\n\n| # | F |\n|---|---|\n| DT5 | x |\n| DT-F9a | uj |\n', 'wb')
        _ir(gy, 'NYITOTT_FELADATOK.md', NYITOTT, 'wb')
        _ir(gy, 'FELADATOK.md', FELADATOK, 'wb')
        _ir(gy, SK.NAPLO_FAJL, SK.NAPLO_FEJLEC + '\nDT-F9a\tDT3\t2026-11-01\tgit:11111111\n', 'wb')
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '-m', 'alap')
        ki = subprocess.run([sys.executable, os.path.join(_ITT, 'szamkiosztas.py'), '--ir', '--gyoker', gy], capture_output=True)
        self.assertEqual(ki.returncode, 0, ki.stderr.decode('utf-8'))
        self.assertIn('DT6', _olvas(gy, 'DONTESEK.md'))
        tabla = [x[:2] for x in SK.naplo_sorok(gy)]
        self.assertEqual(tabla, [('DT-F9a', 'DT3'), ('DT-F9a', 'DT6')])     # a regi sor a helyen maradt

    def test_valodi_repo_tablaja_alakja(self):
        valodi = os.path.join(os.path.dirname(_ITT), SK.NAPLO_FAJL)
        if not os.path.exists(valodi):
            self.skipTest('a tabla nincs a munkafaban')
        sorok = SK.naplo_sorok(os.path.dirname(_ITT))
        self.assertTrue(sorok)
        for h, v, _d, _f in sorok:
            self.assertRegex(h, r'^(DT|N|D)-F\d+[a-z]*$')
            self.assertRegex(v, r'^(DT|N|D)\d+$')


class KihagyDefinicioTeszt(unittest.TestCase):
    def test_kihagy_jelolesu_definicios_sor_nem_kap_szamot(self):
        gy = tempfile.mkdtemp(prefix='ha_kihagy_')
        self.addCleanup(shutil.rmtree, gy, True)
        _ir(gy, 'DONTESEK.md', ('# D\n\n| # | F |\n|---|---|\n| DT5 | x |\n'
                                '| DT-F9a | peldat idez, szamkiosztas-kihagy |\n| DT-F9b | valodi |\n'), 'wb')
        hozz, _figy, _arvak = SK.terv(gy)
        self.assertEqual(hozz, {'DT-F9b': 'DT6'})


class AtiroTeszt(_Repo):
    def _terv(self, gy):
        return HA.terv(gy, 'main', 'HEAD', None)

    def test_egyertelmu_helyorzo_atirodik_csak_a_hozzaadott_soron(self):
        gy = self._repo()
        self._agon(gy, 'naplok/x.md', 'a DT-F77a dontes es N-F77a tetel\n')
        csere, ketertelmu, sorok = self._terv(gy)
        self.assertEqual(csere, {'DT-F77a': 'DT100', 'N-F77a': 'N200'})
        self.assertEqual(ketertelmu, {})
        self.assertEqual(sorok, {'naplok/x.md': ['a DT-F77a dontes es N-F77a tetel']})
        self.assertEqual(HA.atir(gy, csere, sorok, ir=True), {'naplok/x.md': 1})
        self.assertEqual(_olvas(gy, 'naplok/x.md'), 'a DT100 dontes es N200 tetel\n')

    def test_beolvasztas_tsv_nem_irodik_at(self):
        gy = self._repo()
        marad = ('naplok/BEOLVASZTAS/ki23_7j/naplo.tsv', 'naplok/BEOLVASZTAS/bdb_pr/listak/x.tsv')
        cserel = ('naplok/BEOLVASZTAS/bdb_pr/JELENTES.md', 'naplok/masik/x.tsv', 'naplok/BEOLVASZTAS/dontes_terkep.tsv')
        for nev in marad + cserel:
            self._agon(gy, nev, 'DT-F77a\n')
        csere, _k, sorok = HA.terv(gy, 'main', 'HEAD', None)
        self.assertEqual(sorted(sorok), sorted(cserel))
        HA.atir(gy, csere, sorok, ir=True)
        for nev in marad:
            self.assertEqual(_olvas(gy, nev), 'DT-F77a\n', nev)
        for nev in cserel:
            self.assertEqual(_olvas(gy, nev), 'DT100\n', nev)

    def test_ures_oszloppal_bovitett_regi_tsv_sor_nem_irodik_at(self):
        """F205 TV1.1: az ures oszlop a regi sort nem teszi hozzaadotta; a tartalmaban valtozott sor igen."""
        gy = self._repo()
        _ir(gy, 'adat/t.tsv', 'id\tref\nA\tDT-F77a\nB\tregi\n', 'wb')
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '-m', 'main-beli tabla')
        _git(gy, 'branch', '-f', 'main', 'HEAD')
        _ir(gy, 'adat/t.tsv', 'id\tref\ttargy\nA\tDT-F77a\t\nB\tuj DT-F77a\t\n', 'wb')
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '-m', 'oszlop')
        csere, _k, sorok = self._terv(gy)
        self.assertEqual(sorok, {'adat/t.tsv': ['B\tuj DT-F77a\t']})
        HA.atir(gy, csere, sorok, ir=True)
        self.assertEqual(_olvas(gy, 'adat/t.tsv'), 'id\tref\ttargy\nA\tDT-F77a\t\nB\tuj DT100\t\n')

    def test_main_regi_sora_nem_valtozik(self):
        gy = self._repo()
        _ir(gy, 'naplok/regi.md', 'regi sor: DT-F77a\n', 'wb')
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '-m', 'main-beli regi')
        _git(gy, 'branch', '-f', 'main', 'HEAD')
        self._agon(gy, 'naplok/uj.md', 'uj: DT-F77a\n')
        csere, _k, sorok = self._terv(gy)
        self.assertEqual(sorok, {'naplok/uj.md': ['uj: DT-F77a']})
        HA.atir(gy, csere, sorok, ir=True)
        self.assertEqual(_olvas(gy, 'naplok/regi.md'), 'regi sor: DT-F77a\n')

    def test_tobbszor_kiosztott_nev_nem_iródik_at(self):
        gy = self._repo()
        self._agon(gy, 'naplok/x.md', 'DT-F0a hivatkozas\n')
        csere, ketertelmu, sorok = self._terv(gy)
        self.assertEqual(csere, {})
        self.assertEqual(ketertelmu, {'DT-F0a': ['DT101', 'DT102']})

    def test_az_ag_sajat_definicioja_nem_irodik_at(self):
        gy = self._repo()
        self._agon(gy, 'dontesek/uj/sajat.md', '| DT-F77a | az ag uj dontese |\n')
        self._agon(gy, 'naplok/y.md', 'hivatkozas: DT-F77a\n')
        csere, _k, _s = self._terv(gy)
        self.assertEqual(csere, {})

    def test_tablaban_nem_szereplo_es_kihagy_sor_marad(self):
        gy = self._repo()
        self._agon(gy, 'naplok/z.md', 'DT-F55 nincs a tablaban\npelda DT-F77a szamkiosztas-kihagy\n')
        csere, _k, _s = self._terv(gy)
        self.assertEqual(csere, {})

    def test_tabla_ref_a_main_tablaja(self):
        gy = self._repo(tabla=None)       # az agon nincs tabla (lemaradt ag)
        _git(gy, 'checkout', '-q', 'main')
        _ir(gy, SK.NAPLO_FAJL, TABLA, 'wb')
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '-m', 'main tabla')
        _git(gy, 'checkout', '-q', 'ag')
        self._agon(gy, 'naplok/x.md', 'N-F77a\n')
        self.assertEqual(HA.terv(gy, 'main~1', 'HEAD', None)[0], {})
        self.assertEqual(HA.terv(gy, 'main~1', 'HEAD', 'main')[0], {'N-F77a': 'N200'})

    def test_cli_kilepesi_kod_es_ujrafuttatas(self):
        gy = self._repo()
        self._agon(gy, 'naplok/x.md', 'DT-F77a\n')
        argv = [sys.executable, os.path.join(_ITT, 'helyorzo_atiras.py'), '--gyoker', gy, '--alap', 'main', '--tabla-ref', '']
        proba = subprocess.run(argv + ['--proba'], capture_output=True)
        self.assertEqual(proba.returncode, 1)
        self.assertEqual(_olvas(gy, 'naplok/x.md'), 'DT-F77a\n')
        ir = subprocess.run(argv + ['--ir'], capture_output=True)
        self.assertEqual(ir.returncode, 1)
        self.assertIn('DT-F77a → DT100', ir.stdout.decode('utf-8'))
        self.assertEqual(_olvas(gy, 'naplok/x.md'), 'DT100\n')
        # commitolatlanul az alap..HEAD meg a helyorzot tartalmazza: tovabbra is 1 (nem enged at commit nelkul)
        kozben = subprocess.run(argv + ['--ir'], capture_output=True)
        self.assertEqual(kozben.returncode, 1)
        self.assertIn('commitold', kozben.stdout.decode('utf-8'))
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '-m', 'atiras')
        self.assertEqual(subprocess.run(argv + ['--ir'], capture_output=True).returncode, 0)


class AtiroKorTeszt(_Repo):
    """F244 ellenori kor: ujradefinialt nev, uj-mappak, onjavito tabla."""

    def test_a_main_ki_nem_osztott_fajljaban_ujradefinialt_nev_nem_irodik_at(self):
        gy = self._repo()
        _git(gy, 'checkout', '-q', 'main')
        _ir(gy, 'dontesek/uj/masik.md', '| DT-F77a | ujrahasznalt nev, mas dontes |\n')
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '-m', 'main: ujradefinialas')
        _git(gy, 'checkout', '-q', 'ag')
        self._agon(gy, 'naplok/x.md', 'hivatkozas: DT-F77a\n')
        self.assertEqual(HA.terv(gy, 'main~1', 'HEAD', None)[0], {'DT-F77a': 'DT100'})
        self.assertEqual(HA.terv(gy, 'main~1', 'HEAD', 'main')[0], {})

    def test_az_ag_uj_fajljaban_levo_hivatkozas_is_atirodik(self):
        gy = self._repo()
        self._agon(gy, 'dontesek/uj/sajat.md', '| DT-F66a | sajat dontes | l. N-F77a |\n')
        csere, _k, sorok = self._terv_(gy)
        self.assertEqual(csere, {'N-F77a': 'N200'})
        HA.atir(gy, csere, sorok, ir=True)
        self.assertEqual(_olvas(gy, 'dontesek/uj/sajat.md'), '| DT-F66a | sajat dontes | l. N200 |\n')

    def _terv_(self, gy):
        return HA.terv(gy, 'main', 'HEAD', None)

    def test_beerkezo_nem_irodik_at(self):
        gy = self._repo()
        self._agon(gy, 'beerkezo/b.md', 'DT-F77a\n')
        self.assertEqual(self._terv_(gy)[0], {})


class NaploPotlasTeszt(unittest.TestCase):
    def _gy(self):
        gy = tempfile.mkdtemp(prefix='ha_potol_')
        self.addCleanup(shutil.rmtree, gy, True)
        _git(gy, 'init', '-q', '-b', 'main')
        _ir(gy, 'DONTESEK.md', '# D\n\n| # | F |\n|---|---|\n| DT5 | x |\n', 'wb')
        _ir(gy, 'NYITOTT_FELADATOK.md', NYITOTT, 'wb')
        _ir(gy, 'FELADATOK.md', FELADATOK, 'wb')
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '-m', 'alap')
        return gy

    def _kiosztas(self, gy, uzenet, uj_sor):
        _ir(gy, 'DONTESEK.md', uj_sor)
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '--allow-empty', '-m', uzenet)

    def test_fantom_pár_nem_kerul_be_es_a_potlas_idempotens(self):
        gy = self._gy()
        self._kiosztas(gy, 'szamkiosztas: DT-F9a → DT6', '| DT6 | valodi |\n')
        # DT-F141a-szeru fantom: a szam sehol nem all
        self._kiosztas(gy, 'szamkiosztas: DT-F141a → DT999', '')
        sorok = SK.naplo_visszamenoleges(gy)
        self.assertEqual([x[:2] for x in sorok], [('DT-F9a', 'DT6')])
        self.assertEqual(SK.naplo_potol(gy), 1)
        self.assertEqual(SK.naplo_potol(gy), 0)
        self.assertEqual([x[:2] for x in SK.naplo_sorok(gy)], [('DT-F9a', 'DT6')])

    def test_potlas_csak_a_hianyzot_irja(self):
        gy = self._gy()
        self._kiosztas(gy, 'szamkiosztas: DT-F9a → DT6', '| DT6 | valodi |\n')
        SK.naplo_potol(gy)
        self._kiosztas(gy, 'szamkiosztas: DT-F9b → DT7', '| DT7 | masodik |\n')
        self.assertEqual(SK.naplo_potol(gy), 1)
        self.assertEqual([x[:2] for x in SK.naplo_sorok(gy)], [('DT-F9a', 'DT6'), ('DT-F9b', 'DT7')])


class E26UzenetTeszt(_Repo):
    def _e26(self, gy):
        regi = K.ROOT, SZ.ROOT
        K.ROOT = SZ.ROOT = gy
        try:
            return SZ.e26_vegleges_szam_agon('main', 'HEAD', '', 'pull_request', fo_ref='main')
        finally:
            K.ROOT, SZ.ROOT = regi

    def test_kiosztott_helyorzo_megnevezi_a_veglegest_es_a_parancsot(self):
        gy = self._repo()
        self._agon(gy, 'naplok/x.md', 'hivatkozas: DT-F77a\n')
        t = self._e26(gy)
        szoveg = ' '.join(x.reszlet for x in t)
        self.assertTrue(t and all(x.szint == 'HIBA' for x in t), t)
        self.assertIn('DT100', szoveg)
        self.assertIn('helyorzo_atiras.py --ir', szoveg)

    def test_tobbszor_kiosztott_nev_felsorolja_a_jelolteket(self):
        gy = self._repo()
        self._agon(gy, 'naplok/x.md', 'hivatkozas: DT-F0a\n')
        szoveg = ' '.join(x.reszlet for x in self._e26(gy))
        self.assertIn('DT101', szoveg)
        self.assertIn('DT102', szoveg)
        self.assertNotIn('helyorzo_atiras.py --ir', szoveg)

    def test_nem_kiosztott_helyorzo_uzenete_valtozatlan(self):
        gy = self._repo()
        self._agon(gy, 'naplok/x.md', 'hivatkozas: DT-F66z\n')
        szoveg = ' '.join(x.reszlet for x in self._e26(gy))
        self.assertIn('DT-F66z', szoveg)
        self.assertNotIn('számkiosztás ezt a helyőrzőt', szoveg)

    def test_a_tabla_maga_nem_hivatkozas(self):
        """A tabla sorai (helyorzo + vegleges egymas mellett) nem bukhatnak az E26-on, ha az ag hozza oket."""
        gy = self._repo(tabla=SK.NAPLO_FEJLEC + '\n')
        self._agon(gy, SK.NAPLO_FAJL, 'DT-F88a\tDT300\t2026-12-01\tgit:dddddddd\n')
        self.assertEqual(self._e26(gy), [])


if __name__ == '__main__':
    unittest.main(verbosity=2)
