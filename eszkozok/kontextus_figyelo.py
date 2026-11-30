#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kontextus_figyelo.py -- gépi kapu a lépéshatári cseréhez (CLAUDE.md „Munkamód” 10.; MUNKAMENET.md „Lépéshatári átadás”).

Claude Code PostToolUse-hook. Az asztali app a projekt `.claude/settings.json` hookját nem futtatja (mérve 2026-11-30),
ezért a felhasználói `~/.claude/settings.json` hívja egy indítón át (`~/.claude/hooks/kontextus_figyelo_indito.py`), amely
a hook-bemenet `cwd` mezőjéből megkeresi ezt a szkriptet a worktree-ben. A hook bemenete (stdin, JSON) megadja a session átiratát
(`transcript_path`); a szkript az átirat végéről kiolvassa az utolsó asszisztens-üzenet `usage` mezőjét, és ebből a
mostani kontextust (input + cache-olvasás + cache-írás). Ha a kontextus átlép egy küszöböt (150 ezer, 200 ezer, utána
minden további 50 ezer; az integrátornál 250 ezer, 300 ezer, utána 50 ezrenként), egyszer figyelmeztet. Integrátor az a
session, amelynek munkakönyvtára (`cwd`) nevében az `integrator` szó áll (a szerkesztő, 2026-11-30: „300 ezernél”): a figyelmeztetés `additionalContext`-ként a modellhez jut. Küszöb alatt
és ismételt lépésnél nem ír semmit.

A szkript soha nem állítja meg a munkát: hiba esetén csendben kilép 0-val. A nyers átiratot nem írja ki.
Állapot: a küszöb, amelynél már szólt, sessionönként a rendszer ideiglenes mappájában.

Kézi próba:
    python eszkozok/kontextus_figyelo.py --proba <átirat.jsonl>
"""
import json
import os
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ELSO_KUSZOB = 150000
CSERE_KUSZOB = 200000
INTEGRATOR_ELSO_KUSZOB = 250000
INTEGRATOR_CSERE_KUSZOB = 300000
LEPES = 50000
OLVASOTT_FAROK = 600000  # bájt az átirat végéről


def utolso_kontextus(atirat):
    """Az utolsó asszisztens-üzenet kontextusa tokenben, vagy None."""
    try:
        meret = os.path.getsize(atirat)
        with open(atirat, 'rb') as f:
            if meret > OLVASOTT_FAROK:
                f.seek(meret - OLVASOTT_FAROK)
            farok = f.read().decode('utf-8', errors='replace')
    except OSError:
        return None
    for sor in reversed(farok.split('\n')):
        if '"usage"' not in sor:
            continue
        try:
            adat = json.loads(sor)
        except ValueError:
            continue
        uzenet = adat.get('message') if isinstance(adat, dict) else None
        if not isinstance(uzenet, dict) or uzenet.get('role') != 'assistant':
            continue
        u = uzenet.get('usage') or {}
        osszeg = sum(int(u.get(k) or 0) for k in
                     ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens'))
        if osszeg:
            return osszeg
    return None


def integrator_e(mappa):
    """Integrátor-session-e: a munkakönyvtár utolsó tagjában az `integrator` szó áll."""
    if not mappa:
        return False
    return 'integrator' in os.path.basename(os.path.normpath(str(mappa))).lower()


def kuszobok(integrator=False):
    if integrator:
        return INTEGRATOR_ELSO_KUSZOB, INTEGRATOR_CSERE_KUSZOB
    return ELSO_KUSZOB, CSERE_KUSZOB


def kuszob_szint(tokenek, integrator=False):
    """0 = küszöb alatt; különben a legutóbb átlépett küszöb."""
    elso, csere = kuszobok(integrator)
    if tokenek < elso:
        return 0
    if tokenek < csere:
        return elso
    return csere + ((tokenek - csere) // LEPES) * LEPES


def uzenet(tokenek, szint, integrator=False):
    ezer = tokenek // 1000
    elso, csere = kuszobok(integrator)
    if szint == elso:
        return ('KONTEXTUS-KAPU: a kontextus kb. %d ezer token (küszöb: %d ezer). A következő lépéshatárra készítsd elő '
                'a cserét: döntések fájlba, átadó jegyzet a közös jegyzetmappába (MUNKAMENET.md „Lépéshatári átadás”).'
                % (ezer, elso // 1000))
    return ('KONTEXTUS-KAPU: a kontextus kb. %d ezer token, a %d ezres cserehatár fölött. '
            'A mostani lépést fejezd be, újat ne kezdj; írd meg a teljes átadó jegyzetet, és jelezd a cserét az '
            'indító sessionnek vagy a szerkesztőnek. Minden további lépés a teljes kontextust újraolvassa.'
            % (ezer, csere // 1000))


def allapot_fajl(session_id):
    tiszta = ''.join(c for c in str(session_id) if c.isalnum() or c in '-_')[:80] or 'ismeretlen'
    return os.path.join(tempfile.gettempdir(), 'kontextus_figyelo_%s.txt' % tiszta)


def mar_szolt(fajl):
    try:
        with open(fajl, encoding='utf-8') as f:
            return int(f.read().strip() or 0)
    except (OSError, ValueError):
        return 0


def futtat(bemenet):
    """A hook kimenete (szöveg) vagy None."""
    atirat = bemenet.get('transcript_path')
    if not atirat:
        return None
    tokenek = utolso_kontextus(atirat)
    if not tokenek:
        return None
    integrator = integrator_e(bemenet.get('cwd'))
    szint = kuszob_szint(tokenek, integrator)
    fajl = allapot_fajl(bemenet.get('session_id') or atirat)
    if szint == 0 or szint <= mar_szolt(fajl):
        return None
    try:
        with open(fajl, 'w', encoding='utf-8') as f:
            f.write(str(szint))
    except OSError:
        pass
    return json.dumps({'hookSpecificOutput': {
        'hookEventName': bemenet.get('hook_event_name') or 'PostToolUse',
        'additionalContext': uzenet(tokenek, szint, integrator)}}, ensure_ascii=False)


def main(argv):
    if len(argv) == 3 and argv[1] == '--proba':
        t = utolso_kontextus(argv[2])
        print('kontextus: %s token; szint: %s' % (t, kuszob_szint(t) if t else '-'))
        return 0
    try:
        bemenet = json.loads(sys.stdin.read() or '{}')
        kimenet = futtat(bemenet if isinstance(bemenet, dict) else {})
        if kimenet:
            print(kimenet)
    except Exception:  # a kapu soha nem állítja meg a munkát
        pass
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
