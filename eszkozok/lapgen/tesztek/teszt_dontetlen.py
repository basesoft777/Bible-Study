"""A döntés nélkül maradt versek száma a mérés és a döntések különbsége (F241-KI23.26, 8. folt).

A valódi adaton futó próbák (HAMART-001, ISTENTISZT-001) a 0-t várják; a mérés blokklistájából csak a döntéssorral
hivatkozott csoport tagja döntött, ezért egy csoportsor elvételére a szám nő.
"""
import dataclasses
import io
import os
import re
import sys
import unittest

import kozos
from lapgen import bemenet, fo, regresszio
from lapgen.dontetlen import dontes_nelkul, hivatkozas, hivatkozott_tagok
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


# a motívumfájl kézi mondata, amely azt állítja, hogy a mérés minden verséről döntés született
MONDATOK = {'HAMART-001': 'egyenkénti vagy csoportos döntés született',
            'ISTENTISZT-001': 'döntés nélkül egy sem maradt'}


def _mondat_ellenorzes(azonosito, dontetlen):
    """A motívumfájl mondata csak akkor maradhat, ha nincs döntés nélküli vers."""
    with open(os.path.join(kozos.GYOKER, 'motivumok', azonosito + '.md'), encoding='utf-8') as f:
        all_a_mondat = MONDATOK[azonosito] in f.read()
    if all_a_mondat and dontetlen:
        raise AssertionError('motivumok/%s.md: a „%s” mondat hamis, mert %d vers döntés nélkül maradt'
                             % (azonosito, MONDATOK[azonosito], dontetlen))
    return all_a_mondat


def _legnagyobb_csoportsor(azonosito):
    """A motívum legnagyobb csoportos döntéssorának igehelye (a döntésnaplóból)."""
    jeloltek = vizsgalat.dontes_be.b04_jeloltek(bemenet.Bemenet(kozos.GYOKER), MotivumId(azonosito))
    return max((j for j in jeloltek if j.csoport_versszam), key=lambda j: j.csoport_versszam).igehely.kod


class Hivatkozas(unittest.TestCase):
    LISTA = [{'halo': 'a', 'blokk': 'x', 'igehely': 'A 1:1'}, {'halo': 'b', 'blokk': 'x', 'igehely': 'A 1:2'},
             {'halo': 'a', 'blokk': 'y', 'igehely': 'A 1:3'}]

    def test_csak_a_hivatkozott_csoport_tagja(self):
        self.assertEqual(hivatkozott_tagok(self.LISTA, [hivatkozas('lista (halo=a, blokk=x), t'), None]), {'A 1:1'})
        self.assertEqual(hivatkozott_tagok(self.LISTA, [hivatkozas('lista (blokk=x)')]), {'A 1:1', 'A 1:2'})
        self.assertEqual(hivatkozott_tagok(self.LISTA, []), set())

    def test_hivatkozas_nelkuli_sor(self):
        self.assertIsNone(hivatkozas('Károli-KH; napló: x'))


class Lapgen(unittest.TestCase):
    def _modell(self, azonosito):
        b = bemenet.Bemenet(kozos.GYOKER)
        return vizsgalat.szamit(fo.Kornyezet(b, MotivumId(azonosito), None))

    def test_valodi_adat(self):
        for azonosito in kozos.MINTALAPOK:
            with self.subTest(azonosito):
                self.assertEqual(self._modell(azonosito).dontetlen, 0)

    def test_hianyzo_dontes_szamit(self):
        regi = vizsgalat.dontes_be.b05_teljesseg

        def tobblettel(b, motivum, mai_strongok):
            keresesek = regi(b, motivum, mai_strongok)
            keresesek[0].versek = keresesek[0].versek | {'Nincs 1:1'}
            return keresesek

        vizsgalat.dontes_be.b05_teljesseg = tobblettel
        try:
            m = self._modell('ISTENTISZT-001')
        finally:
            vizsgalat.dontes_be.b05_teljesseg = regi
        self.assertGreater(m.dontetlen, 0)
        vizsgalat.kapu(m)
        with self.assertRaises(vizsgalat.KapuHiba):
            vizsgalat.kapu(dataclasses.replace(m, dontetlen=0))

    def test_elvett_csoportdontes_szamit(self):
        regi = vizsgalat.dontes_be.b04_jeloltek
        for azonosito in kozos.MINTALAPOK:
            with self.subTest(azonosito):
                elvett = _legnagyobb_csoportsor(azonosito)
                vizsgalat.dontes_be.b04_jeloltek = lambda b, m: tuple(
                    j for j in regi(b, m) if not (j.csoport_versszam and j.igehely.kod == elvett))
                try:
                    m = self._modell(azonosito)
                finally:
                    vizsgalat.dontes_be.b04_jeloltek = regi
                self.assertGreater(m.dontetlen, 0)
                with self.assertRaises(AssertionError):
                    _mondat_ellenorzes(azonosito, m.dontetlen)

    def test_motivumfajl_mondata(self):
        for azonosito in kozos.MINTALAPOK:
            with self.subTest(azonosito):
                self.assertTrue(_mondat_ellenorzes(azonosito, self._modell(azonosito).dontetlen))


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

    def test_elvett_csoportdontes_szamit(self):
        regi = LG.jeloltek_sorok
        for azonosito in kozos.MINTALAPOK:
            with self.subTest(azonosito):
                a = self.adat[azonosito]
                elotte = LG.dontesi_ut_adat(a.m, a.sorai)['nyitva']
                sor = max((r for r in regi() if r['id'] == azonosito and hivatkozas(r['forras_kereses'])),
                          key=lambda r: int((re.search(r'(\d+) vers', r['forras_kereses']) or [0, 0])[1]))
                LG.jeloltek_sorok = lambda: [r for r in regi() if r is not sor]
                try:
                    utana = LG.dontesi_ut_adat(a.m, a.sorai)['nyitva']
                finally:
                    LG.jeloltek_sorok = regi
                self.assertGreater(utana, elotte)


class Meres(unittest.TestCase):
    """A regresszió független számlálója (`regresszio._szamolt_dontesi_ut`) valódi adaton."""

    def _nyitva(self, azonosito):
        bent = {v for r in regresszio._tabla_sorai(os.path.join(kozos.GYOKER, regresszio.ELOFORDULAS_TSV))
                if r['id'] == azonosito for v in regresszio._versek(r['igehely'])}
        return regresszio._szamolt_dontesi_ut(azonosito, kozos.GYOKER, bent)[2]

    def test_valodi_adat(self):
        for azonosito in kozos.MINTALAPOK:
            with self.subTest(azonosito):
                self.assertEqual(self._nyitva(azonosito), 0)

    def test_elvett_csoportdontes_szamit(self):
        regi = regresszio._tabla_sorai
        for azonosito in kozos.MINTALAPOK:
            with self.subTest(azonosito):
                elvett = _legnagyobb_csoportsor(azonosito)
                regresszio._tabla_sorai = lambda ut: [
                    r for r in regi(ut) if not (ut.endswith('jeloltek.tsv') and r['id'] == azonosito
                                                and r['igehely'] == elvett and hivatkozas(r['forras_kereses']))]
                try:
                    n = self._nyitva(azonosito)
                finally:
                    regresszio._tabla_sorai = regi
                self.assertGreater(n, 0)


if __name__ == '__main__':
    unittest.main()
