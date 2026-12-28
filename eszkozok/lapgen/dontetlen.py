"""lapgen.dontetlen — a teljesség-mérés döntés nélkül maradt versei (F241-KI23.26, 8. folt).

Közös szabály a lapgennek és a `lexikon_general.py`-nak: a mérés verseiből levonva a döntéssel bíró versek
(előfordulás és jelöltsor, tartománynál minden verse; a mérés blokklistájának csoporttagja, ha a csoportjára
jelöltsor hivatkozik). A blokklista gépi osztályozás: a jelöltsor nélküli csoport tagja nem döntött. Mérés híján üres.
"""
import re

_LISTA_RX = re.compile(r'\b(blokk|osztaly)=([^),\s]+)')
_HALO_RX = re.compile(r'halo=(\w+)')


def hivatkozas(forras_kereses):
    """A jelöltsor csoporthivatkozása: (oszlop, blokk, halo); None, ha a sor nem nevez meg blokkot."""
    lista = _LISTA_RX.search(forras_kereses)
    if lista is None:
        return None
    halo = _HALO_RX.search(forras_kereses)
    return lista.group(1), lista.group(2), halo.group(1) if halo else None


def hivatkozott_tagok(lista_sorok, hivatkozasok):
    """A blokklista azon verseinek halmaza, amelyek csoportjára jelöltsor hivatkozik. `lista_sorok`: a blokklista
    sorai szótárként; `hivatkozasok`: a jelöltsorok (oszlop, blokk, halo) hármasai (a None és a blokk nélküli
    kimarad). Keresés (`halo`) oszlopa nélküli listában a keresés neve nem szűr."""
    hivatkozott = {h for h in hivatkozasok if h is not None and h[1] is not None}
    return {s['igehely'] for s in lista_sorok
            if any(s.get(oszlop) == blokk and (halo is None or s.get('halo', halo) == halo)
                   for oszlop, blokk, halo in hivatkozott)}


def dontes_nelkul(meres_versek, dontott_helyek, csoport_tagok, kibont):
    """A döntés nélküli versek rendezve. `meres_versek`: a mérés versei (None: nincs mérés); `dontott_helyek`: az
    előfordulás-sorok és a jelöltsorok igehelyei, `kibont` bontja versekre; `csoport_tagok`: a blokklista versei."""
    if meres_versek is None:
        return ()
    dontott = set(csoport_tagok)
    for hely in dontott_helyek:
        dontott.update(kibont(hely))
    return tuple(sorted(set(meres_versek) - dontott))
