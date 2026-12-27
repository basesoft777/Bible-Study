#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_ismert.py — a nyolcadik beírás beírója (beir_ismert.py) eldobható kis fán (F241-KI23.26).

    python naplok/BEOLVASZTAS/foproba/teszt_ismert.py

A fa a munkafa néhány fájljának másolata; a KI16.8 listái a rögzített fejről jönnek (`git show`), nélküle a teszt kimarad."""
import contextlib
import io
import os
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
sys.path.insert(0, ITT)
import beir_ismert as I  # noqa: E402
import proza_allitas  # noqa: E402,F401  (az egysegek.py kimenet-átállítása a tesztben ne fusson)

PROZA = 'f8d33a9df'
FEJ = '\t'.join(('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia'))
HAM, ELOF = 'motivumok/HAMART-001.md', 'adat/elofordulasok.tsv'
ZART = 'strong\tsorszam\titelet\tszoveg_hash\nH2403\t13\tfolytatas\tx\n'


def git_show(ut):
    r = subprocess.run(['git', '-C', I.GY, 'show', ut], capture_output=True)
    return r.stdout.decode('utf-8') if not r.returncode else None


@unittest.skipUnless(git_show(PROZA + ':naplok/KI16_8_ELOKESZITES/allitasok.tsv'), 'a próza rögzített feje nincs a repóban')
class Beiro(unittest.TestCase):

    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)
        for x in (HAM, 'motivumok/ISTENTISZT-001.md', ELOF, 'adat/motivumok.tsv', 'adat/vers_szabaly_pont.tsv'):
            self.ir(x, git_show('HEAD:' + x))
        for x in ('allitasok.tsv', 'javasolt_mondatok.tsv', 'proza_forras_bemenet.tsv', 'egysegek.py'):
            self.ir('naplok/KI16_8_ELOKESZITES/' + x, git_show('%s:naplok/KI16_8_ELOKESZITES/%s' % (PROZA, x)))
        self.ir(I.ZART, ZART)
        self.ir('adat/bdb_szakaszok.tsv', 'strong\tsorszam\tszoveg\n')
        vart = I.LM.vart                # a próba listája nem az éles: a várt sorszáma itt kitöltetlen
        I.LM.vart = lambda: {I.LISTA['elotte']: 'ISMERT_SOROK'}
        self.addCleanup(setattr, I.LM, 'vart', vart)

    def ir(self, rel, szoveg):
        ut = os.path.join(self.d.name, *rel.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg)

    def olvas(self, rel):
        with open(os.path.join(self.d.name, *rel.split('/')), encoding='utf-8', newline='') as f:
            return f.read()

    def fut(self, *sorok, argv=('--ir',), mikor='elotte'):
        self.ir(I.LISTA[mikor], '\n'.join([FEJ] + ['\t'.join(x + ('',) * (10 - len(x))) for x in sorok]) + '\n')
        ki = io.StringIO()
        with contextlib.redirect_stdout(ki):
            kod = I.main(['--gyoker', self.d.name, '--mikor', mikor] + list(argv))
        return kod, ki.getvalue()

    def test_harom_ut(self):
        """Táblasor és szótári sor: az előbbi beíródik, az utóbbi csak a külön cserefájlba kerül."""
        sz = os.path.join(self.d.name, 'szotari.tsv')
        szotari = ('adat/bdb_szakaszok.tsv', 'strong=H8034|sorszam=9', 'szoveg', '1/1', 'Isa 56:5', 'Isa 56:6')
        kod, ki = self.fut((ELOF, 'id=HAMART-001|igehely=Ézs 24:5-6', 'funkcio', '1/1', 'más átok-szóval', 'más átok-szóval, próba'),
                           szotari, argv=('--ir', '--szotari-ki', sz))
        self.assertEqual(kod, 0, ki)
        self.assertIn('csere: 2, táblasor: 1, próza: 0, szótári: 1, pótlás: 0, hiba: 0', ki)
        self.assertIn('más átok-szóval, próba', self.olvas(ELOF))
        self.assertEqual(self.olvas('szotari.tsv').split('\n')[1].split('\t')[:6], list(szotari))
        self.assertEqual(self.olvas('adat/bdb_szakaszok.tsv'), 'strong\tsorszam\tszoveg\n')

    def test_itelet_nelkuli_mondat_megallit(self):
        """A `kapcsolodas` új mondata ítélet nélkül megállít; a pótló ítélettel beíródik, és a KI16.8 táblájához fűződik."""
        uj = 'tartozik ide. Próbamondat az új szövegben.'
        r = (ELOF, 'id=HAMART-001|igehely=Ézs 24:5-6', 'kapcsolodas', '1/1', 'tartozik ide.', uj)
        elotte = self.olvas(ELOF)
        kod, ki = self.fut(r)
        self.assertEqual(kod, 1)
        self.assertIn('ítélet nélküli új mondat (allitasok_potlas.tsv kell): HAMART-001 (kapcsolodas) | Próbamondat', ki)
        self.assertEqual(self.olvas(ELOF), elotte)
        self.ir(I.POTLAS[0][0], self.olvas(I.POTLAS[0][1]).split('\n')[0] + '\nHK900\tHAMART-001\tkapcsolodas\tÉzs 24:5-6\t'
                                'Próbamondat az új szövegben.\ttény\tigaz\tpróba\t–\t–\t–\n')
        kod, ki = self.fut(r)
        self.assertEqual(kod, 0, ki)
        self.assertIn('pótlás: 1, hiba: 0', ki)
        self.assertTrue(self.olvas(I.POTLAS[0][1]).rstrip('\n').split('\n')[-1].startswith('HK900\t'))

    def test_megallasok(self):
        """Zárt olvasott sor, generált tábla, nem egyező régi szöveg, nem egyértelmű kulcs, idegen út: 1-es kód, írás nélkül."""
        elotte = self.olvas(ELOF)
        jo = (ELOF, 'id=HAMART-001|igehely=Ézs 24:5-6', 'funkcio', '1/1', 'más átok-szóval', 'X')
        for r, mi in ((('adat/bdb_szakaszok.tsv', 'strong=H2403|sorszam=13', 'szoveg', '1/1', 'a', 'b'), 'zárt, olvasott sora'),
                      (('adat/vers_szabaly_pont.tsv', 'a=1', 'a', '1/1', 'a', 'b'), 'generált fájl'),
                      ((ELOF, 'id=HAMART-001|igehely=Ézs 24:5-6', 'funkcio', '1/1', 'nincs ilyen', 'b'), 'a régi szöveg 0-szer'),
                      ((ELOF, 'id=HAMART-001', 'funkcio', '1/1', 'más', 'b'), r'a kulcs \d+ sorra illik'),
                      (('eszkozok/x.py', '-', '-', '1/1', 'a', 'b'), 'a lista nem írhatja'),
                      ((HAM, '-', '-', '1/1', 'nincs ilyen szöveg', 'b'), 'a régi szöveg 0-szer')):
            kod, ki = self.fut(jo, r)
            self.assertEqual(kod, 1, r)
            self.assertRegex(ki, mi)
            self.assertEqual(self.olvas(ELOF), elotte)

    def test_proza_utani_lista(self):
        """Nincs lista: 0-s kód, záró sorral; a próza utáni lista más táblát nem írhat."""
        with contextlib.redirect_stdout(io.StringIO()) as ki:
            self.assertEqual(I.main(['--gyoker', self.d.name, '--mikor', 'proza_utan', '--ir']), 0)
        self.assertIn('csere: 0, táblasor: 0, próza: 0, szótári: 0, pótlás: 0, hiba: 0', ki.getvalue())
        kod, ki = self.fut(('adat/motivumok.tsv', 'id=HAMART-001', 'statusz', '1/1', 'a', 'b'), mikor='proza_utan')
        self.assertEqual(kod, 1)
        self.assertIn('a próza utáni lista csak', ki)


if __name__ == '__main__':
    unittest.main()
