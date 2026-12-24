"""Mely BDB-csere tisztán alaki (D59): a gép a nyers alakból bájtra újraszámolja-e (F241-KI23.9). Csak mér, nem ír."""
import os
import sys
import unicodedata
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import bdb_rovidites as R  # noqa: E402  (az archivált F105-szabály)

NAPLO = os.path.join(GY, 'naplok', 'BEOLVASZTAS', 'bdb_pr', 'naplo.tsv')
ATIRAS = (('Sh®°ôl', 'Sheʾôl'), ('sh®°ôl', 'sheʾôl'))
ATIRAS_HU = (('Sh®°ôl', 'Seól'), ('sh®°ôl', 'seól'))


def main():
    with open(NAPLO, encoding='utf-8') as f:
        sorok = [x.rstrip('\n').split('\t') for x in f if not x.startswith('#')]
    h = {k: i for i, k in enumerate(sorok[0])}
    c = Counter()
    for r in sorok[1:]:
        if r[h['fajta']] != 'csere':
            continue
        regi, uj, ok = r[h['regi']], r[h['uj']], r[h['ok']]
        ny = 'angol' if 'bdb_szakaszok' in r[h['tabla']] else 'magyar'
        c[(ny, 'összes')] += 1
        if 'maqqef' in ok:
            c[(ny, 'maqqef-os')] += 1
        if R.maqqef_javit(regi) == uj:
            c[(ny, 'kötőjel: F105 bájtra')] += 1
        elif 'maqqef' in ok and unicodedata.normalize('NFC', R.maqqef_javit(regi)) == unicodedata.normalize('NFC', uj):
            c[(ny, 'kötőjel: F105 csak NFC-ben')] += 1
        t = regi
        for a, b in (ATIRAS if ny == 'angol' else ATIRAS_HU):
            t = t.replace(a, b)
        if t != regi:
            c[(ny, 'átírás érintett')] += 1
            c[(ny, 'átírás: rögzített párral bájtra')] += t == uj
        if uj.replace(' […]', '').replace('[…]', '') == regi:
            c[(ny, 'puszta […] beszúrás (nem alaki)')] += 1
    for k in sorted(c):
        print('%s\t%s\t%d' % (k[0], k[1], c[k]))


if __name__ == '__main__':
    main()
