"""igehely.py — a BDB hibás igehely-hivatkozásainak ítélete a mai szövegen (F241 KI23.5, D56/D62/D86; írás nélkül).

Mért halmaz: az `adat/bdb_vers_jelentes.tsv` minden ószövetségi hivatkozása, ahol a szócikk szava (Macula-Strong, aliasszal)
nincs a versben, vagy a vers nem létezik. Tanúk: a Sefaria-BDB ugyanazon a ponton (egyező szomszédos hivatkozások között), és a
héber vers. Szabály: `naplok/KOZVETETT_TANU_meres/JELENTES.md` 7. pont, „Igehely”.
  IG2  = két tanú: a Sefaria a ponton más helyet ír, a szó ott áll, a mait semmi nem igazolja
  IG44 = egy tanú: csak a kiírt héber szó és a címszó együtt áll egyetlen számcsere-helyen (D86: egyenként nézendő)
Kimenet: igehely_osszes.tsv (minden nem „a mai jó” ítélet), igehely_meres.tsv; az `igehely_vak.py`-n át igehely_kiesett.tsv,
vakfolt_jelolt.tsv, vakfolt_szamlalo.tsv (ami eddig szó nélkül esett ki, okkal; a számlálás zárását ellenőrzi). A csere végrehajthatóságát (az új szövegben csak
a szándékolt hivatkozás változik) a `cserel` függvény a hivatkozás-felismerő újrafuttatásával ellenőrzi."""
import collections
import difflib
import random
import re
import sys

from kozos import (alias, betu, ir, itt, macula, mater, pv, sefaria, snum, st, strongok, szakaszok, tsv, versstrong, versszavak)
from szorend import lap
import bdb_sefaria_tanu as ST  # noqa: E402
import bdb_szelet as B  # noqa: E402
import igehely_vak  # noqa: E402

C = collections.Counter
MK, VS, VB = macula(), versstrong(), versszavak()
VM = {k: {mater(f) for f in v} for k, v in VB.items()}
OT = {k[0] for k in MK}

# ---------------------------------------------------------------- rokon szó (OSHL-etimológia, közös BDB-szócikk)
BID, GY, OID = collections.defaultdict(set), collections.defaultdict(set), {}
_os = tsv('konkordancia/OSHL_lexikalis_index.tsv')
for _d in _os:
    OID[_d['oshl_id']] = snum(_d['strong'])
for _d in _os:
    _s = snum(_d['strong'])
    BID[_d['bdb_id']].add(_s)
    _c = OID.get(_d['etym_cel'])
    if _c and _s:
        GY[_s].add(_c)
        GY[_c].add(_s)
STBID = collections.defaultdict(set)
for _b, _v in BID.items():
    for _s in _v:
        STBID[_s].add(_b)
LEM = collections.defaultdict(C)
for _ws in MK.values():
    for _w in _ws:
        for _m in _w:
            if _m[1]:
                LEM[_m[1]][betu(_m[3])] += 1
FO = {s: c.most_common(1)[0][0] for s, c in LEM.items()}


def rokon(s):
    a = {s} | alias().get(s, set())
    b = set(a)
    for x in a:
        b |= GY.get(x, set())
        for y in STBID.get(x, ()):
            b |= BID[y]
    for x in sorted(GY.get(s, ()))[:8]:
        if len(GY.get(x, ())) <= 25:
            b |= GY.get(x, set())
    return b - a


# ---------------------------------------------------------------- a hivatkozások a mai szövegben és a versjelentés-tábla feloldása
_VJ = collections.defaultdict(list)
for _d in tsv('adat/bdb_vers_jelentes.tsv'):
    _VJ[_d['strong']].append(_d)
_REF = {}


def hivatkozasok(strong):
    """[dict(poz, veg, nyers, vers (MT, tuple vagy None), sorszam, mod, okkod)] a szócikk lapított szövegében."""
    if strong not in _REF:
        s, ofs, refs = lap(strong)
        hat = sorted((a, b, n) for n, (a, b) in ofs.items())
        ki = []
        for r in refs:
            n = next((n for a, b, n in hat if a <= r['poz'] < b), None)
            if n is None:
                continue
            ki.append(dict(poz=r['poz'], veg=r['veg'], nyers=r['nyers'], vers=(r['konyv'], r['c'], r['v']), sorszam=n,
                           mod=r['konyv_mod'], okkod=r['okkod'], vj=None))
        v = sorted(_VJ.get(strong, []), key=lambda d: int(d['poz']))
        sm = difflib.SequenceMatcher(None, [(x['sorszam'], x['nyers'].strip(' ,')) for x in ki],
                                     [(d['szakasz_sorszam'], d['nyers'].strip(' ,')) for d in v], autojunk=False)
        for t, a, b, c, d in sm.get_opcodes():
            if t == 'equal':
                for i in range(b - a):
                    q = v[c + i]
                    ki[a + i]['vj'] = q
                    if pv(q['mt_vers']):
                        ki[a + i]['vers'] = pv(q['mt_vers'])
        _REF[strong] = ki
    return _REF[strong]


LINK = re.compile(r'data-ref="([^"]+)"')
LINKF = re.compile(r'<a\b[^>]*?data-ref="([^"]+)"[^>]*>(.*?)</a>', re.S)
DREF = re.compile(r' (\d+):(\d+)(?:-[\d:]+)?$')
EGYFEJEZETES = ('Obadiah',)
_ILL = {}
_LINKEK = {}


def linkek(strong):
    """A Sefaria-szócikkek linkjei: [(fájl, [(vers, felirat_jo, felirat, (szöveg, kezdet, vég))])]. A `felirat_jo` azt mondja,
    hogy a link KIÍRT száma (fejezet:vers, vagy puszta vers a megelőző felirat fejezetével) a link céljának száma-e: a tanú a
    mű kiírt szava, nem a linkelés (a `data-ref` javított lehet)."""
    if strong not in _LINKEK:
        ki = []
        for rid, hw, t, fajl in sefaria().get(snum(strong), []):
            # `fej`: az utoljára kiírt fejezet (a megelőző hivatkozásé, a specifikáció szerint). `kfej`: ugyanez úgy, hogy a
            # zárójelben álló hivatkozás fejezete a zárójel után nem öröklődik; csak a jelentés különbség-listájához
            L, fej, kfej, verem, eddig = [], None, None, [], 0
            for m in LINKF.finditer(t):
                for jel in re.findall(r'[()]', re.sub('<[^>]+>', '', t[eddig:m.start()])):
                    if jel == '(':
                        verem.append(kfej)
                    elif verem:
                        kfej = verem.pop()
                eddig = m.end()
                v = ST.ref_versek(m.group(1))
                q = pv(v[0]) if v else None
                felirat = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', m.group(2))).strip()
                tiszta = felirat.split('(')[0]
                cv = CVF.search(tiszta)
                szamok = re.findall(r'\d+', tiszta)
                kirt = None
                if cv:
                    irt = kirt = (int(cv.group(1)), int(cv.group(2)))
                    fej = kfej = irt[0]
                elif szamok:
                    egy = 1 if m.group(1).startswith(EGYFEJEZETES) else None
                    irt, kirt = (egy or fej, int(szamok[-1])), (egy or kfej, int(szamok[-1]))
                else:
                    irt = None
                if not q:
                    continue
                d = DREF.search(m.group(1))
                cel = (int(d.group(1)), int(d.group(2))) if d else ()
                L.append((q, irt == cel, felirat, (t, m.start(), m.end()), kirt == cel))
            if L:
                ki.append((fajl, L))
        _LINKEK[strong] = ki
    return _LINKEK[strong]


def illeszt(strong):
    """i -> (a Sefaria hivatkozása ugyanazon a ponton, fájl, 'egyenlo' | 'csere' | 'cv', a felirat jó-e, a felirat,
    (a szöveg, a link kezdete, vége), jó volna-e a zárójelen kívüli fejezettel)"""
    if strong in _ILL:
        return _ILL[strong]
    mi = [x['vers'] for x in hivatkozasok(strong)]
    ki = {}
    for fajl, K in linkek(strong):
        L = [x[0] for x in K]
        ops = difflib.SequenceMatcher(None, mi, L, autojunk=False).get_opcodes()
        for n, (t_, a, b, c, d) in enumerate(ops):
            if t_ == 'equal':
                for i in range(b - a):
                    ki[a + i] = (L[c + i], fajl, 'egyenlo') + K[c + i][1:]
            elif t_ == 'replace' and b - a == d - c and 0 < n < len(ops) - 1 and b - a <= 3:
                for i in range(b - a):
                    ki.setdefault(a + i, (L[c + i], fajl, 'csere') + K[c + i][1:])
        # csak a könyvnév más, a fejezet:vers sorozat legalább három egymást követő helyen azonos
        for m in difflib.SequenceMatcher(None, [x and x[1:] for x in mi], [x[1:] for x in L], autojunk=False).get_matching_blocks():
            if m.size >= 3:
                for i in range(m.size):
                    ki.setdefault(m.a + i, (L[m.b + i], fajl, 'cv') + K[m.b + i][1:])
    _ILL[strong] = ki
    return ki


def szamcsere(v):
    """Tipikus számelírások: elhagyott, betoldott, cserélt vagy felcserélt számjegy; ±1 fejezet; fejezet és vers felcserélve."""
    k, c, x = v
    ki = set()

    def num(n):
        s = str(n)
        o = set()
        if len(s) >= 2:
            for i in range(len(s) - 1):
                o.add(s[:i] + s[i + 1] + s[i] + s[i + 2:])
            for i in range(len(s)):
                o.add(s[:i] + s[i + 1:])
        for i in range(len(s)):
            for z in '0123456789':
                o.add(s[:i] + z + s[i + 1:])
        for z in '123456789':
            o.add(z + s)
        for z in '0123456789':
            o.add(s + z)
        return {int(q) for q in o if q and q[0] != '0' and int(q) != n and int(q) <= 176}
    for a in num(c) | {c - 1, c + 1}:
        ki.add((k, a, x))
    for a in num(x):
        ki.add((k, c, a))
    ki.add((k, x, c))
    return {q for q in ki if q in MK}


HSZO = re.compile('[\u0591-\u05f2]+')


def szegmens(s, poz):
    t = s[max(0, poz - 160):poz]
    return t[max(t.rfind(';'), t.rfind('—'), t.rfind('. ')) + 1:]


_KS = {}


def karoli_szama(v):
    """Az MT-vers Károli-száma a versjelentés-tábla szerint (None, ha nem ismert)."""
    if not _KS:
        for l in _VJ.values():
            for d in l:
                a, b = pv(d['mt_vers']), pv(d['karoli_vers'])
                if a and b:
                    _KS.setdefault(a, b)
    return _KS.get(v)


# A zárójeles igehelyek zárt listája (a gazda, 2026-12-24): a puszta versszám fejezete itt a zárójelen KÍVÜLI megelőző
# hivatkozásé. Az `itelet_kezi.tsv` „zárójeles igehely” indokú, igazolt IG2 sorai; más „a mait írja” sor nyitva marad.
ZARTJELES = {(d['strong'], d['sorszam'], d['regi'], d['uj']) for d in itt('itelet_kezi.tsv')
             if d['csoport'] == 'IG2' and d['itelet'] == 'igazolt' and d['indok'].startswith('zárójeles igehely')}


def itel(strong, i):
    """Egy hivatkozás ítélete a mai szövegben."""
    refs = hivatkozasok(strong)
    x = refs[i]
    s = lap(strong)[0]
    v, S, sn = x['vers'], strongok(strong), snum(strong)
    rok = rokon(sn)
    seg = szegmens(s, x['poz'])
    r = dict(strong=strong, i=i, sorszam=x['sorszam'], nyers=x['nyers'], vers=v, letezik=v in MK, mod=x['mod'], okkod=x['okkod'],
             kornyezet=s[max(0, x['poz'] - 130):x['veg'] + 40])
    sz = VS.get(v, set())
    lem = FO.get(sn, '')
    r['szo'] = bool(sz & S)
    r['rokon'] = bool(sz & rok) or bool(lem) and any(FO.get(y) == lem for y in sz)
    hs = [h for h in (betu(w) for w in HSZO.findall(seg)) if len(h) >= 3]
    r['heber'] = v in VB and any(h in VB[v] or (len(h) >= 4 and mater(h) in VM[v]) for h in hs)
    r['szomszed'] = any(VS.get((v[0], v[1], v[2] + d), set()) & S for d in (-1, 1))
    q = illeszt(strong).get(i)
    r['sef'] = 'nincs' if q is None else 'azonos' if q[0] == v else 'más'
    r['sefv'], r['fajl'] = (q[0], q[1]) if q else (None, '')
    r['sef_szo'] = bool(q and VS.get(q[0], set()) & S)
    h4 = {h for h in hs if len(h) >= 4}
    r['uj_heber'] = bool(q and any(h in VB.get(q[0], ()) for h in h4) and not any(h in VB.get(v, ()) for h in h4))
    r['csere'] = sorted(z for z in szamcsere(v) if VS[z] & S and any(h in VB[z] for h in h4)) \
        if not any(h in VB.get(v, ()) for h in h4) else []
    r['cimszo_csere'] = sorted(z for z in szamcsere(v) if VS[z] & S)
    if r['sef'] == 'más':
        if r['heber'] or r['rokon']:
            d = 'ellentmondó: a Sefaria mást, a vers a mait'
        elif not r['sef_szo'] and r['uj_heber'] and not r['szomszed']:
            d = 'két tanú (a kiírt héber szó)'
        elif not r['sef_szo']:
            d = 'egy tanú: a Sefaria mást ír, a szó ott sincs'
        elif karoli_szama(r['sefv']) == v or karoli_szama(v) == r['sefv']:
            d = 'két tanú, a két szám a héber és a Károli-számozás párja'
        elif r['sefv'][:2] == v[:2] and abs(r['sefv'][2] - v[2]) == 1:
            d = 'két tanú, a szó a mai szám szomszédjában áll'
        elif r['csere'] and r['sefv'] not in r['csere']:
            d = 'ellentmondó: a kiírt héber szó harmadik helyen áll'
        else:
            d = 'két tanú'
    elif r['sef'] == 'azonos':
        d = 'a mű is ezt írja' if not r['letezik'] else 'a mai jó: Sefaria'
        if len(r['csere']) == 1 and not r['heber'] and not r['rokon']:
            d = 'a mű is ezt írja, a kiírt héber szó máshol áll'
    elif r['heber']:
        d = 'a mai jó: a kiírt héber szó'
    elif r['rokon']:
        d = 'gyenge: rokon szó'
    elif len(r['csere']) == 1 and not r['szomszed']:
        d = 'egy tanú: a kiírt héber szó'
    else:
        d = 'eldöntetlen'
    # a Tízparancsolat kétféle versbeosztása (KI22.16): a +3 vers nem hiba
    cel = r['sefv'] if r['sef'] == 'más' else r['csere'][0] if len(r['csere']) == 1 else None
    if d in CSOPORT and cel and cel[:2] == v[:2] and cel[2] == v[2] + 3 and \
            (v[:2] == ('5Móz', 5) and v[2] >= 17 or v[:2] == ('2Móz', 20) and v[2] >= 13):
        d = 'számozási gyanú: a Tízparancsolat kétféle beosztása'
    # az 1. vak kör lelete (H1137): „3 Ezra 5:26” = az apokrif 3Ezsdrás; a számot a könyvnév elől nem választjuk el
    if d in CSOPORT and re.match(r'(Ezra|Macc|Esdr)', x['nyers']) and re.search(r'(?:^|[\s(])[1-4] $', s[:x['poz']][-4:]):
        d = 'apokrif könyv lehet (szám áll a könyvnév előtt)'
    r['felirat'] = q[4] if q else ''
    if d in CSOPORT and r['sef'] == 'más' and not q[3] \
            and not (q[6] and (strong, x['sorszam'], x['nyers'], uj_nyers(x, r['sefv'])) in ZARTJELES):
        if q[6]:
            r['felirat'] += ' (a zárójelen kívüli fejezettel az új számot írná)'
        d = 'a Sefaria kiírt szövege a mait írja, csak a linkje javított'
    r['d'] = d
    return r


# ---------------------------------------------------------------- végrehajtás a szövegen
KONYV_EN = {'1Móz': 'Gen', '2Móz': 'Exod', '3Móz': 'Lev', '4Móz': 'Num', '5Móz': 'Deut', 'Józs': 'Josh', 'Bír': 'Judg', 'Ruth': 'Ruth',
            '1Sám': '1Sam', '2Sám': '2Sam', '1Kir': '1Kin', '2Kir': '2Kin', '1Krón': '1Chr', '2Krón': '2Chr', 'Ezsd': 'Ezra',
            'Neh': 'Neh', 'Eszt': 'Esth', 'Jób': 'Job', 'Zsolt': 'Psa', 'Péld': 'Prov', 'Préd': 'Eccl', 'Én': 'Song', 'Ézs': 'Isa',
            'Jer': 'Jer', 'JSir': 'Lam', 'Ez': 'Ezek', 'Dán': 'Dan', 'Hós': 'Hosea', 'Jóel': 'Joel', 'Ámós': 'Amos', 'Abd': 'Obad',
            'Jón': 'Jonah', 'Mik': 'Micah', 'Náh': 'Nahum', 'Hab': 'Hab', 'Sof': 'Zeph', 'Hag': 'Hag', 'Zak': 'Zech', 'Mal': 'Mal'}
CV = CVF = re.compile(r'(\d+):(\d+)')


def uj_nyers(x, uj):
    """A hivatkozás új szövege; '' ha a felismerő alakjában nem írható (öröklött könyv cseréje, folytatás)."""
    n, v = x['nyers'], x['vers']
    if x['mod'] == 'folytatas':
        m = re.search(r'\d+', n)
        if uj[0] != v[0] or uj[1] != v[1] or not m:
            return ''
        return n[:m.start()] + str(uj[2]) + n[m.end():]
    m = list(CV.finditer(n))
    if len(m) != 1:
        return ''
    m = m[0]
    szam = '%d:%d' % (uj[1], uj[2])
    if uj[0] == v[0]:
        return n[:m.start()] + szam + n[m.end():]
    return KONYV_EN[uj[0]] + ' ' + szam + n[m.end():]


def verslista(strong, csere=None):
    """A szócikk hivatkozásai a felismerővel; `csere`: {sorszám: új szakaszszöveg}."""
    s = ''
    for n, d in szakaszok()[strong].items():
        t = B.lapit((csere or {}).get(n, d['szoveg']))
        s += (' ' if s else '') + t
    return [(r['konyv'], r['c'], r['v'], r['nyers']) for r in B.hivatkozasok(s)]


def hely_a_szakaszban(strong, i):
    """→ (hanyadik, darab): az i. hivatkozás `nyers` alakja a nyers szakaszszövegben."""
    x = hivatkozasok(strong)[i]
    s, ofs, _ = lap(strong)
    a = ofs[x['sorszam']][0]
    szoveg = szakaszok()[strong][x['sorszam']]['szoveg']
    db = [m for m in range(len(szoveg)) if szoveg.startswith(x['nyers'], m)]
    lapos = [m for m in range(len(s[a:ofs[x['sorszam']][1]])) if s.startswith(x['nyers'], a + m)]
    if len(db) != len(lapos) or x['poz'] - a not in lapos:
        return 0, len(db)
    return lapos.index(x['poz'] - a) + 1, len(db)


def _csere_szoveg(szoveg, regi, uj, k):
    p = -1
    for _ in range(k):
        p = szoveg.find(regi, p + 1)
    return szoveg[:p] + uj + szoveg[p + len(regi):]


def vegrehajt(strong, celok):
    """`celok`: {i: (új vers)} egy szócikkben. → {i: (regi, uj, hanyadik, darab, akadály, kíséret)}

    Minden csere után a felismerő újraolvassa a szócikket. Írható, ha minden megváltozott hivatkozás a saját igazolt célversére
    kerül; az öröklött könyvnév miatt elmozduló, ma jó hivatkozás elé a mai könyve kiíródik (`kíséret`), ha ott a szó áll."""
    H = hivatkozasok(strong)
    ki, szov = {}, {}
    alap = [x[:3] for x in verslista(strong)]
    # a felismerő listája és a H listája azonos sorrendű; a sziglával szűrt helyek H-ban nincsenek benne
    s = lap(strong)[0]
    osszes = B.hivatkozasok(s)
    poz = {r['poz']: n for n, r in enumerate(osszes)}
    idx = [poz[x['poz']] for x in H]
    vissza = {n: j for j, n in enumerate(idx)}
    S = strongok(strong)
    mai = list(alap)
    for i in sorted(celok):
        x, uj = H[i], tuple(celok[i])
        if mai[idx[i]] == uj:
            ki[i] = (x['nyers'], '', 0, 0, '', 'egy előző csere rendezi (öröklött könyvnév)')
            continue
        n = uj_nyers(dict(x, vers=mai[idx[i]]), uj)
        if not n:
            ki[i] = (x['nyers'], '', 0, 0, 'az alak nem írható (folytatás vagy összetett hivatkozás)', '')
            continue
        k, db = hely_a_szakaszban(strong, i)
        if not k:
            ki[i] = (x['nyers'], n, 0, db, 'a hely a nyers szakaszban nem azonosítható', '')
            continue
        lepesek = [(i, x['nyers'], n)]
        kiserok, akadaly = [], ''
        for _ in range(4):
            proba = {q: list(l) for q, l in szov.items()}
            for j, r_, u_ in lepesek:
                sz = H[j]['sorszam']
                proba.setdefault(sz, []).append((H[j]['poz'], r_, u_))
            b = [y[:3] for y in verslista(strong, _uj_szovegek(strong, proba))]
            if len(b) != len(mai):
                akadaly = 'a csere más hivatkozás felismerését is megváltoztatja'
                break
            rossz = []
            for m, (u, w) in enumerate(zip(mai, b)):
                if u == w or m == idx[i]:
                    continue
                j = vissza.get(m)
                if j is not None and j in celok and tuple(celok[j]) == w:
                    continue
                # egy lánc: a sorban következő cél már a jó könyvet örökli, a számát a saját cseréje írja át
                if j is not None and j > i and j in celok and tuple(celok[j])[0] == w[0] and u[1:] == w[1:] \
                        and {(strong, H[x]['sorszam'], H[x]['nyers']) for x in (i, j)} <= {z[:3] for z in ZARTJELES}:
                    continue
                rossz.append((m, j, u))
            if b[idx[i]] != uj:
                akadaly = 'a felismerő mást olvas: %s' % (b[idx[i]],)
                break
            if not rossz:
                break
            m, j, u = rossz[0]
            y = H[j] if j is not None else None
            if y is None or y['mod'] != 'orokolt' or u not in MK or not VS[u] & S or not hely_a_szakaszban(strong, j)[0] \
                    or any(l[0] == j for l in lepesek):
                akadaly = 'a csere más, nem igazolt hivatkozást is elmozdít (öröklött könyvnév)'
                break
            lepesek.append((j, y['nyers'], KONYV_EN[u[0]] + ' ' + y['nyers']))
            kiserok.append(j)
        else:
            akadaly = 'a csere négynél több hivatkozást mozdít el'
        if akadaly:
            ki[i] = (x['nyers'], n, k, db, akadaly, '')
            continue
        szov = proba
        mai = b
        ki[i] = (x['nyers'], n, k, db, '', '|'.join('%d' % j for j in kiserok))
        for j in kiserok:
            kk, dd = hely_a_szakaszban(strong, j)
            ki['k%d' % j] = (H[j]['nyers'], KONYV_EN[H[j]['vers'][0]] + ' ' + H[j]['nyers'], kk, dd, '', 'kísérő: %d' % i)
    return ki


def _uj_szovegek(strong, proba):
    """{sorszám: a szakasz új szövege}; `proba`: {sorszám: [(lapos pozíció, régi, új)]}"""
    s, ofs, _ = lap(strong)
    ki = {}
    for sz, l in proba.items():
        a, b = ofs[sz]
        t = s[a:b]
        for p, r_, u_ in sorted(l, reverse=True):
            assert t.startswith(r_, p - a), (strong, sz, r_)
            t = t[:p - a] + u_ + t[p - a + len(r_):]
        ki[sz] = t
    return ki


BEM = ['adat/bdb_szakaszok.tsv', 'adat/bdb_vers_jelentes.tsv', 'adat/forditasok.tsv']


CSOPORT = {'két tanú': 'IG2', 'két tanú (a kiírt héber szó)': 'IG2H', 'két tanú, a szó a mai szám szomszédjában áll': 'IG2SZ',
           'két tanú, a két szám a héber és a Károli-számozás párja': 'IG2K', 'egy tanú: a kiírt héber szó': 'IG44'}


def futtat():
    ig229 = {(d['strong'], d['regi']): d for d in tsv('naplok/TANU_meres/igehely.tsv')}
    regi = {(d['strong'], d['hely']): d for d in tsv('naplok/KOZVETETT_TANU_meres/hiv_sorok.tsv')}
    c, ki = C(), []
    for strong in szakaszok():
        H, L = hivatkozasok(strong), []
        for i, x in enumerate(H):
            v = x['vers']
            if v[0] not in OT or x['okkod'].startswith('sigla') or (v in MK and VS[v] & strongok(strong)):
                continue
            r = itel(strong, i)
            c[r['d'], 'létezik' if r['letezik'] else 'nem létező vers'] += 1
            if r['d'].startswith('a mai jó') or (r['letezik'] and r['d'] in ('gyenge: rokon szó', 'eldöntetlen')):
                continue
            r['uj'] = r['sefv'] if r['sef'] == 'más' else r['csere'][0] if len(r['csere']) == 1 else None
            L.append(r)
        cel = {r['i']: r['uj'] for r in L if r['d'] in CSOPORT}
        V = vegrehajt(strong, cel) if cel else {}
        for r in L:
            i, v, uj = r['i'], r['vers'], r['uj']
            regi_, n, k, db, ak, kis = V.get(i, (r['nyers'], '', 0, 0, '', ''))
            cs = CSOPORT.get(r['d'], 'nyitott')
            if cs == 'IG44' and not regi.get((strong, st(v)), {}).get('dontes', '').startswith('gyanús'):
                cs = 'IG44U'        # a D86 44 soros listáján nem szerepelt
            a, b = ig229.get((strong, st(v))), regi.get((strong, st(v)))
            ki.append([strong, r['sorszam'], i, regi_, n if not ak else '', k, db, st(v), st(uj) if uj else '',
                       'igen' if r['letezik'] else 'nem', r['d'], cs if not ak else 'nyitott', ak, kis, r['mod'], r['sef'], r['fajl'],
                       '|'.join(st(z) for z in r['csere']), '%s:%s' % (a['osztaly'], a['uj']) if a else '',
                       b['dontes'] if b else '', r['kornyezet'], r['felirat']])
        for kk, (regi_, n, k, db, ak, kis) in V.items():
            if isinstance(kk, str):
                j = int(kk[1:])
                ki.append([strong, H[j]['sorszam'], j, regi_, n, k, db, st(H[j]['vers']), st(H[j]['vers']), 'igen',
                           'kísérő: a mai könyvnév kiírása', 'KISERO', '', kis, H[j]['mod'], '', '', '', '', '', '', ''])
    fej = ['strong', 'sorszam', 'hiv', 'regi', 'uj', 'hanyadik', 'darab', 'regi_vers', 'uj_vers', 'letezik', 'dontes', 'csoport', 'akadaly',
           'kiseret', 'konyv', 'sefaria', 'sefaria_fajl', 'szamcsere', 'ki229', 'regi_dontes', 'kornyezet', 'sefaria_felirat']
    ir('igehely_osszes.tsv', 'a BDB azon igehelyei, ahol a szócikk szava nincs a versben (a „mai jó” ítéletek nélkül)', BEM, fej, ki)
    for k, n in c.most_common():
        print('   ', n, k)
    print('   ', *C((r[11], r[12]) for r in ki).most_common(30), sep='\n    ')
    van = {(r[0], r[7]): r[8] for r in ki if r[11] in CSOPORT.values()}
    J = [d for d in ig229.values() if d['beirhato'] == 'igen']
    print('    KI22.9 387-ből most írható csoportban, azonos új verssel:', sum(van.get((d['strong'], d['regi'])) == d['uj'] for d in J))
    # a szó nélkül elhagyott helyek kimutatása, zárás-ellenőrzése és második illesztési köre
    igehely_vak.kiir(sys.modules[__name__], ki)
    return ki


def meres():
    """Tévedés ismert jó hivatkozásokon: a szó a mai versben áll; hányszor ír a Sefaria a ponton mást, és tévesen. A
    szabály vakpróbája: egy jó hivatkozás számát elrontva a szabály a jót adja-e vissza."""
    c = C()
    rnd = random.Random(241)
    for strong in szakaszok():
        S = strongok(strong)
        L = hivatkozasok(strong)
        ill = illeszt(strong)
        for i, x in enumerate(L):
            v = x['vers']
            if v not in MK or not VS[v] & S or x['okkod']:
                continue
            q = ill.get(i)
            c['a Sefaria a ponton (ismert jó hely)', 'jó' if q and q[0] == v else 'nincs' if not q else 'eltér'] += 1
            if q and q[0] != v:
                c['az eltérőnél a szó a Sefaria helyén is áll', 'igen' if VS.get(q[0], set()) & S else 'nem'] += 1
            # rontott próba: a szám elírva úgy, hogy a szó ott ne álljon (az írandó hibafajta)
            if q and rnd.random() < 0.2:
                j = [z for z in sorted(szamcsere(v)) if not VS[z] & S and not any(VS.get((z[0], z[1], z[2] + e), set()) & S for e in (-1, 1))]
                if not j:
                    continue
                w = rnd.choice(j)
                mi = [y['vers'] for y in L]
                mi[i] = w
                jo = set()
                for rid, hw, t, fajl in sefaria().get(snum(strong), []):
                    K = [z for z in (pv(u[0]) for m in LINK.finditer(t) for u in [ST.ref_versek(m.group(1))] if u) if z]
                    ops = difflib.SequenceMatcher(None, mi, K, autojunk=False).get_opcodes()
                    for n, (t_, a, b, d, e) in enumerate(ops):
                        if a <= i < b and t_ == 'replace' and b - a == e - d and 0 < n < len(ops) - 1 and b - a <= 3:
                            jo.add(K[d + i - a])
                jo = {z for z in jo if VS.get(z, set()) & S}
                c['elrontott hivatkozás visszakövetése (Sefaria + vers)',
                  'jó' if jo == {v} else 'nem dönt' if not jo else 'eltér'] += 1
    sorok = []
    for nev in sorted({k[0] for k in c}):
        d = {k[1]: n for k, n in c.items() if k[0] == nev}
        j, e = d.get('jó', d.get('nem', 0)), d.get('eltér', d.get('igen', 0))
        sorok.append([nev, j, j + e, '%d/%d' % (j, j + e), '%.2f' % (100 * j / max(1, j + e)),
                      '; '.join('%s %d' % z for z in sorted(d.items()))])
    ir('igehely_meres.tsv', 'ismert jó BDB-hivatkozások', BEM[:2], ['meres', 'helyes', 'osszes', 'szampar', 'szazalek', 'reszlet'], sorok)
    for s in sorok:
        print('   ', *s)


if __name__ == '__main__':
    print('igehely')
    futtat()
    meres()
