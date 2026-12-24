"""belso_fejek.py — a `belso_fejek` mezős szakaszok (F185) leltára: a sorbelső fejek helye, és mely jel-változások érintik.

A mező a szöveg karakterhelyét hordozza (`<eltolás>|<jel>|<útvonal>`): ami a jel ELŐTT a hosszt változtatja, elrontja. Kimenet:
`belso_fejek.tsv`; „eltolodik”: a jel_valtozasok.tsv érintett helyeinek hosszváltozása a fej előtt."""
import collections
import os
import re
import sys

import kozos
from kozos import REPO, ITT, cella_hash, fajl_hash, ir, szotarak

if sys.argv[1:2] == ['--gyoker']:      # a mai alap: a próbamásolat
    REPO = kozos.REPO = os.path.abspath(sys.argv[2])

valt = collections.defaultdict(list)
for r in szotarak(ITT, 'jel_valtozasok.tsv'):
    if r['tabla'] == 'adat/bdb_szakaszok.tsv':
        valt[r['kulcs']].append(r)
sorok, rossz, erintett = [], 0, 0
for r in szotarak(REPO, 'adat/bdb_szakaszok.tsv'):
    if not r['belso_fejek']:
        continue
    kulcs, s = 'strong=%s|sorszam=%s' % (r['strong'], r['sorszam']), r['szoveg']
    fejek = [x.split('|', 2) for x in r['belso_fejek'].split(';') if x]
    jo = all(s[int(e):].startswith(j) for e, j, _u in fejek)
    rossz += not jo
    egyertelmu = all(s.count(j) == 1 for _e, j, _u in fejek)
    el = 0
    for v in valt[kulcs]:
        uj = '' if v['uj'] == '—' else v['uj']
        hely = [m.start() for m in re.finditer(re.escape(v['regi']), s)][int(v['elofordulas']) - 1]
        if hely < max(int(e) for e, _j, _u in fejek):
            el += len(uj) - len(v['regi'])
    erintett += bool(valt[kulcs])
    sorok.append([kulcs, len(fejek), r['belso_fejek'], 'igen' if jo else 'NEM', 'igen' if egyertelmu else 'nem', len(valt[kulcs]), el,
                  cella_hash(s), cella_hash(r['belso_fejek'])])
ir('belso_fejek.tsv', 'adat/bdb_szakaszok.tsv, a kitöltött belso_fejek mezők', ['kulcs', 'fejek', 'belso_fejek', 'a_jelere_mutat',
   'a_jel_egyszer_all', 'jel_valtozas', 'eltolodas', 'cella_hash', 'belso_fejek_hash'], sorok,
   'belso_fejek.py + adat/bdb_szakaszok.tsv@%s' % fajl_hash(REPO, 'adat/bdb_szakaszok.tsv')[:12])
print('cella: %d, fej: %d, nem a jelére mutat: %d, a jel nem egyszer áll: %d, jel-változás érinti: %d, eltolódna: %d' % (
    len(sorok), sum(s[1] for s in sorok), rossz, sum(s[4] == 'nem' for s in sorok), erintett, sum(s[6] != 0 for s in sorok)))
