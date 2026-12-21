"""lapgen.bemenet.bdb_jelek — a BDB-szöveg jelmagyarázata (B84; F241-KI16, D7).

Egy jelmagyarázat, két fogyasztó: az olvasó-szerver (`olvaso_szerver/blokkok.py`) és a lapgenerátor ugyanazt a fájlt
(`eszkozok/olvaso_szerver/konfig/bdb_jelek.tsv`) olvassa; a lapgenerátor kódjában jeleket vagy feloldásokat tartalmazó
másolat nem áll. A jegyzék B84 sora az útvonalat adja, a fájl a „kézi összeállítás, nem a BDB része” jelmagyarázat.
A lap a jeleket `<abbr class="rovidites" title="feloldás">jel</abbr>` jelöléssel kapja (`kartya.bdb_jelek`).

A feloldás idézetként jön (`Forrasszoveg`): a táblázat szövege, a lapgenerátor nem ír hozzá. HTML-attribútumba kerül,
ezért a bemeneti réteg escape-eli (`attr_escape`).
"""
import html
from typing import NamedTuple

from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.szoveg import Forrasszoveg

_OSZLOPOK = ('jel', 'feloldas', 'csoport', 'proveniencia', 'olvasoi')
# a csoportok az olvasó-szerver `_jelmagyarazat_html` rendjének kulcsai és a „nyelvtani” jelek; új csoport döntést kér
CSOPORTOK = ('forrásjel', 'szövegtanú', 'rövidítés', 'szerző', 'nyelvtani')
FORRASJEL = 'forrásjel'


class BdbJel(NamedTuple):
    """A jelmagyarázat egy sora: a jel, a feloldása (idézet, attribútum-escape-elve), a csoport és az olvasói alak
    (üres: maga a jel áll a lapon)."""
    jel: str
    feloldas: Forrasszoveg
    csoport: str
    olvasoi: str


def attr_escape(szoveg):
    """A szöveg HTML-attribútum-értékként (`title="…"`): `&`, `<`, `>`, `"` és `'` escape-elve."""
    return html.escape(szoveg, quote=True)


def b84_bdb_jelek(b):
    """B84 — a BDB jelmagyarázata: a fájl sorrendjében (BdbJel, …). Hibás fejléc, üres vagy ismétlődő jel, üres
    feloldás, ismeretlen csoport: BemenetHiba."""
    def betolt():
        tabla = b._tabla('B84', oszlopok=_OSZLOPOK)
        ki, lattuk = [], set()
        for sor in tabla.szotarak():
            jel = sor['jel']
            if not jel or jel != jel.strip():
                raise BemenetHiba('B84: üres, szóközzel kezdődő vagy végződő jel: %r' % jel)
            if jel in lattuk:
                raise BemenetHiba('B84: ismétlődő jel: %r' % jel)
            if not sor['feloldas'].strip():
                raise BemenetHiba('B84: üres feloldás: %r' % jel)
            if sor['csoport'] not in CSOPORTOK:
                raise BemenetHiba('B84: ismeretlen csoport (%r) a(z) %r jelnél; az új csoport döntést kér'
                                  % (sor['csoport'], jel))
            lattuk.add(jel)
            ki.append(BdbJel(jel, b.forrasszoveg('B84', 'feloldas', attr_escape(sor['feloldas']), jel),
                             sor['csoport'], sor['olvasoi']))
        if not ki:
            raise BemenetHiba('B84: a jelmagyarázat üres')
        return tuple(ki)
    return b.egyszer('B84', betolt)
