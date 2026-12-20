#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""terv_futtat.py tesztjei: állapot (kész / fut / élő kész / vár / szabad / szerkesztői döntés / elvetve), indító mezők,
a Függés-sor regexei, ismeretlen szál, offline mód. Ideiglenes gyökér, hamisított gh/git-réteg."""

import datetime
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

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
        self.assertEqual(m['model'], 'claude-opus-5-5')
        self.assertEqual((m['effort'], m['context'], m['use_worktree']), ('medium', 'fresh', False))
        szerepek, ablakok = MSZ.betolt()
        uzenet, _ = MSZ.vizsgal(m['title'], m['model'], szerepek, ablakok, m['effort'], m['context'])
        self.assertIsNone(uzenet)

    def test_effort_c5_elokeszito_high(self):
        f, m = self.mezok([sor('K1', merce='C5-előkészítő lista')], 'K1')
        self.assertEqual(m['effort'], 'high')

    def test_kodolo_sonnet(self):
        f, m = self.mezok([sor('K1', szerep='kódoló')], 'K1')
        self.assertEqual(m['model'], 'claude-sonnet-5-5')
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
        self.assertTrue(p[1].startswith('Szerep: gazda, kért modell claude-opus-5-5 — '))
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
        self.assertEqual(p[-1], 'Várj a kapitány jelére; addig csak olvasol.')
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


if __name__ == '__main__':
    unittest.main(verbosity=1)
