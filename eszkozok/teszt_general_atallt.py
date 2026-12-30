#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_general_atallt.py -- N390: az új generátorra átállt lapok eszközei.

(1) `general.py --cel lexikon` `--ir` / `--ellenoriz` módja az új generátoros ágon generálás előtt, 2-es kóddal áll meg.
(2) `nulladiff.sh` egy ideiglenes mini-repóban, hamis generátorokkal: az átállt lapot az oldal saját belépési pontján
    méri, és a nem összemérhető lapot kimondva kihagyja. Valódi lapgenerálás nem fut.

Fut: python eszkozok/teszt_general_atallt.py. Kilépési kód: 0 = zöld.
"""

import contextlib
import io
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ESZKOZOK)


class Kapcsolok(unittest.TestCase):
    def setUp(self):
        import general
        from lapgen import fo
        self.general, self.fo = general, fo
        self.hivasok = []
        self._eredeti = (fo.futtat, sys.argv)
        fo.futtat = lambda gyoker, azon, kimenet, mod='munka', **_k: self.hivasok.append(azon) or 0

    def tearDown(self):
        self.fo.futtat, sys.argv = self._eredeti

    def _hiv(self, *argv):
        sys.argv = ['general.py'] + list(argv)
        hiba = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(hiba):
            return self.general.main(), hiba.getvalue()

    def test_ir_es_ellenoriz_generalas_elott_megall(self):
        for azon in ('HAMART-001', 'ISTENTISZT-001'):
            for kapcsolo, parancs in (('--ir', 'generalt_nezetek.py --ir --id ' + azon),
                                      ('--ellenoriz', 'generalt_nezetek.py --gyoker')):
                for cel in ('lexikon', 'lexikon2'):
                    kod, hiba = self._hiv('--cel', cel, '--id', azon, '--kimenet', 'x', kapcsolo)
                    self.assertEqual(kod, 2, (cel, azon, kapcsolo))
                    self.assertIn(parancs, hiba)
        self.assertEqual(self.hivasok, [])

    def test_id_nelkul_is_megall(self):
        kod, _ = self._hiv('--cel', 'lexikon', '--ir')
        self.assertEqual(kod, 2)
        self.assertEqual(self.hivasok, [])


# --- nulladiff.sh mini-repóban ----------------------------------------------

HAMIS_GENERAL = r'''import os, sys
ATALLT_MOTIVUMOK = %(atallt)r
GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if __name__ == '__main__' and 'lexikon_regi' in sys.argv:
    for azon in ('REGI-001', 'UJ-001'):
        with open(os.path.join(GYOKER, 'lexikon', azon + '_TUDOMANYOS.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('regi generator: %(regi)s\n')
'''

HAMIS_NEZETEK = r'''import os
def lap_fajlok(azon, gyoker):
    return ['lexikon/%%s_TUDOMANYOS.md' %% azon]
def lexikon_general(azon, kimenet, datum, gyoker):
    if %(bukik)r:
        return 1, 'hamis bukas'
    os.makedirs(os.path.join(kimenet, 'lexikon'))
    with open(os.path.join(kimenet, 'lexikon', azon + '_TUDOMANYOS.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('<!-- ts=%%s -->\nuj generator: %(uj)s\n' %% datum)
    return 0, ''
'''


SZINTAKTIKAI_HIBA = 'def lexikon_general(:\n'

# a kiolvaso 0 koddal, hianyos allapottal er veget
CSONKA = """import os, sys
sys.__stdout__.write(%r)
sys.__stdout__.flush()
os._exit(0)
"""


def bash_ut():
    """A git saját bash-e (Windowson a PATH `bash`-e a WSL-é lehet)."""
    if sys.platform == 'win32':
        mappa = os.path.dirname(shutil.which('git') or '')
        for _ in range(3):
            jelolt = os.path.join(mappa, 'bin', 'bash.exe')
            if os.path.exists(jelolt):
                return jelolt
            mappa = os.path.dirname(mappa)
    return shutil.which('bash')


def torol(mappa):
    """A mappa törlése a csak olvasható fájlokkal együtt (Windowson a `.git` objektumai ilyenek)."""
    def irhatova(fuggveny, ut, _hiba):
        os.chmod(ut, stat.S_IWRITE)
        fuggveny(ut)

    shutil.rmtree(mappa, **{'onexc' if sys.version_info >= (3, 12) else 'onerror': irhatova})


class Nulladiff(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # egy kozos mini-repo: minden proba a sajat commitjaiban irja ujra a hamis generatorokat
        cls.repo = tempfile.mkdtemp(prefix='nd_teszt_')
        for args in (('init', '-q'), ('config', 'user.email', 'teszt@example.invalid'),
                     ('config', 'user.name', 'teszt'), ('config', 'core.autocrlf', 'false')):
            subprocess.run(('git',) + args, cwd=cls.repo, check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        torol(cls.repo)

    def _git(self, *args):
        return subprocess.run(['git'] + list(args), cwd=self.repo, check=True, capture_output=True).stdout.decode()

    def _ir(self, relut, szoveg):
        ut = os.path.join(self.repo, *relut.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def _commit(self, atallt=('UJ-001',), regi='a', uj='a', bukik=False, belepes=True, fagyott=(), nezetek=None):
        self._ir('eszkozok/general.py', HAMIS_GENERAL % {'atallt': tuple(atallt), 'regi': regi})
        self._ir('eszkozok/generalt_nezetek.py',
                 nezetek if nezetek is not None else
                 HAMIS_NEZETEK % {'uj': uj, 'bukik': bukik} if belepes else '# meg nincs belepesi pont\n')
        self._ir('adat/lap_befagyasztas.tsv', 'id\tok\tdontes\tdatum\n' + ''.join('%s\to\td\t-\n' % a for a in fagyott))
        for azon in ('REGI-001', 'UJ-001'):
            ut = 'lexikon/%s_TUDOMANYOS.md' % azon
            if not os.path.exists(os.path.join(self.repo, *ut.split('/'))):
                self._ir(ut, '<!-- ts=2026-01-02 -->\n')
        self._git('add', '-A')
        self._git('commit', '-q', '--allow-empty', '-m', 'x')
        return self._git('rev-parse', 'HEAD').strip()

    def _futtat(self, alap):
        p = subprocess.run([bash_ut(), os.path.join(ESZKOZOK, 'nulladiff.sh').replace('\\', '/'), alap, '2026-02-03'],
                           cwd=self.repo, capture_output=True)
        return p.returncode, p.stdout.decode('utf-8', 'replace'), p.stderr.decode('utf-8', 'replace')

    def test_azonos(self):
        alap = self._commit()
        kod, ki, hiba = self._futtat(alap)
        self.assertEqual((kod, ki), (0, ''), hiba)

    def test_az_uj_generator_valtozasa_elteres(self):
        alap = self._commit()
        self._commit(uj='b')
        kod, ki, hiba = self._futtat(alap)
        self.assertEqual(kod, 1, hiba)
        self.assertIn('uj generator: b', ki)
        self.assertIn('ts=2026-01-02', self._teljes_uj_sor(ki))

    def _teljes_uj_sor(self, ki):
        # mindket oldal a FEJ commitolt datumaval general, ezert a datum nem lehet elteres
        self.assertNotIn('ts=2026-02-03', ki)
        return 'ts=2026-01-02'

    def test_atallt_lapon_a_regi_generator_valtozasa_nem_szamit(self):
        alap = self._commit()
        self._commit(regi='b')
        kod, ki, hiba = self._futtat(alap)
        self.assertEqual(kod, 1, hiba)          # a REGI-001 valtozott
        self.assertIn('REGI-001', ki)
        self.assertNotIn('UJ-001', ki)

    def _reszleges(self, alap, ok):
        kod, ki, hiba = self._futtat(alap)
        self.assertEqual((kod, ki), (3, ''), hiba)
        self.assertIn('KIHAGYVA UJ-001 -- ' + ok, hiba)
        self.assertNotIn('RENDBEN', hiba)

    def test_alap_nem_ismeri_az_atallast(self):
        alap = self._commit(atallt=())
        self._commit()
        self._reszleges(alap, 'mas a generator: alap=regi, fej=uj')

    def test_mas_a_befagyasztottsag(self):
        alap = self._commit(fagyott=('UJ-001',))
        self._commit()
        self._reszleges(alap, 'mas a befagyasztottsag')

    def test_nincs_belepesi_pont(self):
        alap = self._commit(belepes=False)
        self._reszleges(alap, 'atallt, de')

    def test_alap_oldali_bukas(self):
        alap = self._commit(bukik=True)
        self._commit()
        self._reszleges(alap, 'az ALAP oldalon az uj generator elbukott')

    def test_fej_oldali_bukas_vegzetes(self):
        alap = self._commit()
        self._commit(bukik=True)
        self.assertEqual(self._futtat(alap)[0], 2)

    def _vegzetes(self, alap, oldal):
        kod, ki, hiba = self._futtat(alap)
        self.assertEqual((kod, ki), (2, ''), hiba)
        self.assertIn('%s oldal lapallapota nem olvashato' % oldal, hiba)
        self.assertNotIn('RENDBEN', hiba)

    def test_hianyzo_alap_lexikon_vegzetes(self):
        self._commit()
        torol(os.path.join(self.repo, 'lexikon'))
        self._git('add', '-A')
        self._git('commit', '-q', '-m', 'x')
        alap = self._git('rev-parse', 'HEAD').strip()
        self._commit()
        kod, ki, hiba = self._futtat(alap)
        self.assertEqual((kod, ki), (2, ''), hiba)
        self.assertIn('a diff elbukott', hiba)
        self.assertNotIn('RENDBEN', hiba)

    def test_index_zar_modositott_munkafaval_vegzetes(self):
        alap = self._commit()
        self._ir('eszkozok/generalt_nezetek.py', HAMIS_NEZETEK % {'uj': 'b', 'bukik': False})
        zar = os.path.join(self.repo, '.git', 'index.lock')
        try:
            open(zar, 'w').close()
            kod, ki, hiba = self._futtat(alap)
        finally:
            os.remove(zar)
            self._git('checkout', '--', 'eszkozok/generalt_nezetek.py')
        self.assertEqual((kod, ki), (2, ''), hiba)
        self.assertIn('a git stash create elbukott', hiba)
        self.assertNotIn('RENDBEN', hiba)

    def test_csak_befagyasztott_lap_nem_rendben(self):
        alap = self._commit(fagyott=('REGI-001', 'UJ-001'))
        kod, ki, hiba = self._futtat(alap)
        self.assertEqual((kod, ki), (3, ''), hiba)
        for azon in ('REGI-001', 'UJ-001'):
            self.assertIn('BEFAGYASZTVA, NEM MERVE: ' + azon, hiba)
        self.assertIn('egyetlen lap sem lett merve', hiba)
        self.assertNotIn('RENDBEN', hiba)

    def test_befagyasztott_es_mert_lap(self):
        alap = self._commit(fagyott=('UJ-001',))
        self._commit(fagyott=('UJ-001',), uj='b')
        kod, ki, hiba = self._futtat(alap)
        self.assertEqual((kod, ki), (0, ''), hiba)
        self.assertIn('BEFAGYASZTVA, NEM MERVE: UJ-001', hiba)
        self.assertNotIn('NEM MERVE: REGI-001', hiba)
        self.assertIn('RENDBEN', hiba)
        self.assertIn('(1 lap merve, 1 befagyasztott nincs merve)', hiba)

    def test_fej_oldali_szintaktikai_hiba_vegzetes(self):
        alap = self._commit()
        self._commit(nezetek=SZINTAKTIKAI_HIBA)
        self._vegzetes(alap, 'FEJ')

    def test_alap_oldali_szintaktikai_hiba_vegzetes(self):
        alap = self._commit(nezetek=SZINTAKTIKAI_HIBA)
        self._commit()
        self._vegzetes(alap, 'ALAP')

    def test_ures_es_csonka_allapot_vegzetes(self):
        for sorok in ('', 'REGI-001 regi szabad 2026-01-02\n', 'REGI-001 regi szabad 2026-01-02\nUJ-001 uj szabad 20'):
            with self.subTest(sorok=sorok):
                alap = self._commit()
                self._commit(nezetek=CSONKA % sorok)
                self._vegzetes(alap, 'FEJ')


if __name__ == '__main__':
    unittest.main()
