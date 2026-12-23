#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A `csere_keszit.py` tesztje (F241 KI23.11): a régi alak keresésének várt versei és a bemenetek megállásai.

    python naplok/BEOLVASZTAS/sece_itelet/teszt_csere_keszit.py
"""
import importlib.util
import os
import sys
import tempfile
import unittest

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

_spec = importlib.util.spec_from_file_location(
    'itelet_csere', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'csere_keszit.py'))
C = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(C)


class Versek(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kozos = C.Kozos(list(C.LXJ.macula_tokenek(C.KONK, C.LXJ.javitasok(C.GYOKER))))

    def helyek(self, g, regi, sajat=()):
        return [dict(x) for x in self.kozos.versek(g, regi, sajat)]

    def test_strong_nelkuli_rokon_gorog_szo(self):
        _biztos, gyanus = self.helyek('G4088', 'מָרָא')
        self.assertIn('Ruth 1:20', gyanus)

    def test_massalhangzos_kereses(self):
        for g, regi, vart in (('G2476', 'גָּבָהּ', ('Dán 8:3', 'Ez 31:14')), ('G4863', 'עָצָר', ('Neh 6:10',))):
            self.assertTrue(self.kozos.nincs_pontos(regi), regi)
            _biztos, gyanus = self.helyek(g, regi)
            for v in vart:
                self.assertIn(v, gyanus)

    def test_sajat_tanuhely(self):
        biztos, _gyanus = self.helyek('G2192', 'עָמַד', ['Ez 10:19'])
        self.assertIn('saját tanúhely', biztos['Ez 10:19'])

    def test_igekoto_onmagaban_nem_rokon(self):
        self.assertFalse(C.rokon_gorog('καταβαινω', {'καταλειπω'}))
        self.assertTrue(C.rokon_gorog('πικραν', {'πικρια'}))
        self.assertFalse(C.rokon_gorog('καταβαινω', {'καταρα'}))
        self.assertTrue(C.rokon_gorog('καταραομαι', {'καταρα'}))


class Bemenetek(unittest.TestCase):
    def fajl(self, szoveg):
        f = tempfile.NamedTemporaryFile('w', encoding='utf-8', delete=False, suffix='.tsv')
        f.write(szoveg)
        f.close()
        self.addCleanup(os.remove, f.name)
        return f.name

    def test_kihagy(self):
        ki = C.beolvas_kihagy(self.fajl('# megjegyzés\nG0001\tא\tnyitott ok\n'))
        self.assertEqual(ki, {('G0001', 'א'): 'nyitott ok'})
        C.kihagy_maradek(ki, {('G0001', 'א')})
        with self.assertRaises(SystemExit):
            C.kihagy_maradek(ki, set())
        with self.assertRaises(SystemExit):
            C.beolvas_kihagy(self.fajl('G0001\tא\n'))

    def test_tovabbi_negy_oszlop(self):
        r = C.beolvas_tovabbi(self.fajl('# fej\nG0001\tא\tב\tkét vak olvasó: hiba.\n'))
        self.assertEqual(r[0]['kezek'], 'két vak olvasó: hiba.')
        for rossz in ('G0001\tא\tב\n', '# üres\n'):
            with self.assertRaises(SystemExit):
                C.beolvas_tovabbi(self.fajl(rossz))


if __name__ == '__main__':
    unittest.main()
