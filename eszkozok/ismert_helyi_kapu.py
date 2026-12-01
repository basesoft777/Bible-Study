#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ismert_helyi_kapu.py -- F245: az ismert helyi tesztbukások listája (`adat/ismert_helyi_bukasok.tsv`) és a hozzá tartozó kapu.

Miért: a helyi tesztfutásban olyan tesztek is buknak, amelyek a `main`-en is buknak, és nem a diff okozza őket (régi `pardes.db`,
WSL-másolat, hiányzó modul). A lista ezeket adatként rögzíti; a `teszt_futtat.py` a listán szereplő bukást „ISMERT HELYI”-ként
jelenti, és nem számítja a diff bukásai közé. Minden más bukás változatlanul bukás.

Két feladat egy modulban:
  * `minosit(fajl, kimenet, kilepes)` -- a `teszt_futtat.py` hívja: egy bukott tesztfájl minden bukása szerepel-e a listán;
  * `kapu(alap)` / CLI `--kapu` -- a lista csak csökkenhet: új sort csak teljes, indokolt, a `main`-en mért bukással enged.

Egy sor: `tesztfajl` (pl. `teszt_arculat.py`) · `teszt` (`Osztály.metódus`, vagy `*`: az egész fájl elbukik, pl. importhiba) ·
`minta` (reguláris kifejezés a fájl kimenetére; `*` soron kötelező, egyébként nem) · `ok` · `feltetel` (mikor áll fenn, mikor
szűnik meg) · `megmert` (`ÉÉÉÉ-HH-NN main@<commit>`: a `main` commitja, amelyen a bukást mérték).

Mit NEM mér: azt, hogy a listás teszt a diff miatt rosszabbul bukik-e a `main`-nél (ugyanaz a név, más ok); azt, hogy a sor `ok` mezője igaz.
A `*` soron a `minta` ezért szűk legyen (a pontos kivételüzenet; a kapu legalább 12 karaktert kér). A nevesített soron a kitöltött `minta` is érvényesül (a bukás kimenetének illeszkednie kell). Új vagy módosított sor `megmert` commitján a tesztfájlnak és a tesztmetódusnak léteznie kell; azt, hogy a bukás akkor tényleg előállt, a kapu nem méri.

CLI:
    python eszkozok/ismert_helyi_kapu.py --kapu [--alap origin/main]
Kilépési kód: 0 rendben, 1 hiba, 2 hívási hiba.
"""
import argparse
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LISTA_UT = 'adat/ismert_helyi_bukasok.tsv'
OSZLOPOK = ['tesztfajl', 'teszt', 'minta', 'ok', 'feltetel', 'megmert']
MEGMERT_MINTA = re.compile(r'^\d{4}-\d{2}-\d{2} main@[0-9a-f]{7,40}$')
BUKAS_SOR = re.compile(r'^(?:FAIL|ERROR): \w+ \(([\w.]+)\)')
OSSZEGZO = re.compile(r'^FAILED \((.*)\)\s*$', re.MULTILINE)
MIN_MINTA_HOSSZ = 12   # a `*` sor mintája legalább ennyi karakter (a pontos kivételüzenet; `.` vagy `.*` nem elég)


def sorok_szovegbol(szoveg):
    """A TSV szövegéből [(sorszám, {oszlop: érték})]; `#` kezdetű és üres sor kimarad; a fejléc ellenőrzött. Hiba: ValueError."""
    ki = []
    fejlec = None
    for i, s in enumerate(szoveg.splitlines(), 1):
        if not s.strip() or s.startswith('#'):
            continue
        mezok = s.split('\t')
        if fejlec is None:
            if mezok != OSZLOPOK:
                raise ValueError('a fejléc eltér (kell: %s)' % '\t'.join(OSZLOPOK))
            fejlec = mezok
            continue
        if len(mezok) != len(OSZLOPOK):
            raise ValueError('%d. sor: %d mező (kell: %d)' % (i, len(mezok), len(OSZLOPOK)))
        ki.append((i, dict(zip(OSZLOPOK, mezok))))
    return ki


def betolt(gyoker=None):
    ut = os.path.join(gyoker or ROOT, LISTA_UT)
    if not os.path.isfile(ut):
        return []
    with open(ut, encoding='utf-8', newline='') as f:
        return sorok_szovegbol(f.read())


def sor_hibai(sor, tesztfajlok=None):
    """Egy sor önálló érvényességi hibái (üres lista: rendben)."""
    h = []
    for o in ('tesztfajl', 'teszt', 'ok', 'feltetel', 'megmert'):
        if not sor[o].strip():
            h.append('üres mező: %s' % o)
    if tesztfajlok is not None and sor['tesztfajl'] and sor['tesztfajl'] not in tesztfajlok:
        h.append('nincs ilyen tesztfájl: %s' % sor['tesztfajl'])
    if sor['megmert'].strip() and not MEGMERT_MINTA.match(sor['megmert']):
        h.append('a `megmert` alakja `ÉÉÉÉ-HH-NN main@<commit>` kell legyen (kapott: %r)' % sor['megmert'])
    if sor['teszt'] == '*':
        if not sor['minta'].strip():
            h.append('`*` soron a `minta` kötelező')
        elif len(sor['minta'].strip()) < MIN_MINTA_HOSSZ or re.search(sor['minta'], ''):
            h.append('`*` soron a `minta` legalább %d karakteres, nem üres szövegre illeszkedő kifejezés (a pontos kivételüzenet)' % MIN_MINTA_HOSSZ)
    elif tesztfajlok is not None and not re.match(r'^\w+\.\w+$', sor['teszt']):
        h.append('a `teszt` alakja `Osztály.metódus` (vagy `*`)')
    if sor['minta'].strip():
        try:
            re.compile(sor['minta'])
        except re.error as ex:
            h.append('a `minta` nem érvényes reguláris kifejezés: %s' % ex)
    return h


def bukasok(kimenet):
    """A unittest-kimenet bukott tesztjei (`Osztály.metódus`; a `(modul.Osztály.metódus)` zárójeles azonosító utolsó két tagja) és az
    összegző sorban jelzett bukásszám (None: nincs összegző sor). Az `unexpected successes` is bukásnak számít."""
    nevek = []
    for m in (BUKAS_SOR.match(sor) for sor in kimenet.splitlines()):
        if m:
            nevek.append('.'.join(m.group(1).split('.')[-2:]))
    szam = None
    osszegzok = OSSZEGZO.findall(kimenet)
    if osszegzok:
        szam = sum(int(x) for x in re.findall(r'(?:failures|errors|unexpected successes)=(\d+)', osszegzok[-1]))
    return nevek, szam


def minosit(fajl, kimenet, kilepes, sorok=None):
    """Egy tesztfájl futásának minősítése: `(allapot, ismertek)`.

    `allapot`: `zold` (kilépési kód 0) · `ismert` (a fájl minden bukása szerepel a listán) · `bukas` (minden más).
    `ismertek`: a listás tesztek nevei, amelyek buktak (az `ismert` és a vegyes `bukas` esetben is).
    Konzervatív: ha a bukások száma nem egyezik az azonosított nevekével, vagy a kilépési kód nem 1, `bukas`."""
    if kilepes == 0:
        return 'zold', []
    if sorok is None:
        sorok = betolt()
    sajat = [s for _, s in sorok if s['tesztfajl'] == fajl]
    if not sajat:
        return 'bukas', []
    nevek, szam = bukasok(kimenet)
    # egész fájl elbukik (importhiba stb.): csak ha egyetlen unittest-bukás sincs azonosítva, a kilépési kód 1, és egy `*` sor mintája illeszkedik
    if not nevek:
        if kilepes == 1:
            for s in sajat:
                if s['teszt'] == '*' and s['minta'].strip() and re.search(s['minta'], kimenet):
                    return 'ismert', ['*']
        return 'bukas', []
    if kilepes != 1 or szam is None or szam != len(nevek):
        return 'bukas', []
    listas = {s['teszt']: s for s in sajat if s['teszt'] != '*'}
    ismertek = []
    for n in nevek:
        s = listas.get(n)
        # a kitöltött `minta` a nevesített soron is érvényesül: a bukás kimenetének illeszkednie kell (más ok → bukás)
        if s is not None and (not s['minta'].strip() or re.search(s['minta'], kimenet)):
            ismertek.append(n)
    return ('ismert' if len(ismertek) == len(nevek) else 'bukas'), ismertek


def git(*args):
    p = subprocess.run(('git',) + args, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stdout.decode('utf-8', 'replace'), p.stderr.decode('utf-8', 'replace')


def tesztfajlok_listaja():
    szerver = os.path.join(ROOT, 'eszkozok', 'olvaso_szerver')
    return {f for f in os.listdir(szerver) if f.startswith('teszt_') and f.endswith('.py')}


def kapu(alap, kiad=print):
    """A lista hibái (üres: rendben): minden sor érvényes; az `alap`-hoz képest új sor csak egy ténylegesen létező, a `main`
    (`origin/main`) történetében álló commitra hivatkozik (a „main-en is mért” bizonyíték)."""
    hibak = []
    try:
        mai = betolt()
    except ValueError as ex:
        return ['%s: %s' % (LISTA_UT, ex)]
    tf = tesztfajlok_listaja()
    kulcsok = set()
    for i, s in mai:
        for h in sor_hibai(s, tf):
            hibak.append('%s %d. sor (%s %s): %s' % (LISTA_UT, i, s['tesztfajl'], s['teszt'], h))
        k = (s['tesztfajl'], s['teszt'])
        if k in kulcsok:
            hibak.append('%s %d. sor: ismétlődő sor (%s %s)' % (LISTA_UT, i, k[0], k[1]))
        kulcsok.add(k)
    if alap:
        rc, regi, hiba = git('show', '%s:%s' % (alap, LISTA_UT))
        if rc != 0:
            regi = ''      # az alapon még nincs lista: minden sor új
        try:
            regi_sorok = {(x['tesztfajl'], x['teszt']): x for _, x in sorok_szovegbol(regi)} if regi.strip() else {}
        except ValueError:
            regi_sorok = {}
        for i, s in mai:
            if regi_sorok.get((s['tesztfajl'], s['teszt'])) == s:
                continue                       # változatlan sor; módosított (ok, megmert, minta ...) sor új sorként ellenőrzött
            m = re.search(r'main@([0-9a-f]{7,40})$', s['megmert'])
            if not m:
                continue                       # a sor alakhibáját már jelentettük
            sha = m.group(1)
            rc1, _, _ = git('cat-file', '-e', sha + '^{commit}')
            if rc1 != 0:
                hibak.append('%s %d. sor: új vagy módosított sor, de a `megmert` commitja nem létezik: %s' % (LISTA_UT, i, sha))
                continue
            rc2, _, _ = git('merge-base', '--is-ancestor', sha, 'origin/main')
            if rc2 != 0:
                hibak.append('%s %d. sor: új vagy módosított sor, de a `megmert` commitja (%s) nem az origin/main története; a lista csak a '
                             '`main`-en mért bukással bővülhet' % (LISTA_UT, i, sha))
                continue
            # a main-en mért bukás tesztjének létezni kell azon a commiton (az ágon írt új teszt nem listázható régi SHA-val)
            rc3, tartalom, _ = git('show', '%s:eszkozok/olvaso_szerver/%s' % (sha, s['tesztfajl']))
            if rc3 != 0:
                hibak.append('%s %d. sor: a(z) %s nem állt a `megmert` commitján (%s)' % (LISTA_UT, i, s['tesztfajl'], sha))
            elif s['teszt'] != '*' and not re.search(r'def %s\(' % re.escape(s['teszt'].split('.')[-1]), tartalom):
                hibak.append('%s %d. sor: a(z) %s tesztnév nem állt a `megmert` commitján (%s)' % (LISTA_UT, i, s['teszt'], sha))
    return hibak


def main():
    ap = argparse.ArgumentParser(description='F245: az ismert helyi bukások listájának kapuja.')
    ap.add_argument('--kapu', action='store_true', help='a lista ellenőrzése')
    ap.add_argument('--alap', default='origin/main', help='az összevetés alapja (alap: origin/main)')
    a = ap.parse_args()
    if not a.kapu:
        ap.print_usage()
        return 2
    hibak = kapu(a.alap)
    for h in hibak:
        print('HIBA ' + h)
    if hibak:
        print('Teendő: a lista csak csökkenhet; új sor csak a main-en mért bukásra, kitöltött `ok`/`feltetel`/`megmert` mezővel '
              '(`adat/SEMA.md` „ismert_helyi_bukasok”).')
        return 1
    print('ismert_helyi_kapu: rendben (%d sor)' % len(betolt()))
    return 0


if __name__ == '__main__':
    sys.exit(main())
