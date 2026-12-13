#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
modell_szerep_or.py -- gépi kapu: a session szerepéhez tartozó modell (és ablak) a `eszkozok/modell_szerepek.json` szerint.

Claude Code PreToolUse-hook az `mcp__ccd_session__start_session` hívásra. A szerepet a `title` első „ · ” előtti, zárójel nélküli részének szóhatáros kulcsszavai döntik el (a táblában az
első találat nyer; kódoló/mérő/végrehajtó az ellenőr és a gazda előtt). A modell mért ablakát a tábla `modell_ablak` mezője adja. Ha a `model` mező meg van adva, és nincs a szerep elfogadott modelljei közt, elutasít (JSON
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
EFFORT_SOR = ['low', 'medium', 'high', 'xhigh', 'max']
TABLA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modell_szerepek.json')


def modell_e(modell, csalad):
    """Igaz, ha az érték `<család>`, `<család>[…]` vagy `claude-<család>-…` (pl. `claude-opus-5-5`, `opus[1m]`)."""
    m = str(modell).strip().strip('"\'').strip().lower()
    return re.fullmatch(r'(?:claude-)?' + re.escape(csalad) + r'(?:-[0-9][0-9a-z.-]*)?(?:\[[0-9a-z]+\])?', m) is not None


def egyszerusit(s):
    return unicodedata.normalize('NFC', s).lower()


def betolt(ut=TABLA, szigoru=True):
    """(szerepek listája, modellenkénti mért ablak szótára)."""
    with open(ut, encoding='utf-8') as f:
        t = json.load(f)
    for sz in t['szerepek'] if szigoru else ():
        if sz.get('effort_min') is not None and str(sz['effort_min']).lower() not in EFFORT_SOR:
            raise ValueError('érvénytelen effort_min a „%s” szerepnél: %r' % (sz.get('szerep'), sz['effort_min']))
    return t['szerepek'], {k: v for k, v in t.get('modell_ablak', {}).items() if not k.startswith('_')}


def ablak_token(ertek):
    """`1M` -> 1 000 000, `400k` -> 400 000; ismeretlen -> None."""
    m = re.fullmatch(r'(\d+(?:\.\d+)?)\s*([kKmM])', str(ertek).strip())
    if not m:
        return None
    return int(float(m.group(1)) * (1000 if m.group(2) in 'kK' else 1000000))


def cim_szerepresz(cim):
    """A cím első „ · ” előtti része, zárójeles részek nélkül (a címkapu alakja: „<szerep/feladat> · indult …”)."""
    fej = cim.split(' · ', 1)[0]
    return re.sub(r'\([^)]*\)', ' ', fej)


def szerep_a_cimbol(cim, szerepek):
    c = egyszerusit(cim_szerepresz(cim))
    for sz in szerepek:
        if any(re.search(r'(?<!\w)' + re.escape(egyszerusit(k)) + r'(?!\w)', c) for k in sz['kulcsszavak']):
            return sz
    return None


def modell_csalad(modell, ablakok):
    for c in ablakok:
        if modell_e(modell, c):
            return c
    return None


def effort_hiba(sz, effort, context=None):
    """Elutasító üzenet, ha a szerep `effort_min`-je nem null, és az `effort` hiányzik, ismeretlen vagy kisebb; különben None."""
    minimum = sz.get('effort_min')
    if minimum is None:
        return None
    minimum = str(minimum).strip().lower()
    if minimum not in EFFORT_SOR:
        return ('A „%s” szerep `effort_min` értéke („%s”) érvénytelen az eszkozok/modell_szerepek.json-ban (null vagy: %s).'
                % (sz['szerep'], minimum, ' / '.join(EFFORT_SOR)))
    if str(context or '').strip().strip('"\'').lower() == 'fork':
        return ('A „%s” szerep effortja legalább `%s` (eszkozok/modell_szerepek.json „effort_min”), de a `context: "fork"` indítás az `effort` mezőt '
                'figyelmen kívül hagyja, így a minimum nem teljesíthető. Teendő: indítsd `context: "fresh"` móddal, `effort: "%s"` (vagy nagyobb) megadásával.'
                % (sz['szerep'], minimum, minimum))
    e = str(effort).strip().strip('"\'').strip().lower() if isinstance(effort, str) else ''
    if e in EFFORT_SOR and EFFORT_SOR.index(e) >= EFFORT_SOR.index(minimum):
        return None
    return ('A „%s” szerep effortja legalább `%s` (eszkozok/modell_szerepek.json „effort_min”; a szerkesztő, 2026-12-13: „Oreksztrátor mindig high.”); '
            'a hívás `effort` mezője %s. Teendő: add meg `effort: "%s"` (vagy nagyobbat: %s), és hívd újra. A start_session effortja legfeljebb '
            'a hívó sessioné lehet: ha a hívó session effortja kisebb, előbb `set_session_effort self %s`. Az `effort` csak `context: "fresh"` '
            'indításnál adható (fork-indításnál nem), ezért effort-minimumos szerep csak fresh-sel indul.'
            % (sz['szerep'], minimum, 'hiányzik' if not e else '„%s”' % effort, minimum, ' / '.join(EFFORT_SOR[EFFORT_SOR.index(minimum) + 1:]), minimum))


def vizsgal(cim, modell, szerepek, ablakok=None, effort=None, context=None):
    """(elutasító üzenet vagy None, figyelmeztetés vagy None). Előbb a modell (és ablak), csak helyes modellnél az effort."""
    uzenet, figy = modell_vizsgal(cim, modell, szerepek, ablakok)
    if uzenet:
        return uzenet, None
    sz = szerep_a_cimbol(cim, szerepek)
    effort_uzenet = effort_hiba(sz, effort, context) if sz else None
    if effort_uzenet:
        return effort_uzenet, None
    return None, figy


def modell_vizsgal(cim, modell, szerepek, ablakok=None):
    ablakok = ablakok or {}
    sz = szerep_a_cimbol(cim, szerepek)
    if sz is None:
        return None, None
    ok = sz['elfogadott']
    kell = ablak_token(sz.get('ablak', ''))
    van_modell = isinstance(modell, str) and modell.strip().strip('"\'').strip() != ''
    if not van_modell:
        if kell is not None and kell >= 1000000:
            return None, ('FIGYELEM: a „%s” szerep minimális ablaka %s, és a hívásban nincs `model` mező: a session a hívó modelljét '
                          'és ablakát örökli. Add meg a `model` mezőt (`%s`), különben a tömörítés ablak miatt jöhet.'
                          % (sz['szerep'], sz['ablak'], ok[0]))
        return None, None
    tipp = ' Ha a brief `modell` mezője mást kér, a cím szerepe ennek megfelelő legyen (pl. „kódoló”).'
    if not any(modell_e(modell, c) for c in ok):
        return ('A „%s” szerep modellje: %s (eszkozok/modell_szerepek.json; MUNKAMENET.md „Szereposztás”); a hívás `model` mezője '
                '„%s”. Teendő: add meg a helyes modellt (`%s`%s), és hívd újra.%s'
                % (sz['szerep'], ' / '.join(ok), modell, sz['ajanlott'][0],
                   ', ablak: ' + sz['ablak'] if sz.get('ablak') else '', tipp)), None
    csalad = modell_csalad(modell, ablakok)
    mert = ablak_token(ablakok.get(csalad, '')) if csalad else None
    if kell is not None and mert is not None and re.search(r'\[1m\]\s*$', str(modell).strip().strip('"\'').lower()):
        mert = max(mert, 1000000)
    if kell is not None and mert is not None and mert < kell:
        return ('A „%s” szerep minimális ablaka %s, a `%s` mért ablaka %s (eszkozok/modell_szerepek.json „modell_ablak”).%s'
                % (sz['szerep'], sz['ablak'], modell, ablakok[csalad], tipp)), None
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
        ablakok = None
        if szerepek is None:
            try:
                szerepek, ablakok = betolt()
            except json.JSONDecodeError as hiba:  # nem olvasható tábla: nincs szerep, nincs vizsgálat (nem effort_min-hiba)
                sys.stderr.write('FIGYELEM: a modell_szerepek.json nem olvasható (%s); a szerep-kapu nem fut.\n' % hiba)
                return None, None
            except ValueError as hiba:  # érvénytelen effort_min: a modell-vizsgálat így is fut, az effort-vizsgálat tábla-hibát jelez
                sys.stderr.write('FIGYELEM: %s\n' % hiba)
                szerepek, ablakok = betolt(szigoru=False)
        return vizsgal(eszkoz['title'], eszkoz.get('model'), szerepek, ablakok, eszkoz.get('effort'), eszkoz.get('context'))
    except Exception:
        return None, None


def main(argv):
    if len(argv) >= 3 and argv[1] == '--proba':
        mezok = {'title': argv[2]}
        if len(argv) >= 4:
            mezok['model'] = argv[3]
        if len(argv) >= 5:
            mezok['effort'] = argv[4]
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
