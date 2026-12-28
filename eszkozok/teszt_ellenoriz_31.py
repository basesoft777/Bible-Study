#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/teszt_ellenoriz_31.py -- DT-F174a: az eszkozok/ellenoriz.py 31.
szabalya (adat nelkuli szerkezeti blokk nem allhat olvasoi lapon) es a
generator opcionalis-res kezelese (lexikon_general.OPCIONALIS_RESEK).

A repo elo adataval fut (lexikon/ALVIL-001_TUDOMANYOS.md, adat/), a
lapot csak memoriaban modositja.

    python eszkozok/teszt_ellenoriz_31.py
"""

import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import ellenoriz as E  # noqa: E402
import lexikon_general as LG  # noqa: E402

MOTIVUM = 'ALVIL-001'   # F194: az ISTENTISZT-001 új szerkezetű lett; a régi szerkezet mintája a befagyasztott ALVIL-001
M = {'id': MOTIVUM}
LAP = os.path.join(E.ROOT, 'lexikon', '%s_TUDOMANYOS.md' % MOTIVUM)


def _lap():
    with open(LAP, encoding='utf-8') as fh:
        return fh.read().replace('\r\n', '\n')


def _fejlec(res):
    return LG.res_forras_sorok()[(MOTIVUM, res)]['fejlec']


def _2b_beszur(lap, torzs):
    """A 2/b rés a Miért fontos fejléce elé, ahogy a 2026-11-04 előtti generátor írta."""
    kov = _fejlec('miert_fontos')
    span = '%s\n\n%s\n\n' % (_fejlec('2b'), torzs)
    i = lap.index(kov, lap.index('## 2. Szótári háttér'))
    return lap[:i] + span + lap[i:]


REGI_URES = ('A fenti szótári anyagon túli, kiegészítő szótári adatok. Ha nincs ilyen adat, ezt egy sor '
             'jelzi.<!-- olvasói -->\n\n<!-- GENERÁLT-RÉS: 2b | general.py --cel lexikon | forrás: '
             'adat/lexikon_hivatkozasok.tsv -->\n\n' + LG.SZERKEZETI_HELYORZOK['2b'][1] + '\n\n'
             '*Proveniencia: `scope=id:%s | forras=adat/lexikon_hivatkozasok.tsv | ts=2026-11-03`*' % MOTIVUM)


class Szabaly31(unittest.TestCase):
    def setUp(self):
        self.lap = _lap()

    def test_mai_lap_rendben(self):
        # a generátor a lapra nem tette ki az adat nélküli 2/b-t
        self.assertNotIn(_fejlec('2b'), self.lap)
        self.assertEqual(LG.lap_ures_szerkezeti_resek(self.lap, M), [])

    def test_regi_ures_2b_serteses(self):
        lap = _2b_beszur(self.lap, REGI_URES)
        self.assertEqual(LG.lap_ures_szerkezeti_resek(lap, M), ['2b'])

    def test_g15_helyorzo_serteses(self):
        lap = _2b_beszur(self.lap, LG.SZERKEZETI_HELYORZOK['2b'][0])
        self.assertEqual(LG.lap_ures_szerkezeti_resek(lap, M), ['2b'])

    def test_adattal_rendben(self):
        torzs = ('<!-- GENERÁLT-RÉS: 2b | general.py --cel lexikon | forrás: adat/lexikon_hivatkozasok.tsv -->\n\n'
                 '**MCGED G1941 — (részlet)**\n\n> call upon\n\n*Forrás: konkordancia/proba.tsv*\n\n'
                 '*Proveniencia: `scope=id:%s | forras=adat/lexikon_hivatkozasok.tsv | ts=2026-11-04`*' % MOTIVUM)
        self.assertEqual(LG.lap_ures_szerkezeti_resek(_2b_beszur(self.lap, torzs), M), [])

    def test_kutatasi_ures_eredmeny_nem_erintett(self):
        # a kimondott kutatási üres eredmény (CLAUDE.md 3. szabály) nem szerkezeti blokk: a szabály nem nézi
        self.assertNotIn('minosites', LG.OPCIONALIS_RESEK)
        self.assertNotIn('alatamasztas', LG.OPCIONALIS_RESEK)
        lap = self.lap.replace(_fejlec('alatamasztas') + '\n\n',
                               _fejlec('alatamasztas') + '\n\n' + LG.ALATAMASZTAS_NINCS_KAPCSOLAT + '\n\n', 1)
        self.assertEqual(LG.lap_ures_szerkezeti_resek(lap, M), [])


class LxxSzakaszMaiCime(unittest.TestCase):
    """DT-F241dmy 1. (K4): az új generátor lapján az 5. szakasz címe „A Septuaginta görög megfelelői” (`cim.lxx`); ez a
    `res_forras.tsv` rés-határának fejléce, ezért a visszaolvasás ismeri."""

    def test_mai_cim_ismert(self):
        with open(os.path.join(E.ROOT, 'adat', 'lapgen_sablonok.tsv'), encoding='utf-8') as fh:
            (cim,) = [s.split('\t')[1] for s in fh if s.startswith('cim.lxx\t')]
        lap = '## 1. Döntési út\n\nx\n\n## 5. %s\n\ny\n' % cim
        regi = LG.regi_szerkezetre(lap).split('\n')
        self.assertIn('## 3. LXX-fordítói döntések', regi)
        self.assertNotIn('## 5. %s' % cim, regi)


class MiertFontosMaiCime(unittest.TestCase):
    """DT-F241dmo 3. (K4): az új szerkezetű lapon a rés címe „Miért fontos ez a szótári adat” (2026-11-25 óta); a 11. és a
    31. szabály rés-határa ezt is ismeri, más címet nem."""
    ID = 'HAMART-001'

    def setUp(self):
        with open(os.path.join(E.ROOT, 'lexikon', self.ID + '_TUDOMANYOS.md'), encoding='utf-8') as fh:
            self.regi = fh.read().replace('\r\n', '\n')
        self.regi_cim = LG.res_forras_sorok()[(self.ID, 'miert_fontos')]['fejlec']
        self.uj_cim = '### Miért fontos ez a szótári adat'
        # DT-F241dnh 1.: a kiadott lapon a régi vagy az új cím áll, a kettő közül pontosan az egyik
        cimek = [c for c in (self.regi_cim, self.uj_cim) if '\n%s\n' % c in self.regi]
        self.lap_cim = cimek[0] if len(cimek) == 1 else None
        self.torzs = LG.res_torzs_lapbol(self.regi, {'id': self.ID}, 'miert_fontos') if self.lap_cim else None

    def _lap(self, cim):
        self.assertIsNotNone(self.torzs)
        self.assertEqual(self.regi.count('\n%s\n' % self.lap_cim), 1)
        return self.regi.replace('\n%s\n' % self.lap_cim, '\n%s\n' % cim)

    def test_a_cim_a_sablontablae(self):
        with open(os.path.join(E.ROOT, 'adat', 'lapgen_sablonok.tsv'), encoding='utf-8') as fh:
            cimek = [s.split('\t')[1] for s in fh if s.startswith('cim.miert_fontos\t')]
        self.assertEqual(['### ' + c for c in cimek], [self.uj_cim])
        self.assertIn(self.uj_cim, LG.UJ_RES_CIMEK)

    def test_mai_cim_ismert(self):
        lap = self._lap(self.uj_cim)
        self.assertEqual(LG.lap_ures_szerkezeti_resek(lap, {'id': self.ID}), [])
        self.assertEqual(LG.res_torzs_lapbol(lap, {'id': self.ID}, 'miert_fontos'), self.torzs)

    def test_ismeretlen_cim_tovabbra_hiba(self):
        lap = self._lap('### Miért érdekes ez a szótári adat')
        with self.assertRaises(ValueError):
            LG.lap_ures_szerkezeti_resek(lap, {'id': self.ID})


class SzabalyARepon(unittest.TestCase):
    def test_migralt_lap_gatol_regi_lap_jelentes(self):
        # migrált lapon (E28-lista) adat nélküli 2/b nincs; a régi sablonú lap találata JELENTÉS (DT507 (a))
        sor = E.szabaly31_ures_szerkezeti_blokk(E.ALAPERTELMEZETT_ADAT)
        self.assertIn(sor.verdict, ('RENDBEN', 'JELENTÉS'))
        self.assertTrue(all('nem migrált lap' in p for p in sor.peldak), sor.peldak)
        self.assertFalse(any(p.startswith(MOTIVUM) for p in sor.peldak))


class Generator(unittest.TestCase):
    def setUp(self):
        self.lap = _lap()

    def test_regi_ures_2b_lekerul(self):
        lap = _2b_beszur(self.lap, REGI_URES)
        self.assertEqual(LG.opcionalis_resek_torol(lap, M, ['2b']), self.lap)

    def test_visszaallit_es_torol_fixpont(self):
        # a kihagyott rés fejléce a határkereséshez visszakerül, utána a törlés a lapot változatlanul adja vissza
        vissza = LG.opcionalis_res_visszaallit(self.lap, M)
        self.assertIn(_fejlec('2b') + '\n\n' + _fejlec('miert_fontos'), vissza)
        self.assertEqual(LG.opcionalis_res_visszaallit(vissza, M), vissza)
        self.assertEqual(LG.opcionalis_resek_torol(vissza, M, ['2b']), self.lap)

    def test_res_torzs_lapbol_hianyzo_res(self):
        self.assertEqual(LG.res_torzs_lapbol(self.lap, M, '2b'), '')
        # a többi rés határa a kihagyott 2/b mellett is olvasható
        self.assertTrue(LG.res_torzs_lapbol(self.lap, M, 'miert_fontos'))


if __name__ == '__main__':
    unittest.main()
