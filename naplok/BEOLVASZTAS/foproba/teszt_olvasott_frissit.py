#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Az `olvasott_frissit.py` feltételei saját példán: mind a négy megállás, és a jó eset (F241-KI23.26).

    python naplok/BEOLVASZTAS/foproba/teszt_olvasott_frissit.py"""
import hashlib
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import olvasott_frissit as O  # noqa: E402

A, B, C = ('H0001', '1'), ('H0002', '2'), ('H0003', '3')


def h(t):
    return hashlib.sha256(t.encode('utf-8')).hexdigest()[:16]


def teljes(r):
    return ' '.join(x for x in (r['jel'], r['szoveg']) if x)


def sor(k, szoveg, **m):
    return dict({'strong': k[0], 'sorszam': k[1], 'jel': '1', 'szoveg': szoveg, 'utvonal': '1', 'eredet': '-'}, **m)


def csere(k, poz, regi, uj, lanc='ki23_7j'):
    return {'azon': lanc + '-1', 'lanc': lanc, 'mezo': 'szoveg', 'pozicio': str(poz), 'regi': regi, 'uj': uj, 'fajta': 'csere'}


class Merleg(unittest.TestCase):
    def setUp(self):
        self.alap = {A: sor(A, '׳י alma'), B: sor(B, 'körte'), C: sor(C, 'dió')}
        self.ma = {k: dict(v) for k, v in self.alap.items()}
        self.ma[A]['szoveg'] = 'י׳ alma'
        self.olv = [{'strong': k[0], 'sorszam': k[1], 'itelet': 'folytatas', 'szoveg_hash': h(teljes(v))} for k, v in self.alap.items()]
        self.naplo = {A: [csere(A, 0, '׳י', 'י׳')]}

    def fut(self, vart=(A,)):
        return O.merleg(self.olv, self.alap, self.ma, self.naplo, h, teljes, vart)

    def bukik(self, minta, **k):
        with self.assertRaisesRegex(O.Allj, minta):
            self.fut(**k)

    def test_jo_eset_es_az_eredet_nem_szamit(self):
        self.ma[A]['eredet'] = 'ki23_7j'
        self.assertEqual(self.fut(), {A: h('1 י׳ alma')})

    def test_nem_vart_vagy_elmaradt_sor(self):
        self.bukik('elmaradt: H0002/2', vart=(A, B))
        self.bukik('nem várt: H0001/1', vart=())

    def test_naplozatlan_valtozas(self):
        self.ma[A]['szoveg'] = 'י׳ almák'
        self.bukik('H0001 1: naplózatlan')

    def test_nem_szoveg_mezo_valtozasa(self):
        self.ma[B]['utvonal'] = '2'
        self.bukik('H0002 2: naplózatlan .*utvonal')

    def test_mas_alap(self):
        self.alap[C]['szoveg'] = 'mogyoró'
        self.bukik('H0003 3: az alap szövege nem az olvasott')

    def test_rossz_pozicio(self):
        self.naplo[A][0]['pozicio'] = '1'
        self.bukik('a régi alak nem áll')

    def test_a_vart_nevsor(self):
        self.assertEqual((len(O.VART), len(set(O.VART)), O.LANCOK), (11, 11, ('bdb_igehely', 'ki23_7j', 'ki16_7')))


if __name__ == '__main__':
    unittest.main()
