import sys, re
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
R='D:/Claude/Bible-Study/gallant-pare-7fc426/'
def sorok(p):
    fej=None
    for s in open(p,encoding='utf-8'):
        s=s.rstrip('\r\n')
        if not s or s.startswith('#'): continue
        m=s.split('\t')
        if fej is None: fej=m; continue
        yield dict(zip(fej,m))
van=set(r['strong'] for r in sorok(R+'adat/bdb_szakaszok.tsv'))
alias={r['masodlagos_strong']:r['tabla_strong'] for r in sorok(R+'konkordancia/BDB_strong_alias.tsv')}
c=Counter()
for r in sorok(R+'konkordancia/TAHOT_kivonat.tsv'):
    for part in (r['Strong-szám'] or '').split('+'):
        m=re.match(r'H0*(\d+)',part)
        if not m: continue
        s='H'+m.group(1).zfill(4)
        if s.startswith('H9') or s in van: continue
        c['alias' if s in alias else 'nincs']+=1
        if s not in alias: c[s]+=0
print(c['alias'], c['nincs'])
