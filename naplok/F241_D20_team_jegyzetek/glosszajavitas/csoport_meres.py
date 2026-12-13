import sys, json
sys.path.insert(0, '.')
import mero
cs = mero.csoportok(); t = mero.teljes()
for g in sys.argv[1:]:
    ks = [k for k, c in cs.items() if c == g and k in t]
    ok = [k for k in ks if t[k][2]]
    print(g, 'sorok', len(ks), 'glosszat kapott', len(ok), 'marad', len(ks) - len(ok))
