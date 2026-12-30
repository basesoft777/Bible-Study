from b0 import *
T_,TB,SE=pickle.load(open(S+'el9/idx.pkl','rb'))
n=naplo(); vissza={r['vonatkozik'] for r in n if r['fajta']=='visszavonas'}
elo=[r for r in n if r['fajta']=='csere' and r['azon'] not in vissza]
c=collections.Counter(); fl=[]
memo={}
def van(x):
    if x not in memo: memo[x]=(x in SE, x in TB)
    return memo[x]
for r in elo:
    a,b=runs(r['regi']),runs(r['uj'])
    ca=collections.Counter(a);cb=collections.Counter(b)
    ki=list((ca-cb).elements());be=list((cb-ca).elements())
    if not ki and not be: c[r['ok'],'nincs msh. változás']+=1; continue
    kv=[any(van(x)) for x in ki]; bv=[any(van(x)) for x in be]
    k=('új igazolt' if be and all(bv) else 'új nincs') +'/'+('régi is igazolt' if ki and all(kv) else 'régi nincs')
    c[r['ok'],k]+=1
    if k=='új nincs/régi is igazolt' or k=='új igazolt/régi is igazolt': fl.append((k,r['azon'],r['ok'],r['kulcs'],r['regi'],r['uj'],[van(x) for x in ki],[van(x) for x in be]))
t=collections.Counter()
for (o,k),v in c.items(): t[k]+=v
print(t)
for k,v in sorted(c.items()): print(k,v)
pickle.dump(fl,open(S+'el9/fl.pkl','wb'))
print(len(fl))
for x in fl:
    if x[0].startswith('új nincs'): print(x)
