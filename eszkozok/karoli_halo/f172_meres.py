#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A besoroló téves lexéma-megnevezése az F172 rétegzett mintáján (F241 KU23.1; mérce: legfeljebb 2%, az (a) és a (b)
ágra külön is). A minta 1600 párja három vak bíráló ítéletével: f172/kulso_biralo/harom_biralo_itelet.tsv (fagyasztott).

Egység: a minta egy Károli-szava. Téves a megnevezés, ha a megnevezett Strong nincs a bíráló által a szóhoz jelölt
eredeti szavak Strongjai közt. Két szint, mindkettő a besorolo.py szabályával:
    szo:  csak a mintabeli előfordulás (minden mintaszó, a kötőszók és névmások is);
    vers: ahogy az eszköz dönt: a szó minden előfordulása a versben, az igekötős és összetett alakok is.
A fő szám az F172 saját bírálója (opus). A másik kettő (gemini, gpt) és a kétharmados többség tájékoztató.
A minta csak mér: a szabály egyetlen eleme sincs hozzá hangolva.

    python eszkozok/karoli_halo/f172_meres.py [--ki naplok/KAROLI_HALO_meres/F172_tevesztes]
"""
import argparse
import collections
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
sys.path.insert(0, os.path.join(os.path.dirname(ITT), 'karoli_strong'))
import besorolo as B  # noqa: E402
import pontossag_meres as PM  # noqa: E402

ITELET = os.path.join(B.GYOKER, 'f172', 'kulso_biralo', 'harom_biralo_itelet.tsv')
KERET = os.path.join(B.GYOKER, 'f172', 'keret.tsv')
BIRALOK = ('opus', 'gemini', 'gpt')
AGAK = ('a', 'b', 'osszes', 'b_a-tol_fuggetlenul')
MERCE = 0.02


def eredeti_strongok(versek):
    """{(vers, eredeti sorszám): Strong} a párosítás szótábláiból."""
    ki, d = {}, os.path.join(B.GYOKER, 'adat', 'karoli_strong')
    for nev in sorted(os.listdir(d)):
        if nev.startswith('szavak_'):
            for v, o, n, s in B.oszlopok(os.path.join(d, nev), 'vers', 'oldal', 'sorszam', 'strong'):
                if o == 'er' and v in versek:
                    ki[(v, n)] = s
    return ki


def megnevezes(ad, vers, sorszam, szint):
    """(Strong, ágak) vagy None: amit a besoroló a mintaszóra megnevez."""
    p = ad.parok.get(vers, {}).get(sorszam)
    if p is None or len(p[1]) != 1:
        return None
    hu, s = p[0], next(iter(p[1]))
    if s not in ad.tok.get(vers, ()):
        return None
    t = ad.tamogatas(vers, hu, s)
    if t is None:
        return None
    if szint == 'vers':
        elof, _ = B.elofordulasok(ad.karoli.get(vers, ''), [hu], {ad.to(hu)}, ad)
        if s not in B.lexema_vers(vers, elof, ad)[0]:
            return None
    agak = [t[0], 'osszes'] + (['b_a-tol_fuggetlenul'] if ad.feltetel_b(hu, s) else [])
    return s, agak


def meres(ad):
    """(összesítő sorok, téves megnevezések)."""
    minta = collections.OrderedDict()
    for r in B.TM.olvas(ITELET):
        minta.setdefault((r['vers'], r['hu_sorszam']), r)
    er = eredeti_strongok({v for v, _ in minta})
    suly = {r['reteg']: int(r['parsor']) for r in B.TM.olvas(KERET) if r.get('reteg')}
    n, x, hibak = collections.Counter(), collections.Counter(), []
    for (v, k), r in minta.items():
        for szint in ('szo', 'vers'):
            m = megnevezes(ad, v, k, szint)
            if m is None:
                continue
            s, agak = m
            teves = {}
            for b in BIRALOK:
                h = r[b + '_halmaz']
                teves[b] = s not in {er.get((v, i)) for i in h.split(',')} if h != '-' else True
            teves['tobbseg'] = sum(teves[b] for b in BIRALOK) >= 2
            for ag in agak:
                n[(szint, ag, r['reteg'])] += 1
                for b, t in teves.items():
                    x[(szint, ag, b, r['reteg'])] += t
            if szint == 'szo' and any(teves.values()):
                hibak.append((v, r['hu_szo'], s, agak[0], 'igen' if megnevezes(ad, v, k, 'vers') else 'nem',
                              ','.join(b for b in BIRALOK if teves[b])))
    ossz = []
    for szint in ('szo', 'vers'):
        for ag in AGAK:
            nn = sum(n[(szint, ag, h)] for h in suly)
            for b in BIRALOK + ('tobbseg',):
                xx = sum(x[(szint, ag, b, h)] for h in suly)
                also, felso = PM.wilson(xx, nn)
                rs = PM.retegzett({h: (x[(szint, ag, b, h)], n[(szint, ag, h)]) for h in suly}, suly)[0]
                ossz.append((szint, ag, b, nn, xx, xx / nn if nn else float('nan'), also, felso, rs))
    return len(minta), ossz, hibak


def main():
    ap = argparse.ArgumentParser(description='Téves megnevezés az F172-mintán (KU23.1).')
    ap.add_argument('--ki', default='')
    a = ap.parse_args()
    db, ossz, hibak = meres(B.Adat())
    fej = ['szint', 'ag', 'biralo', 'megnevezett', 'teves', 'arany', 'wilson_also95', 'wilson_felso95',
           'retegzett_arany']
    sorok = ['\t'.join(fej)] + ['\t'.join([s, g, b, str(n), str(x)] + ['%.4f' % y for y in r])
                                for s, g, b, n, x, *r in ossz]
    print('mintaszó: %d' % db)
    print('\n'.join(sorok))
    if a.ki:
        prov = ('# GENERÁLT: eszkozok/karoli_halo/f172_meres.py — kézzel nem szerkesztendő\n# scope=F172-minta, %d '
                'Károli-szó | forras=f172/kulso_biralo/harom_biralo_itelet.tsv, f172/keret.tsv, adat/karoli_strong/ '
                '(modell-kimenet) | ts=%s\n' % (db, B.TM.ts()))
        for nev, t in (('', sorok), ('_hibak', ['\t'.join(
                ['igehely', 'karoli_szo', 'megnevezett', 'ag', 'vers_szinten_is', 'tevesnek_itelo_biralo'])] + [
                    '\t'.join(h) for h in hibak])):
            with open('%s%s.tsv' % (a.ki, nev), 'w', encoding='utf-8', newline='\n') as f:
                f.write(prov + '\n'.join(t) + '\n')
    rossz = [t for t in ossz if t[2] == 'opus' and t[3] and t[5] > MERCE]
    sys.exit(1 if rossz else 0)


if __name__ == '__main__':
    main()
