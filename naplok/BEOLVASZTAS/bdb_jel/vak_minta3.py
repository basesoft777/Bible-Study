"""vak_minta3.py — a szűkítés (X11) utáni G2 ellenőrző minta: nyelvenként 20 új, még nem látott sor, ahol a futam 40 karakteres
környezetében másik ׳ is áll (a legnehezebb esetek). Kimenet: ~/.pardes/ki23_5/vak7/lap5.md + vak/kulcs_jel3.tsv.

  python vak_minta3.py --gyoker <próbamásolat>"""
import hashlib
import os
import random
import re
import sys

import vak_minta2 as V
from kozos import szotarak

lathato = {(r['kulcs'], r['elofordulas'], r['regi']) for r in szotarak(V.ITT + '/vak', 'kulcs_jel2.tsv')}
rnd = random.Random(2375)
tetelek = []
for (cs, ny), lista in sorted(V.jeloltek().items()):
    if cs != 'G2':
        continue
    lista = lista[:]
    rnd.shuffle(lista)
    n = 0
    for r in lista:
        if n == 20:
            break
        if (r['kulcs'], r['elofordulas'], r['regi']) in lathato:
            continue
        st, sz, s = V.cella(r['tabla'], r['kulcs'])
        k = [m.start() for m in re.finditer(re.escape(r['regi']), s)][int(r['elofordulas']) - 1]
        v = k + len(r['regi'])
        g = s.find(V.G, k, v)
        if not any(s[i] == V.G and i != g for i in range(max(0, k - 40), min(len(s), v + 40))):
            continue
        x = V.tetel(st, sz, s, k, v, r['uj'], cs)
        if x:
            n += 1
            tetelek.append((st, sz, s, k, x, r, ny))
rnd.shuffle(tetelek)
sorok, lap = [], []
for st, sz, s, k, (korny, helyes, masik, tip), r, ny in tetelek:
    az = hashlib.sha1(('%s|%s|%s|3' % (r['kulcs'], r['elofordulas'], r['regi'])).encode('utf-8')).hexdigest()[:10]
    par = [helyes, masik]
    rnd.shuffle(par)
    sor = lambda x: re.sub(r'\s+', ' ', x)  # noqa: E731
    idezet = ''.join('- idézett vers (%s): %s\n' % x for x in V.vers(st, sz, s, k))
    lap.append('### %s\n- szócikk: %s %s\n- környezet: %s\n%s- 1: %s\n- 2: %s\n' % (az, st, V.LEM.get(st, ''), sor(korny), idezet,
                                                                                   sor(par[0]), sor(par[1])))
    sorok.append([az, 'G2', ny, str(par.index(helyes) + 1), 'nem', tip, 'lap5', st, r['kulcs'], r['elofordulas'], r['regi'], r['uj']])
with open(os.path.join(V.KI, 'lap5.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write(V.FEJ % ('5. lap, %d tétel' % len(lap)) + '\n'.join(lap))
with open(os.path.join(V.ITT, 'vak', 'kulcs_jel3.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('azon\tcsoport\tnyelv\thelyes\tkontroll\talt_tipus\tlap\tstrong\tkulcs\telofordulas\tregi\tuj\n')
    f.write(''.join('\t'.join(x) + '\n' for x in sorok))
print('lap5: %d tétel (%s)' % (len(sorok), {n: sum(x[2] == n for x in sorok) for n in ('angol', 'magyar')}))
