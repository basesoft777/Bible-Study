#!/usr/bin/env python
"""ARCHÍV, egyszeri migráció (F241-BDB1, 2026-12-22): a beolvasztás maqqéfjeinek utóellenőrzése és javítása.

A `beolvaszt_2.py` / `beolvaszt_geres.py` tanúja csak annyi volt, hogy a szópár létezik valahol, ezért hamis kötések is az
adatba kerültek. Itt a 9bffe4f39 commit óta keletkezett minden kötés (angol és magyar) a saját Sefaria-cikk, az idézett
vers (TAHOT) és a TAHOT maqqéfjei szerint ítéletet kap; tanú nélkül a nyers alak áll vissza. Újra nem fut (a napló
léte a jel); fogyasztó nem importálja. Napló: naplok/BDB_BEOLVASZTAS_3_2026-12-22.tsv (változott),
naplok/BDB_MAQQEF_IGAZOLT_2026-12-22.tsv (maradt), naplok/BDB_MAQQEF_MARADEK_2026-12-22.tsv (nyitott).

  python archivum/bdb_egyreteg/beolvaszt_maqqef_javit.py [--ir]
TSV: split('\\t') / '\\t'.join, csv modul nélkül.
"""
import collections
import hashlib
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

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(ITT))
ut = lambda *p: os.path.join(GYOKER, *p)
EN_UT, HU_UT = ut('adat', 'bdb_szakaszok.tsv'), ut('adat', 'forditasok.tsv')
JEL_UT = ut('adat', 'bdb_forras_jelolt.tsv')
NAPLO = ut('naplok', 'BDB_BEOLVASZTAS_3_2026-12-22.tsv')
IGAZOLT = ut('naplok', 'BDB_MAQQEF_IGAZOLT_2026-12-22.tsv')
MARADEK = ut('naplok', 'BDB_MAQQEF_MARADEK_2026-12-22.tsv')
SEFARIA = 'D:/pardes_tanu/bdb/api'
ALAP = '9bffe4f39'

nfd = lambda t: unicodedata.normalize('NFD', t)
VEG = str.maketrans('ךםןףץ', 'כמנפצ')
LAZ = str.maketrans({'פ': 'מ', 'ף': 'מ', 'ם': 'מ', 'ד': 'ר', 'ך': 'כ', 'ן': 'נ', 'ץ': 'צ'})
vaz = lambda t: ''.join(c for c in nfd(t) if 'א' <= c <= 'ת')
nv = lambda t: vaz(t).translate(VEG)
lz = lambda t: vaz(t).translate(LAZ)
SZ = 'א-ת\ufb1d-\ufb4f\u0591-\u05bd\u05bf-\u05c7'
SZO = re.compile('[%s]+' % SZ)
ELV = re.compile('[ ־׳]*')                        # ami egy futamon belül két szó közt állhat
KOT = re.compile('([%s]+)(׳?)־(?=([%s]+))' % (SZ, SZ))
betu_e = lambda c: 'א' <= c <= 'ת'

# A megbízó kézi tételei (saját Sefaria-szöveg): (Strong, sorszám, régi, új, Sefaria-részlet pontozás nélkül)
KEZI = [
    ('H3672', '4', 'כָּלִֿךּ־נְַרוֺת', 'כָּל־כִּנְרוֺת', 'כל־כנרות'),
    ('H0518', '9', 'וְאִםִ־בּינָה', 'וְאִם־בִּינָה', 'ואם־בינה'),
    ('H6910', '2', 'כּוּר כֶּסֶףאֶ֗֗֗לאתּוֺךְ קְבֻצַת', 'קְבֻצַת כֶּסֶף ֗֗֗ אֶל־תּוֺךְ כּוּר', 'אל־תוך כור'),
    ('H8432', '2', 'הַיָּם ויבאואֶ֗֗֗לאתּוֺךְ', 'ויבאו ֗֗֗ אֶל־תּוֺךְ הַיָּם', 'ויבאו … אל־תוך הים'),
]

KONYVEK = {'Exod': '2Móz', 'Deut': '5Móz', 'Josh': 'Józs', 'Judg': 'Bír', 'Ruth': 'Ruth', '1Sam': '1Sám', '2Sam': '2Sám',
           '1Kin': '1Kir', '2Kin': '2Kir', '1Chr': '1Krón', '2Chr': '2Krón', 'Psa': 'Zsolt', 'Psalm': 'Zsolt', 'Prov': 'Péld',
           'Eccl': 'Préd', 'Song': 'Én', 'Ezek': 'Ez', 'Hosea': 'Hós', 'Joel': 'Jóel', 'Amos': 'Ám', 'Obad': 'Abd',
           'Jonah': 'Jón', 'Micah': 'Mik', 'Nahum': 'Náh', 'Zeph': 'Zof', 'Zech': 'Zak', 'Ezra': 'Ezsd'}


def olvas(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read().split('\n')


def regi(p):
    return subprocess.run(['git', 'show', ALAP + ':' + p], capture_output=True, cwd=GYOKER, check=True).stdout.decode('utf-8').split('\n')


def tabla(sorok):
    """(fejléc-index, [(sorindex, mezőlista)])."""
    n0 = next(i for i, s in enumerate(sorok) if s and not s.startswith('#'))
    ix = {c: i for i, c in enumerate(sorok[n0].split('\t'))}
    return ix, [(n, s.split('\t')) for n, s in enumerate(sorok) if n > n0 and s and not s.startswith('#')]


# ---------------------------------------------------------------- tanúk
def konyvtabla():
    k = dict(KONYVEK)
    for s in olvas(ut('konkordancia', 'Konyv_normalizalo_tabla.tsv'))[1:]:
        p = s.rstrip('\r').split('\t')
        if len(p) > 1 and p[1]:
            for a in [p[0], p[1]] + (p[3].split(',') if len(p) > 3 else []):
                if a.strip():
                    k.setdefault(a.strip().replace(' ', ''), p[1])
    return k


class Tahot:
    def __init__(self):
        versek = collections.OrderedDict()
        for s in olvas(ut('konkordancia', 'TAHOT_kivonat.tsv'))[1:]:
            p = s.split('\t')
            if len(p) > 3:
                versek.setdefault(p[0], []).append((p[1], p[2], p[3]))
        self.vers, self.kotott, self.szavak = {}, set(), set()
        for hely, toks in versek.items():
            w, elo = [], ''
            for st, alak, kiejt in toks:
                a = nv(alak)
                if re.match(r'H900[1-9]$|H9010$', st):
                    elo += a
                    continue
                if st.startswith('H90') and w and not elo:       # toldalék; függő előraggal (לוֹ) új szó
                    w[-1][0] += a
                else:
                    w.append([elo + a, False])
                    elo = ''
                w[-1][1] = kiejt.rstrip().endswith('-')
                self.szavak.add(a)
            self.vers[hely] = [(x, k) for x, k in w]
            self.szavak.update(x for x, _ in w)
            self.kotott.update((a[0], b[0]) for a, b in zip(w, w[1:]) if a[1])


def futamok(t):
    """A szöveg héber futamai: szavak (re.Match) listái, ha köztük csak szóköz, maqqéf, geres áll."""
    f = []
    for m in SZO.finditer(t):
        if not vaz(m[0]):
            continue
        if f and ELV.fullmatch(t[f[-1][-1].end():m.start()]):
            f[-1].append(m)
        else:
            f.append([m])
    return f


class Sefaria:
    def __init__(self):
        self.strong, self.cimszo, self.fej = collections.defaultdict(dict), collections.defaultdict(dict), collections.defaultdict(set)

        def lap(x):
            if isinstance(x, dict):
                for v in x.values():
                    yield from lap(v)
            elif isinstance(x, list):
                for v in x:
                    yield from lap(v)
            elif isinstance(x, str):
                yield x
        for f in os.scandir(SEFARIA):
            with open(f.path, encoding='utf-8') as g:
                try:
                    v = json.load(g)
                except ValueError:
                    continue
            for e in v if isinstance(v, list) else []:
                lex = e.get('parent_lexicon')
                if lex == 'BDB Augmented Strong' and e.get('strong_number'):
                    self.fej[str(e['strong_number'])].add(vaz(e.get('headword', '')))
                if lex not in ('BDB Dictionary', 'BDB Aramaic Dictionary'):
                    continue
                t = nfd(re.sub(r'<[^>]+>', '', ' '.join(lap(e['content']))))
                self.cimszo[vaz(e.get('headword', ''))][e.get('rid')] = t
                for n in e.get('strong_numbers') or []:
                    self.strong[str(n)][e.get('rid')] = t
        self.memo = {}

    def cikkek(self, st):
        """[(cikkek {rid: szöveg}, kulcs)]: a Strong cikkei, utána a címszó szerintiek."""
        n = str(int(re.match(r'H0*(\d+)', st)[1]))
        a = self.strong.get(n, {})
        c = {}
        for h in sorted(self.fej.get(n, ())):
            c.update(self.cimszo.get(h, {}))
        return [(x, k) for x, k in ((a, (st, 's')), (c, (st, 'c'))) if x]

    def index(self, cikk, kulcs):
        """(szópárok, ablakok): [(a, b, kötve, rid, futamszöveg, c-jelzés)], {rendezett laza kulcs: [(rend, futam)]}."""
        if kulcs not in self.memo:
            parok, ablak = [], collections.defaultdict(list)
            for rid, t in cikk.items():
                for ms in futamok(t):
                    a, e = ms[0].start(), ms[-1].end()
                    if t[a - 1:a] == '׳':
                        a -= 1
                    if t[e:e + 1] == '׳':
                        e += 1
                    txt = ' '.join(t[a:e].split())
                    w = []
                    for i, m in enumerate(ms):
                        veg = t[m.end():ms[i + 1].start()] if i + 1 < len(ms) else t[m.end():m.end() + 2]
                        g = t[m.start() - 1:m.start()] == '׳' and not (i and ms[i - 1].end() == m.start() - 1)
                        w.append((m[0], g or veg.startswith('׳'), '־' in veg, i == len(ms) - 1))
                    for x, y in zip(w, w[1:]):
                        parok.append((nv(x[0]), nv(y[0]), x[2], rid, txt))
                    for i in range(len(w)):
                        for j in range(i + 2, min(len(w), i + 14) + 1):
                            r = tuple(lz(x[0]) for x in w[i:j])
                            ablak[tuple(sorted(r))].append((r, w[i:j], rid, txt))
            self.memo[kulcs] = (parok, ablak)
        return self.memo[kulcs]


def egy_elteres(a, b):
    """Legfeljebb egy betű csere, beszúrás vagy törlés."""
    if a == b:
        return True
    if abs(len(a) - len(b)) > 1:
        return False
    if len(a) > len(b):
        a, b = b, a
    i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), len(a))
    return a[i + (len(a) == len(b)):] == b[i + 1:]


def kozel(a, b, x, y):
    return ((a == x and len(y) >= 2 and egy_elteres(b, y)) or (b == y and len(x) >= 2 and egy_elteres(a, x))
            or (len(x) >= 3 and len(y) >= 3 and egy_elteres(a, x) and egy_elteres(b, y)))


def egyezes(parok, harmas, x, y, geres, probak=(True, False)):
    """parok: (a, b, kötve, tanú); harmas: (a, b1+b2, kötve, tanú). → ('k'|'s', tanú) vagy None; a pontos egyezés előbb."""
    for pontos in probak:
        proba = (lambda a, b: a == x and b == y) if pontos else (
            lambda a, b: kozel(a, b, x, y) or (geres and len(y) <= 3 and a == x and b.startswith(y)))
        talalt = [(k, t) for a, b, k, t in parok if proba(a, b)]
        if not talalt and not pontos:
            talalt = [(k, t) for a, b, k, t in harmas if a == x and b == y]
        if talalt:
            k = [t for k, t in talalt if k]
            return ('k', k[0]) if k else ('s', talalt[0][1])
    return None


class Biro:
    def __init__(self):
        self.th, self.sef, self.konyv = Tahot(), Sefaria(), konyvtabla()
        self.hiv = re.compile(r'(?<![\w:])((?:[1-5] ?)?[A-ZÁÉÍÓÖŐÚÜ][a-záéíóöőúüű]+\.? ?)?(\d{1,3}):(\d{1,3})')

    def versek(self, t, tol, ig):
        """A futam környékén idézett igehelyek (a könyv a megelőző hivatkozásból öröklődik)."""
        ki, konyv = [], None
        for m in self.hiv.finditer(t):
            if m[1]:
                konyv = self.konyv.get(m[1].replace(' ', '').rstrip('.'))
            if m.start() > ig + 250:
                break
            h = '%s %s:%s' % (konyv, m[2], m[3])
            if m.start() >= tol - 150 and h in self.th.vers:
                ki.append(h)
        return ki

    def ablakok(self, cikkek, futam, i, nmin):
        """A kötést tartalmazó, a saját cikkben (bármely rendben) meglévő ablakok, a legnagyobb elöl."""
        for cikk, kulcs in cikkek:
            _, ablak = self.sef.index(cikk, kulcs)
            for n in range(min(14, len(futam)), nmin - 1, -1):
                for a in range(max(0, i + 2 - n), min(i, len(futam) - n) + 1):
                    r = tuple(lz(m[0]) for m in futam[a:a + n])
                    hit = ablak.get(tuple(sorted(r)))
                    if hit:
                        yield a, n, hit, r

    def itel(self, st, t, futam, i, hivszoveg):
        """A futam i. és i+1. szava közti kötés ítélete: (osztály, tanú, rend-adat)."""
        x, y = nv(futam[i][0]), nv(futam[i + 1][0])
        geres = '׳' in t[futam[i].start() - 1:futam[i + 1].end() + 1]
        cikkek = self.sef.cikkek(st)
        # a legalább háromszavas ablak erősebb tanú a máshol egymás mellett álló párnál: ha a cikk egyetlen más
        # rendben hozza, és abban a pár nincs kötve, az ablak átrendezendő
        for a, n, hit, r in self.ablakok(cikkek, futam, i, 3):
            rendek = {h[0] for h in hit}
            par = (lz(futam[i][0]), lz(futam[i + 1][0]))
            if r not in rendek and len(rendek) == 1 and not any(
                    (lz(w[0]), lz(v[0])) == par and w[2] for h in hit for w, v in zip(h[1], h[1][1:])):
                h = max(hit, key=lambda h: sum(w[2] for w in h[1]))
                return 'sef_rend', '%s: %s' % h[2:], (a, a + n, h[1])
            break
        ellen = []                                                       # (bal, jobb) maqqéffel a cikkben / a versben
        cikkparok = []
        for cikk, kulcs in cikkek:
            parok, _ = self.sef.index(cikk, kulcs)
            p = [(a, b, k, '%s: %s' % (rid, txt)) for a, b, k, rid, txt in parok]
            ellen += [(a, b) for a, b, k, _t in p if k]
            cikkparok.append(p)
            r = egyezes(p, [], x, y, geres, (True,))
            if r:
                return ('sef_kotve' if r[0] == 'k' else 'sef_szokoz'), r[1], None
        for a, n, hit, r in self.ablakok(cikkek, futam, i, 2):
            rendek = {h[0] for h in hit}
            if r in rendek:
                h = max((h for h in hit if h[0] == r), key=lambda h: h[1][i - a][2])
                if h[1][i - a][2]:
                    return 'sef_kotve', '%s: %s' % h[2:], None
                if (nv(h[1][i - a][0]), nv(h[1][i - a + 1][0])) == (x, y):   # csak laza egyezés (אף ~ אם) nem cáfol
                    return 'sef_szokoz', '%s: %s' % h[2:], None
                break
            if len(rendek) == 1:
                h = max(hit, key=lambda h: sum(w[2] for w in h[1]))
                return 'sef_rend', '%s: %s' % h[2:], (a, a + n, h[1])
            return 'kezi', ' ‖ '.join(sorted({'%s: %s' % h[2:] for h in hit})[:4]), None
        # közelítő egyezés a saját cikkben: csak kötés mellett tanú (más szó szóközzel nem cáfol)
        for p in cikkparok:
            r = egyezes(p, [], x, y, geres, (False,))
            if r and r[0] == 'k':
                return 'sef_kotve', 'közelítő ' + r[1], None
        helyek = self.versek(hivszoveg[0], hivszoveg[1], hivszoveg[2])
        p, harmas = [], []
        for h in helyek:
            w = self.th.vers[h]
            p += [(a[0], b[0], a[1], h) for a, b in zip(w, w[1:])]
            harmas += [(a[0], b[0] + c[0], a[1], h) for a, b, c in zip(w, w[1:], w[2:])]
        r = egyezes(p, harmas, x, y, geres)
        if r:
            return ('vers_kotve' if r[0] == 'k' else 'vers_szokoz'), r[1], None
        ellen += [(a, b) for a, b, k, _t in p if k]
        if (x, y) in self.th.kotott:
            mas = {nv(m[0]) for j, m in enumerate(futam) if j not in (i, i + 1)} - {y}
            szol = sorted(b for a, b in ellen if a == x and b in mas)
            if szol:
                return 'tanu_ellene', 'a bal tag a saját cikkben vagy a versben mással kötött: %s־%s' % (x, szol[0]), None
            return 'tahot_kotve', 'TAHOT %s־%s (%s)' % (x, y, next(
                h for h, w in self.th.vers.items() if any(a == (x, True) and b[0] == y for a, b in zip(w, w[1:])))), None
        return 'nincs_tanu', 'idézett versek: %s' % ('; '.join(helyek[:4]) or '–'), None


# ---------------------------------------------------------------- átírás
def uj_kotesek(t0, t):
    """A `t` maqqéfjei közül a `t0`-hoz képest újak: a KOT-találatok listája."""
    def kulcs(m):
        return lz(m[1]), lz(m[3])
    regiek = collections.defaultdict(list)
    for m in KOT.finditer(t0):
        regiek[kulcs(m)].append(t0[max(0, m.start() - 20):m.end() + 25])
    ujak = collections.defaultdict(list)
    for m in KOT.finditer(t):
        if vaz(m[1]) and vaz(m[3]):
            ujak[kulcs(m)].append(m)
    ki = []
    for k, ms in ujak.items():
        maradt = list(ms)
        for korny in regiek.get(k, []):
            if not maradt:
                break
            import difflib
            legj = max(maradt, key=lambda m: difflib.SequenceMatcher(
                None, korny, t[max(0, m.start() - 20):m.end(3) + 25], autojunk=False).ratio())
            maradt.remove(legj)
        ki += maradt
    return sorted(ki, key=lambda m: m.start())


def furtok(s):
    """Betűfürtök (kezdet, vég): alapbetű a jeleivel és a gereszével."""
    return [(m.start(), m.end()) for m in re.finditer('[א-ת\ufb1d-\ufb4f][\u0591-\u05bd\u05bf-\u05c7׳]*', s)]


def nyersre(t0, t, bal, jobb):
    """A `bal`־`jobb` (re.Match-ek a `t`-ben) kötés nyers alakja: (kezdet, vég, új részlet) vagy szóköz a maqqéf helyére.

    A nyers alak a 9bffe4f39-beli szövegben: egybeírva (rafe vagy álef a szavak közt) vagy rafés szó + szóköz."""
    x, y = lz(bal[0]), lz(jobb[0])
    q = t.index('־', bal.end())
    csupasz = lambda s: ''.join(c for c in nfd(s) if c not in '\u05bf\u05be ׳').translate(VEG)
    cel = csupasz(bal[0] + jobb[0])
    szavak = list(re.finditer('[%s׳]+' % SZ, t0))
    helyek = [(m.start(), m.end(), None) for m in szavak]
    helyek += [(a.start(), b.end(), a.end()) for a, b in zip(szavak, szavak[1:]) if t0[a.end():b.start()] == ' ']
    jeloltek = []
    for kezd, veg, koz in helyek:
        sz = t0[kezd:veg]
        f = furtok(sz)
        betuk = ''.join(lz(sz[a:b]) for a, b in f)
        for alef in ('', 'א') if koz is None else ('',):
            for m in re.finditer('(?=%s%s%s)' % (x, alef, y), betuk):
                i, j = m.start() + len(x) - 1, m.start() + len(x) + len(alef)
                resz = sz[f[i][0]:f[j][0]] + sz[f[j][0]:f[j][1]]
                if koz is not None and (kezd + f[i][0] >= koz or kezd + f[j][0] <= koz or '\u05bf' not in resz):
                    continue
                jel = '\u05bf' in resz or bool(alef)
                jeloltek.append(((jel, csupasz(sz) == cel, betuk == x + alef + y), resz, alef))
    fb, fj = furtok(t[bal.start():q]), furtok(jobb[0])
    if jeloltek:
        _, resz, alef = max(jeloltek, key=lambda j: j[0])
        a, b = bal.start() + fb[-1][0], jobb.start() + fj[0][1]
        fr = furtok(resz)
        r = list(resz)
        for poz, betu in ((fr[0][0], t[a]), (fr[-1][0], t[jobb.start() + fj[0][0]])):
            if r[poz].translate(LAZ) != betu.translate(LAZ):
                r[poz] = betu
        if alef or '\u05bf' in resz:
            return a, b, ''.join(r)
    return q, q + 1, ' '


def rendez(t, futam, a, n, sefw, szavak):
    """A futam a..n ablaka a Sefaria rendjében: (kezdet, vég, új részlet, betűcserék)."""
    sajat = collections.defaultdict(list)
    for m in futam[a:n]:
        sajat[lz(m[0])].append(m[0])
    ki, csere = [], []
    for i, (s, geres, maqqef, futamvegi) in enumerate(sefw):
        w = sajat[lz(s)].pop(0)
        if nv(w) != nv(s) and len(vaz(w)) == len(vaz(s)) and nv(s) in szavak and nv(w) not in szavak:
            uj, cel = list(w), iter(vaz(s))
            for p, c in enumerate(uj):
                if betu_e(c):
                    d = next(cel)
                    if c.translate(VEG) != d.translate(VEG):
                        csere.append((c, d))
                        uj[p] = d
            w = ''.join(uj)
        ki.append(w + ('׳' if geres else ''))
        if i < len(sefw) - 1:
            ki.append('־' if maqqef else ' ')
        elif maqqef and futamvegi:
            ki.append('־')
    kezd, veg = futam[a].start(), futam[n - 1].end()
    if t[kezd - 1:kezd] == '׳':
        kezd -= 1
    while t[veg:veg + 1] in ('׳', '־'):
        veg += 1
    return kezd, veg, ''.join(ki), csere


def javit(biro, st, t0, t, nyelv, hivatkozo=None, eloir=None):
    """A szöveg új kötéseinek ítélete és átírása. → (új szöveg, tételek, cserék (kezdet, vég, régi, új, osztály)).

    `eloir`: az angol szakasz ítéletei {(bal, jobb): [osztály, …]} – a magyar szöveg összevetéséhez."""
    ujak = uj_kotesek(t0, t)
    szerk, tetel = [], []
    if ujak:
        fut = futamok(t)
        hely = {m.start(): (f, i) for f in fut for i, m in enumerate(f)}
    for m in ujak:
        futam, i = hely[m.start(1)]
        if i + 1 >= len(futam):
            raise SystemExit('HIBA: %s: a kötés jobb tagja nincs a futamban: %r' % (st, t[m.start():m.end(3)]))
        kotes = t[m.start(1):m.end(3)]
        kulcs = (nv(futam[i][0]), nv(futam[i + 1][0]))
        hsz = hivatkozo or (t, futam[0].start(), futam[-1].end())
        if hivatkozo:                                            # a magyar futam helye az angol szövegben
            p = next((p.start() for p in KOT.finditer(hivatkozo) if (nv(p[1]), nv(p[3])) == kulcs), None)
            hsz = (hivatkozo, p, p + len(kotes)) if p is not None else (t, futam[0].start(), futam[-1].end())
        oszt, tanu, rend = biro.itel(st, t, futam, i, hsz)
        e = next((e for e in szerk if e[4] == 'sef_rend' and e[0] < m.end(3) and m.start(1) < e[1]), None)
        if e:                                                    # egy már átrendezett ablakban áll
            tetel.append((kulcs, 'sef_rend' if e[4] == 'sef_rend' else oszt, kotes, e[3], tanu, m.start()))
            continue
        uj = kotes
        if oszt == 'sef_rend':
            a, b, sefw = rend
            kezd, veg, r, csere = rendez(t, futam, a, b, sefw, biro.th.szavak)
            szerk = [e for e in szerk if not (e[0] < veg and kezd < e[1])]
            o = oszt
            if csere:
                tanu += ' | betű: ' + ', '.join('%s→%s' % c for c in csere)
            szerk.append((kezd, veg, t[kezd:veg], r, o, tanu, csere))
            kotes, uj = t[kezd:veg], r
        elif oszt in ('sef_szokoz', 'vers_szokoz'):
            q = t.index('־', futam[i].end())
            uj = kotes.replace('־', ' ')
            szerk.append((q, q + 1, '־', ' ', oszt, tanu, []))
        elif oszt in ('nincs_tanu', 'tanu_ellene'):
            a, b, r = nyersre(t0, t, futam[i], futam[i + 1])
            uj = t[m.start(1):a] + r + t[b:m.end(3)]
            szerk.append((a, b, t[a:b], r, oszt, tanu, []))
        tetel.append((kulcs, oszt, kotes, uj, tanu, m.start()))
    rend = sorted(szerk)
    if any(a[1] > b[0] for a, b in zip(rend, rend[1:])):
        raise SystemExit('HIBA: %s: átfedő átírások: %r' % (st, [x[2:5] for x in rend]))
    # az átrendezett ablakban álló minden kötés régi és új alakja maga az ablak
    for n, (kulcs, oszt, rg, uj, tanu, p) in enumerate(tetel):
        a = next((x for x in szerk if x[4] == 'sef_rend' and x[0] <= p < x[1]), None)
        if a:
            tetel[n] = (kulcs, 'sef_rend', a[2], a[3], tanu, p)
    for kezd, veg, _r, uj, *_ in sorted(szerk, reverse=True):
        t = t[:kezd] + uj + t[veg:]
    return t, tetel, sorted(szerk)


def fej_igazit(uj, bf):
    ki, valt = [], 0
    for x in (bf or '').split(';'):
        if not x:
            continue
        e, jel, u = x.split('|', 2)
        e = int(e)
        if not uj[e:].startswith(jel):
            hely = [m.start() for m in re.finditer(re.escape(jel), uj)]
            if not hely:
                raise SystemExit('HIBA: a belső fej nincs a szövegben: %r' % x)
            e = min(hely, key=lambda p: abs(p - e))
            valt += 1
        ki.append('%d|%s|%s' % (e, jel, u))
    return ';'.join(ki), valt


def ellenoriz(kulcs, t, u):
    """A nem héber szöveg változatlan; a héber betűk multihalmaza csak a maqqéf-álefben (א) és a betűcserében térhet el."""
    nh = lambda s: re.sub('[\u0591-\u05f4\ufb1d-\ufb4f ]', '', s)
    if nh(t) != nh(u):
        raise SystemExit('HIBA: %s: a nem héber szöveg változott' % (kulcs,))
    a, b = collections.Counter(nv(t)), collections.Counter(nv(u))
    return (a - b) + (b - a)


def main():
    ir = '--ir' in sys.argv
    if os.path.exists(NAPLO):
        raise SystemExit('HIBA: már lefutott (%s megvan)' % os.path.relpath(NAPLO, GYOKER))
    biro = Biro()
    en, hu = olvas(EN_UT), olvas(HU_UT)
    e, esor = tabla(en)
    h, hsor = tabla(hu)
    e0, esor0 = tabla(regi('adat/bdb_szakaszok.tsv'))
    h0, hsor0 = tabla(regi('adat/forditasok.tsv'))
    hkulcs = lambda ix, m: tuple(m[ix[c]] for c in ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo'))
    en0 = {(m[e0['strong']], m[e0['sorszam']]): m[e0['szoveg']] for _n, m in esor0}
    hu0 = {hkulcs(h0, m): m[h0['forditas_hu']] for _n, m in hsor0}

    naplo, igazolt, maradek = [], [], []
    stat = {'en': collections.Counter(), 'hu': collections.Counter()}
    betu_elt, enszoveg, eitelet, entetel, valtozott = collections.Counter(), {}, {}, {}, {}

    def kezi(t, st, k, nyelv):
        db = []
        for a, b, rg, uj, minta in KEZI:
            if a != st or k not in (b, None):                    # k=None: a nem szakaszonkénti (teljes) magyar sor
                continue
            tanuk = [(rid, s) for cikk, _ in biro.sef.cikkek(st) for rid, s in cikk.items()]
            csupasz = lambda s: ''.join(c for c in nfd(s) if not ('\u0591' <= c <= '\u05bd' or '\u05bf' <= c <= '\u05c7'))
            talalt = next(((rid, csupasz(s)) for rid, s in tanuk if minta in csupasz(s)), None)
            rg, uj = nfd(rg), nfd(uj)
            jo = [x for x in (rg,) if x in t]
            if k is None and not jo:
                continue
            if talalt is None or not jo:
                print('KÉZI kimaradt:', nyelv, st, k, 'Sefaria nem igazolja' if talalt is None else 'a régi alak nincs a szövegben')
                continue
            p = talalt[1].index(minta)
            t = t.replace(rg, uj)
            db.append((rg, uj, '%s: %s' % (talalt[0], ' '.join(talalt[1][max(0, p - 25):p + len(minta) + 25].split()))))
        return t, db

    def jegyez(st, k, nyelv, oszt, rg, uj, tanu):
        sor = (st, k, nyelv, oszt, rg, uj, ' '.join(tanu.split()))
        stat[nyelv][oszt] += 1
        if oszt == 'kezi' and rg == uj:
            maradek.append((nyelv, st, k, rg, rg, 'több Sefaria-rend, kézi döntés: ' + sor[6]))
        elif rg == uj:
            igazolt.append(sor)
        else:
            naplo.append(sor)
            if oszt in ('nincs_tanu', 'tanu_ellene'):
                maradek.append((nyelv, st, k, uj, rg, oszt + ': ' + sor[6]))

    for n, m in esor:
        st, k, t_elso = m[e['strong']], m[e['sorszam']], m[e['szoveg']]
        t, kz = kezi(t_elso, st, k, 'en')
        for rg, uj, tanu in kz:
            jegyez(st, k, 'en', 'kezi', rg, uj, tanu)
        t0 = en0[(st, k)]
        u, tetel, szerk = javit(biro, st, t0, t, 'en')
        for kulcs, oszt, rg, uj, tanu, _p in tetel:
            jegyez(st, k, 'en', oszt, rg, uj, tanu)
        betucs = [c for x in szerk for c in x[6]]
        for c, d in betucs:
            oszt = 'res_dalet' if {c, d} <= set('רד') else 'pe_mem' if {c, d} <= set('פמםף') else 'betu'
            jegyez(st, k, 'en', 'betu', c, d, 'Sefaria-alak a TAHOT-ban (%s)' % oszt)
        entetel[(st, k)] = tetel
        jel = m[e['jel']]
        sha = lambda s: hashlib.sha1(' '.join(x for x in (jel, s) if x).encode('utf-8')).hexdigest()
        enszoveg[(st, k)] = (t_elso, u, sha(t_elso), sha(u))
        if u == t_elso:
            continue
        elt = ellenoriz((st, k), t_elso, u)
        if elt:
            betu_elt[(st, k, ''.join(sorted(elt.elements())))] += 1
        cimke = set() if m[e['eredet']] == 'nyers' else set(m[e['eredet']].split(':', 1)[1].split(','))
        if not uj_kotesek(t0, u):
            cimke.discard('maqqef')
        else:
            cimke.add('maqqef')
        if any(x[4] == 'sef_rend' for x in szerk) or any((st, k) == z[:2] for z in KEZI if z[0] in ('H6910', 'H8432')):
            cimke.add('heber_sorrend')
        cimke.update('res_dalet' if {c, d} <= set('רד') else 'pe_mem' for c, d in betucs)
        m[e['szoveg']] = u
        m[e['eredet']] = 'javitott:' + ','.join(sorted(cimke)) if cimke else 'nyers'
        m[e['belso_fejek']], v = fej_igazit(u, m[e['belso_fejek']])
        stat['en']['belso_fej_igazitva'] += v
        stat['en']['sor'] += 1
        en[n] = '\t'.join(m)
        valtozott[(st, k)] = (t_elso, u, szerk)

    elteres = []
    for n, m in hsor:
        if m[h['szotar']] != 'BDB':
            continue
        st, jsz, t_elso = m[h['strong']], m[h['jelentes_szam']], m[h['forditas_hu']]
        k = jsz[2:] if re.fullmatch(r'sz\d+', jsz) else None
        hely = k or jsz
        t, kz = kezi(t_elso, st, k, 'hu')
        for rg, uj, tanu in kz:
            jegyez(st, hely, 'hu', 'kezi', rg, uj, tanu)
        t0 = hu0.get(hkulcs(h, m))
        if t0 is None:
            continue
        entxt = enszoveg.get((st, k))
        u, tetel, szerk = javit(biro, st, t0, t, 'hu', hivatkozo=None if entxt is None else
                                kezi(entxt[0], st, k, 'en-hivatkozó')[0])
        for kulcs, oszt, rg, uj, tanu, _p in tetel:
            jegyez(st, hely, 'hu', oszt, rg, uj, tanu)
        if k and entxt is not None:
            enk = collections.defaultdict(set)
            for kulcs, oszt, rg, uj, _t, _p in entetel[(st, k)]:
                enk[kulcs].add((oszt, ' '.join(uj.split())))
            for kulcs, oszt, rg, uj, _t, _p in tetel:
                if kulcs in enk and oszt not in {o for o, _ in enk[kulcs]}:
                    elteres.append((st, k, '־'.join(kulcs), 'en=' + ','.join(sorted(o for o, _ in enk[kulcs])), 'hu=' + oszt, rg, uj))
        for c, d in [c for x in szerk for c in x[6]]:
            jegyez(st, hely, 'hu', 'betu', c, d, 'Sefaria-alak a TAHOT-ban')
        friss = entxt is not None and m[h['forras_hash']] == entxt[2]
        if friss:
            m[h['forras_hash']] = entxt[3]
        if u != t_elso:
            elt = ellenoriz((st, hely), t_elso, u)
            if elt:
                betu_elt[(st, hely, ''.join(sorted(elt.elements())))] += 1
            m[h['forditas_hu']] = u
            stat['hu']['sor'] += 1
        stat['hu']['hash'] += friss and entxt[2] != entxt[3]
        hu[n] = '\t'.join(m)

    # --- a jelölt-tábla
    jel = olvas(JEL_UT)
    j, jsor = tabla(jel)
    torol, jstat, jlista = set(), collections.Counter(), []
    for n, m in jsor:
        kulcs = (m[j['strong']], m[j['sorszam']])
        if kulcs not in valtozott:
            continue
        t_elso, u, szerk = valtozott[kulcs]
        fa = m[j['forras_alak']]
        if not fa or fa not in t_elso or fa in u:
            continue
        kz = [(nfd(z[2]), nfd(z[3])) for z in KEZI if z[:2] == kulcs]
        uj = fa
        cserek = kz + [(x[2], x[3], x[0], x[1], x[4]) for x in szerk]
        for rg, ujr in kz:
            uj = uj.replace(rg, ujr)
        rendezett = False
        if kz and uj == fa:
            rendezett = any(fa in rg or rg in fa for rg, _ in kz)
        elif not kz:
            p = t_elso.find(fa)
            a, b = p, p + len(fa)
            belul = [x for x in szerk if x[0] < b and a < x[1]]
            if m[j['hiba']] == 'heber_sorrend' and any(x[4] == 'sef_rend' for x in belul):
                rendezett = True
            else:
                a2 = min([a] + [x[0] for x in belul])
                b2 = max([b] + [x[1] for x in belul])
                uj = t_elso[a2:b2]
                for x in sorted(belul, reverse=True):
                    uj = uj[:x[0] - a2] + x[3] + uj[x[1] - a2:]
                ja = m[j['javitott_alak']]
                for x in belul:
                    if ja and x[2] in ('־',):
                        continue
                    if ja:
                        ja = ja.replace(x[2], x[3])
                if ja and any(x[2] == '־' for x in belul):
                    for x in belul:
                        if x[2] == '־':
                            kt = t_elso[max(0, x[0] - 4):x[1] + 4]
                            ja = ja.replace(kt, kt.replace('־', ' '))
                m[j['javitott_alak']] = ja
        if rendezett or uj not in u:
            torol.add(n)
            jstat['törölt_' + ('rendezett' if rendezett else 'nem_követhető')] += 1
            jlista.append((kulcs[0], kulcs[1], m[j['hiba']], fa))
        else:
            m[j['forras_alak']] = uj
            jel[n] = '\t'.join(m)
            jstat['követve'] += 1
    for n, m in jsor:
        kulcs = (m[j['strong']], m[j['sorszam']])
        if n not in torol and kulcs in valtozott:
            t_elso, u, _ = valtozott[kulcs]
            if m[j['forras_alak']] in t_elso:
                assert jel[n].split('\t')[j['forras_alak']] in u, (kulcs, m[j['forras_alak']])
    jel = [s for n, s in enumerate(jel) if n not in torol]

    for nyelv in stat:
        print(nyelv, dict(sorted(stat[nyelv].items())))
    print('jelölt-sorok:', dict(jstat))
    for x in jlista:
        print('  törölt jelölt:', x)
    print('betű-multihalmaz eltérés (א = maqqéf-álef / betűcsere):', dict(betu_elt))
    print('EN–HU ítélet-eltérés:', len(elteres))
    for x in elteres:
        print('  ', x)
    if '--proba' in sys.argv:
        kimenet = sys.argv[sys.argv.index('--proba') + 1]
        with open(kimenet, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join('\t'.join(x) for x in naplo + igazolt))
    if not ir:
        return
    if elteres:
        raise SystemExit('HIBA: EN–HU eltérés, nem írok')

    def kiir(p, sorok):
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(sorok))
    kiir(EN_UT, en)
    kiir(HU_UT, hu)
    kiir(JEL_UT, jel)
    fej = 'strong\tszakasz\tnyelv\tosztaly\tregi\tuj\ttanu'
    kiir(NAPLO, ['# IMPORT-NAPLÓ 3 (F241-BDB1, 2026-12-22; archivum/bdb_egyreteg/beolvaszt_maqqef_javit.py): a megváltoztatott kötések. '
                 'Fogyasztó nem olvassa.', fej] + ['\t'.join(x) for x in naplo] + [''])
    kiir(IGAZOLT, ['# A 9bffe4f39 óta keletkezett, tanúval megtartott maqqéf-kötések (F241-BDB1, 2026-12-22). Fogyasztó nem olvassa.',
                   fej] + ['\t'.join(x) for x in igazolt] + [''])
    kiir(MARADEK, ['# NYITOTT maradék (F241-BDB1, 2026-12-22): tanú nélkül nyers alakra visszaállított vagy kézi döntésre váró kötések.',
                   'nyelv\tstrong\thely\tvisszaallitott_alak\telvetett_kotes\tok'] + ['\t'.join(x) for x in maradek] + [''])
    print('kiírva: napló %d, igazolt %d, maradék %d' % (len(naplo), len(igazolt), len(maradek)))


if __name__ == '__main__':
    main()
