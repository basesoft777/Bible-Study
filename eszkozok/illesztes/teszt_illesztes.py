#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Az illesztési leltár és próba tesztje (F241, KI22.13).

A H7451 esete a `minta/` rögzített részletén fut (a main 23692f109 és a BDB-ág cd1ebe1f3 H7451-sorai), ezért
akkor is érvényes marad, ha az adat változik vagy az ág megszűnik. A minta a mai illesztő viselkedését rögzíti: ha a
lapgen illesztője javul (KI23.9), a `[0, 0, 0, 0]` elvárást vele együtt kell átírni. Az élő adatot a `H7451Elo` védi.
"""
import collections
import os
import sys
import unittest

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


class Kimenet(unittest.TestCase):
    """A commitolt próba: minden sorban a tényleges nem haladja meg a várt számot, és a leltár minden függvénye benne van."""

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
