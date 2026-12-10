#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""test_koordinacios_meres.py -- F296 kézi menetnapló és tényleges átirat-token összesítése."""

import os
import sys
import tempfile
import unittest
from unittest.mock import patch

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import koordinacios_meres as M  # noqa: E402


def menet(azon, atadas, sid, feladat, munka='adat'):
    return {'menet_id': azon, 'par_id': 'P1', 'feladat': str(feladat), 'munka': munka, 'meret_ora': '2', 'atadas': atadas,
            'session_ids': sid, 'kezdet': '2026-12-09', 'munkaido_perc': '60', 'varakozas_perc': '5',
            'elso_hasznos_perc': '10', 'elfogadas': 'igen', 'ellenor_leletek': '1', 'javitokorok': '0',
            'kapufutasok': '1', 'proveniencia': 'teszt', 'megjegyzes': '', '_sor': 2}


class AdatEllenorzesTest(unittest.TestCase):
    def test_ervenyes_par(self):
        self.assertEqual(M.adat_hibak([menet('M1', 'igen', 's1', 297), menet('M2', 'nem', 's2', 298)]), [])

    def test_azonosito_tobbszor_vagy_hibas_par_hiba(self):
        sorok = [menet('M1', 'igen', 's1', 297), menet('M2', 'igen', 's2', 298)]
        sorok[1]['_sor'] = 3
        hibak = M.adat_hibak(sorok)
        self.assertTrue(any('pontosan egy átadásos' in h for h in hibak))

    def test_tsv_fejece_es_oszlopszam(self):
        with tempfile.TemporaryDirectory() as gyoker:
            os.makedirs(os.path.join(gyoker, 'adat'))
            with open(os.path.join(gyoker, 'adat', 'koordinacios_menetek.tsv'), 'w', encoding='utf-8') as f:
                f.write('\t'.join(M.FEJLEC) + '\nM1\tP1\n')
            _, hibak = M.tabla_olvas(gyoker)
            self.assertTrue(any('mező' in h for h in hibak))

    def test_tokenek_sessioonkent_deduplikalt_uzenetbol(self):
        adatok = [menet('M1', 'igen', 's1', 297), menet('M2', 'nem', 's2', 298)]
        uzenetek = {
            'u1': {'session': 's1', 'usage': {'input_tokens': 100, 'cache_read_input_tokens': 20,
                                               'cache_creation_input_tokens': 5, 'output_tokens': 10}},
            'u2': {'session': 's2', 'usage': {'input_tokens': 80, 'cache_read_input_tokens': 10,
                                               'output_tokens': 8}},
        }
        with patch.object(M.KM, 'atiratok', return_value=['dummy.jsonl']) as atirat, \
                patch.object(M.KM, 'beolvas', return_value=(uzenetek, {})):
            eredmeny, db, het = M.token_osszesit(adatok, ['fake'])
        self.assertEqual(het.isoformat(), '2026-12-05')
        self.assertEqual(db, 1)
        self.assertEqual(eredmeny['M1']['token'], 135)
        self.assertEqual(eredmeny['M2']['token'], 98)
        atirat.assert_called_once()

    def test_hianyzo_session_kent_nem_nullat_jelol(self):
        adatok = [menet('M1', 'igen', 'nincs', 297)]
        with patch.object(M.KM, 'atiratok', return_value=[]), patch.object(M.KM, 'beolvas', return_value=({}, {})):
            eredmeny, _, _ = M.token_osszesit(adatok, ['fake'])
        self.assertEqual(eredmeny['M1']['sid_hiany'], ['nincs'])

    def test_riport_kozli_a_minosegi_mutatokat_is(self):
        atadas = menet('M1', 'igen', 's1', 297)
        folytatas = menet('M2', 'nem', 's2', 298)
        tokenek = {
            'M1': {'sid_hiany': [], 'bemenet': 100, 'output': 20, 'token': 120},
            'M2': {'sid_hiany': [], 'bemenet': 90, 'output': 10, 'token': 100},
        }
        eredmeny = M.riport([atadas, folytatas], tokenek, 2, M.het_eleje(['2026-12-09', '2026-12-09']))
        self.assertIn('első hasznos perc (átadás/folytatás)', eredmeny)
        self.assertIn('elfogadás (átadás/folytatás)', eredmeny)
        self.assertIn('kapufutás (átadás/folytatás)', eredmeny)
        self.assertIn('igen/igen', eredmeny)


if __name__ == '__main__':
    unittest.main(verbosity=1)
