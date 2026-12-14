#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""b47_szamlalo.py -- a B47 bemeneti hibák számlálója (F241): hány motívum bukik el a kézi rések beolvasásán.

Motívumonként az öt kézi rést (kivonat, miert_fontos, ertelmezes, alkalmazas, modszertan) a
`motivum_be.kezi_res` olvassa, és az `eleje.szamit_kivonat` is lefut. Motívumonként legfeljebb egy bukás számít:
az első `BemenetHiba`, amelynek szövege „B47”-tel kezdődik (más kivétel továbbdobódik). Lapot nem generál.

Alapértelmezésben az `adat/lap_kuszob.tsv` `elerte_kuszobot=igen` motívumait méri; `--mind`: a tábla összes motívumát.

Kimenet: bukott motívumonként `<ID><TAB><üzenet első 160 karaktere>`, majd egy proveniencia-sor, és UTOLSÓ
sorként a bukott motívumok száma (egész szám; az utolsó kiírt egész a mért érték).

Futtatás (a repó gyökeréből):
    python eszkozok/b47_szamlalo.py [--mind]
"""
import argparse
import datetime
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.abspath(os.path.join(ESZKOZOK, '..'))
if ESZKOZOK not in sys.path:
    sys.path.insert(0, ESZKOZOK)

from lapgen import bemenet                                     # noqa: E402
from lapgen.bemenet import motivum as motivum_be               # noqa: E402
from lapgen.bemenet import BemenetHiba                         # noqa: E402
from lapgen.szamitas import eleje                              # noqa: E402
from lapgen.szamitas import resek                              # noqa: E402
from lapgen.szoveg import MotivumId                            # noqa: E402

RESEK = (eleje.RES_KIVONAT, resek.RES_MIERT_FONTOS, resek.RES_ERTELMEZES, 'alkalmazas', resek.RES_MODSZERTAN)


class _Korny:
    def __init__(self, b, motivum):
        self.b, self.motivum = b, motivum


def kuszob_motivumok(gyoker, mind=False):
    """Az `adat/lap_kuszob.tsv` motívum-azonosítói (alapértelmezésben csak az `elerte_kuszobot=igen`)."""
    ki = []
    with open(os.path.join(gyoker, 'adat', 'lap_kuszob.tsv'), encoding='utf-8') as f:
        fejlec = None
        for sor in f:
            sor = sor.rstrip('\r\n')
            if not sor or sor.startswith('#'):
                continue
            mezok = sor.split('\t')
            if fejlec is None:
                fejlec = mezok
                continue
            if mind or mezok[fejlec.index('elerte_kuszobot')] == 'igen':
                ki.append(mezok[0])
    return ki


def bukasok(gyoker, mind=False):
    """[(motívum-azonosító, üzenet)] az első B47 BemenetHiba szerint, motívumonként legfeljebb egy."""
    b = bemenet.Bemenet(gyoker)
    ki = []
    for azonosito in kuszob_motivumok(gyoker, mind):
        motivum = MotivumId(azonosito)
        try:
            for res in RESEK:
                motivum_be.kezi_res(b, motivum, res)
            eleje.szamit_kivonat(_Korny(b, motivum))
        except BemenetHiba as e:
            if not str(e).startswith('B47'):
                raise
            ki.append((azonosito, str(e).replace('\n', ' ')))
    return ki


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--mind', action='store_true', help='a tábla összes motívuma (nem csak a küszöböt elérők)')
    args = ap.parse_args(argv)
    ki = bukasok(GYOKER, args.mind)
    for azonosito, uzenet in ki:
        print('%s\t%s' % (azonosito, uzenet[:160]))
    print('scope=%s | forras=eszkozok/b47_szamlalo.py | ts=%s'
          % ('adat/lap_kuszob.tsv ' + ('minden motívum' if args.mind else 'elerte_kuszobot=igen'),
             datetime.date.today().isoformat()))
    print(len(ki))
    return 0


if __name__ == '__main__':
    sys.exit(main())
