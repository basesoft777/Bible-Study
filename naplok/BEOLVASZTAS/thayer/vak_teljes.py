#!/usr/bin/env python
"""241 KI23.4: a `hu:heber_sorrend` és `hu:filemon` osztály vak mintán kívüli maradéka vak ítéletre (adattáblát nem ír).

  python naplok/BEOLVASZTAS/thayer/vak_teljes.py [--ellenoriz]

`vak/feladat_4.tsv`, `vak/feladat_5.tsv`: a két osztály minden, a `vak/kulcs.tsv`-ben nem szereplő sora a
`feladat_1.tsv` alakjában (sorszám 1001-től, mag 20261225, véletlen A/B, a két osztály keverve, osztálynév nélkül);
kulcs: `vak/kulcs_teljes.tsv`. A meglévő vak fájlokat nem írja; a `kulcs.tsv`-t csak olvassa.
"""
import os
import random
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import valtozaslista as V  # noqa: E402
import vak_minta as M  # noqa: E402

MAG = 20261225
ELSO = 1001
OSZTALYOK = ('hu:heber_sorrend', 'hu:filemon')
SZKRIPT = 'naplok/BEOLVASZTAS/thayer/vak_teljes.py'


def main(argv):
    K, sorok, angol, _lista = M.adatok()
    mappa = os.path.join(ITT, 'vak')
    mintaban = {r['azon'] for r in V.tsv_olvas(os.path.join(mappa, 'kulcs.tsv'))}
    maradek = sorted((r for r in sorok if '%s:%s' % (r['nyelv'], r['osztaly']) in OSZTALYOK
                      and r['azon'] not in mintaban), key=lambda r: r['azon'])
    veletlen = random.Random(MAG)
    veletlen.shuffle(maradek)
    feladat, kulcs = [], []
    for i, r in enumerate(maradek, ELSO):
        regi = M.ablak(r['elotte'], r['p'], len(r['regi']), 150)
        uj = M.ablak(r['utana'], r['p'], len(r['uj']), 150)
        melyik = veletlen.choice('AB')
        a, b = (regi, uj) if melyik == 'A' else (uj, regi)
        en = angol.get((r['strong'], r['szakasz']))
        feladat.append(dict(sorszam=i, strong=r['strong'], A=a, B=b,
                            angol=M.angol_ablak(K, en, r['elotte'], r['p']) if en else '-'))
        kulcs.append(dict(sorszam=i, azon=r['azon'], osztaly='%s:%s' % (r['nyelv'], r['osztaly']), melyik_a_regi=melyik))
    forras = 'valtozaslista.tsv, vak/kulcs.tsv, adat/forditasok.tsv, adat/thayer_szakaszok.tsv'
    resz = (len(feladat) + 1) // 2
    ki = {}
    for i in range(2):
        ki['feladat_%d.tsv' % (i + 4)] = V.tsv_bajt('vak teljes maradék, %d/2 rész' % (i + 1), forras,
                                                    ('sorszam', 'strong', 'A', 'B', 'angol'),
                                                    feladat[i * resz:(i + 1) * resz], szkript=SZKRIPT)
    ki['kulcs_teljes.tsv'] = V.tsv_bajt('a vak teljes maradék kulcsa', forras,
                                        ('sorszam', 'azon', 'osztaly', 'melyik_a_regi'), kulcs, szkript=SZKRIPT)
    elteres = 0
    for nev, bajtok in ki.items():
        ut = os.path.join(mappa, nev)
        if '--ellenoriz' in argv:
            jo = M.B.fajl_bajtok(ut) == bajtok
            elteres += not jo
            print('%s: %s' % (nev, 'azonos' if jo else 'ELTÉR'))
        else:
            with open(ut, 'wb') as f:
                f.write(bajtok)
            print('%s: %d bájt' % (nev, len(bajtok)))
    for o in OSZTALYOK:
        print('%s: maradék %d, mintában %d' % (o, sum(k['osztaly'] == o for k in kulcs),
                                                sum('%s:%s' % (r['nyelv'], r['osztaly']) == o and r['azon'] in mintaban
                                                    for r in sorok)))
    print('maradék összesen: %d sor' % len(feladat))
    return 1 if elteres else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
