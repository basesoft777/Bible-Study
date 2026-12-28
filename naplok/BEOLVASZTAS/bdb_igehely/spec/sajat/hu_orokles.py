"""Magyar cellák: a nem célzott hivatkozások könyve változik-e a cserék után (alap: munkafa, új: klón). Csak olvas."""
import os, sys, difflib
W=os.path.expanduser('~/wt-f241-ki23-5-szal'); K=os.path.expanduser('~/.pardes/ki23_5/proba/klon')
sys.path.insert(0,W+'/naplok/BEOLVASZTAS/bdb_igehely'); sys.stdout.reconfigure(encoding='utf-8')
import valtozas as V
def t(g):
    ki={}
    for l in open(g+'/adat/forditasok.tsv',encoding='utf-8'):
        m=l.rstrip('\n').split('\t')
        if m[0]=='BDB' and m[4]=='forditas_hu': ki[m[1],m[3]]=m[6]
    return ki
cs={}
for l in open(W+'/naplok/BEOLVASZTAS/bdb_igehely/csere/ki23_5.tsv',encoding='utf-8'):
    m=l.rstrip('\n').split('\t')
    if m[0]=='adat/forditasok.tsv': d=dict(x.split('=',1) for x in m[1].split('|')); cs.setdefault((d['strong'],d['jelentes_szam']),[]).append((m[4],m[5],m[6]))
a,b=t(W),t(K); n=0
for k in a:
    if a[k]==b[k]: continue
    x,y=V.hu_lista(a[k]),V.hu_lista(b[k])
    if len(x)!=len(y): print('SZÁM ELTÉR',k,len(x),len(y),cs.get(k)); n+=1; continue
    r=[(p,q) for p,q in zip(x,y) if p[0]!=q[0] and p[1:3]==q[1:3] and not q[6]]
    if r: n+=1; print(k,'örökölt könyv változik:',[(p[0],q[0],'%d:%d'%q[1:3]) for p,q in r][:6],'| cserék:',[(c[1],c[2]) for c in cs[k] if any(z.isdigit() for z in c[2])][:4])
print('érintett magyar cella:',n)
