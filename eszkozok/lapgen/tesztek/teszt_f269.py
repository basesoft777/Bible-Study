"""F269 (241 Z20, 1. kör): a négy hibafajta generátor-javításai, kis egységeken (lapgenerálás nélkül).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f269
"""
import sys
import unittest

import kozos  # noqa: F401  (az útvonalat állítja be)
import szotari_glossza
from lapgen.bemenet import gerinc
from types import SimpleNamespace

from lapgen import bemenet, fo
from lapgen.bemenet.dontes import Ok
from lapgen.bemenet.konyvek import Konyvek
from lapgen.ertekek import JelolesFajta
from lapgen.szamitas import kizart, vizsgalat
from lapgen.szoveg import Igehely, Kezi, MotivumId

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class Hf01PeldaMellekmondat(unittest.TestCase):
    def test_h8415_2_szakasz(self):
        szoveg = '2 (mély) tenger, amely elborítja Tírust Ez 26:19 (…), a teofániánál zúg Hab 3:10; …'
        glossza = szotari_glossza.olvasoi_glossza('2', '', szoveg)
        self.assertEqual(gerinc.pelda_mellekmondat_nelkul(glossza), '(mély) tenger')

    def test_rol_szo_marad_nincs(self):
        self.assertIsNone(gerinc.pelda_mellekmondat_nelkul('Istenről, aki megdorgálja a nemzeteket'))
        self.assertIsNone(gerinc.pelda_mellekmondat_nelkul('Istenről, aki megdorgálja a nemzeteket', ''))

    def test_valtozatlan(self):
        self.assertEqual(gerinc.pelda_mellekmondat_nelkul('tenger'), 'tenger')
        self.assertEqual(gerinc.pelda_mellekmondat_nelkul('erős tenger, amely elborítja a…'),
                         'erős tenger, amely elborítja a…')
        self.assertIsNone(gerinc.pelda_mellekmondat_nelkul(None))

    def test_jovahagyott_cimke_nem_valtozik(self):
        self.assertEqual(gerinc.pelda_mellekmondat_nelkul('a megművelt föld, amely táplál', 'a megművelt föld, amely táplál'),
                         'a megművelt föld, amely táplál')


class Hf113Sorrend(unittest.TestCase):
    KONYVEK = Konyvek({'1Móz': 0, '2Móz': 1, 'Préd': 2}, frozenset(), {})

    def _versek(self, versek):
        ok = Ok(Kezi('Ok', 'cimke'), None)
        return [h.kod for h in vizsgalat._okcsoport(ok, len(versek), versek, self.KONYVEK).versek]

    def test_kanoni_sorrend(self):
        self.assertEqual(self._versek(['Préd 1:13', 'Préd 1:2', '1Móz 3:1']), ['1Móz 3:1', 'Préd 1:2', 'Préd 1:13'])

    def test_mar_rendezett_valtozatlan(self):
        self.assertEqual(self._versek(['1Móz 3:1', 'Préd 1:2']), ['1Móz 3:1', 'Préd 1:2'])


def _sor(hely, fajta=JelolesFajta.TELJESSEG, csoport_versszam=3, kulcs='k'):
    return SimpleNamespace(igehely=Igehely(hely), versek=(hely,), osszevonas_kulcs=kulcs,
                           jeloles=SimpleNamespace(fajta=fajta, csoport_versszam=csoport_versszam))


class Hf02CsoportElso(unittest.TestCase):
    ELSO = {Igehely('1Kir 1:52'): Igehely('1Móz 2:17')}

    def test_csoportos_sor_helye_a_kanoni_elso(self):
        s = _sor('1Kir 1:52')
        self.assertEqual(kizart._lathato_hely(s, self.ELSO), Igehely('1Móz 2:17'))

    def test_igazolatlan_vagy_nem_csoportos_sor_valtozatlan(self):
        self.assertEqual(kizart._lathato_hely(_sor('1Kir 1:52'), {}), Igehely('1Kir 1:52'))
        self.assertEqual(kizart._lathato_hely(_sor('1Kir 1:52', csoport_versszam=None), self.ELSO), Igehely('1Kir 1:52'))
        self.assertEqual(kizart._lathato_hely(_sor('1Kir 1:52', csoport_versszam=1), self.ELSO), Igehely('1Kir 1:52'))
        self.assertEqual(kizart._lathato_hely(_sor('1Kir 1:52', fajta=JelolesFajta.AUDIT), self.ELSO),
                         Igehely('1Kir 1:52'))

    def test_osszevon_a_lathato_helyet_hasznalja(self):
        a, b = _sor('1Kir 1:52'), _sor('1Móz 2:18')
        hely = lambda s: kizart._lathato_hely(s, self.ELSO)  # noqa: E731
        # a döntésnapló-helyek (1Kir 1:52, 1Móz 2:18) nem egymást követők, a láthatók (1Móz 2:17, 1Móz 2:18) igen
        self.assertEqual([(x.igehely.kod, veg) for x, veg in kizart._osszevon([a, b], hely)], [('1Kir 1:52', 18)])
        self.assertEqual(len(kizart._osszevon([a, b])), 2)

    def test_valos_adat_hamart(self):
        """A HAMART-001 modelljén: a csoport kánoni első tagja a csoportos sor táblahelye (1Kir 1:52 → 1Móz 2:17)."""
        korny = fo.Kornyezet(bemenet.Bemenet(kozos.GYOKER), MotivumId('HAMART-001'), fo.Mod.MUNKA)
        v = vizsgalat.szamit(korny)
        elso = dict(v.csoport_elso)
        self.assertTrue(elso)
        konyvek = bemenet.b63_konyvek(bemenet.Bemenet(kozos.GYOKER))
        for hely, tag in elso.items():
            self.assertLessEqual(konyvek.kanoni_kulcs(tag), konyvek.kanoni_kulcs(hely) if konyvek.ismert(hely.konyv)
                                 else (1, 0, 0, 0), hely.kod)
        self.assertEqual(elso[Igehely('1Kir 1:52')], Igehely('1Móz 2:17'))
        m = kizart.szamit(korny)
        helyek = {s.igehely for t in m.tablak for s in t.sorok}
        self.assertIn(Igehely('1Móz 2:17'), helyek)
        self.assertNotIn(Igehely('1Kir 1:52'), helyek)


if __name__ == '__main__':
    unittest.main()
