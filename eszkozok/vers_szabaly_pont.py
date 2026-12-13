"""vers_szabaly_pont.py — F241-K45 (DT-F241z, 2026-12-12): a vers–jelentéspont „csak szabállyal” lépése.

A szótár (BDB) a verset nem idézi, de a jelentéspont maga a versben álló fordulatot írja le: ezt a szabály jelöli, külön
bizonyosságfajtával (`bizonyossag=szabaly`), a régi idézett hozzárendeléstől (`adat/bdb_vers_jelentes.tsv`, SEMA 2.29) elválasztva.
Kimenet: `adat/vers_szabaly_pont.tsv` (SEMA 2.94), generált; a bemenet:
  * `konkordancia/Macula_heber_*.tsv` (a szavak sorrendje, a Strong-szám, a morfológia, a Károli-vers),
  * `adat/bdb_szakaszok.tsv` (a jelentéspont szövege: a szabály csak akkor jelöl, ha a pont saját szövege idézi a fordulatot — DT914),
  * `adat/bdb_vers_jelentes.tsv` (csak az `idezett`/`egyezik` oszlophoz: a szótár idézi-e a verset, és ugyanabba a pontba-e),
  * `adat/vers_nyelvtani_lista.tsv` (SEMA 2.94: a pānîm elöljárós összetételeinek szerepe és glosszája).

A szabályok (DT-F241z):
  nyelvtani_panim  H6440 status constructusban (vagy szuffixummal), közvetlenül elöljáró után: lifnê (לְ), millifnê (מִן+לְ),
                   mipnê (מִן), ʿal-pnê (az előző szó עַל), mēʿal-pnê (מִן+עַל). Szerep + glossza, NEM jelentéspont.
  yhwh_elohim      H3068, a következő szó אֱלֹהִים + szuffixum (BDB H3068 II.1.a–h: a pont maga a fordulat).
  yhwh_ani         H3068, az előző szó אֲנִי (BDB H3068 II.2: „the phrase יהוה אֲנִי”).
  yhwh_cebaot      H6635 צְבָאוֹת a H3068 után (BDB H6635 4.c); utána אֱלֹהֵי … vagy יהוה אֱלֹהֵי (הַ)צְּבָאוֹת: 4.b / 4.a.
  (yhwh_malak       NEM jelöl: a BDB a מַלְאַךְ יהוה-t a 2. és a 3. pontban is idézi; mért egyezés 70,2%.)
  wayhi            H1961 וַיְהִי, a következő szó időhatározó (BDB H1961 Qal I.2.a: „וַיְהִי and it came to pass”, α–κ).
Egy szabály csak akkor él, ha a jelentéspont szövegében a fordulat kulcsszava áll (`BIZONYITEK`); különben a futás megáll.

Használat:
  python eszkozok/vers_szabaly_pont.py --ts 2026-12-12          # a tábla írása
  python eszkozok/vers_szabaly_pont.py --ellenoriz              # bájtra azonos-e a mai bemenetből (a fájl ts-ével)
  python eszkozok/vers_szabaly_pont.py --meres                  # a plusz-felmérés mércéje előtte/utána (csak olvas)
TSV: `split('\\t')` / `'\\t'.join()`, a `csv` modul nélkül.
"""
import argparse
import glob
import hashlib
import os
import re
import sys
from collections import Counter, defaultdict

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KI = os.path.join(ROOT, 'adat', 'vers_szabaly_pont.tsv')
LISTA = os.path.join(ROOT, 'adat', 'vers_nyelvtani_lista.tsv')
SZAKASZOK = os.path.join(ROOT, 'adat', 'bdb_szakaszok.tsv')
VJ = os.path.join(ROOT, 'adat', 'bdb_vers_jelentes.tsv')
MACULA = os.path.join(ROOT, 'konkordancia', 'Macula_heber_*.tsv')

FEJ = ('nyelv', 'strong', 'karoli_vers', 'token', 'alak', 'szabaly', 'valtozat', 'szerep', 'glossza', 'pont_sorszam', 'szakasz',
       'resz', 'utvonal', 'bizonyitek', 'idezett', 'egyezik', 'bizonyossag', 'proveniencia')

# A szabályok jelentéspontjai: (strong, a bdb_szakaszok sorszáma) → a pont szövegében kötelező kulcsszó(k) (mássalhangzós alak).
# A YHWH a BDB-ben ׳י rövidítéssel is áll: a `YHWH` jel ezt és a teljes alakot is elfogadja.
YHWH = 'YHWH'
ELOHIM_PONT = {  # a H0430 mássalhangzós alakja, a magánhangzó a ה után (None: mindegy) → (sorszám, kulcsszó)
    ('אלהיך', 'segol'): 8, ('אלהיכם', None): 9, ('אלהינו', None): 10, ('אלהיהם', None): 11, ('אלהיו', None): 12,
    ('אלהי', 'patah'): 13, ('אלהיך', 'patah'): 14, ('אלהים', None): 15,
}
BIZONYITEK = {
    ('H3068', 8): ('אלהיך',), ('H3068', 9): ('אלהיכם',), ('H3068', 10): ('אלהינו',), ('H3068', 11): ('אלהיהם',),
    ('H3068', 12): ('אלהיו',), ('H3068', 13): ('אלהי',), ('H3068', 14): ('אלהיך',), ('H3068', 15): ('אלהים',),
    ('H3068', 16): ('אני', YHWH),
    ('H6635', 13): ('הצבאות', 'אלהי', YHWH), ('H6635', 14): ('צבאות', 'אלהי', YHWH), ('H6635', 15): ('צבאות', YHWH),
    ('H1961', 7): ('ויהי',),
}
# wayhî: az időhatározó főnevek (BDB H1961 I.2.a γ, ε, ζ: בֹּקֶר, יוֹם, …; מִקֵּץ, מִמָּחֳרָת, מֵאָז, מִיָּמִים)
IDO_FONEV = {'H3117', 'H1242', 'H6153', 'H6256', 'H8141', 'H2320', 'H3915', 'H4283', 'H7093', 'H7097', 'H6106', 'H0227'}
IDO_ELOLJARO = {'ב', 'כ', 'ל', 'מן'}   # mássalhangzós lemma (a pontozás kódpont-sorrendje forrásonként eltér)
IDO_SZO = {'H0310': 'iota', 'H3588': 'theta', 'H5704': 'kappa'}   # אַחֲרֵי/אַחַר, כִּי, עַד

_PONT = re.compile(r'[֑-ׇ]')
_HEBER_SZO = re.compile(r'[א-ת]+')


def mgh(s):
    """Mássalhangzós alak: a magánhangzó- és kantillációs jelek, a maqaf és a nem héber jelek nélkül."""
    return ''.join(_HEBER_SZO.findall(_PONT.sub('', s or '')))


def hash12(utak):
    h = hashlib.sha256()
    for u in utak:
        with open(u, 'rb') as f:
            h.update(f.read().replace(b'\r\n', b'\n'))   # a sorvég-konverzió (autocrlf) ne változtassa a hash-t
    return h.hexdigest()[:12]


def sorok(ut):
    fej = None
    with open(ut, encoding='utf-8') as f:
        for s in f:
            s = s.rstrip('\n').rstrip('\r')
            if not s or s.startswith('#'):
                continue
            m = s.split('\t')
            if fej is None:
                fej = m
                continue
            yield dict(zip(fej, m + [''] * (len(fej) - len(m))))


# --------------------------------------------------------------------------------------------------------------------------------
# bemenet
# --------------------------------------------------------------------------------------------------------------------------------
def macula_versek(utak):
    """[(mt_vers, [szó])] fájl- és szósorrendben; a szó: {'ref', 'karoli', 'reszek': [Macula-sor]}. A Károli-vers nélküli sor
    (`javaslat:nincs_karoli_vers`) a szóban marad (a szomszédság miatt), de jelölni nem lehet."""
    versek = []
    for ut in utak:
        akt, szavak, szo = None, [], None
        for r in sorok(ut):
            mt = r['ref'].split('!')[0]
            if mt != akt:
                if akt is not None:
                    versek.append((akt, szavak))
                akt, szavak, szo = mt, [], None
            if szo is None or szo['ref'] != r['ref']:
                szo = {'ref': r['ref'], 'reszek': []}
                szavak.append(szo)
            szo['reszek'].append(r)
        if akt is not None:
            versek.append((akt, szavak))
    return versek


def strongok(szo):
    return {r['strong'] for r in szo['reszek'] if r['strong']}


def sor_index(szo, strong):
    for i, r in enumerate(szo['reszek']):
        if r['strong'] == strong:
            return i
    return None


def teljes_alak(szo):
    return ''.join(r['szo'] for r in szo['reszek'])


def ho_maganhangzo(sor):
    """A ה utáni magánhangzó neve az alakban (segol / patah / tsere / egyéb)."""
    m = re.search('ה([֑-ׇ]*)', sor['szo'])
    jelek = m.group(1) if m else ''
    for kod, nev in (('ֶ', 'segol'), ('ַ', 'patah'), ('ֵ', 'tsere')):
        if kod in jelek:
            return nev
    return 'egyeb'


def szuffixumos_mgh(szo, i):
    """A szó i. sorának mássalhangzós alakja a mögötte álló szuffixum-sorokkal (`morf` S…)."""
    t = mgh(szo['reszek'][i]['szo'])
    for r in szo['reszek'][i + 1:]:
        if r['morf'].startswith('S'):
            t += mgh(r['szo'])
        else:
            break
    return t


def pontok_betolt(ut=SZAKASZOK):
    """{(strong, sorszam): {'szakasz', 'resz', 'utvonal', 'szoveg'}} a szabályok pontjaira."""
    kell = {k for k in BIZONYITEK}
    ki = {}
    for r in sorok(ut):
        k = (r['strong'], int(r['sorszam']) if r['sorszam'].isdigit() else -1)
        if k in kell:
            ki[k] = {'szakasz': r['szakasz'], 'resz': r['resz'], 'utvonal': vj_utvonal(r['utvonal']), 'szoveg': r['szoveg']}
    return ki


def vj_utvonal(u):
    """A szakasztábla útvonala (`-/4/c`, `-/3/-`, `Qal/2/a`) a vers–jelentés tábla alakjában (`-/4/c`, `-/3`, `Qal/2/a`)."""
    while u.endswith('/-') and u.count('/') > 1:
        u = u[:-2]
    return u


def bizonyitek_ellenoriz(pontok):
    """DT914: minden szabálypont szövege idézi a fordulat kulcsszavát; ha nem, a futás megáll (nem jelölünk idézet nélkül)."""
    hiba = []
    for k, szavak in BIZONYITEK.items():
        p = pontok.get(k)
        if not p:
            hiba.append('%s %d: a pont hiányzik a szakasztáblából' % k)
            continue
        szoveg = p['szoveg']
        tokenek = set(_HEBER_SZO.findall(_PONT.sub('', szoveg)))
        for sz in szavak:
            if sz == YHWH:
                if not ('יהוה' in tokenek or re.search('[׳\']י|י[׳\']', szoveg)):
                    hiba.append('%s %d: a pont szövegében nincs YHWH (יהוה / ׳י)' % k)
            elif sz not in tokenek:
                hiba.append('%s %d: a pont szövegében nincs %s' % (k[0], k[1], sz))
    if hiba:
        raise SystemExit('A szabály bizonyítéka hiányzik (DT914):\n  ' + '\n  '.join(hiba))


def vj_betolt(ut=VJ):
    """{(strong, karoli_vers): [(bizonyossag, resz, utvonal)]} a nem szűrt, jelentéspontra feloldott sorokból."""
    ki = defaultdict(list)
    for r in sorok(ut):
        if r['szurt'] == '0' and r['karoli_vers']:
            ki[(r['strong'], r['karoli_vers'])].append((r['bizonyossag'], r['resz'], r['utvonal']))
    return ki


def lista_betolt(ut=LISTA):
    return list(sorok(ut))


# --------------------------------------------------------------------------------------------------------------------------------
# a szabályok
# --------------------------------------------------------------------------------------------------------------------------------
def panim_valtozat(szavak, j):
    """A j. szó H6440-sorának elöljárós összetétele (lifne / millifne / mipne / alpne / mealpne), vagy None."""
    szo = szavak[j]
    i = sor_index(szo, 'H6440')
    r = szo['reszek'][i]
    if not r['morf'].endswith('c'):
        return None                 # status absolutus (לְפָנִים „azelőtt”, מִפָּנִים): nem az elöljárós szerkezet
    elozo = szo['reszek'][:i]
    if elozo and elozo[-1]['morf'].startswith('R'):
        lem = mgh(elozo[-1]['lemma'])
        if lem == 'ל':
            return 'millifne' if len(elozo) > 1 and mgh(elozo[-2]['lemma']) == 'מן' else 'lifne'
        if lem == 'מן':
            return 'mipne'
        return None                 # בִּפְנֵי, כִּפְנֵי: nem tartozik a döntés listájába
    if not elozo and j > 0:
        e = szavak[j - 1]['reszek']
        if e and e[-1]['strong'] == 'H5921':
            return 'mealpne' if len(e) > 1 and mgh(e[-2]['lemma']) == 'מן' else 'alpne'
    return None


def wayhi_ido(szavak, j):
    """A וַיְהִי utáni szó időhatározó-e (BDB H1961 I.2.a α–κ); a fajta neve vagy None."""
    if j + 1 >= len(szavak):
        return None
    k = szavak[j + 1]['reszek']
    st = [r['strong'] for r in k]
    for s, nev in IDO_SZO.items():
        if s in st:
            return nev
    if k[0]['morf'].startswith('R') and mgh(k[0]['lemma']) in IDO_ELOLJARO:
        if mgh(k[0]['lemma']) == 'כ' and any(r['strong'] == 'H0834' for r in k[1:]):
            return 'eta'            # כַּאֲשֶׁר
        for r in k[1:]:
            if r['morf'].startswith('T') or r['morf'].startswith('R'):
                continue            # névelő, második elöljáró (מִלִּפְנֵי-féle)
            if r['morf'].startswith('V') and len(r['morf']) > 2 and r['morf'][2] == 'c':
                return 'alpha_beta'  # elöljáró + infinitivus constructus
            if r['strong'] in IDO_FONEV:
                return 'gamma_zeta'  # elöljáró + időt jelentő főnév
            return None
    return None


def jelol(versek, pontok, lista):
    """A szabálysorok (dict-ek, `FEJ` kulcsokkal, `idezett`/`egyezik`/`proveniencia` nélkül)."""
    panim = {r['valtozat']: r for r in lista if r['strong'] == 'H6440' and r['valtozat']}
    ki = []

    def sor(szo, strong, szabaly, valtozat='', pont=None, bizonyitek=''):
        r = next(x for x in szo['reszek'] if x['strong'] == strong)
        d = {'nyelv': 'H', 'strong': strong, 'karoli_vers': r['karoli'], 'token': r['xml_id'], 'alak': teljes_alak(szo),
             'szabaly': szabaly, 'valtozat': valtozat, 'szerep': '', 'glossza': '', 'pont_sorszam': '', 'szakasz': '', 'resz': '',
             'utvonal': '', 'bizonyitek': bizonyitek}
        if pont:
            p = pontok[pont]
            d.update({'pont_sorszam': str(pont[1]), 'szakasz': p['szakasz'], 'resz': p['resz'], 'utvonal': p['utvonal']})
        if r['karoli']:
            ki.append(d)
        return d

    for _, szavak in versek:
        for j, szo in enumerate(szavak):
            st = strongok(szo)
            if 'H6440' in st:
                v = panim_valtozat(szavak, j)
                if v:
                    d = sor(szo, 'H6440', 'nyelvtani_panim', v)
                    d.update({'szerep': panim[v]['szerep'], 'glossza': panim[v]['glossza']})
            if 'H3068' in st:
                ani = j > 0 and 'H0589' in strongok(szavak[j - 1])
                # אֲנִי יהוה אֱלֹהֵיכֶם: a BDB a II.2-be sorolja (a mért eltérés 29 idézett versben), nem a II.1-be
                # יהוה אֱלֹהִים צְבָאוֹת („YHWH Elohim Cebaót”, Zsolt 59:6, 80:5, 80:20, 84:9): a BDB a H6635 4.c-ben idézi, nem a H3068 II.1.h-ban
                # (a vak minta hibája, seed=213; az integrátor döntése 2026-12-13): a H0430 után közvetlenül H6635 álló sor nem jelölt
                cebaot_kovet = j + 2 < len(szavak) and 'H6635' in strongok(szavak[j + 2])
                if not ani and not cebaot_kovet and j + 1 < len(szavak) and 'H0430' in strongok(szavak[j + 1]):
                    n = szavak[j + 1]
                    i = sor_index(n, 'H0430')
                    alak = szuffixumos_mgh(n, i)
                    mh = ho_maganhangzo(n['reszek'][i])
                    pont = ELOHIM_PONT.get((alak, mh)) or ELOHIM_PONT.get((alak, None))
                    if pont:
                        sor(szo, 'H3068', 'yhwh_elohim', pont=('H3068', pont), bizonyitek=alak)
                if ani:
                    sor(szo, 'H3068', 'yhwh_ani', pont=('H3068', 16), bizonyitek='אני יהוה')
            if 'H6635' in st:
                i = sor_index(szo, 'H6635')
                alak = mgh(szo['reszek'][i]['szo'])
                if alak in ('צבאות', 'צבאת'):
                    nevelo = any(r['morf'].startswith('Td') for r in szo['reszek'][:i])
                    utana_elohe = j + 1 < len(szavak) and 'H0430' in strongok(szavak[j + 1]) and szuffixumos_mgh(
                        szavak[j + 1], sor_index(szavak[j + 1], 'H0430')) == 'אלהי'
                    if j > 0 and 'H3068' in strongok(szavak[j - 1]) and utana_elohe:
                        # יהוה צְבָאוֹת אֱלֹהֵי יִשְׂרָאֵל: a BDB a 4.b-be sorolja (a pont idézi: „׳י יִשְׂרָאֵל אֱלֹהֵי צְבָאֹת”)
                        sor(szo, 'H6635', 'yhwh_cebaot', pont=('H6635', 14), bizonyitek='יהוה צבאות אלהי')
                    elif j > 0 and 'H3068' in strongok(szavak[j - 1]):
                        sor(szo, 'H6635', 'yhwh_cebaot', pont=('H6635', 15), bizonyitek='יהוה צבאות')
                    elif j > 1 and 'H0430' in strongok(szavak[j - 1]) and 'H3068' in strongok(szavak[j - 2]):
                        e = szavak[j - 1]
                        if szuffixumos_mgh(e, sor_index(e, 'H0430')) == 'אלהי':
                            sor(szo, 'H6635', 'yhwh_cebaot', pont=('H6635', 13 if nevelo else 14),
                                bizonyitek='יהוה אלהי הצבאות' if nevelo else 'יהוה אלהי צבאות')
            # yhwh_malak (H4397 מַלְאַךְ יהוה → 3.): NEM jelöl. A BDB a fordulatot a 2. pontban is idézi (2Kir 1:3, 15), a mért
            # egyezés az idézett verseken 40/57 = 70,2% (F241-K45): a fordulat nem elég a ponthoz (DT914).
            if 'H1961' in st:
                r = szo['reszek'][sor_index(szo, 'H1961')]
                if r['morf'].startswith('Vqw3ms') and mgh(teljes_alak(szo)) == 'ויהי':
                    ido = wayhi_ido(szavak, j)
                    if ido:
                        sor(szo, 'H1961', 'wayhi', valtozat=ido, pont=('H1961', 7), bizonyitek='ויהי')
    return ki


def egyezes(d, vj):
    """(idezett, egyezik): a szótár idézi-e a verset ennél a Strongnál (biztos / ketes / nem), és ha igen, ugyanabba a pontba-e.
    A nyelvtani sornál az egyezés: a pānîm II. része (az elöljárós összetételek) — a szerep ott sem jelentéspont."""
    idez = vj.get((d['strong'], d['karoli_vers'])) or []
    pontos = [x for x in idez if x[2] not in ('fej', 'tagolatlan')]
    if not pontos:
        return 'nem', ''
    biz = 'biztos' if any(x[0] == 'biztos' for x in pontos) else 'ketes'
    if d['szabaly'] == 'nyelvtani_panim':
        ok = any(x[1] == 'II' for x in pontos)
    else:
        ok = any(x[1] == d['resz'] and (x[2] == d['utvonal'] or x[2].startswith(d['utvonal'] + '/')) for x in pontos)
    return biz, 'igen' if ok else 'nem'


def masik_elofordulas(sorlista, vj):
    """Ha a sor pontja nem egyezik az idézettel, de ugyanabban a versben ugyanennél a Strongnál egy másik szabálysor pontja igen,
    a szótár a vers másik előfordulását idézi: `egyezik=masik` (nem ellentmondás)."""
    pontjai = defaultdict(set)
    for d in sorlista:
        pontjai[(d['strong'], d['karoli_vers'])].add((d['resz'], d['utvonal']))
    for d in sorlista:
        if d['egyezik'] == 'nem' and d['szabaly'] != 'nyelvtani_panim':
            idez = {(x[1], x[2]) for x in vj.get((d['strong'], d['karoli_vers'])) or []}
            if (pontjai[(d['strong'], d['karoli_vers'])] - {(d['resz'], d['utvonal'])}) & idez:
                d['egyezik'] = 'masik'


def general(ts, macula_utak=None):
    macula_utak = macula_utak or sorted(glob.glob(MACULA))
    pontok = pontok_betolt()
    bizonyitek_ellenoriz(pontok)
    lista = lista_betolt()
    vj = vj_betolt()
    sorlista = jelol(macula_versek(macula_utak), pontok, lista)
    for d in sorlista:
        d['idezett'], d['egyezik'] = egyezes(d, vj)
    masik_elofordulas(sorlista, vj)
    for d in sorlista:
        d['bizonyossag'] = 'szabaly'
        d['proveniencia'] = 'scope=%s:%s | forras=eszkozok/vers_szabaly_pont.py (Macula_heber + bdb_szakaszok) | ts=%s' % (
            d['szabaly'], d['strong'], ts)
    fej = ['# GENERÁLT: eszkozok/vers_szabaly_pont.py --ts %s — kézzel nem szerkesztendő (F241-K45, szabályréteg; séma: adat/SEMA.md 2.94).' % ts,
           '# forras: konkordancia/Macula_heber_*.tsv (%d fájl)@%s + adat/bdb_szakaszok.tsv@%s + adat/bdb_vers_jelentes.tsv@%s + '
           'adat/vers_nyelvtani_lista.tsv@%s + kód@%s' % (len(macula_utak), hash12(macula_utak), hash12([SZAKASZOK]), hash12([VJ]),
                                                        hash12([LISTA]), hash12([os.path.abspath(__file__)])),
           '# bizonyossag=szabaly: nem a szótár idézete (DT914); a jelentéspont saját szövege idézi a fordulatot (bizonyitek).',
           '\t'.join(FEJ)]
    return '\n'.join(fej + ['\t'.join(d[k] for k in FEJ) for d in sorlista]) + '\n', sorlista


def ts_fajlbol(ut=KI):
    with open(ut, encoding='utf-8') as f:
        m = re.search(r'--ts (\S+)', f.readline())
    return m.group(1) if m else None


# --------------------------------------------------------------------------------------------------------------------------------
# mérés: a plusz-felmérés mércéje (naplok/plusz_felmeres_2026-12-06/plusz_meres2.py), előtte / utána
# --------------------------------------------------------------------------------------------------------------------------------
def _norm(st, el):
    m = re.match(el + r'0*(\d+)', st or '')
    return el + m.group(1).zfill(4) if m else None


def _tokenek(ut, el, kihagy9):
    out = []
    for r in sorok(ut):
        for part in (r['Strong-szám'] or '').split('+'):
            s = _norm(part, el)
            if s and not (kihagy9 and s.startswith('H9')):
                out.append((r['Igehely'], s))
    return out


def _pontszam(ut):
    c, van = Counter(), set()
    for r in sorok(ut):
        van.add(r['strong'])
        if r['utvonal'] not in ('cim', 'fej'):
            c[r['strong']] += 1
    return c, van


def meres(sorlista=None):
    """A mérce (plusz_meres2.py): nevező a szócikkes szavak; jó = pontos (idézett) + triviális (≤1 pont) + nyelvtani + szabály."""
    if sorlista is None:
        sorlista = list(sorok(KI))
    lista = lista_betolt()
    bpont, bvan = _pontszam(SZAKASZOK)
    bidez = set((r['strong'], r['karoli_vers']) for r in sorok(VJ) if r['szurt'] == '0' and r['utvonal'] not in ('fej', 'tagolatlan'))
    tpont, tvan = _pontszam(os.path.join(ROOT, 'adat', 'thayer_szakaszok.tsv'))
    tidez = set((r['strong'], r['karoli_vers']) for r in sorok(os.path.join(ROOT, 'adat', 'thayer_vers_jelentes.tsv')) if r['utvonal'] != 'fej')
    heb = _tokenek(os.path.join(ROOT, 'konkordancia', 'TAHOT_kivonat.tsv'), 'H', True)
    gor = _tokenek(os.path.join(ROOT, 'konkordancia', 'TAGNT_kivonat.tsv'), 'G', False)
    HFUNK_REGI = {'H0853', 'H0413', 'H5921', 'H0834', 'H3588', 'H3808', 'H3605', 'H4480', 'H5973', 'H0854', 'H0518', 'H3651', 'H1571',
                  'H0408', 'H2009', 'H6440'}
    hlista = {r['strong'] for r in lista if r['nyelv'] == 'H' and not r['valtozat']}
    glista = {r['strong'] for r in lista if r['nyelv'] == 'G'}
    panim_db = Counter(d['karoli_vers'] for d in sorlista if d['szabaly'] == 'nyelvtani_panim')
    szabaly_par = defaultdict(set)
    for d in sorlista:
        if d['szabaly'] != 'nyelvtani_panim':
            szabaly_par[d['szabaly']].add((d['strong'], d['karoli_vers']))

    def szamol(tok, pontsz, van, idez, funk, panim=None, plusz=()):
        c = Counter()
        panim_maradt = Counter(panim or {})
        for v, s in tok:
            if s not in van:
                continue
            c['n'] += 1
            if s in funk:
                c['funkcio'] += 1
            elif s == 'H6440' and panim is not None and panim_maradt[v] > 0:
                panim_maradt[v] -= 1
                c['funkcio'] += 1
            elif (s, v) in idez:
                c['pontos'] += 1
            elif pontsz[s] <= 1:
                c['triv'] += 1
            elif any((s, v) in p for p in plusz):
                c['szabaly'] += 1
            else:
                c['kozelito'] += 1
        return c

    def pct(c, *mezok):
        return 100.0 * sum(c[m] for m in mezok) / c['n']

    sorok_ki = []
    h0 = szamol(heb, bpont, bvan, bidez, set())
    g0 = szamol(gor, tpont, tvan, tidez, set())
    sorok_ki.append(('előtte (idézett + triviális)', pct(h0, 'pontos', 'triv'), pct(g0, 'pontos', 'triv'), h0, g0))
    h1 = szamol(heb, bpont, bvan, bidez, HFUNK_REGI)
    g1 = szamol(gor, tpont, tvan, tidez, glista)
    sorok_ki.append(('a mérő lista (16 H, a pānîm egészen; 28 G)', pct(h1, 'pontos', 'triv', 'funkcio'), pct(g1, 'pontos', 'triv', 'funkcio'), h1, g1))
    h2 = szamol(heb, bpont, bvan, bidez, hlista, panim_db)
    sorok_ki.append(('+ (1) nyelvtani, döntés szerint (kōl; pānîm csak összetételben)', pct(h2, 'pontos', 'triv', 'funkcio'), pct(g1, 'pontos', 'triv', 'funkcio'), h2, g1))
    yh = [szabaly_par[k] for k in ('yhwh_elohim', 'yhwh_ani', 'yhwh_cebaot')]
    h3 = szamol(heb, bpont, bvan, bidez, hlista, panim_db, yh)
    sorok_ki.append(('+ (2) YHWH-fordulatok', pct(h3, 'pontos', 'triv', 'funkcio', 'szabaly'), pct(g1, 'pontos', 'triv', 'funkcio'), h3, g1))
    h4 = szamol(heb, bpont, bvan, bidez, hlista, panim_db, yh + [szabaly_par['wayhi']])
    sorok_ki.append(('+ (3) wayhî', pct(h4, 'pontos', 'triv', 'funkcio', 'szabaly'), pct(g1, 'pontos', 'triv', 'funkcio'), h4, g1))
    h5 = szamol(heb, bpont, bvan, bidez, hlista, panim_db, [szabaly_par['wayhi']])
    print('Mérce: plusz_meres2.py (nevező: szócikkes szó; jó = idézett + triviális [+ nyelvtani] [+ szabály])')
    for nev, h, g, hc, gc in sorok_ki:
        print('  %-62s héber %5.1f%%  görög %5.1f%%   (H: n=%d pontos=%d triv=%d nyelvtani=%d szabály=%d)' % (
            nev, h, g, hc['n'], hc['pontos'], hc['triv'], hc['funkcio'], hc['szabaly']))
    print('  csak a (3) wayhî a nyelvtani fölött: +%d token' % h5['szabaly'])
    print('Szabálysorok (token):', dict(Counter(d['szabaly'] for d in sorlista)))
    for sz in sorted({d['szabaly'] for d in sorlista}):
        s = [d for d in sorlista if d['szabaly'] == sz]
        idez = [d for d in s if d['idezett'] != 'nem']
        jo = sum(1 for d in idez if d['egyezik'] in ('igen', 'masik'))
        print('  %-16s %5d token; a szótár is idézi a verset: %d, ebből ugyanabba a pontba (rész; a vers másik előfordulása: %d): %d (%.1f%%); csak szabály: %d' % (
            sz, len(s), len(idez), sum(1 for d in idez if d['egyezik'] == 'masik'), jo, 100.0 * jo / len(idez) if idez else 0.0, len(s) - len(idez)))
    return sorok_ki


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--ts', help='a tábla írása ezzel a dátummal')
    g.add_argument('--ellenoriz', action='store_true', help='bájtra azonos-e a mai bemenetből')
    g.add_argument('--meres', action='store_true', help='a plusz-felmérés mércéje előtte/utána')
    a = ap.parse_args(argv)
    if a.meres:
        meres()
        return 0
    if a.ellenoriz:
        ts = ts_fajlbol()
        szoveg, _ = general(ts)
        with open(KI, encoding='utf-8', newline='') as f:
            regi = f.read()
        if regi != szoveg:
            print('ELTÉRÉS: az adat/vers_szabaly_pont.tsv nem a mai bemenetből generált alak (futtasd: --ts %s)' % ts)
            return 1
        print('RENDBEN: az adat/vers_szabaly_pont.tsv bájtra azonos (%d sor)' % (szoveg.count('\n') - 4))
        return 0
    szoveg, sorlista = general(a.ts)
    with open(KI, 'w', encoding='utf-8', newline='\n') as f:
        f.write(szoveg)
    print('kiírva: %s (%d sor) %s' % (os.path.relpath(KI, ROOT), len(sorlista), dict(Counter(d['szabaly'] for d in sorlista))))
    return 0


if __name__ == '__main__':
    sys.exit(main())
