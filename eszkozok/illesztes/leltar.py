#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Illesztési leltár és lap nélküli próba minden szóra (F241, KI22.13).

Illesztőnek azt a függvényt nevezzük, amely egy szótári (vagy bibliai) szövegben egy alakot, hivatkozást vagy jelölőt
keres, és ha nem találja, a veszteség nem látszik a lapon (`nema`) vagy a futás megáll (`hangos`). A leltár a lapgen és
az olvasó saját függvényeit hívja a teljes adaton, lapgenerálás nélkül, és függvényenként a várt és a tényleges
darabszámot írja ki. A sorszám a futás idején a kódból olvasott `def` sor.

    python eszkozok/illesztes/leltar.py                      # naplok/ILLESZTES_meres/{leltar,proba}.tsv
    python eszkozok/illesztes/leltar.py --osszevet ALAP UJ   # a példahely-hozzárendelés két adatállapot között

Az `--osszevet` a lánc utánpróbája: `ALAP` és `UJ` git-ref vagy `munkafa`; a `adat/bdb_szakaszok.tsv` onnan jön, a többi
bemenet a munkafából. Kimenet: a hivatkozás elveszti / kapja a szócikkét, és a nullára eső szakaszok.
"""
import argparse
import collections
import datetime
import inspect
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for _ut in ('eszkozok', 'eszkozok/bdb_jelolt', 'eszkozok/olvaso_szerver', 'eszkozok/thayer_jelolt'):
    sys.path.insert(0, os.path.join(GYOKER, _ut))

KI_MAPPA = os.path.join(GYOKER, 'naplok', 'ILLESZTES_meres')


def tsv(rel=None, ref=None, szoveg=None):
    """Egy TSV sorai dict-ként (`split`, a `#` kommentsorok nélkül). `ref`: git-ref (`None`/`munkafa`: a fájl)."""
    if szoveg is None:
        if ref and ref != 'munkafa':
            szoveg = subprocess.run(['git', '-C', GYOKER, 'show', '%s:%s' % (ref, rel)], capture_output=True,
                                    check=True).stdout.decode('utf-8')
        else:
            with open(os.path.join(GYOKER, rel), encoding='utf-8', newline='') as f:
                szoveg = f.read()
    sorok = [s.rstrip('\r') for s in szoveg.split('\n') if s.strip() and not s.startswith('#')]
    fej = sorok[0].split('\t')
    return [dict(zip(fej, s.split('\t'))) for s in sorok[1:]]


def csoportosit(sorok, kulcs='strong'):
    ki = collections.defaultdict(list)
    for r in sorok:
        ki[r[kulcs]].append(r)
    return ki


def angol_bdb(ref=None):
    return {r['Strong_padded']: r['Teljes_szocikk'] for r in tsv('konkordancia/BDB_teljes_unabridged.tsv', ref)}


def gerinc_pelda(bdb_sz, bdb_en, vj_sorok, mind=True):
    """A lapgen példahely-útja (`Gerinc.pelda_szocikk` + `pelda_kulcs`) minden példahelysorra, a lapgen saját
    függvényeivel. `mind=False`: a `b19_bdb_vers_jelentes` szűrése (a lapgen ezt kapja: nem kiszűrt, van Károli-vers);
    `mind=True`: minden sor. -> {(strong, sorszam): szakaszkulcs vagy None}"""
    from lapgen.bemenet import gerinc as G
    vj = {}
    for r in vj_sorok:
        if mind or (r['szurt'] != '1' and r['karoli_vers']):
            vj.setdefault((r['strong'], r['karoli_vers'] or r['mt_vers']), []).append(r)
    g = object.__new__(G.Gerinc)
    g._bdb_sz, g._bdb_en, g._bdb_vj = bdb_sz, bdb_en, vj
    g._kezdet, g._vj_strong, g._poz_ok = {}, None, {}
    ki = {}
    for (st, _v), sorok in vj.items():
        for r in sorok:
            bdb_id, _ok = g.pelda_szocikk(st, r)
            ki[(st, r['sorszam'])] = None if bdb_id is None else g.pelda_kulcs(st, bdb_id, r)
    return ki


def osszevet_hozzarendeles(alap, uj):
    """(elveszett hivatkozás, kapott hivatkozás, {(strong, szakaszkulcs): (alapszám, 0)} a nullára eső szakaszok)."""
    elveszett = sum(1 for k, v in alap.items() if v and not uj.get(k))
    kapott = sum(1 for k, v in alap.items() if not v and uj.get(k))
    a = collections.Counter((k[0], v) for k, v in alap.items() if v)
    u = collections.Counter((k[0], v) for k, v in uj.items() if v)
    nullara = {k: (n, 0) for k, n in a.items() if not u.get(k)}
    return elveszett, kapott, nullara


class _SzamlaloStr(str):
    """Vers-szöveg, amely a sikertelen `find` hívásokat számolja (a `szovegbe_igazit` néma ága)."""
    hiany = 0

    def find(self, *a):
        r = str.find(self, *a)
        if r < 0:
            self.hiany += 1
        return r


def _hely(fv):
    fv = inspect.unwrap(fv)
    fajl = os.path.relpath(inspect.getsourcefile(fv), GYOKER).replace('\\', '/')
    return fajl, inspect.getsourcelines(fv)[1]


def proba():
    """-> [(függvény, fájl, sor, viselkedés, egység, várt, tényleges, megjegyzés)]"""
    from lapgen.bemenet import gerinc as G, kartya as K, szotar_javitas as SJ
    import lexikon_general as LG
    import hu_illeszt as HI
    import bdb_vers_jelentes as BV
    import lekerdezesek as LK
    import thayer_bemenet as TB

    bdb_sz_sorok = tsv('adat/bdb_szakaszok.tsv')
    bdb_sz = csoportosit(bdb_sz_sorok)
    bdb_en = angol_bdb()
    vj_sorok = tsv('adat/bdb_vers_jelentes.tsv')
    hu_sorok = tsv('adat/bdb_szakasz_hu.tsv')
    ford = tsv('adat/forditasok.tsv')
    ki = []

    def add(nev, fv, visel, egyseg, vart, tenyleges, megj=''):
        fajl, sor = _hely(fv)
        ki.append((nev, fajl, sor, visel, egyseg, vart, tenyleges, megj))

    # 1-2. a szakaszkezdet keresése a nyers angol szócikkben
    g = object.__new__(G.Gerinc)
    g._bdb_sz, g._bdb_en, g._kezdet = bdb_sz, bdb_en, {}
    rovid = sum(1 for s in bdb_sz_sorok if len(G.lapit(s.get('szoveg') or '')[:G._KEZDET_HOSSZ]) < G._KEZDET_MIN)
    talalt = sum(1 for st in bdb_sz for _b, i in g._sor_kezdetek(st) if i is not None)
    add('Gerinc._sor_kezdetek', G.Gerinc._sor_kezdetek, 'nema', 'szakasz', len(bdb_sz_sorok), talalt,
        '15 karakternél rövidebb, nem keresett: %d; keresett, de nem talált: %d'
        % (rovid, len(bdb_sz_sorok) - rovid - talalt))
    adat = {'bdb_sz': bdb_sz, 'bdb_en': bdb_en}
    talalt2 = sum(1 for st in bdb_sz for _b, i in LG._bdb_sor_kezdetek(adat, st) if i is not None)
    add('_bdb_sor_kezdetek', LG._bdb_sor_kezdetek, 'nema', 'szakasz', len(bdb_sz_sorok), talalt2,
        'a Gerinc változatának párja (régi generátor)')

    # 3. a példahely szócikke
    for mind, nev in ((True, 'minden példahelysor'), (False, 'a lapgen bemenete, b19-szűréssel')):
        h = gerinc_pelda(bdb_sz, bdb_en, vj_sorok, mind)
        add('Gerinc.pelda_szocikk', G.Gerinc.pelda_szocikk, 'nema', 'hivatkozás', len(h),
            sum(1 for v in h.values() if v), nev)

    # 4. a B78 javítótábla: minden sor pontosan egyszer illeszkedjen
    bdb_hu = {(r['strong'], r['sorszam']): r['szoveg_hu'] for r in hu_sorok}
    th_hu = {}
    for r in ford:
        if r['szotar'] == 'Thayer' and r['mezo'] == 'forditas_hu':
            th_hu[(r['strong'], r['jelentes_szam'])] = r['forditas_hu']
    b78 = tsv('adat/szotar_hu_javitas.tsv')
    for szotar in ('BDB', 'Thayer'):
        sorok = [r for r in b78 if r['szotar'] == szotar]
        jo = 0
        allapot = {}
        for r in sorok:      # a lapgen egy kulcson a sorokat a tábla rendjében, egymásra alkalmazza
            k = (r['strong'], r['kulcs'])
            if k not in allapot:
                if szotar == 'BDB':
                    allapot[k] = bdb_hu.get(k)
                else:
                    allapot[k] = th_hu.get(k) or th_hu.get((r['strong'][0] + str(int(r['strong'][1:])), r['kulcs']))
            try:
                allapot[k] = SJ.SzotarHuJavitas(
                    {(szotar, k[0], k[1]): [(r['hibas_alak'], r['javitott_alak'], 'p')]}).javit(szotar, k[0], k[1],
                                                                                               allapot[k])
                jo += 1
            except Exception:
                pass
        add('SzotarHuJavitas.javit', SJ.SzotarHuJavitas.javit, 'hangos', 'javítósor (%s)' % szotar, len(sorok), jo,
            'a javítósor a nyers magyar szövegben pontosan egyszer áll')

    # 5. az olvasó Thayer-beszúrásai (angol), 6. a lapgen Thayer-szakasz-beszúrása
    th_en = {r['Strong_padded']: r['Teljes_szocikk'] for r in tsv('konkordancia/Thayer_teljes.tsv')}
    jav = tsv('adat/thayer_forras_javitas.tsv')
    jav = [r for r in jav if r['allapot'] == 'javitva']
    jo = 0
    for st, sorok in csoportosit(jav).items():
        sz = th_en.get(st, '')
        for r in sorted(sorok, key=lambda r: (int(r['sorszam']), -int(r['sor_poz']))):
            try:
                sz = LK.thayer_javitas(sz, [(r['elotte'], r['javitott_alak'])])
                jo += 1
            except ValueError:
                pass
    add('lekerdezesek.thayer_javitas', LK.thayer_javitas, 'hangos', 'beszúrás', len(jav), jo, 'olvasó, angol Thayer')
    th_sz = tsv('adat/thayer_szakaszok.tsv')
    jav_t = TB.javitas_olvas(os.path.join(GYOKER, 'adat', 'thayer_forras_javitas.tsv'))
    vart = [r for r in th_sz if r['illesztes'] == 'javitassal' and (r['strong'], r['sorszam']) in jav_t]
    jo = 0
    for r in vart:
        try:
            jo += TB.javitott_szoveg(r, jav_t) != r['szoveg']
        except ValueError:
            pass
    add('thayer_bemenet.javitott_szoveg', TB.javitott_szoveg, 'hangos', 'szakasz', len(jav_t), jo,
        'lapgen (B20); a várt a javítótábla `javitva` sorainak száma')

    # 7. a magyar BDB-szöveg szakaszra bontása
    hi_sorok, stat, sor_stat, nincs, n = HI.general('próba')
    jelolos = sum(v for k, v in sor_stat.items() if k in ('illeszkedik', 'horgonnyal', 'elakad'))
    add('hu_illeszt.strong_illeszt', HI.strong_illeszt, 'nema', 'jelölős sor', jelolos, sor_stat.get('illeszkedik', 0),
        'horgonnyal: %d; elakadt: %d; Strong a szakasztáblán kívül: %d' % (sor_stat.get('horgonnyal', 0),
                                                                          sor_stat.get('elakad', 0), len(nincs)))
    fej = [r for r in hi_sorok if r[5] == 'fej' and r[7] == 'jelolo_nelkul' and r[1] not in ('1', '2')]
    add('hu_illeszt.szocikkfej_horgony', HI.szocikkfej_horgony, 'nema', 'szócikkfej-sor', len(fej),
        sum(1 for r in fej if r[8]), 'a második és további szócikk feje a magyar szövegben')

    # 8. a vers -> jelentés tábla pozíciói
    stat_k = collections.Counter()
    eredeti = BV.TablaPont.keres

    def keres(self, h):
        r = eredeti(self, h)
        stat_k['vart'] += 1
        stat_k['talalt'] += bool(r[1])
        return r
    BV.TablaPont.keres = keres
    try:
        BV.general('próba')
    finally:
        BV.TablaPont.keres = eredeti
    add('TablaPont.keres', eredeti, 'nema', 'hivatkozás', stat_k['vart'], stat_k['talalt'],
        'a nem talált a `jp_illesztes` kétes jelzést kapja')
    kezi = BV.kezi_hivatkozas_javitasok()
    add('hivatkozas_javit', BV.hivatkozas_javit, 'hangos', 'kézi javítás', sum(len(v) for v in kezi.values()),
        sum(len(v) for v in kezi.values()), 'a futás megállt volna, ha nem illeszthető')

    # 9. a lapon a célvers kiemelése a magyar szakaszszövegben
    hu_st = collections.defaultdict(list)
    for r in hu_sorok:
        hu_st[r['strong']].append(r['szoveg_hu'])
    celok = {(r['strong'], r['mt_vers']) for r in vj_sorok if r['szurt'] != '1' and r['mt_vers'] and r['strong'] in hu_st}
    talaltak = {}
    for st in {k[0] for k in celok}:
        talaltak[st] = {'%s %s:%s' % (kv, fj, v) for _a, _b, kv, fj, v in K.hivatkozasok(' '.join(hu_st[st])) if kv}
    add('kartya.kiemel', K.kiemel, 'nema', '(Strong, MT-vers) pár', len(celok),
        sum(1 for st, v in celok if v in talaltak[st]), 'csak a magyar szöveggel bíró Strongok')

    # 10. a kártya-glossza a gondolatjel után
    jel = gj = 0
    for r in hu_sorok:
        for m in K._GJ_KEZDET.finditer(r['szoveg_hu']):
            jel += 1
            gj += bool(K._gj_jelolt(r['szoveg_hu'], m))
    add('kartya._gj_jelolt', K._gj_jelolt, 'nema', 'gondolatjeles kezdet', jel, gj,
        'az üres jelölt részben szándékos (utalás, használati leírás); nem minden hiány hiba')

    # 11. a Károli-szavak írásjele
    versek = {r['Igehely']: r['Károli-szöveg (teljes vers)'] for r in tsv('konkordancia/Karoli_1908.tsv')}
    szavak = collections.defaultdict(list)
    import glob
    for f in sorted(glob.glob(os.path.join(GYOKER, 'adat', 'karoli_strong', 'szavak_*.tsv'))):
        for r in tsv(os.path.relpath(f, GYOKER)):
            if r['oldal'] == 'hu':
                szavak[r['vers']].append((int(r['sorszam']), r['szo']))
    ossz = hiany = vers_nelkul = 0
    for v, tl in szavak.items():
        if v not in versek:
            vers_nelkul += len(tl)
            continue
        s = _SzamlaloStr(versek[v])
        LK.szovegbe_igazit(s, [a for _, a in sorted(tl)])
        ossz += len(tl)
        hiany += s.hiany
    add('lekerdezesek.szovegbe_igazit', LK.szovegbe_igazit, 'nema', 'Károli-szó', ossz, ossz - hiany,
        'vers nélküli szó (a versszöveg nincs a Károli_1908-ban): %d' % vers_nelkul)
    return ki


def kiir(sorok):
    os.makedirs(KI_MAPPA, exist_ok=True)
    ma = datetime.date.today().isoformat()
    prov = 'scope=eszkozok/illesztes | forras=leltar.py | ts=%s' % ma
    with open(os.path.join(KI_MAPPA, 'leltar.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# GENERÁLT: eszkozok/illesztes/leltar.py\n')
        f.write('fuggveny\tfajl\tsor\tviselkedes\tproveniencia\n')
        latott = set()
        for s in sorok:
            if s[0] not in latott:
                latott.add(s[0])
                f.write('\t'.join(map(str, s[:4] + (prov,))) + '\n')
    with open(os.path.join(KI_MAPPA, 'proba.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# GENERÁLT: eszkozok/illesztes/leltar.py\n')
        f.write('fuggveny\tegyseg\tvart\ttenyleges\thiany\tmegjegyzes\tproveniencia\n')
        for s in sorok:
            f.write('\t'.join(map(str, (s[0], s[4], s[5], s[6], s[5] - s[6], s[7], prov))) + '\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--osszevet', nargs=2, metavar=('ALAP', 'UJ'))
    a = ap.parse_args()
    if a.osszevet:
        vj = tsv('adat/bdb_vers_jelentes.tsv')
        en = angol_bdb()
        h = [gerinc_pelda(csoportosit(tsv('adat/bdb_szakaszok.tsv', r)), en, vj) for r in a.osszevet]
        elveszett, kapott, nullara = osszevet_hozzarendeles(*h)
        print('elveszett hivatkozás: %d; kapott: %d; nullára eső szakasz: %d' % (elveszett, kapott, len(nullara)))
        for (st, k), (n, _) in sorted(nullara.items(), key=lambda x: -x[1][0])[:20]:
            print('  %s %s %s: %d -> 0' % (st, k[0], k[1], n))
        return 1 if elveszett else 0
    sorok = proba()
    kiir(sorok)
    for s in sorok:
        print('%-32s %-24s várt %7d  tényleges %7d  hiány %6d  [%s]' % (s[0], s[4], s[5], s[6], s[5] - s[6], s[3]))
    return 0


if __name__ == '__main__':
    sys.exit(main())
