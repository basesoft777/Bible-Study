#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F241-KI23.26: a főpróba olvasói BDB-kapuja (`naplok/BEOLVASZTAS/foproba/olvaso_bdb.py`) jelzésenként mér: egy listán lévő szó
más vesztesége is megállítja. A minta a H6440 egy valódi bekezdéspárja (`naplok/BEOLVASZTAS/olvasojelek/h6440_minta.json`)."""
import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile
import types
import unittest
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(ITT)
sys.path.insert(0, ITT)
import zarolista as Z  # noqa: E402

B = os.path.join(GY, 'naplok', 'BEOLVASZTAS')
spec = importlib.util.spec_from_file_location('olvaso_bdb', os.path.join(B, 'foproba', 'olvaso_bdb.py'))
O = importlib.util.module_from_spec(spec)
spec.loader.exec_module(O)


class Kapu(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(B, 'olvasojelek', 'h6440_minta.json'), encoding='utf-8') as f:
            cls.m = json.load(f)
        cls.sorok = O.lista()
        cls.o = Z.osszevet_modul(GY)
        cls.hiv = cls.o.Hivatkozas(cls.o.tahot())

    def jelzesek(self, regi, uj, strong='H6440'):
        return [dict(strong=strong, nyelv=n, jelzes=j, ujjlenyomat=Z.jelzes_ujjlenyomat(strong, n, j, x, y), regi=x, uj=y)
                for n, j, x, y in Z.romlas_parok(self.o, strong, regi, uj, self.hiv, lambda _f: True)]

    def uj(self, uj, tovabb='', lepes='jeloles'):
        """Az új jelzések, ha a kártya a mintabekezdésből és egy változatlan bekezdésből áll."""
        masik = '\nelőtte: 1Móz 23:17; 2Móz 14:2'
        return O.vet(self.jelzesek({'hu': self.m['regi'] + masik}, {'hu': uj + (tovabb or masik)}), self.sorok, lepes)[0]

    def test_ismert_jelzes_atmegy(self):
        j = self.jelzesek({'hu': self.m['regi']}, {'hu': self.m['uj']})
        self.assertEqual([[x[k] for k in O.KULCS] for x in j], [[self.m[k] for k in O.KULCS]])
        self.assertEqual(self.uj(self.m['uj']), [])

    def test_egy_hivatkozas_torlese_bukik(self):
        """A H6440 a listán van; bármelyik hivatkozása vész el, a kapu új jelzést ad."""
        for h in ('2Móz 14:2', '1Móz 23:17', '1Krón 19:7', '30:6', '40:5', '1Kir 6:21', '7:49'):
            with self.subTest(h):
                self.assertEqual(self.m['uj'].count(h), 1)
                self.assertEqual(len(self.uj(self.m['uj'].replace(h, ''))), 1)

    def test_mas_bekezdes_vesztesege_bukik(self):
        self.assertEqual([x['jelzes'] for x in self.uj(self.m['uj'], '\nelőtte: 1Móz 23:17')], ['elveszett hivatkozás: 1'])

    def test_mas_lepes_es_ismetles_bukik(self):
        self.assertEqual(len(self.uj(self.m['uj'], lepes='jel')), 1)
        j = self.jelzesek({'hu': self.m['regi']}, {'hu': self.m['uj']})
        self.assertEqual(len(O.vet(j * 2, self.sorok, 'jeloles')[0]), 1)       # egy listasor egy jelzést fed

    def test_nem_jelzo_sor_kiiras(self):
        self.assertEqual(O.vet([], [r for r in self.sorok if r['ujjlenyomat'] == self.m['ujjlenyomat']], 'jeloles'),
                         ([], [tuple(self.m[k] for k in O.KULCS)]))

    def test_a_csonka_h8104_nincs_a_listan(self):
        """A H8104 Qal 1.b csonka magyarjának 29-es jelzését (HIBA) a lista nem fedi; a pótlás utáni 32-es áll rajta."""
        self.assertEqual({r['jelzes'] for r in self.sorok if r['strong'] == 'H8104' and r['lepes'] == 'jeloles'},
                         {'elveszett hivatkozás: 8', 'elveszett hivatkozás: 1', 'elveszett hivatkozás: 32'})

    def test_hibas_lista_megall(self):
        jo = ['jel', 'H0001', 'hu', 'több […]', 'VÁRT', 'ok', '0' * 16]
        for i, ertek in ((4, 'HIBA'), (4, ''), (6, 'abc'), (5, '')):
            with self.subTest(ertek), tempfile.TemporaryDirectory() as d:
                ut = os.path.join(d, 'l.tsv')
                with open(ut, 'w', encoding='utf-8') as f:
                    f.write('\t'.join(O.FEJ) + '\n' + '\t'.join(jo) + '\n')
                self.assertEqual(len(O.lista(ut)), 1)
                with open(ut, 'w', encoding='utf-8') as f:
                    f.write('\t'.join(O.FEJ) + '\n' + '\t'.join(jo[:i] + [ertek] + jo[i + 1:]) + '\n')
                self.assertRaises(SystemExit, O.lista, ut)

    def main(self, jelzesek, romlott, hiba=0):
        def fut(argv, **_kw):
            if jelzesek is not None:
                with open(argv[argv.index('--jelzesek') + 1], 'w', encoding='utf-8') as f:
                    json.dump(jelzesek, f)
            ki = 'vizsgált szócikk: 8090, blokk nélkül: 0, eltérő: 1, megjelenítési hiba: %d\nromlott hely: %d\n' % (hiba, romlott)
            return types.SimpleNamespace(stdout=ki.encode('utf-8'), stderr=b'', returncode=1)
        ki = io.StringIO()
        with mock.patch.object(O.subprocess, 'run', fut), mock.patch.object(sys, 'argv', ['x', 'jeloles', '--elotte', '.']), contextlib.redirect_stdout(ki):
            return O.main(), ki.getvalue()

    def test_kilepesi_kod(self):
        ismert = self.jelzesek({'hu': self.m['regi']}, {'hu': self.m['uj']})
        uj = self.jelzesek({'hu': self.m['regi']}, {'hu': self.m['uj'].replace('1Kir 6:21', '')})          # a „7:49” a könyvnevét is elveszti
        kod, ki = self.main(ismert, 1)
        self.assertEqual(kod, 0)
        self.assertRegex(ki, r'új: 0; megjelenítési hiba: 0')          # a `meresek.tsv` várt mintája
        kod, ki = self.main(uj, 1)
        self.assertEqual(kod, 1)
        self.assertIn('ÚJ JELZÉS: H6440: hu: elveszett hivatkozás: 11', ki)
        self.assertEqual(self.main(ismert, 1, hiba=1)[0], 1)
        self.assertEqual(self.main(None, 1)[0], 2)                     # nincs jelzéslista: nem mérhető
        self.assertEqual(self.main(ismert, 2)[0], 2)                   # a két szám nem egyezik: nem mérhető


if __name__ == '__main__':
    unittest.main()
