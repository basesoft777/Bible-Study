#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
teszt_ok_hivatkozas.py -- F241 / KU6: merce a lapgen szabaly- es szurofuggvenyeinek dontes-hivatkozasaira.

Szabalyfuggveny: l. `jegyek()` (S1 szuro, S2 kapu, S3 donto szabaly). Uj hivatkozas kotott alakja a `def`
kezdosoranak vegen: `  # ok: DT123` / `  # ok: DT123, KI23.26` / `  # ok: F241-K17` / `  # ok: NINCS`
(a K-tetel uj hivatkozaskent csak elotaggal jo). A `GK-<n><betu>` alak (pl. GK-08b) akkor jo, ha a jegyzekben pontosan
ez a tablasor all.

CLI (a repo gyokerebol):
    python eszkozok/teszt_ok_hivatkozas.py                  celteszt (0: nincs hianyzo, 1: van)
    ... --elso40        celteszt a rogzitett 40 fuggvenyre
    ... --masodik40     celteszt a masodik rogzitett 40 fuggvenyre (az elso 40-en kivuliekbol)
    ... --nyom <fajl>::<fuggveny> [...]      gepileg gyujtheto hivatkozas-jeloltek, itelet nelkul
    ... --nyom-elso40 / --nyom-masodik40     ugyanez a rogzitett 40-re
    ... --valtozas      valtozas-kapu az alap commit es a munkafa kozott (2: nincs alap commit)
    ... --minden        celteszt + valtozas-kapu
    ... --lista hianyzo|nincs|mind|elso40|masodik40     TSV a stdoutra
    ... --gyanus        jelentes: gepi tanu nelkuli uj hivatkozasok, es NINCS-ek gepi nyommal (nem kapu)
    ... --minta N       TSV: rogzitett minta az uj `# ok:` ertekekbol az itelo modellnek (--elso40 --minta 40: mind a 40)
    ... --onteszt       rontasproba memoriaban
    ... --ci            CI-kapu a munkafan (tag nelkul): uj hianyzo fuggveny, ervenytelen `# ok:`, elavult vagy bovult
                        nyitott-lista (eszkozok/ok_hivatkozas_nyitott.tsv) = BUKAS
    ... --nyitott-ir    a nyitott-lista ujrairasa; csak szukithet
    ... --nyitott-letrehoz   a nyitott-lista elso letrehozasa (meglevo fajlnal megall)
    --alap REF          alapertek: ku6-1-alap2 (ha nincs ilyen tag, a fuggvenylista a munkafabol jon)
"""

import argparse
import ast
import datetime
import glob
import io
import os
import random
import re
import subprocess
import sys
import tokenize
from concurrent.futures import ThreadPoolExecutor

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSOMAG = 'eszkozok/lapgen/'
sys.path.insert(0, os.path.join(ROOT, 'eszkozok'))
import dontes_allapot  # noqa: E402  (a ⛔-jeloles egyetlen olvasoja)
MERCE = 'eszkozok/teszt_ok_hivatkozas.py'
NYITOTT = 'eszkozok/ok_hivatkozas_nyitott.tsv'
NYITOTT_FEJ = 'fajl\tfuggveny'
FOAG = 'origin/main'
ALAPTAG = 'ku6-1-alap2'
MAG = 20261229
MAG2 = 20261230
SOK_TALALAT = 8
NINCS = 'NINCS'
UJ_FAJTAK = ('DT', 'DT-F', 'N', 'N-F', 'D', 'KI', 'KU', 'GK', 'PR')
EROS_FAJTAK = UJ_FAJTAK + ('K', 'O')


def engedett(ut):
    return ut.startswith(CSOMAG) and ut.endswith('.py') and not ut.startswith(CSOMAG + 'tesztek/')


def git(*args, bemenet=None, ok_hiba=False):
    r = subprocess.run(['git', '-c', 'core.quotepath=false'] + list(args), cwd=ROOT, input=bemenet,
                       capture_output=True)
    if r.returncode and not ok_hiba:
        raise SystemExit('git %s: %s' % (' '.join(args), r.stderr.decode('utf-8', 'replace')))
    return r.stdout if not r.returncode else None


def szoveg(ut):
    """Repo-relativ fajl szovege a munkafabol; ha nincs, ''."""
    try:
        with open(os.path.join(ROOT, *ut.split('/')), encoding='utf-8-sig') as f:
            return f.read()
    except OSError:
        return ''


def munkafa_bajtok(ut):
    try:
        with open(os.path.join(ROOT, *ut.split('/')), 'rb') as f:
            return f.read()
    except OSError:
        return None


def blobok(ref, utak, szurve):
    """{ut: bajtok|None}. Nyersen egyetlen `git cat-file --batch`; `szurve` eseten (a checkout sorveg-konverziojaval)
    fajlonkent `cat-file --filters`, parhuzamosan (a kotegelt `--filters` a nyers meretet irja a fejbe)."""
    if not utak:
        return {}
    if szurve:
        with ThreadPoolExecutor(8) as tp:
            return dict(zip(utak, tp.map(lambda u: git('cat-file', '--filters', '%s:%s' % (ref, u), ok_hiba=True),
                                         utak)))
    ki = git('cat-file', '--batch', bemenet=''.join('%s:%s\n' % (ref, u) for u in utak).encode('utf-8'))
    er, i = {}, 0
    for u in utak:
        j = ki.index(b'\n', i)
        fej = ki[i:j].split()
        if fej[-1] == b'missing':
            er[u], i = None, j + 1
            continue
        n = int(fej[2])
        er[u] = ki[j + 1:j + 1 + n]
        i = j + 1 + n + 1
    return er


def lapgen_utak(ref):
    """Az engedett (.py, tesztek nelkul) fajlok a refben, vagy ref=None eseten a munkafaban."""
    if ref:
        nevek = git('ls-tree', '-r', '--name-only', ref, '--', CSOMAG).decode('utf-8').split('\n')
    else:
        nevek = [os.path.relpath(p, ROOT).replace(os.sep, '/')
                 for p in glob.glob(os.path.join(ROOT, *CSOMAG.split('/'), '**', '*.py'), recursive=True)]
    return sorted(n for n in nevek if engedett(n))


# ---------------------------------------------------------------------------
# fuggvenyek es jegyek
# ---------------------------------------------------------------------------

def _fuggvenyek(torzs, elotag=''):
    """(minositett nev, node) parok; beagyazott fuggvenybe nem lep be."""
    for n in torzs:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            yield elotag + n.name, n
        elif isinstance(n, ast.ClassDef):
            yield from _fuggvenyek(n.body, elotag + n.name + '.')
        else:
            for mezo in ('body', 'orelse', 'finalbody', 'handlers', 'cases'):
                resz = getattr(n, mezo, None)
                if resz:
                    yield from _fuggvenyek(resz, elotag)


def _puszta(t):
    if isinstance(t, (ast.Name, ast.Attribute, ast.Subscript)):
        return True
    if isinstance(t, ast.UnaryOp) and isinstance(t.op, ast.Not):
        return _puszta(t.operand)
    if isinstance(t, ast.Compare) and len(t.ops) == 1 and isinstance(t.ops[0], (ast.Is, ast.IsNot)):
        return isinstance(t.comparators[0], ast.Constant) and t.comparators[0].value is None
    if isinstance(t, ast.BoolOp):
        return all(_puszta(v) for v in t.values)
    return False


def _ures(v):
    if v is None:
        return True
    if isinstance(v, ast.Constant):
        return v.value is None or v.value is False or v.value == ''
    if isinstance(v, (ast.List, ast.Set)):
        return not v.elts
    if isinstance(v, ast.Tuple):
        return all(_ures(e) for e in v.elts)
    if isinstance(v, ast.Dict):
        return not v.keys
    if isinstance(v, ast.Call) and isinstance(v.func, ast.Name):
        return v.func.id in ('list', 'dict', 'set', 'tuple', 'frozenset', 'str') and not v.args and not v.keywords
    return False


def _nagy(n):
    nev = n.id if isinstance(n, ast.Name) else n.attr if isinstance(n, ast.Attribute) else ''
    nev = nev.strip('_')
    return len(nev) > 1 and nev.isupper()


def _konstans_operandus(o):
    if isinstance(o, ast.UnaryOp) and isinstance(o.op, ast.USub):
        o = o.operand
    if isinstance(o, ast.Constant):
        return isinstance(o.value, (str, int, float)) and not isinstance(o.value, bool)
    if isinstance(o, (ast.Tuple, ast.List, ast.Set)):
        return any(_konstans_operandus(e) for e in o.elts)
    return _nagy(o)


def _hosszvizsgalat(c):
    old = [c.left] + c.comparators
    if not any(isinstance(o, ast.Call) and getattr(o.func, 'id', None) == 'len' for o in old):
        return False
    for o in old:
        if isinstance(o, ast.UnaryOp):
            o = o.operand
        if isinstance(o, ast.Constant) and o.value not in (0, 1):
            return False
        if isinstance(o, (ast.Name, ast.Attribute)) and _nagy(o):
            return False
    return True


def jegyek(nev, fv):
    ki = set()
    rovid = nev.split('.')[-1].split('#')[0].lower()
    kapunev = any(s in rovid for s in ('kapu', 'ellenoriz', 'hiba'))
    for n in ast.walk(fv):
        if isinstance(n, ast.comprehension):
            if any(not _puszta(f) for f in n.ifs):
                ki.add('S1')
        elif isinstance(n, ast.If):
            if not _puszta(n.test) and any(
                    isinstance(s, ast.Continue) or (isinstance(s, ast.Return) and _ures(s.value)) for s in n.body):
                ki.add('S1')
            if any(isinstance(m, ast.Raise) for s in n.body + n.orelse for m in ast.walk(s)):
                ki.add('S2')
        elif isinstance(n, ast.Compare):
            if not _hosszvizsgalat(n) and any(_konstans_operandus(o) for o in [n.left] + n.comparators):
                ki.add('S3')
        elif isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute):
            if n.func.attr in ('match', 'search', 'sub', 'finditer', 'fullmatch') and _nagy(n.func.value):
                ki.add('S3')
            if kapunev and n.func.attr in ('append', 'extend', 'add'):
                ki.add('S2')
        if kapunev and (isinstance(n, (ast.Yield, ast.YieldFrom)) or
                        (isinstance(n, ast.Return) and isinstance(n.value, (ast.List, ast.ListComp)))):
            ki.add('S2')
    return ''.join(j + ' ' for j in ('S1', 'S2', 'S3') if j in ki).strip()


class Fv:
    def __init__(self, ut, nev, node):
        self.ut, self.nev, self.node = ut, nev, node
        self.sor = node.lineno
        self.jegyek = jegyek(nev, node)
        self.szoveg = []      # (hivatkozast hordozo szovegresz)
        self.ok = None        # a def-sor `# ok:` kommentje vagy None

    @property
    def az(self):
        return self.ut + '::' + self.nev


def _kommentek(bajtok):
    ki = {}
    for t in tokenize.tokenize(io.BytesIO(bajtok).readline):
        if t.type == tokenize.COMMENT:
            ki[t.start[0]] = (t.string, t.line[:t.start[1]].strip() == '')
    return ki


def elemez(ut, bajtok):
    """A fajl osszes fuggvenye (kimarad: __x__, main) a jegyeivel es a hivatkozas-hordozo szovegeivel."""
    fa = ast.parse(bajtok, filename=ut)
    komm = _kommentek(bajtok)
    ki, latott = [], {}
    for nev, node in _fuggvenyek(fa.body):
        r = node.name
        if r == 'main' or (r.startswith('__') and r.endswith('__')):
            continue
        latott[nev] = latott.get(nev, 0) + 1
        if latott[nev] > 1:
            nev = '%s#%d' % (nev, latott[nev])
        f = Fv(ut, nev, node)
        kezd = min([node.lineno] + [d.lineno for d in node.decorator_list])
        i = kezd - 1
        while i in komm and komm[i][1]:
            f.szoveg.append(komm[i][0])
            i -= 1
        f.szoveg += [komm[s][0] for s in range(kezd, node.end_lineno + 1) if s in komm]
        doc = ast.get_docstring(node)
        if doc:
            f.szoveg.append(doc)
        if node.lineno in komm and re.search(r'#\s*ok\s*:', komm[node.lineno][0]):
            f.ok = komm[node.lineno][0]
        ki.append(f)
    return ki


# ---------------------------------------------------------------------------
# jegyzekek
# ---------------------------------------------------------------------------

TOKEN = re.compile(r'(?<![A-Za-z0-9_])(F241-)?(DT-F\d+[a-z]*|N-F\d+[a-z]*|DT\d+|K[IU]\d+\.\d+|K[IU]\d+|GK-\d+|'
                   r'#\d+|[NDKOBSFGE]\d+)(?![A-Za-z0-9])')


def fajta(a):
    if a.startswith('F241-K'):
        return 'K'
    for e in ('DT-F', 'N-F', 'DT', 'GK', 'KI', 'KU'):
        if a.startswith(e):
            return e
    return 'PR' if a.startswith('#') else a[0]


def azonositok(szovegek):
    """(F241- elotagos-e, azonosito) halmaz; a Strong-szam (G + 3 vagy tobb jegy) nem azonosito."""
    ki = set()
    for s in szovegek:
        for m in TOKEN.finditer(s):
            a = m.group(2)
            if a[0] == 'G' and not a.startswith('GK') and len(a) > 3:
                continue
            ki.add((bool(m.group(1)), a))
    return ki


class Jegyzek:
    def __init__(self, historia='HEAD'):
        self.historia = historia
        self.dt = {}          # DT / DT-F -> sorszoveg
        self.ervenytelen = {}  # DT -> felulirok szovege
        dontes = [szoveg('DONTESEK.md')] + [szoveg(os.path.relpath(p, ROOT).replace(os.sep, '/'))
                                            for p in glob.glob(os.path.join(ROOT, 'dontesek', 'uj', '*.md'))]
        for sor in '\n'.join(dontes).split('\n'):
            m = re.match(r'\|\s*(DT(?:-F)?\d+[a-z]*)\s*\|', sor)
            if not m:
                continue
            az = m.group(1)
            self.dt[az] = sor
        allapot = dontes_allapot.betolt(ROOT)
        for az, a in allapot.items():
            if not a['ervenyes']:
                utod = dontes_allapot.ervenyes_utod(az, allapot)
                self.ervenytelen[az] = utod or 'nincs (%s)' % a['ok']
        self.atnevezes = {}
        for sor in szoveg('adat/szamkiosztas_naplo.tsv').split('\n'):
            c = sor.split('\t')
            if len(c) > 1:
                self.atnevezes[c[0]] = c[1]
        self.n = {}
        nyitott = [szoveg('NYITOTT_FELADATOK.md')] + [szoveg(os.path.relpath(p, ROOT).replace(os.sep, '/'))
                                                     for p in glob.glob(os.path.join(ROOT, 'nyitott', 'uj', '*.md'))]
        tetel = re.compile(r'\*\*(N(?:-F)?\d+[a-z]*)(?![A-Za-z0-9])')
        for sor in '\n'.join(nyitott).split('\n'):
            for m in tetel.finditer(sor):
                self.n.setdefault(m.group(1), sor)
        # a lezart tetel is letezo azonosito: a hibaja javitasakor az archivumba kerul
        self.lezart = set()     # csak az archivumban allo N-szamok
        for sor in szoveg('archivum/NYITOTT_FELADATOK_lezart.md').split('\n'):
            for m in tetel.finditer(sor):
                if m.group(1) not in self.n:
                    self.n[m.group(1)] = sor
                    self.lezart.add(m.group(1))
        ir = szoveg('naplok/F241_IRANYITAS.md')
        self.d = {m.group(1): m.group(0) for m in re.finditer(r'(?ms)^### (D\d+)\b.*?(?=^#{1,3} |\Z)', ir)}
        self.k = {m.group(1): m.group(0) for m in re.finditer(r'(?m)^\| F241-(K\d+) \|.*$', ir)}
        self.ki = {}
        for ut in ('adat/terv_taskok.tsv', 'adat/terv_lepesek.tsv'):
            for sor in szoveg(ut).split('\n'):
                c = sor.split('\t')
                if len(c) > 2 and re.fullmatch(r'K[IU]\d+\.\d+', c[1]):
                    self.ki[c[1]] = sor
        self.gk = {}
        for ut in ['F218_GENERATOR_UJ_A_BRIEF.md', 'naplok/F218_GENERATOR_TERKEP_SPEC_2026-11-13.md']:
            for sor in szoveg(ut).split('\n'):
                m = re.match(r'\|\s*(GK-\d+)([a-z]?)\s*\|', sor)
                if m:
                    # betu nelkuli alak: a szam barmely sora; betus alak: pontosan a sajat sora
                    self.gk.setdefault(m.group(1), sor)
                    self.gk.setdefault(m.group(1) + m.group(2), sor)
        self.o = {}
        for p in glob.glob(os.path.join(ROOT, 'naplok', '218c*', '**', '*.tsv'), recursive=True) + \
                glob.glob(os.path.join(ROOT, 'naplok', '218c*.tsv')):
            for sor in szoveg(os.path.relpath(p, ROOT).replace(os.sep, '/')).split('\n'):
                m = re.match(r'(O\d+)\t', sor)
                if m:
                    self.o.setdefault(m.group(1), sor)
        self._merge = None
        self._prfajl = {}

    def pr_fajlok(self, szam):
        if self._merge is None:
            self._merge = {}
            # a main behozasa utan a mainnel jott PR-merge-ek nincsenek az ag elso-szulo lancan: a FOAG lanca is kell
            ki = git('log', '--merges', '--first-parent', '--format=%H %s', self.historia)
            foag = git('log', '--merges', '--first-parent', '--format=%H %s', FOAG, ok_hiba=True) or b''
            for sor in (ki + foag).decode('utf-8', 'replace').split('\n'):
                m = re.match(r'(\w+) Merge pull request #(\d+) ', sor)
                if m:
                    self._merge.setdefault(int(m.group(2)), m.group(1))
        if szam not in self._merge:
            return None
        if szam not in self._prfajl:
            h = self._merge[szam]
            self._prfajl[szam] = set(git('diff', '--name-only', '--no-renames', h + '^1', h)
                                     .decode('utf-8').split('\n'))
        return self._prfajl[szam]

    def szovege(self, az):
        """A jegyzekbeli bejegyzes szovege, vagy None, ha az azonosito nem oldhato fel."""
        f = fajta(az)
        if az.startswith('F241-'):
            az = az[len('F241-'):]
        if f in ('DT', 'DT-F'):
            return self.dt.get(az) or self.dt.get(self.atnevezes.get(az, '')) or self.atnevezes.get(az)
        if f in ('N', 'N-F'):
            return self.n.get(az) or self.n.get(self.atnevezes.get(az, '')) or self.atnevezes.get(az)
        tabla = {'D': self.d, 'K': self.k, 'KI': self.ki, 'KU': self.ki, 'GK': self.gk, 'O': self.o}.get(f)
        return tabla.get(az) if tabla is not None else None

    def eros(self, f241, az, ut):
        """Feloldhato, nem gyenge azonosito-e egy mar a kodban allo hivatkozas."""
        f = fajta(az)
        if f not in EROS_FAJTAK or (f == 'K' and not f241):
            return False
        if f == 'PR':
            fajlok = self.pr_fajlok(int(az[1:]))
            return bool(fajlok) and ut in fajlok
        return self.szovege(az) is not None

    def uj_hiba(self, az, ut):
        """Uj `# ok:` azonosito hibaja, vagy None."""
        f = fajta(az)
        if az.startswith('F241-K'):
            return None if self.szovege(az) is not None else '%s: nincs a jegyzékben' % az
        if f == 'K':
            return '%s: puszta K-jel új hivatkozásnak nem jó; a jó alak: F241-%s' % (az, az)
        if f not in UJ_FAJTAK:
            return '%s: ez a fajta új hivatkozásnak nem jó (feladatot vagy gyenge jelölést ad, nem okot)' % az
        if f == 'PR':
            fajlok = self.pr_fajlok(int(az[1:]))
            if fajlok is None:
                return '%s: nincs ilyen beolvadt PR' % az
            return None if ut in fajlok else '%s: a PR nem módosította a(z) %s fájlt' % (az, ut)
        if self.szovege(az) is None:
            return '%s: nincs a jegyzékben' % az
        if f in ('DT', 'DT-F'):
            for x in (az, self.atnevezes.get(az)):
                if x in self.ervenytelen:
                    return '%s: ⛔ érvénytelen döntés; felülíró: %s' % (az, self.ervenytelen[x])
        return None


ID_UJ = r'(?:F241-K\d+|DT-F\d+[a-z]*|N-F\d+[a-z]*|DT\d+|N\d+|D\d+|K[IU]\d+\.\d+|GK-\d+[a-z]?|#\d+|[KOBSFGE]\d+)'
OK_ALAK = re.compile(r'# ok: (NINCS|%s(?:, %s)*)' % (ID_UJ, ID_UJ))


def ok_ertek(komment):
    """A `# ok:` komment azonositoi: (lista, None) vagy (None, hiba). A komment elott allhat korabbi komment."""
    m = re.search(r'(?:^|  )' + OK_ALAK.pattern + r'$', komment)
    if not m:
        return None, 'nem a kötött alak: %r' % komment
    return m.group(1).split(', '), None


def ertekel(f, jz):
    """(allapot, hivatkozasok, hibak). allapot: van / nincs / gyenge / hianyzo."""
    hibak, uj = [], []
    regi = [s for s in f.szoveg if s != f.ok]
    if f.ok:
        lista, h = ok_ertek(f.ok)
        if h:
            hibak.append(h)
        else:
            elotte = f.ok[:f.ok.rindex('# ok: ')].strip()
            if elotte:
                regi.append(elotte)
            if lista != [NINCS]:
                for a in lista:
                    e = jz.uj_hiba(a, f.ut)
                    if e:
                        hibak.append(e)
                    else:
                        uj.append(a)
    ids = azonositok(regi)
    erosek = sorted({a for p, a in ids if jz.eros(p, a, f.ut)} | set(uj))
    if erosek:
        return 'van', erosek, hibak
    if f.ok and ok_ertek(f.ok)[0] == [NINCS]:
        return 'nincs', [NINCS], hibak
    gyengek = sorted({a for _, a in ids})
    return ('gyenge' if gyengek else 'hianyzo'), gyengek, hibak


# ---------------------------------------------------------------------------
# allapot, celteszt, elso40
# ---------------------------------------------------------------------------

class Allapot:
    """A fuggvenylista az alapbol (`ref`, None = munkafa), a hivatkozasok a munkafabol."""

    def __init__(self, ref, jz):
        self.jz = jz
        utak = lapgen_utak(ref)
        alap = blobok(ref, utak, False) if ref else {u: munkafa_bajtok(u) for u in utak}
        self.fajlok = len(utak)
        self.osszes = 0
        self.tetelek = []   # (alap Fv, allapot, hivatkozasok, hibak)
        self.ujok = {}      # fuggveny -> az uj `# ok:` azonositoi (vagy [NINCS])
        for u in utak:
            alapfv = elemez(u, alap[u])
            self.osszes += len(alapfv)
            if ref:
                b = munkafa_bajtok(u)
                try:
                    most = {f.nev: f for f in elemez(u, b)} if b is not None else {}
                except (SyntaxError, tokenize.TokenError, ValueError):
                    most = {}
            else:
                most = {f.nev: f for f in alapfv}
            for f in alapfv:
                if not f.jegyek:
                    continue
                g = most.get(f.nev)
                if g is None:
                    self.tetelek.append((f, 'hianyzo', [], ['a függvény a munkafában nincs meg']))
                    continue
                if g.ok and (not ref or g.ok != f.ok):
                    lista = ok_ertek(g.ok)[0]
                    if lista:
                        self.ujok[f.az] = lista
                self.tetelek.append((f,) + ertekel(g, jz))


def csoport(ut):
    r = ut[len(CSOMAG):]
    return r.split('/')[0] if '/' in r else 'gyoker'


def _hianyzo_poolok(ref, jz):
    """{fajlcsoport: [fuggveny]} az alapban hivatkozas nelkuli szabalyfuggvenyekbol."""
    utak = lapgen_utak(ref)
    alap = blobok(ref, utak, False)
    poolok = {}
    for u in utak:
        for f in elemez(u, alap[u]):
            if f.jegyek and ertekel(f, jz)[0] in ('hianyzo', 'gyenge'):
                poolok.setdefault(csoport(u), []).append(f.az)
    return poolok


def _retegzett(poolok, mag):
    """Rogzitett, legfeljebb 40 elemu minta, fajlcsoportonkent aranyosan."""
    ossz = sum(map(len, poolok.values()))
    n = min(40, ossz)
    if not n:
        return set()
    kvota = {k: n * len(v) // ossz for k, v in poolok.items()}
    maradek = sorted(poolok, key=lambda k: (-(n * len(poolok[k]) % ossz), k))
    for k in maradek[:n - sum(kvota.values())]:
        kvota[k] += 1
    rnd = random.Random(mag)
    ki = set()
    for k in sorted(poolok):
        ki |= set(rnd.sample(sorted(poolok[k]), kvota[k]))
    return ki


def elso40(ref, jz):
    """Rogzitett 40 az alapban hivatkozas nelkuli szabalyfuggvenyekbol."""
    return _retegzett(_hianyzo_poolok(ref, jz), MAG)


def masodik40(ref, jz):
    """Masodik rogzitett 40, az elso 40-en kivuli hianyzokbol."""
    poolok = _hianyzo_poolok(ref, jz)
    elso = _retegzett(poolok, MAG)
    return _retegzett({k: [x for x in v if x not in elso] for k, v in poolok.items()}, MAG2)


def celteszt(al, szukit=None, cimke=''):
    t = [x for x in al.tetelek if szukit is None or x[0].az in szukit]
    db = {k: [x for x in t if x[1] == k] for k in ('van', 'nincs', 'gyenge', 'hianyzo')}
    hibas = [(x[0], h) for x in al.tetelek for h in x[3]]
    hianyzo = db['gyenge'] + db['hianyzo']
    print('HIVATKOZÁSSAL: %d · NINCS: %d' % (len(db['van']), len(db['nincs'])))
    print('CÉLTESZT%s: %d fájl, %d függvény, %d szabályfüggvény (ebben a körben %d)'
          % (cimke, al.fajlok, al.osszes, len(al.tetelek), len(t)))
    print('  jegyenként: ' + ', '.join('%s=%d' % (j, sum(j in x[0].jegyek for x in t)) for j in ('S1', 'S2', 'S3')))
    print('  hivatkozással ellátott: %d; NINCS: %d; csak gyenge: %d; semmi: %d; hivatkozás nélküli összesen: %d'
          % (len(db['van']), len(db['nincs']), len(db['gyenge']), len(db['hianyzo']), len(hianyzo)))
    csak_pr = [x for x in db['van'] if all(a.startswith('#') and a in al.ujok.get(x[0].az, ()) for a in x[2])]
    uj_nincs = [x for x in t if al.ujok.get(x[0].az) == [NINCS]]
    print('  csak PR (az egyetlen erős hivatkozás új PR-szám): %d; új NINCS: %d' % (len(csak_pr), len(uj_nincs)))
    fajtak, gyenge = {}, {}
    for x in db['van']:
        for f in {fajta(a) for a in x[2]}:
            fajtak[f] = fajtak.get(f, 0) + 1
    for x in db['gyenge']:
        for f in {fajta(a) for a in x[2]}:
            gyenge[f] = gyenge.get(f, 0) + 1
    print('  ellátott, fajtánként (függvény): %s' % ', '.join('%s=%d' % p for p in sorted(fajtak.items())))
    print('  csak gyenge, fajtánként (függvény): %s' % ', '.join('%s=%d' % p for p in sorted(gyenge.items())))
    for x in db['nincs']:
        print('  NINCS\t%s' % x[0].az)
    for f, h in hibas:
        print('  BUKÁS érvénytelen hivatkozás: %s:%d %s: %s' % (f.ut, f.sor, f.nev, h))
    for x in hianyzo[:20]:
        print('  hiányzik: %s:%d %s [%s]' % (x[0].ut, x[0].sor, x[0].nev, x[0].jegyek))
    jo = not hianyzo and not hibas
    print('CÉLTESZT: %s (hivatkozás nélkül %d, érvénytelen %d)' % ('ZÖLD' if jo else 'BUKÁS', len(hianyzo), len(hibas)))
    return jo


# ---------------------------------------------------------------------------
# valtozas-kapu
# ---------------------------------------------------------------------------

def lf(b):
    """A sorveg git szerinti alakja: a repoban minden fajl LF, a Windows-checkout CRLF; a ketto kozt nincs valtozas."""
    return None if b is None else b.replace(b'\r\n', b'\n')


def valtozasok(ref):
    """{ut: (alap bajtok|None, mostani bajtok|None)} minden eltero utra."""
    nevek = set(git('diff', '--name-only', '--no-renames', '-z', ref).decode('utf-8').split('\0'))
    nevek |= set(git('ls-files', '--others', '--exclude-standard', '-z').decode('utf-8').split('\0'))
    nevek.discard('')
    # az engedett fajlok bajtra, LF-re hozva (a magara allo CR igy is elteres)
    utak = sorted(set(lapgen_utak(ref)) | {n for n in nevek if engedett(n)})
    alap = blobok(ref, utak, False)
    ki = {}
    for u in utak:
        most = lf(munkafa_bajtok(u))
        if lf(alap[u]) != most:
            ki[u] = (lf(alap[u]), most)
    for u in nevek - set(utak):
        ki[u] = (b'', munkafa_bajtok(u))
    return ki


def kapu(valt, jz):
    """Hibalista; ures = zold. `valt`: {ut: (regi|None, uj|None)}."""
    hibak = []
    for ut, (regi, uj) in sorted(valt.items()):
        regi, uj = lf(regi), lf(uj)
        if not engedett(ut):
            hibak.append('(a) nem engedett fájl módosult: %s' % ut)
            continue
        if regi is None or uj is None:
            hibak.append('(a) új vagy törölt (átnevezett) fájl: %s' % ut)
            continue
        r, u = regi.splitlines(True), uj.splitlines(True)
        try:
            rf = {f.sor: f for f in elemez(ut, regi)}
            uf = {f.nev: f for f in elemez(ut, uj)}
            ra, ua = (ast.dump(ast.parse(x), include_attributes=True) for x in (regi, uj))
        except (SyntaxError, tokenize.TokenError, ValueError) as e:
            hibak.append('(c) nem elemezhető: %s: %s' % (ut, e))
            continue
        if ra != ua:
            hibak.append('(c) az AST megváltozott: %s' % ut)
        for f in rf.values():
            g = uf.get(f.nev)
            regiek = azonositok(f.szoveg)
            if regiek - azonositok(g.szoveg if g else []):
                hibak.append('(d) meglévő hivatkozás eltűnt: %s %s' % (ut, f.nev))
        if len(r) != len(u):
            hibak.append('(b) eltérő sorszám: %s: %d -> %d' % (ut, len(r), len(u)))
            continue
        for i, (a, b) in enumerate(zip(r, u), 1):
            if a == b:
                continue
            torzs = a.rstrip(b'\r\n')
            veg = a[len(torzs):]
            ujtorzs = b.rstrip(b'\r\n')
            if b[len(ujtorzs):] != veg:
                hibak.append('(b) sorvég megváltozott: %s:%d' % (ut, i))
                continue
            hozza = ujtorzs[len(torzs):].decode('utf-8', 'replace') if ujtorzs.startswith(torzs) else ''
            if not (hozza.startswith('  ') and OK_ALAK.fullmatch(hozza[2:])):
                hibak.append('(b) a sor eltérése nem "  # ok: …" hozzáfűzés: %s:%d' % (ut, i))
                continue
            f = rf.get(i)
            if f is None or not f.jegyek:
                hibak.append('(b) a sor nem listán lévő szabályfüggvény def-kezdősora: %s:%d' % (ut, i))
                continue
            lista = OK_ALAK.fullmatch(hozza[2:]).group(1).split(', ')
            if lista == [NINCS]:
                if ertekel(f, jz)[0] == 'van':
                    hibak.append('(b) NINCS egy már hivatkozással ellátott függvényen: %s:%d %s' % (ut, i, f.nev))
                continue
            for x in lista:
                e = jz.uj_hiba(x, ut)
                if e:
                    hibak.append('(b) hivatkozás: %s:%d %s: %s' % (ut, i, f.nev, e))
    return hibak


def valtozas_kapu(ref, jz):
    valt = valtozasok(ref)
    hibak = kapu(valt, jz)
    print('VÁLTOZÁS-KAPU (alap %s): %d eltérő fájl' % (ref, len(valt)))
    for h in hibak[:40]:
        print('  BUKÁS ' + h)
    print('VÁLTOZÁS-KAPU: %s (%d hiba)' % ('BUKÁS' if hibak else 'ZÖLD', len(hibak)))
    return not hibak


# ---------------------------------------------------------------------------
# gyanus
# ---------------------------------------------------------------------------

NYOM_FAJTAK = ('DT', 'DT-F', 'N', 'N-F', 'D', 'KI', 'KU', 'GK')


def blame_sorok(ref, u):
    """{sorszam: commit} a fajl `ref`-beli allapotara."""
    ki = git('blame', '--porcelain', ref, '--', u, ok_hiba=True) or b''
    return {int(m.group(2)): m.group(1).decode()
            for m in re.finditer(rb'(?m)^([0-9a-f]{40}) \d+ (\d+)', ki)}


def uzenetek(shak):
    """{commit: teljes uzenet}."""
    if not shak:
        return {}
    be = git('log', '--no-walk=unsorted', '--stdin', '--format=%H%x00%B%x01',
             bemenet='\n'.join(shak).encode()).decode('utf-8', 'replace')
    er = {}
    for r in be.split('\x01'):
        if '\x00' in r:
            h, b = r.split('\x00', 1)
            er[h.strip()] = b
    return er


def uj_ertekek(ref, jz):
    """Az uj `# ok:` ertekek gepi tanuja: {fuggveny: (Fv, lista, tanutlan azonositok, NINCS-nyomok)}."""
    utak = lapgen_utak(None)
    munka = {u: munkafa_bajtok(u) for u in utak}
    alap = blobok(ref, utak, False)
    ujak = {}
    for u in utak:
        regi = {f.nev: f.ok for f in elemez(u, alap[u])} if alap[u] is not None else {}
        for f in elemez(u, munka[u]):
            if f.ok and f.ok != regi.get(f.nev):
                lista = ok_ertek(f.ok)[0]
                if lista:
                    ujak.setdefault(u, []).append((f, lista))

    def fajl(u):
        sorok = blame_sorok(ref, u)
        uzenet = uzenetek(sorted(set(sorok.values())))
        moddoc = ast.get_docstring(ast.parse(munka[u])) or ''
        modul = os.path.basename(u)[:-3]
        er = []
        for f, lista in ujak[u]:
            commitok = '\n'.join(uzenet.get(h, '') for h in
                                 sorted({sorok[s] for s in range(f.sor, f.node.end_lineno + 1) if s in sorok}))
            tanutlan, nyomok = [], []
            if lista == [NINCS]:
                nyomok = sorted({a for _, a in azonositok([commitok])
                                 if fajta(a) in NYOM_FAJTAK and jz.szovege(a) is not None})
            else:
                for a in lista:
                    alakok = {a, jz.atnevezes.get(a, a)} | {k for k, v in jz.atnevezes.items() if v == a}
                    minta = r'(?<![A-Za-z0-9-])(?:%s)(?![A-Za-z0-9])' % '|'.join(map(re.escape, alakok))
                    if re.search(minta, moddoc) or re.search(minta, commitok):
                        continue
                    szov = jz.szovege(a) or ''
                    nevek = (f.nev.split('.')[-1].strip('_'), modul)
                    if any(re.search(r'(?<![A-Za-z0-9])%s(?![A-Za-z0-9])' % re.escape(n), szov) for n in nevek):
                        continue
                    tanutlan.append(a)
            er.append((f.az, (f, lista, tanutlan, nyomok)))
        return er

    with ThreadPoolExecutor(4) as tp:
        return dict(t for resz in tp.map(fajl, sorted(ujak)) for t in resz)


def gyanus(ref, jz):
    """Gepi tanu nelkuli uj hivatkozasok; kulon blokkban a NINCS-ek, amelyeknel van gepi nyom."""
    ert = uj_ertekek(ref, jz)
    ossz = sum(len(lista) for _, lista, _, _ in ert.values() if lista != [NINCS])
    talalatok = [(f.ut, f.nev, f.sor, a) for _, (f, _, t, _) in sorted(ert.items()) for a in t]
    print('GYANÚS (jelentés, nem kapu): %d új azonosító, ebből gépi tanú nélkül %d' % (ossz, len(talalatok)))
    for t in talalatok:
        print('%s\t%s\t%d\t%s' % t)
    nincsek = [(f, ny) for _, (f, lista, _, ny) in sorted(ert.items()) if lista == [NINCS]]
    nyommal = [(f, ny) for f, ny in nincsek if ny]
    print('NINCS GÉPI NYOMMAL: %d új NINCS, ebből nyommal %d' % (len(nincsek), len(nyommal)))
    for f, ny in nyommal:
        print('%s\t%s\t%d\t%s' % (f.ut, f.nev, f.sor, ', '.join(ny)))


def minta(ref, jz, n, szukit):
    """Rogzitett minta (seed=MAG): fele a gyanusakbol, ha van annyi, a tobbi a maradekbol. `szukit` (elso40) eseten a
    sokasag a megadott fuggvenyek mind, az uj ertek nelkuliek ures `ertek`-kel."""
    ert = uj_ertekek(ref, jz)
    sorok = {az: (f.ut, f.nev, f.sor, ', '.join(lista), bool(t or ny)) for az, (f, lista, t, ny) in ert.items()}
    if szukit is not None:
        utak = lapgen_utak(ref)
        alap = blobok(ref, utak, False)
        for u in utak:
            for f in elemez(u, alap[u]):
                if f.az in szukit:
                    sorok.setdefault(f.az, (f.ut, f.nev, f.sor, '', False))
        sorok = {az: v for az, v in sorok.items() if az in szukit}
    n = min(n, len(sorok))
    gy = sorted(az for az, v in sorok.items() if v[4])
    mas = sorted(az for az, v in sorok.items() if not v[4])
    rnd = random.Random(MAG)
    valasztott = rnd.sample(gy, min(n // 2, len(gy)))
    valasztott += rnd.sample(mas, min(n - len(valasztott), len(mas)))
    maradek = [az for az in gy if az not in valasztott]
    valasztott += rnd.sample(maradek, n - len(valasztott))
    print('fajl\tfuggveny\tsor\tertek\tgyanus')
    for az in sorted(valasztott):
        ut, nev, sor, ertek, g = sorok[az]
        print('\t'.join((ut, nev, str(sor), ertek, 'igen' if g else 'nem')))


# ---------------------------------------------------------------------------
# nyom: gepileg gyujtheto jeloltek, itelet nelkul
# ---------------------------------------------------------------------------

NYOM_FORRASOK = ('DONTESEK.md', 'NYITOTT_FELADATOK.md', 'naplok/F241_IRANYITAS.md', 'adat/terv_taskok.tsv',
                 'adat/terv_lepesek.tsv')


def behozo_prk(ref):
    """{commit: (PR-szam, merge-cim)}: a first-parent lanc melyik PR-merge-e hozta be a commitot."""
    szulok, cim = {}, {}
    for sor in git('log', '--format=%H%x09%P%x09%s', ref).decode('utf-8', 'replace').split('\n'):
        if sor:
            h, p, c = sor.split('\t', 2)
            szulok[h], cim[h] = p.split(), c
    lanc, h = [], git('rev-parse', ref + '^{commit}').decode().strip()
    while h in szulok:
        lanc.append(h)
        h = szulok[h][0] if szulok[h] else None
    latott, ki = set(lanc), {}
    for m in reversed(lanc):
        talalat = re.match(r'Merge pull request #(\d+) ', cim[m])
        sor_ = list(szulok[m][1:])
        if talalat:
            ki[m] = (int(talalat.group(1)), cim[m])
        while sor_:
            c = sor_.pop()
            if c in latott or c not in szulok:
                continue
            latott.add(c)
            if talalat:
                ki[c] = (int(talalat.group(1)), cim[m])
            sor_.extend(szulok[c])
    return ki


def jelolt_azonositok(szovegek, jz):
    """A szovegek uj hivatkozasnak alkalmas alaku azonositoi; DT-F / N-F a vegleges szammal."""
    ki = set()
    for p, a in azonositok(szovegek):
        f = fajta(a)
        if f == 'K' and p:
            a = 'F241-' + a
        elif f not in UJ_FAJTAK:
            continue
        veg = jz.atnevezes.get(a)
        ki.add('%s (=%s)' % (a, veg) if veg else a)
    return ', '.join(sorted(ki)) or '-'


def _sor_azonosito(ut, sorok, i):
    """A talalati sor azonositoja: tablasor kulcsa, felkover tetel, vagy a legkozelebbi elozo cim."""
    s = sorok[i]
    if ut.endswith('.tsv'):
        c = s.split('\t')
        if len(c) > 1:
            return c[1] if re.match(r'K[IU]\d', c[1]) else '%s %s' % (c[0], c[1])
    m = re.match(r'\|\s*((?:F241-)?[A-Z]+(?:-F)?\d+[a-z]*(?:\.\d+)?)\s*\|', s)
    if m:
        return m.group(1)
    for j in range(i, -1, -1):
        m = re.search(r'\*\*(N(?:-F)?\d+[a-z]*)(?![A-Za-z0-9])', sorok[j])
        if m and ut.startswith(('NYITOTT', 'nyitott')):
            return m.group(1)
        m = re.match(r'#+\s*(.{1,40})', sorok[j])
        if m:
            return m.group(1).strip()
    return '?'


def nev_talalatok(nev, forrasok):
    """[(fajl, sorszam, azonosito, reszlet)] a fuggvenynev szo szerinti elofordulasaira (soronkent egy)."""
    minta = re.compile(r'(?<!\w)%s(?!\w)' % re.escape(nev))
    ki = []
    for ut, sorok in forrasok:
        for i, s in enumerate(sorok):
            m = minta.search(s)
            if m:
                kezd = max(0, m.start() - 80)
                ki.append((ut, i + 1, _sor_azonosito(ut, sorok, i), s[kezd:kezd + 160].replace('\t', ' ')))
    return ki


def nyom(ref, jz, celok):
    utak = lapgen_utak(ref)
    celok = [c.replace('\\', '/') for c in celok]
    kellenek = sorted({c.split('::')[0] for c in celok} & set(utak))
    alap = blobok(ref, kellenek, False)
    fvk = {f.az: f for u in kellenek for f in elemez(u, alap[u])}
    hianyzik = [c for c in celok if c not in fvk]
    if hianyzik:
        raise SystemExit('--nyom: nincs ilyen függvény az alapban (alak: <fájl>::<függvény>): %s'
                         % ', '.join(hianyzik))
    with ThreadPoolExecutor(8) as tp:
        blame = dict(zip(kellenek, tp.map(lambda u: blame_sorok(ref, u), kellenek)))
    commitok = {}
    for c in celok:
        f = fvk[c]
        commitok[c] = list(dict.fromkeys(blame[f.ut][i] for i in range(f.sor, f.node.end_lineno + 1)
                                         if i in blame[f.ut]))
    uzenet = uzenetek(sorted({h for v in commitok.values() for h in v}))
    prk = behozo_prk(ref)
    mappak = [os.path.relpath(p, ROOT).replace(os.sep, '/') for d in ('dontesek', 'nyitott')
              for p in sorted(glob.glob(os.path.join(ROOT, d, 'uj', '*.md')))]
    forrasok = [(u, szoveg(u).split('\n')) for u in list(NYOM_FORRASOK) + mappak]
    modulok = {}
    for u in kellenek:
        fa = ast.parse(alap[u])
        belul = [(n.lineno, n.end_lineno) for _, n in _fuggvenyek(fa.body)]
        komm = [k for i, (k, _) in _kommentek(alap[u]).items() if not any(a <= i <= b for a, b in belul)]
        modulok[u] = [ast.get_docstring(fa) or ''] + komm
    for c in celok:
        f = fvk[c]
        print('=== %s (sor %d-%d)' % (c, f.sor, f.node.end_lineno))
        print('(a)+(b) commitok:')
        for h in commitok[c]:
            u = uzenet.get(h, '')
            pr = prk.get(h)
            print('  %s  %s  %s' % (h[:9], 'PR #%d' % pr[0] if pr else 'PR: -', u.split('\n', 1)[0]))
            print('      azonosítók: %s' % jelolt_azonositok([u], jz))
        print('(c) függvény docstringje és kommentjei: %s' % jelolt_azonositok(f.szoveg, jz))
        print('    modul docstringje és függvényen kívüli kommentjei: %s' % jelolt_azonositok(modulok[f.ut], jz))
        nev = f.nev.split('.')[-1].split('#')[0]
        t = nev_talalatok(nev, forrasok)
        if len(t) > SOK_TALALAT:
            print('(d) "%s": %d találat (túl általános név, nincs részletezve)' % (nev, len(t)))
        else:
            print('(d) "%s": %d találat' % (nev, len(t)))
            for ut, i, az, reszlet in t:
                print('  %s:%d  [%s]  %s' % (ut, i, az, reszlet))


# ---------------------------------------------------------------------------
# CI-mod: a nyitott hianyok kovetett listaja (csak szukulhet)
# ---------------------------------------------------------------------------

OK_KOMMENT = re.compile(r'#\s*ok\s*:')


def hianyzok(al):
    """A hivatkozas es NINCS nelkuli szabalyfuggvenyek (fajl, fuggveny) halmaza."""
    return {(x[0].ut, x[0].nev) for x in al.tetelek if x[1] in ('hianyzo', 'gyenge')}


def ok_hibak(fajlok, jz):
    """Ervenytelen vagy rossz alaku `# ok:` barhol ({ut: bajtok})."""
    ki = []
    for ut, b in sorted(fajlok.items()):
        for sor, (k, _) in sorted(_kommentek(b).items()):
            if not OK_KOMMENT.search(k):
                continue
            lista, h = ok_ertek(k)
            hibak = [h] if h else [e for e in (jz.uj_hiba(a, ut) for a in lista if a != NINCS) if e]
            ki += ['%s:%d: %s' % (ut, sor, e) for e in hibak]
    return ki


def lista_olvas(szovege):
    """A nyitott-lista (fajl, fuggveny) sorai; hibas fejlec vagy sor: megall."""
    sorok = [s for s in szovege.replace('\r\n', '\n').split('\n') if s]
    if not sorok or sorok[0] != NYITOTT_FEJ or any(len(s.split('\t')) != 2 for s in sorok[1:]):
        raise SystemExit('%s: hibas alak (fejlec: fajl<TAB>fuggveny, soronkent ket mezo)' % NYITOTT)
    return {tuple(s.split('\t')) for s in sorok[1:]}


def ci_hibak(hiany, rossz_ok, lista, foag_lista):
    """A negy bukas. `foag_lista`: a lista az ag alapjan (merge-base); None: a bovules-vizsgalat kimarad."""
    ki = ['(a) hivatkozas nelkuli szabalyfuggveny, nincs a nyitott-listan: %s::%s\n'
          '      teendo: a def-sor vegere `  # ok: <azonosito>` vagy `  # ok: NINCS`' % t for t in sorted(hiany - lista)]
    ki += ['(b) ervenytelen `# ok:`: %s\n      teendo: javitsd `# ok: <azonosito>` vagy `# ok: NINCS` alakra' % h
           for h in rossz_ok]
    ki += ['(c) a nyitott-lista sora mar nem hianyzo vagy nincs ilyen fuggveny: %s::%s\n'
           '      teendo: python %s --nyitott-ir' % (t + (MERCE,)) for t in sorted(lista - hiany)]
    if foag_lista is not None:
        ki += ['(d) a nyitott-lista bovult az ag alapjahoz (merge-base %s HEAD) kepest: %s::%s\n'
               '      teendo: vedd ki a sort, es a def-sorra `# ok: <azonosito>` vagy `# ok: NINCS`' % ((FOAG,) + t)
               for t in sorted(lista - foag_lista)]
    return ki


def _lapgen_most():
    return {u: munkafa_bajtok(u) for u in lapgen_utak(None)}


def ci_kapu(jz):
    al = Allapot(None, jz)
    hiany = hianyzok(al)
    if munkafa_bajtok(NYITOTT) is None:
        print('CI: BUKAS: nincs %s; elso letrehozas: python %s --nyitott-letrehoz' % (NYITOTT, MERCE))
        return False
    lista = lista_olvas(szoveg(NYITOTT))
    # a csak lezart N-tetel regi (nem `# ok:`) emlitese nem teszi elavulta a listasort: a tetel lezarasa nem buktat
    lezart = {(x[0].ut, x[0].nev) for x in al.tetelek
              if x[1] == 'van' and x[0].az not in al.ujok and all(a in jz.lezart for a in x[2])}
    # az ag alapja, nem a FOAG csucsa: a lemaradt ag nem felel a main kozbeni szukiteseert; a CI osszefesult fajan
    # az alap a main oldali szulo, igy a kezzel bovitett lista ott is bukik
    alap = git('merge-base', FOAG, 'HEAD', ok_hiba=True)
    alap = alap.decode().strip() if alap else None
    foag = git('cat-file', 'blob', '%s:%s' % (alap, NYITOTT), ok_hiba=True) if alap else None
    if foag is None:
        print('  (d) kimarad: nincs %s merge-base, vagy az ag alapjan meg nincs %s' % (FOAG, NYITOTT))
    hibak = ci_hibak(hiany | (lista & lezart), ok_hibak(_lapgen_most(), jz), lista,
                     None if foag is None else lista_olvas(foag.decode('utf-8-sig')))
    for h in hibak[:40]:
        print('  BUKÁS ' + h)
    print('  NINCS jelolesu fuggveny: %d (tajekoztatas, nem bukas)' % sum(x[1] == 'nincs' for x in al.tetelek))
    print('CI: %s (hivatkozas nelkul %d, listan %d, %d hiba)'
          % ('BUKÁS' if hibak else 'ZÖLD', len(hiany), len(lista), len(hibak)))
    return not hibak


def nyitott_ir(jz, letrehoz):
    hiany = hianyzok(Allapot(None, jz))
    van = munkafa_bajtok(NYITOTT) is not None
    if letrehoz:
        if van:
            print('BUKÁS: %s mar letezik; szukiteni: --nyitott-ir' % NYITOTT)
            return False
        uj = hiany
    else:
        if not van:
            print('BUKÁS: nincs %s; elso letrehozas: --nyitott-letrehoz' % NYITOTT)
            return False
        lista = lista_olvas(szoveg(NYITOTT))
        tobblet = sorted(hiany - lista)
        if tobblet:
            for t in tobblet:
                print('  BUKÁS uj hiany, a lista nem bovulhet: %s::%s (teendo: `# ok: <azonosito>` vagy `# ok: NINCS`)' % t)
            return False
        uj = lista & hiany
    with open(os.path.join(ROOT, *NYITOTT.split('/')), 'w', encoding='utf-8', newline='\n') as f:
        f.write(''.join(s + '\n' for s in [NYITOTT_FEJ] + ['\t'.join(t) for t in sorted(uj)]))
    print('%s: %d sor' % (NYITOTT, len(uj)))
    return True


# ---------------------------------------------------------------------------
# rontasproba
# ---------------------------------------------------------------------------

def _alap_probak(jz, ut):
    """[(nev, jo)]: lezart N-tetel, a lista az ag alapjahoz merve, a FOAG-on beolvadt PR; a `git`/`szoveg` cserelve."""
    import contextlib
    import io
    g = globals()
    valodi_git, valodi_szoveg = g['git'], g['szoveg']
    lista = valodi_szoveg(NYITOTT).rstrip('\n').split('\n')
    szukebb = lista[:-1]

    def archivos(u):
        if u == 'NYITOTT_FELADATOK.md':
            return ''
        if u == 'archivum/NYITOTT_FELADATOK_lezart.md':
            return '* **N999999 — lezart tetel**\n'
        return valodi_szoveg(u)

    def lista_git(alapon, csucson):
        def hamis(*args, **kw):
            if args[0] == 'merge-base':
                return b'alapcommit\n'
            if args[:2] == ('cat-file', 'blob') and args[2].endswith(':' + NYITOTT):
                sorok = alapon if args[2].startswith('alapcommit:') else csucson
                return ('\n'.join(sorok) + '\n').encode('utf-8')
            return valodi_git(*args, **kw)
        return hamis

    def pr_git(*args, **kw):
        if args[0] == 'log' and FOAG in args:
            return b'foagmerge Merge pull request #999997 from x\n'
        if args[0] == 'diff' and args[-1] == 'foagmerge':
            return (ut + '\n').encode('utf-8')
        return valodi_git(*args, **kw)

    def ci_kimenet(alapon, csucson):
        g['git'] = lista_git(alapon, csucson)
        with contextlib.redirect_stdout(io.StringIO()) as ki:
            ci_kapu(jz)
        return ki.getvalue()

    try:
        g['szoveg'] = archivos
        j = Jegyzek()
        yield 'lezart (archivalt) N-tetel ervenyes', j.uj_hiba('N999999', ut) is None
        yield 'nem letezo N-tetel bukik', j.uj_hiba('N999998', ut) is not None
        g['szoveg'] = valodi_szoveg
        yield 'ci (d) lemaradt ag: a FOAG listaja szukebb, az agon nincs bovules', \
            '(d)' not in ci_kimenet(lista, szukebb)
        yield 'ci (d) bovites az ag alapjahoz kepest bukik', '(d)' in ci_kimenet(szukebb, lista)
        yield 'ci (c) lezart N-tetel regi emlitese nem buktat', '(c)' not in ci_kimenet(lista, lista)
        g['git'] = pr_git
        j = Jegyzek()
        yield 'PR a FOAG elso-szulo lancarol ervenyes', j.uj_hiba('#999997', ut) is None
        yield 'nem letezo PR bukik', j.uj_hiba('#999998', ut) is not None
    finally:
        g['git'], g['szoveg'] = valodi_git, valodi_szoveg


def onteszt(ref, jz):
    utak = lapgen_utak(ref)
    alap = blobok(ref, utak, True)
    fvk = {u: elemez(u, alap[u]) for u in utak}
    jelolt = [f for u in utak for f in fvk[u] if f.jegyek and ertekel(f, jz)[0] == 'hianyzo']
    jz.pr_fajlok(0)
    cel = pr_jo = pr_rossz = None
    for f in jelolt:
        for p in sorted(jz._merge, reverse=True)[:80]:
            if f.ut in jz.pr_fajlok(p):
                cel, pr_jo = f, p
                break
        if cel:
            break
    cel = cel or jelolt[0]
    pr_rossz = next(p for p in sorted(jz._merge, reverse=True) if cel.ut not in jz.pr_fajlok(p))
    ut, b = cel.ut, alap[cel.ut]
    dt_jo = max((d for d in jz.dt if re.fullmatch(r'DT\d+', d) and d not in jz.ervenytelen), key=lambda d: int(d[2:]))
    ervenytelen_db = len(jz.ervenytelen)
    dt_rossz = sorted(jz.ervenytelen)[0] if ervenytelen_db else 'DT999998'
    if not ervenytelen_db:  # ma nincs ⛔-s sor: beultetett bejegyzes
        jz.dt[dt_rossz], jz.ervenytelen[dt_rossz] = '| %s |' % dt_rossz, dt_jo

    def sorra(tartalom, i, fn):
        s = tartalom.splitlines(True)
        t = s[i - 1].rstrip(b'\r\n')
        s[i - 1] = fn(t) + s[i - 1][len(t):]
        return b''.join(s)

    def okkal(ertek, tartalom=None, sor=None):
        return sorra(tartalom or b, sor or cel.sor, lambda t: t + ('  # ok: %s' % ertek).encode())

    def egyben(utvonal, regi, uj):
        return {utvonal: (regi, uj)}

    def csere(minta, mire):
        for u in utak:
            s = alap[u].splitlines(True)
            for i, sor in enumerate(s):
                if re.search(minta, sor):
                    s[i] = re.sub(minta, mire, sor, count=1)
                    return egyben(u, alap[u], b''.join(s))
        raise SystemExit('önteszt: nincs minta %r' % minta)

    nemszabaly = next(f for u in utak for f in fvk[u] if not f.jegyek)
    hivatkozott = next((f, a) for u in utak for f in fvk[u] if f.jegyek
                       for _, a in sorted(azonositok(f.szoveg)) if re.fullmatch(r'DT\d+', a))
    hf, ha = hivatkozott
    s = alap[hf.ut].splitlines(True)
    kezd = max(0, hf.node.lineno - 8)
    for i in range(kezd, hf.node.end_lineno):
        if ha.encode() in s[i]:
            s[i] = s[i].replace(ha.encode(), b'')
    torolt = b''.join(s)
    stringben = csere(rb"= '([a-z]{3,})'", rb"= '\1  # ok: DT1'")

    esetek = [
        ('hibátlan: változás nélkül', {}, True),
        ('helyes # ok: DT', egyben(ut, b, okkal(dt_jo)), True),
        ('helyes NINCS', egyben(ut, b, okkal(NINCS)), True),
        ('helyes PR', egyben(ut, b, okkal('#%d' % pr_jo)) if pr_jo else {}, True),
        ('feltétel megfordítva', csere(rb'^(\s*)if not ', rb'\1if '), False),
        ('konstans átírva', csere(rb"== '([a-z]+)'", rb"== '\1x'"), False),
        ('sor beszúrva', egyben(ut, b, b'# x\r\n' + b), False),
        ('magyar mondat az ok-ban', egyben(ut, b, okkal('a döntés szerint így van')), False),
        ('nem létező DT', egyben(ut, b, okkal('DT999999')), False),
        ('⛔-s döntés (%s%s)' % (dt_rossz, '' if ervenytelen_db else ', beültetett'), egyben(ut, b, okkal(dt_rossz)), False),
        ('nem létező PR', egyben(ut, b, okkal('#999999')), False),
        ('PR, amely a fájlt nem érintette', egyben(ut, b, okkal('#%d' % pr_rossz)), False),
        ('helyes F241-K17', egyben(ut, b, okkal('F241-K17')), True),
        ('puszta K17', egyben(ut, b, okkal('K17')), False),
        ('helyes GK-08b', egyben(ut, b, okkal('GK-08b')), True),
        ('nem létező GK-08z', egyben(ut, b, okkal('GK-08z')), False),
        ('nem létező F241-K9999', egyben(ut, b, okkal('F241-K9999')), False),
        ('puszta F241', egyben(ut, b, okkal('F241')), False),
        ('ok-komment nem szabályfüggvényen',
         egyben(nemszabaly.ut, alap[nemszabaly.ut], okkal(dt_jo, alap[nemszabaly.ut], nemszabaly.sor)), False),
        ('ok-szöveg stringen belül', stringben, False),
        ('meglévő hivatkozás törölve', egyben(hf.ut, alap[hf.ut], torolt), False),
        ('tesztfájl módosítva', egyben(CSOMAG + 'tesztek/futtat.py', b'', b'x'), False),
        ('mérce módosítva', egyben(MERCE, b'', b'x'), False),
        ('új fájl', egyben(CSOMAG + 'uj.py', None, b'x = 1\n'), False),
        ('sorvég: a teljes fájl CRLF', egyben(ut, lf(b), lf(b).replace(b'\n', b'\r\n')), True),
        ('sorvég: magára álló CR', egyben(ut, lf(b), lf(b).replace(b'\n', b'\r', 1)), False),
    ]
    rossz = 0
    for nev, valt, zold in esetek:
        h = kapu(valt, jz)
        jo = (not h) == zold
        rossz += not jo
        print('  %s\t%s\telvárt %s, kapott %s%s' % ('OK ' if jo else 'HIBA', nev, 'ZÖLD' if zold else 'BUKÁS',
                                                  'BUKÁS' if h else 'ZÖLD', '\t' + h[0][:150] if h else ''))
    # a NINCS kulon szamolodik (nem "van")
    f2 = next(f for f in elemez(ut, okkal(NINCS)) if f.nev == cel.nev)
    jo = ertekel(f2, jz)[0] == 'nincs'
    rossz += not jo
    print('  %s\tNINCS külön számolva' % ('OK ' if jo else 'HIBA'))
    # --ci: a negy bukas es a zold, memoriaban
    a1, a2 = ('f.py', 'a'), ('f.py', 'b')
    ciesetek = [
        ('ci: zold', ci_hibak({a1}, [], {a1}, {a1, a2}), None),
        ('ci (a) uj hiany', ci_hibak({a1, a2}, [], {a1}, None), '(a)'),
        ('ci (b) rossz alak', ci_hibak({a1}, ok_hibak({ut: b'x = 1  # ok: valami\n'}, jz), {a1}, None), '(b)'),
        ('ci (b) nem letezo azonosito', ci_hibak({a1}, ok_hibak({ut: b'x = 1  # ok: DT999999\n'}, jz), {a1}, None),
         '(b)'),
        ('ci (c) elavult sor', ci_hibak({a1}, [], {a1, a2}, None), '(c)'),
        ('ci (d) bovult lista', ci_hibak({a1, a2}, [], {a1, a2}, {a1}), '(d)'),
    ]
    for nev, h, betu in ciesetek:
        jo = not h if betu is None else len(h) == 1 and h[0].startswith(betu)
        rossz += not jo
        print('  %s\t%s\t%s' % ('OK ' if jo else 'HIBA', nev, h[0][:100] if h else 'ZÖLD'))
    probak = list(_alap_probak(jz, ut))
    for nev, jo in probak:
        rossz += not jo
        print('  %s\t%s' % ('OK ' if jo else 'HIBA', nev))
    print('ÖNTESZT: %d eset, %d hibás' % (len(esetek) + 1 + len(ciesetek) + len(probak), rossz))
    return not rossz


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--alap')
    p.add_argument('--valtozas', action='store_true')
    p.add_argument('--minden', action='store_true')
    p.add_argument('--elso40', action='store_true')
    p.add_argument('--masodik40', action='store_true')
    p.add_argument('--nyom', nargs='+', action='append', metavar='FAJL::FUGGVENY')
    p.add_argument('--nyom-elso40', action='store_true')
    p.add_argument('--nyom-masodik40', action='store_true')
    p.add_argument('--lista', choices=('hianyzo', 'nincs', 'mind', 'elso40', 'masodik40'))
    p.add_argument('--gyanus', action='store_true')
    p.add_argument('--minta', type=int, metavar='N')
    p.add_argument('--onteszt', action='store_true')
    p.add_argument('--ci', action='store_true')
    p.add_argument('--nyitott-ir', action='store_true')
    p.add_argument('--nyitott-letrehoz', action='store_true')
    a = p.parse_args()
    if (a.elso40 or a.lista == 'elso40') and (a.masodik40 or a.lista == 'masodik40'):
        p.error('az első és a második 40 egyszerre nem kérhető')

    def feloldhato(r):
        ki = git('rev-parse', '--verify', '-q', r + '^{commit}', ok_hiba=True)
        return ki.decode().strip() if ki else None

    if a.ci or a.nyitott_ir or a.nyitott_letrehoz:
        jz = Jegyzek()
        jo = ci_kapu(jz) if a.ci else nyitott_ir(jz, a.nyitott_letrehoz)
        sys.exit(0 if jo else 1)

    ref = feloldhato(a.alap or ALAPTAG)
    if a.alap and not ref:
        raise SystemExit('ismeretlen --alap: %s' % a.alap)
    jz = Jegyzek(ref or 'HEAD')
    lista40, cimke = None, ''
    if a.elso40 or a.lista == 'elso40':
        lista40, cimke = elso40(ref or 'HEAD', jz), ' (első 40)'
    elif a.masodik40 or a.lista == 'masodik40':
        lista40, cimke = masodik40(ref or 'HEAD', jz), ' (második 40)'
    jo = True
    if a.onteszt:
        jo = onteszt(ref or 'HEAD', jz)
    elif a.nyom or a.nyom_elso40 or a.nyom_masodik40:
        celok = [c for resz in a.nyom or [] for c in resz]
        if a.nyom_elso40:
            celok += sorted(elso40(ref or 'HEAD', jz))
        if a.nyom_masodik40:
            celok += sorted(masodik40(ref or 'HEAD', jz))
        nyom(ref or 'HEAD', jz, list(dict.fromkeys(celok)))
    elif a.minta is not None:
        minta(ref or 'HEAD', jz, a.minta, lista40)
    elif a.gyanus:
        gyanus(ref or 'HEAD', jz)
    elif a.lista:
        al = Allapot(ref, jz)
        print('fajl\tfuggveny\tsor\tjegyek\tallapot\thivatkozasok')
        for f, all_, h, _ in al.tetelek:
            if a.lista == 'mind' or (a.lista == 'hianyzo' and all_ in ('hianyzo', 'gyenge')) \
                    or (a.lista == 'nincs' and all_ == 'nincs') \
                    or (a.lista in ('elso40', 'masodik40') and f.az in lista40):
                print('\t'.join((f.ut, f.nev, str(f.sor), f.jegyek, all_, ','.join(h))))
    elif a.valtozas or a.minden:
        if a.minden:
            jo = celteszt(Allapot(ref, jz), lista40, cimke)
        if not ref:
            print('VÁLTOZÁS-KAPU: BUKÁS: nincs alap commit (%s tag hiányzik); add meg: --alap REF' % ALAPTAG)
            jo = False
        else:
            jo = valtozas_kapu(ref, jz) and jo
        if a.minden:
            print('ÖSSZESÍTŐ: %s' % ('ZÖLD' if jo else 'BUKÁS'))
    else:
        jo = celteszt(Allapot(ref, jz), lista40, cimke)
    ki = sys.stderr if a.lista or a.minta is not None else sys.stdout
    print('scope=eszkozok/lapgen (tesztek nélkül) | forras=python %s %s; alap=%s | ts=%s'
          % (MERCE, ' '.join(sys.argv[1:]), ref or 'nincs (függvénylista a munkafából)',
             datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')), file=ki)
    sys.exit(0 if jo else (2 if (a.valtozas or a.minden) and not ref else 1))


if __name__ == '__main__':
    main()
