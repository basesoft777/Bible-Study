import sys
sys.path.insert(0, '.')
import mero
sys.path.insert(0, mero.R + '/eszkozok')
import szotari_glossza as S
cs = mero.csoportok(); t = mero.teljes()
idez = {}
for f in ('itelet_vegleges.tsv', 'itelet_uj_vegleges.tsv'):
    for p in mero.tsv(mero.os.path.join(mero.J, f)):
        if len(p) > 9: idez[(p[1], p[2])] = (p[6], p[8], p[9])
n = {}
for k, (jel, hu, gl) in t.items():
    if gl: continue
    g = S.alaklista_utani_glossza(jel, hu)
    if g:
        b, c, i = idez.get(k, ('?', '', ''))
        n.setdefault((b, c), []).append((k, g, i))
for k, v in n.items(): print(k, len(v))
for (b, c), v in n.items():
    if len(sys.argv) > 1 and b != sys.argv[1]: continue
    for k, g, i in v: print(b, c, k, repr(g), '| ID:', repr(i))
