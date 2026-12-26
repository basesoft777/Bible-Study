"""Szónézet-példa: két szó Károli-alakjai (darabszám), előfordulás, jelentéspontok, a másik nyelv megfelelői. Csak olvas."""
import sys, glob, re
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")
R = 'D:/Claude/Bible-Study/gallant-pare-7fc426/'
def sorok(p):
    fej = None
    for s in open(p, encoding='utf-8'):
        s = s.rstrip('\r\n')
        if not s or s.startswith('#'): continue
        m = s.split('\t')
        if fej is None: fej = m; continue
        yield dict(zip(fej, m))
CEL = {'H1486', 'G0536'}
alak = defaultdict(Counter); versek = defaultdict(set); konyv = defaultdict(set)
for p in glob.glob(R + 'adat/karoli_strong/parok_*.tsv'):
    for r in sorok(p):
        for s in (r.get('strong') or '').split('+'):
            s2 = re.sub(r'^([HG])0*(\d+)', lambda m: m.group(1) + m.group(2).zfill(4), s)
            if s2 in CEL:
                alak[s2][r['hu_szo'].lower()] += 1; versek[s2].add(r['vers']); konyv[s2].add(r['vers'].split()[0])
for s in sorted(CEL):
    print(s, 'pár', sum(alak[s].values()), 'vers', len(versek[s]), 'könyv', len(konyv[s]))
    print('  alakok:', alak[s].most_common(15))
# jelentéspontok és idézett versek
for fn, kul in (('adat/bdb_szakaszok.tsv', 'H1486'), ('adat/thayer_szakaszok.tsv', 'G0536')):
    pts = [r for r in sorok(R + fn) if r['strong'] == kul and r['utvonal'] not in ('cim', 'fej')]
    print(kul, 'pont', len(pts), [(r['utvonal'], (r.get('jel', '') + ' ' + r.get('szoveg', ''))[:60]) for r in pts[:14]])
bv = Counter(); 
for r in sorok(R + 'adat/bdb_vers_jelentes.tsv'):
    if r['strong'] == 'H1486' and r['szurt'] == '0' and r['utvonal'] not in ('fej', 'tagolatlan'): bv[r['utvonal']] += 1
print('H1486 idézett vers pontonként', bv.most_common())
tv = Counter()
for r in sorok(R + 'adat/thayer_vers_jelentes.tsv'):
    if r['strong'] == 'G0536' and r['utvonal'] != 'fej': tv[r['utvonal']] += 1
print('G0536 idézett vers pontonként', tv.most_common())
lxx = Counter()
for p in glob.glob(R + 'konkordancia/Macula_heber_*.tsv'):
    for r in sorok(p):
        if r.get('strong') == 'H1486' and r.get('gorog_lxx'): lxx[(r['gorog_lxx'], r.get('gorog_strong'))] += 1
print('H1486 LXX', lxx.most_common(5))
# Károli-alak × BDB-pont (H1486) és × Thayer-pont (G0536)
vp = defaultdict(set)
for r in sorok(R + 'adat/bdb_vers_jelentes.tsv'):
    if r['strong'] == 'H1486' and r['szurt'] == '0' and r['utvonal'] not in ('fej', 'tagolatlan'): vp[r['karoli_vers']].add(r['utvonal'])
for r in sorok(R + 'adat/thayer_vers_jelentes.tsv'):
    if r['strong'] == 'G0536' and r['utvonal'] != 'fej': vp[r['karoli_vers']].add(r['utvonal'])
for s in sorted(CEL):
    x = Counter()
    for p in glob.glob(R + 'adat/karoli_strong/parok_*.tsv'):
        for r in sorok(p):
            if any(re.sub(r'^([HG])0*(\d+)', lambda m: m.group(1) + m.group(2).zfill(4), t) == s for t in (r.get('strong') or '').split('+')):
                for u in (vp.get(r['vers']) or {'nincs idézve'}):
                    x[(r['hu_szo'].lower(), u)] += 1
                if r['hu_szo'].lower() in ('része', 'részed', 'örökségünk', 'első', 'által', 'való'):
                    print('  ', s, r['vers'], r['hu_szo'], sorted(vp.get(r['vers']) or []))
    print(s, sorted(x.items(), key=lambda kv: -kv[1])[:20])
