#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
indulo_teher.py -- F243 (E pont): a mindig betöltött szabálytest mérete és a `CLAUDE.md` méretkapuja.

Minden session minden fordulója újraolvassa a mindig betöltött fájlokat; az itt mért bájt minden fordulóban megtérül
vagy elvész (F243_RENDSZER_KARCSU_BRIEF.md 1–2.). A szkript kiírja a sorok, a bájtok (LF-re normalizálva, a git
tárolta alakban) és a becsült tokenek számát (bájt / 3,2: magyar, ékezetes szöveg; becslés, nem tokenizálóval mért):

  - `CLAUDE.md` (a repóban; a CI is látja),
  - `IRANY.md` (a `CLAUDE.md` „Ezt olvasd” szerint minden session olvassa),
  - a memória-index (`MEMORY.md`), ha a memóriamappa helyben elérhető (`--memoria <út>` vagy a `PARDES_MEMORIA`
    környezeti változó); a CI nem látja.

`--kapu`: a `CLAUDE.md` `KAPU_BAJT` (12 600 bájt: a cél 12 000 + 5%) fölött HIBA (kilépési kód 1), és az üzenet
megmondja a teendőt. A memória plafonja (`MEMORIA_BAJT`, `MEMORIA_SOR`) csak figyelmeztetés: a repón kívül van.

CLI:
    python eszkozok/indulo_teher.py [--memoria <MEMORY.md útja>] [--kapu]
"""

import argparse
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAPU_BAJT = 12600
CEL_BAJT = 12000
MEMORIA_BAJT = 4000
MEMORIA_SOR = 30
BAJT_PER_TOKEN = 3.2
KAPU_UZENET = ('a `CLAUDE.md` %d bájt, a kapu %d (a cél %d + 5%%): a részlet a szabályhelyére kerül '
               '(`CSAPDAK.md` „Hol áll egy szabály”), a `CLAUDE.md`-ben csak a mag és a hivatkozás marad; új szabály '
               'egy régi kivételével vagy hivatkozássá rövidítésével (DT944/DT952)')


def meret(ut):
    """(sor, bájt) LF-re normalizálva; None, ha a fájl nincs meg."""
    if not ut or not os.path.isfile(ut):
        return None
    with open(ut, 'rb') as f:
        adat = f.read().replace(b'\r\n', b'\n')
    sorok = adat.count(b'\n') + (0 if adat.endswith(b'\n') or not adat else 1)
    return sorok, len(adat)


def token(bajt):
    return int(round(bajt / BAJT_PER_TOKEN))


def meres(gyoker=None, memoria=None):
    """[(név, sor, bájt)] a mért fájlokra (a hiányzó kimarad)."""
    gyoker = gyoker or ROOT
    ki = []
    for nev, ut in (('CLAUDE.md', os.path.join(gyoker, 'CLAUDE.md')),
                    ('IRANY.md', os.path.join(gyoker, 'IRANY.md')),
                    ('MEMORY.md', memoria)):
        m = meret(ut)
        if m is not None:
            ki.append((nev, m[0], m[1]))
    return ki


def kapu_hiba(gyoker=None):
    """None, ha a `CLAUDE.md` a kapu alatt van; különben az üzenet."""
    m = meret(os.path.join(gyoker or ROOT, 'CLAUDE.md'))
    if m is None:
        return 'a `CLAUDE.md` nincs meg'
    return KAPU_UZENET % (m[1], KAPU_BAJT, CEL_BAJT) if m[1] > KAPU_BAJT else None


def main(argv=None):
    p = argparse.ArgumentParser(description='F243: a mindig betöltött szabálytest mérete és a CLAUDE.md méretkapuja')
    p.add_argument('--memoria', default=os.environ.get('PARDES_MEMORIA'), help='a memória-index (MEMORY.md) útja')
    p.add_argument('--kapu', action='store_true', help='HIBA, ha a CLAUDE.md a kapu fölött van')
    a = p.parse_args(argv)
    sorok = meres(memoria=a.memoria)
    ossz = 0
    for nev, s, b in sorok:
        ossz += b
        print('%-10s %5d sor  %7d bájt  ~%6d token' % (nev, s, b, token(b)))
        if nev == 'MEMORY.md' and (b > MEMORIA_BAJT or s > MEMORIA_SOR):
            print('FIGYELEM  a memória-index %d sor / %d bájt (plafon: %d sor / %d bájt)' % (s, b, MEMORIA_SOR, MEMORIA_BAJT))
    print('%-10s %5s      %7d bájt  ~%6d token' % ('együtt', '', ossz, token(ossz)))
    if a.kapu:
        h = kapu_hiba()
        if h:
            print('HIBA     %s' % h)
            return 1
        print('RENDBEN  a CLAUDE.md a kapu (%d bájt) alatt' % KAPU_BAJT)
    return 0


if __name__ == '__main__':
    sys.exit(main())
