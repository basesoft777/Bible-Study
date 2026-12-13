#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
olvaso_ugynok_or.py -- véletlen hibát fékező őr (NEM biztonsági határ) a csak-olvasó alágenseknek (CSAK_OLVASO_UGYNOKOK).

Szöveges Bash-szűrő nem lehet biztonsági határ (a 3. független ellenőrzés mutatta: idézőjel-, backslash-, `#`-, sortörés- és
rövidítés-trükkök), ezért a `hibaok-kereso` ügynöknek NINCS Bash-eszköze (`tools: Read, Grep, Glob`); ez az őr a más
csak-olvasó ügynökökre, ill. a véletlen hibákra (egy elgépelt `rm -rf`) szóló fék, nem kényszer. DT944, az orkesztrátor döntése.

Claude Code PreToolUse-hook a `Bash` és `PowerShell` eszközre. A hook bemenete alágens-hívásnál tartalmazza az `agent_type`
mezőt (a fő szálon hiányzik). Ha az `agent_type` a csak-olvasó ügynökök listáján van (egy hely: `eszkozok/modell_szerepek.json`
„csak_olvaso_ugynokok”), a parancs csak akkor fut, ha MINDEN része kifejezetten engedett; ami nincs engedve, az tilos (JSON
`permissionDecision: deny`, 0-s kilépés). Szabályok:

  1. a parancsszövegben sehol (idézőjelen belül sem) nem állhat: backslash, `#`, sortörés, `${`;
  2. idézőjelen kívül tilos: `$(`, backtick, `<(`, `>(`, `(`/`)`, heredoc (`<<`), vezérlőszavak (`for while until if case do
     then else elif fi done esac function select !`), `{`/`}`, `eval exec source .`; az egyes idézőjelen kívül (a kettősben
     is) `$(` és backtick tilos;
  3. kimeneti átirányítás tilos, kivéve `2>/dev/null` és `2>&1`;
  4. pipe, `&&`, `||`, `;`, `&` megengedett, de MINDEN szegmens első parancsa engedélylistás (útvonalas név, `NÉV=érték`
     előtag nem);
  5. engedélylista: `git` (log show diff blame grep ls-files ls-tree rev-parse merge-base status cat-file describe, szűkítve
     branch stash tag worktree remote; minden git-alparancsnál tilos a `-c`/`-C` és bármely `-O`-t tartalmazó rövid kapcsolócsomag,
     és minden `--o`-val kezdődő hosszú kapcsoló, a `--oneline` kivételével), `gh` (pr view|list|checks|diff, run view|list, api
     csak GET), `grep rg cat head tail wc ls cut tr nl sed find diff cmp sha256sum stat date echo jq`, a veszélyes kapcsolók nélkül;
  6. nincs: python, awk, sqlite3, file, sort, uniq, printf, PowerShell. Scratchpad-kivétel nincs.
Ha az `agent_type` hiányzik (fő szál, vagy a build nem adja), átenged. Értelmezhetetlen bemenetnél átenged.

Indok: 2026-12-13-án egy általános alágens egy feladat közben tévesen `rm -rf /mnt`-et írt (az engedélyező, auto mód megállította).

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

GIT_OLVASO = {'log', 'show', 'diff', 'blame', 'grep', 'ls-files', 'ls-tree', 'rev-parse', 'merge-base', 'status', 'cat-file',
              'describe'}
GIT_TILOS_KAPCSOLO = re.compile(r'^(--o(?!neline$)|-[A-Za-z]*[cCO]|--exec|--ext-diff)')
BRANCH_KAPCSOLO = {'-r', '-a', '-v', '-vv', '-l', '--list', '--show-current', '--contains', '--no-contains', '--merged',
                   '--no-merged', '--points-at', '--all', '--remotes', '--verbose'}
BRANCH_ERTEKES = {'--contains', '--no-contains', '--merged', '--no-merged', '--points-at'}
TAG_KAPCSOLO = {'-l', '--list', '-n', '--contains', '--no-contains', '--merged', '--no-merged', '--points-at'}
EGYSZERU = {'grep', 'rg', 'cat', 'head', 'tail', 'wc', 'ls', 'cut', 'tr', 'nl', 'diff', 'cmp', 'sha256sum', 'stat', 'date',
            'echo', 'jq'}
KOTROL = {'for', 'while', 'until', 'if', 'case', 'do', 'then', 'else', 'elif', 'fi', 'done', 'esac', 'function', 'select', '!',
          '{', '}', 'eval', 'exec', 'source', '.', 'time', 'coproc'}
ENGEDETT_ATIRANYITAS = re.compile(r'2>\s*/dev/null|2>&1')
SZEGMENS_ELVALASZTO = re.compile(r'&&|\|\||[;|\n]|(?<![>&])&(?![>&])')
GH_ENGEDETT = {('pr', 'view'), ('pr', 'list'), ('pr', 'checks'), ('pr', 'diff'), ('run', 'view'), ('run', 'list')}
SED_PARANCS = re.compile(r'^(?:(?:[0-9]+|\$|/[^/]*/)(?:,(?:[0-9]+|\$|/[^/]*/))?)?(?:[pdq=]|s/[^/]*/[^/]*/[gpiI]*)$')


def csak_olvaso_lista(konfig=KONFIG):
    try:
        with open(konfig, encoding='utf-8') as f:
            lista = json.load(f).get('csak_olvaso_ugynokok')
        if isinstance(lista, list) and all(isinstance(x, str) for x in lista):
            return tuple(lista)
    except Exception:
        pass
    return ALAP_LISTA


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


def _tokenek(szegmens):
    """Szóköz mentén vágott tokenek, az idézőjelek egyben maradnak és lekerülnek róluk."""
    ki, jelenlegi, idezo, van = [], [], None, False
    for c in szegmens:
        if idezo:
            if c == idezo:
                idezo = None
            else:
                jelenlegi.append(c)
        elif c in '"\'':
            idezo, van = c, True
        elif c.isspace():
            if jelenlegi or van:
                ki.append(''.join(jelenlegi))
            jelenlegi, van = [], False
        else:
            jelenlegi.append(c)
    if jelenlegi or van:
        ki.append(''.join(jelenlegi))
    return ki


def ellenor_git(tokenek):
    args, i = tokenek[1:], 0
    for a in args:
        if GIT_TILOS_KAPCSOLO.match(a):
            return '`git ... %s` (nem engedett kapcsoló: -c/-C, -O, --o…)' % a
    while i < len(args) and args[i].startswith('-'):
        if args[i] in ('--no-pager', '-P'):
            i += 1
        else:
            return '`git %s` (nem engedett globális kapcsoló)' % args[i]
    if i >= len(args):
        return '`git` alparancs nélkül'
    alp, rest = args[i], args[i + 1:]
    if alp in GIT_OLVASO:
        return None
    if alp == 'branch':
        elozo_ertekes, lista = False, any(a in ('-l', '--list') for a in rest)
        for a in rest:
            if elozo_ertekes:
                elozo_ertekes = False
            elif a.startswith('-'):
                if not (a.split('=')[0] in BRANCH_KAPCSOLO or a.startswith(('--sort=', '--format='))):
                    return '`git branch %s` (író kapcsoló)' % a
                elozo_ertekes = a in BRANCH_ERTEKES  # `--merged=x` alakban az érték a tokenben van
            elif not lista:
                return '`git branch %s` (ágnév: létrehozás)' % a
        return None
    if alp == 'stash':
        return None if rest and rest[0] in ('list', 'show') else '`git stash` író alakban'
    if alp == 'tag':
        if not any(a in ('-l', '--list') for a in rest) and rest:
            return '`git tag` listázó kapcsoló nélkül'
        for a in rest:
            if a.startswith('-') and not (a in TAG_KAPCSOLO or a.startswith(('--sort=', '--format='))):
                return '`git tag %s` (író kapcsoló)' % a
        return None
    if alp == 'worktree':
        return None if rest and rest[0] == 'list' else '`git worktree` list nélkül'
    if alp == 'remote':
        return None if rest in (['-v'], ['--verbose']) else '`git remote` -v nélkül'
    return '`git %s` (nincs az engedélylistán)' % alp


def ellenor_gh(tokenek):
    args, i = tokenek[1:], 0
    while i < len(args) and args[i] in ('-R', '--repo') and i + 1 < len(args):
        i += 2
    kozep = tuple(args[i:i + 2])
    if kozep[:1] == ('api',):
        for t in tokenek[1:]:
            if re.match(r'^(-X|--method|--field|--raw-field|--input)', t) or re.match(r'^-[fF]', t):
                return '`gh api` író kapcsolóval (%s)' % t
        return None
    if kozep in GH_ENGEDETT:
        return None
    return '`gh %s` (nincs az engedélylistán)' % ' '.join(kozep)


def ellenor_egyszeru(nev, tokenek):
    args = tokenek[1:]
    if nev == 'rg' and any(a.startswith(('--pre', '--hostname-bin')) for a in args):
        return '`rg --pre` (külső parancs)'
    if nev == 'date' and any(re.match(r'^(-s|--set)', a) for a in args):
        return '`date -s`'
    return None


def ellenor_sed(args):
    if not any(re.fullmatch(r'-[A-Za-z]*n[A-Za-z]*|--quiet|--silent', a) for a in args):
        return '`sed` -n nélkül'
    for a in args:
        if a.startswith('-') and a not in ('-n', '--quiet', '--silent', '-E', '-r', '--regexp-extended'):
            return '`sed %s` (nem engedett kapcsoló)' % a
    parancsok = [a for a in args if not a.startswith('-')]
    if not parancsok:
        return '`sed` szkript nélkül'
    for resz in parancsok[0].split(';'):
        if not SED_PARANCS.match(resz.strip()):
            return '`sed` nem engedett szkript (%s)' % resz.strip()
    return None


def ellenor_find(args):
    for a in args:
        if a in ('-delete', '-exec', '-execdir', '-ok', '-okdir') or a.startswith('-fprint') or a == '-fls':
            return '`find %s`' % a
    return None


def ellenor_szegmens(tokenek):
    if not tokenek:
        return None
    elso = tokenek[0]
    if '/' in elso or '\\' in elso:
        return 'útvonalas parancsnév (%s)' % elso
    nev = elso.lower()
    if nev in KOTROL:
        return '`%s` (vezérlő- vagy végrehajtó szó)' % elso
    if nev == 'git':
        return ellenor_git(tokenek)
    if nev == 'gh':
        return ellenor_gh(tokenek)
    if nev in EGYSZERU:
        return ellenor_egyszeru(nev, tokenek)
    if nev == 'sed':
        return ellenor_sed(tokenek[1:])
    if nev == 'find':
        return ellenor_find(tokenek[1:])
    return '`%s` (nincs az engedélylistán)' % elso


def vizsgal_parancs(parancs, eszkoz='Bash'):
    """Elutasító indok (str) vagy None."""
    if eszkoz == 'PowerShell':
        return 'PowerShell (a csak-olvasó ügynök csak engedélylistás Bash-parancsot futtat)'
    for jel in ('\\', '#', '\n', '\r', '${'):
        if jel in parancs:
            return 'tiltott karakter a parancsban (%s: backslash, `#`, sortörés, `${`)' % repr(jel)
    egyes = _maszk(parancs, kettos=False)
    if '$(' in egyes or '`' in egyes:
        return 'parancsbehelyettesítés (`$(…)` vagy backtick)'
    maszkolt = _maszk(parancs)
    for jel in ('<(', '>(', '<<', '(', ')'):
        if jel in maszkolt:
            return '`%s` (folyamat-behelyettesítés, heredoc vagy csoport)' % jel
    if '>' in ENGEDETT_ATIRANYITAS.sub(lambda m: ' ' * len(m.group(0)), maszkolt):
        return 'kimeneti átirányítás (csak `2>/dev/null` és `2>&1` engedett)'
    hatarok, elozo = [], 0
    for m in SZEGMENS_ELVALASZTO.finditer(maszkolt):
        hatarok.append((elozo, m.start()))
        elozo = m.end()
    hatarok.append((elozo, len(parancs)))
    for kezd, veg in hatarok:
        ok = ellenor_szegmens(_tokenek(parancs[kezd:veg]))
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
    return ('A `%s` csak-olvasó ügynök: %s tilos (csak engedélylistás, olvasó parancs fut; nem írsz, nem törölsz, nem '
            'mozgatsz; DT944, kapu: eszkozok/olvaso_ugynok_or.py). Ha a feladathoz írás kell, állj meg, és jelentsd a hívónak.'
            % (tipus, ok))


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
