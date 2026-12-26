#!/usr/bin/env python
"""241 KI23.4: a kapitány két listafeltétele (2026-12-24, a #1511 ellenőri köre nyomán); csak olvas.

1. Minden `ATEMELT::szorend` sorhoz a vak ítélők az új alakot fogadták el (`vak/kulcs*.tsv`, `vak/valasz_1..5.tsv`).
2. A `kiesesjel` sor MACULA_GOROG tanújának verse a cellában áll, vagy a versben áll a címszó Strong-száma (TAGNT).
A bukó sorokat név szerint kiírja; kilépési kód: 1, ha van ilyen.
"""
import collections
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.abspath(os.path.join(ITT, '..', '..', '..'))


def tabla(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.strip('\r') and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]]


def main():
    itelet = {}
    valasz = {}
    for ut in sorted(glob.glob(os.path.join(ITT, 'vak', 'valasz_[1-5].tsv'))):
        for r in tabla(ut):
            valasz[r['sorszam']] = r['jobb']
    for nev in ('kulcs.tsv', 'kulcs_teljes.tsv'):
        for r in tabla(os.path.join(ITT, 'vak', nev)):
            j = valasz.get(r['sorszam'], '')
            itelet[r['azon']] = j if j not in ('A', 'B') else 'regi' if j == r['melyik_a_regi'] else 'uj'
    lista = [r for r in tabla(os.path.join(ITT, 'valtozaslista.tsv')) if r['allapot'] in ('irhato', 'atemelt')]
    strongok = collections.defaultdict(set)
    for r in tabla(os.path.join(GY, 'konkordancia', 'TAGNT_kivonat.tsv')):
        strongok[r['Igehely']] |= {'G%04d' % int(n) for n in re.findall(r'G0*(\d+)', r['Strong-szám'])}
    if not strongok or not valasz:
        sys.exit('HIBA: üres bemenet')
    cella = {(r['strong'], r['jelentes_szam']): r['forditas_hu'] for r in tabla(os.path.join(GY, 'adat', 'forditasok.tsv'))
             if r['szotar'] == 'Thayer' and r['mezo'] == 'forditas_hu'}
    db, bukik = collections.Counter(), []
    for r in lista:
        strong = re.search(r'strong=(G\d+)', r['kulcs'])[1]
        if 'ATEMELT::szorend' in r['tanuk']:
            db['szorend'] += 1
            if itelet.get(r['azon']) != 'uj':
                bukik.append((r['azon'], strong, 'szorend', itelet.get(r['azon'], 'nincs vak ítélet')))
        if 'ATEMELT::kiesesjel' in r['tanuk']:
            db['kiesesjel'] += 1
            for vers in re.findall(r'MACULA_GOROG::([^:]+:\d+)::', r['tanuk']):
                db['kiesesjel, MACULA_GOROG'] += 1
                sz = re.search(r'jelentes_szam=([^|]+)|sorszam=(\d+)', r['kulcs'])
                szoveg = cella.get((strong, sz[1] or 'sz' + sz[2]), '')
                hol = [n for n, jo in (('cella', re.search(r'(?<!\w)%s(?!\d)' % re.escape(vers), szoveg)),
                                       ('Strong', strong in strongok[vers])) if jo]
                print('\t'.join((r['azon'], r['nyelv'], strong, vers, '+'.join(hol) or 'EGYIK SEM')))
                if not hol:
                    bukik.append((r['azon'], strong, 'kiesesjel', vers))
    print(dict(db))
    for b in bukik:
        print('NYITVA MARAD:', *b)
    print('bukó sor: %d' % len(bukik))
    return 1 if bukik else 0


if __name__ == '__main__':
    sys.exit(main())
