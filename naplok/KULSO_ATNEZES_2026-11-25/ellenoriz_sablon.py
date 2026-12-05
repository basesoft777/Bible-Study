import sys, re, subprocess, glob, os
sys.stdout.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
regi = subprocess.run(['git','-C',r'E:\Claude\Bible-Study\nostalgic-torvalds-bd6c3d','show','8ac27ef92cc59e0dd5bfc3ba94639030b7bbbdd8:adat/lapgen_sablonok.tsv'],capture_output=True).stdout.decode('utf-8').splitlines()
regi = [s.split('\t') for s in regi if s.strip() and not s.startswith('#')][1:]
R = {s[0]: s[1] for s in regi}
U = {}
for f in sorted(glob.glob(os.path.join(ITT,'sablon_batch_*','sablon_*.txt'))):
    for s in open(f, encoding='utf-8'):
        m = s.rstrip('\n').split('\t')
        if len(m) >= 3 and m[0] in R:
            U[m[0]] = m
P = re.compile(r'\{[^}]*\}')
hiany = [k for k in R if k not in U]
param = [k for k in U if sorted(P.findall(R[k])) != sorted(P.findall(U[k][1]))]
valt = [k for k in U if U[k][2].strip() == 'igen']
tilt = re.compile(r'\b(lap|lapon|laphoz|lapra|lapról|lapot|lapnak|gerinc|szónézet|B\d\d|DT\d+|N\d{3})\b', re.I)
maradt = [k for k in U if tilt.search(P.sub('', U[k][1]))]
print(f'sablonsor: {len(R)}; visszajött: {len(U)}; hiányzik: {len(hiany)}; változott: {len(valt)}; paraméter-eltérés: {len(param)}; tiltott szó maradt: {len(maradt)}')
from collections import Counter
print('okok:', Counter(U[k][3].strip() if len(U[k])>3 else '' for k in valt).most_common(8))
with open(os.path.join(ITT,'sablon_ellenorzes.tsv'),'w',encoding='utf-8') as f:
    f.write('kulcs\tregi\tuj\tvaltozott\tok\tparam_hiba\ttiltott\n')
    for k in R:
        u = U.get(k, [k,'','',''])
        f.write('\t'.join([k, R[k], u[1], u[2] if len(u)>2 else '', u[3] if len(u)>3 else '', 'igen' if k in param else '', 'igen' if k in maradt else ''])+'\n')
print('param-hiba példák:', param[:5]); print('tiltott példák:', [(k, U[k][1][:80]) for k in maradt[:5]]); print('hiány példák:', hiany[:5])
