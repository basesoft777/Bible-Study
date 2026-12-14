"""lapgen.bemenet.token_alsor — a héber szó lapi rövid jelentése a motívum tokenjeinek alsora szerint (DT-F241h7451).

A B15 fősora (`fo` = igen, DT346 K2, TAHOT-többség) Strongonként egy jelentést ad; a motívum versében álló tokenek
alsora ettől eltérhet (H7451: a melléknévi רַע nem a „nyomorúság: kár” főnévi alsor). A szabály (a döntés szerint):

1. Token: a Macula-héber tábla (B84) a motívum verseiben álló sora: Strong, morfkód, szófaj, angol glossza.
2. Alsor szófaja: a TBESH 2. oszlopának első szava az entry_id, a 6. oszlop a szófajkód (`H:A`, `H:N-M`, …); a
   nyelvjel nem számít, az `N:` (tulajdonnév) kimarad (B10).
3. Token-osztály: adjective → A; noun → N-<nem> (m/f a morfkód 3. betűjéből; más nem: csak N és N-M/F illik);
   verb → V; adverb → Adv; más szófaj nem szavaz.
4. Token → alsor: a Strong B15-alsorai közül a (szófajjal bíró) illeszkedők; egy: az; több: a Macula-glossza fejszava
   egyezik pontosan egy illeszkedő `glossza_en` árnyalatával (a kettőspont utáni rész); különben a fősor, ha az illeszkedők
   között van; különben nincs szavazat. Nulla illeszkedő: nincs szavazat.
5. Lapsor: Strongonként a legtöbb szavazatú alsor; döntetlen vagy nulla szavazat: a fősor (a mai viselkedés).

A B15 táblát és a `fo` oszlopot a réteg nem módosítja. A hatókört a `konfig.TOKEN_ALSOR_STRONGOK` szűkíti.
"""
import re
from collections import Counter

from lapgen import konfig
from lapgen.bemenet.jegyzek import BemenetHiba

_STRONG_RX = re.compile(r'^H\d{4}$')
_ENTRY_RX = re.compile(r'^H\d{4}[A-Za-z]*$')
_SZOFAJ_RX = re.compile(r'^[HA]:(.+)$')           # a nyelvjel (H/A) nem számít; az `N:` tulajdonnév kimarad
_SZOFAJKODOK = frozenset(('A', 'N-M', 'N-F', 'N', 'N-M/F', 'V', 'Adv'))
_MACULA_OSZLOPOK = ('karoli', 'strong', 'morf', 'szofaj', 'gloss')
_B15_OSZLOPOK = ('strong', 'entry_id', 'fo', 'glossza_en')
_FO = 'igen'
_VERS_ELVALASZTO = ';'
_ZAROJELES_RX = re.compile(r'\[[^\]]*\]|\([^)]*\)')
_NEVELO = frozenset(('the', 'a', 'an', 'of'))

# a szavazás kimenetei egy tokenre (a mérőeszköznek és a teszteknek)
EGY, FEJ, FO, NINCS_FEJ, NULLA = 'egy', 'fej', 'fo', 'nincs_fej', 'nulla'


def b84_tokenek(b):
    """B84 — a Macula-héber tokenek versenként: {Károli-vers: ((Strong, morf, szófaj, glossza), …)}; csak a Strong-
    számmal bíró sorok (a kötőszavak és az előtagok nem). Az `karoli` oszlop `;`-vel több verset is hordozhat."""
    utvonalak = b._utvonalak('B84')

    def epit(fajlok):
        ki = {}
        for utvonal, fejlec, sorok in fajlok:
            try:
                ik, is_, im, isz, ig = (fejlec.index(nev) for nev in _MACULA_OSZLOPOK)
            except ValueError:
                raise BemenetHiba('B84 (%s): hiányzó oszlop (%s)' % (utvonal, ', '.join(_MACULA_OSZLOPOK)))
            hossz = max(ik, is_, im, isz, ig) + 1
            for m in sorok:
                if len(m) < hossz or not _STRONG_RX.match(m[is_]):
                    continue
                token = (m[is_], m[im], m[isz], m[ig])
                for vers in m[ik].split(_VERS_ELVALASZTO):
                    if vers.strip():
                        ki.setdefault(vers.strip(), []).append(token)
        return {vers: tuple(tokenek) for vers, tokenek in ki.items()}
    return b._nagy_index('B84', utvonalak, epit)


def alsor_szofajok(b):
    """B10 (TBESH) — a héber alsorok szófajkódja: {entry_id: kód} a `H:`/`A:` előtagú, ismert kódokra (a 2. oszlop első
    szava az entry_id, a 6. a szófajkód; az első sor számít)."""
    def betolt():
        ki = {}
        for utvonal in b._utvonalak('B10'):
            for sor in b._szoveg('B10', utvonal=utvonal).split('\n'):
                mezok = sor.split('\t')
                if len(mezok) < 6 or not mezok[1].strip():
                    continue
                entry = mezok[1].split()[0]
                m = _SZOFAJ_RX.match(mezok[5].strip())
                if _ENTRY_RX.match(entry) and m and m.group(1) in _SZOFAJKODOK:
                    ki.setdefault(entry, m.group(1))
        return ki
    return b.egyszer('B10_alsor_szofajok', betolt)


def alsorlista(b):
    """B15 — a héber Strong alsorai a tábla rendjében: {Strong: ((entry_id, fősor-e, glossza_en), …)}."""
    def betolt():
        tabla = b._tabla('B15', oszlopok=_B15_OSZLOPOK)
        ki = {}
        for sor in tabla.szotarak():
            ki.setdefault(sor['strong'], []).append((sor['entry_id'], sor['fo'] == _FO, sor['glossza_en']))
        return {strong: tuple(alsorok) for strong, alsorok in ki.items()}
    return b.egyszer('B15_alsorok', betolt)


def token_osztaly(morf, szofaj):
    """A token osztálya: ('A'|'V'|'Adv', None) vagy ('N', 'M'|'F'|None); más szófajnál None (nincs szavazat)."""
    if szofaj == 'adjective':
        return 'A', None
    if szofaj == 'verb':
        return 'V', None
    if szofaj == 'adverb':
        return 'Adv', None
    if szofaj == 'noun':
        nem = morf[2].upper() if len(morf) > 2 and morf[2] in 'mf' else None
        return 'N', nem
    return None


def illeszkedik(osztaly, kod):
    """Illeszkedik-e a token osztálya az alsor TBESH-szófajkódjához."""
    fajta, nem = osztaly
    if fajta == 'N':
        return kod in ('N', 'N-M/F') or (nem is not None and kod == 'N-' + nem)
    return kod == fajta


def fejszo(gloss):
    """A Macula-glossza normalizált fejszava: a zárójeles/szögletes rész és a névelők (the/a/an/of) nélkül, a pont mentén
    szétvágva az utolsó tartalmas szó, kisbetűsen; None, ha nincs."""
    szavak = [sz.strip().lower() for sz in _ZAROJELES_RX.sub('', gloss).split('.')]
    szavak = [sz for sz in szavak if sz and sz not in _NEVELO]
    return szavak[-1] if szavak else None


def arnyalat(glossza_en):
    """A B15 `glossza_en` kettőspont utáni árnyalata kisbetűsen; None, ha nincs kettőspont."""
    _fej, kettospont, utana = glossza_en.partition(':')
    return utana.strip().lower() if kettospont and utana.strip() else None


def alsor_valasztas(alsorok, szofajok, osztaly, gloss):
    """Egy token alsora a 4. pont szerint: (entry_id vagy None, kimenet). `alsorok` a Strong B15-sorai."""
    illeszkedok = [a for a in alsorok if a[0] in szofajok and illeszkedik(osztaly, szofajok[a[0]])]
    if not illeszkedok:
        return None, NULLA
    if len(illeszkedok) == 1:
        return illeszkedok[0][0], EGY
    fej = fejszo(gloss)
    egyezok = [a for a in illeszkedok if fej is not None and arnyalat(a[2]) == fej]
    if len(egyezok) == 1:
        return egyezok[0][0], FEJ
    for a in illeszkedok:
        if a[1]:
            return a[0], FO
    return None, NINCS_FEJ


class Szavazas:
    """Egy Strong szavazása a motívum versein: `szavazatok` {entry_id: db}, `kimenetek` {kimenet: db} (a tokenek
    száma kimenetenként), `fo` a B15 fősora, `nyertes` az egyértelmű többségi alsor (None: döntetlen vagy nulla)."""
    __slots__ = ('szavazatok', 'kimenetek', 'fo', 'nyertes', 'tokenek')

    def __init__(self, szavazatok, kimenetek, fo, tokenek):
        self.szavazatok, self.kimenetek, self.fo, self.tokenek = szavazatok, kimenetek, fo, tokenek
        elso = szavazatok.most_common(2)
        self.nyertes = elso[0][0] if elso and (len(elso) == 1 or elso[0][1] > elso[1][1]) else None


class TokenAlsor:
    """A tokenenkénti alsor-szavazás szolgáltatása; a táblák az első kérdésnél töltődnek be."""

    def __init__(self, b):
        self._b, self._cache = b, {}

    @staticmethod
    def hatokorben(strong_kod):
        """A `konfig.TOKEN_ALSOR_STRONGOK` szerint: None = minden héber Strong, tuple = csak a felsoroltak."""
        hatokor = konfig.TOKEN_ALSOR_STRONGOK
        return strong_kod.startswith('H') and (hatokor is None or strong_kod in hatokor)

    def szavaz(self, strong_kod, vers_kodok):
        """A Strong szavazása a megadott versek tokenjein (`Szavazas`)."""
        kulcs = (strong_kod, tuple(vers_kodok))
        if kulcs in self._cache:
            return self._cache[kulcs]
        alsorok = alsorlista(self._b).get(strong_kod, ())
        fo = next((a[0] for a in alsorok if a[1]), None)
        szofajok = alsor_szofajok(self._b)
        tokenek = b84_tokenek(self._b)
        szavazatok, kimenetek, db = Counter(), Counter(), 0
        for vers in dict.fromkeys(vers_kodok):
            for strong, morf, szofaj, gloss in tokenek.get(vers, ()):
                if strong != strong_kod:
                    continue
                osztaly = token_osztaly(morf, szofaj)
                if osztaly is None:
                    continue
                db += 1
                entry, kimenet = alsor_valasztas(alsorok, szofajok, osztaly, gloss)
                kimenetek[kimenet] += 1
                if entry is not None:
                    szavazatok[entry] += 1
        self._cache[kulcs] = Szavazas(szavazatok, kimenetek, fo, db)
        return self._cache[kulcs]

    def alsor(self, strong_kod, vers_kodok):
        """A lapsor alsora (entry_id), ha eltér a fősortól és a hatókörben van; különben None (a fősor marad)."""
        if not self.hatokorben(strong_kod):
            return None
        szavazas = self.szavaz(strong_kod, vers_kodok)
        if szavazas.nyertes is None or szavazas.nyertes == szavazas.fo:
            return None
        return szavazas.nyertes


def token_alsor(b):
    """A tokenalsor-szolgáltatás a munkamenethez."""
    return b.egyszer('token_alsor', lambda: TokenAlsor(b))
