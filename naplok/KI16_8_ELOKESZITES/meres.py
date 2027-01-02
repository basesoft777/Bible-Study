#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""meres.py -- F241-KI16.8 előkészítés: a HAMART-001 és az ISTENTISZT-001 próza számainak és szóállításainak újramérése.

Csak olvas; a kimenet a képernyő. A gép gyökeréből: python naplok/KI16_8_ELOKESZITES/meres.py
"""
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
GY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def tsv(rel):
    with open(os.path.join(GY, *rel.split('/')), encoding='utf-8-sig') as f:
        s = [x.rstrip('\r\n').split('\t') for x in f if x.strip() and not x.startswith('#')]
    return s[0], s[1:]


def vers_szotar(rel):
    d = collections.OrderedDict()
    for r in tsv(rel)[1]:
        d.setdefault(r[0], []).append(r)
    return d


OSZ = vers_szotar('konkordancia/TAHOT_kivonat.tsv')
USZ = vers_szotar('konkordancia/TAGNT_kivonat.tsv')
KAR = {r[0]: r[1] for r in tsv('konkordancia/Karoli_1908.tsv')[1]}


def strongok(v):
    return [r[1] for r in OSZ.get(v, USZ.get(v, []))]


def helyek(*s):
    return [v for d in (OSZ, USZ) for v in d if all(x in [r[1] for r in d[v]] for x in s)]


def ki(cim, *ert):
    print('%-58s %s' % (cim, ' '.join(str(e) for e in ert)))


def bont(h):
    m = re.match(r'(.+ \d+):(\d+)-(\d+)$', h)
    return ['%s:%d' % (m[1], i) for i in range(int(m[2]), int(m[3]) + 1)] if m else [h]


fej, sorok = tsv('adat/elofordulasok.tsv')
E = [dict(zip(fej, r)) for r in sorok]
for mid in ('HAMART-001', 'ISTENTISZT-001'):
    s = [e for e in E if e['id'] == mid]
    v = [x for e in s for x in bont(e['igehely'])]
    ki(mid + ' sor / vers', len(s), len(v))
    ki('  könyvenként', dict(collections.Counter(e['igehely'].split(' ')[0] for e in s)))
    ki('  tartomány', [e['igehely'] for e in s if '-' in e['igehely']])
    ki('  tematikus', [e['igehely'] for e in s if e['gerinc_elem'].startswith('tematikus')])
    ki('  nincs Károli-vers', [x for x in v if x not in KAR])
H = [e for e in E if e['id'] == 'HAMART-001']
g = [x for e in H if e['igehely'].startswith('1Móz') for x in bont(e['igehely'])]
ki('adámá a genezisi versekben', [x for x in g if 'H0127' in strongok(x)])
ki('strong=H0127 genezisi sorok', [e['igehely'] for e in H if e['strong'] == 'H0127' and e['igehely'].startswith('1Móz')])
for s in ('H0779', 'H0127', 'H6093', 'H2403', 'H2555', 'H7843', 'H1941', 'G1944', 'G2671', 'G5356', 'G5351', 'G1311'):
    h = helyek(s)
    ki(s + ' versek, első', len(h), h[:1], h if len(h) < 10 else '')
ki('árar az 1Mózben', [v for v in helyek('H0779') if v.startswith('1Móz')])
for p in (('H4390', 'H2555'), ('H8085', 'H2555'), ('H4393', 'H2555'), ('H6975', 'H1863'), ('H4229', 'H0127'),
          ('H0779', 'H0127'), ('H6093', 'H0127'), ('H7043', 'H0127'), ('H7843', 'H2555'),
          ('G5351', 'G1093'), ('G1311', 'G1093'), ('G5356', 'G1093'), ('G0173', 'G5146')):
    ki('+'.join(p), helyek(*p))
for v in ('1Móz 6:11', '1Móz 6:12', '1Móz 6:13', '1Móz 6:17', '1Móz 9:11', '1Móz 9:15', '1Móz 8:21', '1Móz 6:5',
          '1Móz 3:14', '1Móz 4:10', '1Móz 4:11', '1Móz 5:29', '1Móz 12:3', '1Móz 9:20', '1Móz 4:2', '1Móz 4:3', '5Móz 28:18',
          '5Móz 21:23', 'Ez 12:19', 'Ez 7:23', 'Ez 8:17', 'Ez 28:16', 'Sof 1:2', 'Sof 1:3', 'Zsolt 14:1', 'Zsolt 53:2',
          '1Kir 13:34', '1Kir 14:15', '2Kir 17:23', 'Ámós 9:8', 'Jób 16:18', 'Jób 31:38', 'Ez 7:2', 'Ez 7:6', 'Ámós 8:2',
          'Hós 4:1', 'Hós 4:2', 'Hós 4:3', 'Ézs 24:5', 'Ézs 24:6', 'Jer 12:4', 'Jer 23:10', 'Jer 51:46', 'Zsolt 74:20', 'Mik 6:12',
          'Sof 1:9', 'Ézs 60:18', '1Móz 3:17'):
    k = ['H0779', 'H0127', 'H6093', 'H2403', 'H2555', 'H7843', 'H4390', 'H4393', 'H8085', 'H7043', 'H7451', 'H0776',
         'H7093', 'H6440', 'H0423', 'H0056', 'H1288', 'H1818', 'H7045', 'H4229', 'H1320']
    a = strongok(v)
    ki(v, [x for x in k if x in a], {x: a.count(x) for x in k if a.count(x) > 1})
bl = tsv('naplok/F123_teljesseg_HAMART-001_blokkok.tsv')
c = collections.defaultdict(set)
for r in bl[1]:
    c[(r[0], r[1])].add(r[2])
ki('HAMART blokkok (strong, nf63e)', {k: len(v) for k, v in c.items() if k[0] in ('strong', 'nf63e')})
ki('  strong-blokkok egyesítve', len(set().union(*[v for k, v in c.items() if k[0] == 'strong'])))
for f in ('naplok/F123_teljesseg_HAMART-001.tsv', 'naplok/F194_teljesseg_ISTENTISZT-001.tsv'):
    r = tsv(f)[1]
    ki(f, dict(collections.Counter(x[0] for x in r)), 'vers:',
       {h: len({x[1] for x in r if x[0] == h}) for h in {x[0] for x in r}})
jf, jr = tsv('adat/jeloltek.tsv')
J = [dict(zip(jf, r)) for r in jr]
for mid in ('HAMART-001', 'ISTENTISZT-001'):
    d = [j for j in J if j['id'] == mid and j['jelolt_tipus'] == 'elofordulas']
    b = [(j['igehely'], int(m[1])) for j in d for m in [re.match(r'Összesítő sor (\d+) versre', j['indoklas'])] if m]
    ki(mid + ' összesítő sorok (sor, vers)', len(b), sum(x[1] for x in b))
    bh = {x[0] for x in b}
    eg = [j for j in d if j['dontes'] == 'elutasítva' and not j['indoklas'].startswith('Összesítő sor')]
    ki('  egyenként elutasított sor / vers', len(eg), len({x for j in eg for x in bont(j['igehely'])}))
ujh = [e for e in H if e['igehely'].split(' ')[0] in ('Róm', 'Gal', 'Zsid', 'Jel')]
for e in ujh + [dict(igehely='Ján 7:49', strong='')]:
    for v in bont(e['igehely']):
        ki('  ' + v, [(r[1], r[2], r[7]) for r in USZ.get(v, []) if r[1][:5] in
                     ('G1944', 'G2671', 'G5356', 'G5351', 'G1311', 'G2652', 'G1883', 'G1093', 'G0173', 'G5146')])
I = [e for e in E if e['id'] == 'ISTENTISZT-001']
for e in I:
    v = e['igehely']
    s = OSZ.get(v) or USZ.get(v)
    n = [i for i, r in enumerate(s) if r[1] in ('H8034', 'G3686')]
    ki('név utáni szó ' + v, [[(r[1], r[2]) for r in s[i:i + 3]] for i in n], 'hívás:', sum(r[1] in ('H7121', 'G1941') for r in s))
ki('H7121+H8034 / G1941+G3686', len(helyek('H7121', 'H8034')), len(helyek('G1941', 'G3686')), helyek('G1941', 'G3686'))
ki('G1941 versek', len(helyek('G1941')))
sf, sr = tsv('konkordancia/SECE_H_teljes.tsv')
gz = [r[2] for r in sr if r[0] == 'H7121'][0].split('Greek: ')[1].split(' Derivation')[0].split(', ')
ki('SECE H7121 görög megfelelő: felsorolt / különböző', len(gz), len(set(gz)), [x for x, n in collections.Counter(gz).items() if n > 1])
kf, kr = tsv('adat/kapcsolatok.tsv')
for mid in ('HAMART-001', 'ISTENTISZT-001'):
    ki(mid + ' kapcsolat', dict(collections.Counter(r[5] for r in kr if r[2] == mid)))
for h, f in (('1Móz', 'genesis'), ('2Móz', 'exodus'), ('5Móz', 'deuteronomy'), ('Zsolt', 'psalms-lxx'), ('1Kir', None), ('Jóel', 'joel'), ('Sof', 'zephaniah'), ('2Kir', None)):
    jel = {'1Móz': ['1Móz 3:14', '1Móz 3:17', '1Móz 3:18', '1Móz 4:11', '1Móz 5:29', '1Móz 6:11', '1Móz 6:12', '1Móz 6:13', '1Móz 6:17', '1Móz 12:3', '1Móz 4:26', '1Móz 12:8', '1Móz 13:4', '1Móz 21:33', '1Móz 26:25'],
           '2Móz': ['2Móz 33:19', '2Móz 34:5'], '5Móz': ['5Móz 21:23'], 'Zsolt': ['Zsolt 116:4', 'Zsolt 116:13', 'Zsolt 116:17'],
           '1Kir': ['1Kir 18:24', '1Kir 18:25', '1Kir 18:26'], '2Kir': ['2Kir 5:11'], 'Jóel': ['Jóel 2:32'], 'Sof': ['Sof 3:9']}[h]
    mappa = os.path.join(GY, 'konkordancia', 'LXX_OS')
    for fn in ([f + '.tsv'] if f else sorted(os.listdir(mappa))):
        if not fn.endswith('.tsv') or not os.path.exists(os.path.join(mappa, fn)):
            continue
        t = tsv('konkordancia/LXX_OS/' + fn)
        if 'igehely_karoli' not in t[0]:
            continue
        ix = t[0].index('igehely_karoli')
        for v in jel:
            sz = [r[t[0].index('szoalak')] for r in t[1] if r[ix] == v]
            if sz:
                ki('LXX ' + v, ' '.join(sz))
for v in ('ApCsel 2:21', 'Róm 10:13', 'ApCsel 22:16', '1Kor 1:2', 'Jel 11:18', 'Jel 19:2'):
    ki(v, ' '.join(r[2] + ('' if 'NA28' in r[7] and 'TR' in r[7] else '{' + r[7] + '}') for r in USZ[v]))
    ki('  SBLGNT', [r[4] for r in tsv('konkordancia/SBLGNT_apparatus.tsv')[1] if r[0] == v])
vf, vr = tsv('konkordancia/Vulgata_Clementina.tsv')
for v in ('2Móz 34:5', 'ApCsel 22:16'):
    ki('Vulgata ' + v, [r[3] for r in vr if r[0] == v])

# --- A három keresés (Módszertan) mai száma a mérőeszköz függvényeivel, a lapba írt mérés listájával összevetve
sys.path[:0] = [os.path.join(GY, 'eszkozok'), os.path.join(GY, 'naplok')]
os.chdir(GY)
import teljesseg_meres as T  # noqa: E402
import F123_ISTTELJ_meres as M  # noqa: E402

ALAK = T.szotari_tabla(os.path.join(GY, 'adat', 'szoto', 'karoli_szotari_alak.tsv'))
BVJ, TVJ = T.olvas(os.path.join(GY, 'adat', 'bdb_vers_jelentes.tsv')), T.olvas(os.path.join(GY, 'adat', 'thayer_vers_jelentes.tsv'))


def osszevet(cim, mai, fajl, halo):
    regi = {r[1] for r in tsv(fajl)[1] if r[0] == halo}
    ki(cim, 'ma', len(mai), 'a lapon', len(regi), 'új:', sorted(set(mai) - regi), 'kiesett:', sorted(regi - set(mai)))


HS = 'G1311+G1944+G2671+G5351+G5356+H0056+H0127+H0423+H0779+H2403+H2555+H6093+H6975+H7451+H7843'.split('+')
HT, IT = 'naplok/F123_teljesseg_HAMART-001.tsv', 'naplok/F194_teljesseg_ISTENTISZT-001.tsv'
KS = {'átok', 'átkoz', 'átkozott', 'megátkoz', 'elátkoz', 'romlás', 'megront', 'elront', 'romol', 'megromol', 'erőszak', 'tövis'}
osszevet('HAMART szókeresés', {v for s in HS for v in helyek(s)}, HT, 'strong')
osszevet('HAMART Károli-keresés', T.halo_karoli(KS, KAR, ALAK), HT, 'karoli')
osszevet('HAMART szótári helyek', T.halo_szotar(HS, BVJ, TVJ), HT, 'szotar')
osszevet('ISTENTISZT szókeresés', set(helyek('H7121', 'H8034')) | set(helyek('G1941', 'G3686')), IT, 'strong')
osszevet('ISTENTISZT szótári helyek', T.halo_szotar(['H7121', 'G1941'], BVJ, TVJ), IT, 'szotar')
NEV = T.halo_karoli(M.KAROLI_NEV, KAR, ALAK)
ISTK = set(T.halo_karoli(M.KAROLI_LEMMA, KAR, ALAK))
for lem in (M.KAROLI_HIV, M.KAROLI_KIALT):
    ISTK |= {v for v in T.halo_karoli(lem, KAR, ALAK) if v in NEV}
osszevet('ISTENTISZT Károli-keresés', ISTK, IT, 'karoli')
