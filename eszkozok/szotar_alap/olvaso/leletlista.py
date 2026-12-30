"""A Batch-válaszokból leletlista: leletlista.py <olvasás-mappa> <kimenet.tsv>"""
import sys,json,glob,collections,hashlib,unicodedata,re
sys.stdout.reconfigure(encoding='utf-8')
T,KI=sys.argv[1:3]
def t(f):
    s=[x for x in open(f,encoding='utf-8',newline='').read().split('\n') if x and x[0]!='#'];h=s[0].split('\t');return [dict(zip(h,x.split('\t'))) for x in s[1:]]
en={(r['strong'],int(r['sorszam'])):r['szoveg'] for r in t(T+'/allapot/6/bdb_szakaszok.tsv')}
hu={(r['strong'],int(r['sorszam'])):r['szoveg_hu'] for r in t(T+'/allapot/6/bdb_szakasz_hu.tsv')}
def norm(s):
    ki,hely=[],[]
    for i,c in enumerate(s):
        for d in unicodedata.normalize('NFKD',c):
            if unicodedata.combining(d) or d.isspace() or d in '\u200e\u200f\u05f3\u05be-,.;': continue
            ki.append(d.lower()[0]); hely.append(i)
    return ''.join(ki),hely
c=collections.Counter(); f=collections.Counter(); h2=collections.Counter(); S=[]; rossz=[]; ism=set()
for d in('tized','teljes'):
    for fn in glob.glob(f'{T}/{d}/msgbatch*.jsonl'):
        for x in open(fn,encoding='utf-8').read().split('\n'):
            if not x: continue
            q=json.loads(x)
            if q['result']['type']!='succeeded': rossz.append((d,q['custom_id'],q['result']['type'])); continue
            m=q['result']['message']; s=''.join(z.get('text','') for z in m['content'])
            try: J=json.loads(s[s.index('['):s.rindex(']')+1])
            except Exception: rossz.append((d,q['custom_id'],m['stop_reason'])); continue
            for o in J:
                try: a,n=o['id'].split('/'); k=(a,int(n)); e=en[k]
                except Exception: c['ismeretlen szakasz']+=1; continue
                for h in o['hibak']:
                    i=str(h.get('idezet') or ''); jav=str(h.get('javitas') or ''); fa=str(h.get('fajta'))
                    db=e.count(i) if i else 0; kez,ho='',''
                    if db==1: al='egyszer'; kez,ho=e.find(i),len(i)
                    elif db>1: al='tobbszor'
                    else:
                        al='nincs'; N,H=norm(e); ni=norm(i)[0]
                        if len(ni)>1 and N.count(ni)==1: p=N.find(ni); al='kozelito'; kez=H[p]; ho=H[p+len(ni)-1]+1-kez
                    if (k,i,jav,fa) in ism: c['ismételt']+=1; continue
                    ism.add((k,i,jav,fa)); c[al]+=1; f[fa]+=1; hi=int(bool(i) and i in hu[k])
                    if al!='nincs': h2['hu is' if hi else 'hu nem']+=1
                    S.append([a,str(n),fa,str(h.get('biztos') or ''),al,str(kez),str(ho),re.sub(r'[\t\r\n]',' ',i),re.sub(r'[\t\r\n]',' ',jav),str(hi),hashlib.sha1(e.encode()).hexdigest()[:12]])
S.sort(key=lambda r:(r[0],int(r[1]),int(r[5] or -1),r[7],r[8]))
with open(KI,'w',encoding='utf-8',newline='') as g:
    g.write('# proveniencia: scope=mai angol BDB, minden 3 karakternél hosszabb szakasz | forras=claude-opus-5-6 Batch-olvasás, bemenet adat/bdb_szakaszok.tsv @2fbfe6175; ellenőrizetlen modelljelzés | ts=2026-12-30\n')
    g.write('\t'.join(['id','strong','sorszam','fajta','biztos','hely','kezdet','hossz','idezet','javitas','magyarban_is','cella_sha1'])+'\n')
    for i,r in enumerate(S,1): g.write(f'L{i:05d}\t'+'\t'.join(r)+'\n')
print('lelet',len(S),'szakasz',len({(r[0],r[1]) for r in S}),'szócikk',len({r[0] for r in S}),'| hely',dict(c),'| magyar',dict(h2)); print(f.most_common()); print('javítás nélkül',sum(not r[8] for r in S),'| hiányzó kérés',len(rossz),rossz[:6])
