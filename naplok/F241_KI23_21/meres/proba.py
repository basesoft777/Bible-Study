import sys,time,collections
sys.stdout.reconfigure(encoding='utf-8')
W='D:/Claude/Bible-Study/f241-ki23-21-szakaszolo/'
sys.path[:0]=[W+'eszkozok/bdb_jelolt',W+'eszkozok']
import hu_illeszt as H
t=time.time(); uj,stat,ss,_,_=H.general('2026-12-24'); print('mp',round(time.time()-t,1),dict(ss))
regi=[l.split('\t') for l in open(H.KI_UT,encoding='utf-8',newline='').read().split('\n')[3:] if l]
d=[(a,b) for a,b in zip(regi,uj) if a[11]!=b[11]]
print('változó cella',len(d),'szó',len({a[0] for a,_ in d}),'| egyéb változó sor',sum(1 for a,b in zip(regi,uj) if a[11]==b[11] and a[:13]!=b[:13]))
ra=collections.defaultdict(list);rb=collections.defaultdict(list)
for a,b in zip(regi,uj): ra[a[0]].append(a[11]);rb[a[0]].append(b[11])
el=[s for s in ra if ''.join(''.join(ra[s]).split())!=''.join(''.join(rb[s]).split())]
print('összefűzve eltér (szóköz nélkül):',el)
print('NYITOTT',len(H.HATAR_NYITOTT)); [print('  ',x) for x in H.HATAR_NYITOTT]
for a,b in d:
    if b[13]!=a[13] and 'határ az' in b[13]: print(b[0],b[1],b[7],'jel['+b[6]+']','régi:',a[11][:40].replace('\n',' ') or '—','| ÚJ:',b[11][:80])
open(W+'../../scratch/kapitany-fb3b42c6/szakaszolo/uj_hu.tsv','w',encoding='utf-8',newline='\n').write(H.fajl_szoveg(uj,'2026-12-24'))
