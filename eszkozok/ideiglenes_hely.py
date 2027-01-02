#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ideiglenes_hely.py -- hová kerüljenek a tesztek és a kapuk apró ideiglenes fájljai (F241; a szerkesztő, 2026-12-24:
„Használjuk a C-t is, de valahogy szabályozottabban.”;
„Rakjuk vissza a C-re a teljes tempet.”). Ez a docstring a szabály egyetlen helye.

A szabály (csak Windowson; Linuxon, a CI-ben és a VPS-en a rendszer alapértelmezése marad, a modul ott semmit nem dönt és nem töröl):
  1. Két C:-s (SSD) mappa van: a `~/.pardes/tmp` az apró ideiglenes fájloké, a `~/.pardes/claude-tmp` a Claude Code-é (a Bash-eszköz a
     CLAUDE_CODE_TMPDIR-ből a TEMP-et és a TMP-t is felülírja, ezért a modul az örökölt TMP-t nem veszi figyelembe). A push előtti kapu
     könyvtára a `~/.pardes/tmp`-ben készül, ha a C: szabad helye legalább 8 GB ÉS a két mappa mérete együtt legfeljebb 4 GB; különben
     (vagy ha a mappa nem listázható, nem írható) a D:-s `D:/Claude/tmp`-ben, kiírt okkal. Csak a kapu könyvtára megy át a D:-re: a
     `claude-tmp`-t (CLAUDE_CODE_TMPDIR) és a kapun kívül indított teszteket ez nem állítja át, azokat kézzel kell. Ha a D: sem
     írható, a rendszer alapértelmezése marad (ez a C:-n lehet), hangos FIGYELEM-mel; ha ott sem írható, a kapu
     hibával megáll. A méret 5 percig gyorsítótárazott (`<mappa>_meret.json`). Ha a felhasználói könyvtár (USERPROFILE) nem abszolút út, a modul hibával megáll.
  2. Nagy másolat (repóklón, munkafa, adatbázis) csak a D:-re való. A két mappa 300 MB-nál nagyobb eleme hiba: a `--kapu` megnevezi, és
     1-gyel lép ki; a `push_elott.py` a saját nagy könyvtárára HIBA-t (ilyenkor a futás lépései nem kapnak zöld jegyzést, és a
     `--reszleges` is minden lépést újra futtat, amíg egy teljes lépéssor nagy elem nélkül le nem fut), a más
     folyamatéra FIGYELEM-sort ad (más ottfelejtett klónja ne állítsa meg a pusht).
  3. Takarítás: név és kor alapján semmi nem törlődik, csak kiíródik. Törölni csak a kapu saját könyvtárát lehet: a neve
     `pardes_kapu_<azonosító>`, és a benne lévő jelölő (`.pardes_kapu.json`) ugyanazt az azonosítót viseli. A futás a végén a sajátját
     törli. Megszakadt futás maradékát a következő futás törli, de csak a `~/.pardes/tmp` közvetlen elemét, és csak ha a gép a futás
     kezdete után (legalább egy órával) újraindult, és a jelölő pidje sem él. Újraindítás nélkül a kapu halála nem elég: az elindított
     gyereke (pl. egy bash) még dolgozhat a könyvtárban, és ezt a Windows nem mutatja meg. Minden kétes eset marad: hiányzó, hibás
     (pl. értelmetlen vagy jövőbeli kezdetű) vagy másolt jelölő, más gép, élő vagy újrahasznosult pid.
     Hivatkozást (junction, symlink) nem követ, a törölt könyvtárban csak magát a hivatkozást szünteti meg. A `claude-tmp`-ből és más mappából (AppData/Local/Temp, D:) soha nem töröl.
  4. A hely más meghajtón lehet, mint a munkafa (C:, ill. D:), ezért ideiglenes fájlból a repóhoz képest `os.path.relpath`-ot képezni
     nem szabad (ValueError; minta: `general.py` `kiirt_ut`). Mérve (2026-12-24, munkafa a D:-n, hely a C:-n): a `push_elott.py`
     minden tesztfájlja zöld, ezért egy lépés sem kap a repó meghajtóján külön könyvtárat.

Használat:
    python eszkozok/ideiglenes_hely.py            # a mai hely, a szabad hely és a mappa mérete
    python eszkozok/ideiglenes_hely.py --kapu     # 1, ha nagy elem (pl. repóklón) van valamelyik C:-s mappában
    python eszkozok/ideiglenes_hely.py --takarit [--szaraz]
"""

import argparse
import contextlib
import json
import os
import shutil
import socket
import stat
import sys
import tempfile
import time
import uuid

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GB = 1024 ** 3
MB = 1024 ** 2


def _windows():
    return os.name == 'nt'


def otthon():
    """A felhasználói könyvtár. Windowson nem abszolút útnál megáll: a relatív hely a munkakönyvtárban jönne létre."""
    ut = os.path.expanduser('~')
    if _windows() and not (os.path.isabs(ut) and os.path.splitdrive(ut)[0]):
        raise SystemExit('HIBA ideiglenes hely: a felhasználói könyvtár nem abszolút út (%r): állítsd be a USERPROFILE változót.' % ut)
    return ut


KIS_MAPPA = os.path.join(otthon(), '.pardes', 'tmp')
CLAUDE_MAPPA = os.path.join(otthon(), '.pardes', 'claude-tmp')
MAPPAK = (KIS_MAPPA, CLAUDE_MAPPA)
VISSZAESES = 'D:' + os.sep + os.path.join('Claude', 'tmp')
MIN_SZABAD = 8 * GB
MAX_MERET = 4 * GB
NAGY_ELEM = 300 * MB
KOR_MP = 12 * 3600
GYORSITOTAR_MP = 300
ELOTAGOK = ('tmp', 'push_elott_')   # a kiírt (soha nem törölt) régi elemek neve
SAJAT_ELOTAG = 'pardes_kapu_'
JELOLO = '.pardes_kapu.json'
UJRAINDULAS_TARTALEK_MP = 3600   # óraállítás ellen
LEGKORABBI_KEZDET = 1767225600   # 2026-01-01: ennél korábbi kezdetű jelölőt a kapu nem írhatott


def hivatkozas(ut):
    """Igaz, ha az út junction vagy symlink (vagy más reparse point)."""
    s = os.lstat(ut)
    return stat.S_ISLNK(s.st_mode) or bool(getattr(s, 'st_file_attributes', 0) & 0x400)   # FILE_ATTRIBUTE_REPARSE_POINT


def elem_adat(ut):
    """(bájt, legfrissebb módosítás) egy elemre, a teljes részfával; hivatkozást nem követ. A közben eltűnő fájl kimarad."""
    s = os.lstat(ut)
    if hivatkozas(ut):
        return 0, s.st_mtime
    if not stat.S_ISDIR(s.st_mode):
        return s.st_size, s.st_mtime
    meret, friss = 0, s.st_mtime
    verem = [ut]
    while verem:
        try:
            with os.scandir(verem.pop()) as elemek:
                for e in elemek:
                    try:
                        s = e.stat(follow_symlinks=False)
                    except OSError:
                        continue
                    friss = max(friss, s.st_mtime)
                    if getattr(s, 'st_file_attributes', 0) & 0x400 or stat.S_ISLNK(s.st_mode):
                        continue
                    if stat.S_ISDIR(s.st_mode):
                        verem.append(e.path)
                    else:
                        meret += s.st_size
        except OSError:
            continue
    return meret, friss


def elemek_nevei(mappa):
    """A mappa elemei relatív útként: a közvetlen elemek, a `claude/` alatt pedig a `claude/<projekt>/<session>` szint."""
    ki = []
    for nev in sorted(os.listdir(mappa)):
        ki.extend(_kibont(mappa, nev, 2 if nev == 'claude' else 0))
    return ki


def _kibont(mappa, rel, szint):
    ut = os.path.join(mappa, rel)
    try:
        if szint and os.path.isdir(ut) and not hivatkozas(ut):
            return [x for n in sorted(os.listdir(ut)) for x in _kibont(mappa, os.path.join(rel, n), szint - 1)]
    except OSError:
        return []
    return [rel]


def felmer(mappa):
    """{elem relatív útja: bájt} a mappa elemeire (`elemek_nevei`)."""
    ki = {}
    for nev in elemek_nevei(mappa):
        try:
            ki[nev] = elem_adat(os.path.join(mappa, nev))[0]
        except OSError:
            continue
    return ki


def felmer_tarazva(mappa, most=None, tar=None):
    """A `felmer` eredménye, legfeljebb GYORSITOTAR_MP másodperces gyorsítótárból (`<mappa>_meret.json`)."""
    tar = tar or mappa + '_meret.json'
    most = time.time() if most is None else most
    try:
        with open(tar, encoding='utf-8') as f:
            d = json.load(f)
        if 0 <= most - d['ts'] < GYORSITOTAR_MP:
            return d['elemek']
    except (OSError, ValueError, KeyError, TypeError):
        pass
    elemek = felmer(mappa)
    ideig = '%s.%d' % (tar, os.getpid())
    try:
        with open(ideig, 'w', encoding='utf-8') as f:
            json.dump({'ts': most, 'elemek': elemek}, f)
        os.replace(ideig, tar)
    except OSError:
        pass   # a gyorsítótár csak gyorsít
    return elemek


def ossz_meret(mappak=MAPPAK):
    return sum(sum(felmer_tarazva(m).values()) for m in mappak if os.path.isdir(m))


def dont(szabad, meret):
    """(a C: használható-e, ok). Tiszta függvény: a szabad hely és a két mappa együttes mérete bájtban."""
    if szabad < MIN_SZABAD:
        return False, 'a C: szabad helye %.1f GB (legalább %d GB kell)' % (szabad / GB, MIN_SZABAD // GB)
    if meret > MAX_MERET:
        return False, 'a C:-s ideiglenes mappák mérete %.1f GB (legfeljebb %d GB lehet)' % (meret / GB, MAX_MERET // GB)
    return True, ''


def kis_hely(mappa=None, visszaeses=None, szabad_fn=None, meret_fn=None, windows=None, kiir=print):
    """Az apró ideiglenes fájlok könyvtára (létrehozva). None: a rendszer alapértelmezése (nem Windows, vagy egyik hely sem írható);
    a `tempfile` `dir=None`-ja ugyanezt jelenti."""
    if not (_windows() if windows is None else windows):
        return None
    mappa, visszaeses = mappa or KIS_MAPPA, visszaeses or VISSZAESES
    try:
        os.makedirs(mappa, exist_ok=True)
        szabad = szabad_fn(mappa) if szabad_fn else shutil.disk_usage(mappa).free
        jo, ok = dont(szabad, 0)
        if jo:   # szűk lemeznél a méretmérés felesleges
            jo, ok = dont(szabad, meret_fn() if meret_fn else ossz_meret())
    except OSError as exc:
        jo, ok = False, 'nem használható (%s)' % exc
    if jo:
        return mappa
    try:
        os.makedirs(visszaeses, exist_ok=True)
        cel = visszaeses
    except OSError:
        cel = None
    if cel:
        kiir('FIGYELEM ideiglenes hely: %s helyett %s: %s. Csak a kapu könyvtára megy át, a CLAUDE_CODE_TMPDIR nem.' % (mappa, cel, ok))
    else:
        kiir('FIGYELEM!!! ideiglenes hely: %s nem használható: %s; a D:-s visszaesés (%s) SEM írható. A rendszer alapértelmezése marad (%s), '
             'ez a C:-t tovább töltheti: szabadíts fel helyet.' % (mappa, ok, visszaeses, _rendszer_alap() or 'ott sem írható'))
    return cel


def nagy_elemek(elemek, hatar=NAGY_ELEM):
    """[(név, bájt)] a határnál nagyobb elemek, méret szerint csökkenő sorrendben."""
    return sorted(((n, m) for n, m in elemek.items() if m > hatar), key=lambda x: -x[1])


def nagy_uzenet(mappa, nev, meret):
    return ('%s: %d MB. Repóklón, munkafa vagy más nagy másolat nem kerülhet ide (határ: %d MB); helye a D:.'
            % (os.path.join(mappa, nev), meret // MB, NAGY_ELEM // MB))


# ---------------------------------------------------------------------------
# a kapu saját könyvtára és a takarítás
# ---------------------------------------------------------------------------

def _rendszer_alap():
    try:
        return tempfile.gettempdir()
    except OSError:
        return None   # a tempfile egyik jelöltje sem írható


def sajat_konyvtar(hely=None, visszaeses=None, kiir=print):
    """Új, jelölt könyvtár a `hely` alatt (None: a rendszer alapértelmezése). Ha ott nem hozható létre, a visszaesésben; ha ott
    sem, a kapu érthető hibával megáll."""
    hibak = []
    for ut in (hely or _rendszer_alap(), (visszaeses or VISSZAESES) if _windows() else None):
        if not ut:
            continue
        azon = uuid.uuid4().hex
        try:
            if hibak:
                os.makedirs(ut, exist_ok=True)
            d = _letrehoz(os.path.join(os.path.abspath(ut), SAJAT_ELOTAG + azon), azon)
        except OSError as exc:
            hibak.append('%s (%s)' % (ut, exc))
            continue
        if hibak:
            kiir('FIGYELEM ideiglenes hely: nem írható: %s; helyette: %s.' % (hibak[0], ut))
        return d
    raise SystemExit('HIBA ideiglenes hely: egyik hely sem írható: %s. Szabadíts fel helyet, vagy add meg az írási jogot.'
                     % ('; '.join(hibak) or 'nincs használható ideiglenes könyvtár'))


def _letrehoz(ut, azon):
    os.mkdir(ut, 0o700)
    with open(os.path.join(ut, JELOLO), 'x', encoding='utf-8') as f:
        json.dump({'azonosito': azon, 'pid': os.getpid(), 'gep': socket.gethostname(), 'kezdet': time.time()}, f)
    return ut


def jelolo(ut):
    """A könyvtár jelölője, ha az a könyvtár saját, érvényes jelölője; különben None."""
    nev, j = os.path.basename(ut), os.path.join(ut, JELOLO)
    try:
        if hivatkozas(ut) or hivatkozas(j) or not stat.S_ISREG(os.lstat(j).st_mode):
            return None
        with open(j, encoding='utf-8') as f:
            d = json.load(f)
    except (OSError, ValueError, RecursionError):
        return None
    if not isinstance(d, dict) or not isinstance(d.get('azonosito'), str) or nev != SAJAT_ELOTAG + d['azonosito']:
        return None
    if type(d.get('pid')) is not int or not 0 < d['pid'] < 2 ** 32 or type(d.get('kezdet')) not in (int, float):
        return None
    if not LEGKORABBI_KEZDET <= d['kezdet'] <= time.time():   # a NaN is itt esik ki
        return None
    return d


def biztosan_halott(pid):
    """Igaz, ha ezen a Windowson most nincs ilyen pidű futó folyamat. Minden más (jogosultsági vagy ismeretlen hiba) hamis."""
    import ctypes
    from ctypes import wintypes
    k = ctypes.WinDLL('kernel32', use_last_error=True)
    k.OpenProcess.restype = wintypes.HANDLE
    k.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
    k.GetExitCodeProcess.argtypes = (wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD))
    k.CloseHandle.argtypes = (wintypes.HANDLE,)
    h = k.OpenProcess(0x1000, False, pid)   # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return ctypes.get_last_error() == 87   # ERROR_INVALID_PARAMETER: nincs ilyen pid
    try:
        kod = wintypes.DWORD()
        return bool(k.GetExitCodeProcess(h, ctypes.byref(kod))) and kod.value != 259   # STILL_ACTIVE
    finally:
        k.CloseHandle(h)


def gep_indulasa():
    """A gép utolsó indulásának ideje (epoch mp). A gyorsindítás nem számít újraindulásnak: ekkor a maradék marad."""
    import ctypes
    fv = ctypes.WinDLL('kernel32').GetTickCount64
    fv.restype = ctypes.c_ulonglong
    return time.time() - fv() / 1000.0


def _ujraprobalo(hibak):
    """Az `rmtree` hibakezelője: a csak olvasható elemet (Windowson a git-objektum) írhatóvá teszi és újra törli."""
    def ujra(fv, hibas, _=None):
        # csak az egy útvonalat váró törlések ismételhetők (Linuxon az `os.open` is ide jut, az TypeError-ral bukna)
        try:
            if fv in (os.unlink, os.remove, os.rmdir):
                if not hivatkozas(hibas):
                    os.chmod(hibas, stat.S_IWRITE | stat.S_IREAD | (stat.S_IEXEC if os.path.isdir(hibas) else 0))
                fv(hibas)
                return
        except OSError:
            pass
        hibak.append(hibas)
    return ujra


def _rmtree(ut, ujra):
    shutil.rmtree(ut, onexc=ujra) if sys.version_info >= (3, 12) else shutil.rmtree(ut, onerror=ujra)


def torol_fa(ut):
    """A hívó saját, ideiglenes könyvtárfájának törlése (tesztek, gyorsítótár) a `shutil.rmtree(ut, ignore_errors=True)` helyett:
    az Windowson a csak olvasható git-objektumokat csendben otthagyja. Nem dob hibát; a megmaradt utak listáját adja.
    Ez nem takarítás: a 3. szabály (jelölő, újraindulás) a gazdátlan maradékra vonatkozik, nem erre."""
    hibak = []
    _rmtree(ut, _ujraprobalo(hibak))
    return [h for h in hibak if os.path.lexists(h)]


@contextlib.contextmanager
def teszt_hely():
    """Egy tesztfájl futásának saját ideiglenes mappája: a blokk alatti `mkdtemp`-mappák a blokk végén törlődnek."""
    regi = tempfile.tempdir
    with tempfile.TemporaryDirectory(prefix='pardes_teszt_', ignore_cleanup_errors=True) as d:
        tempfile.tempdir = d
        try:
            yield d
        finally:
            tempfile.tempdir = regi


def torol_sajat(ut):
    """A jelölt saját könyvtár törlése; jelölő nélkül nem nyúl hozzá (ValueError). A csak olvasható fájlt (git-objektum) is törli; a
    hivatkozás célja érintetlen. A nem törölhető (pl. nyitott) elem nem állítja meg a többit; a végén OSError sorolja fel, és a
    jelölő ilyenkor megmarad, hogy a maradék később is felismerhető legyen."""
    d = jelolo(ut)
    if d is None:
        raise ValueError('nincs érvényes saját jelölője: %s' % ut)
    hibak = []
    ujra = _ujraprobalo(hibak)
    for nev in os.listdir(ut):
        e = os.path.join(ut, nev)
        if nev == JELOLO:
            continue
        if os.path.isdir(e) and not hivatkozas(e):
            _rmtree(e, ujra)
        else:
            try:
                os.remove(e)
            except OSError:
                ujra(os.remove, e)
    hibak = [h for h in hibak if os.path.lexists(h)]
    if hibak:
        raise OSError('%d elem maradt, pl. %s' % (len(hibak), hibak[0]))
    os.remove(os.path.join(ut, JELOLO))
    try:
        os.rmdir(ut)
    except OSError:   # pl. egy folyamat munkakönyvtára: a jelölő visszakerül
        with open(os.path.join(ut, JELOLO), 'w', encoding='utf-8') as f:
            json.dump(d, f)
        raise


def takarit(mappa=None, most=None, halott_fn=None, indulas=None, szaraz=False, windows=None, kiir=print):
    """A 3. szabály szerinti törlés egy mappában; alapesetben a KIS_MAPPA-ban, a CLAUDE_MAPPA-ban csak kiírás. A törölt nevek."""
    if not (_windows() if windows is None else windows):
        return []
    if mappa is None:
        _regiek_kiirasa(CLAUDE_MAPPA, most, kiir)
        mappa = KIS_MAPPA
    _regiek_kiirasa(mappa, most, kiir)
    torolt = []
    try:
        if not os.path.isdir(mappa) or hivatkozas(mappa):
            return []
        nevek = sorted(n for n in os.listdir(mappa) if n.startswith(SAJAT_ELOTAG))
    except OSError:
        return []   # a _regiek_kiirasa már jelezte
    if not nevek:
        return []
    indulas = gep_indulasa() if indulas is None else indulas
    marad = 0
    for nev in nevek:
        ut = os.path.join(mappa, nev)
        d = jelolo(ut)
        if (d is None or d.get('gep') != socket.gethostname() or indulas <= d['kezdet'] + UJRAINDULAS_TARTALEK_MP
                or not (halott_fn or biztosan_halott)(d['pid'])):
            marad += 1
            continue
        try:
            if not szaraz:
                torol_sajat(ut)
            torolt.append(nev)
        except (OSError, ValueError) as exc:
            marad += 1
            kiir('FIGYELEM ideiglenes hely: nem törölhető teljesen: %s (%s)' % (ut, exc))
    if torolt:
        kiir('Ideiglenes hely takarítása (%s): %d megszakadt kapufutás könyvtára %s: %s; %d marad (futó vagy nem dönthető el).'
             % (mappa, len(torolt), 'törölhető' if szaraz else 'törölve', ', '.join(torolt), marad))
    return torolt


def _regiek_kiirasa(mappa, most, kiir):
    """Egy sor a 12 óránál régebbi, felismert nevű vagy sessionhöz tartozó elemekről; semmit nem töröl."""
    most, regiek = time.time() if most is None else most, []
    try:
        if not os.path.isdir(mappa) or hivatkozas(mappa):
            return
        for rel in elemek_nevei(mappa):
            try:
                if (rel != os.path.basename(rel) or rel.startswith(ELOTAGOK)) and most - os.lstat(os.path.join(mappa, rel)).st_mtime > KOR_MP:
                    regiek.append(rel)
            except OSError:
                continue
    except OSError as exc:
        kiir('FIGYELEM ideiglenes hely: %s nem listázható (%s).' % (mappa, exc))
        return
    if regiek:
        kiir('Ideiglenes hely (%s): %d régi elem, a kapu nem törli: %s%s' % (mappa, len(regiek), ', '.join(regiek[:5]), ' …' if len(regiek) > 5 else ''))


def main(argv=None):
    ap = argparse.ArgumentParser(description='A kis ideiglenes fájlok helye (szabály: a fájl docstringje).')
    ap.add_argument('--kapu', action='store_true', help='1, ha nagy elem van a C:-s mappában')
    ap.add_argument('--takarit', action='store_true')
    ap.add_argument('--szaraz', action='store_true', help='a --takarit csak kiírja, mit törölne')
    args = ap.parse_args(argv)
    if not _windows():
        print('Nem Windows: a rendszer alapértelmezett ideiglenes könyvtára érvényes.')
        return 0
    if args.takarit:
        takarit(szaraz=args.szaraz)
        return 0
    try:
        elemek = {m: felmer(m) for m in MAPPAK if os.path.isdir(m)}
    except OSError as exc:
        print('HIBA     ideiglenes hely: nem listázható, ezért nem ellenőrizhető (%s)' % exc)
        return 1
    nagyok = [(m, n, b) for m, e in elemek.items() for n, b in nagy_elemek(e)]
    for m, n, b in nagyok:
        print('HIBA     ideiglenes hely: %s' % nagy_uzenet(m, n, b))
    if args.kapu:
        if not nagyok:
            print('RENDBEN  ideiglenes hely: nincs nagy elem (%s)' % ', '.join(MAPPAK))
        return 1 if nagyok else 0
    print('C: szabad: %.1f GB' % (shutil.disk_usage(otthon()).free / GB))
    for m, e in elemek.items():
        print('%s: %d elem, %d MB' % (m, len(e), sum(e.values()) // MB))
    print('Hely: %s' % kis_hely())
    return 0


if __name__ == '__main__':
    sys.exit(main())
