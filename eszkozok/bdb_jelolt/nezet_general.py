#!/usr/bin/env python
"""A BDB sima szöveges nézete a gondozott szakasztáblából (F107; DT-F107c (d), felhasználó, 2026-10-18).

A nézet Strongonként: a `adat/bdb_szakaszok.tsv` sorainak `jel` + `szoveg` mezője egy szóközzel összefűzve (a `<sub>` gyakoriságszám
nélkül). A forrás javításai a táblában vannak (`eredet` oszlop); ráillesztés nincs.

A kimenet NEM a `konkordancia/BDB_teljes_unabridged.tsv` (az változatlan, DT-F107c (d)), és nem a repó: a `--ki` útvonalra íródik
(a brief `ir` mezője nem ad neki helyet). Formátum: a TSV-é (`Strong_padded`, `Strong_eredeti`, `Teljes_szocikk`).

  --ki PATH       a nézet írása
  --osszevet      a nézet összevetése a TSV-vel, osztályozva (azonos / sub / szokoz / forras_html / egyeb / nincs_a_nezetben)
TSV: split('\\t') / '\\t'.join, csv modul nélkül.
"""
import argparse
import collections
import datetime
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
from szakasz_bemenet import strong_nezet  # noqa: E402

GYOKER = os.path.dirname(os.path.dirname(ITT))
TABLA = os.path.join(GYOKER, 'adat', 'bdb_szakaszok.tsv')
TSV = os.path.join(GYOKER, 'konkordancia', 'BDB_teljes_unabridged.tsv')

JELOLES_TOREDEK = re.compile(r'href=|class=|<a |<font|<e |</|<p')


def ws(t):
    return re.sub(r'\s+', ' ', t).strip()


def olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    fej = sorok[2].split('\t')
    return [dict(zip(fej, s.split('\t'))) for s in sorok[3:] if s]


def general():
    tab = collections.OrderedDict()
    for r in olvas(TABLA):
        tab.setdefault(r['strong'], []).append(r)
    ki, stat = collections.OrderedDict(), collections.Counter()
    for st, sorok in tab.items():
        ki[st], _ = strong_nezet(sorok)
    return ki, tab, stat


def osszevet(nezet, tab):
    with open(TSV, encoding='utf-8', newline='') as f:
        tsv = [s.split('\t') for s in f.read().split('\n')[1:] if s]
    stat, minta = collections.Counter(), collections.defaultdict(list)
    for s in tsv:
        st, t = s[0], ws(s[2])
        if st not in nezet:
            stat['nincs_a_nezetben'] += 1
            continue
        v = ws(nezet[st])
        if v == t:
            stat['azonos'] += 1
            continue
        # a TSV `_N`-je: a tábla gyakorisag-értékei, egyenként egyszer
        t2 = t
        for x in tab[st]:
            for g in filter(None, x['gyakorisag'].split(',')):
                t2 = t2.replace('_' + g, '', 1)
        t2 = ws(t2)
        if v == t2:
            oszt = 'sub'
        elif re.sub(r'\s', '', v) == re.sub(r'\s', '', t2):
            oszt = 'szokoz'
        elif JELOLES_TOREDEK.search(v):
            oszt = 'forras_html'
        else:
            oszt = 'egyeb'
        stat[oszt] += 1
        if len(minta[oszt]) < 5:
            n = next((i for i, (a, b) in enumerate(zip(v, t2)) if a != b), min(len(v), len(t2)))
            minta[oszt].append('%s poz %d: nézet «%s» | TSV «%s»' % (st, n, v[max(0, n - 30):n + 30], t2[max(0, n - 30):n + 30]))
    return stat, minta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ki')
    ap.add_argument('--osszevet', action='store_true')
    a = ap.parse_args()
    nezet, tab, stat = general()
    print('NÉZET: %d Strong; %s' % (len(nezet), dict(stat)))
    if a.ki:
        if os.path.abspath(a.ki) == os.path.abspath(TSV):
            raise SystemExit('HIBA: a nézet nem írhatja a BDB_teljes_unabridged.tsv-t (DT-F107c (d))')
        with open(a.ki, 'w', encoding='utf-8', newline='\n') as f:
            f.write('Strong_padded\tStrong_eredeti\tTeljes_szocikk\n')
            for st, szoveg in nezet.items():
                ered = tab[st][0]['forras'].split(':')[1].split('#')[0]
                f.write('%s\t%s\t%s\n' % (st, ered, szoveg.replace('\t', ' ')))
        print('írva: %s' % a.ki)
    if a.osszevet:
        s, minta = osszevet(nezet, tab)
        print('ÖSSZEVETÉS a TSV-vel: %s' % dict(s.most_common()))
        for o, l in minta.items():
            for e in l:
                print('  %s\t%s' % (o, e))
    print('proveniencia: scope=F107 nézet | forras=eszkozok/bdb_jelolt/nezet_general.py%s | ts=%s' % (
        ' --osszevet' if a.osszevet else '', datetime.date.today().isoformat()))
    return 0


if __name__ == '__main__':
    sys.exit(main())
