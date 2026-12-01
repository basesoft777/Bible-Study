#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F245: az ismert helyi bukások minősítésének és kapujának tesztjei (`eszkozok/ismert_helyi_kapu.py`)."""
import os
import subprocess
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ismert_helyi_kapu as K  # noqa: E402

FEJLEC = '\t'.join(K.OSZLOPOK)


def sor(fajl='teszt_a.py', teszt='T.test_x', minta='', ok='régi adatbázis', feltetel='az adatbázis újraépítéséig',
        megmert='2026-12-01 main@abcdef1'):
    return '\t'.join([fajl, teszt, minta, ok, feltetel, megmert])


def tabla(*sorok):
    return FEJLEC + '\n' + '\n'.join(sorok) + '\n'


def kimenet_bukas(*nevek):
    ki = ['....']
    for n in nevek:
        ki.append('======================================================================')
        osztaly, _, metodus = n.rpartition('.')
        ki.append('FAIL: %s (__main__.%s.%s)' % (metodus, osztaly or 'T', metodus))
        ki.append('AssertionError: x')
    ki.append('Ran 7 tests in 0.1s')
    ki.append('')
    ki.append('FAILED (failures=%d)' % len(nevek))
    return '\n'.join(ki)


def parse(szoveg):
    return K.sorok_szovegbol(szoveg)


class MinositTeszt(unittest.TestCase):
    def test_zold_marad_zold(self):
        self.assertEqual(K.minosit('teszt_a.py', 'OK', 0, parse(tabla(sor()))), ('zold', []))

    def test_listas_bukas_ismert(self):
        self.assertEqual(K.minosit('teszt_a.py', kimenet_bukas('T.test_x'), 1, parse(tabla(sor()))), ('ismert', ['T.test_x']))

    def test_nem_listas_bukas_bukas(self):
        self.assertEqual(K.minosit('teszt_a.py', kimenet_bukas('T.test_y'), 1, parse(tabla(sor())))[0], 'bukas')

    def test_vegyes_bukas_bukas_de_jelzi_az_ismertet(self):
        all_, ismert = K.minosit('teszt_a.py', kimenet_bukas('T.test_x', 'test_y'), 1, parse(tabla(sor())))
        self.assertEqual((all_, ismert), ('bukas', ['T.test_x']))

    def test_masik_fajl_listas_neve_nem_ment(self):
        self.assertEqual(K.minosit('teszt_b.py', kimenet_bukas('T.test_x'), 1, parse(tabla(sor())))[0], 'bukas')

    def test_ures_lista_minden_bukas(self):
        self.assertEqual(K.minosit('teszt_a.py', kimenet_bukas('T.test_x'), 1, [])[0], 'bukas')

    def test_a_bukasszam_eltereset_konzervativan_bukasnak_veszi(self):
        ki = kimenet_bukas('T.test_x').replace('failures=1', 'failures=2')
        self.assertEqual(K.minosit('teszt_a.py', ki, 1, parse(tabla(sor())))[0], 'bukas')

    def test_hibak_is_szamitanak(self):
        ki = kimenet_bukas('T.test_x').replace('FAIL: test_x', 'ERROR: test_x').replace('failures', 'errors')
        self.assertEqual(K.minosit('teszt_a.py', ki, 1, parse(tabla(sor())))[0], 'ismert')

    def test_kilepesi_kod_2_bukas(self):
        self.assertEqual(K.minosit('teszt_a.py', kimenet_bukas('T.test_x'), 2, parse(tabla(sor())))[0], 'bukas')

    def test_egesz_fajl_sor_a_mintara_illeszkedik(self):
        t = parse(tabla(sor(teszt='*', minta=r"ModuleNotFoundError: No module named 'markupsafe'")))
        ki = "Traceback (most recent call last):\nModuleNotFoundError: No module named 'markupsafe'\n"
        self.assertEqual(K.minosit('teszt_a.py', ki, 1, t), ('ismert', ['*']))

    def test_egesz_fajl_sor_mas_kivetelre_bukas(self):
        t = parse(tabla(sor(teszt='*', minta=r"No module named 'markupsafe'")))
        ki = "Traceback\nModuleNotFoundError: No module named 'flask'\n"
        self.assertEqual(K.minosit('teszt_a.py', ki, 1, t)[0], 'bukas')

    def test_egesz_fajl_sor_nem_fedi_a_tesztbukast(self):
        t = parse(tabla(sor(teszt='*', minta='.*')))
        self.assertEqual(K.minosit('teszt_a.py', kimenet_bukas('T.test_x'), 1, t)[0], 'bukas')


class SzigoruMinositTeszt(unittest.TestCase):
    def test_azonos_metodusnev_masik_osztalyban_bukas(self):
        self.assertEqual(K.minosit('teszt_a.py', kimenet_bukas('Masik.test_x'), 1, parse(tabla(sor())))[0], 'bukas')

    def test_unexpected_success_bukas(self):
        ki = kimenet_bukas('T.test_x').replace('failures=1', 'failures=1, unexpected successes=1')
        self.assertEqual(K.minosit('teszt_a.py', ki, 1, parse(tabla(sor())))[0], 'bukas')

    def test_az_utolso_osszegzo_sor_dont(self):
        ki = 'FAILED (failures=9)\n' + kimenet_bukas('T.test_x')
        self.assertEqual(K.minosit('teszt_a.py', ki, 1, parse(tabla(sor())))[0], 'ismert')

    def test_nevesitett_sor_mintaja_ervenyesul(self):
        t = parse(tabla(sor(minta='AssertionError: x')))
        self.assertEqual(K.minosit('teszt_a.py', kimenet_bukas('T.test_x'), 1, t)[0], 'ismert')
        t = parse(tabla(sor(minta='egészen más ok')))
        self.assertEqual(K.minosit('teszt_a.py', kimenet_bukas('T.test_x'), 1, t)[0], 'bukas')

    def test_egesz_fajl_sor_kilepesi_kod_2_bukas(self):
        t = parse(tabla(sor(teszt='*', minta=r"No module named 'markupsafe'")))
        self.assertEqual(K.minosit('teszt_a.py', "ModuleNotFoundError: No module named 'markupsafe'", 2, t)[0], 'bukas')


class FutViselkedesTeszt(unittest.TestCase):
    """A `teszt_futtat.fut()` viselkedése ideiglenes tesztfájlon: ismert / más bukás / zöld, a kilépési kód és a kimenet alakja."""

    def futtat(self, torzs, lista):
        import io
        import contextlib
        import teszt_futtat as TF
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, 'teszt_a.py'), 'w', encoding='utf-8') as f:
                f.write('import unittest\nclass T(unittest.TestCase):\n' + torzs + '\nif __name__ == "__main__":\n    unittest.main()\n')
            regi = (TF.SZERVER, K.betolt)
            TF.SZERVER = d
            K.betolt = lambda gyoker=None: parse(lista)
            try:
                ki = io.StringIO()
                with contextlib.redirect_stdout(ki):
                    r = TF.fut('teszt_a.py', dict(os.environ), False)
            finally:
                TF.SZERVER, K.betolt = regi
        return r, ki.getvalue()

    def test_ismert_bukas_jelolt_es_nem_bukas(self):
        (kod, _, _, min_), ki = self.futtat('    def test_x(self):\n        self.assertTrue(False)\n', tabla(sor()))
        self.assertEqual((kod, min_), (1, 'ismert'))
        self.assertIn('ISMERT HELYI', ki)
        self.assertNotIn(': HIBA', ki)

    def test_masik_bukas_marad_bukas(self):
        (kod, _, _, min_), ki = self.futtat('    def test_y(self):\n        self.assertTrue(False)\n', tabla(sor()))
        self.assertEqual(min_, 'bukas')
        self.assertNotIn('ISMERT HELYI bukás', ki)

    def test_vegyes_marad_bukas(self):
        torzs = '    def test_x(self):\n        self.assertTrue(False)\n    def test_y(self):\n        self.assertTrue(False)\n'
        (_, _, _, min_), _ = self.futtat(torzs, tabla(sor()))
        self.assertEqual(min_, 'bukas')

    def test_zold(self):
        (kod, _, _, min_), _ = self.futtat('    def test_x(self):\n        pass\n', tabla(sor()))
        self.assertEqual((kod, min_), (0, 'zold'))


class SorTeszt(unittest.TestCase):
    def s(self, **kw):
        return dict(zip(K.OSZLOPOK, sor(**kw).split('\t')))

    def test_rendes_sor(self):
        self.assertEqual(K.sor_hibai(self.s()), [])

    def test_ures_ok_hiba(self):
        self.assertTrue(K.sor_hibai(self.s(ok='')))

    def test_ures_feltetel_hiba(self):
        self.assertTrue(K.sor_hibai(self.s(feltetel='')))

    def test_megmert_alakja(self):
        self.assertTrue(K.sor_hibai(self.s(megmert='2026-12-01')))
        self.assertTrue(K.sor_hibai(self.s(megmert='tegnap main@abcdef1')))

    def test_csillag_sor_mintaja_kotelezo(self):
        self.assertTrue(K.sor_hibai(self.s(teszt='*', minta='')))

    def test_ervenytelen_minta(self):
        self.assertTrue(K.sor_hibai(self.s(teszt='*', minta='(')))

    def test_csillag_minta_tul_tag(self):
        for minta in ('.', '.*', 'x*', 'rövid'):
            self.assertTrue(K.sor_hibai(self.s(teszt='*', minta=minta)), minta)

    def test_teszt_alakja(self):
        self.assertTrue(K.sor_hibai(self.s(teszt='test_x'), tesztfajlok={'teszt_a.py'}))

    def test_ismeretlen_tesztfajl(self):
        self.assertTrue(K.sor_hibai(self.s(fajl='teszt_nincs.py'), tesztfajlok={'teszt_a.py'}))

    def test_fejlec_hiba(self):
        with self.assertRaises(ValueError):
            K.sorok_szovegbol('rossz\tfejlec\n' + sor() + '\n')

    def test_mezoszam_hiba(self):
        with self.assertRaises(ValueError):
            K.sorok_szovegbol(FEJLEC + '\nteszt_a.py\ttest_x\n')


class KapuTeszt(unittest.TestCase):
    """Ideiglenes git-repón: a lista csak a `main` (origin/main) történetében mért bukással bővülhet."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.gyoker = self.tmp.name
        os.makedirs(os.path.join(self.gyoker, 'adat'))
        os.makedirs(os.path.join(self.gyoker, 'eszkozok', 'olvaso_szerver'))
        for f in ('teszt_a.py', 'teszt_b.py'):
            with open(os.path.join(self.gyoker, 'eszkozok', 'olvaso_szerver', f), 'w') as fh:
                fh.write('class T:\n    def test_x(self):\n        pass\n    def test_y(self):\n        pass\n')
        self.regi_root = K.ROOT
        K.ROOT = self.gyoker
        self.g('init', '-q', '-b', 'main')
        self.g('config', 'user.email', 'a@b.c')
        self.g('config', 'user.name', 'x')
        self.ir(tabla(sor()))
        self.main_sha = self.commit('main')
        self.g('update-ref', 'refs/remotes/origin/main', 'HEAD')

    def tearDown(self):
        K.ROOT = self.regi_root
        self.tmp.cleanup()

    def g(self, *a):
        p = subprocess.run(('git',) + a, cwd=self.gyoker, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout.decode().strip()

    def ir(self, szoveg):
        with open(os.path.join(self.gyoker, K.LISTA_UT), 'w', encoding='utf-8', newline='') as f:
            f.write(szoveg)

    def commit(self, uzenet):
        self.g('add', '-A')
        self.g('commit', '-q', '-m', uzenet)
        return self.g('rev-parse', 'HEAD')

    def uj_sor(self, sha, teszt='T.test_y', fajl='teszt_b.py'):
        return sor(fajl=fajl, teszt=teszt, megmert='2026-12-01 main@%s' % sha)

    def test_valtozatlan_lista_rendben(self):
        self.assertEqual(K.kapu('origin/main'), [])

    def test_torles_mindig_szabad(self):
        self.ir(tabla())
        self.assertEqual(K.kapu('origin/main'), [])

    def test_uj_sor_a_main_commitjaval_rendben(self):
        self.ir(tabla(sor(), self.uj_sor(self.main_sha)))
        self.assertEqual(K.kapu('origin/main'), [])

    def test_uj_sor_nem_letezo_commitra_hiba(self):
        self.ir(tabla(sor(), self.uj_sor('1234567')))
        self.assertTrue(any('nem létezik' in h for h in K.kapu('origin/main')))

    def test_uj_sor_ag_commitjara_hiba(self):
        self.g('checkout', '-q', '-b', 'ag')
        self.ir(tabla(sor()))
        open(os.path.join(self.gyoker, 'x.txt'), 'w').write('x')
        ag_sha = self.commit('ag')
        self.ir(tabla(sor(), self.uj_sor(ag_sha)))
        self.assertTrue(any('nem az origin/main története' in h for h in K.kapu('origin/main')))

    def test_uj_sor_ures_oksaggal_hiba(self):
        self.ir(tabla(sor(), sor(fajl='teszt_b.py', teszt='T.test_y', ok='', megmert='2026-12-01 main@%s' % self.main_sha)))
        self.assertTrue(K.kapu('origin/main'))

    def test_ismetlodo_sor_hiba(self):
        self.ir(tabla(sor(), sor()))
        self.assertTrue(any('ismétlődő' in h for h in K.kapu('origin/main')))

    def test_modositott_sor_ujra_ellenorzott(self):
        self.ir(tabla(sor(megmert='2026-12-01 main@1234567')))
        self.assertTrue(any('nem létezik' in h for h in K.kapu('origin/main')))

    def test_uj_sor_tesztnev_nem_allt_a_commiton(self):
        self.ir(tabla(sor(), self.uj_sor(self.main_sha, teszt='T.test_uj')))
        self.assertTrue(any('nem állt a `megmert` commitján' in h for h in K.kapu('origin/main')))

    def test_ismeretlen_tesztfajl_hiba(self):
        self.ir(tabla(sor(), sor(fajl='teszt_nincs.py', teszt='T.t', megmert='2026-12-01 main@%s' % self.main_sha)))
        self.assertTrue(any('nincs ilyen tesztfájl' in h for h in K.kapu('origin/main')))


class ValosListaTeszt(unittest.TestCase):
    """A repó tényleges listája érvényes (a CI-kapu ugyanezt futtatja az alapra vetítve)."""

    def test_a_lista_betoltheto_es_ervenyes(self):
        sorok = K.betolt(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        tf = K.tesztfajlok_listaja() if K.ROOT == os.path.dirname(os.path.dirname(os.path.abspath(__file__))) else None
        for i, s in sorok:
            self.assertEqual(K.sor_hibai(s, tf), [], '%d. sor' % i)

    def test_a_teszt_futtat_a_minositest_hasznalja(self):
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'teszt_futtat.py'), encoding='utf-8') as f:
            sz = f.read()
        self.assertIn('ismert_helyi_kapu.minosit', sz)
        self.assertIn("m != 'bukas'", sz)


if __name__ == '__main__':
    unittest.main()
