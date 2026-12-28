"""visszajatszas.py — a teljes beadási sorrend egymás utáni visszajátszása a KI23.5 utáni állapotról, írás a munkafába nélkül:
kivételek → H0423 (beolvasztó, tanúkapuval) → átváltás (kódfolt) → jelek (a beolvasztó hash- és `k/n`-ellenőrzésével, kapu
nélkül, mert az alaki osztály még nincs meg). Követelmény: 0 elutasított, 0 elavult.

  python visszajatszas.py --allapot <friss KI23.5-állapotú klón; a szkript ebbe ÍR>"""
import argparse
import os
import subprocess
import sys

from kozos import ITT, fajl_hash, folt, szotarak

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--allapot', required=True)
a = p.parse_args()
G = os.path.abspath(a.allapot)
os.environ.setdefault('PARDES_TANU_BDB', os.path.expanduser('~/tanu_archivum/pardes_tanu/bdb/api'))


def fut(*x):
    r = subprocess.run([sys.executable, '-B', *x], cwd=G, capture_output=True, text=True, encoding='utf-8')
    if r.returncode:
        sys.exit('HIBA: %s\n%s\n%s' % (' '.join(x), r.stdout[-3000:], r.stderr[-3000:]))
    return r.stdout.strip()


fut(os.path.join(ITT, 'h0423_csere.py'), '--gyoker', G, '--mert-ir')
fut(os.path.join(ITT, 'kivetel_csere.py'), '--gyoker', G)
for lanc, nev in (('ki23_7', 'ki23_7_kivetelek.tsv'), ('ki23_7h', 'h0423_szorend.tsv')):
    ut = os.path.join(ITT, 'csere', nev)
    with open(ut, encoding='utf-8') as f:
        if len(f.read().strip().split('\n')) < 2:
            print('%s: üres, kimarad' % nev)
            continue
    print(lanc, fut('eszkozok/beolvaszto/beolvaszt.py', 'beolvaszt', ut, '--gyoker', '.', '--lanc', lanc, '--ir').split('\n')[0])
TABLAK = ('adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv')
elotte = [fajl_hash(G, t) for t in TABLAK]
folt(G, 'atvaltas.patch')
if [fajl_hash(G, t) for t in TABLAK] != elotte:
    sys.exit('HIBA: az átváltás foltja a szövegtáblákat is írja')
print('átváltás: a folt illeszkedik, a két szövegtábla változatlan')

# a jelek még nem adhatók be (a beolvasztó kódága javítás alatt): a félretett lista léptetése tanúkapu nélkül, a beolvasztó
# saját hash- és `k/n`-ellenőrzésével
sys.path.insert(0, os.path.join(G, 'eszkozok', 'beolvaszto'))
import beolvaszt as BO  # noqa: E402

cserek = [{'tabla': r['tabla'], 'kulcs': r['kulcs'], 'mezo': r['mezo'], 'elofordulas': r['kn'], 'regi': r['regi'], 'uj': r['uj'],
           'ok': r['csoport'], 'tanuk': '', 'indok': 'DT-F241kibdcc; KI23_7 4. pont', 'proveniencia': 'manual',
           'cella_hash': r['cella_hash'], '_sor': n} for n, r in enumerate(szotarak(ITT, 'jel_felretett.tsv'), 3)]
try:
    uj, elut = BO.cserek_alkalmazasa(BO.Allapot(BO.Tablak(G)), cserek, 'ki23_7j', 1, kapu=False, nev='jel_felretett')
except BO.Hiba as e:
    sys.exit('HIBA (k/n vagy alkalmazhatatlan): %s' % e)
for r, ok in elut[:10]:
    print('ELUTASÍTVA:', r['_sor'], r['kulcs'], ok)
alap = sum(1 for x in uj if x['fajta'] == 'csere')
print('jelek (kapu nélkül): %d sor, alkalmazva %d, elavult vagy elutasított %d' % (len(cserek), alap, len(elut)))
sys.exit(0 if not elut and alap == len(cserek) else 1)
