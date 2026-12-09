#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kontextus_figyelo.py -- gépi kapu a lépéshatári cseréhez (CLAUDE.md „Munkamód” 10.; MUNKAMENET.md „Lépéshatári átadás”).

Claude Code PostToolUse-hook. Az asztali app a projekt `.claude/settings.json` hookját nem futtatja (mérve 2026-11-30),
ezért a felhasználói `~/.claude/settings.json` hívja egy indítón át (`~/.claude/hooks/kontextus_figyelo_indito.py`), amely
a hook-bemenet `cwd` mezőjéből megkeresi ezt a szkriptet a worktree-ben. A hook bemenete (stdin, JSON) megadja a session átiratát
(`transcript_path`); a szkript az átirat végéről kiolvassa az utolsó asszisztens-üzenet `usage` mezőjét, és ebből a
mostani kontextust (input + cache-olvasás + cache-írás). Ha a kontextus átlép egy küszöböt (300 ezer, utána
minden további 50 ezer; minden sessionben, az integrátorban is (a szerkesztő, 2026-11-30: „300 ezernél”; „Igen, mindenkinél”)), egyszer figyelmeztet: a figyelmeztetés `additionalContext`-ként a modellhez jut. Küszöb alatt
és ismételt lépésnél nem ír semmit.

A cserehatár környezeti változóból felülírható: `PARDES_CSERE_KUSZOB` (egész, token; alap 300000). Hibás vagy nem
pozitív érték esetén az alap marad. A változót a hookot futtató folyamat környezete adja (pl. a gép felhasználói
`~/.claude/settings.json` `env` mezője); az értéket sessionfajtánként a szerkesztő mondja meg (a tervező gazdáé: DT1067).

Lezárási kivétel (DT-F241lz; a szerkesztő, 2026-12-06: „Igen, 400-ig”): a cserehatárnál a figyelmeztetés kimondja, hogy
ha már csak a lezárás van hátra (az eredmény leírása a kontextusban lévőből, commit, PR, kapuk), a session maga fejezi be,
legfeljebb 400 ezer tokenig; 400 ezertől a figyelmeztetés a cserét kötelezőként kéri. Ha a cserehatár 400 ezer vagy több
(pl. a tervező gazdáé), kivétel nincs: az első figyelmeztetés is kötelező.
Csere előtti becslés (DT-F287a; a szerkesztő, 2026-12-09: „ez szabály”): a kivétel-sávban a figyelmeztetés kéri, hogy a
csere-jelzés tartalmazza a hátralévő munka becsült tokenigényét és azt, van-e benne új értelmező munka (részlet:
`CSAPDAK.md` „Az átadó önálló”).

Nagy eszközválasz (DT-F241ia, DT-F241ib; a szerkesztő, 2026-12-08: „menjen a két szabály az új integrátorhoz”): ha a hook-bemenet
`tool_response` mezője (JSON-szerializálva, ha nem szöveg) a küszöbnél hosszabb, a hook minden ilyen válasznál (állapot nélkül)
jelez: a felmérést, olvasást, elemzést alügynök végezze, a sessionlista szűrve, nagy fájlból csak a kellő szakasz. A küszöb
karakterben a `PARDES_VALASZ_KUSZOB` környezeti változóból (alap 40000); hibás vagy nem pozitív érték esetén az alap. Ha a
kontextus-küszöb is jelez ugyanabban a hívásban, a két szöveg egy `additionalContext`-ben követi egymást.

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

CSERE_KUSZOB = 300000  # alapérték; felülírja a PARDES_CSERE_KUSZOB
KUSZOB_VALTOZO = 'PARDES_CSERE_KUSZOB'
LEPES = 50000
VALASZ_KUSZOB = 40000  # alapérték karakterben; felülírja a PARDES_VALASZ_KUSZOB (DT-F241ia/ib)
VALASZ_VALTOZO = 'PARDES_VALASZ_KUSZOB'
LEZARAS_PLAFON = 400000  # DT-F241lz: eddig fejezheti be a session a lezárást a cserehatár után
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


def csere_kuszob():
    """A cserehatár tokenben: a PARDES_CSERE_KUSZOB, ha pozitív egész; különben az alap (300000)."""
    nyers = os.environ.get(KUSZOB_VALTOZO, '').strip()
    try:
        ertek = int(nyers)
    except ValueError:
        return CSERE_KUSZOB
    return ertek if ertek > 0 else CSERE_KUSZOB


def kuszob_szint(tokenek):
    """0 = küszöb alatt; különben a legutóbb átlépett küszöb."""
    hatar = csere_kuszob()
    if tokenek < hatar:
        return 0
    szint = hatar + ((tokenek - hatar) // LEPES) * LEPES
    if hatar < LEZARAS_PLAFON <= tokenek:  # DT-F241lz: a 400 ezer mindig külön szint (ott kötelező a csere)
        szint = max(szint, LEZARAS_PLAFON)
    return szint


def lezarasi_kivetel(tokenek):
    """DT-F241lz: igaz, ha a cserehatár fölött még a lezárási kivétel érvényes (a cserehatár és a 400 ezer között)."""
    return csere_kuszob() <= tokenek < LEZARAS_PLAFON


def uzenet(tokenek, szint):
    ezer = tokenek // 1000
    csere = csere_kuszob()
    if lezarasi_kivetel(tokenek):
        return ('KONTEXTUS-KAPU: a kontextus kb. %d ezer token, a %d ezres cserehatár fölött. '
                'Új lépést ne kezdj. Ha már csak a lezárás van hátra (az eredmény leírása a kontextusban lévőből, '
                'commit, PR, kapuk), fejezd be magad, legfeljebb %d ezer tokenig; ha új mérés, olvasás vagy javítókör '
                'van hátra, írd meg a teljes átadó jegyzetet, és jelezd a cserét az indító sessionnek vagy a '
                'szerkesztőnek. A csere-jelzésbe írd bele: hány ezer token kell becslésed szerint a hátralévő '
                'munkához, és van-e benne új értelmező munka; 100 ezer alatt és értelmező munka nélkül az integrátor '
                'a %d ezerig folytatást ajánlja a szerkesztőnek (CSAPDAK.md „Az átadó önálló”).'
                % (ezer, csere // 1000, LEZARAS_PLAFON // 1000, LEZARAS_PLAFON // 1000))  # DT-F287a
    hatar = csere if csere >= LEZARAS_PLAFON else LEZARAS_PLAFON
    return ('KONTEXTUS-KAPU: a kontextus kb. %d ezer token, a %d ezres határ fölött. '
            'A csere most kötelező: a mostani lépést fejezd be, újat ne kezdj; írd meg a teljes átadó jegyzetet, és jelezd '
            'a cserét az indító sessionnek vagy a szerkesztőnek. Minden további lépés a teljes kontextust újraolvassa.'
            % (ezer, hatar // 1000))


def allapot_fajl(session_id):
    tiszta = ''.join(c for c in str(session_id) if c.isalnum() or c in '-_')[:80] or 'ismeretlen'
    return os.path.join(tempfile.gettempdir(), 'kontextus_figyelo_%s.txt' % tiszta)


def mar_szolt(fajl):
    try:
        with open(fajl, encoding='utf-8') as f:
            return int(f.read().strip() or 0)
    except (OSError, ValueError):
        return 0


def valasz_kuszob():
    """A nagy eszközválasz határa karakterben: a PARDES_VALASZ_KUSZOB, ha pozitív egész; különben az alap (40000)."""
    nyers = os.environ.get(VALASZ_VALTOZO, '').strip()
    try:
        ertek = int(nyers)
    except ValueError:
        return VALASZ_KUSZOB
    return ertek if ertek > 0 else VALASZ_KUSZOB


def valasz_hossz(bemenet):
    """A tool_response szöveges hossza karakterben (nem szöveg esetén JSON-szerializálva); hiányzónál 0."""
    valasz = bemenet.get('tool_response')
    if valasz is None:
        return 0
    if not isinstance(valasz, str):
        valasz = json.dumps(valasz, ensure_ascii=False)
    return len(valasz)


def valasz_uzenet(hossz):
    return ('Nagy eszközválasz (%d karakter): felmérés, olvasás, elemzés alügynökön, csak a következtetés jöjjön vissza; '
            'sessionlista szűrve, nagy fájlból a kellő szakasz (MUNKAMENET.md „Az integrátor munkarendje”, „Keret”).' % hossz)


def kontextus_jelzes(bemenet):
    """A kontextus-küszöb jelzése (szöveg) vagy None; a küszöbállapotot is frissíti."""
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
    return uzenet(tokenek, szint)


def futtat(bemenet):
    """A hook kimenete (szöveg) vagy None."""
    reszek = []
    jelzes = kontextus_jelzes(bemenet)
    if jelzes:
        reszek.append(jelzes)
    hossz = valasz_hossz(bemenet)
    if hossz > valasz_kuszob():
        reszek.append(valasz_uzenet(hossz))
    if not reszek:
        return None
    return json.dumps({'hookSpecificOutput': {
        'hookEventName': bemenet.get('hook_event_name') or 'PostToolUse',
        'additionalContext': ' '.join(reszek)}}, ensure_ascii=False)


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
