"""Sefaria-BDB és héber vers egy listára (csak olvas). hívás: sef.py 'H0269=regex|vers|vers' ..."""
import os, re, sys
sys.path.insert(0, os.path.expanduser('~/wt-f241-ki23-5-szal') + '/naplok/BEOLVASZTAS/bdb_igehely')
from kozos import *
sys.stdout.reconfigure(encoding='utf-8')
for a in sys.argv[1:]:
    s, r = a.split('=', 1); r, *V = r.split('@')
    n = 0
    for rid, hw, t, f in sefaria().get(snum(s), []):
        t = re.sub(r'\s+', ' ', sima(t))
        for m in re.finditer(r, t):
            n += 1
            if n <= 3: print(s, 'S', f, '|', t[max(0, m.start() - 75):m.end() + 40])
    if not n: print(s, 'S: NINCS', len(sefaria().get(snum(s), [])))
    for v in V:
        w = macula().get(pv(v)); S = strongok(s)
        print(s, 'V', v, '| a szó:', [''.join(m[2] for m in x) for x in w if any(m[1] in S for m in x)] if w else 'NINCS VERS')
