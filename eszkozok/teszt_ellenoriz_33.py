#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
eszkozok/teszt_ellenoriz_33.py -- az ellenoriz.py 33. szabályának tesztjei (F123.TUD1B): az összesítő jelöltsor
versszáma géppel olvasható a `forras_kereses`-ből, és egyezik az indoklás számával. Az 1/b. összesítő mondatának
versszám-tesztjei is itt futnak (szerep_kizart, olvasoi_kovetkeztetes), mert a CI ezt a fájlt hívja.

Ideiglenes (a repón kívüli) adat-könyvtárban fut; a valódi táblán a szabály RENDBEN.

    python eszkozok/teszt_ellenoriz_33.py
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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import ellenoriz as E  # noqa: E402
from teszt_szerep_kizart import TestVersszam  # noqa: E402,F401  (a CI-ben is fusson)
from teszt_olvasoi_kovetkeztetes import Szovegek  # noqa: E402,F401
from teszt_ellenoriz_36 import Szabaly36  # noqa: E402,F401  (F123.HAMART3: a 36. szabály is fusson a CI-ben)
from teszt_ellenoriz_37_38 import Szabaly37, Szabaly38  # noqa: E402,F401  (F123.HAMART3 javítókör: 37., 38.)
from teszt_tanulmany_kinyer import (Elemzes, Futas, KaroliKH, Kinyeres, NegyTipus,  # noqa: E402,F401
                                     Repo, Versszamozas)  # DT803: a kinyerő tesztjei is a CI-ben fussanak
import general as G  # noqa: E402

FEJ = ['id', 'igehely', 'forras_kereses', 'dontes', 'indoklas', 'karoli_szo', 'azonositas_modja', 'megbizhatosag',
       'datum', 'jelolt_tipus', 'cel_id', 'cel_igehely', 'cel_alpont', 'dontes_ref']
GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSOP = ('F123 U1 teljesség-mérés, Károli-szó háló, blokk-kizárás (DT564): 33 vers, az első itt; a lista: '
        'naplok/x.tsv | scope=manual | forras=y | ts=2026-11-02')


def sor(forras, indoklas, ige='1Móz 1:2'):
    d = dict.fromkeys(FEJ, '')
    d.update(id='ALVIL-001', igehely=ige, forras_kereses=forras, dontes='elutasítva', indoklas=indoklas,
             datum='2026.11.04', jelolt_tipus='elofordulas')
    return d


class Szabaly33(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix='teszt33_')

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def ir(self, sorok):
        with open(os.path.join(self.dir, 'jeloltek.tsv'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# próba\n' + '\t'.join(FEJ) + '\n')
            for s in sorok:
                f.write('\t'.join(s[k] for k in FEJ) + '\n')

    def test_rendben(self):
        self.ir([sor(CSOP, 'Összesítő sor 33 versre (az első itt áll): a szó nem áll'),
                 sor('scan H7585 | scope=x', 'a szó más jelentésben', 'Zsolt 1:1')])
        self.assertEqual(E.szabaly33_osszesito_versszam(self.dir).verdict, 'RENDBEN')

    def test_versszam_nelkul_sertes(self):
        self.ir([sor('F123 U1 teljesség-mérés, blokk-kizárás | scope=manual', 'Összesítő sor 33 versre: …')])
        s = E.szabaly33_osszesito_versszam(self.dir)
        self.assertEqual(s.verdict, 'SÉRTÉS')
        self.assertIn('nem hordoz versszámot', s.peldak[0])

    def test_indoklas_osszesito_forras_nelkul_sertes(self):
        self.ir([sor('scan H7585 | scope=x', 'Összesítő sor 12 versre: …')])
        self.assertEqual(E.szabaly33_osszesito_versszam(self.dir).verdict, 'SÉRTÉS')

    def test_eltero_szam_sertes(self):
        self.ir([sor(CSOP, 'Összesítő sor 34 versre (az első itt áll): …')])
        self.assertEqual(E.szabaly33_osszesito_versszam(self.dir).verdict, 'SÉRTÉS')

    def test_valodi_tabla_rendben(self):
        self.assertEqual(E.szabaly33_osszesito_versszam(os.path.join(GYOKER, 'adat')).verdict, 'RENDBEN')


FEJ_TARGY = FEJ + ['targy']
IGE = 'Róm 3:23'


def jsor(tipus, targy='', dontes='nyitva', igehely=IGE, **tovabbi):
    d = dict.fromkeys(FEJ_TARGY, '')
    d.update(id='HAMART-001', igehely=igehely, forras_kereses='scope=manual | forras=x | ts=2026-11-15',
             dontes=dontes, indoklas='Egy mondat.', datum='2026.11.15', jelolt_tipus=tipus, targy=targy)
    d.update(tovabbi)
    return d


def olvasat(**tovabbi):
    d = {'strong': 'G0264', 'igehely': IGE, 'szotar': 'Thayer', 'szotar_pont': '1', 'olvasat': 'itt a vétkezés',
         'elter': 'nem', 'indoklas': '', 'proveniencia': 'scope=manual | forras=x | ts=2026-11-15',
         'modell': 'claude-sonnet-5-6', 'datum': '2026.11.15'}
    d.update(tovabbi)
    return d


class Szabaly2bTanulmany(unittest.TestCase):
    """DT803: a tanulmány-jelölt (`targy`) és a `jelentespont_olvasat.tsv` ellenőrzése a 2/b. szabályban."""

    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix='teszt2b_')
        self.ir('motivum_kapcsolatok.tsv', E.MOTIVUM_KAPCSOLAT_FEJLEC, [])
        self.olvasatok([])

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def ir(self, nev, fej, sorok):
        with open(os.path.join(self.dir, nev), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# próba\n' + '\t'.join(fej) + '\n' + ''.join('\t'.join(s[k] for k in fej) + '\n' for s in sorok))

    def olvasatok(self, sorok):
        self.ir('jelentespont_olvasat.tsv', E.JELENTESPONT_OLVASAT_FEJLEC, sorok)

    def futtat(self, jeloltek, fej=FEJ_TARGY):
        return E.szabaly2b_motivumkozi({'HAMART-001'}, jeloltek, fej, self.dir)

    def sertes(self, jeloltek, reszlet, fej=FEJ_TARGY):
        r = self.futtat(jeloltek, fej)
        self.assertEqual(r.verdict, 'SÉRTÉS', reszlet)
        self.assertTrue(any(reszlet in p for p in r.peldak), (reszlet, r.peldak))

    def test_jo_eset_mind_a_negy(self):
        r = self.futtat([jsor('jelentespont', 'G0264'), jsor('jelentespont', 'H0127a'), jsor('vita', 'Cím'),
                         jsor('visszhang', 'latin:Szent Ambrus', 'elutasítva'),
                         jsor('visszhang', 'szir:Efrém', 'beépítve'), jsor('versszam'), jsor('elofordulas')])
        self.assertEqual(r.verdict, 'RENDBEN', r.peldak)

    def test_hianyzo_targy_oszlop(self):
        self.sertes([], 'hiányzó oszlop: targy', fej=FEJ)

    def test_rossz_targy_tipusonkent(self):
        for tipus, targy in (('jelentespont', 'qalal'), ('jelentespont', ''), ('vita', ''), ('vita', ' '),
                             ('visszhang', 'Ambrus'), ('visszhang', 'angol:Valaki'), ('visszhang', 'latin:'),
                             ('versszam', 'x')):
            with self.subTest(tipus=tipus, targy=targy):
                self.sertes([jsor(tipus, targy)], 'targy')

    def test_regi_tipus_targy_val(self):
        self.sertes([jsor('elofordulas', 'G0264')], 'nincs targy-a')
        self.sertes([jsor('kapcsolat', 'x', cel_igehely='Róm 3:24')], 'nincs targy-a')

    def test_cel_mezo_es_dontes(self):
        self.sertes([jsor('vita', 'Cím', cel_id='HAMART-001')], 'cel_* mezője')
        self.sertes([jsor('vita', 'Cím', cel_igehely='Róm 3:24')], 'cel_* mezője')
        self.sertes([jsor('vita', 'Cím', 'talán')], 'érvénytelen dontes')

    def test_kulcs(self):
        self.sertes([jsor('vita', 'Cím'), jsor('vita', 'Cím')], 'ismétlődő kulcs')
        r = self.futtat([jsor('jelentespont', 'G0264'), jsor('jelentespont', 'G1391')])
        self.assertEqual(r.verdict, 'RENDBEN', r.peldak)

    def test_olvasat_rendben_es_hibak(self):
        be = [jsor('jelentespont', 'G0264', 'beépítve')]
        self.olvasatok([olvasat()])
        r = self.futtat(be)
        self.assertEqual(r.verdict, 'RENDBEN', r.peldak)
        for valtozas, reszlet in (({'elter': 'talán'}, 'érvénytelen elter'), ({'elter': 'igen'}, 'indoklás nélkül'),
                                  ({'olvasat': ''}, 'üres olvasat'), ({'modell': ''}, 'üres modell'),
                                  ({'datum': ''}, 'üres datum'), ({'proveniencia': ''}, 'proveniencia'),
                                  ({'proveniencia': 'scope=G0264 | forras=x | ts=1'}, 'proveniencia')):
            with self.subTest(valtozas=valtozas):
                self.olvasatok([olvasat(**valtozas)])
                self.sertes(be, reszlet)
        self.olvasatok([olvasat(elter='igen', indoklas='mert más'), olvasat(strong='G1391', elter='nem mérhető')])
        r = self.futtat(be + [jsor('jelentespont', 'G1391', 'beépítve')])
        self.assertEqual(r.verdict, 'RENDBEN', r.peldak)
        self.olvasatok([olvasat(), olvasat()])
        self.sertes(be, 'ismétlődő kulcs')

    def test_olvasat_jelolt_nelkul(self):
        self.olvasatok([olvasat()])
        for jeloltek in ([], [jsor('jelentespont', 'G0264', 'nyitva')], [jsor('jelentespont', 'G1391', 'beépítve')],
                         [jsor('jelentespont', 'G0264', 'beépítve', igehely='Róm 3:24')]):
            with self.subTest(jeloltek=len(jeloltek)):
                self.sertes(jeloltek, 'nincs mögötte beépített jelentéspont-jelölt')

    def test_olvasat_fajl_es_fejlec(self):
        os.remove(os.path.join(self.dir, 'jelentespont_olvasat.tsv'))
        self.sertes([], 'nincs adat/jelentespont_olvasat.tsv')
        self.ir('jelentespont_olvasat.tsv', ['strong', 'igehely'], [])
        self.sertes([], 'fejléc eltér')

    def test_valodi_adat_rendben(self):
        adat = os.path.join(GYOKER, 'adat')
        fej, jeloltek = G.tsv_beolvas(os.path.join(adat, 'jeloltek.tsv'))
        idk = {m['id'] for m in G.tsv_beolvas(os.path.join(adat, 'motivumok.tsv'))[1]}
        r = E.szabaly2b_motivumkozi(idk, jeloltek, fej, adat)
        self.assertEqual(r.verdict, 'RENDBEN', r.peldak)


class JeloltIrok15(unittest.TestCase):
    """DT803: a `jelolt.py` és a `gerinc_kartya.py` a tábla tényleges (15 oszlopos) fejléce szerint ír jó sort."""

    def test_jelolt_es_gerinc_kartya_iras(self):
        import gerinc_kartya as K
        import jelolt as JL
        fej = G.tsv_beolvas(os.path.join(GYOKER, 'adat', 'jeloltek.tsv'))[0]
        self.assertEqual(len(fej), 15)
        self.assertEqual(fej[-1], 'targy')
        kartya = {'id': 'HAMART-001', 'igehely': '1Móz 1:1', 'allapot': 'új', 'szures': '', 'kollokacio': '',
                  'szures_ok': ''}
        jelolt = {'id': 'HAMART-001', 'igehely': '1Móz 1:2', 'allapot': 'új jelölt'}
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, 'jeloltek.tsv'), 'w', encoding='utf-8', newline='\n') as f:
                f.write('# próba\n' + '\t'.join(fej) + '\n')
            regi = K.ir_sorok
            K.ir_sorok = lambda sorok: sorok
            try:
                self.assertEqual(K.jeloltek_ir(d, 's', [kartya], 'P', ma='d'), [('HAMART-001', '1Móz 1:1')])
            finally:
                K.ir_sorok = regi
            self.assertEqual(JL.jeloltek_ir(d, '1Móz 1', [jelolt]), [('HAMART-001', '1Móz 1:2')])
            fejlec, sorok = G.tsv_beolvas(os.path.join(d, 'jeloltek.tsv'))
        self.assertEqual(fejlec, fej)
        for s in sorok:
            self.assertEqual((s['jelolt_tipus'], s['dontes'], s['targy']), ('elofordulas', 'nyitva', ''))


if __name__ == '__main__':
    unittest.main()
