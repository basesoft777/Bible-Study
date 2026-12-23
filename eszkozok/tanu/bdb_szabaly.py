#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bdb_szabaly.py -- F241 KI22.16: két gépi számlálószabály a nyers BDB-re, a Sefaria-tanúval.

  L12      betűcsere: a BDB héber szavának mai alakja a Sefaria szócikkében sehol, a cserélt alak ugyanazon a helyen ott
           van; a Biblia-oldal a legközelebbi hivatkozástól kifelé haladva dől el.
  VERSHIV  hibás versszám: `pont` (a Sefaria ugyanazon a ponton ugyanabban a könyvben más verset idéz, és a szócikk
           Strongja az újban áll, a régiben nem) és `futam` (a hivatkozás melletti héber futam a hivatkozott versben
           nem áll, a fejezet más versében teljes egészében igen).

    python eszkozok/tanu/bdb_szabaly.py                        összesítő (írás nélkül)
    python eszkozok/tanu/bdb_szabaly.py --ir [--ts D]          naplok/TANU_meres/bdb_szabaly_{l12,vershiv}.tsv
    python eszkozok/tanu/bdb_szabaly.py --minta N [--mag M] [--jel J]    véletlen minta környezettel, kézi ítélethez

A Sefaria-archívum a tanu.py CACHE-e (env PARDES_TANU_BDB); nélküle 2-es kilépés, írás nélkül. A Sefaria szövege a
repóba nem kerül, csak a lenyomata. A szabályfüggvények mesterséges bemeneten futtathatók (teszt_bdb_szabaly.py), az
`l12_el` / `vershiv_el` / `cella_hash` az adatmérő élő hívásai. TSV: split('\\t'), csv modul nélkül.
"""
import argparse
import collections
import functools
import gc
import hashlib
import os
import random
import re
import subprocess
import sys
import time
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
ESZKOZOK = os.path.dirname(ITT)
REPO = os.path.dirname(ESZKOZOK)
for _p in (ESZKOZOK, ITT):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import tanu as T  # noqa: E402
from ki16_szamlalo import adat as K  # noqa: E402

BDB = 'konkordancia/BDB_teljes_unabridged.tsv'
VERSJEL = 'adat/bdb_vers_jelentes.tsv'
SZAKASZOK = 'adat/bdb_szakaszok.tsv'
SZAKASZ_HU = 'adat/bdb_szakasz_hu.tsv'
TAHOT = 'konkordancia/TAHOT_kivonat.tsv'
MERT_FAJLOK = (BDB, VERSJEL, SZAKASZOK, SZAKASZ_HU, TAHOT, 'konkordancia/Karoli_versmegfeleltetes.tsv',
               'konkordancia/BDB_strong_alias.tsv')
L12_TABLA = 'naplok/TANU_meres/bdb_szabaly_l12.tsv'
VERSHIV_TABLA = 'naplok/TANU_meres/bdb_szabaly_vershiv.tsv'
L12_OSZLOPOK = ['strong', 'poz', 'jel', 'mai_alak', 'javasolt_vaz', 'csere', 'vers', 'sefaria', 'el', 'cella_hash',
                'proveniencia']
VERSHIV_OSZLOPOK = ['strong', 'poz', 'jel', 'nyers', 'regi', 'uj', 'sefaria', 'sefaria_lenyomat', 'el', 'cella_hash',
                    'proveniencia']
L12_SZAMITO = ('egy_csere', 'ket_csere', 'alak_biblia')
L12_JELOLT = ('ketiv', 'betoldas', 'csak_sefaria', 'slot_nelkul')
VERSHIV_SZAMITO = ('pont', 'futam')
VERSHIV_JELOLT = ('pont_ketes', 'futam_tanu_nelkul', 'szamozas')
# a Tízparancsolat eltérő versszámozása: ettől a verstől a +3-as „eltérés” nem hiba
TIZPARANCSOLAT = {'5Móz 5': 17, '2Móz 20': 13}
EL_ABLAK = 200

V = functools.lru_cache(maxsize=None)(T.vaz)      # a Sefaria-szavak sokszor ismétlődnek
ELOTAGOK = 'איתנוהבכלמש'
# héber szó: betű, pont, hangsúly és az összetett jelek (U+FB1D–FB4F); a rafe (U+05BF) a tokenben marad, a `darab` vágja
TOK = re.compile('[\u0591-\u05bd\u05bf-\u05c2\u05c4-\u05c7\u05d0-\u05ea\ufb1d-\ufb4f]+')
BETU = re.compile('[\u05d0-\u05ea\ufb1d-\ufb4f]')
CIMKE = re.compile('<[^>]+>')
NEM_HEBER = re.compile('[^\u0591-\u05c7\u05d0-\u05ea\ufb1d-\ufb4f]|\u05be')

_SUB = collections.defaultdict(set)
for _a, _b in K._L12_CSERE:
    _SUB[V(_a)].add(V(_b))
    _SUB[V(_b)].add(V(_a))

# futam-kivágó az összetett (U+FB1D–FB4F) jelekkel együtt: a K._futam_* a sín-jelnél (U+FB2A…) elvágja a szót
_FUTAM_KAR = re.compile('[\u0591-\u05f4\ufb1d-\ufb4f\\[\\]()\' \u200e\u200f]')
_FUTAM_HEBER = re.compile('[\u0591-\u05f4\ufb1d-\ufb4f]')
# felsorolás (`, 7`) átugrása nincs: az utána álló zárójel az utolsó tagé
_FUTAM_UTAN = re.compile('^[ \u200e\u200f]*\\(\\s*((?:[\u0591-\u05f4\ufb1d-\ufb4f]+[ \u200e\u200f]*)+)')
# `Kt` a szó mellett (közte legfeljebb 6 elválasztó): a ketív-alak, nem betűcsere
_KT_UTANA = re.compile('^[ ,()\\[\\]\u200e\u200f]{1,6}Kt(?![A-Za-z])')
_KT_ELOTTE = re.compile('(?<![A-Za-z])Kt[ ,()\\[\\]\u200e\u200f]{1,6}$')


# ------------------------------------------------------------------ közös

def cella_hash(szoveg):
    """A cella teljes szövegének SHA-1-e (mint a beolvaszt.cella_hash)."""
    return hashlib.sha1(szoveg.encode('utf-8')).hexdigest()


def _nfc(s):
    return unicodedata.normalize('NFC', s)


@functools.lru_cache(maxsize=None)
def _tokenek(szoveg):
    """A szöveg héber tokenjei (NFC, `darab` szerint vágva); a geres melletti itt is token."""
    return frozenset(_nfc(sz) for m in TOK.finditer(_nfc(szoveg)) for _p, sz in darab(m))


def l12_el(strong, mai_alak, szovegek):
    """Él-e még a hibás alak (egész tokenként, nem részszóként): `szovegek` = {strong: [a szakaszok `szoveg` és
    `szoveg_hu` mezői]}."""
    a = _nfc(mai_alak)
    return any(a in _nfc(s) and a in _tokenek(s) for s in szovegek.get(strong, ()))     # az első csak gyorsít


def vershiv_el(strong, poz, regi, hivatkozasok):
    """Él-e még a hibás hivatkozás: `hivatkozasok` = {strong: [(poz, mt_vers)]} a bdb_vers_jelentes-ből."""
    return any(mt == regi and abs(p - int(poz)) <= EL_ABLAK for p, mt in hivatkozasok.get(strong, ()))


# ------------------------------------------------------------------ L12

def darab(m):
    """A token darabjai [(kezdet, szöveg)]: a rafe előtti betűnél szóhatár."""
    s = m.group()
    vag = [0]
    for r in re.finditer('\u05bf', s):
        i = r.start()
        while i > 0 and not BETU.match(s[i]):
            i -= 1
        if i > 0:
            vag.append(i)
    vag.append(len(s))
    return [(m.start() + a, s[a:b]) for a, b in zip(vag, vag[1:]) if b > a]


def szavak(t):
    """[(kezdet, eredeti, váz)] a szövegben; a geres melletti token nem szó, a kétbetűsnél rövidebb nem számít."""
    ki = []
    for m in TOK.finditer(t):
        if '׳' in t[max(0, m.start() - 1):m.start()] + t[m.end():m.end() + 1]:
            continue
        ki.extend((p, sz, V(sz)) for p, sz in darab(m))
    return [x for x in ki if len(x[2]) > 1]


def valtozatok(w):
    """{cserélt váz: (fajta, leírás, hely)}: 1 = egy betűpár, 2 = két külön hely (≥4 betű), 3 = egy fölös betű."""
    egy = {}
    for i, c in enumerate(w):
        for d in _SUB.get(c, ()):
            egy[w[:i] + d + w[i + 1:]] = (1, c + '>' + d, i)
    ki = dict(egy)
    if len(w) >= 4:
        for k, (_n, s, i) in egy.items():
            for j in range(i + 1, len(k)):
                for d in _SUB.get(k[j], ()):
                    ki.setdefault(k[:j] + d + k[j + 1:], (2, s + ',' + k[j] + '>' + d, i))
    if len(w) > 2:
        for i, c in enumerate(w):
            ki.setdefault(w[:i] + w[i + 1:], (3, '-' + c, i))
    ki.pop(w, None)
    return ki


def sefaria_szavai(bejegyzesek):
    """(a szócikk minden héber vázának halmaza, a futásonkénti vázsorok listája) a [(név, [HTML])] bejegyzésekből."""
    halmaz, sorok, latott = set(), [], set()
    for _nev, htmlek in bejegyzesek:
        t = CIMKE.sub('', ' '.join(htmlek))
        halmaz |= {V(x) for x in NEM_HEBER.split(t)}
        for m in TOK.finditer(t):
            if t[m.end():m.end() + 1] != '׳':
                halmaz.add(V(m.group()))
        q = tuple(V(sz) for m in TOK.finditer(t) for _p, sz in darab(m) if len(V(sz)) > 1)
        if q not in latott:
            latott.add(q)
            sorok.append(q)
    return halmaz, sorok


def slot_ablak(sorok, x, szomszedok):
    """A Sefaria-szósor első ablaka, ahol `x` ±3 szón belül közös szomszéddal áll; None, ha nincs."""
    for q in sorok:
        for k in range(len(q)):
            if q[k] == x:
                ablak = q[max(0, k - 3):k + 4]
                if szomszedok & (set(ablak) - {x}):
                    return ' '.join(ablak)
    return None


def vers_alakok(morfemak, n=5):
    """A vers 1..n egymás utáni morfémájának összeolvasott vázai; None, ha nincs a versben morféma."""
    if not morfemak:
        return None
    ki = set()
    for i in range(len(morfemak)):
        a = ''
        for j in range(i, min(i + n, len(morfemak))):
            a += morfemak[j]
            ki.add(a)
    return ki


def l12_jel(n, oszt, slot, hely, mai, csere):
    """A talált változat jele. `n` a fajta, `hely` a kieső betű indexe (fajta 3), `mai` a mai váz."""
    if oszt == 'sehol':
        return 'csak_sefaria'
    if slot:
        if n == 1 and oszt in ('vers', 'vers_elotag'):
            return 'egy_csere'
        if n == 2 and oszt == 'vers':
            return 'ket_csere'
        if n == 1 and oszt == 'biblia':
            return 'alak_biblia'
        if n == 3 and oszt == 'vers':
            c = csere[1:]
            szovegi_mem = c == V('ם') and hely == len(mai) - 1
            if c not in 'אהוי' and not szovegi_mem:
                return 'betoldas'
    return 'slot_nelkul'


def ketiv(cella, kezd, veg):
    """A [kezd, veg) szó mellett `Kt` áll."""
    return bool(_KT_UTANA.match(cella[veg:veg + 8]) or _KT_ELOTTE.search(cella[max(0, kezd - 9):kezd]))


def l12_szocikk(cella, hivatkozasok, bejegyzesek, alakok, bib_formak):
    """Egy szócikk találatai. `hivatkozasok`: [(kezdet, vég, mt_vers, karoli_vers)] kezdet szerint rendezve;
    `bejegyzesek`: a Sefaria [(név, [HTML])]; `alakok(karoli_vers)` → halmaz | None; `bib_formak`: a teljes TAHOT vázai.
    Az eredmény dict-ek: poz, mai_alak, javasolt_vaz, csere, vers, jel, ablak (a Sefaria-ablak, csak lenyomatolásra)."""
    halmaz, sorok = sefaria_szavai(bejegyzesek)
    toks = szavak(cella)
    ki = []
    for i, (p0, sz, w) in enumerate(toks):
        if w in halmaz:
            continue
        va = {x: c for x, c in valtozatok(w).items() if x in halmaz}
        if not va:
            continue
        e = p0 + len(sz)
        cand = ([r for r in hivatkozasok if r[0] >= e and r[0] - e <= 90][:3]
                + [r for r in hivatkozasok if r[1] <= p0 and p0 - r[1] <= 25][-1:])
        cand.sort(key=lambda r: min(abs(r[0] - e), abs(p0 - r[1])))
        oszt, x, vers = None, None, '-'
        for r in cand:
            h = alakok(r[3])
            if not h:
                continue
            if w in h:
                oszt = 'megvan'
                break
            j = [y for y in va if y in h]
            if j:
                x, oszt, vers = min(j, key=lambda y: (va[y][0],)), 'vers', r[2]
                break
            j = [y for y in va if len(y) > 2 and any(c + y in h for c in ELOTAGOK)]
            if j:
                x, oszt, vers = j[0], 'vers_elotag', r[2]
                break
        if oszt == 'megvan':
            continue
        if oszt is None:
            if w in bib_formak:
                continue
            j = [y for y in va if y in bib_formak]
            x, oszt = (j[0], 'biblia') if j else (next(iter(va)), 'sehol')
        szomszedok = {y[2] for y in toks[max(0, i - 3):i] + toks[i + 1:i + 4]}
        ablak = slot_ablak(sorok, x, szomszedok)
        n, csere, hely = va[x]
        jel = 'ketiv' if ketiv(cella, p0, e) else l12_jel(n, oszt, ablak is not None, hely, w, csere)
        ki.append({'poz': p0, 'mai_alak': sz, 'javasolt_vaz': x, 'csere': csere, 'vers': vers, 'jel': jel,
                   'ablak': ablak})
    return ki


# ------------------------------------------------------------------ VERSHIV

def pont_osztaly(regi_van, uj_van):
    """Csak az számít, ha a Strong az új helyen áll, a régin nem."""
    return 'pont' if uj_van and not regi_van else 'pont_ketes'


def pont_szocikk(mi, linklistak, van):
    """`mi`: [(poz, mt_vers)] poz szerint; `linklistak`: T.sefaria_linkek kimenete; `van(vers)` → a Strong áll-e ott.
    Visszaad: (találatok, {poz: (állapot 'egyezik'|'-', link)}, a szócikk idézte versek halmaza, {szám: darab})."""
    latott, listak = set(), []
    for lista in linklistak:
        k = tuple((x[1][0], x[3]) for x in lista)
        if k not in latott:
            latott.add(k)
            listak.append(lista)
    idx = []
    for lista in listak:
        ix = collections.defaultdict(list)
        for j, x in enumerate(lista):
            for cv in {x[2], x[3]}:
                ix[cv].append(j)
        idx.append(ix)
    cit = {v for lista in listak for y in lista for v in y[1]}
    bontva = [T._vers_bont(v) for _p, v in mi]
    cvs = [(x[1], x[2]) if x else None for x in bontva]
    talalat, allapot, szam = [], {}, collections.Counter()
    for i, x in enumerate(bontva):
        poz = mi[i][0]
        allapot[poz] = ('-', None)
        if not x:
            szam['nincs_pont'] += 1
            continue
        found = {}
        for lista, ix in zip(listak, idx):
            js = set()
            for d in (-1, 1):
                if 0 <= i + d < len(bontva):
                    for j0 in ix.get(cvs[i + d], ()):
                        js |= {j0 - d, j0 - 2 * d}
            for j in js:
                if 0 <= j < len(lista) and T._ponton(cvs, i, lista, j):
                    found[tuple(lista[j][1]) + (lista[j][3],)] = lista[j]
        if not found:
            szam['nincs_pont'] += 1
            continue
        me = '%s %d:%d' % x
        sajat = [f for f in found if me in f]
        if sajat or any((x[1], x[2]) in (f[2], f[3]) for f in found.values()):
            allapot[poz] = ('egyezik', found[sajat[0]] if sajat else next(iter(found.values())))
            if not sajat:
                szam['csak_konyv'] += 1
            continue
        us = {f[1][0] for f in found.values()}
        if len(us) > 1:
            szam['nincs_pont'] += 1
            continue
        u = us.pop()
        kesz = T._vers_bont(u)
        link = next(iter(found.values()))
        if kesz[0] != x[0]:
            szam['mas_konyv'] += 1
            talalat.append({'poz': poz, 'jel': None, 'uj': u, 'link': link})      # nem ide tartozik; a futam sem veheti
            continue
        talalat.append({'poz': poz, 'jel': pont_osztaly(van(me), van(u)), 'uj': u, 'link': link})
    return talalat, allapot, cit, szam


def futam_elol(t, poz):
    """A `poz` ELŐTT közvetlenül álló héber futam (NFD), vagy None. Ha a hivatkozás előtt `)` áll, a zárójeles futam
    az előtte álló hivatkozásé."""
    v = poz
    while v > 0 and t[v - 1] in ' \u200e\u200f':
        v -= 1
    if t[v - 1:v] == ')':
        return None
    k = v
    while k > 0 and _FUTAM_KAR.match(t[k - 1]):
        k -= 1
    while k < v and not _FUTAM_HEBER.match(t[k]):
        k += 1
    return unicodedata.normalize('NFD', t[k:v]) if k < v else None


def futam_utan(t, poz):
    """A `poz` UTÁN zárójelben álló héber futam (NFD), vagy None."""
    m = _FUTAM_UTAN.match(t[poz:poz + 400])
    return unicodedata.normalize('NFD', m.group(1)) if m else None


def cim_szo(w, alakok):
    """A futam szava a szócikk Strongjának alakja (toldalékkal is)."""
    return any(a and len(a) > 1 and (w == a or w.endswith(a) or (w.startswith(a) and len(w) - len(a) <= 3))
               for a in alakok)


def futam_keres(futam_szavak, vers, strong_van, alakok, halmaz, hol):
    """A célversek (Károli), vagy None. `halmaz(vers)` a vers szavai, `hol(szó)` a szót tartalmazó versek."""
    s = halmaz(vers)
    if s is None or not futam_szavak or any(w in s for w in futam_szavak):
        return None
    if len(futam_szavak) >= 2:
        korlat = 1
    elif not strong_van and cim_szo(futam_szavak[0], alakok):
        korlat = 3
    else:
        return None
    mind = set.intersection(*[set(hol(w)) for w in futam_szavak])
    fej = vers.rsplit(':', 1)[0] + ':'
    n0 = int(vers.rsplit(':', 1)[1])
    itt = sorted((u for u in mind if u.startswith(fej)), key=lambda u: int(u.rsplit(':', 1)[1]))
    if not 0 < len(itt) <= korlat or any(abs(int(u.rsplit(':', 1)[1]) - n0) <= 2 for u in itt):
        return None
    return itt


def szamozas(vers, celok):
    """A Tízparancsolat szakaszában a pontosan +3 versre álló cél számozási eltérés."""
    fej, n = vers.rsplit(':', 1)
    return (fej in TIZPARANCSOLAT and int(n) >= TIZPARANCSOLAT[fej]
            and any(u == '%s:%d' % (fej, int(n) + 3) for u in celok))


def futam_sefaria(allapot, cit, celok_mt, mt_vers):
    """`egyezik` (a Sefaria ugyanott ugyanazt a hibás helyet idézi), `cel_idezve` (a célverset idézi, a mait nem), `-`."""
    if allapot == 'egyezik':
        return 'egyezik'
    return 'cel_idezve' if celok_mt & cit and mt_vers not in cit else '-'


def futam_szocikk(cella, ds, allapot, cit, van, alakok, halmaz, hol, mt_alak, kihagy=()):
    """`ds`: [dict(poz, nyers, mt_vers, karoli_vers)] poz szerint; `mt_alak(karoli)` → az MT-számozású alakok."""
    ki = []
    for d in ds:
        v, p = d['karoli_vers'], d['poz']
        if p in kihagy or not v or not T._vers_bont(d['mt_vers']) or cella[p:p + len(d['nyers'])] != d['nyers']:
            continue
        if halmaz(v) is None:
            continue
        for f in (futam_elol(cella, p), futam_utan(cella, p + len(d['nyers']))):
            if not f:
                continue
            ws = K._futam_szavai(f)
            if not ws:
                continue
            celok = futam_keres(ws, v, van(d['mt_vers']), alakok, halmaz, hol)
            if not celok:
                continue
            mt = [sorted(mt_alak(u)) for u in celok]
            celok_mt = {x for l in mt for x in l}
            a, link = allapot.get(p, ('-', None))
            sf = futam_sefaria(a, cit, celok_mt, d['mt_vers'])
            if sf == 'cel_idezve':
                link = None
            jel = 'szamozas' if szamozas(v, celok) else 'futam' if sf != '-' else 'futam_tanu_nelkul'
            ki.append({'poz': p, 'jel': jel, 'nyers': d['nyers'],
                       'regi': d['mt_vers'], 'celok': celok_mt, 'link': link, 'sefaria': sf,
                       'uj': ' | '.join(l[0] if len(l) == 1 else u for l, u in zip(mt, celok))})
            break
    return ki


# ------------------------------------------------------------------ betöltés és mérés

def _sorok(ut):
    """[dict] a repóbeli TSV-ből (a `#` sorok nélkül)."""
    with open(os.path.join(REPO, *ut.split('/')), encoding='utf-8') as f:
        s = [x.rstrip('\r\n').split('\t') for x in f if x.strip() and not x.startswith('#')]
    return [dict(zip(s[0], r)) for r in s[1:]]


class Adat:
    """A mérés bemenetei (egyszer betöltve)."""

    def __init__(self, cache):
        sys.path.append(os.path.join(ESZKOZOK, 'olvaso_szerver'))
        import bdb_sefaria_tanu as ST
        import folt_szamlalo as F
        self.ref_versek = ST.ref_versek
        self.cellak = {d['Strong_padded']: d.get('Teljes_szocikk', '') for d in _sorok(BDB)}
        self.hiv = collections.defaultdict(list)
        for d in _sorok(VERSJEL):
            d['poz'] = int(d['poz']) if d['poz'].isdigit() else -1
            self.hiv[d['strong']].append(d)
        for v in self.hiv.values():
            v.sort(key=lambda d: d['poz'])
        self.szovegek = collections.defaultdict(list)
        for d in _sorok(SZAKASZOK):
            self.szovegek[d['strong']].append(d['szoveg'])
        for d in _sorok(SZAKASZ_HU):
            self.szovegek[d['strong']].append(d['szoveg_hu'])
        self.sef = T.sefaria_betolt(cache)
        self.m, self.biz, self.alias = F._konyvfeloldas_adat(REPO)
        self.tahot_formak = collections.defaultdict(list)
        self.strong_alak = collections.defaultdict(set)
        with open(os.path.join(REPO, *TAHOT.split('/')), encoding='utf-8') as f:
            next(f)
            for sor in f:
                p = sor.rstrip('\r\n').split('\t')
                if len(p) > 2:
                    if V(p[2]):
                        self.tahot_formak[p[0]].append(V(p[2]))
                    q = re.match(r'H0*(\d+)', p[1])
                    if q:
                        self.strong_alak[int(q.group(1))].add(K._heb(p[2]))
        self._alak = {}
        self.refs = {st: [(d['poz'], d['poz'] + len(d['nyers']), d['mt_vers'], d['karoli_vers']) for d in v]
                     for st, v in self.hiv.items()}
        self.bib_formak = set()
        for v in self.tahot_formak:
            self.bib_formak |= self.alakok(v)

    def alakok(self, vers):
        if vers not in self._alak:
            self._alak[vers] = vers_alakok(self.tahot_formak.get(vers))
        return self._alak[vers]

    def strongok(self, st):
        sn = self.m.strong_szam(st)
        return {sn} | self.alias.get(sn, set())

    def van(self, st, vers):
        k, c, v = T._vers_bont(vers)
        return any(self.biz.talal(s, k, c, v) for s in self.strongok(st))


def _ts_prov(st, poz, ts):
    return 'scope=%s @%d | forras=eszkozok/tanu/bdb_szabaly.py | ts=%s' % (st, poz, ts)


def l12_merese(a, ts):
    sorok = []
    for st, cella in a.cellak.items():
        if not re.match(r'^H\d', st) or not a.refs.get(st):
            continue
        bej = a.sef.get(T.nem_szam(st))
        if not bej:
            continue
        for x in l12_szocikk(cella, a.refs[st], bej, a.alakok, a.bib_formak):
            sorok.append(dict(x, strong=st, sefaria=T.idezet_lenyomat(x['ablak']) if x['ablak'] else '-',
                              el='igen' if l12_el(st, x['mai_alak'], a.szovegek) else 'nem',
                              cella_hash=cella_hash(cella), proveniencia=_ts_prov(st, x['poz'], ts)))
    return sorok


def vershiv_merese(a, ts):
    inv = collections.defaultdict(set)
    for v in K._tahot_versek():
        for x in K._halmaz(v):
            inv[x].add(v)
    k2m = collections.defaultdict(set)
    for ds in a.hiv.values():
        for d in ds:
            if d['karoli_vers'] and d['mt_vers']:
                k2m[d['karoli_vers']].add(d['mt_vers'])
    hely = {st: [(d['poz'], d['mt_vers']) for d in v] for st, v in a.hiv.items()}
    sorok, szam = [], collections.Counter()
    for st, ds in a.hiv.items():
        if a.m.strong_szam(st) is None:
            continue
        cella = a.cellak.get(st, '')
        van = lambda vers, st=st: a.van(st, vers)    # noqa: E731
        bej = a.sef.get(T.nem_szam(st))
        talalat, allapot, cit = [], {}, set()
        if bej:
            talalat, allapot, cit, n = pont_szocikk(hely[st], T.sefaria_linkek(bej, a.ref_versek), van)
            szam.update(n)
        else:
            szam['nincs_szocikk'] += len(ds)
        alak = set().union(*[a.strong_alak.get(int(re.sub(r'\D', '', str(s))), set()) for s in a.strongok(st)])
        nyersek = {d['poz']: d for d in ds}
        for x in talalat:
            if x['jel'] is None:
                continue
            d = nyersek[x['poz']]
            x.update(nyers=d['nyers'], regi=d['mt_vers'], sefaria='elter')
        futam = futam_szocikk(cella, ds, allapot, cit, van, alak, K._halmaz, lambda w: inv.get(w, ()),
                              lambda u: k2m.get(u, {u}), kihagy={x['poz'] for x in talalat})
        for x in [x for x in talalat if x['jel']] + futam:
            sorok.append(dict(x, strong=st,
                              sefaria_lenyomat=T.idezet_lenyomat(x['link'][4]) if x['link'] else '-',
                              el='igen' if vershiv_el(st, x['poz'], x['regi'], hely) else 'nem',
                              cella_hash=cella_hash(cella), proveniencia=_ts_prov(st, x['poz'], ts)))
    return sorok, szam


def _hash12(ut):
    with open(os.path.join(REPO, *ut.split('/')), 'rb') as f:
        return hashlib.sha256(f.read().replace(b'\r\n', b'\n')).hexdigest()[:12]


def _git_alap():
    """A mért fájlokat utoljára módosító commit (a tábla commitja nem változtatja meg, így újragenerálható bájtra)."""
    r = subprocess.run(['git', 'log', '-1', '--format=%H', '--'] + list(MERT_FAJLOK), cwd=REPO, capture_output=True,
                       text=True)
    return r.stdout.strip()[:12] or '?'


def fejlec(cim, ts, tovabbi=()):
    return ['GENERÁLT: eszkozok/tanu/bdb_szabaly.py --ir — kézzel nem szerkesztendő (F241 KI22.16; %s).' % cim,
            'forras: ' + ' + '.join('%s@%s' % (u, _hash12(u)) for u in MERT_FAJLOK),
            'alap: %s' % _git_alap(), 'proveniencia: forras=eszkozok/tanu/bdb_szabaly.py | ts=%s' % ts] + list(tovabbi)


def ir(l12, vershiv, szam, ts, gyoker=REPO):
    kulcs = lambda s: (s['strong'], s['poz'])    # noqa: E731
    T.tsv_ir(os.path.join(gyoker, *L12_TABLA.split('/')),
             fejlec('L12 betűcsere', ts, ['sorok: %d' % len(l12)]), L12_OSZLOPOK,
             sorted(l12, key=kulcs))
    T.tsv_ir(os.path.join(gyoker, *VERSHIV_TABLA.split('/')), fejlec('VERSHIV versszám', ts, [
        'sorok: %d' % len(vershiv),
        'lefedetlen: nincs_szocikk=%d nincs_pont=%d (hivatkozás, amelyen a `pont` próba nem futott le)' % (
            szam['nincs_szocikk'], szam['nincs_pont']),
        'nem_ide_tartozik: mas_konyv=%d csak_konyv=%d (a Sefaria más könyvet idéz; BDB-KONYVFELOLDAS)' % (
            szam['mas_konyv'], szam['csak_konyv'])]), VERSHIV_OSZLOPOK, sorted(vershiv, key=kulcs))


def osszesito(sorok, jelek):
    c = collections.Counter((s['jel'], s['el']) for s in sorok)
    return ', '.join('%s %d/%d' % (j, c[(j, 'igen')], c[(j, 'nem')]) for j in jelek)


def minta_kiir(sorok, cellak, n, mag, jel):
    l = [s for s in sorok if not jel or s['jel'] == jel]
    random.seed(mag)
    for s in random.sample(l, min(n, len(l))):
        t = cellak[s['strong']]
        kornyezet = t[max(0, s['poz'] - 60):s['poz'] + 70].replace('\n', ' ')
        if 'mai_alak' in s:
            fej = '%s -> %s (%s, %s)' % (s['mai_alak'], s['javasolt_vaz'], s['csere'], s['vers'])
        else:
            fej = '%s -> %s (%s, sefaria=%s)' % (s['regi'], s['uj'], s['nyers'], s['sefaria'])
        print('%s @%d %s el=%s | %s | %s' % (s['strong'], s['poz'], s['jel'], s['el'], fej, kornyezet))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ir', action='store_true', help='a két tábla írása a naplok/TANU_meres alá')
    ap.add_argument('--ts', default=time.strftime('%Y-%m-%d'))
    ap.add_argument('--minta', type=int)
    ap.add_argument('--mag', type=int, default=1)
    ap.add_argument('--jel')
    a = ap.parse_args(argv)
    if not os.path.isdir(T.CACHE):
        print('HIBA: nincs Sefaria-archívum (%s; PARDES_TANU_BDB). Semmi nem íródott.' % T.CACHE, file=sys.stderr)
        return 2
    t0 = time.perf_counter()
    gc.disable()      # sok százezer élő objektum mellett a ciklikus szemétgyűjtő a futás jó részét elvinné
    adat = Adat(T.CACHE)
    l12 = l12_merese(adat, a.ts)
    vershiv, szam = vershiv_merese(adat, a.ts)
    if a.ir:
        ir(l12, vershiv, szam, a.ts)
    print('L12 (él/nem él): ' + osszesito(l12, L12_SZAMITO + L12_JELOLT))
    print('VERSHIV (él/nem él): ' + osszesito(vershiv, VERSHIV_SZAMITO + VERSHIV_JELOLT))
    print('VERSHIV lefedetlen: nincs_szocikk=%d nincs_pont=%d' % (szam['nincs_szocikk'], szam['nincs_pont']))
    print('VERSHIV nem ide tartozik: mas_konyv=%d csak_konyv=%d' % (szam['mas_konyv'], szam['csak_konyv']))
    if a.minta:
        minta_kiir(l12 + vershiv, adat.cellak, a.minta, a.mag, a.jel)
    print('idő: %.1f s' % (time.perf_counter() - t0))
    return 0


if __name__ == '__main__':
    sys.exit(main())
