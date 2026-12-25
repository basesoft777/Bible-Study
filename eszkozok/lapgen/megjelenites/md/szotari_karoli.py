"""lapgen.megjelenites.md.szotari_karoli — a 4.13 (Károli-megfelelők) és a 4.14 (rejtett és hamis párhuzam) pont.

Minden látható mondat a sablontáblából jön (`s4.p13.*`, `s4.p14.*`); itt csak a szerkezet áll. A magyar szó
(szótári alak, szóalak) idézet, az eredeti szó írása és kiejtése idézet; a forrásnevek a névtáblából jönnek.
"""
from lapgen import konfig
from lapgen.megjelenites.md import keret as K
from lapgen.megjelenites.md.iro import DETAILS_NYIT, DETAILS_ZAR, SUMMARY_NYIT, SUMMARY_ZAR
from lapgen.szoveg import prov

FORRASOK_MEGFELELOK = ('B03', 'B55')
FORRASOK_PARHUZAM = ('B07', 'B08', 'B09', 'B03', 'B55')


def _bekezdes(iro, szoveg):
    iro.sor(szoveg)
    iro.ures()


def forrassor(iro, ny, keret, forrasok, eredeti):
    """A pont záró forrássora: a látható forrásnevek, mögötte megjegyzésben a belső proveniencia."""
    iro.sor(ny.s('s4.forrassor', forrasok=tuple(ny.s('ertek.nev', n=ny.nev('forras', b_id)) for b_id in forrasok)),
            prov('eredeti: {} | {})*', eredeti, keret.ts))
    iro.ures()


def _kombo(ny, szo_iras, szavak):
    """A motívum szava (vagy szókapcsolata) névelő nélkül: a szavak írással és kiejtéssel."""
    return ny.s('d14.nev.szavak', szavak=tuple(szo_iras(ny, szo) for szo in szavak))


def _kombo_nevelovel(ny, szo_iras, szo_nevelovel, szavak):
    """Ugyanez határozott névelővel (a névelő az első szó kiejtése szerint)."""
    return ny.s('d14.nev.szavak', szavak=(szo_nevelovel(ny, szavak[0]),) + tuple(szo_iras(ny, szo)
                                                                                  for szo in szavak[1:]))


def _idezett(ny, szo):
    return ny.s('s4.idezett', szo=szo)


def megfelelok(iro, ny, modell, keret, szo_iras, szo_nevelovel):
    """A 4.13 pont törzse (a pont címe után)."""
    m = modell
    nevelovel = lambda szavak: _kombo_nevelovel(ny, szo_iras, szo_nevelovel, szavak)   # noqa: E731
    kevesebb = m.hely_szam < m.osszes_hely   # nem minden helyen áll a motívum szavának Károli-megfelelője (F241-D23 M2)
    kul = {'osszes': m.osszes_hely} if kevesebb else {}
    if m.merheto:
        mondatok = [ny.s('s4.p13.lelet.kevesebb' if kevesebb else 's4.p13.lelet', n=m.hely_szam, m=len(m.csaladok), minimum=konfig.KAROLI_MIN_HELY, **kul,
                         reszek=tuple(ny.s('s4.p13.resz', szo=nevelovel(s.szavak), db=s.helyek,
                                           k=s.leggyakoribb_helyek, magyar=s.leggyakoribb) for s in m.merheto))]
    else:
        mondatok = [ny.s('s4.p13.lelet.nincs.kevesebb' if kevesebb else 's4.p13.lelet.nincs', n=m.hely_szam, m=len(m.csaladok), legfeljebb=konfig.KAROLI_MIN_HELY - 1,
                         **kul)]
    if m.tobbi:
        if m.tobbi == 1:   # „A maradék egy szó” (DT-F280b, HF105)
            mondatok.append(ny.s('s4.p13.tobbi.egy', minimum=konfig.KAROLI_MIN_HELY))
        else:
            mondatok.append(ny.s('s4.p13.tobbi', k=m.tobbi, minimum=konfig.KAROLI_MIN_HELY))
    if m.merheto:
        kov = []
        if m.allando:
            kov.append(ny.s('s4.p13.kov.allando.tobb' if len(m.allando) > 1 else 's4.p13.kov.allando.egy',
                            szavak=tuple(nevelovel(k) for k in m.allando)))
        if m.valtozo:
            kov.append(ny.s('s4.p13.kov.valtozo.tobb' if len(m.valtozo) > 1 else 's4.p13.kov.valtozo.egy',
                            szavak=tuple(nevelovel(k) for k in m.valtozo)))
        mondatok.append(ny.s('s4.p13.kovetkeztetes', reszek=tuple(kov)))
    mondatok.append(ny.s('s4.p13.zaro'))
    K.olvasoi_bekezdes(iro, ny.s('s4.mondatok', mondatok=tuple(mondatok)))
    _bekezdes(iro, ny.s('s4.p13.hatokor', tabla=ny.nev('forras', 'B03'), alakok=ny.nev('forras', 'B55')))
    for csalad in m.csaladok:
        iro.sor(ny.s('s4.p13.sor', alak=csalad.alak, n=len(csalad.helyek), szoalakok=csalad.szoalakok,
                     helyek=csalad.helyek))
    iro.ures()
    forrassor(iro, ny, keret, FORRASOK_MEGFELELOK, m.eredeti)


def kovetkezo(ny, m):
    """A 4.14 következtető mondata: a megbízhatóságot kimondó, vagy az együtt kereső olvasó találata (F270, F241-K9 1.)."""
    if not m.rejtett and not m.hamis_szam:
        return ny.s('s4.p14.kov.megbizhato')
    # a találat az együtt kereső olvasóé: egy kombináció minden kulcsszava a versben áll (`egyutt_talalat`), ezért a
    # mondat kombinációnként sorolja a kulcsszavakat, nem „vagy”-gyal lapítva (F241 D19, F286 I:1050)
    kombok = tuple(ny.s('s4.p14.kov.kombo', szavak=tuple(_idezett(ny, szo) for szo in k.kulcsszavak))
                   for k in m.kulcsok)
    if m.rejtett_szam:
        return ny.s('s4.p14.kov.rejtettel', kombok=kombok, talalat=m.talalat, szazalek=m.teves_szazalek,
                    rejtett=m.rejtett_szam)
    return ny.s('s4.p14.kov', kombok=kombok, talalat=m.talalat, szazalek=m.teves_szazalek)


def _szokapcsolat(m):
    """Szókapcsolatos alakot kap a 4.14 hamis-párhuzam három szövege (címke, listafej, összegző), ha a hamis
    párhuzamot kiváltó kombinációk (`m.kulcsok`) bármelyike többszavas; egyszavas kombinációknál az „eredeti szava”
    alak áll (F241 D23, DT-F241zzj: a kombináció szóaránya választ a két jóváhagyott alak közül; vegyes lapon a
    lap egy mondata áll, ezért a többszavas kombináció dönt)."""
    return any(len(k.szavak) > 1 for k in m.kulcsok)


def _hamis_vers(ny, szo_iras, v):
    """Egy hamis versszám a lap alakján: a motívum másik szavával, ha a versben áll."""
    if v.szavak:
        return ny.s('s4.p14.vers.szoval', vers=v.vers, szavak=tuple(szo_iras(ny, szo) for szo in v.szavak))
    return ny.s('s4.p14.vers', vers=v.vers)


def _hamis_peldak(ny, szo_iras, konyvek):
    """A hamis párhuzam első `KAROLI_HAMIS_NYITVA` verse kánoni sorrendben (az összegző mondat példái)."""
    versek = [v for konyv in konyvek for v in konyv.versek]
    return tuple(ny.s('s4.p14.hamis.pelda.szoval', hely=v.vers, szavak=tuple(szo_iras(ny, szo) for szo in v.szavak))
                 if v.szavak else ny.s('s4.p14.hamis.pelda', hely=v.vers) for v in versek[:konfig.KAROLI_HAMIS_NYITVA])


def _bevezeto(ny, szakasz, m, szo_iras, szo_nevelovel, pont):
    nevelovel = lambda szavak: _kombo_nevelovel(ny, szo_iras, szo_nevelovel, szavak)   # noqa: E731
    nevek = tuple(ny.s('s4.p14.kulcs', szo=nevelovel(k.szavak), kulcsszavak=tuple(_idezett(ny, szo) for szo in k.kulcsszavak))
                  for k in m.kulcsok)
    if m.kulcsok and len(m.kulcsok) == m.szavak_szama:   # minden szónak van kulcsszava: a „többi szó” mondata elmarad (DT-F280b, HF126)
        mondatok = [ny.s('s4.p14.modszer.mind', minimum=konfig.KAROLI_KULCS_MIN_SOR, nevek=nevek)]
    else:
        pelda = (ny.s('s4.p14.rokon_pelda'),) if m.rokon_pelda else ()   # N149: elhagyható példa
        mondatok = [ny.s('s4.p14.modszer', minimum=konfig.KAROLI_KULCS_MIN_SOR, osszes=m.szavak_szama,
                         n=len(m.kulcsok), nevek=nevek, szakasz=szakasz, pont=pont, pelda=pelda)]
    # egy mennyiség, egy hely (az integrátor, 2026-12-01, 4.14 (A1)): a rejtett és a hamis párhuzam száma csak a
    # törzsben áll; a bevezető a hiányt mondja ki, és a hamis párhuzamnál a csak itt álló mögött-adatot adja
    if not m.rejtett:
        mondatok.append(ny.s('s4.p14.rejtett.nincs'))
    if m.hamis_szam > konfig.KAROLI_HAMIS_NYITVA:   # az első versek példaként, a teljes lista a lenyílóban (F241 D23, M7)
        mondatok.append(ny.s('s4.p14.hamis.osszegzo' if _szokapcsolat(m) else 's4.p14.hamis.osszegzo.szo', n=m.hamis_szam,
                             peldak=_hamis_peldak(ny, szo_iras, m.hamis)))
    if m.hamis_szam and m.mogott:
        mondatok.append(ny.s('s4.p14.hamis.lelet.kapcs' if _szokapcsolat(m) else 's4.p14.hamis.lelet', mogott=tuple(
            ny.s('s4.p14.mogott', idezett=_idezett(ny, g.kulcsszo), eredeti=nevelovel((g.szo,)), db=g.versek)
            for g in m.mogott)))
    elif not m.hamis_szam:
        mondatok.append(ny.s('s4.p14.hamis.nincs'))
    mondatok.append(kovetkezo(ny, m))
    return ny.s('s4.mondatok', mondatok=tuple(mondatok))


def parhuzam(iro, ny, szakasz, modell, keret, szo_iras, szo_nevelovel):
    """A 4.14 pont törzse (a pont címe után)."""
    m = modell
    if not m.kulcsok:
        K.olvasoi_bekezdes(iro, ny.s('s4.p14.nincs_kulcsszo'))
        return
    K.olvasoi_bekezdes(iro, _bevezeto(ny, szakasz, m, szo_iras, szo_nevelovel,
                                           keret.pontok[('kozos', konfig.PONT_KAROLI)]))   # a lapon álló szám (O70)
    # a kulcsszavak listája egyszer, a módszer-mondatban áll (Sol 2. gyökér 7.; az integrátor, 2026-12-01)
    # a 0-t mondó cím elmarad: a bevezető „… nincs” mondata már kimondta (D55; az integrátor, 2026-12-01)
    if m.rejtett:
        _bekezdes(iro, ny.s('s4.p14.rejtett.cim', n=len(m.rejtett)))
        for r in m.rejtett:
            iro.sor(ny.s('s4.p14.rejtett.sor', hely=r.igehely, szo=r.karoli_szo, eredeti=_kombo(ny, szo_iras, r.szavak),
                         kulcsszavak=tuple(_idezett(ny, szo) for szo in r.hianyzo)))
        iro.ures()
    if m.hamis_szam:
        _bekezdes(iro, ny.s('s4.p14.hamis.cim.kapcs' if _szokapcsolat(m) else 's4.p14.hamis.cim', n=m.hamis_szam))
    if m.hamis:
        hosszu = m.hamis_szam > konfig.KAROLI_HAMIS_NYITVA
        if hosszu:
            iro.sor(DETAILS_NYIT)
            iro.sor(SUMMARY_NYIT, ny.s('s4.p14.lista_cim', n=m.hamis_szam), SUMMARY_ZAR)
            iro.ures()
        for konyv in m.hamis:
            versek = tuple(_hamis_vers(ny, szo_iras, v) for v in konyv.versek)
            iro.sor(ny.s('s4.p14.konyv_sor', konyv=konyv.elso, versek=versek, db=len(konyv.versek)))
        iro.ures()
        if hosszu:
            iro.sor(DETAILS_ZAR)
            iro.ures()
    forrassor(iro, ny, keret, FORRASOK_PARHUZAM, m.eredeti)
