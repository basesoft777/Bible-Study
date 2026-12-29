"""lapgen.szamitas.vizsgalat — a vizsgálat számai: mi tartozik a motívumhoz, mi esett ki és miért.

Közös modell a „Döntési út” szakaszhoz és a kizárt versek mellékletéhez: mindkettő ebből számol, ezért a számaik
egyeznek. Minden vers egyszer számít: a motívum versei, a csoportosan kizárt versek, az egyenként elutasított
versek és a döntésre váró versek egymást kizáró halmazok. A teljesség-mérés döntés nélkül maradt versei
(`lapgen.dontetlen`) is döntésre váróként számítanak (`dontetlen`).

A kapu (`kapu`) a modellen fut, nem a kiírt szövegen: a számok összeadódnak, a csoportos okok verslistája
igazolja a versszámot, egy vers sem áll kétszer, és a motívum verse nem áll a kizártak között.
"""
import dataclasses
import re
from typing import Optional, Tuple

from lapgen import bemenet, konfig
from lapgen.bemenet import dontes as dontes_be
from lapgen.bemenet.dontes import Dontes
from lapgen.bemenet.konyvek import b63_konyvek
from lapgen.dontetlen import dontes_nelkul, hivatkozott_tagok
from lapgen.szoveg import Igehely, Kulcs, Lathato, Proveniencia, Strong, idezet, prov, proza


class KapuHiba(bemenet.BemenetHiba):
    """BUKÁS: a lapmodell számai nem egyeznek. A lap nem íródik ki."""


def adatallitas(igazolt, szakasz, tabla, allitas, *ertekek):
    """Az adatállítás-kapu (F285.0, DT-F285b; a K29-kapu általánosítása): amit a lap egy mondata egy adatról állít
    (szám, forrás, hivatkozott hely, címke → adatkészlet), azt a megnevezett tábla (`tabla`) igazolja, különben a
    generálás bukik. A hívó maga veti össze az állítást a táblával (`igazolt`); ez a függvény a bukás egységes formája
    (az állítás leírása: `allitas` minta az `ertekek`-kel), és a kapu lefedettségének egy helye: a hívói az
    `adatallitas(` hívások (`grep`). Visszaadja az `igazolt` értéket."""
    if not igazolt:
        raise KapuHiba('%s: a lap állítása (%s) nincs igazolva %s' % (szakasz, allitas % ertekek, tabla))
    return igazolt


_HTML_JELEK = ('<', '>', '&')


def html_ben(burkolo):  # ok: #729
    """Kapu a HTML-jelölésű (lenyíló) blokkba kerülő kézi szövegre és idézetre: `<`, `>` vagy `&` jel nem állhat
    benne. A generátor a szöveget nem írja át, így át sem kódolja: az ilyen szöveg a forrásban javítandó."""
    if burkolo is not None and any(jel in burkolo.ertek for jel in _HTML_JELEK):
        raise bemenet.BemenetHiba('a(z) `%s` mező szövege HTML-jelet tartalmaz (<, > vagy &), ezért lenyíló blokkba '
                                  'nem kerülhet: %s' % (burkolo.mezo, burkolo.ertek[:80]))
    return burkolo


@dataclasses.dataclass(frozen=True)
class Pelda:
    """Egy csoportosan kizárt vers példaként: az igehely és a Károli-szövege."""
    igehely: Igehely
    szoveg: Lathato


@dataclasses.dataclass(frozen=True)
class OkCsoport:
    """Egy elutasítási ok versei. `versszam`: a döntésnaplóból számolt versszám; `versek`: a versek listája
    (csoportos oknál a csoportlistából, egyenkénti oknál a döntésnaplóból)."""
    ok: Lathato
    leiras: Lathato
    versszam: int
    versek: Tuple[Igehely, ...]
    peldak: Tuple[Pelda, ...] = ()


@dataclasses.dataclass(frozen=True)
class Kereses:
    """A teljesség-mérés egy keresése: a kulcsa (olvasói neve a névtáblában), a versszáma és a forrássora."""
    kulcs: Kulcs
    versszam: int
    forrassor: Proveniencia
    strongok: Tuple[Strong, ...] = ()   # a szótári keresés szavai, ha eltérnek az 1.2 listájától (DT-F241dnm, #27)
    forrasok: Tuple[Kulcs, ...] = ()    # a mérés forrásainak B-azonosítói (a mellékletben olvasói névvel; #56)


@dataclasses.dataclass(frozen=True)
class Vizsgalat:
    bent: int                                   # a motívum versei (a tartomány-sorok versenként)
    helyek: int                                 # a motívum helyei (előfordulás-sorok)
    tobbverses: int                             # a helyek közül azok száma, amelyek több verset fognak át (F278, HF15)
    csoport: int                                # csoportosan kizárt versek
    egyen: int                                  # egyenként elbírált és elutasított versek
    nyitva: int                                 # döntésre váró versek
    osszes: int                                 # megvizsgált versek, minden vers egyszer
    ajanlas: int                                # kereszthivatkozás-gyűjtemény ajánlásából jött versek
    bent_versek: Tuple[Igehely, ...]
    csoport_okok: Tuple[OkCsoport, ...]
    egyen_okok: Tuple[OkCsoport, ...]
    keresesek: Optional[Tuple[Kereses, ...]]    # None: a motívumnak nincs teljesség-mérése (kimondott hiány)
    csoport_egyedi: Tuple[Tuple[Igehely, int], ...] = ()   # a csoportos sorok egyedi versszáma (igehely, szám)
    csoport_elso: Tuple[Tuple[Igehely, Igehely], ...] = ()  # a csoportos sor igehelye → a csoport kánoni első tagja
                                                            # (csak igazolt taglistánál; F269, HF02)
    bent_kodok: frozenset = frozenset()         # a motívum versei döntésnapló-kódként (a nem csoportos sor súlyához,
                                                # F241-K25: a `bent_versek` lap-alakja nem vethető össze a sor verseivel)
    fedetlen: Tuple[Tuple[Igehely, Tuple[Igehely, ...], Optional[Strong]], ...] = ()   # a sorok azon versei, amelyeket az
                                                # 1.2 tábla egyik keresése sem hoz: (a sor igehelye, a versek, a csoport
                                                # kulcsszava, ha a csoportlista blokkja egy szó; DT-F241dnz)
    dontetlen: int = 0                          # a teljesség-mérés döntés nélkül maradt versei (F241-KI23.26)


_BLOKK_SZO_RX = re.compile(r'([HG]\d{4}[a-z]?)(?:/.*)?$')


def _fedetlen(jeloltek, donteses, lista, keresesek, bent):
    """A `Vizsgalat.fedetlen` mezője: soronként azok a versek, amelyeket a teljesség-mérés egyik keresése és egyik
    kereszthivatkozás sem hoz (a motívum versei nélkül). Mérés nélkül üres."""
    if keresesek is None:
        return ()
    hozott = set(bent).union(*(k.versek for k in keresesek))
    hozott.update(v for j in jeloltek if j.ajanlas for v in dontes_be.tartomany_versei(j.igehely.kod))
    ki = []
    for j in jeloltek:
        if j.dontes not in donteses or j.ajanlas:
            continue
        versek, szo = dontes_be.tartomany_versei(j.igehely.kod), None
        if j.csoport_versszam is not None:
            if lista is None or j.lista_blokk is None:
                continue
            versek, szo = lista.tagok(j.lista_oszlop, j.lista_blokk, j.lista_halo), _BLOKK_SZO_RX.match(j.lista_blokk)
        kint = tuple(dontes_be.vers_igehely(v) for v in versek if v not in hozott)
        if kint:
            ki.append((j.igehely, kint, Strong(szo.group(1)) if szo else None))
    return tuple(ki)


def _tobbverses(kod):
    """Több verset fog át az igehely: a tartomány kibontva több vers, vagy a kódban tartomány-kötőjel áll (F278, HF15)."""
    return len(dontes_be.tartomany_versei(kod)) > 1 or bool(re.search(r':\d+[-–]', kod))


def _tagok(jelolt, lista, kulon):
    """A csoportos sor tagjai a csoportlistából; None, ha a lista nem igazolja a sor versszámát."""
    if jelolt.osszesito_versszam is None:
        raise bemenet.BemenetHiba('B04: a csoportos sor indoklása nem nevezi meg a versszámot: %s'
                                  % jelolt.igehely.kod)
    if lista is None or jelolt.lista_blokk is None:
        return None
    tagok = [t for t in lista.tagok(jelolt.lista_oszlop, jelolt.lista_blokk, jelolt.lista_halo) if t not in kulon]
    if len(tagok) != jelolt.osszesito_versszam or len(tagok) != jelolt.csoport_versszam:
        return None
    return tagok


def _okcsoport(ok, versszam, versek, konyvek, peldak=()):
    """Az ok csoportja; a versek kánoni (bibliai) rendben, nem a döntésnapló szerinti szöveges sorrendben (F269, HF113)."""
    html_ben(ok.cimke)
    html_ben(ok.megjegyzes)
    return OkCsoport(ok=proza(ok.cimke), leiras=proza(ok.megjegyzes if ok.megjegyzes is not None else ok.cimke),
                     versszam=versszam,
                     versek=tuple(konyvek.lap_igehely(h) for h in sorted((dontes_be.vers_igehely(v) for v in versek),
                                                                         key=konyvek.kanoni_kulcs)),
                     peldak=tuple(peldak))


def szamit(korny):
    """A vizsgálat modellje a döntésnaplóból, az előfordulás-sorokból és a teljesség-mérésből."""
    b, motivum = korny.b, korny.motivum
    sorok = bemenet.b03_elofordulasok(b, motivum)
    jeloltek = dontes_be.b04_jeloltek(b, motivum)
    okok = dontes_be.b56_okok(b, motivum)
    karoli = bemenet.b07_karoli(b)
    mai_strongok = frozenset(strong.kod for sor in sorok for strong in sor.strongok)
    keresesek = dontes_be.b05_teljesseg(b, motivum, mai_strongok)
    lista = dontes_be.b06_csoportlista(b, motivum)
    # az 1.2 „A motívum szavai” sora: a hordozó elemek Strong-részei (DT-F241dno, 5.)
    lanc = frozenset(r.kod for sor in sorok for r in sor.gerinc_reszek if isinstance(r, Strong))
    donteses = (Dontes.ELUTASITVA, Dontes.NYITVA)

    bent = []
    for sor in sorok:
        bent.extend(v for v in dontes_be.tartomany_versei(sor.igehely.kod) if v not in bent)
    bent_halmaz = frozenset(bent)

    konyvek = b63_konyvek(b)
    # a csoportos sorok egyedi tagjai: a két csoportban is álló vers a döntésnaplóban előbb álló csoportnál számít
    kulon = frozenset(j.igehely.kod for j in jeloltek if j.kulon_sor and j.osszesito_versszam is None)
    latott, egyedi, egyedi_hely, elso_tag = set(), {}, {}, {}
    for j in jeloltek:
        if j.csoport_versszam is None or j.dontes not in donteses:
            continue
        tagok = _tagok(j, lista, kulon)
        if tagok is None:
            egyedi[j.igehely.kod] = (j.csoport_versszam, None)
            egyedi_hely[j.igehely.kod] = j.igehely
            continue
        # a sor igehelye a döntésnaplóban „a blokk egy verse”; a lapon a csoport kánoni első verse áll (F269, HF02)
        elso_tag[j.igehely.kod] = (j.igehely, min((dontes_be.vers_igehely(t) for t in tagok), key=konyvek.kanoni_kulcs))
        ujak = [t for t in tagok if t not in latott]
        latott.update(ujak)
        egyedi[j.igehely.kod] = (len(ujak), ujak)
        egyedi_hely[j.igehely.kod] = j.igehely

    ok_szerint, csoport_db, csoport_tagok, csoport_peldak, egyen = {}, {}, {}, {}, {}
    csoport = nyitva_csoportos = ajanlas = 0
    for j in jeloltek:
        if j.dontes not in donteses:
            continue
        n = j.csoport_versszam
        if n is not None and j.igehely.kod in egyedi:
            n = egyedi[j.igehely.kod][0]
        ok = okok.besorol(j.indoklas) if j.dontes is Dontes.ELUTASITVA else None
        versei = dontes_be.tartomany_versei(j.igehely.kod)
        if j.ajanlas:
            ajanlas += n or len(versei)
        if n is not None:
            if ok is None:
                nyitva_csoportos += n
                continue
            kulcs = ok.cimke.ertek
            ok_szerint[kulcs] = ok
            csoport += n
            csoport_db[kulcs] = csoport_db.get(kulcs, 0) + n
            tagok = egyedi.get(j.igehely.kod, (n, None))[1]
            if tagok is None:
                raise bemenet.BemenetHiba('B06: %s: a csoport %d versének taglistája nem igazolja a számot'
                                          % (j.igehely.kod, j.csoport_versszam))
            csoport_tagok.setdefault(kulcs, []).extend(tagok)
            csoport_peldak.setdefault(kulcs, []).append(j.igehely)
            continue
        for vers in versei:
            if vers in bent_halmaz:
                continue
            allapot = egyen.setdefault(vers, [set(), None])
            allapot[0].add(j.dontes)
            if ok is not None and allapot[1] is None:
                allapot[1] = ok
    nyitva = nyitva_csoportos + sum(1 for dontesek, _ok in egyen.values() if Dontes.NYITVA in dontesek)
    egyen_versek = {}
    for vers, (dontesek, ok) in egyen.items():
        if Dontes.NYITVA not in dontesek and ok is not None:
            ok_szerint[ok.cimke.ertek] = ok
            egyen_versek.setdefault(ok.cimke.ertek, []).append(vers)
    n_egyen = sum(len(vv) for vv in egyen_versek.values())
    dontetlen = len(dontes_nelkul(
        None if keresesek is None else frozenset().union(*(k.versek for k in keresesek)),
        [s.igehely.kod for s in sorok] + [j.igehely.kod for j in jeloltek],
        hivatkozott_tagok(() if lista is None else lista.sorok(),
                          ((j.lista_oszlop, j.lista_blokk, j.lista_halo) for j in jeloltek)),
        dontes_be.tartomany_versei))

    def peldak(kulcs):
        ki = []
        # a példák kánoni sorrendben (F241.Z16, O52); a döntésnapló sorrendje a számításé, nem a lapé
        for hely in sorted(csoport_peldak[kulcs], key=konyvek.kanoni_kulcs)[:konfig.CSOPORT_PELDA_DB]:
            szoveg = karoli.szoveg(hely)
            if szoveg is not None:
                ki.append(Pelda(konyvek.lap_igehely(hely), idezet(html_ben(szoveg))))
        return ki

    return Vizsgalat(
        bent=len(bent), helyek=len(sorok), tobbverses=sum(1 for sor in sorok if _tobbverses(sor.igehely.kod)),
        csoport=csoport, egyen=n_egyen, nyitva=nyitva,
        osszes=len(bent) + n_egyen + csoport + nyitva + dontetlen, ajanlas=ajanlas, dontetlen=dontetlen,
        bent_versek=tuple(konyvek.lap_igehely(dontes_be.vers_igehely(v)) for v in bent),
        csoport_okok=tuple(_okcsoport(ok_szerint[k], n, csoport_tagok[k], konyvek, peldak(k))
                           for k, n in sorted(csoport_db.items(), key=lambda x: (-x[1], x[0]))),
        egyen_okok=tuple(_okcsoport(ok_szerint[k], len(vv), vv, konyvek)
                         for k, vv in sorted(egyen_versek.items(), key=lambda x: (-len(x[1]), x[0]))),
        keresesek=None if keresesek is None else tuple(
            Kereses(k.kulcs, k.versszam, prov('{}', k.forrassor),
                    k.strongok if k.strongok and {s.kod for s in k.strongok} != lanc else (), k.forrasok)
            for k in keresesek),
        csoport_egyedi=tuple((egyedi_hely[kod], n) for kod, (n, _tagok) in egyedi.items()),
        csoport_elso=tuple(elso_tag.values()), bent_kodok=bent_halmaz,
        fedetlen=_fedetlen(jeloltek, donteses, lista, keresesek, bent))


def kapu(v):
    """A vizsgálat számegyezés-kapuja a modellen (GK-09, GK-21, a melléklet-kapu). Eltérésnél KapuHiba."""
    for ok in v.csoport_okok + v.egyen_okok:
        if len(ok.versek) != ok.versszam:
            raise KapuHiba('a vizsgálat számai nem egyeznek: egy ok verslistája %d vers, a versszáma %d'
                           % (len(ok.versek), ok.versszam))
    kizartak = [vers for ok in v.csoport_okok + v.egyen_okok for vers in ok.versek]
    if len(kizartak) != len(frozenset(kizartak)):
        raise KapuHiba('a vizsgálat számai nem egyeznek: %d kizárt vers többször áll'
                       % (len(kizartak) - len(frozenset(kizartak))))
    if sum(ok.versszam for ok in v.csoport_okok) != v.csoport or sum(ok.versszam for ok in v.egyen_okok) != v.egyen:
        raise KapuHiba('a vizsgálat számai nem egyeznek: az okok versszámainak összege nem a csoportosan kizárt '
                       '(%d) és az egyenként elutasított (%d) versek száma' % (v.csoport, v.egyen))
    if frozenset(kizartak) & frozenset(v.bent_versek):
        raise KapuHiba('a vizsgálat számai nem egyeznek: %d vers a motívumhoz is tartozik, és kizártként is áll'
                       % len(frozenset(kizartak) & frozenset(v.bent_versek)))
    if not 0 <= v.tobbverses <= v.helyek:
        raise KapuHiba('a vizsgálat számai nem egyeznek: a több verses helyek száma (%d) nem fér a helyek számába (%d)'
                       % (v.tobbverses, v.helyek))
    if len(v.bent_versek) != v.bent or v.bent + v.csoport + v.egyen + v.nyitva + v.dontetlen != v.osszes:
        raise KapuHiba('a vizsgálat számai nem egyeznek: %d + %d + %d + %d + %d nem %d'
                       % (v.bent, v.csoport, v.egyen, v.nyitva, v.dontetlen, v.osszes))
    return v
