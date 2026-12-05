#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
F241_Z16_b76.py -- a TEREMT-001 döntésnapló-indoklásainak két adatszöveg-hibája (F241.Z16, O51/O21) az olvasói
indoklások javítótáblájában (adat/olvasoi_indoklasok.tsv, B76; DT-F241z16a). Munkaeszköz, nem a generátor része.

A csere: „<szó>” csoportjának szava → „<szó>” szócsaládjába tartozó szó; „ἄβυσσος-t ír” → „az ἄβυσσος szót
használja”. A meglévő olvasói sor szövege cserél (a hash marad); ahol nincs sor, új sor kerül be a lapra kerülő
szöveg hash-ével. A „a(z)” névelőt a generátor oldja fel (bemenet.kereszthiv.nevelo_felold), itt nem változik.
Írás előtt a többi sort az eredetivel összeveti, és eltérésnél megáll (CLAUDE.md „TSV-olvasás”).

Használat: python naplok/F241_Z16_b76.py [--ir]
"""

import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
from lapgen.bemenet.olvasoi_indok import indok_hash, lathato_reszek  # noqa: E402
from lapgen.bemenet.vizsgalt import indoklas_bontas  # noqa: E402

MOTIVUM = 'TEREMT-001'
JELOLTEK = os.path.join(GYOKER, 'adat', 'jeloltek.tsv')
TABLA = os.path.join(GYOKER, 'adat', 'olvasoi_indoklasok.tsv')
CSEREK = (('csoportjának szava', 'szócsaládjába tartozó szó'), ('ἄβυσσος-t ír', 'az ἄβυσσος szót használja'))
PROV = ('scope=manual | forras=dontesek/uj DT-F241z16a: a jeloltek.tsv indoklásának olvasói alakja, csak a '
        '„csoportjának szava” és az „ἄβυσσος-t ír” cserél (F241.Z16, O51/O21) | ts=2026-12-05')
REF = 'DT-F241z16a'


def csere(szoveg):
    for regi, uj in CSEREK:
        szoveg = szoveg.replace(regi, uj)
    return szoveg


def main():
    ir = '--ir' in sys.argv
    with open(JELOLTEK, encoding='utf-8', newline='') as f:
        jsorok = f.read().split('\n')
    fej = next(s for s in jsorok if s and not s.startswith('#')).split('\t')
    i_id, i_ind = fej.index('id'), fej.index('indoklas')
    with open(TABLA, encoding='utf-8', newline='') as f:
        eredeti = f.read().split('\n')
    tsorok = list(eredeti)
    hely = {}
    for n, s in enumerate(tsorok):
        m = s.split('\t')
        if len(m) == 5 and m[0] == MOTIVUM:
            hely[m[1]] = n
    valtozott = uj = 0
    latott = set()
    for s in jsorok[1:]:
        m = s.split('\t')
        if len(m) <= i_ind or m[i_id] != MOTIVUM:
            continue
        fo = m[i_ind].partition(' | ')[0]
        _n, _z, lapra = indoklas_bontas(fo)
        lapra = lapra.strip()
        if not lapra:
            continue
        h = indok_hash(lapra)
        if h in latott:
            continue
        latott.add(h)
        if h in hely:
            sor = tsorok[hely[h]].split('\t')
            ujszoveg = csere(sor[2])
            if ujszoveg != sor[2]:
                sor[2] = ujszoveg
                tsorok[hely[h]] = '\t'.join(sor)
                valtozott += 1
                print('csere  %s  %s' % (h, ujszoveg[:90]))
            continue
        ujszoveg = csere(lapra)
        if ujszoveg == lapra:
            continue
        if h not in {indok_hash(r) for r in lathato_reszek(m[i_ind])}:
            sys.exit('HIBA: a hash nem a B76 kulcsa: %s' % h)
        veg = len(tsorok) - 1 if tsorok and tsorok[-1] == '' else len(tsorok)
        tsorok.insert(veg, '\t'.join([MOTIVUM, h, ujszoveg, PROV, REF]))
        uj += 1
        print('új     %s  %s' % (h, ujszoveg[:90]))
    # összevetés: a nem érintett sorok változatlanok
    erintett = {n for n in hely.values()}
    for n, s in enumerate(eredeti):
        if n not in erintett and s not in tsorok:
            sys.exit('HIBA: egy nem érintett sor eltér: %s' % s[:80])
    print('%d sor szövege cserél, %d új sor' % (valtozott, uj))
    if ir:
        with open(TABLA, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(tsorok))
        print('megírva')


if __name__ == '__main__':
    main()
