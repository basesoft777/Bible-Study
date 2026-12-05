import sys, re, glob, os
sys.stdout.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
els = {}
with open(os.path.join(ITT, '..', 'TEREMT001_generatorhibak_mechanizmus.tsv'), encoding='utf-8') as f:
    fej = f.readline().rstrip('\n').split('\t')
    for s in f:
        m = s.rstrip('\n').split('\t')
        if len(m) == len(fej) and m[fej.index('bizonyossag')] == 'valoszinu':
            els[m[0]] = m[fej.index('mechanizmus')]
fajl = sorted(glob.glob(os.path.join(ITT, 'velemeny_kimenet_*.md')))[-1]
mas = {}
for s in open(fajl, encoding='utf-8'):
    m = s.strip().strip('|').split('\t')
    if len(m) >= 2 and m[0].strip() in els:
        mas[m[0].strip()] = m[1].strip()
egyezik = [k for k in els if k in mas and mas[k] == els[k]]
elter = [k for k in els if k in mas and mas[k] != els[k]]
hiany = [k for k in els if k not in mas]
print(f'tételek: {len(els)}; második véleményben: {len(mas)}; egyezik: {len(egyezik)}; eltér: {len(elter)}; hiányzik: {len(hiany)}')
from collections import Counter
print('eltérések (első → második):', Counter((els[k], mas[k]) for k in elter).most_common())
with open(os.path.join(ITT, 'velemeny_osszevetes.tsv'), 'w', encoding='utf-8') as f:
    f.write('tetel\telso\tmasodik\tegyezik\n')
    for k in els:
        f.write('\t'.join([k, els[k], mas.get(k, ''), 'igen' if mas.get(k) == els[k] else 'nem']) + '\n')
