#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F205 TV1.1 (DT803): az `adat/jeloltek.tsv` új utolsó oszlopa, a `targy`.

A fejléc végére `targy`, minden adatsor végére egy tabulátor (üres mező), az 1. megjegyzéssor kulcsleírása bővül.
Olvasás split('\\t'), írás '\\t'.join() (CLAUDE.md, TSV-szabály). Írás előtt ÉS után ellenőrzi, hogy minden régi
adatsor új bájtjai == a régi bájtok + b'\\t', a sorszám azonos és minden adatsor 15 mezős; eltérésnél nem ír, ill.
visszaállítja az eredetit.

    python naplok/F205_targy_bovit.py        # szárazfutás
    python naplok/F205_targy_bovit.py --ir
"""
import argparse
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TSV = os.path.join(ROOT, 'adat', 'jeloltek.tsv')

REGI_FEJLEC = ['id', 'igehely', 'forras_kereses', 'dontes', 'indoklas', 'karoli_szo', 'azonositas_modja',
               'megbizhatosag', 'datum', 'jelolt_tipus', 'cel_id', 'cel_igehely', 'cel_alpont', 'dontes_ref']
UJ_FEJLEC = REGI_FEJLEC + ['targy']
REGI_KOMMENT = ('# A kereszthivatkozas-naplo gepi alakja. Kulcs: id + igehely + jelolt_tipus + cel_id '
                '(DT277). Sema: adat/SEMA.md 2.4')
UJ_KOMMENT = ('# A kereszthivatkozas-naplo gepi alakja. Kulcs: id + igehely + jelolt_tipus + cel_id '
              '(DT277), a tanulmany-jeloltnel + targy (DT803). Sema: adat/SEMA.md 2.4')


def adatsor_e(sor):
    return bool(sor) and not sor.startswith(b'#')


def bovit(eredeti):
    """(uj_bajtok, adatsorszam); ValueError, ha a tábla nem a várt alakú."""
    if b'\r' in eredeti:
        raise ValueError('CR a táblában')
    if not eredeti.endswith(b'\n'):
        raise ValueError('a tábla nem újsorral végződik')
    sorok = eredeti[:-1].split(b'\n')
    if sorok[0].decode('utf-8') != REGI_KOMMENT:
        raise ValueError('váratlan első sor')
    if sorok[1].decode('utf-8').split('\t') != REGI_FEJLEC:
        raise ValueError('váratlan fejléc')
    uj = [UJ_KOMMENT.encode('utf-8'), '\t'.join(UJ_FEJLEC).encode('utf-8')]
    n = 0
    for s in sorok[2:]:
        if not adatsor_e(s):
            uj.append(s)
            continue
        m = s.decode('utf-8').split('\t')
        if len(m) != len(REGI_FEJLEC):
            raise ValueError('mezőszám %d: %r' % (len(m), s[:100]))
        uj.append('\t'.join(m + ['']).encode('utf-8'))
        n += 1
    return b'\n'.join(uj) + b'\n', n


def ellenoriz(eredeti, uj):
    """Hibák listája: az új tábla csak a várt módon térhet el a régitől."""
    hibak = []
    if not uj.endswith(b'\n') or b'\r' in uj:
        return ['a záró újsor hiányzik vagy CR van']
    r, u = eredeti[:-1].split(b'\n'), uj[:-1].split(b'\n')
    if len(r) != len(u):
        return ['a sorok száma eltér: %d -> %d' % (len(r), len(u))]
    if u[0].decode('utf-8') != UJ_KOMMENT or u[1].decode('utf-8').split('\t') != UJ_FEJLEC:
        hibak.append('a fejléc vagy a megjegyzéssor nem a várt')
    for i, (a, b) in enumerate(zip(r[2:], u[2:]), start=3):
        if adatsor_e(a):
            if b != a + b'\t':
                hibak.append('%d. sor: nem a régi bájtok + tabulátor' % i)
            elif len(b.split(b'\t')) != len(UJ_FEJLEC):
                hibak.append('%d. sor: nem %d mezős' % (i, len(UJ_FEJLEC)))
        elif a != b:
            hibak.append('%d. sor: a megjegyzés/üres sor eltér' % i)
    return hibak


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--ir', action='store_true')
    a = p.parse_args()
    with open(TSV, 'rb') as f:
        eredeti = f.read()
    sorok = eredeti.split(b'\n')
    if len(sorok) > 1 and sorok[1].decode('utf-8').split('\t') == UJ_FEJLEC:
        print('már bővítve — nincs teendő')
        return 0
    try:
        uj, n = bovit(eredeti)
    except ValueError as exc:
        print('HIBA: %s' % exc, file=sys.stderr)
        return 1
    hibak = ellenoriz(eredeti, uj)
    if hibak:
        for h in hibak[:10]:
            print('HIBA: %s' % h, file=sys.stderr)
        return 1
    print('adatsor: %d; minden sor: régi bájtok + egy tabulátor, %d mező; összes sor: %d'
          % (n, len(UJ_FEJLEC), len(uj[:-1].split(b'\n'))))
    if a.ir:
        with open(TSV, 'wb') as f:
            f.write(uj)
        with open(TSV, 'rb') as f:
            utana = f.read()
        hibak = ellenoriz(eredeti, utana)
        if hibak:
            with open(TSV, 'wb') as f:
                f.write(eredeti)
            print('HIBA: az írás utáni összevetés eltért, visszaállítva: %s' % hibak[:3], file=sys.stderr)
            return 1
        print('írva: adat/jeloltek.tsv (írás utáni összevetés rendben)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
