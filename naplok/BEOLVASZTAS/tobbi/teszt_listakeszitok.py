#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: a listakészítők hibánál nem üríthetik ki a beadandó listát (a független ellenőr 8. tétele).

Ideiglenes repóban futtatja a `lsj_zaras.py`, a `lxx_vak_minta.py csere` és a `lsj_potszoveg.py` szkriptet: tiszta táblán a
listák adatsorai a tároltakkal azonosak; nem commitolt táblamódosításnál (ilyen a beírt, még nem commitolt fa) a szkript
hibával áll meg, és egyetlen lista sem változik. A repóba nem ír.

    python naplok/BEOLVASZTAS/tobbi/teszt_listakeszitok.py
"""
import glob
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
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
SZKRIPTEK = ITT          # a vizsgált szkriptek mappája (a régi változat méréséhez átírható)
T = 'naplok/BEOLVASZTAS/tobbi'
LSJ = 'konkordancia/LSJ_teljes.tsv'
ESETEK = (  # (szkript + argumentum, a módosítandó tábla vagy None = a lista első táblája, a kimeneti listák)
    (('lsj_zaras.py',), LSJ, ('lsj_zaras.tsv', 'lsj_csere_irhato.tsv', 'lsj_perseus_eredmeny.tsv')),
    (('lxx_vak_minta.py', 'csere'), None, ('lxx_csere_irhato.tsv',)),
    (('lsj_potszoveg.py',), LSJ, ('lsj_potszoveg.tsv', 'lsj_potszoveg_csere.tsv')),
)


def bajt(ut):
    with open(ut, 'rb') as f:
        return f.read()


def adatsorok(b):
    return [s for s in b.decode('utf-8').split('\n') if not s.startswith('#')]


def lxx_tablak():
    """A beadandó LXX-csere táblái (ezeket nézi az `alap_commit`)."""
    sorok = adatsorok(bajt(os.path.join(ITT, 'lxx_csere_irhato.tsv')))
    i = sorok[0].split('\t').index('tabla')
    return sorted({s.split('\t')[i] for s in sorok[1:] if s})


class Listakeszitok(unittest.TestCase):
    def setUp(self):
        self._d = tempfile.TemporaryDirectory()
        self.addCleanup(self._d.cleanup)
        self.g = self._d.name
        for ut in glob.glob(os.path.join(ROOT, 'eszkozok', '*.py')):
            self.masol(ut, 'eszkozok/' + os.path.basename(ut))
        for ut in glob.glob(os.path.join(ROOT, 'eszkozok', 'beolvaszto', '*.py')):      # a `regi_proba` a sablonokat innen éri el
            self.masol(ut, 'eszkozok/beolvaszto/' + os.path.basename(ut))
        # a `regi_proba` LXX-méréséhez; nagy, ezért a próbarepóban nem követett
        nagy = ['konkordancia/TAGNT_kivonat.tsv'] + ['konkordancia/LXX_OS/' + os.path.basename(x)
                                                    for x in glob.glob(os.path.join(ROOT, 'konkordancia', 'LXX_OS', '*.tsv'))]
        for rel in nagy:
            self.masol(os.path.join(ROOT, *rel.split('/')), rel)
        with open(self.ut('.gitignore'), 'w', encoding='utf-8') as f:
            f.write(''.join(x + '\n' for x in nagy))
        for ut in glob.glob(os.path.join(ITT, '*.tsv')):
            self.masol(ut, '%s/%s' % (T, os.path.basename(ut)))
        for ut in glob.glob(os.path.join(SZKRIPTEK, '*.py')):
            self.masol(ut, '%s/%s' % (T, os.path.basename(ut)))
        for rel in ['adat/lsj_forras_javitas.tsv', LSJ] + lxx_tablak():
            self.masol(os.path.join(ROOT, *rel.split('/')), rel)
        for argv in (['init', '-q'], ['config', 'core.autocrlf', 'false'], ['add', '-A'],
                     ['-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'alap']):
            subprocess.run(['git', '-C', self.g] + argv, check=True, capture_output=True)

    def ut(self, rel):
        return os.path.join(self.g, *rel.split('/'))

    def masol(self, forras, rel):
        os.makedirs(os.path.dirname(self.ut(rel)), exist_ok=True)
        shutil.copyfile(forras, self.ut(rel))

    def fut(self, argv):
        r = subprocess.run([sys.executable, '-B', self.ut('%s/%s' % (T, argv[0]))] + list(argv[1:]), cwd=self.g,
                           capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        return r.returncode, (r.stdout + r.stderr).decode('utf-8', 'replace')

    def listak(self, nevek):
        return {n: bajt(self.ut('%s/%s' % (T, n))) for n in nevek}

    def test_tiszta_fan_a_tarolt_adatsorok(self):
        for argv, _tabla, nevek in ESETEK:
            elotte = self.listak(nevek)
            kod, ki = self.fut(argv)
            self.assertEqual(kod, 0, ki)
            for n in nevek:
                self.assertEqual(adatsorok(self.listak([n])[n]), adatsorok(elotte[n]), n)

    def test_nem_commitolt_tablanal_a_lista_nem_valtozik(self):
        for argv, tabla, nevek in ESETEK:
            with self.subTest(argv[0]):
                tabla = tabla or lxx_tablak()[0]
                eredeti = bajt(self.ut(tabla))
                with open(self.ut(tabla), 'ab') as f:
                    f.write(b'nem commitolt sor\n')
                elotte = self.listak(nevek)
                kod, ki = self.fut(argv)
                with open(self.ut(tabla), 'wb') as f:
                    f.write(eredeti)
                self.assertNotEqual(kod, 0, ki)
                self.assertIn('eltér az utolsó módosító commitban', ki)
                for n in nevek:
                    self.assertEqual(len(self.listak([n])[n]), len(elotte[n]), '%s: a lista mérete változott' % n)
                    self.assertEqual(self.listak([n])[n], elotte[n], n)


if __name__ == '__main__':
    unittest.main()
