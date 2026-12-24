import re,sys,json,collections,subprocess
sys.stdout.reconfigure(encoding='utf-8')
R='C:/Users/bases/Desktop/Bible-Study'; B='origin/claude/f241-egyadat-gyujto'
def sh(p):
    r=subprocess.run(['git','-C',R,'show',B+':'+p],capture_output=True); return r.stdout.decode('utf-8') if r.returncode==0 else ''
def t(s):
    s=[l.rstrip('\r').split('\t') for l in s.split('\n') if l and l[0]!='#']; return [dict(zip(s[0],x)) for x in s[1:]]
rd=lambda f:open('alap/'+f,encoding='utf-8',newline='').read()
en=t(rd('bdb_szakaszok.tsv')); vj=t(rd('bdb_vers_jelentes.tsv'))
P=json.load(open('illeszt.json',encoding='utf-8'))
mas=collections.defaultdict(list)
for x in P:
    if not x['azonos']: mas[x['st']].append((x['i'],x['j'],x['n'],x['gi'][1],x['gj'][1]))
azon={x['st'] for x in P if x['azonos']}
el=t(sh('adat/elofordulasok.tsv'))
for m in ('HAMART-001','ISTENTISZT-001','TEREMT-001','ANTROP-001'):
    g={ 'H%04d'%int(s) for r in el if r['id'].startswith(m) for s in re.findall(r'H(\d+)',r['strong'])}
    lap=sh('lexikon/%s_TUDOMANYOS.md'%m); 
    ls={'H%04d'%int(x) for x in re.findall(r'\bH(\d{1,4})\b',lap)}
    print('##',m,'lap karakter',len(lap),'| gerinc',len(g),'| azonos lapszakaszon belüli:',sorted(g&azon),'| MÁS szakaszba csúszó gerincszó:',{s:mas[s] for s in g if s in mas},'| lapon említett más-szakaszos:',{s:mas[s] for s in ls-g if s in mas})
print()
# b19 számok pontonként a négy szóra
for st in ('H2403','H7451','H7843','H8034'):
    ures={x['i'] for x in P if x['st']==st}
    c=collections.Counter();cu=collections.Counter();sz=collections.Counter()
    for r in vj:
        if r['strong']!=st: continue
        if r['szurt']=='1' or not r['mt_vers']: sz[r['utvonal']]+=1; continue
        c[r['utvonal']]+=1; cu[r['utvonal']]+= r['szakasz_sorszam'] in ures
    print(st,'pont: hivatkozás (ebből az üres párú sorból):',{k:(n,cu[k]) for k,n in c.items()})
    # egyezik-e a szakasz útvonala a példahelyével
    ut={r['sorszam']:r['utvonal'] for r in en if r['strong']==st}
    print('   útvonal-eltérés a szakasz és a példahely közt:',sum(1 for r in vj if r['strong']==st and r['szakasz_sorszam'] in ures and ut[r['szakasz_sorszam']]!=r['utvonal']))
for m,ks in (('HAMART-001',["10.d —","3. — erkölcsi","Hiph'il 2 —","4. — bűnért","4. — "]),('ISTENTISZT-001',["3. — név","3. — "])):
    L=sh('lexikon/%s_TUDOMANYOS.md'%m).split('\n')
    for i,l in enumerate(L):
        if any('<summary>'+k in l for k in ks):
            print(m,i+1,l); print('      ',' '.join(L[i+1:i+8])[:200],'…',' '.join(L[i+1:i+8])[-260:])
