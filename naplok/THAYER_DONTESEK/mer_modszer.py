#!/usr/bin/env python
"""F241-KI23.10 (D62): a Thayer elveszett igehelyeinek visszakövetési módszerei és mérésük az angol szakaszokon.

  felsorolásos  egyetlen címszó-vers a két szomszéd igehely között (`modF`)
  idézetes      a rés előtti görög kifejezés egyetlen ÚSZ-helye (`modI`)

A mérés: ismert, kiírt igehelyet rejtünk el, és megnézzük, visszaadja-e a módszer.

`python naplok/THAYER_DONTESEK/mer_modszer.py` írja a `meres/modszer_meres.tsv` és `meres/tevesztesek.tsv` fájlt;
`--ellenoriz` nem ír, a lemezen lévővel bájtra összevet (eltérés: 1). A vak ítélő anyaga (`meres/vak_*.tsv`) rögzített
bemenet; a gép–ítélő egyezést ez a szkript számolja.
"""
import bisect
import collections
import math
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(ITT))
MERES = os.path.join(ITT, 'meres')


def nrm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).replace('ς', 'σ')
    return re.sub('[^α-ω]', '', s)


def tsv(rel):
    with open(os.path.join(GYOKER, *rel.split('/')), encoding='utf-8') as f:
        sorok = [x.rstrip('\n').split('\t') for x in f if not x.startswith('#')]
    return sorok[0], sorok[1:]


def versek(rel, hcol, wcol, strcol):
    fej, sorok = tsv(rel)
    a, b, c = fej.index(hcol), fej.index(wcol), fej.index(strcol)
    szavak, strongok = collections.OrderedDict(), collections.defaultdict(set)
    for r in sorok:
        for v in r[a].split(';'):
            v = v.strip()
            szavak.setdefault(v, []).append(nrm(r[b]))
            for s in re.findall(r'G\d+', r[c]):
                strongok[v].add('G%04d' % int(s[1:]))
    return szavak, strongok


TV, TS = versek('konkordancia/TAGNT_kivonat.tsv', 'Igehely', 'Ragozott alak', 'Strong-szám')
MV, MS = versek('konkordancia/Macula_gorog.tsv', 'karoli', 'szo', 'strong')


def _index(V):
    ki = collections.defaultdict(set)
    for v, w in V.items():
        for x in w:
            ki[x].add(v)
    return ki


TI, MI = _index(TV), _index(MV)


def hol(ws, V, I):
    c = set.intersection(*[I.get(w, set()) for w in ws]) if ws else set()
    n = len(ws)
    return {v for v in c if any(V[v][i:i + n] == ws for i in range(len(V[v]) - n + 1))}


BK = dict(zip('Mat Mar Luk Joh Act Rom 1Co 2Co Gal Eph Phi Col 1Th 2Th 1Ti 2Ti Tit Phm Heb Jam 1Pe 2Pe 1Jo 2Jo 3Jo '
              'Jud Rev'.split(),
              'Mt Mk Luk Ján ApCsel Róm 1Kor 2Kor Gal Ef Fil Kol 1Thessz 2Thessz 1Tim 2Tim Tit Filem Zsid Jak 1Pét '
              '2Pét 1Ján 2Ján 3Ján Júd Jel'.split()))
VL = list(TV)
ordv = {v: i for i, v in enumerate(VL)}
SV = collections.defaultdict(list)                     # Strong -> a versek sorszámai (mindkét tanúnál)
for _v in VL:
    for _s in TS[_v] & MS.get(_v, set()):
        SV[_s].append(ordv[_v])

_H, Z = tsv('adat/thayer_szakaszok.tsv')
si, st, so = _H.index('szoveg'), _H.index('strong'), _H.index('sorszam')
REF = r'(\d?[A-Z][a-z]{1,2}) (\d+):(\d+)'
ref = re.compile(REF)
refz = re.compile(REF + r'$')
refe = re.compile(REF)
GR = '[Ͱ-Ͽἀ-῿᾽’\']+'
frz = re.compile(r'((?:%s )+%s)$' % (GR, GR))


def o(m):
    return ordv.get('%s %s:%s' % (BK.get(m[1]), m[2], m[3])) if m else None


def fejezet(i):
    return VL[i].rsplit(':', 1)[0]


def elotte_ref(t):
    """A rés előtti hivatkozás, utána legfeljebb zárójeles megjegyzés / kiadásjel."""
    u = re.sub(r'\s*(\((?:[^()]|\((?:[^()])*\))*\)|(?:Rec\.|R G|L|T|Tr|WH|G|Lbr\.|marginal reading|text|\s)+)$', '', t)
    return refz.search(t) or refz.search(u)


def modF(strong, elo, uto, mar):
    """Felsorolásos: a címszó versei a két szomszéd között, a szakaszban még nem hivatkozottak."""
    a, c = o(elotte_ref(elo)), o(refe.match(uto))
    if a is None or c is None or a >= c:
        return None
    L = SV.get(strong, [])
    return [i for i in L[bisect.bisect_right(L, a):bisect.bisect_left(L, c)] if i not in mar]


def modI(strong, elo, mar):
    """Idézetes: a rés előtti görög kifejezés ÚSZ-helyei; egyetlen hely csak a címszóval."""
    m = frz.search(elo)
    if not m:
        return None
    ws = [nrm(w) for w in m[1].split()]
    if not all(ws):
        return None
    v = hol(ws, TV, TI) & hol(ws, MV, MI)
    if len(v) != 1:
        return [ordv[x] for x in v]
    return [ordv[x] for x in v if strong in TS[x] & MS[x]]


def wilson(k, n):
    """(arány, alsó, felső) százalékban, 95%-os Wilson-intervallum."""
    p = k / n
    z = 1.96
    d = 1 + z * z / n
    c = p + z * z / 2 / n
    e = z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n)
    return 100 * p, 100 * (c - e) / d, 100 * (c + e) / d


def darabok(t):
    """Legfelső szintű (az elemen belül kiegyenlített zárójelű) „…, X; C” helyek: (kezdet, X, C kezdete)."""
    for m in re.finditer(r', ([^;]{1,60});\s*', t):
        X = m[1]
        if X.count('(') != X.count(')'):
            continue
        j = d = 0                                      # X az utolsó vessző utáni rész
        for i, ch in enumerate(X):
            d += (ch == '(') - (ch == ')')
            if ch == ',' and d == 0:
                j = i + 1
        yield m.start() + (1 + j if j else 0), X[j:].strip(), m.end()


def vesszok(t):
    """A legfelső szintű `,` és `;` helyei."""
    d = 0
    ki = []
    for i, ch in enumerate(t):
        d = max(0, d + (ch == '(') - (ch == ')'))
        if d == 0 and ch in ',;':
            ki.append(i)
    return ki


def ertek(X, elo):
    """Az elrejtett elem verssorszámai (rövid „17” alak a megelőző hivatkozás fejezetéből); None, ha nem elem."""
    if not re.search(r'[\wͰ-῿]', X):
        return None
    L = [o(m) for m in ref.finditer(X)]
    if L:
        return L
    a = elotte_ref(elo)
    m = re.match(r'\(?(\d{1,2})(?![\d:])', X)
    if a and m:
        v = ordv.get('%s %s:%s' % (BK.get(a[1]), a[2], m[1]))
        return [v] if v is not None else []
    return []


def meres():
    """(számlálók {(kulcs): [jó, összes]}, tévesztések). Az `alap` a `darabok`, a `bovitett` a `vesszok` anyaga."""
    C = collections.defaultdict(lambda: [0, 0])
    teves = []

    def szaml(kulcs, jo):
        C[kulcs][0] += bool(jo)
        C[kulcs][1] += 1

    def hiba(modszer, halmaz, jegy, r, elo, X, jel, uto, J, f):
        teves.append((modszer, halmaz, jegy, r[st], r[so], '%s ⟦%s⟧%s %s' % (elo[-45:], X, jel, uto[:12]),
                      ', '.join(VL[i] for i in J if i is not None), VL[f[0]]))

    for r in Z:
        t = r[si]
        mind = collections.Counter(o(m) for m in ref.finditer(t))
        for p, X, e in darabok(t):
            elo = t[:p].rstrip(' ,')
            J = ertek(X, elo)
            if J is None:
                continue
            sajat = [o(m) for m in ref.finditer(X)]
            mar = {k for k, v in mind.items() if v > sajat.count(k)}
            f = modF(r[st], elo, t[e:], mar)
            g = modI(r[st], elo, mar)
            if g and len(g) == 1:
                szaml('I', J == g)
            if g and len(g) == 1 and f and len(f) == 1:
                szaml('mindketto', J == f == g)
            if f and len(f) == 1:
                jo = J == f
                jegy = 'megjegyzes' if not refz.search(elo) else 'puszta'
                szaml('F', jo)
                if fejezet(f[0]) == fejezet(o(elotte_ref(elo))):
                    szaml('F azonos', jo)
                    szaml('F azonos ' + jegy, jo)
                    if not jo:
                        hiba('felsorolasos_azonos_fejezet', 'alap', jegy, r, elo, X, ';', t[e:], J, f)
                else:
                    szaml('F mas', jo)
    for r in Z:
        t = r[si]
        mind = collections.Counter(o(m) for m in ref.finditer(t))
        cut = vesszok(t)
        for a, b in zip(cut, cut[1:]):
            X = t[a + 1:b].strip()
            if len(X) > 60 or t[a] != ',':
                continue
            elo = t[:a]
            jegy = 'megjegyzes' if not refz.search(elo) else 'puszta'
            uto = t[b + 1:].lstrip()
            J = ertek(X, elo)
            if J is None or not refe.match(uto):
                continue
            sajat = [o(m) for m in ref.finditer(X)]
            mar = {k for k, v in mind.items() if v > sajat.count(k)}
            f = modF(r[st], elo, uto, mar)
            if not f or len(f) != 1 or fejezet(f[0]) != fejezet(o(elotte_ref(elo))):
                continue
            szaml('bovitett ' + jegy, J == f)
            if J != f and jegy == 'megjegyzes':
                hiba('felsorolasos_azonos_fejezet', 'bovitett', jegy, r, elo, X, t[b], uto, J, f)
    return C, teves


RES = re.compile(r',\s*((?:;\s*)+)')


def valodi_resek():
    """A valódi (egy elemű) rések, ahol a felsorolásos módszer egyetlen, azonos fejezetű jelöltet ad:
    [(strong, sorszam, kezdet, vég, vers)] a szakasztábla rendjében (a vak ítélő B-tételeinek sorrendje)."""
    ki = []
    for r in Z:
        t = r[si]
        mar = {o(x) for x in ref.finditer(t)}
        for m in RES.finditer(t):
            if m[1].count(';') != 1:
                continue
            elo = t[:m.start()]
            f = modF(r[st], elo, t[m.end():], mar)
            if f and len(f) == 1 and fejezet(o(elotte_ref(elo))) == fejezet(f[0]):
                ki.append((r[st], r[so], m.start(), m.end(), VL[f[0]]))
    return ki


def vak_tabla(nev):
    with open(os.path.join(MERES, nev), encoding='utf-8') as f:
        sorok = [x.split('\t') for x in f.read().split('\n') if x]
    return {r[0]: r[1:] for r in sorok[1:]}


def vak():
    """{'A': (egyező, összes, eltérő id-k), 'B': …}: a gépi jelölt és a vak ítélő egyezése."""
    gepi, itelet, feladat = vak_tabla('vak_gepi.tsv'), vak_tabla('vak_itelet.tsv'), vak_tabla('vak_feladat.tsv')
    assert set(gepi) == set(itelet) == set(feladat)
    ki = {}
    for betu in 'AB':
        ks = [k for k in gepi if k[0] == betu]
        elter = [k for k in ks if gepi[k][0] != itelet[k][0]]
        ki[betu] = (len(ks) - len(elter), len(ks), elter)
    assert ki == {'A': (49, 50, ['A35']), 'B': (15, 15, [])}, ki
    assert [gepi[k][0] for k in sorted(gepi) if k[0] == 'B'] == [x[4] for x in valodi_resek()]
    return ki


PROV = ('scope=F241-KI23.10 meres | forras=adat/thayer_szakaszok.tsv × konkordancia/TAGNT_kivonat.tsv × '
        'konkordancia/Macula_gorog.tsv | ts=2026-12-22')
VAK_PROV = ('scope=F241-KI23.10 vak | forras=naplok/THAYER_DONTESEK/meres/vak_gepi.tsv × vak_itelet.tsv | '
            'ts=2026-12-22')
SOROK = (                       # számláló, módszer, várt (jó, összes), megjegyzés
    ('F', 'felsorolasos', (665, 690), 'fejezet-szűkítés nélkül'),
    ('F azonos', 'felsorolasos_azonos_fejezet', (664, 677), 'a jelölt a megelőző igehely fejezetében'),
    ('F azonos puszta', 'felsorolasos_azonos_fejezet', (651, 662), 'ebből puszta hivatkozás után'),
    ('F azonos megjegyzes', 'felsorolasos_azonos_fejezet', (13, 15), 'ebből zárójeles megjegyzés után'),
    ('bovitett megjegyzes', 'felsorolasos_azonos_fejezet', (21, 23), 'bővebb anyag (, és ; tagolás), megjegyzés után'),
    ('bovitett puszta', 'felsorolasos_azonos_fejezet', (1105, 1121), 'bővebb anyag (, és ; tagolás), puszta után'),
    ('F mas', 'felsorolasos_mas_fejezet', (1, 13), 'a jelölt más fejezetben'),
    ('I', 'idezetes', (842, 964), 'egyetlen jelölt'),
    ('mindketto', 'felsorolasos+idezetes', (0, 0), 'mindkét módszer egyetlen jelöltet ad'),
)


def tablak():
    C, teves = meres()
    meresek = [['modszer', 'helyek', 'jo', 'arany', 'ci_also', 'ci_felso', 'megjegyzes', 'proveniencia']]

    def sor(modszer, k, n, megj, prov):
        sz = ['%.1f' % x for x in wilson(k, n)] if n else ['', '', '']
        meresek.append([modszer, str(n), str(k)] + sz + [megj, prov])

    for kulcs, modszer, vart, megj in SOROK:
        k, n = C.get(kulcs, [0, 0])
        assert (k, n) == vart, (kulcs, k, n, vart)
        sor(modszer, k, n, megj, PROV)
    for betu, (k, n, elter) in sorted(vak().items()):
        megj = {'A': 'vak ítélő, ismert helyek mintája', 'B': 'vak ítélő, valódi rések'}[betu]
        sor('felsorolasos_azonos_fejezet', k, n, megj + (', eltér: ' + ', '.join(elter) if elter else ''), VAK_PROV)
    tev = [['modszer', 'halmaz', 'jegy', 'strong', 'sorszam', 'kornyezet', 'valos', 'gepi', 'proveniencia']]
    tev += [list(x) + [PROV] for x in teves]
    return {'modszer_meres.tsv': meresek, 'tevesztesek.tsv': tev}


FEJ = '# GENERÁLT: naplok/THAYER_DONTESEK/mer_modszer.py — F241-KI23.10 módszermérés; kézzel nem szerkesztendő.'


def main(argv):
    elteres = 0
    for nev, sorok in tablak().items():
        assert not any('\t' in c or '\n' in c or '\r' in c for r in sorok for c in r)
        uj = ''.join(x + '\n' for x in [FEJ] + ['\t'.join(r) for r in sorok]).encode('utf-8')
        ut = os.path.join(MERES, nev)
        if '--ellenoriz' in argv:
            try:
                with open(ut, 'rb') as f:
                    jo = f.read() == uj
            except FileNotFoundError:
                jo = False
            elteres += not jo
            print('%s: %s' % (nev, 'azonos' if jo else 'ELTÉR'))
        else:
            with open(ut, 'wb') as f:
                f.write(uj)
        print('%s: %d sor' % (nev, len(sorok) - 1))
    return 1 if elteres else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
