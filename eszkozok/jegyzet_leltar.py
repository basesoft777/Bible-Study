#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
jegyzet_leltar.py -- F251: a session-jegyzetmappákban maradt tartalmi fájlok leltára (a repón kívül élő mérés, felmérés, lista).

Miért: a 218c 2. gyökerének kész terve és több mérés a repón kívüli jegyzetmappában maradt, és az átadókból kiesett (IRANY
negyedik kivétel; a szerkesztő, 2026-12-01: „menjen / de ezeket a folyamatainba épitsük be”). A leltár minden integrátor- és
gazdacserénél fut (MUNKAMENET „Lépéshatári átadás”), és jelzi, ha egy tartalmi fájl kint maradt.

Mit néz: a jegyzetmappák (`side-session-notes/*/…`) `--tol` óta módosult `.md`, `.txt`, `.tsv`, `.json`, `.html` fájljait.
Minden fájl egy osztályba kerül:
  * `repoban`  -- azonos nevű fájl áll az alap (`origin/main`) fáján, a `naplok/` alatt (oda kerül a másolat);
  * `atado`    -- átadó vagy koordinációs jegyzet (név szerint: `*atado*`, `INTEGRATOR_*`, `*_SOR.md`): ezek a
                  jegyzetmappában maradnak, a tartalmuk a repóba a tervlépés-táblán (`adat/terv_lepesek.tsv`, `terv_bemenetek.tsv`) megy;
  * `kivetel`  -- az `adat/jegyzet_leltar_kivetelek.tsv` sora (a jegyzetgyökérhez képesti útvonal, indok): szándékosan kint marad;
  * `kint`     -- minden más: tartalmi fájl, amely nincs a repóban. Ezt kell a `naplok/`-ba másolni (törlés nélkül), vagy a
                  kivétel-táblába venni indokkal.

Mit NEM mér: tartalmat (a név egyezése elég, a tartalom eltérését nem látja); a `--tol` előtt módosult fájlt; a titkot (a
másolás előtt a CI titokkeresése és kézi átnézés kell).

CLI:
    python eszkozok/jegyzet_leltar.py [--gyoker <side-session-notes>] [--tol ÉÉÉÉ-HH-NN] [--alap origin/main] [--kapu] [--tsv]
A jegyzetgyökér alapból a `PARDES_JEGYZET_GYOKER` környezeti változó, különben a legutóbb módosult
`~/AppData/Local/Claude-Data/*/side-session-notes` (több találatnál kiírja, melyiket használja).
A még nem mergelt ágon `--alap HEAD`: a `naplok/`-ba már commitolt másolat ott számít.
Kilépési kód: 0 rendben (`--kapu` nélkül mindig), 1 `--kapu`-val, ha van `kint` fájl, 2 hívási hiba.
"""
import argparse
import datetime
import glob
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIVETEL_UT = 'adat/jegyzet_leltar_kivetelek.tsv'
KIVETEL_OSZLOPOK = ['fajl', 'ok']
KITERJESZTESEK = ('.md', '.txt', '.tsv', '.json', '.html')
ATADO_MINTA = re.compile(r'(?i:atado)|^INTEGRATOR_|_SOR\.md$')
ALAP_TOL = '2026-11-29'


def jegyzet_gyoker():
    k = os.environ.get('PARDES_JEGYZET_GYOKER')
    if k:
        return k
    talalat = glob.glob(os.path.join(os.path.expanduser('~'), 'AppData', 'Local', 'Claude-Data', '*', 'side-session-notes'))
    if not talalat:
        return None
    valasztott = max(talalat, key=os.path.getmtime)
    if len(talalat) > 1:
        print('jegyzetgyökér (%d közül a legutóbb módosult): %s' % (len(talalat), valasztott), file=sys.stderr)
    return valasztott


def kivetelek(gyoker=None):
    """{relatív útvonal: ok} az `adat/jegyzet_leltar_kivetelek.tsv`-ből; hibás fejléc vagy sor: ValueError."""
    ut = os.path.join(gyoker or ROOT, KIVETEL_UT)
    if not os.path.isfile(ut):
        return {}
    ki, fejlec = {}, None
    with open(ut, encoding='utf-8', newline='') as f:
        for i, s in enumerate(f.read().splitlines(), 1):
            if not s.strip() or s.startswith('#'):
                continue
            mezok = s.split('\t')
            if fejlec is None:
                if mezok != KIVETEL_OSZLOPOK:
                    raise ValueError('%s: a fejléc eltér (kell: %s)' % (KIVETEL_UT, '\t'.join(KIVETEL_OSZLOPOK)))
                fejlec = mezok
                continue
            if len(mezok) != 2 or not mezok[0].strip() or not mezok[1].strip():
                raise ValueError('%s %d. sor: két kitöltött mező kell (fajl, ok)' % (KIVETEL_UT, i))
            if '/' not in mezok[0]:
                raise ValueError('%s %d. sor: a `fajl` a jegyzetgyökérhez képesti útvonal (mappa/fájlnév), nem puszta név'
                                 % (KIVETEL_UT, i))
            ki[mezok[0]] = mezok[1]
    return ki


def repo_nevek(alap):
    """Az alap fáján a `naplok/` alatti fájlnevek (útvonal nélkül): a jegyzet másolata oda kerül; a repó más részén álló
    azonos nevű fájl (pl. egy `README.md`) nem számít."""
    p = subprocess.run(['git', 'ls-tree', '-r', '--name-only', alap, '--', 'naplok/'], cwd=ROOT, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode != 0:
        raise RuntimeError('git ls-tree %s: %s' % (alap, p.stderr.decode('utf-8', 'replace').strip()))
    return {os.path.basename(s) for s in p.stdout.decode('utf-8', 'replace').splitlines()}


def osztalyoz(relut, repoban, kivetel):
    fajlnev = relut.rsplit('/', 1)[-1]
    if fajlnev in repoban:
        return 'repoban'
    if relut in kivetel:
        return 'kivetel'
    if ATADO_MINTA.search(fajlnev):
        return 'atado'
    return 'kint'


def leltar(gyoker, tol, repoban, kivetel):
    """[(osztály, méret, relatív útvonal)] a `tol` (datetime) óta módosult jegyzetfájlokra, útvonal szerint rendezve."""
    hatar = tol.timestamp()
    ki = []
    for mappa, _, fajlok in os.walk(gyoker):
        for f in fajlok:
            if not f.lower().endswith(KITERJESZTESEK):
                continue
            ut = os.path.join(mappa, f)
            st = os.stat(ut)
            if st.st_mtime < hatar:
                continue
            rel = os.path.relpath(ut, gyoker).replace('\\', '/')
            ki.append((osztalyoz(rel, repoban, kivetel), st.st_size, rel))
    return sorted(ki, key=lambda s: s[2])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--gyoker', help='a jegyzetmappák gyökere (side-session-notes)')
    ap.add_argument('--tol', default=ALAP_TOL, help='csak az e nap óta módosult fájlok (ÉÉÉÉ-HH-NN)')
    ap.add_argument('--alap', default='origin/main', help='a repó fája, amelyben a fájlnevet keresi')
    ap.add_argument('--kapu', action='store_true', help='1-es kilépés, ha van `kint` fájl')
    ap.add_argument('--tsv', action='store_true', help='minden sor TSV-ben (osztaly, meret, utvonal)')
    a = ap.parse_args(argv)
    gyoker = a.gyoker or jegyzet_gyoker()
    if not gyoker or not os.path.isdir(gyoker):
        print('HIBA: a jegyzetgyökér nem található (--gyoker vagy PARDES_JEGYZET_GYOKER)', file=sys.stderr)
        return 2
    try:
        tol = datetime.datetime.strptime(a.tol, '%Y-%m-%d')
        kiv = kivetelek()
        repoban = repo_nevek(a.alap)
    except (ValueError, RuntimeError) as ex:
        print('HIBA: %s' % ex, file=sys.stderr)
        return 2
    sorok = leltar(gyoker, tol, repoban, kiv)
    db = {o: sum(1 for s in sorok if s[0] == o) for o in ('repoban', 'atado', 'kivetel', 'kint')}
    if a.tsv:
        print('\t'.join(['osztaly', 'meret', 'utvonal']))
        for o, m, u in sorok:
            print('\t'.join([o, str(m), u]))
    else:
        for o, m, u in sorok:
            if o == 'kint':
                print('KINT  %8d  %s' % (m, u))
    print('jegyzet-leltár (%s óta, %s): %d fájl — repóban %d, átadó %d, kivétel %d, kint %d'
          % (a.tol, a.alap, len(sorok), db['repoban'], db['atado'], db['kivetel'], db['kint']))
    if db['kint']:
        print('A `kint` fájlt másold a `naplok/`-ba (törlés nélkül), vagy vedd fel indokkal: %s' % KIVETEL_UT)
    return 1 if (a.kapu and db['kint']) else 0


if __name__ == '__main__':
    sys.exit(main())
