import re,sys,json,collections
sys.stdout.reconfigure(encoding='utf-8')
def t(f):
    s=[l.rstrip('\r').split('\t') for l in open('alap/'+f,encoding='utf-8',newline='').read().split('\n') if l and l[0]!='#']; return [dict(zip(s[0],x)) for x in s[1:]]
en=t('bdb_szakaszok.tsv'); hu={(r['strong'],r['sorszam']):r for r in t('bdb_szakasz_hu.tsv')}
def nyit(s):  # (zároló nélküli nyitó, nyitó nélküli záró)
    n=z=0
    for c in s:
        if c=='(': n+=1
        elif c==')':
            if n: n-=1
            else: z+=1
    return n,z
W=lambda s:len(re.findall('[A-Za-z]{2,}',s))
csonk=re.compile(r'^\s*(?:\(?\d+\s?[a-z]?(?:[ ,]+[a-z])*|[a-z](?:,? [a-z])*|[IVX]+(?:\. ?\d*)?(?: [a-z0-9])?|(?:Qal|Niph`al|Pi`el|Pu`al|Hiph`il|Hoph`al|Hithp\w*`\w+|Pi)\b[^ ]*)')
al=collections.Counter(); sorok=[]
elozo=None
for r in en:
    if elozo and elozo['strong']==r['strong'] and elozo['bdb_id']==r['bdb_id'] and r['jelolo'] in('bekezdes','alcimszo'):
        h=hu[(r['strong'],r['sorszam'])]
        nyitva=nyit(elozo['szoveg'])[0]>0; zar=nyit(r['szoveg'])[1]>0
        ref=bool(re.search(r'(?:see|compare|below|above|and|&|√|under|from|as|[֐-׿׳]|\()\s*(?:also|especially|near)?[\s,;]*$',elozo['szoveg']))
        cs=bool(csonk.match(r['szoveg']))
        tip='álszakasz: a zárójel átnyúlik' if nyitva and zar else 'álszakasz: utalás száma/betűje a sor élén' if cs and ref else 'csonk a sor élén, utaló előzmény nélkül' if cs else 'egyéb'
        u='üres' if not h['szoveg_hu'].strip() else 'van magyar'
        al[(r['jelolo'],tip,u)]+=1; sorok.append((r['strong'],r['sorszam'],r['jelolo'],tip,u,elozo['szoveg'][-45:],r['szoveg'][:70]))
    elozo=r
for k,n in sorted(al.items(),key=lambda x:(x[0][2],-x[1])): print(n,k)
json.dump(sorok,open('alszakasz.json','w',encoding='utf-8'),ensure_ascii=False)
# páratlan zárójel: sorosan és lap-szakaszonként
s1=[k for k,r in hu.items() if any(nyit(r['szoveg_hu']))]
g=collections.OrderedDict()
for r in en: g.setdefault((r['strong'],r['bdb_id'],r['utvonal']),[]).append(hu[(r['strong'],r['sorszam'])]['szoveg_hu'])
s2=[k for k,v in g.items() if any(nyit(' '.join(v)))]
print('páratlan zárójel: sor',len(s1),'| lap-szakasz',len(s2))
import random; random.seed(3)
for tip in ('egyéb','csonk a sor élén, utaló előzmény nélkül'):
    s=[x for x in sorok if x[3]==tip and x[4]=='üres']; print('--',tip,len(s)); [print('  ',x) for x in random.sample(s,min(14,len(s)))]
