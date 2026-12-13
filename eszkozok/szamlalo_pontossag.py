#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
szamlalo_pontossag.py -- F241-K54: a számláló-pontossági kapu mérője (E51, ma kapcsolatlan).

Egy okszámláló (`adat/hibaokok.tsv`, `szamlalo`) 0-s vagy kis találatszáma nem bizonyítja, hogy jól számol. A mérés a
`szamlalo-ellenor` agent TSV-je (`naplok/` alatt), fejléce: `lap sor csoport itelet reteg bizonyitek`. Két mód egy
fájlban (a NEM ELDÖNTHETŐ és a NEM IGAZOLT egyik hányadosba sem számít):
  * pontosság (a számláló találatai): `itelet` ∈ {VALÓDI, ÁLPOZITÍV, NEM ELDÖNTHETŐ};
    pontossag = VALÓDI / (VALÓDI + ÁLPOZITÍV);
  * teljesség (az ok ismert forráshelyei, ÁLNEGATÍV mód): `itelet` ∈ {MEGTALÁLT, ÁLNEGATÍV, NEM IGAZOLT};
    teljesseg = MEGTALÁLT / (MEGTALÁLT + ÁLNEGATÍV).
A pontossági sorok száma (VALÓDI + ÁLPOZITÍV + NEM ELDÖNTHETŐ) a számláló találatszáma, mintavételnél a `meres` mező
`n=` értéke.

A kapu (base..head; a `adat/hibaokok.tsv` minden új, `szamlalo`-parancsában változott vagy `kesz`-re váltó sorára):
  1. a `meres` mező (`naplok/<fájl>.tsv [n=<minta>]`) létező, a diffben szereplő `naplok/` TSV;
  2. a pontossági sorok száma = a találatszám (`n=`, különben az `utana` mező: a kapu a számlálót nem futtatja);
  3. az újraszámolt `pontossag` és `teljesseg` = a mező (két tizedesre kerekítve; `-`, ha a nevező 0);
  4. `kesz` oknál, ha nincs találat, a `teljesseg` kötelező (a 0 csak az ismert helyek visszakeresésével bizonyít);
  5. n < `min_n`: FIGYELMEZTETÉS („kis minta”); a pontosság a küszöb alatt: FIGYELMEZTETÉS, HIBA csak `kuszob_eles`-sel.
A küszöb (alap ≥ 0,8 és n ≥ 10) szerkesztői döntés: amíg nincs meg, a `kuszob_eles` hamis (nem buktat).
Hatály: amíg a `hibaokok.tsv` fejlécében nincs `pontossag`, `teljesseg`, `meres`, a kapu nem fut (a séma-bővítés a három
D20-ág merge-e után jön: SEMA 2.88, `push_elott.py`, CI). Régi sorra (a base-ben változatlan) nem hat.

Használat:
    python eszkozok/szamlalo_pontossag.py --meres naplok/<f>.tsv [--csoport <ok_id>]   # a mérés újraszámolása
    python eszkozok/szamlalo_pontossag.py --alap <ref> [--fej <ref>] [--kuszob 0.8] [--min-n 10] [--kuszob-eles]
Kilépési kód: 0 rendben, 1 HIBA, 2 használati vagy olvasási hiba.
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

HIBAOKOK = 'adat/hibaokok.tsv'
MERES_OSZLOPOK = ('lap', 'sor', 'csoport', 'itelet', 'reteg', 'bizonyitek')
UJ_OSZLOPOK = ('pontossag', 'teljesseg', 'meres')
VALODI, ALPOZITIV, NEM_ELDONTHETO = 'VALÓDI', 'ÁLPOZITÍV', 'NEM ELDÖNTHETŐ'
MEGTALALT, ALNEGATIV, NEM_IGAZOLT = 'MEGTALÁLT', 'ÁLNEGATÍV', 'NEM IGAZOLT'
PONTOSSAGI = (VALODI, ALPOZITIV, NEM_ELDONTHETO)
# a teljességi mód saját „nem dönthető” ítélete (az ismert hely ma nem igazolható): egyik hányadosba sem számít, és a
# pontossági sorok száma (n) sem nő tőle
ITELETEK = PONTOSSAGI + (MEGTALALT, ALNEGATIV, NEM_IGAZOLT)
KESZ = 'kesz'
NINCS = '-'
KUSZOB = 0.8        # javaslat; szerkesztői döntés (F241-K54), a döntésig nem élesítve
MIN_N = 10          # javaslat; alatta csak „kis minta” jelzés
HIBA, FIGYELMEZTETES = 'HIBA', 'FIGYELMEZTETES'   # a kapukeret szintnevei (ellenorzes/kozos.py Talalat)
_MERES_RX = re.compile(r'^(?P<ut>naplok/\S+\.tsv)(?:\s+n=(?P<n>\d+))?$')


class MeresHiba(Exception):
    """A mérő TSV nem olvasható (hiányzó fájl, rossz fejléc, ismeretlen ítélet)."""


# --- a mérő TSV ---------------------------------------------------------------------------------------------------

def _sorok(szoveg):
    return [s for s in szoveg.replace('\r\n', '\n').split('\n') if s and not s.startswith('#')]


def meres_sorai(szoveg, nev='mérés'):
    """A mérő TSV sorai szótárként (`split('\\t')`); rossz fejléc, ismeretlen ítélet vagy rövid sor MeresHiba."""
    sorok = _sorok(szoveg)
    if not sorok:
        raise MeresHiba('%s: nincs fejlécsor' % nev)
    fej = tuple(sorok[0].split('\t'))
    if fej != MERES_OSZLOPOK:
        raise MeresHiba('%s: a fejléc eltér a várttól (%s): %r' % (nev, '\t'.join(MERES_OSZLOPOK), fej))
    ki = []
    for i, sor in enumerate(sorok[1:], 2):
        mezok = sor.split('\t')
        if len(mezok) != len(MERES_OSZLOPOK):
            raise MeresHiba('%s, %d. sor: %d mező a %d helyett' % (nev, i, len(mezok), len(MERES_OSZLOPOK)))
        r = dict(zip(MERES_OSZLOPOK, mezok))
        if r['itelet'] not in ITELETEK:
            raise MeresHiba('%s, %d. sor: ismeretlen ítélet: %r' % (nev, i, r['itelet']))
        ki.append(r)
    return ki


def meres_beolvas(utvonal):
    if not os.path.isfile(utvonal):
        raise MeresHiba('hiányzik a mérő TSV: %s' % utvonal)
    with open(utvonal, 'rb') as f:
        return meres_sorai(f.read().decode('utf-8'), utvonal)


def _hanyados(szamlalo, nevezo):
    return None if nevezo == 0 else szamlalo / nevezo


def szamol(sorok, csoport=None):
    """A mérés számai: {VALÓDI, ÁLPOZITÍV, NEM ELDÖNTHETŐ, MEGTALÁLT, ÁLNEGATÍV: db, 'n': a pontossági sorok száma,
    'pontossag', 'teljesseg': hányados vagy None (a nevező 0)}. `csoport`-tal csak az adott csoport sorai."""
    db = {i: 0 for i in ITELETEK}
    for r in sorok:
        if csoport is None or r['csoport'] == csoport:
            db[r['itelet']] += 1
    db['n'] = sum(db[i] for i in PONTOSSAGI)
    db['pontossag'] = _hanyados(db[VALODI], db[VALODI] + db[ALPOZITIV])
    db['teljesseg'] = _hanyados(db[MEGTALALT], db[MEGTALALT] + db[ALNEGATIV])
    return db


def formaz(ertek):
    """A mező alakja: két tizedes (`0.93`), a nem értelmezhető hányados `-`."""
    return NINCS if ertek is None else '%.2f' % ertek


def meres_mezo(szoveg):
    """A `meres` mező: (útvonal, n vagy None); rossz alak ValueError."""
    m = _MERES_RX.match(szoveg.strip())
    if not m:
        raise ValueError('a `meres` mező alakja `naplok/<fájl>.tsv [n=<minta>]`, nem %r' % szoveg)
    return m.group('ut'), (int(m.group('n')) if m.group('n') else None)


def _egyezik(mezo, szamolt):
    if szamolt is None:
        return mezo == NINCS
    try:
        return abs(float(mezo) - round(szamolt, 2)) < 0.0051
    except ValueError:
        return False


def _talalatszam(ok_sor, n):
    if n is not None:
        return n
    try:
        return int(ok_sor.get('utana', ''))
    except ValueError:
        return None


def sor_ellenorzes(ok_sor, meres_sorok, n=None, kuszob=KUSZOB, min_n=MIN_N, kuszob_eles=False):
    """Egy `hibaokok.tsv`-sor és a mérése összevetése: [(szint, üzenet)]. `meres_sorok` a mérő TSV sorai (az okhoz
    tartozó csoportra szűrés nélkül: a mérés egy okra szól); `n` a `meres` mező mintaszáma."""
    ok_id = ok_sor.get('ok_id', '?')
    ki = []
    # több okot fedő mérésnél csak az ok saját csoportja számít, módonként (pontossági és teljességi sorok) külön
    # eldöntve: ha egy mód sorai közül egy sem az ok_id csoportjában áll (pl. alcsoport-névvel), az a mód egészére szól
    pont = [r for r in meres_sorok if r['itelet'] in PONTOSSAGI]
    telj = [r for r in meres_sorok if r['itelet'] not in PONTOSSAGI]
    sajat = [r for resz in (pont, telj)
             for r in ([x for x in resz if x['csoport'] == ok_id] if any(x['csoport'] == ok_id for x in resz) else resz)]
    s = szamol(sajat)
    talalat = _talalatszam(ok_sor, n)
    if talalat is None:
        ki.append((HIBA, '%s: a találatszám nem állapítható meg (nincs `n=` és az `utana` nem egész)' % ok_id))
    elif s['n'] != talalat:
        ki.append((HIBA, '%s: a mérés pontossági sorainak száma %d, a számláló találatszáma %d (%s)'
                   % (ok_id, s['n'], talalat, 'n=' if n is not None else 'utana')))
    for mezo, kulcs in (('pontossag', 'pontossag'), ('teljesseg', 'teljesseg')):
        ertek = ok_sor.get(mezo, NINCS) or NINCS
        if ertek == NINCS and s[kulcs] is None:
            continue
        if not _egyezik(ertek, s[kulcs]):
            ki.append((HIBA, '%s: a `%s` mező %s, a mérésből újraszámolva %s' % (ok_id, mezo, ertek, formaz(s[kulcs]))))
    if ok_sor.get('allapot') == KESZ and not talalat and s['teljesseg'] is None:
        ki.append((HIBA, '%s: `kesz` ok találat nélkül: a `teljesseg` kötelező (az ismert helyek visszakeresése, '
                   'ÁLNEGATÍV mód)' % ok_id))
    if s['n'] and s['n'] < min_n:
        ki.append((FIGYELMEZTETES, '%s: kis minta (n=%d < %d)' % (ok_id, s['n'], min_n)))
    if s['pontossag'] is not None and s['pontossag'] < kuszob:
        ki.append((HIBA if kuszob_eles else FIGYELMEZTETES,
                   '%s: a pontosság %s a küszöb (%s) alatt%s' % (ok_id, formaz(s['pontossag']), formaz(kuszob),
                                                               '' if kuszob_eles else ' (a küszöb nincs élesítve)')))
    return ki


# --- a kapu (base..head) ------------------------------------------------------------------------------------------

def git(root, *args):
    p = subprocess.run(['git', '-C', root] + list(args), capture_output=True)
    if p.returncode != 0:
        raise RuntimeError('git %s: %s' % (' '.join(args), p.stderr.decode('utf-8', 'replace').strip()))
    return p.stdout.decode('utf-8')


def fajl_refnel(root, ref, ut):
    """A fájl szövege a ref-nél; None, ha ott nincs."""
    p = subprocess.run(['git', '-C', root, 'show', '%s:%s' % (ref, ut)], capture_output=True)
    return p.stdout.decode('utf-8') if p.returncode == 0 else None


def ok_tabla(szoveg):
    """(fejléc, {ok_id: sor}) a `hibaokok.tsv` szövegéből; None szövegre (None, {})."""
    if szoveg is None:
        return None, {}
    sorok = _sorok(szoveg)
    if not sorok:
        return None, {}
    fej = tuple(sorok[0].split('\t'))
    ki = {}
    for sor in sorok[1:]:
        mezok = sor.split('\t')
        mezok += [''] * (len(fej) - len(mezok))
        r = dict(zip(fej, mezok))
        ki[r.get('ok_id', '')] = r
    return fej, ki


def hatalyos_sorok(regi, uj):
    """A kapu hatálya alá eső okok: új sor, változott `szamlalo`, vagy `kesz`-re váltó `allapot`."""
    ki = []
    for ok_id, r in uj.items():
        elozo = regi.get(ok_id)
        if (elozo is None or elozo.get('szamlalo') != r.get('szamlalo')
                or (r.get('allapot') == KESZ and elozo.get('allapot') != KESZ)):
            ki.append(ok_id)
    return ki


def ellenoriz(alap, fej, root=None, kuszob=KUSZOB, min_n=MIN_N, kuszob_eles=False):
    """A kapu a base..head diffen: [(szint, fájl, sor, üzenet)]. A séma-bővítés előtt (nincs `pontossag`,
    `teljesseg`, `meres` oszlop a fej-állapotban) üres."""
    root = root or ROOT
    uj_szoveg = fajl_refnel(root, fej, HIBAOKOK)
    uj_fej, uj = ok_tabla(uj_szoveg)
    if uj_fej is None or not set(UJ_OSZLOPOK) <= set(uj_fej):
        return []
    _regi_fej, regi = ok_tabla(fajl_refnel(root, alap, HIBAOKOK))
    valtozott = set(git(root, '-c', 'core.quotePath=false', 'diff', '--name-only', alap, fej).split('\n'))
    sorszam = {r.split('\t')[0]: i for i, r in enumerate(uj_szoveg.replace('\r\n', '\n').split('\n'), 1)}
    ki = []
    for ok_id in hatalyos_sorok(regi, uj):
        r, n_sor = uj[ok_id], sorszam.get(ok_id, 0)
        try:
            ut, n = meres_mezo(r.get('meres', ''))
        except ValueError as hiba:
            ki.append((HIBA, HIBAOKOK, n_sor, '%s: %s' % (ok_id, hiba)))
            continue
        if ut not in valtozott:
            ki.append((HIBA, HIBAOKOK, n_sor, '%s: a mérő TSV (%s) nem szerepel a diffben' % (ok_id, ut)))
            continue
        szoveg = fajl_refnel(root, fej, ut)   # a diff törölheti is: akkor a fej-állapotban nincs
        if szoveg is None:
            ki.append((HIBA, HIBAOKOK, n_sor, '%s: hiányzik a mérő TSV: %s' % (ok_id, ut)))
            continue
        try:
            meres = meres_sorai(szoveg, ut)
        except MeresHiba as hiba:
            ki.append((HIBA, HIBAOKOK, n_sor, '%s: %s' % (ok_id, hiba)))
            continue
        ki.extend((sz, HIBAOKOK, n_sor, u)
                  for sz, u in sor_ellenorzes(r, meres, n, kuszob, min_n, kuszob_eles))
    return ki


# --- CLI ----------------------------------------------------------------------------------------------------------

def main(argv=None):
    p = argparse.ArgumentParser(description='A számláló-pontossági kapu mérője (F241-K54, E51)')
    p.add_argument('--meres', help='egy mérő TSV újraszámolása')
    p.add_argument('--csoport', help='csak ennek a csoportnak a sorai (--meres mellett)')
    p.add_argument('--alap', help='a kapu alapja (base ref)')
    p.add_argument('--fej', default='HEAD', help='a kapu feje (alap: HEAD)')
    p.add_argument('--kuszob', type=float, default=KUSZOB, help='pontossági küszöb (szerkesztői döntés; alap 0.8)')
    p.add_argument('--min-n', type=int, default=MIN_N, help='a legkisebb nem „kis” minta (alap 10)')
    p.add_argument('--kuszob-eles', action='store_true', help='a küszöb alatti pontosság HIBA (a döntésig ne)')
    a = p.parse_args(argv)
    if a.meres:
        try:
            s = szamol(meres_beolvas(a.meres), a.csoport)
        except MeresHiba as hiba:
            print('HIBA: %s' % hiba)
            return 2
        print('n=%d · VALÓDI %d / ÁLPOZITÍV %d / NEM ELDÖNTHETŐ %d · pontossag=%s · MEGTALÁLT %d / ÁLNEGATÍV %d · '
              'teljesseg=%s' % (s['n'], s[VALODI], s[ALPOZITIV], s[NEM_ELDONTHETO], formaz(s['pontossag']),
                                s[MEGTALALT], s[ALNEGATIV], formaz(s['teljesseg'])))
        if s['n'] and s['n'] < a.min_n:
            print('FIGYELMEZTETÉS: kis minta (n=%d < %d)' % (s['n'], a.min_n))
        return 0
    if not a.alap:
        p.error('--meres vagy --alap kell')
    try:
        talalatok = ellenoriz(a.alap, a.fej, ROOT, a.kuszob, a.min_n, a.kuszob_eles)
    except RuntimeError as hiba:
        print('HIBA: %s' % hiba)
        return 2
    for sz, f, n, u in talalatok:
        print('%s %s:%d %s' % ('FIGYELMEZTETÉS' if sz == FIGYELMEZTETES else sz, f, n, u))
    hiba = any(sz == HIBA for sz, _f, _n, _u in talalatok)
    print('E51: %s' % ('HIBA' if hiba else 'RENDBEN'))
    return 1 if hiba else 0


if __name__ == '__main__':
    sys.exit(main())
