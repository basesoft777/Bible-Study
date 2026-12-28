#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_merge_kesz.py -- az `eszkozok/merge_kesz.py` tesztje (gh és git hívások helyettesítve; hálózat nincs).

Futtatás a repó gyökeréből:
    python eszkozok/teszt_merge_kesz.py
"""

import json
import os
import sys
import unittest

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)

import merge_kesz as mk  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

FEJ = '44b241d0aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
FEJ2 = '55c352e1bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'
MERGE = '9a81916eccccccccccccccccccccccccccccccc0'
GYUJTO = 'claude/f241-gyujto'


def futas(nev, concl='SUCCESS', id_='11'):
    return {'__typename': 'CheckRun', 'name': nev, 'status': 'COMPLETED', 'conclusion': concl,
            'detailsUrl': 'https://github.com/x/y/actions/runs/%s/job/1' % id_}


def pr(state='OPEN', draft=False, fej=FEJ, ellenorzesek=None, merge=None, alap='main'):
    return {'state': state, 'isDraft': draft, 'headRefOid': fej, 'baseRefName': alap,
            'statusCheckRollup': [futas('ellenorzes'), futas('feladatkovetes', 'SKIPPED')]
            if ellenorzesek is None else ellenorzesek,
            'mergeCommit': {'oid': merge} if merge else None}


class Hamis:
    """gh/git helyettes: a view-válaszok sorban jönnek, a hívásokat naplózza."""

    def __init__(self, view, os_rc=0, merge_rc=0, naplo_ki='', os_ag=None):
        # os_ag: ha adott, a fej csak ennek az ágnak őse (a többihez mérve az ősellenőrzés 1-et ad)
        self.view, self.os_rc, self.merge_rc, self.naplo_ki = list(view), os_rc, merge_rc, naplo_ki
        self.os_ag = os_ag
        self.hivasok = []

    def __call__(self, args, idokorlat=300):
        self.hivasok.append(args)
        if args[:3] == ['gh', 'pr', 'view']:
            return 0, json.dumps(self.view.pop(0) if len(self.view) > 1 else self.view[0]), ''
        if args[:3] == ['gh', 'pr', 'merge']:
            return self.merge_rc, '', 'nem olvasztható' if self.merge_rc else ''
        if args[:3] == ['gh', 'run', 'view']:
            return 0, self.naplo_ki, ''
        if args[:2] == ['git', 'merge-base']:
            if self.os_ag:
                return (0 if args[-1] == 'origin/' + self.os_ag else 1), '', ''
            return self.os_rc, '', ''
        return 0, 'nyers kimenet', ''

    def merge_hivott(self):
        return any(h[:3] == ['gh', 'pr', 'merge'] for h in self.hivasok)


class Tesztek(unittest.TestCase):
    def test_zold_merge_es_os(self):
        f = Hamis([pr(), pr(), pr('MERGED', merge=MERGE)])
        sor, kod = mk.fo(1037, fut=f)
        self.assertEqual(kod, 0)
        self.assertEqual(sor, '#1037 BENT: fej 44b241d0 ős az origin/main-ben (merge 9a81916e)')
        self.assertTrue(f.merge_hivott())
        m = [h for h in f.hivasok if h[:3] == ['gh', 'pr', 'merge']][0]
        self.assertEqual(m, ['gh', 'pr', 'merge', '1037', '--merge', '--match-head-commit', FEJ])
        self.assertIn(['gh', 'pr', 'checks', '1037', '--watch'], f.hivasok)

    def test_piros_nem_olvaszt(self):
        v = pr(ellenorzesek=[futas('e2_e37', 'FAILURE', '77'), futas('tesztek_1', 'FAILURE', '78'), futas('ok')])
        log = 'job\tlep\t2026-12-06T10:00:00.1Z E37 HIBA: hiányzó fájl x\njob\tlep\tzaj\njob\tlep\t2026-12-06T10:00:01Z FAIL: teszt_y\n'
        f = Hamis([v], naplo_ki=log)
        sor, kod = mk.fo(1035, fut=f)
        self.assertEqual(kod, 1)
        self.assertFalse(f.merge_hivott())
        self.assertTrue(sor.startswith('#1035 NEM: bukott: e2_e37, tesztek_1 — első HIBA: E37 HIBA: hiányzó fájl x | FAIL: teszt_y'), sor)
        self.assertIn(['gh', 'run', 'view', '77', '--log-failed'], f.hivasok)

    def test_visszhang_es_szinkod_kiszurve(self):
        log = ('e\tl\t2026-12-06T12:13:51.1Z ^[[36;1mgrep -F HIBA x^[[0m\n'
               'e\tl\t2026-12-06T12:14:04.9Z - `HIBA` a.yml:0 -- cím\x1b[0m\n')
        sor, _ = mk.fo(6, fut=Hamis([pr(ellenorzesek=[futas('e', 'FAILURE', '5')])], naplo_ki=log))
        self.assertTrue(sor.endswith('első HIBA: - `HIBA` a.yml:0 -- cím'), sor)

    def test_hibaszoveg_rovidul(self):
        v = pr(ellenorzesek=[futas('e', 'FAILURE', '5')])
        f = Hamis([v], naplo_ki='\n'.join('HIBA ' + 'x' * 150 for _ in range(5)))
        sor, _ = mk.fo(9, fut=f)
        self.assertLessEqual(len(sor.split('első HIBA: ')[1]), 200)

    def test_draft_nem_olvaszt(self):
        f = Hamis([pr(draft=True)])
        sor, kod = mk.fo(5, fut=f)
        self.assertEqual(kod, 1)
        self.assertIn('draft', sor)
        self.assertFalse(f.merge_hivott())
        self.assertNotIn(['gh', 'pr', 'checks', '5', '--watch'], f.hivasok)

    def test_mozgo_fej_nem_olvaszt(self):
        # a várás előtt FEJ, minden várás után más fej: kétszer vár, aztán megáll
        f = Hamis([pr(fej=FEJ), pr(fej=FEJ2), pr(fej='66d463f2' + 'd' * 32)])
        sor, kod = mk.fo(7, fut=f)
        self.assertEqual(kod, 1)
        self.assertIn('mozgó fej', sor)
        self.assertFalse(f.merge_hivott())
        self.assertEqual(sum(1 for h in f.hivasok if h[:3] == ['gh', 'pr', 'checks']), 2)

    def test_egyszer_mozgo_fej_masodik_varas_utan_olvaszt(self):
        f = Hamis([pr(fej=FEJ), pr(fej=FEJ2), pr(fej=FEJ2), pr('MERGED', fej=FEJ2, merge=MERGE)])
        sor, kod = mk.fo(7, fut=f)
        self.assertEqual(kod, 0)
        self.assertIn('fej 55c352e1', sor)

    def test_mar_merged_csak_os(self):
        f = Hamis([pr('MERGED', merge=MERGE)])
        sor, kod = mk.fo(1037, fut=f)
        self.assertEqual(kod, 0)
        self.assertTrue(sor.startswith('#1037 BENT: fej 44b241d0 ős az origin/main-ben (már olvasztva'), sor)
        self.assertFalse(f.merge_hivott())
        self.assertNotIn(['gh', 'pr', 'checks', '1037', '--watch'], f.hivasok)

    def test_merged_de_nem_os(self):
        sor, kod = mk.fo(3, fut=Hamis([pr('MERGED')], os_rc=1))
        self.assertEqual(kod, 1)
        self.assertIn('nem ős', sor)

    def test_gyujtoagra_meno_pr_az_alapagahoz_mer(self):
        # a #1532 esete: a fej a gyűjtőágban ős, a mainben még nem
        f = Hamis([pr(alap=GYUJTO), pr(alap=GYUJTO), pr('MERGED', merge=MERGE, alap=GYUJTO)], os_ag=GYUJTO)
        sor, kod = mk.fo(1532, fut=f)
        self.assertEqual((sor, kod), ('#1532 BENT: fej 44b241d0 ős az origin/%s-ben (merge 9a81916e)' % GYUJTO, 0))
        self.assertIn(['git', 'fetch', 'origin', '+refs/heads/%s:refs/remotes/origin/%s' % (GYUJTO, GYUJTO)], f.hivasok)
        f = Hamis([pr('MERGED', merge=MERGE, alap=GYUJTO)], os_ag=GYUJTO)
        sor, kod = mk.fo(1532, fut=f)
        self.assertEqual((sor, kod), ('#1532 BENT: fej 44b241d0 ős az origin/%s-ben (már olvasztva, merge 9a81916e)' % GYUJTO, 0))

    def test_gyujtoagban_sem_os_tovabbra_nem(self):
        # a main nem pótolja az alapágat: ha a fej csak a mainben ős, a gyűjtőágra menő PR válasza NEM
        for view in ([pr('MERGED', alap=GYUJTO)], [pr(alap=GYUJTO)]):
            sor, kod = mk.fo(3, nem_var=True, fut=Hamis(view, os_ag='main'))
            self.assertEqual(kod, 1)
            self.assertIn('nem ős az origin/%s-ben' % GYUJTO, sor)

    def test_mainre_meno_pr_hivasai_valtozatlanok(self):
        f = Hamis([pr('MERGED', merge=MERGE)], os_ag='main')
        self.assertEqual(mk.fo(1037, fut=f)[1], 0)
        self.assertEqual([h for h in f.hivasok if h[0] == 'git'],
                         [['git', 'fetch', 'origin'], ['git', 'merge-base', '--is-ancestor', FEJ, 'origin/main']])
        self.assertIn('baseRefName', f.hivasok[0][-1])
        self.assertEqual(mk.fo(3, fut=Hamis([pr('MERGED')], os_ag=GYUJTO))[1], 1)

    def test_szaraz_nem_olvaszt(self):
        f = Hamis([pr()])
        sor, kod = mk.fo(8, nem_var=True, szaraz=True, fut=f)
        self.assertEqual(kod, 0)
        self.assertIn('SZÁRAZ', sor)
        self.assertFalse(f.merge_hivott())

    def test_nem_var_nem_vár(self):
        f = Hamis([pr(), pr('MERGED', merge=MERGE)])
        mk.fo(8, nem_var=True, fut=f)
        self.assertFalse(any(h[:3] == ['gh', 'pr', 'checks'] for h in f.hivasok))

    def test_fuggo_es_ures_nem_olvaszt(self):
        fuggo = {'__typename': 'CheckRun', 'name': 'lassu', 'status': 'IN_PROGRESS', 'conclusion': ''}
        sor, kod = mk.fo(2, nem_var=True, fut=Hamis([pr(ellenorzesek=[fuggo])]))
        self.assertEqual(kod, 1)
        self.assertIn('még fut: lassu', sor)
        sor, kod = mk.fo(2, nem_var=True, fut=Hamis([pr(ellenorzesek=[])]))
        self.assertEqual(kod, 1)

    def test_merge_elutasitva(self):
        sor, kod = mk.fo(4, nem_var=True, fut=Hamis([pr()], merge_rc=1))
        self.assertEqual(kod, 1)
        self.assertIn('elutasítva', sor)

    def test_hivasi_hiba_kod_2(self):
        def rossz(args, idokorlat=300):
            raise mk.HivasiHiba('gh nem futott')
        with self.assertRaises(mk.HivasiHiba):
            mk.fo(1, fut=rossz)


if __name__ == '__main__':
    unittest.main(verbosity=1)
