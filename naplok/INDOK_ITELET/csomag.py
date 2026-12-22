#!/usr/bin/env python3
"""F241 KI22.18 (K-INDOK): a jeloltek.tsv `elutasítva` sorai indokának ítéletéhez csomag, gépi előszűrő, összefűzés.

Hívás a repó gyökeréből:
  csomag.py csomag <kimeneti mappa> [--minta]   csomag_NN.md (a modellnek) + gepi.tsv (géppel eldőlt sorok)
  csomag.py osszefuz <mappa: gepi.tsv + itelet_*.tsv>   -> itelet.tsv és hibak.md (naplok/INDOK_ITELET/)
  csomag.py ellenoriz                                    minden elutasított sornak van-e ítélete, friss hash-sel

Az ítélet csak az indok versre vonatkozó tényállításairól szól, a motívum határáról nem.
"""
import collections
import glob
import hashlib
import os
import random
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(ITT))
MAX_KAR = 30000
TS = '2026-12-22'
MODELL = 'claude-sonnet-5-6'
ITELET_FEJLEC = ['kulcs', 'ok_id', 'forras_fajl', 'forras_alak', 'itelet', 'javaslat', 'tanu_fajl', 'tanu_hely',
                 'tanu_szoveg', 'megnezett_tanuk', 'kez', 'modell', 'proveniencia']
GEPI_FEJLEC = ['sor', 'hash', 'itelet', 'tanu_vers', 'tanu_strong', 'tanu_szoveg', 'hamis_tagmondat', 'javaslat',
               'megjegyzes']
MODELL_FEJLEC = GEPI_FEJLEC
ERTEK = {'igaz': 'nem_hiba', 'hamis': 'hiba', 'nem_eldontheto': 'nyitott'}

# a lánc egy-egy szóval álló tagjai; a tövis/bogáncs csak párban, a málé és a sámá csak fordulatban
LANC = {'H0779', 'H0127', 'H6093', 'H2403', 'H2555', 'H7843', 'G1944', 'G2671', 'G2672', 'G5351', 'G5356', 'G1311'}
CSALADOK = ({'G1944', 'G2671', 'G2672'}, {'G5351', 'G5356', 'G1311', 'G1312', 'G2704', 'G5349', 'G0862'})
# köznapi vagy kétértelmű szó: a gép nem dönt rá, a modell ítél
KOZNAPI = {'H0559', 'H1696', 'H1961', 'H1933', 'H3605', 'H6213', 'H2009', 'H0854', 'H0935', 'H0834', 'H3651',
           'H5750', 'H3254', 'H5414', 'H3947', 'H3212', 'H1980', 'H7200', 'H5927', 'H3318', 'H7725', 'H0259',
           'H6440', 'H3027', 'H8432', 'H0376', 'H1121', 'H3117', 'H8085', 'H4390', 'H3808', 'H0369',
           'G3004', 'G2036', 'G2046', 'G1510', 'G3956', 'G3650', 'G4160', 'G2192', 'G2064', 'G1096', 'G1325',
           'G2983', 'G3756', 'G3361', 'G1520', 'G3708', 'G1492', 'G2400', 'H0398', 'H0776'}
NYELVTANI = {'H0853', 'H0834', 'H0413', 'H5921', 'H3588', 'H4480', 'H5973', 'H5704', 'H0518', 'H2088', 'H1931',
             'H0428', 'H4100', 'H4310', 'H0589', 'H0595', 'H0859', 'G3588', 'G2532', 'G1161', 'G1063', 'G3754',
             'G1722', 'G1519', 'G1537', 'G4314', 'G1909', 'G0575', 'G5259', 'G1223', 'G2596', 'G3326', 'G0846',
             'G1473', 'G4771', 'G3739', 'G3778', 'G5101', 'G5100', 'G1437', 'G1487', 'G3303', 'G0235', 'G2443'}
MAGYAR = {'H0779': 'az átok igéje', 'H0127': 'adámá', 'H6093': 'iccávón', 'H2403': 'chattát', 'H2555': 'chámász',
          'H7843': 'sáchat'}
TOHU, BOHU = 'H8414', 'H0922'


def tsv(rel, gyoker=REPO):
    with open(os.path.join(gyoker, rel), encoding='utf-8-sig') as f:
        return [x.rstrip('\r\n').split('\t') for x in f if x.strip() and not x.startswith('#')]


def jelolt_sorok(gyoker=REPO):
    """Az elutasított sorok; _sor = a fájlbeli sorszám, _hash = sha256(nyers sor)[:12]."""
    with open(os.path.join(gyoker, 'adat/jeloltek.tsv'), encoding='utf-8') as f:
        raw = [(i, x.rstrip('\r\n')) for i, x in enumerate(f, 1) if x.strip() and not x.startswith('#')]
    fej = raw[0][1].split('\t')
    mind = []
    for i, x in raw[1:]:
        d = dict(zip(fej, x.split('\t')))
        d['_sor'], d['_hash'] = i, hashlib.sha256(x.encode()).hexdigest()[:12]
        mind.append(d)
    return [d for d in mind if d['dontes'] == 'elutasítva'], mind


def csupasz(s):
    """Ékezet, pontozás, kantilláció nélkül, kisbetűvel."""
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^\w]', '', s.lower().replace('ς', 'σ'))


def pontozas_nelkul(s):
    """A héber alak magán- és mássalhangzó-jelek nélkül (a görög változatlan)."""
    return re.sub('[\u0591-\u05bd\u05bf-\u05c7/]', '', s)


class Adat:
    """A lekérdezett adatok; a tesztek kézzel töltik."""

    def __init__(self):
        self.V = collections.defaultdict(list)     # vers -> [(strong_cella, alak, szótő, glossza, angol, kiadás)]
        self.K = {}
        self.szofaj = {}
        self.lxx = collections.defaultdict(list)   # vers -> [(strong, alak, szótő, morf)]
        self.tsk = {}                              # (a, b) -> szavazat
        self.blokkok = {}
        self.konyvek = []
        self.elof = collections.defaultdict(set)   # id -> igehelyek
        self.jel_allapot = collections.defaultdict(set)
        self.kulon = collections.defaultdict(set)  # id -> saját sorban álló (nem összesítő) igehelyek
        self.bdb = collections.defaultdict(list)
        self.thayer = collections.defaultdict(list)
        self.bdb_szocikk = {}
        self.thayer_szocikk = {}

    @classmethod
    def betolt(cls):
        a = cls()
        for f in ('konkordancia/TAHOT_kivonat.tsv', 'konkordancia/TAGNT_kivonat.tsv'):
            for x in tsv(f)[1:]:
                a.V[x[0]].append((x[1], x[2], x[4], x[5], x[6], x[7] if len(x) > 7 else ''))
        a.K = {x[0]: x[1] for x in tsv('konkordancia/Karoli_1908.tsv')[1:]}
        a.szofaj = {x[0]: x[3] for x in tsv('konkordancia/Strong_szotar.tsv')[1:]}
        kihagy = {'joshua.tsv', 'judges-vaticanus-b.tsv', 'daniel.tsv', 'karoli_fejezet_dontes.tsv',
                  'karoli_vers_felulbiralas.tsv'}
        for ut in sorted(glob.glob(os.path.join(REPO, 'konkordancia/LXX_OS/*.tsv'))):
            if os.path.basename(ut) in kihagy:
                continue
            for x in tsv(os.path.relpath(ut, REPO)):
                if len(x) > 9 and x[2]:
                    m = re.match(r'(\d+)', x[9])
                    a.lxx[x[2]].append(('G%04d' % int(m[1]) if m else '', x[5], x[7], x[8]))
        for x in tsv('konkordancia/TSK_kereszthivatkozasok.tsv')[1:]:
            a.tsk[(x[0], x[1])] = int(x[3])
        a.konyvek = sorted({x[1] for x in tsv('konkordancia/Konyv_normalizalo_tabla.tsv')[1:] if x[1]},
                           key=len, reverse=True)
        for x in tsv('adat/elofordulasok.tsv')[1:]:
            a.elof[x[0]].add(x[1])
        _, mind = jelolt_sorok()
        for d in mind:
            a.jel_allapot[(d['id'], d['igehely'])].add(d['dontes'])
            if not d['indoklas'].startswith('Összesítő'):
                a.kulon[d['id']].add(d['igehely'])
        for x in tsv('adat/bdb_vers_jelentes.tsv')[1:]:
            a.bdb[x[7]].append((x[0], x[1], x[4], x[3]))    # karoli_vers -> strong, bdb_id, nyers hivatkozás, poz
        for x in tsv('adat/thayer_vers_jelentes.tsv')[1:]:
            a.thayer[x[6]].append((x[0], x[2]))
        # a Siralmak a lekérdezett táblákban „Sir”, a jelöltnaplóban „JSir”
        for tabla in (a.V, a.K, a.lxx, a.bdb, a.thayer):
            for k in [k for k in tabla if k.startswith('Sir ')]:
                tabla['J' + k] = tabla[k]
        for (x, y), szav in list(a.tsk.items()):
            if x.startswith('Sir ') or y.startswith('Sir '):
                a.tsk[tuple('J' + z if z.startswith('Sir ') else z for z in (x, y))] = szav
        a.bdb_szocikk = {x[0]: x[2] for x in tsv('konkordancia/BDB_teljes_unabridged.tsv')[1:]}
        a.thayer_szocikk = {x[0]: x[2] for x in tsv('konkordancia/Thayer_teljes.tsv')[1:]}
        return a

    # --- alapműveletek ---------------------------------------------------------------------------------------------
    def strongok(self, vers):
        return {s for t in self.V.get(vers, []) for s in t[0].split('+')}

    def lxx_strongok(self, vers):
        return {t[0] for t in self.lxx.get(vers, []) if t[0]}

    def osztaly(self, st):
        """lanc | nyelvtani | koznapi | tartalmi"""
        if st in LANC:
            return 'lanc'
        if st.startswith('H9') or st in NYELVTANI:
            return 'nyelvtani'
        if st in KOZNAPI:
            return 'koznapi'
        elso = self.szofaj.get(st, '').split('/')[0].strip().split(',')[0]
        if re.search('elöljáró|kötőszó|névmás|névelő', elso):
            return 'nyelvtani'
        if re.match('(főnév|ige|melléknév|tulajdonnév)', elso):
            return 'tartalmi'
        return 'koznapi'

    def horgony(self, versek):
        """(vers, strong_cella, alak): egy tartalmi szó az első olyan versből, amelynek van adata."""
        for v in versek:
            jok = [t for t in self.V.get(v, []) if re.fullmatch(r'[GH]\d{4}[A-Z]?', t[0]) and len(t[1].strip()) >= 2]
            for t in jok:
                if self.osztaly(t[0]) in ('lanc', 'tartalmi'):
                    return v, t[0], t[1]
            if jok:
                return v, jok[0][0], jok[0][1]
        return '', '', ''

    def tanu(self, vers, strong):
        for t in self.V.get(vers, []):
            if t[0] == strong and len(t[1].strip()) >= 2:
                return vers, t[0], t[1]
        return self.horgony([vers])

    def tsk_szavazat(self, a_, b_):
        return max([n for (x, y), n in self.tsk.items() if (x in a_ and y.split('-')[0] in b_)
                    or (x in b_ and y.split('-')[0] in a_)], default=0)

    def blokk(self, d):
        """(verslista, N, megjegyzés) az összesítő sorhoz."""
        n = int(re.match(r'Összesítő sor (\d+)', d['indoklas'])[1])
        fk = d['forras_kereses']
        p = re.search(r'a lista: ([^\s,;|]+)', fk)[1]
        if p not in self.blokkok:
            t = tsv(p)
            self.blokkok[p] = [dict(zip(t[0], x)) for x in t[1:]]
        m = re.search(r'\(((?:halo|blokk|osztaly)=[^)]*)\)', fk)
        felt = [x.split('=', 1) for x in m[1].split(', ')]
        sorok = self.blokkok[p]
        versek = list(dict.fromkeys(r['igehely'] for r in sorok if all(r.get(k) == v for k, v in felt)))
        megj = ''
        if len(versek) != n:
            sajat = [v for v in versek if v != d['igehely'] and v in self.kulon[d['id']]]
            if len(versek) - len(sajat) == n:
                megj = 'a lista %d verséből külön sorban áll: %s' % (len(versek), ', '.join(sajat))
                versek = [v for v in versek if v not in sajat]
            else:
                megj = 'ELTÉRÉS: a lista %d verset ad, az indok %d-t (külön sorban: %s)' % (
                    len(versek), n, ', '.join(sajat) or '—')
        return versek, n, megj


def fajl_kulcs(vers):
    return re.sub('^JSir ', 'Sir ', vers)


def versek_of(ref):
    ref = ref.strip()
    m = re.fullmatch(r'(.+ \d+):(\d+)[-–](\d+)', ref)
    return ['%s:%d' % (m[1], v) for v in range(int(m[2]), int(m[3]) + 1)] if m else ([ref] if ref else [])


def megnevezett_helyek(szoveg, alap_konyv, adat):
    """Az indokban megnevezett versek; könyv nélküli „25:25” az előző (vagy a sor) könyvéhez."""
    rx = re.compile(r'(?:(?<![\w])(%s)\.?\s+)?(?<![\d:])(\d{1,3}):(\d{1,3})(?:\s*[-–]\s*(\d{1,3})(?![\d:]))?'
                    % '|'.join(map(re.escape, adat.konyvek or ['1Móz'])))
    konyv, ki = alap_konyv, []
    for m in rx.finditer(szoveg):
        konyv = m[1] or konyv
        a_, b_ = int(m[3]), int(m[4] or m[3])
        for v in range(a_, min(b_, a_ + 7) + 1):
            h = '%s %s:%d' % (konyv, m[2], v)
            if h in adat.K or h in adat.V:
                ki.append(h)
    return list(dict.fromkeys(ki))


# === Gépi előszűrő =================================================================================================
def eloszur(d, adat):
    """(reszek, tanu): reszek = [(tagmondat, True|False|None, megjegyzés)]; None = a modell dönt.
    tanu = (vers, strong, alak). Csak egyértelmű jelenlét/hiány dől el géppel."""
    szoveg = d['indoklas']
    if szoveg.startswith('Összesítő'):
        return _osszesito(d, adat)
    v1, v2 = versek_of(d['igehely']), versek_of(d.get('cel_igehely', ''))
    s1 = set().union(*[adat.strongok(v) for v in v1]) if v1 else set()
    teljes = all(adat.strongok(v) for v in v1 + v2)
    tanu = adat.horgony(v1)
    R = []

    def r(tagmondat, ertek, megj=''):
        R.append((tagmondat, ertek, megj))

    def hol(st, versek=None):
        for v in versek or v1:
            if st in adat.strongok(v):
                return adat.tanu(v, st)
        return tanu

    if not teljes:
        r('a vers(ek) szavai', None, 'nincs TAHOT/TAGNT adat')
        return R, tanu
    hiv = bool(re.search('TSK|Károli|kereszt', d['forras_kereses'] + d.get('jelolt_tipus', ''), re.I))

    if szoveg.startswith('Nincs meg a formula a versben') and not v2:
        besem = any({'H7121', 'H8034'} <= adat.strongok(v) for v in v1)
        gor = 'G1941' in s1
        if not besem and not gor:
            r('nincs קָרָא + שֵׁם és nincs ἐπικαλέω a versben', True)
        else:
            r('nincs meg a formula', None, 'a szavak állnak a versben, a szerkezet kérdés')
        r('a hely kereszthivatkozás nyomán került a jelöltek közé', True if hiv else None)
    elif szoveg.startswith('negatív kritérium: nincs H8414+H0922 pár') and not v2:
        if 'kereszthivatkozás-célpont, a versben sem tohu, sem bohu' in szoveg:
            if not s1 & {TOHU, BOHU}:
                r('a versben sem tohu, sem bohu', True)
            else:
                st = TOHU if TOHU in s1 else BOHU
                r('a versben sem tohu, sem bohu', False, '%s áll a versben' % st)
                tanu = hol(st)
            r('kereszthivatkozás-célpont', True if hiv else None)
        elif 'önálló tohu' not in szoveg.lower():
            # szabad szöveges folytatás: a gép csak a párt látja, a leírás a modellé
            if {TOHU, BOHU} <= s1:
                r('nincs tohu+bohu pár', False, 'mindkét szó a versben')
                tanu = hol(TOHU)
            else:
                r('nincs tohu+bohu pár', True)
                r('a vers tartalmáról és a kapcsolatról mondott rész', None)
        else:
            if BOHU in s1:
                r('nincs tohu+bohu pár', False, 'mindkét szó a versben' if TOHU in s1 else None)
                tanu = hol(BOHU)
            elif TOHU in s1:
                r('nincs tohu+bohu pár, a tohu önállóan áll', True)
                tanu = hol(TOHU)
                r('a tohu jelentése („puszta vidék” / „semmiség”)', None)
            else:
                r('önálló tohu a versben', False, 'H8414 nem áll a versben')
    elif szoveg.startswith('A két versben nincs közös lánc-szó') and v2:
        return _kapcsolat(d, adat, v1, v2)
    elif szoveg.startswith('Küszöb alatt: egy közös lánc-szó') and v2:
        s2 = set().union(*[adat.strongok(v) for v in v2])
        nevek = {'sáchat': 'H7843', 'chámász': 'H2555', 'árar': 'H0779', 'adámá': 'H0127', 'iccávón': 'H6093',
                 'chattát': 'H2403'}
        nevezett = [s for n, s in nevek.items() if '(%s)' % n in szoveg]
        kozos = s1 & s2 & (LANC | {'H6975', 'H1863'})
        if len(nevezett) != 1:
            r('egy közös lánc-szó (görög szócsalád)', None)
        elif kozos == set(nevezett):
            r('egy közös lánc-szó: %s' % nevezett[0], True)
            tanu = hol(nevezett[0])
        elif nevezett[0] not in s1 & s2:
            r('közös lánc-szó: %s' % nevezett[0], False, 'nem áll mindkét helyen')
        else:
            r('egy közös lánc-szó', False, 'több is közös: %s' % ', '.join(sorted(kozos)))
            tanu = hol(sorted(kozos - set(nevezett))[0])
        m = re.search(r'TSK (\d+) szavazata', szoveg)
        egyeb = re.search('Károli|próza|gerinc', d['forras_kereses'])
        n = adat.tsk_szavazat(set(v1), set(v2))
        r('csak a TSK %s szavazata köti össze' % (m[1] if m else '?'),
          True if m and int(m[1]) == n and not egyeb else None, 'TSK_kereszthivatkozasok: %d' % n)
    elif szoveg.startswith('Szótári összevető hely') and not v2:
        if s1 & {'H7585', 'G0086'}:
            st = sorted(s1 & {'H7585', 'G0086'})[0]
            r('a seól/hádész szava nem áll a versben', False, '%s áll a versben' % st)
            tanu = hol(st)
        else:
            r('a seól/hádész szava nem áll a versben', True)
            idezi = any(x[0][:5] == 'H7585' for v in v1 for x in adat.bdb.get(v, [])) or any(
                x[0][:5] == 'G0086' for v in v1 for x in adat.thayer.get(v, []))
            r('a szótár a seól/hádész szócikkében idézi a verset', True if idezi else None)
            r('„A versben: …” — a vers tartalmáról mondott rész', None)
    else:
        if szoveg.startswith('Az אָרַר (árar) itt'):
            if 'H0779' in s1:
                r('az árar áll a versben', True)
                tanu = hol('H0779')
                r('a használat fajtája, a következmény-terjedés szerkezete', None)
            else:
                r('az árar itt átok-kimondás', False, 'H0779 nem áll a versben')
        elif 'nem az אָרַר (árar) igét használják' in szoveg:
            if 'H0779' in s1:
                r('a hely nem az árar igét használja', False, 'H0779 áll a versben')
                tanu = hol('H0779')
            else:
                r('a versben nem áll az árar', True)
                otmoz = {v for v, t in adat.V.items() if v.startswith('5Móz ') and any(x[0] == 'H0779' for x in t)}
                vart = {'5Móz 27:%d' % i for i in range(15, 27)} | {'5Móz 28:%d' % i for i in range(16, 20)}
                r('az 5Móz-ben csak 27:15-26 és 28:16-19 tartalmazza', otmoz == vart)
                r('szövetségi átok-szakasz', None)
        elif 'szenvedő (passzív) alakban áll, és egy ember' in szoveg:
            if 'G1941' in s1:
                r('az ἐπικαλέω áll a versben', True)
                tanu = hol('G1941')
                r('szenvedő alak, mellék- vagy ragadványnév', None)
            else:
                r('az ἐπικαλέω itt áll', False, 'G1941 nem áll a versben')
        elif 'kivételesen tartalmazza a rokon H6089' in szoveg:
            z = adat.strongok('Zsolt 127:2')
            r('a Zsolt 127:2-ben H6089 áll, H6093 nem', 'H6089' in z and 'H6093' not in z)
            h = [v for v, t in adat.V.items() if any(x[0] == 'H6093' for x in t)]
            r('a három iccávón-hely a Genezisre korlátozódik', len(h) == 3 and all(x.startswith('1Móz') for x in h))
            r('a sor verse: fáradság/hiábavalóság toposza', None)
        else:
            r('az indok egésze', None)
    return R, tanu


def _kapcsolat(d, adat, v1, v2):
    mondat = 'nincs közös lánc-szó, szópár, görög szócsalád vagy szó szerinti visszatérés'
    s1 = set().union(*[adat.strongok(v) for v in v1])
    s2 = set().union(*[adat.strongok(v) for v in v2])
    tanu = adat.horgony(v1)
    kozos = {s for s in s1 & s2 if adat.osztaly(s) != 'nyelvtani'}
    eros = sorted(s for s in kozos if adat.osztaly(s) in ('lanc', 'tartalmi'))
    if eros:
        for v in v1:
            if eros[0] in adat.strongok(v):
                tanu = adat.tanu(v, eros[0])
                break
        fajta = 'közös lánc-szó' if set(eros) & LANC else 'szó szerinti visszatérés'
        return [(mondat, False, '%s: %s' % (fajta, ', '.join(eros)))], tanu
    ot = [all(any(t[0].startswith('H') for t in adat.V.get(v, [])) for v in x) for x in (v1, v2)]
    nt = [all(any(t[0].startswith('G') for t in adat.V.get(v, [])) for v in x) for x in (v1, v2)]
    if kozos:
        return [(mondat, None, 'csak köznapi szó közös: %s' % ', '.join(sorted(kozos)))], tanu
    if not (all(ot) or all(nt)):
        lx = [set().union(*[adat.lxx_strongok(v) if o else adat.strongok(v) for v in x]) for x, o in ((v1, ot[0]), (v2, ot[1]))]
        if not all(lx) or any(adat.osztaly(s) != 'nyelvtani' for s in lx[0] & lx[1]) or any(
                lx[0] & c and lx[1] & c for c in CSALADOK):
            return [(mondat, None, 'ószövetségi–újszövetségi pár: a LXX-szavak alapján ítélendő')], tanu
    elif any(s1 & c and s2 & c for c in CSALADOK):
        return [(mondat, False, 'közös görög szócsalád')], tanu
    return [(mondat, True, 'nincs közös tartalmi Strong'), ('a kapcsolat csak tematikus rokonságon állna', True, '')], tanu


def _osszesito(d, adat):
    szoveg = d['indoklas']
    versek, n, megj = adat.blokk(d)
    S = {v: adat.strongok(v) for v in versek}
    hianyos = [v for v in versek if not S[v]]
    tanu = adat.horgony([d['igehely']] + versek)
    R = []
    pont = not (megj.startswith('ELTÉRÉS') or hianyos)

    def mind(tagmondat, kell=(), egyik=(), tilos=(), ketes=(), kiveve=()):
        """Minden versben: `kell` mind, `egyik` legalább egy, `tilos` egy sem."""
        rossz_t = [v for v in versek if S[v] & set(tilos) and v not in kiveve]
        rossz_k = [v for v in versek if S[v] and (not set(kell) <= S[v] or (egyik and not S[v] & set(egyik)))]
        if rossz_t:
            st = sorted(S[rossz_t[0]] & set(tilos))[0]
            R.append((tagmondat, False, '%d versben áll kizárt szó, pl. %s %s' % (len(rossz_t), rossz_t[0], st)))
            return adat.tanu(rossz_t[0], st)
        bizonytalan = [v for v in versek if S[v] & set(ketes)]
        ok = not rossz_t and not rossz_k and not bizonytalan and pont
        if bizonytalan:
            R.append((tagmondat, None, 'kétes rokon szó (%s) pl. %s' % (
                ', '.join(sorted(set().union(*[S[v] for v in bizonytalan]) & set(ketes))), ', '.join(bizonytalan[:5]))))
            return tanu
        R.append((tagmondat, True if ok else None, '%d versből %d teljesíti' % (
            len(versek), len(versek) - len(set(rossz_t + rossz_k + hianyos)))))
        return tanu

    nesh = {'H5315', 'H7307', 'H7308', 'G4151', 'G5590', 'G4152', 'G5591'}
    lanc_tilos = LANC
    par = lambda: [v for v in versek if {'H6975', 'H1863'} <= S[v] or {'G0173', 'G5146'} <= S[v]]
    if 'a héber nefes és chajjá' in szoveg:
        tanu = mind('nefes és chajjá egy versben, görög szópár nélkül', kell=('H5315', 'H2416'), tilos=('G4151', 'G5590'))
    elif 'a héber rúah és nefes' in szoveg:
        tanu = mind('rúah és nefes egy versben', kell=('H7307', 'H5315'), tilos=('G4151', 'G5590'))
    elif 'csak a πνεῦμα (pneuma) áll' in szoveg:
        tanu = mind('csak πνεῦμα, ψυχή nem', kell=('G4151',), tilos=('G5590',))
        R.append(('„legtöbbször a Szent Lélekről”', None, ''))
    elif 'csak a ψυχή (pszükhé) áll' in szoveg:
        tanu = mind('csak ψυχή, πνεῦμα nem', kell=('G5590',), tilos=('G4151',))
        R.append(('„legtöbbször az élet vagy a személy értelmében”', None, ''))
    elif 'csak a πνευματικός' in szoveg:
        tanu = mind('csak πνευματικός, ψυχή és ψυχικός nem', kell=('G4152',), tilos=('G5590', 'G5591'))
    elif 'csak a ψυχικός' in szoveg:
        tanu = mind('csak ψυχικός, πνεῦμα és πνευματικός nem', kell=('G5591',), tilos=('G4151', 'G4152'))
    elif 'csak a héber nefes áll' in szoveg:
        tanu = mind('csak nefes', kell=('H5315',), tilos=nesh - {'H5315', 'H7308'}, ketes=('H2416', 'H7308'))
    elif 'csak a héber rúah áll' in szoveg:
        tanu = mind('csak rúah', egyik=('H7307', 'H7308'), tilos=nesh - {'H7307', 'H7308'}, ketes=('H2416',))
    elif 'csak a héber chaj, chajjá' in szoveg:
        tanu = mind('csak chaj/chajjá', kell=('H2416',), tilos=nesh)
        idezi = all(any(x[0][:5] == 'H2416' for x in adat.bdb.get(v, [])) for v in versek)
        R.append(('a szótár idézi', True if idezi else None, ''))
    elif 'a Károli „lélek” szava vagy a szótár idézete más' in szoveg:
        tanu = mind('a motívum szava nincs a versben', tilos=nesh - {'H7308'}, ketes=('H2416', 'H7308'))
    elif 'a קָרָא (kárá, hív, kiált) igéje a név' in szoveg:
        tanu = mind('a קָרָא áll, a שֵׁם nélkül', kell=('H7121',), tilos=('H8034', 'G3686'))
    elif 'ezekben a versekben más héber vagy görög szót fordít; a motívum szavai' in szoveg:
        tanu = mind('a motívum szavai nem állnak', tilos=('H7121', 'G1941'))
        if any('H8034' in S[v] for v in versek):
            R.append(('a motívum szavai nem állnak (שֵׁם)', None, 'H8034 áll egyes versekben'))
    elif 'A versekben a seól, illetve a hádész szava nem áll' in szoveg:
        tanu = mind('a seól/hádész szava nem áll', tilos=('H7585', 'G0086'))
        for jel, szavak in (('תְּהוֹם', ('H8415', 'G0012')), ('a verem, a בּוֹר', ('H0953', 'H7845')),
                            ('a temetkezési sír', ('H6913', 'H6900', 'G3419', 'G3418', 'G5028')),
                            ('a sírás, a', ('H1058', 'H1065', 'G2799', 'G2805'))):
            if jel in szoveg:
                mind('a Károli-szó a megnevezett héber/görög szót fordítja (%s)' % '/'.join(szavak), egyik=szavak)
                break
        else:
            R.append(('más szavak fordítása (felsorolás)', None, ''))
    elif 'a קוֹץ (kóc, tövis) szava áll bennük, de egymagában' in szoveg:
        tanu = mind('a kóc egymagában, a lánc más szava sem áll', kell=('H6975',), tilos=lanc_tilos | {'H1863'})
    elif 'a negatív kritérium lexémalistáján álló lexéma egyik versben sincs' in szoveg:
        tanu = mind('a קָלַל áll, a kritérium lexémája nem', kell=('H7043',), tilos=lanc_tilos)
        if par():
            R.append(('a kritérium lexémája nem áll', None, 'szópár: %s' % ', '.join(par())))
    elif 'Ugyanez a vers' not in szoveg and re.search(r'csoport szava \([^)]*\) ezekben a versekben (a|az) [GH]\d{4} szót', szoveg) \
            or re.search(r'ezekben a versekben (a|az) [GH]\d{4} szót fordítja', szoveg):
        _karoli(d, adat, szoveg, versek, S, mind, R)
        tanu = next((adat.tanu(v, x) for x in re.findall(r'a(?:z)? ([GH]\d{4}) szót', szoveg) for v in versek
                     if x in S[v]), tanu)
    elif 'a gépi glossza-illesztés nem talált' in szoveg:
        tanu = mind('a kritérium egyik szava sem áll', tilos=lanc_tilos)
        if any(S[v] & {'H6975', 'H1863', 'G0173', 'G5146'} for v in versek):
            R.append(('a kritérium egyik szava sem áll', None, 'tövis/bogáncs szó áll egyes versekben'))
    elif 'fordítása, a bogáncs szava nélkül' in szoveg:
        tanu = mind('tövis (ἄκανθα) bogáncs nélkül', kell=('G0173',), tilos=('G5146',), kiveve=('Mt 7:16',))
        R.append(('a Mt 7:16-ban a bogáncs szava is áll', 'G5146' in adat.strongok('Mt 7:16'), ''))
    else:
        kulcs = {'a רַע (ra‘': 'H7451', 'az אֲדָמָה (adámá: föld': 'H0127', 'a חַטָּאת (chattát': 'H2403',
                 'a חָמָס (chámász, erőszak) szava áll': 'H2555', 'a שָׁחַת (sáchat, megront': 'H7843'}
        st = next((s for k, s in kulcs.items() if k in szoveg), None)
        if st == 'H7451':
            tanu = mind('a רַע áll, a lánc egyik szava sem', kell=(st,), tilos=lanc_tilos)
            R.append(('hol áll a gonoszság szava a motívumban', None, ''))
        elif st:
            mind('a %s szava áll a versekben' % MAGYAR[st], kell=(st,))
            R.append(('a használat fajtája / a kizárt szókapcsolat', None, ''))
        else:
            R.append(('az indok egésze', None, ''))
    if 'egy másik csoportjában is szerepel' in szoveg:
        sorok = adat.blokkok[re.search(r'a lista: ([^\s,;|]+)', d['forras_kereses'])[1]]
        cimkek = {(r.get('halo'), r.get('blokk')) for r in sorok if r['igehely'] in versek}
        R.append(('a vers a teljes keresés egy másik csoportjában is szerepel', True if len(cimkek) > 1 else None, ''))
    if megj.startswith('ELTÉRÉS'):
        R.append(('a versszám (N)', None, megj))
    return R, tanu


def _karoli(d, adat, szoveg, versek, S, mind, R):
    st = re.search(r'ezekben a versekben (?:a|az) ([GH]\d{4}) szót', szoveg)[1]
    sajat = {'átok': ('H0779',), 'romlás': ('H7843',), 'erőszak': ('H2555',), 'tövis': ('H6975', 'H1863')}
    cs = re.search(r'Károli „(\w+)”', szoveg)[1]
    mind('a Károli-szó a %s szót fordítja' % st, kell=(st,))
    mind('a motívum saját szava (%s) nem áll' % '/'.join(sajat.get(cs, ())), tilos=sajat.get(cs, ()))
    if any(S[v] & (LANC - set(sajat.get(cs, ()))) for v in versek):
        R.append(('a motívum saját szava nem áll', None, 'a lánc más szava áll egyes versekben'))


def itelet_of(reszek):
    if any(e is False for _, e, _ in reszek):
        return 'hamis'
    if reszek and all(e is True for _, e, _ in reszek):
        return 'igaz'
    return None


# === Csomag ========================================================================================================
FEJ = """# INDOK_ITELET csomag {nn} — {db} sor

Feladat: minden sorban az INDOK versre vonatkozó tényállításai igazak-e a lent adott héber/görög szavak szerint.
A motívum határáról és az elutasítás helyességéről NE ítélj. Ne kérdezz le semmit; csak ez a fájl.
Ítélet: `igaz` | `hamis` | `nem_eldontheto` (a blokk nem elég). Többtagú indoknál egy hamis tagmondat = `hamis`,
a tagmondatot szó szerint nevezd meg. A „GÉPI: … igaz” tagmondat már eldőlt, csak a maradékot ítéld.
Fogalmak: lánc-szó = árar H0779, adámá H0127, iccávón H6093, chattát H2403, chámász H2555, sáchat H7843
(görög: ἐπικατάρατος G1944, κατάρα G2671, καταράομαι G2672, φθείρω-család). Szópár = tövis+bogáncs (H6975+H1863,
G0173+G5146), „megtelt erőszakkal” (H4390+H2555), erőszak+hallás (H2555+H8085); „föld színe” = H6440+H0127.
Görög szócsalád = κατάρα- vagy φθείρω-család mindkét helyen (ÓSZ-nél a LXX-ben). Szó szerinti visszatérés = ugyanaz
a tartalmi szó mindkét helyen (névelő, kötőszó, elöljáró, névmás nem számít).
Szósor: `alak Strong szótő 'angol tükörfordítás'`; a nyelvtani elő- és utótagoknál (H9…) csak alak és glossza.

Kimenet: egyetlen fájl, `itelet_{nn}.tsv`, tabulátorral, minden sorhoz egy sor, ezzel a fejléccel:
sor	hash	itelet	tanu_vers	tanu_strong	tanu_szoveg	hamis_tagmondat	javaslat	megjegyzes
tanu_*: egy döntő szó (hiány-állításnál a vers bármely tartalmi szava); tanu_szoveg = az alak, ahogy itt áll.
`hamis` esetén a hamis_tagmondat és a javaslat (a javított tagmondat) kötelező. A `igaz` sornál a két mező üres.
"""


def szosor(adat, vers, kiadas=False):
    ki = []
    for s, alak, to, gl, en, kia in adat.V.get(vers, []):
        alak = pontozas_nelkul(alak).strip()
        if s.startswith('H9'):
            ki.append('%s(%s)' % (alak, en or gl))
        elif s.startswith('G') and adat.osztaly(s) == 'nyelvtani':
            ki.append('%s %s' % (alak, s))
        else:
            k = ' [%s]' % kia if kiadas and s.startswith('G') and not ('NA28' in kia and 'TR' in kia) else ''
            ki.append("%s %s %s '%s'%s" % (alak, s, pontozas_nelkul(to), en.strip() or gl, k))
    return ' · '.join(ki) or '(nincs TAHOT/TAGNT sor)'


def lxxsor(adat, vers):
    return ' · '.join('%s %s' % (alak, s) for s, alak, _to, _m in adat.lxx.get(vers, [])
                      if not s or adat.osztaly(s) != 'nyelvtani') or '(nincs LXX-adat)'


def versblokk(adat, vers, latott, lxx=False, cimke='', kiadas=False):
    ki = []
    if vers not in latott:
        ki.append('-- %s%s | Károli: %s\n   %s' % (vers, cimke, adat.K.get(vers, '(nincs)'), szosor(adat, vers, kiadas)))
        latott.add(vers)
    else:
        ki.append('-- %s%s (szavai fent)' % (vers, cimke))
    if lxx and adat.lxx.get(vers) and ('lxx', vers) not in latott:
        ki.append('   LXX %s: %s' % (vers, lxxsor(adat, vers)))
        latott.add(('lxx', vers))
    return ki


def szotar_sorok(adat, versek, strongok, latott):
    ki = []
    for v in versek:
        for tabla, nev, szocikk in ((adat.bdb, 'BDB', adat.bdb_szocikk), (adat.thayer, 'Thayer', adat.thayer_szocikk)):
            talalat = [x for x in tabla.get(v, []) if not strongok or x[0][:5] in strongok]
            if talalat:
                ki.append('%s idézi %s-t: %s' % (nev, v, '; '.join(dict.fromkeys(
                    '%s (jelentés %s%s)' % (x[0], x[1], ', a szótárban „%s”' % x[2] if nev == 'BDB' else '')
                    for x in talalat[:12]))))
                for x in talalat[:2]:
                    if nev == 'BDB' and x[0][:5] in strongok:
                        t, i = szocikk.get(x[0][:5], ''), int(x[3] or -1)
                        if i >= 0 and t[i:i + len(x[2])] == x[2]:
                            resz = t[max(0, i - 100):i + 60]
                            if ('szc', resz) not in latott:
                                latott.add(('szc', resz))
                                ki.append('  …%s…' % resz)
    for s in sorted(strongok):
        t = (adat.bdb_szocikk if s[0] == 'H' else adat.thayer_szocikk).get(s, '')
        if t and ('fej', s) not in latott:
            latott.add(('fej', s))
            ki.append('Szócikk eleje %s: %s' % (s, t[:260]))
    return ki


class Szoto:
    """Héber/görög szó -> Strongok a szótő (ill. alak) alapján, pontozás nélkül."""

    def __init__(self, adat):
        self.t, self.alak = collections.defaultdict(set), collections.defaultdict(set)
        for sorok in adat.V.values():
            for s, alak, to, *_ in sorok:
                if '+' not in s and adat.osztaly(s) != 'nyelvtani':
                    self.t[csupasz(to)].add(s)
                    self.alak[csupasz(alak)].add(s)

    def strongok(self, szoveg):
        ki = collections.OrderedDict()
        for s in re.findall(r'\b[GH]\d{4}\b', szoveg):
            ki[s] = s
        for w in re.findall(r'[\u0590-\u05ffͰ-Ͽἀ-῿]+', szoveg):
            k = csupasz(w)
            if len(k) < 2:
                continue
            talalat = self.t.get(k) or self.alak.get(k) or set()
            if len(talalat) <= 4:
                for s in sorted(talalat):
                    ki.setdefault(s, w)
        return ki


def sorblokk(d, adat, szoto, reszek, latott):
    fk = d['forras_kereses']
    ossz = d['indoklas'].startswith('Összesítő')
    ki = ['\n### sor %d hash=%s | %s | %s%s' % (d['_sor'], d['_hash'], d['id'], d['igehely'],
                                                  ' ↔ ' + d['cel_igehely'] if d['cel_igehely'] else '')]
    kulcs = ('indok', d['indoklas'])
    if kulcs in latott:
        ki.append('INDOK: ua. mint a sor %d' % latott[kulcs] if False else 'INDOK: ua. mint a %s. sorban' % latott[kulcs])
    else:
        latott[kulcs] = d['_sor']
        ki.append('INDOK: ' + d['indoklas'].strip())
    ki.append('forras_kereses: ' + fk[:160] + ('…' if len(fk) > 160 else ''))
    for tm, e, megj in reszek:
        if e is True:
            ki.append('GÉPI: %s — igaz%s' % (tm, ' (%s)' % megj if megj else ''))
        elif megj:
            ki.append('GÉPI-adat: %s — %s' % (tm, megj))
    sajat = versek_of(d['igehely']) + versek_of(d['cel_igehely'])
    # a motívum-kritérium általános zárómondata nem a versekről szól
    indok = d['indoklas'].split('A motívumhoz az a vers tartozik')[0]
    konyv = d['igehely'].split(' ')[0]
    mas = [h for h in megnevezett_helyek(indok, konyv, adat) if h not in sajat][:12]
    lxx = bool(re.search(r'LXX|Septuaginta|görög|[Ͱ-Ͽἀ-῿]', indok))
    nevezett = szoto.strongok(indok)
    kiadas = bool(re.search('Textus Receptus|kritikai kiadás', indok))

    def cimke(v):
        if not v:
            return ''
        a_ = 'előfordulás' if v in adat.elof[d['id']] else '/'.join(sorted(adat.jel_allapot.get((d['id'], v), ())))
        return ' [a motívumban: %s]' % (a_ or 'nincs sora')

    if ossz:
        versek, n, megj = adat.blokk(d)
        S = {v: adat.strongok(v) for v in versek}
        szuro = re.search(r'\(((?:halo|blokk|osztaly)=[^)]*)\)', fk)[1]
        ki.append('BLOKK (%s): %d vers (indok: %d)%s' % (szuro, len(versek), n, ' — ' + megj if megj else ''))
        szavak = collections.OrderedDict(nevezett)
        cimke_st = re.findall(r'[GH]\d{4}', szuro)
        for s in cimke_st:
            szavak.setdefault(s, '(a csoport szava)')
        if 'lánc' in indok or 'kritérium' in indok:
            for s in ('H0779', 'H0127', 'H6093', 'H2403', 'H2555', 'H7843', 'G1944', 'G2671'):
                szavak.setdefault(s, MAGYAR.get(s, s))
        if 'seól' in indok:
            szavak.setdefault('H7585', 'seól')
            szavak.setdefault('G0086', 'hádész')
        for jel, extra in (('a motívum szava', ('H5315', 'H7307', 'H7308', 'H2416', 'G4151', 'G5590')),
                           ('a motívum szavai', ('H7121', 'H8034', 'G1941')), ('megtelt erőszakkal', ('H4390', 'H8085')),
                           ('bogáncs', ('H1863',))):
            if jel in indok:
                for s in extra:
                    szavak.setdefault(s, MAGYAR.get(s, ''))
        nincs, kiv = [], []
        for s, w in szavak.items():
            van = [v for v in versek if s in S[v]]
            if not van:
                nincs.append('%s %s' % (s, w))
                continue
            hiany = [v for v in versek if s not in S[v]]
            sor = '%s %s: %d/%d versben áll' % (s, w, len(van), len(versek))
            kisebb, nev = (van, 'áll') if len(van) <= len(hiany) else (hiany, 'nem áll')
            if kisebb:
                sor += '; %s: %s%s' % (nev, '; '.join(kisebb[:10]), ' … (+%d)' % (len(kisebb) - 10) if len(kisebb) > 10 else '')
                if len(kisebb) <= len(versek) // 4:
                    kiv += kisebb[:1]
            ki.append('  ' + sor)
        if nincs:
            ki.append('  egy versben sem áll: ' + ', '.join(nincs))
        minta = list(dict.fromkeys(kiv[:2] + [d['igehely']] + versek[len(versek) // 2:][:1] + versek[-1:]))[:3]
        if len(versek) <= 8:
            minta = versek
        ki.append('Versek:' if len(versek) <= 8 else 'Mintaversek:')
        for v in minta:
            ki += versblokk(adat, v, latott['versek'], lxx, kiadas=kiadas)
        if len(versek) <= 8 and 'szótár' in indok:
            ki += szotar_sorok(adat, versek, set(cimke_st) | set(nevezett), latott['versek'])
    else:
        for v in sajat:
            ki += versblokk(adat, v, latott['versek'], lxx, kiadas=kiadas)
    if mas:
        ki.append('Az indokban megnevezett helyek:')
        for v in mas:
            ki += versblokk(adat, v, latott['versek'], lxx, cimke(v), kiadas)
    if re.search(r'BDB|Thayer|szótár|[Ss]zócikk|sense', indok):
        st = {s for s in nevezett}
        if 'seól' in indok:
            st |= {'H7585', 'G0086'}
        if not ossz:
            ki += szotar_sorok(adat, sajat[:4], st, latott['versek'])
    if re.search(r'TSK|szavazat|kereszthivatkoz|idézet|idézi', indok):
        cel = set(mas) | set(versek_of(d['cel_igehely'])) | set(megnevezett_helyek(fk, konyv, adat))
        sv = set(versek_of(d['igehely']))
        sorok = ['%s → %s (%d)' % (a_, b_, n_) for (a_, b_), n_ in adat.tsk.items()
                 if (a_ in sv and b_.split('-')[0] in cel) or (a_ in cel and b_.split('-')[0] in sv)]
        if sorok:
            ki.append('TSK (szavazat): ' + '; '.join(sorok[:8]))
    return '\n'.join(ki)


def minta_sorok(E):
    ossz = [d for d in E if d['indoklas'].startswith('Összesítő')]
    egy = [d for d in E if not d['indoklas'].startswith('Összesítő')]
    rnd = random.Random(2218)
    return rnd.sample(egy, 16) + rnd.sample(ossz, 4)


def mezo(s):
    return re.sub(r'[\t\r\n]+', ' ', str(s))


def ir_tsv(ut, fejlec, sorok):
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        for r in [fejlec] + sorok:
            f.write('\t'.join(mezo(x) for x in r) + '\n')


def gepi_sor(d, it, reszek, tanu):
    hamis = [(tm, m) for tm, e, m in reszek if e is False]
    return [d['_sor'], d['_hash'], it, tanu[0], tanu[1], tanu[2],
            '; '.join(tm for tm, _ in hamis),
            '; '.join('törlendő/javítandó: „%s” (%s)' % (tm, m or 'a szavak szerint nem áll') for tm, m in hamis),
            '; '.join('%s%s' % (tm, ' (%s)' % m if m else '') for tm, _e, m in reszek)]


def csomagol(mappa, minta=False):
    adat = Adat.betolt()
    szoto = Szoto(adat)
    E, _ = jelolt_sorok()
    sorok = minta_sorok(E) if minta else sorted(E, key=lambda d: (d['id'], d['indoklas'], d['_sor']))
    gepi, modell = [], []
    for d in sorok:
        reszek, tanu = eloszur(d, adat)
        it = itelet_of(reszek)
        if it:
            gepi.append(gepi_sor(d, it, reszek, tanu))
        else:
            modell.append((d, reszek))
    csomagok, akt, latott = [], [], {'versek': set()}
    hossz = 0
    for d, reszek in modell:
        allapot = dict(latott, versek=set(latott['versek']))
        b = sorblokk(d, adat, szoto, reszek, allapot)
        if akt and hossz + len(b) + 1 > MAX_KAR - len(FEJ) - 100:
            csomagok.append(akt)
            akt, hossz = [], 0
            allapot = {'versek': set()}
            b = sorblokk(d, adat, szoto, reszek, allapot)
        latott = allapot
        akt.append(b)
        hossz += len(b) + 1
    if akt:
        csomagok.append(akt)
    os.makedirs(mappa, exist_ok=True)
    for ut in glob.glob(os.path.join(mappa, 'csomag_*.md')):
        os.remove(ut)
    ossz = 0
    for i, c in enumerate(csomagok, 1):
        nn = '%02d' % i
        t = FEJ.format(nn=nn, db=len(c)) + '\n'.join(c) + '\n'
        ossz += len(t)
        with open(os.path.join(mappa, 'csomag_%s.md' % nn), 'w', encoding='utf-8', newline='\n') as f:
            f.write(t)
    ir_tsv(os.path.join(mappa, 'gepi.tsv'), GEPI_FEJLEC, gepi)
    sz = collections.Counter(g[2] for g in gepi)
    print('sorok: %d; gépi: %d (igaz %d, hamis %d); modell: %d' % (len(sorok), len(gepi), sz['igaz'], sz['hamis'], len(modell)))
    print('csomag: %d; karakter: %d; legnagyobb: %d' % (len(csomagok), ossz, max(
        (os.path.getsize(p) and len(open(p, encoding='utf-8').read()) for p in glob.glob(os.path.join(mappa, 'csomag_*.md'))), default=0)))
    if minta:
        print('gépi ítéletek:', ', '.join('%s=%s' % (g[0], g[2]) for g in gepi))


# === Összefűzés és ellenőrzés ======================================================================================
def _olvas(ut, fejlec, hibak):
    with open(ut, encoding='utf-8-sig') as f:
        s = [x.rstrip('\r\n') for x in f if x.strip() and not x.startswith('#') and not x.startswith('```')]
    if not s or s[0].split('\t') != fejlec:
        hibak.append('%s: hibás fejléc' % os.path.basename(ut))
        return []
    ki = []
    for x in s[1:]:
        m = x.split('\t')
        if len(m) > len(fejlec):
            hibak.append('%s: túl sok mező: %s' % (os.path.basename(ut), x[:60]))
            continue
        ki.append(dict(zip(fejlec, m + [''] * (len(fejlec) - len(m)))))
    return ki


def tanu_keres(adat, vers, strong, szoveg):
    k = pontozas_nelkul(szoveg).strip()
    jok = [t for t in adat.V.get(vers, []) if t[0] == strong and len(t[1].strip()) >= 2]
    for t in jok:
        if t[1] == szoveg or pontozas_nelkul(t[1]).strip() == k:
            return vers, strong, t[1]
    return None


def osszefuz(mappa, ki_mappa=ITT, adat=None, E=None):
    adat = adat or Adat.betolt()
    E = E if E is not None else jelolt_sorok()[0]
    sorok = {d['_sor']: d for d in E}
    hibak, itel = [], {}
    fajlok = [os.path.join(mappa, 'gepi.tsv')] + sorted(glob.glob(os.path.join(mappa, 'itelet_*.tsv')))
    for ut in fajlok:
        gepi = os.path.basename(ut) == 'gepi.tsv'
        if not os.path.isfile(ut):
            hibak.append('hiányzik: %s' % ut)
            continue
        for r in _olvas(ut, MODELL_FEJLEC, hibak):
            hol = '%s sor %s' % (os.path.basename(ut), r['sor'])
            d = sorok.get(int(r['sor'])) if r['sor'].isdigit() else None
            if not d:
                hibak.append(hol + ': nem elutasított sor')
            elif r['hash'] != d['_hash']:
                hibak.append(hol + ': a hash nem a mai soré')
            elif r['itelet'] not in ERTEK:
                hibak.append(hol + ': ismeretlen ítélet %r' % r['itelet'])
            elif d['_sor'] in itel:
                hibak.append(hol + ': kétszer ítélt sor')
            elif r['itelet'] == 'hamis' and not r['hamis_tagmondat'].strip():
                hibak.append(hol + ': hamis, de nincs megnevezett tagmondat')
            else:
                itel[d['_sor']] = (r, gepi)
    hibak += ['ítélet nélkül: sor %d' % n for n in sorok if n not in itel]
    ki, rosszak = [], []
    for n, (r, gepi) in sorted(itel.items()):
        d = sorok[n]
        t = tanu_keres(adat, r['tanu_vers'], r['tanu_strong'], r['tanu_szoveg'])
        megj = ''
        if not t:
            if r['itelet'] == 'hamis':
                hibak.append('sor %d: a hamis ítélet tanúja nem áll a TAHOT/TAGNT-ben (%s %s %s)' % (
                    n, r['tanu_vers'], r['tanu_strong'], r['tanu_szoveg']))
                continue
            vs = versek_of(d['igehely']) + versek_of(d['cel_igehely'])
            t = adat.horgony(vs + megnevezett_helyek(d['indoklas'], d['igehely'].split(' ')[0], adat))
            megj = ' | horgony-tanú'
        if not t[0]:
            hibak.append('sor %d: nincs tanú' % n)
            continue
        vers, st, alak = t
        fajl = 'konkordancia/%s_kivonat.tsv' % ('TAGNT' if st.startswith('G') else 'TAHOT')
        javaslat = ''
        if r['itelet'] == 'hamis':
            javaslat = r['javaslat'].strip() or 'a tagmondat javítandó: ' + r['hamis_tagmondat']
            rosszak.append((n, d['_hash'], d['id'], d['igehely'] + (' ↔ ' + d['cel_igehely'] if d['cel_igehely'] else ''),
                            r['hamis_tagmondat'], '%s %s %s' % (vers, st, alak)))
        ki.append(['s%d-%s-%s' % (n, d['_hash'], st), 'K-INDOK', fajl, alak, ERTEK[r['itelet']], javaslat, fajl,
                   '%s|%s' % (fajl_kulcs(vers), st), alak, '; '.join(versek_of(d['igehely']) + versek_of(d['cel_igehely'])),
                   'gepi' if gepi else 'sonnet', 'gepi' if gepi else MODELL,
                   'scope=adat/jeloltek.tsv sor %d indoka | forras=naplok/INDOK_ITELET/csomag.py%s%s | ts=%s' % (
                       n, ' gépi előszűrő' if gepi else ' csomag', megj, TS)])
    if hibak:
        for h in hibak[:60]:
            print('  HIBA: ' + h)
        print('osszefuz: %d hiba, nem írtam' % len(hibak))
        return 1
    ir_tsv(os.path.join(ki_mappa, 'itelet.tsv'), ITELET_FEJLEC, ki)
    with open(os.path.join(ki_mappa, 'hibak.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# K-INDOK: hamis indokok (KI16.7)\n\n| sor | hash | id | igehely | hamis tagmondat | tanú |\n|---|---|---|---|---|---|\n')
        for x in rosszak:
            f.write('| ' + ' | '.join(mezo(y).replace('|', '\\|') for y in x) + ' |\n')
    print('osszefuz: %d sor, ebből hamis: %d' % (len(ki), len(rosszak)))
    return 0


def ellenoriz(ut=None, E=None):
    ut = ut or os.path.join(ITT, 'itelet.tsv')
    E = E if E is not None else jelolt_sorok()[0]
    hibak, van = [], {}
    if not os.path.isfile(ut):
        hibak.append('hiányzik: %s' % ut)
    else:
        for r in _olvas(ut, ITELET_FEJLEC, hibak):
            m = re.match(r's(\d+)-([0-9a-f]{12})-', r['kulcs'])
            if not m:
                hibak.append('hibás kulcs: %s' % r['kulcs'])
            elif int(m[1]) in van:
                hibak.append('kétszer ítélt sor %s' % m[1])
            else:
                van[int(m[1])] = m[2]
    nincs = [d['_sor'] for d in E if d['_sor'] not in van]
    elter = [d['_sor'] for d in E if d['_sor'] in van and van[d['_sor']] != d['_hash']]
    felesleg = sorted(set(van) - {d['_sor'] for d in E})
    for h in hibak[:20]:
        print('  HIBA: ' + h)
    print('elutasított: %d; ítélet nélküli: %d; eltérő hash: %d; nem elutasított sorhoz: %d' % (
        len(E), len(nincs), len(elter), len(felesleg)))
    return 1 if hibak or nincs or elter or felesleg else 0


def main(argv):
    if argv[:1] == ['csomag'] and len(argv) in (2, 3):
        csomagol(argv[1], '--minta' in argv[2:])
        return 0
    if argv[:1] == ['osszefuz'] and len(argv) == 2:
        return osszefuz(argv[1])
    if argv == ['ellenoriz']:
        return ellenoriz()
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
