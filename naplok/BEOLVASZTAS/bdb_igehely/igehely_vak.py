"""igehely_vak.py — a felismerő szó nélkül kiesett helyeinek kimutatása és második illesztési köre (F241 KI23.5, vakfolt).

Az `igehely.py` `futtat()` hívja (`kiir`). Táblát nem ír, a mappába három listát:
  igehely_kiesett.tsv — minden ószövetségi hely, ahol a szócikk szava nincs a megadott versben, és a felismerő szó nélkül elhagyta
  vakfolt_jelolt.tsv  — a második körben javasolt új számok (ket_tanu / egy_tanu / nyitott)
  vakfolt_szamlalo.tsv — a zárás: vizsgált = talált hiba + nyitott + jogos + kiesett (eltérésnél megáll, semmit nem ír)

Második kör: a BDB-szakasz és a Sefaria-szócikk LÁTHATÓ szövege (nem a link célja) jelsorrá bontva (héber betűváz, könyvnév,
szám, latin szó); a hely a két oldali szomszéd jelek egyezésével keresendő, a blokkok hosszától függetlenül. Javaslat csak
egyértelmű ponton."""
import ast
import collections
import difflib
import functools
import glob
import json
import os
import re
import sys

from kozos import ITT, REPO, SEF_MAPPA, betu, ir, itt, pv, sefaria, sima, snum, st, strongok, szakaszok, tsv, ut
from magyar_par import PAR_KONYV, par_darab, par_jelek

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

# ---------------------------------------------------------------- jelsor
KONYVEK = dict(PAR_KONYV)
for _a, _k in (('1Ki', '1Kir'), ('2Ki', '2Kir'), ('1Kgs', '1Kir'), ('2Kgs', '2Kir'), ('1Sm', '1Sám'), ('2Sm', '2Sám'),
               ('1Chron', '1Krón'), ('2Chron', '2Krón'), ('Ps', 'Zsolt'), ('Pss', 'Zsolt'), ('Ψ', 'Zsolt'), ('Eccles', 'Préd'),
               ('Cant', 'Én'), ('Mich', 'Mik'), ('Ho', 'Hós'), ('Hos', 'Hós')):
    KONYVEK.setdefault(_a, _k)
# a `magyar_par` könyvkulcsai közül kettő a Macula/`igehely.KONYV_EN` alakjára hozva
KONYVEK = {a: {'Ám': 'Ámós', 'Sir': 'JSir'}.get(k, k) for a, k in KONYVEK.items()}
JEL_RX = re.compile(r'(?<![A-Za-z\u00c0-\u024f])(%s)(?![^\W\d_])|([\u0591-\u05f4\ufb1d-\ufb4f]+)|(\d+)(?:\s?:\s?(\d+))?|'
                    r'([^\W\d_]+)' % '|'.join(sorted((re.sub(r'^([1-5])', r'\1 ?', k) for k in KONYVEK), key=len, reverse=True)))
DARAB = re.compile(r'\s?(?:t\.|times?\b)')
JSZAM_E = re.compile(r'(?:^|[.—])\s*$')
JSZAM_U = re.compile(r'\.\s')
TOLTELEK = {'of', 'the', 'and', 'a', 'an', 'to', 'in', 'cf', 'f', 'ff', 'v', 'vv', 'so', 'as', 'with', 'for', 'is', 'on'}


def jelek(t):
    """[(fajta, kulcs, kezdet, vég, adat)]; fajta: 'B' könyv, 'H' héber, 'N' igehely/szám (adat = (fejezet vagy None, vers)), 'W'."""
    ki = []
    for m in JEL_RX.finditer(t):
        if m.group(1):
            k = KONYVEK[m.group(1).replace(' ', '')]
            ki.append(('B', k, m.start(), m.end(), None))
        elif m.group(2):
            h = betu(m.group(2))
            if h:
                ki.append(('H', h, m.start(), m.end(), None))
        elif m.group(3):
            # darabszám („×2”, „15 t.”) és jelentésszám („2.” mondat elején) nem igehely
            if not m.group(4) and (t[:m.start()].rstrip().endswith('×') or DARAB.match(t, m.end())
                                   or JSZAM_E.search(t[max(0, m.start() - 3):m.start()]) and JSZAM_U.match(t, m.end())):
                ki.append(('W', m.group(3), m.start(), m.end(), None))
                continue
            c, v = (int(m.group(3)), int(m.group(4))) if m.group(4) else (None, int(m.group(3)))
            ki.append(('N', '#%d' % v, m.start(), m.end(), (c, v)))
        else:
            ki.append(('W', m.group(5).lower(), m.start(), m.end(), None))
    return ki


def feloldas(J):
    """{index: (könyv, fejezet, vers, könyv kiírva, fejezet kiírva)} a jelsor számaira: a könyv és a fejezet öröklődik."""
    ki, konyv, fej = {}, None, None
    for i, (f, k, _, _, a) in enumerate(J):
        if f == 'B':
            konyv = k
        elif f == 'N':
            c, v = a
            if c is not None:
                fej = c
            ki[i] = (konyv, fej, v, i > 0 and J[i - 1][0] == 'B', c is not None)
    return ki


# ---------------------------------------------------------------- illesztés
W = 14
MIN_PONT = 7.0
ARANY = 0.75


def suly(j):
    if j[0] == 'H':
        return 3.0
    if j[0] == 'N':
        return 2.0
    if j[0] == 'B':
        return 1.5
    return 0.3 if j[1] in TOLTELEK else 1.0


def oldal(a, b, bal):
    """A hely egyik oldalán egyező jelek súlyozott pontszáma, és hogy a közvetlen szomszédság egyezik-e."""
    A = [x[1] for x in (a[::-1] if bal else a)]
    Bk = [x[1] for x in (b[::-1] if bal else b)]
    a2 = a[::-1] if bal else a
    pont, kozel = 0.0, False
    # a közvetlen szomszéd pontos egyezése külön pont: ez választja el a felsorolás szomszédos tagjait
    if A and Bk and A[0] == Bk[0] and suly(a2[0]) >= 1.0:
        pont += 2.0
    for i, j, n in difflib.SequenceMatcher(None, A, Bk, autojunk=False).get_matching_blocks():
        for k in range(n):
            x, y = i + k, j + k           # 0 = közvetlen szomszéd
            if abs(x - y) > 4:
                continue
            pont += suly(a2[x]) / ((1 + 0.3 * max(x, y)) * (1 + 0.3 * abs(x - y)))
            if x <= 1 and y <= 1:
                kozel = True
    return pont, kozel


def pontszam(A, t, S, u):
    l, lk = oldal(A[max(0, t - W):t], S[max(0, u - W):u], True)
    r, rk = oldal(A[t + 1:t + 1 + W], S[u + 1:u + 1 + W], False)
    # szélső hely: ahol mindkét oldalon elfogy a szöveg, ott a hiányzó szomszéd nem ellenérv
    lk = lk or (t == 0 and u == 0)
    rk = rk or (t == len(A) - 1 and u == len(S) - 1)
    jo = l + r >= MIN_PONT and ((lk and rk) or (lk and l >= 6.0) or (rk and r >= 6.0))
    return l + r, jo


def keres(A, t, cikkek):
    """`A` a saját jelsor, `t` a keresett szám indexe; `cikkek`: [(fájl, szöveg, jelsor, feloldás)].
    → (állapot, [(pont, fájl, szöveg, jelsor, u, feloldott)]); állapot: 'pont' | 'nem_egyertelmu' | 'nincs_horgony'."""
    kornyek = {x[1] for x in A[max(0, t - 4):t + 5]} - {A[t][1]}
    jeloltek = []
    for fajl, szoveg, S, F in cikkek:
        for u in F:
            if len(kornyek & {x[1] for x in S[max(0, u - 6):u + 7]}) < 1:
                continue
            p, jo = pontszam(A, t, S, u)
            jeloltek.append((p, jo, fajl, szoveg, S, u, F[u]))
    if not jeloltek:
        return 'nincs_horgony', []
    jeloltek.sort(key=lambda x: -x[0])
    p, jo, fajl, szoveg, S, u, F = jeloltek[0]
    if not jo:
        return ('nincs_horgony' if p < MIN_PONT else 'nem_egyertelmu'), []
    # más írott eredményt adó jelölt ne legyen közel
    azonos = lambda g: (g[0] == F[0] or not (g[3] and F[3])) and g[1] == F[1] and g[2] == F[2]
    masik = [x[0] for x in jeloltek[1:] if not azonos(x[6])]
    if masik and masik[0] > ARANY * p:
        return 'nem_egyertelmu', []
    # kölcsönösség: a talált Sefaria-hely ne illjék jobban egy szomszédos saját számhoz (kimaradt tag a felsorolásban)
    for s in range(max(0, t - 6), min(len(A), t + 7)):
        if s != t and A[s][0] == 'N' and pontszam(A, s, S, u)[0] > p:
            return 'nem_egyertelmu', []
    # összevont szám: a talált hely mellett a mű a saját versszámunkat is írja, nálunk pedig annak nincs párja
    nalunk = {A[s][4][1] for s in range(max(0, t - 6), min(len(A), t + 7)) if s != t and A[s][0] == 'N'}
    N = sorted(i for i, x in enumerate(S) if x[0] == 'N')
    k = N.index(u)
    for w in N[max(0, k - 1):k] + N[k + 1:k + 2]:
        if abs(w - u) <= 3 and S[w][4][1] == A[t][4][1] != S[u][4][1] and A[t][4][1] not in nalunk:
            return 'nem_egyertelmu', []
    return 'pont', [(p, fajl, szoveg, S, u, F)]


_CIKK = {}


@functools.lru_cache(None)
def osszes_cikk():
    """A két BDB-szótár MINDEN szócikke (a Strong-szám nélküliek is), és igehely -> szócikk-mutató."""
    ki, latott = [], set()

    def szov(x):
        if isinstance(x, dict):
            x = list(x.values())
        if isinstance(x, list):
            for v in x:
                yield from szov(v)
        elif isinstance(x, str):
            yield x
    for p in sorted(glob.glob(SEF_MAPPA + '/*.json')):
        try:
            with open(p, encoding='utf-8') as f:
                j = json.load(f)
        except ValueError:
            continue
        for e in j if isinstance(j, list) else []:
            if e.get('parent_lexicon') not in ('BDB Dictionary', 'BDB Aramaic Dictionary') or e['rid'] in latott:
                continue
            latott.add(e['rid'])
            sz = re.sub(r'\s+', ' ', sima('\n'.join(szov(e.get('content')))))
            J = jelek(sz)
            ki.append((os.path.basename(p), sz, J, feloldas(J)))
    mutato = collections.defaultdict(set)
    for n, c in enumerate(ki):
        for k, fej, v, _, _ in c[3].values():
            if k and fej:
                mutato[k, fej, v].add(n)
    return ki, mutato


def mas_szocikk(A, t):
    """A saját Strong szócikkén kívül: az a legfeljebb 3 szócikk, amely a hely szomszédos igehelyei közül a legtöbbet (>= 2) írja."""
    C, mutato = osszes_cikk()
    F = feloldas(A)
    sz = sorted(F)
    i = sz.index(t)
    db = collections.Counter()
    for k, fej, v in {F[u][:3] for u in sz[max(0, i - 6):i + 7] if u != t and F[u][0] and F[u][1]}:
        for n in mutato.get((k, fej, v), ()):
            db[n] += 1
    return [C[n] for n, m in sorted(db.items(), key=lambda z: (-z[1], z[0]))[:3] if m >= 2]


def cikkek(strong):
    n = snum(strong)
    if n not in _CIKK:
        ki = []
        for rid, hw, t, fajl in sefaria().get(n, []):
            s = re.sub(r'\s+', ' ', sima(t))
            S = jelek(s)
            ki.append((fajl, s, S, feloldas(S)))
        _CIKK[n] = ki
    return _CIKK[n]


def sajat_hely(A, poz, veg, vers):
    """A saját jelsorban a hivatkozás számának indexe (a `[poz, veg)` sávban a `vers` számát viselő), vagy None."""
    ben = [i for i, x in enumerate(A) if x[0] == 'N' and poz <= x[2] < veg]
    jo = [i for i in ben if A[i][4][1] == vers[2] and A[i][4][0] in (None, vers[1])]
    return jo[0] if jo else None


def idezet(szoveg, a, b, szel=80):
    return szoveg[max(0, a - szel):a] + '«' + szoveg[a:b] + '»' + szoveg[b:b + szel]


def kulonbozik(regi, F, mt):
    """A Sefaria feloldott helye (F) a saját írott helyhez (regi = (könyv, c, v)) és az MT-vershez képest:
    → ('mait_irja' | 'mas' | 'oroklott', új (könyv, c, v) vagy None). `oroklott`: a mű itt ugyanazt a számot írja, de a
    fejezetet vagy a könyvet máshonnan örökli; ez nem kiírt tanú."""
    k, c, v, k_irva, c_irva = F
    uj = (k, c, v)
    if None in uj:
        uj = (k or regi[0], c or regi[1], v)
    if uj == tuple(regi) or uj == tuple(mt):
        return 'mait_irja', None
    # csak az számít, amit a mű ezen a ponton KIÍR; az öröklött könyv/fejezet eltérése nem tanú
    if (uj[2] == regi[2] and (uj[1] == regi[1] or not c_irva) and (uj[0] == regi[0] or not k_irva)):
        return 'oroklott', uj
    if (uj[1] != regi[1] and not c_irva) or (uj[0] != regi[0] and not k_irva):
        return 'oroklott', uj
    return 'mas', uj


# ---------------------------------------------------------------- MT ↔ Károli versszámozás a Macula tábláiból
def szamozas():
    mt_k, k_mt = collections.defaultdict(set), collections.defaultdict(set)
    for p in sorted(glob.glob(ut('konkordancia/Macula_heber_*.tsv'))):
        sorok = tsv(p)
        konyv = collections.Counter(d['karoli'].rsplit(' ', 1)[0] for d in sorok if d['karoli']).most_common(1)[0][0]
        for d in sorok:
            m = re.match(r'\S+ (\d+):(\d+)!', d['ref'])
            k = pv(d['karoli'])
            if m and k:
                v = (konyv, int(m.group(1)), int(m.group(2)))
                mt_k[v].add((konyv,) + k[1:])
                k_mt[(konyv,) + k[1:]].add(v)
    return mt_k, k_mt


# ---------------------------------------------------------------- a kimenetek
OKOK = ('ket_tanu', 'egy_tanu_sefaria', 'ellentmondo', 'sefaria_a_mait_irja', 'csak_oroklott_elteres', 'szamozasi_elteres', 'tizparancsolat', 'apokrif',
        'nem_egyertelmu', 'nincs_horgony', 'nincs_sefaria_szocikk', 'sajat_szam_nem_azonosithato', 'szo_nem_merheto')
BEM = ['adat/bdb_szakaszok.tsv', 'adat/bdb_vers_jelentes.tsv', 'adat/forditasok.tsv']


def lap_szavak():
    """A lap_nyitott.py `szavak()` függvénye a modul futtatása nélkül (az importja a saját listáját felülírná)."""
    with open(os.path.join(ITT, 'lap_nyitott.py'), encoding='utf-8') as f:
        fa = ast.parse(f.read())
    kell = [n for n in fa.body if (isinstance(n, ast.FunctionDef) and n.name == 'szavak')
            or (isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'LAPOK')]
    ns = dict(collections=collections, re=re, os=os, REPO=REPO, tsv=tsv)
    exec(compile(ast.Module(body=kell, type_ignores=[]), 'lap_nyitott.py', 'exec'), ns)
    return ns['szavak']()


def vizsgalando(I):
    """Minden ószövetségi hivatkozás, ahol a szócikk szava nincs a versben: [(strong, hiv, okcsoport, x, s, sorszam-határok)].
    okcsoport: 'alap' | 'sigla' (a sigla_tapadt is, amelyet a `lap` kiszűr) | 'lapit' (a `lap` az egész szócikket kihagyja)."""
    ki = []
    for strong in szakaszok():
        S = strongok(strong)

        def hiany(v):
            return v[0] in I.OT and not (v in I.MK and I.VS[v] & S)
        s, ofs, _ = I.lap(strong)
        egesz, hat = '', {}
        for n, d in szakaszok()[strong].items():
            t = I.B.lapit(d['szoveg'])
            egesz += ' ' if egesz else ''
            hat[n] = (len(egesz), len(egesz) + len(t))
            egesz += t
        hol = lambda p: next((n for n, (a, b) in hat.items() if a <= p < b), None)
        nyers = {r['poz']: r for r in I.B.hivatkozasok(egesz)}
        if I.B.lapit(egesz) != egesz:
            for j, r in enumerate(nyers.values()):
                v = (r['konyv'], r['c'], r['v'])
                if r['konyv'] and hiany(v) and hol(r['poz']):
                    x = dict(poz=r['poz'], veg=r['veg'], nyers=r['nyers'], vers=v, irt=v, sorszam=hol(r['poz']),
                             mod=r['konyv_mod'], okkod=r['okkod'])
                    ki.append((strong, 'u%d' % j, 'lapit', x, egesz))
            continue
        for i, x in enumerate(I.hivatkozasok(strong)):
            if hiany(x['vers']):
                r = nyers[x['poz']]
                ki.append((strong, str(i), 'sigla' if x['okkod'].startswith('sigla') else 'alap',
                           dict(x, irt=(r['konyv'], r['c'], r['v'])), s))
        for j, r in enumerate(nyers.values()):
            v = (r['konyv'], r['c'], r['v'])
            if r['konyv'] and r['okkod'].startswith('sigla_tap') and hiany(v) and hol(r['poz']):
                x = dict(poz=r['poz'], veg=r['veg'], nyers=r['nyers'], vers=v, irt=v, sorszam=hol(r['poz']),
                         mod=r['konyv_mod'], okkod=r['okkod'])
                ki.append((strong, 't%d' % j, 'sigla', x, s))
    return ki


def eredeti_itelet(I, strong, hiv, csop, x):
    if csop == 'alap':
        return I.itel(strong, int(hiv))['d']
    if csop == 'sigla':
        return 'nem nézte: ' + x['okkod']
    return 'nem nézte: a lapítás nem idempotens'


def merheto(I, strong):
    """Van-e a szócikk szavának bármilyen Macula-előfordulása (a H9000 feletti toldalék-kódoknak nincs)."""
    n = snum(strong)
    return n < 9000 and bool(strongok(strong) & I.MACS)


def masodik(I, strong, x, s, A, mtk, kmt):
    """Egy kiesett hely második köre. → dict(ok, allapot, uj, uj_vers, fajl, idezet, tanu, itelet)."""
    r = dict(ok='', allapot='', uj=None, uj_vers=None, fajl='', idezet='', tanu='', itelet='')
    v, S = x['vers'], strongok(strong)
    VS = I.VS
    C = cikkek(strong)
    t = sajat_hely(A, x['poz'], x['veg'], x['irt'])
    m = merheto(I, strong)
    # a szó a másik számozás szerinti párversben áll: látszólagos hiba
    parok = {v, x['irt']} | kmt.get(v, set()) | mtk.get(v, set()) | kmt.get(x['irt'], set())
    if any(VS.get(z, set()) & S for z in parok):
        r['ok'] = 'szamozasi_elteres'
        r['allapot'] = 'nem keresve'
        return r
    if t is None:
        r['ok'], r['allapot'] = 'sajat_szam_nem_azonosithato', 'nem keresve'
        return r
    allapot, T = keres(A, t, C) if C else ('nincs_szocikk', [])
    if allapot in ('nincs_szocikk', 'nincs_horgony'):
        a2, T2 = keres(A, t, mas_szocikk(A, t))
        if a2 == 'pont':
            allapot, T = 'pont_mas_szocikk', T2
    r['allapot'] = allapot
    if not allapot.startswith('pont'):
        r['ok'] = {'nincs_szocikk': 'nincs_sefaria_szocikk'}.get(allapot, allapot)
        if not m:
            r['ok'] = 'szo_nem_merheto'
        return r
    _, fajl, szoveg, J, u, F = T[0]
    r['fajl'], r['idezet'] = fajl, idezet(szoveg, J[u][2], J[u][3])
    mit, uj = kulonbozik(x['irt'], F, v)
    if mit == 'mait_irja':
        r['ok'] = 'sefaria_a_mait_irja' if m else 'szo_nem_merheto'
        return r
    if mit == 'oroklott':
        r['uj'], r['uj_vers'], r['ok'], r['itelet'] = uj, uj, 'csak_oroklott_elteres' if m else 'szo_nem_merheto', 'nyitott'
        r['tanu'] = next(('%s::%s' % (st(z), ' '.join(sorted({y[2] for w in I.MK[z] for y in w if y[1] in S})))
                          for z in [uj] if VS.get(z, set()) & S), '')
        return r
    if not m:
        r['uj'], r['uj_vers'], r['ok'], r['itelet'] = uj, uj, 'szo_nem_merheto', 'nyitott'
        return r
    r['uj'] = uj
    ujv = next((z for z in [uj] + sorted(kmt.get(uj, ())) if VS.get(z, set()) & S), None)
    r['uj_vers'] = ujv or uj
    if ujv:
        r['tanu'] = '%s::%s' % (st(ujv), ' '.join(sorted({m[2] for w in I.MK[ujv] for m in w if m[1] in S})))
    seg = I.szegmens(s, x['poz'])
    hs = [h for h in (betu(w) for w in I.HSZO.findall(seg)) if len(h) >= 3]
    sn = snum(strong)
    sz, lem = VS.get(v, set()), I.FO.get(sn, '')
    heber = v in I.VB and any(h in I.VB[v] or (len(h) >= 4 and I.mater(h) in I.VM[v]) for h in hs)
    rokon = bool(sz & I.rokon(sn)) or bool(lem) and any(I.FO.get(y) == lem for y in sz)
    cel = r['uj_vers']
    if cel[:2] == v[:2] and cel[2] == v[2] + 3 and (v[:2] == ('5Móz', 5) and v[2] >= 17 or v[:2] == ('2Móz', 20) and v[2] >= 13):
        r['ok'], r['itelet'] = 'tizparancsolat', 'nyitott'
    elif re.match(r'(Ezra|Macc|Esdr)', x['nyers']) and re.search(r'(?:^|[\s(])[1-4] $', s[:x['poz']][-4:]):
        r['ok'], r['itelet'] = 'apokrif', 'nyitott'
    elif heber or rokon:
        r['ok'], r['itelet'] = 'ellentmondo', 'nyitott'
    elif ujv:
        r['ok'], r['itelet'] = 'ket_tanu', 'ket_tanu'
    else:
        r['ok'], r['itelet'] = 'egy_tanu_sefaria', 'egy_tanu'
    return r


def csere_javitotta(I, V):
    """A csere/ki23_5.tsv angol cseréi által már átírt helyek: {(strong, hiv)}. A cserét a szakaszra alkalmazva az érintett
    hivatkozás felismert verse változik meg (változatlan darabszámnál), különben a sávja metszi a változást."""
    cser = collections.defaultdict(list)
    for d in itt(os.path.join('csere', 'ki23_5.tsv')):
        m = re.match(r'strong=([^|]+)\|sorszam=(\d+)', d['kulcs'])
        if m and d['tabla'] == 'adat/bdb_szakaszok.tsv':
            cser[m.group(1)].append((m.group(2), d['regi'], d['uj'], int(d['elofordulas'].split('/')[0])))
    ki = set()
    helyei = collections.defaultdict(list)
    for strong, hiv, csop, x, s in V:
        if strong in cser:
            helyei[strong].append((hiv, x, csop))
    for strong, l in helyei.items():
        uj, savok = {}, collections.defaultdict(list)
        for sz, regi, ujsz, k in cser[strong]:
            t = uj.get(sz, szakaszok()[strong][sz]['szoveg'])
            p = -1
            for _ in range(k):
                p = t.find(regi, p + 1)
                if p < 0:
                    break
            if p >= 0:
                uj[sz] = t[:p] + ujsz + t[p + len(regi):]
        # a `lapit` sor pozíciója a szakaszonként lapított, szóközzel összefűzött szövegben áll
        egesz_ofs, hossz = {}, 0
        for n, d in szakaszok()[strong].items():
            egesz_ofs[n] = hossz + (1 if hossz else 0)
            hossz = egesz_ofs[n] + len(I.B.lapit(d['szoveg']))
        for hiv, x, csop in l:
            sz = x['sorszam']
            if sz not in uj:
                continue
            # a hivatkozás sávja a mai lapított szakaszban; a változott sávok a mai → cserélt diffből
            a = I.B.lapit(szakaszok()[strong][sz]['szoveg'])
            b = I.B.lapit(uj[sz])
            p = x['poz'] - (egesz_ofs[sz] if csop == 'lapit' else I.lap(strong)[1][sz][0])
            q = p + x['veg'] - x['poz']
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
                # csak a számot vagy könyvnevet érintő változás javítás (a héber szórendcsere a szomszédban nem az); a beszúrt
                # könyvnevet a diff a hivatkozás előtti szóköz elé is teheti
                if tag != 'equal' and re.search(r'[0-9A-Za-z]', a[i1:i2] + b[j1:j2]) and i1 <= q and i2 >= p - 1:
                    ki.add((strong, hiv))
                    break
    return ki


def magyar_allapot(strong, sorszam, regi, irt):
    """A magyar pár: a forditasok.tsv cellájában hányszor áll a régi szám (héber: NFD, a felbontott שׁ/שׂ egyenértékű)."""
    import unicodedata
    from kozos import magyar
    sorok = magyar().get(strong, [])
    sajat = [c for c in sorok if c[1] == 'sz%s' % sorszam]
    hol = 'sz-cella'
    if not sajat:
        if not sorok or any(c[1].startswith('sz') for c in sorok):
            return 'nincs_magyar'
        sajat, hol = sorok, 'egész szócikk'
    cella = unicodedata.normalize('NFD', ' '.join(c[2] for c in sajat))
    szam = '%d:%d' % irt[1:] if re.search(r'\d+:\d+', regi) else str(irt[2])
    n = len(re.findall(r'(?<![\d:])%s(?![\d:])' % szam, cella))
    horg = par_jelek(regi)
    return '%s: «%s» %d×; a régi alak jelei %d×' % (hol, szam, n, par_darab(par_jelek(cella), horg))


def tisztit(s):
    return re.sub(r'[\t\r\n]+', ' ', str(s))


def kiir(I, osszes):
    """`osszes`: az igehely_osszes.tsv sorai. Zárás-ellenőrzés, majd a három lista."""
    V = vizsgalando(I)
    kulcs = {(a[0], a[1]) for a in V}
    if len(kulcs) != len(V):
        raise SystemExit('HIBA: kétszer számolt hely a vizsgáltak közt')
    talalt = {(r[0], str(r[2])) for r in osszes if r[11] not in ('nyitott', 'KISERO')}
    nyitott = {(r[0], str(r[2])) for r in osszes if r[11] == 'nyitott'}
    jogos, kiesett = set(), []
    for strong, hiv, csop, x, s in V:
        k = (strong, hiv)
        if k in talalt or k in nyitott:
            continue
        d = eredeti_itelet(I, strong, hiv, csop, x)
        if d == 'a mai jó: Sefaria':
            jogos.add(k)
        else:
            kiesett.append((strong, hiv, csop, x, s, d))
    kk = {(a[0], a[1]) for a in kiesett}
    reszek = (talalt, nyitott, jogos, kk)
    unio = set().union(*reszek)
    if unio != kulcs or len(kulcs) != sum(len(r) for r in reszek):
        raise SystemExit('HIBA: nem zár: vizsgált %d; talált %d + nyitott %d + jogos %d + kiesett %d = %d; hiányzik %s; többlet %s' % (
            len(kulcs), len(talalt), len(nyitott), len(jogos), len(kk), sum(len(r) for r in reszek),
            sorted(kulcs - unio)[:5], sorted(unio - kulcs)[:5]))

    I.MACS = {y for z in I.VS.values() for y in z}
    mtk, kmt = szamozas()
    kesz = csere_javitotta(I, [a[:5] for a in kiesett])
    lapok = lap_szavak()
    # a vak olvasás szerint a mai szám jó (vakfolt_itelet.tsv): nem jelölt, nem nyitott
    elvetve = {(d['strong'], d['sorszam'], d['regi']) for d in itt('vakfolt_itelet.tsv') if d['sors'] == 'elvetve'}
    A_, ksor, jsor = {}, [], []
    c = collections.Counter()
    for strong, hiv, csop, x, s, d in kiesett:
        if (strong, s) not in A_:
            A_[strong, s] = jelek(s)
        r = masodik(I, strong, x, s, A_[strong, s], mtk, kmt)
        assert r['ok'] in OKOK, r['ok']
        c[csop, r['ok']] += 1
        javitva = 'igen' if (strong, hiv) in kesz else ''
        jav = st(r['uj']) if r['uj'] else ''
        if (strong, x['sorszam'], x['nyers']) in elvetve and not javitva:
            r['itelet'] = 'elvetve: a mai jó'
        ksor.append([tisztit(z) for z in (strong, x['sorszam'], hiv, x['nyers'], st(x['vers']), r['ok'], csop, d, r['allapot'], jav,
                                           r['itelet'], javitva)])
        if r['uj'] and not javitva and r['itelet'] != 'elvetve: a mai jó':
            ujn = I.uj_nyers(dict(x, vers=x['irt']), r['uj'])
            hanyadik, darab = 0, 0
            if hiv.isdigit():
                hanyadik, darab = I.hely_a_szakaszban(strong, int(hiv))
            L = lapok.get(strong, {})
            jsor.append([tisztit(z) for z in (
                strong, x['sorszam'], hiv, x['nyers'], ujn, st(x['vers']), st(r['uj_vers']), r['fajl'], r['idezet'], r['tanu'],
                r['itelet'], r['ok'], magyar_allapot(strong, x['sorszam'], x['nyers'], x['irt']),
                '; '.join('%s (%s)' % (m, L[m]) for m in sorted(L)), csop, d, hanyadik, darab)])
    ossz = '; '.join('%s/%s %d' % (a, b, n) for (a, b), n in sorted(c.items()))
    ir('igehely_kiesett.tsv', 'szó nélkül kiesett helyek (a szócikk szava nincs a versben)', BEM,
       ['strong', 'sorszam', 'hiv', 'regi', 'regi_vers', 'ok', 'okcsoport', 'eredeti_itelet', 'sefaria_allapot', 'javasolt',
        'itelet', 'csereben_javitva'], ksor, 'összesítés okonként (%d): %s' % (len(ksor), ossz))
    ir('vakfolt_jelolt.tsv', 'a második illesztési kör javaslatai, a csere/ki23_5.tsv-ben javítottak nélkül',
       BEM + ['naplok/BEOLVASZTAS/bdb_igehely/csere/ki23_5.tsv'],
       ['strong', 'sorszam', 'hiv', 'regi', 'uj', 'regi_vers', 'uj_vers', 'sefaria_fajl', 'sefaria_idezet', 'vers_tanu', 'itelet',
        'ok', 'magyar', 'lap', 'okcsoport', 'eredeti_itelet', 'hanyadik', 'darab'], jsor)
    zaro = [['vizsgalt', len(kulcs)], ['talalt_hiba', len(talalt)], ['nyitott', len(nyitott)], ['jogos', len(jogos)],
            ['kiesett', len(kk)]] + [['kiesett/%s/%s' % k, n] for k, n in sorted(c.items())]
    ir('vakfolt_szamlalo.tsv', 'zárás: vizsgált = talált + nyitott + jogos + kiesett', BEM, ['tetel', 'darab'], zaro,
       'a könyv nélkül felismert és az újszövetségi hivatkozás nincs a vizsgáltak közt')
    for z in zaro:
        print('   ', *z)
