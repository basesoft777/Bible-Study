#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""teszt_terv_taskok.py -- a KU11 elfogadási tesztjei (naplok/F241_KU11_probaterv_2026-12-20.md 2. pont): az
`adat/terv_taskok.tsv` task-tábla, az E45T-kapu (a `szabalyok.py` E45-szakasza), a `terv_futtat.py` task-szintű `szabad`
kimenete és a `kesz` parancs. Ideiglenes gyökér és ideiglenes git-repó; hálózat, gh és VPS nem kell.

A tesztfájl a MÉRCE: a megvalósítás nem módosíthatja. Osztályok és tesztek:
  E45TTeszt        T1 átfedés (a KI10/KI11 valós esete), T2 kör, T3 üres ellenőrző/írható, T3b alapszabályok,
                   T3c modell_effort/indok/régi fejléc (a mérce bővítése új követelményre: a szerkesztő, 2026-12-21:
                   „igen / ezzel teljes a terv”, F241 D53)
  KeszTeszt        T4 `kesz` KÉSZ, T5 `kesz` NEM
  KeszPrTeszt      KU12.1: kesz --pr/--merge (beolvadt PR, nyitott PR, unió, írhatón kívül)
  E45TBecslesTeszt KU12.5: a `kontextus_becsles` és `gep_eroforras` oszlop, a mérési TSV és a valódi tábla
  SzabadTaskTeszt  T6 `szabad`: párhuzam-halmaz és task-szerződés
  ValtozatlanTeszt T7a task nélküli kimenet változatlan
A T7b (élő kimenet-összevetés) és a T8 (meglévő tesztek) élőben, a kapitánynál fut.

Futtatás: python eszkozok/teszt_terv_taskok.py [Osztály]
"""

import datetime
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stderr, redirect_stdout

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
sys.path.insert(0, os.path.join(ITT, 'ellenorzes'))
import terv_futtat as T  # noqa: E402
import szabalyok as SZ  # noqa: E402
import ideiglenes_hely as IH  # noqa: E402

TASKTABLA = 'adat/terv_taskok.tsv'
TASK_OSZLOPOK = ('szal', 'task', 'leiras', 'termek', 'allapot', 'hivatkozas', 'gazda', 'modell_effort', 'indok',
                'ellenorzo', 'irhato', 'fugg', 'kontextus_becsles', 'gep_eroforras', 'vegrehajtas',
                 'tartalom')
TASK_FEJ = '\t'.join(TASK_OSZLOPOK)
MERES_FEJ = '\t'.join(['szal', 'azonosito', 'session', 'tipus', 'szerep', 'modell', 'csucs', 'betajolas', 'osszes',
                       'alagens_jelentes', 'ar_egyenertek', 'kezdet', 'veg', 'hozzarendeles'])
TERV_FEJ = '\t'.join(T.OSZLOPOK)
MOST = datetime.datetime(2026, 12, 20, 12, 0, tzinfo=datetime.timezone.utc)

# a #1267 és a #1269 valós fájllistája (scope=PR #1267, #1269 | forras=gh pr view --json files | ts=2026-12-20)
PR1267 = ('eszkozok/lapgen/tesztek/teszt_f270_b.py,eszkozok/olvaso_szerver/blokkok.py,eszkozok/olvaso_szerver/merce/szo_H3615.txt,'
          'eszkozok/szotari_glossza.py,naplok/F241_pontcim_lapi_valtozasok.tsv,naplok/F241_vonzat_ALLAPOT_2026-12-14.md')
PR1269 = ('adat/hibaokok.tsv,eszkozok/hibaok_szamlalo.py,eszkozok/lapgen/bemenet/kartya_lap.py,'
          'eszkozok/lapgen/tesztek/teszt_alaklista_glossza.py,naplok/F241_C5_LISTA_2026-12-14.md,'
          'naplok/F241_pontcim_lapi_valtozasok.tsv,naplok/F241_rol_fo_ALLAPOT_2026-12-14.md')
KOZOS_UT = 'naplok/F241_pontcim_lapi_valtozasok.tsv'


def terv_sor(lepes, allapot='nyitott', hiv='', fugg='', szerep='gazda', szal='241'):
    return '\t'.join([szal, lepes, 'Egy lépés. Második mondat.', allapot, hiv, '', fugg, 'mérce', szerep])


def alap_terv(ki11_fugg='KI3'):
    """A közös váz tervtáblája: a KI3 kész, a KI10 és a KI11 nyitott, mindkettő a KI3-tól függ, szerepük `gazda`."""
    return [terv_sor('KI3', 'kesz', 'PR #1'), terv_sor('KI10', fugg='KI3'), terv_sor('KI11', fugg=ki11_fugg)]


def task_sor(task, irhato, fugg='', allapot='nyitott', hiv='', gazda='gazda', ellenorzo='python ell.py',
             leiras='Egy task.', termek='Van egy termék.', szal='241', modell_effort='sonnet/medium', indok='Mert pontosan körülhatárolt kódírás.',
             becsles='67k', eroforras='-', vegrehajtas='gazda', tartalom='-'):
    return '\t'.join([szal, task, leiras, termek, allapot, hiv, gazda, modell_effort, indok, ellenorzo, irhato, fugg,
                      becsles, eroforras, vegrehajtas, tartalom])


def meres_sor(azonosito, csucs, betajolas, szal='241', tipus='session'):
    return '\t'.join([szal, azonosito, 's1', tipus, 'Gazda', 'm', str(csucs), str(betajolas), '1', '0', '0.1', '-', '-', 'cim'])


def tabla_szoveg(sorok, fejlec=TASK_FEJ):
    return '# teszt\n' + fejlec + '\n' + ''.join(s + '\n' for s in sorok)


class Gyokeres(unittest.TestCase):
    """Közös váz: ideiglenes gyökér IRANY.md-vel, F241_TESZT_BRIEF.md-vel (allapot: fut), a valódi modell_szerepek.json és
    szerep_szerzodesek.tsv másolatával."""

    def gyoker(self, terv=None, tasks=None, fejlec=TASK_FEJ):
        g = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, g)
        self.vaz_ir(g, terv, tasks, fejlec)
        return g

    def vaz_ir(self, g, terv=None, tasks=None, fejlec=TASK_FEJ):
        os.makedirs(os.path.join(g, 'adat'), exist_ok=True)
        os.makedirs(os.path.join(g, 'eszkozok'), exist_ok=True)
        self.ir(g, 'IRANY.md', 'x\n')
        self.ir(g, 'F241_TESZT_BRIEF.md', '---\nfeladat: 241\nallapot: fut\n---\n\n# brief\n')
        shutil.copy(os.path.join(ITT, 'modell_szerepek.json'), os.path.join(g, 'eszkozok', 'modell_szerepek.json'))
        shutil.copy(os.path.join(ITT, '..', 'adat', 'szerep_szerzodesek.tsv'), os.path.join(g, 'adat', 'szerep_szerzodesek.tsv'))
        self.ir(g, 'adat/terv_lepesek.tsv', '# teszt\n' + TERV_FEJ + '\n' + ''.join(s + '\n' for s in (terv or alap_terv())))
        if tasks is not None:
            self.ir(g, TASKTABLA, tabla_szoveg(tasks, fejlec))

    @staticmethod
    def ir(g, rel, szoveg):
        ut = os.path.join(g, *rel.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def taskhibak(self, tasks, terv=None, fejlec=TASK_FEJ):
        """A task-táblára szóló E45-találatok szövege."""
        g = self.gyoker(terv, tasks, fejlec)
        return [x.reszlet for x in SZ.e45_terv_lepesek(root=g) if x.fajl == TASKTABLA]

    def szabad_json(self, g, *extra):
        ki, hiba = io.StringIO(), io.StringIO()
        with redirect_stdout(ki), redirect_stderr(hiba):
            kod = T.main(['szabad', '241', '--offline', '--json', '--cimzett', 'local_q', '--gyoker', g] + list(extra))
        self.assertEqual(kod, 0, hiba.getvalue())
        return json.loads(ki.getvalue()), ki.getvalue()


INDITAS_FEJ = '\t'.join(SZ.E45I_OSZLOPOK)


def inditas_sor(task, bemenet='adat/x.tsv @ 0a1b2c3', lepesek='1. Táblát olvas. 2. Jelentést ír.', hely_gb='1', keret='5',
                megallas='Eltérésnél a gazdának szól.', szal='241'):
    return '\t'.join([szal, task, bemenet, lepesek, hely_gb, keret, megallas])


class E45ITeszt(Gyokeres):
    """Az indítási tábla (adat/terv_inditas.tsv) kapuja."""

    def hibak(self, sorok, fejlec=INDITAS_FEJ):
        g = self.gyoker(None, [task_sor('KI10.1', 'eszkozok/a.py')])
        self.ir(g, SZ.E45I_TABLA, '# teszt\n' + fejlec + '\n' + ''.join(s + '\n' for s in sorok))
        return [x.reszlet for x in SZ.e45_terv_lepesek(root=g) if x.fajl == SZ.E45I_TABLA]

    def egy(self, minta, **mezok):
        t = self.hibak([inditas_sor('KI10.1', **mezok)])
        self.assertEqual(len(t), 1, t)
        self.assertIn(minta, t[0])

    def test_jo_sor_es_tabla_hianya(self):
        self.assertEqual(self.hibak([inditas_sor('KI10.1')]), [])
        for b in ('fej:claude/f241-egyadat-gyujto', 'a PR #1234 lapja', 'main 0123456789abcdef0123456789abcdef01234567'):
            self.assertEqual(self.hibak([inditas_sor('KI10.1', bemenet=b)]), [], b)
        g = self.gyoker(None, [task_sor('KI10.1', 'eszkozok/a.py')])
        self.assertEqual([x for x in SZ.e45_terv_lepesek(root=g) if x.fajl == SZ.E45I_TABLA], [])

    def test_hibas_fejlec(self):
        t = self.hibak([inditas_sor('KI10.1')], fejlec='szal\ttask')
        self.assertTrue(any('fejléc eltér' in x for x in t), t)

    def test_kettos_es_nem_letezo_kulcs(self):
        t = self.hibak([inditas_sor('KI10.1'), inditas_sor('KI10.1')])
        self.assertTrue(len(t) == 1 and 'kétszer' in t[0], t)
        for sor_ in (inditas_sor('KI10.9'), inditas_sor('KI10.1', szal='7')):
            t = self.hibak([sor_])
            self.assertTrue(len(t) == 1 and 'nincs az adat/terv_taskok.tsv-ben' in t[0], t)

    def test_ures_es_kotojeles_mezo(self):
        for mezo, nev in (('bemenet', 'bemenet'), ('lepesek', 'lepesek'), ('hely_gb', 'hely_gb'), ('keret', 'keret_szazalek'),
                          ('megallas', 'megallas')):
            for ertek in ('', '-'):
                self.egy('a `%s` üres' % nev, **{mezo: ertek})

    def test_lepesek(self):
        for rossz in ('Olvas és ír.', '1. Egy lépés.', '1. Olvas. 3. Ír.', '2. Olvas. 3. Ír.', 'Előbb: 1. Olvas. 2. Ír.',
                      '1. Olvas. 2. ', '1. Olvas. 2. Ír. 2. Megint.'):
            self.egy('`lepesek`', lepesek=rossz)
        self.assertEqual(SZ.e45i_lepesek('1. A KI14.2 lapot olvassa; 2. ír.'), ['1. A KI14.2 lapot olvassa;', '2. ír.'])
        self.assertEqual(len(SZ.e45i_lepesek('1. Mér. 2. A 10. és a 16. folt.')), 2)   # mondaton belüli sorszám nem lépésjel

    def test_hely_es_keret(self):
        for rossz in ('-1', '1,5', 'sok'):
            self.egy('`hely_gb`', hely_gb=rossz)
        for rossz in ('0', '51', '2.5', 'sok'):
            self.egy('`keret_szazalek`', keret=rossz)
        self.assertEqual(self.hibak([inditas_sor('KI10.1', hely_gb='0', keret='50')]), [])

    def test_bemenet_valtozat_nelkul(self):
        for rossz in ('adat/x.tsv', 'a mai main', 'abc123', '#', 'fej:'):
            self.egy('nincs változat', bemenet=rossz)

    def test_valtozat_alakja(self):
        for rossz in ('20251225', '1234567', 'abcdefab', '#0', '#012', 'fej:;', 'fej:-', 'fej:_x'):
            self.egy('nincs változat', bemenet=rossz)
        for jo in ('65ecccafb', '#1', 'fej:main', 'fej:9x'):
            self.assertEqual(self.hibak([inditas_sor('KI10.1', bemenet=jo)]), [], jo)

    def test_ket_szo(self):
        for rossz in ('–', '?', 'nincs', 'a b c', '12 34'):
            self.egy('`megallas`', megallas=rossz)
        for rossz in ('1. ? 2. ?', '1. Táblát olvas. 2. Ír.', '1. a b. 2. Jelentést ír.'):
            self.egy('`lepesek`', lepesek=rossz)
        self.assertEqual(self.hibak([inditas_sor('KI10.1', megallas='Szól gazdának', lepesek='1. Mér ma. 2. Ír le.')]), [])

    def test_datum_nem_lepesjel(self):
        for jo in ('1. A 2025. 12. 25. utáni adatot olvassa. 2. Jelentést ír.', '1. Mér a naplóban: 2025. 12. 25. 2. Jelentést ír.'):
            self.assertEqual(self.hibak([inditas_sor('KI10.1', lepesek=jo)]), [], jo)
            self.assertEqual(len(SZ.e45i_lepesek(jo)), 2, jo)

    def test_oszlopszam(self):
        t = self.hibak([inditas_sor('KI10.1') + '\tfölös'])
        self.assertTrue(len(t) == 1 and '8 oszlopos' in t[0], t)
        t = self.hibak([inditas_sor('KI10.1').rsplit('\t', 1)[0]])
        self.assertTrue(any('6 oszlopos' in x for x in t), t)

    def test_eltunt_sor_az_alaphoz_kepest(self):
        def git(g, *a):
            subprocess.check_call(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false',
                                   '-c', 'core.autocrlf=false'] + list(a), cwd=g, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        def talalat(g, **kw):
            return [x.reszlet for x in SZ.e45_terv_lepesek(root=g, base_ref='alap', **kw) if x.fajl == SZ.E45I_TABLA]

        def tabla(g, *sorok):
            self.ir(g, SZ.E45I_TABLA, INDITAS_FEJ + '\n' + ''.join(s + '\n' for s in sorok))

        g = self.gyoker(None, [task_sor('KI10.1', 'eszkozok/a.py'), task_sor('KI10.2', 'eszkozok/b.py')])
        tabla(g, inditas_sor('KI10.1'), inditas_sor('KI10.2'))
        git(g, 'init', '-q')
        git(g, 'add', '-A')
        git(g, 'commit', '-q', '-m', 'alap')
        git(g, 'branch', 'alap')
        self.assertEqual(talalat(g), [])
        tabla(g, inditas_sor('KI10.1'))
        t = talalat(g)
        self.assertTrue(len(t) == 1 and t[0].startswith('241/KI10.2') and 'eltűnt' in t[0], t)
        self.assertEqual(talalat(g, esemeny='push'), [])
        os.remove(os.path.join(g, *SZ.E45I_TABLA.split('/')))
        self.assertEqual(len(talalat(g)), 2)
        kesz = task_sor('KI10.2', 'eszkozok/b.py').replace('\tnyitott\t', '\tkesz\t')
        self.ir(g, TASKTABLA, tabla_szoveg([task_sor('KI10.1', 'eszkozok/a.py'), kesz]))
        tabla(g, inditas_sor('KI10.1'))
        self.assertEqual(talalat(g), [])

    def test_a_valodi_tabla_minden_sora_hibatlan(self):
        repo = os.path.dirname(ITT)
        v = SZ.e45i_olvas(repo)
        if v is None:
            self.skipTest('nincs %s' % SZ.E45I_TABLA)
        self.assertIsNot(v, False, 'hibás fejléc')
        self.assertEqual([(k, x['hibak']) for k, x in v.items() if x['hibak']], [])


# ---------------------------------------------------------------------------
class E45TTeszt(Gyokeres):
    def test_t0_ervenyes_tabla_nulla_talalat(self):
        self.assertEqual(self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py'), task_sor('KI10.2', 'eszkozok/b.py')]), [])

    def test_t9a_lepesorokles_tranzitiv(self):
        """Javítókör (Opus-ellenőr 2.): a lépésszint öröklése tranzitív, task nélküli köztes lépésen át is: KI11 → KI10
        (task nélkül) → KI9; a KI9.1 és a KI11.1 közös írható útja így sorba rendezett, nem átfedés."""
        terv = [terv_sor('KI3', 'kesz', 'PR #1'), terv_sor('KI9', fugg='KI3'), terv_sor('KI10', fugg='KI9'),
                terv_sor('KI11', fugg='KI10')]
        tasks = [task_sor('KI9.1', 'adat/x.tsv'), task_sor('KI11.1', 'adat/x.tsv')]
        self.assertEqual(self.taskhibak(tasks, terv=terv), [])
        # ellenpróba: sorrend nélkül átfedés
        terv2 = terv[:3] + [terv_sor('KI11', fugg='KI3')]
        h = self.taskhibak(tasks, terv=terv2)
        self.assertEqual(len(h), 1, h)
        self.assertIn('átfed', h[0])

    def test_t9c_ellenorzo_bontasa_mint_a_futtatoe(self):
        """Javítókör (Opus-ellenőr b): a kapu ugyanúgy bontja az ellenőrzőt, mint a futtató (`shlex`); a `\\`-es út és a
        lezáratlan idézőjel találat."""
        for ell in ('python eszkozok\\x.py', 'python "x.py'):
            h = self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', ellenorzo=ell)])
            self.assertEqual(len(h), 1, (ell, h))
            self.assertIn('ellenőrző', h[0])
        self.assertEqual(self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', ellenorzo='python "eszkozok/x.py" --kapu')]), [])

    def test_t1_atfedes_a_ki10_ki11_valos_esete(self):
        def sorok(ki101=PR1267, ki111=PR1269, **kw):
            return [task_sor('KI10.1', ki101, **kw.get('a', {})), task_sor('KI11.1', ki111, **kw.get('b', {}))]
        h = self.taskhibak(sorok())
        self.assertEqual(len(h), 1, h)
        for szo in ('átfed', 'KI10.1', 'KI11.1', KOZOS_UT):
            self.assertIn(szo, h[0])
        # a lépésszintű sorrend feloldja
        self.assertEqual(self.taskhibak(sorok(), terv=alap_terv('KI3,KI10')), [])
        # a task-szintű fugg feloldja
        self.assertEqual(self.taskhibak(sorok(b={'fugg': 'KI10.1'})), [])
        # kész task nem ütközik
        self.assertEqual(self.taskhibak(sorok(a={'allapot': 'kesz', 'hiv': 'PR #1267'})), [])
        # mappa-előtag: a `naplok/` fedi a másik tasknak a naplok/ alatti fájljait
        h = self.taskhibak(sorok(ki101='naplok/'))
        self.assertEqual(len(h), 1, h)
        for szo in ('átfed', 'KI10.1', 'KI11.1'):
            self.assertIn(szo, h[0])

    def test_t2_kor(self):
        # (a) két task kölcsönös fugg-ja
        h = self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', fugg='KI10.2'), task_sor('KI10.2', 'eszkozok/b.py', fugg='KI10.1')])
        self.assertEqual(len(h), 1, h)
        for szo in ('kör', 'KI10.1', 'KI10.2'):
            self.assertIn(szo, h[0])
        # (b) a lépésszinten át: a KI11 a KI10-től függ, a KI10.1 a KI11.1-től
        h = self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', fugg='KI11.1'), task_sor('KI11.1', 'eszkozok/b.py')],
                           terv=alap_terv('KI3,KI10'))
        self.assertEqual(len(h), 1, h)
        for szo in ('kör', 'KI10.1', 'KI11.1'):
            self.assertIn(szo, h[0])
        # (c) önhivatkozás
        h = self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', fugg='KI10.1')])
        self.assertEqual(len(h), 1, h)
        self.assertIn('önmagára', h[0])
        # (d) nem létező task
        h = self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', fugg='KI10.9')])
        self.assertEqual(len(h), 1, h)
        self.assertIn('nem létező', h[0])
        self.assertIn('KI10.9', h[0])

    def test_t2e_kor_nem_akasztja_a_futtatot(self):
        g = self.gyoker(tasks=[task_sor('KI10.1', 'eszkozok/a.py', fugg='KI10.2'), task_sor('KI10.2', 'eszkozok/b.py', fugg='KI10.1')])
        try:
            p = subprocess.run([sys.executable, os.path.join(ITT, 'terv_futtat.py'), 'szabad', '241', '--offline', '--json',
                                '--cimzett', 'local_q', '--gyoker', g], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=10)
        except subprocess.TimeoutExpired:
            self.fail('a szabad parancs 10 mp-en belül nem tért vissza körös task-táblánál')
        self.assertEqual(p.returncode, 0, p.stderr.decode('utf-8', 'replace'))
        adat = json.loads(p.stdout.decode('utf-8'))
        rec = [x for x in adat['szabad'] if x['lepes'] == 'KI10']
        self.assertEqual(len(rec), 1)
        self.assertIn('taskok', rec[0])
        self.assertEqual(rec[0]['taskok']['szabad'], [])

    def test_t3_ures_ellenorzo_es_irhato(self):
        for ell in ('', 'true', 'python'):
            h = self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', ellenorzo=ell)])
            self.assertEqual(len(h), 1, (ell, h))
            self.assertIn('ellenőrző', h[0])
        self.assertEqual(self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', ellenorzo='python eszkozok/x.py --kapu')]), [])
        for irh in ('', 'C:/x.py', '../x', '/x.py', 'naplok\\x.md'):
            h = self.taskhibak([task_sor('KI10.1', irh)])
            self.assertEqual(len(h), 1, (irh, h))
            self.assertIn('írható', h[0])

    def test_t3b_alapszabalyok(self):
        ok = task_sor('KI10.1', 'eszkozok/a.py')
        # eltérő fejléc
        h = self.taskhibak([ok], fejlec=TASK_FEJ.replace('termek', 'termek2'))
        self.assertEqual(len(h), 1, h)
        self.assertIn('fejléc', h[0])
        # a lépés nincs a tervtáblában
        h = self.taskhibak([task_sor('KX99.1', 'eszkozok/a.py')])
        self.assertEqual(len(h), 1, h)
        self.assertIn('lépés', h[0])
        # kétszer álló kulcs
        h = self.taskhibak([ok, task_sor('KI10.1', 'eszkozok/b.py')])
        self.assertEqual(len(h), 1, h)
        self.assertIn('kétszer', h[0])
        # hibás task-alak
        self.assertGreaterEqual(len(self.taskhibak([task_sor('ki10-1', 'eszkozok/a.py')])), 1)
        # gazda: érvénytelen, illetve a `kulso:<név>` alak elfogadott
        h = self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', gazda='nincs-ilyen')])
        self.assertEqual(len(h), 1, h)
        self.assertIn('gazda', h[0])
        self.assertEqual(self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', gazda='kulso:minimax')]), [])
        # az E45 mintájára: érvénytelen állapot, hivatkozás nélküli kesz, üres leiras/termek
        self.assertEqual(len(self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', allapot='talan')])), 1)
        self.assertEqual(len(self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', allapot='kesz')])), 1)
        self.assertEqual(len(self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', leiras='')])), 1)
        self.assertEqual(len(self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', termek='')])), 1)
        self.assertEqual(len(self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', allapot='elvetve', hiv='majd egyszer')])), 1)
        self.assertEqual(self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', allapot='elvetve', hiv='DT1001')]), [])

    def test_t3c_modell_effort_es_indok(self):
        # jó sor: minden modell és effort, és a `-` a `kulso:` gazdánál
        for me in ('opus/max', 'sonnet/xhigh', 'haiku/low', 'opus/medium', 'sonnet/high'):
            self.assertEqual(self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', modell_effort=me)]), [], me)
        self.assertEqual(self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', gazda='kulso:minimax', modell_effort='-')]), [])
        # hibás vagy üres modell_effort
        for me in ('', 'opus', 'opus/', 'gpt/high', 'opus/extra', 'Opus/high', 'opus high', '-'):
            h = self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', modell_effort=me)])
            self.assertEqual(len(h), 1, (me, h))
            self.assertIn('modell_effort', h[0])
        # üres indok
        h = self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py', indok='')])
        self.assertEqual(len(h), 1, h)
        self.assertIn('indok', h[0])
        # a régi, 10 oszlopos fejléc HIBA
        regi = '\t'.join(c for c in TASK_OSZLOPOK if c not in ('modell_effort', 'indok'))
        h = self.taskhibak([task_sor('KI10.1', 'eszkozok/a.py')], fejlec=regi)
        self.assertEqual(len(h), 1, h)
        self.assertIn('fejléc', h[0])

# ---------------------------------------------------------------------------
class E45TBecslesTeszt(Gyokeres):
    """KU12.5: a `kontextus_becsles` (`Nk`, `Nk:TASK`, `-`) és a `gep_eroforras` kapuja."""

    MERES = [meres_sor('KI16.5', 336700, 182999), meres_sor('KI16.5', 167776, 130949),   # növekmény: 154k és 37k
             meres_sor('KU11', 231533, 112678),                                           # 119k
             meres_sor('KU9', 900000, 1000, tipus='alagens'),                             # az alágens nem becslési alap
             meres_sor('KU8', 500000, '-'),                                               # nincs betájolás
             meres_sor('KU7', 100000, 50000, szal='999')]                                 # másik szál

    def hibak(self, tasks, meres=MERES, fejlec=TASK_FEJ):
        g = self.gyoker(tasks=tasks, fejlec=fejlec)
        if meres is not None:
            self.ir(g, 'naplok/KU12_meres/task_kontextus.tsv', '# GENERÁLT: teszt\n' + MERES_FEJ + '\n' + ''.join(s + '\n' for s in meres))
        return [x.reszlet for x in SZ.e45_terv_lepesek(root=g) if x.fajl == TASKTABLA]

    def egy_hiba(self, task, minta, **kw):
        h = self.hibak([task], **kw)
        self.assertEqual(len(h), 1, h)
        self.assertIn(minta, h[0])
        return h[0]

    def sor(self, **kw):
        return task_sor('KI10.1', 'eszkozok/a.py', **kw)

    def test_tizenot_oszlopos_fejlec(self):
        self.assertEqual(len(SZ.E45T_OSZLOPOK), 16)   # KU14.1: a 15. a `vegrehajtas`, a 16. a `tartalom`
        self.assertEqual(tuple(SZ.E45T_OSZLOPOK), tuple(T.TASK_OSZLOPOK))
        self.assertEqual(tuple(SZ.E45T_OSZLOPOK), TASK_OSZLOPOK)
        self.assertEqual(self.hibak([self.sor()]), [])
        regi = '\t'.join(TASK_OSZLOPOK[:12])   # a KU12.5 előtti 12 oszlop
        self.assertIn('fejléc', self.egy_hiba(self.sor(), 'fejléc', fejlec=regi))

    def test_hibas_alak(self):
        for ert in ('', '67', 'k', '0k', '067k', '-67k', '67K', '67k:', '1.5k', '67 k', '67k:KU 11', '--'):
            self.egy_hiba(self.sor(becsles=ert), 'kontextus_becsles')

    def test_plafon(self):
        self.assertEqual(self.hibak([self.sor(becsles='300k')]), [])
        self.egy_hiba(self.sor(becsles='301k'), '300k fölött')
        self.egy_hiba(self.sor(becsles='301k:KU11'), '300k fölött')

    def test_kotojel(self):
        self.egy_hiba(self.sor(becsles='-'), 'kulso:')
        self.assertEqual(self.hibak([self.sor(becsles='-', allapot='kesz', hiv='PR #1')]), [])
        self.assertEqual(self.hibak([self.sor(becsles='-', allapot='elvetve', hiv='DT1001')]), [])
        self.assertEqual(self.hibak([self.sor(becsles='-', gazda='kulso:minimax', modell_effort='-')]), [])

    def test_nem_mert_alap(self):
        for ert in ('200k:KU99', '200k:KU9', '200k:KU8', '200k:KU7'):   # nincs, csak alágens, betájolás nélkül, másik szál
            self.egy_hiba(self.sor(becsles=ert), 'nem mért alapra hivatkozik')
        self.egy_hiba(self.sor(becsles='200k:KU11'), 'hiányzik', meres=None)
        self.assertEqual(self.hibak([self.sor(becsles='67k')], meres=None), [])   # hivatkozás nélkül nem kell TSV

    def test_mertnel_kisebb(self):
        self.egy_hiba(self.sor(becsles='100k:KI16.5'), 'a mértnél kisebb')
        self.egy_hiba(self.sor(becsles='153k:KI16.5'), '154k')   # 153 701 token felfelé kerekítve 154k
        self.assertEqual(self.hibak([self.sor(becsles='154k:KI16.5')]), [])
        self.assertEqual(self.hibak([self.sor(becsles='119k:KU11')]), [])
        self.egy_hiba(self.sor(becsles='118k:KU11'), 'a mértnél kisebb')

    def test_gep_eroforras(self):
        for ert in ('-', 'vps-lapgen', 'c-lemez'):
            self.assertEqual(self.hibak([self.sor(eroforras=ert)]), [], ert)
        for ert in ('', 'vps', 'gpu', 'c-lemez,vps-lapgen'):
            self.egy_hiba(self.sor(eroforras=ert), 'gep_eroforras')

    def test_a_valodi_tabla_hiba_nelkul(self):
        gyoker = os.path.dirname(ITT)
        self.assertEqual([x.reszlet for x in SZ.e45_terv_lepesek(root=gyoker) if x.fajl == TASKTABLA], [])

    def test_tartalom(self):
        """KU14.1, a kiadási kapitány specifikációja: a `tartalom` (`-` vagy útvonallista) minimális kapuja."""
        for ert in ('-', 'konkordancia/', 'naplok/JELOLT_ITELET/,naplok/TANU_meres/,naplok/TANU_MINTA/',
                    'adat/bdb_szakaszok.tsv,adat/thayer_szakaszok.tsv', 'eszkozok/a.py', 'nincs/ilyen/ut.tsv'):
            self.assertEqual(self.hibak([self.sor(tartalom=ert)]), [], ert)   # a saját irhato-val átfedés és a nem létező út sem hiba
        for ert, minta in (('', 'üres'), ('-,adat/x.tsv', '`-` más elemmel'), ('adat/x.tsv,-', '`-` más elemmel'),
                           ('a,,b', 'üres elem'), ('adat/x.tsv,', 'üres elem'), (' adat/x.tsv', 'szóköz'),
                           ('adat/x.tsv ,b', 'szóköz'), ('adat/*.tsv', 'hibás út'), ('adat/x?.tsv', 'hibás út'),
                           ('/adat/x.tsv', 'hibás út'), ('C:/x', 'hibás út'), ('adat\\x.tsv', 'hibás út'),
                           ('../x', 'hibás út'), ('adat/x.tsv,adat/x.tsv', 'kétszer')):
            h = self.egy_hiba(self.sor(tartalom=ert), 'tartalom')
            self.assertIn(minta, h)

    def test_vegrehajtas(self):
        """KU14.1 (D54): a `vegrehajtas` (`gazda`, `javaslat:workflow…`, jóváhagyott `workflow…` idézettel) kapuja."""
        jo = ('gazda', 'javaslat:workflow lepes=3 alagens=6 perc=90 keret=8M',
              'javaslat:workflow-olvaso lepes=2 alagens=4 perc=60 keret=5M',
              'workflow lepes=3 alagens=6 perc=90 keret=8M „Igen, ez a task mehet Workflow-val” (2026-12-22)')
        for ert in jo:
            self.assertEqual(self.hibak([self.sor(vegrehajtas=ert)]), [], ert)
        rossz = (('', 'ismeretlen érték'), ('gazda ', None), ('Workflow', 'ismeretlen érték'),
                 ('workflow lepes=3 alagens=6 perc=90 keret=8M', 'idézetét'),
                 ('javaslat:workflow lepes=3 alagens=6 perc=90', 'hiányzik a `keret`'),
                 ('javaslat:workflow lepes=5 alagens=6 perc=90 keret=8M', 'plafon'),
                 ('javaslat:workflow lepes=3 alagens=6 perc=90 keret=8M „Igen, ez a task mehet” (2026-12-22)', 'nincs idézet'))
        for ert, minta in rossz:
            if minta is None:   # a mező körüli szóköz a táblában levágva: érvényes
                self.assertEqual(self.hibak([self.sor(vegrehajtas=ert)]), [], ert)
                continue
            h = self.egy_hiba(self.sor(vegrehajtas=ert), 'vegrehajtas')
            self.assertIn(minta, h)


# ---------------------------------------------------------------------------
ELL_PY = """import os, sys, time
m = ''
if os.path.exists('ell_mod.txt'):
    with open('ell_mod.txt', encoding='utf-8') as f:
        m = f.read().strip()
if m.startswith('sleep'):
    time.sleep(float(m.split()[1]))
if m == 'unoka':
    # unokafolyamat, amely örökli a stdout-csövet, és 3 mp múlva jelet ír: az időkorlátnak a folyamatfát kell lelőnie
    import subprocess
    subprocess.Popen([sys.executable, '-c', "import time; time.sleep(3); open('unoka_el.txt', 'w').write('x')"])
    time.sleep(10)
if m.startswith('exit'):
    sys.exit(int(m.split()[1]))
sys.exit(0)
"""


class KeszTeszt(Gyokeres):
    def git(self, repo, *a):
        subprocess.check_call(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false',
                               '-c', 'core.autocrlf=false'] + list(a), cwd=repo, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def repo(self):
        """Ideiglenes git-repó: a `main`-en a két tábla, az ell.py, a .gitignore (ell_mod.txt), az a.py, b.py, adat/hibaokok.tsv."""
        g = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, g)
        tasks = [task_sor('KI10.1', 'eszkozok/a.py,naplok/'), task_sor('KI10.2', 'eszkozok/b.py', fugg='KI10.1')]
        self.vaz_ir(g, tasks=tasks)
        self.ir(g, 'ell.py', ELL_PY)
        self.ir(g, '.gitignore', 'ell_mod.txt\nunoka_el.txt\n')
        self.ir(g, 'eszkozok/a.py', '# a\n')
        self.ir(g, 'eszkozok/b.py', '# b\n')
        self.ir(g, 'adat/hibaokok.tsv', 'x\n')
        subprocess.check_call(['git', 'init', '-q'], cwd=g)
        subprocess.check_call(['git', 'symbolic-ref', 'HEAD', 'refs/heads/main'], cwd=g)
        self.git(g, 'add', '-A')
        self.git(g, 'commit', '-q', '-m', 'alap')
        return g

    def kesz(self, repo, task, *extra):
        ki, hiba = io.StringIO(), io.StringIO()
        with redirect_stdout(ki), redirect_stderr(hiba):
            kod = T.main(['kesz', '241', task, '--alap', 'main', '--gyoker', repo] + list(extra))
        return kod, ki.getvalue(), hiba.getvalue()

    def egy_sor(self, ki):
        sorok = ki.strip('\n').split('\n')
        self.assertEqual(len(sorok), 1, ki)
        return sorok[0]

    def valtoztat(self, g, *relutak):
        for r in relutak:
            self.ir(g, r, '# valtozott %s\n' % r)

    def test_t4_kesz(self):
        g = self.repo()
        self.valtoztat(g, 'eszkozok/a.py', 'naplok/új_jegyzet.md')   # az utóbbi követetlen, ékezetes nevű
        kod, ki, hiba = self.kesz(g, 'KI10.1')
        self.assertEqual(kod, 0, (ki, hiba))
        sor = self.egy_sor(ki)
        self.assertTrue(sor.startswith('KÉSZ 241 KI10.1 · ellenőrző 0 · 2 változott fájl, mind írható · alap '), sor)
        self.assertRegex(sor, r'alap [0-9a-f]{7}$')
        # egy ágon commitolva is KÉSZ
        self.git(g, 'checkout', '-q', '-b', 'munka')
        self.git(g, 'add', '-A')
        self.git(g, 'commit', '-q', '-m', 'munka')
        kod, ki, hiba = self.kesz(g, 'KI10.1')
        self.assertEqual(kod, 0, (ki, hiba))
        self.assertTrue(self.egy_sor(ki).startswith('KÉSZ 241 KI10.1 · ellenőrző 0 · 2 változott fájl, mind írható · alap '), ki)

    def test_t5a_nem_irhaton_kivul(self):
        g = self.repo()
        self.valtoztat(g, 'eszkozok/a.py', 'naplok/új_jegyzet.md', 'adat/hibaokok.tsv')
        kod, ki, hiba = self.kesz(g, 'KI10.1')
        self.assertEqual(kod, 1, (ki, hiba))
        sor = self.egy_sor(ki)
        self.assertIn('NEM 241 KI10.1', sor)
        self.assertIn('írhatón kívül: adat/hibaokok.tsv', sor)

    def test_kotott_ok_allapota(self):
        # KI16-K: a `--zart` / `--ok` listájú task csak a kötött okok kész állapotával KÉSZ, zöld ellenőrzővel sem másképp
        g = self.repo()
        self.vaz_ir(g, tasks=[task_sor('KI10.1', 'eszkozok/a.py,adat/', ellenorzo='python ell.py --zart OK-A,OK-B')])
        self.git(g, 'add', '-A')
        self.git(g, 'commit', '-q', '-m', 'kötött task')
        self.valtoztat(g, 'eszkozok/a.py')
        okok = '# x\nok_id\tallapot\nOK-A\tkesz\n%s'
        for b_sor, kesz, resz in (('OK-B\tnyitott\n', False, 'nem kész ok: OK-B (nyitott)'), ('', False, 'OK-B (nincs sora)'),
                                  ('OK-B\tegyedi\n', True, '2 ok kész')):
            with self.subTest(b=b_sor):
                self.ir(g, 'adat/hibaokok.tsv', okok % b_sor)
                kod, ki, hiba = self.kesz(g, 'KI10.1')
                self.assertEqual(kod, 0 if kesz else 1, (ki, hiba))
                self.assertTrue(self.egy_sor(ki).startswith('KÉSZ' if kesz else 'NEM'), ki)
                self.assertIn(resz, ki)

    def test_kotott_okok_kiolvasasa(self):
        self.assertEqual(T.kotott_okok('python x.py --kapu --zart A-1,B_2 --alap m'), ['A-1', 'B_2'])
        self.assertEqual(T.kotott_okok('python x.py --ok A-1 --ok=C'), ['A-1', 'C'])
        self.assertEqual(T.kotott_okok('python x.py --okos A --ki18-kapu'), [])

    def test_t5b_ellenorzo_bukik(self):
        g = self.repo()
        self.valtoztat(g, 'eszkozok/a.py')
        self.ir(g, 'ell_mod.txt', 'exit 3')
        kod, ki, hiba = self.kesz(g, 'KI10.1')
        self.assertEqual(kod, 1, (ki, hiba))
        self.assertIn('ellenőrző 3', self.egy_sor(ki))

    def test_t5c_idotullepes(self):
        g = self.repo()
        self.valtoztat(g, 'eszkozok/a.py')
        self.ir(g, 'ell_mod.txt', 'sleep 5')
        t0 = time.time()
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--idokorlat', '1')
        self.assertLess(time.time() - t0, 4.5)
        self.assertEqual(kod, 1, (ki, hiba))
        self.assertIn('ellenőrző időtúllépés', self.egy_sor(ki))

    def test_t5d_a_sajat_irhato_nem_valtozott(self):
        g = self.repo()
        self.valtoztat(g, 'eszkozok/a.py')   # a KI10.1 előfeltétel írhatója: engedett, de a KI10.2 sajátja nem változott
        kod, ki, hiba = self.kesz(g, 'KI10.2')
        self.assertEqual(kod, 1, (ki, hiba))
        self.assertIn('a saját írható fájl nem változott', self.egy_sor(ki))
        self.valtoztat(g, 'eszkozok/b.py')
        kod, ki, hiba = self.kesz(g, 'KI10.2')
        self.assertEqual(kod, 0, (ki, hiba))
        self.assertTrue(self.egy_sor(ki).startswith('KÉSZ 241 KI10.2'), ki)

    def test_t9b_idotullepes_a_folyamatfat_loi_le(self):
        """Javítókör (Opus-ellenőr 1.): az ellenőrző unokafolyamata örökli a csövet; a `kesz` az időkorlát után visszatér, és
        az unokafolyamat sem fut tovább."""
        g = self.repo()
        self.valtoztat(g, 'eszkozok/a.py')
        self.ir(g, 'ell_mod.txt', 'unoka')
        t0 = time.time()
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--idokorlat', '1')
        self.assertLess(time.time() - t0, 2.9)
        self.assertEqual(kod, 1, (ki, hiba))
        self.assertIn('ellenőrző időtúllépés', self.egy_sor(ki))
        time.sleep(3.5)
        self.assertFalse(os.path.exists(os.path.join(g, 'unoka_el.txt')), 'az unokafolyamat tovább futott')

    def test_t5e_ismeretlen_task(self):
        g = self.repo()
        kod, ki, hiba = self.kesz(g, 'KI10.9')
        self.assertEqual(kod, 2, (ki, hiba))
        self.assertEqual(ki, '')


class KeszPrTeszt(KeszTeszt):
    """KU12.1: `kesz --pr N[,N]` / `--merge SHA[,SHA]`: a célpontok diffjeinek uniója, az ellenőrző a mért fa tiszta worktree-jében."""

    def setUp(self):
        self.fahely = tempfile.mkdtemp()
        self.addCleanup(IH.torol_fa, self.fahely)
        regi = os.environ.get('TERV_KESZ_FA_HELY')
        os.environ['TERV_KESZ_FA_HELY'] = self.fahely
        if regi is None:
            self.addCleanup(os.environ.pop, 'TERV_KESZ_FA_HELY', None)
        else:
            self.addCleanup(os.environ.__setitem__, 'TERV_KESZ_FA_HELY', regi)

    def sha(self, g, ref='HEAD'):
        return subprocess.check_output(['git', 'rev-parse', ref], cwd=g).decode().strip()

    def beolvaszt(self, g, ag, *relutak):
        """Ágon commitol, majd no-ff merge a main-re; a merge-commit SHA-ja."""
        self.git(g, 'checkout', '-q', '-b', ag, 'main')
        self.valtoztat(g, *relutak)
        self.git(g, 'add', '-A')
        self.git(g, 'commit', '-q', '-m', ag)
        self.git(g, 'checkout', '-q', 'main')
        self.git(g, 'merge', '-q', '--no-ff', '-m', 'merge ' + ag, ag)
        return self.sha(g)

    def gh_csere(self, adat):
        orig = T.gh_pr_cel
        T.gh_pr_cel = lambda szam, gyoker=T.GYOKER: adat.get(str(szam))
        self.addCleanup(setattr, T, 'gh_pr_cel', orig)

    def test_beolvadt_kesz(self):
        g = self.repo()
        s = self.beolvaszt(g, 'ag1', 'eszkozok/a.py', 'naplok/x.md')
        self.valtoztat(g, 'adat/szemet.tsv', 'adat/hibaokok.tsv')   # követetlen és munkafa-változás: nem számít
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', s)
        self.assertEqual(kod, 0, (ki, hiba))
        self.assertEqual(self.egy_sor(ki), 'KÉSZ 241 KI10.1 · ellenőrző 0 · 2 változott fájl, mind írható · fa %s · merge %s' % (s[:7], s[:7]))

    def test_nem_irhato_nem(self):
        g = self.repo()
        s = self.beolvaszt(g, 'ag1', 'eszkozok/a.py', 'adat/hibaokok.tsv')
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', s)
        self.assertEqual(kod, 1, (ki, hiba))
        self.assertIn('írhatón kívül: adat/hibaokok.tsv', self.egy_sor(ki))

    def test_unio_es_mert_fa(self):
        g = self.repo()
        s1 = self.beolvaszt(g, 'ag1', 'eszkozok/a.py')
        s2 = self.beolvaszt(g, 'ag2', 'adat/hibaokok.tsv')
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', '%s,%s' % (s1, s2))
        self.assertEqual(kod, 1, (ki, hiba))
        sor = self.egy_sor(ki)
        self.assertIn('írhatón kívül: adat/hibaokok.tsv', sor)
        self.assertTrue(sor.endswith(' · fa %s · merge %s,%s' % (s2[:7], s1[:7], s2[:7])), sor)
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', s1)
        self.assertEqual(kod, 0, (ki, hiba))
        # sorrendfüggetlen: a fa a leszármazott
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', '%s,%s' % (s2, s1))
        self.assertIn(' · fa %s · merge %s,%s' % (s2[:7], s2[:7], s1[:7]), ki)

    def test_nem_egy_vonalon(self):
        g = self.repo()
        self.git(g, 'checkout', '-q', '-b', 'a1', 'main')
        self.valtoztat(g, 'eszkozok/a.py')
        self.git(g, 'add', '-A'); self.git(g, 'commit', '-q', '-m', 'a1')
        self.git(g, 'checkout', '-q', 'main')
        self.git(g, 'checkout', '-q', '-b', 'a2', 'main')
        self.valtoztat(g, 'naplok/y.md')
        self.git(g, 'add', '-A'); self.git(g, 'commit', '-q', '-m', 'a2')
        self.git(g, 'checkout', '-q', 'main')
        self.git(g, 'merge', '-q', '--no-ff', '-m', 'm1', 'a1')
        s1 = self.sha(g)
        self.git(g, 'reset', '-q', '--hard', 'HEAD^')
        self.git(g, 'merge', '-q', '--no-ff', '-m', 'm2', 'a2')
        s2 = self.sha(g)
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', '%s,%s' % (s1, s2))
        self.assertEqual(kod, 2, (ki, hiba))
        self.assertIn('nem egy vonalon', hiba)

    def test_ellenorzo_a_mert_fan_fut(self):
        g = self.repo()
        s = self.beolvaszt(g, 'ag1', 'eszkozok/a.py')
        self.ir(g, 'ell_mod.txt', 'exit 3')   # ignorált: a worktree-ben nincs meg
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', s)
        self.assertEqual(kod, 0, (ki, hiba))
        self.assertIn('ellenőrző 0', ki)
        # ugyanez a régi úton (a munkafában) bukik
        self.git(g, 'checkout', '-q', 'ag1')
        kod, ki, hiba = self.kesz(g, 'KI10.1')
        self.assertEqual(kod, 1, (ki, hiba))
        self.assertIn('ellenőrző 3', ki)

    def test_worktree_takaritas(self):
        g = self.repo()
        s = self.beolvaszt(g, 'ag1', 'eszkozok/a.py')
        self.ir(g, 'ell_mod.txt', 'exit 3')
        self.kesz(g, 'KI10.1', '--merge', s)
        self.assertEqual(os.listdir(self.fahely), [])
        lista = subprocess.check_output(['git', 'worktree', 'list', '--porcelain'], cwd=g).decode()
        self.assertEqual(lista.count('worktree '), 1, lista)

    def test_nyitott_pr(self):
        g = self.repo()
        self.git(g, 'checkout', '-q', '-b', 'nyitott', 'main')
        self.valtoztat(g, 'eszkozok/a.py')
        self.git(g, 'add', '-A'); self.git(g, 'commit', '-q', '-m', 'nyitott')
        fej = self.sha(g)
        self.git(g, 'checkout', '-q', 'main')
        self.valtoztat(g, 'adat/hibaokok.tsv')   # a main közben írhatón kívül változik: nem számít
        self.git(g, 'add', '-A'); self.git(g, 'commit', '-q', '-m', 'main halad')
        self.gh_csere({'77': {'state': 'OPEN', 'headRefOid': fej, 'mergeCommit': None}})
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--pr', '77')
        self.assertEqual(kod, 0, (ki, hiba))
        sor = self.egy_sor(ki)
        self.assertTrue(sor.endswith(' · fa %s · PR #77' % fej[:7]), sor)
        self.assertIn('1 változott fájl, mind írható', sor)

    def test_beolvadt_pr_es_lezart(self):
        g = self.repo()
        s = self.beolvaszt(g, 'ag1', 'eszkozok/a.py')
        self.gh_csere({'78': {'state': 'MERGED', 'mergeCommit': {'oid': s}},
                       '79': {'state': 'CLOSED', 'mergeCommit': None, 'headRefOid': s}})
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--pr', '78')
        self.assertEqual(kod, 0, (ki, hiba))
        self.assertTrue(self.egy_sor(ki).endswith(' · fa %s · PR #78' % s[:7]), ki)
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--pr', '79')
        self.assertEqual((kod, ki), (2, ''))
        self.assertIn('#79', hiba)
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--pr', '80')   # gh nem ad adatot
        self.assertEqual((kod, ki), (2, ''))

    def commit(self, g, uzenet, *relutak, szoveg=None):
        for r in relutak:
            self.ir(g, r, '# %s %s\n' % (szoveg or 'valtozott', r))
        self.git(g, 'add', '-A')
        self.git(g, 'commit', '-q', '-m', uzenet)

    def gyujto_merge(self, g, *sajat, tovabbi=None, gyujto_elott=None, main_muvelet=None, merge_args=(), feloldas=None):
        """Gyűjtőágba olvadó task-PR: a main közben halad (írhatón kívüli adat/hibaokok.tsv), a taskág beolvasztja a
        maint, a PR a gyűjtőágba megy. `tovabbi`: a main-merge után a taskágon futó lépés. A merge-commit SHA-ja."""
        self.git(g, 'branch', 'gyujto', 'main')
        if gyujto_elott:
            self.git(g, 'checkout', '-q', 'gyujto')
            gyujto_elott()
        self.git(g, 'checkout', '-q', '-b', 'taskag', 'gyujto')
        self.commit(g, 'task', 'eszkozok/a.py', *sajat)
        self.git(g, 'checkout', '-q', 'main')
        if main_muvelet:
            main_muvelet()
        else:
            self.commit(g, 'main halad', 'adat/hibaokok.tsv', 'adat/main_uj.tsv')
        self.git(g, 'checkout', '-q', 'taskag')
        if feloldas:
            self.git(g, 'merge', '-q', '--no-ff', '--no-commit', *merge_args, 'main')
            feloldas()
            self.git(g, 'add', '-A')
            self.git(g, 'commit', '-q', '-m', 'main be')
        else:
            self.git(g, 'merge', '-q', '--no-ff', '-m', 'main be', *merge_args, 'main')
        if tovabbi:
            tovabbi()
        self.git(g, 'checkout', '-q', 'gyujto')
        self.git(g, 'merge', '-q', '--no-ff', '-m', 'task be', 'taskag')
        s = self.sha(g)
        self.git(g, 'checkout', '-q', 'main')
        return s

    def test_gyujtoag_behozott_main_nem_szamit(self):
        g = self.repo()
        s = self.gyujto_merge(g)
        var = 'KÉSZ 241 KI10.1 · ellenőrző 0 · 1 változott fájl, mind írható · fa %s · merge %s' % (s[:7], s[:7])
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', s)
        self.assertEqual((kod, self.egy_sor(ki)), (0, var), hiba)
        # a main továbbment (a behozott fájl azóta más): a merge idejéhez tartozó main-állapot számít
        self.commit(g, 'main tovabb', 'adat/hibaokok.tsv', 'adat/main_uj.tsv', szoveg='tovabb')
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', s)
        self.assertEqual((kod, self.egy_sor(ki)), (0, var), hiba)
        # a gyűjtőág később mainbe olvad: ugyanaz az ítélet
        self.git(g, 'merge', '-q', '--no-ff', '-X', 'theirs', '-m', 'gyujto be', 'gyujto')
        self.gh_csere({'81': {'state': 'MERGED', 'mergeCommit': {'oid': s}}})
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--pr', '81')
        self.assertEqual(kod, 0, (ki, hiba))

    def test_gyujtoag_sajat_irhaton_kivuli_bukik(self):
        g = self.repo()
        s = self.gyujto_merge(g, 'eszkozok/b.py')
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', s)
        self.assertEqual(kod, 1, (ki, hiba))
        sor = self.egy_sor(ki)
        self.assertIn('írhatón kívül: eszkozok/b.py ·', sor)

    def test_gyujtoag_behozott_fajlt_atiro_task_bukik(self):
        g = self.repo()
        s = self.gyujto_merge(g, tovabbi=lambda: self.commit(g, 'atiras', 'adat/main_uj.tsv', szoveg='atirva'))
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', s)
        self.assertEqual(kod, 1, (ki, hiba))
        self.assertIn('írhatón kívül: adat/main_uj.tsv ·', self.egy_sor(ki))

    def nem_sor(self, g, s):
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', s)
        self.assertEqual(kod, 1, (ki, hiba))
        return self.egy_sor(ki)

    def test_gyujtoag_javitasat_eltunteto_merge_bukik(self):
        # A1: a gyűjtőág javított egy fájlt, a task a main beolvasztásakor a main változatát választotta
        g = self.repo()
        s = self.gyujto_merge(g, gyujto_elott=lambda: self.commit(g, 'gyujto javit', 'adat/hibaokok.tsv', szoveg='gyujto'),
                              merge_args=('-X', 'theirs'))
        self.assertIn('írhatón kívül: adat/hibaokok.tsv ·', self.nem_sor(g, s))

    def test_gyujtoag_uj_fajljat_torlo_merge_bukik(self):
        # A10: a gyűjtőág új fájlját a task a merge-commitban törölte
        g = self.repo()
        s = self.gyujto_merge(g, gyujto_elott=lambda: self.commit(g, 'gyujto uj', 'adat/gy_uj.tsv'),
                              feloldas=lambda: os.remove(os.path.join(g, 'adat', 'gy_uj.tsv')))
        self.assertIn('írhatón kívül: adat/gy_uj.tsv ·', self.nem_sor(g, s))

    def test_gyujtoag_main_javitasat_visszacsinalo_commit_bukik(self):
        # A2: saját visszaállító commit a main beolvasztása után
        g = self.repo()

        def vissza():
            self.ir(g, 'adat/hibaokok.tsv', 'x\n')
            self.git(g, 'commit', '-q', '-a', '-m', 'vissza')
        s = self.gyujto_merge(g, tovabbi=vissza)
        self.assertIn('a main változtatása visszacsinálva: adat/hibaokok.tsv ·', self.nem_sor(g, s))

    def test_gyujtoag_ours_merge_bukik(self):
        # A2b: a main beolvasztása `-s ours` módon
        g = self.repo()
        s = self.gyujto_merge(g, merge_args=('-s', 'ours'))
        self.assertIn('a main változtatása visszacsinálva: adat/hibaokok.tsv, adat/main_uj.tsv ·', self.nem_sor(g, s))

    def test_gyujtoag_main_torlesenek_visszahozasa_bukik(self):
        # A3: a main által törölt fájlt a task visszahozta
        g = self.repo()

        def torol():
            os.remove(os.path.join(g, 'adat', 'hibaokok.tsv'))
            self.git(g, 'commit', '-q', '-a', '-m', 'main torol')

        def vissza():
            self.ir(g, 'adat/hibaokok.tsv', 'x\n')
            self.git(g, 'add', '-A')
            self.git(g, 'commit', '-q', '-m', 'vissza')
        s = self.gyujto_merge(g, main_muvelet=torol, tovabbi=vissza)
        self.assertIn('a main változtatása visszacsinálva: adat/hibaokok.tsv ·', self.nem_sor(g, s))

    def tovabbiro_merge(self, g, ut):
        """A main módosítja az `ut` fájlt, a taskág a main beolvasztása után a main tartalmát megtartva továbbírja: ütközne, de a main sora megvan."""
        def main_ir():
            self.ir(g, ut, 'main sora\n')
            self.git(g, 'add', '-A')
            self.git(g, 'commit', '-q', '-m', 'main ir')

        def tovabb():
            self.ir(g, ut, 'main sora\ntask sora\n')
            self.git(g, 'commit', '-q', '-a', '-m', 'task tovabbirja')
        return self.gyujto_merge(g, main_muvelet=main_ir, tovabbi=tovabb)

    def test_gyujtoag_irhato_main_fajl_tovabbirasa_kesz(self):
        # a main által is módosított, a tasknak írható fájl jogos továbbírása KÉSZ, figyelmeztetés nélkül
        g = self.repo()
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', self.tovabbiro_merge(g, 'naplok/kozos.md'))
        self.assertEqual(kod, 0, (ki, hiba))
        self.assertNotIn('visszacsinálva', ki)
        self.assertNotIn('FIGYELEM', ki + hiba)

    def test_main_megmaradt(self):
        sorok = [b'%d\n' % i for i in range(20)]
        regi, fo = b''.join(sorok), b''.join(sorok[:2] + [b'MAIN\n'] + sorok[3:])
        task = b''.join(sorok[:15] + [b'TASK\n'] + sorok[16:])
        for vart, r, f, u in (
                ('megvan', regi, fo, fo), ('elveszett', regi, fo, regi), ('elveszett', regi, fo, task),
                ('megvan', regi, fo, fo.replace(b'15\n', b'TASK\n')), ('megvan', regi, fo, fo.replace(b'\n', b'\r\n')),
                ('megvan', regi, fo, fo.replace(b'MAIN\n', b'MAIN\nTASK\n')),
                ('kerdeses', regi, fo, regi.replace(b'2\n', b'TASK\n', 1)), ('kerdeses', regi, fo, None),
                ('megvan', regi, None, None), ('elveszett', regi, None, regi), ('kerdeses', regi, None, task),
                ('elveszett', None, fo, None), ('megvan', None, b'a\n', b'a\nb\n'), ('kerdeses', None, b'a\n', b'b\n'),
                ('kerdeses', b'\0a', b'\0b', b'\0c'),
                # a main végre fűzött sorát a task a rendezett helyére tette
                ('kerdeses', b'r10\nr20\nr30\n', b'r10\nr20\nr30\nr15\n', b'r10\nr15\nr20\nr30\n'),
                # a main áthelyezett egy sort, a task a régi helyén hagyta és mellé írt
                ('kerdeses', b'a\nb\nzar\n', b'zar\na\nb\n', b'T\na\nb\nzar\n'),
                # a main ismétlődő sora elveszett, a task máshova írt egy ugyanolyat
                ('kerdeses', b'f\nx\ng\ny\nret\n', b'f\nx\ng\nret\ny\nret\n', b'f\nret\nx\ng\nT\ny\nret\n')):
            self.assertEqual(T.main_megmaradt(r, f, u), vart, (r, f, u))

    def ket_sor(self, g):
        """Húszsoros a.py a mainen; a visszaadott függvény egy sorát írja át és commitolja."""
        alap = ['# %d' % i for i in range(20)]
        self.ir(g, 'eszkozok/a.py', '\n'.join(alap) + '\n')
        self.git(g, 'commit', '-q', '-a', '-m', 'hosszu')

        def ir(i, szo):
            self.ir(g, 'eszkozok/a.py', '\n'.join(alap[:i] + [szo] + alap[i + 1:]) + '\n')
            self.git(g, 'commit', '-q', '-a', '-m', szo)
        return ir

    def test_gyujtoag_irhato_fajlban_elveszett_main_valtozas_bukik(self):
        # a main sora az írható fájlból tűnt el: a task írta (C1), ill. a gyűjtőág is írta (B3)
        for gyujto_is in (False, True):
            g = self.repo()
            ir = self.ket_sor(g)
            self.git(g, 'branch', 'gyujto', 'main')
            self.git(g, 'checkout', '-q', 'gyujto')
            if gyujto_is:
                ir(15, '# gyujto')
            self.git(g, 'checkout', '-q', '-b', 'taskag')
            if not gyujto_is:
                ir(15, '# task')
            self.commit(g, 'task', 'naplok/x.md')
            self.git(g, 'checkout', '-q', 'main')
            ir(2, '# main')
            self.git(g, 'checkout', '-q', 'taskag')
            self.git(g, 'merge', '-q', '--no-ff', '-s', 'ours', '-m', 'main be', 'main')
            self.git(g, 'checkout', '-q', 'gyujto')
            self.git(g, 'merge', '-q', '--no-ff', '-m', 'PR', 'taskag')
            s = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=g).decode().strip()
            self.git(g, 'checkout', '-q', 'main')
            self.assertIn('a main változtatása visszacsinálva: eszkozok/a.py ·', self.nem_sor(g, s), gyujto_is)

    def test_gyujtoag_torolt_main_fajl_figyelmeztet(self):
        # C4: a main által módosított, írható fájlt a task törölte: KÉSZ lehet, de a kiírt sor szól
        g = self.repo()

        def torol():
            os.remove(os.path.join(g, 'naplok', 'kozos.md'))
            self.git(g, 'commit', '-q', '-a', '-m', 'torles')
        self.commit(g, 'alap', 'naplok/kozos.md', szoveg='alap')
        s = self.gyujto_merge(g, main_muvelet=lambda: self.commit(g, 'main ir', 'naplok/kozos.md', szoveg='main'), tovabbi=torol)
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--merge', s)
        self.assertEqual(kod, 0, (ki, hiba))
        self.assertIn('FIGYELEM, nézd meg, megmaradt-e a main változtatása: naplok/kozos.md ·', self.egy_sor(ki))

    def test_gyujtoag_tiltott_main_fajl_tovabbirasa_bukik(self):
        g = self.repo()
        sor = self.nem_sor(g, self.tovabbiro_merge(g, 'adat/hibaokok.tsv'))
        self.assertIn('írhatón kívül: adat/hibaokok.tsv ·', sor)
        self.assertNotIn('visszacsinálva', sor)

    def test_gyujtoag_irhato_main_fajl_visszacsinalasa_bukik(self):
        # az írhatóság nem menti fel a main változtatásának teljes elvesztését
        g = self.repo()

        def main_ir():
            self.commit(g, 'main uj', 'naplok/kozos.md')

        def torol():
            os.remove(os.path.join(g, 'naplok', 'kozos.md'))
            self.git(g, 'commit', '-q', '-a', '-m', 'torles')
        s = self.gyujto_merge(g, main_muvelet=main_ir, tovabbi=torol)
        self.assertIn('a main változtatása visszacsinálva: naplok/kozos.md ·', self.nem_sor(g, s))

    def test_gyujtoag_main_uj_fajljanak_torlese_bukik(self):
        # A6b: a main új fájlját a task törölte
        g = self.repo()

        def torol():
            os.remove(os.path.join(g, 'adat', 'main_uj.tsv'))
            self.git(g, 'commit', '-q', '-a', '-m', 'torles')
        s = self.gyujto_merge(g, tovabbi=torol)
        self.assertIn('a main változtatása visszacsinálva: adat/main_uj.tsv ·', self.nem_sor(g, s))

    def test_kizaras(self):
        g = self.repo()
        kod, ki, hiba = self.kesz(g, 'KI10.1', '--pr', '1', '--merge', 'x')
        self.assertEqual((kod, ki), (2, ''))


# ---------------------------------------------------------------------------
class SzabadTaskTeszt(Gyokeres):
    def tasks(self, ki102='eszkozok/b.py'):
        return [task_sor('KI10.1', 'eszkozok/a.py'),
                task_sor('KI10.2', ki102),
                task_sor('KI10.3', 'eszkozok/a.py', fugg='KI10.1'),
                task_sor('KI10.4', 'eszkozok/c.py', allapot='kesz', hiv='PR #2'),
                task_sor('KI11.1', 'naplok/x.md')]

    def rekord(self, adat, lepes):
        r = [x for x in adat['szabad'] if x['lepes'] == lepes]
        self.assertEqual(len(r), 1, [x['lepes'] for x in adat['szabad']])
        return r[0]

    def test_t6_parhuzam_halmaz_es_szerzodes(self):
        g = self.gyoker(terv=alap_terv('KI3,KI10'), tasks=self.tasks())
        adat, nyers = self.szabad_json(g)
        self.assertNotIn('KI11', [x['lepes'] for x in adat['szabad']])
        self.assertNotIn('KI11.1', nyers)
        rec = self.rekord(adat, 'KI10')
        self.assertEqual(rec['taskok']['szabad'], ['KI10.1', 'KI10.2'])
        self.assertEqual(rec['taskok']['var'], {'KI10.3': 'KI10.1'})
        self.assertEqual(rec['taskok']['kesz'], ['KI10.4'])
        prompt = rec['mezok']['prompt']
        self.assertIn('párhuzamosan', prompt)
        self.assertIn('Task-szerződés (KI10.1)', prompt)
        self.assertIn('Task-szerződés (KI10.2)', prompt)
        self.assertNotIn('Task-szerződés (KI10.3)', prompt)
        blokk = prompt.split('Task-szerződés (KI10.1)', 1)[1].split('Task-szerződés (', 1)[0]
        for cimke in ('Termék', 'Modell/effort: sonnet/medium', 'Indok: Mert pontosan', 'Ellenőrző', 'Írható', 'Függ'):
            self.assertIn(cimke, blokk)
        self.assertIn('eszkozok/a.py', blokk)
        self.assertIn('python ell.py', blokk)
        self.assertIn('Kész: python eszkozok/terv_futtat.py kesz 241 KI10.1', blokk)
        # a szöveges kimenetben is ott van
        ki, hiba = io.StringIO(), io.StringIO()
        with redirect_stdout(ki), redirect_stderr(hiba):
            kod = T.main(['szabad', '241', '--offline', '--cimzett', 'local_q', '--gyoker', g])
        self.assertEqual(kod, 0, hiba.getvalue())
        self.assertIn('Task-szerződés (KI10.1)', ki.getvalue())
        self.assertNotIn('KI11.1', ki.getvalue())

    def test_t6_vedovaltozat_atfedo_task_var(self):
        g = self.gyoker(terv=alap_terv('KI3,KI10'), tasks=self.tasks(ki102='eszkozok/a.py'))   # a kapu nem futott
        adat, _ = self.szabad_json(g)
        rec = self.rekord(adat, 'KI10')
        self.assertEqual(rec['taskok']['szabad'], ['KI10.1'])
        self.assertIn('KI10.2', rec['taskok']['var'])
        self.assertIn('átfedés: KI10.1', str(rec['taskok']['var']['KI10.2']))

    def test_t9d_csak_elvetve_task_mint_task_nelkul(self):
        """Javítókör (Opus-ellenőr e): a csak `elvetve` taskú lépés task nélküli lépésként jelenik meg: nincs `taskok` kulcs,
        nincs Taskok-sor."""
        tasks = [task_sor('KI10.1', 'eszkozok/a.py', allapot='elvetve', hiv='DT1')]
        g = self.gyoker(terv=alap_terv('KI3,KI10'), tasks=tasks)
        adat, nyers = self.szabad_json(g)
        rec = self.rekord(adat, 'KI10')
        self.assertNotIn('taskok', rec)
        self.assertNotIn('Taskok', rec['mezok']['prompt'])
        self.assertNotIn('KI10.1', nyers)


# ---------------------------------------------------------------------------
class ValtozatlanTeszt(Gyokeres):
    def kimenetek(self, **kw):
        g = self.gyoker(terv=alap_terv('KI3,KI10'), **kw)
        f = T.Futtato(g, '241', offline=True, most=MOST)
        f.szamol_mind()
        allapot = T.allapot_kimenet(f, False, MOST, None)
        szabad, mezok = T.szabad_kimenet(f, 'local_x', MOST, None)
        return g, allapot, szabad, mezok

    def test_t7a_task_nelkuli_kimenet_valtozatlan(self):
        g0, a0, s0, m0 = self.kimenetek()   # nincs tábla
        g1, a1, s1, m1 = self.kimenetek(tasks=[])   # csak fejléc
        g2, a2, s2, m2 = self.kimenetek(tasks=[task_sor('KI11.1', 'naplok/x.md')])   # más lépés taskjai
        self.assertEqual((a1, s1, m1), (a0, s0, m0))
        self.assertEqual((a2, s2, m2), (a0, s0, m0))
        self.assertNotIn('KI11.1', s2)
        # a JSON-ban a task nélküli lépésnél nincs `taskok` kulcs (sem az allapot-, sem a szabad-kimenetben)
        for g in (g0, g1, g2):
            ki, hiba = io.StringIO(), io.StringIO()
            with redirect_stdout(ki), redirect_stderr(hiba):
                self.assertEqual(T.main(['allapot', '241', '--offline', '--json', '--gyoker', g]), 0, hiba.getvalue())
            self.assertNotIn('taskok', ki.getvalue())
            adat, nyers = self.szabad_json(g)
            self.assertNotIn('taskok', nyers)
            self.assertIn('KI10', [x['lepes'] for x in adat['szabad']])


if __name__ == '__main__':
    unittest.main(verbosity=1)
