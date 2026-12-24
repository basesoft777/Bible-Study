import os,collections
V=os.path.expanduser('~/.pardes/ki23_5/vak7/')
def t(p):
    L=[l.rstrip('\n').split('\t') for l in open(p,encoding='utf-8') if l.strip() and not l.startswith('#')]; return [dict(zip(L[0],x)) for x in L[1:]]
K={r['azon']:r for r in t(os.path.expanduser('~/wt-f241-ki23-5-szal/naplok/BEOLVASZTAS/bdb_jel/vak/kulcs_jel2.tsv'))}
A={}
for i in '1234':
    for r in t(V+'valasz_%s.tsv'%i): A[r['azon']]=r
print(len(K),len(A),set(K)^set(A) and 'ELTÉR')
jo=[k for k in next(iter(K.values())) if k.startswith('jo') or k in('helyes','valasz','jo_valasz')]; print(list(next(iter(K.values()))),jo)
c=collections.defaultdict(collections.Counter)
for a,k in K.items():
    e=A[a]['valasz']==k[jo[0]]; g=(k.get('csoport'),k.get('nyelv')); c[g][e]+=1
    if not e: print('ELLENE',a,{x:k[x] for x in k if x!='azon'},A[a])
for g in sorted(c,key=str): print(g,c[g][True],'/',sum(c[g].values()))
