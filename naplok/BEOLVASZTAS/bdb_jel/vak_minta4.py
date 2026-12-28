"""vak_minta4.py — a mai csoportok (G0–G3, G0J–G3J; angol és magyar) vak mintájának pótlása (lap6.md, …).

  python vak_minta4.py --gyoker <munkamásolat>      (előtte: jel_csere.py)
A meglévő ítéletekből csak az számít, amely a mai listában is áll (`jel_tetelek.tsv` `itelet`). Csoportonként és nyelvenként
legalább 50 ítélt sor (50-nél kisebb csoportból minden sor); G0 és G0J: minden sor. +10% kontroll. Kimenet:
~/.pardes/ki23_5/vak7/lap6.md (…), vak/kulcs_jel4.tsv."""
import collections
import hashlib
import os
import random
import re
import sys

import vak_minta2 as V
from kozos import szotarak

NYELV = {'adat/bdb_szakaszok.tsv': 'angol', 'adat/forditasok.tsv': 'magyar'}
LAPMERET = 110
rnd = random.Random(2376)
if os.path.exists(os.path.join(V.ITT, 'vak', 'kulcs_jel4.tsv')) and '--ujra' not in sys.argv:
    raise SystemExit('a kulcs_jel4.tsv már megvan: a kiadott lapokat nem írom felül (--ujra nélkül)')
csop = collections.defaultdict(list)
for r in szotarak(V.ITT, 'jel_tetelek.tsv'):
    csop[(r['csoport'], NYELV[r['tabla']])].append(r)


def tetel_adat(tabla, kulcs, regi, uj, elof, cs):
    st, sz, s = V.cella(tabla, kulcs)
    k = [m.start() for m in re.finditer(re.escape(regi), s)][int(elof) - 1]
    x = V.tetel(st, sz, s, k, k + len(regi), uj, cs)
    return (st, sz, s, k, x) if x else None


tetelek, merleg, kimaradt = [], [], []
for (cs, ny), sorok in sorted(csop.items()):
    itelt = sum(r['itelet'] == 'helyes' for r in sorok)
    uj = [r for r in sorok if not r['itelet']]
    rnd.shuffle(uj)
    kell = len(uj) if cs.startswith('G0') else max(0, min(50, len(sorok)) - itelt)
    n = 0
    for r in uj:
        if n == kell:
            break
        x = tetel_adat(r['tabla'], r['kulcs'], r['regi'], r['uj'], r['elofordulas'], cs)
        if not x:
            kimaradt.append((cs, ny, r['kulcs'], r['regi']))
            continue
        n += 1
        tetelek.append(x + ({'csoport': cs, 'nyelv': ny, 'kontroll': 'nem', 'kulcs': r['kulcs'], 'elof': r['elofordulas'],
                             'regi': r['regi'], 'uj': r['uj'], 'kornyezet': r['kornyezet']},))
    merleg.append((cs, ny, len(sorok), itelt, n, len(uj)))
kell_kontroll = (len(tetelek) + 9) // 10
ki = V.kontrollok()
rnd.shuffle(ki)
db = 0
for tabla, kulcs, g, szo in ki:
    if db == kell_kontroll:
        break
    st, sz, s = V.cella(tabla, kulcs)
    x = V.tetel(st, sz, s[:g] + s[g + 1:], g - len(szo), g, szo + V.G, 'G2' if rnd.random() < 0.5 else 'G1')
    if not x or x[3] == 'jel_helye':
        continue
    db += 1
    ny = 'angol' if tabla.endswith('bdb_szakaszok.tsv') else 'magyar'
    tetelek.append((st, sz, s, g, x, {'csoport': 'KONTROLL', 'nyelv': ny, 'kontroll': 'igen', 'kulcs': kulcs,
                                      'elof': str(s[:g].count(V.G) + 1), 'regi': szo + V.G, 'uj': szo + V.G, 'kornyezet': '-'}))
rnd.shuffle(tetelek)
lapszam = max(1, (len(tetelek) + LAPMERET - 1) // LAPMERET)
lapok, kulcsok = [[] for _ in range(lapszam)], []
sor = lambda x: re.sub(r'\s+', ' ', x)  # noqa: E731
for i, (st, sz, s, k, (korny, helyes, masik, tip), m) in enumerate(tetelek):
    az = hashlib.sha1(('%s|%s|%s|%s|4' % (m['kulcs'], m['elof'], m['regi'], m['kontroll'])).encode('utf-8')).hexdigest()[:10]
    par = [helyes, masik]
    rnd.shuffle(par)
    idezet = ''.join('- idézett vers (%s): %s\n' % x for x in V.vers(st, sz, s, k))
    lapok[i % lapszam].append('### %s\n- szócikk: %s %s\n- környezet: %s\n%s- 1: %s\n- 2: %s\n' % (
        az, st, V.LEM.get(st, ''), sor(korny), idezet, sor(par[0]), sor(par[1])))
    kulcsok.append([az, m['csoport'], m['nyelv'], str(par.index(helyes) + 1), m['kontroll'], tip, 'lap%d' % (6 + i % lapszam), st,
                    m['kulcs'], m['elof'], m['regi'], m['uj'], m['kornyezet']])
if len({x[0] for x in kulcsok}) != len(kulcsok):
    raise SystemExit('HIBA: ütköző azonosító')
os.makedirs(V.KI, exist_ok=True)
for i, l in enumerate(lapok):
    with open(os.path.join(V.KI, 'lap%d.md' % (6 + i)), 'w', encoding='utf-8', newline='\n') as f:
        f.write(V.FEJ % ('%d. lap, %d tétel' % (6 + i, len(l))) + '\n'.join(l))
with open(os.path.join(V.ITT, 'vak', 'kulcs_jel4.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('azon\tcsoport\tnyelv\thelyes\tkontroll\talt_tipus\tlap\tstrong\tkulcs\telofordulas\tregi\tuj\tkornyezet\n')
    f.write(''.join('\t'.join(x) + '\n' for x in kulcsok))
print('| csoport | nyelv | sor a listában | már ítélt | új a lapon |')
for cs, ny, o, i_, n, _u in merleg:
    print('| %s | %s | %d | %d | %d |' % (cs, ny, o, i_, n))
print('lapok: %s tétel, ebből kontroll %d; kimaradt (nem képezhető): %d' % ([len(l) for l in lapok], db, len(kimaradt)))
