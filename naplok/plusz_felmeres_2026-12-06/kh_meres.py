import sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
R='D:/Claude/Bible-Study/gallant-pare-7fc426/'
NT=set('Mat Mrk Luk Jhn Act Rom 1Co 2Co Gal Eph Php Col 1Th 2Th 1Ti 2Ti Tit Phm Heb Jas 1Pe 2Pe 1Jn 2Jn 3Jn Jud Rev'.split())
fej=None; c=Counter(); kod=Counter(); ntv=set()
for s in open(R+'konkordancia/Karoli_KH_javitott.tsv',encoding='utf-8'):
    s=s.rstrip('\r\n')
    if not s or s.startswith('#'): continue
    m=s.split('\t')
    if fej is None: fej=m; continue
    r=dict(zip(fej,m)); a=r['igehely'].split('.')[0]; b=r['kapcsolodo'].split('.')[0]; kod[a]+=1
    if r['szint']!='megerositett': continue
    c[('ÚSZ' if a in NT else 'ÓSZ')+'→'+('ÚSZ' if b in NT else 'ÓSZ')]+=1
    if a in NT and b not in NT: ntv.add(r['igehely'])
print(c, 'ÚSZ-vers ÓSZ-hivatkozással', len(ntv)); print([k for k in kod if k not in NT][:80])
