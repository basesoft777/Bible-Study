#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV, egyszeri migráció (F241-KI23.9): a `heber_sorrend` / `valodi_sorrend` sorok szóhatáros TAHOT-próbája.

A forrás alakja egész szavakként, ebben a sorrendben, egymás mellett áll-e az indokban hivatkozott versben
(TAHOT_kivonat.tsv; az előtag- és toldalék-morfémák a szó részei; csak mássalhangzó). A geresszel rövidített szó a
versbeli szó elejével egyezik (a futam eleji ׳ az első szóé, a futam belsejében álló szó eleji ׳ az előzőé).
Ahol nem áll: az állapot `jelolt_marad`; a szöveg nem változik. Eredmény: naplok/BEOLVASZTAS/bdb_pr/
valodi_sorrend_proba.tsv (minden sor; az `elotag_elhagyasaval` oszlop csak tájékoztat, az ítéleten nem változtat).
`[--ir]`; a lista léte mellett nem fut újra. TSV: split / join.
"""
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import beolvaszt_maqqef_javit as M  # noqa: E402

GY = M.GYOKER
JEL = 'adat/bdb_forras_jelolt.tsv'
KI = 'naplok/BEOLVASZTAS/bdb_pr/valodi_sorrend_proba.tsv'
HIV = re.compile(r'\(TAHOT ([^)]+)\)')


def szavak(alak):
    """[(mássalhangzók, rövidítés-e)] a forrás alakjából."""
    ki = []
    for t in re.split('[ ־]+', alak):
        b = M.nv(t)
        if t.startswith('׳') and ki:
            ki[-1][1] = True
        eleje = t.startswith('׳') and not ki
        if b:
            ki.append([b, t.endswith('׳') or eleje])
        elif '׳' in t and ki:
            ki[-1][1] = True
    return [(b, r) for b, r in ki]


def toldalek_szavak():
    """{vers: [{szó előtaggal, szó előtag nélkül}]} — csak a tájékoztató oszlophoz."""
    versek = collections.OrderedDict()
    for s in M.olvas(M.ut('konkordancia', 'TAHOT_kivonat.tsv'))[1:]:
        p = s.split('\t')
        if len(p) > 3:
            versek.setdefault(p[0], []).append((p[1], p[2]))
    ki = {}
    for hely, toks in versek.items():
        w, elo = [], ''
        for st, alak in toks:
            a = M.nv(alak)
            if re.match(r'H900[1-9]$|H9010$', st):
                elo += a
                continue
            if st.startswith('H90') and w and not elo:
                w[-1] = {x + a for x in w[-1]}
            else:
                w.append({elo + a, a})
                elo = ''
        ki[hely] = w
    return ki


def elotag_nelkul_e(vers, minta):
    return any(all(any(x.startswith(b) if r else x == b for x in w) for w, (b, r) in zip(vers[i:], minta))
               for i in range(len(vers) - len(minta) + 1))


def all_e(vers, minta):
    return any(all(w.startswith(b) if r else w == b for w, (b, r) in zip(vers[i:], minta))
               for i in range(len(vers) - len(minta) + 1))


def main():
    ir = '--ir' in sys.argv
    if os.path.exists(os.path.join(GY, KI)):
        raise SystemExit('HIBA: már lefutott (%s megvan)' % KI)
    with open(os.path.join(GY, JEL), encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    n0 = next(i for i, s in enumerate(sorok) if s and not s.startswith('#'))
    ix = {c: i for i, c in enumerate(sorok[n0].split('\t'))}
    th = M.Tahot()
    elo = toldalek_szavak()
    eredeti = list(sorok)
    ki, stat, erintett = [], collections.Counter(), set()
    for n in range(n0 + 1, len(sorok)):
        m = sorok[n].split('\t')
        if len(m) <= ix['allapot'] or m[ix['hiba']] != 'heber_sorrend' or m[ix['allapot']] != 'valodi_sorrend':
            continue
        h = HIV.search(m[ix['indok']])
        if not h or h[1] not in th.vers:
            raise SystemExit('HIBA: nincs meg a hivatkozott vers: %r' % m[:2])
        minta = szavak(m[ix['forras_alak']])
        if len(minta) < 2:
            raise SystemExit('HIBA: egyszavas alak: %r' % m[:7])
        vers = [w for w, _ in th.vers[h[1]]]
        jo = all_e(vers, minta)
        ered = 'igazolt' if jo else 'nem_igazolt'
        stat[ered] += 1
        stat[ered + (' rövidítéssel' if any(r for _, r in minta) else ' teljes szavakkal')] += 1
        ki.append([m[ix[c]] for c in ('strong', 'sorszam', 'bdb_id', 'szo_sorszam', 'elofordulas', 'forras_alak')]
                  + [h[1], ' '.join(b + ('׳' if r else '') for b, r in minta), ered,
                     '' if jo else 'igen' if elotag_nelkul_e(elo[h[1]], minta) else 'nem'])
        stat['nem_igazolt, előtag nélkül állna'] += ki[-1][-1] == 'igen'
        if jo:
            continue
        jav = m[ix['indok']].partition('a szabály javaslata: ')[2]
        m[ix['indok']] = ('a szóhatáros TAHOT-próba nem igazolja: a forrás alakja nem áll egész szavakként, ebben a '
                          'sorrendben, egymás mellett (TAHOT %s); a sorrend nem változik; a szabály javaslata: %s'
                          % (h[1], jav))
        m[ix['allapot']] = 'jelolt_marad'
        m[ix['proveniencia']] = ('scope=%s | forras=archivum/bdb_egyreteg/valodi_sorrend_proba.py: TAHOT_kivonat.tsv '
                                 'szóhatáros próba | ts=2026-12-23' % m[ix['strong']])
        sorok[n] = '\t'.join(m)
        erintett.add(n)
    if {i for i, (a, b) in enumerate(zip(eredeti, sorok)) if a != b} != erintett or len(sorok) != len(eredeti):
        raise SystemExit('HIBA: az érintetlen sorok nem bájtazonosak')
    print(len(ki), dict(stat))
    if ir:
        with open(os.path.join(GY, JEL), 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(sorok))
        fej = ['# A `valodi_sorrend` sorok szóhatáros TAHOT-próbája (F241-KI23.9; archivum/bdb_egyreteg/'
               'valodi_sorrend_proba.py). Fogyasztó nem olvassa.',
               '# scope=adat/bdb_forras_jelolt.tsv valodi_sorrend | forras=TAHOT_kivonat.tsv | ts=2026-12-23',
               'strong\tsorszam\tbdb_id\tszo_sorszam\telofordulas\tforras_alak\tvers\tkeresett_szavak\teredmeny\telotag_elhagyasaval']
        with open(os.path.join(GY, KI), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(fej + ['\t'.join(r) for r in ki]) + '\n')
        print('írva')
    return 0


if __name__ == '__main__':
    sys.exit(main())
