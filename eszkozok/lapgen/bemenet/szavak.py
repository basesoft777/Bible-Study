"""lapgen.bemenet.szavak — a héber és a görög szöveg szavai a kiejtésükkel: egy kiejtés-szolgáltatás.

Bemenetek: B08 (a héber szöveg szavai, TAHOT), B09 (a görög szöveg szavai, TAGNT), B12 (a kiejtés szabály- és
kivételtáblája), B13 (a héber gépi kiejtés szabálya: kódmodul, nem fájl), B54 (a Károli–Strong párosítás
könyvenként). A kiejtés minden lapon ezen az egy úton jön (GK-13).

Ismétlődés (GK-14, T4): ha egy Strong-szám többször áll egy versben, az az előfordulás számít, amelyhez a sor
Károli-szava a párosításban (B54) kötődik; párosítás híján az **első** előfordulás, a vers szövegrendje szerint.

A szótári alak (lemma) és kiejtése is innen jön (B10): görögül a szótár átírásának magyaros alakja, héberül a
jóváhagyott kivétel-sor, híján a pontozott lemma gépi kiejtése; ha az sincs, a kiejtés kimondva hiányzik.
"""
import re
import unicodedata

import heber_kiejtes
import kiejtes as kiejtes_modul
import kiejtes_szoveg

from lapgen import konfig
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.szoveg import Strong

# A szóalakhoz tapadt záró írásjel nem a szó része. A TAGNT a görög kérdőjelet (U+037E „;”) és a felső pontot
# (U+0387 „·”) írja, nem a latin „;”-t és a középső pontot (U+00B7): mindkét alak itt áll (O40).
ZARO_IRASJEL_RX = re.compile('[,.;;··]+$')
_ZARO_IRASJEL_RX = ZARO_IRASJEL_RX
_TAHOT_OSZLOPOK = ('Igehely', 'Strong-szám', 'Ragozott alak', 'Kiejtés')
_HEBER_ELOTAG = 'H'
_PAR_OSZLOPOK = ('vers', 'hu_sorszam', 'hu_szo', 'er_sorszam', 'er_szo', 'strong')
_SZO_RX = re.compile(r'\w+')
_VERS_KONYV_RX = re.compile(r'^(\S+) \d+:\d+$')
_STRONG_TOKEN_RX = re.compile(r'^[HG]\d{4}[A-Za-z]?$')
_ALAP_STRONG_RX = re.compile(r'^([HG]\d{4})[a-zA-Z]?$')
_ALSOR_OSZLOP, _LEMMA_OSZLOP, _ATIRAS_OSZLOP = 1, 3, 4
_LEMMA_VALASZTO = ','
_SZOTO_OSZLOP = 'Szótő'
_GLOSSZA_OSZLOP = 'Angol tükörfordítás'
_KANTILLACIO_ELSO, _KANTILLACIO_UTOLSO, _METEG = '\u0591', '\u05af', '\u05bd'


def _heber_kulcs(szo):
    """A héber szó összevetési kulcsa: a kantillációs jelek és a meteg nélkül (a pontozás marad)."""
    return unicodedata.normalize('NFC', ''.join(
        c for c in szo if not (_KANTILLACIO_ELSO <= c <= _KANTILLACIO_UTOLSO or c == _METEG)))


class Szo:
    """Egy szó a versben: a ragozott alak és a kiejtése, idézhető forrásszövegként."""
    __slots__ = ('strong', 'alak', 'kiejtes')

    def __init__(self, strong, alak, kiejtes):
        self.strong, self.alak, self.kiejtes = strong, alak, kiejtes


class _Szoveg:
    """Egy szövegkiadás szavai versenként, a fájl sorrendjében: {igehely: [(Strong, alak, átírás, szótő, angol
    tükörfordítás)]}."""

    def __init__(self, versenkent):
        self._versenkent = versenkent
        self._glosszak = {}

    def sorok(self, vers_kod):
        return self._versenkent.get(vers_kod, ())

    def token_szam(self, vers_kod, strong_kod):
        return sum(1 for s in self._versenkent.get(vers_kod, ()) if s[0] == strong_kod)

    def glosszak(self, strong_kod):
        """A szó angol tükörfordításai versenként ({vers kódja: (glossza, …)}); a láncbeli jelentés szűrőjéhez (a 9.
        szakasz LXX-alapvonala). Üres, ha a kiadásnak nincs ilyen oszlopa."""
        if strong_kod not in self._glosszak:
            ki = {}
            for vers, sorok in self._versenkent.items():
                for s in sorok:
                    if s[0] == strong_kod and s[4]:
                        ki.setdefault(vers, []).append(s[4])
            self._glosszak[strong_kod] = {v: tuple(g) for v, g in ki.items()}
        return self._glosszak[strong_kod]

    def tovek(self, versek, strong_kod):
        """A szó szótövei a megadott versekben (összevetési kulcsként)."""
        return {_heber_kulcs(s[3]) for vers in versek for s in self._versenkent.get(vers, ())
                if s[0] == strong_kod and s[3]}


def _szoveg_betolt(b, b_id):
    tabla = b._tabla(b_id, oszlopok=_TAHOT_OSZLOPOK)
    i, s, a, k = (tabla.oszlop(o) for o in _TAHOT_OSZLOPOK)
    t = tabla.oszlop(_SZOTO_OSZLOP) if tabla.van(_SZOTO_OSZLOP) else None
    g = tabla.oszlop(_GLOSSZA_OSZLOP) if tabla.van(_GLOSSZA_OSZLOP) else None
    versenkent = {}
    for sor in tabla.sorok:
        versenkent.setdefault(sor[i], []).append((sor[s], sor[a], sor[k], sor[t] if t is not None else '',
                                                   sor[g] if g is not None else ''))
    return _Szoveg(versenkent)


def b08_tahot(b):
    """B08 — a héber szöveg szavai versenként (a kulcs a Károli-vers; az összevont verseknél a közös kulcson
    mindkét héber vers szavai állnak)."""
    return b.egyszer('B08', lambda: _szoveg_betolt(b, 'B08'))


def b09_tagnt(b):
    """B09 — a görög szöveg szavai versenként."""
    return b.egyszer('B09', lambda: _szoveg_betolt(b, 'B09'))


def b12_kiejtes_tablak(b):
    """B12 — a magyaros kiejtés szabálytáblája és kivételtáblája: (görög szabályok, görög kivételek, héber
    kivételek)."""
    def betolt():
        szabaly_ut, kivetel_ut = b._utvonalak('B12')
        szabalyok = b._tabla('B12', utvonal=szabaly_ut, oszlopok=('sorszam', 'minta', 'csere'))
        kivetelek = b._tabla('B12', utvonal=kivetel_ut, oszlopok=('nyelv', 'alak', 'kiejtes'))
        rendezett = sorted(szabalyok.szotarak(), key=lambda r: int(r['sorszam']))
        return ([(r['minta'], r['csere']) for r in rendezett],
                {r['alak']: r['kiejtes'] for r in kivetelek.szotarak() if r['nyelv'] == 'gorog'},
                {r['alak']: r['kiejtes'] for r in kivetelek.szotarak() if r['nyelv'] == 'heber'})
    return b.egyszer('B12', betolt)


class Parositas:
    """A Károli–Strong párosítás (B54): a Károli-szó tokenjeihez kötött eredeti szavak versenként. A könyv fájlja
    az első kérdéskor töltődik be; a nem párosított könyv (nincs fájlja) kimondott hiány: üres válasz."""

    def __init__(self, b, konyv_utvonal):
        self._b, self._konyv_utvonal, self._konyvek, self._nyers = b, konyv_utvonal, {}, {}

    def parok(self, vers_kod):
        """A vers minden párja a tábla rendjében: [(a magyar szó, ahogy a táblában áll; a Strong-kód)]. Szűrő
        nincs: minden pár számít (GK-19). Üres, ha a kód nem egyetlen vers, vagy a könyv nincs párosítva."""
        m = _VERS_KONYV_RX.match(vers_kod)
        if not m:
            return ()
        self._konyv(m.group(1))
        return self._nyers[m.group(1)].get(vers_kod, ())

    def _konyv(self, konyv):
        if konyv not in self._konyvek:
            index = {}
            nyers = self._nyers.setdefault(konyv, {})
            utvonal = self._konyv_utvonal.get(konyv)
            if utvonal is not None:
                tabla = self._b._tabla('B54', utvonal=utvonal, oszlopok=_PAR_OSZLOPOK)
                v, hn, hu, er, szo, st = (tabla.oszlop(o) for o in _PAR_OSZLOPOK)
                for sor in tabla.sorok:
                    nyers.setdefault(sor[v], []).append((sor[hu], sor[st]))
                    if sor[er].isdigit() and sor[hn].isdigit():
                        index.setdefault(sor[v], []).append(
                            (int(sor[hn]), ''.join(_SZO_RX.findall(sor[hu].casefold())), int(sor[er]), sor[szo],
                             sor[st]))
            self._konyvek[konyv] = index
        return self._konyvek[konyv]

    def kotott(self, vers_kod, strong_kod, karoli_szo):
        """A Károli-szó tokenjeihez kötött eredeti szavak a versben: [(sorszám a versben, 1-től; az eredeti
        alak)], a sorszám rendjében. Üres, ha a szóhoz nincs pár.

        Ha a Károli-szó egyik szava többször áll a versben („nevét … az Úrnak nevét”), az a pár számít, amelynek
        a szomszédos szavai a Károli-szó többi szavával egyeznek (a Károli-szó összefüggő szókapcsolatként áll a
        versben); ha ilyen nincs, a szó minden párja."""
        m = _VERS_KONYV_RX.match(vers_kod)
        if not m:
            return []
        tokenek = _SZO_RX.findall(karoli_szo.casefold())
        sorok = self._konyv(m.group(1)).get(vers_kod, ())
        vers_szavai = {hn: hu for hn, hu, _n, _alak, _st in sorok}
        jeloltek = [(hn, hu, n, alak) for hn, hu, n, alak, st in sorok if st == strong_kod and hu in tokenek]

        def osszefuggo(hn, hu):
            return any(all(vers_szavai.get(hn - j + i, t) == t for i, t in enumerate(tokenek))
                       for j, token in enumerate(tokenek) if token == hu)

        szukitett = [j for j in jeloltek if osszefuggo(j[0], j[1])]
        return sorted({(n, alak) for _hn, _hu, n, alak in (szukitett or jeloltek)})


def parositas_konyvtara(b):
    """A párosítás könyvfájljainak könyvtára útvonal-értékként (a megjegyzésbe kerülő provenienciához)."""
    return b.utvonal_ertek('B54', b.jegyzek_sor('B54').utvonal.strip().rsplit('/', 1)[0])


def b54_karoli_parok(b):  # ok: DT868, #729
    """B54 — a Károli–Strong párosítás könyvenként (modell-kimenet, javaslat; minden pár használható, szűrő
    nélkül). A könyvet a fájl első adatsora nevezi meg, így a kódban fájlnév-képzés és könyvnév-alias nem áll."""
    def betolt():
        konyv_utvonal = {}
        for utvonal in b._utvonalak('B54'):
            for sor in b._fejsorok('B54', utvonal, 8):
                m = _VERS_KONYV_RX.match(sor.split('\t')[0]) if not sor.startswith('#') else None
                if m:
                    konyv_utvonal.setdefault(m.group(1), utvonal)
                    break
        return Parositas(b, konyv_utvonal)
    return b.egyszer('B54', betolt)


_ROVID_OSZLOP = 6
_ALAP_HOSSZ = 5


def b10_lemmak(b):
    """B10 — a szavak szótári alakja és átírása a két rövid szótárból (görög, héber): (pontos, alap, rövid). A
    `pontos` a szótár saját Strong-kulcsa (az első sor számít); az `alap` a betűutótag nélküli Strong-számra esik
    vissza (a szótár egy részt jelentésenként bont: `H2416a`, `H2416b`); a `rövid` a szótár egyszavas angol jelentése
    a betűutótag nélküli Strong-számra (csak a magyar rövid jelentés hiányának kimondásához: „fordításra vár”)."""
    def betolt():
        pontos, alap, rovid = {}, {}, {}
        for utvonal in b._utvonalak('B10'):
            for sor in b._szoveg('B10', utvonal=utvonal).split('\n'):
                mezok = sor.split('\t')
                if len(mezok) <= _ATIRAS_OSZLOP or not _STRONG_TOKEN_RX.match(mezok[0]):
                    continue
                ertek = (mezok[_LEMMA_OSZLOP], mezok[_ATIRAS_OSZLOP])
                pontos.setdefault(mezok[0], ertek)
                m = _ALAP_STRONG_RX.match(mezok[0])
                if m:
                    alap.setdefault(m.group(1), ertek)
                if len(mezok) > _ROVID_OSZLOP and mezok[_ROVID_OSZLOP].strip():
                    rovid.setdefault(mezok[0][:_ALAP_HOSSZ], mezok[_ROVID_OSZLOP].strip())
        return pontos, alap, rovid
    return b.egyszer('B10', betolt)


def heber_alsorok(b):
    """B10 — a héber rövid szótár alsorainak címszava: {alsor (`H7451C`): a címszó összevetési kulcsai}. Egy Strong-szám
    alatt több szó is állhat (H7451: רַע melléknév és רָעָה főnév); a kulcs a B15 `entry_id` mezőjével azonos."""
    def betolt():
        ki = {}
        for utvonal in b._utvonalak('B10'):
            for sor in b._szoveg('B10', utvonal=utvonal).split('\n'):
                mezok = sor.split('\t')
                if len(mezok) <= _ATIRAS_OSZLOP or not _STRONG_TOKEN_RX.match(mezok[0]) \
                        or not mezok[0].startswith(_HEBER_ELOTAG) or not mezok[_ALSOR_OSZLOP].split():
                    continue
                ki.setdefault(mezok[_ALSOR_OSZLOP].split()[0], _cimszo_kulcsok(mezok[_LEMMA_OSZLOP]))
        return ki
    return b.egyszer('heber_alsorok', betolt)


def _cimszo_kulcsok(lemma):
    return frozenset(_heber_kulcs(x.strip()) for x in lemma.split(_LEMMA_VALASZTO) if x.strip())


def heber_pontozott(alak):
    """Pontozott-e a héber alak (van-e magánhangzó-, sevá- vagy dágespont): a pontozatlan alakra nincs gépi kiejtés.
    A kiejtés egy útja (GK-13): a kiejtés-modult csak ez a modul hívja."""
    return heber_kiejtes.pontozott(alak)


def b13_heber_gepi(b):
    """B13 — a pontozott héber alak gépi kiejtése (szabálymodul, nem adatfájl). A visszaadott függvény:
    (teljes alak, előtag betűszáma, makkef) → kiejtés, pontozatlan alakra üres."""
    b._naploz_modul('B13')
    return heber_kiejtes.kiejt


class Kiejtes:
    """A kiejtés-szolgáltatás: egy vers egy szavának ragozott alakja és kiejtése."""

    def __init__(self, b):
        self._b = b
        self._tahot = b08_tahot(b)
        self._tagnt = b09_tagnt(b)
        self._szabalyok, self._gorog_kivetelek, self._heber_kivetelek = b12_kiejtes_tablak(b)
        self._heber_gepi = b13_heber_gepi(b)
        self._parok = b54_karoli_parok(b)

    def token_szam(self, vers, strong):
        """Hányszor áll a Strong-szám a versben: héber szónál a TAHOT, görögnél a TAGNT szerint."""
        szoveg = self._tahot if strong.kod.startswith(_HEBER_ELOTAG) else self._tagnt
        return szoveg.token_szam(vers.kod, strong.kod)

    def _kotott_hely(self, sorok, vers, strong, karoli_szo):
        """A Károli-szóhoz a párosításban kötött előfordulás helye a vers sorai között; None, ha nincs ilyen.
        A pár sorszáma akkor érvényes, ha azon a helyen ez a Strong-szám és a pár eredeti alakja áll."""
        if karoli_szo is None:
            return None
        for n, alak in self._parok.kotott(vers.kod, strong.kod, karoli_szo.ertek):
            if 0 < n <= len(sorok) and sorok[n - 1][0] == strong.kod and sorok[n - 1][1] == alak:
                return n - 1
        return None

    def ragozott(self, versek, strong, karoli_szo=None, utolso=False, kozel=()):
        """A szó alakja és kiejtése a megadott verseken (T4): az az előfordulás, amelyhez a `karoli_szo` a
        párosításban kötődik (a versek rendjében az első ilyen); párosítás híján az első előfordulás az első
        olyan versben, amelyben a szó áll (`utolso`: a vers utolsó előfordulása, a régi `kiejtes_ehhez` szabálya
        az 5. szakaszban). `kozel` (Strong-számok, a motívum többi szava): ha a szó a versben többször áll, és
        ezek közül valamelyik is áll benne, az ehhez legközelebbi előfordulás a motívum szava (egyenlő távolságnál
        az `utolso` szerinti: a két formulás vers, 1Móz 4:26 és 1Kir 18:24, így a régi választásnál marad), nem a
        távoli (F241-KI16.6 LXX-TOKEN: Jóel 2:32 „יִקְרָא בְּשֵׁם”, nem a vers végi „קֹרֵא”). None, ha a szó egyik
        versben sem áll."""
        heber = strong.kod.startswith(_HEBER_ELOTAG)
        szoveg = self._tahot if heber else self._tagnt
        valasztott = self._elofordulas(szoveg, versek, strong, karoli_szo, utolso, kozel)
        for vers, i in ((valasztott,) if valasztott is not None else ()):
            sorok = szoveg.sorok(vers.kod)
            if not heber:
                alak = _ZARO_IRASJEL_RX.sub('', sorok[i][1])
                kiejtes = kiejtes_modul.atir(sorok[i][2], self._szabalyok, self._gorog_kivetelek)
                return Szo(strong, self._b.forrasszoveg('B09', 'ragozott_alak', alak, vers),
                           self._b.forrasszoveg('B12', 'kiejtes', kiejtes, vers) if kiejtes else None)
            szotarak = [{'Strong-szám': s[0], 'Ragozott alak': s[1], 'Kiejtés': s[2]} for s in sorok]
            teljes, elotag, makkef = heber_kiejtes.teljes_szo(szotarak, i)
            gepi = self._heber_gepi(teljes, elotag, makkef)
            if not gepi:
                raise BemenetHiba('B13: a(z) %s %s pontozatlan alak; a szótári alak kiejtése (B10) a 4. szakasz '
                                  'szeletével készül el' % (vers.kod, strong.kod))
            return Szo(strong, self._b.forrasszoveg('B08', 'ragozott_alak', _ZARO_IRASJEL_RX.sub('', teljes), vers),
                       self._b.forrasszoveg('B13', 'kiejtes', gepi, vers))
        return None

    def elofordulas_sorszam(self, versek, vers, strong, karoli_szo=None):
        """(hányadik, hányból) a `ragozott` választotta előfordulás a szó versbeli előfordulásai között, a megadott versen;
        None, ha a szó a versben legfeljebb egyszer áll, vagy több vers közül a kiírt alak másik versé (akkor ezen a
        versen nem tudni, melyik előfordulás a motívum szava)."""
        szoveg = self._tahot if strong.kod.startswith(_HEBER_ELOTAG) else self._tagnt
        helyek = [k for k, s in enumerate(szoveg.sorok(vers.kod)) if s[0] == strong.kod]
        if len(helyek) < 2:
            return None
        valasztott = self._elofordulas(szoveg, versek, strong, karoli_szo, False, ())
        if valasztott is None or valasztott[0] != vers:
            return None
        return helyek.index(valasztott[1]), len(helyek)

    def _elofordulas(self, szoveg, versek, strong, karoli_szo, utolso, kozel):
        """A `ragozott` választása: (a vers, a szó helye a vers sorai között), vagy None."""
        valasztott = None
        for vers in versek:
            sorok = szoveg.sorok(vers.kod)
            kotott = self._kotott_hely(sorok, vers, strong, karoli_szo)
            if kotott is not None:
                valasztott = (vers, kotott)
                break
            helyek = [k for k, s in enumerate(sorok) if s[0] == strong.kod]
            if helyek and valasztott is None:
                tars = [k for k, s in enumerate(sorok) if s[0] in kozel] if len(helyek) > 1 and kozel else []
                if tars:
                    valasztott = (vers, min(helyek, key=lambda k: (min(abs(k - t) for t in tars), -k if utolso else k)))
                else:
                    valasztott = (vers, helyek[-1] if utolso else helyek[0])
        return valasztott


    def _valtozat(self, strong, versek, pontos):
        """A betű nélküli héber Strong-szám szótári változata (`H2403a` / `H2403b`), amely a megadott versekben
        ténylegesen áll: a versek szótöve a változatok lemmájával összevetve. Pontosan egy egyező változatnál annak
        a sora; különben None (az alapalak áll)."""
        valtozatok = sorted(k for k in pontos if len(k) == len(strong.kod) + 1 and k.startswith(strong.kod)
                            and k[-1].isalpha())
        if len(valtozatok) < 2 or not versek:
            return None
        tovek = self._tahot.tovek([v.kod for v in versek], strong.kod)
        talalt = [k for k in valtozatok
                  if any(_heber_kulcs(x.strip()) in tovek for x in pontos[k][0].split(_LEMMA_VALASZTO))]
        return pontos[talalt[0]] if len(talalt) == 1 else None

    def cimszo_alsor(self, strong, versek, alsorok, fo):
        """Annak a szótári alsornak az azonosítója, amelynek a rövid jelentése a kiírt címszó (`szotari`) mellé való
        (H7451, F241-KI25.1). Az `alsorok` a szó alsorai a szótár rendjében, a `fo` a tábla fő sora. Ha a fő sor másik
        szóé, mint a kiírt címszó (H7451: a cím רַע, a fő sor a רָעָה), a kiírt címszó első alsora áll, feltéve hogy a
        megadott versekben ez a szó legalább annyiszor szerepel, mint a fő soré; különben a fő sor marad (a H7497
        verseiben a רְפָאִים a gyakoribb)."""
        szo = self.szotari(strong, versek)
        if szo is None or not versek:
            return fo
        cimszavak = heber_alsorok(self._b)
        kiirt, foe = _cimszo_kulcsok(szo.alak.ertek), cimszavak.get(fo, frozenset())
        if kiirt & foe:
            return fo
        sajat = next((a for a in alsorok if kiirt & cimszavak.get(a, frozenset())), None)
        tovek = [_heber_kulcs(s[3]) for kod in dict.fromkeys(v.kod for v in versek)
                 for s in self._tahot.sorok(kod) if s[0] == strong.kod]
        db = sum(1 for t in tovek if t in kiirt)
        return sajat if sajat is not None and db and db >= sum(1 for t in tovek if t in foe) else fo

    def szotari(self, strong, versek=()):
        """A szó szótári alakja (lemma) és kiejtése; None, ha a szótárban nincs ilyen szó. A kiejtés None, ha
        sem jóváhagyott, sem gépi kiejtés nincs (pontozatlan héber lemma): kimondott hiány. A `versek` a motívum
        versei: ha a szótár a szót több változatban adja, az áll, amelyik ezekben a versekben szerepel (GK-13)."""
        pontos, alap, _rovid = b10_lemmak(self._b)
        nyers = (self._valtozat(strong, versek, pontos) if strong.kod.startswith(_HEBER_ELOTAG) else None) \
            or pontos.get(strong.kod) or alap.get(strong.kod)
        if not nyers:
            return None
        lemma, atiras = nyers
        if not strong.kod.startswith(_HEBER_ELOTAG):
            forras, szoveg = 'B12', kiejtes_modul.atir(atiras, self._szabalyok, self._gorog_kivetelek)
        else:
            forras = 'B12'
            szoveg = (self._heber_kivetelek.get(unicodedata.normalize('NFC', lemma))
                      or self._heber_kivetelek.get(atiras))
            if not szoveg:
                forras, szoveg = 'B13', self._heber_gepi(lemma.split(_LEMMA_VALASZTO)[0].strip(), 0, False)
        return Szo(strong, self._b.forrasszoveg('B10', 'lemma', lemma, strong),
                   self._b.forrasszoveg(forras, 'kiejtes', szoveg, strong) if szoveg else None)


    def gorog_tovek(self, strong):
        """A görög szó tövei a szócsalád megállapításához (összevetési kulcsok): a szótári alak ékezetek nélkül, az
        igekötők leválasztásával, a tő elejével. None, ha a szó nincs a szótárban."""
        nyers = b10_lemmak(self._b)
        sor = nyers[0].get(strong.kod) or nyers[1].get(strong.kod)
        if not sor:
            return None
        return gorog_alak_tovek(sor[0])

    def gorog_gepi(self, alak):
        """Egy görög alak (idézet) gépi átírásának magyaros alakja (a régi `gorog_magyaros(gepi_atiras(…))`), idézhető
        forrásszövegként; None: nincs."""
        gepi = kiejtes_modul.atir(gorog_gepi_atiras(alak.ertek), self._szabalyok, self._gorog_kivetelek)
        return self._b.forrasszoveg('B12', 'kiejtes', gepi, alak.ertek) if gepi else None

    def lemmak(self):
        """A rövid szótárak szavai a szótár saját Strong-kulcsán: {Strong kódja: (lemma, átírás)}."""
        return b10_lemmak(self._b)[0]

    def alak_kiejtes(self, strong, alak, versek=()):
        """Egy forrásban kiírt szóalak kiejtése (a kétnyelvű szótár megfelelő-listájához): ha az alak a szó szótári
        alakja (héberül: ugyanaz a szó, legfeljebb más pontírással), a szótári alak kiejtése; ha más héber alak, annak
        jóváhagyott vagy gépi kiejtése; ha más görög alak, a kiírt alak gépi átírásának magyaros alakja. None: nincs
        kiejtés (kimondott hiány)."""
        szotari = self.szotari(strong, versek)
        if szotari is None:
            return None
        lemma = szotari.alak.ertek
        if not strong.kod.startswith(_HEBER_ELOTAG):
            if unicodedata.normalize('NFC', lemma) != unicodedata.normalize('NFC', alak.ertek):
                gepi = kiejtes_modul.atir(gorog_gepi_atiras(alak.ertek), self._szabalyok, self._gorog_kivetelek)
                return self._b.forrasszoveg('B12', 'kiejtes', gepi, strong) if gepi else None
            return szotari.kiejtes
        elso = lemma.split(_LEMMA_VALASZTO)[0]
        if (_heber_alap(elso) != _heber_alap(alak.ertek)
                and self._heber_gepi(alak.ertek, 0, False) != self._heber_gepi(elso, 0, False)):
            jovahagyott = self._heber_kivetelek.get(unicodedata.normalize('NFC', alak.ertek))
            if jovahagyott:
                return self._b.forrasszoveg('B12', 'kiejtes', jovahagyott, strong)
            gepi = self._heber_gepi(alak.ertek, 0, False)
            if gepi:
                return self._b.forrasszoveg('B13', 'kiejtes', gepi, strong)
        return szotari.kiejtes


    # --- a szövegben álló szó kiejtése (a 4.2 kártya kiejtés-pótlása; a régi `kiejtes_szoveg.heber_kiejtes`) ---------
    def _jovahagyott_szovegszo(self):  # ok: NINCS
        if not hasattr(self, '_jovahagyott'):
            d = {kiejtes_szoveg.heber_kulcs(alak): k for alak, k in self._heber_kivetelek.items()
                 if re.search(kiejtes_szoveg.HEBER, alak)}
            step = {alak: k for alak, k in self._heber_kivetelek.items() if not re.search(kiejtes_szoveg.HEBER, alak)}
            if step:
                for strong_kod, (lemma, atiras) in b10_lemmak(self._b)[0].items():
                    if strong_kod.startswith(_HEBER_ELOTAG) and atiras in step:
                        d.setdefault(kiejtes_szoveg.heber_kulcs(lemma), step[atiras])
            vaz = {}
            for k, v in d.items():
                vaz.setdefault(''.join(c for c in k if 'א' <= c <= 'ת'), set()).add(v)
            self._jovahagyott = (d, vaz)
        return self._jovahagyott

    def szoveg_heber_kiejtes(self, szo):
        """Egy szövegben álló héber szó vagy szókapcsolat kiejtése: a jóváhagyott alak (szavanként, egyjegyű
        előtaggal is), híján a mássalhangzó-váz egyértelmű jóváhagyott alakja, híján a pontozott szó gépi kiejtése;
        None, ha egyik sincs. Forrásszövegként (B12, illetve B13)."""
        jo, vaz = self._jovahagyott_szovegszo()
        ki, elo, gepi = [], '', False
        szavak = kiejtes_szoveg.SZO_ELVALASZTO.split(szo)
        for wi, w in enumerate(szavak):
            k = kiejtes_szoveg.heber_kulcs(w)
            m0 = kiejtes_szoveg.ELOTAG_RE.match(k)
            if m0 and m0.end() == len(k) and wi < len(szavak) - 1:
                elo = kiejtes_szoveg.elotag_kiejtes(m0)
                continue
            if k in jo:
                ki.append(elo + jo[k])
                elo = ''
                continue
            m = kiejtes_szoveg.ELOTAG_RE.match(k)
            if m and k[m.end():] in jo:
                ki.append(kiejtes_szoveg.elotag_kiejtes(m) + jo[k[m.end():]])
                continue
            massalhangzok = ''.join(c for c in k if 'א' <= c <= 'ת')
            if massalhangzok == k and len(vaz.get(k, ())) == 1:
                ki.append(next(iter(vaz[k])))
                continue
            g = self._heber_gepi(w, 0, False)
            if g:
                ki.append(elo + g)
                elo, gepi = '', True
                continue
            return None
        return self._b.forrasszoveg('B13' if gepi else 'B12', 'kiejtes', ' '.join(ki), szo)

    def szoveg_kartya_kiejtes_gorog(self, szo):
        """A görög (Thayer-) kártya kiejtés-pótlásának kiejtője: a szövegben álló héber szó a héber kiejtővel, a többi a
        görög kiejtővel (F291, HF56, I:555: a görög átíró a héber betűket változatlanul adta vissza, így a lapon
        „פ עַל פ (פ על פ)”, „שֵׁם נִקְרָא (שם נקרא)” állt)."""
        if re.match(kiejtes_szoveg.HEBER, szo):
            return self.szoveg_heber_kiejtes(szo)
        return self.szoveg_gorog_kiejtes(szo)

    def szoveg_gorog_kiejtes(self, szo):
        """Egy szövegben álló görög szó vagy szókapcsolat kiejtése szavanként (a régi `kiejtes_szoveg.gorog_kiejtes`): ha
        a szó a rövid szótár vagy a kétnyelvű szótár címszava (egyetlen Strong-számmal, és a kiírt alak maga a lemma),
        a lemma kiejtése; különben a kiírt alak gépi átírásának magyaros alakja."""
        from lapgen.bemenet.szotari import lemma_strong_index
        index = lemma_strong_index(self._b, self.lemmak())
        ki = []
        for w in szo.split():
            nfc = unicodedata.normalize('NFC', w)
            strongok = [x for x in index.get(nfc, ()) if x.startswith('G')]
            szotari = self.szotari(Strong(strongok[0])) if len(strongok) == 1 else None
            if szotari is not None and unicodedata.normalize('NFC', szotari.alak.ertek) != nfc:
                szotari = None
            if szotari is not None and szotari.kiejtes is not None:
                ki.append(szotari.kiejtes.ertek)
            else:
                ki.append(kiejtes_modul.atir(gorog_gepi_atiras(w), self._szabalyok, self._gorog_kivetelek))
        return self._b.forrasszoveg('B12', 'kiejtes', ' '.join(ki), szo)

_SPIRITUS_ASPER = '\u0314'
_ELSO_BETU_RX = re.compile(r'[^\W\d_]([\u0300-\u036f]*)')


def gorog_alak_tovek(alak):
    """Egy görög szóalak tövei (összevetési kulcsok): ékezetek nélkül, az igekötők leválasztásával, a tő elejével."""
    alap = ''.join(c for c in unicodedata.normalize('NFD', alak.lower()) if not unicodedata.combining(c))
    tovek, varolista = set(), [alap]
    while varolista:
        x = varolista.pop()
        gyerek = [x[len(e):] for e in konfig.GOROG_ELOTAGOK
                  if x.startswith(e) and len(x) > len(e) + konfig.GOROG_ELOTAG_MARADEK]
        if gyerek:
            varolista.extend(gyerek)   # az előtagos alak eleje nem tő: csak az előtag nélküli alaké
        else:
            tovek.add(x[:konfig.GOROG_TO_HOSSZ])
    return frozenset(tovek)


def gorog_gepi_atiras(szo):  # ok: DT426
    """A görög szó determinisztikus, betűnkénti latin átírása (a szótár átírása híján): ékezetek nélkül, a
    kettőshangzó υ-ja „u”, a szókezdő erős hehezet „h” (a kezdő ρ kivételével). A betűtábla: `konfig`."""
    nfd = unicodedata.normalize('NFD', szo)
    alap = ''.join(c for c in nfd if unicodedata.category(c) != 'Mn').lower()
    atirt = ''.join('u' if ch == 'υ' and i and alap[i - 1] in konfig.GOROG_KETTOSHANGZO_ELOTAG
                    else konfig.GOROG_BETU_ATIRAS.get(ch, ch) for i, ch in enumerate(alap))
    elso = _ELSO_BETU_RX.match(nfd)
    if elso and _SPIRITUS_ASPER in elso.group(1) and alap[:1] != 'ρ':
        return 'h' + atirt
    return atirt


def _heber_alap(alak):
    """A héber alak összevetési kulcsa: a kantillációs jelek és a meteg nélkül, a magánhangzójelekkel."""
    return unicodedata.normalize('NFC', heber_kiejtes.tisztit(alak).replace(heber_kiejtes.METEG, '').strip())


def kiejtes(b):
    """A kiejtés-szolgáltatás a munkamenethez."""
    return b.egyszer('kiejtes', lambda: Kiejtes(b))


# --- kiejtés-pótlás a kész lap sorában (a régi `kiejtes_szoveg.potol`; a 4.2 kártya használja) ---------------------
def _szo_kulcs(szo):
    return kiejtes_szoveg.heber_kulcs(szo) if re.match(kiejtes_szoveg.HEBER, szo) else kiejtes_szoveg.alap(szo)


def latott_kulcsok(szoveg, latott):
    """A szöveg héber és görög szavainak kulcsai a látott szavak közé."""
    for m in kiejtes_szoveg.SZO.finditer(szoveg):
        szo = m.group(0)
        latott.add(_szo_kulcs(szo))
        if re.match(kiejtes_szoveg.HEBER, szo):
            latott.update(kiejtes_szoveg.heber_kulcs(w) for w in kiejtes_szoveg.SZO_ELVALASZTO.split(szo))


def potlas_helyek(sor, kovetkezo, latott, kiejto):
    """[(pozíció, kiejtés)]: a sorban a szakaszban először álló szók után, ha nincs mellettük kiejtés (a régi szabály:
    a szó utáni zárójeles latin betű, sorvégen a következő sor eleje). A látott szavak halmaza frissül."""
    ki = []
    for m in kiejtes_szoveg.SZO.finditer(sor):
        szo = m.group(0)
        kulcs = _szo_kulcs(szo)
        kell = kulcs not in latott
        latott.add(kulcs)
        if re.match(kiejtes_szoveg.HEBER, szo):
            latott.update(kiejtes_szoveg.heber_kulcs(w) for w in kiejtes_szoveg.SZO_ELVALASZTO.split(szo))
        utana = sor[m.end():]
        if not utana.strip():
            utana = kovetkezo or ''
        if not kell or kiejtes_szoveg.KIEJTES_UTAN.match(utana):
            continue
        jav = kiejto(szo)
        if jav is not None and jav.ertek:
            ki.append((m.end() + len(kiejtes_szoveg.TOLDALEK.match(sor, m.end()).group(0)), jav))
    return ki
