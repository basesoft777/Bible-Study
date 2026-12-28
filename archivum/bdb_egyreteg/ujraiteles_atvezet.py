"""A valódi helyen újraítélt cserék átvezetése az atolvasas.tsv-be (F241-KI23.9): a rossz környezettel ítélt sor helyére helyenként egy sor kerül."""
import os
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
GY = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
N = os.path.join(GY, 'naplok', 'BEOLVASZTAS', 'bdb_pr')


def tabla(ut):
    with open(ut, encoding='utf-8') as f:
        nyers = f.read().split('\n')
    sorok = [x.split('\t') for x in nyers if x.strip() and not x.startswith('#')]
    n = len(sorok[0])
    return [x for x in nyers if x.startswith('#')], sorok[0], [dict(zip(sorok[0], r + [''] * (n - len(r)))) for r in sorok[1:]]


def main():
    fejsor, fej, regi = tabla(os.path.join(N, 'atolvasas.tsv'))
    if any('/' in r['azon'] for r in regi):
        raise SystemExit('HIBA: már át van vezetve')
    uj = {}
    for n in (1, 2):
        be = tabla(os.path.join(N, 'ujraiteles', 'resz%d.tsv' % n))[2]
        er = {r['azon']: r for r in tabla(os.path.join(N, 'ujraiteles', 'resz%d_eredmeny.tsv' % n))[2]}
        if {r['azon'] for r in be} != set(er):
            raise SystemExit('HIBA: hiányos újraítélés: %d' % n)
        for r in be:
            uj.setdefault(r['azon'].split('/')[0], []).append((r, er[r['azon']]))
    ki, c = [], Counter()
    for r in regi:
        if r['azon'] not in uj:
            ki.append(r)
            continue
        for b, e in uj[r['azon']]:
            if e['eredmeny'] == 'igazolt' and not (e['tanu'].strip() and e['idezet'].strip()):
                raise SystemExit('HIBA: idézet nélküli igazolás: %s' % b['azon'])
            d = 'javitott' if e['eredmeny'] == 'igazolt' else 'nyers'
            c['%s -> %s' % (r['dontes'], d)] += 1
            ki.append(dict(r, azon=b['azon'], szakasz=b['szakasz'], nyelv=b['nyelv'], eredmeny=e['eredmeny'], dontes=d, tanu=e['tanu'],
                           idezet=e['idezet'], megjegyzes=('újraítélve a valódi helyen; ' + e['megjegyzes']).strip(), naplo_azonok=b['naplo_azonok']))
    with open(os.path.join(N, 'atolvasas.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(fejsor + ['# A `naplo_azonok` az f35afda39 naplójának számozása (a mai számozás: azon_terkep.tsv). `/n` az azonosítóban: a valódi helyen újraítélt sor.'] + ['\t'.join(fej)] + ['\t'.join(r[o] for o in fej) for r in ki]) + '\n')
    print(dict(c), len(ki))
    print(Counter((r['forras'], r['eredmeny'], r['dontes']) for r in ki))


if __name__ == '__main__':
    main()
