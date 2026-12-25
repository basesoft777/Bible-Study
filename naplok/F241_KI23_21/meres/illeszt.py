import re,sys,collections,json,difflib,time
sys.stdout.reconfigure(encoding='utf-8')
T0=time.time()
def t(f):
    s=[l.rstrip('\r').split('\t') for l in open('alap/'+f,encoding='utf-8',newline='').read().split('\n') if l and l[0]!='#']
    return [dict(zip(s[0],x)) for x in s[1:]]
en=t('bdb_szakaszok.tsv'); hu={(r['strong'],r['sorszam']):r for r in t('bdb_szakasz_hu.tsv')}
TOK=re.compile(r'\d+:\d+|[֐-׿יִ-ﭏ]+')
def tok(s):
    ki=[]
    for m in TOK.finditer(s):
        w=m.group(0)
        if not w[0].isdigit():
            w=re.sub('[^א-ת]','',w)
            if not w: continue
        ki.append((w,m.start()))
    return ki
bys=collections.OrderedDict()
for r in en: bys.setdefault(r['strong'],[]).append(r)
ki=[]
for st,rs in bys.items():
    A=[];B=[]
    for i,r in enumerate(rs):
        A+=[(w,i) for w,_ in tok(r['jel']+' '+r['szoveg'])]
        h=hu.get((st,r['sorszam']))
        if h: B+=[(w,i) for w,_ in tok(h['szoveg_hu'])]
    a=[w for w,_ in A];b=[w for w,_ in B]
    if a==b: blocks=[(0,0,len(a))]
    else: blocks=difflib.SequenceMatcher(None,a,b,False).get_matching_blocks()
    cs=collections.Counter()
    for x,y,n in blocks:
        for d in range(n):
            i,j=A[x+d][1],B[y+d][1]
            if i!=j: cs[(i,j)]+=1
    tot=collections.Counter(i for _,i in A)
    for (i,j),n in cs.items():
        gi=(rs[i]['bdb_id'],rs[i]['utvonal']); gj=(rs[j]['bdb_id'],rs[j]['utvonal'])
        ki.append(dict(st=st,i=rs[i]['sorszam'],j=rs[j]['sorszam'],n=n,tot=tot[i],azonos=gi==gj,gi=gi,gj=gj,kat=hu[(st,rs[i]['sorszam'])]['kategoria'],katj=hu[(st,rs[j]['sorszam'])]['kategoria'],ures=not hu[(st,rs[i]['sorszam'])]['szoveg_hu'].strip(),jelolo=rs[i]['jelolo']))
json.dump(ki,open('illeszt.json','w',encoding='utf-8'),ensure_ascii=False)
print('mp',round(time.time()-T0,1),'párok',len(ki))
for nev,f in (('azonos lap-szakasz',lambda x:x['azonos']),('MÁS lap-szakasz',lambda x:not x['azonos'])):
    s=[x for x in ki if f(x)]
    print('==',nev,'pár',len(s),'sor',len({(x['st'],x['i']) for x in s}),'strong',len({x['st'] for x in s}))
    print(collections.Counter((x['kat'],'üres' if x['ures'] else 'nem üres') for x in s))
s=[x for x in ki if not x['azonos']]
print('erős (>=2 jel):',len([x for x in s if x['n']>=2]))
for x in sorted(s,key=lambda x:-x['n'])[:45]: print(x['st'],x['i'],'->',x['j'],x['n'],'/',x['tot'],x['kat'],x['katj'],x['gi'],x['gj'])
print('négy lap szavai:')
for x in ki:
    if x['st'] in ('H2403','H7451','H7843','H8034'): print(x)
