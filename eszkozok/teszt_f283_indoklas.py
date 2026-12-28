#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_f283_indoklas.py -- F283: a kizárt helyek indoklásának olvasói kapuja (`lapgen.bemenet.olvasoi_indok`).

A lapra kerülő indoklásban (B76 olvasói alakban és olvasói alak nélkül) nem állhat Strong-szám a szó helyén (HF49),
és egyetlen versre szóló szövegben a versek többes száma (HF89). Ismerten rossz és ismerten helyes példák egy
mini-repón, és a valódi adaton a három próbalap minden indoklása.

Futtatás: python eszkozok/teszt_f283_indoklas.py
"""
import os
import sys
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_ITT = os.path.dirname(os.path.abspath(__file__))
for _ut in (_ITT, os.path.join(_ITT, 'lapgen', 'tesztek')):
    if _ut not in sys.path:
        sys.path.insert(0, _ut)

import kozos  # noqa: E402
from kozos import alap_minirepo, tsv  # noqa: E402
from lapgen.bemenet import Bemenet  # noqa: E402
from lapgen.bemenet import dontes as dontes_be  # noqa: E402
from lapgen.bemenet import kereszthiv as kh_be  # noqa: E402
from lapgen.bemenet import olvasoi_indok as OI  # noqa: E402
from lapgen.bemenet import vizsgalt as vizsgalt_be  # noqa: E402
from lapgen.bemenet.jegyzek import BemenetHiba  # noqa: E402
from lapgen.szoveg import MotivumId  # noqa: E402

_MOTIVUM = 'PROBA-001'
_ELOTAG = 'Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): '
_STRONGOS = 'a Károli „romlás” szócsaládjába tartozó szó ebben a versben a H4893 szót fordítja.'
_EGY_TOBBES = 'a Károli „tövis” szava áll bennük, de a kritérium egyik szava sem.'
_CSOPORT_TOBBES = 'a Károli „átok” szava ezekben a versekben más szót fordít.'
_TISZTA = 'a Károli „romlás” szócsaládjába tartozó szó ebben a versben a מִשְׁחַת (mischat, „romlottság”) szót fordítja.'
_FEJ_TAGABB = ('fej.tagabb', '**A tágabb kör** (ha egy hely csak ezen át tartozna ide, kimarad). {fol}.',
               'fol:lathato', 'fej', 'x', '-')
_PROBALAPOK = ('TEREMT-001', 'HAMART-001', 'ISTENTISZT-001')


def _repo(olvasoi_sorok):
    jegyzek = [
        ('B04', 'adat/jeloltek.tsv', 'j', 'igen', '-', '-', 'aktiv', '-', '-', 'manual'),
        ('B76', 'adat/olvasoi_indoklasok.tsv', 'oi', 'igen', '-', '-', 'aktiv', '-', '-', 'manual')]
    tovabbi = {
        'adat/jeloltek.tsv': tsv(dontes_be._JELOLT_OSZLOPOK,
                                 (_MOTIVUM, 'Zsolt 1:1', 'TSK Zsolt 2:2', 'elutasítva', _STRONGOS, 'elofordulas'),
                                 (_MOTIVUM, 'Zsolt 1:2', 'TSK Zsolt 2:2', 'elutasítva', _EGY_TOBBES, 'elofordulas'),
                                 (_MOTIVUM, 'Zsolt 1:3', 'TSK Zsolt 2:2', 'elutasítva', _ELOTAG + _CSOPORT_TOBBES,
                                  'elofordulas'),
                                 (_MOTIVUM, 'Zsolt 1:4', 'TSK Zsolt 2:2', 'elutasítva', _TISZTA, 'elofordulas')),
        'adat/olvasoi_indoklasok.tsv': tsv('# teszt', OI.OSZLOPOK, *olvasoi_sorok),
    }
    return alap_minirepo(sablonok=[_FEJ_TAGABB], tovabbi=tovabbi, jegyzek_sorok=jegyzek)


def _sor(indoklas, szoveg):
    return (_MOTIVUM, OI.indok_hash(indoklas), szoveg, 'scope=manual | forras=teszt | ts=2026-12-09', 'teszt')


class Minta(unittest.TestCase):
    """A két minta a szövegen."""

    def test_strong_szam(self):
        self.assertEqual(OI.olvasoi_hibak('a H4893 szót fordítja', False), ['Strong-szám a szó helyén: H4893'])
        self.assertEqual(OI.olvasoi_hibak('a G0971 és a H6093a', False),
                         ['Strong-szám a szó helyén: G0971', 'Strong-szám a szó helyén: H6093a'])
        self.assertEqual(OI.olvasoi_hibak('a [עֶצֶב](/szo/H6089) szó, a 2Móz 10:7, a HF49', False), [])

    def test_tobbes_szam_csak_egy_versnel(self):
        self.assertEqual(OI.olvasoi_hibak(_EGY_TOBBES, True), ['többes szám egyetlen versre: „bennük”'])
        self.assertEqual(OI.olvasoi_hibak(_CSOPORT_TOBBES, True),
                         ['többes szám egyetlen versre: „ezekben a versekben”'])
        self.assertEqual(OI.olvasoi_hibak(_CSOPORT_TOBBES, False), [])
        self.assertEqual(OI.olvasoi_hibak('a tehóm a versekben nem áll', True), [])

    def test_egyversu(self):
        self.assertTrue(OI.egyversu(_STRONGOS))
        self.assertTrue(OI.egyversu('Összesítő sor 1 versre (az első itt áll): x'))
        self.assertFalse(OI.egyversu(_ELOTAG + _CSOPORT_TOBBES))


class Kapu(unittest.TestCase):
    """A kapu a mini-repón: olvasói alak nélkül és a B76-táblában."""

    def _betolt(self, olvasoi_sorok):
        repo = _repo(olvasoi_sorok)
        self.addCleanup(repo.torol)
        # a mini-repóban nincs könyv- és kereszthivatkozás-tábla: a kihagyás (F241-KI23.26, teszt_kereszthiv) itt nem vizsgált
        with mock.patch.object(kh_be, 'jelolt_kimarad', return_value=False):
            return OI.b76_olvasoi_indoklasok(Bemenet(repo.gyoker), MotivumId(_MOTIVUM))

    def test_olvasoi_alak_nelkul_a_rossz_megall(self):
        oi = self._betolt([])
        with self.assertRaisesRegex(BemenetHiba, 'Strong-szám a szó helyén: H4893'):
            oi.lapra(_STRONGOS, 'Zsolt 1:1')
        with self.assertRaisesRegex(BemenetHiba, 'többes szám egyetlen versre: „bennük”'):
            oi.lapra(_EGY_TOBBES, 'Zsolt 1:2')

    def test_olvasoi_alak_nelkul_a_helyes_atmegy(self):
        oi = self._betolt([])
        self.assertEqual(oi.lapra(_CSOPORT_TOBBES, 'Zsolt 1:3'), (_CSOPORT_TOBBES, 'B04', 'indoklas_kh'))
        self.assertEqual(oi.lapra(_TISZTA, 'Zsolt 1:4'), (_TISZTA, 'B04', 'indoklas_kh'))

    def test_az_olvasoi_alak_all_a_lapon(self):
        oi = self._betolt([_sor(_STRONGOS, _TISZTA), _sor(_EGY_TOBBES, 'a Károli „tövis” szava áll a versben.')])
        self.assertEqual(oi.lapra(_STRONGOS, 'Zsolt 1:1'), (_TISZTA, 'B76', 'olvasoi_indoklas'))
        self.assertEqual(oi.lapra(_EGY_TOBBES, 'Zsolt 1:2')[1], 'B76')

    def test_rossz_olvasoi_alak_a_tablaban_hiba(self):
        with self.assertRaisesRegex(BemenetHiba, 'olvasói hibát hordoz.*H6089'):
            self._betolt([_sor(_STRONGOS, 'a rokon H6089 szót fordítja.')])
        with self.assertRaisesRegex(BemenetHiba, 'olvasói hibát hordoz.*ezekben a versekben'):
            self._betolt([_sor(_STRONGOS, 'a Károli szava ezekben a versekben más szót fordít.')])

    def test_csoportsor_olvasoi_alakja_tobbes_szamban_allhat(self):
        oi = self._betolt([_sor(_CSOPORT_TOBBES, 'a Károli „átok” szava ezekben a versekben az אָלָה (álá) fordítása.')])
        self.assertEqual(oi.lapra(_CSOPORT_TOBBES, 'Zsolt 1:3')[1], 'B76')


class ValodiAdat(unittest.TestCase):
    """A három próbalap minden lapra kerülő indoklása átmegy a kapun (a B76-sorokkal)."""

    def test_a_probalapok_indoklasai(self):
        """A generátor két gyűjtője (a 3. szakasz vizsgált sorai, a 6. szakasz kereszthivatkozásos jelöltjei) minden
        indoklást a kapun át ad a lapra; a próbalapokon egyik sem áll meg."""
        b = Bemenet(kozos.GYOKER)
        for azonosito in _PROBALAPOK:
            m = MotivumId(azonosito)
            with self.subTest(azonosito):
                vizsgalt_be.vizsgalt_sorok(b, m)
                kh_be.kereszthiv_jeloltek(b, m)


if __name__ == '__main__':
    unittest.main()
