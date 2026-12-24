from b0 import *
import importlib.util
sp=importlib.util.spec_from_file_location('arch',R+'archivum/bdb_egyreteg/bdb_rovidites.py'); M=importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
M.JAVITAS_UT=S+'el9/%s_bdb_forras_javitas.tsv'%G
def disp(t,st,magyar):
    t=M.betu_javit(M.atiras_javit(M.zarojel_javit(M.betu_javit(M._sorrend_csere(t,st),st),st),st,magyar=magyar),st)
    return M.heber_sorrend_javit(t,st)
hiv=collections.defaultdict(list)
for r in T(G,'bdb_forras_javitas'):
    if r['hiba']=='hivatkozas' and r['allapot']=='javitva': hiv[r['strong']].append((r['sorszam'],int(r['elofordulas']),r['forras_alak'],r['javitott_alak']))
print('hiv jav',sum(map(len,hiv.values())))
def hivj(st):
    sorok=[(k[1],r) for k,r in en(G).items() if k[0]==st]
    ki={};p=0;hat=[];dar=[]
    for sz,r in sorok:
        t=' '.join(y for y in (r['jel'],r['szoveg']) if y)
        if not t: continue
        if dar:p+=1
        hat.append((p,p+len(t),sz));dar.append(t);p+=len(t)
    v=' '.join(dar); cs=collections.defaultdict(list); kih=0
    for sz,h,a,b in hiv.get(st,[]):
        poz=[m.start() for m in re.finditer(r'(?<!\S)'+re.escape(a)+r'(?!\S)',v)]
        if h<1 or h>len(poz): kih+=1; continue
        o=poz[h-1]; s=next(((x,s) for x,y,s in hat if x<=o<y),None)
        if not s or s[1]!=sz: kih+=1; continue
        cs[sz].append((o-s[0],a,b))
    for (x,y,sz),t in zip(hat,dar):
        for o,a,b in sorted(cs.get(sz,[]),reverse=True): t=t[:o]+b+t[o+len(a):]
        ki[sz]=t
    return ki,kih
def b78(ref):
    d=collections.defaultdict(list)
    for r in T(ref,'szotar_hu_javitas'):
        if r['szotar']=='BDB': d[r['strong'],r['kulcs']].append((r['hibas_alak'],r['javitott_alak']))
    return d
b0_,b1_=b78(G),b78(H)
ki=[]
st_=collections.defaultdict(list)
for k in en(G): st_[k[0]].append(k[1])
kh=0
for st in st_:
    e,q=hivj(st); kh+=q
    for sz in st_[st]:
        if sz in e:
            r=en(H)[st,sz]; ki.append(('en',st,sz,disp(e[sz],st,False),' '.join(y for y in (r['jel'],r['szoveg']) if y)))
print('hiv kihagyott',kh)
nem=collections.Counter()
def jv(t,l,n):
    for a,b in l:
        if t.count(a)==1: t=t.replace(a,b)
        else: nem[n,t.count(a)]+=1
    return t
for (st,sz),t in huv(G).items():
    o=jv(t,b0_.get((st,sz),[]),'régi'); u=jv(huv(H)[st,sz],b1_.get((st,sz),[]),'új')
    ki.append(('hu',st,sz,disp(o,st,True),u))
print('b78 nem illett',nem)
pickle.dump(ki,open(S+'el9/disp.pkl','wb'))
print(len(ki),'eltérő',collections.Counter(x[0] for x in ki if nfd(x[3])!=nfd(x[4])))
raf=lambda t:t.count('\u05bf')
print('rafe a régi megjelenítésben / ma', {n:(sum(raf(x[3]) for x in ki if x[0]==n),sum(raf(x[4]) for x in ki if x[0]==n)) for n in('en','hu')})
