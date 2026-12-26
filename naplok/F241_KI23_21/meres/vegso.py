import json,re,sys,collections,random
sys.stdout.reconfigure(encoding='utf-8')
W='D:/Claude/Bible-Study/f241-ki23-21-szakaszolo/'; S='D:/Claude/scratch/kapitany-fb3b42c6/szakaszolo/'
sys.path[:0]=[W+'eszkozok/bdb_jelolt',W+'eszkozok']
import hu_illeszt as H
en={(r['strong'],r['sorszam']):r for r in H.tabla_sorok(H.TABLA)}
regi={(r['strong'],r['sorszam']):r for r in H.tabla_sorok(H.KI_UT)}
uj={(r['strong'],r['sorszam']):r for r in H.tabla_sorok(S+'uj_hu.tsv')}
O=json.load(open(S+'osztaly.json',encoding='utf-8'))
def nyitva(t):
    n=0
    for c in t:
        n+= c in '([' ; n-= c in ')]' and n>0
    return n>0
ki=[]
for st,sz,jl,put,ut,o,pv,e in O:
    k=(st,sz); r=en[k]; 
    if o in('cim','fej','valodi_jeles','valodi_szocikkfej'):
        if not regi[k]['szoveg_hu'].strip() and o!='cim': ki.append((k,o,'valodi_szakasz'))
        continue
    p=en[(st,str(int(sz)-1))]; pt=(p['szoveg'] or p['jel']).rstrip()
    kozben=nyitva(p['szoveg']) or not re.search(r'[.:!?—]["”)\]]?$|—$|^$',pt)
    if o=='hamis_hivatkozas': v='hamis' if kozben else 'hamis_ellenorzendo'
    elif jl=='alcimszo' and o=='alcimszo': v='cimszo_folytatas' if kozben and en[(st,str(int(sz)-1))]['utvonal']=='fej' else ('hamis' if kozben else 'valodi_alcimszo')
    elif o=='felkover_cimke': v='hamis' if kozben else 'valodi_bekezdes'
    elif o=='jeloletlen_bekezdes': v='hamis' if kozben and not re.match('[א-ת\[]',r['szoveg']) else 'valodi_bekezdes'
    elif o=='utalosor' : v='hamis' if nyitva(p['szoveg']) else 'utalosor'
    elif o=='jeloletlen_igeto': v='hamis' if nyitva(p['szoveg']) or pt.endswith('||') else 'jeloletlen_igeto'
    else: v='hamis' if kozben and o!='megjegyzes' else o
    ki.append((k,o,v))
c=collections.Counter((v,'üres' if not regi[k]['szoveg_hu'].strip() else 'van') for k,o,v in ki)
for x,n in sorted(c.items()): print(n,x)
random.seed(9)
for v in ('hamis','hamis_ellenorzendo','cimszo_folytatas','valodi_bekezdes','valodi_alcimszo','utalosor','jeloletlen_igeto'):
    s=[(k,o) for k,o,x in ki if x==v]; print('--',v,len(s))
    for k,o in random.sample(s,min(12,len(s))): print('  ',k,o,'«%s» || «%s»'%(en[(k[0],str(int(k[1])-1))]['szoveg'][-38:],en[k]['szoveg'][:52]))
json.dump(ki,open(S+'vegso.json','w',encoding='utf-8'),ensure_ascii=False)
