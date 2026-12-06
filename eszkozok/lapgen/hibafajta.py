"""lapgen.hibafajta — hibafajta-kapuk a kész lap mondatain (F266; DT1053, DT-F241rv (3)).

A kapu a kész lap minden sorát nézi (a Tartalomjegyzéket, a Jelmagyarázatot és a Kolofont is), és **listát ad**
(`Talalat`), nem dob kivételt. A szótári idézet (`Fajta.IDEZET`) soha nem mérődik; a mért szöveg a `SABLON` fajta
(ahol a fajta másképp nincs megadva). Huszonkét fajta van:

1. `SZAMKEZDET` — számjeggyel kezdődő mondat (a nem táblás sorokon a `munkaszo.szamkezdet_talalatok`; a tábla
   adatcelláin a cella mondatai).
2. `NEVELO_SZAM` — rossz határozott névelő szám vagy könyvrövidítés előtt („a 1Móz” helyett „az 1Móz”).
3. `NAGYBETU_NEVELO` — nagybetűs névelő (`A`, `Az`) mondat közben.
4. `STRONG_SZO` — Strong-szám a szó helyett („a H0006 szót”; a „szó” oszlop Strong-számokkal).
5. `ISMETLES` — közvetlen szóismétlés, és ugyanaz a (legalább 6 szavas) mondat kétszer egy szakaszban.
6. `SZAM_EGYEZTETES` — egy- és nullaelemes számos mondat többes számú fordulattal („száma 1”, „közülük 0”).
7. `ALLITAS_SZAM` — az adatról állító mondat („minden”, „csak”, …) a szám igazolása nélkül.
8. `BDB_PELDA_CIMKE` — a jelentéscímke (`e2.jelentes.cimke`) BDB-idézete (`idezet:B18`) vonatkozó mellékmondattal zárul:
   a szakasz első példájának leírása, nem a jelentésé (F269, HF01). A jóváhagyott (B16) címke nem mérődik.
9. `IGEHELY_SORREND` — a `lista(igehely)` értékű hívás elemei nem kánoni (bibliai) sorrendben állnak (F269, HF113). Az
   ismeretlen könyvű elem itt nem mérődik; a könyvlistát a hívó adja (`konyvek`), nélküle a kapu nem talál.
10. `IGEHELY_KONYV` — az `igehely` vagy `lista(igehely)` értékű hívás egy elemének könyve nincs a könyvlistában (pl. „Sir”
    a „JSir” helyett; F269, HF130). A javítás adatkérdés (nem ebben a körben); a kapu csak mér.
11. `CSOPORT_ELSO` — a csoportos sor (`k3.miert.teljesseg.halo.csoport`, `k3.miert.teljesseg.csoport`) helye nem az `n`
    verses csoport kánoni első verse (F269, HF02). A csoportokat a hívó adja (`csoportok`); nélkülük a kapu nem talál.
12. `NEM_ALLO_SZO` — a 4.2-es kártya helyein-mondataiban (`csoport`, `nem_idezi`, `tartomany`, `pont_nelkul`) álló vers,
    amelyben a kártya héber szava nem áll (F270, HF07). A szó állását a hívó adja (`szo_all`); nélküle a kapu nem talál.
13. `SZO_VERSSZAM` — a 4.6 mondat (`s4.p6.szo`, `.nincs_par`, `.ures`, `.nincs_par.ures`) `n` száma nem a szó elvárt
    versszáma: a 2. tábla soraiból, azokban a versekben, ahol a szó áll (F270, HF13/HF14/HF33). A tartomány kibontását
    (`versek`) és a szó állását (`szo_all`) a hívó adja; nélkülük a kapu nem talál.
14. `HAMIS_MASIK` — a 4.14 hamis listájának versében a motívum egy szava áll, de a zárójel nem nevezi meg (és nem a
    4.14 kulcsszavas szava), vagy a zárójelben megnevezett szó a versben nem áll (F270, HF11). `szo_all` kell hozzá.
15. `PONT_HOZZARENDELES` — a 4.2-es kártya jelentésponthoz rendel egy (szó, vers) párt, amelyet a 2. tábla „—”-val
    jelöl (a szó a versben kétszer áll, a hozzárendelés nem azonosítható; F270, HF12). Az egyverses soroknál mér.

16. `HOMOGRAF_SZOLAP` — `/szo/G…` hivatkozás tulajdonnévi homográf Strong-számra (a köznév helyett tulajdonnév lapja;
    F270, HF35–HF37). A halmazt a hívó adja (`homograf`).
17. `CSALAD_PONTOS` — a 4.7 szócsaládjának (`s4.p7.csalad`) tagja ugyanott pontos megfelelőként (`s4.p7.pontos.heber*`) is
    áll (F270, HF38). Nyomból mér.
18. `ZARO_CSALAD` — a 4.7 görög részén zárómondat (`s4.p7.zaro.*`) áll, de a héber rész családmondatának görög tagja a görög
    részen nem szerepel (F270, HF39). Nyomból mér.
19. `MARK_MOTIVUMVERS` — a 4.2 „a motívum helye” jelölés (`s4.p2.jel.mark`) verse nem a motívum verse (F270, HF30). A
    `motivum_versek` a hívótól.
20. `KAROLI_KERESES` — a 4.14 keresési mondata (`s4.p14.kov.*`): kétszer álló kulcsszó, `motivum > talalat`, az „együtt” elem
    találata nagyobb a tagjaiénál, vagy a találat nem a `karoli_talalat` számlálóé (F270, K8).
21. `EREDET_GYOK` — a 4.8-ban egy szóhoz gyöksor és „a BDB-ben nincs adat a gyökéről” is áll (F270, HF40). Nyomból mér.
22. `IRAS_NELKUL` — a 4.8 rokon nyelvi sor „írás nélkül”, de az `irott_alak(strong, nyelv)` igaz (F270, HF41).

A 8. fajta (F270, HF-K4) a 4.2-es kártya olvasói soraiban álló, címke nélküli `idezet:B18` glosszát is méri.

A 12–15. fajta kereszt-soros (előbb a lap sorain gyűjt, aztán ítél), és a hívó adataira épül (`szo_all`, `versek`).
Vakfolt: a 4.6 / 4.14 mondat szavát a 4.8 sorok `szo` szövegével párosítja (a 4.8 `szo` szövege benne van a mondat szavának
szövegében); a bizonytalan (nulla vagy több) párosítás nem találat. A 15. fajta a többverses 2. táblasorokat nem méri
(nem tudni, melyik versre vonatkozik a „—”).

**Nincs bekötve a generálásba**: a mai lapokon bukniuk kell; a javítás a Z20-ban lesz.

Vakfolt (a 7. fajtán): ha az állítás mögött van szám, de az osztálya `'tobb'`, a kapu nem találatot ad: a számnak az
állításhoz való viszonyát (hogy a „mind” valóban a megadott számra igaz-e) nem tudja ellenőrizni.

A nyom (`KeszSor.nyom`: `(kezdet, vég, hivas, jel)` tartományok) opcionális: a hiányzó nyomot (`getattr`) üresnek
vesszük; a `Talalat.kulcs` ilyenkor `'-'`; nyommal a kulcs a találat helyét fedő legbelső hívásé,
bármely fajtájú (a sablon, a `proza:…` és az `idezet:…` is): a javítás helye a szöveget adó forrás. A `sorok_md` nyers md-szövegből minden sort teljes egészében `SABLON`
fajtájúvá tesz (fajta-térkép nélküli lap): ilyenkor az idézet-kivétel nem érvényesül.

A `Talalat.sor` 1-től, az `oszlop` is 1-től számolt karakterhely a sorban (a jelöléssel együtt).
"""
import re
import unicodedata
from collections import namedtuple

from lapgen import munkaszo
from lapgen.ismetles import jeloles_nelkul
from lapgen.megjelenites.md.iro import JELOLES, MEGJEGYZES, KeszSor
from lapgen.munkaszo import CELLAHATAR_RX, ELVALASZTO_RX, MONDATVEG_RX, SZAMKEZDET_RX, SZO_RX, mondat_reszek
from lapgen.szoveg import Fajta, Igehely, SzovegHiba, nevelo

Talalat = namedtuple('Talalat', 'fajta sor oszlop reszlet kulcs')

FAJTAK = (
    ('SZAMKEZDET', 'számjeggyel kezdődő mondat'),
    ('NEVELO_SZAM', 'rossz névelő szám vagy könyvrövidítés előtt'),
    ('NAGYBETU_NEVELO', 'nagybetűs névelő mondat közben'),
    ('STRONG_SZO', 'Strong-szám a szó helyett'),
    ('ISMETLES', 'szóismétlés vagy ugyanaz a mondat kétszer egy szakaszban'),
    ('SZAM_EGYEZTETES', 'egy- vagy nullaelemes szám többes számú fordulattal'),
    ('ALLITAS_SZAM', 'az adatról állító mondat a szám igazolása nélkül'),
    ('BDB_PELDA_CIMKE', 'a jelentéscímke a BDB első példájának leírásával zárul (vonatkozó mellékmondat)'),
    ('IGEHELY_SORREND', 'igehelylista nem kánoni (bibliai) sorrendben'),
    ('IGEHELY_KONYV', 'ismeretlen könyvrövidítés az igehelyben'),
    ('CSOPORT_ELSO', 'a csoportsor helye nem a csoport kánoni első verse'),
    ('NEM_ALLO_SZO', 'a kártya helyein-mondata olyan verset nevez, amelyben a kártya szava nem áll'),
    ('SZO_VERSSZAM', 'a 4.6 mondat száma nem a szó versszáma'),
    ('HAMIS_MASIK', 'a 4.14 hamis listájának zárójele a versben álló másik szót nem nevezi meg, vagy nem álló szót nevez'),
    ('PONT_HOZZARENDELES', 'a kártya jelentésponthoz rendel egy verset, amelyet a 2. tábla „—”-val jelöl'),
    ('HOMOGRAF_SZOLAP', 'szólap-hivatkozás tulajdonnévi homográf Strong-számra (a köznév helyett tulajdonnév lapja)'),
    ('CSALAD_PONTOS', 'a 4.7 szócsaládjának tagja ugyanott pontos megfelelőként is áll'),
    ('ZARO_CSALAD', 'a 4.7 zárómondata mellett a szócsalád görög tagja a görög részen nem áll'),
    ('MARK_MOTIVUMVERS', 'a 4.2 „a motívum helye” jelölés verse nem a motívum verse'),
    ('KAROLI_KERESES', 'a 4.14 keresési mondata önmagának vagy a Károli-keresés számának ellentmond'),
    ('EREDET_GYOK', 'a 4.8 szó gyökéről is áll adat, és „a BDB-ben nincs adat a gyökéről”'),
    ('IRAS_NELKUL', 'a 4.8 rokon nyelvi sor „írás nélkül”, de a BDB-gyorsítótárban írott alak áll'),
)

_NYITO = '„"»«(*_[‹'


class _KonyvRx:
    """A hívó által adott magyar könyvrövidítésekből épített két minta: `igehely_elott` (a mondatrész végén könyvrövidítés
    áll) és `utan` (névelő utáni „Könyv szám”, csak névvel kezdődő rövidítéssel). A fájlt a hívó (a bemeneti réteg
    `b63_konyvek`) olvassa; a kapu maga nem olvas fájlt. Könyvlista nélkül egyik minta sem talál."""
    __slots__ = ('igehely_elott', 'utan')

    def __init__(self, konyvek):
        rov = sorted({r.strip() for r in (konyvek or ()) if r and r.strip()}, key=lambda r: (-len(r), r))
        neves = [r for r in rov if not r[0].isdigit()]
        rov_alt = '|'.join(re.escape(r) for r in rov) or r'(?!)'
        neves_alt = '|'.join(re.escape(r) for r in neves) or r'(?!)'
        self.igehely_elott = re.compile(r'(?<![^\W_])(?:%s)\.?[ \t]+$' % rov_alt)
        self.utan = re.compile(r'(?P<k>%s)\.?[ \t]+\d' % neves_alt)


# --- a sor és a nyom --------------------------------------------------------------------------------------------------
class _Sor:
    """Egy lapsor a mérésekhez: a tiszta (jelölés nélküli) szöveg, a SABLON- és a látható-maszk, a tábla szerepe."""
    __slots__ = ('n', 'sor', 'konyv', 'tiszta', 'sablon', 'lathato', 'idezet_nelkul', 'szerep', 'fej', 'nyom', 'nyom_mind',
                 'szakasz')

    def __init__(self, n, sor, konyv):
        self.n, self.sor, self.konyv = n, sor, konyv
        self.tiszta = jeloles_nelkul(sor.szoveg)
        self.sablon = munkaszo.maszk(sor, (Fajta.SABLON,))
        self.lathato = munkaszo.maszk(sor, (Fajta.SABLON, Fajta.PROZA))
        self.szerep, self.fej, self.szakasz = None, None, ''
        self.nyom_mind = tuple(e for e in (getattr(sor, 'nyom', ()) or ()) if _van_kulcs(e))
        self.nyom = tuple(e for e in self.nyom_mind if _sablon_hivas(e))
        self.idezet_nelkul = _idezet_kimaszkolva(sor, self.tiszta, self.nyom_mind)

    def kulcs(self, o):
        """A hely fedő LEGBELSŐ nyomtartomány kulcsa, bármely fajtájú (`sablon`, `proza:…`, `idezet:…`): a szöveget adó
        forrás, nem a burkoló sablon. Egyenlő hosszú tartománynál a nem sablon (a burkolt forrás) az elsődleges; nyom
        nélkül `-`."""
        e = self.legbelso(o)
        return e[2].kulcs if e else '-'

    def legbelso(self, o):
        jeloltek = sorted((e for e in self.nyom_mind if e[0] <= o < e[1]),
                          key=lambda e: (e[1] - e[0], _sablon_hivas(e)))
        return jeloltek[0] if jeloltek else None

    def hivasok(self, o):
        """A helyet fedő sablonhívások nyomtartományai, a legbelsőtől kifelé."""
        return sorted((e for e in self.nyom if e[0] <= o < e[1]), key=lambda e: e[1] - e[0])

    def sablon_van(self, o):
        return 0 <= o < len(self.sablon) and not self.sablon[o].isspace()

    def kornyezet(self, o, elo=30, utana=60):
        return ' '.join(self.tiszta[max(0, o - elo):o + utana].split())[:100]


SZOTARI_IDEZET_KODOK = frozenset(('B14', 'B17', 'B18'))
"""A szótári szöveg idézetének forráskódjai (a nyom `idezet:<kód>` kulcsa): B14 Thayer, B17 BDB, B18 BDB magyar. A brief
„a szótári idézet (BDB/Thayer) kivétel” pontja csak ezekre vonatkozik; a többi idézet (pl. B01 licencnév) szövegnek számít
a mondat-ismétlés mérésében. A kivétel csak legalább `SZOTARI_MIN_SZO` szavas tartományra áll (a szakasz- vagy
jelentésszám, a címke nem szövegidézet)."""
SZOTARI_MIN_SZO = 3


def _szotari_szavak(resz):
    """A szóközzel elválasztott, betűt tartalmazó szakaszok száma (a „Hiph'il 1”, „Qal 3.b” címke + jelentésszám két
    szó, nem három: az aposztróf és a pont nem választ el szót, a puszta szám nem szó)."""
    return sum(1 for t in resz.split() if any(c.isalpha() for c in t))


def _idezet_kimaszkolva(sor, tiszta, nyom=()):
    """A tiszta szöveg, amelyben a mondat-ismétlés mérésének kivételes idézete helyén szóköz áll (azonos hosszban).
    Nyommal: csak a `SZOTARI_IDEZET_KODOK` forrású, legalább `SZOTARI_MIN_SZO` szavas nyomtartomány; nyom nélküli sorban
    (fajta-térkép nélküli lap vagy kézzel épített sor) minden `Fajta.IDEZET` tartomány."""
    ki = list(tiszta)
    if nyom:
        teruletek = [(e[0], e[1]) for e in nyom
                     if getattr(e[2], 'fajta', None) == 'idezet' and e[2].kulcs.split(':', 1)[-1] in SZOTARI_IDEZET_KODOK
                     and _szotari_szavak(tiszta[e[0]:e[1]]) >= SZOTARI_MIN_SZO]
    else:
        teruletek = [(k, v) for k, v, f in sor.tartomanyok if f == Fajta.IDEZET]
    for kezdet, veg in teruletek:
        for i in range(kezdet, min(veg, len(ki))):
            ki[i] = ' '
    return ''.join(ki)


def _van_kulcs(e):
    try:
        return e[2].kulcs is not None
    except (IndexError, TypeError, AttributeError):
        return False


def _sablon_hivas(e):
    try:
        return getattr(e[2], 'fajta', None) == 'sablon'
    except (IndexError, TypeError):
        return False


def _sorok(lap, konyv):
    ki, tabla, fejsor, fejlec, szakasz = [], False, None, False, ''
    for n, sor in enumerate(lap, start=1):
        cs = _Sor(n, sor, konyv)
        if sor.szoveg.startswith('## '):
            szakasz = sor.szoveg[3:].strip()
        cs.szakasz = szakasz
        if sor.szoveg.lstrip().startswith('|'):
            if not tabla:
                cs.szerep, tabla, fejsor, fejlec = 'fej', True, cs, True
            elif fejlec and ELVALASZTO_RX.match(sor.szoveg):
                cs.szerep, fejlec = 'elv', False
            else:
                cs.szerep, fejlec = 'adat', False
            cs.fej = fejsor
        else:
            tabla = False
        ki.append(cs)
    return ki


def _cellak(cs):
    """[(oszlop, kezdet, vég)]: a sor cellái (a szélső `|` közötti szakaszok, a határoló nélkül)."""
    hatarok = [m.start() for m in CELLAHATAR_RX.finditer(cs.sor.szoveg)]
    return [(i, a + 1, b) for i, (a, b) in enumerate(zip(hatarok, hatarok[1:]))]


def _mondatok(cs, tablat_is=False):
    """[(kezdet, vég)]: a sor mondatai (a szélső szóközök nélkül). Táblasorból csak az adatsor celláié, ha kérik."""
    if cs.szerep in ('fej', 'elv') or (cs.szerep == 'adat' and not tablat_is):
        return []
    teruletek = [(a, b) for _o, a, b in _cellak(cs)] if cs.szerep == 'adat' else [(0, len(cs.tiszta))]
    ki = []
    for a, b in teruletek:
        for k, v in mondat_reszek(cs.tiszta[a:b], MONDATVEG_RX):
            reszek = cs.tiszta[a + k:a + v]
            bal = len(reszek) - len(reszek.lstrip())
            jobb = len(reszek.rstrip())
            if jobb > bal:
                ki.append((a + k + bal, a + k + jobb))
    return ki


# --- 1. SZAMKEZDET ----------------------------------------------------------------------------------------------------
def _szamkezdet(cs):
    ki = []
    if cs.szerep is None:
        kurzor = 0
        for _n, szoveg in munkaszo.szamkezdet_talalatok([cs.sor]):
            hely = -1
            for m in re.finditer(r'\d', cs.tiszta[kurzor:]):
                p = kurzor + m.start()
                if (p == 0 or not cs.tiszta[p - 1].isdigit()) and ' '.join(cs.tiszta[p:].split()).startswith(szoveg):
                    hely = p
                    break
            if hely >= 0:
                ki.append((hely, cs.kornyezet(hely, 0, 80)))
                kurzor = hely + 1
        return ki
    if cs.szerep != 'adat':
        return ki
    for _o, a, b in _cellak(cs):
        reszek = mondat_reszek(cs.tiszta[a:b], MONDATVEG_RX)
        ures = [not cs.tiszta[a + k:a + v].strip() for k, v in reszek]
        for i, (k, v) in enumerate(reszek):
            resz = cs.tiszta[a + k:a + v].strip()
            if not resz:
                continue
            kesobb = any(not u for u in ures[i + 1:])
            mondatszeru = (resz[-1] in '.!?' and len(SZO_RX.findall(resz)) >= 3) or kesobb
            if not mondatszeru:
                continue
            m = SZAMKEZDET_RX.match(cs.tiszta[:a + v], a + k)
            if m and cs.sablon_van(m.start(1)):
                ki.append((m.start(1), cs.kornyezet(m.start(1), 0, 80)))
    return ki


# --- 2. NEVELO_SZAM ---------------------------------------------------------------------------------------------------
_NEVELO_RX = re.compile(r'(?<![^\W_])([Aa]z?)[ \t]+(?=\S)')
_EZRES_ELVALASZTO = '\u00a0\u202f\u2009'      # az ezres tagolás elválasztója (a sima szóköz nem: kétértelmű)
_CSOPORTOS_SZAM_RX = re.compile(r'\d{1,3}(?:[%s]\d{3})+(?!\d)' % _EZRES_ELVALASZTO)


def _nevelo_szam(cs):
    ki = []
    for m in _NEVELO_RX.finditer(cs.tiszta):
        if not cs.sablon_van(m.start(1)):
            continue
        utana = cs.tiszta[m.end():].lstrip(_NEVELO_NYITO)
        varhato = None
        if utana[:1].isdigit():
            g = _CSOPORTOS_SZAM_RX.match(utana)
            varhato = nevelo(re.sub(r'\D', '', g.group(0)) if g else utana)
        elif utana[:1].isupper():
            k = cs.konyv.utan.match(utana)
            if k:
                varhato = nevelo(k.group('k'))
        if varhato and m.group(1).lower() != varhato:
            ki.append((m.start(1), '„%s” helyett „%s”: %s' % (
                m.group(1), varhato, cs.kornyezet(m.start(1), 10, 40))[:100]))
    return ki


_NEVELO_NYITO = _NYITO


# --- 3. NAGYBETU_NEVELO -----------------------------------------------------------------------------------------------
_NAGY_NEVELO_RX = re.compile(r'(?<![^\W_])(Az?)(?![^\W_])')


def _nagybetu_nevelo(cs):
    ki = []
    for m in _NAGY_NEVELO_RX.finditer(cs.tiszta):
        if not cs.sablon_van(m.start(1)):
            continue
        kozvetlen = cs.tiszta[m.end():m.end() + 1]
        if kozvetlen in (')', '.', ':'):
            continue
        if m.group(1) == 'A' and cs.tiszta[m.end():].lstrip(' \t')[:1].isdigit():
            continue
        kezdet, elozo = _elozo_karakter(cs, m.start())
        if kezdet:
            continue
        if elozo and (elozo.isalnum() or elozo in ',;)”'):
            ki.append((m.start(1), cs.kornyezet(m.start(1), 30, 50)))
    return ki


_NEM_LATHATO = (JELOLES, MEGJEGYZES, Fajta.HORGONY)
_BETUJEL_RX = re.compile(r'\(\w{1,3}\)')
_BETUJEL_SOR_RX = re.compile(r'^\s*(?:[-*]\s+)?\(\w{1,3}\)\s*$')


def _elozo_karakter(cs, hely):
    """(mondatkezdet, az előző jelentő karakter): az `A`/`Az` (a `hely`-en) mondatkezdet-e: (1) mondatzáró írásjel + záró idézőjel előzi; (2) a visszafelé
    keresésben a JELOLES, MEGJEGYZES, HORGONY karakterek kimaradnak, és sor- vagy cellaelejére jutunk (a cellahatár `|`
    maga JELOLES), vagy a kihagyott jelölés betűjel (`(a)`); fajta-térkép nélkül a sor eleji betűjel is az."""
    szoveg = cs.sor.szoveg
    if _BETUJEL_SOR_RX.match(szoveg[:hely]):
        return True, ''
    fajta = {}
    for k, v, f in cs.sor.tartomanyok:
        if f in _NEM_LATHATO:
            for i in range(k, min(v, len(szoveg))):
                fajta[i] = f
    i, kihagyott = hely - 1, []
    while i >= 0:
        if szoveg[i] == '|' and not (i > 0 and szoveg[i - 1] == '\\'):
            return True, ''                  # a nem escape-elt `|` cellaelejét jelent, fajtától függetlenül
        if szoveg[i] not in ' \t' and i not in fajta:
            break
        kihagyott.append(szoveg[i])
        i -= 1
    if i < 0:
        return True, ''
    if _BETUJEL_RX.search(''.join(reversed(kihagyott))) and any(j in fajta for j in range(i + 1, hely)):
        return True, ''
    return (szoveg[i] in '”’"»' and i > 0 and szoveg[i - 1] in '.!?…'), szoveg[i]


# --- 4. STRONG_SZO ----------------------------------------------------------------------------------------------------
_STRONG_RX = re.compile(r'(?<!\w)[HG]\d{1,5}[a-z]?(?!\w)')
_STRONGOK_CELLA_RX = re.compile(r'[HG]\d{1,5}[a-z]?(?:[\s,;/+&–-]+[HG]\d{1,5}[a-z]?)*')
_NEVELO_ELOTT_RX = re.compile(r'(?<![^\W_])[Aa]z?[ \t]+$')
_SZO_UTAN_RX = re.compile(r'\s+sz[óa]\w*')


def _strong_szo(cs):
    ki = {}
    for m in _STRONG_RX.finditer(cs.lathato):
        if _NEVELO_ELOTT_RX.search(cs.lathato[:m.start()]):
            ki[m.start()] = 'névelő előzi'
        elif _SZO_UTAN_RX.match(cs.lathato[m.end():]):
            ki[m.start()] = 'szó követi'
    if cs.szerep == 'adat' and cs.fej is not None:
        fejek = [cs.fej.tiszta[a:b].lower() for _o, a, b in _cellak(cs.fej)]
        for o, a, b in _cellak(cs):
            if o >= len(fejek) or 'szó' not in fejek[o] or 'strong' in fejek[o]:
                continue
            tartalom = cs.tiszta[a:b].strip()
            if tartalom and _STRONGOK_CELLA_RX.fullmatch(tartalom):
                p = a + cs.tiszta[a:b].index(tartalom[0])
                if not cs.lathato[p].isspace():
                    ki.setdefault(p, 'a „szó” oszlopban Strong-szám')
    return [(p, '%s: %s' % (ok, cs.kornyezet(p, 25, 55))[:100]) for p, ok in sorted(ki.items())]


# --- 5. ISMETLES ------------------------------------------------------------------------------------------------------
def _szoismetles(cs):
    ki = []
    szavak = list(SZO_RX.finditer(cs.tiszta))
    for a, b in zip(szavak, szavak[1:]):
        if a.group(0).lower() != b.group(0).lower() or sum(c.isalpha() for c in a.group(0)) < 2:
            continue
        koz = cs.sor.szoveg[a.end():b.start()]
        if not koz or koz.strip():
            continue
        if cs.sablon_van(a.start()) or cs.sablon_van(b.start()):
            ki.append((a.start(), 'szó kétszer: %s' % cs.kornyezet(a.start(), 20, 50)))
    return ki


_FELKOVER_CIM_RX = re.compile(r'^\s*\*\*[^*]+\*\*\s*:?\s*$')     # a csak félkövér sor szerkezeti alcím


def _mondat_ismetlesek(sorok):
    """[(sor, oszlop, reszlet)]: az ugyanabban a szakaszban (két `## ` között) legalább kétszer álló, legalább 6 szavas
    mondat (nem táblás sor, legalább egy SABLON karakterrel); egyszer, a sorszámokkal. A kulcs a TELJES mondat
    szósorozata (idézettel együtt: ugyanaz a mondat kétszer); a feltétel: az idézet kimaszkolása után is legalább 6
    szó marad (a szótári idézet nem mérődik), és van SABLON karakter. A csak idézetben különböző mondatok nem azonosak."""
    ki, szakasz = [], {}

    def lezar():
        for kulcs, helyek in szakasz.items():
            if len(helyek) >= 2:
                (n, o, mondat) = helyek[0]
                elo = 'sorok: %s — ' % ', '.join(str(h[0]) for h in helyek[:6])
                ki.append((n, o, (elo + mondat)[:100]))
        szakasz.clear()

    for cs in sorok:
        szoveg = cs.sor.szoveg
        if szoveg.startswith('## '):
            lezar()
            continue
        if cs.szerep is not None or szoveg.lstrip().startswith('#') or _FELKOVER_CIM_RX.match(szoveg):
            continue
        for k, v in _mondatok(cs):
            szavak = tuple(w.lower() for w in SZO_RX.findall(cs.tiszta[k:v]))
            maszkolt = SZO_RX.findall(cs.idezet_nelkul[k:v])
            if len(maszkolt) >= 6 and cs.sablon[k:v].strip():
                szakasz.setdefault(szavak, []).append((cs.n, k, ' '.join(cs.tiszta[k:v].split())))
    lezar()
    return ki


# --- 6. SZAM_EGYEZTETES -----------------------------------------------------------------------------------------------
def _szam_rx(szam):
    return re.compile(r'(?<![\w.,:–/\-])%s(?![\w%%/–\-]|[.,:]\d|[%s]\d{3}(?!\d)|\.\s+[a-záéíóöőúüű])'
                      % (szam, _EZRES_ELVALASZTO))


_NULLA_RX, _EGY_RX = _szam_rx('0'), _szam_rx('1')
_KVANTOR_RX = re.compile(r'(?<![^\W_])(?:mind|mindkét\w*|mindegyik\w*|közülük|valamennyi\w*|összes\w*)(?![^\W_])',
                         re.I)
_KVANTOR_SABLON_RX = re.compile(
    r'(?<![^\W_])(?:mind|mindkét\w*|mindegyik\w*|közülük|közül|valamennyi\w*|összes\w*|további|száma)(?![^\W_])', re.I)
_SZAMA_ELOTT_RX = re.compile(r'száma\s+$')
_TOVABBI_ELOTT_RX = re.compile(r'további\s+$')
_KOZUL_UTAN_RX = re.compile(r'\s+\w+\s+közül(?![^\W_])')


def _szam_tokenek(cs, k, v, rx):
    ki = []
    for m in rx.finditer(cs.tiszta[:v], k):
        if cs.konyv.igehely_elott.search(cs.tiszta[k:m.start()]) or not cs.sablon_van(m.start()):
            continue
        ki.append(m.start())
    return ki


def _szam_egyeztetes(cs, sablonok):
    """[(hely, reszlet, mondat-kezdet)]: legfeljebb egy találat mondatonként."""
    ki = []
    if cs.szerep is not None:
        return ki
    for k, v in _mondatok(cs):
        nullak = _szam_tokenek(cs, k, v, _NULLA_RX)
        if nullak:
            ki.append((nullak[0], 'nulla: ' + cs.kornyezet(nullak[0], 25, 55), k))
            continue
        egyek = [p for p in _szam_tokenek(cs, k, v, _EGY_RX)
                 if cs.tiszta[k:p].count('(') <= cs.tiszta[k:p].count(')')]    # a zárójelen belüli szám nem számít
        if not egyek:
            continue
        mondat = cs.tiszta[k:v]
        kvantor = _KVANTOR_RX.search(mondat)
        hely = None
        for p in egyek:
            if (_SZAMA_ELOTT_RX.search(cs.tiszta[k:p]) or _TOVABBI_ELOTT_RX.search(cs.tiszta[k:p])
                    or _KOZUL_UTAN_RX.match(cs.tiszta[p + 1:v])):
                hely = p
                break
        if hely is None and kvantor:
            hely = egyek[0]
        if hely is not None:
            ki.append((hely, 'egy: ' + cs.kornyezet(hely, 25, 55), k))
    return ki


def _szam_nyommal(cs, sablonok, regex_helyek):
    ki = []
    if cs.szerep is not None or not sablonok:
        return ki
    for e in cs.nyom:
        kez, veg, hivas = e[0], e[1], e[2]
        if any(kez <= p < veg for p in regex_helyek):
            continue
        mondat = sablonok.get(hivas.kulcs)
        mondat = getattr(mondat, 'mondat', mondat)
        if not isinstance(mondat, str) or not _KVANTOR_SABLON_RX.search(mondat):
            continue
        for nev, tipus, _kiirt, osztaly in hivas.ertekek:
            if re.search(r'\{%s(?:\|[^}]*)?\}%%' % re.escape(nev), mondat):
                continue                     # a `{nev}%` százalék, nem elemszám
            if re.search(r'\{%s(?:\|[^}]*)?\}\.(?:[ \t]+[a-záéíóöőúüű{]|\{)' % re.escape(nev), mondat):
                continue                     # a `{nev}.` sorszám („1. szócikk a 2 közül”), nem elemszám
            if _szamos(tipus, tizedes=False) and osztaly in ('0', '1'):
                ki.append((kez, '%s [%s=%s]' % (cs.kornyezet(kez, 0, 70), nev, osztaly)))
                break
    return ki


# --- 7. ALLITAS_SZAM --------------------------------------------------------------------------------------------------
_ALLITO_RX = re.compile(
    r'(?<![^\W_])(?:minden\w*|mind|mindegyik\w*|mindkét\w*|valamennyi\w*|összes(?!en(?![^\W_]))\w*|csak|kizárólag\w*|egyik\w* sem|'
    r'sehol|soha|egyetlen\w*|egyedül)(?![^\W_])', re.I)
_NEM_ELOTT_RX = re.compile(r'(?<![^\W_])nem\s+$', re.I)


def _szamos(tipus, tizedes=True):
    """A paraméter típusa számot hordoz-e: `szam`, `tizedes` (ha kérik) vagy `lista…` (a nyom `lista(igehely)` alakban
    írja)."""
    return tipus == 'szam' or tipus.startswith('lista') or (tizedes and tipus == 'tizedes')


_STATIKUS_SZAKASZ_RX = re.compile(r'(?:\d+\.\s*)?(?:Jelmagyarázat|Kolofon)', re.I)


def _mondaton_belul(cs, h, k, v):
    """A `h` nyomtartomány (a szóközök nélkül) teljesen a `k..v` mondatba esik-e."""
    reszek = cs.tiszta[h[0]:h[1]]
    kezdet = h[0] + len(reszek) - len(reszek.lstrip())
    veg = h[0] + len(reszek.rstrip())
    return kezdet >= k and veg <= v + 1


def _allitas_szam(cs):
    ki = []
    if cs.szerep in ('fej', 'elv'):
        return ki
    for k, v in _mondatok(cs, tablat_is=True):
        talalt = None
        for m in _ALLITO_RX.finditer(cs.sablon[:v], k):
            if _NEM_ELOTT_RX.search(cs.sablon[k:m.start()]):
                continue                     # a tagadott állítás („nem csak”, „nem kizárólagos”) nem találat
            talalt = m
            break
        if talalt is None:
            continue
        o, szo = talalt.start(), ' '.join(talalt.group(0).split())
        hivasok = cs.hivasok(o)
        statikus = _STATIKUS_SZAKASZ_RX.match(cs.szakasz)
        if hivasok:
            # a legbelsőtől kifelé az első, számos paraméterrel bíró hívás dönt, de csak az állító szót hordozó hívás és
            # a mondaton belüli őse (amelynek a szövege teljesen a mondatba esik); a mondaton kívüli ős számos
            # paramétere sem nem igazol, sem nem vádol
            bent = [h for i, h in enumerate(hivasok) if i == 0 or _mondaton_belul(cs, h, k, v)]
            kint = [h for h in hivasok if h not in bent]
            ertekek = next(([x for x in h[2].ertekek if _szamos(x[1])] for h in bent
                            if any(_szamos(x[1]) for x in h[2].ertekek)), [])
            if ertekek:
                if not any(x[3] == '0' for x in ertekek):
                    continue                 # '1': a SZAM_EGYEZTETES; 'tobb': a kapu vakfoltja
                eset = 'osztály 0'
            elif any(_szamos(x[1]) for h in kint for x in h[2].ertekek) or statikus:
                continue                     # nincs találat: a mondaton kívüli ős száma; a jelmagyarázat és a kolofon
                                             # statikus módszertani szövege nem állít az adatról
            else:
                eset = 'nincs szám'
        elif re.search(r'\d', cs.tiszta[k:v]) or statikus:
            continue
        else:
            eset = 'nincs szám'
        ki.append((o, '%s [%s: %s]' % (cs.kornyezet(o, 25, 45)[:68], szo, eset)))
    return ki


# --- 8. BDB_PELDA_CIMKE -----------------------------------------------------------------------------------------------
_PELDA_MELLEKMONDAT_RX = re.compile(
    r',\s*(?:amely|amelyet|amelyben|amelynek|amelyek|aki|akit|akinek|akik|ami|amit|aminek|ahol|amikor)\b[^,]*$')
"""A záró vonatkozó mellékmondat: a szakasz első példájának leírása, nem a jelentésé (F269, HF01). A lapgen bemeneti
rétegének `gerinc.pelda_mellekmondat_nelkul` szabályával azonos minta (a kapu nem importálja a bemeneti réteget)."""
_CIMKE_HIVAS = 'e2.jelentes.cimke'
_BDB_IDEZET = 'idezet:B18'


_OLV_SOR = ('s4.p2.olv.sor.gondolatjel', 's4.p2.olv.sor.szokoz')


def _bdb_pelda_cimke(cs):
    """A jelentéscímke (`e2.jelentes.cimke`) és a 4.2-es kártya olvasói sorának (`s4.p2.olv.sor.*`) címke nélküli BDB-
    glosszája (`idezet:B18`) nem zárulhat vonatkozó mellékmondattal (F269, HF01; F270, HF-K4). A kézi címke
    (`proza:cimke_hu`) nem `idezet:B18`, az nem mérődik."""
    ki = []
    helyek = [(e, 'a címkében') for e in cs.nyom if e[2].kulcs == _CIMKE_HIVAS]
    helyek += [(e, 'a kártya glosszájában') for e in cs.nyom if e[2].kulcs in _OLV_SOR]
    for e in cs.nyom_mind:
        if e[2].kulcs != _BDB_IDEZET:
            continue
        hol = next((h for c, h in helyek if c[0] <= e[0] and e[1] <= c[1]), None)
        if hol is None:
            continue
        szoveg = cs.tiszta[e[0]:e[1]].strip()
        if _PELDA_MELLEKMONDAT_RX.search(szoveg):
            ki.append((e[0], 'vonatkozó mellékmondat %s: %s' % (hol, ' '.join(szoveg.split()))))
    return ki


# --- 9. IGEHELY_SORREND -----------------------------------------------------------------------------
def _igehely_elemek(hivas):
    """[(tipus, [(Igehely|None, nyers)])]: a hívás igehely vagy igehelylista értékei; az értelmezhetetlen (pl. tartomány)
    elem Igehelye None."""
    ki = []
    for _nev, tipus, szoveg, _osztaly in hivas.ertekek:
        if tipus == 'igehely':
            elemek = [szoveg]
        elif tipus == 'lista(igehely)':
            elemek = [x for x in str(szoveg).split(', ') if x.strip()]
        else:
            continue
        ertelmezett = []
        for x in elemek:
            try:
                ertelmezett.append((Igehely(x.strip()), x.strip()))
            except SzovegHiba:
                ertelmezett.append((None, x.strip()))
        ki.append((tipus, ertelmezett))
    return ki


def _igehely_sorrend(cs, konyvek, lattak):
    """[(hely, részlet)]: hívásonként legfeljebb egy találat, akkor is, ha a hívás több sorra esik (az első során): a
    `lattak` a már mért hívások azonosítóinak halmaza (a hívó adja, sorokon át)."""
    ki = []
    if not konyvek:
        return ki
    sorszam = {k: i for i, k in enumerate(konyvek)}
    for e in cs.nyom_mind:
        if id(e[2]) in lattak:
            continue
        for tipus, elemek in _igehely_elemek(e[2]):
            if tipus != 'lista(igehely)':
                continue
            elozo = None
            for h, _nyers in elemek:
                if h is None or h.konyv not in sorszam:
                    continue
                kulcs = (sorszam[h.konyv], h.fejezet, h.vers)
                if elozo is not None and kulcs < elozo[0]:
                    ki.append((e[0], 'nem kánoni sorrend: %s → %s' % (elozo[1].kod, h.kod)))
                    lattak.add(id(e[2]))
                    break
                elozo = (kulcs, h)
    return ki


# --- 10. IGEHELY_KONYV ---------------------------------------------------------------------------------------------
_KONYV_NEV_RX = re.compile(r'^(\d?[^\W\d_]+)\.?\s+\d')


def _konyv_nev(h, nyers):
    """Az elem könyvrövidítése: az értelmezett igehelyé; a tartományé (amelyet az `Igehely` nem fogad el) az elejéről."""
    if h is not None:
        return h.konyv
    m = _KONYV_NEV_RX.match(nyers)
    return m.group(1) if m else None


def _igehely_konyv(cs, konyvek):
    ki = []
    if not konyvek:
        return ki
    ismert = frozenset(konyvek)
    for e in cs.nyom_mind:
        for _tipus, elemek in _igehely_elemek(e[2]):
            rossz = next((nyers for h, nyers in elemek if _konyv_nev(h, nyers) not in ismert | {None}), None)
            if rossz is not None:
                ki.append((e[0], 'ismeretlen könyv: %s' % rossz))
                break
    return ki


# --- 11. CSOPORT_ELSO -------------------------------------------------------------------------------------------------
_CSOPORT_MONDATOK = ('k3.miert.teljesseg.halo.csoport', 'k3.miert.teljesseg.csoport')
_HELY_HIVASOK = ('s6.hely', 'k3.hely.tartomany')


def _ertek(hivas, nev):
    return next((szoveg for n, _tipus, szoveg, _osztaly in hivas.ertekek if n == nev), None)


def _csoport_elso(cs, konyvek, csoportok):
    """A sor „közülük itt az első szerepel” mondata (a csoportos sor „Miért” cellája) igaz-e: a sor helye a megnevezett
    elemszámú csoport kánoni első verse-e. A `csoportok` a hívótól: a motívum csoportjai, mindegyik az igehely-kódok
    halmaza; nélkülük (vagy könyvlista nélkül) a kapu nem talál."""
    ki = []
    if not konyvek or not csoportok:
        return ki
    sorszam = {k: i for i, k in enumerate(konyvek)}

    def kulcs(kod):
        try:
            h = Igehely(kod)
        except SzovegHiba:
            return (len(sorszam), 0, 0)
        return (sorszam.get(h.konyv, len(sorszam)), h.fejezet, h.vers)

    hely = next((_ertek(e[2], 'hely') for e in cs.nyom_mind if e[2].kulcs in _HELY_HIVASOK), None)
    if hely is None:
        return ki
    hely = str(hely).strip()
    for e in cs.nyom_mind:
        if e[2].kulcs not in _CSOPORT_MONDATOK:
            continue
        szam = ''.join(c for c in str(_ertek(e[2], 'n') or '') if c.isdigit())
        if not szam:
            continue
        n = int(szam)
        tagja = [c for c in csoportok if len(c) == n and hely in c]
        if any(min(c, key=kulcs) == hely for c in tagja):
            continue
        ki.append((e[0], '%s: %s' % (hely, 'nem az %d verses csoport első verse' % n if tagja
                                      else 'nincs ilyen (%d verses) csoport' % n)))
    return ki


# --- 12-15. a kereszt-soros fajták (F270) ----------------------------------------------------------------------------
_KARTYA_CIM_HEBER, _KARTYA_CIM_GOROG = 's4.p2.cim.heber', 's4.p2.cim.gorog'
_HELYEIN = ('s4.p2.helyein.csoport', 's4.p2.helyein.nem_idezi', 's4.p2.helyein.tartomany', 's4.p2.helyein.pont_nelkul')
_KARTYA_VERS, _KARTYA_VERS_RESZ = 's4.p2.vers', 's4.p2.vers.resz'
_LXX_SZO = ('s4.p6.szo', 's4.p6.szo.nincs_par', 's4.p6.szo.ures', 's4.p6.szo.nincs_par.ures')
_NYELVI_SOR = ('s4.p9.sor.heber', 's4.p9.sor.gorog')
_HAMIS_SOR, _HAMIS_VERS = 's4.p14.konyv_sor', ('s4.p14.vers', 's4.p14.vers.szoval')
_MONDATOK_2 = ('e2.igehely_link', 'e2.strong', 'e2.jelentes.nincs_hozzarendeles', 'e2.jelentes.tokenenkent')
_NINCS_HOZZARENDELES = '—'


def _poz(e):
    return (e[0], -e[1])


def _hivasok(cs, kulcsok):
    """A sor nyomtartományai a megadott kulcsokkal, a sorban elfoglalt helyük szerint."""
    return sorted((e for e in cs.nyom_mind if e[2].kulcs in kulcsok), key=_poz)


def _szamertek(hivas, nev):
    szam = ''.join(c for c in str(_ertek(hivas, nev) or '') if c.isdigit())
    return int(szam) if szam else None


def _strong_lista(szoveg):
    return [x.strip() for x in str(szoveg or '').split('+') if x.strip()]


def _kartya_versek(cs, e):
    """[(oszlop, vers kódja)]: az `e` helyein-hívás tartományában álló versek (`s4.p2.vers` teljes igehely,
    `s4.p2.vers.resz` a megelőző teljes vers könyvével)."""
    ki, konyv = [], None
    for x in _hivasok(cs, (_KARTYA_VERS, _KARTYA_VERS_RESZ)):
        if not (e[0] <= x[0] and x[1] <= e[1]):
            continue
        szoveg = str(_ertek(x[2], 'vers') or '').strip()
        if x[2].kulcs == _KARTYA_VERS:
            kod = szoveg
            konyv = kod.rsplit(' ', 1)[0] if ' ' in kod else None
        elif konyv is not None:
            kod = '%s %s' % (konyv, szoveg)
        else:
            continue
        ki.append((x[0], kod))
    return ki


def _kartya_helyek(cs_sorok):
    """[(sor, a kártya Strong-kódja, a helyein-hívás, [(oszlop, vers kódja)])]: a kártya szavát az utolsó előtte álló
    `s4.p2.cim.heber` / `s4.p2.cim.gorog` hívás adja (a sorok rendjében)."""
    ki, strong = [], None
    for cs in cs_sorok:
        for e in _hivasok(cs, (_KARTYA_CIM_HEBER, _KARTYA_CIM_GOROG) + _HELYEIN):
            if e[2].kulcs in (_KARTYA_CIM_HEBER, _KARTYA_CIM_GOROG):
                strong = str(_ertek(e[2], 'strong') or '').strip() or None
            elif strong is not None:
                ki.append((cs, strong, e, _kartya_versek(cs, e)))
    return ki


def _nem_allo_szo(cs_sorok, szo_all):
    """[(sor száma, oszlop, részlet)]: a kártya helyein-mondataiban álló vers, amelyben a kártya héber szava nem áll."""
    ki = []
    if szo_all is None:
        return ki
    for cs, strong, _e, versek in _kartya_helyek(cs_sorok):
        if not strong.startswith('H'):
            continue
        for o, kod in versek:
            if not szo_all(strong, kod):
                ki.append((cs.n, o, 'a(z) %s szó nem áll a(z) %s versben' % (strong, kod)))
    return ki


def _szo_parok(cs_sorok):
    """[(a 4.8 sor szava, Strong-kód)] a 4.8 sorokból (héber és görög)."""
    ki = []
    for cs in cs_sorok:
        for e in _hivasok(cs, _NYELVI_SOR):
            szo, strong = str(_ertek(e[2], 'szo') or '').strip(), str(_ertek(e[2], 'strong') or '').strip()
            if szo and strong:
                ki.append((szo, strong))
    return ki


def _egy_strong(szoveg, parok):
    """A szöveghez tartozó egyetlen Strong-kód a 4.8 párokból (a 4.8 `szo` szövege benne van a szövegben); None, ha
    nulla vagy több (bizonytalan) a találat."""
    talalt = {strong for szo, strong in parok if szo in szoveg}
    return next(iter(talalt)) if len(talalt) == 1 else None


def _tabla2_versek(cs_sorok, versek, szo_all):
    """({Strong: [vers kódja, …]} a héber szavakra, {(Strong, vers)} a „—” párok): a 2. tábla soraiból. Soronként a sor
    helye (`e2.igehely_link`) kibontva; egy szó versei: azok, amelyekben a szó áll (`szo_all`); ha a sor egyik versében
    sem áll, a sor minden verse (konzervatív). A „—”: egyszavas sor `e2.jelentes.nincs_hozzarendeles` hívása, vagy a
    `e2.jelentes.tokenenkent` „—” tartalmú tokenje; csak egyverses sorban."""
    szavak, nincs = {}, set()
    for cs in cs_sorok:
        hely = next((_ertek(e[2], 'hely') for e in _hivasok(cs, ('e2.igehely_link',))), None)
        if hely is None:
            continue
        strongok = next((_strong_lista(_ertek(e[2], 'strongok')) for e in _hivasok(cs, ('e2.strong',))), [])
        kibontva = tuple(versek(str(hely).strip()))
        for st in strongok:
            if not st.startswith('H'):
                continue
            allo = [v for v in kibontva if szo_all(st, v)]
            szavak.setdefault(st, []).extend(allo or kibontva)
        if len(kibontva) != 1:
            continue
        for e in _hivasok(cs, ('e2.jelentes.nincs_hozzarendeles',)):
            if len(strongok) == 1:
                nincs.add((strongok[0], kibontva[0]))
        for e in _hivasok(cs, ('e2.jelentes.tokenenkent',)):
            if str(_ertek(e[2], 'tartalom') or '').strip() == _NINCS_HOZZARENDELES:
                nincs.add((str(_ertek(e[2], 'strong') or '').strip(), kibontva[0]))
    return szavak, nincs


def _szo_versszam(cs_sorok, versek, szo_all):
    """[(sor száma, oszlop, részlet)]: a 4.6 mondat `n` száma nem a szó elvárt versszáma (F270, HF13/HF14/HF33). A 4.6
    szavát a 4.8 sorával párosítja; bizonytalan párosításnál és a 2. táblában nem álló szónál nem mér."""
    ki = []
    if versek is None or szo_all is None:
        return ki
    szavak, _nincs = _tabla2_versek(cs_sorok, versek, szo_all)
    parok = [(szo, st) for cs in cs_sorok for e in _hivasok(cs, ('s4.p9.sor.heber',))
             for szo, st in [(str(_ertek(e[2], 'szo') or '').strip(), str(_ertek(e[2], 'strong') or '').strip())]
             if szo and st]
    for cs in cs_sorok:
        for e in _hivasok(cs, _LXX_SZO):
            n = _szamertek(e[2], 'n')
            strong = _egy_strong(str(_ertek(e[2], 'nev') or ''), parok)
            if n is None or strong is None or strong not in szavak:
                continue
            vart = len(szavak[strong])
            if n != vart:
                ki.append((cs.n, e[0], 'a(z) %s szó 4.6 mondata %d verset mond, a 2. táblában %d verse van'
                           % (strong, n, vart)))
    return ki


def _hamis_masik(cs_sorok, szo_all):
    """[(sor száma, oszlop, részlet)]: a 4.14 hamis listájának versében a motívum egy szava áll, de a zárójel nem
    nevezi meg, és nem a 4.14 kulcsszavas szava; vagy a zárójelben megnevezett szó a versben nem áll (F270, HF11)."""
    ki = []
    if szo_all is None:
        return ki
    parok = _szo_parok(cs_sorok)
    if not parok:
        return ki
    kulcs_szoveg = ' '.join(str(_ertek(e[2], nev) or '') for cs in cs_sorok
                            for e in _hivasok(cs, ('s4.p14.kulcs', 's4.p14.modszer'))
                            for nev in ('szo', 'nevek'))
    kulcsszavas = {st for szo, st in parok if szo in kulcs_szoveg}
    for cs in cs_sorok:
        for k in _hivasok(cs, (_HAMIS_SOR,)):
            konyv = str(_ertek(k[2], 'konyv') or '').strip()
            if not konyv:
                continue
            for x in _hivasok(cs, _HAMIS_VERS):
                if not (k[0] <= x[0] and x[1] <= k[1]):
                    continue
                kod = '%s %s' % (konyv, str(_ertek(x[2], 'vers') or '').strip())
                nevezett = str(_ertek(x[2], 'szavak') or '') if x[2].kulcs == 's4.p14.vers.szoval' else ''
                for szo, st in parok:
                    megnevezve = bool(nevezett) and szo in nevezett
                    all_ = szo_all(st, kod)
                    if all_ and not megnevezve and st not in kulcsszavas:
                        ki.append((cs.n, x[0], 'a(z) %s szó a(z) %s versben áll, a zárójel nem nevezi' % (st, kod)))
                    elif megnevezve and not all_:
                        ki.append((cs.n, x[0], 'a zárójel a(z) %s szót nevezi, de a(z) %s versben nem áll' % (st, kod)))
    return ki


def _pont_hozzarendeles(cs_sorok, versek, szo_all):
    """[(sor száma, oszlop, részlet)]: a kártya jelentésponthoz rendel egy (szó, vers) párt, amelyet a 2. tábla „—”-val
    jelöl (F270, HF12). Csak a `s4.p2.helyein.csoport` (jelentésponthoz rendelt versek) mondatát méri."""
    ki = []
    if versek is None or szo_all is None:
        return ki
    _szavak, nincs = _tabla2_versek(cs_sorok, versek, szo_all)
    if not nincs:
        return ki
    for cs, strong, e, vv in _kartya_helyek(cs_sorok):
        if e[2].kulcs != 's4.p2.helyein.csoport':
            continue
        for o, kod in vv:
            if (strong, kod) in nincs:
                ki.append((cs.n, o, 'a 2. tábla a(z) %s szó %s versét „—”-val jelöli, a kártya jelentésponthoz rendeli'
                           % (strong, kod)))
    return ki


# --- 16-22. a F270 2. szakaszának kapui (a kész lapot nézik) -----------------------------------------------------------
_SZO_LINK_RX = re.compile(r'\(/szo/(G\d+)\)')
_GOROG_SZO_RX = re.compile('[Ͱ-Ͽἀ-῿]+')
_CSALAD, _PONTOS_HEBER = 's4.p7.csalad', 's4.p7.pontos.heber'
_ZARO_GOROG = ('s4.p7.zaro.tobbi', 's4.p7.zaro.mind')
_MARK = 's4.p2.jel.mark'
_KOV_KULCSSZO = ('s4.p14.kov.egy', 's4.p14.kov.egy.hiany', 's4.p14.kov.elem', 's4.p14.kov.elem.hiany')
_KOV_EGYUTT = 's4.p14.kov.egyutt'
_IDEZETT_RX = re.compile('„([^”]+)”')
_EREDET_NINCS_GYOK = 's4.p8.eredet.bdb_gyok.nincs'
_IRAS_NELKUL_ELO = 's4.p8.rokon.megj.iras'


def _homograf_szolap(cs, homograf):
    """[(hely, részlet)]: a `/szo/G…` hivatkozás, amelynek Strong-száma a hívó által adott tulajdonnévi homográf halmazban
    van (F270, HF35–HF37). A halmaz: `{'G4195', …}` (a hívó adja; a generátor `lemma_tulajdonnevi` szabályából)."""
    if not homograf:
        return []
    return [(m.start(), 'tulajdonnévi homográf szólapja: %s' % m.group(1))
            for m in _SZO_LINK_RX.finditer(cs.sor.szoveg) if m.group(1) in homograf]


def _gorog_tokenek(szoveg):
    return {t for t in _GOROG_SZO_RX.findall(unicodedata.normalize('NFC', str(szoveg or '')))}


def _csalad_pontos(cs_sorok):
    """[(sor száma, oszlop, részlet)]: a 4.7 egy bekezdésében a szócsalád (`s4.p7.csalad`) tagja ugyanott pontos
    megfelelőként (`s4.p7.pontos.heber*`) is áll (F270, HF38)."""
    ki = []
    for cs in cs_sorok:
        pontos = set()
        for e in cs.nyom_mind:
            if e[2].kulcs.startswith(_PONTOS_HEBER):
                pontos |= _gorog_tokenek(_ertek(e[2], 'megfelelok'))
        if not pontos:
            continue
        for e in _hivasok(cs, (_CSALAD,)):
            kozos = sorted(_gorog_tokenek(_ertek(e[2], 'tagok')) & pontos)
            if kozos:
                ki.append((cs.n, e[0], 'a szócsalád tagja pontos megfelelőként is áll: %s' % ', '.join(kozos)))
    return ki


_P7_GOROG_MONDAT = ('s4.p7.bevezeto.gorog', 's4.p7.pontos.gorog', 's4.p7.csalad.gorog')


def _p7_gorog_sor(cs):
    """A 4.7 görög részének mondatsora (a bevezető, a pontos és a családmondat; a táblák nem: azok a görög szó összes
    héber megfelelőjét sorolják, nem a rész mondatai)."""
    return cs.szerep is None and any(e[2].kulcs.startswith(_P7_GOROG_MONDAT) for e in cs.nyom_mind)


def _zaro_csalad(cs_sorok):
    """[(sor száma, oszlop, részlet)]: ha a 4.7 héber részén szócsalád (`s4.p7.csalad`) áll, a görög részén pedig zárómondat
    (`s4.p7.zaro.tobbi` / `.mind`), a családmondat minden görög tagjának szerepelnie kell a görög rész valamelyik
    mondatában (a görög rész: a `s4.p7.….gorog…` hívású sorok; F270, HF39)."""
    ki = []
    gorog = [cs for cs in cs_sorok if _p7_gorog_sor(cs)]
    zarok = [(cs, e) for cs in gorog for e in _hivasok(cs, _ZARO_GOROG)]
    if not zarok:
        return ki
    szoveg = ' '.join(unicodedata.normalize('NFC', cs.tiszta) for cs in gorog)
    van = _gorog_tokenek(szoveg)
    cs0, e0 = zarok[0]
    for cs in cs_sorok:
        for e in _hivasok(cs, (_CSALAD,)):
            hianyzik = sorted(_gorog_tokenek(_ertek(e[2], 'tagok')) - van)
            if hianyzik:
                ki.append((cs0.n, e0[0], 'a szócsalád görög tagja nem áll a görög részen: %s' % ', '.join(hianyzik)))
    return ki


def _mark_motivumvers(cs, motivum_versek):
    """[(hely, részlet)]: a 4.2 „a motívum helye” jelölés (`s4.p2.jel.mark`) verse nincs a motívum versei között
    (F270, HF30). A `motivum_versek` (a hívó adja): a motívum helyeinek igehely-kódjai; nélküle a kapu nem talál."""
    if not motivum_versek:
        return []
    return [(e[0], 'a jelölt vers nem a motívum helye: %s' % vers)
            for e in _hivasok(cs, (_MARK,))
            for vers in [str(_ertek(e[2], 'vers') or '').strip()] if vers and vers not in motivum_versek]


def _kulcsszo(hivas, nev='kulcsszo'):
    m = _IDEZETT_RX.search(str(_ertek(hivas, nev) or ''))
    return m.group(1) if m else None


def _karoli_keres(cs, karoli_talalat):
    """[(hely, részlet)]: a 4.14 keresési mondata (F270, K8): ugyanaz a kulcsszó kétszer nem áll; minden elemben
    `motivum ≤ talalat`; az „együtt” elem `talalat`-ja legfeljebb a tagjaié közül a legkisebb; ha a hívó számlálót ad
    (`karoli_talalat(kulcsszavak) -> int`, kulcsszavak: egy szó vagy a szavak tuple-je, együtt keresve), a `talalat`
    azzal egyezik. A kulcsszavakat a nyom értékeiből veszi (az idézőjeles szavakból), nem a mondat szövegéből."""
    ki, lattak, szamok = [], set(), {}
    for e in _hivasok(cs, _KOV_KULCSSZO):
        szo, talalat, motivum = _kulcsszo(e[2]), _szamertek(e[2], 'talalat'), _szamertek(e[2], 'motivum')
        if szo is None or talalat is None:
            continue
        if szo in lattak:
            ki.append((e[0], 'a(z) „%s” kulcsszó kétszer áll a mondatban' % szo))
        lattak.add(szo)
        szamok.setdefault(szo, talalat)
        if motivum is not None and motivum > talalat:
            ki.append((e[0], 'a(z) „%s” elemben a motívum helye (%d) több, mint a találat (%d)' % (szo, motivum, talalat)))
        if karoli_talalat is not None and karoli_talalat(szo) != talalat:
            ki.append((e[0], 'a(z) „%s” találata %d, a Károli-keresés %d' % (szo, talalat, karoli_talalat(szo))))
    for e in _hivasok(cs, (_KOV_EGYUTT,)):
        tagok = _IDEZETT_RX.findall(str(_ertek(e[2], 'kulcsszavak') or ''))
        talalat, motivum = _szamertek(e[2], 'talalat'), _szamertek(e[2], 'motivum')
        if len(tagok) != len(set(tagok)):
            ki.append((e[0], 'az együtt keresett kulcsszavak között kétszer áll egy szó: %s' % ', '.join(tagok)))
        if talalat is None or not tagok:
            continue
        if motivum is not None and motivum > talalat:
            ki.append((e[0], 'az együtt elemben a motívum helye (%d) több, mint a találat (%d)' % (motivum, talalat)))
        tagszamok = [szamok[t] for t in tagok if t in szamok]
        if tagszamok and talalat > min(tagszamok):
            ki.append((e[0], 'az együtt találata (%d) több, mint a tagjai közül a legkisebbé (%d)' % (talalat, min(tagszamok))))
        if karoli_talalat is not None and karoli_talalat(tuple(tagok)) != talalat:
            ki.append((e[0], 'az együtt találata %d, a Károli-keresés %d' % (talalat, karoli_talalat(tuple(tagok)))))
    return ki


def _benne(kulso, e):
    return kulso[0] <= e[0] and e[1] <= kulso[1]


def _eredet_gyok(cs_sorok):
    """[(sor száma, oszlop, részlet)]: a 4.8-ban egy szóhoz gyöksor (`s4.p8.heber.gyok`) és az eredetsorban
    „a BDB-ben nincs adat a gyökéről” (`s4.p8.eredet.bdb_gyok.nincs`) is áll (F270, HF40). A szót a `.sor` hívások
    `szo` értéke azonosítja."""
    ki, gyokos = [], set()
    for cs in cs_sorok:
        gyokok = _hivasok(cs, ('s4.p8.heber.gyok',))
        for e in _hivasok(cs, ('s4.p8.heber.sor',)):
            if any(_benne(e, g) for g in gyokok):
                gyokos.add(unicodedata.normalize('NFC', str(_ertek(e[2], 'szo') or '').strip()))
    for cs in cs_sorok:
        nincsek = _hivasok(cs, (_EREDET_NINCS_GYOK,))
        for e in _hivasok(cs, ('s4.p8.eredet.sor',)):
            szo = unicodedata.normalize('NFC', str(_ertek(e[2], 'szo') or '').strip())
            for n in nincsek:
                if szo in gyokos and _benne(e, n):
                    ki.append((cs.n, n[0], 'a(z) %s szónak van gyöksora, az eredetsor „nincs adat a gyökéről”-t mond' % szo))
    return ki


def _iras_nelkul(cs_sorok, irott_alak, strong_szohoz=None):
    """[(sor száma, oszlop, részlet)]: a 4.8 rokon nyelvi táblában „A BDB az alakot írás nélkül adja” megjegyzés olyan
    (Strong, nyelv) párra, amelyre a hívó által adott `irott_alak(strong, nyelv) -> bool` igaz (F270, HF41). A Strong a
    sor szavának (a „↳ szótő” soré a szótő) 4.9-es (szó, Strong) párjából jön; ha a szó a 4.9-ben nincs (a szótő nem a
    motívum szava), a hívó `strong_szohoz(szó szövege) -> Strong-kód | None` adja (nélküle a sor nem mérődik). A nyelv a
    nyelv-cella szövege; bizonytalan párosításnál nem mér."""
    ki = []
    if irott_alak is None:
        return ki
    parok = _szo_parok(cs_sorok)
    for cs in cs_sorok:
        if cs.szerep != 'adat':
            continue
        megjek = [e for e in cs.nyom_mind if e[2].kulcs.startswith(_IRAS_NELKUL_ELO)]
        cim = next(iter(_hivasok(cs, ('s4.p8.rokon.cim',))), None)
        szo = str(_ertek(cim[2], 'szo') or '') if cim else ''
        to = next(iter(_hivasok(cs, ('s4.p8.rokon.to.cim',))), None)   # a „↳ szótő” sor szava a szótő
        if to:
            szo = str(_ertek(to[2], 'to') or '')
        cellak = _cellak(cs)
        if not megjek or not szo or len(cellak) < 2:
            continue
        strong = _egy_strong(szo, parok) or (strong_szohoz(szo) if strong_szohoz else None)
        nyelv = cs.tiszta[cellak[1][1]:cellak[1][2]].strip()
        if strong is not None and nyelv and irott_alak(strong, nyelv):
            ki.append((cs.n, megjek[0][0], 'a(z) %s %s alakja írás nélkül szerepel, a BDB-gyorsítótárban írott alak áll'
                       % (strong, nyelv)))
    return ki


# --- a kapu -----------------------------------------------------------------------------------------------------------
def _konyv_rx(konyvek):
    return _KonyvRx(tuple(konyvek or ()))


def talalatok(sorok, sablonok=None, konyvek=None, csoportok=None, szo_all=None, versek=None, homograf=None,
              motivum_versek=None, karoli_talalat=None, irott_alak=None, strong_szohoz=None):
    """[Talalat]: a hét fajta találatai a kész lap sorain, sor és oszlop szerint rendezve. A `sablonok` (opcionális)
    `{sablonkulcs: sablonmondat}`: a nyommal mért 6. fajta (iv) pontjához. A `konyvek` a magyar könyvrövidítések
    (a hívó adja, a bemeneti réteg `b63_konyvek`-jéből; a kapu fájlt nem olvas): nélkülük a könyvrövidítés előtti
    névelő és az igehely előtti szám nem ismerhető fel. A `csoportok` (opcionális): a motívum csoportjai, mindegyik az
    igehely-kódok halmaza (a hívó adja; a kapu fájlt nem olvas): a 11. fajtához; nélkülük az nem talál. A `szo_all`
    (hívható: `(strong_kod, vers_kod) -> bool`, a szó áll-e a versben) a 12–15., a `versek` (hívható: `(igehely_kod) ->
    tuple(vers_kod)`, a tartomány Károli-versei) a 13. és 15. fajtához kell (a hívó adja); nélkülük azok nem találnak. A 16–22. fajtához (F270, 2. szakasz) a hívó adja: `homograf` (a tulajdonnévi
    homográf Strong-számok halmaza, `{'G4195', …}`), `motivum_versek` (a motívum helyeinek igehely-kódjai),
    `karoli_talalat` (`(kulcsszó | kulcsszavak tuple-je) -> int`, a kereső olvasó találata), `irott_alak`
    (`(Strong-kód, nyelv) -> bool`, a BDB-gyorsítótárban van-e írott alak), `strong_szohoz` (`szó szövege -> Strong-kód |
    None`: a 4.9-ben nem álló, szótő-sorbeli szóhoz); nélkülük az adott fajta nem talál (a nyomból
    mért, hívó-adat nélküli fajták — `CSALAD_PONTOS`, `ZARO_CSALAD`, a `KAROLI_KERESES` belső ellentmondásai,
    `EREDET_GYOK` — mindig mérnek)."""
    cs_sorok = _sorok(sorok, _konyv_rx(konyvek))
    ki, lattak = [], set()

    def fel(fajta, cs, o, reszlet):
        ki.append(Talalat(fajta, cs.n, o + 1, reszlet[:100], cs.kulcs(o)))

    for cs in cs_sorok:
        for o, r in _szamkezdet(cs):
            fel('SZAMKEZDET', cs, o, r)
        for o, r in _nevelo_szam(cs):
            fel('NEVELO_SZAM', cs, o, r)
        for o, r in _nagybetu_nevelo(cs):
            fel('NAGYBETU_NEVELO', cs, o, r)
        for o, r in _strong_szo(cs):
            fel('STRONG_SZO', cs, o, r)
        for o, r in _szoismetles(cs):
            fel('ISMETLES', cs, o, r)
        szam = _szam_egyeztetes(cs, sablonok)
        for o, r, _k in szam:
            fel('SZAM_EGYEZTETES', cs, o, r)
        for o, r in _szam_nyommal(cs, sablonok, [x[0] for x in szam]):
            fel('SZAM_EGYEZTETES', cs, o, r)
        for o, r in _allitas_szam(cs):
            fel('ALLITAS_SZAM', cs, o, r)
        for o, r in _bdb_pelda_cimke(cs):
            fel('BDB_PELDA_CIMKE', cs, o, r)
        for o, r in _igehely_sorrend(cs, konyvek, lattak):
            fel('IGEHELY_SORREND', cs, o, r)
        for o, r in _igehely_konyv(cs, konyvek):
            fel('IGEHELY_KONYV', cs, o, r)
        for o, r in _csoport_elso(cs, konyvek, csoportok):
            fel('CSOPORT_ELSO', cs, o, r)
        for o, r in _homograf_szolap(cs, homograf):
            fel('HOMOGRAF_SZOLAP', cs, o, r)
        for o, r in _mark_motivumvers(cs, motivum_versek):
            fel('MARK_MOTIVUMVERS', cs, o, r)
        for o, r in _karoli_keres(cs, karoli_talalat):
            fel('KAROLI_KERESES', cs, o, r)
    by_n = {cs.n: cs for cs in cs_sorok}
    for n, o, r in _mondat_ismetlesek(cs_sorok):
        fel('ISMETLES', by_n[n], o, r)
    for fajta, gyujto in (('NEM_ALLO_SZO', lambda: _nem_allo_szo(cs_sorok, szo_all)),
                          ('SZO_VERSSZAM', lambda: _szo_versszam(cs_sorok, versek, szo_all)),
                          ('HAMIS_MASIK', lambda: _hamis_masik(cs_sorok, szo_all)),
                          ('PONT_HOZZARENDELES', lambda: _pont_hozzarendeles(cs_sorok, versek, szo_all)),
                          ('CSALAD_PONTOS', lambda: _csalad_pontos(cs_sorok)),
                          ('ZARO_CSALAD', lambda: _zaro_csalad(cs_sorok)),
                          ('EREDET_GYOK', lambda: _eredet_gyok(cs_sorok)),
                          ('IRAS_NELKUL', lambda: _iras_nelkul(cs_sorok, irott_alak, strong_szohoz))):
        for n, o, r in gyujto():
            fel(fajta, by_n[n], o, r)
    sorrend = {f[0]: i for i, f in enumerate(FAJTAK)}
    return sorted(ki, key=lambda t: (t.sor, t.oszlop, sorrend[t.fajta]))


def fajtankent(talalatok_):
    """{fajta: darab}: minden fajtára (a 0 is)."""
    ki = {f[0]: 0 for f in FAJTAK}
    for t in talalatok_:
        ki[t.fajta] += 1
    return ki


def sorok_md(szoveg):
    """Nyers md-szövegből KeszSor-ok, minden sor teljes egészében SABLON (fajta-térkép nélküli lapra; az idézet-kivétel
    ilyenkor nem érvényesül)."""
    return [KeszSor(s, ((0, len(s), Fajta.SABLON),) if s else ()) for s in szoveg.split('\n')]
