#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kontextus_bontas.py -- egy session kontextusának bontása az átiratából (F252, DT1020 kiegészítője; Fable-tanácsadó 2. rész (B)).

Az átirat (`~/.claude/projects/<projekt>/<session>.jsonl`) soraiból:
  * eszközönként: hívásszám, a visszaadott eredmény mérete (bájt, UTF-8; ez kerül a kontextusba), a legnagyobb egyedi eredmény;
  * fordulók (asszisztens-üzenetek, `message.id` szerint): hány volt, és hány **várakozó** (minden eszközhívása várakozás: alvás,
    CI- vagy sorállapot-lekérdezés, ébresztő; `VARAKOZO_*`), és ezek kontextusa összesen (amit a várakozás újraolvasott);
  * a kontextus (input + cache-olvasás + cache-írás) csúcsa és utolsó értéke, a tömörítések (`compact_boundary`) száma;
  * az ág (`gitBranch`), a munkakönyvtár, az első és utolsó időbélyeg.
A nyers átiratot nem írja ki, csak a számokat.

Használat:
    python eszkozok/kontextus_bontas.py <átirat.jsonl> [--json]
    python eszkozok/kontextus_bontas.py --konyvtar ~/.claude/projects --ag 218c --nap 2 [--json]   # több session összesítve
"""
import argparse
import glob
import json
import os
import re
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

VARAKOZO_ESZKOZ = frozenset({'ScheduleWakeup', 'TaskOutput', 'Monitor'})
VARAKOZO_PARANCS = re.compile(
    r'(?:^|[\s;&|(])(?:sleep\s+\d|Start-Sleep\b|timeout\s+/t\b)'
    r'|\bgh\s+(?:pr\s+checks|run\s+(?:view|watch|list))\b'
    r'|gepsor\.py["\']?\s+allapot\b'
    r'|--watch\b')
SHELL_ESZKOZ = frozenset({'Bash', 'PowerShell'})


def _meret(tartalom):
    if isinstance(tartalom, str):
        return len(tartalom.encode('utf-8'))
    if isinstance(tartalom, list):
        ossz = 0
        for b in tartalom:
            if isinstance(b, dict) and b.get('type') == 'text':
                ossz += len(str(b.get('text', '')).encode('utf-8'))
            elif isinstance(b, dict):
                ossz += len(json.dumps(b.get('source', b), ensure_ascii=False).encode('utf-8')) if b.get('type') != 'image' else 0
        return ossz
    return 0


def varakozo(nev, bemenet):
    """Várakozó eszközhívás-e (alvás, CI- vagy sorállapot-lekérdezés, ébresztő)."""
    if nev in VARAKOZO_ESZKOZ:
        return True
    if nev in SHELL_ESZKOZ and isinstance(bemenet, dict):
        return bool(VARAKOZO_PARANCS.search(str(bemenet.get('command', '')).split('\n', 1)[0]))   # csak az első sor: a heredoc adat
    return False


def _kontextus(usage):
    if not isinstance(usage, dict):
        return 0
    return sum(int(usage.get(k) or 0) for k in ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens'))


def bontas(ut):
    """Egy átirat bontása (dict); olvashatatlan fájl: None."""
    try:
        f = open(ut, encoding='utf-8', errors='replace')
    except OSError:
        return None
    eszkozok = {}
    hivas_nev = {}
    fordulok = {}   # message.id -> {'kontextus', 'hivasok': [várakozó-e]}
    sorrend = []
    tomorites = 0
    ag = cwd = kezdet = vege = None
    with f:
        for sor in f:
            try:
                d = json.loads(sor)
            except ValueError:
                continue
            if not isinstance(d, dict):
                continue
            ts = d.get('timestamp')
            if ts:
                kezdet = kezdet or ts
                vege = ts
            ag = d.get('gitBranch') or ag
            cwd = d.get('cwd') or cwd
            if d.get('type') == 'system' and d.get('subtype') == 'compact_boundary':
                tomorites += 1
            m = d.get('message')
            if not isinstance(m, dict):
                continue
            tartalom = m.get('content') if isinstance(m.get('content'), list) else []
            if m.get('role') == 'assistant':
                mid = m.get('id') or d.get('uuid')
                if mid not in fordulok:
                    fordulok[mid] = {'kontextus': 0, 'hivasok': []}
                    sorrend.append(mid)
                fordulok[mid]['kontextus'] = max(fordulok[mid]['kontextus'], _kontextus(m.get('usage')))
                for b in tartalom:
                    if isinstance(b, dict) and b.get('type') == 'tool_use':
                        nev = str(b.get('name') or '?')
                        hivas_nev[b.get('id')] = nev
                        e = eszkozok.setdefault(nev, {'hivas': 0, 'bajt': 0, 'max_bajt': 0, 'varakozo': 0})
                        e['hivas'] += 1
                        v = varakozo(nev, b.get('input'))
                        e['varakozo'] += int(v)
                        fordulok[mid]['hivasok'].append(v)
            elif m.get('role') == 'user':
                for b in tartalom:
                    if isinstance(b, dict) and b.get('type') == 'tool_result':
                        nev = hivas_nev.get(b.get('tool_use_id'), '?')
                        e = eszkozok.setdefault(nev, {'hivas': 0, 'bajt': 0, 'max_bajt': 0, 'varakozo': 0})
                        meret = _meret(b.get('content'))
                        e['bajt'] += meret
                        e['max_bajt'] = max(e['max_bajt'], meret)
    kontextusok = [fordulok[k]['kontextus'] for k in sorrend if fordulok[k]['kontextus']]
    var = [fordulok[k] for k in sorrend if fordulok[k]['hivasok'] and all(fordulok[k]['hivasok'])]
    return {
        'atirat': os.path.basename(ut), 'ag': ag, 'cwd': cwd, 'kezdet': kezdet, 'vege': vege,
        'fordulok': len(sorrend), 'varakozo_fordulok': len(var), 'varakozo_kontextus': sum(f['kontextus'] for f in var),
        'csucs_kontextus': max(kontextusok) if kontextusok else 0, 'utolso_kontextus': kontextusok[-1] if kontextusok else 0,
        'tomorites': tomorites, 'eszkozok': eszkozok,
    }


def atiratok(konyvtar, ag_minta=None, nap=None, most=None):
    """A könyvtár (és projekt-alkönyvtárai) átiratainak bontása, az utolsó `nap` napban módosultak, az ágra szűrve."""
    most = time.time() if most is None else most
    ki = []
    for ut in sorted(set(glob.glob(os.path.join(konyvtar, '*.jsonl')) + glob.glob(os.path.join(konyvtar, '*', '*.jsonl')))):
        try:
            if nap is not None and os.path.getmtime(ut) < most - nap * 86400:
                continue
        except OSError:
            continue
        b = bontas(ut)
        if not b or not b['fordulok']:
            continue
        if ag_minta and not re.search(ag_minta, b['ag'] or ''):
            continue
        ki.append(b)
    return ki


def osszesit(bontasok):
    eszk = {}
    for b in bontasok:
        for n, e in b['eszkozok'].items():
            c = eszk.setdefault(n, {'hivas': 0, 'bajt': 0, 'max_bajt': 0, 'varakozo': 0})
            for k in ('hivas', 'bajt', 'varakozo'):
                c[k] += e[k]
            c['max_bajt'] = max(c['max_bajt'], e['max_bajt'])
    return {'sessionok': len(bontasok), 'fordulok': sum(b['fordulok'] for b in bontasok),
            'varakozo_fordulok': sum(b['varakozo_fordulok'] for b in bontasok),
            'varakozo_kontextus': sum(b['varakozo_kontextus'] for b in bontasok),
            'tomorites': sum(b['tomorites'] for b in bontasok), 'eszkozok': eszk}


def szoveg(adat, cim):
    sorok = ['%s: %d forduló, ebből várakozó %d (újraolvasott kontextus összesen %d ezer token); tömörítés: %d'
             % (cim, adat['fordulok'], adat['varakozo_fordulok'], adat['varakozo_kontextus'] // 1000, adat['tomorites'])]
    if 'csucs_kontextus' in adat:
        sorok.append('kontextus: csúcs %d ezer, utolsó %d ezer; ág: %s' % (adat['csucs_kontextus'] // 1000,
                                                                          adat['utolso_kontextus'] // 1000, adat['ag']))
    sorok.append('\t'.join(['eszkoz', 'hivas', 'visszaadott_kb', 'max_kb', 'varakozo']))
    for n, e in sorted(adat['eszkozok'].items(), key=lambda kv: -kv[1]['bajt']):
        sorok.append('\t'.join([n, str(e['hivas']), '%.1f' % (e['bajt'] / 1024.0), '%.1f' % (e['max_bajt'] / 1024.0), str(e['varakozo'])]))
    return '\n'.join(sorok)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Egy vagy több session kontextusának bontása az átiratból (F252).')
    ap.add_argument('atirat', nargs='?', help='egy átirat (.jsonl)')
    ap.add_argument('--konyvtar', help='átirat-könyvtár (pl. ~/.claude/projects); több session összesítése')
    ap.add_argument('--ag', help='csak ezekre az ágakra (regex, a gitBranch mezőn)')
    ap.add_argument('--nap', type=float, help='csak az utolsó N napban módosult átiratok')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args(argv)
    if a.atirat:
        b = bontas(a.atirat)
        if b is None:
            print('HIBA: az átirat nem olvasható: %s' % a.atirat, file=sys.stderr)
            return 2
        print(json.dumps(b, ensure_ascii=False, indent=1) if a.json else szoveg(b, b['atirat']))
        return 0
    if a.konyvtar:
        bl = atiratok(os.path.expanduser(a.konyvtar), a.ag, a.nap)
        o = osszesit(bl)
        if a.json:
            print(json.dumps({'osszesen': o, 'sessionok': bl}, ensure_ascii=False, indent=1))
        else:
            print(szoveg(o, '%d session' % o['sessionok']))
        return 0
    ap.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main())
