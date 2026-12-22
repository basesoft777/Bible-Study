#!/usr/bin/env python
"""ARCHÍV, egyszeri migráció (F241-BDB1, 2026-12-22), a `beolvaszt_2.py` után: a B78 (`adat/szotar_hu_javitas.tsv`) BDB-sorai.

  - amelyik sor régi alakja a beolvasztás miatt már nem áll a magyar szövegben: a javítás az adatba kerül, a sor törlődik (a
    `javitosor_ok.tsv` párjával); ha az adat az új alakot már hordozza, csak a sor törlődik;
  - amelyik sor él, annak javított alakja megkapja a megszűnt megjelenítési javításokat (a csere eddig ezek előtt futott);
  - H6343/4: az első lépés elcsúszott tokenpárja (פָּחַדְתִּי a פַּחַד helyén);
  - a `bdb_forras_javitas.tsv` ok-kötései (`javitosor_ok.tsv`) törlődnek: a tábla megszűnt.

  python archivum/bdb_egyreteg/beolvaszt_b78.py --regi <a beolvasztás előtti forditasok.tsv> --jav <bdb_forras_javitas.tsv> [--ir]
"""
import collections
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bdb_rovidites as R  # noqa: E402
import beolvaszt_2 as B2  # noqa: E402

B78 = os.path.join(B2.GYOKER, 'adat', 'szotar_hu_javitas.tsv')
OK_UT = os.path.join(B2.GYOKER, 'adat', 'javitosor_ok.tsv')
# a gépi átvitel után kézzel illesztett sorok: (Strong, kulcs, a B78 régi alakjának eleje) -> a mai szövegben álló alak
KEZI = {('H0127', '5'): ('(vö. עָפָר אֵפֶר,; ', '(vö. עָפָר אֵפֶר); '),
        ('H3658', '2'): ('בְּיָדוֺ\u05c5)', 'בְּיָדוֺ)'),
        ('H5704', '11'): ('(ם\u05c5 1Sám', '(ם) 1Sám')}


def main():
    arg = dict(zip(sys.argv[1::2], sys.argv[2::2]))
    R.JAVITAS_UT = arg['--jav']
    mq = B2.Maqqef()

    def hu_javit(t, st):
        k = R._strong_kulcs(st)
        t = R.zarojel_javit(R.betu_javit(R._sorrend_csere(R.atiras_javit(t, k, magyar=True), k), k), k)
        return R.betu_javit(mq.javit(t), k)

    def szovegek(sorok):
        f = {c: i for i, c in enumerate(sorok[1].split('\t'))}
        d = collections.defaultdict(list)
        for n, s in enumerate(sorok[2:], 2):
            m = s.split('\t')
            if s and m[f['szotar']] == 'BDB' and m[f['mezo']] == 'forditas_hu' and m[f['allapot']] != 'elavult':
                d[m[f['strong']]].append(n)
        return f, d
    regi, most = B2.olvas(arg['--regi']), B2.olvas(B2.HU_UT)
    f, d0 = szovegek(regi)
    _, d1 = szovegek(most)
    hi, mi = f['forditas_hu'], f['megjegyzes']
    b = B2.olvas(B78)
    fej = next(i for i, s in enumerate(b) if s and not s.startswith('#'))
    ki, torolt, stat = b[:fej + 1], [], collections.Counter()
    for s in b[fej + 1:]:
        m = s.split('\t')
        if not s or m[0] != 'BDB':
            ki.append(s)
            continue
        st, kulcs, ra, ja = m[1], m[2], m[3], m[4]
        volt = any(ra in regi[n].split('\t')[hi] for n in d0[st])
        van = any(ra in most[n].split('\t')[hi] for n in d1[st])
        if volt and not van:
            u = hu_javit(ja, st)
            if (st, kulcs) == ('H1004', '17') and ra == '2Krón 10:26':
                stat['ellentmondó sor törölve (H1004: az igazolt vers 1Kir 12:26)'] += 1
                torolt.append((st, kulcs, ra))
                continue
            mai, u = KEZI.get((st, kulcs)) or (hu_javit(ra, st), u)
            talalat = [n for n in d1[st] if mai in most[n].split('\t')[hi]]
            if talalat and (mai != u):
                for n in talalat:
                    q = most[n].split('\t')
                    q[hi] = q[hi].replace(mai, u)
                    q[mi] = (q[mi] + '; ' if q[mi] else '') + 'B78 (%s) beolvasztva, F241-BDB1' % m[5]
                    most[n] = '\t'.join(q)
                stat['az adatba írva, sor törölve'] += 1
            elif u and any(u in most[n].split('\t')[hi] for n in d1[st]):
                stat['az adat már az új alakot hordozza, sor törölve'] += 1
            else:
                stat['KÉZI ILLESZTÉS KELL'] += 1
                print('KÉZI:', st, kulcs, '|', ra, '|', ja, '|', mai)
                ki.append(s)
                continue
            torolt.append((st, kulcs, ra))
            continue
        u = hu_javit(ja, st)
        if u != ja:
            m[4] = u
            stat['élő sor, javított alakja frissítve'] += 1
            s = '\t'.join(m)
        ki.append(s)
    for n in d1['H6343']:
        q = most[n].split('\t')
        if q[f['jelentes_szam']] == 'sz4':
            r = regi[n].split('\t')
            assert r[f['jelentes_szam']] == 'sz4' and r[f['strong']] == 'H6343'
            szo0, szo1 = B2.SZO.findall(r[hi]), list(B2.SZO.finditer(q[hi]))
            for a, x in reversed(list(zip(szo0, szo1))):
                if B2.vaz(a) == 'מחד' and B2.vaz(x.group(0)) == 'פחדתי':
                    q[hi] = q[hi][:x.start()] + 'פַּחַד' + q[hi][x.end():]
                    stat['H6343/4'] += 1
            q[hi] = q[hi].replace('פָּחַדְתִּי פַּחַד 3:25', 'פַּחַד פָּחַדְתִּי 3:25')
            print('H6343/4:', q[hi][:400])
            most[n] = '\t'.join(q)
    ok = B2.olvas(OK_UT)
    kulcsok = {'|'.join(t) for t in torolt}
    ok2 = []
    for s in ok:
        m = s.split('\t')
        if m[0] == 'adat/bdb_forras_javitas.tsv':
            stat['ok-kötés törölve (javítótábla)'] += 1
            continue
        if m[0] == 'adat/szotar_hu_javitas.tsv' and len(m) > 1 and any(m[1].endswith(k) for k in kulcsok):
            stat['ok-kötés törölve (B78)'] += 1
            continue
        ok2.append(s)
    print(dict(stat), 'törölt B78-sor:', len(torolt), len(b), '->', len(ki))
    if '--ir' in sys.argv:
        for ut, t in ((B78, ki), (OK_UT, ok2), (B2.HU_UT, most)):
            with open(ut, 'w', encoding='utf-8', newline='\n') as g:
                g.write('\n'.join(t))
        print('írva')


if __name__ == '__main__':
    main()
