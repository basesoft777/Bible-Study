#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
push_or.py -- gépi kapu: `git push` csak a session saját `claude/…` ágára (CLAUDE.md „Git”; döntés: DT-F296m).

Claude Code PreToolUse-hook a Bash és a PowerShell hívásra. Elutasít (JSON `permissionDecision: deny`, 0-s kilépés, mint a pr_cim_or.py),
ha a push célja `main`/`master` (`HEAD:main`, `refs/heads/main`, `+main`), nem `claude/` kezdetű ág, `--all`/`--mirror`/`--prune`-szerű
tömeges cél, `+refspec`, a munkakönyvtár aktuális ágától eltérő cél, vagy `--force`/`-f` (csak `--force-with-lease` engedett). Refspec nélküli push célja az aktuális ág (a parancs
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

GIT_PUSH = re.compile(r'\bpush\b|\balias\.')
HEREDOC = re.compile(r"<<-?\s*([\"']?)([A-Za-z_]\w*)\1[^\n]*\n.*?^[ \t]*\2[ \t]*$", re.DOTALL | re.MULTILINE)
HERE_STRING = re.compile(r"@(['\"])\s*\n.*?\n\1@", re.DOTALL)
TILTOTT = ('main', 'master')
TOMEGES = ('--all', '--mirror', '--branches', '--tags', '--prune')
ERTEKES = ('-o', '--push-option', '--repo', '--receive-pack', '--exec', '--signed')  # a következő szó az értékük
HEJAK = ('bash', 'sh', 'zsh', 'dash')
PSHEJ = ('powershell', 'pwsh')
SEP = set('&|;()<>')
UZENET = ('A `git push` csak a session saját `claude/…` ágára szabad (CLAUDE.md „Git”; kapu: eszkozok/push_or.py). %s '
          'Teendő: pusholj a saját, éppen kiválasztott `claude/<slug>` ágadra (`git push -u origin claude/<slug>`); a `main`-re és más ágra a szerkesztő vagy az integrátor.')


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


def _nev(sz):
    n = re.split(r'[\\/]', sz)[-1].lower()
    return n[:-4] if n.endswith('.exe') else n


def elemez(parancs, cwd=None, powershell=False, melyseg=0):
    """[(argumentumok a `push` után, munkakönyvtár)]; hibánál üres lista. Bash/PowerShell `-c`/`-Command` belsejét is."""
    if melyseg > 3:
        return []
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
        n = _nev(sz) if not set(sz) <= SEP else ''
        if n == 'cd' and i + 1 < len(szavak) and not set(szavak[i + 1]) <= SEP:
            wd = _ut(szavak[i + 1], wd)
        elif n in HEJAK + PSHEJ:
            for j in range(i + 1, min(i + 6, len(szavak))):
                if set(szavak[j]) <= SEP:
                    break
                if szavak[j].lstrip('-').lower() in ('c', 'command') and j + 1 < len(szavak):
                    talalat += elemez(szavak[j + 1], wd, n in PSHEJ, melyseg + 1)
                    break
        elif n == 'git':
            j = i + 1
            gwd = wd
            alias = set()
            while j < len(szavak) and szavak[j].startswith('-') and not set(szavak[j]) <= SEP:  # git globális opciók
                if szavak[j] == '-C' and j + 1 < len(szavak):
                    gwd = _ut(szavak[j + 1], gwd)
                    j += 1
                elif szavak[j] == '-c' and j + 1 < len(szavak):
                    m = re.match(r'(?i)alias\.([^=]+)=\s*(?:!\s*git\s+)?push\b', szavak[j + 1])
                    if m:
                        alias.add(m.group(1))
                    j += 1
                elif szavak[j] in ('--git-dir', '--work-tree', '--namespace') and j + 1 < len(szavak):
                    j += 1
                j += 1
            if j < len(szavak) and (szavak[j] == 'push' or szavak[j] in alias):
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
    dst = refspec.lstrip('+')
    dst = dst.split(':', 1)[1] if ':' in dst else dst
    if dst.startswith('refs/heads/'):
        dst = dst[len('refs/heads/'):]
    if dst in ('HEAD', '@', ''):
        return ag_fn(wd)
    return dst


def vizsgal(parancs, cwd=None, ag_fn=aktualis_ag, powershell=False):
    """None, ha átmehet; egyébként a magyar elutasító üzenet."""
    for args, wd in elemez(parancs, cwd, powershell):
        poz = []
        torles = False
        i = 0
        while i < len(args):
            a = args[i]
            i += 1
            if a in TOMEGES:
                return UZENET % ('Tömeges cél (%s) nem engedett.' % a)
            if a in ERTEKES:
                i += 1
                continue
            if a == '--force' or (a.startswith('-') and not a.startswith('--') and 'f' in a[1:]):
                return UZENET % '`--force` nem engedett; csak `--force-with-lease`.'
            if a.startswith('--force') and not a.startswith(('--force-with-lease', '--force-if-includes')):
                return UZENET % '`--force` nem engedett; csak `--force-with-lease`.'
            if a.startswith('--delete') or a == '-d':
                torles = True
                continue
            if a.startswith('-'):
                continue
            poz.append(a)
        if torles:
            return UZENET % 'Az ág törlése (`--delete`) nem engedett.'
        refspecek = poz[1:] or ['HEAD']  # az első pozicionális a remote
        mai = None
        for rs in refspecek:
            if rs.startswith('+'):
                return UZENET % 'A `+refspec` kényszerített push; csak `--force-with-lease` engedett.'
            if rs.startswith(':'):
                return UZENET % 'Az ág törlése (`:ág`) nem engedett.'
            ag = cel_ag(rs, ag_fn, wd)
            if ag is None:
                continue  # nem eldönthető: átenged
            if ag in TILTOTT:
                return UZENET % ('A cél a `%s` ág.' % ag)
            if not ag.startswith('claude/'):
                return UZENET % ('A cél („%s”) nem `claude/` kezdetű ág.' % ag)
            if mai is None:
                mai = ag_fn(wd) or ''
            if mai and ag != mai:
                return UZENET % ('A cél („%s”) nem a munkakönyvtár aktuális ága („%s”): más session ágára nem szabad.' % (ag, mai))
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
