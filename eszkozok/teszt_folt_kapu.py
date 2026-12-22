#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_folt_kapu.py -- F294: a folt-kapu (E49, `eszkozok/folt_kapu.py`) tesztje ideiglenes git-repóban.

Ismerten jó és ismerten rossz eset: új javítósor ok nélkül (bukik), okhoz kötve számlálóval (átmegy), hiányos ok
(bukik), `egyedi` ok több előfordulással (bukik) és pontos számmal (átmegy), meglévő sor módosítása (nem új sor),
új kódbeli szótárkulcs (bukik / átmegy), hívással épített kivételszótár, sémahibák, a számláló futtatása (`--futtat`
logikája), és az E49 bekötése a `szabalyok.py`-ba. KI16-K: a `kesz`/`egyedi` ↔ `teljes` hatókör, a meglévő sor javító
mezőjének és a kódbeli értéknek a módosítása, a kézi tábla (átköltöztetés, új `rendszer`/`forras-egyedi` sor, átsorolás,
érvénytelen osztály) és a jelentés első sora („Hibajavítás (ok)”, szakasz-első sor, foltszám, „0 találat”). Futtatás: python eszkozok/teszt_folt_kapu.py
"""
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

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ESZKOZOK)
sys.path.insert(0, os.path.join(ESZKOZOK, 'ellenorzes'))
import folt_kapu as FK  # noqa: E402

THAYER = 'adat/thayer_forras_javitas.tsv'
THAYER_FEJ = 'strong\tsorszam\thiba\ttsv_poz\tsor_poz\telotte\tjavitott_alak\tutana\thossz\tallapot\tindok\tproveniencia'
OK_FEJ = '\t'.join(FK.HIBAOK_OSZLOPOK)
KOT_FEJ = '\t'.join(FK.JAVITOSOR_OSZLOPOK)
KOD = 'eszkozok/lapgen/bemenet/minta.py'
HIBRID = 'eszkozok/szoto/hibrid.py'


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

    def jelentes(self, n=1, m=0, ut='naplok/F1_jelentes.md'):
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
        self.assertEqual(len(self.fut()), 2)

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

    # --- KI16-K: a kézi tábla (2.)
    def kezi_kod(self, *sorok):
        self.ir(FK.KEZI_FORRAS_KOD, 'KEZI = []\nKEZI_HIVATKOZAS = %r\nKEZI_SZOVEG = []\nKEZI_HEBER_SORREND = []\n' % list(sorok))

    def kezi_tabla(self, *sorok):
        self.ir(FK.KEZI_TABLA, '# komment\n%s\n%s\n' % ('\t'.join(FK.KEZI_OSZLOPOK), '\n'.join('\t'.join(s) for s in sorok)))

    @staticmethod
    def kh(strong, alak, cel, osztaly, indok='i'):
        return ['KEZI_HIVATKOZAS', strong, 'horgony ' + alak, 'hivatkozas_kezi', alak, cel, '', osztaly, indok]

    def kezi_alap(self):
        """A base: a kézi sorok még a kódban (a tábla előtti állapot)."""
        self.kezi_kod(('H1', 'horgony 1:1', '1:1', '1:2', 'i'), ('H2', 'horgony 2:1', '2:1', '2:2', 'i'))
        self.alap = self.commit('alap-kezi')

    def test_kezi_atkoltoztetes_nem_uj_sor(self):
        self.kezi_alap()
        self.kezi_kod()
        self.kezi_tabla(self.kh('H1', '1:1', '1:2', 'forras-egyedi', 'más indok'), self.kh('H2', '2:1', '2:2', 'rendszer'))
        self.jelentes()
        fej = self.commit('fej')
        h, j = FK.vizsgalat(self.alap, fej, self.root)
        self.assertEqual(h, [])
        self.assertEqual(len(j), 1)
        self.assertIn('1 régi kézi sor `rendszer`', j[0][2])

    def test_kezi_atkoltoztetes_valtozassal_uj(self):
        self.kezi_alap()
        self.kezi_kod()
        self.kezi_tabla(self.kh('H1', '1:1', '1:3', 'forras-egyedi'), self.kh('H2', '2:1', '2:2', 'rendszer'))
        uz = ' '.join(u for _f, _n, u in self.fut())
        self.assertIn('módosult `forras-egyedi` kézi sor ok nélkül', uz)

    def test_kezi_uj_rendszer_sor_bukik(self):
        self.kezi_tabla(self.kh('H1', '1:1', '1:2', 'rendszer'))
        self.ok('OK1')
        self.kot(FK.KEZI_TABLA, 'KEZI_HIVATKOZAS|H1|horgony 1:1|1:1', 'OK1')
        self.jelentes(1, 1)
        h = [u for _f, _n, u in self.fut(jelentes=False)]
        self.assertEqual(len(h), 1, h)
        self.assertIn('`rendszer` osztállyal', h[0])

    def test_kezi_uj_forras_egyedi_teljes_okkal_atmegy(self):
        self.kezi_tabla(self.kh('H1', '1:1', '1:2', 'forras-egyedi'))
        self.ok('OK1')
        self.kot(FK.KEZI_TABLA, 'KEZI_HIVATKOZAS|H1|horgony 1:1|1:1', 'OK1')
        self.jelentes(1, 1)
        self.assertEqual(self.fut(jelentes=False), [])

    def test_kezi_uj_forras_egyedi_listas_okkal_bukik(self):
        self.kezi_tabla(self.kh('H1', '1:1', '1:2', 'forras-egyedi'))
        self.ok('OK1', allapot='nyitott', hatokor='lista')
        self.kot(FK.KEZI_TABLA, 'KEZI_HIVATKOZAS|H1|horgony 1:1|1:1', 'OK1')
        self.jelentes(1, 1)
        h = [u for _f, _n, u in self.fut(jelentes=False)]
        self.assertEqual(len(h), 1, h)
        self.assertIn('álnegatív-próba', h[0])

    def test_kezi_atsorolas_kotesköteles(self):
        self.kezi_tabla(self.kh('H1', '1:1', '1:2', 'rendszer'))
        self.alap = self.commit('alap-tabla')
        self.kezi_tabla(self.kh('H1', '1:1', '1:2', 'forras-egyedi'))
        self.jelentes(0, 1)
        uz = ' '.join(u for _f, _n, u in self.fut(jelentes=False))
        self.assertIn('átsorolt `forras-egyedi` kézi sor ok nélkül', uz)

    def test_kezi_ervenytelen_osztaly(self):
        self.kezi_tabla(self.kh('H1', '1:1', '1:2', ''))
        uz = ' '.join(u for _f, _n, u in self.fut())
        self.assertIn('érvénytelen osztaly', uz)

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
        self.ir('naplok/F9_jelentes.md', '# F9\n\nRégi szöveg.\n\n## 2. kör\n\nHibajavítás (ok): 1; folt (kézi sor/kivétel): 0\n')
        self.assertEqual(self.fut(jelentes=False), [])

    def test_jelentes_nem_elso_sor_nem_eleg(self):
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.ok('OK1')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        self.ir('naplok/F9_jelentes.md', '# F9\n\nElőbb más.\nHibajavítás (ok): 1; folt (kézi sor/kivétel): 0\n')
        self.assertEqual(len(self.fut(jelentes=False)), 1)

    def test_jelentes_foltszam_kevesebb(self):
        self.ir(FK.KIVETEL_TABLA, 'ok_id\tkulcs\tindok\tdontes_ref\tproveniencia\n')
        self.alap = self.commit('alap-kivetel')
        self.hozzafuz(FK.KIVETEL_TABLA, 'OK1\tK1\ti\t-\tmanual')
        self.hozzafuz(THAYER, thayer_sor('G0002', '1', '7'))
        self.ok('OK1')
        self.kot(THAYER, 'G0002|1|7', 'OK1')
        h = [u for _f, _n, u in self.fut()]
        self.assertEqual(len(h), 1, h)
        self.assertIn('foltszáma (M=0)', h[0])

    def test_nulla_talalat_nem_teljes_okkal(self):
        self.ok('OK-L', allapot='nyitott', hatokor='lap')
        self.ok('OK-T', allapot='nyitott')
        self.ir('naplok/F2_jelentes.md', '# F2\n\nOK-T: 0 találat.\nOK-L a két lapon 0 találat.\nOK-L: 10 találat.\n')
        h = [u for _f, _n, u in self.fut(jelentes=False)]
        self.assertEqual(len(h), 1, h)
        self.assertIn('OK-L', h[0])

    def test_valodi_kezi_tabla_atmeneti_allapota(self):
        # a repó mai kézi táblája: a sémája ép, a rendszer-sorok csak jelzések (a fej-állapot az origin/main-hez)
        h, _j, db = FK.kezi_vizsgalat(FK.ROOT, None, None, *FK.ok_tablak(FK.ROOT, None)[:2])
        self.assertEqual((h, db), ([], 0))

    def test_valodi_leltar_kulcsoszlopai(self):
        # a repó mai táblái tartalmazzák a leltár kulcsoszlopait (különben a kapu némán semmit nem látna)
        kulcsok, hibak = FK.leltar_kulcsai(FK.ROOT, None)
        self.assertEqual(hibak, [])
        for ut in FK.LELTAR_TABLAK:
            self.assertTrue(kulcsok[ut], ut)


if __name__ == '__main__':
    unittest.main(verbosity=1)
