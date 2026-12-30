"""Vak minta az ítélőhöz: minta_epit.py <W> <api> <T> epit | szamol | kuld | allapot | begyujt"""
import sys,os,re,json,random,collections
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from helyhez_kot import t,tok,szavak,sefaria,szoveg,parosito,helyben

MAG=20261230; MODELL='claude-sonnet-5-6'; AR=(1,5); PLAFON=3.0; TETEL=32; MAXT=32000
FAJTAK=['egyeb','betucsere','szorend','rovidites_jel','kotojel','kodtoredek','kieses']
STEP=dict(x.split(':') for x in ('Gen:Gen Exod:Exo Lev:Lev Num:Num Deut:Deu Josh:Jos Judg:Jdg Ruth:Rut 1Sam:1Sa 2Sam:2Sa 1Kin:1Ki 1Ki:1Ki 2Kin:2Ki 1Chr:1Ch 2Chr:2Ch Ezra:Ezr Neh:Neh Est:Est Job:Job '
 'Psa:Psa Psalm:Psa Prov:Pro Eccl:Ecc Song:Sng Cant:Sng Isa:Isa Jer:Jer Lam:Lam Ezek:Ezk Dan:Dan Hosea:Hos Joel:Jol Amos:Amo Obad:Oba Jonah:Jon Micah:Mic Nahum:Nam Hab:Hab Zeph:Zep Hag:Hag Zech:Zec Mal:Mal').split())
HEB=re.compile('[\u05d0-\u05ea]')
CSERE={'ד':'ר','ר':'ד','ה':'ח','ח':'ה','ב':'כ','כ':'ב','ו':'י','י':'ו','ם':'ס','ס':'ם','ג':'נ','נ':'ג','ת':'ח','ע':'צ','צ':'ע','מ':'ט','ט':'מ'}
LAT={'e':'c','c':'e','n':'u','u':'n','h':'b','b':'h','l':'i','i':'l','a':'o','o':'a','r':'v','t':'f','s':'z','m':'n','d':'b'}

UTASITAS="""A Brown–Driver–Briggs héber–angol szótár digitális szövegének egyes helyeit vizsgálod. A digitális szöveg gépi átvételből származik, sérülések lehetnek benne.
Minden tételnél kapsz:
- <cella>: a szótári szöveg részlete, a vizsgált hely helyén ⟦HELY⟧ jellel;
- <A> és <B>: két szövegváltozat, amely a ⟦HELY⟧ helyére kerülhet;
- <sefaria>: a Sefaria digitális BDB-jének részlete ugyanerről a helyről (más rövidítésekkel). Ez is gépi átvétel, tévedhet, nem mérce;
- <tahot> (ha van): a közelben álló igehely héber szövege (TAHOT). Héber alaknál ez erősebb bizonyíték a Sefariánál. Figyelj arra, hogy a szótár címszót vagy ragozott alakot is idézhet, rövidíthet, és az igehely verseinek számozása eltérhet.
Kérdés: melyik a helyes szótári szöveg? Válaszok:
"A" = az A a helyes, a B hibás; "B" = a B a helyes, az A hibás; "mindketto" = mindkettő elfogadható; "egyik_sem" = egyik sem helyes (ekkor a "kozelebb" mezőben add meg, melyik áll közelebb a helyeshez: "A" vagy "B"); "nem_eldontheto" = a rendelkezésre álló adatból nem eldönthető.
Minden tételt külön, betűre pontosan vizsgálj (betűk, pontozás, szórend, írásjelek).
Válasz: kizárólag egy JSON-tömb, magyarázat és kódkerítés nélkül, minden tételhez egy elemmel:
[{"id":"…","itelet":"A|B|mindketto|egyik_sem|nem_eldontheto","kozelebb":"A|B|","indok":"egy rövid mondat"}]"""

def ront(s,rng):
    """egy betű- vagy szócsere; None, ha nem lehet"""
    w=s.split(' ')
    parok=[i for i in range(len(w)-1) if w[i]!=w[i+1] and bool(HEB.search(w[i]))==bool(HEB.search(w[i+1])) and len(w[i])>1 and len(w[i+1])>1]
    if parok and rng.random()<0.5:
        i=rng.choice(parok); w[i],w[i+1]=w[i+1],w[i]; return ' '.join(w)
    tab=CSERE if HEB.search(s) else LAT
    h=[i for i,c in enumerate(s) if c in tab]
    if not h: return None
    i=rng.choice(h); return s[:i]+tab[s[i]]+s[i+1:]

class Tahot:
    def __init__(self,W):
        hu={l.split('\t')[0]:l.split('\t')[1] for l in open(W+'/konkordancia/Konyv_normalizalo_tabla.tsv',encoding='utf-8').read().split('\n')[1:] if l}
        self.hu={k:hu[v] for k,v in STEP.items()}
        self.v=collections.defaultdict(list)
        for l in open(W+'/konkordancia/TAHOT_kivonat.tsv',encoding='utf-8').read().split('\n')[1:]:
            c=l.split('\t')
            if len(c)>2: self.v[c[0]].append((c[1],c[2]))
    def vers(self,k):
        ki=''; elozo=''
        for st,a in self.v.get(k,[]):
            m=re.match(r'H9(\d{3})',st); n=int(m.group(1)) if m else 0
            tapad=(1<=int(elozo or 0)<=13) or n>=14
            ki+=('' if tapad or not ki else ' ')+a; elozo=str(n)
        return ki
    def kozeli(self,cella,s,e):
        konyv=None; h=[]
        for m in re.finditer(r'(?:\b((?:[1-3] ?)?[A-Z][a-z]+)\.? )?\b(\d+):(\d+)',cella):
            if m.group(1): konyv=self.hu.get(m.group(1).replace(' ',''))
            if konyv: h.append((m.start(),m.end(),f'{konyv} {int(m.group(2))}:{int(m.group(3))}'))
        ut=[x for x in h if x[0]>=s and x[0]-e<=120] or [x for x in reversed(h) if x[1]<=s and s-x[1]<=120]
        for x in ut[:1]:
            v=self.vers(x[2])
            if v: return f'{x[2]}: {v}'
        return ''

def epit(W,API,T):
    rng=random.Random(MAG); os.makedirs(T,exist_ok=True)
    L={r['id']:r for r in t(W+'/naplok/SZOTAR_ALAP/olvaso/leletek.tsv')}
    H={r['id']:r for r in t(W+'/naplok/SZOTAR_ALAP/olvaso/helyhez_kotott.tsv')}
    cel={(r['strong'],r['sorszam']):r['szoveg'] for r in t(W+'/adat/bdb_szakaszok.tsv')}
    medence=collections.defaultdict(list)
    for i in sorted(H):
        if H[i]['allapot'].startswith('igazolt') and L[i]['hely']=='egyszer' and L[i]['fajta']!='igehely': medence[L[i]['fajta']].append(i)
    tahot=Tahot(W); tetelek=[]
    def tetel(csoport,fajta,lid,strong,sorszam,cella,s,e,mai,uj,sef):
        heber=HEB.search(mai+uj)
        tetelek.append(dict(csoport=csoport,fajta=fajta,lelet=lid,strong=strong,sorszam=sorszam,mai=mai,uj=uj,
            cella=cella[max(0,s-150):s]+'⟦HELY⟧'+cella[e:e+150],sefaria=sef,tahot=tahot.kozeli(cella,s,e) if heber else ''))
    def lelet(i,csoport,uj_csere=None):
        r=L[i]; c=cel[r['strong'],r['sorszam']]; s,e,mai,uj=helyben(c,r)
        tetel(csoport,r['fajta'],i,r['strong'],r['sorszam'],c,s,e,mai,uj_csere or uj,H[i]['sefaria_idezet'])
    hasznalt=set()
    for f in FAJTAK:
        v=medence[f] if f=='kieses' else rng.sample(medence[f],min(60,len(medence[f])))
        print(f,'medence',len(medence[f]),'mintába',len(v)); hasznalt.update(v)
        for i in v: lelet(i,'minta')
    # csali (a): a javasolt alak elrontva
    maradek=[i for f in FAJTAK for i in medence[f] if i not in hasznalt]; rng.shuffle(maradek); n=0
    for i in maradek:
        if n==20: break
        r=L[i]; c=cel[r['strong'],r['sorszam']]; s,e,mai,uj=helyben(c,r)
        rossz=ront(uj,rng)
        if not rossz or szavak(rossz,True) in(szavak(uj,True),szavak(mai,True)): continue
        lelet(i,'csali_a',rossz); n+=1
    # csali (b): ma jó, a Sefariával betűre egyező hely elrontott „javítással”
    E=sefaria(API); par=parosito(W,E); jelzett={(r['strong'],r['sorszam']) for r in L.values()}
    kulcsok=sorted(k for k in cel if k not in jelzett and len(cel[k])>120); rng.shuffle(kulcsok); cache={}; kell={True:12,False:8}
    for k in kulcsok:
        if not any(kell.values()): break
        rids=par(k[0])[1]
        if not rids: continue
        c=cel[k]; w=[m.span() for m in re.finditer(r'\S+',c)]
        if len(w)<8: continue
        for _ in range(12):
            db=rng.choice((1,2)); i=rng.randrange(2,len(w)-db-2); s,e=w[i][0],w[i+db-1][1]; mai=c[s:e]; heb=bool(HEB.search(mai))
            if not kell[heb] or len(mai)<4 or '[' in mai or (not heb and not re.search('[a-z]{4}',mai)): continue
            a=szavak(mai,True); bal=szavak(c[:s],True)[-2:]; jobb=szavak(c[e:],True)[:2]
            if not a or len(bal)<2 or len(jobb)<2: continue
            q=' '+' '.join(bal+a+jobb)+' '; talalt=None
            for rid in rids:
                if rid not in cache: T_=tok(szoveg(E[rid]),True); cache[rid]=(szoveg(E[rid]),T_,' '+' '.join(x[0] for x in T_)+' ')
                sz,T_,j=cache[rid]; p=j.find(q)
                if p>=0:
                    p=j[:p].count(' '); nq=len(q.split()); talalt=re.sub(r'\s+',' ',sz[T_[max(0,p-12)][1]:T_[min(len(T_)-1,p+nq+11)][2]]); break
            if talalt is None: continue
            rossz=ront(mai,rng)
            if not rossz or szavak(rossz,True)==a: continue
            tetel('csali_b','',f'{k[0]}/{k[1]}',k[0],k[1],c,s,e,mai,rossz,talalt); kell[heb]-=1; break
    rng.shuffle(tetelek)
    for n,x in enumerate(tetelek,1):
        x['tid']=f'T{n:03d}'; x['uj_betu']=rng.choice('AB')
    json.dump(tetelek,open(T+'/tetelek.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    ker=[]
    for j in range(0,len(tetelek),TETEL):
        r=[]
        for x in tetelek[j:j+TETEL]:
            A,B=(x['uj'],x['mai']) if x['uj_betu']=='A' else (x['mai'],x['uj'])
            r.append(f'<tetel id="{x["tid"]}">\n<cella>{x["cella"]}</cella>\n<A>{A}</A>\n<B>{B}</B>\n<sefaria>{x["sefaria"]}</sefaria>\n'+(f'<tahot>{x["tahot"]}</tahot>\n' if x['tahot'] else '')+'</tetel>')
        ker.append({'id':f'minta-{len(ker):03d}','szoveg':'\n'.join(r)})
    json.dump(ker,open(T+'/keresek.json','w',encoding='utf-8'),ensure_ascii=False)
    print('tételek',len(tetelek),dict(collections.Counter(x['csoport'] for x in tetelek)),'kérés',len(ker),'tahot-verssel',sum(bool(x['tahot']) for x in tetelek))

def api_hivas(met,ut,**k):
    import requests
    H={'x-api-key':os.environ['PARDES_API'],'anthropic-version':'2023-06-01','content-type':'application/json'}
    r=requests.request(met,ut if ut.startswith('http') else 'https://api.anthropic.com/v1/messages'+ut,headers=H,timeout=600,**k)
    if r.status_code!=200: print('API-hiba',r.status_code,r.text[:400]); sys.exit(4)
    return r

def halozat(T,p):
    ker=json.load(open(T+'/keresek.json',encoding='utf-8')); B=T+'/batchek.tsv'
    torzs=lambda x:{'model':MODELL,'system':UTASITAS,'messages':[{'role':'user','content':x['szoveg']}]}
    if p in('szamol','kuld'):
        b=sum(api_hivas('POST','/count_tokens',json=torzs(x)).json()['input_tokens'] for x in ker)
        rossz=(b*AR[0]+len(ker)*MAXT*AR[1])/1e6
        print('bemenet',b,'token | legrosszabb eset (minden kérés 32000 kimenet)',f'{rossz:.3f} USD | plafon {PLAFON}')
        if rossz>PLAFON: print('PLAFON'); sys.exit(3)
        if p=='kuld':
            if os.path.exists(B): print('már beküldve'); sys.exit(3)
            r=api_hivas('POST','/batches',json={'requests':[{'custom_id':x['id'],'params':dict(torzs(x),max_tokens=MAXT)} for x in ker]}).json()
            open(B,'w').write(r['id']+'\n'); print('beküldve',r['id'])
        return
    i=open(B).read().split()[0]; r=api_hivas('GET','/batches/'+i).json(); print(r['processing_status'],r['request_counts'])
    if p=='begyujt' and r['processing_status']=='ended':
        x=api_hivas('GET',r['results_url']).content.decode('utf-8'); open(T+'/valasz.jsonl','w',encoding='utf-8',newline='').write(x); print('mentve')
    sys.exit(0 if r['processing_status']=='ended' else 9)

if __name__=='__main__':
    W,API,T,p=sys.argv[1:5]
    epit(W,API,T) if p=='epit' else halozat(T,p)
