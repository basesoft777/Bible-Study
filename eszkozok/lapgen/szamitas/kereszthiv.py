"""lapgen.szamitas.kereszthiv — a „6. Kereszthivatkozások” szakasz és a Minősítés lapmodellje (S5).

A szakasz a motívum helyeit veti össze a két hagyományos gyűjteménnyel (TSK, legalább a küszöbnyi szavazattal; a
Károli-fordítás megerősített utalásai), helyenként. A Minősítés ugyanezekből az utalásokból azokat számolja, amelyek a
motívum két saját helyét kötik össze, és felsorolja a kereszthivatkozásból vizsgált helyeket a döntésükkel.

A régi generátor szabályai (`blokk_kereszthivatkozasok`, `adatres_minosites`, `minosites_jelolt_sorok`) szerint; a
számok egyetlen helyen képződnek, és a kapu a modellen ellenőrzi őket. A szövegvizsgálat (az ok és az indoklás
egyezése, a forrásnév) a bemeneti rétegé.
"""
import dataclasses
from typing import Optional, Tuple

from lapgen import bemenet, konfig
from lapgen.bemenet import dontes as dontes_be
from lapgen.bemenet import kereszthiv as kh_be
from lapgen.bemenet import motivum as motivum_be
from lapgen.bemenet.nyelv import ok_cellaalakok
from lapgen.ertekek import AjanlasFajta, Dontes, Gyujtemeny, MegerositesFok  # noqa: F401 (a megjelenítő innen veszi)
from lapgen.szamitas.vizsgalat import KapuHiba, adatallitas
from lapgen.szoveg import Igehely, Lathato, MotivumId, Proveniencia, Strong, idezet, prov, prov_fuz, proza


@dataclasses.dataclass(frozen=True)
class KhUtalas:
    """Egy kereszthivatkozás egy forrásversről: a cél, a gyűjtemény és (a TSK-nál) a szavazatszám."""
    cel: Igehely
    gyujtemeny: Gyujtemeny
    szavazat: Optional[int]


@dataclasses.dataclass(frozen=True)
class KhHely:
    """Egy hely, amelyről legalább egy utalás indul: előbb a TSK utalásai (csökkenő szavazatszám szerint), utána a
    Károli-fordításéi."""
    igehely: Igehely
    utalasok: Tuple[KhUtalas, ...]


@dataclasses.dataclass(frozen=True)
class MinPar:
    """Külső megerősítés: utalás a motívum egyik saját helyéről egy másikra."""
    forras: Igehely
    cel: Igehely
    gyujtemeny: Gyujtemeny
    szavazat: Optional[int]


@dataclasses.dataclass(frozen=True)
class Miert:
    """A jelölés oka: a gyűjtemény, a forrásverse(i) (TSK-nál a táblából igazoltak), a célhely, a szavazatok (a TSK-táblából
    igazolt egész számok), a forráshely TSK-találatainak száma, és hogy a Károli is ajánlja-e."""
    fajta: AjanlasFajta
    forrasok: Tuple[Igehely, ...]
    cel: Optional[Igehely]
    szavazatok: Optional[Tuple[int, ...]]   # a TSK-táblából igazolt szavazatok, a forráshelyek sorrendjében
    talalat: Optional[int]
    karoli_is: bool
    utalas_db: Optional[int] = None   # a TSK-tábla szerint egy forráshelyről erre a versre mutató utalások száma, ha több


@dataclasses.dataclass(frozen=True)
class StrongHiv:
    """Strong-hivatkozás a kézi indoklásban: a szó (kézi), a Strong-szám és a rövid magyar jelentés (ha van)."""
    szo: Lathato
    strong: Strong
    glossza: Optional[Lathato]


@dataclasses.dataclass(frozen=True)
class IndokResz:
    """Az indoklás egy darabja: kézi próza, motívum-hivatkozás vagy Strong-hivatkozás (pontosan egy áll)."""
    proza: Optional[Lathato] = None
    motivum: Optional[MotivumId] = None
    motivum_nev: Optional[Lathato] = None   # a motívum olvasói neve (B02 `ui_cimke`): a lapon ez áll, linkkel, nem az azonosító
    strong: Optional[StrongHiv] = None


@dataclasses.dataclass(frozen=True)
class MinJelolt:
    """A kereszthivatkozásból vizsgált hely: a jelölés oka, a döntés, az ok cellakezdő alakja (elutasított helynél,
    ha a cellában áll), és az indoklás darabjai."""
    igehely: Igehely
    miert: Miert
    dontes: Dontes
    ok: Optional[Lathato]
    indok: Tuple[IndokResz, ...]


@dataclasses.dataclass(frozen=True)
class Minosites:
    parok: Tuple[MinPar, ...]
    helyparok: int                 # a különböző helypárok száma, irány nélkül (F278 HF43)
    erintett: int
    n: int
    osszes: int
    jeloltek: Tuple[MinJelolt, ...]
    dontesek: Tuple[Tuple[Dontes, int], ...]
    kozos_olvasoi: Optional[Proveniencia]
    kozos_eredeti: Optional[Proveniencia]
    szazalek: int                  # az érintett helyek aránya a motívum helyeihez, egészre kerekítve
    fele: bool                     # a százalék a „fele” sávban (konfig.MINOSITES_FELE)
    fok: MegerositesFok


@dataclasses.dataclass(frozen=True)
class KhSzakasz:
    n: int
    helyek: Tuple[KhHely, ...]
    nem_vizsgalhato: Tuple[Igehely, ...]
    kihagyott: Tuple[Tuple[Igehely, int], ...]
    osszes: int
    kuszob: int
    szazalek: int                  # az utalást adó helyek aránya a motívum helyeihez, egészre kerekítve
    minosites: Minosites


def _utalas(u):
    return KhUtalas(u.cel, u.gyujtemeny, u.szavazat)


def _vegyes_miert(a, b, vers_kodok):
    """A `TSK_KAROLI` és a `KAROLI` jelölés címkéje a ténylegesen igazoló gyűjteményt nevezi meg (F241-K29): mindkettő →
    „TSK és Károli” (csak-Károli jelölésnél a Károli), csak a TSK → a TSK-mondat (szavazattal), csak a Károli-KH → a
    Károli-mondat. Egyik sem: az ilyen sort a döntésnapló-réteg már kihagyta (`jelolt_kimarad`), ide nem juthat; a
    kapu védőkorlát, hogy forráshely nélküli, hamis mondat ne készülhessen (F241-KI23.26)."""
    forras = a.forrasok[0]
    kar = kh_be.karoli_igazolja(b, forras, vers_kodok)
    tsk = kh_be.tsk_par_szavazatok(b, (forras,), vers_kodok)[0]
    if kar and (a.fajta is AjanlasFajta.KAROLI or tsk):
        return Miert(a.fajta, (forras,), a.cel, None, a.talalat, a.karoli_is)
    if tsk:
        return Miert(AjanlasFajta.TSK, (forras,), None, tsk, None, False, len(tsk) if len(tsk) > 1 else None)
    if kar:
        return Miert(AjanlasFajta.KAROLI, (forras,), None, None, None, False)
    raise KapuHiba('6.: a kereszthivatkozást egyik gyűjtemény sem igazolja: %s → %s (%s)'
                   % (forras.kod, tuple(vers_kodok), a.fajta.value))


def _forras_kapu(b, m, vers_kodok):
    """Gépi kapu (F241-K29): minden „… kereszthivatkozása innen: X” cella X-ét (minden forráshelyét) a címkében megnevezett
    tábla igazolja, különben a generálás bukik. A TSK-cella „Károli is” jelölése legalább egy forráshelyen Károli-KH
    igazolást kíván (F241-KI23.26)."""
    for f in m.forrasok:
        tsk = bool(kh_be.tsk_par_szavazatok(b, (f,), vers_kodok)[0])
        kar = kh_be.karoli_igazolja(b, f, vers_kodok)
        if m.fajta is AjanlasFajta.TSK_KAROLI:
            ok, tabla = tsk and kar, 'a TSK-táblában és a Károli-KH megerősített soraiban'
        elif m.fajta is AjanlasFajta.TSK:
            ok, tabla = tsk, 'a TSK-táblában'
        elif m.fajta is AjanlasFajta.KAROLI:
            ok, tabla = kar, 'a Károli-KH megerősített soraiban'
        else:
            continue
        adatallitas(ok, '6.', tabla, 'a cella forráshelye %s → %s, a címke: %s', f.kod, tuple(vers_kodok),
                    m.fajta.value)
    if m.karoli_is:
        adatallitas(any(kh_be.karoli_igazolja(b, f, vers_kodok) for f in m.forrasok), '6.',
                    'a Károli-KH megerősített soraiban', 'a „Károli is” jelölés: %s → %s',
                    tuple(f.kod for f in m.forrasok), tuple(vers_kodok))


def ajanlas_miert(a, b=None, vers=None):
    """A cella modellje; a gépi kapu (`_forras_kapu`) minden forráshelyet a címkében megnevezett táblával vet össze.
    `b`/`vers` nélkül a modell kapu nélküli. Igazolatlan Károli-jelölésű, forráshely nélküli cella nem készül
    (F241-KI23.26)."""
    if b is None or vers is None:
        return _ajanlas_miert(a, b, vers)
    vers_kodok = dontes_be.tartomany_versei(vers.kod)
    if a.fajta in (AjanlasFajta.TSK_KAROLI, AjanlasFajta.KAROLI):
        if not a.forrasok:
            raise KapuHiba('6.: Károli-jelölés forráshely nélkül (%s): nem igazolható' % vers.kod)
        m = _vegyes_miert(a, b, vers_kodok)
    else:
        m = _ajanlas_miert(a, b, vers)
        if m.karoli_is:
            kar = any(kh_be.karoli_igazolja(b, f, vers_kodok) for f in m.forrasok)
            if kar and not any(kh_be.tsk_par_szavazatok(b, (f,), vers_kodok)[0] for f in m.forrasok):
                m = Miert(AjanlasFajta.KAROLI, m.forrasok[:1], None, None, None, False)
            elif not kar:
                m = Miert(m.fajta, m.forrasok, m.cel, m.szavazatok, m.talalat, False, m.utalas_db)
    _forras_kapu(b, m, vers_kodok)
    return m


def _ajanlas_miert(a, b=None, vers=None):
    """A jelölés oka a cellához. A szavazat és az utalások száma a TSK-táblából jön (`tsk_par_szavazatok`: a forráshely
    → a sor verse pár), nem a jelölt-sor forrás-mezőjének csoportszintű listájából (F284, 1. ellenőrzés 1.): a
    darabszám csak akkor áll, ha egyetlen forráshelyről a TSK-tábla szerint több utalás mutat erre a versre. Ahol a
    pár a táblában nincs, szavazat nélküli a cella. `b`/`vers` nélkül (nem TSK-s ok) a modell szavazat nélküli."""
    szavazatok = utalas_db = None
    forrasok = tuple(a.forrasok)
    if a.szavazatok is not None and b is not None and vers is not None and a.forrasok:
        parok = kh_be.tsk_par_szavazatok(b, a.forrasok, dontes_be.tartomany_versei(vers.kod))
        # a cellában csak a TSK-ból igazolt forráshely áll (2. ellenőrzés 1.); ha egyik sem igazolt, a jelölt minden
        # forráshelye marad, szavazat nélkül
        igazolt = [(f, p) for f, p in zip(a.forrasok, parok) if p]
        if igazolt:
            forrasok = tuple(f for f, _p in igazolt)
            parok = tuple(p for _f, p in igazolt)
        # szavazat csak akkor áll, ha a forráshelyhez kötése egyértelmű: egy forráshelynél legalább egy igazolt pár
        # (több pár: darabszámmal), több forráshelynél mindegyiknek pontosan egy igazolt párja (code-review 1.)
        if len(parok) == 1 and parok[0]:
            szavazatok = parok[0]
            if len(parok[0]) > 1:
                utalas_db = len(parok[0])
        elif len(parok) > 1 and all(len(p) == 1 for p in parok):
            szavazatok = tuple(p[0] for p in parok)
    return Miert(a.fajta, forrasok, a.cel, szavazatok, a.talalat, a.karoli_is, utalas_db)


def motivum_nev(b, motivum):
    """A motívum olvasói neve (B02 `ui_cimke`, kézi mező); ha nincs, a lap megáll (az azonosító nem olvasói név)."""
    sor = motivum_be.b02_motivum(b, motivum)
    if 'ui_cimke' not in sor.kolofon:
        raise KapuHiba('a(z) %s motívumnak nincs olvasói neve (B02 `ui_cimke`)' % motivum.kod)
    return proza(sor.kolofon['ui_cimke'])


def indok_resz(b, rovid, d):
    if d.motivum is not None:
        return IndokResz(motivum=d.motivum, motivum_nev=motivum_nev(b, d.motivum))
    if d.strong is not None:
        magyar = rovid.jelentes(d.strong).magyar
        return IndokResz(strong=StrongHiv(proza(d.kezi), d.strong, idezet(magyar) if magyar is not None else None))
    return IndokResz(proza=proza(d.kezi))


def _kozos(jeloltek):
    """A jelöltsorok közös forrásmegjelölése (a régi `kozos_proveniencia`, ‹M› előtaggal): (olvasói, eredeti), mindkettő
    megjegyzésbe kerül."""
    szamlalo, peldany = {}, {}
    for j in jeloltek:
        if j.prov is not None:
            szamlalo[j.prov.kulcs] = szamlalo.get(j.prov.kulcs, 0) + 1
            peldany.setdefault(j.prov.kulcs, j.prov)
    kozos = [k for k, db in sorted(szamlalo.items(), key=lambda x: (-x[1], x[0]))
             if db >= konfig.KOZOS_PROVENIENCIA_KUSZOB]
    if not kozos:
        return None, None
    if len(kozos) == 1 and szamlalo[kozos[0]] == len(jeloltek):
        p = peldany[kozos[0]]
        return (prov('Minden sor forrásmegjelölése (‹M1›): {}', p.olvasoi),
                prov('*Minden sor forrásmegjelölése (‹M1›): `{}`*', p.harmas))
    return (prov('A közös forrásmegjelölések: {}', prov_fuz(' · ', [
                prov('‹M{}› = {} ({} sor)', i, peldany[k].olvasoi, szamlalo[k]) for i, k in enumerate(kozos, 1)])),
            prov('*A közös forrásmegjelölések: {}*', prov_fuz(' · ', [
                prov('‹M{}› = `{}` ({} sor)', i, peldany[k].harmas, szamlalo[k]) for i, k in enumerate(kozos, 1)])))


def _parok(sorok, utalasok):
    """A motívum két saját helyét összekötő utalások (a motívum sorainak rendjében, a TSK a forrás sorrendjében,
    utána a Károli) az érintett helyek halmaza és a különböző (irány nélküli) helypárok halmaza. Egy hely: a Minősítés és a 7. szakasz is ezt olvassa (Z13, O94)."""
    # helyillesztés tartomány-átfedéssel (Z13, O91): a cél versei közül bármelyik a motívum helye (1Móz 49:22-26
    # a motívum 1Móz 49:25-ét fedi); az érintett hely a motívum helye, nem a tartomány
    versbol = {}
    for sor in sorok:
        for v in dontes_be.tartomany_versei(sor.igehely.kod):
            versbol.setdefault(v, set()).add(sor.igehely)
    parok, latott, erintett, helyparok = [], set(), set(), set()
    for sor in sorok:
        a = sor.igehely
        for u in utalasok.get(a, ()):
            kulcs = (a, u.cel, u.gyujtemeny, u.szavazat)
            fedett = {h for v in dontes_be.tartomany_versei(u.cel.kod) for h in versbol.get(v, ())} - {a}
            if fedett and kulcs not in latott:
                latott.add(kulcs)
                parok.append(MinPar(a, u.cel, u.gyujtemeny, u.szavazat))
                erintett.add(a)
                erintett.update(fedett)
                helyparok.update(frozenset((a, h)) for h in fedett)   # irány nélkül (F278 HF43)
    return parok, erintett, helyparok


def _minosites(b, motivum, sorok, utalasok, osszes):
    """A Minősítés: a motívum két saját helyét összekötő utalások és a kereszthivatkozásból vizsgált helyek."""
    parok, erintett, helyparok = _parok(sorok, utalasok)
    jeloltek_be = kh_be.kereszthiv_jeloltek(b, motivum)
    cella = ok_cellaalakok(b)
    rovid = motivum_be.rovid_jelentes(b)
    jeloltek = []
    for j in jeloltek_be:
        ok = None
        if j.ok is not None and not j.ok_ismetles:
            alak = cella.get(j.ok.cimke.ertek)
            ok = proza(alak if alak is not None else j.ok.cimke)
        jeloltek.append(MinJelolt(j.igehely, ajanlas_miert(j.ajanlas, b, j.igehely), j.dontes, ok, tuple(indok_resz(b, rovid, d) for d in j.indok)))
    dontesek = tuple((d, sum(1 for j in jeloltek if j.dontes is d))
                     for d in (Dontes.BEEPITVE, Dontes.ELUTASITVA, Dontes.NYITVA))
    kozos_olvasoi, kozos_eredeti = _kozos(jeloltek_be)
    arany = len(erintett) / len(sorok)
    szazalek = _szazalek(len(erintett), len(sorok))
    fok = (MegerositesFok.EROS if arany >= konfig.MINOSITES_EROS
           else MegerositesFok.KOZEPES if arany >= konfig.MINOSITES_KOZEPES else MegerositesFok.GYENGE)
    return Minosites(parok=tuple(parok), helyparok=len(helyparok), erintett=len(erintett), n=len(sorok), osszes=osszes,
                     jeloltek=tuple(jeloltek), dontesek=tuple(x for x in dontesek if x[1]),
                     kozos_olvasoi=kozos_olvasoi, kozos_eredeti=kozos_eredeti, szazalek=szazalek,
                     fele=konfig.MINOSITES_FELE[0] <= szazalek <= konfig.MINOSITES_FELE[1], fok=fok)


def _szazalek(a, b):
    return round(100 * a / b) if b else 0


def osszekotott_parok(b, motivum):
    """A motívum saját helyeit összekötő kereszthivatkozások (`MinPar`), ugyanazzal a számítással, mint a 6. szakasz
    Minősítése (Z13, O94: a 7. szakasz ebből tudja, köt-e össze helyeket a lap máshol)."""
    sorok = bemenet.b03_elofordulasok(b, motivum)
    return tuple(_parok(sorok, _gyujt(b, sorok)[3])[0]) if sorok else ()


def _gyujt(b, sorok):
    """A helyenkénti utalások: (helyek, nem vizsgálható, kihagyott, {hely: utalások a forrás sorrendjében})."""
    konyvek = bemenet.b63_konyvek(b)
    kuszob = konfig.TSK_SZAVAZAT_KUSZOB
    helyek, nem_vizsgalhato, kihagyott, utalasok = [], [], [], {}
    for igehely in sorted((sor.igehely for sor in sorok), key=konyvek.rendezo_kulcs):
        if konyvek.step_vers(igehely) is None:
            nem_vizsgalhato.append(igehely)
            continue
        kh, elvetett = kh_be.b43_karoli_kh(b, igehely)
        if elvetett:
            kihagyott.append((igehely, elvetett))
        tsk = tuple(_utalas(u) for u in kh_be.b44_tsk(b, igehely, kuszob))
        kh = tuple(_utalas(u) for u in kh)
        utalasok[igehely] = tsk + kh        # a Minősítés a forrás sorrendjében párosít
        mind = tuple(sorted(tsk, key=lambda u: -u.szavazat)) + kh   # a lapon csökkenő szavazatszám szerint
        if mind:
            helyek.append(KhHely(igehely, mind))
    return helyek, nem_vizsgalhato, kihagyott, utalasok


def szamit(korny):
    b, motivum = korny.b, korny.motivum
    sorok = bemenet.b03_elofordulasok(b, motivum)
    if not sorok:
        raise bemenet.BemenetHiba('B03: a motívumnak nincs előfordulás-sora')
    kuszob = konfig.TSK_SZAVAZAT_KUSZOB
    helyek, nem_vizsgalhato, kihagyott, utalasok = _gyujt(b, sorok)
    osszes = sum(len(h.utalasok) for h in helyek)
    return KhSzakasz(n=len(sorok), helyek=tuple(helyek), nem_vizsgalhato=tuple(nem_vizsgalhato),
                     kihagyott=tuple(kihagyott), osszes=osszes, kuszob=kuszob,
                     szazalek=_szazalek(len(helyek), len(sorok)), minosites=_minosites(b, motivum, sorok, utalasok, osszes))


def kapu(m):
    """A szakasz számegyezése a modellen: a felsorolt és a versenként nem vizsgálható helyek együtt sem több, mint a
    motívum helyei, és egy hely legfeljebb egyszer áll (GK-A1); az összes utalás a felsoroltak összege; a Minősítés
    párjai a felsorolt utalások közül valók; a döntések összege a vizsgált helyek száma. Eltérésnél KapuHiba."""
    felsorolt_helyek = [h.igehely for h in m.helyek] + list(m.nem_vizsgalhato)
    if len(felsorolt_helyek) > m.n or len(frozenset(felsorolt_helyek)) != len(felsorolt_helyek):
        raise KapuHiba('6.: a felsorolt (%d) és a versenként nem vizsgálható (%d) helyek között ismétlődés van, vagy '
                       'több, mint a motívum %d helye' % (len(m.helyek), len(m.nem_vizsgalhato), m.n))
    if sum(len(h.utalasok) for h in m.helyek) != m.osszes or m.minosites.osszes != m.osszes:
        raise KapuHiba('6.: az utalások összege nem a kimondott szám (%d)' % m.osszes)
    felsorolt = frozenset((h.igehely, u.cel, u.gyujtemeny, u.szavazat) for h in m.helyek for u in h.utalasok)
    mi = m.minosites
    for p in mi.parok:
        if (p.forras, p.cel, p.gyujtemeny, p.szavazat) not in felsorolt:
            raise KapuHiba('Minősítés: a %s → %s pár nem áll a 6. szakasz utalásai között' % (p.forras.kod, p.cel.kod))
    if mi.erintett > mi.n or (mi.parok and mi.erintett < 2):
        raise KapuHiba('Minősítés: az érintett helyek száma (%d) nem lehetséges' % mi.erintett)
    if mi.parok and mi.helyparok < 1:   # felső korlát nincs: egy tartomány-célú utalás több motívumhelyet fedhet
        raise KapuHiba('Minősítés: a helypárok száma (%d) nem lehetséges (%d utalás)' % (mi.helyparok, len(mi.parok)))
    if sum(db for _d, db in mi.dontesek) != len(mi.jeloltek):
        raise KapuHiba('Minősítés: a döntések összege nem a vizsgált helyek száma (%d)' % len(mi.jeloltek))
    return m
