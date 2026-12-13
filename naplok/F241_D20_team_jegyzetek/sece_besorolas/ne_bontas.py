"""A SECE-HEBER-BETUCSERE besorolás bontása (rendezetlen) betűpár szerint: ítélet × Macula-tanú (n=1 / n≥2) × a SECE-alak Macula-léte."""
import collections, sys
sys.stdout.reconfigure(encoding='utf-8')
N = sys.argv[1]
r = [l.rstrip('\n').split('\t') for l in open(N + '/sece_jellemzo.tsv', encoding='utf-8')]
I = {k: i for i, k in enumerate(r[0])}
d = {}
for l in open(N + '/dontesek.tsv', encoding='utf-8'):
    if l[0].isdigit():
        f = l.rstrip('\n').split('\t'); d[int(f[0])] = f[1]
seen = set(); t = collections.defaultdict(collections.Counter)
for x in r[1:]:
    k = (x[I['g']], x[I['sece_nyers']], x[I['masik']])
    if k in seen: continue
    seen.add(k)
    bp = x[I['betupar']]; par = ''.join(sorted(bp.split('>'))) if '>' in bp else bp
    ok = d.get(int(x[0]), 'ne')
    n1 = int(x[I['masik_n']]) == 1
    t[par][ok] += 1
    if ok == 'ne':
        t[par]['ne_n1' if n1 else 'ne_n2'] += 1
        if x[I['sece_l_n']] == '0': t[par]['ne_sece_nincs'] += 1
sor = sorted(t.items(), key=lambda kv: -kv[1]['ne'])
print('par\tne\tne_n1\tne_n2\tne_sece_nincs\thiba\tnem_hiba')
for p, c in sor:
    print('%s\t%d\t%d\t%d\t%d\t%d\t%d' % (p, c['ne'], c['ne_n1'], c['ne_n2'], c['ne_sece_nincs'], c['hiba'], c['nem_hiba']))
print('osszes ne', sum(c['ne'] for c in t.values()), 'hiba', sum(c['hiba'] for c in t.values()), 'nem_hiba', sum(c['nem_hiba'] for c in t.values()))
