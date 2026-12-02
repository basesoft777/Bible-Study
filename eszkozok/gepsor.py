#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gepsor.py -- a gép nehéz futásainak közös, érkezési sorrendű (FIFO) sora: a lapgen-futás (3–4 GB) és a teljes push előtti
kapu egyszerre csak egy lehet a gépen (CLAUDE.md Munkamód 7.). A sor a kézi „szabad” jelet váltja ki: aki nehéz futást
indít, beáll a sorba, és a sor engedi tovább, ha az előtte állók végeztek.

Használat (a repó gyökeréből, bármelyik worktree-ből; a sor a worktree-k között közös):
    python eszkozok/gepsor.py futtat --leiras "lapgen-tesztek" -- python eszkozok/lapgen/tesztek/futtat.py
    python eszkozok/gepsor.py futtat --hatul --leiras "mérés" -- <parancs>   # alacsony elsőbbség: csak ha senki nem vár
    python eszkozok/gepsor.py futtat --elore --leiras "218c lapgen" -- <parancs>   # elsőbbség: a futó mögé, minden váró elé
    python eszkozok/gepsor.py allapot          # ki fut, ki vár (sorrendben); a halott jegyeket nem törli
    python eszkozok/gepsor.py naplo [--nap N]  # a várakozási napló összesítése (jegyenként: várt és futott perc)
Kódból:
    import gepsor
    with gepsor.Sor('push_elott.py teljes kapu'):
        ...
A `futtat` kilépési kódja a parancsé (a sor hibájánál 2).

Működés:
  * A sor egy könyvtár a repón kívül: `~/.pardes/gepsor/` (Windowson `%USERPROFILE%\\.pardes\\gepsor\\`, WSL-ben a WSL home-ja;
    a `PARDES_ZAR_KONYVTAR` felülírja a `~/.pardes`-t, mint a helyi ellenőrzés-zárnál). Egy beálló egy jegyfájl:
    `<idő ns>_<pid>_<véletlen>.jegy`, JSON (pid, a folyamat indulási ideje, gép, platform, leírás, munkakönyvtár, kezdet).
    A jegy ideiglenes névre íródik, és atomi átnevezéssel (`os.replace`) kerül a sorba: félig írt jegy nincs.
  * A sorrend a fájlnév (az érkezés ideje). Az fut, akinek a jegye az első; a többi 2 mp-enként újranéz, és kiírja,
    hányadik, és ki van előtte.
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
    egyetlen rendes jegy sincs a sorban (sem előtte, sem mögötte), és a hátsó jegyek közül ő az első. Induláskor `.jegy`-gé nevezi át
    magát (atomi `os.replace`, a név, így a helye is marad): onnan rendes futónak látszik, és aki közben beáll, mögötte vár; a futó
    hátsó munka nem áll le. Az átnevezés után újranéz: ha közben rendes jegy állt be, visszanevezi magát, és tovább vár. A régi
    (a `.hatul`-t nem ismerő) kód a várakozó hátsó jegyet nem látja, így nem várhat rá (nincs holtpont).
  * Elsőbbség (`--elore`, `Sor(..., elore=True)`; F252, DT1020: csak a 218c-gazda lapgen- és kapufutása, a próbalapig): a jegy neve
    a sor elején álló (futó) jegy ideje + 1 ns (ha mögötte már elsőbbségi jegyek állnak, az utolsóé + 1 ns): a futó mögé, minden
    rendes váró elé kerül, futót nem szakít meg. A sorrend a fájlnév, ezért a régi kódú példányok is így látják (a régi kód
    mögötte vár). Kiírás után újranéz: ha a futó jegye közben eltűnt (a mögötte álló már indulhatott), a saját jegyét törli, és
    újra beáll (nem fut a már induló mellett). Üres sorban rendes jegyként áll be. Az elsőbbségi jegy vége után
    `PARDES_SOR_ELORE_TURELEM_MP` (alap 180) másodpercig hátsó (`--hatul`) jegy nem indul (a napló szerint): a gazda egymás utáni
    futásai közé ne csússzon be.
  * Várakozási napló (F252): a sor minden belépést, indulást és véget egy sorként ír a `gepsor_naplo.tsv`-be (a sorkönyvtár
    mellett: `~/.pardes/gepsor_naplo.tsv`): ts, esemény (belep/indul/vege), jegy, mód (rendes/hatul/elore), pid, worktree,
    leírás, várt mp, futott mp. A naplóírás hibája csendes (a sort nem állítja meg). A régi kódú példányok nem naplóznak.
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
SOR_NEV = 'gepsor'
JEGY_UTOTAG = '.jegy'
HATUL_UTOTAG = '.hatul'
NAPLO_NEV = 'gepsor_naplo.tsv'
ELORE_TURELEM_VALTOZO = 'PARDES_SOR_ELORE_TURELEM_MP'
ALAP_ELORE_TURELEM_MP = 180
NAPLO_FEJ = ['ts', 'esemeny', 'jegy', 'mod', 'pid', 'worktree', 'leiras', 'vart_mp', 'futott_mp']
ALAP_JELZES_PERC = 90
VARAKOZAS_MP = 2.0


def sor_konyvtar():
    alap = os.environ.get(KONYVTAR_VALTOZO) or os.path.join(os.path.expanduser('~'), '.pardes')
    return os.path.join(alap, SOR_NEV)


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
    return [dict(zip(NAPLO_FEJ, s.split('\t'))) for s in sorok[1:] if s.strip() and len(s.split('\t')) == len(NAPLO_FEJ)]


def naplo_osszesit(sorok):
    """Jegyenként: {jegy: {mod, worktree, leiras, belep, indul, vege, vart_mp, futott_mp}} (a `vege` sor számai az irányadók;
    vég nélküli jegy: megszakadt vagy még fut)."""
    ki = {}
    for s in sorok:
        j = ki.setdefault(s['jegy'], {'mod': s['mod'], 'worktree': s['worktree'], 'leiras': s['leiras'], 'belep': None,
                                       'indul': None, 'vege': None, 'vart_mp': None, 'futott_mp': None})
        if s['esemeny'] in ('belep', 'indul', 'vege'):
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
    """A sor állapota: [(jegynév, adat, él-e, ok)], érkezési sorrendben. Nem töröl."""
    konyvtar = konyvtar or sor_konyvtar()
    ki = []
    for n in jegyek(konyvtar) + jegyek(konyvtar, HATUL_UTOTAG):
        adat = jegy_olvas(konyvtar, n)
        if adat == 'nincs':
            continue
        el, ok = jegy_el(adat, folyamat_fn)
        ki.append((n, adat, el, ok))
    return ki


def _jegy_leiras(adat):
    if not isinstance(adat, dict):
        return '(olvashatatlan jegy)'
    return 'pid %s, %s, %s óta: %s' % (adat.get('pid'), adat.get('munkakonyvtar', '?'), adat.get('kezdet', '?'),
                                       adat.get('leiras', '?'))


class Sor(object):
    """Context manager: beáll a gép közös sorába, és akkor tér vissza, ha ő a sor eleje. Kilépéskor törli a saját jegyét.
    `konyvtar`, `kiir`, `alvas`, `folyamat_fn`, `varakozas` a tesztekhez cserélhető."""

    def __init__(self, leiras, konyvtar=None, kiir=None, alvas=None, folyamat_fn=folyamat, varakozas=VARAKOZAS_MP, hatul=False,
                 elore=False):
        if hatul and elore:
            raise ValueError('a --hatul és az --elore egyszerre nem adható meg')
        self.leiras = leiras
        self.hatul = hatul
        self.elore = elore
        self.konyvtar = konyvtar or sor_konyvtar()
        self.kiir = kiir or (lambda s: print(s, file=sys.stderr, flush=True))
        self.alvas = alvas or time.sleep
        self.folyamat_fn = folyamat_fn
        self.varakozas = varakozas
        self.aktiv = not os.environ.get('GITHUB_ACTIONS') and not os.environ.get(TARTVA_VALTOZO)
        if self.aktiv and os.environ.get(ZAR_TARTVA_VALTOZO):
            self.aktiv = False
            self.kiir('[sor] nem áll sorba: a helyi ellenőrzés-zár alatt fut (holtpont-védelem): %s' % leiras)
        self.jegy = None
        self.vart = 0.0
        self._regi_tartva = None
        self._indult = None
        self._naplo_jegy = None

    @property
    def mod(self):
        return 'hatul' if self.hatul else ('elore' if self.elore else 'rendes')

    def _elore_ido(self):
        """Az elsőbbségi jegy ideje: a sor eleje (+ a mögötte álló elsőbbségi jegyek) + 1 ns; (idő, a sor eleje) vagy (None, None),
        ha a sor üres. A sor elején álló halott jegyeket közben törli."""
        elol = None
        utolso = None
        for n in jegyek(self.konyvtar):
            if halott_torol(self.konyvtar, n, self.folyamat_fn, kiir=self.kiir):
                continue
            adat = jegy_olvas(self.konyvtar, n)
            if adat == 'nincs':
                continue
            if elol is None:
                elol, utolso = n, n
                continue
            if isinstance(adat, dict) and adat.get('elore'):
                utolso = n
                continue
            break
        if elol is None:
            return None, None
        try:
            return int(utolso.split('_', 1)[0]) + 1, elol
        except ValueError:
            return None, None

    def beall(self):
        """A saját jegy kiírása (atomi átnevezéssel). Visszaad: a jegy neve. Elsőbbségi jegynél (`elore`) a futó mögé áll; ha a
        futó jegye a kiírás közben eltűnt, a saját jegyét törli, és újra beáll."""
        os.makedirs(self.konyvtar, exist_ok=True)
        for _ in range(50):
            nev = self._beall_egyszer()
            if not self.elore or self._elore_elol is None:
                return nev
            if os.path.exists(os.path.join(self.konyvtar, self._elore_elol)):
                return nev
            try:
                os.remove(os.path.join(self.konyvtar, nev))
            except OSError:
                pass
            self.jegy = None
        self.elore_kiesett = True
        self.kiir('[sor] az elsőbbségi beállás 50-szer ütközött: rendes jegyként áll be (%s)' % self.leiras)
        elore, self.elore = self.elore, False
        try:
            return self._beall_egyszer()
        finally:
            self.elore = elore

    def _beall_egyszer(self):
        pid = os.getpid()
        _, indulas = self.folyamat_fn(pid)
        ido, self._elore_elol = (self._elore_ido() if self.elore else (None, None))
        nev = '%020d_%d_%s%s' % (ido or time.time_ns(), pid, uuid.uuid4().hex[:12], HATUL_UTOTAG if self.hatul else JEGY_UTOTAG)
        tmp = os.path.join(self.konyvtar, '.%s.tmp' % uuid.uuid4().hex)
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump({'pid': pid, 'indulas': indulas, 'gep': socket.gethostname(), 'platform': platform_jel(),
                       'leiras': self.leiras, 'munkakonyvtar': os.getcwd(), 'ts': time.time(), 'hatul': self.hatul,
                       'elore': self.elore,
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
        """Akik előttem állnak (a halottakat közben törli). Visszaad: [(név, adat)]. Rendes jegynél: az előtte álló `.jegy`-ek (a
        várakozó hátsó jegy nem). Hátsó jegynél: minden rendes jegy (előtte és mögötte is), és az előtte álló hátsó jegyek."""
        sajat = _tozs(self.jegy)
        if self.hatul:
            return self._elo(jegyek(self.konyvtar) + [n for n in jegyek(self.konyvtar, HATUL_UTOTAG) if _tozs(n) < sajat])
        ki = []
        for n in jegyek(self.konyvtar):
            if n == self.jegy:
                break
            if halott_torol(self.konyvtar, n, self.folyamat_fn, kiir=self.kiir):
                continue
            adat = jegy_olvas(self.konyvtar, n)
            if adat == 'nincs':
                continue
            ki.append((n, adat))
        return ki

    def __enter__(self):
        if not self.aktiv:
            return self
        self.beall()
        self._naplo_jegy = self.jegy.rsplit('.', 1)[0]
        naplo_ir(self.konyvtar, 'belep', self._naplo_jegy, self.mod, self.leiras)
        if self.elore and self._elore_elol is not None:
            self.kiir('[sor] ELSŐBBSÉG (--elore): a futó mögé, minden váró elé állt (%s)' % self.leiras)
        jelzes_perc = float(os.environ.get(JELZES_VALTOZO, ALAP_JELZES_PERC) or ALAP_JELZES_PERC)
        utolso = None
        jelzett_regi = set()
        while True:
            elotte = self.elottem()
            if not elotte and self.hatul:
                elotte = self._elore_turelem() or self._hatul_indul()
            if not elotte:
                break
            if self.jegy not in jegyek(self.konyvtar, HATUL_UTOTAG if self.jegy.endswith(HATUL_UTOTAG) else JEGY_UTOTAG):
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

    def _elore_turelem(self):
        """F252: az elsőbbségi (`elore`) jegy vége után `PARDES_SOR_ELORE_TURELEM_MP` (alap 180) másodpercig hátsó jegy nem indul: a
        gazda egymás utáni két futása közé ne csússzon be. A várakozási napló utolsó `elore`-végéből számol; ha a napló nem olvasható,
        nem vár. Visszaad: [] (indulhat) vagy egy ál-váró [(név, adat)] a kiíráshoz."""
        try:
            turelem = float(os.environ.get(ELORE_TURELEM_VALTOZO, ALAP_ELORE_TURELEM_MP))
        except ValueError:
            turelem = ALAP_ELORE_TURELEM_MP
        if turelem <= 0:
            return []
        hatar = time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(time.time() - turelem))
        for sor in reversed(naplo_olvas(naplo_utvonal(self.konyvtar))):
            if sor['esemeny'] == 'vege' and sor['mod'] == 'elore':
                if sor['ts'] >= hatar:
                    return [('elore-turelem', {'pid': sor['pid'], 'munkakonyvtar': sor['worktree'], 'kezdet': sor['ts'],
                                               'leiras': 'türelmi idő az elsőbbségi futás után (%s): %s' % (sor['ts'], sor['leiras']),
                                               'ts': time.time()})]
                break
        return []

    def _hatul_indul(self):
        """A hátsó jegy indulása: `.jegy`-gé nevezi át magát (a helye marad), majd újranéz. Ha közben rendes jegy állt be, visszanevezi
        magát, és a várakozók listáját adja vissza; különben [] (indulhat)."""
        uj = _tozs(self.jegy) + JEGY_UTOTAG
        os.replace(os.path.join(self.konyvtar, self.jegy), os.path.join(self.konyvtar, uj))
        self.jegy = uj
        masok = self._elo([n for n in jegyek(self.konyvtar) if n != uj])
        if not masok:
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


def main(argv=None):
    ap = argparse.ArgumentParser(description='A gép nehéz futásainak közös FIFO-sora (lapgen, teljes kapu).')
    al = ap.add_subparsers(dest='parancs')
    f = al.add_parser('futtat', help='beáll a sorba, és sorra kerülve futtatja a parancsot (a -- után)')
    f.add_argument('--leiras', default=None, help='mi fut (a többi váró ezt látja)')
    f.add_argument('--hatul', action='store_true', help='alacsony elsőbbség: csak akkor indul, ha senki nem vár (diagnosztika, mérés)')
    f.add_argument('--elore', action='store_true',
                   help='elsőbbség (F252, csak a 218c-gazdáé a próbalapig): a futó mögé, minden váró elé; futót nem szakít meg')
    f.add_argument('cmd', nargs=argparse.REMAINDER)
    al.add_parser('allapot', help='a sor jegyei érkezési sorrendben')
    nf = al.add_parser('naplo', help='a várakozási napló összesítése jegyenként')
    nf.add_argument('--nap', type=float, default=None, help='csak az utolsó N nap belépései')
    a = ap.parse_args(argv)
    if a.parancs == 'allapot':
        sor = allapot()
        if not sor:
            print('A gép sora üres (%s).' % sor_konyvtar())
            return 0
        rendes = 0
        for n, adat, el, ok in sor:
            if n.endswith(HATUL_UTOTAG):
                allas = 'hátul'
            else:
                rendes += 1
                allas = 'fut' if rendes == 1 else '%d. vár' % rendes
            jel = ' [ELSŐBBSÉG: --elore]' if isinstance(adat, dict) and adat.get('elore') else ''
            print('%-7s %s%s%s' % (allas, _jegy_leiras(adat), jel, '' if el else '  [HALOTT: %s; a következő váró törli]' % ok))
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
        if a.hatul and a.elore:
            print('HIBA: a --hatul és az --elore egyszerre nem adható meg', file=sys.stderr)
            return 2
        with Sor(a.leiras or ' '.join(cmd), hatul=a.hatul, elore=a.elore):
            return subprocess.call(cmd)
    ap.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main())
