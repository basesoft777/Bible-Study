"""lapgen.bemenet.nyelvi_hatter — a 4.8 pont (Nyelvi háttér) görög részének bemenetei.

Bemenetek: B25 (a lexikon szótári hivatkozástáblája: melyik szóhoz melyik szótárnak van szócikke), B26 (az LSJ
teljes szövege: a javítás-sor lenyomatának őre), B77 (az LSJ forrás-javítása: a modul pótszöveg-soraihoz rendelt
döntés, SEMA 2.75), B37 (az LXX-fordítói döntések: a motívum verseiben megnevezett görög szavak, a rokon szavak
forrása).

Az LSJ-szócikk helyzete a javítás-táblából jön, nem a nyers szövegből (PR-C, 2026-11-24): a régi generátor a modul
Strong-mondatát („… Middle voice from G1909 and G2564”) „utaló csonk”-nak olvasta, és azt írta, hogy az összetett
ige szócikke csak az alapigére utal. A mondat a modul készítőjének pótszövege, nem LSJ; a Perseus-LSJ-ben a 36 ilyen
sorból 35-nek önálló szócikke van (G1941 ἐπικαλέω is; `naplok/LSJ_HIBAOSZTALYOK_2026-11-24.md`). Önálló szócikk
hiányát most csak a javítás-tábla `perseus_szulo` sora mondja ki, a szerkesztő jóváhagyott jelzés-mondatával. A rokon
szó a motívum verseinek LXX-döntéseiben megnevezett, a motívumon kívüli görög szó, amelynek a kiegészítő szótárakon
kívül szócikke van (a régi `rokon_szavak_strongok`, `lxx_dontesek_index`).
"""
import hashlib
import re

from lapgen import konfig
from lapgen.bemenet import szavak as szavak_be
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.szoveg import Strong

_HIV_OSZLOPOK = ('strong', 'szotar')
_LSJ_OSZLOPOK = ('Strong_padded', 'Teljes_szocikk')
_LSJ_JAV_OSZLOPOK = ('strong', 'tipus', 'modul_hash', 'jelzes')
_LSJ_JAV_TIPUSOK = ('perseus_csere', 'perseus_szulo', 'nincs_szocikk')
LSJ_SZULO, LSJ_CSERE = 'perseus_szulo', 'perseus_csere'
_LXX_OSZLOPOK = ('igehely', 'gorog_strong', 'tipus', 'bizonyossag')
_STRONG_RX = re.compile(r'\bG(\d+)\b')
_GOROG_STRONG_RX = re.compile(r'^G\d{4}$')


class Hivatkozasok:
    """A szótári hivatkozástábla: Strong-szám → a szócikket adó szótárak."""

    def __init__(self, szotarak):
        self._szotarak = szotarak

    def szotarai(self, strong):
        return self._szotarak.get(strong.kod, frozenset())


def b25_hivatkozasok(b):
    """B25 — a lexikon szótári hivatkozástáblája (melyik szóhoz melyik szótárnak van szócikke)."""
    tabla = b._tabla('B25', oszlopok=_HIV_OSZLOPOK)
    s, sz = tabla.oszlop('strong'), tabla.oszlop('szotar')
    szotarak = {}
    for sor in tabla.sorok:
        szotarak.setdefault(sor[s], set()).add(sor[sz])
    return Hivatkozasok({k: frozenset(v) for k, v in szotarak.items()})


def modul_hash(szoveg):
    """A nyers modul-szöveg lenyomata (az `eszkozok/lsj_forras_javit.modul_hash` szabálya: a javítás-sor őre)."""
    return hashlib.sha256(szoveg.strip().encode('utf-8')).hexdigest()[:16]


class Lsj:
    """Az LSJ-szócikkek helyzete a javítás-tábla (B77) szerint; a nyers modul-szöveg (B26) csak a lenyomat őre."""

    def __init__(self, b, szocikkek, javitasok):
        self._b, self._szocikkek, self._javitasok = b, szocikkek, javitasok

    def szulo(self, strong):
        """A szó jelzés-mondata, ha az LSJ-ben önálló szócikke nincs, csak a szülőszócikk tárgyalja (B77
        `perseus_szulo`; a szerkesztő jóváhagyott mondata, Kezi); különben None. Ha a javítás-sor más modul-szövegre
        szól, mint a mai nyers sor, a döntés elavult: hiba, nem találgatás."""
        sor = self._javitasok.get(strong.kod)
        if sor is None:
            return None
        szoveg = self._szocikkek.get(strong.kod)
        if szoveg is None or modul_hash(szoveg) != sor['modul_hash']:
            raise BemenetHiba('B77: a(z) %s javítás-sora (%s) nem a mai modul-szövegre szól (B26): a döntést újra kell '
                              'vizsgálni (`eszkozok/lsj_forras_javit.py --ellenoriz`)' % (strong.kod, sor['tipus']))
        if sor['tipus'] != LSJ_SZULO:
            return None
        return self._b.kezi('B77', 'jelzes', sor['jelzes'])

    def sajat_szocikk(self, strong):  # ok: DT961
        """Igaz, ha a szónak a forrás-javítás szerint (B77, `perseus_csere`) önálló LSJ-szócikke van."""
        sor = self._javitasok.get(strong.kod)
        return sor is not None and sor['tipus'] == LSJ_CSERE and strong.kod in self._szocikkek


def b26_lsj(b):
    """B26 (és a B77-en át a forrás-javítás döntései) — az LSJ teljes szövege Strong-szám szerint (l. a modul
    leírását)."""
    tabla = b._tabla('B26', oszlopok=_LSJ_OSZLOPOK)
    s, sz = tabla.oszlop('Strong_padded'), tabla.oszlop('Teljes_szocikk')
    szocikkek = {sor[s]: sor[sz] for sor in tabla.sorok}
    return Lsj(b, szocikkek, b77_lsj_forras_javitas(b))


def b77_lsj_forras_javitas(b):
    """B77 — az LSJ forrás-javításának döntései Strong-szám szerint (a sor teljes szótára)."""
    javitasok = {}
    for sor in b._tabla('B77', oszlopok=_LSJ_JAV_OSZLOPOK).szotarak():
        if sor['tipus'] not in _LSJ_JAV_TIPUSOK:
            raise BemenetHiba('B77: ismeretlen típus (%s: %s)' % (sor['strong'], sor['tipus']))
        if (sor['tipus'] == LSJ_SZULO) != bool(sor['jelzes'].strip()):
            raise BemenetHiba('B77: a jelzés-mondat csak a `%s` sorban áll, ott kötelező (%s)' % (LSJ_SZULO, sor['strong']))
        if sor['strong'] in javitasok:
            raise BemenetHiba('B77: kétszer szereplő Strong-szám (%s)' % sor['strong'])
        javitasok[sor['strong']] = sor
    return javitasok


class LxxDontesek:
    def __init__(self, index):
        self._index = index

    def gorog_szavak(self, vers_kod):
        """A vers megjelenő LXX-döntéseiben megnevezett görög Strong-számok, a tábla rendjében."""
        return self._index.get(vers_kod, ())


def b37_lxx_dontesek(b):  # ok: DT23
    """B37 — az LXX-fordítói döntések, a megjelenő bizonyosság és típus szűrőjével (a régi `lxx_dontesek_index`)."""
    tabla = b._tabla('B37', oszlopok=_LXX_OSZLOPOK)
    i, g, t, bz = (tabla.oszlop(o) for o in _LXX_OSZLOPOK)
    index = {}
    for sor in tabla.sorok:
        if sor[bz].strip() not in konfig.LXX_DONTES_BIZONYOSSAG or sor[t].strip() not in konfig.LXX_DONTES_TIPUS:
            continue
        gs = sor[g].strip()
        if _GOROG_STRONG_RX.match(gs):
            index.setdefault(sor[i], []).append(Strong(gs))
    return LxxDontesek({k: tuple(v) for k, v in index.items()})


# --- a 4.8 héber része: a rokon nyelvi tábla bemenetei ------------------------------------------------------------

_ROKON_LEKERDEZVE_RX = re.compile(r'^# lekérdezve: (H\d+) \|.*bdb_szócikk=(\d+)')
_VISSZHANG_OSZLOPOK = ('motivum', 'strong', 'igehely', 'forras', 'alak', 'lemma', 'kiejtes', 'jelentes',
                       'megjegyzes', 'ellenorzes')
# A jelentés-mező végén álló BDB-utalás (a régi `_magyar_jelentes` mintája): a zárójeles forrásmegjegyzés és a
# „; a BDB: …” toldalék nem a jelentés része. A réteg szerkezetileg bont: a látható jelentés a mező eleje, változatlanul.
_JELENTES_UTALAS_RX = re.compile(r'\s*\((?:[^()]*\b(?:BDB|so|see|Assyrian|Late|cf)\b[^()]*)\)')
_JELENTES_TOLDALEK_RX = re.compile(r';\s*a BDB:')
_KIEJTES_ZAROJEL_RX = re.compile(r'\s*\(.*?\)')
_KIEJTES_ELVALASZTO = '·'
_NYELV_PONTOSITAS = ' ('
_HEBER_BETU_RX = re.compile('[֐-׿]')
_BIZONYTALAN_RX = re.compile(r'\?|possibly|bizonytalan|valószínűleg|kétséges|dubious|ritka')


_B24_SZOCIKK_RX = re.compile(r'([²³⁴⁵⁶⁷⁸⁹])?\s*\[BDB\d+\]\s*$')
_B24_INDEX = {'²': 2, '³': 3, '⁴': 4, '⁵': 5, '⁶': 6, '⁷': 7, '⁸': 8, '⁹': 9}
_ROMAI = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5}
_MEGJ_SZOCIKK_RX = re.compile(r'^(I{1,3}|IV|V)\.\s')


class RokonIrasok(dict):
    """A B24 olvasata: maga a szótár a `# lekérdezve:` sorok szerint {Strong kódja: a lekérdezés által azonosított
    BDB-szócikkek száma} (a le nem kérdezett Strong hiányzik); az `irott` a táblasorok írott alakjai: {(Strong kódja,
    nyelv): a szócikk-sorszámok halmaza}, ahol a B24-ben a (Strong, nyelv) párra van írott alakú sor. A sorszám a
    szócikk homonima-indexe a `sefaria_ref`-ből („עָצַב²” szócikké 2, az index nélkülié 1). Az `irott` csak
    ellenőrző: a generátor az alakot nem veszi át a B24-ből (a B38 az ellenőrzött adat, F270 HF41)."""
    __slots__ = ('irott',)


def b24_rokon_irasok(b):
    """B24 — a rokon írások lekérdezésének gyorsítótára (`RokonIrasok`): egy olvasás, a lekérdezés-számok és az
    írott alakok együtt."""
    def betolt():
        ki = RokonIrasok()
        ki.irott = {}
        fejlec = None
        for sor in b._szoveg('B24').split('\n'):
            m = _ROKON_LEKERDEZVE_RX.match(sor)
            if m:
                ki[m.group(1)] = int(m.group(2))
            if not sor or sor.startswith('#'):
                continue
            mezok = sor.split('\t')
            if fejlec is None:
                fejlec = {nev: i for i, nev in enumerate(mezok)}
                continue
            if not mezok[fejlec['szoalak']].strip():
                continue
            m = _B24_SZOCIKK_RX.search(mezok[fejlec['sefaria_ref']])
            sorszam = _B24_INDEX.get(m.group(1), 1) if m else None
            ki.irott.setdefault((mezok[fejlec['strong']], mezok[fejlec['nyelv']]), set()).add(sorszam)
        return ki
    return b.egyszer('B24', betolt)


def irott_alakok(b):
    """A B24 írott alakjai ({(Strong kódja, nyelv): a szócikk-sorszámok halmaza}); a `b24_rokon_irasok` olvasatából."""
    return b24_rokon_irasok(b).irott


def _b24_ben_irott(irott, strong, nyelv, megj):
    """Van-e a B24-ben írott alak a (Strong, nyelv) párra; ha a B38 megjegyzése megnevezi a BDB-szócikk sorszámát
    („I. szócikk”), akkor arra a szócikkre (egy másik szócikk alakja nem igazolja a sort)."""
    sorszamok = irott.get((strong.kod, nyelv))
    if not sorszamok:
        return False
    m = _MEGJ_SZOCIKK_RX.match(megj)
    return True if m is None or None in sorszamok else _ROMAI[m.group(1)] in sorszamok


def _eleje(mezo, ertek, olvasoi, b_id='B38'):  # ok: #729
    if not ertek.startswith(olvasoi):
        raise BemenetHiba('%s: a(z) `%s` mező olvasói része nem a mező eleje („%s”): a forrásban javítandó'
                          % (b_id, mezo, ertek[:80]))
    return olvasoi


class RokonAlak:
    """A rokon nyelvi szó egy írott alakja (idézet) és a kiejtése (idézet vagy gépi kiejtés; None: nincs)."""
    __slots__ = ('alak', 'kiejtes')

    def __init__(self, alak, kiejtes):
        self.alak, self.kiejtes = alak, kiejtes


class RokonSor:
    """A visszhang-megfelelők egy `bdb` (rokon nyelvi) sora, a régi `_hatter_sorok` szűrőinek jelzőivel.

    A `nyelv` a lemma-mező (a rokon nyelv neve, a tábla szövege), a `nyelv_kulcs` a csoportosítás kulcsa; az
    `alakok` az `alak` mező `·`-vel tagolt írott alakjai a kiejtéssel; a `jelentes` a mező olvasói része (a
    BDB-utalás nélkül: a mező eleje). A jelzők: `ellenorzott` (az ellenőrzés mezője nem üres), `rokon_nyelv` (a
    nyelv valódi rokon nyelv, nem targumi arámi), `ures` (a sornak nincs alakja és nyelve: a szócikkben nincs rokon
    adat), `azonos` (a jelentés „azonos a bibliai héberrel”), `romlott`, `bizonytalan` (a megjegyzés szerint),
    `b24_irott` (a B24 gyorsítótárában van írott alak ugyanerre a (Strong, nyelv) párra: az alak nélküli sor nem
    „írás nélküli”, csak a B38 sora régebbi a BDB-szöveg frissítésénél; F270 HF41)."""
    __slots__ = ('strong', 'nyelv', 'nyelv_kulcs', 'alakok', 'jelentes', 'ellenorzott', 'rokon_nyelv', 'ures',
                 'azonos', 'romlott', 'bizonytalan', 'b24_irott')

    def __init__(self, **mezok):
        for nev in self.__slots__:
            setattr(self, nev, mezok[nev])


class Visszhang:
    """A motívum visszhang-megfelelői: van-e ókori fordítás-sora (Targum, Vulgata, LXX), és a rokon nyelvi sorok
    a tábla rendjében."""
    __slots__ = ('van_forditas', 'rokon')

    def __init__(self, van_forditas, rokon):
        self.van_forditas, self.rokon = van_forditas, rokon


def _alakok(b, sor, kiejtes, hely):  # ok: N284
    """Az írott alakok a kiejtéssel (a régi `_hatter_sorok` szabálya): a pontozatlan héber alak kiejtés nélkül áll
    (a vokalizációját az adat nem adja, F194); a pontozott héber alak gépi kiejtést kap (B13); a nem héber írású
    alak a sor kiejtés-mezőjének első kiejtését."""
    gepi = szavak_be.b13_heber_gepi(b)
    ki = []
    for alak in [x.strip() for x in sor['alak'].split(_KIEJTES_ELVALASZTO) if x.strip()]:
        idezett = b.forrasszoveg('B38', 'alak', alak, hely)
        if _HEBER_BETU_RX.search(alak):
            if not szavak_be.heber_pontozott(alak):
                ki.append(RokonAlak(idezett, None))
                continue
            gepi_kiejtes = gepi(alak, 0, False)
            if not gepi_kiejtes:
                raise BemenetHiba('B38: a(z) %s pontozott rokon alakjára nincs gépi kiejtés' % alak)
            ki.append(RokonAlak(idezett, b.forrasszoveg('B13', 'kiejtes', gepi_kiejtes, hely)))
        else:
            ki.append(RokonAlak(idezett, b.forrasszoveg('B38', 'kiejtes', kiejtes, hely) if kiejtes else None))
    return tuple(ki)


def b38_visszhang(b, motivum):
    """B38 — a motívum visszhang-megfelelői (az ókori fordítások és a BDB rokon nyelvi adatai)."""
    tabla = b._tabla('B38', oszlopok=_VISSZHANG_OSZLOPOK)
    irott = irott_alakok(b)
    van_forditas, rokon = False, []
    for sor in tabla.szotarak():
        if sor['motivum'] != motivum.kod:
            continue
        if sor['forras'] in konfig.VISSZHANG_FORDITASOK:
            van_forditas = True
        if sor['forras'] != konfig.VISSZHANG_ROKON:
            continue
        hely = Strong(sor['strong'])
        jel = _JELENTES_TOLDALEK_RX.split(_JELENTES_UTALAS_RX.sub('', sor['jelentes']))[0].strip(' ;')
        kiejtes = _KIEJTES_ZAROJEL_RX.sub('', sor['kiejtes']).split(_KIEJTES_ELVALASZTO)[0].strip()
        megj = sor['megjegyzes']
        nyelv = sor['lemma'].split(_NYELV_PONTOSITAS)[0].strip()
        rokon.append(RokonSor(
            strong=hely,
            nyelv=b.forrasszoveg('B38', 'lemma', sor['lemma'], hely) if sor['lemma'] else None,
            nyelv_kulcs=sor['lemma'],
            alakok=_alakok(b, sor, _eleje('kiejtes', sor['kiejtes'], kiejtes), hely),
            jelentes=b.forrasszoveg('B38', 'jelentes', _eleje('jelentes', sor['jelentes'], jel), hely) if jel else None,
            ellenorzott=bool(sor['ellenorzes'].strip()),
            rokon_nyelv=(nyelv in konfig.ROKON_NYELVEK and not any(j in megj for j in konfig.ROKON_TARGUM_JELEK)),
            ures=not sor['alak'] and not sor['lemma'],
            azonos=konfig.ROKON_AZONOS in jel,
            romlott=konfig.ROKON_ROMLOTT in megj,
            bizonytalan=bool(_BIZONYTALAN_RX.search(megj + jel)),
            b24_irott=_b24_ben_irott(irott, hely, sor['lemma'], megj)))
    return Visszhang(van_forditas, tuple(rokon))
