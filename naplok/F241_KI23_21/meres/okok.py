import re,sys,collections,json
sys.stdout.reconfigure(encoding='utf-8')
def t(f):
    s=[l.rstrip('\r').split('\t') for l in open('alap/'+f,encoding='utf-8',newline='').read().split('\n') if l and l[0]!='#']
    return [dict(zip(s[0],x)) for x in s[1:]]
en=t('bdb_szakaszok.tsv'); hu={(r['strong'],r['sorszam']):r for r in t('bdb_szakasz_hu.tsv')}
print(len(en),len(hu), collections.Counter(r['kategoria'] for r in hu.values()))
elo={}; prev=None
for r in en:
    k=(r['strong'],r['sorszam']); elo[k]=prev if prev and prev['strong']==r['strong'] else None; prev=r
W=lambda s:len(re.findall('[A-Za-z]{2,}',s))
c=collections.Counter(); c8=collections.Counter(); pl=collections.defaultdict(list)
for r in en:
    k=(r['strong'],r['sorszam']); h=hu.get(k)
    if not h or h['szoveg_hu'].strip(): continue
    p=elo[k]; e=r['szoveg'].strip()
    if r['utvonal']=='cim': o='cím (a magyarja a fej elején)'
    elif h['kategoria']=='elakad': o='elakad'
    else:
        csonk=bool(re.match(r'^(?:[\(]?\d+\s?[a-z]?|[a-z]|[ivx]+|[A-Z][a-z]+`?[a-z]*)(?:[\).,;:]|\s|$)',e))
        nyit=p['szoveg'].count('(')>p['szoveg'].count(')')
        szoc=p['bdb_id']!=r['bdb_id']
        o='%s|%s|%s|%s'%(r['jelolo'],'másik szócikk' if szoc else 'azonos szócikk','azonos útvonal' if p['utvonal']==r['utvonal'] else 'más útvonal','csonk' if csonk else 'nem csonk')
    c[o]+=1; c8[o]+=W(e)>=8
    pl[o].append((k,p and p['szoveg'][-50:],e[:90],W(e)))
import random; random.seed(1)
for o,n in c.most_common():
    print('##',o,n,'8+ szó:',c8[o])
    for x in random.sample(pl[o],min(8,len(pl[o]))): print('   ',x)
