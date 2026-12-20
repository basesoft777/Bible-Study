#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
vitatott_lenyomat.py -- az `adat/vitatott_forrasok.tsv` összefoglaló-lenyomata (D44; CI E54).

A második kéz (`ellenorzes` mező) csak arra az összefoglalóra érvényes, amelyet látott. A jelölés
`[összefoglaló-lenyomat: <8 hex>]`: az `osszefoglalo` mező UTF-8 SHA-256-jának első 8 hexa jegye. Ha az összefoglaló utána változik,
a jelölés elavul, és az E54 HIBA. A meglévő sorokhoz nem kell lenyomat; csak az új vagy változott sorhoz.

Használat:
    python eszkozok/vitatott_lenyomat.py <motivum> <pont>      # kiírja a helyes jelölést
"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

TABLA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'adat', 'vitatott_forrasok.tsv')
JELOLES_RX = re.compile(r'\[összefoglaló-lenyomat: ([0-9a-f]{8})\]')


def lenyomat(osszefoglalo):
    """Az összefoglaló UTF-8 SHA-256-jának első 8 hexa jegye."""
    return hashlib.sha256(osszefoglalo.encode('utf-8')).hexdigest()[:8]


def jeloles(osszefoglalo):
    return '[összefoglaló-lenyomat: %s]' % lenyomat(osszefoglalo)


def main(argv):
    if len(argv) != 3:
        print('Használat: python eszkozok/vitatott_lenyomat.py <motivum> <pont>', file=sys.stderr)
        return 2
    with open(TABLA, 'rb') as f:
        sorok = [s for s in f.read().decode('utf-8').replace('\r\n', '\n').split('\n') if s and not s.startswith('#')]
    fej = sorok[0].split('\t')
    for s in sorok[1:]:
        m = dict(zip(fej, s.split('\t')))
        if m.get('motivum') == argv[1] and m.get('pont') == argv[2]:
            print(jeloles(m['osszefoglalo']))
            return 0
    print('Nincs ilyen sor: %s / %s' % (argv[1], argv[2]), file=sys.stderr)
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
