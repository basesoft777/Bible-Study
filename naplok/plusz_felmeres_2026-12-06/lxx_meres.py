import sys, glob, os
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
R='D:/Claude/Bible-Study/gallant-pare-7fc426/'
def sorok(p):
    fej=None
    for s in open(p,encoding='utf-8'):
        s=s.rstrip('\r\n')
        if not s or s.startswith('#'): continue
        m=s.split('\t')
        if fej is None: fej=m; continue
        yield dict(zip(fej,m))
ossz=Counter(); konyv={}
for p in sorted(glob.glob(R+'konkordancia/Macula_heber_*.tsv')):
    k=Counter()
    for r in sorok(p):
        st=r['strong']; g=bool((r.get('gorog_lxx') or '').strip())
        tart = bool(st) and not st.startswith('H9')
        kat='tart' if tart else 'egyeb'
        k[kat]+=1; k[kat+'_g']+=g
        if tart and r['szofaj'] in ('noun','verb','adjective'): k['nva']+=1; k['nva_g']+=g
    ossz.update(k); konyv[os.path.basename(p)[13:-4]]=k
print('tartalmas', ossz['tart_g'], ossz['tart'], round(100*ossz['tart_g']/ossz['tart'],1), '| egyéb', ossz['egyeb_g'], ossz['egyeb'], round(100*ossz['egyeb_g']/ossz['egyeb'],1), '| főnév/ige/mn', ossz['nva_g'], ossz['nva'], round(100*ossz['nva_g']/ossz['nva'],1))
sor=sorted(konyv.items(), key=lambda kv: kv[1]['tart_g']/kv[1]['tart'])
for n,k in sor[:6]+sor[-3:]: print(n, round(100*k['tart_g']/k['tart'],1), k['tart'])
