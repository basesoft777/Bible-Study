"""DT-F241h7451: a héber szó lapi rövid jelentése a motívum lapon álló szótári alakja szerinti alsor (`konfig.HEBER_SZOTO_ALSOR`).
A valódi adaton (B10 TBESH, B08 TAHOT) futó esetek a HAMART-001 H7451 versei (a szócikkfej lemmája רַע) és a csak
רָעָה-s Jer 6:7, 12:4.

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
FOSOR = 'nyomorúság: kár'      # H7451C (fo=igen)
ALSOR_H = 'rossz: gonosz'      # H7451H (A)


def _szoveg(rovid):
    return rovid.magyar.ertek


V = Igehely
HAMART = (V('1Móz 6:5'), V('1Móz 8:21'), V('Jer 6:7'), V('Jer 12:4'), V('Jer 23:10'))


class SzotoAlsor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = Bemenet(kozos.GYOKER)
        cls.rovid = motivum_be.rovid_jelentes(cls.b)

    def _nezet(self, *versek):
        return self.rovid.motivumra(versek)

    def test_a_lapi_alak_a_szocikkfej_lemmaja(self):
        ki = szavak.kiejtes(self.b)
        self.assertEqual(szavak.szoto_kulcs(szavak.elso_lemma(ki.szotari(H7451, HAMART).alak.ertek)),
                         szavak.szoto_kulcs('רַע'))
        self.assertEqual(szavak.szoto_kulcs(szavak.elso_lemma(ki.szotari(H7451, (V('Jer 6:7'), V('Jer 12:4'))).alak.ertek)),
                         szavak.szoto_kulcs('רָעָה'))

    def test_a_hamart_versei_a_melleknevi_alsor(self):
        self.assertEqual(_szoveg(self.rovid.jelentes(H7451)), FOSOR)             # motívum nélkül: fősor
        self.assertEqual(_szoveg(self._nezet(*HAMART).jelentes(H7451)), ALSOR_H)

    def test_a_raa_lapi_alak_a_fosor(self):
        self.assertEqual(_szoveg(self._nezet(V('Jer 6:7'), V('Jer 12:4')).jelentes(H7451)), FOSOR)

    def test_mas_strong_valtozatlan(self):
        nezet = self._nezet(*HAMART)
        for strong in (Strong('H0120'), Strong('H2403'), Strong('G3056')):
            regi, uj = self.rovid.jelentes(strong), nezet.jelentes(strong)
            self.assertIsNotNone(regi.magyar or regi.angol)
            self.assertEqual((regi.magyar and regi.magyar.ertek, regi.angol and regi.angol.ertek),
                             (uj.magyar and uj.magyar.ertek, uj.angol and uj.angol.ertek))

    def test_a_sece_alsor_ut_valtozatlan(self):
        nezet = self._nezet(*HAMART)
        for entry in ('H7451B', 'H7451C', 'H7451I'):
            self.assertEqual(_szoveg(nezet.heber_entry_jelentes(H7451, entry)),
                             _szoveg(self.rovid.heber_entry_jelentes(H7451, entry)))
        self.assertEqual(_szoveg(nezet.heber_entry_jelentes(H7451, 'H7451B')), ALSOR_H)

    def test_a_lekepezes_szukit(self):
        with mock.patch.object(konfig, 'HEBER_SZOTO_ALSOR', {}):
            self.assertEqual(_szoveg(self._nezet(*HAMART).jelentes(H7451)), FOSOR)
        with mock.patch.object(konfig, 'HEBER_SZOTO_ALSOR', {('H0120', 'אָדָם'): 'H0120H'}):
            self.assertEqual(_szoveg(self._nezet(*HAMART).jelentes(H7451)), FOSOR)


if __name__ == '__main__':
    unittest.main()
