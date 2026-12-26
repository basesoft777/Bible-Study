"""Egy Strong angol és magyar celláiban egy minta környezete (csak olvas). hívás: hu.py STRONG REGEX ..."""
import os, re, sys
W = os.path.expanduser('~/wt-f241-ki23-5-szal/adat/'); sys.stdout.reconfigure(encoding='utf-8')
P = [a.split('=', 1) for a in sys.argv[1:]]
E, H = {}, {}
for l in open(W + 'bdb_szakaszok.tsv', encoding='utf-8'):
    m = l.rstrip('\n').split('\t')
    if m[0] == 'strong': f = m
    elif m[0] in {p[0] for p in P}: d = dict(zip(f, m)); E.setdefault(m[0], []).append((d['sorszam'], d['szoveg']))
for l in open(W + 'forditasok.tsv', encoding='utf-8'):
    m = l.split('\t')
    if m[0] == 'BDB' and m[1] in {p[0] for p in P} and m[4] == 'forditas_hu': H.setdefault(m[1], []).append((m[3], m[6]))
for s, r in P:
    e, h = r.split('~')
    for n, t in E.get(s, []):
        for x in re.finditer(e, t): print(s, 'EN sz' + n, '|', t[max(0, x.start() - 70):x.start()] + '⟦' + x.group() + '⟧' + t[x.end():x.end() + 45])
    for n, t in H.get(s, []):
        for x in re.finditer(h, t): print(s, 'HU', n, '|', t[max(0, x.start() - 50):x.start()] + '⟦' + x.group() + '⟧' + t[x.end():x.end() + 35])
