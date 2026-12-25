#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: az `olvaso_osszevet.py` csak a döntéssel megadott változásokat ismeri el (DT-F241kaa, b, c); minden más
romlott hely. A két fa kinyerése helyettesített rétegekkel; a kilépési kód mérve.

    python naplok/BEOLVASZTAS/tobbi/teszt_olvaso_osszevet.py
"""
import contextlib
import io
import os
import sys
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import olvaso_osszevet as O  # noqa: E402

HIBAS, JO = 'ἐπιγενν-γίνομαι', 'ἐπι-γίνομαι'


def fut(regi, uj):
    """A `main` kilépési kódja két rétegkészletre ({réteg: {kulcs: érték}})."""
    with mock.patch.object(O, 'fut', lambda g: regi if g.endswith('elotte') else uj), \
            mock.patch.object(O, 'lap_strongok', lambda g: set()), contextlib.redirect_stdout(io.StringIO()):
        return O.main(['--elotte', 'elotte', '--utana', 'utana'])


def egy(reteg, kulcs, regi, uj):
    """Egyetlen eltérő kulcs: (kilépési kód)."""
    return fut({reteg: {} if regi is None else {kulcs: regi}}, {reteg: {} if uj is None else {kulcs: uj}})


class Szamlalo(unittest.TestCase):
    def test_nullara_eses_vart(self):
        for reteg in ('kh_elvetett', 'kh_lapgen_elvetett'):
            self.assertEqual(egy(reteg, 'Jer.6.7', 3, None), 0, reteg)
            self.assertEqual(egy(reteg, 'Jer.6.7', 3, 0), 0, reteg)

    def test_mas_valtozas_romlott(self):
        for reteg in ('kh_elvetett', 'kh_lapgen_elvetett'):
            for regi, uj in ((3, 1), (1, 3), (None, 2)):
                self.assertEqual(egy(reteg, 'Jer.6.7', regi, uj), 1, (reteg, regi, uj))


class MekMondat(unittest.TestCase):
    def test_eltunes_csak_a_nyolc_lapon(self):
        for lap in O.VART_KH_LAPOK:
            self.assertEqual(egy('lexikon_kh_mondat', lap, [['Jer 6:7', 1]], None), 0, lap)
        self.assertEqual(egy('lexikon_kh_mondat', 'MENNY-001', [['Jer 6:7', 1]], None), 1)

    def test_megvaltozott_vagy_uj_mondat_romlott(self):
        self.assertEqual(egy('lexikon_kh_mondat', 'HAMART-001', [['Jer 6:7', 2]], [['Jer 6:7', 1]]), 1)
        self.assertEqual(egy('lexikon_kh_mondat', 'HAMART-001', None, [['Jer 6:7', 1]]), 1)


class Elotag(unittest.TestCase):
    def test_csak_az_elotag_cseraje_vart(self):
        for reteg in O.ELOTAG_RETEGEK:
            regi = ['perseus_csere', '', 'x, %s y' % HIBAS]
            self.assertEqual(egy(reteg, 'G1920', regi, ['perseus_csere', '', 'x, %s y' % JO]), 0, reteg)
            self.assertEqual(egy(reteg, 'G1920', regi, ['perseus_csere', '', 'x, %s z' % JO]), 1, reteg)
            self.assertEqual(egy(reteg, 'G0026', regi, ['perseus_csere', '', 'x, %s y' % JO]), 1, reteg)
        self.assertEqual(egy('versmegf', 'G1920', 'x %s' % HIBAS, 'x %s' % JO), 1, 'más rétegben nem várt')


class ModosuloSor(unittest.TestCase):
    """KI23.3: a módosuló javítósor csak a beadandó lista `uj` szövegével várt változás."""

    VALT = {'G1672': ('perseus_csere', '', 'Ἕλλην, a Greek', 'Ἕλλην, a Greek')}

    def fut(self, regi, uj, reteg, kulcs='G1672'):
        vart = {'G1672': {'h': 'Ἕλλην'}}
        return O.vart_valtozas(reteg, kulcs, regi, uj, self.VALT, vart)

    def test_a_lista_szovege_vart(self):
        self.assertTrue(self.fut('', 'Ἕλλην, a Greek', 'lsj_tabla'))
        self.assertTrue(self.fut(['nincs_szocikk', '', ''], ['perseus_csere', '', 'Ἕλλην, a Greek'], 'lsj_jelzes'))
        self.assertTrue(self.fut({'h': 'nincs'}, {'h': 'Ἕλλην'}, 'lsj_olvaso'))

    def test_mas_szoveg_vagy_mas_strong_romlott(self):
        self.assertFalse(self.fut('', 'Ἕλλην, a Roman', 'lsj_tabla'))
        self.assertFalse(self.fut(['nincs_szocikk', '', ''], ['perseus_csere', '', 'x'], 'lsj_jelzes'))
        self.assertFalse(self.fut({'h': 'nincs'}, {'h': 'más'}, 'lsj_olvaso'))
        self.assertFalse(self.fut('', 'Ἕλλην, a Greek', 'lsj_tabla', 'G0026'))
        self.assertFalse(self.fut('', 'Ἕλλην, a Greek', 'versmegf'))

    def test_a_valodi_listabol(self):
        valtozo = O.valtozo_sorok()
        self.assertEqual(set(valtozo), {'G1672', 'G1673', 'G1674', 'G1735', 'G2203'})
        for s, (_t, jelzes, szoveg, lista) in valtozo.items():
            self.assertEqual((jelzes + ' ' if jelzes else '') + szoveg, lista, s)
            self.assertTrue(O.vart_valtozas('lsj_tabla', s, 'x', lista, valtozo), s)


if __name__ == '__main__':
    unittest.main()
