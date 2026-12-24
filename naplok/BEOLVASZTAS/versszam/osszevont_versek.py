"""F241 (KI23.13): a két MT-verset fedő Károli-versek listája (osszevont_versek.tsv) a mérésből és a láncpróbából.

Forrás: a mai tábla mérése (versszam_meres.py). A lista a TAHOT-tanú összevonás-jelzéseiből áll; minden tételt a
láncpróba igazol (a második MT-vers átugrott), az egyetlen kivétel az Ézs 64:1 (a cellában a második MT-vers áll).
Ha a két forrás eltér, a futás megáll. Futtatás: python naplok/BEOLVASZTAS/versszam/osszevont_versek.py
"""
import hashlib
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

import versszam_meres as M  # noqa: E402

KIMENET = os.path.join(M.ITT, 'osszevont_versek.tsv')
KIVETEL = {'Ézs 64:1': 'kivétel az „első MT-vers” szabály alól: a cella (üres = 64:1) a második MT-vers, mert a 63:19 a '
                       'Károli 63:19-é (itelet.tsv)'}


def main():
    ss, _f, _t, lancok = M.meres(M.TABLA)
    # láncpróba: (a megelőző Károli-vers, az átugrott MT-vers)
    atugrott = {(t[1], t[5][0]) for t in lancok['mai'] if t[4] == 2 and len(t[5]) == 1}
    ki, jelzett = [], set()
    for s in ss:
        m = re.search(r'A:(\d+:\d+)\+(\d+:\d+)=([\d.]+)', s['ossz'])
        if not m:
            continue
        elso, masodik, pont = m.groups()
        hely = s['hely']
        if hely in KIVETEL:
            megj = KIVETEL[hely]
        else:
            assert (hely, masodik) in atugrott and (s['mt_mai'] or '%d:%d' % s['k']) == elso, (hely, elso, masodik)
            jelzett.add((hely, masodik))
            megj = 'a cellában az első MT-vers; a láncpróba a másodikat átugorja'
        ki.append('\t'.join([hely, elso, masodik, s['mt_mai'], '%s; TAHOT uniópont %s' % (megj, pont)]))
    assert jelzett == atugrott, ('a láncpróba és a mérés eltér', atugrott ^ jelzett)
    with open(M.TABLA, 'rb') as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    fej = ['# a két MT-verset fedő Károli-versek; a tábla cellája az első MT-verset adja (kivétel: Ézs 64:1); üres cella = a '
           'Károli-szám',
           '# proveniencia: scope=ÓSZ, %d vers | forras=Karoli_versmegfeleltetes.tsv (sha256=%s) + mérés (összevonás-jelzés, '
           'láncpróba) | eszkoz=naplok/BEOLVASZTAS/versszam/osszevont_versek.py | ts=%s' % (len(ki), sha, M.TS),
           '\t'.join(['igehely_karoli', 'elso_mt', 'masodik_mt', 'tabla_cella', 'megjegyzes'])]
    with open(KIMENET, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(fej + ki) + '\n')
    print('osszevont_versek.tsv: %d vers: %s' % (len(ki), ', '.join(x.split('\t')[0] for x in ki)))


if __name__ == '__main__':
    main()
