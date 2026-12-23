#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV (F241-KI23.9): a BDB-ág utólagos közös naplója (naplok/BEOLVASZTAS/bdb_pr/naplo.tsv) és összegzése.

A bf3ead404 és a mai állapot minden eltérő cellája (bdb_szakaszok: szoveg, jel; forditasok BDB: forditas_hu)
szóhatáros cserékre bontva; a `forras_hash` követése a közös beolvasztó motorjának `szarmaztatott` sora. Az ok,
az indok és a proveniencia a régi import-naplókból (BDB_BEOLVASZTAS, _2_, _3_, BDB_MAQQEF_IGAZOLT); formális tanú
csak ott, ahol a régi sor TAHOT-verset nevez meg, és az új alak ott a tanúkapu idézetkeresőjével megvan.
A napló tanúkapun nem ment át (utólagos napló). Minden cella visszajátszása ellenőrzött. `[--ir]`.
TSV: split / join.
"""
import bisect
import collections
import difflib
import os
import re
import subprocess
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(ITT))
sys.path.insert(0, os.path.join(GY, 'eszkozok', 'beolvaszto'))
import beolvaszt as B  # noqa: E402

LANC = 'bdb_pr'
EN, HU = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
KI = 'naplok/BEOLVASZTAS/bdb_pr/naplo.tsv'
OSSZ = 'naplok/BEOLVASZTAS/bdb_pr/naplo_osszegzes.md'
GAZDATLAN = 'naplok/BEOLVASZTAS/bdb_pr/gazdatlan.tsv'
nfd = lambda t: unicodedata.normalize('NFD', t)
TAHOT_HELY = re.compile(r'((?:[1-5] ?)?[A-ZÁÉÍÓÖŐÚÜ][a-záéíóöőúüű]+ \d{1,3}:\d{1,3})')


def olvas(p):
    """[{oszlop: érték}] egy régi naplóból."""
    with open(os.path.join(GY, p), encoding='utf-8') as f:
        s = [x for x in f.read().split('\n') if x and not x.startswith('#')]
    h = s[0].split('\t')
    return [dict(zip(h, x.split('\t'))) for x in s[1:]]


def regi_sorok():
    """{(nyelv, strong, szakasz): [sor]}; a sor: forras (napló), osztaly, regi, uj, indok, prov, helyek (TAHOT)."""
    ki = collections.defaultdict(list)

    def add(nyelvek, strong, sz, **r):
        r['regi'], r['uj'] = nfd(r['regi']), nfd(r['uj'])
        if not r['uj']:
            return
        sz = sz[2:] if sz.startswith('sz') else sz
        for ny in nyelvek:
            ki[(ny, strong, sz)].append(r)

    for d in olvas('naplok/BDB_BEOLVASZTAS_2026-12-22.tsv'):
        if d['allapot'] == 'elvetve':
            continue
        h = []
        m = re.search(r'TAHOT %s' % TAHOT_HELY.pattern, d['indok'])
        if m:
            h = [m[1]]
        add(('en', 'hu'), d['strong'], d['sorszam'], forras='BDB_BEOLVASZTAS', osztaly=d['hiba'],
            regi=d['forras_alak'], uj=d['javitott_alak'], indok=d['indok'], prov=d['proveniencia'], helyek=h)
    for d in olvas('naplok/BDB_BEOLVASZTAS_2_2026-12-22.tsv'):
        h = TAHOT_HELY.findall(d['indok']) if re.search('TAHOT|héber Biblia', d['indok']) else []
        add((d['nyelv'],), d['strong'], d['hely'], forras='BDB_BEOLVASZTAS_2', osztaly=d['osztaly'],
            regi=d['regi'], uj=d['uj'], indok=d['indok'],
            prov='scope=%s | forras=naplok/BDB_BEOLVASZTAS_2_2026-12-22.tsv | ts=2026-12-22' % d['strong'], helyek=h)
    for p, nev in (('naplok/BDB_BEOLVASZTAS_3_2026-12-22.tsv', 'BDB_BEOLVASZTAS_3'),
                   ('naplok/BDB_MAQQEF_IGAZOLT_2026-12-22.tsv', 'BDB_MAQQEF_IGAZOLT')):
        for d in olvas(p):
            if d['osztaly'] == 'nincs_tanu':
                continue
            h = []
            if d['osztaly'].startswith(('vers_', 'tahot_')):
                h = TAHOT_HELY.findall(d['tanu'])[:1]
            add((d['nyelv'],), d['strong'], d['szakasz'], forras=nev, osztaly=d['osztaly'], regi=d['regi'],
                uj=d['uj'], indok='%s: %s' % (d['osztaly'], d['tanu']),
                prov='scope=%s | forras=%s | ts=2026-12-22' % (d['strong'], p), helyek=h)
    return ki


def betusor(tokenek):
    """A tokenek mássalhangzó-multihalmaza, a pe/mem és rés/dálet csere nélkül (a szócsere felismeréséhez)."""
    return collections.Counter(re.sub('[^א-ת]', '', nfd(''.join(tokenek))).translate(str.maketrans('ךםןףץפד', 'כמנמצמר')))


def nyers_sorok(p):
    """[{oszlop: érték}] a bf3ead404 egy táblájából, és a mai tábla (strong, kulcs, régi alak) kulcsai."""
    s = subprocess.run(['git', '-C', GY, 'show', 'bf3ead404:' + p], capture_output=True, check=True).stdout
    s = [x for x in s.decode('utf-8-sig').split('\n') if x and not x.startswith('#')]
    h = s[0].split('\t')
    return [dict(zip(h, x.split('\t'))) for x in s[1:]]


def potlo_sorok():
    """A második kör forrásai: a bf3ead404 javítótáblái. B78: a mai táblából kikerült BDB-sorok."""
    with open(os.path.join(GY, 'adat/szotar_hu_javitas.tsv'), encoding='utf-8') as f:
        ma = {tuple(x.split('\t')[:4]) for x in f.read().split('\n')}
    ki = collections.defaultdict(list)                       # (nyelv, strong) -> [sor]
    for d in nyers_sorok('adat/szotar_hu_javitas.tsv'):
        if d['szotar'] != 'BDB' or (d['szotar'], d['strong'], d['kulcs'], d['hibas_alak']) in ma:
            continue
        ki[('hu', d['strong'])].append(dict(forras='szotar_hu_javitas', osztaly='B78', sz=d['kulcs'],
                                             regi=d['hibas_alak'], uj=d['javitott_alak'],
                                             indok='B78 %s: %s' % (d['tetel'], d['indok']), prov=d['proveniencia']))
    for ny in ('en', 'hu'):
        for d in nyers_sorok('adat/bdb_forras_javitas.tsv'):
            if d['allapot'] in ('javitva', 'javitva_alak_szerint', 'kezi') and d['javitott_alak']:
                ki[(ny, d['strong'])].append(dict(forras='bdb_forras_javitas', osztaly=d['hiba'], sz=d['sorszam'],
                                                  regi=d['forras_alak'], uj=d['javitott_alak'], indok=d['indok'],
                                                  prov=d['proveniencia']))
        for d in nyers_sorok('adat/bdb_igehely_javitas.tsv'):
            if d['allapot'] == 'javitva':
                ki[(ny, d['strong'])].append(dict(forras='bdb_igehely_javitas', osztaly='igehely', sz='',
                                                  regi=d['forras_hivatkozas'], uj=d['javitott_hivatkozas'],
                                                  indok=d['indok'], prov=d['proveniencia']))
    return ki


def nmap(t):
    """(összevetési alak, eredeti pozíciók): pontozás, hangsúly, geres nélkül, a maqqéf szóköz."""
    ki, poz = [], []
    for i, c in enumerate(t):
        for d in nfd(c):
            if '\u0591' <= d <= '\u05bd' or d in '\u05bf\u05c1\u05c2\u05c7\u05f3':
                continue
            ki.append(' ' if d == '\u05be' else d)
            poz.append(i)
    return ''.join(ki), poz


def helybeli(sorok, ncella, poz, p, q, rovid_o):
    """Azok a sorok, amelyeknek a javított alakja a mai cellában a [p, q) csere helyén áll (a változó szakaszon)."""
    lo, hi = bisect.bisect_left(poz, p), bisect.bisect_left(poz, q)
    ki = []
    for x in sorok:
        a, b = x.setdefault('_n', (nmap(x['regi'])[0].strip(), nmap(x['uj'])[0].strip()))
        if not b or a == b:
            continue
        e = 0
        while e < min(len(a), len(b)) and a[e] == b[e]:
            e += 1
        v = 0
        while v < min(len(a), len(b)) - e and a[-1 - v] == b[-1 - v]:
            v += 1
        if len(b) < 6 and a not in rovid_o:
            continue
        i = ncella.find(b)
        while i >= 0:
            if lo <= i + max(e, len(b) - v) + 1 and hi >= i + e - 1:
                ki.append(x)
                break
            i = ncella.find(b, i + 1)
    return ki


def darabol(regi, uj):
    """[(uj-beli kezdet, régi rész, új rész)]: szóhatáros, nem üres régi részű cserék, balról jobbra."""
    a, b = re.findall(r'\S+\s*|\s+', regi), re.findall(r'\S+\s*|\s+', uj)
    ops = [list(o[1:]) for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != 'equal']
    # szórendcsere: ha egy darab betűi nem egyeznek, de a közeli (legfeljebb 4 szónyi közű) darabokkal együtt igen
    osszevont, k = [], 0
    while k < len(ops):
        i1, i2, j1, j2 = ops[k]
        veg = k
        if betusor(a[i1:i2]) != betusor(b[j1:j2]):
            for m in range(k + 1, min(k + 8, len(ops))):
                if ops[m][0] - ops[m - 1][1] > 4:
                    break
                if betusor(a[i1:ops[m][1]]) == betusor(b[j1:ops[m][3]]):
                    veg = m
                    break
        osszevont.append([i1, ops[veg][1], j1, ops[veg][3]])
        k = veg + 1
    ops = osszevont
    ki = []
    for i1, i2, j1, j2 in ops:
        if ki:
            p = ki[-1]
            mozgas = i1 == i2 or j1 == j2 or p[0] == p[1] or p[2] == p[3]
            if i1 - p[1] <= (2 if mozgas else 0):
                p[1], p[3] = i2, j2
                continue
        ki.append([i1, i2, j1, j2])
    # üres régi rész nem lehet: a szomszéd változatlan szóval bővítve, az így érintkezők összevonva
    for p in ki:
        if p[0] == p[1]:
            if p[0] > 0:
                p[0] -= 1
                p[2] -= 1
            else:
                p[1] += 1
                p[3] += 1
    egy = []
    for p in ki:
        if egy and p[0] < egy[-1][1]:
            egy[-1][1], egy[-1][3] = max(egy[-1][1], p[1]), max(egy[-1][3], p[3])
        else:
            egy.append(p)
    poz_b = [0]
    for t in b:
        poz_b.append(poz_b[-1] + len(t))
    ki = []
    for i1, i2, j1, j2 in egy:
        r, u, p = ''.join(a[i1:i2]), ''.join(b[j1:j2]), poz_b[j1]
        n = 0                                               # közös záró szóköz le
        while n < min(len(r), len(u)) - 1 and r[-1 - n] == u[-1 - n] and r[-1 - n].isspace():
            n += 1
        if n:
            r, u = r[:-n], u[:-n]
        ki.append((p, r, u))
    return ki


def bovit(t, p, hossz):
    """A [p, p+hossz) rész két-két szomszéd szóval, NFD-ben."""
    i, j = p, p + hossz
    for _ in range(3):
        i = max(t.rfind(' ', 0, max(i, 0)), 0)
        j = t.find(' ', j + 1) if 0 <= j < len(t) else -1
    return nfd(t[max(i, 0):j if j >= 0 else len(t)])


def alaki_osztaly(r, u):
    """A csere szerkezeti osztályai a két szövegrészből (ha a régi naplók nem azonosítják)."""
    ki = set()
    r, u = nfd(r), nfd(u)
    if u.count('־') > r.count('־'):
        ki.add('maqqef')
    jegy = lambda t: re.sub('[^0-9:,;.()\\[\\]]', '', t)
    if jegy(r) != jegy(u):
        ki.add('hivatkozas_vagy_irasjel')
    szavak = lambda t: sorted(re.findall('[א-ת]+', t.replace('־', ' ')))
    betuk = lambda t: collections.Counter(re.sub('[^א-ת]', '', t))
    if betuk(r) != betuk(u):
        ki.add('betu')
    elif szavak(r) == szavak(u) and re.findall('[א-ת]+', r) != re.findall('[א-ת]+', u):
        ki.add('szorend')
    return ki or {'egyeb'}


def main():
    ir = '--ir' in sys.argv
    alap = subprocess.run(['git', '-C', GY, 'rev-parse', 'bf3ead404'], capture_output=True, check=True,
                          text=True).stdout.strip()
    ma = B.Tablak(GY)
    allapot = B.Allapot(B.Tablak(GY, B.git_olvaso(GY, alap)))
    jegyzek = B.Jegyzek.betolt(GY)
    regiek = regi_sorok()
    potlo = potlo_sorok()
    gazdatlan, hasznalt_b78 = [], set()
    idezet_memo = {}

    def megvan(hely, idezet):
        if (hely, idezet) not in idezet_memo:
            idezet_memo[(hely, idezet)] = jegyzek.idezet_megvan('TAHOT', hely, idezet)
        return idezet_memo[(hely, idezet)]

    feladat = []                                            # (tábla, kulcs, mező, nyelv, strong, szakasz)
    for tabla, mezok in ((EN, ('jel', 'szoveg')), (HU, ('forditas_hu',))):
        t0, t = allapot.tablak.tabla(tabla), ma.tabla(tabla)
        sorok0, sorok = list(t0.adat_sorok()), list(t.adat_sorok())
        if len(sorok0) != len(sorok):
            raise SystemExit('HIBA: %s: a sorok száma eltér' % tabla)
        for i0, i in zip(sorok0, sorok):
            if tabla == HU:
                if t.cella(i, 'szotar') != 'BDB' or t.cella(i, 'mezo') != 'forditas_hu':
                    continue
                oszl = ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo')
                ny, sz = 'hu', t.cella(i, 'jelentes_szam')
            else:
                oszl = ('strong', 'sorszam')
                ny, sz = 'en', t.cella(i, 'sorszam')
            if any(t.cella(i, o) != t0.cella(i0, o) for o in oszl):
                raise SystemExit('HIBA: %s: a sorrend eltér (%d)' % (tabla, i))
            kulcs = '|'.join('%s=%s' % (o, t.cella(i, o)) for o in oszl)
            for mezo in mezok:
                if t0.cella(i0, mezo) != t.cella(i, mezo):
                    feladat.append((tabla, kulcs, mezo, ny, t.cella(i, 'strong'), sz, i))
    strong_sz = collections.defaultdict(list)
    for k in regiek:
        strong_sz[k[:2]].append(k[2])

    sorok, n = [], 0
    stat = collections.Counter()
    for tabla, kulcs, mezo, ny, strong, sz, i in feladat:
        t0 = allapot.tablak.tabla(tabla)
        regi, uj = t0.cella(i, mezo), ma.tabla(tabla).cella(i, mezo)
        if ny == 'en':
            jel = regiek.get((ny, strong, sz), [])
        elif sz.startswith('sz'):
            jel = regiek.get((ny, strong, sz[2:]), []) + regiek.get((ny, strong, 'teljes'), [])
        else:
            jel = [r for s in strong_sz.get((ny, strong), []) for r in regiek[(ny, strong, s)]]
        stat['cella %s %s' % (ny, mezo)] += 1
        ncella, poz = nmap(uj)
        szurok = [x for x in potlo.get((ny, strong), []) + jel
                  if not (x['forras'] == 'szotar_hu_javitas' and sz.startswith('sz') and x['sz'] != sz[2:])]
        for p, r, u in darabol(regi, uj):
            most = allapot.tablak.tabla(tabla).cella(i, mezo)
            O, N = bovit(most, p, len(r)), bovit(most[:p] + u + most[p + len(r):], p, len(u))
            talalt = [x for x in jel if x['uj'] in N and (x['uj'] not in O or (
                x['regi'] and x['regi'] in O and x['regi'] not in N))]
            if not talalt and ny == 'hu':
                # a magyar szövegben a könyvnevek magyarok: a hivatkozás-javítás a fejezet:vers számokkal azonosítva
                cv = lambda t: set(re.findall(r'\d+:\d+', t))
                talalt = [x for x in jel if x['osztaly'] == 'hivatkozas' and cv(x['uj']) and cv(x['uj']) <= cv(N)
                          and not cv(x['uj']) <= cv(O)]
            n += 1
            azon = B.azonosito(LANC, n)
            if not talalt:
                talalt = helybeli(szurok, ncella, poz, p, p + len(u), nmap(O)[0])
                if not talalt:
                    # a hivatkozás-javítás a fejezet:vers számokkal (a könyvnév nyelvenként más)
                    cv = lambda t: set(re.findall(r'\d+:\d+', t))
                    talalt = [x for x in szurok if x['osztaly'] == 'igehely' and cv(x['uj']) <= cv(u) - cv(r)
                              and cv(x['regi']) <= cv(r)]
                if talalt:
                    stat['második körben kötve %s' % ny] += 1
                    for f in sorted({x['forras'] for x in talalt[:1]}):
                        stat['második kör forrása %s %s' % (f, ny)] += 1
            tanuk, helyek = [], []
            for x in talalt:
                for h in x.get('helyek', []):
                    q = x['uj'].strip()
                    if h not in helyek and q in nfd(u) and len(q) >= 2 and megvan(h, q):
                        helyek.append(h)
                        tanuk.append('TAHOT::%s::igazol::%s' % (h, q))
            for x in talalt:
                if x['forras'] == 'szotar_hu_javitas':
                    hasznalt_b78.add((x['sz'], x['regi'], x['uj']))
            if talalt:
                osztalyok = sorted({x['osztaly'] for x in talalt})
                oszt = sorted({'maqqef' if o.endswith(('_kotve', 'maqqef')) else o for o in osztalyok})
                indokok = list(dict.fromkeys(x['indok'] for x in talalt))
                indok = ' | '.join(indokok[:3]) + (' (+%d további)' % (len(indokok) - 3) if len(indokok) > 3 else '')
                prov = talalt[0]['prov']
                ok = '+'.join(oszt)
                stat['azonosított %s' % ny] += 1
            else:
                indok = 'a régi import-naplókban ehhez a cseréhez nem azonosítható sor'
                prov = 'manual'
                oszt = sorted(alaki_osztaly(r, u))
                ok = 'azonositatlan:' + '+'.join(oszt)
                stat['azonosítatlan %s' % ny] += 1
                gazdatlan.append([azon, ny, strong, sz, mezo, r, u, ok])
            tanusag = 'egy' if tanuk else 'nincs'
            stat['összes %s %s' % (ny, tanusag)] += 1
            for o in oszt:
                stat[('osztaly', o if talalt else 'azonositatlan:' + o, ny, tanusag)] += 1
            if len(oszt) > 1:
                stat['több osztályú %s' % ny] += 1
            sor = {'azon': azon, 'lanc': LANC, 'fajta': 'csere', 'tabla': tabla, 'kulcs': kulcs, 'mezo': mezo,
                   'pozicio': str(p), 'regi': r, 'uj': u, 'ok': ok, 'tanuk': ' ;; '.join(tanuk),
                   'indok': ' '.join(indok.split()), 'proveniencia': prov, 'vonatkozik': ''}
            sorok.append(sor)
            for d in allapot.lep(sor):
                n += 1
                sorok.append(B._szarmaztatott_sor(B.azonosito(LANC, n), LANC, d))
                stat['szarmaztatott'] += 1
        if allapot.tablak.tabla(tabla).cella(i, mezo) != uj:
            raise SystemExit('HIBA: a cserék nem adják a mai cellát: %s %s %s' % (tabla, kulcs, mezo))

    print('B78 kikerült BDB-sor:', sum(x['forras'] == 'szotar_hu_javitas' for v in potlo.values() for x in v),
          'ebből cseréhez kötve:', len(hasznalt_b78))
    elter = collections.Counter()
    for tabla in (EN, HU):
        a, t = allapot.tablak.tabla(tabla), ma.tabla(tabla)
        oszlopok = ('jel', 'szoveg') if tabla == EN else ('forditas_hu', 'forras_hash')
        for i0, i in zip(a.adat_sorok(), t.adat_sorok()):
            for o in oszlopok:
                if a.cella(i0, o) != t.cella(i, o):
                    elter[o] += 1
    print('cellánként eltérő a visszajátszás után:', dict(elter) or 'nincs')
    for k, v in sorted(stat.items(), key=str):
        print(k, v)

    if ir:
        fej = '%s | lanc=%s | alap=%s | fogyasztó nem olvassa' % (B.NAPLO_CIM, LANC, alap)
        adat = [fej, '\t'.join(B.NAPLO_OSZLOPOK)]
        for s in sorok:
            m = [s[o] for o in B.NAPLO_OSZLOPOK]
            if any('\t' in x or '\n' in x or '\r' in x for x in m):
                raise SystemExit('HIBA: tab vagy sortörés: %s' % s['azon'])
            adat.append('\t'.join(m))
        with open(os.path.join(GY, KI), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(adat) + '\n')
        osztalyok = collections.defaultdict(collections.Counter)
        for k, v in stat.items():
            if isinstance(k, tuple):
                osztalyok[(k[1], k[2])][k[3]] += v
        cs = sum(1 for s in sorok if s['fajta'] == 'csere')
        md = ['# A BDB-ág közös naplójának összegzése (F241-KI23.9)', '',
              'scope=adat/bdb_szakaszok.tsv (szoveg, jel), adat/forditasok.tsv (BDB forditas_hu), alap %s -> mai | '
              'forras=archivum/bdb_egyreteg/naplo_kozos.py | ts=2026-12-23' % alap[:9], '',
              'Cserék: **%d**; származtatott `forras_hash` sor: %d. Két független tanúval: **0** (angol 0, magyar 0).'
              % (cs, stat['szarmaztatott']), '',
              '| nyelv | cella | csere | két tanú | egy tanú (TAHOT) | tanú nélkül | régi sorhoz nem köthető |',
              '|---|---|---|---|---|---|---|']
        for ny, nev, mezok in (('en', 'angol', ('jel', 'szoveg')), ('hu', 'magyar', ('forditas_hu',))):
            egy, nincs = stat['összes %s egy' % ny], stat['összes %s nincs' % ny]
            md.append('| %s | %d | %d | 0 | %d | %d | %d |' % (
                nev, sum(stat['cella %s %s' % (ny, m)] for m in mezok), egy + nincs, egy, nincs,
                stat['azonosítatlan %s' % ny]))
        md += ['', '## Osztályonként', '',
               'Egy csere több osztályba is tartozhat (angol %d, magyar %d ilyen), ezért az oszlopok összege a cserék '
               'számánál nagyobb. Az `azonositatlan:` osztály a szövegrészek szerkezetéből képzett, nem a régi napló '
               'ítélete.' % (stat['több osztályú en'], stat['több osztályú hu']), '',
               '| osztály | nyelv | két tanú | egy tanú | tanú nélkül |', '|---|---|---|---|---|']
        for (o, ny), c in sorted(osztalyok.items()):
            md.append('| %s | %s | 0 | %d | %d |' % (o, {'en': 'angol', 'hu': 'magyar'}[ny], c['egy'], c['nincs']))
        md += ['', '## Korlátok', '',
               '- A napló utólagos: a cserék a tanúkapun nem mentek át, az `utomeres` ezért a tanú nélküli és az '
               'egytanús sorokon bukik.',
               '- Formális tanú csak TAHOT-vers lehet (a régi napló megnevezte, az idézet ott megvan); a Sefaria-tanú '
               'fájlneve a régi naplókban nem szerepel, ezért `SEFARIA_BDB` tétel nincs. Az idézetkereső a '
               'szóközöket nem nézi.',
               '- A csere és a régi naplósor párosítása szövegegyezés (az új alak a csere környezetében); egy cserébe '
               'több régi javítás is eshet, és a tanú ilyenkor csak a csere egy részét fedi.',
               '- A `beolvaszt.py visszajatszas` teljes táblát vet össze; a naplón kívüli oszlopok és fejlécek '
               '(`eredet`, `belso_fejek`, `megjegyzes`, megjegyzéssorok) miatt megáll. A naplózott mezők és a '
               '`forras_hash` cellánkénti egyezését a generáló szkript ellenőrzi.', '']
        with open(os.path.join(GY, OSSZ), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(md))
        with open(os.path.join(GY, GAZDATLAN), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(['# A közös napló cseréi, amelyekhez nincs eredeti javítósor (F241-KI23.9). Fogyasztó nem olvassa.',
                               'azon\tnyelv\tstrong\tszakasz\tmezo\tregi\tuj\tszerkezeti_osztaly']
                              + ['\t'.join(x) for x in gazdatlan]) + '\n')
        print('írva', os.path.getsize(os.path.join(GY, KI)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
