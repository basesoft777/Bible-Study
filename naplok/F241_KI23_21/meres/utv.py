import re,sys,json,collections
sys.stdout.reconfigure(encoding='utf-8')
def t(f):
    s=[l.rstrip('\r').split('\t') for l in open('alap/'+f,encoding='utf-8',newline='').read().split('\n') if l and l[0]!='#']; return [dict(zip(s[0],x)) for x in s[1:]]
en=t('bdb_szakaszok.tsv'); hu={(r['strong'],r['sorszam']):r for r in t('bdb_szakasz_hu.tsv')}; vj=t('bdb_vers_jelentes.tsv')
A={(x[0],x[1]):x for x in json.load(open('alszakasz.json',encoding='utf-8'))}
vc=collections.Counter((r['strong'],r['szakasz_sorszam']) for r in vj if r['szurt']!='1' and r['mt_vers'])
elo=None; ki=[]
for r in en:
    k=(r['strong'],r['sorszam'])
    if elo and k in A and 'álszakasz' in A[k][3] and elo['utvonal']!=r['utvonal']: ki.append((k,r['jelolo'],elo['utvonal'],r['utvonal'],vc[k],hu[k]['kategoria'],A[k][3][:22],A[k][5],A[k][6]))
    elo=r
print('álszakasz, amelynek útvonala eltér az előzőtől:',len(ki),'példahely:',sum(x[4] for x in ki)); print(collections.Counter((x[1],x[3]=='fej',x[5]) for x in ki))
for x in ki[:60]: print(x)
print('=== más lap-szakaszba csúszó, strongonként')
P=[x for x in json.load(open('illeszt.json',encoding='utf-8')) if not x['azonos']]
d=collections.OrderedDict()
for x in P: d.setdefault(x['st'],[]).append('%s>%s %d/%d %s %s>%s'%(x['i'],x['j'],x['n'],x['tot'],x['kat'][:6],x['gi'][1],x['gj'][1]) + ('' if x['gi'][0]==x['gj'][0] else ' MÁS SZÓCIKK'))
for s,v in d.items(): print(s,'|',' ; '.join(v))
