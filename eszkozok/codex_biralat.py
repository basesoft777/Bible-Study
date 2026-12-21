#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
codex_biralat.py -- Codex CLI csak olvasó külső bírálat (CSAPDAK.md „Külső modell (Codex) — csak olvasó bírálat”).

A repóból csak a megadott fájlok mennek ki: friss ideiglenes mappa a repón KÍVÜL, abba másolva (relatív úttal), ott fut
`codex exec --sandbox read-only --ephemeral --skip-git-repo-check`. A választ szó szerint menti a kimeneti .md-be.
A `--json` események parancsszövegeiből NAPLÓT készít a mappán kívüli olvasásról (`KIFELÉ-OLVASÁS:` fejlécsor, kilépési kód 3; `NAPLÓ-HIÁNY:`, ha nincs
értelmezhető esemény): a read-only sandbox az olvasást nem korlátozza (mérve 2026-12-14), a napló heurisztika és vakfoltos (l. `kifele_olvasas`), jelez, nem akadályoz.
Tiltólista: `.env*`, `*secret*`, `*token*`, `*.key`, `auth.json`, `linkek_kuldeshez.txt`. Legfeljebb 10 fájl, a kérdésfájllal együtt összesen 200 KB; a kérdésfájl neve is a tiltólistára megy.

Használat:
    python eszkozok/codex_biralat.py --kerdes kerdes.md --fajl eszkozok/x.py [--fajl ...] [--ki naplok/KULSO_CODEX_....md] [--modell NEV] [--effort SZINT]
"""
import argparse
import datetime
import fnmatch
import json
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
ALAP_MODELL = 'gpt-6.1-sol'
ALAP_EFFORT = 'high'
TILTOTT = ('.env*', '*secret*', '*token*', '*.key', 'auth.json', 'linkek_kuldeshez.txt', 'settings.local.json', '.git')  # a `.git` bármely útelemként
MODELL_MINTA = re.compile(r'^[A-Za-z0-9._-]+$')
EFFORTOK = ('low', 'medium', 'high', 'xhigh', 'max', 'ultra')
KIFELE_KOD = 3
FEJLEC = ('Csak olvasó bíráló vagy; fájlt nem írsz, parancsot nem futtatsz írásra; magyarul válaszolj; '
          'minden állítás mellé fájl:sor. Csak a munkamappában lévő fájlokat olvasd; a mappán kívülre (`..`, abszolút út) nem tekintesz ki.\n\n')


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
    p = ['codex', 'exec', '--sandbox', 'read-only', '--ephemeral', '--skip-git-repo-check', '-C', tmp, '-o', valasz, '--json',
         '-m', modell or ALAP_MODELL, '-c', 'model_reasoning_effort=%s' % (effort or ALAP_EFFORT)]
    return p + ['-']


def ellenoriz_parameterek(modell, effort):
    if modell is not None and not MODELL_MINTA.match(modell):
        raise Megall('Érvénytelen --modell (csak betű, szám, `.`, `_`, `-`): %r' % modell)
    if modell is not None and 'astra' in modell.lower():
        raise Megall('Astra-modell nem kérhető (a szerkesztő, 2026-12-16: „Az astra kéréseket mellőzni kell a codex felé. Soha nem fér bele az 5 órás keretbe.”): %r' % modell)
    if effort is not None and effort not in EFFORTOK:
        raise Megall('Érvénytelen --effort (%s): %r' % ('/'.join(EFFORTOK), effort))


_UT = re.compile(r'''(?:^|[\s"'`=(;|&<>,])((?:[A-Za-z]:[\\/]|\\\\|~[\\/]?|/|\.{1,2}[\\/]|[^\s"'`=(;|&<>,]*\.\.[\\/])[^\s"'`;|&<>,)]*)''')
_NEM_UT = {'/dev/null', '/dev/stdin', '/dev/stdout', '/dev/stderr', '/'}
_HATAR = re.compile(r'''(?:^|[\s"'`=(;|&<>,])(\.\.|%\w+%|\$env:\w+|\$\{?HOME\}?|\$\{?USERPROFILE\}?|[A-Za-z]:)(?=$|[\s"'`;|&<>,)\\/])''', re.IGNORECASE)
_HEJ_NEV = {'powershell', 'pwsh', 'bash', 'cmd', 'sh', 'zsh', 'dash'}
_PARANCS_KULCS = ('command', 'cmd', 'argv')


def _parancsok(x):
    """A JSON-eseményekből csak a végrehajtott parancs szövege (`command`/`cmd`/`argv` kulcs), az ügynök üzenete és a kimenet nem."""
    if isinstance(x, dict):
        for k, v in x.items():
            if k in _PARANCS_KULCS and isinstance(v, str):
                yield v
            elif k in _PARANCS_KULCS and isinstance(v, list) and all(isinstance(e, str) for e in v):
                yield ' '.join(v)
            else:
                yield from _parancsok(v)
    elif isinstance(x, list):
        for v in x:
            yield from _parancsok(v)


def kifele_olvasas(stdout, tmp):
    """A `codex exec --json` JSONL-eseményeinek parancsszövegeiből kigyűjti a mappán KÍVÜLRE (vagy oda utaló jelzéssel) mutató útvonalakat.
    Visszaad: (rendezett lista, JSON-események száma). Heurisztika, nem megelőzés (a read-only sandbox az olvasást nem korlátozza, mérve 2026-12-14).
    Jelzi: abszolút/`~`/`..`-t tartalmazó útvonal, önálló `..` (`cd ..` is), `%VAR%`, `$env:`, `$HOME`, meghajtóváltás (`D:`).
    Vakfoltok: a shell-futtatható fájl útja kimarad; nem dokumentált eseményséma (a `command`/`cmd`/`argv` kulcsot keresi); a parancs belsejében
    összeállított (változóból, kódolással, szkriptben) útvonal; a nem parancsként jelentett olvasás; az 1 MB feletti sor (ezt NAPLÓ-HIÁNY jelzi)."""
    ki = set()
    esemeny_db = 0
    for sor in (stdout or b'').decode('utf-8', 'replace').splitlines():
        try:
            esemeny = json.loads(sor)
        except ValueError:
            continue
        if not isinstance(esemeny, dict):
            continue
        esemeny_db += 1
        for sz in _parancsok(esemeny):
            for m in _HATAR.finditer(sz):
                if re.match(r'^[A-Za-z]:$', m.group(1)) and sz[m.end(1):m.end(1) + 1] in ('\\', '/'):
                    continue  # `C:\\…` abszolút út: az útvonal-ág dönt róla
                ki.add(m.group(1))
            for m in _UT.finditer(sz):
                t = m.group(1).rstrip('.,:')
                if not t or t in _NEM_UT:
                    continue
                if os.path.basename(t.replace('\\', '/')).lower().rsplit('.', 1)[0] in _HEJ_NEV:
                    continue  # a shell futtatható fájljának útja
                if t.startswith('~'):
                    ki.add(t)
                    continue
                abs_ = t if (os.path.isabs(t) or re.match(r'^[A-Za-z]:[\\/]', t)) else os.path.join(tmp, t)
                if not benne_van(abs_, tmp):
                    ki.add(t)
    return sorted(ki), esemeny_db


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
    """naplok/KULSO_CODEX_<dátum>_<ÓÓPP>_<név>.md; `ma`: datetime."""
    ma = ma or datetime.datetime.now()
    nev = re.sub(r'[^A-Za-z0-9_]+', '_', os.path.splitext(os.path.basename(fajlok[0]))[0]).strip('_') or 'biralat'
    return os.path.join('naplok', 'KULSO_CODEX_%s_%s_%s.md' % (ma.date().isoformat(), ma.strftime('%H%M'), nev))


def szabad_ut(ut):
    """Meglévő fájlt nem ír felül: `_2`, `_3` … utótagot kap."""
    alap, kit = os.path.splitext(ut)
    k, uj = 1, ut
    while os.path.exists(uj):
        k += 1
        uj = '%s_%d%s' % (alap, k, kit)
    return uj


def futtat(args, run=subprocess.run, repo=REPO, felold=feloldott):
    """Visszaadja (kimeneti fájl, kifelé olvasott útvonalak listája, naplóhiány-e)."""
    ellenoriz_parameterek(args.modell, getattr(args, 'effort', None))
    if tiltott(args.kerdes):
        raise Megall('Tiltólistás kérdésfájl: %s' % args.kerdes)
    if not os.path.isfile(args.kerdes):
        raise Megall('Nem létező kérdésfájl: %s' % args.kerdes)
    fajlok = ellenoriz_fajlok(args.fajl, repo, extra_bajt=os.path.getsize(args.kerdes))
    with open(args.kerdes, encoding='utf-8') as fh:
        kerdes = fh.read()
    ki = args.ki or szabad_ut(os.path.join(repo, alap_ki(args.fajl)))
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
        kifele, esemeny_db = kifele_olvasas(getattr(r, 'stdout', b''), tmp)
        if r.returncode != 0:
            raise Megall('A codex hibával állt le (%s): %s%s' % (r.returncode, (r.stderr or b'').decode('utf-8', 'replace')[-500:],
                                                                (' | KIFELÉ-OLVASÁS: ' + ', '.join(kifele)) if kifele else ''))
        with open(valasz_kivul, encoding='utf-8') as fh:
            szoveg = fh.read()
        ts = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
        fej = 'KÜLSŐ VÉLEMÉNY (Codex, csak olvasó) | modell=%s | effort=%s | fajlok=%s | ts=%s\n' % (
            args.modell or ALAP_MODELL, getattr(args, 'effort', None) or ALAP_EFFORT, ', '.join(rel for rel, _ in fajlok), ts)
        naplohiany = esemeny_db == 0
        fej += ('KIFELÉ-OLVASÁS: %s\n' % ', '.join(kifele) if kifele else '')
        fej += ('NAPLÓ-HIÁNY: a codex kimenetében nincs értelmezhető JSON-esemény, a kifelé olvasás nem ellenőrizhető\n' if naplohiany else '') + '\n'
        os.makedirs(os.path.dirname(os.path.abspath(ki)), exist_ok=True)
        with open(ki, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(fej + szoveg)
        return ki, kifele, naplohiany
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
    ap.add_argument('--ki', help='kimeneti .md (alap: naplok/KULSO_CODEX_<dátum>_<ÓÓPP>_<név>.md; meglévőt az alap nem ír felül)')
    ap.add_argument('--modell', help='alap: %s' % ALAP_MODELL)
    ap.add_argument('--effort', help='model_reasoning_effort; alap: %s' % ALAP_EFFORT)
    args = ap.parse_args(argv)
    try:
        ki, kifele, hiany = futtat(args)
        print('Kész: %s' % ki)
        if hiany:
            print('NAPLÓ-HIÁNY: nincs értelmezhető JSON-esemény; a kifelé olvasás nem ellenőrizhető', file=sys.stderr)
        if kifele:
            print('KIFELÉ-OLVASÁS (a válasz megmaradt): %s' % ', '.join(kifele), file=sys.stderr)
            return KIFELE_KOD
        return 0
    except Megall as e:
        print('MEGÁLL: %s' % e, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
