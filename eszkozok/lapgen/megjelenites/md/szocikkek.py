"""lapgen.megjelenites.md.szocikkek — a „Szótári háttér” szakasz: a váz, az áttekintő tábla és a szótári pontok.

Minden látható mondat a sablontáblából jön (`s4.*` kulcsok); itt csak a szerkezet áll. A pontok száma és rendje a
lapmodellből (a szótári pontok táblájából), a pont neve a névtáblából jön. A még el nem készült pont megjelenítője
hiányzik a `_PONTOK` táblából: a lap ilyenkor részleges, a pont kimarad.
"""
from lapgen import konfig
from lapgen.megjelenites.md import keret as K
from lapgen.megjelenites.md.elofordulas import FEJLEC_UBS
from lapgen.megjelenites.md import kartya as kartya_md
from lapgen.megjelenites.md import szotari_karoli, szotari_nave
from lapgen.szamitas.nyelvi_hatter import Hiany, Megjegyzes
from lapgen.szamitas.szo_eredet import Forras as EredetForras, Hallgatas as EredetHallgatas, Viszony as EredetViszony
from lapgen.megjelenites.md.iro import horgony_jel
from lapgen.szamitas.szocikkek import KOZOS, HatterFajta, Nyelv, pont_horgony
from lapgen.szamitas.vizsgalat import KapuHiba

AZONOSITO = 'szocikkek'
LXX, ELOFORDULASOK = 'lxx', 'elofordulasok'
FEJLEC_ATTEKINTES = ('s4.att.fejlec.szo', 's4.att.fejlec.jelentes', 's4.att.fejlec.lxx', 's4.att.fejlec.helyek')
FEJLEC_SECE = ('s4.p7.fejlec.szo', 's4.p7.fejlec.kiejtes', 's4.p7.fejlec.strong', 's4.p7.fejlec.jelentes')
PONT_NEV_TIPUS = 'szotari_pont'


def _bekezdes(iro, szoveg):
    iro.sor(szoveg)
    iro.ures()


def szo_iras(ny, szo):
    """A szó írással és zárójeles kiejtéssel; szótári alak híján a Strong-száma."""
    if szo.alak is None:
        return ny.s('d12.szo.strong', strong=szo.strong)
    if szo.kiejtes is None:
        return ny.s('d12.szo.kiejtes_nelkul', alak=szo.alak)
    return ny.s('d12.szo', alak=szo.alak, kiejtes=szo.kiejtes)


def szoveg_allapottal(ny, szoveg):
    """Egy rövid forrásszöveg a fordítás-állapot jelölésével (fordításra vár; felülvizsgálat alatt)."""
    if szoveg.forditasra_var:
        return ny.s('s4.forditasra_var', szoveg=szoveg.szoveg)
    if szoveg.elavult:
        return ny.s('s4.felulvizsgalat', szoveg=szoveg.szoveg)
    return szoveg.szoveg


def jelentes(ny, j, tablaban=False):
    """A rövid jelentés: magyarul; magyar híján az angol eredeti, „fordításra vár” jelöléssel; ha az sincs, a
    hiány kimondva (táblacellában a hiány jele áll)."""
    if j.magyar is not None:
        return ny.s('s4.felulvizsgalat', szoveg=j.magyar) if j.elavult else j.magyar
    if j.angol is not None:
        return ny.s('s4.forditasra_var', szoveg=j.angol)
    return ny.s('jel.nincs') if tablaban else ny.s('s4.jelentes.nincs')


def _pont_cim(iro, ny, szakasz, keret, nyelv, pont):
    """A pont címsora a lapon álló számmal; előtte a táblabeli sorszámból képzett horgony (Z13 O70, D55 10.)."""
    iro.sor(horgony_jel(pont_horgony(nyelv, pont)))
    iro.ures()
    iro.cimsor(4, ny.s('cim.alpont', szakasz=szakasz, alpont=keret.pontok[(nyelv, pont)],
                       cim=ny.s('ertek.nev', n=ny.nev(PONT_NEV_TIPUS, pont))))
    iro.ures()


_NYELVEK = (Nyelv.HEBER.value, Nyelv.GOROG.value)


def _hiv(keret, pont, nyelvek=_NYELVEK):
    """A hivatkozott pont lapon álló száma és horgonya: az első nyelvrész, amelyen a pont áll (Z13 O70)."""
    for nyelv in nyelvek:
        if (nyelv, pont) in keret.pontok:
            return dict(pont=keret.pontok[(nyelv, pont)], horgony=pont_horgony(nyelv, pont))
    raise KapuHiba('4.: a hivatkozott %d. pont a lapon nem áll' % pont)


def _hiv_nyelv(keret, pont, nyelvek=_NYELVEK):
    """Az a nyelvrész, amelyre `_hiv` a pontot hivatkozza (a hivatkozó mondat megnevezi: G3 (A), DT1120)."""
    for nyelv in nyelvek:
        if (nyelv, pont) in keret.pontok:
            return nyelv
    raise KapuHiba('4.: a hivatkozott %d. pont a lapon nem áll' % pont)


def _nyelvi_szamok(keret, nyelv=None):
    return [sz for (ny_, _), sz in keret.pontok.items() if ny_ != KOZOS and (nyelv is None or ny_ == nyelv)]


# --- az áttekintő tábla ------------------------------------------------------------------------------------------


def _attekintes(iro, ny, szakasz, modell, keret):
    nyelvek = {resz.nyelv for resz in modell.nyelvek}
    if not nyelvek:
        raise KapuHiba('4.: a lapon nincs nyelvi rész')
    iro.cimsor(3, ny.s('cim.szocikkek.attekintes'))
    iro.ures()
    # a mondat megnevezi a nyelvi részt: a pontok számozása nyelvrészenként 1-től indul (G3 (A), DT1120)
    reszek = ny.s('s4.att.resz.mind' if len(nyelvek) == 2 else
                  's4.att.resz.heber' if Nyelv.HEBER in nyelvek else 's4.att.resz.gorog')
    K.olvasoi_bekezdes(iro, ny.s('s4.att.bevezeto', n=len(modell.attekintes), reszek=reszek))
    iro.tabla_sor(tuple(ny.s(kulcs) for kulcs in FEJLEC_ATTEKINTES))
    iro.tabla_elvalaszto(len(FEJLEC_ATTEKINTES))
    hiany = False
    for sor in modell.attekintes:
        if sor.tars is None:
            tars = ny.s('jel.nincs')
        else:
            tars = ny.s('s4.att.tars' if sor.szo.strong.heber else 's4.att.tars.heberul', szo=szo_iras(ny, sor.tars),
                        n=sor.tars_versek)
        hiany = hiany or sor.jelentes.magyar is None
        iro.tabla_sor((szo_iras(ny, sor.szo), sor.jelentes.magyar if sor.jelentes.magyar is not None
                       else ny.s('jel.nincs'), tars, ny.s('s4.szam', n=sor.helyek)))
    iro.ures()
    resz = ny.s(ny.kulcs('s4.att.labjegyzet.resz', _hiv_nyelv(keret, konfig.PONT_LXX_HID)))
    _bekezdes(iro, ny.s('s4.att.labjegyzet.hiany' if hiany else 's4.att.labjegyzet', szakasz=szakasz, resz=resz,
                        **_hiv(keret, konfig.PONT_LXX_HID), hat=keret.rend.sorszam(LXX), hat_nev=ny.s('cim.lxx')))


# --- az egyszerű pontok ------------------------------------------------------------------------------------------


def _alapjelentes(iro, ny, szakasz, resz, keret):
    K.olvasoi_bekezdes(iro, ny.s(ny.kulcs('s4.p1.bevezeto', resz.nyelv.value), licenc=resz.rovid_szotar_licenc))
    for sor in resz.alapjelentes:
        _bekezdes(iro, ny.s('s4.p1.sor', szo=szo_iras(ny, sor.szo), jelentes=jelentes(ny, sor.jelentes),
                            strong=sor.szo.strong))


def _tw_cim(ny, cim):
    if cim.forditasra_var:
        return ny.s('s4.p3.cim.var', cim=cim.szoveg)
    return ny.s('s4.p3.cim.felulvizsgalat' if cim.elavult else 's4.p3.cim', cim=cim.szoveg)


def _teologiai(iro, ny, szakasz, resz, keret):
    K.olvasoi_bekezdes(iro, ny.s(ny.kulcs('s4.p3.bevezeto', resz.nyelv.value), licenc=resz.tw_licenc))
    for sor in resz.teologiai:
        reszek = [_tw_cim(ny, cim) for cim in sor.cimek]
        if not reszek and sor.twot:   # csak a TWOT-szám: egy mondat, a hiány külön kimondása nélkül (F241.Z16, O70)
            reszek = [ny.s('s4.p3.twot.csak', szamok=sor.twot)]
        elif not reszek:
            reszek = [ny.s('s4.p3.nincs')]
        if sor.twot is not None and sor.cimek:
            reszek.append(ny.s('s4.p3.twot', szamok=sor.twot) if sor.twot else ny.s('s4.p3.twot.nincs'))
        # a „kapcsolódó szócikkek:” csak ott áll, ahol van szócikkcím (a „nem szerepel” és a „csak szám” mondat elé nem kerül);
        # egyetlen szócikknél egyes szám (F275): a részek (cím, TWOT-szám) egy mezőben, ugyanazzal az elválasztóval
        if len(sor.cimek) == 1:
            _bekezdes(iro, ny.s('s4.p3.sor.cikkek.egy', szo=szo_iras(ny, sor.szo),
                                resz=ny.s('e2.ubs.tokenek', tokenek=tuple(reszek)), strong=sor.szo.strong))
        else:
            _bekezdes(iro, ny.s('s4.p3.sor.cikkek' if sor.cimek else 's4.p3.sor', szo=szo_iras(ny, sor.szo),
                                reszek=tuple(reszek), strong=sor.szo.strong))


def _domen(iro, ny, szakasz, resz, keret):
    K.olvasoi_bekezdes(iro, ny.s('s4.p4.bevezeto'))
    for sor in resz.domen:
        if sor.domenek:
            _bekezdes(iro, ny.s('s4.p4.sor', szo=szo_iras(ny, sor.szo),
                                domenek=tuple(szoveg_allapottal(ny, d) for d in sor.domenek)))
        else:
            _bekezdes(iro, ny.s('s4.p4.sor.nincs', szo=szo_iras(ny, sor.szo)))
        if sor.elemzetlen:
            iro.sor(ny.s('s4.p4.elemzetlen', n=len(sor.elemzetlen)), *sor.elemzetlen)
            iro.ures()


def _tomor(iro, ny, szakasz, resz, keret):
    K.olvasoi_bekezdes(iro, ny.s('s4.p5.bevezeto'))
    szavak = tuple(ny.s('s4.szonezet', szo=szo_iras(ny, szo), strong=szo.strong) for szo in resz.szavak)
    if resz.nyelv is Nyelv.GOROG:
        _bekezdes(iro, ny.s('s4.p5.gorog', szavak=szavak, szakasz=szakasz, pont=konfig.PONT_DOMEN,
                            forras=ny.nev('forras', 'B32')))
    else:
        _bekezdes(iro, ny.s('s4.p5.heber', szavak=szavak, forras=ny.nev('forras', 'B33')))


def _kiejtes(iro, ny, szakasz, resz, keret):
    K.olvasoi_bekezdes(iro, ny.s('s4.p10.bevezeto'))
    for szo in resz.szavak:
        _bekezdes(iro, ny.s('s4.p10.sor', szo=szo_iras(ny, szo), strong=szo.strong))


def szo_nevelovel(ny, szo):
    """A szó írással és kiejtéssel, határozott névelővel (a névelő a kiejtés szerint): „az אָבַל (ával)”."""
    if szo.alak is None:
        return ny.s('d12.szo.strong', strong=szo.strong)
    if szo.kiejtes is None:
        return ny.s('s4.szo.nevelovel.kiejtes_nelkul', alak=szo.alak)
    return ny.s('s4.szo.nevelovel', alak=szo.alak, kiejtes=szo.kiejtes)


def _szo_nagy_nevelovel(ny, szo):
    """Mondatkezdő alak: a névelő nagybetűvel („Az אָרַר (árar)”)."""
    if szo.alak is None:
        return ny.s('d12.szo.strong', strong=szo.strong)
    if szo.kiejtes is None:
        return ny.s('s4.szo.nevelovel.nagy.kiejtes_nelkul', alak=szo.alak)
    return ny.s('s4.szo.nevelovel.nagy', alak=szo.alak, kiejtes=szo.kiejtes)


def _alany(ny, szavak):
    """Mondatkezdő felsorolás: az első szó nagybetűs névelővel, a többi kisbetűssel."""
    return tuple(_szo_nagy_nevelovel(ny, szo) if i == 0 else szo_nevelovel(ny, szo) for i, szo in enumerate(szavak))


def _jelenteses(ny, j, szo):
    return ny.s('s4.szo.jelentessel', szo=szo, jelentes=j.jelentes) if j.jelentes is not None else szo


def _helyek(ny, helyek, tovabbi=False):
    elemek = [ny.s('s4.hely', hely=hely) for hely in helyek]
    if tovabbi:
        elemek.append(ny.s('s4.tovabbiak'))
    return tuple(elemek)


def _sece_bevezeto(ny, resz):
    nyelv, sece = resz.nyelv.value, resz.sece
    mondatok = [ny.s(ny.kulcs('s4.p7.bevezeto', nyelv))]
    if resz.nyelv is Nyelv.HEBER:
        for cs in sece.csaladok:
            mondatok.append(ny.s(
                's4.p7.csalad', szo=_szo_nagy_nevelovel(ny, cs.szo),
                megfelelo=_jelenteses(ny, cs.megfelelo, szo_iras(ny, cs.megfelelo.szo)),
                tagok=tuple(_jelenteses(ny, t, szo_nevelovel(ny, t.szo)) for t in cs.tagok),
                helyek=_helyek(ny, cs.helyek)))
    for p in sece.pontosak:
        if resz.nyelv is Nyelv.HEBER:
            mondatok.append(ny.s('s4.p7.pontos.heber' if len(p.megfelelok) > 1 else 's4.p7.pontos.heber.egy',
                                 szavak=_alany(ny, p.szavak), megfelelok=tuple(szo_iras(ny, m) for m in p.megfelelok),
                                 helyek=_helyek(ny, p.helyek)))
        else:
            mondatok.append(ny.s('s4.p7.pontos.gorog' if len(p.szavak) > 1 else 's4.p7.pontos.gorog.egy',
                                 szavak=_alany(ny, p.szavak),
                                 megfelelok=tuple(szo_nevelovel(ny, m) for m in p.megfelelok),
                                 helyek=_helyek(ny, p.helyek, p.tovabbi)))
    if resz.nyelv is Nyelv.GOROG:   # F270, HF39: a görög szó a héber szó megfelelőjének szócsaládjából (a pontos után)
        for cs in sece.csaladok:
            mondatok.append(ny.s(
                's4.p7.csalad.gorog', tagok=_alany(ny, tuple(t.szo for t in cs.tagok)),
                megfelelo=szo_nevelovel(ny, cs.megfelelo.szo), szo=szo_nevelovel(ny, cs.szo),
                helyek=_helyek(ny, cs.helyek)))
    listatlan = {t.szo.strong for t in sece.tablak if t.sorok is None}
    for szo, gorogok in sece.forditott:
        # saját görög megfelelő-lista nélküli héber szónál nem állítható, hogy a saját listáján nem áll (DT-F241dno, 6.)
        kulcs = 's4.p7.forditott.nincs_lista' if szo.strong in listatlan else 's4.p7.forditott'
        mondatok.append(ny.s(kulcs, szavak=_alany(ny, (szo,)),
                             gorogok=tuple(szo_nevelovel(ny, g) for g in gorogok)))
    if sece.maradek.value != 'nincs':
        mondatok.append(ny.s(ny.kulcs('s4.p7.zaro', sece.maradek.value)))
    return ny.s('s4.mondatok', mondatok=tuple(mondatok))


def _sece_sor(ny, sor):
    if not sor.strongok:
        return (sor.szo, ny.s('jel.nincs'), ny.s('jel.nincs'), ny.s('jel.nincs'))
    szo = ny.s('s4.p7.szo.motivum', szo=sor.szo) if sor.motivum_szava else sor.szo
    kiejtes = sor.kiejtes if sor.kiejtes is not None else ny.s('jel.nincs')
    if len(sor.strongok) == 1:
        return (szo, kiejtes, ny.s('d12.szo.strong', strong=sor.strongok[0]),
                jelentes(ny, sor.jelentesek[0], tablaban=True))
    return (szo, kiejtes, ny.s('s4.p7.strongok', strongok=sor.strongok),
            ny.s('s4.p7.jelentesek', elemek=tuple(
                ny.s('e2.jelentes.tokenenkent', strong=st, tartalom=jelentes(ny, j, tablaban=True))
                for st, j in zip(sor.strongok, sor.jelentesek))))


def _masik_nyelv(iro, ny, szakasz, resz, keret):
    nyelv = resz.nyelv.value
    K.olvasoi_bekezdes(iro, _sece_bevezeto(ny, resz))
    for tabla in resz.sece.tablak:
        if tabla.sorok is None:
            if tabla.szo.alak is None:   # a mintaív (F280, 3.2) csak a szótári alakos sort hagyta jóvá (1. ellenőrzés 2.)
                raise KapuHiba('4.7: a szótári alak nélküli SECE-sor (%s) mondata a mintaívben nincs; a szerkesztő elé '
                               'megy, a generátor nem találgat' % tabla.szo.strong.kod)
            _bekezdes(iro, ny.s(ny.kulcs('s4.p7.nincs_lista', nyelv), szo=szo_iras(ny, tabla.szo),
                                strong=tabla.szo.strong))
            continue
        if tabla.forras_elemszam is not None and resz.nyelv is not Nyelv.HEBER:
            raise KapuHiba('4.7: %s: görög szó listájából maradt ki elem, ennek a címnek nincs jóváhagyott mondata'
                           % tabla.szo.strong.kod)
        # a forrás listájából kivett elemmel a cím a forrás elemszámát is mondja (DT-F241dno, 3.)
        kulcs, adat = ['s4.p7.tabla_cim', nyelv], dict(strong=tabla.szo.strong, n=len(tabla.sorok))
        if tabla.szo.alak is None:
            kulcs.append('csak_strong')
        else:
            adat['szo'] = szo_iras(ny, tabla.szo)
        if tabla.forras_elemszam is not None:
            kulcs.append('kivett')
            adat['m'] = tabla.forras_elemszam
        cim = ny.s(ny.kulcs(*kulcs), **adat)
        _bekezdes(iro, cim)
        iro.tabla_sor(tuple(ny.s(kulcs) for kulcs in FEJLEC_SECE))
        iro.tabla_elvalaszto(len(FEJLEC_SECE))
        for sor in tabla.sorok:
            iro.tabla_sor(_sece_sor(ny, sor))
        iro.ures()
    if resz.sece_labjegyzet:
        _bekezdes(iro, ny.s('s4.p7.labjegyzet', heber=ny.nev('forras', 'B15'), gorog=ny.nev('forras', 'B14')))


def _versenkenti_bevezeto(ny, nyelv, v):
    """A versenkénti pont olvasói mondata: csak a következtetés, a helyszintű számhoz igazodva; a szószintű lelet és
    a „Következtetés:” újramondás elmarad (Z13, O75, O32; F241 D55). A helyszintű szám egyedül a szósorokban áll.
    None: nincs mit következtetni (nincs hely, vagy kis az elemszám)."""
    if not any(s.helyek for s in v.szavak):
        return ny.s('s4.p9.bevezeto.ures')
    if v.fok is None:
        return None
    return ny.s(ny.kulcs('s4.p9.kov', v.fok.value))


def _versenkent(iro, ny, szakasz, resz, keret):
    nyelv, v = resz.nyelv.value, resz.versenkent
    bevezeto = _versenkenti_bevezeto(ny, nyelv, v)
    if bevezeto is not None:
        K.olvasoi_bekezdes(iro, bevezeto)
    mutato = ny.s('s4.p9.mutato', szam=keret.rend.sorszam(ELOFORDULASOK), oszlop=ny.s(FEJLEC_UBS),
                  cim=ny.s(keret.rend.cim_kulcs(ELOFORDULASOK)), horgony=K.szakasz_horgony(keret, ELOFORDULASOK),
                  forras=ny.nev('forras', 'B32' if resz.nyelv is Nyelv.GOROG else 'B33'))
    if v.mashol:        # a 2. táblázat soronként egy kulcsszó jelentését adja (F241-KI23.26)
        mutato = ny.s('s4.p9.mutato.tobbi', mutato=mutato, n=v.mashol)
    _bekezdes(iro, mutato)
    for s in v.szavak:
        if not s.helyek:
            _bekezdes(iro, ny.s(ny.kulcs('s4.p9.sor.nincs', nyelv), szo=szo_iras(ny, s.szo), strong=s.szo.strong))
            continue
        reszek = [ny.s(kulcs, n=n) for kulcs, n in (('s4.p9.egy', s.egy), ('s4.p9.tobb', s.tobb),
                                                    ('s4.p9.nincs', s.helyek - s.egy - s.tobb)) if n]
        _bekezdes(iro, ny.s(ny.kulcs('s4.p9.sor', nyelv), szo=szo_iras(ny, s.szo), strong=s.szo.strong, n=s.helyek,
                            reszek=tuple(reszek)))


_MEGJEGYZES = {
    (): 'jel.nincs',
    (Megjegyzes.IRAS_NELKUL,): 's4.p8.rokon.megj.iras',
    (Megjegyzes.ROMLOTT,): 's4.p8.rokon.megj.romlott',
    (Megjegyzes.BIZONYTALAN,): 's4.p8.rokon.megj.biz',
    (Megjegyzes.IRAS_NELKUL, Megjegyzes.BIZONYTALAN): 's4.p8.rokon.megj.iras_biz',
    (Megjegyzes.BIZONYTALAN, Megjegyzes.ROMLOTT): 's4.p8.rokon.megj.biz_romlott',
    # az 5. ellenőrzés E6 tétele: a régi `_hatter_sorok` a nyelv sorainak megjegyzéseit betűrendben fűzte össze, így
    # egy nyelv írás nélküli és romlott sora együtt is állhat (a két mintalapon nem fut)
    (Megjegyzes.IRAS_NELKUL, Megjegyzes.ROMLOTT): 's4.p8.rokon.megj.iras_romlott',
    (Megjegyzes.IRAS_NELKUL, Megjegyzes.BIZONYTALAN, Megjegyzes.ROMLOTT): 's4.p8.rokon.megj.iras_biz_romlott',
}
_HIANY = {
    Hiany.NINCS_KINYERES: 's4.p8.rokon.nincs_kinyeres',
    Hiany.NEM_AZONOSITOTT: 's4.p8.rokon.nem_azonositott',
    Hiany.NEM_TALALHATO: 's4.p8.rokon.nem_talalhato',
    Hiany.NINCS_ADAT: 's4.p8.rokon.nincs_adat',
}


def _rokon_cellak(ny, cim, sor):
    """Egy rokon nyelv sorának négy cellája."""
    alakok = tuple(ny.s('s4.p8.rokon.alak', alak=a.alak, kiejtes=a.kiejtes) if a.kiejtes is not None else a.alak
                   for a in sor.alakok)
    if sor.megjegyzesek not in _MEGJEGYZES:
        raise KapuHiba('4.8: a rokon nyelvi sor megjegyzés-együttesére nincs sablonmondat')
    return (cim, ny.s('s4.p8.rokon.nyelv', nyelv=sor.nyelv, alakok=alakok) if alakok else sor.nyelv,
            ny.s('s4.p8.rokon.jelentesek', jelentesek=sor.jelentesek) if sor.jelentesek else ny.s('jel.nincs'),
            ny.s(_MEGJEGYZES[sor.megjegyzesek]))


def _rokon_tabla(iro, ny, rokon):
    """A lánc héber szavainak rokon nyelvi táblája (a régi „Háttér: rokon nyelvek (BDB)” blokk)."""
    iro.cimsor(5, ny.s('cim.s4.p8.rokon'))
    iro.ures()
    K.olvasoi_bekezdes(iro, ny.s('s4.p8.rokon.bevezeto'))
    fejlec = ('s4.p8.rokon.fejlec.szo', 's4.p8.rokon.fejlec.nyelv', 's4.p8.rokon.fejlec.jelentes',
              's4.p8.rokon.fejlec.megj')
    iro.tabla_sor(tuple(ny.s(k) for k in fejlec))
    iro.tabla_elvalaszto(len(fejlec))
    nincs = ny.s('jel.nincs')
    for r in rokon:
        cim = ny.s('s4.p8.rokon.cim', szo=szo_iras(ny, r.szo), jelentes=r.jelentes) if r.jelentes is not None \
            else szo_iras(ny, r.szo)
        if r.hiany is Hiany.NINCS_SOR:
            elo = ny.s('s4.p8.rokon.nincs_sor.to', to=szo_iras(ny, r.to)) if r.to is not None \
                else ny.s('s4.p8.rokon.nincs_sor')
            iro.tabla_sor((cim, elo, nincs, nincs))
        elif r.hiany is not None and r.to_sorok:
            elo = ny.s('s4.p8.rokon.fonev_nincs' if r.hiany is Hiany.NINCS_ADAT else _HIANY[r.hiany])
            to = szo_iras(ny, r.to)
            # mondatkezdő névelővel („Az עָצַב (ácav) ige…”); az `elo` maga végzi a mondatot (HF107, HF108)
            iro.tabla_sor((cim, ny.s('s4.p8.rokon.to_szerint', elo=elo, to=_szo_nagy_nevelovel(ny, r.to)),
                           nincs, nincs))
            for sor in r.to_sorok:
                iro.tabla_sor(_rokon_cellak(ny, ny.s('s4.p8.rokon.to.cim', to=to), sor))
        elif r.hiany is not None:
            iro.tabla_sor((cim, ny.s(_HIANY[r.hiany]), nincs, nincs))
        else:
            for sor in r.sorok:
                iro.tabla_sor(_rokon_cellak(ny, cim, sor))
    iro.ures()


def _heber_hatter(iro, ny, szakasz, h, keret):
    """A 4.8 pont héber része: szavanként a BDB-fej rövid alakja, a mutató a teljes fejre, és a rokon nyelvi tábla."""
    K.olvasoi_bekezdes(iro, ny.s('s4.p8.heber.bevezeto'))
    for s in h.szavak:
        szo = szo_iras(ny, s.szo)
        if not s.van_fej:
            _bekezdes(iro, ny.s('s4.p8.heber.nincs_fej', szo=szo, szakasz=szakasz,
                                **_hiv(keret, konfig.PONT_MELYSEGI, (Nyelv.HEBER.value,))))
            continue
        reszek = []
        if s.alap is not None:
            reszek.append(ny.s('s4.p8.heber.alap', alap=s.alap))
        elif s.rovid is not None:
            reszek.append(ny.s('s4.p8.heber.alap.rovid', jelentes=s.rovid))
        if s.gyok is not None:
            reszek.append(ny.s('s4.p8.heber.gyok', gyok=s.gyok))
        _bekezdes(iro, ny.s('s4.p8.heber.sor', szo=szo, reszek=tuple(reszek)) if reszek
                  else ny.s('s4.p8.heber.sor.ures', szo=szo))
    _bekezdes(iro, ny.s('s4.p8.heber.teljes_fej', szakasz=szakasz,
                        **_hiv(keret, konfig.PONT_MELYSEGI, (Nyelv.HEBER.value,))))
    if h.rokon is not None:
        _rokon_tabla(iro, ny, h.rokon)


# a szó-eredet sorainak sablonkulcsai (állítás / hallgatás, forrásonként; F263)
_EREDET_ALLITAS = {EredetForras.STRONG: 's4.p8.eredet.strong', EredetForras.BDB_GYOK: 's4.p8.eredet.bdb_gyok',
                   EredetForras.OSHL_GYOK: 's4.p8.eredet.oshl_gyok',
                   EredetForras.THAYER: 's4.p8.eredet.thayer', EredetForras.LSJ: 's4.p8.eredet.lsj'}
_EREDET_NINCS = {EredetForras.STRONG: 's4.p8.eredet.strong.nincs', EredetForras.BDB_GYOK: 's4.p8.eredet.bdb_gyok.nincs',
                 EredetForras.THAYER: 's4.p8.eredet.thayer.nincs', EredetForras.LSJ: 's4.p8.eredet.lsj.nincs'}
_EREDET_SZURT = {EredetForras.STRONG: 's4.p8.eredet.strong.szurt', EredetForras.THAYER: 's4.p8.eredet.thayer.szurt',
                 EredetForras.LSJ: 's4.p8.eredet.lsj.szurt'}
_EREDET_NINCS_SZOCIKK = {EredetForras.THAYER: 's4.p8.eredet.thayer.nincs_szocikk',
                         EredetForras.LSJ: 's4.p8.eredet.lsj.nincs_szocikk'}
_EREDET_VISZONY = {EredetViszony.EGYEZIK: 's4.p8.eredet.egyezik', EredetViszony.ELTER: 's4.p8.eredet.elter'}


def _eredet(iro, ny, eredet):
    """A 4.8 pont szó-eredet blokkja: szavanként forrásonként az állítás vagy a kimondott hallgatás (F263, DT1040)."""
    if not eredet:
        return
    K.olvasoi_bekezdes(iro, ny.s('s4.p8.eredet.bevezeto'))
    for sor in eredet:
        reszek = []
        for a in sor.allitasok:
            if a.tartalom is not None:
                reszek.append(ny.s(_EREDET_ALLITAS[a.forras], tartalom=a.tartalom))
            elif a.hallgatas is EredetHallgatas.SZURT:
                reszek.append(ny.s(_EREDET_SZURT[a.forras]))
            elif a.hallgatas is EredetHallgatas.NINCS_SZOCIKK:
                reszek.append(ny.s(_EREDET_NINCS_SZOCIKK[a.forras]))
            else:
                reszek.append(ny.s(_EREDET_NINCS[a.forras]))
        if sor.viszony is not None:
            reszek.append(ny.s(_EREDET_VISZONY[sor.viszony]))
        _bekezdes(iro, ny.s('s4.p8.eredet.sor', szo=szo_iras(ny, sor.szo), reszek=tuple(reszek)))


def _nyelvi_hatter(iro, ny, szakasz, resz, keret):
    """A 4.8 pont. Görögül: rokon szavak szócikkel; vagy a szülőszócikk jelzése (a forrás-javítás szerint; a régi
    „az LSJ-szótár anyagát nem dolgozza fel” mondat és az új eredetsorok összhangja nyitott tartalmi kérdés, F263 jelentés).
    Héberül: a BDB-fej rövid alakja és a rokon nyelvi tábla. Mindkét nyelven a szó eredete forrásonként (F263)."""
    if resz.heber_hatter is not None:
        _heber_hatter(iro, ny, szakasz, resz.heber_hatter, keret)
        _eredet(iro, ny, resz.eredet)
        return
    _gorog_hatter(iro, ny, resz)
    _eredet(iro, ny, resz.eredet)


def _gorog_hatter(iro, ny, resz):
    h = resz.gorog_hatter
    K.olvasoi_bekezdes(iro, ny.s('s4.p8.gorog.bevezeto'))
    if h.fajta is HatterFajta.NINCS:
        _bekezdes(iro, ny.s('s4.p8.gorog.nincs'))
    elif h.fajta is HatterFajta.ROKON:
        kulcs = 's4.p8.gorog.rokon.egy' if len(h.rokon) == 1 else 's4.p8.gorog.rokon'
        rokon = tuple(szo_iras(ny, szo) for szo in h.rokon)
        if h.sajat:   # a saját szónak is önálló LSJ-szócikke van (DT-F241dnm, ismert 143)
            _bekezdes(iro, ny.s(ny.kulcs(kulcs, 'sajat'), rokon=rokon,
                                sajat=tuple(szo_nevelovel(ny, szo) for szo in h.sajat)))
        else:
            _bekezdes(iro, ny.s(kulcs, rokon=rokon))
    else:
        szulok = tuple(ny.s('s4.p8.gorog.szulo', szo=szo_iras(ny, sz.szo), jelzes=sz.jelzes) for sz in h.szulok)
        _bekezdes(iro, ny.s('s4.p8.gorog.szulok', szulok=szulok))


def _melysegi(iro, ny, szakasz, resz, keret):
    kartya_md.melysegi(iro, ny, resz, szo_iras, szoveg_allapottal)


def _lxx_hid(iro, ny, szakasz, resz, keret):
    from lapgen.megjelenites.md import lxx as md_lxx   # a 4.6 az 5. szakasz megjelenítőjével közös (S4)
    md_lxx.hid(iro, ny, keret, resz.lxx, szo_iras, _szo_nagy_nevelovel, _bekezdes)


_PONTOK = {
    konfig.PONT_ALAPJELENTES: _alapjelentes,
    konfig.PONT_LXX_HID: _lxx_hid,
    konfig.PONT_MELYSEGI: _melysegi,
    konfig.PONT_NYELVI_HATTER: _nyelvi_hatter,
    konfig.PONT_TEOLOGIAI: _teologiai,
    konfig.PONT_DOMEN: _domen,
    konfig.PONT_TOMOR: _tomor,
    konfig.PONT_MASIK_NYELV: _masik_nyelv,
    konfig.PONT_VERSENKENT: _versenkent,
    konfig.PONT_KIEJTES: _kiejtes,
}


def _nyelvresz(iro, ny, szakasz, resz, keret):
    nyelv = resz.nyelv.value
    if not resz.szavak:
        iro.cimsor(3, ny.s(ny.kulcs('cim.szocikkek.nyelv', nyelv, 'ures')))
        iro.ures()
        K.olvasoi_bekezdes(iro, ny.s(ny.kulcs('s4.nyelv', nyelv, 'ures')))
        _bekezdes(iro, ny.s(ny.kulcs('s4.nyelv', nyelv, 'ures', 'megjegyzes')))
        return
    if len(resz.szavak) == 1:
        iro.cimsor(3, ny.s(ny.kulcs('cim.szocikkek.nyelv', nyelv, 'egy'), szo=szo_iras(ny, resz.szavak[0])))
    else:
        iro.cimsor(3, ny.s(ny.kulcs('cim.szocikkek.nyelv', nyelv),
                           szavak=tuple(szo_iras(ny, szo) for szo in resz.szavak)))
    iro.ures()
    pontok = dict(szakasz=szakasz, elso=min(_nyelvi_szamok(keret, nyelv)), utolso=max(_nyelvi_szamok(keret, nyelv)))
    if len(resz.szavak) == 1:   # „A motívumot hordozó görög szó” (DT-F280b, HF94, HF104)
        K.olvasoi_bekezdes(iro, ny.s(ny.kulcs('s4.nyelv', nyelv, 'egy'), szo=szo_iras(ny, resz.szavak[0]), **pontok))
    else:
        kulcs = ny.kulcs('s4.nyelv', nyelv, 'resz') if resz.tematikus_szo else ny.kulcs('s4.nyelv', nyelv)
        mondat = ny.s(kulcs, szavak=tuple(szo_iras(ny, szo) for szo in resz.szavak), **pontok)
        if resz.hianyzo:
            mondat = ny.s('s4.nyelv.hianyzo', mondat=mondat, szavak=tuple(szo_iras(ny, szo) for szo in resz.hianyzo))
        K.olvasoi_bekezdes(iro, mondat)
    for pont in resz.pontok:
        if pont not in _PONTOK:
            continue   # a pont megjelenítője még nem készült el (részleges lap); a láthatóságot a modell adja (O70)
        _pont_cim(iro, ny, szakasz, keret, nyelv, pont)
        _PONTOK[pont](iro, ny, szakasz, resz, keret)


def _kozos(iro, ny, szakasz, modell, keret):
    iro.cimsor(3, ny.s('cim.szocikkek.kozos'))
    iro.ures()
    K.olvasoi_bekezdes(iro, ny.s('s4.kozos.bevezeto'))
    # a visszhang pontja (csak cím volt) elmaradt: a Hatástörténet a tartalomjegyzékből érhető el (Z13 O70)
    # a tematikus index pontja csak akkor áll, ha a motívumnak van döntése a témákról (a lapmodell mondja meg)
    if modell.tematikus is not None:
        _pont_cim(iro, ny, szakasz, keret, KOZOS, konfig.PONT_TEMATIKUS)
        szotari_nave.tematikus(iro, ny, modell.tematikus, keret)
    # a Károli-megfelelők két pontja csak azon a motívumon áll, amelyen jóváhagyták (a lapmodell mondja meg)
    if modell.karoli.megfelelok is not None:
        _pont_cim(iro, ny, szakasz, keret, KOZOS, konfig.PONT_KAROLI)
        szotari_karoli.megfelelok(iro, ny, modell.karoli.megfelelok, keret, szo_iras, szo_nevelovel)
    if modell.karoli.parhuzam is not None:
        _pont_cim(iro, ny, szakasz, keret, KOZOS, konfig.PONT_PARHUZAM)
        szotari_karoli.parhuzam(iro, ny, szakasz, modell.karoli.parhuzam, keret, szo_iras, szo_nevelovel)


def _bevezeto(ny, modell, szakasz, keret):
    """A 4. szakasz bevezető mondata: a szavak, és a szótári jelentések nyelvi részenként megnevezett pontja."""
    darabok, listak, hivatkozasok, foszotarak = [], [], [], []
    szotarak = []   # (nyelv, szótár): a mélységi pontot hordozó nyelvrészek, a héber az első
    for nyelv, szotar in ((Nyelv.HEBER, konfig.FO_SZOTAR_HEBER), (Nyelv.GOROG, konfig.FO_SZOTAR_GOROG)):
        szavak = tuple(szo for szo in modell.szavak if szo.strong.heber == (nyelv is Nyelv.HEBER))
        if szavak:
            darabok.append(ny.s(ny.kulcs('s4.bevezeto.darab', nyelv.value), n=len(szavak)))
            listak.append(ny.s(ny.kulcs('s4.bevezeto.lista', nyelv.value),
                               szavak=tuple(szo_iras(ny, szo) for szo in szavak)))
            if (nyelv.value, konfig.PONT_MELYSEGI) in keret.pontok:
                szotarak.append((nyelv, szotar))
    if not szotarak:
        raise KapuHiba('4.: a hivatkozott %d. pont a lapon nem áll' % konfig.PONT_MELYSEGI)
    # a hivatkozás megnevezi a nyelvi részt és annak saját pontját, horgonyát (G3 (A), DT1120)
    for nyelv, szotar in szotarak:
        hivatkozasok.append(ny.s(ny.kulcs('s4.bevezeto.hiv', nyelv.value), szakasz=szakasz,
                                 **_hiv(keret, konfig.PONT_MELYSEGI, (nyelv.value,))))
        # két nyelvnél „héberül a BDB, görögül a Thayer”, egynél csak „a BDB” (DT1120)
        foszotarak.append(ny.s(ny.kulcs('s4.bevezeto.fo', nyelv.value) if len(szotarak) == 2
                               else ny.kulcs('s4.bevezeto.fo.egy', nyelv.value), szotar=ny.nev('szotar', szotar)))
    return ny.s('s4.bevezeto', darabok=tuple(darabok), listak=tuple(listak), hivatkozasok=tuple(hivatkozasok),
                foszotarak=tuple(foszotarak))


def megjelenit(iro, modell, keret, forrasok):
    ny = keret.ny
    szakasz = keret.rend.sorszam(AZONOSITO)
    K.szakasz_cim(iro, keret, AZONOSITO)
    K.blokk_nyit(iro, keret, AZONOSITO, forrasok)
    K.olvasoi_bekezdes(iro, _bevezeto(ny, modell, szakasz, keret))
    _bekezdes(iro, ny.s('s4.hatokor', n=len(modell.szavak)))
    _attekintes(iro, ny, szakasz, modell, keret)
    for resz in modell.nyelvek:
        _nyelvresz(iro, ny, szakasz, resz, keret)
    _kozos(iro, ny, szakasz, modell, keret)
    K.blokk_zar(iro, keret, AZONOSITO)
