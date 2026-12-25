#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3, D98: a négy lap (HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001) szavaira eső nyitott LSJ- és LXX-helyek névsora.

    python naplok/BEOLVASZTAS/tobbi/nyitott_negy_lap.py

A szólista a lapgenerátoré (gerinc és perem; mint a `thayer/nyitott_negy_lap.py`). Nyitott hely: a `lsj_zaras.tsv` `nyitott`
sora, és az `lxx_kiserolap.tsv` azon tokenje, amely nincs az `lxx_irhato.tsv`-ben (Strongja a régi és az új is). `szint`:
`szolista` (a lap saját szava) vagy `emlites` (a szám a kész lap más helyén áll). Kimenet: nyitott_negy_lap.tsv.
"""
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True
ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
sys.path.insert(0, os.path.join(GY, 'eszkozok'))
LAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')
FEJ = ('szint', 'lap', 'strong', 'szakasz', 'osztaly', 'hely', 'ok')


def tabla(nev):
    with open(os.path.join(ITT, nev), encoding='utf-8') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.strip('\r') and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]]


def main():
    import ellenoriz as E
    import general as G
    import lexikon_general as LG
    idk = G.elofordulasok_id_szerint(G.tsv_beolvas(os.path.join(GY, 'adat', 'elofordulasok.tsv'))[1])
    lapja, emlit = collections.defaultdict(set), collections.defaultdict(set)
    for m in LAPOK:
        tok = LG.motivum_strong_tokenek(idk.get(m, []))
        szavak = {str(E._strong_padded(t)) for t in list(tok) + list(LG.rokon_szavak_strongok(idk.get(m, []), tok))}
        if not szavak:
            sys.exit('HIBA: üres szólista: ' + m)
        for s in szavak:
            lapja[s].add(m)
        with open(os.path.join(GY, 'lexikon', m + '_TUDOMANYOS.md'), encoding='utf-8') as f:
            for n in re.findall(r'\bG(\d{1,4})\b', f.read()):
                emlit['G%04d' % int(n)].add(m)
        print('%s: %d saját szó' % (m, len(szavak)))
    helyek = [((r['strong'],), 'lsj', '-', r['ok']) for r in tabla('lsj_zaras.tsv') if r['allapot'] == 'nyitott']
    irhato = {r['xml_id'] for r in tabla('lxx_irhato.tsv')}
    lxx = [r for r in tabla('lxx_kiserolap.tsv') if r['xml_id'] not in irhato]
    helyek += [(tuple(x for x in dict.fromkeys((r['regi'], r['uj'])) if x), 'lxx', '%s %s (%s)' % (
        r['karoli'], r['gorog_lxx'], r['xml_id']), '%s → %s: %s' % (r['regi'], r['uj'] or 'nincs', r['allapot'])) for r in lxx]
    ki = []
    for strongok, osztaly, hely, ok in helyek:
        for s in strongok:
            for szint, hol in (('szolista', lapja), ('emlites', emlit)):
                lap = [m for m in LAPOK if m in hol.get(s, ()) and not (szint == 'emlites' and m in lapja.get(s, ()))]
                if lap:
                    ki.append((szint, ';'.join(lap), s, '', osztaly, hely, ok))      # az LSJ és az LXX nem szakaszos
    ki.sort(key=lambda x: (x[0] != 'szolista', x[1:6]))
    with open(os.path.join(ITT, 'nyitott_negy_lap.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# GENERÁLT: naplok/BEOLVASZTAS/tobbi/nyitott_negy_lap.py | scope=a négy lap szavai × %d nyitott LSJ-sor és %d nyitott '
                'LXX-token | forras=lsj_zaras.tsv + lxx_kiserolap.tsv + lxx_irhato.tsv + lexikon/*.md | ts=2026-12-25\n'
                % (len(helyek) - len(lxx), len(lxx)))
        f.write(''.join('\t'.join(x) + '\n' for x in [FEJ] + ki))
    print('nyitott LSJ %d, LXX %d; saját szón %d, említett szón %d' % (
        len(helyek) - len(lxx), len(lxx), sum(x[0] == 'szolista' for x in ki), sum(x[0] == 'emlites' for x in ki)))
    for (szint, lap, s, _sz, osztaly), n in sorted(collections.Counter(x[:5] for x in ki).items()):
        print('  %s | %s | %s | %s | %d' % (szint, lap, s, osztaly, n))


if __name__ == '__main__':
    main()
