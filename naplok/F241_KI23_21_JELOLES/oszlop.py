"""A `folytatas` oszlop hozzáírása a PRÓBAMÁSOLAT bdb_szakaszok.tsv táblájához (üres érték, három próbajel). Argumentum: a tábla útja."""
import sys
sys.stdout.reconfigure(encoding='utf-8')
ut = sys.argv[1]
assert 'scratch' in ut.replace('\\', '/').split('/'), 'csak próbamásolatra'
JEL = {('H7843', '10'): 'utalas', ('H7451', '17'): 'utalas', ('H8034', '8'): 'zarojel'}
s = open(ut, encoding='utf-8', newline='').read().split('\n')
fej = next(i for i, x in enumerate(s) if x and not x.startswith('#'))
f = s[fej].rstrip('\r').split('\t')
assert f[-1] == 'eredet' and 'folytatas' not in f, f
n = 0
for i in range(fej, len(s)):
    if not s[i].rstrip('\r'):
        continue
    cr = '\r' if s[i].endswith('\r') else ''
    m = s[i].rstrip('\r').split('\t')
    assert len(m) == len(f), i
    s[i] = '\t'.join(m + ['folytatas' if i == fej else JEL.get((m[0], m[2]), '')]) + cr
    n += 1
open(ut, 'w', encoding='utf-8', newline='').write('\n'.join(s))
print('oszlop hozzáírva, sor:', n - 1)
