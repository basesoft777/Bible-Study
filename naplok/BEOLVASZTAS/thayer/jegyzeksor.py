#!/usr/bin/env python
"""241 KI23.4: a `thayer` lánc jegyzéksora az `eszkozok/beolvaszto/atemelt_naplok.tsv`-be, a beírás előtt.

  python naplok/BEOLVASZTAS/thayer/jegyzeksor.py --alap <commit> [--ir]

A sor két száma a leendő napló lenyomata. A napló első sora az alap commitját hordozza, ezért a lenyomat csak a valódi alapon
számolható ki: előre, foltban nem adható meg. `--ir` nélkül csak kiírja a sort. Feltétel: a folt/elotte/15 fent van.
"""
import argparse
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
GY = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(GY, 'eszkozok', 'beolvaszto'))
import atemelt as M  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--alap', required=True)
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    p = M.THAYER_PROFIL
    r = subprocess.run([sys.executable, os.path.join(GY, 'eszkozok', 'beolvaszto', 'beolvaszt.py'), 'lenyomat', p.naplo, '--csere',
                        'naplok/BEOLVASZTAS/thayer/irhato_csereterv.tsv', '--alap', a.alap], cwd=GY, capture_output=True, text=True, encoding='utf-8')
    m = re.search(r'bajt=(\d+) sha1=(\w+) tilto_bajt=(\d+) tilto_sha1=(\w+)', r.stdout)
    if r.returncode or not m:
        sys.exit('HIBA: a lenyomat nem készült el: ' + (r.stdout + r.stderr).strip()[-600:])
    sor = '\t'.join([p.lanc, p.naplo, m[1], m[2], p.dontes, p.tilto, m[3], m[4], '-', '-', '-'])
    print(sor)
    if a.ir:
        ut = os.path.join(GY, *M.JEGYZEK_UT.split('/'))
        with open(ut, 'rb') as f:
            b = f.read()
        if any(x.startswith(p.lanc.encode() + b'\t') for x in b.split(b'\n')):
            sys.exit('HIBA: a jegyzékben már áll `%s` sor' % p.lanc)
        with open(ut, 'wb') as f:
            f.write(b + (b'' if b.endswith(b'\n') else b'\n') + (sor + '\n').encode('utf-8'))
        print('írva: %s' % M.JEGYZEK_UT)
    return 0


if __name__ == '__main__':
    sys.exit(main())
