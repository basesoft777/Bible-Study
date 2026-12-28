#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""jeloles_ellenoriz.py — a jelölés (KI23.21) csak a megengedett oszlopokat írta-e (F241-KI23.26; ELLENOR_FOPROBA_2, 2. tétel).

    python …/foproba/jeloles_ellenoriz.py --alap COMMIT

`bdb_szakaszok.tsv`: csak az új `folytatas` oszlop; `bdb_vers_jelentes.tsv`: `utvonal`, `szakasz`, `resz`, `bizonyossag`,
`csoport`, `csoport_jel`; `bdb_szakasz_hu.tsv`: `szoveg_hu`, `proveniencia` és az illesztés mérőszámai. A sorok száma és sorrendje
nem változhat. Kiírja oszloponként az eltérő cellák számát; tiltott oszlop: 1-es kód."""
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
ENGED = {'adat/bdb_szakaszok.tsv': {'folytatas'},
         'adat/bdb_vers_jelentes.tsv': {'utvonal', 'szakasz', 'resz', 'bizonyossag', 'csoport', 'csoport_jel'},
         'adat/bdb_szakasz_hu.tsv': None}         # a kulcs és a `jel` kivételével bármely mező
KULCS = ('strong', 'sorszam')


def sorok(szoveg):
    return [x.rstrip('\r').split('\t') for x in szoveg.split('\n') if x.strip() and not x.startswith('#')]


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--alap', required=True)
    a = p.parse_args()
    hiba = 0
    for t, enged in ENGED.items():
        regi = sorok(subprocess.run(['git', '-C', GY, 'show', '%s:%s' % (a.alap, t)], capture_output=True, check=True).stdout.decode('utf-8'))
        with open(os.path.join(GY, t), encoding='utf-8', newline='') as f:
            uj = sorok(f.read())
        rf, uf, c = regi[0], uj[0], collections.Counter()
        if len(regi) != len(uj) or [x for x in uf if x not in rf] not in ([], ['folytatas']) or [x for x in rf if x not in uf]:
            print('HIBA: %s: sorszám vagy fejléc: %d -> %d, új oszlop: %s' % (t, len(regi), len(uj), [x for x in uf if x not in rf]))
            hiba += 1
            continue
        for r, u in zip(regi[1:], uj[1:]):
            d, e = dict(zip(rf, r)), dict(zip(uf, u))
            for o in uf:
                if d.get(o, '') != e[o]:
                    c[o] += 1
        tilos = {o: n for o, n in c.items() if (o in KULCS if enged is None else o not in enged)}
        print('%s: %s' % (t, ', '.join('%s %d' % x for x in sorted(c.items())) or 'nincs változás'))
        if tilos or not c:
            print('HIBA: %s: %s' % (t, 'tiltott oszlop: %s' % tilos if tilos else 'nincs változás'))
            hiba += 1
    print('hiba: %d' % hiba)
    return 1 if hiba else 0


if __name__ == '__main__':
    sys.exit(main())
