"""ellentmondas.py — a KI23.5 szórendcseréi a megnevezett vers szórendje ellen; a tapadt kihagyásjel (F241; csak mér).

Kapitányi döntés (2026-12-25): „a sor kiesik, ha a cserében megnevezett versben ugyanazok a szavak állnak, más sorrendben. Ha a
szavak a versben nem mind állnak ott, az nem ellentmondás, a sor marad.”

  python naplok/BEOLVASZTAS/bdb_igehely/ellentmondas.py

A generátor az `itel(strong, regi, uj, versek)` függvényt hívhatja (`versek`: [(címke, MT-kulcs)]); a modul importkor nem ír.
Kimenet: ellentmondas.tsv (csak az `ellentmond` sorok; a többi ítélet a fejlécben összesítve), kihagyas_tapadt.tsv.
A csere-listát és a többi fájlt nem írja.

Ítélet: `egyezik` (az új rend a versben részsorozatként megvan), `ellentmond` (minden szó, multiplicitással, ott áll, de az új
rend nem), `hianyos` (nem mind áll ott, vagy egy szónál kevesebb a mérhető).

Két szigorítás és egy mentő kör (a kézi mintán talált téves azonosítások ellen):
- a „לאמר” formulaszó nem azonos az „אמר” szóval;
- ha a tokenek a címszó többszavas neve (pl. באר שבע), ellentmondás csak a versben szomszédos szavakra mondható, különben `hianyos`;
- mentés: ha a szigorú ítélet `ellentmond`, de teljes/hiányos írással (szóbelseji ו/י), a vers szavának névmási ragját elhagyva, vagy a
  cellában előtte kiírt szóra vonatkozó rövidítéssel az új rend megvan, az ítélet `egyezik` (`mentett`). A mentés ellentmondást
  nem teremthet, csak megszüntet.
Osztály: `teljes` | `elotag` (elöljáró, kötőszó,
névelő leválasztásával) | `rovidites` (rövidítés-feloldás kellett). Teljes/hiányos írás nincs egybemosva. A vers szavai a
Macula felszíni szavai (a morfémák egy írott szóvá vonva)."""
import collections
import functools
import os
import re
import sys

os.environ.setdefault('KI235_TS', '2026-12-25')
from kozos import (REPO, betu, ir, itt, macula, pv, sefaria, strongok, szakaszok, magyar, tsv, G)  # noqa: E402
import bdb_szelet as B  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
TAGOLO = re.compile('[,;.:()\\[\\]=+|/?!\u05c3\u05c0A-Za-z0-9ᵃ-ᵿ]+')
KIHAGY = {'וגו', 'וג', 'וגומר', 'וכו'}          # „stb.”: nem a vers szava
PRE = set('והבכלמש')
LAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')


# ---------------------------------------------------------------- szavak
def szotokenek(t):
    """[(betűk, rövidítés?, eredeti)]"""
    ki = []
    for w in re.split('[\\s\u05be]+', t):
        v = betu(w)
        if v and v not in KIHAGY:
            ki.append((v, G in w, w))
    return ki


def _irasvalt(v):
    return v if len(v) < 3 else v[0] + re.sub('[וי]', '', v[1:-1]) + v[-1]


def laza(tok, w, S, elozmeny):
    """A mentő kör illesztése (a szigorú illesztésen felül)."""
    if illesztes(tok, w, S) is not None:
        return True
    v, rov, _ = tok
    m = [(betu(x[2]), x[1], x[3]) for x in w]
    if rov:          # a cellában közvetlenül előtte (200 jel) kiírt szóra utal (pl. „בְּנֵי־יוֺסֵף … מַטֵּה בְּנֵי י׳”)
        kiirt = [x for x, r, _o in szotokenek(elozmeny[-200:]) if not r and x.startswith(v) and len(x) > len(v)]
        return any(''.join(y[0] for y in m[i:]) in kiirt for i in range(len(m)) if set(''.join(y[0] for y in m[:i])) <= PRE)
    veg = len(m)
    while veg > 1 and m[veg - 1][2] == 'הוּא' and m[veg - 1][1] != 1931:      # névmási rag
        veg -= 1
    for i in range(veg):
        if not set(''.join(x[0] for x in m[:i])) <= PRE:
            break
        for j in {veg, len(m)}:
            f = ''.join(x[0] for x in m[i:j])
            if _irasvalt(f) == _irasvalt(v) or (j == veg < len(m) and f.endswith('י') and f[:-1] == v):     # עָלֶיהָ = על
                return True
    return False


def tobbszavas_nev(t, S):
    """Igaz, ha a tokenek a címszó (Sefaria-BDB headword) többszavas neve: a Macula ezeket a nevek részeinél nem Strong-címkézi."""
    v = sorted(x[0] for x in t)
    return any(sorted(betu(x) for x in re.split('[\\s\u05be]+', cim) if betu(x)) == v for n in S for _r, cim, _t, _f in sefaria().get(n, []))


def illesztes(tok, w, S):
    """A token és a vers egy szava (morfémalista): None, vagy 0 (teljes) / 1 (előtag leválasztva) / 2 (rövidítés)."""
    v, rov, _ = tok
    m = [(betu(x[2]), x[1]) for x in w]
    telj = ''.join(x[0] for x in m)
    if not rov:
        if v == telj:
            return 0
        for i in range(1, len(m)):
            if v == 'אמר' and telj == 'לאמר':
                break
            elo = ''.join(x[0] for x in m[:i])
            if set(elo) <= PRE and v == ''.join(x[0] for x in m[i:]):
                return 1
        return None
    if v[-1] == 'י' and {x[1] for x in m} & {3068, 3069} and set(v[:-1]) <= PRE and telj.startswith(v[:-1]):
        return 2
    for i, (b, s) in enumerate(m):
        if s not in S:
            continue
        elo = ''.join(x[0] for x in m[:i])
        if not set(elo) <= PRE:
            continue
        if b.startswith(v):
            return 2
        for n in range(1, len(v)):
            if set(v[:n]) <= PRE and elo.endswith(v[:n]) and b.startswith(v[n:]):
                return 2
    return None


def reszsorozat(K):
    """K: tokenenként {szóindex: költség}. A legolcsóbb szigorúan növekvő lánc indexei, vagy None."""
    lanc = {i: (c, [i]) for i, c in K[0].items()}
    for jelolt in K[1:]:
        uj = {}
        for i, c in jelolt.items():
            elozo = [x for j, x in lanc.items() if j < i]
            if elozo:
                e = min(elozo)
                uj[i] = (e[0] + c, e[1] + [i])
        lanc = uj
        if not lanc:
            return None
    return min(lanc.values())[1]


def mind(K):
    """Minden token külön versszót kap-e (multiplicitás); → a szóindexek, vagy None."""
    kie = {}

    def ut(t, latott):
        for i in sorted(K[t], key=K[t].get):
            if i in latott:
                continue
            latott.add(i)
            if i not in kie or ut(kie[i], latott):
                kie[i] = t
                return True
        return False
    if not all(ut(t, set()) for t in range(len(K))):
        return None
    ki = {t: i for i, t in kie.items()}
    return [ki[t] for t in range(len(K))]


def folytonos(resz, egesz):
    n = len(resz)
    return any(egesz[i:i + n] == resz for i in range(len(egesz) - n + 1))


def szakaszai(regi, uj):
    """Az új alak azon (írásjellel határolt) héber szakaszai, amelyek szórendje a régihez képest változik."""
    a = [x[0] for x in szotokenek(regi)]
    ki = []
    for s in TAGOLO.split(uj):
        t = szotokenek(s)
        if len(t) >= 2 and not folytonos([x[0] for x in t], a):
            ki.append(t)
    return ki


def sorrend_valtozik(regi, uj, ok):
    a = [x[0] for x in szotokenek(regi)]
    c = [x[0] for x in szotokenek(uj)]
    if a == c or len(c) < 2:
        return False
    if sorted(a) == sorted(c) or ok == 'szorend':
        return True
    return not (len(a) == len(c) and sum(x != y for x, y in zip(a, c)) == 1) and len(a) >= 2 and ok == 'betucsere'


def vers_ws(v):
    M = macula()
    return M.get(v) or M.get(({'JSir': 'Sir', 'Sir': 'JSir'}.get(v[0], v[0]), v[1], v[2]))


def itel_vers(strong, T, v, elozmeny=''):
    """Egy vers, az új alak változó szakaszai → (ítélet, osztály, a vers szavai)."""
    ws = vers_ws(v)
    if not ws:
        return None
    S = strongok(strong)
    eredm = []
    for t in T:
        K = [{i: c for i, w in enumerate(ws) for c in [illesztes(tok, w, S)] if c is not None} for tok in t]
        lanc = reszsorozat(K) if all(K) else None
        mentett = False
        if lanc:
            it, idx = 'egyezik', lanc
        else:
            idx = mind(K) if all(K) else None
            it = 'ellentmond' if idx else 'hianyos'
            if idx and max(idx) - min(idx) + 1 > len(t) and tobbszavas_nev(t, S):
                idx, it = None, 'hianyos'          # a tulajdonnév szavai a versben külön, más értelemben állnak
            elif idx:
                L = []
                for tok in t:
                    # kiírt szóra utaló rövidítés csak akkor, ha a címszó szavaként a versben nem azonosítható
                    cimszo = tok[1] and any(m[1] in S and illesztes(tok, w, S) is not None for w in ws for m in w)
                    L.append({i: 0 for i, w in enumerate(ws) if laza(tok, w, S, '' if cimszo else elozmeny)})
                lazalanc = reszsorozat(L) if all(L) else None
                if lazalanc:
                    it, mentett = 'egyezik', True
        if idx and not mentett:
            koltseg = max(K[n][i] for n, i in enumerate(idx))
        else:
            koltseg = max([min(k.values()) for k in K if k] + [2 if any(x[1] for x in t) else 0])
        osz = ('teljes', 'elotag', 'rovidites')[koltseg]
        q = ''
        if idx:
            r = sorted(idx)
            q = ' '.join(''.join(m[2] for m in ws[i]) for i in (range(r[0], r[-1] + 1) if r[-1] - r[0] < 8 else r))
        szort = bool(idx) and max(idx) - min(idx) + 1 > len(t) + 3
        eredm.append((it, osz, q, mentett, szort))
    for cel in ('ellentmond', 'hianyos', 'egyezik'):
        x = [e for e in eredm if e[0] == cel]
        if x:
            return max(x, key=lambda e: ('teljes', 'elotag', 'rovidites').index(e[1]))


def itel(strong, regi, uj, versek, elozmeny=''):
    """versek: [(címke, MT-kulcs)] → dict(itelet, osztaly, vers, szavak, vegyes) vagy None (a szórend nem változik)."""
    T = szakaszai(regi, uj)
    if not T:
        return None
    L, latott = [], set()
    for cimke, v in versek:
        if v in latott:
            continue
        latott.add(v)
        e = itel_vers(strong, T, v, elozmeny)
        if e:
            L.append((e[0], e[1], cimke, e[2], e[3], e[4]))
    van = {x[0] for x in L}
    for cel in ('egyezik', 'ellentmond', 'hianyos'):
        x = [y for y in L if y[0] == cel]
        if x:
            x.sort(key=lambda y: y[4])           # a mentés nélküli egyezés elöl
            return dict(itelet=cel, osztaly=x[0][1], vers=x[0][2], szavak=x[0][3], vegyes=cel == 'egyezik' and 'ellentmond' in van,
                        mentett=x[0][4], szetszort=x[0][5])
    return dict(itelet='hianyos', osztaly='rovidites' if any(k[1] for t in T for k in t) else 'teljes', vers='', szavak='', vegyes=False,
                mentett=False, szetszort=False)


# ---------------------------------------------------------------- versek
def _karoli2mt():
    """{Károli-név: MT-kulcs} (a `csere_ir.mt2karoli` fordítottja)."""
    import glob
    ki = {}
    for p in sorted(glob.glob(os.path.join(REPO, 'konkordancia', 'Macula_heber_*.tsv'))):
        sorok = tsv(p)
        konyv = collections.Counter(d['karoli'].rsplit(' ', 1)[0] for d in sorok if d['karoli']).most_common(1)[0][0]
        for d in sorok:
            m = re.match(r'\S+ (\d+):(\d+)!', d['ref'])
            if m and d['karoli']:
                ki.setdefault(d['karoli'].split(';')[0], (konyv, int(m.group(1)), int(m.group(2))))
    for d in tsv('konkordancia/Karoli_versmegfeleltetes.tsv'):
        v = pv(d['igehely_mt'] if ' ' in d['igehely_mt'] else '%s %s' % (d['igehely_karoli'].rsplit(' ', 1)[0], d['igehely_mt']))
        if v:
            ki.setdefault(d['igehely_karoli'], v)
    return ki


K2M = None


def karbol(h):
    global K2M
    if K2M is None:
        K2M = _karoli2mt()
    return K2M.get(h) or pv(h)


def szoveg_versek(szoveg, a, b):
    """A cellában a csere [a, b) helyét követő hivatkozás-lánc, és a közvetlenül előtte álló hivatkozás (MT-számozás)."""
    s = B.lapit(szoveg)
    a, b = len(B.lapit(szoveg[:a])), len(B.lapit(szoveg[:b]))
    R = [r for r in B.hivatkozasok(s) if r['konyv']]
    ki = []
    elotte = [r for r in R if r['veg'] <= a]
    if elotte and re.fullmatch(r'[\s(:]*', s[elotte[-1]['veg']:a]):
        ki.append(elotte[-1])
    utana = [r for r in R if r['poz'] >= b]
    veg = b
    for n, r in enumerate(utana):
        koz = s[veg:r['poz']]
        if (n == 0 and (len(koz) > 60 or re.search('[א-ת]', koz))) or (n and not re.fullmatch(r'[\s,;:=+‖|]*(\d?\s?[A-Z][a-z]*\.?\s?)?', koz)):
            break
        ki.append(r)
        veg = r['veg']
    return [('%s %d:%d' % (r['konyv'], r['c'], r['v']), (r['konyv'], r['c'], r['v'])) for r in ki]


# ---------------------------------------------------------------- a lista
def kulcs_adat(k):
    s = re.search(r'strong=(H\d+)', k).group(1)
    sz = re.search(r'(?:sorszam|jelentes_szam)=([^|]+)', k).group(1)
    return s, sz.replace('sz', '') if sz != 'teljes' else 'teljes'


def lista():
    """A csere-lista sorai a fájlsor számával és a végső cellabeli helyükkel; a cellák végső szövege."""
    fej, R = None, []
    with open(os.path.join(ITT, 'csere', 'ki23_5.tsv'), encoding='utf-8', newline='') as f:
        for n, s in enumerate(f, 1):
            s = s.rstrip('\r\n')
            if not s or s.startswith('#'):
                continue
            m = s.split('\t')
            if fej is None:
                fej = m
                continue
            R.append(dict(zip(fej, m), sor=n))
    cellak = {}
    for s, sz in szakaszok().items():
        for n, d in sz.items():
            cellak['adat/bdb_szakaszok.tsv', 'strong=%s|sorszam=%s' % (s, n)] = d['szoveg']
    for s, L in magyar().items():
        for k, _, t in L:
            cellak['adat/forditasok.tsv', k] = t
    helyei = collections.defaultdict(list)
    for r in R:
        ck = (r['tabla'], r['kulcs'])
        t = cellak[ck]
        k = int(r['elofordulas'].split('/')[0])
        p = -1
        for _ in range(k):
            p = t.find(r['regi'], p + 1)
            assert p >= 0, ('a csere helye nincs meg', r['sor'])
        d = len(r['uj']) - len(r['regi'])
        for x in helyei[ck]:
            if x['poz'] > p:
                x['poz'] += d
        r['poz'] = p
        helyei[ck].append(r)
        cellak[ck] = t[:p] + r['uj'] + t[p + len(r['regi']):]
    return R, cellak


def mert_versek():
    ki = collections.defaultdict(list)
    for nev in ('mert_szorend.tsv', 'mert_betu.tsv', 'mert_igehely.tsv'):
        for d in itt(nev):
            if d['vers'] not in ('', '-'):
                ki[d['kulcs'], d['regi'], d['uj']].append(d['vers'])
    return ki


def tanu_versek(r, MV):
    ki = []
    for q in r['tanuk'].split(' ;; '):
        nev, hely = (q.split('::') + [''])[:2]
        if nev in ('MACULA_HEBER', 'TAHOT'):
            ki.append((hely, karbol(hely)))
        elif nev.startswith('BDB_VERS_'):
            ki += [(h, pv(h)) for h in MV.get((r['kulcs'], r['regi'], r['uj']), []) if pv(h)]
    return [x for x in ki if x[1]]


def indok_versek(r, cellak, SO):
    ki = []
    if r['regi_proba'].count('::') >= 2:
        ki += [(h, karbol(h)) for h in r['regi_proba'].split('::')[1].split('; ') if pv(h)]
    s, sz = kulcs_adat(r['kulcs'])
    for d in SO.get((s, sz), []):
        if d['uj'] and (d['uj'] in r['uj'] or r['uj'] in d['uj']):
            ki += [(d[o], pv(d[o])) for o in ('vers_hely', 'idezett_vers') if pv(d[o])]
    if r['tabla'].endswith('bdb_szakaszok.tsv'):
        ki += szoveg_versek(cellak[r['tabla'], r['kulcs']], r['poz'], r['poz'] + len(r['uj']))
    return [x for x in ki if x[1]]


def lapszavak():
    """Mint a `lap_nyitott.szavak()` (az a modul importkor ír, ezért másolat)."""
    ki = collections.defaultdict(dict)
    for d in tsv('adat/elofordulasok.tsv'):
        if d['id'] in LAPOK:
            for s in re.findall(r'\bH\d{4}\b', d['strong']):
                ki[s][d['id']] = 'gerinc'
    for m in LAPOK:
        with open(os.path.join(REPO, 'lexikon', m + '_TUDOMANYOS.md'), encoding='utf-8') as f:
            for s in set(re.findall(r'\bH\d{4}\b', f.read())):
                ki[s].setdefault(m, 'lapon')
    return ki


def merd():
    """A teljes lista mérése: [(sor, eredmény, forrás)] a szórendet változtató sorokra; és a sorok."""
    R, cellak = lista()
    MV = mert_versek()
    SO = collections.defaultdict(list)
    for d in itt('szorend_osszes.tsv'):
        SO[d['strong'], d['sorszam']].append(d)
    valt = [r for r in R if sorrend_valtozik(r['regi'], r['uj'], r['ok']) and szakaszai(r['regi'], r['uj'])]
    angol = collections.defaultdict(list)
    for r in valt:
        if r['tabla'].endswith('bdb_szakaszok.tsv'):
            angol[(kulcs_adat(r['kulcs'])[0], r['regi'], r['uj'])].append(r)
    ki = []
    for r in valt:
        s, sz = kulcs_adat(r['kulcs'])
        par = []
        if r['tabla'].endswith('forditasok.tsv'):
            par = [x for x in angol.get((s, r['regi'], r['uj']), []) if sz == 'teljes' or kulcs_adat(x['kulcs'])[1] == sz]
        V, forras = tanu_versek(r, MV), 'tanu'
        if not V:
            forras = 'indok'
            V = [v for x in par for v in indok_versek(x, cellak, SO)] + indok_versek(r, cellak, SO)
        elozmeny = cellak[r['tabla'], r['kulcs']][:r['poz']]
        ki.append((r, itel(s, r['regi'], r['uj'], V, elozmeny), forras, par))
    return ki, R


def fo():
    ki, R = merd()
    SZ = lapszavak()
    c = collections.Counter()
    sorok = []
    for r, e, forras, par in ki:
        s, sz = kulcs_adat(r['kulcs'])
        ny = 'magyar' if r['tabla'].endswith('forditasok.tsv') else 'angol'
        c[ny, e['itelet'], e['osztaly'], forras] += 1
        if e['vegyes']:
            c['vegyes'] += 1
        if e['mentett']:
            c['mentett'] += 1
            print('   MENTETT', s, sz, ny, r['sor'], '|', r['regi'], '→', r['uj'], '|', e['vers'])
        if e['itelet'] == 'ellentmond':
            sorok.append([s, sz, ny, r['sor'], r['regi'], r['uj'], e['vers'], forras, e['szavak'], e['itelet'], e['osztaly'],
                          '; '.join('%s:%s' % x for x in sorted(SZ.get(s, {}).items())), 'igen' if e['szetszort'] else ''])
    sorok.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    ossz = collections.Counter((e['itelet'], f) for _r, e, f, _p in ki)
    ir('ellentmondas.tsv', 'a KI23.5 szórendet változtató cseréi a megnevezett vers ellen (ellentmond sorok); vizsgált %d sor: %s; '
       'egyezik, de egy másik megnevezett vers ellentmond: %d; a mentő körrel egyezik: %d sor' % (
           len(ki), ', '.join('%s/%s %d' % (k + (n,)) for k, n in sorted(ossz.items())), c['vegyes'], c['mentett']),
       ['naplok/BEOLVASZTAS/bdb_igehely/csere/ki23_5.tsv', 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'],
       ['strong', 'szakasz', 'nyelv', 'fajlsor', 'regi', 'uj', 'vers', 'vers_forras', 'vers_szavai', 'itelet', 'osztaly', 'lap', 'szetszort'], sorok)
    for k, n in sorted(c.items(), key=str):
        print('   ', k, n)
    # angol–magyar pár
    it = {r['sor']: e['itelet'] for r, e, _f, _p in ki}
    elter = [(r['sor'], p['sor']) for r, e, _f, par in ki for p in par if (it[p['sor']] == 'ellentmond') != (e['itelet'] == 'ellentmond')]
    parsor = {p['sor'] for r, e, _f, par in ki for p in par}
    print('pár-eltérés (magyar sor, angol sor):', elter)
    print('pár nélküli magyar sorok:', [(r['sor'], r['kulcs'], e['itelet']) for r, e, _f, par in ki
                                         if r['tabla'].endswith('forditasok.tsv') and not par])
    print('magyar pár nélküli ellentmondó angol sor:', sum(1 for r, e, _f, _p in ki if r['tabla'].endswith('szakaszok.tsv')
                                                          and e['itelet'] == 'ellentmond' and r['sor'] not in parsor))
    tapadt(R)


# ---------------------------------------------------------------- tapadt kihagyásjel
JEL = re.compile('\u0597{2,}')


def tapad(t):
    """A nem önálló jelek: (egyezés, elöl tapad?, hátul tapad?). Tapad: héber jel (betű, pont) vagy ׳ áll mellette."""
    ki = []
    for m in JEL.finditer(t):
        a = t[m.start() - 1] if m.start() else ' '
        b = t[m.end()] if m.end() < len(t) else ' '
        h = lambda x: '\u0591' <= x <= '\u05f4' and x != '\u05be'
        if h(a) or h(b):
            ki.append((m, h(a), h(b)))
    return ki


def tapadt(R):
    import kihagyas
    ki = []
    for r in R:
        T = tapad(r['uj'])
        if not T:
            continue
        s, sz = kulcs_adat(r['kulcs'])
        jelek = JEL.findall(r['uj'])
        tiszta = ' '.join(JEL.sub('', r['uj']).split())
        g = kihagyas.gepi_hely(s, tiszta, len(jelek))
        if g:
            hely, fajl, idezet = g
            javasolt = kihagyas.beszur(tiszta, hely, jelek)
            tok = tiszta.split(' ')
            szomsz = '; '.join('%s … %s' % (tok[h - 1] if h else '^', tok[h] if h < len(tok) else '$') for h in hely)
        else:
            javasolt, szomsz, fajl, idezet = '', 'gépi hely nincs', '', ''
        ki.append([s, sz, 'magyar' if 'forditasok' in r['tabla'] else 'angol', r['sor'], r['regi'], r['uj'],
                   '+'.join(('elöl' if a else '') + ('+' if a and b else '') + ('hátul' if b else '') for _m, a, b in T),
                   'igen' if tapad(r['regi']) else 'nem', szomsz, javasolt, fajl, idezet])
    ir('kihagyas_tapadt.tsv', 'a csere-lista új alakjában nem önállóan álló kihagyásjelek (elöl/hátul: a jel mely oldalán tapad)',
       ['naplok/BEOLVASZTAS/bdb_igehely/csere/ki23_5.tsv'],
       ['strong', 'szakasz', 'nyelv', 'fajlsor', 'regi', 'uj', 'tapad', 'regi_is_tapadt', 'sefaria_szomszedok', 'javasolt_uj',
        'sefaria_fajl', 'idezet'], ki)
    for x in ki:
        print('   TAPADT', x[:10])


if __name__ == '__main__':
    fo()
