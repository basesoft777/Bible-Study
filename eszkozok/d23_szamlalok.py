#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""d23_szamlalok.py -- F241-D23: a zaro olvasas (F293) 37 igazolt leletenek 8 ok-csoportja, okonkent gepi szamlalo.

A 8 ok sora az adat/hibaokok.tsv-ben van (a szamlalo-mezo: `python eszkozok/d23_szamlalok.py --ok <OK_ID>`); a kor vegeig kulon
jeloltfajl volt (archivum/hibaokok_d23_jelolt.tsv, beemelve). Elozmeny: D:\\Claude\\scratch-d23\\d23_szamlalok_v2.py (az F293 fuggetlen itelet szerint
szukitett v2; SPEC.md).

Minta: eszkozok/hibaok_szamlalo.py (ok_id, tabla_db, lap_db, pelda).
  tabla_db = a hiba az ADAT-retegben (adat/*.tsv, konkordancia/*.tsv); None, ha a csoportnak nincs adat-oldala.
  lap_db   = a hiba a generalt TUDOMANYOS.md lapokon (az --elonezet mappa; egy lap = egy ID).
Hasznalat:
    python eszkozok/d23_szamlalok.py [--repo <repo-gyoker>] [--elonezet <mappa a lexikon/ alkonyvtarral; alap: ~/.pardes/gyors_proba>] [--lapok HAMART,ISTENTISZT,TEREMT|mind]
                            [--ok SZAKASZLISTA-HIANY] [--reszlet] [--json ki.json]
A hianyzo elonezet-mappa vagy lap uzenet stderr-re es kilepes 2 (nem nema 0). Az --ok csak a regiszter kulcsa lehet.
A --lapok mind az elonezet minden *_TUDOMANYOS.md lapjat meri. Az ok szama a tabla_db es a lap_db osszege (a '-' 0).
A 9. ok (MOTIVUM-HIV-AZONOSITO, naplok/F241_KIADASI_MOD_FELMERES_2026-12-13.md 3. B): mas motivum azonositoja link nelkul a lap latszo szovegeben (olvasoi_kapu.MOTIVUM_ID, mint a lapgen/motivum_id.py).
A kimenet utolso sora egy osszesitett egesz szam (folt_kapu-konvencio), elotte soronkent:
    ok_id<TAB>tabla_db<TAB>lap_db<TAB>pelda (legfeljebb 3)
Csak olvas; a repo kovetett fajljait nem irja.
"""
import argparse
import datetime
import json
import os
import re
import sys
import unicodedata

import olvasoi_kapu  # a MOTIVUM_ID mintat innen vesszuk, nem masoljuk (a script konyvtara a sys.path elejen all)

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

LAPOK = ('HAMART', 'ISTENTISZT', 'TEREMT')
ALAP_ELONEZET = os.path.join('~', '.pardes', 'gyors_proba')  # ugyanaz, mint a lapgen_helyszam.py --lapok alapja
NIQQUD = re.compile(r'[֑-ׇ]')


# ---------------------------------------------------------------- bemenet
def tsv(ut):
    with open(ut, encoding='utf-8') as f:
        return [l.rstrip('\n').split('\t') for l in f if l.strip() and not l.startswith('#')]


def lap_sorok(elonezet, lap):
    for ut in (os.path.join(elonezet, 'lexikon', lap + '-001_TUDOMANYOS.md'),
               os.path.join(elonezet, lap + '-001_TUDOMANYOS.md')):
        if os.path.exists(ut):
            with open(ut, encoding='utf-8') as f:
                return f.read().split('\n')
    return None


def szakaszok(sorok):
    """Soronkent a fo szakasz sorszama (1..12) vagy None (kivonat, jelmagyarazat, kolofon)."""
    ki, akt = [], None
    for s in sorok:
        m = re.match(r'^## (\d+)\.', s)
        if m:
            akt = int(m.group(1))
        elif re.match(r'^## ', s):
            akt = None
        ki.append(akt)
    return ki


def csupasz(s):
    return NIQQUD.sub('', s).replace('־', '')


def csupasz_nfd(s):
    """v2: NFD-normalizalas elobb (U+FB2A = U+05E9+U+05C1), majd niqqud/teamim/maqqef le."""
    return NIQQUD.sub('', unicodedata.normalize('NFD', s)).replace('־', '')


def pelda(l, lap, sor, szoveg, n=110):
    return f'{lap}:{sor} {szoveg.strip()[:n]}'


# ---------------------------------------------------------------- 1. SZAKASZLISTA-HIANY
FORRAS_ALATAMASZTAS = [
    # (regex a sorra, szakasz, a nevezett forrasok a kolofon-tabla nevei szerint)
    (re.compile(r'^\*Az egyezéseket a héber és a görög szöveg, a Septuaginta és a két kereszthivatkozás-gyűjtemény \(TSK, Károli\) méri'),
     ['STEPBible héber szövege (TAHOT)', 'STEPBible görög szövege (TAGNT)', 'Septuaginta szövege',
      'Treasury of Scripture Knowledge', 'Károli-kereszthivatkozások']),
]


def norm_nev(s):
    s = s.strip().rstrip('.').strip()
    s = re.sub(r'^(a|az)\s+', '', s, flags=re.I)
    return s.lower()


def kolofon_tabla(sorok):
    """{normalizalt nev: (tablasor, eredeti nev, set(szakaszok))}"""
    t = {}
    for i, s in enumerate(sorok, 1):
        m = re.match(r'^\| (.+?) \| (.+?) \| ((?:\d+\. [^|]+?)) \|$', s)
        if m and re.match(r'^\d+\. ', m.group(3)):
            t[norm_nev(m.group(1))] = (i, m.group(1), set(int(x) for x in re.findall(r'(?:^|, )(\d+)\. ', m.group(3))))
    return t


def szamol_szakaszlista(ctx):
    """Egy forras `*Forras: ...*` sora vagy 'Alatamasztas' sora a szakaszban nevezi a forrast,
    de a kolofon forrastablaja a forras Szakasz-oszlopabol a szakaszt kihagyja."""
    hely = []
    for lap, sorok in ctx['lapok'].items():
        sz = szakaszok(sorok)
        tab = kolofon_tabla(sorok)
        latott = set()
        for i, s in enumerate(sorok, 1):
            nevek = []
            m = re.match(r'^\*Forrás: (.*?)\.?\*(?:<!--|$)', s)
            if m:
                nevek = [norm_nev(x) for x in m.group(1).split('; ')]
            for rx, forr in FORRAS_ALATAMASZTAS:
                if rx.match(s):
                    nevek += [norm_nev(x) for x in forr]
            if not nevek or sz[i - 1] is None:
                continue
            for n in nevek:
                if n in tab and sz[i - 1] not in tab[n][2] and (n, sz[i - 1]) not in latott:
                    latott.add((n, sz[i - 1]))
                    hely.append((lap, tab[n][0], f'{tab[n][1]} nincs a {sz[i-1]}. szakasznál (a {i}. sor nevezi)', i))
    return {'tabla': None, 'lap': hely}


# ---------------------------------------------------------------- 2. HELYSZAM-ESETSZAM-EGYEZES
def szam_hivatkozasok(szoveg):
    """A hivatkozas-lista elemeinek szama ('1Móz 3:17, 4:12, 5:29' -> 3)."""
    return len([x for x in re.split(r',\s*', szoveg.strip().rstrip('.')) if x.strip()])


KONYV_HELY = re.compile(r'(?:(\d?[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]+)\s+)?(\d+):(\d+)')


def hivatkozasok_konyvvel(szoveg, konyv=None):
    """'Jel 9:1, 9:11, 11:7' -> [('Jel',9,1),('Jel',9,11),('Jel',11,7)] (a konyv a legutobbi nevesitettre oldodik)."""
    ki = []
    for m in KONYV_HELY.finditer(szoveg):
        if m.group(1):
            konyv = m.group(1)
        ki.append((konyv, int(m.group(2)), int(m.group(3))))
    return ki


def verstartomany_e(lista, extra):
    """v2: a 'nem idezi' ref(ek) mind egy listazott hely szomszedos verse (ugyanaz a konyv es fejezet, vers +-1):
    ez egy verstartomany-hely masik verse (HAMART 1060/1085, TEREMT 670) -- szerkesztoi kerdes, nem szukitjuk."""
    l = set(hivatkozasok_konyvvel(lista))
    e = hivatkozasok_konyvvel(extra)
    if not e:
        return False
    return all(any(k == k2 and c == c2 and abs(v - v2) == 1 for (k2, c2, v2) in l) for (k, c, v) in e)


RANGE = re.compile(r'^(.+?) (\d+):(\d+)-(\d+)$')


def hely_terkep(elofordulas, az):
    """K55: {(konyv, fejezet, vers): a motivum helye (igehely-szoveg)} a lap motivumanak tobbverses helyeire."""
    t = {}
    for r in elofordulas:
        if r[0] != az:
            continue
        m = RANGE.match(r[1].strip())
        if m:
            for v in range(int(m.group(3)), int(m.group(4)) + 1):
                t[(m.group(1), int(m.group(2)), v)] = r[1].strip()
    return t


def hely_szam(refs, terkep):
    """K55 (a szerkesztő, 2026-12-13): a többverses hely versei egy helynek szamitanak."""
    return len({terkep.get(x, x) for x in refs})


# A jóváhagyott 4.10 minősítő közbevetés (DT-F241hsz): ettől a szavankénti szám az összes hely részhalmaza.
MINOSITES_410 = 'ahol a motívumot csak ez a szó vagy szókapcsolat hordozza'


def szamol_helyszam(ctx):
    hely = []
    for lap, sorok in ctx['lapok'].items():
        terkep = hely_terkep(ctx['elofordulas'], lap + '-001')
        # (a) a 3. szakasz eset-osszege: "A tablazat N elutasitott ... eset" vs a reszek osszege
        ossz = None
        for i, s in enumerate(sorok, 1):
            m = re.match(r'^\*A táblázat (\d+) elutasított vizsgált esetet tartalmaz', s)
            if m:
                ossz = (i, int(m.group(1)))
        if ossz:
            reszek = 0
            for s in sorok:
                m = re.match(r'^\*\*.+?\*\* \((\d+)(?: eset(?:, \d+ vers)?)?\)', s)   # v2: a "(n)" alak is
                if m:
                    reszek += int(m.group(1))
                m = re.search(r'alapján vizsgált (\d+) eset', s)
                if m and not s.startswith('|'):
                    reszek += int(m.group(1))
            if reszek and reszek != ossz[1]:
                hely.append((lap, ossz[0], f'eset-osszeg: fej {ossz[1]} != reszek osszege {reszek}', ossz[0]))
        # attekinto tablazat: szo -> "Helyek a motivumban"
        att = {}
        for i, s in enumerate(sorok, 1):
            if s.startswith('### Áttekintés: a motívum szavai'):
                for t in sorok[i:i + 40]:
                    if t.startswith('###') or t.startswith('####'):
                        break
                    m = re.match(r'^\| (\S+) \([^)]+\) \|.*\| (\d+) \|$', t)
                    if m:
                        att[csupasz(m.group(1))] = int(m.group(2))
        # (b) "A motivum helyein:" sor: listazott + nem idezett helyek szama vs az attekinto szam
        szo = None
        for i, s in enumerate(sorok, 1):
            m = re.match(r'^##### [HG]\d{4} — (\S+) \(', s)
            if m:
                szo = csupasz(m.group(1))
            if s.startswith('**A motívum helyein:**') and szo in att:
                x = s[len('**A motívum helyein:**'):]
                lista, _, extra = x.partition('A szótár nem idézi:')
                extra2 = ''
                if 'Csak egy verstartomány' in x:
                    lista = x.split('A szótár nem idézi:')[0].split('Csak egy verstartomány')[0]
                    extra2 = x.split('Csak egy verstartomány')[1].split(':', 1)[-1]
                    extra = extra.split('Csak egy verstartomány')[0]
                tagok = [u.split('→')[0] for u in lista.split(' · ')]
                n_lista = sum(szam_hivatkozasok(u) for u in tagok)
                n_extra = szam_hivatkozasok(extra) if extra.strip() else 0
                n_extra += szam_hivatkozasok(extra2) if extra2.strip() else 0
                # K55: a hely-szam a motivum helyeit szamolja (a tartomany verse nem kulon hely)
                refs = hivatkozasok_konyvvel(' , '.join(tagok) + ' , ' + extra + ' , ' + extra2)
                if n_extra and hely_szam(refs, terkep) != att[szo]:
                    vt = 'igen' if verstartomany_e(lista, (extra.strip() + ' ' + extra2.strip()).strip()) else 'nem'
                    hely.append((lap, i, f'{szo}: sor {n_lista}+{n_extra} nem idezett hely vs attekinto {att[szo]}', i, vt))
        # (c) szavankenti szam: attekinto vs 4.x "A W a motivum N osszovetsegi versében"; F241-KU6-KIS-r: a
        # "A W a motivum N helyén, M ószövetségi versében" alak is (az N a helyszam, az M a versszam)
        for i, s in enumerate(sorok, 1):
            m = re.match(r'^Az? (\S+) \([^)]+\) a motívum (?:(\d+) helyén, )?(\d+) ószövetségi versében áll', s)
            if m:
                w = csupasz(m.group(1))
                szam = int(m.group(2) or m.group(3))
                if w in att and att[w] != szam:
                    hely.append((lap, i, f'{m.group(1)}: attekinto {att[w]} != 4.x {szam} '
                                             + ('hely' if m.group(2) else 'vers'), i))
        # (d) osszes hely: "A motivum N helyen/igehelyen/igehelyén/helye" azonos szam kell
        ertek = []
        for i, s in enumerate(sorok, 1):
            for m in re.finditer(r'A motívum (\d+) (?:helyen,|igehelyen fordul|igehelyén a Károli|helye közül)', s):
                ertek.append((i, int(m.group(1))))
        if ertek:
            from collections import Counter
            mod = Counter(v for _, v in ertek).most_common(1)[0][0]
            for i, v in ertek:
                if v != mod:
                    hely.append((lap, i, f'osszes hely: {v} vs a lap tobbi helyen {mod}', i))
        # (e) 4.10 "a W N helyéből k helyen" vs az Áttekintés-tabla "Helyek a motívumban" (a "+" szókapcsolat kimarad)
        tabla = {}
        for i, s in enumerate(sorok):
            if s.startswith('| Szó (kiejtés) |') and s.rstrip().endswith('Helyek a motívumban |'):
                for t in sorok[i + 2:]:
                    if not t.startswith('|'):
                        break
                    cl = [c.strip() for c in t.strip().strip('|').split('|')]
                    if len(cl) >= 2 and re.fullmatch(r'\d+', cl[-1]):
                        tabla.setdefault(csupasz(cl[0]), int(cl[-1]))
                break
        in410 = False
        for i, s in enumerate(sorok, 1):
            if s.startswith('#### '):
                # a „Károli-megfelelők” pont cím szerint (F241-KI16-SZ1: a régi „4.10.” és az új „4.K2.” számozáson is)
                in410 = bool(re.match(r'#### 4\.[GHK]?\d+\. Károli-megfelelők', s))
            if not in410:
                continue
            for m in re.finditer(r'(?:^|\s)(?:az?) (\S+ \([^)]+\)(?: \+ \S+(?: \([^)]+\))?)*) (\d+) helyéből', s):
                if '+' in m.group(1):
                    continue
                w = csupasz(m.group(1))
                if w not in tabla:
                    continue
                if MINOSITES_410 in s:
                    # minősített mondat (DT-F241hsz): a szavankénti szám az összes hely részhalmaza, a számláló a részhalmaz-feltételt méri
                    if int(m.group(2)) > tabla[w]:
                        hely.append((lap, i, f'{m.group(1)}: 4.10 {m.group(2)} helyéből (csak e szóval hordozott) > attekinto {tabla[w]}', i))
                elif tabla[w] != int(m.group(2)):
                    hely.append((lap, i, f'{m.group(1)}: 4.10 {m.group(2)} helyéből != attekinto {tabla[w]}', i))
    return {'tabla': None, 'lap': hely}


# ---------------------------------------------------------------- 3. FUNKCIO-BEZART-MELYSEG
ZARAS_TOVEK = ('bezár', 'kulcs', 'kulcc', 'zár', 'pecsét', 'lánc', 'megköt', 'fogság', 'börtön', 'lepecsét', 'vetik')


def szamol_funkcio(ctx):
    """Adat: egy elofordulasok-sor funkcio-cimkeje 'bezart melyseg', de a funkcio-szoveg es a Karoli-vers nem
    tartalmaz zarasra utalo toet. Lap: a lap tablazatsora/osszefoglalo sora ugyanarrol a helyrol, a cimkevel."""
    bajos = []
    for r in ctx['elofordulas']:
        funk = r[4]
        if 'bezárt mélység' not in funk:
            continue
        szoveg = funk.split('—', 1)[-1].lower()
        if not any(t in szoveg for t in ZARAS_TOVEK):
            bajos.append((r[0], r[1], funk))
    hely = []
    for lap, sorok in ctx['lapok'].items():
        az = lap + '-001'
        mine = [h for h in bajos if h[0] == az]
        if not mine:
            continue
        for i, s in enumerate(sorok, 1):
            if 'bezárt mélység' not in s:
                continue
            if s.startswith('| [') or s.startswith('<details'):
                for (_, ih, _) in mine:
                    # a tablasor: [ih](#ige-..) ; az osszefoglalo: <li><a ...>ih</a>: bezart melyseg.
                    if re.search(r'\[' + re.escape(ih) + r'\]\(', s) or ('>' + ih + '</a>: bezárt mélység' in s and s.startswith('<details')):
                        hely.append((lap, i, f'{ih}: funkcio=bezart melyseg, zarasra utalo szo nelkul', i))
                        break
    return {'tabla': [f'{a} {b}' for a, b, _ in bajos], 'lap': hely}


# ---------------------------------------------------------------- 4. LAPON-BELUL-ELLENTMOND (csak a szukitett kozelites)
def _kombinacio_tobbszavas(sorok):
    """True/False: a lap 4.14-es kulcsszo-kombinacioja tobbszavas-e (valamely csoportban >= 2 idezett magyar szo);
    None, ha a lap nem tartalmaz kombinaciot ('kulcsszavaira egyutt keres (..)')."""
    for s in sorok:
        m = re.search(r'kulcsszavaira együtt keres \((.*?)\)', s)
        if m:
            return any(len(re.findall(r'„[^”]+”', g)) >= 2 for g in m.group(1).split(', ill. '))
    return None


def szamol_lapon_belul(ctx):
    """Szukitett, szamlalhato kozelites; a tartalmi ellentmondas maga NEM szamlalhato (l. SPEC).
    (a) 'magyarul is követhetők' + 'nem a magyar fordítás alapján' ugyanazon a lapon;
    (b) 'Hamis párhuzam nincs' + 'N%-a nem a motívumhoz tartozik' (N>0) ugyanabban a bekezdésben;
    (c) kezi proza 'két jelentést különít el' + a lap Thayer-kartyaja 'nincs számozott jelentése'."""
    hely = []
    for lap, sorok in ctx['lapok'].items():
        # D23 M3 (DT-F241t): a 'motivum helyein ... a teljes Karoliban' alak athidalja a ket merest, nem ellentmondas
        A = [i for i, s in enumerate(sorok, 1) if re.search(r'magyarul is követhetők', s)
             and not re.search(r'a motívum helyein magyarul is követhet\w+; a teljes Károliban', s)]
        B = [i for i, s in enumerate(sorok, 1) if re.search(r'nem a magyar fordítás alapján', s)]
        # v2: csak ha az A-mondat es a B-sor ugyanarra a (heber/gorog) szocsoportra vonatkozik: a ket oldal
        # nevezett idegen szavainak metszete nem ures (az A-nal csak a 'kovetheto' tagmondat, a ';' elotti resz).
        def szavak(txt):
            return set(w for w in re.findall(r'[\u0590-\u05FF\u0370-\u03FF\u1F00-\u1FFF]+', csupasz_nfd(txt)) if len(w) > 1)

        def a_szavak(s):
            m = re.search(r'[^.]*magyarul is követhetők', s)
            seg = m.group(0) if m else s
            return szavak(seg.split('; ')[0])
        par = [(ia, ib) for ia in A for ib in B if a_szavak(sorok[ia - 1]) & szavak(sorok[ib - 1])]
        for i in sorted(set(x for p in par for x in p)):
            hely.append((lap, i, 'magyarul követhető vs nem kereshető magyarul (azonos szócsoport)', i))
        for i, s in enumerate(sorok, 1):
            m = re.search(r'\*\*Hamis párhuzam\*\* nincs\..*?(\d+)%-a nem a motívumhoz tartozik', s)
            if m and int(m.group(1)) > 0:
                hely.append((lap, i, f'hamis parhuzam nincs vs {m.group(1)}% nem a motivumhoz tartozik', i))
        # D23 vakfolt (a) (F241 fuggetlen ellenor 6. pont): a 4.14 hamis-parhuzam cimkeje/listafeje/osszegzo mondata a
        # kombinacio szoaranyahoz nem illo alakot hasznal. Tobbszavas kombinacio (a 'kulcsszavaira egyutt keres (..)'
        # valamely csoportjaban >= 2 idezett szo) + 'nem a motivum szava' / 'eredeti szo nem'; egyszavas kombinacio +
        # 'szokapcsolata nem' / 'eredeti szokapcsolat nem'.
        tobbszavas = _kombinacio_tobbszavas(sorok)
        if tobbszavas is not None:
            for i, s in enumerate(sorok, 1):
                if tobbszavas and re.search(r'az eredetiben nem a motívum szava\)|hozzá tartozó eredeti szó nem', s):
                    hely.append((lap, i, 'tobbszavas kombinacio, de a cimke/listafej egyetlen szo alakjat hasznalja (nem a motivum szava / eredeti szo nem)', i))
                elif not tobbszavas and re.search(r'a motívum szókapcsolata nem|eredeti szókapcsolat nem', s):
                    hely.append((lap, i, 'egyszavas kombinacio, de a mondat szokapcsolat alakot hasznal (szokapcsolata nem)', i))
        szamozatlan = any('nincs számozott jelentése' in s for s in sorok)
        if szamozatlan:
            for i, s in enumerate(sorok, 1):
                if re.search(r'Újszövetségben a szótár (két|három|négy) jelentést különít el', s):
                    hely.append((lap, i, 'proza: szotar tobb jelentest kulonit el vs szamozatlan Thayer-szocikk', i))
    return {'tabla': None, 'lap': hely}


# ---------------------------------------------------------------- 5. KATEGORIA-NEM-LEXEMA-ELLENTMOND
def szamol_kategoria(ctx):
    """(a) a 3. szakasz egy sora 'a W szava áll bennük, de a lánc egyik szava sem', a W viszont a 4. szakasz
    'Héber szavak:' fejlecenek szavai kozott van; (b) a 3. szakasz 'Más szó áll ... nem a motívum lexémája' cimkeju
    soraban az indok a motivum szopárjának mindket tagját nevezi (adat/motivumok.tsv negativ_kriterium)."""
    hely = []
    for lap, sorok in ctx['lapok'].items():
        sz = szakaszok(sorok)
        lanc = set()
        for s in sorok:
            m = re.match(r'^### Héber szavak: (.*)$', s)
            if m:
                for w in re.findall(r'(\S+) \([^)]*\)', m.group(1)):
                    lanc.add(csupasz(w))
        parok = ctx['parok'].get(lap + '-001', [])
        lanc_allito, latott_tabla = {}, set()
        for i, s in enumerate(sorok, 1):
            mt = re.match(r'^\| ([^|]+?) \| \d+ \| (A lánc szava áll a versben[^|]*) \|', s)
            if sz[i - 1] == 3 and mt:
                lanc_allito[mt.group(1).strip()] = i
        for i, s in enumerate(sorok, 1):
            if sz[i - 1] != 3 or not s.startswith('|'):
                continue
            m = re.search(r'az?\s+(\S+) \([^)]*\) szava áll bennük, de a lánc egyik szava sem', s)
            # D23 K3 (DT-F241t): csak a 'mas szo, nem a motivum lexemaja' cimkeju sor ellentmondas
            if m and csupasz(m.group(1)) in lanc and 'Más szó áll a versben, nem a motívum lexémája' in s:
                hely.append((lap, i, f'{m.group(1)}: nem lanc-szo a 3.-ban, de a 4. szakasz szavai kozott', i))
                continue
            # D23 vakfolt (b): a sor 'szava áll bennük, de a lánc egyik szava sem', de a kategoria leirasa a kategoria-tablaban
            # azt allitja, hogy 'A lánc szava áll a versben'
            if m and 'Más szó áll a versben, nem a motívum lexémája' not in s:
                cimke = re.match(r'^\| [^|]+ \| [^|]+ \| ([^|:]+?):', s)
                if cimke and cimke.group(1).strip() in lanc_allito:
                    hely.append((lap, i, f'{m.group(1)}: a sor szerint nem lanc-szo, de a kategoria leirasa szerint a lanc szava all a versben', i))
                    if lanc_allito[cimke.group(1).strip()] not in latott_tabla:
                        latott_tabla.add(lanc_allito[cimke.group(1).strip()])
                        hely.append((lap, lanc_allito[cimke.group(1).strip()], 'kategoria-tabla: A lanc szava all a versben, de sorai szerint a lanc egyik szava sem', lanc_allito[cimke.group(1).strip()]))
            if 'Más szó áll a versben, nem a motívum lexémája' in s:
                low = s.lower()
                for p in parok:
                    if all(w in low for w in p) and 'együtt áll' in low:
                        hely.append((lap, i, 'Mas szo-cimke, de az indok a motivum szoparjat nevezi: ' + '+'.join(p), i))
                        break
    return {'tabla': None, 'lap': hely}


# ---------------------------------------------------------------- 6. UNIVERZALIS-ALLITAS-SABLON
UNIV_FUNKCIO = re.compile(r'\bminden\b[^;—.]{0,30}\b(későbbi|más|többi)\b[^;—.]{0,30}\b(erre|ezen|ez)\b')


def szamol_univerzalis(ctx):
    hely, tabla = [], []
    # (a) adat: funkcio-szoveg univerzalis kizarolagossagi allitassal
    for r in ctx['elofordulas']:
        if UNIV_FUNKCIO.search(r[4]):
            tabla.append(f'{r[0]} {r[1]}')
    for lap, sorok in ctx['lapok'].items():
        az = lap + '-001'
        for i, s in enumerate(sorok, 1):
            m = re.match(r'^Funkció: (.*)$', s)
            if m and UNIV_FUNKCIO.search(m.group(1)):
                hely.append((lap, i, 'funkcio: univerzalis allitas', i))
        # (b) ookori fordito-tabla: 'azon versek, amelyekben a kulcsszo a heber szovegben all' + hianyzo vers a sorbol
        # D23 M5 (DT-F241t): a 'motivum helyei' bevezeto csak a motivum helyeit allitja
        bevezeto = [i for i, s in enumerate(sorok, 1) if 'a kulcsszó a héber szövegben áll' in s
                    and 'A vizsgált versek a motívum helyei' not in s]
        sorhibas = []
        if bevezeto and ctx['tahot'] is not None:
            strongs = {}
            for s in sorok:
                m = re.match(r'^##### (H\d{4}) — (\S+) ', s)
                if m:
                    strongs[csupasz(m.group(2))] = m.group(1)
            for i, s in enumerate(sorok, 1):
                m = re.match(r'^\| (\S+) \([^)]+\) — [^<|]*<br>([0-9:, \-]+) \|', s)
                if not m or csupasz(m.group(1)) not in strongs:
                    continue
                listazott = set()
                for v in re.findall(r'(\d+):(\d+)', m.group(2)):
                    listazott.add('1Móz %s:%s' % v)
                ven = set(h for h in ctx['tahot'].get(strongs[csupasz(m.group(1))], ())
                          if re.match(r'^1Móz ([3-9]):', h))
                if ven - listazott:
                    sorhibas.append((i, sorted(ven - listazott)))
            if sorhibas:
                hely.append((lap, bevezeto[0], 'bevezeto: minden vers, de %d sorbol hianyzik vers' % len(sorhibas), bevezeto[0]))
                for i, h in sorhibas:
                    hely.append((lap, i, 'sor: a heber szovegben all, de nincs a listan: ' + ', '.join(h[:4]), i))
        # (c) 'A többi szónál a szótár nem ad ilyen kapcsolatot' + egy MASIK heber szo SECE-listaja olyan gorog szot ad,
        #     amely a lap meghatarozasaban (az elso 12 sor) a motivum gorog szavakent all
        defin = '\n'.join(sorok[:12])
        for i, s in enumerate(sorok, 1):
            if 'A többi szónál a szótár nem ad ilyen kapcsolatot' in s:
                fejek = [j for j, t in enumerate(sorok, 1) if re.match(r'^\*\*H\d{4} — ', t)]
                for k, j in enumerate(fejek):
                    veg = fejek[k + 1] if k + 1 < len(fejek) else j + 80
                    blk = sorok[j:veg]
                    if any('a motívum szava' in t for t in blk):
                        continue
                    for t in blk:
                        gm = re.match(r'^\| (\S+) \| \S+ \| (G\d{4}) \|', t)
                        if gm and re.search(r'(?<!\w)' + re.escape(gm.group(1)) + r'(?!\w)', defin):
                            hely.append((lap, i, f'"a tobbi szonal nincs": {sorok[j-1][:30]} sora {gm.group(1)} {gm.group(2)}', i))
                            break
    return {'tabla': tabla, 'lap': hely}


# ---------------------------------------------------------------- 7. BDB-ROVIDITES-MAGYARAZAT
_KANTALO = re.compile('[\u0591-\u05af\u05bd\u05bf\u05c0\u05c3-\u05c5]')


def magyhangzos_nfd(s):
    """A cimszo magánhangzos alakja kantalojelek (teamim, meteg, paszek) nelkul, NFD-ben: az arami al-szocikk
    cimszava es az abbr cime magánhangzoin is elter (שֻׁם != שֵׁם), amit a mássalhangzo-váz nem lat."""
    return _KANTALO.sub('', unicodedata.normalize('NFD', s)).replace('־', '')


def szamol_bdb_rovidites(ctx):
    """Egy `<abbr class="rovidites" title="a címszó: X (t)">` cime nem annak a BDB-szocikknek a cimszavat adja,
    amelyben all (a Strong-szintu cimszo kerul az al-szocikk helyere). Arami al-szocikkben (a fejlec `· arámi`
    jelzoje) a magánhangzos alak elteresei is talalat (azonos mássalhangzokkal is mas szo)."""
    hely = []
    for lap, sorok in ctx['lapok'].items():
        fej = None  # az aktualis szocikk (kartya vagy 'A BDB-szotar NNNN. szocikke') cimszava
        fej_mag = None  # ugyanaz magánhangzosan, csak arami al-szocikkben
        for i, s in enumerate(sorok, 1):
            m = re.match(r'^##### H\d{4} — (\S+) \(', s)
            if m:
                fej = csupasz_nfd(m.group(1))
                fej_mag = None
            m = re.match(r'^\*\*A BDB-szótár \d+\. szócikke · (\S+)(?: \([^)]*\))?( · arámi)?\*\*', s)
            if m:
                fej = csupasz_nfd(m.group(1))
                fej_mag = magyhangzos_nfd(m.group(1)) if m.group(2) else None
            m = re.match(r'^\*\*A szócikk nyelvi bevezetője\.\*\* (?:[IVX]+\. )?(?:\[)?(\S+?)(?:\])? ', s)
            if m and re.match(r'[א-ת]', csupasz_nfd(m.group(1)) or ' '):
                fej = csupasz_nfd(m.group(1))
            if fej is None:
                continue
            for t in re.findall(r'title="a címszó: (\S+) \([^)]*\)"', s):
                if csupasz_nfd(t) != fej:
                    hely.append((lap, i, f'abbr cimszo {t} != szocikk cimszava {fej}', i))
                    break
                if fej_mag is not None and magyhangzos_nfd(t) != fej_mag:
                    hely.append((lap, i, f'abbr cimszo {t} != arami szocikk cimszava (magánhangzosan) {fej_mag}', i))
                    break
    return {'tabla': None, 'lap': hely}


# ---------------------------------------------------------------- 8. VERSSZAM-ELIRAS-IDEZET
BDB_KONYV = {'Gen': '1Móz', 'Exod': '2Móz', 'Ex': '2Móz', 'Lev': '3Móz', 'Num': '4Móz', 'Deut': '5Móz', 'Josh': 'Józs', 'Judg': 'Bír',
             'Ruth': 'Ruth', '1Sam': '1Sám', '2Sam': '2Sám', '1Kin': '1Kir', '2Kin': '2Kir', '1Chr': '1Krón', '2Chr': '2Krón',
             'Ezra': 'Ezsd', 'Neh': 'Neh', 'Est': 'Eszt', 'Job': 'Jób', 'Psa': 'Zsolt', 'Psalm': 'Zsolt', 'Prov': 'Péld', 'Eccl': 'Préd',
             'Song': 'Én', 'Cant': 'Én', 'Isa': 'Ézs', 'Jer': 'Jer', 'Lam': 'Sir', 'Ezek': 'Ez', 'Dan': 'Dán', 'Hosea': 'Hós',
             'Joel': 'Jóel', 'Amos': 'Ámós', 'Obad': 'Abd', 'Jonah': 'Jón', 'Micah': 'Mik', 'Nahum': 'Náh', 'Hab': 'Hab',
             'Zeph': 'Sof', 'Hag': 'Hag', 'Zech': 'Zak', 'Mal': 'Mal'}
KONYV_RX = r'\b(' + '|'.join(sorted(BDB_KONYV, key=len, reverse=True)) + r')\s+(\d+):(\d+)'


def bdb_fej_resz(szoveg):
    """A BDB-szocikk fejresze: az elso '1'-es szamozott jelentes elotti resz, legfeljebb az elso 400 karakter."""
    m = re.search(r'\s1\s+(?=[A-Za-zא-ת])', szoveg[30:])
    return szoveg[:30 + m.start()] if m else szoveg[:400]


def bdb_fej_hivatkozasok(szoveg):
    """A BDB-szocikk fejresze (az 1. szamozott jelentesig): [(konyv_hu, fejezet, vers, nyers)] a konyv nelkuli
    'C:V +' / 'C:V (n t.)' hivatkozasokra, a legutobbi nevesitett konyv szerint feloldva."""
    fej = bdb_fej_resz(szoveg)
    ki = []
    for mm in re.finditer(r'(?<![\w:])(\d{1,3}):(\d{1,3})(?:-\d+)?(?=\s*(?:\+|\(\d+\s*t))', fej):
        elozo = [x for x in re.finditer(KONYV_RX, fej[:mm.start()])]
        if not elozo or re.search(r'(?:' + '|'.join(BDB_KONYV) + r')\s*$', fej[:mm.start()]):
            continue
        ki.append((BDB_KONYV[elozo[-1].group(1)], int(mm.group(1)), int(mm.group(2)), mm.group(0)))
    return ki


def szamol_versszam(ctx):
    """Adat: a motivum-Strong BDB-szocikkenek fejresze konyv nelkuli 'C:V +' hivatkozast ad, amelyen a lexema a
    TAHOT szerint nem all (elirt vers). Lap: a lapon a hibas hivatkozas szoveg szerint szerepel-e."""
    if ctx['tahot'] is None or ctx['bdb'] is None:
        return {'tabla': None, 'lap': []}
    bajos = []
    javitott = ctx.get('bdb_javitott', {})  # B78 (adat/szotar_hu_javitas.tsv): a lapra a javitott szoveg jut
    for st in sorted(ctx['strongok']):
        sz = ctx['bdb'].get(st)
        if not sz:
            continue
        verse = ctx['tahot'].get(st, set())
        for konyv, fe, ve, nyers in bdb_fej_hivatkozasok(sz):
            # a B78-sor csak akkor veszi ki, ha a hibás alakja maga ez a könyv nélküli hivatkozás („24:11 +”); egy
            # könyvnevet is tartalmazó (pl. „Józs 4:21”) vagy más szövegű javítás nem (a független ellenőr E3-a)
            if f'{konyv} {fe}:{ve}' not in verse and not any(
                    re.fullmatch(r'\s*' + re.escape(nyers) + r'\s*\+?\s*', h) for h in javitott.get(st, ())):
                bajos.append((st, f'{konyv} {fe}:{ve}', nyers))
    hely = []
    for lap, sorok in ctx['lapok'].items():
        for st, ref, nyers in bajos:
            for i, s in enumerate(sorok, 1):
                if s.startswith('**A szócikk nyelvi bevezetője.**') and (nyers + ' +') in s.replace('‎', ''):
                    hely.append((lap, i, f'{st}: {nyers} - a lexema {ref}-ben a TAHOT szerint nem all', i))
    tabla = [f'{a} {b}' for a, b, _ in bajos]
    # F241-KU6-KIS-q: az adat/bdb_vers_jelentes.tsv orokolt fej-sorai (konyv nelkuli hivatkozas, a konyv az elozorol
    # orokolt) a B78-kivetel nelkul: a B78 a lapra jut, a koztes adatban a hibas sor all. Ugyanaz a hely egyszer.
    # (a) a TAHOT Karoli-kulcsu, ezert az egyezes a sor karoli_vers-en dol el (az mt_vers MT-szam); (b) csak a
    # szamlalo sajat BDB-fej hatokorebe eso sor szamit (a sor `poz`-ja a fejreszben all): az arami szakasz es az
    # elso '1'-es pont utani sorok nem (a 2.29 `utvonal=fej` tagabb a szamlalo fejreszenel).
    vj = ctx.get('vers_jelentes')
    if vj and len(vj) > 1:
        fej = {n: i for i, n in enumerate(vj[0])}
        if all(k in fej for k in ('strong', 'poz', 'nyers', 'konyv_feloldas', 'mt_vers', 'karoli_vers', 'utvonal')):
            for r in vj[1:]:
                if len(r) <= max(fej['mt_vers'], fej['karoli_vers'], fej['utvonal'], fej['konyv_feloldas'], fej['poz']):
                    continue
                st, ref, karoli, poz = r[fej['strong']], r[fej['mt_vers']], r[fej['karoli_vers']], r[fej['poz']]
                if (st not in ctx['strongok'] or r[fej['konyv_feloldas']] != 'orokolt'
                        or r[fej['utvonal']] != 'fej' or not karoli or not poz.isdigit()):
                    continue
                sz = ctx['bdb'].get(st)
                if not sz:
                    continue
                fejresz = bdb_fej_resz(sz)
                # (b) a szamlalo sajat BDB-fej hatokore: a sor pozicioja a fejreszben all-e; ha a poz a szovegben nem
                # all (a sor nem ehhez a szoveghez tartozik), a nyers hivatkozas fejreszbeli elofordulasa dont
                if int(poz) < len(sz):
                    if int(poz) >= len(fejresz):
                        continue
                elif r[fej['nyers']] not in fejresz:
                    continue
                if karoli not in ctx['tahot'].get(st, set()) and f'{st} {ref}' not in tabla:   # (a) Karoli-kulcs
                    tabla.append(f'{st} {ref}')
    return {'tabla': tabla, 'lap': hely}


_MEGJEGYZES_RX = re.compile(r'<!--.*?-->')


def szamol_motivum_hiv(ctx):
    """Lap: mas motivum azonositoja link nelkul a lap sorain (a lapgen/motivum_id.talalatok logikaja: a `#` cimsor es a
    HTML-megjegyzes kimarad, a lap sajat `<LAP>-001` azonositoja nem talalat). Adat-oldala nincs."""
    hely = []
    for lap, sorok in ctx['lapok'].items():
        sajat = lap + '-001'
        for i, sor in enumerate(sorok, 1):
            if sor.lstrip().startswith('#'):
                continue
            megjegyzes = [(m.start(), m.end()) for m in _MEGJEGYZES_RX.finditer(sor)]
            for m in olvasoi_kapu.MOTIVUM_ID.finditer(sor):
                if m.group(1) == sajat or any(a <= m.start() < b for a, b in megjegyzes):
                    continue
                hely.append((lap, i, 'mas motivum azonositoja: ' + sor[max(0, m.start() - 40):m.end() + 20], i))
    return {'tabla': None, 'lap': hely}


SZAMLALOK = [
    ('SZAKASZLISTA-HIANY', szamol_szakaszlista),
    ('HELYSZAM-ESETSZAM-EGYEZES', szamol_helyszam),
    ('FUNKCIO-BEZART-MELYSEG', szamol_funkcio),
    ('LAPON-BELUL-ELLENTMOND', szamol_lapon_belul),
    ('KATEGORIA-NEM-LEXEMA-ELLENTMOND', szamol_kategoria),
    ('UNIVERZALIS-ALLITAS-SABLON', szamol_univerzalis),
    ('BDB-ROVIDITES-MAGYARAZAT', szamol_bdb_rovidites),
    ('VERSSZAM-ELIRAS-IDEZET', szamol_versszam),
    ('MOTIVUM-HIV-AZONOSITO', szamol_motivum_hiv),
]


# ---------------------------------------------------------------- kontextus
def betolt(repo, elonezet, lapok):
    ctx = {'lapok': {}, 'elofordulas': [], 'parok': {}, 'tahot': None, 'bdb': None, 'strongok': set(), 'bdb_javitott': {},
           'vers_jelentes': None}
    for l in lapok:
        s = lap_sorok(elonezet, l)
        if s is not None:
            ctx['lapok'][l] = s
    ef = os.path.join(repo, 'adat', 'elofordulasok.tsv')
    if os.path.exists(ef):
        rows = tsv(ef)[1:]
        ctx['elofordulas'] = [r for r in rows if len(r) > 6 and r[0].replace('-001', '') in lapok]
        for r in rows:
            if r[0].replace('-001', '') in lapok:
                ctx['strongok'].update(re.findall(r'H\d{4}', r[6]))
    mf = os.path.join(repo, 'adat', 'motivumok.tsv')
    if os.path.exists(mf):
        rows = tsv(mf)
        for r in rows[1:]:
            nk = r[9] if len(r) > 9 else ''
            m = re.search(r'szópárja áll \(([^)]*)\)', nk)
            if m:
                ctx['parok'][r[0]] = [[w.strip().lower() for w in re.split(r' és ', p)] for p in m.group(1).split(';')]
    jf = os.path.join(repo, 'adat', 'szotar_hu_javitas.tsv')
    if os.path.exists(jf):
        ctx['bdb_javitott'] = {}
        for r in tsv(jf):
            if len(r) > 3 and r[0] == 'BDB':
                ctx['bdb_javitott'].setdefault(r[1], []).append(r[3])
    tf = os.path.join(repo, 'konkordancia', 'TAHOT_kivonat.tsv')
    if os.path.exists(tf):
        idx = {}
        for r in tsv(tf)[1:]:
            if len(r) > 1:
                for st in re.findall(r'H\d{4}', r[1]):
                    idx.setdefault(st, set()).add(r[0])
        ctx['tahot'] = idx
    bf = os.path.join(repo, 'konkordancia', 'BDB_teljes_unabridged.tsv')
    if os.path.exists(bf):
        ctx['bdb'] = {r[0]: r[2] for r in tsv(bf)[1:] if len(r) > 2}
    # F241-KU6-KIS-q: a koztes adat orokolt sorai (a fejben alló, konyv nelkuli hivatkozasok tablaja)
    vf = os.path.join(repo, 'adat', 'bdb_vers_jelentes.tsv')
    if os.path.exists(vf):
        ctx['vers_jelentes'] = tsv(vf)
    return ctx


GYOKER = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


def osszes_lap(elonezet):
    """Az elonezet minden *-001_TUDOMANYOS.md lapjanak rovid neve (a '-001' nelkul)."""
    nevek = set()
    for d in (os.path.join(elonezet, 'lexikon'), elonezet):
        if os.path.isdir(d):
            nevek.update(f[:-len('-001_TUDOMANYOS.md')] for f in os.listdir(d) if f.endswith('-001_TUDOMANYOS.md'))
    return sorted(nevek)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=GYOKER)
    ap.add_argument('--elonezet', default=ALAP_ELONEZET)
    ap.add_argument('--lapok', default=','.join(LAPOK))
    ap.add_argument('--ok', choices=[k for k, _ in SZAMLALOK])
    ap.add_argument('--reszlet', action='store_true')
    ap.add_argument('--json')
    a = ap.parse_args(argv)
    a.elonezet = os.path.expanduser(a.elonezet)
    if not os.path.isdir(a.elonezet):
        print(f'HIBA: az elonezet-konyvtar hianyzik: {a.elonezet} (generald: python eszkozok/lapgen_gyors_proba.py)', file=sys.stderr)
        sys.exit(2)
    lapok = osszes_lap(a.elonezet) if a.lapok == 'mind' else a.lapok.split(',')
    ctx = betolt(a.repo, a.elonezet, lapok)
    hianyzik = [l for l in lapok if l not in ctx['lapok']] if lapok else ['(nincs lap)']
    if hianyzik:
        print(f'HIBA: hianyzo lap az elonezetben ({a.elonezet}): {", ".join(hianyzik)} (lexikon/<ID>-001_TUDOMANYOS.md)', file=sys.stderr)
        sys.exit(2)
    out, ossz = {}, 0
    for ok, fn in SZAMLALOK:
        if a.ok and a.ok != ok:
            continue
        r = fn(ctx)
        out[ok] = r
        tdb = '-' if r['tabla'] is None else len(r['tabla'])
        peld = ' || '.join(pelda(0, x[0], x[1], x[2]) for x in r['lap'][:3])
        vt_db = sum(1 for x in r['lap'] if len(x) > 4 and x[4] == 'igen')
        print(f'{ok}\t{tdb}\t{len(r["lap"])}\t{peld}\tverstartomany=igen:{vt_db}')
        ossz += len(r['lap']) + (0 if r['tabla'] is None else len(r['tabla']))
        if a.reszlet:
            for x in r['lap']:
                vt = x[4] if len(x) > 4 else '-'
                print(f'   {x[0]}\t{x[1]}\t{x[2][:150]}\tverstartomany={vt}')
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as f:
            json.dump({k: {'tabla': v['tabla'], 'lap': [list(x) for x in v['lap']]} for k, v in out.items()}, f, ensure_ascii=False, indent=1)
    print(f'scope=lapok {",".join(lapok)} | elonezet={os.path.basename(os.path.normpath(a.elonezet))} | forras=eszkozok/d23_szamlalok.py | ts={datetime.date.today().isoformat()}')
    print(ossz)


if __name__ == '__main__':
    main()
