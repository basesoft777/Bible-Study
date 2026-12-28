import sys,re,pickle,collections
sys.stdout.reconfigure(encoding='utf-8'); S=sys.argv[1]
ki=pickle.load(open(S+'/el9/disp.pkl','rb')); 
def tsv(p):
    r=[x.rstrip('\r').split('\t') for x in open(p,encoding='utf-8').read().split('\n') if x and not x.startswith('#')]
    return r[0],r[1:]
f,r=tsv('konkordancia/TAHOT_kivonat.tsv'); i,j=f.index('Igehely'),f.index('Strong-szám')
V=collections.defaultdict(set)
for x in r: V[x[i]]|=set(re.findall(r'H\d{4}',x[j]))
f,r=tsv('konkordancia/Karoli_versmegfeleltetes.tsv'); print(f)
a,b=f.index('igehely') if 'igehely' in f else 0,f.index('igehely_mt')
MT=collections.defaultdict(set)
for x in r: MT[x[b] or x[a]].add(x[a])
EN='Gen 1Móz Exod 2Móz Exo 2Móz Lev 3Móz Num 4Móz Deut 5Móz Deu 5Móz Josh Józs Judg Bír Ruth Ruth 1Sam 1Sám 2Sam 2Sám 1Kin 1Kir 2Kin 2Kir 1Chr 1Krón 2Chr 2Krón 1Chron 1Krón 2Chron 2Krón Ezra Ezsd Neh Neh Esth Eszt Est Eszt Job Jób Psa Zsolt Prov Péld Eccl Préd Song Én Isa Ézs Jer Jer Lam JSir Ezek Ez Dan Dán Hos Hós Joel Jóel Amos Ámós Obad Abd Jonah Jón Mic Mik Nah Náh Hab Hab Zeph Sof Hag Hag Zech Zak Mal Mal'.split()
E=dict(zip(EN[::2],EN[1::2])); E.update({'Psalm':'Zsolt','Psalms':'Zsolt','Isaiah':'Ézs','Ezekiel':'Ez','Esther':'Eszt','Genesis':'1Móz','Exodus':'2Móz','Leviticus':'3Móz','Numbers':'4Móz','Deuteronomy':'5Móz','Joshua':'Józs','Judges':'Bír','1Samuel':'1Sám','2Samuel':'2Sám','1Kings':'1Kir','2Kings':'2Kir','1Ki':'1Kir','2Ki':'2Kir','1Chronicles':'1Krón','2Chronicles':'2Krón','Proverbs':'Péld','Jeremiah':'Jer','Hosea':'Hós','Zechariah':'Zak','Ecclesiastes':'Préd','Daniel':'Dán','Micah':'Mik','Nehemiah':'Neh','Malachi':'Mal'}); K={k.split(' ')[0] for k in V}
P=re.compile(r'(?:([1-5]?\s?[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{1,14})\s+)?(\d+):(\d+)')
def refs(t):
    k=None; o=[]
    for m in P.finditer(t):
        g=m.group(1)
        if g:
            g=g.replace(' ',''); g=E.get(g,g)
            if g in K: k=g
        o.append((k,m.group(2)+':'+m.group(3)))
    return collections.Counter(o)
def jo(st,q):
    h='%s %s'%q if q[0] else ''
    return any(st in V.get(z,()) for z in {h}|MT.get(h,set()))
c=collections.Counter(); L=[]
for n,st,sz,x,y in ki:
    A,B=refs(x),refs(y)
    if A==B: continue
    ra=[q for q in (A-B).elements() if jo(st,q)]; rb=[q for q in (B-A).elements() if jo(st,q)]
    if len(ra)>len(rb): c[n,'romló cella']+=1; c[n,'romló hely']+=len(ra)-len(rb); L.append((n,st,sz,ra,[q for q in (B-A).elements()]))
    elif len(rb)>len(ra): c[n,'javuló cella']+=1; c[n,'javuló hely']+=len(rb)-len(ra)
print(dict(c)); 
for x in L: print(x)
pickle.dump(L,open(S+'/hiv_rom.pkl','wb'))
