"""h0423_csere.py — a H0423 sz2 felsorolt alakjainak sorrendje (אָלָתִי, אָלָתוֺ): beadható csere a KI23.5 mért sorrend-tanújával.

  python h0423_csere.py --gyoker <munkamásolat> [--mert-ir]
Kimenet: `csere/h0423_szorend.tsv` és a mért tanú sorai (`csere/h0423_mert_szorend_sorok.tsv`, a
`bdb_igehely/mert_szorend.tsv` oszlopaival; a KI23.5 gazdája veszi át). `--mert-ir`: a sorokat a MUNKAMÁSOLAT táblájához fűzi."""
import argparse
import datetime
import hashlib
import os
import re
import subprocess

from kozos import ITT, fajl_hash, szotarak

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--gyoker', required=True)
p.add_argument('--alap', help='a fejléc alap-commitja (alapesetben a --gyoker HEAD-je)')
p.add_argument('--mert-ir', action='store_true')
a = p.parse_args()
COMMIT = subprocess.run(['git', '-C', a.gyoker, 'rev-parse', '--verify', (a.alap or 'HEAD') + '^{commit}'],
                        capture_output=True, check=True).stdout.decode().strip()
FAJL = '89ced26b67e355abbaf3b149652a0261.json'
MERT = 'naplok/BEOLVASZTAS/bdb_igehely/mert_szorend.tsv'
IDEZET = 'אָלָתִי, אָלָתוֹ'                 # a Sefaria-BDB szó szerint
FEJ = ['tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia', 'regi_proba', 'cella_hash']
MFEJ = ['kulcs', 'strong', 'sorszam', 'regi', 'uj', 'sefaria_idezet', 'sefaria_fajl', 'vers', 'vers_idezet']
en = next(r for r in szotarak(a.gyoker, 'adat/bdb_szakaszok.tsv') if (r['strong'], r['sorszam']) == ('H0423', '2'))
hu = next(r for r in szotarak(a.gyoker, 'adat/forditasok.tsv')
          if r['szotar'] == 'BDB' and r['strong'] == 'H0423' and r['jelentes_szam'] == 'sz2')
sorok, mert = [], []
for tabla, kulcs, mezo, s, nev in (
        ('adat/bdb_szakaszok.tsv', 'strong=H0423|sorszam=2', 'szoveg', en['szoveg'], 'SEFARIA_BDB_SZOREND'),
        ('adat/forditasok.tsv', 'szotar=BDB|strong=H0423|entry_id=%s|jelentes_szam=sz2|mezo=forditas_hu' % hu['entry_id'],
         'forditas_hu', hu['forditas_hu'], 'SEFARIA_BDB_SZOREND_HU')):
    m = re.search(r'(א\S+) (א\S+),(?= 24:41)', s)      # a cella saját bájtjai
    if not m or re.sub('[^א-ת]', '', m.group(1)) != 'אלתו':
        print('%s: nincs teendő (a sorrend már jó, vagy a hely megváltozott)' % tabla)
        continue
    regi, uj = m.group(0), '%s, %s' % (m.group(2), m.group(1))
    sorok.append([tabla, kulcs, mezo, '1/1', regi, uj, 'szorend',
                  'SEFARIA_BDB::%s::igazol::%s ;; %s@99.7::%s::igazol::%s' % (FAJL, IDEZET, nev, kulcs, IDEZET),
                  'KI23.7 H0423: a Sefaria-BDB sorrendje (kapitányi döntés, 2026-12-24)',
                  'scope=KI23.7 H0423 sz2 | forras=%s@%s | ts=%s' % (tabla, fajl_hash(a.gyoker, tabla)[:12], datetime.date.today()),
                  'hibas::1Móz 24:41::gepi', hashlib.sha1(s.encode('utf-8')).hexdigest()])
    mert.append([kulcs, 'H0423', '2', regi, uj, IDEZET, FAJL, '', ''])
# a magyar mért tanú (`_HU`) a láncban beadott angol párját az `indok` `par=` jelével köti (a kapu `_par_keres`-e és `par_hash`-e)
if len(sorok) == 2:
    par = hashlib.sha1((sorok[0][4] + '\t' + sorok[0][5]).encode('utf-8')).hexdigest()[:12]
    sorok[1][8] += ' | par=%s#%s#%s' % (sorok[0][1], sorok[0][3], par)
for nev, fej, l in (('h0423_szorend.tsv', FEJ, sorok), ('h0423_mert_szorend_sorok.tsv', MFEJ, mert)):
    with open(os.path.join(ITT, 'csere', nev), 'w', encoding='utf-8', newline='\n') as f:
        if fej is FEJ:
            f.write('# F241-KI23.7 H0423 sorrend-csere; alap-commit: %s; lánc: ki23_7h\n' % COMMIT)
            f.write('# proveniencia: scope=H0423 sz2 | forras=h0423_csere.py + adat/bdb_szakaszok.tsv, adat/forditasok.tsv | ts=%s\n' % datetime.date.today())
        f.write('\t'.join(fej) + '\n' + ''.join('\t'.join(x) + '\n' for x in l))
if a.mert_ir:
    ut = os.path.join(a.gyoker, MERT)
    with open(ut, encoding='utf-8', newline='') as f:
        van = f.read()
    uj_sorok = [x for x in mert if not any(y.startswith(x[0] + '\t') for y in van.split('\n'))]
    with open(ut, 'a', encoding='utf-8', newline='') as f:
        f.write(''.join('\t'.join(x) + '\n' for x in uj_sorok))
print('H0423: %d csere-sor' % len(sorok))
