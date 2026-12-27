#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""olvaso_bdb.py — a BDB olvasói összevetése jelzésenként ismert, megítélt tételekkel (F241-KI23.26).

    python …/foproba/olvaso_bdb.py LÉPÉS --elotte FA

A mérő a `zarolista.py --bdb-olvaso` (minden BDB-szócikk, a két fa saját megjelenítőjével). A héber számozásra váltást, a
futamba fűzött szomszéd szót és a kihagyásjelet is romlásnak látja, ezért minden jelzését az `olvaso_ismert.tsv` egy megítélt
sorához méri, öt mezőn: `lepes`, `strong`, `nyelv`, `jelzes`, `ujjlenyomat`. Az ujjlenyomatban a régi és az új bekezdés is
benne van: egy ismert szó más vagy nagyobb vesztesége új jelzés. Egy listasor egy jelzést fed. Kód 1, ha új jelzés vagy
megjelenítési hiba van. Az ismert, de most nem jelző sor csak kiírás."""
import argparse
import collections
import json
import os
import re
import subprocess
import sys
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.abspath(os.path.join(ITT, '..', '..', '..'))
ISMERT = os.path.join(ITT, 'olvaso_ismert.tsv')
FEJ = ['lepes', 'strong', 'nyelv', 'jelzes', 'itelet', 'indok', 'ujjlenyomat']
KULCS = ('strong', 'nyelv', 'jelzes', 'ujjlenyomat')
ITELET = ('VÁRT', 'ESZKÖZHIBA')         # HIBA nem lehet ismert: addig áll a kapu, amíg javítva nincs


def lista(ut=ISMERT):
    with open(ut, encoding='utf-8') as f:
        s = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    if not s or s[0] != FEJ:
        raise SystemExit('NEM MÉRHETŐ: %s: hibás fejléc' % ut)
    for x in s[1:]:
        if len(x) != len(FEJ) or not all(x) or x[4] not in ITELET or not re.fullmatch(r'[0-9a-f]{16}', x[6]):
            raise SystemExit('NEM MÉRHETŐ: %s: hibás sor: %s' % (ut, ' | '.join(x)))
    return [dict(zip(FEJ, x)) for x in s[1:]]


def vet(jelzesek, sorok, lepes):
    """(az új jelzések, az ismert, de most nem jelző kulcsok): egy listasor egy jelzést fed."""
    maradt = collections.Counter(tuple(r[k] for k in KULCS) for r in sorok if r['lepes'] == lepes)
    uj = []
    for j in jelzesek:
        k = tuple(j[m] for m in KULCS)
        if maradt[k] > 0:
            maradt[k] -= 1
        else:
            uj.append(j)
    return uj, sorted(maradt.elements())


def kivonat(regi, uj, hossz=160):
    """Az első eltérés környezete: a régi és az új bekezdésből."""
    p = next((i for i, (a, b) in enumerate(zip(regi, uj)) if a != b), min(len(regi), len(uj)))
    return ['%s (%d betű): …%s' % (nev, len(t), t[max(0, p - 40):p + hossz].replace('\n', ' ')) for nev, t in (('régi', regi), ('új', uj))]


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('lepes')
    p.add_argument('--elotte', required=True)
    a = p.parse_args()
    sorok = lista()
    with tempfile.TemporaryDirectory() as d:
        cel = os.path.join(d, 'jelzesek.json')
        r = subprocess.run([sys.executable, '-B', 'eszkozok/zarolista.py', '--bdb-olvaso', '--elotte', a.elotte, '--utana', '.', '--jelzesek', cel],
                           cwd=GY, capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        ki = (r.stdout + r.stderr).decode('utf-8', 'replace')
        jelzesek = None
        if os.path.exists(cel):
            with open(cel, encoding='utf-8') as f:
                jelzesek = json.load(f)
    m, v = re.search(r'(?m)^romlott hely: (\d+)', ki), re.search(r'(?m)^vizsgált szócikk: (\d+).*megjelenítési hiba: (\d+)', ki)
    if jelzesek is None or not m or not v or not int(v[1]) or int(m[1]) != len({j['strong'] for j in jelzesek}):
        print(ki[-3000:])
        print('NEM MÉRHETŐ')
        return 2
    uj, nem_jelez = vet(jelzesek, sorok, a.lepes)
    for j in uj:
        print('ÚJ JELZÉS: %s: %s: %s: %s' % tuple(j[k] for k in KULCS))
        print('\n'.join('    ' + x for x in kivonat(j['regi'], j['uj'])))
    print('\n'.join(x for x in ki.split('\n') if x.startswith('megjelenítési hiba: ')))
    print('ismert, de most nem jelez: %s' % ('; '.join(': '.join(k) for k in nem_jelez) or '-'))
    print('vizsgált szócikk: %s; jelzés: %d (%s szócikk), ebből ismert: %d, új: %d; megjelenítési hiba: %s' % (
        v[1], len(jelzesek), m[1], len(jelzesek) - len(uj), len(uj), v[2]))
    return 1 if uj or int(v[2]) else 0


if __name__ == '__main__':
    sys.exit(main())
