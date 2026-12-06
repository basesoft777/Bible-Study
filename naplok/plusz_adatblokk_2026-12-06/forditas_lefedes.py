"""Plusz-adatblokk felmérés (2026-12-06): a magyar fordítás lefedése szótáranként és nyelvenként (adat/forditasok.tsv).

Csak olvas; `split('\t')`. Kimenet: szótár × H/G → fordított Strong-szám, entry-szám, sor, mezők.
"""
import sys
import os
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def be(rel):
    sorok = [s for s in open(os.path.join(GY, rel), encoding='utf-8').read().split('\n') if s and not s.startswith('#')]
    fej = sorok[0].split('\t')
    return fej, [dict(zip(fej, s.split('\t'))) for s in sorok[1:]]


fej, F = be('adat/forditasok.tsv')
strong = defaultdict(set)
entry = defaultdict(set)
sor = defaultdict(int)
mezok = defaultdict(lambda: defaultdict(int))
allapot = defaultdict(lambda: defaultdict(int))
for r in F:
    if not r.get('forditas_hu'):
        continue
    k = (r['szotar'], (r['strong'] or '?')[:1])
    strong[k].add(r['strong'])
    entry[k].add(r['entry_id'])
    sor[k] += 1
    mezok[k][r['mezo']] += 1
    allapot[k][r['allapot']] += 1
print('szotar\tnyelv\tstrong\tentry\tsor\tmezok\tallapot')
for k in sorted(sor):
    print('%s\t%s\t%d\t%d\t%d\t%s\t%s' % (k[0], k[1], len(strong[k]), len(entry[k]), sor[k],
          dict(mezok[k]), dict(allapot[k])))
print('proveniencia: scope=forditasok szótáranként | forras=adat/forditasok.tsv | ts=2026-12-06')
