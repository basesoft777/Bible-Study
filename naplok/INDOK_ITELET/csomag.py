#!/usr/bin/env python3
"""F241 KI22.18: 20 soros próbacsomag (minta20.md) a jeloltek.tsv elutasított soraiból. Hívás a repó gyökeréből: csomag.py <kimeneti mappa>."""
import re, sys, collections, hashlib, random
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
S=sys.argv[1]
def tsv(p):
    return [l.rstrip('\r\n').split('\t') for l in open(p,encoding='utf-8-sig') if l.strip() and not l.startswith('#')]
raw=[(i,l.rstrip('\r\n')) for i,l in enumerate(open('adat/jeloltek.tsv',encoding='utf-8'),1) if l.strip() and not l.startswith('#')]
h=raw[0][1].split('\t')
E=[]
for i,l in raw[1:]:
    d=dict(zip(h,l.split('\t')))
    if d['dontes']=='elutasítva':
        d['_sor']=i; d['_hash']=hashlib.sha256(l.encode()).hexdigest()[:12]; E.append(d)
V=collections.defaultdict(list)
for f in ('konkordancia/TAHOT_kivonat.tsv','konkordancia/TAGNT_kivonat.tsv'):
    for x in tsv(f)[1:]: V[x[0]].append(f'{x[1]} {x[2]} [{x[4]}; {x[5]}]')
K={x[0]:x[1] for x in tsv('konkordancia/Karoli_1908.tsv')[1:]}
def versek(r):
    m=re.fullmatch(r'(.+ \d+):(\d+)[-–](\d+)',r)
    return [f'{m[1]}:{v}' for v in range(int(m[2]),int(m[3])+1)] if m else [r]
def blokk(d):
    n=int(re.match(r'Összesítő sor (\d+)',d['indoklas'])[1])
    p=re.search(r'a lista: ([^\s,;|]+)',d['forras_kereses'])[1]
    T=tsv(p); H=T[0]; j=[]
    for kulcsok in (('halo','blokk'),('blokk',),('osztaly',)):
        if not all(c in H for c in kulcsok): continue
        B=collections.defaultdict(dict)
        for x in T[1:]:
            r=dict(zip(H,x)); B[tuple(r[c] for c in kulcsok)][r['igehely']]=1
        j+=[(k,list(v)) for k,v in B.items() if d['igehely'] in v]
    jn=[(k,v) for k,v in j if len(v)==n]
    return p,n,(jn[:1] or j)
ossz=[d for d in E if d['indoklas'].startswith('Összesítő')]
egy=[d for d in E if not d['indoklas'].startswith('Összesítő')]
rnd=random.Random(2218)
minta=rnd.sample(egy,16)+rnd.sample(ossz,4)
ki=[]
for d in minta:
    ki.append(f"\n### sor {d['_sor']} hash={d['_hash']} | {d['id']} | {d['igehely']} | {d['jelolt_tipus']} {d['cel_id']} {d['cel_igehely']}\nINDOK: {d['indoklas']}")
    refs=[d['igehely']]+([d['cel_igehely']] if d['cel_igehely'] else [])
    for ref in refs:
        for v in versek(ref):
            ki.append(f"-- {v} | Károli: {K.get(v,'(nincs)')}\n   "+' · '.join(V.get(v,['(nincs TAHOT/TAGNT sor)'])))
    if d['indoklas'].startswith('Összesítő'):
        p,n,j=blokk(d)
        for k,vs in j:
            ki.append(f"BLOKK {k} a {p}-ben: {len(vs)} vers (indok: {n}). Versek: {'; '.join(vs)}")
open(S+'/minta20.md','w',encoding='utf-8').write('\n'.join(ki))
print(len(minta), [d['_sor'] for d in minta])
# a teljes anyag mérete
bs=0; rossz=[]
for d in ossz:
    p,n,j=blokk(d)
    if len(j)!=1 or len(j[0][1])!=n: rossz.append((d['id'],d['igehely'],n,[(k,len(v)) for k,v in j]))
print('osszesito, blokk nem egyertelmu:',len(rossz),rossz[:5])
nv=sum(1 for d in egy for v in versek(d['igehely']) if v not in V)
print('TAHOT/TAGNT nelkuli vers az egyenkenti sorokban:',nv)
hossz=sum(len(d['indoklas'])+sum(len(' · '.join(V.get(v,[])))+len(K.get(v,'')) for r in (d['igehely'],d['cel_igehely']) if r for v in versek(r)) for d in egy)
print('egyenkenti anyag karakter:',hossz)
