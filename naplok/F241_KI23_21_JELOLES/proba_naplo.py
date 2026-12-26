"""proba_naplo.py — a `bdb_pr` VALÓDI naplójának visszajátszása, utómérése és visszavonása a `folytatas` oszloppal (F241-KI23.21, 0. lépés).

Csak klónon fut: python proba_naplo.py KLON AZON  (a KLON útjában `scratch` kell álljon). A klón fájljait a végén visszaállítja.
"""
import os
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
P, AZON = os.path.abspath(sys.argv[1]), sys.argv[2]
if 'scratch' not in P.replace('\\', '/').split('/'):
    raise SystemExit('csak próbaklónon futhat')
ENV = dict(os.environ, PYTHONIOENCODING='utf-8')
BE, NAPLO = 'eszkozok/beolvaszto/beolvaszt.py', 'naplok/BEOLVASZTAS/bdb_pr/naplo.tsv'
TABLA = os.path.join(P, 'adat', 'bdb_szakaszok.tsv')
bukas = []


def fut(cim, vart, *a, resz=''):
    t = time.time()
    r = subprocess.run([sys.executable] + list(a), cwd=P, env=ENV, capture_output=True, text=True, encoding='utf-8')
    ki = (r.stdout + r.stderr).strip()
    jo = r.returncode == vart and resz in ki
    bukas.extend([] if jo else [cim])
    print('\n### %s | %s | rc=%d (várt %d) | %.0f mp\n%s' % (cim, 'OK' if jo else 'ELTÉR', r.returncode, vart, time.time() - t, ki[-1800:]), flush=True)


def olvas():
    with open(TABLA, encoding='utf-8', newline='') as f:
        return f.read()


def ir(s):
    with open(TABLA, 'w', encoding='utf-8', newline='') as f:
        f.write(s)


fut('1. visszajátszás oszlop nélkül', 0, BE, 'visszajatszas', NAPLO, resz='EGYEZIK')
fut('2. oszlop beírása', 0, 'eszkozok/bdb_jelolt/folytatas_jelolt.py', 'oszlop', '--cel', TABLA, '--ir')
fut('3. visszajátszás az oszloppal', 0, BE, 'visszajatszas', NAPLO, resz='EGYEZIK')
fut('4. utómérés, a K1 várt sorai a listán (a listának ki kell ürülnie)', 1, BE, 'utomeres', NAPLO, resz='K1 kapu (`folytatas`)')
lista = os.path.join(P, 'eszkozok', 'bdb_jelolt', 'folytatas_lista.tsv')
with open(lista, encoding='utf-8') as f:
    sorok = [x for x in f if '\tvarhato\t' not in x]
with open(lista, 'w', encoding='utf-8', newline='\n') as f:
    f.writelines(sorok)
fut('5. utómérés, kiürített várt lista', 0, BE, 'utomeres', NAPLO, resz='RENDBEN')
jo = olvas()
for cim, uj in (('ismeretlen érték', jo.replace('\tzarojel\n', '\tvalami\n', 1).replace('\tzarojel\r\n', '\tvalami\r\n', 1)),
                ('ismeretlen oszlopnév', jo.replace('\tfolytatas', '\tmasik', 1))):
    assert uj != jo
    ir(uj)
    fut('6. elutasítás: ' + cim, 1, BE, 'visszajatszas', NAPLO, resz='HIBA')
ir(jo)
fut('7. visszavonás kiírva', 0, BE, 'visszavon', NAPLO, AZON, '--indok', 'próba a klónon', '--ir', resz='írva')
uj = olvas()
a, b = jo.split('\n'), uj.split('\n')
elter = [i for i in range(len(a)) if a[i] != b[i]] if len(a) == len(b) else ['sorszám']
jel = [x.rstrip('\r').rsplit('\t', 1)[-1] for x in a] == [x.rstrip('\r').rsplit('\t', 1)[-1] for x in b]
print('\n### a visszavonás eltérő sorai: %d; a `folytatas` oszlop változatlan: %s' % (len(elter), jel))
bukas.extend([] if len(elter) == 1 and jel else ['visszavonás hatóköre'])
fut('8. visszajátszás a visszavonás után', 0, BE, 'visszajatszas', NAPLO, resz='EGYEZIK')
subprocess.run(['git', '-C', P, 'checkout', '-q', '--', '.'], check=True)
print('\nEREDMÉNY: %s' % ('MINDEN VÁRT' if not bukas else 'ELTÉR: ' + '; '.join(bukas)))
sys.exit(1 if bukas else 0)
