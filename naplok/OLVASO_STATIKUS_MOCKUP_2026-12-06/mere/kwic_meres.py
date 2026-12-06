"""KWIC szolaponkenti adat merese a pardes.db-bol (csak olvasas): a konk_kinyer.py sorformaja, minden heber Strongra."""
import sys, sqlite3, json, gzip
from collections import defaultdict
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
DB = 'file:C:/Users/bases/Desktop/Bible-Study/pardes.db?mode=ro'
db = sqlite3.connect(DB, uri=True)
sor = db.execute("select * from meta").fetchall()
epites = next((r[1] for r in sor if r[0] == 'epites_ts'), '')
print('db epites_ts:', epites)

vers = {ih: t for ih, t in db.execute("select igehely,karoli_szoveg from vers")}
tok = defaultdict(lambda: defaultdict(list))   # strong -> igehely -> tokenek
for ih, sz, szo, morf, lxx, lxxs, st in db.execute("select igehely,sorszam,szo,morf,lxx_szo,lxx_strong,strong from token_macula where strong is not null and strong!='' order by igehely,sorszam"):
    tok[st][ih].append({'h': szo, 'm': morf or '', 'g': lxx or '', 'gs': lxxs or ''})
par = defaultdict(lambda: defaultdict(list))
for ih, hs, hu, biz, st in db.execute("select igehely,hu_sorszam,hu_szo,bizonyossag,strong from token_par where strong is not null and strong!='' order by igehely,hu_sorszam"):
    par[st][ih].append([hs, hu, biz])

def meret(st, vers_szoveggel=True):
    sorok = []
    for ih, tl in tok[st].items():
        r = {'r': ih, 'tok': tl, 'p': par[st].get(ih, [])}
        if vers_szoveggel:
            r['t'] = vers.get(ih, '')
        sorok.append(r)
    b = json.dumps(sorok, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    return len(sorok), len(b), len(gzip.compress(b, 6))

for st in ('H7121', 'H3068', 'H430'):
    print(st, 'vers, nyers, gzip (verszoveggel):', meret(st), '| vers nelkul (a szoveg a Karoli-csomagbol):', meret(st, False))

eredmeny = []
for st in tok:
    n, b, g = meret(st)
    n2, b2, g2 = meret(st, False)
    eredmeny.append((st, n, b, g, b2, g2))
eredmeny.sort(key=lambda x: -x[2])
print('heber Strong-szam db (token_macula):', len(eredmeny))
print('(strong,vers) parok osszesen:', sum(x[1] for x in eredmeny))
print('osszes nyers (verszoveggel):', sum(x[2] for x in eredmeny), 'gzip(szolaponkent):', sum(x[3] for x in eredmeny))
print('osszes nyers (vers nelkul):', sum(x[4] for x in eredmeny), 'gzip(szolaponkent):', sum(x[5] for x in eredmeny))
print('legnagyobb 10 (strong, vers, nyers, gzip, nyers_vers_nelkul, gzip_vers_nelkul):')
for x in eredmeny[:10]:
    print(' ', x)
g = sorted(x[3] for x in eredmeny)
print('gzip medián:', g[len(g)//2], ' p90:', g[int(len(g)*0.9)], ' p99:', g[int(len(g)*0.99)])
print('100 KB-nal (gzip) nagyobb szavak:', sum(1 for x in g if x > 100_000), '| 1 MB-nal nagyobb:', sum(1 for x in g if x > 1_000_000))
