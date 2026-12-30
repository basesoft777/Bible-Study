"""vak_kieses2.py — a „[…]” végleges csere-listájának (csere/kieses_jel.tsv) vak mintája: a jelek helye és száma.

  python vak_kieses2.py huz --gyoker <állapot a jelek előtt> --ki <mappa a repón kívül>   # két lap + vak/kulcs_kieses2.tsv
  python vak_kieses2.py ertekel      # vak/valasz_k2_1.tsv, valasz_k2_2.tsv összevetése a kulccsal
Írásonként 50 sor (etióp: mind), mellé kontroll: ugyanilyen cella, ahol egy jel két szóval arrébb áll vagy hiányzik."""
import collections
import os
import random
import re
import sys

from kozos import ITT, ir, szotarak, tabla

IRAS = [('arab', '\u0600-\u06ff\u0750-\u077f'), ('szir', '\u0700-\u074f'), ('etiop', '\u1200-\u137f')]


def iras(s):
    return next((n for n, r in IRAS if re.search('[%s]' % r, s)), '?')


def huz(gy, ki):
    C = {}
    for r in szotarak(gy, 'adat/bdb_szakaszok.tsv'):
        C['adat/bdb_szakaszok.tsv', 'strong=%s|sorszam=%s' % (r['strong'], r['sorszam'])] = r['szoveg']
    for r in szotarak(gy, 'adat/forditasok.tsv'):
        if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu':
            C['adat/forditasok.tsv', 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu'
              % (r['strong'], r['entry_id'], r['jelentes_szam'])] = r['forditas_hu']
    rnd = random.Random(202612241)
    cs = collections.defaultdict(list)
    for d in szotarak(ITT, 'csere/kieses_jel.tsv'):
        cs[iras(d['tanuk'].rsplit('::', 1)[1])].append(d)
    tetel = []
    for n, _ in IRAS:
        L = cs[n]
        jo = rnd.sample(L, min(50, len(L)))
        tetel += [(n, 'valodi', d) for d in jo]
        tetel += [(n, 'kontroll', d) for d in rnd.sample([d for d in L if d not in jo], 8 if len(L) > 60 else 0)]
    rnd.shuffle(tetel)
    kulcs, lapok = [], [[], []]
    for i, (n, fajta, d) in enumerate(tetel):
        s = C[d['tabla'], d['kulcs']]
        k = int(d['elofordulas'].split('/')[0])
        p = [m.start() for m in re.finditer('(?=%s)' % re.escape(d['regi']), s)][k - 1]
        uj = d['uj']
        el, ut = s[max(0, p - 110):p], s[p + len(d['regi']):p + len(d['regi']) + 80]
        hiba = '-'
        if fajta == 'kontroll':
            if i % 2 or uj.count('[…]') < 2:
                w = [m.end() for m in re.finditer(r'\S+ ', el)]     # a jel két szóval előrébb
                uj, hiba = uj.replace('[…]', '', 1), 'arrebb'
                q = w[-3] if len(w) > 2 else 0
                el = el[:q] + '[…] ' + el[q:]
            else:
                uj, hiba = uj.replace('[…]', '', 1), 'hianyzik'
        az = 'M%03d' % (i + 1)
        idezet = d['tanuk'].rsplit('::', 1)[1]
        kulcs.append([az, i % 2 + 1, n, fajta, hiba, d['tabla'], d['kulcs'], d['elofordulas'], d['regi'], d['uj']])
        lapok[i % 2].append('## %s\nCella: …%s%s%s…\nMásik kiadás: …%s…\n' % (az, el, uj, ut, idezet))
    ir('vak/kulcs_kieses2.tsv', 'a „[…]” végleges listájának vak mintája, mag 202612241; olvasónak nem adható',
       ['azon', 'lap', 'iras', 'fajta', 'hiba', 'tabla', 'kulcs', 'elofordulas', 'regi', 'uj'], kulcs, 'csere/kieses_jel.tsv')
    for j, x in enumerate(lapok, 1):
        with open(os.path.join(ki, 'lap%d.md' % j), 'w', encoding='utf-8') as f:
            f.write('\n'.join(x))
    print(collections.Counter((t[0], t[1]) for t in tetel), [len(x) for x in lapok])


def ertekel():
    V = {}
    for j in (1, 2):
        for d in szotarak(ITT, 'vak/valasz_k2_%d.tsv' % j):
            V[d['azon']] = d
    c, rossz = collections.Counter(), []
    for d in szotarak(ITT, 'vak/kulcs_kieses2.tsv'):
        v = V[d['azon']]
        jo = (v['valasz'] == 'igen') == (d['fajta'] == 'valodi')
        c[d['iras'], d['fajta'], jo] += 1
        if not jo:
            rossz.append((d['azon'], d['iras'], d['fajta'], d['hiba'], d['kulcs'], v['valasz'], v['indok']))
    for k in sorted({x[:2] for x in c}):
        print(*k, '%d/%d' % (c[k + (True,)], c[k + (True,)] + c[k + (False,)]))
    for x in rossz:
        print(*x, sep=' | ')


if __name__ == '__main__':
    if sys.argv[1] == 'huz':
        huz(sys.argv[sys.argv.index('--gyoker') + 1], sys.argv[sys.argv.index('--ki') + 1])
    else:
        ertekel()
