#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
codex_biralat.py -- Codex CLI csak olvasó külső bírálat (CSAPDAK.md „Külső modell (Codex) — csak olvasó bírálat”).

A repóból csak a megadott fájlok mennek ki: friss ideiglenes mappa a repón KÍVÜL, abba másolva (relatív úttal), ott fut
`codex exec --sandbox read-only --ephemeral --skip-git-repo-check`. A választ szó szerint menti a kimeneti .md-be.
Tiltólista: `.env*`, `*secret*`, `*token*`, `*.key`, `auth.json`, `linkek_kuldeshez.txt`. Legfeljebb 10 fájl, a kérdésfájllal együtt összesen 200 KB; a kérdésfájl neve is a tiltólistára megy.

Használat:
    python eszkozok/codex_biralat.py --kerdes kerdes.md --fajl eszkozok/x.py [--fajl ...] [--ki naplok/KULSO_CODEX_....md] [--modell NEV] [--effort SZINT]
"""
import argparse
import datetime
import fnmatch
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_FAJL = 10
MAX_BAJT = 200 * 1024
ALAP_MODELL = 'gpt-6.3-astra'
ALAP_EFFORT = 'high'
TILTOTT = ('.env*', '*secret*', '*token*', '*.key', 'auth.json', 'linkek_kuldeshez.txt')
FEJLEC = ('Csak olvasó bíráló vagy; fájlt nem írsz, parancsot nem futtatsz írásra; magyarul válaszolj; '
          'minden állítás mellé fájl:sor.\n\n')


class Megall(Exception):
    pass


def tiltott(rel):
    """True, ha az út bármely eleme a tiltólistára illik (kis-nagybetűtől függetlenül)."""
    for resz in re.split(r'[\\/]', rel):
        for minta in TILTOTT:
            if fnmatch.fnmatch(resz.lower(), minta):
                return True
    return False


def benne_van(ut, gyoker):
    """True, ha az út a gyökéren belül van (realpath, kis-nagybetű-független; más meghajtó = biztosan kívül)."""
    a = os.path.normcase(os.path.realpath(ut))
    g = os.path.normcase(os.path.realpath(gyoker))
    try:
        return os.path.commonpath([a, g]) == g
    except ValueError:  # más meghajtó
        return False


def ellenoriz_fajlok(fajlok, gyoker=REPO, extra_bajt=0):
    """Visszaadja a [(relatív út, abszolút út)] listát; szabálysértésnél Megall."""
    if not fajlok:
        raise Megall('Legalább egy --fajl kell.')
    if len(fajlok) > MAX_FAJL:
        raise Megall('Legfeljebb %d fájl adható meg (%d van).' % (MAX_FAJL, len(fajlok)))
    gy = os.path.realpath(gyoker)
    ki = []
    osszes = extra_bajt
    for f in fajlok:
        if os.path.isabs(f) or re.match(r'^[A-Za-z]:', f):
            raise Megall('Csak repó-relatív út adható meg: %s' % f)
        rel = os.path.normpath(f).replace('\\', '/')
        if rel.startswith('../') or rel == '..':
            raise Megall('Az út kilép a repóból: %s' % f)
        if tiltott(rel):
            raise Megall('Tiltólistás fájl (titok vagy bizalmas): %s' % f)
        abs_ = os.path.realpath(os.path.join(gy, rel))
        if not benne_van(abs_, gy):
            raise Megall('Az út kilép a repóból: %s' % f)
        if tiltott(os.path.relpath(abs_, gy)):
            raise Megall('Tiltólistás fájl (titok vagy bizalmas): %s' % f)
        if not os.path.isfile(abs_):
            raise Megall('Nem létező fájl: %s' % f)
        osszes += os.path.getsize(abs_)
        ki.append((rel, abs_))
    if osszes > MAX_BAJT:
        raise Megall('Az összméret %d bájt, a korlát %d bájt.' % (osszes, MAX_BAJT))
    return ki


def codex_parancs(tmp, valasz, modell=None, effort=None):
    """A codex exec parancssora; a kérdés a stdin-en megy (`-`). Alap: ALAP_MODELL, ALAP_EFFORT (a config.toml-hoz nem nyúlunk)."""
    p = ['codex', 'exec', '--sandbox', 'read-only', '--ephemeral', '--skip-git-repo-check', '-C', tmp, '-o', valasz,
         '-m', modell or ALAP_MODELL, '-c', 'model_reasoning_effort=%s' % (effort or ALAP_EFFORT)]
    return p + ['-']


def feloldott(parancs, which=shutil.which, platform=None, comspec=None):
    """A `codex` név feloldása futtatható argv-vé. Windowson az npm `.cmd` shimet listás argv-vel közvetlenül nem lehet hívni:
    a shim melletti node-belépési pontot hívjuk (`node …/@openai/codex/bin/codex.js`), ennek hiányában `[comspec, '/c', shim, …]`."""
    platform = platform or sys.platform
    kod = which('codex')
    if not kod:
        raise Megall('A `codex` nem található a PATH-on.')
    if platform == 'win32' and kod.lower().endswith(('.cmd', '.bat')):
        belepes = os.path.join(os.path.dirname(kod), 'node_modules', '@openai', 'codex', 'bin', 'codex.js')
        node = which('node')
        if node and os.path.isfile(belepes):
            return [node, belepes] + parancs[1:]
        return [comspec or os.environ.get('COMSPEC') or 'cmd.exe', '/c', kod] + parancs[1:]
    return [kod] + parancs[1:]


def alap_ki(fajlok, ma=None):
    nev = re.sub(r'[^A-Za-z0-9_]+', '_', os.path.splitext(os.path.basename(fajlok[0]))[0]).strip('_') or 'biralat'
    return os.path.join('naplok', 'KULSO_CODEX_%s_%s.md' % ((ma or datetime.date.today()).isoformat(), nev))


def futtat(args, run=subprocess.run, repo=REPO, felold=feloldott):
    if tiltott(os.path.basename(args.kerdes)):
        raise Megall('Tiltólistás kérdésfájl: %s' % args.kerdes)
    if not os.path.isfile(args.kerdes):
        raise Megall('Nem létező kérdésfájl: %s' % args.kerdes)
    fajlok = ellenoriz_fajlok(args.fajl, repo, extra_bajt=os.path.getsize(args.kerdes))
    with open(args.kerdes, encoding='utf-8') as fh:
        kerdes = fh.read()
    ki = args.ki or os.path.join(repo, alap_ki(args.fajl))
    tmp = tempfile.mkdtemp(prefix='codex_biralat_')
    valasz_kivul = os.path.join(tempfile.gettempdir(), os.path.basename(tmp) + '_valasz.txt')
    try:
        if benne_van(tmp, repo):
            raise Megall('Az ideiglenes mappa a repón belülre esne.')
        for rel, abs_ in fajlok:
            cel = os.path.join(tmp, rel)
            os.makedirs(os.path.dirname(cel), exist_ok=True)
            shutil.copyfile(abs_, cel)
        parancs = felold(codex_parancs(tmp, valasz_kivul, args.modell, getattr(args, 'effort', None)))
        r = run(parancs, input=(FEJLEC + kerdes).encode('utf-8'), capture_output=True, timeout=1800)
        if r.returncode != 0:
            raise Megall('A codex hibával állt le (%s): %s' % (r.returncode, (r.stderr or b'').decode('utf-8', 'replace')[-500:]))
        with open(valasz_kivul, encoding='utf-8') as fh:
            szoveg = fh.read()
        ts = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
        fej = 'KÜLSŐ VÉLEMÉNY (Codex, csak olvasó) | modell=%s | effort=%s | fajlok=%s | ts=%s\n\n' % (
            args.modell or ALAP_MODELL, getattr(args, 'effort', None) or ALAP_EFFORT, ', '.join(rel for rel, _ in fajlok), ts)
        os.makedirs(os.path.dirname(os.path.abspath(ki)), exist_ok=True)
        with open(ki, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(fej + szoveg)
        return ki
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
        try:
            os.remove(valasz_kivul)
        except OSError:
            pass


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[1])
    ap.add_argument('--kerdes', required=True, help='a bírálati kérdés (UTF-8 fájl)')
    ap.add_argument('--fajl', action='append', default=[], help='repó-relatív út (ismételhető)')
    ap.add_argument('--ki', help='kimeneti .md (alap: naplok/KULSO_CODEX_<dátum>_<név>.md)')
    ap.add_argument('--modell', help='alap: %s' % ALAP_MODELL)
    ap.add_argument('--effort', help='model_reasoning_effort; alap: %s' % ALAP_EFFORT)
    args = ap.parse_args(argv)
    try:
        print('Kész: %s' % futtat(args))
        return 0
    except Megall as e:
        print('MEGÁLL: %s' % e, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
