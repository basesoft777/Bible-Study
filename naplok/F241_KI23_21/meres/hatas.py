import json,re,sys,collections,subprocess,os,time
sys.stdout.reconfigure(encoding='utf-8')
W='D:/Claude/Bible-Study/f241-ki23-21-szakaszolo/'; S='D:/Claude/scratch/kapitany-fb3b42c6/szakaszolo/'
sys.path[:0]=[W+'eszkozok/bdb_jelolt',W+'eszkozok']
import hu_illeszt as H
V=[(tuple(k),o,v) for k,o,v in json.load(open(S+'vegso.json',encoding='utf-8'))]
M={(k[0],int(k[1])) for k,o,v in V if v=='hamis'}
elso={}
for s,n in M: elso[s]=min(n,elso.get(s,9999))
fog=set()   # a befogadó sor
for s,n in M:
    j=n-1
    while (s,j) in M: j-=1
    fog.add((s,j))
A=M|fog
osszes=H.tabla_sorok(H.TABLA)
sh=[r for r in osszes if r['strong'] in elso and int(r['sorszam'])>=elso[r['strong']]]
print('hamis sor',len(M),'szó',len(elso),'befogadó sor',len(fog),'| (b) átszámozódó, megmaradó sor:',len(sh)-len(M))
def git(*a,**k): return subprocess.run(['git','-C',W,*a],capture_output=True).stdout
RX1=re.compile(r'strong=(H\d+[a-z]?)[|;,]\s*sorszam=(\d+)'); RX2=re.compile(r'\b(H\d{4}[a-z]?)(?:[|:/ ]+)(?:sz\.? ?)(\d+)\b')
def pad(s):
    m=re.match(r'H0*(\d+)([a-z]?)$',s); return 'H%04d%s'%(int(m.group(1)),m.group(2)) if m else s
def olvas(ut,ref):
    if ref: return git('show',ref+':'+ut).decode('utf-8','replace')
    return open(W+ut,encoding='utf-8',errors='replace').read()
def mer(ut,ref=None):
    t=olvas(ut,ref); a=b=ossz=0; fej=None; ist=isz=None
    vj='vers_jelentes' in ut or 'jp_sefaria' in ut
    for l in t.split('\n'):
        if not l.strip(): continue
        ks=set()
        if ut.endswith('.tsv') and not l.startswith('#'):
            m=l.rstrip('\r').split('\t')
            if fej is None:
                fej=m; ist=fej.index('strong') if 'strong' in fej else None
                for n in ('szakasz_sorszam','sorszam','sz','jelentes_szam','kulcs'):
                    if n in fej and not (n=='sorszam' and vj): isz=fej.index(n); break
                iszot=fej.index('szotar') if 'szotar' in fej else None
                continue
            if ist is not None and isz is not None and len(m)>max(ist,isz) and m[ist].startswith('H') and (iszot is None or m[iszot]=='BDB'):
                z=re.match(r'(?:sz)?(\d+)$',m[isz])
                if z: ks.add((pad(m[ist]),int(z.group(1))))
        if 'H' in l:
            for r in (RX1,RX2):
                for x in r.finditer(l): ks.add((pad(x.group(1)),int(x.group(2))))
        if ks:
            ossz+=1; a+=any(k in A for k in ks); b+=any(k in A or (k[0] in elso and k[1]>=elso[k[0]]) for k in ks)
    return ossz,a,b
fl=[f for f in git('ls-files','adat','naplok','eszkozok','konkordancia').decode().split('\n') if f.endswith(('.tsv','.py','.json')) and 'lexikonok_nyers' not in f and os.path.getsize(W+f)<120e6]
cs=collections.OrderedDict(); T=time.time()
for f in fl:
    if re.search(r'konkordancia/(TAHOT|TAGNT|Macula|macula)',f): continue
    t1=time.time(); r=mer(f)
    if time.time()-t1>3: print('lassú',f,round(time.time()-t1),flush=True)
    if r[1] or r[2]:
        g=f if f.startswith('adat/') else '/'.join(f.split('/')[:3 if f.startswith('naplok/BEOLV') else 2]) if not f.startswith('eszkozok') else f
        x=cs.setdefault(g,[0,0,0,0]); x[0]+=1; x[1]+=r[0]; x[2]+=r[1]; x[3]+=r[2]
print('mp',round(time.time()-T,1))
print('fájl(csoport) | fájl | hivatkozó sor | (a) érintett | (b) érintett')
for g,x in sorted(cs.items(),key=lambda y:-y[1][3])[:75]: print(g,'|',*x)
print('összesen naplók:',[sum(x[i] for g,x in cs.items() if g.startswith('naplok')) for i in range(4)],'kód/teszt:',[sum(x[i] for g,x in cs.items() if g.startswith('eszkozok')) for i in range(4)])
for ref,uts in (('origin/claude/f241-ki23-5-szal',['naplok/BEOLVASZTAS/bdb_igehely/csere/ki23_5.tsv','naplok/BEOLVASZTAS/bdb_igehely/valtozas.tsv','naplok/BEOLVASZTAS/bdb_igehely/nyitott.tsv']),('origin/claude/f241-ki23-7-elokeszites',['naplok/BEOLVASZTAS/bdb_jel/jel_valtozasok.tsv','naplok/BEOLVASZTAS/bdb_jel/jel_nyitott.tsv','naplok/BEOLVASZTAS/bdb_jel/belso_fejek.tsv','naplok/BEOLVASZTAS/bdb_jel/atvaltas_tabla.tsv','naplok/BEOLVASZTAS/bdb_jel/kivetelek.tsv'])):
    for u in uts: print(ref[-22:],u.split('/')[-1],mer(u,ref),'| fej:',next(l for l in olvas(u,ref).split('\n') if l and l[0]!='#')[:120])
# a magyar oldal: a 102 cella szavainak átfedése a KI23.5 fordítássoraival
L=H.tabla_sorok(W+'naplok/F241_KI23_21/hatar_lista.tsv'); sz={r['strong'] for r in L}
k5=[l.split('\t') for l in olvas('naplok/BEOLVASZTAS/bdb_igehely/csere/ki23_5.tsv','origin/claude/f241-ki23-5-szal').split('\n') if l.startswith('adat/')]
f5=[x for x in k5 if x[0]=='adat/forditasok.tsv' and any(pad(m) in sz for m in re.findall(r'H\d+',x[1]))]; e5=[x for x in k5 if x[0]=='adat/bdb_szakaszok.tsv' and re.search(r'H\d+',x[1]).group(0) in sz]
print('határlista: cella',len(L),'szó',len(sz),'| KI23.5 ugyanezeknek a szavaknak a sorain: fordítás',len(f5),'csere,',len({x[1] for x in f5}),'cella; angol',len(e5),'csere')
