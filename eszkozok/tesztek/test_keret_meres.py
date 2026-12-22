#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_keret_meres.py -- az `eszkozok/keret_meres.py` tesztjei (F222): a súlyozás, a deduplikálás (azonos üzenet-azonosító
csak egyszer, a hét kezdete előtti üzenet nem számít), a sávhoz rendelés (munkamappa-tábla, cím-előtag, ág-brief,
ismeretlen), a Fable külön összege és a kalibrálás. Mintaként kézzel írt jsonl-átiratok ideiglenes könyvtárban.
A task-szintű mérés (F241 KU12.4): csúcs-kontextus, betájolás, alágens-jelentés, a három hozzárendelési út és az
ISMERETLEN, az alágens-sor, a közös üzenet, az `--osszevet` egyezése és eltérése, a régi kimenet változatlansága.

Futtatás: python eszkozok/tesztek/test_keret_meres.py
"""

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from datetime import date

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import keret_meres as K  # noqa: E402

HET = date(2026, 11, 14)

SULY = [
    {'modell': 'claude-opus-5-5', 'csalad': 'opus', 'input': '4', 'cache_5m': '5', 'cache_1h': '8',
     'cache_olvasas': '0.2', 'output': '20', 'forras': 'teszt', '_sor': 2},
    {'modell': 'claude-sonnet-5-5', 'csalad': 'sonnet', 'input': '2', 'cache_5m': '2.5', 'cache_1h': '4',
     'cache_olvasas': '0.1', 'output': '10', 'forras': 'teszt', '_sor': 3},
    {'modell': 'claude-fable-5-2', 'csalad': 'fable', 'input': '8', 'cache_5m': '10', 'cache_1h': '16',
     'cache_olvasas': '0.2', 'output': '40', 'forras': 'teszt', '_sor': 4},
]


def usage(inp=0, c5=0, c1=0, olv=0, out=0, bontas=True):
    u = {'input_tokens': inp, 'cache_creation_input_tokens': c5 + c1, 'cache_read_input_tokens': olv,
         'output_tokens': out}
    if bontas:
        u['cache_creation'] = {'ephemeral_5m_input_tokens': c5, 'ephemeral_1h_input_tokens': c1}
    return u


def asszisztens(azon, ts, modell='claude-opus-5-5', u=None, cwd='E:\\x\\wt-a', ag='claude/x'):
    return {'type': 'assistant', 'timestamp': ts, 'cwd': cwd, 'gitBranch': ag, 'uuid': 'u-' + azon,
            'message': {'id': azon, 'model': modell, 'usage': u or usage(out=1000000)}}


class Alap(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.ut = self.tmp.name

    def atirat(self, rel, sorok):
        ut = os.path.join(self.ut, *rel.split('/'))
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            for s in sorok:
                f.write((json.dumps(s, ensure_ascii=False, separators=(',', ':')) if isinstance(s, dict) else s) + '\n')
        return ut

    def beolvas(self, fajlok):
        return K.beolvas(fajlok, HET)


class SulyozasTest(Alap):
    def test_tokenfajtankent_az_ar_szerint(self):
        # 1M input + 1M 5m írás + 1M 1h írás + 1M olvasás + 1M output opus 5.5-ön: 4 + 5 + 8 + 0.2 + 20
        u = usage(inp=1000000, c5=1000000, c1=1000000, olv=1000000, out=1000000)
        self.assertAlmostEqual(K.egyseg(u, SULY[0]), 37.2)

    def test_gyorsitotar_iras_bontas_nelkul_5_perces(self):
        u = usage(c5=1000000, bontas=False)
        self.assertEqual(K.tokenek(u)['cache_5m'], 1000000)
        self.assertEqual(K.tokenek(u)['cache_1h'], 0)

    def test_modell_leghosszabb_elotag(self):
        self.assertEqual(K.modell_ar('claude-fable-5-2', SULY)[0]['csalad'], 'fable')
        sor, pontos = K.modell_ar('claude-sonnet-5-5-20261101', SULY)
        self.assertEqual((sor['csalad'], pontos), ('sonnet', True))

    def test_ismeretlen_modell_csaladi_ar_es_jeloles(self):
        sor, pontos = K.modell_ar('claude-opus-9', SULY)
        self.assertEqual((sor['csalad'], pontos), ('opus', False))
        self.assertEqual(K.modell_ar('valami-mas', SULY), (None, False))

    def test_a_valos_tablak_ervenyesek(self):
        suly, mm, pontok, hibak = K.tablak_olvas(K.REPO)
        self.assertEqual(hibak, [])
        self.assertGreater(len(suly), 0)
        self.assertTrue(all(s['csalad'] in K.CSALADOK for s in suly))
        # a jelenlegi modellek mind szerepelnek a listaárban
        for m in ('claude-opus-5-5', 'claude-sonnet-5-5', 'claude-haiku-5-5', 'claude-fable-5-2'):
            self.assertTrue(K.modell_ar(m, suly)[1], m)


class BeolvasasTest(Alap):
    def test_az_azonos_uzenet_egyszer_szamit(self):
        a = self.atirat('p1/sess-a.jsonl', [asszisztens('m1', '2026-11-15T10:00:00.000Z'),
                                            asszisztens('m1', '2026-11-15T10:00:00.000Z')])
        b = self.atirat('p2/sess-b.jsonl', [asszisztens('m1', '2026-11-15T10:00:00.000Z'),   # elágaztatott másolat
                                            asszisztens('m2', '2026-11-15T10:05:00.000Z')])
        uzenetek, _ = self.beolvas([a, b])
        self.assertEqual(sorted(uzenetek), ['m1', 'm2'])

    def test_blokkra_bontott_uzenetnel_a_legteljesebb_usage_marad(self):
        a = self.atirat('p1/sess-a.jsonl', [asszisztens('m1', '2026-11-15T10:00:00.000Z', u=usage(out=10)),
                                            asszisztens('m1', '2026-11-15T10:00:01.000Z', u=usage(out=500))])
        uzenetek, _ = self.beolvas([a])
        self.assertEqual(uzenetek['m1']['usage']['output_tokens'], 500)

    def test_a_het_kezdete_elotti_uzenet_nem_szamit(self):
        a = self.atirat('p1/sess-a.jsonl', [asszisztens('regi', '2026-11-14T13:59:59.000Z'),
                                            asszisztens('uj', '2026-11-14T14:00:00.000Z')])
        uzenetek, _ = self.beolvas([a])
        self.assertEqual(list(uzenetek), ['uj'])

    def test_synthetic_es_usage_nelkuli_kimarad(self):
        a = self.atirat('p1/sess-a.jsonl', [asszisztens('s', '2026-11-15T10:00:00.000Z', modell='<synthetic>'),
                                            {'type': 'assistant', 'timestamp': '2026-11-15T10:00:00.000Z',
                                             'message': {'id': 'nu', 'model': 'claude-opus-5-5'}},
                                            {'type': 'user', 'timestamp': '2026-11-15T10:00:00.000Z'},
                                            'nem json {'])
        self.assertEqual(self.beolvas([a])[0], {})

    def test_subagent_a_szulo_sessionhoz_tartozik(self):
        self.assertEqual(K.session_azonosito('C:\\p\\abc-123.jsonl'), 'abc-123')
        self.assertEqual(K.session_azonosito('/p/abc-123/subagents/agent-9.jsonl'), 'abc-123')
        a = self.atirat('p1/abc-123.jsonl', [asszisztens('m1', '2026-11-15T10:00:00.000Z'),
                                             {'type': 'custom-title', 'customTitle': 'SYSTEMS · Cím', 'sessionId': 'abc-123'}])
        s = self.atirat('p1/abc-123/subagents/agent-9.jsonl', [asszisztens('m2', '2026-11-15T10:01:00.000Z')])
        uzenetek, meta = self.beolvas([a, s])
        self.assertEqual({u['session'] for u in uzenetek.values()}, {'abc-123'})
        self.assertEqual(meta['abc-123']['cim'], 'SYSTEMS · Cím')


class SavTest(unittest.TestCase):
    TERKEP = ({'claude/ag-brief': 'SERVER'}, {218: 'CONTENT'})

    def sav(self, meta, mm=None):
        return K.hozzarendel(meta, mm or [], self.TERKEP)

    def test_cim_elotag(self):
        self.assertEqual(self.sav({'cim': 'SYSTEMS · Valami'})[0], 'SYSTEMS')
        self.assertEqual(self.sav({'cim': 'CONTENT · F218a: a következő menet'})[0], 'CONTENT')
        self.assertEqual(self.sav({'cim': 'Felmérés: BDB-tanú'})[0], 'FELMERES')
        self.assertEqual(self.sav({'cim': 'Orkesztrátor:'})[0], 'ORKESZTRACIO')
        self.assertEqual(self.sav({'cim': 'Valami más cím'})[0], K.ISMERETLEN)

    def test_munkamappa_tabla_eloszor(self):
        mm = [{'munkamappa': 'orkesztrator-uj-cikkek', 'sav': 'ORKESZTRACIO', 'megjegyzes': '', '_sor': 2}]
        meta = {'cwd': 'C:\\Users\\x\\.claude\\worktrees\\orkesztrator-uj-cikkek-ba7133', 'cim': 'SYSTEMS · Más'}
        self.assertEqual(self.sav(meta, mm), ('ORKESZTRACIO', 'munkamappa-tábla'))

    def test_cim_hianyaban_az_ag_briefje(self):
        self.assertEqual(self.sav({'ag': 'claude/ag-brief'}), ('SERVER', 'az ág briefje'))
        self.assertEqual(self.sav({'ag': 'claude/f218-generator-uj-a'}), ('CONTENT', 'az ág F-száma'))

    def test_ismeretlen_nem_vesz_el(self):
        self.assertEqual(self.sav({'ag': 'claude/valami', 'cwd': 'E:\\x'}), (K.ISMERETLEN, 'nem rendelhető'))


class OsszesitesTest(Alap):
    def futtat(self, sorok_a, sorok_b=None, pontok=None, mm=None):
        fajlok = [self.atirat('p1/sess-a.jsonl', sorok_a)]
        if sorok_b is not None:
            fajlok.append(self.atirat('p2/sess-b.jsonl', sorok_b))
        uzenetek, meta = self.beolvas(fajlok)
        return K.osszesit(uzenetek, meta, SULY, mm or [], pontok or [], HET)

    def cim(self, sid, cim):
        return {'type': 'custom-title', 'customTitle': cim, 'sessionId': sid}

    def test_savonkent_osszeg_arany_es_top(self):
        e = self.futtat(
            [self.cim('sess-a', 'SYSTEMS · A'), asszisztens('m1', '2026-11-15T10:00:00.000Z', u=usage(out=1000000))],   # 20
            [self.cim('sess-b', 'CONTENT · B'),
             asszisztens('m2', '2026-11-15T10:00:00.000Z', modell='claude-sonnet-5-5', u=usage(out=3000000)),          # 30
             asszisztens('m3', '2026-11-15T11:00:00.000Z', modell='claude-sonnet-5-5', u=usage(out=1000000))])        # 10
        self.assertAlmostEqual(e['savok']['SYSTEMS']['egyseg'], 20)
        self.assertAlmostEqual(e['savok']['CONTENT']['egyseg'], 40)
        self.assertAlmostEqual(e['savok']['CONTENT']['arany'], 40 / 60)
        self.assertEqual(e['savok']['CONTENT']['top'][0][0], 'CONTENT · B')
        self.assertAlmostEqual(e['osszes'], 60)

    def test_design_sav_osszesitese_nem_dob_hibat(self):
        e = self.futtat([self.cim('sess-a', 'DESIGN · A'), asszisztens('m1', '2026-11-15T10:00:00.000Z')])
        self.assertAlmostEqual(e['savok']['DESIGN']['egyseg'], 20)
        self.assertEqual(K.munkamappa_ellenoriz([{'munkamappa': 'x', 'sav': 'DESIGN', 'megjegyzes': '', '_sor': 2}]), [])

    def test_ismeretlen_sav_osszege_megvan(self):
        e = self.futtat([asszisztens('m1', '2026-11-15T10:00:00.000Z', ag='claude/valami', cwd='E:\\x')])
        self.assertAlmostEqual(e['savok'][K.ISMERETLEN]['egyseg'], 20)
        self.assertAlmostEqual(e['osszes'], 20)

    def test_mermesi_pont_nelkul_nincs_szazalek(self):
        e = self.futtat([self.cim('sess-a', 'SYSTEMS · A'), asszisztens('m1', '2026-11-15T10:00:00.000Z')])
        self.assertIsNone(e['kalibralas']['heti'])
        self.assertIsNone(e['savok']['SYSTEMS']['szazalek'])
        self.assertIsNone(e['osszes_szazalek'])

    def test_kalibralas_egy_ponttal(self):
        # 20 + 20 egység a pont ideje előtt: 40 egység = 8% -> 0,2 %/egység; a pont utáni 20 egység már +4%
        pont = {'ts': '2026-11-15T10:30', 'heti_szazalek': '8', 'fable_szazalek': '0', 'forras': 't', '_sor': 2}
        e = self.futtat([self.cim('sess-a', 'SYSTEMS · A'),
                         asszisztens('m1', '2026-11-15T10:00:00.000Z'), asszisztens('m2', '2026-11-15T10:10:00.000Z'),
                         asszisztens('m3', '2026-11-15T12:00:00.000Z')], pontok=[pont])
        self.assertAlmostEqual(e['kalibralas']['heti'], 0.2)
        self.assertAlmostEqual(e['savok']['SYSTEMS']['szazalek'], 12.0)
        self.assertIsNone(e['kalibralas']['fable'])      # 0% Fable pont nem ad szorzót
        self.assertEqual(e['kalibralas']['pontok'], 1)

    def test_masik_het_pontja_nem_szamit(self):
        pont = {'ts': '2026-11-10T10:30', 'heti_szazalek': '8', 'fable_szazalek': '0', 'forras': 't', '_sor': 2}
        e = self.futtat([asszisztens('m1', '2026-11-15T10:00:00.000Z')], pontok=[pont])
        self.assertIsNone(e['kalibralas']['heti'])
        self.assertEqual(e['kalibralas']['pontok'], 0)

    def test_fable_kulon_osszeg_es_szorzo(self):
        pont = {'ts': '2026-11-15T10:30', 'heti_szazalek': '10', 'fable_szazalek': '4', 'forras': 't', '_sor': 2}
        e = self.futtat([self.cim('sess-a', 'CONTENT · A'),
                         asszisztens('m1', '2026-11-15T10:00:00.000Z', modell='claude-fable-5-2', u=usage(out=1000000)),   # 40
                         asszisztens('m2', '2026-11-15T10:01:00.000Z', u=usage(out=3000000))],                            # 60
                        pontok=[pont])
        self.assertAlmostEqual(e['fable_osszes'], 40)
        self.assertAlmostEqual(e['osszes'], 100)
        self.assertAlmostEqual(e['savok']['CONTENT']['fable_egyseg'], 40)
        self.assertAlmostEqual(e['kalibralas']['heti'], 0.1)
        self.assertAlmostEqual(e['kalibralas']['fable'], 0.1)
        self.assertAlmostEqual(e['fable_osszes_szazalek'], 4.0)

    def test_ismeretlen_modell_jelolve(self):
        e = self.futtat([asszisztens('m1', '2026-11-15T10:00:00.000Z', modell='claude-opus-9')])
        self.assertEqual(e['ismeretlen_modell'], {'claude-opus-9': 1})
        self.assertAlmostEqual(e['osszes'], 20)      # a család szerinti (opus 5.5) ár

    def test_szoveg_kimenet_nem_tartalmaz_nyers_sort(self):
        e = self.futtat([self.cim('sess-a', 'SYSTEMS · A'), asszisztens('m1', '2026-11-15T10:00:00.000Z')])
        t = K.szoveg(e)
        self.assertIn('SYSTEMS', t)
        self.assertIn('arány', t)


# ---------------------------------------------------------------------------
# task-szintű mérés (F241 KU12.4)
# ---------------------------------------------------------------------------

def asszisztens_eszk(azon, ts, u, eszkozok=(), modell='claude-opus-5-5', ag='claude/x', cwd='E:\\x\\wt-a'):
    """Asszisztens-üzenet eszközhívásokkal: `eszkozok` = [(név, tool_use-azonosító), ...]."""
    d = asszisztens(azon, ts, modell=modell, u=u, cwd=cwd, ag=ag)
    d['message']['content'] = [{'type': 'tool_use', 'id': i, 'name': n, 'input': {}} for n, i in eszkozok]
    return d


def felhasznalo(szoveg, ts='2026-11-15T09:00:00.000Z'):
    return {'type': 'user', 'timestamp': ts, 'message': {'role': 'user', 'content': szoveg}}


def eredmeny(azon, szoveg, ts='2026-11-15T10:30:00.000Z'):
    return {'type': 'user', 'timestamp': ts, 'message': {'role': 'user', 'content': [
        {'type': 'tool_result', 'tool_use_id': azon, 'content': [{'type': 'text', 'text': szoveg}]}]}}


def ertesites(azon, szoveg_hossz, ts='2026-11-15T10:40:00.000Z'):
    prompt = '<task-notification>\n<tool-use-id>%s</tool-use-id>\n<result>%s</result>\n</task-notification>' % (azon, 'x' * szoveg_hossz)
    return {'type': 'attachment', 'timestamp': ts, 'attachment': {'type': 'queued_command', 'prompt': prompt}}, len(prompt)


def cim_sor(sid, cim):
    return {'type': 'custom-title', 'customTitle': cim, 'sessionId': sid}


ISMERT = ({('241', x) for x in ['KI16.%d' % n for n in range(1, 10)] + ['KU12.%d' % n for n in range(1, 9)] + ['KI18.1']},
          {('241', x) for x in ('KI13', 'KI16', 'KI17', 'KI18', 'KU11', 'KU12')})


class TaskHozzarendelTest(unittest.TestCase):
    def h(self, cim=None, agak=None, prompt=None, alagens=False):
        return K.task_hozzarendel(cim, agak or {}, prompt, ISMERT, alagens)

    def test_cim_szal_task_minta(self):
        self.assertEqual(self.h('Gazda (241 KI16.5) · indult 2026-12-21'), ('241', 'KI16.5', 'cim'))
        self.assertEqual(self.h('Gazda (241 KI16)'), ('241', 'KI16', 'cim'))              # a lépés-szintű cím marad
        self.assertEqual(self.h('Gazda (241 KU12.1–KU12.3) · indult'), ('241', 'KU12.1–KU12.3', 'cim'))
        self.assertEqual(self.h('Gazda (241 KU12.1–KU12.99)')[2], 'ismeretlen')           # a tartomány minden tagja létezzen

    def test_ag_neve(self):
        self.assertEqual(self.h(agak={'claude/f241-ki16-5-alapmeres': 3}), ('241', 'KI16.5', 'ag'))
        self.assertEqual(self.h('Kapitány (F241)', {'claude/f241-ku12-4-meres': 1}), ('241', 'KU12.4', 'ag'))
        # a leggyakoribb illeszkedő ág nyer; a nem task-alakú ág nem számít
        self.assertEqual(self.h(agak={'main': 9, 'claude/f241-ki16-4-kapu': 2, 'claude/f241-ki16-1-generator': 1}),
                         ('241', 'KI16.4', 'ag'))
        self.assertEqual(self.h(agak={'claude/f241-kapitany-kesz-ki16': 1, 'main': 2})[2], 'ismeretlen')
        # a nem létező azonosítójú ág kimarad, a következő illeszkedő jön
        self.assertEqual(self.h(agak={'claude/f241-ki16-5a-ok-kapcsolo': 5, 'claude/f241-ki16-4-kapu': 1}), ('241', 'KI16.4', 'ag'))

    def test_nem_letezo_azonosito_a_kovetkezo_utra_lep(self):
        self.assertEqual(self.h('Gazda (241 D50)', {'claude/f241-ki16-5-x': 1}), ('241', 'KI16.5', 'ag'))
        self.assertEqual(self.h('Gazda (241 kontextus)', {'main': 1})[2], 'ismeretlen')
        self.assertEqual(self.h('Gazda (999 KI16.5)')[2], 'ismeretlen')                   # a szál is számít

    def test_a_prompt_ut_nem_rendel_dontesszamra_ismert_taskra_igen(self):
        self.assertEqual(self.h(prompt='alap: F241 D50 döntés', alagens=True), (K.ISMERETLEN, K.ISMERETLEN, 'ismeretlen'))
        self.assertEqual(self.h(prompt='F241 D46 és F241 D50', alagens=True)[2], 'ismeretlen')
        self.assertEqual(self.h(prompt='Feladat: F241 KU12.1 — a kész parancs', alagens=True), ('241', 'KU12.1', 'prompt'))
        self.assertEqual(self.h(prompt='F241 D50 szerint: F241 KU12.1', alagens=True), ('241', 'KU12.1', 'prompt'))
        self.assertEqual(self.h(prompt='a F241 KU11 lépés', alagens=True), ('241', 'KU11', 'prompt'))     # lépés is jó
        # a session első promptja nem út
        self.assertEqual(self.h(prompt='Feladat: F241 KU12.1')[2], 'ismeretlen')

    def test_a_sajat_task_megelozi_az_orokolt_lepest(self):
        self.assertEqual(self.h('Gazda (241 KI16)', prompt='Feladat: F241 KI16.5', alagens=True), ('241', 'KI16.5', 'prompt'))
        self.assertEqual(self.h(agak={'claude/f241-ki16': 1}, prompt='F241 KI16.6', alagens=True), ('241', 'KI16.6', 'prompt'))
        self.assertEqual(self.h('Gazda (241 KU12.1–KU12.3)', prompt='F241 KU12.2', alagens=True), ('241', 'KU12.2', 'prompt'))
        # más lépés taskja, lépés-szintű saját említés, ill. task-szintű örökölt azonosító: az örökölt marad
        self.assertEqual(self.h('Gazda (241 KI16)', prompt='előzmény: F241 KU12.4', alagens=True), ('241', 'KI16', 'orokolt'))
        self.assertEqual(self.h('Gazda (241 KI16)', prompt='F241 KI16 lelet', alagens=True), ('241', 'KI16', 'orokolt'))
        self.assertEqual(self.h('Mérő (241 KI16.5)', prompt='F241 KI16.6', alagens=True), ('241', 'KI16.5', 'orokolt'))
        self.assertEqual(self.h('Gazda (241 KI16)', prompt='F241 D50', alagens=True), ('241', 'KI16', 'orokolt'))

    def test_ismeretlen(self):
        self.assertEqual(self.h('Valami cím', {'main': 1}, 'nincs itt semmi', True), (K.ISMERETLEN, K.ISMERETLEN, 'ismeretlen'))

    def test_a_cim_elsobbseget_elvez_az_ag_folott(self):
        self.assertEqual(self.h('Mérő (241 KI16.5)', {'claude/f241-ki16-4-kapu': 5}), ('241', 'KI16.5', 'cim'))

    def test_ismert_azonositok_a_repo_tablaibol_es_hiba(self):
        (taskok, lepesek), hibak = K.ismert_azonositok(K.REPO)
        self.assertEqual(hibak, [])
        self.assertIn(('241', 'KU12.4'), taskok)
        self.assertIn(('241', 'KI16'), lepesek)
        self.assertNotIn(('241', 'D50'), taskok | lepesek)
        with tempfile.TemporaryDirectory() as ures:
            self.assertEqual(len(K.ismert_azonositok(ures)[1]), 2)

    def test_szerep(self):
        self.assertEqual(K.szerep_cimbol('Gazda (241 KI16) · indult'), 'Gazda')
        self.assertEqual(K.szerep_cimbol('Mérő (241 KI16.5)'), 'Mérő')
        self.assertEqual(K.szerep_cimbol('Kapitány indítása (F241)'), 'Kapitány indítása')
        self.assertEqual(K.szerep_cimbol('Tervtábla-gazda · indult 2026'), 'Tervtábla-gazda')
        self.assertEqual(K.szerep_cimbol('F241-D20 generátor-gazda utód: K50 és generátor-PR'), '-')
        self.assertEqual(K.szerep_cimbol(None), '-')


class TaskMeresTest(Alap):
    def meres(self, fajlok, cimek=None):
        nyers = [K.beolvas_egyseg(ut, HET) for ut in fajlok]
        return K.task_meres(nyers, SULY, cimek, ISMERT)

    def sor(self, sorok, session):
        talalat = [s for s in sorok if s['session'] == session]
        self.assertEqual(len(talalat), 1, session)
        return talalat[0]

    def test_csucs_betajolas_osszes_es_ar(self):
        a = self.atirat('p1/sess-a.jsonl', [
            cim_sor('sess-a', 'Gazda (241 KI16.5) · indult'),
            asszisztens_eszk('m1', '2026-11-15T10:00:00.000Z', usage(inp=100, olv=900, out=10), [('Read', 't1')]),            # kontextus 1000
            asszisztens_eszk('m2', '2026-11-15T10:01:00.000Z', usage(inp=50, c5=450, olv=1500, out=20), [('Edit', 't2')]),    # 2000: betájolás
            asszisztens_eszk('m3', '2026-11-15T10:02:00.000Z', usage(inp=5000, out=300000), [('Write', 't3')])])              # 5000: csúcs
        sor = self.meres([a])[0][0]
        self.assertEqual((sor['szal'], sor['azonosito'], sor['hozzarendeles']), ('241', 'KI16.5', 'cim'))
        self.assertEqual((sor['csucs'], sor['betajolas']), ('5000', '2000'))
        self.assertEqual(sor['osszes'], str(1000 + 10 + 2000 + 20 + 5000 + 300000))     # az output is az összes tokenben van
        # opus 5.5: input 4, cache_5m 5, olvasás 0,2, output 20 (USD / 1M token)
        varhato = (100 * 4 + 900 * 0.2 + 10 * 20 + 50 * 4 + 450 * 5 + 1500 * 0.2 + 20 * 20 + 5000 * 4 + 300000 * 20) / 1e6
        self.assertAlmostEqual(float(sor['ar_egyenertek']), varhato, places=4)
        self.assertEqual((sor['tipus'], sor['szerep'], sor['modell']), ('session', 'Gazda', 'claude-opus-5-5'))
        self.assertEqual((sor['kezdet'], sor['veg']), ('2026-11-15T10:00:00Z', '2026-11-15T10:02:00Z'))

    def test_betajolas_nelkul_kotojel_es_blokkra_bontott_uzenet(self):
        a = self.atirat('p1/sess-a.jsonl', [
            cim_sor('sess-a', 'Mérő (241 KI16)'),
            asszisztens_eszk('m1', '2026-11-15T10:00:00.000Z', usage(inp=10, olv=90, out=5), [('Read', 't1')]),
            asszisztens_eszk('m1', '2026-11-15T10:00:01.000Z', usage(inp=10, olv=90, out=50), [('Bash', 't2')])])
        sor = self.meres([a])[0][0]
        self.assertEqual(sor['betajolas'], '-')
        self.assertEqual(sor['csucs'], '100')
        self.assertEqual(sor['osszes'], '150')       # a blokkokra bontott üzenet egyszer, a legteljesebb usage-gel

    def test_az_edit_a_blokkra_bontott_uzenet_masodik_blokkjaban_is_betajol(self):
        a = self.atirat('p1/sess-a.jsonl', [
            cim_sor('sess-a', 'Gazda (241 KI16)'),
            asszisztens_eszk('m1', '2026-11-15T10:00:00.000Z', usage(olv=700), [('Read', 't1')]),
            asszisztens_eszk('m2', '2026-11-15T10:01:00.000Z', usage(olv=900), [('Read', 't2')]),
            asszisztens_eszk('m2', '2026-11-15T10:01:01.000Z', usage(olv=900), [('Edit', 't3')])])
        self.assertEqual(self.meres([a])[0][0]['betajolas'], '900')

    def test_alagens_jelentes_tool_result_es_ertesites(self):
        ert, ert_hossz = ertesites('toolu_B', 300)
        a = self.atirat('p1/sess-a.jsonl', [
            cim_sor('sess-a', 'Gazda (241 KI16)'),
            asszisztens_eszk('m1', '2026-11-15T10:00:00.000Z', usage(inp=1000), [('Agent', 'toolu_A'), ('Task', 'toolu_B'), ('Bash', 'toolu_C')]),
            eredmeny('toolu_A', 'a' * 400),                 # szinkron alágens: a teljes jelentés a tool_resultban
            eredmeny('toolu_B', 'b' * 100),                 # háttér-alágens: csak az indítási értesítő
            eredmeny('toolu_C', 'c' * 9999),                # nem alágens-hívás: nem számít
            ert])
        sor = self.meres([a])[0][0]
        self.assertEqual(sor['alagens_jelentes'], str(int(round((400 + 100 + ert_hossz) / 4))))

    def test_alagens_sor_a_szulo_cimet_orokli_es_a_meta_szerepet_adja(self):
        a = self.atirat('p1/sess-a.jsonl', [cim_sor('sess-a', 'Gazda (241 KI16.5) · indult'),
                                            asszisztens('m1', '2026-11-15T10:00:00.000Z', u=usage(out=1000))])
        s = self.atirat('p1/sess-a/subagents/agent-x1.jsonl', [
            felhasznalo('Feladat: F241 KU11 valami'),
            asszisztens_eszk('m2', '2026-11-15T10:01:00.000Z', usage(inp=100, olv=400), [('Edit', 't1')], modell='claude-sonnet-5-5')])
        with open(os.path.join(self.ut, 'p1', 'sess-a', 'subagents', 'agent-x1.meta.json'), 'w', encoding='utf-8') as f:
            json.dump({'agentType': 'kodolo-sonnet', 'toolUseId': 'toolu_X'}, f)
        sorok = self.meres([a, s])[0]
        al = self.sor(sorok, 'sess-a/agent-x1')
        self.assertEqual((al['tipus'], al['szerep'], al['modell']), ('alagens', 'kodolo-sonnet', 'claude-sonnet-5-5'))
        self.assertEqual((al['szal'], al['azonosito'], al['hozzarendeles']), ('241', 'KI16.5', 'orokolt'))     # a szülő taskja marad
        self.assertEqual((al['csucs'], al['betajolas']), ('500', '500'))
        self.assertEqual(self.sor(sorok, 'sess-a')['tipus'], 'session')

    def test_alagens_prompt_ut_es_ismeretlen_nem_vesz_el(self):
        a = self.atirat('p1/sess-a.jsonl', [asszisztens('m1', '2026-11-15T10:00:00.000Z', u=usage(out=1000), ag='main', cwd='E:\\x'),
                                            cim_sor('sess-a', 'Kapitány (F241)')])
        s1 = self.atirat('p1/sess-a/subagents/agent-p.jsonl', [
            felhasznalo('alap: ... Feladat: F241 KI16.6 — a javítás'),
            asszisztens('m2', '2026-11-15T10:01:00.000Z', u=usage(out=2000), ag='main')])
        s2 = self.atirat('p1/sess-a/subagents/agent-q.jsonl', [
            felhasznalo('semmi hivatkozás'), asszisztens('m3', '2026-11-15T10:02:00.000Z', u=usage(out=3000), ag='main')])
        sorok, stat = self.meres([a, s1, s2])
        self.assertEqual(len(sorok), 3)
        self.assertEqual((self.sor(sorok, 'sess-a/agent-p')['azonosito'], self.sor(sorok, 'sess-a/agent-p')['hozzarendeles']), ('KI16.6', 'prompt'))
        self.assertEqual(self.sor(sorok, 'sess-a/agent-q')['szal'], K.ISMERETLEN)
        self.assertEqual(self.sor(sorok, 'sess-a/agent-q')['hozzarendeles'], 'ismeretlen')
        # a session maga nem kap promptból task-ot (csak alágens), ISMERETLEN sorként megvan
        self.assertEqual(self.sor(sorok, 'sess-a')['hozzarendeles'], 'ismeretlen')
        # az ISMERETLEN sorok összege nem vész el
        self.assertAlmostEqual(sum(float(s['ar_egyenertek']) for s in sorok), (1000 + 2000 + 3000) * 20 / 1e6, places=4)

    def test_alagens_sajat_taskja_a_lepes_szintu_szulo_folott(self):
        a = self.atirat('p1/sess-a.jsonl', [cim_sor('sess-a', 'Gazda (241 KI16)'), asszisztens('m1', '2026-11-15T10:00:00.000Z', u=usage(out=1000))])
        s = self.atirat('p1/sess-a/subagents/agent-k.jsonl', [felhasznalo('Feladat: F241 KI16.5'),
                                                               asszisztens('m2', '2026-11-15T10:01:00.000Z', u=usage(out=1000))])
        sorok = self.meres([a, s])[0]
        self.assertEqual((self.sor(sorok, 'sess-a')['azonosito'], self.sor(sorok, 'sess-a')['hozzarendeles']), ('KI16', 'cim'))
        al = self.sor(sorok, 'sess-a/agent-k')
        self.assertEqual((al['azonosito'], al['hozzarendeles']), ('KI16.5', 'prompt'))

    def test_ag_ut_cim_nelkul(self):
        a = self.atirat('p1/sess-a.jsonl', [asszisztens('m1', '2026-11-15T10:00:00.000Z', u=usage(out=1000), ag='claude/f241-ki16-5-alapmeres')])
        sor = self.meres([a])[0][0]
        self.assertEqual((sor['szal'], sor['azonosito'], sor['hozzarendeles']), ('241', 'KI16.5', 'ag'))

    def test_cimek_tabla_tartalek(self):
        a = self.atirat('p1/sess-a.jsonl', [asszisztens('m1', '2026-11-15T10:00:00.000Z', u=usage(out=1000), ag='main')])
        tsv = os.path.join(self.ut, 'cimek.tsv')
        with open(tsv, 'w', encoding='utf-8', newline='\n') as f:
            f.write('session\tcim\tcwd\tag\tlocal\nsess-a\tMérő (241 KI16.5) · indult\tE:\\x\tNone\tlocal_1234\n')
        cimek, alias, hibak = K.cimek_olvas(tsv)
        self.assertEqual((hibak, alias), ([], {'local_1234': 'sess-a'}))
        sor = self.meres([a], cimek)[0][0]
        self.assertEqual((sor['szal'], sor['azonosito'], sor['szerep'], sor['hozzarendeles']), ('241', 'KI16.5', 'Mérő', 'cim'))
        # az átirat saját címe erősebb, mint a tartalék tábla
        b = self.atirat('p2/sess-a.jsonl', [cim_sor('sess-a', 'Gazda (241 KI16)'), asszisztens('m2', '2026-11-15T10:00:00.000Z', u=usage(out=1))])
        self.assertEqual(self.meres([b], cimek)[0][0]['azonosito'], 'KI16')

    def test_a_kozos_uzenet_egyszer_szamit_a_korabbi_egysegnel(self):
        a = self.atirat('p1/sess-a.jsonl', [cim_sor('sess-a', 'Gazda (241 KI16)'),
                                            asszisztens('m1', '2026-11-15T10:00:00.000Z', u=usage(out=1000000))])
        b = self.atirat('p2/sess-b.jsonl', [cim_sor('sess-b', 'Gazda (241 KI17)'),
                                            asszisztens('m1', '2026-11-15T10:00:00.000Z', u=usage(out=1000000)),      # másolat
                                            asszisztens('m2', '2026-11-15T10:05:00.000Z', u=usage(out=1000000))])
        sorok, stat = self.meres([a, b])
        self.assertEqual(stat['megosztott_uzenet'], 1)
        self.assertAlmostEqual(sum(float(s['ar_egyenertek']) for s in sorok), 40.0, places=4)

    def test_a_het_kezdete_elotti_uzenet_nem_szamit_es_ures_egyseg_kimarad(self):
        a = self.atirat('p1/sess-a.jsonl', [cim_sor('sess-a', 'Gazda (241 KI16)'),
                                            asszisztens('regi', '2026-11-14T13:59:59.000Z', u=usage(out=1000000))])
        self.assertEqual(self.meres([a])[0], [])


class TaskParancssorTest(Alap):
    def futtat(self, *arg):
        ki, hiba = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(ki), contextlib.redirect_stderr(hiba):
            kod = K.main(list(arg))
        return kod, ki.getvalue(), hiba.getvalue()

    def alap_atiratok(self):
        self.atirat('proj/sess-a.jsonl', [cim_sor('sess-a', 'Gazda (241 KI16.5) · indult'),
                                         asszisztens_eszk('m1', '2026-11-15T10:00:00.000Z', usage(inp=100, olv=900, out=10), [('Edit', 't1')])])
        self.atirat('proj/sess-b.jsonl', [cim_sor('sess-b', 'Mérő (241 KI16) · indult'),
                                         asszisztens('m2', '2026-11-15T11:00:00.000Z', u=usage(out=1000))])
        self.atirat('proj/sess-a/subagents/agent-z.jsonl', [felhasznalo('x'), asszisztens('m3', '2026-11-15T10:05:00.000Z', u=usage(out=2000))])

    def test_taskok_kiirja_a_tsv_t_generalt_fejleccel(self):
        self.alap_atiratok()
        ki = os.path.join(self.ut, 'ki', 'task.tsv')
        kod, szoveg, hiba = self.futtat('--taskok', '--het', '2026-11-14', '--gyokerek', self.ut, '--ki', ki)
        self.assertEqual((kod, hiba), (0, ''))
        with open(ki, encoding='utf-8', newline='') as f:
            sorok = f.read().split('\n')
        self.assertTrue(sorok[0].startswith('# GENERÁLT: '))
        self.assertEqual(sorok[1].split('\t'), K.TASK_FEJ)
        self.assertEqual(len(sorok), 6)                  # fejléc-komment + fejlécsor + 3 sor + záró üres
        self.assertTrue(all(len(s.split('\t')) == 14 for s in sorok[1:5]))
        self.assertIn('2 session, 1 alágens', szoveg)

    def test_session_valaszto_es_cim_szuro(self):
        self.alap_atiratok()
        ki = os.path.join(self.ut, 'task.tsv')
        self.assertEqual(self.futtat('--taskok', '--het', '2026-11-14', '--gyokerek', self.ut, '--ki', ki, '--session', 'sess-b')[0], 0)
        sorok, _, _ = K.task_tsv_olvas(ki)
        self.assertEqual([s['session'] for s in sorok], ['sess-b'])
        self.assertEqual(self.futtat('--taskok', '--het', '2026-11-14', '--gyokerek', self.ut, '--ki', ki, '--cim-szuro', r'KI16\.5')[0], 0)
        sorok, _, _ = K.task_tsv_olvas(ki)
        self.assertEqual(sorted(s['session'] for s in sorok), ['sess-a', 'sess-a/agent-z'])

    def test_local_azonosito_cimek_tabla_nelkul_hiba(self):
        self.alap_atiratok()
        kod, _, hiba = self.futtat('--taskok', '--het', '2026-11-14', '--gyokerek', self.ut, '--ki', os.path.join(self.ut, 't.tsv'), '--session', 'local_9')
        self.assertEqual(kod, 2)
        self.assertIn('local_9', hiba)

    def test_osszevet_egyezes_0_elteres_1(self):
        self.alap_atiratok()
        ki = os.path.join(self.ut, 'task.tsv')
        self.assertEqual(self.futtat('--taskok', '--het', '2026-11-14', '--gyokerek', self.ut, '--ki', ki)[0], 0)
        kod, szoveg, _ = self.futtat('--osszevet', ki, '--het', '2026-11-14', '--gyokerek', self.ut)
        self.assertEqual(kod, 0)
        self.assertIn('0 eltérés', szoveg)
        # a tárolt tábla egy számát elírjuk: eltérés, 1-es kilépés, a lista megnevezi a sort és az oszlopot
        with open(ki, encoding='utf-8', newline='') as f:
            tartalom = f.read()
        sor_b = [s for s in tartalom.split('\n') if s.startswith('241\tKI16\tsess-b\t')][0]
        mezok = sor_b.split('\t')
        mezok[K.TASK_FEJ.index('csucs')] = '999999'
        with open(ki, 'w', encoding='utf-8', newline='\n') as f:
            f.write(tartalom.replace(sor_b, '\t'.join(mezok)))
        kod, szoveg, _ = self.futtat('--osszevet', ki, '--het', '2026-11-14', '--gyokerek', self.ut)
        self.assertEqual(kod, 1)
        self.assertIn('ELTÉRÉS: sess-b: csucs tárolt=999999', szoveg)
        self.assertIn('1 eltérés', szoveg)

    def test_osszevet_uj_uzenet_es_hianyzo_sor_elteres(self):
        self.alap_atiratok()
        ki = os.path.join(self.ut, 'task.tsv')
        self.futtat('--taskok', '--het', '2026-11-14', '--gyokerek', self.ut, '--ki', ki)
        # a session folytatódik (új üzenet): az újraszámolt ár-egyenérték és a végidő eltér
        with open(os.path.join(self.ut, 'proj', 'sess-b.jsonl'), 'a', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(asszisztens('m9', '2026-11-15T12:00:00.000Z', u=usage(out=5000)), separators=(',', ':')) + '\n')
        kod, szoveg, _ = self.futtat('--osszevet', ki, '--het', '2026-11-14', '--gyokerek', self.ut)
        self.assertEqual(kod, 1)
        self.assertIn('sess-b: ar_egyenertek', szoveg)
        self.assertIn('sess-b: veg', szoveg)
        # a hiányzó és az új sor külön eltérés
        tarolt = K.task_tsv_olvas(ki)[0]
        self.assertEqual(K.task_osszevet([s for s in tarolt if s['session'] != 'sess-b'], tarolt),
                         ['sess-b: új sor az újraszámolt mérésben (a tárolt nem tartalmazza)'])
        self.assertEqual(K.task_osszevet(tarolt, [s for s in tarolt if s['session'] != 'sess-b']),
                         ['sess-b: a tárolt sor nincs az újraszámolt mérésben'])

    def test_regi_kimenet_taskok_nelkul_valtozatlan(self):
        self.alap_atiratok()
        kod, szoveg, hiba = self.futtat('--het', '2026-11-14', '--gyokerek', self.ut)
        self.assertEqual((kod, hiba), (0, ''))
        self.assertIn('összesen:', szoveg)
        self.assertIn('kalibrálás:', szoveg)
        self.assertNotIn('task-mérés', szoveg)


if __name__ == '__main__':
    unittest.main(verbosity=1)
