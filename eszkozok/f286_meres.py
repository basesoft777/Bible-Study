"""F286-lista mérése egy lapkönyvtáron (F241 D19, a gazda 8): a számolt helyek (dontes=el, nem 'nem_hamis', 162 sor)
idézete él-e a lap látható szövegében (a lapgen_helyszam.latszo normalizálásával, darabszám szerint).
Használat: python eszkozok/f286_meres.py <lapkönyvtár> [kimenet.tsv]. Korlát: ha a javított mondat az idézett
szót megtartja (pl. H:964–972, „אָבַל (ával)”), a hely élőnek számít; ezeket a jelentés kézzel sorolja.
"""
import collections
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, 'eszkozok')
import lapgen_helyszam as hsz
lapok = os.path.expanduser(sys.argv[1]); ki = sys.argv[2] if len(sys.argv) > 2 else None
sor = [l.rstrip('\n').split('\t') for l in open('naplok/F286_olvasoi_talalatok.tsv', encoding='utf-8') if not l.startswith('#')]
fej = sor[0]; sor = [dict(zip(fej, s)) for s in sor[1:] if len(s) > 3]
szov = {}
for lap in hsz.LAPOK:
    t = open(os.path.join(lapok, 'lexikon', lap + '_TUDOMANYOS.md'), encoding='utf-8').read()
    szov[lap] = (hsz.latszo(t), hsz.nyers(t))
csop = collections.defaultdict(list)
for i, s in enumerate(sor, 1):
    if s['dontes'] != 'el' or s['s1_itelet'].startswith('nem_hamis'):
        continue
    csop[(s['lap'], hsz.latszo(s['idezet']))].append(i)
allapot = {}
for (lap, q), idx in csop.items():
    l, n = szov[lap]
    db = l.count(q) if q else 0
    if db == 0:
        nq = hsz.nyers(sor[idx[0]-1]['idezet'])
        db = n.count(nq) if nq else 0
    for k, i in enumerate(idx):
        allapot[i] = 'elo' if k < db else 'eltunt'
c = collections.Counter((sor[i-1]['lap'][0], a) for i, a in allapot.items())
print('élő T/H/I: %d/%d/%d (összesen %d / %d)' % (c[('T','elo')], c[('H','elo')], c[('I','elo')], sum(v for k, v in c.items() if k[1]=='elo'), len(allapot)))
if ki:
    with open(ki, 'w', encoding='utf-8') as f:
        f.write('sorszam\tlap\tsor\tkulcs\tallapot\n')
        for i in sorted(allapot):
            s = sor[i-1]; f.write('\t'.join([str(i), s['lap'], s['sor'], s['kulcs'], allapot[i]]) + '\n')
