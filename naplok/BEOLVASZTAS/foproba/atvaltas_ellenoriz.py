#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""atvaltas_ellenoriz.py — az átváltás (KI23.7, D80) csak az előre mért 233 sort és három mezőt írta-e (F241-KI23.26).

    python …/foproba/atvaltas_ellenoriz.py --alap COMMIT

A `bdb_vers_jelentes.tsv` mai és `--alap`-beli sorait helyükön veti össze: más mező, más sorszám vagy az
`atvaltas_tabla.tsv`-től (strong, régi és új Károli-vers) eltérő változás: 1-es kód, név szerint."""
import argparse
import collections
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
GY = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
T = 'adat/bdb_vers_jelentes.tsv'
MEZOK = {'karoli_vers', 'vers_feloldas', 'okkod'}


def sorok(szoveg):
    return [x.split('\t') for x in szoveg.split('\n') if x and not x.startswith('#')]


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--alap', required=True)
    a = p.parse_args()
    regi = sorok(subprocess.run(['git', '-C', GY, 'show', '%s:%s' % (a.alap, T)], capture_output=True, check=True).stdout.decode('utf-8'))
    with open(os.path.join(GY, T), encoding='utf-8', newline='') as f:
        uj = sorok(f.read())
    with open(os.path.join(GY, 'naplok/BEOLVASZTAS/bdb_jel/atvaltas_tabla.tsv'), encoding='utf-8') as f:
        v = sorok(f.read())
    if regi[0] != uj[0] or len(regi) != len(uj):
        sys.exit('HIBA: a fejléc vagy a sorok száma változott: %d -> %d' % (len(regi), len(uj)))
    fej, hiba, van = regi[0], [], collections.Counter()
    s, k = fej.index('strong'), fej.index('karoli_vers')
    for r, u in zip(regi[1:], uj[1:]):
        if r == u:
            continue
        mas = {fej[i] for i in range(len(fej)) if r[i] != u[i]} - MEZOK
        if mas:
            hiba.append('%s: más mező is változott: %s' % (r[s], ', '.join(sorted(mas))))
        van[r[s], r[k] or '—', u[k] or '—'] += 1
    d = {n: i for i, n in enumerate(v[0])}
    vart = collections.Counter((x[d['strong']], x[d['karoli_regi']] or '—', x[d['karoli_uj']] or '—') for x in v[1:])
    hiba += ['nem várt változás: %s: %s -> %s' % x for x in sorted((van - vart).elements())]
    hiba += ['elmaradt változás: %s: %s -> %s' % x for x in sorted((vart - van).elements())]
    print('\n'.join(hiba[:40]))
    print('változott sor: %d, várt: %d, hiba: %d' % (sum(van.values()), sum(vart.values()), len(hiba)))
    return 1 if hiba else 0


if __name__ == '__main__':
    sys.exit(main())
