#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_folt_kapu.py -- F294: a folt-kapu (E49, `eszkozok/folt_kapu.py`) tesztje ideiglenes git-repóban.

Ismerten jó és ismerten rossz eset: új javítósor ok nélkül (bukik), okhoz kötve számlálóval (átmegy), hiányos ok
(bukik), `egyedi` ok több előfordulással (bukik) és pontos számmal (átmegy), meglévő sor módosítása (nem új sor),
új kódbeli szótárkulcs (bukik / átmegy), hívással épített kivételszótár, sémahibák, a számláló futtatása (`--futtat`
logikája), és az E49 bekötése a `szabalyok.py`-ba. KI16-K: a `kesz`/`egyedi` ↔ `teljes` hatókör, a meglévő sor javító
mezőjének és a kódbeli értéknek a módosítása, a befagyasztott leltár (új tábla, új kódbeli szótár, KEZI-sor, levett tábla),
a két kivételtábla (osztály, besorolta, hatókör, régi sor) és a jelentés első sora („Hibajavítás (ok)”, szakasz-első sor, foltszám, „0 találat”). Futtatás: python eszkozok/teszt_folt_kapu.py
"""
import ast
import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ESZKOZOK)
sys.path.insert(0, os.path.join(ESZKOZOK, 'elszamolas'))
sys.path.insert(0, os.path.join(ESZKOZOK, 'ellenorzes'))
import folt_kapu as FK  # noqa: E402

THAYER = 'adat/thayer_forras_javitas.tsv'
THAYER_FEJ = 'strong\tsorszam\thiba\ttsv_poz\tsor_poz\telotte\tjavitott_alak\tutana\thossz\tallapot\tindok\tproveniencia'
OK_FEJ = '\t'.join(FK.HIBAOK_OSZLOPOK)
KOT_FEJ = '\t'.join(FK.JAVITOSOR_OSZLOPOK)
KOD = 'eszkozok/lapgen/bemenet/minta.py'
HIBRID = 'eszkozok/szoto/hibrid.py'
BDB = 'adat/bdb_forras_javitas.tsv'       # ismert megszűnés (F241 KI23.9)
BDB_UTODOK = ('adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv')
SECE = 'adat/sece_javitas.tsv'
SECE_FEJ = 'strong\tforras_alak\tjavitott_alak\tindoklas\tproveniencia'
# A leltár ma indokoltan üres táblái (név -> ok). Ide csak olyan tábla kerülhet, amelynek minden javítása beolvadt a
# forrásadatba; ha újra sor kerül bele, a valódi leltár tesztje bukik, és a nevet innen ki kell venni.
URES_TABLAK = {
    SECE: 'mind a 107 javítása (KI23.2) beolvadt a konkordancia/SECE_G_teljes.tsv-be',
}


def thayer_sor(strong, sorszam, poz, indok='x'):
    return '\t'.join([strong, sorszam, 'h', poz, '1', 'a', 'b', 'c', '1', 'kesz', indok, 'manual'])


class FoltKapuTeszt(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='folt_kapu_')
        self.git('init', '-q')
        self.git('config', 'user.email', 'teszt@example.invalid')
        self.git('config', 'user.name', 'teszt')
        self.git('config', 'core.autocrlf', 'false')
        self.ir(THAYER, '# komment\n%s\n%s\n' % (THAYER_FEJ, thayer_sor('G0001', '1', '5')))
        self.ir(FK.HIBAOKOK, '# komment\n%s\n' % OK_FEJ)
        self.ir(FK.JAVITOSOR_OK, '# komment\n%s\n' % KOT_FEJ)
        self.ir(KOD, "_MINTA_JAVITAS = {('G0001', 'a'): 'b'}\nMAS = {'x': 1}\n")
        self.ir(HIBRID, "KIVETEL = {}\n\ndef _k(to, *alakok, ige=False):\n    pass\n\n_k('mond', 'monda')\n")
        self.alap = self.commit('alap')

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    # --- segédek
    def git(self, *args):
        return subprocess.check_output(['git'] + list(args), cwd=self.root).decode('utf-8')

    def ir(self, ut, szoveg):
        p = os.path.join(self.root, *ut.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def hozzafuz(self, ut, sor):
        p = os.path.join(self.root, *ut.split('/'))
        with open(p, 'a', encoding='utf-8', newline='\n') as f:
            f.write(sor + '\n')

    def commit(self, uzenet):
        self.git('add', '-A')
        self.git('commit', '-q', '-m', uzenet)
        return self.git('rev-parse', 'HEAD').strip()

    def ok(self, ok_id, szamlalo='python -c "print(0)"', elotte='3', utana='0', allapot='kesz', prov='scope=x | forras=y | ts=2026-12-10',
           hatokor='teljes'):
        self.hozzafuz(FK.HIBAOKOK, '\t'.join([ok_id, 'leírás', 'generator', szamlalo, hatokor, elotte, utana, allapot, prov]))

    def kot(self, tabla, kulcs, ok_id):
        self.hozzafuz(FK.JAVITOSOR_OK, '\t'.join([tabla, kulcs, ok_id]))

    def jelentes(self, n=1, m=9, ut='naplok/F1_jelentes.md'):
        self.ir(ut, '# F1 jelentés\n\n**Hibajavítás (ok):** %d; folt (kézi sor/kivétel): %d\n\nRészletek.\n' % (n, m))

    def fut(self, jelentes=True):
        if jelentes:
            self.jelentes()
        fej = self.commit('fej')
        return FK.ellenoriz(self.alap, fej, self.root)

    # --- esetek
    def test_alap_tiszta(self):
        self.assertEqual(FK.ellenoriz(self.alap, self.alap, self.root), [])

    def test_uj_sor_ok_nelkul_bukik(self):
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        h = self.fut()
        self.assertEqual(len(h), 1)
        self.assertEqual(h[0][0], THAYER)
        self.assertIn('ok nélkül', h[0][2])
        self.assertIn('G0002|1|7', h[0][2])

    def test_uj_sor_okhoz_kotve_atmegy(self):
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.ok('OK1')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        self.assertEqual(self.fut(), [])

    def test_ok_szamlalo_nelkul_bukik(self):
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.ok('OK1', szamlalo='')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        h = self.fut()
        self.assertEqual(len(h), 1)
        self.assertIn('szamlalo', h[0][2])

    def test_ok_utana_nelkul_bukik(self):
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.ok('OK1', utana='')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        h = self.fut()
        self.assertEqual(len(h), 1)
        self.assertIn('utana', h[0][2])

    def test_egyedi_tobb_elofordulassal_bukik(self):
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.ok('OK1', elotte='5', allapot='egyedi')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        h = self.fut()
        self.assertEqual(len(h), 1)
        self.assertIn('nem egyedi', h[0][2])

    def test_egyedi_pontos_szammal_atmegy(self):
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.hozzafuz(THAYER, thayer_sor('G0003', '2', '9'))
        self.ok('OK1', elotte='2', utana='0', allapot='egyedi')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        self.kot(THAYER, 'G0003|2|9', 'OK1')
        self.assertEqual(self.fut(), [])

    def test_meglevo_sor_modositasa_nem_uj(self):
        self.ir(THAYER, '# komment\n%s\n%s\n' % (THAYER_FEJ, thayer_sor('G0001', '1', '5', indok='új indok')))
        self.assertEqual(self.fut(), [])

    def test_regi_sor_nem_kell_bekotni(self):
        # a base-ben álló, kötés nélküli sor (G0001) nem hiba: a hatály a kapu utáni új sorok
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.ok('OK1')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        self.assertFalse(any('G0001' in u for _f, _n, u in self.fut()))

    def test_kodbeli_uj_kulcs_bukik_es_atmegy(self):
        self.ir(KOD, "_MINTA_JAVITAS = {('G0001', 'a'): 'b', ('G0009', 'c'): 'd'}\nMAS = {'x': 1, 'y': 2}\n")
        h = self.fut()
        self.assertEqual(len(h), 1)       # a MAS nem javítószótár
        self.assertEqual(h[0][0], KOD)
        self.assertIn('%s:_MINTA_JAVITAS' % KOD, h[0][2])
        self.ok('OK2')
        self.kot('%s:_MINTA_JAVITAS' % KOD, 'G0009|c', 'OK2')
        self.assertEqual(self.fut(), [])

    def test_uj_kodbeli_szotar_minden_kulcsa_uj(self):
        self.ir(KOD, "_MINTA_JAVITAS = {('G0001', 'a'): 'b'}\n_UJ_KIVETEL = frozenset({'p', 'q'})\n")
        h = [u for _f, _n, u in self.fut()]
        self.assertEqual(len(h), 3, h)      # a két kötetlen kulcs és maga az új szótár (befagyasztott leltár)
        self.assertTrue(any('új kódbeli javítószótár: _UJ_KIVETEL' in u for u in h))

    def test_hivasos_kivetelszotar(self):
        self.ir(HIBRID, "KIVETEL = {}\n\ndef _k(to, *alakok, ige=False):\n    pass\n\n_k('mond', 'monda', 'mondék')\n")
        h = self.fut()
        self.assertEqual(len(h), 1)
        self.assertIn('%s:KIVETEL / mondék' % HIBRID, h[0][2])

    def test_kizart_szotar_nem_szamit(self):
        self.ir('eszkozok/lapgen/regresszio.py', "HASH_OR_KIVETEL = frozenset({'B51', 'B52'})\n")
        self.assertEqual(self.fut(), [])

    def test_semahibak(self):
        self.ir(FK.HIBAOKOK, 'rossz\tfejlec\n')
        self.kot(THAYER, 'G0001|1|5', 'NINCS')
        h = self.fut()
        uzenetek = ' '.join(u for _f, _n, u in h)
        self.assertIn('fejléc', uzenetek)
        self.assertIn('ismeretlen ok_id', uzenetek)

    def test_ervenytelen_ertekek(self):
        self.hozzafuz(FK.HIBAOKOK, '\t'.join(['OK3', 'l', 'lap', 'cmd', 'mind', 'sok', '0', 'talan', 'p']))
        uzenetek = ' '.join(u for _f, _n, u in self.fut())
        self.assertIn('szamlalo_hatokor', uzenetek)
        self.assertIn('lanc_pont', uzenetek)
        self.assertIn('allapot', uzenetek)
        self.assertIn('elotte', uzenetek)

    def test_szamlalo_futtatasa(self):
        self.ok('OK1', szamlalo='%s -c "print(\'talalat: 0\')"' % sys.executable.replace('\\', '/'), utana='0')
        self.ok('OK2', szamlalo='%s -c "print(4)"' % sys.executable.replace('\\', '/'), utana='0')
        fej = self.commit('fej')
        okok = FK.ok_tablak(self.root, fej)[0]
        ki = dict((i, (m, u)) for i, m, u in FK.szamlalok_futtatasa(self.root, ['OK1', 'OK2'], okok))
        self.assertEqual(ki['OK1'][0], 0)
        self.assertTrue(ki['OK1'][1].startswith('egyezik'))
        self.assertEqual(ki['OK2'][0], 4)
        self.assertIn('ELTÉR', ki['OK2'][1])

    def test_e49_bekotes(self):
        import szabalyok as SZ
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.jelentes()
        fej = self.commit('fej')
        t = SZ.e49_folt_kapu(self.alap, fej, 'pull_request', root=self.root)
        self.assertEqual([(x.szabaly, x.fajl) for x in t], [('E49', THAYER)])
        self.assertEqual(SZ.e49_folt_kapu(self.alap, fej, 'push', root=self.root), [])
        self.assertEqual(SZ.SZINT['E49'], 'HIBA')
        self.assertIn('E49', SZ.SZABALY_LEIRAS)
        self.assertIn('E49', SZ.FAJLSZINTU_SZABALYOK)

    # --- KI16-K: a számláló hatóköre (1.)
    def test_kesz_csak_teljes_hatokorrel(self):
        self.ok('OK1', allapot='kesz', hatokor='lap')
        self.ok('OK2', allapot='egyedi', elotte='0', hatokor='lista')
        self.ok('OK3', allapot='nyitott', hatokor='lista')
        self.ok('OK4', allapot='kesz', hatokor='teljes')
        h = [u for _f, _n, u in self.fut()]
        self.assertEqual(len(h), 2, h)
        self.assertTrue(h[0].startswith('OK1: `kesz` állapot csak `teljes`'))
        self.assertTrue(h[1].startswith('OK2: `egyedi` állapot csak `teljes`'))

    # --- KI16-K: a meglévő sor módosítása (3.)
    def test_meglevo_sor_javito_mezojenek_modositasa_kotesköteles(self):
        sor = thayer_sor('G0001', '1', '5').replace('\tb\t', '\tB\t')
        self.ir(THAYER, '# komment\n%s\n%s\n' % (THAYER_FEJ, sor))
        h = self.fut()
        self.assertEqual(len(h), 1, h)
        self.assertIn('módosult javítósor ok nélkül', h[0][2])
        self.ok('OK1')
        self.kot(THAYER, 'G0001|1|5', 'OK1')
        self.assertEqual(self.fut(), [])

    def test_kodbeli_ertek_modositasa_kotesköteles(self):
        self.ir(KOD, "_MINTA_JAVITAS = {('G0001', 'a'): 'c'}\nMAS = {'x': 1}\n")
        h = self.fut()
        self.assertEqual(len(h), 1, h)
        self.assertIn('módosult', h[0][2])

    # --- KI16-K: a befagyasztott leltár (8.)
    def test_uj_javitotabla_bukik(self):
        for ut in ('adat/uj_forras_javitas.tsv', 'adat/bdb_forras_kezi.tsv', 'konkordancia/kezi_potlas.json'):
            with self.subTest(ut=ut):
                self.ir(ut, 'a\tb\n1\t2\n')
                h = self.fut()
                self.assertEqual([x[0] for x in h], [ut], h)
                self.assertIn('befagyasztva', h[0][2])
                os.remove(os.path.join(self.root, *ut.split('/')))

    def test_nem_javitotabla_atmegy(self):
        for ut in ('adat/masik.tsv', 'adat/javitosor_naplo.tsv', 'adat/kezirat.tsv', 'eszkozok/tesztek/a_javitas.tsv'):
            self.ir(ut, 'a\tb\n1\t2\n')
        self.assertEqual(self.fut(), [])

    def test_uj_kodbeli_szotar_lapgenen_kivul_bukik(self):
        self.ir('eszkozok/mas.py', "KEZI_HELYEK = {'a': 'b'}\nX_JAVITASOK: dict = {'c': 'd'}\nJAVITAS_UT = 'adat/x.tsv'\n"
                "KEZI_FEJLEC = ['a']\nMAS = {'e': 1}\n")
        self.ir('eszkozok/teszt_mas.py', "KEZI_HELYEK = {'a': 'b'}\n")
        h = [u for _f, _n, u in self.fut()]
        self.assertEqual(len(h), 2, h)
        self.assertIn('KEZI_HELYEK', h[0])
        self.assertIn('X_JAVITASOK', h[1])

    def test_kezi_lista_befagyasztva(self):
        kod = 'KEZI = []\nKEZI_HIVATKOZAS = [%s]\n'
        self.ir(FK.KEZI_FORRAS_KOD, kod % "('H1', '1:1', '1:2'), ('H2', '2:1', '2:2')")
        self.alap = self.commit('alap-kezi')
        self.ir(FK.KEZI_FORRAS_KOD, kod % "('H1', '1:1', '1:2')")     # a levétel (beolvasztás) rendben
        self.assertEqual(self.fut(), [])
        self.ir(FK.KEZI_FORRAS_KOD, kod % "('H1', '1:1', '1:9'), ('H2', '2:1', '2:2'), ('H3', '3:1', '3:2')")
        h = [u for _f, _n, u in self.fut()]
        self.assertEqual(len(h), 2, h)       # egy módosult, egy új
        self.assertTrue(all('KEZI_HIVATKOZAS' in u for u in h))

    def test_leltarrol_levett_elo_tabla_bukik(self):
        kapu = 'eszkozok/folt_kapu.py'
        self.ir(kapu, "LELTAR_TABLAK = {'%s': ('strong',)}\n" % THAYER)
        self.alap = self.commit('alap-leltar')
        self.ir(kapu, 'LELTAR_TABLAK = {}\n')
        h = self.fut()
        self.assertEqual(len(h), 1, h)
        self.assertIn('lekerült a leltárról', h[0][2])
        os.remove(os.path.join(self.root, *THAYER.split('/')))
        self.assertEqual(self.fut(), [])

    def test_megkerulo_kodalakok_buknak(self):
        for ertek in ("(('a', 'b'),)", "dict(a='b')", "{k: 1 for k in 'ab'}", "json.loads('{}')", "[1] + [2]"):
            with self.subTest(ertek=ertek):
                self.ir('eszkozok/mas.py', 'X_JAVITAS = %s\n' % ertek)
                self.assertEqual(len(self.fut()), 1)
        self.ir('eszkozok/mas.py', "import os\nJAVITAS = os.path.join('adat', 'x.tsv')\nJAVITAS_TIPUSOK = {'a'}\nKEZI_ALLAPOT = {'a': 1}\n")
        self.assertEqual(self.fut(), [])

    def test_kezi_lista_mas_bovitese_bukik(self):
        self.ir(FK.KEZI_FORRAS_KOD, 'KEZI = [1]\n')
        self.alap = self.commit('alap-kezi')
        for bovites in ('KEZI += [2]', 'KEZI.append(2)', 'KEZI = [1] + [2]', 'KEZI_UJ = ((1,),)'):
            with self.subTest(bovites=bovites):
                self.ir(FK.KEZI_FORRAS_KOD, 'KEZI = [1]\n%s\n' % bovites)
                self.assertEqual(len(self.fut()), 1)

    def test_javitasok_tabla_es_atnevezes_bukik(self):
        self.ir('adat/uj_javitasok.tsv', 'a\n1\n')
        self.assertEqual(len(self.fut()), 1)
        os.remove(os.path.join(self.root, 'adat', 'uj_javitasok.tsv'))
        self.git('mv', THAYER, 'adat/thayer_forrasok.tsv')
        h = self.fut()
        self.assertEqual(len(h), 1, h)
        self.assertIn('átnevezve', h[0][2])

    def test_git_hiba_nem_zold(self):
        import unittest.mock
        self.ir('adat/uj_javitas.tsv', 'a\n1\n')
        fej = self.commit('fej')
        eredeti = FK.git
        for parancs in ('diff', 'ls-tree', 'show'):
            with self.subTest(parancs=parancs), unittest.mock.patch.object(
                    FK, 'git', lambda root, *a, p=parancs: None if p in a else eredeti(root, *a)):
                FK._OLVASOTT.clear()
                self.assertRaises(FK.GitHiba, FK.ellenoriz, self.alap, fej, self.root)

    def test_uj_oszlop_nem_modositas(self):
        self.ir(THAYER, '# komment\n%s\teredet\n%s\tnyers\n' % (THAYER_FEJ, thayer_sor('G0001', '1', '5')))
        self.assertEqual(self.fut(), [])

    def test_ismetlodo_kulcs_bukik(self):
        self.hozzafuz(THAYER, thayer_sor('G0001', '1', '5', indok='más'))
        h = self.fut()
        self.assertEqual(len(h), 1, h)
        self.assertIn('kétszer álló kulcs', h[0][2])

    def test_hivasos_szotar_tove_is_modositas(self):
        self.ir(HIBRID, "KIVETEL = {}\n\ndef _k(to, *alakok, ige=False):\n    pass\n\n_k('mondik', 'monda')\n")
        h = self.fut()
        self.assertEqual(len(h), 1, h)
        self.assertIn('módosult', h[0][2])

    # --- KI16-K: a kivételtáblák (9.) és a kész-feltétel
    KIV_FEJ = 'ok_id\tkulcs\tindok\tdontes_ref\tosztaly\tbesorolta\tproveniencia'

    def kiv(self, *sorok):
        self.ir(FK.KIVETEL_TABLA, '\n'.join((self.KIV_FEJ,) + sorok) + '\n')

    def kiv_fut(self, osztaly='forras-egyedi', besorolta='fuggetlen-ellenor', m=1, **ok):
        ok.setdefault('elotte', '1')
        self.ok('OK1', **ok)
        self.kiv('OK1\tK1\ti\tDT1\t%s\t%s\tmanual' % (osztaly, besorolta))
        self.jelentes(0, m)
        return [u for _f, _n, u in self.fut(jelentes=False)]

    def test_kivetel_igazolt_atmegy(self):
        self.assertEqual(self.kiv_fut(), [])

    def test_ketszer_allo_kivetelkulcs_bukik(self):
        self.ok('OK1', allapot='nyitott', utana='1', elotte='1')
        self.kiv('OK1\tK1\ti\tDT1\t-\t-\tmanual')
        self.alap = self.commit('alap')
        self.kiv('OK1\tK1\ti\tDT1\t-\t-\tmanual', 'OK1\tK1\ti\tDT1\tforras-egyedi\te\tmanual')
        h = [u for _f, _n, u in self.fut()]
        self.assertEqual(len(h), 1, h)
        self.assertIn('kétszer álló kulcs', h[0])

    def test_lapkivetel_sajat_db_szamit(self):
        self.ok('OK1', elotte='2')
        self.ir(FK.LAP_KIVETEL_TABLA, 'ok_id\tlap\tdb\tosztaly\tbesorolta\nOK1\tL\t2\tforras-egyedi\te\n')
        self.assertEqual(self.fut(), [])

    def test_kivetel_rendszer_bukik(self):
        self.assertTrue(any('`rendszer` osztállyal' in u for u in self.kiv_fut(osztaly='rendszer', allapot='nyitott')))

    def test_kivetel_osztaly_nelkul_bukik(self):
        self.assertTrue(any('érvénytelen osztállyal' in u for u in self.kiv_fut(osztaly='-', allapot='nyitott')))

    def test_kivetel_besorolta_nelkul_bukik(self):
        self.assertTrue(any('`besorolta` nélkül' in u for u in self.kiv_fut(besorolta='-', allapot='nyitott')))

    def test_kivetel_listas_okkal_bukik(self):
        self.assertTrue(any('álnegatív-próba' in u for u in self.kiv_fut(allapot='nyitott', hatokor='lista')))

    def test_kivetel_tobbhelyes_bukik(self):
        self.assertTrue(any('nem egyedi' in u for u in self.kiv_fut(elotte='5', allapot='nyitott')))

    def test_kivetel_foltszam_nelkul_bukik(self):
        self.assertTrue(any('foltszáma (M=0)' in u for u in self.kiv_fut(m=0)))

    def test_regi_kivetel_jelzes_de_kesz_okkal_hiba(self):
        self.ir(FK.KIVETEL_TABLA, 'ok_id\tkulcs\tindok\tdontes_ref\tproveniencia\nOK1\tK1\ti\tDT1\tmanual\n')
        self.ok('OK1', allapot='nyitott', utana='1')
        self.alap = self.commit('alap-regi')
        self.kiv('OK1\tK1\ti\tDT1\t-\t-\tmanual')      # a két új oszlop a régi sorra: nem új kivétel
        h, j = FK.vizsgalat(self.alap, self.commit('fej'), self.root)
        self.assertEqual(h, [])
        self.assertIn('1 régi kivételsor', j[0][2])
        self.ir(FK.HIBAOKOK, '# komment\n%s\n' % OK_FEJ)
        self.ok('OK1', allapot='kesz')
        uz = [u for _f, _n, u in FK.vizsgalat(self.alap, self.commit('fej2'), self.root)[0]]
        self.assertEqual(len(uz), 1, uz)
        self.assertIn('nem igazolt `forras-egyedi`', uz[0])

    def test_kesz_maradekkal_bukik(self):
        self.ok('OK1', utana='4')
        h = [u for _f, _n, u in self.fut()]
        self.assertEqual(len(h), 1, h)
        self.assertIn('4 javítatlan maradékkal', h[0])

    # --- KI16-K: a jelentés első sora (4.)
    def test_jelentes_sor_hianyzik(self):
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.ok('OK1')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        h = [u for _f, _n, u in self.fut(jelentes=False)]
        self.assertEqual(len(h), 1, h)
        self.assertIn('Hibajavítás (ok)', h[0])

    def test_jelentes_szakasz_elso_sora_eleg(self):
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.ok('OK1')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        self.ir('naplok/F9_jelentes.md', '# F9\n\nRégi szöveg.\n\n## 2. kör\n\nHibajavítás (ok): 1; folt (kézi sor/kivétel): 1\n')
        self.assertEqual(self.fut(jelentes=False), [])

    def test_jelentes_nem_elso_sor_nem_eleg(self):
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.ok('OK1')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        self.ir('naplok/F9_jelentes.md', '# F9\n\nElőbb más.\nHibajavítás (ok): 1; folt (kézi sor/kivétel): 0\n')
        self.assertEqual(len(self.fut(jelentes=False)), 1)

    def test_jelentes_regi_sora_es_kezi_foltszam(self):
        self.jelentes(1, 9)
        self.alap = self.commit('alap-jelentes')
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.ok('OK1')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        self.hozzafuz('naplok/F1_jelentes.md', 'Még egy mondat.')
        h = [u for _f, _n, u in self.fut(jelentes=False)]
        self.assertEqual(len(h), 1, h)
        self.assertIn('Hibajavítás (ok)', h[0])
        self.jelentes(1, 0)
        self.assertIn('foltszáma (M=0)', self.fut(jelentes=False)[0][2])     # a kézi (manual) sor is folt

    def test_gep_irta_sor_nem_folt(self):
        # a `scope=…` provenienciájú (generált) javítósor nem kézi: M=0 mellett is átmegy
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7').replace('\tmanual', '\tscope=x | forras=y | ts=2026-12-22'))
        self.ok('OK1')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        self.jelentes(1, 0)
        self.assertEqual(self.fut(jelentes=False), [])

    def test_e49_git_hibanal_bukik(self):
        import unittest.mock
        import szabalyok as SZ
        self.ir('adat/masik.tsv', 'a\n1\n')
        fej = self.commit('fej')
        FK._OLVASOTT.clear()
        eredeti = FK.git
        with unittest.mock.patch.object(FK, 'git', lambda root, *a: None if 'diff' in a else eredeti(root, *a)):
            t = SZ.e49_folt_kapu(self.alap, fej, 'pull_request', root=self.root)
        self.assertEqual(len(t), 1)
        self.assertIn('a kapu nem mérhet', t[0].reszlet)

    def test_nulla_talalat_nem_teljes_okkal(self):
        self.ok('OK-L', allapot='nyitott', hatokor='lap')
        self.ok('OK-T', allapot='nyitott')
        self.ir('naplok/F2_jelentes.md', '# F2\n\nOK-T: 0 találat.\nOK-L a két lapon 0 találat.\nOK-L: 10 találat.\n')
        h = [u for _f, _n, u in self.fut(jelentes=False)]
        self.assertEqual(len(h), 1, h)
        self.assertIn('OK-L', h[0])

    def test_valodi_kiveteltablak(self):
        # a repó mai kivételtáblái: ép séma, a régi sorok jelzések, kész okhoz nem tartozik besorolatlan sor
        okok, _k, db, _h = FK.ok_tablak(FK.ROOT, None)
        h, _j, uj = FK.kivetel_vizsgalat(FK.ROOT, None, None, okok, db)
        self.assertEqual((h, uj), ([], 0))

    def test_valodi_leltar_kulcsoszlopai(self):
        # a repó mai táblái tartalmazzák a leltár kulcsoszlopait (különben a kapu némán semmit nem látna)
        kulcsok, hibak = FK.leltar_kulcsai(FK.ROOT, None)
        self.assertEqual(hibak, [])
        self.assertLessEqual(set(URES_TABLAK), set(FK.LELTAR_TABLAK))
        self.assertEqual(FK.hianyzo_tablak(FK.ROOT, None), [])
        self.assertEqual(FK.hianyzo_utodok(FK.ROOT, None), [])
        self.assertLessEqual(set(FK.MEGSZUNT_TABLAK), set(FK.LELTAR_TABLAK))
        for ut, oszlopok in FK.LELTAR_TABLAK.items():
            if ut in FK.MEGSZUNT_TABLAK and FK.fajl_refnel(FK.ROOT, None, ut) is None:
                continue        # név szerint ismert megszűnés; ha a fájl megvan, a sorai is kellenek
            if ut not in URES_TABLAK:
                self.assertTrue(kulcsok[ut], ut)
                continue
            self.assertEqual(kulcsok[ut], {}, '%s: a névvel üresnek vett táblában sor áll' % ut)
            # hiányzó fájlnál vagy fejlécnél a leltar_kulcsai hiba nélkül üreset ad, ezért a fejléc itt ellenőrzött
            szoveg = FK.fajl_refnel(FK.ROOT, None, ut)
            self.assertIsNotNone(szoveg, ut)
            fej, _sorok = FK.tsv_sorok(szoveg)
            self.assertLessEqual(set(oszlopok), set(fej), ut)

    # --- F241 KI23.9: az ismert megszűnés
    def _bdb_alap(self, sorok=3):
        fej = '\t'.join(FK.LELTAR_TABLAK[BDB] + ('javitott_alak',))
        self.ir(BDB, fej + '\n' + ''.join('H%04d\t1\tBDB%d\t1\t1\ta\tb\n' % (i, i) for i in range(sorok)))
        for ut in BDB_UTODOK:
            self.ir(ut, '# komment\nstrong\tszoveg\nH0001\ta\n')
        self.alap = self.commit('alap-bdb')

    def _megszuntet(self, ut, cel=None):
        if cel is None:
            os.remove(os.path.join(self.root, *ut.split('/')))
            return
        os.makedirs(os.path.join(self.root, *os.path.dirname(cel).split('/')), exist_ok=True)
        self.git('mv', ut, cel)

    def test_ismert_megszunes_atmegy(self):
        for cel in (None, 'archivum/bdb_egyreteg/bdb_forras_javitas.tsv'):
            with self.subTest(cel=cel):
                self._bdb_alap()
                self._megszuntet(BDB, cel)
                self.assertEqual(self.fut(), [])

    def test_ismert_megszunes_hianyzo_vagy_ures_utodja_bukik(self):
        """Minden utód kell, adatsorral: a hiányzó, a 0 bájtos, a csak fejléces és a csak üres soros utód HIBA, a nevével;
        törölt és archivált táblánál is."""
        esetek = {'hiányzik': (None, 'hiányzik'), '0 bájt': ('', 'nincs adatsora'),
                  'csak fejléc': ('# komment\nstrong\tszoveg\n', 'nincs adatsora'), 'csak üres sorok': ('\n\t\n\n', 'nincs adatsora')}
        probak = [(utod, None, nev) for utod in BDB_UTODOK for nev in esetek]
        probak += [(utod, 'archivum/%d/bdb_forras_javitas.tsv' % i, '0 bájt') for i, utod in enumerate(BDB_UTODOK)]
        for utod, cel, nev in probak:
            szoveg, ok = esetek[nev]
            with self.subTest(utod=utod, cel=cel, eset=nev):
                self._bdb_alap()
                self._megszuntet(BDB, cel)
                if szoveg is None:
                    self._megszuntet(utod)
                else:
                    self.ir(utod, szoveg)
                h = self.fut()
                self.assertEqual([x[0] for x in h], [utod], h)
                self.assertIn(ok, h[0][2])
                self.assertIn(BDB, h[0][2])

    def test_korabban_megszunt_tabla_utodja_kesobb_sem_urulhet_ki(self):
        self._bdb_alap()
        self._megszuntet(BDB)
        self.alap = self.commit('megszűnt')
        self.assertEqual(self.fut(), [])
        self.ir(BDB_UTODOK[1], '')
        self.assertEqual([x[0] for x in self.fut()], [BDB_UTODOK[1]])

    def test_ismert_megszunes_mas_helyre_atnevezve_bukik(self):
        self._bdb_alap()
        self._megszuntet(BDB, 'adat/bdb_forrasok.tsv')
        h = self.fut()
        self.assertEqual(len(h), 1, h)
        self.assertIn('átnevezve', h[0][2])

    def test_nem_ismert_megszunes_bukik(self):
        self._megszuntet(THAYER, 'archivum/thayer_forras_javitas.tsv')
        h = self.fut()
        self.assertEqual(len(h), 1, h)
        self.assertIn('átnevezve', h[0][2])
        self._megszuntet('archivum/thayer_forras_javitas.tsv')
        h = self.fut()
        self.assertEqual([x[0] for x in h], [THAYER], h)
        self.assertIn('nem ismert megszűnés', h[0][2])

    def test_megszunt_tabla_elo_vagy_visszatero_sora_kotesköteles(self):
        self._bdb_alap()
        self.hozzafuz(BDB, 'H9999\t1\tBDB9\t1\t1\ta\tb')
        h = self.fut()
        self.assertEqual(len(h), 1, h)
        self.assertIn('ok nélkül', h[0][2])
        self._megszuntet(BDB)
        self.alap = self.commit('megszűnt')
        self.ir(BDB, '\t'.join(FK.LELTAR_TABLAK[BDB]) + '\nH0001\t1\tBDB1\t1\t1\ta\n')
        h = [u for _f, _n, u in self.fut()]
        self.assertTrue(any('új javítótábla' in u for u in h), h)
        self.assertTrue(any('ok nélkül' in u for u in h), h)

    def _ures_sece_alap(self):
        self.ir(SECE, '# komment\n%s\n' % SECE_FEJ)
        self.alap = self.commit('üres sece-tábla')

    def test_csak_fejleces_javitotabla_tiszta(self):
        self._ures_sece_alap()
        self.assertEqual(self.fut(), [])

    def test_ures_javitotablaba_irt_uj_sor_ok_nelkul_bukik(self):
        self._ures_sece_alap()
        self.hozzafuz(SECE, 'G0001\ta\tb\tok\tmanual')
        h = self.fut()
        self.assertEqual(len(h), 1, h)
        self.assertEqual(h[0][0], SECE)
        self.assertIn('ok nélkül', h[0][2])
        self.assertIn('G0001|a', h[0][2])


class Javitoreteg(unittest.TestCase):
    """F241-KI26.1: betöltés és megjelenítés között nincs javítás, nincs cikkazonosítós feltétel, üres javítótábla."""

    def setUp(self):
        self.d = tempfile.mkdtemp(prefix='javitoreteg_')
        self.ir('adat/motivumok.tsv', 'id\tazonossag_tipusa\nHAMART-001\tlexikai\n')
        self.ir(SECE, SECE_FEJ + '\n')
        self.ir('eszkozok/lapgen/bemenet/minta.py', '"""sece_javitas, HAMART-001 a docstringben."""\n# HAMART-001 megjegyzés\n')

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def ir(self, ut, szoveg):
        p = os.path.join(self.d, *ut.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def mod(self, mod):
        self.ir('adat/kapu_modok.tsv', 'kapcsolo\tmod\tmeddig\tszerkeszto_szava\tdatum\njavitoreteg\t%s\tx\ty\t2026-12-24\n' % mod)

    def fut(self):
        ki = io.StringIO()
        with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(ki):
            rc = FK.javitoreteg_futtat(self.d)
        return rc, ki.getvalue()

    def test_tiszta_zold(self):
        rc, ki = self.fut()
        self.assertEqual(rc, 0, ki)
        self.assertIn('0 lelet', ki)

    def test_nem_ures_javitotabla_bukik_soraival_es_olvasoival(self):
        self.ir(SECE, SECE_FEJ + '\nG1\ta\tb\tok\tmanual\nG2\ta\tb\tok\tmanual\n')
        self.ir('eszkozok/olvas.py', "UT = 'adat/sece_javitas.tsv'\n")
        rc, ki = self.fut()
        self.assertEqual(rc, 1, ki)
        self.assertIn('HIBA  %s:0  a javítótábla nem üres: 2 sor' % SECE, ki)
        self.assertIn('eszkozok/olvas.py:1', ki)

    def test_figyelmeztet_modban_nem_bukik(self):
        self.ir(SECE, SECE_FEJ + '\nG1\ta\tb\tok\tmanual\n')
        self.mod('figyelmeztet')
        rc, ki = self.fut()
        self.assertEqual(rc, 0, ki)
        self.assertIn('FIGYELMEZTETÉS  %s:0' % SECE, ki)
        self.mod('bukik')
        self.assertEqual(self.fut()[0], 1)
        self.mod('talan')
        self.assertEqual(self.fut()[0], 2)

    def test_javitas_a_megjelenitesi_uton_bukik(self):
        for ut, kod in (('eszkozok/lapgen/bemenet/minta.py', 'def f(b):\n    return b.b82_sece_javitas()\n'),
                        ('eszkozok/olvaso_szerver/minta.py', "SQL = 'SELECT * FROM thayer_forras_javitas'\n"),
                        ('eszkozok/sqlite_epit.py', 'import lsj_forras_javit as LJ\n')):
            with self.subTest(ut=ut):
                self.ir(ut, kod)
                rc, ki = self.fut()
                self.assertEqual(rc, 1, ki)
                self.assertIn('HIBA  %s:' % ut, ki)
                self.ir(ut, 'x = 1\n')
                self.assertEqual(self.fut()[0], 0)

    def test_importalt_modulban_is_bukik(self):
        self.ir('eszkozok/segito.py', "T = 'adat/sece_javitas.tsv'\n")
        self.assertEqual(self.fut()[0], 0)        # a megjelenítési úton kívül nem lelet
        self.ir('eszkozok/lapgen/bemenet/minta.py', 'import segito\n')
        rc, ki = self.fut()
        self.assertEqual(rc, 1, ki)
        self.assertIn('HIBA  eszkozok/segito.py:1', ki)

    def test_cikkazonositos_feltetel_bukik(self):
        for kod in ("if lap == 'HAMART-001':\n    pass\n", "UJ = frozenset({'HAMART-001'})\n", "D = {('HAMART-001', 'x'): 1}\n",
                    "SQL = \"SELECT 1 FROM e WHERE e.id='HAMART-001'\"\n", "PELDA = 'HAMART-001'\n"):
            for ut in ('eszkozok/lapgen/bemenet/minta.py', 'eszkozok/olvaso_szerver/minta.py'):
                with self.subTest(kod=kod, ut=ut):
                    self.ir(ut, kod)
                    rc, ki = self.fut()
                    self.assertEqual(rc, 1, ki)
                    self.assertIn('cikkazonosítós feltétel', ki)
                    self.ir(ut, 'x = 1\n')

    def test_listan_kivuli_javito_hivas_bukik(self):
        for kod in ('x = nevelo_javit(1)\n', 'x = geresh_javit(1)\n', 'x = f(1, javit=g)\n'):
            with self.subTest(kod=kod):
                self.ir('eszkozok/lapgen/bemenet/minta.py', kod)     # a lista (modul, név) szerint zár
                rc, ki = self.fut()
                self.assertEqual(rc, 1, ki)
                self.assertIn('javító hívás', ki)

    def test_listan_allo_hivas_atmegy_uj_nev_nem(self):
        ut = 'eszkozok/olvaso_szerver/szokartya_szoveg.py'
        self.ir(ut, 'x = geresh_javit(1)\n')
        self.assertEqual(self.fut()[0], 0)
        self.ir(ut, 'x = geresh_javit(1)\ny = masik_javit(2)\n')
        rc, ki = self.fut()
        self.assertEqual(rc, 1, ki)
        self.assertIn('masik_javit', ki)
        self.assertNotIn('geresh_javit', ki)

    def test_listan_allo_feltetel_atmegy_uj_nev_nem(self):
        ut = 'eszkozok/lexikon_general.py'
        self.ir('eszkozok/lapgen/bemenet/minta.py', 'import lexikon_general\n')
        self.ir(ut, "UJ_LAPSZERKEZET = frozenset({'HAMART-001'})\n")
        self.assertEqual(self.fut()[0], 0)
        self.ir(ut, "UJ_LAPSZERKEZET = frozenset({'HAMART-001'})\nSAJAT = {('HAMART-001', 'Jel 22:3'): 'G2652'}\n")
        rc, ki = self.fut()
        self.assertEqual(rc, 1, ki)
        self.assertIn('HIBA  %s:2' % ut, ki)
        self.assertIn('(SAJAT)', ki)

    def test_listan_kivuli_kiveteltabla_bukik(self):
        self.ir('adat/kiejtes_kivetelek.tsv', 'a\nb\n')
        self.ir('adat/uj_kivetelek.tsv', 'a\nb\n')
        self.ir('eszkozok/lapgen/bemenet/minta.py', "A = 'adat/kiejtes_kivetelek.tsv'\n")
        self.assertEqual(self.fut()[0], 0)
        self.ir('eszkozok/lapgen/bemenet/minta.py', "A = 'adat/uj_kivetelek.tsv'\n")
        rc, ki = self.fut()
        self.assertEqual(rc, 1, ki)
        self.assertIn('uj_kivetelek', ki)

    def test_elszamolatlan_meres_bukik(self):
        import elszamolas as E
        with mock.patch.object(E, 'jegyzek_hibak', return_value=['nincs besorolva (új jelölt fájl): naplok/x_itelet.tsv']), \
                mock.patch.object(E, 'jegyzek', return_value=[]), mock.patch.object(E, 'profilok', return_value={}):
            ki = io.StringIO()
            with contextlib.redirect_stdout(ki):
                rc = FK.javitoreteg_futtat(self.d, elszamolas=True)
        self.assertEqual(rc, 1, ki.getvalue())
        self.assertIn('elszámolatlan mérés', ki.getvalue())


class JavitoretegKivetel(unittest.TestCase):
    """A zárt kivétellista a valódi fán: nincs halott bejegyzés, mindegyiknek van indoka."""

    def test_nincs_halott_bejegyzes(self):
        kivetel = FK.JAVITORETEG_KIVETEL
        self.assertEqual(set(kivetel), {'tabla', 'feltetel', 'hivas'})
        for fajta in kivetel.values():
            self.assertTrue(all(fajta.values()))
        for ut in kivetel['tabla']:
            self.assertTrue(os.path.isfile(os.path.join(FK.ROOT, ut)), ut)
        megj = set(FK.megjelenitesi_modulok(FK.ROOT))
        idk = set(FK.MOTIVUM_ID_RX.findall(FK._szoveg(FK.ROOT, FK.MOTIVUMOK).replace('\r\n', '\n')))
        for ut, nev in kivetel['feltetel']:
            self.assertIn(ut, megj)
            self.assertIn(nev, {x[2] for x in FK.cikkazonosito_feltetelek(FK._szoveg(FK.ROOT, ut).lstrip('\ufeff'), idk)}, ut)
        for ut, fn in kivetel['hivas']:
            self.assertIn(ut, megj)
            self.assertIn(fn, FK.javito_hivasok(ast.parse(FK._szoveg(FK.ROOT, ut).lstrip('\ufeff'))), ut)

    def test_a_tematikus_sajat_szo_lelet_marad(self):
        self.assertNotIn(('eszkozok/lexikon_general.py', 'TEMATIKUS_SAJAT_SZO'), FK.JAVITORETEG_KIVETEL['feltetel'])


if __name__ == '__main__':
    unittest.main(verbosity=1)
