#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
modell_szerep_or.py -- gépi kapu: a session szerepéhez tartozó modell (és ablak) a `eszkozok/modell_szerepek.json` szerint.

Claude Code PreToolUse-hook az `mcp__ccd_session__start_session` hívásra. A szerepet a `title` kulcsszavai döntik el (a táblában az
első találat nyer). Ha a `model` mező meg van adva, és nincs a szerep elfogadott modelljei közt, elutasít (JSON
`permissionDecision: deny`, 0-s kilépés), a helyes modell nevével. Elfogadott, de nem ajánlott modellnél (pl. kódoló + Opus), és ha
nincs `model` mező, de a szerep 1M ablakot kér (a hívó modelljét örökli), figyelmeztet (additionalContext + stderr, nem blokkol).
Ismeretlen szerep vagy értelmezhetetlen bemenet: átenged. A modellnév-egyezés az ellenor_modell_or.py `opus_e` mintáját követi.
A szerkesztő, 2026-12-13: „az ellenőr mindig opus”; kész tervből kódolás: Sonnet.

Kézi próba:
    python eszkozok/modell_szerep_or.py --proba "F296 gazda · indult 2026-12-13 14:05" sonnet
"""
import json
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZ = 'mcp__ccd_session__start_session'
TABLA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modell_szerepek.json')


def modell_e(modell, csalad):
    """Igaz, ha az érték `<család>`, `<család>[…]` vagy `claude-<család>-…` (pl. `claude-opus-5-5`, `opus[1m]`)."""
    m = str(modell).strip().strip('"\'').strip().lower()
    return re.fullmatch(r'(?:claude-)?' + re.escape(csalad) + r'(?:-[0-9][0-9a-z.-]*)?(?:\[[0-9a-z]+\])?', m) is not None


def egyszerusit(s):
    return unicodedata.normalize('NFC', s).lower()


def betolt(ut=TABLA):
    with open(ut, encoding='utf-8') as f:
        return json.load(f)['szerepek']


def szerep_a_cimbol(cim, szerepek):
    c = egyszerusit(cim)
    for sz in szerepek:
        if any(egyszerusit(k) in c for k in sz['kulcsszavak']):
            return sz
    return None


def vizsgal(cim, modell, szerepek):
    """(elutasító üzenet vagy None, figyelmeztetés vagy None)."""
    sz = szerep_a_cimbol(cim, szerepek)
    if sz is None:
        return None, None
    ok = sz['elfogadott']
    van_modell = isinstance(modell, str) and modell.strip().strip('"\'').strip() != ''
    if not van_modell:
        if str(sz.get('ablak', '')).upper() == '1M':
            return None, ('FIGYELEM: a „%s” szerep minimális ablaka 1M, és a hívásban nincs `model` mező: a session a hívó modelljét '
                          'és ablakát örökli. Add meg a `model` mezőt (pl. `%s[1m]`), különben a tömörítés ablak miatt jöhet.'
                          % (sz['szerep'], ok[0]))
        return None, None
    if not any(modell_e(modell, c) for c in ok):
        return ('A „%s” szerep modellje: %s (eszkozok/modell_szerepek.json; MUNKAMENET.md „Szereposztás”); a hívás `model` mezője '
                '„%s”. Teendő: add meg a helyes modellt (`%s`%s), és hívd újra.'
                % (sz['szerep'], ' / '.join(ok), modell, sz['ajanlott'][0],
                   ', ablak: ' + sz['ablak'] if sz.get('ablak') else '')), None
    if not any(modell_e(modell, c) for c in sz['ajanlott']):
        return None, ('FIGYELEM: a „%s” szerepnek a `%s` az ajánlott modellje (eszkozok/modell_szerepek.json); a hívás: „%s”.'
                      % (sz['szerep'], sz['ajanlott'][0], modell))
    return None, None


def feldolgoz(nyers, szerepek=None):
    try:
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict) or bemenet.get('tool_name') != ESZKOZ:
            return None, None
        eszkoz = bemenet.get('tool_input')
        if not isinstance(eszkoz, dict) or not isinstance(eszkoz.get('title'), str):
            return None, None
        if szerepek is None:
            szerepek = betolt()
        return vizsgal(eszkoz['title'], eszkoz.get('model'), szerepek)
    except Exception:
        return None, None


def main(argv):
    if len(argv) >= 3 and argv[1] == '--proba':
        mezok = {'title': argv[2]}
        if len(argv) >= 4:
            mezok['model'] = argv[3]
        nyers = json.dumps({'tool_name': ESZKOZ, 'tool_input': mezok}).encode('utf-8')
    else:
        nyers = sys.stdin.buffer.read()
    uzenet, figy = feldolgoz(nyers)
    if uzenet:
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                            'permissionDecisionReason': uzenet}}, ensure_ascii=False))
    elif figy:
        sys.stderr.write(figy + '\n')
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'additionalContext': figy}},
                                    ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
