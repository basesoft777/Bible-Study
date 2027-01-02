#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
cikk_elszamolas.py -- egy cikk előkészítő mappájának elszámolás-ellenőrzése (F297). Csak olvas.

A mappa a `naplok/*/teljesseg_<ID>.tsv` mintával található meg (pontosan egy találat kell), vagy a
`--mappa` adja. Három vizsgálat:
    (a) a `teljesseg_<ID>_karoli_besorolas.tsv` a mérés minden Károli-hálós versét pontosan egyszer
        tartalmazza, és a közös besoroló ellenőrzése (`karoli_halo/besorolo.py --ellenoriz`) hibátlan;
    (b) a `strong` háló minden ELTÉRÉS sorát darabszámmal kiírja (a Strong-háló hiánya hiba);
    (c) az `eszkozok/bemenet_teljesseg.py` szerint az <ID>-nél HIBA-s minden bemenetnek pontosan egy
        sora van a `<mappa>/bemenet_javaslat.tsv`-ben (bemenet, tabla, javaslat, indok, alap); a
        `javaslat` `potlas` vagy `kivetel`, az `indok` és az `alap` nem üres. Ismeretlen (nem kötelező-aktív)
        vagy kettős bemenet hiba; a már pótolt bemenet javaslatsora maradhat.

Kilépési kód: 0, ha nincs hiba; különben 1, hibánként egy sor.

Használat:
    python eszkozok/teszt_cikk_elszamolas.py ID [--mappa naplok/<mappa>]
"""
import argparse
import collections
import glob
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bemenet_teljesseg as BT  # noqa: E402
import teljesseg_meres as TM  # noqa: E402

GYOKER = TM.GYOKER
JAVASLAT_FEJ = ['bemenet', 'tabla', 'javaslat', 'indok', 'alap']
JAVASLAT_ERTEKEK = ('potlas', 'kivetel')


def mappa_keres(mid, gyoker=GYOKER, mappa=''):
    """(mappa, '') vagy ('', hibaüzenet)."""
    nev = 'teljesseg_%s.tsv' % mid
    if mappa:
        m = mappa if os.path.isabs(mappa) else os.path.join(gyoker, mappa)
        if os.path.isfile(os.path.join(m, nev)):
            return m, ''
        return '', 'a megadott mappában nincs %s: %s' % (nev, mappa)
    talalat = sorted(glob.glob(os.path.join(glob.escape(gyoker), 'naplok', '*', glob.escape(nev))))
    if len(talalat) == 1:
        return os.path.dirname(talalat[0]), ''
    return '', 'a naplok/*/%s minta %d találatot ad%s' % (
        nev, len(talalat), ''.join(' %s' % os.path.relpath(t, gyoker).replace(os.sep, '/') for t in talalat))


def karoli_hibak(mid, mappa, meres_sorok, meres, ad=None):
    """(a) vizsgálat → hibalista."""
    ut = os.path.join(mappa, 'teljesseg_%s_karoli_besorolas.tsv' % mid)
    if not os.path.isfile(ut):
        return ['hiányzik a besorolás: %s' % ut]
    versek = {r['igehely'] for r in meres_sorok if r.get('halo') == 'karoli'}
    if not versek:
        return ['a mérésben nincs Károli-háló: %s' % meres]
    try:
        db = collections.Counter(r.get('igehely', '') for r in TM.olvas(ut))
        hibak = ['Károli-hálós vers hiányzik a besorolásból: %s' % v
                 for v in sorted(versek, key=TM.kulcs) if not db[v]]
        hibak += ['Károli-hálós vers többször áll a besorolásban: %s (%d)' % (v, db[v])
                  for v in sorted(versek, key=TM.kulcs) if db[v] > 1]
        hibak += ['besoroló: %s' % h for h in TM.besorolo().ellenoriz_fajl(ut, meres, ad)]
    except Exception as h:  # noqa: BLE001 — BesorolasHiba vagy sérült tábla: hibasor, nem veremkiírás
        return ['a besorolás ellenőrzése nem futott le: %s: %s' % (type(h).__name__, h)]
    return [' '.join(h.split()) for h in hibak]


def strong_elteresek(meres_sorok):
    """(b) vizsgálat → (a strong háló sorainak száma, az ELTÉRÉS sorok)."""
    strong = [r for r in meres_sorok if r.get('halo') == 'strong']
    return len(strong), [r for r in strong if r.get('allapot') == 'ELTÉRÉS']


def javaslat_hibak(mid, mappa, gyoker=GYOKER):
    """(c) vizsgálat → (a HIBA-s bemenetek, hibalista)."""
    e = BT.ellenoriz(gyoker)
    if mid not in e['motivumok']:
        return [], ['%s nem küszöbös motívum (adat/lap_kuszob.tsv), a bemenetei nem vizsgálhatók' % mid]
    hibas = [bid for m, bid in e['hibak'] if m == mid]
    ismert = {bid for bid, _, _ in BT.bemenetek(gyoker)}
    ut = os.path.join(mappa, 'bemenet_javaslat.tsv')
    if not os.path.isfile(ut):
        return hibas, ['hiányzik a javaslatsor: %s (nincs bemenet_javaslat.tsv)' % b for b in hibas]
    with open(ut, encoding='utf-8-sig') as f:
        fej, sorok = BT.tsv_pars(f.read())
    if fej != JAVASLAT_FEJ:
        return hibas, ['bemenet_javaslat.tsv: a fejléc nem `%s`' % ' '.join(JAVASLAT_FEJ)]
    hibak, db = [], collections.Counter()
    for n, r in enumerate(sorok, 1):
        if len(r) != len(JAVASLAT_FEJ):
            hibak.append('bemenet_javaslat.tsv %d. adatsor: %d mező %d helyett' % (n, len(r), len(JAVASLAT_FEJ)))
            continue
        m = dict(zip(JAVASLAT_FEJ, (x.strip() for x in r)))
        db[m['bemenet']] += 1
        if m['bemenet'] not in ismert:
            hibak.append('ismeretlen bemenet: „%s” (%d. adatsor)' % (m['bemenet'], n))
        if m['javaslat'] not in JAVASLAT_ERTEKEK:
            hibak.append('rossz javaslatérték: %s „%s” (potlas vagy kivetel)' % (m['bemenet'], m['javaslat']))
        hibak += ['üres %s: %s (%d. adatsor)' % (k, m['bemenet'], n) for k in ('indok', 'alap') if not m[k]]
    hibak += ['kettős javaslatsor: %s (%d)' % (b, k) for b, k in db.items() if k > 1]
    hibak += ['hiányzik a javaslatsor: %s' % b for b in hibas if not db[b]]
    return hibas, hibak


def ellenoriz(mid, gyoker=GYOKER, mappa='', ad=None):
    """(hibalista, tájékoztató sorok)."""
    m, hiba = mappa_keres(mid, gyoker, mappa)
    if hiba:
        return [hiba], []
    meres = os.path.join(m, 'teljesseg_%s.tsv' % mid)
    info = ['mappa: %s' % m.replace(os.sep, '/')]
    try:
        meres_sorok = TM.olvas(meres)
    except (IndexError, UnicodeDecodeError) as h:
        return ['a mérés nem olvasható: %s (%s)' % (meres, type(h).__name__)], info
    hibak = karoli_hibak(mid, m, meres_sorok, meres, ad)
    n, elt = strong_elteresek(meres_sorok)
    if not n:
        hibak.append('a mérésben nincs Strong-háló: %s' % meres)
    info.append('strong háló: %d sor, ebből ELTÉRÉS %d' % (n, len(elt)))
    info += ['  ELTÉRÉS  %s  %s' % (r.get('igehely', ''), r.get('reszlet', '')) for r in elt]
    hibas, h = javaslat_hibak(mid, m, gyoker)
    info.append('HIBA-s bemenet: %d %s' % (len(hibas), ', '.join(hibas)))
    return hibak + h, info


def main(argv=None):
    ap = argparse.ArgumentParser(description='Cikk-elszámolás ellenőrzése (F297).')
    ap.add_argument('id')
    ap.add_argument('--mappa', default='', help='az előkészítő mappa (alap: naplok/*/teljesseg_<ID>.tsv)')
    a = ap.parse_args(argv)
    hibak, info = ellenoriz(a.id, mappa=a.mappa)
    for s in info:
        print(s)
    for h in hibak:
        print('HIBA  %s' % h)
    print('EREDMÉNY: %s' % ('HIBA (%d)' % len(hibak) if hibak else 'RENDBEN'))
    return 1 if hibak else 0


if __name__ == '__main__':
    sys.exit(main())
