#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kontextus_figyelo.py -- a kontextus-figyelmeztetés (CLAUDE.md „Munkamód” 10.; MUNKAMENET.md „Lépéshatári átadás”).

Claude Code PostToolUse-, PreCompact- és SessionStart-hook. A projekt `.claude/settings.json` hívja; a felhasználói
`~/.claude/settings.json` is hívja egy indítón át (`~/.claude/hooks/kontextus_figyelo_indito.py`, a hook-bemenet `cwd`
mezőjéből keresi meg ezt a szkriptet). A 2026-11-30-i „a projekt-hook nem fut” mérés elavult (a #1197 projekt-hookja ma élőben
fut); a régi hiba oka valószínűleg a PATH vagy a munkakönyvtár volt. Kettős futás ellen a szkript idempotens: ugyanarra a
hook-bemenetre (a stdin JSON kivonata, sessionönként) csak az első hívás ír, a második csendben kilép (kizárólagos létrehozású
jelzőfájl, versenybiztos); a küszöbállapot atomikus cserével íródik. A hook bemenete (stdin, JSON) megadja a session átiratát
(`transcript_path`); a szkript az átirat végéről kiolvassa az utolsó asszisztens-üzenet `usage` mezőjét, és ebből a
mostani kontextust (input + cache-olvasás + cache-írás). Ha a kontextus eléri a küszöböt (alább), egyszer figyelmeztet:
a figyelmeztetés `additionalContext`-ként a modellhez jut, és egy sorban a szerkesztőnek szól. A küszöbök és a szerepek
alább (2026-12-20 óta D45: a szerkesztő: „Igen, 300 ezer lépéshatáron”: a kapitány és a gazda is 300 ezernél kap jelzést; a
korábbi szabályok szavai: `CSAPDAK.md` „A kontextus-plafon története”). Küszöb alatt
és ismételt lépésnél nem ír semmit.

A küszöb környezeti változóból felülírható: `PARDES_CSERE_KUSZOB` (egész, token; alap 300000). Hibás vagy nem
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
mérésen áll. A tábla modellenként a tömörítési arányt is adja (Opus, Sonnet, ismeretlen: 400 ezer, 0,92; az Opus 1 milliós ablakát
a settings `autoCompactWindow` adja, azon a tábla `tomorites_arany_1m` aránya áll: 0,97, mért 2026-12-13). A küszöb min(300 ezer, ablak × biztonsági arány 0,80); az automatikus tömörítés az ablak × arány-nál jön. Az 1 milliós ablakon a gazda, ha az utód nem
indítható (a szerkesztő nincs jelen), a lépése végéig folytathatja, legfeljebb 850 ezerig; ott második, kemény jelzés jön
(`KONTEXTUS-850`: állj meg a lépés végén; a szerkesztő, 2026-12-13: „mehet mind a négy”). Ha a
küszöb az ablak miatt 300 ezer alatt van, a jelzés neve a küszöbbel csökken (`KONTEXTUS-160` a 200 ezres ablakon).
Szerepek (D42, D45): a gazda a küszöb után befejezi a folyamatban lévő tervlépést (PR kész, KÉSZ elküldve), utána átadót ír
(`/csere` alapmód) és szól az orkesztrátornak, aki az utódot indítja; lépés közepén nem cserél. Az orkesztrátor (kapitány) átadót ír
a repóba, és a szerkesztő szavára cserél. A szerepet a session címe adja (a szerkesztő, 2026-12-13: „az orkesztrátor nevében benne van”; a cím kapuja:
`eszkozok/session_cim_or.py`): az átirat utolsó `custom-title` sorának `customTitle` mezője. „Orkesztrátor”-ral (vagy a régi
„Integrátor”-ral) kezdődő cím →
orkesztrátor-üzenet; más cím → gazda-üzenet; ha cím nincs vagy nem olvasható → a kétszerepes üzenet.

PreCompact-ág (`hook_event_name` = `PreCompact`, `trigger` = `auto`): a hook nem blokkol (a blokkolt tömörítés a kontextushibánál
a kérést is elbuktatná), hanem a stdout-ján a tömörítési összefoglaló utasítását adja: mit őrizzen meg az összefoglaló, és hogy
a tömörítés utáni első lépés a handoff (dokumentált: „When a PreCompact hook exits 0 and doesn't block, Claude Code uses its
stdout as instructions for the compaction summary”, code.claude.com/docs/en/hooks). Kézi `/compact`-nál nem ír semmit.
SessionStart-ág (`source` = `compact`, a tömörítés után): `additionalContext`-ként a handoff-utasítást adja; ez nem függ attól,
hogy az összefoglaló megőrizte-e a PreCompact-utasítást.

A szkript soha nem állítja meg a munkát: hiba esetén csendben kilép 0-val. A nyers átiratot nem írja ki.
Állapot: a küszöb, amelynél már szólt, és az utolsó esemény jelzője sessionönként a rendszer ideiglenes mappájában.

Kézi próba:
    python eszkozok/kontextus_figyelo.py --proba <átirat.jsonl>
"""
import glob
import hashlib
import json
import os
import sys
import tempfile
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

CSERE_KUSZOB = 300000  # alapérték; felülírja a PARDES_CSERE_KUSZOB
KUSZOB_VALTOZO = 'PARDES_CSERE_KUSZOB'
VALASZ_KUSZOB = 40000  # alapérték karakterben; felülírja a PARDES_VALASZ_KUSZOB (DT-F241ia/ib)
VALASZ_VALTOZO = 'PARDES_VALASZ_KUSZOB'
OLVASOTT_FAROK = 600000  # bájt az átirat végéről
ABLAK_TABLA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kontextus_ablak.json')
ALAP_ABLAK = 400000  # ha a tábla sem olvasható
TOMORITES_ARANY = 0.92  # ismeretlen modellre; mért 2026-12-13: 400 ezres ablak, tömörítés kb. 368 ezernél
ALLAPOT_MAPPA = tempfile.gettempdir()
KETTOS_ABLAK = 60  # másodperc: ennyin belül azonos bemenet = ugyanaz az esemény (PreCompact/SessionStart ismétlődő bemenete miatt)
KEMENY_KUSZOB = 850000  # a gazda második, kemény jelzése (a szerkesztő, 2026-12-13: „mehet mind a négy”)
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
    """'orkesztrator' (a cím „Orkesztrátor”-ral vagy a régi „Integrátor”-ral kezdődik), 'gazda' (más cím) vagy None."""
    if not cim:
        return None
    return 'orkesztrator' if cim.lower().startswith(('orkesztrátor', 'integrátor')) else 'gazda'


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
            if os.path.normcase(p) in (os.path.normcase(otthon), os.path.normcase(os.path.expanduser('~'))):
                break  # a felhasználói .claude nem projektmappa
            if os.path.isdir(os.path.join(p, '.claude')):
                fajlok += [os.path.join(p, '.claude', 'settings.json'), os.path.join(p, '.claude', 'settings.local.json')]
                break
            szulo = os.path.dirname(p)
            if szulo == p:
                break
            p = szulo
    return fajlok


def ablak_tabla():
    """(alap ablak, alap tömörítési arány, biztonsági arány, modellek) a táblából, hibánál a konstansok."""
    adat = _json(ABLAK_TABLA)
    alap = token_szam(adat.get('alap_ablak')) or ALAP_ABLAK
    try:
        tom = float(adat.get('alap_tomorites_arany') or TOMORITES_ARANY)
        bizt = float(adat.get('biztonsagi_arany') or BIZTONSAGI_ARANY)
    except (TypeError, ValueError):
        tom, bizt = TOMORITES_ARANY, BIZTONSAGI_ARANY
    modellek = adat.get('modellek')
    return alap, tom, bizt, modellek if isinstance(modellek, dict) else {}


def tabla_sor(modell, ablak=None):
    """(ablak vagy None, tömörítési arány) a tábla modellsorából; nincs sor: (None, alap arány). F296: ha a sor
    `tomorites_arany_1m` mezőt ad, vagy a táblának `alap_tomorites_arany_1m` értéke van, és az ablak legalább 1 millió, az az
    arány minden modellre (mért 2026-12-13: Opus 1 milliós ablak, tömörítés kb. 97%-nál); a 0,92 a 400 ezres ablak mért aránya, ott marad."""
    _, tom, _, modellek = ablak_tabla()
    nagy = _json(ABLAK_TABLA).get('alap_tomorites_arany_1m')  # ismeretlen modellre 1 milliós ablakon (mért 2026-12-13: 97%)
    try:
        if ablak and ablak >= 1000000 and nagy:
            tom = float(nagy)
    except (TypeError, ValueError):
        pass
    sor = _modell_kulcs(modellek, modell)
    if isinstance(sor, dict):
        try:
            arany = float(sor.get('tomorites_arany') or tom)
            if ablak and ablak >= 1000000:  # 1M-en minden modellre a mért 97% (a sor 0,92-je a 400 ezres ablaké)
                arany = float(sor.get('tomorites_arany_1m') or nagy or arany)
        except (TypeError, ValueError):
            arany = tom
        return token_szam(sor.get('ablak')), arany
    return token_szam(sor), tom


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
    v = tabla_sor(modell)[0]
    if v:
        return v, 'tabla'
    return ablak_tabla()[0], 'alap'


def ablak_kuszob(ablak, modell=None):
    """(figyelmeztetési küszöb, tömörítési pont): min(300 ezer/env, ablak × 0,80), ablak × a modell tömörítési aránya."""
    _, _, bizt, _ = ablak_tabla()
    return min(csere_kuszob(), int(ablak * bizt)), int(ablak * tabla_sor(modell, ablak)[1])


def kemeny_ervenyes(ablak, modell=None):
    """A 850 ezres kemény jelzés csak ott él, ahol az első küszöb fölött és a tömörítés előtt van (1 milliós ablak)."""
    if not ablak:
        return False
    elso, tomorites = ablak_kuszob(ablak, modell)
    return elso < KEMENY_KUSZOB < tomorites


def csere_kuszob():
    """A figyelmeztetési küszöb tokenben: a PARDES_CSERE_KUSZOB, ha pozitív egész; különben az alap (300000)."""
    nyers = os.environ.get(KUSZOB_VALTOZO, '').strip()
    try:
        ertek = int(nyers)
    except ValueError:
        return CSERE_KUSZOB
    return ertek if ertek > 0 else CSERE_KUSZOB


def kuszob_szint(tokenek, ablak=None, modell=None):
    """0 = küszöb alatt; különben az elért legmagasabb szint (első küszöb, ill. 1 milliós ablakon 850 ezer); szintenként
    egyszer szól. Ablak nélkül a 300 ezres (env) küszöb, kemény szint nélkül."""
    if kemeny_ervenyes(ablak, modell) and tokenek >= KEMENY_KUSZOB:
        return KEMENY_KUSZOB
    hatar = ablak_kuszob(ablak, modell)[0] if ablak else csere_kuszob()
    return hatar if tokenek >= hatar else 0


PRECOMPACT_UTASITAS = (
    'TÖMÖRÍTÉSI UTASÍTÁS (Biblialex, kontextus-ablak kapu): az összefoglaló első bekezdése a handoff magja, szó szerint megőrzendő: '
    'az ág és a worktree útja; a feladat (brief-azonosító, F-szám) és a teljes cél; a meghozott döntések indokkal és a '
    'szerkesztő idézett mondatai szó szerint; a kész és a nyitott lépések listája; a nyitott PR száma és CI-állapota; a '
    'repóbeli átadó útja, ha van. A tömörítés utáni első lépés: a handoff megírása vagy frissítése (`/csere` alapmód: '
    'repóbeli átadó + handoff:handoff mutató), és jelzés az orkesztrátornak, hogy a session tömörült.')


TOMORITES_UTAN = (
    'A session most tömörült (Biblialex, kontextus-ablak kapu). Gazda: első lépésként írd meg vagy frissítsd a handoffot '
    '(`/csere` alapmód: repóbeli átadó + handoff:handoff mutató), és szólj az orkesztrátornak, hogy a session tömörült. '
    'Orkesztrátor: jelezd a szerkesztőnek egy sorban, és dolgozz tovább.')


GAZDA_RESZ = ('Gazda: fejezd be a folyamatban lévő tervlépést (PR kész, KÉSZ elküldve), utána írd meg az átadót a repóba (`/csere`), '
             'és szólj az orkesztrátornak; lépés közepén nem cserélsz.')
GAZDA_HALASZTAS = (' Ha az utód nem indítható (a szerkesztő nincs jelen), a lépés végéig folytathatod, legfeljebb %d ezerig.'
                   % (KEMENY_KUSZOB // 1000))
ORK_RESZ = 'Orkesztrátor: írj átadót a repóba (csak a tervtáblában nem álló élő ügyek); a cserét a szerkesztő szavára hajtod végre.'
GAZDA_KEMENY = 'Gazda: állj meg a lépés végén; a handoff legyen kész, szólj az orkesztrátornak.'
ORK_KEMENY = 'Orkesztrátor: csak figyelmeztetés; a tömörítés kb. %d ezernél jön.'


def uzenet(tokenek, szint, ablak=None, szerep=None, modell=None):
    """A küszöbüzenet a szerep szerint (a szerkesztő, 2026-12-13: „az integrátotnál, a gazdák cserélnek”); szerep nélkül
    mindkét szerepnek szól."""
    ablak_resz = ' / %d ezer' % (ablak // 1000) if ablak else ''
    if szint == KEMENY_KUSZOB and kemeny_ervenyes(ablak, modell):
        gazda, ork = GAZDA_KEMENY, ORK_KEMENY % (ablak_kuszob(ablak, modell)[1] // 1000)
    else:
        gazda = GAZDA_RESZ + (GAZDA_HALASZTAS if kemeny_ervenyes(ablak, modell) else '')
        ork = ORK_RESZ
    teendo = {'gazda': gazda, 'orkesztrator': ork}.get(szerep, gazda + ' ' + ork)
    return 'KONTEXTUS-%d: %d ezer%s. %s' % (szint // 1000, tokenek // 1000, ablak_resz, teendo)


def _tiszta(session_id):
    return ''.join(c for c in str(session_id) if c.isalnum() or c in '-_')[:80] or 'ismeretlen'


def allapot_fajl(session_id):
    return os.path.join(ALLAPOT_MAPPA, 'kontextus_figyelo_%s.txt' % _tiszta(session_id))


def elso_hivas(bemenet):
    """Kettős futás ellen: True, ha ez az első hívás erre a hook-bemenetre (sessionönként); a második False.

    A jelzőfájl (a bemenet kivonata + percszelet) kizárólagos létrehozással (O_EXCL) készül, ezért két párhuzamos hívásból
    pontosan egy nyer; a percszelet-határon az előző szelet friss (KETTOS_ABLAK-on belüli) jelzője is ismétlésnek számít. Így
    a PreCompact/SessionStart később ismétlődő, azonos bemenete újra jelezhet. Session-azonosító nélkül (kézi próba, teszt)
    mindig True. A session KETTOS_ABLAK-nál régebbi jelzőit a nyertes törli."""
    sid = bemenet.get('session_id')
    if not sid:
        return True
    kivonat = hashlib.sha1(json.dumps(bemenet, sort_keys=True, ensure_ascii=False, default=str)
                           .encode('utf-8')).hexdigest()[:16]
    elotag = os.path.join(ALLAPOT_MAPPA, 'kontextus_figyelo_%s.esemeny_' % _tiszta(sid))
    most = time.time()
    szelet = int(most // KETTOS_ABLAK)
    try:
        fd = os.open('%s%s_%d' % (elotag, kivonat, szelet), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.close(fd)
    except FileExistsError:
        return False
    except OSError:
        return True
    try:
        if most - os.path.getmtime('%s%s_%d' % (elotag, kivonat, szelet - 1)) < KETTOS_ABLAK:
            return False
    except OSError:
        pass
    sajat = '%s%s_%d' % (elotag, kivonat, szelet)
    for regi in glob.glob(glob.escape(elotag) + '*'):
        try:
            if regi != sajat and most - os.path.getmtime(regi) > 2 * KETTOS_ABLAK:
                os.remove(regi)
        except OSError:
            pass
    return True


def allapot_ir(fajl, szint):
    """A küszöbállapot atomikus cserével (ideiglenes fájl + os.replace)."""
    try:
        ideiglenes = '%s.%d.tmp' % (fajl, os.getpid())
        with open(ideiglenes, 'w', encoding='utf-8') as f:
            f.write(str(szint))
        os.replace(ideiglenes, fajl)
    except OSError:
        pass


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
    szint = kuszob_szint(tokenek, ablak, modell)
    fajl = allapot_fajl(bemenet.get('session_id') or atirat)
    if szint == 0 or szint <= mar_szolt(fajl):
        return None
    allapot_ir(fajl, szint)
    return uzenet(tokenek, szint, ablak, cim_szerep(session_cim(atirat)), modell)


def futtat(bemenet):
    """A hook kimenete (szöveg) vagy None."""
    if not elso_hivas(bemenet):
        return None
    esemeny = bemenet.get('hook_event_name')
    if esemeny == 'PreCompact':
        return PRECOMPACT_UTASITAS if bemenet.get('trigger') == 'auto' else None
    if esemeny == 'SessionStart':
        if bemenet.get('source') != 'compact':
            return None
        return json.dumps({'hookSpecificOutput': {'hookEventName': 'SessionStart',
                                                  'additionalContext': TOMORITES_UTAN}}, ensure_ascii=False)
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
              % (t, m, ablak, forras, ablak_kuszob(ablak, m), kuszob_szint(t, ablak, m) if t else '-',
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
