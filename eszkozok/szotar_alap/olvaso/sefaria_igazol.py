"""Leletek gépi összevetése a Sefaria-BDB helyi archívumával: sefaria_igazol.py <leletek.tsv> <bdb_jp_sefaria.tsv> <api> <ki.tsv>"""
import sys,json,os,re,collections,unicodedata,html,random
sys.stdout.reconfigure(encoding='utf-8')
L,TB,API,KI=sys.argv[1:5]
def t(f):
    s=[x for x in open(f,encoding='utf-8',newline='').read().split('\n') if x and x[0]!='#'];h=s[0].split('\t');return [dict(zip(h,x.split('\t'))) for x in s[1:]]
rid=collections.defaultdict(set)
for r in t(TB):
    if r['sefaria_rid']: rid[r['strong']].add(r['sefaria_rid'])
def szov(o):
    if isinstance(o,dict): return ' '.join(szov(v) for k,v in o.items() if k in('senses','definition','headword','morphology','num','content','pre_num','plural_form','all_cited','form') )
    if isinstance(o,list): return ' '.join(map(szov,o))
    return str(o) if o is not None else ''
E={}; per=collections.defaultdict(list)
for f in os.listdir(API):
    try: J=json.load(open(os.path.join(API,f),encoding='utf-8'))
    except Exception: continue
    for e in J if isinstance(J,list) else []:
        if str(e.get('parent_lexicon','')).startswith('BDB') and 'Augmented' not in e['parent_lexicon'] and e.get('rid') and e['rid'] not in E:
            E[e['rid']]=re.sub(r'<[^>]+>','',html.unescape(str(e.get('headword',''))+' '+szov(e.get('content'))))
def nr(s,pont):
    s=unicodedata.normalize('NFKD',s); o=[]
    for c in s:
        if c in '\u05be-\u2013\u2014\u05bf': c=' '
        if unicodedata.combining(c):
            if pont and '\u05b0'<=c<='\u05c2' and c!='\u05bd': o.append(c)
            continue
        if c in '\u200e\u200f': continue
        o.append(c.lower())
    return re.sub(r'\s+',' ',''.join(o)).strip(' ,.;:()')
cache={}
def van(st,x,p):
    if (st,p) not in cache: cache[st,p]=' | '.join(nr(E[r],p) for r in sorted(rid[st]) if r in E)
    x=nr(x,p); w=cache[st,p]
    return bool(x) and re.search(r'(?<![\w\u05f3])'+re.escape(x)+r'(?![\w\u05f3])',w) is not None
S=t(L); c=collections.defaultdict(collections.Counter); out=[]
for r in S:
    st,a,b=r['strong'],r['idezet'],r['javitas']
    if not any(q in E for q in rid[st]): al='nincs_szocikk'
    elif not b: al='nincs_javaslat'
    else:
        if r['fajta']=='igehely':
            fa,fb=re.findall(r'\d+:\d+',a),re.findall(r'\d+:\d+',b); da=[x for x in fa if x not in fb]; db=[x for x in fb if x not in fa]
            a,b=(da[0],db[0]) if da and db else (a,b)
        p=nr(a,False)==nr(b,False)
        if p and nr(a,True)==nr(b,True): al='csak_jel_vagy_koz'
        else: al={(0,1):'igazolt',(1,1):'mindketto',(1,0):'regi_all',(0,0):'nincs_tanu'}[van(st,a,p),van(st,b,p)]
    c[r['fajta']][al]+=1; c['ÖSSZES'][al]+=1; out.append((r,al))
open(KI,'w',encoding='utf-8',newline='').write('# proveniencia: scope=leletek.tsv | forras=Sefaria-BDB helyi archívum, gépi összevetés szócikkszinten | ts=2026-12-30\nid\tallapot\n'+''.join(f"{r['id']}\t{a}\n" for r,a in out))
print('Sefaria-szócikk',len(E)); [print(k,sum(v.values()),dict(v.most_common())) for k,v in c.items()]
random.seed(4)
for al in('igazolt','regi_all'):
    print('==',al); [print('  ',r['strong'],r['sorszam'],r['fajta'],'|',r['idezet'][:45],'->',r['javitas'][:45]) for r,_ in random.sample([x for x in out if x[1]==al],10)]
