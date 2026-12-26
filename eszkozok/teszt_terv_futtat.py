#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""terv_futtat.py tesztjei: állapot (kész / fut / élő kész / vár / szabad / szerkesztői döntés / elvetve), indító mezők,
a Függés-sor regexei, ismeretlen szál, offline mód; a taskindító mód (`szabad --taskok`) és a `brief` parancs (KU12.3).
Ideiglenes gyökér, hamisított gh/git-réteg; a taskindító integrációs próbája a valódi `adat/` táblákra fut."""

import datetime
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modell_szerep_or as MSZ  # noqa: E402
import session_cim_or as CIM  # noqa: E402
import terv_futtat as T  # noqa: E402
import inditas_fugges_or as H  # noqa: E402

FEJ = '\t'.join(T.OSZLOPOK)

def sor(lepes, leiras='Egy lépés. Második mondat.', allapot='nyitott', hiv='', sorrend='', fugg='', merce='mérce', szerep='gazda', szal='241'):
    return '\t'.join([szal, lepes, leiras, allapot, hiv, sorrend, fugg, merce, szerep])


MOST = datetime.datetime(2026, 12, 19, 12, 0, tzinfo=datetime.timezone.utc)
FRISS = MOST - datetime.timedelta(hours=2)
REGI = MOST - datetime.timedelta(hours=30)


def pr_adat(state, ido=None):
    d = {'state': state}
    if ido is not None:
        d['commits'] = [{'committedDate': ido.isoformat()}]
    return d


def ag_adat(utolso=None, beolvadt=False, pusholt=True, fej=None):
    return {'van': True, 'pusholt': pusholt, 'utolso': utolso, 'beolvadt': beolvadt, 'fej': fej}


def lista(*szamok, oid='abc'):
    return [{'number': n, 'headRefOid': oid} for n in szamok]


class Hamis:
    """Hamisított gh/git-réteg: számolja a hívásokat."""

    def __init__(self, prok=None, agak=None, listak=None):
        self.prok = prok or {}
        self.agak = agak or {}
        self.listak = listak or {}
        self.pr_hivasok = []
        self.ag_hivasok = []
        self.lista_hivasok = []

    def lista(self, nev):
        self.lista_hivasok.append(nev)
        return self.listak.get(nev, [])

    def gh(self, szam):
        self.pr_hivasok.append(int(szam))
        return self.prok.get(int(szam))

    def ag(self, nev):
        self.ag_hivasok.append(nev)
        v = self.agak.get(nev, False)
        if v is True:
            return ag_adat()
        if v is False:
            return {'van': False, 'pusholt': False, 'utolso': None, 'beolvadt': None, 'fej': None}
        return v


class Alap(unittest.TestCase):
    def gyoker(self, sorok):
        g = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, g, True)
        os.makedirs(os.path.join(g, 'adat'))
        os.makedirs(os.path.join(g, 'eszkozok'))
        shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modell_szerepek.json'), os.path.join(g, 'eszkozok', 'modell_szerepek.json'))
        shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'adat', 'szerep_szerzodesek.tsv'), os.path.join(g, 'adat', 'szerep_szerzodesek.tsv'))
        with open(os.path.join(g, 'adat', 'terv_lepesek.tsv'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# teszt\n' + FEJ + '\n' + '\n'.join(sorok) + '\n')
        return g

    def fut(self, sorok, hamis=None, offline=False):
        hamis = hamis or Hamis()
        f = T.Futtato(self.gyoker(sorok), '241', offline=offline, gh=hamis.gh, ag=hamis.ag, ghlista=hamis.lista, most=MOST)
        f.szamol_mind()
        return f, hamis


class AllapotTeszt(Alap):
    def kod(self, f, lepes):
        return f.allapot(lepes)['kod']

    def test_allapotok(self):
        h = Hamis(prok={1: {'state': 'OPEN'}, 2: {'state': 'MERGED'}, 3: {'state': 'CLOSED'}}, agak={'claude/x-ag': True})
        f, _ = self.fut([
            sor('A', allapot='kesz', hiv='PR #99'),
            sor('B', allapot='elvetve', hiv='DT1001'),
            sor('C', hiv='PR #1'),                       # OPEN -> fut
            sor('D', hiv='PR #2'),                       # MERGED, a táblán nyitott -> élő kész
            sor('E', hiv='PR #3'),                       # lezárva merge nélkül -> vár
            sor('F', hiv='ág claude/x-ag; D40'),         # ág -> fut
            sor('G', fugg='A,D'),                        # minden kész -> szabad
            sor('H', fugg='A,C'),                        # C fut -> vár (C)
            sor('I', fugg='A', szerep='szerkesztő'),     # szerkesztői döntésre vár
            sor('J', fugg='H'),                          # lánc: vár (H)
        ], h)
        self.assertEqual(self.kod(f, 'A'), 'kesz')
        self.assertEqual(self.kod(f, 'B'), 'elvetve')
        self.assertEqual(self.kod(f, 'C'), 'fut')
        self.assertIn('PR #1', f.allapot('C')['szoveg'])
        self.assertEqual(self.kod(f, 'D'), 'kesz')
        self.assertIn('élő: PR #2 MERGED', f.allapot('D')['szoveg'])
        self.assertEqual(self.kod(f, 'E'), 'var')
        self.assertIn('lezárva merge nélkül', f.allapot('E')['szoveg'])
        self.assertEqual(self.kod(f, 'F'), 'fut')
        self.assertIn('ág claude/x-ag', f.allapot('F')['szoveg'])
        self.assertEqual(self.kod(f, 'G'), 'szabad')
        self.assertEqual((self.kod(f, 'H'), f.allapot('H')['szoveg']), ('var', 'vár (C)'))
        self.assertEqual(self.kod(f, 'I'), 'szerkeszto')
        self.assertEqual(self.kod(f, 'J'), 'var')

    def test_tobb_pr_csak_ha_mind_merged(self):
        h = Hamis(prok={1: {'state': 'MERGED'}, 2: {'state': 'OPEN'}})
        f, _ = self.fut([sor('A', hiv='PR #1, PR #2')], h)
        self.assertEqual(self.kod(f, 'A'), 'fut')
        h = Hamis(prok={1: {'state': 'MERGED'}, 2: {'state': 'MERGED'}})
        f, _ = self.fut([sor('A', hiv='PR #1, PR #2')], h)
        self.assertEqual(self.kod(f, 'A'), 'kesz')

    def test_puszta_kettoskereszt_nem_pr(self):
        h = Hamis()
        f, h = self.fut([sor('A', leiras='A #1267 befejezése.', hiv='D34')], h)
        self.assertEqual(h.pr_hivasok, [])
        self.assertEqual(self.kod(f, 'A'), 'szabad')

    def test_pr_egyszer_hivodik(self):
        h = Hamis(prok={5: {'state': 'OPEN'}})
        f, h = self.fut([sor('A', hiv='PR #5'), sor('B', hiv='PR #5')], h)
        self.assertEqual(h.pr_hivasok, [5])

    def test_ag_csak_pr_nelkul(self):
        h = Hamis(prok={5: {'state': 'CLOSED'}}, agak={'claude/y': True})
        f, h = self.fut([sor('A', hiv='PR #5; ág claude/y')], h)
        self.assertEqual(h.ag_hivasok, [])

    def test_fut_nem_szabad_es_nem_kesz_a_fuggonek(self):
        h = Hamis(prok={1: {'state': 'OPEN'}})
        f, _ = self.fut([sor('A', hiv='PR #1'), sor('B', fugg='A')], h)
        self.assertEqual(self.kod(f, 'A'), 'fut')
        self.assertEqual(self.kod(f, 'B'), 'var')

    def test_offline_nem_hiv_semmit(self):
        h = Hamis(prok={1: {'state': 'OPEN'}})
        f, h = self.fut([sor('A', hiv='PR #1; ág claude/z'), sor('B', fugg='A')], h, offline=True)
        self.assertEqual((h.pr_hivasok, h.ag_hivasok, h.lista_hivasok), ([], [], []))
        self.assertEqual(self.kod(f, 'A'), 'ismeretlen')   # offline: nem lehet szabad
        self.assertEqual(self.kod(f, 'B'), 'var')
        self.assertTrue(f.figyelmeztetesek and 'offline' in f.figyelmeztetesek[0])

    def test_gh_hiba_ismeretlen_nem_szabad(self):
        f, _ = self.fut([sor('K1', hiv='PR #7'), sor('K2', fugg='K1'), sor('K3', hiv='ág claude/q')], Hamis(listak={}, agak={'claude/q': None}))
        self.assertEqual(self.kod(f, 'K1'), 'ismeretlen')
        self.assertEqual(f.allapot('K1')['szoveg'], 'ismeretlen (gh-hiba: PR #7)')
        self.assertEqual(self.kod(f, 'K2'), 'var')    # a függőjének nem kész
        self.assertEqual(self.kod(f, 'K3'), 'ismeretlen')
        self.assertTrue(any('#7' in x for x in f.figyelmeztetesek))
        szoveg, mezok = T.szabad_kimenet(f, 'local_x', MOST, None)
        self.assertEqual(mezok, [])                    # nincs start_session-mező
        # jó példa: a hivatkozás nélküli lépés szabad marad
        f2, _ = self.fut([sor('K1')])
        self.assertEqual(self.kod(f2, 'K1'), 'szabad')

    def test_ag_beolvadt_pr_listabol(self):
        h = Hamis(listak={'claude/b': lista(1267)})
        f, _ = self.fut([sor('A', hiv='ág claude/b; D40'), sor('B', fugg='A')], h)
        self.assertEqual(self.kod(f, 'A'), 'kesz')
        self.assertIn('PR #1267 MERGED', f.allapot('A')['szoveg'])
        self.assertEqual(self.kod(f, 'B'), 'szabad')

    def test_ag_beolvadt_pr_de_azota_uj_commit(self):
        # a beolvadt PR headRefOid-ja nem az ág mostani feje: az ágon újabb, be nem olvadt munka van
        h = Hamis(listak={'claude/b': lista(5, oid='regi')}, agak={'claude/b': ag_adat(utolso=FRISS, fej='uj')})
        f, _ = self.fut([sor('K1', hiv='ág claude/b')], h)
        self.assertEqual(self.kod(f, 'K1'), 'fut')
        self.assertIn('újabb, be nem olvadt commit', f.allapot('K1')['szoveg'])
        h = Hamis(listak={'claude/b': lista(5, oid='regi')}, agak={'claude/b': ag_adat(utolso=REGI, fej='uj')})
        f, _ = self.fut([sor('K1', hiv='ág claude/b')], h)
        self.assertEqual(self.kod(f, 'K1'), 'all')
        # jó példa: a fej egyezik a PR headRefOid-jával
        h = Hamis(listak={'claude/b': lista(5, oid='azonos')}, agak={'claude/b': ag_adat(utolso=FRISS, fej='azonos')})
        f, _ = self.fut([sor('K1', hiv='ág claude/b')], h)
        self.assertEqual(self.kod(f, 'K1'), 'kesz')
        # a törölt ág (a merge után) is kész
        h = Hamis(listak={'claude/b': lista(5)})
        f, _ = self.fut([sor('K1', hiv='ág claude/b')], h)
        self.assertEqual(self.kod(f, 'K1'), 'kesz')

    def test_merged_es_closed_pr(self):
        h = Hamis(prok={1: {'state': 'MERGED'}, 2: {'state': 'CLOSED'}, 3: {'state': 'CLOSED'}, 4: {'state': 'OPEN'}})
        f, _ = self.fut([sor('K1', hiv='PR #1, PR #2'), sor('K2', hiv='PR #2, PR #3'), sor('K3', hiv='PR #1, PR #4')], h)
        self.assertEqual(self.kod(f, 'K1'), 'kesz')     # MERGED + CLOSED: kész
        self.assertEqual(self.kod(f, 'K2'), 'var')      # csak CLOSED
        self.assertIn('lezárva merge nélkül', f.allapot('K2')['szoveg'])
        self.assertEqual(self.kod(f, 'K3'), 'fut')      # MERGED + OPEN: nem kész

    def test_ag_beolvadt_oskent(self):
        h = Hamis(agak={'claude/b': ag_adat(utolso=FRISS, beolvadt=True)})
        f, _ = self.fut([sor('A', hiv='ág claude/b')], h)
        self.assertEqual(self.kod(f, 'A'), 'kesz')
        self.assertIn('beolvadt', f.allapot('A')['szoveg'])

    def test_fugg_elobb_mint_fut_es_a_pr_megjegyzes(self):
        h = Hamis(prok={1267: pr_adat('OPEN', FRISS)}, agak={'claude/c': ag_adat(utolso=FRISS)})
        f, _ = self.fut([sor('X'), sor('Y'), sor('A', hiv='PR #1267', fugg='X,Y'), sor('B', hiv='ág claude/c', fugg='X')], h)
        self.assertEqual(f.allapot('A')['kod'], 'var')
        self.assertEqual(f.allapot('A')['szoveg'], 'vár (X, Y) — PR #1267 nyitott')
        self.assertEqual(f.allapot('B')['kod'], 'var')
        self.assertIn('ág claude/c', f.allapot('B')['szoveg'])

    def test_elo_kesz_a_fuggesnel_is_elobb_van(self):
        h = Hamis(prok={5: pr_adat('MERGED')})
        f, _ = self.fut([sor('X'), sor('A', hiv='PR #5', fugg='X')], h)
        self.assertEqual(f.allapot('A')['kod'], 'kesz')

    def test_fut_csak_elo_munka_24_oran_belul(self):
        h = Hamis(prok={1: pr_adat('OPEN', FRISS), 2: pr_adat('OPEN', REGI)})
        f, _ = self.fut([sor('A', hiv='PR #1'), sor('B', hiv='PR #2')], h)
        self.assertEqual((f.allapot('A')['kod'], f.allapot('B')['kod']), ('fut', 'all'))
        self.assertEqual(f.allapot('B')['szoveg'], 'áll (PR #2)')

    def test_ag_frissesege_pusholt_es_helyi(self):
        h = Hamis(agak={'claude/a': ag_adat(utolso=FRISS), 'claude/b': ag_adat(utolso=REGI),
                        'claude/c': ag_adat(utolso=FRISS, pusholt=False), 'claude/d': ag_adat(utolso=REGI, pusholt=False)})
        f, _ = self.fut([sor('A', hiv='ág claude/a'), sor('B', hiv='ág claude/b'), sor('C', hiv='ág claude/c'), sor('D', hiv='ág claude/d')], h)
        self.assertEqual([f.allapot(x)['kod'] for x in 'ABCD'], ['fut', 'all', 'fut', 'all'])
        self.assertEqual(f.allapot('B')['szoveg'], 'áll (ág claude/b)')

    def test_all_nem_szabad_es_a_fuggonek_nem_kesz(self):
        h = Hamis(prok={2: pr_adat('OPEN', REGI)})
        f, _ = self.fut([sor('B', hiv='PR #2'), sor('C', fugg='B')], h)
        szoveg, mezok = T.szabad_kimenet(f, 'local_x', MOST, None)
        self.assertEqual(mezok, [])
        self.assertIn('Álló lépések', szoveg)
        self.assertEqual(f.allapot('C')['kod'], 'var')

    def test_kor_nem_vegtelen(self):
        f, _ = self.fut([sor('A', fugg='B'), sor('B', fugg='A')])
        self.assertEqual(self.kod(f, 'A'), 'var')

    def test_regi_sor_alapbol_rejtett(self):
        f, _ = self.fut([sor('P1', szerep=''), sor('K1')])
        self.assertEqual([s['lepes'] for s in f.lathato()], ['K1'])
        self.assertEqual([s['lepes'] for s in f.lathato(mind=True)], ['P1', 'K1'])

    def test_regi_sor_kesz_a_fuggesszamitasban(self):
        f, _ = self.fut([sor('P1', szerep='', allapot='kesz', hiv='PR #1'), sor('K1', fugg='P1')])
        self.assertEqual(self.kod(f, 'K1'), 'szabad')


class AgInfoGitTeszt(unittest.TestCase):
    """Az ős-próba álpozitívja: valódi ideiglenes git-repó."""

    def git(self, g, *a):
        import subprocess
        return subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false'] + list(a),
                              cwd=g, capture_output=True, check=True).stdout.decode('utf-8').strip()

    def test_friss_ag_nem_beolvadt_pr_merge_ag_igen(self):
        g = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, g, True)
        self.git(g, 'init', '-q', '-b', 'main')
        self.git(g, 'commit', '-q', '--allow-empty', '-m', 'c1')
        self.git(g, 'branch', 'claude/friss')            # commit nélküli ág c1-en
        self.git(g, 'checkout', '-q', '-b', 'claude/kesz')
        self.git(g, 'commit', '-q', '--allow-empty', '-m', 'b1')
        self.git(g, 'checkout', '-q', 'main')
        self.git(g, 'merge', '-q', '--no-ff', 'claude/kesz', '-m', 'Merge pull request')
        self.git(g, 'commit', '-q', '--allow-empty', '-m', 'c3')   # a main továbbhaladt
        self.git(g, 'update-ref', 'refs/remotes/origin/main', 'main')
        friss = T.ag_info('claude/friss', g)
        kesz = T.ag_info('claude/kesz', g)
        self.assertIs(friss['beolvadt'], False)
        self.assertIs(kesz['beolvadt'], True)
        self.assertFalse(T.ag_info('claude/nincs', g)['van'])


class KimenetTeszt(Alap):
    MOST = __import__('datetime').datetime(2026, 12, 19, 14, 5)

    def mezok(self, sorok, lepes, hamis=None, cimzett='local_x'):
        f, _ = self.fut(sorok, hamis)
        s = f.sor_szerint[lepes]
        szerzodesek, kozos = T.szerzodesek_olvas(f.gyoker)
        return f, T.indito_mezok(f, s, T.szerepek_olvas(f.gyoker), cimzett, self.MOST, szerzodesek, kozos)

    def test_cim_modell_es_kapuk(self):
        f, m = self.mezok([sor('K1')], 'K1')
        self.assertEqual(m['title'], 'Gazda (241 K1) · indult 2026-12-19 14:05')
        self.assertIsNone(CIM.vizsgal(m['title']))
        self.assertEqual(m['model'], 'claude-opus-5-6')
        self.assertEqual((m['effort'], m['context'], m['use_worktree']), ('medium', 'fresh', False))
        szerepek, ablakok = MSZ.betolt()
        uzenet, _ = MSZ.vizsgal(m['title'], m['model'], szerepek, ablakok, m['effort'], m['context'])
        self.assertIsNone(uzenet)

    def test_effort_c5_elokeszito_high(self):
        f, m = self.mezok([sor('K1', merce='C5-előkészítő lista')], 'K1')
        self.assertEqual(m['effort'], 'high')

    def test_kodolo_sonnet(self):
        f, m = self.mezok([sor('K1', szerep='kódoló')], 'K1')
        self.assertEqual(m['model'], 'claude-sonnet-5-6')
        self.assertTrue(m['title'].startswith('Kódoló (241 K1)'))

    def test_prompt_sorrend_es_tartalom(self):
        h = Hamis(prok={9: {'state': 'MERGED'}, 3: {'state': 'OPEN'}})
        f, m = self.mezok([
            sor('K1', allapot='kesz', hiv='PR #9'),
            sor('K2', hiv='PR #3', merce='x · ütközési csoport: T'),
            sor('K3', leiras='Harmadik lépés', fugg='K1', merce='hibaokok sor; lapgen: igen · ütközési csoport: T'),
        ], 'K3', h)
        p = m['prompt'].split('\n')
        self.assertTrue(p[0].startswith('alap: a szerkesztő, 2026-12-19: „Igen, elfogadom”'))
        self.assertIn('a lépés: 241 K3 (adat/terv_lepesek.tsv).', p[0])
        self.assertTrue(p[1].startswith('Szerep: gazda, kért modell claude-opus-5-6 — '))
        self.assertTrue(p[2].startswith('Címzett: minden KÉRDÉS/ÁLLAPOT/KÉSZ ide megy: local_x.'))
        self.assertIn('új worktree a D: alatt, origin/main-ről: git worktree add -b claude/f241-k3 "D:\\Claude\\Bible-Study\\f241-k3" origin/main', p[3])
        self.assertTrue(p[4].startswith('241 K3 — Függés: main-en kell:'))
        self.assertTrue(p[5].startswith('Feladat: Harmadik lépés. Kész-mérce: '))
        self.assertIn('naplok/F241_KIADASI_TERV_2026-12-19.md, „K3” pont.', p[5])
        self.assertEqual(p[6], 'Szerződés (gazda):')
        self.assertTrue(any(x.startswith('Menet: ') for x in p[7:]))
        self.assertTrue(any(x.startswith('Az okhoz tartozó adat/hibaokok.tsv') for x in p))
        self.assertTrue(any(x.startswith('Lapgen-futás csak a VPS-en') for x in p))
        self.assertTrue(p[-1].startswith('Megállás: '))
        self.assertIn('Futó lépések most: K2.', m['background'])
        self.assertLessEqual(len(m['background'].split('\n')), 4)

    def test_meglevo_ag_a_munkafa_sorban(self):
        f, m = self.mezok([sor('K1', hiv='D40; ág claude/mar-van-ag; x')], 'K1', Hamis(agak={'claude/mar-van-ag': ag_adat(utolso=FRISS)}))
        self.assertIn('meglévő ág claude/mar-van-ag; a worktree-t a git worktree list mutatja', m['prompt'])

    def test_nem_letezo_ag_uj_worktree_alak(self):
        f, m = self.mezok([sor('K1', hiv='D40; ág claude/f241-nincs-meg; x')], 'K1', Hamis())   # az ág se távol, se helyben nincs
        p = [x for x in m['prompt'].split('\n') if x.startswith('Munkafa:')][0]
        self.assertNotIn('meglévő ág', p)
        self.assertIn('git worktree add -b claude/f241-nincs-meg "D:\\Claude\\Bible-Study\\f241-nincs-meg" origin/main', p)

    def test_fuggeskor_a_beolvadt_hookon_atmegy(self):
        h = Hamis(prok={9: {'state': 'MERGED'}, 3: {'state': 'OPEN'}})
        f, m = self.mezok([
            sor('K1', allapot='kesz', hiv='PR #9'),
            sor('K2', hiv='PR #3', merce='x · ütközési csoport: T'),
            sor('K3', fugg='K1', merce='lapgen: igen · ütközési csoport: T'),
        ], 'K3', h)
        fsor = [x for x in m['prompt'].split('\n') if 'Függés:' in x][0]
        self.assertTrue(fsor.startswith('241 K3 — Függés: main-en kell: K1 kész (PR #9)'), fsor)
        self.assertIn('lapot generál: igen;', fsor)
        self.assertIn('ütközik: T-csoport: K2 (fut, PR #3).', fsor)
        self.assertIsNone(H.vizsgal(m['prompt'], f.gyoker))

    def test_fuggeskor_semmi_atmegy_a_hookon(self):
        f, m = self.mezok([sor('K1')], 'K1')
        fsor = [x for x in m['prompt'].split('\n') if 'Függés:' in x][0]
        self.assertIn('main-en kell: semmi;', fsor)
        self.assertIn('ütközik: nem.', fsor)
        self.assertIsNone(H.vizsgal(m['prompt'], f.gyoker))

    def test_a_hook_elutasitja_a_rossz_peldat(self):
        # a teszt érzékeny: üres main-en kell, nem létező, kész és nem teljesült függésű lépés elutasítva
        f, m = self.mezok([sor('K1')], 'K1')
        alap = m['prompt']
        self.assertIsNotNone(H.vizsgal(alap.replace('main-en kell: semmi', 'main-en kell: '), f.gyoker))
        self.assertIn('nem létezik', H.vizsgal(alap.replace('241 K1 —', '241 K9 —'), f.gyoker))
        f2, _ = self.fut([sor('K1', allapot='kesz', hiv='PR #1'), sor('K2', fugg='K1'), sor('K3', fugg='K2')])
        self.assertIn('kész vagy elvetett', H.vizsgal(alap.replace('241 K1 —', '241 K1 —'), f2.gyoker))
        self.assertIn('nem teljesült: K2', H.vizsgal(alap.replace('241 K1 —', '241 K3 —'), f2.gyoker))
        jo = alap.replace('241 K1 —', '241 K3 —').replace('main-en kell: semmi', 'main-en kell: K2 kész (PR #5 MERGED)')
        self.assertIsNone(H.vizsgal(jo, f2.gyoker))
        # hivatkozás nélküli sor marad a régi szabály szerint
        self.assertIsNone(H.vizsgal(alap.replace('241 K1 — ', ''), f.gyoker))

    def test_keszenleti_inditas(self):
        h = Hamis(prok={1: {'state': 'OPEN'}})
        f, _ = self.fut([sor('K1', hiv='PR #1'), sor('K2', fugg='K1'), sor('K3', fugg='K2'), sor('K4', fugg='K1', szerep='szerkesztő')], h)
        self.assertEqual([s['lepes'] for s in f.keszenleti()], ['K2'])   # K3 két láncszem, K4 szerkesztői
        szoveg, mezok = T.szabad_kimenet(f, 'local_x', MOST, None, keszenlet=True)
        p = mezok[0]['mezok']['prompt'].split('\n')
        self.assertEqual(p[-1], 'Várj a kapitány jelére; addig csak olvasol. Jel: „ÁTVÉTEL”.')
        self.assertIn('main-en kell: K1 fut (PR #1)', mezok[0]['mezok']['prompt'])
        # a hook készenléti indításnál a függés teljesülését nem vizsgálja, a normál indítás ugyanezzel elutasított
        self.assertIsNone(H.vizsgal(mezok[0]['mezok']['prompt'], f.gyoker))
        self.assertIsNotNone(H.vizsgal(mezok[0]['mezok']['prompt'].replace(T.KESZENLET_SOR, ''), f.gyoker))
        # a szabad (nem készenléti) kimenet nem tartalmazza
        sz2, m2 = T.szabad_kimenet(f, 'local_x', MOST, None)
        self.assertEqual(m2, [])

    def test_keszenleti_nincs(self):
        f, _ = self.fut([sor('A')])
        szoveg, mezok = T.szabad_kimenet(f, 'local_x', MOST, None, keszenlet=True)
        self.assertIn('Nincs készenléti lépés.', szoveg)

    def test_szerkesztoi_es_orkesztratori_lepes_nem_kap_session_mezot(self):
        f, _ = self.fut([sor('S1', szerep='szerkesztő'), sor('O1', szerep='orkesztrátor'), sor('P1', szerep='')])
        szoveg, mezok = T.szabad_kimenet(f, 'local_x', self.MOST, 'abc1234')
        self.assertIn('A szerkesztő elé: ', szoveg)
        self.assertIn('Az orkesztrátor saját lépése: ', szoveg)
        self.assertNotIn('`title`', szoveg)
        self.assertEqual([x['lepes'] for x in mezok], ['S1', 'O1'])   # a régi (üres szerepű) sor sosem szabad
        self.assertTrue(all(x['mezok'] is None for x in mezok))

    def test_nincs_szabad_lepes(self):
        h = Hamis(prok={1: {'state': 'OPEN'}})
        f, _ = self.fut([sor('A', hiv='PR #1')], h)
        szoveg, mezok = T.szabad_kimenet(f, 'local_x', self.MOST, None)
        self.assertIn('Nincs szabad lépés.', szoveg)
        self.assertIn('Futó lépések: A.', szoveg)
        self.assertEqual(mezok, [])

    def test_allapot_kimenet_blokkok(self):
        f, _ = self.fut([sor('A', allapot='kesz', hiv='PR #1'), sor('B', sorrend='kiadas_utan', fugg='A'), sor('C', szerep='')])
        sz = T.allapot_kimenet(f, False, self.MOST, 'abc1234')
        self.assertIn('origin/main abc1234', sz.split('\n')[0])
        self.assertIn('Kiadás után', sz)
        self.assertNotIn('| C |', sz)
        self.assertIn('| C |', T.allapot_kimenet(f, True, self.MOST, None))
        self.assertIn('Összesen: ', sz)

    def test_elso_mondat_hossz(self):
        self.assertEqual(T.elso_mondat('Rövid. Másik.'), 'Rövid.')
        self.assertLessEqual(len(T.elso_mondat('x' * 200)), 120)

    def test_elso_mondat_nem_vag_sorszam_pontnal(self):
        mondat = 'Kiadás: a HAMART-001 3. és az ISTENTISZT-001 2. kiadása.'
        self.assertEqual(T.elso_mondat(mondat), mondat)
        self.assertEqual(T.elso_mondat(mondat + ' Második mondat.'), mondat)

    def test_elso_mondat_szohataron_vag(self):
        hosszu = ' '.join(['szó'] * 100)
        r = T.elso_mondat(hosszu)
        self.assertTrue(r.endswith('…'))
        self.assertLessEqual(len(r), 120)
        self.assertFalse(r[:-1].endswith('sz'))


class SzerzodesTeszt(Alap):
    GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def valodi(self):
        return T.szerzodesek_olvas(self.GYOKER), T.szerepek_olvas(self.GYOKER)

    def test_minden_tervszerephez_van_szerzodes(self):
        (szerzodesek, kozos), szerepek = self.valodi()
        self.assertIsNotNone(kozos)
        for s in T.tabla_olvas(self.GYOKER):
            if s['szerep'] and s['szerep'] != 'szerkesztő':
                self.assertIsNotNone(T.szerzodes_a_szerephez(s['szerep'], szerzodesek, szerepek), 'nincs szerződés: %s (%s)' % (s['szerep'], s['lepes']))
        self.assertNotIn('szerkesztő', szerzodesek)

    def test_valodi_szerzodes_modellje_egyezik_a_jsonnal(self):
        (szerzodesek, _), szerepek = self.valodi()
        self.assertEqual([x for x in T.szerzodes_elteresek(szerzodesek, szerepek) if 'modellje' in x], [])

    def test_modell_elteres_buktat(self):
        (szerzodesek, _), szerepek = self.valodi()
        rossz = {k: dict(v) for k, v in szerzodesek.items()}
        rossz['gazda']['modell'] = 'sonnet'
        self.assertTrue(any('gazda szerződés modellje (sonnet)' in x for x in T.szerzodes_elteresek(rossz, szerepek)))

    def test_effort_also_hatar(self):
        (szerzodesek, _), szerepek = self.valodi()
        # a json effort_min-jét magasra állítjuk (a D42 előtti állapot): a szerződés medium alatta van
        magas = [dict(x, effort_min='high') if 'orkesztrátor' in x['kulcsszavak'] else x for x in szerepek]
        self.assertTrue(any('orkesztrátor szerződés effortja (medium)' in x for x in T.szerzodes_elteresek(szerzodesek, magas)))
        s = {'kesz_merce': 'x'}
        self.assertEqual(T.effort_szamol(s, T.szerep_sor('orkesztrátor', magas), szerzodesek['orkesztrátor']), 'high')
        self.assertEqual(T.effort_szamol(s, T.szerep_sor('gazda', szerepek), szerzodesek['gazda']), 'medium')
        self.assertEqual(T.effort_szamol(s, None, szerzodesek['tervező']), 'xhigh')

    def test_effort_figyelmeztetes_csak_az_erintett_szerepre(self):
        (szerzodesek, _), szerepek = self.valodi()
        self.assertEqual(T.szerzodes_elteresek(szerzodesek, szerepek, {'gazda'}), [])

    def test_szabad_kimenet_tartalmazza_a_szerzodes_szoveget(self):
        f, _ = self.fut([sor('K1')])
        szoveg, mezok = T.szabad_kimenet(f, 'local_x', MOST, None)
        p = mezok[0]['mezok']['prompt'].split('\n')
        i = p.index('Szerződés (gazda):')
        self.assertTrue(p[i - 1].startswith('Feladat:'))
        self.assertIn('- Bemenet: a tervlépés sora', p)
        self.assertIn('- Tilos: merge, hatókörbővítés, tartalmi döntés', p)
        self.assertTrue(any(x.startswith('- Közös: modell-ellenőrzés elsőként') for x in p))
        self.assertIn('Szerződés (gazda):', szoveg)
        self.assertFalse(any(x.startswith('Megállás:') and 'tartalmi döntés' in x for x in p))
        self.assertTrue(any(x.startswith('Merge nem a tiéd') for x in p))

    def test_menet_sor_es_szerzodes_kockazat_szerint(self):
        f, _ = self.fut([sor('K1')])
        szoveg, mezok = T.szabad_kimenet(f, 'local_x', MOST, None)
        p = mezok[0]['mezok']['prompt'].split('\n')
        menet = [x for x in p if x.startswith('Menet:')][0]
        self.assertIn('ellenőrzés kockázat szerint (D44; .claude/commands/pr-kor.md 3.)', menet)
        self.assertIn('dokumentum/konfiguráció → csak CI és gépi kapuk', menet)
        self.assertNotIn('független ellenőr Opus (fuggetlen-ellenor, model: opus) a base..head diffre', menet)
        self.assertTrue(any('a kockázat szerinti ellenőrzés zárt (D44)' in x for x in p))
        (szerzodesek, _), _ = SzerzodesTeszt.valodi(self)
        fe = szerzodesek['független ellenőr']
        self.assertIn('naplok/F241_IRANYITAS.md D44; .claude/commands/pr-kor.md 3.', fe['hivatkozas'])
        self.assertIn('adat-PR: Sonnet-ellenőr', fe['bemenet'])
        self.assertEqual(fe['modell'], 'opus')

    def test_hibas_szerzodes_fejlec_figyelmeztet(self):
        g = self.gyoker([sor('K1')])
        with open(os.path.join(g, 'adat', 'szerep_szerzodesek.tsv'), 'w', encoding='utf-8') as fi:
            fi.write('szerep\tmodell\nx\ty\n')
        f = T.Futtato(g, '241', offline=True)
        f.szamol_mind()
        szoveg, mezok = T.szabad_kimenet(f, 'local_x', MOST, None)
        self.assertIn('fejléce eltér', szoveg)
        self.assertNotIn('Szerződés (gazda):', mezok[0]['mezok']['prompt'])


class CliTeszt(Alap):
    def hiv(self, *args):
        ki, hiba = io.StringIO(), io.StringIO()
        with redirect_stdout(ki), redirect_stderr(hiba):
            kod = T.main(list(args))
        return kod, ki.getvalue(), hiba.getvalue()

    def test_ismeretlen_szal_2(self):
        self.assertEqual(self.hiv('allapot', '999', '--offline')[0], 2)

    def test_hibas_argumentum_2(self):
        self.assertEqual(self.hiv('torol', '241')[0], 2)

    def test_hibas_tabla_2(self):
        g = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, g, True)
        os.makedirs(os.path.join(g, 'adat'))
        with open(os.path.join(g, 'adat', 'terv_lepesek.tsv'), 'w', encoding='utf-8') as f:
            f.write('szal\tlepes\n241\tA\n')
        self.assertEqual(self.hiv('allapot', '241', '--offline', '--gyoker', g)[0], 2)

    def test_offline_json(self):
        g = self.gyoker([sor('A'), sor('B', fugg='A')])
        kod, ki, _ = self.hiv('allapot', '241', '--offline', '--json', '--gyoker', g)
        self.assertEqual(kod, 0)
        adat = json.loads(ki)
        self.assertEqual([x['allapot'] for x in adat['lepesek']], ['szabad', 'var'])
        kod, ki, _ = self.hiv('szabad', '241', '--offline', '--json', '--cimzett', 'local_q', '--gyoker', g)
        adat = json.loads(ki)
        self.assertEqual(kod, 0)
        self.assertEqual([x['lepes'] for x in adat['szabad']], ['A'])
        self.assertIn('local_q', adat['szabad'][0]['mezok']['prompt'])

    def test_cimzett_helyorzo_figyelmeztetessel(self):
        g = self.gyoker([sor('A')])
        kod, ki, _ = self.hiv('szabad', '241', '--offline', '--gyoker', g)
        self.assertEqual(kod, 0)
        self.assertIn('<CÍMZETT>', ki)
        self.assertTrue(ki.startswith('FIGYELMEZTETÉS:'))

    def test_szal_nelkul_egy_szal_alapertek(self):
        g = self.gyoker([sor('A'), sor('B', szal='500', allapot='kesz', hiv='PR #1'), sor('P1', szal='600', szerep='')])
        kod, ki, _ = self.hiv('allapot', '--offline', '--gyoker', g)
        self.assertEqual(kod, 0)
        self.assertIn('Szál: 241', ki)

    def test_szal_nelkul_tobb_szal_felsorolas_es_2(self):
        g = self.gyoker([sor('A'), sor('B', szal='500')])
        kod, ki, hiba = self.hiv('szabad', '--offline', '--gyoker', g)
        self.assertEqual(kod, 2)
        self.assertIn('Válassz szálat: 241, 500', hiba)

    def test_szal_nelkul_nincs_nyitott_szal_0(self):
        g = self.gyoker([sor('A', allapot='kesz', hiv='PR #1'), sor('P1', szerep='')])
        kod, ki, _ = self.hiv('allapot', '--offline', '--gyoker', g)
        self.assertEqual(kod, 0)
        self.assertIn('Nincs nyitott', ki)

    def test_a_valodi_tabla_olvashato(self):
        kod, ki, _ = self.hiv('allapot', '241', '--offline')
        self.assertEqual(kod, 0)
        self.assertIn('KI3', ki)


# ---------------------------------------------------------------------------
# KU12.3: taskindító mód és brief
# ---------------------------------------------------------------------------
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TASK_FEJ = '\t'.join(T.TASK_OSZLOPOK)
CIMZETT = 'local_047eee65-f6a2-4cb8-9bcb-4957e1d02f42'   # a valódi session-azonosító hossza: a prompt-hossz próbája ezzel megy


def task_sor(task, gazda='gazda', fugg='', irhato=None, allapot='nyitott', modell_effort='sonnet/medium', szal='241',
             becsles='67k', eroforras='-'):
    irhato = 'eszkozok/%s.py' % task.replace('.', '_') if irhato is None else irhato
    return '\t'.join([szal, task, 'Egy task %s.' % task, 'Van termék.', allapot, '', gazda, modell_effort, 'Mert pontos.',
                      'python ell.py', irhato, fugg, becsles, eroforras])


class TaskAlap(Alap):
    def tgyoker(self, tasks, sorok=None, agensek=()):
        g = self.gyoker(sorok or [sor('K1')])
        with open(os.path.join(g, 'adat', 'terv_taskok.tsv'), 'w', encoding='utf-8', newline='\n') as fi:
            fi.write('# teszt\n' + TASK_FEJ + '\n' + ''.join(s + '\n' for s in tasks))
        for nev in agensek:
            os.makedirs(os.path.join(g, '.claude', 'agents'), exist_ok=True)
            with open(os.path.join(g, '.claude', 'agents', nev + '.md'), 'w', encoding='utf-8') as fi:
                fi.write('x\n')
        return g

    def inditas(self, g, offline=True, keszenlet=False, taskpr=None, taskag=None, hamis=None, taskagpr=None):
        hamis = hamis or Hamis()
        f = T.Futtato(g, '241', offline=offline, gh=hamis.gh, ag=hamis.ag, ghlista=hamis.lista, most=MOST, taskpr=taskpr, taskag=taskag,
                      taskagpr=taskagpr or (lambda a: []))
        f.szamol_mind()
        szoveg, mezok = T.szabad_kimenet(f, CIMZETT, MOST, None, keszenlet=keszenlet, taskok=True)
        return f, szoveg, mezok

    def lepes(self, mezok, nev='K1'):
        r = [x for x in mezok if x['lepes'] == nev]
        self.assertEqual(len(r), 1, [x['lepes'] for x in mezok])
        return r[0]

    def hiv(self, *args):
        ki, hiba = io.StringIO(), io.StringIO()
        with redirect_stdout(ki), redirect_stderr(hiba):
            kod = T.main(list(args))
        return kod, ki.getvalue(), hiba.getvalue()


def hook(m):
    return H.feldolgoz(json.dumps({'tool_name': H.ESZKOZ, 'tool_input': {'title': m['title'], 'prompt': m['prompt']}}).encode('utf-8'))


class ValodiTablaTeszt(unittest.TestCase):
    """Integráció: a valódi task-tábla minden nyitott sorára a taskindító promptot a hook átengedi."""

    def test_minden_nyitott_task_promptja_a_hatar_alatt_es_a_hookon_atmegy(self):
        tabla = T.task_tabla_olvas(REPO)
        lepesek = {(s['szal'], s['lepes']): s for s in T.tabla_olvas(REPO)}
        szerepek = T.szerepek_olvas(REPO)
        futtatok, legnagyobb, vizsgalt = {}, 0, 0
        for t in tabla:
            if t['allapot'] in ('kesz', 'elvetve'):
                continue
            szal, lepes = t['szal'], T._task_lepese(t['task'])
            s = lepesek.get((szal, lepes))
            if s is None or s['allapot'] in ('kesz', 'elvetve') or szal not in T.SZALAK or t['gazda'].startswith('kulso:'):
                continue
            f = futtatok.get(szal)
            if f is None:
                f = futtatok[szal] = T.Futtato(REPO, szal, offline=True, most=MOST)
                f.szamol_mind()
            sorok = [x for x in tabla if x['szal'] == szal and T._task_lepese(x['task']) == lepes]
            halmaz = {'szabad': [t['task']], 'var': {x['task']: '' for x in sorok if x['allapot'] == 'nyitott' and x is not t}}
            (gazda, csoport, lanc), = T.task_csoportok(tabla, halmaz, sorok, {})
            mind_egy_gazda = [x['task'] for x in sorok if x['allapot'] == 'nyitott' and x['gazda'] == gazda]
            alakok = [[t['task']], [x['task'] for x in sorok if x['task'] in csoport + lanc], mind_egy_gazda]
            for mind in alakok:
                for keszenlet in (False, True):
                    m = T.taskindito_mezok(f, s, gazda, mind, sorok, szerepek, CIMZETT, MOST, keszenlet)
                    vizsgalt += 1
                    legnagyobb = max(legnagyobb, len(m['prompt']))
                    self.assertLessEqual(len(m['prompt']), H.PROMPT_MAX, (t['task'], mind, len(m['prompt'])))
                    uzenet = hook(m)
                    if keszenlet or f.allapot(lepes)['kod'] == 'szabad':
                        self.assertIsNone(uzenet, (t['task'], mind, uzenet))
                    elif uzenet is not None:
                        self.assertIn('táblai függése nem teljesült', uzenet, (t['task'], mind))
                    self.assertIsNone(CIM.vizsgal(m['title']))
                    egyeb = [x['task'] for x in sorok if x['gazda'] == gazda and x['task'] not in mind] or [mind[-1]]
                    hosszu = T.taskindito_mezok(f, s, gazda, mind, sorok, szerepek, CIMZETT, MOST, keszenlet,
                                                {'csere_pont': mind[-1], 'utod': egyeb})
                    self.assertIn('Csere-pont (becslés)', hosszu['prompt'])
                    legnagyobb = max(legnagyobb, len(hosszu['prompt']))
                    self.assertLessEqual(len(hosszu['prompt']), H.PROMPT_MAX, (t['task'], mind, len(hosszu['prompt'])))
            self.assertEqual([x for x in f.figyelmeztetesek if 'promptja' in x], [])
        if vizsgalt:
            sys.stderr.write('taskindító a valódi táblán: %d prompt, a legnagyobb %d karakter\n' % (vizsgalt, legnagyobb))

    def test_a_valodi_tabla_taskok_kimenete_offline(self):
        ki = io.StringIO()
        with redirect_stdout(ki):
            self.assertEqual(T.main(['szabad', '241', '--offline', '--json', '--taskok', '--cimzett', CIMZETT]), 0)
        adat = json.loads(ki.getvalue())
        self.assertEqual([x for x in adat['figyelmeztetesek'] if 'promptja' in x], [])
        for x in adat['szabad']:
            for r in x.get('taskindito', []):
                if r['mezok']:
                    self.assertIsNone(hook(r['mezok']), (x['lepes'], r['gazda']))


class Ki16RegresszioTeszt(TaskAlap):
    """A mért eset: a `241 KI16` lépésszintű promptja a határ fölött volt (6057 karakter); a taskindító alatta marad."""

    def test_ki16_minden_task_nyitott(self):
        def adatsorok(rel):
            with open(os.path.join(REPO, 'adat', rel), encoding='utf-8') as fi:
                return [x for x in fi.read().split('\n') if x and not x.startswith('#')][1:]

        ki16 = [x.split('\t') for x in adatsorok('terv_taskok.tsv')]
        ki16 = [x for x in ki16 if x[0] == '241' and x[1].startswith('KI16.')]
        for x in ki16:
            x[4], x[5] = 'nyitott', ''
        lepesek = [x.split('\t') for x in adatsorok('terv_lepesek.tsv')]
        for x in lepesek:
            if x[1] == 'KI16':
                x[3] = 'nyitott'
            elif x[1] == 'KI15':
                x[3] = 'kesz'
        g = self.tgyoker(['\t'.join(x) for x in ki16], ['\t'.join(x) for x in lepesek if x[0] == '241' and x[1] in ('KI15', 'KI16')])
        kod, ki, hiba = self.hiv('szabad', '241', '--offline', '--json', '--cimzett', CIMZETT, '--gyoker', g)
        self.assertEqual(kod, 0, hiba)
        regi = self.lepes(json.loads(ki)['szabad'], 'KI16')
        self.assertGreater(len(regi['mezok']['prompt']), H.PROMPT_MAX)   # a regressziós minta: a régi út elutasítódna
        self.assertIsNotNone(hook(regi['mezok']))
        kod, ki, hiba = self.hiv('szabad', '241', '--offline', '--json', '--taskok', '--cimzett', CIMZETT, '--gyoker', g)
        self.assertEqual(kod, 0, hiba)
        uj = self.lepes(json.loads(ki)['szabad'], 'KI16')
        self.assertIsNone(uj['mezok'])
        self.assertTrue(uj['taskindito'])
        for r in uj['taskindito']:
            self.assertLessEqual(len(r['mezok']['prompt']), H.PROMPT_MAX, r['gazda'])
            self.assertIsNone(hook(r['mezok']), r['gazda'])


class CsoportTeszt(TaskAlap):
    def alap_taskok(self):
        return [task_sor('K1.1'), task_sor('K1.2', fugg='K1.1'), task_sor('K1.3', fugg='K1.2'), task_sor('K1.4'),
                task_sor('K1.5', gazda='kulso:minimax')]

    def test_csoport_lanc_es_kulso(self):
        g = self.tgyoker(self.alap_taskok())
        f, szoveg, mezok = self.inditas(g)
        rec = self.lepes(mezok)
        self.assertIsNone(rec['mezok'])
        gazda, kulso = rec['taskindito']
        self.assertEqual((gazda['gazda'], gazda['taskok'], gazda['lanc']), ('gazda', ['K1.1', 'K1.4'], ['K1.2', 'K1.3']))
        self.assertEqual((kulso['gazda'], kulso['taskok'], kulso['lanc'], kulso['mezok'], kulso['set_session_effort']),
                         ('kulso:minimax', ['K1.5'], [], None, None))
        m = gazda['mezok']
        self.assertEqual(sorted(m), sorted(['title', 'model', 'effort', 'context', 'use_worktree', 'prompt', 'background']))
        self.assertEqual(m['title'], 'Gazda (241 K1.1–K1.4) · indult 2026-12-19 12:00')
        self.assertEqual((m['model'], m['context'], m['use_worktree']), ('claude-opus-5-6', 'fresh', False))
        self.assertIsNone(CIM.vizsgal(m['title']))
        szerepek, ablakok = MSZ.betolt()
        self.assertIsNone(MSZ.vizsgal(m['title'], m['model'], szerepek, ablakok, m['effort'], m['context'])[0])
        self.assertEqual(m['background'], 'A 241 K1 lépés taskjai (K1.1–K1.4). Teljes brief: python eszkozok/terv_futtat.py brief '
                                          '241 K1.1,K1.2,K1.3,K1.4. Állapot: python eszkozok/terv_futtat.py allapot 241.')
        p = m['prompt'].split('\n')
        self.assertEqual(len(p), 10)
        kezdetek = ['alap: a szerkesztő, 2026-12-19: ', 'Szerep: gazda, kért modell claude-opus-5-6 — ',
                    'Címzett: minden KÉRDÉS/ÁLLAPOT/KÉSZ ide megy: %s.' % CIMZETT, 'Munkafa: taskonként új ág origin/main-ről, ',
                    '241 K1 — Függés: main-en kell: semmi; lapot generál: nem; ütközik: nem.',
                    'Feladat: python eszkozok/terv_futtat.py brief 241 K1.1,K1.2,K1.3,K1.4 — futtasd', 'Menet: ', 'Merge nem a tiéd: ',
                    'Kontextus: 300 ezer token', 'Megállás: ']
        for x, kezdet in zip(p, kezdetek):
            self.assertTrue(x.startswith(kezdet), (x, kezdet))
        self.assertIn('a lépés: 241 K1 (adat/terv_lepesek.tsv).', p[0])
        self.assertIn('claude/f241-k1-1-…, …; új worktree a D: alatt (D:\\Claude\\Bible-Study\\f241-k1-1)', p[3])
        self.assertIn('(naplok/F241_KIADASI_TERV_2026-12-19.md; D46 4.)', p[6])
        self.assertNotIn('/elteres', m['prompt'])
        self.assertIsNone(H.vizsgal(m['prompt'], g))
        self.assertIn('Taskok — párhuzamosan: K1.1, K1.4, K1.5; vár: K1.2 (K1.1), K1.3 (K1.2)', szoveg)
        self.assertIn('Külső gazda (minimax): K1.5 — sablonok/KULSO_FELADAT_SABLON.md szerint.', szoveg)
        self.assertIn('#### Gazda: K1.1–K1.4', szoveg)

    def test_lanc_nem_viszi_mas_gazda_utodjat_es_atfedot(self):
        tasks = self.alap_taskok() + [
            task_sor('K1.6', fugg='K1.5'),                                   # más (külső) gazdától függ
            task_sor('K1.7', irhato='eszkozok/K1_5.py'),                     # átfed a külső csoport taskjával
            task_sor('K1.8', irhato='eszkozok/K1_1.py'),                     # átfed a saját csoport taskjával: sorban viszi
            task_sor('K1.9', gazda='mérő', fugg='K1.1'),                     # más gazda láncszeme nem lesz
        ]
        _, _, mezok = self.inditas(self.tgyoker(tasks))
        gazda = self.lepes(mezok)['taskindito'][0]
        self.assertEqual((gazda['taskok'], gazda['lanc']), (['K1.1', 'K1.4'], ['K1.2', 'K1.3', 'K1.8']))
        self.assertIn('(241 K1.1–K1.4, K1.8)', gazda['mezok']['title'])

    def test_felirat(self):
        self.assertEqual(T.taskok_felirat(['KU12.1']), 'KU12.1')
        self.assertEqual(T.taskok_felirat(['KU12.1', 'KU12.2', 'KU12.3']), 'KU12.1–KU12.3')
        self.assertEqual(T.taskok_felirat(['KU12.1', 'KU12.4']), 'KU12.1, KU12.4')
        self.assertEqual(T.taskok_felirat(['KU12.8', 'KU14.9']), 'KU12.8, KU14.9')

    def test_claude_ala_iras_a_sajat_session_worktree(self):
        _, _, mezok = self.inditas(self.tgyoker([task_sor('K1.1', irhato='.claude/commands/x.md')]))
        p = self.lepes(mezok)['taskindito'][0]['mezok']['prompt']
        self.assertIn('claude/f241-k1-1-…; a .claude/ alá írás miatt a saját session-worktree-dben; a fő munkafában', p)

    def test_hosszu_prompt_figyelmeztet_nem_vag(self):
        hosszu = [sor('K0', allapot='kesz', hiv=', '.join('PR #%d' % n for n in range(1000, 1200))), sor('K1', fugg='K0')]
        f, szoveg, mezok = self.inditas(self.tgyoker([task_sor('K1.1')], hosszu))
        m = self.lepes(mezok)['taskindito'][0]['mezok']
        self.assertGreater(len(m['prompt']), H.PROMPT_MAX)
        self.assertIn('a(z) K1.1 promptja %d karakter, a határ %d' % (len(m['prompt']), H.PROMPT_MAX), f.figyelmeztetesek)
        self.assertIn('promptja', szoveg.split('\n')[0])

    def test_task_nelkuli_lepes_a_taskok_modban_is_lepesszintu(self):
        g = self.tgyoker([], [sor('K1'), sor('S1', szerep='szerkesztő')])
        f = T.Futtato(g, '241', offline=True, most=MOST)
        f.szamol_mind()
        self.assertEqual(T.szabad_kimenet(f, 'local_x', MOST, None, taskok=True), T.szabad_kimenet(f, 'local_x', MOST, None))

    def test_keszenlet_a_prompt_vegen(self):
        g = self.tgyoker([task_sor('K2.1')], [sor('K1', hiv='PR #1'), sor('K2', fugg='K1')])
        h = Hamis(prok={1: {'state': 'OPEN'}})
        _, szoveg, mezok = self.inditas(g, offline=False, keszenlet=True, hamis=h, taskpr=lambda: [], taskag=lambda: [])
        m = self.lepes(mezok, 'K2')['taskindito'][0]['mezok']
        self.assertEqual(m['prompt'].split('\n')[-1], T.KESZENLET_SOR)
        self.assertIsNone(H.vizsgal(m['prompt'], g))
        # szabad task nélkül (minden task a futó lépés taskjára vár) a lépésszintű készenléti indítás marad
        g = self.tgyoker([task_sor('K1.1'), task_sor('K2.1', fugg='K1.1')], [sor('K1', hiv='PR #1'), sor('K2', fugg='K1')])
        _, _, mezok = self.inditas(g, offline=False, keszenlet=True, hamis=Hamis(prok={1: {'state': 'OPEN'}}),
                                   taskpr=lambda: [], taskag=lambda: [])
        rec = self.lepes(mezok, 'K2')
        self.assertNotIn('taskindito', rec)
        self.assertTrue(rec['mezok']['prompt'].endswith(T.KESZENLET_SOR))


class EffortTeszt(TaskAlap):
    def effort(self, tasks, g=None):
        _, _, mezok = self.inditas(g or self.tgyoker(tasks))
        r = self.lepes(mezok)['taskindito'][0]
        self.assertEqual(r['set_session_effort'], r['mezok']['effort'])
        return r['mezok']['effort']

    def test_csak_a_session_modelljenek_effortja_szamit(self):
        self.assertEqual(self.effort([task_sor('K1.1', modell_effort='opus/high'), task_sor('K1.2', modell_effort='sonnet/max')]), 'high')
        self.assertEqual(self.effort([task_sor('K1.1', modell_effort='sonnet/max'), task_sor('K1.2', modell_effort='sonnet/high')]), 'medium')
        # a lánc taskja is beleszámít
        self.assertEqual(self.effort([task_sor('K1.1'), task_sor('K1.2', fugg='K1.1', modell_effort='opus/xhigh')]), 'xhigh')
        # a mérő (sonnet) gazdánál a sonnet-task effortja a session effortja
        self.assertEqual(self.effort([task_sor('K1.1', gazda='mérő', modell_effort='sonnet/high')]), 'high')

    def test_effort_min_ervenyesul(self):
        tasks = [task_sor('K1.1', modell_effort='opus/low')]
        self.assertEqual(self.effort(tasks), 'low')
        g = self.tgyoker(tasks)
        ut = os.path.join(g, 'eszkozok', 'modell_szerepek.json')
        with open(ut, encoding='utf-8') as fi:
            adat = json.load(fi)
        for x in adat['szerepek']:
            if 'gazda' in x['kulcsszavak']:
                x['effort_min'] = 'high'
        with open(ut, 'w', encoding='utf-8') as fi:
            json.dump(adat, fi, ensure_ascii=False)
        self.assertEqual(self.effort(tasks, g), 'high')

    def test_set_session_effort_sor_es_json_kulcs(self):
        g = self.tgyoker([task_sor('K1.1', modell_effort='opus/high')])
        kod, ki, _ = self.hiv('szabad', '241', '--offline', '--taskok', '--cimzett', 'local_q', '--gyoker', g)
        self.assertEqual(kod, 0)
        self.assertIn('Indítás után: mcp__ccd_session_mgmt__set_session_effort, effort: high (az új session id-jére).', ki)
        kod, ki, _ = self.hiv('szabad', '241', '--offline', '--json', '--taskok', '--cimzett', 'local_q', '--gyoker', g)
        self.assertEqual(self.lepes(json.loads(ki)['szabad'])['taskindito'][0]['set_session_effort'], 'high')


class EroforrasTeszt(TaskAlap):
    """KU12.5: kizárólagos gép-erőforrásból (`vps-lapgen`, `c-lemez`) egy task a párhuzam-halmazban."""

    def v(self, task, **kw):
        kw.setdefault('eroforras', 'vps-lapgen')
        return task_sor(task, **kw)

    def ag(self, task):
        return lambda: [{'nev': 'claude/f241-%s' % task.lower().replace('.', '-'), 'utolso': FRISS}]

    def elo_inditas(self, g, **kw):
        kw.setdefault('taskpr', lambda: [])
        kw.setdefault('taskag', lambda: [])
        return self.inditas(g, offline=False, **kw)

    def test_ket_vps_task_nem_kerul_egy_halmazba(self):
        g = self.tgyoker([self.v('K1.1'), self.v('K1.2', gazda='mérő'), task_sor('K1.3')])
        _, szoveg, mezok = self.inditas(g)
        rec = self.lepes(mezok)
        self.assertEqual(rec['taskok']['szabad'], ['K1.1', 'K1.3'])
        self.assertEqual(rec['taskok']['var'], {'K1.2': 'erőforrás vps-lapgen (K1.1)'})
        self.assertIn('vár: K1.2 (erőforrás vps-lapgen (K1.1))', szoveg)
        self.assertEqual([r['taskok'] + r['lanc'] for r in rec['taskindito']], [['K1.1', 'K1.3']])

    def test_azonos_gazda_sorban_viszi_mas_eroforras_parhuzamos(self):
        g = self.tgyoker([self.v('K1.1'), self.v('K1.2'), self.v('K1.3', eroforras='c-lemez')])
        _, _, mezok = self.inditas(g)
        rec = self.lepes(mezok)
        self.assertEqual(rec['taskok']['szabad'], ['K1.1', 'K1.3'])
        r, = rec['taskindito']
        self.assertEqual((r['taskok'], r['lanc']), (['K1.1', 'K1.3'], ['K1.2']))   # egy session: sorban, nem egyszerre

    def test_lanc_nem_viszi_mas_gazda_eroforrasat(self):
        g = self.tgyoker([self.v('K1.1', gazda='mérő'), task_sor('K1.2'), self.v('K1.3', fugg='K1.2')])
        _, _, mezok = self.inditas(g)
        rec = self.lepes(mezok)
        self.assertEqual([(r['gazda'], r['lanc']) for r in rec['taskindito']], [('mérő', []), ('gazda', [])])
        self.assertEqual(rec['taskok']['var'], {'K1.3': 'erőforrás vps-lapgen (K1.1)'})

    def test_fut_task_foglal(self):
        g = self.tgyoker([self.v('K1.1'), self.v('K1.2')])
        _, szoveg, mezok = self.elo_inditas(g, taskag=self.ag('K1.1'))
        rec = self.lepes(mezok)
        self.assertEqual(rec['taskok']['szabad'], [])
        self.assertEqual(rec['taskok']['var'], {'K1.2': 'erőforrás vps-lapgen (K1.1)'})
        self.assertEqual(rec['taskindito'], [])
        self.assertIn('vár: K1.2 (erőforrás vps-lapgen (K1.1))', szoveg)

    def test_beolvadt_task_nem_foglal(self):
        g = self.tgyoker([self.v('K1.1'), self.v('K1.2')])
        prok = lambda: [{'number': 7, 'headRefName': 'claude/f241-k1-1', 'state': 'MERGED'}]
        _, _, mezok = self.elo_inditas(g, taskpr=prok)
        rec = self.lepes(mezok)
        self.assertEqual((rec['taskok']['szabad'], rec['taskok']['var']), (['K1.2'], {}))

    def test_masik_lepes_fut_taskja_foglal(self):
        g = self.tgyoker([self.v('K1.1'), self.v('K2.1')], [sor('K1'), sor('K2', szerep='')])
        _, _, mezok = self.elo_inditas(g, taskag=self.ag('K2.1'))
        self.assertEqual(self.lepes(mezok)['taskok']['var'], {'K1.1': 'erőforrás vps-lapgen (K2.1)'})

    def test_futo_lapgen_lepes_foglal(self):
        tasks = [self.v('K1.1'), self.v('K1.2', eroforras='c-lemez')]
        lepesek = [sor('K1'), sor('K9', hiv='PR #5', merce='lapgen: igen')]
        g = self.tgyoker(tasks, lepesek)
        _, _, mezok = self.elo_inditas(g, hamis=Hamis(prok={5: pr_adat('OPEN', FRISS)}))
        rec = self.lepes(mezok)
        self.assertEqual(rec['taskok']['szabad'], ['K1.2'])
        self.assertEqual(rec['taskok']['var'], {'K1.1': 'erőforrás vps-lapgen (K9)'})
        # nem futó lapgen-lépés nem foglal; a task saját lépése sem
        for lepesek in ([sor('K1'), sor('K9', merce='lapgen: igen', szerep='')], [sor('K1', merce='lapgen: igen')]):
            _, _, mezok = self.elo_inditas(self.tgyoker(tasks, lepesek))
            self.assertEqual(self.lepes(mezok)['taskok']['szabad'], ['K1.1', 'K1.2'])

    def test_ket_lepes_egy_kimenetben(self):
        g = self.tgyoker([self.v('K1.1'), self.v('K2.1')], [sor('K1'), sor('K2')])
        for taskok in (True, False):
            f = T.Futtato(g, '241', offline=True, most=MOST)
            f.szamol_mind()
            _, mezok = T.szabad_kimenet(f, CIMZETT, MOST, None, taskok=taskok)
            self.assertEqual(self.lepes(mezok, 'K1')['taskok']['szabad'], ['K1.1'])
            self.assertEqual(self.lepes(mezok, 'K2')['taskok']['var'], {'K2.1': 'erőforrás vps-lapgen (K1.1)'})

    def test_lepesszintu_prompt_is_kimondja(self):
        g = self.tgyoker([self.v('K1.1'), self.v('K1.2')])
        kod, ki, hiba = self.hiv('szabad', '241', '--offline', '--cimzett', 'local_q', '--gyoker', g)
        self.assertEqual(kod, 0, hiba)
        self.assertIn('Taskok — párhuzamosan: K1.1; vár: K1.2 (erőforrás vps-lapgen (K1.1))', ki)
        self.assertNotIn('Task-szerződés (K1.2)', ki)

    def test_keszenlet_a_vart_fuggest_nem_tekinti_foglalonak(self):
        g = self.tgyoker([self.v('K2.1')], [sor('K1', hiv='PR #1', merce='lapgen: igen'), sor('K2', fugg='K1')])
        _, _, mezok = self.elo_inditas(g, keszenlet=True, hamis=Hamis(prok={1: {'state': 'OPEN'}}))
        rec = self.lepes(mezok, 'K2')
        self.assertEqual(rec['taskok']['szabad'], ['K2.1'])


class CserePontTeszt(TaskAlap):
    """KU12.6: mért betájolás gazdánként, kontextus-becslés, csere-pont és az utód indítása."""

    FEJLEC = ('szal', 'azonosito', 'session', 'tipus', 'szerep', 'modell', 'csucs', 'betajolas', 'osszes', 'alagens_jelentes',
              'ar_egyenertek', 'kezdet', 'veg', 'hozzarendeles')
    ALAP_MERES = (('Gazda', '119000'), ('Gazda', '121000'), ('Mérő', '120000'), ('Kapitány', '400000'))

    def meres_sor(self, szerep, betajolas, szal='241', tipus='session'):
        return '\t'.join([szal, 'K1', 'x', tipus, szerep, 'claude-opus-5-5', '1', betajolas, '1', '0', '0.1', '-', '-', 'prompt'])

    def mgyoker(self, becslesek, gazda='gazda', meres=ALAP_MERES, sorok=None, tasks=None):
        """K1.1, K1.2, …: láncba fűzött taskok a megadott becslésekkel; `meres=None`: nincs mérés-fájl."""
        tasks = tasks or [task_sor('K1.%d' % n, gazda=gazda, becsles=b, fugg='K1.%d' % (n - 1) if n > 1 else '')
                          for n, b in enumerate(becslesek, 1)]
        g = self.tgyoker(tasks, sorok)
        if meres is not None:
            os.makedirs(os.path.join(g, 'naplok', 'KU12_meres'))
            sorai = [self.meres_sor(sz, b) for sz, b in meres]
            sorai += [self.meres_sor('Gazda', '900000', szal='999'), self.meres_sor('Gazda', '900000', tipus='alagens'),
                      self.meres_sor('Gazda', '-')]   # egyik sem számít
            with open(os.path.join(g, *T.MERES_TABLA.split('/')), 'w', encoding='utf-8', newline='\n') as fi:
                fi.write('# GENERÁLT: teszt\n' + '\t'.join(self.FEJLEC) + '\n' + '\n'.join(sorai) + '\n')
        return g

    def sor_(self, prompt, kezdet):
        talalat = [x for x in prompt.split('\n') if x.startswith(kezdet)]
        self.assertEqual(len(talalat), 1, prompt)
        return talalat[0]

    def test_kuszob_alatt_nincs_csere(self):
        f, szoveg, mezok = self.inditas(self.mgyoker(['67k', '68k:K1']))
        r, = self.lepes(mezok)['taskindito']
        b = r['becsles']
        self.assertEqual((b['betajolas'], b['osszes'], b['gazdae'], b['utod'], b['csere_pont']), (120, 255, ['K1.1', 'K1.2'], [], None))
        self.assertIn('#### Gazda: K1.1–K1.2\nKontextus-becslés: betájolás 120k (mért, 2 Gazda-session, medián) + K1.1 67k + '
                      'K1.2 68k = 255k; küszöb 300k: csere-pont nincs.\n`title`:', szoveg)
        self.assertNotIn('Csere-pont', r['mezok']['prompt'])
        self.assertEqual([x for x in f.figyelmeztetesek if 'becsl' in x], [])

    def test_opus_gazda_a_folyamatban_levot_befejezi(self):
        g = self.mgyoker(['100k', '150k', '67k', '67k'])
        _, szoveg, mezok = self.inditas(g)
        r, = self.lepes(mezok)['taskindito']
        b = r['becsles']
        self.assertEqual((b['gazdae'], b['utod'], b['csere_pont'], b['osszes']), (['K1.1', 'K1.2'], ['K1.3', 'K1.4'], 'K1.2', 504))
        m = r['mezok']
        self.assertIn('(241 K1.1–K1.2)', m['title'])
        self.assertIn('brief 241 K1.1,K1.2 — ', self.sor_(m['prompt'], 'Feladat:'))
        for resz in (m['prompt'], m['background'], m['title']):
            self.assertNotIn('K1.3,', resz)
            self.assertNotIn('K1.3)', resz)
        self.assertEqual(self.sor_(m['prompt'], 'Kontextus:'),
                         'Kontextus: 300 ezer token után a folyamatban lévő taskot befejezed, utána átadó a repóba; az utódot az '
                         'indító indítja. Csere-pont (becslés): a K1.2 után; az utódé: K1.3–K1.4.')
        self.assertIn('= 504k; küszöb 300k: csere-pont a K1.2 után (370k); az utódé: K1.3, K1.4 — mezői: szabad --taskok --keszenlet.',
                      szoveg)
        self.assertEqual(len(self.lepes(mezok)['taskindito']), 1)
        self.assertIsNone(H.vizsgal(m['prompt'], g))

    def test_sonnet_gazda_azonnal_atad(self):
        _, _, mezok = self.inditas(self.mgyoker(['100k', '150k', '67k', '67k'], gazda='mérő'))
        r, = self.lepes(mezok)['taskindito']
        b = r['becsles']
        self.assertEqual((b['betajolas_forras'], b['gazdae'], b['utod']),
                         ('mért, 1 Mérő-session, medián', ['K1.1'], ['K1.2', 'K1.3', 'K1.4']))
        self.assertEqual(self.sor_(r['mezok']['prompt'], 'Kontextus:'),
                         'Kontextus: 300 ezer tokennél azonnal átadó a repóba, új taskot nem kezdesz; az utódot az indító indítja. '
                         'Csere-pont (becslés): a K1.1 után; az utódé: K1.2–K1.4.')

    def test_keszobertekek_es_elso_task(self):
        k = {'a': 180, 'b': 1}
        self.assertEqual(T.csere_pont(120, ['a', 'b'], k, 'sonnet')['utod'], ['b'])     # 300k-nál végződik: a gazdáé
        self.assertEqual(T.csere_pont(120, ['a', 'b'], k, 'opus')['utod'], ['b'])       # 300k-nál kezdődne: az utódé
        self.assertEqual(T.csere_pont(119, ['a', 'b'], k, 'opus')['utod'], [])
        nagy = T.csere_pont(120, ['a', 'b'], {'a': 261, 'b': 67}, 'sonnet')
        self.assertEqual((nagy['gazdae'], nagy['utod'], nagy['elso_atlep']), (['a'], ['b'], True))
        self.assertIn('az első task egymagában átlépi a küszöböt', T.becsles_sor(dict(nagy, betajolas_forras='x')))
        self.assertEqual([T.becsles_k(x) for x in ('67k', '261k:KI16.5', '-', '', 'sok')],
                         [(67, False), (261, False), (0, False), (0, True), (0, True)])

    def test_hibas_becsles_figyelmeztet(self):
        f, szoveg, mezok = self.inditas(self.mgyoker(['sok', '-']))
        self.assertEqual(self.lepes(mezok)['taskindito'][0]['becsles']['osszes'], 120)
        self.assertEqual([x for x in f.figyelmeztetesek if 'hibás kontextus_becsles' in x],
                         ['K1.1: hibás kontextus_becsles („sok”), 0-nak számolva'])
        self.assertIn('K1.1: hibás', szoveg.split('\n')[0])

    def test_keszenlet_szabad_lepesre_csak_az_utod(self):
        g = self.mgyoker(['100k', '150k', '67k', '67k'])
        f, szoveg, mezok = self.inditas(g, keszenlet=True)
        rec = self.lepes(mezok)
        r, = rec['taskindito']
        self.assertEqual((r['utod_e'], r['utana'], r['taskok'], r['becsles']['osszes']), (True, 'K1.2', ['K1.3', 'K1.4'], 254))
        m = r['mezok']
        self.assertEqual(m['prompt'].split('\n')[-1], T.KESZENLET_SOR)
        self.assertIn('brief 241 K1.3,K1.4 — ', m['prompt'])
        self.assertIsNone(H.vizsgal(m['prompt'], g))
        self.assertIn('#### Gazda (utód, a K1.2 után): K1.3–K1.4\nKontextus-becslés: betájolás 120k', szoveg)
        self.assertIn('set_session_effort', szoveg)
        self.assertEqual([x for x in f.figyelmeztetesek if 'utód-becslése' in x], [])

    def test_keszenlet_csere_pont_nelkul_nincs_utod(self):
        _, szoveg, mezok = self.inditas(self.mgyoker(['67k', '68k']), keszenlet=True)
        self.assertEqual(mezok, [])
        self.assertIn('Nincs készenléti lépés.', szoveg)

    def test_keszenleti_lepes_gazda_es_utod(self):
        tasks = [task_sor('K2.1', becsles='200k'), task_sor('K2.2', becsles='67k', fugg='K2.1')]
        g = self.mgyoker([], sorok=[sor('K1', hiv='PR #1'), sor('K2', fugg='K1')], tasks=tasks)
        _, _, mezok = self.inditas(g, offline=False, keszenlet=True, hamis=Hamis(prok={1: {'state': 'OPEN'}}),
                                   taskpr=lambda: [], taskag=lambda: [])
        gazda, utod = self.lepes(mezok, 'K2')['taskindito']
        self.assertEqual((gazda.get('utod_e'), gazda['becsles']['gazdae'], utod['utod_e'], utod['taskok']),
                         (None, ['K2.1'], True, ['K2.2']))
        for r in (gazda, utod):
            self.assertTrue(r['mezok']['prompt'].endswith(T.KESZENLET_SOR))
            self.assertIsNone(H.vizsgal(r['mezok']['prompt'], g))

    def test_tul_hosszu_utod_egy_figyelmeztetes_egy_utod(self):
        f, _, mezok = self.inditas(self.mgyoker(['150k'] * 5), keszenlet=True)
        r, = self.lepes(mezok)['taskindito']
        self.assertEqual(r['taskok'], ['K1.3', 'K1.4', 'K1.5'])
        self.assertEqual(len([x for x in f.figyelmeztetesek if 'utód-becslése' in x]), 1)

    def test_szerep_nelkuli_meres_a_szal_minden_sessionje(self):
        g = self.mgyoker(['67k'], meres=(('Kapitány', '100100'), ('Ellenőr', '110000')))
        _, _, mezok = self.inditas(g)
        b = self.lepes(mezok)['taskindito'][0]['becsles']
        self.assertEqual((b['betajolas'], b['betajolas_forras']), (106, 'mért, a szál minden sessionje: 2 session, medián'))

    def test_meres_nelkul_nem_szamolhato(self):
        f, szoveg, mezok = self.inditas(self.mgyoker(['200k', '200k'], meres=None))
        r, = self.lepes(mezok)['taskindito']
        self.assertEqual((r['becsles']['osszes'], r['becsles']['csere_pont'], r['becsles']['gazdae']), (None, None, ['K1.1', 'K1.2']))
        self.assertIn('Kontextus-becslés: nem számolható', szoveg)
        self.assertNotIn('Csere-pont', r['mezok']['prompt'])
        self.assertEqual(len([x for x in f.figyelmeztetesek if 'nincs mért betájolás' in x]), 1)

    def keszek(self, *kesz):
        """100k/150k/67k/67k opus terv; a `kesz` taskok `kesz` állapotúak."""
        becslesek = ['100k', '150k', '67k', '67k']
        return self.mgyoker([], tasks=[task_sor('K1.%d' % n, becsles=b, fugg='K1.%d' % (n - 1) if n > 1 else '',
                                                allapot='kesz' if 'K1.%d' % n in kesz else 'nyitott')
                                       for n, b in enumerate(becslesek, 1)])

    def beolvadtak(self, g, *taskok, keszenlet=False):
        """A `taskok` PR-ja beolvadt, a táblában még `nyitott` (a kész-jelölés előtt)."""
        prok = [{'number': 100 + i, 'state': 'MERGED', 'headRefName': 'claude/f241-%s-x' % x.lower().replace('.', '-'),
                 'headRefOid': 'f%d' % i, 'mergedAt': FRISS} for i, x in enumerate(taskok)]
        return self.inditas(g, offline=False, keszenlet=keszenlet, taskpr=lambda: prok, taskag=lambda: [])

    def test_kesz_task_nem_szamit_a_becslesbe(self):
        # KU12.8: a kész gazda-taskok nincsenek a mostani gazda becslésében (a 877k-s álösszeg oka)
        _, _, mezok = self.inditas(self.keszek('K1.1', 'K1.2'))
        r, = self.lepes(mezok)['taskindito']
        self.assertEqual(([t for t, _, _ in r['becsles']['sorok']], r['becsles']['csere_pont'], r['becsles']['osszes']),
                         (['K1.3', 'K1.4'], None, r['becsles']['betajolas'] + 134))
        # a teljes tervben (a kész taskokkal) a K1.3–K1.4 utód: a nem tiltó jelző megmarad (K2a)
        self.assertEqual(r['keszenleti_utod'], 'K1.2')

    def test_kesz_gazda_utan_keszenleti_utod_jelzes(self):
        _, szoveg, mezok = self.inditas(self.keszek('K1.1', 'K1.2'))
        r, = self.lepes(mezok)['taskindito']
        self.assertEqual((r['taskok'] + r['lanc'], r['keszenleti_utod'], r['becsles']['csere_pont']),
                         (['K1.3', 'K1.4'], 'K1.2', None))
        self.assertIn('Készenléti utód: ha a csere-pont (K1.2) utódja készenlétben fut, jel (SendMessage), ne indíts; '
                      'csak ha nincs, indítsd.\n`title`:', szoveg)
        self.assertIn('brief 241 K1.3,K1.4 — ', r['mezok']['prompt'])
        self.assertNotIn('Csere-pont', r['mezok']['prompt'])

    def test_elso_inditas_nem_keszenleti_utod(self):
        _, szoveg, mezok = self.inditas(self.keszek())
        self.assertNotIn('keszenleti_utod', self.lepes(mezok)['taskindito'][0])
        self.assertNotIn('Készenléti utód:', szoveg)

    def test_keszenlet_beolvadt_gazda_utan_egy_rekord(self):
        _, _, mezok = self.beolvadtak(self.keszek(), 'K1.1', 'K1.2', keszenlet=True)
        r, = self.lepes(mezok)['taskindito']
        self.assertEqual((r['utod_e'], r['taskok']), (True, ['K1.3', 'K1.4']))

    def futo(self, g, task, keszenlet=True):
        ag = 'claude/f241-%s-x' % task.lower().replace('.', '-')
        return self.inditas(g, offline=False, keszenlet=keszenlet, taskpr=lambda: [],
                            taskag=lambda: [{'nev': ag, 'utolso': FRISS}])

    def test_keszenlet_futo_gazda_mellett_is_kiadja_az_utodot(self):
        g = self.keszek()
        _, szoveg, mezok = self.futo(g, 'K1.1')
        r, = self.lepes(mezok)['taskindito']
        self.assertEqual((r['utod_e'], r['utana'], r['taskok']), (True, 'K1.2', ['K1.3', 'K1.4']))
        self.assertTrue(r['mezok']['prompt'].endswith(T.KESZENLET_SOR))
        self.assertIsNone(H.vizsgal(r['mezok']['prompt'], g))
        self.assertIn('#### Gazda (utód, a K1.2 után): K1.3–K1.4\n', szoveg)

    def test_futo_utod_task_nem_kerul_utod_rekordba(self):
        _, _, mezok = self.futo(self.keszek(), 'K1.3')
        r, = self.lepes(mezok)['taskindito']
        self.assertEqual(r['taskok'], ['K1.4'])

    def test_indito_mezok_kontextus_szerepenkent(self):
        for szerep, resz in (('gazda', 'a folyamatban lévő tervlépést befejezed'), ('mérő', 'azonnal átadó a repóba, új lépést nem kezdesz')):
            f, _ = self.fut([sor('K1', szerep=szerep)], offline=True)
            _, mezok = T.szabad_kimenet(f, CIMZETT, MOST, None)
            self.assertIn(resz, self.sor_(mezok[0]['mezok']['prompt'], 'Kontextus:'), szerep)

    def test_a_valodi_tabla_becslese(self):
        ki = io.StringIO()
        with redirect_stdout(ki):
            self.assertEqual(T.main(['szabad', '241', '--offline', '--json', '--taskok', '--cimzett', CIMZETT]), 0)
        for x in json.loads(ki.getvalue())['szabad']:
            for r in x.get('taskindito', []):
                if not r['mezok']:
                    continue
                b = r['becsles']
                self.assertEqual(b['osszes'], b['betajolas'] + sum(k for _, k, _ in b['sorok']))
                self.assertLessEqual(set(r['taskok'] + r['lanc']), set(b['gazdae'] + b['utod']))   # a terv-csoport a bővebb
                self.assertLessEqual(len(r['mezok']['prompt']), H.PROMPT_MAX)
                if x['lepes'] == 'KU12':
                    sys.stderr.write('\n' + T.becsles_sor(b) + '\n')


class CimzettTeszt(TaskAlap):
    def futtat(self, env, *extra):
        g = self.tgyoker([task_sor('K1.1')])
        with mock.patch.dict(os.environ):
            os.environ.pop('CLAUDE_CODE_HOST_SESSION_ID', None)
            os.environ.update(env)
            kod, ki, hiba = self.hiv('szabad', '241', '--offline', '--gyoker', g, *extra)
        self.assertEqual(kod, 0, hiba)
        return ki

    def test_kornyezetbol(self):
        ki = self.futtat({'CLAUDE_CODE_HOST_SESSION_ID': 'local_teszt'}, '--taskok')
        self.assertIn('Címzett: minden KÉRDÉS/ÁLLAPOT/KÉSZ ide megy: local_teszt.', ki)
        self.assertNotIn('<CÍMZETT>', ki)

    def test_a_kapcsolo_erosebb_a_kornyezetnel(self):
        ki = self.futtat({'CLAUDE_CODE_HOST_SESSION_ID': 'local_teszt'}, '--taskok', '--cimzett', 'local_k')
        self.assertIn('ide megy: local_k.', ki)
        self.assertNotIn('local_teszt', ki)

    def test_kornyezet_nelkul_helyorzo_figyelmeztetessel(self):
        ki = self.futtat({}, '--taskok')
        self.assertIn('Címzett: minden KÉRDÉS/ÁLLAPOT/KÉSZ ide megy: <CÍMZETT>.', ki)
        self.assertTrue(ki.startswith('FIGYELMEZTETÉS:'))
        self.assertIn('nincs --cimzett', ki.split('\n')[0])

    def test_a_regi_ut_nem_olvassa_a_kornyezetet(self):
        ki = self.futtat({'CLAUDE_CODE_HOST_SESSION_ID': 'local_teszt'})
        self.assertIn('<CÍMZETT>', ki)
        self.assertNotIn('local_teszt', ki)


class EloTaskTeszt(TaskAlap):
    def pr(self, szam, ag, allapot):
        return {'number': szam, 'state': allapot, 'headRefName': ag, 'mergedAt': None}

    def test_fut_beolvadt_ag_es_fuggo(self):
        tasks = [task_sor('K1.1'), task_sor('K1.2'), task_sor('K1.3', fugg='K1.2'), task_sor('K1.4'), task_sor('K1.5'),
                 task_sor('K1.6'), task_sor('K1.7'), task_sor('K1.10')]
        hivasok = []

        def taskpr():
            hivasok.append('pr')
            return [self.pr(5, 'claude/f241-k1-1-kesz-pr', 'OPEN'), self.pr(7, 'claude/f241-k1-2', 'MERGED'),
                    self.pr(8, 'claude/f241-k1-7-x', 'CLOSED')]

        def taskag():
            hivasok.append('ag')
            return [{'nev': 'claude/f241-k1-4-munka', 'utolso': FRISS}, {'nev': 'claude/f241-k1-5-regi', 'utolso': REGI},
                    {'nev': 'claude/f241-k1-10-x', 'utolso': FRISS}, {'nev': 'claude/f241-k1-7-x', 'utolso': REGI},
                    {'nev': 'claude/f241-k1-6x', 'utolso': FRISS}]

        _, szoveg, mezok = self.inditas(self.tgyoker(tasks), offline=False, taskpr=taskpr, taskag=taskag)
        kep = self.lepes(mezok)['taskok']
        self.assertEqual(kep['fut'], {'K1.1': 'PR #5', 'K1.4': 'ág, PR nélkül', 'K1.10': 'ág, PR nélkül'})
        self.assertEqual(kep['beolvadt'], {'K1.2': 'PR #7; kesz --pr 7'})
        self.assertEqual(kep['szabad'], ['K1.5', 'K1.6', 'K1.7'])   # régi ág, nem illő ágnév, lezárt PR: a táblai állapot
        self.assertEqual(kep['var'], {'K1.3': 'K1.2'})               # a beolvadt, nem `kesz` task függője vár
        r, = self.lepes(mezok)['taskindito']
        self.assertEqual((r['taskok'], r['lanc']), (['K1.5', 'K1.6', 'K1.7'], []))
        self.assertIn('fut: K1.1 (PR #5), K1.4 (ág, PR nélkül), K1.10 (ág, PR nélkül); beolvadt: K1.2 (PR #7; kesz --pr 7)', szoveg)
        self.assertEqual(hivasok.count('pr'), 1)
        self.assertEqual(hivasok.count('ag'), 1)

    def test_minden_task_fut(self):
        _, szoveg, mezok = self.inditas(self.tgyoker([task_sor('K1.1')]), offline=False,
                                        taskpr=lambda: [self.pr(5, 'claude/f241-k1-1', 'OPEN')], taskag=lambda: [])
        rec = self.lepes(mezok)
        self.assertEqual((rec['mezok'], rec['taskindito']), (None, []))
        self.assertIn('Nincs indítandó task a lépésben.', szoveg)

    def test_gh_es_git_hiba_figyelmeztet(self):
        f, szoveg, mezok = self.inditas(self.tgyoker([task_sor('K1.1')]), offline=False, taskpr=lambda: None, taskag=lambda: None)
        fej = szoveg.split('\n')[0]
        self.assertIn('a gh pr list hibázott', fej)
        self.assertIn('a git for-each-ref hibázott', fej)
        rec = self.lepes(mezok)
        self.assertEqual((rec['taskok']['szabad'], rec['taskok']['ismeretlen'], rec['taskindito']), ([], {'K1.1': 'gh/git-hiba'}, []))

    def test_gh_hiba_ismeretlen_nem_szabad(self):
        tasks = [task_sor('K1.1'), task_sor('K1.2', fugg='K1.1')]
        for taskpr, taskag, ok, figy in ((lambda: None, lambda: [], 'gh-hiba', 'a gh pr list hibázott'),
                                         (lambda: [], lambda: None, 'git-hiba', 'a git for-each-ref hibázott')):
            _, szoveg, mezok = self.inditas(self.tgyoker(tasks), offline=False, taskpr=taskpr, taskag=taskag)
            rec = self.lepes(mezok)
            self.assertEqual((rec['taskok']['szabad'], rec['taskok']['var'], rec['taskindito']), ([], {}, []), ok)
            self.assertEqual(rec['taskok']['ismeretlen'], {'K1.1': ok, 'K1.2': ok})
            self.assertEqual(szoveg.split('\n')[0].count(figy), 1)
            self.assertIn('párhuzamosan: —; vár: —; ismeretlen: K1.1 (%s), K1.2 (%s)' % (ok, ok), szoveg)
            self.assertNotIn('`prompt`', szoveg)

    def test_keszenletben_ismeretlen_task_nem_indit(self):
        g = self.tgyoker([task_sor('K2.1')], [sor('K1', hiv='PR #1'), sor('K2', fugg='K1')])
        _, _, mezok = self.inditas(g, offline=False, keszenlet=True, hamis=Hamis(prok={1: {'state': 'OPEN'}}),
                                   taskpr=lambda: None, taskag=lambda: [])
        rec = self.lepes(mezok, 'K2')
        self.assertEqual((rec['mezok'], rec['taskindito']), (None, []))

    def test_listabol_kimaradt_pr_agankent_potolva(self):
        tasks = [task_sor('K1.1'), task_sor('K1.2'), task_sor('K1.3'), task_sor('K1.4')]
        agak = [{'nev': 'claude/f241-k1-%d' % n, 'utolso': REGI} for n in (1, 2, 3)] * 2   # távoli és helyi ref
        hivasok = []

        def taskagpr(nev):
            hivasok.append(nev)
            n = int(nev[-1])
            return None if n == 3 else [self.pr(n, nev, 'MERGED' if n == 1 else 'OPEN')]

        _, szoveg, mezok = self.inditas(self.tgyoker(tasks), offline=False, taskpr=lambda: [], taskag=lambda: agak, taskagpr=taskagpr)
        kep = self.lepes(mezok)['taskok']
        self.assertEqual(kep['beolvadt'], {'K1.1': 'PR #1; kesz --pr 1'})
        self.assertEqual(kep['fut'], {'K1.2': 'PR #2'})
        self.assertEqual(kep['ismeretlen'], {'K1.3': 'gh-hiba: ág claude/f241-k1-3'})
        self.assertEqual(kep['szabad'], ['K1.4'])
        self.assertEqual(sorted(hivasok), ['claude/f241-k1-%d' % n for n in (1, 2, 3)])
        self.assertIn('a gh pr list hibázott az ágnál (claude/f241-k1-3)', szoveg.split('\n')[0])

    def test_lanctag_nem_fedhet_mas_csoportot(self):
        tasks = [task_sor('K1.1'), task_sor('K1.2', fugg='K1.1', irhato='eszkozok/K1_3.py'), task_sor('K1.3', gazda='kulso:x'),
                 task_sor('K1.4', fugg='K1.2')]
        _, szoveg, mezok = self.inditas(self.tgyoker(tasks))
        rec = self.lepes(mezok)
        self.assertEqual((rec['taskindito'][0]['taskok'], rec['taskindito'][0]['lanc']), (['K1.1'], []))
        self.assertEqual(rec['taskok']['var'], {'K1.2': 'átfedés: K1.3', 'K1.4': 'K1.2'})
        self.assertIn('K1.2 (átfedés: K1.3)', szoveg)

    def test_ket_csoport_lanca_nem_fedheti_egymast(self):
        tasks = [task_sor('K1.1'), task_sor('K1.2', gazda='mérő'),
                 task_sor('K1.3', fugg='K1.1', irhato='eszkozok/kozos.py'),
                 task_sor('K1.4', gazda='mérő', fugg='K1.2', irhato='eszkozok/kozos.py')]
        _, _, mezok = self.inditas(self.tgyoker(tasks))
        rec = self.lepes(mezok)
        self.assertEqual([r['lanc'] for r in rec['taskindito']], [['K1.3'], []])
        self.assertEqual(rec['taskok']['var']['K1.4'], 'átfedés: K1.3')

    def test_futo_task_utja_foglalt(self):
        # a futó task a táblában a szabad előtt és után; a lánctag sem fedheti
        tasks = [task_sor('K1.1', irhato='eszkozok/kozos.py'), task_sor('K1.2', irhato='eszkozok/kozos.py'),
                 task_sor('K1.3', fugg='K1.5', irhato='eszkozok/kozos.py'), task_sor('K1.4', irhato='eszkozok/kozos.py'),
                 task_sor('K1.5')]
        _, szoveg, mezok = self.inditas(self.tgyoker(tasks), offline=False, taskpr=lambda: [],
                                        taskag=lambda: [{'nev': 'claude/f241-k1-2', 'utolso': FRISS}])
        rec = self.lepes(mezok)
        self.assertEqual(rec['taskok']['szabad'], ['K1.5'])
        self.assertEqual(rec['taskok']['var'], {'K1.1': 'átfedés: K1.2 (fut)', 'K1.3': 'átfedés: K1.2 (fut)',
                                                'K1.4': 'átfedés: K1.2 (fut)'})
        r, = rec['taskindito']
        self.assertEqual((r['taskok'], r['lanc']), (['K1.5'], []))
        self.assertIn('K1.4 (átfedés: K1.2 (fut))', szoveg)

    def test_offline_nem_hiv(self):
        def hiba():
            raise AssertionError('offline módban nincs élő lekérdezés')

        _, _, mezok = self.inditas(self.tgyoker([task_sor('K1.1')]), offline=True, taskpr=hiba, taskag=hiba)
        self.assertEqual(self.lepes(mezok)['taskok']['szabad'], ['K1.1'])

    def test_gh_lista_feldolgozasa(self):
        with mock.patch.object(T, '_futtat', return_value=(0, '[{"number": 3, "state": "OPEN", "headRefName": "claude/x"}]')) as fu:
            self.assertEqual(T.gh_task_prok(REPO), [{'number': 3, 'state': 'OPEN', 'headRefName': 'claude/x'}])
        self.assertEqual(fu.call_args[0][0][:3], ['gh', 'pr', 'list'])
        for rossz in ((1, ''), (0, 'nem json'), None):
            with mock.patch.object(T, '_futtat', return_value=rossz):
                self.assertIsNone(T.gh_task_prok(REPO))


class AgListaGitTeszt(unittest.TestCase):
    git = AgInfoGitTeszt.git

    def test_tavoli_es_helyi_ag_idovel(self):
        g = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, g, True)
        self.git(g, 'init', '-q', '-b', 'main')
        self.git(g, 'commit', '-q', '--allow-empty', '-m', 'c1')
        self.git(g, 'branch', 'claude/f241-k1-1-helyi')
        self.git(g, 'update-ref', 'refs/remotes/origin/claude/f241-k1-2-tavoli', 'main')
        lista_ = T.ag_lista_mind(g)
        nevek = {a['nev'] for a in lista_}
        self.assertLessEqual({'main', 'claude/f241-k1-1-helyi', 'claude/f241-k1-2-tavoli'}, nevek)
        self.assertTrue(all(isinstance(a['utolso'], datetime.datetime) and a['utolso'].tzinfo for a in lista_))


class BriefTeszt(TaskAlap):
    def tasks(self):
        return [task_sor('K1.1', modell_effort='sonnet/high'), task_sor('K1.2', fugg='K1.1', modell_effort='opus/medium'),
                task_sor('K1.3', gazda='kulso:minimax'), task_sor('K2.1')]

    def brief(self, g, *extra):
        kod, ki, hiba = self.hiv('brief', '241', *extra, '--gyoker', g)
        self.assertEqual(kod, 0, hiba)
        return ki

    def test_szoveg(self):
        g = self.tgyoker(self.tasks(), [sor('K1'), sor('K2', fugg='K1')], agensek=('kodolo-sonnet',))
        ki = self.brief(g, 'K1.2,K1.1,K1.3')
        p = ki.rstrip('\n').split('\n')
        self.assertEqual(p[0], '# Brief: 241 K1.1–K1.3 (a táblából; adat/terv_taskok.tsv, adat/terv_lepesek.tsv)')
        self.assertIn('K1: Egy lépés. Második mondat. · Kész-mérce: mérce · Terv: naplok/F241_KIADASI_TERV_2026-12-19.md', p)
        self.assertEqual(p.count('Szerződés (gazda):'), 1)
        self.assertLess(p.index('Task-szerződés (K1.1)'), p.index('Task-szerződés (K1.2)'))   # a tábla sorrendjében
        blokk = ki.split('Task-szerződés (K1.1)', 1)[1].split('Task-szerződés (', 1)[0]
        for sor_ in ('Termék: Van termék.', 'Modell/effort: sonnet/high', 'Indok: Mert pontos.', 'Ellenőrző: python ell.py',
                     'Írható: eszkozok/K1_1.py', 'Függ: semmi', 'Leírás: Egy task K1.1.',
                     'Kész: python eszkozok/terv_futtat.py kesz 241 K1.1 --pr N'):
            self.assertIn(sor_ + '\n', blokk)
        self.assertIn('Alágens: kodolo-sonnet (Agent, subagent_type: kodolo-sonnet, model: sonnet, effort: high); a teljes jelentés '
                      'fájlba (a közös jegyzetmappába, K1.1_jelentes.md), a gazdához legfeljebb 5 sor.', blokk)
        self.assertIn('A gazda maga végzi.', ki.split('Task-szerződés (K1.2)', 1)[1].split('Task-szerződés (', 1)[0])
        self.assertIn('Külső gazda (minimax) végzi.', ki)

    def test_json_es_tobb_lepes(self):
        g = self.tgyoker(self.tasks(), [sor('K1'), sor('K2', fugg='K1')], agensek=('kodolo-sonnet',))
        adat = json.loads(self.brief(g, 'K1.1,K2.1', '--json'))
        self.assertEqual((adat['szal'], adat['lepes']['lepes'], [x['lepes'] for x in adat['lepesek']]), ('241', 'K1', ['K1', 'K2']))
        self.assertEqual(sorted(adat['szerzodes']), ['gazda'])
        self.assertIn('merge', adat['szerzodes']['gazda']['tilos'])
        egy, ketto = adat['taskok']
        self.assertEqual((egy['task'], egy['irhato'], egy['kesz_parancs']),
                         ('K1.1', 'eszkozok/K1_1.py', 'python eszkozok/terv_futtat.py kesz 241 K1.1 --pr N'))
        self.assertEqual((egy['alagens']['model'], egy['alagens']['effort'], egy['alagens']['subagent_type']), ('sonnet', 'high', 'kodolo-sonnet'))
        self.assertEqual(ketto['task'], 'K2.1')

    def test_alagens_visszaesik(self):
        for agensek, vart in ((('vegrehajto-sonnet',), 'vegrehajto-sonnet'), ((), 'general-purpose')):
            g = self.tgyoker(self.tasks(), [sor('K1'), sor('K2', fugg='K1')], agensek=agensek)
            self.assertIn('Alágens: %s (Agent, subagent_type: %s, model: sonnet' % (vart, vart), self.brief(g, 'K1.1'))

    def test_hibas_hivas_2(self):
        g = self.tgyoker(self.tasks())
        kod, ki, hiba = self.hiv('brief', '241', 'K1.1,K9.9', '--gyoker', g)
        self.assertEqual((kod, ki), (2, ''))
        self.assertIn('Ismeretlen task: 241 K9.9', hiba)
        self.assertEqual(self.hiv('brief', '241', '--gyoker', g)[0], 2)
        self.assertEqual(self.hiv('brief', '999', 'K1.1', '--gyoker', g)[0], 2)
        self.assertEqual(self.hiv('brief', '241', 'K2.1', '--gyoker', g)[0], 2)   # a K2 lépés nincs a tervtáblában
        self.assertEqual(self.hiv('allapot', '241', '--taskok', '--gyoker', g)[0], 2)

    def test_nem_hiv_elo_lekerdezest(self):
        g = self.tgyoker(self.tasks())
        with mock.patch.object(T, '_futtat', side_effect=AssertionError('a brief nem hív gh-t és git-et')):
            self.brief(g, 'K1.1')

    def test_a_valodi_tabla(self):
        kod, ki, hiba = self.hiv('brief', '241', 'KU12.3')
        self.assertEqual(kod, 0, hiba)
        self.assertIn('Task-szerződés (KU12.3)', ki)
        self.assertIn('Alágens: kodolo-sonnet (Agent, subagent_type: kodolo-sonnet, model: sonnet, effort: high)', ki)


class AlapSorTeszt(Alap):
    """Az `alap:` sor a lépés saját szerkesztői mondatából (a kapitány kérése, 2026-12-22; a KU12 9.4 lelete)."""

    IRANYITAS = ('# x\n\n### D7 — valami (a szerkesztő, 2026-12-01)\n- **Döntés** (a szerkesztő, szó szerint: „Rövid mondat.”): x\n'
                 '### D8 — hosszú (a szerkesztő, 2026-12-02)\n- **Előzmény:** nincs idézet\n- **Döntés** (szó szerint: „%s”)\n'
                 '### D9 — idézet nélkül (a szerkesztő, 2026-12-03)\n- semmi\n' % ('Első mondat itt áll. ' + 'Hosszú szöveg ' * 20))

    def f(self, hiv):
        g = self.gyoker([sor('K1', hiv=hiv)])
        os.makedirs(os.path.join(g, 'naplok'), exist_ok=True)
        with open(os.path.join(g, 'naplok', 'F241_IRANYITAS.md'), 'w', encoding='utf-8') as fi:
            fi.write(self.IRANYITAS)
        f = T.Futtato(g, '241', offline=True, most=MOST)
        return f, f.sor_szerint['K1']

    def test_hivatkozas_idezete_elobb(self):
        f, s = self.f('D7; a szerkesztő, 2026-12-22: „Igen, így legyen”')
        self.assertEqual(T.alap_szoveg(f, s), 'a szerkesztő, 2026-12-22: „Igen, így legyen”')

    def test_d_tetel_szo_szerinti_mondata(self):
        f, s = self.f('D7; naplok/X_TERV.md')
        self.assertEqual(T.alap_szoveg(f, s), 'a szerkesztő, 2026-12-01: „Rövid mondat.” (naplok/F241_IRANYITAS.md D7)')

    def test_hosszu_idezet_mondathataron_vagva(self):
        f, s = self.f('D8')
        a = T.alap_szoveg(f, s)
        self.assertTrue(a.startswith('a szerkesztő, 2026-12-02: „Első mondat itt áll. …”'), a)

    def test_tartalek_a_szal_mondata(self):
        for hiv in ('', 'DT1046', 'D9', 'D99', 'F241-D53'):
            f, s = self.f(hiv)
            self.assertEqual(T.alap_szoveg(f, s), T.SZALAK['241']['idezet'], hiv)

    def test_a_prompt_alap_sora(self):
        f, s = self.f('D7')
        f.szamol_mind()
        _, mezok = T.szabad_kimenet(f, CIMZETT, MOST, None)
        self.assertTrue(mezok[0]['mezok']['prompt'].startswith('alap: a szerkesztő, 2026-12-01: „Rövid mondat.”'))


class InditasiAdatTeszt(TaskAlap):
    """adat/terv_inditas.tsv: a hibátlan sor nélküli task nem indítható; az `indulhat` parancs."""

    FEJ = 'szal\ttask\tbemenet\tlepesek\thely_gb\tkeret_szazalek\tmegallas'

    def sorom(self, task, bemenet='x @ 0a1b2c3', hely='2', keret='10', szal='241'):
        return '\t'.join([szal, task, bemenet, '1. Táblát olvas. 2. Jelentést ír.', hely, keret, 'Eltérésnél szól.'])

    def gy(self, inditas=None, tasks=('K1.1', 'K1.2')):
        g = self.tgyoker([task_sor(t) for t in tasks])
        if inditas is not None:
            with open(os.path.join(g, 'adat', 'terv_inditas.tsv'), 'w', encoding='utf-8', newline='\n') as fi:
                fi.write('# teszt\n' + self.FEJ + '\n' + ''.join(s + '\n' for s in inditas))
        return g

    def test_nincs_sor_es_hibas_sor_nem_indul(self):
        g = self.gy([self.sorom('K1.1'), self.sorom('K1.2', bemenet='x')], tasks=('K1.1', 'K1.2', 'K1.3'))
        _, szoveg, mezok = self.inditas(g)
        self.assertIn('nem indítható: K1.2 (hiányos indítási adat: bemenet)', szoveg)
        self.assertIn('nem indítható: K1.3 (hiányos indítási adat: nincs sor)', szoveg)
        r = self.lepes(mezok)
        self.assertEqual(r['taskok']['szabad'], ['K1.1'])
        self.assertEqual([x['taskok'] + x['lanc'] for x in r['taskindito']], [['K1.1']])
        self.assertEqual(sorted(r['taskok']['tiltott']), ['K1.2', 'K1.3'])

    def test_lanc_es_utod_sem_viszi(self):
        g = self.tgyoker([task_sor('K1.1'), task_sor('K1.2', fugg='K1.1')])
        with open(os.path.join(g, 'adat', 'terv_inditas.tsv'), 'w', encoding='utf-8', newline='\n') as fi:
            fi.write(self.FEJ + '\n' + self.sorom('K1.1') + '\n')
        _, szoveg, mezok = self.inditas(g)
        self.assertEqual([x['taskok'] + x['lanc'] for x in self.lepes(mezok)['taskindito']], [['K1.1']])
        self.assertIn('nem indítható: K1.2', szoveg)

    def test_minden_task_tiltott_nincs_indito_mezo(self):
        g = self.gy([self.sorom('K1.9')])
        for extra in ([], ['--taskok']):
            kod, ki, hiba = self.hiv('szabad', '241', '--offline', '--json', '--cimzett', CIMZETT, '--gyoker', g, *extra)
            self.assertEqual(kod, 0, hiba)
            r = self.lepes(json.loads(ki)['szabad'])
            self.assertIsNone(r['mezok'])
            self.assertFalse(r.get('taskindito'))
        kod, ki, _ = self.hiv('szabad', '241', '--offline', '--cimzett', CIMZETT, '--gyoker', g)
        self.assertNotIn('`prompt`', ki)
        self.assertIn('nem indítható: K1.1 (hiányos indítási adat: nincs sor)', ki)

    def test_brief_es_szerzodes(self):
        g = self.gy([self.sorom('K1.1')])
        kod, ki, _ = self.hiv('brief', '241', 'K1.2', '--gyoker', g)
        self.assertEqual((kod, ki.strip()), (1, 'nem indítható: K1.2 (hiányos indítási adat: nincs sor)'))
        kod, ki, hiba = self.hiv('brief', '241', 'K1.1', '--gyoker', g)
        self.assertEqual(kod, 0, hiba)
        for blokk in (ki, self.hiv('szabad', '241', '--offline', '--cimzett', CIMZETT, '--gyoker', g)[1]):
            self.assertIn('\nBemenet: x @ 0a1b2c3\nLépések:\n1. Táblát olvas.\n2. Jelentést ír.\nKész: Van termék.\nHely: 2 GB\n'
                          'Keret: 10% (heti)\nMegállás: Eltérésnél szól.\n', blokk)

    def test_hibas_fejlec_megall(self):
        g = self.gy([])
        with open(os.path.join(g, 'adat', 'terv_inditas.tsv'), 'w', encoding='utf-8') as fi:
            fi.write('szal\ttask\n')
        self.assertEqual(self.hiv('szabad', '241', '--offline', '--gyoker', g)[0], 2)
        self.assertEqual(self.hiv('brief', '241', 'K1.1', '--gyoker', g)[0], 2)

    def test_mas_szal_valtozatlan(self):
        def kimenetek(g):
            ki = []
            for args in (['szabad', '241', '--offline', '--cimzett', CIMZETT], ['szabad', '241', '--offline', '--taskok', '--cimzett', CIMZETT],
                         ['brief', '241', 'K1.1,K1.2']):
                kod, szoveg, hiba = self.hiv(*args, '--gyoker', g)
                self.assertEqual(kod, 0, hiba)
                ki.append(re.sub(r'\d{4}-\d{2}-\d{2} \d{2}:\d{2}', 'IDO', szoveg))
            return ki
        self.assertEqual(kimenetek(self.gy()), kimenetek(self.gy([self.sorom('K1.1', szal='7')])))

    def test_indulhat(self):
        g = self.gy([self.sorom('K1.1')])

        def hiv(task, keret, gb):
            kod, ki, _ = self.hiv('indulhat', '241', task, '--keret', keret, '--szabad-gb', gb, '--gyoker', g)
            return kod, ki.strip().split('\n')

        self.assertEqual(hiv('K1.1', '88', '6')[0], 0)   # a határ: 2 + 4 GB, 88 + 10 = 98
        kod, ki = hiv('K1.2', '1', '100')
        self.assertEqual((kod, ki), (1, ['nem indítható: K1.2 (hiányos indítási adat: nincs sor)']))
        kod, ki = hiv('K1.1', '1', '5.9')
        self.assertTrue(kod == 1 and len(ki) == 1 and 'kevés a hely' in ki[0], ki)
        kod, ki = hiv('K1.1', '89', '100')
        self.assertTrue(kod == 1 and len(ki) == 1 and 'kevés a keret' in ki[0], ki)
        kod, ki = hiv('K1.1', '99', '0')
        self.assertEqual((kod, len(ki)), (1, 2))
        self.assertEqual(self.hiv('indulhat', '241', 'K1.1', '--gyoker', g)[0], 2)   # --keret nélkül
        kod, ki, hiba = self.hiv('indulhat', '241', 'K1.1', '--keret', '0', '--ut', g, '--gyoker', g)   # valódi mérés
        self.assertIn(kod, (0, 1), hiba)

    def test_indulhat_nem_nyitott_vagy_nem_letezo(self):
        g = self.tgyoker([task_sor('K1.1').replace('\tnyitott\t', '\tkesz\t')])
        with open(os.path.join(g, 'adat', 'terv_inditas.tsv'), 'w', encoding='utf-8', newline='\n') as fi:
            fi.write(self.FEJ + '\n' + self.sorom('K1.1') + '\n')
        for task, ok in (('K1.1', 'nem `nyitott` (kesz)'), ('K9.9', 'nincs ilyen task')):
            kod, ki, _ = self.hiv('indulhat', '241', task, '--keret', '1', '--szabad-gb', '99', '--gyoker', g)
            self.assertEqual(kod, 1, ki)
            self.assertIn(ok, ki)

    def test_elo_tiltott_task_a_becslesben(self):
        class F:
            tilalmak = {'K1.1': 'nincs sor', 'K1.2': 'nincs sor'}
        sorok = [{'task': t, 'gazda': 'g', 'allapot': 'nyitott'} for t in ('K1.1', 'K1.2', 'K1.3')]
        with mock.patch.object(T, 'gazda_becsles', side_effect=lambda f, g, taskok, *a: taskok):
            self.assertEqual(T.terv_csere_pont(F(), {}, 'g', sorok, []), ['K1.3'])
            self.assertEqual(T.terv_csere_pont(F(), {}, 'g', sorok, [], elo={'K1.2': {'kod': 'fut'}}), ['K1.2', 'K1.3'])


class EredmenyTeszt(unittest.TestCase):
    """`eredmeny <mappa>`: a task termékének mérése."""

    FEJ = 'tetel\tallapot\tok\tcommit'

    @classmethod
    def setUpClass(cls):
        cls.repo = tempfile.mkdtemp()
        cls.addClassCleanup(shutil.rmtree, cls.repo, True)

        def git(*a):
            return subprocess.check_output(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false']
                                           + list(a), cwd=cls.repo, stderr=subprocess.DEVNULL).decode().strip()

        git('init', '-q')
        git('commit', '-q', '--allow-empty', '-m', 'c1')
        cls.c1 = git('rev-parse', 'HEAD')
        git('commit', '-q', '--allow-empty', '-m', 'c2')
        cls.c2 = git('rev-parse', 'HEAD')

    def fut(self, sorok, fejlec=FEJ):
        m = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, m, True)
        if sorok is not None:
            with open(os.path.join(m, 'eredmeny.tsv'), 'w', encoding='utf-8', newline='\n') as f:
                f.write(fejlec + '\n' + ''.join('\t'.join(s) + '\n' for s in sorok))
        ki = io.StringIO()
        with redirect_stdout(ki), redirect_stderr(io.StringIO()):
            kod = T.main(['eredmeny', m, '--gyoker', self.repo])
        return kod, ki.getvalue().strip().split('\n')

    def test_jo(self):
        kod, ki = self.fut([('a', 'atment', '', self.c1), ('#2', 'alap_bukas', 'a mainen is bukik', self.c1)])
        self.assertEqual(kod, 0, ki)
        self.assertIn('2 tétel', ki[0])

    def test_bukik_okonkent_egy_sorral(self):
        c = self.c1
        for sorok, minta in (([], 'nincs adatsor'), ([('a', 'bukott', 'x', c)], 'bukott tétel'),
                             ([('#1', 'bukott', 'x', c)], 'bukott tétel'), ([('a', 'jo', '', c)], 'érvénytelen állapot'),
                             ([('a', 'alap_bukas', '', c)], 'ok nélkül'), ([('a', 'alap_bukas', '-', c)], 'ok nélkül'),
                             ([('a', 'atment', '', c), ('a', 'atment', '', c)], 'kétszer'),
                             ([('a', 'atment', '', c), ('b', 'atment', '', self.c2)], 'nem azonos'),
                             ([('a', 'atment', '', c[:12])], 'nem 40 hexes'), ([('a', 'atment', '', '0' * 40)], 'nem létezik'),
                             ([('a', 'atment', c)], 'oszlopos')):
            kod, ki = self.fut(sorok)
            self.assertEqual((kod, len(ki)), (1, 1), (sorok, ki))
            self.assertIn(minta, ki[0])
        kod, ki = self.fut([('a', 'bukott', '', c), ('b', 'alap_bukas', '', c)])
        self.assertEqual((kod, len(ki)), (1, 2), ki)

    def test_hianyzo_fajl_mappa_es_hibas_fejlec(self):
        self.assertEqual(self.fut(None)[0], 1)
        self.assertEqual(self.fut([], fejlec='tetel\tallapot')[0], 1)
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(T.main(['eredmeny', os.path.join(self.repo, 'nincs'), '--gyoker', self.repo]), 1)
            self.assertEqual(T.main(['eredmeny']), 2)


if __name__ == '__main__':
    unittest.main(verbosity=1)
