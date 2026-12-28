#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: a `proba_beiras.py` félbeszakadt beírásnál hangosan szól (a független ellenőr 11. tétele), és az egymást átfedő
foltok sem az előfeltételeknél, sem az alkalmazásnál nem mennek át (mind vagy semmi).

Ideiglenes repóban fut, a foltok és a beírás lépései helyettesítve; a repóba nem ír.

    python naplok/BEOLVASZTAS/tobbi/teszt_proba_beiras.py
"""
import contextlib
import hashlib
import io
import os
import re
import shlex
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proba_beiras as P  # noqa: E402


class UresKiuritesiLista(unittest.TestCase):
    """Üres kiürítési listánál a lánc kimarad (se napló, se kiegészítő, se utómérés); egyetlen sornál minden lépése lefut."""

    def lepesek(self, urit):
        hivas = []
        with mock.patch.object(P, 'moduljai', lambda g: (None, None, None)), mock.patch.object(P, 'bajt', lambda g, rel: b'x\n'), \
                mock.patch.object(P, 'lsj_strongok', lambda g: [['G0001'], urit]), mock.patch.object(P, 'git', lambda g, *a: b'0'), \
                mock.patch.object(P, 'kiurit', lambda *a: hivas.append('kiurit')), \
                mock.patch.object(P, 'kieg', lambda M, g, lanc, *a, **k: hivas.append('kieg ' + lanc)), \
                mock.patch.object(P, 'futtat', lambda g, *a: hivas.append(' '.join(a))), \
                mock.patch.multiple(P, beolvaszt=mock.DEFAULT, valtozas_beir=mock.DEFAULT, modul_hashek=mock.DEFAULT, elotag_javitas=mock.DEFAULT,
                                    ir_bajt=mock.DEFAULT, jav_cella_egyezes=mock.DEFAULT, foltok_git=mock.Mock(return_value=mock.Mock(returncode=0))), \
                contextlib.redirect_stdout(io.StringIO()) as ki:
            P.beir('g', [])
            P.ellenoriz('g')
        return hivas, ki.getvalue()

    def test_ures_lista_kimarad(self):
        hivas, ki = self.lepesek([])
        self.assertFalse([x for x in hivas if 'kiurit' in x or 'lsj_uritett' in x], hivas)
        self.assertIn('kieg lsj', hivas)
        self.assertIn('eszkozok/teszt_sornaplok.py', hivas)
        self.assertIn('LSJ-kiürítés: 0 cella, elutasított: 0', ki)

    def test_egy_sornal_minden_lepes_fut(self):
        hivas, _ki = self.lepesek(['G0002'])
        self.assertIn('kiurit', hivas)
        self.assertIn('kieg lsj_uritett', hivas)
        self.assertTrue([x for x in hivas if 'utomeres naplok/BEOLVASZTAS/lsj_uritett/naplo.tsv' in x], hivas)


class FelbeszakadtBeiras(unittest.TestCase):
    def setUp(self):
        self._d = tempfile.TemporaryDirectory()
        self.addCleanup(self._d.cleanup)
        self.g = self._d.name
        self.ir('a.tsv', 'eredeti\n')
        for argv in (['init', '-q'], ['config', 'core.autocrlf', 'false'], ['add', '-A'],
                     ['-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'alap']):
            self.git(*argv)

    def git(self, *argv):
        return subprocess.run(['git', '-C', self.g] + list(argv), check=True, capture_output=True).stdout.decode()

    def ir(self, rel, szoveg):
        os.makedirs(os.path.dirname(os.path.join(self.g, rel)) or self.g, exist_ok=True)
        with open(os.path.join(self.g, rel), 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def fut(self, beir):
        """A `main` az előfeltételek és a lépések helyettesítésével. -> (kilépési kód vagy a kivétel neve, stderr)."""
        err = io.StringIO()
        with mock.patch.object(P, 'elofeltetelek', lambda g, fent: []), mock.patch.object(P, 'beir', beir), \
                mock.patch.object(P, 'ellenoriz', lambda g: None), contextlib.redirect_stderr(err), \
                contextlib.redirect_stdout(io.StringIO()):
            try:
                kod = P.main(['--gyoker', self.g, '--ir'])
            except BaseException as e:          # a régi kód átengedte: ezt is mérni kell
                kod = type(e).__name__
        return kod, err.getvalue()

    def felbe(self, kivetel):
        def beir(g, foltok):
            self.ir('a.tsv', 'fel\n')
            self.ir('naplo/uj.tsv', 'uj\n')
            raise kivetel
        return beir

    def test_barmely_kivetelnel_figyelmeztet_es_visszaallithato(self):
        for kivetel in (P.Allj('5 elutasított sor'), RuntimeError('váratlan'), KeyboardInterrupt()):
            with self.subTest(type(kivetel).__name__):
                kod, err = self.fut(self.felbe(kivetel))
                self.assertEqual(kod, 1, err)
                self.assertIn('A FA FÉLIG ÍRT', err)
                parancsok = [shlex.split(s) for s in re.findall(r'^\s*(git -C .*)$', err, re.M)]
                self.assertEqual(len(parancsok), 2, err)
                for p in parancsok:
                    subprocess.run(p, check=True, capture_output=True)
                self.assertEqual(self.git('status', '--porcelain', '-uall'), '')

    def test_iras_elotti_megallasnal_nincs_felig_irt(self):
        def beir(g, foltok):
            raise P.Allj('a folt nem illik')
        kod, err = self.fut(beir)
        self.assertEqual(kod, 1)
        self.assertIn('a fa nem változott', err)
        self.assertNotIn('FÉLIG ÍRT', err)

    def test_nem_tiszta_fan_nem_ir(self):
        self.ir('a.tsv', 'kézi módosítás\n')
        hivas = []
        kod, err = self.fut(lambda g, foltok: hivas.append(g))
        self.assertEqual((kod, hivas), (1, []), err)
        self.assertIn('csak tiszta', err)
        self.assertNotIn('git -C', err, 'nem ajánlhatja a kézi módosítás eldobását')


class FoltokFent(unittest.TestCase):
    """`--foltok-fent` (F241-KI23.26): folt nem alkalmazódik, de a két kötelező tanúsor hiánya megállít."""

    def test_a_ket_tanusor_a_faban(self):
        with tempfile.TemporaryDirectory() as g:
            for nev, sorok in (('mert_tanuk.tsv', 'nev\tcsalad\nPERSEUS_XML\tperseus\n'), ('tanuk.tsv', 'nev\tcsalad\n')):
                P.ir_bajt(g, 'eszkozok/beolvaszto/' + nev, sorok.encode('utf-8'))
            self.assertEqual(P.tanusorok_hianya_a_faban(g), ['LXX_OS'])
            P.ir_bajt(g, 'eszkozok/beolvaszto/tanuk.tsv', 'nev\tcsalad\nLXX_OS\tlxx\n'.encode('utf-8'))
            self.assertEqual(P.tanusorok_hianya_a_faban(g), [])

    def test_a_kapcsolo_atmegy(self):
        kapott = []

        def elof(g, fent):
            kapott.append(fent)
            return []
        with mock.patch.object(P, 'elofeltetelek', elof), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual([P.main([]), P.main(['--foltok-fent'])], [0, 0])
        self.assertEqual(kapott, [False, True])


class JavitosorValtozas(unittest.TestCase):
    """A módosuló javítósor csak a lista `regi_sor_hash` sorára írható."""

    def setUp(self):
        self._d = tempfile.TemporaryDirectory()
        self.addCleanup(self._d.cleanup)
        self.g = self._d.name
        self.ir(P.LSJ_JAV, '# megj\nstrong\ttipus\tmodul_hash\nG0001\tnincs_szocikk\ta\n')

    ir = FelbeszakadtBeiras.ir

    def lista(self, regi_sor):
        h = hashlib.sha1(regi_sor.encode('utf-8')).hexdigest()
        self.ir(P.VALTOZAS, 'strong\ttipus\tmodul_hash\tregi_sor_hash\nG0001\tperseus_csere\tb\t%s\n' % h)

    def test_egyezo_sorra_ir(self):
        self.lista('G0001\tnincs_szocikk\ta')
        with contextlib.redirect_stdout(io.StringIO()):
            P.valtozas_beir(self.g)
        self.assertIn(b'G0001\tperseus_csere\tb\n', P.bajt(self.g, P.LSJ_JAV))

    def test_elteresnel_megall(self):
        self.lista('G0001\tnincs_szocikk\tmas')
        elotte = P.bajt(self.g, P.LSJ_JAV)
        with self.assertRaisesRegex(P.Allj, 'regi_sor_hash'):
            P.valtozas_beir(self.g)
        self.assertEqual(P.bajt(self.g, P.LSJ_JAV), elotte)


class AtfedoFoltok(unittest.TestCase):
    """Két folt ugyanazt a sort írja: külön-külön mindkettő illik, együtt nem. A repó a vezérszkript előfeltételeinek
    a minimumát hordozza; a lista- és tartalomellenőrzések helyettesítve."""

    def setUp(self):
        self._d = tempfile.TemporaryDirectory()
        self.addCleanup(self._d.cleanup)
        self.g = os.path.join(self._d.name, 'repo')
        os.makedirs(self.g)
        self.ir('a.txt', 'elso\nmasodik\nharmadik\n')
        self.ir(P.LSJ, 'Strong_padded\t%s\n' % P.LSJ_MEZO)
        self.ir(P.VM_JAV, 'fej\n' + 'x\n' * P.VM_DB)
        for argv in (['init', '-q'], ['config', 'core.autocrlf', 'false'], ['add', '-A'],
                     ['-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'alap']):
            self.git(*argv)
        self.foltok = []
        for n, szoveg in enumerate(('egyik', 'masik'), 1):
            self.ir('a.txt', 'elso\n%s\nharmadik\n' % szoveg)
            rel = '%s/folt/%d.patch' % (P.T, n)
            self.ir(rel, self.git('diff', '--', 'a.txt'))
            self.git('checkout', '-q', 'a.txt')
            self.foltok.append(P.ut(self.g, rel))
        self.git('add', '-A')
        self.git('-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'foltok')

    git = FelbeszakadtBeiras.git
    ir = FelbeszakadtBeiras.ir

    def tartalom(self):
        with open(os.path.join(self.g, 'a.txt'), encoding='utf-8') as f:
            return f.read()

    def test_az_elofeltetel_kiszuri_az_atfedest(self):
        for p in self.foltok:                       # egyenként mindkettő illik: az átfedés a hiba
            self.git('apply', '--check', p)
        hamis = mock.MagicMock()
        hamis.modul_hash = lambda s: ''
        with mock.patch.dict(sys.modules, {'lsj_forras_javit': hamis}), \
                mock.patch.object(P, 'fej_alap', lambda g, nev: ('HEAD', [])), \
                mock.patch.object(P, 'jav_sorok', lambda g: ([], {}, 0)), \
                mock.patch.object(P, 'lsj_cellak', lambda g: {}), \
                mock.patch.object(P, 'lsj_strongok', lambda g: ([], [])), \
                mock.patch.object(P, 'futtat', lambda g, *a: ''):
            with self.assertRaisesRegex(P.Allj, 'foltok nem alkalmazhatók'):
                P.elofeltetelek(self.g)

    def test_a_tanuk_folt_nev_szerint_kell(self):
        def hiba():
            hamis = mock.MagicMock()
            hamis.modul_hash = lambda s: ''
            with mock.patch.dict(sys.modules, {'lsj_forras_javit': hamis}), \
                    mock.patch.object(P, 'fej_alap', lambda g, nev: ('HEAD', [])), \
                    mock.patch.object(P, 'jav_sorok', lambda g: ([], {}, 0)), \
                    mock.patch.object(P, 'lsj_cellak', lambda g: {}), \
                    mock.patch.object(P, 'lsj_strongok', lambda g: ([], [])), \
                    mock.patch.object(P, 'futtat', lambda g, *a: ''):
                try:
                    P.elofeltetelek(self.g)
                except P.Allj as e:
                    return str(e)
            return ''
        self.assertIn('hiányzó folt: %s/folt/%s' % (P.T, P.KELL_FOLT), hiba())
        self.ir('%s/folt/%s' % (P.T, P.KELL_FOLT), '')
        self.assertNotIn('hiányzó folt', hiba())

    def test_a_tanuk_folt_tartalma_szamit(self):
        def hiba(tartalom):
            self.ir('%s/folt/%s' % (P.T, P.KELL_FOLT), tartalom)
            hamis = mock.MagicMock()
            hamis.modul_hash = lambda s: ''
            with mock.patch.dict(sys.modules, {'lsj_forras_javit': hamis}), \
                    mock.patch.object(P, 'fej_alap', lambda g, nev: ('HEAD', [])), \
                    mock.patch.object(P, 'jav_sorok', lambda g: ([], {}, 0)), \
                    mock.patch.object(P, 'lsj_cellak', lambda g: {}), \
                    mock.patch.object(P, 'lsj_strongok', lambda g: ([], [])), \
                    mock.patch.object(P, 'futtat', lambda g, *a: ''):
                try:
                    P.elofeltetelek(self.g)
                except P.Allj as e:
                    return str(e)
            return ''
        ures = hiba('')
        self.assertIn('nem adja hozzá a tanúsort: PERSEUS_XML, LXX_OS', ures)
        self.assertIn('nem adja hozzá a tanúsort: LXX_OS', hiba('+PERSEUS_XML\tperseus\n'))
        self.assertNotIn('nem adja hozzá', hiba('+PERSEUS_XML\tperseus\n+LXX_OS\tgepi\n'))
        self.assertNotIn('nem adja hozzá', hiba(self.valodi_folt()))

    def valodi_folt(self):
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'folt', P.KELL_FOLT), encoding='utf-8') as f:
            return f.read()

    def test_az_alkalmazas_mind_vagy_semmi(self):
        with mock.patch.object(P, 'moduljai', side_effect=AssertionError('a foltok után nem lett volna szabad menni')):
            with self.assertRaises(P.Allj):
                P.beir(self.g, self.foltok)
        self.assertEqual(self.tartalom(), 'elso\nmasodik\nharmadik\n', 'az első folt sem maradhat alkalmazva')
        self.assertEqual(self.git('status', '--porcelain', '-uall'), '')


if __name__ == '__main__':
    unittest.main()
