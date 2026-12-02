#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F251: a lapgen-tesztsor kapujának tesztjei (`eszkozok/lapgen_teszt_kapu.py`): bukás-értelmezés, minősítés, listaszabály."""
import os
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lapgen_teszt_kapu as K  # noqa: E402

SEP = '=' * 70
VONAL = '-' * 70


def bukas(modul, osztaly, metodus, uzenet, fajta='FAIL'):
    return [SEP, '%s: %s (%s.%s.%s)' % (fajta, metodus, modul, osztaly, metodus), VONAL, 'Traceback (most recent call last):',
            '  File "x.py", line 1, in %s' % metodus, 'AssertionError: %s' % uzenet, '']


def kimenet(*blokkok, futott=10):
    sorok = ['..F..F....']
    for b in blokkok:
        sorok += b
    sorok += [VONAL, 'Ran %d tests in 1.0s' % futott, '']
    sorok.append('FAILED (failures=%d)' % len(blokkok) if blokkok else 'OK')
    return '\n'.join(sorok) + '\n'


def lista_sor(fajl='teszt_kartya.py', teszt='Arnyekmondat.test_a', minta='nyelvi bevezetője', megmert='2026-12-01 main@e0624ed1'):
    return {'tesztfajl': fajl, 'teszt': teszt, 'minta': minta, 'ok': 'elavult teszt', 'feltetel': 'a Z13-ig', 'megmert': megmert}


def mind_letezik(fajl, teszt):
    return True


class Ertelmezes(unittest.TestCase):
    def test_a_bukas_neve_es_blokkja(self):
        ki = kimenet(bukas('teszt_kartya', 'Arnyekmondat', 'test_a', "'x' != 'A szócikk nyelvi bevezetője.'"),
                     bukas('teszt_eleje', 'Szakaszrend', 'test_b', 'not found'))
        b = K.bukasok(ki)
        self.assertEqual([(f, t) for f, t, _ in b], [('teszt_kartya.py', 'Arnyekmondat.test_a'), ('teszt_eleje.py', 'Szakaszrend.test_b')])
        self.assertIn('nyelvi bevezetője', b[0][2])
        self.assertNotIn('nyelvi bevezetője', b[1][2])   # a blokk nem folyik át a következő bukásba
        self.assertEqual(K.osszegzo(ki), (10, 2))

    def test_importhiba_csillag(self):
        ki = '\n'.join([SEP, 'ERROR: teszt_uj (unittest.loader._FailedTest.teszt_uj)', VONAL, 'ImportError: x', VONAL,
                        'Ran 1 test in 0.1s', '', 'FAILED (errors=1)'])
        self.assertEqual([(f, t) for f, t, _ in K.bukasok(ki)], [('teszt_uj.py', '*')])

    def test_subtest_bukas(self):
        b = bukas('teszt_kartya', 'AtvettTetelek', 'test_a10', 'x')
        b[1] += ' [H0127]'
        c = bukas('teszt_kartya', 'AtvettTetelek', 'test_a10', 'y')
        c[1] += ' (i=3)'
        ki = kimenet(b, c)
        self.assertEqual([(f, t) for f, t, _ in K.bukasok(ki)], [('teszt_kartya.py', 'AtvettTetelek.test_a10')] * 2)
        self.assertEqual(K.osszegzo(ki), (10, 2))

    def test_osztalyszintu_hiba_a_modul_fajljara(self):
        ki = '\n'.join([SEP, 'ERROR: setUpClass (teszt_kartya.Arnyekmondat)', VONAL, 'RuntimeError: nincs lap', VONAL,
                        'Ran 3 tests in 0.1s', '', 'FAILED (errors=1)'])
        self.assertEqual([(f, t) for f, t, _ in K.bukasok(ki)], [('teszt_kartya.py', 'Arnyekmondat.setUpClass')])
        ujak, _, jelzes = K.minosit(ki, [(2, lista_sor())], mind_letezik)
        self.assertEqual(len(ujak), 1)
        self.assertIn('nem futott', jelzes[0])                 # nem „zöld”: a teszt nem futott

    def test_nincs_osszegzo(self):
        self.assertIsNone(K.osszegzo('....\n'))


class Minosites(unittest.TestCase):
    def test_ismert_bukas_nem_uj(self):
        ki = kimenet(bukas('teszt_kartya', 'Arnyekmondat', 'test_a', 'A szócikk nyelvi bevezetője.'))
        ujak, ismertek, jelzes = K.minosit(ki, [(2, lista_sor())], mind_letezik)
        self.assertEqual((ujak, ismertek, jelzes), ([], [('teszt_kartya.py', 'Arnyekmondat.test_a')], []))

    def test_listan_nem_allo_bukas_uj(self):
        ki = kimenet(bukas('teszt_kolofon', 'Jovahagyas', 'test_c', 'valami'))
        ujak, _, _ = K.minosit(ki, [(2, lista_sor())], mind_letezik)
        self.assertEqual([(f, t) for f, t, _ in ujak], [('teszt_kolofon.py', 'Jovahagyas.test_c')])

    def test_mas_okbol_bukik_uj(self):
        ki = kimenet(bukas('teszt_kartya', 'Arnyekmondat', 'test_a', 'KeyError: sz9'))
        ujak, ismertek, _ = K.minosit(ki, [(2, lista_sor())], mind_letezik)
        self.assertEqual(len(ujak), 1)
        self.assertIn('más okból', ujak[0][2])
        self.assertEqual(ismertek, [])

    def test_zold_listas_teszt_csak_jelzes(self):
        ujak, ismertek, jelzes = K.minosit(kimenet(), [(2, lista_sor())], mind_letezik)
        self.assertEqual((ujak, ismertek), ([], []))
        self.assertEqual(len(jelzes), 1)
        self.assertIn('zöld', jelzes[0])

    def test_eltunt_listas_teszt_csak_jelzes(self):
        _, _, jelzes = K.minosit(kimenet(), [(2, lista_sor())], lambda f, t: False)
        self.assertIn('eltűnt', jelzes[0])

    def test_mentett_kimenetnel_nem_zold(self):
        # F251 ellenőr 1, 5.: a mentett (esetleg részleges) kimenetben nem bukott listás teszt nem „zöld: kivehető”
        _, _, jelzes = K.minosit(kimenet(), [(2, lista_sor())], mind_letezik, teljes=False)
        self.assertEqual(len(jelzes), 1)
        self.assertNotIn('zöld', jelzes[0])
        self.assertIn('nem bukott a mentett kimenetben', jelzes[0])

    def test_a_minta_a_fejsorra_nem_illeszkedik(self):
        # F251 ellenőr 1, 2.: a fejsor tesztneve nem menti fel a más okból bukó tesztet
        ki = kimenet(bukas('teszt_kartya', 'Arnyekmondat', 'test_a_nyelvi_bevezeto', 'KeyError: sz9'))
        sor = lista_sor(teszt='Arnyekmondat.test_a_nyelvi_bevezeto', minta='nyelvi_bevezeto \\(teszt_kartya')
        ujak, _, _ = K.minosit(ki, [(2, sor)], mind_letezik)
        self.assertEqual(len(ujak), 1)

    def test_a_forrassorral_szukitett_minta_illeszkedik(self):
        b = bukas('teszt_resek', 'Szakirodalom', 'test_b', 'False is not true')
        b.insert(5, "    self.assertTrue(any(s.endswith('(Keresve: OpenAlex)') for s in sorok))")
        sor = lista_sor('teszt_resek.py', 'Szakirodalom.test_b',
                        r"s\.endswith\('\(Keresve: OpenAlex\)'\)[\s\S]*AssertionError: False is not true")
        ujak, ismertek, _ = K.minosit(kimenet(b), [(2, sor)], mind_letezik)
        self.assertEqual((ujak, len(ismertek)), ([], 1))
        masik = bukas('teszt_resek', 'Szakirodalom', 'test_b', 'False is not true')   # ugyanaz az üzenet, másik assert
        masik.insert(5, "    self.assertTrue(any(s.endswith('(Carr, 2020)') for s in sorok))")
        ujak, _, _ = K.minosit(kimenet(masik), [(2, sor)], mind_letezik)
        self.assertEqual(len(ujak), 1)


class Sorszabaly(unittest.TestCase):
    def test_ervenyes_sor(self):
        self.assertEqual(K.sor_hibai(lista_sor()), [])

    def test_minta_kotelezo_es_szuk(self):
        self.assertTrue(K.sor_hibai(lista_sor(minta='')))
        self.assertTrue(K.sor_hibai(lista_sor(minta='.*')))
        self.assertTrue(K.sor_hibai(lista_sor(minta='(?:x)?' * 3)))   # üres szövegre is illeszkedik

    def test_altalanos_minta_hiba(self):
        # F251 ellenőr 1, 2.: a csak általános szöveg (és a traceback kerete) nem minta
        for m in ('AssertionError: False is not true', 'AssertionError: False is not true :', 'AssertionError: x',
                  r'Traceback \(most recent call last\)', r'Traceback \(most recent', r'\w{12}[\s\S]*',
                  r'File "x\.py", line 12, in test_a_vitatott', r'ValueError: TypeError: KeyError'):
            self.assertTrue(K.sor_hibai(lista_sor(minta=m)), m)
        for m in (r"s\.endswith\('\(Keresve: OpenAlex\)'\)[\s\S]*AssertionError: False is not true",
                  r'AssertionError: 0 != 1 : HAMART\-001', 'nyelvi bevezetője'):
            self.assertEqual(K.sor_hibai(lista_sor(minta=m)), [], m)

    def test_megmert_alak(self):
        self.assertTrue(K.sor_hibai(lista_sor(megmert='ma')))

    def test_fejlec_hiba(self):
        with self.assertRaises(ValueError):
            K.sorok_szovegbol('a\tb\n')

    def test_futtat_mentett_kimenettel(self):
        with tempfile.TemporaryDirectory() as d:
            ut = os.path.join(d, 'ki.txt')
            with open(ut, 'w', encoding='utf-8') as f:
                f.write(kimenet(bukas('teszt_uj_modul_nincs', 'T', 'test_z', 'x')))
            self.assertEqual(K.futtat(ut), 1)


class ValosLista(unittest.TestCase):
    def test_a_repo_listaja_ervenyes(self):
        self.assertEqual(K.kapu(None), [])


if __name__ == '__main__':
    unittest.main()
