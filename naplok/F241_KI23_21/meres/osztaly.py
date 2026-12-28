import json,re,sys,collections
sys.stdout.reconfigure(encoding='utf-8')
W='D:/Claude/Bible-Study/f241-ki23-21-szakaszolo/'; S='D:/Claude/scratch/kapitany-fb3b42c6/szakaszolo/'
sys.path[:0]=[W+'eszkozok/bdb_jelolt',W+'eszkozok']
import bont, hu_illeszt as H
d=json.load(open(W+'konkordancia/lexikonok_nyers/DictBDB.json',encoding='utf-8'))
nyers={x['top']:x['def'] for x in d}
en=H.tabla_sorok(H.TABLA); hu={(r['strong'],r['sorszam']):r for r in H.tabla_sorok(S+'uj_hu.tsv')}
regi={(r['strong'],r['sorszam']):r for r in H.tabla_sorok(H.KI_UT)}
cache={}
def blokk(r):
    k,i=re.match(r'DictBDB\.json:(.+)#(\d+)$',r['forras']).groups()
    if k not in cache: cache[k]=bont.json_blokkok(nyers[k])
    b=cache[k]; return b[int(i)] if int(i)<len(b) else ('',False)
W2=lambda s:len(re.findall('[A-Za-z]{2,}',s))
ki=[]; elo=None; hiany=0
HB='֐-׿יִ-ﭏ'
for r in en:
    k=(r['strong'],r['sorszam']); p=elo if elo and elo['strong']==k[0] else None; elo=r
    if r['utvonal']=='cim' or p is None: 
        if not regi[k]['szoveg_hu'].strip(): ki.append((r,p,'cim'))
        continue
    bh,sub1=blokk(r)
    if bont.sima(bh)[:0]!='' : hiany+=1
    tok,mar=bont.fej_bont(bh)
    if r['jel']: o='valodi_jeles'
    elif p['bdb_id']!=r['bdb_id']: o='valodi_szocikkfej'
    elif p['utvonal']=='cim': o='fej'
    elif tok: o='hamis_hivatkozas'
    else:
        t=r['szoveg'].strip()
        if r['jelolo'] in('section','remarks') or re.match(r'(Note|N\.B\.)',t): o='megjegyzes'
        elif re.match(r"(Hithp\w*|Po[`e]+\w*|Pe|Pa|Aph|Ithp\w*|Pil\w*|Pul\w*|Tiph\w*|Hithpo\w*|Participle|Pass|Pôl\w*)\b[`.´]*",t): o='jeloletlen_igeto'
        elif len(t)<140 and re.search(r'\bsee\b',t): o='utalosor'
        elif sub1 or r['jelolo']=='alcimszo': o='alcimszo'
        elif re.match(r'<b>|\s*<b>',bh) : o='felkover_cimke'
        else: o='jeloletlen_bekezdes'
    ki.append((r,p,o))
c=collections.Counter((o, 'ures' if not regi[(r['strong'],r['sorszam'])]['szoveg_hu'].strip() else 'van') for r,p,o in ki)
for k,n in sorted(c.items()): print(n,k)
import random; random.seed(5)
for o in ('hamis_hivatkozas','megjegyzes','jeloletlen_igeto','utalosor','alcimszo','felkover_cimke','jeloletlen_bekezdes','fej','valodi_jeles','valodi_szocikkfej'):
    s=[(r,p) for r,p,x in ki if x==o and not regi[(r['strong'],r['sorszam'])]['szoveg_hu'].strip()]; print('--',o,'üres:',len(s))
    for r,p in random.sample(s,min(9,len(s))): print('   ',r['strong'],r['sorszam'],r['jelolo'],r['utvonal'],'«%s» || «%s»'%(p['szoveg'][-40:],r['szoveg'][:60]))
json.dump([(r['strong'],r['sorszam'],r['jelolo'],p and p['utvonal'],r['utvonal'],o,p['szoveg'][-60:] if p else '',r['szoveg'][:80]) for r,p,o in ki],open(S+'osztaly.json','w',encoding='utf-8'),ensure_ascii=False)
