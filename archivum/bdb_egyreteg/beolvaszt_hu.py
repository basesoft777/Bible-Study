#!/usr/bin/env python
"""A BDB-javítások egyszeri beolvasztása a magyar fordításba (F241-BDB1, a `beolvaszt.py` párja).

A `forditasok.tsv` BDB-szakaszsora (`sz<n>`) a javított angol szakaszból készült fordítás: ha a szakasz angol szövege a
beolvasztással változott, a sor
  - `forditas_hu`-ja megkapja azokat a javításokat, amelyeket a megjelenítés (`bdb_rovidites`, a lapgen `kartya.futam_javit`
    láncának tábla-függő lépései) eddig ráillesztett: átírás (magyar alakkal), héber sorrend, betűjavítás, zárójel; és az angol
    szakasz egyértelmű héber betűjavításait (egy régi token → egy új token, nem sorrend-csere), amelyeket a megjelenítés
    kétértelműség miatt kihagyott;
  - `forras_hash`-e az új angol szakaszszöveg SHA-1-e (a fordítás a javítással azonos szöveg fordítása);
  - `megjegyzes`-e kiegészül.
A többi BDB magyar sor (változatlan angol szakasz, `teljes`, részlet) a megjelenítés javításait kapja (a hash alapja nem változik).
A sor csak akkor íródik át, ha a régi `forras_hash` a régi angol szakaszra aktuális volt (különben a szkript megáll).

  python eszkozok/bdb_jelolt/beolvaszt_hu.py --regi <a beolvasztás előtti bdb_szakaszok.tsv>          próba
  python eszkozok/bdb_jelolt/beolvaszt_hu.py --regi <…> --ir
TSV: split('\\t') / '\\t'.join, csv modul nélkül.
"""
import argparse
import collections
import os
import sys
import unicodedata

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
sys.path.insert(0, os.path.dirname(ITT))
import bdb_rovidites as R  # noqa: E402
import forras_javit  # noqa: E402
import szakasz_bemenet as SB  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(ITT))
FORD = os.path.join(GYOKER, 'adat', 'forditasok.tsv')
TABLA = os.path.join(GYOKER, 'adat', 'bdb_szakaszok.tsv')
URES_JAV = os.path.join(GYOKER, 'adat', '__nincs_javitotabla__.tsv')
MEGJ = 'F241-BDB1: a forrásjavítás beolvasztva (2026-12-22)'


def uj_szakaszok(strong, tab):
    """Az új (beolvasztott) tábla szakaszszövegei ráillesztés nélkül: {sorszam: szöveg}."""
    sorok = tab.get(strong)
    if not sorok:
        return {}
    szoveg, hatar = forras_javit.strong_nezet(sorok)
    return {int(x['sorszam']): szoveg[a:b] for a, b, x in hatar}


def tokencsere(regi, uj):
    """Az angol szakasz egyértelmű héber betűjavításai: {régi token (NFD): új token (NFD)}; sorrend-csere nem."""
    n = lambda t: unicodedata.normalize('NFD', t)
    a = [n(m.group(0)) for m in R._TOKEN_RE.finditer(regi)]
    b = [n(m.group(0)) for m in R._TOKEN_RE.finditer(uj)]
    if len(a) != len(b):
        return {}
    par = collections.defaultdict(set)
    for x, y in zip(a, b):
        if x != y:
            par[x].add(y)
    return {x: next(iter(y)) for x, y in par.items() if len(y) == 1 and x not in b and next(iter(y)) not in a}


def hu_javit(t, strong, regi_en, uj_en, stat):
    k = R._strong_kulcs(strong)
    t0 = t
    t = R.atiras_javit(t, k, magyar=True)
    t = R._sorrend_csere(t, k)
    t = R.betu_javit(t, k)
    t = R.zarojel_javit(t, k)
    if t != t0:
        stat['hu_megjelenites_szerint'] += 1
    cs = tokencsere(regi_en, uj_en)
    if cs:
        def csere(m):
            tok = m.group(0)
            u = cs.get(unicodedata.normalize('NFD', tok))
            if u is None:
                return tok
            stat['hu_token_csere'] += 1
            return u if tok == unicodedata.normalize('NFD', tok) else unicodedata.normalize('NFC', u)
        t = R._TOKEN_RE.sub(csere, t)
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--regi', required=True)
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    with open(FORD, encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    fej = sorok[1].split('\t')
    ix = {c: i for i, c in enumerate(fej)}
    tab = collections.OrderedDict()
    with open(TABLA, encoding='utf-8', newline='') as f:
        tsor = f.read().split('\n')
    tfej = tsor[2].split('\t')
    for s in tsor[3:]:
        if s:
            d = dict(zip(tfej, s.split('\t')))
            tab.setdefault(d['strong'], []).append(d)
    stat = collections.Counter()
    regi_cache, uj_cache = {}, {}
    ki = sorok[:2]
    for s in sorok[2:]:
        m = s.split('\t')
        if not s or m[ix['szotar']] != 'BDB' or m[ix['mezo']] != 'forditas_hu':
            ki.append(s)
            continue
        if not m[ix['jelentes_szam']].startswith('sz'):
            # a nem szakaszos sor (`teljes`, részlet): a megjelenítés javításai; a hash alapja (a teljes szócikk) nem változik
            hu = hu_javit(m[ix['forditas_hu']], m[ix['strong']], '', '', collections.Counter())
            if hu != m[ix['forditas_hu']]:
                stat['nem_szakasz_magyar_valtozott'] += 1
                m[ix['forditas_hu']] = hu
                mj = m[ix['megjegyzes']]
                m[ix['megjegyzes']] = (mj + '; ' if mj else '') + MEGJ
                s = '\t'.join(m)
            ki.append(s)
            continue
        st, n = m[ix['strong']], int(m[ix['jelentes_szam']][2:])
        if st not in regi_cache:
            regi_cache[st] = {x['sorszam']: x['szoveg'] for x in (SB.szakaszok(st, tabla=a.regi) or [])}
            uj_cache[st] = uj_szakaszok(st, tab)
        r, u = regi_cache[st].get(n), uj_cache[st].get(n)
        if r is None or u is None:
            print('HIBA: a szakasz hiányzik: %s sz%d' % (st, n), file=sys.stderr)
            return 2
        if SB.sha1(r) != m[ix['forras_hash']]:
            print('HIBA: a sor nem aktuális a régi angol szakaszra: %s sz%d' % (st, n), file=sys.stderr)
            return 2
        if r == u:
            stat['valtozatlan'] += 1
            hu = hu_javit(m[ix['forditas_hu']], st, '', '', collections.Counter())
            if hu != m[ix['forditas_hu']]:
                stat['valtozatlan_angol_magyar_valtozott'] += 1
                m[ix['forditas_hu']] = hu
                mj = m[ix['megjegyzes']]
                m[ix['megjegyzes']] = (mj + '; ' if mj else '') + MEGJ
                s = '\t'.join(m)
            ki.append(s)
            continue
        stat['atallitva'] += 1
        hu = hu_javit(m[ix['forditas_hu']], st, r, u, stat)
        if hu != m[ix['forditas_hu']]:
            stat['magyar_szoveg_valtozott'] += 1
        m[ix['forditas_hu']] = hu
        m[ix['forras_hash']] = SB.sha1(u)
        mj = m[ix['megjegyzes']]
        m[ix['megjegyzes']] = (mj + '; ' if mj else '') + MEGJ
        ki.append('\t'.join(m))
    print('BDB-szakaszsor: %s' % dict(stat))
    if a.ir:
        with open(FORD, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(ki))
        print('írva: %s' % FORD)
    return 0


if __name__ == '__main__':
    sys.exit(main())
