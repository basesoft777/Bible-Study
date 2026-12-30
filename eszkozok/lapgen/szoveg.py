"""lapgen.szoveg — a lap szövegének típusai (alapszabály: DT823).

A látható szöveg külön típus (`Lathato`), pontosan három konstruktorral:

    proza(kezi)                  a kézi forrás egy rése vagy prózamezője, változatlanul
    sablon(sor, **parameterek)   a sablontábla egy sora; a paraméter típusa kötött, nyers `str` nem lehet
    idezet(forrasszoveg)         bibliavers vagy szótárszöveg a bemeneti rétegből; a forrást és a helyet
                                 maga az érték hordozza, így a kettő nem térhet el egymástól

A `Lathato` nem `str`: nincs rajta `replace`, szeletelés, formázás, és `str()`-rel sem alakítható
szöveggé. Szöveg csak a `kiiras()` függvénnyel lesz belőle, amelyet a megjelenítő író modulja hív.

A proveniencia külön típus (`Proveniencia`): a megjelenítő csak HTML-megjegyzésbe és a Kolofonba írja.

A bemeneti rétegből érkező nyers szöveg négyféle burkolóban jön, és a burkoló dönti el, mi lehet belőle:

    Kezi           kézzel írt próza            → proza()
    Forrasszoveg   idézhető forrásszöveg       → idezet()
    Belso          belső szabad szöveg         → csak Proveniencia
    Kulcs          belső azonosító, állapot    → névtábla (Nev) vagy Proveniencia
    Utvonal        fájlútvonal                 → csak Proveniencia

A festékpróba (`festek.py`) a burkolók szöveges alakját jelzőszóval látja el; a jelzőszó a kész lapon
megmutatja, ha egy belső mező a látható szövegbe szivárgott.
"""
import contextlib
import datetime
import enum
import os
import re
import sys

# ---------------------------------------------------------------------------
# Hibák
# ---------------------------------------------------------------------------


class SzovegHiba(TypeError):
    """A látható szöveg szabályának megsértése (rossz típusú paraméter, tiltott átalakítás)."""


class SablonHiba(ValueError):
    """Hibás sablonsor vagy hibás sablonhívás (hiányzó, fölös vagy rossz típusú paraméter)."""


class MondatHiany(SablonHiba):
    """BUKÁS: a bemenet besorolta az esetet, de a lapra kerülő mondatának nincs jóváhagyott sablonsora (DT1028: az új
    mondatot a szerkesztő hagyja jóvá). A lap nem találgat és nem íródik ki."""


# ---------------------------------------------------------------------------
# Nyilvános azonosítók: megjeleníthetők, mert szigorú alakjuk miatt szabad szöveget nem hordozhatnak
# ---------------------------------------------------------------------------

_STRONG_RX = re.compile(r'^[HG]\d{4,5}[a-z]?$')
_MOTIVUM_RX = re.compile(r'^[A-Z]+-\d{3}$')
_HORGONY_RX = re.compile(r'^[0-9a-zà-ÿőű_-]+$')
_HORGONY_TISZTIT_RX = re.compile(r'[^0-9A-Za-zÀ-ÿ]+')
_IGEHELY_RX = re.compile(
    r'^(?P<konyv>[1-5]?[A-ZÁÉÍÓÖŐÚÜŰ][A-Za-záéíóöőúüűÁÉÍÓÖŐÚÜŰ]*) '
    r'(?P<fejezet>\d+):(?P<vers>\d+)(?P<tobbi>(?:[-,]\d+(?::\d+)?)*)$')


class _Azonosito:
    """Közös ős: változtathatatlan, érték szerint egyenlő, szöveggé csak a konstruktorok alakítják."""
    __slots__ = ('_ertek',)
    _RX = None
    _NEV = 'azonosító'

    def __init__(self, ertek):
        if not isinstance(ertek, str) or not self._RX.match(ertek):
            raise SzovegHiba('érvénytelen %s: %r' % (self._NEV, ertek))
        object.__setattr__(self, '_ertek', ertek)

    def __setattr__(self, nev, ertek):
        raise AttributeError('változtathatatlan')

    def __eq__(self, masik):
        return type(masik) is type(self) and masik._ertek == self._ertek

    def __hash__(self):
        return hash((type(self).__name__, self._ertek))

    def __lt__(self, masik):
        return self._ertek < masik._ertek

    def __repr__(self):
        return '%s(%r)' % (type(self).__name__, self._ertek)

    def __str__(self):
        raise SzovegHiba('%s nem alakítható közvetlenül szöveggé; sablonparaméterként add át' % type(self).__name__)

    __format__ = None

    @property
    def kod(self):
        """Az azonosító nyers alakja, keresési kulcsnak és útvonalnak (nem látható szövegnek)."""
        return self._ertek


class Strong(_Azonosito):
    __slots__ = ()
    _RX = _STRONG_RX
    _NEV = 'Strong-szám'

    @property
    def heber(self):
        return self._ertek.startswith('H')


class MotivumId(_Azonosito):
    __slots__ = ()
    _RX = _MOTIVUM_RX
    _NEV = 'motívumazonosító'


class Horgony(_Azonosito):
    """Lapon belüli horgony azonosítója (a `#` nélkül); a szakaszmodell és az igehely-horgony adja."""
    __slots__ = ()
    _RX = _HORGONY_RX
    _NEV = 'horgony'


class Igehely(_Azonosito):
    """Igehely a Károli-alakban (`1Móz 3:14`, `Gal 3:13-14`). A könyvnév érvényességét a bemeneti réteg
    ellenőrzi a normalizáló táblán; itt csak az alak kötött."""
    __slots__ = ('_konyv', '_fejezet', '_vers')
    _RX = _IGEHELY_RX
    _NEV = 'igehely'

    def __init__(self, ertek):
        _Azonosito.__init__(self, ertek)
        m = _IGEHELY_RX.match(ertek)
        object.__setattr__(self, '_konyv', m.group('konyv'))
        object.__setattr__(self, '_fejezet', int(m.group('fejezet')))
        object.__setattr__(self, '_vers', int(m.group('vers')))

    @property
    def konyv(self):
        return self._konyv

    @property
    def fejezet(self):
        return self._fejezet

    @property
    def vers(self):
        return self._vers

    def horgony(self):
        """Az igehely lapon belüli horgonya (`ige-1móz-3-14`): a 2.1 pont célpontja."""
        return Horgony('ige-' + _HORGONY_TISZTIT_RX.sub('-', self._ertek).strip('-').lower())


# ---------------------------------------------------------------------------
# A bemeneti réteg burkolói (csak a `bemenet/` hozza létre őket; a statikus teszt őrzi)
# ---------------------------------------------------------------------------

FESTEK_ELOTAG = 'ZZQ'
FESTEK_UTOTAG = 'ZZ'


class _Nyers:
    """Bemeneti szöveg burkolója. Az `ertek` a számításé (összevetés, keresés); a `szoveg` az, ami a
    lapra vagy megjegyzésbe kerülhet, és festett futásban a jelzőszót is hordozza."""
    __slots__ = ('_ertek', '_mezo', '_jel')
    _JEL_ELOL = True

    def __init__(self, ertek, mezo, jel=''):
        if not isinstance(ertek, str):
            raise SzovegHiba('a burkoló értéke szöveg legyen: %r' % (ertek,))
        object.__setattr__(self, '_ertek', ertek)
        object.__setattr__(self, '_mezo', mezo)
        object.__setattr__(self, '_jel', jel)

    def __setattr__(self, nev, ertek):
        raise AttributeError('változtathatatlan')

    @property
    def ertek(self):
        return self._ertek

    @property
    def mezo(self):
        return self._mezo

    @property
    def szoveg(self):
        if not self._jel:
            return self._ertek
        if self._JEL_ELOL:
            return self._jel + self._ertek
        return self._ertek + ' ' + self._jel if self._ertek else self._jel

    def __bool__(self):
        return bool(self._ertek)

    def __eq__(self, masik):
        return type(masik) is type(self) and masik._ertek == self._ertek

    def __hash__(self):
        return hash((type(self).__name__, self._ertek))

    def __repr__(self):
        return '%s(%r, mezo=%r)' % (type(self).__name__, self._ertek, self._mezo)

    def __str__(self):
        raise SzovegHiba('%s nem alakítható közvetlenül szöveggé' % type(self).__name__)

    __format__ = None


class Kezi(_Nyers):
    """Kézzel írt próza: a forrásfájl egy rése vagy egy adattábla prózamezője."""
    __slots__ = ()
    _JEL_ELOL = False


class Forrasszoveg(_Nyers):
    """Idézhető forrásszöveg (bibliavers, szótárszöveg, átírás). A `forras` a bemenet B-azonosítója,
    a `hely` az idézet helye (igehely, Strong-szám vagy sorkulcs)."""
    __slots__ = ('_forras', '_hely')
    _JEL_ELOL = False

    def __init__(self, ertek, mezo, forras, hely, jel=''):
        _Nyers.__init__(self, ertek, mezo, jel)
        object.__setattr__(self, '_forras', forras)
        object.__setattr__(self, '_hely', hely)

    @property
    def forras(self):
        return self._forras

    @property
    def hely(self):
        return self._hely


class Belso(_Nyers):
    """Belső szabad szöveg (indoklás, megjegyzés, keresési napló): látható szöveg nem lehet belőle."""
    __slots__ = ()


class Kulcs(_Nyers):
    """Belső azonosító vagy állapotérték. Olvasói neve a névtáblából jön."""
    __slots__ = ()


class Utvonal(_Nyers):
    """Repó-relatív fájlútvonal: csak proveniencia lehet belőle."""
    __slots__ = ()


# ---------------------------------------------------------------------------
# Pontjel
# ---------------------------------------------------------------------------


class Pontjel(int):
    """Egy alpont lapon álló száma nyelvi betűjellel (F241-KI16): `Pontjel(3, 'G')` egész szám (3: rendezhető, `szam`
    paraméterként átadható), és a lapra „G3” alakban kerül. Két Pontjel egyenlősége a betűt is nézi (G1 != H1);
    sima egész számmal az egész-egyenlőség marad."""
    # __slots__ nem lehet: az int-leszármazott nem támogatja a nemüres __slots__-ot

    def __new__(cls, sorszam, betu):
        pont = int.__new__(cls, sorszam)
        pont.betu = betu
        return pont

    def __getnewargs__(self):
        return int(self), self.betu

    def __eq__(self, masik):
        if isinstance(masik, Pontjel):
            return int(self) == int(masik) and self.betu == masik.betu
        return int.__eq__(self, masik)

    def __ne__(self, masik):
        egyenlo = self.__eq__(masik)
        return egyenlo if egyenlo is NotImplemented else not egyenlo

    __hash__ = int.__hash__   # Pontjelek hash-e az egészé: az egyenlő Pontjelek hash-e egyezik, az eltérőké ütközhet

    @property
    def jel(self):
        return '%s%d' % (self.betu, int(self))


# ---------------------------------------------------------------------------
# Névtábla-elem
# ---------------------------------------------------------------------------


class Nev:
    """A névtábla egy sora: egy belső kulcs olvasói neve. Csak a névtábla betöltője hozza létre."""
    __slots__ = ('_tipus', '_kulcs', '_nev')

    def __init__(self, tipus, kulcs, olvasoi_nev):
        object.__setattr__(self, '_tipus', tipus)
        object.__setattr__(self, '_kulcs', kulcs)
        object.__setattr__(self, '_nev', olvasoi_nev)

    def __setattr__(self, nev, ertek):
        raise AttributeError('változtathatatlan')

    @property
    def tipus(self):
        return self._tipus

    @property
    def kulcs(self):
        return self._kulcs

    def __eq__(self, masik):
        return isinstance(masik, Nev) and (masik._tipus, masik._kulcs) == (self._tipus, self._kulcs)

    def __hash__(self):
        return hash((self._tipus, self._kulcs))

    def __repr__(self):
        return 'Nev(%r, %r)' % (self._tipus, self._kulcs)

    def __str__(self):
        raise SzovegHiba('a Nev nem alakítható közvetlenül szöveggé; sablonparaméterként add át')

    __format__ = None


# ---------------------------------------------------------------------------
# A látható szöveg
# ---------------------------------------------------------------------------


class Fajta(enum.Enum):
    PROZA = 'proza'
    SABLON = 'sablon'
    IDEZET = 'idezet'
    HORGONY = 'horgony'   # link célja vagy horgony azonosítója a sablonmondatban: szerkezeti azonosító, nem olvasott szöveg


_ENGEDELY = object()


class Hivas:
    """Egy szövegdarab forrásának nyoma (F266, a #241 Z17 lépése): melyik sablonkulcs (vagy kézi próza, idézet) adta,
    milyen paraméterértékekkel, melyik függvény hívta. A lap szövegét nem befolyásolja: a `Lathato` egyenlősége és
    hash-e nem veszi figyelembe.

    `ertekek`: (név, típus, kiírt szöveg, osztály) a sablon paramétereinek sorrendjében; az osztály szám- és
    tizedes típusnál, valamint listánál `0` / `1` / `tobb` (negatív számnál `neg`), másnál üres.
    `hivo`: `<modul a lapgen alatt, .py nélkül>:<függvény>`. `mashol`: `horgony`, ha a szöveget `cim_horgony()`
    dolgozta fel, `prov`, ha `_prov_resz()` (nem látható szövegként használták)."""
    __slots__ = ('kulcs', 'fajta', 'ertekek', 'hivo', 'mashol')

    def __init__(self, kulcs, fajta, ertekek, hivo):
        self.kulcs, self.fajta, self.ertekek, self.hivo = kulcs, fajta, ertekek, hivo
        self.mashol = set()

    def __repr__(self):
        return '<Hivas %s (%s) %s>' % (self.kulcs, self.fajta, self.hivo)


_GYUJTOK = []   # a nyom_gyujtes() aktív listái; a legbelsőbe regisztrál a hívás


@contextlib.contextmanager
def nyom_gyujtes():
    """Amíg aktív, a `sablon()`, `proza()` és `idezet()` által létrehozott minden `Hivas` bekerül a visszaadott
    listába (beágyazott gyűjtésnél a legbelsőbe)."""
    lista = []
    _GYUJTOK.append(lista)
    try:
        yield lista
    finally:
        _GYUJTOK.pop()


_LAPGEN_UT = os.path.dirname(os.path.abspath(__file__))
_KIHAGYOTT = {os.path.abspath(__file__), os.path.join(_LAPGEN_UT, 'bemenet', 'nyelv.py')}
_FAJL_REL = {}   # co_filename -> a modul rövid útja a lapgen alatt (None: a hívó keretek közül kihagyott)


def _hivo():
    """A `sablon()`/`proza()`/`idezet()` első hívó kerete, amely nem a `szoveg.py` és nem a `bemenet/nyelv.py`."""
    keret = sys._getframe(2)
    while keret is not None:
        fajl = keret.f_code.co_filename
        if fajl not in _FAJL_REL:
            ut = os.path.abspath(fajl)
            _FAJL_REL[fajl] = None if ut in _KIHAGYOTT else os.path.splitext(
                os.path.relpath(ut, _LAPGEN_UT))[0].replace(os.sep, '/')
        rel = _FAJL_REL[fajl]
        if rel is not None:
            kod = keret.f_code
            return '%s:%s' % (rel, getattr(kod, 'co_qualname', kod.co_name))
        keret = keret.f_back
    return '-'


def _regisztral(hivas):
    if _GYUJTOK:
        _GYUJTOK[-1].append(hivas)
    return hivas


def _nyom_rendezes(nyom):
    return tuple(sorted(nyom, key=lambda t: (t[0], -t[1])))


class Lathato:
    """Látható szöveg: (fajta, szöveg) szegmensek változtathatatlan sora. Nem `str`.

    A `_nyom` a szöveg forrásnyoma: (kezdet, vég, Hivas) tartományok a szegmensek összefűzött szövegében (a
    kiiras() koordinátáival, a horgony-szegmenssel együtt), (kezdet, -vég) szerint rendezve. Az egyenlőségbe és a
    hash-be nem számít."""
    __slots__ = ('_szegmensek', '_nyom')

    def __init__(self, szegmensek, _engedely=None, _nyom=()):
        if _engedely is not _ENGEDELY:
            raise SzovegHiba('Lathato csak a proza(), a sablon() vagy az idezet() konstruktorral készülhet')
        object.__setattr__(self, '_szegmensek', tuple(s for s in szegmensek if s[1]))
        object.__setattr__(self, '_nyom', _nyom_rendezes(_nyom))

    def __setattr__(self, nev, ertek):
        raise AttributeError('változtathatatlan')

    def __eq__(self, masik):
        return isinstance(masik, Lathato) and masik._szegmensek == self._szegmensek

    def __hash__(self):
        return hash(self._szegmensek)

    def __bool__(self):
        return bool(self._szegmensek)

    def __repr__(self):
        return '<Lathato %d szegmens, %d karakter>' % (
            len(self._szegmensek), sum(len(s[1]) for s in self._szegmensek))

    def __str__(self):
        raise SzovegHiba('a Lathato nem alakítható közvetlenül szöveggé; a megjelenítő írja ki')

    __format__ = None


def proza(kezi):  # ok: DT823
    """A kézi forrás egy rése vagy prózamezője, változatlanul."""
    if not isinstance(kezi, Kezi):
        raise SzovegHiba('proza(): csak Kezi értékből készülhet, nem ebből: %s' % type(kezi).__name__)
    hivas = _regisztral(Hivas('proza:' + kezi.mezo, 'proza', (), _hivo()))
    return Lathato(((Fajta.PROZA, kezi.szoveg),), _ENGEDELY, ((0, len(kezi.szoveg), hivas),) if kezi.szoveg else ())


def idezet(forrasszoveg):
    """Szó szerinti idézet a bemeneti rétegből; a forrást és a helyet az érték hordozza."""
    if not isinstance(forrasszoveg, Forrasszoveg):
        raise SzovegHiba('idezet(): csak Forrasszoveg értékből készülhet, nem ebből: %s'
                         % type(forrasszoveg).__name__)
    hivas = _regisztral(Hivas('idezet:' + forrasszoveg.forras, 'idezet', (), _hivo()))
    return Lathato(((Fajta.IDEZET, forrasszoveg.szoveg),), _ENGEDELY,
                   ((0, len(forrasszoveg.szoveg), hivas),) if forrasszoveg.szoveg else ())


# --- sablon ----------------------------------------------------------------

_HELYORZO_RX = re.compile(r'\{([a-z][a-z0-9_]*)(?:\|([^{}]*))?\}')
_TIPUS_RX = re.compile(r'^(?P<nev>[a-z][a-z0-9_]*):(?P<tipus>[a-z]+)(?:\((?P<arg>[^()]*)\))?$')

_SKALAR_TIPUSOK = ('szam', 'tizedes', 'nev', 'igehely', 'konyvrov', 'versresz', 'strong', 'motivum', 'horgony',
                   'datum', 'lathato')
_EZRES = 'ezres'            # `szam(ezres)`: ezres tagolás nem törő szóközzel (1 728)
_EZRES_JEL = '\u00a0'
# `datum(pont)`: pontozott alak (2026.11.12); `datum(nap)`: a nap k\u00e9t jegyen (a d\u00e1tumtartom\u00e1ny v\u00e9ge: 2026.11.11\u201313)
_DATUM_FORMA = {'': '%Y-%m-%d', 'pont': '%Y.%m.%d', 'nap': '%d'}
_MAGANHANGZO = 'aáeéiíoóöőuúüűAÁEÉIÍOÓÖŐUÚÜŰ'


def nevelo(szoveg):
    """A határozott névelő alakja a következő szó előtt: „a” vagy „az”.

    A szó elején álló jelölést (idézőjel, zárójel, csillag) átlépi. Számnál a kiejtett alak dönt:
    „az” áll az 1 és az 5 előtt, valamint minden olyan szám előtt, amelynek kiejtése egy-, öt- vagy
    ezer-rel kezdődik (1, 5, 50–59, 500–599, 1000–1999, 5000–5999 és így tovább)."""
    mag = szoveg.lstrip('„"»«(*_[‹ ')
    if not mag:
        return 'a'
    if mag[0].isdigit():
        szam = re.match(r'\d+', mag).group(0)
        if szam[0] == '5':
            return 'az'
        if szam[0] == '1' and len(szam) % 3 == 1:
            return 'az'
        return 'a'
    return 'az' if mag[0] in _MAGANHANGZO else 'a'


def _tizedes(ertek, jegy):
    return ('%.*f' % (jegy, ertek)).replace('.', ',')


class SablonSor:
    """A sablontábla egy sora: kulcs, mondat helyőrzőkkel, a paraméterek kötött típusa."""
    __slots__ = ('kulcs', 'mondat', 'parameterek', 'szakasz', 'eredet', '_darabok')

    def __init__(self, kulcs, mondat, parameterek, szakasz='', eredet=''):
        self.kulcs = kulcs
        self.mondat = mondat
        self.szakasz = szakasz
        self.eredet = eredet
        self.parameterek = {}
        for resz in [p.strip() for p in parameterek.split(',')] if parameterek.strip() not in ('', '-') else []:
            m = _TIPUS_RX.match(resz)
            if not m:
                raise SablonHiba('%s: értelmezhetetlen paraméter-leírás: %r' % (kulcs, resz))
            tipus, arg = m.group('tipus'), m.group('arg') or ''
            if tipus == 'lista':
                if arg not in _SKALAR_TIPUSOK and not arg.startswith('nev:'):
                    raise SablonHiba('%s: ismeretlen listaelem-típus: %r' % (kulcs, arg))
            elif tipus not in _SKALAR_TIPUSOK:
                raise SablonHiba('%s: ismeretlen paramétertípus: %r' % (kulcs, tipus))
            elif tipus == 'szam' and arg not in ('', _EZRES):
                raise SablonHiba('%s: a szám formátuma csak `%s` lehet: %r' % (kulcs, _EZRES, arg))
            elif tipus == 'datum' and arg not in _DATUM_FORMA:
                raise SablonHiba('%s: a dátum formátuma csak `pont` vagy `nap` lehet: %r' % (kulcs, arg))
            if m.group('nev') in self.parameterek:
                raise SablonHiba('%s: kétszer leírt paraméter: %r' % (kulcs, m.group('nev')))
            self.parameterek[m.group('nev')] = (tipus, arg)
        darabok, veg = [], 0
        hasznalt = set()
        for m in _HELYORZO_RX.finditer(mondat):
            if m.start() > veg:
                darabok.append(('szoveg', mondat[veg:m.start()], None))
            if m.group(1) not in self.parameterek:
                raise SablonHiba('%s: a mondat le nem írt paramétert használ: %r' % (kulcs, m.group(1)))
            darabok.append(('helyorzo', m.group(1), m.group(2)))
            hasznalt.add(m.group(1))
            veg = m.end()
        if veg < len(mondat):
            darabok.append(('szoveg', mondat[veg:], None))
        if '{' in ''.join(d[1] for d in darabok if d[0] == 'szoveg'):
            raise SablonHiba('%s: értelmezhetetlen helyőrző a mondatban: %r' % (kulcs, mondat))
        fel_nem_hasznalt = set(self.parameterek) - hasznalt
        if fel_nem_hasznalt:
            raise SablonHiba('%s: leírt, de a mondatban nem használt paraméter: %s'
                             % (kulcs, ', '.join(sorted(fel_nem_hasznalt))))
        self._darabok = tuple(darabok)


def _skalar_szegmensek(kulcs, nev, tipus, arg, ertek, modosito):
    """Egy skalár paraméter szegmensei. A visszaadott lista (fajta, szöveg) párokból áll."""
    if tipus == 'lathato':
        if not isinstance(ertek, Lathato):
            raise SzovegHiba('%s: a(z) %s paraméter Lathato legyen, nem %s' % (kulcs, nev, type(ertek).__name__))
        return list(ertek._szegmensek)
    if tipus == 'szam':
        if isinstance(ertek, bool) or not isinstance(ertek, int):
            raise SzovegHiba('%s: a(z) %s paraméter egész szám legyen' % (kulcs, nev))
        szoveg = ertek.jel if isinstance(ertek, Pontjel) else \
            '{:,}'.format(ertek).replace(',', _EZRES_JEL) if arg == _EZRES else '%d' % ertek
    elif tipus == 'tizedes':
        if isinstance(ertek, bool) or not isinstance(ertek, (int, float)):
            raise SzovegHiba('%s: a(z) %s paraméter szám legyen' % (kulcs, nev))
        szoveg = _tizedes(ertek, int(arg or '2'))
    elif tipus == 'nev':
        if not isinstance(ertek, Nev) or (arg and ertek.tipus != arg):
            raise SzovegHiba('%s: a(z) %s paraméter %r típusú Nev legyen' % (kulcs, nev, arg))
        szoveg = ertek._nev
    elif tipus == 'igehely':
        if not isinstance(ertek, Igehely):
            raise SzovegHiba('%s: a(z) %s paraméter Igehely legyen' % (kulcs, nev))
        szoveg = ertek._ertek
    elif tipus in ('konyvrov', 'versresz'):
        # az igehely két része külön: a könyv rövidítése, illetve a fejezet és a vers („1:52”)
        if not isinstance(ertek, Igehely):
            raise SzovegHiba('%s: a(z) %s paraméter Igehely legyen' % (kulcs, nev))
        szoveg = ertek._konyv if tipus == 'konyvrov' else ertek._ertek[len(ertek._konyv) + 1:]
    elif tipus == 'strong':
        if not isinstance(ertek, Strong):
            raise SzovegHiba('%s: a(z) %s paraméter Strong legyen' % (kulcs, nev))
        szoveg = ertek._ertek
    elif tipus == 'motivum':
        if not isinstance(ertek, MotivumId):
            raise SzovegHiba('%s: a(z) %s paraméter MotivumId legyen' % (kulcs, nev))
        szoveg = ertek._ertek
    elif tipus == 'horgony':
        if not isinstance(ertek, Horgony):
            raise SzovegHiba('%s: a(z) %s paraméter Horgony legyen' % (kulcs, nev))
        # a horgony saját fajta: a címsorból képzett azonosító kézi szöveg átalakított alakját is hordozhatja
        return [(Fajta.HORGONY, ertek._ertek)]
    elif tipus == 'datum':
        if not isinstance(ertek, datetime.date) or isinstance(ertek, datetime.datetime):
            raise SzovegHiba('%s: a(z) %s paraméter dátum legyen' % (kulcs, nev))
        szoveg = ertek.strftime(_DATUM_FORMA[arg])
    else:  # a SablonSor már ellenőrizte
        raise SablonHiba('%s: ismeretlen paramétertípus: %r' % (kulcs, tipus))
    return [(Fajta.SABLON, szoveg)]


def _nevelovel(kulcs, nev, szegmensek, modosito, masik_szoveg=None):
    """A skalár helyőrző módosítója: „a” / „A” névelőt tesz a kiírt érték elé (az `a:<másik>` alak a névelőt a
    megnevezett másik paraméter szövege szerint választja, pl. a kiejtés szerint). A módosító a paraméter
    szegmenseit nem változtatja: csak sablonszöveget tesz eléjük."""
    if modosito in (None, ''):
        return szegmensek
    alak = modosito.partition(':')[0]
    if alak not in ('a', 'A'):
        raise SablonHiba('%s: ismeretlen módosító a(z) %s helyőrzőn: %r' % (kulcs, nev, modosito))
    nevelo_szo = nevelo(masik_szoveg if masik_szoveg is not None else ''.join(s[1] for s in szegmensek))
    if alak == 'A':
        nevelo_szo = nevelo_szo.capitalize()
    return [(Fajta.SABLON, nevelo_szo + ' ')] + szegmensek


def sablon(sor, **parameterek):  # ok: DT823
    """A sablontábla egy sora, kötött típusú paraméterekkel. Nyers `str` paraméter nem adható át.

    Helyőrzők a mondatban: `{nev}`; skalárnál `{nev|a}` / `{nev|A}` névelőt tesz elé; listánál a
    `|` utáni szöveg az elválasztó (`{elemek|; }`), két elválasztóval az utolsó elem előtti külön
    adható (`{elemek|, | és }`)."""
    if not isinstance(sor, SablonSor):
        raise SzovegHiba('sablon(): az első argumentum SablonSor legyen (a sablontábla egy sora)')
    hianyzo = set(sor.parameterek) - set(parameterek)
    folos = set(parameterek) - set(sor.parameterek)
    if hianyzo or folos:
        raise SablonHiba('%s: hiányzó paraméter: %s; fölös paraméter: %s' % (
            sor.kulcs, ', '.join(sorted(hianyzo)) or '–', ', '.join(sorted(folos)) or '–'))
    hivo = _hivo()
    szegmensek, gyerek, pos, hely = [], [], 0, {}
    for fajta, tartalom, modosito in sor._darabok:
        if fajta == 'szoveg':
            szegmensek.append((Fajta.SABLON, tartalom))
            pos += len(tartalom)
            continue
        tipus, arg = sor.parameterek[tartalom]
        ertek = parameterek[tartalom]
        if isinstance(ertek, str):
            raise SzovegHiba('%s: a(z) %s paraméter nyers szöveg; csak kötött típusú érték adható át'
                             % (sor.kulcs, tartalom))
        if tipus == 'lista':
            if not isinstance(ertek, (tuple, list)):
                raise SzovegHiba('%s: a(z) %s paraméter lista legyen' % (sor.kulcs, tartalom))
            elem_tipus, _, elem_arg = arg.partition(':')
            elvalasztok = (modosito or '').split('|')
            koztes, utolso = elvalasztok[0], elvalasztok[-1]
            elso = len(szegmensek)
            for i, elem in enumerate(ertek):
                if isinstance(elem, str):
                    raise SzovegHiba('%s: a(z) %s lista eleme nyers szöveg' % (sor.kulcs, tartalom))
                if i:
                    elv = utolso if i == len(ertek) - 1 else koztes
                    szegmensek.append((Fajta.SABLON, elv))
                    pos += len(elv)
                reszek = _skalar_szegmensek(sor.kulcs, tartalom, elem_tipus, elem_arg, elem, None)
                if elem_tipus == 'lathato':
                    gyerek.extend((x + pos, y + pos, h) for x, y, h in elem._nyom)
                szegmensek.extend(reszek)
                pos += sum(len(s[1]) for s in reszek)
            hely.setdefault(tartalom, (elso, len(szegmensek)))
        else:
            reszek = _skalar_szegmensek(sor.kulcs, tartalom, tipus, arg, ertek, modosito)
            masik_szoveg = None
            if modosito and ':' in modosito:
                masik = modosito.partition(':')[2]
                if masik not in sor.parameterek or sor.parameterek[masik][0] == 'lista':
                    raise SablonHiba('%s: a névelő alapja ismeretlen vagy lista: %r' % (sor.kulcs, masik))
                m_tipus, m_arg = sor.parameterek[masik]
                masik_szoveg = ''.join(s[1] for s in _skalar_szegmensek(sor.kulcs, masik, m_tipus, m_arg,
                                                                         parameterek[masik], None))
            kesz = _nevelovel(sor.kulcs, tartalom, reszek, modosito, masik_szoveg)
            elotag = len(kesz) - len(reszek)   # a névelő szegmense (0 vagy 1) a paraméter szövege előtt
            elotag_hossz = sum(len(s[1]) for s in kesz[:elotag])
            if tipus == 'lathato':
                gyerek.extend((x + pos + elotag_hossz, y + pos + elotag_hossz, h) for x, y, h in ertek._nyom)
            hely.setdefault(tartalom, (len(szegmensek) + elotag, len(szegmensek) + len(kesz)))
            szegmensek.extend(kesz)
            pos += sum(len(s[1]) for s in kesz)
    ertekek = []
    for nev, (tipus, arg) in sor.parameterek.items():
        elso, veg = hely[nev]
        kiirt = ''.join(s[1] for s in szegmensek[elso:veg])
        if arg != 'igehely' and tipus != 'igehely':
            kiirt = kiirt[:_NYOM_ERTEK_HOSSZ]
        ertekek.append((nev, 'lista(%s)' % arg if tipus == 'lista' else tipus, kiirt,
                        _osztaly(tipus, parameterek[nev])))
    hivas = _regisztral(Hivas(sor.kulcs, 'sablon', tuple(ertekek), hivo))
    sajat = [(0, pos, hivas)] if pos else []
    return Lathato(_osszevon(szegmensek), _ENGEDELY, sajat + gyerek)


# A nyom értékének csonkítása (a nyomfájl mérete miatt). Az igehely és az igehelylista értéke nem csonkul: a csonka
# utolsó elemet („Róm 3:1” a „Róm 3:13” helyett) a hibafajta-kapu (IGEHELY_SORREND, IGEHELY_KONYV) hamisan olvasná
# (F241-D20 smoke-vakfolt; a lap szövege ettől nem változik).
_NYOM_ERTEK_HOSSZ = 200


def _osztaly(tipus, ertek):  # ok: #1035
    """A paraméter értékosztálya a nyomhoz: szám/tizedes és lista esetén `0` / `1` / `tobb` (negatív: `neg`)."""
    if tipus in ('szam', 'tizedes'):
        return 'neg' if ertek < 0 else '0' if ertek == 0 else '1' if ertek == 1 else 'tobb'
    if tipus == 'lista':
        return '0' if not ertek else '1' if len(ertek) == 1 else 'tobb'
    return ''


def mondatkezdo(lathato):
    """A látható szöveg mondatkezdő alakja: az első betű nagybetű, minden más (a szegmensek fajtája is) változatlan.
    Ott kell, ahol egy kisbetűvel kezdődő darab (pl. a kézi indoklás) önállóan kerül cella vagy mondat elejére
    (Z13, O53: az „Indok” cella)."""
    if not isinstance(lathato, Lathato):
        raise SzovegHiba('mondatkezdo(): Lathato kell, nem ez: %s' % type(lathato).__name__)
    szegmensek = list(lathato._szegmensek)
    for i, (fajta, szoveg) in enumerate(szegmensek):
        if fajta is Fajta.HORGONY:
            continue
        j = next((k for k, c in enumerate(szoveg) if c.isalpha()), None)
        if j is None:
            if szoveg.strip():
                break   # nem betűvel kezdődik (szám, írásjel): nincs mit nagybetűsíteni
            continue
        if szoveg[:j].strip() and not set(szoveg[:j].strip()) <= set('*_'):
            break       # a betű előtt jelölésen kívüli más jel áll
        szegmensek[i] = (fajta, szoveg[:j] + szoveg[j].upper() + szoveg[j + 1:])
        break
    return Lathato(szegmensek, _ENGEDELY, lathato._nyom)


def mondatzaro(lathato):
    """A látható szöveg mondatzáró alakja: ha az utolsó látható jel nem mondatzáró írásjel, pont kerül a végére
    (F241.Z16, O3: a kézi kritérium önálló mondatként áll a lap elején). A záró kiemelés (`*`, `_`) után nem tesz pontot,
    hogy a kiemelés ne törjön; a záró zárójel után igen."""
    if not isinstance(lathato, Lathato):
        raise SzovegHiba('mondatzaro(): Lathato kell, nem ez: %s' % type(lathato).__name__)
    szoveg = ''.join(sz for f, sz in lathato._szegmensek if f is not Fajta.HORGONY).rstrip()
    if not szoveg or szoveg[-1] in '.!?…*_':
        return lathato
    szegmensek = list(lathato._szegmensek)
    p = 0
    for i in range(len(szegmensek) - 1, -1, -1):
        fajta, sz = szegmensek[i]
        if fajta is not Fajta.HORGONY and sz.strip():
            szegmensek[i] = (fajta, sz.rstrip() + '.' + sz[len(sz.rstrip()):])
            p = sum(len(s[1]) for s in szegmensek[:i]) + len(sz.rstrip())
            break
    # a pont a p helyére kerül: a p-n vagy után kezdődő tartomány tolódik, a p-t elérő vagy átfedő a pontot is fedi
    nyom = [(x + 1 if x >= p else x, y + 1 if y >= p else y, h) for x, y, h in lathato._nyom]
    return Lathato(szegmensek, _ENGEDELY, nyom)


def _osszevon(szegmensek):
    """Az egymást követő azonos fajtájú szegmensek összevonása (a kiírt szöveg nem változik)."""
    ki = []
    for fajta, szoveg in szegmensek:
        if not szoveg:
            continue
        if ki and ki[-1][0] is fajta:
            ki[-1] = (fajta, ki[-1][1] + szoveg)
        else:
            ki.append((fajta, szoveg))
    return ki


class Kiirt:
    """A kiírt látható szöveg és a fajta-térképe: (kezdet, vég, fajta) tartományok a szövegben."""
    __slots__ = ('szoveg', 'tartomanyok', 'nyom')

    def __init__(self, szoveg, tartomanyok, nyom=()):
        self.szoveg = szoveg
        self.tartomanyok = tartomanyok
        self.nyom = nyom   # (kezdet, vég, Hivas) a szövegben (a Lathato forrásnyoma)


def kiiras(lathato):
    """A `Lathato` szöveggé alakítása. Csak a megjelenítő író modulja, a regresszió, a festékpróba és a
    kapuk hívhatják (statikus teszt őrzi)."""
    if not isinstance(lathato, Lathato):
        raise SzovegHiba('kiiras(): csak Lathato írható ki, nem ez: %s' % type(lathato).__name__)
    darabok, tartomanyok, hol = [], [], 0
    for fajta, szoveg in lathato._szegmensek:
        darabok.append(szoveg)
        tartomanyok.append((hol, hol + len(szoveg), fajta))
        hol += len(szoveg)
    return Kiirt(''.join(darabok), tuple(tartomanyok), lathato._nyom)


_CIM_HORGONY_TILTOTT_RX = re.compile(r'[^\w\- ]')


def osszetett_horgony(*reszek):
    """Szerkezeti horgony kötőjellel összefűzött részekből (`szotari-heber-3`); a részek szövegek vagy egész számok.
    Nem látható szöveg: a horgony a lapon csak azonosító."""
    for r in reszek:
        if isinstance(r, bool) or not isinstance(r, (str, int)) or r == '':
            raise SzovegHiba('osszetett_horgony(): a rész nem üres szöveg vagy egész szám legyen: %r' % (r,))
    return Horgony('-'.join('%s' % r for r in reszek))


def cim_horgony(cim):
    """Egy címsor horgonya a címből, ahogy a megjelenítők képzik: kisbetű, az írásjelek nélkül, a szóköz helyén
    kötőjel. A cím szövege nem változik: a horgony szerkezeti azonosító (ahogy az igehely horgonya is itt
    képződik), látható szöveg nem lesz belőle."""
    if not isinstance(cim, Lathato):
        raise SzovegHiba('cim_horgony(): Lathato kell')
    for _k, _v, hivas in cim._nyom:
        hivas.mashol.add('horgony')
    szoveg = ''.join(szegmens[1] for szegmens in cim._szegmensek)
    return Horgony(_CIM_HORGONY_TILTOTT_RX.sub('', szoveg.lower()).strip().replace(' ', '-'))


# ---------------------------------------------------------------------------
# Proveniencia
# ---------------------------------------------------------------------------

_PROV_HELYORZO = '{}'


class Proveniencia:
    """Proveniencia-szöveg: a megjelenítő csak HTML-megjegyzésbe és a Kolofonba írja."""
    __slots__ = ('_szoveg',)

    def __init__(self, szoveg, _engedely=None):
        if _engedely is not _ENGEDELY:
            raise SzovegHiba('Proveniencia csak a prov() konstruktorral készülhet')
        object.__setattr__(self, '_szoveg', szoveg)

    def __setattr__(self, nev, ertek):
        raise AttributeError('változtathatatlan')

    def __eq__(self, masik):
        return isinstance(masik, Proveniencia) and masik._szoveg == self._szoveg

    def __hash__(self):
        return hash(('prov', self._szoveg))

    def __bool__(self):
        return bool(self._szoveg)

    def __repr__(self):
        return '<Proveniencia %d karakter>' % len(self._szoveg)

    def __str__(self):
        raise SzovegHiba('a Proveniencia nem alakítható közvetlenül szöveggé; a megjelenítő írja megjegyzésbe')

    __format__ = None


def _prov_resz(ertek):
    if isinstance(ertek, Proveniencia):
        return ertek._szoveg
    if isinstance(ertek, _Nyers):
        return ertek.szoveg
    if isinstance(ertek, _Azonosito):
        return ertek._ertek
    if isinstance(ertek, Nev):
        return ertek._nev
    if isinstance(ertek, Lathato):
        for _k, _v, hivas in ertek._nyom:
            hivas.mashol.add('prov')
        return ''.join(s[1] for s in ertek._szegmensek)
    if isinstance(ertek, enum.Enum):
        return '%s' % (ertek.value,)
    if isinstance(ertek, bool):
        raise SzovegHiba('prov(): logikai érték nem írható ki')
    if isinstance(ertek, (int, float)):
        return '%s' % (ertek,)
    if isinstance(ertek, datetime.date):
        return ertek.isoformat()
    if isinstance(ertek, str):
        return ertek
    raise SzovegHiba('prov(): nem kiírható típus: %s' % type(ertek).__name__)


def prov(minta, *ertekek):
    """Proveniencia-szöveg a `minta` szerint; a `{}` helyőrzők sorban az értékeket kapják."""
    reszek = minta.split(_PROV_HELYORZO)
    if len(reszek) - 1 != len(ertekek):
        raise SzovegHiba('prov(): %d helyőrző, %d érték' % (len(reszek) - 1, len(ertekek)))
    ki = [reszek[0]]
    for ertek, utana in zip(ertekek, reszek[1:]):
        ki.append(_prov_resz(ertek))
        ki.append(utana)
    return Proveniencia(''.join(ki), _ENGEDELY)


def prov_fuz(elvalaszto, elemek):
    """Proveniencia-elemek összefűzése egy elválasztóval."""
    return Proveniencia(elvalaszto.join(_prov_resz(e) for e in elemek), _ENGEDELY)


def prov_szoveg(proveniencia):
    """A proveniencia szövege. Csak a megjelenítő író modulja hívhatja (megjegyzés, Kolofon)."""
    if not isinstance(proveniencia, Proveniencia):
        raise SzovegHiba('prov_szoveg(): csak Proveniencia írható ki')
    return proveniencia._szoveg
