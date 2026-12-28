"""vakfolt_lap.py — olvasólapok a vakfolt jelöltjeihez (vakfolt_jelolt.tsv ket_tanu sorai + a pirosak/vakfolt.tsv nem igazolt sorai).

  python vakfolt_lap.py huz <mappa a repón kívül>    # lap1.md, lap2.md; kulcs: vak/kulcs_vakfolt.tsv
  python vakfolt_lap.py ertekel                      # vak/valasz_vakfolt_1.tsv, _2.tsv a kulccsal
A lapon a cella részlete (a szám <<…>> közt), a javaslat, a Sefaria részlete és a két vers héberül; mellé 14 kontroll, ahol a
javaslat szándékosan rossz szám. A csoportot és a kontrollok arányát az olvasó nem kapja meg."""
import collections
import os
import random
import re
import sys

from kozos import ITT, ir, itt, macula, tsv

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')


def vers(v):
    m = re.match(r'(.+) (\d+):(\d+)$', v)
    w = macula().get((m.group(1), int(m.group(2)), int(m.group(3)))) if m else None
    return ' '.join(''.join(x[2] for x in s) for s in w) if w else '(nincs ilyen vers)'


def huz(ki):
    C = {(d['strong'], d['sorszam']): d['szoveg'] for d in tsv('adat/bdb_szakaszok.tsv')}
    J = [d for d in itt('vakfolt_jelolt.tsv') if d['itelet'] == 'ket_tanu']
    van = {(d['strong'], d['sorszam'], d['regi_vers']) for d in J}
    kies = {(d['strong'], d['sorszam'], d['regi_vers']): d for d in itt('igehely_kiesett.tsv')}
    jel = {(d['strong'], d['sorszam'], d['regi_vers']): d for d in itt('vakfolt_jelolt.tsv')}
    T = [dict(d, fajta='jelolt') for d in J]
    for d in itt('pirosak/vakfolt.tsv'):
        k = (d['strong'], d['szakasz'], d['regi'])
        if k in van:
            continue
        r = jel.get(k) or kies.get(k) or {}
        T.append({'strong': d['strong'], 'sorszam': d['szakasz'], 'regi': r.get('regi', d['regi']), 'uj': d['javasolt'], 'regi_vers': d['regi'],
                  'uj_vers': d['javasolt'], 'sefaria_idezet': re.sub(r'<[^>]*>?|\[|\]', '', r.get('sefaria_idezet') or d['sefaria_idezet']),
                  'sefaria_fajl': r.get('sefaria_fajl', '-'), 'hanyadik': r.get('hanyadik') or '1', 'fajta': 'ketes', 'lap': ''})
    rnd = random.Random(202612243)
    for d in rnd.sample(J, 14):
        m = re.match(r'(.*?)(\d+)$', d['uj'])
        n = int(m.group(2))
        rossz = rnd.choice([x for x in (n - 1, n + 1, n + 10, n + 2) if x > 0 and '%d' % x not in re.findall(r'\d+', d['regi'])[-1:]])
        T.append(dict(d, uj=m.group(1) + str(rossz), uj_vers=re.sub(r'\d+$', str(rossz), d['uj_vers']), fajta='kontroll'))
    rnd.shuffle(T)
    kulcs, lap = [], [[], []]
    for i, d in enumerate(T, 1):
        s = C[d['strong'], d['sorszam']]
        h = [m.start() for m in re.finditer(r'(?<!\d)' + re.escape(d['regi']) + r'(?!\d)', s)]
        k = int(d['hanyadik']) - 1
        hol = '…%s<<%s>>%s…' % (s[max(0, h[k] - 110):h[k]], d['regi'], s[h[k] + len(d['regi']):h[k] + len(d['regi']) + 70]) \
            if 0 <= k < len(h) else '(a hely nem jelölhető) ' + s[:300]
        az = 'V%03d' % i
        kulcs.append([az, d['fajta'], d['strong'], d['sorszam'], d['regi'], d['uj'], d['regi_vers'], d['uj_vers'], d['lap']])
        cim = C[d['strong'], '2'] if (d['strong'], '2') in C else ''
        lap[i % 2].append('## %s — %s, %s. szakasz\nSzócikk: %s\nCella: %s\nJavaslat: %s → %s\nMásik kiadás (%s): …%s…\nVers, mai (%s): %s\n'
                          'Vers, javasolt (%s): %s\n' % (az, d['strong'], d['sorszam'], cim[:60], hol, d['regi'], d['uj'], d['sefaria_fajl'],
                          re.sub('[«»]', '', d['sefaria_idezet']), d['regi_vers'], vers(d['regi_vers']), d['uj_vers'], vers(d['uj_vers'])))
    ir('vak/kulcs_vakfolt.tsv', 'a vakfolt jelöltjeinek olvasólapja, mag 202612243; olvasónak nem adható', ['adat/bdb_szakaszok.tsv'],
       ['azon', 'fajta', 'strong', 'sorszam', 'regi', 'uj', 'regi_vers', 'uj_vers', 'lap'], kulcs)
    for j, x in enumerate(lap, 1):
        with open(os.path.join(ki, 'lap%d.md' % j), 'w', encoding='utf-8') as f:
            f.write('\n'.join(x))
    print(collections.Counter(d['fajta'] for d in T), [len(x) for x in lap])


def ertekel():
    V = {d['azon']: d for j in (1, 2) for d in itt('vak/valasz_vakfolt_%d.tsv' % j)}
    c = collections.Counter()
    for d in itt('vak/kulcs_vakfolt.tsv'):
        v = V[d['azon']]
        c[d['fajta'], v['itelet']] += 1
        if (v['itelet'] == 'igazolt') != (d['fajta'] == 'jelolt') or d['fajta'] == 'ketes':
            print(d['azon'], d['fajta'], d['strong'], d['sorszam'], d['regi'], '→', d['uj'], d['lap'], '|', v['itelet'], '|', v['indok'])
    print(sorted(c.items()))


if __name__ == '__main__':
    huz(sys.argv[2]) if sys.argv[1] == 'huz' else ertekel()
