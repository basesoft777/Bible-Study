#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K54: tényleges hosszabb csere lefedése, megjelenítési változtatás nélkül."""
import os
import sys
import unittest
from unittest.mock import patch

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ESZKOZOK)
import bdb_rovidites as BR  # noqa: E402
import hibaok_szamlalo as HS  # noqa: E402


class SorrendLefedesTeszt(unittest.TestCase):
    def csere(self, szoveg, parok):
        nyom = []
        tabla = {'H0001': parok}
        uj = BR._sorrend_csere(szoveg, 'H0001', tabla, nyom)
        self.assertEqual(uj, BR._sorrend_csere(szoveg, 'H0001', tabla))
        for b, e, regi, cel, kb, ke in nyom:
            self.assertEqual(szoveg[b:e], regi)
            self.assertEqual(uj[kb:ke], cel)
        return uj, nyom

    def lefed(self, szoveg, parok, forras='אב גד', cel='גד אב'):
        uj, nyom = self.csere(szoveg, parok)
        return HS._sorrend_lefedett(szoveg, uj, nyom, forras, cel)

    def test_annotalt_hosszabb_par(self):
        self.assertTrue(self.lefed('eleje (הַ)אב גד vege', [('(הַ)אב גד', 'גד (הַ)אב')]))

    def test_tobbszavas_hosszabb_par_azonos_futamon(self):
        self.assertTrue(self.lefed('eleje דה (הַ)אב גד vege',
                                 [('דה (הַ)אב גד', 'גד (הַ)אב דה')]))

    def test_kritikai_pont_annotacio_nem_nyelvtani_pontozas(self):
        self.assertTrue(self.lefed('(י בסוד ׅ׳עמד', [('(י בסוד ׅ׳עמד', 'עמד בסוד (י׳ׅ')],
                                 'י בסוד ׅ׳עמד', 'עמד בסוד י׳ׅ'))

    def test_nfd_prezentacios_alak_es_poziciok(self):
        self.assertTrue(self.lefed('eleje (הָ)אֵשׁ עַמּוּד vege',
                                 [('(הָ)אֵשׁ עַמּוּד', 'עַמּוּד (הָ)אֵשׁ')],
                                 'אֵשׁ עַמּוּד', 'עַמּוּד אֵשׁ'))

    def test_minden_konkret_elofordulas_kell(self):
        parok = [('(הַ)אב גד', 'גד (הַ)אב')]
        self.assertTrue(self.lefed('(הַ)אב גד; (הַ)אב גד', parok))
        self.assertFalse(self.lefed('(הַ)אב גד; אב גד', parok))

    def test_masutt_allo_cel_nem_menti_fel(self):
        self.assertFalse(self.lefed('אב, majd גד; (הַ)אב גד', [('(הַ)אב גד', 'גד (הַ)אב')],
                                  'אב, majd גד', 'גד אב'))

    def test_szo_halmaz_hibas_sorrendben_nem_eleg(self):
        self.assertFalse(self.lefed('(הַ)אב גד', [('(הַ)אב גד', '(הַ)אב גד')]))

    def test_mas_token_helyen_allo_cel_nem_lefedes(self):
        # A kívánt két szó a hosszabb célban megvan, de a konkrét forrás-szavakat
        # a megismételt tokenek miatt nem lehet egyedileg oda visszakövetni.
        self.assertFalse(self.lefed('גד (הַ)אב גד', [('גד (הַ)אב גד', 'גד (הַ)אב גד')]))

    def test_nyelvtani_pontozas_elterese_nem_annotacio(self):
        self.assertFalse(self.lefed('(הַ)אָב גָד', [('(הַ)אָב גָד', 'גַד (הַ)אָב')],
                                  'אָב גָד', 'גָד אָב'))

    def test_kozbeszurt_teljes_heber_szo_nem_rovid_cel(self):
        self.assertFalse(self.lefed('(הַ)אב גד דה', [('(הַ)אב גד דה', 'גד דה (הַ)אב')]))

    def test_c1_elteres_miatt_nem_alkalmazott_par(self):
        self.assertFalse(self.lefed('וָשׁוּבוּ עִבְרוּ',
                                  [('וָ\u0099שׁוּבוּ עִבְרוּ', 'עִבְרוּ וָ\u0099שׁוּבוּ')],
                                  'וָ\u0099שׁוּבוּ עִבְרוּ', 'עִבְרוּ וָ\u0099שׁוּבוּ'))

    def test_atfedes_miatt_kihagyott_par_nincs_a_nyomban(self):
        uj, nyom = self.csere('(הַ)אב גד דה', [
            ('(הַ)אב גד דה', 'דה (הַ)אב גד'), ('(הַ)אב גד', 'גד (הַ)אב')])
        self.assertEqual(len(nyom), 1)
        self.assertFalse(HS._sorrend_lefedett('(הַ)אב גד דה', uj, nyom, 'אב גד', 'גד אב'))

    def test_nyom_tartomanyai_valtozo_hosszu_cserek_utan(self):
        uj, nyom = self.csere('(הַ)אב גד; דה וז; (הַ)אב גד', [
            ('(הַ)אב גד', 'גד אב'), ('דה וז', 'וז דה דה')])
        self.assertEqual(uj, 'גד אב; וז דה דה; גד אב')
        self.assertEqual(len(nyom), 3)

    def test_ures_vagy_nincs_par_nincs_nyom(self):
        for szoveg in ['', 'szoveg']:
            self.assertEqual(self.csere(szoveg, []), (szoveg, []))

    def test_szamlalo_annotalt_es_beagyazott_csoportja(self):
        jav = [['strong', 'sorszam', 'forras_alak', 'javitott_alak', 'hiba', 'allapot'],
               ['H0001', '1', 'אב גד', 'גד אב', 'heber_sorrend', 'javitva'],
               ['H0001', '2', '(הַ)אב גד', 'גד (הַ)אב', 'heber_sorrend', 'javitva'],
               ['H0002', '1', 'אב גד', 'גד אב', 'heber_sorrend', 'javitva'],
               ['H0003', '1', 'אב גד', 'גד אב', 'heber_sorrend', 'javitva']]
        hu = [['strong', 'sorszam', 'szoveg_hu'],
              ['H0001', '1', '(הַ)אב גד'], ['H0002', '1', 'האב גדה'],
              ['H0003', '1', 'גד, majd אב']]
        parok = {'H0001': [('(הַ)אב גד', 'גד (הַ)אב'), ('אב גד', 'גד אב')],
                 'H0002': [('אב גד', 'גד אב')], 'H0003': [('אב גד', 'גד אב')]}
        with patch.object(HS, 'tsv_sorok', side_effect=lambda p: jav if p == 'jav' else hu), \
                patch.object(BR, 'sorrend_javitasok', return_value=parok):
            db, lap, peldak = HS.szamol_heber_sorrend_magyar_atrendez(hu_ut='hu', jav_ut='jav')
        self.assertEqual((db, lap), (1, None))
        self.assertEqual([p.split(':')[0] for p in peldak], ['H0003|1'])
        self.assertEqual(HS.CSOPORT_SOROK[HS.OK_HEBER_SORREND_MAGYAR_ATRENDEZ],
                         ['beagyazott (szándékos, nem hibaszám): 1'])


if __name__ == '__main__':
    unittest.main()
