#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV (F241-KI23.9): az angol és a magyar pár igehelyeinek egyeztetése (javaslat a változáslistához).

A próbamunkafa végállapotát méri szakaszonként (`sz<n>`, ill. `teljes`): az a könyv- vagy versszám-eltérés, amely a
nyers (bf3ead404) pároshoz képest új, és a saját naplónk cseréjéből ered. Ahol a javított alaknak két tanúja van (a
Sefaria-cikk ugyanott + a vers a TAHOT-ban, a szócikk Strong-számával, nem gyakori szó), a másik nyelv is megkapja
(`par_potlas.tsv`); ahol nincs, a javított csere nyersre áll (sajat_igazolas_nelkul.tsv). `[--gyoker MAPPA] [--ir]`.
"""
import collections
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import veglegesit as L  # noqa: E402

V, AT = L.V, L.AT
P = sys.argv[sys.argv.index('--gyoker') + 1]
POTLAS = L.MAPPA + 'listak/par_potlas.tsv'
ELTERES = L.MAPPA + 'listak/par_elteres.tsv'


def main():
    v = V.Versek()
    idezo = L.Idezo(v)
    veg = L.tablak(lambda p: L.olvas_fajl(os.path.join(P, p)))
    ny = L.tablak(lambda p: L.git(L.ALAP, p))

    def refs(t):
        return L.hivek_t(v, t)

    def cellak(T):
        en = {(d['strong'], d['sorszam']): d['szoveg'] for c, d in T.items() if c[0] == L.EN}
        hu = {(d['strong'], d['jelentes_szam']): (c, d['forditas_hu']) for c, d in T.items() if c[0] == L.HU}
        return en, hu
    en, hu = cellak(veg)
    en0, hu0 = cellak(ny)
    sec = collections.defaultdict(list)
    for st, sz in en:
        sec[st].append(sz)
    for l in sec.values():
        l.sort(key=int)

    def elteresek(e_, h_):
        for (st, jsz), (_c, t) in h_.items():
            m = re.match(r'sz(\d+)$', jsz)
            zs = [m[1]] if m else sec.get(st, []) if jsz == 'teljes' else []
            e = ' '.join(e_[(st, z)] for z in zs if (st, z) in e_)
            if not e:
                continue
            a, b = refs(e), refs(t)
            yield (st, jsz), zs, a - b, b - a
    alap = {k: (a, b) for k, _z, a, b in elteresek(en0, hu0)}

    with open(os.path.join(P, L.MAPPA, 'naplo.tsv'), encoding='utf-8') as f:
        s = f.read().split('\n')
    ix = s[1].split('\t')
    rows = [dict(zip(ix, m)) for m in (x.split('\t') for x in s[2:]) if len(m) == len(ix)]
    vv = {r['vonatkozik'] for r in rows if r['fajta'] == 'visszavonas'}
    cell = collections.defaultdict(list)
    for r in rows:
        if r['fajta'] != 'csere' or r['azon'] in vv:
            continue
        k = dict(z.split('=') for z in r['kulcs'].split('|'))
        cell[(r['tabla'], k['strong'], k.get('sorszam') or k['jelentes_szam'])].append(r)
    with open(os.path.join(P, L.MAPPA, 'azon_terkep.tsv'), encoding='utf-8') as f:
        regi_azon = dict(x.split('\t') for x in f.read().split('\n')[2:] if x)
    memo = {}

    def hatas(r):
        """(eltűnt igehelyek, új igehelyek) a csere helyén."""
        if r['azon'] not in memo:
            t = veg[(r['tabla'], r['kulcs'])][L.MEZO[r['tabla']]]
            p = int(r['pozicio'])
            pre, post = t[max(p - 300, 0):p], t[p + len(r['uj']):p + len(r['uj']) + 60]
            a, b = refs(pre + r['regi'] + post), refs(pre + r['uj'] + post)
            memo[r['azon']] = (tuple(sorted((a - b).elements())), tuple(sorted((b - a).elements())))
        return memo[r['azon']]

    ismert = {r['azon'] for r in L.naplo_sorok(L.git(L.ELOTTE, L.MAPPA + 'naplo.tsv')) if r['fajta'] == 'csere'}
    potlas, vissza, lista, mar = [], {}, [], set()
    stat = collections.Counter()
    for k, zs, a, b in elteresek(en, hu):
        a0, b0 = alap.get(k, (collections.Counter(), collections.Counter()))
        na, nb = a - a0, b - b0
        if not na and not nb:
            continue
        st, jsz = k
        stat['eltérő cella'] += 1
        er = [r for z in zs for r in cell.get((L.EN, st, z), [])]
        hr = cell.get((L.HU, st, jsz), [])
        ee = collections.Counter(hatas(r) for r in er if hatas(r) != ((), ()))
        he = collections.Counter(hatas(r) for r in hr if hatas(r) != ((), ()))
        talalt = [(r, L.HU) for r in hr if hatas(r) in (he - ee)
                  and (set(hatas(r)[1]) & set(nb) or set(hatas(r)[0]) & set(na))]
        talalt += [(r, L.EN) for r in er if hatas(r) in (ee - he)
                   and (set(hatas(r)[1]) & set(na) or set(hatas(r)[0]) & set(nb))]
        if not talalt:
            stat['nem a mi cserénkből'] += 1
        lista.append([st, jsz, ', '.join(sorted(na.elements())), ', '.join(sorted(nb.elements())),
                      ';'.join(regi_azon.get(r['azon'], r['azon']) for r, _t in talalt)])
        for r, tabla_ in talalt:
            if r['azon'] in mar:
                continue
            mar.add(r['azon'])
            old = regi_azon.get(r['azon'], r['azon'])
            m_ = re.match(r'az angol–magyar pár egyeztetése \((bdb_pr-\d+)', r['indok'])
            if m_:                                   # a pótlás sora a forrásával együtt mozog
                old = m_[1]
            if old not in ismert:                              # gépi sor (jel, álefes kötés, pótlás): nem mozdul
                stat['gépi sor okozta eltérés (marad)'] += 1
                continue
            el, uj = hatas(r)
            sajat = 'magyar' if tabla_ == L.HU else 'angol'
            masik = L.EN if tabla_ == L.HU else L.HU
            t_ = veg[(r['tabla'], r['kulcs'])][L.MEZO[r['tabla']]]
            rossz = L.nemletezot_hozna(v, t_, int(r['pozicio']), r['regi'], r['uj'])
            jel = None
            if len(el) == 1 and len(uj) == 1:
                helyek = []
                cimek = ([(st, z) for z in zs] if masik == L.EN else
                         [(st, 'sz' + r['kulcs'].rsplit('=', 1)[1]), (st, 'teljes')])
                for kk in cimek:
                    if masik == L.EN and kk in en0:
                        c, t = (L.EN, 'strong=%s|sorszam=%s' % kk), en0[kk]
                    elif masik == L.HU and kk in hu0:
                        c, t = hu0[kk]
                    else:
                        continue
                    helyek += [(c, t, p_) for p_, h_ in v.hivek(t) if h_ == el[0]]
                if len(helyek) == (2 if masik == L.HU and len(helyek) == 2 and helyek[0][0] != helyek[1][0] else 1):
                    jel = helyek
            if not jel:
                if rossz:
                    stat['marad eltéréssel (a visszaállítás nem létező verset írna vissza)'] += 1
                else:
                    vissza[old] = (sajat, 'a pár nem egyeztethető: a másik nyelvben a hely nem egyértelmű')
                continue
            sorok, jo = [], True
            for c, t, p_ in jel:
                m = V.HIV.match(t, p_)
                cs = L.igehely_csere(v, t, p_, m.end() - p_, uj[0], c[0])
                if not cs:
                    jo = False
                    break
                rs, re_, szoveg = cs
                tanuk = r['tanuk']
                if not ('TAHOT::' in tanuk and 'SEFARIA_BDB::' in tanuk):
                    cv = uj[0].rsplit(':', 1)[1]
                    k_ = V.strong_kulcs(st)
                    szo = next((w[1].strip() for w in v.vers.get(uj[0], []) if k_ in w[2]), '')
                    if not szo or L.gyakori(v, st) or not idezo.jegyzek.idezet_megvan('TAHOT', L.tk(uj[0]), szo):
                        jo = False
                        break
                    szomszed = {h_ for _q, h_ in v.hivek(t[max(rs - 120, 0):re_ + 120])} - {uj[0], el[0]}
                    heb = {y for y in AT.mssh(t[max(rs - 80, 0):re_ + 80]) if len(y) > 2}
                    q = idezo.idezet(st, lambda t_, l_: [(a_, z) for a_, z, h in l_ if h == uj[0]],
                                     lambda f, q_, hv: uj[0] in hv and cv in re.findall(r'\d+', q_)
                                     and bool(szomszed & set(hv) or heb & set(AT.mssh(q_))))
                    if not q or not idezo.jegyzek.idezet_megvan('SEFARIA_BDB', *q):
                        jo = False
                        break
                    tanuk = 'TAHOT::%s::igazol::%s ;; SEFARIA_BDB::%s::igazol::%s' % ((L.tk(uj[0]), szo) + q)
                sorok.append([c[0], c[1], str(rs), str(re_), t[rs:re_], szoveg, tanuk, old, el[0], uj[0]])
            if jo:
                potlas += sorok
                stat['pótlás a másik nyelvben (%s → másik)' % sajat] += 1
            elif rossz:
                stat['marad eltéréssel (a visszaállítás nem létező verset írna vissza)'] += 1
            else:
                vissza[old] = (sajat, 'a pár egyeztetése: a javított igehelynek nincs két tanúja, mindkét nyelv nyers')
    for old, (sajat, _ok) in vissza.items():
        stat['visszaállítandó %s csere' % sajat] += 1
    for x, n in sorted(stat.items()):
        print(x, n)
    if '--ir' in sys.argv:
        V.tsv_ir('listak/par_elteres.tsv', 'A nyers párhoz képest új angol–magyar igehely-eltérések (F241-KI23.9).',
                 ['strong', 'szakasz', 'csak_angol', 'csak_magyar', 'sajat_csere'], lista)
        regi = []
        ut = os.path.join(L.GY, POTLAS)
        if os.path.exists(ut):
            with open(ut, encoding='utf-8') as f:
                regi = [x.split('\t') for x in f.read().split('\n')[2:] if x]
        V.tsv_ir('listak/par_potlas.tsv', 'A pár másik nyelvébe átvitt igehely-javítások, két tanúval (F241-KI23.9).',
                 ['cel_tabla', 'cel_kulcs', 'rs', 're', 'regi', 'uj', 'tanuk', 'forras_azon', 'elvett', 'uj_hely'],
                 regi + [x for x in potlas if x[:4] not in [y[:4] for y in regi]])
        ut = os.path.join(L.GY, L.FORCED)
        with open(ut, encoding='utf-8') as f:
            s_ = f.read().rstrip('\n').split('\n')
        van = {x.split('\t')[0] for x in s_}
        s_ += ['%s\t%s' % (a, ok) for a, (_n, ok) in sorted(vissza.items()) if a not in van]
        with open(ut, 'w', encoding='utf-8') as f:
            f.write('\n'.join(s_) + '\n')


if __name__ == '__main__':
    main()
