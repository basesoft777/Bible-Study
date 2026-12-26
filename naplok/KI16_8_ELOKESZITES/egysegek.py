# -*- coding: utf-8 -*-
"""egysegek.py -- a két cikk prózájának mondatai (egy mondat egy sor), a `proza_allitas.py` mondatbontójával.

Forrás: a motívumfájl rései és az 1. szakasz két kézi bekezdése, továbbá az `adat/elofordulasok.tsv` `kapcsolodas` mezője.
Az azonosító a sorrend: H/I + M (motívumfájl) vagy K (kapcsolodas) + sorszám; új mondat után a számozás elcsúszik, ezért
az ítélet a mondat szövegéhez kötött.
"""
import os
import re
import sys

GY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(GY, 'eszkozok'))
import proza_allitas as P  # noqa: E402

MAPPA = os.path.join(GY, 'motivumok')
MOTIVUMOK = (('H', 'HAMART-001'), ('I', 'ISTENTISZT-001'))


def motivum_mondatok(mid):
    """[(sorszám a fájlban, szakasz, mondat)]"""
    ut = os.path.join(MAPPA, mid + '.md')
    ki, res, kezi = [], None, False
    for i, sor in enumerate(open(ut, encoding='utf-8').read().split('\n'), 1):
        s = sor.strip()
        m = re.match(r'<!--\s*RÉS-KEZDET:\s*(\w+)', s)
        if m:
            res = m[1]
            continue
        if s.startswith('<!-- RÉS-VÉGE'):
            res = None
            continue
        if s.startswith('## '):
            kezi = s.startswith('## 1.')
        if not s or s[0] in '#|' or s.startswith(('<!--', '*Proveniencia', '【')) or not (res or kezi):
            continue
        for mo in P.mondatok(s):
            ki.append((i, res or '1. szakasz (nem kerül a lapra)', mo))
    return ki


def kapcsolodas_mondatok(mid):
    """[(igehely, mondat)]"""
    with open(os.path.join(GY, 'adat', 'elofordulasok.tsv'), encoding='utf-8-sig') as f:
        r = [x.rstrip('\r\n').split('\t') for x in f if x.strip() and not x.startswith('#')]
    a, b, c = (r[0].index(x) for x in ('id', 'igehely', 'kapcsolodas'))
    return [(x[b], mo) for x in r[1:] if x[a] == mid for mo in P.mondatok(x[c])]


def mind():
    """[(azonosító, motívum, hely, sor vagy igehely, mondat)]"""
    ki = []
    for betu, mid in MOTIVUMOK:
        ki += [('%sM%03d' % (betu, n), mid, res, str(i), mo) for n, (i, res, mo) in enumerate(motivum_mondatok(mid), 1)]
        ki += [('%sK%03d' % (betu, n), mid, 'kapcsolodas', h, mo) for n, (h, mo) in enumerate(kapcsolodas_mondatok(mid), 1)]
    return ki


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for x in mind():
        print('\t'.join(x))
