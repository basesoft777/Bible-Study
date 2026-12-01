import sys,re,collections
sys.stdout.reconfigure(encoding='utf-8')
T=open('adat/szotar_hu_javitas.tsv',encoding='utf-8',newline='').read().split('\n')
rows=[(i,l.split('\t')) for i,l in enumerate(T) if l and not l.startswith('#') and not l.startswith('szotar\t')]
f70=[(i,c) for i,c in rows if c[5]=='F0.70' and 'páratlan zárójel' in c[8]]
print(len(rows),len(f70))
M=[l.split('\t') for l in open('naplok/F070_MINTAOLVASAS_megfogott.tsv',encoding='utf-8').read().split('\n')[1:] if l]
key=lambda c:(c[0],c[1],c[2],c[3],c[4])  # szotar strong kulcs hibas javitott
mset={(m[1],m[2],m[3],m[5],m[6]):m[0] for m in M}
cl=collections.Counter(); 
GR=r'[\u0370-\u03ff\u1f00-\u1fff]'
keep_hdr=[];kinds={}
for i,c in f70:
    k=(c[0],c[1],c[2],c[3],c[4]); r=mset.get(k)
    ins=len(c[4])>len(c[3])
    if r: cl[r]+=1; kinds[i]=r; continue
    if not ins and c[0]=='Thayer' and re.match(r'\('+GR+r'{1,6},',c[3]) and c[4]==c[3][1:]:
        cl['HDR']+=1; kinds[i]='HDR'
    else:
        kinds[i]='INS' if ins else 'TOR_egyeb'; cl[kinds[i]]+=1
print(cl, sum(cl.values()))
import pickle; pickle.dump((kinds,),open('C:/Users/bases/AppData/Local/Temp/kinds.pkl','wb'))
