#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pr_cim_or.py -- gépi kapu: az ellenőrzőt érintő PR címe „[ELLENŐRZŐ]” előtagú (CI E16, szabalyok.py).

Claude Code PreToolUse-hook a Bash és a PowerShell hívásra. Visszatérő hiba: az ellenőrzőt érintő PR (eszkozok/ellenorzes/,
eszkozok/ellenoriz.py, .github/, .claude/agents/fuggetlen-ellenor.md) címe „[ELLENŐRZŐ]” nélkül ment ki, és csak a CI E16-ja
bukott rajta. A kapu a `gh pr create` / `gh pr edit --title` hívás előtt megnézi a diffet (`git diff --name-only origin/main...HEAD`
a parancs munkakönyvtárában; `cd <út> &&` vagy `git -C <út>` esetén ott), a mintákat és az egyezést az E16-ból veszi
(egy hely: `ellenorzes.szabalyok.e16_ellenorzo_onmodositas`), és elutasít (JSON `permissionDecision: deny`, 0-s kilépés, mint a pgrep_hurok_or.py), ha a diff érinti az ellenőrzőt, de a cím nem jó
(vagy nincs explicit cím: `--fill`, `--web`). A `gh pr edit` cím nélkül átmegy. Bármilyen saját hibánál (nem git repó, értelmezhetetlen
parancs, elérhetetlen alap) átenged: a kapu soha nem akasztja meg a munkát.

Kézi próba:
    python eszkozok/pr_cim_or.py --proba "gh pr create --title 'valami'"
"""
import json
import os
import re
import shlex
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

MAPPA = os.path.dirname(os.path.abspath(__file__))
if MAPPA not in sys.path:
    sys.path.insert(0, MAPPA)

ELOTAG = '[ELLENŐRZŐ]'
GH_PR = re.compile(r'\bgh\s+pr\s+(?:create|edit)\b')
UZENET = ('Az ellenőrzőt érintő PR címe „[ELLENŐRZŐ]” előtaggal kezdődik (CI E16). Ez a diff érinti az ellenőrzőt (%s), '
          'de a cím %s. Teendő: add meg a címet explicit, `--title "[ELLENŐRZŐ] <cím>"` alakban (`--fill` nélkül), majd futtasd újra.')


def _ut(ut, cwd):
    if sys.platform == 'win32':
        m = re.match(r'^/([a-zA-Z])(/.*)?$', ut)
        if m:
            ut = '%s:%s' % (m.group(1).upper(), m.group(2) or '/')
    return ut if os.path.isabs(ut) else os.path.join(cwd or os.getcwd(), ut)


HEREDOC = re.compile(r"<<-?\s*([\"']?)([A-Za-z_]\w*)\1[^\n]*\n.*?^[ \t]*\2[ \t]*$", re.DOTALL | re.MULTILINE)
HERE_STRING = re.compile(r"@(['\"])\s*\n.*?\n\1@", re.DOTALL)


def elotisztit(parancs, powershell=False):
    """A heredoc / PowerShell here-string törzse nem parancs: levágjuk, hogy a törzs szövege ne adjon `gh pr create`-et."""
    parancs = HEREDOC.sub(' ', parancs)
    parancs = HERE_STRING.sub(' "" ', parancs)
    if powershell:
        parancs = parancs.replace('\\', '/')
    return parancs


def elemez(parancs, cwd=None, powershell=False):
    """A parancsból a `gh pr create|edit` hívások: [(mod, cim|None, munkakonyvtar)]; hibánál üres lista."""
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
        if sz == 'cd' and i + 1 < len(szavak) and not set(szavak[i + 1]) <= set('&|;()<>'):
            wd = _ut(szavak[i + 1], wd)
        elif sz == 'git' and i + 2 < len(szavak) and szavak[i + 1] == '-C':
            wd = _ut(szavak[i + 2], wd)
        elif (sz == 'gh' and i + 2 < len(szavak) and szavak[i + 1] == 'pr' and szavak[i + 2] in ('create', 'edit')):
            mod = szavak[i + 2]
            cim = None
            j = i + 3
            while j < len(szavak) and not set(szavak[j]) <= set('&|;()<>'):
                a = szavak[j]
                if a in ('--title', '-t') and j + 1 < len(szavak):
                    cim = szavak[j + 1]
                    j += 1
                elif a.startswith('--title='):
                    cim = a[len('--title='):]
                elif a.startswith('-t') and len(a) > 2 and not a.startswith('--'):
                    cim = a[2:]
                j += 1
            talalat.append((mod, cim, wd))
            i = j - 1
        i += 1
    return talalat


def valtozott_fajlok(wd):
    try:  # a régi helyi origin/main téves diffet adna; sikertelen frissítésnél megy tovább
        subprocess.run(['git', 'fetch', '-q', 'origin', 'main'], cwd=wd or None, capture_output=True, timeout=15)
    except (OSError, subprocess.SubprocessError):
        pass
    r = subprocess.run(['git', 'diff', '--name-only', 'origin/main...HEAD'], cwd=wd or None,
                       capture_output=True, encoding='utf-8', timeout=20)
    if r.returncode != 0:
        return None
    return [s for s in r.stdout.splitlines() if s]


def vizsgal(parancs, cwd=None, fajlok_fn=valtozott_fajlok, powershell=False):
    """None, ha átmehet; egyébként a magyar elutasító üzenet."""
    for mod, cim, wd in elemez(parancs, cwd, powershell):
        if mod == 'edit' and cim is None:
            continue
        if cim is not None and '$' in cim and not cim.strip().startswith(ELOTAG):
            continue  # nem kiértékelhető (parancshelyettesítés): nem ítéljük el
        try:
            fajlok = fajlok_fn(wd)
        except Exception:
            continue
        if not fajlok:
            continue
        from ellenorzes.szabalyok import e16_ellenorzo_onmodositas
        t = e16_ellenorzo_onmodositas(fajlok, cim or '')
        if t:
            m = re.search(r'\((.*?)\), de', t[0].reszlet)
            erintett = m.group(1) if m else t[0].fajl
            return UZENET % (erintett, ('„%s”, nem jó előtagú' % cim) if cim is not None else 'nincs megadva (`--fill`/`--web`)')
    return None


def feldolgoz(nyers):
    try:
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict) or bemenet.get('tool_name', 'Bash') not in ('Bash', 'PowerShell'):
            return None
        eszkoz = bemenet.get('tool_input')
        parancs = eszkoz.get('command') if isinstance(eszkoz, dict) else None
        if not isinstance(parancs, str) or not GH_PR.search(parancs):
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
