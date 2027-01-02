"""KI23.3 — a 255 beírandó LSJ-csere javítósorának sorsa: száraz próba ideiglenes másolaton (LSJ_JAVITOSOR_PROBA.md).

    python naplok/BEOLVASZTAS/tobbi/lsj_javitosor_proba.py <ideiglenes mappa>

A munkafából csak olvas; a másolatot (`<mappa>/fa`) minden futás elején újraépíti, és csak azt írja. Perseus-XML nem kell hozzá: a `keszit`
próbája a javítótábla saját 292 perseus_* sorából épített, szimulált bemenettel fut.
"""
import sys,os,re,subprocess,hashlib,collections,shutil
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
G=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
if len(sys.argv)<2 or os.path.abspath(sys.argv[1]).startswith(G): sys.exit('kell egy ideiglenes mappa a munkafán kívül')
S=os.path.abspath(sys.argv[1]); R=S+'/fa'
if len(sys.argv)==2:
    shutil.rmtree(R,ignore_errors=True)
    for d in ('eszkozok','adat'): shutil.copytree(G+'/'+d,R+'/'+d,ignore=shutil.ignore_patterns('__pycache__'))
    for d in ('konkordancia','naplok'): os.makedirs(R+'/'+d)
    for f in ('LSJ_teljes.tsv','TBESG.txt','BDB_teljes_unabridged.tsv','Thayer_teljes.tsv','SECE_G_teljes.tsv','SECE_H_teljes.tsv',
              'BDB_strong_alias.tsv','Konyv_normalizalo_tabla.tsv'): shutil.copy(G+'/konkordancia/'+f,R+'/konkordancia/')
    for f in os.listdir(G+'/naplok'):
        if f.startswith('LSJ_'): shutil.copy(G+'/naplok/'+f,R+'/naplok/')
if len(sys.argv)>2:      # `<mappa> szulo G… G…`: a lapgen `Lsj.szulo` a másolaton
    sys.path.insert(0,R+'/eszkozok')
    from lapgen.bemenet import nyelvi_hatter as N
    class S:
        def __init__(s,k): s.kod=k
    class B:
        def kezi(self,*a): return a[2]
    def t(rel): 
        l=[x for x in open(R+'/'+rel,encoding='utf-8').read().split('\n') if x and not x.startswith('#')]
        f=l[0].split('\t'); return [dict(zip(f,x.split('\t'))) for x in l[1:]]
    o=N.Lsj(B(),{r['Strong_padded']:r['Teljes_szocikk'] for r in t('konkordancia/LSJ_teljes.tsv')},{r['strong']:r for r in t('adat/lsj_forras_javitas.tsv')})
    c=collections.Counter()
    for k in sys.argv[3:]:
        try: c['jelzés' if o.szulo(S(k)) else 'None']+=1
        except N.BemenetHiba: c['BemenetHiba']+=1
    print(dict(c))
    sys.exit(0)
sys.path.insert(0,R+'/eszkozok'); sys.path.insert(0,R+'/eszkozok/olvaso_szerver')
os.environ['PYTHONIOENCODING']='utf-8'
import lsj_forras_javit as L
def lista(n): return [x.split('\t') for x in open(G+'/naplok/BEOLVASZTAS/tobbi/'+n,encoding='utf-8').read().split('\n') if x and not x.startswith('#')][1:]
C255={r[1].split('=')[1]:(r[4],r[5]) for r in lista('lsj_csere_irhato.tsv')}
C652={r[1].split('=')[1]:(r[4],'') for r in lista('lsj_potszoveg_csere.tsv')}
print(len(C255),len(C652),'kozos',len(set(C255)&set(C652)))
NY=open(G+'/konkordancia/LSJ_teljes.tsv',encoding='utf-8',newline='').read()
JV=open(G+'/adat/lsj_forras_javitas.tsv',encoding='utf-8',newline='').read()
j0=L.betolt(G+'/adat/lsj_forras_javitas.tsv')
sz=[s for s in C255 if j0[s]['tipus']=='perseus_szulo']
def nyers(cs):
    ki=[];n=0
    for l in NY.split('\n'):
        p=l.split('\t')
        if p[0] in cs:
            assert p[2]==cs[p[0]][0],p[0]; p[2]=cs[p[0]][1]; n+=1
        ki.append('\t'.join(p))
    assert n==len(cs); return '\n'.join(ki)
def jav(torol,cs,hash_):
    ki=[]
    for l in JV.split('\n'):
        p=l.split('\t')
        if p[0] in torol: continue
        if p[0] in hash_: p[3]=L.modul_hash(cs[p[0]][1])
        ki.append('\t'.join(p))
    return '\n'.join(ki)
both=dict(C255,**C652); a=set(C255); b=set(C652)
V=collections.OrderedDict([
 ('A mai',(NY,JV)),
 ('B 255 beírva, javítótábla változatlan',(nyers(C255),JV)),
 ('T 255 beírva, 255 sor törölve',(nyers(C255),jav(a,C255,()))),
 ('H 255 beírva, új hash',(nyers(C255),jav((),C255,a))),
 ('V 255 beírva, 237 törölve, 18 szülő új hash',(nyers(C255),jav(a-set(sz),C255,set(sz)))),
 ('T+652 (652 kiürítve, új hash)',(nyers(both),jav(a,both,b))),
 ('H+652 (652 kiürítve, új hash)',(nyers(both),jav((),both,a|b))),
])
def ir(n,j):
    for f,t in (('konkordancia/LSJ_teljes.tsv',n),('adat/lsj_forras_javitas.tsv',j)):
        open(R+'/'+f,'w',encoding='utf-8',newline='').write(t)
def sorok(): return [x.split('\t') for x in open(R+'/konkordancia/LSJ_teljes.tsv',encoding='utf-8').read().split('\n')[1:] if x]
sys.path.insert(0,R+'/eszkozok/azonossag')
import meres
def olvaso():
    M=[c for c in vars(meres).values() if isinstance(c,type) and hasattr(c,'olvaso')][0]
    o=M.__new__(M); o.gy=R; o._con=None
    return {s:o.olvaso('LSJ',s) for s in list(both)}
alap=None
for nev,(n,j) in V.items():
    ir(n,j); print('\n##',nev)
    J=L.betolt(); print('javítósor',len(J),'| ellenoriz hiba',len(L.ellenoriz()))
    try:
        t,db=L.alkalmaz(sorok(),0,2,J); h=hashlib.sha256('\n'.join('\t'.join(x) for x in t).encode()).hexdigest()
        alap=alap or (h,t); print('lsj tábla',len(t),'sor',db,'| azonos a maival:',h==alap[0],'| eltérő sor',sum(x!=y for x,y in zip(t,alap[1])))
        try:
            t2,_=L.alkalmaz(t,0,2,J); print('másodszor alkalmazva: eltérő sor',sum(x!=y for x,y in zip(t,t2)))
        except L.JavitasHiba as e: print('másodszor alkalmazva: megáll |',e)
        d={x[0]:x[2] for x in t}
        print('255 cella = várt új szöveg:',sum(d[s]==C255[s][1] for s in C255),'| jelzés kétszer:',sum(d[s].count('önálló szócikke nincs')>1 for s in C255),'| szöveg kétszer:',sum(d[s].count(j0[s]['szoveg'])!=1 for s in C255))
        o=olvaso(); 
        if nev=='A mai': oa=o; print('olvasó hibás:',sum('h' in v for v in o.values()))
        print('olvasó eltérés:',sum(o[s]!=oa[s] for s in o))
    except L.JavitasHiba as e: print('NEM ÉPÜL FEL:',e)
    # lapgen: szulo()
    r=subprocess.run([sys.executable,os.path.abspath(__file__),S,'szulo']+list(both),capture_output=True,text=True,encoding='utf-8'); print('lapgen szulo():',(r.stdout or r.stderr[-300:]).strip())
    for f in ('eszkozok/teszt_lsj_forras_javit.py',):
        r=subprocess.run([sys.executable,'-W','ignore',f],cwd=R,capture_output=True,text=True,encoding='utf-8')
        print(f,[x for x in r.stderr.split('\n') if re.match('Ran|OK|FAILED|FAIL:|ERROR:',x)])

print('\n## Folt-kapu, ismételt alkalmazás, nyers olvasók, keszit')
import folt_kapu as F, szo_eredet as E, lexikon_general as LG
K=F.LELTAR_TABLAK['adat/lsj_forras_javitas.tsv']
A=F.tabla_tartalma(JV,K)
for nev,(n,j) in V.items():
    B=F.tabla_tartalma(j,K)
    print(nev,'| folt-kapu: új',len(set(B)-set(A)),'módosult',sum(A[k][1]!=B[k][1] for k in A if k in B),'eltűnt',len(set(A)-set(B)))
rows=[[s,'',C255[s][1]] for s in C255]
def tabl(t):
    open(S+'/t.tsv','w',encoding='utf-8',newline='').write(t); return L.betolt(S+'/t.tsv')
for nev in V:
    if nev[0] in 'HTV' and '652' not in nev:
        J={s:r for s,r in tabl(V[nev][1]).items() if s in C255}
        t=L.alkalmaz(rows,0,2,J)[0]; t2=L.alkalmaz(t,0,2,J)[0]; t3=L.alkalmaz(t2,0,2,J)[0]
        print(nev,'| csak a 255: javítósor',len(J),'eltérő 1./2./3. alkalmazás után',[sum(a!=b for a,b in zip(rows,x)) for x in (t,t2,t3)])
m={p[0]:p[2] for p in (x.split('\t') for x in V['H 255 beírva, új hash'][0].split('\n')[1:] if x)}
print('a csere másodszor: régi szöveg a beírt cellában még áll:',sum(m[s]==C255[s][0] for s in C255),'/255')
# nyers olvasók: a régi és az új cella
e=[(s,E.lsj_fej_zarojel(C255[s][0]),E.lsj_fej_zarojel(C255[s][1])) for s in C255]
print('szo_eredet zárójel: változik',sum(a!=b for _,a,b in e),'| van régi/új',sum(bool(a) for _,a,b in e),sum(bool(b) for _,a,b in e))
print('  zárójel változik:',' '.join(s for s,a,b in e if a!=b))
print('lsj_csonk régi/új',sum(bool(LG.LSJ_CSONK_RE.match(C255[s][0].strip())) for s in C255),sum(bool(LG.LSJ_CSONK_RE.match(C255[s][1].strip())) for s in C255))
# keszit: szimulált Perseus-bemenet a javítótábla saját 292 sorából (az XML nincs a gépen)
ent={}
for s,r in j0.items():
    ks,azs=r['perseus_kulcs'].split(';'),r['perseus_azonosito'].split(';')
    for i,(k,a) in enumerate(zip(ks,azs)):
        if not k: continue
        f,i_=a.split('#'); ent.setdefault((f,i_),{'file':'grc.lsj.perseus-%s.xml'%f,'id':i_,'key':k,'key_uni':L.beta_unicode(re.sub(r'\d+$','',k)),'text':r['szoveg']})
L.perseus_beolvas=lambda m:list(ent.values())
for nev in ('A mai','H 255 beírva, új hash','T 255 beírva, 255 sor törölve'):
    n,j=V[nev]; open(R+'/konkordancia/LSJ_teljes.tsv','w',encoding='utf-8',newline='').write(n)
    k={x[0]:x for x in L.keszit('-','x',R)}; J=tabl(j)
    print(nev,'| keszit sor',len(k),'a táblában nem szereplő',len(set(k)-set(J)),'| hash egyezik',sum(k[s][3]==J[s]['modul_hash'] for s in J if s in k),'/',len(J),'| típus egyezik',sum(k[s][1]==J[s]['tipus'] for s in J if s in k))
