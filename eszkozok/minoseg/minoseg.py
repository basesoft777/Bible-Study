#!/usr/bin/env python
"""Minőségőr (241 KI22.14): a láncok előtti ismert jó állapot rögzítése és az utána-ellenőrzés.

Hívás:
    python eszkozok/minoseg/minoseg.py rogzit [--alap REF] [--elfogad LÁNC:Mx=ÉRTÉK ... --indok "…"]
    python eszkozok/minoseg/minoseg.py minta --lanc NÉV [--iro NÉV] [--naplo DIR]
    python eszkozok/minoseg/minoseg.py ellenoriz [--lanc NÉV] [--alap REF] [--naplo DIR]

Az alap egy git-commit (`naplok/MINOSEG_meres/alap.tsv`); a mai állapot a munkafa (nem commitolt módosítás is).
Az ellenőrzés halmozott: az alap óta írt összes lánc-napló együtt a megengedett változás.

Kilépési kód: 0 = minden mérce teljesül · 1 = legalább egy sérül (vagy a vak minta hiányzik) · 2 = nem futtatható.

Mért fájlok (`mert_fajl`): a `konkordancia/` és az `adat/` szótári táblái; a `*.md` és a többi `adat/` tábla nem (a futás
név szerint kiírja őket).

Elfogadás (`rogzit`): ha a régi alaphoz képest mérce sérül, az új alap csak akkor rögzül, ha minden bukás minden lánca
és mérője külön, a mért értékkel meg van nevezve (`--elfogad thayer:M3=ISMERT/ÖSSZ`; M2-nél táblánként:
`lancon_kivul:M2:adat/x.tsv=…`), és van `--indok`; különben a rögzítés név szerint megáll, kiírja a pontos parancsot, az
alapfájl nem változik (az alap egy commit: mérőnként a régi értéket nem lehet megtartani). Az érték M3-nál az új arány,
a többinél `darab-lenyomat` (M1 elveszett hivatkozás, M2 megváltozott kulcs, M4 a lánc elemei, M5 hibás sor), tehát más
adatra ugyanaz a parancs megáll. A lánc a naplómappa neve. M4: a minta lánca (a `rogzit`-nél az elavult minta is bukás);
M1, M3: a megváltozott szótártáblát író összes lánc; M5: a sort író összes lánc; amit egy napló sem fed, az és minden
M2-bukás lánca `lancon_kivul`. Nem bukó pár megnevezése is megállít. Az elfogadás az alapfájlban
`elfogadott_elteres LÁNC:Mx[:tábla]` sor (indok, érték, bukás; a nap a proveniencia `ts=`-e), és az újrarögzítés megőrzi.
A `rogzit` megáll `--naplo` mellett, nem commitolt naplónál, és ha a korábban commitolt alapfájl hiányzik.

Mércék (naplok/F241_EGYADAT_TERV_2026-12-22.md, 5. pont):
  M1 igazolt hely  — azokból a hivatkozásokból (Strong, Károli-vers; darabszámmal), amelyeket ma a TAHOT (BDB), ill. a
                     TAGNT (Thayer) igazol, egy sem veszhet el saját naplósor nélkül (`elveszett_vers` + nem üres `indok`).
  M2 bájtazonosság — a mért fájlokban a naplózott kulcsú sorokon kívül minden bájtazonos, a sorrend is. Kivétel: a fájl
                     eleji `#` sorok és a `ts=` dátum.
  M3 arány         — a BDB héber szavai közül a Maculában ismertek aránya és a Thayer görög szavai közül a TAGNT, LXX,
                     Macula és LSJ-címszó alakjaiban ismertek aránya nem csökkenhet.
  M4 vak minta     — láncanként, a lánc saját naplója szerinti változásokból: legfeljebb 150 sor, ezen felül legfeljebb
                     150 szórendcsere-sor és minden nem dönthető szórendcsere; nem az ítéli, aki írta; 0 `hiba`.
  M5 szórend       — minden beírt héber szórendcsere új szomszéd szópárját a Macula EGÉSZ SZAVAKKAL, egy versen
                     belül igazolja (mind, nem minta; a `valodi_sorrend` sorok nem tanúk); ha a
                     fordított rendet is igazolja, a sor „nem dönthető”, és kötelezően a vak mintába kerül. Kivétel
                     (a szerkesztő, 2026-12-23): a rögzített `bdb_pr` napló érvényes `ATEMELT::` cseréjének helyén álló
                     szópár (`eszkozok/beolvaszto/atemelt.py`); a számuk a kimenetben áll.

Napló (bemenet; `naplok/BEOLVASZTAS/<lánc>/*.tsv`), fejléces TSV, kétféle alakban:
  (a) a közös beolvasztóé (KI23.1): `tabla`, `kulcs` = `oszlop=érték|…` (a többi oszlopból az `indok` számít);
  (b) kiegészítő sorok (generált táblák egyéb változása, `#fejlec`, `#torolt`, elveszett vers):
  `fajl` (repó-relatív út), `kulcs`; szükség szerint `iro`, `indok`, `elveszett_vers` (M1; soronként egy elveszett
  hivatkozás).
  A `kulcs` a tábla kulcsoszlopai (`KULCSOSZLOPOK`; a fel nem soroltnál a sor eleji legrövidebb egyedi oszlopsor) `|`-jellel;
  a kulcs eleje is jó (`H0001` minden `H0001|…` sort fed; a `szotar`-ral kezdődő tábláknál legalább `szotar|strong`).
  A `SZARMAZTATOTT` (generált) táblákban a forrásukban naplózott Strong sorai naplózottnak számítanak.
  Az író (M4): a napló `iro` oszlopa vagy a `minta --iro NÉV`; az `itelo` egyikkel sem lehet azonos.
  Fejléc-változás: `kulcs` = `#fejlec` (az összevetés a közös oszlopokon fut). Törölt tábla: `kulcs` = `#torolt`.
"""
import argparse
import collections
import datetime
import hashlib
import io
import os
import random
import re
import subprocess
import sys
import unicodedata

ITT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(ITT))
sys.path.insert(0, os.path.join(REPO, 'eszkozok'))

import folt_szamlalo  # noqa: E402
from cremer_ocr_javit import elonormalizal  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ALAP_UT = 'naplok/MINOSEG_meres/alap.tsv'
MERES_DIR = 'naplok/MINOSEG_meres'
NAPLO_DIR = 'naplok/BEOLVASZTAS'
# a beolvasztó tiltólistája (`atemelt.py` TILTO, TILTO_OSZLOPOK): elvetett cserék, nem napló
TILTO_NEV, TILTO_FEJ = 'elutasitott_cserek.tsv', {'tabla', 'kulcs', 'mezo', 'regi', 'uj', 'ok', 'forras'}
# a `tobbi` lánc beolvasztó-bemeneti listái és a régi alak mérési táblája: naplóalakúak, de nem naplók; csak a pontos, teljes relatív útvonal számít
BEMENETI_LISTAK = frozenset('naplok/BEOLVASZTAS/tobbi/%s' % n for n in (
    'lsj_csere.tsv', 'lsj_csere_irhato.tsv', 'lsj_potszoveg_csere.tsv', 'lxx_csere.tsv', 'lxx_csere_irhato.tsv',
    'regi_proba_meres.tsv'))
ADAT_DIROK = ('adat', 'konkordancia')
MINTA_MERET = 150
LANCON_KIVUL = 'lancon_kivul'     # a `rogzit --elfogad` lánca annak, amit egyetlen napló sem fed
ELFOGAD_SOR = 'elfogadott_elteres'
ELFOGAD_ALAK = ('--elfogad LÁNC:Mx=ÉRTÉK (Mx: M1–M5, ismételhető; M2: lancon_kivul:M2:TÁBLA=ÉRTÉK) --indok "…"; '
                'az ÉRTÉK-et a `rogzit` írja ki')
# Az `adat/` mért (szótári) táblái; a `konkordancia/` egésze mért.
MERT_ADAT_RX = re.compile(r'^adat/(kulso/lxx_[^/]*|bdb_[^/]*|thayer_[^/]*|sece_[^/]*|lsj_[^/]*|lxx_strong_javitas|forditasok|'
                          r'szotar_hu_javitas|szotar_szakasz_cimke|kapcsolatok|licencek)\.tsv$')
KULCSOSZLOPOK = {
    'adat/bdb_szakaszok.tsv': ('strong', 'sorszam'), 'adat/bdb_szakasz_hu.tsv': ('strong', 'sorszam'),
    'adat/bdb_vers_jelentes.tsv': ('strong', 'sorszam'), 'adat/thayer_szakaszok.tsv': ('strong', 'sorszam'),
    'adat/thayer_vers_jelentes.tsv': ('strong', 'sorszam'),
    'adat/forditasok.tsv': ('szotar', 'strong', 'jelentes_szam', 'entry_id', 'mezo'),
    'adat/szotar_hu_javitas.tsv': ('szotar', 'strong', 'kulcs', 'hibas_alak'),
    'adat/szotar_szakasz_cimke.tsv': ('szotar', 'strong', 'bdb_id', 'szakasz'),
    'adat/bdb_forras_javitas.tsv': ('strong', 'sorszam', 'hiba', 'szo_sorszam', 'elofordulas', 'forras_alak'),
    'adat/bdb_igehely_javitas.tsv': ('strong', 'forras_hivatkozas'),
    'adat/sece_betucsere_itelet.tsv': ('strong', 'sece_alak'), 'adat/sece_javitas.tsv': ('strong', 'forras_alak'),
    'adat/kapcsolatok.tsv': ('forras_igehely', 'cel_igehely'),
}
# A napló-kulcs legkisebb mélysége (különben egy `BDB` sor az egész tábla felét fedné).
MIN_MELYSEG = {'adat/forditasok.tsv': 2, 'adat/szotar_hu_javitas.tsv': 2, 'adat/szotar_szakasz_cimke.tsv': 2}
# Generált tábla -> (szótár, a forrásfájlok mintája): a forrásban naplózott Strong sorai naplózottak.
SZARMAZTATOTT = {
    'adat/bdb_vers_jelentes.tsv': ('BDB', re.compile(r'^(adat/bdb_|konkordancia/BDB_|adat/forditasok)')),
    'adat/bdb_szakasz_hu.tsv': ('BDB', re.compile(r'^(adat/bdb_|konkordancia/BDB_|adat/forditasok)')),
    'adat/thayer_vers_jelentes.tsv': ('Thayer', re.compile(r'^(adat/thayer_|konkordancia/Thayer_|adat/forditasok)')),
}
# Generált index, amelyben a `sorszam` csak sorrend: az átszámozás nem mintaelem.
ATSZAMOZHATO = ('adat/bdb_vers_jelentes.tsv', 'adat/thayer_vers_jelentes.tsv')
VT = {'BDB': ('adat/bdb_vers_jelentes.tsv', 'konkordancia/TAHOT_kivonat.tsv'),
      'Thayer': ('adat/thayer_vers_jelentes.tsv', 'konkordancia/TAGNT_kivonat.tsv')}
# A szót kettévágó jelek a héber szavakon belül (CGJ, geresh, irányjelek, hibás vezérlőkarakterek).
SZOTORO_RX = re.compile('[\u034f\u05f3\u200c-\u200f\x80-\x9f]')
GOROG_RX = re.compile('[\u0370-\u03ff\u1f00-\u1fff]{2,}')
TS_RX = re.compile(rb'ts=\d{4}-\d{2}-\d{2}')


class NemFuttathato(Exception):
    pass


# --- olvasás ---------------------------------------------------------------------------------------------------------

def git(gy, *args):
    p = subprocess.run(['git', '-C', gy, '-c', 'core.quotepath=off'] + list(args), capture_output=True)
    if p.returncode:
        raise NemFuttathato('git %s: %s' % (' '.join(args), p.stderr.decode('utf-8', 'replace').strip()))
    return p.stdout


def alap_bajt(gy, ref, ut):
    """A fájl tartalma az alap-commitban; None, ha ott nincs."""
    p = subprocess.run(['git', '-C', gy, 'cat-file', 'blob', '%s:%s' % (ref, ut)], capture_output=True)
    return p.stdout if p.returncode == 0 else None


def mai_bajt(gy, ut):
    t = os.path.join(gy, ut)
    if not os.path.isfile(t):
        return None
    with open(t, 'rb') as f:
        return f.read()


def sorok(bajt):
    """A tartalom sorai (bájtban, `\\r` megtartva) a fájl eleji `#` sorok nélkül, a `ts=` dátum semlegesítve."""
    if bajt is None:
        return []
    ls = bajt.split(b'\n')
    i = 0
    while i < len(ls) and ls[i].startswith(b'#'):
        i += 1
    return [TS_RX.sub(b'ts=*', s) for s in ls[i:]]


def tablazat(bajt):
    """[{oszlop: érték}] a `split('\\t')` olvasással."""
    ls = [s.rstrip(b'\r').decode('utf-8') for s in sorok(bajt)]
    if not ls:
        return []
    fej = ls[0].lstrip('\ufeff').split('\t')
    return [dict(zip(fej, s.split('\t'))) for s in ls[1:] if s]


def mezok(sor):
    return sor.rstrip(b'\r').decode('utf-8', 'replace').lstrip('\ufeff').split('\t')


def kulcsoszlopok(ut, regi_ls, uj_ls):
    """A kulcsoszlopok indexei a (közös) fejléc szerint; fel nem sorolt táblánál a legrövidebb egyedi oszlopsor."""
    ls = regi_ls or uj_ls
    fej = mezok(ls[0]) if ls else []
    nevek = KULCSOSZLOPOK.get(ut)
    if nevek:
        return [fej.index(n) for n in nevek if n in fej] or [0]
    tablak = [[mezok(s) for s in t[1:] if s] for t in (regi_ls, uj_ls) if t]
    for k in range(1, len(fej) + 1):
        if all(len({tuple(m[:k]) for m in t}) == len(t) for t in tablak):
            return list(range(k))
    return list(range(max(len(fej), 1)))


def kulcsolo(idx):
    def kulcs(sor):
        m = mezok(sor)
        return '|'.join(m[i] if i < len(m) else '' for i in idx)
    return kulcs


# --- napló -----------------------------------------------------------------------------------------------------------

def naplo_olvas(gy, dirok, ref):
    """[naplósor-dict, `_lanc` = a naplófájl mappájának neve]. Az alapban már meglévő sor nem számít: amit leír, az az
    alap része, új változást nem engedhet meg. A tiltólista nem napló: a rajta álló csere épp nem élhet."""
    nsorok = []
    for d in dirok:
        for gyoker, _al, nevek in sorted(os.walk(os.path.join(gy, d))):
            for nev in sorted(nevek):
                if not nev.endswith('.tsv'):
                    continue
                ut = os.path.join(gyoker, nev)
                rel = os.path.relpath(ut, gy).replace(os.sep, '/')
                if rel in BEMENETI_LISTAK:
                    print('  kivétel: beolvasztó-bemeneti lista, nem napló, kimarad: %s' % rel)
                    continue
                with open(ut, 'rb') as f:
                    tabla = tablazat(f.read())
                if nev == TILTO_NEV or tabla and set(tabla[0]) == TILTO_FEJ:
                    continue
                if not tabla or not {'fajl', 'tabla'} & set(tabla[0]) or 'kulcs' not in tabla[0]:
                    print('  figyelem: nem naplóalak (nincs `fajl`/`tabla` és `kulcs` oszlop), kimarad: %s' % rel)
                    continue
                regi = collections.Counter(tuple(sorted(r.items())) for r in tablazat(alap_bajt(gy, ref, rel)))
                for r in tabla:
                    k = tuple(sorted(r.items()))
                    if regi[k]:
                        regi[k] -= 1
                    elif (r.get('fajl') or r.get('tabla')) and r.get('kulcs'):
                        r['_lanc'] = os.path.basename(gyoker)
                        nsorok.append(r)
    return szarmaztat(kibont(gy, ref, nsorok))


def kibont(gy, ref, nsorok):
    """A beolvasztó `tabla` + `oszlop=érték` sorai a mi alakunkra: annyi sor, ahány kulcsot a feltétel fed (régi és új)."""
    ki, feltetelesek = [], collections.defaultdict(list)
    for r in nsorok:
        if r.get('fajl'):
            ki.append(r)
        else:
            feltetelesek[r['tabla']].append(r)
    for ut, rs in feltetelesek.items():
        r_ls, u_ls = sorok(alap_bajt(gy, ref, ut)), sorok(mai_bajt(gy, ut))
        k = kulcsolo(kulcsoszlopok(ut, r_ls, u_ls))
        index = collections.defaultdict(lambda: collections.defaultdict(list))  # oszlopnevek -> értékek -> naplósorok
        for r in rs:
            felt = dict(x.partition('=')[::2] for x in r['kulcs'].split('|'))
            nevek = tuple(sorted(felt))
            index[nevek][tuple(felt[n] for n in nevek)].append(r)
        latott = set()
        for ls in (r_ls, u_ls):
            fej = mezok(ls[0]) if ls else []
            for nevek, ertekek in index.items():
                if not all(n in fej for n in nevek):
                    continue
                idx = [fej.index(n) for n in nevek]
                for sor in ls[1:]:
                    if not sor:
                        continue
                    m = mezok(sor)
                    for r in ertekek.get(tuple(m[i] if i < len(m) else '' for i in idx), ()):
                        kulcs = k(sor)
                        if (id(r), kulcs) not in latott:
                            latott.add((id(r), kulcs))
                            ki.append(dict(r, fajl=ut, kulcs=kulcs))
    return ki


def szarmaztat(nsorok):
    """A generált táblák sorai a forrásban naplózott Strongokra (a lánc és az író öröklődik)."""
    ki, latott = list(nsorok), set()
    for r in nsorok:
        reszek = r['kulcs'].split('|')
        strong = next((x for x in reszek if re.match(r'^[HG]\d{4}$', x)), None)
        if not strong:
            continue
        for ut, (szotar, minta) in SZARMAZTATOTT.items():
            if not minta.match(r['fajl']) or r['fajl'] == ut:
                continue
            if r['fajl'] == 'adat/forditasok.tsv' and reszek[0] != szotar:
                continue
            jel = (ut, strong, r['_lanc'], r.get('iro', ''))
            if jel not in latott:
                latott.add(jel)
                ki.append({'fajl': ut, 'kulcs': strong, '_lanc': r['_lanc'], 'iro': r.get('iro', '')})
    return ki


def naplo_kulcsok(nsorok):
    d = collections.defaultdict(set)
    for r in nsorok:
        d[r['fajl']].add(r['kulcs'])
    return d


def fedett(ut, kulcs, naplozott):
    if kulcs in naplozott:
        return True
    reszek = kulcs.split('|')
    return any('|'.join(reszek[:i]) in naplozott for i in range(MIN_MELYSEG.get(ut, 1), len(reszek)))


# --- M2: bájtazonosság -----------------------------------------------------------------------------------------------

def mert_fajl(ut):
    if ut.endswith('.md'):
        return False
    return ut.startswith('konkordancia/') or bool(MERT_ADAT_RX.match(ut))


def valtozott_fajlok(gy, ref):
    ki = git(gy, 'diff', '--name-only', '--no-renames', '-z', ref, '--', *ADAT_DIROK)
    uj = git(gy, 'ls-files', '--others', '--exclude-standard', '-z', '--', *ADAT_DIROK)
    return sorted({p.decode('utf-8') for p in (ki + uj).split(b'\0') if p})


def vetit(ls, oszlopok):
    """A sorok a megadott nevű oszlopokra szűkítve (fejléc-változásnál)."""
    fej = mezok(ls[0])
    idx = [fej.index(n) for n in oszlopok]
    ki = []
    for s in ls:
        if not s:
            ki.append(s)
            continue
        m = s.rstrip(b'\r').decode('utf-8', 'replace').lstrip('\ufeff').split('\t')
        vege = '\r' if s.endswith(b'\r') else ''
        ki.append(('\t'.join(m[i] if i < len(m) else '' for i in idx) + vege).encode('utf-8'))
    return ki


def bajt_ellenoriz(gy, ref, naplozott):
    """(hibák, {fajl: [(kulcs, régi sorok, új sorok)]}, nem mért változott fájlok)."""
    hibak, valtozasok, nem_mert = [], {}, []
    for ut in valtozott_fajlok(gy, ref):
        if not mert_fajl(ut):
            nem_mert.append(ut)
            continue
        regi, uj = alap_bajt(gy, ref, ut), mai_bajt(gy, ut)
        if not ut.endswith('.tsv'):
            hibak.append('%s: megváltozott nem-TSV adatfájl (naplóval nem fedhető)' % ut)
            continue
        r_ls, u_ls = sorok(regi), sorok(uj)
        if r_ls == u_ls and uj is not None and regi is not None:
            continue
        nk = naplozott.get(ut, set())
        if regi is None and not nk:
            hibak.append('%s: új tábla napló nélkül' % ut)
        torolt = uj is None and '#torolt' in nk
        if uj is None and not torolt:
            hibak.append('%s: törölt tábla (`#torolt` naplósor nélkül)' % ut)
        if r_ls and u_ls and mezok(r_ls[0]) != mezok(u_ls[0]) and '#fejlec' in nk:
            kozos = [n for n in mezok(r_ls[0]) if n in mezok(u_ls[0])]
            r_ls, u_ls = vetit(r_ls, kozos), vetit(u_ls, kozos)
        idx = kulcsoszlopok(ut, r_ls, u_ls)
        k = kulcsolo(idx)

        def csoport(ls):
            d = collections.OrderedDict()
            for s in ls[1:]:
                if s:
                    d.setdefault(k(s), []).append(s)
            return d
        rc, uc = csoport(r_ls), csoport(u_ls)
        kulcsok = list(rc) + [x for x in uc if x not in rc]
        valt = [(x, rc.get(x, []), uc.get(x, [])) for x in kulcsok if rc.get(x, []) != uc.get(x, [])]
        valtozasok[ut] = valt
        kivul = [] if torolt else [x for x, _r, _u in valt if not fedett(ut, x, nk)]
        if kivul:
            hibak.append('%s: %d naplón kívüli megváltozott kulcs (pl. %s)' % (ut, len(kivul), ', '.join(kivul[:5])))
        tobbes = [x for x, r, u in valt if len(r) > 1 or len(u) > 1]
        if tobbes and not torolt:
            hibak.append('%s: %d megváltozott kulcs nem egyedi (pl. %s): a naplózás nem soronkénti'
                         % (ut, len(tobbes), ', '.join(tobbes[:3])))

        def maradek(ls):
            return [s for i, s in enumerate(ls) if i == 0 or not s or not fedett(ut, k(s), nk)]
        if regi is not None and uj is not None and not kivul and maradek(r_ls) != maradek(u_ls):
            hibak.append('%s: a naplón kívüli rész nem bájtazonos (fejléc, sorrend, üres sor vagy sorvég)' % ut)
    return hibak, valtozasok, nem_mert


# --- M1: igazolt helyek ----------------------------------------------------------------------------------------------

def biblia_strong(bajt):
    d = collections.defaultdict(set)
    for r in tablazat(bajt):
        m = re.match(r'^[HG]0*(\d+)', r.get('Strong-szám', ''))
        if m:
            d[r['Igehely']].add(int(m.group(1)))
    return d


def igazolt_helyek(vt_bajt, biblia):
    """Counter{(strong, Károli-vers): hivatkozások száma}."""
    ki = collections.Counter()
    for r in tablazat(vt_bajt):
        v = r.get('karoli_vers', '')
        m = re.match(r'^[HG]0*(\d+)', r.get('strong', ''))
        if v and m and r.get('szurt') != '1' and int(m.group(1)) in biblia.get(v, ()):
            ki[(r['strong'], v)] += 1
    return ki


def igazolt_meres(gy, ref):
    """{szótár: (alap-Counter, mai Counter)}. A Bibliát mindkét oldalon az alapból olvassuk: a tanú nem mozoghat."""
    ki = {}
    for szotar, (vt, bib) in VT.items():
        b = alap_bajt(gy, ref, bib)
        regi = alap_bajt(gy, ref, vt)
        if b is None or regi is None:
            raise NemFuttathato('az alapban nincs %s vagy %s' % (vt, bib))
        biblia = biblia_strong(b)
        ki[szotar] = (igazolt_helyek(regi, biblia), igazolt_helyek(mai_bajt(gy, vt), biblia))
    return ki


def igazolt_ellenoriz(meres, nsorok):
    hibak = []
    for szotar, (regi, uj) in meres.items():
        vt = VT[szotar][0]
        okolt = collections.Counter((r['kulcs'].split('|')[0], r['elveszett_vers']) for r in nsorok
                                    if r['fajl'] == vt and r.get('elveszett_vers') and r.get('indok', '').strip())
        veszett = (regi - uj) - okolt
        if veszett:
            hibak.append('%s: %d igazolt hivatkozás veszett el naplózott ok nélkül (pl. %s)'
                         % (szotar, sum(veszett.values()), ', '.join('%s %s' % x for x in sorted(veszett)[:5])))
    return hibak


# --- M3: arányok -----------------------------------------------------------------------------------------------------

def gorog_alakok(gy):
    alakok = set()
    for r in tablazat(mai_bajt(gy, 'konkordancia/TAGNT_kivonat.tsv')):
        alakok.add(elonormalizal(r.get('Ragozott alak', '')))
        alakok.add(elonormalizal(r.get('Szótő', '')))
    lxx = os.path.join(gy, 'konkordancia', 'LXX_OS')
    for nev in sorted(os.listdir(lxx)) if os.path.isdir(lxx) else []:
        if nev.endswith('.tsv'):
            for r in tablazat(mai_bajt(gy, 'konkordancia/LXX_OS/' + nev)):
                alakok.add(elonormalizal(r.get('szoalak', '')))
                alakok.add(elonormalizal(r.get('lemma', '')))
    for r in tablazat(mai_bajt(gy, 'konkordancia/Macula_gorog.tsv')):
        alakok.add(elonormalizal(r.get('szo', '')))
        alakok.add(elonormalizal(r.get('lemma', '')))
    for r in tablazat(mai_bajt(gy, 'konkordancia/LSJ_teljes.tsv')):     # a szócikk eleji címszó
        m = GOROG_RX.search(r.get('Teljes_szocikk', '')[:80])
        if m:
            alakok.add(elonormalizal(m.group(0)))
    return alakok


def heber_szoveg(szoveg):
    """A héber szavak egyben: az NFC felbontja az előkomponált alakokat (U+FB2A `שׁ`, U+FB2B `שׂ`), amelyeknél a
    szótördelő különben kettévágná a szót, és a töredék egyezne."""
    return SZOTORO_RX.sub('', unicodedata.normalize('NFC', szoveg))


def macula_versparok(gy):
    """Az egy VERSEN belül szomszédos egész héber szavak (mássalhangzós) párjai a Maculából; a szó a morfémák
    összevonása. Részszó nem egyezhet, és a vershatáron átnyúló szomszédság nem igazolás."""
    parok = set()
    kd = os.path.join(gy, 'konkordancia')
    for nev in sorted(os.listdir(kd)):
        if not nev.startswith('Macula_heber_'):
            continue
        szavak, elozo = [], None     # [[vers, szó]]
        for r in tablazat(mai_bajt(gy, 'konkordancia/' + nev)):
            jel, vers = r['xml_id'][:-1], r['ref'].split('!')[0]
            szo = folt_szamlalo.massalhangzo(r['szo'])
            if jel == elozo:
                szavak[-1][1] += szo
            else:
                szavak.append([vers, szo])
                elozo = jel
        parok.update((a, b) for (va, a), (vb, b) in zip(szavak, szavak[1:]) if va == vb)
    return parok


def arany_heber(bajt, alakok):
    ossz = ismert = 0
    for r in tablazat(bajt):
        for t in folt_szamlalo._heber_tokenek(heber_szoveg(r.get('szoveg', ''))):
            t = folt_szamlalo.massalhangzo(t)
            if len(t) > 2:
                ossz += 1
                ismert += not folt_szamlalo.heber_ismeretlen(t, alakok)
    return ismert, ossz


def arany_gorog(bajt, alakok):
    ossz = ismert = 0
    for r in tablazat(bajt):
        for t in GOROG_RX.findall(r.get('szoveg', '')):
            ossz += 1
            ismert += elonormalizal(t) in alakok
    return ismert, ossz


ARANYOK = (('héber (BDB)', 'adat/bdb_szakaszok.tsv'), ('görög (Thayer)', 'adat/thayer_szakaszok.tsv'))


def arany_meres(gy, ref):
    """{név: ((ismert, össz) az alapban, (ismert, össz) ma)}. A tanú-alakok mindkét oldalon ugyanazok."""
    heber = folt_szamlalo._macula_heber(gy)
    gorog = gorog_alakok(gy)
    ki = {}
    for (nev, ut), fv, alakok in zip(ARANYOK, (arany_heber, arany_gorog), (heber[0], gorog)):
        ki[nev] = (fv(alap_bajt(gy, ref, ut), alakok), fv(mai_bajt(gy, ut), alakok))
    return ki


def szazalek(p):
    return 100.0 * p[0] / p[1] if p[1] else 0.0


def arany_ellenoriz(meres):
    return ['%s: az ismert alakok aránya csökkent: %.4f%% -> %.4f%%' % (n, szazalek(r), szazalek(u))
            for n, (r, u) in meres.items() if u[0] * r[1] < r[0] * u[1]]


# --- M5: szórend -----------------------------------------------------------------------------------------------------

def egysegek(szoveg):
    """(a héber szavak a szöveg sorrendjében, Counter a futamon belüli szomszéd szópárokról; a maqaf is szomszédság)."""
    tokenek, parok = [], collections.Counter()
    for f in folt_szamlalo.heber_futamok(heber_szoveg(szoveg)):
        sor = [t for toks, _k, _v in f for t in toks]
        tokenek.extend(sor)
        parok.update(zip(sor, sor[1:]))
    return tokenek, parok


def cserelt_parok(regi, uj):
    """Az új szomszéd párok, amelyek sorrendcseréből jönnek (akkor is, ha a sorban más szó is változott)."""
    rt, rp = egysegek(regi)
    _ut, up = egysegek(uj)
    elveszett = rp - up
    elso, utolso = {}, {}
    for i, t in enumerate(rt):
        elso.setdefault(t, i)
        utolso[t] = i

    def elotte(a, b):
        return a in elso and b in utolso and elso[a] < utolso[b]
    return sorted((a, b) for a, b in (up - rp) if a != b and ((b, a) in elveszett or (elotte(b, a) and not elotte(a, b))))


def atemelt_parok(gy, ref):
    """{(fajl, kulcs): {szópár}}: a rögzített átemelt naplók (`atemelt.PROFILOK`) élő, a tanúkapun átmenő `ATEMELT::` cseréinek helyén ma álló szomszéd
    párok, a csere két szomszéd szavával. Rögzített napló nélkül, vagy ha nem játszható vissza a mai táblákra, üres."""
    if not os.path.isfile(os.path.join(gy, 'eszkozok', 'beolvaszto', 'atemelt_naplok.tsv')):
        return {}
    ut = os.path.join(REPO, 'eszkozok', 'beolvaszto')
    if ut not in sys.path:
        sys.path.append(ut)
    import atemelt
    import beolvaszt
    ki = collections.defaultdict(set)
    for profil in atemelt.PROFILOK:
        for kulcs, parok in _atemelt_lanc_parok(gy, ref, atemelt, beolvaszt, profil).items():
            ki[kulcs] |= parok
    return ki


def _atemelt_lanc_parok(gy, ref, atemelt, beolvaszt, profil):
    """Egy lánc szópárjai (`atemelt_parok`)."""
    try:
        r = beolvaszt.rogzitett(gy, profil)
        if r is None or r.hiba:
            return {}
        _n, allapot, _t = beolvaszt.visszajatszas(gy, [os.path.join(gy, *profil.naplo.split('/'))])
        jegyzek = beolvaszt.Jegyzek.betolt(gy)
        ki, nsorok = collections.defaultdict(set), []
        for azon, (sor, ck, _kivett) in allapot.sorok.items():
            if azon in allapot.visszavont or not sor['tanuk'].startswith(atemelt.JEL) or \
                    not beolvaszt.tanu_itelet(sor, jegyzek, gy)[0]:
                continue
            hely = allapot.cellak[ck].hely(azon, len(sor['uj']))
            if hely is None:
                continue
            t, p = allapot.cellaertek(ck), hely[0]
            elotte = re.search(r'\S*\s*$', t[:p].rstrip()).start() if t[:p].strip() else 0
            veg = p + len(sor['uj'])
            veg = re.compile(r'\S*\s*\S*').match(t, veg).end()
            parok = set(egysegek(t[elotte:veg])[1])
            if parok:
                nsorok.append({'tabla': sor['tabla'], 'kulcs': sor['kulcs'], '_parok': parok})
    except beolvaszt.Hiba as e:
        print('  figyelem: az átemelt napló (%s) nem ad kivételt: %s' % (profil.lanc, e))
        return {}
    for s in kibont(gy, ref, nsorok):
        ki[(s['fajl'], s['kulcs'])] |= s['_parok']
    return ki


def szorend_ellenoriz(valtozasok, macula_parok, atemelt=None, bukott=None):
    """({(fajl, kulcs)} szórendcsere-sorok, {(fajl, kulcs)} nem dönthetők, hibák). `atemelt`: `atemelt_parok`;
    `bukott`: ide kerül ((fajl, kulcs), hiba) minden hibás sorról."""
    kivetel = 0
    csere, nem_dontheto, hibak = set(), set(), []
    for ut, valt in valtozasok.items():
        for kulcs, regi, uj in valt:
            # oszlop- és sorhatáron át nincs szomszédság
            par = cserelt_parok(*(' . '.join(s.decode('utf-8', 'replace').replace('\t', ' . ') for s in x)
                                  for x in (regi, uj)))
            if not par:
                continue
            csere.add((ut, kulcs))
            rossz = [p for p in par if p not in macula_parok]
            megtartott = [p for p in rossz if p in (atemelt or {}).get((ut, kulcs), ())]
            kivetel += len(megtartott)
            rossz = [p for p in rossz if p not in megtartott]
            if rossz:
                hibak.append('%s %s: a Biblia nem igazolja az új szórendet: %s'
                             % (ut, kulcs, ', '.join(' '.join(p) for p in rossz[:3])))
                if bukott is not None:
                    bukott.append(((ut, kulcs), hibak[-1]))
            elif any((b, a) in macula_parok for a, b in par):
                nem_dontheto.add((ut, kulcs))
    if kivetel:
        print('M5: %d szópár a Macula igazolása nélkül, a rögzített átemelt napló alapján' % kivetel)
    return csere, nem_dontheto, hibak


# --- M4: vak minta ---------------------------------------------------------------------------------------------------

def sorszam_nelkul(ut, fej, sor):
    m = mezok(sor)
    return tuple(x for n, x in zip(fej, m) if n not in ('sorszam', 'poz'))


def atszamozas(gy, valtozasok):
    """{(fajl, kulcs)}: az `ATSZAMOZHATO` táblák elemei, amelyek új sora ugyanazon Strong régi sora, csak más sorszámon."""
    ki = set()
    for ut in ATSZAMOZHATO:
        if ut not in valtozasok:
            continue
        ls = sorok(mai_bajt(gy, ut))
        fej = mezok(ls[0]) if ls else []
        regiek = collections.Counter((k.split('|')[0], sorszam_nelkul(ut, fej, s))
                                     for k, r, _u in valtozasok[ut] for s in r)
        for k, _r, u in valtozasok[ut]:
            jelek = [(k.split('|')[0], sorszam_nelkul(ut, fej, s)) for s in u]
            if jelek and all(regiek[j] for j in jelek):
                for j in jelek:
                    regiek[j] -= 1
                ki.add((ut, k))
    return ki


def valtozott_elemek(valtozasok, kihagy=()):
    """[(fajl, kulcs, régi szöveg, új szöveg, ujj-lenyomat)]."""
    ki = []
    for ut in sorted(valtozasok):
        for kulcs, regi, uj in valtozasok[ut]:
            if (ut, kulcs) in kihagy:
                continue
            sz = [b'\n'.join(x).decode('utf-8', 'replace').replace('\r', '').replace('\n', ' ¶ ').replace('\t', ' ¦ ')
                  for x in (regi, uj)]
            h = hashlib.sha256(b'\x00'.join([ut.encode(), kulcs.encode(), b'\n'.join(regi),
                                             b'\n'.join(uj)])).hexdigest()[:16]
            ki.append((ut, kulcs, sz[0], sz[1], h))
    return ki


def lanc_elemek(elemek, nsorok):
    """{lánc: a lánc saját naplója által fedett változott elemek}."""
    lancok = collections.defaultdict(list)
    for r in nsorok:
        lancok[r['_lanc']].append(r)
    ki = {}
    for lanc, ns in lancok.items():
        nk = naplo_kulcsok(ns)
        sajat = [e for e in elemek if fedett(e[0], e[1], nk.get(e[0], set())) or '#torolt' in nk.get(e[0], set())]
        if sajat:
            ki[lanc] = sajat
    return ki


def minta_valaszt(lanc, elemek, csere, nem_dontheto):
    """A sorsolt minta: ≤150 elem, ≤150 szórendcsere-elem és minden nem dönthető; a mag a teljes halmazból."""
    mag = hashlib.sha256((lanc + ''.join(e[4] for e in elemek)).encode()).hexdigest()
    rnd = random.Random(mag)
    szorend = [e for e in elemek if (e[0], e[1]) in csere]
    ki = set(rnd.sample(elemek, min(MINTA_MERET, len(elemek))))
    ki |= set(rnd.sample(szorend, min(MINTA_MERET, len(szorend))))
    ki |= {e for e in elemek if (e[0], e[1]) in nem_dontheto}
    return sorted(ki)


def minta_ut(gy, lanc):
    return os.path.join(gy, MERES_DIR, 'vak_%s.tsv' % lanc)


def minta_keszit(gy, lanc, valasztott, iro):
    ki = ['fajl\tkulcs\tregi\tuj\titelet\titelo\tmegjegyzes\tlenyomat\tiro']
    ki += ['\t'.join((e[0], e[1], e[2], e[3], '', '', '', e[4], iro)) for e in valasztott]
    ut = minta_ut(gy, lanc)
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    if os.path.exists(ut):
        raise NemFuttathato('%s már létezik (az ítéletek nem írhatók felül); töröld, ha új minta kell' % ut)
    with io.open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(ki) + '\n')
    return ut


def itelet_hibak(gy, lanc, nsorok):
    """(a minta sorai vagy None, hibák): minden sor `jo` ítéletű, van ítélő, és az nem író."""
    ut = minta_ut(gy, lanc)
    if not os.path.isfile(ut):
        return None, ['vak minta (%s): hiányzik %s (készítsd el: minta --lanc %s)'
                      % (lanc, os.path.relpath(ut, gy), lanc)]
    with open(ut, 'rb') as f:
        minta = tablazat(f.read())
    sajat_naplo = [r for r in nsorok if r['_lanc'] == lanc]
    irok = {r.get('iro', '').strip().casefold() for r in sajat_naplo + minta} - {''}
    hibak = []
    iro_nelkul = [r for r in sajat_naplo if not r.get('iro', '').strip()]
    if iro_nelkul and not (minta and all(r.get('iro', '').strip() for r in minta)):
        hibak.append('vak minta (%s): nincs `iro` (napló vagy `minta --iro`), az ítélő függetlensége nem ellenőrizhető'
                     % lanc)
    ures = [r for r in minta if r.get('itelet') not in ('jo', 'hiba') or not r.get('itelo', '').strip()]
    rossz = [r for r in minta if r.get('itelet') == 'hiba']
    sajat = [r for r in minta if r.get('itelo', '').strip().casefold() in irok]
    for lista, mi in ((ures, 'ítélet (jo/hiba) vagy ítélő nélkül'), (rossz, 'hiba'), (sajat, 'ítélője maga az író')):
        if lista:
            hibak.append('vak minta (%s): %d sor %s (pl. %s %s)'
                         % (lanc, len(lista), mi, lista[0].get('fajl'), lista[0].get('kulcs')))
    return minta, hibak


def minta_ellenoriz(gy, lanc, elemek, nsorok, csere, nem_dontheto):
    """A futtatott lánc mintája a mai változásaira sorsolt és megítélt; a többi láncé megvan és megítélt (a későbbi lánc
    miatt elavulhat, ezért azt nem sorsoljuk újra). `lanc=None` (rogzit): minden lánc mintájának a mai változásaira kell
    sorsoltnak lennie."""
    if not elemek:
        return []
    lancok = lanc_elemek(elemek, nsorok)
    hibak = []
    if lanc == '':
        hibak.append('vak minta: van megváltozott sor, de nincs megadva --lanc')
    elif lanc is not None and lanc not in lancok:
        hibak.append('vak minta: a(z) „%s” láncnak nincs naplózott változása, pedig van megváltozott sor' % lanc)
    for nev in sorted(lancok):
        minta, h = itelet_hibak(gy, nev, nsorok)
        hibak += h
        if minta is not None and not minta:
            hibak.append('vak minta (%s): üres mintafájl' % nev)
        if (lanc is None or nev == lanc) and minta is not None:
            kell = {e[4] for e in minta_valaszt(nev, lancok[nev], csere, nem_dontheto)}
            if kell != {r.get('lenyomat') for r in minta}:
                hibak.append('vak minta (%s): nem a mai változásokra sorsolt minta (%d sor kell); töröld, sorsold újra'
                             % (nev, len(kell)))
    return hibak


# --- parancsok -------------------------------------------------------------------------------------------------------

def alap_ref(gy, megadott):
    if megadott:
        return git(gy, 'rev-parse', '--verify', megadott + '^{commit}').decode().strip()
    t = mai_bajt(gy, ALAP_UT)
    if t is None:
        raise NemFuttathato('nincs rögzített alap (%s); futtasd: rogzit' % ALAP_UT)
    for r in tablazat(t):
        if r.get('kulcs') == 'alap_commit':
            return alap_ref(gy, r['ertek'])
    raise NemFuttathato('%s: nincs `alap_commit` sor' % ALAP_UT)


def mind_meres(gy, ref, naplo_dirok, lanc, reszletek=None):
    nsorok = naplo_olvas(gy, naplo_dirok, ref)
    bajt_hibak, valtozasok, nem_mert = bajt_ellenoriz(gy, ref, naplo_kulcsok(nsorok))
    elemek = valtozott_elemek(valtozasok, atszamozas(gy, valtozasok))
    helyek = igazolt_meres(gy, ref)
    aranyok = arany_meres(gy, ref)
    bukott = []
    csere, nem_dontheto, szorend_hibak = szorend_ellenoriz(valtozasok, macula_versparok(gy), atemelt_parok(gy, ref),
                                                           bukott)
    if reszletek is not None:
        reszletek.update(nsorok=nsorok, szorend=bukott, valtozasok=valtozasok)
    mercek = (('M1 igazolt hely', igazolt_ellenoriz(helyek, nsorok)), ('M2 bájtazonosság', bajt_hibak),
              ('M3 arány', arany_ellenoriz(aranyok)),
              ('M4 vak minta', minta_ellenoriz(gy, lanc, elemek, nsorok, csere, nem_dontheto)),
              ('M5 szórend', szorend_hibak))
    return mercek, helyek, aranyok, elemek, csere, nem_dontheto, nem_mert


def kiir_mercek(mercek):
    rossz = 0
    for nev, hibak in mercek:
        print('%s: %s' % (nev, 'OK' if not hibak else 'HIBA (%d)' % len(hibak)))
        for h in hibak[:20]:
            print('  ' + h)
        if len(hibak) > 20:
            print('  … és még %d' % (len(hibak) - 20))
        rossz += bool(hibak)
    return rossz


def elfogadas_kerese(a):
    """({pár: érték vagy None}, indok) a parancssorból; a pár `lánc:Mx`, M2-nél `lancon_kivul:M2:tábla`."""
    kertek = a.elfogad or []
    indok = ' '.join((a.indok or '').split())
    if not kertek:
        if a.indok is not None:
            raise NemFuttathato('`--indok` csak `--elfogad` mellett adható: %s' % ELFOGAD_ALAK)
        return {}, ''
    ki = {}
    for k in kertek:
        m = re.fullmatch(r'(?P<par>(?P<lanc>[^:=]+):(?P<mero>M[1-5])(?::(?P<tabla>[^=]+))?)(?:=(?P<ertek>.+))?', k)
        if m and m['mero'] == 'M2' and not (m['lanc'] == LANCON_KIVUL and m['tabla']):
            raise NemFuttathato('M2 csak táblánként fogadható el: lancon_kivul:M2:TÁBLA=ÉRTÉK, ez nem az: „%s”' % k)
        if not m or m['mero'] != 'M2' and m['tabla']:
            raise NemFuttathato('`--elfogad` alakja lánc:mérő=érték, ez nem az: „%s”. A helyes alak: rogzit %s'
                                % (k, ELFOGAD_ALAK))
        ki[m['par']] = m['ertek']
    if not indok:
        raise NemFuttathato('az elfogadáshoz kötelező a nem üres `--indok`: rogzit %s' % ELFOGAD_ALAK)
    return ki, indok


Bukas = collections.namedtuple('Bukas', 'gazdak mero hiba tabla darab adat')


def lenyomat8(reszek):
    return hashlib.sha256('\x00'.join(sorted(reszek)).encode('utf-8')).hexdigest()[:8]


def bukasok(gy, ref, mercek, helyek, aranyok, elemek, csere, nem_dontheto, reszletek):
    """[Bukas]: minden bukás a láncaival és a mért adatával. Ha a felbontás nem adja ki pontosan a mércék hibáit, megáll."""
    nsorok, valtozasok = reszletek['nsorok'], reszletek['valtozasok']
    lancok = lanc_elemek(elemek, nsorok)
    gazdak = collections.defaultdict(set)
    for lanc, es in lancok.items():
        for e in es:
            gazdak[(e[0], e[1])].add(lanc)
    lenyomatok = {(e[0], e[1]): e[4] for e in elemek}

    def tabla(ut):
        sorai = [gazdak.get((e[0], e[1])) or {LANCON_KIVUL} for e in elemek if e[0] == ut]
        if not sorai:       # pl. csak `#fejlec`: elem nincs, a tábla a naplózó láncaié
            sorai = [{r['_lanc'] for r in nsorok if r['fajl'] == ut} or {LANCON_KIVUL}]
        return set().union(*sorai)

    ki = []
    for s, (r, u) in helyek.items():
        veszett = repr(sorted((r - u).items()))
        ki += [Bukas(tabla(VT[s][0]), 'M1', h, '', sum((r - u).values()), h + veszett)
               for h in igazolt_ellenoriz({s: (r, u)}, nsorok)]
    latott = set()
    for h in dict(mercek)['M2 bájtazonosság']:
        ut = h.split(': ', 1)[0]
        egesz = hashlib.sha256(b'\x00'.join(b'\n'.join(sorok(b)) for b in (alap_bajt(gy, ref, ut), mai_bajt(gy, ut))))
        ki.append(Bukas({LANCON_KIVUL}, 'M2', h, ut, 0 if ut in latott else len(valtozasok.get(ut, ())),
                        h + egesz.hexdigest()))
        latott.add(ut)
    for nev, ut in ARANYOK:
        ki += [Bukas(tabla(ut), 'M3', h, '', 0, '%d/%d' % aranyok[nev][1]) for h in arany_ellenoriz({nev: aranyok[nev]})]
    for lanc in sorted(lancok):
        sajat = [r for r in nsorok if r['_lanc'] == lanc]
        jelek = ''.join(sorted(e[4] for e in lancok[lanc]))
        for i, h in enumerate(minta_ellenoriz(gy, None, elemek, sajat, csere, nem_dontheto)):
            ki.append(Bukas({lanc}, 'M4', h, '', 0 if i else len(lancok[lanc]), h + jelek))
    ki += [Bukas(gazdak.get(k) or {LANCON_KIVUL}, 'M5', h, '', 1, h + lenyomatok.get(k, '')) for k, h in reszletek['szorend']]
    for nev, hibak in mercek:
        if sorted(hibak) != sorted(b.hiba for b in ki if b.mero == nev.split()[0]):
            raise NemFuttathato('%s: a bukás nem köthető lánchoz; az alap nem rögzíthető' % nev)
    return ki


def bukott_parok(bukott):
    """{pár: (mért érték, [Bukas])} a `--elfogad` alakjában."""
    d = collections.OrderedDict()
    for b in bukott:
        for lanc in sorted(b.gazdak):
            d.setdefault(':'.join(x for x in (lanc, b.mero, b.tabla) if x), []).append(b)
    return collections.OrderedDict(
        (par, ('+'.join(b.adat for b in bs) if bs[0].mero == 'M3'
               else '%d-%s' % (sum(b.darab for b in bs), lenyomat8(b.adat for b in bs)), bs))
        for par, bs in sorted(d.items()))


def rogzit(gy, a):
    kert, indok = elfogadas_kerese(a)
    if a.naplo:
        raise NemFuttathato('a `rogzit` a saját naplómappáját (%s) méri; `--naplo` itt nem adható' % NAPLO_DIR)
    ref = git(gy, 'rev-parse', '--verify', (a.alap or 'HEAD') + '^{commit}').decode().strip()
    if [u for u in valtozott_fajlok(gy, ref) if mert_fajl(u)]:
        raise NemFuttathato('az adat eltér az alaptól; a jó állapot csak tiszta adaton rögzíthető')
    naplok = (git(gy, 'diff', '--name-only', '--no-renames', '-z', ref, '--', NAPLO_DIR)
              + git(gy, 'ls-files', '--others', '-z', '--', NAPLO_DIR)).decode('utf-8').split('\0')
    naplok = sorted({u for u in naplok if u.endswith('.tsv')})
    if naplok:
        raise NemFuttathato('nem commitolt napló (%d, pl. %s): az alapba csak commitolt napló kerülhet'
                            % (len(naplok), naplok[0]))
    if mai_bajt(gy, ALAP_UT) is None and git(gy, 'log', '-1', '--format=%H', '--', ALAP_UT).strip():
        raise NemFuttathato('%s hiányzik, pedig a történetben szerepel; összevetés nélkül nem rögzíthető' % ALAP_UT)
    bukott, korabbi = [], []
    if mai_bajt(gy, ALAP_UT) is not None:       # új alap nem nyelheti el csendben a régihez képest mért romlást
        # nyers sorok: a `tablazat` a `ts=` napot semlegesítené
        korabbi = [s for s in mai_bajt(gy, ALAP_UT).decode('utf-8').splitlines() if s.startswith(ELFOGAD_SOR)]
        regi = alap_ref(gy, None)
        reszletek = {}
        mercek, helyek, aranyok, elemek, csere, nem_dontheto, _nm = mind_meres(gy, regi, [NAPLO_DIR], None, reszletek)
        bukott = bukasok(gy, regi, mercek, helyek, aranyok, elemek, csere, nem_dontheto, reszletek)
        if bukott:
            print('a régi alaphoz (%s) képest sérülő mércék:' % regi[:12])
            kiir_mercek(mercek)
    parok = bukott_parok(bukott)
    felesleges = sorted(set(kert) - set(parok))
    for par in felesleges:
        print('a megnevezett %s nem bukik; csak tényleges bukás fogadható el' % par)
    hianyzik = [par for par, (ertek, _bs) in parok.items() if kert.get(par) != ertek]
    for par in hianyzik:
        ertek, bs = parok[par]
        if par not in kert:
            print('meg nem nevezett bukás: %s' % par)
        elif kert[par] is None:
            print('érték nélkül megnevezve: %s' % par)
        else:
            print('eltérő érték: %s: a hívásban %s, a mért %s' % (par, kert[par], ertek))
        for b in bs[:5]:
            print('    ' + b.hiba)
        if len(bs) > 5:
            print('    … és még %d' % (len(bs) - 5))
    if felesleges or hianyzik:
        print('az alap nem rögzíthető; a jogos eltérést lánconként, mérőnként és értékkel kell megnevezni.')
        if parok:
            print('a mai bukások pontos alakja (amelyik párt nem fogadod el, azt javítsd: elhagyva megállít):')
            print('  rogzit %s --indok "…"' % ' '.join('--elfogad "%s=%s"' % (par, e) for par, (e, _bs) in parok.items()))
        return 1
    helyek = igazolt_meres(gy, ref)
    aranyok = arany_meres(gy, ref)
    prov = 'scope=%s | forras=eszkozok/minoseg/minoseg.py rogzit | ts=%s' % (ref[:12], datetime.date.today().isoformat())
    ki = ['kulcs\tertek\tproveniencia', 'alap_commit\t%s\t%s' % (ref, prov)]
    ki += ['igazolt_hivatkozas_%s\t%d\t%s' % (s, sum(r.values()), prov) for s, (r, _u) in helyek.items()]
    ki += ['ismert_alak_%s\t%d/%d (%.4f%%)\t%s' % (n, r[0], r[1], szazalek(r), prov) for n, (r, _u) in aranyok.items()]
    ki += korabbi
    for par, (ertek, bs) in parok.items():
        hibak = ' ‖ '.join(' '.join(b.hiba.split()) for b in bs)
        ki.append('%s %s\tindok: %s | érték: %s | bukás: %s\t%s' % (ELFOGAD_SOR, par, indok, ertek, hibak, prov))
    ut = os.path.join(gy, ALAP_UT)
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with io.open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(ki) + '\n')
    for s in ki[1:]:
        print('  ' + s.split('\tscope=')[0].replace('\t', ': '))
    return 0


def minta_parancs(gy, a):
    if not a.lanc:
        raise NemFuttathato('a mintához --lanc kell')
    ref = alap_ref(gy, a.alap)
    nsorok = naplo_olvas(gy, a.naplo or [NAPLO_DIR], ref)
    _h, valtozasok, _k = bajt_ellenoriz(gy, ref, naplo_kulcsok(nsorok))
    elemek = valtozott_elemek(valtozasok, atszamozas(gy, valtozasok))
    if not elemek:
        print('nincs megváltozott sor: minta nem kell')
        return 0
    sajat = lanc_elemek(elemek, nsorok).get(a.lanc)
    if not sajat:
        raise NemFuttathato('a(z) „%s” láncnak nincs naplózott változása' % a.lanc)
    csere, nem_dontheto, _sh = szorend_ellenoriz(valtozasok, macula_versparok(gy), atemelt_parok(gy, ref))
    valasztott = minta_valaszt(a.lanc, sajat, csere, nem_dontheto)
    ut = minta_keszit(gy, a.lanc, valasztott, ' '.join((a.iro or '').split()))
    print('vak minta: %d sor a lánc %d megváltozott sorából -> %s' % (len(valasztott), len(sajat), os.path.relpath(ut, gy)))
    return 0


def ellenoriz(gy, a):
    ref = alap_ref(gy, a.alap)
    print('alap: %s' % ref[:12])
    mercek, helyek, aranyok, elemek, csere, nem_dontheto, nem_mert = mind_meres(
        gy, ref, a.naplo or [NAPLO_DIR], a.lanc or '')
    for s, (r, u) in helyek.items():
        print('igazolt hivatkozás %s: %d -> %d' % (s, sum(r.values()), sum(u.values())))
    for n, (r, u) in aranyok.items():
        print('ismert alak %s: %.4f%% -> %.4f%%' % (n, szazalek(r), szazalek(u)))
    print('megváltozott kulcs: %d · szórendcsere-sor: %d · nem dönthető: %d' % (len(elemek), len(csere), len(nem_dontheto)))
    if nem_mert:
        print('nem mért változott fájlok (%d): %s%s' % (len(nem_mert), ', '.join(nem_mert[:10]),
                                                     ' …' if len(nem_mert) > 10 else ''))
    rossz = kiir_mercek(mercek)
    print('MINŐSÉGŐR: %s' % ('OK' if not rossz else 'SÉRÜL (%d mérce)' % rossz))
    return 1 if rossz else 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('parancs', choices=('rogzit', 'minta', 'ellenoriz'))
    p.add_argument('--lanc')
    p.add_argument('--alap')
    p.add_argument('--naplo', action='append')
    p.add_argument('--elfogad', action='append', metavar='LÁNC:Mx=ÉRTÉK')
    p.add_argument('--indok')
    p.add_argument('--iro')
    p.add_argument('--gyoker', default=REPO)
    a = p.parse_args(argv)
    try:
        return {'rogzit': rogzit, 'minta': minta_parancs, 'ellenoriz': ellenoriz}[a.parancs](a.gyoker, a)
    except NemFuttathato as e:
        print('NEM FUTTATHATÓ: %s' % e, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
