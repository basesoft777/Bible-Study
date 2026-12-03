"""lapgen.bemenet.elofordulas — a motívum előfordulás-sorai (B03) és a Károli-szöveg (B07).

A nyers mezők itt bomlanak típusos részekre: a `funkcio` címkére és magyarázatra, a `strong` Strong-számokra,
a `pardes_szint` szintekre, a `proveniencia` közös és egyedi részekre. A számítás már csak típusos értéket lát.
"""
import re

from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.bemenet.konyvek import b63_konyvek
from lapgen.ertekek import HordozoFajta, Igazolas, Megbizhatosag
from lapgen.szoveg import Igehely, MondatHiany, Strong

_OSZLOPOK = ('id', 'igehely', 'kapcsolodas', 'pardes_szint', 'funkcio', 'gerinc_elem', 'strong', 'lexikon_szotar',
             'lexikon_entry_id', 'jelentes_szam', 'karoli_szo', 'azonositas_modja', 'megbizhatosag', 'proveniencia',
             'igazolas')
_STRONG_RX = re.compile(r'^[HG]\d{4}[A-Za-z]?$')
_IKON_RX = re.compile(r'^[^\w"„(]+')
_RESZ_ELVALASZTO = '+'
# A hordozó elem típusjelölő előtagja (`tematikus:`, `referencia:`, `idézet:`, `formula:`; `ertekek.HordozoFajta`). A
# készlet zárt: más előtagot a lap nem tud megnevezni.
_ELOTAG_RX = re.compile(r'^([^\s:+]+):')
# A proveniencia-hármas alakja (`scope=… | forras=… | ts=…`, a lekérdezés további mezőivel), ahogy a lekérdező írja.
_ELV = r'\s\\?\|\s*'
_HARMAS_RX = re.compile(r'scope=[^|`\n]*?' + _ELV + r'forras=[^|`\n]*?(?:' + _ELV + r'(?!ts=)[a-z_]+=[^|`\n]*?)*'
                        + _ELV + r'ts=[0-9T:Z-]+(?:' + _ELV + r'csatorna=[a-z_]+)?')
_SCOPE_RX = re.compile(r'scope=([^|]*?)\s*\|')
_TS_RX = re.compile(r'ts=(\d{4}-\d{2}-\d{2})')


class ProvResz:
    """A proveniencia-mező egy darabja: közös hármas (`harmas` igaz) vagy a körülötte álló egyedi szöveg."""
    __slots__ = ('szoveg', 'harmas', 'kezi_szerkesztes', 'datum')

    def __init__(self, szoveg, harmas, kezi_szerkesztes=False, datum=None):
        self.szoveg, self.harmas, self.kezi_szerkesztes, self.datum = szoveg, harmas, kezi_szerkesztes, datum


class ElofordulasBe:
    """Az előfordulás-tábla egy sora, típusos mezőkkel."""
    __slots__ = ('igehely', 'kapcsolodas', 'pardes_szintek', 'funkcio_cimke', 'funkcio_magyarazat', 'gerinc_elem',
                 'tematikus', 'strongok', 'szotar', 'entry', 'jelentes_szam', 'karoli_szo', 'azonositas_modja',
                 'megbizhatosag', 'megbizhatosag_kulcs', 'proveniencia', 'prov_reszek', 'igazolas', 'igazolas_kulcs',
                 'sajat_szo', 'fajl_sorszam', 'gerinc_reszek', 'hordozo', 'hordozo_cel')


def _strong_vagy_semmi(nyers):
    nyers = nyers.strip()
    return Strong(nyers) if _STRONG_RX.match(nyers) else None


def _felsorolas(osztaly, nyers, mezo, hely):
    if not nyers:
        return None
    try:
        return osztaly(nyers)
    except ValueError:
        raise BemenetHiba('B03: ismeretlen %s érték: %r (%s)' % (mezo, nyers, hely)) from None


def _prov_reszek(b, nyers):
    """A proveniencia-mező darabjai: a hármasok külön, hogy a közös hármas jelet kaphasson."""
    reszek, veg = [], 0
    for m in _HARMAS_RX.finditer(nyers):
        if m.start() > veg:
            reszek.append(ProvResz(b.belso('B03', 'proveniencia', nyers[veg:m.start()]), False))
        harmas = m.group(0).replace('\\|', '|')
        scope = _SCOPE_RX.search(harmas)
        ts = _TS_RX.search(harmas)
        reszek.append(ProvResz(b.belso('B03', 'proveniencia', harmas), True,
                               kezi_szerkesztes=bool(scope and scope.group(1).strip() == 'manual'),
                               datum=b.belso('B03', 'proveniencia', ts.group(1)) if ts else None))
        veg = m.end()
    if veg < len(nyers):
        reszek.append(ProvResz(b.belso('B03', 'proveniencia', nyers[veg:]), False))
    return tuple(reszek)


_SZOPAR_RX = re.compile(r'H\d{4}\+H\d{4}')
_EGY_SZO_RX = re.compile(r'H\d{4}')


def szopar_motivum(sorok):
    """Tisztán szópáros (formulaikus) motívum-e: van `H…+H…` gerinc-eleme, és egyetlen héber gerinc-eleme sem
    egyetlen Strong-szám (az egyes szavas lánc mellett álló szópárok nem teszik a motívumot szópárossá)."""
    elemek = [s.gerinc_elem.ertek.strip() for s in sorok]
    return any(_SZOPAR_RX.fullmatch(e) for e in elemek) and not any(_EGY_SZO_RX.fullmatch(e) for e in elemek)


def b67_sajat_szavak(b, motivum):
    """B67 — a motívum tematikus helyeinek saját (nem lánc-) szava: {igehely kódja: Strong}. A tábla kézi;
    üres tábla vagy hiányzó sor nem hiba (a tematikus sor ilyenkor saját szó nélkül áll)."""
    tabla = b._tabla('B67', oszlopok=('id', 'igehely', 'strong', 'forras'))
    i, h, s = tabla.oszlop('id'), tabla.oszlop('igehely'), tabla.oszlop('strong')
    ki = {}
    for sor in tabla.sorok:
        if sor[i] != motivum.kod:
            continue
        if sor[h] in ki or not _STRONG_RX.match(sor[s]):
            raise BemenetHiba('B67: ismétlődő sor vagy érvénytelen Strong-szám: %s %s' % (sor[i], sor[h]))
        ki[sor[h]] = Strong(sor[s])
    return ki


# A szó nélküli hordozó kapcsolatának kulcsrésze a sablontáblában (`e2.jelentes.<x>`, `e2.jegyzet.<x>`, `d14.nev.<x>`;
# DT1028, a szerkesztő jóváhagyásával: „mehetnek”)
KAPCSOLAT_KULCS = {HordozoFajta.TEMATIKUS: 'tematikus', HordozoFajta.HIVATKOZAS: 'hivatkozas',
                   HordozoFajta.IDEZET: 'idezet', HordozoFajta.FORMULA: 'formula'}


def mondattal_e(sor, hol):
    """DT1028: a `referencia:`, `idézet:` és `formula:` hordozó kapcsolatának a 2. tábla és az 1.4 mondata
    jóváhagyott (`KAPCSOLAT_KULCS`); a `hol` helyen (az UBS-cella, a 9. szakasz bevezetője) a tematikus mondat
    mechanikus párja nem jó magyar mondat, ezért ott a számítás kifejezetten megáll (MondatHiany), nem a tematikus
    mondatot írja, és nem ejti ki csendben a sort."""
    if sor.hordozo not in (None, HordozoFajta.TEMATIKUS):
        raise MondatHiany('B03: %s: a(z) `%s:` hordozó (%s) kapcsolatának a(z) %s helyen nincs jóváhagyott '
                          'sablonmondata (DT1028: az új mondatot a szerkesztő hagyja jóvá)'
                          % (sor.igehely.kod, sor.hordozo.value, sor.hordozo_cel.ertek, hol))


def b03_elofordulasok(b, motivum):
    """B03 — a motívum előfordulás-sorai kánoni sorrendben. A tematikus hely saját szava (`sajat_szo`) a B67
    kézi táblából jön; a tábla csak létező, Strong-szám nélküli előfordulás-sorra mutathat."""
    tabla = b._tabla('B03', oszlopok=_OSZLOPOK)
    idx = {o: tabla.oszlop(o) for o in _OSZLOPOK}
    sajat = b67_sajat_szavak(b, motivum)
    konyvek = b63_konyvek(b)
    ki = []
    for sor in tabla.sorok:
        if sor[idx['id']] != motivum.kod:
            continue

        def mezo(nev):
            return sor[idx[nev]]

        e = ElofordulasBe()
        e.igehely = konyvek.igehely(mezo('igehely'))
        e.kapcsolodas = b.kezi('B03', 'kapcsolodas', mezo('kapcsolodas'))
        e.pardes_szintek = tuple(b.kulcs('B03', 'pardes_szint', sz.strip())
                                 for sz in mezo('pardes_szint').split('/') if sz.strip())
        funkcio = mezo('funkcio')
        cimke, elv, magyarazat = funkcio.partition(' — ')
        if funkcio and not elv:
            _eleje, elv2, utana = funkcio.partition(': ')
            magyarazat = utana if elv2 else funkcio
        e.funkcio_cimke = b.kezi('B03', 'funkcio', _IKON_RX.sub('', cimke))
        e.funkcio_magyarazat = b.kezi('B03', 'funkcio', _IKON_RX.sub('', magyarazat))
        e.gerinc_elem = b.kulcs('B03', 'gerinc_elem', mezo('gerinc_elem'))
        # a szó nélküli hordozó fajtája az előtagból (None: Strong-számos vagy szópáros hordozó), a célja az előtag
        # utáni kézi szöveg (DT1028: a `referencia:`, `idézet:`, `formula:` is)
        elotag = _ELOTAG_RX.match(mezo('gerinc_elem'))
        e.hordozo, e.hordozo_cel = None, None
        if elotag:
            try:
                e.hordozo = HordozoFajta(elotag.group(1))
            except ValueError:
                raise BemenetHiba('B03: ismeretlen hordozó-előtag: `%s:` (%s, %s). A hordozó elem Strong-szám(ok), '
                                  'kézzel elnevezett szópár vagy %s előtagú hely lehet; más fajtát a lap nem tud '
                                  'megnevezni, ezért nem készül el'
                                  % (elotag.group(1), motivum.kod, mezo('igehely'),
                                     ', '.join('`%s:`' % h.value for h in HordozoFajta))) from None
            e.hordozo_cel = b.kezi('B03', 'gerinc_elem', mezo('gerinc_elem')[elotag.end():].strip())
        e.tematikus = e.hordozo is HordozoFajta.TEMATIKUS
        # a hordozó elem részei (`+`-szal tagolva): Strong-szám, vagy a szópár kézzel írt neve („málé”)
        e.gerinc_reszek = () if e.hordozo is not None else tuple(
            Strong(resz) if _STRONG_RX.match(resz) else b.kezi('B03', 'gerinc_nev', resz)
            for resz in (r.strip() for r in mezo('gerinc_elem').split(_RESZ_ELVALASZTO)) if resz)
        e.fajl_sorszam = len(ki)   # a sor helye a motívum sorai között, a tábla rendjében
        e.strongok = tuple(Strong(t) for t in (r.strip() for r in mezo('strong').split('+'))
                           if t and _STRONG_RX.match(t))
        e.szotar = b.kulcs('B03', 'lexikon_szotar', mezo('lexikon_szotar'))
        e.entry = _strong_vagy_semmi(mezo('lexikon_entry_id'))
        e.jelentes_szam = b.kulcs('B03', 'jelentes_szam', mezo('jelentes_szam'))
        e.karoli_szo = b.forrasszoveg('B03', 'karoli_szo', mezo('karoli_szo'), e.igehely)
        e.azonositas_modja = b.kulcs('B03', 'azonositas_modja', mezo('azonositas_modja'))
        e.megbizhatosag = _felsorolas(Megbizhatosag, mezo('megbizhatosag'), 'megbizhatosag', mezo('igehely'))
        e.megbizhatosag_kulcs = b.kulcs('B03', 'megbizhatosag', mezo('megbizhatosag'))
        e.proveniencia = b.belso('B03', 'proveniencia', mezo('proveniencia').strip())
        e.prov_reszek = _prov_reszek(b, mezo('proveniencia').strip())
        e.igazolas = _felsorolas(Igazolas, mezo('igazolas').strip(), 'igazolas', mezo('igehely'))
        e.igazolas_kulcs = b.kulcs('B03', 'igazolas', mezo('igazolas').strip())
        e.sajat_szo = sajat.pop(e.igehely.kod, None)
        if e.sajat_szo is not None and e.strongok:
            raise BemenetHiba('B67: a(z) %s sornak van Strong-száma, saját szó nem adható hozzá' % e.igehely.kod)
        ki.append(e)
    if sajat:
        raise BemenetHiba('B67: nincs ilyen előfordulás-sor: %s' % ', '.join(sorted(sajat)))
    ki.sort(key=lambda x: konyvek.rendezo_kulcs(x.igehely))
    return tuple(ki)


# --- B07: a Károli-szöveg ---------------------------------------------------------------------------------------

_KERESZT_RX = re.compile(r'^(.+?)\s+(\d+):(\d+)-(\d+):(\d+)$')
_SAV_RX = re.compile(r'^(.+?)\s+(\d+):(\d+)-(\d+)$')
_VERS_RX = re.compile(r'^(.+) (\d+):(\d+)$')
_KAROLI_KULCS_RX = re.compile(r'^\S+ \d+:\d+$')


class Karoli:
    """A Károli-fordítás versei igehely szerint, és a tartomány verseinek feloldása."""

    def __init__(self, b, szovegek, konyvenkent):
        self._b, self._szovegek, self._konyvenkent = b, szovegek, konyvenkent
        self._sorrend = None

    def halmaz(self):
        """(a versek kulcsai, a könyvek): a szótári hivatkozás Károli-ellenőrzéséhez (a régi `karoli_versek`)."""
        if not hasattr(self, '_halmaz'):
            versek = {k for k in self._szovegek if _KAROLI_KULCS_RX.match(k)}
            self._halmaz = (versek, {k.rsplit(' ', 1)[0] for k in versek})
        return self._halmaz

    def sorrend(self, igehely):
        """A vers helye a Károli-fordítás rendjében (egy fejezeten belüli tartománynál az első versé); az ott nem
        álló vers a rend végére kerül."""
        if self._sorrend is None:
            self._sorrend = {kod: n for n, kod in enumerate(self._szovegek)}
        m = _SAV_RX.match(igehely.kod)
        elso = '%s %s:%s' % (m.group(1).strip(), m.group(2), m.group(3)) if m else igehely.kod
        return self._sorrend.get(elso, len(self._sorrend))

    def van(self, vers):
        return vers.kod in self._szovegek

    def mind(self):
        """Minden vers a fordítás rendjében: (a vers kódja, a szövege összevetéshez). A szöveg innen nem idézhető:
        csak keresésre szolgál (idézni a `szoveg` ad forrásszöveget)."""
        return self._szovegek.items()

    def szoveg(self, vers):
        """A vers szövege idézhető forrásszövegként; None, ha a vers nincs a Károliban."""
        nyers = self._szovegek.get(vers.kod)
        if nyers is None:
            return None
        return self._b.forrasszoveg('B07', 'szoveg', nyers, vers)

    def versek(self, igehely):
        """Egy igehely versei: maga az igehely, vagy a tartomány minden Károli-verse (fejezet, vers szerint)."""
        kod = igehely.kod
        if '-' not in kod:
            return (igehely,)
        m = _KERESZT_RX.match(kod)
        if m:
            konyv, c1, v1, c2, v2 = m.group(1).strip(), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))
        else:
            m = _SAV_RX.match(kod)
            if not m:
                return (igehely,)
            konyv, c1, v1, v2 = m.group(1).strip(), int(m.group(2)), int(m.group(3)), int(m.group(4))
            c2 = c1
        talalat = [(c, v, kulcs) for c, v, kulcs in self._konyvenkent.get(konyv, ())
                   if (c1, v1) <= (c, v) <= (c2, v2)]
        if not talalat:
            return (igehely,)
        return tuple(Igehely(kulcs) for _c, _v, kulcs in sorted(talalat))


def b07_karoli(b):
    """B07 — a Károli-fordítás (1908) verseinek szövege."""
    tabla = b._tabla('B07', oszlopok=('Igehely', 'Károli-szöveg (teljes vers)'))
    i, sz = tabla.oszlop('Igehely'), tabla.oszlop('Károli-szöveg (teljes vers)')
    szovegek, konyvenkent = {}, {}
    for sor in tabla.sorok:
        szovegek[sor[i]] = sor[sz]
        m = _VERS_RX.match(sor[i])
        if m:
            konyvenkent.setdefault(m.group(1), []).append((int(m.group(2)), int(m.group(3)), sor[i]))
    return Karoli(b, szovegek, konyvenkent)
