#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV (F241-KI23.9): előkészítés BEÍRÁS NÉLKÜL — a visszavett „[…]”-cserék olvasható próbája a Sefaria-cikkeken.

Csoportok: 1 a Sefaria ugyanott idegen írású szót mutat; 2 ugyanott folyamatos szöveget ír, kiesett szó nélkül;
3 van szócikk, de a hely nem illeszthető; 4 nincs szócikk az archívumban. A hely: a jel előtti (legfeljebb 3) és
utáni (legfeljebb 3) jel (szó, szám, héber szó, kanonikus könyv), a rövidítések feloldva. Kimenet:
jel_igen_eset.tsv / .md és vak/jel_vak.tsv, jel_kulcs.tsv (mag 20261225). TSV: split / join.
"""
import collections
import difflib
import os
import random
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
os.environ.setdefault('PARDES_TANU_BDB', os.path.expanduser('~/tanu_archivum/pardes_tanu/bdb/api'))
import vers_proba as V  # noqa: E402
import dontes_vegrehajt as D  # noqa: E402
from kotes_hatarjel import tabla  # noqa: E402

B, GY, MAPPA = V.B, V.GY, V.MAPPA
sys.path.insert(0, os.path.join(GY, 'eszkozok'))
import bdb_rokon_kieses as RK  # noqa: E402

ELOTTE = 'cb0f8a7bb~1'                       # a döntés előtti állapot (a jelölt szöveg)
POT = '[…]'
MAG = 20261225
TOK = re.compile('(?P<f>[%s][%s\u0300-\u036f]*)|(?P<heb>[\u0591-\u05c7\u05d0-\u05ea\u05f3]+)|(?P<num>\\d+)|'
                 '(?P<w>[A-Za-z\u00c0-\u024f\u02b0-\u036f\u1e00-\u1eff]+)' % (D.IDEGEN, D.IDEGEN))
ROVID = {'arab': 'arabic', 'ar': 'arabic', 'eth': 'ethiopic', 'ethiop': 'ethiopic', 'syr': 'syriac',
         'assyr': 'assyrian', 'as': 'assyrian', 'aram': 'aramaic', 'sab': 'sabean', 'ph': 'phoenician',
         'phoen': 'phoenician', 'mand': 'mandean', 'palm': 'palmyrene', 'nab': 'nabataean', 'eg': 'egyptian',
         'cf': 'compare', 'cp': 'compare', 'v': 'see', 'vid': 'see', 'esp': 'especially', 'sf': 'suffix',
         'cstr': 'construct', 'pf': 'perfect', 'impf': 'imperfect', 'pt': 'participle', 'sg': 'singular',
         'pl': 'plural', 'n': 'northern', 's': 'southern', 'foll': 'following', 'nh': 'late', 'lit': 'literally', 'id': 'id', 'ff': 'following'}
NYELV = {'arabic', 'ethiopic', 'syriac', 'assyrian', 'aramaic', 'sabean', 'phoenician', 'mandean', 'samaritan',
         'persian', 'egyptian', 'palmyrene', 'nabataean'}
RES = re.compile(r'\s[,;:.)]|\(\s*\)|,\s*,|  ')      # a Sefaria szövegében maradt hézag nyoma


def git(p, ref):
    return subprocess.run(['git', '-C', GY, 'show', ref + ':' + p], capture_output=True, check=True).stdout.decode()


def jelek(t, konyv, eltol=0):
    """[(érték, kezdet, vég, fajta)]; a könyvnév kanonikus, a nyelvnév rövidítése feloldva."""
    ki = []
    for m in TOK.finditer(t):
        a, z = m.start() + eltol, m.end() + eltol
        if m['f']:
            ki.append((D.irott(m['f']), a, z, 'f'))
        elif m['heb']:
            if D.mh(m['heb']):
                ki.append((D.mh(m['heb']), a, z, 'heb'))
        elif m['num']:
            ki.append((m['num'], a, z, 'num'))
        else:
            w = m['w']
            k = konyv.get(w) if w[0].isupper() else None
            alak = w.lower()
            alak = ROVID.get(alak, alak)
            ki.append(('§' + k, a, z, 'w') if k else (alak, a, z, 'w'))
    return ki


def illik(a, b):
    if a[0] == b[0]:
        return True
    if a[3] != b[3] or a[3] not in ('w', 'heb'):
        return False
    x, y = a[0], b[0]
    if x.startswith('§') or y.startswith('§'):
        return False
    return min(len(x), len(y)) >= 3 and (x.startswith(y) or y.startswith(x))


class Cikkek:
    def __init__(self, v):
        self.v, self.sef = v, D.Sefaria(v.konyv)
        self.cim = collections.defaultdict(dict)
        for k, x in self.sef.ck.cimszo.items():
            self.cim[V.M.nv(k)].update(x)
        self.memo, self.index = {}, None

    def __call__(self, st):
        """[(fájl, látható szöveg, jelek)] — Strong, rid, szomszédos gyökcikk; ennek híján a címszó."""
        if st not in self.memo:
            c = self.sef.cikkek(st)
            if not c:
                c = self.cim.get(self.v.lemma.get(V.strong_kulcs(st), ''), {})
            self.memo[st] = [self.egy(fajl, e) for _rid, (fajl, e) in sorted(c.items(), key=lambda x: str(x[0]))]
        return self.memo[st]

    def egy(self, fajl, e):
                darabok = list(B._szovegertekek(e, {'headword', 'definition'}))
                lathato, linkek = '', []
                for s in darabok:
                    s = re.sub(r'</?sup>', ' ', s)               # a tapadt sziglum („Wkl^MVG”) két jel
                    for i, resz in enumerate(re.split(r'(<a [^>]*?data-ref="[^"]+"[^>]*>.*?</a>)', s)):
                        m = re.match(r'<a [^>]*?data-ref="([^"]+)"[^>]*>(.*?)</a>', resz)
                        if m:
                            t = B._CIMKE_RX.sub('', m[2])
                            r = re.match(r'(.+?) (\d+)[:.](\d+)', m[1])
                            k = r and self.v.konyv.get(r[1].replace(' ', ''))
                            if k:
                                linkek.append((len(lathato), len(lathato) + len(t), k, t))
                            lathato += t
                        else:
                            lathato += B._CIMKE_RX.sub('', resz)
                    lathato += ' '
                j = []
                for x in jelek(lathato, self.v.konyv):
                    l = next((l for l in linkek if l[0] <= x[1] < l[1]), None)
                    if not l:
                        j.append(x)
                        continue
                    if not j or j[-1][1] < l[0]:             # a link könyve egyszer, a számai külön
                        j.append(('§' + l[2], l[0], l[0], 'w'))
                    if x[3] == 'num':
                        j.append(x)
                return fajl, lathato, j

    def mindenhol(self, jobb):
        """Az archívum azon cikkei, amelyekben a jel utáni első két jel valamelyike áll."""
        if self.index is None:
            self.index, self.osszes = collections.defaultdict(set), []
            for rid, (fajl, e) in sorted(self.sef.rid.items(), key=lambda x: str(x[0])):
                self.osszes.append(self.egy(fajl, e))
                for x in self.osszes[-1][2]:
                    self.index[x[0]].add(len(self.osszes) - 1)
        halmazok = [self.index.get(x[0], set()) for x in jobb[:2]]
        if not halmazok:
            return []
        metszet = set.intersection(*halmazok)
        return [self.osszes[i] for i in sorted(metszet)] if len(metszet) <= 400 else []


def proba(cikkek, bal, jobb, eros_kell=False):
    """(csoport, fájl, idézet) egy jelre. `bal`, `jobb`: a cella jelei a „[…]” előtt / után."""
    if not cikkek:
        return 4, '', ''
    talalt = []
    for fajl, szoveg, j in cikkek:
        for i, x in enumerate(j):
            if not bal or not illik(x, bal[-1]):
                continue
            b = 1
            while b < len(bal) and i - b >= 0 and illik(j[i - b], bal[-1 - b]):
                b += 1
            idegen_utana = i + 1 < len(j) and j[i + 1][3] == 'f'
            k0 = i + 1
            while k0 < len(j) and j[k0][3] == 'f':
                k0 += 1
            r, veg, kezd = 0, None, None
            for k in range(k0, min(k0 + 5, len(j))):
                if jobb and illik(j[k], jobb[0]):
                    r, kezd = 1, k
                    while r < len(jobb) and k + r < len(j) and illik(j[k + r], jobb[r]):
                        r += 1
                    veg = k + r - 1
                    break
            koztes = j[i + 1:kezd] if kezd is not None else j[i + 1:i + 3]
            idegen = idegen_utana or (kezd is not None and any(y[3] == 'f' for y in koztes))
            hezag = RES.search(szoveg[x[2]:(j[kezd][1] if kezd is not None else x[2] + 12)])
            nyelv = bal[-1][0] in NYELV
            eros = b >= 2 or r >= 2 or (nyelv and b >= 1 and r >= 1)
            if idegen and (eros or r >= 1):
                cs = 1
            elif kezd == i + 1 and not hezag and b + r >= 3 and b >= 1 and r >= 1:
                cs = 2
            elif kezd == i + 1 and not hezag and b >= 2 and jobb and r >= 1:
                cs = 2
            else:
                cs = 3
            if eros_kell and not (b >= 1 and r >= 1 and b + r >= 4):
                continue
            pont = b + r + (0.5 if idegen else 0)
            vege = j[veg][2] if veg is not None else j[min(i + 4, len(j) - 1)][2]
            idezet = ' '.join(szoveg[max(j[max(i - 3, 0)][1], 0):vege + 12].split())
            talalt.append((pont, cs, fajl, idezet))
    if not talalt:
        return 3, cikkek[0][0], ''
    legjobb = max(t[0] for t in talalt)
    top = [t for t in talalt if t[0] >= legjobb - 0.5]
    donto = {t[1] for t in top if t[1] != 3}
    if len(donto) == 1:
        cs = donto.pop()
        t = max((t for t in top if t[1] == cs), key=lambda t: t[0])
    else:
        cs, t = 3, max(top, key=lambda t: t[0])
    return cs, t[2], t[3]


def main():
    v = V.Versek()
    ck = Cikkek(v)
    s = git(MAPPA + 'naplo.tsv', ELOTTE).split('\n')
    ix = {c: i for i, c in enumerate(s[1].split('\t'))}
    regi_sorok = [{c: m[i] for c, i in ix.items()} for m in (x.split('\t') for x in s[2:])
                  if len(m) == len(ix) and m[ix['fajta']] == 'csere' and m[ix['tabla']] == V.EN_UT]
    with open(os.path.join(GY, MAPPA, 'nyitott_cserek.tsv'), encoding='utf-8') as f:
        nyitott = [x.split('\t') for x in f.read().split('\n')[2:] if x]
    jelesek = {x[7] for x in nyitott if x[0] == 'angol' and x[4].count(POT) > x[3].count(POT)}
    e_fej, e_sorok = tabla(git(V.EN_UT, ELOTTE).split('\n'))
    jelolt_cella = {'strong=%s|sorszam=%s' % (m[e_fej['strong']], m[e_fej['sorszam']]): m[e_fej['szoveg']]
                    for _n, m in e_sorok}
    n0, ns = tabla(git(V.EN_UT, 'bf3ead404').split('\n'))
    nyers_cella = {'strong=%s|sorszam=%s' % (m[n0['strong']], m[n0['sorszam']]): m[n0['szoveg']] for _n, m in ns}
    ma = B.Tablak(GY)
    en_ma, hu_ma = ma.tabla(V.EN_UT), ma.tabla(V.HU_UT)
    mai_cella = {'strong=%s|sorszam=%s' % (en_ma.cella(i, 'strong'), en_ma.cella(i, 'sorszam')): en_ma.cella(i, 'szoveg')
                 for i in en_ma.adat_sorok()}
    hu = {(hu_ma.cella(i, 'strong'), hu_ma.cella(i, 'jelentes_szam')): hu_ma.cella(i, 'forditas_hu')
          for i in hu_ma.adat_sorok() if hu_ma.cella(i, 'szotar') == 'BDB' and hu_ma.cella(i, 'mezo') == 'forditas_hu'}
    n = V.Naplo(v)
    mai_uj = {r['azon']: r['uj'] for _i, r in n.cserek()}
    cellak = collections.defaultdict(list)
    for r in regi_sorok:
        cellak[r['kulcs']].append(r)

    ki, stat, lapra, jeloles, hipot, gyenge = [], collections.Counter(), {}, {}, {}, []
    for kulcs, sorok in cellak.items():
        sorok.sort(key=lambda r: int(r['pozicio']))
        if not any(r['azon'] in jelesek for r in sorok):
            continue
        st, sz = (x.split('=')[1] for x in kulcs.split('|'))
        cella, nyers = jelolt_cella[kulcs], nyers_cella[kulcs]
        if kulcs not in jeloles:
            uj = RK.en_jelol(nyers)[0]
            poz = []
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, nyers, uj, autojunk=False).get_opcodes():
                poz += [i1] * uj[j1:j2].count(POT) if tag != 'equal' else []
            jeloles[kulcs] = poz
        eltolas, cel_rend, cel_hipo, csop = 0, [], [], {}
        for r in sorok:
            p = int(r['pozicio'])
            rp = p - eltolas
            if nyers[rp:rp + len(r['regi'])] != r['regi']:
                raise SystemExit('HIBA: %s: nyers pozíció' % r['azon'])
            eltolas += len(r['uj']) - len(r['regi'])
            a = r['azon']
            mai = mai_uj.get(a, r['regi'])            # a naplóban nem szereplő csere nyersen áll
            if a in jelesek:
                eredmeny = []
                for m in re.finditer(re.escape(POT), r['uj']):
                    q = p + m.start()
                    bal = [x for x in jelek(cella[max(q - 80, 0):q].split(POT)[-1], v.konyv)][-3:]
                    jobb = jelek(cella[q + len(POT):q + len(POT) + 80].split(POT)[0], v.konyv)[:3]
                    hely = proba(ck(st), bal, jobb)
                    if hely[0] in (3, 4):                # a gyök-bekezdés más Strong alatt is állhat
                        masutt = proba(ck.mindenhol(jobb), bal, jobb, eros_kell=True)
                        if masutt[0] in (1, 2):
                            hely = masutt
                            stat['más cikkben megtalált hely %d' % masutt[0]] += 1
                    eredmeny.append(hely)
                cs = 2 if any(x[0] == 2 for x in eredmeny) else max(x[0] for x in eredmeny)
                jo = next(x for x in eredmeny if x[0] == cs)
                jelszam = r['uj'].count(POT) - r['regi'].count(POT)
                sorszam = cella[:p].count(POT) + 1
                if ('%s' % st, 'sz' + sz) in hu:
                    magyar = 'igen' if hu[(st, 'sz' + sz)].count(POT) >= sorszam + jelszam - 1 else 'nem'
                elif (st, 'teljes') in hu:
                    utana = jelek(cella[p + len(r['uj']):p + len(r['uj']) + 60], v.konyv)
                    h = next((x[0] for x in utana if x[3] in ('num', 'heb')), None)
                    t = hu[(st, 'teljes')]
                    magyar = 'igen' if h and any(h in [y[0] for y in jelek(t[m.end():m.end() + 60], v.konyv)[:4]]
                                                 for m in re.finditer(re.escape(POT), t)) else 'nem'
                else:
                    magyar = 'nincs magyar'
                stat[('csoport', cs)] += 1
                stat[('jel', cs)] += jelszam
                stat[('magyar', cs, magyar)] += 1
                hamis_egy = any(rp - 3 <= x <= rp + len(r['regi']) + 3 for x in jeloles[kulcs])
                stat[('en_jelol', cs, hamis_egy)] += 1
                stat['en_jelol ugyanoda (jel)'] += min(jelszam, sum(rp - 3 <= x <= rp + len(r['regi']) + 3
                                                                    for x in jeloles[kulcs]))
                korny = ' '.join((cella[max(p - 90, 0):p] + r['uj'] + cella[p + len(r['uj']):p + len(r['uj']) + 60])
                                 .split())
                ki.append([a, st, sz, r['regi'], r['uj'], str(cs), jo[1], jo[2], magyar, korny])
                lapra[a] = (cs, st, sz, r, p, cella)
                if cs != 2:
                    mai = r['uj']
            cel_rend.append((rp, len(r['regi']), mai_uj.get(a, r['regi'])))
            cel_hipo.append((rp, len(r['regi']), mai))
        for lista, cel in ((cel_rend, None), (cel_hipo, hipot)):
            t = nyers
            for rp, h, u in reversed(lista):
                t = t[:rp] + u + t[rp + h:]
            if cel is None:
                if t != mai_cella[kulcs]:
                    raise SystemExit('HIBA: %s: a mai cella nem épül újra' % kulcs)
            else:
                cel[kulcs] = t

    sertes = lambda t: sum(h[3] in ('arva', 'glossza') for h in RK.en_helyek(t))
    stat['50. ma (angol, teljes tábla)'] = sum(sertes(t) for t in mai_cella.values())
    stat['50. ha 1+3+4 visszamegy'] = sum(sertes(hipot.get(k, t)) for k, t in mai_cella.items())
    stat['50. ha mind visszamegy'] = sum(sertes(jelolt_cella.get(k, t) if k in hipot else t)
                                         for k, t in mai_cella.items())
    if len(ki) != len(jelesek):
        raise SystemExit('HIBA: %d sor, %d várt' % (len(ki), len(jelesek)))
    ellenorzes = {st: sorted({x[5] for x in ki if x[1] == st}) for st in ('H2498', 'H7139', 'H5471', 'H5953')}
    print('ellenőrző hamis jelek:', ellenorzes)
    for k, x in sorted(stat.items(), key=str):
        print(k, x)
    ki.sort(key=lambda x: (x[5], x[0]))
    V.tsv_ir('jel_igen_eset.tsv', 'A visszavett „[…]”-cserék próbája (F241-KI23.9), BEÍRÁS NÉLKÜL. 1 idegen írás áll; 2 '
             'folyamatos szöveg (cáfolt); 3 nem illeszthető; 4 nincs szócikk. scope=nyitott_cserek.tsv angol „[…]” | '
             'forras=archivum/bdb_egyreteg/jel_igen_eset.py, helyi Sefaria-archívum | ts=2026-12-23',
             ['naplo_azon', 'strong', 'szakasz', 'nyers', 'jelolt', 'csoport', 'sefaria_fajl', 'sefaria_idezet',
              'a_magyarban_all_e_jel', 'kornyezet'], ki)

    def db(cs, m=None):
        return stat[('csoport', cs)] if m is None else stat[('magyar', cs, m)]
    md = ['# A visszavett „[…]” jelek: mi menne vissza (F241-KI23.9, előkészítés, beírás nélkül)', '',
          '**Vissza menne (1+3+4): %d csere (%d jel); nem (2, cáfolt): %d csere (%d jel).**'
          % (db(1) + db(3) + db(4), stat[('jel', 1)] + stat[('jel', 3)] + stat[('jel', 4)], db(2), stat[('jel', 2)]),
          '', 'scope=%d angol „[…]”-csere | forras=archivum/bdb_egyreteg/jel_igen_eset.py, helyi Sefaria-archívum | '
          'ts=2026-12-23' % len(ki), '',
          '| csoport | csere | jel | a magyarban ma áll jel | nem áll | nincs magyar | az `en_jelol` ugyanoda teszi |',
          '|---|---|---|---|---|---|---|']
    nevek = {1: '1 idegen írás áll', 2: '2 folyamatos szöveg (cáfolt)', 3: '3 nem illeszthető', 4: '4 nincs szócikk'}
    for cs, nev in nevek.items():
        md.append('| %s | %d | %d | %d | %d | %d | %d |' % (nev, db(cs), stat[('jel', cs)], db(cs, 'igen'),
                                                          db(cs, 'nem'), db(cs, 'nincs magyar'),
                                                          stat[('en_jelol', cs, True)]))
    md += ['', 'A hely keresése: a Strong cikkei, a `bdb_jp_sefaria` rid-jei és a szomszédos gyökcikkek; ha ott nem '
           'dől el, az egész archívum erős (legalább négy jelű) egyezése (%d „igazolt”, %d „cáfolt” hely így került elő).'
           % (stat['más cikkben megtalált hely 1'], stat['más cikkben megtalált hely 2'])]
    md += ['', 'Az `eszkozok/bdb_rokon_kieses.py` `en_jelol` szabálya a nyers szövegre futtatva %d jelet tesz '
           'ugyanoda (csak Arabic / Ethiopic / Syriac után jelöl).' % stat['en_jelol ugyanoda (jel)'], '',
           '50. szabály szerinti jelöletlen angol hely (teljes tábla): ma %d; ha az 1+3+4 visszamegy, %d; ha mind '
           'visszamegy, %d.' % (stat['50. ma (angol, teljes tábla)'], stat['50. ha 1+3+4 visszamegy'],
                                stat['50. ha mind visszamegy']), '',
           'Ellenőrzés a négy ismert hamis jelen: %s.' % '; '.join('%s → %s. csoport' % (k, ', '.join(x))
                                                                  for k, x in ellenorzes.items()), '',
           'Korlát: a besorolás gépi, a „cáfolt” a Sefaria folyamatos szövegén alapul; ha a Sefaria maga is szó '
           'nélkül, hézag nélkül hagyta ki az idegen szót, az is „cáfolt”-nak látszik. A vak minta (50 + 50) a 3. és '
           '4. csoportból: `vak/jel_vak.tsv`.', '']
    with open(os.path.join(GY, MAPPA, 'jel_igen_eset.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(md))

    rnd = random.Random(MAG)
    tetelek = []
    for cs in (4, 3):
        jel = sorted(a for a, x in lapra.items() if x[0] == cs)
        tetelek += [(a, cs) for a in rnd.sample(jel, min(50, len(jel)))]
    rnd.shuffle(tetelek)
    lap, kulcsok = [], []
    for i, (a, cs) in enumerate(tetelek, 1):
        _cs, st, sz, r, p, cella = lapra[a]
        vak = 'jel-%03d' % i
        alakok = [('regi', r['regi']), ('uj', r['uj'])]
        rnd.shuffle(alakok)
        szoveg = '%s___%s' % (cella[max(p - 160, 0):p], cella[p + len(r['uj']):p + len(r['uj']) + 160])
        versek = sorted(v.idezett(cella, p)[:8])
        lap.append([vak, st, sz] + [x[1] or '(üres)' for x in alakok]
                   + [szoveg, ' | '.join('%s: %s' % (h, v.szoveg(h)) for h in versek)])
        kulcsok.append([vak, a, str(cs), 'A' if alakok[0][0] == 'regi' else 'B', 'A' if alakok[0][0] == 'uj' else 'B'])
    fej = 'F241-KI23.9 vak minta („[…]”, mag %d). ' % MAG
    V.tsv_ir('vak/jel_vak.tsv', fej + 'A és B a két alak véletlen sorrendben; ___ a vitatott hely.',
             ['vak_azon', 'strong', 'szakasz', 'A', 'B', 'szovegkornyezet', 'idezett_versek_TAHOT'], lap)
    V.tsv_ir('vak/jel_kulcs.tsv', fej + 'KULCS: az ítélő nem kapja meg.',
             ['vak_azon', 'naplo_azon', 'csoport', 'regi_betuje', 'uj_betuje'], kulcsok)
    return 0


if __name__ == '__main__':
    sys.exit(main())
