"""A 112 hiba mérése egy TEREMT-001 lapon a Sol mintáival.
  python meres.py <lap.md> --alap   # a régi lapon: a minták darabszáma egyezik-e a várttal -> ellenőrzött mintalista
  python meres.py <lap.md>          # új lapon: tételenként megszűnt / megmaradt (csak az ellenőrzött mintákkal)"""
import sys, re, glob, os
sys.stdout.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
lap = open(sys.argv[1], encoding='utf-8').read()
alap = '--alap' in sys.argv
tetel = {}
for f in sorted(glob.glob(os.path.join(ITT, 'meres_batch_*', '*.txt'))):
    for s in open(f, encoding='utf-8'):
        m = s.rstrip('\n').split('\t')
        if len(m) >= 4 and re.match(r'^[A-Za-z]+\d', m[0]) and len(m[2]) <= 300:
            tetel[m[0]] = (m + [''])[:5]
ell_fajl = os.path.join(ITT, 'meres_ellenorzott.tsv')
ellenorzott = set(open(ell_fajl, encoding='utf-8').read().split()) if (not alap and os.path.exists(ell_fajl)) else None
from collections import Counter
c = Counter(); ki = []
for t, (tid, tip, minta, vart, felt) in tetel.items():
    if minta.strip().upper() == 'KÉZI' or tip.strip() == 'kezi':
        c['kézi'] += 1; ki.append((t, 'kézi', felt)); continue
    reszek = minta.split('|||'); vartak = vart.split('|||')
    try:
        dbk = [len(re.findall(p, lap, re.M)) for p in reszek]
    except re.error as e:
        c['hibás minta'] += 1; ki.append((t, 'hibás minta', str(e))); continue
    if alap:
        ok = len(vartak) == len(dbk) and all(v.strip().isdigit() and int(v) == d for v, d in zip(vartak, dbk))
        c['ellenőrzött' if ok else 'eltér'] += 1
        ki.append((t, 'ellenőrzött' if ok else 'eltér', f'{dbk} várt {vartak}'))
    else:
        if ellenorzott is not None and t not in ellenorzott:
            c['nem ellenőrzött minta'] += 1; continue
        hiba = all(d > 0 for d in dbk) if len(dbk) > 1 else dbk[0] > 0
        c['megmaradt' if hiba else 'megszűnt'] += 1; ki.append((t, 'megmaradt' if hiba else 'megszűnt', str(dbk)))
print(f'tételek mintával: {len(tetel)} (a 112-ből);', dict(c))
if alap:
    with open(ell_fajl, 'w', encoding='utf-8') as f:
        f.write('\n'.join(t for t, a, _ in ki if a == 'ellenőrzött'))
with open(os.path.join(ITT, 'meres_eredmeny_' + ('alap' if alap else 'uj') + '.tsv'), 'w', encoding='utf-8') as f:
    for x in ki: f.write('\t'.join(x) + '\n')
