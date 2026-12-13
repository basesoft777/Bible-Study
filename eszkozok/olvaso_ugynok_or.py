#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
olvaso_ugynok_or.py -- gépi kapu: a csak-olvasó alágensek (CSAK_OLVASO_UGYNOKOK) nem futtathatnak romboló parancsot.

Claude Code PreToolUse-hook a `Bash` és `PowerShell` eszközre. A hook bemenete alágens-hívásnál tartalmazza az `agent_type`
mezőt (hivatalos hooks-referencia, „Common input fields”; a fő szálon a mező hiányzik). Ha az `agent_type` a csak-olvasó
ügynökök listáján van (egy hely: `eszkozok/modell_szerepek.json` „csak_olvaso_ugynokok”), és a parancs romboló (`rm`, `rmdir`,
`mv`, `del`, `Remove-Item`, `cp`, `tee`, `sed -i`, `Set-/Add-Content`, `Out-File`, `git checkout|reset|restore|clean|stash|
commit|push|rebase|merge|switch|add|rm|mv`, vagy `>`/`>>` átirányítás), elutasít (JSON `permissionDecision: deny`, 0-s
kilépés). Kivétel: a cél a session scratchpadje (az útvonal tartalmazza a `scratchpad` szót), `/dev/null`, `NUL`, `$null`.
Ha az `agent_type` hiányzik (fő szál, vagy a build nem adja), átenged: a szöveges tilalom marad az ügynök törzsében.
Értelmezhetetlen bemenetnél átenged.

Indok: 2026-12-13-án egy általános alágens egy feladat közben tévesen `rm -rf /mnt`-et írt (az engedélyező, auto mód
megállította); a csak-olvasó ügynök tilalma szövegként nem technikai kényszer, ez a kapu az.

Kézi próba:
    python eszkozok/olvaso_ugynok_or.py --proba hibaok-kereso "rm -rf x"
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = ('Bash', 'PowerShell')
KONFIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modell_szerepek.json')
ALAP_LISTA = ('hibaok-kereso',)
SCRATCH = 'scratchpad'

# útvonal-célú romboló parancsok: csak akkor engedettek, ha MINDEN nem-kapcsoló argumentumuk a scratchpadre mutat
UTVONAL_PARANCS = {'rm', 'rmdir', 'mv', 'del', 'erase', 'cp', 'copy', 'move', 'ren', 'rd', 'tee', 'touch', 'truncate', 'ni',
                   'remove-item', 'move-item', 'copy-item', 'rename-item', 'new-item', 'set-content', 'add-content',
                   'out-file', 'clear-content', 'ri', 'mi', 'ci', 'sc', 'ac'}
GIT_ROMBOLO = {'checkout', 'reset', 'restore', 'clean', 'stash', 'commit', 'push', 'rebase', 'merge', 'switch', 'add',
               'rm', 'mv', 'cherry-pick', 'revert', 'pull', 'apply', 'am', 'branch', 'tag', 'worktree'}
ATIRANYITAS = re.compile(r'(?:^|[\s0-9])(>>?)\s*("[^"]*"|\'[^\']*\'|[^\s;|&<>]+)')
ENGEDETT_CEL = ('/dev/null', 'nul', '$null')


def csak_olvaso_lista(konfig=KONFIG):
    try:
        with open(konfig, encoding='utf-8') as f:
            lista = json.load(f).get('csak_olvaso_ugynokok')
        if isinstance(lista, list) and all(isinstance(x, str) for x in lista):
            return tuple(lista)
    except Exception:
        pass
    return ALAP_LISTA


def _scratch(token):
    return SCRATCH in token.lower().replace('\\', '/')


def vizsgal_parancs(parancs):
    """Elutasító indok (str) vagy None."""
    for m in ATIRANYITAS.finditer(parancs):
        cel = m.group(2).strip('"\'')
        if cel.lower() in ENGEDETT_CEL or _scratch(cel):
            continue
        return 'átirányítás (%s %s) a scratchpadön kívülre' % (m.group(1), cel)
    # parancs-szegmensek: ; && || | és sortörés mentén
    for szegmens in re.split(r'&&|\|\||[;|\n]', parancs):
        tokenek = szegmens.strip().split()
        while tokenek and re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*=\S*', tokenek[0]):
            tokenek = tokenek[1:]
        if not tokenek:
            continue
        nev = os.path.basename(tokenek[0].strip('"\'').replace('\\', '/')).lower()
        nev = re.sub(r'\.exe$', '', nev)
        if nev == 'git':
            alparancs, kihagy = '', False
            for t in tokenek[1:]:
                if kihagy:
                    kihagy = False
                elif t in ('-C', '-c', '--git-dir', '--work-tree'):
                    kihagy = True
                elif not t.startswith('-'):
                    alparancs = t
                    break
            if alparancs.lower() in GIT_ROMBOLO:
                return '`git %s`' % alparancs
            continue
        if nev == 'sed' and any(re.fullmatch(r'-[A-Za-z]*i[A-Za-z]*(?:\.\S*)?|--in-place\S*', t) for t in tokenek[1:]):
            argok = [t for t in tokenek[1:] if not t.startswith('-')]
            if not all(_scratch(t) for t in argok[1:]) or len(argok) < 2:
                return '`sed -i` a scratchpadön kívül'
            continue
        if nev in UTVONAL_PARANCS:
            argok = [t.strip('"\'') for t in tokenek[1:] if not t.startswith('-')]
            if nev in ('cp', 'copy', 'copy-item', 'ci') and len(argok) >= 2:
                argok = argok[-1:]  # másolásnál csak a cél számít
            if not argok or not all(_scratch(t) for t in argok):
                return '`%s` a scratchpadön kívül' % tokenek[0]
    return None


def vizsgal(bemenet, lista=None):
    """Az elutasító üzenet vagy None."""
    if not isinstance(bemenet, dict) or bemenet.get('tool_name') not in ESZKOZOK:
        return None
    tipus = bemenet.get('agent_type')
    if not isinstance(tipus, str) or tipus not in (lista if lista is not None else csak_olvaso_lista()):
        return None
    eszkoz = bemenet.get('tool_input')
    parancs = eszkoz.get('command') if isinstance(eszkoz, dict) else None
    if not isinstance(parancs, str):
        return None
    ok = vizsgal_parancs(parancs)
    if ok is None:
        return None
    return ('A `%s` csak-olvasó ügynök: %s tilos (fájlt nem írsz, nem törölsz, nem mozgatsz; ideiglenes fájl csak a session '
            'scratchpadjába mehet; DT944, kapu: eszkozok/olvaso_ugynok_or.py). Ha a feladathoz írás kell, állj meg, és '
            'jelentsd a hívónak.' % (tipus, ok))


def feldolgoz(nyers, lista=None):
    try:
        return vizsgal(json.loads(nyers or b'{}'), lista)
    except Exception:
        return None


def main(argv):
    if len(argv) >= 4 and argv[1] == '--proba':
        nyers = json.dumps({'tool_name': 'Bash', 'agent_type': argv[2], 'tool_input': {'command': argv[3]}}).encode('utf-8')
    else:
        nyers = sys.stdin.buffer.read()
    uzenet = feldolgoz(nyers)
    if uzenet:
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                            'permissionDecisionReason': uzenet}}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
