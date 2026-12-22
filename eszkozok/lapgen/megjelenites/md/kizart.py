"""lapgen.megjelenites.md.kizart — a „3. Kizárt és vizsgált helyek” szakasz (S9a).

Minden látható mondat a sablontáblából jön (`k3.*`; a „Miért került a vizsgálatba” cella kereszthivatkozásos alakja
és az indoklás darabjai a Minősítéséi: `s6.*`); az ok címkéje és megjegyzése, valamint az indoklás kézi adat. A
lap eleji meghatározást a szakasz nem ismétli, hivatkozik rá (DT872); a kereszthivatkozásból vizsgált sorok táblája
a 6. szakasz Minősítésében áll, itt egy mondat hivatkozik rá (F241.5b, D15 (2)). A jegyzet a tábla alá kerül, az azonos
mondatú jegyzet egyszer áll; a forrás-mező, a proveniencia-farok és a döntés nyoma a jegyzet megjegyzésében marad.
"""
from lapgen import konfig
from lapgen.ertekek import Dontes, JelolesFajta, VizsgaltJegyzetFajta
from lapgen.megjelenites.md import keret as K
from lapgen.megjelenites.md import kereszthiv as md_kh
from lapgen.megjelenites.md import dontesi_ut
from lapgen.megjelenites.md.iro import lj_fej, lj_hivatkozas
from lapgen.megjelenites.md.szocikkek import szo_nevelovel
from lapgen.szakaszok import KRITERIUM_HORGONY
from lapgen.szamitas.kizart import csoportos_sor
from lapgen.szoveg import MondatHiany, SablonHiba, cim_horgony, mondatkezdo, prov

AZONOSITO = 'kizart'
_OKOK_FEJLEC = ('k3.okok.fejlec.ok', 'k3.okok.fejlec.vers', 'k3.okok.fejlec.leiras', 'k3.okok.fejlec.pelda')
_TABLA_FEJLEC = ('s6.min.fejlec.igehely', 's6.min.fejlec.miert', 's6.min.fejlec.indok')
_SZAVAS = {JelolesFajta.SZO: 'k3.miert.szo', JelolesFajta.SZOCSALAD: 'k3.miert.szocsalad',
           JelolesFajta.SZOPAR: 'k3.miert.szopar', JelolesFajta.SZO_TSK: 'k3.miert.szo_tsk'}
_EGYSZERU = {JelolesFajta.LANC: 'k3.miert.lanc', JelolesFajta.FRAZIS: 'k3.miert.frazis',
             JelolesFajta.AUDIT: 'k3.miert.audit', JelolesFajta.TEMATIKUS: 'k3.miert.tematikus',
             JelolesFajta.NAPLO: 'k3.miert.naplo', JelolesFajta.MOTIVUMKOZI: 'k3.miert.motivumkozi',
             JelolesFajta.SZOTAR: 'k3.miert.szotar', JelolesFajta.TANULMANY: 'k3.miert.tanulmany',
             JelolesFajta.GEPI: 'k3.miert.gepi'}


def _szo(ny, sz):
    if sz.alak is None:
        return ny.s('k3.szo.szotar_nelkul', strong=sz.strong)
    if sz.kiejtes is None:
        return ny.s('k3.szo.kiejtes_nelkul', alak=sz.alak)
    return ny.s('k3.szo', alak=sz.alak, kiejtes=sz.kiejtes)


def miert_csoportos(j):
    """Igaz, ha a „Miért került a vizsgálatba” cella maga mondja, hány versből áll itt csak az első (a teljességi
    keresés csoportos sora). A szabály a számításé (`szamitas.kizart.csoportos_sor`): a sor helye is ettől függ."""
    return csoportos_sor(j)


def miert(ny, j):
    """A „Miért került a vizsgálatba” cella."""
    if j.fajta is JelolesFajta.AJANLAS:
        return md_kh.miert(ny, j.ajanlas)
    if j.fajta in _SZAVAS:
        return ny.s(_SZAVAS[j.fajta], szavak=tuple(_szo(ny, sz) for sz in j.szavak))
    if j.fajta is JelolesFajta.TELJESSEG:
        halok = tuple(ny.nev('halo_kereses', h) for h in j.halok)
        if miert_csoportos(j):   # egy versnél nincs „közülük az első” (O53)
            if halok:
                return ny.s('k3.miert.teljesseg.halo.csoport', halok=halok, n=j.csoport_versszam)
            return ny.s('k3.miert.teljesseg.csoport', n=j.csoport_versszam)
        if halok:
            return ny.s('k3.miert.teljesseg.halo', halok=halok)
        return ny.s('k3.miert.teljesseg')
    if j.fajta in _EGYSZERU:
        return ny.s(_EGYSZERU[j.fajta])
    # DT1028, a szerkesztő jóváhagyásával („mehetnek”)
    if j.fajta is JelolesFajta.KORNYEZET:
        return ny.s('k3.miert.kornyezet', ablak=j.ablak, korpuszok=tuple(ny.nev('korpusz', k) for k in j.korpuszok))
    if j.fajta is JelolesFajta.SZAKASZ:
        return ny.s('k3.miert.szakasz', szakasz=j.szakasz)
    if j.fajta is JelolesFajta.ROKON and len(j.szocsoportok) == 2:   # a mondat két szócsoportot nevez meg
        csoport1, csoport2 = (ny.s('k3.miert.rokon.csoport', szavak=tuple(_szo(ny, sz) for sz in g))
                              for g in j.szocsoportok)
        return ny.s('k3.miert.rokon', csoport1=csoport1, csoport2=csoport2, ablak=j.ablak)
    if j.fajta is JelolesFajta.VISSZAKERESES:   # a jóváhagyottból jött hiba javított mondata (az integrátor, F241r)
        return ny.s('k3.miert.visszakereses', korpuszok=tuple(ny.nev('korpusz', k) for k in j.korpuszok))
    raise MondatHiany('k3.miert: a(z) `%s` jelölésnek nincs jóváhagyott sablonmondata (DT1028: az új mondatot a '
                      'szerkesztő hagyja jóvá)' % j.fajta.value)


def _szo_nevelovel(ny, sz):
    """A keresett szó határozott névelővel; szótári alak híján a Strong-szám áll, ugyanazzal a névelővel (a meglévő
    `s4.szo.nevelovel.kiejtes_nelkul` sor, a Strong-szám mint a szó írása; 1. ellenőrzés 2.)."""
    if sz.alak is None:
        return ny.s('s4.szo.nevelovel.kiejtes_nelkul', alak=ny.s('d12.szo.strong', strong=sz.strong))
    return szo_nevelovel(ny, sz)


def jegyzet(ny, g):
    """A sor jegyzetének mondata."""
    if g.fajta is VizsgaltJegyzetFajta.SZOKERESES:
        return ny.s('k3.jegyzet.szokereses', szavak=tuple(_szo(ny, sz) for sz in g.szavak),
                    megszoritas=ny.nev('kereses_megszoritas', g.megszoritas))
    korpuszok = tuple(ny.nev('korpusz', k) for k in g.korpuszok)
    if g.fajta is VizsgaltJegyzetFajta.KERESES_KORPUSZ:
        # a keresett szó a lap szóírásával, határozott névelővel (a Strong-szám a szócikk címkéjében áll; HF57)
        return ny.s('k3.jegyzet.kereses', szavak=tuple(_szo_nevelovel(ny, sz) for sz in g.szavak),
                    korpuszok=korpuszok)
    if g.fajta is VizsgaltJegyzetFajta.LANC:
        return ny.s('k3.jegyzet.lanc', korpuszok=korpuszok)
    if g.fajta is VizsgaltJegyzetFajta.ADATTABLAK:
        return ny.s('e2.jegyzet.ures')
    if g.fajta is VizsgaltJegyzetFajta.TELJESSEG_EGYENKENT:
        return ny.s('k3.jegyzet.teljesseg_egyenkent')
    if g.fajta is VizsgaltJegyzetFajta.NAPLO:
        return ny.s('k3.jegyzet.naplo')
    # DT1028: az új jegyzetfajta nem esik csendben a napló-mondatra
    raise SablonHiba('k3.jegyzet: a(z) `%s` jegyzetnek nincs sablonmondata' % g.fajta.value)


def indok_cella(ny, s):
    """Az „Indok” cella: az ok (a névtábla cellakezdő alakjában; elhagyva, ha az indoklás eleje maga mondja ki),
    nyitott sornál a döntés jele, utána az indoklás az összesítő sor elejével és a szerkesztői záró mondattal."""
    indok = ny.s('s6.indok', darabok=tuple(md_kh.indok_darab(ny, d) for d in s.indok)) if s.indok else None
    # egy versnél nincs „közülük az első” (Z13, O53); ha a „Miért” cella már mondja, hány versből áll itt az első,
    # az „Indok” nem ismétli (F241.Z16, Új 1)
    if (indok is not None and s.osszesito is not None and s.osszesito > 1
            and not miert_csoportos(s.jeloles)):
        indok = ny.s('k3.indok.osszesito', n=s.osszesito, indok=indok)
    if indok is not None and s.szerkesztoi_zaro:
        indok = ny.s('k3.indok.szerkesztoi_zaro', indok=indok)
    if s.dontes is Dontes.NYITVA:
        eleje = ny.s('s6.min.dontes.nyitva')
    else:
        eleje = s.ok
    if eleje is None:   # az indoklás maga kezdi a cellát: mondatkezdő alakban (Z13, O53)
        return mondatkezdo(indok) if indok is not None else None
    return ny.s('s6.min.cella', eleje=eleje, indok=indok) if indok is not None else eleje


def _hely(ny, s):
    if s.veg is not None:
        return ny.s('k3.hely.tartomany', hely=s.igehely, veg=s.veg)
    return ny.s('s6.hely', hely=s.igehely)


def olvasoi(ny, m, keret):
    """A szakasz olvasói bekezdése. A vizsgált versek számai és bontása az 1.3 pont táblájában állnak, ide hivatkozás
    kerül (Z13 O20); a leggyakoribb okok a lent álló ok-táblában, a felvetés forrásai „A jelölés forrása” sorban.
    A leleten túli minősítés (átlag, határ) önálló mondat, „Következtetés:” címke nélkül (Z13 O32, D55 6.).
    Az átlag az 1.3 „Megvizsgált versek összesen” számából (a bent maradt versekkel) számol, ugyanabból a
    mezőből, amelyet az 1.3 tábla kiír (F241-KI16.6 KI-ATLAG)."""
    elutasitva = m.egyen + m.csoport
    szakasz = keret.rend.sorszam(dontesi_ut.AZONOSITO)
    horgony = cim_horgony(ny.s('cim.alpont', szakasz=szakasz, alpont=dontesi_ut.ALPONT_KIESETT,
                               cim=ny.s('cim.dontesi_ut.kiesett')))
    reszek = [ny.s('k3.olv.hivatkozas', szakasz=szakasz, alpont=dontesi_ut.ALPONT_KIESETT, horgony=horgony)]
    if m.helyek:
        arany = m.vizsgalt / m.helyek
        if round(arany) > konfig.KIZART_ATLAG_HATAR:   # alatta nincs arány-mondat (D32, a szerkesztő: (B))
            reszek.append(ny.s('k3.kov.atlag', x=round(arany)))
    if m.okok and elutasitva:
        # tényállító alak, értelmezés („a határt húzza meg”) nélkül; holtversenynél minden legnagyobb ok (D55 6., O32)
        csucs = max(o.versszam for o in m.okok)
        elsok = tuple(o.ok for o in m.okok if o.versszam == csucs)
        if len(elsok) == 1:
            reszek.append(ny.s('k3.kov.hatar', ok=elsok[0]))
        else:
            reszek.append(ny.s('k3.kov.tobb', okok=elsok))
    return ny.s('k3.olvasoi', reszek=tuple(reszek))


def _okok(iro, ny, m):
    if not m.okok:
        iro.sor(ny.s('k3.okok.nincs'))
        iro.ures()
        return
    iro.sor(ny.s('k3.okok.cim'))
    iro.ures()
    iro.tabla_sor(tuple(ny.s(k) for k in _OKOK_FEJLEC))
    iro.tabla_elvalaszto(len(_OKOK_FEJLEC))
    for o in m.okok[:konfig.KIZART_TABLA_OK_DB]:
        iro.tabla_sor((o.cella, ny.s('szam', n=o.versszam), o.leiras if o.leiras is not None else ny.s('jel.nincs'),
                       ny.s('k3.okok.peldak', peldak=o.peldak) if o.peldak else ny.s('jel.nincs')))
    iro.ures()
    tobbi = m.okok[konfig.KIZART_TABLA_OK_DB:]
    if tobbi:
        iro.sor(ny.s('k3.okok.tobbi', n=len(tobbi), v=sum(o.versszam for o in tobbi), elemek=tuple(
            ny.s('k3.okok.tobbi.elem', ok=o.ok, n=o.versszam) for o in tobbi)))
        iro.ures()


def _esetek(t):
    """Egy forráscsoport eseteinek száma: a tábla látható sorai (az összevont döntésnapló-sorok egy esetet adnak), a
    sor nélküli (máshol álló) táblánál a döntésnapló-sorok (F241 D19; D23 HELYSZAM-ESETSZAM-EGYEZES: a fej és a
    részcímek ugyanezt az alapot számolják)."""
    return len(t.sorok) or t.sorok_szama


def _tabla(iro, ny, t, szakasz, jegyzetek):
    """Egy forráscsoport táblája és alatta a jegyzetei. `jegyzetek`: [(mondat, sorszám, megjegyzések)] a szakaszra
    folyamatos számozással (a hívó listája; itt bővül)."""
    # az eset a tábla látható sora: az összevont döntésnapló-sorok egy esetet adnak (F241 D19, F286 H:675: „182 eset” a 176
    # soros tábla fölött)
    n = _esetek(t)
    if t.versszam != n:
        iro.sor(ny.s('k3.csoport.cim.vers', csoport=ny.nev('vizsgalt_csoport', t.csoport), n=n, v=t.versszam))
    else:
        iro.sor(ny.s('k3.csoport.cim', csoport=ny.nev('vizsgalt_csoport', t.csoport), n=n))
    iro.ures()
    iro.tabla_sor(tuple(ny.s(k) for k in _TABLA_FEJLEC))
    iro.tabla_elvalaszto(len(_TABLA_FEJLEC))
    helyi = []
    for s in t.sorok:
        cella = (miert(ny, s.jeloles),)
        if s.jegyzet is not None:
            mondat = jegyzet(ny, s.jegyzet)
            talalt = next((x for x in jegyzetek if x[0] == mondat), None)
            if talalt is None:
                talalt = (mondat, len(jegyzetek) + 1, [])
                jegyzetek.append(talalt)
                helyi.append(talalt)
            elif talalt not in helyi:
                helyi.append(talalt)
            if s.eredeti not in talalt[2]:
                talalt[2].append(s.eredeti)
            cella += (lj_hivatkozas(szakasz, talalt[1]),)
        iro.tabla_sor((_hely(ny, s), cella, indok_cella(ny, s)))
    iro.ures()
    if helyi:
        for mondat, szam, eredetik in helyi:
            iro.sor(lj_fej(szakasz, szam), mondat, *(prov('eredeti: {}', e) for e in eredetik))
        iro.ures()


def megjelenit(iro, modell, keret, forrasok):
    ny = keret.ny
    szakasz = keret.rend.sorszam(AZONOSITO)
    K.szakasz_cim(iro, keret, AZONOSITO)
    K.blokk_nyit(iro, keret, AZONOSITO, forrasok)
    if not modell.tablak:
        K.olvasoi_bekezdes(iro, ny.s('k3.olvasoi.ures'))
        iro.sor(ny.s('k3.ures'))
        iro.ures()
    else:
        K.olvasoi_bekezdes(iro, olvasoi(ny, modell, keret))
        iro.sor(ny.s('k3.hatokor' if modell.nyitva else 'k3.hatokor.elutasitott', n=sum(_esetek(t) for t in modell.tablak),
                    tabla=ny.nev('forras', 'B04')))   # nyitott eset nélkül nincs „eldöntetlen” (Z13 O47)
        iro.ures()
        iro.sor(ny.s('k3.kriterium', cim=ny.s('fej.hatar.cim'), horgony=KRITERIUM_HORGONY))
        iro.ures()
        if modell.kozos_indok is not None:   # a sorok azonos záró mondata egyszer (F241.Z16, O49)
            iro.sor(ny.s('k3.kozos_indok', mondat=modell.kozos_indok))
            iro.ures()
        _okok(iro, ny, modell)
        if modell.nyitva:
            iro.sor(ny.s('k3.nyitott', n=modell.nyitva))
            iro.ures()
        iro.sor(ny.s('k3.forras', elemek=tuple(ny.s(ny.kulcs('k3.forras.honnan', getattr(c, 'value', c)), n=n)
                                               for c, n in modell.forrasok if n)))
        iro.ures()
        masutt = [t for t in modell.tablak if t.masutt]
        if masutt:
            iro.sor(ny.s('k3.kh_masutt', n=sum(_esetek(t) for t in masutt), elemek=tuple(
                ny.s('k3.forras.elem', csoport=ny.nev('vizsgalt_csoport', t.csoport), n=_esetek(t))
                for t in masutt), cim=K.szamozott_cim(keret, md_kh.AZONOSITO),
                horgony=K.szakasz_horgony(keret, md_kh.AZONOSITO), minosites=ny.s('cim.minosites')))
            iro.ures()
        jegyzetek = []
        for t in modell.tablak:
            if not t.masutt:
                _tabla(iro, ny, t, szakasz, jegyzetek)
    if modell.kozos_olvasoi is not None:
        iro.sor(prov('közös forrásmegjelölés: {}', modell.kozos_olvasoi), prov('eredeti: {}', modell.kozos_eredeti))
        iro.ures()
    K.blokk_zar(iro, keret, AZONOSITO)
