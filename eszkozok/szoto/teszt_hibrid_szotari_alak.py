#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_hibrid_szotari_alak.py -- a Károli-szótövező (`hibrid.py`, CK változat) regressziós tesztje a KAROLI-SZOTARI-ALAK
ok (F241-D20) hat esetére: a ragos alak a szótári alakra megy, nem önmagára. Két gyökérok:
1. a kisbetűsített tulajdonnévi alak (baálnak, refaimnak, seolban, seolnak, sálemben) a köznévi ágra esett, ahol a
   név töve nem attesztált: a `to()` kisbetűs alaknál is megpróbálja a névágat (feltétel: a tő csak nagybetűvel áll);
2. a torok tőváltó névszó hiányzott a `TOVALTO` táblából (torkában, torkából).
Az ellenpéldák azt védik, hogy a javítás a köznevet és a változatlanul hagyott alakokat nem érinti.

Futtatás: python eszkozok/szoto/teszt_hibrid_szotari_alak.py
"""
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hibrid  # noqa: E402


class SzotariAlak(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hibrid.valtozat('CK')

    def egyezik(self, alak, vart):
        self.assertEqual(hibrid.to(alak), vart, alak)

    def test_hat_eset_kisbetus_nev_es_torok(self):
        # a számláló (folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK) kisbetűsített alakjai
        for alak, vart in (('baálnak', 'Baál'), ('refaimnak', 'Refaim'), ('seolban', 'Seol'), ('seolnak', 'Seol'),
                           ('sálemben', 'Sálem'), ('torkában', 'torok')):
            self.egyezik(alak, vart)

    def test_nagybetus_nev_valtozatlan(self):
        for alak, vart in (('Baálnak', 'Baál'), ('Refaimnak', 'Refaim'), ('Seolban', 'Seol'), ('Seolnak', 'Seol'),
                           ('Sálemben', 'Sálem')):
            self.egyezik(alak, vart)

    def test_torok_tovalto(self):
        for alak in ('torkában', 'torkából', 'torkát', 'torkodat', 'torkom', 'torkuk', 'torkukban'):
            self.egyezik(alak, 'torok')
        self.egyezik('torkot', 'torok')   # a javítás előtt is jó volt

    def test_elemez_modszer(self):
        self.assertEqual(hibrid.elemez('seolban')['modszer'], 'nev')
        self.assertEqual(hibrid.elemez('torkában')['modszer'], 'szabaly')

    def test_ellenpeldak_kozneves_alak_nem_valtozik(self):
        # köznév: a kisbetűs tő a Károliban önállóan áll, nem lesz belőle nagybetűs név
        self.egyezik('istennek', 'isten')
        self.egyezik('seol', 'seol')        # tő maga: nincs mit leválasztani
        self.egyezik('torkolat', 'torkolat')  # a tork- előtag nem a torok ragos alakja
        self.egyezik('fark', 'fark')
        self.egyezik('farkát', 'farok')     # a meglévő tőváltó (fark → farok) érintetlen

    def test_ellenpeldak_koznevi_elemzes_elsobbsege(self):
        # a köznévi ág már elemezte (atyátoknak → atya): a névág nem írja felül
        self.egyezik('atyátoknak', 'atya')
        # a leválasztott tő ritkább nagybetűs névnél, mint a ragos alak (lévita ↛ Lévit): a kisbetűs alak marad
        self.egyezik('lévita', 'lévita')


if __name__ == '__main__':
    unittest.main(verbosity=2)
