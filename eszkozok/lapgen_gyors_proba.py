#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lapgen_gyors_proba.py -- F266 (a #241 Z17-Z18 lépése; DT1064 (2): „gyors próba elsőként”).

Egy parancs, amely a három próbalapot (TEREMT-001, HAMART-001, ISTENTISZT-001) EGY folyamatban generálja, és csak a
kész szövegen futtatja a hibafajta-kapukat (`lapgen.hibafajta`). Cél: kb. 1,5-2 perc a teljes lapgen-tesztsor
(perceken át tartó) futása helyett. A generálás után a megírt fájlokat visszaolvassa (`lapgen.nyom.olvas`), így a
nyomfájl oda-vissza próbája is megvan; a kapuk a nyommal mérnek.

NEHÉZ FUTÁS (kb. 3 GB), a gép sorában futtatandó (CLAUDE.md Munkamód 7.; MUNKAMENET „Menet-ellenőrzés” 5.): a
a szabály csak a lapgen-tesztsort teszi kizárólagossá, de ez a próba is `--kizarolagos`-szal fut, mert a tesztsor csúcsa
(14,7 GB, CSAPDAK „Két gép”) mellett a három lap generálása a gépet swapba vinné (F266, technikai döntés); a
`--csak-kapu` nem generál, az könnyű, sor nélkül is megy:

    python eszkozok/gepsor.py futtat --kizarolagos --leiras "gyors próba" -- \\
        .venv/bin/python eszkozok/lapgen_gyors_proba.py [kapcsolók]

Kapcsolók:
    --kimenet DIR   a kimeneti könyvtár (alap: ~/.pardes/gyors_proba); a repón belüli könyvtár hiba
    --id ID ...     a lapok (alap: a három próbalap)
    --csak-kapu     nem generál: a meglévő lapot és nyomfájlt olvassa; ha egy laphoz nincs nyomfájl, a `sorok_md`-vel
                    (fajta-térkép nélkül) mér, és ezt kiírja
    --osszevet DIR  a lapok `.md` fájljait és az olvasási naplót bájtra összeveti a `DIR/lexikon/` alattiakkal
                    (AZONOS / ELTÉR fájlonként; eltérésnél a sorok száma és az első eltérő sor)
    --tsv FILE      minden találat: lap nezet fajta sor oszlop kulcs reszlet
    --peldak N      fajtánként és lapon az első N találat kiírása (alap 5)

Kilépési kód: 1, ha a BUKIK lapok bármelyikén van találat, az --osszevet eltérést talált, vagy a generálás bukott;
más lap találata csak JELZÉS; 2 hívási hiba; különben 0.
"""
import argparse
import io
import os
import re
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LAPOK = ('TEREMT-001', 'HAMART-001', 'ISTENTISZT-001')
BUKIK = LAPOK   # ezeken a lapokon a találat bukás; más lapon csak jelzés
NEZETEK = ('TUDOMANYOS', 'KIZARASOK')
ALAP_KIMENET = os.path.join('~', '.pardes', 'gyors_proba')
SABLONTABLA = os.path.join(ROOT, 'adat', 'lapgen_sablonok.tsv')


def sablonok_be(ut=SABLONTABLA):
    """{sablonkulcs: sablonmondat} a sablontáblából (a `#` megjegyzéssor és a fejléc kihagyva)."""
    ki = {}
    with open(ut, encoding='utf-8', newline='') as f:
        for sor in f.read().split('\n'):
            if not sor or sor.startswith('#'):
                continue
            cellak = sor.split('\t')
            if cellak[0] == 'kulcs' or len(cellak) < 2:
                continue
            ki[cellak[0]] = cellak[1]
    return ki


def lap_ut(kimenet, azonosito, nezet):
    return os.path.join(kimenet, 'lexikon', '%s_%s.md' % (azonosito, nezet))


def nyom_ut(kimenet, azonosito):
    return os.path.join(kimenet, 'lexikon', '%s_nyom.tsv' % azonosito)


def naplo_ut(kimenet, azonosito):
    return os.path.join(kimenet, 'lexikon', '%s_olvasasi_naplo.tsv' % azonosito)


def repon_belul(konyvtar):
    gy = os.path.normcase(os.path.realpath(ROOT))
    k = os.path.normcase(os.path.realpath(konyvtar))
    return k == gy or k.startswith(gy.rstrip(os.sep) + os.sep)


def general(azonosito, kimenet):
    """A lap generálása a `fo.futtat`-tal; (kilépési kód, idő mp, a futás kimenete)."""
    from lapgen import fo
    puffer = io.StringIO()
    t0 = time.perf_counter()
    try:
        kod = fo.futtat(ROOT, azonosito, kimenet, ki=puffer)
    except Exception as hiba:   # a lap_keszit kapui (KapuHiba stb.) nem BemenetHiba: a menet a többi lappal folytatódik
        print('  BUKÁS (%s): %s: %s' % (azonosito, type(hiba).__name__, hiba), file=puffer)
        kod = 1
    return kod, time.perf_counter() - t0, puffer.getvalue()


def beolvas(azonosito, kimenet):
    """({nézet: kész sorok}, nyom van-e): a nyomfájlból; nyom nélkül a `sorok_md`-vel."""
    from lapgen import hibafajta, nyom
    utak = {n: lap_ut(kimenet, azonosito, n) for n in NEZETEK if os.path.exists(lap_ut(kimenet, azonosito, n))}
    if os.path.exists(nyom_ut(kimenet, azonosito)):
        lapok, _hivasok = nyom.olvas(nyom_ut(kimenet, azonosito), utak)
        return lapok, True
    lapok = {}
    for nezet, ut in utak.items():
        with open(ut, encoding='utf-8', newline='') as f:
            lapok[nezet] = hibafajta.sorok_md(f.read())
    return lapok, False


def konyvek_be(gyoker=ROOT):
    """A magyar könyvrövidítések (a normalizáló tábla 2. oszlopa) a bemeneti rétegből (`b63_konyvek`); a hibafajta-kapu
    ezt kapja, mert maga nem olvas fájlt."""
    from lapgen import bemenet
    return bemenet.b63_konyvek(bemenet.Bemenet(gyoker)).osszes()


def csoportok_be(motivum, gyoker=ROOT):
    """A motívum csoportjai a bemeneti rétegből (F269, HF02): minden csoportos döntésnapló-sor igazolt taglistája, az
    igehely-kódok halmazaként. A tagok szabálya a vizsgálat modelljéé (`szamitas.vizsgalat._tagok`): a külön sorként álló
    versek nélkül, és csak ha a darabszám a sor összesítő és csoport versszámával egyezik; az igazolatlan csoport kimarad
    (a kapu a mondatát nem tudja ellenőrizni, ezért „nincs ilyen csoport” jelzést ad). A kapu fájlt nem olvas; ez a hívó."""
    from lapgen import bemenet
    from lapgen.bemenet import dontes as dontes_be
    from lapgen.szoveg import MotivumId
    b = bemenet.Bemenet(gyoker)
    azonosito = motivum if isinstance(motivum, MotivumId) else MotivumId(motivum)
    jeloltek = dontes_be.b04_jeloltek(b, azonosito)
    lista = dontes_be.b06_csoportlista(b, azonosito)
    kulon = frozenset(j.igehely.kod for j in jeloltek if j.kulon_sor and j.osszesito_versszam is None)
    ki = []
    for j in jeloltek:
        if j.csoport_versszam is None or lista is None or j.lista_blokk is None:
            continue
        tagok = [t for t in lista.tagok(j.lista_oszlop, j.lista_blokk, j.lista_halo) if t not in kulon]
        if len(tagok) == j.osszesito_versszam == j.csoport_versszam:
            ki.append(frozenset(tagok))
    return ki


def szo_be(gyoker=ROOT):
    """(`szo_all`, `versek`) a bemeneti rétegből (F270): `szo_all(strong_kod, vers_kod)` igaz, ha a szó áll a versben
    (héberül a TAHOT tokenje, görögül a TAGNT sora; a lap alakú Siralmak-kód a B80 táblán át adat-alakra fordul);
    `versek(igehely_kod)` a tartomány Károli-versei (a lap alakjában). A kapu fájlt nem olvas; ez a hívó."""
    from lapgen import bemenet
    from lapgen.bemenet import szavak as szavak_be
    from lapgen.szoveg import Igehely
    b = bemenet.Bemenet(gyoker)
    tahot, tagnt = szavak_be.b08_tahot(b), szavak_be.b09_tagnt(b)
    konyvek, karoli = bemenet.b63_konyvek(b), bemenet.b07_karoli(b)

    def szo_all(strong, vers):
        kod = konyvek.adat_kod(vers)
        if strong.startswith('H'):
            return tahot.token_szam(kod, strong) > 0
        return any(sor[0] == strong for sor in tagnt.sorok(kod))

    def versek(igehely):
        return tuple(konyvek.lap_igehely(v).kod for v in karoli.versek(Igehely(igehely)))

    return szo_all, versek


def homograf_be(gyoker=ROOT):
    """A tulajdonnévi homográf görög Strong-számok halmaza (`{'G4195', …}`; F270, HF35–HF37): azok a G-számok, amelyek
    B35-lemmája kisbetűs köznév, szótári alakjuk viszont tulajdonnév. A szabály a generátoré (`szamitas.lxx.
    lemma_tulajdonnevi`, egy szabály, egy hely); a kapu fájlt nem olvas, ez a hívó."""
    from types import SimpleNamespace
    from lapgen import bemenet
    from lapgen.bemenet import szavak as szavak_be
    from lapgen.bemenet import szotari as szotari_be
    from lapgen.szamitas import lxx
    from lapgen.szoveg import Strong
    b = bemenet.Bemenet(gyoker)
    f = SimpleNamespace(kiejtes=szavak_be.kiejtes(b))
    return frozenset(kod for kod, lemma in szotari_be.lxx_lemmak(b).items()
                     if kod.startswith('G') and lxx.lemma_tulajdonnevi(f, Strong(kod), SimpleNamespace(ertek=lemma)))


def motivum_versek_be(motivum, gyoker=ROOT):
    """A motívum minden versének igehely-kódja a lap alakjában (F270, HF30): a motívum előfordulás-sorainak (B03) Károli-
    versei, ahogy a generátor a motívum verseit veszi (`szamitas.szocikkek._Forrasok.versek`); a kapu fájlt nem olvas."""
    from lapgen import bemenet
    from lapgen.szoveg import MotivumId
    b = bemenet.Bemenet(gyoker)
    azonosito = motivum if isinstance(motivum, MotivumId) else MotivumId(motivum)
    karoli, konyvek = bemenet.b07_karoli(b), bemenet.b63_konyvek(b)
    return frozenset(konyvek.lap_igehely(v).kod for s in bemenet.b03_elofordulasok(b, azonosito)
                     for v in karoli.versek(s.igehely))


def karoli_talalat_be(gyoker=ROOT):
    """`karoli_talalat(kulcsszó | kulcsszavak tuple-je) -> int` (F270, K8): a teljes Károliban kereső olvasó találata (a
    `bemenet.karoli_kereso` indexéből; tuple esetén a szavak együtt keresve: a találatok metszete)."""
    from lapgen import bemenet
    from lapgen.bemenet import karoli_kereso as kereso_be
    kereso = kereso_be.karoli_kereso(bemenet.Bemenet(gyoker))

    def karoli_talalat(kulcsszavak):
        szavak = (kulcsszavak,) if isinstance(kulcsszavak, str) else tuple(kulcsszavak)
        return len(set.intersection(*(kereso.versek(k) for k in szavak)))

    return karoli_talalat


def irott_alak_be(gyoker=ROOT):
    """`irott_alak(strong, nyelv) -> bool` (F270, HF41): a BDB-gyorsítótárban (B24) van-e írott alak a (Strong, nyelv)
    párra (`bemenet.nyelvi_hatter.b24_irott_alakok`)."""
    from lapgen import bemenet
    from lapgen.bemenet import nyelvi_hatter
    irott = nyelvi_hatter.b24_irott_alakok(bemenet.Bemenet(gyoker))
    return lambda strong, nyelv: bool(irott.get((strong, nyelv)))


def strong_szohoz_be(gyoker=ROOT):
    """`strong_szohoz(szó szövege) -> héber Strong-kód | None` (F270, HF41): a „↳ szótő” sor szava (`חָמַס (chámasz)`) a
    szótári lemmából (B10); csak ha egyetlen alap-Strong-szám tartozik hozzá (a `H6087a`/`H6087b` változat egy: `H6087`)."""
    import unicodedata
    from lapgen import bemenet
    from lapgen.bemenet import szavak as szavak_be
    pontos, _alap, _rovid = szavak_be.b10_lemmak(bemenet.Bemenet(gyoker))
    forditott = {}
    for kod, (lemma, _atiras) in pontos.items():
        if kod.startswith('H'):
            forditott.setdefault(unicodedata.normalize('NFC', lemma.split(',')[0].strip()), set()).add(kod.rstrip('abcdefgh'))

    def strong_szohoz(szo):
        kodok = forditott.get(unicodedata.normalize('NFC', szo.split(' (')[0].strip()), ())
        return next(iter(kodok)) if len(kodok) == 1 else None

    return strong_szohoz


def kapu(lapok, sablonok, konyvek=None, csoportok=None, szo=None, hivo=None):
    """{nézet: [Talalat]} a kész sorokon; `konyvek` híján a bemeneti rétegből. A `csoportok` a laphoz (motívumonként)
    tartozó csoportok (`csoportok_be`); nélkülük a `CSOPORT_ELSO` kapu nem talál. A `szo` a (`szo_all`, `versek`) pár
    (`szo_be`); nélküle a 12–15. fajta nem talál. A `hivo` a 16–22. fajta hívó-adata: szótár a `homograf`,
    `motivum_versek`, `karoli_talalat`, `irott_alak`, `strong_szohoz` kulccsal (`homograf_be` stb.); nélküle a hívó-adatot igénylők nem
    találnak."""
    from lapgen import hibafajta
    konyvek = konyvek_be() if konyvek is None else konyvek
    szo_all, versek = szo if szo is not None else (None, None)
    hivo = hivo or {}
    return {nezet: hibafajta.talalatok(sorok, sablonok, konyvek, csoportok, szo_all, versek, **hivo)
            for nezet, sorok in lapok.items()}


def osszevet_fajl(a, b):
    """(állapot, részlet): bájtra összevetés. Állapot: AZONOS / ELTÉR."""
    if not os.path.exists(a):
        return 'ELTÉR', 'a vizsgált fájl hiányzik: %s' % a
    if not os.path.exists(b):
        return 'ELTÉR', 'az összevetési fájl hiányzik: %s' % b
    with open(a, 'rb') as f:
        x = f.read()
    with open(b, 'rb') as f:
        y = f.read()
    if x == y:
        return 'AZONOS', ''
    xs, ys = x.split(b'\n'), y.split(b'\n')
    elso = next((i + 1 for i, (p, q) in enumerate(zip(xs, ys)) if p != q), min(len(xs), len(ys)) + 1)
    return 'ELTÉR', 'sorok: %d vs %d, első eltérő sor: %d%s' % (len(xs), len(ys), elso, _magyarazat(a, xs, ys))


_TS_RX = re.compile(rb'b:[0-9a-f]{12}')


def _magyarazat(ut, xs, ys):
    """Az eltérés oka, ha felismerhető: a bemenetek hash-éből képzett `ts=b:...` jel vagy a naplóban egy olvasott bemenet
    hash-e változott (a két oldal bemenete nem azonos: pl. az alapvonal óta módosult fájl). Nem kapu: csak szöveg."""
    if ut.endswith('.md'):
        if [_TS_RX.sub(b'b:X', s) for s in xs] == [_TS_RX.sub(b'b:X', s) for s in ys]:
            return ' (a ts=b:... hash-jegyektől eltekintve azonos: más bemeneti hash)'
    elif ut.endswith('_olvasasi_naplo.tsv') and len(xs) == len(ys):
        kulonbseg = [p.split(b'\t')[1].decode('utf-8', 'replace') for p, q in zip(xs, ys)
                     if p != q and p.split(b'\t')[:2] == q.split(b'\t')[:2]]
        if kulonbseg and all(p == q or p.split(b'\t')[:2] == q.split(b'\t')[:2] for p, q in zip(xs, ys)):
            return ' (csak a hash tér el, a fájlokon: %s)' % ', '.join(kulonbseg[:5])
    return ''


def osszevet(azonosito, kimenet, alap):
    """[(fájlnév, állapot, részlet)] a lap két nézetére és az olvasási naplóra."""
    ki = []
    parok = [(lap_ut(kimenet, azonosito, n), lap_ut(alap, azonosito, n)) for n in NEZETEK]
    parok.append((naplo_ut(kimenet, azonosito), naplo_ut(alap, azonosito)))
    for a, b in parok:
        allapot, reszlet = osszevet_fajl(a, b)
        ki.append((os.path.basename(a), allapot, reszlet))
    return ki


def fajta_tabla(talalatok_nezetenkent):
    """A fajtánkénti darabszám táblázata: sorok a fajták, oszlopok a nézetek és az összeg."""
    from lapgen import hibafajta
    szamok = {n: hibafajta.fajtankent(t) for n, t in talalatok_nezetenkent.items()}
    nezetek = list(talalatok_nezetenkent)
    sorok = ['    %-18s %s %8s' % ('fajta', ' '.join('%11s' % n for n in nezetek), 'összes')]
    for fajta, _leiras in hibafajta.FAJTAK:
        db = [szamok[n][fajta] for n in nezetek]
        sorok.append('    %-18s %s %8d' % (fajta, ' '.join('%11d' % d for d in db), sum(db)))
    return sorok


def main(argv=None):
    ap = argparse.ArgumentParser(description='A három próbalap gyors próbája: generálás egy folyamatban + hibafajta-kapuk.')
    ap.add_argument('--kimenet', default=ALAP_KIMENET)
    ap.add_argument('--id', nargs='+', default=list(LAPOK))
    ap.add_argument('--csak-kapu', action='store_true')
    ap.add_argument('--osszevet', metavar='DIR')
    ap.add_argument('--tsv', metavar='FILE')
    ap.add_argument('--peldak', type=int, default=5)
    a = ap.parse_args(argv)
    kimenet = os.path.expanduser(a.kimenet)
    if repon_belul(kimenet):
        print('HIBA: a --kimenet repón belüli könyvtár (%s); repón kívüli kell.' % kimenet, file=sys.stderr)
        return 2
    alap = os.path.expanduser(a.osszevet) if a.osszevet else None
    if alap and not os.path.isdir(os.path.join(alap, 'lexikon')):
        print('HIBA: az --osszevet könyvtárban nincs lexikon/ alkönyvtár: %s' % alap, file=sys.stderr)
        return 2
    sablonok = sablonok_be()
    konyvek = konyvek_be()
    homograf_, karoli_talalat_, irott_alak_ = homograf_be(), karoli_talalat_be(), irott_alak_be()
    strong_szohoz_ = strong_szohoz_be()
    t_ossz = time.perf_counter()
    bukas, jelzes, tsv_sorok = [], [], []
    for azonosito in a.id:
        print('=== %s ===' % azonosito)
        if not a.csak_kapu:
            kod, mp, szoveg = general(azonosito, kimenet)
            print('  generálás: %.1f mp (kilépés %d)' % (mp, kod))
            if kod != 0:
                print(szoveg.rstrip())
                bukas.append('%s: a generálás bukott (%d)' % (azonosito, kod))
                continue
        t0 = time.perf_counter()
        try:
            lapok, van_nyom = beolvas(azonosito, kimenet)
        except (OSError, ValueError) as hiba:
            print('  HIBA a visszaolvasásnál: %s' % hiba)
            bukas.append('%s: a lap vagy a nyom nem olvasható (%s)' % (azonosito, hiba))
            continue
        if not lapok:
            print('  HIBA: nincs lap a(z) %s könyvtárban' % kimenet)
            bukas.append('%s: nincs lap' % azonosito)
            continue
        if not van_nyom:
            print('  FIGYELEM: nincs nyomfájl (%s): sorok_md-vel mérek (fajta-térkép és nyom nélkül)'
                  % os.path.basename(nyom_ut(kimenet, azonosito)))
        t_olv = time.perf_counter() - t0
        eredmeny = {}
        csoportok = csoportok_be(azonosito)
        szo = szo_be()
        hivo = {'homograf': homograf_, 'motivum_versek': motivum_versek_be(azonosito),
                'karoli_talalat': karoli_talalat_, 'irott_alak': irott_alak_,
                'strong_szohoz': strong_szohoz_}
        for nezet, sorok in lapok.items():
            t1 = time.perf_counter()
            eredmeny[nezet] = kapu({nezet: sorok}, sablonok, konyvek, csoportok, szo, hivo)[nezet]
            print('  %-10s %5d sor, kapu %.2f mp' % (nezet, len(sorok), time.perf_counter() - t1))
        print('  visszaolvasás (nyom oda-vissza): %.2f mp' % t_olv)
        for sor in fajta_tabla(eredmeny):
            print(sor)
        osszes = sum(len(t) for t in eredmeny.values())
        for nezet, talalatok_ in eredmeny.items():
            for t in talalatok_:
                tsv_sorok.append((azonosito, nezet, t.fajta, t.sor, t.oszlop, t.kulcs, t.reszlet))
        if a.peldak > 0 and osszes:
            from lapgen import hibafajta
            for fajta, _l in hibafajta.FAJTAK:
                kijelolt = [(n, t) for n, ts in eredmeny.items() for t in ts if t.fajta == fajta][:a.peldak]
                for nezet, t in kijelolt:
                    print('    %s %s sor %d  [%s]  %s' % (fajta, nezet[0], t.sor, t.kulcs, t.reszlet))
        if osszes:
            (bukas if azonosito in BUKIK else jelzes).append('%s: %d találat' % (azonosito, osszes))
        if alap:
            for fajlnev, allapot, reszlet in osszevet(azonosito, kimenet, alap):
                print('  összevetés %-34s %s %s' % (fajlnev, allapot, reszlet))
                if allapot != 'AZONOS':
                    bukas.append('%s: %s %s' % (azonosito, fajlnev, allapot))
    if a.tsv:
        with open(os.path.expanduser(a.tsv), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\t'.join(('lap', 'nezet', 'fajta', 'sor', 'oszlop', 'kulcs', 'reszlet')) + '\n')
            for sor in tsv_sorok:
                f.write('\t'.join(str(c).replace('\t', ' ').replace('\n', ' ') for c in sor) + '\n')
        print('találatok: %s (%d sor)' % (a.tsv, len(tsv_sorok)))
    print('=== összidő: %.1f mp ===' % (time.perf_counter() - t_ossz))
    for j in jelzes:
        print('JELZÉS %s' % j)
    for b in bukas:
        print('BUKÁS %s' % b)
    return 1 if bukas else 0


if __name__ == '__main__':
    sys.exit(main())
