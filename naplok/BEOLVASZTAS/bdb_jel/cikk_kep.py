"""cikk_kep.py — egy fa (`--gyoker`) BDB-cikkszövege mind a szócikkre és a számozás-mérő eredménye, JSON-ba (`--ki`).

A fa SAJÁT `eszkozok/azonossag/meres.py`-jét és lapgen-függvényeit hívja; lapot nem generál."""
import argparse
import json
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--gyoker', required=True)
p.add_argument('--ki', required=True)
a = p.parse_args()
gy, ki = os.path.abspath(a.gyoker), os.path.abspath(a.ki)
sys.path.insert(0, os.path.join(gy, 'eszkozok', 'azonossag'))
import meres  # noqa: E402

fa = meres.Fa(gy)
e = fa.szamozas()
if e['hibak']:
    raise SystemExit('HIBA: %d szócikk nem renderelhető, pl. %s' % (len(e['hibak']), e['hibak'][:3]))
cikk = {st: fa.cikk('BDB', st)['t'] for st in sorted(fa.csoport('adat/bdb_szakasz_hu.tsv', 'strong'))}
par = {}
for (konyv, fv) in set(fa.mt_karoli()) | set(fa.heber_versek()):
    c = sorted(fa.karoli_szamai(konyv, fv))
    if c:
        par['%s %s' % (konyv, fv)] = c
# független próba: a mérő saját elemzője (`elemzo.hivatkozasok`) szerint a kiírt szám a héber eredeti Károli-párja-e
import elemzo_sajat as E  # noqa: E402
rossz, jo, ismeretlen = [], 0, 0
for st, t in cikk.items():
    n = E.normalizal(t)
    for h in E.hivatkozasok(t):
        for f, v in h.eredeti:
            c = fa.karoli_szamai(h.konyv, '%d:%d' % (f, v)) if h.konyv else set()
            # az elemző a „7:70 (héber számozás: 7:69), 72 (héber számozás: 7:71)” második számát nem veszi külön: a zárójel előtti szám dönt
            elott = re.search(r'(?:(\d+):)?(\d+) \(héber számozás: %d:%d\)' % (f, v), n[h.kezd:h.veg + 400])
            szam = '%s:%s' % (elott.group(1) or h.fej, elott.group(2)) if elott else '%d:%d' % (h.fej, h.vers)
            if szam in c:
                jo += 1
            elif c:
                rossz.append([st, h.konyv, '%d:%d' % (f, v), '%d:%d' % (h.fej, h.vers), sorted(c), n[max(0, h.kezd - 60):h.veg + 45]])
            else:
                ismeretlen += 1
                rossz.append([st, h.konyv or '?', '%d:%d' % (f, v), '%d:%d' % (h.fej, h.vers), [], n[max(0, h.kezd - 60):h.veg + 45]])
with open(ki, 'w', encoding='utf-8', newline='\n') as f:
    json.dump({'szamozas': e, 'cikk': cikk, 'par': par, 'atvaltas_rossz': rossz}, f, ensure_ascii=False)
print('szócikk: %d, biztos hiba: %d, kétértelmű: %d' % (len(cikk), sum(1 for x in e['sorok'] if not x[5]),
                                                       sum(1 for x in e['sorok'] if x[5])))
print('átváltott szám a független elemző szerint: jó %d, eltérő %d, ismeretlen könyvű %d' % (jo, len(rossz) - ismeretlen, ismeretlen))
