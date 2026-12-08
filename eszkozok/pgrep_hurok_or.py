#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pgrep_hurok_or.py -- gépi kapu az önmagát megtaláló várakozó hurok ellen (F279; CSAPDAK.md „Shell”).

Claude Code PreToolUse-hook a Bash-hívásra. Mért kár (2026-12-08): a VPS-en egy alügynök 10 háttérhurkot indított
`while/until pgrep -f "<minta>"` alakban; a `pgrep -f` a teljes parancssort illeszti, és a hurkot futtató
`bash -c` parancssora a mintát is tartalmazza, ezért a hurok önmagát találta, és soha nem ért véget (2 perc – 34 óra).

A kapu a Bash `command` mezőjét nézi (stdin, JSON). Elutasít, ha egy `while`/`until` feltételében `pgrep` áll
`-f` (vagy `--full`) kapcsolóval, és a minta mint reguláris kifejezés illeszkedik magára a parancs szövegére (tehát a
parancssor önmagát találná). Nem illeszkedik, ezért átmegy: az `[f]uttat.py` alakú minta, a `-x` (pontos egyezés),
a `-f` nélküli `pgrep`, a hurkon kívüli `pgrep`, a `kill -0 <pid>` hurok, és minden, ami nem hurok.

Az elutasítás a hook-protokoll szerint JSON (`permissionDecision: deny`), 0 kilépési kóddal. A kapu soha nem állítja
meg a munkát a saját hibája miatt: üres, hibás vagy váratlan bemenetnél csendben átenged.

Kézi próba:
    python eszkozok/pgrep_hurok_or.py --proba "until ! pgrep -f futtat.py; do sleep 30; done"
"""
import json
import re
import shlex
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

HUROK_KULCS = re.compile(r'(?<![\w./-])(?:while|until)(?![\w-])')
DO_KULCS = re.compile(r'(?:[;\n]|&&)\s*do(?![\w-])')
HEREDOC = re.compile(r"<<-?\s*([\"']?)([A-Za-z_]\w*)\1[^\n]*\n.*?^\s*\2\s*$", re.DOTALL | re.MULTILINE)
PGREP = re.compile(r'(?<![\w.-])pgrep((?:\s+(?:"[^"]*"|\'[^\']*\'|[^\s;|&<>()`]+))*)')
# a pgrep azon rövid kapcsolói, amelyek a következő szót argumentumként viszik
ARGUMENTUMOS = set('uUgGPstTF')  # a -c számláló, nem visz argumentumot

OK = ('A `pgrep -f` a teljes parancssort illeszti, és ennek a hívásnak a parancssora a mintát is tartalmazza: '
      'a hurok önmagát találja, és soha nem ér véget (mért: 10 ilyen hurok a VPS-en, 2 perc – 34 óra, 0% CPU).')
JAVITAS = ('Javítás: (1) várj PID-re: `while kill -0 <pid> 2>/dev/null; do sleep 30; done`; '
           '(2) karakterosztályos minta, amely a saját szövegére nem illeszkedik: `pgrep -f "[f]uttat.py"`; '
           '(3) a figyelt parancsot indítsd `run_in_background`-dal, és a befejezésére várj.')


def pgrep_minta(szegmens):
    """A `pgrep` utáni szavakból: (van_f, van_x, minta) vagy None, ha nincs minta."""
    try:
        szavak = shlex.split(szegmens)
    except ValueError:
        szavak = szegmens.split()
    van_f = van_x = False
    minta = None
    i = 0
    while i < len(szavak):
        sz = szavak[i]
        i += 1
        if sz == '--':
            minta = szavak[i] if i < len(szavak) else None
            break
        if sz.startswith('--'):
            if sz == '--full':
                van_f = True
            elif sz == '--exact':
                van_x = True
            elif '=' not in sz and sz in ('--euid', '--group', '--pgroup', '--parent', '--runstates',
                                          '--session', '--terminal', '--uid', '--ns', '--nslist', '--pidfile'):
                i += 1
            continue
        if sz.startswith('-') and len(sz) > 1:
            kapcsolok = sz[1:]
            van_f = van_f or 'f' in kapcsolok
            van_x = van_x or 'x' in kapcsolok
            # az első argumentumos betű a maradékot (vagy a következő szót) nyeli el
            for k, betu in enumerate(kapcsolok):
                if betu in ARGUMENTUMOS:
                    if k == len(kapcsolok) - 1:
                        i += 1
                    break
            continue
        minta = sz
        break
    if minta is None:
        return None
    return van_f, van_x, minta


def onmagat_megtalalja(minta, parancs):
    """Igaz, ha a pgrep a mintával a parancs saját parancssorát is megtalálná."""
    if re.search(r'\$[A-Za-z_{(]', minta):
        return False  # a shell majd behelyettesíti: szövegből nem eldönthető, átengedjük
    try:
        return re.search(minta, parancs) is not None
    except re.error:
        return minta in parancs


def vizsgal(parancs):
    """A hibás hurkok listája: (minta, feltétel-részlet). Üres lista: átmegy."""
    talalatok = []
    # a here-document törzse adat (pl. jelentésfájl szövege), nem végrehajtott hurok; az önillesztés a teljes parancson mér
    def kiesik(m):
        elotte = parancs[parancs.rfind('\n', 0, m.start()) + 1:m.start()]
        # shellnek adott here-document (bash <<EOF) valóban lefut: azt nem hagyjuk ki
        if re.search(r'\b(?:ba|z|da|k)?sh\b', elotte):
            return m.group(0)
        return m.group(0).split('\n', 1)[0] + '\n'
    kod = HEREDOC.sub(kiesik, parancs)
    for h in HUROK_KULCS.finditer(kod):
        indul = h.end()
        d = DO_KULCS.search(kod, indul)
        if not d:
            continue  # `do` nélküli szó (pl. szövegben álló „until”): nem hurok
        feltetel = kod[indul:d.start()]
        for p in PGREP.finditer(feltetel):
            eredmeny = pgrep_minta(p.group(1))
            if not eredmeny:
                continue
            van_f, van_x, minta = eredmeny
            if van_f and not van_x and onmagat_megtalalja(minta, parancs):
                talalatok.append((minta, feltetel.strip()[:120]))
    return talalatok


def elutasitas(talalatok):
    mintak = ', '.join('`%s`' % m for m, _ in dict(talalatok).items())
    ok = '%s Érintett minta: %s. %s' % (OK, mintak, JAVITAS)
    return {'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                   'permissionDecisionReason': ok}}


def feldolgoz(nyers):
    """A hook-bemenet (bájtok) feldolgozása; a kimenet szótár (elutasítás) vagy None (átenged)."""
    try:
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict):
            return None
        if bemenet.get('tool_name', 'Bash') != 'Bash':
            return None
        eszkoz = bemenet.get('tool_input')
        parancs = eszkoz.get('command') if isinstance(eszkoz, dict) else None
        if not isinstance(parancs, str) or 'pgrep' not in parancs:
            return None
        talalatok = vizsgal(parancs)
        return elutasitas(talalatok) if talalatok else None
    except Exception:  # a kapu soha nem akasztja meg a munkát a saját hibája miatt
        return None


def main(argv):
    if len(argv) >= 3 and argv[1] == '--proba':
        nyers = json.dumps({'tool_name': 'Bash', 'tool_input': {'command': argv[2]}}).encode('utf-8')
    else:
        nyers = sys.stdin.buffer.read()
    kimenet = feldolgoz(nyers)
    if kimenet:
        sys.stdout.write(json.dumps(kimenet, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
