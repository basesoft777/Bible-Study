"""Az üres zárójelek kitöltött párja a Thayer-táblában, és a „;)” → „)” takarítás elvitte görög kérdőjelek.

    python naplok/F241_TAKARITAS_NYOM/ures_zarojel.py [--ir]      # a repó gyökeréből; --ir: ures_zarojel_par.tsv, gorog_kerdojel.tsv

Pár: ugyanarra a versre (könyv, fejezet, utolsó vers) az `adat/thayer_szakaszok.tsv` más helyén a zárójelben egyetlen szám áll
(„Joh 1:38 (39)” vagy „Joh 1:42 (Joh 1:43)”). Csak a közvetlenül igehely után álló üres zárójel számít. A pár jelölt, nem
javítás: a pótlás nem ennek a listának a dolga.
Görög kérdőjel: görög szóra tapadó „;)”; ha a pontosvessző után még zárójel nyílik vagy szóköz áll a zárójel előtt, ott elem esett
ki, az nem kérdőjel (`kieses`).
"""
import collections
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import meres  # noqa: E402

HELY = r"((?:[1-3] ?)?[A-Z][a-z]+)\.? (\d+):(\d+f?(?:[-,] ?\d+f?)*) ?"
URES_RX = re.compile(HELY + r'\(\s*\)')
PAR_RX = re.compile(HELY + r'\((?:(?:[1-3] ?)?[A-Z][a-z]+\.? )?((?:\d+:)?\d+)\)')
GOROG_RX = re.compile('[\u0370-\u03ff\u1f00-\u1fff][’᾽ʼ"”»]?\\s*;\\s*\\)')
FEJ = '# GENERÁLT: naplok/F241_TAKARITAS_NYOM/ures_zarojel.py — kézzel nem szerkesztendő'


def kulcs(m):
    return m[1], int(m[2]), int(re.findall(r'\d+', m[3])[-1])


def magyar_hely(szoveg, fejezet, versek):
    m = re.search(r'\S+ ?%d:%s[^()]{0,14}\(\s*\)' % (fejezet, re.escape(versek)), szoveg or '')
    return m[0] if m else '-'


def ir(nev, fejlec, sorok):
    with open(os.path.join(ITT, nev), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join([FEJ] + ['\t'.join(re.sub(r'\s', ' ', c) for c in s) for s in [fejlec] + sorok]) + '\n')


def main():
    angol = meres.tabla('adat/thayer_szakaszok.tsv')
    magyar = {(st, k): sz for szotar, st, k, sz in meres.cellak() if szotar == 'Thayer'}
    parok = collections.defaultdict(list)
    for r in angol:
        for m in PAR_RX.finditer(r['szoveg']):
            parok[kulcs(m)].append((m[4], '%s/%s' % (r['strong'], r['sorszam'])))
    ures, sorok = 0, []
    for r in angol:
        for m in URES_RX.finditer(r['szoveg']):
            ures += 1
            konyv, fej, vers = kulcs(m)
            if (konyv, fej, vers) not in parok:
                continue
            szamok = collections.Counter(p for p, _h in parok[konyv, fej, vers])
            sorok.append((konyv, fej, vers, (r['strong'], 'sz' + r['sorszam'], '%s %d:%d' % (konyv, fej, vers),
                          ', '.join('%s (%d×)' % p for p in sorted(szamok.items())), parok[konyv, fej, vers][0][1], m[0],
                          magyar_hely(magyar.get((r['strong'], 'sz' + r['sorszam'])), fej, m[3]))))
    sorok.sort(key=lambda s: s[:3] + s[3])
    janos = [s for s in sorok if s[0] == 'Joh' and s[1] == 1 and 38 <= s[2] <= 50]
    print('üres zárójel közvetlenül igehely után (angol): %d, ebből kitöltött párral: %d' % (ures, len(sorok)))
    egy = [s for s in janos if re.search(r':\d+ \(', s[3][5])]
    print('Ján 1:38–50: %d (szóközzel, egyetlen vers után: %d), a szakaszok:' % (len(janos), len(egy)))
    csoport = collections.defaultdict(list)
    for s in janos:
        csoport[s[2]].append(s)
    for vers, lista in sorted(csoport.items()):
        print('  1:%d → %s: %s' % (vers, lista[0][3][3], ', '.join('%s %s' % s[3][:2] for s in lista)))
    print('más vers párral: ' + ', '.join('%s (%d)' % x for x in sorted(collections.Counter(
        s[3][2] for s in sorok if s not in janos).items())))
    print('Jóel párral: %d' % sum(s[0] == 'Joe' for s in sorok))
    kerdo = []
    for szotar, strong, szakasz, szoveg in meres.cellak():
        for m in GOROG_RX.finditer(szoveg):
            kiesett = re.search(r';\s+\)|; *\)\s*\)', szoveg[m.start():m.end() + 3])
            kerdo.append((szotar, strong, szakasz, 'kieses' if kiesett else 'kerdojel',
                          szoveg[max(0, m.start() - 40):m.end() + 10].strip()))
    print('„;)” görög szó után: %s' % dict(collections.Counter(s[3] for s in kerdo)))
    if '--ir' in sys.argv:
        ir('ures_zarojel_par.tsv', ('strong', 'szakasz', 'hely', 'par', 'par_helye', 'angol', 'magyar'), [s[3] for s in sorok])
        ir('gorog_kerdojel.tsv', ('szotar', 'strong', 'szakasz', 'ok', 'kornyezet'), kerdo)
    return 0


if __name__ == '__main__':
    sys.exit(main())
