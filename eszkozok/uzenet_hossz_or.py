#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
uzenet_hossz_or.py -- gépi kapu: a gazda-session `SendMessage` üzenete legfeljebb 1200 karakter.

Claude Code PreToolUse-hook a `SendMessage` (és az `mcp__ccd_session_mgmt__send_message`) hívásra. Szabály (a szerkesztő, 2026-12-20:
„ebből legyen szabály”; F241-NEGY-KAPU): gazda-sessionben (a cím első „ · ” előtti része a „gazda” szót tartalmazza, l.
`session_szerep_kozos.py`) a `message` 1200 karakter fölött elutasítva: a részletek fájlba kerülnek, az üzenetben a döntést kérő
mondat és a fájl útja áll. Más szerepnél, ismeretlen címnél és értelmezhetetlen bemenetnél átenged (JSON `permissionDecision: deny`,
0-s kilépés, magyar üzenettel).

Kézi próba:
    python eszkozok/uzenet_hossz_or.py --proba "Gazda · indult 2026-12-20 10:00" 1300
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import session_szerep_kozos as sz  # noqa: E402

ESZKOZOK = ('SendMessage', 'mcp__ccd_session_mgmt__send_message')
UZENET_MAX = 1200
UZENET = ('A gazda üzenete %d karakter, a határ %d: a részleteket írd fájlba (a közös mappába), az üzenetben csak a döntést kérő '
          'mondat és a fájl útja álljon (a szerkesztő, 2026-12-20: „ebből legyen szabály”).')


def hossz(m):
    if isinstance(m, str):
        return len(m)
    if m is None:
        return 0
    return len(json.dumps(m, ensure_ascii=False))


def feldolgoz(nyers):
    try:
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict) or bemenet.get('tool_name') not in ESZKOZOK:
            return None
        eszkoz = bemenet.get('tool_input')
        if not isinstance(eszkoz, dict):
            return None
        n = hossz(eszkoz.get('message'))
        if n <= UZENET_MAX or not sz.gazda_e(sz.cim(bemenet)):
            return None
        return UZENET % (n, UZENET_MAX)
    except Exception:
        return None


def main(argv):
    if len(argv) >= 4 and argv[1] == '--proba':
        import tempfile
        ut = os.path.join(tempfile.mkdtemp(), 'atirat.jsonl')
        with open(ut, 'w', encoding='utf-8') as f:
            f.write(json.dumps({'type': 'custom-title', 'customTitle': argv[2]}, ensure_ascii=False) + '\n')
        nyers = json.dumps({'tool_name': ESZKOZOK[0], 'transcript_path': ut,
                            'tool_input': {'message': 'x' * int(argv[3])}}).encode('utf-8')
    else:
        nyers = sys.stdin.buffer.read()
    uzenet = feldolgoz(nyers)
    if uzenet:
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                            'permissionDecisionReason': uzenet}}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
