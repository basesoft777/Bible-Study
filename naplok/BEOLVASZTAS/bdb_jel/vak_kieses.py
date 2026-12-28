"""vak_kieses.py — vak minta a „[…]” jel egytanús helyeihez (F241 KI23.7, 8. döntés): írásonként 50 tétel és kontroll.

Az olvasó a cella környezetét (⟦ ⟧ = a kérdéses pont) és a Sefaria ugyanazon helyét látja. Kontroll: a pont egy ép helyre mutat,
ahonnan nem esett ki szó. Kimenet: KI237_VAK (repón kívül) lapok, a kulcs a vak/kulcs_kieses.tsv."""
import collections
import os
import random
import re
import sys

from kozos import REPO, szotarak

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
KI = os.environ['KI237_VAK']
ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.environ.get('KI237_GYOKER') or REPO
r = random.Random(20261224)
L = szotarak(REPO, 'naplok/BEOLVASZTAS/bdb_jel/kieses_igazolt.tsv')
O = list(L[0])
cella = {}
for d in szotarak(GY, 'adat/bdb_szakaszok.tsv'):
    cella['strong=%s|sorszam=%s' % (d['strong'], d['sorszam'])] = d['szoveg']
for d in szotarak(GY, 'adat/forditasok.tsv'):
    if d['szotar'] == 'BDB':
        cella['szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=%s' % (d['strong'], d['entry_id'], d['jelentes_szam'], d['mezo'])] = d['forditas_hu']
cs = collections.defaultdict(list)
for d in L:
    cs[d[O[5]]].append(d)
tet, nem = [], 0
for iras, S in sorted(cs.items()):
    r.shuffle(S)
    n = 0
    for d in S:
        if n == 50:
            break
        t, minta, k = cella.get(d['kulcs'], ''), d[O[4]], int(d[O[3]])
        p = [m.start() for m in re.finditer('(?=%s)' % re.escape(minta), t)]
        if len(p) < k:
            nem += 1
            continue
        q = p[k - 1]
        tet.append((iras, 'valodi', d, t, q, len(minta)))
        n += 1
        if n % 5 == 0:                      # kontroll: másik vessző vagy zárójel ugyanabban a cellában, betű után
            j = [m.start() for m in re.finditer(r'(?<=[a-záéíóöőúüű])[,)]', t) if abs(m.start() - q) > 60]
            if j:
                tet.append((iras, 'kontroll', d, t, r.choice(j), 1))
r.shuffle(tet)
os.makedirs(KI, exist_ok=True)
kulcs, lapok = [], collections.defaultdict(list)
for i, (iras, faj, d, t, q, h) in enumerate(tet):
    lap = i % 2 + 1
    az = 'K%d%03d' % (lap, len(lapok[lap]) + 1)
    lapok[lap].append('### %s\n- szócikk: %s\n- a cella: …%s⟦%s⟧%s…\n- a másik kiadás szövege: …%s…\n' % (
        az, re.search(r'strong=(H\d+)', d['kulcs']).group(1), t[max(0, q - 110):q], t[q:q + h], t[q + h:q + h + 70], d[O[7]]))
    kulcs.append('\t'.join([az, iras, faj, d['tabla'], d['kulcs'], d[O[3]], d[O[4]], d[O[6]]]))
for n, x in lapok.items():
    with open(os.path.join(KI, 'kieses%d.md' % n), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(x))
with open(os.path.join(ITT, 'vak', 'kulcs_kieses.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('# proveniencia: scope=a kiesésjel vak mintája, mag 20261224; olvasónak nem adható | forras=kieses_igazolt.tsv | ts=2026-12-24\n')
    f.write('azon\tiras\tfajta\ttabla\tkulcs\telofordulas\tregi\thianyzo\n' + '\n'.join(kulcs) + '\n')
print(collections.Counter((x[0], x[1]) for x in tet), 'nem áll a cellában:', nem)
