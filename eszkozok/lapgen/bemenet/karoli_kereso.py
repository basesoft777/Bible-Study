"""lapgen.bemenet.karoli_kereso — a Károli teljes szövegén kereső olvasó találata (F270, K8): a bemeneti oldal.

A 4.14 következtető mondata azt mondja, amit az olvasó-szerver alapértelmezett „szótári alakos” keresése ad egy
kulcsszóra (`olvaso_szerver/kereses.py` `szo_kereses`, `mod='szoto'`). Ennek szabálya itt áll, a szövegátíró
műveletekkel együtt (kisbetűsítés, szóra bontás), hogy a számítás rétege ne írja át a szöveget (GK-08a):

- a keresőalak a B55 szótári, mai, alapige és további elfogadható alakja (NFC, kisbetű; a további alakok `|`-jellel
  elválasztva) → a Károli-írásmód (`sqlite_epit.py` `szotari_kereso`); az írásmód → szótári alak így több értékű is
  lehet, bármelyik egyezése találat;
- a vers szavai a betűsorozatok, ahogy állnak (a B55 kulcsa a szóalak, nagybetűvel is); a kötőjeles B55-alakot a
  2–3 egymás melletti szó kötőjellel összefűzve találja (`szotari_token_kotojeles`);
- találat a vers akkor is, ha valamelyik szavának `szo_kis` alakja a kulcsszó `szo_kis` alakja (a pontos alak).

Szövetségi szűrés nincs: az olvasó a teljes Károliban keres. A B55 és a B07 olvasása a jegyzéken át megy (napló).
"""
import re
import unicodedata

from lapgen.bemenet import elofordulas
from lapgen.bemenet import karoli_szo as karoli_be

_B55_OSZLOPOK = ('alak', 'szotari_alak', 'szotari_alak_mai', 'alapige', 'tovabbi_elfogadhato')
_NEM_BETU_RX = re.compile(r'[\W_]+')
_KOTOJELES_HOSSZOK = (3, 2)


def _nfc_kis(szo):
    return unicodedata.normalize('NFC', szo or '').lower()


def szo_kis(szo):
    """Az olvasó-szerver `kereses.szo_kis` szabálya: NFC, kisbetű, minden nem betű/számjegy karakter nélkül."""
    return _NEM_BETU_RX.sub('', _nfc_kis(szo))


class KeresoIndex:
    """A teljes Károli megfordított indexe és az olvasó szótári alakos keresése. A versek sorszáma a fordítás rendje."""

    def __init__(self, kereso, versek, kotojeles):
        """`kereso`: {keresőalak: {Károli-írásmód}}; `versek`: [(a vers kulcsa, a vers szövege)] a fordítás rendjében;
        `kotojeles`: a B55 kötőjeles írásmódjai."""
        self._kereso = kereso
        self._sorszam, self._alak, self._kis, self._kotojeles = {}, {}, {}, {}
        for n, (kod, szoveg) in enumerate(versek):
            self._sorszam[kod] = n
            tokenek = karoli_be.szavak(unicodedata.normalize('NFC', szoveg))
            for token in tokenek:
                self._alak.setdefault(token, set()).add(n)
                self._kis.setdefault(szo_kis(token), set()).add(n)
            for hossz in _KOTOJELES_HOSSZOK:
                for i in range(len(tokenek) - hossz + 1):
                    alak = '-'.join(tokenek[i:i + hossz])
                    if alak in kotojeles:
                        self._kotojeles.setdefault(alak, set()).add(n)

    def sorszam(self, vers_kod):
        """A vers sorszáma a fordítás rendjében; None, ha a vers nincs a Károliban."""
        return self._sorszam.get(vers_kod)

    def versek(self, kulcsszo):
        """Az olvasó „szótári alakos” keresésének találata a kulcsszóra: a versek sorszámai."""
        talalat = set(self._kis.get(szo_kis(kulcsszo), ()))
        for alak in self._kereso.get(_nfc_kis(kulcsszo), ()):
            talalat |= self._alak.get(alak, set())
            if '-' in alak:
                talalat |= self._kotojeles.get(alak, set())
        return talalat


def karoli_kereso(b):
    """A Károli-kereső index (B55 + B07), munkamenetenként egyszer."""
    def betolt():
        tabla = b._tabla('B55', oszlopok=_B55_OSZLOPOK)
        alak, szotari, mai, alapige, tovabbi = (tabla.oszlop(o) for o in _B55_OSZLOPOK)
        kereso, kotojeles = {}, set()
        for sor in tabla.sorok:
            if len(sor) <= max(alak, szotari, mai, alapige, tovabbi):
                continue
            if '-' in sor[alak]:
                kotojeles.add(sor[alak])
            ertekek = [sor[szotari], sor[mai], sor[alapige]] + (sor[tovabbi].split('|') if sor[tovabbi] else [])
            for ertek in ertekek:
                if ertek:
                    kereso.setdefault(_nfc_kis(ertek), set()).add(sor[alak])
        return KeresoIndex(kereso, list(elofordulas.b07_karoli(b).mind()), kotojeles)
    return b.egyszer('karoli_kereso', betolt)
