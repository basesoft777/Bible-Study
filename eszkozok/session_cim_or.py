#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
session_cim_or.py -- gépi kapu: a session címe tartalmazza az indulás időpontját, és a szerep neve nem „Integrátor”.

Claude Code PreToolUse-hook az `mcp__ccd_session__start_session` és az `mcp__ccd_session_mgmt__set_session_title` hívásra.
Szabály (a szerkesztő, 2026-12-13: „Ne integrátor név legyen a sessionban hanem orkesztrátor . A session nevében legyen benne
az inditás időpontja: ez szabály.”; MUNKAMENET.md „Az integrátor munkarendje”): a `title` mezőben kötelező az
`indult ÉÉÉÉ-HH-NN ÓÓ:PP` minta, és a szerepnévként álló „Integrátor” helyett „Orkesztrátor” áll. Hibánál elutasít (JSON `permissionDecision: deny`, 0-s kilépés),
magyar üzenettel; ha nincs `title` mező, vagy a bemenet értelmezhetetlen, átenged.

Kézi próba:
    python eszkozok/session_cim_or.py --proba "Orkesztrátor · indult 2026-12-13 14:05 (előd után)"
"""
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = ('mcp__ccd_session__start_session', 'mcp__ccd_session_mgmt__set_session_title')
IDOPONT = re.compile(r'indult\s+\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}')
INTEGRATOR = re.compile(r'^[\s\W]*integrátor(?=\s|·|$)', re.IGNORECASE)  # szerepnévként, a cím elején
MINTA = 'Orkesztrátor · indult ÉÉÉÉ-HH-NN ÓÓ:PP (<előd> után)'


def vizsgal(cim):
    """None, ha rendben; egyébként a magyar elutasító üzenet."""
    hibak = []
    if not IDOPONT.search(cim):
        hibak.append('hiányzik az indulás időpontja (`indult ÉÉÉÉ-HH-NN ÓÓ:PP`; a start_session hívásnál a mostani időpont)')
    if INTEGRATOR.search(cim):
        hibak.append('a szerepnév „Orkesztrátor”, nem „Integrátor”')
    if not hibak:
        return None
    return ('A session címe nem felel meg a szabálynak (MUNKAMENET.md „Az integrátor munkarendje”): %s. '
            'Teendő: a cím alakja pl. „%s”; írd át, és hívd újra.' % ('; '.join(hibak), MINTA))


def feldolgoz(nyers):
    try:
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict) or bemenet.get('tool_name') not in ESZKOZOK:
            return None
        eszkoz = bemenet.get('tool_input')
        cim = eszkoz.get('title') if isinstance(eszkoz, dict) else None
        if not isinstance(cim, str):
            return None
        return vizsgal(cim)
    except Exception:
        return None


def main(argv):
    if len(argv) >= 3 and argv[1] == '--proba':
        nyers = json.dumps({'tool_name': ESZKOZOK[1], 'tool_input': {'title': argv[2]}}).encode('utf-8')
    else:
        nyers = sys.stdin.buffer.read()
    uzenet = feldolgoz(nyers)
    if uzenet:
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                            'permissionDecisionReason': uzenet}}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
