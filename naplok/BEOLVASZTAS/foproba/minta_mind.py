#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""minta_mind.py — több lánc vak mintája egyetlen méréssel (F241-KI23.26).

    python …/foproba/minta_mind.py --iro NÉV LÁNC [LÁNC …]

Ugyanaz, mint láncanként a `minoseg.py minta --lanc LÁNC --iro NÉV` (a minőségőr saját függvényeivel, ugyanazzal a maggal), de a
drága részt (a naplók visszajátszása a szórendpróbához; a jel-lánc után negyedóra) csak egyszer számolja. Meglévő mintafájlt vagy
változás nélküli láncot nem fogad el. A lépés olyan láncát, amelynek van változása, de a hívásból kimaradt, kiírja, és 1-es kódú."""
import argparse
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
GY = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(GY, 'eszkozok', 'minoseg'))
import minoseg as M  # noqa: E402


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--iro', required=True)
    p.add_argument('lancok', nargs='+')
    a = p.parse_args()
    letezik = [x for x in a.lancok if os.path.exists(M.minta_ut(GY, x))]
    if letezik:
        sys.exit('HIBA: már van minta: ' + ', '.join(letezik))
    ref = M.alap_ref(GY, None)
    nsorok = M.naplo_olvas(GY, [M.NAPLO_DIR], ref)
    _h, valtozasok, _k = M.bajt_ellenoriz(GY, ref, M.naplo_kulcsok(nsorok))
    elemek = M.valtozott_elemek(valtozasok, M.atszamozas(GY, valtozasok))
    lancok = M.lanc_elemek(elemek, nsorok)
    nincs, kimarad = [x for x in a.lancok if x not in lancok], sorted(set(lancok) - set(a.lancok))
    if nincs or kimarad:
        sys.exit('HIBA: változás nélküli lánc: %s; a hívásból kimaradt, változást hordozó lánc: %s' % (', '.join(nincs) or '-', ', '.join(kimarad) or '-'))
    csere, nem_dontheto, _sh = M.szorend_ellenoriz(valtozasok, M.macula_versparok(GY), M.atemelt_parok(GY, ref))
    for x in a.lancok:
        v = M.minta_valaszt(x, lancok[x], csere, nem_dontheto)
        ut = M.minta_keszit(GY, x, v, a.iro)
        print('vak minta: %s: %d sor a lánc %d megváltozott sorából -> %s' % (x, len(v), len(lancok[x]), os.path.relpath(ut, GY)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
