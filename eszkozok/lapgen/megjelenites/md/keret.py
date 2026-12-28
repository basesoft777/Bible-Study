"""lapgen.megjelenites.md.keret — a szakaszok közös kerete: címsor, a generált blokk nyitó és záró jelölője.

A jelölő proveniencia (megjegyzés): a forrás- és licenclista a szakasz valódi olvasásaiból jön (GK-07).
"""
from lapgen import konfig
from lapgen.megjelenites.md.iro import OLVASOI_JEL
from lapgen.szoveg import cim_horgony, prov


def _szamozott_cim(keret, azonosito):
    return keret.ny.s('cim.szamozott', sorszam=keret.rend.sorszam(azonosito),
                      cim=keret.ny.s(keret.rend.cim_kulcs(azonosito)))


def szamozott_cim(keret, azonosito):
    """A számozott szakasz címe („5. LXX-fordítói döntések”): a lapon belüli hivatkozás szövege."""
    return _szamozott_cim(keret, azonosito)


def szakasz_cim(iro, keret, azonosito):
    """A számozott szakasz 2. szintű címsora a szakaszrendből, utána üres sor."""
    iro.cimsor(2, _szamozott_cim(keret, azonosito))
    iro.ures()


def szakasz_horgony(keret, azonosito):
    """A számozott szakasz címsorának horgonya: a szakaszrendből és a címből, nem kódba írt számból."""
    return cim_horgony(_szamozott_cim(keret, azonosito))


def blokk_nyit(iro, keret, azonosito, forrasok):
    """A generált blokk nyitó jelölője, utána üres sor."""
    iro.sor(prov('GENERÁLT-KEZDET: {}#{}#{} | forrás: {} | licenc: {} | {}', konfig.GENERATOR_JELOLO,
                 keret.motivum, azonosito, forrasok.utvonalak, forrasok.licencek, keret.ts))
    iro.ures()


def blokk_zar(iro, keret, azonosito, lap_vege=False):
    """A generált blokk záró jelölője, utána üres sor (a lap utolsó blokkja után nem: a fájl a jelölővel végződik)."""
    iro.sor(prov('GENERÁLT-VÉGE: {}#{}#{}', konfig.CEL_NEV, keret.motivum, azonosito))
    if not lap_vege:
        iro.ures()


def melleklet_ok_cim(ny, ok, vizsgalat=None):
    """Egy kizárási ok címe a kizárt versek mellékletében. Ha az egyenként elbírált versek címe ugyanazt a horgonyt
    adná, mint egy csoportosan kizárt oké (azonos ok és versszám; a `vizsgalat` csoportos okai), a cím kimondja az
    egyenkénti elbírálást: két azonos alcímnél a hivatkozás a rossz listára vinne (DT-F241dnz). Csoportosan kizárt
    oknál a `vizsgalat` None."""
    cim = ny.s('kz.ok_cim', ok=ok.ok, n=ok.versszam)
    if vizsgalat is None or cim_horgony(cim) not in {cim_horgony(ny.s('kz.ok_cim', ok=o.ok, n=o.versszam))
                                             for o in vizsgalat.csoport_okok}:
        return cim
    return ny.s('kz.ok_cim.egyen', ok=ok.ok, n=ok.versszam)


def olvasoi_bekezdes(iro, szoveg):
    """Olvasói bekezdés: a sor végén a láthatatlan jelölővel, utána üres sor."""
    iro.sor(szoveg, OLVASOI_JEL)
    iro.ures()
