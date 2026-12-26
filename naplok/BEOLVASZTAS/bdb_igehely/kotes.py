"""kotes.py — a BDB összetapadt és elcsúszott kötésű héber szavainak tanúzása (F241 KI23.5; írás nélkül).

  python kotes.py        kotes_osszes.tsv
  python kotes.py huz    vak minta: KI235_SCRATCH/kotes/kerdoiv.md (repón kívül), kulcs: vak/kulcs_kotes.tsv

Bemenet: bdb_pr/nyitott_kotesek.tsv, nyitott_rafe.tsv, nyitott_cserek.tsv (`vers_szokoz` / `maqqef` osztály). A forráslisták
régi/elvetett alakja NEM javaslat, a szkript nem olvassa. Tanúk: (S) a Sefaria-BDB azonos Strong-szócikkeinek egymás melletti
szavai; (V) a hely idézett versének (Macula) egymás melletti szavai. Írható (KOT) csak az, ahol mindkettő ugyanazt a határt adja."""
import collections
import functools
import random
import re
import sys
import unicodedata

from kozos import (G, ITT, MAKKEF, PRE, RAFE, SCRATCH, helyek, ir, macula, magyar_par, pv, sefaria, st, strongok, szakaszok, tsv)
import bdb_szelet as B  # noqa: E402

BEM = ['naplok/BEOLVASZTAS/bdb_pr/nyitott_%s.tsv' % n for n in ('kotesek', 'rafe', 'cserek')]
TABLAK = ['adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv', 'adat/forditasok.tsv']
TOK = re.compile('[\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7\u034fא-ת\ufb1d-\ufb4e\u05f3\u05be]+')
BEGED = 'בגדכךפףת'
FEJ = ['nyelv', 'strong', 'sorszam', 'hanyadik', 'mai', 'uj', 'dontes', 'csoport', 'sefaria_fajl', 'sefaria_idezet',
       'vers_hely', 'vers_idezet', 'magyar_allapot', 'forraslista']
MAG = 20261224


def nfd(s):
    return unicodedata.normalize('NFD', s)


def nyers_betuk(s):
    return ''.join(c for c in nfd(s) if 'א' <= c <= 'ת')


# ---------------------------------------------------------------- cellák
@functools.lru_cache(None)
def cellak():
    """{(nyelv, strong, cella): szöveg}; angol cella = szakasz sorszáma."""
    ki = {}
    for s, d in szakaszok().items():
        for n, r in d.items():
            ki[('angol', s, n)] = r['szoveg']
    for r in tsv('adat/forditasok.tsv'):
        if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu':
            ki[('magyar', r['strong'], r['jelentes_szam'] + '/forditas_hu')] = r['forditas_hu']
    for r in tsv('adat/bdb_szakasz_hu.tsv'):
        ki[('magyar', r['strong'], r['sorszam'] + '/szakasz_hu')] = r['szoveg_hu']
    return ki


def betu_e(c):
    """Héber betű, az előre összevont (U+FB1D–FB4E) alakokkal is."""
    return 'א' <= c <= 'ת' or ('\ufb1d' <= c <= '\ufb4e' and bool(nyers_betuk(c)))


def forrassorok():
    """[(forrás, nyelv, strong, cella, mai_alak)]"""
    ki = []
    for i, d in enumerate(tsv(BEM[0])):
        ny = {'en': 'angol', 'hu': 'magyar'}[d['nyelv']]
        h = d['hely']
        c = h if ny == 'angol' else (h if h == 'teljes' else 'sz' + h) + '/forditas_hu'
        ki.append(('kotesek:%d' % (i + 1), ny, d['strong'], c, d['mai_alak']))
    for i, d in enumerate(tsv(BEM[1])):
        ki.append(('rafe:%d' % (i + 1), d['nyelv'], d['strong'], d['cella'], d['mai_alak']))
    for d in tsv(BEM[2]):
        if not ('vers_szokoz' in d['osztaly'] or 'maqqef' in d['osztaly']):
            continue
        h = d['szakasz']
        c = h if d['nyelv'] == 'angol' else (h if h == 'teljes' or h.startswith('sz') else 'sz' + h) + '/forditas_hu'
        ki.append(('cserek:' + d['naplo_azon'], d['nyelv'], d['strong'], c, d['mai_alak']))
    return ki


def helyezes(szoveg, alak):
    """A cella azon héber tokenjei (nyers kezdet, token), amelyek az `alak` valamely előfordulásába esnek és rafét hordoznak;
    None, ha az alak nem áll a cellában. NFD-ben keres, a tokenek sorszám szerint felelnek meg a nyers tokeneknek."""
    t, a = szoveg, alak
    p = helyek(t, a)                    # előbb a nyers egyezés: a szócsonk eleje az NFD-rendben elveszhet
    if not p:
        t, a = nfd(szoveg), nfd(alak)
        p = helyek(t, a)
    if not p:
        return None
    nyers = list(TOK.finditer(szoveg))
    bont = list(TOK.finditer(t))
    if len(nyers) != len(bont):
        raise SystemExit('HIBA: eltérő tokenszám: %r' % alak)
    ki = []
    for k in p:
        for x, y in zip(nyers, bont):
            if y.start() < k + len(a) and k < y.end() and RAFE in y.group(0) and (x.start(), x.group(0)) not in ki:
                ki.append((x.start(), x.group(0)))
    return ki


# ---------------------------------------------------------------- hivatkozások
HU_REF = re.compile(r'(?<![\w])(?:((?:[1-5])?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]+) )?(\d{1,3}):(\d{1,3})')


@functools.lru_cache(None)
def karoli_konyvek():
    return {k[0] for k in macula()}


@functools.lru_cache(None)
def hivatkozasok(nyelv, strong, cella):
    """[(poz, vég, vers)] a cellában; magyar cellában a Károli-rövidítés öröklődik."""
    t = cellak()[(nyelv, strong, cella)]
    if nyelv == 'angol':
        s = B.lapit(t)
        return [(r['poz'], r['veg'], (r['konyv'], r['c'], r['v'])) for r in B.hivatkozasok(s)
                if r['konyv'] and r['okkod'] != 'sigla_tapadt']
    ki, konyv = [], None
    for m in HU_REF.finditer(t):
        if m.group(1):
            konyv = m.group(1) if m.group(1) in karoli_konyvek() else None
        if konyv:
            ki.append((m.start(), m.end(), (konyv, int(m.group(2)), int(m.group(3)))))
    return ki


def versek(nyelv, strong, cella, poz, hossz):
    """→ (a hely közvetlen versei, a cella többi verse)."""
    h = hivatkozasok(nyelv, strong, cella)
    kozeli = [next((v for a, _, v in h if a >= poz + hossz), None), next((v for a, _, v in reversed(h) if a < poz), None)]
    kozeli = [v for v in dict.fromkeys(kozeli) if v]
    tobbi = [v for v in dict.fromkeys(x[2] for x in h) if v not in kozeli]
    # a zsoltárfeliratok miatt az angol és a héber versszám 1–2-vel eltérhet
    tobbi += [(k, c, v + d) for k, c, v in kozeli if k == 'Zsolt' for d in (1, 2)]
    return kozeli, tobbi


@functools.lru_cache(None)
def ref_vers(ref):
    r = [x for x in B.hivatkozasok(ref.replace('_', ' ')) if x['konyv']]
    return (r[0]['konyv'], r[0]['c'], r[0]['v']) if r else None


# ---------------------------------------------------------------- tanúk
@functools.lru_cache(None)
def lancok(strong):
    """A Sefaria-szócikkek egymás melletti héber szavai: [(fájl, [(szó, elválasztó előtte, következő hivatkozás)])]."""
    ki, latott = [], set()
    for n in sorted(strongok(strong) - {None}):
        for rid, _cim, szoveg, fajl in sefaria().get(n, []):
            if rid in latott:
                continue
            latott.add(rid)
            t = re.sub(r'<a [^>]*data-ref="([^"]*)"[^>]*>.*?</a>', lambda m: ' ⟨%s⟩ ' % m.group(1), szoveg, flags=re.S)
            t = nfd(re.sub(r'<[^>]+>', '', t).replace('&nbsp;', ' ').replace('\u200e', '').replace('\u200f', ''))
            hiv = [(m.start(), m.group(1)) for m in re.finditer('⟨([^⟩]*)⟩', t)]
            lanc, vege = [], None
            for m in re.finditer('[\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7\u034fא-ת\u05f3]+', t):
                if not nyers_betuk(m.group(0)):
                    continue
                koz = t[vege:m.start()] if vege is not None else None
                if koz is None or not (koz == MAKKEF or (koz and koz.isspace())):
                    if lanc:
                        ki.append((fajl, lanc))
                    lanc, koz = [], ''
                kov = next((r for p, r in hiv if p >= m.end()), '')
                lanc.append((m.group(0), MAKKEF if koz == MAKKEF else (' ' if koz else ''), kov))
                vege = m.end()
            if lanc:
                ki.append((fajl, lanc))
    return ki


def hatarok(szavak):
    ki, n = [], 0
    for w in szavak[:-1]:
        n += len(nyers_betuk(w))
        ki.append(n)
    return tuple(ki)


def sef_tanu(strong, cel, roviditett, kozeli):
    """→ (pont?, {határok: [(maqqéf-határok, szavak, fájl)]}, egy szónak írja: [(szó, fájl)])."""
    talal, egy = [], []
    for fajl, lanc in lancok(strong):
        for a in range(len(lanc)):
            s, b = '', a
            while b < len(lanc) and b - a < 6 and len(s) < len(cel):
                s += nyers_betuk(lanc[b][0])
                b += 1
            if s != cel:
                continue
            abl = lanc[a:b]
            if len(abl) == 1:
                egy.append((abl[0][0], fajl))
                continue
            h = hatarok([x[0] for x in abl])
            szelek = (0,) + h + (len(cel),)
            if any(y - x < 2 and y not in roviditett for x, y in zip(szelek, szelek[1:])):
                continue
            mk = frozenset(p for p, x in zip(h, abl[1:]) if x[1] == MAKKEF)
            pont = bool(abl[-1][2]) and ref_vers(abl[-1][2]) in kozeli
            talal.append((pont, h, mk, abl, fajl))
    jok = [x for x in talal if x[0]] or talal
    ki = collections.OrderedDict()
    for _p, h, mk, abl, fajl in jok:
        ki.setdefault(h, []).append((mk, abl, fajl))
    return bool(talal and talal[0:] and any(x[0] for x in talal)), ki, egy


@functools.lru_cache(None)
def versszok(v):
    return [nyers_betuk(''.join(m[2] for m in w)) for w in macula().get(v, [])]


@functools.lru_cache(None)
def elotagtalan(v):
    ki = []
    for w in macula().get(v, []):
        m = [nyers_betuk(x[2]) for x in w]
        ki.append([''.join(m[i:]) for i in range(1, len(m)) if all(x in PRE for x in m[:i])])
    return ki


@functools.lru_cache(None)
def verseredeti(v):
    return [''.join(m[2] for m in w) for w in macula().get(v, [])]


def vers_tanu(cel, roviditett, vs):
    """{határok: (vers, szavak)}; a rövidítőjeles rész a vers szavának eleje is lehet."""
    ki = collections.OrderedDict()
    for v in vs:
        ws = versszok(v)
        for a in range(len(ws)):
            def jar(i, poz, h):
                if i >= len(ws) or len(h) > 5 or not ws[i]:
                    return
                w = ws[i]
                # az első szónál a vers előtagja (ו/ה/ב/כ/ל/מ/ש) elhagyható: a BDB gyakran nélküle idéz
                if not h and not cel.startswith(w, poz):
                    w = next((t for t in elotagtalan(v)[i] if cel.startswith(t, poz) and len(t) >= 2), w)
                veg = [poz + len(w)] if cel.startswith(w, poz) else []
                veg += [r for r in roviditett if poz < r < poz + len(w) and w.startswith(cel[poz:r])]
                for q in veg:
                    if q == len(cel):
                        # csupa egybetűs rövidítés-előtag nem tanú: kell legalább egy teljes, 2+ betűs vers-szó
                        szelek = (0,) + h + (q,)
                        teljes = any(y - x >= 2 and cel[x:y] in (versszok(v)[a + n], *(elotagtalan(v)[a + n] if not n else ())) for n, (x, y) in enumerate(zip(szelek, szelek[1:])))
                        if h and teljes:
                            ki.setdefault(h, (v, verseredeti(v)[a:i + 1]))
                    else:
                        jar(i + 1, q, h + (q,))
            jar(a, 0, ())
    return ki


# ---------------------------------------------------------------- ítélet
def szetvag(tok):
    """→ (betűindexek a tokenben, a rövidítőjellel záruló betűpozíciók, a meglévő maqqéf-határok)."""
    ix = [i for i, c in enumerate(tok) if betu_e(c)]
    rov, mk = set(), set()
    for n, i in enumerate(ix):
        veg = ix[n + 1] if n + 1 < len(ix) else len(tok)
        if G in tok[i:veg]:
            rov.add(n + 1)
        if MAKKEF in tok[i:veg] and n + 1 < len(ix):
            mk.add(n + 1)
    return ix, rov, mk


def rafes_betuk(tok):
    ki, n, betu_ = set(), 0, ''
    for c in nfd(tok):
        if 'א' <= c <= 'ת':
            n += 1
            betu_ = c
        elif c == RAFE:
            ki.add((n, betu_))
    return ki


def uj_alak(tok, hat, makkefek, megmarad):
    """A token a határokkal; rafe csak ott marad, ahol a Sefaria szava is hordozza (`megmarad`: betűsorszámok)."""
    ki, n = '', 0
    for c in tok:
        if betu_e(c):
            if n in hat and MAKKEF not in ki[-3:] and not ki.endswith(' '):
                ki += MAKKEF if n in makkefek else ' '
            n += 1
        if c == RAFE and n not in megmarad:
            continue
        if c in '\ufb4c\ufb4d\ufb4e' and n not in megmarad:
            c = nfd(c)[0]
        ki += c
    if nyers_betuk(ki) != nyers_betuk(tok):
        raise SystemExit('HIBA: a betűsor változott: %r' % tok)
    return ki


def itel(nyelv, strong, cella, poz, tok):
    """→ (döntés, új, sefaria_fajl, sefaria_idezet, vers_hely, vers_idezet)."""
    cel = nyers_betuk(tok)
    _ix, rov, meglevo = szetvag(tok)
    kozeli, tobbi = versek(nyelv, strong, cella, poz, len(tok))
    _pont, S, egy = sef_tanu(strong, cel, rov, tuple(kozeli))
    S = collections.OrderedDict((h, x) for h, x in S.items() if meglevo <= set(h))
    V = collections.OrderedDict((h, x) for h, x in vers_tanu(cel, rov, kozeli).items() if meglevo <= set(h))
    if not V or (S and not set(S) & set(V)):
        for h, x in vers_tanu(cel, rov, tobbi).items():
            if meglevo <= set(h):
                V.setdefault(h, x)
    rafek = rafes_betuk(tok)
    if egy and all(b in BEGED for _, b in rafek) and not set(S) & set(V):
        if not S and not V:
            return 'a mai jó, valódi rafe', '', egy[0][1], egy[0][0], '', ''
        h = next(iter(S or V))
        return ('ellentmondó', '', egy[0][1], egy[0][0] + ' | ' + ' / '.join(x[0] for x in S[h][0][1]) if S else egy[0][0],
                st(V[h][0]) if h in V else '', ' '.join(V[h][1]) if h in V else '')
    kozos_h = [h for h in S if h in V]
    if len(kozos_h) == 1:
        dontes, h = 'két tanú', kozos_h[0]
    elif kozos_h or (S and V) or len(S) > 1:
        dontes, h = 'ellentmondó', None
    elif S:
        dontes, h = 'csak Sefaria', next(iter(S))
    elif len(V) == 1:
        dontes, h = 'csak vers', next(iter(V))
    elif V:
        dontes, h = 'ellentmondó', None
    else:
        return 'nincs tanú', '', '', '', '', ''
    sh = h if h in S else next(iter(S), None)
    vh = h if h in V else next(iter(V), None)
    sfajl = sid = vhely = vid = uj = ''
    if sh is not None:
        _mk, abl, sfajl = S[sh][0]
        sid = abl[0][0] + ''.join((x[1] or ' ') + x[0] for x in abl[1:])
    if vh is not None:
        vhely, vid = st(V[vh][0]), ' '.join(V[vh][1])
    if h is not None:
        makkefek, megmarad = set(), set()
        if h in S:
            for p in h:
                if 2 * sum(p in x[0] for x in S[h]) > len(S[h]):
                    makkefek.add(p)
            sefrafe = rafes_betuk(''.join(x[0] for x in S[h][0][1]))
            megmarad = {n for n, b in rafek & sefrafe if b in BEGED}
        uj = uj_alak(tok, set(h) - meglevo, makkefek, megmarad)
    return dontes, uj, sfajl, sid, vhely, vid


def epit():
    C = cellak()
    tetelek = collections.OrderedDict()     # (nyelv, strong, cella, hanyadik, token) -> [poz, források, nem áll?]

    def felvesz(ny, s, c, poz, tok, forras):
        t = C[(ny, s, c)]
        k = helyek(t, tok).index(poz) + 1
        x = tetelek.setdefault((ny, s, c, k, tok), [poz, []])
        if forras not in x[1]:
            x[1].append(forras)

    for forras, ny, s, c, mai in forrassorok():
        t = C.get((ny, s, c))
        h = None if t is None else helyezes(t, mai)
        if not h:
            ok = 'a mai szövegben nem áll' if h is None else 'nincs tanú'     # áll, de rafés token nélkül
            tetelek.setdefault((ny, s, c, 0, mai), [None, [], ok])[1].append(forras)
            continue
        for poz, tok in h:
            felvesz(ny, s, c, poz, tok, forras)
    # az angol helyek magyar párja (csak darabszámra azonos párosítás)
    for (ny, s, c, k, tok), x in list(tetelek.items()):
        if ny != 'angol' or x[0] is None:
            continue
        allapot, kulcs, szoveg, hk, _n = magyar_par(s, c, tok, k)
        parok = []
        if allapot == 'par':
            parok.append((re.search(r'jelentes_szam=([^|]+)', kulcs).group(1) + '/forditas_hu', hk))
        hsz = C.get(('magyar', s, c + '/szakasz_hu'))
        if hsz is not None and len(helyek(hsz, tok)) == len(helyek(C[(ny, s, c)], tok)):
            parok.append((c + '/szakasz_hu', k))
        for hc, n in parok:
            felvesz('magyar', s, hc, helyek(C[('magyar', s, hc)], tok)[n - 1], tok, 'magyar_par:%s' % c)
    sorok = []
    for (ny, s, c, k, tok), x in tetelek.items():
        if x[0] is None:
            d, uj, sf, si, vh, vi = x[2], '', '', '', '', ''
        else:
            d, uj, sf, si, vh, vi = itel(ny, s, c, x[0], tok)
        cs = 'KOT' if d == 'két tanú' else 'MAI_JO' if d.startswith('a mai jó') else 'NYITOTT'
        if ny == 'angol':
            mp = magyar_par(s, c, tok, k)[0] if k else ''
        else:
            mp = 'magyar_sor'
        sorok.append([ny, s, c, k, tok, uj, d, cs, sf, si, vh, vi, mp, ','.join(x[1])])
    sorok.sort(key=lambda r: (r[1], r[0], r[2], r[3], r[4]))
    ir('kotes_osszes.tsv', 'a BDB összetapadt és elcsúszott kötésű héber szavai (kötés-, rafe- és csere-lista)', TABLAK + BEM, FEJ,
       sorok, 'csak a KOT csoport (két tanú) írható; a többi név szerint nyitott. A sefaria_idezet csak az egyező szavak.')
    for ny in ('angol', 'magyar'):
        print(ny, dict(collections.Counter(r[6] for r in sorok if r[0] == ny).most_common()))


# ---------------------------------------------------------------- vak minta
def kornyezet(ny, s, c, poz, tok):
    t = cellak()[(ny, s, c)]
    return (t[max(0, poz - 180):poz] + ' ⟦ ? ⟧ ' + t[poz + len(tok):poz + len(tok) + 120]).replace('\n', ' ')


def versszoveg(ny, s, c, poz, tok, vers_hely):
    kozeli, _ = versek(ny, s, c, poz, len(tok))
    vs = list(dict.fromkeys(([pv(vers_hely)] if vers_hely else []) + kozeli))
    return ' || '.join('%s: %s' % (st(v), ' '.join(verseredeti(v))[:420]) for v in vs if verseredeti(v)) or '-'


def cimszo(s):
    h = [e[1] for n in sorted(strongok(s) - {None}) for e in sefaria().get(n, [])]
    return s + (' — ' + h[0] if h else '')


def kontrollok(r, n=12):
    """Ismert jó maqqéfes párok a mai angol cellákból (a Sefaria maqqéffel, a vers ugyanígy), rossz helyen vágott párral."""
    jelolt = [(k, m.start(), m.group(0)) for k, t in cellak().items() if k[0] == 'angol' for m in TOK.finditer(t)
              if m.group(0).count(MAKKEF) == 1 and RAFE not in m.group(0) and G not in m.group(0)]
    r.shuffle(jelolt)
    ki = []
    for (ny, s, c), poz, tok in jelolt:
        a, b = (nyers_betuk(x) for x in tok.split(MAKKEF))
        if len(a) < 2 or len(b) < 3 or any(x[1] == s for x in ki):
            continue
        d, _uj, _sf, si, vh, _vi = itel(ny, s, c, poz, tok)
        if d != 'két tanú' or MAKKEF not in si:
            continue
        egyben = tok.replace(MAKKEF, '')
        rossz = uj_alak(egyben, {len(a) + 1}, {len(a) + 1}, set())
        ki.append(((ny, s, c), s, poz, tok, rossz, vh))
        if len(ki) == n:
            break
    return ki


def huz():
    import os
    r = random.Random(MAG)
    kot = collections.OrderedDict()
    for d in tsv(os.path.join(ITT, 'kotes_osszes.tsv')):
        if d['csoport'] == 'KOT':
            kot.setdefault((d['strong'], d['mai'], d['uj']), d)     # ugyanaz a csere a párnyelvi cellákban egyszer
    minta = r.sample(list(kot.values()), min(50, len(kot)))
    tetelek = []
    for d in minta:
        ny, s, c, tok = d['nyelv'], d['strong'], d['sorszam'], d['mai']
        poz = helyek(cellak()[(ny, s, c)], tok)[int(d['hanyadik']) - 1]
        tetelek.append(('KOT', ny, s, c, d['hanyadik'], poz, tok, d['uj'], tok.replace(RAFE, ''), d['uj'], 'uj', d['vers_hely']))
    for (ny, s, c), _s, poz, tok, rossz, vh in kontrollok(r):
        k = helyek(cellak()[(ny, s, c)], tok).index(poz) + 1
        tetelek.append(('KONTROLL-KOT', ny, s, c, k, poz, tok, '(kontroll)', tok, rossz, 'mai', vh))
    r.shuffle(tetelek)
    lapok, kulcs = [], []
    for i, (cs, ny, s, c, k, poz, tok, uj, a, b, helyes, vh) in enumerate(tetelek, 1):
        az = 'K%03d' % i
        csere = r.random() < 0.5
        x, y = (b, a) if csere else (a, b)          # a = mai, b = a másik alak
        jo = ('1' if csere else '2') if helyes == 'uj' else ('2' if csere else '1')
        lapok.append('### %s\nSzócikk: %s\nHely: …%s…\n1) %s\n2) %s\nIdézett vers: %s\n' % (
            az, cimszo(s), kornyezet(ny, s, c, poz, tok), x, y, versszoveg(ny, s, c, poz, tok, vh)))
        kulcs.append([az, cs, ny, s, c, k, tok, uj, jo, helyes])
    mappa = os.path.join(SCRATCH, 'kotes')
    os.makedirs(mappa, exist_ok=True)
    os.makedirs(os.path.join(ITT, 'vak'), exist_ok=True)
    with open(os.path.join(mappa, 'kerdoiv.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lapok))
    ir('vak/kulcs_kotes.tsv', 'a kötés-csoport vak mintájának kulcsa, mag %d; olvasónak nem adható' % MAG, TABLAK,
       ['azon', 'csoport', 'nyelv', 'strong', 'sorszam', 'hanyadik', 'regi', 'uj', 'jo_valasz', 'helyes'], kulcs)
    print(dict(collections.Counter(x[1] for x in kulcs)))


if __name__ == '__main__':
    huz() if sys.argv[1:] == ['huz'] else epit()
