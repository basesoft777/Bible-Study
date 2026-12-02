import sys,pickle; sys.path.insert(0,sys.argv[1]); from c2lib import *
T=load_texts(); L,rows=load_b78()
print('texts',len(T),'rows',len(rows))
T1,bad=apply(T,rows); print('baseline bad',len(bad),bad[:2])
kinds,=pickle.load(open('C:/Users/bases/AppData/Local/Temp/kinds.pkl','rb'))
# kinds indexed by line index i in file
revert={'R1','R2','R3','TOR_egyeb'}
keep=[];rev=[]
for i,l in enumerate(L):
    if i in kinds and kinds[i] in revert: rev.append(l)
print('revert',len(rev))
rows2=[r for i,r in zip([i for i,l in enumerate(L) if l and not l.startswith('#') and not l.startswith('szotar\t')],rows) if not(i in kinds and kinds[i] in revert)]
T2,bad2=apply(T,rows2); print('after revert rows',len(rows2),'bad',len(bad2),bad2[:3])
import collections
odd1=sum(1 for k,v in T1.items() if odd(v)); odd2=sum(1 for k,v in T2.items() if odd(v))
print('odd szakasz now',odd1,'after revert',odd2)
pat=re.compile('\([\u0590-\u05c4\u05c6-\u05ff]{1,8}\u05c5')
c=0; ex=[]
for k,v in T2.items():
    for m in pat.finditer(v):
        c+=1; ex.append((k,v[max(0,m.start()-12):m.end()+12]))
print('pattern occ',c,'ׅ total',sum(v.count('\u05c5') for v in T2.values()))
import random; random.seed(71)
for k,s in random.sample(ex,20): print(k,repr(s))
