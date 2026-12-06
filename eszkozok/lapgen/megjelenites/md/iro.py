"""lapgen.megjelenites.md.iro — a Markdown-lap írója.

Ez az egyetlen modul, amely a `Lathato` értéket szöveggé alakítja (`kiiras`), és amely a
`Proveniencia` szövegét kiírja; az utóbbit csak HTML-megjegyzésbe. Az író háromféle darabot fogad el:

    Lathato        látható szöveg (próza, sablonmondat, idézet)
    Proveniencia   megjegyzésbe kerül
    Jel            szerkezeti jelölés a modul zárt készletéből (horgony, lábjegyzet-szám, cellahatár)

Nyers `str` darab nem adható át. Minden kiírt sorhoz fajta-térkép készül (melyik karakter próza,
sablon, idézet, megjegyzés vagy jelölés); ezt használja a festékpróba és az alakosztály-kapu.
"""
import bisect
import re

from lapgen.konfig import NEZET_KIZARASOK, NEZET_TUDOMANYOS
from lapgen.szoveg import Fajta, Horgony, Lathato, MotivumId, Proveniencia, SzovegHiba, kiiras, prov_szoveg

MEGJEGYZES = 'megjegyzes'
JELOLES = 'jeloles'


class Jel:
    """Szerkezeti jelölés: nem látható szöveg. Csak ennek a modulnak a gyártófüggvényei hozzák létre."""
    __slots__ = ('_szoveg',)

    def __init__(self, szoveg, _engedely=None):
        if _engedely is not _JEL_ENGEDELY:
            raise SzovegHiba('Jel csak az iro modul gyártófüggvényeivel készülhet')
        self._szoveg = szoveg


_JEL_ENGEDELY = object()


def _jel(szoveg):
    return Jel(szoveg, _JEL_ENGEDELY)


def _szam(ertek):
    if isinstance(ertek, bool) or not isinstance(ertek, int):
        raise SzovegHiba('a jelölés sorszáma egész szám legyen')
    return str(ertek)


def lj_hivatkozas(szakasz, sorszam):
    """Lábjegyzet-hivatkozás a táblacellában: a horgony a szakasz és a jegyzet sorszámával, a látható jel csak a
    jegyzet sorszáma szögletes zárójelben, hogy ne legyen összetéveszthető egy alpont számával (F241.Z16, O33)."""
    s, n = _szam(szakasz), _szam(sorszam)
    return _jel('<sup class="lj"><a href="#j-' + s + '-' + n + '">[' + n + ']</a></sup>')


def lj_fej(szakasz, sorszam):
    """A tábla alatti jegyzet sorának eleje: listajel és a jegyzet horgonyos száma."""
    s, n = _szam(szakasz), _szam(sorszam)
    return _jel('- <span class="lj-szam" id="j-' + s + '-' + n + '">[' + n + ']</span>')


def horgony_jel(horgony):
    """Üres horgony-elem egy lapon belüli célponthoz."""
    if not isinstance(horgony, Horgony):
        raise SzovegHiba('horgony_jel(): Horgony kell')
    return _jel('<a id="' + horgony.kod + '"></a>')


OLVASOI_JEL = _jel('<!-- olvasói -->')
IRANYJEL = _jel('\u200e')      # a héber futam utáni balról jobbra irányjel (a szótári idézetben, S3b)


def behuzas(szint):
    """A beágyazott lista behúzása (szintenként két szóköz)."""
    return _jel('  ' * int(_szam(szint)))
DETAILS_NYIT, DETAILS_ZAR = _jel('<details>'), _jel('</details>')
SUMMARY_NYIT, SUMMARY_ZAR = _jel('<summary>'), _jel('</summary>')

# a Mermaid-gráf kódblokkja (S6): a csomópont és az él szerkezete jelölés, a felirata látható szöveg
MERMAID_NYIT, MERMAID_GRAF, KOD_ZAR = _jel('```mermaid'), _jel('graph LR'), _jel('```')
MERMAID_CSUCS_ZAR = _jel('"]')


def mermaid_csucs_nyit(sorszam):
    """A gráf csomópontjának eleje (`    n<sorszám>["`); utána a felirat, majd `MERMAID_CSUCS_ZAR`."""
    return _jel('    n' + _szam(sorszam) + '["')


def mermaid_el_nyit(forras):
    """A gráf élének eleje (`    n<forrás> -->|`); utána a felirat, majd `mermaid_el_zar(cél)`."""
    return _jel('    n' + _szam(forras) + ' -->|')


def mermaid_el_zar(cel):
    return _jel('| n' + _szam(cel))


VIZSZINTES_VONAL = _jel('---')   # Markdown-elválasztó (a Kolofonban a kiadási adatok és a forrástábla között)
LINK_NYIT = _jel('[')
SORTORES = _jel('<br>')    # a táblacellán belüli sortörés (a 9. szakasz soraiban: a szó és a versei között)


def lap_link_zar(motivum, nezet):
    """A másik motívum lapjára mutató link vége (`](<ID>_<nézet>.md)`); a link szövege előtte, `LINK_NYIT` után."""
    if not isinstance(motivum, MotivumId) or nezet not in (NEZET_TUDOMANYOS, NEZET_KIZARASOK):
        raise SzovegHiba('lap_link_zar(): MotivumId és ismert nézet kell')
    return _jel('](' + motivum.kod + '_' + nezet + '.md)')
_CELLA_NYIT = _jel('| ')
_CELLA_KOZ = _jel(' | ')
_CELLA_ZAR = _jel(' |')


class KeszSor:
    """Egy kiírt sor és a fajta-térképe: (kezdet, vég, fajta) tartományok. A `nyom` a szöveg forrásnyoma:
    (kezdet, vég, Hivas, jel) tartományok (F266); a `jel` vesszővel elválasztott jelzők (`vagott`, `athelyezett`),
    a lap szövegébe és a fajta-térképbe nem számít."""
    __slots__ = ('szoveg', 'tartomanyok', 'nyom')

    def __init__(self, szoveg, tartomanyok, nyom=()):
        self.szoveg = szoveg
        self.tartomanyok = tartomanyok
        self.nyom = nyom


# A CommonMark 6. típusú HTML-blokkjának nyitótagjai: az ilyen tagal kezdődő sort a Markdown nem dolgozza fel.
_HTML_BLOKK_RX = re.compile(
    r'^ {0,3}</?(?:address|article|aside|base|basefont|blockquote|body|caption|center|col|colgroup|dd|details|'
    r'dialog|dir|div|dl|dt|fieldset|figcaption|figure|footer|form|frame|frameset|h[1-6]|head|header|hr|html|'
    r'iframe|legend|li|link|main|menu|menuitem|nav|noframes|ol|optgroup|option|p|param|search|section|summary|'
    r'table|tbody|td|tfoot|th|thead|title|tr|track|ul)(?:[\s/>]|$)', re.IGNORECASE)


def _html_ben(szoveg, hol):
    """A sor `hol` helye HTML-környezetben áll-e: a sor HTML-blokk (`_HTML_BLOKK_RX`), vagy a hely egy nyitott
    tagen belül van (pl. `title="…"` attribútum)."""
    return bool(_HTML_BLOKK_RX.match(szoveg)) or szoveg.rfind('<', 0, hol) > szoveg.rfind('>', 0, hol)


# A CommonMark kódspanja: azonos hosszú backtick-sorozat nyitja és zárja, más backtick nem tapad hozzájuk.
_KODSPAN_RX = re.compile(r'(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)')


def _kodspanban(szoveg, hol):
    """A sor `hol` helye backtick-kódspanon belül áll-e; ott a `\\` betű szerint látszana. (A Mermaid-blokk
    feliratába ma csak igehely és sablonnév kerül, idézet nem: `kapcsolatok.py`, `s7.hely`.)"""
    return any(m.start(2) <= hol < m.end(2) for m in _KODSPAN_RX.finditer(szoveg))


def _idezet_vedve(szoveg, tartomanyok, nyom=()):
    """Az idézett forrásszöveg `*` jele elé `\\` kerül: az adatsor alakja megmarad (pl. a Chain Lineage / BiblIndex
    műcím záró csillaga, „Capita contra Gaium (Apologia)*”), de a Markdown nem olvassa kiemelésnek, és a sablon `*{mu}*`
    dőltje nem törik el. A `\\` szerkezeti jelölés (JELOLES), az idézet tartománya a forrás szövegét fedi.
    HTML-környezetben (`_html_ben`) és kódspanban (`_kodspanban`) a `\\` betű szerint látszana, ott a csillag
    változatlan; nyers HTML-karakterkód nem lehet (`olvasoi_kapu.NYERS_KOD_RX`).
    A forrásnyom is tolódik: az eredeti `p` helyen álló beszúrás a `p`-n vagy után kezdődő tartományt tolja, a
    `p`-t belül átfedő tartomány végét tolja, a `p`-ig érő tartományt nem. Visszatér: (szöveg, fajta-térkép, nyom)."""
    if '*' not in szoveg:
        return szoveg, tartomanyok, nyom
    reszek, uj, hol, beszurasok = [], [], 0, []
    for kezdet, veg, fajta in tartomanyok:
        eleje = kezdet
        if fajta is Fajta.IDEZET:
            for p in range(kezdet, veg):
                if szoveg[p] != '*' or _html_ben(szoveg, p) or _kodspanban(szoveg, p):
                    continue
                if p > eleje:
                    reszek.append(szoveg[eleje:p])
                    uj.append((hol, hol + p - eleje, fajta))
                    hol += p - eleje
                beszurasok.append(p)
                reszek.append('\\')
                uj.append((hol, hol + 1, JELOLES))
                hol += 1
                eleje = p
        if veg > eleje:
            reszek.append(szoveg[eleje:veg])
            uj.append((hol, hol + veg - eleje, fajta))
            hol += veg - eleje
    beszurasok.sort()
    nyom = tuple((x + bisect.bisect_right(beszurasok, x), y + bisect.bisect_left(beszurasok, y), h, jel)
                 for x, y, h, jel in nyom)
    return ''.join(reszek), tuple(uj), nyom


def _megjegyzes_szoveg(proveniencia):
    belso = prov_szoveg(proveniencia)
    if '-->' in belso or '\n' in belso:
        raise SzovegHiba('a megjegyzés szövege nem tartalmazhat megjegyzés-zárót vagy sortörést')
    return '<!-- ' + belso + ' -->'


class Lapiro:
    """A lap sorainak gyűjtője."""

    def __init__(self):
        self._sorok = []

    def sor(self, *darabok):
        """Egy sor a darabokból. Üres hívás üres sort ad."""
        reszek, tartomanyok, nyom, hol = [], [], [], 0
        for darab in darabok:
            if isinstance(darab, Lathato):
                kiirt = kiiras(darab)
                if '\n' in kiirt.szoveg:
                    raise SzovegHiba('a látható szöveg nem tartalmazhat sortörést')
                reszek.append(kiirt.szoveg)
                tartomanyok.extend((hol + k, hol + v, f) for k, v, f in kiirt.tartomanyok)
                nyom.extend((hol + k, hol + v, h, '') for k, v, h in kiirt.nyom)
                hol += len(kiirt.szoveg)
            elif isinstance(darab, Proveniencia):
                szoveg = _megjegyzes_szoveg(darab)
                reszek.append(szoveg)
                tartomanyok.append((hol, hol + len(szoveg), MEGJEGYZES))
                hol += len(szoveg)
            elif isinstance(darab, Jel):
                reszek.append(darab._szoveg)
                tartomanyok.append((hol, hol + len(darab._szoveg), JELOLES))
                hol += len(darab._szoveg)
            else:
                raise SzovegHiba('az író csak Lathato, Proveniencia vagy Jel darabot fogad el, nem ezt: %s'
                                 % type(darab).__name__)
        self._sorok.append(KeszSor(*_idezet_vedve(''.join(reszek), tuple(tartomanyok), tuple(nyom))))

    def ures(self):
        self.sor()

    def cimsor(self, szint, cim):
        if szint not in (1, 2, 3, 4, 5):
            raise SzovegHiba('a címsor szintje 1 és 5 között legyen')
        self.sor(_jel('#' * szint + ' '), cim)

    def tabla_sor(self, cellak):
        """Táblasor; minden cella darabok sora (Lathato vagy Jel)."""
        darabok = [_CELLA_NYIT]
        for i, cella in enumerate(cellak):
            if i:
                darabok.append(_CELLA_KOZ)
            darabok.extend(cella if isinstance(cella, (tuple, list)) else (cella,))
        darabok.append(_CELLA_ZAR)
        self.sor(*darabok)

    def tabla_elvalaszto(self, oszlopok):
        self.sor(_jel('|' + '---|' * oszlopok))

    def kesz(self):
        return tuple(self._sorok)


def lap_szoveg(sorok):
    """A kész sorok egy fájl szövegeként (LF sorvéggel, záró sortöréssel)."""
    return '\n'.join(s.szoveg for s in sorok) + '\n'
