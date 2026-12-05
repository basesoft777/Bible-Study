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


class VpsSzakaszTeszt(unittest.TestCase):
    """A VPS gépsor-naplója külön szakaszban; hiba esetén nem mért, nem bukik (F258)."""

    class Folyamat(object):
        def __init__(self, kod=0, ki='', hiba=''):
            self.returncode, self.stdout, self.stderr = kod, ki, hiba

    def napló(self, ts):
        fej = '\t'.join(gepsor.NAPLO_FEJ)
        return '\n'.join([fej,
                          napló_sor(ts, 'belep', 'j1', 'rendes', '/home/biblialex/wt/z16', 'lapgen'),
                          napló_sor(ts, 'vege', 'j1', 'rendes', '/home/biblialex/wt/z16', 'lapgen', '1440', '60')]) + '\n'

    def test_lehoz_zona_es_naplo(self):
        ki = ak.vps_naplo_lehoz(run=lambda *a, **k: self.Folyamat(0, '+0100\nsor1\nsor2\n'))
        self.assertEqual(ki, ('sor1\nsor2\n', 60, ''))

    def test_lehoz_hibak_nem_dobnak(self):
        for run in (lambda *a, **k: self.Folyamat(255, '', 'Connection timed out'),
                    lambda *a, **k: (_ for _ in ()).throw(OSError('nincs ssh')),
                    lambda *a, **k: self.Folyamat(0, 'nem zona\nx\n')):
            szoveg, zona, ok = ak.vps_naplo_lehoz(run=run)
            self.assertIsNone(szoveg)
            self.assertTrue(ok)

    def test_vps_szakasz_a_vps_zonajaban_szamol(self):
        most = datetime(2026, 12, 5, 12, 0, tzinfo=timezone.utc)
        ts = (most + timedelta(hours=2) - timedelta(hours=1)).strftime('%Y-%m-%dT%H:%M:%S')   # a VPS +0200: helyi ideje 1 órával ezelőtt
        sz = ak.vps_szakasz(7, lehoz=lambda: (self.napló(ts), 120, ''), helyi_most=most)
        self.assertTrue(sz['mert'])
        self.assertEqual(sz['jegyek'], 1)
        self.assertEqual(sz['vps_zona_perc'], 120)
        self.assertIn('ssh biblialex-vps', sz['proveniencia'])
        regi = (most - timedelta(days=30)).strftime('%Y-%m-%dT%H:%M:%S')
        self.assertEqual(ak.vps_szakasz(7, lehoz=lambda: (self.napló(regi), 0, ''), helyi_most=most)['jegyek'], 0)

    def test_vps_nem_elerheto_a_jelentes_ep(self):
        j = ak.jelentes(7, [os.path.join(tempfile.gettempdir(), 'nincs_ilyen_naplo.tsv')], nincs_gh=True,
                        vps_lehoz=lambda: (None, None, 'a VPS nem érhető el (teszt)'))
        self.assertFalse(j['gepsor_vps']['mert'])
        md = ak.markdown(j)
        self.assertIn('### helyi gép', md)
        self.assertIn('### VPS', md)
        self.assertIn('a VPS nem érhető el (teszt)', md)
        json.dumps(j, ensure_ascii=False)

    def test_nincs_vps_kihagyja(self):
        j = ak.jelentes(7, [os.path.join(tempfile.gettempdir(), 'nincs_ilyen_naplo.tsv')], nincs_gh=True, vps=False)
        self.assertNotIn('gepsor_vps', j)


class AtadoSzakaszTeszt(unittest.TestCase):
    """Az átadók kis- és nagybetűs névvel, a nyitott ágakon is (F258)."""

    def test_nagybetus_atado_es_nyitott_ag(self):
        most = datetime(2026, 12, 5, 12, 0)

        def git(args, idokorlat=60):
            if args[0] == 'for-each-ref':
                return 'origin/main 2026-12-05\norigin/claude/z16 2026-12-05\norigin/claude/regi 2020-01-01\n'
            if args[:2] == ['log', '--diff-filter=A'] and 'origin/main..origin/claude/z16' in args:
                return '@@2026-12-05\nnaplok/F241_Z16_ATADO_9.md\n@@2026-12-04\nnaplok/F241_Z16_ATADO_1.md\n'
            if args[:2] == ['log', '--diff-filter=A']:
                self.assertIn('origin/main', args)
                return '@@2026-12-04\nnaplok/F241_Z16_ATADO_1.md\n@@2026-12-04\nnaplok/F239_atado_U1.md\n'
            raise AssertionError(args)

        sz = ak.atado_szakasz(7, most=most, git=git)
        self.assertEqual(sz['atado_osszes'], 2)
        self.assertEqual(sz['atado_az_ablakban'], 2)
        self.assertEqual(sz['nyitott_agon'], 1)   # az _1 már a main-en: csak a _9 új
        self.assertEqual(sz['nyitott_ag_fajlok'][0]['ag'], 'origin/claude/z16')

    def test_nyitott_ag_hiba_nem_buktat(self):
        def git(args, idokorlat=60):
            if args[0] == 'for-each-ref':
                raise OSError('git hiba: teszt')
            return '@@2026-12-04\nnaplok/F241_Z16_ATADO_1.md\n'

        sz = ak.atado_szakasz(7, most=datetime(2026, 12, 5), git=git)
        self.assertTrue(sz['mert'])
        self.assertIsNone(sz['nyitott_agon'])
        self.assertIn('teszt', sz['nyitott_ag_ok'])

    def test_valodi_repo_latja_a_nagybetus_atadokat(self):
        sz = ak.atado_szakasz(3650)
        if not sz['mert']:
            self.skipTest(sz['ok'])
        self.assertTrue(any('ATADO' in f for f in (x['fajl'] for x in sz['fajlok_az_ablakban'])), sz['fajlok_az_ablakban'][:3])


class JelentesTeszt(unittest.TestCase):
    def test_json_es_markdown(self):
        j = ak.jelentes(7, [os.path.join(tempfile.gettempdir(), 'nincs_ilyen_naplo.tsv')], nincs_gh=True, vps=False)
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
            self.assertEqual(ak.main(['--nincs-gh', '--nincs-vps', '--json', '--naplo', os.path.join(tmp, 'x.tsv'), '--ki', ki]), 0)
            with open(ki, encoding='utf-8') as f:
                self.assertIn('gepsor', json.load(f))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    unittest.main(verbosity=1)
