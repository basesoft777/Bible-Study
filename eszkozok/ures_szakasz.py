#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ures_szakasz.py — az üres szakasz kapu (D35 „Hiányzó kapuk (2)”: üres szakasz).

A szabály: egy generált lapon az a szakasz üres, amelynek a címsora és a következő azonos vagy
magasabb szintű címsora között csak sablonmondat (bevezető, a lapgen_sablonok.tsv-ből) és üres
sor áll: táblázat, lista vagy más tartalom nincs. Ez HIBA. Az a szakasz nem üres, amelynek a
sablonja kifejezetten „nincs adat” mondatot mond ki (kimondott hiány): ezt a kapu külön
`jelzett_hiany` osztályba sorolja.

Az ADATSOR-ELV (F241-KI16): nem minden sablonmondat bevezető. Az a sablonsor, amelynek a
helyőrzői tényleges adatot hordoznak, tartalom, nem bevezető: egy szakasz, amelyben ilyen sor
áll, nem üres. Adatsor az a sablonmondat, amelyben (a) a helyőrzők száma a szó szerinti (nem
helyőrző) betűk számához mérve legalább 1/16 (ADAT_SURUSEG: sűrűn kitöltött számláló- vagy
adatmondat, pl. az 1.1 „A keresés tárgya” szószám-bekezdése, a Strong-számos versenkénti
jelentés-sorok), vagy (b) azonosító-típusú helyőrző áll (a `parameterek` oszlopban strong,
igehely, versresz vagy ezek listája), és a szó szerinti szöveg legfeljebb ADAT_ROVID (60) betű
(rövid adatsor, pl. „{elem} *(… {vers})*”). A hosszú magyarázó, a táblázatot bevezető mondat
(kevés helyőrzővel, sok szó szerinti szöveggel) továbbra is bevezető. Kivétel mindkét ágra: a
kettősponttal záruló (felvezető) sablonmondat bevezető marad akkor is, ha azonosító-helyőrzője van
(pl. a `s4.p7.tabla_cim.*` táblázatcím: „**G1311 — …** · … megfelelői (7):”), mert utána a táblázatot
hozza; a sablontáblában a kettősponttal záruló, egyébként adatsornak minősülő sablon csak a négy táblázatcím
(`s4.p7.tabla_cim.*`), más adatsor-sablon nem zárul kettősponttal (méréssel igazolva, F241-KI16-U1).
A fenti elv szerint tehát: ha utána nem áll
tartalom, a szakasz HIBA. Az elv a sablon alakját vizsgálja, nem szakaszok nevét.

A sablonmondat felismerése a lapgen_sablonok.tsv mondataiból készül, a {…} helyőrzők helyén
bármilyen szöveggel; a mintaillesztést a teszt (eszkozok/teszt_ures_szakasz.py) ellenőrzi. A
csupa-helyőrző vagy nagyon rövid mondat (pl. „{n}”, „—”) minden sorra illenék, ezért a kapu csak
a kellően hosszú, felismerhető mondatokra illeszt.

Használat:
    python eszkozok/ures_szakasz.py                  # a két lexikon-mappát nézi (jelentés)
    python eszkozok/ures_szakasz.py --kapu           # kapu: kilépési kód 1, ha HIBA van
    python eszkozok/ures_szakasz.py --root <repó-gyökér> <fájl|glob> ...
Kilépési kód: 0 rendben, 1 HIBA (--kapu módban), 2 használati hiba.
"""
import argparse
import glob
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SABLONOK = 'adat/lapgen_sablonok.tsv'
ALAP_GLOBOK = ('generalt_proba/lexikon/*_TUDOMANYOS.md', 'lexikon/*_TUDOMANYOS.md')

# A sablonmondat {…} helyőrzője (a | után a névelő/elválasztó, nem a név része).
HELYORZO_RX = re.compile(r'\{[^{}]*\}')
# Címsor (Markdown): a #-ek száma a szint.
CIMSOR_RX = re.compile(r'^(#{1,6})\s+(.*)$')
# Az „üres blokk” gépi jelölői (a generátor kimondott hiánya).
URES_JELOLO_RX = re.compile(r'^<!--\s*(ÜRES-BLOKK|ÜRES-NYELV)\b')
# Az „üres blokk” látható zárójeles sora („*(üres blokk: …; a hiány nincs kitöltve …)*”).
URES_BLOKK_SOR_RX = re.compile(r'\(üres blokk:')
# Az „olvasói” jelölő (a bevezető mondat vége): a régi lapok régi bevezetője is bevezető.
OLVASOI_JELOLO_RX = re.compile(r'<!--\s*olvasói\s*-->')
# A kimondott hiány kulcs-mintája (pl. s9.tanu.nincs, s4.p8.rokon.nincs_kinyeres).
NINCS_KULCS_RX = re.compile(r'(^|\.)(nincs|hiany)(\.|_|$)')
# A kimondott hiány szó-mintái a mondat szövegében (a helyőrzők törlése után).
NINCS_SZAVAK = ('nincs', 'nem szerepel', 'nem közöl', 'nem állapítható', 'még nem',
                'nincs megadva', 'nincs kitöltve', 'nem történt')
# A sablonmondat szó szerinti (nem helyőrző) betűinek legalacsonyabb száma a mintához.
MIN_LITERAL = 20
# Adatsor-elv (F241-KI16): a helyőrzők és a szó szerinti betűk legkisebb aránya (1/16).
ADAT_SURUSEG = 1.0 / 16
# Az azonosító-típusú helyőrzős sor szó szerinti betűinek felső határa (rövid adatsor).
ADAT_ROVID = 60
# A `parameterek` oszlop azonosító-típusai (Strong-szám, igehely, versrész, és ezek listái).
AZONOSITO_TIPUS_RX = re.compile(r':(strong|igehely|versresz|lista\((strong|igehely|versresz)\))\s*(,|$)')


# ----------------------------------------------------------------------------- TSV (split, nem csv)
def tsv_pars(szoveg):
    """(fejléc, sorok) a TSV szövegből; a #-sorok és az üres sorok nélkül."""
    fej, sorok = None, []
    for sor in (szoveg or '').split('\n'):
        sor = sor.rstrip('\r')
        if not sor.strip() or sor.startswith('#'):
            continue
        if fej is None:
            fej = sor.split('\t')
            continue
        sorok.append(sor.split('\t'))
    return fej or [], sorok


def fajl_szoveg(root, ut):
    p = os.path.join(root, *ut.split('/'))
    if not os.path.isfile(p):
        return None
    with open(p, encoding='utf-8') as f:
        return f.read()


# ----------------------------------------------------------------------------- sablonmondatok
def sablon_regex(mondat):
    """A sablonmondatból regex: a {…} helyőrzők helyén bármilyen szöveg, a többi szó szerint."""
    darabok = HELYORZO_RX.split(mondat)
    res = []
    for i, darab in enumerate(darabok):
        res.append(re.escape(darab))
        if i < len(darabok) - 1:
            res.append('.*?')
    return re.compile('^' + ''.join(res) + '$')


def sablonok(root):
    """[{kulcs, regex, nincs_adat}] a lapgen_sablonok.tsv mondataiból (a túl rövid mondatok nélkül)."""
    fej, sorok = tsv_pars(fajl_szoveg(root, SABLONOK))
    i_k = fej.index('kulcs') if 'kulcs' in fej else -1
    i_m = fej.index('mondat') if 'mondat' in fej else -1
    i_p = fej.index('parameterek') if 'parameterek' in fej else -1
    ki = []
    if i_k < 0 or i_m < 0:
        return ki
    for r in sorok:
        if i_k >= len(r) or i_m >= len(r):
            continue
        kulcs, mondat = r[i_k].strip(), r[i_m].strip()
        if not kulcs or not mondat:
            continue
        literal = HELYORZO_RX.sub('', mondat)
        if len(re.sub(r'\s', '', literal)) < MIN_LITERAL:
            continue
        betu = len(re.sub(r'\s', '', literal))
        helyorzok = len(HELYORZO_RX.findall(mondat))
        param = r[i_p].strip() if 0 <= i_p < len(r) else ''
        adat = (helyorzok > 0 and helyorzok >= betu * ADAT_SURUSEG) or \
            (bool(AZONOSITO_TIPUS_RX.search(param)) and betu <= ADAT_ROVID)
        if re.sub(r'[\s*_]+$', '', mondat).endswith(':'):
            adat = False   # felvezető mondat: a kettőspont utáni táblázatot vezeti be
        szoveg_ures = HELYORZO_RX.sub(' ', mondat).lower()
        nincs_adat = bool(NINCS_KULCS_RX.search(kulcs)) or \
            any(sz in szoveg_ures for sz in NINCS_SZAVAK)
        ki.append({'kulcs': kulcs, 'regex': sablon_regex(mondat), 'nincs_adat': nincs_adat,
                   'adat': adat})
    return ki


# ----------------------------------------------------------------------------- a lap elemzése
def _sor_tipusa(sor, sablonok):
    """A nem üres, nem megjegyzés sor besorolása: 'tartalom', 'cimsor', 'hiany', 'sablon' (bevezető) vagy None."""
    s = sor.strip()
    if not s:
        return None
    if CIMSOR_RX.match(s):
        return 'cimsor'
    if s.startswith('<!--'):
        return 'hiany' if URES_JELOLO_RX.match(s) else None
    if URES_BLOKK_SOR_RX.search(s):
        return 'hiany'
    # Táblázat, HTML-blokk, idézet: tartalom.
    if s.startswith('|') or s.startswith('>') or s.startswith('<') or s.startswith('```'):
        return 'tartalom'
    # Lista: tartalom (a sablonlista-elemek is listaként állnak; nem bevezető).
    if re.match(r'^([-*+]|\d+[.)])\s+', s):
        return 'tartalom'
    # A maradék próza: sablonmondat, ha illik valamelyik sablonra.
    tiszta = re.sub(r'<!--.*?-->', '', s).strip()
    if not tiszta:
        return None
    egyezok = [sb for sb in sablonok if sb['regex'].match(tiszta)]
    if egyezok:
        if egyezok[0]['nincs_adat']:
            return 'hiany'
        # adatsor-elv: az adatot hordozó sablonsor tartalom, nem bevezető
        return 'tartalom' if any(sb['adat'] for sb in egyezok) else 'sablon'
    # A régi lap régi bevezetője: az „olvasói” jelölő a sablontábla verziójától függetlenül
    # bevezető-jel, ezért a jelölt mondat sablon-egyezés nélkül is bevezetőnek számít.
    if OLVASOI_JELOLO_RX.search(s):
        return 'sablon'
    return 'tartalom'


def szakaszok(szoveg):
    """[(sorszám 1-alapú, szint, cím, test-sorok)] a lap címsoraiból, a test a következő
    azonos vagy magasabb szintű címsorig tart."""
    sorok = szoveg.split('\n')
    cimsorok = []
    for n, sor in enumerate(sorok, 1):
        m = CIMSOR_RX.match(sor.rstrip('\r'))
        if m:
            cimsorok.append((n, len(m.group(1)), m.group(2).strip()))
    ki = []
    for k, (n, szint, cim) in enumerate(cimsorok):
        veg = len(sorok)
        for n2, szint2, _cim2 in cimsorok[k + 1:]:
            if szint2 <= szint:
                veg = n2 - 1
                break
        ki.append((n, szint, cim, sorok[n:veg]))
    return ki


def lap_ellenoriz(szoveg, sablonok):
    """(uresek, jelzett_hianyok) egy lapra: [(sorszám, cím)], [(sorszám, cím)].

    Üres (HIBA) az a szakasz, amelynek a címsora és a következő azonos vagy magasabb szintű
    címsora között csak sablonmondat (bevezető) és üres sor/megjegyzés áll, tartalom nélkül.
    A csak címsorból álló (bevezető nélküli) szakasz — pl. egy kereszthivatkozás-átirányítás —
    nem üres. A kimondott hiány („üres blokk” jelölő vagy „nincs adat” sablon) jelzett_hiany.
    """
    uresek, jelzett = [], []
    lista = szakaszok(szoveg)
    # a szakasz saját sorai (a következő bármilyen szintű címsorig) és a közvetlen alszakaszai
    sajat = {}
    for n, _szint, _cim, test in lista:
        s = []
        for sor in test:
            if CIMSOR_RX.match(sor.rstrip('\r')):
                break
            s.append(sor)
        sajat[n] = s
    allapot = {}

    def ertekel(k):
        n, szint, _cim, _test = lista[k]
        van_tartalom = van_hiany = van_sablon = False
        for sor in sajat[n]:
            tipus = _sor_tipusa(sor, sablonok)
            if tipus == 'tartalom':
                van_tartalom = True
            elif tipus == 'hiany':
                van_hiany = True
            elif tipus == 'sablon':
                van_sablon = True
            # None (üres/megjegyzés) nem számít
        # az alszakaszok: a tartalmas alszakasz tartalom, a jelzett hiányú kimondott hiány; az üres vagy csak címsoros
        # alszakasz nem tölti meg a szülőt (a puszta alcím nem tartalom)
        for j in range(k + 1, len(lista)):
            if lista[j][1] <= szint:
                break
            a = allapot[lista[j][0]]   # minden leszármazott (az alszakasz állapota a sajátjait már összegzi)
            if a == 'tartalom':
                van_tartalom = True
            elif a == 'jelzett':
                van_hiany = True
        if van_tartalom:
            return 'tartalom'
        if van_hiany:
            return 'jelzett'
        if van_sablon:
            return 'ures'
        return 'semmi'   # a csak címsorból álló szakasz (pl. átirányítás) nem hiba

    for k in range(len(lista) - 1, -1, -1):   # alulról: az alszakasz előbb kap állapotot
        allapot[lista[k][0]] = ertekel(k)
    for n, _szint, cim, _test in lista:
        if allapot[n] == 'ures':
            uresek.append((n, cim))
        elif allapot[n] == 'jelzett':
            jelzett.append((n, cim))
    return uresek, jelzett


def fajl_utak(args, root):
    """A megadott fájl/glob listák kifejtése (alap: a két lexikon-mappa)."""
    mintak = list(args) if args else list(ALAP_GLOBOK)
    utak = []
    for minta in mintak:
        if '*' in minta or '?' in minta:
            utak.extend(sorted(glob.glob(os.path.join(root, minta))))
        elif os.path.isabs(minta) and os.path.isfile(minta):
            utak.append(minta)
        elif os.path.isfile(os.path.join(root, minta)):
            utak.append(os.path.join(root, minta))
    # egyedi, rendezett
    return sorted(set(os.path.normpath(u) for u in utak))


def main():
    ap = argparse.ArgumentParser(description='Üres szakasz kapu: címsor + bevezető tartalom nélkül = HIBA.')
    ap.add_argument('--root', default=ROOT, help='a repó gyökere (alap: a szkript helyéből)')
    ap.add_argument('--kapu', action='store_true', help='kapu mód: kilépési kód 1, ha HIBA van')
    ap.add_argument('fajlok', nargs='*', help='fájl vagy glob (alap: a két lexikon-mappa)')
    a = ap.parse_args()

    sb = sablonok(a.root)
    if not sb:
        print('HIBA: a lapgen_sablonok.tsv-ből nem olvasható sablonmondat.')
        return 2

    utak = fajl_utak(a.fajlok, a.root)
    if not utak:
        print('HIBA: nincs vizsgálandó lap (a megadott fájl/glob nem ad találatot).')
        return 2

    print('ÜRES SZAKASZ — %d lap, %d sablonmondat' % (len(utak), len(sb)))
    print()
    ossz_ures = 0
    ossz_jelzett = 0
    for ut in utak:
        try:
            with open(ut, encoding='utf-8') as f:
                szoveg = f.read()
        except OSError:
            print('HIBA: nem olvasható: %s' % ut)
            continue
        uresek, jelzett = lap_ellenoriz(szoveg, sb)
        ossz_ures += len(uresek)
        ossz_jelzett += len(jelzett)
        try:
            rel = os.path.relpath(ut, a.root).replace(os.sep, '/')
        except ValueError:
            rel = ut
        print('%s' % rel)
        if uresek:
            for n, cim in uresek:
                print('  HIBA           %d. sor  %s' % (n, cim))
        if jelzett:
            for n, cim in jelzett:
                print('  jelzett_hiany  %d. sor  %s' % (n, cim))
        if not uresek and not jelzett:
            print('  rendben')
    print()
    print('ÖSSZESEN: %d üres (HIBA), %d jelzett_hiany' % (ossz_ures, ossz_jelzett))
    if ossz_ures:
        print('EREDMÉNY: HIBA')
    else:
        print('EREDMÉNY: RENDBEN')
    return 1 if (a.kapu and ossz_ures) else 0


if __name__ == '__main__':
    sys.exit(main())
