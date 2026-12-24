# -*- coding: utf-8 -*-
"""N-F114a — a Károli 1908 és a KJV újszövetségi versszámozásának tartalmi összevetése: JELZÉS.

A szkript csak jelölteket ad; az ítélet a két szöveg elolvasásából született (iteletek.tsv).
Futtatás a repó gyökeréből:  python naplok/USZ_VERSSZAM/meres.py
Írja: naplok/USZ_VERSSZAM/jelzesek.tsv, minta40_szoveg.tsv, minta260_hatar.tsv. Adattáblát nem ír.

Jelzések (szomszédos versek között, könyvön belül, fejezethatáron át is):
  H  vershalmaz-eltérés: a versszám csak az egyik oldalon létezik
  M  a MEK-kiadás fejezetének versszáma eltér a Károli-tábláétól vagy a KJV-étól
  T  tagmondat-átcsúszás: a vers eleji/végi (írásjelnél vágott) szövegrész szavai a másik nyelv
     szomszédos versében jobban fedettek, mint az azonos számúban (szófordítási valószínűség,
     IBM-1, a két tábla teljes szövegén tanítva)
  N  tulajdonnév a KJV-versben, amely a Károli azonos versében nem, a szomszédban viszont megvan
     (és fordítva)
  P  a vers szélső magyar tagmondatának vagy szélső görög szósorának nincs párja az azonos számú
     TAGNT-versben (adat/karoli_strong/szavak_*.tsv, modell-kimenet, itt csak jelzés); a TAGNT
     számozása a 2Kor 13, 3Ján 1, Jel 12 végén a Károliét követi, ezért ez a KJV-vel szemben nem tanú
  S  a KJV és a görög versszéle: a TAGNT-vers szélső tartalmi szavainak Strong-száma a KJV azonos
     versében hiányzik, a szomszédban megvan (KJV_Strongs_teljes.tsv)
  L  a két vers hosszaránya kiugró (|z| >= 3)
"""
import math
import multiprocessing
import os
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

KI = 'naplok/USZ_VERSSZAM/'
T_KUSZOB = float(os.environ.get('T_KUSZOB', '1.5'))
MAG = 1908  # a véletlen minta magja
USZ = ('Mt Mk Luk Ján ApCsel Róm 1Kor 2Kor Gal Ef Fil Kol 1Thessz 2Thessz 1Tim 2Tim Tit Filem Zsid '
       'Jak 1Pét 2Pét 1Ján 2Ján 3Ján Júd Jel').split()


def sorok(ut):
    with open(ut, encoding='utf-8') as f:
        for s in f:
            s = s.rstrip('\r\n')
            if s and not s.startswith('#'):
                yield s.split('\t')


def betolt():
    step = {}
    for p in sorok('konkordancia/Konyv_normalizalo_tabla.tsv'):
        step[p[0]] = p[1]
    kar, kjv = {}, {}
    for p in sorok('konkordancia/Karoli_1908.tsv'):
        m = re.match(r'^(\S+) (\d+):(\d+)$', p[0])
        if m:
            kar[(m[1], int(m[2]), int(m[3]))] = p[1]
    for p in sorok('konkordancia/KJV_teljes_szoveg.tsv'):
        m = re.match(r'^(\w+)\.(\d+)\.(\d+)$', p[0])
        if m:
            kjv[(step[m[1]], int(m[2]), int(m[3]))] = p[1]
    mek = {}
    for p in sorok('konkordancia/Karoli_KH_MEK_versszerkezet.tsv'):
        if p[0] in step:
            mek[(step[p[0]], int(p[1]))] = int(p[2])
    return kar, kjv, mek


def szavak(s, n):
    return [w[:n] for w in re.findall(r"[^\W\d_]+", s.lower())]


def tanit(parok, kor=6):
    """IBM-1: t(cel|forras); visszaad: dict[forras][cel]."""
    t = None
    for _ in range(kor):
        db = defaultdict(lambda: defaultdict(float))
        for f, c in parok:
            for w in c:
                if t is None:
                    r = 1.0 / len(f)
                    for x in f:
                        db[x][w] += r
                else:
                    ps = [t[x].get(w, 1e-9) for x in f]
                    o = sum(ps)
                    for x, q in zip(f, ps):
                        if q > 1e-4 * o:
                            db[x][w] += q / o
        t = {}
        for x, d in db.items():
            o = sum(d.values())
            t[x] = {w: v / o for w, v in d.items() if v / o > 1e-5}
    return t


class Pont:
    """Szópár-pont: a két fordítási irány log-aránya közül a kisebb (0–5); csak legalább két közös
    versben látott pár számít. Egy irány és egyszeri pár az elcsúszott versből magából tanulna
    hamis párt (mért eset: Zsid 10:23 „mosva”), és elrejtené az eltolódást."""
    def __init__(self, t, vissza, p, pf, egyutt):
        self.t, self.v, self.p, self.pf, self.e = t, vissza, p, pf, egyutt
        self.m = {}

    def par(self, x, w):
        k = (x, w)
        if k not in self.m:
            a, b = self.t.get(x, {}).get(w, 0.0), self.v.get(w, {}).get(x, 0.0)
            if a <= 0 or b <= 0 or self.e(x, w) < 2:
                self.m[k] = 0.0
            else:
                self.m[k] = min(5.0, max(0.0, min(math.log(a / self.p[w]), math.log(b / self.pf[x]))))
        return self.m[k]

    def szo(self, w, forras):
        return max((self.par(x, w) for x in forras), default=0.0)


def tagok(s):
    return [x for x in re.split(r'(?<=[,;:.?!)])\s+', s) if re.search(r'\w', x)]


def lapos(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')


def main():
    kar, kjv, mek = betolt()
    NK, NE = 5, 6
    parok = [(szavak(kar[k], NK), szavak(kjv[k], NE)) for k in kar if k in kjv]
    parok = [(a, b) for a, b in parok if a and b]
    with multiprocessing.Pool(2) as medence:       # t(angol|magyar), t(magyar|angol)
        he, eh = medence.map(tanit, [parok, [(b, a) for a, b in parok]])

    def gyak(i):
        c = Counter(w for pr in parok for w in pr[i])
        o = sum(c.values())
        return {w: n / o for w, n in c.items()}
    hol = (defaultdict(set), defaultdict(set))
    for n, pr in enumerate(parok):
        for i in (0, 1):
            for w in pr[i]:
                hol[i][w].add(n)

    def egyutt(i):
        return lambda x, w: len(hol[i][x] & hol[1 - i][w])
    pm, pa = gyak(0), gyak(1)
    PE, PH = Pont(he, eh, pa, pm, egyutt(0)), Pont(eh, he, pm, pa, egyutt(1))

    jel = defaultdict(list)       # kulcs -> [(tipus, pont, leiras)]
    for bk in USZ:
        for k in sorted(set(x for x in kar if x[0] == bk) ^ set(x for x in kjv if x[0] == bk)):
            jel[k].append(('H', 99.0, 'csak a Károliban' if k in kar else 'csak a KJV-ben'))
        for c in sorted({x[1] for x in kjv if x[0] == bk}):
            a = max(x[2] for x in kar if x[:2] == (bk, c))
            b = max(x[2] for x in kjv if x[:2] == (bk, c))
            m = mek.get((bk, c))
            if m is None or m != a or m != b:
                jel[(bk, c, min(a, b, m or a))].append(('M', 50.0, f'fejezet versszáma: Károli-tábla {a}, MEK {m}, KJV {b}'))

    def atcsuszas(sajat, masik, n_s, n_m, P, nev):
        for bk in USZ:
            ks = sorted(k for k in set(sajat) | set(masik) if k[0] == bk)
            mt = {k: szavak(masik.get(k, ''), n_m) for k in ks}
            for i, k in enumerate(ks):
                if k not in sajat:
                    continue
                tg = tagok(sajat[k])
                for irany, j in ((-1, i - 1), (1, i + 1)):
                    if not 0 <= j < len(ks):
                        continue
                    sor = tg if irany == -1 else tg[::-1]
                    ny, best, db = 0.0, (0.0, 0), 0
                    for x in sor:
                        db += 1
                        for w in szavak(x, n_s):
                            ny += P.szo(w, mt[ks[j]]) - P.szo(w, mt[k])
                        if ny > best[0]:
                            best = (ny, db)
                    if best[0] >= T_KUSZOB:
                        r = sor[:best[1]] if irany == -1 else sor[:best[1]][::-1]
                        jel[k].append(('T', best[0], f'{nev} {"eleje" if irany == -1 else "vége"} → {ks[j][1]}:{ks[j][2]}: „{" ".join(r)}”'))
    atcsuszas(kjv, kar, NE, NK, PE, 'KJV')
    atcsuszas(kar, kjv, NK, NE, PH, 'Károli')

    # N: tulajdonnevek (nagybetűs szó, amely kisbetűvel sehol nem áll); a pár a tanult t-ből
    for szov, mas, n_s, n_m, P, nev in ((kjv, kar, NE, NK, PE, 'KJV'), (kar, kjv, NK, NE, PH, 'Károli')):
        kis = Counter(w for s in szov.values() for w in re.findall(r'\b[^\W\d_A-ZÁÉÍÓÖŐÚÜŰ][^\W\d_]*', s))
        for bk in USZ:
            ks = sorted(k for k in set(szov) | set(mas) if k[0] == bk)
            for i, k in enumerate(ks):
                for w in set(re.findall(r'\b[A-ZÁÉÍÓÖŐÚÜŰ][^\W\d_]{2,}', szov.get(k, ''))):
                    if kis[w.lower()]:
                        continue
                    x = w.lower()[:n_s]

                    def van(kk):
                        ms = szavak(mas.get(kk, ''), n_m)
                        return P.szo(x, ms) >= 3 or any(lapos(y)[:4] == lapos(x)[:4] for y in ms)
                    if van(k):
                        continue
                    for j in (i - 1, i + 1):
                        if 0 <= j < len(ks) and van(ks[j]) and w not in szov.get(ks[j], ''):
                            jel[k].append(('N', 10.0, f'{nev}: „{w}” a másikban itt nincs, a {ks[j][1]}:{ks[j][2]}-ben van'))

    # P: a versszéli pár nélküli szósor a magyar–görög párosításban
    fajl = {'Mt': 'Mt', 'Mk': 'Mk', 'Luk': 'Luk', 'Ján': 'Jan', 'Róm': 'Rom', 'Júd': 'Jud', '1Pét': '1Pet',
            '2Pét': '2Pet', '1Ján': '1Jan', '2Ján': '2Jan', '3Ján': '3Jan'}
    for bk in USZ:
        ut = f'adat/karoli_strong/szavak_{fajl.get(bk, bk)}.tsv'
        if not os.path.exists(ut):
            print('P: nincs fájl', ut)
            continue
        hu, er = defaultdict(dict), defaultdict(dict)
        for p in sorok(ut):
            m = re.match(r'^(\S+) (\d+):(\d+)$', p[0])
            if m and p[1] in ('hu', 'er'):
                (hu if p[1] == 'hu' else er)[(bk, int(m[2]), int(m[3]))][int(p[2])] = (p[3], p[4])
        for k, d in hu.items():
            if k not in kar:
                continue
            if any(a == 'fuggoben' for _, a in d.values()):
                jel[k].append(('P', 9.0, 'a magyar–görög párosítás függőben'))
                continue
            sz = [d[i] for i in sorted(d)]
            hossz = [len(re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", x)) for x in tagok(kar[k])]
            for nev, n, r in (('eleje', hossz[0], sz[:hossz[0]]), ('vége', hossz[-1], sz[-hossz[-1]:])):
                if len(hossz) > 1 and n >= 2 and all(a != 'parositva' for _, a in r) and any(len(w) > 3 for w, _ in r):
                    jel[k].append(('P', 5.0, f'Károli {nev} pár nélkül: „{" ".join(w for w, _ in r)}”'))
        for k, d in er.items():
            sz = [d[i] for i in sorted(d)]
            for nev, r in (('eleje', sz), ('vége', sz[::-1])):
                n = 0
                for _, a in r:
                    if a == 'parositva':
                        break
                    n += 1
                if 4 <= n < len(sz):
                    x = r[:n] if nev == 'eleje' else r[:n][::-1]
                    jel[k].append(('P', 5.0, f'görög {nev} pár nélkül: „{" ".join(w for w, _ in x)}”'))

    # S: a görög versszél Strongjai a KJV szomszéd versében
    kst, gst = defaultdict(list), defaultdict(list)
    step = {p[0]: p[1] for p in sorok('konkordancia/Konyv_normalizalo_tabla.tsv')}
    for p in sorok('konkordancia/KJV_Strongs_teljes.tsv'):
        m = re.match(r'^(\w+)\.(\d+)\.(\d+)$', p[0])
        if m and step[m[1]] in USZ:
            kst[(step[m[1]], int(m[2]), int(m[3]))] += [int(x) for x in re.findall(r'G(\d+)', p[2])]
    for p in sorok('konkordancia/TAGNT_kivonat.tsv'):
        m = re.match(r'^(\S+) (\d+):(\d+)$', p[0])
        g = re.match(r'^G(\d+)', p[1]) if m else None
        if g:
            gst[(m[1], int(m[2]), int(m[3]))].append(int(g[1]))
    db = Counter(x for v in gst.values() for x in v)
    gyakori = {x for x, _ in db.most_common(40)}
    for bk in USZ:
        ks = sorted(k for k in set(kst) | set(gst) if k[0] == bk)
        for i, k in enumerate(ks):
            for j, nev in ((i - 1, 'eleje'), (i + 1, 'vége')):
                if not 0 <= j < len(ks):
                    continue
                n = 0
                for x in (gst[k] if j < i else gst[k][::-1]):
                    if x in gyakori:
                        continue
                    if x in kst[k]:
                        break
                    n += x in kst[ks[j]]
                if n:
                    jel[k].append(('S', float(n), f'a görög vers {nev} a KJV-ben a {ks[j][1]}:{ks[j][2]}-ben ({n} szó)'))

    kozos = [k for k in kar if k in kjv and k[0] in USZ]
    ar = {k: math.log(len(kar[k]) / len(kjv[k])) for k in kozos}
    mu = sum(ar.values()) / len(ar)
    sd = math.sqrt(sum((v - mu) ** 2 for v in ar.values()) / len(ar))
    for k, v in ar.items():
        if abs(v - mu) >= 3 * sd:
            jel[k].append(('L', abs(v - mu) / sd, f'hosszarány z={(v - mu) / sd:+.1f}'))

    rend = {b: i for i, b in enumerate(USZ)}
    kk = sorted(jel, key=lambda k: (rend[k[0]], k[1], k[2]))
    with open(KI + 'jelzesek.tsv', 'w', encoding='utf-8', newline='\n') as f:
        f.write('igehely\ttipus\tpont\tleiras\n')
        for k in kk:
            for t, p, l in sorted(jel[k], key=lambda x: -x[1]):
                f.write('\t'.join((f'{k[0]} {k[1]}:{k[2]}', t, f'{p:.1f}', l.replace('\t', ' '))) + '\n')
    nemj = sorted((k for k in kozos if k not in jel), key=lambda k: (rend[k[0]], k[1], k[2]))
    minta = sorted(random.Random(MAG).sample(nemj, 40), key=lambda k: (rend[k[0]], k[1], k[2]))
    with open(KI + 'minta40_szoveg.tsv', 'w', encoding='utf-8', newline='\n') as f:
        f.write('igehely\tkaroli\tkjv\n')
        for k in minta:
            f.write('\t'.join((f'{k[0]} {k[1]}:{k[2]}', kar[k], kjv[k])) + '\n')
    # második, nagyobb minta: 260 olyan vershatár, amelynek egyik oldalán sincs jelzett vers
    hatarok = []
    for bk in USZ:
        ks = sorted(k for k in set(kar) | set(kjv) if k[0] == bk)
        hatarok += [(a, b) for a, b in zip(ks, ks[1:]) if a not in jel and b not in jel]
    m260 = sorted(random.Random(MAG + 1).sample(hatarok, 260), key=lambda h: (rend[h[0][0]], h[0][1:]))
    with open(KI + 'minta260_hatar.tsv', 'w', encoding='utf-8', newline='\n') as f:
        f.write('hatar\tkaroli\tkjv\n')
        for a, b in m260:
            f.write('\t'.join([f'{a[0]} {a[1]}:{a[2]}|{b[1]}:{b[2]}'] + [
                ' '.join(t[a].split()[-5:]) + ' | ' + ' '.join(t[b].split()[:5]) for t in (kar, kjv)]) + '\n')
    print('jelzés nélküli vershatár', len(hatarok))
    print('közös vers', len(kozos), '| jelzett vers', len(jel), '| nem jelzett közös', len(nemj))
    print('jelzés típusonként (vers):', dict(Counter(t for v in jel.values() for t in {x[0] for x in v})))


if __name__ == '__main__':
    main()
