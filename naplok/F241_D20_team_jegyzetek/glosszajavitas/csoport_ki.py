import sys, json
sys.path.insert(0, '.')
import mero
cs = mero.csoportok(); t = mero.teljes()
J = mero.J
idez = {}
for f in ('itelet_vegleges.tsv', 'itelet_uj_vegleges.tsv'):
    for p in mero.tsv(mero.os.path.join(J, f)):
        if len(p) > 9 and p[6] == 'hiba':
            idez[(p[1], p[2])] = (p[7], p[9])
g = sys.argv[1]
for k, c in sorted(cs.items()):
    if c == g and k in t:
        print('%s|%s [%s] jel=%s ID=%r\n   FORRAS: %s\n   GL=%r' % (k[0], k[1], idez[k][0], t[k][0], idez[k][1], t[k][1][:230].replace('\n', ' '), t[k][2]))
