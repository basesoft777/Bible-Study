#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
alagens_modell_figyelo.py -- jelzés a modell nélkül indított alágensről (MUNKAMENET.md „Sessionindítás”).

Claude Code PreToolUse-hook az `Agent` és a `Task` eszközre. Mért hiány (2026-12-12): a sessionök modell megadása nélkül
indítottak alágenseket, azok a hívó modelljét (Opus) örökölték; 13 Opus-alágens 65 M tokent fogyasztott gépi munkára.

Szabály: ha a hívás bemenetében (`tool_input`) nincs `model`, és a `subagent_type` nem olyan saját ügynök, amelynek a
`.claude/agents/<név>.md` fejléce `model:` mezőt ad, a hívás megy tovább, de a modell egysoros figyelmeztetést kap
(`additionalContext`). A `subagent_type: fork` kivétel (a fork mindig a hívó modelljén fut). Jelzés, nem tiltás.

A szkript soha nem állítja meg a munkát: hiba esetén csendben kilép 0-val.

Kézi próba:
    echo '{"tool_name":"Agent","tool_input":{"prompt":"x"}}' | python eszkozok/alagens_modell_figyelo.py
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = ('Agent', 'Task')
UZENET = ('Alágens modell nélkül: a hívó modelljét örökli; gépi munkához `model: sonnet` vagy `haiku` '
          '(MUNKAMENET „Sessionindítás”).')


def ugynok_modellje(mappa, nev):
    """A `.claude/agents/<név>.md` fejlécének `model:` értéke a mappától felfelé keresve; hiányában None."""
    if not nev or any(c in nev for c in '/\\') or nev.startswith('.'):
        return None
    p = os.path.abspath(mappa)
    while True:
        fajl = os.path.join(p, '.claude', 'agents', nev + '.md')
        if os.path.isfile(fajl):
            try:
                with open(fajl, encoding='utf-8') as f:
                    sorok = f.read().split('\n')
            except OSError:
                return None
            if not sorok or sorok[0].strip() != '---':
                return None
            for sor in sorok[1:]:
                sor = sor.strip()
                if sor == '---':
                    break
                if sor.startswith('model:'):
                    return sor[len('model:'):].strip().strip('"\'') or None
            return None
        szulo = os.path.dirname(p)
        if szulo == p:
            return None
        p = szulo


def figyelmeztet(bemenet):
    """Igaz, ha jelezni kell: nincs modell, nem fork, és nincs saját ügynök `model:` mezővel."""
    if bemenet.get('tool_name') not in ESZKOZOK:
        return False
    be = bemenet.get('tool_input')
    if not isinstance(be, dict):
        return False
    if str(be.get('model') or '').strip():
        return False
    tipus = str(be.get('subagent_type') or '').strip()
    if tipus == 'fork':
        return False
    if tipus and ugynok_modellje(bemenet.get('cwd') or os.getcwd(), tipus):
        return False
    return True


def futtat(bemenet):
    if not figyelmeztet(bemenet):
        return None
    return json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'additionalContext': UZENET}},
                      ensure_ascii=False)


def main():
    try:
        bemenet = json.loads(sys.stdin.read() or '{}')
        kimenet = futtat(bemenet if isinstance(bemenet, dict) else {})
        if kimenet:
            print(kimenet)
    except Exception:  # a kapu soha nem állítja meg a munkát
        pass
    return 0


if __name__ == '__main__':
    sys.exit(main())
