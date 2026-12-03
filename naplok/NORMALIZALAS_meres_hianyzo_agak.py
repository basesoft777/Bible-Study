"""Mérés: a régi `jeloles_oka` azon ágai, amelyeknek az új `lapgen/bemenet/vizsgalt._jeloles`-ben nincs párja
(statikus leképezés a két függvény ágai szerint), motívumonként; csak olvas."""
import sys, os, re, collections
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GY = sys.argv[1]
sys.path.insert(0, os.path.join(GY, 'eszkozok'))
import szerep_kizart as SZKZ

with open(os.path.join(GY, 'adat', 'jeloltek.tsv'), encoding='utf-8') as f:
    sorok = [l.rstrip('\n').split('\t') for l in f if l.strip() and not l.startswith('#')]
fej, sorok = sorok[0], sorok[1:]
ix = {n: i for i, n in enumerate(fej)}
cel = [r for r in sorok if r[ix['jelolt_tipus']] == 'elofordulas' and r[ix['dontes']] in ('elutasítva', 'nyitva')]

HIANYZO = [  # (címke, a régi ág szövegének felismerője)
    ('scan + TSK együtt', lambda sz: sz.startswith('TSK-ajánlás') and 'gépi Strong-keresés' in sz
     or sz.startswith('gépi Strong-keresés') and 'TSK-ajánlással' in sz),
    ('rokon szópár (±1 vers)', lambda sz: sz.startswith('gépi szópár-keresés') and '/' in sz),
    ('motívumközi mérés', lambda sz: sz.startswith('motívumközi')),
    ('Seol-ablak', lambda sz: 'Seol-ablak' in sz),
    ('visszakeresés', lambda sz: sz.startswith('gépi visszakeresés')),
    ('nevesített tanító', lambda sz: sz.startswith('nevesített tanító')),
    ('BDB', lambda sz: sz.startswith('szótári felvetés')),
    ('study / döntési fájl', lambda sz: sz == 'a tanulmány felvetése'),
    ('általános scope=', lambda sz: sz == 'gépi keresés'),
]
db = collections.Counter()
minta = {}
for r in cel:
    _, sz = SZKZ.jeloles_oka(r[ix['forras_kereses']])
    for cimke, f in HIANYZO:
        if f(sz):
            db[(cimke, r[ix['id']])] += 1
            minta.setdefault(cimke, r[ix['forras_kereses']][:80])
            break
osszes = collections.Counter()
for (c, m), n in sorted(db.items()):
    print('%-24s %-15s %d' % (c, m, n))
    osszes[m] += n
print('motívumonként:', dict(osszes), 'összesen:', sum(osszes.values()))
for c, x in minta.items():
    print('minta |', c, '|', x)
