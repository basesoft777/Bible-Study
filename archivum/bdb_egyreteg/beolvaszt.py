#!/usr/bin/env python
"""A BDB-javítások egyszeri beolvasztása a projekt saját forrásadatába (F241-BDB1; a szerkesztő, 2026-12-22: „Most javító
rétegeket tartunk karban. Ez meg kell szüntetni.”).

Bemenet: a `adat/bdb_szakaszok.tsv` (a `bont.py` importja) és a `adat/bdb_forras_javitas.tsv` `javitva` / `kezi` sorai.
Kimenet: a `adat/bdb_szakaszok.tsv` gondozott forrásként, soronkénti `eredet` mezővel (`nyers` / `javitott:<osztály>[,…]`),
és az import-napló (`naplok/BDB_BEOLVASZTAS_2026-12-22.tsv`: a beolvasztott javítások, okkal; fogyasztó nem olvassa).

A javítások helye és sorrendje a megszűnő ráillesztőké (`nezet_general.py`, `szakasz_bemenet.py`, `bdb_vers_jelentes.py`):
  1. soron belül: `pe_mem` (a szó-sorszám k-adik dagesses memje), `res_dalet` (a szó-sorszám szava, NFD), `heber_sorrend`
     (a NYERS sorszöveg k-adik előfordulása), `atiras` (a sor k-adik torz átírása), `zarojel` (az angol részszöveg);
  2. a Strong-nézetben (jel + szöveg, egy szóközzel): `hivatkozas` (a k-adik egész-token), `hivatkozas_kezi` (a k-adik
     fejezet:vers alak); a csere a sor `szoveg` mezőjébe vágódik vissza, és a javítás `sorszam`-ának sorába kell esnie.
A `jelolo_hianyzik` (szerkezeti) a `bont.py` régi importjában már a táblában áll: a sora `eredet`-et kap. A `hamis_jelolo` és a
magyar `zarojel` sor nem az angol szöveg javítása (l. a jelentést). Sikertelen illesztésnél a szkript megáll, és nem ír.

  python eszkozok/bdb_jelolt/beolvaszt.py            próba: statisztika, írás nélkül
  python eszkozok/bdb_jelolt/beolvaszt.py --ir       a tábla és a napló írása
TSV: split('\\t') / '\\t'.join, csv modul nélkül.
"""
import argparse
import collections
import os
import re
import sys
import unicodedata

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import belso_tanu  # noqa: E402
import forras_javit  # noqa: E402
import nezet_general  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(ITT))
TABLA = os.path.join(GYOKER, 'adat', 'bdb_szakaszok.tsv')
JAV = os.path.join(GYOKER, 'adat', 'bdb_forras_javitas.tsv')
NAPLO = os.path.join(GYOKER, 'naplok', 'BDB_BEOLVASZTAS_2026-12-22.tsv')

SOR_OSZTALY = ('pe_mem', 'res_dalet', 'heber_sorrend', 'atiras', 'zarojel')
NEZET_OSZTALY = ('hivatkozas', 'hivatkozas_kezi')
SZERKEZETI = ('jelolo_hianyzik',)
NEM_SZOVEG = ('hamis_jelolo',)
FEJ_MEGJ = ('# GONDOZOTT FORRÁS (F241-BDB1; a szerkesztő, 2026-12-22): a projekt saját BDB-forrásadata. A javítás közvetlenül ebben a '
            'táblában történik, commitban, a sor `eredet` mezőjével (`nyers` / `javitott:<osztály>`); javítóréteg nincs, minden '
            'fogyasztó ezt olvassa. A nyers forrást (konkordancia/lexikonok_nyers/) csak az import (eszkozok/bdb_jelolt/bont.py, '
            'háromutas egyesítéssel) olvassa. Séma: adat/SEMA.md, bdb_szakaszok.tsv.')
# a kézi hivatkozás-javítás (hivatkozas_kezi) magyar könyvneve → a BDB angol könyvnév-alakja (a 14 könyves sor könyvei)
ANGOL_KONYV = {'1Kir': '1Kin', 'Préd': 'Eccl', 'Jóel': 'Joel', 'Dán': 'Dan', 'Ézs': 'Isa', '5Móz': 'Deut', 'Jón': 'Jonah',
               'JSir': 'Lam'}
HIVKEZI_RE = r'(?<!\S)%s(?:(?![^\s,;.)\]])|(?=-\d+[\s,;.)\]]))'


ELVETETT = []      # a beolvasztásból elvetett javítások (okkal; a naplóba)
MAGYAR = []        # a magyar fordítás alakjára szóló sorok (zarojel): a magyar beolvasztás bemenete
NEM_BEOLVASZTOTT = []  # nem szövegjavítás (hamis_jelolo)
KITERJESZTETT = []     # alak szerint kiterjesztett javítás (a megjelenítés szabálya), soronként
sys.path.insert(0, os.path.dirname(ITT))
import bdb_rovidites as R  # noqa: E402
ALAK_SZERINT = (('heber_sorrend', lambda t, st: R._sorrend_csere(t, st)), ('betu', lambda t, st: R.betu_javit(t, st)),
                ('atiras', lambda t, st: R.atiras_javit(t, st)), ('zarojel', lambda t, st: R.zarojel_javit(t, st)))


class Hiba(Exception):
    pass


def tabla_olvas(ut=TABLA):
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    fejsorok = [s for s in sorok[:2] if s.startswith('#')]
    fej = sorok[len(fejsorok)].split('\t')
    adat = [dict(zip(fej, s.split('\t'))) for s in sorok[len(fejsorok) + 1:] if s]
    return fejsorok, fej, adat


def javitasok(ut=JAV):
    ki = collections.defaultdict(list)
    for d in nezet_general.olvas(ut):
        if d['allapot'] in ('javitva', 'kezi'):
            ki[d['strong']].append(d)
    return ki


def res_dalet_hely(szoveg, d):
    """A rés/dálet csere helye a NYERS sorszövegben: (index, új betű). A tanú NFD-ben számolja a szavakat (a prezentációs
    alakok, pl. U+FB2A, bomlanak), ezért karakterenkénti NFD az eredeti indexek térképével; a csere betűszámtartó."""
    nfd = unicodedata.normalize
    t, ind = [], []
    for i, c in enumerate(szoveg):
        for c2 in nfd('NFD', c):
            t.append(c2)
            ind.append(i)
    t = ''.join(t)
    szavak = list(belso_tanu.HEB.finditer(t.replace('־', ' ')))
    k = int(d['szo_sorszam'])
    if k > len(szavak) or nfd('NFD', szavak[k - 1].group(0)) != nfd('NFD', d['forras_alak']):
        raise Hiba('res_dalet: a %d. szó nem a forrás alakja (%s/%s)' % (k, d['strong'], d['sorszam']))
    m = szavak[k - 1]
    a, b = ind[m.start()], ind[m.end() - 1] + 1
    f, j = nfd('NFD', d['forras_alak']), nfd('NFD', d['javitott_alak'])
    elt = [i for i, (p, q) in enumerate(zip(f, j)) if p != q]
    if len(f) != len(j) or len(elt) != 1 or f[elt[0]] not in 'רד':
        raise Hiba('res_dalet: nem egybetűs rés/dálet csere (%s/%s)' % (d['strong'], d['sorszam']))
    n = f[:elt[0] + 1].count(f[elt[0]])
    hely = [a + i for i, c in enumerate(szoveg[a:b]) if c == f[elt[0]]]
    if len(hely) < n:
        raise Hiba('res_dalet: a betű nem található (%s/%s)' % (d['strong'], d['sorszam']))
    return hely[n - 1], j[elt[0]]


def atiras_sorban(szoveg, d):
    poz = [m.start() for m in forras_javit.ATIRAS_ALAK.finditer(szoveg) if m.group(0) == d['forras_alak']]
    k = int(d['elofordulas'])
    if k > len(poz):
        raise Hiba('atiras: nincs %d. előfordulás' % k)
    return poz[k - 1]


def strong_beolvaszt(sorok, jav, stat, naplo):
    """Egy Strong sorai (dict-másolatok) a javításokkal; a sorok `eredet`-halmaza a `_eredet` kulcsban.

    Minden javítás a NYERS sorszöveghez viszonyított szerkesztés (kezdet, vég, új szöveg, javítás); a sor szerkesztései
    átfedés nélkül, hátulról előre íródnak be. Átfedés csak a pe/mem és a héber sorrend között megengedett (a pe/mem a
    sorrend-csere alakjába kerül), és a pe/mem–rés/dálet ütközésnél (a rés/dálet elvetve); minden más átfedés megállít."""
    nyers = {x['sorszam']: x['szoveg'] for x in sorok}
    szerint = {x['sorszam']: x for x in sorok}
    for x in sorok:
        x['_eredet'] = set()
    oszt = collections.defaultdict(lambda: collections.defaultdict(list))
    for d in jav:
        oszt[d['hiba']][d['sorszam']].append(d)
    szerk = collections.defaultdict(list)          # sorszam -> [(i, e, uj, [javítások], osztály)]
    # pe_mem: betűszámtartó, karakterenkénti szerkesztés
    pe_mem_szo = set()
    for sz, l in oszt['pe_mem'].items():
        uj, h = nezet_general.pe_mem_sorban(nyers[sz], l)
        if h:
            raise Hiba('pe_mem: %d sikertelen (%s/%s)' % (h, l[0]['strong'], sz))
        if len(uj) != len(nyers[sz]):
            raise Hiba('pe_mem: hosszváltozás (%s/%s)' % (l[0]['strong'], sz))
        for i, (a, b) in enumerate(zip(nyers[sz], uj)):
            if a != b:
                szerk[sz].append((i, i + 1, b, [], 'pe_mem'))
        szerk[sz].append((-1, -1, '', l, 'pe_mem'))   # a javítások naplózása (hely nélkül)
        pe_mem_szo.update((sz, d['szo_sorszam']) for d in l)
    for sz, l in oszt['res_dalet'].items():
        for d in l:
            if (sz, d['szo_sorszam']) in pe_mem_szo:
                stat['res_dalet_pe_mem_utkozes_elvetve'] += 1
                ELVETETT.append(dict(d, allapot='elvetve', indok='ELVETVE (pe/mem ütközés: ugyanarra a szóra a pe/mem '
                                     'javítás a helyes, a Strong szava); ' + d['indok']))
                continue
            i, c = res_dalet_hely(nyers[sz], d)
            szerk[sz].append((i, i + 1, c, [d], 'res_dalet'))
    for sz, l in oszt['heber_sorrend'].items():
        for d in l:
            poz = forras_javit.kifejezes_elofordulasok(nyers[sz], d['forras_alak'])
            k = int(d['elofordulas'])
            if k < 1 or k > len(poz):
                raise Hiba('heber_sorrend: nincs %d. előfordulás (%s/%s)' % (k, d['strong'], sz))
            szerk[sz].append((poz[k - 1], poz[k - 1] + len(d['forras_alak']), d['javitott_alak'], [d], 'heber_sorrend'))
    for sz, l in oszt['atiras'].items():
        for d in l:
            if d['elofordulas']:
                p = atiras_sorban(nyers[sz], d)
                szerk[sz].append((p, p + len(d['forras_alak']), d['javitott_alak'], [d], 'atiras'))
                continue
            # kézi sor (F123.GENKOR): a horgony-sor minden előfordulása (a megjelenítés részszöveg szerint cserélt)
            poz = [m.start() for m in re.finditer(re.escape(d['forras_alak']), nyers[sz])]
            if not poz:
                stat['atiras_magyar_sor'] += 1
                MAGYAR.append(d)
                continue
            for j, p in enumerate(poz):
                szerk[sz].append((p, p + len(d['forras_alak']), d['javitott_alak'], [d] if j == 0 else [], 'atiras'))
            stat['atiras_kezi_mas_sorban'] += sum(nyers[q].count(d['forras_alak']) for q in nyers if q != sz)
    for sz, l in oszt['zarojel'].items():
        for d in l:
            n = nyers[sz].count(d['forras_alak'])
            if n == 1:
                p = nyers[sz].index(d['forras_alak'])
                szerk[sz].append((p, p + len(d['forras_alak']), d['javitott_alak'], [d], 'zarojel'))
            elif n == 0:
                stat['zarojel_magyar_sor'] += 1     # a magyar fordítás alakja: nem az angol sor javítása
                MAGYAR.append(d)
            else:
                raise Hiba('zarojel: %d előfordulás (%s/%s)' % (n, d['strong'], sz))
    # a Strong-nézet javításai a NYERS nézeten, a sor szövegébe visszavágva
    szoveg, hatar = forras_javit.strong_nezet(sorok)
    nezet = []
    for d in oszt_lista(oszt, 'hivatkozas'):
        nezet.append(_nezet_csere(forras_javit.token_elofordulas(szoveg, d['forras_alak']), d, 'hivatkozas'))
    for d in oszt_lista(oszt, 'hivatkozas_kezi'):
        poz = [m.start() for m in re.finditer(HIVKEZI_RE % re.escape(d['forras_alak']), szoveg)]
        nezet.append(_nezet_csere(poz, d, 'hivatkozas_kezi'))
    for p, d in nezet:
        # a forrás és a javított alak közös előtagja és utótagja nem változik (a több tokenes alak a sor jelölőjére is
        # ránőhet: „2 2Chr 31:4.” → „2 2Chr 31:14.”, H6981)
        f, j = d['forras_alak'], d['javitott_alak']
        e0 = 0
        while e0 < min(len(f), len(j)) and f[e0] == j[e0]:
            e0 += 1
        u0 = 0
        while u0 < min(len(f), len(j)) - e0 and f[len(f) - 1 - u0] == j[len(j) - 1 - u0]:
            u0 += 1
        d = dict(d, forras_alak=f[e0:len(f) - u0], javitott_alak=j[e0:len(j) - u0], _eredeti=d)
        p += e0
        kj = re.match(r'^(\S+) (\d+:\d+)$', d['_eredeti']['javitott_alak']) if d['hiba'] == 'hivatkozas_kezi' else None
        if kj:
            # a javított alak könyvet is hordoz (a forrás könyvnév-hibája): az előtte álló angol könyvnév cserélődik; ha nincs
            # ilyen (a könyv öröklődik az előző hivatkozásból, H1004 13:2), csak a fejezet:vers
            ang = ANGOL_KONYV[kj.group(1)]
            mk = re.search(r'(?:[123] ?)?[A-Z][a-z]+\.? $', szoveg[:p - e0])
            cv = kj.group(2)
            if mk:
                p = mk.start()
                d = dict(d, forras_alak=szoveg[mk.start():mk.end()] + f,
                         javitott_alak=ang + ' ' + cv)
                stat['hivatkozas_kezi_konyv_csere'] += 1
            else:
                p = p - e0
                d = dict(d, forras_alak=f, javitott_alak=cv)
                stat['hivatkozas_kezi_konyv_orokolt'] += 1
        h = [(a, b, x) for a, b, x in hatar if a <= p < b or (not d['forras_alak'] and p == b)]
        if not h:
            raise Hiba('%s: a nézeten kívül (%s)' % (d['hiba'], d['strong']))
        a, b, x = h[0]
        eleje = a + (len(x['jel']) + 1 if x['jel'] else 0)
        if p < eleje or p + len(d['forras_alak']) > b:
            raise Hiba('%s: nem a sor szövegében (%s/%s)' % (d['hiba'], d['strong'], d['sorszam']))
        if x['sorszam'] != d['sorszam']:
            raise Hiba('%s: más sorba esik (%s: %s ≠ %s)' % (d['hiba'], d['strong'], x['sorszam'], d['sorszam']))
        szerk[x['sorszam']].append((p - eleje, p - eleje + len(d['forras_alak']), d['javitott_alak'], [d['_eredeti']], d['hiba']))
    # beírás soronként
    for sz, l in szerk.items():
        x = szerint[sz]
        ny = nyers[sz]
        helyes = sorted((s for s in l if s[0] >= 0), key=lambda s: (s[0], s[1]))
        pe = [s for s in helyes if s[4] in ('pe_mem', 'res_dalet')]
        tobbi = [s for s in helyes if s[4] not in ('pe_mem', 'res_dalet')]
        # a betűjavítás (pe/mem, rés/dálet) a héber sorrend-csere tartományán belül: a csere alakjába kerül
        for j, s in enumerate(tobbi):
            if s[4] != 'heber_sorrend':
                continue
            benne = [q for q in pe if s[0] <= q[0] < s[1]]
            if benne:
                most = list(ny[s[0]:s[1]])
                for q in benne:
                    most[q[0] - s[0]] = q[2]
                tobbi[j] = (s[0], s[1], sorrend_atvisz(ny[s[0]:s[1]], ''.join(most), s[2]), s[3], s[4])
                pe = [q for q in pe if q not in benne]
                stat['heber_sorrend_betu_atvive'] += 1
        # egymásba érő héber sorrend-cserék: a hosszabb marad (a megjelenítés `bdb_rovidites._sorrend_menet` szabálya)
        hs = sorted((s for s in tobbi if s[4] == 'heber_sorrend'), key=lambda s: -(s[1] - s[0]))
        tart = []
        for s in hs:
            if any(q[0] < s[1] and s[0] < q[1] for q in tart):
                stat['heber_sorrend_atfedes_elvetve'] += 1
                ELVETETT.extend(dict(d, allapot='elvetve', indok='ELVETVE (egy hosszabb, átfedő sorrend-javítás része; a '
                                     'megjelenítés sem alkalmazta); ' + d['indok']) for d in s[3])
                l.remove(s)
                continue
            tart.append(s)
        tobbi = [s for s in tobbi if s[4] != 'heber_sorrend'] + tart
        vegso = sorted(pe + tobbi, key=lambda s: (s[0], s[1]))
        for s1, s2 in zip(vegso, vegso[1:]):
            if s2[0] < s1[1]:
                raise Hiba('átfedő javítás: %s ↔ %s (%s/%s)' % (s1[4], s2[4], x['strong'], sz))
        t = ny
        for i, e, uj, _, _ in reversed(vegso):
            t = t[:i] + uj + t[e:]
        x['szoveg'] = t
        for s in l:
            if s[3]:
                x['_eredet'].add(s[4])
                stat[s[4]] += len(s[3])
                naplo.extend(s[3])
    # alak szerinti kiterjesztés: a megjelenítés (bdb_rovidites) a `javitva` alakpárt a Strong MINDEN előfordulására
    # alkalmazta, a tábla csak a felsorolt helyre; a lapon ma álló javítás ne essen vissza (pl. H0865 „גַּם תְּמוֺל גַּם הַיּוֺם”)
    # a sorrend-pár a pe/mem-javított alakkal is (a megjelenítés a párt a még mem-es alakon találta meg: H0127, H6310, H8415)
    st = sorok[0]['strong']
    parok = list(R.sorrend_javitasok().get(R._strong_kulcs(st), []))
    szocsere = {d['forras_alak']: d['javitott_alak'] for d in jav if d['hiba'] == 'pe_mem'}
    if szocsere:
        cs = lambda t: ' '.join(szocsere.get(w, szocsere.get(w.strip('׳'), w.strip('׳')).join(
            (w[:len(w) - len(w.lstrip('׳'))], w[len(w.rstrip('׳')):])) if w.strip('׳') in szocsere else w) for w in t.split(' '))
        parok += [(cs(a), cs(b)) for a, b in parok if cs(a) != a]
    sorrend = {R._strong_kulcs(st): parok}
    for x in sorok:
        for nev, fv in ALAK_SZERINT:
            uj = fv(x['szoveg'], x['strong']) if nev != 'heber_sorrend' else R._sorrend_csere(x['szoveg'], x['strong'], sorrend)
            if uj != x['szoveg']:
                x['szoveg'] = uj
                x['_eredet'].add(nev)
                stat[nev + '_alak_szerint'] += 1
                KITERJESZTETT.append({'strong': x['strong'], 'sorszam': x['sorszam'], 'bdb_id': x['bdb_id'], 'hiba': nev,
                                      'allapot': 'javitva_alak_szerint',
                                      'indok': 'a javított alakpár a Strong további előfordulásán (a megjelenítés szabálya, bdb_rovidites)',
                                      'proveniencia': 'scope=%s | forras=eszkozok/bdb_jelolt/beolvaszt.py | ts=2026-12-22' % x['strong']})
    for d in jav:
        if d['hiba'] in SZERKEZETI:
            szerint[d['sorszam']]['_eredet'].add(d['hiba'])
            stat[d['hiba']] += 1
            naplo.append(d)
        elif d['hiba'] in NEM_SZOVEG:
            stat[d['hiba'] + '_nem_szoveg'] += 1
            NEM_BEOLVASZTOTT.append(d)
    return sorok


def oszt_lista(oszt, hiba):
    return [d for l in oszt[hiba].values() for d in l]


def _nezet_csere(poz, d, nev):
    k = int(d['elofordulas'])
    if k < 1 or k > len(poz):
        raise Hiba('%s: nincs %d. előfordulás (%s %s)' % (nev, k, d['strong'], d['forras_alak']))
    return poz[k - 1], d


def sorrend_atvisz(nyers_kif, most_kif, javitott):
    """A nyers kifejezés szavainak (a pe/mem után) javított sorrendje: a javított alak szavait a nyers kifejezés szavaihoz
    rendeli, és a mostani (betűjavított) alakjukat teszi a helyükre."""
    # a rövidítő geres (׳) a sorrend-javításban a szomszéd szóhoz kerülhet: a megfeleltetés a geres nélküli szótörzsön
    ny = [w.strip('׳') for w in nyers_kif.split(' ')]
    mo = [w.strip('׳') for w in most_kif.split(' ')]
    if len(ny) != len(mo):
        raise Hiba('heber_sorrend: a pe/mem szóhatárt változtatott')
    par = dict(zip(ny, mo))
    ja = javitott.split(' ')
    jt = [w.strip('׳') for w in ja]
    if sorted(jt) != sorted(ny):
        raise Hiba('heber_sorrend: a javított alak nem a nyers szavak permutációja')
    if len(set(ny)) != len(ny):
        # ismétlődő szó: csak a tiszta megfordítás (a forrás vizuális sorrendje) rendelhető egyértelműen
        if jt != ny[::-1]:
            raise Hiba('heber_sorrend: ismétlődő szó, nem tiszta megfordítás')
        return ' '.join(w[:len(w) - len(w.lstrip('׳'))] + m + (w[len(w.rstrip('׳')):] if w.strip('׳') else '')
                        for w, m in zip(ja, mo[::-1]))
    ki = []
    for w in ja:
        t = w.strip('׳')
        e = w[:len(w) - len(w.lstrip('׳'))]
        v = w[len(w.rstrip('׳')):] if t else ''
        ki.append(e + par[t] + v if t else w)
    return ' '.join(ki)


def general(tabla=TABLA, jav_ut=JAV):
    fejsorok, fej, adat = tabla_olvas(tabla)
    if 'eredet' in fej:
        raise Hiba('a tábla már beolvasztott (van `eredet` oszlop)')
    jav = javitasok(jav_ut)
    stat, naplo = collections.Counter(), []
    tab = collections.OrderedDict()
    for r in adat:
        tab.setdefault(r['strong'], []).append(dict(r))
    hianyzo = set(jav) - set(tab)
    if hianyzo:
        raise Hiba('a javítás Strongja nincs a táblában: %s' % sorted(hianyzo)[:5])
    ki = []
    for st, sorok in tab.items():
        ki.extend(strong_beolvaszt(sorok, jav.get(st, []), stat, naplo) if st in jav else _nyers(sorok))
    return fejsorok, fej, ki, stat, naplo


def _nyers(sorok):
    for x in sorok:
        x['_eredet'] = set()
    return sorok


def eredet(x):
    return 'javitott:' + ','.join(sorted(x['_eredet'])) if x['_eredet'] else 'nyers'


def fajl_szoveg(fejsorok, fej, sorok):
    uj_fej = fej + ['eredet']
    forras = fejsorok[1].replace('# forras:', '# import-alap (a bont.py utolsó importja, 2026-11-11):') if len(fejsorok) > 1 else ''
    fej_ki = [FEJ_MEGJ] + ([forras + '; beolvasztva: naplok/BDB_BEOLVASZTAS_2026-12-22.tsv'] if forras else [])
    ki = ['\t'.join([x.get(c, '') for c in fej] + [eredet(x)]) for x in sorok]
    return '\n'.join(fej_ki + ['\t'.join(uj_fej)] + ki) + '\n'


NAPLO_FEJ = ['strong', 'sorszam', 'bdb_id', 'hiba', 'szo_sorszam', 'elofordulas', 'forras_alak', 'javitott_alak', 'allapot',
             'indok', 'proveniencia', 'tanu']


def naplo_szoveg(naplo):
    fej = ['# IMPORT-NAPLÓ (F241-BDB1, 2026-12-22): a adat/bdb_forras_javitas.tsv javitva/kezi soraiból a adat/bdb_szakaszok.tsv-be '
           'beolvasztott javítások, okkal (eszkozok/bdb_jelolt/beolvaszt.py). Fogyasztó nem olvassa; a javítás helye a tábla, '
           'a sor `eredet` mezője.']
    return '\n'.join(fej + ['\t'.join(NAPLO_FEJ)] + ['\t'.join(d.get(c, '') for c in NAPLO_FEJ) for d in naplo + KITERJESZTETT + ELVETETT]) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    try:
        fejsorok, fej, sorok, stat, naplo = general()
    except Hiba as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 2
    print('beolvasztva: %d javítás; %s' % (len(naplo), dict(sorted(stat.items()))))
    print('javított sor: %d / %d' % (sum(1 for x in sorok if x['_eredet']), len(sorok)))
    if a.ir:
        with open(TABLA, 'w', encoding='utf-8', newline='\n') as f:
            f.write(fajl_szoveg(fejsorok, fej, sorok))
        with open(NAPLO, 'w', encoding='utf-8', newline='\n') as f:
            f.write(naplo_szoveg(naplo))
        print('írva: %s, %s' % (TABLA, NAPLO))
    return 0


if __name__ == '__main__':
    sys.exit(main())
