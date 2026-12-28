# közös betöltő
import sys,re,collections,unicodedata,os,pickle,random,difflib
sys.stdout.reconfigure(encoding='utf-8')
S='C:/Users/bases/AppData/Local/Temp/claude/s/007870002295/scratchpad/'
R='D:/Claude/Bible-Study/f241-ki23-9-bdb/'
B=R+'naplok/BEOLVASZTAS/bdb_pr/'
def tsv(p):
    s=[x.rstrip('\r') for x in open(p,encoding='utf-8-sig',newline='').read().split('\n') if x and not x.startswith('#')]
    f=s[0].split('\t'); return [dict(zip(f,x.split('\t'))) for x in s[1:]]
def T(ref,n): return tsv(S+'el9/%s_%s.tsv'%(ref,n))
H,G,A='3dab99314','80cb0dd9f','bf3ead404'
nfd=lambda s:unicodedata.normalize('NFD',s)
_c={}
def en(ref):
    if ('e',ref) not in _c:_c['e',ref]={(r['strong'],r['sorszam']):r for r in T(ref,'bdb_szakaszok')}
    return _c['e',ref]
def hu(ref):
    if ('h',ref) not in _c:_c['h',ref]={(r['strong'],r['jelentes_szam']):r['forditas_hu'] for r in T(ref,'forditasok') if r['szotar']=='BDB' and r['mezo']=='forditas_hu' }
    return _c['h',ref]
def huv(ref):
    if ('v',ref) not in _c:_c['v',ref]={(r['strong'],r['sorszam']):r['szoveg_hu'] for r in T(ref,'bdb_szakasz_hu')}
    return _c['v',ref]
def bont(k): return dict(x.split('=',1) for x in k.split('|'))
def naplo(): return tsv(B+'naplo.tsv')
def sef():
    return pickle.load(open(S+'sef.pkl','rb'))
def tahot():
    p=S+'el9/tahot.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
