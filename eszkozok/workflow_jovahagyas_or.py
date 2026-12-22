#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
workflow_jovahagyas_or.py -- gépi kapu: Workflow csak a terv jóváhagyott taskjára (F241 D54, KU14.1).

Szabály (a szerkesztő, 2026-12-22: „Szerintem igy kellene: a worflow már nem fix. A Tervező amikor felépíti a tervet tesz
erre javaslatot. És én arra a feldatra jóváhagyom vagy nem.”; „Igen, így legyen, írd be a KU14.1-be”): a task-tábla
(`adat/terv_taskok.tsv`, SEMA 2.104) `vegrehajtas` mezője a tervező javaslata és a szerkesztő taskonkénti jóváhagyása.
Claude Code PreToolUse-hook a `Workflow` eszközre. Átengedi, ha mind igaz, különben elutasít (JSON `permissionDecision: deny`,
0-s kilépés, magyar üzenettel):
  1. a hívás a vetett szkriptet futtatja (`scriptPath` = `eszkozok/workflow/task_szetosztas.js`), nem inline `script`-et
     és nem mentett `name`-et;
  2. az `args`-ban `szal` és `task` áll, és a (szal, task) sor `nyitott` az `adat/terv_taskok.tsv`-ben;
  3. a sor `vegrehajtas`-a jóváhagyott `workflow` / `workflow-olvaso` (nem `gazda`, nem `javaslat:`), a szerkesztő
     szó szerinti idézetével és dátumával;
  4. az `args.mod` a sorbeli mód, és az `args.korlat` minden értéke (lepes, alagens, perc, keret) megvan és legfeljebb a sorbeli.
Értelmezhetetlen hookbemenet átmegy (a hook nem akaszthatja a sessiont); a tábla hiánya vagy hibás fejléce elutasítás.
Kijárat (a szerkesztő, 2026-12-22: „Igen, mind a négy”, a kapitány (1) ajánlására): a szerkesztő saját közvetlen kérésére
(ultracode) a `PARDES_WORKFLOW_SZABAD=1` környezeti változó minden ellenőrzést kikapcsol. Csak a szerkesztő állítja; session,
gazda vagy alágens nem. A változó neve a `KIJARAT_VALTOZO` paraméter.

A `vegrehajtas` alakja (a `vegrehajtas_bont` a kapu, E45T, és e hook közös bontója):
    gazda
    javaslat:workflow lepes=3 alagens=6 perc=90 keret=8M
    workflow lepes=3 alagens=6 perc=90 keret=8M „<a szerkesztő mondata szó szerint>” (2026-12-22)
A mód `workflow` vagy `workflow-olvaso`; a négy korlát kötelező, plafonjuk `PLAFON` (a szkriptben is).

Kézi próba:
    python eszkozok/workflow_jovahagyas_or.py --proba '{"scriptPath": "eszkozok/workflow/task_szetosztas.js", "args": {"szal": "241", "task": "KU14.1"}}'
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZ = 'Workflow'
SZKRIPT = 'eszkozok/workflow/task_szetosztas.js'
TABLA = ('adat', 'terv_taskok.tsv')
GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIJARAT_VALTOZO = 'PARDES_WORKFLOW_SZABAD'   # `1`: a szerkesztő saját kérése, a kapu nem fut (csak a szerkesztő állítja)
MODOK = ('workflow', 'workflow-olvaso')
KORLATOK = ('lepes', 'alagens', 'perc', 'keret')
PLAFON = {'lepes': 4, 'alagens': 10, 'perc': 120, 'keret': 20}   # a kemény plafon; a keret millió tokenben (`8M`)
IDEZET = re.compile(r'\s*„([^”]{8,})”\s*\((\d{4}-\d{2}-\d{2})\)\s*$')
KORLAT_TAG = re.compile(r'^(lepes|alagens|perc|keret)=([1-9][0-9]*)(M?)$')
SZABALY = ('Workflow csak a terv taskjára, a szerkesztő taskonkénti jóváhagyásával (F241 D54; `adat/SEMA.md` 2.104 '
           '`vegrehajtas`; `MUNKAMENET.md` „Keret”).')


def vegrehajtas_bont(ertek):
    """A `vegrehajtas` mező bontása: {'mod', 'javaslat', 'korlat', 'idezet', 'datum', 'hibak'}. A `hibak` üres, ha az érték
    érvényes; a `mod` `gazda`, `workflow` vagy `workflow-olvaso` (érvénytelen alaknál None)."""
    ki = {'mod': None, 'javaslat': False, 'korlat': {}, 'idezet': None, 'datum': None, 'hibak': []}
    e = (ertek or '').strip()
    if e == 'gazda':
        ki['mod'] = 'gazda'
        return ki
    m = re.match(r'^(javaslat:)?(workflow-olvaso|workflow)(?=\s|$)(.*)$', e, re.S)
    if not m:
        ki['hibak'].append('ismeretlen érték (%r; `gazda`, `[javaslat:]workflow[-olvaso] lepes=… alagens=… perc=… keret=…M`)' % e)
        return ki
    ki['javaslat'], ki['mod'], maradek = bool(m.group(1)), m.group(2), m.group(3)
    q = IDEZET.search(maradek)
    if q:
        ki['idezet'], ki['datum'] = q.group(1), q.group(2)
        maradek = maradek[:q.start()]
    elif '„' in maradek or '”' in maradek:
        ki['hibak'].append('az idézet alakja `„<legalább 8 karakter>” (ÉÉÉÉ-HH-NN)` a mező végén')
        maradek = maradek.split('„', 1)[0]
    for tag in maradek.split():
        t = KORLAT_TAG.match(tag)
        if not t:
            ki['hibak'].append('ismeretlen korlát-tag (%r; `lepes=N alagens=N perc=N keret=NM`)' % tag)
            continue
        nev, szam, mertek = t.group(1), int(t.group(2)), t.group(3)
        if (nev == 'keret') != (mertek == 'M'):
            ki['hibak'].append('a `%s` mértékegysége hibás (%s; csak a keret kap `M`-et)' % (nev, tag))
            continue
        if nev in ki['korlat']:
            ki['hibak'].append('a `%s` kétszer áll' % nev)
            continue
        ki['korlat'][nev] = szam
    for nev in KORLATOK:
        if nev not in ki['korlat']:
            ki['hibak'].append('hiányzik a `%s` korlát' % nev)
        elif ki['korlat'][nev] > PLAFON[nev]:
            ki['hibak'].append('a `%s` (%d) a plafon (%d) fölött' % (nev, ki['korlat'][nev], PLAFON[nev]))
    if ki['javaslat'] and ki['idezet']:
        ki['hibak'].append('a `javaslat:` értékben nincs idézet; a jóváhagyás után a `javaslat:` előtag elmarad')
    if not ki['javaslat'] and not ki['idezet']:
        ki['hibak'].append('a jóváhagyott `%s` a szerkesztő szó szerinti idézetét és dátumát kéri: `„…” (ÉÉÉÉ-HH-NN)`' % ki['mod'])
    return ki


def task_sor(gyoker, szal, task):
    """A (szal, task) sor szótárként; None, ha nincs; ValueError hiányzó táblára vagy hibás fejlécre. split('\\t'), nem csv."""
    ut = os.path.join(gyoker, *TABLA)
    if not os.path.isfile(ut):
        raise ValueError('nincs %s' % '/'.join(TABLA))
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = [x for x in f.read().replace('\r\n', '\n').split('\n') if x and not x.startswith('#')]
    fej = sorok[0].split('\t') if sorok else []
    if 'vegrehajtas' not in fej or 'szal' not in fej or 'task' not in fej:
        raise ValueError('a %s fejlécében nincs `vegrehajtas` oszlop' % '/'.join(TABLA))
    for x in sorok[1:]:
        m = x.split('\t')
        m += [''] * (len(fej) - len(m))
        d = {k: v.strip() for k, v in zip(fej, m)}
        if d['szal'] == szal and d['task'] == task:
            return d
    return None


def _args(bemenet):
    a = bemenet.get('args')
    if isinstance(a, str):
        try:
            a = json.loads(a)
        except ValueError:
            return None
    return a if isinstance(a, dict) else None


def vizsgal(bemenet, gyoker=GYOKER, kornyezet=None):
    """A Workflow-hívás bemenete (`tool_input`) alapján None (átmegy) vagy az elutasítás szövege. `kornyezet`: a környezeti
    változók (alapból `os.environ`); a `KIJARAT_VALTOZO`=`1` átenged."""
    if (os.environ if kornyezet is None else kornyezet).get(KIJARAT_VALTOZO, '').strip() == '1':
        return None
    if bemenet.get('name') or bemenet.get('script'):
        return 'Workflow csak a vetett szkripttel indulhat (`scriptPath`: %s), inline `script` és mentett `name` nem. %s' % (SZKRIPT, SZABALY)
    ut = str(bemenet.get('scriptPath') or '').replace('\\', '/')
    if not (ut == SZKRIPT or ut.endswith('/' + SZKRIPT)):
        return 'Workflow csak a vetett szkripttel indulhat (`scriptPath`: %s; kapott: %r). %s' % (SZKRIPT, ut, SZABALY)
    a = _args(bemenet)
    if a is None or not str(a.get('szal') or '').strip() or not str(a.get('task') or '').strip():
        return 'Az `args`-ban `szal` és `task` kell (a task-tábla sora, amelyre a szerkesztő a Workflow-t jóváhagyta). %s' % SZABALY
    szal, task = str(a['szal']).strip(), str(a['task']).strip()
    try:
        d = task_sor(gyoker, szal, task)
    except ValueError as e:
        return 'A task-tábla nem olvasható (%s). %s' % (e, SZABALY)
    if d is None:
        return 'A %s %s task nincs az adat/terv_taskok.tsv-ben. %s' % (szal, task, SZABALY)
    if d.get('allapot') != 'nyitott':
        return 'A %s %s task állapota `%s`, nem `nyitott`. %s' % (szal, task, d.get('allapot'), SZABALY)
    v = vegrehajtas_bont(d.get('vegrehajtas'))
    if v['hibak']:
        return 'A %s %s `vegrehajtas` mezője hibás: %s. %s' % (szal, task, '; '.join(v['hibak']), SZABALY)
    if v['mod'] == 'gazda':
        return 'A %s %s task `vegrehajtas`-a `gazda`: a szerkesztő Workflow-t nem hagyott jóvá rá. %s' % (szal, task, SZABALY)
    if v['javaslat']:
        return ('A %s %s task Workflow-ja csak javaslat (`javaslat:%s`): a szerkesztő jóváhagyása még nincs a sorban. %s'
                % (szal, task, v['mod'], SZABALY))
    if a.get('mod') != v['mod']:
        return 'Az `args.mod` (%r) nem a sorbeli mód (%s). %s' % (a.get('mod'), v['mod'], SZABALY)
    k = a.get('korlat')
    if not isinstance(k, dict):
        return 'Az `args.korlat` hiányzik (lepes, alagens, perc, keret; legfeljebb a sorbeliek). %s' % SZABALY
    tullep = []
    for nev in KORLATOK:
        ertek = k.get(nev)
        if not isinstance(ertek, int) or isinstance(ertek, bool) or ertek < 1:
            tullep.append('%s hiányzik vagy nem pozitív egész' % nev)
        elif ertek > v['korlat'][nev]:
            tullep.append('%s %d > %d' % (nev, ertek, v['korlat'][nev]))
    if tullep:
        return 'Az `args.korlat` túllépi a %s %s sorát: %s. %s' % (szal, task, ', '.join(tullep), SZABALY)
    return None


def main(argv):
    if len(argv) > 2 and argv[1] == '--proba':
        bemenet = {'tool_name': ESZKOZ, 'tool_input': json.loads(argv[2])}
    else:
        try:
            bemenet = json.loads(sys.stdin.read() or '{}')
        except ValueError:
            return 0
    if not isinstance(bemenet, dict) or bemenet.get('tool_name') != ESZKOZ or not isinstance(bemenet.get('tool_input'), dict):
        return 0
    uzenet = vizsgal(bemenet['tool_input'])
    if uzenet:
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                            'permissionDecisionReason': uzenet}}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
