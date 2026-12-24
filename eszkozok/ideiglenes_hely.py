#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ideiglenes_hely.py -- hová kerüljenek a tesztek és a kapuk apró ideiglenes fájljai (F241; a szerkesztő, 2026-12-24:
„Használjuk a C-t is, de valahogy szabályozottabban.”). Ez a docstring a szabály egyetlen helye.

A szabály (csak Windowson; Linuxon, a CI-ben és a VPS-en a rendszer alapértelmezése marad, a modul ott semmit nem dönt és nem töröl):
  1. Az apró ideiglenes fájlok helye a C:-s (SSD) `~/.pardes/tmp`, ha a C: szabad helye legalább 8 GB ÉS a mappa mérete legfeljebb
     4 GB; különben a D:-s `D:/Claude/tmp`, egy sor kiírt okkal. A méret 5 percig gyorsítótárazott (`~/.pardes/tmp_meret.json`).
  2. Nagy másolat (repóklón, munkafa, adatbázis) a D:-re való. A C:-s mappa 300 MB-nál nagyobb eleme hiba: a `--kapu`
     megnevezi, és 1-gyel lép ki; a `push_elott.py` a saját nagy könyvtárára HIBA-t, a más folyamatéra FIGYELEM-sort ad (más
     ottfelejtett klónja ne állítsa meg a pusht).
  3. Takarítás: csak a C:-s mappa közvetlen, `tmp*` és `push_elott_*` nevű elemei, ha a bennük lévő legfrissebb módosítás is 12 óránál
     régebbi, és nem tartozik hozzájuk élő folyamat: a névbe írt pid nem él, a futó folyamatok parancssora nem említi, és az elem
     átnevezhető (nyitott fájl vagy munkakönyvtár mellett a Windows nem engedi). Ha a folyamatlista nem olvasható, nincs törlés.
     Hivatkozást (junction, symlink) nem követ és nem töröl a legfelső szinten; a mappában lévőnek csak a hivatkozását szünteti meg.
     Más mappához (AppData/Local/Temp, D:) nem nyúl.

Használat:
    python eszkozok/ideiglenes_hely.py            # a mai hely, a szabad hely és a mappa mérete
    python eszkozok/ideiglenes_hely.py --kapu     # 1, ha nagy elem (pl. repóklón) van a C:-s mappában
    python eszkozok/ideiglenes_hely.py --takarit [--szaraz]
"""

import argparse
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GB = 1024 ** 3
MB = 1024 ** 2
KIS_MAPPA = os.path.join(os.path.expanduser('~'), '.pardes', 'tmp')
VISSZAESES = 'D:' + os.sep + os.path.join('Claude', 'tmp')
MIN_SZABAD = 8 * GB
MAX_MERET = 4 * GB
NAGY_ELEM = 300 * MB
KOR_MP = 12 * 3600
GYORSITOTAR_MP = 300
ELOTAG = re.compile(r'^(?:tmp|push_elott_)')
PID_NEV = re.compile(r'^push_elott_(\d+)_[a-z0-9_]{8}$')   # a push_elott.py a pidjét a névbe írja


def _windows():
    return os.name == 'nt'


def hivatkozas(ut):
    """Igaz, ha az út junction vagy symlink (vagy más reparse point)."""
    s = os.lstat(ut)
    return stat.S_ISLNK(s.st_mode) or bool(getattr(s, 'st_file_attributes', 0) & 0x400)   # FILE_ATTRIBUTE_REPARSE_POINT


def elem_adat(ut):
    """(bájt, legfrissebb módosítás) egy elemre, a teljes részfával; hivatkozást nem követ. A közben eltűnő fájl kimarad."""
    s = os.lstat(ut)
    meret, friss = (0 if stat.S_ISDIR(s.st_mode) else s.st_size), s.st_mtime
    if not stat.S_ISDIR(s.st_mode) or hivatkozas(ut):
        return meret, friss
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


def felmer(mappa=None):
    """{elem neve: bájt} a mappa közvetlen elemeire."""
    mappa = mappa or KIS_MAPPA
    ki = {}
    for nev in os.listdir(mappa):
        try:
            ki[nev] = elem_adat(os.path.join(mappa, nev))[0]
        except OSError:
            continue
    return ki


def felmer_tarazva(mappa=None, most=None, tar=None):
    """A `felmer` eredménye, legfeljebb GYORSITOTAR_MP másodperces gyorsítótárból (`<mappa>_meret.json`)."""
    mappa = mappa or KIS_MAPPA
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


def dont(szabad, meret):
    """(a C:-s mappa használható-e, ok). Tiszta függvény: a szabad hely és a mappaméret bájtban."""
    if szabad < MIN_SZABAD:
        return False, 'a C: szabad helye %.1f GB (legalább %d GB kell)' % (szabad / GB, MIN_SZABAD // GB)
    if meret > MAX_MERET:
        return False, 'a mappa mérete %.1f GB (legfeljebb %d GB lehet)' % (meret / GB, MAX_MERET // GB)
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
            jo, ok = dont(szabad, meret_fn(mappa) if meret_fn else sum(felmer_tarazva(mappa).values()))
    except OSError as exc:
        jo, ok = False, 'nem használható (%s)' % exc
    if jo:
        return mappa
    try:
        os.makedirs(visszaeses, exist_ok=True)
        cel = visszaeses
    except OSError:
        cel = None
    kiir('FIGYELEM ideiglenes hely: %s helyett %s: %s.' % (mappa, cel or 'a rendszer alapértelmezése', ok))
    return cel


def repo_meghajtoja(repo, alap):
    """Az `alap` könyvtár, ha a repóval azonos meghajtón van, különben a repó meghajtójának `push_elott_tmp` könyvtára (létrehozva):
    annak a lépésnek, amely az ideiglenes fájlból a repóhoz képest relatív útvonalat képez."""
    m = os.path.splitdrive(os.path.abspath(repo))[0]
    if os.path.splitdrive(os.path.abspath(alap))[0].lower() == m.lower():
        return alap
    ut = m + os.sep + 'push_elott_tmp'
    os.makedirs(ut, exist_ok=True)
    return ut


def nagy_elemek(elemek, hatar=NAGY_ELEM):
    """[(név, bájt)] a határnál nagyobb elemek, méret szerint csökkenő sorrendben."""
    return sorted(((n, m) for n, m in elemek.items() if m > hatar), key=lambda x: -x[1])


def nagy_uzenet(mappa, nev, meret):
    return ('%s: %d MB. Repóklón, munkafa vagy más nagy másolat nem kerülhet ide (határ: %d MB); helye a D:.'
            % (os.path.join(mappa, nev), meret // MB, NAGY_ELEM // MB))


# ---------------------------------------------------------------------------
# takarítás
# ---------------------------------------------------------------------------

def parancssorok():
    """A futó folyamatok parancssorai egy szövegben, kisbetűvel; None, ha nem olvasható."""
    try:
        r = subprocess.run(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command',
                            '[Console]::OutputEncoding=[Text.Encoding]::UTF8; Get-CimInstance Win32_Process | ForEach-Object { $_.CommandLine }'],
                           capture_output=True, encoding='utf-8', errors='replace', timeout=90)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout.lower() if r.returncode == 0 and r.stdout.strip() else None


def _pid_el(pid):
    import gepsor
    return gepsor.folyamat(pid)[0]


def _torol(ut):
    """Törlés a csak olvasható fájlokkal (git-objektumok) együtt; a hivatkozás célja érintetlen."""
    def ujra(fv, hibas, _):
        if not hivatkozas(hibas):
            os.chmod(hibas, stat.S_IWRITE | stat.S_IREAD)
        fv(hibas)
    if os.path.isdir(ut):
        shutil.rmtree(ut, onexc=ujra) if sys.version_info >= (3, 12) else shutil.rmtree(ut, onerror=ujra)
    else:
        os.chmod(ut, stat.S_IWRITE | stat.S_IREAD)
        os.remove(ut)


def takarit(mappa=None, most=None, pid_el=None, parancssor_fn=None, szaraz=False, windows=None, kiir=print):
    """A 3. szabály szerinti törlés; a törölt elemek neveit adja vissza."""
    if not (_windows() if windows is None else windows):
        return []
    mappa = mappa or KIS_MAPPA
    most = time.time() if most is None else most
    pid_el = pid_el or _pid_el
    if not os.path.isdir(mappa) or hivatkozas(mappa):
        return []
    jeloltek = []
    for nev in sorted(os.listdir(mappa)):
        ut = os.path.join(mappa, nev)
        try:
            if not ELOTAG.match(nev) or hivatkozas(ut):
                continue
            if most - os.lstat(ut).st_mtime <= KOR_MP:
                continue   # olcsó előszűrés, a részfa bejárása előtt
            meret, friss = elem_adat(ut)
        except OSError:
            continue
        m = PID_NEV.match(nev)
        if most - friss > KOR_MP and not (m and pid_el(int(m.group(1)))):
            jeloltek.append((nev, meret))
    if not jeloltek:
        return []
    futok = (parancssor_fn or parancssorok)()
    if futok is None:
        kiir('FIGYELEM ideiglenes hely: a folyamatlista nem olvasható, nincs takarítás (%d jelölt).' % len(jeloltek))
        return []
    torolt, bajt, maradt = [], 0, 0
    for nev, meret in jeloltek:
        if nev.lower() in futok:
            maradt += 1
            continue
        ut = os.path.join(mappa, nev)
        if not szaraz:
            uj = os.path.join(mappa, 'tmp_torles_%d_%s' % (os.getpid(), nev))
            try:
                os.rename(ut, uj)   # nyitott fájl vagy munkakönyvtár: a Windows elutasítja
            except OSError:
                maradt += 1
                continue
            try:
                _torol(uj)
            except OSError as exc:
                kiir('FIGYELEM ideiglenes hely: nem törölhető teljesen: %s (%s)' % (uj, exc))
                maradt += 1
                continue
        torolt.append(nev)
        bajt += meret
    kiir('Ideiglenes hely takarítása (%s): %d elem %s, %d MB; %d használatban maradt.'
         % (mappa, len(torolt), 'törölhető' if szaraz else 'törölve', bajt // MB, maradt))
    return torolt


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
    os.makedirs(KIS_MAPPA, exist_ok=True)
    elemek = felmer()
    nagyok = nagy_elemek(elemek)
    for nev, meret in nagyok:
        print('HIBA     ideiglenes hely: %s' % nagy_uzenet(KIS_MAPPA, nev, meret))
    if args.kapu:
        if not nagyok:
            print('RENDBEN  ideiglenes hely: nincs nagy elem (%s)' % KIS_MAPPA)
        return 1 if nagyok else 0
    print('C: szabad: %.1f GB; %s: %d elem, %d MB' % (shutil.disk_usage(KIS_MAPPA).free / GB, KIS_MAPPA, len(elemek),
                                                     sum(elemek.values()) // MB))
    print('Hely: %s' % kis_hely())
    return 0


if __name__ == '__main__':
    sys.exit(main())
