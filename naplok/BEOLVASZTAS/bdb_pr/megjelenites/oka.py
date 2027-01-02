import sys,pickle,re,collections
sys.stdout.reconfigure(encoding='utf-8'); S=sys.argv[1]
L=pickle.load(open(S+'/hiv_rom.pkl','rb')); B='naplok/BEOLVASZTAS/bdb_pr/'
r=[x.split('\t') for x in open(B+'javitotabla_besorolas.tsv',encoding='utf-8').read().split('\n') if x and not x.startswith('#')][1:]
vk={x.split('\t')[0]:x for x in open(B+'vak/konyvszam_itelet.tsv',encoding='utf-8').read().split('\n') if x}
print(list(vk.values())[:3])
c=collections.Counter()
for n,st,sz,ra,rb in L:
    t=[]
    for x in r:
        if x[0]!=st: continue
        for q in ra:
            if q[1] in x[3] and (q[0] in x[3] or q[1] not in x[2]): t.append(x)
    t=list({tuple(x) for x in t})
    print('##',n,st,sz,ra); c[(n,t[0][5] if t else 'nincs sor', t[0][6][:60] if t else '')]+=1
    for x in t: print('   ',' | '.join(y[:150] for y in (x[2],x[3],x[5],x[6])))
for k,v in c.most_common(): print(v,k)
