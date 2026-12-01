import sys,re,pickle,collections
sys.stdout.reconfigure(encoding='utf-8')
def tsvrows(p):
    L=open(p,encoding='utf-8',newline='').read().split('\n')
    return L
def load_texts():
    T={}
    L=tsvrows('adat/bdb_szakasz_hu.tsv'); fh=None
    for l in L:
        if l.startswith('#') or not l: continue
        c=l.split('\t')
        if fh is None: fh=c; continue
        d=dict(zip(fh,c)); T[('BDB',d['strong'],d['sorszam'])]=d['szoveg_hu']
    L=tsvrows('adat/forditasok.tsv'); fh=None
    for l in L:
        if l.startswith('#') or not l: continue
        c=l.split('\t')
        if fh is None: fh=c; continue
        d=dict(zip(fh,c))
        if d['szotar']=='Thayer' and d['allapot']!='elavult' and re.fullmatch(r'sz\d+',d['jelentes_szam']):
            T[('Thayer',d['strong'],d['jelentes_szam'])]=d['forditas_hu']
    return T
def load_b78():
    L=tsvrows('adat/szotar_hu_javitas.tsv'); 
    head=[];rows=[]
    for i,l in enumerate(L):
        if l.startswith('#') or l.startswith('szotar\t') or not l: head.append((i,l)); continue
        rows.append(l.split('\t'))
    return L,rows
def apply(T,rows):
    T=dict(T); bad=[]
    for r in rows:
        k=(r[0],r[1],r[2]); t=T.get(k)
        if t is None: bad.append(('nincs_szoveg',r)); continue
        n=t.count(r[3])
        if n!=1: bad.append((n,r)); continue
        T[k]=t.replace(r[3],r[4])
    return T,bad
def odd(t):
    st=0
    for ch in t:
        pass
    v=0;st=[];stray=0
    for ch in t:
        if ch=='(': st.append(1)
        elif ch==')':
            if st: st.pop()
            else: stray+=1
    return stray+len(st)
