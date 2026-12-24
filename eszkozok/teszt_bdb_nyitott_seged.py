#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Teszt-segéd (F241-KI23.9): a szerkesztő döntése szerint nyers alakra állított, nyitott BDB-cserék
(`naplok/BEOLVASZTAS/bdb_pr/nyitott_cserek.tsv`). A rögzített tesztminták ehhez mérnek: a listán álló csere a szövegben a
`mai_alak`-kal áll, minden más javítás a javított alakkal. A lista változhat: darabszám és tétel nincs beégetve."""
import collections
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

NYITOTT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       'naplok', 'BEOLVASZTAS', 'bdb_pr', 'nyitott_cserek.tsv')


def cserek(nyelv):
    """{(strong, szakasz): [sor-dict]} a nyitott listából; `nyelv`: „angol” | „magyar”."""
    with open(NYITOTT, encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r') for x in f.read().split('\n') if x and not x.startswith('#')]
    fej = s[0].split('\t')
    ki = collections.defaultdict(list)
    for x in s[1:]:
        d = dict(zip(fej, x.split('\t')))
        if d['nyelv'] == nyelv:
            ki[(d['strong'], d['szakasz'])].append(d)
    return ki


def javitott_valtozatok(szoveg, lista):
    """A cella szövege a nyitott cserékkel visszaírva (a helyet a lista nem rögzíti, ezért két változat: cserénként az első, ill.
    minden előfordulás). Arra való, hogy egy javított alak hiányát a nyitott lista magyarázza-e."""
    egy = mind = szoveg
    for d in sorted(lista, key=lambda d: -len(d['mai_alak'])):
        egy = egy.replace(d['mai_alak'], d['elvetett_alak'], 1)
        mind = mind.replace(d['mai_alak'], d['elvetett_alak'])
    return (egy, mind)


def mai_alakban(alak, lista):
    """A javított alak, benne a nyitott helyek a `mai_alak`-kal (ha a lista egyik eleme sem érinti, változatlan)."""
    for d in lista:
        if d['elvetett_alak'] and d['elvetett_alak'] in alak:
            alak = alak.replace(d['elvetett_alak'], d['mai_alak'])
    return alak
