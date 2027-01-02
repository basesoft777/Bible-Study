#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A beir_ismert.py szabályai és a lista belső rendje (F241-KI23.26); a repó tábláit nem olvassa.

    python naplok/BEOLVASZTAS/ismert/teszt_beir_ismert.py"""
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import beir_ismert as B  # noqa: E402


def r(muv, regi, uj, azon='x'):
    return dict(azonosito=azon, fajl='t.tsv', muvelet=muv, regi=regi, uj=uj)


class Szabaly(unittest.TestCase):
    T = ['a\tb', '1\tx', '2\ty', 'Egy mondat. Másik mondat.', '']

    def _b(self, *sorok):
        T, hiba, db = B.beir(list(sorok), lambda ut: self.T)
        return T['t.tsv'], hiba, db

    def test_csere_uj_sor_es_mondat(self):
        t, hiba, db = self._b(r('csere', '1⇥x', '1⇥z'), r('uj_sor', '1⇥z', '9⇥w'), r('mondat', 'Másik mondat.', 'Új mondat.'))
        self.assertEqual((hiba, db), ([], dict(csere=1, uj_sor=1, mondat=1)))
        self.assertEqual(t, ['a\tb', '1\tz', '9\tw', '2\ty', 'Egy mondat. Új mondat.', ''])
        self.assertEqual(self.T[1], '1\tx')         # a bemenet nem változik

    def test_mas_ag_helyorzoje(self):
        T, hiba, _db = B.beir([r('csere', '1⇥DT~F9a', '2⇥DT~F9a')], lambda ut: ['1\tDT-F9a'])
        self.assertEqual((hiba, T['t.tsv']), ([], ['2\tDT-F9a']))

    def test_ami_megallit(self):
        for sor in (r('csere', '1⇥q', '1⇥z'),       # a régi sor nem áll
                    r('csere', '1⇥x', '2⇥y'),       # az új sor már áll
                    r('csere', '1⇥x', '1⇥x⇥x'),     # más mezőszám
                    r('csere', '1⇥x', '1⇥x'), r('torles', '1⇥x', 'y'), r('mondat', 'mondat', 'x')):
            self.assertEqual(len(self._b(sor)[1]), 1, sor)


class Lista(unittest.TestCase):
    def test_darabszam_es_azonositok(self):
        s = B.lista(os.path.join(B.ITT, 'lap_csere.tsv'))
        self.assertEqual(len({x['azonosito'] for x in s}), len(s))
        db = {}
        for x in s:
            db[x['lepes'], x['muvelet']] = db.get((x['lepes'], x['muvelet']), 0) + 1
            self.assertTrue(x['dontes'].startswith('DT-F241ism') and x['ki_dontott'], x['azonosito'])
        self.assertEqual(db, {('ismert_szotar', 'csere'): 2, ('ismert_lap', 'csere'): 29, ('ismert_lap', 'uj_sor'): 15, ('ismert_lap', 'mondat'): 1})

    def test_minden_elfogadott_pont_benne_van(self):
        s = {x['pont'] for x in B.lista(os.path.join(B.ITT, 'lap_csere.tsv'))}
        self.assertEqual({p for p in s if p.endswith('. pont')}, {'%d. pont' % n for n in range(1, 16)})
        self.assertEqual({p for p in s if p.endswith('technikai sor')}, {'%d. technikai sor' % n for n in (27, 128, 138)})


if __name__ == '__main__':
    unittest.main()
