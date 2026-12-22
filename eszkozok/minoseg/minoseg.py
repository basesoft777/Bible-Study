#!/usr/bin/env python
"""Minőségőr (241 KI22.14): a láncok előtti ismert jó állapot rögzítése és az utána-ellenőrzés.

Hívás:
    python eszkozok/minoseg/minoseg.py rogzit [--alap REF]
    python eszkozok/minoseg/minoseg.py minta --lanc NÉV [--naplo DIR]
    python eszkozok/minoseg/minoseg.py ellenoriz [--lanc NÉV] [--alap REF] [--naplo DIR]

Az alap egy git-commit (`naplok/MINOSEG_meres/alap.tsv`); a mai állapot a munkafa (nem commitolt módosítás is).
Az ellenőrzés halmozott: minden addigi lánc naplója együtt a megengedett változás.

Kilépési kód: 0 = minden mérce teljesül · 1 = legalább egy sérül (vagy a vak minta hiányzik) · 2 = nem futtatható.

Mércék (naplok/F241_EGYADAT_TERV_2026-12-22.md, 5. pont):
  M1 igazolt hely  — a (Strong, Károli-vers) párok közül, amelyeket ma a TAHOT (BDB), ill. a TAGNT (Thayer) igazol, egy sem
                     veszhet el naplósor nélkül (`elveszett_vers` + nem üres `indok`).
  M2 bájtazonosság — az `adat/` és a `konkordancia/` minden megváltozott fájljában a naplózott kulcsú sorokon kívül minden
                     bájtazonos, a sorrend is. Kivétel: a fájl eleji `#` sorok, a `ts=` dátum és a nyilvántartó táblák.
  M3 arány         — a BDB héber szavai közül a Maculában ismertek aránya és a Thayer görög szavai közül a TAGNT, LXX, Macula és LSJ-címszó
                     alakjaiban ismertek aránya nem csökkenhet.
  M4 vak minta     — a megváltozott sorokból legfeljebb 150, amelyet nem az ítél, aki írta: 0 `hiba`, 0 üres ítélet.
  M5 szórend       — minden beírt héber szórendcsere minden új szomszéd szópárját a Macula igazolja (nem minta: mind).

Napló (bemenet; a `naplok/BEOLVASZTAS/**/*.tsv` fájlok), fejléces TSV:
  kötelező: `fajl` (repó-relatív út), `kulcs` (a tábla kulcsoszlopai `|`-jellel; a kulcs eleje is jó: `H0001` minden
  `H0001|…` sort fed); nem kötelező: `indok`, `elveszett_vers` (M1), `iro` (M4: az `itelo` nem lehet ugyanaz).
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
ADAT_DIROK = ('adat', 'konkordancia')
MINTA_MERET = 150
# Nyilvántartó táblák: a láncok is írják, de nem szótári adat.
NYILVANTARTO = {'adat/hibaokok.tsv', 'adat/hibaok_kivetel.tsv', 'adat/javitosor_ok.tsv', 'adat/szamlalo_meresek.tsv',
                'adat/lap_hibaszam.tsv'}
# A kulcsoszlopok száma a sor elejéről; a fel nem sorolt táblánál 1.
KULCSOSZLOPOK = {
    'adat/bdb_szakaszok.tsv': ('strong', 'sorszam'), 'adat/bdb_szakasz_hu.tsv': ('strong', 'sorszam'),
    'adat/bdb_vers_jelentes.tsv': ('strong', 'sorszam'), 'adat/thayer_szakaszok.tsv': ('strong', 'sorszam'),
    'adat/thayer_vers_jelentes.tsv': ('strong', 'sorszam'),
    'adat/forditasok.tsv': ('szotar', 'strong', 'jelentes_szam'),
}
VT = {'BDB': ('adat/bdb_vers_jelentes.tsv', 'konkordancia/TAHOT_kivonat.tsv'),
      'Thayer': ('adat/thayer_vers_jelentes.tsv', 'konkordancia/TAGNT_kivonat.tsv')}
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


def kulcsolo(ut, ls):
    """sor (bájt) -> kulcs a fájl fejléce alapján; a fejlécsor kulcsa None."""
    fej = ls[0].rstrip(b'\r').decode('utf-8', 'replace').lstrip('\ufeff').split('\t') if ls else []
    nevek = KULCSOSZLOPOK.get(ut)
    idx = [fej.index(n) for n in nevek if n in fej] if nevek else [0]
    idx = idx or [0]

    def kulcs(sor):
        m = sor.rstrip(b'\r').decode('utf-8', 'replace').split('\t')
        return '|'.join(m[i] if i < len(m) else '' for i in idx)
    return kulcs


# --- napló -----------------------------------------------------------------------------------------------------------

def naplo_olvas(gy, dirok):
    """({fajl: {kulcs, …}}, [naplósor-dict])."""
    kulcsok, nsorok = collections.defaultdict(set), []
    for d in dirok:
        for gyoker, _al, nevek in sorted(os.walk(os.path.join(gy, d))):
            for nev in sorted(nevek):
                if not nev.endswith('.tsv'):
                    continue
                with open(os.path.join(gyoker, nev), 'rb') as f:
                    tabla = tablazat(f.read())
                if not tabla or 'fajl' not in tabla[0] or 'kulcs' not in tabla[0]:
                    print('  figyelem: nem naplóalak (nincs `fajl`, `kulcs` oszlop), kimarad: %s'
                          % os.path.relpath(os.path.join(gyoker, nev), gy))
                    continue
                for r in tabla:
                    if r.get('fajl') and r.get('kulcs'):
                        kulcsok[r['fajl']].add(r['kulcs'])
                        nsorok.append(r)
    return kulcsok, nsorok


def fedett(kulcs, naplozott):
    if kulcs in naplozott:
        return True
    reszek = kulcs.split('|')
    return any('|'.join(reszek[:i]) in naplozott for i in range(1, len(reszek)))


# --- M2: bájtazonosság -----------------------------------------------------------------------------------------------

def valtozott_fajlok(gy, ref):
    ki = git(gy, 'diff', '--name-only', '--no-renames', '-z', ref, '--', *ADAT_DIROK)
    uj = git(gy, 'ls-files', '--others', '--exclude-standard', '-z', '--', *ADAT_DIROK)
    return sorted({p.decode('utf-8') for p in (ki + uj).split(b'\0') if p})


def bajt_ellenoriz(gy, ref, naplozott):
    """(hibák, {fajl: [(kulcs, régi sorok, új sorok)]}, kihagyott nyilvántartók)."""
    hibak, valtozasok, kimaradt = [], {}, []
    for ut in valtozott_fajlok(gy, ref):
        if ut in NYILVANTARTO:
            kimaradt.append(ut)
            continue
        regi, uj = alap_bajt(gy, ref, ut), mai_bajt(gy, ut)
        if not ut.endswith('.tsv'):
            hibak.append('%s: megváltozott nem-TSV adatfájl (naplóval nem fedhető)' % ut)
            continue
        r_ls, u_ls = sorok(regi), sorok(uj)
        if r_ls == u_ls:
            continue
        rk, uk = kulcsolo(ut, r_ls or u_ls), kulcsolo(ut, u_ls or r_ls)
        nk = naplozott.get(ut, set())

        def csoport(ls, k):
            d = collections.OrderedDict()
            for s in ls[1:]:
                if s:
                    d.setdefault(k(s), []).append(s)
            return d
        rc, uc = csoport(r_ls, rk), csoport(u_ls, uk)
        kulcsok = list(rc) + [k for k in uc if k not in rc]
        valt = [(k, rc.get(k, []), uc.get(k, [])) for k in kulcsok if rc.get(k, []) != uc.get(k, [])]
        valtozasok[ut] = valt
        kivul = [k for k, _r, _u in valt if not fedett(k, nk)]
        if kivul:
            hibak.append('%s: %d naplón kívüli megváltozott kulcs (pl. %s)' % (ut, len(kivul), ', '.join(kivul[:5])))
        maradek_r = [s for i, s in enumerate(r_ls) if i == 0 or not s or not fedett(rk(s), nk)]
        maradek_u = [s for i, s in enumerate(u_ls) if i == 0 or not s or not fedett(uk(s), nk)]
        if not kivul and maradek_r != maradek_u:
            hibak.append('%s: a naplón kívüli rész nem bájtazonos (fejléc, sorrend, üres sor vagy sorvég)' % ut)
    return hibak, valtozasok, kimaradt


# --- M1: igazolt helyek ----------------------------------------------------------------------------------------------

def biblia_strong(bajt):
    d = collections.defaultdict(set)
    for r in tablazat(bajt):
        m = re.match(r'^[HG]0*(\d+)', r.get('Strong-szám', ''))
        if m:
            d[r['Igehely']].add(int(m.group(1)))
    return d


def igazolt_helyek(vt_bajt, biblia):
    ki = set()
    for r in tablazat(vt_bajt):
        v = r.get('karoli_vers', '')
        m = re.match(r'^[HG]0*(\d+)', r.get('strong', ''))
        if v and m and r.get('szurt') != '1' and int(m.group(1)) in biblia.get(v, ()):
            ki.add((r['strong'], v))
    return ki


def igazolt_meres(gy, ref):
    """{szótár: (alap-halmaz, mai halmaz)}. A Bibliát mindkét oldalon az alapból olvassuk: a tanú nem mozoghat."""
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
        okolt = [(r['kulcs'].split('|')[0], r['elveszett_vers']) for r in nsorok
                 if r.get('fajl') == vt and r.get('elveszett_vers') and r.get('indok', '').strip()]
        veszett = sorted(regi - uj - set(okolt))
        if veszett:
            hibak.append('%s: %d igazolt hely veszett el naplózott ok nélkül (pl. %s)'
                         % (szotar, len(veszett), ', '.join('%s %s' % x for x in veszett[:5])))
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


def arany_heber(bajt, alakok):
    ossz = ismert = 0
    for r in tablazat(bajt):
        for t in folt_szamlalo._heber_tokenek(r.get('szoveg', '')):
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
    return ki, heber


def szazalek(p):
    return 100.0 * p[0] / p[1] if p[1] else 0.0


def arany_ellenoriz(meres):
    return ['%s: az ismert alakok aránya csökkent: %.4f%% -> %.4f%%' % (n, szazalek(r), szazalek(u))
            for n, (r, u) in meres.items() if u[0] * r[1] < r[0] * u[1]]


# --- M5: szórend -----------------------------------------------------------------------------------------------------

def egysegek(szoveg):
    """A héber futamok egységei és a futamon belüli szomszéd párok."""
    tokenek, parok = [], set()
    for f in folt_szamlalo.heber_futamok(szoveg):
        for toks, _k, _v in f:
            tokenek.extend(toks)
        for (a, _k1, _v1), (b, _k2, _v2) in zip(f, f[1:]):
            parok.add((a[-1], b[0]))
    return tokenek, parok


def szorend_ellenoriz(valtozasok, macula_parok):
    """(csere-sorok száma, hibák). Csere: a sor héber szavai ugyanazok, a sorrendjük más."""
    n, hibak = 0, []
    for ut, valt in valtozasok.items():
        for kulcs, regi, uj in valt:
            if len(regi) != len(uj):
                continue
            for r, u in zip(regi, uj):
                rt, rp = egysegek(r.decode('utf-8', 'replace'))
                ut_, up = egysegek(u.decode('utf-8', 'replace'))
                if rt == ut_ or collections.Counter(rt) != collections.Counter(ut_):
                    continue
                n += 1
                rossz = sorted(up - rp - macula_parok)
                if rossz:
                    hibak.append('%s %s: a Biblia nem igazolja az új szórendet: %s'
                                 % (ut, kulcs, ', '.join(' '.join(p) for p in rossz[:3])))
    return n, hibak


# --- M4: vak minta ---------------------------------------------------------------------------------------------------

def valtozott_elemek(valtozasok):
    """[(fajl, kulcs, régi szöveg, új szöveg, ujj-lenyomat)]."""
    ki = []
    for ut in sorted(valtozasok):
        for kulcs, regi, uj in valtozasok[ut]:
            sz = [b'\n'.join(x).decode('utf-8', 'replace').replace('\r', '').replace('\n', ' ¶ ').replace('\t', ' ¦ ')
                  for x in (regi, uj)]
            h = hashlib.sha256(b'\x00'.join([ut.encode(), kulcs.encode(), b'\n'.join(uj)])).hexdigest()[:16]
            ki.append((ut, kulcs, sz[0], sz[1], h))
    return ki


def minta_ut(gy, lanc):
    return os.path.join(gy, MERES_DIR, 'vak_%s.tsv' % lanc)


def minta_keszit(gy, lanc, elemek):
    mag = hashlib.sha256((lanc + ''.join(e[4] for e in elemek)).encode()).hexdigest()
    valasztott = random.Random(mag).sample(elemek, min(MINTA_MERET, len(elemek)))
    ki = ['fajl\tkulcs\tregi\tuj\titelet\titelo\tmegjegyzes\tlenyomat']
    ki += ['\t'.join((e[0], e[1], e[2], e[3], '', '', '', e[4])) for e in sorted(valasztott)]
    ut = minta_ut(gy, lanc)
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    if os.path.exists(ut):
        raise NemFuttathato('%s már létezik (az ítéletek nem írhatók felül); töröld, ha új minta kell' % ut)
    with io.open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(ki) + '\n')
    return ut, len(valasztott)


def minta_ellenoriz(gy, lanc, elemek, nsorok):
    """A `vak_<lánc>.tsv` minden sora ítélt (`jo`|`hiba`), a mai adatra szól, az ítélő nem az író, 0 `hiba`."""
    if not elemek:
        return []
    if not lanc:
        return ['vak minta: van megváltozott sor, de nincs megadva --lanc']
    ut = minta_ut(gy, lanc)
    if not os.path.isfile(ut):
        return ['vak minta: hiányzik %s (készítsd el: minta --lanc %s)' % (os.path.relpath(ut, gy), lanc)]
    with open(ut, 'rb') as f:
        minta = tablazat(f.read())
    ma = {e[4] for e in elemek}
    irok = {r['iro'].strip() for r in nsorok if r.get('iro', '').strip()}
    hibak = []
    elvart = min(MINTA_MERET, len(elemek))
    if len({r.get('lenyomat') for r in minta}) < elvart:
        hibak.append('vak minta: %d sor kell, %d van' % (elvart, len({r.get('lenyomat') for r in minta})))
    elavult = [r for r in minta if r.get('lenyomat') not in ma]
    ures = [r for r in minta if r.get('itelet') not in ('jo', 'hiba') or not r.get('itelo', '').strip()]
    rossz = [r for r in minta if r.get('itelet') == 'hiba']
    sajat = [r for r in minta if r.get('itelo', '').strip() in irok]
    for lista, mi in ((elavult, 'nem a mai adatra szól'), (ures, 'ítélet (jo/hiba) vagy ítélő nélkül'),
                      (rossz, 'hiba'), (sajat, 'ítélője maga az író')):
        if lista:
            hibak.append('vak minta: %d sor %s (pl. %s %s)' % (len(lista), mi, lista[0].get('fajl'), lista[0].get('kulcs')))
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


def rogzit(gy, a):
    ref = git(gy, 'rev-parse', '--verify', (a.alap or 'HEAD') + '^{commit}').decode().strip()
    if valtozott_fajlok(gy, ref):
        raise NemFuttathato('az adat eltér az alaptól; a jó állapot csak tiszta adaton rögzíthető')
    helyek = igazolt_meres(gy, ref)
    aranyok, _ = arany_meres(gy, ref)
    prov = 'scope=%s | forras=eszkozok/minoseg/minoseg.py rogzit | ts=%s' % (ref[:12], datetime.date.today().isoformat())
    ki = ['kulcs\tertek\tproveniencia', 'alap_commit\t%s\t%s' % (ref, prov)]
    ki += ['igazolt_hely_%s\t%d\t%s' % (s, len(r), prov) for s, (r, _u) in helyek.items()]
    ki += ['ismert_alak_%s\t%d/%d (%.4f%%)\t%s' % (n, r[0], r[1], szazalek(r), prov) for n, (r, _u) in aranyok.items()]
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
    naplozott, _ = naplo_olvas(gy, a.naplo or [NAPLO_DIR])
    _h, valtozasok, _k = bajt_ellenoriz(gy, ref, naplozott)
    elemek = valtozott_elemek(valtozasok)
    if not elemek:
        print('nincs megváltozott sor: minta nem kell')
        return 0
    ut, n = minta_keszit(gy, a.lanc, elemek)
    print('vak minta: %d sor %d megváltozottból -> %s' % (n, len(elemek), os.path.relpath(ut, gy)))
    return 0


def ellenoriz(gy, a):
    ref = alap_ref(gy, a.alap)
    print('alap: %s' % ref[:12])
    naplozott, nsorok = naplo_olvas(gy, a.naplo or [NAPLO_DIR])
    bajt_hibak, valtozasok, kimaradt = bajt_ellenoriz(gy, ref, naplozott)
    elemek = valtozott_elemek(valtozasok)
    helyek = igazolt_meres(gy, ref)
    aranyok, (_alakok, parok) = arany_meres(gy, ref)
    n_csere, szorend_hibak = szorend_ellenoriz(valtozasok, parok)
    for s, (r, u) in helyek.items():
        print('igazolt hely %s: %d -> %d' % (s, len(r), len(u)))
    for n, (r, u) in aranyok.items():
        print('ismert alak %s: %.4f%% -> %.4f%%' % (n, szazalek(r), szazalek(u)))
    print('megváltozott kulcs: %d · szórendcsere-sor: %d' % (len(elemek), n_csere))
    if kimaradt:
        print('nyilvántartó táblák (nem mérve): %s' % ', '.join(kimaradt))
    mercek = (('M1 igazolt hely', igazolt_ellenoriz(helyek, nsorok)), ('M2 bájtazonosság', bajt_hibak),
              ('M3 arány', arany_ellenoriz(aranyok)), ('M4 vak minta', minta_ellenoriz(gy, a.lanc, elemek, nsorok)),
              ('M5 szórend', szorend_hibak))
    rossz = 0
    for nev, hibak in mercek:
        print('%s: %s' % (nev, 'OK' if not hibak else 'HIBA (%d)' % len(hibak)))
        for h in hibak[:20]:
            print('  ' + h)
        if len(hibak) > 20:
            print('  … és még %d' % (len(hibak) - 20))
        rossz += bool(hibak)
    print('MINŐSÉGŐR: %s' % ('OK' if not rossz else 'SÉRÜL (%d mérce)' % rossz))
    return 1 if rossz else 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('parancs', choices=('rogzit', 'minta', 'ellenoriz'))
    p.add_argument('--lanc')
    p.add_argument('--alap')
    p.add_argument('--naplo', action='append')
    p.add_argument('--gyoker', default=REPO)
    a = p.parse_args(argv)
    try:
        return {'rogzit': rogzit, 'minta': minta_parancs, 'ellenoriz': ellenoriz}[a.parancs](a.gyoker, a)
    except NemFuttathato as e:
        print('NEM FUTTATHATÓ: %s' % e, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
