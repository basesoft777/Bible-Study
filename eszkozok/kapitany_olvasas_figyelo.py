#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kapitany_olvasas_figyelo.py -- figyelmeztetés: a kapitány egy eszközkimenete kb. 8000 token fölött („hosszabb olvasás alágensre”).

Claude Code PostToolUse-hook. Szabály (a szerkesztő, 2026-12-20: „ebből legyen szabály”; F241-NEGY-KAPU): a kapitány-sessionben (a
cím „Orkesztrátor”/„Integrátor”/„Kapitány”-nal kezdődik, l. `session_szerep_kozos.py`) egy eszközkimenet 32 000 karakter (kb. 8000 token) fölött
`additionalContext`-jelzést kap: a hosszabb olvasást alágens végezze, csak a következtetés jöjjön vissza. NEM tilt, nem állítja meg a munkát.
Alágens hívásánál (a hook-bemenetben `agent_id` van) nem jelez: az alágens maga az alágens. Más szerepnél, ismeretlen címnél és hibánál csendben kilép 0-val. A határ karakterben a `PARDES_KAPITANY_OLVASAS` környezeti változóból
felülírható (pozitív egész). A `kontextus_figyelo.py` 40 000 karakteres, minden sessionre szóló jelzése ettől független.

Kézi próba:
    python eszkozok/kapitany_olvasas_figyelo.py --proba "Orkesztrátor · indult 2026-12-20 10:00" 33000
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import session_szerep_kozos as sz  # noqa: E402

OLVASAS_KUSZOB = 32000   # karakter (kb. 8000 token)
VALTOZO = 'PARDES_KAPITANY_OLVASAS'
UZENET = ('Hosszabb olvasás alágensre: ez az eszközkimenet %d karakter (kb. %d token); a kapitány a felmérést, olvasást, elemzést '
          'alügynökkel végezteti, csak a következtetés jöjjön vissza (a szerkesztő, 2026-12-20: „ebből legyen szabály”).')


def kuszob():
    try:
        v = int(os.environ.get(VALTOZO, '').strip())
    except ValueError:
        return OLVASAS_KUSZOB
    return v if v > 0 else OLVASAS_KUSZOB


def valasz_hossz(bemenet):
    v = bemenet.get('tool_response')
    if v is None:
        return 0
    if isinstance(v, str):
        return len(v)
    # Bash-válasz: csak a látott kimenet (stdout + stderr) számít, a válaszobjektum többi mezője nem
    # (2026-12-21: egy egysoros kimenetre 40052 karakteres jelzés jött a szerializált objektumból)
    if isinstance(v, dict) and any(isinstance(v.get(k), str) for k in ('stdout', 'stderr')):
        return sum(len(v.get(k) or '') for k in ('stdout', 'stderr') if isinstance(v.get(k), str))
    return len(json.dumps(v, ensure_ascii=False))


def feldolgoz(nyers):
    """A hook kimenete (JSON-szöveg) vagy None."""
    try:
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict):
            return None
        if bemenet.get('agent_id'):
            return None
        n = valasz_hossz(bemenet)
        if n <= kuszob() or not sz.kapitany_e(sz.cim(bemenet)):
            return None
        return json.dumps({'hookSpecificOutput': {'hookEventName': 'PostToolUse',
                                                  'additionalContext': UZENET % (n, n // 4)}}, ensure_ascii=False)
    except Exception:
        return None


def main(argv):
    if len(argv) >= 4 and argv[1] == '--proba':
        import tempfile
        with tempfile.TemporaryDirectory(prefix='kapitany_proba_') as mappa:
            ut = os.path.join(mappa, 'atirat.jsonl')
            with open(ut, 'w', encoding='utf-8') as f:
                f.write(json.dumps({'type': 'custom-title', 'customTitle': argv[2]}, ensure_ascii=False) + '\n')
            ki = feldolgoz(json.dumps({'tool_name': 'Read', 'transcript_path': ut,
                                       'tool_response': 'x' * int(argv[3])}).encode('utf-8'))
    else:
        ki = feldolgoz(sys.stdin.buffer.read())
    if ki:
        sys.stdout.write(ki)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
