from k import *
d=collections.defaultdict(list)
for l in open(R+'konkordancia/TAHOT_kivonat.tsv',encoding='utf-8').read().split('\n')[1:]:
    x=l.split('\t')
    if len(x)>2: d[x[0]].append((x[1],x[2]))
m={}
rows=tsv(R+'konkordancia/Karoli_versmegfeleltetes.tsv'); print(rows[:2]); 
pickle.dump((dict(d),rows),open(S+'el9/tahot.pkl','wb'))
