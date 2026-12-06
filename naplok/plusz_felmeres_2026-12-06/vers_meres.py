import sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
R='D:/Claude/Bible-Study/gallant-pare-7fc426/'
fej=None; c=Counter()
for s in open(R+'adat/thayer_vers_jelentes.tsv',encoding='utf-8'):
    s=s.rstrip('\r\n')
    if not s or s.startswith('#'): continue
    m=s.split('\t')
    if fej is None: fej=m; continue
    r=dict(zip(fej,m))
    c['elter' if r['karoli_vers']!=f"{r['konyv']} {r['fejezet']}:{r['vers']}" else 'azonos']+=1
    if not r['karoli_vers']: c['ures']+=1
print(c)
