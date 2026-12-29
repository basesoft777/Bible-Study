"""lapgen.szamitas.lxx — az „5. LXX-fordítói döntések” szakasz lapmodellje és a 4.6 (LXX-híd) számai (S4).

A motívum ószövetségi helyeit versenként veti össze a Septuagintával (a régi `lxx_osszevetes`,
`_lxx_ujraminosit`, `lxx_egyforras_ellenoriz`). Egy vers ítélete:

- **egyező**: a versben a motívum egy görög szava áll (a héber kulcsszó 4.11 szerinti saját párjára szűrve; a több
  lemmás társítást („βοάω · ἐπικαλέω”) részenként: bármelyik része saját pár, N196 (b));
- különben a megjelenő fordítói döntés sora (hídszóra váltott versben csak a hídszóé): **eltérő** (LXX-minuszt
  **LXX-minusz**, ha a döntés szerint a szó a görögből hiányzik);
- különben a 4.11 ellenőrzött társítása: **eltérő**, „(társítás)” jellel;
- különben, ha a sor szava nem áll a versben, de a motívum más héber szava igen, annak ellenőrzött társítása (1Móz 4:10:
  adámá → γῆ); ha a motívum egyetlen héber szava sem áll a versben: **nincs szó**;
- különben **a megfelelő nincs megállapítva**; a vers nélküli LXX-szöveg: **versszámozás miatt nem párosítva**.

Az újraminősítés: az eltérő ítélet **nincs újszövetségi pár**, ha a sor egyik héber szavának sincs a motívumban
újszövetségi párja (a kétnyelvű szótár és a szócsalád szerint), és **ugyanaz a szócsalád**, ha a görög megfelelő a
motívum egy görög szavának szócsaládjába tartozik. A szakasz táblája, összesítése és a 4.6 szavankénti mondata
ugyanebből az ítéletsorból számol (egy mérce).

A hídszó (F212 Sz3): ha a sor szavai között nincs újszövetségi párral bíró szó, de a versben áll ilyen, a vers
kulcsszava az lesz.
"""
import dataclasses
import enum
from dataclasses import replace as _felulir
import re
from typing import Optional, Tuple

from lapgen import bemenet, konfig
from lapgen.bemenet import lxx as lxx_be
from lapgen.bemenet import szavak as szavak_be
from lapgen.bemenet import szotari as szotari_be
from lapgen.szamitas.szotari_tipusok import Szo
from lapgen.szamitas.vizsgalat import KapuHiba
from lapgen.szoveg import Igehely, Lathato, Proveniencia, Strong, idezet

_GOROG_SZO_RX = re.compile('[Ͱ-Ͽἀ-῿]+')


def lemma_tulajdonnevi(f, strong, lemma):
    """A kisbetűs (köz)szó lemmája nagybetűs szótári alakú (tulajdonnévi) Strong-számra esett-e (F241.Z16, O82; a
    forrás homográf-hibája, N249: pl. πόντος „tenger” → G4195 Πόντος „Pontusz”). Egy szabály, egy hely (F270, HF35–
    HF37): az 5. szakasz (`_Szamito._strong_lemmahoz`) és a társlista (`tars_szo`, a 4.6 és az Áttekintés) is ezt
    hívja. `lemma`: forrásszöveg (nem Lathato)."""
    szotari = f.kiejtes.szotari(strong)
    return szotari is not None and lxx_be.koznev_tulajdonnevre(lemma, szotari.alak)


def tars_szo(f, strong):
    """A görög társ szava a 4.6 társlistájához és az Áttekintéshez: (Szo, tulajdonnevi). Ha a Septuaginta-szöveg
    (B35) lemmája kisbetűs köznév, a Strong-szám szótári alakja viszont tulajdonnév (`lemma_tulajdonnevi`), a szó
    ugyanúgy jelenik meg, mint az 5. szakaszban: a lemma és a gépi kiejtés, Strong-szám és szólap nélkül (a Szo
    `strong`-ja a társ azonosságát hordozza, a megjelenítő nem írja ki: `tulajdonnevi` igaz). Egyébként a szótári szó."""
    lemma = szotari_be.lxx_lemmak(f.b).get(strong.kod)
    if lemma is not None:
        forras, tulajdonnevi = lxx_be.tulajdonnevi_lemma(f.b, strong, lemma, f.kiejtes.szotari(strong))
        if tulajdonnevi:
            gepi = f.kiejtes.gorog_gepi(forras)
            return Szo(strong, idezet(f.tablaban(forras)),
                       idezet(f.tablaban(gepi)) if gepi is not None else None), True
    return f.szo(strong), False


class Itelet(enum.Enum):
    EGYEZO = 'egyezo'
    SZOCSALAD = 'szocsalad'
    ELTERO = 'eltero'
    NINCS_PAR = 'nincs_par'
    MINUSZ = 'minusz'
    FUGGOBEN = 'fuggoben'
    SZAMOZAS = 'szamozas'
    NINCS_SZO = 'nincs_szo'    # a motívum egyetlen héber szava sem áll a versben (DT-F241dnm, #11)


class GorogFajta(enum.Enum):
    SZOVEG = 'szoveg'          # a Septuaginta szövegének szava (alak, lemma, Strong)
    DONTES = 'dontes'          # a fordítói döntés lemmája
    TARSITAS = 'tarsitas'      # a 4.11 ellenőrzött társítása
    MINUSZ = 'minusz'          # a fordítói döntés szerint a görögből hiányzik
    NINCS = 'nincs'


@dataclasses.dataclass(frozen=True)
class Kulcsszo:
    """A héber kulcsszó írása és kiejtése (idézetek); a kiejtés None: kimondott hiány."""
    alak: Lathato
    kiejtes: Optional[Lathato] = None


@dataclasses.dataclass(frozen=True)
class Gorog:
    """A görög megfelelő. `alak` csak a Septuaginta szövegének szavánál; `alak_kiejtes` a szakaszban először álló
    alak kiejtés-pótlása (a régi kész lap szabálya), egyébként None. `strong` és `glossza` a szónézet-hivatkozáshoz."""
    fajta: GorogFajta
    alak: Optional[Lathato] = None
    alak_kiejtes: Optional[Lathato] = None
    lemma: Optional[Lathato] = None
    kiejtes: Optional[Lathato] = None
    strong: Optional[Strong] = None
    glossza: Optional[Lathato] = None
    alak_azonos: bool = False   # a versbeli alak a szótári alak (NFC-ben összevetve; F241.Z16, O88)


@dataclasses.dataclass(frozen=True)
class LxxHely:
    """A vers LXX-igehelye: a fejezet és a vers; `elter` igaz, ha a számozás eltér a Károliétól."""
    fej: int
    vers: int
    elter: bool


@dataclasses.dataclass(frozen=True)
class LxxSor:
    vers: Igehely
    lxx: Optional[LxxHely]
    heber: Optional[Kulcsszo]
    gorog: Gorog
    itelet: Itelet


@dataclasses.dataclass(frozen=True)
class Szamlalo:
    egyezo: int = 0
    szocsalad: int = 0
    eltero: int = 0
    nincs_par: int = 0
    minusz: int = 0
    fuggoben: int = 0
    szamozas: int = 0
    nincs_szo: int = 0

    def osszes(self):
        return sum(getattr(self, m.value) for m in Itelet)


@dataclasses.dataclass(frozen=True)
class SzoSzamlalo:
    strong: Strong
    szamlalo: Szamlalo


class HidFok(enum.Enum):
    """A híd erőssége: a szócsaládos egyezés aránya a párral bíró versekben (`konfig.LXX_HID_*`)."""
    EROS = 'eros'
    RESZLEGES = 'reszleges'
    GYENGE = 'gyenge'


def hid_fok(szamlalo):  # ok: NINCS
    """A híd erőssége a számlálóból (a régi `lxx_hid_jelzo`); None, ha a motívumnak nincs párral bíró verse."""
    par_n = szamlalo.egyezo + szamlalo.szocsalad + szamlalo.eltero
    if not par_n:
        return None
    arany = (szamlalo.egyezo + szamlalo.szocsalad) / par_n
    if arany >= konfig.LXX_HID_EROS:
        return HidFok.EROS
    return HidFok.RESZLEGES if arany >= konfig.LXX_HID_RESZLEGES else HidFok.GYENGE


@dataclasses.dataclass(frozen=True)
class Osszevetes:
    """Az 5. szakasz modellje és a 4.6 számai. `par_szavak`: a motívum újszövetségi párral bíró héber szavai;
    `fok`: a híd erőssége (None: nincs párral bíró vers); `nincs_gorog`: a motívumnak nincs görög szava (DT1028, 3A:
    nincs mivel egyezzen, minden eltérő vers a `NINCS_PAR`-ba minősül, az olvasói bekezdés ezt mondja ki)."""
    sorok: Tuple[LxxSor, ...]
    szamlalo: Szamlalo
    szavankent: Tuple[SzoSzamlalo, ...]
    par_szavak: Tuple[Strong, ...]
    gorog_szavak: Tuple[Strong, ...]
    par_nevek: Tuple[Szo, ...] = ()    # a párral bíró szavak szótári alakja (a mondatokhoz)
    fok: Optional[HidFok] = None
    nincs_gorog: bool = False
    szo_versek: Tuple[Tuple[Strong, Tuple[Igehely, ...]], ...] = ()   # szavanként a szó saját versei (F270)
    par_minusz: int = 0    # a MINUSZ ítéletű sorok száma, amelyek versében a párral bíró szó áll (F278, HF42)
    heber_db: int = 0      # a motívum héber szavainak száma: a „nincs szó” ítélet ezt a halmazt méri (DT-F241dno, 7.)


def _szamlalo(itelet_lista):
    db = {m: 0 for m in Itelet}
    for it in itelet_lista:
        db[it] += 1
    return Szamlalo(**{m.value: n for m, n in db.items()})


class _Szamito:
    def __init__(self, f):
        from lapgen.szamitas import szotari_sece
        self.f = f
        self.szeptuaginta = lxx_be.septuaginta(f.b)
        self.dontesek = lxx_be.dontes_sorok(f.b)
        self.tarsitas = lxx_be.lxx_tarsitasok(f.b, f.motivum)
        self.karoli = bemenet.b07_karoli(f.b)
        szavak = sorted({st for s in f.sorok for st in s.strongok}, key=lambda st: st.kod)
        self.gorog = tuple(st for st in szavak if not st.heber)
        self.sece = szotari_sece.szamolo(f, szavak)
        self.heberek = tuple(h for h in szavak if h.heber)
        self.par = tuple(h for h in self.heberek if self._van_par(h))
        self.latott = set()

    def _van_par(self, h):
        """A régi `lxx_par_tokenek`: a héber szó megfelelője (SECE) a motívum görög szava, vagy annak szócsaládja; a
        csak szócsaládon át illeszkedő görög szó nem a szóé, ha a motívum másik héber szavának közvetlen megfelelője
        (F270, A-4: ugyanaz a szabály, mint a 4.7 családmondatáé és a versítéleté, `csaladi_megfelelok`)."""
        eq = self.sece.megfelelo_strongok(h)
        return any(x in self.gorog for x in eq) or bool(self.sece.csaladi_megfelelok(h, self.heberek, self.gorog))

    def heber_szo(self, vers, strong):
        """A héber szó ragozott alakja a versben. Ha a szó többször áll, a motívum másik héber szavához legközelebbi
        előfordulás (a formula tokenje; F241-KI16.6 LXX-TOKEN, I23); ilyen szó híján a régi `kiejtes_ehhez`
        szabálya (a vers utolsó előfordulása: a régi index felülírásából eredt, nem szándékos választás)."""
        kozel = tuple(h.kod for h in self.heberek if h != strong)
        sz = self.f.kiejtes.ragozott((vers,), strong, utolso=True, kozel=kozel)
        if sz is None:
            return None
        return Kulcsszo(idezet(sz.alak), idezet(sz.kiejtes) if sz.kiejtes is not None else None)

    def _kulcsszo_tokenek(self, sor_tokenek, vers):
        if not self.par or any(h in self.par for h in sor_tokenek):
            return sor_tokenek
        hid = [h for h in self.par if self.heber_szo(vers, h) is not None]
        return (hid[0],) if hid else sor_tokenek

    def _lxx_hely(self, vers, hely):
        if hely is None:
            raise KapuHiba('5.: a(z) %s LXX-igehelye nem fejezet:vers alakú' % vers.kod)
        return LxxHely(hely[0], hely[1], hely != (vers.fejezet, vers.vers))

    def _gorog_kiejtes(self, strong, lemma):
        if strong is not None:
            szotari = self.f.kiejtes.szotari(strong)
            if szotari is not None and szotari.kiejtes is not None:
                return idezet(szotari.kiejtes)
        gepi = self.f.kiejtes.gorog_gepi(lemma)
        return idezet(gepi) if gepi is not None else None

    def _glossza(self, strong):
        return _glossza_f(self.f, strong) if strong is not None else None

    def _strong_lemmahoz(self, strong, lemma):
        """A görög Strong-szám, ha a szótári alakja a lemmához illik; None, ha a kisbetűs (köz)szó tulajdonnévi
        (nagybetűs szótári alakú) Strong-számra esett (F241.Z16, O82; a forrás homográf-hibája: N249, pl. πόντος
        „tenger” → G4195 Πόντος „Pontusz”). None mellett a kiejtés a lemma gépi átírása, szónézet-hivatkozás nincs."""
        if strong is None or lemma is None:
            return strong
        return None if lemma_tulajdonnevi(self.f, strong, lemma) else strong

    def _potlas(self, strong, alak):
        """A szakaszban először álló Septuaginta-alak kiejtése (a régi kész lap kiejtés-pótlása)."""
        kulcs = alak.ertek
        if kulcs in self.latott:
            return None
        self.latott.add(kulcs)
        kiejtes = self.f.kiejtes.alak_kiejtes(strong, alak) if strong is not None else None
        if kiejtes is None:
            gepi = self.f.kiejtes.gorog_gepi(alak)
            return idezet(gepi) if gepi is not None else None
        return idezet(kiejtes)

    def _latott(self, lemma):
        self.latott.add(lemma.ertek)

    def vers_itelet(self, vers, sor_tokenek, sajat=False, tarsak=()):
        """(heber_tokenek, LxxSor az újraminősítés előtt, a görög megfelelő nyers szövegei az összevetéshez).

        `sajat=True` (F270, a 4.6 szavankénti számlálója): a szó saját ítélete. Nincs `_kulcsszo_tokenek`-helyettesítés
        (a sor szava marad, nem a versben álló pár-szó), az egyező csak a token saját görög megfelelője (SECE-megfelelő vagy
        szócsaládja; a csak szócsaládon át illeszkedő szó nem, ha a `tarsak` — a vers többi sorszava — közül valamelyiknek
        közvetlen megfelelője), a döntések a tokenre szűrve. `sajat=False`: a mai viselkedés (az 5.
        szakasz táblája)."""
        tokenek = sor_tokenek if sajat else self._kulcsszo_tokenek(sor_tokenek, vers)
        heber = next((h for h in (self.heber_szo(vers, t) for t in tokenek) if h is not None), None)
        szavak = self.szeptuaginta.szavak(vers)
        if szavak is None:
            raise KapuHiba('5.: a(z) %s könyvének nincs Septuaginta-fájlja az `lxx_os_import` könyvtérképe szerint '
                           '(lehetséges ok a könyvnév eltérő alakja: a térkép a Siralmak könyvét `Sir` alakban ismeri, a '
                           'normalizáló tábla `JSir` alakban); a „nincs Septuaginta-könyv” ág nincs portolva' % vers.kod)
        if not szavak:
            return tokenek, LxxSor(vers, None, heber, Gorog(GorogFajta.NINCS), Itelet.SZAMOZAS), ()
        lxx = self._lxx_hely(vers, szavak[0].lxx_hely)
        # a kisbetűs lemma tulajdonnévi Strong-számon (O82, homográf) nem a motívum szava (code-review 4.)
        egyezo = [w for w in szavak if w.strong is not None and w.strong in self.gorog
                  and self._strong_lemmahoz(w.strong, w.lemma) is not None]
        if egyezo and sajat:
            eq = {e for t in tokenek for e in self.sece.megfelelo_strongok(t)}
            # a görög szó a token saját megfelelője (SECE-megfelelő vagy annak szócsaládja); a csak szócsaládon át
            # illeszkedő szó nem a tokené, ha a vers egy másik sorszavának közvetlen megfelelője (F270, HF32: a sém
            # SECE-megfelelője a καλέω, ennek szócsaládja az ἐπικαλέω, amely a kárá közvetlen megfelelője): a szabály
            # a 4.7 családmondatával közös (`szotari_sece._Szamolo.csaladi_megfelelok`, F270 HF38)
            jeloltek = [w.strong for w in egyezo]
            csaladi = {g for t in tokenek
                       for tagok in self.sece.csaladi_megfelelok(t, tarsak, jeloltek).values() for g in tagok}
            egyezo = [w for w in egyezo if w.strong in eq or w.strong in csaladi]
        if egyezo:
            # N196 (b), szerkesztői döntés: a több lemmás társítás részenként szűr
            tars_lemmak = {r for t in tokenek if (vers.kod, t.kod) in self.tarsitas
                           for r in self.tarsitas[(vers.kod, t.kod)].lemmak()}
            if tars_lemmak:
                egyezo = [w for w in egyezo if lxx_be.ekezet_nelkul(w.lemma.ertek) in tars_lemmak]
        if egyezo:
            w = egyezo[0]
            lemma_kulcs = lxx_be.ekezet_nelkul(w.lemma.ertek)
            par = next((t for t in tokenek if (vers.kod, t.kod) in self.tarsitas
                        and lemma_kulcs in self.tarsitas[(vers.kod, t.kod)].lemmak()), None)
            if par is not None and self.heber_szo(vers, par) is not None:
                heber = self.heber_szo(vers, par)
            gorog = Gorog(GorogFajta.SZOVEG, alak=idezet(w.alak), alak_kiejtes=self._potlas(w.strong, w.alak),
                          lemma=idezet(w.lemma), kiejtes=self._gorog_kiejtes(w.strong, w.lemma), strong=w.strong,
                          glossza=self._glossza(w.strong),
                          alak_azonos=lxx_be.azonos_alak(w.alak, w.lemma))
            self._latott(w.lemma)
            return tokenek, LxxSor(vers, lxx, heber, gorog, Itelet.EGYEZO), (w.alak.ertek, w.lemma.ertek)
        dontesek = self.dontesek.vershez(vers)
        if sajat or tokenek is not sor_tokenek:
            dontesek = tuple(d for d in dontesek if d.heber in tokenek)
        if dontesek:
            d = dontesek[0]
            if d.lxx_hely is not None:
                lxx = self._lxx_hely(vers, d.lxx_hely)
            if d.minusz:
                return tokenek, LxxSor(vers, lxx, heber, Gorog(GorogFajta.MINUSZ), Itelet.MINUSZ), ()
            if d.lemma is None:
                raise KapuHiba('5.: a(z) %s fordítói döntésének nincs görög lemmája' % vers.kod)
            self._latott(d.lemma)
            st = self._strong_lemmahoz(d.gorog, d.lemma)
            gorog = Gorog(GorogFajta.DONTES, lemma=idezet(d.lemma), kiejtes=self._gorog_kiejtes(st, d.lemma),
                          strong=st, glossza=self._glossza(st))
            return tokenek, LxxSor(vers, lxx, heber, gorog, Itelet.ELTERO), (d.lemma.ertek,)
        par = next(((t, self.tarsitas[(vers.kod, t.kod)]) for t in tokenek if (vers.kod, t.kod) in self.tarsitas), None)
        if par is not None:
            t, ta = par
            if self.heber_szo(vers, t) is not None:
                heber = self.heber_szo(vers, t)
            self._latott(ta.lemma)
            return tokenek, LxxSor(vers, lxx, heber, Gorog(GorogFajta.TARSITAS, lemma=idezet(ta.lemma),
                                                           kiejtes=idezet(ta.kiejtes)), Itelet.ELTERO),                 (ta.lemma.ertek,)
        if heber is None and not sajat:
            # a sor kulcsszava a tartomány másik versében áll: a versben álló másik motívumszó társítása (DT-F241dnm, #11)
            itt = tuple(h for h in self.heberek if self.heber_szo(vers, h) is not None)
            masik = next((h for h in itt if (vers.kod, h.kod) in self.tarsitas), None)
            if masik is not None:
                ta = self.tarsitas[(vers.kod, masik.kod)]
                self._latott(ta.lemma)
                return (masik,), LxxSor(vers, lxx, self.heber_szo(vers, masik), Gorog(
                    GorogFajta.TARSITAS, lemma=idezet(ta.lemma), kiejtes=idezet(ta.kiejtes)), Itelet.ELTERO), \
                    (ta.lemma.ertek,)
            if not itt:
                return tokenek, LxxSor(vers, lxx, None, Gorog(GorogFajta.NINCS), Itelet.NINCS_SZO), ()
        return tokenek, LxxSor(vers, lxx, heber, Gorog(GorogFajta.NINCS), Itelet.FUGGOBEN), ()

    def csalad_cella(self, nyers):
        """A görög megfelelő valamely szava a motívum egy görög szavának szócsaládjába tartozik-e (a régi
        `_lxx_csalad_cella`). `nyers`: a megfelelő görög szövegei (alak, lemma)."""
        szavak = [w for x in nyers for w in _GOROG_SZO_RX.findall(x)]
        for t in self.gorog:
            tovek = self.f.kiejtes.gorog_tovek(t)
            if tovek and any(szavak_be.gorog_alak_tovek(w) & tovek for w in szavak):
                return True
        return False


def _ujraminosit(szamito, sor, tokenek, nyers):  # ok: NINCS
    if sor.itelet is not Itelet.ELTERO:
        return sor
    if not any(h in szamito.par for h in tokenek):
        return _felulir(sor, itelet=Itelet.NINCS_PAR)
    if szamito.csalad_cella(nyers):
        return _felulir(sor, itelet=Itelet.SZOCSALAD)
    return sor


def _szavankent(f):
    """A 4.6 szavankénti számlálója szavanként, a szó saját verseiből (F270, HF13/HF14/HF32/HF33): a motívum héber
    szavain (az ószövetségi sorokban az első előfordulás rendjében) a szó versei `f.szo_versei` szerint (csak
    ószövetségi könyvből), versenként a szó saját ítélete (`vers_itelet(sajat=True)`, újraminősítéssel). Külön
    `_Szamito` példányon fut, hogy a `latott`/`_potlas` mellékhatás ne érje az 5. szakasz kiejtés-pótlását.
    Kimenet: (SzoSzamlalo-k, {szó: a versei listája})."""
    sz = _Szamito(f)
    szavak, vers_szavai = [], {}
    for s in f.sorok:
        if f.konyvek.ujszovetsegi(s.igehely.konyv):
            continue
        for st in s.strongok:
            if st.heber and st not in szavak:
                szavak.append(st)
        for vers in sz.karoli.versek(s.igehely):
            vers_szavai.setdefault(vers.kod, set()).update(st for st in s.strongok if st.heber)
    ki, versek_kodok = [], {}
    for h in szavak:
        lista, kodok = [], []
        for vers in f.szo_versei(h):
            if f.konyvek.ujszovetsegi(vers.konyv):
                continue
            tarsak = tuple(sorted(vers_szavai.get(vers.kod, set()) - {h}, key=lambda t: t.kod))
            tokenek, sor, nyers = sz.vers_itelet(vers, (h,), sajat=True, tarsak=tarsak)
            sor = _ujraminosit(sz, sor, tokenek, nyers)
            lista.append(sor.itelet)
            kodok.append(vers)
        ki.append(SzoSzamlalo(h, _szamlalo(lista)))
        versek_kodok[h] = kodok
    return tuple(ki), versek_kodok


def osszevetes(f):
    """Az összevetés a motívum ószövetségi sorain (a helyek kánoni rendjében, Z13, O28), versenként."""
    szamito = _Szamito(f)
    sorok, nyers_gorog = [], []
    par_minusz = 0
    for s in f.sorok:
        if f.konyvek.ujszovetsegi(s.igehely.konyv):
            continue
        sor_tokenek = tuple(st for st in s.strongok if st.heber)
        for vers in szamito.karoli.versek(s.igehely):
            tokenek, sor, nyers = szamito.vers_itelet(vers, sor_tokenek)
            sor = _ujraminosit(szamito, sor, tokenek, nyers)
            if sor.itelet is Itelet.MINUSZ and any(h in szamito.par for h in tokenek):
                par_minusz += 1
            sorok.append(sor)
            nyers_gorog.append(nyers)
    szavankent, szo_versek = _szavankent(f)
    szamlalo = _szamlalo(sor.itelet for sor in sorok)
    modell = Osszevetes(
        sorok=tuple(sorok), szamlalo=szamlalo, szavankent=szavankent,
        par_szavak=szamito.par, gorog_szavak=szamito.gorog,
        par_nevek=tuple(f.szo(h) for h in szamito.par), fok=hid_fok(szamlalo), nincs_gorog=not szamito.gorog,
        szo_versek=tuple((h, tuple(k)) for h, k in szo_versek.items()), par_minusz=par_minusz,
        heber_db=len(szamito.heberek))
    _kapu_szavankent(modell, f.motivum)
    _kapu_egyforras(szamito, modell, nyers_gorog, f.motivum)
    return modell


def _kapu_szavankent(modell, motivum):
    """A szavankénti számláló versei az 5. szakasz versei (F270; a régi összeg-szabály helyett, mert a szó saját
    versei nem adják ki az összesítést: a tartomány szó nélküli versét és a szópár két tagját a szavankénti
    számláló nem számolja kétszer vagy hiányosan): (a) minden szó minden verse az 5. szakasz versei közt van; (b)
    az 5. szakasz minden verse, amelyben a sornak van héber szava (`sor.heber`), legalább egy szó versei közt
    van."""
    ot = {sor.vers.kod for sor in modell.sorok}
    szavas = set()
    for _h, versek in modell.szo_versek:
        szavas.update(v.kod for v in versek)
    kilog = sorted(szavas - ot)
    if kilog:
        raise KapuHiba('%s: a 4.6 szavankénti számlálójának versei nincsenek az 5. szakasz versei közt: %r'
                       % (motivum.kod, kilog))
    hianyzik = sorted({sor.vers.kod for sor in modell.sorok if sor.heber is not None} - szavas)
    if hianyzik:
        raise KapuHiba('%s: az 5. szakasz versei nincsenek a 4.6 szavankénti számlálójában (egyik szó versei közt sem): %r'
                       % (motivum.kod, hianyzik))


def _kapu_egyforras(szamito, modell, nyers_gorog, motivum):  # ok: DT932
    """F182 (A19, K72; a régi `lxx_egyforras_ellenoriz`): ugyanarra a (vers, héber szó) párra az 5. szakasz és a 4.11
    nem adhat eltérő LXX-megfelelőt. A több lemmás 4.11-sor minden részének a cellában kell állnia; az egyező sorban
    (a Septuaginta egy szava, részenkénti saját pár, N196 (b)) elég az egyiknek."""
    elter = []
    for sor, nyers in zip(modell.sorok, nyers_gorog):
        if sor.itelet not in (Itelet.EGYEZO, Itelet.ELTERO, Itelet.SZOCSALAD, Itelet.NINCS_PAR) or sor.heber is None:
            continue
        g_szavak = {lxx_be.ekezet_nelkul(w) for x in nyers for w in _GOROG_SZO_RX.findall(x)}
        for (v, st), ta in szamito.tarsitas.items():
            if v != sor.vers.kod or szamito.heber_szo(sor.vers, Strong(st)) != sor.heber:
                continue
            resz = any if sor.itelet is Itelet.EGYEZO else all
            if not resz(x in g_szavak for x in ta.lemmak()):
                elter.append((v, st))
    if elter:
        raise KapuHiba('%s: az 5. szakasz és a 4.11 LXX-megfelelője eltér: %r' % (motivum.kod, elter))


def szamit(korny):
    """Az 5. szakasz modellje: az összevetés a motívum ószövetségi sorain. A számítás itt újra fut (a 4.6 a 4. szakasz
    forrásaiból számol): a szakasz forrásfigyelése (GK-07) így a saját olvasásait látja; a bemenetek beolvasása
    gyorsítótárazott, csak az összevetés fut kétszer."""
    from lapgen.szamitas import szocikkek
    f = szocikkek.forrasok(korny.b, korny.motivum)
    if not any(not f.konyvek.ujszovetsegi(s.igehely.konyv) for s in f.sorok):
        raise bemenet.BemenetHiba('5.: a motívumnak nincs ószövetségi előfordulása; az üres blokk ága nincs portolva')
    return osszevetes(f)


# --- a 4.6 (LXX-híd): a két nyelvrész pontja ugyanabból az összevetésből -------------------------------------------
@dataclasses.dataclass(frozen=True)
class SzoMondat:
    """A héber szó 4.6-os mondatának adatai: a szó, a számlálója, és van-e a motívumban újszövetségi párja. A régi
    szavankénti következtetés a lelet számait mondta újra, elmaradt (Z13 O32, D55 6.)."""
    szo: Szo
    szamlalo: Szamlalo
    van_par: bool
    helyek: Optional[int] = None   # a szó helyei a motívumban (`szo_helyei`, mint az Áttekintés „Helyek a motívumban” oszlopa; F241-D23 M1)
    # a szópáros formula neve (a második szó): a legerősebben társuló görög szó és a szó azon versei, amelyekben ez áll
    # (a Septuaginta szövegéből számolva; DT-F241dnm, #24)
    nev_tars: Optional[Szo] = None
    nev_tars_versek: int = 0
    gorog_db: int = 0   # a motívum újszövetségi (görög) szavainak száma (DT-F241dno, 8.)


@dataclasses.dataclass(frozen=True)
class TarsElem:
    """A görög társ egy eleme. `tulajdonnevi`: a Strong-szám a forrás homográf-hibája (`tars_szo`): a szó lemmával és
    kiejtéssel áll, Strong-szám és szólap nélkül, mint az 5. szakaszban (F270, HF35–HF37)."""
    szo: Szo
    glossza: Optional[Lathato]
    versek: int
    tulajdonnevi: bool = False


@dataclasses.dataclass(frozen=True)
class Tarslista:
    """A héber szó versszintű görög társai (ugyanaz a mérce, mint az Áttekintésé). `versek` None: a táblában a szónak
    nincs sora (a forrás nem tárgyalja)."""
    szo: Szo
    versek: Optional[int]
    parral: int
    tarsak: Tuple[TarsElem, ...]


@dataclasses.dataclass(frozen=True)
class LxxHid:
    """A 4.6 pont egy nyelvrészen. `szavak`: a nyelvrész szavai; `mondatok` és `tarslistak` csak héberül."""
    osszevetes: Osszevetes
    szavak: Tuple[Szo, ...]
    mondatok: Tuple[SzoMondat, ...] = ()
    tarslistak: Tuple[Tarslista, ...] = ()
    proveniencia: Optional[Proveniencia] = None


def formula_neve(f):
    """A szópáros formula második héber szava (a név), ha a motívum héber szavai épp egy formula két tagja; különben None."""
    return formula_neve_sorokbol(f.sorok)


def formula_neve_sorokbol(sorok):
    """A `formula_neve` az előfordulás-sorokból."""
    heberek = {st for s in sorok for st in s.strongok if st.heber}
    for s in sorok:
        reszek = s.gerinc_reszek
        if len(reszek) == 2 and all(isinstance(r, Strong) and r.heber for r in reszek) and set(reszek) == heberek:
            return reszek[1]
    return None


def _nev_tars(f, strong, versek, tarsulas):  # ok: NINCS
    """(a szó legerősebben társuló görög szava, hány versében áll ez a Septuaginta szövegében), vagy (None, 0)."""
    tarsak = tarsulas.tarsak(strong)
    if not tarsak:
        return None, 0
    szeptuaginta = lxx_be.septuaginta(f.b)
    gorog = tarsak[0][0]
    db = sum(1 for v in versek if any(w.strong == gorog for w in szeptuaginta.szavak(v) or ()))
    return (f.szo(gorog), db) if db else (None, 0)


def hid(f, osszevetes_modell, sajat, heber, tarsulas):
    """A 4.6 pont a nyelvrész szavaira (`sajat`). Héberül szavanként a mondat (az összevetés szavankénti
    számlálójából) és a társlista (a `tarsulas` mércéjével)."""
    szavak = tuple(f.szo(s) for s in sajat)
    if not heber:
        return LxxHid(osszevetes_modell, szavak)
    szamlalok = {sz.strong: sz.szamlalo for sz in osszevetes_modell.szavankent}
    mondatok, tarslistak, proveniencia = [], [], None
    for s in sajat:
        if s not in szamlalok or not szamlalok[s].osszes():
            raise KapuHiba('4.6: a(z) %s szónak nincs sora az 5. szakaszban: az ág nincs portolva' % s.kod)
        van_par = s in osszevetes_modell.par_szavak
        tars, tars_db = _nev_tars(f, s, dict(osszevetes_modell.szo_versek)[s], tarsulas) \
            if not van_par and s == formula_neve(f) else (None, 0)
        mondatok.append(SzoMondat(f.szo(s), szamlalok[s], van_par, f.szo_helyei(s), tars, tars_db,
                                  len(osszevetes_modell.gorog_szavak)))
        versek = tarsulas.parok_versek(s)
        if versek is None:
            tarslistak.append(Tarslista(f.szo(s), None, 0, ()))
            continue
        if proveniencia is None:
            proveniencia = tarsulas.proveniencia(s)
        elemek = tuple(_tars_elem_f(f, g, kozos) for g, kozos in tarsulas.tarsak(s)[:konfig.LXX_PAROK_TOP])
        tarslistak.append(Tarslista(f.szo(s), len(versek), sum(1 for gs in versek.values() if gs), elemek))
    if tarslistak and proveniencia is None:
        raise KapuHiba('4.6: a motívum egyik héber szavának sincs sora a versszintű párok táblájában; a régi lánc a '
                       'forrás-sort ekkor is kiírta: az ág nincs portolva')
    egyezes_kapu(mondatok, osszevetes_modell.szamlalo, {h: len(k) for h, k in osszevetes_modell.szo_versek}, f.motivum)
    return LxxHid(osszevetes_modell, szavak, tuple(mondatok), tuple(tarslistak), proveniencia)


def _tars_elem_f(f, g, kozos):
    """A társlista eleme; a tulajdonnévi homográf (`tars_szo`) szólap és glossza nélkül."""
    szo, tulajdonnevi = tars_szo(f, g)
    return TarsElem(szo, None if tulajdonnevi else _glossza_f(f, g), kozos, tulajdonnevi)


def egyezes_kapu(mondatok, szamlalo, szo_versek, motivum):
    """GK-04 (a régi `lxx_egyezes_kapu`, F212 Sz1, F194; F270-ben átírva): a héber 4.6 szavankénti mondatának száma
    a szó saját versszáma (`szo_versek`: {Strong: a szó verseinek száma}), és szavanként legfeljebb az 5. szakasz
    összesítése. A régi szabály (egyszavas motívumnál az összeg, szópárnál minden mondat a teljes versszám) az új,
    szavankénti számlálóval nem tartható: a tartomány szó nélküli verse (HF13/HF14) és a szópár két tagját hordozó
    vers (HF33) miatt a szó saját versei nem adják ki az összesítést. A rövid mondatok, az összegző és a görög 4.6
    számai ugyanabból a számlálóból jönnek, köztük eltérés nem keletkezhet."""
    n = szamlalo.osszes()
    for m in mondatok:
        db = m.szamlalo.osszes()
        strong = m.szo.strong
        if db != szo_versek.get(strong):
            raise KapuHiba('%s: a héber 4.6 %s szavának mondata (%d) nem a szó versszáma (%r)'
                           % (motivum.kod, strong.kod, db, szo_versek.get(strong)))
        if db > n:
            raise KapuHiba('%s: a héber 4.6 %s szavának száma (%d) nagyobb az 5. szakasz összesítésénél (%d)'
                           % (motivum.kod, strong.kod, db, n))


def _glossza_f(f, strong):
    magyar = f.rovid.jelentes(strong, f.versek).magyar
    return idezet(f.tablaban(magyar)) if magyar is not None else None
