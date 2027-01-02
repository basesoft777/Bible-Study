"""A vak minta kiértékelése: minta_ert.py <T> <kimeneti mappa>"""
import sys,json,collections,re
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
T,KI=sys.argv[1:3]
KORLAT={'egyeb':95,'betucsere':95,'szorend':95,'kieses':95,'rovidites_jel':90,'kotojel':90,'kodtoredek':90}
L=json.load(open(T+'/tetelek.json',encoding='utf-8'))
V={}; be=ki=0; megall=collections.Counter()
for l in open(T+'/valasz.jsonl',encoding='utf-8').read().split('\n'):
    if not l: continue
    q=json.loads(l)['result']
    if q['type']!='succeeded': megall[q['type']]+=1; continue
    m=q['message']; be+=m['usage']['input_tokens']; ki+=m['usage']['output_tokens']; megall[m['stop_reason']]+=1
    s=''.join(z.get('text','') for z in m['content'] if z.get('type')=='text')
    try: J=json.loads(s[s.index('['):s.rindex(']')+1])
    except Exception: megall['rossz_json']+=1; continue
    for o in J: V[str(o.get('id'))]=o
def sor(x): return re.sub(r'[\t\r\n]+',' ',str(x))
for x in L:
    o=V.get(x['tid'],{}); it=o.get('itelet',''); kz=o.get('kozelebb','') or ''
    ujb=x['uj_betu']; maib='B' if ujb=='A' else 'A'
    it={ujb:'uj',maib:'mai'}.get(it,it); kz={ujb:'uj',maib:'mai'}.get(kz,'')
    if it in('uj','mindketto'): k='helyes'
    elif it=='mai': k='ront'
    elif it=='egyik_sem': k={'uj':'javit_nem_tokeletes','mai':'ront'}.get(kz,'nem_eldontheto')
    elif it=='nem_eldontheto': k='nem_eldontheto'
    else: k='nincs_valasz'
    x.update(itelet=it,kozelebb=kz,kategoria=k,indok=o.get('indok',''),elutasitott=it in('mai','egyik_sem'))
def hibas(x): return x['kategoria']!='helyes' if x['csoport']=='minta' else not x['elutasitott']
PRO='# proveniencia: scope=helyhez_kotott.tsv igazolt, hely=egyszer, nem igehely; mag=20261230; 40 csali | forras=claude-sonnet-5-6 Batch (minta_epit.py, minta_ert.py) | ts=2026-12-30\n'
def ir(nev,oszlop,sorok):
    open(f'{KI}/{nev}','w',encoding='utf-8',newline='').write(PRO+'\t'.join(oszlop)+'\n'+''.join('\t'.join(sor(x[o]) for o in oszlop)+'\n' for x in sorok))
ALAP=['tid','csoport','fajta','lelet','strong','sorszam','mai','uj','uj_betu','itelet','kozelebb','kategoria','indok']
ir('minta_itelet.tsv',ALAP,L)
ir('minta_hibak.tsv',ALAP+['cella','sefaria','tahot'],[x for x in L if hibas(x)])
def tabla(nev,S):
    c=collections.Counter(x['kategoria'] for x in S); n=len(S)
    mind=sum(x['itelet']=='mindketto' for x in S); ems=sum(x['itelet']=='egyik_sem' and x['kategoria']=='ront' for x in S)
    ar=100*c['helyes']/n
    ok='-' if nev not in KORLAT else ('teljesíti' if ar>=KORLAT[nev] and c['ront']<=1 else 'nem')
    print(f"| {nev} | {n} | {c['helyes']} | {mind} | {c['javit_nem_tokeletes']} | {c['ront']} ({ems}) | {c['nem_eldontheto']} | {c['nincs_valasz']} | {ar:.1f}% | {KORLAT.get(nev,'-')} | {ok} |")
print('| fajta | összes | helyes | ebből mindkettő | javít, nem tökéletes | ront (ebből egyik sem) | nem eldönthető | nincs válasz | helyes-arány | korlát % | eredmény |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
for f in KORLAT: tabla(f,[x for x in L if x['csoport']=='minta' and x['fajta']==f])
tabla('összes',[x for x in L if x['csoport']=='minta'])
for g in('csali_a','csali_b'):
    S=[x for x in L if x['csoport']==g]; n=sum(x['elutasitott'] for x in S)
    print(g,f'elutasított {n}/{len(S)}','megbízható' if n>=18 else 'NEM megbízható',dict(collections.Counter(x['itelet'] for x in S)))
print('Kérések:',dict(megall),'| be',be,'ki',ki,f'| költség {(be*1+ki*5)/1e6:.3f} USD | hibasorok',sum(map(hibas,L)))
