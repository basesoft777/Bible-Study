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
GIT_ROMBOLO = {'checkout', 'reset', 'restore', 'clean', 'commit', 'push', 'rebase', 'merge', 'switch', 'add',
               'rm', 'mv', 'cherry-pick', 'revert', 'pull', 'apply', 'am'}
# alparancsok, amelyek csak bizonyos alakban olvasók (l. _git_olvaso)
GIT_FELTETELES = {'branch', 'stash', 'tag', 'worktree', 'remote', 'config', 'notes', 'submodule'}
BRANCH_ROMBOLO = {'-d', '-D', '-m', '-M', '-c', '-C', '-u', '-f', '--delete', '--move', '--copy', '--force',
                  '--set-upstream-to', '--unset-upstream', '--edit-description'}
BRANCH_LISTAZO = {'-l', '--list', '--contains', '--no-contains', '--merged', '--no-merged', '--points-at'}
STASH_OLVASO = {'list', 'show'}
HEJ = {'bash', 'sh', 'zsh', 'dash', 'ksh', 'fish', 'cmd', 'powershell', 'pwsh'}
HEJ_PARANCS_KAPCSOLO = {'-c', '-command', '-encodedcommand', '/c', '/k', '-ec', '-e'}
ATFOGO = {'xargs', 'sudo', 'doas', 'env', 'nohup', 'nice', 'time', 'command', 'exec', 'builtin', 'timeout', 'stdbuf', 'setsid'}
FIND_OLVASO_EXEC = {'grep', 'egrep', 'fgrep', 'cat', 'ls', 'head', 'tail', 'wc', 'file', 'stat', 'sha256sum', 'md5sum', 'rg'}
PY_VESZELYES = re.compile(r'rmtree|\.remove\s*\(|unlink|rmdir|removedirs|os\.system|subprocess|os\.rename|\.replace\s*\(\s*[\'"]|'
                          r'\.write|open\s*\(|shutil|os\.popen|exec\s*\(|eval\s*\(|__import__', re.I)
GH_IRO = {'pr': {'merge', 'close', 'create', 'edit', 'comment', 'review', 'reopen', 'ready', 'lock', 'unlock'},
          'issue': {'close', 'create', 'edit', 'comment', 'reopen', 'delete', 'transfer', 'lock', 'unlock', 'pin'},
          'repo': {'delete', 'create', 'edit', 'rename', 'archive', 'fork', 'sync'},
          'release': {'create', 'delete', 'edit', 'upload'},
          'workflow': {'run', 'enable', 'disable'}, 'run': {'rerun', 'cancel', 'delete'}}
ATIRANYITAS = re.compile(r'(?:^|[\s0-9])(>>?)\s*("x*"|\'x*\'|[^\s;|&<>]+)')
ENGEDETT_CEL = ('/dev/null', 'nul', '$null')
SZEGMENS_ELVALASZTO = re.compile(r'&&|\|\||[;|\n]|(?<![>&])&(?![>&])')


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


def _maszk(szoveg, kettos=True):
    """Azonos hosszú másolat, amelyben az idézőjelek belseje `x`-re cserélt (kettos=False: csak az egyes idézőjelé)."""
    ki, idezo, i = [], None, 0
    while i < len(szoveg):
        c = szoveg[i]
        if idezo is None:
            if c == "'" or (c == '"' and kettos):
                idezo = c
            ki.append(c)
        elif c == idezo:
            idezo = None
            ki.append(c)
        elif c == '\\' and idezo == '"' and i + 1 < len(szoveg):
            ki.append('xx')
            i += 1
        else:
            ki.append('x')
        i += 1
    return ''.join(ki)


def _git_olvaso(alparancs, args):
    """A feltételes git-alparancs (branch, stash, tag, ...) olvasó alakja-e."""
    if alparancs == 'branch':
        if any(a in BRANCH_ROMBOLO or a.startswith('--set-upstream') for a in args):
            return False
        pozitiv = [a for a in args if not a.startswith('-')]
        return not pozitiv or any(a in BRANCH_LISTAZO for a in args)
    if alparancs == 'stash':
        return bool(args) and args[0] in STASH_OLVASO
    if alparancs == 'tag':
        if any(a in ('-d', '--delete', '-f', '--force', '-a', '-s', '-m', '-F') for a in args):
            return False
        return not [a for a in args if not a.startswith('-')] or any(a in ('-l', '--list', '--contains', '--points-at') for a in args)
    if alparancs == 'worktree':
        return bool(args) and args[0] == 'list'
    if alparancs == 'remote':
        return not args or args[0] in ('-v', 'show', 'get-url')
    if alparancs == 'config':
        return any(a in ('--get', '--get-all', '--list', '-l', '--get-regexp') for a in args)
    return not args  # notes, submodule: csak a puszta (listázó) hívás


def _tokenek(szegmens):
    tokenek = szegmens.strip().split()
    while tokenek and re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*=\S*', tokenek[0]):
        tokenek = tokenek[1:]
    return tokenek


def _nev(token):
    nev = os.path.basename(token.strip('"\'').replace('\\', '/')).lower()
    return re.sub(r'\.exe$', '', nev)


def _vizsgal_tokenek(tokenek, melyseg=0):
    if not tokenek or melyseg > 4:
        return None
    nev = _nev(tokenek[0])
    if nev in ATFOGO:
        if nev in ('sudo', 'doas'):
            return '`%s` (jogosultság-emelés)' % tokenek[0]
        if nev == 'xargs':
            for t in tokenek[1:]:
                n = _nev(t)
                if n in UTVONAL_PARANCS or n in HEJ or n in ('find', 'python', 'python3', 'py', 'git', 'gh', 'sed', 'perl', 'node'):
                    return '`xargs %s` (burkolt romboló parancs)' % t
            return None
        belso = [t for t in tokenek[1:] if not t.startswith('-') and not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*=\S*|\d+', t)]
        return _vizsgal_tokenek(belso, melyseg + 1)
    if nev in HEJ and any(t.lower() in HEJ_PARANCS_KAPCSOLO or re.fullmatch(r'-[a-z]*c[a-z]*', t) for t in tokenek[1:]):
        return '`%s -c` (burkolt parancs)' % tokenek[0]
    if nev == 'git':
        alparancs, kihagy, hely = '', False, 0
        for i, t in enumerate(tokenek[1:], 1):
            if kihagy:
                kihagy = False
            elif t in ('-C', '-c', '--git-dir', '--work-tree'):
                kihagy = True
            elif not t.startswith('-'):
                alparancs, hely = t.lower(), i
                break
        if alparancs in GIT_ROMBOLO:
            return '`git %s`' % alparancs
        if alparancs in GIT_FELTETELES and not _git_olvaso(alparancs, tokenek[hely + 1:]):
            return '`git %s` író alakban' % alparancs
        return None
    if nev == 'gh':
        args = [t for t in tokenek[1:] if not t.startswith('-')]
        if len(args) >= 2 and args[1] in GH_IRO.get(args[0], ()):
            return '`gh %s %s`' % (args[0], args[1])
        if args[:1] == ['api'] and any(t.upper() in ('-X', '--METHOD') and i + 1 < len(tokenek) and tokenek[i + 1].upper() != 'GET'
                                       for i, t in enumerate(tokenek)):
            return '`gh api` író metódussal'
        return None
    if nev == 'find':
        for i, t in enumerate(tokenek):
            if t in ('-delete', '-fprint', '-fprint0', '-fls', '-fprintf'):
                return '`find %s`' % t
            if t in ('-exec', '-execdir', '-ok', '-okdir'):
                kovetkezo = _nev(tokenek[i + 1]) if i + 1 < len(tokenek) else ''
                if kovetkezo not in FIND_OLVASO_EXEC:
                    return '`find %s %s`' % (t, kovetkezo)
        return None
    if nev in ('python', 'python3', 'py', 'node', 'perl', 'ruby') or re.fullmatch(r'python[0-9.]+', nev):
        for i, t in enumerate(tokenek[1:], 1):
            if t in ('-c', '-e', '-E', '-X') or re.fullmatch(r'-[A-Za-z]*c', t):
                kod = ' '.join(tokenek[i + 1:])
                if nev.startswith('py') and not PY_VESZELYES.search(kod):
                    return None
                return '`%s %s` író vagy romboló kóddal' % (tokenek[0], t)
        return None
    if nev == 'sed' and any(re.fullmatch(r'-[A-Za-z]*i[A-Za-z]*(?:\.\S*)?|--in-place\S*', t) for t in tokenek[1:]):
        argok = [t for t in tokenek[1:] if not t.startswith('-')]
        if not all(_scratch(t) for t in argok[1:]) or len(argok) < 2:
            return '`sed -i` a scratchpadön kívül'
        return None
    if nev in UTVONAL_PARANCS:
        argok = [t.strip('"\'') for t in tokenek[1:] if not t.startswith('-')]
        if nev in ('cp', 'copy', 'copy-item', 'ci') and len(argok) >= 2:
            argok = argok[-1:]  # másolásnál csak a cél számít
        if not argok or not all(_scratch(t) for t in argok):
            return '`%s` a scratchpadön kívül' % tokenek[0]
    return None


def vizsgal_parancs(parancs, eszkoz='Bash'):
    """Elutasító indok (str) vagy None."""
    # parancsbehelyettesítés: az egyes idézőjelen kívül mindenhol végrehajtódik (a `$(...)` és a backtick)
    egyes = _maszk(parancs, kettos=False)
    if '$(' in egyes or ('`' in egyes and eszkoz != 'PowerShell'):
        return 'parancsbehelyettesítés (`$(…)` vagy backtick)'
    maszkolt = _maszk(parancs)
    for m in ATIRANYITAS.finditer(maszkolt):
        cel = parancs[m.start(2):m.end(2)].strip('"\'')
        if cel.lower() in ENGEDETT_CEL or _scratch(cel):
            continue
        return 'átirányítás (%s %s) a scratchpadön kívülre' % (m.group(1), cel)
    # parancs-szegmensek: ; && || | & és sortörés mentén (idézőjelen belül nem vág)
    vegek = [(m.start(), m.end()) for m in SZEGMENS_ELVALASZTO.finditer(maszkolt)]
    hatarok, elozo = [], 0
    for kezd, veg in vegek:
        hatarok.append((elozo, kezd))
        elozo = veg
    hatarok.append((elozo, len(parancs)))
    for kezd, veg in hatarok:
        ok = _vizsgal_tokenek(_tokenek(parancs[kezd:veg]))
        if ok:
            return ok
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
    ok = vizsgal_parancs(parancs, bemenet.get('tool_name'))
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
