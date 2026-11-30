#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kis_kapuk.py -- F243: négy kis gépi kapu a PR diffjén (a szerkesztő, 2026-11-26: „Igen, a négyet”).

A `CLAUDE.md` karcsúsításakor (F243) a szöveges szabály mellé kapu került, hogy a szabály ne csak a mindig betöltött
szövegben éljen. Hatókör: az `--alap` és a `--fej` (alap: HEAD) közti diff; a már meglévő, nem érintett fájlokat nem nézi.

  K1 csv     HIBA  -- a változott (hozzáadott/módosított) `eszkozok/**/*.py` a `csv` modult importálja, és van olyan
                      `csv.reader` / `csv.writer` / `csv.DictReader` / `csv.DictWriter` hívása, amely nem kapja meg a
                      `quoting=csv.QUOTE_NONE` és a `quotechar=None` argumentumot (`CLAUDE.md` „TSV-olvasás”).
  K2 wrapper HIBA  -- a változott `eszkozok/**/*.py` futtatható szkript (modulszintű `if __name__ == '__main__':`), de
                      nem teszi rá a `sys.stdout`-ra és a `sys.stderr`-re is az UTF-8 wrappert
                      (`sys.stdout.reconfigure(encoding='utf-8')` vagy `sys.stdout = io.TextIOWrapper(..., encoding='utf-8')`,
                      ugyanígy `sys.stderr`; `CLAUDE.md` „Shell”).
  K3 proba   HIBA  -- a diff a `generalt_proba/` alatt fájlt töröl vagy onnan elmozgat (`CLAUDE.md` „Rétegek”: törölni tilos).
  K4 csomag  HIBA  -- a PR két vagy több brief `allapot` mezőjét viszi előre (csomag), és köztük van nem csomagolható
                      (`feladatok.py csomag`: `munka: ertelmezo`, vagy motívumfájlt író `folyamat`; KONTEXTUS K1).
  K6 idezet  HIBA  -- a PR által új vagy módosított döntéssor (`dontesek/uj/*.md`, `DONTESEK.md` diffben hozzáadott sora),
                      amely „szerkesztői döntés”-t mond, de nincs benne „…” (magyar idézőjeles) szó szerinti idézet
                      (`BRIEF_SABLON.md` „Új döntés és nyitott tétel”; a régi, nem változott sorokat nem nézi).
  K5 szint   JELZÉS -- a PR-ban előre vitt briefek ellenőrzési szintje (`feladatok.py szint`), a CI-összegzésbe.

Kivétel (K1, K2): a fájlban álló, önálló kommentsorként írt `# kis_kapuk: csv-kivetel <indok>` /
`# kis_kapuk: wrapper-kivetel <indok>` sor (sztringben vagy sor végén nem számít); az indok kötelező (pl. valódi, vesszős CSV olvasása; a modul nem szkript, de `__main__` blokkja csak öntesztet futtat).

Mit NEM mér: a nem változott fájlok régi sértését; a `csv` használatát az `eszkozok/` könyvtáron kívül; azt, hogy a
wrapper az importok után áll-e; a csomag tényleges párhuzamos futását; a szint szerinti ellenőrzés megtörténtét.

CLI (a repó gyökeréből):
    python eszkozok/ellenorzes/kis_kapuk.py --alap origin/main [--fej HEAD]
Kilépési kód: 0 rendben (a JELZÉS nem bukik), 1 van HIBA, 2 hívási hiba.
"""

import argparse
import ast
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CSV_HIVASOK = ('reader', 'writer', 'DictReader', 'DictWriter')
KIVETEL = re.compile(r'^[ \t]*#[ \t]*kis_kapuk:[ \t]*(csv|wrapper)-kivetel[ \t]+\S', re.MULTILINE)
BRIEF_NEV = re.compile(r'^F\d+_[\w]+_BRIEF\.md$')
ALLAPOT = re.compile(r'^allapot:\s*(\S+)', re.MULTILINE)


def git(*args, gyoker=None):
    p = subprocess.run(('git',) + args, cwd=gyoker or ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        raise RuntimeError('git %s: %s' % (' '.join(args), p.stderr.decode('utf-8', 'replace').strip()))
    return p.stdout.decode('utf-8', 'replace')


def valtozasok(alap, fej, gyoker=None):
    """[(státusz, régi út, új út)] a merge-base..fej diffből (átnevezés: R, a régi és az új út is)."""
    bazis = git('merge-base', alap, fej, gyoker=gyoker).strip() or alap
    ki = []
    for sor in git('diff', '--name-status', '-M', bazis, fej, gyoker=gyoker).splitlines():
        reszek = sor.split('\t')
        if not reszek or not reszek[0]:
            continue
        st = reszek[0][0]
        if st in ('R', 'C') and len(reszek) >= 3:
            ki.append((st, reszek[1], reszek[2]))
        elif len(reszek) >= 2:
            ki.append((st, reszek[1], reszek[1]))
    return bazis, ki


def _kivetel(szoveg, fajta):
    return any(m.group(1) == fajta for m in KIVETEL.finditer(szoveg))


def _kw(hivas, nev):
    for k in hivas.keywords:
        if k.arg == nev:
            return k.value
    return None


def csv_hibak(szoveg):
    """K1: a `quoting=csv.QUOTE_NONE, quotechar=None` nélküli csv-hívások sorai (üres: rendben)."""
    if _kivetel(szoveg, 'csv'):
        return []
    fa = ast.parse(szoveg)
    modul_nevek = set()      # `import csv` / `import csv as c`
    fuggveny_nevek = {}      # `from csv import reader as r` -> {'r': 'reader'}
    for x in ast.walk(fa):
        if isinstance(x, ast.Import):
            modul_nevek.update(a.asname or a.name for a in x.names if a.name == 'csv')
        elif isinstance(x, ast.ImportFrom) and x.module == 'csv':
            fuggveny_nevek.update({(a.asname or a.name): a.name for a in x.names})
    if not modul_nevek and not fuggveny_nevek:
        return []
    hibak = []
    for x in ast.walk(fa):
        if not isinstance(x, ast.Call):
            continue
        f = x.func
        nev = None
        if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id in modul_nevek:
            nev = f.attr
        elif isinstance(f, ast.Name) and f.id in fuggveny_nevek:
            nev = fuggveny_nevek[f.id]
        if nev not in CSV_HIVASOK:
            continue
        q = _kw(x, 'quoting')
        qc = _kw(x, 'quotechar')
        jo_q = isinstance(q, ast.Attribute) and q.attr == 'QUOTE_NONE'
        jo_qc = isinstance(qc, ast.Constant) and qc.value is None
        if not (jo_q and jo_qc):
            hibak.append(x.lineno)
    return hibak


def _sys_folyam(cel):
    """'stdout' / 'stderr', ha a cél `sys.stdout` / `sys.stderr`; különben None."""
    if isinstance(cel, ast.Attribute) and cel.attr in ('stdout', 'stderr') and isinstance(cel.value, ast.Name) \
            and cel.value.id == 'sys':
        return cel.attr
    return None


def _main_blokk(fa):
    """True, ha a modul szintjén áll `if __name__ == '__main__':` (bármelyik oldalon)."""
    for x in fa.body:
        if isinstance(x, ast.If) and isinstance(x.test, ast.Compare) and len(x.test.ops) == 1 \
                and isinstance(x.test.ops[0], ast.Eq):
            felek = [x.test.left] + list(x.test.comparators)
            if any(isinstance(f, ast.Name) and f.id == '__name__' for f in felek) \
                    and any(isinstance(f, ast.Constant) and f.value == '__main__' for f in felek):
                return True
    return False


def _utf8(hivas):
    e = _kw(hivas, 'encoding')
    if e is None and len(hivas.args) >= 2:
        e = hivas.args[1]
    return isinstance(e, ast.Constant) and isinstance(e.value, str) and e.value.lower().replace('_', '-') in ('utf-8', 'utf8')


def wrapper_hiba(szoveg):
    """K2: True, ha a szkript (modulszintű `if __name__ == '__main__':`) nem teszi rá a `sys.stdout`-ra és a
    `sys.stderr`-re is az UTF-8 wrappert."""
    if _kivetel(szoveg, 'wrapper'):
        return False
    fa = ast.parse(szoveg)
    if not _main_blokk(fa):
        return False
    van = set()
    for x in ast.walk(fa):
        if isinstance(x, ast.Call) and isinstance(x.func, ast.Attribute) and x.func.attr == 'reconfigure' \
                and _sys_folyam(x.func.value) and _utf8(x):
            van.add(_sys_folyam(x.func.value))
        if isinstance(x, ast.Assign) and isinstance(x.value, ast.Call) and _utf8(x.value):
            van.update(f for f in (_sys_folyam(c) for c in x.targets) if f)
    return van != {'stdout', 'stderr'}


def _brief_allapot(szoveg):
    if szoveg is None:
        return None
    m = ALLAPOT.search(szoveg.split('\n---', 1)[0] if szoveg.startswith('---') else szoveg[:2000])
    return m.group(1) if m else None


DONTES_SOR = re.compile(r'^\|\s*(?:DT-?F?\d+[a-z]*)\s*\|')
SZERKESZTOI = re.compile(r'szerkesztői\s+döntés(?!\s*\(az integrátor)', re.IGNORECASE)
IDEZET = re.compile(r'„[^”]+”')


def idezet_hibas(sor):
    """K6: True, ha a döntéssor „szerkesztői döntés”-t mond, de a formula UTÁN nincs benne „…” idézet. Az integrátori
    forrásformula („szerkesztői döntés (az integrátor, a felhasználó felhatalmazásával)”) nem szerkesztői mondat."""
    if not DONTES_SOR.match(sor):
        return False
    m = SZERKESZTOI.search(sor)
    return bool(m) and not IDEZET.search(sor, m.end())


def hozzaadott_dontessorok(bazis, fej, gyoker=None):
    """[(fájl, sor szövege)]: a `dontesek/uj/*.md` és a `DONTESEK.md` diffben hozzáadott döntéssorai."""
    diff = git('-c', 'core.quotePath=false', 'diff', '-U0', '--no-color', '--no-ext-diff',
               '--src-prefix=a/', '--dst-prefix=b/', bazis, fej, '--', 'DONTESEK.md', 'dontesek/uj', gyoker=gyoker)
    ki, fajl = [], None
    for sor in diff.splitlines():
        if sor.startswith('+++ '):
            fajl = sor[4:].strip()
            fajl = fajl[2:] if fajl.startswith('b/') else None
        elif sor.startswith('+') and fajl and DONTES_SOR.match(sor[1:]):
            ki.append((fajl, sor[1:]))
    return ki


def _git_show(ref, ut, gyoker=None):
    try:
        return git('show', '%s:%s' % (ref, ut), gyoker=gyoker)
    except RuntimeError:
        return None


def elore_vitt_briefek(bazis, fej, valt, gyoker=None):
    """K4/K5: a PR-ban előre vitt briefek: az `allapot` mezőjük változott, és az új érték nem `nem_indult`."""
    ki = []
    for st, regi, uj in valt:
        if st == 'D' or '/' in uj or not BRIEF_NEV.match(uj):
            continue
        elotte = _brief_allapot(_git_show(bazis, regi, gyoker)) if st != 'A' else None
        utana = _brief_allapot(_git_show(fej, uj, gyoker))
        if utana and utana != elotte and utana != 'nem_indult':
            ki.append(uj)
    return ki


def futtat(alap, fej='HEAD', gyoker=None):
    """(hibák, jelzések) listája: [(kód, fájl, üzenet)]."""
    gyoker = gyoker or ROOT
    bazis, valt = valtozasok(alap, fej, gyoker)
    hibak, jelzes = [], []
    for st, regi, uj in valt:
        if regi.startswith('generalt_proba/') and (st == 'D' or (st == 'R' and not uj.startswith('generalt_proba/'))):
            hibak.append(('K3', regi, 'a `generalt_proba/` verziózott könyvtár: törölni vagy kimozgatni tilos '
                                      '(CLAUDE.md „Rétegek”); a `--kimenet` próbák a repón kívülre mennek'))
        if st in ('A', 'M', 'R', 'C') and uj.startswith('eszkozok/') and uj.endswith('.py'):
            szoveg = _git_show(fej, uj, gyoker)
            if szoveg is None:
                continue
            try:
                csv_sorok = csv_hibak(szoveg)
                wr = wrapper_hiba(szoveg)
            except SyntaxError as exc:
                hibak.append(('K1', uj, 'nem elemezhető Python (%s)' % exc))
                continue
            for s in csv_sorok:
                hibak.append(('K1', '%s:%d' % (uj, s), 'csv-hívás `quoting=csv.QUOTE_NONE, quotechar=None` nélkül: a '
                                                        'TSV-t `split(\'\\t\')` / `\'\\t\'.join()` olvassa és írja (CLAUDE.md '
                                                        '„TSV-olvasás”); valódi CSV-nél `# kis_kapuk: csv-kivetel <indok>`'))
            if wr:
                hibak.append(('K2', uj, 'a szkriptből hiányzik az UTF-8 wrapper: a docstring és az importblokk után '
                                        '`sys.stdout.reconfigure(encoding=\'utf-8\')` és `sys.stderr.reconfigure(...)` '
                                        '(CLAUDE.md „Shell”, minta: CSAPDAK.md)'))
    for fajl, sor in hozzaadott_dontessorok(bazis, fej, gyoker):
        if idezet_hibas(sor):
            hibak.append(('K6', fajl, 'a döntéssor „szerkesztői döntés”-t mond, de nincs benne „…” szó szerinti idézet: %s '
                                      '(BRIEF_SABLON.md „Új döntés és nyitott tétel”)' % sor[:60].strip()))
    briefek = elore_vitt_briefek(bazis, fej, valt, gyoker)
    if briefek:
        sys.path.insert(0, os.path.join(gyoker, 'eszkozok'))
        import feladatok as FK
        by = {b.fajl: b for b in FK.briefek_beolvas(gyoker)}
        for nev in briefek:
            b = by.get(nev)
            if b is None:
                continue
            szint, korok, ok = FK.ellenorzesi_szint(b)
            jelzes.append(('K5', nev, 'ellenőrzési szint: %s (%d kör; %s)' % (szint, korok, ok)))
        if len(briefek) >= 2:
            for nev in briefek:
                b = by.get(nev)
                ok = FK.csomag_hiba(b) if b is not None else None
                if ok:
                    hibak.append(('K4', nev, 'a PR %d briefet visz előre (csomag), de ez nem csomagolható: %s '
                                             '(MUNKAMENET „Kontextus-őrzés”, K1)' % (len(briefek), ok)))
    return hibak, jelzes


def main(argv=None):
    p = argparse.ArgumentParser(description='F243: kis kapuk a PR diffjén')
    p.add_argument('--alap', required=True, help='az alap ref (PR-ban a main csúcsa); a merge-base-től mér')
    p.add_argument('--fej', default='HEAD')
    a = p.parse_args(argv)
    try:
        hibak, jelzes = futtat(a.alap, a.fej)
    except RuntimeError as exc:
        print('HIBA: %s' % exc, file=sys.stderr)
        return 2
    for kod, fajl, uz in jelzes:
        print('JELZÉS  %s  %s  %s' % (kod, fajl, uz))
    for kod, fajl, uz in hibak:
        print('HIBA    %s  %s  %s' % (kod, fajl, uz))
    print('kis_kapuk: %d HIBA, %d JELZÉS' % (len(hibak), len(jelzes)))
    return 1 if hibak else 0


if __name__ == '__main__':
    sys.exit(main())
