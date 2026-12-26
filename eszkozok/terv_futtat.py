#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
terv_futtat.py -- az `adat/terv_lepesek.tsv` feladatgráfjának futtatója: élő állapot és a szabad lépés indító mezői.

A szerkesztő, 2026-12-19, D40 („Kevesebb improvizáció. hasonló kellene mint a deepseek harness agent teams”), és a
„A KI0 a tervtáblát feladatgráfként, futtatóval együtt építse meg?” kérdésre: „Igen, futtatóval”.

A szabad lépést és az indító mezőket ez a szkript számolja (`.claude/commands/terv-futtat.md`); az élő állapot a PR-ból
és az ágból jön, nem kézi mezőből. A szkript sessiont nem indít, a táblához nem ír.

Használat:
    python eszkozok/terv_futtat.py allapot [<szál>] [--mind] [--offline] [--json]
    python eszkozok/terv_futtat.py szabad  [<szál>] [--cimzett <session-id>] [--offline] [--json] [--taskok]
    python eszkozok/terv_futtat.py brief <szál> <task>[,<task>…] [--json]
    python eszkozok/terv_futtat.py kesz <szál> <task> [--alap <ref>] [--idokorlat <mp>] [--pr N[,N]]
    python eszkozok/terv_futtat.py indulhat <szál> <task> --keret <a mai heti %> [--ut <mappa>] [--szabad-gb N]
    python eszkozok/terv_futtat.py eredmeny <mappa>

Indítási adat (`adat/terv_inditas.tsv`, SEMA 2.108): ha a szálnak van benne sora, a hibátlan sor nélküli nyitott task nem
indítható (`nem indítható: …` sor; a `brief` 1-gyel lép ki). Az `indulhat` a task állapotát (csak `nyitott`), a helyet
és a keretet nézi futás előtt (kilépés 0 / 1, okonként egy sor); a függéseket NEM nézi.

Az `eredmeny <mappa>` a task termékét méri: `<mappa>/eredmeny.tsv`, fejléc `tetel, allapot, ok, commit`; `allapot`:
`atment` / `alap_bukas` / `bukott`. Kilépés 0: van adatsor, nincs `bukott`, minden `alap_bukas` sornak van `ok`-a, a tétel
nem ismétlődik, minden sor `commit`-ja ugyanaz a 40 hexes, a repóban létező hash; különben 1, okonként egy sorral.

A szál elhagyható: alapértéke az egyetlen szál, amelynek van nem kész, nem elvetett, szerepes sora (több: felsorolás, kilépés 2).

A `szabad --taskok` gazdánként egy indítást ad (`title`, `model`, `effort`, `context`, `use_worktree`, `background` és egy legfeljebb
`inditas_fugges_or.PROMPT_MAX` karakteres `prompt`); a task élő állapota az ágból és a PR-ból jön (`fut`, `beolvadt`, gh/git hibánál
`ismeretlen`: nem szabad; a `fut` / `ismeretlen` task írható útja foglalt). Gazdánként kontextus-becslést ad (mért betájolás + a
taskok `kontextus_becsles`-e, küszöb 300k; KU12.6): csere-pontnál a gazda mezői csak az előtte álló taskokra készülnek, az utód
indítását a `--keszenlet --taskok` adja. A
`brief` a teljes task-szerződést a táblákból adja (gh és fetch nélkül); a task-tábla az egyetlen forrás (KU12.3).

A `kesz --pr N[,N]` a PR-ok diffjének uniójára és a merge-commit tiszta worktree-jére ítél (KU12.1); a `--merge SHA[,SHA]` ugyanez
gh nélkül (tesztre). A csak a main-ről behozott fájl nem számít a task írásának (`behozott_utak`), a main
behozott változtatásának visszacsinálása pedig mindig NEM (`visszacsinalt_utak`);
ami géppel nem dönthető el, arra a kiírt sor FIGYELEM-mel mutat.

Kilépési kód: 0 siker; 2 hibás argumentum, ismeretlen szál vagy hibás tábla.
Alapból csak a `szerep` mezővel bíró (gráfként kezelt) sorok látszanak; a régi sorok (üres szerep) csak `--mind`-del, és
`szabad`-ként soha. A függésszámításban minden sor látszik.
"""
import argparse
import collections
import datetime
import json
import math
import os
import re
import shlex
import shutil
import signal
import statistics
import subprocess
import sys
import tempfile

from inditas_fugges_or import PROMPT_MAX  # a start_session hook hosszkorlátja: a szám egyetlen helye

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TABLA = 'adat/terv_lepesek.tsv'
OSZLOPOK = ('szal', 'lepes', 'leiras', 'allapot', 'hivatkozas', 'sorrend', 'fugg', 'kesz_merce', 'szerep')

# a task-tábla (KU11): egy sor egy task egy tervlépésen belül; a kulcs (szal, task), a task `<lépés>.<n>`
TASK_TABLA = 'adat/terv_taskok.tsv'
TASK_OSZLOPOK = ('szal', 'task', 'leiras', 'termek', 'allapot', 'hivatkozas', 'gazda', 'modell_effort', 'indok',
                'ellenorzo', 'irhato', 'fugg', 'kontextus_becsles', 'gep_eroforras', 'vegrehajtas',
                 'tartalom')
EROFORRASOK = ('vps-lapgen', 'c-lemez')   # KU12.5: kizárólagos gép-erőforrás (`gep_eroforras`; `-`: nincs): a halmazban egy task
LAPGEN_EROFORRAS = 'vps-lapgen'           # amit egy futó `lapgen: igen` lépés foglal
CSERE_KUSZOB_K = 300                      # KU12.6: ezer token; MUNKAMENET.md „Lépéshatári átadás”, a #1365 táblája; F241-D53
MERES_TABLA = 'naplok/KU12_meres/task_kontextus.tsv'   # KU12.4: mért kontextus sessionenként (SEMA 2.107)

# Szálanként konstans: a szerkesztő jóváhagyása és a terv fájlja (új szál: új sor, a szerkesztő szavával).
SZALAK = {
    '241': {
        'idezet': 'a szerkesztő, 2026-12-19: „Igen, elfogadom” (a kiadásig vezető terv, naplok/F241_IRANYITAS.md D40)',
        'terv': 'naplok/F241_KIADASI_TERV_2026-12-19.md',
        'iranyitas': 'naplok/F241_IRANYITAS.md',   # a D-tételek helye: a lépés saját szerkesztői mondata innen jön
    },
}

# a modell_szerepek.json `ajanlott` családneve -> a start_session `model` mezőjének teljes neve
MODELL_NEVEK = {'opus': 'claude-opus-5-6', 'sonnet': 'claude-sonnet-5-6', 'haiku': 'claude-haiku-5-5'}
EFFORT_SORREND = ('low', 'medium', 'high', 'xhigh', 'max')

KESZENLET_SOR = 'Várj a kapitány jelére; addig csak olvasol. Jel: „ÁTVÉTEL”.'
KESZENLET_MAX_FUGG = 2   # a következő legfeljebb 2 merge után szabaddá váló lépés
ELETKOR_ORA = 24   # `fut` csak élő munka: a nyitott PR utolsó commitja / az ág utolsó commitja ennél frissebb; régebbi: `áll`
PR_MINTA = re.compile(r'PR\s*#(\d+)')
AG_MINTA = re.compile(r'ág\s+(claude/[\w./-]+)')
CSOPORT_MINTA = re.compile(r'ütközési csoport:\s*([A-Za-z0-9]+)')
LAPGEN_MINTA = re.compile(r'lapgen:\s*igen')
TERV_MINTA = re.compile(r'naplok/[^\s;,]*TERV[^\s;,]*\.md')


class TablaHiba(Exception):
    pass


HELY_TARTALEK_GB = 4    # `indulhat`: a task hely-igényén felül ennyi szabad hely maradjon
KERET_PLAFON = 98       # `indulhat`: a mai heti keret-százalék + a task igénye legfeljebb ennyi


# ---------------------------------------------------------------------------
# Indítási adat (SEMA 2.108): az ellenőrzés a kapuéval közös (`szabalyok.e45i_olvas`)
# ---------------------------------------------------------------------------
def _szabalyok():
    mappa = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ellenorzes')
    if mappa not in sys.path:
        sys.path.insert(0, mappa)
    import szabalyok
    return szabalyok


def inditasi_vizsgalat(gyoker):
    """{(szal, task): {...}} az indítási táblából (hiányzó tábla: {}); TablaHiba a hibás fejlécre."""
    ut = os.path.join(gyoker, 'adat', 'terv_inditas.tsv')
    if not os.path.isfile(ut):
        return {}
    v = _szabalyok().e45i_olvas(gyoker)
    if v is False:
        raise TablaHiba('a %s fejléce eltér a várttól: %s' % (_szabalyok().E45I_TABLA, ', '.join(_szabalyok().E45I_OSZLOPOK)))
    return v


def _tiltas_oka(v):
    """A hibás vagy hiányzó sor oka: a hibás mezők, illetve „nincs sor”; None, ha a sor hibátlan."""
    if v is None:
        return 'nincs sor'
    if v['hibak']:
        return ', '.join(dict.fromkeys(mezo for _, mezo, _ in v['hibak']))
    return None


def nem_indithato_sor(task, ok):
    return 'nem indítható: %s (hiányos indítási adat: %s)' % (task, ok)


def inditas_allapot(gyoker, szal):
    """({task: tiltás oka}, {task: indítási sor}) a szálra. Ha a szálnak nincs indítási sora, mindkettő üres (a szál
    viselkedése változatlan); különben a hibátlan sor nélküli nyitott task tiltott."""
    v = inditasi_vizsgalat(gyoker)
    if not any(k[0] == szal for k in v):
        return {}, {}
    tilalom, adatok = {}, {}
    for t in task_tabla_olvas(gyoker):
        if t['szal'] != szal or t['allapot'] != 'nyitott':
            continue
        sor_ = v.get((szal, t['task']))
        ok = _tiltas_oka(sor_)
        if ok is None:
            adatok[t['task']] = sor_['adat']
        else:
            tilalom[t['task']] = ok
    return tilalom, adatok


def indulhat_parancs(szal, task, gyoker, keret, ut=None, szabad_gb=None):
    """Az `indulhat <szál> <task>` parancs: hely és keret futás előtt. 0: indulhat; 1: okonként egy sor; 2: hibás hívás."""
    if not szal or not task or keret is None:
        print('Az indulhat parancs alakja: indulhat <szál> <task> --keret <a mai heti százalék>', file=sys.stderr)
        return 2
    try:
        t = next((x for x in task_tabla_olvas(gyoker) if x['szal'] == szal and x['task'] == task), None)
        if t is None or t['allapot'] != 'nyitott':
            miert = 'nincs ilyen task a task-táblában' if t is None else 'a task nem `nyitott` (%s)' % (t['allapot'] or 'üres')
            print('nem indulhat: %s %s: %s' % (szal, task, miert))
            return 1
        v = inditasi_vizsgalat(gyoker).get((szal, task))
    except TablaHiba as e:
        print('Hibás tábla: %s' % e, file=sys.stderr)
        return 2
    ok = _tiltas_oka(v)
    if ok is not None:
        print(nem_indithato_sor(task, ok))
        return 1
    hely, igeny = int(v['adat']['hely_gb']), int(v['adat']['keret_szazalek'])
    if szabad_gb is None:
        try:
            szabad_gb = shutil.disk_usage(ut or gyoker).free / 1024 ** 3
        except OSError as e:
            print('A szabad hely nem mérhető (%s): %s' % (ut or gyoker, e), file=sys.stderr)
            return 2
    okok = []
    if not szabad_gb >= hely + HELY_TARTALEK_GB:
        okok.append('kevés a hely: %.1f GB szabad, kell %d GB (%d + %d tartalék)'
                    % (szabad_gb, hely + HELY_TARTALEK_GB, hely, HELY_TARTALEK_GB))
    if not keret + igeny <= KERET_PLAFON:
        okok.append('kevés a keret: %g%% + %d%% > %d%%' % (keret, igeny, KERET_PLAFON))
    for x in okok:
        print('nem indulhat: %s %s: %s' % (szal, task, x))
    if not okok:
        print('indulhat: %s %s (hely %d GB, keret %d%%; a függéseket ez nem nézi)' % (szal, task, hely, igeny))
    return 1 if okok else 0


# ---------------------------------------------------------------------------
# Külső réteg (cserélhető a tesztben): gh és git
# ---------------------------------------------------------------------------
def _futtat(args, cwd, idokorlat=30):
    """(kilépési kód, stdout szövege) vagy None, ha a hívás nem sikerült; a kimenet bájtként, utf-8-ként dekódolva."""
    try:
        p = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=idokorlat)
    except (OSError, subprocess.SubprocessError):
        return None
    return p.returncode, p.stdout.decode('utf-8', errors='replace')


def gh_pr_allapot(szam, gyoker=GYOKER):
    """{'state', 'mergedAt', 'commits', 'updatedAt'} vagy None (a hívás hibázott)."""
    r = _futtat(['gh', 'pr', 'view', str(szam), '--json', 'state,mergedAt,commits,updatedAt'], gyoker)
    if r is None or r[0] != 0:
        return None
    try:
        adat = json.loads(r[1])
    except ValueError:
        return None
    return adat if isinstance(adat, dict) else None


def gh_pr_cel(szam, gyoker=GYOKER):
    """{'state', 'mergeCommit', 'headRefOid'} vagy None (a hívás hibázott)."""
    r = _futtat(['gh', 'pr', 'view', str(szam), '--json', 'state,mergeCommit,headRefOid'], gyoker)
    if r is None or r[0] != 0:
        return None
    try:
        adat = json.loads(r[1])
    except ValueError:
        return None
    return adat if isinstance(adat, dict) else None


def gh_beolvadt_prok(ag, gyoker=GYOKER):
    """Az ág fejű, beolvadt PR-ok [{'number', 'headRefOid'}] listája; None, ha a hívás hibázott."""
    r = _futtat(['gh', 'pr', 'list', '--head', ag, '--state', 'merged', '--json', 'number,headRefOid'], gyoker)
    if r is None or r[0] != 0:
        return None
    try:
        return [{'number': int(x['number']), 'headRefOid': x.get('headRefOid') or ''} for x in json.loads(r[1])]
    except (ValueError, KeyError, TypeError):
        return None


def _gh_pr_lista(szuro, gyoker):
    """`gh pr list --state all` a szűrővel: [{'number', 'state', 'headRefName', 'mergedAt'}]; None, ha a hívás hibázott."""
    r = _futtat(['gh', 'pr', 'list', '--state', 'all', '--json', 'number,state,headRefName,mergedAt'] + szuro, gyoker, idokorlat=60)
    if r is None or r[0] != 0:
        return None
    try:
        return [dict(x, number=int(x['number'])) for x in json.loads(r[1])]
    except (ValueError, KeyError, TypeError):
        return None


def gh_task_prok(gyoker=GYOKER):
    """A legutóbbi 300 PR egyetlen hívásban (gyorsító); ami ebből kimarad, azt ágonként a `gh_ag_prok` pótolja."""
    return _gh_pr_lista(['--limit', '300'], gyoker)


def gh_ag_prok(ag, gyoker=GYOKER):
    """Az ág fejű összes PR; None, ha a hívás hibázott."""
    return _gh_pr_lista(['--head', ag], gyoker)


def ag_lista_mind(gyoker=GYOKER):
    """A távoli (origin) és a helyi ágak [{'nev', 'utolso'}] egyetlen `git for-each-ref` hívással; None, ha a hívás hibázott."""
    r = _futtat(['git', 'for-each-ref', '--format=%(refname)%09%(committerdate:iso-strict)', 'refs/remotes/origin', 'refs/heads'], gyoker)
    if r is None or r[0] != 0:
        return None
    ki = []
    for sor_ in r[1].replace('\r\n', '\n').split('\n'):
        ref, _, datum = sor_.partition('\t')
        for elotag in ('refs/remotes/origin/', 'refs/heads/'):
            if ref.startswith(elotag):
                ki.append({'nev': ref[len(elotag):], 'utolso': _ido(datum.strip())})
    return ki


def ag_info(ag, gyoker=GYOKER):
    """{'van', 'pusholt', 'utolso', 'beolvadt', 'fej'}; None, ha a vizsgálat nem sikerült."""
    for ref, pusholt in (('refs/remotes/origin/%s' % ag, True), ('refs/heads/%s' % ag, False)):
        v = _futtat(['git', 'rev-parse', '--verify', '-q', ref], gyoker)
        if v is None:
            return None
        if v[0] != 0:
            continue
        fejsha = _futtat(['git', 'rev-parse', ref], gyoker)
        fej_ = fejsha[1].strip() if fejsha and fejsha[0] == 0 else None
        t = _futtat(['git', 'log', '-1', '--format=%cI', ref], gyoker)
        utolso = _ido(t[1].strip()) if t and t[0] == 0 else None
        o = _futtat(['git', 'merge-base', '--is-ancestor', ref, 'origin/main'], gyoker)
        beolvadt = None if o is None or o[0] not in (0, 1) else o[0] == 0
        if beolvadt:
            # álpozitív ellen: a friss, commit nélküli ág feje a main első-szülő láncán áll; a PR-merge-dzsel beolvadté nem
            # (az a merge-commit második szülője)
            fej = _futtat(['git', 'rev-parse', ref], gyoker)
            lanc = _futtat(['git', 'rev-list', '--first-parent', 'origin/main'], gyoker)
            if fej is None or lanc is None or fej[0] != 0 or lanc[0] != 0:
                beolvadt = None
            elif fej[1].strip() in lanc[1].split():
                beolvadt = False
        return {'van': True, 'pusholt': pusholt, 'utolso': utolso, 'beolvadt': beolvadt, 'fej': fej_}
    return {'van': False, 'pusholt': False, 'utolso': None, 'beolvadt': None, 'fej': None}


def _ido(szoveg):
    try:
        d = datetime.datetime.fromisoformat((szoveg or '').replace('Z', '+00:00'))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)


def fetch_origin(gyoker=GYOKER):
    r = _futtat(['git', 'fetch', '-q', 'origin'], gyoker, idokorlat=120)
    return r is not None and r[0] == 0


def main_hash(gyoker=GYOKER):
    r = _futtat(['git', 'rev-parse', '--short', 'origin/main'], gyoker)
    return r[1].strip() if r and r[0] == 0 and r[1].strip() else None


# ---------------------------------------------------------------------------
# Tábla és szerepek
# ---------------------------------------------------------------------------
def tabla_olvas(gyoker):
    """[{oszlop: érték}] fejléc szerint; split('\\t'), nem csv. TablaHiba a hibás táblára."""
    ut = os.path.join(gyoker, *TABLA.split('/'))
    if not os.path.isfile(ut):
        raise TablaHiba('hiányzik a tábla: %s' % TABLA)
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = [x for x in f.read().replace('\r\n', '\n').split('\n') if x and not x.startswith('#')]
    if not sorok or tuple(sorok[0].split('\t')) != OSZLOPOK:
        raise TablaHiba('a %s fejléce eltér a várttól: %s' % (TABLA, ', '.join(OSZLOPOK)))
    ki = []
    for x in sorok[1:]:
        m = x.split('\t')
        m += [''] * (len(OSZLOPOK) - len(m))
        ki.append({k: v.strip() for k, v in zip(OSZLOPOK, m)})
    return ki


def nyitott_szalak(gyoker):
    """A szálak (rendezve), amelyeknek van nem kész, nem elvetett sora nem üres `szerep`-pel (a táblai állapot szerint)."""
    return sorted({s['szal'] for s in tabla_olvas(gyoker) if s['szerep'] and s['allapot'] not in ('kesz', 'elvetve')})


def szerepek_olvas(gyoker):
    ut = os.path.join(gyoker, 'eszkozok', 'modell_szerepek.json')
    try:
        with open(ut, encoding='utf-8') as f:
            return json.load(f).get('szerepek', [])
    except (OSError, ValueError):
        return []


SZERZODES_TABLA = 'adat/szerep_szerzodesek.tsv'
SZERZODES_OSZLOPOK = ('szerep', 'modell', 'effort', 'bemenet', 'kimenet', 'tilos', 'jelent', 'hivatkozas')


def szerzodesek_olvas(gyoker):
    """({szerepnév: sor}, a közös `*` sor); hiányzó fájl: ({}, None). TablaHiba a hibás fejlécre. split('\t'), nem csv."""
    ut = os.path.join(gyoker, *SZERZODES_TABLA.split('/'))
    if not os.path.isfile(ut):
        return {}, None
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = [x for x in f.read().replace('\r\n', '\n').split('\n') if x and not x.startswith('#')]
    if not sorok or tuple(sorok[0].split('\t')) != SZERZODES_OSZLOPOK:
        raise TablaHiba('a %s fejléce eltér a várttól: %s' % (SZERZODES_TABLA, ', '.join(SZERZODES_OSZLOPOK)))
    ki = {}
    for x in sorok[1:]:
        m = x.split('\t')
        m += [''] * (len(SZERZODES_OSZLOPOK) - len(m))
        sor_ = {k: v.strip() for k, v in zip(SZERZODES_OSZLOPOK, m)}
        ki[sor_['szerep']] = sor_
    kozos = ki.pop('*', None)
    return ki, kozos


def szerzodes_a_szerephez(szerep, szerzodesek, szerepek):
    """A tervtábla `szerep` értékéhez tartozó szerződéssor: névegyezés, különben a `modell_szerepek.json` kulcsszavain át."""
    if szerep in szerzodesek:
        return szerzodesek[szerep]
    sz = szerep_sor(szerep, szerepek)
    if sz is None:
        return None
    for nev, sor_ in szerzodesek.items():
        if any(szerep_sor(w, szerepek) is sz for w in nev.split()):
            return sor_
    return None


def elso_szo(ertek):
    """A mező első szava kisbetűvel: `opus, codex` -> `opus`; `medium (tervező lépésnél high)` -> `medium`."""
    m = re.match(r'[\w-]+', (ertek or '').strip().lower())
    return m.group(0) if m else ''


def szerzodes_elteresek(szerzodesek, szerepek, csak=None):
    """Figyelmeztetések: a szerződés `modell`-je eltér a `modell_szerepek.json` `ajanlott[0]`-jától (a json az egyetlen hely), vagy az
    `effort` a json `effort_min`-je alatt van (a futtató a magasabbat írja ki)."""
    ki = []
    for nev, sor_ in sorted(szerzodesek.items()):
        if csak is not None and nev not in csak:
            continue
        sz = szerep_sor(nev, szerepek) or next((x for x in (szerep_sor(w, szerepek) for w in nev.split()) if x), None)
        if not sz:
            continue
        modell = elso_szo(sor_['modell'])
        if modell and modell != sz.get('ajanlott', [''])[0]:
            ki.append('a(z) %s szerződés modellje (%s) eltér a modell_szerepek.json-tól (%s)' % (nev, modell, sz['ajanlott'][0]))
        minimum, ef = sz.get('effort_min'), elso_szo(sor_['effort'])
        if minimum in EFFORT_SORREND and ef in EFFORT_SORREND and EFFORT_SORREND.index(ef) < EFFORT_SORREND.index(minimum):
            ki.append('a(z) %s szerződés effortja (%s) a modell_szerepek.json effort_min-je (%s) alatt van: a %s érvényes' % (nev, ef, minimum, minimum))
    return ki


def szerzodes_sorok(szerep, szerz, kozos):
    """A prompt `Szerződés (<szerep>):` blokkja (a `/gazda-indit` Feladat-sora után); üres lista, ha nincs szerződés."""
    if not szerz:
        return []
    ki = ['Szerződés (%s):' % szerep]
    for cimke, kulcs in (('Bemenet', 'bemenet'), ('Kimenet (kész)', 'kimenet'), ('Tilos', 'tilos'), ('Jelent', 'jelent'), ('Hivatkozás', 'hivatkozas')):
        if szerz.get(kulcs):
            ki.append('- %s: %s' % (cimke, szerz[kulcs]))
    if kozos and kozos.get('kimenet'):
        ki.append('- Közös: %s' % re.sub(r'^közös:\s*', '', kozos['kimenet']))
    return ki


def szerep_sor(szerep, szerepek):
    """A `modell_szerepek.json` sora a tábla `szerep` mezőjére (kulcsszó-egyezés); None, ha nincs."""
    for sz in szerepek:
        if szerep.lower() in [k.lower() for k in sz.get('kulcsszavak', [])]:
            return sz
    return None


# ---------------------------------------------------------------------------
# Állapotszámítás
# ---------------------------------------------------------------------------
class Futtato:
    def __init__(self, gyoker, szal, offline=False, gh=None, ag=None, ghlista=None, most=None, taskpr=None, taskag=None,
                 taskagpr=None):
        self.gyoker = gyoker
        self.szal = szal
        self.offline = offline
        self._gh = gh or (lambda n: gh_pr_allapot(n, gyoker))
        self._ag = ag or (lambda a: ag_info(a, gyoker))
        self._ghlista = ghlista or (lambda a: gh_beolvadt_prok(a, gyoker))
        self._taskpr = taskpr or (lambda: gh_task_prok(gyoker))
        self._taskag = taskag or (lambda: ag_lista_mind(gyoker))
        self._taskagpr = taskagpr or (lambda a: gh_ag_prok(a, gyoker))
        self._task_gyorsitotar = {}
        self._meres_gyorsitotar = None
        self.most = most or datetime.datetime.now(datetime.timezone.utc)
        self._lista_gyorsitotar = {}
        self.figyelmeztetesek = []
        if offline:
            self.figyelmeztetesek.append('offline mód: a PR- és ágállapot ismeretlen, a lépések a táblai állapot szerint számítanak')
        self._pr_gyorsitotar = {}
        self._ag_gyorsitotar = {}
        self._allapot = {}
        sorok = tabla_olvas(gyoker)
        self.sorok = [s for s in sorok if s['szal'] == szal]
        if not self.sorok:
            raise TablaHiba('a(z) %s szálnak nincs sora a %s-ben' % (szal, TABLA))
        self.sor_szerint = {s['lepes']: s for s in self.sorok}
        self.tilalmak, self.inditas = inditas_allapot(gyoker, szal)

    # --- élő lekérdezések (egyszer lépésenként / PR-onként) ---
    def pr(self, szam):
        if self.offline:
            return None
        if szam not in self._pr_gyorsitotar:
            adat = self._gh(szam)
            if adat is None:
                self.figyelmeztetesek.append('a gh-hívás hibázott a PR #%s-nél: az állapota ismeretlen' % szam)
            self._pr_gyorsitotar[szam] = adat
        return self._pr_gyorsitotar[szam]

    def ag(self, nev):
        if self.offline:
            return None
        if nev not in self._ag_gyorsitotar:
            v = self._ag(nev)   # ag_info szótár vagy None
            if v is None:
                self.figyelmeztetesek.append('az ág (%s) vizsgálata nem sikerült: az állapota ismeretlen' % nev)
            self._ag_gyorsitotar[nev] = v
        return self._ag_gyorsitotar[nev]

    def beolvadt_prok(self, nev):
        if self.offline:
            return None
        if nev not in self._lista_gyorsitotar:
            v = self._ghlista(nev)
            if v is None:
                self.figyelmeztetesek.append('a gh pr list hibázott az ágnál (%s): a beolvadása PR-ból ismeretlen' % nev)
            self._lista_gyorsitotar[nev] = v
        return self._lista_gyorsitotar[nev]

    def friss(self, ido):
        """True, ha az idő ELETKOR_ORA-n belüli (ismeretlen idő: friss, mert nem állíthatjuk, hogy áll)."""
        return ido is None or (self.most - ido) <= datetime.timedelta(hours=ELETKOR_ORA)

    def _pr_utolso_commit(self, adat):
        commitok = adat.get('commits') or []
        ido = _ido(commitok[-1].get('committedDate')) if commitok else None
        return ido or _ido(adat.get('updatedAt'))

    def _ismeretlen(self, prs, ag_nev):
        if self.offline:
            ok = 'offline'
        else:
            ok = 'gh-hiba' if prs else 'git/gh-hiba'
        mit = ', '.join('PR #%s' % n for n in prs) if prs else 'ág %s' % ag_nev
        return {'kod': 'ismeretlen', 'szoveg': 'ismeretlen (%s: %s)' % (ok, mit), 'reszlet': mit}

    def _ag_munka(self, ag_nev, info, megjegyzes=''):
        kod = 'fut' if self.friss(info.get('utolso')) else 'all'
        return {'kod': kod, 'szoveg': '%s (ág %s%s)' % ('fut' if kod == 'fut' else 'áll', ag_nev, megjegyzes), 'reszlet': 'ág %s' % ag_nev}

    def elo(self, prs, ag_nev):
        """Az élő munka: None, vagy {'kod': kesz|fut|all|lezart|ismeretlen, 'szoveg', 'reszlet'}.
        Ismeretlen (offline, gh/git hiba): a lépés nem lehet szabad."""
        if prs:
            adatok = [(n, self.pr(n)) for n in prs]
            if any(a is None for _, a in adatok):
                return self._ismeretlen(prs, None)
            nyitott = [(n, a) for n, a in adatok if a.get('state') == 'OPEN']
            if nyitott:
                r = ', '.join('PR #%s' % n for n, _ in nyitott)
                frissek = [self._pr_utolso_commit(a) for _, a in nyitott]
                kod = 'fut' if any(self.friss(i) for i in frissek) else 'all'
                return {'kod': kod, 'szoveg': '%s (%s)' % ('fut' if kod == 'fut' else 'áll', r), 'reszlet': r}
            beolvadt = [n for n, a in adatok if a.get('state') == 'MERGED']
            if beolvadt:   # a merge nélkül lezárt PR nem tartja vissza: legalább egy MERGED, és nincs nyitott
                r = ', '.join('PR #%s MERGED' % n for n in beolvadt)
                return {'kod': 'kesz', 'szoveg': 'kész (élő: %s)' % r, 'reszlet': r}
            lezart = [n for n, a in adatok if a.get('state') == 'CLOSED']
            if lezart:
                r = ', '.join('PR #%s lezárva merge nélkül' % n for n in lezart)
                return {'kod': 'lezart', 'szoveg': 'vár (%s)' % r, 'reszlet': r}
            return None
        if ag_nev:
            lista = self.beolvadt_prok(ag_nev)   # [{'number', 'headRefOid'}] vagy None
            info = self.ag(ag_nev)
            if info is not None and info.get('van') and info.get('beolvadt'):
                r = 'ág %s beolvadt az origin/main-be' % ag_nev
                return {'kod': 'kesz', 'szoveg': 'kész (élő: %s)' % r, 'reszlet': r}
            if lista:
                r = ', '.join('PR #%s MERGED' % d['number'] for d in lista)
                if info is None:
                    return self._ismeretlen(None, ag_nev)
                if not info.get('van'):
                    return {'kod': 'kesz', 'szoveg': 'kész (élő: %s)' % r, 'reszlet': r}
                oidek = {d['headRefOid'] for d in lista if d.get('headRefOid')}
                fej = info.get('fej')
                if fej is None or not oidek or fej in oidek:
                    return {'kod': 'kesz', 'szoveg': 'kész (élő: %s)' % r, 'reszlet': r}
                return self._ag_munka(ag_nev, info, ', a %s után újabb, be nem olvadt commit' % r)
            if lista is None or info is None:
                return self._ismeretlen(None, ag_nev)
            if info.get('van'):
                return self._ag_munka(ag_nev, info)
        return None

    # --- a task élő állapota (KU12.3): az ágból és a PR-ból, egy-egy hívással ---
    def _egyszer(self, kulcs, hivas, hiba):
        if kulcs not in self._task_gyorsitotar:
            v = hivas()
            if v is None:
                self.figyelmeztetesek.append(hiba)
            self._task_gyorsitotar[kulcs] = v
        return self._task_gyorsitotar[kulcs]

    def task_elo(self, task):
        """None, vagy {'kod': 'fut'|'beolvadt'|'ismeretlen', 'reszlet'}. A task ága a `task_ag_elotag`, utána `-` vagy a név vége.
        Sorrend: nyitott PR, beolvadt PR, PR nélkül friss ág; egyébként (és offline) None: a táblai állapot érvényes.
        gh/git hiba: `ismeretlen` (nem szabad). A létező task-ág, amelyhez a PR-listában nincs PR, ágonként kérdez rá."""
        if self.offline:
            return None
        elotag = task_ag_elotag(self.szal, task)

        def illik(nev):
            return nev == elotag or nev.startswith(elotag + '-')

        prok = self._egyszer('pr', self._taskpr, 'a gh pr list hibázott: a taskok PR-állapota ismeretlen')
        agak = self._egyszer('ag', self._taskag, 'a git for-each-ref hibázott: a taskok ágállapota ismeretlen')
        if prok is None or agak is None:
            mi = '/'.join(n for n, v in (('gh', prok), ('git', agak)) if v is None)
            return {'kod': 'ismeretlen', 'reszlet': '%s-hiba' % mi}
        prok = [p for p in prok if illik(p.get('headRefName') or '')]
        sajat = [a for a in agak if illik(a['nev'])]
        for nev in sorted({a['nev'] for a in sajat} - {p.get('headRefName') for p in prok}):
            potlas = self._egyszer('pr ' + nev, lambda: self._taskagpr(nev),
                                   'a gh pr list hibázott az ágnál (%s): a task PR-állapota ismeretlen' % nev)
            if potlas is None:
                return {'kod': 'ismeretlen', 'reszlet': 'gh-hiba: ág %s' % nev}
            prok += potlas
        nyitott = sorted(p['number'] for p in prok if p.get('state') == 'OPEN')
        if nyitott:
            return {'kod': 'fut', 'reszlet': 'PR %s' % ', '.join('#%s' % n for n in nyitott)}
        beolvadt = sorted(p['number'] for p in prok if p.get('state') == 'MERGED')
        if beolvadt:
            return {'kod': 'beolvadt', 'reszlet': 'PR %s; kesz --pr %s' % (', '.join('#%s' % n for n in beolvadt), ','.join(str(n) for n in beolvadt))}
        if any(self.friss(a['utolso']) for a in sajat):
            return {'kod': 'fut', 'reszlet': 'ág, PR nélkül'}
        return None

    # --- foglalt gép-erőforrások (KU12.5) ---
    def eroforras_foglalok(self, tabla, kiveve=()):
        """{erőforrás: foglaló}: a szál élő `fut` / `ismeretlen` taskjai és a futó `lapgen: igen` lépések (vps-lapgen).
        A `kiveve` lépések (a task saját lépése; készenlétben a várt függései is) taskjai, illetve lépése nem foglal."""
        ki = {}
        for t in tabla:
            r = t['gep_eroforras']
            if t['szal'] != self.szal or t['allapot'] != 'nyitott' or r not in EROFORRASOK or r in ki or _task_lepese(t['task']) in kiveve:
                continue
            e = self.task_elo(t['task'])
            if e and e['kod'] in ('fut', 'ismeretlen'):
                ki[r] = t['task']
        for s in self.sorok:
            if (s['lepes'] not in kiveve and LAPGEN_MINTA.search(s['kesz_merce'])
                    and self.allapot(s['lepes'])['kod'] in ('fut', 'ismeretlen')):
                ki.setdefault(LAPGEN_EROFORRAS, s['lepes'])
        return ki

    # --- egy lépés állapota ---
    def allapot(self, lepes, verem=()):
        if lepes in self._allapot:
            return self._allapot[lepes]
        s = self.sor_szerint[lepes]
        ki = self._szamol(s, verem + (lepes,))
        self._allapot[lepes] = ki
        return ki

    def _szamol(self, s, verem):
        lepes = s['lepes']

        def ered(kod, szoveg, reszlet=''):
            return {'kod': kod, 'szoveg': szoveg, 'reszlet': reszlet}

        prs = PR_MINTA.findall(s['hivatkozas'])
        if s['allapot'] == 'kesz':
            return ered('kesz', 'kész', ', '.join('PR #%s' % n for n in prs) or 'tábla')
        if s['allapot'] == 'elvetve':
            return ered('elvetve', 'elvetve', 'tábla')
        m = AG_MINTA.search(s['hivatkozas'])
        elo = self.elo(prs, m.group(1).rstrip('.') if (m and not prs) else None)
        # 1. táblai / élő kész
        if elo and elo['kod'] == 'kesz':
            return ered('kesz', elo['szoveg'], elo['reszlet'])
        # 2. függés: a hiányzó előfeltétel vár-t ad, a PR/ág csak megjegyzés
        hianyzo = []
        for f in [x.strip() for x in s['fugg'].split(',') if x.strip()]:
            if f in verem or f not in self.sor_szerint:
                hianyzo.append(f)   # kör vagy nem létező: nem teljesült (az E45 HIBA)
            elif self.allapot(f, verem)['kod'] != 'kesz':
                hianyzo.append(f)
        if hianyzo:
            jegyzet = ''
            if elo and elo['kod'] in ('fut', 'all'):
                jegyzet = ' — %s%s' % (elo['reszlet'], ' nyitott' if elo['reszlet'].startswith('PR') else '')
            elif elo and elo['kod'] == 'lezart':
                jegyzet = ' — %s' % elo['reszlet']
            return ered('var', 'vár (%s)%s' % (', '.join(hianyzo), jegyzet), ', '.join(hianyzo))
        # 3. fut / áll / lezárt PR
        if elo:
            return ered(elo['kod'] if elo['kod'] != 'lezart' else 'var', elo['szoveg'], elo['reszlet'])   # fut / áll / vár / ismeretlen
        if s['szerep'] == 'szerkesztő':
            return ered('szerkeszto', 'szerkesztői döntésre vár')
        return ered('szabad', 'szabad')

    def szamol_mind(self):
        """Minden lépés állapota előre (a gh/git-figyelmeztetések a kimenet elejére kerülnek)."""
        for s in self.sorok:
            self.allapot(s['lepes'])

    def meres(self):
        """A mérés-tábla sorai, futásonként egyszer olvasva."""
        if self._meres_gyorsitotar is None:
            self._meres_gyorsitotar = meres_olvas(self.gyoker)
        return self._meres_gyorsitotar

    # --- nézetek ---
    def lathato(self, mind=False):
        return [s for s in self.sorok if mind or s['szerep']]

    def keszenleti(self):
        """Azok a (gazda/kódoló stb.) lépések, amelyeknek legfeljebb KESZENLET_MAX_FUGG nem kész függése van, és mind `fut` állapotú."""
        ki = []
        for s in self.lathato():
            if self.allapot(s['lepes'])['kod'] != 'var' or s['szerep'] in ('szerkesztő', 'orkesztrátor'):
                continue
            nemkesz = [x.strip() for x in s['fugg'].split(',') if x.strip() and self.allapot(x.strip())['kod'] != 'kesz']
            if nemkesz and len(nemkesz) <= KESZENLET_MAX_FUGG and all(self.allapot(x)['kod'] == 'fut' for x in nemkesz):
                ki.append(s)
        return ki

    def fugg_szoveg(self, s):
        elemek = []
        for f in [x.strip() for x in s['fugg'].split(',') if x.strip()]:
            if f in self.sor_szerint:
                a = self.allapot(f)
                if a['kod'] == 'kesz':
                    elemek.append('%s kész (%s)' % (f, _tisztit(a['reszlet'])) if a['reszlet'] else '%s kész' % f)
                else:
                    elemek.append('%s %s' % (f, _tisztit(a['szoveg'])))
            else:
                elemek.append('%s (nem létező)' % f)
        return ', '.join(elemek) or 'semmi'

    def utkozik_szoveg(self, s):
        m = CSOPORT_MINTA.search(s['kesz_merce'])
        if not m:
            return 'nem'
        csoport = m.group(1)
        elemek = []
        for t in self.sorok:
            if t is s or t['lepes'] == s['lepes']:
                continue
            tm = CSOPORT_MINTA.search(t['kesz_merce'])
            if not tm or tm.group(1) != csoport:
                continue
            a = self.allapot(t['lepes'])
            if a['kod'] in ('kesz', 'elvetve'):
                continue
            nev = {'ismeretlen': 'ismeretlen', 'fut': 'fut', 'all': 'áll', 'var': 'vár', 'szabad': 'szabad', 'szerkeszto': 'szerkesztői döntésre vár'}[a['kod']]
            elemek.append('%s (%s%s)' % (t['lepes'], nev, ', ' + _tisztit(a['reszlet']) if a['kod'] in ('fut', 'all') and a['reszlet'] else ''))
        return '%s-csoport: %s' % (csoport, ', '.join(elemek)) if elemek else 'nem'


def _tisztit(szoveg):
    """A Függés-sor tag-regexei miatt: nincs benne `;`, `<`, `>`."""
    return szoveg.replace(';', ',').replace('<', '').replace('>', '')


def elso_mondat(szoveg, max_hossz=120):
    """Az első mondat; mondatvég: `. ` (ha nem számjegy áll előtte), `!`, `?`; ha nincs max_hossz-on belül, szóhatáron vág „…”-lal."""
    m = re.search(r'(?:(?<!\d)\.|[!?])(\s|$)', szoveg)
    s = szoveg[:m.start() + 1] if m else szoveg
    s = s.replace('|', '/')
    if len(s) <= max_hossz:
        return s
    vagott = s[:max_hossz - 1]
    if ' ' in vagott:
        vagott = vagott.rsplit(' ', 1)[0]
    return vagott.rstrip(' ,;:') + '…'


# ---------------------------------------------------------------------------
# Task-tábla (KU11): a lépésen belül párhuzamosan indítható taskok
# ---------------------------------------------------------------------------
def task_tabla_olvas(gyoker):
    """[{oszlop: érték}] a task-táblából; hiányzó fájl: [] (nincs task). TablaHiba a hibás fejlécre. split('\\t'), nem csv."""
    ut = os.path.join(gyoker, *TASK_TABLA.split('/'))
    if not os.path.isfile(ut):
        return []
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = [x for x in f.read().replace('\r\n', '\n').split('\n') if x and not x.startswith('#')]
    if not sorok or tuple(sorok[0].split('\t')) != TASK_OSZLOPOK:
        raise TablaHiba('a %s fejléce eltér a várttól: %s' % (TASK_TABLA, ', '.join(TASK_OSZLOPOK)))
    ki = []
    for x in sorok[1:]:
        m = x.split('\t')
        m += [''] * (len(TASK_OSZLOPOK) - len(m))
        ki.append({k: v.strip() for k, v in zip(TASK_OSZLOPOK, m)})
    return ki


def _ut_lista(ertek):
    """A vesszős mező elemei (üres részek nélkül): írható útvonalak vagy task-azonosítók."""
    return [x.strip() for x in (ertek or '').split(',') if x.strip()]


def _ut_fedi(ut, elem):
    """True, ha az elem (írható út vagy /-re végződő mappa) fedi az ut útvonalat."""
    return ut == elem or (elem.endswith('/') and ut.startswith(elem))


def _ut_atfed(a, b):
    """Két írható út átfedése: azonos út vagy mappa-előtag bármelyik irányban."""
    return _ut_fedi(a, b) or _ut_fedi(b, a)


def _task_lepese(task):
    """A lépés.n alakú task lépésrésze; None, ha az alak más."""
    m = re.match(r'^(.+)\.(\d+)$', task or '')
    return m.group(1) if m else None


def _task_atfed(a, b):
    """Két task-sor írható útjainak átfedése."""
    return any(_ut_atfed(u, v) for u in _ut_lista(a['irhato']) for v in _ut_lista(b['irhato']))


def task_halmaz(tabla, szal, lepes, elo=None, foglaltak=None, tilalmak=None):
    """A lépés taskjainak {'szabad', 'var', 'kesz'} képe és a lépés task-sorai; None, ha a lépésnek nincs taskja.

    Egy nyitott task akkor szabad, ha minden fugg-je kesz (másik lépés taskja is lehet). A szabad taskokból a tábla
    sorrendjében, mohón épül a párhuzam-halmaz: a task bekerül, ha az írható útjai nem fedik a már bent lévőkét;
    különben átfedés: <task>. A kesz taskok a kesz listába kerülnek, az elvetve taskok sehol nem szerepelnek.
    Az `elo` ({task: task_elo}) `fut` / `ismeretlen` taskjainak írható útja foglalt: a vele átfedő, nem élő szabad task
    a var-ba kerül (átfedés: <task> (fut)).
    KU12.5: kizárólagos erőforrásból (`gep_eroforras`) egy task kerül a halmazba; a `foglaltak` ({erőforrás: foglaló}:
    futó task vagy `lapgen: igen` lépés) és a lépés élő taskjai által tartott erőforrás nem adható ki: erőforrás <e> (<foglaló>).
    A `tilalmak` ({task: ok}, hiányos indítási adat) nem élő taskja sem a halmazba, sem a var-ba nem kerül: a 'tiltott'
    kulcsba (csak ha van ilyen)."""
    sorok = [t for t in tabla if t['szal'] == szal and _task_lepese(t['task']) == lepes]
    if not sorok or all(t['allapot'] == 'elvetve' for t in sorok):
        return None   # nincs task, vagy minden taskja `elvetve`: a lépés úgy jelenik meg, mintha nem volna taskja
    allapot = {(t['szal'], t['task']): t['allapot'] for t in tabla}
    elo = elo or {}
    foglalt = _foglalt_taskok(sorok, elo)
    tartja = _eroforras_tartok(foglaltak, foglalt)
    szabad, var, kesz, bent, tiltott = [], {}, [], [], {}
    for t in sorok:
        if t['allapot'] == 'elvetve':
            continue
        if t['allapot'] == 'kesz':
            kesz.append(t['task'])
            continue
        if tilalmak and t['task'] in tilalmak and t['task'] not in elo:
            tiltott[t['task']] = tilalmak[t['task']]
            continue
        akadaly = next((f for f in _ut_lista(t['fugg']) if allapot.get((szal, f)) != 'kesz'), None)
        if akadaly is not None:
            var[t['task']] = akadaly
            continue
        if t['task'] not in elo:
            fut = next((x for x in foglalt if _task_atfed(t, x)), None)
            if fut is not None:
                var[t['task']] = 'átfedés: %s (%s)' % (fut['task'], elo[fut['task']]['kod'])
                continue
        utkozo = next((b['task'] for b in bent if _task_atfed(t, b)), None)
        if utkozo is not None:
            var[t['task']] = 'átfedés: %s' % utkozo
            continue
        eroforras = t['gep_eroforras']
        if eroforras in EROFORRASOK and t['task'] not in elo:
            if tartja.setdefault(eroforras, t['task']) != t['task']:
                var[t['task']] = 'erőforrás %s (%s)' % (eroforras, tartja[eroforras])
                continue
        bent.append(t)
        szabad.append(t['task'])
    kep = {'szabad': szabad, 'var': var, 'kesz': kesz}
    if tiltott:
        kep['tiltott'] = tiltott
    return kep, sorok


def _foglalt_taskok(sorok, elo):
    """A nyitott, élő `fut` / `ismeretlen` task-sorok: az írható útjuk foglalt."""
    return [t for t in sorok if t['allapot'] == 'nyitott' and elo.get(t['task'], {}).get('kod') in ('fut', 'ismeretlen')]


def _eroforras_tartok(foglaltak, foglalt):
    """{erőforrás: foglaló}: a kívülről kapott foglalók, majd a lépés élő `fut` / `ismeretlen` task-sorai."""
    ki = dict(foglaltak or {})
    for t in foglalt:
        if t['gep_eroforras'] in EROFORRASOK:
            ki.setdefault(t['gep_eroforras'], t['task'])
    return ki


def task_prompt_sorok(halmaz, sorok, szal, inditas=None):
    """A prompt task-sorai: az összesítő sor, majd a párhuzam-halmaz task-szerződés blokkjai (váró és kész tasknak nincs blokkja)."""
    if halmaz is None:
        return []
    sor_szerint = {t['task']: t for t in sorok}
    ki = ['Taskok — párhuzamosan: %s; vár: %s' % (', '.join(halmaz['szabad']) or '—',
                                                ', '.join('%s (%s)' % (t, ok) for t, ok in halmaz['var'].items()) or '—')]
    for task in halmaz['szabad']:
        t = sor_szerint[task]
        ki += ['Task-szerződés (%s)' % task] + _task_mezosorok(t, (inditas or {}).get(task))
        ki.append('Kész: python eszkozok/terv_futtat.py kesz %s %s' % (szal, task))
    return ki


def _inditas_sorok(t, d):
    """Az indítási adat sorai (SEMA 2.108); a kész-feltétel a task-tábla `termek` mezője."""
    return (['Bemenet: %s' % d['bemenet'], 'Lépések:'] + _szabalyok().e45i_lepesek(d['lepesek'])
            + ['Kész: %s' % t['termek'], 'Hely: %s GB' % d['hely_gb'], 'Keret: %s%% (heti)' % d['keret_szazalek'],
               'Megállás: %s' % d['megallas']])


def _task_mezosorok(t, inditas=None):
    """A task-szerződés mezősorai (a prompt Task-szerződés blokkja és a `brief` közös helye)."""
    return ['Termék: %s' % t['termek'],
            'Modell/effort: %s' % t['modell_effort'],
            'Indok: %s' % t['indok'],
            'Ellenőrző: %s' % t['ellenorzo'],
            'Írható: %s' % (', '.join(_ut_lista(t['irhato'])) or '—'),
            'Függ: %s' % (', '.join(_ut_lista(t['fugg'])) or 'semmi')] + (
        # KU14.1 (D54): a nem `gazda` végrehajtás a szerződés része; a Workflow-t a workflow_jovahagyas_or.py hook kapuzza
        ['Végrehajtás: %s' % t['vegrehajtas']] if t.get('vegrehajtas', 'gazda') not in ('', 'gazda') else []) + (
        _inditas_sorok(t, inditas) if inditas else [])


# ---------------------------------------------------------------------------
# Indító mezők
# ---------------------------------------------------------------------------
def effort_szamol(s, szerep_sor_, szerzodes=None):
    effort = 'high' if 'C5-előkészítő' in s['kesz_merce'] else 'medium'
    szerz = elso_szo((szerzodes or {}).get('effort'))
    if szerz in EFFORT_SORREND and EFFORT_SORREND.index(szerz) > EFFORT_SORREND.index(effort):
        effort = szerz
    minimum = (szerep_sor_ or {}).get('effort_min')
    if minimum in EFFORT_SORREND and EFFORT_SORREND.index(minimum) > EFFORT_SORREND.index(effort):
        effort = minimum
    return effort


IDEZET_MINTA = re.compile(r'a szerkesztő, (\d{4}-\d{2}-\d{2}): „([^”]+)”')
D_MINTA = re.compile(r'(?<![\w-])D(\d+)\b')
ALAP_IDEZET_MAX = 110   # a szó szerinti mondatból ennyi karakterig, mondathatáron; a prompt hosszkorlátja miatt


def _rovid_idezet(szoveg):
    """A szó szerinti idézet első mondata(i) legfeljebb ALAP_IDEZET_MAX karakterig; vágásnál `…` jelzi."""
    szoveg = ' '.join(szoveg.split())
    if len(szoveg) <= ALAP_IDEZET_MAX:
        return szoveg
    vege = max((m.end() for m in re.finditer(r'[.!?](?=\s)', szoveg[:ALAP_IDEZET_MAX + 1])), default=0)
    return (szoveg[:vege] if vege else szoveg[:ALAP_IDEZET_MAX].rsplit(' ', 1)[0]) + ' …'


def d_tetel_idezet(gyoker, iranyitas, szam):
    """(dátum, idézet) a `### D<szam> — … (a szerkesztő, <dátum>)` tétel első `szó szerint: „…”` mondatából; None, ha nincs."""
    try:
        with open(os.path.join(gyoker, *iranyitas.split('/')), encoding='utf-8') as fi:
            sorok = fi.read().split('\n')
    except (OSError, UnicodeDecodeError):
        return None
    fej = re.compile(r'###\s+D%s\s+—' % szam)
    for i, sor_ in enumerate(sorok):
        if not fej.match(sor_):
            continue
        datum = re.search(r'(\d{4}-\d{2}-\d{2})\)\s*$', sor_)
        for x in sorok[i + 1:]:
            if x.startswith('### '):
                break
            m = re.search(r'szó szerint[^„]{0,40}„([^”]+)”', x)
            if m and datum:
                return datum.group(1), m.group(1)
        return None
    return None


def alap_szoveg(f, s):
    """Az `alap:` sor idézete a lépés saját szerkesztői mondatából: (1) a `hivatkozas` mező `a szerkesztő, <dátum>: „…”`
    idézete; (2) az első D-hivatkozás tételének szó szerinti mondata a szál irányítási naplójából; (3) ennek híján a szál
    konstans (D40) mondata."""
    konst = SZALAK[s['szal']]
    hiv = s.get('hivatkozas', '')
    m = IDEZET_MINTA.search(hiv)
    if m:
        return 'a szerkesztő, %s: „%s”' % (m.group(1), _rovid_idezet(m.group(2)))
    iranyitas = konst.get('iranyitas')
    d = D_MINTA.search(hiv)
    if iranyitas and d:
        talalt = d_tetel_idezet(f.gyoker, iranyitas, d.group(1))
        if talalt:
            return 'a szerkesztő, %s: „%s” (%s D%s)' % (talalt[0], _rovid_idezet(talalt[1]), iranyitas, d.group(1))
    return konst['idezet']


def terv_fajl(s):
    """A lépés tervfájlja: a `hivatkozas` mező első `naplok/…TERV….md` eleme; ennek híján a szál konstans terve."""
    m = TERV_MINTA.search(s.get('hivatkozas', ''))
    return m.group(0) if m else SZALAK[s['szal']]['terv']


def indito_mezok(f, s, szerepek, cimzett, most, szerzodesek=None, kozos=None, keszenlet=False, task_sorok=None):
    """A start_session mezői szótárban (orkesztrátor/szerkesztő szerepre nincs: azokat a hívó külön kezeli)."""
    szal, lepes, szerep = s['szal'], s['lepes'], s['szerep']
    konst = SZALAK[szal]
    sz = szerep_sor(szerep, szerepek)
    csalad = (sz or {}).get('ajanlott', ['opus'])[0]
    model = MODELL_NEVEK.get(csalad, csalad)
    szerz = szerzodes_a_szerephez(szerep, szerzodesek or {}, szerepek)
    effort = effort_szamol(s, sz, szerz)
    cim = '%s (%s %s) · indult %s' % (szerep[:1].upper() + szerep[1:], szal, lepes, most.strftime('%Y-%m-%d %H:%M'))
    m = AG_MINTA.search(s['hivatkozas'])
    info = f.ag(m.group(1).rstrip('.')) if m else None
    if m and not (info is not None and info.get('van') is False):
        nev = m.group(1).rstrip('.')
        munkafa = 'meglévő ág %s; a worktree-t a git worktree list mutatja; a fő munkafában nem szerkesztesz.' % nev
    else:
        ag_ = m.group(1).rstrip('.') if m else 'claude/f%s-%s' % (szal, lepes.lower())   # nem létező ág: az új-worktree alak ezzel az ágnévvel
        slug = ag_.rsplit('/', 1)[-1]
        munkafa = ('új worktree a D: alatt, origin/main-ről: git worktree add -b %s "D:\\Claude\\Bible-Study\\%s" origin/main; '
                   'a fő munkafában nem szerkesztesz.' % (ag_, slug))
    lapgen = 'igen' if LAPGEN_MINTA.search(s['kesz_merce']) else 'nem'
    leiras = s['leiras'] if s['leiras'][-1:] in '.!?…' else s['leiras'] + '.'
    sorok = [
        'alap: %s; a lépés: %s %s (%s).' % (alap_szoveg(f, s), szal, lepes, TABLA),
        'Szerep: %s, kért modell %s — első lépés a CLAUDE.md modell-ellenőrzése.' % (szerep, model),
        'Címzett: minden KÉRDÉS/ÁLLAPOT/KÉSZ ide megy: %s. Az üzenet alakja: MUNKAMENET.md „Alágens-brief, visszajelzés és üzenet az '
        'orkesztrátornak”; a tartalmi kérdés az indítóé.' % cimzett,
        'Munkafa: %s' % munkafa,
        '%s %s — Függés: main-en kell: %s; lapot generál: %s; ütközik: %s.' % (szal, lepes, f.fugg_szoveg(s), lapgen, f.utkozik_szoveg(s)),
        'Feladat: %s Kész-mérce: %s. Bemenet és részletek: %s, „%s” pont.' % (leiras, s['kesz_merce'].rstrip('.'), konst['terv'], lepes),
    ]
    sorok += szerzodes_sorok(szerep, szerz, kozos)
    sorok += task_sorok or []   # a Szerződés blokk után: a task-szintű kimenet
    sorok.append('Menet: a kódolás alágensben, kifejezett model: sonnet; az ellenőrzési rend a terv szerint (%s; D46 4.): '
                 'ellenőrzés kockázat szerint (D44; .claude/commands/pr-kor.md 3.): '
                 'dokumentum/konfiguráció → csak CI és gépi kapuk; adat → Sonnet-ellenőr mintával (kb. 20 sor és a forrás); '
                 'kód, kapu, generátor → Opus-ellenőr (fuggetlen-ellenor, model: opus) a diffre és konkrét kérdésekre; vegyes diffnél a szigorúbb; '
                 'csomagonként egy kör, újraellenőrzés nincs, az ELTÉRÉS javítását teszt vagy számláló igazolja.' % terv_fajl(s))
    if 'hibaokok' in s['kesz_merce']:
        sorok.append('Az okhoz tartozó adat/hibaokok.tsv sor (előtte/utána szám, számláló, proveniencia) a PR utolsó commitjában.')
    if lapgen == 'igen':
        sorok.append('Lapgen-futás csak a VPS-en (biblialex-vps), a gépsoron át (gepsor.py futtat --kizarolagos); a helyi gépen nem.')
    # amit a szerződés `tilos` mezője már kimond (hatókörbővítés, tartalmi döntés), a Megállás-sor nem ismétli
    fedett = 'hatókörbővítés' in (szerz or {}).get('tilos', '')
    sorok += [
        'Merge nem a tiéd: zöld CI és RENDBEN után KÉSZ az indítónak, a PR-ral.',
        'Kontextus: 300 ezer token után a folyamatban lévő tervlépést befejezed (PR kész, KÉSZ elküldve), utána átadó a repóba; az utódot az indító indítja.'
        if csalad == 'opus' else
        'Kontextus: 300 ezer tokennél azonnal átadó a repóba, új lépést nem kezdesz; az utódot az indító indítja.',
        'Megállás: a terv tartalmának bármely változtatása (lépés, sorrend, függés, kész-mérce) a szerkesztőé — eltérést nem javítasz, hanem '
        'jelzed; %skiadott lap (C5).' % ('' if fedett else 'hatókörbővítés; tartalmi döntés; '),
    ]
    if keszenlet:
        sorok.append(KESZENLET_SOR)
    futo = [t['lepes'] for t in f.sorok if f.allapot(t['lepes'])['kod'] == 'fut']
    background = ('A %s-es kiadási terv lépése (D40). Futó lépések most: %s. Állapot: python eszkozok/terv_futtat.py allapot %s.'
                  % (szal, ', '.join(futo) or 'nincs', szal))
    return {'title': cim, 'model': model, 'effort': effort, 'context': 'fresh', 'use_worktree': False,
            'prompt': '\n'.join(sorok), 'background': background}


# ---------------------------------------------------------------------------
# Mért betájolás és csere-pont (KU12.6)
# ---------------------------------------------------------------------------
def meres_olvas(gyoker):
    """A mérés-tábla sorai szótárként (oszlopok név szerint a fejlécből); hiányzó vagy olvashatatlan fájlra üres lista."""
    try:
        with open(os.path.join(gyoker, *MERES_TABLA.split('/')), encoding='utf-8-sig') as fi:
            sorok = [x.rstrip('\r') for x in fi.read().split('\n')]
    except (OSError, UnicodeDecodeError):
        return []
    sorok = [x for x in sorok if x.strip() and not x.startswith('#')]
    if not sorok:
        return []
    fej = sorok[0].split('\t')
    return [dict(zip(fej, x.split('\t'))) for x in sorok[1:]]


def betajolas_meres(gyoker, szal, gazda, sorok=None):
    """(a betájolás ezer tokenben, felfelé kerekítve; a forrás felirata) a szál `session` sorainak mediánjából: a gazda
    szerepének sorai, ennek híján a szál minden sessionje. None, ha nincs mérés."""
    sorok = meres_olvas(gyoker) if sorok is None else sorok
    mind = [(r.get('szerep', '').lower(), int(r['betajolas'])) for r in sorok
            if r.get('szal') == szal and r.get('tipus') == 'session' and r.get('betajolas', '').isdigit()]
    ertekek = [v for szerep, v in mind if szerep == gazda.lower()]
    if ertekek:
        forras = 'mért, %d %s-session, medián' % (len(ertekek), gazda[:1].upper() + gazda[1:])
    elif mind:
        ertekek = [v for _, v in mind]
        forras = 'mért, a szál minden sessionje: %d session, medián' % len(ertekek)
    else:
        return None
    return int(math.ceil(statistics.median(ertekek) / 1000.0)), forras


def becsles_k(ertek):
    """(a task becslése ezer tokenben, hibás-e) a `kontextus_becsles` mezőből: `Nk` és `Nk:TASK` → N; `-` → 0."""
    ertek = (ertek or '').strip()
    m = re.match(r'(\d+)k(?::[\w.]+)?$', ertek)
    if m:
        return int(m.group(1)), False
    return 0, ertek != '-'


def csere_pont(betajolas_k, taskok, becslesek, csalad, forras=''):
    """A gazda és az utód task-listája a küszöb (CSERE_KUSZOB_K) szerint; `taskok` az indítási sorrendben, `becslesek`
    {task: ezer token}. Opus: a folyamatban lévő taskot befejezi (a gazdáé, ami a küszöb alatt KEZDŐDIK); más család
    (Sonnet): azonnal átad (a gazdáé, ami a küszöbig BEFEJEZŐDIK). Az első task mindig a gazdáé (`elso_atlep`)."""
    osszeg, sorok, gazdae = betajolas_k, [], []
    for i, task in enumerate(taskok):
        k = becslesek.get(task, 0)
        kezdet, osszeg = osszeg, osszeg + k
        sorok.append((task, k, osszeg))
        belefer = kezdet < CSERE_KUSZOB_K if csalad == 'opus' else osszeg <= CSERE_KUSZOB_K
        if len(gazdae) == i and (belefer or i == 0):
            gazdae.append(task)
    utod = list(taskok[len(gazdae):])
    elso = bool(taskok) and not (betajolas_k < CSERE_KUSZOB_K if csalad == 'opus' else sorok[0][2] <= CSERE_KUSZOB_K)
    return {'betajolas': betajolas_k, 'betajolas_forras': forras, 'sorok': sorok, 'osszes': osszeg, 'kuszob': CSERE_KUSZOB_K,
            'gazdae': gazdae, 'utod': utod, 'csere_pont': gazdae[-1] if utod else None, 'elso_atlep': elso}


def gazda_becsles(f, gazda, taskok, sor_szerint, szerepek):
    """A gazda (vagy utód) becslése a `taskok` listára; mérés nélkül nincs összeg és csere-pont, figyelmeztetéssel."""
    becslesek = {}
    for t in taskok:
        k, hibas = becsles_k(sor_szerint[t]['kontextus_becsles'])
        if hibas:
            f.figyelmeztetesek.append('%s: hibás kontextus_becsles („%s”), 0-nak számolva' % (t, sor_szerint[t]['kontextus_becsles']))
        becslesek[t] = k
    meres = betajolas_meres(f.gyoker, f.szal, gazda, f.meres())
    if meres is None:
        f.figyelmeztetesek.append('nincs mért betájolás (%s): a kontextus-becslés nem számolható' % MERES_TABLA)
        return {'betajolas': None, 'betajolas_forras': '', 'sorok': [(t, becslesek[t], None) for t in taskok], 'osszes': None,
                'kuszob': CSERE_KUSZOB_K, 'gazdae': list(taskok), 'utod': [], 'csere_pont': None, 'elso_atlep': False}
    return csere_pont(meres[0], taskok, becslesek, _szerep_csalad(gazda, szerepek), meres[1])


def terv_csere_pont(f, s, gazda, sorok, szerepek, kesz_is=False, elo=None):
    """A csere-pont az indítás TERVÉBŐL: a gazda nem kész, nem elvetett taskjai a lépésben (élő állapottól függetlenül:
    a `fut` és a még nem kész-jelölt `beolvadt` task is), a tábla sorrendjében; így a gazda futása nem tolja el a
    pontot, és az utód közben is kiadható. A `kesz` és az `elvetve` task nem számít (KU12.8: a kész munka nincs a mostani
    gazda becslésében; a régi, több gazdára szétosztott csomag különben 877k-s álösszeget adott). `kesz_is`: a teljes terv a
    kész taskokkal, csak a nem tiltó `Készenléti utód:` jelzőhöz (a kész gazda-taskok után induló lánc utód-e). A `s` lépés
    taskjai a `sorok`."""
    sor_szerint = {t['task']: t for t in sorok}
    kizart = ('elvetve',) if kesz_is else ('kesz', 'elvetve')
    taskok = [t['task'] for t in sorok if t['gazda'] == gazda and t['allapot'] not in kizart
              and (t['task'] not in f.tilalmak or t['task'] in (elo or {}))]   # mint a task_halmaz: az élő tiltott task számít
    return gazda_becsles(f, gazda, taskok, sor_szerint, szerepek)


def becsles_sor(b, utod_e=False):
    """A `Kontextus-becslés:` sor a szöveges kimenetben."""
    if b['betajolas'] is None:
        return 'Kontextus-becslés: nem számolható (nincs mérés: %s).' % MERES_TABLA
    tagok = ''.join(' + %s %dk' % (t, k) for t, k, _ in b['sorok'])
    sor_ = 'Kontextus-becslés: betájolás %dk (%s)%s = %dk; küszöb %dk: ' % (
        b['betajolas'], b['betajolas_forras'], tagok, b['osszes'], b['kuszob'])
    if b['csere_pont'] is None:
        sor_ += 'csere-pont nincs'
    else:
        kumulalt = next(o for t, _, o in b['sorok'] if t == b['csere_pont'])
        sor_ += 'csere-pont a %s után (%dk); az utódé: %s — %s' % (
            b['csere_pont'], kumulalt, ', '.join(b['utod']),
            'további utódot a futtató nem ad ki' if utod_e else 'mezői: szabad --taskok --keszenlet')
    if b['elso_atlep']:
        sor_ += ' (az első task egymagában átlépi a küszöböt: a gazdáé marad)'
    return sor_ + '.'


# ---------------------------------------------------------------------------
# Taskindító (KU12.3): a szabad lépés taskjaiból gazdánként egy indítás; a prompt a `brief` parancsra mutat
# ---------------------------------------------------------------------------
def task_ag_elotag(szal, task):
    """A task ágának előtagja: `claude/f241-ku12-1` (kisbetű, a pont helyén kötőjel)."""
    return 'claude/f%s-%s' % (szal, task.lower().replace('.', '-'))


def taskok_felirat(taskok):
    """A task-azonosítók rövid felirata: ugyanabban a lépésben egymást követő sorszámok `A.1–A.3`, egyébként vesszővel."""
    jelek = []
    for t in taskok:
        lepes = _task_lepese(t)
        jelek.append((lepes, int(t[len(lepes) + 1:])) if lepes is not None else (None, None))
    reszek, i = [], 0
    while i < len(taskok):
        j = i
        while j + 1 < len(taskok) and jelek[j][0] is not None and jelek[j + 1] == (jelek[j][0], jelek[j][1] + 1):
            j += 1
        reszek.append(taskok[i] if j == i else '%s–%s' % (taskok[i], taskok[j]))
        i = j + 1
    return ', '.join(reszek)


def _modell_effort(ertek):
    """('sonnet', 'high') a `sonnet/high` mezőből; (None, None), ha az alak más."""
    m = re.match(r'\s*([\w-]+)\s*/\s*([\w-]+)', ertek or '')
    return (m.group(1).lower(), m.group(2).lower()) if m else (None, None)


def _szerep_csalad(szerep, szerepek):
    """A szerep ajánlott modellcsaládja (`opus`, `sonnet`); ismeretlen szerepnél `opus`, mint az `indito_mezok`-ban."""
    return (szerep_sor(szerep, szerepek) or {}).get('ajanlott', ['opus'])[0]


def task_csoportok(tabla, halmaz, sorok, elo, foglaltak=None):
    """[(gazda, csoport-taskok, lánc-taskok)] a tábla sorrendjében.

    A csoport a párhuzam-halmaz taskjai a `gazda` szerint. A lánc ugyanannak a lépésnek azok a `nyitott`, nem szabad, nem
    élő taskjai, amelyeknek ugyanaz a gazdája, és minden nem-`kesz` függése a csoportban vagy a láncban van (bővülésig);
    az átfedés miatt váró task csak akkor, ha az átfedő task is a csoportban vagy a láncban van.
    Nem kerül a láncba, amelynek írható útja átfed egy MÁS csoportba induló (szabad vagy lánc-) taskéval, illetve egy
    `fut` / `ismeretlen` taskéval: a `halmaz['var']`-beli oka ekkor `átfedés: <task>` (a kapott dict módosul).
    KU12.5: nem kerül a láncba az sem, amelynek a `gep_eroforras`-át kívülről (`foglaltak`), futó task vagy más
    csoportba induló task tartja: az oka `erőforrás <e> (<foglaló>)`. Ugyanazon csoporton belül a lánc sorban futtatja."""
    sor_szerint = {t['task']: t for t in sorok}
    allapot = {(t['szal'], t['task']): t['allapot'] for t in tabla}
    csoportok = {}
    for task in halmaz['szabad']:
        csoportok.setdefault(sor_szerint[task]['gazda'], []).append(task)
    foglalt = _foglalt_taskok(sorok, elo)
    tartja = _eroforras_tartok(foglaltak, foglalt)
    indulo = {task: gazda for gazda, csoport in csoportok.items() for task in csoport}   # task -> gazda; a láncokkal bővül
    ki = []
    for gazda, csoport in csoportok.items():
        tagok = set(csoport)
        bovult = True
        while bovult:
            bovult = False
            for t in sorok:
                task = t['task']
                if task in tagok or task in elo or t['allapot'] != 'nyitott' or t['gazda'] != gazda or task not in halmaz['var']:
                    continue
                ok = halmaz['var'][task]
                if ok.startswith('átfedés: '):
                    csatolhato = ok[len('átfedés: '):] in tagok
                else:
                    csatolhato = all(x in tagok for x in _ut_lista(t['fugg']) if allapot.get((t['szal'], x)) != 'kesz')
                if not csatolhato:
                    continue
                utkozo = next((n for n, g in indulo.items() if g != gazda and _task_atfed(t, sor_szerint[n])), None)
                if utkozo is None:
                    utkozo = next(('%s (%s)' % (x['task'], elo[x['task']]['kod']) for x in foglalt if _task_atfed(t, x)), None)
                if utkozo is not None:
                    halmaz['var'][task] = 'átfedés: %s' % utkozo
                    continue
                eroforras = t['gep_eroforras']
                if eroforras in EROFORRASOK:
                    tarto = tartja.get(eroforras) or next((n for n, g in indulo.items()
                                                           if g != gazda and sor_szerint[n]['gep_eroforras'] == eroforras), None)
                    if tarto is not None:
                        halmaz['var'][task] = 'erőforrás %s (%s)' % (eroforras, tarto)
                        continue
                tagok.add(task)
                indulo[task] = gazda
                bovult = True
        ki.append((gazda, csoport, [t['task'] for t in sorok if t['task'] in tagok and t['task'] not in csoport]))
    return ki


def taskindito_mezok(f, s, gazda, mind, sorok, szerepek, cimzett, most, keszenlet=False, csere=None):
    """Egy gazda-csoport (a lánccal együtt: `mind`, a tábla sorrendjében) start_session mezői; a prompt legfeljebb PROMPT_MAX.
    A `csere` (a `csere_pont` eredménye) csere-pontnál a Kontextus-sor végére kerül; a `mind` ilyenkor a gazda taskjai."""
    szal, lepes = s['szal'], s['lepes']
    sor_szerint = {t['task']: t for t in sorok}
    csalad = _szerep_csalad(gazda, szerepek)
    model = MODELL_NEVEK.get(csalad, csalad)
    efforts = [e for m, e in (_modell_effort(sor_szerint[t]['modell_effort']) for t in mind) if m == csalad and e in EFFORT_SORREND]
    effort = max(efforts, key=EFFORT_SORREND.index) if efforts else 'medium'
    minimum = (szerep_sor(gazda, szerepek) or {}).get('effort_min')
    if minimum in EFFORT_SORREND and EFFORT_SORREND.index(minimum) > EFFORT_SORREND.index(effort):
        effort = minimum
    felirat, vesszos = taskok_felirat(mind), ','.join(mind)
    cim = '%s (%s %s) · indult %s' % (gazda[:1].upper() + gazda[1:], szal, felirat, most.strftime('%Y-%m-%d %H:%M'))
    elotag = task_ag_elotag(szal, mind[0])
    if any(u.startswith('.claude/') for t in mind for u in _ut_lista(sor_szerint[t]['irhato'])):
        hely = 'a .claude/ alá írás miatt a saját session-worktree-dben'
    else:
        hely = 'új worktree a D: alatt (D:\\Claude\\Bible-Study\\%s)' % elotag.rsplit('/', 1)[-1]
    lapgen = 'igen' if LAPGEN_MINTA.search(s['kesz_merce']) else 'nem'
    if csalad == 'opus':
        kontextus = 'Kontextus: 300 ezer token után a folyamatban lévő taskot befejezed, utána átadó a repóba; az utódot az indító indítja.'
    else:
        kontextus = 'Kontextus: 300 ezer tokennél azonnal átadó a repóba, új taskot nem kezdesz; az utódot az indító indítja.'
    if csere and csere['csere_pont']:
        kontextus += ' Csere-pont (becslés): a %s után; az utódé: %s.' % (csere['csere_pont'], taskok_felirat(csere['utod']))
    sorok_ = [
        'alap: %s; a lépés: %s %s (%s).' % (alap_szoveg(f, s), szal, lepes, TABLA),
        'Szerep: %s, kért modell %s — első lépés a CLAUDE.md modell-ellenőrzése.' % (gazda, model),
        'Címzett: minden KÉRDÉS/ÁLLAPOT/KÉSZ ide megy: %s.' % cimzett,
        'Munkafa: taskonként új ág origin/main-ről, egymásra rakva: %s-…%s; %s; a fő munkafában nem szerkesztesz.'
        % (elotag, ', …' if len(mind) > 1 else '', hely),
        '%s %s — Függés: main-en kell: %s; lapot generál: %s; ütközik: %s.' % (szal, lepes, f.fugg_szoveg(s), lapgen, f.utkozik_szoveg(s)),
        'Feladat: python eszkozok/terv_futtat.py brief %s %s — futtasd; a kimenete a task-szerződés.' % (szal, vesszos),
        'Menet: a taskok a brief szerint, az eltérő modellű alágensben kifejezett modellel, a jelentés fájlba; az ellenőrzési rend '
        'a terv szerint (%s; D46 4.), kockázat szerint (D44).' % terv_fajl(s),
        'Merge nem a tiéd: zöld CI és az ellenőri kör után KÉSZ az indítónak, a PR-okkal; jelölés: python eszkozok/terv_futtat.py '
        'kesz %s <TASK> --pr N.' % szal,
        kontextus,
        'Megállás: hatókörbővítés; a terv eltérése a kódtól; tartalmi döntés; kiadott lap (C5).',
    ]
    if keszenlet:
        sorok_.append(KESZENLET_SOR)
    prompt = '\n'.join(sorok_)
    if len(prompt) > PROMPT_MAX:   # nem vágjuk csendben: a hívás elutasítódna, a tábla vagy az idézet rövidítendő
        f.figyelmeztetesek.append('a(z) %s promptja %d karakter, a határ %d' % (felirat, len(prompt), PROMPT_MAX))
    background = ('A %s %s lépés taskjai (%s). Teljes brief: python eszkozok/terv_futtat.py brief %s %s. '
                  'Állapot: python eszkozok/terv_futtat.py allapot %s.' % (szal, lepes, felirat, szal, vesszos, szal))
    return {'title': cim, 'model': model, 'effort': effort, 'context': 'fresh', 'use_worktree': False,
            'prompt': prompt, 'background': background}


def taskindito(f, s, tabla, halmaz_sorok, szerepek, cimzett, most, keszenlet=False, foglaltak=None, csak_utod=False):
    """(a taskok képe {szabad, var, kesz, fut, beolvadt, ismeretlen}, az indítások listája) egy lépésre.
    A csere-pont a terv-csoportból jön (`terv_csere_pont`). A gazda mezői csak a `gazdae` taskokra készülnek; ha az
    indításban már csak utód-task van, a rekord `keszenleti_utod` (készenlétben nincs ilyen rekord). `keszenlet` mellett
    `utod_e` rekord az utód még nem `kesz` / élő taskjaira, akkor is, ha a gazdának már van ága vagy PR-ja.
    `csak_utod` (szabad lépés a készenléti módban): csak az utód-rekordok maradnak."""
    halmaz, sorok = halmaz_sorok
    elo = {}
    for t in sorok:
        if t['allapot'] == 'nyitott':
            e = f.task_elo(t['task'])
            if e:
                elo[t['task']] = e
    if elo:   # a párhuzam-halmaz az élő (foglalt) utakkal újraszámolva
        halmaz = task_halmaz(tabla, s['szal'], s['lepes'], elo, foglaltak, f.tilalmak)[0]
    szurt = {'szabad': [x for x in halmaz['szabad'] if x not in elo], 'var': halmaz['var']}
    sor_szerint = {t['task']: t for t in sorok}
    inditasok, utodos = [], set()

    def utod_rekord(gazda, terv):
        utodos.add(gazda)
        if not (keszenlet or csak_utod):
            return
        utod = [x for x in terv['utod'] if sor_szerint[x]['allapot'] != 'kesz' and x not in elo]
        if not utod:
            return
        ub = gazda_becsles(f, gazda, utod, sor_szerint, szerepek)
        if ub['csere_pont']:
            f.figyelmeztetesek.append('a(z) %s utód-becslése is átlépi a küszöböt (%dk): a %s után újabb átadás várható'
                                      % (taskok_felirat(utod), ub['osszes'], ub['csere_pont']))
        m = taskindito_mezok(f, s, gazda, utod, sorok, szerepek, cimzett, most, True)
        inditasok.append({'gazda': gazda, 'taskok': utod, 'lanc': [], 'mezok': m, 'set_session_effort': m['effort'],
                          'becsles': ub, 'utod_e': True, 'utana': terv['csere_pont']})

    for gazda, csoport, lanc in task_csoportok(tabla, szurt, sorok, elo, foglaltak):
        mind = [t['task'] for t in sorok if t['task'] in csoport or t['task'] in lanc]
        r = {'gazda': gazda, 'taskok': csoport, 'lanc': lanc, 'mezok': None, 'set_session_effort': None}
        if gazda.startswith('kulso:'):
            r['kulso_sor'] = ('Külső gazda (%s): %s — sablonok/KULSO_FELADAT_SABLON.md szerint.'
                              % (gazda[len('kulso:'):], taskok_felirat(mind)))
            if not csak_utod:
                inditasok.append(r)
            continue
        terv = terv_csere_pont(f, s, gazda, sorok, szerepek, elo=elo)
        sajat = [x for x in mind if x in terv['gazdae']]
        # ha a gazda részéből nincs indítandó, az indítás a csere-pont utódjáé; készenlétben ezt az utód-rekord adja
        if not csak_utod and (sajat or not keszenlet):
            r['becsles'] = terv
            r['indulo'] = sajat or mind
            van_kesz = any(t['gazda'] == gazda and t['allapot'] == 'kesz' for t in sorok)
            teljes = terv_csere_pont(f, s, gazda, sorok, szerepek, kesz_is=True, elo=elo) if sajat and van_kesz else terv
            if teljes['csere_pont'] and all(x in teljes['utod'] for x in r['indulo']):
                r['keszenleti_utod'] = teljes['csere_pont']
            r['mezok'] = taskindito_mezok(f, s, gazda, r['indulo'], sorok, szerepek, cimzett, most, keszenlet,
                                          terv if sajat else None)
            r['set_session_effort'] = r['mezok']['effort']
            inditasok.append(r)
        utod_rekord(gazda, terv)
    # a már elindult (kesz vagy élő taskos) gazda utódja akkor is kiadható, ha a gazdának nincs mit indítani
    if keszenlet or csak_utod:
        for t in sorok:
            gazda = t['gazda']
            if gazda in utodos or gazda.startswith('kulso:') or t['allapot'] == 'elvetve':
                continue
            if t['allapot'] == 'kesz' or t['task'] in elo:
                utod_rekord(gazda, terv_csere_pont(f, s, gazda, sorok, szerepek, elo=elo))
    kep = {'szabad': szurt['szabad'], 'var': {k: v for k, v in halmaz['var'].items() if k not in elo}, 'kesz': halmaz['kesz']}
    if halmaz.get('tiltott'):
        kep['tiltott'] = halmaz['tiltott']
    for kod in ('fut', 'beolvadt', 'ismeretlen'):
        kep[kod] = {k: e['reszlet'] for k, e in elo.items() if e['kod'] == kod}
    return kep, inditasok


def taskok_sor(kep):
    """A `Taskok —` összesítő sor a `--taskok` mód szöveges kimenetében (a `fut`, `beolvadt`, `ismeretlen` rész csak ha van)."""
    reszek = ['párhuzamosan: %s' % (', '.join(kep['szabad']) or '—'),
              'vár: %s' % (', '.join('%s (%s)' % kv for kv in kep['var'].items()) or '—')]
    for kod in ('fut', 'beolvadt', 'ismeretlen'):
        if kep[kod]:
            reszek.append('%s: %s' % (kod, ', '.join('%s (%s)' % kv for kv in kep[kod].items())))
    return 'Taskok — %s' % '; '.join(reszek)


# ---------------------------------------------------------------------------
# A brief parancs (KU12.3): a taskok teljes szerződése a táblákból (nem hív gh-t, nem fetchel)
# ---------------------------------------------------------------------------
def alagens_vaz(gyoker, t, szerepek):
    """None, ha a task modellje a gazda (session) modellcsaládja vagy külső gazda végzi; különben az alágens indítási váza."""
    modell, effort = _modell_effort(t['modell_effort'])
    if t['gazda'].startswith('kulso:') or modell is None or modell == _szerep_csalad(t['gazda'], szerepek):
        return None
    ugynok = next((n for n in ('kodolo-%s' % modell, 'vegrehajto-%s' % modell)
                   if os.path.isfile(os.path.join(gyoker, '.claude', 'agents', n + '.md'))), 'general-purpose')
    return {'ugynok': ugynok, 'subagent_type': ugynok, 'model': modell, 'effort': effort, 'jelentes': '%s_jelentes.md' % t['task']}


def _alagens_sor(t, al):
    if t['gazda'].startswith('kulso:'):
        return 'Külső gazda (%s) végzi.' % t['gazda'][len('kulso:'):]
    if al is None:
        return 'A gazda maga végzi.'
    return ('Alágens: %(ugynok)s (Agent, subagent_type: %(subagent_type)s, model: %(model)s, effort: %(effort)s); a teljes jelentés '
            'fájlba (a közös jegyzetmappába, %(jelentes)s), a gazdához legfeljebb 5 sor.' % al)


def brief_adat(gyoker, szal, taskok):
    """(a brief szerkezete, a szöveges alak sorai); ValueError az ismeretlen taskra vagy lépésre, TablaHiba a hibás táblára."""
    tabla = task_tabla_olvas(gyoker)
    szal_taskok = [t for t in tabla if t['szal'] == szal]
    ismeretlen = [x for x in taskok if x not in {t['task'] for t in szal_taskok}]
    if ismeretlen:
        raise ValueError('Ismeretlen task: %s %s' % (szal, ', '.join(ismeretlen)))
    kert = [t for t in szal_taskok if t['task'] in taskok]   # a tábla sorrendjében, egyszer
    lepessorok = {s['lepes']: s for s in tabla_olvas(gyoker) if s['szal'] == szal}
    lepesek = []
    for t in kert:
        lepes = _task_lepese(t['task'])
        s = lepessorok.get(lepes)
        if s is None:
            raise ValueError('A task lépése nincs a %s-ben: %s %s' % (TABLA, szal, t['task']))
        if lepes not in [x['lepes'] for x in lepesek]:
            lepesek.append({'lepes': lepes, 'leiras': s['leiras'], 'kesz_merce': s['kesz_merce'], 'terv': terv_fajl(s)})
    szerepek = szerepek_olvas(gyoker)
    szerzodesek, kozos = szerzodesek_olvas(gyoker)
    inditas = inditas_allapot(gyoker, szal)[1]
    szerzodes, szerzodes_blokk = {}, []
    for szerep in dict.fromkeys(t['gazda'] for t in kert if not t['gazda'].startswith('kulso:')):
        szerz = szerzodes_a_szerephez(szerep, szerzodesek, szerepek)
        if szerz:
            szerzodes[szerep] = {k: szerz.get(k, '') for k in ('bemenet', 'kimenet', 'tilos', 'jelent', 'hivatkozas')}
            szerzodes[szerep]['kozos'] = (kozos or {}).get('kimenet', '')
            szerzodes_blokk += [''] + szerzodes_sorok(szerep, szerz, kozos)
    ki = ['# Brief: %s %s (a táblából; %s, %s)' % (szal, taskok_felirat([t['task'] for t in kert]), TASK_TABLA, TABLA), '']
    ki += ['%(lepes)s: %(leiras)s · Kész-mérce: %(kesz_merce)s · Terv: %(terv)s' % x for x in lepesek]
    ki += szerzodes_blokk
    rekordok = []
    for t in kert:
        al = alagens_vaz(gyoker, t, szerepek)
        kesz = 'python eszkozok/terv_futtat.py kesz %s %s --pr N' % (szal, t['task'])
        ki += ['', 'Task-szerződés (%s)' % t['task']] + _task_mezosorok(t, inditas.get(t['task']))
        ki += ['Leírás: %s' % t['leiras'], 'Kész: %s' % kesz, _alagens_sor(t, al)]
        rekordok.append(dict(t, kesz_parancs=kesz, alagens=al))
        if t['task'] in inditas:
            rekordok[-1]['inditas'] = inditas[t['task']]
    adat = {'szal': szal, 'lepes': lepesek[0], 'lepesek': lepesek, 'szerzodes': szerzodes, 'taskok': rekordok}
    return adat, ki


def brief_parancs(szal, task, gyoker, json_ki=False):
    """A `brief <szál> <task>[,<task>…]` parancs. Kilépési kód: 0 siker, 2 hiba."""
    taskok = _szamok(task)
    if not szal or not taskok:
        print('A brief parancs alakja: brief <szál> <task>[,<task>…]', file=sys.stderr)
        return 2
    if szal not in SZALAK:
        print('Ismeretlen szál: %s (ismert: %s)' % (szal, ', '.join(sorted(SZALAK))), file=sys.stderr)
        return 2
    try:
        adat, sorok = brief_adat(gyoker, szal, taskok)
        tilalom = inditas_allapot(gyoker, szal)[0]
    except TablaHiba as e:
        print('Hibás tábla: %s' % e, file=sys.stderr)
        return 2
    except ValueError as e:
        print(e, file=sys.stderr)
        return 2
    tiltott = [x for x in dict.fromkeys(taskok) if x in tilalom]
    if tiltott:
        for x in tiltott:
            print(nem_indithato_sor(x, tilalom[x]))
        return 1
    print(json.dumps(adat, ensure_ascii=False, indent=1) if json_ki else '\n'.join(sorok))
    return 0


# ---------------------------------------------------------------------------
# Kimenet
# ---------------------------------------------------------------------------
def lepes_rekord(f, s):
    a = f.allapot(s['lepes'])
    return {'lepes': s['lepes'], 'allapot': a['kod'], 'allapot_szoveg': a['szoveg'], 'szerep': s['szerep'],
            'sorrend': s['sorrend'], 'leiras': s['leiras'], 'fugg': s['fugg'], 'kesz_merce': s['kesz_merce']}


def allapot_kimenet(f, mind, most, hash_):
    ki = []
    if f.figyelmeztetesek:
        ki.append('FIGYELMEZTETÉS: ' + '; '.join(dict.fromkeys(f.figyelmeztetesek)))
    ki.append('Szál: %s · %s · origin/main %s' % (f.szal, most.strftime('%Y-%m-%d %H:%M'), hash_ or 'ismeretlen'))
    lathato = f.lathato(mind)

    def tabla(sorok):
        t = ['| lépés | állapot | szerep | leírás |', '|---|---|---|---|']
        for s in sorok:
            t.append('| %s | %s | %s | %s |' % (s['lepes'], f.allapot(s['lepes'])['szoveg'], s['szerep'] or '—', elso_mondat(s['leiras'])))
        return t

    fo = [s for s in lathato if s['sorrend'] != 'kiadas_utan']
    utan = [s for s in lathato if s['sorrend'] == 'kiadas_utan']
    ki.append('')
    ki += tabla(fo)
    if utan:
        ki += ['', 'Kiadás után', ''] + tabla(utan)
    szamok = {}
    for s in lathato:
        k = f.allapot(s['lepes'])['szoveg'].split(' (')[0].split(' — ')[0]
        szamok[k] = szamok.get(k, 0) + 1
    ki += ['', 'Összesen: %s' % ', '.join('%s: %d' % kv for kv in sorted(szamok.items()))]
    return '\n'.join(ki)


def _mezok_blokk(ki, m):
    """A start_session mezői a szöveges kimenetben."""
    for kulcs in ('title', 'model', 'effort', 'context', 'use_worktree', 'prompt', 'background'):
        ertek = m[kulcs]
        ki.append('`%s`:' % kulcs)
        ki.append('```')
        ki.append(str(ertek).lower() if isinstance(ertek, bool) else str(ertek))
        ki.append('```')


def szabad_kimenet(f, cimzett, most, hash_, keszenlet=False, taskok=False):
    szerepek = szerepek_olvas(f.gyoker)
    try:
        szerzodesek, kozos = szerzodesek_olvas(f.gyoker)
    except TablaHiba as e:
        f.figyelmeztetesek.append(str(e))
        szerzodesek, kozos = {}, None
    try:
        tasktabla = task_tabla_olvas(f.gyoker)
    except TablaHiba as e:
        f.figyelmeztetesek.append(str(e))
        tasktabla = []
    if keszenlet:
        szabad = f.keszenleti()
    else:
        szabad = [s for s in f.lathato() if f.allapot(s['lepes'])['kod'] in ('szabad', 'szerkeszto')]
    erintett = {nev for nev, sor_ in szerzodesek.items()
                if any(szerzodes_a_szerephez(s['szerep'], szerzodesek, szerepek) is sor_ for s in szabad)}
    f.figyelmeztetesek += szerzodes_elteresek(szerzodesek, szerepek, erintett)
    # a --taskok indításai a fejléc előtt készülnek el: a figyelmeztetéseik (élő állapot, hosszú prompt) a fejlécbe kerülnek
    inditok = {}
    kiosztott = {}   # KU12.5: az ebben a kimenetben már kiadott erőforrások (több lépés is indulhat egyszerre)

    def foglalok(s):
        kiveve = {s['lepes']}
        if keszenlet:   # a várt (még futó) függés erőforrása a merge-re felszabadul
            kiveve.update(_ut_lista(s['fugg']))
        return dict(f.eroforras_foglalok(tasktabla, kiveve), **kiosztott)

    def kioszt(taskok_):   # az utód-rekord nem foglal: ugyanaz a gazda-lánc
        for t in tasktabla:
            if t['szal'] == f.szal and t['task'] in taskok_ and t['gep_eroforras'] in EROFORRASOK:
                kiosztott.setdefault(t['gep_eroforras'], t['task'])

    if taskok:
        for s in szabad:
            if s['szerep'] in ('szerkesztő', 'orkesztrátor') or not (keszenlet or f.allapot(s['lepes'])['kod'] == 'szabad'):
                continue
            if task_halmaz(tasktabla, s['szal'], s['lepes']) is None:
                continue   # nincs task: az élő lekérdezés (foglalók) sem kell
            foglaltak = foglalok(s)
            hs = task_halmaz(tasktabla, s['szal'], s['lepes'], foglaltak=foglaltak, tilalmak=f.tilalmak)
            kep, inditasok = taskindito(f, s, tasktabla, hs, szerepek, cimzett, most, keszenlet, foglaltak)
            # készenlétben szabad task nélkül a lépésszintű indítás marad, ismeretlen task-állapotnál nem
            if inditasok or not keszenlet or kep['ismeretlen']:
                inditok[s['lepes']] = (kep, inditasok)
                kioszt([t for r in inditasok if not r.get('utod_e') for t in r['taskok'] + r['lanc']])
    if taskok and keszenlet:   # KU12.6: a szabad taskos lépésekből csak az utód indítása (a gazda a sima `szabad --taskok`-kal indul)
        for s in f.lathato():
            if s['szerep'] in ('szerkesztő', 'orkesztrátor') or f.allapot(s['lepes'])['kod'] != 'szabad':
                continue
            if task_halmaz(tasktabla, s['szal'], s['lepes']) is None:
                continue
            foglaltak = foglalok(s)
            hs = task_halmaz(tasktabla, s['szal'], s['lepes'], foglaltak=foglaltak, tilalmak=f.tilalmak)
            kep, inditasok = taskindito(f, s, tasktabla, hs, szerepek, cimzett, most, keszenlet, foglaltak, csak_utod=True)
            if inditasok:
                inditok[s['lepes']] = (kep, inditasok)
                szabad.append(s)
    ki = []
    if f.figyelmeztetesek:
        ki.append('FIGYELMEZTETÉS: ' + '; '.join(dict.fromkeys(f.figyelmeztetesek)))
    ki.append('Szál: %s · %s · origin/main %s' % (f.szal, most.strftime('%Y-%m-%d %H:%M'), hash_ or 'ismeretlen'))
    if not szabad:
        ki.append('')
        ki.append('Nincs készenléti lépés.' if keszenlet else 'Nincs szabad lépés.')
        futo = [s['lepes'] for s in f.lathato() if f.allapot(s['lepes'])['kod'] == 'fut']
        ki.append('Futó lépések: %s.' % (', '.join(futo) or 'nincs'))
        all_ = [s['lepes'] for s in f.lathato() if f.allapot(s['lepes'])['kod'] == 'all']
        if all_:
            ki.append('Álló lépések (ELETKOR_ORA=%d óránál régebbi munka, nem indítandó): %s.' % (ELETKOR_ORA, ', '.join(all_)))
        return '\n'.join(ki), []
    mezok = []
    for s in szabad:
        ki.append('')
        ki.append('### %s %s' % (s['szal'], s['lepes']))
        if s['szerep'] == 'szerkesztő':
            ki.append('A szerkesztő elé: %s — kész-mérce: %s' % (s['leiras'], s['kesz_merce']))
            mezok.append({'lepes': s['lepes'], 'szerep': 'szerkesztő', 'mezok': None})
        elif s['szerep'] == 'orkesztrátor':
            ki.append('Az orkesztrátor saját lépése: %s — kész-mérce: %s' % (s['leiras'], s['kesz_merce']))
            mezok.append({'lepes': s['lepes'], 'szerep': 'orkesztrátor', 'mezok': None})
        elif s['lepes'] in inditok:
            kep, inditasok = inditok[s['lepes']]
            ki.append(taskok_sor(kep))
            ki += [nem_indithato_sor(*x) for x in kep.get('tiltott', {}).items()]
            if not inditasok:
                ki.append('Nincs indítandó task a lépésben.')
            for r in inditasok:
                ki.append('')
                if r['mezok'] is None:
                    ki.append(r['kulso_sor'])
                    continue
                gazda = r['gazda']
                b = r['becsles']
                if r.get('utod_e'):
                    ki.append('#### %s (utód, a %s után): %s' % (gazda[:1].upper() + gazda[1:], r['utana'], taskok_felirat(r['taskok'])))
                else:
                    ki.append('#### %s: %s' % (gazda[:1].upper() + gazda[1:], taskok_felirat(r['indulo'])))
                ki.append(becsles_sor(b, r.get('utod_e', False)))
                if r.get('keszenleti_utod'):
                    ki.append('Készenléti utód: ha a csere-pont (%s) utódja készenlétben fut, jel (SendMessage), ne indíts; '
                              'csak ha nincs, indítsd.' % r['keszenleti_utod'])
                _mezok_blokk(ki, r['mezok'])
                ki.append('Indítás után: mcp__ccd_session_mgmt__set_session_effort, effort: %s (az új session id-jére).' % r['set_session_effort'])
            mezok.append({'lepes': s['lepes'], 'szerep': s['szerep'], 'mezok': None, 'taskok': kep, 'taskindito': inditasok})
        else:
            # csak a szabad lépés taskjai jelennek meg (a nem szabad lépésé sehol)
            # hiányos indítási adat: ha a lépésnek nincs indítható taskja, a lépés sem kap indító mezőt
            nyitott = [t['task'] for t in tasktabla if t['szal'] == s['szal'] and _task_lepese(t['task']) == s['lepes']
                       and t['allapot'] == 'nyitott']
            tiltott = {t: f.tilalmak[t] for t in nyitott if t in f.tilalmak}
            tiltott_sorok = [nem_indithato_sor(*x) for x in tiltott.items()]
            halmaz = None
            if f.allapot(s['lepes'])['kod'] == 'szabad' and task_halmaz(tasktabla, s['szal'], s['lepes']) is not None:
                halmaz = task_halmaz(tasktabla, s['szal'], s['lepes'], foglaltak=foglalok(s), tilalmak=f.tilalmak)
                kioszt(halmaz[0]['szabad'])
            ki += tiltott_sorok
            if tiltott and (len(tiltott) == len(nyitott) or (halmaz and not halmaz[0]['szabad'])):
                mezok.append({'lepes': s['lepes'], 'szerep': s['szerep'], 'mezok': None, 'tiltott': tiltott})
                continue
            task_sorok = task_prompt_sorok(halmaz[0], halmaz[1], s['szal'], f.inditas) if halmaz else []
            m = indito_mezok(f, s, szerepek, cimzett, most, szerzodesek, kozos, keszenlet, task_sorok + tiltott_sorok)
            rekord = {'lepes': s['lepes'], 'szerep': s['szerep'], 'mezok': m}
            if halmaz is not None:
                rekord['taskok'] = halmaz[0]
            if tiltott:
                rekord['tiltott'] = tiltott
            mezok.append(rekord)
            _mezok_blokk(ki, m)
    return '\n'.join(ki), mezok


# ---------------------------------------------------------------------------
# A kesz parancs: egy task lezárásának gépi ellenőrzése (nem hív gh-t, nem fetchel, a táblát nem írja)
# ---------------------------------------------------------------------------
def _git(args, gyoker, idokorlat=60):
    """(kilépési kód, stdout) vagy None; -c core.quotepath=off (ékezetes útvonal is van), bájtként utf-8-ként dekódolva."""
    return _futtat(['git', '-c', 'core.quotepath=off'] + list(args), gyoker, idokorlat=idokorlat)


def valtozott_utak(gyoker, alap):
    """(a merge-base teljes hash-e, a tőle változott fájlok halmaza); (None, None), ha az alap nem oldható fel.

    A commitolt, az indexelt és a munkafa-változások (--no-renames), plusz a követetlen, nem ignorált fájlok;
    a halmaz útvonalankénti egyedi."""
    mb = _git(['merge-base', alap, 'HEAD'], gyoker)
    if mb is None or mb[0] != 0:
        return None, None
    base = mb[1].strip()
    if not base:
        return None, None
    utak = set()
    for args in (['diff', '--name-only', '--no-renames', base, 'HEAD'],        # commitolt
                 ['diff', '--name-only', '--no-renames', '--cached', base],    # indexelt
                 ['diff', '--name-only', '--no-renames', base],                # munkafa
                 ['ls-files', '--others', '--exclude-standard']):              # követetlen, nem ignorált
        r = _git(args, gyoker)
        if r is None or r[0] != 0:
            return None, None
        utak.update(x.strip() for x in r[1].split('\n') if x.strip())
    return base, utak


def engedett_utak(tabla, szal, sor):
    """A task saját irhato-ja és a tranzitív task-előfeltételeké (fugg, lépésszint-öröklés nélkül):
    egy ágon a függő task az előfeltétel diffjére épül."""
    sorok = {(t['szal'], t['task']): t for t in tabla}
    engedett = list(_ut_lista(sor['irhato']))
    latott, verem = set(), _ut_lista(sor['fugg'])
    while verem:
        kulcs = (szal, verem.pop())
        if kulcs in latott:
            continue
        latott.add(kulcs)
        t = sorok.get(kulcs)
        if t is None:
            continue
        engedett += _ut_lista(t['irhato'])
        verem += _ut_lista(t['fugg'])
    return engedett


def _folyamatfa_lol(p):
    """A folyamatfa lelövése: Windowson `taskkill /F /T /PID` (shell nélkül, a kimenete eldobva), máshol a
    folyamatcsoport SIGKILL-je; végül a közvetlen gyerekre is `kill()`. A gyerek és az általa indított, még élő
    leszármazottak állnak le; Windowson az a leszármazott, amelynek a szülője már kilépett (árva), nem érhető el."""
    try:
        if os.name == 'nt':
            subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            os.killpg(p.pid, signal.SIGKILL)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        p.kill()
    except OSError:
        pass


def ellenorzo_futtat(ellenorzo, gyoker, idokorlat):
    """(állapot, kimenet): az állapot '0', a kilépési kód, 'időtúllépés' vagy 'nem indult'; a kimenet a stdout+stderr.
    Az első szó (python) helyén sys.executable, shell nélkül. Időtúllépésnél és megszakításnál a gyerek és az általa indított,
    még élő leszármazottak leállnak (Windowson `taskkill /F /T`, máshol a folyamatcsoport SIGKILL-je); Windowson az a
    leszármazott, amelynek a szülője már kilépett (árva), nem érhető el. Időtúllépésnél a maradék kimenet olvasása legfeljebb
    5 mp-ig vár; ha az is lejár, a kimenet üres. Megszakításnál (bármilyen más kivételnél, `KeyboardInterrupt` is) a fa
    leáll, a kivétel változatlanul továbbdobódik."""
    try:
        args = shlex.split(ellenorzo or '')
    except ValueError:
        return 'nem indult', ''
    if not args:
        return 'nem indult', ''
    if args[0] == 'python':
        args[0] = sys.executable
    # saját folyamatcsoport: a fa lelövése a csoportra (máshol) vagy a taskkill /T-re (Windowson) épül
    indit = {'creationflags': subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == 'nt' else {'start_new_session': True}
    try:
        p = subprocess.Popen(args, cwd=gyoker, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, **indit)
    except (OSError, subprocess.SubprocessError):
        return 'nem indult', ''
    try:
        ki = p.communicate(timeout=idokorlat)[0]
    except subprocess.TimeoutExpired:
        _folyamatfa_lol(p)
        try:
            ki = p.communicate(timeout=5)[0]
        except subprocess.TimeoutExpired:
            ki = b''
        return 'időtúllépés', ki.decode('utf-8', errors='replace') if isinstance(ki, bytes) else (ki or '')
    except (OSError, subprocess.SubprocessError):
        _folyamatfa_lol(p)   # a communicate hibájánál se maradjon futó gyerek (a docstring szerint)
        return 'nem indult', ''
    except BaseException:   # megszakítás (KeyboardInterrupt is) vagy bármilyen más kivétel: a fa leáll, a kivétel továbbmegy
        _folyamatfa_lol(p)
        try:
            p.wait(timeout=5)
        except Exception:
            pass
        raise
    return str(p.returncode), ki.decode('utf-8', errors='replace')


def irhatosag_itelet(utak, sajat, engedett):
    """(a kimenet harmadik szegmense, mind írható-e): a változott utak halmaza a task írható fájljaihoz mérve."""
    kivul = sorted(u for u in utak if not any(_ut_fedi(u, e) for e in engedett))
    sajatban = [u for u in utak if any(_ut_fedi(u, e) for e in sajat)]
    if kivul:
        return 'írhatón kívül: %s' % ', '.join(kivul), False
    if not sajatban:
        return 'a saját írható fájl nem változott', False
    return '%d változott fájl, mind írható' % len(utak), True


def kesz_fa_hely():
    """A tiszta ellenőrző-worktree szülőkönyvtára: TERV_KESZ_FA_HELY; Windowson, ha van, D:\\Claude\\Bible-Study\\_kesz_fa; különben a temp."""
    kornyezet = os.environ.get('TERV_KESZ_FA_HELY')
    if kornyezet:
        return kornyezet
    if os.name == 'nt' and os.path.isdir(r'D:\Claude\Bible-Study'):
        return r'D:\Claude\Bible-Study\_kesz_fa'
    return tempfile.gettempdir()


def _van_commit(sha, gyoker):
    r = _git(['cat-file', '-e', '%s^{commit}' % sha], gyoker)
    return r is not None and r[0] == 0


def _commit_hash(ref, gyoker):
    r = _git(['rev-parse', '--verify', '-q', '%s^{commit}' % ref], gyoker)
    return r[1].strip() if r is not None and r[0] == 0 and r[1].strip() else None


def _szamok(ertek):
    """Vesszős lista elemei, üres elemek nélkül."""
    return [x.strip() for x in (ertek or '').split(',') if x.strip()]


def kesz_celpontok(pr, merge, alap, gyoker):
    """([(felirat, a diff két vége A, B, a mért fa commitja)], hibaüzenet): a `--pr` és `--merge` célpontjai.
    A felirat a PR-szám vagy a merge SHA; hiba esetén az első elem None."""
    celok = []   # (jelolo, A, B, fa_commit)
    if merge:
        for sha in _szamok(merge):
            if not _van_commit(sha, gyoker):
                return None, 'A merge-commit nem található: %s' % sha
            teljes = _commit_hash(sha, gyoker)
            szulo = _commit_hash('%s^1' % sha, gyoker)
            if not teljes or not szulo:
                return None, 'A merge-commit nem olvasható: %s' % sha
            celok.append((teljes, szulo, teljes, teljes))
        return celok, None
    for szam in _szamok(pr):
        adat = gh_pr_cel(szam, gyoker)
        if not isinstance(adat, dict):
            return None, 'A PR #%s nem olvasható / lezárt, nem beolvadt' % szam
        allapot = adat.get('state')
        mc = adat.get('mergeCommit')
        oid = mc.get('oid') if isinstance(mc, dict) else None
        fej = adat.get('headRefOid')
        if allapot == 'MERGED' and oid:
            cel = oid
        elif allapot == 'OPEN' and fej:
            cel = fej
        else:
            return None, 'A PR #%s nem olvasható / lezárt, nem beolvadt' % szam
        if not _van_commit(cel, gyoker):
            _git(['fetch', '-q', 'origin', 'main', 'pull/%s/head' % szam], gyoker, idokorlat=300)
            if not _van_commit(cel, gyoker):
                return None, 'A PR #%s commitja helyben nincs meg: %s' % (szam, cel)
        teljes = _commit_hash(cel, gyoker)
        if allapot == 'MERGED':
            a = _commit_hash('%s^1' % cel, gyoker)
        else:
            mb = _git(['merge-base', alap, cel], gyoker)
            a = mb[1].strip() if mb is not None and mb[0] == 0 else None
        if not teljes or not a:
            return None, 'A PR #%s diffjének alapja nem oldható fel (alap: %s)' % (szam, alap)
        celok.append((szam, a, teljes, teljes))
    return celok, None


def _fa_commit(celok, gyoker):
    """A célpont-commit, amelynek minden más célpont-commit őse; None, ha nincs ilyen."""
    for _j, _a, _b, c in celok:
        if all(c == d or (lambda r: r is not None and r[0] == 0)(_git(['merge-base', '--is-ancestor', d, c], gyoker))
               for _j2, _a2, _b2, d in celok):
            return c
    return None


def kotott_okok(ellenorzo):
    """A taskhoz kötött hibaokok: az ellenőrző parancs `--zart OK,OK` és `--ok OK` értékei (KI16-K)."""
    ki = []
    for m in re.finditer(r'(?:^|\s)--(?:zart|ok)[ =]([^\s]+)', ellenorzo or ''):
        ki += [x.strip() for x in m.group(1).split(',') if x.strip()]
    return list(dict.fromkeys(ki))


def ok_itelet(ellenorzo, gyoker):
    """(szöveg, rendben): a taskhoz kötött okok állapota a `gyoker` `adat/hibaokok.tsv`-jében (KI16-K; a szerkesztő, 2026-12-22:
    „Igen, add át”: a kész-jelölés az ok állapotát olvassa, nem a lapét). Kötött ok nélkül ('', True): a szabály változatlan.
    A hiányzó tábla vagy ok nem kész."""
    okok = kotott_okok(ellenorzo)
    if not okok:
        return '', True
    allapotok, fej = {}, None
    try:
        with open(os.path.join(gyoker, 'adat', 'hibaokok.tsv'), encoding='utf-8') as f:
            for s in f.read().replace('\r\n', '\n').split('\n'):
                if not s or s.startswith('#'):
                    continue
                m = s.split('\t')
                if fej is None:
                    fej = m
                    continue
                d = dict(zip(fej, m))
                allapotok[d.get('ok_id')] = d.get('allapot', '')
    except OSError:
        pass
    nem = [o for o in okok if allapotok.get(o) not in ('kesz', 'egyedi')]
    if nem:
        return ' · nem kész ok: %s' % ', '.join('%s (%s)' % (o, allapotok.get(o) or 'nincs sora') for o in nem), False
    return ' · %d ok kész' % len(okok), True


def _main_allapot(b, alap, gyoker):
    """A `b`-hez tartozó main-állapot: az `alap` első-szülő láncának legfrissebb, `b`-ből elérhető commitja (nem a mai,
    továbbment main). '' , ha `b` maga a láncon áll; None, ha a git-hívás hibázik."""
    lanc = _git(['rev-list', '--first-parent', alap, '^%s' % b], gyoker)
    if lanc is None or lanc[0] != 0:
        return None
    nem_elert = lanc[1].split()
    m = _commit_hash('%s^1' % nem_elert[-1] if nem_elert else alap, gyoker)
    if not m:
        return None
    return '' if m == _commit_hash(b, gyoker) else m


def _diff_utak(x, y, gyoker):
    """Az `x..y` diffben változott fájlok halmaza; None, ha a git-hívás hibázik."""
    r = _git(['diff', '--name-only', '--no-renames', x, y], gyoker)
    if r is None or r[0] != 0:
        return None
    return {u.strip() for u in r[1].split('\n') if u.strip()}


def _valtozas_alap_ota(a, m, gyoker):
    """(a gyűjtőág, a main) által a közös alapjuk óta változtatott fájlok; (None, None), ha a git-hívás hibázik."""
    r = _git(['merge-base', '--all', a, m], gyoker)
    if r is None or r[0] != 0 or not r[1].split():
        return None, None
    gyujto, fo = set(), set()
    for kozos in r[1].split():
        g, f = _diff_utak(kozos, a, gyoker), _diff_utak(kozos, m, gyoker)
        if g is None or f is None:
            return None, None
        gyujto |= g
        fo |= f
    return gyujto, fo


def behozott_utak(a, b, utak, alap, gyoker):
    """Az `utak` azon elemei, amelyeket a célpont csak az `alap`-ról (main) hozott be, nem a task írt (F241: gyűjtőágba olvadt
    PR-nál az `a..b` diff a közben beolvasztott main fájljait is tartalmazza). Behozott az a fájl, amelynek tartalma `b`-ben
    azonos a behozott main-állapot (M, `_main_allapot`) szerintivel (törlésnél: egyikben sincs), amelyet a gyűjtőág (`a`)
    az M-mel közös alapja óta nem változtatott, ÉS egyetlen saját (`a`-ból és M-ből sem elérhető, nem merge) commit sem
    nyúlt hozzá. Ha `b` maga a láncon áll (mainbe olvadt PR), vagy bármelyik git-hívás hibázik, nincs kivétel: a mérés a
    szigorúbb marad."""
    m = _main_allapot(b, alap, gyoker)
    if not m:
        return set()
    eltero = _diff_utak(m, b, gyoker)
    gyujto, _fo = _valtozas_alap_ota(a, m, gyoker)
    sajat = _git(['log', '--no-merges', '--no-renames', '--name-only', '--format=', b, '^%s' % a, '^%s' % m], gyoker)
    if eltero is None or gyujto is None or sajat is None or sajat[0] != 0:
        return set()
    return set(utak) - eltero - gyujto - {x.strip() for x in sajat[1].split('\n') if x.strip()}


def _blob(commit, ut, gyoker):
    """A fájl bájtjai a commitban; None, ha ott nincs. A git egyéb hibája OSError."""
    van = _git(['ls-tree', '--name-only', '--full-tree', commit, '--', ut], gyoker)
    if van is None or van[0] != 0:
        raise OSError('git ls-tree %s' % ut)
    if not van[1].strip():
        return None
    return subprocess.run(['git', 'cat-file', 'blob', '%s:%s' % (commit, ut)], cwd=gyoker, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, timeout=60, check=True).stdout


def main_megmaradt(regi, fo, uj):
    """A main változtatása (`regi` → `fo`) benne van-e `uj`-ban: 'megvan' / 'elveszett' / 'kerdeses'. A paraméterek bájtok,
    a nem létező fájl None. Megvan, ha a main változtatását `uj`-ra rámásolva semmi nem változik, vagy ütközésnél a main
    minden új sora ott áll, minden törölt sora hiányzik, és új sora a régi fájlban nem szerepelt. Elveszett, ha tisztán
    rámásolható volna, és a sorai sincsenek meg, vagy a fájl a main előtti állapotában áll. Minden más (áthelyezett vagy
    ismétlődő sor, egyéb ütközés, törlés, bináris fájl) kérdéses: gép nem dönt."""
    if uj == fo:
        return 'megvan'
    if uj == regi:
        return 'elveszett'
    if uj is None or fo is None:
        return 'kerdeses'
    if any(b'\0' in x for x in (regi or b'', fo, uj)):
        return 'kerdeses'
    regi_s, fo_s, uj_s = ((x or b'').replace(b'\r\n', b'\n') for x in (regi, fo, uj))
    mappa = tempfile.mkdtemp()
    try:
        nevek = []
        for nev, x in (('uj', uj_s), ('regi', regi_s), ('fo', fo_s)):
            nevek.append(os.path.join(mappa, nev))
            with open(nevek[-1], 'wb') as f:
                f.write(x)
        r = subprocess.run(['git', 'merge-file', '-p'] + nevek, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    finally:
        shutil.rmtree(mappa, ignore_errors=True)
    if r.returncode == 0 and r.stdout == uj_s:
        return 'megvan'
    if r.returncode > 127:      # a git hibája; 1..127 az ütközések száma
        return 'kerdeses'
    c_regi, c_fo, c_uj = (collections.Counter(x.split(b'\n')) for x in (regi_s, fo_s, uj_s))
    uj_sorok, torolt = c_fo - c_regi, c_regi - c_fo
    sorai_megvannak = all(c_uj[x] >= c_fo[x] for x in uj_sorok) and all(c_uj[x] <= c_fo[x] for x in torolt)
    if r.returncode == 0:
        return 'kerdeses' if sorai_megvannak else 'elveszett'
    egyertelmu = (uj_sorok or torolt) and not any(c_regi[x] for x in uj_sorok)
    return 'megvan' if sorai_megvannak and egyertelmu else 'kerdeses'


def visszacsinalt_utak(a, b, alap, gyoker):
    """(elveszett, kérdéses): a main változtatásai a gyűjtőággal (`a`) közös alap óta, amelyek `b`-ben nem a behozott
    main-állapot szerint állnak, és `main_megmaradt` szerint elvesztek, ill. géppel nem dönthetők el. Az írhatóságtól
    független, és a gyűjtőág által is írt fájlokra is áll. Mainbe olvadt célpontnál mindkettő üres; None, ha a git-hívás
    hibázik."""
    m = _main_allapot(b, alap, gyoker)
    if not m:
        return None if m is None else (set(), set())
    eltero = _diff_utak(m, b, gyoker)
    _gyujto, fo = _valtozas_alap_ota(a, m, gyoker)
    r = _git(['merge-base', '--all', a, m], gyoker)
    if eltero is None or fo is None or r is None or r[0] != 0:
        return None
    ki = {'megvan': set(), 'elveszett': set(), 'kerdeses': set()}
    try:
        for ut in fo & eltero:
            itelet = {main_megmaradt(_blob(k, ut, gyoker), _blob(m, ut, gyoker), _blob(b, ut, gyoker)) for k in r[1].split()}
            ki[itelet.pop() if len(itelet) == 1 else 'kerdeses'].add(ut)
    except (OSError, subprocess.SubprocessError):
        return None
    return ki['elveszett'], ki['kerdeses']


def kesz_pr_parancs(szal, task, alap, idokorlat, gyoker, pr, merge):
    """A `kesz --pr` / `--merge` ág: a célpontok diffjeinek uniója és az ellenőrző a mért fa tiszta worktree-jében.
    Kilépési kód: 0 KÉSZ, 1 NEM, 2 hiba."""
    if not szal or not task:
        print('A kesz parancs alakja: kesz <szál> <task>', file=sys.stderr)
        return 2
    try:
        tabla = task_tabla_olvas(gyoker)
    except TablaHiba as e:
        print('Hibás tábla: %s' % e, file=sys.stderr)
        return 2
    sor = next((t for t in tabla if t['szal'] == szal and t['task'] == task), None)
    if sor is None:
        print('Ismeretlen task: %s %s' % (szal, task), file=sys.stderr)
        return 2
    celok, hiba = kesz_celpontok(pr, merge, alap, gyoker)
    if celok is not None and not celok:
        hiba = 'Nincs célpont: a --pr / --merge értéke üres'
    if hiba:
        print(hiba, file=sys.stderr)
        return 2
    utak, visszacsinalt, kerdeses = set(), set(), set()
    for _j, a, b, _c in celok:
        r = _git(['diff', '--name-only', '--no-renames', a, b], gyoker)
        if r is None or r[0] != 0:
            print('A diff nem olvasható: %s..%s' % (a[:7], b[:7]), file=sys.stderr)
            return 2
        cel_utak = {x.strip() for x in r[1].split('\n') if x.strip()}
        utak.update(cel_utak - behozott_utak(a, b, cel_utak, alap, gyoker))
        main_utak = visszacsinalt_utak(a, b, alap, gyoker)
        if main_utak is None:
            print('A main behozott változtatásai nem mérhetők: %s..%s' % (a[:7], b[:7]), file=sys.stderr)
            return 2
        visszacsinalt |= main_utak[0]
        kerdeses |= main_utak[1]
    fa = _fa_commit(celok, gyoker)
    if fa is None:
        print('A PR-ok nem egy vonalon', file=sys.stderr)
        return 2
    harmadik, mind_irhato = irhatosag_itelet(utak, _ut_lista(sor['irhato']), engedett_utak(tabla, szal, sor))
    hely = None
    try:
        szulo = kesz_fa_hely()
        os.makedirs(szulo, exist_ok=True)
        hely = tempfile.mkdtemp(prefix='kesz-', dir=szulo)
        os.rmdir(hely)   # a `git worktree add` üres vagy nem létező célt kér
        r = _git(['worktree', 'add', '--detach', hely, fa], gyoker, idokorlat=300)
        if r is None or r[0] != 0:
            print('A worktree nem hozható létre: %s' % hely, file=sys.stderr)
            return 2
        allapot, kimenet = ellenorzo_futtat(sor['ellenorzo'], hely, idokorlat)
        ok_szoveg, okok_keszek = ok_itelet(sor['ellenorzo'], hely)
    finally:
        if hely is not None:
            _git(['worktree', 'remove', '--force', hely], gyoker, idokorlat=120)
            if os.path.exists(hely):
                shutil.rmtree(hely, ignore_errors=True)
            _git(['worktree', 'prune'], gyoker)
    if allapot != '0' and kimenet:   # bukáskor a kimenet utolsó 20 sora a stderr-re
        print('\n'.join(kimenet.replace('\r\n', '\n').rstrip('\n').split('\n')[-20:]), file=sys.stderr)
    kesz_ = allapot == '0' and mind_irhato and okok_keszek and not visszacsinalt
    if visszacsinalt:
        harmadik += ' · a main változtatása visszacsinálva: %s' % ', '.join(sorted(visszacsinalt))
    if kerdeses:
        harmadik += ' · FIGYELEM, nézd meg, megmaradt-e a main változtatása: %s' % ', '.join(sorted(kerdeses))
    if merge:
        veg = 'merge %s' % ','.join(j[:7] for j, _a, _b, _c in celok)
    else:
        veg = 'PR #%s' % ',#'.join(j for j, _a, _b, _c in celok)
    print('%s %s %s · ellenőrző %s%s · %s · fa %s · %s' % ('KÉSZ' if kesz_ else 'NEM', szal, task, allapot, ok_szoveg, harmadik, fa[:7], veg))
    return 0 if kesz_ else 1


def kesz_parancs(szal, task, alap, idokorlat, gyoker):
    """A kesz parancs: az ellenőrző lefuttatása és a diff írhatósága. Kilépési kód: 0 KÉSZ, 1 NEM, 2 hiba."""
    if not szal or not task:
        print('A kesz parancs alakja: kesz <szál> <task>', file=sys.stderr)
        return 2
    try:
        tabla = task_tabla_olvas(gyoker)
    except TablaHiba as e:
        print('Hibás tábla: %s' % e, file=sys.stderr)
        return 2
    sor = next((t for t in tabla if t['szal'] == szal and t['task'] == task), None)
    if sor is None:
        print('Ismeretlen task: %s %s' % (szal, task), file=sys.stderr)
        return 2
    base, utak = valtozott_utak(gyoker, alap)
    if base is None:
        print('Az alap nem oldható fel: %s' % alap, file=sys.stderr)
        return 2
    sajat = _ut_lista(sor['irhato'])
    engedett = engedett_utak(tabla, szal, sor)
    harmadik, mind_irhato = irhatosag_itelet(utak, sajat, engedett)
    allapot, kimenet = ellenorzo_futtat(sor['ellenorzo'], gyoker, idokorlat)
    ok_szoveg, okok_keszek = ok_itelet(sor['ellenorzo'], gyoker)
    if allapot != '0' and kimenet:   # bukáskor a kimenet utolsó 20 sora a stderr-re
        print('\n'.join(kimenet.replace('\r\n', '\n').rstrip('\n').split('\n')[-20:]), file=sys.stderr)
    kesz_ = allapot == '0' and mind_irhato and okok_keszek
    print('%s %s %s · ellenőrző %s%s · %s · alap %s' % ('KÉSZ' if kesz_ else 'NEM', szal, task, allapot, ok_szoveg, harmadik, base[:7]))
    return 0 if kesz_ else 1


EREDMENY_FEJ = ('tetel', 'allapot', 'ok', 'commit')
EREDMENY_ALLAPOTOK = ('atment', 'alap_bukas', 'bukott')


def eredmeny_parancs(mappa, gyoker):
    """Az `eredmeny <mappa>` parancs: a task termékét (`<mappa>/eredmeny.tsv`) méri. 0: átment; 1: okonként egy sor;
    2: hibás hívás. split('\t'), nem csv; `#` sor nem megjegyzés (a tétel neve kezdődhet vele)."""
    if not mappa:
        print('Az eredmeny parancs alakja: eredmeny <mappa>', file=sys.stderr)
        return 2
    ut = os.path.join(mappa, 'eredmeny.tsv')
    try:
        with open(ut, encoding='utf-8-sig', newline='') as f:
            sorok = [(n, x) for n, x in enumerate(f.read().replace('\r\n', '\n').split('\n'), 1) if x.strip()]
    except (OSError, UnicodeDecodeError) as e:
        print('nem olvasható: %s (%s)' % (ut, type(e).__name__))
        return 1
    if not sorok or tuple(sorok[0][1].split('\t')) != EREDMENY_FEJ:
        print('hibás fejléc: %s (várt: %s)' % (ut, ', '.join(EREDMENY_FEJ)))
        return 1
    okok, tetelek, commitok, alap = [], set(), [], 0
    if len(sorok) == 1:
        okok.append('nincs adatsor')
    for n, x in sorok[1:]:
        m = x.split('\t')
        if len(m) != len(EREDMENY_FEJ):
            okok.append('%d. sor: %d oszlopos (%d kell)' % (n, len(m), len(EREDMENY_FEJ)))
            continue
        tetel, allapot, ok, commit = (v.strip() for v in m)
        if not tetel:
            okok.append('%d. sor: üres tétel' % n)
        elif tetel in tetelek:
            okok.append('%d. sor: a tétel kétszer áll (%s)' % (n, tetel))
        tetelek.add(tetel)
        if allapot not in EREDMENY_ALLAPOTOK:
            okok.append('%d. sor: érvénytelen állapot (%r)' % (n, allapot))
        elif allapot == 'bukott':
            okok.append('%d. sor: bukott tétel (%s)' % (n, tetel))
        elif allapot == 'alap_bukas':
            alap += 1
            if ok in ('', '-'):
                okok.append('%d. sor: alap_bukas ok nélkül (%s)' % (n, tetel))
        commitok.append(commit)
    kulonbozo = list(dict.fromkeys(commitok))
    if len(kulonbozo) > 1:
        okok.append('a sorok commitja nem azonos (%d féle)' % len(kulonbozo))
    for c in kulonbozo:
        if not re.match(r'[0-9a-f]{40}\Z', c):
            okok.append('a commit nem 40 hexes hash (%r)' % c)
        elif not _van_commit(c, gyoker):
            okok.append('a commit nem létezik a repóban (%s)' % c)
    for o in okok:
        print('nem ment át: %s' % o)
    if not okok:
        print('átment: %d tétel (ebből alap_bukas: %d), commit %s' % (len(sorok) - 1, alap, kulonbozo[0]))
    return 1 if okok else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description='Az adat/terv_lepesek.tsv feladatgráfjának futtatója')
    ap.add_argument('parancs', choices=('allapot', 'szabad', 'kesz', 'brief', 'indulhat', 'eredmeny'),
                    help='indulhat: hely és keret futás előtt (--keret kötelező), a függéseket nem nézi; '
                         'eredmeny <mappa>: a task termékét (eredmeny.tsv) méri')
    ap.add_argument('szal', nargs='?', default=None,
                    help='a szál; elhagyva az egyetlen szál, amelynek van nem kész, nem elvetett, szerepes sora (eredmeny: a mappa)')
    ap.add_argument('task', nargs='?', default=None, help='a task azonosítója, lépés.n alakban (kesz; brief: vesszős lista is)')
    ap.add_argument('--cimzett', default=None, help='a session-id, ahová a KÉRDÉS/ÁLLAPOT/KÉSZ megy (szabad)')
    ap.add_argument('--alap', default='origin/main', help='a diff alapja (kesz)')
    ap.add_argument('--pr', default=None,
                    help='PR-szám(ok) vesszővel; a mért diff a PR-ok diffjeinek uniója, az ellenőrző a merge-commit tiszta worktree-jében fut (kesz)')
    ap.add_argument('--merge', default=None, help='tesztre: merge-commit SHA(-k) vesszővel (kesz, gh nélkül)')
    ap.add_argument('--idokorlat', type=int, default=900, help='az ellenőrző időkorlátja másodpercben (kesz)')
    ap.add_argument('--offline', action='store_true', help='nem hív gh-t és git-et')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--taskok', action='store_true', help='gazdánként egy indítás a lépés taskjaiból (szabad)')
    ap.add_argument('--keszenlet', action='store_true', help='készenléti indítás: azok a lépések, amelyeknek minden nem kész függése fut (szabad)')
    ap.add_argument('--mind', action='store_true', help='az üres szerepű (régi) sorok is látszanak (csak allapot)')
    ap.add_argument('--keret', type=float, default=None, help='a mai heti keret-százalék (indulhat)')
    ap.add_argument('--ut', default=None, help='a mappa, amelynek meghajtóján a szabad hely számít; alap: a gyökér (indulhat)')
    ap.add_argument('--szabad-gb', type=float, default=None, help='a mért szabad hely felülírása (indulhat; másik géphez, teszthez)')
    ap.add_argument('--gyoker', default=GYOKER, help=argparse.SUPPRESS)
    try:
        a = ap.parse_args(argv)
    except SystemExit as e:
        return 2 if e.code else 0
    if a.pr is not None and a.merge is not None:
        print('A --pr és a --merge egymást kizárja', file=sys.stderr)
        return 2
    if a.taskok and a.parancs != 'szabad':
        print('A --taskok csak a szabad parancsnál használható', file=sys.stderr)
        return 2
    if a.parancs == 'eredmeny':   # a `szal` helyén a mappa áll
        return eredmeny_parancs(a.szal, a.gyoker)
    if a.parancs == 'indulhat':   # a task-tábla állapota, hely és keret; a függéseket nem nézi
        return indulhat_parancs(a.szal, a.task, a.gyoker, a.keret, a.ut, a.szabad_gb)
    if a.parancs == 'brief':   # csak a táblákból: nem hív gh-t, nem fetchel
        return brief_parancs(a.szal, a.task, a.gyoker, a.json)
    if a.parancs == 'kesz' and (a.pr is not None or a.merge is not None):
        return kesz_pr_parancs(a.szal, a.task, a.alap, a.idokorlat, a.gyoker, a.pr, a.merge)
    if a.parancs == 'kesz':   # nem hív gh-t, nem fetchel, a táblát nem írja
        return kesz_parancs(a.szal, a.task, a.alap, a.idokorlat, a.gyoker)
    if a.szal is None:
        try:
            jeloltek = nyitott_szalak(a.gyoker)
        except TablaHiba as e:
            print('Hibás tábla: %s' % e, file=sys.stderr)
            return 2
        if not jeloltek:
            print('Nincs nyitott, szerepes lépésű szál.')
            return 0
        if len(jeloltek) > 1:
            print('Válassz szálat: %s' % ', '.join(jeloltek), file=sys.stderr)
            return 2
        a.szal = jeloltek[0]
    if a.szal not in SZALAK:
        print('Ismeretlen szál: %s (ismert: %s)' % (a.szal, ', '.join(sorted(SZALAK))), file=sys.stderr)
        return 2
    try:
        f = Futtato(a.gyoker, a.szal, offline=a.offline)
    except TablaHiba as e:
        print('Hibás tábla: %s' % e, file=sys.stderr)
        return 2
    if not a.offline:
        if not fetch_origin(a.gyoker):
            f.figyelmeztetesek.append('a git fetch origin nem sikerült: az ágak állapota elavult lehet')
    f.szamol_mind()
    most = datetime.datetime.now()
    hash_ = None if a.offline else main_hash(a.gyoker)
    cimzett = a.cimzett
    if a.parancs == 'szabad' and a.taskok and not cimzett:   # csak a --taskok módban: a futtató session azonosítója
        cimzett = os.environ.get('CLAUDE_CODE_HOST_SESSION_ID', '').strip()
    if a.parancs == 'szabad' and not cimzett:
        cimzett = '<CÍMZETT>'
        f.figyelmeztetesek.append('nincs --cimzett: a Címzett sorban a <CÍMZETT> helyőrző áll')
    if a.parancs == 'allapot':
        if a.json:
            print(json.dumps({'szal': a.szal, 'ido': most.isoformat(timespec='minutes'), 'main': hash_, 'figyelmeztetesek': f.figyelmeztetesek,
                              'lepesek': [lepes_rekord(f, s) for s in f.lathato(a.mind)]}, ensure_ascii=False, indent=1))
        else:
            print(allapot_kimenet(f, a.mind, most, hash_))
    else:
        szoveg, mezok = szabad_kimenet(f, cimzett, most, hash_, a.keszenlet, a.taskok)
        if a.json:
            print(json.dumps({'szal': a.szal, 'ido': most.isoformat(timespec='minutes'), 'main': hash_, 'figyelmeztetesek': f.figyelmeztetesek,
                              'szabad': mezok}, ensure_ascii=False, indent=1))
        else:
            print(szoveg)
    return 0


if __name__ == '__main__':
    sys.exit(main())
