#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A leltar.py tesztje kis mesterséges táblákon: python eszkozok/szotar_alap/leltar/teszt_leltar.py"""
import io
import json
import os
import sqlite3
import sys
import tempfile
import unicodedata
import unittest
from contextlib import redirect_stdout

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import leltar as L  # noqa: E402

AB = '\u05d0\u05b8\u05d1'                      # héber szó pontozással
LOGOS = '\u03bb\u03cc\u03b3\u03bf\u03c2'       # görög szó
NFD = unicodedata.normalize('NFD', LOGOS)      # bontott alak: a U+0301 kombináló jel kívül esik a görög tartományon
ARCHE = '\u1f00\u03c1\u03c7\u1fc7'               # görög szó a bővített blokk (U+1F00-1FFF) betűivel
CELLAK = {
    ('H1', 1): '',                                                                  # üres cella
    ('H1', 2): '"%s%s" %s\u05be%s \u200f%s\u05c3 ' % (AB, LOGOS, AB, AB, AB),       # héber-görög, maqaf, irányjel
    ('H1', 3): '%s %s \ufb2a\u05b8 \u05f3\u05d9 [\u2026] \u2026' % (NFD, AB),       # NFD, kész betűalak, jelek
    ('H1', 4): '%s 12:3 %s Gen 1:1, 5: Obad 8' % (AB, AB),                      # hivatkozás héberen belül
    ('H2', 1): 'Ps 1:1 then Ps 2:2 then Ps 3:3',
    ('H4', 2): 'Ps 7:1',                                                            # szöveges rendezésnél a 10 a 2 elé kerül
    ('H4', 10): 'Ps 8:1',
    ('H5', 1): '%s see Obad. 9' % ARCHE,                                            # rövidítéspont utáni versszám
    ('H6', 1): 'Deut 2:8:59 and Ps 4:4, Ps 4:4, Ps 5:5 and 1234:5',                 # kihagyott számok
    ('H7', 1): 'Ps 2:2 Ps 1:1',                                                     # fordított sorrend
}
HIVATKOZASOK = [
    ('H1', 1, '12:3'), ('H1', 2, 'Gen 1:1'), ('H1', 3, ', 5'), ('H1', 4, 'Obadiah 8'), ('H1', 5, 'Exod 50:1'),
    ('H2', 1, '3:3'), ('H2', 2, '1:1'), ('H2', 3, '2:2'), ('H2', 4, '3:3'),        # az első kimaradhat, a többi köthető
    ('H3', 1, 'Gen 2:2'),                                                          # nincs cellája
    ('H4', 2, '7:1'), ('H4', 10, '8:1'),
    ('H5', 1, 'Obad 9'),
    ('H6', 1, '2:8'), ('H6', 2, '4:4'),
    ('H7', 1, '1:1'), ('H7', 2, '2:2'),
]


def tabla(ut, fej, sorok):
    with io.open(ut, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(['# GENERÁLT: próba', '\t'.join(fej)] + ['\t'.join(s) for s in sorok]) + '\n')


class Leltar(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        adat = os.path.join(cls.tmp.name, 'adat')
        os.makedirs(adat)
        tabla(os.path.join(adat, 'szoveg.tsv'), ['strong', 'sorszam', 'szoveg'],
              [(s, str(n), t) for (s, n), t in CELLAK.items()])
        tabla(os.path.join(adat, 'hiv.tsv'), ['strong', 'sorszam', 'poz', 'nyers'],
              [(s, str(n), str(n * 10), ny) for s, n, ny in HIVATKOZASOK])
        konfig = os.path.join(cls.tmp.name, 'konfig.json')
        with io.open(konfig, 'w', encoding='utf-8') as f:
            json.dump({'retegek': [{'nev': 'p', 'szoveg_tabla': 'szoveg.tsv', 'szoveg_oszlop': 'szoveg',
                                    'cella_kulcs': ['strong', 'sorszam'], 'hivatkozas_tabla': 'hiv.tsv',
                                    'hivatkozas_oszlopok': ['strong', 'sorszam', 'poz', 'nyers']}]}, f)
        cls.epitesek = []
        for i in (1, 2):
            db = os.path.join(cls.tmp.name, '%d.db' % i)
            with redirect_stdout(io.StringIO()):
                L.main(['--gyoker', cls.tmp.name, '--kimenet', db, '--konfig', konfig])
            c = sqlite3.connect(db)
            cls.epitesek.append((c.execute('SELECT * FROM elem ORDER BY strong, sorszam, elemszam').fetchall(),
                                 c.execute('SELECT * FROM kotetlen ORDER BY strong, sorszam').fetchall(),
                                 c.execute('SELECT * FROM kihagyott ORDER BY strong, sorszam, kezdet').fetchall()))
            c.close()
        cls.elem, cls.kotetlen, cls.kihagyott = cls.epitesek[0]

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def cella(self, strong, n):
        return [e for e in self.elem if (e[2], e[3]) == (strong, n)]

    def tipus(self, strong, n, tipus):
        return [e[8] for e in self.cella(strong, n) if e[5] == tipus]

    def test_visszaepites(self):
        for (strong, n), szoveg in CELLAK.items():
            elemek = self.cella(strong, n)
            self.assertEqual(''.join(e[8] for e in elemek), szoveg)
            self.assertEqual([e[4] for e in elemek], list(range(1, len(elemek) + 1)))
            for e in elemek:
                self.assertEqual(szoveg[e[6]:e[6] + e[7]], e[8])
        self.assertEqual(self.cella('H1', 1), [])

    def test_heber_gorog_jel(self):
        self.assertEqual(self.tipus('H1', 2, 'heber'), [AB, AB + '\u05be' + AB, AB + '\u05c3'])
        self.assertEqual(self.tipus('H1', 2, 'gorog'), [LOGOS])
        self.assertEqual(self.tipus('H1', 3, 'gorog'), NFD.split('\u0301'))
        self.assertEqual(self.tipus('H1', 3, 'heber'), [AB, '\ufb2a\u05b8', '\u05d9'])
        self.assertEqual(self.tipus('H1', 3, 'jel'), ['\u05f3', '[\u2026]'])
        self.assertTrue(any('\u2026' in s for s in self.tipus('H1', 3, 'sima')))

    def test_hivatkozas(self):
        self.assertEqual(self.tipus('H1', 4, 'hivatkozas'), ['12:3', '1:1', '5', '8'])
        self.assertEqual([e[9] for e in self.cella('H1', 4) if e[5] == 'hivatkozas'], [1, 2, 3, 4])
        # mohó keresés a 3:3-nál elszaladna; a lehető legtöbb kötés három
        self.assertEqual([e[9] for e in self.cella('H2', 1) if e[5] == 'hivatkozas'], [2, 3, 4])

    def test_kotetlen(self):
        self.assertEqual(self.kotetlen, [('p', 'H1', 5, 50, 'Exod 50:1', 'nem_illesztheto'),
                                         ('p', 'H2', 1, 10, '3:3', 'nem_illesztheto'),
                                         ('p', 'H3', 1, 10, 'Gen 2:2', 'nincs_szakasz'),
                                         ('p', 'H6', 1, 10, '2:8', 'nem_illesztheto'),
                                         ('p', 'H7', 1, 10, '1:1', 'nem_illesztheto')])

    def test_sorszam_szamkent(self):
        for n, vers in ((2, '7:1'), (10, '8:1')):
            self.assertEqual(self.tipus('H4', n, 'hivatkozas'), [vers])

    def test_bovitett_gorog_es_rovidites(self):
        self.assertEqual(self.tipus('H5', 1, 'gorog'), [ARCHE])
        self.assertEqual(self.tipus('H5', 1, 'hivatkozas'), ['9'])

    def test_kihagyott(self):
        szoveg = CELLAK['H6', 1]
        elso = szoveg.index('4:4')
        self.assertEqual([k for k in self.kihagyott if k[1] == 'H6'], [
            ('p', 'H6', 1, szoveg.index('2:8:59'), '2:8:59', 'nem_jelolt_alak'),
            ('p', 'H6', 1, szoveg.index('4:4', elso + 1), '4:4', 'tobb_elofordulas'),
            ('p', 'H6', 1, szoveg.index('5:5'), '5:5', 'nincs_ilyen_hivatkozas'),
            ('p', 'H6', 1, szoveg.index('1234:5'), '1234:5', 'nem_jelolt_alak')])
        self.assertEqual([k[4:] for k in self.kihagyott if k[1] == 'H7'], [('1:1', 'sorrendutkozes')])

    def test_hibas_bemenet(self):
        with tempfile.TemporaryDirectory() as t:
            os.makedirs(os.path.join(t, 'adat'))
            fej = ['strong', 'sorszam', 'szoveg']
            tabla(os.path.join(t, 'adat', 'rovid.tsv'), fej, [('H1', '1')])
            with self.assertRaises(ValueError):
                list(L.tsv_sorok(os.path.join(t, 'adat', 'rovid.tsv'), fej))
            tabla(os.path.join(t, 'adat', 'ketto.tsv'), fej, [('H1', '1', 'a'), ('H1', '1', 'b')])
            tabla(os.path.join(t, 'adat', 'hiv.tsv'), ['strong', 'sorszam', 'poz', 'nyers'], [])
            with self.assertRaises(ValueError):
                L.reteg_epit(t, {'nev': 'p', 'szoveg_tabla': 'ketto.tsv', 'szoveg_oszlop': 'szoveg',
                                 'cella_kulcs': ['strong', 'sorszam'], 'hivatkozas_tabla': 'hiv.tsv',
                                 'hivatkozas_oszlopok': ['strong', 'sorszam', 'poz', 'nyers']})

    def test_cim_allando(self):
        cimek = [e[0] for e in self.elem]
        self.assertEqual(len(cimek), len(set(cimek)))
        self.assertEqual(cimek[0], 'p/H1/2/1')
        self.assertEqual(self.epitesek[0], self.epitesek[1])


if __name__ == '__main__':
    unittest.main()
