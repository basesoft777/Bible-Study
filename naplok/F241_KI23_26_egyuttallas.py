"""F241-KI23.26 8. folt (HM110): a célzott együttállás-keresés a mai halmazon.

A minta változatlanul a naplok/F123_HAMART3_formula.py F1–F4 mintája; a halmaz a mai
naplok/F123_teljesseg_HAMART-001_blokkok.tsv halo=strong verseiből áll. Csak olvas.
Argumentum: a fa gyökere.
"""
import ast
import collections
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

R = sys.argv[1]


def tsv(rel):
    with open(os.path.join(R, rel), encoding='utf-8', newline='') as f:
        sorok = [l.rstrip('\r\n').split('\t') for l in f if l.strip() and not l.startswith('#')]
    return sorok[0], sorok[1:]


# a pusztító igék halmaza az eredeti szkriptből (nem másolat)
forras = open(os.path.join(R, 'naplok/F123_HAMART3_formula.py'), encoding='utf-8').read()
PUSZTITO = next(ast.literal_eval(n.value) for n in ast.parse(forras).body
                if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "PUSZTITO")

_, blokk = tsv('naplok/F123_teljesseg_HAMART-001_blokkok.tsv')
versek = collections.defaultdict(set)
for r in blokk:
    if r[0] == 'strong':
        versek[r[2]].add(r[1])
_, tahot = tsv('konkordancia/TAHOT_kivonat.tsv')
strongok = collections.defaultdict(set)
for r in tahot:
    if r[0] in versek:
        for d in r[1].strip().replace('/', ' ').replace('+', ' ').split():
            if d.startswith('H'):
                strongok[r[0]].add(d[:5])
talalat = {}
for v in sorted(versek):
    s = strongok[v]
    jel = []
    if 'H0127' in s and 'H6440' in s and s & PUSZTITO:
        jel.append('F1')
    if 'H7843' in s and s & {'H0776', 'H0127'}:
        jel.append('F2')
    if 'H2555' in s and 'H0776' in s:
        jel.append('F3')
    if 'H2403' in s and s & {'H0776', 'H0127'}:
        jel.append('F4')
    if jel:
        talalat[v] = jel
blokkok = sorted({b for bb in versek.values() for b in bb})
print('blokk-vers:', len(versek), '| blokkok:', blokkok, '| TAHOT-ban:', len(strongok))
print('találat:', len(talalat), dict(collections.Counter(m for j in talalat.values() for m in j)))

# a listán álló helyek a mintával: az előfordulás-sorok versei közül, amelyek a mai mérés Strong-hálójában állnak
_, el = tsv('adat/elofordulasok.tsv')
for h in ('1Móz 7:4', '1Móz 7:23', 'Sof 1:2', 'Sof 1:3'):
    print(h, 'blokkban:', h in versek)

# a korábbi (2026-11-05) találatlistával való különbség
regi = {r[0] for r in tsv('naplok/F123_HAMART3_formula.tsv')[1]}
print('csak a régiben:', sorted(regi - set(talalat)))
print('csak a maiban:', sorted(set(talalat) - regi))
