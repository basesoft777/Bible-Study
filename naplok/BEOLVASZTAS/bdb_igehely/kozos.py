"""kozos.py — a KI23.5 írás nélküli előkészítésének közös segédjei (F241). Adattáblát nem ír.

Táblaolvasás, bemeneti hash, Macula-versek, Sefaria-BDB, és egy angol szakaszhely magyar párjának megkeresése.
A Sefaria-archívum a repón kívül áll (PARDES_TANU_BDB, alap: D:/pardes_tanu/bdb/api); szövege a repóba nem kerül, a listákban
csak a fájlnév áll (D:/pardes_tanu/bdb/LICENC.txt 5.)."""
import collections
import functools
import glob
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get('KI235_GYOKER') or os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
SEF_MAPPA = os.environ.get('PARDES_TANU_BDB') or 'D:/pardes_tanu/bdb/api'
SCRATCH = os.environ.get('KI235_SCRATCH') or 'D:/Claude/scratch/ki235'
TS = os.environ.get('KI235_TS') or '2026-12-23'
sys.path[:0] = [os.path.join(REPO, x) for x in ('eszkozok/olvaso_szerver', 'eszkozok/bdb_jelolt', 'eszkozok', 'archivum/bdb_egyreteg')]

G = '\u05f3'
RAFE = '\u05bf'
MAKKEF = '\u05be'
VEG = str.maketrans('ךםןףץ', 'כמנפצ')
HB = re.compile('[א-ת]')


# ---------------------------------------------------------------- táblák
def ut(rel):
    return os.path.join(REPO, rel)


def tsv(rel):
    """[dict] a `#` megjegyzéssorok nélkül; split('\\t'), csv modul nélkül. A `rel` lehet teljes út is."""
    fej, ki = None, []
    with open(rel if os.path.isabs(rel) else ut(rel), encoding='utf-8', newline='') as f:
        for s in f:
            s = s.rstrip('\r\n')
            if not s or s.startswith('#'):
                continue
            m = s.split('\t')
            if fej is None:
                fej = m
                continue
            ki.append(dict(zip(fej, m + [''] * (len(fej) - len(m)))))
    return ki


def beiras_elotti():
    """Ha a lista már be van írva a fába (áll a lánc naplója), a modul az `adat/` tábláit a lista `alap` commitjából adja: a lista
    ellenőrzése a beírás előtti cellákra szól, így a beírt fán is ugyanazt méri. A többi `kozos`-függő modul előtt hívandó."""
    global tsv
    if not os.path.exists(ut('naplok/BEOLVASZTAS/bdb_igehely/naplo.tsv')):
        return None
    with open(os.path.join(ITT, 'csere', 'ki23_5.tsv'), encoding='utf-8') as f:
        alap = next(m[1] for m in (re.match(r'# alap=([0-9a-f]{40})', s) for s in f) if m)
    mai = tsv

    def tsv(rel):
        if not rel.startswith('adat/'):
            return mai(rel)
        t = subprocess.run(['git', '-C', REPO, 'show', '%s:%s' % (alap, rel)], capture_output=True, check=True).stdout.decode('utf-8-sig')
        sorok = [s.rstrip('\r').split('\t') for s in t.split('\n') if s.strip('\r') and not s.startswith('#')]
        return [dict(zip(sorok[0], m + [''] * (len(sorok[0]) - len(m)))) for m in sorok[1:]]
    print('a lista már a fában áll: az adat/ táblái a beírás előtti commitból (%s)' % alap[:9])
    return alap


def fajl_hash(rel):
    with open(ut(rel), 'rb') as f:
        return hashlib.sha256(f.read().replace(b'\r\n', b'\n')).hexdigest()[:12]


def sha1(s):
    return hashlib.sha1(s.encode('utf-8')).hexdigest()


def ir(nev, scope, bemenet, fej, sorok, megj=''):
    """Lista a mappába; az első sor a proveniencia, benne a bemenetek hash-ei."""
    for s in sorok:
        if len(s) != len(fej):
            raise SystemExit('HIBA: %s: %d mező %d helyett: %r' % (nev, len(s), len(fej), s))
        for x in s:
            if '\t' in str(x) or '\n' in str(x):
                raise SystemExit('HIBA: tab vagy sortörés a mezőben: %r' % (s,))
    with open(os.path.join(ITT, nev), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# proveniencia: scope=%s | forras=%s | ts=%s\n' % (
            scope, ' + '.join('%s@%s' % (b, fajl_hash(b)) for b in bemenet), TS))
        if megj:
            f.write('# %s\n' % megj)
        f.write('\t'.join(fej) + '\n')
        for s in sorok:
            f.write('\t'.join(str(x) for x in s) + '\n')
    print('  -> %s: %d sor' % (nev, len(sorok)))


def itt(nev):
    p = os.path.join(ITT, nev)
    return tsv(p) if os.path.exists(p) else []


# ---------------------------------------------------------------- héber
def betu(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if 'א' <= c <= 'ת').translate(VEG)


def vaz(s):
    return betu(s).replace('פ', 'מ')


def snum(s):
    m = re.match(r'^H?0*(\d+)', s or '')
    return int(m.group(1)) if m else None


def pv(t):
    m = re.match(r'(\S+) (\d+):(\d+)$', t or '')
    return (m.group(1), int(m.group(2)), int(m.group(3))) if m else None


def st(v):
    return '%s %d:%d' % tuple(v)


PRE = {'', 'ו', 'ה', 'ב', 'כ', 'ל', 'מ', 'ש'}


def mater(v):
    """Teljes és hiányos írás egybevetése: a szóbelseji ו/י elhagyva."""
    return v if len(v) < 3 else v[0] + re.sub('[וי]', '', v[1:-1]) + v[-1]


@functools.lru_cache(None)
def macula():
    """{(könyv, c, v): [szó]}; szó = [(váz, strong, szó, lemma, gloss)] morfémánként; MT-számozás, Károli-könyvnév.

    A vers szavai FELSZÍNI sorrendben: a `ref` `!<n>` szósorszáma, azon belül az `xml_id` szerint (a tábla sorai 781 versnél a
    mondattani fa sorrendjében állnak)."""
    ki = collections.OrderedDict()
    for p in sorted(glob.glob(ut('konkordancia/Macula_heber_*.tsv'))):
        sorok = tsv(p)
        ks = collections.Counter(d['karoli'].rsplit(' ', 1)[0] for d in sorok if d['karoli'])
        konyv = ks.most_common(1)[0][0]
        versek = collections.OrderedDict()
        for d in sorok:
            m = re.match(r'\S+ (\d+):(\d+)!(\d+)', d['ref'])
            if m:
                versek.setdefault((konyv, int(m.group(1)), int(m.group(2))), []).append((int(m.group(3)), d['xml_id'], d))
        for v, morfemak in versek.items():
            sz = ki.setdefault(v, [])
            elozo = None
            for n, _id, d in sorted(morfemak, key=lambda x: x[:2]):
                if n != elozo:
                    sz.append([])
                    elozo = n
                sz[-1].append((vaz(d['szo']), snum(d['strong']) or snum(d['strong_x']), d['szo'], d['lemma'], d['gloss']))
    return ki


@functools.lru_cache(None)
def alias():
    a = collections.defaultdict(set)
    for d in tsv('konkordancia/BDB_strong_alias.tsv'):
        x, y = snum(d['masodlagos_strong']), snum(d['tabla_strong'])
        a[x].add(y)
        a[y].add(x)
    return a


def strongok(strong):
    n = snum(strong)
    return {n} | alias().get(n, set())


@functools.lru_cache(None)
def versstrong():
    return {k: {m[1] for w in ws for m in w if m[1]} for k, ws in macula().items()}


@functools.lru_cache(None)
def versszavak():
    """vers -> a szavak és morfémaláncok betűvázai (פ/מ megkülönböztetve)."""
    return {k: {f for w in ws for i in range(len(w)) for j in range(i + 1, len(w) + 1)
                for f in [betu(''.join(m[2] for m in w[i:j]))] if len(f) >= 2} for k, ws in macula().items()}


@functools.lru_cache(None)
def sefaria():
    """{strong-szám: [(rid, címszó, szöveg, fájlnév)]} a két BDB-szótárból."""
    ki = collections.defaultdict(list)
    latott = set()

    def szov(x):
        if isinstance(x, dict):
            for v in x.values():
                yield from szov(v)
        elif isinstance(x, list):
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
            for n in e.get('strong_numbers') or []:
                s = snum(str(n))
                if s:
                    ki[s].append((e['rid'], e['headword'], '\n'.join(szov(e.get('content'))), os.path.basename(p)))
    if not ki:
        raise SystemExit('HIBA: a Sefaria-archívum üres vagy nem érhető el: ' + SEF_MAPPA)
    return ki


def sima(t):
    return html.unescape(re.sub('<[^>]+>', '', t))


# ---------------------------------------------------------------- a BDB szakaszai és magyar párjuk
@functools.lru_cache(None)
def szakaszok():
    ki = collections.OrderedDict()
    for d in tsv('adat/bdb_szakaszok.tsv'):
        ki.setdefault(d['strong'], collections.OrderedDict())[d['sorszam']] = d
    return ki


@functools.lru_cache(None)
def magyar():
    """strong -> [(kulcs, jelentes_szam, szöveg)] a BDB forditas_hu cellái, táblasorrendben."""
    ki = collections.OrderedDict()
    for d in tsv('adat/forditasok.tsv'):
        if d['szotar'] != 'BDB' or d['mezo'] != 'forditas_hu' or not d['forditas_hu']:
            continue
        k = 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu' % (d['strong'], d['entry_id'], d['jelentes_szam'])
        ki.setdefault(d['strong'], []).append((k, d['jelentes_szam'], d['forditas_hu']))
    return ki


def helyek(szoveg, alak):
    """Az alak átfedő előfordulásai (a beolvasztó `elofordulas` számlálása)."""
    ki, p = [], szoveg.find(alak)
    while p >= 0 and alak:
        ki.append(p)
        p = szoveg.find(alak, p + 1)
    return ki


def furtok(t):
    """[(eleje, vége)]: alapjel a hozzá tartozó kombinálójelekkel (a kanonikus egyenértékűség egysége)."""
    ki = []
    for i, c in enumerate(t):
        if ki and unicodedata.combining(c):
            ki[-1] = (ki[-1][0], i + 1)
        else:
            ki.append((i, i + 1))
    return ki


def nfd(s):
    return unicodedata.normalize('NFD', s)


@functools.lru_cache(maxsize=None)
def _nfd_cella(s):
    return nfd(s)


def kan_helyek(szoveg, alak):
    """[(hely, a szöveg ott álló saját bájtjai)]: az alak bájtos előfordulásai és a vele kanonikusan egyenértékű (NFD-azonos)
    részek: pl. az összevont U+FB2B és a felbontott ש+pont."""
    ki = {p: alak for p in helyek(szoveg, alak)}
    cel = nfd(alak)
    if len(helyek(_nfd_cella(szoveg), cel)) == len(ki):        # gyors út: nincs a bájtosnál több egyenértékű előfordulás
        return sorted(ki.items())
    F = furtok(szoveg)
    for a in range(len(F)):
        gyujt = ''
        for i, j in F[a:]:
            gyujt += nfd(szoveg[i:j])
            if not cel.startswith(gyujt):
                break
            if gyujt == cel:
                p = F[a][0]
                if not any(p < q + len(r) and q < j for q, r in ki.items()):
                    ki[p] = szoveg[p:j]
                break
    return sorted(ki.items())


def atir(reszlet, regi, uj):
    """Az `uj` a cella saját bájtjaival: a `reszlet` (a cellában álló, a `regi`-vel egyenértékű rész) fürtjei állnak minden
    egyenértékű helyen; a `reszlet`-ben nem szereplő fürt a cella szokása szerint bontva vagy összevontan."""
    if reszlet == regi:
        return uj
    sajat = {nfd(reszlet[i:j]): reszlet[i:j] for i, j in furtok(reszlet)}
    osszevont = any('\ufb1d' <= c <= '\ufb4e' for c in reszlet)
    ki = ''
    for i, j in furtok(uj):
        x = uj[i:j]
        ki += sajat.get(nfd(x), x if osszevont else ''.join(nfd(c) if '\ufb1d' <= c <= '\ufb4e' else c for c in x))
    assert nfd(ki) == nfd(uj), (reszlet, regi, uj, ki)
    return ki


def magyar_par(strong, sorszam, alak, hanyadik, keres=helyek):
    """Az angol cella `hanyadik` (1-től) `alak`-jának magyar párja: (állapot, kulcs, cella szövege, k, n).

    állapot: `par` | `nincs_magyar` | `alak_nincs` | `darab_elter`. Csak darabszámra azonos párosítás számít párnak."""
    sorok = magyar().get(strong, [])
    if not sorok:
        return 'nincs_magyar', '', '', 0, 0
    sajat = [x for x in sorok if x[1] == 'sz%s' % sorszam]
    en = szakaszok()[strong][sorszam]['szoveg']
    if len(sajat) == 1:
        p = keres(sajat[0][2], alak)
        n = len(keres(en, alak))
        if len(p) == n and p:
            return 'par', sajat[0][0], sajat[0][2], hanyadik, n
        return ('darab_elter' if p else 'alak_nincs'), sajat[0][0], sajat[0][2], 0, len(p)
    if any(x[1].startswith('sz') for x in sorok):
        return 'nincs_magyar', '', '', 0, 0
    # összefüggő fordítás: az egész szócikkben kell a darabszámnak egyeznie
    elotte = ossz = 0
    for n, d in szakaszok()[strong].items():
        db = len(keres(d['szoveg'], alak))
        ossz += db
        if int(n) < int(sorszam):
            elotte += db
    cel = elotte + hanyadik
    hu = [(k, sz, p) for k, _, sz in sorok for p in range(1, len(keres(sz, alak)) + 1)]
    if not hu:
        return 'alak_nincs', '', '', 0, 0
    if len(hu) != ossz:
        return 'darab_elter', '', '', 0, len(hu)
    k, sz, p = hu[cel - 1]
    return 'par', k, sz, p, len(keres(sz, alak))


VART_FEJ = ['csoport', 'tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'cella_hash']
