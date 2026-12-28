"""sorrend_diff.py — a verssorrend-javítás (`kozos.macula`, F241 KI23.5) hatása a szórend-jelöltek csoportjára (írás nélkül).

Összevetés a javítás előtti `szorend_osszes.tsv`-vel (rögzített commit). `uj_irhato` = `igen`: a sor SZ2/SZS/SZV csoportba
került, és a javítás előtt ezzel az új alakkal nem állt ezek egyikében sem; a `valtozas.py` ezeket `igazolt` vak ítélet híján
nyitva hagyja. Kimenet: sorrend_valtozas.tsv."""
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from kozos import REPO, ir, itt

ALAP = '410204197'
UT = 'naplok/BEOLVASZTAS/bdb_igehely/szorend_osszes.tsv'
UJCS = ('SZ2', 'SZS', 'SZV')


def regi():
    t = subprocess.run(['git', '-C', REPO, 'show', '%s:%s' % (ALAP, UT)], capture_output=True, check=True).stdout.decode('utf-8')
    s = [x.split('\t') for x in t.split('\n') if x and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]]


def kulcs(d):
    return d['strong'], d['sorszam'], d['mai'], d['hanyadik']


def futtat():
    A, B = {kulcs(d): d for d in regi()}, {kulcs(d): d for d in itt('szorend_osszes.tsv')}
    if set(A) != set(B):
        raise SystemExit('HIBA: a jelöltkészlet is változott')
    ki = []
    for k, b in B.items():
        a = A[k]
        if (a['csoport'], a['uj']) == (b['csoport'], b['uj']):
            continue
        uj = b['csoport'] in UJCS and not (a['csoport'] in UJCS and a['uj'] == b['uj'])
        ki.append([k[0], k[1], k[2], b['uj'] or a['uj'], a['csoport'], a['dontes'], b['csoport'], b['dontes'], 'igen' if uj else ''])
    ir('sorrend_valtozas.tsv', 'a verssorrend-javítás miatt csoportot váltott szórend-sorok (alap: %s)' % ALAP,
       ['adat/bdb_szakaszok.tsv', 'naplok/BEOLVASZTAS/bdb_igehely/szorend_osszes.tsv'],
       ['strong', 'sorszam', 'mai', 'uj', 'regi_csoport', 'regi_dontes', 'uj_csoport', 'uj_dontes', 'uj_irhato'], ki)


if __name__ == '__main__':
    futtat()
