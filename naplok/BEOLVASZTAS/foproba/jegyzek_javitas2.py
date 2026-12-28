#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A lánc utáni (JAVÍTÁS 2) beolvasztások sha256-jegyzéke: jegyzek/javitas2.tsv (F241-KI23.26, DT-F241dni).

    python naplok/BEOLVASZTAS/foproba/jegyzek_javitas2.py [--fej F] [--ts ÉÉÉÉ-HH-NN]    írás
    python naplok/BEOLVASZTAS/foproba/jegyzek_javitas2.py --ellenoriz                     újraszámolás, írás nélkül

A sorok a `git diff ALAP <fej>` fájljai (kézzel sor nem kerül bele), a sha256 a <fej> blobjából, nem a munkafából. A `foproba/` alatti
fájlok kimaradnak. TSV: split('\\t'), '\\t'.join."""
import argparse
import hashlib
import os
import re
import subprocess
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

GY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
REL = 'naplok/BEOLVASZTAS/foproba'
CEL = REL + '/jegyzek/javitas2.tsv'
ALAP = '74c0bef757a10aceb5ee9aa5b32e394a679daca4'
FEJLEC = re.compile(r'^#.*\bscope=[0-9a-f]+\.\.([0-9a-f]+) .*\bts=(\S+)')


class Allj(Exception):
    pass


def git(gy, *argv, hiba=True):
    r = subprocess.run(['git', '-C', gy] + list(argv), capture_output=True)
    if r.returncode and hiba:
        raise Allj('git %s: %s' % (' '.join(argv)[:200], r.stderr.decode('utf-8', 'replace').strip()[:1500]))
    return r.stdout if not r.returncode else None


def jegyzek(gy, fej, ts, alap=ALAP):
    """A jegyzék teljes szövege; megáll, ha a <fej> nem az <alap> leszármazottja."""
    fej = git(gy, 'rev-parse', '--verify', fej + '^{commit}').decode('ascii').strip()
    if git(gy, 'merge-base', '--is-ancestor', alap, fej, hiba=False) is None:
        raise Allj('a fej (%s) nem a(z) %s leszármazottja' % (fej[:12], alap[:12]))
    utak = git(gy, 'diff', '--name-only', '--no-renames', '-z', alap, fej).decode('utf-8').split('\0')
    fa = {}
    for x in git(gy, 'ls-tree', '-r', '-z', '--full-tree', fej).decode('utf-8').split('\0'):
        if x:
            adat, ut = x.split('\t', 1)
            fa[ut] = adat.split()[2]
    s = ['# F241-KI23.26, DT-F241dni: a lánc utáni beolvasztások fájljai | scope=%s..%s | forras=jegyzek_javitas2.py | ts=%s'
         % (alap[:12], fej[:12], ts), 'sha256\tut']
    for ut in sorted(x for x in utak if x and not x.startswith(REL + '/')):
        h = hashlib.sha256(git(gy, 'cat-file', 'blob', fa[ut])).hexdigest() if ut in fa else 'törölve'
        s.append('\t'.join((h, ut)))
    return '\n'.join(s) + '\n'


def main(argv=None, gy=GY, alap=ALAP):
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--fej', default='HEAD')
    p.add_argument('--ts', default=time.strftime('%Y-%m-%d'))
    p.add_argument('--ellenoriz', action='store_true', help='a meglévő jegyzék újraszámolása a fejlécében álló fejjel; nem ír')
    a = p.parse_args(argv)
    cel = os.path.join(gy, CEL)
    try:
        if a.ellenoriz:
            if not os.path.exists(cel):
                raise Allj('nincs jegyzék: ' + CEL)
            with open(cel, 'rb') as f:
                van = f.read().decode('utf-8')
            m = FEJLEC.match(van.split('\n')[0])
            if not m:
                raise Allj('a jegyzék fejlécéből a fej vagy a ts nem olvasható ki')
            uj = jegyzek(gy, m.group(1), m.group(2), alap)
            if uj != van:
                elter = sorted(set(uj.split('\n')) ^ set(van.split('\n')))
                raise Allj('a jegyzék eltér az újraszámolttól (%d sor):\n  %s' % (len(elter), '\n  '.join(elter[:10])))
            print('egyezik: %d fájl' % (len(van.split('\n')) - 3))
        else:
            uj = jegyzek(gy, a.fej, a.ts, alap)
            os.makedirs(os.path.dirname(cel), exist_ok=True)
            with open(cel, 'w', encoding='utf-8', newline='\n') as f:
                f.write(uj)
            print('megírva: %s, %d fájl' % (CEL, len(uj.split('\n')) - 3))
    except Allj as e:
        print('ÁLLJ: %s' % e)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
