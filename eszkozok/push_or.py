#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
push_or.py -- gépi kapu: `git push` csak a session saját `claude/…` ágára (CLAUDE.md „Git”; döntés: DT-F296m).

Claude Code PreToolUse-hook a Bash és a PowerShell hívásra. Elutasít (JSON `permissionDecision: deny`, 0-s kilépés, mint a pr_cim_or.py),
ha a push célja `main`/`master` (`HEAD:main`, `refs/heads/main`, `+main`), nem `claude/` kezdetű ág, `--all`/`--mirror`/`--prune`-szerű
tömeges cél, `+refspec`, a munkakönyvtár aktuális ágától eltérő cél, vagy `--force`/`-f` (csak `--force-with-lease` engedett). Refspec nélküli push célja az aktuális ág (a parancs
munkakönyvtárában, `cd <út> &&` / `git -C <út>` esetén ott). Bármilyen saját hibánál átenged: a kapu soha nem akasztja meg a munkát.
A véletlen push ellen véd; a main végső védelme a GitHub ágvédelme (a rosszhiszemű kerülést nem akadályozza).

Kézi próba:
    python eszkozok/push_or.py --proba "git push origin main"
"""
import base64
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
ERTEKES = ('-o', '--push-option', '--repo', '--receive-pack', '--exec')  # a következő szó az értékük
HEJAK = ('bash', 'sh', 'zsh', 'dash')
PSHEJ = ('powershell', 'pwsh')
SEP = set('&|;()<>')
BEEPITETT = frozenset('add am archive bisect blame branch bundle checkout cherry-pick clean clone commit config describe diff fetch gc grep help init log '
                      'ls-files ls-remote merge mv notes pull push rebase reflog remote reset restore revert rm show stash status submodule switch tag '
                      'worktree rev-parse rev-list apply cherry fsck maintenance sparse-checkout version'.split())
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


def alap_cel(wd):
    """Refspec nélküli push valódi célja a gittől: `@{push}`, azután `@{upstream}` (`<remote>/<ág>`); None, ha egyik sincs."""
    for ref in ('@{push}', '@{upstream}'):
        try:
            r = subprocess.run(['git', 'rev-parse', '--abbrev-ref', '--symbolic-full-name', ref], cwd=wd or None,
                               capture_output=True, encoding='utf-8', timeout=10)
        except (OSError, subprocess.SubprocessError):
            return None
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    return None


def alias_feloldas(wd, nev):
    try:
        r = subprocess.run(['git', 'config', '--get', 'alias.' + nev], cwd=wd or None, capture_output=True,
                           encoding='utf-8', timeout=10)
        return r.stdout.strip() if r.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


def _push_alias(kif):
    """None, ha az alias nem `push`; egyébként az alias saját további argumentumai (pl. `--force`)."""
    m = re.match(r'(?:!\s*git\s+)?push\b(.*)$', (kif or '').strip())
    return m.group(1).split() if m else None


def _nev(sz):
    n = re.split(r'[\\/]', sz)[-1].lower()
    return n[:-4] if n.endswith('.exe') else n


def elemez(parancs, cwd=None, powershell=False, melyseg=0, alias_fn=alias_feloldas):
    """[(argumentumok a `push` után, munkakönyvtár, push-konfig felülírás)]; hibánál üres lista. Bash/PowerShell `-c`/`-Command` belsejét is."""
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
                k = szavak[j]
                kl = k.lstrip('-').lower()
                if n in PSHEJ and k.startswith('-') and len(kl) >= 3 and 'encodedcommand'.startswith(kl) and j + 1 < len(szavak):
                    try:
                        belso = base64.b64decode(szavak[j + 1]).decode('utf-16-le')
                    except Exception:
                        break
                    talalat += elemez(belso, wd, True, melyseg + 1, alias_fn)
                    break
                if n in PSHEJ and k.startswith('-') and kl and 'command'.startswith(kl) and j + 1 < len(szavak):
                    talalat += elemez(szavak[j + 1], wd, True, melyseg + 1, alias_fn)
                    break
                if n in HEJAK and re.match(r'^-[A-Za-z]*c[A-Za-z]*$', k) and j + 1 < len(szavak):
                    talalat += elemez(szavak[j + 1], wd, False, melyseg + 1, alias_fn)
                    break
        elif n == 'git':
            j = i + 1
            gwd = wd
            alias = {}
            felulir = False
            while j < len(szavak) and szavak[j].startswith('-') and not set(szavak[j]) <= SEP:  # git globális opciók
                if szavak[j] == '-C' and j + 1 < len(szavak):
                    gwd = _ut(szavak[j + 1], gwd)
                    j += 1
                elif szavak[j] == '-c' and j + 1 < len(szavak):
                    m = re.match(r'(?i)alias\.([^=]+)=(.*)$', szavak[j + 1])
                    if m and _push_alias(m.group(2)) is not None:
                        alias[m.group(1)] = _push_alias(m.group(2))
                    if re.match(r'(?i)(remote\.[^=]*\.push|push\.default)=', szavak[j + 1]):
                        felulir = True
                    j += 1
                elif szavak[j] in ('--git-dir', '--work-tree', '--namespace') and j + 1 < len(szavak):
                    j += 1
                j += 1
            if j < len(szavak) and szavak[j] not in BEEPITETT and szavak[j] not in alias and not szavak[j].startswith('-') \
                    and not set(szavak[j]) <= SEP and _push_alias(alias_fn(gwd, szavak[j])) is not None:
                alias[szavak[j]] = _push_alias(alias_fn(gwd, szavak[j]))
            if j < len(szavak) and (szavak[j] == 'push' or szavak[j] in alias):
                args = list(alias.get(szavak[j], []))
                j += 1
                while j < len(szavak):
                    t = szavak[j]
                    if t and set(t) <= SEP:
                        if '<' not in t and '>' not in t:
                            break  # `|`, `&&`, `;`, `(`, `)`: a push-szegmens vége
                        j += 2  # átirányítás (`>`, `>>`, `>&`, `&>`, `<`): a jel és a célja kimarad, a mögötte álló argumentumok számítanak
                        continue
                    if t.isdigit() and j + 1 < len(szavak) and szavak[j + 1] and set(szavak[j + 1]) <= SEP and ('<' in szavak[j + 1] or '>' in szavak[j + 1]):
                        j += 1  # fájlleíró-szám az átirányítás előtt (`2>&1`, `2>/dev/null`): nem argumentum
                        continue
                    args.append(t)
                    j += 1
                talalat.append((args, gwd, felulir))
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


def vizsgal(parancs, cwd=None, ag_fn=aktualis_ag, powershell=False, push_fn=alap_cel, alias_fn=alias_feloldas):
    """None, ha átmehet; egyébként a magyar elutasító üzenet."""
    for args, wd, felulir in elemez(parancs, cwd, powershell, 0, alias_fn):
        if felulir:
            return UZENET % 'A parancssori push-konfig felülírása (`-c remote.*.push`, `-c push.default`) nem engedett.'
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
        refspecek = poz[1:]  # az első pozicionális a remote
        if not refspecek:  # a valódi cél a gittől: @{push} / @{upstream}
            mai0 = ag_fn(wd)
            cel = push_fn(wd)
            if cel is not None:
                if cel in TILTOTT or cel.split('/', 1)[-1] in TILTOTT:
                    return UZENET % ('A refspec nélküli push célja a `%s`.' % cel)
                if mai0 and cel.split('/', 1)[-1] != mai0:
                    return UZENET % ('A refspec nélküli push célja („%s”) nem az aktuális ág („%s”).' % (cel, mai0))
            refspecek = ['HEAD']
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
