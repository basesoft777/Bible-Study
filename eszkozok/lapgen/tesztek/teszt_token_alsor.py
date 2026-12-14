"""DT-F241h7451: a héber szó lapi rövid jelentése a motívum tokenjeinek alsora szerint (`bemenet/token_alsor.py`).
A valódi adaton futó esetek a H7451 (רַע) 1Móz 6:5 és 8:21 tokenjeit használják (melléknévi „rossz: gonosz” H7451H; a
főnévi „the.evil” H7451I).

Futtatás: python eszkozok/lapgen/tesztek/futtat.py token_alsor
"""
import sys
import unittest
from unittest import mock

import kozos  # noqa: F401  (az útvonalat állítja be)
from lapgen import konfig
from lapgen.bemenet import Bemenet
from lapgen.bemenet import motivum as motivum_be
from lapgen.bemenet import token_alsor as T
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


class Tiszta(unittest.TestCase):
    def test_token_osztaly(self):
        self.assertEqual(T.token_osztaly('Aamsa', 'adjective'), ('A', None))
        self.assertEqual(T.token_osztaly('Ncfsc', 'noun'), ('N', 'F'))
        self.assertEqual(T.token_osztaly('Ncmsa', 'noun'), ('N', 'M'))
        self.assertEqual(T.token_osztaly('Ncbsa', 'noun'), ('N', None))
        self.assertEqual(T.token_osztaly('Np', 'noun'), ('N', None))
        self.assertEqual(T.token_osztaly('Vqw3ms', 'verb'), ('V', None))
        self.assertEqual(T.token_osztaly('Ta', 'particle'), None)

    def test_illeszkedes(self):
        self.assertTrue(T.illeszkedik(('A', None), 'A'))
        self.assertFalse(T.illeszkedik(('A', None), 'N-M'))
        self.assertTrue(T.illeszkedik(('N', 'F'), 'N-F'))
        self.assertTrue(T.illeszkedik(('N', 'F'), 'N'))
        self.assertTrue(T.illeszkedik(('N', 'F'), 'N-M/F'))
        self.assertFalse(T.illeszkedik(('N', 'F'), 'N-M'))
        self.assertTrue(T.illeszkedik(('N', None), 'N-M/F'))
        self.assertFalse(T.illeszkedik(('N', None), 'N-F'))
        self.assertTrue(T.illeszkedik(('V', None), 'V'))

    def test_fejszo_es_arnyalat(self):
        self.assertEqual(T.fejszo('[was].evil'), 'evil')
        self.assertEqual(T.fejszo('the.evil'), 'evil')
        self.assertEqual(T.fejszo('of.the.thoughts'), 'thoughts')
        self.assertEqual(T.fejszo('(the).inclination'), 'inclination')
        self.assertIsNone(T.fejszo('(the)'))
        self.assertEqual(T.arnyalat('bad: evil'), 'evil')
        self.assertIsNone(T.arnyalat('evil'))

    def test_alsor_valasztas_ket_alsor_es_fosor(self):
        szofajok = {'X1A': 'N-F', 'X1B': 'N-F', 'X1C': 'A'}
        alsorok = (('X1A', False, 'a: sun'), ('X1B', True, 'a: moon'), ('X1C', False, 'b: x'))
        self.assertEqual(T.alsor_valasztas(alsorok, szofajok, ('A', None), 'q'), ('X1C', T.EGY))
        self.assertEqual(T.alsor_valasztas(alsorok, szofajok, ('N', 'F'), 'the.sun'), ('X1A', T.FEJ))
        self.assertEqual(T.alsor_valasztas(alsorok, szofajok, ('N', 'F'), 'other'), ('X1B', T.FO))
        self.assertEqual(T.alsor_valasztas(alsorok, szofajok, ('V', None), 'other'), (None, T.NULLA))
        # több illeszkedő, nincs fejegyezés, a fősor nem illeszkedik: nincs szavazat
        self.assertEqual(T.alsor_valasztas(((('X1A', False, 'a: sun'), ('X1D', False, 'a: sea'),
                                             ('X1B', True, 'a: moon'))), {'X1A': 'N-F', 'X1D': 'N-F', 'X1B': 'V'},
                                           ('N', 'F'), 'other'), (None, T.NINCS_FEJ))

    def test_szavazas_dontetlen_nulla_nyertes(self):
        self.assertEqual(T.Szavazas(T.Counter(), {}, 'C', 0).nyertes, None)
        self.assertEqual(T.Szavazas(T.Counter({'H': 1, 'I': 1}), {}, 'C', 2).nyertes, None)
        self.assertEqual(T.Szavazas(T.Counter({'H': 2, 'I': 1}), {}, 'C', 3).nyertes, 'H')


class ValodiAdat(unittest.TestCase):
    """A repó valódi adatán (B84 Macula, B10 TBESH, B15): a lap két versének tokenjei."""

    @classmethod
    def setUpClass(cls):
        cls.b = Bemenet(kozos.GYOKER)
        cls.rovid = motivum_be.rovid_jelentes(cls.b)

    def _nezet(self, *versek):
        return self.rovid.motivumra(versek)

    def test_a_vers_alak_egyezik_a_macula_kulccsal(self):
        tokenek = T.b84_tokenek(self.b)
        self.assertIn(V65.kod, tokenek)
        self.assertIn(V821.kod, tokenek)

    def test_a_tokenek_alsora(self):
        sz = T.token_alsor(self.b).szavaz('H7451', [V65.kod, V821.kod])
        self.assertEqual(dict(sz.szavazatok), {'H7451H': 2, 'H7451I': 1})
        self.assertEqual((sz.fo, sz.nyertes, sz.tokenek), ('H7451C', 'H7451H', 3))
        self.assertEqual(T.token_alsor(self.b).szavaz('H7451', [V65.kod]).szavazatok, {'H7451H': 1, 'H7451I': 1})

    def test_tobbseg_a_melleknevi_alsor_a_lapon(self):
        self.assertEqual(_szoveg(self.rovid.jelentes(H7451)), FOSOR)          # a motívum nélküli szolgáltatás: fősor
        self.assertEqual(_szoveg(self._nezet(V65, V821).jelentes(H7451)), ALSOR_H)

    def test_dontetlen_a_fosor(self):
        self.assertEqual(_szoveg(self._nezet(V65).jelentes(H7451)), FOSOR)   # 6:5: A és N-F egy-egy szavazat

    def test_a_szavazat_nelkuli_szo_es_a_gorog_valtozatlan(self):
        nezet = self._nezet(V65, V821)
        for strong in (Strong('H0120'), Strong('G3056')):
            self.assertEqual(nezet.jelentes(strong).magyar and nezet.jelentes(strong).magyar.ertek,
                             self.rovid.jelentes(strong).magyar and self.rovid.jelentes(strong).magyar.ertek)

    def test_a_sece_alsor_ut_valtozatlan(self):
        nezet = self._nezet(V65, V821)
        for entry in ('H7451B', 'H7451C', 'H7451I'):
            self.assertEqual(_szoveg(nezet.heber_entry_jelentes(H7451, entry)),
                             _szoveg(self.rovid.heber_entry_jelentes(H7451, entry)))
        self.assertEqual(_szoveg(nezet.heber_entry_jelentes(H7451, 'H7451B')), ALSOR_H)

    def test_a_kapcsolo_szukit(self):
        with mock.patch.object(konfig, 'TOKEN_ALSOR_STRONGOK', ('H7451',)):
            self.assertEqual(_szoveg(self._nezet(V65, V821).jelentes(H7451)), ALSOR_H)
        with mock.patch.object(konfig, 'TOKEN_ALSOR_STRONGOK', ('H0120',)):
            self.assertEqual(_szoveg(self._nezet(V65, V821).jelentes(H7451)), FOSOR)
        with mock.patch.object(konfig, 'TOKEN_ALSOR_STRONGOK', None):
            self.assertEqual(_szoveg(self._nezet(V65, V821).jelentes(H7451)), ALSOR_H)


if __name__ == '__main__':
    unittest.main()
