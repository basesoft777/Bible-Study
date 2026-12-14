#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_d23_szamlalok.py -- F241-D23: a `d23_szamlalok.py` egysegtesztje.

- (a) az `--ok` csak a regiszter kulcsa lehet (ismeretlen nev: argparse-hiba, 2-es kilepes, nem nema 0);
- (b) hianyzo elonezet-mappa vagy hianyzo lap: uzenet stderr-re es 2-es kilepes;
- (c) a VERSSZAM-ELIRAS-IDEZET tabla-resze nem szamolja a B78-cal (adat/szotar_hu_javitas.tsv) mar javitott tetelt
  (azonos szotar + strong + a hibas alak), de a javitatlant igen; szintetikus repon es elonezeten.

Futtatas: python eszkozok/teszt_d23_szamlalok.py
"""
import contextlib
import io
import os
import shutil
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ESZKOZOK)
import d23_szamlalok as D  # noqa: E402

OK = 'VERSSZAM-ELIRAS-IDEZET'


def _ir(ut, sorok):
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(sorok) + '\n')


def _futtat(argv):
    ki, hiba = io.StringIO(), io.StringIO()
    kod = 0
    with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(hiba):
        try:
            D.main(argv)
        except SystemExit as e:
            kod = e.code
    return kod, ki.getvalue(), hiba.getvalue()


class D23SzamlalokTeszt(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.repo = os.path.join(self.tmp, 'repo')
        self.el = os.path.join(self.tmp, 'elonezet')
        _ir(os.path.join(self.el, 'lexikon', 'HAMART-001_TUDOMANYOS.md'), ['# lap'])
        _ir(os.path.join(self.repo, 'adat', 'elofordulasok.tsv'),
            ['lap\tb\tc\td\te\tf\tg', 'HAMART-001\t-\t-\t-\t-\t-\tH0423 H0999'])
        _ir(os.path.join(self.repo, 'konkordancia', 'TAHOT_kivonat.tsv'), ['ref\tstrongok', '1Móz 1:1\tH0423 H0999'])
        szoveg = 'Gen 24:5 + 24:11 + ' + 'a' * 20 + ' 1 abc'
        _ir(os.path.join(self.repo, 'konkordancia', 'BDB_teljes_unabridged.tsv'),
            ['strong\tb\tszoveg', 'H0423\t-\t' + szoveg, 'H0999\t-\t' + szoveg])

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _tabla_db(self, kod_ok=OK):
        kod, ki, _ = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'HAMART', '--ok', kod_ok])
        self.assertEqual(kod, 0)
        sor = [s for s in ki.split('\n') if s.startswith(kod_ok)][0]
        return int(sor.split('\t')[1])

    def test_ok_choices(self):
        kod, _, hiba = _futtat(['--ok', 'NINCS-ILYEN-OK', '--elonezet', self.el])
        self.assertEqual(kod, 2)
        self.assertIn('invalid choice', hiba)

    def test_hianyzo_elonezet(self):
        kod, ki, hiba = _futtat(['--repo', self.repo, '--elonezet', os.path.join(self.tmp, 'nincs'), '--ok', OK])
        self.assertEqual(kod, 2)
        self.assertIn('hianyzik', hiba)
        self.assertEqual(ki, '')

    def test_hianyzo_lap(self):
        kod, _, hiba = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'HAMART,TEREMT', '--ok', OK])
        self.assertEqual(kod, 2)
        self.assertIn('TEREMT', hiba)

    def test_alap_elonezet_a_gyors_proba(self):
        self.assertEqual(os.path.normpath(os.path.expanduser(D.ALAP_ELONEZET)),
                         os.path.normpath(os.path.expanduser(os.path.join('~', '.pardes', 'gyors_proba'))))

    def test_b78_nelkul_ket_talalat(self):
        self.assertEqual(self._tabla_db(), 2)

    def test_b78_javitott_tetel_kimarad(self):
        _ir(os.path.join(self.repo, 'adat', 'szotar_hu_javitas.tsv'),
            ['# fejlec', 'szotar\tstrong\tkulcs\thibas_alak\tjavitott_alak\ttetel\tindok\tdontes_ref\tproveniencia',
             'BDB\tH0423\t2\t24:11 +\t24:41 +\tT\ti\td\tmanual'])
        self.assertEqual(self._tabla_db(), 1)  # csak a H0999 (nem javitott) marad

    def test_b78_mas_szotar_vagy_alak_nem_kivetel(self):
        _ir(os.path.join(self.repo, 'adat', 'szotar_hu_javitas.tsv'),
            ['szotar\tstrong\tkulcs\thibas_alak\tjavitott_alak\ttetel\tindok\tdontes_ref\tproveniencia',
             'Thayer\tH0423\t2\t24:11 +\t24:41 +\tT\ti\td\tmanual',
             'BDB\tH0999\t2\t4:11 +\t4:41 +\tT\ti\td\tmanual'])
        self.assertEqual(self._tabla_db(), 2)

    def test_b78_konyvnevvel_vagy_tobb_szoveggel_nem_kivetel(self):
        # a független ellenőr E3-a: csak a pontosan könyv nélküli hibás alak („24:11 +”) vesz ki
        _ir(os.path.join(self.repo, 'adat', 'szotar_hu_javitas.tsv'),
            ['szotar\tstrong\tkulcs\thibas_alak\tjavitott_alak\ttetel\tindok\tdontes_ref\tproveniencia',
             'BDB\tH0423\t2\tJózs 24:11\tJózs 24:41\tT\ti\td\tmanual',
             'BDB\tH0423\t3\tlásd 24:11 + itt\tlásd 24:41 + itt\tT\ti\td\tmanual'])
        self.assertEqual(self._tabla_db(), 2)

    def _motivum_hiv_lap_db(self, sorok):
        _ir(os.path.join(self.el, 'lexikon', 'HAMART-001_TUDOMANYOS.md'), sorok)
        kod, ki, _ = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'HAMART',
                              '--ok', 'MOTIVUM-HIV-AZONOSITO'])
        self.assertEqual(kod, 0)
        sor = [s for s in ki.split('\n') if s.startswith('MOTIVUM-HIV-AZONOSITO')][0]
        return int(sor.split('\t')[2])

    def test_motivum_hiv_nyers_azonosito_talalat(self):
        self.assertEqual(self._motivum_hiv_lap_db(['# lap', '| Jer 4:23 | A TEREMT-002 motívum tagja |']), 1)

    def test_motivum_hiv_link_megjegyzes_sajat_nem_talalat(self):
        self.assertEqual(self._motivum_hiv_lap_db([
            '# 📖 TEREMT-002 — cím',
            '| Jer 4:23 | A [Tohu va-vohu](TEREMT-002_TUDOMANYOS.md) motívum tagja |',
            '<!-- GENERÁLT-KEZDET: TEREMT-002 -->',
            'Hogyan idézd: (HAMART-001).']), 0)

    def test_helyszam_4_10_vs_attekintes(self):
        lap = ['# lap', '## 4. Szavak', '',
               '| Szó (kiejtés) | Alapjelentés | Görög szó | Helyek a motívumban |', '|---|---|---|---|',
               '| אֲדָמָה (adámá) | föld | — | 15 |', '| אָרַר (árar) | átkoz | — | 4 |',
               '| קָרָא (kárá) | hív | — | 7 |', '',
               '#### 4.10. Károli-megfelelők', '',
               'Szavanként: az אֲדָמָה (adámá) 10 helyéből 10 helyen „föld”; az אָרַר (árar) 4 helyéből 3 helyen „átkoz”; '
               'a קָרָא (kárá) + שֵׁם (sém) 16 helyéből 16 helyen „név”.']
        _ir(os.path.join(self.el, 'lexikon', 'HAMART-001_TUDOMANYOS.md'), lap)
        kod, ki, _ = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'HAMART',
                              '--ok', 'HELYSZAM-ESETSZAM-EGYEZES', '--reszlet'])
        self.assertEqual(kod, 0)
        sor = [s for s in ki.split('\n') if s.startswith('HELYSZAM-ESETSZAM-EGYEZES')][0]
        self.assertEqual(sor.split('\t')[2], '1')  # csak az adámá; az árar egyezik, a "+" kapcsolat kimarad
        self.assertIn('4.10 10 helyéből != attekinto 15', ki)

    def _minositett_lap(self, adama_db):
        lap = ['# lap', '## 4. Szavak', '',
               '| Szó (kiejtés) | Alapjelentés | Görög szó | Helyek a motívumban |', '|---|---|---|---|',
               '| אֲדָמָה (adámá) | föld | — | 15 |', '| אָרַר (árar) | átkoz | — | 4 |', '',
               '#### 4.10. Károli-megfelelők', '',
               'Szavanként: a legalább 3 helyen álló szavaknál — azokon a helyeken, ahol a motívumot csak ez a szó vagy '
               f'szókapcsolat hordozza — a leggyakoribb magyar szó az אֲדָמָה (adámá) {adama_db} helyéből 10 helyen „föld”; '
               'az אָרַר (árar) 4 helyéből 3 helyen „átkoz”.']
        _ir(os.path.join(self.el, 'lexikon', 'HAMART-001_TUDOMANYOS.md'), lap)
        kod, ki, _ = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'HAMART',
                              '--ok', 'HELYSZAM-ESETSZAM-EGYEZES', '--reszlet'])
        self.assertEqual(kod, 0)
        sor = [s for s in ki.split('\n') if s.startswith('HELYSZAM-ESETSZAM-EGYEZES')][0]
        return sor.split('\t')[2], ki

    def test_helyszam_4_10_minositett_reszhalmaz_nem_hiba(self):
        lap_db, _ = self._minositett_lap(10)
        self.assertEqual(lap_db, '0')

    def test_helyszam_4_10_minositett_tobb_mint_egesz_hiba(self):
        lap_db, ki = self._minositett_lap(16)
        self.assertEqual(lap_db, '1')
        self.assertIn('4.10 16 helyéből (csak e szóval hordozott) > attekinto 15', ki)


class BdbZarojelMegjelenitesTeszt(unittest.TestCase):
    """F241 BDB-ZAROJEL-MEGJELENITES: a BDB-kartyasorok latszo szovegenek paratlan zarojele; teljes lap-azonosito is jo."""
    OK = 'BDB-ZAROJEL-MEGJELENITES'

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.el = os.path.join(self.tmp, 'elonezet')
        self.repo = os.path.join(self.tmp, 'repo')
        os.makedirs(self.repo)
        lap = ['# lap', '',
               '##### H0127 \u2014 \u05d0\u05b2\u05d3\u05b8\u05de\u05b8\u05d4 (ad\u00e1m\u00e1) \u00b7 BDB', '',
               '  > rendben (a b) c 1M\u00f3z 2:7.',                               # kiegyensulyozott
               '  > nyitva <mark title="(">3:17</mark> (vo. x; y.',                # latszo "(" marad, a cim-"(" nem szamit
               '  > \u00e9s (K^\u00a7 57 b) 7)) x',            # utalasjeles ")" nem hiba
               '  > par nelkuli ) zaro <!-- ( -->',
               '<!-- APPARATUS-V\u00c9GE: H0127 -->',
               '  > a kartyan kivul ( nem szamit',
               '##### H0423 \u2014 x (y) \u00b7 UBS',
               '  > nem BDB ( kartya',
               '##### H7843 \u2014 x (y) \u00b7 BDB', '',
               '  > m\u00e1sik ) strong']
        _ir(os.path.join(self.el, 'lexikon', 'TEREMT-002_TUDOMANYOS.md'), lap)
        _ir(os.path.join(self.el, 'lexikon', 'HAMART-001_TUDOMANYOS.md'), ['# a rovid nev a -001 lap'])

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_teljes_azonosito_es_reszlet_strongja(self):
        kod, ki, _ = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'TEREMT-002', '--ok', self.OK, '--reszlet'])
        self.assertEqual(kod, 0)
        sor = [s for s in ki.split('\n') if s.startswith(self.OK)][0]
        self.assertEqual(sor.split('\t')[2], '3')
        sorok = [s for s in ki.split('\n') if s.startswith('   TEREMT-002')]
        self.assertEqual([s.split('\t')[1] for s in sorok], ['6', '8', '15'])
        self.assertTrue(all('H0127' in s for s in sorok[:2]) and 'H7843' in sorok[2])

    def test_rovid_nev_a_001_lap(self):
        kod, ki, _ = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'HAMART', '--ok', self.OK])
        self.assertEqual(kod, 0)
        self.assertEqual([s for s in ki.split('\n') if s.startswith(self.OK)][0].split('\t')[2], '0')

    def test_lapon_a_kalap_szokoz_az_utalasjelben(self):
        """F241 ellenori javitokor 7.: a lapon a „^” szokozre cserelodik („K § 53, 2 a)”), ez nem alpozitiv."""
        lap = ['# lap', '##### H0003 \u2014 x (y) \u00b7 BDB', '', '  > a (K \u00a7 53, 2 a) x', '  > \u00e9s (K \u00a7 57 b) 7)) y']
        _ir(os.path.join(self.el, 'lexikon', 'TEREMT-002_TUDOMANYOS.md'), lap)
        kod, ki, _ = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'TEREMT-002', '--ok', self.OK, '--reszlet'])
        self.assertEqual([s for s in ki.split('\n') if s.startswith(self.OK)][0].split('\t')[2], '0')

    def test_teljes_azonosito_minden_szamlaloban(self):
        """A `TEREMT-002` nem lesz `TEREMT-002-001`: a lap sajat azonositoja (MOTIVUM-HIV), az elofordulas-tabla sora, a `mind`."""
        _ir(os.path.join(self.el, 'lexikon', 'TEREMT-002_TUDOMANYOS.md'),
            ['# lap', 'a sajat TEREMT-002 azonosito nem talalat, de TEREMT-001 igen'])
        self.assertEqual(D.lap_id('TEREMT-002'), 'TEREMT-002')
        self.assertEqual(D.lap_id('HAMART'), 'HAMART-001')
        kod, ki, _ = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'TEREMT-002', '--ok', 'MOTIVUM-HIV-AZONOSITO', '--reszlet'])
        self.assertEqual(kod, 0)
        self.assertIn('TEREMT-001', ki)
        self.assertEqual([s for s in ki.split('\n') if s.startswith('MOTIVUM-HIV')][0].split('\t')[2], '1')
        self.assertEqual(D.osszes_lap(self.el), ['HAMART', 'TEREMT-002'])
        kod, ki, _ = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'mind', '--ok', self.OK])
        self.assertEqual(kod, 0)
        self.assertIn('TEREMT-002,HAMART', ki.replace('HAMART,TEREMT-002', 'TEREMT-002,HAMART'))
        ctx = D.betolt(self.repo, self.el, ['TEREMT-002'])
        self.assertEqual(list(ctx['lapok']), ['TEREMT-002'])

    def test_kiegyenlites_utan_nincs_talalat(self):
        import bdb_rovidites as BR
        for s in ('  > nyitva <mark title="(">3:17</mark> (vo. x; y.', '  > par nelkuli ) zaro <!-- ( -->',
                  '  > \u00e9s (K^\u00a7 57 b) 7)) x'):
            self.assertEqual(BR.paratlan_zarojelek(BR.zarojel_kiegyenlit(s)), [], s)


if __name__ == '__main__':
    unittest.main(verbosity=1)
