"""Mérés: a régi `szerep_kizart.jeloles_oka` besorolja-e a jelöltnapló elutasított/nyitott előfordulás-sorait,
motívumonként és águnként; csak olvas."""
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
print('összes sor:', len(sorok))
print('motívumonként (összes):', dict(collections.Counter(r[ix['id']] for r in sorok)))

KESZ = {'ISTENTISZT-001', 'TEREMT-001', 'HAMART-001'}
cel = [r for r in sorok if r[ix['jelolt_tipus']] == 'elofordulas' and r[ix['dontes']] in ('elutasítva', 'nyitva')]
print('elutasított/nyitott előfordulás-sor:', len(cel))
ag = collections.Counter()
bukik = collections.Counter()
bukik_minta = collections.defaultdict(list)
for r in cel:
    mid = r[ix['id']]
    try:
        csop, sz = SZKZ.jeloles_oka(r[ix['forras_kereses']])
        cimke = ' '.join(re.sub(r'\(.*', '', sz).split()[:3])
        ag[(cimke, 'kész' if mid in KESZ else 'parkoló')] += 1
    except SZKZ.BeNemSorolhato:
        bukik[mid] += 1
        bukik_minta[mid].append(r[ix['forras_kereses']][:90])
print('\nregi besoroló: nem sorolható be, motívumonként:', dict(bukik))
for m, l in bukik_minta.items():
    for x in l[:4]:
        print('  ', m, '|', x)
print('\nágak (címke, kész/parkoló): sor')
for (c, k), n in sorted(ag.items(), key=lambda x: (-x[1])):
    print('  %4d  %-9s %s' % (n, k, c))
