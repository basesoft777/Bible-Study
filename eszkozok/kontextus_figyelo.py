#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kontextus_figyelo.py -- gépi kapu a lépéshatári cseréhez (CLAUDE.md „Munkamód” 10.; MUNKAMENET.md „Lépéshatári átadás”).

Claude Code PostToolUse-hook (`.claude/settings.json`). A hook bemenete (stdin, JSON) megadja a session átiratát
(`transcript_path`); a szkript az átirat végéről kiolvassa az utolsó asszisztens-üzenet `usage` mezőjét, és ebből a
mostani kontextust (input + cache-olvasás + cache-írás). Ha a kontextus átlép egy küszöböt (150 ezer, 200 ezer, utána
minden további 50 ezer), egyszer figyelmeztet: a figyelmeztetés `additionalContext`-ként a modellhez jut. Küszöb alatt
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


def kuszob_szint(tokenek):
    """0 = küszöb alatt; különben a legutóbb átlépett küszöb."""
    if tokenek < ELSO_KUSZOB:
        return 0
    if tokenek < CSERE_KUSZOB:
        return ELSO_KUSZOB
    return CSERE_KUSZOB + ((tokenek - CSERE_KUSZOB) // LEPES) * LEPES


def uzenet(tokenek, szint):
    ezer = tokenek // 1000
    if szint == ELSO_KUSZOB:
        return ('KONTEXTUS-KAPU: a kontextus kb. %d ezer token (küszöb: 150 ezer). A következő lépéshatárra készítsd elő '
                'a cserét: döntések fájlba, átadó jegyzet a közös jegyzetmappába (MUNKAMENET.md „Lépéshatári átadás”). '
                'Az integrátornál a csere kb. 300 ezernél esedékes.' % ezer)
    return ('KONTEXTUS-KAPU: a kontextus kb. %d ezer token, a 200 ezres cserehatár fölött (integrátornál 300 ezer). '
            'A mostani lépést fejezd be, újat ne kezdj; írd meg a teljes átadó jegyzetet, és jelezd a cserét az '
            'indító sessionnek vagy a szerkesztőnek. Minden további lépés a teljes kontextust újraolvassa.' % ezer)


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
    szint = kuszob_szint(tokenek)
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
        'additionalContext': uzenet(tokenek, szint)}}, ensure_ascii=False)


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
