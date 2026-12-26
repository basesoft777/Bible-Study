"""0. lépés, könnyű bizonyítás: (1) a beolvasztó a saját tesztkeretének kis repóján; (2) az import a VALÓDI gondozott táblán. Csak scratch alatt ír."""
import os, sys
sys.stdout.reconfigure(encoding='utf-8')
J = 'D:/Claude/scratch/kapitany-9abed60c/jeloles'; P = J + '/proba'
sys.path[:0] = [P + '/eszkozok/beolvaszto', P + '/eszkozok/bdb_jelolt', P + '/eszkozok']
import teszt_beolvaszto as T
B, M = T.B, T.M
def olv(g): return T.olvas(g, M.SZAKASZOK).decode('utf-8').split('\n')[:-1]
def oszlop(g):
    x = olv(g); T._ir(g, M.SZAKASZOK, x[:2] + [x[2] + '\tfolytatas'] + [y + '\t' + ('utalas' if i == 1 else '') for i, y in enumerate(x[3:])])
def kor(cim):
    with T._at_repo() as (g, ut):
        print(cim, '| eredet oszloppal: rc', T.cli(g, 'visszajatszas', ut)[0])
        oszlop(g); kod, ki = T.cli(g, 'visszajatszas', ut); print(cim, '| + folytatas: rc', kod, ki.strip()[-260:])
        azon = next(s['azon'] for s in B.Naplo.olvas(ut).sorok if s['fajta'] == 'csere')
        kod, ki = T.cli(g, 'visszavon', ut, azon, '--indok', 'proba', '--ir'); print(cim, '| visszavonás írással: rc', kod, ki.strip()[-200:])
        if not kod:
            print(cim, '| írás után az oszlop megvan:', olv(g)[2].endswith('\tfolytatas'), [y.split('\t')[-1] for y in olv(g)[3:]], '| visszajátszás rc', T.cli(g, 'visszajatszas', ut)[0])
        # a szöveg és az eredet rongálása a bővített kóddal is bukjon
        x = olv(g); T._ir(g, M.SZAKASZOK, [y.replace('alpha', 'ALPHA') for y in x]); print(cim, '| rongált szöveg: rc', T.cli(g, 'visszajatszas', ut)[0])
kor('mai kód')
eredeti = B.sema_nezet
s = open(P + '/eszkozok/beolvaszto/beolvaszt.py', encoding='utf-8').read()
i = s.index('def sema_nezet'); fv = s[i:s.index('\ndef ', i + 5)]
regi = 'r.uj_oszlopok.get(rel, ())'; assert fv.count(regi) == 1
exec(fv.replace(regi, "list(r.uj_oszlopok.get(rel, ())) + (['folytatas'] if rel == ATEMELT.SZAKASZOK else [])"), B.__dict__)
kor('próbakód (egy sor)')
B.sema_nezet = eredeti
# --- import a valódi táblán
import bont, subprocess, shutil
tmp = J + '/tmp'; sajat = tmp + '/gondozott.tsv'; shutil.copyfile(P + '/adat/bdb_szakaszok.tsv', sajat)
subprocess.run([sys.executable, J + '/oszlop.py', sajat], check=True)
def nyers(ut, mod=None):          # helyettesítő nyers bontás: a gondozott tábla a két utolsó oszlop nélkül, `mod` egy sor szövegét írja át
    ki = []
    for x in open(sajat, encoding='utf-8', newline='').read().split('\n'):
        if x and not x.startswith('#'):
            m = x.split('\t')[:-2]
            if mod and (m[0], m[2]) == mod: m[10] += ' UJ'
            x = '\t'.join(m)
        ki.append(x)
    open(ut, 'w', encoding='utf-8', newline='').write('\n'.join(ki))
nyers(tmp + '/r.tsv'); nyers(tmp + '/u1.tsv', ('H7843', '3')); nyers(tmp + '/u2.tsv', ('H7843', '10'))
def imp(uj, ki):
    if os.path.exists(ki): os.remove(ki)
    rc = bont.importal(tmp + '/r.tsv', uj, ki, sajat); a = bont._tsv_olvas(sajat); b = bont._tsv_olvas(ki) if os.path.exists(ki) else None
    if b: print('  import rc', rc, 'fejléc azonos', a[1] == b[1], 'eltérő sorok', [(x['strong'], x['sorszam'], x['folytatas'], y['folytatas']) for x, y in zip(a[2], b[2]) if x != y])
print('import, változatlan forrás'); imp(tmp + '/r.tsv', tmp + '/k0.tsv')
print('import, jel nélküli sor változik'); imp(tmp + '/u1.tsv', tmp + '/k1.tsv')
print('import, `folytatas` jelű sor változik'); imp(tmp + '/u2.tsv', tmp + '/k2.tsv')
