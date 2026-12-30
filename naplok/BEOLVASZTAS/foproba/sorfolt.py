#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sorfolt.py — egy folt TSV-részének alkalmazása teljes sorok szerint, ha a környezete más lánc miatt már elmozdult (F241-KI23.26).

    python …/foproba/sorfolt.py FOLT FÁJL [FÁJL …] [--gyoker MAPPA] [--ir]

Ok: a B lista 708 sort kivesz az adat/szotar_hu_javitas.tsv-ből, ezért a C és a jel-lánc ugyanezt a táblát író foltja `git apply`-jal
nem megy fel, pedig a sorai érintetlenek. Szabály: a folt minden törölt sora bájtra, pontosan egyszer álljon a táblában; az új sor
a törölt sor helyére, tiszta hozzáadásnál a legközelebbi, a táblában pontosan egyszer álló környezeti sor után (vagy elé), a tábla végéhez fűzött sor a mai
tábla végére kerül.
Kétértelmű (a táblában többször álló) horgony, hiányzó vagy kettős törölt sor, már bent álló új sor, eltérő mezőszám vagy más fájltípus: megáll, és semmit nem ír. A folt
környezetének hiányát soronként kiírja."""
import argparse
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class Allj(Exception):
    pass


def tombok(folt, fajl):
    """[[(jel, sor)]]: a folt e fájlra szóló tömbjei; jel: ' ', '-', '+'."""
    ki, mienk = [], False
    s = folt.split('\n')
    i = 0
    while i < len(s):
        x = s[i]
        if x.startswith('--- ') and i + 1 < len(s) and s[i + 1].startswith('+++ '):
            uj = re.sub(r'^b/', '', s[i + 1][4:].split('\t')[0].rstrip('\r'))
            mienk = uj == fajl
            i += 2
            continue
        m = re.match(r'@@ -\d+(?:,(\d+))? \+\d+(?:,(\d+))? @@', x)
        if m:
            r, u, tomb = int(m[1] or 1), int(m[2] or 1), []
            while r or u:
                i += 1
                jel, sor = (s[i][0], s[i][1:]) if s[i] else (' ', '')
                if jel == '\\':
                    continue
                r -= jel in ' -'
                u -= jel in ' +'
                tomb.append((jel, sor))
            if mienk:
                ki.append(tomb)
        i += 1
    return ki


def alkalmaz(tabla, tomblista, nev):
    """-> (az új sorlista, [megjegyzés])."""
    hely = {}
    for i, x in enumerate(tabla):
        hely.setdefault(x, []).append(i)
    szel = max((len(x.split('\t')) for x in tabla if x and not x.startswith('#')), default=0)
    torolt, utana, megj, uj_db = set(), {}, [], 0
    for tomb in tomblista:
        for _j, x in tomb:
            if _j == '-' and len(hely.get(x, ())) != 1:
                raise Allj('%s: a törölt sor %d-szer áll: %s' % (nev, len(hely.get(x, ())), x[:120]))
            if _j == '+' and x in hely and not any(j == '-' and y == x for j, y in tomb):
                raise Allj('%s: az új sor már a táblában áll: %s' % (nev, x[:120]))
            if _j == '+' and not x.startswith('#') and len(x.split('\t')) != szel:
                raise Allj('%s: eltérő mezőszám: %s' % (nev, x[:120]))
        biztos = [hely[x][0] if j != '+' and len(hely.get(x, ())) == 1 and x else None for j, x in tomb]
        tobbszor = [j == ' ' and bool(x) and len(hely.get(x, ())) > 1 for j, x in tomb]
        megj += ['%s: a folt környezeti sora nincs a táblában: %s' % (nev, x[:80]) for (j, x), h in zip(tomb, biztos)
                 if j == ' ' and x and h is None and not hely.get(x)]
        # a tábla végéhez fűzött sorok (a tömb végén állnak, előttük környezet): a MAI tábla végére, nem a régi utolsó sor után
        veg = len(tomb)
        while veg and tomb[veg - 1][0] == '+':
            veg -= 1
        vegere = 0 < veg < len(tomb) and tomb[veg - 1][0] == ' ' and not any(j == '-' for j, _x in tomb)
        utolso = max(i for i, x in enumerate(tabla) if x)
        for k, (j, x) in enumerate(tomb):
            if j == '-':
                torolt.add(biztos[k])
            elif vegere and k >= veg:
                utana.setdefault(utolso, []).append(x)
                uj_db += 1
            elif j == '+':
                elotte = [h for h in biztos[:k] if h is not None]
                utan = [h for h in biztos[k + 1:] if h is not None]
                # a legközelebbi, a táblában meglévő környezeti sor nem lehet kétértelmű: távolabbi horgonyra nem lép tovább
                kozel = [i for i in reversed(range(k)) if biztos[i] is not None or tobbszor[i]] or \
                    [i for i in range(k + 1, len(tomb)) if biztos[i] is not None or tobbszor[i]]
                if kozel and tobbszor[kozel[0]]:
                    raise Allj('%s: az új sor horgonya a táblában %d-szer áll: %s' % (nev, len(hely[tomb[kozel[0]][1]]), tomb[kozel[0]][1][:80]))
                if not elotte and not utan:
                    raise Allj('%s: az új sornak nincs horgonya: %s' % (nev, x[:120]))
                utana.setdefault(elotte[-1] if elotte else utan[0] - 1, []).append(x)
                uj_db += 1
    ki = list(utana.get(-1, []))
    for i, x in enumerate(tabla):
        if i not in torolt:
            ki.append(x)
        ki += utana.get(i, [])
    if len(ki) != len(tabla) - len(torolt) + uj_db:
        raise Allj('%s: a sorok száma nem zárul' % nev)
    return ki, megj, len(torolt), uj_db


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('folt')
    p.add_argument('fajlok', nargs='+')
    p.add_argument('--gyoker', default='.')
    p.add_argument('--ir', action='store_true')
    a = p.parse_args()
    with open(a.folt, encoding='utf-8', newline='') as f:
        folt = f.read()
    kesz = {}
    try:
        for x in a.fajlok:
            t = tombok(folt, x)
            ut = os.path.join(a.gyoker, *x.split('/'))
            if not t:
                raise Allj('a foltnak nincs része erre: ' + x)
            if not x.endswith('.tsv'):
                raise Allj('csak TSV: ' + x)
            regi = []
            if os.path.exists(ut):
                with open(ut, encoding='utf-8', newline='') as f:
                    regi = f.read().split('\n')
            elif any(j != '+' for tomb in t for j, _x in tomb):
                raise Allj('nincs ilyen tábla: ' + x)
            if not regi:
                kesz[ut] = '\n'.join(y for tomb in t for _j, y in tomb) + '\n'
                print('%s: új fájl, %d sor' % (x, len(t[0])))
                continue
            uj, megj, torolt, hozza = alkalmaz(regi, t, x)
            kesz[ut] = '\n'.join(uj)
            for m in megj:
                print('  ' + m)
            print('%s: törölt sor %d, új sor %d' % (x, torolt, hozza))
    except Allj as e:
        print('ÁLLJ: %s' % e)
        return 1
    if a.ir:
        for ut, s in kesz.items():
            with open(ut, 'w', encoding='utf-8', newline='') as f:
                f.write(s)
        print('beírva: %d fájl' % len(kesz))
    return 0


if __name__ == '__main__':
    sys.exit(main())
