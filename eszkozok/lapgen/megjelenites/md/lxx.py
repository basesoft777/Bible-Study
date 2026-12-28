"""lapgen.megjelenites.md.lxx — az „5. LXX-fordítói döntések” szakasz (S4).

Minden látható mondat a sablontáblából jön (`s5.*`); a szöveg a lapmodell idézeteiből. Az olvasói bekezdés a szóhíd
összegzése (a régi `olvasoi_kovetkeztetes.lxx_hid`); a 4.6 mondatai ugyanezt a számlálót olvassák.
"""
from lapgen.megjelenites.md import keret as K
from lapgen.megjelenites.md.szocikkek import szo_nevelovel
from lapgen.szamitas.hatastortenet import szam_rag
from lapgen.szamitas.lxx import GorogFajta, Itelet
from lapgen.szoveg import prov

AZONOSITO = 'lxx'
_SZAMNEV_MAX = 10
_FEJLEC = ('s5.fejlec.vers', 's5.fejlec.lxx', 's5.fejlec.heber', 's5.fejlec.gorog', 's5.fejlec.itelet')
_HATASTORTENET = 'hatastortenet'


def szamnev(ny, n):
    """A szám szóval (egy … tíz), fölötte számjeggyel (a régi `_SZAMNEV`)."""
    return ny.s(ny.kulcs('szamnev', str(n))) if 1 <= n <= _SZAMNEV_MAX else ny.s('szam', n=n)


def jelzo(ny, fok):
    """A híd erőssége (a modell fokozata; a régi `lxx_hid_jelzo`)."""
    return ny.s(ny.kulcs('s5.jelzo', fok.value))


def hid_bekezdes(ny, m):
    """Az 5. szakasz olvasói bekezdése (a régi `lxx_hid`; görög szó nélkül a régi `lxx`, `nincs_gorog`)."""
    sz = m.szamlalo
    n = sz.osszes()
    if m.nincs_gorog:
        return ny.s('s5.hid', mondatok=(nincs_gorog_mondat(ny, sz, m.heber_db == 1),))
    mondatok = [ny.s('s5.hid.n', n=n)]
    par_n = sz.egyezo + sz.szocsalad + sz.eltero
    par_vers = par_n + m.par_minusz   # a párral bíró szó versei: a görögből hiányzó is (F278, HF42)
    nevek = tuple(szo_nevelovel(ny, szo) for szo in m.par_nevek)
    if nevek:
        reszek = tuple(ny.s(k, n=db) for k, db in (('s5.hid.egyezo', sz.egyezo), ('s5.hid.szocsalad', sz.szocsalad),
                                                    ('s5.hid.eltero', sz.eltero)) if db)
        szn = szamnev(ny, len(nevek))
        if not reszek:
            mondatok.append(ny.s('s5.hid.par.ures', szamnev=szn, nevek=nevek, n=par_vers))
        elif len(nevek) == 1:   # „E szó” (DT-F280b, HF109)
            mondatok.append(ny.s('s5.hid.par.egy', nevek=nevek, n=par_vers, reszek=reszek))
        else:
            mondatok.append(ny.s('s5.hid.par', szamnev=szn, nevek=nevek, n=par_vers, reszek=reszek))
    if sz.nincs_par:
        mondatok.append(ny.s('s5.hid.nincs_par.tobbi' if nevek else 's5.hid.nincs_par.mind', n=sz.nincs_par))
    # önálló, ponttal záródó mondatok: az `s5.hid` szóközzel fűzi őket (F241r; a régi `s5.hid.tobbi` vesszővel és
    # „és”-sel fűzte, és pontot tett utánuk: „… nem állapítja meg. és 1 verset … nem párosít..”)
    nincs_szo = 's5.hid.nincs_szo.egy_szo' if m.heber_db == 1 else 's5.hid.nincs_szo'   # DT-F241dno, 7.
    mondatok.extend(ny.s(k, n=db) for k, db in (('s5.hid.fuggoben', sz.fuggoben), (nincs_szo, sz.nincs_szo),
                                                 ('s5.hid.szamozas', sz.szamozas), ('s5.hid.minusz', sz.minusz)) if db)
    if par_n:
        mondatok.append(ny.s('s5.hid.kov', jelzo=jelzo(ny, m.fok)))   # a számok a fenti mondatokban (Z13 O32)
    return ny.s('s5.hid', mondatok=tuple(mondatok))


def nincs_gorog_mondat(ny, sz, egy_szo=False):
    """A görög szó nélküli motívum mondata (DT1028, 3A; a régi `olvasoi_kovetkeztetes.lxx`, `nincs_gorog`, a
    következtetés nélkül, Z13 O32). Görög szó nélkül minden eltérő vers a `nincs_par`-ba kerül (a régi „saját görög
    szóval”); a függőben és a számozás miatt nem párosított vers a régi `egyeb` szerint együtt áll."""
    if sz.egyezo or sz.szocsalad:
        raise ValueError('5.: görög szó nélkül egyező vagy szócsaládos vers nem lehet')
    nincs_szo = 's5.hid.nincs_gorog.nincs_szo.egy_szo' if egy_szo else 's5.hid.nincs_gorog.nincs_szo'
    reszek = tuple(ny.s(k, n=db) for k, db in (('s5.hid.nincs_gorog.sajat', sz.nincs_par + sz.eltero),
                                                ('s5.hid.nincs_gorog.minusz', sz.minusz),
                                                (nincs_szo, sz.nincs_szo),
                                                ('s5.hid.nincs_gorog.egyeb', sz.fuggoben + sz.szamozas)) if db)
    tobbi = ny.s('s5.hid.nincs_gorog.tobbi', elemek=reszek) if reszek else ny.s('s5.hid.nincs_gorog.egyik_sem')
    return ny.s('s5.hid.nincs_gorog', n=sz.osszes(), tobbi=tobbi)


def _hivatkozas(ny, g):
    if g.kiejtes is None:
        raise ValueError('5.: a görög megfelelőnek nincs kiejtése')
    if g.strong is None:
        return g.kiejtes
    if g.glossza is None:
        return ny.s('s5.strong.glossza_nelkul', kiejtes=g.kiejtes, strong=g.strong)
    return ny.s('s5.strong', kiejtes=g.kiejtes, strong=g.strong, glossza=g.glossza)


def _gorog(ny, g):
    if g.fajta is GorogFajta.SZOVEG:
        hiv = _hivatkozas(ny, g)
        # a szótári alak csak akkor áll külön, ha eltér a versbeli alaktól (F241.Z16, O88)
        if g.alak_azonos:
            return ny.s('s5.gorog.szoveg.azonos', alak=g.alak, hiv=hiv)
        if g.alak_kiejtes is not None:
            return ny.s('s5.gorog.szoveg.potlas', alak=g.alak, potlas=g.alak_kiejtes, lemma=g.lemma, hiv=hiv)
        return ny.s('s5.gorog.szoveg', alak=g.alak, lemma=g.lemma, hiv=hiv)
    if g.fajta is GorogFajta.DONTES:
        return ny.s('s5.gorog.dontes', lemma=g.lemma, hiv=_hivatkozas(ny, g))
    if g.fajta is GorogFajta.TARSITAS:
        return ny.s('s5.gorog.tarsitas', lemma=g.lemma, kiejtes=g.kiejtes)
    if g.fajta is GorogFajta.MINUSZ:
        return ny.s('s5.gorog.minusz')
    return ny.s('jel.nincs')


def _lxx(ny, sor):
    if sor.lxx is None:
        return ny.s('jel.nincs')
    return ny.s('s5.lxx.elter' if sor.lxx.elter else 's5.lxx', konyv=sor.vers, fej=sor.lxx.fej, vers=sor.lxx.vers)


def _heber(ny, h):
    if h is None:
        return ny.s('jel.nincs')
    if h.kiejtes is None:
        return ny.s('d12.szo.kiejtes_nelkul', alak=h.alak)
    return ny.s('d12.szo', alak=h.alak, kiejtes=h.kiejtes)


def magyarazat(ny, sorok):
    """A tábla alatti magyarázat: versenként egy sor az alap; ha egy vers több sorban áll, a mondat ezt is kimondja
    (F284, 4.3)."""
    tobb_sor = len({sor.vers for sor in sorok}) < len(sorok)
    return ny.s('s5.magyarazat.tobb_sor' if tobb_sor else 's5.magyarazat')


def _itelet(ny, itelet, egy_szo):
    """Az ítélet cellája; a „nincs szó” egyetlen héber szónál egyes számban áll (DT-F241dno, 7.)."""
    if itelet is Itelet.NINCS_SZO and egy_szo:
        return ny.s('s5.itelet.nincs_szo.egy_szo')
    return ny.s(ny.kulcs('s5.itelet', itelet.value))


def megjelenit(iro, modell, keret, forrasok):
    ny = keret.ny
    K.szakasz_cim(iro, keret, AZONOSITO)
    K.blokk_nyit(iro, keret, AZONOSITO, forrasok)
    K.olvasoi_bekezdes(iro, hid_bekezdes(ny, modell))
    iro.sor(ny.s('s5.bevezeto'))
    iro.ures()
    iro.tabla_sor(tuple(ny.s(k) for k in _FEJLEC))
    iro.tabla_elvalaszto(len(_FEJLEC))
    for sor in modell.sorok:
        iro.tabla_sor((ny.s('s5.vers', vers=sor.vers), _lxx(ny, sor), _heber(ny, sor.heber), _gorog(ny, sor.gorog),
                       _itelet(ny, sor.itelet, modell.heber_db == 1)))
    iro.ures()
    iro.sor(magyarazat(ny, modell.sorok))
    iro.ures()
    mondatok = osszesites(ny, modell.szamlalo, modell.heber_db == 1)
    if mondatok:
        iro.sor(ny.s('s5.osszesites', mondatok=mondatok))
        iro.ures()
    K.blokk_zar(iro, keret, AZONOSITO)


# az összegsor esetfajtái: a nullás fajta nem kerül a mondatba (F241.Z16, O89); a pár nélküli eset vesszős
# tagja a keret végére kerül („…eset, továbbá n eset, ahol…”, az integrátori átolvasás #90)
_OSSZ_ESET = (Itelet.EGYEZO, Itelet.SZOCSALAD, Itelet.ELTERO, Itelet.MINUSZ)
_OSSZ_KULON = (Itelet.FUGGOBEN, Itelet.SZAMOZAS)


def osszesites(ny, sz, egy_szo=False):
    """Az 5. szakasz összegsorának mondatai: az esetfajták a nem nullás számokkal (a pár nélküli eset a keret
    végén), a függőben maradt és a számozás miatt nem párosítható eset külön mondatban (mindkettő: egy mondat),
    ha van; mondat nem kezdődik számjeggyel (#92/#93)."""
    elemek = tuple(ny.s(ny.kulcs('s5.osszesites.eset', it.value), n=getattr(sz, it.value))
                   for it in _OSSZ_ESET if getattr(sz, it.value))
    par = ny.s('s5.osszesites.eset.nincs_par', n=sz.nincs_par) if sz.nincs_par else None
    if elemek and par:
        mondatok = [ny.s('s5.osszesites.esetek.tovabba', elemek=elemek, tovabba=par)]
    elif elemek:
        mondatok = [ny.s('s5.osszesites.esetek', elemek=elemek)]
    elif par:
        mondatok = [ny.s('s5.osszesites.esetek.csak', elem=par)]
    else:
        mondatok = []
    if sz.fuggoben and sz.szamozas:
        mondatok.append(ny.s('s5.osszesites.fuggoben_szamozas', f=sz.fuggoben, s=sz.szamozas))
    else:
        mondatok += [ny.s(ny.kulcs('s5.osszesites', it.value), n=getattr(sz, it.value))
                     for it in _OSSZ_KULON if getattr(sz, it.value)]
    if sz.nincs_szo:
        kulcs = 's5.osszesites.nincs_szo.egy_szo' if egy_szo else 's5.osszesites.nincs_szo'
        mondatok.append(ny.s(kulcs, n=sz.nincs_szo))
    return tuple(mondatok)


# --- a 4.6 (LXX-híd) ------------------------------------------------------------------------------------------------
_RESZ_NINCS_PAR = (('s4.p6.resz.minusz', 'minusz'), ('s4.p6.resz.fuggoben', 'fuggoben'),
                   ('s4.p6.resz.szamozas', 'szamozas'))
_RESZ_PAR = (('s4.p6.resz.egyezo', 'egyezo'), ('s4.p6.resz.szocsalad', 'szocsalad'), ('s4.p6.resz.mas', 'eltero'),
             ('s4.p6.resz.minusz', 'minusz'), ('s4.p6.resz.fuggoben', 'fuggoben'), ('s4.p6.resz.szamozas', 'szamozas'))


def rovid_mondat(ny, m, keret):
    """A 4.6 olvasói mondata mindkét nyelvrészen (a régi `lxx_hid_rovid`), az 5. szakaszra mutató hivatkozással."""
    sz = m.szamlalo
    par_n = sz.egyezo + sz.szocsalad + sz.eltero
    cim, horgony = K.szamozott_cim(keret, AZONOSITO), K.szakasz_horgony(keret, AZONOSITO)
    if not m.par_nevek or not par_n:
        return ny.s('s4.p6.rovid.ures', cim=cim, horgony=horgony)
    return ny.s('s4.p6.rovid', szamnev=szamnev(ny, len(m.par_nevek)),
                nevek=tuple(szo_nevelovel(ny, szo) for szo in m.par_nevek),
                jelzo=jelzo(ny, m.fok), cim=cim, horgony=horgony)   # az arány az 5. szakaszé (F241.Z16, O71)


def _szo_mondat(ny, mondat, szo_nagy):
    sz = mondat.szamlalo
    n, nev = sz.osszes(), szo_nagy(ny, mondat.szo)
    # a szó helyeinek és verseinek száma eltér (a tartomány két verse egy hely): a mondat mindkettőt mondja (F241-D23 M1)
    hely = not (mondat.helyek is None or mondat.helyek == n)
    kul = {'h': mondat.helyek} if hely else {}
    # a szópáros formula neve (DT-F241dnm, #24); görög szó nélküli motívumnál az általános ág fut (DT-F241dno, 8.)
    if mondat.nev_tars is not None and not hely and mondat.gorog_db:
        kulcs = 's4.p6.szo.nincs_par.nev.egy_szo' if mondat.gorog_db == 1 else 's4.p6.szo.nincs_par.nev'
        return ny.s(kulcs, nev=nev, n=n, k=mondat.nev_tars_versek,
                    rag=ny.nev('szamrag', szam_rag(mondat.nev_tars_versek)), tars=szo_nevelovel(ny, mondat.nev_tars))
    if not mondat.van_par:
        reszek = ((ny.s('s4.p6.resz.mas', n=sz.nincs_par + sz.eltero),) if sz.nincs_par + sz.eltero else ()) + tuple(
            ny.s(k, n=getattr(sz, m)) for k, m in _RESZ_NINCS_PAR if getattr(sz, m))
        if reszek:
            kulcs = 's4.p6.szo.nincs_par.helyek' if hely else 's4.p6.szo.nincs_par'
            return ny.s(kulcs, nev=nev, n=n, reszek=reszek, **kul)
        kulcs = 's4.p6.szo.nincs_par.ures.helyek' if hely else 's4.p6.szo.nincs_par.ures'
        return ny.s(kulcs, nev=nev, n=n, **kul)
    reszek = tuple(ny.s(k, n=getattr(sz, m)) for k, m in _RESZ_PAR if getattr(sz, m))
    if reszek:
        return ny.s('s4.p6.szo.helyek' if hely else 's4.p6.szo', nev=nev, n=n, reszek=reszek, **kul)
    return ny.s('s4.p6.szo.ures.helyek' if hely else 's4.p6.szo.ures', nev=nev, n=n, **kul)


def _tars_elem(ny, elem):
    if elem.szo.alak is None or elem.szo.kiejtes is None:
        raise ValueError('4.6: a(z) %s társnak nincs szótári alakja vagy kiejtése: az ág nincs portolva' % elem.szo.strong)
    if elem.tulajdonnevi:   # mint az 5. szakasz `_hivatkozas`-a: Strong és szólap nélkül a kiejtés (F270, HF35–HF37)
        hiv = elem.szo.kiejtes
    elif elem.glossza is None:
        hiv = ny.s('s5.strong.glossza_nelkul', kiejtes=elem.szo.kiejtes, strong=elem.szo.strong)
    else:
        hiv = ny.s('s5.strong', kiejtes=elem.szo.kiejtes, strong=elem.szo.strong, glossza=elem.glossza)
    return ny.s('s4.p6.tars.elem', lemma=elem.szo.alak, hiv=hiv, n=elem.versek)


def szavankent_all(mondatok):
    """Állnak-e a 4.6 szavankénti mondatai: csak több szónál adnak újat, egy szónál a rövid mondatot ismételnék
    (Z13 O71). A szavak számától függ, nem a párosított szavakétól: a pár nélküli szavak mondata (a görög fordítás
    szavankénti bontása) akkor is áll, ha csak egy szónak van párja (code-review, gazda 14)."""
    return len(mondatok) > 1


def hid(iro, ny, keret, hid_modell, szo_iras, szo_nagy, bekezdes):
    """A 4.6 pont egy nyelvrészen."""
    m = hid_modell.osszevetes
    K.olvasoi_bekezdes(iro, rovid_mondat(ny, m, keret))
    if not hid_modell.mondatok:
        sz = m.szamlalo
        szavak = tuple(szo_iras(ny, szo) for szo in hid_modell.szavak)
        if len(szavak) == 1:   # egy szónál egyes szám, kettős zárójel nélkül (D34, O58)
            bekezdes(iro, ny.s('s4.p6.gorog.egy', szo=szavak[0], n=sz.osszes(), e=sz.egyezo, c=sz.szocsalad)
                     if sz.szocsalad else ny.s('s4.p6.gorog.egy.csalad_nelkul', szo=szavak[0], n=sz.osszes(),
                                                e=sz.egyezo))
        else:
            bekezdes(iro, ny.s('s4.p6.gorog', szavak=szavak, n=sz.osszes(), e=sz.egyezo, c=sz.szocsalad)
                     if sz.szocsalad else ny.s('s4.p6.gorog.csalad_nelkul', szavak=szavak, n=sz.osszes(),
                                                e=sz.egyezo))
        return
    if szavankent_all(hid_modell.mondatok):
        for mondat in hid_modell.mondatok:
            bekezdes(iro, _szo_mondat(ny, mondat, szo_nagy))
    bekezdes(iro, ny.s('s4.p6.tars.bevezeto'))
    for t in hid_modell.tarslistak:
        szo = szo_iras(ny, t.szo)
        if t.versek is None:
            bekezdes(iro, ny.s('s4.p6.tars.nincs', szo=szo, strong=t.szo.strong))
        elif t.tarsak:
            tarsak = tuple(_tars_elem(ny, e) for e in t.tarsak)
            if t.parral == t.versek:   # „mindegyikben”, nem „ezek közül N-ben” (DT-F280b, HF129)
                bekezdes(iro, ny.s('s4.p6.tars.mind', szo=szo, n=t.versek, tarsak=tarsak, strong=t.szo.strong))
            else:
                bekezdes(iro, ny.s('s4.p6.tars', szo=szo, n=t.versek, p=t.parral, tarsak=tarsak, strong=t.szo.strong))
        elif t.parral == t.versek:
            bekezdes(iro, ny.s('s4.p6.tars.ures.mind', szo=szo, n=t.versek, strong=t.szo.strong))
        else:
            bekezdes(iro, ny.s('s4.p6.tars.ures', szo=szo, n=t.versek, p=t.parral, strong=t.szo.strong))
    if hid_modell.proveniencia is not None:
        iro.sor(ny.s('s4.p6.forras'), prov('eredeti: *Proveniencia (a tábla soraiból): {}*', hid_modell.proveniencia))
        iro.ures()
