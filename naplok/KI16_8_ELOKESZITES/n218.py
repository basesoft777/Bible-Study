#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""n218.py -- N218: a kézi forrássorok javaslata. A lap „Forrás:” sorát a generátor saját bontójával számolja, a mai és
a javasolt szövegre; lapot nem generál, a motívumfájlt nem írja. Kimenet: naplok/KI16_8_ELOKESZITES/n218.tsv

    python naplok/KI16_8_ELOKESZITES/n218.py
"""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(ITT))
sys.path[:0] = [os.path.join(GY, 'eszkozok')]
from lapgen import bemenet, konfig  # noqa: E402
from lapgen.bemenet import motivum as MB  # noqa: E402

S = "forras=split('\\t')"
H, I = 'motivumok/HAMART-001.md', 'motivumok/ISTENTISZT-001.md'
TELJ, BLOKK = 'naplok/F123_teljesseg_HAMART-001.tsv', 'naplok/F123_teljesseg_HAMART-001_blokkok.tsv'
# (fájl, hely, régi részlet, új részlet)
CSERE = [
    (H, '1. szakasz, „A helyek rendje”', "forras=a próza szerzőjének számlálása, " + S[7:], 'forras=adat/elofordulasok.tsv (a próza szerzőjének számlálása)'),
    (H, 'Miért fontos, 1. szegmens', 'scope=adat/elofordulasok.tsv (id=HAMART-001, n=48; karoli_szo) | ' + S,
     'scope=id=HAMART-001 (49 sor; karoli_szo) | forras=adat/elofordulasok.tsv'),
    (H, 'Miért fontos, 3. szegmens', 'scope=adat/elofordulasok.tsv (HAMART-001, 1Móz-sorok, a tartományok versenként) × TAHOT_kivonat.tsv | strong=H0127',
     'scope=HAMART-001, 1Móz-sorok, a tartományok versenként | forras=adat/elofordulasok.tsv+TAHOT_kivonat.tsv | strong=H0127'),
    (H, 'Értelmezés, Remez, 4. szegmens', 'scope=naplok/F123_teljesseg_HAMART-001_blokkok.tsv halo=strong × TAHOT_kivonat.tsv | forras=naplok/F123_HAMART3_formula.py',
     'scope=halo=strong (naplok/F123_HAMART3_formula.py) | forras=%s+TAHOT_kivonat.tsv' % BLOKK),
    (H, 'Módszertan, 4. szegmens', 'scope=naplok/F123_teljesseg_HAMART-001.tsv (proveniencia-oszlop) | ' + S,
     'scope=HAMART-001 (proveniencia-oszlop) | forras=' + TELJ),
    (H, 'Módszertan, 5. szegmens', 'scope=adat/elofordulasok.tsv (id=HAMART-001, gerinc_elem=tematikus:…) | ' + S,
     'scope=id=HAMART-001, gerinc_elem=tematikus:… | forras=adat/elofordulasok.tsv'),
    (H, 'Módszertan, 6. szegmens', 'scope=naplok/F123_teljesseg_HAMART-001_blokkok.tsv halo=strong | forras=naplok/F123_HAMART3_formula.py',
     'scope=halo=strong (naplok/F123_HAMART3_formula.py) | forras=' + BLOKK),
    (H, 'Módszertan, 7. szegmens', 'scope=adat/jeloltek.tsv (HAMART-001; Jer 51:25, Hab 2:8, 2:17, Jón 3:8: elutasítva, DT685) | ' + S,
     'scope=HAMART-001; Jer 51:25, Hab 2:8, 2:17, Jón 3:8: elutasítva, DT685 | forras=adat/jeloltek.tsv'),
    (I, '1. szakasz, „A helyek rendje”', "forras=a próza szerzőjének számlálása, " + S[7:], 'forras=adat/elofordulasok.tsv (a próza szerzőjének számlálása)'),
    (I, 'Miért fontos, 4. szegmens', 'scope=adat/visszhang_megfelelok.tsv (ISTENTISZT-001, lxx) + az 5. szakasz Összesítése | ' + S,
     'scope=ISTENTISZT-001, lxx + az 5. szakasz Összesítése | forras=adat/visszhang_megfelelok.tsv'),
    (I, 'Értelmezés, Remez, 1. szegmens', 'scope=adat/kapcsolatok.tsv (id=ISTENTISZT-001) | ' + S, 'scope=id=ISTENTISZT-001 | forras=adat/kapcsolatok.tsv'),
    (I, 'Értelmezés, Drash, 2. szegmens', 'scope=adat/elofordulasok.tsv (id=ISTENTISZT-001) | ' + S, 'scope=id=ISTENTISZT-001 | forras=adat/elofordulasok.tsv'),
]
b = bemenet.Bemenet(GY)
UT = MB._jegyzek_utvonalak(b)
NEV = {}
for r in open(os.path.join(GY, 'adat', 'olvasoi_nevtabla.tsv'), encoding='utf-8'):
    m = r.rstrip('\r\n').split('\t')
    if len(m) > 2 and m[0] in ('forras', 'kezi_forrasfajl'):
        NEV[m[1]] = m[2]
NEV.setdefault('B45', 'a kapcsolat-tábla')     # ma nincs `forras` sora: javasolt új névtábla-sor
UJ_NEV = {TELJ: 'a szócikk teljességmérése', BLOKK: 'a csoportos kizárások listája'}   # javasolt kezi_forrasfajl-sorok


def olvasoi(sor):
    ut = dict(UT, **{f: 'uj:' + f for f in UJ_NEV})      # a javasolt névtábla-sorokkal
    return '; '.join(UJ_NEV.get(k[3:], NEV.get(k, k)) for _, k in MB._forrassor_bemenetei(b, sor.strip('*'), ut))


ki = ['\t'.join(['fajl', 'sor', 'hely', 'regi', 'uj', 'a_lapon', 'forras_sor_ma', 'forras_sor_utana', 'olvasoi_valtozas', 'kell_nevtabla_sor'])]
sorok = {f: open(os.path.join(GY, *f.split('/')), encoding='utf-8').read().split('\n') for f in (H, I)}
utana = {f: list(s) for f, s in sorok.items()}
hely = []
for f, h, r, u in CSERE:
    n = [i for i, s in enumerate(sorok[f]) if r in s and s.startswith('*Proveniencia')]
    if len(n) != 1 or sorok[f][n[0]].count(r) != 1:
        sys.exit('nem egyértelmű: %s %s %s' % (f, h, n))
    utana[f][n[0]] = utana[f][n[0]].replace(r, u)
    hely.append((f, n[0], h, r, u))
for f, i, h, r, u in hely:
    lapon = '1. szakasz' not in h
    ma, ut = (olvasoi(sorok[f][i]), olvasoi(utana[f][i])) if lapon else ('–', '–')
    ki.append('\t'.join([f, str(i + 1), h, r.replace('\t', '\\t'), u, 'igen' if lapon else 'nem', ma, ut,
                         'igen: szerkesztői jóváhagyásra' if ma != ut else 'nem',
                         'igen' if any(x in u.split('forras=')[1] for x in UJ_NEV) or 'kapcsolatok.tsv' in u else 'nem']))
with open(os.path.join(ITT, 'n218.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(ki) + '\n')
print('\n'.join('%s | %s | %s\n   ma: %s\n   utána: %s' % (x.split('\t')[0][10:], x.split('\t')[1], x.split('\t')[2], x.split('\t')[6], x.split('\t')[7]) for x in ki[1:]))
marad = [(f, i + 1) for f in utana for i, s in enumerate(utana[f]) if s.startswith('*Prov') and any("forras=" + m in s for m in konfig.KEZI_FORRAS_OLVASASI_MOD)]
print('marad beolvasásmódos forrássor:', marad)
