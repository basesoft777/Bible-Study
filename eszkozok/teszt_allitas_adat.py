#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_allitas_adat.py -- az állítás–adat kapu (`eszkozok/ellenorzes/allitas_adat.py`, E38) három, a lappal közös
szabályának tesztjei (DT-F241dmp), a repó adatán. Mindegyiknél a helyes lapszám egyezik, a hamis ELTÉR.

A) a döntésnapló `kereszthiv.jelolt_kimarad` szerinti sorai nem számítanak (ISTENTISZT-001);
B) a 4.13 szócsaládszáma csak a motívum szavaiból áll (ISTENTISZT-001);
C) a melléklet tagonkénti összevetése a `JSir` és a `Sir` könyvalakot azonosnak veszi (HAMART-001).

Futtatás: python eszkozok/teszt_allitas_adat.py
"""
import collections
import os
import sys
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
sys.path.insert(0, os.path.join(ITT, 'ellenorzes'))
import allitas_adat as A  # noqa: E402

_ADAT = {}


def adat(mid):
    if mid not in _ADAT:
        _ADAT[mid] = A.Adat(mid)
    return _ADAT[mid]


def allapotok(szoveg, mid, fajl='lap'):
    return {(e.azonosito, e.lapon): e.allapot for e in A.meres_szoveg(szoveg, adat(mid), fajl)}


class ElvetettUtalas(unittest.TestCase):
    MID = 'ISTENTISZT-001'

    def _szuretlen(self):
        a = adat(self.MID)
        return a.LG.dontesi_ut_adat(a.m, a.sorai)

    def _elvetett(self):
        return [r for r in adat(self.MID).LG.jeloltek_sorok()
                if r['id'] == self.MID and 'elvetett_utalas=' in '\t'.join(str(v) for v in r.values())]

    def test_az_elvetett_sorok_nem_szamitanak(self):
        n = len(self._elvetett())
        self.assertGreater(n, 0)
        regi = self._szuretlen()
        self.assertEqual(adat(self.MID).ertek('egyen'), regi['egyen'] - n)
        self.assertEqual(adat(self.MID).ertek('osszes'), regi['osszes'] - n)

    def test_a_generator_tara_visszaall(self):
        elotte = len(self._szuretlen()['egyen_ok'])
        a = A.Adat(self.MID)
        a.ertek('egyen')
        a.ertek('k_osszes')
        a.ertek('mell_osszes')
        self.assertEqual(len(self._szuretlen()['egyen_ok']), elotte)

    def test_helyes_egyezik_hamis_elter(self):
        jo = adat(self.MID).ertek('osszes')
        minta = '**Megvizsgált versek összesen** | **%d** |'
        self.assertEqual(allapotok(minta % jo, self.MID), {('DONTES_OSSZES', jo): A.EGYEZIK})
        for hamis in (jo + 1, self._szuretlen()['osszes']):
            self.assertEqual(allapotok(minta % hamis, self.MID), {('DONTES_OSSZES', hamis): A.ELTER})


class MotivumSzocsalad(unittest.TestCase):
    MID = 'ISTENTISZT-001'
    MONDAT = 'A motívum %d igehelyén a Károli %d különböző magyar szót használ (szócsaládonként).'

    def test_helyes_egyezik_hamis_elter(self):
        a = adat(self.MID)
        jo, n = a.ertek('k13_szo_csalad'), a.ertek('k13_n')
        mind = len(a.SZK.szocsalad(a.SZK.karoli_megfelelok(a.sorai)))
        self.assertGreater(jo, 0)
        self.assertLess(jo, mind)
        self.assertEqual(allapotok(self.MONDAT % (n, jo), self.MID)[('K13_UJ', jo)], A.EGYEZIK)
        for hamis in (jo + 1, mind):
            self.assertEqual(allapotok(self.MONDAT % (n, hamis), self.MID)[('K13_UJ', hamis)], A.ELTER)


class MellekletKonyvalak(unittest.TestCase):
    MID = 'HAMART-001'

    def _siralmak_csoport(self):
        d = adat(self.MID)._melleklet()
        for tipus, cim in (('csoport', 'Csoportosan'), ('egyen', 'Egyenként')):
            for ok, versek in d[tipus].items():
                if any(v.startswith(('Sir ', 'JSir ')) for v in versek):
                    return cim, ok, list(versek)
        self.fail('a mellékletben nincs Siralmak-vers: a teszt tárgya eltűnt')

    def _melleklet(self, cim, ok, versek):
        konyvek = collections.OrderedDict()
        for v in versek:
            k, hely = v.rsplit(' ', 1)
            konyvek.setdefault('JSir' if k == 'Sir' else k, []).append(hely)
        sorok = ['## %s' % cim, '### %s — %d vers' % (ok, len(versek))]
        sorok += ['- **%s** (%d): %s' % (k, len(h), ', '.join(h)) for k, h in konyvek.items()]
        return '\n'.join(sorok)

    def test_jsir_es_sir_ugyanaz_a_vers(self):
        szoveg = self._melleklet(*self._siralmak_csoport())
        self.assertIn('**JSir**', szoveg)
        e = A.meres_szoveg(szoveg, adat(self.MID), 'melleklet')
        self.assertEqual({x.allapot for x in e}, {A.EGYEZIK}, e)

    def test_hamis_vers_elter(self):
        cim, ok, versek = self._siralmak_csoport()
        i = next(i for i, v in enumerate(versek) if v.startswith(('Sir ', 'JSir ')))
        versek[i] = 'JSir 99:99'
        e = A.meres_szoveg(self._melleklet(cim, ok, versek), adat(self.MID), 'melleklet')
        self.assertEqual([(x.azonosito, x.lapon) for x in e if x.allapot == A.ELTER], [('MELL_LISTA_TAG', 1)])


if __name__ == '__main__':
    unittest.main()
