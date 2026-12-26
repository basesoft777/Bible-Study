import sys,random,re
sys.stdout.reconfigure(encoding='utf-8')
W='D:/Claude/Bible-Study/f241-ki23-21-szakaszolo/'; S='D:/Claude/scratch/kapitany-fb3b42c6/szakaszolo/'
sys.path[:0]=[W+'eszkozok/bdb_jelolt',W+'eszkozok']
import hu_illeszt as H
en={(r['strong'],r['sorszam']):r for r in H.tabla_sorok(H.TABLA)}
uj=H.tabla_sorok(S+'uj_hu.tsv'); hu={(r['strong'],r['sorszam']):r for r in uj}
random.seed(20261224)
jav=[r for r in uj if 'határ az igehelyek' in r['proveniencia']]
kont=random.sample([r for r in uj if r['kategoria'] in('illeszkedik','horgonnyal') and 'határ az' not in r['proveniencia']],25)
print('javított határ',len(jav),'kontroll',len(kont))
m=[(r,'javitott') for r in jav]+[(r,'kontroll') for r in kont]; random.shuffle(m)
o=open(S+'vak/feladat.md','w',encoding='utf-8'); k=open(S+'vak/kulcs.tsv','w',encoding='utf-8'); k.write('azon\tstrong\tsorszam\tcsoport\n')
def magyar_elott(st,n):
    while n>0:
        n-=1
        t=hu.get((st,str(n)),{}).get('szoveg_hu','')
        if t: return t
    return ''
for i,(r,cs) in enumerate(m,1):
    st,n=r['strong'],int(r['sorszam']); e=en[(st,str(n))]; p=en[(st,str(n-1))]
    k.write('%d\t%s\t%s\t%s\n'%(i,st,n,cs))
    o.write('## %d\nANGOL előző szakasz vége: …%s\nANGOL szakasz eleje: [%s] %s\nANGOL szakasz vége: …%s\nMAGYAR előző cella vége: …%s\nMAGYAR cella eleje: %s\nMAGYAR cella vége: …%s\n\n'%(i,p['szoveg'][-160:],e['jel'],e['szoveg'][:200],e['szoveg'][-160:],magyar_elott(st,n)[-160:],r['szoveg_hu'][:220],r['szoveg_hu'][-170:]))
