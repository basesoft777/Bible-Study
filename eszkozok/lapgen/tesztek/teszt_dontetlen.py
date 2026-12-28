"""A döntés nélkül maradt versek száma a mérés és a döntések különbsége (F241-KI23.26, 8. folt).

A valódi adaton futó próbák (HAMART-001, ISTENTISZT-001) a 0-t várják; a mérés blokklistájából csak a döntéssorral
hivatkozott csoport tagja döntött, ezért egy csoportsor elvételére a szám nő.
"""
import dataclasses
import importlib.util
import io
import os
import re
import shutil
import sys
import tempfile
import unittest
from unittest import mock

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


class Szamlalo(unittest.TestCase):
    """A `naplok/F241_KI23_26_szamlalo.py` `dontetlen()`-je ideiglenes könyvtárban, kis táblákkal (DT-F241dmk 2.)."""

    TABLAK = {
        'adat/elofordulasok.tsv': ['id\tigehely', 'X-001\tA 1:1'],
        'naplok/F123_teljesseg_X-001.tsv': ['halo\tigehely', 'a\tA 1:1', 'a\tA 1:2', 'a\tA 1:3'],
        'naplok/F123_teljesseg_X-001_blokkok.tsv': ['halo\tblokk\tigehely', 'a\tx\tA 1:2', 'a\tx\tA 1:3'],
    }
    CSOPORTSOR = 'X-001\tA 1:2\tlista (halo=a, blokk=x), t\telofordulas'

    def _szam(self, jeloltsorok):
        spec = importlib.util.spec_from_file_location(
            'f241_szamlalo', os.path.join(kozos.GYOKER, 'naplok', 'F241_KI23_26_szamlalo.py'))
        modul = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modul)
        tablak = dict(self.TABLAK)
        tablak['adat/jeloltek.tsv'] = ['id\tigehely\tforras_kereses\tjelolt_tipus'] + jeloltsorok
        itt = os.getcwd()
        with tempfile.TemporaryDirectory() as konyvtar:
            for ut, sorok in tablak.items():
                os.makedirs(os.path.dirname(os.path.join(konyvtar, ut)), exist_ok=True)
                with io.open(os.path.join(konyvtar, ut), 'w', encoding='utf-8', newline='') as f:
                    f.write('\n'.join(sorok) + '\n')
            os.chdir(konyvtar)
            try:
                return modul.dontetlen()
            finally:
                os.chdir(itt)

    def test_elvett_csoportdontes_szamit(self):
        self.assertEqual(self._szam([self.CSOPORTSOR]), [])
        self.assertEqual(self._szam([]), [('X-001', 'A 1:2'), ('X-001', 'A 1:3')])


class ElvetettUtalas(unittest.TestCase):
    """A számláló `elvetett()`-je a valódi adaton (DT-F241dna): a szűretlen döntésnaplóban a jel nélkül maradt
    igazolatlan sor."""

    JEL = ' | elvetett_utalas='

    # az `elvetett()` bemenetei: egyszer másolva egy ideiglenes mini-repóba, a döntésnapló tesztenként íródik
    BEMENETEK = ('adat/lapgen_bemenetek.tsv', 'konkordancia/Konyv_normalizalo_tabla.tsv',
                 'konkordancia/Karoli_KH_MEK_konyvaliasok.tsv', 'konkordancia/Karoli_versmegfeleltetes.tsv',
                 'konkordancia/TSK_kereszthivatkozasok.tsv', 'konkordancia/Karoli_kereszthivatkozasok.tsv',
                 'konkordancia/Karoli_KH_javitott.tsv')

    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location(
            'f241_szamlalo_elvetett', os.path.join(kozos.GYOKER, 'naplok', 'F241_KI23_26_szamlalo.py'))
        cls.modul = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.modul)
        with open(os.path.join(kozos.GYOKER, 'adat', 'jeloltek.tsv'), encoding='utf-8', newline='') as f:
            cls.sorok = f.read().split('\n')
        cls.jelolt = [i for i, s in enumerate(cls.sorok) if cls.JEL in s]
        cls.fejlec = next(s for s in cls.sorok if s and not s.startswith('#'))
        cls.repo = tempfile.TemporaryDirectory()
        for ut in cls.BEMENETEK:
            cel = os.path.join(cls.repo.name, ut)
            os.makedirs(os.path.dirname(cel), exist_ok=True)
            shutil.copyfile(os.path.join(kozos.GYOKER, ut), cel)

    @classmethod
    def tearDownClass(cls):
        cls.repo.cleanup()

    def _fut(self, sorok=None):
        with io.open(os.path.join(self.repo.name, 'adat', 'jeloltek.tsv'), 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(self.sorok if sorok is None else sorok))
        itt = os.getcwd()
        os.chdir(self.repo.name)
        try:
            return self.modul.elvetett()
        finally:
            os.chdir(itt)

    def _jel_nelkul(self, indexek):
        sorok = list(self.sorok)
        for i in indexek:
            mezok = sorok[i].split('\t')
            mezok[2] = mezok[2].split(self.JEL)[0]
            sorok[i] = '\t'.join(mezok)
        return sorok

    def _kulcs(self, i):
        return tuple(self.sorok[i].split('\t')[:2])

    def test_mai_adat(self):
        self.assertEqual(self._fut(), [])

    def test_egy_jel_elvetele(self):
        i = self.jelolt[0]
        self.assertEqual(self._fut(self._jel_nelkul([i])), [self._kulcs(i)])

    def test_minden_jel_elvetele(self):
        self.assertEqual(len(self.jelolt), 23)
        self.assertEqual(self._fut(self._jel_nelkul(self.jelolt)), [self._kulcs(i) for i in self.jelolt])

    def test_igazolt_sor_jel_nelkul_nem_jelez(self):
        # a TSK a `Sir` adat-alakban igazolja a lapon `JSir` alakú helyet
        sor = [s for s in self.sorok if s.startswith('TEREMT-002\tJSir 2:8\t')]
        self.assertEqual(len(sor), 1)
        self.assertNotIn(self.JEL, sor[0])
        self.assertEqual(self._fut([self.fejlec] + sor), [])
        # ugyanaz a sor igazolás nélküli forrásverssel jelez: nem azért üres, mert a sor kimarad
        hamis = sor[0].replace('Ézs 34:11', 'Jer 4:23')
        self.assertEqual(self._fut([self.fejlec, hamis]), [('TEREMT-002', 'JSir 2:8')])

    def test_a_szuro_kikapcsolva_is_ugyanaz(self):
        sorok = self._jel_nelkul(self.jelolt)
        with mock.patch('lapgen.bemenet.kereszthiv.jelolt_kimarad', return_value=False):
            self.assertEqual(len(self._fut(sorok)), 23)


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
