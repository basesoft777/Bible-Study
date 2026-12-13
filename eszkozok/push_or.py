#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
push_or.py -- gépi kapu: `git push` csak a session saját `claude/…` ágára (CLAUDE.md „Git”; döntés: dontesek/uj/push-sajat-ag.md).

Claude Code PreToolUse-hook a Bash és a PowerShell hívásra. Elutasít (JSON `permissionDecision: deny`, 0-s kilépés, mint a pr_cim_or.py),
ha a push célja `main`/`master` (`HEAD:main`, `refs/heads/main`, `+main`), nem `claude/` kezdetű ág, `--all`/`--mirror`/`--tags`-szerű
tömeges cél, vagy `--force`/`-f` (csak `--force-with-lease` engedett). Refspec nélküli push célja az aktuális ág (a parancs
munkakönyvtárában, `cd <út> &&` / `git -C <út>` esetén ott). Bármilyen saját hibánál átenged: a kapu soha nem akasztja meg a munkát.

Kézi próba:
    python eszkozok/push_or.py --proba "git push origin main"
"""
import json
import os
import re
import shlex
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GIT_PUSH = re.compile(r'\bgit\b[^\n;&|]*\bpush\b')
HEREDOC = re.compile(r"<<-?\s*([\"']?)([A-Za-z_]\w*)\1[^\n]*\n.*?^[ \t]*\2[ \t]*$", re.DOTALL | re.MULTILINE)
HERE_STRING = re.compile(r"@(['\"])\s*\n.*?\n\1@", re.DOTALL)
TILTOTT = ('main', 'master')
TOMEGES = ('--all', '--mirror', '--branches', '--tags')
SEP = set('&|;()<>')
UZENET = ('A `git push` csak a session saját `claude/…` ágára szabad (CLAUDE.md „Git”; kapu: eszkozok/push_or.py). %s '
          'Teendő: pusholj a saját `claude/<slug>` ágadra (`git push -u origin claude/<slug>`); a `main`-re és más ágra a szerkesztő vagy az integrátor.')


def _ut(ut, cwd):
    if sys.platform == 'win32':
        m = re.match(r'^/([a-zA-Z])(/.*)?$', ut)
        if m:
            ut = '%s:%s' % (m.group(1).upper(), m.group(2) or '/')
    return ut if os.path.isabs(ut) else os.path.join(cwd or os.getcwd(), ut)


def elotisztit(parancs, powershell=False):
    parancs = HEREDOC.sub(' ', parancs)
    parancs = HERE_STRING.sub(' "" ', parancs)
    if powershell:
        parancs = parancs.replace('\\', '/')
    return parancs


def aktualis_ag(wd):
    try:
        r = subprocess.run(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], cwd=wd or None, capture_output=True,
                           encoding='utf-8', timeout=10)
        return r.stdout.strip() if r.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


def elemez(parancs, cwd=None, powershell=False):
    """[(argumentumok a `push` után, munkakönyvtár)]; hibánál üres lista."""
    try:
        lex = shlex.shlex(elotisztit(parancs, powershell), posix=True, punctuation_chars=True)
        lex.whitespace_split = True
        lex.commenters = ''
        szavak = list(lex)
    except ValueError:
        return []
    talalat = []
    wd = cwd
    i = 0
    while i < len(szavak):
        sz = szavak[i]
        if sz == 'cd' and i + 1 < len(szavak) and not set(szavak[i + 1]) <= SEP:
            wd = _ut(szavak[i + 1], wd)
        elif sz == 'git':
            j = i + 1
            gwd = wd
            while j < len(szavak) and szavak[j].startswith('-') and not set(szavak[j]) <= SEP:  # git globális opciók
                if szavak[j] == '-C' and j + 1 < len(szavak):
                    gwd = _ut(szavak[j + 1], gwd)
                    j += 1
                elif szavak[j] in ('-c', '--git-dir', '--work-tree', '--namespace') and j + 1 < len(szavak):
                    j += 1
                j += 1
            if j < len(szavak) and szavak[j] == 'push':
                args = []
                j += 1
                while j < len(szavak) and not set(szavak[j]) <= SEP:
                    args.append(szavak[j])
                    j += 1
                talalat.append((args, gwd))
                i = j - 1
        i += 1
    return talalat


def cel_ag(refspec, ag_fn, wd):
    """A refspec cél-refje rövid ágnévként (None: nem eldönthető)."""
    if refspec.startswith('+'):
        refspec = refspec[1:]
    dst = refspec.split(':', 1)[1] if ':' in refspec else refspec
    if dst.startswith('refs/heads/'):
        dst = dst[len('refs/heads/'):]
    if dst in ('HEAD', '@', ''):
        return ag_fn(wd)
    return dst


def vizsgal(parancs, cwd=None, ag_fn=aktualis_ag, powershell=False):
    """None, ha átmehet; egyébként a magyar elutasító üzenet."""
    for args, wd in elemez(parancs, cwd, powershell):
        poz = []
        for a in args:
            if a in TOMEGES:
                return UZENET % ('Tömeges cél (%s) nem engedett.' % a)
            if a == '--force' or (a.startswith('-') and not a.startswith('--') and 'f' in a[1:]):
                return UZENET % '`--force` nem engedett; csak `--force-with-lease`.'
            if a.startswith('--force') and not a.startswith('--force-with-lease') and not a.startswith('--force-if-includes'):
                return UZENET % '`--force` nem engedett; csak `--force-with-lease`.'
            if a.startswith('--delete') or a == '-d':
                poz.append(None)
                continue
            if a.startswith('-'):
                continue
            poz.append(a)
        if None in poz:
            return UZENET % 'Az ág törlése (`--delete`) nem engedett.'
        refspecek = poz[1:]  # az első pozicionális a remote
        if not refspecek:
            refspecek = ['HEAD']
        for rs in refspecek:
            if rs.lstrip('+').startswith(':'):
                return UZENET % 'Az ág törlése (`:ág`) nem engedett.'
            ag = cel_ag(rs, ag_fn, wd)
            if ag is None:
                continue  # nem eldönthető: átenged
            if ag in TILTOTT:
                return UZENET % ('A cél a `%s` ág.' % ag)
            if not ag.startswith('claude/'):
                return UZENET % ('A cél („%s”) nem `claude/` kezdetű ág.' % ag)
    return None


def feldolgoz(nyers):
    try:
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict) or bemenet.get('tool_name', 'Bash') not in ('Bash', 'PowerShell'):
            return None
        eszkoz = bemenet.get('tool_input')
        parancs = eszkoz.get('command') if isinstance(eszkoz, dict) else None
        if not isinstance(parancs, str) or not GIT_PUSH.search(parancs):
            return None
        return vizsgal(parancs, bemenet.get('cwd'), powershell=bemenet.get('tool_name') == 'PowerShell')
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
