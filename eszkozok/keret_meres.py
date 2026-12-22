#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
keret_meres.py -- a heti keret fogyásának mérése sávonként a session-átiratokból (F222).

Forrás: a Claude Code session-átiratok (`~/.claude/projects/*/*.jsonl`, és a session-ek alatti `subagents/*.jsonl`).
Minden asszisztens-üzenetnek van `message.model` és `message.usage` mezője. A szkript:
  1. csak a keret-hét kezdete (szombat 14:00 UTC) óta keletkezett üzeneteket számolja, és ugyanazt az üzenetet
     (azonos `message.id`) csak egyszer (a session-elágaztatás a szülő üzeneteit másolja);
  2. az üzenetet súlyozza: modellenként és tokenfajtánként a nyilvános listaár (`adat/keret_sulyok.tsv`) szerint;
     az érték „ár-egyenérték” (USD a listaáron), amelynek csak az ARÁNYA számít;
  3. sávhoz rendeli (`adat/keret_munkamappa.tsv` kézi leképezés → a session címének előtagja → az ág briefjének `sav`
     mezője → ISMERETLEN; a gyökér-orkesztrátor az ORKESZTRACIO sorba kerül; ami nem rendelhető, az ISMERETLEN és
     nem vész el);
  4. a kalibrációs pontokból (`adat/heti_keret_meres.tsv`: időpont, heti %, Fable %) szorzót számol: az ár-egyenérték
     hány százalék. Mérési pont nélkül csak az arányokat adja, százalék nélkül.

A Fable a saját keretéből is fogy: az „összes” érték minden modellt tartalmaz (a közös heti keretet méri), a „Fable”
érték csak a Fable-üzeneteket (a Fable-keretet méri), külön összegként.

Pontosság: az ARÁNY megbízható (ugyanaz a súlyozás minden sávra), a SZÁZALÉK becslés: a keretet az Anthropic nem
a listaár szerint számolja, és a kalibrációs pontok kevesek. A nyers átiratot a szkript nem írja ki, csak az összesítést.

Task-szintű mérés (`--taskok`, F241 KU12.4): sessionenként ÉS alágensenként (`<session>/subagents/*.jsonl`) egy sor a
`naplok/KU12_meres/task_kontextus.tsv`-be (oszlopok: `TASK_FEJ`). Definíciók:
  - `csucs`: a legnagyobb kontextus egy üzeneten (input + cache-írás + cache-olvasás token);
  - `betajolas`: a kontextus az első Edit/Write (MultiEdit, NotebookEdit) eszközhívást kiadó üzeneten, `-` ha nincs;
  - `osszes`: az összes tokenfajta összege (input, cache-írás, cache-olvasás, output);
  - `alagens_jelentes`: az Agent/Task hívások `tool_result`-jának és a rájuk érkező `<task-notification>` szövegének
    karakterszáma / 4 (a háttérben futó alágens jelentése csak az értesítésben érkezik);
  - `ar_egyenertek`: a fenti listaár-súlyozás (USD a listaáron); az azonos `message.id` csak egyszer számít, a korábban
    kezdődő egységé (az elágaztatott session a szülő üzeneteit másolja).
Task-hozzárendelés: a session címének `SZÁL TASK` mintája → az ág neve (`claude/f241-ki16-5-…` → 241 KI16.5) → ISMERETLEN;
az alágens a szülő címét és ágát örökli (`orokolt`), de a saját első promptjában álló létező, pontosabb task (`F241 KI16.6`)
elsőbbséget kap (`prompt`). Minden út csak létező lépésre vagy taskra mutat (`adat/terv_taskok.tsv` `szal`+`task`,
`adat/terv_lepesek.tsv` `szal`+`lepes`); a nem létező azonosító után a következő út jön. A `hozzarendeles` mező a
forrást mondja (cim/ag/orokolt/prompt/ismeretlen). A `szerep` a címből (alágensnél az `agentType` a `*.meta.json`-ból).
`--osszevet <tsv>` a tárolt mérést újraszámolja ugyanazokra a sessionökre, eltérésnél listáz és 1-gyel lép ki.

Használat:
    python eszkozok/keret_meres.py [--het ÉÉÉÉ-HH-NN] [--gyokerek <mappa> ...] [--gyoker <repó>] [--json <fájl>]
    python eszkozok/keret_meres.py --taskok [--session <azonosító-előtag|local_…> ...] [--cim-szuro <regex>]
                                   [--cimek <tsv>] [--ki <tsv>] [--het ÉÉÉÉ-HH-NN] [--gyokerek <mappa> ...]
    python eszkozok/keret_meres.py --osszevet <tsv> [--gyokerek <mappa> ...] [--cimek <tsv>]
Kilépési kód: 0 = rendben (az --osszevetnél: egyezik), 1 = az --osszevetnél eltérés, 2 = hiba.
"""
import argparse
import glob
import json
import os
import re
import sys
from collections import OrderedDict
from datetime import datetime, time, timedelta, timezone

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feladatok as F  # noqa: E402

REPO = F.REPO
SULY_FEJ = ['modell', 'csalad', 'input', 'cache_5m', 'cache_1h', 'cache_olvasas', 'output', 'forras']
MUNKAMAPPA_FEJ = ['munkamappa', 'sav', 'megjegyzes']
MERES_FEJ = ['ts', 'heti_szazalek', 'fable_szazalek', 'forras']
TOKENFAJTAK = ('input', 'cache_5m', 'cache_1h', 'cache_olvasas', 'output')
CSALADOK = ('opus', 'sonnet', 'haiku', 'fable')
SAVOK = ('SYSTEMS', 'CONTENT', 'SERVER', 'USER', 'BUSINESS', 'DESIGN', 'FELMERES', 'ORKESZTRACIO')
ISMERETLEN = 'ISMERETLEN'
TS_MINTA = re.compile(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$')
CIM_ELOTAG = re.compile(r'^\s*([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű_]+)\s*[·:\-–—]')
CIM_SAV = {'SYSTEMS': 'SYSTEMS', 'CONTENT': 'CONTENT', 'SERVER': 'SERVER', 'USER': 'USER', 'BUSINESS': 'BUSINESS', 'DESIGN': 'DESIGN',
           'FELMÉRÉS': 'FELMERES', 'FELMERES': 'FELMERES', 'ORKESZTRÁTOR': 'ORKESZTRACIO', 'ORKESZTRATOR': 'ORKESZTRACIO'}
KERET_HATAR = time(14, 0)


# ---------------------------------------------------------------------------
# táblák (TSV: split('\t'), a csv modul nem használható)
# ---------------------------------------------------------------------------

def tsv_olvas(ut, fejlec):
    """(sorok, hibak): dict-sorok; a fejlécsor egyezését ellenőrzi."""
    nev = os.path.basename(ut)
    try:
        with open(ut, encoding='utf-8', newline='') as f:
            nyers = f.read().replace('\r\n', '\n').split('\n')
    except OSError as e:
        return [], ['%s: nem olvasható (%s)' % (nev, e)]
    if nyers and nyers[-1] == '':
        nyers.pop()
    if not nyers or nyers[0].lstrip('﻿').split('\t') != fejlec:
        return [], ['%s: a fejlécsor eltér a SEMA-tól (várt: %s)' % (nev, '|'.join(fejlec))]
    sorok, hibak = [], []
    for i, sor in enumerate(nyers[1:], start=2):
        if not sor.strip():
            continue
        mezok = sor.split('\t')
        if len(mezok) != len(fejlec):
            hibak.append('%s:%d: %d mező %d helyett' % (nev, i, len(mezok), len(fejlec)))
            continue
        d = dict(zip(fejlec, mezok))
        d['_sor'] = i
        sorok.append(d)
    return sorok, hibak


def _szam(szoveg):
    try:
        return float(szoveg)
    except ValueError:
        return None


def suly_ellenoriz(sorok):
    hibak = []
    for s in sorok:
        h = 'keret_sulyok.tsv:%d' % s['_sor']
        if s['csalad'] not in CSALADOK:
            hibak.append('%s: ismeretlen `csalad` (%s; kapott: %r)' % (h, ' | '.join(CSALADOK), s['csalad']))
        for t in TOKENFAJTAK:
            v = _szam(s[t])
            if v is None or v < 0:
                hibak.append('%s: a `%s` nem negatív szám kell (kapott: %r)' % (h, t, s[t]))
        if not s['forras'].strip():
            hibak.append('%s: üres `forras` (honnan van az ár, mikor)' % h)
    return hibak


def munkamappa_ellenoriz(sorok):
    hibak = []
    for s in sorok:
        if s['sav'] not in SAVOK:
            hibak.append('keret_munkamappa.tsv:%d: ismeretlen `sav` (%s; kapott: %r)' % (s['_sor'], ' | '.join(SAVOK), s['sav']))
        if not s['munkamappa'].strip():
            hibak.append('keret_munkamappa.tsv:%d: üres `munkamappa`' % s['_sor'])
    return hibak


def meres_ellenoriz(sorok):
    hibak = []
    for s in sorok:
        h = 'heti_keret_meres.tsv:%d' % s['_sor']
        if not TS_MINTA.match(s['ts']):
            hibak.append('%s: a `ts` alakja ÉÉÉÉ-HH-NNTÓÓ:PP, UTC (kapott: %r)' % (h, s['ts']))
        for k in ('heti_szazalek', 'fable_szazalek'):
            v = _szam(s[k])
            if v is None or not 0 <= v <= 100:
                hibak.append('%s: a `%s` 0–100 közötti szám kell (kapott: %r)' % (h, k, s[k]))
        if not s['forras'].strip():
            hibak.append('%s: üres `forras`' % h)
    return hibak


def tablak_olvas(gyoker):
    adat = os.path.join(gyoker, 'adat')
    suly, h1 = tsv_olvas(os.path.join(adat, 'keret_sulyok.tsv'), SULY_FEJ)
    mm, h2 = tsv_olvas(os.path.join(adat, 'keret_munkamappa.tsv'), MUNKAMAPPA_FEJ)
    pontok, h3 = tsv_olvas(os.path.join(adat, 'heti_keret_meres.tsv'), MERES_FEJ)
    hibak = h1 + h2 + h3 + suly_ellenoriz(suly) + munkamappa_ellenoriz(mm) + meres_ellenoriz(pontok)
    return suly, mm, pontok, hibak


# ---------------------------------------------------------------------------
# súlyozás
# ---------------------------------------------------------------------------

def modell_ar(modell, suly):
    """(sor, pontos): a modellnév leghosszabb egyező előtagú sora; ha nincs, a család neve szerinti legújabb (legelső) sor."""
    nev = (modell or '').lower().replace('.', '-')
    legjobb = None
    for s in suly:
        e = s['modell'].lower().replace('.', '-')
        if nev.startswith(e) and (legjobb is None or len(e) > len(legjobb['modell'])):
            legjobb = s
    if legjobb is not None:
        return legjobb, True
    for csalad in CSALADOK:
        if csalad in nev:
            for s in suly:
                if s['csalad'] == csalad:
                    return s, False
    return None, False


def tokenek(usage):
    """{tokenfajta: db} a `usage` mezőből; a gyorsítótár-írás 5 perces / 1 órás bontása, ha megvan."""
    u = usage or {}
    bontas = u.get('cache_creation') or {}
    c5 = bontas.get('ephemeral_5m_input_tokens')
    c1 = bontas.get('ephemeral_1h_input_tokens')
    if c5 is None and c1 is None:
        c5, c1 = u.get('cache_creation_input_tokens') or 0, 0
    return {'input': u.get('input_tokens') or 0, 'cache_5m': c5 or 0, 'cache_1h': c1 or 0,
            'cache_olvasas': u.get('cache_read_input_tokens') or 0, 'output': u.get('output_tokens') or 0}


def egyseg(usage, ar_sor):
    """Az üzenet ár-egyenértéke (USD a listaáron): a tokenfajtánkénti darabszám × ár / 1 000 000."""
    t = tokenek(usage)
    return sum(t[k] * float(ar_sor[k]) for k in TOKENFAJTAK) / 1e6


# ---------------------------------------------------------------------------
# átiratok beolvasása
# ---------------------------------------------------------------------------

def het_kezdet_ts(het):
    """A hét kezdete ISO-szövegként (`ÉÉÉÉ-HH-NNT14:00`), a `timestamp` mező előtagjához hasonlítható."""
    return '%sT%s' % (het.isoformat(), KERET_HATAR.strftime('%H:%M'))


def session_azonosito(ut):
    """A session azonosítója: a fő átirat fájlneve, vagy a `<session>/subagents/…` útvonal szülő-mappája."""
    ut = ut.replace('\\', '/')
    if '/subagents/' in ut:
        return ut.split('/subagents/')[0].rsplit('/', 1)[-1]
    return os.path.splitext(os.path.basename(ut))[0]


def atiratok(gyokerek, het):
    """A hét kezdete óta módosult átirat-fájlok (a régebbieknek nem lehet újabb üzenete)."""
    kezdet = datetime.strptime(het.isoformat(), '%Y-%m-%d') + timedelta(hours=14)
    korlat = kezdet.timestamp() - 3600
    kimenet = []
    for gy in gyokerek:
        for ut in glob.glob(os.path.join(gy, '**', '*.jsonl'), recursive=True):
            try:
                if os.path.getmtime(ut) >= korlat:
                    kimenet.append(ut)
            except OSError:
                continue
    return sorted(kimenet)


def beolvas(fajlok, het):
    """(uzenetek, meta): az üzenetek {azonosító: rekord} (deduplikálva), a session-metaadatok {session: dict}.

    Rekord: modell, usage, ts, session. Metaadat: cwd, ag, cim. A nyers sorokat nem őrzi meg."""
    kezdet = het_kezdet_ts(het)
    uzenetek, meta = {}, {}
    for ut in fajlok:
        sid = session_azonosito(ut)
        m = meta.setdefault(sid, {'cwd': None, 'ag': None, 'cim': None})
        try:
            f = open(ut, encoding='utf-8', errors='replace')
        except OSError:
            continue
        with f:
            for sor in f:
                if '"customTitle"' in sor and '"type":"custom-title"' in sor:
                    try:
                        m['cim'] = json.loads(sor).get('customTitle') or m['cim']
                    except ValueError:
                        pass
                    continue
                if '"type":"assistant"' not in sor:
                    continue
                try:
                    d = json.loads(sor)
                except ValueError:
                    continue
                msg = d.get('message') or {}
                usage = msg.get('usage')
                ts = d.get('timestamp') or ''
                if not usage or ts[:16] < kezdet or msg.get('model') in (None, '<synthetic>'):
                    continue
                if d.get('cwd') and not m['cwd']:
                    m['cwd'] = d['cwd']
                if d.get('gitBranch') and not m['ag']:
                    m['ag'] = d['gitBranch']
                kulcs = msg.get('id') or d.get('uuid')
                if not kulcs:
                    continue
                uj = {'modell': msg.get('model'), 'usage': usage, 'ts': ts, 'session': sid}
                regi = uzenetek.get(kulcs)
                # ugyanaz az üzenet több blokkra bontva is szerepelhet: a legteljesebb `usage` marad
                if regi is None or (sum(tokenek(usage).values()) > sum(tokenek(regi['usage']).values())):
                    uzenetek[kulcs] = uj
    return uzenetek, meta


# ---------------------------------------------------------------------------
# sávhoz rendelés
# ---------------------------------------------------------------------------

def ag_sav_terkep(briefek):
    """{ágnév: sav} a brief-fejlécekből (`ag` és `sav` mező), és {brief-szám: sav} az `F<nn>` ág-jelzéshez."""
    ag, szam = {}, {}
    for b in briefek:
        sav = (b.fej or {}).get('sav')
        if not sav:
            continue
        a = (b.fej.get('ag') or '').strip('"\'')
        if a:
            ag[a] = sav
        if b.szam is not None:
            szam[b.szam] = sav
    return ag, szam


def cim_sav(cim):
    m = CIM_ELOTAG.match(cim or '')
    if not m:
        return None
    return CIM_SAV.get(m.group(1).upper())


def hozzarendel(meta, munkamappak, ag_terkep):
    """(sav, honnan): a session sávja. Sorrend: kézi munkamappa-tábla → a cím előtagja → az ág briefjének `sav`-ja."""
    cwd = (meta.get('cwd') or '').replace('\\', '/')
    for s in munkamappak:
        if s['munkamappa'].replace('\\', '/').lower() in cwd.lower():
            return s['sav'], 'munkamappa-tábla'
    sav = cim_sav(meta.get('cim'))
    if sav:
        return sav, 'a session címe'
    ag = meta.get('ag') or ''
    ag_sav, szam_sav = ag_terkep
    if ag in ag_sav:
        return ag_sav[ag], 'az ág briefje'
    m = re.search(r'(?:^|/)f(\d+)(?:[-_.]|$)', ag)
    if m and int(m.group(1)) in szam_sav:
        return szam_sav[int(m.group(1))], 'az ág F-száma'
    return ISMERETLEN, 'nem rendelhető'


# ---------------------------------------------------------------------------
# összesítés és kalibrálás
# ---------------------------------------------------------------------------

def egysegek(uzenetek, suly):
    """{üzenet-kulcs: (egység, fable?, pontos?)}; az ismeretlen modell a család szerinti sort kapja, és megjelölt."""
    kimenet, ismeretlen = {}, {}
    for k, u in uzenetek.items():
        sor, pontos = modell_ar(u['modell'], suly)
        if sor is None:
            ismeretlen[u['modell']] = ismeretlen.get(u['modell'], 0) + 1
            continue
        if not pontos:
            ismeretlen[u['modell']] = ismeretlen.get(u['modell'], 0) + 1
        kimenet[k] = (egyseg(u['usage'], sor), sor['csalad'] == 'fable')
    return kimenet, ismeretlen


def kalibral(pontok, uzenetek, egys, het):
    """{'heti': szorzó|None, 'fable': szorzó|None, 'pontok': n}: a legkisebb négyzetek módszere az origón át.

    Egy pont: a `ts`-ig keletkezett üzenetek egysége (összes, illetve csak Fable) és a megadott százalék. A szorzó a
    százalék / egység. Nulla egységű (vagy 0%-os Fable) pont nem ad szorzót."""
    kezdet = het_kezdet_ts(het)
    veg = (datetime.strptime(het.isoformat(), '%Y-%m-%d') + timedelta(days=7, hours=14)).strftime('%Y-%m-%dT%H:%M')
    szamlalo = {'heti': 0.0, 'fable': 0.0}
    nevezo = {'heti': 0.0, 'fable': 0.0}
    n = 0
    for p in pontok:
        if not (kezdet <= p['ts'] < veg):
            continue
        n += 1
        osszes = sum(e for k, (e, _) in egys.items() if uzenetek[k]['ts'][:16] <= p['ts'])
        fable = sum(e for k, (e, f) in egys.items() if f and uzenetek[k]['ts'][:16] <= p['ts'])
        for kulcs, szazalek, u in (('heti', float(p['heti_szazalek']), osszes), ('fable', float(p['fable_szazalek']), fable)):
            if u > 0 and szazalek > 0:
                szamlalo[kulcs] += szazalek * u
                nevezo[kulcs] += u * u
    return {'heti': szamlalo['heti'] / nevezo['heti'] if nevezo['heti'] else None,
            'fable': szamlalo['fable'] / nevezo['fable'] if nevezo['fable'] else None, 'pontok': n}


def session_nev(sid, meta):
    m = meta.get(sid) or {}
    return m.get('cim') or m.get('ag') or sid[:8]


def osszesit(uzenetek, meta, suly, munkamappak, pontok, het, ag_terkep=None, top=3):
    """A mérés eredménye (a tesztelhető mag: nincs benne fájlolvasás)."""
    ag_terkep = ag_terkep or ({}, {})
    egys, ismeretlen_modell = egysegek(uzenetek, suly)
    sav_session = {}
    for sid, m in meta.items():
        sav_session[sid] = hozzarendel(m, munkamappak, ag_terkep)
    savok = OrderedDict((s, {'egyseg': 0.0, 'fable_egyseg': 0.0, 'uzenet': 0, 'session': {}}) for s in SAVOK + (ISMERETLEN,))
    session_egyseg = {}
    for k, (e, fable) in egys.items():
        sid = uzenetek[k]['session']
        sav = sav_session.get(sid, (ISMERETLEN, ''))[0]
        a = savok[sav]
        a['egyseg'] += e
        a['uzenet'] += 1
        if fable:
            a['fable_egyseg'] += e
        a['session'][sid] = a['session'].get(sid, 0.0) + e
        session_egyseg[sid] = session_egyseg.get(sid, 0.0) + e
    osszes = sum(a['egyseg'] for a in savok.values())
    fable_osszes = sum(a['fable_egyseg'] for a in savok.values())
    kal = kalibral(pontok, uzenetek, egys, het)
    for sav, a in savok.items():
        a['arany'] = a['egyseg'] / osszes if osszes else 0.0
        a['szazalek'] = a['egyseg'] * kal['heti'] if kal['heti'] is not None else None
        a['fable_szazalek'] = a['fable_egyseg'] * kal['fable'] if kal['fable'] is not None else None
        a['top'] = [(session_nev(sid, meta), e, sav_session[sid][1] if sid in sav_session else '')
                    for sid, e in sorted(a['session'].items(), key=lambda x: -x[1])[:top]]
    sessionok = [{'sid': sid, 'nev': session_nev(sid, meta), 'sav': sav_session.get(sid, (ISMERETLEN, ''))[0], 'egyseg': e}
                 for sid, e in sorted(session_egyseg.items(), key=lambda x: (-x[1], x[0]))]
    return {'het': het, 'sessionok': sessionok, 'savok': savok, 'osszes': osszes, 'fable_osszes': fable_osszes,
            'osszes_szazalek': osszes * kal['heti'] if kal['heti'] is not None else None,
            'fable_osszes_szazalek': fable_osszes * kal['fable'] if kal['fable'] is not None else None,
            'kalibralas': kal, 'uzenet_db': len(egys), 'session_db': len({uzenetek[k]['session'] for k in egys}),
            'ismeretlen_modell': ismeretlen_modell}


def meres(gyoker, het, gyokerek=None):
    """(eredmény, hibak): a teljes mérés; a táblák hibája esetén nincs eredmény."""
    suly, munkamappak, pontok, hibak = tablak_olvas(gyoker)
    if hibak:
        return None, hibak
    gyokerek = gyokerek or [os.path.join(os.path.expanduser('~'), '.claude', 'projects')]
    fajlok = atiratok(gyokerek, het)
    uzenetek, meta = beolvas(fajlok, het)
    ag_terkep = ag_sav_terkep(F.briefek_beolvas(gyoker))
    eredmeny = osszesit(uzenetek, meta, suly, munkamappak, pontok, het, ag_terkep)
    eredmeny['fajl_db'] = len(fajlok)
    return eredmeny, []


def szoveg(e):
    """Olvasható összesítő (a CLI kimenete)."""
    kal = e['kalibralas']
    sorok = ['hét: %s; %d üzenet, %d session, %d átirat-fájl' % (e['het'].isoformat(), e['uzenet_db'], e['session_db'], e.get('fajl_db', 0))]
    sorok.append('kalibrálás: %d pont; heti szorzó: %s; Fable szorzó: %s' % (
        kal['pontok'], 'nincs' if kal['heti'] is None else '%.4g %%/egység' % kal['heti'],
        'nincs' if kal['fable'] is None else '%.4g %%/egység' % kal['fable']))
    for sav, a in e['savok'].items():
        if not a['uzenet']:
            continue
        sz = '' if a['szazalek'] is None else ' ≈ %.1f%%' % a['szazalek']
        fz = '' if not a['fable_egyseg'] else ' (ebből Fable %.2f egység%s)' % (
            a['fable_egyseg'], '' if a['fable_szazalek'] is None else ' ≈ %.1f%%' % a['fable_szazalek'])
        sorok.append('%-13s arány %5.1f%%  %8.2f egység%s%s' % (sav, a['arany'] * 100, a['egyseg'], sz, fz))
        for nev, eg, honnan in a['top']:
            sorok.append('    - %s: %.2f egység (%s)' % (nev, eg, honnan))
    sorok.append('összesen: %.2f egység%s' % (e['osszes'], '' if e['osszes_szazalek'] is None else ' ≈ %.1f%%' % e['osszes_szazalek']))
    if e['ismeretlen_modell']:
        sorok.append('FIGYELEM: a listaárban nem szereplő modell (a család szerinti ár): %s' % e['ismeretlen_modell'])
    return '\n'.join(sorok)


# ---------------------------------------------------------------------------
# task-szintű mérés (F241 KU12.4): sessionenként és alágensenként
# ---------------------------------------------------------------------------

TASK_FEJ = ['szal', 'azonosito', 'session', 'tipus', 'szerep', 'modell', 'csucs', 'betajolas', 'osszes',
            'alagens_jelentes', 'ar_egyenertek', 'kezdet', 'veg', 'hozzarendeles']
TASK_ALAP_KI = os.path.join('naplok', 'KU12_meres', 'task_kontextus.tsv')
SZERKESZTO_ESZKOZOK = ('Edit', 'Write', 'MultiEdit', 'NotebookEdit')
ALAGENS_ESZKOZOK = ('Agent', 'Task')
KONTEXTUS_FAJTAK = ('input', 'cache_5m', 'cache_1h', 'cache_olvasas')   # amit egy hívás a modellnek lát (az output nem)
KARAKTER_PER_TOKEN = 4
CIMEK_FEJ = ['session', 'cim', 'cwd', 'ag']      # az opcionális 5. oszlop: a desktop-app `local_…` azonosítója
CIM_TASK = re.compile(r'\(\s*F?(\d+)\s+([^\s)·]+)')                 # „Gazda (241 KI16.5) · …”
AG_TASK = re.compile(r'(?:^|/)f(\d+)-([a-z]{1,3}\d+)(?:-(\d+[a-z]?))?(?=-|$)')   # claude/f241-ki16-5-… → 241 KI16.5
PROMPT_TASK = re.compile(r'\b(?:F)?(\d{2,3}) ([A-Z]{1,3}\d+(?:\.\d+)?[a-z]?)\b')   # „F241 KI16.6” (a „F241-D50” kötőjeles döntés-jelölés nem)
SZEREP_CIM = re.compile(r'^\s*([^(·:]+?)\s*(?:\(|·|:|$)')
JELENTES_AZON = re.compile(r'<tool-use-id>([^<]+)</tool-use-id>')


def _szoveg_hossz(tartalom):
    """A tool_result `content` mező szövegének hossza karakterben (szöveg vagy szövegblokkok listája)."""
    if isinstance(tartalom, str):
        return len(tartalom)
    if isinstance(tartalom, list):
        return sum(len(b.get('text') or '') if isinstance(b, dict) else len(str(b)) for b in tartalom)
    return 0


def _elso_prompt_szoveg(msg):
    """A user-üzenet szövege (a rendszer-szövegek nélkül), vagy None."""
    c = msg.get('content')
    if isinstance(c, list):
        c = '\n'.join(b.get('text') or '' for b in c if isinstance(b, dict) and b.get('type') == 'text')
    if not isinstance(c, str):
        return None
    c = c.strip()
    if not c or c.startswith('<'):
        return None
    return c[:4000]


def beolvas_egyseg(ut, het):
    """Egy átirat-fájl (session vagy alágens) mérési nyersadata; nyers szöveget nem őriz meg, csak számokat és a
    hozzárendeléshez kellő rövid mezőket.

    Üzenetenként (azonos `message.id` blokkjai egyesítve): idő, modell, a legteljesebb `usage`, az eszköznevek.
    Az alágens-jelentés: az Agent/Task hívások `tool_result`-jának karakterszáma + az ezekre érkező
    `<task-notification>` (háttér-alágens) szövege."""
    kezdet = het_kezdet_ts(het)
    ut_n = ut.replace('\\', '/')
    alagens = '/subagents/' in ut_n
    egyseg = {'ut': ut, 'sid': session_azonosito(ut), 'tipus': 'alagens' if alagens else 'session',
              'agent_id': os.path.splitext(os.path.basename(ut))[0] if alagens else None,
              'agent_tipus': None, 'cim': None, 'cwd': None, 'ag': {}, 'elso_prompt': None, 'uzenetek': [],
              'jelentes_karakter': 0}
    if alagens:
        try:
            with open(os.path.splitext(ut)[0] + '.meta.json', encoding='utf-8') as f:
                egyseg['agent_tipus'] = json.load(f).get('agentType') or None
        except (OSError, ValueError):
            pass
    uzenetek = OrderedDict()
    agent_idk, eredmeny_kar, ertesites_kar = set(), {}, {}
    try:
        f = open(ut, encoding='utf-8', errors='replace')
    except OSError:
        return egyseg
    with f:
        for sor in f:
            if '"type":"custom-title"' in sor:
                if not alagens:
                    try:
                        egyseg['cim'] = json.loads(sor).get('customTitle') or egyseg['cim']
                    except ValueError:
                        pass
                continue
            if '"type":"assistant"' in sor:
                try:
                    d = json.loads(sor)
                except ValueError:
                    continue
                msg = d.get('message') or {}
                blokkok = msg.get('content') if isinstance(msg.get('content'), list) else []
                eszkozok = set()
                for b in blokkok:
                    if isinstance(b, dict) and b.get('type') == 'tool_use':
                        eszkozok.add(b.get('name'))
                        if b.get('name') in ALAGENS_ESZKOZOK and b.get('id'):
                            agent_idk.add(b['id'])
                usage, ts = msg.get('usage'), d.get('timestamp') or ''
                if not usage or ts[:16] < kezdet or msg.get('model') in (None, '<synthetic>'):
                    continue
                if d.get('cwd') and not egyseg['cwd']:
                    egyseg['cwd'] = d['cwd']
                if d.get('gitBranch'):
                    egyseg['ag'][d['gitBranch']] = egyseg['ag'].get(d['gitBranch'], 0) + 1
                kulcs = msg.get('id') or d.get('uuid')
                if not kulcs:
                    continue
                m = uzenetek.get(kulcs)
                if m is None:
                    uzenetek[kulcs] = {'mid': kulcs, 'ts': ts, 'modell': msg.get('model'), 'usage': usage, 'eszkozok': eszkozok}
                else:
                    m['eszkozok'] |= eszkozok
                    if sum(tokenek(usage).values()) > sum(tokenek(m['usage']).values()):
                        m['usage'] = usage
                continue
            if '"type":"user"' in sor:
                if egyseg['elso_prompt'] is None or (agent_idk and '"tool_result"' in sor):
                    try:
                        d = json.loads(sor)
                    except ValueError:
                        continue
                    msg = d.get('message') or {}
                    if egyseg['elso_prompt'] is None:
                        egyseg['elso_prompt'] = _elso_prompt_szoveg(msg)
                    if agent_idk and isinstance(msg.get('content'), list):
                        for b in msg['content']:
                            if isinstance(b, dict) and b.get('type') == 'tool_result' and b.get('tool_use_id') in agent_idk:
                                eredmeny_kar[b['tool_use_id']] = _szoveg_hossz(b.get('content'))
                continue
            if agent_idk and '<task-notification>' in sor and '"queued_command"' in sor:
                try:
                    d = json.loads(sor)
                except ValueError:
                    continue
                prompt = (d.get('attachment') or {}).get('prompt')
                if isinstance(prompt, str):
                    m = JELENTES_AZON.search(prompt)
                    if m and m.group(1) in agent_idk:
                        ertesites_kar[m.group(1)] = len(prompt)
    egyseg['uzenetek'] = list(uzenetek.values())
    egyseg['jelentes_karakter'] = sum(eredmeny_kar.values()) + sum(ertesites_kar.values())
    return egyseg


def cimek_olvas(ut):
    """({session: {cim, cwd, ag}}, {alias: session}, hibak) a `--cimek` táblából (split('\\t'), fejléc nélkül;
    az 5. oszlop, ha van, a desktop-app `local_…` azonosítója). Üres vagy `None` mező hiányzónak számít."""
    if not ut:
        return {}, {}, []
    try:
        with open(ut, encoding='utf-8', newline='') as f:
            sorok = f.read().replace('\r\n', '\n').split('\n')
    except OSError as e:
        return {}, {}, ['%s: nem olvasható (%s)' % (os.path.basename(ut), e)]
    cimek, alias = {}, {}
    for sor in sorok:
        if not sor.strip() or sor.startswith('#') or sor.startswith('session\t'):
            continue
        m = sor.split('\t')
        if len(m) < 2:
            continue
        sid = m[0].strip()
        if sid.startswith('local_'):
            continue            # a desktop-azonosító önmagában nem átirat-azonosító; az 5. oszlopba kell kerülnie
        ertek = lambda i: (m[i].strip() if len(m) > i and m[i].strip() not in ('', 'None') else None)  # noqa: E731
        cimek[sid] = {'cim': ertek(1), 'cwd': ertek(2), 'ag': ertek(3)}
        if ertek(4):
            alias[ertek(4)] = sid
    return cimek, alias, []


def ismert_azonositok(gyoker):
    """((taskok, lepesek), hibak): a létező task-ok `(szal, task)` és lépések `(szal, lepes)` kulcsai az
    `adat/terv_taskok.tsv`-ből és az `adat/terv_lepesek.tsv`-ből (split('\\t'), a `#` sorok kihagyva; az első
    nem-komment sor a fejléc). A hozzárendelés csak ezekre mutathat."""
    kimenet, hibak = [], []
    for nev, oszlop in (('terv_taskok.tsv', 'task'), ('terv_lepesek.tsv', 'lepes')):
        ut = os.path.join(gyoker, 'adat', nev)
        try:
            with open(ut, encoding='utf-8', newline='') as f:
                nyers = f.read().replace('\r\n', '\n').split('\n')
        except OSError as e:
            hibak.append('%s: nem olvasható (%s)' % (nev, e))
            kimenet.append(set())
            continue
        sorok = [x for x in nyers if x.strip() and not x.startswith('#')]
        fej = sorok[0].lstrip('\ufeff').split('\t') if sorok else []
        if fej[:2] != ['szal', oszlop]:
            hibak.append('%s: a fejléc első két oszlopa nem `szal`, `%s`' % (nev, oszlop))
            kimenet.append(set())
            continue
        kimenet.append({(m[0], m[1]) for m in (x.split('\t') for x in sorok[1:]) if len(m) >= 2})
    return (kimenet[0], kimenet[1]), hibak


def _ismert_e(szal, azon, ismert, csak_task=False):
    """A `(szal, azonosito)` létező task vagy lépés-e; a `KU12.1–KU12.3` tartomány akkor, ha minden tagja az."""
    taskok, lepesek = ismert
    resz = [x for x in re.split(r'[–—]', azon) if x]
    if not resz:
        return False
    return all((szal, x) in taskok or (not csak_task and (szal, x) in lepesek) for x in resz)


def _cim_jelolt(cim, ismert):
    for m in CIM_TASK.finditer(cim or ''):
        if _ismert_e(m.group(1), m.group(2), ismert):
            return m.group(1), m.group(2)
    return None


def _ag_jelolt(agak, ismert):
    for ag in sorted(agak or {}, key=lambda a: (-agak[a], a)):
        m = AG_TASK.search(ag)
        if m:
            azon = m.group(2).upper() + ('.' + m.group(3) if m.group(3) else '')
            if _ismert_e(m.group(1), azon, ismert):
                return m.group(1), azon
    return None


def _prompt_jelolt(prompt, ismert, csak_task=False):
    for m in PROMPT_TASK.finditer((prompt or '')[:2000]):
        if _ismert_e(m.group(1), m.group(2), ismert, csak_task):
            return m.group(1), m.group(2)
    return None


def _lepes_elotag(azon):
    return re.split(r'[.–—]', azon)[0]


def task_hozzarendel(cim, agak, elso_prompt, ismert, alagens=False):
    """(szal, azonosito, honnan): csak létező lépésre vagy taskra mutat (`ismert` = (taskok, lepesek)); ha egy út
    azonosítója nem létezik, a következő útra lép.

    Session: a cím `SZÁL TASK` mintája (`cim`) → az ág neve (`ag`) → ISMERETLEN; a session első promptja vezérlő
    szöveg, a benne említett task téves lenne.
    Alágens (a `cim` és az `agak` a szülő session adata): a saját első promptjában álló, létező, pontosabb task
    (a szülőtől örökölt lépésszintű azonosítónak a finomítása, vagy ha nincs örökölt) → a szülőtől örökölt cím/ág
    (`orokolt`) → a prompt létező lépése (`prompt`) → ISMERETLEN."""
    orokolt = None
    j = _cim_jelolt(cim, ismert)
    if j:
        orokolt = j + ('cim',)
    else:
        j = _ag_jelolt(agak, ismert)
        if j:
            orokolt = j + ('ag',)
    if not alagens:
        return orokolt or (ISMERETLEN, ISMERETLEN, 'ismeretlen')
    pt = _prompt_jelolt(elso_prompt, ismert, csak_task=True)
    if pt and (orokolt is None or ((orokolt[0], orokolt[1]) not in ismert[0]        # lépés vagy tartomány, nem egy task
                                   and pt[0] == orokolt[0] and _lepes_elotag(pt[1]) == _lepes_elotag(orokolt[1]))):
        return pt[0], pt[1], 'prompt'
    if orokolt:
        return orokolt[0], orokolt[1], 'orokolt'
    pl = _prompt_jelolt(elso_prompt, ismert)
    if pl:
        return pl[0], pl[1], 'prompt'
    return ISMERETLEN, ISMERETLEN, 'ismeretlen'


def szerep_cimbol(cim):
    """A szerep a cím elejéből („Gazda (241 KI16) · …” → Gazda); ha nincs kiolvasható rövid szerep: `-`."""
    m = SZEREP_CIM.match(cim or '')
    if m:
        szerep = m.group(1).strip()
        if szerep and len(szerep) <= 30 and len(szerep.split()) <= 2:
            return szerep
    return '-'


def _tisztit(s):
    return re.sub(r'[\t\r\n]+', ' ', s or '').strip() or '-'


def _idopont(ts):
    return (ts or '')[:19] + 'Z' if ts else '-'


def task_meres(nyers, suly, cimek=None, ismert=None):
    """(sorok, statisztika): a task-szintű mérés sorai (a tesztelhető mag: nincs benne fájlolvasás).

    Az azonos `message.id` csak egyszer számít: a korábban kezdődő egység viszi (a session-elágaztatás a szülő
    üzeneteit másolja). Az alágens a szülő session címét és ágát örökli (`orokolt`), a saját első promptjában álló
    létező, pontosabb task elsőbbséget kap. A hozzárendelés csak a `ismert` = (taskok, lepesek) kulcsokra mutat
    (alapértelmezés: üres, vagyis minden ISMERETLEN). A hozzá nem rendelhető egység ISMERETLEN sor."""
    cimek = cimek or {}
    ismert = ismert or (set(), set())
    szulok = {e['sid']: e for e in nyers if e['tipus'] == 'session'}
    sorrend = sorted((e for e in nyers if e['uzenetek']),
                     key=lambda e: (min(m['ts'] for m in e['uzenetek']), e['ut']))
    lefoglalt, megosztott = set(), 0
    sorok = []
    for e in sorrend:
        sajat = [m for m in e['uzenetek'] if m['mid'] not in lefoglalt]
        megosztott += len(e['uzenetek']) - len(sajat)
        lefoglalt.update(m['mid'] for m in e['uzenetek'])
        if not sajat:
            continue
        szulo = e if e['tipus'] == 'session' else szulok.get(e['sid'], {})
        kieg = cimek.get(e['sid'], {})
        cim = szulo.get('cim') or kieg.get('cim')
        agak = dict(szulo.get('ag') or {})
        if not agak and kieg.get('ag'):
            agak = {kieg['ag']: 1}
        szal, azon, honnan = task_hozzarendel(cim, agak, e['elso_prompt'], ismert, e['tipus'] == 'alagens')
        csucs, betajolas, osszes, egyseg_ossz = 0, None, 0, 0.0
        modellek = {}
        for m in sajat:
            t = tokenek(m['usage'])
            kontextus = sum(t[k] for k in KONTEXTUS_FAJTAK)
            csucs = max(csucs, kontextus)
            if betajolas is None and any(x in SZERKESZTO_ESZKOZOK for x in m['eszkozok']):
                betajolas = kontextus
            osszes += sum(t.values())
            modellek[m['modell']] = modellek.get(m['modell'], 0) + 1
            ar, _ = modell_ar(m['modell'], suly)
            if ar is not None:
                egyseg_ossz += egyseg(m['usage'], ar)
        tipus = e['tipus']
        sor = {'szal': szal, 'azonosito': azon,
               'session': e['sid'] if tipus == 'session' else '%s/%s' % (e['sid'], e['agent_id']),
               'tipus': tipus,
               'szerep': _tisztit(szerep_cimbol(cim) if tipus == 'session' else (e['agent_tipus'] or '-')),
               'modell': _tisztit(','.join(k for k, _ in sorted(modellek.items(), key=lambda x: (-x[1], x[0])))),
               'csucs': str(csucs), 'betajolas': '-' if betajolas is None else str(betajolas), 'osszes': str(osszes),
               'alagens_jelentes': str(int(round(e['jelentes_karakter'] / KARAKTER_PER_TOKEN))),
               'ar_egyenertek': '%.4f' % egyseg_ossz,
               'kezdet': _idopont(min(m['ts'] for m in sajat)), 'veg': _idopont(max(m['ts'] for m in sajat)),
               'hozzarendeles': honnan}
        sorok.append(sor)
    sorok.sort(key=lambda s: (s['kezdet'], s['session']))
    return sorok, {'megosztott_uzenet': megosztott, 'egyseg_db': len(sorrend)}


def task_fejlec_sor(het, ts):
    return ('# GENERÁLT: eszkozok/keret_meres.py --taskok | task-szintű kontextus- és tokenmérés sessionenként és '
            'alágensenként (F241 KU12.4); csucs/betajolas/osszes/alagens_jelentes token, ar_egyenertek USD a listaáron '
            '| het=%s | ts=%s' % (het.isoformat(), ts))


def task_tsv_szoveg(sorok, het, ts):
    sorok_ki = [task_fejlec_sor(het, ts), '\t'.join(TASK_FEJ)]
    sorok_ki += ['\t'.join(s[k] for k in TASK_FEJ) for s in sorok]
    return '\n'.join(sorok_ki) + '\n'


def task_tsv_olvas(ut):
    """(sorok, het, hibak): a tárolt mérés; a `#` sorokat kihagyja, a `het=` a fejlécből."""
    try:
        with open(ut, encoding='utf-8', newline='') as f:
            nyers = f.read().replace('\r\n', '\n').split('\n')
    except OSError as e:
        return [], None, ['%s: nem olvasható (%s)' % (os.path.basename(ut), e)]
    het = None
    sorok, hibak, fejlec = [], [], None
    for i, sor in enumerate(nyers, start=1):
        if not sor.strip():
            continue
        if sor.startswith('#'):
            m = re.search(r'\bhet=(\d{4}-\d{2}-\d{2})', sor)
            if m and het is None:
                het = datetime.strptime(m.group(1), '%Y-%m-%d').date()
            continue
        mezok = sor.split('\t')
        if fejlec is None:
            if mezok != TASK_FEJ:
                return [], het, ['%s: a fejlécsor eltér (várt: %s)' % (os.path.basename(ut), '|'.join(TASK_FEJ))]
            fejlec = mezok
            continue
        if len(mezok) != len(TASK_FEJ):
            hibak.append('%s:%d: %d mező %d helyett' % (os.path.basename(ut), i, len(mezok), len(TASK_FEJ)))
            continue
        sorok.append(dict(zip(TASK_FEJ, mezok)))
    return sorok, het, hibak


def task_osszevet(tarolt, ujra):
    """[eltérések]: a tárolt és az újraszámolt sorok összevetése a `session` oszlop szerint, oszloponként."""
    t = {s['session']: s for s in tarolt}
    u = {s['session']: s for s in ujra}
    elt = []
    for k in sorted(set(t) | set(u)):
        if k not in u:
            elt.append('%s: a tárolt sor nincs az újraszámolt mérésben' % k)
        elif k not in t:
            elt.append('%s: új sor az újraszámolt mérésben (a tárolt nem tartalmazza)' % k)
        else:
            for oszlop in TASK_FEJ:
                if t[k][oszlop] != u[k][oszlop]:
                    elt.append('%s: %s tárolt=%s újraszámolt=%s' % (k, oszlop, t[k][oszlop], u[k][oszlop]))
    return elt


def valaszt_session(sid, valasztok, alias):
    """Igaz, ha a session a `--session` választók (azonosító-előtag vagy alias) között van; üres lista = mind."""
    if not valasztok:
        return True
    for v in valasztok:
        v = alias.get(v, v)
        if sid.startswith(v):
            return True
    return False


def task_beolvas(gyokerek, het, valasztok=None, cim_szuro=None, cimek=None, alias=None):
    """(nyers egységek, fájl_db): a hét átiratai; a választó és a cím-szűrő a sessionre (és alágenseire) vonatkozik."""
    alias = alias or {}
    fajlok = [ut for ut in atiratok(gyokerek, het) if valaszt_session(session_azonosito(ut), valasztok, alias)]
    nyers = [beolvas_egyseg(ut, het) for ut in fajlok]
    if cim_szuro:
        minta = re.compile(cim_szuro)
        cimek = cimek or {}
        szulo_cim = {e['sid']: (e['cim'] or (cimek.get(e['sid']) or {}).get('cim') or '') for e in nyers if e['tipus'] == 'session'}
        nyers = [e for e in nyers if minta.search(szulo_cim.get(e['sid'], ''))]
    return nyers, len(fajlok)


def task_szoveg(sorok, stat):
    """Rövid olvasható összesítő a CLI-nek (szám, nem nyers szöveg)."""
    ss = [s for s in sorok if s['tipus'] == 'session']
    aa = [s for s in sorok if s['tipus'] == 'alagens']
    ism = [s for s in sorok if s['szal'] == ISMERETLEN]
    return ('task-mérés: %d session, %d alágens, ebből ISMERETLEN: %d; közös (másolt) üzenet: %d' %
            (len(ss), len(aa), len(ism), stat['megosztott_uzenet']))


def _het_parse(szoveg):
    try:
        return datetime.strptime(szoveg, '%Y-%m-%d').date()
    except ValueError:
        return None


def task_main(a, het):
    """A `--taskok` és az `--osszevet` ága; a kilépési kód."""
    cimek, alias, hibak = cimek_olvas(a.cimek)
    valasztok = list(a.session or [])
    for v in valasztok:
        if v.startswith('local_') and v not in alias:
            hibak.append('a(z) %s `local_` azonosító nincs a --cimek tábla 5. oszlopában (nem fordítható át átirat-azonosítóra)' % v)
    suly, _mm, _pontok, tablahibak = tablak_olvas(a.gyoker)
    hibak += tablahibak
    ismert, ismert_hibak = ismert_azonositok(a.gyoker)
    hibak += ismert_hibak
    tarolt = None
    if a.osszevet:
        tarolt, tarolt_het, h = task_tsv_olvas(a.osszevet)
        hibak += h
        if tarolt_het and not a.het:
            het = tarolt_het
        valasztok = sorted({s['session'].split('/')[0] for s in tarolt})
    if hibak:
        for h in hibak:
            print('HIBA: %s' % h, file=sys.stderr)
        return 2
    gyokerek = a.gyokerek or [os.path.join(os.path.expanduser('~'), '.claude', 'projects')]
    nyers, fajl_db = task_beolvas(gyokerek, het, valasztok, a.cim_szuro, cimek, alias)
    sorok, stat = task_meres(nyers, suly, cimek, ismert)
    print('hét: %s; %d átirat-fájl; %s' % (het.isoformat(), fajl_db, task_szoveg(sorok, stat)))
    if a.osszevet:
        elt = task_osszevet(tarolt, sorok)
        for e in elt:
            print('ELTÉRÉS: %s' % e)
        print('összevetés: %d tárolt sor, %d újraszámolt sor, %d eltérés' % (len(tarolt), len(sorok), len(elt)))
        return 1 if elt else 0
    ki = a.ki or os.path.join(a.gyoker, TASK_ALAP_KI)
    os.makedirs(os.path.dirname(os.path.abspath(ki)), exist_ok=True)
    ts = datetime.now(timezone.utc).strftime('%Y-%m-%d')
    with open(ki, 'w', encoding='utf-8', newline='\n') as f:
        f.write(task_tsv_szoveg(sorok, het, ts))
    print('kiírva: %s (%d sor)' % (ki, len(sorok)))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='A heti keret fogyásának mérése sávonként a session-átiratokból.')
    ap.add_argument('--gyoker', default=REPO)
    ap.add_argument('--het', help='a hét kezdete (szombat, ÉÉÉÉ-HH-NN); alapértelmezés: a mostani hét')
    ap.add_argument('--gyokerek', nargs='*', help='az átiratok gyökérmappái (alap: ~/.claude/projects)')
    ap.add_argument('--json', help='az összesítés JSON-fájlba (a repón kívülre)')
    ap.add_argument('--taskok', action='store_true',
                    help='task-szintű mérés sessionenként és alágensenként (naplok/KU12_meres/task_kontextus.tsv)')
    ap.add_argument('--osszevet', metavar='TSV', help='a tárolt task-mérés újraszámolása és összevetése (eltérésnél 1)')
    ap.add_argument('--session', nargs='+', help='csak ezek a sessionök (azonosító-előtag, vagy `local_…` a --cimek 5. oszlopa szerint)')
    ap.add_argument('--cim-szuro', help='csak a címükre illeszkedő sessionök (reguláris kifejezés)')
    ap.add_argument('--cimek', metavar='TSV', help='tartalék cím/cwd/ág: session<TAB>cím<TAB>cwd<TAB>ág[<TAB>local_…]')
    ap.add_argument('--ki', help='a --taskok kimeneti fájlja (alap: naplok/KU12_meres/task_kontextus.tsv)')
    a = ap.parse_args(argv)
    if a.het:
        het = _het_parse(a.het)
        if het is None:
            print('HIBA: a --het alakja ÉÉÉÉ-HH-NN', file=sys.stderr)
            return 2
    else:
        import heti_beosztas as B
        het = B.het_kezdete(datetime.now(timezone.utc).replace(tzinfo=None))
    if a.taskok or a.osszevet:
        return task_main(a, het)
    e, hibak = meres(a.gyoker, het, a.gyokerek)
    if hibak:
        for h in hibak:
            print('HIBA: %s' % h, file=sys.stderr)
        return 2
    print(szoveg(e))
    if a.json:
        kiir = {'het': het.isoformat(), 'osszes': e['osszes'], 'kalibralas': e['kalibralas'],
                'savok': {s: {k: v for k, v in x.items() if k != 'session'} for s, x in e['savok'].items()}}
        with open(a.json, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(kiir, f, ensure_ascii=False, indent=1)
    return 0


if __name__ == '__main__':
    sys.exit(main())
