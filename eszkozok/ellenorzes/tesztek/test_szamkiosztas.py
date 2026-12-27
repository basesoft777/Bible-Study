#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_szamkiosztas.py -- F30: a szamkiosztas.py es az E26 szabaly tesztjei.
Ideiglenes konyvtarban dolgoznak (az eles repot nem erintik).

Futtatas a repo gyokerebol:
    python eszkozok/ellenorzes/tesztek/test_szamkiosztas.py
"""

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

_ITT = os.path.dirname(os.path.abspath(__file__))
_ESZKOZOK = os.path.dirname(os.path.dirname(_ITT))
sys.path.insert(0, _ESZKOZOK)
sys.path.insert(0, os.path.dirname(_ITT))

import szamkiosztas as SK
import dontes_nezet as DN
import kozos as K
import szabalyok as SZ

DONTESEK = (
    '# DONTESEK\n\n'
    '| # | Feladat |\n|---|---|\n'
    '| DT1 | #1 egy |\n'
    '| DT5 | #5 ot |\n'
    '| DT-F40b | #40 masodik |\n'
    '| DT-F40a | #40 elso |\n'
    '| DT-F40ab | #40 ketbetus utotag |\n'
)
NYITOTT = (
    '# Nyitott\n\n'
    '- **N7 -- regi tetel.**\n'
    '- **N-F40a -- uj tetel** (l. DT-F40a)\n'
    '- **N-F40ab -- ketbetus utotag**\n'
    # ÚJ-alaku sor: NEM definicios sor, ezert arva marad, nem kap szamot
    '* **ÚJ (F40, 2026-11-08) — N-F40x: nem definicios alak.**\n'
)
FELADATOK = (
    '# Feladatok\n\n## Dontesnaplo\n\n'
    '| # | Dontes |\n|---|---|\n'
    '| D3 | regi |\n'
    '| D-F40 | uj |\n'
)
NAPLO = ('A DT-F40a es a DT-F40b dontes, N-F40a nyitott, D-F40 napló. DT-F99 arva. DT-F40ab ketbetus helyorzo.\n'
         # brief belso dontesnaploja (F51 K0): kotojel + sorszam -- nem helyorzo, nem arva
         'Belso dontes: DT-F40a-3 es DT-F51-2 (kotojeles alak).\n')


class _Gyoker(object):
    def __enter__(self):
        self.ut = tempfile.mkdtemp(prefix='szamkiosztas_teszt_')
        for nev, tartalom in (('DONTESEK.md', DONTESEK), ('NYITOTT_FELADATOK.md', NYITOTT),
                              ('FELADATOK.md', FELADATOK), ('naplo.md', NAPLO)):
            with open(os.path.join(self.ut, nev), 'wb') as f:
                f.write(tartalom.encode('utf-8'))
        return self.ut

    def __exit__(self, *a):
        shutil.rmtree(self.ut, ignore_errors=True)


def _olvas(gy, nev):
    with open(os.path.join(gy, nev), 'rb') as f:
        return f.read().decode('utf-8')


class SzamkiosztasTeszt(unittest.TestCase):
    def test_terv_sorrend_es_szam(self):
        with _Gyoker() as gy:
            h, figy, arvak = SK.terv(gy)
            self.assertEqual(list(h.items()), [
                ('DT-F40b', 'DT6'), ('DT-F40a', 'DT7'), ('DT-F40ab', 'DT8'),
                ('N-F40a', 'N8'), ('N-F40ab', 'N9'), ('D-F40', 'D4')])
            # a kotojeles DT-F51-2 nem helyorzo: nem arva (konzisztencia 2026-10-06, 2. talalat)
            self.assertEqual(arvak, ['DT-F99', 'N-F40x'])

    def test_ir_cserel_es_idempotens(self):
        with _Gyoker() as gy:
            h, _, _ = SK.terv(gy)
            SK.alkalmaz(gy, h, ir=True)
            self.assertIn('| DT6 | #40 masodik |', _olvas(gy, 'DONTESEK.md'))
            self.assertIn('A DT7 es a DT6 dont', _olvas(gy, 'naplo.md'))
            self.assertIn('DT-F99 arva', _olvas(gy, 'naplo.md'))
            # a ketbetus utotag teljes szokent kap szamot, a DT-F40a cserje nem rontja el (ütközésmentes sorrend)
            self.assertIn('DT8 ketbetus helyorzo', _olvas(gy, 'naplo.md'))
            self.assertIn('| DT8 | #40 ketbetus utotag |', _olvas(gy, 'DONTESEK.md'))
            self.assertIn('- **N9 -- ketbetus utotag**', _olvas(gy, 'NYITOTT_FELADATOK.md'))
            self.assertIn('N-F40x', _olvas(gy, 'NYITOTT_FELADATOK.md'))
            # a kotojeles belso azonosito erintetlen: a DT-F40a-3 nem lett DT7-3
            self.assertIn('DT-F40a-3 es DT-F51-2', _olvas(gy, 'naplo.md'))
            self.assertIn('napló', _olvas(gy, 'naplo.md'))
            h2, _, _ = SK.terv(gy)
            self.assertEqual(h2, {})
            self.assertEqual(SK.alkalmaz(gy, h2, ir=True), {})

    def test_archivum_legnagyobb_n_szamit(self):
        """F0.72: a lezart szakasz archivumba kerul; az ottani legnagyobb N-szam foglalt."""
        with _Gyoker() as gy:
            os.makedirs(os.path.join(gy, 'archivum'))
            with open(os.path.join(gy, 'archivum', 'NYITOTT_FELADATOK_lezart.md'), 'wb') as f:
                f.write('<!-- ARCHIV -->\n* N40 - lezart\n'.encode('utf-8'))
            h, _, _ = SK.terv(gy)
            self.assertEqual(h['N-F40a'], 'N41')
            self.assertEqual(h['N-F40ab'], 'N42')

    def test_nyitott_uj_beolvasztas_lezarva_pointerrel(self):
        """F0.72: a `## Lezarva` fejlec (pointer-sorral) megmarad: a nyitott/uj tetelei a jelolesre, a lezart
        blokkok a fejlec ala kerulnek."""
        foszoveg = ('# Nyitott\n- **N7 -- regi.**\n<!-- NYITOTT-UJ-HELY -->\n\n## Lezárva\n'
                    '*pointer: `archivum/NYITOTT_FELADATOK_lezart.md`.*\n')
        uj = '- **N-F50a -- uj tetel**\n### 2026-11-30 (lezárt)\n- **N-F50b -- lezart**\n'
        ki = DN.beolvaszt_nyitott(foszoveg, [uj])
        self.assertLess(ki.index('N-F50a'), ki.index('<!-- NYITOTT-UJ-HELY -->'))
        self.assertLess(ki.index('## Lezárva'), ki.index('### 2026-11-30'))
        self.assertLess(ki.index('### 2026-11-30'), ki.index('N-F50b'))

    def test_proba_nem_ir(self):
        with _Gyoker() as gy:
            h, _, _ = SK.terv(gy)
            SK.alkalmaz(gy, h, ir=False)
            self.assertEqual(_olvas(gy, 'DONTESEK.md'), DONTESEK)

    def test_kihagy_jeloles_es_oroklott(self):
        with _Gyoker() as gy:
            with open(os.path.join(gy, 'pelda.md'), 'wb') as f:
                f.write('pelda DT-F40a <!-- szamkiosztas-kihagy -->\n'.encode('utf-8'))
            os.makedirs(os.path.join(gy, 'eszkozok'))
            with open(os.path.join(gy, SK.OROKLOTT_FAJL), 'wb') as f:
                f.write(b'# megj\nDT-F40b\n')
            h, _, arvak = SK.terv(gy)
            self.assertNotIn('DT-F40b', h)
            self.assertEqual(h['DT-F40a'], 'DT6')
            self.assertNotIn('DT-F40b', arvak)
            SK.alkalmaz(gy, h, ir=True)
            self.assertIn('pelda DT-F40a', _olvas(gy, 'pelda.md'))
            self.assertIn('DT-F40b', _olvas(gy, 'DONTESEK.md'))

    def test_crlf_megmarad(self):
        with _Gyoker() as gy:
            with open(os.path.join(gy, 'crlf.md'), 'wb') as f:
                f.write(b'DT-F40a\r\nmasodik DT-F40b\r\n')
            h, _, _ = SK.terv(gy)
            SK.alkalmaz(gy, h, ir=True)
            with open(os.path.join(gy, 'crlf.md'), 'rb') as f:
                self.assertEqual(f.read(), b'DT7\r\nmasodik DT6\r\n')

    def test_py_fajl_nincs_a_bejarasban(self):
        # F296 (orkesztrator-dontes): a helyorzonevek ujrahasznosulnak (DT-F241z tobbszor kapott szamot), a .py-beli regi
        # hivatkozast a bot csendben idegen dontesre irna at; a .py bejarasa nyitott tetel (N-F296a), addig a bot nem nyul hozza
        with _Gyoker() as gy:
            with open(os.path.join(gy, 'minta.py'), 'wb') as f:
                f.write('# K39 (DT-F40a): komment\n'.encode('utf-8'))
            h, _, _ = SK.terv(gy)
            SK.alkalmaz(gy, h, ir=True)
            self.assertNotIn('minta.py', SK._fajlok(gy))
            self.assertEqual(_olvas(gy, 'minta.py'), '# K39 (DT-F40a): komment\n')

    def test_ekezetes_fajlnev_git_greppel(self):
        # main 2026-10-17: a git grep a nem ASCII utat idezve adta vissza
        # ("naplok/mer\303\251s.md"), a _fajlok ezt fajlnevnek vette -> FileNotFoundError
        with _Gyoker() as gy:
            os.makedirs(os.path.join(gy, 'naplok'))
            with open(os.path.join(gy, 'naplok', 'mérés.md'), 'wb') as f:
                f.write('mérés DT-F40a\n'.encode('utf-8'))
            _git(gy, 'init', '-q')
            _git(gy, 'config', 'core.quotepath', 'true')
            _git(gy, 'add', '-A')
            self.assertIn('naplok/mérés.md', SK._fajlok(gy))
            h, _, _ = SK.terv(gy)
            SK.alkalmaz(gy, h, ir=True)
            self.assertEqual(_olvas(gy, 'naplok/mérés.md'), 'mérés DT7\n')


def _git(gy, *args):
    subprocess.check_call(('git', '-c', 'user.email=t@t', '-c', 'user.name=t') + args, cwd=gy,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class HasznalatKeresesTeszt(unittest.TestCase):
    """e26_helyorzo_hasznalat: a refenkent egyszeri kereses ugyanazt adja, mint a korabbi helyorzonkenti."""

    HELYORZOK = ('DT-F1', 'DT-F1a', 'DT-F1ab', 'DT-F12', 'N-F1', 'D-F1', 'DT-F9', 'DT-F1z2', 'DT-F', 'N-F2x',
                 'DT-F7')

    def setUp(self):
        self.gy = tempfile.mkdtemp(prefix='e26_kereses_')
        self.addCleanup(shutil.rmtree, self.gy, True)
        self.addCleanup(setattr, SZ, 'ROOT', SZ.ROOT)
        SZ.ROOT = self.gy
        SZ._E26_HASZNALAT_GYORSTAR.clear()
        _git(self.gy, 'init', '-q')

    def _commit(self, fajlok):
        for nev, tartalom in fajlok.items():
            ut = os.path.join(self.gy, nev)
            os.makedirs(os.path.dirname(ut), exist_ok=True)
            with open(ut, 'wb') as f:
                f.write(tartalom if isinstance(tartalom, bytes) else tartalom.encode('utf-8'))
        _git(self.gy, 'add', '-A')
        _git(self.gy, 'commit', '-q', '-m', 'c')

    def _regi(self, ref, helyorzo):
        """Az origin/main (2026-12-22) fuggvenyenek masolata, csak osszevetesre."""
        try:
            ki = subprocess.check_output(
                ['git', '-c', 'core.quotePath=false',       # az uj `-z` sem idezi az ekezetes fajlnevet
                 'grep', '-n', '-I', '-E', r'(^|[^A-Za-z0-9-])%s($|[^A-Za-z0-9-])' % re.escape(helyorzo),
                 ref, '--', '*.md', '*.tsv'], cwd=self.gy, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
        except (subprocess.CalledProcessError, OSError):
            return []
        talalat = []
        for sor in ki.splitlines():
            m = re.match(r'^[^:]*:(.+?):(\d+):(.*)$', sor)
            if not m:
                continue
            fajl, szam, szoveg = m.group(1), int(m.group(2)), m.group(3)
            if (fajl in SZ._E26_KIZART_FAJL or SZ._E26_KIHAGY in szoveg
                    or fajl.startswith(('konkordancia/', 'generalt_proba/', 'beerkezo/'))):
                continue
            talalat.append((fajl, szam))
        return talalat

    def _egyezik(self, ref):
        for h in self.HELYORZOK:
            with self.subTest(ref=ref, helyorzo=h):
                self.assertEqual(SZ.e26_helyorzo_hasznalat(ref, h), self._regi(ref, h))

    def test_elek_es_egyezes_a_regivel(self):
        self._commit({
            'a.md': ('DT-F1 eleje\nvege DT-F1a\nDT-F1ab\n(DT-F1, DT-F1a; DT-F1ab) DT-F1\n'
                     'xDT-F1 DT-F1-2 -DT-F1 DT-F1- 9DT-F1 DT-F1z2\néDT-F12é _N-F1_ D-F1.\nDT-F9 szamkiosztas-kihagy\n'
                     'DT-F9\u2028DT-F7 szamkiosztas-kihagy\nDT-F7 \x0c N-F2x\n'),
            'crlf.tsv': 'a\tDT-F1\r\nDT-F12\r\n',
            'z/mélyebb név.md': 'DT-F1\n',
            'nincs_sorveg.md': 'N-F1',
            'egyeb.txt': 'DT-F1\n',
            'bin.md': b'\x00DT-F1\n',
            'konkordancia/k.tsv': 'DT-F1\n',
            'generalt_proba/g.md': 'DT-F1\n',
            'beerkezo/b.md': 'DT-F1\n',
            'al/konkordancia/k.md': 'DT-F1\n',
            'F30_SZAMOZAS_BRIEF.md': 'DT-F1\n',
            'adat/szamkiosztas_naplo.tsv': 'DT-F1\n',
        })
        self._egyezik('HEAD')
        hely = SZ.e26_helyorzo_hasznalat('HEAD', 'DT-F1')
        self.assertEqual([x for x in hely if x[0] == 'a.md'], [('a.md', 1), ('a.md', 4)])
        self.assertIn(('al/konkordancia/k.md', 1), hely)
        self.assertEqual({f for f, _ in hely} & {'konkordancia/k.tsv', 'generalt_proba/g.md', 'beerkezo/b.md',
                                                 'F30_SZAMOZAS_BRIEF.md', 'adat/szamkiosztas_naplo.tsv',
                                                 'bin.md', 'egyeb.txt'}, set())

    def test_hibas_ref_ures(self):
        self._commit({'a.md': 'DT-F1\n'})
        self.assertEqual(SZ.e26_helyorzo_hasznalat('nincs-ilyen', 'DT-F1'), [])
        self.assertEqual(self._regi('nincs-ilyen', 'DT-F1'), [])

    def test_ket_ref_nem_keveredik_es_a_mozgo_ag_frissul(self):
        self._commit({'a.md': 'DT-F1\n'})
        _git(self.gy, 'branch', 'regi_ag')
        _git(self.gy, 'checkout', '-q', '-b', 'mozgo')
        self.assertEqual(SZ.e26_helyorzo_hasznalat('mozgo', 'DT-F1'), [('a.md', 1)])
        self._commit({'a.md': 'semmi\nDT-F1\nDT-F12\n'})
        self.assertEqual(SZ.e26_helyorzo_hasznalat('mozgo', 'DT-F1'), [('a.md', 2)])
        self.assertEqual(SZ.e26_helyorzo_hasznalat('regi_ag', 'DT-F1'), [('a.md', 1)])
        self.assertEqual(SZ.e26_helyorzo_hasznalat('regi_ag', 'DT-F12'), [])
        self._egyezik('mozgo')
        self._egyezik('regi_ag')

    def test_kettospontos_fajlnev_neve_nem_talalat(self):
        """A `git grep` fajlnevben allo `:<szam>:` reszt es az utana allo helyorzot nem veheti tartalomnak.
        Windowson ilyen nevu fajl nem hozhato letre a lemezen, ezert a fa git-objektumokbol epul."""
        self._commit({'a.md': 'semmi\n'})

        def git_ki(bemenet, *args):
            return subprocess.check_output(['git', '-c', 'user.email=t@t', '-c', 'user.name=t'] + list(args),
                                           cwd=self.gy, input=bemenet).decode('ascii').strip()

        blob = git_ki(b'DT-F1\n', 'hash-object', '-w', '--stdin')
        fa = git_ki(('100644 blob %s\te:7:DT-F12.md\n' % blob).encode('ascii'), 'mktree')
        commit = git_ki(b'', 'commit-tree', fa, '-m', 'k')
        self.assertEqual(SZ.e26_helyorzo_hasznalat(commit, 'DT-F12'), [])
        self.assertEqual(SZ.e26_helyorzo_hasznalat(commit, 'DT-F1'), [('e:7:DT-F12.md', 1)])

    def test_refenkent_egy_kereses_es_a_valtozas_nem_szivarog(self):
        self._commit({'a.md': 'DT-F1 DT-F12\n'})
        hivasok = []
        eredeti = SZ._e26_grep_sorok
        self.addCleanup(setattr, SZ, '_e26_grep_sorok', eredeti)
        SZ._e26_grep_sorok = lambda *a: hivasok.append(a) or eredeti(*a)
        elso = SZ.e26_helyorzo_hasznalat('HEAD', 'DT-F1')
        elso.append(('x', 0))
        SZ.e26_helyorzo_hasznalat('HEAD', 'DT-F12')
        self.assertEqual(SZ.e26_helyorzo_hasznalat('HEAD', 'DT-F1'), [('a.md', 1)])
        self.assertEqual(len(hivasok), 1)


class E26Teszt(unittest.TestCase):
    def _repo(self):
        gy = tempfile.mkdtemp(prefix='e26_teszt_')
        self.addCleanup(shutil.rmtree, gy, True)
        _git(gy, 'init', '-q')
        for nev, tartalom in (('DONTESEK.md', DONTESEK), ('NYITOTT_FELADATOK.md', NYITOTT),
                              ('FELADATOK.md', FELADATOK)):
            with open(os.path.join(gy, nev), 'wb') as f:
                f.write(tartalom.encode('utf-8'))
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '-m', 'alap')
        return gy

    def _futtat(self, gy, modosit, uzenet='', esemeny='pull_request'):
        regi = K.ROOT, SZ.ROOT
        K.ROOT = SZ.ROOT = gy
        try:
            for nev, szoveg in modosit.items():
                os.makedirs(os.path.dirname(os.path.join(gy, nev)), exist_ok=True)
                with open(os.path.join(gy, nev), 'ab') as f:
                    f.write(szoveg.encode('utf-8'))
            _git(gy, 'add', '-A')
            _git(gy, 'commit', '-q', '-m', 'agon')
            return SZ.e26_vegleges_szam_agon('HEAD~1', 'HEAD', uzenet, esemeny)
        finally:
            K.ROOT, SZ.ROOT = regi

    def test_archivalt_n_szam_nem_uj_hivatkozas(self):
        """F0.72: az archivumba mozgatott lezart tetel szama a base-ben van; ra hivatkozni nem hiba, az archivum
        legnagyobb szamanal nagyobbra igen."""
        gy = self._repo()
        os.makedirs(os.path.join(gy, 'archivum'))
        with open(os.path.join(gy, 'archivum', 'NYITOTT_FELADATOK_lezart.md'), 'wb') as f:
            f.write('* N40 - lezart\n'.encode('utf-8'))
        _git(gy, 'add', '-A')
        _git(gy, 'commit', '-q', '-m', 'archivum')
        t = self._futtat(gy, {'naplo.md': 'l. N40\n'})
        self.assertEqual(t, [])
        t = self._futtat(gy, {'naplo2.md': 'l. N41\n'})
        self.assertTrue(any('N41' in x.reszlet for x in t))

    def test_helyorzo_rendben(self):
        gy = self._repo()
        t = self._futtat(gy, {'DONTESEK.md': '| DT-F50a | #50 |\n', 'naplo.md': 'l. DT-F50a, DT5, N7\n'})
        self.assertEqual(t, [])

    def test_ervenytelen_helyorzo_alak_hiba(self):
        """2026-12-04: a betu utani szam (DT-F241z15) nem helyorzo a szamkiosztasnak, ezert HIBA az agon; a ketto-
        tagu belso naplo-alak (DT-F51-2) es az ervenyes betus alak (DT-F241zc) nem."""
        gy = self._repo()
        t = self._futtat(gy, {'naplo.md': 'l. DT-F241z15\n'})
        self.assertTrue(any('érvénytelen helyőrző' in x.reszlet for x in t))
        gy = self._repo()
        t = self._futtat(gy, {'DONTESEK.md': '| DT-F241zc | #50 |\n', 'naplo.md': 'l. DT-F241zc, DT-F51-2\n'})
        self.assertEqual(t, [])

    def test_rossz_helyu_dontes_fajl_hiba(self):
        # F201 (DT-F201d): a `dontes/uj/` (elirt mappa) es a `dontesek/` gyokere nem olvasodik be
        for ut in ('dontes/uj/x.md', 'dontesek/x.md', 'nyitott/x.md'):
            gy = self._repo()
            sor = ('- **N-F50a -- x**' if ut.startswith('nyitott') else '| DT-F50a | #50 |') + '\n'
            t = self._futtat(gy, {ut: sor})
            self.assertTrue(any('rossz helyen' in x.reszlet for x in t), ut)

    def test_helyes_helyu_dontes_fajl_rendben(self):
        gy = self._repo()
        t = self._futtat(gy, {'dontesek/uj/x.md': '| DT-F50a | #50 |\n', 'nyitott/uj/x.md': '- **N-F50a -- x**\n'})
        self.assertEqual(t, [])

    def test_vegleges_sor_hiba(self):
        gy = self._repo()
        t = self._futtat(gy, {'DONTESEK.md': '| DT6 | #50 |\n'})
        self.assertTrue(t)
        self.assertTrue(all(x.szint == 'HIBA' for x in t))
        self.assertIn('helyőrző kell (DT-F<nn>)', t[0].reszlet)

    def test_uj_hivatkozott_szam_hiba(self):
        gy = self._repo()
        t = self._futtat(gy, {'naplo.md': 'l. DT9 es N20\n'})
        self.assertEqual(len(t), 2)

    def test_ketszer_definialt_helyorzo(self):
        gy = self._repo()
        t = self._futtat(gy, {'DONTESEK.md': '| DT-F50a | egy |\n| DT-F50a | ketto |\n'})
        self.assertTrue(any('kétszer' in x.reszlet for x in t))

    def test_szandekos_jeloles_es_push(self):
        gy = self._repo()
        t = self._futtat(gy, {'DONTESEK.md': '| DT6 | #50 |\n'}, uzenet='x\n\nSZÁMKIOSZTÁS-SZÁNDÉKOS: atszamozas\n')
        self.assertEqual(t, [])
        gy = self._repo()
        t = self._futtat(gy, {'DONTESEK.md': '| DT6 | #50 |\n'}, esemeny='push')
        self.assertEqual(t, [])

    def test_pr_fajl_helyorzo_rendben(self):
        gy = self._repo()
        t = self._futtat(gy, {'dontesek/uj/pr-a.md': '| DT-F50a | #50 |\n', 'nyitott/uj/pr-a.md': '* **N-F50a -- t.**\n'})
        self.assertEqual(t, [])

    def test_pr_fajl_vegleges_szam_hiba(self):
        gy = self._repo()
        t = self._futtat(gy, {'dontesek/uj/pr-a.md': '| DT6 | #50 |\n'})
        self.assertTrue(any('új végleges azonosító: DT6' in x.reszlet for x in t))

    def test_pr_fajl_ketszer_definialt_helyorzo(self):
        gy = self._repo()
        t = self._futtat(gy, {'dontesek/uj/pr-a.md': '| DT-F50a | egy |\n', 'dontesek/uj/pr-b.md': '| DT-F50a | ketto |\n'})
        self.assertTrue(any('kétszer' in x.reszlet for x in t))


class E26HelyorzoUtkozesTeszt(E26Teszt):
    """F0.71: a 2026-11-30-i eset (DT-F0a: ket PR ugyanazt a helyorzot hasznalta, a szamkiosztas egy szamot adott)."""

    def _agak(self, ag_valtozas, fo_valtozas, mas_prok=None, fo_elobb=None, beolvaszt=False):
        """Alap commit; az `ag` ebbol agazik (ag_valtozas), a `main` kozben tovabblep (fo_valtozas).
        `fo_elobb`: a main EZ a valtozasa mar az agazas elott megvolt (az `ag` leagazasa elott)."""
        gy = self._repo()
        if fo_elobb:
            regi_gy = K.ROOT, SZ.ROOT
            K.ROOT = SZ.ROOT = gy
            try:
                for nev, szoveg in fo_elobb.items():
                    os.makedirs(os.path.dirname(os.path.join(gy, nev)), exist_ok=True)
                    with open(os.path.join(gy, nev), 'ab') as f:
                        f.write(szoveg.encode('utf-8'))
                _git(gy, 'add', '-A')
                _git(gy, 'commit', '-q', '-m', 'main az agazas elott')
            finally:
                K.ROOT, SZ.ROOT = regi_gy
        _git(gy, 'branch', '-M', 'main')
        _git(gy, 'checkout', '-q', '-b', 'ag')
        regi = K.ROOT, SZ.ROOT
        K.ROOT = SZ.ROOT = gy
        try:
            def ir(valtozas, uzenet):
                for nev, szoveg in valtozas.items():
                    os.makedirs(os.path.dirname(os.path.join(gy, nev)), exist_ok=True)
                    with open(os.path.join(gy, nev), 'ab') as f:
                        f.write(szoveg.encode('utf-8'))
                _git(gy, 'add', '-A')
                _git(gy, 'commit', '-q', '-m', uzenet)
            ir(ag_valtozas, 'ag')
            _git(gy, 'checkout', '-q', 'main')
            ir(fo_valtozas, 'main tovabblep')
            alap = subprocess.check_output(['git', 'merge-base', 'main', 'ag'], cwd=gy).decode().strip()
            if beolvaszt:       # a PR kozben beolvasztja a main-t: a fej merge-base-e a main hegye
                _git(gy, 'checkout', '-q', 'ag')
                _git(gy, 'merge', '-q', '--no-edit', 'main')
                _git(gy, 'checkout', '-q', 'main')
            return SZ.e26_vegleges_szam_agon(alap, 'ag', '', 'pull_request', fo_ref='main', mas_prok=mas_prok)
        finally:
            K.ROOT, SZ.ROOT = regi

    A_UJ = {'dontesek/uj/a-pr.md': '| DT-F0a | az A PR dontese |\n'}

    def test_ugyanaz_a_helyorzo_a_main_ki_nem_osztott_fajljaban(self):
        t = self._agak({'dontesek/uj/b-pr.md': '| DT-F0a | a B PR dontese |\n'}, self.A_UJ)
        self.assertTrue(any('ki nem osztott' in x.reszlet and 'DT-F0a' in x.reszlet for x in t), t)
        self.assertTrue(all(x.szint == 'HIBA' for x in t))

    def test_hivatkozas_masik_pr_helyorzojere_a_921_eset(self):
        # F240.L8: a licenctabla sora a `DT-F0a`-ra hivatkozott, de a definicio masik PR-ban volt
        t = self._agak({'naplo.md': 'a licenc: DT-F0a dontese\n'}, self.A_UJ)
        self.assertTrue(any('hivatkozás' in x.reszlet and 'DT-F0a' in x.reszlet for x in t), t)

    def test_masik_nyitott_pr_helyorzoje(self):
        t = self._agak({'dontesek/uj/b-pr.md': '| DT-F0a | b |\n'}, {'x.md': 'x\n'}, mas_prok={898: ['DT-F0a']})
        self.assertTrue(any('#898 nyitott PR' in x.reszlet for x in t), t)
        t = self._agak({'naplo.md': 'l. DT-F0a\n'}, {'x.md': 'x\n'}, mas_prok={898: ['DT-F0a']})
        self.assertTrue(any('hivatkozás' in x.reszlet for x in t), t)

    def test_kulonbozo_helyorzo_es_sajat_hivatkozas_rendben(self):
        t = self._agak({'dontesek/uj/b-pr.md': '| DT-F0b | b |\n', 'naplo.md': 'l. DT-F0b\n'}, self.A_UJ,
                       mas_prok={5: ['DT-F0c']})
        self.assertEqual(t, [])

    def test_kihagy_jeloles_es_nincs_mas_helyorzo(self):
        t = self._agak({'naplo.md': 'pelda DT-F0a <!-- szamkiosztas-kihagy -->\n'}, self.A_UJ)
        self.assertEqual(t, [])
        # a main-en mar allo (regi, arva) nevre hivatkozni nem uj hiba
        t = self._agak({'naplo.md': 'l. DT-F0a\n'}, {'x.md': 'regi DT-F0a hivatkozas\n'})
        self.assertEqual(t, [])

    # D49 (A): a main-beli hivatkozas jogos, ha a nyitott PR-ra mutat (a #820 / DT-F239a eset). A korabbi
    # `test_valodi_sorrend_arva_hivatkozas_a_mainen_utana_definicio` (az agazas utan a main-re kerult hivatkozas, a PR
    # sajat fajljaban definicio) EZT az esetet bukatta; a D49 szerint mostantol jogos (a #904 -> #913 kozos nevu
    # esete a masik nyitott PR-ral es az agazaskor mar allo hivatkozassal szemben marad HIBA).
    B_UJ = {'dontesek/uj/b-pr.md': '| DT-F0a | a B PR dontese |\n'}
    FO_HIV = {'licenc.md': 'DT-F0a dontese szerint\n'}

    def test_d49_main_hivatkozas_a_nyitott_pr_helyorzojere_rendben(self):
        self.assertEqual(self._agak(self.B_UJ, self.FO_HIV), [])
        # nyitott/uj es N-helyorzo is
        self.assertEqual(self._agak({'nyitott/uj/b-pr.md': '- **N-F0a -- x**\n'}, {'licenc.md': 'l. N-F0a\n'}), [])

    def test_d49_main_beolvasztasa_utan_is_rendben(self):
        self.assertEqual(self._agak(self.B_UJ, self.FO_HIV, beolvaszt=True), [])

    def test_d49_az_agazaskor_mar_allo_hivatkozas_hiba(self):
        t = self._agak(self.B_UJ, {'x.md': 'x\n'}, fo_elobb=self.FO_HIV)
        self.assertTrue(any('a main-en már áll' in x.reszlet for x in t), t)

    def test_d49_a_main_ki_nem_osztott_definicioja_tovabbra_hiba(self):
        t = self._agak(self.B_UJ, {**self.A_UJ, **self.FO_HIV})
        self.assertTrue(any('ki nem osztott' in x.reszlet and 'DT-F0a' in x.reszlet for x in t), t)

    def test_d49_masik_nyitott_pr_helyorzoje_tovabbra_hiba(self):
        t = self._agak(self.B_UJ, self.FO_HIV, mas_prok={898: ['DT-F0a']})
        self.assertTrue(any('#898 nyitott PR' in x.reszlet for x in t), t)

    def test_d49_a_definicio_a_vegleges_main_fajlban_nem_sajat_pr_fajl(self):
        # a PR a helyorzot a fo DONTESEK.md-ben definialja (nem `dontesek/uj/`): a kivetel nem vonatkozik ra
        t = self._agak({'DONTESEK.md': '| DT-F0a | b |\n'}, self.FO_HIV)
        self.assertTrue(any('a main-en már áll' in x.reszlet for x in t), t)

    def test_d49_vegleges_szam_agon_tovabbra_hiba(self):
        t = self._agak({'DONTESEK.md': '| DT6 | #50 |\n'}, self.FO_HIV)
        self.assertTrue(any('új végleges azonosító: DT6' in x.reszlet for x in t), t)

    def test_valodi_sorrend_uj_arva_hivatkozas_definicio_nelkul(self):
        # #904: a PR hozzaadott soraban a `DT-F0a` sehol nincs definialva
        t = self._agak({'licenc.md': 'DT-F0a dontese szerint\n'}, {'x.md': 'x\n'})
        self.assertTrue(any('nincs definíciója' in x.reszlet for x in t), t)


class E26MainBefesulesTeszt(unittest.TestCase):
    """F241: gyujtoagra meno PR, amely a main-t fesuli be (a #1532 esete): a mainrol jovo vegleges szam nem uj, az agon
    kezzel irt igen."""

    FO_UJ = {'DONTESEK.md': '| DT6 | #60 |\n', 'NYITOTT_FELADATOK.md': '* **N20 -- uj tetel.**\n',
             'naplo.md': 'l. DT6 es N20\n'}
    _repo = E26Teszt._repo

    def _gyujto(self, pr_valtozas=None, befesul=True, fo_uj=None, fo_ref='main'):
        """`gyujto` az alapcommitbol; a main tovabblep (vegleges szamok); a `pr` a gyujtobol agazik, befesuli a main-t,
        es `pr_valtozas`-t ir. Alap: a gyujto hegye."""
        gy = self._repo()
        _git(gy, 'branch', '-M', 'main')

        def ir(valtozas, uzenet):
            for nev, szoveg in valtozas.items():
                os.makedirs(os.path.dirname(os.path.join(gy, nev)), exist_ok=True)
                with open(os.path.join(gy, nev), 'ab') as f:
                    f.write(szoveg.encode('utf-8'))
            _git(gy, 'add', '-A')
            _git(gy, 'commit', '-q', '-m', uzenet)
        _git(gy, 'checkout', '-q', '-b', 'gyujto')
        ir({'gyujto.md': 'sajat munka\n'}, 'gyujto')
        _git(gy, 'checkout', '-q', 'main')
        ir(self.FO_UJ if fo_uj is None else fo_uj, 'main: szamkiosztas')
        _git(gy, 'checkout', '-q', '-b', 'pr', 'gyujto')
        if befesul:
            _git(gy, 'merge', '-q', '--no-edit', 'main')
        if pr_valtozas:
            ir(pr_valtozas, 'pr')
        regi = K.ROOT, SZ.ROOT
        K.ROOT = SZ.ROOT = gy
        try:
            return SZ.e26_vegleges_szam_agon('gyujto', 'pr', '', 'pull_request', fo_ref=fo_ref)
        finally:
            K.ROOT, SZ.ROOT = regi

    def test_a_mainrol_jovo_szam_nem_talalat(self):
        self.assertEqual(self._gyujto(), [])
        # a befesult szamra a PR maga is hivatkozhat
        self.assertEqual(self._gyujto({'sajat.md': 'l. DT6, N20\n'}), [])

    def test_main_ref_nelkul_a_szigorubb_irany(self):
        t = self._gyujto(fo_ref=None)
        self.assertTrue(any('új végleges azonosító: DT6' in x.reszlet for x in t), t)

    def test_befesules_mellett_kezzel_irt_szam_hiba(self):
        t = self._gyujto({'DONTESEK.md': '| DT7 | kezzel |\n', 'NYITOTT_FELADATOK.md': '* **N21 -- kezzel.**\n'})
        szovegek = ' '.join(x.reszlet for x in t)
        for var in ('új végleges azonosító: DT7', 'új végleges azonosító: N21', 'a DT7 szám', 'a N21 szám'):
            self.assertIn(var, szovegek)
        self.assertNotIn('DT6', szovegek)
        self.assertNotIn('N20', szovegek)
        self.assertTrue(all(x.szint == 'HIBA' for x in t))

    def test_befesult_szam_masodik_kezi_definicioja_hiba(self):
        t = self._gyujto({'DONTESEK.md': '| DT6 | masik dontes, kezzel |\n'})
        self.assertEqual([x.reszlet.split('.')[0] for x in t], ['új végleges azonosító: DT6'])

    def test_be_nem_fesult_main_szam_kezzel_irva_hiba(self):
        # a DT6 a main hegyen megvan, de az ag nem fesulte be: a sor az agon kezzel irt
        t = self._gyujto({'DONTESEK.md': '| DT6 | kezzel |\n'}, befesul=False)
        self.assertTrue(any('új végleges azonosító: DT6' in x.reszlet for x in t), t)

    def test_a_mainen_archivalt_n_szam_nem_talalat(self):
        t = self._gyujto(fo_uj={'archivum/NYITOTT_FELADATOK_lezart.md': '* N40 - lezart\n', 'naplo.md': 'l. N40\n'})
        self.assertEqual(t, [])


class KiosztasUtkozesTeszt(unittest.TestCase):
    def _kis_fajl(self, gy, nev, szoveg):
        os.makedirs(os.path.join(gy, 'dontesek', 'uj'), exist_ok=True)
        with open(os.path.join(gy, 'dontesek', 'uj', nev), 'wb') as f:
            f.write(szoveg.encode('utf-8'))

    def test_ketszer_definialt_helyorzo_megall_es_nem_ir(self):
        with _Gyoker() as gy:
            self._kis_fajl(gy, 'a.md', '| DT-F77a | egy |\n')
            self._kis_fajl(gy, 'b.md', '| DT-F77a | ketto |\n')
            elotte = _olvas(gy, 'DONTESEK.md')
            self.assertEqual(SK.uj_fajl_utkozesek(gy), [('DT-F77a', ['dontesek/uj/a.md', 'dontesek/uj/b.md'])])
            ki = subprocess.run([sys.executable, os.path.join(_ESZKOZOK, 'szamkiosztas.py'), '--ir', '--gyoker', gy],
                                capture_output=True)
            self.assertEqual(ki.returncode, 2)
            self.assertIn('DT-F77a', ki.stderr.decode('utf-8'))
            self.assertEqual(_olvas(gy, 'DONTESEK.md'), elotte)
            self.assertTrue(os.path.exists(os.path.join(gy, 'dontesek', 'uj', 'a.md')))

    def test_egy_definicio_nem_utkozes(self):
        with _Gyoker() as gy:
            self._kis_fajl(gy, 'a.md', '| DT-F77a | egy |\n')
            self.assertEqual(SK.uj_fajl_utkozesek(gy), [])


if __name__ == '__main__':
    unittest.main(verbosity=2)
