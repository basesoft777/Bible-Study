"""KI23.3: mennyi LXX-token kapna két független családot, ha az LXX_OS (azonos vers, azonos alak, helyes Strong) tanú volna. Csak mér."""
import sys, collections, os
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
G = os.getcwd(); sys.path.insert(0, os.path.join(G, 'eszkozok'))
import lxx_strong_javitas as L
ix, _ = L.lxx_os_index('konkordancia')
fej, sor = L.tsv('naplok/BEOLVASZTAS/tobbi/lxx_kiserolap.tsv')
c = collections.Counter(); alak = collections.defaultdict(collections.Counter)
for r in sor:
    v = collections.Counter()
    for k in r['karoli'].split(';'):
        for (s, l), n in ix.get(k, {}).get(r['alak_norm'], {}).items(): v[(s, l)] += n
    st = {s for s, l in v}
    os_ = 'nincs_token' if not v else ('igazol' if st == {r['uj']} else ('regit_adja' if r['regi'] in st else 'mas:' + ','.join(sorted('%s/%s' % x for x in v))))
    tag = 'stepbible' in r['tanu_csaladok']
    c[(r['ok'], r['allapot'], os_ if not os_.startswith('mas') else 'mas', 'TAGNT' if tag else '-')] += 1
    alak[(r['alak_norm'], r['regi'], r['uj'], r['allapot'], tag, r['regi_tagnt_db'], r['regi_lxx_os_db'], r['regi_helyek'][:90])][os_] += 1
for k, n in sorted(c.items(), key=lambda x: -x[1]): print(n, k)
print()
for k, v in sorted(alak.items(), key=lambda x: str(x[0])): print(k, dict(v))
