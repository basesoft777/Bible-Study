#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F241-KI23.20: a `zarolista.py` tesztje kis, mesterséges lánccal (tételenként egy átmenő és egy bukó próba)."""
import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zarolista as Z  # noqa: E402

# hamis eszközök: a viselkedést a `allapot/` alatti jelzőfájlok adják
BEOLVASZT = """import os, sys
nelkul = '--archivum-nelkul' in sys.argv
jel = 'allapot/utomeres_nelkul' if nelkul else 'allapot/utomeres'
print('HIBA: 1' if os.path.exists(jel) else 'RENDBEN')
sys.exit(1 if os.path.exists(jel) else 0)
"""
KAPU = """import os, sys
sys.exit(1 if os.path.exists('allapot/kapu') else 0)
"""
OLVASO = """import os, sys
n = 2 if os.path.exists('allapot/romlas') else 0
print('romlott hely: %d' % n)
sys.exit(1 if n else 0)
"""
TESZT = """import os, sys
# a `proba_tabla` táblát olvassa
if __name__ == '__main__':
    sys.exit(1 if os.path.exists('allapot/teszt') else 0)
"""
LEIRAS = {'mappa': 'naplok/BEOLVASZTAS/proba', 'tablak': ['adat/proba_tabla.tsv'],
          'tesztek': ['eszkozok/teszt_sajat.py'], 'olvaso': None}


def ir(gyoker, rel, szoveg=''):
    ut = os.path.join(gyoker, *rel.split('/'))
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)


class Proba(unittest.TestCase):
    def setUp(self):
        self._d = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(self._d.cleanup)
        self.g = self._d.name
        ir(self.g, '.gitignore', 'allapot/\n')
        ir(self.g, 'eszkozok/beolvaszto/beolvaszt.py', BEOLVASZT)
        ir(self.g, 'eszkozok/beolvaszto/tanuk.tsv', 'SEFARIA_BDB\tgepi\tx\tmappa\tallapot/sefaria\n')
        ir(self.g, 'eszkozok/push_elott.py', KAPU)
        ir(self.g, 'eszkozok/teszt_sajat.py', TESZT)
        ir(self.g, 'eszkozok/teszt_emlito.py', TESZT)
        ir(self.g, 'eszkozok/teszt_idegen.py', 'import sys\n')
        ir(self.g, 'eszkozok/modul_x.py', 'A = 1\n')
        ir(self.g, 'eszkozok/teszt_modulos.py', 'import modul_x\n')
        ir(self.g, 'naplok/BEOLVASZTAS/proba/naplo.tsv', Z.NAPLO_CIM + ' | lanc=proba\n')
        ir(self.g, 'naplok/BEOLVASZTAS/proba/olvaso_osszevet.py', OLVASO)
        ir(self.g, 'adat/proba_tabla.tsv', 'a\n1\n')
        for c in (['init', '-q'], ['add', '-A'], ['-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'alap']):
            subprocess.run(['git', '-C', self.g] + c, check=True, capture_output=True)
        ir(self.g, 'allapot/sefaria/a.json', '[]')
        ir(self.g, 'adat/proba_tabla.tsv', 'a\n2\n')
        os.environ.pop('PARDES_TANU_BDB', None)

    def futas(self, *kapcsolok, leiras=LEIRAS):
        ki = io.StringIO()
        with mock.patch.dict(Z.LANCOK, {'proba': leiras}), contextlib.redirect_stdout(ki):
            kod = Z.main(['proba', '--gyoker', self.g, '--alap', 'HEAD', '--helyi'] + list(kapcsolok))
        return kod, ki.getvalue()

    def sor(self, ki, resz):
        return [s for s in ki.splitlines() if resz in s][0]

    def test_minden_atmegy(self):
        kod, ki = self.futas()
        self.assertEqual(kod, 0, ki)
        self.assertIn('ÖSSZESÍTŐ: ÁTMENT', ki)

    def test_bukasok(self):
        for jel, tetel in (('utomeres', 'utómérés, archívummal'), ('utomeres_nelkul', '--archivum-nelkul'),
                           ('teszt', 'teszt_sajat.py'), ('romlas', 'olvasói összevetés'), ('kapu', 'gyors kapu')):
            with self.subTest(jel):
                ir(self.g, 'allapot/' + jel)
                kod, ki = self.futas()
                os.remove(os.path.join(self.g, 'allapot', jel))
                self.assertEqual(kod, 1, ki)
                self.assertTrue(self.sor(ki, tetel).startswith(Z.BUKOTT), ki)

    def test_kapu_nelkul_reszleges(self):
        kod, ki = self.futas('--kapu-nelkul')
        self.assertEqual(kod, 1, ki)
        self.assertIn('ÖSSZESÍTŐ: RÉSZLEGES', ki)

    def test_nem_merheto(self):
        os.remove(os.path.join(self.g, 'allapot', 'sefaria', 'a.json'))
        os.remove(os.path.join(self.g, 'naplok', 'BEOLVASZTAS', 'proba', 'olvaso_osszevet.py'))
        kod, ki = self.futas(leiras=dict(LEIRAS, tesztek=['eszkozok/teszt_nincs_*.py']))
        self.assertEqual(kod, 1, ki)
        for t in ('utómérés, archívummal', 'olvasói összevetés', 'teszt_nincs_'):
            self.assertTrue(self.sor(ki, t).startswith(Z.NEM_MERHETO), ki)

    def test_naplo_nelkul(self):
        os.remove(os.path.join(self.g, 'naplok', 'BEOLVASZTAS', 'proba', 'naplo.tsv'))
        kod, ki = self.futas()
        self.assertEqual(kod, 1, ki)
        self.assertTrue(self.sor(ki, '--archivum-nelkul').startswith(Z.NEM_MERHETO), ki)

    def test_teszt_kivalasztas(self):
        futok, hianyzo = Z.tesztek(self.g, LEIRAS, ['eszkozok/modul_x.py'])
        self.assertEqual(futok, ['eszkozok/teszt_emlito.py', 'eszkozok/teszt_modulos.py', 'eszkozok/teszt_sajat.py'])
        self.assertEqual(hianyzo, [])

    def test_helyi_megallas(self):
        self.assertTrue(Z.helyben_megall(False, 'nt'))
        self.assertFalse(Z.helyben_megall(True, 'nt'))
        self.assertFalse(Z.helyben_megall(False, 'posix'))

    def test_bdb_romlas(self):
        o = Z.osszevet_modul(Z.ROOT)

        class Hiv:
            def refs(self, t):
                return o.collections.Counter(w for w in t.split() if ':' in w)

            def jo(self, strong, q):
                return True
        tanu = {o.mss('אבג')}.__contains__
        f = lambda a, b: Z.romlas(o, 'H0001', a, b, Hiv(), tanu)  # noqa: E731
        self.assertEqual(f('אבג 1:1', 'אבג 1:1 uj'), [])
        self.assertEqual(f('אבג 1:1', 'אבג 2:2'), [])
        self.assertTrue(f('אבג 1:1', 'דהו 1:1'))
        self.assertTrue(f('אבג 1:1', 'אבג'))
        self.assertTrue(f('x', 'x […]'))
        self.assertTrue(f('x', None))

    def test_bdb_erintett(self):
        with tempfile.TemporaryDirectory() as d:
            for g, x in (('a', 'r'), ('b', 'R')):
                ir(os.path.join(d, g), 'adat/bdb_szakaszok.tsv', 'strong\tszoveg\nH1\t%s\nH2\ts\n' % x)
            a, b = os.path.join(d, 'a'), os.path.join(d, 'b')
            self.assertEqual(Z.bdb_erintett(a, b), ['H1'])
            ir(b, 'eszkozok/bdb_tagolas.py', 'A = 1\n')
            self.assertEqual(Z.bdb_erintett(a, b), ['H1', 'H2'])


if __name__ == '__main__':
    unittest.main()
