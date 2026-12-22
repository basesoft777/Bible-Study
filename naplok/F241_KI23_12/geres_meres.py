"""A BDB ׳ jelének helye: a futam első szavára szűkített alaki szabály mérése (241 KI23.12, 2. PR; csak olvas)."""
import sys,re,collections,random
sys.stdout.reconfigure(encoding='utf-8')
import os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','')
def tsv(ut):
    fej=None
    for s in open(R+ut,encoding='utf-8',newline=''):
        s=s.rstrip('\r\n')
        if not s or s.startswith('#'): continue
        m=s.split('\t')
        if fej is None: fej=m; continue
        yield dict(zip(fej,m))
G='\u05f3'
W=re.compile('(?<![\u0590-\u05ff])'+G+'([\u05d0-\u05ea][\u0590-\u05f2\ufb1d-\ufb4f]*)(?![\u0590-\u05ff'+"'"+'])')
HB='\u0590-\u05f2\ufb1d-\ufb4f'
# a futam eleje: elotte (szokoz, maqqef nelkul) nincs heber jel
W=re.compile(G+'(['+'\u05d0-\u05ea\ufb1d-\ufb4f]['+HB+']*)(?!['+HB+G+"'])")
def szab(t):
    ki=[]
    for m in W.finditer(t):
        e=t[:m.start()].rstrip(' \u00a0')
        if t[m.end():m.end()+1] in ('(','['): continue
        e=t[:m.start()]
        if e and re.match('['+HB+G+'\u1d2c-\u1dbf\u1d00-\u1d2b0-9]',e.rstrip()[-1:] or ' ') and not re.search('[0-9]$',e.rstrip()): continue
        if re.search('[\u1d2c-\u1dbf\u1d43-\u1d6b][0-9]$',e.rstrip()): continue
        q=re.search('['+HB+G+'][^'+HB+G+']*$',e)
        if q and not re.search('[A-Za-z0-9]',q.group(0)): continue
        ki.append((m.start(),m.end(),m.group(1)+G))
    return ki
def alk(t):
    for a,b,u in reversed(szab(t)): t=t[:a]+u+t[b:]
    return t
H=[d for d in tsv('adat/bdb_forras_javitas.tsv') if d['hiba']=='heber_sorrend']
sz={(d['strong'],d['sorszam']):d['szoveg'] for d in tsv('adat/bdb_szakaszok.tsv')}
for al in ('jelolt_marad','javitva','valodi_sorrend'):
    c=collections.Counter(); p=collections.defaultdict(list)
    for h in H:
        if h['allapot']!=al: continue
        F=h['forras_alak']; J=(h['indok'].split('a szabály javaslata: ',1)[-1] if al=='jelolt_marad' else h['javitott_alak']).strip()
        if G not in F: c['nincs geres']+=1; continue
        U=alk(F)
        if U==F: c['nem lep']+=1; continue
        uj=[u for _,_,u in szab(F)]
        k='azonos' if U==J else 'a szo a javaslatban is igy' if all(u in re.split('[ ()\\[\\]־,.;]+',J) for u in uj) else 'ELTER'
        c[k]+=1; p[k].append((h['strong'],F,U,J))
    print(al,dict(c))
    random.seed(1)
    for x in random.sample(p['ELTER'],min(25,len(p['ELTER']))): print('   ELTER',' | '.join(x))
n=s=0; ho=collections.Counter(); minta=[]
for d in tsv('adat/bdb_szakaszok.tsv'):
    q=szab(d['szoveg']); n+=len(q); s+=bool(q)
    for a,b,u in q:
        ho['1' if len(re.findall('[\u05d0-\u05ea]',u))==1 else '2' if len(re.findall('[\u05d0-\u05ea]',u))==2 else '3+']+=1
        minta.append((d['strong'],d['szoveg'][max(0,a-35):a]+'⟦'+d['szoveg'][a:b]+'⟧'+d['szoveg'][b:b+25]))
print('tabla: hely',n,'szakasz',s,dict(ho))
for x in random.sample(minta,25): print('  ',*x)
