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

    def _tabla_lista(self):
        js = os.path.join(self.tmp, 'ki.json')
        kod, _, _ = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'HAMART', '--ok', OK, '--json', js])
        self.assertEqual(kod, 0)
        import json
        with open(js, encoding='utf-8') as f:
            return json.load(f)[OK]['tabla']

    def _vers_jelentes(self):
        fej = ('strong\tbdb_id\tsorszam\tpoz\tnyers\tkonyv_feloldas\tmt_vers\tkaroli_vers\tvers_feloldas\tszakasz\tresz\t'
               'utvonal\tokkod\tszurt\tcsoport\tcsoport_jel\tproveniencia\tbizonyossag')
        sor = 'H0423\ta.dm.ab\t%s\t73\t%s\torokolt\t%s\t%s\tazonos\t\t\tfej\t\t0\t\t\tscope=H0423 | forras=x | ts=t\tbiztos'
        _ir(os.path.join(self.repo, 'adat', 'bdb_vers_jelentes.tsv'),
            ['# GENERÁLT: teszt', fej,
             sor % (2, '24:11', '1Móz 24:11', '1Móz 24:11'),     # örökölt, a TAHOT szerint a lexéma nem áll ott
             sor % (5, '1:1', '1Móz 1:1', '1Móz 1:1')])          # örökölt, a TAHOT szerint ott áll: nem hiba

    def test_versszam_orokolt_vers_jelentes_sor_a_b78_utan_is_latszik(self):
        # F241-KU6-KIS-q: a H0423 „24:11 +” örökölt sora az adat/bdb_vers_jelentes.tsv-ben (a valós 7114. sor
        # mintájára) a B78-javítás ellenére is hiba a köztes adatban; a teljesség 0/1 → 1/1
        _ir(os.path.join(self.repo, 'adat', 'szotar_hu_javitas.tsv'),
            ['szotar\tstrong\tkulcs\thibas_alak\tjavitott_alak\ttetel\tindok\tdontes_ref\tproveniencia',
             'BDB\tH0423\t2\t24:11 +\t24:41 +\tT\ti\td\tmanual'])
        self._vers_jelentes()
        tabla = self._tabla_lista()
        self.assertIn('H0423 1Móz 24:11', tabla)
        self.assertNotIn('H0423 1Móz 1:1', tabla)

    def test_versszam_orokolt_sor_es_bdb_fej_egy_hely_egyszer(self):
        self._vers_jelentes()
        tabla = self._tabla_lista()
        self.assertEqual(tabla.count('H0423 1Móz 24:11'), 1)

    _VJ_FEJ = ('strong\tbdb_id\tsorszam\tpoz\tnyers\tkonyv_feloldas\tmt_vers\tkaroli_vers\tvers_feloldas\tszakasz\tresz\t'
               'utvonal\tokkod\tszurt\tcsoport\tcsoport_jel\tproveniencia\tbizonyossag')

    def _orokolt_sor(self, sorszam, poz, nyers, mt, karoli, feloldas='azonos'):
        return ('H0423\ta.dm.ab\t%d\t%d\t%s\torokolt\t%s\t%s\t%s\t\t\tfej\t\t0\t\t\t'
                'scope=H0423 | forras=x | ts=t\tbiztos' % (sorszam, poz, nyers, mt, karoli, feloldas))

    def test_versszam_orokolt_mt_vers_karoli_kulcsu_tahotban_nem_alpozitiv(self):
        # F241-KU6-KIS-q (a), az Opus-ellenőr lelete a #1340-en: a TAHOT Károli-kulcsú, az örökölt sor mt_vers-e MT.
        # A valós H5315 „13:4” (MT 5Móz 13:4 = Károli 5Móz 13:3) mintájára: a lexéma a Károli-versben áll → nem hiba.
        szoveg = 'Gen 24:5 + 24:11 + Deut 12:1, 13:4; ' + 'a' * 20 + ' 1 abc'
        _ir(os.path.join(self.repo, 'konkordancia', 'BDB_teljes_unabridged.tsv'),
            ['strong\tb\tszoveg', 'H0423\t-\t' + szoveg])
        _ir(os.path.join(self.repo, 'konkordancia', 'TAHOT_kivonat.tsv'),
            ['ref\tstrongok', '1Móz 1:1\tH0423 H0999', '5Móz 13:3\tH0423'])
        _ir(os.path.join(self.repo, 'adat', 'bdb_vers_jelentes.tsv'),
            ['# GENERÁLT: teszt', self._VJ_FEJ,
             self._orokolt_sor(2, szoveg.index('24:11'), '24:11', '1Móz 24:11', '1Móz 24:11'),
             self._orokolt_sor(4, szoveg.index('13:4'), '13:4', '5Móz 13:4', '5Móz 13:3', 'atkulcsolt')])
        tabla = self._tabla_lista()
        self.assertNotIn('H0423 5Móz 13:4', tabla)
        self.assertNotIn('H0423 5Móz 13:3', tabla)
        self.assertIn('H0423 1Móz 24:11', tabla)  # a valódi eset (mt = karoli, nincs a TAHOT-ban) marad

    def test_versszam_orokolt_sor_a_szamlalo_fej_hatokoren_kivul_nem_szamit(self):
        # F241-KU6-KIS-q (b): a 2.29 `utvonal=fej` tágabb a számláló BDB-fejénél (az első „ 1 ” pont előtti rész, ill.
        # az első 400 karakter). A valós H2416 arámi Dán 7:5 / 7:7 sorai (sorszám 491–508, poz ~10160) mintájára: az
        # első pont utáni, könyv nélküli örökölt hivatkozás nem a számláló fejrésze → nem számít.
        szoveg = 'Gen 24:5 + 24:11 + ' + 'a' * 20 + ' 1 abc ' + 'b' * 450 + ' Dan 7:5 + 7:7 + vége'
        _ir(os.path.join(self.repo, 'konkordancia', 'BDB_teljes_unabridged.tsv'),
            ['strong\tb\tszoveg', 'H0423\t-\t' + szoveg])
        _ir(os.path.join(self.repo, 'adat', 'bdb_vers_jelentes.tsv'),
            ['# GENERÁLT: teszt', self._VJ_FEJ,
             self._orokolt_sor(2, szoveg.index('24:11'), '24:11', '1Móz 24:11', '1Móz 24:11'),
             self._orokolt_sor(491, szoveg.index('7:7'), '7:7', 'Dán 7:7', 'Dán 7:7')])
        tabla = self._tabla_lista()
        self.assertNotIn('H0423 Dán 7:7', tabla)
        self.assertIn('H0423 1Móz 24:11', tabla)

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

    def test_helyszam_betujeles_k2_cim_vs_attekintes(self):
        """F241-KI16-SZ1: az új alakú „#### 4.K2. Károli-megfelelők” cím is a Károli-pont (a régi „4.10.” mellett)."""
        lap = ['# lap', '## 4. Szavak', '',
               '| Szó (kiejtés) | Alapjelentés | Görög szó | Helyek a motívumban |', '|---|---|---|---|',
               '| אֲדָמָה (adámá) | föld | — | 15 |', '| אָרַר (árar) | átkoz | — | 4 |', '',
               '#### 4.K2. Károli-megfelelők', '',
               'Szavanként: az אֲדָמָה (adámá) 10 helyéből 10 helyen „föld”; az אָרַר (árar) 4 helyéből 3 helyen „átkoz”.']
        _ir(os.path.join(self.el, 'lexikon', 'HAMART-001_TUDOMANYOS.md'), lap)
        kod, ki, _ = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'HAMART',
                              '--ok', 'HELYSZAM-ESETSZAM-EGYEZES', '--reszlet'])
        self.assertEqual(kod, 0)
        sor = [s for s in ki.split('\n') if s.startswith('HELYSZAM-ESETSZAM-EGYEZES')][0]
        self.assertEqual(sor.split('\t')[2], '1')

    def _helyszam_c_lap(self, mondatok):
        lap = ['# lap', '### Áttekintés: a motívum szavai', '',
               '| Szó (kiejtés) | Alapjelentés | Görög szó | Helyek a motívumban |', '|---|---|---|---|',
               '| אֲדָמָה (adámá) | föld | — | 15 |', '| אָרַר (árar) | átkoz | — | 7 |', '',
               '#### 4.5. Tömör jelentés, előfordulás', ''] + mondatok
        _ir(os.path.join(self.el, 'lexikon', 'HAMART-001_TUDOMANYOS.md'), lap)
        kod, ki, _ = _futtat(['--repo', self.repo, '--elonezet', self.el, '--lapok', 'HAMART',
                              '--ok', 'HELYSZAM-ESETSZAM-EGYEZES', '--reszlet'])
        self.assertEqual(kod, 0)
        sor = [s for s in ki.split('\n') if s.startswith('HELYSZAM-ESETSZAM-EGYEZES')][0]
        return sor.split('\t')[2], ki

    def test_helyszam_c_regi_alak_tovabbra_is_illeszt(self):
        lap_db, _ = self._helyszam_c_lap(['Az אָרַר (árar) a motívum 6 ószövetségi versében áll; a görög fordításban x.'])
        self.assertEqual(lap_db, '1')

    def test_helyszam_c_hely_es_vers_alak_szameltero_talalat(self):
        # F241-KU6-KIS-r: a „N helyén, M ószövetségi versében” alak (a ~/.pardes/motivumhiv_utana2 HAMART-lapjának
        # 1888. sora szerint) N-je az Áttekintés „Helyek a motívumban” számával vetendő össze
        lap_db, ki = self._helyszam_c_lap([
            'Az אֲדָמָה (adámá) a motívum 14 helyén, 17 ószövetségi versében áll; a szónak a motívumban nincs '
            'újszövetségi párja, ezért egyezés nem várható.',
            'Az אָרַר (árar) a motívum 7 helyén, 9 ószövetségi versében áll; a görög fordításban x.'])
        self.assertEqual(lap_db, '1')       # csak az adámá (14 ≠ 15); az árar 7 = 7, a versszám (9) nem helyszám
        self.assertIn('אֲדָמָה', ki)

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


if __name__ == '__main__':
    unittest.main(verbosity=1)
