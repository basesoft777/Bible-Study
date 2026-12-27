#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_kis_kapuk.py -- F243: a `kis_kapuk.py` négy kapujának tesztje (ideiglenes git-repóban, a valódi repóhoz nem nyúl).

Futtatás a repó gyökeréből:
    python eszkozok/ellenorzes/tesztek/test_kis_kapuk.py
"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest

_ITT = os.path.dirname(os.path.abspath(__file__))
_ELLENORZES = os.path.dirname(_ITT)
_REPO = os.path.dirname(os.path.dirname(_ELLENORZES))
sys.path.insert(0, _ELLENORZES)

import kis_kapuk as KK  # noqa: E402
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import ideiglenes_hely as IH  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

WRAPPER = ("import sys\nsys.stdout.reconfigure(encoding='utf-8')\nsys.stderr.reconfigure(encoding='utf-8')\n")
FEJ = '---\nfeladat: %d\ncim: próba\nallapot: %s\nmunka: %s\nir: [%s]\n---\n\n# próba\n'


class CsvWrapper(unittest.TestCase):
    def test_csv_quote_none_es_quotechar_rendben(self):
        s = "import csv\nr = csv.reader(f, delimiter='\\t', quoting=csv.QUOTE_NONE, quotechar=None)\n"
        self.assertEqual(KK.csv_hibak(s), [])

    def test_csv_quotechar_nelkul_hiba(self):
        s = "import csv\nr = csv.reader(f, delimiter='\\t', quoting=csv.QUOTE_NONE)\nw = csv.writer(g)\n"
        self.assertEqual(KK.csv_hibak(s), [2, 3])

    def test_from_import_is(self):
        self.assertEqual(KK.csv_hibak("from csv import DictReader\nx = DictReader(f)\n"), [2])

    def test_csv_kivetel_indokkal(self):
        s = "# kis_kapuk: csv-kivetel valódi vesszős CSV\nimport csv\nr = csv.reader(f)\n"
        self.assertEqual(KK.csv_hibak(s), [])

    def test_kivetel_indok_nelkul_nem_er(self):
        s = "# kis_kapuk: csv-kivetel\nimport csv\nr = csv.reader(f)\n"
        self.assertEqual(KK.csv_hibak(s), [3])

    def test_csv_nelkul_nincs_hiba(self):
        self.assertEqual(KK.csv_hibak("x = 1\n"), [])

    def test_wrapper_hianyzik(self):
        self.assertTrue(KK.wrapper_hiba("import sys\nif __name__ == '__main__':\n    print(1)\n"))

    def test_wrapper_megvan(self):
        self.assertFalse(KK.wrapper_hiba(WRAPPER + "if __name__ == '__main__':\n    print(1)\n"))

    def test_wrapper_hasattr_es_textiowrapper(self):
        s1 = ("import sys\nif hasattr(sys.stdout, 'reconfigure'):\n    sys.stdout.reconfigure(encoding='utf-8')\n"
              "if hasattr(sys.stderr, 'reconfigure'):\n    sys.stderr.reconfigure(encoding='utf-8')\n"
              "if __name__ == '__main__':\n    pass\n")
        s2 = ("import io, sys\nsys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')\n"
              "sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')\nif __name__ == '__main__':\n    pass\n")
        self.assertFalse(KK.wrapper_hiba(s1))
        self.assertFalse(KK.wrapper_hiba(s2))

    def test_rossz_kodolas_nem_er(self):
        s = "import sys\nsys.stdout.reconfigure(encoding='cp1250')\nif __name__ == '__main__':\n    pass\n"
        self.assertTrue(KK.wrapper_hiba(s))

    def test_modul_main_nelkul_nem_kell(self):
        self.assertFalse(KK.wrapper_hiba("def f():\n    return 1\n"))

    # F243.8 (a külső átnézés 6–7. lelete)
    def test_wrapper_stderr_nelkul_hiba(self):
        s = "import sys\nsys.stdout.reconfigure(encoding='utf-8')\nif __name__ == '__main__':\n    pass\n"
        self.assertTrue(KK.wrapper_hiba(s))

    def test_main_csak_kommentben_nem_szkript(self):
        self.assertFalse(KK.wrapper_hiba("# a __main__ blokk máshol van\ndef f():\n    return 1\n"))

    def test_main_forditott_osszevetes_is_szkript(self):
        self.assertTrue(KK.wrapper_hiba("if '__main__' == __name__:\n    print(1)\n"))

    def test_csv_modul_alias(self):
        self.assertEqual(KK.csv_hibak("import csv as c\nr = c.reader(f)\n"), [2])

    def test_csv_fuggveny_alias(self):
        self.assertEqual(KK.csv_hibak("from csv import reader as olvaso\nr = olvaso(f)\n"), [2])

    def test_sajat_reader_nem_csv(self):
        self.assertEqual(KK.csv_hibak("import csv\ndef reader(f):\n    return f\nx = reader(1)\n"), [])

    def test_kivetel_sztringben_nem_er(self):
        s = "import csv\nM = '# kis_kapuk: csv-kivetel ez nem komment'\nr = csv.reader(f)\n"
        self.assertEqual(KK.csv_hibak(s), [3])

    def test_kivetel_sor_vegen_nem_er(self):
        s = "import csv\nr = csv.reader(f)  # kis_kapuk: csv-kivetel sor végén\n"
        self.assertEqual(KK.csv_hibak(s), [2])


class Repo(unittest.TestCase):
    """Ideiglenes git-repó: alap-commit, majd a PR-commit; a `futtat` a kettő közti diffet nézi."""

    def setUp(self):
        self.d = tempfile.mkdtemp(prefix='kis_kapuk_')
        self.git('init', '-q', '-b', 'main')
        self.git('config', 'user.email', 'teszt@pelda.invalid')
        self.git('config', 'user.name', 'teszt')
        self.git('config', 'core.autocrlf', 'false')
        os.makedirs(os.path.join(self.d, 'eszkozok'))
        shutil.copy(os.path.join(_REPO, 'eszkozok', 'feladatok.py'), os.path.join(self.d, 'eszkozok', 'feladatok.py'))
        self.ir('generalt_proba/a.md', 'próba\n')
        self.ir('eszkozok/regi.py', 'x = 1\n')
        self.ir('F901_EGY_BRIEF.md', FEJ % (901, 'nem_indult', 'adat', 'adat/x.tsv'))
        self.ir('F902_KETTO_BRIEF.md', FEJ % (902, 'nem_indult', 'ertelmezo', 'motivumok/X-001.md'))
        self.ir('F903_HAROM_BRIEF.md', FEJ % (903, 'nem_indult', 'adat', 'adat/y.tsv'))
        self.commit('alap')
        self.alap = self.git('rev-parse', 'HEAD').strip()

    def tearDown(self):
        IH.torol_fa(self.d)

    def git(self, *args):
        return subprocess.run(('git',) + args, cwd=self.d, check=True, stdout=subprocess.PIPE).stdout.decode('utf-8')

    def ir(self, ut, szoveg):
        teljes = os.path.join(self.d, *ut.split('/'))
        os.makedirs(os.path.dirname(teljes), exist_ok=True)
        with open(teljes, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def commit(self, uz):
        self.git('add', '-A')
        self.git('commit', '-q', '-m', uz)

    def kodok(self):
        hibak, jelzes = KK.futtat(self.alap, 'HEAD', gyoker=self.d)
        return sorted(h[0] for h in hibak), sorted(j[0] for j in jelzes)

    def test_tiszta_pr(self):
        self.ir('eszkozok/uj.py', WRAPPER + "if __name__ == '__main__':\n    print(1)\n")
        self.commit('pr')
        self.assertEqual(self.kodok(), ([], []))

    def test_generalt_proba_torles_hiba(self):
        self.git('rm', '-q', 'generalt_proba/a.md')
        self.commit('pr')
        self.assertEqual(self.kodok()[0], ['K3'])

    def test_generalt_proba_kimozgatas_hiba_bovites_nem(self):
        os.makedirs(os.path.join(self.d, 'mas'))
        self.git('mv', 'generalt_proba/a.md', 'mas/a.md')
        self.ir('generalt_proba/b.md', 'új próba\n')
        self.commit('pr')
        self.assertEqual(self.kodok()[0], ['K3'])

    def test_valtozott_szkript_csv_es_wrapper(self):
        self.ir('eszkozok/regi.py', "import csv\nr = csv.reader(open('a.tsv'))\nif __name__ == '__main__':\n    pass\n")
        self.commit('pr')
        self.assertEqual(self.kodok()[0], ['K1', 'K2'])

    def test_nem_valtozott_fajl_nem_szamit(self):
        self.ir('eszkozok/regi2.py', "import csv\nr = csv.reader(open('a.tsv'))\n")
        self.commit('alap2')
        self.alap = self.git('rev-parse', 'HEAD').strip()
        self.ir('masik.md', 'x\n')
        self.commit('pr')
        self.assertEqual(self.kodok(), ([], []))

    def test_egy_brief_csak_jelzes(self):
        self.ir('F902_KETTO_BRIEF.md', FEJ % (902, 'fut', 'ertelmezo', 'motivumok/X-001.md'))
        self.commit('pr')
        self.assertEqual(self.kodok(), ([], ['K5']))

    def test_csomag_ertelmezovel_hiba(self):
        self.ir('F901_EGY_BRIEF.md', FEJ % (901, 'fut', 'adat', 'adat/x.tsv'))
        self.ir('F902_KETTO_BRIEF.md', FEJ % (902, 'fut', 'ertelmezo', 'motivumok/X-001.md'))
        self.commit('pr')
        self.assertEqual(self.kodok(), (['K4'], ['K5', 'K5']))

    def test_csomagolhato_csomag_rendben(self):
        self.ir('F901_EGY_BRIEF.md', FEJ % (901, 'fut', 'adat', 'adat/x.tsv'))
        self.ir('F903_HAROM_BRIEF.md', FEJ % (903, 'lezarva', 'adat', 'adat/y.tsv'))
        self.commit('pr')
        self.assertEqual(self.kodok(), ([], ['K5', 'K5']))

    def test_uj_nem_indult_brief_nem_szamit(self):
        self.ir('F904_NEGY_BRIEF.md', FEJ % (904, 'nem_indult', 'ertelmezo', 'motivumok/Y-001.md'))
        self.ir('F905_OT_BRIEF.md', FEJ % (905, 'nem_indult', 'ertelmezo', 'motivumok/Z-001.md'))
        self.commit('pr')
        self.assertEqual(self.kodok(), ([], []))


UJ_FAJL = 'dontesek' + '/uj/claude_x.md'   # összefűzve: a hivatkozás-kapu (E27) ne konkrét fájlnak lássa
SOR_JO = "| DT-F1a | t | k | (a) | (a) | 🟢 | (a) — szerkesztői döntés (a szerkesztő, 2026-11-30, szó szerint): „csináljuk”. |"
SOR_ROSSZ = "| DT-F1b | t | k | (a) | (a) | 🟢 | (a) — szerkesztői döntés (a szerkesztő, 2026-11-30): csináljuk. |"
SOR_MAS = "| DT-F1c | t | k | (a) | (a) | 🟢 | (a) — az integrátor javaslata, indok nélkül. |"


class IdezetKapu(unittest.TestCase):
    """K6 (F0.74): az új vagy módosított döntéssor „szerkesztői döntés”-e idézet nélkül."""

    def test_sor_szintu(self):
        self.assertFalse(KK.idezet_hibas(SOR_JO))
        self.assertTrue(KK.idezet_hibas(SOR_ROSSZ))
        self.assertFalse(KK.idezet_hibas(SOR_MAS))
        self.assertFalse(KK.idezet_hibas('szerkesztői döntés, de nem táblázatsor'))
        self.assertTrue(KK.idezet_hibas(SOR_ROSSZ.replace('DT-F1b', 'DT988')))
        # az integrátori forrásformula nem szerkesztői mondat
        self.assertFalse(KK.idezet_hibas('| DT-F1d | t | k | (a) | (a) | 🟢 | (a) — szerkesztői döntés (az integrátor, a felhasználó felhatalmazásával). |'))
        # az idézetnek a formula után kell állnia (a kérdés-oszlop idézete nem elég)
        self.assertTrue(KK.idezet_hibas('| DT-F1e | „Git” kérdés | k | (a) | (a) | 🟢 | (a) — szerkesztői döntés (a szerkesztő): csináljuk. |'))


class IdezetKapuRepo(Repo):
    def setUp(self):
        super().setUp()
        self.ir('DONTESEK.md', '| DT1 | t | k | (a) | (a) | 🟢 | (a) — szerkesztői döntés (a szerkesztő): régi, idézet nélkül. |\n')
        self.commit('regi sor')
        self.alap = self.git('rev-parse', 'HEAD').strip()

    def test_regi_sor_nem_szamit(self):
        self.ir('masik.md', 'x\n')
        self.commit('pr')
        self.assertEqual(self.kodok(), ([], []))

    def test_uj_fajl_hianyzo_idezet_hiba(self):
        self.ir(UJ_FAJL, SOR_ROSSZ + '\n')
        self.commit('pr')
        self.assertEqual(self.kodok()[0], ['K6'])

    def test_uj_fajl_helyes_sor_rendben(self):
        self.ir(UJ_FAJL, SOR_JO + '\n' + SOR_MAS + '\n')
        self.commit('pr')
        self.assertEqual(self.kodok(), ([], []))

    def test_modositott_regi_sor_hiba(self):
        self.ir('DONTESEK.md', '| DT1 | t | k | (a) | (a) | 🟢 | (a) — szerkesztői döntés (a szerkesztő): módosítva, még mindig idézet nélkül. |\n')
        self.commit('pr')
        self.assertEqual(self.kodok()[0], ['K6'])


if __name__ == '__main__':
    unittest.main(verbosity=1)
