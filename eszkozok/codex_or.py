#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
codex_or.py -- gépi kapu: a Codex csak olvasó bírálatra, a `codex_biralat.py`-n át (CSAPDAK.md „Külső modell (Codex) — csak olvasó bírálat”).

Claude Code PreToolUse-hook a Bash és a PowerShell hívásra (mint a push_or.py), FAIL-CLOSED: ha a parancsszövegben bárhol áll a `codex` szó
(kis-nagybetű független; önálló szó: a `codex_or.py`, `teszt_codex_or.py`, `codex-biralat` ágnév nem az), a hívás DENY, kivéve:
  1. `python eszkozok/codex_biralat.py …` (első és egyetlen szegmens: nincs cső, `;`, `&`, `$(`, backtick, `<<`, sortörés),
  2. `codex --version`, `codex login status`, `codex --help` (pontosan),
  3. egyszerű olvasó/git/gh parancs (`grep`, `rg`, `Select-String`, `git grep|log|show|diff|status|add|commit|push`, `gh`) a fenti elválasztók és
     `git -c`/alias nélkül (ilyen parancs nem tud codex-et indítani; `git commit`/`gh pr` szövege említheti a Codexet).
Bármely kivétel a feldolgozásban szintén DENY (ha a nyers bemenetben szerepel a `codex`). NEM biztonsági határ, hanem a véletlen közvetlen hívást
fékező őr; a valódi (részleges) védelem a wrapper (CSAPDAK.md).

Kézi próba:
    python eszkozok/codex_or.py --proba "codex exec x"
"""
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

UZENET = 'A Codex csak olvasó bírálatra, a `codex_biralat.py`-n át; a szerkesztő, 2026-12-13. %s'
CODEX_SZO = re.compile(r'(?<![\w.\-])codex(?![\w\-])', re.IGNORECASE)
META = re.compile(r'[|;&`\n\r]|\$\(|\$\{|<<')
WRAPPER = re.compile(r'^\s*(?:python3?|py)(?:\.exe)?\s+(?:\S*[\\/])?eszkozok[\\/]codex_biralat\.py(?:\s|$)', re.IGNORECASE)
PONTOS = re.compile(r'^\s*codex(?:\.cmd|\.exe)?\s+(?:--version|login\s+status|--help)\s*$', re.IGNORECASE)
OLVASO = re.compile(r'^\s*(?:grep|egrep|fgrep|rg|select-string|sls|gh|git\s+(?:grep|log|show|diff|status|add|commit|push))(?:\s|$)', re.IGNORECASE)
GIT_FELULIR = re.compile(r'(?:^|\s)-c\s|\balias\b|\s--exec-path|!\s*\w', re.IGNORECASE)


def vizsgal(parancs, powershell=False):
    """None, ha átmehet; egyébként a magyar elutasító üzenet."""
    if not CODEX_SZO.search(parancs):
        return None
    if PONTOS.match(parancs):
        return None
    if not META.search(parancs):
        if WRAPPER.match(parancs):
            return None
        if OLVASO.match(parancs) and not (parancs.lstrip().lower().startswith('git') and GIT_FELULIR.search(parancs)):
            return None
    return UZENET % ('Engedett: `python eszkozok/codex_biralat.py …` (egyetlen szegmensként), `codex --version`, `codex login status`, '
                     '`codex --help`, valamint egyszerű `grep`/`rg`/`git`/`gh` parancs.')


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
        # fail-closed: nem feldolgozható bemenetnél deny, ha a nyers szövegben szerepel a codex
        try:
            szoveg = nyers.decode('utf-8', 'replace') if isinstance(nyers, (bytes, bytearray)) else str(nyers)
        except Exception:
            return UZENET % 'A bemenet nem feldolgozható.'
        return UZENET % 'A bemenet nem feldolgozható, és a `codex` szerepel benne.' if CODEX_SZO.search(szoveg) or 'codex' in szoveg.lower() else None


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
