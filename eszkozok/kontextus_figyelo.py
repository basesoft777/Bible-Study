#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kontextus_figyelo.py -- a kontextus-figyelmeztetés (CLAUDE.md „Munkamód” 10.; MUNKAMENET.md „Lépéshatári átadás”).

Claude Code PostToolUse-hook. Az asztali app a projekt `.claude/settings.json` hookját nem futtatja (mérve 2026-11-30),
ezért a felhasználói `~/.claude/settings.json` hívja egy indítón át (`~/.claude/hooks/kontextus_figyelo_indito.py`), amely
a hook-bemenet `cwd` mezőjéből megkeresi ezt a szkriptet a worktree-ben. A hook bemenete (stdin, JSON) megadja a session átiratát
(`transcript_path`); a szkript az átirat végéről kiolvassa az utolsó asszisztens-üzenet `usage` mezőjét, és ebből a
mostani kontextust (input + cache-olvasás + cache-írás). Ha a kontextus eléri a küszöböt (alább), egyszer figyelmeztet:
a figyelmeztetés `additionalContext`-ként a modellhez jut, és egy sorban a szerkesztőnek szól. Más küszöb nincs, csere
vagy átadó nincs (a szerkesztő, 2026-12-12: „nem kell átadót irni csak az én kérésemre 600 ezernél kérek figyelmeztetést
ez általános szabály”; a régi 300/400 ezres szabály szavai: `CSAPDAK.md` „A kontextus-plafon története”). Küszöb alatt
és ismételt lépésnél nem ír semmit.

A küszöb környezeti változóból felülírható: `PARDES_CSERE_KUSZOB` (egész, token; alap 600000). Hibás vagy nem
pozitív érték esetén az alap marad. A változót a hookot futtató folyamat környezete adja (pl. a gép felhasználói
`~/.claude/settings.json` `env` mezője).

Nagy eszközválasz (DT-F241ia, DT-F241ib; a szerkesztő, 2026-12-08: „menjen a két szabály az új integrátorhoz”): ha a hook-bemenet
`tool_response` mezője (JSON-szerializálva, ha nem szöveg) a küszöbnél hosszabb, a hook minden ilyen válasznál (állapot nélkül)
jelez: a felmérést, olvasást, elemzést alügynök végezze, a sessionlista szűrve, nagy fájlból csak a kellő szakasz. A küszöb
karakterben a `PARDES_VALASZ_KUSZOB` környezeti változóból (alap 40000); hibás vagy nem pozitív érték esetén az alap. Ha a
kontextus-küszöb is jelez ugyanabban a hívásban, a két szöveg egy `additionalContext`-ben követi egymást.

Kisebb tömörítési ablak (DT-F296k; a szerkesztő, 2026-12-13: „Kezelnünk kell az eltérő kontextus ablakot is. A gazdák handoffja
jól működött egy auto compactal nem kellene tudást vesziteni”): a hook az átiratból kiolvassa a session modelljét (az utolsó
asszisztens-üzenet `message.model` mezője), és ebből a tömörítési ablakot: `CLAUDE_CODE_AUTO_COMPACT_WINDOW` környezeti
változó > a settings-fájlok (felhasználói, projekt, helyi) `modelSettings.<modell>.autoCompactWindow`, ill. `autoCompactWindow`
mezője > a `eszkozok/kontextus_ablak.json` tábla (leghosszabb egyező előtag) > a tábla `alap_ablak`-ja (400 ezer). A hook-bemenet
modellt és ablakot nem ad (a SessionStart kivételével), ezért ez becslés; a tábla a Claude Code dokumentációján és a 2026-12-13-i
mérésen áll. A küszöb min(600 ezer, ablak × biztonsági arány 0,80); az automatikus tömörítés az ablak × 0,92-nél jön. Ha a
küszöb az ablak miatt 600 ezer alatt van, a jelzés neve a küszöbbel nő/csökken (`KONTEXTUS-320` a 400 ezres ablakon).
Szerepek (a szerkesztő, 2026-12-13: „az integrátotnál, a gazdák cserélnek”): a gazda a küszöbnél befejezi a mostani lépését,
handoffot ír (`/csere` alapmód) és szól az orkesztrátornak; az orkesztrátor csak figyelmeztet, és szól a gazdáknak, hogy új kört
ne indítsanak. A szerepet a session címe adja (a szerkesztő, 2026-12-13: „az orkesztrátor nevében benne van”; a cím kapuja:
`eszkozok/session_cim_or.py`): az átirat utolsó `custom-title` sorának `customTitle` mezője. „Orkesztrátor”-ral kezdődő cím →
orkesztrátor-üzenet; más cím → gazda-üzenet; ha cím nincs vagy nem olvasható → a kétszerepes üzenet.

PreCompact-ág (`hook_event_name` = `PreCompact`, `trigger` = `auto`): a hook nem blokkol (a blokkolt tömörítés a kontextushibánál
a kérést is elbuktatná), hanem a stdout-ján a tömörítési összefoglaló utasítását adja: mit őrizzen meg az összefoglaló, és hogy
a tömörítés utáni első lépés a handoff. Kézi `/compact`-nál nem ír semmit.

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

CSERE_KUSZOB = 600000  # alapérték; felülírja a PARDES_CSERE_KUSZOB
KUSZOB_VALTOZO = 'PARDES_CSERE_KUSZOB'
VALASZ_KUSZOB = 40000  # alapérték karakterben; felülírja a PARDES_VALASZ_KUSZOB (DT-F241ia/ib)
VALASZ_VALTOZO = 'PARDES_VALASZ_KUSZOB'
OLVASOTT_FAROK = 600000  # bájt az átirat végéről
ABLAK_TABLA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kontextus_ablak.json')
ALAP_ABLAK = 400000  # ha a tábla sem olvasható
TOMORITES_ARANY = 0.92  # mért 2026-12-13: 400 ezres ablak, tömörítés kb. 368 ezernél
BIZTONSAGI_ARANY = 0.80
ABLAK_VALTOZO = 'CLAUDE_CODE_AUTO_COMPACT_WINDOW'
FELHASZNALOI_BEALLITAS = os.path.join(os.path.expanduser('~'), '.claude', 'settings.json')


def utolso_kontextus(atirat):
    """Az utolsó asszisztens-üzenet kontextusa tokenben, vagy None."""
    return utolso_adatok(atirat)[0]


def utolso_adatok(atirat):
    """(kontextus tokenben vagy None, a session modellje vagy None) az átirat végéről."""
    tokenek, modell = None, None
    try:
        meret = os.path.getsize(atirat)
        with open(atirat, 'rb') as f:
            if meret > OLVASOTT_FAROK:
                f.seek(meret - OLVASOTT_FAROK)
            farok = f.read().decode('utf-8', errors='replace')
    except OSError:
        return None, None
    for sor in reversed(farok.split('\n')):
        if '"usage"' not in sor and '"model"' not in sor:
            continue
        try:
            adat = json.loads(sor)
        except ValueError:
            continue
        uzenet = adat.get('message') if isinstance(adat, dict) else None
        if not isinstance(uzenet, dict) or uzenet.get('role') != 'assistant':
            continue
        m = uzenet.get('model')
        if modell is None and isinstance(m, str) and m and not m.startswith('<'):
            modell = m
        if tokenek is None:
            u = uzenet.get('usage') or {}
            osszeg = sum(int(u.get(k) or 0) for k in
                         ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens'))
            if osszeg:
                tokenek = osszeg
        if tokenek is not None and modell is not None:
            break
    return tokenek, modell


def session_cim(atirat):
    """Az átirat utolsó `custom-title` sorának címe, vagy None (az egész fájlt soronként nézi, a nyers szöveget nem tartja)."""
    cim = None
    try:
        with open(atirat, 'rb') as f:
            for nyers in f:
                if b'"custom-title"' not in nyers:
                    continue
                try:
                    adat = json.loads(nyers.decode('utf-8', errors='replace'))
                except ValueError:
                    continue
                if isinstance(adat, dict) and adat.get('type') == 'custom-title':
                    c = adat.get('customTitle')
                    if isinstance(c, str) and c.strip():
                        cim = c.strip()
    except OSError:
        return None
    return cim


def cim_szerep(cim):
    """'orkesztrator' (a cím „Orkesztrátor”-ral kezdődik), 'gazda' (más cím) vagy None (nincs cím)."""
    if not cim:
        return None
    return 'orkesztrator' if cim.lower().startswith('orkesztrátor') else 'gazda'


def token_szam(ertek):
    """Tokenszám egészből vagy szövegből (`400000`, `400k`, `1M`); hibásnál None."""
    if isinstance(ertek, bool):
        return None
    if isinstance(ertek, (int, float)):
        return int(ertek) if ertek > 0 else None
    if not isinstance(ertek, str):
        return None
    t = ertek.strip().lower().replace('_', '')
    szorzo = 1
    if t.endswith('k'):
        szorzo, t = 1000, t[:-1]
    elif t.endswith('m'):
        szorzo, t = 1000000, t[:-1]
    try:
        v = int(float(t) * szorzo)
    except ValueError:
        return None
    return v if v > 0 else None


def _json(ut):
    try:
        with open(ut, encoding='utf-8') as f:
            adat = json.load(f)
        return adat if isinstance(adat, dict) else {}
    except (OSError, ValueError):
        return {}


def _modell_kulcs(szotar, modell):
    """A szótár modellre illő értéke: pontos kulcs, leghosszabb előtag, majd álnév (opus, sonnet, …) a modellnévben."""
    if not isinstance(szotar, dict) or not modell:
        return None
    if modell in szotar:
        return szotar[modell]
    elotagok = [k for k in szotar if isinstance(k, str) and k and modell.startswith(k)]
    if elotagok:
        return szotar[max(elotagok, key=len)]
    for k in szotar:
        if isinstance(k, str) and k in ('opus', 'sonnet', 'haiku', 'fable') and k in modell:
            return szotar[k]
    return None


def beallitas_fajlok(cwd):
    """A settings-fájlok a Claude Code elsőbbsége szerint növekvő sorrendben: felhasználói, projekt, helyi."""
    fajlok = [FELHASZNALOI_BEALLITAS]
    otthon = os.path.dirname(os.path.dirname(os.path.abspath(FELHASZNALOI_BEALLITAS)))
    if cwd:
        p = os.path.abspath(cwd)
        while True:
            if os.path.normcase(p) != os.path.normcase(otthon) and os.path.isdir(os.path.join(p, '.claude')):
                fajlok += [os.path.join(p, '.claude', 'settings.json'), os.path.join(p, '.claude', 'settings.local.json')]
                break
            szulo = os.path.dirname(p)
            if szulo == p:
                break
            p = szulo
    return fajlok


def ablak_tabla():
    adat = _json(ABLAK_TABLA)
    alap = token_szam(adat.get('alap_ablak')) or ALAP_ABLAK
    try:
        tom = float(adat.get('tomorites_arany') or TOMORITES_ARANY)
        bizt = float(adat.get('biztonsagi_arany') or BIZTONSAGI_ARANY)
    except (TypeError, ValueError):
        tom, bizt = TOMORITES_ARANY, BIZTONSAGI_ARANY
    return alap, tom, bizt, adat.get('modellek') or {}


def ablak_meret(modell, cwd=None):
    """(a tömörítési ablak tokenben, a forrás neve) a docstringben leírt sorrend szerint."""
    env = token_szam(os.environ.get(ABLAK_VALTOZO, ''))
    if env:
        return env, 'env'
    talalt = None
    for fajl in beallitas_fajlok(cwd):
        adat = _json(fajl)
        msz = _modell_kulcs(adat.get('modelSettings'), modell)
        v = token_szam(msz.get('autoCompactWindow')) if isinstance(msz, dict) else None
        v = v or token_szam(adat.get('autoCompactWindow'))
        if v:
            talalt = (v, 'settings')
    if talalt:
        return talalt
    alap, _, _, modellek = ablak_tabla()
    v = token_szam(_modell_kulcs(modellek, modell))
    if v:
        return v, 'tabla'
    return alap, 'alap'


def ablak_kuszob(ablak):
    """(figyelmeztetési küszöb, tömörítési pont) az ablakból: min(600 ezer/env, ablak × 0,80), ablak × 0,92."""
    _, tom, bizt, _ = ablak_tabla()
    return min(csere_kuszob(), int(ablak * bizt)), int(ablak * tom)


def csere_kuszob():
    """A figyelmeztetési küszöb tokenben: a PARDES_CSERE_KUSZOB, ha pozitív egész; különben az alap (600000)."""
    nyers = os.environ.get(KUSZOB_VALTOZO, '').strip()
    try:
        ertek = int(nyers)
    except ValueError:
        return CSERE_KUSZOB
    return ertek if ertek > 0 else CSERE_KUSZOB


def kuszob_szint(tokenek, ablak=None):
    """0 = küszöb alatt; különben a küszöb (egyetlen szint: egyszer szól). Ablak nélkül a 600 ezres (env) küszöb."""
    hatar = ablak_kuszob(ablak)[0] if ablak else csere_kuszob()
    return hatar if tokenek >= hatar else 0


PRECOMPACT_UTASITAS = (
    'TÖMÖRÍTÉSI UTASÍTÁS (Biblialex, kontextus-ablak kapu): az összefoglaló első bekezdése a handoff magja, szó szerint megőrzendő: '
    'az ág és a worktree útja; a feladat (brief-azonosító, F-szám) és a teljes cél; a meghozott döntések indokkal és a '
    'szerkesztő idézett mondatai szó szerint; a kész és a nyitott lépések listája; a nyitott PR száma és CI-állapota; a '
    'repóbeli átadó útja, ha van. A tömörítés utáni első lépés: a handoff megírása vagy frissítése (`/csere` alapmód: '
    'repóbeli átadó + handoff:handoff mutató), és jelzés az orkesztrátornak, hogy a session tömörült.')


GAZDA_RESZ = 'Gazda: fejezd be a mostani lépést, írd meg a handoffot (`/csere`), szólj az orkesztrátornak.'
ORK_RESZ = 'Orkesztrátor: csak figyelmeztetés; szólj a gazdáknak, hogy új kört ne indítsanak.'


def uzenet(tokenek, szint, ablak=None, szerep=None):
    """A küszöbüzenet a szerep szerint (a szerkesztő, 2026-12-13: „az integrátotnál, a gazdák cserélnek”); szerep nélkül
    mindkét szerepnek szól."""
    ablak_resz = ' / %d ezer' % (ablak // 1000) if ablak else ''
    teendo = {'gazda': GAZDA_RESZ, 'orkesztrator': ORK_RESZ}.get(szerep, GAZDA_RESZ + ' ' + ORK_RESZ)
    return 'KONTEXTUS-%d: %d ezer%s. %s' % (szint // 1000, tokenek // 1000, ablak_resz, teendo)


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
    tokenek, modell = utolso_adatok(atirat)
    if not tokenek:
        return None
    ablak = ablak_meret(modell, bemenet.get('cwd'))[0]
    szint = kuszob_szint(tokenek, ablak)
    fajl = allapot_fajl(bemenet.get('session_id') or atirat)
    if szint == 0 or szint <= mar_szolt(fajl):
        return None
    try:
        with open(fajl, 'w', encoding='utf-8') as f:
            f.write(str(szint))
    except OSError:
        pass
    return uzenet(tokenek, szint, ablak, cim_szerep(session_cim(atirat)))


def futtat(bemenet):
    """A hook kimenete (szöveg) vagy None."""
    if bemenet.get('hook_event_name') == 'PreCompact':
        return PRECOMPACT_UTASITAS if bemenet.get('trigger') == 'auto' else None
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
        t, m = utolso_adatok(argv[2])
        ablak, forras = ablak_meret(m, os.getcwd())
        print('kontextus: %s token; modell: %s; ablak: %s (%s); küszöb, tömörítés: %s; szint: %s; szerep: %s'
              % (t, m, ablak, forras, ablak_kuszob(ablak), kuszob_szint(t, ablak) if t else '-',
                 cim_szerep(session_cim(argv[2]))))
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
