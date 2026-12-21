"""lapgen.szamitas.szo_eredet — a 4.8 pont (Nyelvi háttér) szó-eredet sorainak modellje (F263, DT1040).

Szavanként forrásonként egy állítás vagy kimondott hallgatás (`bemenet.szo_eredet`); a forrásokat összeveti: ha legalább
két forrás nevez meg eredetet, az eredetek azonossága (`egyezik`) vagy eltérése (`elter`) a modellben áll, hogy a lapon
látsszon. Mondatot nem fogalmaz: a megjelenítő teszi a sablontáblából.

Kapu (a (c) pont): minden nyelvrész-szóhoz áll eredetsor, minden elvárt forrásnál pontosan egy állítás vagy hallgatás;
a kimaradt állítás BUKÁS, nem csend.
"""
import dataclasses
import enum
from typing import Optional, Tuple

from lapgen.bemenet import szo_eredet as szo_eredet_be
from lapgen.szamitas.szotari_tipusok import Szo
from lapgen.szamitas.vizsgalat import KapuHiba
from lapgen.szoveg import Lathato, idezet



class Forras(enum.Enum):
    """A modell saját forrás-felsorolása (a bemeneti réteg értékeit érték szerint képezi le)."""
    STRONG = 'strong'
    BDB_GYOK = 'bdb_gyok'
    OSHL_GYOK = 'oshl_gyok'
    THAYER = 'thayer'
    LSJ = 'lsj'


class Hallgatas(enum.Enum):
    NINCS = 'nincs'
    SZURT = 'szurt'
    NINCS_SZOCIKK = 'nincs_szocikk'


ELVART_FORRASOK = {
    True: (Forras.STRONG, Forras.BDB_GYOK),
    False: (Forras.STRONG, Forras.THAYER, Forras.LSJ),
}
# a héber gyök-hely két forrása: az OSHL gyöke vagy (ennek híján) a BDB fejéé; a kapu a helyet nézi (F241-KI16.6)
_GYOK_HELY = {Forras.OSHL_GYOK: Forras.BDB_GYOK}


class Viszony(enum.Enum):
    """A megnevezett eredetek viszonya (legalább két forrás állításánál)."""
    EGYEZIK = 'egyezik'
    ELTER = 'elter'


@dataclasses.dataclass(frozen=True)
class EredetAllitas:
    forras: Forras
    tartalom: Optional[Lathato]
    hallgatas: Optional[Hallgatas]


@dataclasses.dataclass(frozen=True)
class EredetSzo:
    szo: Szo
    allitasok: Tuple[EredetAllitas, ...]
    viszony: Optional[Viszony]


def szamit(f, sajat):
    """A nyelvrész szavainak eredetsorai (a szavak rendjében)."""
    ki = []
    for strong in sajat:
        adat = szo_eredet_be.b79_szo_eredet(f.b, strong)
        allitasok = tuple(EredetAllitas(Forras(a.forras.value), idezet(a.tartalom) if a.tartalom is not None else None,
                                   Hallgatas(a.hallgatas.value) if a.hallgatas is not None else None)
                          for a in adat.allitasok)
        kulcsok = [a.kulcsok for a in adat.allitasok if a.tartalom is not None and a.kulcsok]
        viszony = None
        if len(kulcsok) >= 2:
            # az összetétel és tagjai egyezése: a kulcsok összefűzve vetődnek össze (πρόφημι ~ πρό, φημί)
            egyesitett = [szo_eredet_be.egyesitett_kulcs(k) for k in kulcsok]
            viszony = Viszony.EGYEZIK if all(k == egyesitett[0] for k in egyesitett) else Viszony.ELTER
        ki.append(EredetSzo(f.szo(strong), allitasok, viszony))
    return tuple(ki)


def kapu(resz):
    """Egy nyelvrész kapuja (a nyelvi háttér pontját mutató, szavas nyelvrészé): kimaradt eredetállítás BUKÁS."""
    heber = resz.nyelv.value == 'heber'
    if len(resz.eredet) != len(resz.szavak):
        raise KapuHiba('4.8: a(z) %s nyelvrész %d szavához %d eredetsor áll; a kimaradt eredetállítás jelzés, nem csend'
                       % (resz.nyelv.value, len(resz.szavak), len(resz.eredet)))
    for szo, sor in zip(resz.szavak, resz.eredet):
        if szo.strong != sor.szo.strong:
            raise KapuHiba('4.8: az eredetsor szava (%s) nem a nyelvrész szava (%s)' % (sor.szo.strong.kod, szo.strong.kod))
        forrasok = tuple(a.forras for a in sor.allitasok)
        if tuple(_GYOK_HELY.get(f, f) for f in forrasok) != ELVART_FORRASOK[heber]:
            raise KapuHiba('4.8: %s eredetsorának forrásai (%s) nem az elvártak (%s)' % (
                szo.strong.kod, [x.value for x in forrasok], [x.value for x in ELVART_FORRASOK[heber]]))
        for a in sor.allitasok:
            if (a.tartalom is None) == (a.hallgatas is None):
                raise KapuHiba('4.8: %s %s forrásánál az állítás és a hallgatás közül pontosan az egyik áll'
                               % (szo.strong.kod, a.forras.value))
