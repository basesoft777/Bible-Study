"""Mérés: a motívumok elutasított sorainak ok-címkéi (a régi `elutasitas_oka` mintaszótára szerint) közül melyiknek
nincs `ok_cella` / `ok_leiras_cella` sora az olvasói névtáblában (B65); csak olvas."""
import sys, os, collections
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

GY = sys.argv[1]
sys.path.insert(0, os.path.join(GY, 'eszkozok'))
import szerep_kizart as SZKZ


def tsv(ut):
    with open(ut, encoding='utf-8') as f:
        s = [l.rstrip('\n').split('\t') for l in f if l.strip() and not l.startswith('#')]
    return s[0], s[1:]


fej, sorok = tsv(os.path.join(GY, 'adat', 'jeloltek.tsv'))
ix = {n: i for i, n in enumerate(fej)}
nfej, nsor = tsv(os.path.join(GY, 'adat', 'olvasoi_nevtabla.tsv'))
ok_cella = {r[1] for r in nsor if r[0] == 'ok_cella'}
ok_leiras = {r[1] for r in nsor if r[0] == 'ok_leiras_cella'}
okut = os.path.join(GY, 'adat', 'elutasitasi_okok.tsv')
hiany = collections.defaultdict(set)
hiany_l = collections.defaultdict(set)
cimkek = collections.defaultdict(set)
for r in sorok:
    if r[ix['jelolt_tipus']] != 'elofordulas' or r[ix['dontes']] != 'elutasítva':
        continue
    mid = r[ix['id']]
    c = SZKZ.elutasitas_oka(r[ix['indoklas']], SZKZ.okok(mid, okut))
    cimke = SZKZ.olvasoi_ok(c[0] if isinstance(c, tuple) else c)
    cimkek[mid].add(cimke)
    if cimke not in ok_cella:
        hiany[mid].add(cimke)
megj = {}
for mid in cimkek:
    for k, v in SZKZ.ok_megjegyzesek(mid, okut).items():
        if v and k in cimkek[mid] and k not in ok_leiras:
            hiany_l[mid].add(k)
for mid in sorted(cimkek):
    print('%-15s címke %2d | ok_cella hiányzik %d | ok_leiras_cella hiányzik %d' % (
        mid, len(cimkek[mid]), len(hiany[mid]), len(hiany_l[mid])))
for mid in sorted(hiany):
    for c in sorted(hiany[mid])[:3]:
        print('   ', mid, '|', c[:70])
