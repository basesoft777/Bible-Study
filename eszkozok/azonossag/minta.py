#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mintavevő próbák a mérőhöz.

`--rossz`: a javítótábla ismert rossz hivatkozásai; `--jo MAG`: 250 BDB és 250 Thayer jó hely véletlen mintája (mindkettő
a `c666ad894` állapoton, a rétegítéletek megoszlásával). `--szamozas`: a cikk BDB-szövegében jelölés nélkül álló héber
számok, ahol a tábla más Károli-számot ad (csak mérés, a mai fán; `--lista FÁJL`: a helyek).
"""
import argparse
import collections
import os
import random
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemzo  # noqa: E402
import itelet  # noqa: E402
import teszt_azonossag as T  # noqa: E402

LAPOK = ('HAMART-001', 'ISTENTISZT-001')


def tsv(u):
    with open(os.path.join(T.REPO, u), encoding='utf-8') as f:
        s = [x.rstrip('\r\n').split('\t') for x in f if x.strip() and x[0] != '#']
    return [dict(zip(s[0], r)) for r in s[1:]]


def minta(rossz, mag):
    if rossz:
        return [itelet.Hely(r['szotar'], r['strong'], r['hibas_alak'], r['javitott_alak'])
                for r in tsv('adat/szotar_hu_javitas.tsv')
                if elemzo.cel_hivatkozas(r['hibas_alak']) and elemzo.cel_hivatkozas(r['javitott_alak'])]
    random.seed(mag)
    v = [r for r in tsv('adat/bdb_vers_jelentes.tsv') if r['mt_vers'] and r['bizonyossag'].startswith('biztos')
         and not r['okkod'] and r['szurt'] in ('', '0', 'nem')]
    h = [itelet.Hely('BDB', r['strong'], r['mt_vers'], r['mt_vers']) for r in random.sample(v, 250)]
    t = [r for r in tsv('adat/thayer_vers_jelentes.tsv') if r['karoli_vers']]
    return h + [itelet.Hely('Thayer', r['strong'], r['karoli_vers'], r['karoli_vers']) for r in random.sample(t, 250)]


def kartya_szavak(lap):
    """A lap 4.2 kártyáin szereplő héber szavak (`##### H0056 — … · BDB` címsorok)."""
    with open(os.path.join(T.REPO, 'lexikon', '%s_TUDOMANYOS.md' % lap), encoding='utf-8') as f:
        return set(re.findall(r'^##### (H\d{4}[a-z]?) — .*· BDB', f.read(), re.M))


def szamozas(lista):
    e = T.mero(T.REPO, {'szamozas': True})['szamozas']
    print('BDB-szócikk: %d, a cikk nem renderelhető: %d' % (e['strongok'], len(e['hibak'])))
    if not e['strongok']:
        raise SystemExit('HIBA: 0 vizsgált BDB-szócikk')
    if len(e['hibak']) * 100 > e['strongok']:       # a mérő hibája soha nem adhat néma nullát
        raise SystemExit('HIBA: a szócikkek több mint 1%%-a nem renderelhető, a számok nem érvényesek; pl. %s' % e['hibak'][:3])
    halmazok = [('minden BDB-szócikk', None)] + [('%s 4.2 kártyák' % lap, kartya_szavak(lap)) for lap in LAPOK]
    for nev, szavak in halmazok:
        s = [x for x in e['sorok'] if szavak is None or x[0] in szavak]
        biztos = [x for x in s if not x[5]]
        kettos = [x for x in s if x[5]]
        if szavak is not None and not szavak:
            raise SystemExit('HIBA: %s: 0 vizsgált szó' % nev)
        nem = sum(1 for x in e['hibak'] if szavak is None or x[0] in szavak)
        print('%s%s: jelöletlen héber szám %d (%d szócikkben); Károli-számként is értelmes (külön): %d '
              '(ebből a nyers magyarban nem áll: %d); nem renderelhető szócikk: %d'
              % (nev, '' if szavak is None else ' (%d szó)' % len(szavak), len(biztos), len({x[0] for x in biztos}),
                 len(kettos), sum(1 for x in kettos if not x[6]), nem))
        ism = [x for x in e['ismeretlen'] if szavak is None or x[0] in szavak]
        print('  jelöletlen szám, amelynek a Károli-párja nem ismert (nem mérhető): %d' % len(ism))
    print('másik kiadás („van d. H.”, Baer, Ginsburg) száma, külön szabály szerint, itt nem számolva: %d' % e['kiadas'])
    print('ismeretlen könyvű, ezért nem számolt, eltérő számú hely: %d' % e['ketes'])
    if lista:
        with open(lista, 'w', encoding='utf-8', newline='') as f:
            f.write('strong\tjeloletlen\tkaroli\tkarolikent_is_ertelmes\tnyers_magyarban\n')
            for st, k, fej, v, cel, kettos, nyers in e['sorok']:
                f.write('%s\t%s %d:%d\t%s\t%s\t%s\n' % (st, k, fej, v, ', '.join(cel), 'igen' if kettos else 'nem',
                                                      'igen' if nyers else 'nem'))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--rossz', action='store_true')
    g.add_argument('--jo', type=int, metavar='MAG')
    g.add_argument('--szamozas', action='store_true')
    p.add_argument('--lista', metavar='FÁJL')
    a = p.parse_args()
    if a.lista and not a.szamozas:
        p.error('a --lista csak a --szamozas mellett használható')
    if a.szamozas:
        szamozas(a.lista)
        return
    helyek = minta(a.rossz, a.jo)
    print('helyek', len(helyek))
    if not helyek:
        raise SystemExit('HIBA: 0 vizsgált hely')
    c, ki = collections.Counter(), []
    for h, it, _ret, tanu in T.mer_helyek(helyek, T.ALAP_ALLAPOT):
        k = ''.join(it[n][0] for n in itelet.RETEGEK)
        c[(h.szotar, k, T.tanu_szoveg(h, tanu)[0] if h.jo else '')] += 1
        ki.append((k, h.szotar, h.strong, h.ma, h.helyes, ' | '.join(it[n][1][:80] for n in itelet.RETEGEK)))
    for x in c.most_common():
        print(x)
    for x in ki:
        if x[0] not in ('RRJR', 'JJJJ'):
            print('#', *x, sep='\t')


if __name__ == '__main__':
    main()
