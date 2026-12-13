#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
codex_or.py -- gépi kapu: a Codex csak olvasó bírálatra, a `codex_biralat.py`-n át (CSAPDAK.md „Külső modell (Codex) — csak olvasó bírálat”).

Claude Code PreToolUse-hook a Bash és a PowerShell hívásra (mint a push_or.py). Ha a parancsban a `codex` parancs (vagy `@openai/codex`)
szerepel, csak ezek engedettek: `python eszkozok/codex_biralat.py …`, `codex --version`, `codex login status`, `codex --help`.
Minden más közvetlen `codex` hívás deny (JSON `permissionDecision`), így az `npx @openai/codex` (a `--version` is), a `node …/codex.js`,
`cmd /c`, `bash -c`, `powershell -Command`, `env`/`timeout`/`xargs`/`nohup`/`Start-Process` mögötti hívás is; a sortörés parancselválasztó. Elemezhetetlen (shlex-hibás) parancs `codex` említésével deny; egyéb saját hibánál átenged.
NEM biztonsági határ, hanem a véletlen közvetlen hívást fékező őr (a kerülő, pl. más indító vagy szkript nem akad el); a valódi garancia a wrapper:
read-only sandbox, repón kívüli ideiglenes mappa, csak a megadott részlet.

Kézi próba:
    python eszkozok/codex_or.py --proba "codex exec x"
"""
import json
import re
import shlex
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

UZENET = 'A Codex csak olvasó bírálatra, a `codex_biralat.py`-n át; a szerkesztő, 2026-12-13. %s'
SEP = set('&|;()<>')
HEREDOC = re.compile(r"<<-?\s*([\"']?)([A-Za-z_]\w*)\1([^\n]*)\n.*?^[ \t]*\2[ \t]*$", re.DOTALL | re.MULTILINE)  # a nyitó sor maradéka (\3) megmarad
SHELL_HEREDOC = re.compile(r"\b(?:bash|sh|zsh|dash|pwsh|powershell)(?:\.exe)?\b[^\n;|&]*?<<-?\s*([\"']?)([A-Za-z_]\w*)\1[^\n]*\n(.*?)^[ \t]*\2[ \t]*$",
                           re.DOTALL | re.MULTILINE | re.IGNORECASE)
IEX_HERESTRING = re.compile(r"\b(?:iex|invoke-expression)\b\s*@(['\"])\s*\n(.*?)\n\1@", re.DOTALL | re.IGNORECASE)
CODEX_SZO = re.compile(r"\bcodex\b|@openai/codex", re.IGNORECASE)
HERE_STRING = re.compile(r"@(['\"])\s*\n.*?\n\1@", re.DOTALL)
ENGEDETT_ARG = (['--version'], ['login', 'status'], ['--help'])
OLVASO = {'grep', 'rg', 'egrep', 'fgrep', 'select-string', 'findstr', 'echo', 'write-output', 'cat', 'type', 'ls', 'dir', 'git',
          'sed', 'awk', 'head', 'tail', 'wc', 'sls'}
HEJAK = {'cmd', 'bash', 'sh', 'zsh', 'dash', 'powershell', 'pwsh', 'invoke-expression', 'iex'}
# Olyan előtagok és indítók, amelyek mögött a codex közvetlen hívás marad: bármelyik codex-szerű szó a szegmensben tiltott.
INDITOK = {'npx', 'pnpx', 'bunx', 'npm', 'pnpm', 'yarn', 'node', 'nodejs', 'env', 'sudo', 'time', 'timeout', 'xargs', 'nohup', 'start',
           'start-process', 'call', 'exec', 'command', 'nice', 'stdbuf', 'watch', 'invoke-command', 'icm', 'saps', 'wsl', 'busybox'}


def _nev(sz):
    n = re.split(r'[\\/]', sz)[-1].lower()
    for v in ('.exe', '.cmd', '.ps1', '.bat'):
        if n.endswith(v):
            return n[:-len(v)]
    return n


def _szavak(parancs, powershell):
    parancs = HERE_STRING.sub(' "" ', HEREDOC.sub(lambda m: ' ' + m.group(3), parancs))
    parancs = parancs.replace('\r\n', ' ; ').replace('\n', ' ; ').replace('\r', ' ; ')  # a sortörés parancselválasztó
    if powershell:
        parancs = parancs.replace('\\', '/')
    lex = shlex.shlex(parancs, posix=True, punctuation_chars=True)
    lex.whitespace_split = True
    lex.commenters = ''
    return list(lex)


def _codex_e(sz):
    n = re.split(r'[\\/]', sz)[-1].lower()
    return _nev(sz) == 'codex' or n == 'codex.js' or '@openai/codex' in sz.lower().replace('\\', '/')


def vizsgal(parancs, powershell=False, melyseg=0):
    """None, ha átmehet; egyébként a magyar elutasító üzenet."""
    if melyseg > 3 or not re.search(r'codex', parancs, re.IGNORECASE):
        return None
    for m in list(SHELL_HEREDOC.finditer(parancs)) + list(IEX_HERESTRING.finditer(parancs)):
        if CODEX_SZO.search(m.group(m.lastindex)):
            return UZENET % 'Shellnek (bash, sh, powershell, iex) átadott heredoc/here-string codex hívással nem engedett.'
    try:
        szavak = _szavak(parancs, powershell)
    except ValueError:
        return UZENET % 'A parancs nem elemezhető (nem záródó idézőjel), a `codex` említése miatt elutasítva.'
    szeg = []
    for sz in szavak + [';']:
        if sz and set(sz) <= SEP:
            if szeg:
                u = vizsgal_szegmens(szeg, powershell, melyseg)
                if u:
                    return u
            szeg = []
        else:
            szeg.append(sz)
    return None


def vizsgal_szegmens(szeg, powershell, melyseg):
    while szeg and re.match(r'^[A-Za-z_]\w*=', szeg[0]):  # KORNYEZETI=ertek előtag
        szeg = szeg[1:]
    if not szeg:
        return None
    n = _nev(szeg[0])
    if n in OLVASO:
        return None
    if n in ('python', 'python3', 'py') and len(szeg) >= 2 and re.split(r'[\\/]', szeg[1])[-1] == 'codex_biralat.py':
        return None  # a wrapper maga
    if n in HEJAK:  # beágyazott shell: a belső parancsot vizsgáljuk
        for j in range(1, len(szeg) - 1):
            k = szeg[j]
            if n in ('invoke-expression', 'iex') or (k[0] in '-/' and k.lstrip('-/').lower() in ('c', 'k', 'lc', 'ic', 'command', 'comm', 'co', 'com', 'comma', 'comman', 'cm')) \
                    or (n in ('bash', 'sh', 'zsh', 'dash') and re.match(r'^-[a-z]*c[a-z]*$', k)):
                u = vizsgal(' '.join(szeg[j + 1:]) if n in ('cmd', 'powershell', 'pwsh', 'invoke-expression', 'iex') else szeg[j + 1],
                            n in ('powershell', 'pwsh', 'invoke-expression', 'iex'), melyseg + 1)
                if u:
                    return u
                break
        if n in ('invoke-expression', 'iex') and len(szeg) > 1:
            return vizsgal(' '.join(szeg[1:]), True, melyseg + 1)
    if _codex_e(szeg[0]):
        if n == 'codex' and szeg[1:] in [list(e) for e in ENGEDETT_ARG] and re.split(r'[\\/]', szeg[0])[-1].lower().rsplit('.', 1)[0] == 'codex':
            return None
        return UZENET % 'Engedett: `python eszkozok/codex_biralat.py …`, `codex --version`, `codex login status`, `codex --help`.'
    if n in INDITOK or n in HEJAK:
        for sz in szeg[1:]:
            if _codex_e(sz):
                return UZENET % 'Közvetlen `codex`, `codex.js` vagy `@openai/codex` hívás indítón át (npx, node, env, timeout, xargs, nohup, Start-Process…) nem engedett.'
    return None


def feldolgoz(nyers):
    try:
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict) or bemenet.get('tool_name', 'Bash') not in ('Bash', 'PowerShell'):
            return None
        eszkoz = bemenet.get('tool_input')
        parancs = eszkoz.get('command') if isinstance(eszkoz, dict) else None
        if not isinstance(parancs, str):
            return None
        return vizsgal(parancs, powershell=bemenet.get('tool_name') == 'PowerShell')
    except Exception:
        return None


def main(argv):
    if len(argv) >= 3 and argv[1] == '--proba':
        nyers = json.dumps({'tool_name': 'Bash', 'tool_input': {'command': argv[2]}}).encode('utf-8')
    else:
        nyers = sys.stdin.buffer.read()
    uzenet = feldolgoz(nyers)
    if uzenet:
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                            'permissionDecisionReason': uzenet}}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
