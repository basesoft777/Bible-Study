#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/teszt_cikk_elszamolas.py -- az `eszkozok/cikk_elszamolas.py` futtatója és egységtesztjei.

    python eszkozok/teszt_cikk_elszamolas.py ID [--mappa M]   # a cikk elszámolásának ellenőrzése
    python eszkozok/teszt_cikk_elszamolas.py                  # egységtesztek ideiglenes mappában
"""

import os
import shutil
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
sys.path.insert(0, os.path.join(ITT, 'karoli_halo'))

import cikk_elszamolas as C  # noqa: E402

MID = 'XX-001'


def ir(ut, *sorok):
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(''.join('\t'.join(s) + '\n' for s in sorok))


class Elszamolas(unittest.TestCase):
    JO = ('B02', 'adat/ketto.tsv', 'potlas', 'nincs sora', 'D35')

    def setUp(self):
        import teszt_karoli_halo as K
        self.ad = K.harom()
        self.d = tempfile.mkdtemp()
        self.m = os.path.join(self.d, 'naplok', 'proba')
        a = lambda n: os.path.join(self.d, 'adat', n)  # noqa: E731
        ir(a('lap_kuszob.tsv'), ('id', 'elerte_kuszobot'), (MID, 'igen'))
        ir(a('motivumok.tsv'), ('id',), (MID,))
        ir(a('lapgen_bemenetek.tsv'), ('id', 'utvonal', 'kotelezo', 'allapot', 'leiras'),
           ('B01', 'adat/egy.tsv', 'igen', 'aktiv', ''), ('B02', 'adat/ketto.tsv', 'igen', 'aktiv', ''))
        ir(a('egy.tsv'), ('motivum', 'x'), (MID, '1'))
        ir(a('ketto.tsv'), ('motivum', 'x'))
        self.meres = os.path.join(self.m, 'teljesseg_%s.tsv' % MID)
        self.bes = os.path.join(self.m, 'teljesseg_%s_karoli_besorolas.tsv' % MID)
        prov_s, prov_k = 'strong=H0001 | n=1', 'szotari_alak=romlás | n=3'
        sorok = [('halo', 'igehely', 'allapot', 'gerinc_a_versben', 'reszlet', 'proveniencia'),
                 ('strong', 'Jób 1:2', 'ELTÉRÉS', 'igen', 'H0001', prov_s)]
        sorok += [('karoli', 'Jób 1:%d' % i, 'ELTÉRÉS', 'igen' if i == 2 else 'nem', 'romlás', prov_k)
                  for i in (1, 2, 3)]
        ir(self.meres, *sorok)
        talalatok = {'Jób 1:%d' % i: (['romlás'], 'ELTÉRÉS', i == 2) for i in (1, 2, 3)}
        B = C.TM.besorolo()
        e = B.besorol(MID, {'H0001'}, {'romlás'}, talalatok, set(talalatok), {}, self.ad)
        B.ir(e, os.path.join(self.m, 'teljesseg_%s_karoli' % MID), MID, {'H0001'}, {'romlás'}, 'proba')
        self.javaslat(self.JO)

    def tearDown(self):
        shutil.rmtree(self.d)

    def javaslat(self, *sorok):
        ir(os.path.join(self.m, 'bemenet_javaslat.tsv'), C.JAVASLAT_FEJ, *sorok)

    def hibak(self, **kw):
        return C.ellenoriz(MID, gyoker=self.d, ad=self.ad, **kw)[0]

    def besorolas_sorai(self):
        with open(self.bes, encoding='utf-8') as f:
            return f.read().splitlines()

    def irj_besorolast(self, sorok):
        ir(self.bes, *[s.split('\t') for s in sorok])

    def egy_hiba(self, reszlet):
        h = self.hibak()
        self.assertTrue(any(reszlet in x for x in h), h)

    def test_hibatlan(self):
        hibak, info = C.ellenoriz(MID, gyoker=self.d, ad=self.ad)
        self.assertEqual(hibak, [])
        self.assertIn('strong háló: 1 sor, ebből ELTÉRÉS 1', info)
        self.assertEqual(self.hibak(mappa='naplok/proba'), [])

    def test_mappa_nulla_es_tobb(self):
        shutil.copytree(self.m, os.path.join(self.d, 'naplok', 'masik'))
        self.egy_hiba('2 találatot ad')
        self.assertEqual(self.hibak(mappa='naplok/proba'), [])
        shutil.rmtree(os.path.join(self.d, 'naplok'))
        self.egy_hiba('0 találatot ad')

    def test_hianyzo_vers(self):
        self.irj_besorolast([s for s in self.besorolas_sorai() if '\tJób 1:3\t' not in s])
        self.egy_hiba('hiányzik a besorolásból: Jób 1:3')

    def test_kettos_vers(self):
        s = self.besorolas_sorai()
        self.irj_besorolast(s + [s[-1]])
        self.egy_hiba('többször áll a besorolásban: Jób 1:3')

    def test_atirt_mezo(self):
        self.irj_besorolast([s.replace('\tmotivumszo\t', '\tmas_lexema\t') for s in self.besorolas_sorai()])
        self.egy_hiba('besoroló:')

    def test_hianyzo_javaslatsor(self):
        self.javaslat()
        self.egy_hiba('hiányzik a javaslatsor: B02')
        os.remove(os.path.join(self.m, 'bemenet_javaslat.tsv'))
        self.egy_hiba('hiányzik a javaslatsor: B02')

    def test_rossz_javaslatertek(self):
        self.javaslat(('B02', 't', 'talan', 'i', 'a'))
        self.egy_hiba('rossz javaslatérték')

    def test_ures_indok_es_alap(self):
        self.javaslat(('B02', 't', 'kivetel', ' ', 'a'))
        self.egy_hiba('üres indok')
        self.javaslat(('B02', 't', 'kivetel', 'i', ''))
        self.egy_hiba('üres alap')

    def test_ismeretlen_es_kettos_bemenet(self):
        self.javaslat(self.JO, ('B99', 't', 'potlas', 'i', 'a'))
        self.egy_hiba('ismeretlen bemenet')
        self.javaslat(self.JO, self.JO)
        self.egy_hiba('kettős javaslatsor: B02')

    def test_mar_potolt_bemenet_sora_maradhat(self):
        self.javaslat(self.JO, ('B01', 'adat/egy.tsv', 'potlas', 'i', 'a'))
        self.assertEqual(self.hibak(), [])


if __name__ == '__main__':
    if len(sys.argv) > 1 and (not sys.argv[1].startswith('-') or sys.argv[1].startswith('--mappa')):
        sys.exit(C.main(sys.argv[1:]))
    unittest.main()
