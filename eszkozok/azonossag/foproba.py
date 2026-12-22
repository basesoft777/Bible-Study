#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A lánc-mód főpróbája valódi adaton, ideiglenes másolaton (a repót nem írja).

A `c666ad894` kivonatának másolatába beírja egy javítótábla sorait, a sorokat kiveszi a táblából, naplót készít a
KI23.1 formájában, és a négy számot a valódi megjelenítőkkel méri. A minőségőr itt „rendben”-re van állítva.

    python eszkozok/azonossag/foproba.py sece              mind a 107 SECE-javítás (várt: kód 0)
    python eszkozok/azonossag/foproba.py sece --kihagy 40  a 40. sor nincs beírva (várt: kód 1, a hely megnevezve)
    python eszkozok/azonossag/foproba.py thayer [--strong G0012,G2671]   a Thayer javítósorai
"""
import argparse
import os
import re
import shutil
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import allapot  # noqa: E402
import naplo  # noqa: E402
import teszt_azonossag as T  # noqa: E402

FORDITASOK = 'adat/forditasok.tsv'
SECE_JAVITAS = 'adat/sece_javitas.tsv'
HU_JAVITAS = 'adat/szotar_hu_javitas.tsv'


class Masolat:
    def __init__(self, gyoker, lanc, kihagy):
        self.gy, self.lanc, self.kihagy, self.naplosorok = gyoker, lanc, kihagy, []

    def olvas(self, rel):
        with open(os.path.join(self.gy, rel), encoding='utf-8', newline='') as f:
            return f.read().split('\n')

    def ir(self, rel, sorok):
        with open(os.path.join(self.gy, rel), 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(sorok))

    def tabla(self, rel):
        sorok = [x.rstrip('\r').split('\t') for x in self.olvas(rel) if x.strip() and not x.startswith('#')]
        return [dict(zip(sorok[0], r)) for r in sorok[1:]]

    def csere(self, rel, kulcs, mezo, cella, p, regi, uj):
        """Naplósor, és a cella új szövege (a kihagyott sornál a régi)."""
        n = len(self.naplosorok) + 1
        self.naplosorok.append(['x-%05d' % n, self.lanc, 'csere', rel, kulcs, mezo, str(p), regi, uj, 'ok', '', 'főpróba',
                                'manual', ''])
        return cella if n == self.kihagy else cella[:p] + uj + cella[p + len(regi):]


def sece(m):
    tablak = {}
    for r in m.tabla(SECE_JAVITAS):
        rel = 'konkordancia/SECE_%s_teljes.tsv' % r['strong'][0]
        sorok = tablak.setdefault(rel, m.olvas(rel))
        i = next(i for i, x in enumerate(sorok) if x.startswith(r['strong'] + '\t'))
        mezok = sorok[i].split('\t')
        k = re.search(r'(?:Hebrew|Greek):', mezok[2]).end()
        t = re.search(r'(?<=[ ,])%s(?=\s*,|\s+Derivation)' % re.escape(r['forras_alak']), mezok[2][k:])
        mezok[2] = m.csere(rel, 'Strong_padded=' + r['strong'], 'Teljes_szocikk', mezok[2], k + t.start(),
                           r['forras_alak'], r['javitott_alak'])
        sorok[i] = '\t'.join(mezok)
    for rel, sorok in tablak.items():
        m.ir(rel, sorok)
    m.ir(SECE_JAVITAS, [x for x in m.olvas(SECE_JAVITAS) if x.startswith(('#', 'strong\t'))] + [''])


def thayer(m, strongok):
    sorok = m.olvas(FORDITASOK)
    fej = next(x for x in sorok if not x.startswith('#')).rstrip('\r').split('\t')
    c = fej.index('forditas_hu')
    index = {}
    for i, x in enumerate(sorok):
        mezok = x.split('\t')
        if mezok[0] == 'Thayer':
            index.setdefault((mezok[1], mezok[3]), i)
    kesz = set()
    for r in m.tabla(HU_JAVITAS):
        if r['szotar'] != 'Thayer' or (strongok and r['strong'] not in strongok):
            continue
        i = index[(r['strong'], r['kulcs'])]
        mezok = sorok[i].rstrip('\r').split('\t')
        p = mezok[c].find(r['hibas_alak'])
        if p < 0:
            print('a hibás alak már nem áll a cellában, kimarad: %s %s' % (r['strong'], r['kulcs']))
            continue
        kulcs = 'szotar=Thayer|strong=%s|jelentes_szam=%s|mezo=forditas_hu' % (r['strong'], r['kulcs'])
        mezok[c] = m.csere(FORDITASOK, kulcs, 'forditas_hu', mezok[c], p, r['hibas_alak'], r['javitott_alak'])
        sorok[i] = '\t'.join(mezok)
        kesz.add((r['strong'], r['kulcs'], r['hibas_alak']))
    m.ir(FORDITASOK, sorok)
    m.ir(HU_JAVITAS, [x for x in m.olvas(HU_JAVITAS) if tuple(x.split('\t')[1:4]) not in kesz])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('lanc', choices=('sece', 'thayer'))
    p.add_argument('--kihagy', type=int, default=0, metavar='N')
    p.add_argument('--strong', default='', metavar='LISTA')
    a = p.parse_args()
    sha = allapot.teljes_sha(T.ALAP_ALLAPOT)
    with tempfile.TemporaryDirectory(prefix='azonossag_foproba_') as d:
        gyoker = os.path.join(d, 'fa')
        shutil.copytree(allapot.gyoker(sha), gyoker)
        m = Masolat(gyoker, a.lanc, a.kihagy)
        if a.lanc == 'sece':
            sece(m)
        else:
            thayer(m, set(filter(None, a.strong.split(','))))
        ut = os.path.join(d, 'naplo.tsv')
        with open(ut, 'w', encoding='utf-8', newline='') as f:
            f.write('%s | lanc=%s | alap=%s\n%s\n' % (naplo.NAPLO_CIM, a.lanc, sha, '\t'.join(naplo.NAPLO_OSZLOPOK)))
            f.write(''.join('\t'.join(s) + '\n' for s in m.naplosorok))
        print('%s: %d csere, kihagyva: %s' % (a.lanc, len(m.naplosorok), a.kihagy or '-'))
        olvaso = naplo.git_olvaso(allapot.REPO, sha)
        kod = T.negy_szam(a.lanc, None, gyoker, None, lambda _l: (True, 'minőségőr: a főpróbában nem fut'),
                          lambda _s: olvaso, [ut])
        print('kód: %d' % kod)
    return kod


if __name__ == '__main__':
    sys.exit(main())
