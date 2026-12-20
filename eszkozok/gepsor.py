#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gepsor.py -- a gép nehéz futásainak közös, érkezési sorrendű (FIFO) sora. A gépen egyszerre annyi futás mehet, ahány
„hely” van (gépenkénti beállítás, alap 1); a lapgen-osztályú („kizárólagos”) futásból, a lapgen-tesztsorból és a lapgen-tesztsort
futtató teljes push előtti kapuból viszont gépenként mindig csak egy (CLAUDE.md Munkamód 7.; F254). A sor a kézi „szabad” jelet
váltja ki: aki nehéz futást indít, beáll a sorba, és a sor engedi tovább, ha a helyek között van számára szabad.

Használat (a repó gyökeréből, bármelyik worktree-ből; a sor a worktree-k között közös):
    python eszkozok/gepsor.py futtat --kizarolagos --leiras "lapgen-tesztek" -- python eszkozok/lapgen/tesztek/futtat.py
    python eszkozok/gepsor.py futtat --leiras "mérés" -- <parancs>           # rendes futás: a helyek száma szerint más futás mellett mehet
    python eszkozok/gepsor.py futtat --hatul --leiras "mérés" -- <parancs>   # alacsony elsőbbség: csak ha senki nem vár
    python eszkozok/gepsor.py futtat --rovid --leiras "F217" -- <parancs>    # rövid sáv: a hosszú, kizárólagos futás mellett is mehet
    python eszkozok/gepsor.py futtat --nem-valt --leiras "…" -- <parancs>   # a régi viselkedés: az elavult jegyeket nem váltja ki
    python eszkozok/gepsor.py futtat --fej-kotes-nelkul --leiras "…" -- <parancs>   # a jegy nem köti magát a munkakönyvtár HEAD-jéhez
    python eszkozok/gepsor.py allapot          # ki fut, ki vár (sorrendben); a halott jegyeket nem törli; „[ELAVULT FEJ]”: a fej elmozdult
    python eszkozok/gepsor.py naplo [--nap N]  # a várakozási napló összesítése (jegyenként: várt és futott perc)
    python eszkozok/gepsor.py leszed [--futo] [--szaraz]  # átadás előtt: a saját repó várakozó (--futo: futó) jegyei le (F265)
Kódból:
    import gepsor
    with gepsor.Sor('push_elott.py teljes kapu', kizarolagos=True):
        ...
A `futtat` kilépési kódja a parancsé; a sor hibájánál 2; ha a jegyet újabb jegy kiváltotta (lent: „Elavult jegy”), 3;
ha a munkakönyvtár HEAD-je a várakozás alatt elmozdult (lent: „Fej-kötés”), 4. A `Sor` ilyenkor `ElavultFej`-et dob; a hívó
(`push_elott.py`, `lapgen/tesztek/futtat.py`) „ELAVULT FEJ” sorral és 4-es kilépéssel kezeli.

Működés:
  * A sor egy könyvtár a repón kívül: `~/.pardes/gepsor/` (Windowson `%USERPROFILE%\\.pardes\\gepsor\\`, WSL-ben a WSL home-ja;
    a `PARDES_ZAR_KONYVTAR` felülírja a `~/.pardes`-t, mint a helyi ellenőrzés-zárnál). Egy beálló egy jegyfájl:
    `<idő ns>_<pid>_<véletlen>.jegy`, JSON (pid, a folyamat indulási ideje, gép, platform, leírás, munkakönyvtár, kezdet).
    A jegy ideiglenes névre íródik, és atomi átnevezéssel (`os.replace`) kerül a sorba: félig írt jegy nincs.
  * Helyek (F254): a gépenkénti beállítás a repón kívül van: a `PARDES_SOR_HELYEK` környezeti változó, különben a sorkönyvtár
    melletti `gepsor.json` (`~/.pardes/gepsor.json`: `{"helyek": 3}`). Alapérték és hibás érték: 1 (a helyi gépen semmi nem változik).
  * A sorrend a fájlnév (az érkezés ideje). Az fut, akinek az előtte álló (élő) jegyeinek száma kisebb, mint a helyek száma, és ha ő
    kizárólagos, előtte nem áll kizárólagos jegy; a többi 2 mp-enként újranéz, és kiírja, hányadik, és ki van előtte. A jegyek csak
    elfogynak a sor elejéről (új jegy a futók elé csak a hátsó jegy indulásakor kerülhet, azt az újranézés védi; a belépés
    nanoszekundumos versenyablaka, a jegy nevének és megjelenésének sorrendje, a régi kódban is megvolt), így a futók az első
    `helyek` jegy közül kerülnek ki, és két kizárólagos nem fut egyszerre. Kizárólagos futás rendes jegy alatt (újrabelépés,
    `PARDES_SOR_TARTVA`) nincs védve: a belső `Sor` FIGYELEM-sort ír; a lapgent futtató kézi hívás `--kizarolagos`.
    A `kizarolagos` mező nélküli (régi kódú) jegy kizárólagosnak számít (az óvatosabb irány). A régi kód csak az első jegyre
    vár, ezért óvatosabb az újnál: nála nem alakul ki holtpont (a sorrend szigorúan érkezési).
  * Halott jegy: ugyanazon a gépen és platformon a jegy pid-je már nem él, vagy él, de más folyamat (a pid újrahasznosult:
    az indulási idő eltér). A váró a halott jegyet törli, de **csak a jegy újraolvasása és a pid újbóli ellenőrzése után,
    közvetlenül a törlés előtt**; élő pid jegyét soha nem törli, más gépről/platformról (pl. WSL ↔ Windows) jött jegyet sem
    (azt csak jelzi), és más folyamatot soha nem állít le. A jegynév egyedi, és soha nem íródik újra, ezért a törölt fájl
    pontosan az, amelyet halottnak ítéltünk.
  * Ha a sor eleje a `PARDES_SOR_JELZES_PERC` (alap 90) percnél régebben fut, a váró egyszer FIGYELEM-sort ír (ki tartja, mióta);
    a jegyet nem törli.
  * Újrabelépés: a sorban állás a `PARDES_SOR_TARTVA` környezeti változót a gyerekfolyamatokra is ráteszi; a gyerek (pl. a teljes
    kapu által indított lapgen-futás) ilyenkor nem áll be újra (különben önmagára várna).
  * A GitHub-futás (`GITHUB_ACTIONS`) nem áll sorba.
  * Alacsony elsőbbség (`--hatul`, `Sor(..., hatul=True)`; diagnosztika, mérés): a jegy `.hatul` kiterjesztésű, és csak akkor indul, ha
    egyetlen rendes jegy sem vár a sorban (sem előtte, sem mögötte), van szabad hely (a rendes jegyek száma kisebb a helyeknél), és
    a hátsó jegyek közül ő az első. Induláskor `.jegy`-gé nevezi át magát (atomi `os.replace`, a név, így a helye is marad): onnan
    rendes futónak látszik, és aki közben beáll, mögötte vár; a futó hátsó munka nem áll le. Az átnevezés után újranéz: ha közben
    rendes jegy állt be, vagy valaki a helyek miatt várni kényszerülne, visszanevezi magát, és tovább vár. A régi
    (a `.hatul`-t nem ismerő) kód a várakozó hátsó jegyet nem látja, így nem várhat rá (nincs holtpont).
  * Rövid sáv (`--rovid`, `Sor(..., rovid=True)`; F217 generált nézetek, E2–E39): a rövid futás a gépenkénti `rovid_helyek`
    (a gép memóriája engedi-e: `PARDES_SOR_ROVID_HELYEK`, különben `gepsor.json` `{"rovid_helyek": N}`; alap 0 = a sáv zárva,
    a rövid futás rendes jegyként vár, a régi viselkedés) szerint külön `.rovid` sávon áll, és a hosszú, kizárólagos futás
    mellett is elindulhat. A rövid jegy csak a rövid jegyekre vár (FIFO a rövid helyek számáig), soha nem indít második
    kizárólagos futást, és a rendes/kizárólagos sorrendjét sem akadályozza: a `.rovid` kiterjesztést a rendes nézés nem látja.
  * Elavult jegy (a `futtat` jegye, `futtat: true`): ha ugyanarra a munkakönyvtárra (vagy ugyanarra az ágra: a jegy `ag` mezője,
    a beálláskor a munkafa ága) újabb élő `futtat` jegy kerül, a régebbi, még VÁRAKOZÓ jegy gazdája a következő újranézésnél
    kilép: törli a saját jegyét, a naplóba `elavult` eseményt ír (leírás: `elavult, kiváltotta: <új jegy>`), és a 3-as kilépési
    kóddal tér vissza (a parancsot nem futtatja). A FUTÓ jegyet a sor nem állítja le (más folyamatát nem állítjuk le), az
    újabb jegy beálláskor csak FIGYELEM-sort ír az elavult futó jegyről. Kapcsoló: `futtat --nem-valt` (a jegyen `nem_valt: true`:
    sem kiváltani, sem kiváltódni nem fog: a régi viselkedés). A nem `futtat` jegyek (kódból, `Sor`) érintetlenek.
  * Fej-kötés (DT-F296): a `futtat` és a kódból belépő `Sor` jegye is (a teljes kapu, a `lap_sor`, a lapgen-futtató ezen át megy)
    beálláskor rögzíti a munkakönyvtár `git rev-parse HEAD`-jét (`fej` mező; régi, `fej` nélküli
    jegy érvényes marad). Amíg a jegy VÁR (és az indulása előtti utolsó újranézésnél is), a gazdája minden újranézésnél összeveti a
    munkakönyvtár mai HEAD-jével; ha elmozdult, törli a saját jegyét, `elavult` eseményt ír a naplóba, egysoros üzenettel
    („ELAVULT FEJ: <régi> → <új>; add be újra a végleges fejen”) kilép, és a 4-es kilépési kóddal tér vissza (a parancsot nem
    futtatja): a kapu így nem fut elavult fejen. A FUTÓ jegyet a sor nem állítja le (más folyamatát nem állítjuk le); az
    `allapot` csak „[ELAVULT FEJ]” jelzést tesz a sorára (csak ugyanezen a gépen és platformon, ahol a munkakönyvtár olvasható).
    Ha a munkakönyvtár nem git-munkafa (vagy a HEAD nem olvasható), a jegy fej-kötés nélkül megy, figyelmeztetéssel. Kapcsoló:
    `futtat --fej-kotes-nelkul` (a `Sor`-nál és a `push_elott.py --fej-kotes-nelkul`-nál a `PARDES_SOR_FEJ_KOTES_NELKUL` környezeti
    változó). A `Sor(fej=…)` a hívó által már olvasott fejet köti (a `push_elott.py` a sorba állás előtt olvasott fejét), így a
    sorba állás előtti elmozdulás is kiesik. A kötés csak a VÁRAKOZÁSRA szól: a sorra került (futó) folyamatot semmi nem szakítja meg. Kötetlen hívók (`fej_kotes=False`): a
    `push_elott.py` belső `lap_sor`-ja (a futás közbeni commitot a zöld jegyzés előtti fej-őr fogja: nem jegyez zöldet, egy sort
    ír) és a `general.py` lapgenerálása (a lapot a munkafa tartalma adja, nem a HEAD); kötött hívók: `futtat`, a `push_elott.py`
    teljes kapuja, a `lapgen/tesztek/futtat.py`. Szándékos: ha egy futó folyamat ugyanabban a munkafában checkoutol (a HEAD mozdul),
    az ott várakozó jegy is kilép; a futót ez nem érinti, a munkafák külön HEAD-jét viszont nem keveri.
  * Várakozási napló (F252): a sor minden belépést, indulást és véget egy sorként ír a `gepsor_naplo.tsv`-be (a sorkönyvtár
    mellett: `~/.pardes/gepsor_naplo.tsv`): ts, esemény (belep/indul/vege), jegy, mód (rendes/hatul/rovid), pid, worktree, leírás,
    várt mp, futott mp (`elavult` esemény a kiváltott jegyé). A naplóírás hibája csendes (a sort nem állítja meg). A régi kódú példányok nem naplóznak.
  * Holtpont-védelem: a helyi ellenőrzés-zár alatt futó folyamat (`PARDES_ZAR_TARTVA`, a `HelyiZar` állítja) nem áll sorba, csak jelzi.
    Különben az E28 (a zár alatt lapot generál) a sorra várna, a sor eleje pedig (pl. egy teljes kapu) a zárra.
A helyi ellenőrzés-zár (`ellenorzes.zar`, `eszkozok/ellenorzes/futtat.py` `HelyiZar`) mellette marad: az az E2–E39-et és az olvasó
tesztjeit védi; a sor a nehéz futások sorrendjét adja. A sor mindig kívül van (sor → zár), így a kettő nem akad össze.
A szabály: MUNKAMENET.md „Menet-ellenőrzés”, 5. pont.
"""

import argparse
import json
import os
import socket
import subprocess
import sys
import time
import uuid

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

KONYVTAR_VALTOZO = 'PARDES_ZAR_KONYVTAR'   # közös a helyi ellenőrzés-zárral (`futtat.py` `ZAR_KONYVTAR_VALTOZO`)
TARTVA_VALTOZO = 'PARDES_SOR_TARTVA'
ZAR_TARTVA_VALTOZO = 'PARDES_ZAR_TARTVA'   # a helyi ellenőrzés-zár tartója állítja (`futtat.py` `HelyiZar`)
JELZES_VALTOZO = 'PARDES_SOR_JELZES_PERC'
HELYEK_VALTOZO = 'PARDES_SOR_HELYEK'
BEALLITAS_NEV = 'gepsor.json'
SOR_NEV = 'gepsor'
JEGY_UTOTAG = '.jegy'
HATUL_UTOTAG = '.hatul'
ROVID_UTOTAG = '.rovid'
NAPLO_NEV = 'gepsor_naplo.tsv'
NAPLO_FEJ = ['ts', 'esemeny', 'jegy', 'mod', 'pid', 'worktree', 'leiras', 'vart_mp', 'futott_mp']
ALAP_JELZES_PERC = 90
ROVID_HELYEK_VALTOZO = 'PARDES_SOR_ROVID_HELYEK'
ELAVULT_KOD = 3   # a `futtat` kilépési kódja, ha a várakozó jegyet újabb jegy kiváltotta
FEJ_KOTES_NELKUL_VALTOZO = 'PARDES_SOR_FEJ_KOTES_NELKUL'
ELAVULT_FEJ_KOD = 4   # a `futtat` kilépési kódja, ha a munkakönyvtár HEAD-je a várakozás alatt elmozdult (DT-F296)
VARAKOZAS_MP = 2.0


def sor_konyvtar():
    alap = os.environ.get(KONYVTAR_VALTOZO) or os.path.join(os.path.expanduser('~'), '.pardes')
    return os.path.join(alap, SOR_NEV)


def helyek_szama(konyvtar=None):
    """Hány futás mehet egyszerre ezen a gépen (F254): `PARDES_SOR_HELYEK`, különben a sorkönyvtár melletti `gepsor.json`
    `{"helyek": N}`; hiányzó vagy hibás beállítás: 1."""
    nyers = os.environ.get(HELYEK_VALTOZO)
    if not (nyers or '').strip():
        ut = os.path.join(os.path.dirname(os.path.abspath(konyvtar or sor_konyvtar())), BEALLITAS_NEV)
        try:
            with open(ut, encoding='utf-8') as f:
                nyers = json.load(f).get('helyek')
        except (OSError, ValueError, AttributeError):
            return 1
    try:
        return max(1, int(nyers))
    except (TypeError, ValueError):
        return 1


def rovid_helyek_szama(konyvtar=None):
    """Hány rövid futás mehet egyszerre ezen a gépen (F217, E2–E39): `PARDES_SOR_ROVID_HELYEK`, különben a sorkönyvtár
    melletti `gepsor.json` `{"rovid_helyek": N}`; hiányzó vagy hibás beállítás: 0 (a rövid sáv zárva: a rövid futás
    rendes jegyként vár, a régi viselkedés)."""
    ertek = os.environ.get(ROVID_HELYEK_VALTOZO)
    if ertek is None or not ertek.strip():
        ut = os.path.join(os.path.dirname(os.path.abspath(konyvtar or sor_konyvtar())), BEALLITAS_NEV)
        try:
            with open(ut, encoding='utf-8') as f:
                ertek = json.load(f).get('rovid_helyek')
        except (OSError, ValueError, AttributeError):
            return 0
    try:
        return max(0, int(ertek))
    except (TypeError, ValueError):
        return 0


def naplo_utvonal(konyvtar=None):
    """A várakozási napló a sorkönyvtár mellett (nem benne: a sor csak a jegyfájlokat látja)."""
    return os.path.join(os.path.dirname(os.path.abspath(konyvtar or sor_konyvtar())), NAPLO_NEV)


def _naplo_mezo(x):
    return str('' if x is None else x).replace('\t', ' ').replace('\r', ' ').replace('\n', ' ')


def naplo_ir(konyvtar, esemeny, jegy, mod, leiras, vart=None, futott=None):
    """Egy sor a várakozási naplóba (TSV, `'\\t'.join`); hibánál csendes."""
    ut = naplo_utvonal(konyvtar)
    sor = [time.strftime('%Y-%m-%dT%H:%M:%S'), esemeny, jegy, mod, os.getpid(), os.getcwd(), leiras,
           '' if vart is None else '%.0f' % vart, '' if futott is None else '%.0f' % futott]
    try:
        os.makedirs(os.path.dirname(ut), exist_ok=True)
        uj = not os.path.exists(ut)
        with open(ut, 'a', encoding='utf-8', newline='\n') as f:
            if uj:
                f.write('\t'.join(NAPLO_FEJ) + '\n')
            f.write('\t'.join(_naplo_mezo(x) for x in sor) + '\n')
    except OSError:
        pass


def naplo_olvas(ut):
    """A napló sorai dict-ként (a fejléc szerint); hiányzó fájl: []."""
    try:
        with open(ut, encoding='utf-8') as f:
            sorok = f.read().split('\n')
    except OSError:
        return []
    if not sorok or sorok[0].split('\t') != NAPLO_FEJ:
        return []
    # a két egyidejű első írótól származó második fejléc nem adatsor
    return [dict(zip(NAPLO_FEJ, m)) for m in (s.split('\t') for s in sorok[1:] if s.strip())
            if len(m) == len(NAPLO_FEJ) and m != NAPLO_FEJ]


def naplo_osszesit(sorok):
    """Jegyenként: {jegy: {mod, worktree, leiras, belep, indul, vege, vart_mp, futott_mp}} (a `vege` sor számai az irányadók;
    vég nélküli jegy: megszakadt vagy még fut)."""
    ki = {}
    for s in sorok:
        j = ki.setdefault(s['jegy'], {'mod': s['mod'], 'worktree': s['worktree'], 'leiras': s['leiras'], 'belep': None,
                                       'indul': None, 'vege': None, 'vart_mp': None, 'futott_mp': None})
        if s['esemeny'] in ('belep', 'indul', 'vege', 'elavult'):
            j[s['esemeny']] = s['ts']
        for k in ('vart_mp', 'futott_mp'):
            if s.get(k):
                try:
                    j[k] = float(s[k])
                except ValueError:
                    pass
    return ki


def platform_jel():
    return 'nt' if os.name == 'nt' else 'posix'


# ---------------------------------------------------------------------------
# folyamat-azonosság: él-e a pid, és ugyanaz a folyamat-e (indulási idő)
# ---------------------------------------------------------------------------

def _win_folyamat(pid):
    """(él-e, indulási idő vagy None). Windowson az os.kill(pid, 0) nem használható (leállítaná). Ha a folyamat létezik, de
    nem nyitható meg (jogosultság), élőnek számít: a kétes esetben nem törlünk."""
    import ctypes
    from ctypes import wintypes
    kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel32.OpenProcess.restype = wintypes.HANDLE
    kernel32.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
    h = kernel32.OpenProcess(0x1000, False, pid)   # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        hiba = ctypes.get_last_error()
        return (hiba == 5), None   # ERROR_ACCESS_DENIED: létezik; 87 (ERROR_INVALID_PARAMETER): nincs ilyen pid
    try:
        kod = wintypes.DWORD()
        if kernel32.GetExitCodeProcess(h, ctypes.byref(kod)) and kod.value != 259:   # 259: STILL_ACTIVE
            return False, None
        letre, kilep, kern, felh = (wintypes.FILETIME() for _ in range(4))
        if kernel32.GetProcessTimes(h, ctypes.byref(letre), ctypes.byref(kilep), ctypes.byref(kern), ctypes.byref(felh)):
            return True, (letre.dwHighDateTime << 32) | letre.dwLowDateTime
        return True, None
    finally:
        kernel32.CloseHandle(h)


def _posix_folyamat(pid):
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False, None
    except PermissionError:
        pass
    except OSError:
        return False, None
    try:
        with open('/proc/%d/stat' % pid, encoding='utf-8', errors='replace') as f:
            mezok = f.read().rsplit(')', 1)[1].split()
        return True, int(mezok[19])   # a 22. mező (starttime); a `)` utáni rész a 3. mezővel kezdődik
    except (OSError, IndexError, ValueError):
        return True, None


def folyamat(pid):
    """(él-e, indulási idő vagy None) ezen a gépen."""
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return False, None
    if pid <= 0:
        return False, None
    return _win_folyamat(pid) if os.name == 'nt' else _posix_folyamat(pid)


def jegy_el(adat, folyamat_fn=folyamat, gep=None, plat=None):
    """(él-e, ok). Más gépről vagy platformról jött jegy élőnek számít (nem ítélhető meg, nem törölhető)."""
    gep = socket.gethostname() if gep is None else gep
    plat = platform_jel() if plat is None else plat
    if not isinstance(adat, dict):
        return True, 'olvashatatlan jegy (nem törölhető)'
    if adat.get('gep') != gep or adat.get('platform') != plat:
        return True, 'más gép/platform jegye (%s/%s): nem ítélhető meg' % (adat.get('gep'), adat.get('platform'))
    el, indulas = folyamat_fn(adat.get('pid'))
    if not el:
        return False, 'a pid %s már nem él' % adat.get('pid')
    if indulas is not None and adat.get('indulas') is not None and indulas != adat.get('indulas'):
        return False, 'a pid %s él, de más folyamat (a pid újrahasznosult)' % adat.get('pid')
    return True, ''


# ---------------------------------------------------------------------------
# a sor
# ---------------------------------------------------------------------------

def jegyek(konyvtar, utotag=JEGY_UTOTAG):
    """A sor jegyfájljai érkezési sorrendben (fájlnevek); alapból a rendes (és a már futó hátsó) jegyek."""
    try:
        return sorted(n for n in os.listdir(konyvtar) if n.endswith(utotag) and not n.startswith('.'))
    except FileNotFoundError:
        return []


def _tozs(nev):
    return nev.rsplit('.', 1)[0]


def jegy_olvas(konyvtar, nev):
    """A jegy tartalma (dict), 'nincs' (közben törlődött), vagy None (olvashatatlan)."""
    try:
        with open(os.path.join(konyvtar, nev), encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return 'nincs'
    except (OSError, ValueError):
        return None


def halott_torol(konyvtar, nev, folyamat_fn=folyamat, gep=None, plat=None, kiir=None):
    """A halott jegy törlése. Közvetlenül a törlés előtt újraolvassa a jegyet, és újra ellenőrzi a pid-et; élő pid jegyét
    soha nem törli. Visszaad: True, ha törölte (vagy közben eltűnt)."""
    adat = jegy_olvas(konyvtar, nev)
    if adat == 'nincs':
        return True
    el, ok = jegy_el(adat, folyamat_fn, gep, plat)
    if el:
        return False
    try:
        os.remove(os.path.join(konyvtar, nev))
    except FileNotFoundError:
        return True
    except OSError:
        return False
    if kiir:
        kiir('[sor] halott jegy törölve (%s): %s -- %s' % (ok, adat.get('leiras', '?'), nev))
    return True


def allapot(konyvtar=None, folyamat_fn=folyamat):
    """A sor állapota: [(jegynév, adat, él-e, ok)], sávonként (rendes, hátsó, rövid) érkezési sorrendben. Nem töröl."""
    konyvtar = konyvtar or sor_konyvtar()
    ki = []
    for n in jegyek(konyvtar) + jegyek(konyvtar, HATUL_UTOTAG) + jegyek(konyvtar, ROVID_UTOTAG):
        adat = jegy_olvas(konyvtar, n)
        if adat == 'nincs':
            continue
        el, ok = jegy_el(adat, folyamat_fn)
        ki.append((n, adat, el, ok))
    return ki


def _jegy_leiras(adat):
    if not isinstance(adat, dict):
        return '(olvashatatlan jegy)'
    return 'pid %s, %s, %s óta: %s%s' % (adat.get('pid'), adat.get('munkakonyvtar', '?'), adat.get('kezdet', '?'),
                                         adat.get('leiras', '?'), ' [kizárólagos]' if adat.get('kizarolagos') else '')


class Elavult(Exception):
    """A várakozó jegyet újabb `futtat` jegy kiváltotta; az üzenet a naplóba kerülő szöveg."""


def _git_ag(konyvtar=None):
    """A munkakönyvtár git-ága, vagy '' (hiba esetén is; a sor nem függ tőle)."""
    try:
        r = subprocess.run(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], cwd=konyvtar, capture_output=True, text=True,
                           timeout=10)
        ag = r.stdout.strip() if r.returncode == 0 else ''
        return '' if ag == 'HEAD' else ag
    except (OSError, subprocess.SubprocessError):
        return ''


class ElavultFej(Elavult):
    """A várakozó jegy rögzített fejéhez képest a munkakönyvtár HEAD-je elmozdult."""


def _git_fej(konyvtar=None):
    """A munkakönyvtár `git rev-parse HEAD`-je, vagy '' (nem git-munkafa, git-hiba; a sor nem függ tőle)."""
    try:
        r = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=konyvtar, capture_output=True, text=True, timeout=10)
        return r.stdout.strip() if r.returncode == 0 else ''
    except (OSError, subprocess.SubprocessError):
        return ''


def _fej_elavult(adat, fej_fn=None):
    """(régi, új), ha a jegy rögzített fejétől a munkakönyvtár mai HEAD-je eltér; különben None (nincs rögzített fej, a
    munkakönyvtár nem olvasható: nem ítélünk)."""
    if not isinstance(adat, dict) or not adat.get('fej') or not adat.get('munkakonyvtar'):
        return None
    mk = adat['munkakonyvtar']
    if not os.path.isdir(mk):
        return None
    uj = (fej_fn or _git_fej)(mk)
    if uj and uj != adat['fej']:
        return adat['fej'], uj
    return None


def _azonos_cel(a, b):
    """Két jegy ugyanarra a munkakönyvtárra vagy ugyanarra az ágra szól-e."""
    if not isinstance(a, dict) or not isinstance(b, dict):
        return False
    ma, mb = a.get('munkakonyvtar'), b.get('munkakonyvtar')
    if ma and mb and _sajat_ut(ma) == _sajat_ut(mb):
        return True
    return bool(a.get('ag')) and a.get('ag') == b.get('ag')


def _kizarolagos(adat):
    """Kizárólagos-e a jegy; a `kizarolagos` mező nélküli (régi kódú) és az olvashatatlan jegy az."""
    return True if not isinstance(adat, dict) else bool(adat.get('kizarolagos', True))


def akadalyok(elotte, helyek, kizarolagos):
    """Akik miatt a sor `[(név, adat)]` listájában az `elotte` állók mögött álló jegy vár: az előtte állók, ha nincs szabad hely;
    kizárólagosnál a kizárólagosak is; különben []. (A sor elején álló jegynek mindig [].)"""
    if len(elotte) >= helyek:
        return list(elotte)
    if kizarolagos:
        return [x for x in elotte if _kizarolagos(x[1])]
    return []


def varakozok(sor, helyek):
    """A rendes jegyek `[(név, adat)]` listájából (érkezési sorrendben) azok nevei, amelyek a szabályok szerint várnak. A régi kódú
    jegy (nincs `kizarolagos` mezője) csak az első helyről indul, ezért a második helytől várónak számít."""
    ki = set()
    for i, (n, adat) in enumerate(sor):
        if not isinstance(adat, dict) or 'kizarolagos' not in adat:
            if i > 0:
                ki.add(n)
        elif akadalyok(sor[:i], helyek, adat['kizarolagos'] is True):
            ki.add(n)
    return ki


def rovid_varakozok(sor, rovid_helyek):
    """Az élő rövid jegyek `[(név, adat)]` listájából (érkezési sorrendben) a várók nevei: a rövid sáv FIFO a rövid helyek
    számáig (`Sor.elottem`). A jegy a beálláskori saját helyszámával dönt (a jegy `rovid_helyek` mezője), így a hívó más
    beállítása nem minősít futót várónak; a mező nélküli jegynél a hívóé, és legalább az első futónak számít."""
    ki = set()
    for i, (n, adat) in enumerate(sor):
        h = adat.get('rovid_helyek') if isinstance(adat, dict) else None
        if not isinstance(h, int) or isinstance(h, bool):
            h = rovid_helyek
        if i >= max(1, h):
            ki.add(n)
    return ki


def _rovid_elok(sor):
    return [(n, adat) for n, adat, el, _ok in sor if n.endswith(ROVID_UTOTAG) and el]


class Sor(object):
    """Context manager: beáll a gép közös sorába, és akkor tér vissza, ha neki szabad helye van (helyek száma, kizárólagosság). Kilépéskor törli a saját jegyét.
    `konyvtar`, `kiir`, `alvas`, `folyamat_fn`, `varakozas` a tesztekhez cserélhető."""

    def __init__(self, leiras, konyvtar=None, kiir=None, alvas=None, folyamat_fn=folyamat, varakozas=VARAKOZAS_MP, hatul=False,
                 kizarolagos=False, helyek=None, futtat=False, nem_valt=False, ag=None, fej_kotes=None, fej_fn=None, fej=None,
                 rovid=False):
        self.leiras = leiras
        self.fej_kotes = (not os.environ.get(FEJ_KOTES_NELKUL_VALTOZO)) if fej_kotes is None else bool(fej_kotes)
        self._fej_elore = fej
        self.fej_fn = fej_fn or _git_fej
        self.futtat = bool(futtat)
        self.nem_valt = bool(nem_valt)
        self.ag = ag
        self.rovid = bool(rovid)
        self.konyvtar = konyvtar or sor_konyvtar()
        self.helyek = max(1, int(helyek)) if helyek is not None else helyek_szama(self.konyvtar)
        self.rovid_helyek = rovid_helyek_szama(self.konyvtar)
        if self.rovid and (self.rovid_helyek <= 0 or kizarolagos or hatul):
            # a rövid sáv zárva (nincs rövid hely), vagy a futás kizárólagos / hátsó: a rövid kérés elesik, a jegy a
            # rendes (kizárólagos, hátsó) szabály szerint vár -- a lapgen-osztályú futás soha nem kerülhet a rövid sávba
            self.rovid = False
        self.hatul = bool(hatul)
        self.kizarolagos = bool(kizarolagos)
        self.kiir = kiir or (lambda s: print(s, file=sys.stderr, flush=True))
        self.alvas = alvas or time.sleep
        self.folyamat_fn = folyamat_fn
        self.varakozas = varakozas
        self.aktiv = not os.environ.get('GITHUB_ACTIONS') and not os.environ.get(TARTVA_VALTOZO)
        if self.kizarolagos and os.environ.get(TARTVA_VALTOZO) and not os.environ.get('GITHUB_ACTIONS'):
            # újrabelépés: a külső jegy dönti el, kizárólagos-e; ha nem az, a belső kizárólagos futás nincs védve (F254)
            kulso = jegy_olvas(self.konyvtar, os.environ[TARTVA_VALTOZO])
            if isinstance(kulso, dict) and kulso.get('kizarolagos') is False and not os.environ[TARTVA_VALTOZO].endswith(ROVID_UTOTAG):
                self.kiir('[sor] FIGYELEM: kizárólagos futás rendes jegy alatt (újrabelépés): a külső jegy nem kizárólagos, így a '
                          'gépen más lapgen-osztályú futás is mehet; indítsd `gepsor.py futtat --kizarolagos`-szal: %s' % leiras)
        kulso_nev = os.environ.get(TARTVA_VALTOZO) or ''
        if self.kizarolagos and kulso_nev.endswith(ROVID_UTOTAG) and not os.environ.get('GITHUB_ACTIONS'):
            # rövid jegy alatti kizárólagos futás: a rövid jegy nem véd (a kizárólagos futás mellett is mehet), ezért a belső
            # futás maga áll sorba kizárólagosként (holtpont nincs: a rövid jegyet a rendes nézés nem látja)
            self.aktiv = True
        if self.aktiv and os.environ.get(ZAR_TARTVA_VALTOZO):
            self.aktiv = False
            self.kiir('[sor] nem áll sorba: a helyi ellenőrzés-zár alatt fut (holtpont-védelem): %s' % leiras)
        self.jegy = None
        self.fej = ''
        self.vart = 0.0
        self._regi_tartva = None
        self._indult = None
        self._naplo_jegy = None

    @property
    def mod(self):
        return 'rovid' if self.rovid else ('hatul' if self.hatul else 'rendes')

    def beall(self):
        """A saját jegy kiírása (atomi átnevezéssel). Visszaad: a jegy neve."""
        os.makedirs(self.konyvtar, exist_ok=True)
        pid = os.getpid()
        _, indulas = self.folyamat_fn(pid)
        if self.ag is None:
            self.ag = _git_ag() if self.futtat else ''
        self.fej = ''
        if self.fej_kotes:
            self.fej = self._fej_elore or self.fej_fn(os.getcwd())
            if not self.fej:
                self.kiir('[sor] FIGYELEM: a munkakönyvtár HEAD-je nem olvasható (nem git-munkafa?): a jegy fej-kötés nélkül megy: %s'
                          % self.leiras)
        utotag = ROVID_UTOTAG if self.rovid else (HATUL_UTOTAG if self.hatul else JEGY_UTOTAG)
        nev = '%020d_%d_%s%s' % (time.time_ns(), pid, uuid.uuid4().hex[:12], utotag)
        tmp = os.path.join(self.konyvtar, '.%s.tmp' % uuid.uuid4().hex)
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump({'pid': pid, 'indulas': indulas, 'gep': socket.gethostname(), 'platform': platform_jel(),
                       'leiras': self.leiras, 'munkakonyvtar': os.getcwd(), 'ts': time.time(), 'hatul': self.hatul, 'rovid': self.rovid,
                       'rovid_helyek': self.rovid_helyek,
                       'kizarolagos': self.kizarolagos, 'helyek': self.helyek,
                       'futtat': self.futtat, 'nem_valt': self.nem_valt, 'ag': self.ag, 'fej': self.fej,
                       'kezdet': time.strftime('%Y-%m-%d %H:%M:%S')}, f, ensure_ascii=False)
        os.replace(tmp, os.path.join(self.konyvtar, nev))
        self.jegy = nev
        return nev

    def _elo(self, nevek):
        """A nevek közül az élők (a halottakat közben törli): [(név, adat)]."""
        ki = []
        for n in nevek:
            if halott_torol(self.konyvtar, n, self.folyamat_fn, kiir=self.kiir):
                continue
            adat = jegy_olvas(self.konyvtar, n)
            if adat == 'nincs':
                continue
            ki.append((n, adat))
        return ki

    def elottem(self):
        """Akik miatt várnom kell (a halottakat közben törli). Visszaad: [(név, adat)]; üres: indulhatok. Rendes jegynél az előttem
        álló `.jegy`-ek közül azok, amelyek miatt nincs hely, vagy (kizárólagosnál) kizárólagosak (a várakozó hátsó jegy nem számít).
        Hátsó jegynél: minden rendes jegy, ha nincs szabad hely, valamelyik rendes jegy vár, vagy (kizárólagosnál) van kizárólagos
        jegy; és az előttem álló hátsó jegyek."""
        sajat = _tozs(self.jegy)
        if self.hatul:
            return self._hatul_akadaly(sajat)
        if self.rovid:
            rovid_elotte = []
            for n in jegyek(self.konyvtar, ROVID_UTOTAG):
                if _tozs(n) >= sajat:
                    break
                if halott_torol(self.konyvtar, n, self.folyamat_fn, kiir=self.kiir):
                    continue
                adat = jegy_olvas(self.konyvtar, n)
                if adat == 'nincs':
                    continue
                rovid_elotte.append((n, adat))
            return [x for x in rovid_elotte] if len(rovid_elotte) >= self.rovid_helyek else []
        elotte = []
        for n in jegyek(self.konyvtar):
            if n == self.jegy:
                break
            if halott_torol(self.konyvtar, n, self.folyamat_fn, kiir=self.kiir):
                continue
            adat = jegy_olvas(self.konyvtar, n)
            if adat == 'nincs':
                continue
            elotte.append((n, adat))
        return akadalyok(elotte, self.helyek, self.kizarolagos)

    def _valtja(self):
        """Az engem kiváltó újabb jegy neve, vagy None. Csak a `futtat` jegy, `--nem-valt` nélkül, és csak élő, újabb, ugyanarra a
        célra (munkakönyvtár / ág) szóló, szintén kiváltó `futtat` jegy."""
        if not self.futtat or self.nem_valt or not self.jegy:
            return None
        sajat = jegy_olvas(self.konyvtar, self.jegy)
        sajat_ido = _tozs(self.jegy)
        for utotag in (JEGY_UTOTAG, HATUL_UTOTAG, ROVID_UTOTAG):
            for n in jegyek(self.konyvtar, utotag):
                if _tozs(n) <= sajat_ido:
                    continue
                adat = jegy_olvas(self.konyvtar, n)
                if (isinstance(adat, dict) and adat.get('futtat') and not adat.get('nem_valt') and _azonos_cel(sajat, adat)
                        and jegy_el(adat, self.folyamat_fn)[0]):
                    return _tozs(n)
        return None

    def _elavult_futok_jelzese(self):
        """Beálláskor: az ugyanarra a célra szóló, régebbi, FUTÓ `futtat` jegyekről FIGYELEM-sor (leállítás nincs)."""
        if not self.futtat or self.nem_valt:
            return
        sajat = jegy_olvas(self.konyvtar, self.jegy)
        sor = allapot(self.konyvtar, self.folyamat_fn)
        rendes = [(n, adat) for n, adat, _el, _ok in sor if n.endswith(JEGY_UTOTAG)]
        rovidek = _rovid_elok(sor)
        vannak = varakozok(rendes, self.helyek) | rovid_varakozok(rovidek, self.rovid_helyek)
        for n, adat in rendes + rovidek:
            if (n != self.jegy and _tozs(n) < _tozs(self.jegy) and n not in vannak and isinstance(adat, dict)
                    and adat.get('futtat') and not adat.get('nem_valt') and _azonos_cel(sajat, adat)
                    and jegy_el(adat, self.folyamat_fn)[0]):
                self.kiir('[sor] FIGYELEM: elavult FUTÓ jegy ugyanarra a célra (a sor nem állítja le, a gazdája dönt): %s'
                          % _jegy_leiras(adat))

    def _hatul_akadaly(self, sajat):
        rendes = self._elo(jegyek(self.konyvtar))
        korabbi_hatso = self._elo([n for n in jegyek(self.konyvtar, HATUL_UTOTAG) if _tozs(n) < sajat])
        if korabbi_hatso:
            return rendes + korabbi_hatso
        # ugyanaz a feltétel, mint a `_hatul_indul` újranézésénél: a rendes jegyek a saját (átnevezett) jegyemmel kiegészítve
        mind = sorted(rendes + [(sajat + JEGY_UTOTAG, {'kizarolagos': self.kizarolagos})])
        if len(mind) > self.helyek or varakozok(mind, self.helyek):
            return rendes
        return []

    def __enter__(self):
        if not self.aktiv:
            return self
        self.beall()
        self._naplo_jegy = self.jegy.rsplit('.', 1)[0]
        naplo_ir(self.konyvtar, 'belep', self._naplo_jegy, self.mod, self.leiras)
        self._elavult_futok_jelzese()
        jelzes_perc = float(os.environ.get(JELZES_VALTOZO, ALAP_JELZES_PERC) or ALAP_JELZES_PERC)
        utolso = None
        jelzett_regi = set()
        while True:
            if self.fej:
                regi_uj = _fej_elavult({'fej': self.fej, 'munkakonyvtar': os.getcwd()}, self.fej_fn)
                if regi_uj:
                    self._elavult_fej_kilep(*regi_uj)
            elotte = self.elottem()
            if elotte:
                uj = self._valtja()
                if uj:
                    self._elavult_kilep(uj)
            if not elotte and self.hatul:
                elotte = self._hatul_indul()
            if not elotte:
                break
            if self.jegy not in jegyek(self.konyvtar, ROVID_UTOTAG if self.jegy.endswith(ROVID_UTOTAG)
                                       else (HATUL_UTOTAG if self.jegy.endswith(HATUL_UTOTAG) else JEGY_UTOTAG)):
                raise RuntimeError('a saját jegy eltűnt a sorból: %s' % os.path.join(self.konyvtar, self.jegy))
            hely = len(elotte) + 1
            if hely != utolso:
                self.kiir('[sor] vár%s: %d. a gép sorában (%s); fut: %s' % (' (hátul: csak ha senki nem vár)' if self.hatul else '', hely,
                                                                           self.leiras, _jegy_leiras(elotte[0][1])))
                utolso = hely
            eleje_nev, eleje = elotte[0]
            if isinstance(eleje, dict) and eleje_nev not in jelzett_regi:
                kor = (time.time() - float(eleje.get('ts', time.time()))) / 60.0
                if kor > jelzes_perc:
                    self.kiir('[sor] FIGYELEM: a sor eleje %.0f perce fut, a folyamata él (%s); a sor nem törli, és nem állítja '
                              'le: ha elakadt, a gazdája állítja le.' % (kor, _jegy_leiras(eleje)))
                    jelzett_regi.add(eleje_nev)
            self.alvas(self.varakozas)
            self.vart += self.varakozas
        if utolso is not None:
            self.kiir('[sor] sorra került %.0f mp várakozás után: %s' % (self.vart, self.leiras))
        self._regi_tartva = os.environ.get(TARTVA_VALTOZO)
        os.environ[TARTVA_VALTOZO] = self.jegy
        self._indult = time.time()
        naplo_ir(self.konyvtar, 'indul', self._naplo_jegy, self.mod, self.leiras, vart=self.vart)
        return self

    def _elavult_kilep(self, uj):
        """A várakozó jegy kiváltva: a saját jegy törlése, napló, kivétel (a `futtat` ELAVULT_KOD-dal lép ki)."""
        uzenet = 'elavult, kiváltotta: %s' % uj
        try:
            os.remove(os.path.join(self.konyvtar, self.jegy))
        except OSError:
            pass
        naplo_ir(self.konyvtar, 'elavult', self._naplo_jegy, self.mod, uzenet, vart=self.vart)
        self.kiir('[sor] %s: %s' % (uzenet, self.leiras))
        self.jegy = None
        raise Elavult(uzenet)

    def _elavult_fej_kilep(self, regi, uj):
        """A munkakönyvtár HEAD-je elmozdult: a saját jegy törlése, napló, kivétel (a `futtat` ELAVULT_FEJ_KOD-dal lép ki)."""
        uzenet = 'ELAVULT FEJ: %s → %s; add be újra a végleges fejen' % (regi[:9], uj[:9])
        try:
            os.remove(os.path.join(self.konyvtar, self.jegy))
        except OSError:
            pass
        naplo_ir(self.konyvtar, 'elavult', self._naplo_jegy, self.mod, uzenet, vart=self.vart)
        self.kiir('[sor] %s: %s' % (uzenet, self.leiras))
        self.jegy = None
        raise ElavultFej(uzenet)

    def _hatul_indul(self):
        """A hátsó jegy indulása: `.jegy`-gé nevezi át magát (a helye marad), majd újranéz. Ha közben rendes jegy állt be, és emiatt a
        helyek száma nem elég, vagy valaki várni kényszerülne (köztük én, kizárólagosság miatt), visszanevezi magát, és a többiek
        listáját adja vissza; különben [] (indulhat)."""
        uj = _tozs(self.jegy) + JEGY_UTOTAG
        os.replace(os.path.join(self.konyvtar, self.jegy), os.path.join(self.konyvtar, uj))
        self.jegy = uj
        mind = self._elo(jegyek(self.konyvtar))
        masok = [(n, adat) for n, adat in mind if n != uj]
        if len(mind) <= self.helyek and not varakozok(mind, self.helyek):
            return []
        vissza = _tozs(uj) + HATUL_UTOTAG
        os.replace(os.path.join(self.konyvtar, uj), os.path.join(self.konyvtar, vissza))
        self.jegy = vissza
        return masok

    def __exit__(self, *exc):
        if not self.aktiv or not self.jegy:
            return False
        if self._regi_tartva is None:
            os.environ.pop(TARTVA_VALTOZO, None)
        else:
            os.environ[TARTVA_VALTOZO] = self._regi_tartva
        try:
            os.remove(os.path.join(self.konyvtar, self.jegy))
        except OSError:
            pass
        self.jegy = None
        naplo_ir(self.konyvtar, 'vege', self._naplo_jegy, self.mod, self.leiras, vart=self.vart,
                 futott=(time.time() - self._indult) if self._indult else None)
        return False


def _megol(pid, plat=None):
    """A folyamat (és gyerekei) leállítása; True, ha a parancs lefutott. A hívó előbb a pid azonosságát ellenőrzi."""
    try:
        if os.name == 'nt':
            return subprocess.call(['taskkill', '/PID', str(int(pid)), '/T', '/F'], stdout=subprocess.DEVNULL,
                                   stderr=subprocess.DEVNULL) == 0
        import signal
        try:
            subprocess.call(['pkill', '-TERM', '-P', str(int(pid))], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)  # a gyerekei
            pgid = os.getpgid(int(pid))
            if pgid == int(pid) and pgid != os.getpgid(0):
                os.killpg(pgid, signal.SIGTERM)   # a saját csoportjának vezetője: a gyerekei is leállnak
                return True
        except OSError:
            pass
        os.kill(int(pid), signal.SIGTERM)
        return True
    except (OSError, ValueError):
        return False


def _sajat_ut(ut):
    return os.path.normcase(os.path.realpath(ut or ''))


def _a_munkakonyvtare(adat, gyoker):
    """A jegy munkakönyvtára a megadott repógyökér vagy annak alkönyvtára-e. Ha a gyökér alatt egy másik git-munkakönyvtár
    (worktree: `.git` fájl vagy könyvtár) áll, az idegen: a VPS-en a worktree-k a fő klón alatt vannak."""
    if not isinstance(adat, dict) or not adat.get('munkakonyvtar'):
        return False
    mk = _sajat_ut(adat['munkakonyvtar'])
    gy = _sajat_ut(gyoker)
    if mk == gy:
        return True
    if not mk.startswith(gy + os.sep):
        return False
    akt = mk
    while akt != gy and akt != os.path.dirname(akt):
        if os.path.exists(os.path.join(akt, '.git')):
            return False
        akt = os.path.dirname(akt)
    return True


def _most_varakozok(konyvtar, folyamat_fn):
    """A rendes és a rövid jegyek közül most várók nevei (újraolvasva)."""
    sor = allapot(konyvtar, folyamat_fn)
    rendes = [(n, adat) for n, adat, _el, _ok in sor if n.endswith(JEGY_UTOTAG)]
    return varakozok(rendes, helyek_szama(konyvtar)) | rovid_varakozok(_rovid_elok(sor), rovid_helyek_szama(konyvtar))


def leszed(konyvtar=None, gyoker=None, futo=False, szaraz=False, folyamat_fn=folyamat, megol=_megol, kiir=print):
    """A hívó session saját munkakönyvtárának jegyeit leveszi a sorról (átadás előtt: az elavuló futás ne foglalja a gépet).
    A várakozó jegyet törli (a váró folyamat a következő újranézésnél hibával kilép: „a saját jegy eltűnt a sorból”); a futót
    csak `futo=True`-val állítja le, és csak ha a pid él, és az indulási ideje a jegyé (újrahasznosult pid-hez nem nyúl). Más
    munkakönyvtár, más gép vagy platform jegyét, a saját folyamat jegyét és az olvashatatlan jegyet soha nem érinti
    (CLAUDE.md Munkamód 7.). Visszaad: [(jegynév, eredmény)], ahol az eredmény: levéve / leállítva / halott: törölve /
    kihagyva: <ok>."""
    konyvtar = konyvtar or sor_konyvtar()
    gyoker = gyoker or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sor = allapot(konyvtar, folyamat_fn)
    rendes = [(n, adat) for n, adat, _el, _ok in sor if n.endswith(JEGY_UTOTAG)]
    vannak = varakozok(rendes, helyek_szama(konyvtar)) | rovid_varakozok(_rovid_elok(sor), rovid_helyek_szama(konyvtar))
    ki = []
    for n, adat, el, ok in sor:
        if not _a_munkakonyvtare(adat, gyoker):
            continue
        leiras = adat.get('leiras', '?')
        if adat.get('pid') == os.getpid() or os.environ.get(TARTVA_VALTOZO) == n:
            ki.append((n, 'kihagyva: a hívó saját (vagy őt tartó) jegye'))
        elif not el:
            if szaraz:
                ki.append((n, 'halott (%s): törölné' % ok))
            else:
                ki.append((n, 'halott: törölve' if halott_torol(konyvtar, n, folyamat_fn) else 'kihagyva: a törlés nem sikerült'))
        elif adat.get('gep') != socket.gethostname() or adat.get('platform') != platform_jel():
            ki.append((n, 'kihagyva: más gép/platform jegye'))
        elif n.endswith(HATUL_UTOTAG) or n in vannak:
            if szaraz:
                ki.append((n, 'várakozik: levenné'))
            else:
                if not n.endswith(HATUL_UTOTAG) and n not in _most_varakozok(konyvtar, folyamat_fn):
                    ki.append((n, 'kihagyva: közben elindult (fut)'))
                    if kiir:
                        kiir('[sor] kihagyva: közben elindult (fut): %s -- %s' % (leiras, n))
                    continue
                try:
                    os.remove(os.path.join(konyvtar, n))
                except FileNotFoundError:
                    pass
                except OSError as e:
                    ki.append((n, 'kihagyva: %s' % e))
                    continue
                naplo_ir(konyvtar, 'vege', _tozs(n), 'hatul' if n.endswith(HATUL_UTOTAG) else
                         ('rovid' if n.endswith(ROVID_UTOTAG) else 'rendes'), leiras,
                         vart=max(0.0, time.time() - float(adat.get('ts', time.time()))))
                ki.append((n, 'levéve (várakozott)'))
        elif not futo:
            ki.append((n, 'kihagyva: fut (leállítása: --futo)'))
        else:
            _, indulas = folyamat_fn(adat.get('pid'))
            if indulas is None or adat.get('indulas') is None:
                ki.append((n, 'kihagyva: az indulási idő nem ismert, a pid azonossága nem igazolható'))
            elif indulas != adat.get('indulas'):
                ki.append((n, 'kihagyva: a pid más folyamaté'))
            elif szaraz:
                ki.append((n, 'fut: leállítaná'))
            elif megol(adat.get('pid')):
                try:
                    os.remove(os.path.join(konyvtar, n))
                except OSError:
                    pass
                naplo_ir(konyvtar, 'vege', _tozs(n), 'hatul' if n.endswith(HATUL_UTOTAG) else
                         ('rovid' if n.endswith(ROVID_UTOTAG) else 'rendes'), leiras)
                ki.append((n, 'leállítva (futott)'))
            else:
                ki.append((n, 'kihagyva: a leállítás nem sikerült'))
        if kiir and ki and ki[-1][0] == n:
            kiir('[sor] %s: %s -- %s' % (ki[-1][1], leiras, n))
    return ki


def main(argv=None):
    ap = argparse.ArgumentParser(description='A gép nehéz futásainak közös FIFO-sora (lapgen, teljes kapu).')
    al = ap.add_subparsers(dest='parancs')
    f = al.add_parser('futtat', help='beáll a sorba, és sorra kerülve futtatja a parancsot (a -- után)')
    f.add_argument('--leiras', default=None, help='mi fut (a többi váró ezt látja)')
    f.add_argument('--hatul', action='store_true', help='alacsony elsőbbség: csak akkor indul, ha senki nem vár (diagnosztika, mérés)')
    f.add_argument('--rovid', action='store_true',
                   help='rövid sáv (F217 generált nézetek, E2–E39): a hosszú, kizárólagos futás mellett is mehet, ha a gép memóriája engedi')
    f.add_argument('--kizarolagos', action='store_true',
                   help='lapgen-osztályú futás: gépenként egy ilyen mehet egyszerre (más futás mellette mehet)')
    f.add_argument('--nem-valt', action='store_true',
                   help='a régi viselkedés: nem váltja ki a régebbi várakozó jegyet, és őt sem váltja ki újabb (kilépési kód elavult jegynél: 3)')
    f.add_argument('--fej-kotes-nelkul', action='store_true',
                   help='a jegy nem köti magát a munkakönyvtár HEAD-jéhez (különben elmozdult fejnél a várakozó jegy kilép: kód 4)')
    f.add_argument('cmd', nargs=argparse.REMAINDER)
    al.add_parser('allapot', help='a sor jegyei érkezési sorrendben')
    nf = al.add_parser('naplo', help='a várakozási napló összesítése jegyenként')
    nf.add_argument('--nap', type=float, default=None, help='csak az utolsó N nap belépései')
    lf = al.add_parser('leszed', help='a saját munkakönyvtár (repó) várakozó jegyeit leveszi a sorról (átadás előtt)')
    lf.add_argument('--futo', action='store_true', help='a saját futó folyamatot is leállítja (pid- és indulásiidő-ellenőrzéssel)')
    lf.add_argument('--szaraz', action='store_true', help='csak kiírja, mit venne le')
    a = ap.parse_args(argv)
    if a.parancs == 'leszed':
        eredmeny = leszed(futo=a.futo, szaraz=a.szaraz)
        if not eredmeny:
            print('A saját munkakönyvtárnak nincs jegye a gép sorában (%s).' % sor_konyvtar())
        return 1 if any('a leállítás nem sikerült' in e or 'a törlés nem sikerült' in e for _n, e in eredmeny) else 0
    if a.parancs == 'allapot':
        sor = allapot()
        if not sor:
            print('A gép sora üres (%s).' % sor_konyvtar())
            return 0
        rendes = 0
        helyek = helyek_szama()
        vannak = varakozok([(n, adat) for n, adat, _el, _ok in sor if n.endswith(JEGY_UTOTAG)], helyek)
        rovid_helyek = rovid_helyek_szama()
        rovid_vannak = rovid_varakozok(_rovid_elok(sor), rovid_helyek)
        rovid = 0
        print('Helyek száma: %d, rövid helyek: %d (%s)' % (helyek, rovid_helyek,
                                                          os.path.join(os.path.dirname(sor_konyvtar()), BEALLITAS_NEV)))
        for n, adat, el, ok in sor:
            if n.endswith(HATUL_UTOTAG):
                allas = 'hátul'
            elif n.endswith(ROVID_UTOTAG):
                rovid += 1
                allas = 'r%d. vár' % rovid if n in rovid_vannak else 'r. fut'
            else:
                rendes += 1
                allas = '%d. vár' % rendes if n in vannak else 'fut'
            jel = '' if el else '  [HALOTT: %s; a következő váró törli]' % ok
            if el and isinstance(adat, dict) and adat.get('gep') == socket.gethostname() and adat.get('platform') == platform_jel():
                fej = _fej_elavult(adat)
                if fej:
                    jel += '  [ELAVULT FEJ: %s → %s]' % (fej[0][:9], fej[1][:9])
            print('%-7s %s%s' % (allas, _jegy_leiras(adat), jel))
        return 0
    if a.parancs == 'naplo':
        ut = naplo_utvonal()
        ossz = naplo_osszesit(naplo_olvas(ut))
        if a.nap is not None:
            hatar = time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(time.time() - a.nap * 86400))
            ossz = {k: v for k, v in ossz.items() if (v['belep'] or '') >= hatar}
        if not ossz:
            print('A várakozási napló üres (%s).' % ut)
            return 0
        print('\t'.join(['belep', 'mod', 'vart_perc', 'futott_perc', 'worktree', 'leiras']))
        for _k, v in sorted(ossz.items(), key=lambda kv: kv[1]['belep'] or ''):
            perc = lambda x: '' if x is None else '%.1f' % (x / 60.0)
            print('\t'.join(_naplo_mezo(x) for x in [v['belep'], v['mod'], perc(v['vart_mp']), perc(v['futott_mp']),
                                                       os.path.basename(v['worktree'] or ''), v['leiras']]))
        return 0
    if a.parancs == 'futtat':
        cmd = a.cmd[1:] if a.cmd[:1] == ['--'] else a.cmd
        if not cmd:
            print('HIBA: a futtatandó parancs hiányzik (… futtat --leiras "…" -- <parancs>)', file=sys.stderr)
            return 2
        try:
            if a.rovid and (a.kizarolagos or a.hatul):
                print('gepsor: a --rovid nem párosítható a --kizarolagos / --hatul kapcsolóval', file=sys.stderr)
                return 2
            with Sor(a.leiras or ' '.join(cmd), hatul=a.hatul, kizarolagos=a.kizarolagos, futtat=True, nem_valt=a.nem_valt,
                     fej_kotes=not a.fej_kotes_nelkul, rovid=a.rovid):
                return subprocess.call(cmd)
        except ElavultFej:
            return ELAVULT_FEJ_KOD
        except Elavult:
            return ELAVULT_KOD
    ap.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main())
