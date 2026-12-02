#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
jegyzet_leltar.py -- F251: a session-jegyzetmappákban maradt tartalmi fájlok leltára (a repón kívül élő mérés, felmérés, lista).

Miért: a 218c 2. gyökerének kész terve és több mérés a repón kívüli jegyzetmappában maradt, és az átadókból kiesett (IRANY
negyedik kivétel; a szerkesztő, 2026-12-01: „menjen / de ezeket a folyamatainba épitsük be”). A leltár minden integrátor- és
gazdacserénél fut (MUNKAMENET „Lépéshatári átadás”), és jelzi, ha egy tartalmi fájl kint maradt.

Mit néz: a jegyzetmappák (`side-session-notes/*/…`) `--tol` óta módosult `.md`, `.txt`, `.tsv`, `.json`, `.html`, `.py` fájljait.
Minden fájl egy osztályba kerül:
  * `repoban`  -- azonos nevű és azonos tartalmú (a sorvég és a döntés-/tételazonosító nem számít) fájl áll az alap (`origin/main`) fáján, a `naplok/`
                  alatt (oda kerül a másolat);
  * `eltero`   -- azonos nevű fájl áll ott, de a tartalma más (a jegyzet azóta változott, vagy csak a név általános):
                  a friss másolat a `naplok/`-ba megy, vagy kivétel;
  * `atado`    -- átadó vagy sorjegyzet (név szerint: `*atado*`, `*_SOR.md`): ezek a jegyzetmappában maradnak, a
                  tartalmuk a repóba a tervlépés-táblán (`adat/terv_lepesek.tsv`, `terv_bemenetek.tsv`) megy; a döntés- és
                  mérésfájl (pl. `INTEGRATOR_*_DONTESEK*`) nem átadó, az `kint`, ha nincs a repóban;
  * `kivetel`  -- az `adat/jegyzet_leltar_kivetelek.tsv` sora (a jegyzetgyökérhez képesti útvonal, indok): szándékosan kint marad;
  * `kint`     -- minden más: tartalmi fájl, amely nincs a repóban. Ezt kell a `naplok/`-ba másolni (törlés nélkül), vagy a
                  kivétel-táblába venni indokkal.

Mit NEM mér: a más néven bemásolt fájlt (név és tartalom együtt kell); a `--tol` előtt módosult fájlt; más kiterjesztést;
a titkot (a másolás előtt a CI titokkeresése és kézi átnézés kell).

CLI:
    python eszkozok/jegyzet_leltar.py [--gyoker <side-session-notes>] [--tol ÉÉÉÉ-HH-NN] [--alap origin/main] [--kapu] [--tsv]
A jegyzetgyökér alapból a `PARDES_JEGYZET_GYOKER` környezeti változó, különben a legutóbb módosult
`~/AppData/Local/Claude-Data/*/side-session-notes` (több találatnál kiírja, melyiket használja).
A még nem mergelt ágon `--alap HEAD`: a `naplok/`-ba már commitolt másolat ott számít.
Kilépési kód: 0 rendben (`--kapu` nélkül mindig), 1 `--kapu`-val, ha van `kint` vagy `eltero` fájl, 2 hívási hiba.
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
KITERJESZTESEK = ('.md', '.txt', '.tsv', '.json', '.html', '.py')
ATADO_MINTA = re.compile(r'(?i:atado)|_SOR\.md$')
OSZTALYOK = ('repoban', 'atado', 'kivetel', 'eltero', 'kint')
HIBAS_OSZTALYOK = ('kint', 'eltero')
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
    """{fájlnév: {blob-hash}} az alap fáján a `naplok/` alatt (oda kerül a jegyzet másolata; a repó más részén álló azonos
    nevű fájl nem számít). `-z`: az ékezetes név idézőjel nélkül jön."""
    p = subprocess.run(['git', 'ls-tree', '-r', '-z', alap, '--', 'naplok/'], cwd=ROOT, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE)
    if p.returncode != 0:
        raise RuntimeError('git ls-tree %s: %s' % (alap, p.stderr.decode('utf-8', 'replace').strip()))
    ki = {}
    for tetel in p.stdout.decode('utf-8', 'replace').split('\0'):
        if '\t' not in tetel:
            continue
        meta, ut = tetel.split('\t', 1)
        ki.setdefault(os.path.basename(ut), set()).add(meta.split()[2])
    return ki


# A repóba másolt jegyzetben a helyőrzőt a merge feloldja (E26, `helyorzo_atiras.py`): a döntés- és tételazonosító
# (`DT-F239a` ↔ `DT1011`, `N-F240a` ↔ `N249`) az összevetésben nem eltérés. A sehol nem definiált helyőrző kötőjele a
# másolatban nem törő kötőjel (U+2011, E26), ez sem eltérés.
AZONOSITO = re.compile(rb'(?<![A-Za-z0-9-])(?:DT|N)(?:-F[0-9]+[A-Za-z]*|[0-9]+)(?![A-Za-z0-9])')
NEM_TORO = '‑'.encode('utf-8')


def normal(tartalom):
    """Az összevetés alakja: LF sorvég, nem törő kötőjel helyett kötőjel, az azonosítók egy jelre cserélve."""
    return AZONOSITO.sub(b'#ID', tartalom.replace(b'\r\n', b'\n').replace(NEM_TORO, b'-'))


def blob_tartalom(sha, _tar={}):
    if sha not in _tar:
        p = subprocess.run(['git', 'cat-file', 'blob', sha], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        _tar[sha] = p.stdout if p.returncode == 0 else None
    return _tar[sha]


def osztalyoz(relut, repoban, kivetel, egyezik=None):
    """`repoban`: {név: {blob-hash}}; `egyezik`: a tartalom egyezik-e a repóbeli azonos nevű fájl valamelyikével (None: csak
    a név számít)."""
    fajlnev = relut.rsplit('/', 1)[-1]
    if relut in kivetel:
        return 'kivetel'
    if fajlnev in repoban:
        return 'eltero' if egyezik is False else 'repoban'
    if ATADO_MINTA.search(fajlnev):
        return 'atado'
    return 'kint'


def leltar(gyoker, tol, repoban, kivetel, tartalom_szerint=True):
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
            egyezik = None
            if tartalom_szerint and f in repoban and rel not in kivetel:
                with open(ut, 'rb') as fb:
                    sajat = normal(fb.read())
                egyezik = any(blob_tartalom(sha) is not None and normal(blob_tartalom(sha)) == sajat for sha in repoban[f])
            ki.append((osztalyoz(rel, repoban, kivetel, egyezik), st.st_size, rel))
    return sorted(ki, key=lambda s: s[2])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--gyoker', help='a jegyzetmappák gyökere (side-session-notes)')
    ap.add_argument('--tol', default=ALAP_TOL, help='csak az e nap óta módosult fájlok (ÉÉÉÉ-HH-NN)')
    ap.add_argument('--alap', default='origin/main', help='a repó fája, amelyben a fájlnevet keresi')
    ap.add_argument('--kapu', action='store_true', help='1-es kilépés, ha van `kint` vagy `eltero` fájl')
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
    db = {o: sum(1 for s in sorok if s[0] == o) for o in OSZTALYOK}
    if a.tsv:
        print('\t'.join(['osztaly', 'meret', 'utvonal']))
        for o, m, u in sorok:
            print('\t'.join([o, str(m), u]))
    else:
        for o, m, u in sorok:
            if o in HIBAS_OSZTALYOK:
                print('%-6s  %8d  %s' % (o.upper(), m, u))
    print('jegyzet-leltár (%s óta, %s): %d fájl — repóban %d, átadó %d, kivétel %d, eltérő %d, kint %d'
          % (a.tol, a.alap, len(sorok), db['repoban'], db['atado'], db['kivetel'], db['eltero'], db['kint']))
    hibas = db['kint'] + db['eltero']
    if hibas:
        print('A `kint` vagy `eltero` fájlt másold (frissen) a `naplok/`-ba (törlés nélkül), vagy vedd fel indokkal: %s'
              % KIVETEL_UT)
    return 1 if (a.kapu and hibas) else 0


if __name__ == '__main__':
    sys.exit(main())
