"""F278, C1 csoport: HF15 (az 1.3 tábla „A motívumhoz tartozik” sora: hány hely fog át több verset) és HF19 (az 1.2
tábla együttes keresésének neve és leírása).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py f278_c1
"""
import dataclasses
import sys
import unittest

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import bemenet, fo
from lapgen.bemenet import dontes as dontes_be
from lapgen.megjelenites.md import dontesi_ut as MD
from lapgen.megjelenites.md.iro import Lapiro
from lapgen.szamitas import dontesi_ut, vizsgalat
from lapgen.szoveg import MotivumId
from lapgen.szamitas.vizsgalat import KapuHiba

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_B = {}


def _kozos(azonosito):
    if azonosito not in _B:
        b = bemenet.Bemenet(kozos.GYOKER)
        korny = fo.Kornyezet(b, MotivumId(azonosito), fo.Mod.MUNKA)
        _B[azonosito] = (b, dontesi_ut.szamit(korny).vizsgalat)
    return _B[azonosito]


def _sorok(azonosito):
    """Az 1.3 „bent” sora és az 1.2 keresés-sorai, ahogy a lapon állnak (a md-függvények kimenete)."""
    b, v = _kozos(azonosito)
    ny = bemenet.nyelv(b)
    iro = Lapiro()
    iro.tabla_sor((ny.s('d13.bent.nev'), ny.s('d1.szam.kiemelt', n=v.bent), MD._bent_miert(ny, v)))
    for k in v.keresesek or ():
        iro.tabla_sor((ny.s('ertek.nev', n=ny.nev('halo', k.kulcs)), ny.s('d1.szam', n=k.versszam),
                       ny.s('ertek.nev', n=ny.nev('halo_leiras', k.kulcs))))
    return [s.szoveg for s in iro.kesz()]


class HF15_TobbversesHelyek(unittest.TestCase):
    def test_a_mondat_a_valodi_adaton(self):
        # F241 D19 (K37): az 5Móz 28:18 kikerült, így a HAMART-001 49 → 48 igehely (a több verses helyek száma 6 marad).
        for az, varhato in (('ISTENTISZT-001', '20 igehely, mindegyik egyetlen vers.'),
                            ('TEREMT-001', '43 igehely; közülük egy több verset fog át.'),
                            ('HAMART-001', '48 igehely; közülük 6 több verset fog át.')):
            self.assertTrue(_sorok(az)[0].endswith('| %s |' % varhato), (az, _sorok(az)[0]))

    def test_tobbverses_szamlalo(self):
        self.assertTrue(vizsgalat._tobbverses('1Móz 3:1-3'))
        self.assertTrue(vizsgalat._tobbverses('1Móz 3:16-4:2'))
        self.assertFalse(vizsgalat._tobbverses('1Móz 3:16'))

    def test_a_kapu_a_modellen(self):
        _b, v = _kozos('HAMART-001')
        for rossz in (-1, v.helyek + 1):
            with self.assertRaises(KapuHiba):
                vizsgalat.kapu(dataclasses.replace(v, tobbverses=rossz))
        vizsgalat.kapu(v)


class HF19_EgyuttesKereses(unittest.TestCase):
    def test_istentiszt_egyuttes_keresese(self):
        self.assertIn('| A szavak együttes előfordulása | 204 | A teljes Ó- és Újszövetség versei, amelyekben a '
                      'motívum héber, ill. görög szavai együtt állnak |', _sorok('ISTENTISZT-001'))

    def test_teremt_es_hamart_valtozatlan(self):
        for az, db in (('TEREMT-001', '44'), ('HAMART-001', '1\u00a0392')):
            self.assertIn('| A szavak minden előfordulása | %s | A motívum héber és görög szavai a teljes Ó- és '
                          'Újszövetségben |' % db, _sorok(az))

    def test_a_kulcs_a_forrassorbol(self):
        _b, v = _kozos('ISTENTISZT-001')
        self.assertEqual([k.kulcs.ertek for k in v.keresesek], ['strong_egyutt', 'karoli', 'szotar'])
        self.assertTrue(dontes_be._EGYUTT_RX.search('scope=TAHOT: egy versben (H7121)+(H8034) | n=204'))
        self.assertFalse(dontes_be._EGYUTT_RX.search('scope=TAHOT-teljes | strong=G0012+H8415 | n=44'))


if __name__ == '__main__':
    unittest.main()
