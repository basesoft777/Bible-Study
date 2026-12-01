#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bdb_sefaria_pilot_meres.py — F0.81 B (N252, L8-D2): a Sefaria-pilot mérése 20 szócikken.

Bemenet: `konkordancia/BDB_rokon_irasok.tsv` (a `eszkozok/visszhang/bdb_rokon.py` gyorsítótára; a 20 Strongot a hívó előbb
lekérdezi: `python -I eszkozok/visszhang/bdb_rokon.py --strong H4116 …`) és az angol forrás `[…]` jelölői
(`konkordancia/BDB_teljes_unabridged.tsv`). Három szám Strongonként és összesen:
  - hozzáférés (van-e Sefaria-sor a Strongra);
  - nyelvenkénti szám-fedés: a jelölőkhöz (nyelvenként) van-e legalább annyi Sefaria-token (a felső korlát);
  - szigorú kontextus-illesztés: a jelölő utáni angol szöveg a Sefaria-token környezetében is megvan (az alsó korlát).
Fájlt nem ír. Futtatás: python eszkozok/bdb_sefaria_pilot_meres.py H4116 H7495 …
I/O: split('\t') (csv modul nélkül).
"""
import collections
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bdb_rokon_kieses as R  # noqa: E402

TABLA = os.path.join(R.GYOKER, 'konkordancia', 'BDB_rokon_irasok.tsv')


def main(strongok):
    tsv = {s.split('\t')[0]: s.split('\t')[2] for s in R.tsv_sorok()[1:] if s}
    sor = collections.defaultdict(list)
    fej = None
    with open(TABLA, encoding='utf-8', newline='') as f:
        for l in f.read().split('\n'):
            if not l or l.startswith('#'):
                continue
            p = l.split('\t')
            if fej is None:
                fej = p
                continue
            sor[p[0]].append(p)
    slot = szam = kontextus = hozzaferes = 0
    for s in strongok:
        t = tsv.get(s, '')
        en = [ny for ny, j in R.en_seq(t) if j]
        c, sf = collections.Counter(en), collections.Counter(r[2] for r in sor.get(s, []))
        slot += len(en)
        szam += sum(min(c[k], sf[k]) for k in c)
        hozzaferes += 1 if sor.get(s) else 0
        for m in re.finditer(r'(Arabic|Ethiopic|Syriac) \[…\]', t):
            utana = t[m.end():m.end() + 14].strip(' ,;')[:8]
            if utana and any((r[3] + ' ' + utana) in r[4] for r in sor.get(s, [])):
                kontextus += 1
    print('Strong %d; Sefaria-sor van %d; jelölő %d; szám-fedés %d (%.0f%%); szigorú kontextus-illesztés %d (%.0f%%)'
          % (len(strongok), hozzaferes, slot, szam, 100 * szam / max(slot, 1), kontextus, 100 * kontextus / max(slot, 1)))


if __name__ == '__main__':
    main(sys.argv[1:])
