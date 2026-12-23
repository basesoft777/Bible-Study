import subprocess,os
from collections import Counter,defaultdict
S=os.path.dirname(os.path.abspath(__file__)); SS=os.path.dirname(S)
def g(ref,p): return subprocess.run(['git','show',f'{ref}:{p}'],capture_output=True).stdout.decode()
def tab(b):
    L=[l.split('\t') for l in b.split('\n') if l.strip() and l[0]!='#']; n=len(L[0]); return [dict(zip(L[0],r+['']*(n-len(r)))) for r in L[1:]]
al='bf3ead404'; N='f35afda39'
nap=tab(g(N,'naplok/BEOLVASZTAS/bdb_pr/naplo.tsv'))
tb={p:tab(g(al,p)) for p in('adat/bdb_szakaszok.tsv','adat/forditasok.tsv')}
ix={}
for r in tb['adat/bdb_szakaszok.tsv']: ix[('adat/bdb_szakaszok.tsv',f"strong={r['strong']}|sorszam={r['sorszam']}")]=r
cel=defaultdict(list)
for r in nap:
    if r['fajta']=='csere': cel[(r['tabla'],r['kulcs'],r['mezo'])].append(r)
# cella kikeresése a kulcs oszlopaival
def cella(t,k,m):
    kk=dict(x.split('=',1) for x in k.split('|'))
    if t.endswith('szakaszok.tsv'): return ix[(t,f"strong={kk['strong']}|sorszam={kk['sorszam']}")][m]
    return fx[(kk['szotar'],kk['strong'],kk['entry_id'],kk['jelentes_szam'],kk['mezo'])][m]
fx={(r['szotar'],r['strong'],r['entry_id'],r['jelentes_szam'],r['mezo']):r for r in tb['adat/forditasok.tsv']}
hely={}
for (t,k,m),L in cel.items():
    s=cella(t,k,m)
    for r in L:
        p=int(r['pozicio']); assert s[p:p+len(r['regi'])]==r['regi'],(r['azon'],p)
        s=s[:p]+r['uj']+s[p+len(r['regi']):]
        hely[r['azon']]=(p,s[max(0,p-130):p]+'⟦'+r['regi']+' ⇒ '+r['uj']+'⟧'+s[p+len(r['uj']):p+len(r['uj'])+130], s[max(0,p-25):p], s[p+len(r['uj']):p+len(r['uj'])+25])
atv=tab(open('naplok/BEOLVASZTAS/bdb_pr/atolvasas.tsv',encoding='utf-8').read())
kor={}
for d in('ig','ig2'):
    for n in(1,2,3):
        for r in tab(open(f'{SS}/{d}/resz{n}.tsv',encoding='utf-8').read()): kor[r['azon']]=list(r.values())[7]
import re
nt=lambda x:re.sub(r'[^0-9A-Za-z\u05d0-\u05ea]','',x)
c=Counter();ki=[]
naz=set()
for r in atv:
    az=[a for a in r['naplo_azonok'].split(';') if a in hely]
    k=kor[r['azon']]; first=k.split('||HELY||')
    jo=False
    a0=az[0] if az else None
    # az ítélő elé tett környezet melyik azonnak felel meg
    for a in az:
        e,u=nt(hely[a][2])[-10:],nt(hely[a][3])[:10]
        for h in first:
            if '⟦' in h:
                b,v=h.split('⟦')[0],h.split('⟧')[-1]
                if nt(b)[-10:]==e or nt(v)[:10]==u: jo=True
    tobb=len(first)>1
    st='hibas_hely' if not jo else 'tobb_hely' if tobb else 'ok'
    c[(r['forras'],r['eredmeny'],st)]+=1
    if st!='ok': ki.append((r,az,st))
for x in sorted(c): print(x,c[x])
print('ujraitelendo',len(ki), Counter(x[0]['osztaly'] for x in ki).most_common(6))
import json; json.dump({a:hely[a][1] for a in hely},open(S+'/hely.json','w'),ensure_ascii=False)
sorok=OrderedDict=dict()
def cellaja(a): r=nd[a]; return (r['tabla'],r['kulcs'])
nd={r['azon']:r for r in nap}
fl={x[0]['azon'] for x in ki}; plusz=0
for r in atv:
    az=[a for a in r['naplo_azonok'].split(';') if a in hely]
    csop={}
    for a in az: csop.setdefault((nt(hely[a][2])[-8:],nt(hely[a][3])[:8]),[]).append(a)
    # magyar/angol eltero kornyezet nem kulon hely; csak azonos cellabeli tobbszorozes szamit
    tobbcella=any(v>1 for v in Counter(cellaja(a) for a in az).values())
    if r['azon'] in fl or tobbcella:
        plusz+= r['azon'] not in fl
        for i,(k,v) in enumerate(csop.items()):
            f=v[0]; kk=dict(x.split('=',1) for x in nd[f]['kulcs'].split('|'))
            sorok[(r['azon'],i)]=[f"{r['azon']}/{i+1}",r['strong'],kk.get('sorszam') or kk.get('jelentes_szam'),'angol' if 'szakaszok' in nd[f]['tabla'] else 'magyar',r['osztaly'],r['nyers_alak'],r['javitott_alak'],hely[f][1].replace('\t',' ').replace('\n',' '),';'.join(v)]
L=list(sorok.values()); print('plusz sor tobbszoros miatt',plusz,'ujraitelendo hely',len(L))
for d in range(2):
    r=L[len(L)*d//2:len(L)*(d+1)//2]
    open(f'{S}/resz{d+1}.tsv','w',encoding='utf-8').write('\n'.join('\t'.join(x) for x in [['azon','strong','szakasz','nyelv','osztaly','nyers_alak','javitott_alak','kornyezet_a_valodi_helyen','naplo_azonok']]+r)+'\n'); print(len(r))
