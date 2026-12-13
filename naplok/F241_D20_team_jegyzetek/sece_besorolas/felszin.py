"""Kiegészítő jellemzők: a SECE-alak mint Macula-felszíni alak (szo mássalhangzói, előtag nélkül) és a SECE-lemma minden Strongja glosszával."""
import collections, os, sys
sys.stdout.reconfigure(encoding='utf-8')
gy = sys.argv[1]
sys.path.insert(0, os.path.join(gy, 'eszkozok'))
import folt_szamlalo as fs
import lxx_strong_javitas as LXJ
r = [l.rstrip('\n').split('\t') for l in open(sys.argv[2], encoding='utf-8')]
kell = {x[6] for x in r[1:]}
szo = collections.defaultdict(collections.Counter)  # szo-mássalhangzó -> (lemma, strong, gloss)
lst = collections.defaultdict(collections.Counter)
for t, g, _ in LXJ.macula_tokenek(os.path.join(gy, 'konkordancia'), LXJ.javitasok(gy)):
    s = fs.massalhangzo(t['szo']).replace('־', '')
    if s in kell:
        szo[s][(fs.massalhangzo(t['lemma']), t.get('strong', ''), t.get('gloss', ''))] += 1
    l = fs.massalhangzo(t['lemma'])
    if l in kell:
        lst[l][(t.get('strong', ''), t.get('gloss', ''))] += 1
gl = {}
for l in open(os.path.join(gy, 'adat/glosszak_heber_hu.tsv'), encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) > 4 and f[0].startswith('H'): gl.setdefault(f[0], f[4])
def sg(c):
    by = collections.Counter()
    for (st, g), n in c.items(): by[st] += n
    return '; '.join('%s(%s)×%d' % (st, gl.get('H%04d' % int(st[1:]) if st[1:].isdigit() else st, '?'), n) for st, n in by.most_common(6))
r[0] += ['sece_mint_szo', 'sece_l_minden_strong']
for x in r[1:]:
    x += ['; '.join('%s/%s/%s×%d' % (k[0], k[1], k[2], n) for k, n in szo[x[6]].most_common(4)), sg(lst[x[6]])]
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join('\t'.join(x) for x in r) + '\n')
