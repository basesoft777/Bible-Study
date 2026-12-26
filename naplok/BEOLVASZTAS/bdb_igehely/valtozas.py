"""valtozas.py — a KI23.5 teljes változáslistája (F241; írás nélkül): angol cella és magyar párja, cella_hash, elavuló hash-ek.

Bemenet: szorend_osszes.tsv, igehely_osszes.tsv, betu_osszes.tsv, kotes_osszes.tsv, nevsor_kezi.tsv, a vak/kulcs3.tsv SZ7
sorai, a kézi ítéletek (itelet_kezi.tsv) és a vak minták, olvasások ítélete (vak/itelet_*.tsv). Az ítélet kulcsa tartalmi: csoport, Strong, szakasz, régi szöveg, új szöveg; ami már egyik mai sorra sem
illik, név szerint kiírva. A szkript nem ítél: a kézi vagy vak „nyitva” sor kikerül, a hiányzó ítélet nem igazolás.
Kimenet: valtozas.tsv (a beolvasztó alakjában, cellánként hátulról előre, próbán visszajátszva), nyitott.tsv, hatas.tsv."""
import collections
import difflib
import glob
import hashlib
import os
import re

from kozos import (G, ITT, atir, betu, helyek, ir, itt, kan_helyek, macula, magyar, magyar_par, nfd, pv, sha1, snum, st, strongok,
                   szakaszok, tsv)
import kozos
import csonk
import kihagyas
from ellentmondas import kulcs_adat
import bdb_szelet as B  # noqa: E402
from szorend import atomok, elemek, van, vizsgal

C = collections.Counter
# csoportdöntés a vak minta alapján (a szórend mércéje 0 hiba): a csoport minden sora nyitva
BUKOTT = {}
# csak egyenkénti olvasás `igazolt` ítéletével írható csoportok (a kapitány döntése, 2026-12-23)
OLVASANDO = ('SZSH', 'SZ160', 'SZ7')
OLVASAS = 'vak/itelet_olvasas.tsv'
# F241-D96: a szerkesztő név szerint engedett 13 egytanús igehelye (szócikkenként egy hely)
D96 = {'H0739': ('1Chr 11:26', '1Chr 11:22'), 'H0852': ('4:33', '3:33'), 'H0988': ('6:3', '6:8'), 'H1870': ('43:20', '40:20'),
       'H2167': ('131:1', '138:1'), 'H4686': ('31:8', '31:3'), 'H5311': ('Isaiah 3:30', 'Isaiah 30:30'),
       'H5568': ('Psa 119:20', 'Psa 119:120'), 'H6408': ('Neh 12:7', 'Neh 12:17'), 'H6607': ('1Kin 17:20', '1Kin 17:10'),
       'H8163': ('27:33', '27:23'), 'H8540': ('4:33', '3:33'), 'H8658': ('Ezek 1:6', 'Ezek 1:16')}
NEV = {'SZSH': 'szórend, csak a Sefaria, harmadik rend', 'SZ160': 'szórend, a kiesett 160 két tanús sora',
       'SZ7': 'szórend, már javított, de ellentmondó (egyenként olvasva)', 'KOT': 'összetapadt kötés, két tanú',
       'SZ2': 'szórend, két tanú', 'SZS': 'szórend, csak a Sefaria', 'SZV': 'szórend, csak az idézett vers',
       'IG2': 'igehely, két tanú', 'IG2H': 'igehely, két tanú, a kiírt héber szóval', 'IG2SZ': 'igehely, két tanú, szomszédos vers',
       'IG2K': 'igehely, két tanú, a két szám héber–Károli számpár',
       'IG44': 'igehely, egy tanú (D86)', 'IG44U': 'igehely, egy tanú, a D86 listáján kívül', 'KISERO': 'kísérő könyvnév (öröklés megőrzése)', 'BT2': 'betűcsere, két tanú',
       'BTS': 'betűcsere, csak a Sefaria', 'BTV': 'betűcsere, csak az idézett vers', 'KEZI': 'név szerinti hely, két tanú, kézi igazolással', 'KEZI44': 'név szerinti hely, a D86 listájáról (H3051)',
       'SZ87': 'szórend, a DT445 87 gyanús sora (tételesen)',
       'KEZIV': 'a vakfolt jelöltje, vak olvasás + vers (vakfolt_csere.tsv)'}
OKNEV = {'SZ': 'szorend', 'IG': 'igehely', 'KI': 'igehely', 'BT': 'betucsere', 'KE': 'igehely', 'KO': 'kotojel'}

# ---------------------------------------------------------------- a magyar hivatkozás párja
KONYVEK = sorted({k[0] for k in macula()}, key=len, reverse=True)
HU = re.compile(r'(?:(?<![\w])(' + '|'.join(map(re.escape, KONYVEK)) + r')\.? )?(?<![\d:])(\d+):(\d+)')
CV = re.compile(r'(?<![\d:])(\d+):(\d+)')


def hu_lista(t):
    """[(könyv, c, v, a token kezdete (a könyvnévvel), a szám kezdete, vége, kiírt?)]"""
    ki, konyv = [], None
    for m in HU.finditer(t):
        if m.group(1):
            konyv = m.group(1)
        ki.append((konyv, int(m.group(2)), int(m.group(3)), m.start(), m.start(2), m.end(), bool(m.group(1))))
    return ki


def fo_cella(strong, sorszam):
    """→ (állapot, a mérendő magyar cellák [(kulcs, jelentés, szöveg)]): a szakasz `sz<n>` cellája; ennek híján az
    összefüggő fordítás: a `teljes` cella elöl, utána a többi (részlet-) cella. Üres lista: nincs magyar."""
    sorok = magyar().get(strong, [])
    if not sorok:
        return 'nincs_magyar', []
    sajat = [x for x in sorok if x[1] == 'sz%s' % sorszam]
    if sajat:
        return ('par', sajat) if len(sajat) == 1 else ('nyitott: több magyar cella', [])
    if any(x[1].startswith('sz') for x in sorok):
        return 'nincs_magyar', []
    fo = [x for x in sorok if x[1] == 'teljes']
    if len(sorok) == 1:
        return 'par', sorok
    if len(fo) != 1:
        return 'nyitott: több magyar cella `teljes` nélkül', []
    return 'par', fo + [x for x in sorok if x[1] != 'teljes']


def magyar_hivatkozas(strong, sorszam, angol, hanyadik, regi_v, uj_v):
    """→ (állapot, [(kulcs, cella, (poz, régi, új))], [a kihagyott mellékcellák kulcsa]).
    Állapot: par | mar_jo | nincs_magyar | nyitott: ok"""
    allapot, cellak = fo_cella(strong, sorszam)
    if allapot != 'par':
        return allapot, [], []
    k, jel, hu = cellak[0]
    if jel.startswith('sz'):
        en, elt = szakaszok()[strong][sorszam]['szoveg'], 0
    else:
        en, elt = '', 0
        for n, d in szakaszok()[strong].items():
            if n == sorszam:
                elt = len(en)
            en += d['szoveg'] + '\n'
    p = elt - 1
    for _ in range(hanyadik):
        p = en.find(angol, p + 1)
    m = CV.search(angol)
    if not m:
        return 'nyitott: a hivatkozás folytatás alakú', [], []
    et = [(x.start(), (int(x.group(1)), int(x.group(2)))) for x in CV.finditer(en)]
    e = next((i for i, x in enumerate(et) if x[0] == p + m.start()), None)
    if e is None:
        return 'nyitott: az angol hely nem azonosítható', [], []
    hl = hu_lista(hu)
    par = None
    for t, a, b, c, d in difflib.SequenceMatcher(None, [x[1] for x in et], [x[1:3] for x in hl], autojunk=False).get_opcodes():
        if a <= e < b and (t == 'equal' or t == 'replace' and b - a == d - c):
            par = c + e - a
    if par is None:
        return 'nyitott: a magyar hely nem azonosítható', [], []
    h = hl[par]
    if h[:3] == tuple(uj_v):
        return 'mar_jo', [], []
    if h[1:3] != tuple(regi_v[1:]):
        return 'nyitott: a magyar más hivatkozást ír (%s)' % st((h[0] or '?',) + h[1:3]), [], []
    ki = [(k, hu, hu_csere(hu, h, uj_v))]
    kimaradt = []
    # a többi cella: ugyanaz a hivatkozás ugyanabban a hivatkozássorban (a sorok egymáshoz igazításával)
    for k2, _jel, hu2 in cellak[1:]:
        hl2 = hu_lista(hu2)
        q = next((c + par - a for a, c, n in
                  difflib.SequenceMatcher(None, [x[1:3] for x in hl], [x[1:3] for x in hl2], autojunk=False).get_matching_blocks()
                  if a <= par < a + n and n >= 2), None)
        if q is not None and hl2[q][:3] != tuple(uj_v):
            ki.append((k2, hu2, hu_csere(hu2, hl2[q], uj_v)))
        elif q is None and any(x[:3] == h[:3] for x in hl2):
            kimaradt.append(k2)
    return 'par', ki, kimaradt


def hu_csere(hu, h, uj_v):
    szam = '%d:%d' % tuple(uj_v[1:])
    if h[0] == uj_v[0]:
        return h[4], hu[h[4]:h[5]], szam
    if h[6]:
        return h[3], hu[h[3]:h[5]], uj_v[0] + ' ' + szam
    return h[4], hu[h[4]:h[5]], uj_v[0] + ' ' + szam


def magyar_szo(d):
    """A szórend- és betűcsere magyar párja, a `magyar_hivatkozas` alakjában. Több cellánál a `teljes` cella az egész
    szócikk darabszámával, a többi cella az azonos környezetű előfordulással. A keresés kanonikus egyenértékűséggel megy
    (`kan_helyek`), a csere a magyar cella saját bájtjaival (`atir`)."""
    strong, sorszam, alak, uj = d['strong'], d['sorszam'], d['regi'], d['uj']

    def csere(hu, hely):
        q, reszlet = hely
        return (q, reszlet, atir(reszlet, alak, uj))
    allapot, cellak = fo_cella(strong, sorszam)
    if not cellak or cellak[0][1].startswith('sz') or len(cellak) == 1:
        allapot, hk, hu, a, b = magyar_par(strong, sorszam, alak, d['k'], kan_helyek)
        if allapot == 'par':
            return 'par', [(hk, hu, csere(hu, kan_helyek(hu, alak)[a - 1]))], []
        if allapot == 'nincs_magyar':
            return allapot, [], []
        hu = hu or '\n'.join(x[2] for x in magyar()[strong])
    else:
        hk, _, hu = cellak[0]
        elotte = sum(len(kan_helyek(x['szoveg'], alak)) for n, x in szakaszok()[strong].items() if int(n) < int(sorszam))
        ossz = sum(len(kan_helyek(x['szoveg'], alak)) for x in szakaszok()[strong].values())
        p = kan_helyek(hu, alak)
        if p and len(p) == ossz:
            q, reszlet = p[elotte + d['k'] - 1]
            ki, kimaradt = [(hk, hu, csere(hu, (q, reszlet)))], []
            for k2, _jel, hu2 in cellak[1:]:
                r = [x for x in kan_helyek(hu2, alak)
                     if nfd(hu2[max(0, x[0] - 15):x[0]]) == nfd(hu[max(0, q - 15):q])
                     or nfd(hu2[x[0]:x[0] + len(x[1]) + 15]) == nfd(hu[q:q + len(reszlet) + 15])]
                if len(r) == 1:
                    ki.append((k2, hu2, csere(hu2, r[0])))
                elif kan_helyek(hu2, alak):
                    kimaradt.append(k2)
            return 'par', ki, kimaradt
        allapot = 'darab_elter' if p else 'alak_nincs'
    if allapot == 'alak_nincs' and kan_helyek(hu, uj):
        return 'mar_jo', [], []
    return 'nyitott: a magyar pár %s' % ('nem található' if allapot == 'alak_nincs' else 'száma eltér'), [], []


def magyar_kezi(d):
    """A kézi sor magyar cseréje(i): üres `hu_regi` = nincs magyar csere; üres `hu_uj` csak törlő cserénél (üres `uj`) áll."""
    if not d.get('hu_regi') or not d.get('hu_uj') and d.get('uj'):
        return 'nincs_magyar', [], []
    allapot, cellak = fo_cella(d['strong'], d['sorszam'])
    if allapot != 'par':
        return allapot, [], []
    ki = []
    for k, _jel, hu in cellak:
        q = kan_helyek(hu, d['hu_regi'])
        if len(q) > 1:
            return 'nyitott: a kézi magyar hely %d-szer áll' % len(q), [], []
        if q:
            ki.append((k, hu, (q[0][0], q[0][1], atir(q[0][1], d['hu_regi'], d['hu_uj']))))
    if not ki:
        return 'nyitott: a kézi magyar hely 0-szer áll', [], []
    return 'par', ki, []


def alkalmaz(t, cserek):
    for p, r, u in sorted(cserek, reverse=True):
        assert t.startswith(r, p), (p, r)
        t = t[:p] + u + t[p + len(r):]
    return t


# ---------------------------------------------------------------- ítéletek
def iteletek():
    """{(a csoport első két betűje, strong, sorszam, regi, uj): (ítélet, ok, forrás)}"""
    ki = {}
    for f in ['itelet_kezi.tsv'] + sorted(os.path.relpath(x, ITT) for x in glob.glob(ITT + '/vak/itelet_*.tsv')):
        for d in itt(f):
            ki.setdefault((d['csoport'][:2], d['strong'], d['sorszam'], d['regi'], d['uj']), []).append((d['itelet'], d['indok'], f))
    return ki


def sz7_jeloltek():
    """A már javított, de a Sefaria szerint más rendű helyek (a vak/kulcs3.tsv SZ7 sorai)."""
    for d in itt('vak/kulcs3.tsv'):
        if d['csoport'] != 'SZ7':
            continue
        r = vizsgal(d['strong'], d['sorszam'], d['regi'], ' '.join(reversed(d['regi'].split())), int(d['hanyadik']))
        vhely = r['Vhely'] if r.get('Vhely') and van(elemek(d['uj']), pv(r['Vhely']), strongok(d['strong']), 0) else ''
        t = ['SEFARIA_BDB::%s::igazol::(szint: %s)' % (r['fajl'], r['szint'])]
        if vhely:
            t.append('MACULA_HEBER::%s::igazol::(a szavak rendje)' % vhely)
        yield dict(csoport='SZ7', strong=d['strong'], sorszam=d['sorszam'], k=int(d['hanyadik']), regi=d['regi'], uj=d['uj'],
                   tanuk=' ;; '.join(t), dontes='két tanú' if vhely else 'csak Sefaria', sefaria_fajl=r['fajl'], vers_hely=vhely,
                   idezett_vers=r.get('idezett', ''), indok='a Sefaria rendje, a teljes olvasás igazolta', regi_v=None, uj_v=None)


def kot_jeloltek():
    for d in itt('kotes_osszes.tsv'):
        if d['csoport'] != 'KOT' or d['sorszam'].endswith('/szakasz_hu'):
            continue                        # a `szakasz_hu` generált tábla
        t = ['SEFARIA_BDB::%s::igazol::%s' % (d['sefaria_fajl'], d['sefaria_idezet']),
             'MACULA_HEBER::%s::igazol::%s' % (d['vers_hely'], d['vers_idezet'])]
        yield dict(d, k=int(d['hanyadik']), regi=d['mai'], tanuk=' ;; '.join(t), indok=d['dontes'], regi_v=None, uj_v=None)


# a név szerinti helyek adatfájljai; új, két tanús helyek a `kezi_potlas.tsv` sorai lehetnek (azonos oszlopokkal)
KEZI_FAJLOK = ('nevsor_kezi.tsv', 'kezi_potlas.tsv', 'vakfolt_csere.tsv')


def kezi_sorok():
    for f in KEZI_FAJLOK:
        yield from itt(f)


def jeloltek():
    """Egységes sorok: dict(csoport, strong, sorszam, k, regi, uj, tanuk, indok, regi_v, uj_v)"""
    yield from sz7_jeloltek()
    yield from kot_jeloltek()
    for d in itt('szorend_osszes.tsv'):
        if d['csoport'] == 'nyitott':
            continue
        t = []
        if d['csoport'] != 'SZV' and not (d['csoport'] == 'SZ87' and d['dontes'] == 'csak vers'):
            t.append('SEFARIA_BDB::%s::igazol::(szint: %s)' % (d['sefaria_fajl'], d['szint']))
        if d['csoport'] != 'SZS' and not (d['csoport'] == 'SZ87' and d['dontes'] == 'csak Sefaria'):
            t.append('MACULA_HEBER::%s::igazol::(a szavak rendje)' % d['vers_hely'])
        yield dict(d, k=int(d['hanyadik']), regi=d['mai'], tanuk=' ;; '.join(t), indok=d['dontes'] + ', ' + d['rend'] + ' rend',
                   regi_v=None, uj_v=None)
    for d in itt('igehely_osszes.tsv'):
        if d['csoport'] == 'nyitott' or not d['uj']:
            continue
        t = []
        if d['csoport'] == 'KISERO':
            t.append('ALAKI: a mai feloldás kiírva')
        else:
            if d['csoport'] not in ('IG44', 'IG44U'):
                t.append('SEFARIA_BDB::%s::igazol::(ugyanazon a ponton)' % d['sefaria_fajl'])
            t.append('MACULA_HEBER::%s::igazol::%s' % (d['uj_vers'], versszo(d['strong'], pv(d['uj_vers']))))
        yield dict(d, k=int(d['hanyadik']), tanuk=' ;; '.join(t), indok='%s: %s → %s' % (d['dontes'], d['regi_vers'], d['uj_vers']),
                   regi_v=pv(d['regi_vers']), uj_v=pv(d['uj_vers']))
    for d in itt('betu_osszes.tsv'):
        if d['csoport'] == 'nyitott':
            continue
        t = []
        if d['csoport'] != 'BTV':
            t.append('SEFARIA_BDB::%s::igazol::(a szócikkben)' % d['sefaria_fajl'])
        if d['csoport'] != 'BTS':
            t.append('MACULA_HEBER::%s::igazol::(a szó a versben)' % d['vers_hely'])
        yield dict(d, k=int(d['hanyadik']), regi=d['mai'], tanuk=' ;; '.join(t), indok=d['dontes'], regi_v=None, uj_v=None)
    for d in kezi_sorok():
        yield dict(d, k=int(d['hanyadik']), regi_v=None, uj_v=None)


KETTANU = ('két tanú',)


def egyesit(J, IT):
    """A szórendcserével egy helyre eső betűcsere egyetlen csere lesz (a szórend + a betű), a két csere tanúival. Egyesíteni
    csak két tanús szórendcserével lehet: két egytanús (mért) tanú két külön hibafajtára szól, a kapu egy `ok`-ot enged.
    → (a jelöltek, [(a nem egyesíthető betűcsere, ok)], a felhasznált ítéletkulcsok)"""
    def tart(d):
        h = helyek(szakaszok()[d['strong']][d['sorszam']]['szoveg'], d['regi'])
        return (h[d['k'] - 1], h[d['k'] - 1] + len(d['regi'])) if len(h) >= d['k'] else None

    szo, ki, nyitva, hasznalt, ki_veve = [d for d in J if d['csoport'].startswith('SZ')], [], [], set(), set()
    for b in [d for d in J if d['csoport'].startswith('BT')]:
        tb = tart(b)
        s = next((d for d in szo if (d['strong'], d['sorszam']) == (b['strong'], b['sorszam']) and tb and tart(d)
                  and tart(d)[0] <= tb[0] and tb[1] <= tart(d)[1]), None)
        if s is None:
            continue
        rossz = [x for d in (s, b) for x in IT.get(kulcsa(d), []) if x[0] != 'igazolt']
        regim, ujm = b['regi'].replace(G, ''), b['uj'].replace(G, '')
        if rossz or s['csoport'] in OLVASANDO + ('SZ87',) or s.get('dontes') not in KETTANU or s['uj'].count(regim) != 1:
            ki_veve.add(id(b))
            nyitva.append((b, 'a betűhibát és ugyanitt a szórendet is csak a Sefaria igazolja (%s, %s): az összevont cseréhez két tanú '
                              'kell' % (s['csoport'], s.get('dontes'))))
            continue
        hasznalt |= {kulcsa(d) for d in (s, b) if kulcsa(d) in IT}
        uj = s['uj'].replace(regim, ujm)
        ki.append(dict(s, uj=uj, indok='%s; egyesítve a betűcserével (%s → %s, %s)' % (s['indok'], b['regi'], b['uj'], b['indok']),
                       betu=(b['regi'], b['uj']), egyesitett=(s['uj'], uj)))
        ki_veve |= {id(s), id(b)}
    return [d for d in J if id(d) not in ki_veve] + ki, nyitva, hasznalt


def kulcsa(d):
    return (d['csoport'][:2], d['strong'], d['sorszam'], d['regi'], d['uj'])


def versszo(strong, v):
    S = strongok(strong)
    return next((''.join(m[2] for m in w) for w in macula().get(v, []) if any(m[1] in S for m in w)), '-')


def nyitott_cella(strong, sorszam, regi, hanyadik):
    """→ [tabla, nyelv, cella_hash] annak a cellának, amelyben a nyitott hely áll; `…/forditas_hu` sorszám = önálló magyar
    sor, puszta szám = angol szakasz. Ha a cella nincs meg, vagy a `regi` (a `hanyadik`; árva ítéletnél bármelyik) nem áll
    benne, mindhárom `-`."""
    if sorszam.endswith('/forditas_hu'):
        sajat = [x for x in magyar().get(strong, []) if x[1] == sorszam.split('/')[0]]
        tabla, nyelv, en = 'adat/forditasok.tsv', 'magyar', sajat[0][2] if len(sajat) == 1 else ''
    else:
        d = szakaszok().get(strong, {}).get(sorszam)
        tabla, nyelv, en = 'adat/bdb_szakaszok.tsv', 'angol', d['szoveg'] if d else ''
    if int(hanyadik):
        van_benne = len(helyek(en, regi)) >= int(hanyadik)
    else:       # árva ítélet: egy hosszabb szám belseje („13:12”-ben a „3:12”) nem számít
        elol = r'(?<!\d)' if regi[:1].isdigit() else ''       # a „, 5” folytatás-alak előtt áll számjegy
        van_benne = re.search(elol + re.escape(regi) + r'(?!\d)', en)
    if not van_benne:
        return ['-', '-', '-']
    return [tabla, nyelv, sha1(en)]


UJ_REND = ('a javasolt rend a versek felszíni szórendjének javítása után más lett, és az új rendet olvasó még nem ítélte meg')
NINCS_ITELET = 'a javasolt alakot olvasó még nem ítélte meg (ez a csoport csak egyenkénti ítélettel írható)'


def csak_sorrend(regi, uj):
    """A csere ugyanazokat a szavakat rendezi át (írásjel és kihagyásjel nem számít)."""
    a, b = (sorted(filter(None, map(betu, x.split()))) for x in (regi, uj))
    return a == b and regi != uj and bool(a)


BEM = ['adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv', 'adat/bdb_vers_jelentes.tsv', 'adat/bdb_forras_jelolt.tsv']


def futtat():
    IT = iteletek()
    hasznalt = set()
    nyitott, sorok, c = [], [], C()
    sorrend_uj = {(d['strong'], d['sorszam'], d['mai'], d['uj']) for d in itt('sorrend_valtozas.tsv') if d['uj_irhato']}
    fedett, kimaradt_cella = [], []
    ki239 = collections.defaultdict(list)
    lista = 'naplok/BEOLVASZTAS/bdb_pr/listak/vegso_valtozasok_2.tsv'
    if os.path.exists(kozos.ut(lista)):
        for d in tsv(lista):
            if d['cel_tabla'] == 'adat/bdb_szakaszok.tsv' and d['mezo'] == 'szoveg' and d['ok'] != 'kisero':
                ki239[d['cel_kulcs']].append((int(d['pozicio'] or -1), d['regi'], d['uj']))
    cellak = collections.OrderedDict()          # (tábla, kulcs) -> [szöveg, [(poz, regi, uj, sor)]]

    def foglalt(t, k, p, hossz):
        return [s for q, r, u, s in cellak.get((t, k), ['', []])[1] if q < p + hossz and p < q + len(r)]
    J, nem_egyesitheto, h2 = egyesit(list(jeloltek()), IT)
    hasznalt |= h2
    for d, ok in nem_egyesitheto:
        nyitott.append([d['csoport'], d['strong'], d['sorszam'], d['k'], d['regi'], d['uj'], ok, d['tanuk'], d['indok']])
        c[d['csoport'], 'nyitott', ok.split('(')[0]] += 1
        if kulcsa(d) in IT:
            hasznalt.add(kulcsa(d))
    J.sort(key=lambda d: (0 if d['csoport'] in ('KEZI', 'KEZI44') else 1 if d['csoport'][:2] in ('IG', 'KI')
                          else 4 if d['csoport'] == 'KEZIV' else 3 if d['csoport'] == 'KOT' else 2))
    for d in J:
        kulcs = kulcsa(d)
        it = IT.get(kulcs, [])
        if it:
            hasznalt.add(kulcs)
        rossz = [x for x in it if x[0] != 'igazolt']
        def nyit(ok):
            nyitott.append([d['csoport'], d['strong'], d['sorszam'], d['k'], d['regi'], d['uj'], ok, d['tanuk'], d['indok']])
            c[d['csoport'], 'nyitott', ok.split(':')[0].split('(')[0]] += 1
        if rossz and d['csoport'] not in BUKOTT:
            nyit('ítélet szerint nem igazolt: %s (%s)' % (rossz[0][1], rossz[0][2]))
            continue
        if d['csoport'] in BUKOTT:
            nyit(BUKOTT[d['csoport']])
            continue
        if d['csoport'].startswith('SZ') and (d['strong'], d['sorszam'], d['regi'], d.get('egyesitett', (d['uj'],))[0]) in sorrend_uj \
                and not any(x[0] == 'igazolt' for x in it):
            nyit(UJ_REND)
            continue
        if d['csoport'] == 'SZ87' and not any(x[0] == 'igazolt' for x in it):
            nyit('a DT445 gyanús sora: tételes ítélet kell')
            continue
        if d['csoport'] in OLVASANDO and not any(x[0] == 'igazolt' and x[2] == OLVASAS for x in it):
            nyit(NINCS_ITELET)
            continue
        if d['csoport'] == 'KOT' and not any(x[0] == 'igazolt' for x in it):
            nyit(NINCS_ITELET)
            continue
        if d['csoport'] == 'IG44U' and not any(x[1].startswith('két tanú') for x in it) \
                and not (D96.get(d['strong']) == (d['regi'], d['uj']) and any(x[2] == 'itelet_kezi.tsv' for x in it)):
            nyit('a D86 44 soros listáján és a D96 13 helyén kívül: döntés kell')
            continue
        if d['csoport'] == 'IG44' and not any(x[2] == 'itelet_kezi.tsv' for x in it):
            nyit('nincs egyenkénti ítélet (D86)')
            continue
        magyar_sor = d['csoport'] == 'KOT' and d['nyelv'] == 'magyar'
        kimaradt = []
        if magyar_sor:
            jel = d['sorszam'].split('/')[0]
            sajat = [x for x in magyar().get(d['strong'], []) if x[1] == jel]
            if jel == 'teljes' and any(x[1].startswith('sz') for x in magyar().get(d['strong'], [])):
                c[d['csoport'], 'kihagyva'] += 1
                fedett.append([d['csoport'], d['strong'], d['sorszam'], d['regi'], d['uj'],
                               'kettős fordítású szócikk `teljes` cellája: nem olvassa megjelenítő'])
                continue
            if len(sajat) != 1 or len(helyek(sajat[0][2], d['regi'])) < d['k']:
                nyit('a régi alak nem áll a magyar cellában')
                continue
            tabla, ek, en = 'adat/forditasok.tsv', sajat[0][0], sajat[0][2]
        else:
            tabla, ek = 'adat/bdb_szakaszok.tsv', 'strong=%s|sorszam=%s' % (d['strong'], d['sorszam'])
            en = szakaszok()[d['strong']][d['sorszam']]['szoveg']
        h = helyek(en, d['regi'])
        if len(h) < d['k']:
            nyit('a régi alak nem áll a cellában')
            continue
        p = h[d['k'] - 1]
        if magyar_sor:
            allapot, hcs = 'magyar_sor', []
        elif d['csoport'].startswith('KEZI'):
            allapot, hcs, kimaradt = magyar_kezi(d)
        elif d['uj_v']:
            allapot, hcs, kimaradt = magyar_hivatkozas(d['strong'], d['sorszam'], d['regi'], d['k'], d['regi_v'], d['uj_v']) \
                if d['csoport'] != 'KISERO' else ('kisero', [], [])
        elif d['csoport'] == 'KOT':
            allapot, hcs = 'kulon_magyar_sor', []
        else:
            allapot, hcs, kimaradt = magyar_szo(d)

        def fedi(utk):
            """A KEZI sor összevont cseréje lefedi-e ezt az igehelyet (ekkor nem nyitott sor)."""
            # a „רעה ראה” első találata egy hosszabb szó („ברעה ראה”) része: a valódi helyet a KEZI sor írja, ugyanebben a cellában
            k_ = [s_ for s_ in utk + [x[3] for x in cellak.get((tabla, ek), ['', []])[1]] if s_['csoport'].startswith('KEZI')
                  and (s_ in utk or d['regi'] in s_['regi'] and d['uj'] in s_['uj'])]
            if not k_ or d['csoport'].startswith('KEZI'):
                return False
            celok = {x for s_ in k_ for x in s_.get('cel_versek', '').split('|')}
            fedett.append([d['csoport'], d['strong'], d['sorszam'], d['regi'], d['uj'],
                           'a KEZI sor fedi' + ('' if not d['uj_v'] or st(d['uj_v']) in celok else
                                                ' (a célvers a KEZI sor listáján nem áll)')])
            c[d['csoport'], 'kezi_fedi'] += 1
            return True
        if allapot.startswith('nyitott'):
            if not fedi(foglalt(tabla, ek, p, len(d['regi']))):
                nyit('a magyar pár nyitott: ' + allapot[9:])
            continue
        utk = foglalt(tabla, ek, p, len(d['regi']))
        for hk, _hu, q in hcs:
            utk += foglalt('adat/forditasok.tsv', hk, q[0], len(q[1]))
        if utk:
            if not fedi(utk):
                nyit('a hely a listában álló %s csere szövegébe esik; az alak másik előfordulása név szerinti kijelölést kíván' % '; '.join(
                    sorted({'„%s” → „%s”' % (s_['regi'], s_['uj']) for s_ in utk})))
            continue
        # átfed-e a KI23.9 még be nem írt végső listájával
        atf = any(q < p + len(d['regi']) + 3 and p < q + len(r) + 3 for q, r, u in ki239.get(ek, []))
        sor = dict(d, atf=atf, hu=allapot)
        cellak.setdefault((tabla, ek), [en, []])[1].append((p, d['regi'], d['uj'], sor))
        for hk, hu, q in hcs:
            cellak.setdefault(('adat/forditasok.tsv', hk), [hu, []])[1].append((q[0], q[1], q[2], sor))
        kimaradt_cella.extend((k2, d['regi'], d['uj']) for k2 in kimaradt)
        c[d['csoport'], 'írható', allapot] += 1
        c[d['csoport'], 'írható', 'a KI23.9 végső listája is írja' if atf else 'a KI23.9 végső listáján kívül'] += 1
    # kísérő csak a fő cseréjével együtt; és a teljes szócikk újraolvasása: minden elmozduló hivatkozás a célversén áll-e
    for kor in range(40):
        rossz = feloldas(cellak, IT)
        if not rossz:
            break
        for (t, k), ok, i in rossz:
            szoveg, L = cellak[t, k]
            p, r, u, d = L[i]
            cellak[t, k][1][i] = None
            nyitott.append([d['csoport'], d['strong'], d['sorszam'], d['k'], d['regi'], d['uj'], ok, d['tanuk'], d['indok']])
            c[d['csoport'], 'nyitott', ok.split(':')[0]] += 1
            c[d['csoport'], 'írható', d['hu']] -= 1
            c[d['csoport'], 'írható', 'a KI23.9 végső listája is írja' if d['atf'] else 'a KI23.9 végső listáján kívül'] -= 1
            for kk, (sz, M) in cellak.items():
                cellak[kk][1] = [x for x in M if x and not (kk[0].endswith('forditasok.tsv') and x[3]['csoport'] == d['csoport'] and x[3]['regi'] == d['regi'] and x[3]['uj'] == d['uj']
                                 and (x[3]['strong'], x[3]['sorszam'], x[3]['k']) == (d['strong'], d['sorszam'], d['k']))]
    else:
        raise SystemExit('HIBA: a feloldás negyven kör után sem egyezik')
    for kk in [kk for kk, x in cellak.items() if not x[1]]:
        del cellak[kk]
    hiba = orokles_javit(cellak, nyitott, c)
    assert not hiba, hiba
    print('  könyvnév-csonk a cserébe véve: %d' % csonk.javit(cellak))
    baj = csonk.maradek(cellak)
    assert not baj, ('könyvnév-csonk maradt', baj)
    assert not orokles_maradek(cellak)
    for _ck, d in kihagyas.javit(cellak):
        nyit_egyutt(cellak, d, nyitott, c, 'a kihagyásjel helye a Sefaria szövegéből nem dönthető el')
    kizar(cellak, nyitott, c)
    baj = [(kk, x[1], x[2]) for kk, (_s, L) in cellak.items() for x in L if sorted(kihagyas.jelek(x[1])) != sorted(kihagyas.jelek(x[2]))]
    assert not baj, ('kihagyásjel vész el', baj[:5])
    for kk in [kk for kk, x in cellak.items() if not x[1]]:
        del cellak[kk]
    # beolvasztó-alak: cellánként hátulról előre, a k/n a köztes szövegen számolva, visszajátszással ellenőrizve
    ujak = {}
    for (t, k), (szoveg, L) in cellak.items():
        mai = szoveg
        for p, r, u, d in sorted(L, key=lambda x: -x[0]):
            h = helyek(mai, r)
            kk = h.index(p) + 1
            ok = OKNEV[d['csoport'][:2]]
            if d['csoport'].startswith('KEZI') and not re.search(r'\d', d['regi'] + d['uj']):
                ok = 'szorend' if csak_sorrend(r, u) else 'betucsere'
            sorok.append([d['csoport'], t, k, 'szoveg' if 'szakaszok' in t else 'forditas_hu', '%d/%d' % (kk, len(h)), r, u,
                          ok, d['tanuk'], d['indok'], 'igen' if d['atf'] else '', d['hu'], sha1(szoveg),
                          d['strong'], d['sorszam'], d['k'], d['regi'], d['uj']])
            mai = mai[:p] + u + mai[p + len(r):]
        assert mai == alkalmaz(szoveg, [x[:3] for x in L])
        ujak[t, k] = mai
    ir('valtozas.tsv', 'a KI23.5 írható cseréi (angol és magyar)', BEM,
       ['csoport', 'tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'ki239_atfedes', 'magyar', 'cella_hash', 'strong', 'sorszam', 'hanyadik', 'j_regi', 'j_uj'],
       sorok, 'nem beadható változatlanul: a beadható listát (proveniencia, regi_proba, tanúidézet) a csere_ir.py írja a csere/ mappába')
    ir('fedett.tsv', 'nem nyitott, de külön sorként sem írt jelöltek (KEZI sor fedi, nem olvasott cella)', BEM,
       ['csoport', 'strong', 'sorszam', 'regi', 'uj', 'ok'], fedett)
    ir('mellekcella_kimaradt.tsv', 'magyar részletcellák, ahol a régi hely más környezetben áll', BEM, ['kulcs', 'regi', 'uj'],
       kimaradt_cella)
    arvak(IT, hasznalt, sorok, ujak, nyitott)
    nyitott = nyitott_nevsor(nyitott, ujak)
    ir('nyitott.tsv', 'tanúval bíró, de nem írható cserék név szerint (a tanú nélküli jelöltek: *_osszes.tsv)', BEM,
       ['csoport', 'strong', 'sorszam', 'hanyadik', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'tabla', 'nyelv', 'cella_hash'],
       [s + nyitott_cella(s[1], s[2], s[4], s[3]) for s in nyitott])
    hatas(cellak, ujak)
    osszesit(c, nyitott)


def szamok(t):
    return CV.findall(t)


def all_benne(szoveg, alak):
    """Áll-e az alak a szövegben úgy, hogy nem egy hosszabb szám belseje; a héber kanonikus egyenértékűséggel."""
    return bool(re.search(r'(?<!\d)' + re.escape(nfd(alak)) + r'(?!\d)', nfd(szoveg)))


def arvak(IT, hasznalt, sorok, ujak, nyitott):
    """A mai jelöltek egyikére sem illő („árva”) ítéletek. Ami rendezett (a csere a listában áll, vagy a javasolt alak már a
    szövegben van, a régi nincs), az az `arva_rendezett.tsv`-be kerül; ami valóban áll, az tartalmi okkal a `nyitott`-ba.
    Amit a gép nem tud eldönteni, arról az `arva_kezi.tsv` kézi sora rendelkezik; ennek híján a futás megáll."""
    kezi = {(x['strong'], x['sorszam'], x['regi'], x['uj']): x for x in itt('arva_kezi.tsv')}
    listan = collections.defaultdict(list)
    for x in sorok:
        listan[x[13], x[14]].append((x[16], x[17]))
    ig = {(x['strong'], x['sorszam'], x['regi']): x for x in itt('igehely_osszes.tsv') if x['csoport'] == 'nyitott'}
    szo = {(x['strong'], x['sorszam'], x['mai']): x for x in itt('szorend_osszes.tsv') if x['csoport'] == 'nyitott'}
    rendezett, hibak = [], []
    for k in sorted(set(IT) - hasznalt):
        cs, strong, sorszam, regi, uj = k
        if sorszam.endswith('/szakasz_hu'):
            continue                        # generált tábla sora: nem jelölt
        d = szakaszok().get(strong, {}).get(sorszam)
        t = d['szoveg'] if d else ''
        t = ujak.get(('adat/bdb_szakaszok.tsv', 'strong=%s|sorszam=%s' % (strong, sorszam)), t)
        itelet, indok, forras = IT[k][0]
        lista = any((r, u) == (regi, uj) or szamok(r) and (szamok(r), szamok(u)) == (szamok(regi), szamok(uj))
                    for r, u in listan[strong, sorszam])
        rossz = [x for x in IT[k] if x[0] != 'igazolt']
        x = kezi.get((strong, sorszam, regi, uj))
        ok = None
        if x and x['sors'] == 'rendezett':
            rendezett.append([cs, strong, sorszam, regi, uj, x['indok']])
        elif x:
            ok, indok = x['ok'], x['indok']
        elif lista:
            rendezett.append([cs, strong, sorszam, regi, uj, 'a csere a listában áll'])
        elif all_benne(t, regi):
            if rossz:
                ok, indok = 'ítélet szerint nem igazolt: %s (%s)' % (rossz[0][1], rossz[0][2]), rossz[0][1]
            elif (strong, sorszam, regi) in ig:
                g = ig[strong, sorszam, regi]
                ok, indok = g['dontes'], '%s → %s' % (g['regi_vers'], g['uj_vers'])
            elif (strong, sorszam, regi) in szo:
                g = szo[strong, sorszam, regi]
                ok = 'szórend nem dönthető el (szorend_osszes.tsv: %s); a mai szövegen nincs jelölt' % g['dontes']
            else:
                hibak.append((k, 'a régi alak áll, ok nem található'))
        elif all_benne(t, uj):
            rendezett.append([cs, strong, sorszam, regi, uj, 'a javasolt alak már áll, a régi nincs'])
        else:
            hibak.append((k, 'sem a régi, sem a javasolt alak nem áll'))
        if ok:
            nyitott.append([cs, strong, sorszam, 0, regi, uj, ok, forras, indok])
    assert not hibak, ('árva ítélet kézi sor nélkül (arva_kezi.tsv)', hibak)
    ir('arva_rendezett.tsv', 'a nyitott listából törölt, rendezett árva ítéletek', BEM,
       ['csoport', 'strong', 'sorszam', 'regi', 'uj', 'miert'], rendezett)


def nyitott_nevsor(nyitott, ujak):
    """A nyitott lista kiegészítése: a `nyitott_kezi.tsv` név szerinti sorai (ezek az azonos helyű gépi sort felülírják; a `valtja` a
    felülírt gépi sor régi alakja, ha a kézi soré más) és az `igehely_osszes.tsv` „a Sefaria kiírt szövege a mait írja” helyei."""
    kezi = [[x['csoport'], x['strong'], x['sorszam'], int(x['hanyadik']), x['regi'], x['uj'], x['ok'], x['tanuk'], x['indok']]
            for x in itt('nyitott_kezi.tsv')]
    helyek_ = {(x[1], x[2], x[4]) for x in kezi}
    valtott = {(x['strong'], x['sorszam'], x['valtja']) for x in itt('nyitott_kezi.tsv') if x['valtja'] != '-'}
    megvan = {(x[1], x[2], x[4]) for x in nyitott}
    assert valtott <= megvan, ('nyitott_kezi.tsv: a felülírandó gépi sor nincs meg', valtott - megvan)
    nyitott = [x for x in nyitott if (x[1], x[2], x[4]) not in helyek_ | valtott] + kezi
    helyek_ |= {(x[1], x[2], x[4]) for x in nyitott}
    for g in itt('igehely_osszes.tsv'):
        k = (g['strong'], g['sorszam'], g['regi'])
        irt = ujak.get(('adat/bdb_szakaszok.tsv', 'strong=%s|sorszam=%s' % k[:2]))
        if irt is not None and not all_benne(irt, g['regi']):
            continue                        # a lista (kézi, két tanús csere) a helyet már átírja: nem nyitott
        if g['csoport'] == 'nyitott' and g['dontes'].startswith('a Sefaria kiírt') and k not in helyek_:
            nyitott.append(['IG', g['strong'], g['sorszam'], 0, g['regi'], g['uj_vers'], g['dontes'],
                            'SEFARIA_BDB::%s::-::(a mait írja)' % g['sefaria_fajl'],
                            'egy tanú (a vers): %s → %s' % (g['regi_vers'], g['uj_vers'])])
            helyek_.add(k)
    return vakfolt_nyitott(nyitott)


VAKFOLT_OK = {'ket_tanu': 'két tanú, de a vak olvasás nem igazolta vagy nem nézte',
              'egy_tanu_sefaria': 'egy tanú: a Sefaria mást ír, a szó ott sincs',
              'ellentmondo': 'ellentmondó: a Sefaria mást ír, a vers a mait is igazolja',
              'csak_oroklott_elteres': 'csak örökölt könyv vagy fejezet tér el: nem kiírt tanú',
              'szo_nem_merheto': 'a szócikk szava nem mérhető a versben',
              'szamozasi_elteres': 'számozási eltérés: a szó a másik számozás szerinti párversben áll'}


def vakfolt_nyitott(nyitott):
    """A második illesztési kör nyitott helyei (vakfolt_jelolt.tsv, és az igehely_kiesett.tsv számozási eltérései) név szerint;
    az `elvetve` ítéletű helyek (vakfolt_itelet.tsv: a mai szám jó) nem nyitottak."""
    itelet = itt('vakfolt_itelet.tsv')
    elvetve = {(x['strong'], x['sorszam'], x['regi']) for x in itelet if x['sors'] == 'elvetve'}
    olvasott = {(x['strong'], x['sorszam'], x['regi']): x['indok'] for x in itelet if x['sors'] == 'nyitott'}
    nyitott = [x for x in nyitott if (x[1], x[2], x[4]) not in elvetve]
    van = {(x[1], x[2], x[4]) for x in nyitott}
    sorok = [(d, d['ok'], d['uj'] or d['uj_vers'], d['sefaria_fajl'], int(d['hanyadik'] or 0), d['regi_vers'], d['uj_vers'])
             for d in itt('vakfolt_jelolt.tsv')]
    sorok += [(d, d['ok'], '-', '', 0, d['regi_vers'], '-') for d in itt('igehely_kiesett.tsv') if d['ok'] == 'szamozasi_elteres'
              and d['csereben_javitva'] != 'igen']
    for d, ok, uj, fajl, k, rv, uv in sorok:
        kulcs = (d['strong'], d['sorszam'], d['regi'])
        if kulcs in van or kulcs in elvetve:
            continue
        ny = olvasott.get(kulcs)
        nyitott.append(['VF', d['strong'], d['sorszam'], k, d['regi'], uj,
                        VAKFOLT_OK[ok] + ('; ' + ny if ny else ''),
                        'SEFARIA_BDB::%s::-::(a második illesztési kör pontja)' % fajl if fajl else '-',
                        'hivatkozás %s: %s → %s' % (d['hiv'], rv, uv or '-')])
    van = {(x[1], x[2], x[4]) for x in nyitott}
    for x in itelet:        # olvasott, nyitva maradt, de a jelöltlistán más alakban álló tétel
        if x['sors'] == 'nyitott' and (x['strong'], x['sorszam'], x['regi']) not in van:
            nyitott.append(['VF', x['strong'], x['sorszam'], 0, x['regi'], x['uj'], x['indok'], '-', x['azon']])
    return nyitott


def feloldas(cellak, IT):
    """A teljes szócikk hivatkozásai a cserék után: ami nem a célversére mozdul, annak az oka (egyszerre szócikkenként egy) vissza."""
    cel = collections.defaultdict(dict)
    for d in itt('igehely_osszes.tsv'):
        if d['csoport'] not in ('nyitott',) and d['uj_vers']:
            cel[d['strong']][int(d['hiv'])] = pv(d['uj_vers'])
    kezi = collections.defaultdict(set)
    for d in kezi_sorok():
        kezi[d['strong']] |= {pv(x) for x in d['cel_versek'].split('|') if x}
    import igehely as IG
    B_ = B.hivatkozasok
    szov = collections.defaultdict(dict)
    for (t, k), (szoveg, L) in cellak.items():
        if t.endswith('bdb_szakaszok.tsv'):
            m = dict(x.split('=', 1) for x in k.split('|'))
            # a szórendcsere felszabadíthat egy eddig fel nem ismert hivatkozást („׳כ2Chr” → „כ׳ 2Chr”): a viszonyítás a csak szórendi alak
            szov[m['strong']][m['sorszam']] = (k, L, alkalmaz(szoveg, [x[:3] for x in L]),
                                               # a vakfolt (KEZIV) cseréinek hivatkozásait a `spec/vakfolt_csere_ir.py` ellenőrzi
                                               # egyenként (minden új vers a szó helye): itt a viszonyítás része
                                               alkalmaz(szoveg, [x[:3] for x in L if x[3]['csoport'][:2] in ('SZ', 'BT', 'KO')
                                                                 or x[3]['csoport'] == 'KEZIV']))
    ki = []
    for strong, S in szov.items():
        if not any(x[3]['csoport'][:2] in ('IG', 'KI', 'KE') for _, L, _, _ in S.values() for x in L):
            continue
        H = IG.hivatkozasok(strong)
        osszes = {r['poz']: n for n, r in enumerate(B_(IG.lap(strong)[0]))}
        idx = {osszes[x['poz']]: j for j, x in enumerate(H)}
        a, b = IG.verslista(strong, {n: x[3] for n, x in S.items()}), IG.verslista(strong, {n: x[2] for n, x in S.items()})
        baj = None
        alap = IG.verslista(strong)
        if len(a) != len(alap):
            sm = difflib.SequenceMatcher(None, [x[:3] for x in alap], [x[:3] for x in a], autojunk=False)
            idx = {q.b + z: idx[q.a + z] for q in sm.get_matching_blocks() for z in range(q.size) if q.a + z in idx}
        if len(a) != len(b):        # kézi csere által felszabadított, a kézi listán álló hivatkozás
            for x in [x for x in b if x[:3] in kezi[strong] and x[:3] not in {y[:3] for y in a}][:max(0, len(b) - len(a))]:
                b.remove(x)
        # a kézi sor szándékosan törölhet hivatkozást („28:29” → „28, 29”: két fejezet, nem vers)
        torolt = collections.Counter()
        for _, L, _, _ in S.values():
            for x in L:
                if x[3]['csoport'].startswith('KEZI') and x[3]['csoport'] != 'KEZIV':
                    torolt += collections.Counter(CV.findall(x[1])) - collections.Counter(CV.findall(x[2]))
        for m in reversed(range(len(a))):
            cv = (str(a[m][1]), str(a[m][2]))
            if len(a) > len(b) and torolt[cv] and a[m][:3] not in {y[:3] for y in b}:
                torolt[cv] -= 1
                del a[m]
                idx = {q - (q > m): j for q, j in idx.items() if q != m}
        if len(a) != len(b):
            baj = 'a hivatkozások száma változik'
        else:
            for m, (u, w) in enumerate(zip(a, b)):
                j = idx.get(m)
                if u[:3] != w[:3] and cel[strong].get(j) != w[:3] and w[:3] not in kezi[strong] and not (j is not None and H[j]['vers'] == w[:3]):
                    baj = 'nem igazolt hivatkozás is elmozdul (%s → %s)' % (st(u[:3]) if u[0] else u, st(w[:3]) if w[0] else w)
                    break
        if baj:
            # a szócikk utolsó könyvnév-cseréje kerül vissza, majd újramérés
            for n, (k, L, _, _) in sorted(S.items(), key=lambda x: -int(x[0])):
                i = next((i for i, x in enumerate(L) if x[3]['csoport'][:2] in ('IG', 'KI', 'KE')), None)
                if i is not None:
                    ki.append((('adat/bdb_szakaszok.tsv', k), 'az egész szócikk feloldása: ' + baj, i))
                    break
    return ki


# ---------------------------------------------------------------- magyar könyvöröklés
# a „28:29” → „28, 29” (két fejezet) kézi sorok: itt a hivatkozások száma szándékosan változik
KETFEJEZET = ('H2091', 'H2574', 'H5456', 'H6622')


KONYVNEV = re.compile(r'(?<![\w])(?:%s|[1-4]?[ ]?[A-Z][a-z]+)(?![\w])' % '|'.join(map(re.escape, KONYVEK)))


def angol_feloldas(strong, ujszovegek):
    """[(szakasz, (c, v), könyv)] az egész szócikkben, a `ujszovegek` {sorszám: szöveg} cseréivel."""
    s, hat = '', []
    for n, d in szakaszok()[strong].items():
        # a héber szóhoz tapadt számot („הָרִאשֹׁנִים17:3”) a felismerő nem látja: az öröklés méréséhez szóköz kerül elé
        t = re.sub('(?<=[\u0591-\u05f4])(?=\\d)', ' ', B.lapit(ujszovegek.get(n, d['szoveg'])))
        s += ' ' if s else ''
        hat.append((len(s), n))
        s += t
    return [(next(n for a, n in reversed(hat) if a <= r['poz']), (r['c'], r['v']), r['konyv']) for r in B.hivatkozasok(s)]


def par_szerint(a, b):
    """{index a-ban: index b-ben} az azonos (fejezet, vers) egymáshoz igazított hivatkozásokra."""
    return {m.a + i: m.b + i for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()
            for i in range(m.size)}


def orokles_hibak(regi, uj, jel, en):
    """Azok a nem célzott magyar hivatkozások, amelyek a cserék után más könyvet örökölnek, mint előttük, és a párosított
    angol hivatkozás sem az új könyvet adja. Ha a régi (örökölt) hely nem létező vers, az új pedig létezik, az nem hiba: a régi
    könyv kiírása nem létező helyet írna a lapra. → [(a régi szövegbeli hivatkozás, az új könyv)]"""
    A, Bu = hu_lista(regi), hu_lista(uj)
    P = par_szerint([x[1:3] for x in A], [x[1:3] for x in Bu])
    E = [x for x in en if not jel.startswith('sz') or x[0] == jel[2:]]
    Q = par_szerint([x[1:3] for x in Bu], [x[1] for x in E])
    return [(A[i], Bu[j][0]) for i, j in sorted(P.items())
            if A[i][0] != Bu[j][0] and not Bu[j][6] and not (j in Q and E[Q[j]][2] == Bu[j][0])
            and not (A[i][:3] not in macula() and Bu[j][:3] in macula())]


def hu_kulcs(k):
    d = dict(x.split('=', 1) for x in k.split('|'))
    return d['strong'], d['jelentes_szam']


def angol_ujak(cellak, strong):
    ki = {}
    for (t, k), (szoveg, L) in cellak.items():
        if t.endswith('bdb_szakaszok.tsv'):
            d = dict(x.split('=', 1) for x in k.split('|'))
            if d['strong'] == strong:
                ki[d['sorszam']] = alkalmaz(szoveg, [x[:3] for x in L if x])
    return angol_feloldas(strong, ki)


def orokles_maradek(cellak):
    """[(kulcs, hivatkozás, új könyv)] a magyar cellákban a cserék után; a két fejezetes sorokon kívül a hivatkozások száma
    sem változhat."""
    ki, EN = [], {}
    for (t, k), (szoveg, L) in cellak.items():
        if not t.endswith('forditasok.tsv') or not L:
            continue
        strong, jel = hu_kulcs(k)
        uj = alkalmaz(szoveg, [x[:3] for x in L])
        # a kézi (KEZI*) cserék saját magukban adhatnak hozzá vagy vehetnek el hivatkozást (összetapadt alak szétbontása)
        kezi_kul = sum(len(CV.findall(x[2])) - len(CV.findall(x[1])) for x in L if x[3]['csoport'].startswith('KEZI'))
        if len(hu_lista(szoveg)) + kezi_kul != len(hu_lista(uj)):
            assert strong in KETFEJEZET, ('a magyar hivatkozások száma változik', k, len(hu_lista(szoveg)), len(hu_lista(uj)))
        if strong not in EN:
            EN[strong] = angol_ujak(cellak, strong)
        ki += [(k, h, konyv) for h, konyv in orokles_hibak(szoveg, uj, jel, EN[strong])]
    return ki


def orokles_javit(cellak, nyitott, c):
    """A könyvnevet cserélő magyar csere a következő puszta számot is magába vonja, kiírt régi könyvnévvel; ha a szám nem a
    csere utáni első hivatkozás, külön csere írja ki (ugyanazzal a tanúval). Ami így sem oldható meg, annak a fő cseréje
    (angol és magyar) együtt nyitva marad. → a megmaradt hibák listája (üres kell legyen)."""
    megjegyzes = 'a következő hivatkozás könyve kiírva'
    db = C()
    for _kor in range(30):
        baj = orokles_maradek(cellak)
        if not baj:
            break
        latott = set()
        for k, h, ujkonyv in baj:
            if k in latott:
                continue                        # cellánként a legelső; a többi ezzel rendeződhet
            latott.add(k)
            L = cellak['adat/forditasok.tsv', k][1]
            szoveg = cellak['adat/forditasok.tsv', k][0]
            elotte = [i for i, x in enumerate(L) if x[0] + len(x[1]) <= h[4]]
            # a könyvet a legutóbbi könyvnevet változtató csere adja át; a közbeeső (pl. szórend-) csere nem a gazdája
            konyves = [i for i in elotte if KONYVNEV.findall(L[i][1]) != KONYVNEV.findall(L[i][2])]
            if not konyves:
                raise SystemExit('HIBA: az öröklés nem a cella cseréjéből jön: %s %s' % (k, h))
            i = max(konyves, key=lambda i: L[i][0])
            p, r, u, d = L[i]
            kozbe = any(p < L[x][0] < h[4] for x in elotte)
            szam = szoveg[h[4]:h[5]]
            atfed = any(x[0] < h[5] and h[4] < x[0] + len(x[1]) for x in L)
            koztes = [x for x in hu_lista(szoveg) if x[4] >= p + len(r) and x[4] < h[4]]
            d2 = d if d.get('konyv_kiirva') else dict(d, indok='%s; %s' % (d['indok'], megjegyzes), konyv_kiirva=True)
            if h[0] is None or atfed:
                nyit_egyutt(cellak, d, nyitott, c)
                db['együtt nyitva'] += 1
                break
            if not koztes and not kozbe and h[4] - (p + len(r)) <= 120:
                L[i] = (p, szoveg[p:h[5]], u + szoveg[p + len(r):h[4]] + h[0] + ' ' + szam, d2)
                db['összevonva'] += 1
            else:
                L.append((h[4], szam, h[0] + ' ' + szam, d2))
                db['külön csere'] += 1
    print('  magyar könyvöröklés:', dict(db))
    return orokles_maradek(cellak)


def nyit_egyutt(cellak, d, nyitott, c, ok='a magyar könyvöröklés nem rendezhető'):
    azon = ('csoport', 'strong', 'sorszam', 'k', 'regi', 'uj')
    for kk, (sz, L) in cellak.items():
        cellak[kk][1] = [x for x in L if not all(x[3][a] == d[a] for a in azon)]
    nyitott.append([d['csoport'], d['strong'], d['sorszam'], d['k'], d['regi'], d['uj'],
                    ok, d['tanuk'], d['indok']])
    c[d['csoport'], 'nyitott', ok] += 1
    c[d['csoport'], 'írható', d['hu']] -= 1
    c[d['csoport'], 'írható', 'a KI23.9 végső listája is írja' if d['atf'] else 'a KI23.9 végső listáján kívül'] -= 1


def kizar(cellak, nyitott, c):
    """A végső (jeles) alakon: a befagyasztott `ellentmondas.tsv` sorai, a `kizart_kezi.tsv` `marad` sorai nélkül, a `kiesik`
    soraival együtt kikerülnek (angol és magyar pár együtt, nyitottként). Minden bemeneti sor pontosan egy jelöltre illik."""
    kezi = itt('kizart_kezi.tsv')
    assert kezi and all(x['mod'] in ('marad', 'kiesik') for x in kezi), 'kizart_kezi.tsv: üres vagy ismeretlen `mod`'
    E = [((kk[0].endswith('forditasok.tsv'),) + kulcs_adat(kk[1]), x[1], x[2], x[3]) for kk, (_s, L) in cellak.items() for x in L]
    azon = lambda d: tuple(d[a] for a in ('csoport', 'strong', 'sorszam', 'k', 'regi', 'uj'))
    ki, marad = {}, set()
    for s in itt('ellentmondas.tsv'):
        m = [n for n, x in enumerate(kezi) if x['mod'] == 'marad' and (x['strong'], x['regi'], x['uj']) == (s['strong'], s['regi'], s['uj'])]
        t = {azon(d): d for hely, r, u, d in E if (hely, r, u) == ((s['nyelv'] == 'magyar', s['strong'], s['szakasz']), s['regi'], s['uj'])}
        assert len(t) == 1 and len(m) <= 1, ('ellentmondas.tsv: a sor nem pontosan egy helyre illik', s['strong'], s['szakasz'], s['nyelv'], len(t))
        if m:
            marad.add(m[0])
            continue
        (a, d), = t.items()
        ki[a] = (d, 'ellentmondó tanúvers: a megnevezett versben (%s) ugyanazok a szavak más sorrendben állnak' % s['vers'])
    assert marad == {n for n, x in enumerate(kezi) if x['mod'] == 'marad'}, 'kizart_kezi.tsv: fel nem használt `marad` sor'
    for x in kezi:
        if x['mod'] == 'kiesik':
            t = {azon(d): d for hely, _r, _u, d in E
                 if (d['strong'], d['sorszam'], d['regi'], d['uj']) == (x['strong'], x['szakasz'], x['regi'], x['uj'])}
            assert len(t) == 1, ('kizart_kezi.tsv: a `kiesik` sor nem pontosan egy helyre illik', x['strong'], x['szakasz'], len(t))
            (a, d), = t.items()
            assert a not in ki, ('kétszer kizárt hely', a)
            ki[a] = (d, x['ok'])
    for d, ok in ki.values():
        nyit_egyutt(cellak, d, nyitott, c, ok)
    assert not [a for a in ki for _kk, (_s, L) in cellak.items() for x in L if azon(x[3]) == a]
    print('  kizárt jelölt: %d (ellentmondó tanúvers és kézi sor), marad: %d' % (len(ki), len(marad)))


def hatas(cellak, ujak):
    """Elavuló hash-ek, kieső hivatkozások és jelek, javítósorok, belso_fejek."""
    import szakasz_bemenet as SB
    ki = []
    fh = {}
    for d in tsv('adat/forditasok.tsv'):
        if d['szotar'] == 'BDB' and d['mezo'] == 'forditas_hu' and d['jelentes_szam'].startswith('sz'):
            fh[d['strong'], d['jelentes_szam'][2:]] = d['forras_hash']
    jav = collections.defaultdict(list)
    for d in tsv('adat/szotar_hu_javitas.tsv'):
        if d['szotar'] == 'BDB':
            jav[d['strong']].append(d)
    kivul = 0
    for (t, k), uj in ujak.items():
        regi = cellak[t, k][0]
        m = dict(x.split('=', 1) for x in k.split('|'))
        ki.append(['cella_hash', t, k, sha1(regi), sha1(uj)])
        if regi.count('[…]') != uj.count('[…]'):
            ki.append(['KIESŐ JEL', t, k, str(regi.count('[…]')), str(uj.count('[…]'))])
        if t.endswith('bdb_szakaszok.tsv'):
            d = szakaszok()[m['strong']][m['sorszam']]
            if d['belso_fejek']:
                ki.append(['belso_fejek', t, k, d['belso_fejek'], 'hossz %+d' % (len(uj) - len(regi))])
            h = fh.get((m['strong'], m['sorszam']))
            if h:
                ki.append(['forditasok.forras_hash', t, k, h, 'a szakasz új szövegéből'])
            a = [(r['konyv'], r['c'], r['v']) for r in B.hivatkozasok(regi)]
            b = [(r['konyv'], r['c'], r['v']) for r in B.hivatkozasok(uj)]
            if len(a) != len(b):
                ki.append(['HIVATKOZÁSSZÁM VÁLTOZIK', t, k, str(len(a)), str(len(b))])
            for x, y in zip(a, b):
                if x != y and x[0] and y[0]:
                    ki.append(['kieső → új hivatkozás (szakaszon belüli feloldás)', t, k, st(x), st(y)])
        else:
            for j in jav.get(m['strong'], []):
                if j['hibas_alak'] in regi and j['hibas_alak'] not in uj:
                    ki.append(['elavuló javítósor (szotar_hu_javitas)', t, k, j['hibas_alak'], j['javitott_alak']])
    ir('hatas.tsv', 'a változáslista mellékhatásai', BEM + ['adat/szotar_hu_javitas.tsv'], ['fajta', 'tabla', 'kulcs', 'regi', 'uj'], ki)
    print('   ', *C(x[0] for x in ki).most_common(), sep='\n    ')


def osszesit(c, nyitott):
    fej = ['csoport', 'leiras', 'irhato', 'ebbol_ki239_listan', 'magyar_par', 'magyar_mar_jo', 'nincs_magyar', 'nyitott',
           'kezi_fedi', 'kihagyva']
    ki = []
    for g in NEV:
        ossz = sum(n for k, n in c.items() if k[0] == g and k[1] == 'írható' and not k[2].startswith('a KI23.9'))
        ny = sum(n for k, n in c.items() if k[0] == g and k[1] == 'nyitott')
        if ossz + ny + c[g, 'kezi_fedi'] + c[g, 'kihagyva'] == 0:
            continue
        ki.append([g, NEV[g], ossz, c[g, 'írható', 'a KI23.9 végső listája is írja'], c[g, 'írható', 'par'], c[g, 'írható', 'mar_jo'],
                   sum(c[g, 'írható', a] for a in ('nincs_magyar', 'kisero', 'magyar_sor', 'kulon_magyar_sor')), ny,
                   c[g, 'kezi_fedi'], c[g, 'kihagyva']])
    ir('osszesito.tsv', 'csoportonkénti számok', BEM, fej, ki)
    for x in ki:
        print('   ', *x)
    print('   ', *C((x[0], re.sub(r'\(.*|: .*', '', x[6]) if not x[6].startswith('a magyar') else x[6][:60]) for x in nyitott)
          .most_common(40), sep='\n    ')


if __name__ == '__main__':
    print('változáslista')
    futtat()
