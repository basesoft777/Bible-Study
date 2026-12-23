#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV, egyszeri migráció (F241-KI23.9): a csak Sefariával igazolt szókötések a nyers határjel szerint.

Népesség: a naplok/BDB_MAQQEF_IGAZOLT `sef_kotve` sorai, amelyeknek a szópárja a TAHOT-ban sehol nem áll kötve
(egész szavas tagolás, `beolvaszt_maqqef_javit.Tahot`). A kötés marad, ha a nyers alakban (bf3ead404) a kötés
határbetűin rafe (U+05BF, F105) áll: az egymás mellett vagy egybeírt alakban, vagy a még fordított szórendű
nyers szövegben a bal tag utolsó, ill. a jobb tag első betűjén. Különben a nyers alak áll vissza (az álef nem
határjel: a csere betűt változtatna). Lista: naplok/BEOLVASZTAS/bdb_pr/nyitott_kotesek.tsv. `[--ir]`; a lista
léte mellett nem fut újra. TSV: split / join.
"""
import collections
import difflib
import hashlib
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import beolvaszt_maqqef_javit as M  # noqa: E402

GY = M.GYOKER
NYERS = 'bf3ead404'
EN, HU = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
KI = 'naplok/BEOLVASZTAS/bdb_pr/nyitott_kotesek.tsv'
RAFE = '\u05bf'
SZAVAK = re.compile('[%s׳]+' % M.SZ)


def git(ref, p):
    return subprocess.run(['git', '-C', GY, 'show', ref + ':' + p], capture_output=True, check=True).stdout.decode('utf-8')


def olvas(p):
    with open(os.path.join(GY, p), encoding='utf-8', newline='') as f:
        return f.read().split('\n')


def tabla(sorok):
    n0 = next(i for i, s in enumerate(sorok) if s and not s.startswith('#'))
    ix = {c: i for i, c in enumerate(sorok[n0].split('\t'))}
    return ix, [(n, s.split('\t')) for n, s in enumerate(sorok) if n > n0 and s and not s.startswith('#')]


def cellak(en, hu):
    """{(nyelv, strong, jelentés): (sorindex, mezők)}; angolnál a kulcs ('en', strong, sorszám)."""
    e, es = tabla(en)
    h, hs = tabla(hu)
    ki = {('en', m[e['strong']], m[e['sorszam']]): (n, m) for n, m in es}
    for n, m in hs:
        if m[h['szotar']] == 'BDB' and m[h['mezo']] == 'forditas_hu':
            ki[('hu', m[h['strong']], m[h['jelentes_szam']])] = (n, m)
    return e, h, ki


def cella_kulcs(nyelv, strong, szakasz):
    return (nyelv, strong, szakasz if nyelv == 'en' or szakasz == 'teljes' else 'sz' + szakasz)


def betuk(t):
    f = M.furtok(t)
    return ''.join(M.lz(t[a:b]) for a, b in f), f


def jeloltek(t0, x, y):
    """A nyers szöveg egymás melletti (egybeírt vagy szóközös) x, y helyei: (rafés, álefes)."""
    ki = []
    szavak = list(SZAVAK.finditer(t0))
    for w in szavak:
        b, f = betuk(w[0])
        for alef in ('', 'א'):
            for m in re.finditer('(?=%s%s%s)' % (x, alef, y), b):
                i, j = m.start() + len(x) - 1, m.start() + len(x) + len(alef)
                ki.append((RAFE in w[0][f[i][0]:f[i][1]] + w[0][f[j][0]:f[j][1]], bool(alef)))
    for p, q in zip(szavak, szavak[1:]):
        res = t0[p.end():q.start()]
        if not re.fullmatch('[ ־׳]+', res):
            continue
        a, fa = betuk(p[0])
        b, fb = betuk(q[0])
        if a.endswith(x) and b.startswith(y):
            ki.append((RAFE in p[0][fa[-1][0]:] + res + q[0][fb[0][0]:fb[0][1]], False))
    return ki


def forditott(t0, x, y):
    """A még fordított szórendű nyers szöveg határjelei: rafe a bal tag utolsó vagy a jobb tag első betűjén."""
    w = []
    for m in SZAVAK.finditer(t0):
        b, f = betuk(m[0])
        w.append((m.start(), b, [m[0][a:z] for a, z in f]))
    db = 0
    for p, b, f in w:
        if b.endswith(x) and f and RAFE in f[-1]:
            par = y
        elif b.startswith(y) and f and RAFE in f[0]:
            par = x
        else:
            continue
        db += any(p2 != p and abs(p2 - p) <= 60 and par in b2 for p2, b2, _ in w)
    return db


def main():
    ir = '--ir' in sys.argv
    if os.path.exists(os.path.join(GY, KI)):
        raise SystemExit('HIBA: már lefutott (%s megvan)' % KI)
    en, hu = olvas(EN), olvas(HU)
    e, h, ma = cellak(en, hu)
    _e0, _h0, ny = cellak(git(NYERS, EN).split('\n'), git(NYERS, HU).split('\n'))
    mezo = {'en': e['szoveg'], 'hu': h['forditas_hu']}
    th = M.Tahot()
    ig, igs = tabla(olvas('naplok/BDB_MAQQEF_IGAZOLT_2026-12-22.tsv'))
    csop = collections.defaultdict(list)
    for _n, m in igs:
        if m[ig['osztaly']] != 'sef_kotve':
            continue
        k = M.KOT.search(m[ig['uj']])
        if (M.nv(k[1]), M.nv(k[3])) in th.kotott:
            continue
        csop[cella_kulcs(m[ig['nyelv']], m[ig['strong']], m[ig['szakasz']]) + (M.lz(k[1]), M.lz(k[3]))].append(m)

    stat = collections.Counter()
    vissza = collections.defaultdict(list)            # cellakulcs -> [(kezd, vég, új)]
    for kulcs, sorok in csop.items():
        ck, x, y = kulcs[:3], kulcs[3], kulcs[4]
        nyelv = ck[0]
        if ck not in ma or ck not in ny:
            raise SystemExit('HIBA: nincs cella: %r' % (ck,))
        t, t0 = ma[ck][1][mezo[nyelv]], ny[ck][1][mezo[nyelv]]
        talalat = [m for m in M.KOT.finditer(t) if (M.lz(m[1]), M.lz(m[3])) == (x, y)]
        if len(talalat) != len(sorok):
            raise SystemExit('HIBA: %r: a napló %d, a szöveg %d kötés' % (kulcs, len(sorok), len(talalat)))
        stat[nyelv + ' népesség'] += len(talalat)
        jel = sum(r for r, _ in jeloltek(t0, x, y)) + forditott(t0, x, y)
        a, fa = betuk(t)
        b, fb = betuk(t0)
        par = {}
        for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
            par.update((i + d, j + d) for d in range(n))
        for m in talalat:
            q = t.index('־', m.end(1))
            li = max(n for n, (s, _) in enumerate(fa) if s < q)
            j0, j1 = par.get(li), par.get(li + 1)
            alefes = j0 is not None and j1 == j0 + 2 and b[j0 + 1] == 'א' and RAFE not in t0[fb[j0][0]:fb[j1][1]]
            if not alefes:
                if jel == 0:
                    raise SystemExit('HIBA: %r: se rafe, se álef: kézzel nézendő' % (kulcs,))
                stat[nyelv + ' marad'] += 1
                continue
            resz = t0[fb[j0][0]:fb[j1][1]]
            kezd, veg = fa[li][0], fa[li + 1][1]
            vissza[ck].append((kezd, veg, resz, m[0] + M.SZO.match(t, m.end())[0]))
            stat[nyelv + ' vissza'] += 1

    sha = lambda m, t: hashlib.sha1(' '.join(x for x in (m[e['jel']], t) if x).encode('utf-8')).hexdigest()
    eredeti = {EN: list(en), HU: list(hu)}
    hashcsere, uj_sorok, erintett = {}, [], {EN: set(), HU: set()}
    for ck, lista in sorted(vissza.items()):
        nyelv = ck[0]
        n, m = ma[ck]
        regi = t = m[mezo[nyelv]]
        for kezd, veg, resz, kotes in sorted(lista, reverse=True):
            alak = t[:kezd].rsplit(' ', 1)[-1] + resz + t[veg:].split(' ', 1)[0]
            uj_sorok.append([nyelv, ck[1], ck[2], alak, kotes, 'csak Sefaria, a nyers alakban nincs rafe (álef áll a határon)'])
            t = t[:kezd] + resz + t[veg:]
        m[mezo[nyelv]] = t
        if nyelv == 'en':
            if m[e['belso_fejek']]:
                m[e['belso_fejek']], _ = M.fej_igazit(t, m[e['belso_fejek']])
            hashcsere[(ck[1], sha(m, regi))] = sha(m, t)
            if m[e['eredet']] != 'nyers':
                o = set(m[e['eredet']].split(':', 1)[1].split(','))
                alap = ny[ck][1][mezo['en']]
                if 'maqqef' in o and t.count('־') <= alap.count('־'):
                    o.discard('maqqef')
                m[e['eredet']] = 'javitott:' + ','.join(sorted(o)) if o else 'nyers'
            en[n] = '\t'.join(m)
            erintett[EN].add(n)
        else:
            hu[n] = '\t'.join(m)
            erintett[HU].add(n)
    for ck, (n, m) in ma.items():
        if ck[0] == 'hu' and (ck[1], m[h['forras_hash']]) in hashcsere:
            m[h['forras_hash']] = hashcsere[(ck[1], m[h['forras_hash']])]
            hu[n] = '\t'.join(m)
            erintett[HU].add(n)
            stat['forras_hash'] += 1

    for p, sorok in ((EN, en), (HU, hu)):
        mas = {i for i, (a, b) in enumerate(zip(eredeti[p], sorok)) if a != b}
        if len(sorok) != len(eredeti[p]) or mas != erintett[p]:
            raise SystemExit('HIBA: %s: az érintetlen sorok nem bájtazonosak' % p)
        stat[p + ' változott sor'] = len(mas)

    mr, mrs = tabla(olvas('naplok/BDB_MAQQEF_MARADEK_2026-12-22.tsv'))
    regiek = [[m[mr[c]] for c in ('nyelv', 'strong', 'hely', 'visszaallitott_alak', 'elvetett_kotes', 'ok')] for _n, m in mrs]
    stat.update(r[0] + ' korábbi' for r in regiek)
    for r in regiek:
        cim = [ma[k][1][mezo[r[0]]] for k in (cella_kulcs(r[0], r[1], r[2]), (r[0], r[1], r[2])) if k in ma]
        if r[0] == 'hu' and not any(r[3] in c for c in cim):
            cim = [ma[k][1][mezo['hu']] for k in ma if k[:2] == ('hu', r[1])]
        if not any(r[3] in c for c in cim):
            stat[r[0] + ' korábbi: a mai alak nincs a cellában'] += 1
            print('nincs a cellában:', r[:4])
    for k, v in sorted(stat.items()):
        print(k, v)
    for r in uj_sorok:
        print('\t'.join(r))
    if ir:
        for p, sorok in ((EN, en), (HU, hu)):
            with open(os.path.join(GY, p), 'w', encoding='utf-8', newline='') as f:
                f.write('\n'.join(sorok))
        fej = ['# NYITOTT SZÓKÖTÉSEK (F241-KI23.9): a nyers alakon álló kötések név szerint (korábbi 87 + 107 és az '
               'archivum/bdb_egyreteg/kotes_hatarjel.py visszaállításai). Fogyasztó nem olvassa.',
               'nyelv\tstrong\thely\tmai_alak\telvetett_kotes\tok']
        with open(os.path.join(GY, KI), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(fej + ['\t'.join(r) for r in regiek + uj_sorok]) + '\n')
        print('írva')
    return 0


if __name__ == '__main__':
    sys.exit(main())
