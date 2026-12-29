"""lapgen.szamitas.szocikkek — a „Szótári háttér” szakasz lapmodellje.

A szakasz a motívum szavait tárgyalja: elöl az áttekintő tábla, azután nyelvenként a szótári pontok (a pontok rendje
a szótári pontok táblájából jön), végül a nyelvfüggetlen pontok. Ez a modul a vázat, az áttekintést és az egyszerű
pontokat számolja (alapjelentés, teológiai szócikk, szemantikai mező, kiejtés); a többi pont saját modulból jön.
Mondatot nem fogalmaz: azt a megjelenítő teszi a sablontáblából.

Fordítás-állapot (GK-15, T5): ahol a magyar szöveg hiányzik (az angol eredeti áll, „fordításra vár”) vagy elavult,
azt a modell tételesen felsorolja (`forditas_allapot`); kiadási módban a kapu ilyen tétellel megáll.
"""
import dataclasses
from dataclasses import replace as _felulir
import enum
from typing import Optional, Tuple

import bdb_rovidites

from lapgen import bemenet, konfig
from lapgen.bemenet import bdb_jelek
from lapgen.bemenet import gerinc as gerinc_be
from lapgen.bemenet import kartya as kartya_be
from lapgen.bemenet import kartya_lap
from lapgen.szamitas.kartya import Kartya
from lapgen.szamitas import kartya as kartya_sz
from lapgen.bemenet import motivum as motivum_be
from lapgen.bemenet import nyelvi_hatter as nyelvi_hatter_be
from lapgen.bemenet import szavak as szavak_be
from lapgen.bemenet import szotari as szotari_be
from lapgen.bemenet import ubs as ubs_be
from lapgen.szamitas import elofordulas as elofordulas_sz
from lapgen.szamitas import lxx as lxx_sz
from lapgen.szamitas.lxx import LxxHid
from lapgen.szamitas import nyelvi_hatter as nyelvi_hatter_sz
from lapgen.szamitas import szo_eredet as szo_eredet_sz
from lapgen.szamitas.szo_eredet import EredetSzo
from lapgen.szamitas.nyelvi_hatter import HeberHatter
from lapgen.szamitas import szotari_karoli, szotari_nave, szotari_sece
from lapgen.szamitas.szotari_karoli import KaroliPontok
from lapgen.szamitas.szotari_nave import Tematikus
from lapgen.szamitas.szotari_sece import Sece
from lapgen.szamitas.szotari_tipusok import Jelentes, Szo, Szoveg
from lapgen.szamitas.vizsgalat import KapuHiba
from lapgen.szoveg import Igehely, Lathato, Pontjel, Proveniencia, Strong, idezet, osszetett_horgony, proza, prov


class Nyelv(enum.Enum):
    GOROG = szotari_be.NYELV_GOROG
    HEBER = szotari_be.NYELV_HEBER


class Fok(enum.Enum):
    """Egy arány fokozata a következtetés mondatához (a küszöbök: `konfig.FOKOK`; a `mind` a teljes arány, mintaív 9.5)."""
    MIND = 'mind'
    SZINTE = 'szinte'
    TOBBSEG = 'tobbseg'
    FELE = 'fele'
    KEVES = 'keves'


def fok(arany):
    return Fok(next(nev for kuszob, nev in konfig.FOKOK if arany >= kuszob))


class ForditasFajta(enum.Enum):
    HIANYZIK = 'hianyzik'   # nincs magyar szöveg: az angol eredeti áll
    ELAVULT = 'elavult'     # a magyar szöveg forrása azóta megváltozott


@dataclasses.dataclass(frozen=True)
class ForditasJelzes:
    """A fordítás-állapot egy tétele: mi a baj, és melyik szöveggel (belső leírás, megjegyzésbe való)."""
    fajta: ForditasFajta
    hol: Proveniencia


class ForditasAllapot:
    """A szakasz fordítás-állapotának gyűjtője (a számítás alatt töltődik, a modellbe változtathatatlanul kerül)."""

    def __init__(self):
        self._tetelek = []

    def jelez(self, fajta, szotar, strong, mezo):
        self._tetelek.append(ForditasJelzes(fajta, prov('{} {} {}', szotar, strong, mezo)))

    def tetelek(self):
        return tuple(self._tetelek)


@dataclasses.dataclass(frozen=True)
class AttekintoSor:
    """Az áttekintő tábla egy sora. A `tars` a Septuaginta-megfelelő: héber szónál a legerősebben társuló görög
    szó, görög szónál a motívum héber szavai közül a legerősebben társuló; None, ha nincs a küszöb fölötti társ."""
    szo: Szo
    jelentes: Jelentes
    tars: Optional[Szo]
    tars_versek: int
    helyek: int


@dataclasses.dataclass(frozen=True)
class SzoJelentes:
    szo: Szo
    jelentes: Jelentes


@dataclasses.dataclass(frozen=True)
class Teologiai:
    """A teológiai szócikk pontjának egy sora: a translationWords szócikkcímei, héber szónál a TWOT-számok (`None`:
    a nyelvnek nincs ilyen száma; üres: a szónak nincs száma)."""
    szo: Szo
    cimek: Tuple[Szoveg, ...]
    twot: Optional[Tuple[Lathato, ...]]


@dataclasses.dataclass(frozen=True)
class DomenSor:
    """A szemantikai mező pontjának egy sora: a domének neve; az elemzetlen bejegyzések belső leírása megjegyzésbe."""
    szo: Szo
    domenek: Tuple[Szoveg, ...]
    elemzetlen: Tuple[Proveniencia, ...]


@dataclasses.dataclass(frozen=True)
class VersenkentiSzo:
    """A versenkénti jelentés pontjának egy sora: a szó helyei a nyelve szövetségében, és ebből hány helyen áll a
    szótár egy jelentésében, hány helyen több lehetségesben, hány helyen nincs hozzárendelés. A `nem_egy` a több
    jelentésű helyek igehelye (a hozzárendelés nélküli hely nem kétértelmű; Z13, O76)."""
    szo: Szo
    helyek: int
    egy: int
    tobb: int
    nem_egy: Tuple[Igehely, ...]


@dataclasses.dataclass(frozen=True)
class Versenkenti:
    """A versenkénti jelentés pontja: szavanként a számok, a nyelv különböző helyeinek száma, és a következtetés
    fokozata (None: kis elemszámnál nincs következtetés). A `mashol` azoknak a szó–hely pároknak a száma, amelyeknél a szó más
    kulcsszó sorában áll: a jelentésük a 2. táblázatban nem olvasható, csak itt számít (F241-KI23.26)."""
    szavak: Tuple[VersenkentiSzo, ...]
    hely_szam: int
    fok: Optional[Fok]
    mashol: int = 0


class HatterFajta(enum.Enum):
    """A 4.8 görög részének esetei. A lap az LSJ-szócikkek tartalmát nem dolgozza fel (az LSJ-kártya nincs portolva,
    N-F218j): az eset azt mondja meg, mit tud a lap az LSJ-ről, nem azt, hogy az LSJ-ben van-e szócikk."""
    NINCS = 'nincs'      # a szavak és a rokon szavak LSJ-szócikkei nincsenek feldolgozva
    ROKON = 'rokon'      # a szavakéi nincsenek, a rokon szavak közül egyesekéi a lexikon adatai között állnak
    SZULO = 'szulo'      # minden szónak csak szülőszócikke van az LSJ-ben (a forrás-javítás `perseus_szulo` sora)


@dataclasses.dataclass(frozen=True)
class LsjSzulo:
    """A szó, amelynek az LSJ-ben önálló szócikke nincs, és a jelzés-mondata (a szerkesztő jóváhagyott mondata, B77)."""
    szo: Szo
    jelzes: Lathato


@dataclasses.dataclass(frozen=True)
class GorogHatter:
    """A 4.8 pont görög része: az eset, a szülőszócikkes szavak és a rokon szavak, amelyekhez LSJ-szócikk tartozik."""
    fajta: HatterFajta
    szulok: Tuple[LsjSzulo, ...]
    rokon: Tuple[Szo, ...]
    sajat: Tuple[Szo, ...] = ()     # a motívum szavai, amelyeknek önálló LSJ-szócikke van (DT-F241dnm, ismert 143)


@dataclasses.dataclass(frozen=True)
class Nyelvresz:
    """Egy nyelv szavai és pontjai. A `pontok` a nyelv saját pontjainak sorszámai a tábla rendjében. A
    `gorog_hatter` a 4.8 pont görög része (héber nyelvrészen és szavak nélkül None)."""
    nyelv: Nyelv
    szavak: Tuple[Szo, ...]
    pontok: Tuple[int, ...]
    rovid_szotar_licenc: Lathato
    alapjelentes: Tuple[SzoJelentes, ...]
    teologiai: Tuple[Teologiai, ...]
    tw_licenc: Lathato
    domen: Tuple[DomenSor, ...]
    sece: Sece
    versenkent: Versenkenti
    gorog_hatter: Optional[GorogHatter]
    heber_hatter: Optional[HeberHatter]
    kartyak: Tuple[Kartya, ...] = ()        # a 4.2 kártyái (S3b: BDB a héber, Thayer a görög nyelvrészen)
    lxx: Optional[LxxHid] = None            # a 4.6 (LXX-híd; S4)
    sece_labjegyzet: bool = False           # a 4.7 közös lábjegyzete: csak az első táblás nyelvrészen (Z13, O73)
    # a szótári rész és a motívum szólistája (1.2) eltér: `tematikus_szo`: a szótári részben nem hordozó szó is áll;
    # `hianyzo`: a motívum szavai, amelyek itt nem kapnak pontot (DT-F241dnm, #13)
    tematikus_szo: bool = False
    hianyzo: Tuple[Szo, ...] = ()
    eredet: Tuple[EredetSzo, ...] = ()      # a 4.8 szó-eredet sorai szavanként (F263); a pont nélküli nyelvrészen üres


@dataclasses.dataclass(frozen=True)
class Szocikkek:
    kiadas: bool
    szavak: Tuple[Szo, ...]                 # a motívum minden szava: a héber szavak elöl, a Strong-szám rendjében
    attekintes: Tuple[AttekintoSor, ...]
    nyelvek: Tuple[Nyelvresz, ...]          # görög, héber: mindkettő áll, szavak nélkül is (kimondott hiány)
    kozos_pontok: Tuple[int, ...]
    tematikus: Optional[Tematikus]          # a 4.12 pont; None, ha a motívumnak nincs döntése a témákról
    karoli: KaroliPontok                    # a 4.13 és a 4.14 pont; ha a motívumon nem épülnek, a két mező None
    forditas_allapot: Tuple[ForditasJelzes, ...]


class _Forrasok:
    """A szakasz bemenetei egy helyen."""

    def __init__(self, b, motivum):
        self.b, self.motivum = b, motivum
        self.sorok = bemenet.b03_elofordulasok(b, motivum)
        karoli = bemenet.b07_karoli(b)
        self.versek = tuple(vers for s in self.sorok for vers in karoli.versek(s.igehely))
        self.kiejtes = szavak_be.kiejtes(b)
        self.rovid = motivum_be.rovid_jelentes(b)
        self.forditasok = ubs_be.b14_forditasok(b)
        self.licencek = bemenet.b01_licencek(b)
        self.allapot = ForditasAllapot()
        self.konyvek = bemenet.b63_konyvek(b)
        self._szavak = {}
        self._ubs_cellak = None
        self._lxx = None

    def tablaban(self, burkolo):
        return tablaban(burkolo)

    def szo_versei(self, strong):
        """A szó versei a motívumban, egy szabállyal (F270, HF07 és F241-K10/HF29): a motívum minden sorának
        minden Károli-verse a sorok rendjében, ismétlés nélkül, ha (a) a sor `strongok`-jában a szó áll (a mai
        szabály: héber szónál, több verses sornál csak azok a versek maradnak, amelyekben a szó a TAHOT szerint
        tényleg áll; ha a sor egyik versében sem áll [adathiány], a sor minden verse marad; egyverses sor és görög
        szó minden verse marad), vagy (b) a szó a vers forrásszövegében áll (`token_szam` > 0), akkor is, ha a
        motívumsor másik kulcsszó sora (a sor soronként egy kulcsszót tart: az 1Móz 3:17 a H0127, az 5:29 a H6093
        soráé, de mindkettőben áll a H0779). A (b) ág görög szónál is él, a TAGNT szerint (F241-KI23.26: a κατάρα a
        Gal 3:13-ban is áll, az ἐπικατάρατος sorában). A kártya, a 4.6, a 4.9 és az áttekintő tábla ezt
        használja (a 4.9 és az áttekintő tábla számai a motívum soraiból; l. a megjelenítő megjegyzését)."""
        karoli = bemenet.b07_karoli(self.b)
        ki, lattuk = [], set()
        for s in self.sorok:
            vs = tuple(karoli.versek(s.igehely))
            if strong in s.strongok:
                if strong.heber and len(vs) > 1:
                    allo = tuple(v for v in vs if self.kiejtes.token_szam(v, strong) > 0)
                    if allo:
                        vs = allo
            else:
                vs = tuple(v for v in vs if self.kiejtes.token_szam(v, strong) > 0)
            for v in vs:
                if v.kod not in lattuk:
                    lattuk.add(v.kod)
                    ki.append(v)
        return tuple(ki)

    def szo_helyei(self, strong):
        """A motívum azon helyeinek (sorainak) száma, amelyeken a szó áll, a `szo_versei` szabályával (F241 D19, F286
        H:964–972, K10): a sor számít, ha a `strongok`-jában a szó áll, vagy a sor valamelyik versében a TAHOT, görög szónál
        a TAGNT szerint áll (a fő-szó mező soronként egy kulcsszót tart; a görög ág: F241-KI23.26)."""
        return sum(1 for s in self.sorok if self.szo_soron(s, strong))

    def szo_soron(self, sor, strong):
        """A szó a motívum során áll-e (`szo_helyei`): a `strongok`-ban, vagy a sor valamelyik versében a TAHOT, ill. a
        TAGNT szerint."""
        if strong in sor.strongok:
            return True
        # a B07 egyszer épül (a `b07_karoli` minden hívásra újraépít; a soronkénti hívás a lapot 60 s fölé vitte: GK-31)
        karoli = getattr(self, '_karoli', None)
        if karoli is None:
            karoli = self._karoli = bemenet.b07_karoli(self.b)
        return any(self.kiejtes.token_szam(v, strong) > 0 for v in karoli.versek(sor.igehely))

    def lxx_osszevetes(self):
        """Az 5. szakasz összevetése (a 4.6 ugyanebből számol), egyszer kiszámolva."""
        if self._lxx is None:
            self._lxx = lxx_sz.osszevetes(self)
        return self._lxx

    def tarsulas(self):
        return tarsulas(self.b)

    def ubs_cellak(self):
        """A motívum sorainak UBS-cellái (a 2. tábla számításával), egyszer kiszámolva."""
        if self._ubs_cellak is None:
            self._ubs_cellak = elofordulas_sz.ubs_cellak(self.b, self.sorok)
        return self._ubs_cellak

    def szo(self, strong):
        """A szó szótári alakja és kiejtése (a változat a motívum versei szerint, GK-13)."""
        if strong not in self._szavak:
            szotari = self.kiejtes.szotari(strong, self.versek)
            self._szavak[strong] = Szo(
                strong=strong,
                alak=idezet(tablaban(szotari.alak)) if szotari is not None else None,
                kiejtes=idezet(tablaban(szotari.kiejtes)) if szotari is not None and szotari.kiejtes is not None
                else None)
        return self._szavak[strong]

    def jelentes(self, strong):
        """A szó rövid jelentése az egy glossza-úton (GK-16); a hiányt és az elavulást az állapot gyűjti."""
        rovid = self.rovid.jelentes(strong, self.versek)
        if rovid.magyar is None and rovid.angol is not None:
            self.allapot.jelez(ForditasFajta.HIANYZIK, konfig.SZOTAR_ROVID, strong, konfig.MEZO_ROVID_JELENTES)
        if rovid.elavult:
            self.allapot.jelez(ForditasFajta.ELAVULT, konfig.SZOTAR_ROVID, strong, konfig.MEZO_ROVID_JELENTES)
        return Jelentes(
            magyar=idezet(tablaban(rovid.magyar)) if rovid.magyar is not None else None,
            angol=idezet(tablaban(rovid.angol)) if rovid.magyar is None and rovid.angol is not None else None,
            elavult=rovid.elavult)

    def jelentes_alsor(self, strong, entry_id):
        """Forrással igazolt homonim jelentés a B15 entry_id-ja alapján (pl. SECE G–H pár)."""
        rovid = self.rovid.heber_entry_jelentes(strong, entry_id)
        if rovid.magyar is None and rovid.angol is not None:
            self.allapot.jelez(ForditasFajta.HIANYZIK, konfig.SZOTAR_ROVID, strong, konfig.MEZO_ROVID_JELENTES)
        if rovid.elavult:
            self.allapot.jelez(ForditasFajta.ELAVULT, konfig.SZOTAR_ROVID, strong, konfig.MEZO_ROVID_JELENTES)
        return Jelentes(
            magyar=idezet(tablaban(rovid.magyar)) if rovid.magyar is not None else None,
            angol=idezet(tablaban(rovid.angol)) if rovid.magyar is None and rovid.angol is not None else None,
            elavult=rovid.elavult)

    def forditott(self, szotar, strong_kod, szocikk, jelentes_szam, angol, hely):
        """Egy rövid forrásszöveg magyarul a fordítástáblából; ha nincs, az angol eredeti (fordításra vár)."""
        forditas = self.forditasok.forditas(szotar, strong_kod, szocikk, jelentes_szam, konfig.UBS_GLOSSZA_MEZO, hely)
        if forditas is None:
            self.allapot.jelez(ForditasFajta.HIANYZIK, szotar, hely, szocikk)
            return Szoveg(idezet(tablaban(angol)), True)
        if forditas.elavult:
            self.allapot.jelez(ForditasFajta.ELAVULT, szotar, hely, szocikk)
        return Szoveg(idezet(tablaban(forditas.szoveg)), False, forditas.elavult)


_TABLA_JELEK = ('|', '\n')


def tablaban(burkolo):
    """Kapu a táblacellába és a listasorba kerülő forrásszövegre: cellahatár (`|`) vagy sortörés nem állhat benne.
    A generátor a szöveget nem írja át (nem is kódolja át): az ilyen szöveg a forrásban javítandó."""
    if burkolo is not None and any(jel in burkolo.ertek for jel in _TABLA_JELEK):
        raise bemenet.BemenetHiba('a(z) `%s` mező szövege cellahatárt vagy sortörést tartalmaz, ezért a lap '
                                  'táblájába nem kerülhet: %s' % (burkolo.mezo, burkolo.ertek[:80]))
    return burkolo


def motivum_szavai(sorok):
    """A motívum szavai (az előfordulás-sorok Strong-számai): a héber szavak elöl, azon belül a szám rendjében."""
    return tuple(sorted({strong for s in sorok for strong in s.strongok}, key=lambda st: (not st.heber, st.kod)))


# --- az áttekintő tábla: a Septuaginta-megfelelő -----------------------------------------------------------------


class Tarsulas:
    """A héber szó és a görög szó versszintű társulása a Septuagintában (Dice-mérték): a közös versek kétszerese
    osztva a két szó verseinek összegével. A görög szó versszáma a teljes Septuagintából jön."""

    def __init__(self, b):
        self._parok = szotari_be.b36_lxx_parok(b)
        self._gorog_versszam = None
        self._b = b

    def _nevezo(self, gorog_kod, kozos):
        if self._gorog_versszam is None:
            self._gorog_versszam = szotari_be.b35_lxx_szo_versszam(self._b)
        return self._gorog_versszam.get(gorog_kod, kozos)

    def mertek(self, heber, gorog_kod):
        """(társulás, közös versek) a héber szó és a görög szó között."""
        versek = self._parok.versek(heber)
        if not versek:
            return 0.0, 0
        kozos = sum(1 for gorogok in versek.values() if gorog_kod in gorogok)
        if not kozos:
            return 0.0, 0
        return 2.0 * kozos / (len(versek) + self._nevezo(gorog_kod, kozos)), kozos

    def parok_versek(self, heber):
        """A héber szó versei a versszintű párok táblájában ({vers: görög Strong-kódok}); None: nincs sora."""
        return self._parok.versek(heber)

    def proveniencia(self, heber):
        """A tábla sorainak proveniencia-sora a szó nélkül (a régi lap megjegyzése)."""
        return self._parok.proveniencia_szo_nelkul(heber)

    def tarsak(self, heber):
        """A héber szó görög társai a társulás csökkenő rendjében, a küszöb fölött: [(görög Strong, közös versek)]."""
        versek = self._parok.versek(heber)
        if not versek:
            return ()
        jeloltek = sorted({g for gorogok in versek.values() for g in gorogok})
        pontok = sorted(((self.mertek(heber, g), g) for g in jeloltek), key=lambda x: (-x[0][0], x[1]))
        return tuple((Strong(g), kozos) for (mertek, kozos), g in pontok if mertek >= konfig.LXX_TARS_KUSZOB)

    def heber_tars(self, gorog, heberek):
        """A görög szóhoz a motívum héber szavai közül a legerősebben társuló: (héber Strong, közös versek), vagy
        None, ha egyik sem éri el a küszöböt. Egyenlő társulásnál a szavak rendjében az első."""
        legjobb = None
        for heber in heberek:
            mertek, kozos = self.mertek(heber, gorog.kod)
            if legjobb is None or mertek > legjobb[0]:
                legjobb = (mertek, kozos, heber)
        if legjobb is None or legjobb[0] < konfig.LXX_TARS_KUSZOB:
            return None
        return legjobb[2], legjobb[1]


def tarsulas(b):
    return b.egyszer('lxx_tarsulas', lambda: Tarsulas(b))


def _attekintes(f, szavak):
    t = tarsulas(f.b)
    heberek = tuple(s for s in szavak if s.heber)
    ki = []
    for strong in szavak:
        if strong.heber:
            tarsak = t.tarsak(strong)
            tars = tarsak[0] if tarsak else None
        else:
            tars = t.heber_tars(strong, heberek)
        ki.append(AttekintoSor(
            szo=f.szo(strong), jelentes=f.jelentes(strong),
            tars=lxx_sz.tars_szo(f, tars[0])[0] if tars is not None else None, tars_versek=tars[1] if tars is not None else 0,
            helyek=f.szo_helyei(strong)))
    return tuple(ki)


# --- az egyszerű pontok ------------------------------------------------------------------------------------------


def _teologiai(f, strong):
    tw, twot = szotari_be.b29_tw(f.b), szotari_be.b30_twot(f.b)
    cimek = tuple(f.forditott(konfig.SZOTAR_TW, cikk.elso_strong, cikk.azonosito, konfig.TW_CIM_KULCS, cikk.cim, strong)
                  for cikk in tw.get(strong.kod, ()))
    return Teologiai(szo=f.szo(strong), cimek=cimek,
                     twot=tuple(idezet(tablaban(szam)) for szam in twot.get(strong.kod, ())) if strong.heber else None)


def _domen(f, strong):
    domenek = szotari_be.b31_domenek(f.b)
    szotar = konfig.SZOTAR_SDBH if strong.heber else konfig.SZOTAR_SDGNT
    return DomenSor(
        szo=f.szo(strong),
        domenek=tuple(f.forditott(szotar, strong.kod, kod, konfig.DOMEN_KULCS, nev, strong)
                      for kod, nev in domenek.domenek(strong)),
        elemzetlen=tuple(prov('{}', leiras) for leiras in domenek.anomaliak(strong)))


def _versenkenti(f, nyelv, sajat):
    """A versenkénti jelentés számai a 2. tábla UBS-cellájának modelljéből: a szó a nyelve szövetségének soraiban
    számít (héber szó az ószövetségi, görög az újszövetségi sorokban). Ahol a szó más kulcsszó sorában áll, a sor cellája
    nem róla szól: a jelentését ugyanaz a szótár adja, a sor verseire (`ubs_szo_tokenek`; F241-KI23.26)."""
    heber = nyelv is Nyelv.HEBER
    cellak = [(sor, cella) for sor, cella in f.ubs_cellak()
              if f.konyvek.ujszovetsegi(sor.igehely.konyv) != heber]
    szavak, mashol = [], 0
    for strong in sajat:
        helyek = egy = tobb = 0
        nem_egy = []
        for sor, cella in cellak:
            # a hely a `szo_helyei` szabályával számít (F241 D19, F286 H:2140: a 4.9 és az áttekintő tábla száma egyezik)
            if not f.szo_soron(sor, strong):
                continue
            helyek += 1
            # a más szó sorában álló szó a saját jelentését kapja: a „nem rendel jelentést” különben hamis volna
            tokenek = cella.tokenek
            mas_soraban = not any(t.strong == strong for t in tokenek)
            if mas_soraban:
                tokenek = elofordulas_sz.ubs_szo_tokenek(f.b, sor, strong)
            jelentesek = [g for t in tokenek if t.strong == strong for g in t.glosszak if g.glossza is not None]
            if not jelentesek:
                continue   # nincs hozzárendelés: nem számít kétértelműnek (Z13, O76; F241 D55)
            mashol += mas_soraban
            if len(jelentesek) > 1 or any(g.nem_egyertelmu for g in jelentesek):
                tobb += 1
                nem_egy.append(sor.igehely)
            else:
                egy += 1
        szavak.append(VersenkentiSzo(f.szo(strong), helyek, egy, tobb, tuple(nem_egy)))
    hely_szam = len({sor.igehely for sor, _c in cellak if any(s in sajat for s in sor.strongok)})
    vannak = [s for s in szavak if s.helyek]
    kovetkeztetes = None
    # a következtetés a helyszintű számhoz igazodik: az egy és a több jelentésű helyek aránya, a hozzárendelés
    # nélküliek nélkül (Z13, O75/O76; F241 D55)
    hozzarendelt = sum(s.egy + s.tobb for s in vannak)
    if vannak and hozzarendelt and max(s.helyek for s in vannak) > konfig.VERSENKENTI_KIS:
        kovetkeztetes = fok(sum(s.egy for s in vannak) / hozzarendelt)
        # a „minden helyén” (mintaív 9.5) csak akkor, ha minden hely egy jelentésű: a hozzárendelés nélküli hely
        # kizárja, és a régi fok-sor felső foka áll (F291, T:853: a tehóm 33 egy + 2 nem rendelt helye)
        if kovetkeztetes is Fok.MIND and sum(s.egy for s in vannak) != sum(s.helyek for s in vannak):
            kovetkeztetes = Fok.SZINTE
    return Versenkenti(tuple(szavak), hely_szam, kovetkeztetes, mashol)


def _rokon_szavak(f, szavak, hiv):  # ok: NINCS
    """A rokon szavak (a régi `rokon_szavak_strongok`): a motívum verseinek LXX-döntéseiben megnevezett, a motívumon
    kívüli görög szavak, amelyeknek a kiegészítő szótárakon kívül szócikke van; a Strong-szám rendjében."""
    lxx = nyelvi_hatter_be.b37_lxx_dontesek(f.b)
    talalt = set()
    for vers in f.versek:
        for strong in lxx.gorog_szavak(vers.kod):
            if strong not in szavak and any(sz not in konfig.KIEGESZITO_SZOTARAK for sz in hiv.szotarai(strong)):
                talalt.add(strong)
    return tuple(sorted(talalt, key=lambda st: st.kod))


def _gorog_hatter(f, sajat, szavak):
    """A 4.8 pont görög része. Ha a motívum saját szavához LSJ-szócikk tartozik, a régi generátor a szócikk kártyáját
    írta (és a rokon szavak LSJ-kártyáit): ez a kártyafajta nincs portolva (a két mintalapon a saját szó ága nem
    fut), ezért az ág kimondott hibával megáll."""
    # a nyitott tétel: N-F218j (az LSJ-kártya portolása)
    hiv = nyelvi_hatter_be.b25_hivatkozasok(f.b)
    lsj = nyelvi_hatter_be.b26_lsj(f.b)
    sajat_lsj = [s.kod for s in sajat if konfig.SZOTAR_LSJ in hiv.szotarai(s)]
    if sajat_lsj:
        raise bemenet.BemenetHiba('4.8: a motívum %d szavához (az első: %s) LSJ-szócikk tartozik; az LSJ-szócikk '
                                  'kártyája nincs portolva, ez az ág nem generálható'
                                  % (len(sajat_lsj), sajat_lsj[0]))
    szulok = []
    for s in sajat:
        jelzes = lsj.szulo(s)
        if jelzes is not None:
            szulok.append(LsjSzulo(f.szo(s), proza(jelzes)))
    rokon = tuple(f.szo(s) for s in _rokon_szavak(f, szavak, hiv) if konfig.SZOTAR_LSJ in hiv.szotarai(s))
    if szulok and len(szulok) == len(sajat):
        fajta = HatterFajta.SZULO
    elif rokon:
        fajta = HatterFajta.ROKON
    else:
        fajta = HatterFajta.NINCS
    return GorogHatter(fajta=fajta, szulok=tuple(szulok) if fajta is HatterFajta.SZULO else (), rokon=rokon,
                       sajat=tuple(f.szo(s) for s in sajat if lsj.sajat_szocikk(s)))


def _nyelvresz(f, nyelv, szavak, szerepek):
    sajat = tuple(s for s in szavak if szotari_be.nyelv_kulcs(s) == nyelv.value)
    pontok = szerepek.nyelvi(nyelv.value)
    lanc = {r for s in f.sorok for r in s.gerinc_reszek if isinstance(r, Strong)
            and szotari_be.nyelv_kulcs(r) == nyelv.value}
    hatter = (_gorog_hatter(f, sajat, szavak)
              if nyelv is Nyelv.GOROG and sajat and konfig.PONT_NYELVI_HATTER in pontok else None)
    return Nyelvresz(
        nyelv=nyelv,
        szavak=tuple(f.szo(s) for s in sajat),
        pontok=pontok,
        tematikus_szo=bool(set(sajat) - lanc),
        hianyzo=tuple(f.szo(s) for s in sorted(lanc - set(sajat), key=lambda s: s.kod)),
        rovid_szotar_licenc=idezet(f.licencek.cimke(konfig.LICENC_ROVID_SZOTAR[nyelv.value])),
        alapjelentes=tuple(SzoJelentes(f.szo(s), f.jelentes(s)) for s in sajat),
        teologiai=tuple(_teologiai(f, s) for s in sajat),
        tw_licenc=idezet(f.licencek.cimke(konfig.LICENC_TW)),
        domen=tuple(_domen(f, s) for s in sajat),
        sece=szotari_sece.szamit(f, nyelv is Nyelv.HEBER, sajat, szavak),
        versenkent=_versenkenti(f, nyelv, sajat),
        gorog_hatter=hatter,
        heber_hatter=(nyelvi_hatter_sz.szamit(f, f.motivum, sajat)
                      if nyelv is Nyelv.HEBER and sajat and konfig.PONT_NYELVI_HATTER in pontok else None),
        kartyak=(_kartyak(f, sajat, nyelv is Nyelv.HEBER) if sajat and konfig.PONT_MELYSEGI in pontok else ()),
        lxx=(lxx_sz.hid(f, f.lxx_osszevetes(), sajat, nyelv is Nyelv.HEBER, f.tarsulas())
             if sajat and konfig.PONT_LXX_HID in pontok else None),
        eredet=(szo_eredet_sz.szamit(f, sajat) if sajat and konfig.PONT_NYELVI_HATTER in pontok else ()))


def forrasok(b, motivum):
    """A szakasz bemenetei egy helyen, más szakasznak is (az 5. szakasz és a 4.6 ugyanezekből számol, S4)."""
    return _Forrasok(b, motivum)


def elavult_jelez(allapot, strong, kartya):
    """A Thayer-kártya elavult fordítású szakaszai a fordítás-állapotba (T5, GK-15; az 5. ellenőrzés E3 tétele): munka
    módban a régi szöveg felülvizsgálat-jellel áll, kiadási módban a szakasz kapuja megáll."""
    for kulcs in kartya.elavult:
        allapot.jelez(ForditasFajta.ELAVULT, kartya_lap.SZOTAR_THAYER, strong, kulcs)


def _kartyak(f, sajat, heber):
    """A 4.2 kártyái a nyelvrész szavaira (héberül BDB, görögül Thayer), a kész lap kiejtés-pótlásával (a nyelvrész
    rendjében)."""
    g = gerinc_be.gerinc(f.b)
    karoli = bemenet.b07_karoli(f.b)
    # F241-K55 (D23): a motívum többverses helyeinek versei → a hely (a „nem idézi” mondat a tartományt nevezi)
    tartomany = {v.kod: s.igehely for s in f.sorok for vv in (tuple(karoli.versek(s.igehely)),) if len(vv) > 1
                 for v in vv}
    k = kartya_lap.Kornyezet(f.b, g, karoli, (v.kod for v in f.versek), f.konyvek, f.forditasok,
                             ubs_be.b34_versmegfeleltetes(f.b), hely_tartomany=tartomany)
    kartyak, latott = [], set()
    for strong in sajat:
        szotari = f.kiejtes.szotari(strong, f.versek)
        if szotari is None:
            raise bemenet.BemenetHiba('a(z) %s szónak nincs szótári alakja: a kártya nem készülhet el' % strong.kod)
        lemma = szotari.alak.ertek
        kiejtes = szotari.kiejtes.ertek if szotari.kiejtes is not None else ''
        kartya_be.latott_kulcsok(lemma, latott)
        szotar = kartya_lap.SZOTAR_BDB if heber else kartya_lap.SZOTAR_THAYER
        kut = []
        versek = [v.kod for v in f.szo_versei(strong)]
        kut_versek = {}   # a vers kutatói kulcsa a kétszer álló szó pontjához (F270, HF12)
        for s in f.sorok:
            if strong in s.strongok:
                if s.entry == strong and s.szotar.ertek == szotar:
                    kulcs = gerinc_be.kutatoi_kulcs(s.jelentes_szam.ertek)[0]
                    kut.append(kulcs)
                    for v in karoli.versek(s.igehely):
                        kut_versek[v.kod] = kulcs
        if heber:
            kartyak.append(kartya_lap.bdb_kartya(k, strong, dict.fromkeys(kut), versek, (
                bdb_rovidites.cimszo_alak(lemma, kiejtes), bdb_rovidites.alapbetu(lemma)), kut_versek))
        else:
            kartyak.append(kartya_lap.thayer_kartya(k, strong, dict.fromkeys(kut), versek))
            elavult_jelez(f.allapot, strong, kartyak[-1])
    f.b.takaritas.extend((kk.strong.kod, kk.szotar, jel, t) for kk in kartyak for jel, t in kk.takaritas)
    kartya_lap.kiejtes_menet(kartyak, latott, f.kiejtes.szoveg_heber_kiejtes if heber
                             else f.kiejtes.szoveg_kartya_kiejtes_gorog,
                             bdb_jelek.b84_bdb_jelek(f.b) if heber else ())
    forras = None if heber else kartya_sz.thayer_forras(f.forditasok)
    return tuple(kartya_sz.modell(f.b, kk, None if heber else kartya_sz.ubs_sor(f, kk.strong), forras)
                 for kk in kartyak)


def szamit(korny):
    """A szakasz lapmodellje."""
    f = _Forrasok(korny.b, korny.motivum)
    szavak = motivum_szavai(f.sorok)
    szerepek = szotari_be.b52_szerepek(korny.b)
    attekintes = _attekintes(f, szavak)
    tematikus = szotari_nave.szamit(f, korny.motivum)
    karoli = szotari_karoli.szamit(f, korny.motivum)
    nyelvek = tuple(_nyelvresz(f, nyelv, szavak, szerepek) for nyelv in (Nyelv.GOROG, Nyelv.HEBER))
    nyelvek = _lathato_pontok(nyelvek)
    elso = next((i for i, r in enumerate(nyelvek) if r.sece.tablak), None)
    if elso is not None:
        nyelvek = tuple(_felulir(r, sece_labjegyzet=True) if i == elso else r for i, r in enumerate(nyelvek))
    return Szocikkek(
        kiadas=korny.mod.value == konfig.MOD_KIADAS,
        szavak=tuple(f.szo(s) for s in szavak),
        attekintes=attekintes,
        nyelvek=nyelvek,
        kozos_pontok=_kozos_lathato(szerepek.kozos(), tematikus, karoli),
        tematikus=tematikus,
        karoli=karoli,
        forditas_allapot=f.allapot.tetelek())


# Saját tartalom nélküli pontok: a 4.5 csak hivatkozásokat ad, a 4.10 kiejtése a címben áll, a 4.11 csak cím
# (Z13 O70, D55 10.).
TARTALOM_NELKULI = (konfig.PONT_TOMOR, konfig.PONT_KIEJTES, konfig.PONT_VISSZHANG)


def _lathato(r, heber_lxx):
    """A nyelvrész pontjai közül azok, amelyeknek a lapon saját tartalmuk van (Z13 O70/O71, D55 10–11.)."""
    if not r.szavak:
        return
    for pont in r.pontok:
        if pont in TARTALOM_NELKULI:
            continue
        if pont == konfig.PONT_MELYSEGI and not r.kartyak:
            continue
        if pont == konfig.PONT_LXX_HID and (r.lxx is None or (r.nyelv is Nyelv.GOROG and heber_lxx)):
            continue   # a görög 4.6 a héber 4.6 ismétlése volna, ha van héber LXX-híd (O71)
        if pont == konfig.PONT_NYELVI_HATTER and (
                (r.gorog_hatter is None and r.heber_hatter is None)
                or (r.heber_hatter is not None and not any(
                    rs.sorok or rs.to_sorok for rs in r.heber_hatter.rokon or ()))):
            continue   # a héber 4.8 rokon nyelvi adat nélkül csak a 4.1-et ismételné
        yield pont


def _lathato_pontok(nyelvek):
    heber_lxx = any(r.nyelv is Nyelv.HEBER and r.szavak and r.lxx is not None for r in nyelvek)
    return tuple(_felulir(r, pontok=tuple(_lathato(r, heber_lxx))) for r in nyelvek)


KOZOS = 'kozos'   # a közös pontok kulcsa a számozásban (a nyelvrészeké a nyelv értéke)


_BETU = {Nyelv.GOROG.value: 'G', Nyelv.HEBER.value: 'H', KOZOS: 'K'}   # a pontszám nyelvi betűjele (F241-KI16)


def pont_szamozas(modell):
    """A pontok lapon álló jele: blokkonként 1-től folytonos, a blokk betűjelével (4.G1…, 4.H1…, a közös blokké 4.K1…),
    így a 4. szakaszban nincs két azonos pontszám (F241-KI16). Kulcs: (nyelv értéke vagy KOZOS, a pont táblabeli
    sorszáma); érték: `Pontjel` (egész szám, a lapra a betűjellel kerül)."""
    szam = {}
    for r in modell.nyelvek:
        for i, p in enumerate(r.pontok, 1):
            szam[(r.nyelv.value, p)] = Pontjel(i, _BETU[r.nyelv.value])
    for i, p in enumerate(modell.kozos_pontok, 1):
        szam[(KOZOS, p)] = Pontjel(i, _BETU[KOZOS])
    return szam


def pont_horgony(nyelv, pont):
    """A pont címsora előtt álló horgony: a táblabeli sorszámból, így a lapon látható szám változása nem mozdítja."""
    return osszetett_horgony('szotari', nyelv, pont)


def _kozos_lathato(pontok, tematikus, karoli):
    """A közös pontok közül a lapon állók (a 4.11 csak cím volt; Z13 O70)."""
    van = {konfig.PONT_TEMATIKUS: tematikus is not None, konfig.PONT_KAROLI: karoli.megfelelok is not None,
           konfig.PONT_PARHUZAM: karoli.parhuzam is not None}
    return tuple(p for p in pontok if p not in TARTALOM_NELKULI and van.get(p, True))


def kapu(modell):
    """A szakasz kapuja a modellen: kiadási módban hiányzó vagy elavult fordítással a lap nem készül el (GK-15);
    az áttekintő tábla minden szóról szól, és a szavak a két nyelvrész között maradék nélkül oszlanak meg."""
    if modell.kiadas and modell.forditas_allapot:
        raise KapuHiba('kiadási módban a szótári háttér %d szövege hiányzó vagy elavult fordítással áll'
                       % len(modell.forditas_allapot))
    if len(modell.attekintes) != len(modell.szavak):
        raise KapuHiba('az áttekintő tábla %d sora nem a motívum %d szava'
                       % (len(modell.attekintes), len(modell.szavak)))
    if sum(len(resz.szavak) for resz in modell.nyelvek) != len(modell.szavak):
        raise KapuHiba('a nyelvenkénti szavak száma nem adja ki a motívum szavainak számát (%d)' % len(modell.szavak))
    for resz in modell.nyelvek:
        if resz.szavak and konfig.PONT_NYELVI_HATTER in resz.pontok:
            szo_eredet_sz.kapu(resz)
    szotari_nave.kapu(modell.tematikus)
    return modell
