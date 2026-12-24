"""vak_ertek2.py — a vak7 lapok válaszainak másolata a `vak/` alá és kiértékelése a kulccsal (`itelet_jel2.tsv`, `eredmeny_jel2.tsv`)."""
import collections
import os
import shutil
import sys

from kozos import ITT, szotarak

V = os.path.expanduser('~/.pardes/ki23_5/vak7')
VAK = os.path.join(ITT, 'vak')
for i in '1234':
    if os.path.exists(os.path.join(V, 'valasz_%s.tsv' % i)):      # máshol (más gépen) a `vak/` alatti másolat a forrás
        shutil.copyfile(os.path.join(V, 'valasz_%s.tsv' % i), os.path.join(VAK, 'valasz_j%s.tsv' % i))
A = {r['azon']: r for i in '1234' for r in szotarak(VAK, 'valasz_j%s.tsv' % i)}
K = szotarak(VAK, 'kulcs_jel2.tsv')
if set(A) != {k['azon'] for k in K}:
    sys.exit('HIBA: a válaszok és a kulcs azonosítói eltérnek')


def ir(nev, fej, sorok):
    with open(os.path.join(VAK, nev), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(fej) + '\n' + ''.join('\t'.join(s) + '\n' for s in sorok))


ir('itelet_jel2.tsv', ['azon', 'valasz', 'indok'], [[k['azon'], A[k['azon']]['valasz'], A[k['azon']].get('indok', '')] for k in K])
FEJ = ['azon', 'csoport', 'nyelv', 'kontroll', 'helyes', 'valasz', 'egyezik', 'kulcs', 'elofordulas', 'regi', 'uj']
sorok, db = [], collections.defaultdict(collections.Counter)
for k in K:
    v = A[k['azon']]['valasz']
    e = 'igen' if v == k['helyes'] else 'nem'
    db[(k['csoport'], k['nyelv'])][e] += 1
    sorok.append([k['azon'], k['csoport'], k['nyelv'], k['kontroll'], k['helyes'], v, e, k['kulcs'], k['elofordulas'], k['regi'], k['uj']])
ir('eredmeny_jel2.tsv', FEJ, sorok)
# 5. lap: a szűkítés (X11) utáni G2 ellenőrző minta
A5 = {r['azon']: r for r in szotarak(VAK, 'valasz_j5.tsv')}
K5 = szotarak(VAK, 'kulcs_jel3.tsv')
ir('eredmeny_jel3.tsv', FEJ, [[k['azon'], k['csoport'], k['nyelv'], k['kontroll'], k['helyes'], A5[k['azon']]['valasz'],
                              'igen' if A5[k['azon']]['valasz'] == k['helyes'] else 'nem', k['kulcs'], k['elofordulas'], k['regi'],
                              k['uj']] for k in K5])
print('lap5: %d/%d' % (sum(A5[k['azon']]['valasz'] == k['helyes'] for k in K5), len(K5)))
for g in sorted(db):
    print(g, '%d/%d' % (db[g]['igen'], sum(db[g].values())))
