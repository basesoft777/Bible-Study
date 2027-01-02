#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lapgen_helyszam.py -- F282 (a #241 Z20 lépése; DT-F241y 1. lépés): a lapon látható, még élő hibahelyek gépi száma.

A kör valódi mércéje nem a gyors próba hibafajta-találata (az őr), hanem a Z19 friss olvasás helylistájának
(`naplok/F267_olvasoi_talalatok.tsv`, 294 hely) azon helyei, amelyek a mai lapon még látszanak. A szkript a helyeket a
három lap `TUDOMANYOS` nézetén dönti el: ÉL / JAVÍTVA / ELTŰNT, OK NEM IGAZOLT. A `kulso` alapú hely (nem a lapon látszik)
nem számít, a kimenetben külön sorban áll.

A döntés (helyenként)
    ÉL            az `idezet` normalizálva a lap látható szövegében áll (alapszabály). A normalizálás: HTML-megjegyzés és
                  -jelölés kiesik, a markdown-jelölés (`*`, `` ` ``, `|`, hivatkozás-cél) kiesik, az entitások feloldódnak,
                  a szóközök összevonódnak; a lábjegyzet- és jegyzetjelek maszkolva az idézetben és a lapon is (E2: `(a)`..`(z)`,
                  `[n]`, `<sup class="lj">`, `‹K1›`: a jel a szerkesztéssel csúszik, a hely élete nem azon múlik). Tartalék: a nyers
                  (csak szóköz-összevont, maszkolt) idézet a nyers lapban (a helylista a hibás jelölést magát is idézheti).
                  HELYTÁVÚ a számlálás (E5): egy csoport = (lap, kulcs, normalizált idézet); a csoportból annyi hely ÉL (a Z19-kori
                  sor szerint az első n egyedi sor), ahány előfordulása az idézetnek a mai lapon ugyanannak a kulcsnak a soraiban van
                  (a kulcs sorait a `<ID>_nyom.tsv` adja); a többi az eltűnt úton megy tovább. `-` kulcsú, vagy a mai nyomban nem
                  álló kulcsú hely LAPTÁVÚ (`ok`: laptávú).
    JAVÍTVA       az idézet eltűnt, és ez a MÉRT LAP saját állapotából igazolható (E6; egyik út elég):
                  minden osztály   a kulcs a mai nyomban már nem áll (a hely kulcsa eltűnt a lapról);
                  sablon         a kulcs a mai nyomban áll, de az idézet a soraiban nem: a kulcs mondata megváltozott;
                                 (opcionálisan, `--sablon-tabla`: a mai táblabeli mondat a Z19-koritól eltér);
                  indoklas_mezo, proza
                                 a mező Z19-kori szövege (a Z19 nyom azonos sor+kulcs sora) a mai lapon már nem áll
                                 (a mező forrása megváltozott);
                  adat           az `idezet:B<nn>` bemenet sha256-ja az olvasási naplóban eltér a Z19-koritól.
    ELTŰNT, OK NEM IGAZOLT  egyik út sem igazol; külön számot kap (nem_igazolt). A kapu a növekedését JELZÉSSEL listázza (nem HIBA).
Fajtánkénti felülírás: `FELTETELEK` (HF-azonosító vagy `idezet=<címke>` -> függvény). Két sor van. Az egyik az
`idezet=ezekben a versekben` (F282): a többes szám nem hiba, ha a kulcs minden ilyen sorában a „Miért” cella vagy a hivatkozott
jegyzet 1-nél több kizárt verset mond. A másik az `ISMETLODO`
gyűjtősor (HAMART 779: „összesen 56 hely”, 852: „összesen 31 hely”): az idézet nem szöveg, a minta (`baj`: `grep-minta: …`) a lapon
való ismétlődése dönt: ÉL, ha a minta a mai lapon legalább 2-szer áll; az `ok` a mai és a Z19-kori előfordulásszámot írja.

Forrásosztály (a helylista `kulcs` mezőjéből; az `osztaly`/`jelleg` csak a fajta azonosítására szolgál)
    adat           `idezet:B<nn>` (idézett adatszöveg: BDB, Károli stb.)
    indoklas_mezo  `proza:indoklas*` (a `jeloltek.tsv` indoklása a lapon, B04, pl. `proza:indoklas_kh`) és `proza:olvasoi_indoklas`
                   (az olvasói indoklás, B76)
    proza          egyéb `proza:<mező>`
    sablon         a kulcs a mai vagy a Z19-kori sablontáblában áll (az osztályozáshoz; a javítottságot a nyom igazolja)
    ismeretlen     minden más (`-` kulcs, nem sablontáblás kulcs)

Használat
    python eszkozok/lapgen_helyszam.py [--lapok DIR] [--general] [--ir] [--kapu] [--pr-torzs FILE]
    --lapok DIR       a gyors próba kimeneti könyvtára: DIR/lexikon/<ID>_TUDOMANYOS.md és <ID>_nyom.tsv (alap: ~/.pardes/gyors_proba;
                      `--general`-nál a munkafa saját könyvtára, `~/.pardes/helyszam/<munkafa>_<hash>`)
    --general         a három lapot maga generálja a gyors próbával (`lapgen_gyors_proba.py`) a `--lapok` könyvtárba, a régi lapok
                      törlése után; NEHÉZ FUTÁS (3 GB, gépsor kell: a push_elott.py teljes kapuja már sorban áll). A gyors próba
                      kilépési kódja itt nem számít, csak a lapok megléte.
    --z19-lapok DIR   a Z19-kori lap könyvtára (alap: ~/.pardes/f267_gyors): a prózamező és az adat előző állapota
    --z19-ref REF     a Z19-kori sablontábla git-hivatkozása (alap: 908ba9b7)
    --sablon-tabla F  OPCIONÁLIS: a sablonmondat összevetése a Z19-kori táblával (alapból nincs: a nyom igazol). Ha megadod, az
                      osztályozás is ezt a táblát használja (a futtató munkafa táblája nem biztos, hogy a lapot generált ágé!)
    --z19-sablon-tabla F, --helylista F, --tabla F
                      a bemenetek és a kimenet útja (alap: a repó fájljai; főleg a teszthez)
    --hianyzo-kihagy  ha a --lapok alatt nincs mind a három lap és nyom: kilépés 0 „KIHAGYVA” üzenettel (a push_elott.py gyors
                      próbája); nélküle hívási hiba (2): a teljes kapu a friss lapot kéri (előbb a gyors próba)
    --ir              az `adat/lapgen_helyszam.tsv` megírása (a meglévő `ok` cellák megmaradnak)
    --kapu            a mai szám a commitolt táblához mérve: laponként az `elo` nem nőhet. Növekedés HIBA (1), kivéve, ha a
                      munkafabeli tábla az érintett lap `osszes/osszes` sorának `ok` oszlopa jóváhagyást mond, a SZÁMHOZ KÖTVE (E4):
                      `jóváhagyta: DT1234 (lap jóváhagyott száma: N)`; ágon a helyőrzős `DT-F<nn><betű>` is jó. A jóváhagyás csak
                      addig érvényes, amíg az élő szám <= N; a szám nélküli alak nem érvényes; az `--ir` törli, ha az új szám N alá esik.
                      A `nem_igazolt` helyek számának növekedése JELZÉS (nem HIBA), helyenként egy sorral.
                      Fogyás átmegy, és kiírja, hogy `--ir` kell. A viszonyítási tábla a `--alap-ref` (alap: origin/main)
                      és a HEAD merge-base-ének `adat/lapgen_helyszam.tsv`-je (hiányában a munkafabeli).
    --alap-ref REF    a `--kapu` viszonyítási ága
    --alap-tabla FILE a `--kapu` viszonyítási táblája közvetlenül (teszthez)
    --pr-torzs FILE   a PR-törzs első sorából a `Mérce:` mezőt veti össze a laponkénti `elo` számmal.
                      Formátum, az első sor pontosan: `Mérce: hibahely T/H/I 12/34/5` (T=TEREMT-001, H=HAMART-001,
                      I=ISTENTISZT-001 `elo` száma, ebben a sorrendben). Eltérés vagy hiány: HIBA (1).
    --hely-tsv FILE   a helyenkénti döntés (konyvtar, lap, sor, kulcs, fajtak, sulyossag, osztaly, allapot, ok); `--hozzaad`:
                      a fájl végére (a fejléc csak egyszer)
    --cimke NAME      a `--hely-tsv` `konyvtar` oszlopa (alap: a --lapok könyvtár neve)

Kilépési kód: 0 rendben; 1 a kapu vagy a `--pr-torzs` bukott; 2 hívási vagy bemeneti hiba.
Kimenet (`--ir`: `adat/lapgen_helyszam.tsv`; különben stdout): első sora `# scope=… | forras=… | ts=…`, utána
`lap, forrasosztaly, sulyossag, elo, javitva, nem_igazolt, kulso, ok`; laponként az (osztály × S) sorok, az osztályonkénti
`osszes` sorok és a lap `osszes/osszes` sora; a végén az `OSSZES` pseudo-lap; a `kulso` helyek külön `kulso` sorokban.
"""
import argparse
import datetime
import hashlib
import html
import os
import re
import subprocess
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LAPOK = ('TEREMT-001', 'HAMART-001', 'ISTENTISZT-001')
LAP_BETU = {'TEREMT-001': 'T', 'HAMART-001': 'H', 'ISTENTISZT-001': 'I'}
OSZTALYOK = ('sablon', 'indoklas_mezo', 'proza', 'adat', 'ismeretlen')
SULYOK = ('S1', 'S2', 'S3', 'S4')
ALLAPOTOK = ('elo', 'javitva', 'nem_igazolt')
HELYLISTA = os.path.join(ROOT, 'naplok', 'F267_olvasoi_talalatok.tsv')
FAJTAK = os.path.join(ROOT, 'naplok', 'F267_hibafajtak.tsv')
SABLONTABLA = os.path.join(ROOT, 'adat', 'lapgen_sablonok.tsv')
TABLA = os.path.join(ROOT, 'adat', 'lapgen_helyszam.tsv')
TABLA_REL = 'adat/lapgen_helyszam.tsv'
ALAP_LAPOK = os.path.join('~', '.pardes', 'gyors_proba')
HELYSZAM_KIMENETEK = os.path.join('~', '.pardes', 'helyszam')
Z19_LAPOK = os.path.join('~', '.pardes', 'f267_gyors')
Z19_REF = '908ba9b7'
OSZLOPOK = ('lap', 'forrasosztaly', 'sulyossag', 'elo', 'javitva', 'nem_igazolt', 'kulso', 'ok')
HELY_OSZLOPOK = ('konyvtar', 'lap', 'sor', 'kulcs', 'fajtak', 'sulyossag', 'osztaly', 'allapot', 'ok')
# A jóváhagyás alakja az `ok` cellában: `jóváhagyta: DT1234 (lap jóváhagyott száma: 5)`; ágon a helyőrzős `DT-F282a` is jó. A jóváhagyás
# csak addig érvényes, amíg az élő szám <= a jóváhagyott szám; a szám nélküli (régi) alak nem érvényes.
JOVAHAGYAS_RX = re.compile(r'j[óo]v[áa]hagyta:\s*(DT(?:\d+|-F\d+[a-z]?))\s*\(\s*(?:lap )?j[óo]v[áa]hagyott sz[áa]ma:\s*(\d+)\s*\)')
MERCE_RX = re.compile(r'^Mérce:\s*hibahely\s+T/H/I\s+(\d+)/(\d+)/(\d+)\s*$')

# Fajtánkénti felülírás: {'HF..': függvény(hely, kontextus) -> 'elo' | 'javitva' | 'nem_igazolt' | None}, egy sor indokkal.
# A függvény az alapszabály helyett dönt, ha nem None-t ad. Üres: nincs fajta, amelynél az alapszabály gépileg igazolhatóan rosszat
# mondana (az F282 jelentés a gépileg el nem dönthető fajtákat külön listázza). Új sor csak az indokával együtt kerülhet ide.
FELTETELEK = {}


# ---------------------------------------------------------------------------------------------------------------------
# normalizálás
# ---------------------------------------------------------------------------------------------------------------------
def ws(szoveg):
    return re.sub(r'\s+', ' ', szoveg).strip()


# A lábjegyzet- és jegyzetjelek maszkja (E2): a jel a szerkesztéssel csúszik (`(o)` -> `(p)`), a hely élete nem a jelen múlik.
MASZK_RX = (
    re.compile(r'\(\s*[a-z]{1,2}\s*\)'),              # (a)..(z), (aa): jegyzetjel a cellában vagy a szövegben
    re.compile(r'\[\s*\d+\s*\]'),                      # [n]: lábjegyzetjel
    re.compile(r'‹\s*[A-Z]{1,2}\d+\s*›'),               # ‹K1›, ‹E2›: közös-proveniencia jel
)


def maszk(szoveg):
    for rx in MASZK_RX:
        szoveg = rx.sub('', szoveg)
    return ws(szoveg)


def latszo(szoveg):
    """A lap látható szövege: HTML-megjegyzés és -jelölés, markdown-jelölés ki, entitások fel, szóközök össze, NFC; a lábjegyzet- és
    jegyzetjelek maszkolva (`maszk`)."""
    s = re.sub(r'<!--.*?-->', '', szoveg, flags=re.S)
    s = re.sub(r'<sup class="lj".*?</sup>', '', s, flags=re.S)   # a lábjegyzetjel (a `[n]` a linkben áll)
    s = re.sub(r'<br\s*/?>', ' ', s, flags=re.I)
    s = re.sub(r'<[^>]*>', '', s)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'(?m)^\s*(?:#{1,6}\s+|>\s?)', '', s)
    s = re.sub(r'[*`|]', '', s)
    s = html.unescape(s)
    return unicodedata.normalize('NFC', maszk(ws(s)))


def nyers(szoveg):
    return unicodedata.normalize('NFC', maszk(ws(html.unescape(szoveg))))


# ---------------------------------------------------------------------------------------------------------------------
# beolvasás
# ---------------------------------------------------------------------------------------------------------------------
class BemenetHiba(Exception):
    pass


def olvas(ut):
    try:
        with open(ut, encoding='utf-8', newline='') as f:
            return f.read()
    except OSError as hiba:
        raise BemenetHiba('nem olvasható: %s (%s)' % (ut, hiba))


def tsv_be(szoveg):
    """[{oszlop: ertek}] a `#` sorokat kihagyva; az első nem megjegyzés sor a fejléc. Csak split('\\t')."""
    sorok = [s for s in szoveg.split('\n') if s.strip() and not s.startswith('#')]
    if not sorok:
        return []
    fej = sorok[0].split('\t')
    ki = []
    for s in sorok[1:]:
        cellak = s.split('\t')
        cellak += [''] * (len(fej) - len(cellak))
        ki.append(dict(zip(fej, cellak)))
    return ki


def helylista_be(ut=HELYLISTA):
    return tsv_be(olvas(ut))


def fajta_terkep(ut=FAJTAK):
    """{(kulcs, osztaly, jelleg): HF-azonosító} a fajták táblájából (forras = kulcs)."""
    ki = {}
    for s in tsv_be(olvas(ut)):
        ki[(s['forras'], s['osztaly'], s['jelleg'])] = s['hibafajta']
    return ki


def sablon_szovegek(szoveg):
    """{kulcs: mondat} a sablontábla szövegéből."""
    return {s['kulcs']: s['mondat'] for s in tsv_be(szoveg) if s.get('kulcs')}


def z19_sablon(ref=Z19_REF):
    r = subprocess.run(['git', 'show', '%s:adat/lapgen_sablonok.tsv' % ref], cwd=ROOT, capture_output=True)
    if r.returncode != 0:
        raise BemenetHiba('a Z19-kori sablontábla nem olvasható (git show %s:adat/lapgen_sablonok.tsv)' % ref)
    return sablon_szovegek(r.stdout.decode('utf-8'))


def nyom_be(ut):
    """[(sor, kulcs, szoveg)] a nyomfájl TUDOMANYOS `hely` sorai; None, ha nincs nyomfájl."""
    if not os.path.exists(ut):
        return None
    sorok = olvas(ut).split('\n')
    fej = sorok[0].split('\t')
    ix = {k: i for i, k in enumerate(fej)}
    ki = []
    for s in sorok[1:]:
        c = s.split('\t')
        if len(c) < len(fej) or c[ix['tipus']] != 'hely' or c[ix['nezet']] != 'TUDOMANYOS':
            continue
        ki.append((c[ix['sor']], c[ix['kulcs']], c[ix['szoveg']]))
    return ki


def naplo_be(ut):
    """{b_id: sha256} az olvasási naplóból; üres, ha nincs."""
    if not os.path.exists(ut):
        return {}
    return {s['b_id']: s['sha256'] for s in tsv_be(olvas(ut)) if s.get('b_id')}


class Lap:
    """Egy lap egy könyvtárból: látható és nyers szöveg, sorai, nyom (kulcs-halmaz, kulcsonként a sorok, (sor,kulcs)->szövegek),
    olvasási napló."""

    def __init__(self, konyvtar, azonosito):
        lex = os.path.join(os.path.expanduser(konyvtar), 'lexikon')
        md = olvas(os.path.join(lex, '%s_TUDOMANYOS.md' % azonosito))
        self.latszo = latszo(md)
        self.nyers = nyers(md)
        self.sorok = md.split('\n')
        nyom = nyom_be(os.path.join(lex, '%s_nyom.tsv' % azonosito))
        self.van_nyom = nyom is not None
        self.kulcsok = {k for _s, k, _t in nyom} if nyom else set()
        self.kulcs_sorok = {}
        self.mezok = {}
        for s, k, t in nyom or ():
            self.mezok.setdefault((s, k), []).append(t)
            if s.isdigit():
                self.kulcs_sorok.setdefault(k, set()).add(int(s))
        self.naplo = naplo_be(os.path.join(lex, '%s_olvasasi_naplo.tsv' % azonosito))
        self._sor_cache = {}

    def sor_latszo(self, n):
        """Az `n`-edik (1-től) sor látható szövege, (látszó, nyers) párban."""
        if n not in self._sor_cache:
            nyers_sor = self.sorok[n - 1] if 0 < n <= len(self.sorok) else ''
            self._sor_cache[n] = (latszo(nyers_sor), nyers(nyers_sor))
        return self._sor_cache[n]

    def kulcs_darab(self, kulcs, h):
        """Az idézet előfordulásainak száma a `kulcs` soraiban (E5: a hely „élő darabjai” a kulcs soraiban)."""
        q, n = latszo(h['idezet']), nyers(h['idezet'])
        ossz_l = ossz_n = 0
        for sor in self.kulcs_sorok.get(kulcs, ()):
            l, ny = self.sor_latszo(sor)
            ossz_l += l.count(q) if q else 0
            ossz_n += ny.count(n) if n else 0
        return ossz_l or ossz_n


# ---------------------------------------------------------------------------------------------------------------------
# osztályozás és döntés
# ---------------------------------------------------------------------------------------------------------------------
def forrasosztaly(kulcs, sablon_mai, sablon_z19):
    """A forrásosztály a `kulcs`-ból (a szabály táblája: a modul docstringje)."""
    if kulcs.startswith('idezet:'):
        return 'adat'
    if kulcs.startswith('proza:indoklas') or kulcs == 'proza:olvasoi_indoklas':
        return 'indoklas_mezo'
    if kulcs.startswith('proza:'):
        return 'proza'
    if kulcs in sablon_mai or kulcs in sablon_z19:
        return 'sablon'
    return 'ismeretlen'


def javitva_ok(h, osztaly, mai, z19, sablon_mai, sablon_z19, tabla_osszevet=False):
    """Az eltűnt idézet javítottságának igazolása: (igaz/hamis, indok). Egy út elég. Az igazolás a MÉRT LAP saját nyomából jön
    (E6): a sablonmondat összevetése a Z19-kori táblával csak `tabla_osszevet` esetén (az a futtató munkafa táblája, nem a lapot
    generált ágé)."""
    kulcs = h['kulcs']
    if kulcs in ('', '-'):
        return False, ''   # a helylistában nincs kulcs: a kulcsra épülő igazolás nem alkalmazható
    if mai.van_nyom and kulcs not in mai.kulcsok:
        return True, 'a kulcs nem áll a lapon (a mai nyomban nincs)'
    if osztaly == 'sablon':
        if mai.van_nyom and kulcs in mai.kulcsok:
            return True, 'a kulcs mondata megváltozott (a kulcs a mai nyomban áll, az idézet a soraiban nem)'
        if tabla_osszevet:
            if kulcs in sablon_mai and kulcs in sablon_z19 and sablon_mai[kulcs] != sablon_z19[kulcs]:
                return True, 'a sablonmondat megváltozott a Z19 óta (táblaösszevetés)'
            if kulcs not in sablon_mai:
                return True, 'a kulcs a megadott sablontáblában nincs'
    elif osztaly in ('proza', 'indoklas_mezo'):
        if z19 is not None:
            regi = [latszo(t) for t in z19.mezok.get((h['sor'], kulcs), ()) if t.strip()]
            if regi and not any(r and r in mai.latszo for r in regi):
                return True, 'a mező Z19-kori szövege a mai lapon nincs (a forrás megváltozott)'
    elif osztaly == 'adat':
        b = kulcs.split(':', 1)[1]
        if z19 is not None and b in z19.naplo and b in mai.naplo and z19.naplo[b] != mai.naplo[b]:
            return True, 'a %s bemenet sha256-ja megváltozott a Z19 óta' % b
    return False, ''


def minta_darab(lap, minta):
    """A gyűjtősor mintájának előfordulásszáma a lap látható szövegében (regex; ha nem fordul, szó szerinti)."""
    if lap is None:
        return None
    try:
        return len(re.findall(minta, lap.latszo))
    except re.error:
        return lap.latszo.count(minta)


def ismetlodo_minta(h):
    """A gyűjtősor mintája a helylista `baj` (vagy `reszlet`) mezőjéből: a `grep-minta:` utáni rész a következő `;`-ig, a záró
    zárójeles magyarázat nélkül. None, ha nincs."""
    for mezo in ('baj', 'reszlet'):
        m = re.search(r'grep-minta:\s*([^;]+)', h.get(mezo, ''))
        if m:
            minta = re.sub(r'\s*\([^)]*\)\s*$', '', m.group(1)).strip()
            if minta:
                return minta
    return None


def ismetlodo_feltetel(h, mai, z19):
    """E3: az `ISMETLODO` gyűjtősor (a „minta a lapon ismétlődik” hely) ÉL, ha a minta a mai lapon legalább 2-szer áll. Az `ok`
    a mai és a Z19-kori előfordulásszámot írja. Ha a minta a Z19-lapon sem ismétlődött, a minta nem igazolható: nem_igazolt."""
    minta = ismetlodo_minta(h)
    if minta is None:
        return None
    ma, regi = minta_darab(mai, minta), minta_darab(z19, minta)
    ok = 'minta %r: mai %d×, Z19-kori %s×' % (minta, ma, '?' if regi is None else regi)
    if regi is not None and regi < 2:
        return 'nem_igazolt', ok + ' (a Z19-lapon sem ismétlődött: a minta nem igazolható)'
    if ma >= 2:
        return 'elo', ok
    return 'javitva', ok + ' (az ismétlés megszűnt)'


CSOPORT_RX = re.compile(r'kizárt (\d+) versből')
JEGYZETJEL_RX = re.compile(r'(?<![\w])\(([a-z]{1,2})\)')


def csoport_meret(lap, n):
    """Az `n`-edik (1-től) lapsor táblasorának csoportmérete: hány kizárt verset mond a „Miért” cella vagy a cella valamelyik
    jegyzete (a jel első, a sor UTÁNI jegyzetsora: a jelek szakaszonként újraindulnak). 0, ha a sor nem táblasor, vagy nem mond
    számot."""
    sor = lap.sorok[n - 1] if 0 < n <= len(lap.sorok) else ''
    if not sor.startswith('|') or sor.count('|') < 4:
        return 0
    cella = sor.split('|')[2]
    szamok = [int(x) for x in CSOPORT_RX.findall(cella)]
    for jel in JEGYZETJEL_RX.findall(cella):
        jegyzet = next((s for s in lap.sorok[n:] if s.startswith('(%s) ' % jel)), '')
        szamok += [int(x) for x in CSOPORT_RX.findall(jegyzet)]
    return max(szamok, default=0)


def tobbes_csoport_feltetel(h, mai, z19):
    """F282: az „ezekben a versekben” többes szám a lista kifogása szerint hiba, ha a sor egyetlen versre vonatkozik. Ha a kulcs
    MINDEN ilyen sora 1-nél több kizárt verset mond ki, a többes szám helyes (a hely nem él); különben az alapszabály dönt."""
    q = latszo(h['idezet'])
    sorok = [n for n in sorted(mai.kulcs_sorok.get(h['kulcs'], ())) if q in mai.sor_latszo(n)[0]]
    if sorok and all(csoport_meret(mai, n) > 1 for n in sorok):
        return 'javitva', 'a kulcs mind a %d ilyen sora 1-nél több kizárt verset mond (a többes szám helyes)' % len(sorok)
    return None


# Fajtánkénti felülírás: {kulcs: függvény(h, mai, z19) -> (állapot, ok) | None}; a kulcs `HF..` (a fajta azonosítója) vagy
# `idezet=<szöveg>` (a fajtátlan gyűjtősorok: az idézet mezőjük egy címke). Az alapszabály (idézet a lapon áll) helyett dönt, ha nem
# None-t ad. Új sor csak az indokával együtt kerülhet ide.
FELTETELEK = {
    # HAMART 779 és 852 (összesen 56, ill. 31 hely): az idézet `ISMETLODO`, nem szöveg: a minta (`baj`) a lapon való ismétlődése dönt,
    # nem az idézet állása; a hely egynek számít, ahogy a helylista sora.
    'idezet=ISMETLODO': ismetlodo_feltetel,
    # F282, a Z19 „ezekben a versekben” helyei (proza:indoklas_kh): a jóváhagyott mondat többes száma csoportot fed, ezt a lap
    # a „Miért” cellában vagy a jegyzetben kimondja; csak a csoport nélküli sor a hiba, amelyet a lista kifogott.
    'idezet=ezekben a versekben': tobbes_csoport_feltetel,
}


def feltetel(h, hf):
    return FELTETELEK.get(hf) or FELTETELEK.get('idezet=%s' % h['idezet'].strip())


def talalt(h, mai):
    """Az idézet (normalizálva) a lap látható szövegében áll-e."""
    q = latszo(h['idezet'])
    return bool((q and q in mai.latszo) or (h['idezet'].strip() and nyers(h['idezet']) in mai.nyers))


def dont(h, osztaly, hf, mai, z19, sablon_mai, sablon_z19, tabla_osszevet=False):
    """(állapot, ok, talált) egy helyre: 'elo' / 'javitva' / 'nem_igazolt'; `talált`: az idézet a lapon áll (az E5 csoportosítás
    ebből indul). A csoportszabály (E5) a `merd`-ben követi."""
    f = feltetel(h, hf)
    if f is not None:
        v = f(h, mai, z19)
        if v is not None:
            return v[0], v[1], False
    if talalt(h, mai):
        return 'elo', '', True
    ok, indok = javitva_ok(h, osztaly, mai, z19, sablon_mai, sablon_z19, tabla_osszevet)
    if ok:
        return 'javitva', indok, False
    return 'nem_igazolt', 'eltűnt, igazolás nélkül', False


def merd(lapok_dir, helyek=None, fajtak=None, z19_dir=Z19_LAPOK, z19_ref=Z19_REF, sablon_mai=None, sablon_z19=None,
         azonositok=LAPOK, tabla_osszevet=False):
    """[{lap, sor, kulcs, fajtak, sulyossag, osztaly, allapot, ok, hf}] minden helyre (a `kulso` helyek `allapot=kulso`).
    A lapok hiánya BemenetHiba.

    Csoportszabály (E5): az ÉL a kulcs soraiban mért darabszám szerint helytávú. Egy csoport = (lap, kulcs, normalizált idézet),
    ahol a kulcs nem `-`, és a mai nyomban áll. A csoportból annyi hely ÉL, ahány helyen az idézet a mai lapon a kulcs soraiban
    áll; a Z19-kori (sor szerinti) sorrendben az első n egyedi sor kap ÉL-t (az azonos soron lévő, azonos idézetű találatok egy helynek számítanak az előfordulás szempontjából), a többi az eltűnt-úton megy tovább (javítva / nem igazolt).
    Kulcs nélküli (`-`) vagy a nyomban nem álló kulcsú hely laptávú (`ok`: laptávú)."""
    helyek = helylista_be() if helyek is None else helyek
    fajtak = fajta_terkep() if fajtak is None else fajtak
    sablon_mai = sablon_szovegek(olvas(SABLONTABLA)) if sablon_mai is None else sablon_mai
    sablon_z19 = z19_sablon(z19_ref) if sablon_z19 is None else sablon_z19
    mai, z19 = {}, {}
    for i in azonositok:
        mai[i] = Lap(lapok_dir, i)
        try:
            z19[i] = Lap(z19_dir, i) if z19_dir else None
        except BemenetHiba:
            z19[i] = None
    ki = []
    csoportok = {}
    for h in helyek:
        if h['lap'] not in mai:
            continue
        osztaly = forrasosztaly(h['kulcs'], sablon_mai, sablon_z19)
        hf = fajtak.get((h['kulcs'], h['osztaly'], h['jelleg']), '')
        if h['alap'] == 'kulso':
            allapot, ok, van = 'kulso', 'nem a lapon látszik', False
        else:
            allapot, ok, van = dont(h, osztaly, hf, mai[h['lap']], z19[h['lap']], sablon_mai, sablon_z19, tabla_osszevet)
        d = {'lap': h['lap'], 'sor': h['sor'], 'kulcs': h['kulcs'], 'fajtak': h['fajtak'], 'sulyossag': h['sulyossag'],
             'osztaly': osztaly, 'allapot': allapot, 'ok': ok, 'hf': hf}
        ki.append(d)
        if van:
            m = mai[h['lap']]
            if h['kulcs'] in ('', '-') or not m.van_nyom or h['kulcs'] not in m.kulcsok:
                d['ok'] = 'laptávú'
            else:
                csoportok.setdefault((h['lap'], h['kulcs'], latszo(h['idezet'])), []).append((d, h))
    for (lap, kulcs, _q), tagok in csoportok.items():
        m = mai[lap]
        n = m.kulcs_darab(kulcs, tagok[0][1])
        tagok.sort(key=lambda t: int(t[1]['sor']) if t[1]['sor'].isdigit() else 0)   # a rendezés stabil: a Z19-kori sorrend
        elo_sorok = []   # a Z19-kori sor szerinti egyedi helyek (két találat ugyanazon a soron ugyanazon idézeten egy előfordulás)
        for _d, h in tagok:
            if h['sor'] not in elo_sorok:
                elo_sorok.append(h['sor'])
        elo_sorok = set(elo_sorok[:n])
        for d, h in tagok:
            if h['sor'] in elo_sorok:
                continue
            ok, indok = javitva_ok(h, d['osztaly'], m, z19[lap], sablon_mai, sablon_z19, tabla_osszevet)
            szoveg = 'a csoportban (%d hely) az idézet a kulcs soraiban a mai lapon %d× áll' % (len(tagok), n)
            if ok:
                d['allapot'], d['ok'] = 'javitva', '%s; %s' % (szoveg, indok)
            else:
                d['allapot'], d['ok'] = 'nem_igazolt', '%s, igazolás nélkül' % szoveg
    return ki


# ---------------------------------------------------------------------------------------------------------------------
# összesítés, kimenet
# ---------------------------------------------------------------------------------------------------------------------
def osszesit(dontesek, lapok=LAPOK):
    """{(lap, osztaly, sulyossag): [elo, javitva, nem_igazolt]} és {(lap, sulyossag): kulso-darab}; az `osszes` kulcsokkal."""
    szam = {}
    kulso = {}

    def hozzaad(kulcs, i):
        szam.setdefault(kulcs, [0, 0, 0])[i] += 1

    for d in dontesek:
        if d['allapot'] == 'kulso':
            for l in (d['lap'], 'OSSZES'):
                for s in (d['sulyossag'], 'osszes'):
                    kulso[(l, s)] = kulso.get((l, s), 0) + 1
            continue
        i = ALLAPOTOK.index(d['allapot'])
        for l in (d['lap'], 'OSSZES'):
            for o in (d['osztaly'], 'osszes'):
                for s in (d['sulyossag'], 'osszes'):
                    hozzaad((l, o, s), i)
    return szam, kulso


def jovahagyas_torol(ok, elo):
    """Az `--ir` szabálya (E4): a jóváhagyás törlődik, ha az új szám kisebb a jóváhagyottnál (ne ragadjon a következő növekedésre)."""
    m = JOVAHAGYAS_RX.search(ok)
    if m and elo < int(m.group(2)):
        return ws((ok[:m.start()] + ok[m.end():]).strip(' ;,'))
    return ok


def sorok_keszit(dontesek, regi_ok=None, lapok=LAPOK):
    """A táblasorok (listák) a fejléc nélkül. `regi_ok`: {(lap, osztaly, sulyossag): ok} a megőrzendő cellákhoz."""
    regi_ok = regi_ok or {}
    szam, kulso = osszesit(dontesek)
    sorok = []
    for l in tuple(lapok) + ('OSSZES',):
        for o in OSZTALYOK + ('osszes',):
            for s in SULYOK + ('osszes',):
                v = szam.get((l, o, s))
                if not v and not (o == 'osszes' and s == 'osszes'):
                    continue
                v = v or [0, 0, 0]
                sorok.append([l, o, s, v[0], v[1], v[2], '-', jovahagyas_torol(regi_ok.get((l, o, s), ''), v[0])])
        for s in SULYOK + ('osszes',):
            if kulso.get((l, s)):
                sorok.append([l, 'kulso', s, '-', '-', '-', kulso[(l, s)], regi_ok.get((l, 'kulso', s), '')])
    return [[str(c) for c in sor] for sor in sorok]


def tabla_szoveg(dontesek, lapok_dir, regi_ok=None, ts=None):
    ts = ts or datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    fej = ('# scope=%s (TUDOMANYOS nézet), lapok: %s | forras=naplok/F267_olvasoi_talalatok.tsv (%d hely, ebből %d kulso) × '
           '<lapok>/lexikon/<ID>_TUDOMANYOS.md + _nyom.tsv, döntés: eszkozok/lapgen_helyszam.py (él / javítva / eltűnt, ok nem igazolt) | ts=%s'
           % (','.join(LAPOK), lapok_dir, len(dontesek), sum(1 for d in dontesek if d['allapot'] == 'kulso'), ts))
    sorok = ['\t'.join(OSZLOPOK)] + ['\t'.join(s) for s in sorok_keszit(dontesek, regi_ok)]
    return fej + '\n' + '\n'.join(sorok) + '\n'


def tabla_be(szoveg):
    """({lap: elo} az `osszes/osszes` sorokból, {(lap, osztaly, sulyossag): ok}); a `nem_igazolt` számokat a `tabla_nem_igazolt` adja."""
    elo, ok = {}, {}
    for s in tsv_be(szoveg):
        ok[(s['lap'], s['forrasosztaly'], s['sulyossag'])] = s.get('ok', '')
        if s['forrasosztaly'] == 'osszes' and s['sulyossag'] == 'osszes' and s['elo'].isdigit():
            elo[s['lap']] = int(s['elo'])
    return elo, ok


def tabla_nem_igazolt(szoveg):
    """{lap: nem_igazolt} a tábla `osszes/osszes` soraiból."""
    ki = {}
    for s in tsv_be(szoveg):
        if s['forrasosztaly'] == 'osszes' and s['sulyossag'] == 'osszes' and s['nem_igazolt'].isdigit():
            ki[s['lap']] = int(s['nem_igazolt'])
    return ki


def elo_laponkent(dontesek):
    szam, _k = osszesit(dontesek)
    return {l: szam.get((l, 'osszes', 'osszes'), [0, 0, 0])[0] for l in LAPOK}


def elo_sulyonkent(dontesek):
    szam, _k = osszesit(dontesek)
    return {l: [szam.get((l, 'osszes', s), [0, 0, 0])[0] for s in SULYOK] for l in LAPOK}


# ---------------------------------------------------------------------------------------------------------------------
# kapu, PR-törzs
# ---------------------------------------------------------------------------------------------------------------------
def alap_tabla_szoveg(alap_ref, tabla_ut):
    """(szöveg, forrás-leírás) a viszonyítási táblához: a merge-base verzió, hiányában a munkafabeli fájl."""
    r = subprocess.run(['git', 'merge-base', alap_ref, 'HEAD'], cwd=ROOT, capture_output=True, encoding='utf-8')
    if r.returncode == 0:
        b = r.stdout.strip()
        g = subprocess.run(['git', 'show', '%s:%s' % (b, TABLA_REL)], cwd=ROOT, capture_output=True)
        if g.returncode == 0:
            return g.stdout.decode('utf-8'), 'a(z) %s merge-base (%s) táblája' % (alap_ref, b[:8])
    return olvas(tabla_ut), 'a munkafabeli tábla (az alapon még nincs tábla)'


def kapu_dont(mai_elo, alap_elo, munka_ok, leiras='', dontesek=None, alap_nem_igazolt=None, mai_nem_igazolt=None):
    """(kilépési kód, üzenetek): laponként az `elo` nem nőhet; növekedés csak a munkafabeli tábla `jóváhagyta: DT… (lap jóváhagyott
    száma: N)` jegyével, és csak amíg az élő szám <= N (E4). A `nem_igazolt` növekedése JELZÉS (nem HIBA): `dontesek` nem üres, akkor
    helyenként egy sor (E6)."""
    uzenetek, kod, fogyott = [], 0, False
    for l in LAPOK:
        if l not in alap_elo:
            uzenetek.append('HIBA  %s: a viszonyítási táblában nincs `osszes` sor (%s)' % (l, leiras))
            kod = 1
            continue
        m, a = mai_elo.get(l, 0), alap_elo[l]
        if m > a:
            ok = munka_ok.get((l, 'osszes', 'osszes'), '')
            j = JOVAHAGYAS_RX.search(ok)
            if j and m <= int(j.group(2)):
                uzenetek.append('RENDBEN  %s: %d -> %d (nőtt, de a táblában „%s”, és %d <= %s)' % (l, a, m, j.group(0), m, j.group(2)))
            elif j:
                uzenetek.append('HIBA  %s: az élő hibahelyek száma nőtt: %d -> %d, és a jóváhagyás (%s) csak %s-ig érvényes' % (
                    l, a, m, j.group(1), j.group(2)))
                kod = 1
            else:
                uzenetek.append('HIBA  %s: az élő hibahelyek száma nőtt: %d -> %d, jóváhagyás nélkül (a tábla `ok` oszlopában '
                                '`jóváhagyta: DT… (lap jóváhagyott száma: N)` kell)' % (l, a, m))
                kod = 1
        elif m < a:
            fogyott = True
            uzenetek.append('RENDBEN  %s: %d -> %d (fogyott)' % (l, a, m))
        else:
            uzenetek.append('RENDBEN  %s: %d (változatlan)' % (l, m))
    for l in LAPOK:
        mai_n = (mai_nem_igazolt or {}).get(l)
        alap_n = (alap_nem_igazolt or {}).get(l)
        if mai_n is not None and alap_n is not None and mai_n > alap_n:
            uzenetek.append('JELZÉS  %s: a „nem igazolt” helyek száma nőtt: %d -> %d (nem HIBA; a helyek lent)' % (l, alap_n, mai_n))
            for d in dontesek or ():
                if d['lap'] == l and d['allapot'] == 'nem_igazolt':
                    uzenetek.append('JELZÉS    %s sor %s [%s] %s: %s' % (l, d['sor'], d['kulcs'], d['fajtak'], d['ok']))
    if fogyott and kod == 0:
        uzenetek.append('A szám fogyott: `python eszkozok/lapgen_helyszam.py --lapok <DIR> --ir` kell a tábla frissítéséhez.')
    return kod, uzenetek


def pr_torzs_ellenor(szoveg, mai_elo):
    """(kilépési kód, üzenet): a PR-törzs első sorának `Mérce: hibahely T/H/I a/b/c` mezője a szkript `elo` számaival."""
    elso = szoveg.lstrip('﻿').split('\n', 1)[0].strip()
    m = MERCE_RX.match(elso)
    if not m:
        return 1, 'HIBA  a PR-törzs első sora nem `Mérce: hibahely T/H/I <t>/<h>/<i>` alakú: %r' % elso[:80]
    kapott = tuple(int(x) for x in m.groups())
    vart = tuple(mai_elo[l] for l in LAPOK)
    if kapott != vart:
        return 1, 'HIBA  a PR-törzs mércéje (%s) eltér a szkript számától (%s)' % (
            '/'.join(map(str, kapott)), '/'.join(map(str, vart)))
    return 0, 'RENDBEN  a PR-törzs mércéje egyezik: T/H/I %s' % '/'.join(map(str, vart))


# ---------------------------------------------------------------------------------------------------------------------
def munkafa_kimenet(gyoker=ROOT):
    """A `--general` kimeneti könyvtára: munkafánként saját (a munkafa neve és az útja hash-e), hogy a közös, akár napokkal régebbi
    `~/.pardes/gyors_proba`-t ne mérje a kapu, és két munkafa ne írja egymás lapját (E1)."""
    gyoker = os.path.abspath(gyoker)
    return os.path.join(HELYSZAM_KIMENETEK, '%s_%s' % (os.path.basename(gyoker) or 'gyoker',
                                                       hashlib.sha1(gyoker.encode('utf-8')).hexdigest()[:8]))


def lapot_general(lapok_dir):
    """A három lap generálása a gyors próbával a `lapok_dir`-be (a régi lapok előbb törlődnek: a bukott generálás ne maradjon észrevétlen).
    A gyors próba kilépési kódja nem számít (a hibafajta-találat nem a helyszám hibája); az számít, hogy a lapok és nyomok megvannak.
    Visszaad: None, ha kész, különben a hibaüzenet."""
    lex = os.path.join(os.path.expanduser(lapok_dir), 'lexikon')
    for i in LAPOK:
        for v in ('TUDOMANYOS.md', 'nyom.tsv'):
            try:
                os.remove(os.path.join(lex, '%s_%s' % (i, v)))
            except OSError:
                pass
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'eszkozok', 'lapgen_gyors_proba.py'), '--kimenet', os.path.expanduser(lapok_dir),
                        '--peldak', '0'], cwd=ROOT, capture_output=True, encoding='utf-8', errors='replace')
    hianyzik = [i for i in LAPOK for v in ('TUDOMANYOS.md', 'nyom.tsv')
                if not os.path.exists(os.path.join(lex, '%s_%s' % (i, v)))]
    if hianyzik:
        return 'a lapok generálása nem sikerült (a gyors próba kilépési kódja %d): %s' % (
            r.returncode, (r.stderr or r.stdout).strip()[-300:])
    return None


def lap_kor(lapok_dir):
    """A három TUDOMANYOS lap közül a legrégebbi életkora (a kapu a gyors próba kimenetét méri: az elavult lap hamis számot ad)."""
    import time
    kor = [time.time() - os.path.getmtime(os.path.join(lapok_dir, 'lexikon', '%s_TUDOMANYOS.md' % i)) for i in LAPOK]
    return '%.1f óra' % (max(kor) / 3600.0)


def hely_tsv_ir(ut, dontesek, cimke, hozzaad):
    uj = not (hozzaad and os.path.exists(ut) and os.path.getsize(ut) > 0)
    with open(ut, 'a' if hozzaad else 'w', encoding='utf-8', newline='\n') as f:
        if uj:
            f.write('\t'.join(HELY_OSZLOPOK) + '\n')
        for d in dontesek:
            f.write('\t'.join([cimke, d['lap'], d['sor'], d['kulcs'], d['fajtak'], d['sulyossag'], d['osztaly'], d['allapot'],
                               d['ok']]) + '\n')


def main(argv=None):
    ap = argparse.ArgumentParser(description='A lapon látható, még élő hibahelyek gépi száma (F282).')
    ap.add_argument('--lapok', default=None, help='a lapok könyvtára (alap: ~/.pardes/gyors_proba; `--general`-nál a munkafa saját könyvtára)')
    ap.add_argument('--general', action='store_true', help='a három lapot maga generálja a gyors próbával a `--lapok` (alap: a munkafa saját) könyvtárba')
    ap.add_argument('--z19-lapok', default=Z19_LAPOK)
    ap.add_argument('--z19-ref', default=Z19_REF)
    ap.add_argument('--sablon-tabla', default=None,
                    help='opcionális: a sablonmondat összevetése e mai táblával a Z19-kori táblával; alapból nincs (a javítottságot a mért lap nyoma igazolja)')
    ap.add_argument('--z19-sablon-tabla', help='a Z19-kori sablontábla fájlja a git-hivatkozás helyett (teszthez)')
    ap.add_argument('--helylista', default=HELYLISTA)
    ap.add_argument('--tabla', default=TABLA)
    ap.add_argument('--hianyzo-kihagy', action='store_true')
    ap.add_argument('--ir', action='store_true')
    ap.add_argument('--kapu', action='store_true')
    ap.add_argument('--alap-ref', default='origin/main')
    ap.add_argument('--alap-tabla')
    ap.add_argument('--pr-torzs', metavar='FILE')
    ap.add_argument('--hely-tsv', metavar='FILE')
    ap.add_argument('--hozzaad', action='store_true')
    ap.add_argument('--cimke')
    a = ap.parse_args(argv)
    a.lapok = a.lapok or (munkafa_kimenet() if a.general else ALAP_LAPOK)
    lapok_dir = os.path.expanduser(a.lapok)
    if a.general:
        hiba_ = lapot_general(lapok_dir)
        if hiba_:
            print('HIBA: %s' % hiba_, file=sys.stderr)
            return 2
    hianyzik = [os.path.join(lapok_dir, 'lexikon', '%s_%s' % (i, v)) for i in LAPOK for v in ('TUDOMANYOS.md', 'nyom.tsv')
                if not os.path.exists(os.path.join(lapok_dir, 'lexikon', '%s_%s' % (i, v)))]
    if hianyzik:
        uzenet = ('nincs friss lap a(z) %s alatt (hiányzik: %d fájl, pl. %s); előbb a gyors próba: '
                  'python eszkozok/lapgen_gyors_proba.py' % (lapok_dir, len(hianyzik), os.path.basename(hianyzik[0])))
        if a.hianyzo_kihagy:
            print('KIHAGYVA helyszám: %s' % uzenet)
            return 0
        print('HIBA: %s' % uzenet, file=sys.stderr)
        return 2
    try:
        helyek = helylista_be(a.helylista)
        z19_sablon_ = sablon_szovegek(olvas(a.z19_sablon_tabla)) if a.z19_sablon_tabla else None
        dontesek = merd(lapok_dir, helyek=helyek, z19_dir=os.path.expanduser(a.z19_lapok), z19_ref=a.z19_ref,
                        sablon_mai=sablon_szovegek(olvas(a.sablon_tabla or SABLONTABLA)), sablon_z19=z19_sablon_,
                        tabla_osszevet=bool(a.sablon_tabla))
    except BemenetHiba as hiba:
        print('HIBA: %s' % hiba, file=sys.stderr)
        return 2
    elo = elo_laponkent(dontesek)
    regi_ok = {}
    if os.path.exists(a.tabla):
        regi_ok = tabla_be(olvas(a.tabla))[1]
    szoveg = tabla_szoveg(dontesek, a.lapok, regi_ok)
    if a.ir:
        with open(a.tabla, 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)
        print('megírva: %s' % a.tabla)
    else:
        sys.stdout.write(szoveg)
    ki = sys.stdout if a.ir else sys.stderr   # stdout-on csak a tábla áll, hogy átirányítva TSV maradjon
    if a.hely_tsv:
        hely_tsv_ir(a.hely_tsv, dontesek, a.cimke or os.path.basename(os.path.normpath(lapok_dir)), a.hozzaad)
    print('élő hibahely T/H/I %s' % '/'.join(str(elo[l]) for l in LAPOK), file=ki)
    kod = 0
    if a.kapu:
        try:
            if a.alap_tabla:
                alap_szoveg, leiras = olvas(a.alap_tabla), 'a megadott alap-tábla'
            else:
                alap_szoveg, leiras = alap_tabla_szoveg(a.alap_ref, a.tabla)
            munka_ok = tabla_be(olvas(a.tabla))[1] if os.path.exists(a.tabla) else {}
        except BemenetHiba as hiba:
            print('HIBA: %s' % hiba, file=sys.stderr)
            return 2
        print('kapu: viszonyítás: %s; a lapok kora: %s' % (leiras, lap_kor(lapok_dir)), file=ki)
        szam_, _k = osszesit(dontesek)
        mai_ni = {l: szam_.get((l, 'osszes', 'osszes'), [0, 0, 0])[2] for l in LAPOK}
        k, uzenetek = kapu_dont(elo, tabla_be(alap_szoveg)[0], munka_ok, leiras, dontesek, tabla_nem_igazolt(alap_szoveg), mai_ni)
        for u in uzenetek:
            print(u, file=ki)
        kod = max(kod, k)
    if a.pr_torzs:
        try:
            torzs = olvas(a.pr_torzs)
        except BemenetHiba as hiba:
            print('HIBA: %s' % hiba, file=sys.stderr)
            return 2
        k, uzenet = pr_torzs_ellenor(torzs, elo)
        print(uzenet, file=ki)
        kod = max(kod, k)
    return kod


if __name__ == '__main__':
    sys.exit(main())
