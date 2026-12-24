"""elavult_b78.py — a KI23.5 cseréi miatt elavult B78-javítósorok (`adat/szotar_hu_javitas.tsv`): a hibás alak a csere előtt
pontosan egyszer állt a magyar szakaszban, utána nem (a lapgen ilyenkor megáll). Csak MUNKAMÁSOLATON ír (`--ir`).

  python elavult_b78.py --gyoker <munkamásolat> [--alap-ref 4dec0f723] [--ir]"""
import argparse
import subprocess
import sys

from kozos import tabla

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--gyoker', required=True)
p.add_argument('--alap-ref', default='4dec0f723', help='a KI23.5 cseréi előtti commit')
p.add_argument('--ir', action='store_true')
a = p.parse_args()
HU, JAV = 'adat/bdb_szakasz_hu.tsv', 'adat/szotar_hu_javitas.tsv'


def szovegek(sorok_):
    fej, ki = None, {}
    for x in sorok_:
        if x.startswith('#') or not x.strip():
            continue
        m = x.rstrip('\r').split('\t')
        if fej is None:
            fej = m
        else:
            d = dict(zip(fej, m))
            ki[(d['strong'], d['sorszam'])] = d['szoveg_hu']
    return ki


regi = szovegek(subprocess.run(['git', 'show', '%s:%s' % (a.alap_ref, HU)], cwd=a.gyoker, capture_output=True,
                               check=True).stdout.decode('utf-8').split('\n'))
fej, sorok = tabla(a.gyoker, HU)
uj = {(x[fej.index('strong')], x[fej.index('sorszam')]): x[fej.index('szoveg_hu')] for x in sorok}
with open('%s/%s' % (a.gyoker, JAV), encoding='utf-8', newline='') as f:
    nyers = f.read().splitlines(True)
jfej, ki, elavult, n = None, [], [], 0
for x in nyers:
    m = x.rstrip('\r\n').split('\t')
    if x.startswith('#') or jfej is None:
        if not x.startswith('#'):
            jfej = m
        ki.append(x)
        continue
    n += 1
    d = dict(zip(jfej, m))
    k = (d['strong'], d['kulcs'])
    if d['szotar'] == 'BDB' and regi.get(k, '').count(d['hibas_alak']) == 1 and uj.get(k, '').count(d['hibas_alak']) != 1:
        elavult.append((n, d['strong'], d['kulcs'], d['tetel']))
        continue
    ki.append(x)
for e in elavult:
    print('elavult B78-sor: %d. adatsor %s sz%s (%s)' % e)
print('elavult: %d sor, %d szócikk' % (len(elavult), len({e[1] for e in elavult})))
if a.ir and elavult:
    with open('%s/%s' % (a.gyoker, JAV), 'w', encoding='utf-8', newline='') as f:
        f.write(''.join(ki))
