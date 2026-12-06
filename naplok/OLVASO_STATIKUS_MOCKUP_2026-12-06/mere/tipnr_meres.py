import sys, sqlite3, json, gzip
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding='utf-8')
db = sqlite3.connect('file:C:/Users/bases/Desktop/Bible-Study/pardes.db?mode=ro', uri=True)
n = db.execute("select count(*), count(distinct strong), count(distinct nev), sum(igehely is null or igehely='') from tipnr").fetchone()
print('tipnr sorok, kulonbozo strong, kulonbozo nev, igehely nelkuli:', n)
g = defaultdict(list)
for st, ih in db.execute("select strong, igehely from tipnr where strong is not null and strong!='' and igehely is not null and igehely!=''"):
    g[st].append(ih)
kartya = {}
for st, hl in g.items():
    egy = sorted(set(hl))
    kartya[st] = {'db': len(egy), 'elso': egy[0], 'k': Counter(h.rsplit(' ', 1)[0] for h in egy).most_common(6)}
b = json.dumps(kartya, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
print('nevkartya-adat (strong szerint):', len(kartya), 'nev,', len(b), 'B nyers,', len(gzip.compress(b, 6)), 'B gzip')
