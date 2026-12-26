"""A név szerinti nyitott igehelyek bizonyítéklapja (csak olvas)."""
import os, re, sys
W = os.path.expanduser('~/wt-f241-ki23-5-szal')
sys.path.insert(0, W + '/naplok/BEOLVASZTAS/bdb_igehely')
from kozos import *
import kozos
sys.stdout.reconfigure(encoding='utf-8')
L = [l.rstrip('\n').split('\t') for l in open(sys.argv[1], encoding='utf-8') if l.strip() and not l.startswith('#')]
IG = {}
for d in itt('igehely_osszes.tsv'):
    IG.setdefault((d['strong'], d['sorszam']), []).append(d)
def vers(t):
    v = pv(t); w = macula().get(v)
    return '%s: %s' % (t, ' '.join(''.join(m[2] for m in x) for x in w)[:330]) if w else t + ': NINCS ILYEN VERS'
for strong, sz, en, hu, sefre, versek in L:
    t = szakaszok()[strong][sz]['szoveg']
    print('=' * 8, strong, 'sz' + sz, '| cél:', versek)
    for p in helyek(t, en) or [-1]:
        print('EN:', t[max(0, p - 170):p] + '⟦' + en + '⟧' + t[p + len(en):p + len(en) + 110] if p >= 0 else 'NINCS MEG: ' + t[:300])
    for k, j, h in magyar().get(strong, []):
        if j not in ('sz' + sz, 'teljes'): continue
        for p in helyek(h, hu)[:3]:
            print('HU %s:' % j, h[max(0, p - 80):p] + '⟦' + hu + '⟧' + h[p + len(hu):p + len(hu) + 50])
    n = 0
    for rid, hw, s, f in sefaria().get(snum(strong), []):
        s = re.sub(r'\s+', ' ', sima(s))
        for m in re.finditer(sefre, s):
            n += 1
            if n <= 3: print('S %s:' % f[:8], s[max(0, m.start() - 130):m.end() + 90])
    if not n: print('S: nincs találat /%s/ (%d szócikk)' % (sefre, len(sefaria().get(snum(strong), []))))
    for v in versek.split('|'):
        if v: print('V', vers(v))
    for d in IG.get((strong, sz), []):
        if d['regi'] and (d['regi'] in en or en in d['regi']): print('LISTA:', d['regi'], '→', d['uj'], '|', d['csoport'], '|', d['dontes'], '|', d['regi_vers'], d['uj_vers'])
