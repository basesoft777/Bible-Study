from b0 import *
T_,TB,SE=pickle.load(open(S+'el9/idx.pkl','rb'))
ki=pickle.load(open(S+'el9/disp.pkl','rb'))
memo={}
def van(x):
    if x not in memo: memo[x]=(x in SE, x in TB)
    return memo[x]
c=collections.Counter(); fl=[]
P=re.compile(r'(?:(?:[1-5]\s?)?[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{1,14}\s+)?\d+:\d+')
for n,st,sz,a,b in ki:
    if nfd(a)==nfd(b): continue
    ca,cb=collections.Counter(runs(a)),collections.Counter(runs(b))
    k=list((ca-cb).elements()); u=list((cb-ca).elements())
    if k or u:
        kj=[x for x in k if any(van(x))]; uj=[x for x in u if not any(van(x))]
        t=('régi igazolt' if kj else 'régi nem igazolt')+'/'+('új nem igazolt' if uj else 'új igazolt')
        c[n,'héber',t]+=1
        if kj and uj: fl.append((n,st,sz,kj,uj))
    ra,rb=collections.Counter(P.findall(a)),collections.Counter(P.findall(b))
    if ra!=rb: c[n,'hivatkozás eltér']+=1; fl.append((n,st,sz,'HIV',list((ra-rb).elements())[:6],list((rb-ra).elements())[:6]))
    if a.count('…')!=b.count('…'): c[n,'jel', 'több' if b.count('…')>a.count('…') else 'kevesebb']+=1
for k,v in sorted(c.items()): print(k,v)
for x in fl:
    if x[3]!='HIV': print(x)
print('---HIV')
for x in fl:
    if x[3]=='HIV': print(x)
