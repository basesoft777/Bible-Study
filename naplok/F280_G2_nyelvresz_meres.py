"""Csak olvaso meres: motivumonkent a 4. szakasz modelljenek heber/gorog nyelvresz-szavai, es a heber szavak LXX-parjai."""
import os, sys, traceback
sys.stdout.reconfigure(encoding='utf-8'); sys.stderr.reconfigure(encoding='utf-8')
GYOKER = sys.argv[1]
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
from lapgen import bemenet, fo
from lapgen.szoveg import MotivumId
from lapgen.szamitas import szocikkek as SZ
from lapgen.bemenet import szotari as szotari_be

ids = []
for sor in open(os.path.join(GYOKER, 'adat', 'elofordulasok.tsv'), encoding='utf-8'):
    if sor.startswith('#') or sor.startswith('id\t'):
        continue
    k = sor.split('\t')[0]
    if k and k not in ids:
        ids.append(k)
b = bemenet.Bemenet(GYOKER)
parok = szotari_be.b36_lxx_parok(b)
print('motivum\theber_n\tgorog_n\theber_strong\tgorog_strong\tsorok_strongjai\tlxx_pár_heberszavanként\thiba')
for kod in ids:
    m = MotivumId(kod)
    try:
        korny = fo.Kornyezet(b, m, fo.Mod.MUNKA)
        mod = SZ.szamit(korny)
        h = [r for r in mod.nyelvek if r.nyelv.value == 'heber'][0]
        g = [r for r in mod.nyelvek if r.nyelv.value == 'gorog'][0]
        hs = [sz.strong.kod for sz in h.szavak]; gs = [sz.strong.kod for sz in g.szavak]
        sorok = bemenet.b03_elofordulasok(b, m)
        mind = sorted({s.kod for so in sorok for s in so.strongok})
        t = SZ.tarsulas(b)
        lx = []
        for sz in h.szavak:
            v = parok.versek(sz.strong)
            tr = t.tarsak(sz.strong)
            lx.append('%s: %s vers, tars=%s' % (sz.strong.kod, 'nincs sor' if v is None else len(v),
                                                  ','.join('%s(%d)' % (x.kod, n) for x, n in tr) or '-'))
        print('\t'.join([kod, str(len(hs)), str(len(gs)), ','.join(hs), ','.join(gs), ','.join(mind), '; '.join(lx), '']))
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)[-1]
        print('\t'.join([kod, '', '', '', '', '', '', '%s: %s [%s:%d]' % (type(e).__name__, ' '.join(str(e).split())[:300], os.path.relpath(tb.filename, GYOKER), tb.lineno)]))
    sys.stdout.flush()
