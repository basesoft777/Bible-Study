#!/usr/bin/env python
"""Közös adat-beolvasztó (F241-KI23.1): tanúkapus cserék, csak bővülő napló, visszajátszás, visszavonás, utómérés.

Parancsok (mindegyiknél `--gyoker` a repó gyökere):
  beolvaszt CSERE.tsv --lanc NEV [--naplo UT] [--alap REF] [--elutasitott UT] [--ir]
  visszavon NAPLO AZON --indok "..." [--ir]
  visszajatszas NAPLO [NAPLO ...]
  utomeres NAPLO [NAPLO ...]

A napló alapértelmezett helye: `<gyoker>/naplok/BEOLVASZTAS/<lánc>/naplo.tsv`.
Alapértelmezés a próba (semmit nem ír). Tanú nélküli tartalmi csere nem kerülhet adatba: a tanúkapu megkerülésére nincs
kapcsoló; tanú nélkül csak az `alaki_szabalyok.py` géppel újraszámolt cseréje megy be (`ALAKI::<szabály>`); a próbamódú eredmény (`ProbaEredmeny`) nem írható ki (`iras` Hiba). Az `iras` a kiírás előtt az új
csere-sorok tanúkapuját és a teljes napló visszajátszását újra lefuttatja. TSV: split / join, csv modul nélkül.
Kilépési kód: 0 rendben, 1 elutasított sor (`--elutasitott` mellett is) vagy bukott ellenőrzés, 2 szerkezeti hiba
(semmi nem íródott).
"""
import argparse
import collections
import datetime
import glob
import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
if ITT not in sys.path:
    sys.path.insert(0, ITT)
import alaki_szabalyok as ALAKI  # noqa: E402

GYOKER = os.path.dirname(os.path.dirname(ITT))
JEGYZEK_UT = 'eszkozok/beolvaszto/tanuk.tsv'
NAPLO_MAPPA = 'naplok/BEOLVASZTAS'
FORDITASOK = 'adat/forditasok.tsv'
SZAKASZ_TABLAK = {'adat/thayer_szakaszok.tsv': 'Thayer', 'adat/bdb_szakaszok.tsv': 'BDB'}
HASH_MEZOK = ('szoveg', 'jel')

CSERE_OSZLOPOK = ('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia')
NAPLO_OSZLOPOK = ('azon', 'lanc', 'fajta', 'tabla', 'kulcs', 'mezo', 'pozicio', 'regi', 'uj', 'ok', 'tanuk',
                  'indok', 'proveniencia', 'vonatkozik')
JEGYZEK_OSZLOPOK = ('nev', 'fajta', 'csalad', 'tipus', 'ut', 'kulcs_oszlop', 'idezet_oszlopok', 'megjegyzes')
NAPLO_CIM = '# BEOLVASZTÁSI NAPLÓ'
ELUT_CIM = '# ELUTASÍTOTT CSERÉK'
TANU_FAJTAK = ('szerkesztett', 'gepi', 'szkennelt')
ITELETEK = ('igazol', 'cafol', 'nem_dont')
OKKODOK = ('tanu_nelkul', 'egytanus', 'nincs_szerkesztett', 'ellentmondo', 'tanu_ismeretlen', 'idezet_nincs_meg',
           'alak_hibas', 'alaki_ismeretlen', 'alaki_hatokor', 'alaki_nem_szabaly')
_PROV_RX = re.compile(r'^(?:manual\b|scope=)')
_LANC_RX = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]*')
_ELOF_RX = re.compile(r'(\d+)/(\d+)')
_SHA_RX = re.compile(r'[0-9a-f]{40}')
_CIMKE_RX = re.compile(r'<[^>]*>')
_MAPPA_HELY_RX = re.compile(r'[0-9A-Za-z_-][0-9A-Za-z_.-]*\.json')


class Hiba(Exception):
    """Szerkezeti hiba: semmi nem íródik."""


# ---------------------------------------------------------------------------
# Táblák
# ---------------------------------------------------------------------------
_TABLA_CSALADOK = (('adat', 'bdb_', 'bdb'), ('adat', 'thayer_', 'thayer'), ('konkordancia', 'SECE_', 'sece'),
                   ('konkordancia', 'LSJ_', 'perseus'), ('konkordancia', 'Karoli_', 'karoli'),
                   ('konkordancia', 'TAHOT', 'stepbible'), ('konkordancia', 'TAGNT', 'stepbible'),
                   ('konkordancia', 'LXX_', 'lxx'), ('konkordancia', 'Macula_', 'macula'))


def kulcs_bont(kulcs):
    """'oszlop=érték|oszlop=érték' -> {oszlop: érték}."""
    ki = {}
    for resz in (kulcs or '').split('|'):
        oszlop, jel, ertek = resz.partition('=')
        if not jel or not oszlop or oszlop in ki:
            raise Hiba('hibás kulcs: %r' % kulcs)
        ki[oszlop] = ertek
    return ki


def tabla_csalad(tabla, kulcs):
    """A javított tábla forráscsaládja; ismeretlen tábla (és a gyökéren kívülre mutató út) Hiba."""
    if '\\' in tabla or '..' in tabla or not tabla.endswith('.tsv'):
        raise Hiba('ismeretlen tábla: %s' % tabla)
    if tabla == FORDITASOK:
        d = kulcs_bont(kulcs) if isinstance(kulcs, str) else kulcs
        csalad = {'BDB': 'bdb', 'Thayer': 'thayer'}.get(d.get('szotar'))
        if not csalad:
            raise Hiba('a %s kulcsában `szotar=BDB` vagy `szotar=Thayer` kell: %r' % (tabla, kulcs))
        return csalad
    if tabla == 'adat/kulso/lxx_bridge.tsv':
        return 'lxx'
    mappa, _, nev = tabla.rpartition('/')
    for m, elotag, csalad in _TABLA_CSALADOK:
        if mappa == m and nev.startswith(elotag):
            return csalad
    raise Hiba('ismeretlen tábla: %s' % tabla)


class Tabla:
    """Egy TSV bájtra megtartható alakban: a sorok ('\\n'-nel vágva, a '\\r' a soron marad), fejléc, kulcsindex."""

    def __init__(self, nev, bajtok):
        self.nev = nev
        try:
            self.sorok = bajtok.decode('utf-8').split('\n')
        except UnicodeDecodeError as e:
            raise Hiba('%s: nem UTF-8: %s' % (nev, e))
        for i, s in enumerate(self.sorok):
            t = s.rstrip('\r').lstrip('\ufeff')
            if t and not t.startswith('#'):
                self.fej_i, self.fej = i, t.split('\t')
                break
        else:
            raise Hiba('%s: nincs fejléc' % nev)
        self.oszlop = {o: i for i, o in enumerate(self.fej)}
        self._index = {}

    def adat_sorok(self):
        return (i for i in range(self.fej_i + 1, len(self.sorok)) if self.sorok[i].rstrip('\r'))

    def _cellak(self, i):
        return self.sorok[i].rstrip('\r').split('\t')

    def cella(self, i, mezo):
        m = self._cellak(i)
        j = self.oszlop.get(mezo)
        if j is None or j >= len(m):
            raise Hiba('%s: nincs `%s` oszlop vagy a sor rövid' % (self.nev, mezo))
        return m[j]

    def ir(self, i, mezo, ertek):
        if '\t' in ertek or '\n' in ertek or '\r' in ertek:
            raise Hiba('%s: tab vagy sortörés az új cellában' % self.nev)
        self.cella(i, mezo)
        m = self._cellak(i)
        m[self.oszlop[mezo]] = ertek
        self.sorok[i] = '\t'.join(m) + ('\r' if self.sorok[i].endswith('\r') else '')
        for oszlopok in [k for k in self._index if mezo in k]:
            del self._index[oszlopok]

    def keres_mind(self, kulcs):
        oszlopok = tuple(sorted(kulcs))
        for o in oszlopok:
            if o not in self.oszlop:
                raise Hiba('%s: nincs `%s` oszlop' % (self.nev, o))
        index = self._index.get(oszlopok)
        if index is None:
            index = collections.defaultdict(list)
            hely = [self.oszlop[o] for o in oszlopok]
            for i in self.adat_sorok():
                m = self._cellak(i)
                index[tuple(m[j] if j < len(m) else None for j in hely)].append(i)
            self._index[oszlopok] = index
        return index.get(tuple(kulcs[o] for o in oszlopok), [])

    def keres(self, kulcs_szoveg):
        talalat = self.keres_mind(kulcs_bont(kulcs_szoveg))
        if len(talalat) != 1:
            raise Hiba('%s: a kulcs %d sorra illik (pontosan egy kell): %s' % (self.nev, len(talalat), kulcs_szoveg))
        return talalat[0]

    def bajtok(self):
        return '\n'.join(self.sorok).encode('utf-8')


def fajl_bajtok(ut):
    try:
        with open(ut, 'rb') as f:
            return f.read()
    except FileNotFoundError:
        return None


def _git(gyoker, *args):
    r = subprocess.run(['git', '-C', gyoker, '-c', 'core.quotepath=off'] + list(args), capture_output=True)
    if r.returncode != 0:
        raise Hiba('git %s: %s' % (' '.join(args), r.stderr.decode('utf-8', errors='replace').strip()))
    return r.stdout


def commit_sha(gyoker, ref):
    return _git(gyoker, 'rev-parse', '--verify', '%s^{commit}' % ref).decode('ascii').strip()


def alap_ellenoriz(gyoker, sha):
    """A napló alapja a HEAD őse legyen: idegen ág commitjába rejtett módosítás nem lehet kiindulás."""
    r = subprocess.run(['git', '-C', gyoker, 'merge-base', '--is-ancestor', sha, 'HEAD'], capture_output=True)
    if r.returncode != 0:
        raise Hiba('az alap (%s) nem őse a HEAD-nek' % sha)


def osszevetendo(nevek):
    """Az összevetendő táblák: szakasztábla mellett a fordítástábla is, akkor is, ha a napló nem írta."""
    nevek = set(nevek)
    if nevek & set(SZAKASZ_TABLAK):
        nevek.add(FORDITASOK)
    return nevek


_GIT_CACHE = {}


def git_olvaso(gyoker, sha):
    def olvas(rel):
        kulcs = (os.path.abspath(gyoker), sha, rel)
        if kulcs not in _GIT_CACHE:
            _GIT_CACHE[kulcs] = _git(gyoker, 'show', '%s:./%s' % (sha, rel))
        return _GIT_CACHE[kulcs]
    return olvas


class Tablak:
    """Lusta tábla-betöltés; az alapértelmezett olvasó a `gyoker` munkafája."""

    def __init__(self, gyoker, olvaso=None):
        self.gyoker = gyoker
        self._olvaso = olvaso
        self._tablak = {}

    def ut(self, rel):
        return os.path.join(self.gyoker, *rel.split('/'))

    def tabla(self, rel):
        t = self._tablak.get(rel)
        if t is None:
            if self._olvaso:
                bajtok = self._olvaso(rel)
            else:
                bajtok = fajl_bajtok(self.ut(rel))
                if bajtok is None:
                    raise Hiba('nincs ilyen tábla: %s' % rel)
            t = self._tablak[rel] = Tabla(rel, bajtok)
        return t


def _lf(bajtok):
    return bajtok.replace(b'\r\n', b'\n')


def elso_elteres(vart, kapott):
    """Az első eltérő sor leírása (a sor száma és az első mezői); None, ha CRLF->LF után azonosak."""
    a, b = _lf(vart), _lf(kapott)
    if a == b:
        return None
    a, b = a.split(b'\n'), b.split(b'\n')
    for i in range(max(len(a), len(b))):
        x = a[i] if i < len(a) else None
        y = b[i] if i < len(b) else None
        if x != y:
            sor = (x if x is not None else y).decode('utf-8', errors='replace').split('\t')
            return '%d. sor, kulcs: %s' % (i + 1, ' | '.join(m[:40] for m in sor[:4]))
    return 'a sorok száma eltér'


def egyezik_vagy_hiba(vart, kapott, tablak_nevei):
    for nev in sorted(tablak_nevei):
        e = elso_elteres(vart.tabla(nev).bajtok(), kapott.tabla(nev).bajtok())
        if e:
            raise Hiba('%s: a munkafa nem egyezik az alap commit + napló szerinti alakkal (%s)' % (nev, e))


# ---------------------------------------------------------------------------
# Tanújegyzék és tanúkapu
# ---------------------------------------------------------------------------
def _norm(s):
    return ''.join(unicodedata.normalize('NFC', s).split())


def _szovegertekek(obj, mezok, jo=False):
    """A `mezok` nevű JSON-mezők szövegértékei (bármely mélységben); más mező (metaadat) nem."""
    if isinstance(obj, str):
        if jo:
            yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from _szovegertekek(v, mezok, k in mezok and not isinstance(v, dict))
    elif isinstance(obj, list):
        for v in obj:
            yield from _szovegertekek(v, mezok, jo)


def mappa_szuro(leiras):
    """'@mező=érték/érték,mező,mező' -> (szűrőmező, értékek, idézhető mezők); hibás alaknál None. Egy archívumfájl több
    szótár szócikkeit hordozza: csak a szűrőnek megfelelő szócikk a tanúé."""
    szuro, _, mezok = leiras.partition(',')
    nev, jel, ertekek = szuro.partition('=')
    if not nev.startswith('@') or len(nev) < 2 or not jel or not ertekek or not mezok or '' in mezok.split(','):
        return None
    return nev[1:], set(ertekek.split('/')), set(mezok.split(','))


class Jegyzek:
    def __init__(self, tanuk, gyoker):
        self.tanuk, self.gyoker = tanuk, gyoker
        self._index = {}
        self._lxx_jav = None

    @classmethod
    def betolt(cls, gyoker):
        ut = os.path.join(gyoker, *JEGYZEK_UT.split('/'))
        bajtok = fajl_bajtok(ut)
        if bajtok is None:
            raise Hiba('nincs tanújegyzék: %s' % ut)
        sorok = [x.rstrip('\r') for x in bajtok.decode('utf-8').split('\n')]
        sorok = [x for x in sorok if x and not x.startswith('#')]
        if not sorok or tuple(sorok[0].split('\t')) != JEGYZEK_OSZLOPOK:
            raise Hiba('a tanújegyzék fejléce eltér')
        tanuk = {}
        for s in sorok[1:]:
            m = s.split('\t')
            if len(m) != len(JEGYZEK_OSZLOPOK):
                raise Hiba('a tanújegyzék sora hibás: %r' % s)
            r = dict(zip(JEGYZEK_OSZLOPOK, m))
            if r['nev'] in tanuk or r['fajta'] not in TANU_FAJTAK or r['tipus'] not in ('tsv', 'mappa', '-') \
                    or (r['tipus'] == 'tsv' and r['idezet_oszlopok'] in ('', '-')) \
                    or (r['tipus'] == 'mappa' and mappa_szuro(r['idezet_oszlopok']) is None):
                raise Hiba('a tanújegyzék sora hibás: %r' % s)
            tanuk[r['nev']] = r
        ki = cls(tanuk, gyoker)
        for nev, r in tanuk.items():
            # a kulcsoszlop (a `hely` önmagát igazolná) és a proveniencia sosem lehet tanúság
            if r['tipus'] == 'tsv' and {o for o, _j in ki.oszlopok(nev)} & {r['kulcs_oszlop'], 'proveniencia'}:
                raise Hiba('a tanújegyzék nem idézhető oszlopot ad meg: %s' % nev)
        return ki

    def ut(self, nev):
        ut = self.tanuk[nev]['ut']
        if nev == 'SEFARIA_BDB':
            ut = os.environ.get('PARDES_TANU_BDB') or ut
        return ut

    def fajlok(self, nev):
        """A `tsv` tanú meglévő fájljai (rendezve)."""
        minta = os.path.join(glob.escape(self.gyoker), *self.ut(nev).split('/'))
        return sorted(glob.glob(minta))

    def sajat_tabla(self, nev, tabla):
        """Igaz, ha a tanú fájlja maga a javított tábla (önmagát nem igazolhatja)."""
        if self.tanuk[nev]['tipus'] != 'tsv':
            return False
        cel = os.path.normcase(os.path.abspath(os.path.join(self.gyoker, *tabla.split('/'))))
        return any(os.path.normcase(os.path.abspath(u)) == cel for u in self.fajlok(nev))

    def oszlopok(self, nev):
        """A tanú idézhető oszlopai [(név, jelölő)]: '+' szóoszlop (a hely sorai összefűzve is), '=' csak teljes
        cella, '' egy cellán belül."""
        ki = []
        for o in self.tanuk[nev]['idezet_oszlopok'].split(','):
            if o.startswith('='):
                ki.append((o[1:], '='))
            elif o.endswith('+'):
                ki.append((o[:-1], '+'))
            else:
                ki.append((o, ''))
        return ki

    def _tsv_index(self, nev):
        if nev not in self._index:
            kulcs_oszlop = self.tanuk[nev]['kulcs_oszlop']
            index, fejek = collections.defaultdict(list), {}
            for ut in self.fajlok(nev):
                with open(ut, encoding='utf-8-sig', newline='') as f:
                    sorok = f.read().split('\n')
                i = 0
                while i < len(sorok) and (not sorok[i].rstrip('\r') or sorok[i].startswith('#')):
                    i += 1
                fej = sorok[i].rstrip('\r').split('\t') if i < len(sorok) else []
                for o in [kulcs_oszlop] + [o for o, _j in self.oszlopok(nev)]:
                    if o not in fej:
                        raise Hiba('%s tanú: nincs `%s` oszlop: %s' % (nev, o, ut))
                k = fej.index(kulcs_oszlop)
                fejek[ut] = fej
                for s in sorok[i + 1:]:
                    m = s.split('\t', k + 1)        # a sor csak a lekérdezett `hely`-nél bomlik teljesen
                    if k >= len(m):
                        continue
                    kulcsok = m[k].rstrip('\r')
                    # a Macula `karoli` oszlopa `;`-vel tagolt lista: minden tagja kulcs
                    for kulcs in set(kulcsok.split(';')) if kulcs_oszlop == 'karoli' else (kulcsok,):
                        index[kulcs].append((ut, s))
            self._index[nev] = (index, fejek)
        return self._index[nev]

    def _macula_gorog_strong(self, bontott):
        """A Macula görög Strongjai a javítósegéden át (F240 L1). Az ismert hibás címke nem tanúság; a javított sem, mert a
        javítósorok az LXX_OS-re támaszkodnak, tehát az LXX-tanútól nem függetlenek."""
        if self._lxx_jav is None:
            ut = os.path.join(GYOKER, 'eszkozok')
            if ut not in sys.path:
                sys.path.insert(0, ut)
            import lxx_strong_javitas as LXJ
            try:
                self._lxx_jav = LXJ, LXJ.javitasok(self.gyoker)
            except FileNotFoundError as e:
                raise Hiba('a Macula görög Strongjának javítótáblája nem olvasható: %s' % e)
        LXJ, jt = self._lxx_jav
        ki = []
        for fej, m in bontott:
            d = dict(zip(fej, m))
            strong, javitva = LXJ.javit(d.get('gorog_lxx', ''), d.get('gorog_strong', ''), jt)
            if not javitva:
                ki.append(strong)
        return ki

    def idezet_megvan(self, nev, hely, idezet):
        """Az idézet gépi megkeresése a tanú fájljában a `hely` alatt; bármi hiányzik: False (hibára zár)."""
        keresett = _norm(idezet)
        if len(keresett) < 2:
            return False
        t = self.tanuk[nev]
        if t['tipus'] == 'tsv':
            index, fejek = self._tsv_index(nev)
            sorok = index.get(hely)
            if not sorok:
                return False
            bontott = [(fejek[ut], s.rstrip('\r').split('\t')) for ut, s in sorok]
            for oszlop, jelolo in self.oszlopok(nev):
                cellak = [m[fej.index(oszlop)] for fej, m in bontott if fej.index(oszlop) < len(m)]
                if oszlop == 'gorog_strong' and t['csalad'] == 'macula':
                    cellak = self._macula_gorog_strong(bontott)
                if jelolo == '=':
                    # az összetett Strong-cella (`G2532+G1473`) minden tagja teljes cella
                    talalt = any(keresett in [_norm(c)] + [_norm(x) for x in c.split('+')] for c in cellak)
                elif jelolo == '+':
                    talalt = keresett in _norm(''.join(cellak))
                else:
                    talalt = any(keresett in _norm(c) for c in cellak)
                if talalt:
                    return True
            return False
        if t['tipus'] == 'mappa':
            # a `hely` puszta fájlnév (nincs meghajtó, perjel, `..`), és a feloldott út a tanúmappán belül marad
            if not _MAPPA_HELY_RX.fullmatch(hely) or '..' in hely:
                return False
            ut = self.ut(nev)
            if not os.path.isabs(ut):
                ut = os.path.join(self.gyoker, *ut.split('/'))
            mappa = os.path.realpath(ut)
            fajl = os.path.realpath(os.path.join(mappa, hely))
            try:
                belul = os.path.commonpath([os.path.normcase(mappa), os.path.normcase(fajl)]) == os.path.normcase(mappa)
            except ValueError:
                belul = False
            if not belul or not os.path.isfile(fajl):
                return False
            try:
                adat = json.loads(fajl_bajtok(fajl).decode('utf-8'))
            except ValueError:
                return False
            mezo, ertekek, mezok = mappa_szuro(t['idezet_oszlopok'])
            cikkek = [x for x in (adat if isinstance(adat, list) else [adat])
                      if isinstance(x, dict) and x.get(mezo) in ertekek]
            return any(keresett in _norm(_CIMKE_RX.sub('', s)) for s in _szovegertekek(cikkek, mezok))
        return False


def tanu_bont(mezo):
    """A tanúmező tételei [(nev, hely, itelet, idezet)]; hibás alaknál None."""
    ki = []
    for tetel in mezo.split(' ;; '):
        r = tetel.split('::', 3)
        if len(r) != 4 or not r[0] or not r[1] or r[2] not in ITELETEK or ';;' in tetel:
            return None
        ki.append(tuple(r))
    return ki


def tanu_itelet(sor, jegyzek, gyoker):
    """(elfogadva, ok-szöveg). Az ok-szöveg első szava az okkód (`OKKODOK`), elfogadásnál 'rendben'."""
    mezo = sor.get('tanuk') or ''
    if not mezo.strip():
        return False, 'tanu_nelkul'
    szabaly = ALAKI.szabaly_neve(mezo)
    if szabaly is not None:
        # tanú nélküli alaki csere: a zárt listán áll-e; magát a cserét a `lep` számolja újra a cella szövegéből
        if szabaly not in ALAKI.SZABALYOK:
            return False, 'alaki_ismeretlen: %s' % mezo[:80]
        if not ALAKI.hatokorben(sor):
            return False, 'alaki_hatokor: %s %s' % (sor['tabla'], sor['mezo'])
        return True, 'rendben'
    tetelek = tanu_bont(mezo)
    if tetelek is None:
        return False, 'alak_hibas: %s' % mezo[:80]
    for nev, _h, _i, _q in tetelek:
        if nev not in jegyzek.tanuk:
            return False, 'tanu_ismeretlen: %s' % nev
    for nev, hely, itelet, _q in tetelek:
        if itelet == 'cafol':
            return False, 'ellentmondo: %s %s cáfol' % (nev, hely)
    sajat = tabla_csalad(sor['tabla'], sor['kulcs'])
    szamit = []
    for nev, hely, itelet, idezet in tetelek:
        t = jegyzek.tanuk[nev]
        if itelet == 'igazol' and t['fajta'] != 'szkennelt' and t['csalad'] != sajat and \
                not jegyzek.sajat_tabla(nev, sor['tabla']):
            szamit.append((nev, hely, idezet, t))
    csaladok = {t['csalad'] for _n, _h, _q, t in szamit}
    if not csaladok:
        return False, 'tanu_nelkul: nincs számító igazolás'
    if len(csaladok) < 2:
        return False, 'egytanus: %s' % ', '.join(sorted(csaladok))
    if not any(t['fajta'] == 'szerkesztett' for _n, _h, _q, t in szamit):
        return False, 'nincs_szerkesztett: %s' % ', '.join(sorted(csaladok))
    for nev, hely, idezet, _t in szamit:
        if not jegyzek.idezet_megvan(nev, hely, idezet):
            return False, 'idezet_nincs_meg: %s %s' % (nev, hely)
    return True, 'rendben'


def okkod(ok):
    return ok.split(':', 1)[0]


# ---------------------------------------------------------------------------
# Cellatörténet és állapot
# ---------------------------------------------------------------------------
class Cella:
    """Egy cella szövegének eredet-darabjai: (sorazonosító, eltolás, hossz); a 0 hosszú darab egy törlés helye."""

    def __init__(self, hossz):
        self.darabok = [('', 0, hossz)]

    def _vag(self, p):
        poz = 0
        for i, (u, o, n) in enumerate(self.darabok):
            if poz < p < poz + n:
                self.darabok[i:i + 1] = [(u, o, p - poz), (u, o + p - poz, n - (p - poz))]
                return
            poz += n

    def csere(self, q, m, uj_hossz, azon):
        """A [q, q+m) rész lecserélése; visszaadja a kivett darabokat."""
        self._vag(q)
        self._vag(q + m)
        i, poz = 0, 0
        while i < len(self.darabok) and poz + self.darabok[i][2] <= q:
            poz += self.darabok[i][2]
            i += 1
        j = i
        while j < len(self.darabok) and poz < q + m:
            poz += self.darabok[j][2]
            j += 1
        kivett = self.darabok[i:j]
        self.darabok[i:j] = [(azon, 0, uj_hossz)]
        return kivett

    def hely(self, azon, hossz):
        """(pozíció, első index, utolsó index+1) a sor még ép, összefüggő szövegére; különben None."""
        idx = [i for i, d in enumerate(self.darabok) if d[0] == azon]
        if not idx or sum(self.darabok[i][2] for i in idx) != hossz or idx[-1] - idx[0] + 1 != len(idx):
            return None
        return sum(d[2] for d in self.darabok[:idx[0]]), idx[0], idx[-1] + 1


class Allapot:
    """Táblák és a naplósorok története: ugyanez a léptető szolgál a beolvasztásnál, visszajátszásnál, visszavonásnál."""

    def __init__(self, tablak):
        self.tablak = tablak
        self.cellak = {}            # (tábla, sorindex, mező) -> Cella
        self.eredeti = {}           # (tábla, sorindex, mező) -> az első érintés előtti érték
        self.sorok = {}             # azon -> (sor, cellakulcs, kivett darabok)
        self.visszavont = set()
        self.tortenet = {}          # (lánc, szakasztábla, sorindex) -> a szakasz kiindulása és naplósorai
        self.hash_kimaradt = []     # [(szakasztábla, szakasz sorindex, forditasok sorindex)]

    def cellakulcs(self, sor):
        tabla = sor['tabla']
        tabla_csalad(tabla, sor['kulcs'])
        if sor['mezo'] in kulcs_bont(sor['kulcs']):
            raise Hiba('%s: kulcsoszlop nem cserélhető: %s' % (tabla, sor['mezo']))
        if tabla == FORDITASOK and sor['mezo'] == 'forras_hash':
            raise Hiba('a `forras_hash` csak származtatott sorral változhat')
        t = self.tablak.tabla(tabla)
        return tabla, t.keres(sor['kulcs']), sor['mezo']

    def cellaertek(self, kulcs):
        tabla, i, mezo = kulcs
        return self.tablak.tabla(tabla).cella(i, mezo)

    def _ir(self, kulcs, ertek):
        tabla, i, mezo = kulcs
        self.eredeti.setdefault(kulcs, self.cellaertek(kulcs))
        self.tablak.tabla(tabla).ir(i, mezo, ertek)

    def _szakasz_hash(self, tabla, i):
        t = self.tablak.tabla(tabla)
        x = ' '.join(x for x in (t.cella(i, 'jel'), t.cella(i, 'szoveg')) if x)
        return hashlib.sha1(x.encode('utf-8')).hexdigest()

    def visszavonas_helye(self, azon):
        """(pozíció, a, b) a `csere` sor mai helye; ha későbbi élő sor átfedi, Hiba a visszavonandók nevével."""
        if azon not in self.sorok:
            raise Hiba('nincs ilyen csere-sor a naplóban: %s' % azon)
        sor, ck, _kivett = self.sorok[azon]
        if azon in self.visszavont:
            raise Hiba('%s: már vissza van vonva' % azon)
        if ALAKI.szabaly_neve(sor['tanuk']) is None:
            # az alaki sor az akkori cellaszövegből számolódott: a tartalmi alapja nem húzható ki alóla
            sorrend = list(self.sorok)
            rajta = [a for a in sorrend[sorrend.index(azon) + 1:] if self.sorok[a][1] == ck and a not in self.visszavont
                     and ALAKI.szabaly_neve(self.sorok[a][0]['tanuk']) is not None]
            if rajta:
                raise Hiba('%s: későbbi alaki sor épül a cellára; előbb vond vissza: %s' % (azon, ', '.join(rajta)))
        cella = self.cellak[ck]
        h = cella.hely(azon, len(sor['uj']))
        if h is None:
            akadalyok = {a for a, (_s, k, kiv) in self.sorok.items()
                         if a != azon and k == ck and a not in self.visszavont and any(d[0] == azon for d in kiv)}
            idx = [i for i, d in enumerate(cella.darabok) if d[0] == azon]
            if idx:
                akadalyok |= {d[0] for d in cella.darabok[idx[0]:idx[-1] + 1] if d[0] not in ('', azon)}
            raise Hiba('%s: későbbi sor átfedi; előbb vond vissza: %s'
                       % (azon, ', '.join(sorted(akadalyok)) or '(ismeretlen)'))
        return h

    def lep(self, sor):
        """Egy `csere` vagy `visszavonas` naplósor alkalmazása; visszaadja a belőle következő származtatott
        cellacseréket [{tabla, kulcs, mezo, pozicio, regi, uj, vonatkozik}] (már alkalmazva)."""
        ck = self.cellakulcs(sor)
        tabla, i, mezo = ck
        szotar = SZAKASZ_TABLAK.get(tabla)
        hash_elott = self._szakasz_hash(tabla, i) if szotar and mezo in HASH_MEZOK else None
        szoveg = self.cellaertek(ck)
        p, regi, uj = int(sor['pozicio']), sor['regi'], sor['uj']
        if regi == uj:
            raise Hiba('%s: a régi és az új azonos' % sor['azon'])
        if p > len(szoveg) or szoveg[p:p + len(regi)] != regi:
            raise Hiba('%s: a %d. karakternél nem a `regi` áll (%s %s %s)'
                       % (sor['azon'], p, tabla, sor['kulcs'], mezo))
        szabaly = ALAKI.szabaly_neve(sor['tanuk']) if sor['fajta'] == 'csere' else None
        if szabaly is not None and (szabaly not in ALAKI.SZABALYOK or not ALAKI.hatokorben(sor)
                                    or not ALAKI.szabaly_szerint(szabaly, szoveg, p, regi, uj)):
            raise Hiba('%s: a csere nem az `%s` alaki szabály eredménye' % (sor['azon'], szabaly))
        tortenet = None
        if hash_elott is not None:
            tortenet = self._szakasz_tortenet(sor['lanc'], tabla, i, szotar)
        cella = self.cellak.get(ck)
        if cella is None:
            cella = self.cellak[ck] = Cella(len(szoveg))
        if sor['fajta'] == 'csere':
            if not regi:
                raise Hiba('%s: üres `regi`' % sor['azon'])
            if sor['azon'] in self.sorok:
                raise Hiba('ismételt sorazonosító: %s' % sor['azon'])
            kivett = cella.csere(p, len(regi), len(uj), sor['azon'])
            self.sorok[sor['azon']] = (sor, ck, kivett)
        elif sor['fajta'] == 'visszavonas':
            x = self.sorok.get(sor['vonatkozik'])
            if x is None or x[1] != ck or x[0]['lanc'] != sor['lanc']:
                raise Hiba('%s: a visszavonás nem ugyanarra a cellára és láncra mutat' % sor['azon'])
            q, a, b = self.visszavonas_helye(sor['vonatkozik'])
            if (q, x[0]['uj'], x[0]['regi']) != (p, regi, uj):
                raise Hiba('%s: a visszavonás nem a %s fordítottja' % (sor['azon'], sor['vonatkozik']))
            cella.darabok[a:b] = x[2]
            self.visszavont.add(sor['vonatkozik'])
        else:
            raise Hiba('%s: ismeretlen fajta: %s' % (sor['azon'], sor['fajta']))
        self._ir(ck, szoveg[:p] + uj + szoveg[p + len(regi):])
        if tortenet is None:
            return []
        tortenet['sorok'].append(sor)
        return self._hash_kovet(sor, tortenet, i, hash_elott)

    def _szakasz_tortenet(self, lanc, tabla, i, szotar):
        """A szakasz története ebben a láncban; az első érintéskor rögzíti a kiinduló cellákat és fordítás-hasheket."""
        kulcs = (lanc, tabla, i)
        if kulcs not in self.tortenet:
            t = self.tablak.tabla(tabla)
            f = self.tablak.tabla(FORDITASOK)
            sorok = f.keres_mind({'szotar': szotar, 'strong': t.cella(i, 'strong'),
                                  'jelentes_szam': 'sz' + t.cella(i, 'sorszam')})
            self.tortenet[kulcs] = {'alap': {m: t.cella(i, m) for m in HASH_MEZOK},
                                    'hash': {j: f.cella(j, 'forras_hash') for j in sorok}, 'sorok': []}
        return self.tortenet[kulcs]

    def elo_lancolat(self, lanc, tabla, i):
        """[(hash előtte, hash utána)] a lánc ÉLŐ cseréire, a visszavontak nélkül számolt szakaszszövegen: az adott
        sorig minden lejátszva, a még vissza nem vont halott sorok fordított rendben visszavonva."""
        t = self.tortenet[(lanc, tabla, i)]
        cellak = {m: Cella(len(t['alap'][m])) for m in HASH_MEZOK}
        szovegek = {m: {'': t['alap'][m]} for m in HASH_MEZOK}
        kivett, halott, lancolat = {}, [], []

        def kep_hash():
            darabok = {m: list(cellak[m].darabok) for m in HASH_MEZOK}
            for azon in reversed(halott):
                m, regiek, hossz = kivett[azon]
                masolat = Cella(0)
                masolat.darabok = darabok[m]
                h = masolat.hely(azon, hossz)
                if h is None:
                    raise Hiba('%s: a visszavont sor az élő szövegből nem emelhető ki' % azon)
                darabok[m][h[1]:h[2]] = regiek
            x = {m: ''.join(szovegek[m][u][o:o + n] for u, o, n in darabok[m]) for m in HASH_MEZOK}
            return hashlib.sha1(' '.join(v for v in (x['jel'], x['szoveg']) if v).encode('utf-8')).hexdigest()

        for s in t['sorok']:
            if s['fajta'] == 'csere':
                azon, m = s['azon'], s['mezo']
                el = azon not in self.visszavont
                elotte = kep_hash() if el else None
                szovegek[m][azon] = s['uj']
                kivett[azon] = (m, cellak[m].csere(int(s['pozicio']), len(s['regi']), len(s['uj']), azon), len(s['uj']))
                if el:
                    lancolat.append((elotte, kep_hash()))
                else:
                    halott.append(azon)
            else:
                m, regiek, hossz = kivett[s['vonatkozik']]
                _q, a, b = cellak[m].hely(s['vonatkozik'], hossz)
                cellak[m].darabok[a:b] = regiek
                halott.remove(s['vonatkozik'])
        return lancolat

    def _hash_kovet(self, sor, tortenet, i, hash_elott):
        tabla = sor['tabla']
        hash_utan = self._szakasz_hash(tabla, i)
        f = self.tablak.tabla(FORDITASOK)
        celok = []                                  # (fordítássor, a cél-hash)
        if sor['fajta'] == 'csere':
            if hash_utan == hash_elott:
                return []
            for j in tortenet['hash']:
                if f.cella(j, 'forras_hash') == hash_elott:
                    celok.append((j, hash_utan))
                else:
                    self.hash_kimaradt.append((tabla, i, j))
        else:
            # visszavonás: a hash az, ami a kiindulásból csak az élő cseréket sorban alkalmazva állna elő
            lancolat = self.elo_lancolat(sor['lanc'], tabla, i)
            for j, cel in tortenet['hash'].items():
                for elotte, utana in lancolat:
                    if cel == elotte:
                        cel = utana
                if cel != hash_utan:
                    self.hash_kimaradt.append((tabla, i, j))
                celok.append((j, cel))
        ki = []
        for j, cel in celok:
            regi = f.cella(j, 'forras_hash')
            if regi == cel:
                continue
            kulcs_szoveg = '|'.join('%s=%s' % (o, f.cella(j, o))
                                    for o in ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo'))
            if f.keres(kulcs_szoveg) != j:
                raise Hiba('%s: a származtatott sor kulcsa nem egyértelmű: %s' % (FORDITASOK, kulcs_szoveg))
            self._ir((FORDITASOK, j, 'forras_hash'), cel)
            ki.append({'tabla': FORDITASOK, 'kulcs': kulcs_szoveg, 'mezo': 'forras_hash', 'pozicio': '0',
                       'regi': regi, 'uj': cel, 'vonatkozik': sor['azon']})
        return ki

    def elavult_hashek(self):
        """A nem követett fordítássorok, amelyek hash-e a VÉGÁLLAPOTBAN sem a szakaszé (a javítóréteg beolvasztása után a
        régi, javított szövegre készült hash már egyezik: az nem hiba)."""
        f = self.tablak.tabla(FORDITASOK)
        return sorted({x for x in self.hash_kimaradt if f.cella(x[2], 'forras_hash') != self._szakasz_hash(x[0], x[1])})

    def sajat_eredmenyen(self, ck, p, sor):
        """Az az élő naplósor, amely ugyanez a csere, és amelynek a beírt szövegére esne a [p, p+len(regi)) rész; None,
        ha nincs. Kétszer beadott csere-fájlnál (`regi` az `uj` része) ez kettőzné a szöveget."""
        cella = self.cellak.get(ck)
        poz, veg = 0, p + len(sor['regi'])
        for azon, _o, n in (cella.darabok if cella else ()):
            if azon and poz <= p and veg <= poz + n:
                x = self.sorok[azon][0]
                if (x['regi'], x['uj']) == (sor['regi'], sor['uj']):
                    return azon
            poz += n
        return None

    def valtozott_cellak(self):
        return [k for k, v in self.eredeti.items() if self.cellaertek(k) != v]


# ---------------------------------------------------------------------------
# Csere-bemenet, napló, visszajátszás
# ---------------------------------------------------------------------------
def tsv_sorok(bajtok, oszlopok, nev, zaro=()):
    """A `#` elősorok és az üres sorok nélküli adatsorok [dict]; pontos fejléc és mezőszám, különben Hiba. A `zaro`
    oszlopok a fejléc végén elhagyhatók."""
    try:
        sorok = [x.rstrip('\r') for x in bajtok.decode('utf-8-sig').split('\n')]
    except UnicodeDecodeError as e:
        raise Hiba('%s: nem UTF-8: %s' % (nev, e))
    i = 0
    while i < len(sorok) and (not sorok[i] or sorok[i].startswith('#')):
        i += 1
    fej = tuple(sorok[i].split('\t')) if i < len(sorok) else ()
    if zaro and fej == oszlopok + zaro:
        oszlopok = fej
    if fej != oszlopok:
        raise Hiba('%s: a fejléc nem: %s' % (nev, ', '.join(oszlopok)))
    ki = []
    for n, s in enumerate(sorok[i + 1:], i + 2):
        if not s:
            continue
        m = s.split('\t')
        if len(m) != len(oszlopok):
            raise Hiba('%s %d. sor: %d mező (%d kell)' % (nev, n, len(m), len(oszlopok)))
        r = dict(zip(oszlopok, m))
        r['_sor'] = n
        ki.append(r)
    return ki


def csere_ellenoriz(r, nev):
    """Egy csere-sor alaki ellenőrzése (a tanúkapun kívül)."""
    hely = '%s %s. sor' % (nev, r.get('_sor', '?'))
    for o in ('regi', 'uj'):
        if '\r' in r[o] or '\n' in r[o] or '\t' in r[o]:
            raise Hiba('%s: tab vagy sortörés a `%s` mezőben' % (hely, o))
    if '\r' in r['tanuk'] or '\r' in r['indok']:
        raise Hiba('%s: sortörés a `tanuk` vagy `indok` mezőben' % hely)
    if not r['regi']:
        raise Hiba('%s: üres `regi` (beszúrás csak környezettel)' % hely)
    if r['regi'] == r['uj']:
        raise Hiba('%s: a `regi` és az `uj` azonos' % hely)
    m = _ELOF_RX.fullmatch(r['elofordulas'])
    if not m or not 1 <= int(m.group(1)) <= int(m.group(2)):
        raise Hiba('%s: hibás `elofordulas` (k/n): %r' % (hely, r['elofordulas']))
    if not r['indok'].strip():
        raise Hiba('%s: üres `indok`' % hely)
    if not _PROV_RX.match(r['proveniencia']):
        raise Hiba('%s: a `proveniencia` `manual` vagy `scope=…` legyen' % hely)
    tabla_csalad(r['tabla'], r['kulcs'])
    kulcs_bont(r['kulcs'])


def elofordulasok(szoveg, resz):
    """A `resz` átfedő előfordulásainak kezdőpozíciói."""
    ki, p = [], szoveg.find(resz)
    while p >= 0:
        ki.append(p)
        p = szoveg.find(resz, p + 1)
    return ki


def _most():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')


def _szarmaztatott_sor(azon, lanc, d):
    s = dict(d)
    s.update(azon=azon, lanc=lanc, fajta='szarmaztatott', ok='szarmaztatott', tanuk='',
             indok='a szakasz forras_hash-ének újraszámolása',
             proveniencia='scope=%s | forras=eszkozok/beolvaszto/beolvaszt.py (SHA-1) | ts=%s'
             % (d['kulcs'].replace(' | ', ' '), _most()))
    return s


def azonosito(lanc, n):
    return '%s-%05d' % (lanc, n)


def cserek_alkalmazasa(allapot, cserek, lanc, kezdo, jegyzek=None, kapu=True, nev='csere'):
    """A cserék sorban. -> (új naplósorok, [(csere-sor, ok-szöveg)] elutasítottak). `kapu=False` csak a próbamódé."""
    if kapu and jegyzek is None:
        raise Hiba('a tanúkapuhoz jegyzék kell')
    uj_sorok, elutasitott = [], []
    for r in cserek:
        csere_ellenoriz(r, nev)
    for r in cserek:
        if kapu:
            jo, ok = tanu_itelet(r, jegyzek, allapot.tablak.gyoker)
            if not jo:
                elutasitott.append((r, ok))
                continue
        hely = '%s %s. sor' % (nev, r.get('_sor', '?'))
        try:
            ck = allapot.cellakulcs(r)
            szoveg = allapot.cellaertek(ck)
            k, n = map(int, _ELOF_RX.fullmatch(r['elofordulas']).groups())
            pozik = elofordulasok(szoveg, r['regi'])
            if len(pozik) != n:
                raise Hiba('a `regi` %d-szer áll a cellában, nem %d-szer%s' % (
                    len(pozik), n, ' (lehet, hogy egy korábbi elutasított sorra épül)' if elutasitott else ''))
            mar = allapot.sajat_eredmenyen(ck, pozik[k - 1], r)
            if mar:
                raise Hiba('ez a csere már be van írva (%s); kétszer beadva kettőzné a szöveget' % mar)
            szabaly = ALAKI.szabaly_neve(r.get('tanuk') or '')
            if kapu and szabaly is not None and not ALAKI.szabaly_szerint(szabaly, szoveg, pozik[k - 1], r['regi'], r['uj']):
                elutasitott.append((r, 'alaki_nem_szabaly: a csere nem a(z) %s szabály eredménye; tartalmi cseréhez két tanú '
                                       'kell' % szabaly))
                continue
            sor = {o: r.get(o, '') for o in ('tabla', 'kulcs', 'mezo', 'regi', 'uj', 'ok', 'tanuk', 'indok',
                                             'proveniencia')}
            sor.update(azon=azonosito(lanc, kezdo + len(uj_sorok)), lanc=lanc, fajta='csere',
                       pozicio=str(pozik[k - 1]), vonatkozik='')
            szarm = allapot.lep(sor)
        except Hiba as e:
            raise Hiba('%s: %s' % (hely, e))
        uj_sorok.append(sor)
        for d in szarm:
            uj_sorok.append(_szarmaztatott_sor(azonosito(lanc, kezdo + len(uj_sorok)), lanc, d))
    return uj_sorok, elutasitott


def visszavonas_sorok(allapot, x, n, indok):
    """A `x` csere-sor visszavonása (`visszavonas` sor és a származtatottai), az állapoton alkalmazva."""
    lanc = x['lanc']
    pozicio = allapot.visszavonas_helye(x['azon'])[0]
    sor = {o: x[o] for o in ('tabla', 'kulcs', 'mezo', 'ok')}
    sor.update(azon=azonosito(lanc, n), lanc=lanc, fajta='visszavonas', pozicio=str(pozicio), regi=x['uj'],
               uj=x['regi'], tanuk='', indok=indok, proveniencia='manual', vonatkozik=x['azon'])
    ki = [sor]
    for d in allapot.lep(sor):
        ki.append(_szarmaztatott_sor(azonosito(lanc, n + len(ki)), lanc, d))
    return ki


class Naplo:
    def __init__(self, lanc, alap, sorok, bajtok):
        self.lanc, self.alap, self.sorok, self.bajtok = lanc, alap, sorok, bajtok

    @classmethod
    def uj(cls, lanc, alap):
        fej = '%s | lanc=%s | alap=%s | fogyasztó nem olvassa\n%s\n' % (NAPLO_CIM, lanc, alap,
                                                                        '\t'.join(NAPLO_OSZLOPOK))
        return cls(lanc, alap, [], fej.encode('utf-8'))

    @classmethod
    def ertelmez(cls, bajtok, nev):
        elso = bajtok.split(b'\n', 1)[0].decode('utf-8', errors='replace').rstrip('\r')
        mezok = dict(x.split('=', 1) for x in elso.split(' | ')[1:] if '=' in x)
        lanc, alap = mezok.get('lanc', ''), mezok.get('alap', '')
        if not elso.startswith(NAPLO_CIM) or not _LANC_RX.fullmatch(lanc) or not _SHA_RX.fullmatch(alap):
            raise Hiba('%s: nem beolvasztási napló (hibás első sor)' % nev)
        sorok = tsv_sorok(bajtok, NAPLO_OSZLOPOK, nev)
        for n, s in enumerate(sorok, 1):
            del s['_sor']
            if s['azon'] != azonosito(lanc, n) or s['lanc'] != lanc or \
                    s['fajta'] not in ('csere', 'visszavonas', 'szarmaztatott') or not s['pozicio'].isdigit():
                raise Hiba('%s: a %d. naplósor hibás (%s)' % (nev, n, s['azon']))
        return cls(lanc, alap, sorok, bajtok)

    @classmethod
    def olvas(cls, ut):
        bajtok = fajl_bajtok(ut)
        if bajtok is None:
            raise Hiba('nincs ilyen napló: %s' % ut)
        return cls.ertelmez(bajtok, os.path.basename(ut))

    def bovitve(self, uj_sorok):
        eol = '\r\n' if b'\r\n' in self.bajtok else '\n'
        b = self.bajtok
        if not b.endswith(b'\n'):
            b += eol.encode('ascii')
        b += ''.join('\t'.join(s[o] for o in NAPLO_OSZLOPOK) + eol for s in uj_sorok).encode('utf-8')
        return Naplo(self.lanc, self.alap, self.sorok + [{o: s[o] for o in NAPLO_OSZLOPOK} for s in uj_sorok], b)

    def tablak(self):
        return {s['tabla'] for s in self.sorok}


def visszajatssz(allapot, sorok):
    """A naplósorok lejátszása; a származtatott sorok újraszámolva, pontos egyezéssel. Eltérésnél Hiba."""
    i = 0
    while i < len(sorok):
        s = sorok[i]
        if s['fajta'] == 'szarmaztatott':
            raise Hiba('%s: származtatott sor kiváltó nélkül (vagy fölös)' % s['azon'])
        vart = allapot.lep(s)
        for j, d in enumerate(vart, 1):
            x = sorok[i + j] if i + j < len(sorok) else None
            if x is None or x['fajta'] != 'szarmaztatott' or any(
                    x[o] != d[o] for o in ('tabla', 'kulcs', 'mezo', 'pozicio', 'regi', 'uj', 'vonatkozik')):
                raise Hiba('%s: a várt származtatott sor hiányzik vagy eltér (%s)' % (s['azon'], d['kulcs']))
        i += 1 + len(vart)
    return allapot


# ---------------------------------------------------------------------------
# Eredmény és írás
# ---------------------------------------------------------------------------
class ProbaEredmeny:
    """Próbamódú (tanúkapu nélküli) eredmény: nem írható ki."""

    def __init__(self, allapot, sorok):
        self.allapot, self.sorok = allapot, sorok


class Eredmeny:
    """Tanúkapun átment, kiírható eredmény: `fajlok` = {abszolút út: (régi bájtok vagy None, új bájtok)}."""

    def __init__(self, gyoker, naplo_ut, regi_naplo, uj_naplo, uj_sorok, fajlok, tabla_utak, elutasitott,
                 hash_kimaradt, valtozott):
        self.gyoker, self.naplo_ut, self.regi_naplo, self.uj_naplo = gyoker, naplo_ut, regi_naplo, uj_naplo
        self.uj_sorok, self.fajlok, self.tabla_utak = uj_sorok, fajlok, tabla_utak
        self.elutasitott, self.hash_kimaradt, self.valtozott = elutasitott, hash_kimaradt, valtozott


def alkalmaz(tablak, cserek, lanc='proba', proba=False, jegyzek=None):
    """A cserék alkalmazása a memóriában. `proba=True`: tanúkapu nélkül, `ProbaEredmeny` (nem írható ki)."""
    allapot = Allapot(tablak)
    sorok, elut = cserek_alkalmazasa(allapot, cserek, lanc, 1, jegyzek, kapu=not proba)
    if proba:
        return ProbaEredmeny(allapot, sorok)
    return allapot, sorok, elut


def ellenoriz_eredmeny(e):
    """A kiírás előtti ellenőrzés: az új csere-sorok tanúkapuja és a teljes napló visszajátszása az alapból."""
    if type(e) is not Eredmeny:
        raise Hiba('próbamódú vagy idegen eredmény nem írható ki')
    naplo_abs = os.path.abspath(e.naplo_ut)
    for ut in e.fajlok:
        if ut != naplo_abs and ut not in e.tabla_utak and not e.fajlok[ut][1].startswith(ELUT_CIM.encode('utf-8')):
            raise Hiba('váratlan célfájl: %s' % ut)
    if e.uj_naplo is None:
        if e.uj_sorok or e.tabla_utak or naplo_abs in e.fajlok:
            raise Hiba('napló nélkül tábla nem írható')
        return
    jegyzek = Jegyzek.betolt(e.gyoker)
    for s in e.uj_sorok:
        if s['fajta'] == 'csere':
            jo, ok = tanu_itelet(s, jegyzek, e.gyoker)
            if not jo:
                raise Hiba('%s: a tanúkapun nem megy át (%s)' % (s['azon'], ok))
        elif s['fajta'] not in ('visszavonas', 'szarmaztatott'):
            raise Hiba('ismeretlen fajta: %s' % s['fajta'])
    uj = Naplo.ertelmez(e.uj_naplo.bajtok, 'új napló')
    elozo = e.regi_naplo
    if not uj.bajtok.startswith(elozo.bajtok) or uj.alap != elozo.alap \
            or uj.sorok[:len(elozo.sorok)] != elozo.sorok \
            or uj.sorok[len(elozo.sorok):] != [{o: s[o] for o in NAPLO_OSZLOPOK} for s in e.uj_sorok] \
            or e.fajlok.get(naplo_abs, (None, None))[1] != uj.bajtok:
        raise Hiba('a napló csak bővülhet')
    alap_ellenoriz(e.gyoker, uj.alap)
    a = visszajatssz(Allapot(Tablak(e.gyoker, git_olvaso(e.gyoker, uj.alap))), uj.sorok)
    t = Tablak(e.gyoker)
    for ut, rel in e.tabla_utak.items():
        if rel not in uj.tablak() or ut != os.path.abspath(t.ut(rel)):
            raise Hiba('a naplóban nem szereplő tábla nem írható: %s' % rel)
    for rel in osszevetendo(uj.tablak()):
        ut = os.path.abspath(t.ut(rel))
        bajtok = e.fajlok[ut][1] if ut in e.fajlok else fajl_bajtok(ut)
        elteres = elso_elteres(a.tablak.tabla(rel).bajtok(), bajtok or b'')
        if elteres:
            raise Hiba('%s: a visszajátszás nem egyezik az előállított táblával (%s)' % (rel, elteres))


def _atomikus_iras(fajlok):
    """Minden fájl ideiglenes példánya elkészül, utána `os.replace`; hibánál a már cseréltek visszaállnak."""
    for ut, (regi, _uj) in fajlok.items():
        if fajl_bajtok(ut) != regi:
            raise Hiba('a fájl közben megváltozott: %s' % ut)
    ideiglenes, uj_mappak = {}, []
    siker = False
    try:
        for ut, (regi, uj) in fajlok.items():
            mappa = os.path.dirname(ut) or '.'
            hianyzo = []
            while not os.path.isdir(mappa):
                hianyzo.append(mappa)
                mappa = os.path.dirname(mappa)
            for m in reversed(hianyzo):
                os.mkdir(m)
                uj_mappak.append(m)
            fd, tmp = tempfile.mkstemp(dir=os.path.dirname(ut) or '.', prefix='.beolvaszt-', suffix='.tmp')
            ideiglenes[ut] = tmp
            with os.fdopen(fd, 'wb') as f:
                f.write(uj)
            os.chmod(tmp, stat.S_IMODE(os.stat(ut).st_mode) if regi is not None else 0o644)
        kesz = []
        try:
            for ut, tmp in ideiglenes.items():
                os.replace(tmp, ut)
                kesz.append(ut)
        except BaseException:
            for ut in kesz:
                regi = fajlok[ut][0]
                if regi is None:
                    os.remove(ut)
                else:
                    with open(ut, 'wb') as f:
                        f.write(regi)
            raise
        siker = True
    finally:
        for tmp in ideiglenes.values():
            if os.path.exists(tmp):
                os.remove(tmp)
        if not siker:
            for m in reversed(uj_mappak):
                try:
                    os.rmdir(m)
                except OSError:
                    pass


def iras(eredmeny):
    ellenoriz_eredmeny(eredmeny)
    _atomikus_iras(eredmeny.fajlok)


def _azonos_ut(a, b):
    return os.path.normcase(os.path.abspath(a)) == os.path.normcase(os.path.abspath(b))


def _elutasitott_bajtok(elutasitott):
    ki = ['%s | az `okkod` a tanúkapu oka; javítás után újra beadható' % ELUT_CIM,
          '\t'.join(CSERE_OSZLOPOK + ('okkod',))]
    for r, ok in elutasitott:
        ki.append('\t'.join([r[o] for o in CSERE_OSZLOPOK] + [' '.join(ok.split())]))
    return ('\n'.join(ki) + '\n').encode('utf-8')


def _eredmeny_epit(gyoker, naplo_ut, regi_naplo, allapot, uj_sorok, elutasitott, elutasitott_ut, munka):
    """A memóriában előállított állapotból a kiírandó fájlok (a munkafa bájtjain csak a változott cellák)."""
    erintett = collections.defaultdict(list)
    for tabla, i, mezo in allapot.valtozott_cellak():
        erintett[tabla].append((i, mezo))
    fajlok, tabla_utak = {}, {}
    for rel, cellak in erintett.items():
        t = munka.tabla(rel)
        for i, mezo in cellak:
            t.ir(i, mezo, allapot.tablak.tabla(rel).cella(i, mezo))
        ut = os.path.abspath(munka.ut(rel))
        regi = fajl_bajtok(ut)
        if t.bajtok() != regi:
            fajlok[ut] = (regi, t.bajtok())
            tabla_utak[ut] = rel
    uj_naplo = None
    if uj_sorok:
        uj_naplo = regi_naplo.bovitve(uj_sorok)
        fajlok[os.path.abspath(naplo_ut)] = (fajl_bajtok(naplo_ut), uj_naplo.bajtok)
    if elutasitott_ut and elutasitott:
        ut = os.path.abspath(elutasitott_ut)
        regi = fajl_bajtok(ut)
        if any(_azonos_ut(ut, x) for x in fajlok) or _azonos_ut(ut, naplo_ut) or \
                (regi is not None and not regi.decode('utf-8', errors='replace').startswith(ELUT_CIM)):
            raise Hiba('az --elutasitott célja nem írható felül: %s' % elutasitott_ut)
        fajlok[ut] = (regi, _elutasitott_bajtok(elutasitott))
    return Eredmeny(gyoker, naplo_ut, regi_naplo, uj_naplo, uj_sorok, fajlok, tabla_utak, elutasitott,
                    allapot.elavult_hashek() if allapot.hash_kimaradt else [], len(allapot.valtozott_cellak()))


def _alapbol(gyoker, naplo, tablak_nevei):
    """(a napló visszajátszott állapota, a munkafa táblái); a munkafa egyezését ellenőrzi."""
    alap_ellenoriz(gyoker, naplo.alap)
    allapot = visszajatssz(Allapot(Tablak(gyoker, git_olvaso(gyoker, naplo.alap))), naplo.sorok)
    munka = Tablak(gyoker)
    egyezik_vagy_hiba(allapot.tablak, munka, osszevetendo(tablak_nevei | naplo.tablak()))
    allapot.eredeti = {}
    allapot.hash_kimaradt = []
    return allapot, munka


def naplo_alapertelmezett(gyoker, lanc):
    return os.path.join(gyoker, *NAPLO_MAPPA.split('/'), lanc, 'naplo.tsv')


def _csere_azonossag(s):
    return s['tabla'], tuple(sorted(kulcs_bont(s['kulcs']).items())), s['mezo'], s['regi'], s['uj']


def mar_beirt(gyoker, naplo, naplo_ut):
    """{csere-azonosság: azon} minden élő cserére, ebben a naplóban és a többi lánc szabványos helyű naplójában."""
    ki = {}
    tobbi = glob.glob(os.path.join(glob.escape(gyoker), *NAPLO_MAPPA.split('/'), '*', 'naplo.tsv'))
    for n in [naplo] + [Naplo.olvas(u) for u in sorted(tobbi) if not _azonos_ut(u, naplo_ut)]:
        halott = {s['vonatkozik'] for s in n.sorok if s['fajta'] == 'visszavonas'}
        for s in n.sorok:
            if s['fajta'] == 'csere' and s['azon'] not in halott:
                ki[_csere_azonossag(s)] = s['azon']
    return ki


def beolvaszt_keszit(gyoker, csere_ut, lanc, naplo_ut=None, alap=None, elutasitott_ut=None):
    if not _LANC_RX.fullmatch(lanc):
        raise Hiba('hibás láncnév: %r' % lanc)
    naplo_ut = naplo_ut or naplo_alapertelmezett(gyoker, lanc)
    bajtok = fajl_bajtok(csere_ut)
    if bajtok is None:
        raise Hiba('nincs ilyen csere-fájl: %s' % csere_ut)
    cserek = tsv_sorok(bajtok, CSERE_OSZLOPOK, os.path.basename(csere_ut), zaro=('okkod',))
    if not cserek:
        raise Hiba('üres csere-fájl')
    for r in cserek:
        csere_ellenoriz(r, os.path.basename(csere_ut))
    if _azonos_ut(csere_ut, naplo_ut):
        raise Hiba('a napló nem lehet a csere-fájl')
    jegyzek = Jegyzek.betolt(gyoker)
    if fajl_bajtok(naplo_ut) is not None:
        naplo = Naplo.olvas(naplo_ut)
        if naplo.lanc != lanc:
            raise Hiba('a napló lánca %s, nem %s' % (naplo.lanc, lanc))
        if alap and commit_sha(gyoker, alap) != naplo.alap:
            raise Hiba('az --alap eltér a meglévő napló alapjától (%s)' % naplo.alap)
    else:
        naplo = Naplo.uj(lanc, commit_sha(gyoker, alap or 'HEAD'))
    beirt = mar_beirt(gyoker, naplo, naplo_ut)
    for r in cserek:
        # alaki csere ismételhető: a szabály a már átírt helyre nem ad szerkesztést, kettőzni nem tud
        if ALAKI.szabaly_neve(r['tanuk']) is None and _csere_azonossag(r) in beirt:
            raise Hiba('%s %s. sor: ez a csere már be van írva (%s). Ha a szöveg egy másik előfordulásáról van szó, a '
                       '`regi` és az `uj` hosszabb környezettel adandó meg' % (
                           os.path.basename(csere_ut), r['_sor'], beirt[_csere_azonossag(r)]))
    allapot, munka = _alapbol(gyoker, naplo, {r['tabla'] for r in cserek})
    uj_sorok, elutasitott = cserek_alkalmazasa(allapot, cserek, lanc, len(naplo.sorok) + 1, jegyzek,
                                              kapu=True, nev=os.path.basename(csere_ut))
    e = _eredmeny_epit(gyoker, naplo_ut, naplo, allapot, uj_sorok, elutasitott, elutasitott_ut, munka)
    ellenoriz_eredmeny(e)
    return e


def visszavon_keszit(gyoker, naplo_ut, azon, indok):
    if not indok.strip() or '\t' in indok or '\n' in indok or '\r' in indok:
        raise Hiba('az --indok nem lehet üres, és nem lehet benne tab vagy sortörés')
    naplo = Naplo.olvas(naplo_ut)
    x = next((s for s in naplo.sorok if s['azon'] == azon), None)
    if x is None:
        raise Hiba('nincs ilyen sor a naplóban: %s' % azon)
    if x['fajta'] != 'csere':
        raise Hiba('%s: csak `csere` sor vonható vissza (ez: %s)' % (azon, x['fajta']))
    allapot, munka = _alapbol(gyoker, naplo, {x['tabla']})
    uj_sorok = visszavonas_sorok(allapot, x, len(naplo.sorok) + 1, indok)
    e = _eredmeny_epit(gyoker, naplo_ut, naplo, allapot, uj_sorok, [], None, munka)
    ellenoriz_eredmeny(e)
    return e


def visszajatszas(gyoker, naplo_utak):
    """-> (napló-objektumok, állapot, az összevetett táblák); az alap commit táblái + a naplók sorban (időrendben
    adva) = a munkafa táblái, különben Hiba."""
    naplok = [Naplo.olvas(u) for u in naplo_utak]
    if len({n.lanc for n in naplok}) != len(naplok):
        raise Hiba('ugyanaz a lánc kétszer szerepel')
    for n in naplok:
        alap_ellenoriz(gyoker, n.alap)
    allapot = Allapot(Tablak(gyoker, git_olvaso(gyoker, naplok[0].alap)))
    for n in naplok:
        visszajatssz(allapot, n.sorok)
    nevek = sorted(osszevetendo(set().union(*(n.tablak() for n in naplok))))
    egyezik_vagy_hiba(allapot.tablak, Tablak(gyoker), nevek)
    return naplok, allapot, nevek


def utomeres(gyoker, naplo_utak):
    """-> (számok, hibák, az összevetett táblák). A tanúkapu csak az élő (vissza nem vont) cseréken fut."""
    hibak, szamok, nevek = [], collections.Counter(), []
    try:
        naplok, allapot, nevek = visszajatszas(gyoker, naplo_utak)
    except Hiba as e:
        hibak.append('visszajátszás: %s' % e)
        allapot = None
        try:
            naplok = [Naplo.olvas(u) for u in naplo_utak]
        except Hiba as e2:
            return szamok, hibak + [str(e2)], nevek
    jegyzek = Jegyzek.betolt(gyoker)
    for n in naplok:
        visszavontak = {s['vonatkozik'] for s in n.sorok if s['fajta'] == 'visszavonas'}
        for s in n.sorok:
            szamok[s['fajta']] += 1
            if s['fajta'] != 'csere':
                continue
            szamok['alaki'] += int(ALAKI.szabaly_neve(s['tanuk']) is not None)
            if s['azon'] in visszavontak:
                szamok['visszavont_csere'] += 1
                continue
            try:
                jo, ok = tanu_itelet(s, jegyzek, gyoker)
            except Hiba as e:
                jo, ok = False, 'alak_hibas: %s' % e
            if not jo:
                szamok['tanu_bukott'] += 1
                if okkod(ok) == 'ellentmondo':
                    szamok['ellentmondas'] += 1
                hibak.append('%s: tanúkapu: %s' % (s['azon'], ok))
    if allapot is not None:
        szamok['valtozott_cella'] = len(allapot.valtozott_cellak())
    return szamok, hibak, nevek


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def _kiir_eredmeny(e, ir):
    fajtak = collections.Counter(s['fajta'] for s in e.uj_sorok)
    okok = collections.Counter(okkod(ok) for _r, ok in e.elutasitott)
    print('csere: %d, visszavonás: %d, származtatott: %d, változott cella: %d, elutasított: %d'
          % (fajtak['csere'], fajtak['visszavonas'], fajtak['szarmaztatott'], e.valtozott, len(e.elutasitott)))
    if okok:
        print('elutasítás okai: %s' % ', '.join('%s=%d' % x for x in sorted(okok.items())))
        for r, ok in e.elutasitott[:20]:
            print('  %s. sor: %s' % (r['_sor'], ok))
    if e.hash_kimaradt:
        print('FIGYELEM: %d fordítássor `forras_hash`-e nem a mai szakaszé: vagy elavult a fordítás, vagy a '
              'javítóréteg sorai még nem mind olvadtak be.' % len(e.hash_kimaradt))
    if not ir:
        print('próba: semmi nem íródott')


def _parser():
    ap = argparse.ArgumentParser(description='Közös adat-beolvasztó.')
    al = ap.add_subparsers(dest='parancs', required=True)
    for nev in ('beolvaszt', 'visszavon', 'visszajatszas', 'utomeres'):
        p = al.add_parser(nev, allow_abbrev=False)
        p.add_argument('--gyoker', default=GYOKER)
        if nev == 'beolvaszt':
            p.add_argument('csere')
            p.add_argument('--lanc', required=True)
            p.add_argument('--naplo')
            p.add_argument('--alap')
            p.add_argument('--elutasitott')
            p.add_argument('--ir', action='store_true')
        elif nev == 'visszavon':
            p.add_argument('naplo')
            p.add_argument('azon')
            p.add_argument('--indok', required=True)
            p.add_argument('--ir', action='store_true')
        else:
            p.add_argument('naplo', nargs='+')
    return ap


def main(argv=None):
    a = _parser().parse_args(argv)
    gyoker = os.path.abspath(a.gyoker)
    try:
        if a.parancs == 'beolvaszt':
            e = beolvaszt_keszit(gyoker, a.csere, a.lanc, a.naplo, a.alap, a.elutasitott)
            _kiir_eredmeny(e, a.ir)
            if e.elutasitott and not a.elutasitott:
                if a.ir:
                    print('MEGÁLL: elutasított sor van; semmi nem íródott (--elutasitott FÁJL a többi beírásához)')
                return 1
            if a.ir:
                iras(e)
                print('írva: %d fájl' % len(e.fajlok))
                if e.elutasitott:
                    print('az elutasított sorok nem mentek be (%s); a többi beíródott' % a.elutasitott)
            return 1 if e.elutasitott else 0
        if a.parancs == 'visszavon':
            e = visszavon_keszit(gyoker, a.naplo, a.azon, a.indok)
            _kiir_eredmeny(e, a.ir)
            if a.ir:
                iras(e)
                print('írva: %d fájl' % len(e.fajlok))
            return 0
        if a.parancs == 'visszajatszas':
            naplok, allapot, nevek = visszajatszas(gyoker, a.naplo)
            print('összevetett táblák: %s' % ', '.join(nevek))
            print('EGYEZIK: %d napló, %d sor, %d változott cella'
                  % (len(naplok), sum(len(n.sorok) for n in naplok), len(allapot.valtozott_cellak())))
            return 0
        szamok, hibak, nevek = utomeres(gyoker, a.naplo)
        print('összevetett táblák: %s' % (', '.join(nevek) or '- (a visszajátszás nem futott le)'))
        print('csere: %d, ebből visszavont: %d, alaki (tanú nélkül, szabályból): %d, visszavonás: %d, származtatott: %d, változott cella: %d, '
              'tanúkapun bukott: %d, tanú elleni ellentmondás: %d'
              % (szamok['csere'], szamok['visszavont_csere'], szamok['alaki'], szamok['visszavonas'], szamok['szarmaztatott'],
                 szamok['valtozott_cella'], szamok['tanu_bukott'], szamok['ellentmondas']))
        for h in hibak[:50]:
            print('HIBA', h)
        print('RENDBEN' if not hibak else 'HIBA: %d' % len(hibak))
        return 1 if hibak else 0
    except Hiba as e:
        print('HIBA: %s' % e, file=sys.stderr)
        print('semmi nem íródott', file=sys.stderr)
        return 1 if a.parancs == 'visszajatszas' else 2


if __name__ == '__main__':
    sys.exit(main())
