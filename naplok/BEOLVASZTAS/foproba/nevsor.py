#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""nevsor.py — a bukó tesztek névsora egy fán, és két névsor összevetése (F241-KI23.26; D115 6. pont: egyszeri futás).

    python …/foproba/nevsor.py mer --gyoker FA --ki NEVSOR.tsv [--csak MINTA] [--szalak 3]
    python …/foproba/nevsor.py osszevet INDULO.tsv VEGALLAPOT.tsv --ki KULONBSEG.tsv

`mer`: a fa minden `eszkozok/**/teszt_*.py` és `naplok/BEOLVASZTAS/**/teszt_*.py` fájlja külön folyamatban, a fa saját kódjával; a
bukás jele a `zarolista.py` mérőjéé (teszteset neve és az utolsó hibasora). A lapgen-tesztek egymás után futnak (3–4 GB). Kész
sorokat nem futtat újra: megszakítás után ugyanaz a hívás folytatja. Nehéz futás: csak a gépsoron át, `--kizarolagos` jeggyel.
`osszevet`: új bukás az, ami az indulón nem bukott (fájl + teszteset; a hibasor eltérése külön oszlop). Kód 1, ha van új bukás, ha egy
fájl az egyik névsorból hiányzik, vagy ha egy bukás nem azonosítható név szerint."""
import argparse
import concurrent.futures
import fnmatch
import importlib.util
import os
import re
import subprocess
import sys
import threading

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
FEJ = ['teszt', 'allapot', 'eset', 'hibasor']


def tsv(ut):
    with open(ut, encoding='utf-8') as f:
        s = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]]


def eset(jel):
    """(a teszteset neve, a hibasor) egy hibajelből; a nem unittest alakú jelnél a teljes jel a név."""
    m = re.match(r'(?:FAIL|ERROR): (\S+ \([^)]*\)(?: \([^)]*\))*)(?:: (.*))?$', jel)
    return (m[1], m[2] or '') if m else (jel, '')


def mer(a):
    gy = os.path.abspath(a.gyoker)
    spec = importlib.util.spec_from_file_location('zarolista', os.path.join(gy, 'eszkozok', 'zarolista.py'))
    Z = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(Z)
    fej = subprocess.run(['git', '-C', gy, 'rev-parse', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    elo = '# F241: a bukó tesztek névsora | scope=%s | forras=nevsor.py mer (zarolista.teszt_futas) | fej=%s' % (a.csak or 'minden teszt_*.py', fej)
    kesz = set()
    if os.path.exists(a.ki):
        with open(a.ki, encoding='utf-8') as f:
            if f.readline().rstrip('\n') != elo:
                sys.exit('HIBA: a kimenet más fejhez vagy hatókörhöz tartozik: ' + a.ki)
        kesz = {r['teszt'] for r in tsv(a.ki)}
    else:
        with open(a.ki, 'w', encoding='utf-8', newline='\n') as f:
            f.write(elo + '\n' + '\t'.join(FEJ) + '\n')
    tesztek = [t for t in Z.minden_teszt(gy) if t not in kesz and (not a.csak or fnmatch.fnmatch(t, a.csak))]
    zar = threading.Lock()

    def egy(t):
        allapot, megj, jelek = Z.teszt_futas(gy, t)
        sorok = [(t, allapot) + eset(j) for j in jelek] or [(t, allapot, '-', megj)]
        with zar, open(a.ki, 'a', encoding='utf-8', newline='\n') as f:
            f.write(''.join('\t'.join(' '.join(x.split()) for x in s) + '\n' for s in sorok))
        print('%-8s %s %s' % (allapot, t, '(%d jel)' % len(jelek) if jelek else ''), flush=True)
    with concurrent.futures.ThreadPoolExecutor(a.szalak) as p:
        list(p.map(egy, tesztek))
    r = tsv(a.ki)
    print('tesztfájl: %d, bukó fájl: %d, bukó eset: %d' % (len({x['teszt'] for x in r}), len({x['teszt'] for x in r if x['allapot'] == 'BUKOTT'}),
                                                           sum(x['allapot'] == 'BUKOTT' for x in r)))
    return 0


def osszevet(a):
    r, u = tsv(a.indulo), tsv(a.vegallapot)
    rf, uf = {x['teszt'] for x in r}, {x['teszt'] for x in u}
    regi = {(x['teszt'], x['eset']): x['hibasor'] for x in r if x['allapot'] == 'BUKOTT'}
    uj = {(x['teszt'], x['eset']): x['hibasor'] for x in u if x['allapot'] == 'BUKOTT'}
    ki = [('uj_bukas', t, e, uj[t, e], '') for t, e in sorted(set(uj) - set(regi))]
    ki += [('mas_hibasor', t, e, uj[t, e], regi[t, e]) for t, e in sorted(set(uj) & set(regi)) if uj[t, e] != regi[t, e]]
    ki += [('megszunt', t, e, '', regi[t, e]) for t, e in sorted(set(regi) - set(uj)) if t in uf]
    ki += [('eltunt_fajl', t, '-', '', '') for t in sorted(rf - uf)] + [('uj_fajl', t, '-', '', '') for t in sorted(uf - rf)]
    ki += [('nem_azonosithato', t, e, h, '') for (t, e), h in sorted(uj.items()) if e.startswith('nem bizonyított')]
    with open(a.ki, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# F241: az induló és a végállapot bukónévsorának különbsége | forras=nevsor.py osszevet %s %s\n' % (
            os.path.basename(a.indulo), os.path.basename(a.vegallapot)))
        f.write('fajta\tteszt\teset\thibasor_vegallapot\thibasor_indulo\n' + ''.join('\t'.join(x) + '\n' for x in ki))
    db = {f: sum(x[0] == f for x in ki) for f in ('uj_bukas', 'mas_hibasor', 'megszunt', 'eltunt_fajl', 'uj_fajl', 'nem_azonosithato')}
    print('induló: %d bukó eset; végállapot: %d; %s' % (len(regi), len(uj), ', '.join('%s: %d' % x for x in db.items())))
    return 1 if db['uj_bukas'] or db['eltunt_fajl'] or db['nem_azonosithato'] else 0


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    al = p.add_subparsers(dest='mod', required=True)
    m = al.add_parser('mer')
    m.add_argument('--gyoker', required=True)
    m.add_argument('--ki', required=True)
    m.add_argument('--csak', help='fájlnév-minta (próbához)')
    m.add_argument('--szalak', type=int, default=3)
    o = al.add_parser('osszevet')
    o.add_argument('indulo')
    o.add_argument('vegallapot')
    o.add_argument('--ki', required=True)
    a = p.parse_args()
    return mer(a) if a.mod == 'mer' else osszevet(a)


if __name__ == '__main__':
    sys.exit(main())
