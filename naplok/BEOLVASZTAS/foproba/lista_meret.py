#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lista_meret.py — a beírandó listák adatsorainak száma a listak.tsv `sorok` oszlopához mérve, írás előtt (F241-KI23.26).

    python …/foproba/lista_meret.py          minden lista, amely a fában áll

A beírók és a vezérszkript közös mérője: üres, csak fejléces vagy csonka lista, és a listak.tsv-ben nem szereplő bemenet hiba."""
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.abspath(os.path.join(ITT, '..', '..', '..'))


def adatsorok(ut):
    """A TSV sorai a `#` és az üres sorok nélkül; az első a fejléc."""
    with open(ut, encoding='utf-8', newline='') as f:
        return [x.rstrip('\r') for x in f.read().split('\n') if x.strip('\r') and not x.startswith('#')]


def vart():
    s = [x.split('\t') for x in adatsorok(os.path.join(ITT, 'listak.tsv'))]
    return {x[s[0].index('ut')]: x[s[0].index('sorok')] for x in s[1:]}


def bajok(gy, utak):
    """A listák baja név szerint; üres lista: mind a várt számú sorral áll."""
    v, ki = vart(), []
    for u in utak:
        t = os.path.join(gy, *u.split('/'))
        n = max(len(adatsorok(t)) - 1, 0) if os.path.exists(t) else -1
        if u not in v:
            ki.append('%s: nincs a listak.tsv-ben, a sorszáma nem mérhető' % u)
        elif not v[u].isdigit():
            ki.append('%s: a várt sorszám kitöltetlen (%s); ma: %d' % (u, v[u], n))
        elif n != int(v[u]):
            ki.append('%s: %s, a várt %s' % (u, 'nincs ilyen fájl' if n < 0 else '%d adatsor' % n, v[u]))
    return ki


def zarosor_baj(lepes, nev, sor):
    """A beíró próbájának záró sora a vart.tsv-ével, írás előtt; None, ha egyezik."""
    s = [x.split('\t') for x in adatsorok(os.path.join(ITT, 'vart.tsv'))]
    e = [x[s[0].index('ertek')] for x in s[1:] if (x[s[0].index('lepes')], x[s[0].index('nev')]) == (lepes, nev)]
    return None if e == [sor] else 'nem a várt darabszám; várt (vart.tsv, %s / %s): %s' % (lepes, nev, ' ; '.join(e) or 'nincs sora')


def main():
    utak = [u for u in vart() if os.path.exists(os.path.join(GY, *u.split('/')))]
    b = bajok(GY, utak)
    print('\n'.join(['HIBA: ' + x for x in b] + ['lista: %d, hiba: %d' % (len(utak), len(b))]))
    return 1 if b else 0


if __name__ == '__main__':
    sys.exit(main())
