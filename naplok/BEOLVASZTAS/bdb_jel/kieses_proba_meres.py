"""kieses_proba_meres.py — a „[…]” cserék régi alakjának mérése (F241-KI23.7; ~/.pardes/zarolista_1515/REGI_PROBA_ALAK.md).

  python kieses_proba_meres.py --gyoker <állapot> [--lista <csere-TSV>] [--ki <mérési TSV>]
      ellenőrző futás a listasorokra. A commitolt csere/kieses_proba_meres.tsv-t a kieses_csere.py írja (a listára nem vett
      jelöltek sorával együtt); a listasorok itt bájtra ugyanazok.

Minden listasorra: a cella szövegében (a `--gyoker` állapotból, a sorok sorrendjében lejátszva) a `regi` k/n előfordulása
körüli, két nem arab/szír/etióp szó közti helyen hány idegen írású szakasz és „[…]” áll (M), és a Sefaria-BDB ugyanazon
szomszéd szavak közti helyén hány arab/szír/etióp szakasz (N). `hibas`: N - M legalább annyi, ahány jelet a csere beír;
`jo`: N <= M (a helyen semmi nem hiányzik); `nem_merheto`: minden más. Magyar sornál, ha a magyar szomszéd szó az angollal
nem vethető össze, az angol cella azonos írásjelsorú és azonos héber/görög/szám környezetű helye méri az N-et.
Ahol ez sem ad párt, csak a NEV_SZERINTI_PAR név szerinti párlistája segít (kapitányi döntés), saját feltételekkel.
Adattáblát nem ír; a kapu (beolvaszt.py) és a listát előállító kieses_csere.py függvényeit nem használja.
A kieses_csere.py ezt a modult hívja: listára csak a `hibas` sor kerül."""
import argparse
import collections
import functools
import glob
import hashlib
import json
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
EN, FO = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
NYELV = {EN: 'angol', FO: 'magyar'}
UT = 'naplok/BEOLVASZTAS/bdb_jel/csere/kieses_proba_meres.tsv'
FEJ = ('sorkulcs', 'tabla', 'kulcs', 'mezo', 'regi', 'uj', 'mit_mert', 'eredmeny', 'proveniencia')
J = '[…]'
IDEGEN = re.compile('[\u0600-\u06ff\u0700-\u074f\u0750-\u077f\u1200-\u137f\ufb50-\ufdff\ufe70-\ufefc]')
SZO = re.compile(r'(?:[^\W_]|[\u0300-\u036f\u0591-\u05c7\u064b-\u065f\u0670\u0711\u0730-\u074a])+')
EGYSEG = re.compile(r'\[…\]|' + SZO.pattern)
FUGGETLEN = re.compile('[\u0590-\u05ff\u0370-\u03ff\u1f00-\u1fff0-9]')   # héber, görög, szám
# név szerinti magyar–angol pár, ahol a gép nem tud párosítani: (tábla, kulcs) -> (angol kulcs, a döntés). Zárt lista, nem
# általános út; bővíteni csak újabb döntéssel.
NEV_SZERINTI_PAR = {
    (FO, 'szotar=BDB|strong=H6808|entry_id=H6808|jelentes_szam=sz2|mezo=forditas_hu'):
        ('strong=H6808|sorszam=2', 'kapitányi döntés, 2026-12-25'),
}


def sorkulcs(r):
    return hashlib.sha1('\x1f'.join(r[o] for o in ('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj'))
                        .encode('utf-8')).hexdigest()[:16]


def proba_mezo(r, hely):
    return 'hibas::%s::nem_keresheto: merve: %s#%s' % (hely, UT, sorkulcs(r))


@functools.lru_cache(None)
def alak(szo):
    d = unicodedata.normalize('NFKD', szo)
    d = ''.join(c for c in d if not unicodedata.combining(c) and unicodedata.category(c)[0] in 'LN').lower()
    return d.translate(str.maketrans('ךםןףץ', 'כמנפצ'))


@functools.lru_cache(None)
def idegen(szo):
    return any(IDEGEN.match(c) and c.isalpha() for c in unicodedata.normalize('NFKC', szo))


@functools.lru_cache(None)
def szavak(s):
    """A nem arab/szír/etióp szavak: (alak, kezdet, vég)."""
    return [(alak(m[0]), m.start(), m.end()) for m in SZO.finditer(s) if alak(m[0]) and not idegen(m[0])]


def egyezik(x, y):
    """Azonos alak, vagy latin betűs rövidítés (Ex / Exod, Gn / Gen): azonos kezdőbetű és részsorozat."""
    if x == y:
        return True
    if not (x.isascii() and y.isascii() and x.isalpha() and y.isalpha()) or x[0] != y[0]:
        return False
    r, h = sorted((x, y), key=len)
    it = iter(h)
    return len(r) > 1 and all(c in it for c in r)


def egysegek(resz):
    """A rész idegen írású szakaszai és „[…]” jelei: [[egységek szövege]]; a csak szóközzel elválasztottak egy szakasz."""
    ki, veg = [], None
    for m in EGYSEG.finditer(resz):
        if m[0] != J and not (idegen(m[0]) and alak(m[0])):
            continue
        if veg is not None and not resz[veg:m.start()].strip():
            ki[-1].append(m[0])
        else:
            ki.append([m[0]])
        veg = m.end()
    return ki


def hely(cella, p, q):
    """A [p, q) körüli hely: (bal szavak, jobb szavak, a köztes rész kezdete és vége)."""
    w = szavak(cella)
    bal = [x for x in w if x[2] <= p]
    jobb = [x for x in w if x[1] >= q]
    return (tuple(x[0] for x in bal[-2:]), tuple(x[0] for x in jobb[:2]),
            bal[-1][2] if bal else 0, jobb[0][1] if jobb else len(cella))


# ---------------------------------------------------------------- Sefaria-archívum
@functools.lru_cache(None)
def _index():
    ki = collections.defaultdict(list)
    fajlok = sorted(glob.glob(os.path.join(os.environ['PARDES_TANU_BDB'], '*.json')))
    if not fajlok:
        raise SystemExit('HIBA: üres Sefaria-archívum (PARDES_TANU_BDB)')
    for f in fajlok:
        with open(f, encoding='utf-8') as fh:
            for x in json.load(fh):
                n = re.match(r'\d+', str(x.get('strong_number', '')))
                if n and x.get('parent_lexicon') == 'BDB Augmented Strong' and f not in ki[int(n[0])]:
                    ki[int(n[0])].append(f)
    return ki


def _ertekek(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str):
                if k in ('definition', 'headword'):
                    yield v
            else:
                yield from _ertekek(v)
    elif isinstance(o, list):
        for v in o:
            yield from _ertekek(v)


@functools.lru_cache(None)
def sefaria(strong):
    """[(fájlnév, fájl-sha1, címke nélküli szöveg, szavak)]."""
    ki = []
    for f in _index().get(int(strong[1:].split('.')[0].rstrip('abcdefg')), []):
        with open(f, 'rb') as fh:
            b = fh.read()
        t = ' '.join(_ertekek([x for x in json.loads(b) if x.get('parent_lexicon') in
                               ('BDB Dictionary', 'BDB Aramaic Dictionary')]))
        t = re.sub(r'<[^>]*>', '', t)
        ki.append((os.path.basename(f), hashlib.sha1(b).hexdigest()[:12], t, szavak(t)))
    return ki


def sefaria_helyek(strong, bal, jobb):
    """A Sefaria helyei a szomszéd szavak között: a két közvetlen szomszéd egyezik, és legalább az egyik oldalon a
    második is. Ha van 2+2 egyezés, csak azok számítanak. [(N szakasz, fájl, fájl-sha1)]."""
    if not bal or not jobb:
        return []
    ki = collections.defaultdict(list)
    for fajl, h, t, w in sefaria(strong):
        for i in range(len(w) - 1):
            if not (egyezik(bal[-1], w[i][0]) and egyezik(jobb[0], w[i + 1][0])):
                continue
            b2 = len(bal) > 1 and i > 0 and egyezik(bal[-2], w[i - 1][0])
            j2 = len(jobb) > 1 and i + 2 < len(w) and egyezik(jobb[1], w[i + 2][0])
            if b2 or j2:
                ki[b2 + j2].append((egysegek(t[w[i][2]:w[i + 1][1]]), fajl, h))
    return ki[max(ki)] if ki else []


# ---------------------------------------------------------------- magyar sor: az angol pár helye
def irasjelek(resz):
    return ''.join(c for c in EGYSEG.sub(lambda m: '' if m[0] == J or idegen(m[0]) else m[0], resz)
                   if not c.isspace() and c not in '—׳')


def kornyezet(cella, a, b):
    """A hely nyelvfüggetlen környezete: előtte és utána a két legközelebbi héber/görög szó vagy szám."""
    w = [x for x in szavak(cella) if FUGGETLEN.search(x[0])]
    return tuple(x[0] for x in w if x[2] <= a)[-2:], tuple(x[0] for x in w if x[1] >= b)[:2]


def angol_parok(cellak, strong, sz, jegy, jelsor):
    """Az angol cellák azonos írásjelsorú és környezetű helyei: [(kulcs, bal, jobb)]."""
    ki = []
    for (t, k), s in cellak.items():
        if t != EN or not k.startswith('strong=%s|sorszam=' % strong) or sz not in ('teljes', 'sz' + k.split('=')[-1]):
            continue
        w = szavak(s)
        for x, y in zip(w, w[1:]):
            a, b = x[2], y[1]
            if irasjelek(s[a:b]) == jelsor and kornyezet(s, a, b) == jegy:
                bal, jobb, _a, _b = hely(s, a, b)
                ki.append((k, bal, jobb))
    return ki


def kozos_szomszed_parok(cellak, strong, sz, jelsor, bal, jobb):
    """Az angol cellák azonos írásjelsorú helyei, ahol az egyik oldalon a közvetlen szomszéd szó azonos, a másik oldal két
    szava közül pedig legalább egy (héber szó, átírás, szám): [(kulcs, bal, jobb)]."""
    ki = []
    if not bal or not jobb:
        return ki
    for (t, k), s in cellak.items():
        if t != EN or not k.startswith('strong=%s|sorszam=' % strong) or sz not in ('teljes', 'sz' + k.split('=')[-1]):
            continue
        w = szavak(s)
        for x, y in zip(w, w[1:]):
            if irasjelek(s[x[2]:y[1]]) != jelsor:
                continue
            b, j, _a, _b = hely(s, x[2], y[1])
            if b and j and (b[-1] == bal[-1] and set(j) & set(jobb) or j[0] == jobb[0] and set(b) & set(bal)):
                ki.append((k, b, j))
    return ki


def angol_uton(cellak, strong, sz, elotte, a, b, bal, jobb):
    """Magyar sor angol párja: (a mérés módja, Sefaria-találatok, ok). Először az azonos héber/görög/szám környezet, ha az
    nem ad helyet, az azonos szomszéd szavak."""
    jegy, jelsor = kornyezet(elotte, a, b), irasjelek(elotte[a:b])
    ok = 'a magyar szomszéd szó nem vethető össze az angollal'
    utak = []
    if len(jegy[0]) + len(jegy[1]) >= 2:
        utak.append(('héber/szám környezet', angol_parok(cellak, strong, sz, jegy, jelsor)))
    utak.append(('közös szomszéd szavak', kozos_szomszed_parok(cellak, strong, sz, jelsor, bal, jobb)))
    for nev, parok in utak:
        if not parok:
            ok += '; %s alapján nincs azonos írásjelsorú angol pár' % nev
            continue
        helyek = [sefaria_helyek(strong, pb, pj) for _k, pb, pj in parok]
        if not all(helyek):
            ok += '; %s alapján talált angol pár helye a Sefariában nem azonosítható' % nev
            continue
        mod = 'az angol pár (%s; „%s” és „%s” között) helyén, azonos írásjelsor és %s alapján' % (
            ', '.join(sorted({x[0].split('|')[-1] for x in parok})), ' '.join(parok[0][1]), ' '.join(parok[0][2]), nev)
        return mod, [x for h in helyek for x in h], ''
    return '', [], ok


def nev_szerinti(r, elotte, cellak, strong, sz, resz, gepi):
    """A NEV_SZERINTI_PAR sorának mérése: (eredmeny, mit_mert, sefaria-megjegyzés). `hibas`, ha a `regi` a magyar és a
    megnevezett angol cellában is pontosan egyszer áll, az angol hely saját Sefaria-mérése `hibas`, és a magyar helyen nincs
    idegen írású szó; különben `nem_merheto`. `resz`: a magyar hely szövege, `gepi`: a gépi mérés eredménye."""
    ek, dontes = NEV_SZERINTI_PAR[r['tabla'], r['kulcs']]
    eleje = 'név szerinti döntés a párról (%s): angol pár %s; a gépi mérés: %s' % (dontes, ek, gepi)
    baj = lambda ok: ('nem_merheto', '%s; %s' % (eleje, ok), '-')   # noqa: E731
    angol = cellak.get((EN, ek), '')
    db = [sum(s.startswith(r['regi'], i) for i in range(len(s))) for s in (elotte, angol)]
    if db != [1, 1]:
        return baj('a `regi` a magyar cellában %d-szer, az angolban %d-szer áll (mindkettőben egyszer kell)' % tuple(db))
    if any(idegen(m[0]) and alak(m[0]) for m in SZO.finditer(resz)):
        return baj('a magyar helyen idegen írású szó áll')
    e, mit, sef = meres(dict(r, tabla=EN, kulcs=ek, mezo='szoveg'), angol, cellak, strong, sz)
    if e != 'hibas':
        return baj('az angol hely mérése nem `hibas`, hanem `%s`: %s' % (e, mit))
    return 'hibas', '%s; a magyar helyen nincs idegen írású szó; az angol hely: %s' % (eleje, mit), sef


# ---------------------------------------------------------------- mérés
def _itel(talalatok, m, kell):
    """Egy (N szakasz, ...) találatlista ítélete, ha egybehangzó: (eredmény, N, hiányzó szavak, fájl, sha1) vagy None."""
    e = {'jo' if len(n) <= m else 'hibas' if len(n) - m >= kell else 'keves' for n, _f, _h in talalatok}
    if len(e) != 1:
        return None
    n, fajl, h = talalatok[0]
    return e.pop(), len(n), ' '.join(x for g in n for x in g), fajl, h


def meres(r, elotte, cellak, strong, sz):
    """(eredmeny, mit_mert, sefaria-megjegyzés). `elotte`: a cella a csere előtt; `cellak`: {(tábla, kulcs): szöveg}."""
    k, n = map(int, r['elofordulas'].split('/'))
    pz = [i for i in range(len(elotte)) if elotte.startswith(r['regi'], i)]
    if len(pz) != n:
        return 'nem_merheto', 'a `regi` %d-szer áll a cellában a várt %d helyett' % (len(pz), n), '-'
    p, q = pz[k - 1], pz[k - 1] + len(r['regi'])
    bal, jobb, a, b = hely(elotte, p, q)
    resz = elotte[a:b]
    cella = egysegek(resz)
    m, kell = len(cella), r['uj'].count(J) - r['regi'].count(J)
    van = ' '.join(x for g in cella for x in g)
    itt = 'a cellában „%s” és „%s” között %s' % (
        ' '.join(bal) or '(eleje)', ' '.join(jobb) or '(vége)',
        '%d idegen szakasz vagy jel áll (%s)' % (m, van) if m else 'nincs idegen írású szó és „[…]” sem')
    modok = 'közvetlenül'
    talalat = sefaria_helyek(strong, bal, jobb)
    if not talalat and r['tabla'] == FO:
        modok, talalat, ok = angol_uton(cellak, strong, sz, elotte, a, b, bal, jobb)
        if not talalat:
            if (r['tabla'], r['kulcs']) in NEV_SZERINTI_PAR:
                return nev_szerinti(r, elotte, cellak, strong, sz, resz, '%s; %s' % (itt, ok))
            return 'nem_merheto', '%s; %s' % (itt, ok), '-'
    if not talalat:
        return 'nem_merheto', '%s; a Sefaria-BDB-ben a hely a szomszéd szavak alapján nem azonosítható' % itt, '-'
    x = _itel(talalat, m, kell)
    if x is None:
        return 'nem_merheto', '%s; a Sefaria-találatok eltérő ítéletet adnak' % itt, '-'
    e, db, szo, fajl, h = x
    sef = 'Sefaria-BDB %s@%s' % (fajl, h)
    mit = '%s, a Sefaria-BDB-ben %s %d arab/szír/etióp szakasz áll%s' % (
        itt, modok, db, ' (%s)' % szo if szo else '')
    if e == 'keves':
        return 'nem_merheto', '%s, ami kevesebb hiányt mutat, mint a beírandó %d jel' % (mit, kell), sef
    return e, '%s; beírandó jel: %d' % (mit, kell), sef


def cellak_beolvas(gyoker):
    """({(tábla, kulcs): szöveg}, {tábla: fájl-hash})."""
    ki, hashek = {}, {}
    for rel in (EN, FO):
        with open(os.path.join(gyoker, rel), 'rb') as f:
            b = f.read().replace(b'\r\n', b'\n')
        hashek[rel] = hashlib.sha256(b).hexdigest()[:12]
        fej = None
        for s in b.decode('utf-8-sig').split('\n'):
            if not s or s.startswith('#'):
                continue
            m = s.split('\t')
            if fej is None:
                fej = m
                continue
            r = dict(zip(fej, m))
            if rel == EN:
                ki[rel, 'strong=%s|sorszam=%s' % (r['strong'], r['sorszam'])] = r['szoveg']
            elif r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu':
                ki[rel, 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu'
                   % (r['strong'], r['entry_id'], r['jelentes_szam'])] = r['forditas_hu']
    return ki, hashek


def mer_sor(r, elotte, cellak, hashek, ts):
    """Egy csere mérési sora. `elotte`: a cella szövege a csere előtt (a korábbi `hibas` cserék már beírva)."""
    t, k = r['tabla'], r['kulcs']
    strong = re.search(r'strong=(H[^|]+)', k)[1]
    sz = 'sz' + k.split('sorszam=')[1] if t == EN else k.split('jelentes_szam=')[1].split('|')[0]
    eredeti = cellak.get((t, k))
    h = hashlib.sha1((eredeti or '').encode('utf-8')).hexdigest()
    if eredeti is None or h != r['cella_hash']:
        e, mit, sef = 'nem_merheto', 'elavult: a cella ma más, mint amire a sor szól (cella_hash)', '-'
    else:
        e, mit, sef = meres(r, elotte, cellak, strong, sz)
    prov = 'scope=%s %s | forras=kieses_proba_meres.py + %s@%s + %s | cella_sha1=%s | ts=%s' % (
        strong, NYELV[t], t, hashek[t], sef, h, ts)
    return dict(zip(FEJ, (sorkulcs(r), t, k, r['mezo'], r['regi'], r['uj'], mit, e, prov)))


def mer_lista(cserek, gyoker, ts):
    """A cserék mérése a lista sorrendjében (egy cellán a `hibas` sor beíródik a következő elé): [mérési sor]."""
    cellak, hashek = cellak_beolvas(gyoker)
    most, ki, latott = {}, [], set()
    for r in cserek:
        c = (r['tabla'], r['kulcs'])
        s = most.get(c, cellak.get(c, ''))
        m = mer_sor(r, s, cellak, hashek, ts)
        if m['eredmeny'] == 'hibas':
            pz = [i for i in range(len(s)) if s.startswith(r['regi'], i)]
            p = pz[int(r['elofordulas'].split('/')[0]) - 1]
            most[c] = s[:p] + r['uj'] + s[p + len(r['regi']):]
        if m['sorkulcs'] in latott:
            raise SystemExit('HIBA: ismétlődő sorkulcs %s' % m['sorkulcs'])
        latott.add(m['sorkulcs'])
        ki.append(m)
    return ki


def ir(ut, sorok):
    for s in sorok:
        if any('\t' in s[o] or '\n' in s[o] for o in FEJ):
            raise SystemExit('HIBA: tab vagy sortörés a mezőben: %s' % s['sorkulcs'])
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(FEJ) + '\n')
        f.write(''.join('\t'.join(s[o] for o in FEJ) + '\n' for s in sorok))


def lista_beolvas(ut):
    """(a `#` sorok, [sor-dict])."""
    with open(ut, encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    elo = [s for s in sorok if s.startswith('#')]
    adat = [s.split('\t') for s in sorok if s and not s.startswith('#')]
    return elo, [dict(zip(adat[0], m)) for m in adat[1:]]


def fo():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--gyoker', required=True)
    p.add_argument('--lista', default=os.path.join(ITT, 'csere', 'kieses_jel.tsv'))
    p.add_argument('--ki', required=True)
    a = p.parse_args()
    elo, cserek = lista_beolvas(a.lista)
    ts = re.search(r'\bts=(\d{4}-\d\d-\d\d)', '\n'.join(elo))[1]
    sorok = mer_lista(cserek, a.gyoker, ts)
    ir(a.ki, sorok)
    print('mért sor: %d' % len(sorok), sorted(collections.Counter(
        (NYELV[s['tabla']], s['eredmeny']) for s in sorok).items()))
    for s in sorok:
        if s['eredmeny'] != 'hibas':
            print(s['eredmeny'], s['kulcs'], s['mit_mert'])


if __name__ == '__main__':
    fo()