#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
akadaly_szemle.py -- gépi akadály-jelentés az integrátor napi akadály-szemléjéhez (DT1019; MUNKAMENET „Az integrátor
munkarendje”, „Az út őre”). Csak olvas, semmit nem javít és nem ír (a `--ki` fájlon kívül).

Használat (a repó gyökeréből):
    python eszkozok/akadaly_szemle.py [--nap 7] [--naplo <út>]... [--ki <fájl>] [--json]
        [--repo <tulajdonos/név>] [--nincs-gh] [--nincs-vps] [--vps-host biblialex-vps]

Három forrás; minden szám mellett proveniencia-sor (`scope=… | forras=… | ts=…`, CLAUDE.md 1. szabály):
  1. Gépsor-várakozás: a `~/.pardes/gepsor_naplo.tsv` (F252; olvasó: `gepsor.naplo_olvas`/`naplo_osszesit`, nem duplikálva).
     A `--naplo` többször is megadható (a helyi gép naplói). A VPS naplóját (`~/.pardes/gepsor_naplo.tsv`) a szemle maga
     hozza le `ssh <vps-host>`-on át (F258), és külön sorban, külön szakaszban mutatja (a két gép egyidejű terhelését nem méri);
     ha a VPS nem érhető el, a szakasz „nem mért”, az ok kiírva, a jelentés nem bukik. Munkakönyvtáranként és módonként
     (rendes / hátul): jegyek, várt és futott perc, leghosszabb várakozások. A VPS naplójának időbélyege a VPS helyi ideje:
     az ablak szélét a VPS zónájához igazítjuk (a zóna a jelentésben áll).
  2. PR-ok és CI (`gh`): merge-ig eltelt idő, a PR commitjainak száma (a pusholt fejek közelítése: egy commit nem feltétlenül
     egy push), bukott CI-futások és az ismétlődő bukott jobnevek.
  3. Session-cserék oka: csak az olcsón kinyerhető: a `naplok/*atado*` fájlok (kis- és nagybetűs névvel, `ATADO` is) száma és
     első git-dátuma a main-en, és a nyitott (még nem a main-en lévő) ágakon, a helyi `origin/*` hivatkozásokból (nem fetch-el:
     az utolsó fetch állapota). Az átiratot nem olvassa; ahol nincs olcsó forrás, „nem mért”.
Ha egy forrás nem érhető el (nincs napló, nincs `gh`), a szakasz „nem mért”, és az ok ott áll: hiányt nem tölt ki.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

KONYVTAR = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(KONYVTAR)
if KONYVTAR not in sys.path:
    sys.path.insert(0, KONYVTAR)

import gepsor  # noqa: E402  (a napló olvasója és összesítője: nem duplikáljuk)

TOP_VARAKOZAS = 5
PR_LAPMERET = 40            # napi lekérdezésenként ennyi PR (több nem fér a gh csomópont-korlátjába)
CI_LIMIT = 500               # a `gh run list` felső korlátja; ha az ablak betelik vele, a jelentés jelzi
BUKAS_RESZLET_KORLAT = 40   # ennyi bukott futás jobjait kérdezzük le (egy gh-hívás futásonként)


def ts_most():
    return datetime.now().astimezone().isoformat(timespec='seconds')


def prov(scope, forras):
    return 'scope=%s | forras=%s | ts=%s' % (scope, forras, ts_most())


def utolso_elem(ut):
    """Az útvonal utolsó eleme, a Windows- és a POSIX-elválasztóra is (a naplók más gépről is jöhetnek)."""
    return re.split(r'[\\/]', (ut or '').rstrip('\\/'))[-1]


def perc(mp):
    return round(mp / 60.0, 1)


# ---------- 1. gépsor-várakozás ----------

def gepsor_szakasz(utak, nap, most=None):
    forras = ' + '.join(utak)
    scope = 'gépsor-napló, utolsó %s nap' % ('%g' % nap)
    jegyek = []
    olvasott = []
    for ut in utak:
        sorok = gepsor.naplo_olvas(ut)
        olvasott.append((ut, len(sorok)))
        for k, v in gepsor.naplo_osszesit(sorok).items():
            v = dict(v)
            v['jegy'] = k
            v['naplo'] = ut
            jegyek.append(v)
    if not any(n for _u, n in olvasott):
        return {'mert': False, 'ok': 'a napló hiányzik vagy üres (%s)' % forras,
                'proveniencia': prov(scope, forras)}
    hatar = (most or datetime.now()) - timedelta(days=nap)
    hatar_s = hatar.strftime('%Y-%m-%dT%H:%M:%S')
    jegyek = [j for j in jegyek if (j['belep'] or j['indul'] or j['vege'] or '') >= hatar_s]
    csoport = {}
    for j in jegyek:
        kulcs = (utolso_elem(j['worktree']) or '?', j['mod'] or '?')
        c = csoport.setdefault(kulcs, {'worktree': kulcs[0], 'mod': kulcs[1], 'jegy': 0, 'vart_perc': 0.0,
                                       'futott_perc': 0.0, 'vege_nelkul': 0})
        c['jegy'] += 1
        c['vart_perc'] += (j['vart_mp'] or 0) / 60.0
        c['futott_perc'] += (j['futott_mp'] or 0) / 60.0
        if not j['vege']:
            c['vege_nelkul'] += 1
    csop = sorted(csoport.values(), key=lambda c: -c['vart_perc'])
    for c in csop:
        c['vart_perc'] = round(c['vart_perc'], 1)
        c['futott_perc'] = round(c['futott_perc'], 1)
    leghosszabb = sorted((j for j in jegyek if j['vart_mp']), key=lambda j: -j['vart_mp'])[:TOP_VARAKOZAS]
    return {
        'mert': True,
        'jegyek': len(jegyek),
        'vart_perc_ossz': round(sum((j['vart_mp'] or 0) for j in jegyek) / 60.0, 1),
        'futott_perc_ossz': round(sum((j['futott_mp'] or 0) for j in jegyek) / 60.0, 1),
        'vege_nelkul': sum(1 for j in jegyek if not j['vege']),
        'munkakonyvtaranként': csop,
        'leghosszabb_varakozas': [
            {'belep': j['belep'], 'mod': j['mod'], 'vart_perc': perc(j['vart_mp']),
             'futott_perc': None if j['futott_mp'] is None else perc(j['futott_mp']),
             'worktree': utolso_elem(j['worktree']), 'leiras': j['leiras']}
            for j in leghosszabb],
        'proveniencia': prov(scope, forras),
    }


VPS_HOST = 'biblialex-vps'
VPS_NAPLO = '~/.pardes/gepsor_naplo.tsv'
VPS_IDOKORLAT = 45


def vps_naplo_lehoz(host=VPS_HOST, run=subprocess.run):
    """A VPS gépsor-naplója: (szöveg, zóna_ora_perc, ok). Hiba esetén (None, None, ok): a jelentés nem bukik. Az első kimeneti sor
    a VPS `date +%z` zónája, utána a napló."""
    try:
        p = run(['ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=10', host, 'date +%z; cat ' + VPS_NAPLO],
                capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=VPS_IDOKORLAT)
    except (OSError, subprocess.SubprocessError) as e:
        return None, None, 'a VPS nem érhető el (%s: %s)' % (type(e).__name__, str(e)[:120])
    if p.returncode != 0:
        return None, None, 'a VPS nem érhető el (ssh kilépési kód %s: %s)' % (p.returncode, (p.stderr or '').strip()[:160])
    fej, _, torzs = (p.stdout or '').partition('\n')
    m = re.fullmatch(r'([+-])(\d{2})(\d{2})', fej.strip())
    if not m:
        return None, None, 'a VPS válasza értelmezhetetlen (zóna-sor: %r)' % fej[:30]
    perc_ = (int(m.group(2)) * 60 + int(m.group(3))) * (1 if m.group(1) == '+' else -1)
    return torzs, perc_, ''


def vps_szakasz(nap, lehoz=vps_naplo_lehoz, helyi_most=None, host=VPS_HOST):
    """A VPS gépsor-szakasza a lehozott naplóból. A napló ts-e a VPS helyi ideje, ezért az ablak szélét a VPS zónájában számoljuk."""
    scope = 'VPS gépsor-napló, utolsó %s nap' % ('%g' % nap)
    forras = 'ssh %s %s' % (host, VPS_NAPLO)
    szoveg, zona, ok = lehoz()
    if szoveg is None:
        return {'mert': False, 'ok': ok, 'proveniencia': prov(scope, forras)}
    tmp = tempfile.mkdtemp(prefix='akadaly_vps_')
    try:
        ut = os.path.join(tmp, 'gepsor_naplo.tsv')
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)
        # a VPS „most”-a a saját zónájában (a napló ts-e helyi idő zónajel nélkül)
        most = (helyi_most or datetime.now(timezone.utc)).astimezone(timezone(timedelta(minutes=zona))).replace(tzinfo=None)
        sz = gepsor_szakasz([ut], nap, most=most)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    sz['proveniencia'] = prov(scope, forras)
    sz['vps_zona_perc'] = zona
    if not sz['mert']:
        sz['ok'] = 'a VPS naplója üres vagy olvashatatlan'
    return sz


# ---------- 2. PR-ok és CI (gh) ----------

def gh_json(args, repo=None, idokorlat=120):
    """A `gh` hívása, JSON-t ad; hiba esetén (None, ok)."""
    cmd = ['gh'] + args
    if repo:
        cmd += ['--repo', repo]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', timeout=idokorlat, cwd=GYOKER)
    except (OSError, subprocess.SubprocessError) as e:
        return None, 'a gh nem futtatható: %s' % e
    if p.returncode != 0:
        return None, 'gh hiba (%d): %s' % (p.returncode, (p.stderr or '').strip()[:200])
    try:
        return json.loads(p.stdout or 'null'), None
    except ValueError as e:
        return None, 'a gh kimenete nem JSON: %s' % e


def _idoparse(s):
    return datetime.fromisoformat(s.replace('Z', '+00:00'))


def _percek(a, b):
    return (b - a).total_seconds() / 60.0


def _median(xs):
    xs = sorted(xs)
    if not xs:
        return None
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2.0


def pr_szakasz(nap, repo=None, gh=gh_json, most=None):
    scope = 'PR-ok és CI, utolsó %s nap' % ('%g' % nap)
    forras = 'gh pr list / gh run list' + (' --repo ' + repo if repo else '')
    most = most or datetime.now(timezone.utc)
    hatar = most - timedelta(days=nap)
    # a `commits` mező miatt a gh csomópont-korlátja miatt a lekérdezés napi darabokban megy (limit PR_LAPMERET);
    # ha egy darab betelik, felezzük az időtartományt (legfeljebb 1 órás darabig; ott marad a csonkolás jelzése)
    prek = []
    csonkolt = []
    hiba = [None]

    def darab(a, b):
        d, o = gh(['pr', 'list', '--state', 'merged', '--limit', str(PR_LAPMERET), '--search',
                   'merged:%s..%s' % (a.strftime('%Y-%m-%dT%H:%M:%SZ'), b.strftime('%Y-%m-%dT%H:%M:%SZ')),
                   '--json', 'number,title,createdAt,mergedAt,commits'], repo)
        if d is None:
            hiba[0] = o
            return None
        if len(d) >= PR_LAPMERET:
            if (b - a) > timedelta(hours=1):
                k = a + (b - a) / 2
                x = darab(a, k)
                y = darab(k + timedelta(seconds=1), b)
                return None if x is None or y is None else x + y
            csonkolt.append(a.strftime('%Y-%m-%dT%H'))
        return d

    nap_db = int(-(-nap // 1)) + 1   # ceil(nap)+1: az ablak határának napja is benne van (a pontos szűrést a `hatar` végzi)
    for i in range(nap_db):
        nap0 = (most - timedelta(days=i)).replace(hour=0, minute=0, second=0, microsecond=0)
        d = darab(nap0, nap0 + timedelta(hours=23, minutes=59, seconds=59))
        if d is None:
            prek = None
            break
        prek += d
    ok = hiba[0]
    if prek is None:
        return {'mert': False, 'ok': ok, 'proveniencia': prov(scope, forras)}
    egyedi = {}
    for p in prek:
        egyedi[p['number']] = p
    prek = list(egyedi.values())
    prek = [p for p in prek if p.get('mergedAt') and _idoparse(p['mergedAt']) >= hatar]
    sorok = []
    for p in prek:
        sorok.append({'szam': p['number'], 'cim': p['title'],
                      'merge_ig_perc': round(_percek(_idoparse(p['createdAt']), _idoparse(p['mergedAt'])), 1),
                      'commit': len(p.get('commits') or [])})
    futasok, ok2 = gh(['run', 'list', '--limit', str(CI_LIMIT), '--json',
                       'databaseId,conclusion,name,headBranch,createdAt,event'], repo)
    bukott = []
    jobnevek = {}
    reszlet_ok = None
    ci_csonkolt = False
    ci_legregebbi = None
    jobnev_hiba = 0
    if futasok is None:
        reszlet_ok = ok2
    else:
        ci_csonkolt = len(futasok) >= CI_LIMIT   # a nyers lista hossza dönt, nem az ablakra szűrté
        ci_legregebbi = min((f['createdAt'] for f in futasok if f.get('createdAt')), default=None)
        futasok = [f for f in futasok if f.get('createdAt') and _idoparse(f['createdAt']) >= hatar]
        bukott = [f for f in futasok if f.get('conclusion') == 'failure']
        for f in bukott[:BUKAS_RESZLET_KORLAT]:
            r, _o = gh(['run', 'view', str(f['databaseId']), '--json', 'jobs'], repo)
            if r is None:
                jobnev_hiba += 1
            for jb in (r or {}).get('jobs', []):
                if jb.get('conclusion') == 'failure':
                    jobnevek[jb['name']] = jobnevek.get(jb['name'], 0) + 1
    ismetlodo = sorted(((n, c) for n, c in jobnevek.items() if c >= 2), key=lambda x: (-x[1], x[0]))
    return {
        'mert': True,
        'merge_elt_pr': len(sorok),
        'merge_ig_perc_median': None if not sorok else round(_median([s['merge_ig_perc'] for s in sorok]), 1),
        'merge_ig_perc_max': None if not sorok else max(s['merge_ig_perc'] for s in sorok),
        'commit_ossz': sum(s['commit'] for s in sorok),
        'commit_per_pr': None if not sorok else round(sum(s['commit'] for s in sorok) / float(len(sorok)), 2),
        'leghosszabb_prek': sorted(sorok, key=lambda s: -s['merge_ig_perc'])[:TOP_VARAKOZAS],
        'legtobb_commit_prek': sorted(sorok, key=lambda s: -s['commit'])[:TOP_VARAKOZAS],
        'csonkolt_napok': csonkolt,
        'ci_futas': None if futasok is None else len(futasok),
        'ci_csonkolt': ci_csonkolt,
        'ci_legregebbi_nyers_futas': ci_legregebbi,
        'jobnev_lekeres_hiba': jobnev_hiba,
        'ci_bukott_futas': None if futasok is None else len(bukott),
        'bukott_job_reszlet_futasra': min(len(bukott), BUKAS_RESZLET_KORLAT),
        'ismetlodo_bukott_jobok': [{'job': n, 'db': c} for n, c in ismetlodo],
        'ci_nem_mert': reszlet_ok,
        'proveniencia': prov(scope, forras),
    }


# ---------- 3. session-cserék (átadó jegyzetek) ----------


ATADO_UTVONAL = ':(icase)naplok/*atado*'   # kis- és nagybetűs névvel is (a `*atado*` minta ATADO-t nem látta)


def _git(args, idokorlat=60):
    p = subprocess.run(['git'] + args, capture_output=True, text=True, encoding='utf-8', timeout=idokorlat, cwd=GYOKER)
    if p.returncode != 0:
        raise OSError('git hiba: %s' % (p.stderr or '').strip()[:200])
    return p.stdout


def _atado_fajlok(naplo_kimenet):
    """A `git log --name-only --format=@@%cs` kimenetéből [(dátum, fájl)]."""
    datum = None
    ki = []
    for sor in naplo_kimenet.splitlines():
        sor = sor.strip()
        if sor.startswith('@@'):
            datum = sor[2:]
        elif sor and datum:
            ki.append((datum, sor))
    return ki


def nyitott_agak_atadoi(hatar, git=_git):
    """A nem a main-en, hanem nyitott ágon lévő átadók: [(dátum, fájl, ág)] (csak az ablakban módosult `origin/*` ágak; az utolsó
    fetch állapota). Hibánál (None, ok)."""
    try:
        agak = git(['for-each-ref', '--format=%(refname:short) %(committerdate:short)', 'refs/remotes/origin'])
        ki = []
        for sor in agak.splitlines():
            ag, _, datum = sor.rpartition(' ')
            if not ag or ag in ('origin', 'origin/HEAD', 'origin/main') or datum < hatar:
                continue
            for d, f in _atado_fajlok(git(['log', '--diff-filter=A', '--name-only', '--format=@@%cs', 'origin/main..' + ag,
                                          '--', ATADO_UTVONAL])):
                ki.append((d, f, ag))
        return ki, ''
    except (OSError, subprocess.SubprocessError) as e:
        return None, 'a nyitott ágak átadói nem olvashatók: %s' % e


def atado_szakasz(nap, most=None, git=_git):
    scope = 'átadó jegyzetek (naplok/*atado*, kis- és nagybetűvel), utolsó %s nap' % ('%g' % nap)
    forras = 'git log origin/main naplok/*atado* + origin/* nyitott ágak'
    try:
        fajlok = _atado_fajlok(git(['log', '--diff-filter=A', '--name-only', '--format=@@%cs', 'origin/main', '--', ATADO_UTVONAL]))
    except (OSError, subprocess.SubprocessError) as e:
        return {'mert': False, 'ok': 'git nem futtatható: %s' % e, 'proveniencia': prov(scope, forras)}
    hatar = ((most or datetime.now()) - timedelta(days=nap)).strftime('%Y-%m-%d')
    friss = [(d, f) for d, f in fajlok if d >= hatar]
    agon, agon_ok = nyitott_agak_atadoi(hatar, git)
    main_nevek = set(f for _d, f in fajlok)
    latott = set()
    uj = []
    for d, f, a in sorted(agon or []):   # egymásra épülő ágaknál ugyanaz a fájl egyszer számít
        if f not in main_nevek and f not in latott and d >= hatar:
            latott.add(f)
            uj.append((d, f, a))
    return {
        'mert': True,
        'atado_osszes': len(fajlok),
        'atado_az_ablakban': len(friss),
        'fajlok_az_ablakban': [{'datum': d, 'fajl': f} for d, f in sorted(friss)],
        'nyitott_agon': None if agon is None else len(uj),
        'nyitott_ag_fajlok': [] if agon is None else [{'datum': d, 'fajl': f, 'ag': a} for d, f, a in sorted(uj)],
        'nyitott_ag_ok': agon_ok,
        'ok_szerint': 'nem mért (az átadók prózája őrzi az okot; átiratot nem olvasunk)',
        'proveniencia': prov(scope, forras),
    }


# ---------- kimenet ----------

def markdown(j):
    s = ['# Akadály-szemle (gépi jelentés)', '',
         '_%s; ablak: %s nap; csak olvas, nem javít_' % (j['ts'], '%g' % j['nap']), '']
    s += ['## 1. Gépsor-várakozás', '']
    gepek = [('helyi gép', j['gepsor'])]
    if 'gepsor_vps' in j:
        gepek.append(('VPS', j['gepsor_vps']))
    for gnev, g in gepek:
        s += ['### %s' % gnev, '']
        if not g['mert']:
            s += ['**nem mért** — %s' % g['ok']]
        else:
            s += ['Jegy: %d (vég nélkül: %d); várt: %.1f perc; futott: %.1f perc.' %
                  (g['jegyek'], g['vege_nelkul'], g['vart_perc_ossz'], g['futott_perc_ossz'])]
            if 'vps_zona_perc' in g:
                z = g['vps_zona_perc']
                s.append('A napló ideje a VPS helyi ideje (UTC%s%02d:%02d); az ablak szélét ehhez igazítottuk.' %
                         ('+' if z >= 0 else '-', abs(z) // 60, abs(z) % 60))
            s += ['', '| munkakönyvtár | mód | jegy | várt perc | futott perc |', '|---|---|---|---|---|']
            for c in g['munkakonyvtaranként']:
                s.append('| %s | %s | %d | %.1f | %.1f |' % (c['worktree'], c['mod'], c['jegy'], c['vart_perc'], c['futott_perc']))
            if g['leghosszabb_varakozas']:
                s += ['', 'Leghosszabb várakozások:']
                for w in g['leghosszabb_varakozas']:
                    s.append('- %s · %s · várt %.1f perc · %s · %s' % (w['belep'], w['mod'], w['vart_perc'], w['worktree'], w['leiras']))
        s += ['', '`%s`' % g['proveniencia'], '']
    p = j['pr']
    s += ['## 2. PR-ok és CI', '']
    if not p['mert']:
        s += ['**nem mért** — %s' % p['ok']]
    else:
        s += ['Merge-elt PR: %d; merge-ig (perc): medián %s, legtöbb %s; commit: %d összesen, %s/PR (a pusholt fejek közelítése).%s' %
              (p['merge_elt_pr'], p['merge_ig_perc_median'], p['merge_ig_perc_max'], p['commit_ossz'], p['commit_per_pr'],
               ' CSONKOLT napok (≥%d PR): %s.' % (PR_LAPMERET, ', '.join(p['csonkolt_napok'])) if p['csonkolt_napok'] else '')]
        if p['ci_nem_mert']:
            s.append('CI-futások: **nem mért** — %s' % p['ci_nem_mert'])
        else:
            s.append('CI-futás: %d%s, ebből bukott: %d (jobnevek %d futásra lekérdezve).' %
                     (p['ci_futas'], ' (CSONKOLT: a %d-es korlát betelt, a legrégebbi lekért futás %s: a tényleges lefedett időszak ennél rövidebb)' % (CI_LIMIT, p['ci_legregebbi_nyers_futas']) if p['ci_csonkolt'] else '',
                      p['ci_bukott_futas'], p['bukott_job_reszlet_futasra'] - p['jobnev_lekeres_hiba']))
            if p['jobnev_lekeres_hiba']:
                s.append('FIGYELEM: %d futás jobnevei nem kérdezhetők le (gh hiba): az ismétlődő-lista hiányos.' % p['jobnev_lekeres_hiba'])
            if p['ismetlodo_bukott_jobok']:
                s.append('Ismétlődő bukott jobok: ' + ', '.join('%s ×%d' % (x['job'], x['db']) for x in p['ismetlodo_bukott_jobok']))
            else:
                s.append('Ismétlődő bukott job (≥2): nincs.')
        if p['leghosszabb_prek']:
            s += ['', 'Leghosszabb merge-ig:']
            for x in p['leghosszabb_prek']:
                s.append('- #%d · %.1f perc · %d commit · %s' % (x['szam'], x['merge_ig_perc'], x['commit'], x['cim']))
    s += ['', '`%s`' % p['proveniencia'], '']
    a = j['atado']
    s += ['## 3. Session-cserék oka', '']
    if not a['mert']:
        s += ['**nem mért** — %s' % a['ok']]
    else:
        s += ['Átadó jegyzet: %d összesen, %d az ablakban. Az ok szerinti bontás: %s.' %
              (a['atado_osszes'], a['atado_az_ablakban'], a['ok_szerint'])]
        for x in a['fajlok_az_ablakban']:
            s.append('- %s · %s' % (x['datum'], x['fajl']))
        if a.get('nyitott_agon') is None:
            s.append('Nyitott ágakon: **nem mért** — %s' % a.get('nyitott_ag_ok', ''))
        else:
            s.append('Nyitott ágakon (még nem a main-en; az utolsó fetch állapota): %d.' % a['nyitott_agon'])
            for x in a['nyitott_ag_fajlok']:
                s.append('- %s · %s · %s' % (x['datum'], x['fajl'], x['ag']))
    s += ['', '`%s`' % a['proveniencia'], '']
    return '\n'.join(s)


def jelentes(nap, utak, repo=None, nincs_gh=False, gh=gh_json, vps=True, vps_lehoz=vps_naplo_lehoz, vps_host=VPS_HOST):
    if nincs_gh:
        pr = {'mert': False, 'ok': '--nincs-gh', 'proveniencia': prov('PR-ok és CI', 'nincs lekérdezés')}
    else:
        pr = pr_szakasz(nap, repo, gh=gh)
    j = {'ts': ts_most(), 'nap': nap, 'gepsor': gepsor_szakasz(utak, nap), 'pr': pr, 'atado': atado_szakasz(nap)}
    if vps:
        j['gepsor_vps'] = vps_szakasz(nap, vps_lehoz, host=vps_host)
    return j


def main(argv=None):
    ap = argparse.ArgumentParser(description='Gépi akadály-jelentés az integrátor napi szemléjéhez (csak olvas).')
    ap.add_argument('--nap', type=float, default=7, help='az ablak napokban (alap 7)')
    ap.add_argument('--naplo', action='append', default=None,
                    help='gépsor-napló útja; többször is megadható (alap: a helyi ~/.pardes/gepsor_naplo.tsv)')
    ap.add_argument('--ki', default=None, help='a jelentés fájlba (alap: stdout)')
    ap.add_argument('--json', action='store_true', help='JSON kimenet markdown helyett')
    ap.add_argument('--repo', default=None, help='tulajdonos/név a gh-nak (alap: a munkakönyvtár repója)')
    ap.add_argument('--nincs-gh', action='store_true', help='a gh-lekérdezés kihagyása')
    ap.add_argument('--nincs-vps', action='store_true', help='a VPS gépsor-naplójának lehozása kihagyva')
    ap.add_argument('--vps-host', default=VPS_HOST, help='a VPS ssh-neve (alap: biblialex-vps)')
    a = ap.parse_args(argv)
    utak = a.naplo or [gepsor.naplo_utvonal()]
    j = jelentes(a.nap, utak, a.repo, a.nincs_gh, vps=not a.nincs_vps,
                 vps_lehoz=lambda: vps_naplo_lehoz(a.vps_host), vps_host=a.vps_host)
    szoveg = json.dumps(j, ensure_ascii=False, indent=2) if a.json else markdown(j)
    if a.ki:
        with open(a.ki, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg + '\n')
    else:
        print(szoveg)
    return 0


if __name__ == '__main__':
    sys.exit(main())
