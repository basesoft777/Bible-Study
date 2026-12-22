#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
minimax_iras_or.py -- gépi kapu: a MiniMax-gazda session csak a mércéhez írhat (teszt, mérő TSV, scratchpad, side-session-notes).

Claude Code PreToolUse-hook az `Edit` és `Write` hívásra. Szabály (a szerkesztő, 2026-12-20: „ebből legyen szabály”; F241-NEGY-KAPU):
a MiniMax munkája nem vehető vissza, ezért a MiniMax-gazda sessionben (a cím gazda-cím, és a címben „MiniMax” vagy „SZAMLALO” áll; l.
`session_szerep_kozos.py`) a kódot és az adatot a MiniMax írja, a Claude-gazda csak a mércét: tesztfájlt (`teszt_*.py`, `test_*.py`,
`tesztek/` mappa), mérő TSV-t (`naplok/**/*.tsv`), a gazda saját iratait (`naplok/**/*.md` jelentés és átadó, `dontesek/uj/*.md`,
`nyitott/uj/*.md`, a repó gyökerében az `F<nn>_*_BRIEF.md` brief-fejléc), a scratchpad és a `side-session-notes` mappát. Minden más út elutasítva
(JSON `permissionDecision: deny`, 0-s kilépés). A kapu az alágensek hívására is érvényes. FIGYELEM: a `Bash`/`PowerShell` útján való írást (átirányítás, sed, python) a hook nem fedi.
Más szerepnél, ismeretlen címnél és értelmezhetetlen bemenetnél átenged.
Második kapu (F241 KU12.7, B-kör K5a): a `fuggetlen-ellenor` alágens (a hook-bemenet `agent_type` mezője) csak `Write`-tal és csak
`.md` jelentésfájlt írhat a scratchpad, a side-session-notes vagy a rendszer ideiglenes mappája alatt; minden más `Edit`/`Write` elutasítva.
A cím az átiratból jön (`custom-title`); ha a cím még nincs beállítva, a kapu nem tud szerepet, és átenged (ez a megbízható út határa).

Kézi próba:
    python eszkozok/minimax_iras_or.py --proba "Gazda · MiniMax · indult 2026-12-20 10:00" eszkozok/valami.py
"""
import json
import os
import re
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import session_szerep_kozos as sz  # noqa: E402

ESZKOZOK = ('Edit', 'Write')
TESZT_FAJL = re.compile(r'(^|/)(teszt|test)_[^/]*$|(^|/)tesztek/')
MERO_TSV = re.compile(r'(^|/)naplok/.+\.tsv$')
SAJAT_IRAT = re.compile(r'(^|/)naplok/.+\.md$|(^|/)(dontesek|nyitott)/uj/[^/]+\.md$|(^|/)f\d+[^/]*_brief\.md$')   # a vizsgált út kisbetűs
ENGEDETT_MAPPA = ('/scratchpad/', '/side-session-notes/')
IRAT_TILTOTT_MAPPA = ('/.claude/', '/eszkozok/', '/adat/', '/konkordancia/', '/motivumok/', '/lexikon/', '/motivumlog/',
                      '/tematikus_lezart/', '/genezis/', '/ujszovetseg/', '/melyelemzesek/', '/sablonok/', '/.github/')
UZENET = ('A MiniMax-gazda sessionben a kódot és az adatot a MiniMax írja (a munkája nem vehető vissza), te csak a mércét: tesztfájlt, '
          'mérő TSV-t (`naplok/**/*.tsv`), a saját iratot (`naplok/**/*.md`, `dontesek/uj/*.md`, `nyitott/uj/*.md`, `F<nn>_*_BRIEF.md`), a scratchpad és a side-session-notes mappát. Ez az út nem az: `%s` '
          '(a szerkesztő, 2026-12-20: „ebből legyen szabály”).')
# KU12.7 (B-kör K5a): az alágens típusa a hook-bemenet `agent_type` mezőjéből (a .claude/agents/<név>.md `name`-je)
ELLENOR_AGENSEK = ('fuggetlen-ellenor',)
ELLENOR_UZENET = ('A fuggetlen-ellenor csak a jelentésfájlt írja, egyetlen Write-tal: `.md` fájlt a scratchpad, a side-session-notes '
                  'vagy a rendszer ideiglenes mappája alatt; Edit nincs. Ez az út nem az: `%s` (F241 KU12.7, .claude/agents/fuggetlen-ellenor.md).')


def utnorm(ut, cwd=None):
    ut = str(ut).replace('\\', '/')
    if cwd and not re.match(r'^([A-Za-z]:)?/', ut):
        ut = str(cwd).replace('\\', '/').rstrip('/') + '/' + ut
    ki = []
    for r in ut.split('/'):
        if r == '..' and ki and ki[-1] not in ('', '..'):
            ki.pop()
        elif r != '.':
            ki.append(r)
    return '/'.join(ki)


def engedett(ut, cwd=None):
    n = utnorm(ut, cwd)
    k = n.lower()
    if any(m in k for m in ENGEDETT_MAPPA):
        return True
    if TESZT_FAJL.search(k) or MERO_TSV.search(k):
        return True
    # a gazda saját iratai (jelentés, átadó, döntés- és nyitott-tétel helyőrző, a brief fejléce);
    # forrás-, kód- és parancsmappán belül az iratminta sem nyit (pl. `motivumok/naplok/x.md`, `.claude/commands/F1_X_BRIEF.md`)
    if any(m in '/' + k for m in IRAT_TILTOTT_MAPPA):
        return False
    return bool(SAJAT_IRAT.search(k))


def ellenor_engedett(ut, cwd=None):
    """Az ellenőr jelentésfájlja: `.md` a scratchpad, a side-session-notes vagy a rendszer ideiglenes mappája alatt."""
    k = utnorm(ut, cwd).lower()
    if not k.endswith('.md'):
        return False
    tmp = utnorm(tempfile.gettempdir()).lower().rstrip('/') + '/'
    return any(m in k for m in ENGEDETT_MAPPA) or k.startswith(tmp)


def ellenor_tiltas(bemenet, ut):
    """KU12.7 (B-kör K5a): a fuggetlen-ellenor alágens csak a jelentésfájlt írja, `Write`-tal; `Edit` nincs. None: átenged."""
    if bemenet.get('agent_type') not in ELLENOR_AGENSEK:
        return None
    if bemenet.get('tool_name') == 'Write' and ellenor_engedett(ut, bemenet.get('cwd')):
        return None
    return ELLENOR_UZENET % ut


def feldolgoz(nyers):
    try:
        bemenet = json.loads(nyers or b'{}')
        if not isinstance(bemenet, dict) or bemenet.get('tool_name') not in ESZKOZOK:
            return None
        eszkoz = bemenet.get('tool_input')
        ut = eszkoz.get('file_path') if isinstance(eszkoz, dict) else None
        if not isinstance(ut, str) or not ut.strip():
            return None
        tiltas = ellenor_tiltas(bemenet, ut)
        if tiltas:
            return tiltas
        if not sz.minimax_gazda_e(sz.cim(bemenet)) or engedett(ut, bemenet.get('cwd')):
            return None
        return UZENET % ut
    except Exception:
        return None


def main(argv):
    if len(argv) >= 4 and argv[1] == '--proba':
        import tempfile
        ut = os.path.join(tempfile.mkdtemp(), 'atirat.jsonl')
        with open(ut, 'w', encoding='utf-8') as f:
            f.write(json.dumps({'type': 'custom-title', 'customTitle': argv[2]}, ensure_ascii=False) + '\n')
        nyers = json.dumps({'tool_name': 'Write', 'transcript_path': ut, 'tool_input': {'file_path': argv[3]}}).encode('utf-8')
    else:
        nyers = sys.stdin.buffer.read()
    uzenet = feldolgoz(nyers)
    if uzenet:
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                            'permissionDecisionReason': uzenet}}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
