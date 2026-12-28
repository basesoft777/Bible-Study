#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""olvaso_bdb.py — a BDB olvasói összevetése név szerint ismert jelzésekkel (F241-KI23.26).

    python …/foproba/olvaso_bdb.py LÉPÉS --elotte FA

A mérő a `zarolista.py --bdb-olvaso` (minden BDB-szócikk, a két fa saját megjelenítőjével). A héber számozásra váltást, a
futamba fűzött szomszéd szót és a kihagyásjelet is romlásnak látja, ezért a jelzéseit szócikkenként az ismert, megítélt
névsorhoz méri: `olvaso_ismert.tsv` (`lepes`, `strong`, `itelet`). Kód 1, ha ismeretlen szócikk jelez, vagy a szócikk
megjelenítési hibát ad. Az ismert, de most nem jelző szócikk csak kiírás."""
import argparse
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.abspath(os.path.join(ITT, '..', '..', '..'))


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('lepes')
    p.add_argument('--elotte', required=True)
    a = p.parse_args()
    r = subprocess.run([sys.executable, '-B', 'eszkozok/zarolista.py', '--bdb-olvaso', '--elotte', a.elotte, '--utana', '.'], cwd=GY,
                       capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    ki = (r.stdout + r.stderr).decode('utf-8', 'replace')
    m, v = re.search(r'(?m)^romlott hely: (\d+)', ki), re.search(r'(?m)^vizsgált szócikk: (\d+).*megjelenítési hiba: (\d+)', ki)
    if not m or not v or not int(v[1]):
        print(ki[-3000:])
        print('NEM MÉRHETŐ')
        return 2
    with open(os.path.join(ITT, 'olvaso_ismert.tsv'), encoding='utf-8') as f:
        s = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    ismert = {x[1] for x in s[1:] if x[0] == a.lepes}
    jelez = re.findall(r'(?m)^romlott: (\w+): (.*)$', ki)
    uj = [x for x in jelez if x[0] not in ismert]
    print('\n'.join('ÚJ JELZÉS: %s: %s' % x for x in uj))
    print('\n'.join(x for x in ki.split('\n') if x.startswith('megjelenítési hiba: ')))
    print('ismert, de most nem jelez: %s' % (', '.join(sorted(ismert - {x[0] for x in jelez})) or '-'))
    print('vizsgált szócikk: %s; jelzés: %s, ebből ismert: %d, új: %d; megjelenítési hiba: %s' % (
        v[1], m[1], len(jelez) - len(uj), len(uj), v[2]))
    return 1 if uj or int(v[2]) else 0


if __name__ == '__main__':
    sys.exit(main())
