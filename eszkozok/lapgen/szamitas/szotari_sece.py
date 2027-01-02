"""lapgen.szamitas.szotari_sece — a „Megfelelők a másik nyelven” pont: a kétnyelvű szótár (SECE) megfelelői.

Két rész: (1) a híd a motívum héber és görög szavai között (mely szó megfelelője a motívum saját szava a másik
nyelven; héber szónál a görög megfelelő szócsaládja is számít), (2) szavanként a megfelelők táblája (szó, kiejtés,
Strong-szám, rövid jelentés). A szótár csak a szóalakot adja: a Strong-szám a rövid szótárak lemmáiból és a
kétnyelvű szótár címszavaiból párosul. Mondatot nem fogalmaz: azt a megjelenítő teszi a sablontáblából.
"""
import dataclasses
import enum
from typing import Optional, Tuple

from lapgen import konfig
from lapgen.bemenet import szotari as szotari_be
from lapgen.szamitas.szotari_tipusok import Jelentes, Szo
from lapgen.szamitas.vizsgalat import KapuHiba
from lapgen.szoveg import Igehely, Lathato, Strong, idezet


class Maradek(enum.Enum):
    """A híd záró mondata: minden szónak van kapcsolata; a többinek nincs; egyiknek sincs."""
    NINCS = 'nincs'
    TOBBI = 'tobbi'
    MIND = 'mind'


@dataclasses.dataclass(frozen=True)
class SeceSor:
    """A megfelelők táblájának egy sora. Üres `strongok`: a szóalakhoz nem párosul Strong-szám."""
    szo: Lathato
    motivum_szava: bool
    kiejtes: Optional[Lathato]
    strongok: Tuple[Strong, ...]
    jelentesek: Tuple[Jelentes, ...]   # a Strong-számok rendjében


@dataclasses.dataclass(frozen=True)
class SeceTabla:
    """Egy szó megfelelői; `sorok` None: a szótár a szóra nem ad megfelelő-listát. `forras_elemszam`: a forrás
    listájának elemszáma a javítás kivétele előtt, csak akkor, ha a javítás vett ki elemet (DT-F241dno, 3.)."""
    szo: Szo
    sorok: Optional[Tuple[SeceSor, ...]]
    forras_elemszam: Optional[int] = None


@dataclasses.dataclass(frozen=True)
class JelentesesSzo:
    szo: Szo
    jelentes: Optional[Lathato]


@dataclasses.dataclass(frozen=True)
class HidCsalad:
    """Héber szó, amelynek görög megfelelője nem a motívum szava, de a szócsaládjából a motívum szavai állnak az
    Újszövetségben."""
    szo: Szo
    megfelelo: JelentesesSzo
    tagok: Tuple[JelentesesSzo, ...]
    helyek: Tuple[Igehely, ...]


@dataclasses.dataclass(frozen=True)
class HidPontos:
    """Szavak, amelyeknek a megfelelője a motívum saját szava a másik nyelven; `tovabbi`: a helyek listája csonka."""
    szavak: Tuple[Szo, ...]
    megfelelok: Tuple[Szo, ...]
    helyek: Tuple[Igehely, ...]
    tovabbi: bool


@dataclasses.dataclass(frozen=True)
class Sece:
    csaladok: Tuple[HidCsalad, ...]
    pontosak: Tuple[HidPontos, ...]
    maradek: Maradek
    tablak: Tuple[SeceTabla, ...]
    # héber szavak, amelyeket csak a görög szó szócikke köt a motívumhoz: ((a héber szó, (a görög szavak, …)), …)
    # (DT-F241dnm, ismert 12: a κατάρα héber megfelelője az álá, az álá görög megfelelői közt a κατάρα nem áll)
    forditott: Tuple[Tuple[Szo, Tuple[Szo, ...]], ...] = ()


class _Szamolo:
    def __init__(self, f, szavak):
        self.f = f
        self.sece = szotari_be.b28_sece(f.b)
        self.index = szotari_be.lemma_strong_index(f.b, f.kiejtes.lemmak())
        self.szarmazas = szotari_be.b42_szarmazas(f.b)
        self.sajat = frozenset(szavak)
        # a motívum szavai a helyek kánoni rendjében (az első előfordulásuk szerint; Z13, O28)
        self.rendben = []
        for sor in f.sorok:
            self.rendben.extend(st for st in sor.strongok if st not in self.rendben)

    def parosul(self, alak, masik_heber):
        """A szóalakhoz párosuló Strong-számok a másik nyelven."""
        return tuple(Strong(kod) for kod in self.index.get(szotari_be.nfc(alak.ertek), ())
                     if kod.startswith('H') == masik_heber)

    def megfelelo_strongok(self, strong):
        """A szó megfelelőinek Strong-számai a szótár rendjében, ismétlés nélkül.

        A lemma-Strong index egy írásképet több Stronghoz is feloldhat (homográfia). A generátor az alakindex összes
        jelöltjét megtartja; az ellenirányú B28-lista eltérése vagy a `[Arc]` nyelvcímke önmagában nem bizonyítja,
        hogy a kapcsolat téves.
        """
        ki = []
        for alak in self.sece.megfelelok(strong) or ():
            ki.extend(st for st in self.parosul(alak, not strong.heber) if st not in ki)

        return ki

    def csalad(self, a, b):
        """Egy szócsaládba tartozik-e a két görög szó: közös tő, vagy az egyik a másik származéka."""
        ta, tb = self.f.kiejtes.gorog_tovek(a), self.f.kiejtes.gorog_tovek(b)
        if ta is None or tb is None:
            return False
        return bool(ta & tb) or self.szarmazas.get(a.kod) == b.kod or self.szarmazas.get(b.kod) == a.kod

    def csaladi_megfelelok(self, strong, tarsak, jeloltek):
        """A `strong` szó szócsaládi kapcsolatai a `jeloltek` (a másik nyelv szavai, ill. egy vers görög szavai)
        közt: {a szó megfelelője: [a megfelelő szócsaládjába tartozó jelöltek]}, a megfelelők szótári rendjében, a
        tagok nélküli megfelelő nélkül. A csak szócsaládon át illeszkedő jelölt nem a szóé, ha a `tarsak` (a
        motívum, ill. a vers többi, ugyanazon nyelvű szava) valamelyikének közvetlen megfelelője (F270, HF32/HF38: a
        sém megfelelője a καλέω, ennek szócsaládja az ἐπικαλέω, amely a kárá közvetlen megfelelője). Egy szabály, egy
        hely: a 4.6 versítélete (`lxx.vers_itelet`) és párja (`lxx._Szamito._van_par`) és a 4.7 családmondata
        (`szamit`) is ezt hívja."""
        mas = {e for t in tarsak if t != strong for e in self.megfelelo_strongok(t)}
        ki = {}
        for e in self.megfelelo_strongok(strong):
            tagok = [g for g in jeloltek if self.csalad(e, g) and g not in mas]
            if tagok:
                ki[e] = tagok
        return ki

    def heber_csaladok(self, heberek, gorogok):  # ok: #1076
        """A héber szavak szócsaládi kapcsolatai: {héber szó: (a görög megfelelő, a megfelelő családjába tartozó
        görög motívumszavak)} azokra a héber szavakra, amelyeknek nincs közvetlen megfelelője a motívum görög
        szavai (`gorogok`) közt (a `csaladi_megfelelok` kizárásával: HF38). A 4.7 héber részének családmondatai és a
        görög rész családmondatai (HF39) ugyanebből a számításból jönnek."""
        ki = {}
        for h in heberek:
            if any(e in gorogok for e in self.megfelelo_strongok(h)):
                continue
            csaladi = self.csaladi_megfelelok(h, heberek, gorogok)
            if csaladi:
                ki[h] = next(iter(csaladi.items()))
        return ki

    def helyek(self, strongok, ujszovetsegi):
        """A szavak helyei a megnevezett szövetségben, kánoni rendben, ismétlés nélkül: a motívum minden helye, amelyen a
        szó áll, akkor is, ha a sor kulcsszava más (`szo_soron`; DT-F241dnm, #12: az árar az 1Móz 3:17-ben és az 5:29-ben)."""
        ki = []
        for strong in strongok:
            for sor in self.f.sorok:
                if self.f.szo_soron(sor, strong) and self.f.konyvek.ujszovetsegi(sor.igehely.konyv) == ujszovetsegi \
                        and sor.igehely not in ki:
                    ki.append(sor.igehely)
        return ki

    def jelenteses(self, strong):
        magyar = self.f.rovid.jelentes(strong, self.f.versek).magyar   # a mondatban csak a magyar jelentés áll; hiánya nem jelölt
        return JelentesesSzo(self.f.szo(strong), idezet(self.f.tablaban(magyar)) if magyar is not None else None)

    def tabla(self, strong):
        megfelelok = self.sece.megfelelok(strong)
        kivetel = self.sece.kivetel(strong)
        forras_elemszam = None
        if kivetel is not None:
            forras_elemszam, kivett = kivetel
            kiirt = len(megfelelok or ())
            if not kiirt or forras_elemszam - kivett != kiirt:
                raise KapuHiba('4.7: %s: a SECE-lista %d eleméből %d kivétel után %d sor áll: a kivételen túl '
                               'összevonás vagy ismétlés is van, vagy nem maradt sor; a cím mondata nem igaz'
                               % (strong.kod, forras_elemszam, kivett, kiirt))
        if megfelelok is None:
            return SeceTabla(self.f.szo(strong), None)
        sorok = []
        for alak in megfelelok:
            strongok = self.parosul(alak, not strong.heber)
            kiejtes = self.f.kiejtes.alak_kiejtes(strongok[0], alak, self.f.versek) if strongok else None
            sajat = [st for st in strongok if st in self.sajat]
            # a motívum saját szava a motívum írásképével (a lap többi részén álló szótári alak), nem a szólista
            # alakjával (F241.Z16, O74: „תְּהֹום” ↔ „תְּהוֹם”)
            motszo = self.f.szo(sajat[0]) if len(sajat) == 1 else None
            szo = motszo.alak if motszo is not None else None
            # a kiejtés is a motívum szaváé (F291, HF116, I:922: „ἐπικαλέω” mellett nem a szólista „ἐπικαλέομαι”
            # alakjának „epikaleomai”-a, hanem a lap többi részén álló „epikaleó”)
            sajat_kiejtes = motszo.kiejtes if motszo is not None and szo is not None else None
            def jelentes(st):
                # A crosswalk a B15 héber (megjelenített) szó jelentéspontját választja; a fordított,
                # héber saját-szó táblában a megjelenített görög glosszát nem szabad ezzel felülírni.
                kapcsolat = self.sece.alsor(strong.kod, st.kod) if st.heber else None
                return self.f.jelentes_alsor(st, kapcsolat) if kapcsolat is not None else self.f.jelentes(st)

            jelentesek = tuple(jelentes(st) for st in strongok)
            sorok.append(SeceSor(
                szo=szo if szo is not None else idezet(self.f.tablaban(alak)), motivum_szava=bool(sajat),
                kiejtes=sajat_kiejtes if sajat_kiejtes is not None
                else idezet(self.f.tablaban(kiejtes)) if kiejtes is not None else None,
                strongok=strongok, jelentesek=jelentesek))
        return SeceTabla(self.f.szo(strong), tuple(sorok), forras_elemszam)


def szamolo(f, szavak):
    """A kétnyelvű szótár számolója (megfelelők, szócsalád) más szakasznak (az 5. szakasz és a 4.6 újszövetségi
    párja, S4: ugyanaz a szabály, mint a 4.7-é)."""
    return _Szamolo(f, szavak)


def szamit(f, nyelv_heber, sajat, szavak):
    """A pont modellje egy nyelv szavaira (`sajat`); `szavak`: a motívum minden szava. A családmondatok a héber
    szavak szócsaládi kapcsolatai (`heber_csaladok`): a héber részen a szó, ill. a megfelelő családjának
    újszövetségi helyei, a görög részen (HF39) a családba tartozó görög motívumszavak és a héber szó ószövetségi
    helyei."""
    sz = _Szamolo(f, szavak)
    masik = [st for st in sz.rendben if st.heber != nyelv_heber]
    heberek, gorogok = (list(sajat), masik) if nyelv_heber else ([st for st in sz.rendben if st.heber], list(sajat))
    csalad_adat = sz.heber_csaladok(heberek, gorogok)
    csaladok, csoportok, van = [], {}, 0
    gorog_tagok = {g for _megfelelo, tagok in csalad_adat.values() for g in tagok}
    for strong in sajat:
        megfelelok = sz.megfelelo_strongok(strong)
        pontos = tuple(st for st in megfelelok if st in masik)
        if pontos:
            csoportok.setdefault(pontos, []).append(strong)
            van += 1
            continue
        if nyelv_heber and strong in csalad_adat:
            van += 1
        elif not nyelv_heber and strong in gorog_tagok:
            van += 1
    for h, (megfelelo, tagok) in csalad_adat.items():
        csaladok.append(HidCsalad(
            szo=f.szo(h), megfelelo=sz.jelenteses(megfelelo), tagok=tuple(sz.jelenteses(g) for g in tagok),
            # a családmondat minden helyet felsorol: a csonka lista jelölés nélkül teljesnek látszana (DT-F241dnm, #12)
            helyek=tuple(sz.helyek(tagok, True) if nyelv_heber else sz.helyek([h], False))))
    pontosak = []
    for pontos, tagok in csoportok.items():
        helyek = sz.helyek(pontos, nyelv_heber)
        pontosak.append(HidPontos(
            szavak=tuple(f.szo(st) for st in tagok), megfelelok=tuple(f.szo(st) for st in pontos),
            helyek=tuple(helyek[:konfig.HID_HELYEK]), tovabbi=len(helyek) > konfig.HID_HELYEK))
    forditott = []
    if nyelv_heber:
        for strong in sajat:
            if strong in csalad_adat or any(st in masik for st in sz.megfelelo_strongok(strong)):
                continue
            innen = tuple(g for g in masik if strong in sz.megfelelo_strongok(g))
            if innen:
                forditott.append((f.szo(strong), tuple(f.szo(g) for g in innen)))
                van += 1
    maradek = Maradek.NINCS if van >= len(sajat) else (Maradek.TOBBI if van else Maradek.MIND)
    return Sece(tuple(csaladok), tuple(pontosak), maradek, tuple(sz.tabla(strong) for strong in sajat),
                tuple(forditott))
