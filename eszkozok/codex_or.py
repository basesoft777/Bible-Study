#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
codex_or.py -- gépi kapu: a Codex csak olvasó bírálatra, a `codex_biralat.py`-n át (CSAPDAK.md „Külső modell (Codex) — csak olvasó bírálat”).

Claude Code PreToolUse-hook a Bash és a PowerShell hívásra (mint a push_or.py). Ha a parancsban a `codex` parancs (vagy `@openai/codex`)
szerepel, csak ezek engedettek: `python eszkozok/codex_biralat.py …`, `codex --version`, `codex login status`, `codex --help`.
Minden más közvetlen `codex` hívás deny (JSON `permissionDecision`). Bármilyen saját hibánál átenged. Az ellenőrzés a lexikai
tokenekre épül, hogy a `cmd /c codex …`, `npx @openai/codex …`, `bash -c "codex …"` is elakadjon; a `grep codex fájl` nem.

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
HEREDOC = re.compile(r"<<-?\s*([\"']?)([A-Za-z_]\w*)\1[^\n]*\n.*?^[ \t]*\2[ \t]*$", re.DOTALL | re.MULTILINE)
HERE_STRING = re.compile(r"@(['\"])\s*\n.*?\n\1@", re.DOTALL)
ENGEDETT_ARG = (['--version'], ['login', 'status'], ['--help'])
OLVASO = {'grep', 'rg', 'egrep', 'fgrep', 'select-string', 'findstr', 'echo', 'write-output', 'cat', 'type', 'ls', 'dir', 'git',
          'sed', 'awk', 'head', 'tail', 'wc', 'sls'}


def _nev(sz):
    n = re.split(r'[\\/]', sz)[-1].lower()
    for v in ('.exe', '.cmd', '.ps1', '.bat'):
        if n.endswith(v):
            return n[:-len(v)]
    return n


def _szavak(parancs, powershell):
    parancs = HERE_STRING.sub(' "" ', HEREDOC.sub(' ', parancs))
    if powershell:
        parancs = parancs.replace('\\', '/')
    lex = shlex.shlex(parancs, posix=True, punctuation_chars=True)
    lex.whitespace_split = True
    lex.commenters = ''
    return list(lex)


def _codex_e(sz):
    return _nev(sz) == 'codex' or sz.lower().startswith('@openai/codex')


def vizsgal(parancs, powershell=False, melyseg=0):
    """None, ha átmehet; egyébként a magyar elutasító üzenet."""
    if melyseg > 3 or not re.search(r'codex', parancs, re.IGNORECASE):
        return None
    try:
        szavak = _szavak(parancs, powershell)
    except ValueError:
        return None
    i = 0
    while i < len(szavak):
        sz = szavak[i]
        if set(sz) <= SEP:
            i += 1
            continue
        # parancs-pozíció: a sor/szegmens eleje után
        elso = i == 0 or set(szavak[i - 1]) <= SEP
        if elso:
            vege = i
            while vege < len(szavak) and not set(szavak[vege]) <= SEP:
                vege += 1
            szeg = szavak[i:vege]
            u = vizsgal_szegmens(szeg, powershell, melyseg)
            if u:
                return u
            i = vege
            continue
        i += 1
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
    # beágyazott shell: cmd /c, bash -c, powershell -Command
    if n in ('cmd', 'bash', 'sh', 'zsh', 'dash', 'powershell', 'pwsh'):
        for j in range(1, len(szeg) - 1):
            k = szeg[j].lstrip('-/').lower()
            if k in ('c', 'k', 'command', 'comm', 'co', 'com', 'comma', 'comman', 'lc') or re.match(r'^[a-z]*c[a-z]*$', k) and szeg[j][0] in '-/':
                belso = ' '.join(szeg[j + 1:]) if n == 'cmd' else szeg[j + 1]
                return vizsgal(belso, n in ('powershell', 'pwsh'), melyseg + 1)
        return None
    # wrapper-indítók: npx, npm exec, env, call operator (&), start, time, sudo
    kezdo = 0
    while kezdo < len(szeg) and (_nev(szeg[kezdo]) in ('npx', 'pnpx', 'bunx', 'env', 'sudo', 'time', 'start', 'call', '&', 'exec', 'nohup', 'command')
                                 or szeg[kezdo] in ('&', '.')
                                 or (szeg[kezdo].startswith('-') and kezdo > 0) or (_nev(szeg[kezdo]) in ('npm', 'pnpm', 'yarn') and False)):
        kezdo += 1
    if _nev(szeg[0]) in ('npm', 'pnpm', 'yarn') and len(szeg) > 1 and szeg[1] in ('exec', 'dlx', 'x'):
        kezdo = 2
    if kezdo >= len(szeg):
        return None
    if not _codex_e(szeg[kezdo]):
        return None
    arg = szeg[kezdo + 1:]
    if _nev(szeg[kezdo]) != 'codex':  # npx @openai/codex …: csak a „codex” név szerint engedett, csomagnévvel nem
        return UZENET % 'Közvetlen `@openai/codex` hívás nem engedett.'
    for e in ENGEDETT_ARG:
        if arg == e:
            return None
    return UZENET % 'Engedett: `python eszkozok/codex_biralat.py …`, `codex --version`, `codex login status`, `codex --help`.'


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
