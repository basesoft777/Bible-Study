#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ideiglenes_hely.py -- hová kerüljenek a tesztek és a kapuk apró ideiglenes fájljai (F241; a szerkesztő, 2026-12-24:
„Használjuk a C-t is, de valahogy szabályozottabban.”;
„Rakjuk vissza a C-re a teljes tempet.”). Ez a docstring a szabály egyetlen helye.

A szabály (csak Windowson; Linuxon, a CI-ben és a VPS-en a rendszer alapértelmezése marad, a modul ott semmit nem dönt és nem töröl):
  1. Két C:-s (SSD) mappa van: a `~/.pardes/tmp` az apró ideiglenes fájloké, a `~/.pardes/claude-tmp` a Claude Code-é (a Bash-eszköz a
     CLAUDE_CODE_TMPDIR-ből a TEMP-et és a TMP-t is felülírja, ezért a modul az örökölt TMP-t nem veszi figyelembe). A kapu a
     `~/.pardes/tmp`-t kapja, ha a C: szabad helye legalább 8 GB ÉS a két mappa mérete együtt legfeljebb 4 GB; különben a D:-s
     `D:/Claude/tmp`-t, egy sor kiírt okkal. A méret 5 percig gyorsítótárazott (`<mappa>_meret.json`).
  2. Nagy másolat (repóklón, munkafa, adatbázis) csak a D:-re való. A két mappa 300 MB-nál nagyobb eleme hiba: a `--kapu` megnevezi, és
     1-gyel lép ki; a `push_elott.py` a saját nagy könyvtárára HIBA-t, a más folyamatéra FIGYELEM-sort ad (más ottfelejtett klónja ne
     állítsa meg a pusht).
  3. Takarítás: csak ebben a két mappában, csak 12 óránál régebbi elem (a benne lévő legfrissebb módosítás számít), és csak:
     a) a közvetlen, `tmp*` és `push_elott_*` nevű elem, ha nem tartozik hozzá élő folyamat: a névbe írt pid nem él, a futó
        folyamatok parancssora nem említi, és az elem átnevezhető (nyitott fájl vagy munkakönyvtár mellett a Windows nem engedi);
     b) a `claude-tmp/claude/<projekt>/<session-azonosító>` mappa (a `tasks` kimenetei), ha a session biztosan halott: nincs élő
        folyamata (`~/.claude/sessions/*.json`), és az átirata sincs meg (`~/.claude/projects/*/<azonosító>.jsonl`), tehát nem is
        folytatható. Ezen felül az a) feltételei is állnak.
     Minden más régi elem (folytatható session, a `claude/s/<szám>` scratchpad, amelyből a session nem olvasható ki) marad, és a
     takarítás csak kiírja. Ha a folyamatlista nem olvasható, nincs törlés. Hivatkozást (junction, symlink) nem követ; a törölt
     mappában lévőnek csak a hivatkozása szűnik meg. Más mappához (AppData/Local/Temp, D:) nem nyúl.
  4. A hely más meghajtón lehet, mint a munkafa (C:, ill. D:), ezért ideiglenes fájlból a repóhoz képest `os.path.relpath`-ot képezni
     nem szabad (ValueError; minta: `general.py` `kiirt_ut`). Mérve (2026-12-24, munkafa a D:-n, hely a C:-n): a `push_elott.py`
     minden tesztfájlja zöld, ezért egy lépés sem kap a repó meghajtóján külön könyvtárat.

Használat:
    python eszkozok/ideiglenes_hely.py            # a mai hely, a szabad hely és a mappa mérete
    python eszkozok/ideiglenes_hely.py --kapu     # 1, ha nagy elem (pl. repóklón) van valamelyik C:-s mappában
    python eszkozok/ideiglenes_hely.py --takarit [--szaraz]
"""

import argparse
import glob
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
CLAUDE_MAPPA = os.path.join(os.path.expanduser('~'), '.pardes', 'claude-tmp')
MAPPAK = (KIS_MAPPA, CLAUDE_MAPPA)
CLAUDE_ADAT = os.path.join(os.path.expanduser('~'), '.claude')
VISSZAESES = 'D:' + os.sep + os.path.join('Claude', 'tmp')
MIN_SZABAD = 8 * GB
MAX_MERET = 4 * GB
NAGY_ELEM = 300 * MB
KOR_MP = 12 * 3600
GYORSITOTAR_MP = 300
ELOTAG = re.compile(r'^(?:tmp|push_elott_)')
SESSION_NEV = re.compile(r'^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$')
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
    kiir('FIGYELEM ideiglenes hely: %s helyett %s: %s.' % (mappa, cel or 'a rendszer alapértelmezése', ok))
    return cel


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


def session_halott(azon, claude_adat=None, pid_el=None):
    """Igaz, ha a session biztosan halott: nincs élő folyamata, és az átirata sincs meg. Kétes esetben hamis."""
    claude_adat = claude_adat or CLAUDE_ADAT
    jegyek, projektek = os.path.join(claude_adat, 'sessions'), os.path.join(claude_adat, 'projects')
    if not (os.path.isdir(jegyek) and os.path.isdir(projektek)) or glob.glob(os.path.join(projektek, '*', azon + '*')):
        return False
    for ut in glob.glob(os.path.join(jegyek, '*.json')):
        try:
            with open(ut, encoding='utf-8') as f:
                d = json.load(f)
            if d.get('sessionId') == azon and (pid_el or _pid_el)(d.get('pid')):
                return False
        except (OSError, ValueError, AttributeError):
            return False   # olvashatatlan jegy: nem dönthető el
    return True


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


def takarit(mappa=None, most=None, pid_el=None, parancssor_fn=None, halott_fn=None, szaraz=False, windows=None, kiir=print):
    """A 3. szabály szerinti törlés egy mappában (alap: mindkettőben); a törölt elemek relatív útjait adja vissza."""
    if not (_windows() if windows is None else windows):
        return []
    if mappa is None:
        return [n for m in MAPPAK for n in takarit(m, most, pid_el, parancssor_fn, halott_fn, szaraz, windows, kiir)]
    most = time.time() if most is None else most
    pid_el, halott_fn = pid_el or _pid_el, halott_fn or session_halott
    if not os.path.isdir(mappa) or hivatkozas(mappa):
        return []
    jeloltek, ketes = [], []
    for rel in elemek_nevei(mappa):
        ut, nev = os.path.join(mappa, rel), os.path.basename(rel)
        claude = rel != nev
        try:
            if hivatkozas(ut) or not (claude or ELOTAG.match(nev)):
                continue
            if most - os.lstat(ut).st_mtime <= KOR_MP:
                continue   # olcsó előszűrés, a részfa bejárása előtt
            meret, friss = elem_adat(ut)
        except OSError:
            continue
        if most - friss <= KOR_MP:
            continue
        if claude and not (SESSION_NEV.match(nev) and halott_fn(nev)):
            ketes.append(rel)
            continue
        m = PID_NEV.match(nev)
        if not (m and pid_el(int(m.group(1)))):
            jeloltek.append((rel, meret))
    if ketes:
        kiir('Ideiglenes hely (%s): %d régi elem marad, mert a session folytatható vagy nem dönthető el: %s%s'
             % (mappa, len(ketes), ', '.join(ketes[:5]), ' …' if len(ketes) > 5 else ''))
    if not jeloltek:
        return []
    futok = (parancssor_fn or parancssorok)()
    if futok is None:
        kiir('FIGYELEM ideiglenes hely: a folyamatlista nem olvasható, nincs takarítás (%d jelölt).' % len(jeloltek))
        return []
    torolt, bajt, maradt = [], 0, 0
    for nev, meret in jeloltek:
        if os.path.basename(nev).lower() in futok:
            maradt += 1
            continue
        ut = os.path.join(mappa, nev)
        if not szaraz:
            uj = os.path.join(mappa, 'tmp_torles_%d_%s' % (os.getpid(), os.path.basename(nev)))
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
    elemek = {m: felmer(m) for m in MAPPAK if os.path.isdir(m)}
    nagyok = [(m, n, b) for m, e in elemek.items() for n, b in nagy_elemek(e)]
    for m, n, b in nagyok:
        print('HIBA     ideiglenes hely: %s' % nagy_uzenet(m, n, b))
    if args.kapu:
        if not nagyok:
            print('RENDBEN  ideiglenes hely: nincs nagy elem (%s)' % ', '.join(MAPPAK))
        return 1 if nagyok else 0
    print('C: szabad: %.1f GB' % (shutil.disk_usage(os.path.expanduser('~')).free / GB))
    for m, e in elemek.items():
        print('%s: %d elem, %d MB' % (m, len(e), sum(e.values()) // MB))
    print('Hely: %s' % kis_hely())
    return 0


if __name__ == '__main__':
    sys.exit(main())
