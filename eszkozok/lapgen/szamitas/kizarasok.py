"""lapgen.szamitas.kizarasok — a kizárt és vizsgált versek mellékletének lapmodellje.

A melléklet a vizsgálat modelljéből (`szamitas.vizsgalat`) készül: okonként a versek könyvenként, a
Károli-fordítás versrendjében. Új szám nincs benne: a kapuja a vizsgálat kapuja.
"""
import dataclasses
from typing import Tuple

from lapgen import bemenet
from lapgen.bemenet import dontes as dontes_be
from lapgen.bemenet import motivum as motivum_be
from lapgen.bemenet import vizsgalt as vizsgalt_be
from lapgen.bemenet.konyvek import b63_konyvek
from lapgen.ertekek import Dontes
from lapgen.szamitas import vizsgalat
from lapgen.szamitas.kereszthiv import IndokResz, indok_resz
from lapgen.szamitas.vizsgalat import Vizsgalat
from lapgen.szoveg import Igehely, Lathato, proza


@dataclasses.dataclass(frozen=True)
class KonyvSor:
    """Egy könyv versei egy okon belül; a könyvet az első vers nevezi meg."""
    elso: Igehely
    versek: Tuple[Igehely, ...]


@dataclasses.dataclass(frozen=True)
class MellekletIndok:
    """A döntésnapló egy vagy több azonos indokú sorának indoka. Egyenként elutasított versnél a `helyek` a sorok igehelye;
    csoportos sornál a csoport első verse, a `versszam` a csoporté."""
    helyek: Tuple[Igehely, ...]
    versszam: int
    indok: Tuple[IndokResz, ...]


@dataclasses.dataclass(frozen=True)
class MellekletOk:
    ok: Lathato
    leiras: Lathato
    versszam: int
    konyvek: Tuple[KonyvSor, ...]
    indokok: Tuple['MellekletIndok', ...] = ()   # a sorok saját indoka, ahol a közös októl eltér (DT-F241dnm)


@dataclasses.dataclass(frozen=True)
class Melleklet:
    vizsgalat: Vizsgalat
    csoport: Tuple[MellekletOk, ...]
    egyen: Tuple[MellekletOk, ...]


def _konyvenkent(versek, karoli):
    """A versek könyvenként, a Károli-fordítás versrendjében (az ott nem álló vers a végén, betűrendben)."""
    konyvek = {}
    for vers in sorted(frozenset(versek), key=lambda v: (karoli.sorrend(v), v.kod)):
        konyvek.setdefault(vers.konyv, []).append(vers)
    return tuple(KonyvSor(vv[0], tuple(vv)) for vv in konyvek.values())


def szamit(korny):
    v = vizsgalat.szamit(korny)
    karoli = bemenet.b07_karoli(korny.b)

    csoportos, egyenkent = _indokok(korny, v)

    def okok(csoportok, indokok):
        return tuple(MellekletOk(o.ok, o.leiras, o.versszam, _konyvenkent(o.versek, karoli),
                                 tuple(indokok.get(o.ok, ()))) for o in csoportok)

    return Melleklet(vizsgalat=v, csoport=okok(v.csoport_okok, csoportos), egyen=okok(v.egyen_okok, egyenkent))


def _norma(szoveg):
    return szoveg.strip().rstrip('.').casefold()


def _indokok(korny, v):
    """({ok: a csoportos sorok indokai}, {ok: az egyenként elutasított sorok indokai}) a döntésnapló rendjében, a helyek
    kánoni rendjében; az az indok marad ki, amely csak a közös okot (címkét vagy leírást) ismétli. Az azonos szövegű
    egyenkénti indok egyszer áll, a helyei felsorolásával."""
    b = korny.b
    konyvek = b63_konyvek(b)
    rovid = motivum_be.rovid_jelentes(b)
    egyedi, elso = dict(v.csoport_egyedi), dict(v.csoport_elso)
    ok_versei = {o.ok: frozenset(o.versek) for o in v.egyen_okok}
    csoportos, egyen = {}, {}
    sorok = [s for s in vizsgalt_be.vizsgalt_sorok(b, korny.motivum)
             if s.dontes is Dontes.ELUTASITVA and s.ok is not None and s.lapra is not None]
    for s in sorted(sorok, key=lambda s: konyvek.kanoni_kulcs(s.igehely)):
        szoveg = s.lapra[0]
        kozos = {_norma(x.ertek) for x in (s.ok.cimke, s.ok.megjegyzes) if x is not None}
        if _norma(szoveg) in kozos:
            continue
        kulcs = proza(s.ok.cimke)
        indok = tuple(indok_resz(b, rovid, d) for d in s.indok)
        if s.jeloles.csoport_versszam is not None:
            csoportos.setdefault(kulcs, []).append(MellekletIndok(
                (konyvek.lap_igehely(elso.get(s.igehely, s.igehely)),), egyedi[s.igehely], indok))
            continue
        hely = konyvek.lap_igehely(s.igehely)
        if not frozenset(korny_versek(b, hely)) & ok_versei.get(kulcs, frozenset()):
            continue   # a vers más oknál vagy a motívumnál áll
        egyen.setdefault(kulcs, {}).setdefault(szoveg, ([], indok))[0].append(hely)
    return csoportos, {ok: [MellekletIndok(tuple(dict.fromkeys(helyek)), len(helyek), indok)
                            for helyek, indok in lista.values()] for ok, lista in egyen.items()}


def korny_versek(b, hely):
    """Az igehely versei a lap könyvalakjával (a tartomány kibontva)."""
    konyvek = b63_konyvek(b)
    return tuple(konyvek.lap_igehely(dontes_be.vers_igehely(x)) for x in dontes_be.tartomany_versei(hely.kod))


def kapu(modell):
    """A melléklet kapuja: a vizsgálat számegyezése, és okonként a kiírt versek száma a versszám."""
    vizsgalat.kapu(modell.vizsgalat)
    for ok in modell.csoport + modell.egyen:
        if sum(len(k.versek) for k in ok.konyvek) != ok.versszam:
            raise vizsgalat.KapuHiba('a melléklet egy okának verslistája nem a versszáma (%d)' % ok.versszam)
    return modell
