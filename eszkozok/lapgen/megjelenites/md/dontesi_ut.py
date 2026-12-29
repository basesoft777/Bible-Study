"""lapgen.megjelenites.md.dontesi_ut — az „1. Döntési út” szakasz (1.1–1.5).

Minden látható mondat a sablontáblából jön (`d1.*` … `d15.*` kulcsok; a közös címek a melléklet `kz.*` kulcsai);
itt csak a szerkezet áll. A lenyíló blokkok egy sorban állnak, a jelölésük a sablonmondat része. A kizárási ok
címkéje és leírása, a funkció magyarázata és a nyitott kérdések kézi próza; a példavers idézet.
"""
from lapgen.ertekek import KAPCSOLAT_KULCS, MaradtFajta
from lapgen.megjelenites.md import keret as K
from lapgen.szakaszok import KRITERIUM_HORGONY
from lapgen.szoveg import cim_horgony

AZONOSITO = 'dontesi_ut'
ERTELMEZES, MODSZERTAN = 'ertelmezes', 'modszertan'
TEMATIKUS_TIPUS = 'kereses_tematikus'
ALPONT_TARGY, ALPONT_FORRASOK, ALPONT_KIESETT, ALPONT_MARADT, ALPONT_HATAR = 1, 2, 3, 4, 5
FEJLEC_FORRASOK = ('d12.fejlec.kereses', 'd12.fejlec.vers', 'd12.fejlec.mit')
FEJLEC_KIESETT = ('d13.fejlec.lepes', 'd13.fejlec.vers', 'd13.fejlec.miert')


def _alpont(iro, ny, szakasz, alpont, cim_kulcs):
    iro.cimsor(3, ny.s('cim.alpont', szakasz=szakasz, alpont=alpont, cim=ny.s(cim_kulcs)))
    iro.ures()


def _bekezdes(iro, szoveg):
    iro.sor(szoveg)
    iro.ures()


def _szo(ny, szo):
    """A lánc egy szava: a szótári alak a kiejtésével; szótári alak híján a Strong-száma."""
    if szo.alak is None:
        return ny.s('d12.szo.strong', strong=szo.strong)
    if szo.kiejtes is None:
        return ny.s('d12.szo.kiejtes_nelkul', alak=szo.alak)
    return ny.s('d12.szo', alak=szo.alak, kiejtes=szo.kiejtes)


def _targy(iro, ny, szakasz, targy):
    _alpont(iro, ny, szakasz, ALPONT_TARGY, 'cim.dontesi_ut.targy')
    # A kritérium szövege itt nem áll: egyetlen teljes helye a lap eleje (DT-F218n). Ide hivatkozás, a keresett
    # elemek megszámolva és mutató kerül: a szavak, a kizárás okai és a megmaradt helyek alpontjára.
    hatar = dict(cim=ny.s('fej.hatar.cim'), horgony=KRITERIUM_HORGONY, szakasz=szakasz, kiesett=ALPONT_KIESETT,
                 maradt=ALPONT_MARADT)
    if not (targy.heber or targy.gorog):
        _bekezdes(iro, ny.s('d11.targy.szavak_nelkul', **hatar))
        return
    elemek = []
    if targy.heber:
        elemek.append(ny.s('d11.elem.heber', n=targy.heber))
    if targy.gorog:
        elemek.append(ny.s('d11.elem.gorog', n=targy.gorog))
    if targy.szoparok:
        elemek.append(ny.s('d11.elem.szopar', n=targy.szoparok))
    # a keresett, de nem lánc-szavak (B65, `kereses_tematikus`; kulcs: a motívum): csak annak a lapján, amelynek van sora
    kod = targy.motivum.kod if targy.motivum is not None else None
    if kod is not None and ny.nevtabla.van(TEMATIKUS_TIPUS, kod):
        _bekezdes(iro, ny.s('d11.targy.tematikus', elemek=tuple(elemek), tematikus=ny.nev(TEMATIKUS_TIPUS, kod),
                            forrasok=ALPONT_FORRASOK, **hatar))
        return
    _bekezdes(iro, ny.s('d11.targy', elemek=tuple(elemek), forrasok=ALPONT_FORRASOK, **hatar))


def _halo_leiras(ny, modell, kereses):
    """A keresés „Mit nézett” cellája: a névtábla leírása; ha a szótári keresés nem a motívum minden szavára futott, a
    keresett szavakat nevezi meg (DT-F241dnm, #27)."""
    if not kereses.strongok:
        return ny.s('ertek.nev', n=ny.nev('halo_leiras', kereses.kulcs))
    return ny.s('d12.szotar.mit.ket_ige' if modell.szotar_igek else 'd12.szotar.mit.szavak',
                szavak=tuple(_szo(ny, szo) for szo in modell.szotar_szavak))


def _forrasok(iro, ny, szakasz, modell, keret):
    v = modell.vizsgalat
    _alpont(iro, ny, szakasz, ALPONT_FORRASOK, 'cim.dontesi_ut.forrasok')
    if modell.szavak:
        szavak = tuple(ny.s('d12.szo.jelentessel', szo=_szo(ny, szo), jelentes=szo.jelentes)
                       if szo.jelentes is not None else _szo(ny, szo) for szo in modell.szavak)
        _bekezdes(iro, ny.s('d12.szavak', szavak=szavak))
    if modell.kulon_szavak:   # a jelöltet adó külön szókeresések (DT-F241dnm, ismert 2)
        _bekezdes(iro, ny.s('d12.szavak.kulon', szavak=tuple(_szo(ny, szo) for szo in modell.kulon_szavak)))
    if modell.lxx_kulon:      # a Septuaginta külön keresése, amely az alábbi táblában nem szerepel (DT-F241dnz)
        _bekezdes(iro, ny.s('d12.lxx.kulon', n=len(modell.lxx_kulon)))
    iro.tabla_sor(tuple(ny.s(kulcs) for kulcs in FEJLEC_FORRASOK))
    iro.tabla_elvalaszto(len(FEJLEC_FORRASOK))
    for kereses in (v.keresesek or ()):
        iro.tabla_sor((ny.s('ertek.nev', n=ny.nev('halo', kereses.kulcs)), ny.s('d1.szam', n=kereses.versszam),
                       _halo_leiras(ny, modell, kereses)))
    if v.ajanlas:
        iro.tabla_sor((ny.s('d12.ajanlas.nev'), ny.s('d1.szam', n=v.ajanlas),
                       ny.s('d12.ajanlas.mit.vizsgalt' if modell.ajanlas_vizsgaltrol else 'd12.ajanlas.mit')))
    iro.tabla_sor((ny.s('d12.osszesen.nev'), ny.s('d1.szam.kiemelt', n=v.osszes), ny.s('d12.osszesen.mit')))
    iro.ures()
    if v.keresesek is not None:
        _bekezdes(iro, ny.s('d12.forrassorok', motivum=keret.motivum,
                            horgony=cim_horgony(ny.s('kz.forrassorok.cim'))))


def _melleklet_horgony(ny, ok, vizsgalat=None):
    """Az ok címsorának horgonya a mellékletben: ugyanabból a címből, amelyet a melléklet kiír. Az egyenként elbírált ok
    címe a vizsgálat csoportos okaitól is függ (`vizsgalat`); csoportosan kizárt oknál None."""
    return cim_horgony(K.melleklet_ok_cim(ny, ok, vizsgalat))


def _bent_miert(ny, v):
    """A „Bent maradt” sor magyarázata: a helyek száma és az, hány hely fog át több verset (F278, HF15)."""
    if v.tobbverses == 0:
        if v.helyek == 1:     # mintaív 9.6: egy helynél a „mindegyik” elmarad
            return ny.s('d13.bent.miert.egyverses.egy')
        return ny.s('d13.bent.miert.egyverses', helyek=v.helyek)
    if v.tobbverses == 1:
        return ny.s('d13.bent.miert.egy', helyek=v.helyek)
    return ny.s('d13.bent.miert', helyek=v.helyek, n=v.tobbverses)


def _kiesett(iro, ny, szakasz, modell, keret):
    v = modell.vizsgalat
    _alpont(iro, ny, szakasz, ALPONT_KIESETT, 'cim.dontesi_ut.kiesett')
    iro.tabla_sor(tuple(ny.s(kulcs) for kulcs in FEJLEC_KIESETT))
    iro.tabla_elvalaszto(len(FEJLEC_KIESETT))
    iro.tabla_sor((ny.s('d13.osszes.nev'), ny.s('d1.szam.kiemelt', n=v.osszes),
                   ny.s('d13.osszes.miert', szakasz=szakasz, alpont=ALPONT_FORRASOK)))
    iro.tabla_sor((ny.s('d13.csoport.nev'), ny.s('d1.szam.kiemelt', n=v.csoport),
                   ny.s('d13.csoport.miert', okok=len(v.csoport_okok))))
    iro.tabla_sor((ny.s('d13.egyen.nev'), ny.s('d1.szam.kiemelt', n=v.egyen),
                   ny.s('d13.egyen.miert', okok=len(v.egyen_okok))))
    iro.tabla_sor((ny.s('d13.bent.nev'), ny.s('d1.szam.kiemelt', n=v.bent), _bent_miert(ny, v)))
    if v.nyitva or v.dontetlen:
        iro.tabla_sor((ny.s('d13.nyitva.nev'), ny.s('d1.szam.kiemelt', n=v.nyitva + v.dontetlen), ny.s('jel.nincs')))
    iro.ures()
    # Az összeadó mondat (d13.osszeadas) elmaradt: a tábla sorai ugyanazt adják, a döntésre váró sor is (Z13 O20).
    # Okonként egy blokk, a fejlécben a csoportos és az egyenkénti bontással; az ok leírása csak a 3. szakasz
    # táblájában áll, itt a szám, a példák és a melléklet horgonya (Z13 O25, O48; D55 3., 9.).
    blokkok = _ok_blokkok(v)
    for nev, cs, e in blokkok:
        iro.sor(ny.s('d13.ok.blokk', ok=nev, fej=_ok_fej(ny, cs, e),
                     torzs=_csoport_torzs(ny, cs, keret) + _egyen_torzs(ny, v, e, keret)))
    if blokkok:
        iro.ures()


def _ok_blokkok(v):  # ok: #983
    """[(ok, csoportos OkCsoport vagy None, egyenkénti OkCsoport vagy None)], az összes versszám szerint csökkenő
    sorrendben (egyezésnél a csoportos rend)."""
    egyen = {ok.ok: ok for ok in v.egyen_okok}
    ki = [(ok.ok, ok, egyen.pop(ok.ok, None)) for ok in v.csoport_okok]
    ki += [(ok.ok, None, ok) for ok in v.egyen_okok if ok.ok in egyen]
    return sorted(ki, key=lambda x: -sum(o.versszam for o in x[1:] if o is not None))


def _ok_fej(ny, cs, e):
    if cs is not None and e is not None:
        return ny.s('d13.ok.fej', n=cs.versszam + e.versszam, cs=cs.versszam, e=e.versszam)
    if cs is not None:
        return ny.s('d13.ok.fej.csoport', n=cs.versszam)
    return ny.s('d13.ok.fej.egyen', n=e.versszam)


def _csoport_torzs(ny, ok, keret):  # ok: #1136
    if ok is None:
        return ()
    horgony = _melleklet_horgony(ny, ok)
    if ok.versszam == 1:
        melleklet = ny.s('d13.melleklet.egy', motivum=keret.motivum, horgony=horgony)
    else:
        melleklet = ny.s('d13.melleklet.mind', motivum=keret.motivum, horgony=horgony)
    peldak = tuple(ny.s('d13.pelda', hely=p.igehely, szoveg=p.szoveg) for p in ok.peldak)
    return ((ny.s('d13.peldak', peldak=peldak),) if peldak else ()) + (melleklet,)


def _egyen_torzs(ny, v, ok, keret):
    if ok is None:
        return ()
    return (ny.s('d13.egyen.torzs', versek=ok.versek, motivum=keret.motivum,
                 horgony=_melleklet_horgony(ny, ok, v)),)


def _csoport_nev(ny, csoport):
    if csoport.fajta is MaradtFajta.TEMATIKUS:   # a kapcsolatfajta szerint (DT1028)
        return ny.s(ny.kulcs('d14.nev', KAPCSOLAT_KULCS[csoport.kapcsolat]))
    if csoport.fajta is MaradtFajta.NEVES_SZOPAR:
        return ny.s('d14.nev.szopar', reszek=csoport.nevek)
    nev = ny.s('d14.nev.szavak', szavak=tuple(_szo(ny, szo) for szo in csoport.szavak))
    if len(csoport.szavak) == 1 and csoport.szavak[0].jelentes is not None:
        return ny.s('d14.nev.jelentessel', szo=nev, jelentes=csoport.szavak[0].jelentes)
    return nev


def _bontas(ny, csoport):
    """A helyek megoszlása: a Genezis, az Ószövetség többi könyve, az Újszövetség."""
    if len(csoport.helyek) == 1:
        if csoport.genezis:
            return ny.s('d14.egy.gen')
        return ny.s('d14.egy.usz') if csoport.ujszovetseg else ny.s('d14.egy.osz')
    reszek, helyek = [], []
    if csoport.genezis:
        reszek.append(ny.s('d14.resz.gen', n=csoport.genezis))
        helyek.append('d14.hely.gen')
    if csoport.oszovetseg:
        reszek.append(ny.s('d14.resz.osz', n=csoport.oszovetseg))
        helyek.append('d14.hely.osz')
    if csoport.ujszovetseg:
        reszek.append(ny.s('d14.resz.usz', n=csoport.ujszovetseg))
        helyek.append('d14.hely.usz')
    if len(helyek) == 1:   # egyetlen rész: a bontás önmagát mondaná („8 hely: 8 az Újszövetségben”; D34, O26)
        return ny.s('d14.bontas.egy', n=len(csoport.helyek), hely=ny.s(helyek[0]))
    return ny.s('d14.bontas', n=len(csoport.helyek), reszek=tuple(reszek))


def _maradt(iro, ny, szakasz, modell):
    _alpont(iro, ny, szakasz, ALPONT_MARADT, 'cim.dontesi_ut.maradt')
    for csoport in modell.maradt:
        helyek = tuple(ny.s('d14.hely', horgony=h.horgony, hely=h.igehely, magyarazat=h.magyarazat)
                       if h.magyarazat is not None else ny.s('d14.hely.magyarazat_nelkul', horgony=h.horgony,
                                                             hely=h.igehely) for h in csoport.helyek)
        iro.sor(ny.s('d14.blokk', nev=_csoport_nev(ny, csoport), n=len(csoport.helyek), bontas=_bontas(ny, csoport),
                     helyek=helyek))
    iro.ures()


def _hatar(iro, ny, szakasz, modell, keret):
    _alpont(iro, ny, szakasz, ALPONT_HATAR, 'cim.dontesi_ut.hatar')
    if modell.hataresetek:
        _bekezdes(iro, ny.s('d15.hataresetek', helyek=tuple(
            ny.s('d15.hatareset', hely=h.igehely, horgony=h.horgony, megb=ny.nev('megbizhatosag', h.megbizhatosag))
            for h in modell.hataresetek)))
    if modell.kerdesek:
        for res, kerdes in modell.kerdesek:   # csak a cím és a horgony; az első mondat a 10./11. szakaszé (Z13 O31)
            iro.sor(ny.s('d15.kerdes', kerdes=kerdes, horgony=K.szakasz_horgony(keret, res.value)))
        iro.ures()
        _bekezdes(iro, ny.s('d15.kifejtes', e_szam=keret.rend.sorszam(ERTELMEZES),
                            e_cim=ny.s(keret.rend.cim_kulcs(ERTELMEZES)), m_szam=keret.rend.sorszam(MODSZERTAN),
                            m_cim=ny.s(keret.rend.cim_kulcs(MODSZERTAN))))
    if not modell.hataresetek and not modell.kerdesek:
        _bekezdes(iro, ny.s('d15.nincs'))


def megjelenit(iro, modell, keret, forrasok):
    ny, v = keret.ny, modell.vizsgalat
    szakasz = keret.rend.sorszam(AZONOSITO)
    K.szakasz_cim(iro, keret, AZONOSITO)
    K.blokk_nyit(iro, keret, AZONOSITO, forrasok)
    # a szakasz elején egy magyarázó sor áll (a számoló bevezető); a korábbi második, hatókör-sor kimaradt (DT-F218n)
    K.olvasoi_bekezdes(iro, ny.s('d1.bevezeto', osszes=v.osszes, bent=v.bent))
    _targy(iro, ny, szakasz, modell.targy)
    _forrasok(iro, ny, szakasz, modell, keret)
    _kiesett(iro, ny, szakasz, modell, keret)
    _maradt(iro, ny, szakasz, modell)
    _hatar(iro, ny, szakasz, modell, keret)
    K.blokk_zar(iro, keret, AZONOSITO)
