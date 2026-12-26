#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""negy.py — egy lánc négy száma a beírt fán, a minőségőr nélkül (azt a főpróba lépésenként egyszer futtatja; F241-KI23.26).

    python naplok/BEOLVASZTAS/foproba/negy.py LÁNC

A mérő az `eszkozok/zarolista.py` `negy_belso` útja: a sorművelet-láncokat (lxx, lxx_hid, karoli_kh) a `sormero` méri.
Utolsó sora: „NÉGY SZÁM <lánc>: OK | SÉRÜL; <a számok>”. Kilépési kód: 0 OK, 1 SÉRÜL (a sorok fent)."""
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
GY = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(GY, 'eszkozok', 'azonossag'))
import teszt_azonossag as T  # noqa: E402


def main():
    if len(sys.argv) != 2:
        sys.exit('használat: negy.py LÁNC')
    lanc = sys.argv[1]
    sm = getattr(T, 'sormero', None)
    if sm and sm.illik(GY, lanc):
        jo, sorok = sm.negy_szam(GY, lanc)
    else:
        jo, sorok = T.naplo.negy_szam(GY, lanc, lambda f: T.mero(GY, f), None, None, T.alap_mero)
    print('\n'.join(sorok))
    szamok = [' '.join(s.split()) for s in sorok if re.search(r'\d+/\d+', s)][:5]
    print('NÉGY SZÁM %s: %s; %s' % (lanc, 'OK' if jo else 'SÉRÜL', '; '.join(szamok)))
    return 0 if jo else 1


if __name__ == '__main__':
    sys.exit(main())
