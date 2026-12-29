#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Az `adatvedelem_tesztek.py` tesztje: hiányzó kötelező fájl buktat; a függő tétel hiánya nem buktat, de név szerint
kiíródik; a megjelenő fájl fut és buktat; a párhuzamos utómérések kimenete
a naplók sorrendjében, a saját fejlécük alatt jelenik meg."""
import io
import os
import sys
import tempfile
import unittest
from unittest import mock
from contextlib import redirect_stdout

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import adatvedelem_tesztek as A  # noqa: E402


def ir(g, rel, szoveg):
    ut = os.path.join(g, *rel.split('/'))
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)


def kotelezok(g):
    """A kötelező fájlok zöld csonkjai."""
    for t in [x for x in A.TESZTEK if x not in A.FUGGO] + [A.BEOLVASZTO]:
        ir(g, t, 'raise SystemExit(0)\n')


FUGGO = 'eszkozok/teszt_fuggo.py'
fuggovel = mock.patch.multiple(A, TESZTEK=A.TESZTEK + (FUGGO,), FUGGO=(FUGGO,))      # egy még be nem olvadt teszttel


class AdatvedelemTeszt(unittest.TestCase):
    def fut(self, g):
        ki = io.StringIO()
        with redirect_stdout(ki):
            kod = A.main(['--gyoker', g])
        return kod, ki.getvalue()

    @fuggovel
    def test_fuggo_hianya_nem_buktat_de_kiirodik(self):
        with tempfile.TemporaryDirectory() as g:
            kotelezok(g)
            kod, ki = self.fut(g)
            self.assertEqual(kod, 0, ki)
            self.assertIn('HIÁNYZIK (még nincs a fában, nem futott): %s' % FUGGO, ki)
            self.assertIn('nincs beolvasztási napló', ki)

    def test_kotelezo_hianya_buktat(self):
        for t in ('eszkozok/beolvaszto/teszt_beolvaszto.py', 'eszkozok/teszt_versmegf_javitas.py',
                  'eszkozok/minoseg/teszt_minoseg.py', 'eszkozok/beolvaszto/beolvaszt.py'):
            with tempfile.TemporaryDirectory() as g:
                kotelezok(g)
                os.remove(os.path.join(g, *t.split('/')))
                kod, ki = self.fut(g)
                self.assertEqual(kod, 1, (t, ki))
                self.assertIn('BUKOTT: hiányzó kötelező fájl: %s' % t, ki)

    @fuggovel
    def test_megjeleno_teszt_fut_es_buktat(self):
        with tempfile.TemporaryDirectory() as g:
            kotelezok(g)
            ir(g, FUGGO, 'raise SystemExit(0)\n')
            self.assertEqual(self.fut(g)[0], 0)
            ir(g, FUGGO, 'raise SystemExit(3)\n')
            kod, ki = self.fut(g)
            self.assertEqual(kod, 1, ki)
            self.assertIn('BUKOTT: %s' % FUGGO, ki)

    def test_utomeres_naplonkent_fut_es_buktat(self):
        with tempfile.TemporaryDirectory() as g:
            kotelezok(g)
            ir(g, A.BEOLVASZTO, "import sys\nraise SystemExit(1 if sys.argv[1:3] == ['utomeres', "
                                "'naplok/BEOLVASZTAS/rossz/naplo.tsv'] else 0)\n")
            kod, ki = self.fut(g)
            self.assertEqual(kod, 0, ki)
            self.assertIn('nincs beolvasztási napló', ki)
            ir(g, 'naplok/BEOLVASZTAS/jo/naplo.tsv', 'x\n')
            self.assertEqual(self.fut(g)[0], 0)
            ir(g, 'naplok/BEOLVASZTAS/rossz/naplo.tsv', 'x\n')
            kod, ki = self.fut(g)
            self.assertEqual(kod, 1, ki)
            self.assertIn('BUKOTT: utómérés: naplok/BEOLVASZTAS/rossz/naplo.tsv', ki)

    def utomero_csonk(self, g, naplok):
        """Kötelező csonkok; az utómérés a napló mappaneve szerint vár, ír az stdout-ra és a stderr-re, és bukik."""
        kotelezok(g)
        ir(g, A.BEOLVASZTO, "import sys, time\n"
                            "nev = sys.argv[2].split('/')[-2]\n"
                            "time.sleep(1 if nev.startswith('a') else 0)\n"
                            "print('ki', nev)\n"
                            "print('hiba', nev, file=sys.stderr)\n"
                            "raise SystemExit(1 if 'rossz' in nev else 0)\n")
        for n in naplok:
            ir(g, 'naplok/BEOLVASZTAS/%s/naplo.tsv' % n, 'x\n')

    def test_utomeres_kimenete_a_naplok_sorrendjeben_a_stderrel(self):
        with tempfile.TemporaryDirectory() as g:
            self.utomero_csonk(g, ('a_lassu', 'b', 'c'))
            with mock.patch.object(A.os, 'cpu_count', return_value=4):
                kod, ki = self.fut(g)
            self.assertEqual(kod, 0, ki)
            vart = ''.join('== utómérés: naplok/BEOLVASZTAS/%s/naplo.tsv\nki %s\nhiba %s\n' % (n, n, n)
                           for n in ('a_lassu', 'b', 'c'))
            self.assertIn(vart, ki.replace('\r\n', '\n'))

    def test_ket_bukas_mindket_nevvel_es_a_tobbi_is_lefut(self):
        with tempfile.TemporaryDirectory() as g:
            self.utomero_csonk(g, ('a_rossz', 'b', 'c_rossz', 'd'))
            kod, ki = self.fut(g)
            self.assertEqual(kod, 1, ki)
            self.assertEqual([x for x in ki.splitlines() if x.startswith('BUKOTT: ')],
                             ['BUKOTT: utómérés: naplok/BEOLVASZTAS/%s/naplo.tsv' % n for n in ('a_rossz', 'c_rossz')])
            for n in ('a_rossz', 'b', 'c_rossz', 'd'):
                self.assertIn('ki %s' % n, ki)

    def test_archivum_nelkul_csak_a_githubon(self):
        with tempfile.TemporaryDirectory() as g:
            kotelezok(g)
            ir(g, 'naplok/BEOLVASZTAS/jo/naplo.tsv', 'x\n')
            for ertek, vart in (('true', True), ('', False)):
                with mock.patch.dict(os.environ, GITHUB_ACTIONS=ertek):
                    parancs = A.lepesek(g)[0][-1][1]
                self.assertEqual(parancs[1:], ['utomeres', 'naplok/BEOLVASZTAS/jo/naplo.tsv'] + ['--archivum-nelkul'] * vart)


if __name__ == '__main__':
    unittest.main(verbosity=1)
