"""Leletek helyhez kötött összevetése a Sefaria-BDB helyi archívumával: helyhez_kot.py <W> <api> <ki.tsv>"""
import sys,json,os,re,collections,unicodedata,html,glob,hashlib
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')

def t(f):
    s=[x for x in open(f,encoding='utf-8',newline='').read().split('\n') if x and x[0]!='#'];h=s[0].split('\t');return [dict(zip(h,x.split('\t'))) for x in s[1:]]

# Sefaria-szöveg: a sefaria_igazol.py kinyerése, azzal az eltéréssel, hogy a num/form a saját szöveg elé kerül, és az all_cited (logikai érték) kimarad
def szov(o):
    if isinstance(o,dict): return ' '.join(szov(o[k]) for k in('pre_num','num','form','headword','morphology','definition','content','senses','plural_form') if k in o)
    if isinstance(o,list): return ' '.join(map(szov,o))
    return str(o) if o is not None else ''

TOK=re.compile(r'\d+|(?:[^\W\d_]|[\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7\u05f3\u0300-\u036f\u200e\u200f])+')
# könyvnevek (kis-nagybetű számít) és a cella kibontott rövidítései: mindkét oldalon ugyanarra a kanonikus alakra
KONYV={'Gen':'Gn','Exod':'Ex','Lev':'Lv','Num':'Nu','Deut':'Dt','Josh':'Jos','Judg':'Ju','Sam':'S','Kin':'K','Kgs':'K','Ki':'K','Isa':'Is','Jer':'Je','Ezek':'Ez',
 'Hos':'Ho','Hosea':'Ho','Joel':'Jo','Amos':'Am','Obad':'Ob','Obadiah':'Ob','Jonah':'Jon','Mic':'Mi','Micah':'Mi','Nah':'Na','Nahum':'Na','Hab':'Hb','Zeph':'Zp','Hag':'Hg','Zech':'Zc','Mal':'Ml',
 'Psa':'ψ','Prov':'Pr','Job':'Jb','Song':'Ct','Ruth':'Ru','Lam':'La','Eccl':'Ec','Esth':'Est','Dan':'Dn','Ezra':'Ezr','Neh':'Ne','Chr':'Ch'}
SZIN=dict(x.split(':') for x in ('cf:compare impf:imperfect pf:perfect pt:participle inf:infinitive imv:imperative cstr:construct abs:absolute sf:suffix pl:plural sg:singular '
 'acc:accusative fig:figurative vb:verb m:masculine f:feminine pers:person subj:subject obj:object sim:simile prob:probably dub:dubious appar:apparently poet:poetry '
 'lit:literally om:omitted opp:opposed loc:location infr:below supr:above heb:hebrew ph:phoenician sab:sabean palm:palmyrene consec:consecutive denom:denominative adj:adjective '
 'adv:adverb coll:collective specif:specifically orig:originally art:article pass:passive act:active subst:substantive cogn:congnate foll:following metaph:metaphor mod:modern '
 'emph:emphatic deriv:derivatives prep:preposition see:v verse:v vv:v t:times').split())
TOBB={'sq':'followed by','ms':'masculine singular','mpl':'masculine plural','fs':'feminine singular','fpl':'feminine plural','nh':'late hebrew','bh':'biblical hebrew','pr':'proper name'}

def tok(s,pont):
    """(kanonikus szó, kezdet, vég) lista a nyers szövegből"""
    ki=[]
    for m in TOK.finditer(s):
        w=''.join(c for c in unicodedata.normalize('NFKD',m.group().replace('\u05ba','\u05b9')) if c not in '\u200e\u200f' and (not unicodedata.combining(c) or (pont and '\u05b0'<=c<='\u05c2' and c!='\u05bd')))
        if not w: continue
        w=KONYV.get(w,w).lower(); w=SZIN.get(w,w)
        for y in TOBB.get(w,w).split(): ki.append((y,m.start(),m.end()))
    return ki
def szavak(s,pont): return [x[0] for x in tok(s,pont)]

def sefaria(api):
    E={}
    for f in sorted(glob.glob(os.path.join(api,'*.json'))):
        try: J=json.load(open(f,encoding='utf-8'))
        except Exception: continue
        for e in J if isinstance(J,list) else []:
            p=str(e.get('parent_lexicon',''))
            if p.startswith('BDB') and 'Augmented' not in p and e.get('rid') and e['rid'] not in E:
                E[e['rid']]=e
    return E
def szoveg(e): return re.sub(r'<[^>]+>','',html.unescape(str(e.get('headword',''))+' '+szov(e.get('content'))))
def cimalak(s): return ''.join(c for c in unicodedata.normalize('NFKD',s.replace('\u05ba','\u05b9')) if '\u05d0'<=c<='\u05ea' or ('\u05b0'<=c<='\u05c2' and c not in '\u05bd\u05be\u05bf\u05c0'))

def parosito(W,E):
    """strong -> (mód, rid-lista)"""
    mai=collections.defaultdict(set)
    for r in t(W+'/adat/bdb_jp_sefaria.tsv'):
        if r['sefaria_rid'] in E: mai[r['strong']].add(r['sefaria_rid'])
    sn=collections.defaultdict(set); cim=collections.defaultdict(set)
    for rid,e in E.items():
        for n in e.get('strong_numbers') or []:
            if str(n).isdigit(): sn[f'H{int(n):04d}'].add(rid)
        for w in [e.get('headword','')]+[a.get('word','') if isinstance(a,dict) else str(a) for a in e.get('alt_headwords') or []]:
            k=cimalak(w)
            if k: cim[k].add(rid)
    lemma={r['Strong-szám']:r['Szótő'] for r in t(W+'/konkordancia/Strong_szotar.tsv')}
    def par(st):
        if mai.get(st): return 'rid',sorted(mai[st])
        if sn.get(st): return 'strong_numbers',sorted(sn[st])
        k=cimalak(lemma.get(st,''))
        if k and cim.get(k): return 'cimszo',sorted(cim[k])
        return 'nincs',[]
    return par

def helyben(cella,r):
    """a jelzés helye szóhatárig tágítva: (kezdet, vég, régi, új)"""
    k=int(r['kezdet']); v=k+int(r['hossz']); s,e=k,v
    while s>0 and not cella[s-1].isspace(): s-=1
    while e<len(cella) and not cella[e].isspace(): e+=1
    return s,e,cella[s:e],cella[s:k]+r['javitas']+cella[v:e]

class Kereso:
    """egy cellahely (régi, új szöveg) helyhez kötött állapota a megadott Sefaria-szócikkekben"""
    def __init__(self,E): self.E,self.cache=E,{}
    def seftok(self,rid,pont):
        if (rid,pont) not in self.cache:
            s=szoveg(self.E[rid]); T=tok(s,pont); self.cache[rid,pont]=(s,T,' '+' '.join(x[0] for x in T)+' ')
        return self.cache[rid,pont]
    def keres(self,rids,q,pont):
        if not q: return None
        q=' '+' '.join(q)+' '
        for rid in rids:
            s,T,j=self.seftok(rid,pont); p=j.find(q)
            if p>=0: return rid,j[:p].count(' '),len(q.split())
        return None
    def allapot(self,rids,cella,s,e,regi,uj):
        """(állapot, rid, idézet)"""
        pont=szavak(regi,False)==szavak(uj,False)
        a,b=szavak(regi,pont),szavak(uj,pont)
        if a==b: return 'csak_jel_vagy_koz','',''
        bal,jobb=szavak(cella[:s],pont)[-2:],szavak(cella[e:],pont)[:2]
        old={};new={}
        for nev,l,j in(('bal',bal,[]),('jobb',[],jobb)):
            if len(l+j)<2: continue
            old[nev]=self.keres(rids,l+a+j,pont); new[nev]=self.keres(rids,l+b+j,pont)
        jo=[n for n in new if new[n] and not old[n]]; rossz=[n for n in old if old[n] and not new[n]]
        if jo and rossz: al='ellentmondo'
        elif len(jo)==2: al='igazolt_ketoldali'
        elif jo: al='igazolt_egyoldali'
        elif rossz: al='regi_all_helyben'
        elif any(new.values()): al='mindketto'
        else: al='nincs_tanu_helyben'
        if not al.startswith('igazolt'): return al,'',''
        rid,p,n=new[jo[0]]; sz,T,_=self.seftok(rid,pont)
        k0=T[max(0,p-14)][1]; k1=T[min(len(T)-1,p+n+13)][2]
        return al,rid,re.sub(r'\s+',' ',sz[k0:k1])

def main(W,API,KI):
    E=sefaria(API); par=parosito(W,E)
    cel={(r['strong'],r['sorszam']):r['szoveg'] for r in t(W+'/adat/bdb_szakaszok.tsv')}
    L=t(W+'/naplok/SZOTAR_ALAP/olvaso/leletek.tsv')
    K=Kereso(E)
    out=[]; c=collections.Counter(); m=collections.Counter()
    for r in L:
        mod,rids=par(r['strong']); rid=''; idz=''
        cella=cel[r['strong'],r['sorszam']]
        assert hashlib.sha1(cella.encode()).hexdigest()[:12]==r['cella_sha1'],r['id']
        if not rids: al='nincs_szocikk'
        elif not r['javitas']: al='nincs_javaslat'
        elif r['hely'] not in('egyszer','kozelito'): al='nincs_hely'
        else:
            s,e,regi,uj=helyben(cella,r)
            al,rid,idz=K.allapot(rids,cella,s,e,regi,uj)
        c[al]+=1; m[mod]+=1
        out.append([r['id'],al,rid or '|'.join(rids[:6]),idz,mod])
    with open(KI,'w',encoding='utf-8',newline='') as g:
        g.write('# proveniencia: scope=leletek.tsv (18 192 jelzés), adat/bdb_szakaszok.tsv, adat/bdb_jp_sefaria.tsv, konkordancia/Strong_szotar.tsv | forras=Sefaria-BDB helyi archívum, helyhez kötött gépi összevetés (helyhez_kot.py) | ts=2026-12-30\n')
        g.write('id\tallapot\tsefaria_rid\tsefaria_idezet\tparositas\n')
        g.write(''.join('\t'.join(x)+'\n' for x in out))
    print('Sefaria-szócikk',len(E)); print('állapot',dict(c.most_common())); print('párosítás (jelzés)',dict(m))
    f=collections.defaultdict(collections.Counter)
    for r,o in zip(L,out):
        if o[1].startswith('igazolt'): f[r['fajta']][o[1]+('/'+r['hely'])]+=1
    for k,v in f.items(): print(k,dict(v))
    regi={x['id']:x['allapot'] for x in t(W+'/naplok/SZOTAR_ALAP/olvaso/sefaria_allapot.tsv')}
    print('régi nincs_szocikk',sum(v=='nincs_szocikk' for v in regi.values()),'ebből most párosítatlan',sum(regi[o[0]]=='nincs_szocikk' and o[4]=='nincs' for o in out))
    print('régi nincs_szocikk párosítás',dict(collections.Counter(o[4] for o in out if regi[o[0]]=='nincs_szocikk')))
    print('régi állapot -> új (igazoltak)',dict(collections.Counter(regi[o[0]] for o in out if o[1].startswith('igazolt'))))

if __name__=='__main__': main(*sys.argv[1:4])
