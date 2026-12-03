#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_akadaly_szemle.py -- az `eszkozok/akadaly_szemle.py` tesztjei (gh és napló kézzel adott adattal; hálózat nincs).

Futtatás a repó gyökeréből:
    python eszkozok/teszt_akadaly_szemle.py
"""

import json
import os
import shutil
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)

import akadaly_szemle as ak  # noqa: E402
import gepsor  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


def napló_sor(ts, esemeny, jegy, mod, wt, leiras, vart='', futott=''):
    return '\t'.join([ts, esemeny, jegy, mod, '1', wt, leiras, vart, futott])


def iso(dt):
    return dt.strftime('%Y-%m-%dT%H:%M:%SZ')


class GepsorSzakaszTeszt(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix='akadaly_teszt_')

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def napló(self, nev, sorok):
        ut = os.path.join(self.tmp, nev)
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\t'.join(gepsor.NAPLO_FEJ) + '\n' + '\n'.join(sorok) + '\n')
        return ut

    def test_csoportositas_es_leghosszabb(self):
        ma = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
        ut = self.napló('a.tsv', [
            napló_sor(ma, 'belep', 'j1', 'rendes', 'C:\\x\\wt-a', 'kapu'),
            napló_sor(ma, 'vege', 'j1', 'rendes', 'C:\\x\\wt-a', 'kapu', '600', '1200'),
            napló_sor(ma, 'belep', 'j2', 'hatul', 'C:\\x\\wt-b', 'mérés'),
            napló_sor(ma, 'vege', 'j2', 'hatul', 'C:\\x\\wt-b', 'mérés', '1800', '60'),
            napló_sor(ma, 'belep', 'j3', 'rendes', 'C:\\x\\wt-a', 'kapu2'),
        ])
        r = ak.gepsor_szakasz([ut], 7)
        self.assertTrue(r['mert'])
        self.assertEqual(r['jegyek'], 3)
        self.assertEqual(r['vege_nelkul'], 1)
        self.assertEqual(r['vart_perc_ossz'], 40.0)
        self.assertEqual(r['futott_perc_ossz'], 21.0)
        self.assertEqual(r['leghosszabb_varakozas'][0]['worktree'], 'wt-b')
        self.assertEqual(r['leghosszabb_varakozas'][0]['vart_perc'], 30.0)
        kulcsok = {(c['worktree'], c['mod']): c for c in r['munkakonyvtaranként']}
        self.assertEqual(kulcsok[('wt-a', 'rendes')]['jegy'], 2)
        self.assertIn('scope=', r['proveniencia'])
        self.assertIn('forras=', r['proveniencia'])
        self.assertIn('ts=', r['proveniencia'])

    def test_tobb_naplo_es_ablak(self):
        ma = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
        regi = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%dT%H:%M:%S')
        a = self.napló('a.tsv', [napló_sor(ma, 'vege', 'j1', 'rendes', '/vps/wt', 'x', '60', '60')])
        b = self.napló('b.tsv', [napló_sor(ma, 'vege', 'j1', 'rendes', '/vps/wt', 'y', '120', '60'),
                                 napló_sor(regi, 'vege', 'j9', 'rendes', '/vps/wt', 'régi', '999', '1')])
        r = ak.gepsor_szakasz([a, b], 7)
        # azonos jegynév két naplóban két külön jegy; a régi kiesik az ablakból
        self.assertEqual(r['jegyek'], 2)
        self.assertEqual(r['vart_perc_ossz'], 3.0)

    def test_hianyzo_vagy_ures_naplo_nem_mert(self):
        r = ak.gepsor_szakasz([os.path.join(self.tmp, 'nincs.tsv')], 7)
        self.assertFalse(r['mert'])
        self.assertIn('hiányzik', r['ok'])


class PrSzakaszTeszt(unittest.TestCase):
    def gh_hamis(self, most):
        def gh(args, repo=None):
            if args[:2] == ['pr', 'list']:
                return [
                    {'number': 1, 'title': 'a', 'createdAt': iso(most - timedelta(hours=3)),
                     'mergedAt': iso(most - timedelta(hours=1)), 'commits': [{}, {}, {}]},
                    {'number': 2, 'title': 'b', 'createdAt': iso(most - timedelta(hours=2)),
                     'mergedAt': iso(most - timedelta(hours=1, minutes=30)), 'commits': [{}]},
                    {'number': 3, 'title': 'régi', 'createdAt': iso(most - timedelta(days=40)),
                     'mergedAt': iso(most - timedelta(days=39)), 'commits': [{}]},
                ], None
            if args[:2] == ['run', 'list']:
                return [
                    {'databaseId': 10, 'conclusion': 'failure', 'createdAt': iso(most - timedelta(hours=2))},
                    {'databaseId': 11, 'conclusion': 'failure', 'createdAt': iso(most - timedelta(hours=1))},
                    {'databaseId': 12, 'conclusion': 'success', 'createdAt': iso(most - timedelta(hours=1))},
                    {'databaseId': 13, 'conclusion': 'failure', 'createdAt': iso(most - timedelta(days=50))},
                ], None
            if args[:2] == ['run', 'view']:
                return {'jobs': [{'name': 'ellenorzes', 'conclusion': 'failure'},
                                 {'name': 'ok-job', 'conclusion': 'success'}]}, None
            return None, 'ismeretlen'
        return gh

    def test_szamok(self):
        most = datetime.now(timezone.utc)
        r = ak.pr_szakasz(7, gh=self.gh_hamis(most), most=most)
        self.assertTrue(r['mert'])
        self.assertEqual(r['merge_elt_pr'], 2)
        self.assertEqual(r['merge_ig_perc_max'], 120.0)
        self.assertEqual(r['merge_ig_perc_median'], 75.0)
        self.assertEqual(r['commit_ossz'], 4)
        self.assertEqual(r['ci_futas'], 3)
        self.assertEqual(r['ci_bukott_futas'], 2)
        self.assertEqual(r['ismetlodo_bukott_jobok'], [{'job': 'ellenorzes', 'db': 2}])

    def test_gh_hiba_nem_mert(self):
        r = ak.pr_szakasz(7, gh=lambda a, repo=None: (None, 'nincs gh'))
        self.assertFalse(r['mert'])
        self.assertEqual(r['ok'], 'nincs gh')

    def test_ci_hiba_csak_ci_nem_mert(self):
        most = datetime.now(timezone.utc)
        alap = self.gh_hamis(most)

        def gh(args, repo=None):
            if args[:2] == ['run', 'list']:
                return None, 'rate limit'
            return alap(args, repo)
        r = ak.pr_szakasz(7, gh=gh, most=most)
        self.assertTrue(r['mert'])
        self.assertEqual(r['ci_nem_mert'], 'rate limit')
        self.assertIsNone(r['ci_bukott_futas'])
        self.assertIn('nem mért', ak.markdown({'ts': 't', 'nap': 7, 'gepsor': {'mert': False, 'ok': 'x', 'proveniencia': 'p'},
                                                 'pr': r, 'atado': {'mert': False, 'ok': 'y', 'proveniencia': 'p'}}))


class JelentesTeszt(unittest.TestCase):
    def test_json_es_markdown(self):
        j = ak.jelentes(7, [os.path.join(tempfile.gettempdir(), 'nincs_ilyen_naplo.tsv')], nincs_gh=True)
        json.dumps(j, ensure_ascii=False)
        self.assertFalse(j['gepsor']['mert'])
        self.assertFalse(j['pr']['mert'])
        self.assertTrue(j['atado']['mert'])
        self.assertIn('ok_szerint', j['atado'])
        md = ak.markdown(j)
        self.assertEqual(md.count('scope='), 3)
        self.assertIn('nem mért', md)

    def test_main_ki_fajl(self):
        tmp = tempfile.mkdtemp(prefix='akadaly_ki_')
        try:
            ki = os.path.join(tmp, 'j.json')
            self.assertEqual(ak.main(['--nincs-gh', '--json', '--naplo', os.path.join(tmp, 'x.tsv'), '--ki', ki]), 0)
            with open(ki, encoding='utf-8') as f:
                self.assertIn('gepsor', json.load(f))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    unittest.main(verbosity=1)
