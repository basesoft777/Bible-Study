#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lapgen_terkep.py -- F250: a lapgenerátor (`eszkozok/lapgen/`) gépi modultérképe.

A generátor-gazda induláskor ezt olvassa, a kódot csak célzottan (`MUNKAMENET.md` „Generátor-tények”). A kimenet
(`eszkozok/lapgen/TERKEP.md`) generált: kézzel nem szerkeszthető, a CI E46 kapuja újragenerálja és összeveti.

Forrás: a modulok AST-je (docstring, nyilvános függvény és osztály, belső import, string-konstansok) és az
`adat/lapgen_sablonok.tsv` (`kulcs`, `szakasz`). A lapszakaszok rendje a `szakaszok.py` `SzakaszLeiro(...)`
hívásaiból, a bekötésük a `bekotes.py` `rend.bekot(...)` hívásaiból jön.

Mit ad modulonként: réteg (a könyvtár: bemenet / számítás / megjelenítés / egyéb), a docstring első mondata, a
nyilvános nevek, a belső importok, a használt sablonkulcsok csoportonként (a kulcs első két tagja), és a kulcsok
`szakasz` mezőjéből kiolvasható lapszakaszok. A végén fordított mutató: kulcscsoport → modul:függvény, lapszakasz →
modulok.

Mit NEM mér: a dinamikusan, változóból összerakott kulcsot (csak a string-konstansként álló teljes kulcsot és a
pontra végződő vagy `ny.kulcs()`-ba adott előtagot ismeri fel); a hívási gráfot; a sorok számát (szándékosan: a
függvénytörzs szerkesztése ne avassa el a térképet).

CLI (a repó gyökeréből):
    python eszkozok/lapgen_terkep.py              a térkép a kimenetre
    python eszkozok/lapgen_terkep.py --ir         a térkép újraírása (eszkozok/lapgen/TERKEP.md)
    python eszkozok/lapgen_terkep.py --ellenoriz  0: naprakész, 1: eltér (a javító parancsot kiírja)
    --gyoker DIR    más munkapéldány kódján (pl. egy másik ág ideiglenes checkoutja); --meret: méret a stderr-re
"""

import argparse
import ast
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSOMAG = 'eszkozok/lapgen'
SABLONOK = 'adat/lapgen_sablonok.tsv'
KIMENET = 'eszkozok/lapgen/TERKEP.md'
PARANCS = 'python eszkozok/lapgen_terkep.py --ir'
RETEGEK = (('bemenet', 'bemenet'), ('szamitas', 'számítás'), ('megjelenites', 'megjelenítés'))
TESZTEK = 'tesztek'
DOCSTRING_MAX = 170
HELYORZO = re.compile(r'\b(?:DT|N)-F\d+[a-z]*\b')


# ---------------------------------------------------------------------------
# beolvasás
# ---------------------------------------------------------------------------

def sablon_kulcsok(gyoker):
    """kulcs -> szakasz a sablontáblából (`split('\\t')`; a `#` kezdetű sorok megjegyzések)."""
    ut = os.path.join(gyoker, *SABLONOK.split('/'))
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = [s.rstrip('\r\n') for s in f if s.strip() and not s.startswith('#')]
    fej = sorok[0].split('\t')
    ik, isz = fej.index('kulcs'), fej.index('szakasz')
    ki = {}
    for s in sorok[1:]:
        m = s.split('\t')
        ki[m[ik]] = m[isz] if len(m) > isz else ''
    return ki


def modulok(gyoker):
    """(relatív út a csomagon belül, '/'-rel) listája, rendezve; a TERKEP.md-t és a nem .py fájlt kihagyja."""
    alap = os.path.join(gyoker, *CSOMAG.split('/'))
    ki = []
    for d, alk, fajlok in os.walk(alap):
        alk[:] = sorted(a for a in alk if a != '__pycache__')
        for f in fajlok:
            if f.endswith('.py'):
                ki.append(os.path.relpath(os.path.join(d, f), alap).replace(os.sep, '/'))
    return sorted(ki)


def modulnev(rel):
    """'megjelenites/md/kizart.py' -> 'lapgen.megjelenites.md.kizart'; '__init__.py' -> a csomag."""
    reszek = rel[:-3].split('/')
    if reszek[-1] == '__init__':
        reszek = reszek[:-1]
    return '.'.join(['lapgen'] + reszek)


def rovid(modnev):
    """'lapgen.megjelenites.md.kizart' -> 'md/kizart'; 'lapgen.szamitas.kizart' -> 'szamitas/kizart'."""
    if modnev == 'lapgen':
        return 'lapgen'
    r = modnev[len('lapgen.'):].replace('.', '/')
    return r[len('megjelenites/'):] if r.startswith('megjelenites/md') else r


def _helyorzo_nelkul(s):
    """A döntés- és tétel-helyőrzőt (`DT-F218d`, `N-F12a`) hordozó zárójeles rész kimarad: a térkép nem hivatkozhat
    helyőrzőre (E26; a számkiosztó a térképet nem frissítené a kóddal együtt). A zárójelen kívüli helyőrző `…`-ra vált."""
    ki, i = [], 0
    while i < len(s):
        if s[i] == '(':
            mely, j = 0, i
            while j < len(s):
                mely += {'(': 1, ')': -1}.get(s[j], 0)
                if mely == 0:
                    break
                j += 1
            resz = s[i:j + 1]
            if HELYORZO.search(resz):
                while ki and ki[-1] == ' ':
                    ki.pop()
                i = j + 1
                continue
            ki.append(resz)
            i = j + 1
            continue
        ki.append(s[i])
        i += 1
    return HELYORZO.sub('…', ''.join(ki))


def elso_mondat(doc):
    if not doc:
        return ''
    bek = ' '.join(doc.strip().split('\n\n', 1)[0].split())
    if bek.startswith('lapgen') and ' — ' in bek[:80]:
        bek = bek.split(' — ', 1)[1]
    for i, c in enumerate(bek):
        if c == '.' and (i + 1 == len(bek) or bek[i + 1] == ' ') and i > 0 and not bek[i - 1].isdigit() \
                and not bek[max(0, i - 3):i].endswith(('pl', 'ill', 'vö', 'stb')) \
                and (i + 2 >= len(bek) or bek[i + 2].isupper() or bek[i + 2] in '(„`*'):
            bek = bek[:i + 1]
            break
    bek = _helyorzo_nelkul(bek)
    if len(bek) > DOCSTRING_MAX:
        bek = bek[:DOCSTRING_MAX - 1].rstrip() + '…'
    return bek


# ---------------------------------------------------------------------------
# egy modul elemzése
# ---------------------------------------------------------------------------

class Modul:
    def __init__(self, rel):
        self.rel = rel
        self.nev = modulnev(rel)
        self.doc = ''
        self.nyilvanos = []
        self.importok = set()      # belső modulnevek
        self.aliasok = {}          # helyi név -> modulnév (a bekotes.py feloldásához)
        self.konstansok = {}       # modulszintű NEV = 'str'
        self.kulcsok = {}          # kulcs vagy 'elotag.*' -> {függvény}
        self.fa = None


def _belso_import(node, sajat, letezo):
    """Az import belső moduljai (lapgen.*), alias -> modul párokkal."""
    ki = []
    if isinstance(node, ast.Import):
        for a in node.names:
            if a.name == 'lapgen' or a.name.startswith('lapgen.'):
                ki.append((a.asname or a.name.split('.')[0], a.name))
    elif isinstance(node, ast.ImportFrom):
        if node.level:
            alap = sajat.split('.')
            alap = alap[:len(alap) - node.level + (1 if sajat_csomag(sajat, letezo) else 0)]
            mod = '.'.join(alap + ([node.module] if node.module else []))
        else:
            mod = node.module or ''
        if not (mod == 'lapgen' or mod.startswith('lapgen.')):
            return ki
        for a in node.names:
            teljes = mod + '.' + a.name
            ki.append((a.asname or a.name, teljes if teljes in letezo else mod))
    return ki


def sajat_csomag(nev, letezo):
    return any(m.startswith(nev + '.') for m in letezo)


KULCS_HIVASOK = ('s', 'kulcs')   # ny.s(kulcs, ...), ny.kulcs(elotag, ...)


def _stringek(fa):
    """(string, kulcshívás-e) párok: kulcshívás a `.s(...)` / `.kulcs(...)` első argumentuma."""
    hivasban = set()
    for n in ast.walk(fa):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in KULCS_HIVASOK and n.args \
                and isinstance(n.args[0], ast.Constant):
            hivasban.add(id(n.args[0]))
    for n in ast.walk(fa):
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            yield n.value, id(n) in hivasban


def _kulcs_jelolt(s, kulcsok, elotagok, hivasban=False):
    """A string sablonkulcs (teljes) vagy kulcs-előtag ('x.y' vagy 'x.y.'); különben None. A pont nélküli string
    (`szam`, `cim`) csak kulcshívás első argumentumaként számít: máshol hétköznapi szó (regex-csoport, paraméternév)."""
    if not s or ' ' in s:
        return None
    if '.' not in s and not hivasban:
        return None
    if s in kulcsok:
        return s
    e = s if s.endswith('.') else s + '.'
    if e in elotagok:
        return e + '*'
    return None


def elemez(gyoker, rel, letezo, kulcsok, elotagok):
    m = Modul(rel)
    ut = os.path.join(gyoker, *CSOMAG.split('/'), *rel.split('/'))
    with open(ut, encoding='utf-8') as f:
        fa = ast.parse(f.read(), filename=rel)
    m.fa = fa
    m.doc = elso_mondat(ast.get_docstring(fa))
    for node in fa.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and not node.name.startswith('_'):
            m.nyilvanos.append(node.name + ('' if isinstance(node, ast.ClassDef) else '()'))
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    m.konstansok[t.id] = node.value.value
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Tuple):
            for t in node.targets:
                if isinstance(t, ast.Tuple):
                    for c, v in zip(t.elts, node.value.elts):
                        if isinstance(c, ast.Name) and isinstance(v, ast.Name):
                            m.konstansok[c.id] = ('=', v.id)
                        elif isinstance(c, ast.Name) and isinstance(v, ast.Constant) and isinstance(v.value, str):
                            m.konstansok[c.id] = v.value
    for node in ast.walk(fa):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias, mod in _belso_import(node, m.nev, letezo):
                if mod != m.nev:
                    m.importok.add(mod)
                    m.aliasok[alias] = mod
    # kulcsok: a legfelső szintű def/class alatt annak nevével, máshol „(modul)”
    for node in fa.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            hely = [(node.name, node)]
        elif isinstance(node, ast.ClassDef):
            hely = [('%s.%s' % (node.name, n.name), n) for n in node.body
                    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
            hely.append((node.name, ast.Module(body=[n for n in node.body if not isinstance(
                n, (ast.FunctionDef, ast.AsyncFunctionDef))], type_ignores=[])))
        else:
            hely = [('(modul)', node)]
        for fnev, fa_resz in hely:
            for s, hivasban in _stringek(fa_resz):
                k = _kulcs_jelolt(s, kulcsok, elotagok, hivasban)
                if k:
                    m.kulcsok.setdefault(k, set()).add(fnev)
    return m


# ---------------------------------------------------------------------------
# lapszakaszok: szakaszok.py rendje + bekotes.py
# ---------------------------------------------------------------------------

def szakaszrend(mods):
    """[(azonosito, sorszam vagy None, alresz)] a `SzakaszLeiro(...)` hívások sorrendjében."""
    sz = mods.get('lapgen.szakaszok')
    ki, n = [], 0
    if sz is None:
        return ki
    for node in ast.walk(sz.fa):
        if isinstance(node, ast.FunctionDef) and node.name == '_rend':
            for c in ast.walk(node):
                if isinstance(c, ast.Call) and getattr(c.func, 'id', None) == 'SzakaszLeiro' and len(c.args) >= 2 \
                        and isinstance(c.args[0], ast.Constant):
                    szamozott = isinstance(c.args[1], ast.Constant) and c.args[1].value is True
                    alresz = next((k.value.value for k in c.keywords if k.arg == 'alresz'
                                   and isinstance(k.value, ast.Constant)), None)
                    if szamozott:
                        n += 1
                    ki.append((c.args[0].value, n if szamozott else None, alresz))
    return ki


def _konstans(mods, modnev, nev, mely=0):
    m = mods.get(modnev)
    if m is None or mely > 3:
        return None
    v = m.konstansok.get(nev)
    if isinstance(v, tuple):
        return _konstans(mods, modnev, v[1], mely + 1)
    if v is None and nev in m.aliasok:
        # importált név: `from X import NEV` -> az aliasok szerint X (ha NEV nem modul)
        mod = m.aliasok[nev]
        if mod in mods and not mod.endswith('.' + nev):
            return _konstans(mods, mod, nev, mely + 1)
    return v


def bekotesek(mods):
    """azonosito -> {'szamit': 'modul.fv', 'megjelenit': ..., 'kapu': ...} a `bekotes.py`-ból."""
    b = mods.get('lapgen.bekotes')
    ki = {}
    if b is None:
        return ki

    def felold(expr):
        if isinstance(expr, ast.Attribute) and isinstance(expr.value, ast.Name):
            mod = b.aliasok.get(expr.value.id)
            if mod:
                return mod, expr.attr
        return None

    for c in ast.walk(b.fa):
        if not (isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and c.func.attr == 'bekot'):
            continue
        args = list(c.args)
        if len(args) < 3:
            continue
        az = felold(args[0])
        azon = _konstans(mods, az[0], az[1]) if az else (args[0].value if isinstance(args[0], ast.Constant) else None)
        if azon is None:
            continue
        rekord = {}
        for nev, expr in (('szamit', args[1]), ('megjelenit', args[2])):
            f = felold(expr)
            if f:
                rekord[nev] = '%s.%s' % (rovid(f[0]), f[1])
        for k in c.keywords:
            if k.arg == 'kapu':
                f = felold(k.value)
                if f:
                    rekord['kapu'] = '%s.%s' % (rovid(f[0]), f[1])
        ki[azon] = rekord
    return ki


# ---------------------------------------------------------------------------
# kimenet
# ---------------------------------------------------------------------------

def reteg(rel):
    if rel.startswith(TESZTEK + '/'):
        return 'teszt'
    for konyvtar, nev in RETEGEK:
        if rel.startswith(konyvtar + '/'):
            return nev
    return 'egyéb'


def csoport(k):
    """A kulcscsoport: az első két tag (`k3.okok.fejlec.ok` -> `k3.okok`); az előtag-jelölt marad, ahogy van."""
    if k.endswith('*'):
        return k
    r = k.split('.')
    return '.'.join(r[:2])


def csoportok_szama(kulcsok):
    db = {}
    for k in kulcsok:
        db.setdefault(csoport(k), set()).add(k)
    return db


def terkep(gyoker=ROOT):
    kulcsok = sablon_kulcsok(gyoker)
    elotagok = set()
    for k in kulcsok:
        r = k.split('.')
        for i in range(1, len(r)):
            elotagok.add('.'.join(r[:i]) + '.')
    rel_lista = modulok(gyoker)
    letezo = {modulnev(r) for r in rel_lista}
    mods = {}
    for rel in rel_lista:
        m = elemez(gyoker, rel, letezo, kulcsok, elotagok)
        mods[m.nev] = m
    rend = szakaszrend(mods)
    bek = bekotesek(mods)

    hivatkozott = set()
    for m in mods.values():
        for k in m.kulcsok:
            if k.endswith('*'):
                hivatkozott.update(x for x in kulcsok if x.startswith(k[:-1]))
            else:
                hivatkozott.add(k)

    ki = ['# GENERÁLT: `%s` — kézzel ne szerkeszd; kapu: E46 (CI). Forrás: `%s/**/*.py` (AST), `%s`.'
          % (PARANCS, CSOMAG, SABLONOK),
          '',
          '# A lapgenerátor modultérképe',
          '',
          '**Munkamegosztás** (DT1064 (3), DT1067; a szerkesztő, 2026-12-06: „Igen, írd be”): a generátor kódját a tervező gazda tervezi és ellenőrzi, a kódot az ő terve szerint olcsó alágens írja; más session vagy alágens a generátor kódjához csak a gazda tervlépése szerint nyúl (`adat/terv_lepesek.tsv`, `naplok/F241_IRANYITAS.md`), saját tervet nem kezd.',
          '',
          '%d modul (ebből %d teszt); %d sablonkulcs, ebből a kódban konstansként vagy előtaggal elérve %d. '
          'Jelölés: `ny` nyilvános nevek, `imp` belső importok, `kulcs` sablonkulcs-csoport (db), `→sz` a kulcsok '
          '`szakasz` mezője. Az `md/` = `megjelenites/md/`.'
          % (len(mods), sum(1 for r in rel_lista if reteg(r) == 'teszt'), len(kulcsok), len(hivatkozott & set(kulcsok))),
          '',
          '## Lapszakaszok (szakaszok.py rendje, bekotes.py)',
          '',
          '| # | azonosító | számít | megjelenít | kapu |',
          '|---|---|---|---|---|']
    for azon, szam, alresz in rend:
        r = bek.get(azon, {})
        jel = str(szam) if szam is not None else ('↳' + alresz if alresz else '–')
        ki.append('| %s | %s | %s | %s | %s |' % (jel, azon, r.get('szamit', 'nincs kész'), r.get('megjelenit', '–'),
                                                  r.get('kapu', '')))

    retegrend = ('egyéb', 'bemenet', 'számítás', 'megjelenítés')
    for rnev in retegrend:
        ki += ['', '## Réteg: %s' % rnev, '']
        for rel in rel_lista:
            if reteg(rel) != rnev:
                continue
            m = mods[modulnev(rel)]
            sor = '- **%s**' % rovid(m.nev) if not rel.endswith('__init__.py') else '- **%s/__init__**' % (
                rovid(m.nev) if m.nev != 'lapgen' else 'lapgen')
            if m.doc:
                sor += ' — ' + m.doc
            reszek = []
            if m.nyilvanos:
                reszek.append('ny: ' + ', '.join(m.nyilvanos))
            if m.importok:
                reszek.append('imp: ' + ', '.join(sorted(rovid(i) for i in m.importok)))
            if m.kulcsok:
                db = {}
                for k in m.kulcsok:
                    db.setdefault(k if k.endswith('*') else k.split('.')[0], set()).add(k)
                reszek.append('kulcs: ' + ', '.join('%s(%d)' % (c, len(v)) if not c.endswith('*') else c
                                                    for c, v in sorted(db.items())))
                szk = sorted({kulcsok[k] for k in m.kulcsok if k in kulcsok and kulcsok[k] not in ('', '-')},
                             key=_szakasz_rend)
                if szk:
                    reszek.append('→sz ' + ', '.join(szk))
            ki.append(sor)
            if reszek:
                ki.append('  ' + ' · '.join(reszek))

    tesztek = [rel for rel in rel_lista if reteg(rel) == 'teszt']
    if tesztek:
        ki += ['', '## Tesztek (`%s/%s/`)' % (CSOMAG, TESZTEK), '',
               ', '.join(rel.split('/', 1)[1][:-3] for rel in tesztek if not rel.endswith('__init__.py'))]

    # fordított mutatók
    ki += ['', '## Fordított mutató: kulcscsoport → modul:függvény', '',
           'A teszteket nem számolja. `(modul)`: modulszintű konstans (pl. kulcstábla). Ha egy kulcscsalád minden '
           'csoportja ugyanott áll, egy sor (`x.*`). Az előtaggal (változóból) összerakott kulcsok a lista végén.', '']
    fordit, elo = {}, {}
    for m in mods.values():
        if reteg(m.rel) == 'teszt':
            continue
        for k, fvek in m.kulcsok.items():
            cel = elo if k.endswith('*') else fordit
            for fv in fvek:
                cel.setdefault(csoport(k), {}).setdefault(rovid(m.nev), set()).add(fv)
    osszes = csoportok_szama(kulcsok)

    def helyek(h):
        return '; '.join('%s:%s' % (mod, ','.join(sorted(fv))) for mod, fv in sorted(h.items())) if h \
            else '— (nincs konstans hivatkozás)'

    csaladok = {}
    for c in osszes:
        csaladok.setdefault(c.split('.')[0], []).append(c)
    def elotaggal(c):
        return sorted(e for e in elo if (c + '.').startswith(e[:-1]) or e[:-1].startswith(c + '.'))

    for csal in sorted(csaladok):
        cs = sorted(csaladok[csal])
        hl = {}
        for c in cs:
            h = helyek(fordit.get(c, {}))
            if not fordit.get(c) and elotaggal(c):
                h = 'csak előtaggal: ' + ', '.join('`%s`' % e for e in elotaggal(c))
            hl.setdefault(h, []).append(c)
        if len(hl) == 1 and len(cs) > 1:
            ki.append('- `%s.*` (%d): %s' % (csal, sum(len(osszes[c]) for c in cs), next(iter(hl))))
            continue
        for h, csop in sorted(hl.items(), key=lambda x: x[1][0]):
            ki.append('- %s: %s' % (', '.join('`%s`(%d)' % (c, len(osszes[c])) for c in csop), h))
    if elo:
        ki += ['', 'Előtaggal elért kulcsok:', '']
        for e in sorted(elo):
            ki.append('- `%s` (%d): %s' % (e, sum(1 for k in kulcsok if k.startswith(e[:-1])), helyek(elo[e])))

    ki += ['', '## Fordított mutató: lapszakasz (a kulcsok `szakasz` mezője) → modulok', '']
    szak = {}
    for m in mods.values():
        if reteg(m.rel) == 'teszt':
            continue
        for k in m.kulcsok:
            if k in kulcsok and kulcsok[k] not in ('', '-'):
                szak.setdefault(kulcsok[k], set()).add(rovid(m.nev))
    for s in sorted(szak, key=_szakasz_rend):
        ki.append('- %s: %s' % (s, ', '.join(sorted(szak[s]))))
    return '\n'.join(ki) + '\n'


def _szakasz_rend(s):
    """Szakaszmező rendezőkulcsa: a számmal kezdődő elöl, számsorrendben ('4.10' a '4.9' után)."""
    elso = s.split(' ', 1)[0]
    try:
        return (0, tuple(int(x) for x in elso.split('.')), s)
    except ValueError:
        return (1, (), s)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def becsult_token(szoveg):
    """Durva tokenbecslés (karakter / 3; magyar szöveg és kód vegyesen); a mért szám a jelentésben áll."""
    return (len(szoveg) + 2) // 3


def ellenoriz(gyoker=ROOT):
    """None, ha a commitolt térkép naprakész; különben a hibaüzenet (a javító paranccsal)."""
    ut = os.path.join(gyoker, *KIMENET.split('/'))
    van_csomag = os.path.isdir(os.path.join(gyoker, *CSOMAG.split('/')))
    van_tabla = os.path.isfile(os.path.join(gyoker, *SABLONOK.split('/')))
    if not van_csomag and not van_tabla:
        return None   # nem ennek a repónak a szerkezete
    if not (van_csomag and van_tabla):
        return ('a %s hiányzik (átnevezés?): a térkép nem generálható; igazítsd a `lapgen_terkep.py` útvonalait, majd '
                'futtasd: %s' % (CSOMAG if not van_csomag else SABLONOK, PARANCS))
    friss = terkep(gyoker)
    if not os.path.isfile(ut):
        return 'hiányzik a %s; futtasd: %s, és commitold' % (KIMENET, PARANCS)
    with open(ut, encoding='utf-8', newline='') as f:
        regi = f.read().replace('\r\n', '\n')
    if regi != friss:
        return ('a %s elavult (a lapgenerátor kódja vagy a sablontábla változott); futtasd: %s, és commitold'
                % (KIMENET, PARANCS))
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description='A lapgenerátor gépi modultérképe (F250).')
    ap.add_argument('--ir', action='store_true', help='a %s újraírása' % KIMENET)
    ap.add_argument('--ellenoriz', action='store_true', help='kilépési kód 1, ha a commitolt térkép elavult')
    ap.add_argument('--gyoker', default=ROOT, help='a munkapéldány gyökere (alap: ez a repó)')
    ap.add_argument('--meret', action='store_true', help='karakter- és becsült tokenszám a stderr-re')
    a = ap.parse_args(argv)
    if a.ellenoriz:
        h = ellenoriz(a.gyoker)
        if h:
            print('E46: ' + h, file=sys.stderr)
            return 1
        print('E46: a térkép naprakész')
        return 0
    szoveg = terkep(a.gyoker)
    if a.meret:
        print('%d karakter, %d bájt, becsült token ~%d' % (len(szoveg), len(szoveg.encode('utf-8')),
                                                          becsult_token(szoveg)), file=sys.stderr)
    if a.ir:
        with open(os.path.join(a.gyoker, *KIMENET.split('/')), 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)
        print('%s: újraírva' % KIMENET)
    else:
        sys.stdout.write(szoveg)
    return 0


if __name__ == '__main__':
    sys.exit(main())
