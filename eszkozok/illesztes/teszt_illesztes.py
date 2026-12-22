#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Az illesztési leltár és próba tesztje (F241, KI22.13).

A H7451 esete a `minta/` rögzített részletén fut (a main 23692f109 és a BDB-ág cd1ebe1f3 H7451-sorai), ezért
akkor is érvényes marad, ha az adat változik vagy az ág megszűnik.
Az `--ertek lapgen_pelda` számlálót ugyanezen a mintán az `Ertek` védi (utolsó sor, a `proba()` hiánya, nincs fájlírás). A minta a mai illesztő viselkedését rögzíti: ha a
lapgen illesztője javul (KI23.9), a `[0, 0, 0, 0]` elvárást vele együtt kell átírni. Az élő adatot a `H7451Elo` védi.
"""
import collections
import contextlib
import io
import os
import sys
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import leltar as L  # noqa: E402

MINTA = os.path.join(ITT, 'minta')


def minta(nev):
    with open(os.path.join(MINTA, nev), encoding='utf-8') as f:
        return L.tsv(szoveg=f.read())


def szakaszszamok(szakaszok, mind):
    h = L.gerinc_pelda(L.csoportosit(minta(szakaszok)),
                       {r['Strong_padded']: r['Teljes_szocikk'] for r in minta('h7451_bdb_angol.tsv')},
                       minta('h7451_vers_jelentes.tsv'), mind)
    return h, collections.Counter(v for v in h.values() if L.letezik(v))


NEGY = [('BDB8033', '-/1/-'), ('BDB8033', '-/3/-'), ('BDB8034', '-/1/-'), ('BDB8034', '-/2/-')]


class H7451(unittest.TestCase):
    def test_minden_sorral_a_terv_szamai(self):
        h_a, a = szakaszszamok('h7451_szakaszok_alap.tsv', True)
        h_u, u = szakaszszamok('h7451_szakaszok_bdbag.tsv', True)
        self.assertEqual([23, 32, 48, 44], [a[k] for k in NEGY])
        self.assertEqual([0, 0, 0, 0], [u[k] for k in NEGY])
        elveszett, _kapott, nullara = L.osszevet_hozzarendeles(h_a, h_u)
        self.assertGreater(elveszett, 0)
        self.assertEqual({('H7451', k) for k in NEGY}, set(nullara) & {('H7451', k) for k in NEGY})

    def test_a_lapgen_szurt_bemenetevel(self):
        _h, a = szakaszszamok('h7451_szakaszok_alap.tsv', False)
        _h, u = szakaszszamok('h7451_szakaszok_bdbag.tsv', False)
        self.assertEqual([23, 32, 48, 41], [a[k] for k in NEGY])
        self.assertEqual([0, 0, 0, 0], [u[k] for k in NEGY])


class Ertek(unittest.TestCase):
    """Az `--ertek lapgen_pelda` számláló a rögzített mintán."""

    FAJLOK = {'adat/bdb_szakaszok.tsv': 'h7451_szakaszok_alap.tsv',
              'adat/bdb_vers_jelentes.tsv': 'h7451_vers_jelentes.tsv'}

    def adatok(self):
        return (L.csoportosit(minta('h7451_szakaszok_alap.tsv')),
                {r['Strong_padded']: r['Teljes_szocikk'] for r in minta('h7451_bdb_angol.tsv')},
                minta('h7451_vers_jelentes.tsv'))

    def futtat(self, *kapcsolok):
        """(kilépési kód, stdout) a mintán; a `kiir` hívása vagy bármely írásra nyitás hiba."""
        szak, en, vj = self.adatok()
        sorok = {'adat/bdb_szakaszok.tsv': [r for l in szak.values() for r in l], 'adat/bdb_vers_jelentes.tsv': vj}
        nyit = open

        def csak_olvas(fajl, mode='r', *a, **kw):
            self.assertFalse(set(mode) & set('wax+'), 'írás: %s' % fajl)
            return nyit(fajl, mode, *a, **kw)
        ki = io.StringIO()
        with mock.patch.object(L, 'tsv', lambda rel: sorok[rel]), mock.patch.object(L, 'angol_bdb', lambda: en), \
                mock.patch.object(L, 'kiir', side_effect=AssertionError('kiir')), \
                mock.patch('builtins.open', csak_olvas), \
                mock.patch.object(sys, 'argv', ['leltar.py'] + list(kapcsolok)), contextlib.redirect_stdout(ki):
            kod = L.main()
        return kod, ki.getvalue()

    def test_utolso_sor_es_a_proba_hianya(self):
        import szamlalo_pontossag as SZ
        h = L.gerinc_pelda(*self.adatok(), False)
        hiany = len(h) - sum(1 for v in h.values() if v)      # a `proba()` pelda_szocikk sorának vart - tenyleges
        self.assertEqual(22, hiany)
        kod, ki = self.futtat('--ertek', 'lapgen_pelda')
        self.assertEqual(1, kod)
        self.assertEqual('ÉRTÉK: %d' % hiany, ki.rstrip('\n').split('\n')[-1])
        self.assertEqual(hiany, SZ.szamlalo_kimenet_ertelmez(ki)[0])

    def test_a_talalatok_visszakovethetok(self):
        h = L.gerinc_pelda(*self.adatok(), False)
        t = L.nem_azonositott(*self.adatok())
        self.assertEqual({k for k, v in h.items() if not v}, {(st, sorszam) for st, sorszam, _h in t})
        self.assertTrue(all(hiv for _st, _s, hiv in t))

    def test_az_osszevettel_egyutt_tiltott(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as h:
            self.futtat('--ertek', 'lapgen_pelda', '--osszevet', 'a', 'b')
        self.assertEqual(2, h.exception.code)


class H7451Elo(unittest.TestCase):
    """Az élő adat védelme: a H7451 négy szakaszának legyen példahelye (a lánc bármely adatcseréje után is)."""

    def test_a_negy_szakasznak_van_peldahelye(self):
        def h7451(rel):
            return [r for r in L.tsv(rel) if r['strong'] == 'H7451']
        h = L.gerinc_pelda(L.csoportosit(h7451('adat/bdb_szakaszok.tsv')), L.angol_bdb(),
                           h7451('adat/bdb_vers_jelentes.tsv'), False)
        c = collections.Counter(v for v in h.values() if L.letezik(v))
        self.assertEqual([], [k for k in NEGY if not c[k]])


class Seged(unittest.TestCase):
    def test_eltunt_szakasz_latszik(self):
        szak = minta('h7451_szakaszok_alap.tsv')
        en = {r['Strong_padded']: r['Teljes_szocikk'] for r in minta('h7451_bdb_angol.tsv')}
        vj = minta('h7451_vers_jelentes.tsv')
        alap = L.gerinc_pelda(L.csoportosit(szak), en, vj)
        for kulcs in NEGY:
            uj = L.gerinc_pelda(L.csoportosit([r for r in szak if (r['bdb_id'], r['utvonal']) != kulcs]), en, vj)
            self.assertIn(('H7451', kulcs), L.osszevet_hozzarendeles(alap, uj)[2])

    def test_megszunt_szakasz_elveszett_hivatkozas(self):
        alap = {('H1', '1'): ('b', '1'), ('H1', '2'): ('b', '1')}
        uj = {('H1', '1'): (L.NINCS, ('b', '1')), ('H1', '2'): ('b', '1')}
        self.assertEqual((1, 0, {}), L.osszevet_hozzarendeles(alap, uj))

    def test_osszevet(self):
        a, b = ('a', '1'), ('b', '1')
        alap = {('H1', '1'): a, ('H1', '2'): a, ('H1', '3'): None}
        uj = {('H1', '1'): b, ('H1', '2'): None, ('H1', '3'): b}
        elveszett, kapott, nullara = L.osszevet_hozzarendeles(alap, uj)
        self.assertEqual((1, 1), (elveszett, kapott))
        self.assertEqual({('H1', a): (2, 0)}, nullara)

    def test_szamlalo_str(self):
        s = L._SzamlaloStr('abc')
        s.find('a')
        s.find('x')
        self.assertEqual(1, s.hiany)


class MeroSegedek(unittest.TestCase):
    def test_horgony_csak_uj_szocikknel(self):
        sorok = [{'bdb_id': 'a'}, {'bdb_id': 'a'}, {'bdb_id': 'a'}, {'bdb_id': 'b'}]
        e = [['jelolo_nelkul', '', None] for _ in sorok]
        self.assertEqual([3], L.horgony_keresett(sorok, e))

    def test_kezi_javitas_a_nem_illeszthetot_nem_szamolja(self):
        def javit(_st, hiv, j):
            if j[0] == 'rossz':
                raise SystemExit('nem illeszthető')
            return hiv
        talalt = []
        L.javit_egyenkent(javit, 'H1', [], ['jo', 'rossz'], talalt)
        self.assertEqual(['jo'], talalt)

    def test_kiemel_a_valodi_fuggvennyel(self):
        from lapgen.bemenet import kartya as K
        celok = {('H1', 'k'): [('1Móz 1:1', '1'), ('1Móz 9:9', '2')], ('H1', 'mas'): [('1Móz 1:1', '3')]}
        self.assertEqual((1, 1, 1), L.kiemel_merese(K.kiemel, celok, {('H1', 'k'): ['lásd 1Móz 1:1.']}))

    def test_alak_elofordulas(self):
        self.assertEqual(1, L.alak_elofordulas('1Kin 18:24-25; 1Kin 18:245', '18:24'))

    def test_javitopar_merese(self):
        def fv(szoveg, st, javitasok):
            for a, b in javitasok[st]:
                szoveg = szoveg.replace(a, b)
            return szoveg
        self.assertEqual((2, 1, 1, 2), L.javitopar_merese(fv, {'H1': [('x', 'y'), ('q', 'w')]}, {'H1': 'x'}, {}))


class Kimenet(unittest.TestCase):
    """A commitolt próba: minden sorban a tényleges nem haladja meg a várt számot, és a leltár minden függvénye benne van."""

    def test_a_leltarban_a_potolt_illesztok(self):
        with open(os.path.join(L.KI_MAPPA, 'leltar.tsv'), encoding='utf-8') as f:
            nevek = {r['fuggveny'] for r in L.tsv(szoveg=f.read())}
        for nev in ('Gerinc.pelda_kulcs', 'Gerinc.tartomanyban', 'bdb_tartomanyban', 'bdb_rovidites.atiras_javit',
                    'bdb_rovidites._sorrend_csere', 'bdb_rovidites.betu_javit', 'bdb_rovidites.zarojel_javit',
                    'hu_illeszt.szocikkhatar_kezi'):
            self.assertIn(nev, nevek)

    def test_a_readme_minden_nema_hianyt_kimond(self):
        with open(os.path.join(L.KI_MAPPA, 'README.md'), encoding='utf-8') as f:
            readme = f.read().replace(' ', '').replace('\u00a0', '')
        with open(os.path.join(L.KI_MAPPA, 'proba.tsv'), encoding='utf-8') as f:
            proba = L.tsv(szoveg=f.read())
        # a 119 jelölős sor a README-ben 10 (elakad) + 109 (horgonnyal) bontásban áll
        hianyok = {r['hiany'] for r in proba if int(r['hiany']) and r['fuggveny'] != 'hu_illeszt.strong_illeszt'}
        self.assertEqual([], sorted(h for h in hianyok | {'10', '109'} if h not in readme))

    def test_proba_tsv(self):
        def olvas(nev):
            with open(os.path.join(L.KI_MAPPA, nev), encoding='utf-8') as f:
                return L.tsv(szoveg=f.read())
        proba = olvas('proba.tsv')
        self.assertTrue(proba)
        for r in proba:
            self.assertEqual(int(r['vart']) - int(r['tenyleges']), int(r['hiany']), r)
            self.assertGreaterEqual(int(r['hiany']), 0, r)
        self.assertEqual({r['fuggveny'] for r in olvas('leltar.tsv')}, {r['fuggveny'] for r in proba})


if __name__ == '__main__':
    unittest.main()
