"""A döntés nélkül maradt versek száma a mérés és a döntések különbsége (F241-KI23.26, 8. folt).

A valódi adaton futó két próba (HAMART-001, ISTENTISZT-001) a 0-t várja; a HAMART-001-nél a 2. folt (a mérés
javítása) nélkül 4 a szám, ezért ott a 2. folt nélkül bukik.
"""
import dataclasses
import io
import sys
import unittest

import kozos
from lapgen import bemenet, fo
from lapgen.dontetlen import dontes_nelkul
from lapgen.szamitas import vizsgalat
from lapgen.szoveg import MotivumId
import lexikon_general as LG

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class Szabaly(unittest.TestCase):
    def test_hianyzo_dontes(self):
        self.assertEqual(dontes_nelkul({'1Móz 1:1', '1Móz 1:2'}, ['1Móz 1:1'], (), lambda h: (h,)), ('1Móz 1:2',))

    def test_tartomany_es_csoporttag(self):
        kibont = lambda h: ('A 1:1', 'A 1:2') if h == 'A 1:1-2' else (h,)
        self.assertEqual(dontes_nelkul({'A 1:1', 'A 1:2', 'A 1:3'}, ['A 1:1-2'], {'A 1:3'}, kibont), ())

    def test_meres_nelkul(self):
        self.assertEqual(dontes_nelkul(None, [], (), lambda h: (h,)), ())


class Lapgen(unittest.TestCase):
    def _modell(self, azonosito):
        b = bemenet.Bemenet(kozos.GYOKER)
        return vizsgalat.szamit(fo.Kornyezet(b, MotivumId(azonosito), None))

    def test_valodi_adat(self):
        for azonosito in kozos.MINTALAPOK:
            with self.subTest(azonosito):
                self.assertEqual(self._modell(azonosito).dontetlen, 0)

    def test_hianyzo_dontes_szamit(self):
        regi = vizsgalat.dontes_be.b05_versek
        vizsgalat.dontes_be.b05_versek = lambda b, m: regi(b, m) | {'Nincs 1:1'}
        try:
            m = self._modell('ISTENTISZT-001')
        finally:
            vizsgalat.dontes_be.b05_versek = regi
        self.assertGreater(m.dontetlen, 0)
        vizsgalat.kapu(m)
        with self.assertRaises(vizsgalat.KapuHiba):
            vizsgalat.kapu(dataclasses.replace(m, dontetlen=0))


class Regi(unittest.TestCase):
    """A régi generátor (`lexikon_general.py`): a szám és az összeadás mondata."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, kozos.ESZKOZOK + "/ellenorzes")
        import allitas_adat
        cls.adat = {a: allitas_adat.Adat(a) for a in kozos.MINTALAPOK}

    def _ut(self, azonosito):
        a = self.adat[azonosito]
        return LG.blokk_dontesi_ut(a.m, a.sorai)[0]

    def test_valodi_adat(self):
        for azonosito in kozos.MINTALAPOK:
            with self.subTest(azonosito):
                self.assertIn('Döntés nélkül maradt vers: 0.', self._ut(azonosito))

    def test_hianyzo_dontes(self):
        a = self.adat['ISTENTISZT-001']
        elotte = LG.dontesi_ut_adat(a.m, a.sorai)
        regi = LG.teljesseg_versek
        LG.teljesseg_versek = lambda mid, utotag='': (regi(mid, utotag) if utotag
                                                      else regi(mid) | {'Nincs 1:1'})
        try:
            utana = LG.dontesi_ut_adat(a.m, a.sorai)
            szoveg = self._ut('ISTENTISZT-001')
        finally:
            LG.teljesseg_versek = regi
        self.assertEqual(utana['nyitva'], elotte['nyitva'] + 1)
        self.assertIn('Döntés nélkül maradt vers: %d.' % utana['nyitva'], szoveg)


if __name__ == '__main__':
    unittest.main()
