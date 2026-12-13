#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
folt_kapu.py -- F294 (FELADATOK #294): a folt-kapu (E49). Javítósor csak okhoz kötve, számlálóval igazolva.

A szabály (egy hely: `CSAPDAK.md` „Az ok javul, nem a lap”): generált vagy adathibát az okán javítunk (generátor,
tábla); javítósor csak okhoz kötve, számlálóval igazolva; laponkénti folt nincs.

Mit néz a kapu (base..head, a változott állapotra):
  1. a leltározott javítótáblákban (`LELTAR_TABLAK`) és kódbeli javítószótárakban (`kod_szotarak`) a base-hez képest
     ÚJ kulcsot (új sort, ill. új szótárkulcsot); a meglévő sor módosítása nem új sor;
  2. minden új kulcsnak sora kell az `adat/javitosor_ok.tsv`-ben (`tabla`, `kulcs`, `ok_id`);
  3. az ok az `adat/hibaokok.tsv`-ben áll, kitöltött számlálóval (`szamlalo`), `utana` értékkel és provenienciával;
  4. `egyedi` állapotú oknál a számláló `elotte` értéke legfeljebb az okhoz kötött javítósorok száma (a hiba máshol
     nem fordul elő: ez a feltétele annak, hogy egy-egy sor elég legyen);
  5. a két tábla sémája (SEMA 2.88, 2.89) a fej-állapotban mindig.
Hatály: a kapu merge-e utáni új sorok. A régi sorokat nem kell visszamenőleg bekötni (a base-ben már álló kulcs nem új).
A számlálót a kapu nem futtatja (lassú lehet); a `--futtat` kapcsoló lefuttatja, és az utolsó kiírt egész számot az
`utana` értékkel veti össze.

Használat:
    python eszkozok/folt_kapu.py                       # origin/main..HEAD
    python eszkozok/folt_kapu.py --alap <ref> [--fej <ref>]
    python eszkozok/folt_kapu.py --futtat [--minden]   # a számlálók futtatása (az új sorok okai, ill. minden ok)
    python eszkozok/folt_kapu.py --leltar              # a leltár kiírása
Kilépési kód: 0 rendben, 1 hiba, 2 használati vagy git-hiba.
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

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HIBAOKOK = 'adat/hibaokok.tsv'
JAVITOSOR_OK = 'adat/javitosor_ok.tsv'
HIBAOK_OSZLOPOK = ('ok_id', 'leiras', 'lanc_pont', 'szamlalo', 'elotte', 'utana', 'allapot', 'proveniencia')
JAVITOSOR_OSZLOPOK = ('tabla', 'kulcs', 'ok_id')
LANC_PONTOK = ('nyers', 'konverzio', 'tabla', 'generator')
ALLAPOTOK = ('nyitott', 'kesz', 'egyedi')
KULCS_ELVALASZTO = '|'

# A leltár (F294 1.): adattábla -> a sort azonosító kulcsoszlopok (a mai adaton egyediek, 2026-12-10 mérve).
# A prózajavítás (`adat/lap_javitasok.tsv`, /lap-javit) nem tartozik ide; a `Karoli_KH_javitott.tsv` generált nézet,
# a `jegyzet_leltar_kivetelek.tsv` folyamat-kivétel (jegyzetfájl), nem adat- vagy generált hiba javítása.
LELTAR_TABLAK = {
    'adat/szotar_hu_javitas.tsv': ('szotar', 'strong', 'kulcs', 'hibas_alak'),            # B78
    'adat/thayer_forras_javitas.tsv': ('strong', 'sorszam', 'tsv_poz'),
    'adat/bdb_forras_javitas.tsv': ('strong', 'sorszam', 'bdb_id', 'szo_sorszam', 'elofordulas', 'forras_alak'),
    'adat/bdb_igehely_javitas.tsv': ('strong', 'forras_hivatkozas'),
    'adat/lsj_forras_javitas.tsv': ('strong', 'tipus', 'perseus_kulcs'),
    'adat/lxx_strong_javitas.tsv': ('alak_norm', 'hibas_strong'),
    'adat/kiejtes_kivetelek.tsv': ('nyelv', 'alak'),
    'adat/kiejtes_heber_kivetelek.tsv': ('strong',),
    'konkordancia/Karoli_versmegfeleltetes_javitas.tsv': ('igehely_karoli', 'igehely_kjv'),
    'adat/sece_homonim_alsor.tsv': ('gorog_strong', 'heber_strong'),  # B81
    'adat/sece_javitas.tsv': ('strong', 'forras_alak'),  # B82 (a szotari.py `_SECE_JAVITAS` szótárából, F241-D20)
}
# Kódbeli javítószótárak: az `eszkozok/lapgen/` (a tesztek nélkül) modulszintű `*_JAVITAS*` / `*_KIVETEL*` nevű dict-,
# set- vagy frozenset-literálja; a tábla neve a javitosor_ok-ban `<fájl>:<név>`.
KOD_KONYVTAR = 'eszkozok/lapgen/'
KOD_NEV_RX = re.compile(r'^_?[A-Z0-9_]*(?:JAVITAS|KIVETEL)[A-Z0-9_]*$')
# Hívással épített kivételszótár: (fájl, szótárnév) -> a feltöltő függvény neve; a kulcsok a hívás 2. és további
# szöveg-argumentumai (`_k(tő, *alakok)`): a `karoli_szotari_alak` kivételei.
KOD_HIVASOS = {('eszkozok/szoto/hibrid.py', 'KIVETEL'): '_k'}
# A mintára illeszkedő, de nem adat- vagy generált hibát javító szótárak, indokkal.
KOD_KIZART = {
    ('eszkozok/lapgen/regresszio.py', 'HASH_OR_KIVETEL'): 'a hash-őr kivétel-listája (kapu-kivétel), nem hibajavítás',
}


# ----------------------------------------------------------------------------- git
def git(root, *args):
    try:
        return subprocess.check_output(['git'] + list(args), cwd=root, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return None


def fajl_refnel(root, ref, ut):
    """A fájl szövege a ref-nél (None, ha nincs); ref=None: a munkakönyvtár."""
    if ref is None:
        p = os.path.join(root, *ut.split('/'))
        if not os.path.exists(p):
            return None
        with open(p, encoding='utf-8') as f:
            return f.read()
    return git(root, 'show', '%s:%s' % (ref, ut))


def fajlok_refnel(root, ref, konyvtar):
    if ref is None:
        ki = []
        alap = os.path.join(root, *konyvtar.rstrip('/').split('/'))
        for d, _al, fs in os.walk(alap):
            for f in fs:
                ki.append(os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/'))
        return sorted(ki)
    return sorted(x for x in (git(root, 'ls-tree', '-r', '--name-only', ref, '--', konyvtar) or '').splitlines() if x)


# ----------------------------------------------------------------------------- TSV (split, nem csv)
def tsv_sorok(szoveg):
    """(fejléc, [(sorszám 1-alapú, mezők)]) a `#`-sorok és üres sorok nélkül."""
    fej, ki = None, []
    for n, sor in enumerate((szoveg or '').split('\n'), 1):
        sor = sor.rstrip('\r')
        if not sor.strip() or sor.startswith('#'):
            continue
        if fej is None:
            fej = sor.split('\t')
            continue
        ki.append((n, sor.split('\t')))
    return fej or [], ki


def tabla_kulcsai(szoveg, oszlopok):
    """{kulcs: első sorszám}; hiányzó kulcsoszlopnál ValueError."""
    fej, sorok = tsv_sorok(szoveg)
    if not fej:
        return {}
    hiany = [o for o in oszlopok if o not in fej]
    if hiany:
        raise ValueError('hiányzó kulcsoszlop: %s' % ', '.join(hiany))
    ix = [fej.index(o) for o in oszlopok]
    ki = {}
    for n, r in sorok:
        k = KULCS_ELVALASZTO.join(r[i].strip() if i < len(r) else '' for i in ix)
        ki.setdefault(k, n)
    return ki


# ----------------------------------------------------------------------------- kódbeli szótárak (AST)
def _kulcs_szoveg(node):
    try:
        v = ast.literal_eval(node)
    except (ValueError, SyntaxError, TypeError):
        return ast.unparse(node) if hasattr(ast, 'unparse') else ast.dump(node)
    if isinstance(v, tuple):
        return KULCS_ELVALASZTO.join(str(x) for x in v)
    return str(v)


def _literal_elemek(value):
    """A dict kulcsai, ill. a set/frozenset/set() elemei [(kulcs, sor)]; None, ha nem ilyen literál."""
    if isinstance(value, ast.Dict):
        return [(_kulcs_szoveg(k), k.lineno) for k in value.keys if k is not None]
    if isinstance(value, ast.Set):
        return [(_kulcs_szoveg(e), e.lineno) for e in value.elts]
    if (isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id in ('set', 'frozenset')
            and len(value.args) == 1 and isinstance(value.args[0], (ast.Set, ast.List, ast.Tuple))):
        return [(_kulcs_szoveg(e), e.lineno) for e in value.args[0].elts]
    if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id in ('set', 'frozenset', 'dict') \
            and not value.args and not value.keywords:
        return []
    return None


def modul_szotarai(forras, ut):
    """{szótárnév: {kulcs: sor}} egy modul szövegéből (modulszint)."""
    try:
        fa = ast.parse(forras or '')
    except SyntaxError:
        return {}
    ki = {}
    for st in fa.body:
        cel, ertek = None, None
        if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name):
            cel, ertek = st.targets[0].id, st.value
        elif isinstance(st, ast.AnnAssign) and isinstance(st.target, ast.Name) and st.value is not None:
            cel, ertek = st.target.id, st.value
        if cel is None or not KOD_NEV_RX.match(cel) or (ut, cel) in KOD_KIZART:
            continue
        elemek = _literal_elemek(ertek)
        if elemek is not None:
            ki[cel] = dict((k, n) for k, n in reversed(elemek))
    for (fajl, nev), fv in KOD_HIVASOS.items():
        if fajl != ut:
            continue
        kulcsok = {}
        for node in ast.walk(fa):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == fv:
                for a in node.args[1:]:
                    if isinstance(a, ast.Constant) and isinstance(a.value, str):
                        kulcsok.setdefault(a.value, a.lineno)
        ki[nev] = kulcsok
    return ki


def kod_szotarak(root, ref):
    """{'<fájl>:<név>': {kulcs: sor}} a ref-nél."""
    utak = [u for u in fajlok_refnel(root, ref, KOD_KONYVTAR)
            if u.endswith('.py') and '/tesztek/' not in u and not os.path.basename(u).startswith('teszt_')]
    utak += sorted({f for f, _n in KOD_HIVASOS})
    ki = {}
    for ut in utak:
        forras = fajl_refnel(root, ref, ut)
        if forras is None:
            continue
        for nev, kulcsok in modul_szotarai(forras, ut).items():
            ki['%s:%s' % (ut, nev)] = kulcsok
    return ki


def leltar_kulcsai(root, ref):
    """({tábla: {kulcs: sor}}, [hibaüzenet]) a teljes leltárra a ref-nél."""
    ki, hibak = {}, []
    for ut, oszlopok in LELTAR_TABLAK.items():
        try:
            ki[ut] = tabla_kulcsai(fajl_refnel(root, ref, ut), oszlopok)
        except ValueError as e:
            hibak.append((ut, 0, str(e)))
            ki[ut] = {}
    ki.update(kod_szotarak(root, ref))
    return ki, hibak


# ----------------------------------------------------------------------------- az ok-táblák
def _egesz(x):
    try:
        return int(x.strip())
    except (ValueError, AttributeError):
        return None


def ok_tablak(root, ref):
    """(okok {ok_id: dict + '_sor'}, kotesek {(tabla, kulcs): (ok_id, sor)}, kotott_db {ok_id: n}, hibák)."""
    hibak = []
    okok, kotesek, kotott_db = {}, {}, {}
    szoveg = fajl_refnel(root, ref, HIBAOKOK)
    if szoveg is None:
        hibak.append((HIBAOKOK, 0, 'hiányzik a hibaokok táblája (SEMA 2.88)'))
    else:
        fej, sorok = tsv_sorok(szoveg)
        if tuple(fej) != HIBAOK_OSZLOPOK:
            hibak.append((HIBAOKOK, 0, 'a fejléc eltér a várttól: %s' % '\t'.join(HIBAOK_OSZLOPOK)))
        else:
            for n, r in sorok:
                d = dict(zip(HIBAOK_OSZLOPOK, r + [''] * (len(HIBAOK_OSZLOPOK) - len(r))))
                d = {k: v.strip() for k, v in d.items()}
                d['_sor'] = n
                if not d['ok_id']:
                    hibak.append((HIBAOKOK, n, 'üres ok_id'))
                    continue
                if d['ok_id'] in okok:
                    hibak.append((HIBAOKOK, n, 'ismétlődő ok_id: %s' % d['ok_id']))
                if d['lanc_pont'] not in LANC_PONTOK:
                    hibak.append((HIBAOKOK, n, '%s: érvénytelen lanc_pont (%r; %s)' % (d['ok_id'], d['lanc_pont'], '|'.join(LANC_PONTOK))))
                if d['allapot'] not in ALLAPOTOK:
                    hibak.append((HIBAOKOK, n, '%s: érvénytelen allapot (%r; %s)' % (d['ok_id'], d['allapot'], '|'.join(ALLAPOTOK))))
                for o in ('elotte', 'utana'):
                    if d[o] and (_egesz(d[o]) is None or _egesz(d[o]) < 0):
                        hibak.append((HIBAOKOK, n, '%s: a(z) %s nem nemnegatív egész (%r)' % (d['ok_id'], o, d[o])))
                okok[d['ok_id']] = d
    szoveg = fajl_refnel(root, ref, JAVITOSOR_OK)
    if szoveg is None:
        hibak.append((JAVITOSOR_OK, 0, 'hiányzik a javítósor–ok kötőtábla (SEMA 2.89)'))
    else:
        fej, sorok = tsv_sorok(szoveg)
        if tuple(fej) != JAVITOSOR_OSZLOPOK:
            hibak.append((JAVITOSOR_OK, 0, 'a fejléc eltér a várttól: %s' % '\t'.join(JAVITOSOR_OSZLOPOK)))
        else:
            for n, r in sorok:
                tabla, kulcs, ok_id = (r + ['', '', ''])[:3]
                tabla, kulcs, ok_id = tabla.strip(), kulcs.strip(), ok_id.strip()
                if not (tabla and kulcs and ok_id):
                    hibak.append((JAVITOSOR_OK, n, 'üres mező (tabla, kulcs, ok_id mind kötelező)'))
                    continue
                if ok_id not in okok:
                    hibak.append((JAVITOSOR_OK, n, 'ismeretlen ok_id: %s (nincs sora a %s-ben)' % (ok_id, HIBAOKOK)))
                if tabla not in LELTAR_TABLAK and ':' not in tabla:
                    hibak.append((JAVITOSOR_OK, n, 'a tábla nincs a leltárban: %s' % tabla))
                if (tabla, kulcs) in kotesek:
                    hibak.append((JAVITOSOR_OK, n, 'ismétlődő kötés: %s / %s' % (tabla, kulcs)))
                kotesek[(tabla, kulcs)] = (ok_id, n)
                kotott_db[ok_id] = kotott_db.get(ok_id, 0) + 1
    return okok, kotesek, kotott_db, hibak


# ----------------------------------------------------------------------------- a kapu
def uj_kulcsok(root, alap, fej):
    """([(tábla, kulcs, sor a fejben)], hibák): a fejben álló, a base-ben nem álló kulcsok."""
    alap_k, h1 = leltar_kulcsai(root, alap)
    fej_k, h2 = leltar_kulcsai(root, fej)
    ki = []
    for tabla, kulcsok in sorted(fej_k.items()):
        regi = alap_k.get(tabla, {})
        for k, n in sorted(kulcsok.items(), key=lambda x: x[1]):
            if k not in regi:
                ki.append((tabla, k, n))
    return ki, h2


def ellenoriz(alap, fej, root=None):
    """[(fájl, sor, üzenet)] -- üres lista: rendben."""
    root = root or ROOT
    okok, kotesek, kotott_db, hibak = ok_tablak(root, fej)
    ujak, lh = uj_kulcsok(root, alap, fej)
    hibak = list(hibak) + list(lh)
    for tabla, kulcs, n in ujak:
        fajl = tabla.split(':', 1)[0]
        kotes = kotesek.get((tabla, kulcs))
        if kotes is None:
            hibak.append((fajl, n, 'új javítósor ok nélkül: %s / %s -- köss okhoz a %s-ben (tabla, kulcs, ok_id), az okot a %s-ben '
                          'számlálóval add meg; generált vagy adathibát az okán javíts (generátor, tábla), nem laponként (CSAPDAK '
                          '„Az ok javul, nem a lap”)' % (tabla, kulcs, JAVITOSOR_OK, HIBAOKOK)))
            continue
        ok_id = kotes[0]
        ok = okok.get(ok_id)
        if ok is None:
            continue    # az ismeretlen ok_id-t a táblahiba már jelenti
        hiany = [o for o in ('szamlalo', 'utana', 'proveniencia') if not ok[o]]
        if hiany:
            hibak.append((fajl, n, 'a(z) %s / %s javítósor oka (%s) hiányos: üres %s -- az ok összes előfordulását számláló '
                          'parancs és az utána mért szám kell' % (tabla, kulcs, ok_id, ', '.join(hiany))))
            continue
        if ok['allapot'] == 'egyedi':
            elotte = _egesz(ok['elotte'])
            db = kotott_db.get(ok_id, 0)
            if elotte is None:
                hibak.append((fajl, n, 'az egyedi ok (%s) `elotte` értéke üres: a számláló mérte előfordulásszám kell' % ok_id))
            elif elotte > db:
                hibak.append((fajl, n, 'az egyedi ok (%s) számlálója %d előfordulást mért, de csak %d javítósor kötött hozzá: '
                              'a hiba máshol is áll, nem egyedi -- javítsd az okán (generátor, tábla)' % (ok_id, elotte, db)))
    return hibak


def szamlalok_futtatasa(root, ok_idk, okok, idokorlat=1800):
    """[(ok_id, mért szám vagy None, üzenet)] -- a számláló utolsó kiírt egész száma, az `utana`-hoz mérve."""
    ki = []
    for ok_id in ok_idk:
        ok = okok.get(ok_id)
        if not ok or not ok['szamlalo']:
            ki.append((ok_id, None, 'nincs számláló'))
            continue
        try:
            p = subprocess.run(ok['szamlalo'], shell=True, cwd=root, capture_output=True, timeout=idokorlat,
                               env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        except subprocess.TimeoutExpired:
            ki.append((ok_id, None, 'időtúllépés (%d mp)' % idokorlat))
            continue
        kimenet = p.stdout.decode('utf-8', errors='replace')
        szamok = re.findall(r'-?\d+', kimenet)
        if p.returncode not in (0, 1) or not szamok:
            ki.append((ok_id, None, 'a számláló nem adott számot (kilépési kód %d)' % p.returncode))
            continue
        mert = int(szamok[-1])
        utana = _egesz(ok['utana'])
        ki.append((ok_id, mert, 'egyezik az utana értékkel' if mert == utana else 'ELTÉR: utana=%s' % ok['utana']))
    return ki


def main():
    ap = argparse.ArgumentParser(description='Folt-kapu (E49): javítósor csak okhoz kötve, számlálóval igazolva.')
    ap.add_argument('--alap', default=None, help='a base ref (alap: a merge-base az origin/main-nel)')
    ap.add_argument('--fej', default='HEAD', help='a fej ref (alap: HEAD; „-”: a munkakönyvtár)')
    ap.add_argument('--futtat', action='store_true', help='a számlálók futtatása és az utana értékkel összevetése')
    ap.add_argument('--minden', action='store_true', help='a --futtat minden okra (nem csak az új sorokéira)')
    ap.add_argument('--leltar', action='store_true', help='a leltár kiírása')
    a = ap.parse_args()
    fej = None if a.fej == '-' else a.fej
    if a.leltar:
        k, h = leltar_kulcsai(ROOT, fej)
        for tabla in sorted(k):
            print('%s\t%d kulcs' % (tabla, len(k[tabla])))
        for f, n, u in h:
            print('HIBA  %s:%d  %s' % (f, n, u))
        return 1 if h else 0
    alap = a.alap
    if alap is None:
        alap = (git(ROOT, 'merge-base', 'origin/main', 'HEAD') or '').strip()
        if not alap:
            print('HIBA: nincs merge-base az origin/main-nel; add meg: --alap <ref>', file=sys.stderr)
            return 2
    hibak = ellenoriz(alap, fej)
    for f, n, u in hibak:
        print('HIBA  %s:%d  %s' % (f, n, u))
    rc = 1 if hibak else 0
    if a.futtat:
        okok, kotesek, _db, _h = ok_tablak(ROOT, fej)
        if a.minden:
            idk = sorted(okok)
        else:
            ujak, _ = uj_kulcsok(ROOT, alap, fej)
            idk = sorted({kotesek[(t, k)][0] for t, k, _n in ujak if (t, k) in kotesek})
        for ok_id, mert, uz in szamlalok_futtatasa(ROOT, idk, okok):
            print('%s  %s: %s (%s)' % ('RENDBEN' if uz.startswith('egyezik') else 'HIBA', ok_id,
                                       '-' if mert is None else mert, uz))
            if not uz.startswith('egyezik'):
                rc = 1
    if rc == 0:
        print('RENDBEN  folt-kapu (E49): %s..%s' % (alap[:12], fej or 'munkakönyvtár'))
    return rc


if __name__ == '__main__':
    sys.exit(main())
