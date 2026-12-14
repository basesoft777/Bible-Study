"""DT-F241h7451: a héber szó lapi rövid jelentése a motívum tokenjeinek szótöve szerinti alsor (`konfig.HEBER_SZOTO_ALSOR`).
A valódi adaton (B08, TAHOT-kivonat) futó esetek a H7451 1Móz 6:5 (רַע és רָעָה szótő egy-egy token) és 8:21 (רַע)
tokenjeit használják.

Futtatás: python eszkozok/lapgen/tesztek/futtat.py token_alsor
"""
import sys
import unittest
from unittest import mock

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import konfig
from lapgen.bemenet import Bemenet
from lapgen.bemenet import motivum as motivum_be
from lapgen.bemenet import szavak
from lapgen.szoveg import Igehely, Strong

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

H7451 = Strong('H7451')
V65, V821 = Igehely('1Móz 6:5'), Igehely('1Móz 8:21')
FOSOR = 'nyomorúság: kár'      # H7451C (fo=igen)
ALSOR_H = 'rossz: gonosz'      # H7451H (A)
ALSOR_I = 'nyomorúság: gonosz'  # H7451I (N-F)


def _szoveg(rovid):
    return rovid.magyar.ertek


class SzotoAlsor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = Bemenet(kozos.GYOKER)
        cls.rovid = motivum_be.rovid_jelentes(cls.b)
        cls.tahot = szavak.b08_tahot(cls.b)

    def _nezet(self, *versek):
        return self.rovid.motivumra(versek)

    def test_a_szotoszamlalo(self):
        self.assertEqual(self.tahot.szoto_szamlalo([V65.kod, V821.kod], 'H7451'),
                         {szavak.szoto_kulcs('רַע'): 2, szavak.szoto_kulcs('רָעָה'): 1})
        self.assertEqual(self.tahot.szoto_szamlalo([V821.kod, V821.kod], 'H7451'), {szavak.szoto_kulcs('רַע'): 1})

    def test_a_ra_tobbseg_a_melleknevi_alsor(self):
        self.assertEqual(_szoveg(self.rovid.jelentes(H7451)), FOSOR)             # motívum nélkül: fősor
        self.assertEqual(_szoveg(self._nezet(V65, V821).jelentes(H7451)), ALSOR_H)

    def test_csak_a_raa_a_fosor(self):
        # a Jer 6:7 és 12:4 tokenje רָעָה szótövű
        for vers in (Igehely('Jer 6:7'), Igehely('Jer 12:4')):
            self.assertEqual(_szoveg(self._nezet(vers).jelentes(H7451)), FOSOR)

    def test_dontetlen_a_fosor(self):
        self.assertEqual(_szoveg(self._nezet(V65).jelentes(H7451)), FOSOR)       # 6:5: רַע és רָעָה egy-egy

    def test_nulla_szavazat_a_fosor(self):
        self.assertEqual(_szoveg(self._nezet(Igehely('1Móz 1:1')).jelentes(H7451)), FOSOR)

    def test_mas_strong_valtozatlan(self):
        nezet = self._nezet(V65, V821)
        for strong in (Strong('H0120'), Strong('H2403'), Strong('G3056')):
            for m in (nezet.jelentes(strong), self.rovid.jelentes(strong)):
                self.assertIsNotNone(m.magyar or m.angol)
            regi, uj = self.rovid.jelentes(strong), nezet.jelentes(strong)
            self.assertEqual((regi.magyar and regi.magyar.ertek, regi.angol and regi.angol.ertek),
                             (uj.magyar and uj.magyar.ertek, uj.angol and uj.angol.ertek))

    def test_a_sece_alsor_ut_valtozatlan(self):
        nezet = self._nezet(V65, V821)
        for entry in ('H7451B', 'H7451C', 'H7451I'):
            self.assertEqual(_szoveg(nezet.heber_entry_jelentes(H7451, entry)),
                             _szoveg(self.rovid.heber_entry_jelentes(H7451, entry)))
        self.assertEqual(_szoveg(nezet.heber_entry_jelentes(H7451, 'H7451B')), ALSOR_H)

    def test_a_lekepezes_szukit(self):
        with mock.patch.object(konfig, 'HEBER_SZOTO_ALSOR', {}):
            self.assertEqual(_szoveg(self._nezet(V65, V821).jelentes(H7451)), FOSOR)
        with mock.patch.object(konfig, 'HEBER_SZOTO_ALSOR', {('H0120', 'אָדָם'): 'H0120H'}):
            self.assertEqual(_szoveg(self._nezet(V65, V821).jelentes(H7451)), FOSOR)


if __name__ == '__main__':
    unittest.main()
