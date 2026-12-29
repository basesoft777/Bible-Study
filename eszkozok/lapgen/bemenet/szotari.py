"""lapgen.bemenet.szotari — a „Szótári háttér” szakasz kisebb bemenetei.

Bemenetek: B52 (a szótári pontok rendje), B29 (a translationWords szócikkei), B30 (a TWOT-számok az OSHL lexikális
indexéből), B31 (a szemantikai domének: SDBH, SDGNT, és az elemzetlen bejegyzések listája), B36 (a héber szavak
versszintű görög társai a Septuagintában), B35 (a Septuaginta szavai versenként: a társulás mértékének nevezője).

A nagy szövegkiadás (B35, B36) soraiból csak az index marad meg (`Bemenet._nagy_index`).
"""
import json
import re
import unicodedata

from lapgen.bemenet import frissesseg
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.szoveg import Strong, prov

NYELV_GOROG, NYELV_HEBER = 'gorog', 'heber'
_SZEREP_OSZLOPOK = ('nyelv', 'sorrend', 'szerep', 'forras', 'allapot')
_NINCS = '—'
_STRONG_ELVALASZTO = '+'
_STRONG_RESZ_RX = re.compile(r'^([HAG])(\d{4})([a-f]?)$')
_ANOMALIA_TIPUS = 'jelentes_nelkul'


def nyelv_kulcs(strong):
    """A szó nyelvének kulcsa a Strong-számból."""
    return NYELV_HEBER if strong.heber else NYELV_GOROG


class Szerepek:
    """A szótári pontok rendje: nyelvenként a saját pontok, és a két nyelv közös (nyelvfüggetlen) pontjai."""

    def __init__(self, nyelvi, kozos):
        self._nyelvi, self._kozos = nyelvi, kozos

    def nyelvi(self, nyelv):
        """A nyelv saját pontjainak sorszámai, növekvő rendben."""
        return self._nyelvi.get(nyelv, ())

    def kozos(self):
        """A nyelvfüggetlen pontok sorszámai, növekvő rendben."""
        return self._kozos


def b52_szerepek(b):
    """B52 — a szótári pontok táblája. Közös (nyelvfüggetlen) az a pont, amelynek a két nyelven ugyanaz a neve, a
    forrása és az állapota; a többi a nyelv saját pontja."""
    tabla = b._tabla('B52', oszlopok=_SZEREP_OSZLOPOK)
    sorok = {}
    for sor in tabla.szotarak():
        if sor['nyelv'] not in (NYELV_GOROG, NYELV_HEBER) or not sor['sorrend'].isdigit():
            raise BemenetHiba('B52: érvénytelen sor: %s / %s' % (sor['nyelv'], sor['sorrend']))
        kulcs = (sor['nyelv'], int(sor['sorrend']))
        if kulcs in sorok:
            raise BemenetHiba('B52: ismétlődő pont: %s / %s' % kulcs)
        sorok[kulcs] = (sor['szerep'], sor['forras'], sor['allapot'])
    kozos = tuple(sorted(n for (nyelv, n), adat in sorok.items()
                         if nyelv == NYELV_GOROG and sorok.get((NYELV_HEBER, n)) == adat))
    nyelvi = {nyelv: tuple(sorted(n for (ny, n) in sorok if ny == nyelv and n not in kozos))
              for nyelv in (NYELV_GOROG, NYELV_HEBER)}
    return Szerepek(nyelvi, kozos)


class TwCikk:
    """A translationWords egy szócikke: az azonosítója, az angol címe és a kötés első Strong-száma (a fordítástábla
    kulcsa)."""
    __slots__ = ('azonosito', 'cim', 'elso_strong')

    def __init__(self, azonosito, cim, elso_strong):
        self.azonosito, self.cim, self.elso_strong = azonosito, cim, elso_strong


def b29_tw(b):
    """B29 — a translationWords szócikkei Strong-szám szerint: {Strong kódja: (TwCikk, …)}, a tábla rendjében."""
    def betolt():
        tabla = b._tabla('B29', oszlopok=('tw_id', 'cim', 'strong'))
        i, c, s = tabla.oszlop('tw_id'), tabla.oszlop('cim'), tabla.oszlop('strong')
        index = {}
        for sor in tabla.sorok:
            strongok = [x for x in sor[s].split(_STRONG_ELVALASZTO) if x]
            for strong in strongok:
                index.setdefault(strong, []).append(
                    TwCikk(sor[i], b.forrasszoveg('B29', 'cim', sor[c], sor[i]), strongok[0]))
        return {k: tuple(v) for k, v in index.items()}
    return b.egyszer('B29', betolt)


def b30_twot(b):
    """B30 — a héber szavak TWOT-számai: {Strong kódja: (szám, …)}, rendezve, ismétlés nélkül; idézhető
    forrásszövegként (a szám a forrás saját jelölése, pl. `638c`)."""
    def betolt():
        tabla = b._tabla('B30', oszlopok=('strong', 'twot'))
        s, t = tabla.oszlop('strong'), tabla.oszlop('twot')
        index = {}
        for sor in tabla.sorok:
            if sor[t] and sor[t] != _NINCS:
                index.setdefault(sor[s], set()).add(sor[t])
        return {k: tuple(b.forrasszoveg('B30', 'twot', szam, k) for szam in sorted(v)) for k, v in index.items()}
    return b.egyszer('B30', betolt)


class Domenek:
    """A szemantikai domének szavanként (a domén kódja és angol neve), és az elemzetlen bejegyzések."""

    def __init__(self, b, domenek, anomaliak):
        self._b, self._domenek, self._anomaliak = b, domenek, anomaliak

    def domenek(self, strong):
        """[(domén kódja, angol név)] a kód rendjében; a név a kód első sorából."""
        return tuple((kod, self._b.forrasszoveg('B31', 'domen', nev, strong))
                     for kod, nev in self._domenek.get(strong.kod, ()))

    def anomaliak(self, strong):
        """A szóhoz illő elemzetlen (jelentés nélküli) szótári bejegyzések belső leírása."""
        return tuple(self._b.belso('B31', 'anomalia', leiras) for leiras in self._anomaliak.get(strong.kod, ()))


def _anomalia_strongok(nyers_ertek):
    """Az elemzetlen bejegyzés Strong-részei a betűutótag nélkül, a `H`/`G` előtagra hozva (az arámi `A` előtag a
    héber szótár része)."""
    try:
        lista = json.loads(nyers_ertek)
    except (ValueError, TypeError):
        return set()
    ki = set()
    for elem in lista if isinstance(lista, list) else ():
        for resz in (elem.split(_STRONG_ELVALASZTO) if isinstance(elem, str) else ()):
            m = _STRONG_RESZ_RX.match(resz)
            if m:
                ki.add(('G' if m.group(1) == 'G' else 'H') + m.group(2))
    return ki


def b31_domenek(b):  # ok: NINCS
    """B31 — a szemantikai domének (a héber és a görög UBS-szótár doménjei) és az elemzetlen bejegyzések."""
    def betolt():
        heber_ut, gorog_ut, anomalia_ut = b._utvonalak('B31')
        domenek = {}
        for utvonal in (heber_ut, gorog_ut):
            tabla = b._tabla('B31', utvonal=utvonal, oszlopok=('strong', 'domen_kod', 'domen'))
            s, k, d = tabla.oszlop('strong'), tabla.oszlop('domen_kod'), tabla.oszlop('domen')
            for sor in tabla.sorok:
                if sor[k] and sor[k] != _NINCS:
                    domenek.setdefault(sor[s], {}).setdefault(sor[k], sor[d])
        tabla = b._tabla('B31', utvonal=anomalia_ut, oszlopok=('szotar', 'entry_id', 'lemma', 'tipus', 'nyers_ertek'))
        anomaliak = {}
        for sor in tabla.szotarak():
            if sor['tipus'] != _ANOMALIA_TIPUS:
                continue
            for strong in _anomalia_strongok(sor['nyers_ertek']):
                anomaliak.setdefault(strong, []).append(
                    '%s %s %s %s' % (sor['szotar'], sor['entry_id'], sor['lemma'], sor['nyers_ertek']))
        return Domenek(b, {s: tuple(sorted(kodok.items())) for s, kodok in domenek.items()},
                       {s: tuple(v) for s, v in anomaliak.items()})
    return b.egyszer('B31', betolt)


class LxxParok:
    """A héber szavak versszintű görög társai a Septuagintában: szavanként a versek, és versenként az ott álló
    görög tartalmi szavak."""

    def __init__(self, b, szavak, proveniencia):
        self._b, self._szavak, self._proveniencia = b, szavak, proveniencia
        self._ellenorzott = set()

    def versek(self, strong):
        """{vers: (görög Strong-kód, …)} a héber szóra; None, ha a táblában a szónak nincs sora. Frissességi kapu
        (GK-03): a szó versei a mai héber szövegben is hordozzák a szót."""
        versek = self._szavak.get(strong.kod)
        if versek is not None and strong.kod not in self._ellenorzott:
            from lapgen.bemenet.szavak import b08_tahot
            szoveg = b08_tahot(self._b)
            frissesseg.lefedettseg_b36(strong.kod, versek, lambda v: [s[0] for s in szoveg.sorok(v)])
            self._ellenorzott.add(strong.kod)
        return versek

    def proveniencia(self, strong):
        """A szó sorainak proveniencia-sora (az első soré), belső szövegként; None, ha nincs sora."""
        nyers = self._proveniencia.get(strong.kod)
        return self._b.belso('B36', 'proveniencia', nyers) if nyers is not None else None


    def proveniencia_szo_nelkul(self, strong):  # ok: NINCS
        """A proveniencia-sor a `heber_strong=` tag nélkül (a régi 4.6 a szót kivágta), megjegyzésbe való
        proveniencia-szövegként; None, ha nincs sor."""
        nyers = self._proveniencia.get(strong.kod)
        if nyers is None:
            return None
        return prov('{}', self._b.belso('B36', 'proveniencia', _HEBER_STRONG_TAG_RX.sub('', nyers)))


_HEBER_STRONG_TAG_RX = re.compile(r' \| heber_strong=H\d{4}')


def _parok_index(fajlok):
    szavak, proveniencia = {}, {}
    for utvonal, fejlec, sorok in fajlok:
        try:
            h, i, g, p = (fejlec.index(o) for o in ('heber_strong', 'igehely', 'gorog_strong', 'proveniencia'))
        except ValueError:
            raise BemenetHiba('B36 (%s): hiányzó oszlop (heber_strong, igehely, gorog_strong, proveniencia)'
                              % utvonal) from None
        for sor in sorok:
            versek = szavak.setdefault(sor[h], {})
            proveniencia.setdefault(sor[h], sor[p] if len(sor) > p else '')
            gorogok = versek.setdefault(sor[i], [])
            if sor[g]:
                gorogok.append(sor[g])
    return {s: {v: tuple(gs) for v, gs in versek.items()} for s, versek in szavak.items()}, proveniencia


def b36_lxx_parok(b):
    """B36 — a héber szavak versszintű görög társai (generált tábla a Septuaginta szövegéből)."""
    def betolt():
        szavak, proveniencia = b._nagy_index('B36', b._utvonalak('B36'), _parok_index)
        return LxxParok(b, szavak, proveniencia)
    return b.egyszer('B36', betolt)


def _versszam_index(fajlok):
    versek = {}
    for utvonal, fejlec, sorok in fajlok:
        if 'igehely_lxx' not in fejlec:
            continue   # a könyvtár segédtáblája (fejezet- és versdöntések), nem a szöveg egy könyve
        try:
            s, lxx, karoli = (fejlec.index(o) for o in ('strong', 'igehely_lxx', 'igehely_karoli'))
        except ValueError:
            raise BemenetHiba('B35 (%s): hiányzó oszlop (strong, igehely_lxx, igehely_karoli)' % utvonal) from None
        for sor in sorok:
            if len(sor) > s and sor[s].isdigit():
                versek.setdefault(int(sor[s]), set()).add(sor[lxx] or sor[karoli])
    return {Strong('G%04d' % szam).kod: len(v) for szam, v in versek.items()}


def b35_lxx_szo_versszam(b):
    """B35 — a Septuaginta minden görög szavára: hány versben áll ({görög Strong-kód: versszám}). Ez a társulás
    mértékének nevezője. A szövegkiadás könyvenkénti fájljaiból csak ez a szám marad meg."""
    def betolt():
        utvonalak = b._utvonalak('B35')
        if not utvonalak:
            raise BemenetHiba('B35: a Septuaginta szövegkiadásának egyetlen fájlja sincs meg')
        return b._nagy_index('B35', utvonalak, _versszam_index)
    return b.egyszer('B35', betolt)


def _lemma_index(fajlok):
    lemmak = {}
    for utvonal, fejlec, sorok in fajlok:
        if 'igehely_lxx' not in fejlec:
            continue   # a könyvtár segédtáblája (fejezet- és versdöntések), nem a szöveg egy könyve
        try:
            s, l = fejlec.index('strong'), fejlec.index('lemma')
        except ValueError:
            raise BemenetHiba('B35 (%s): hiányzó oszlop (strong, lemma)' % utvonal) from None
        for sor in sorok:
            if len(sor) > l and sor[s].isdigit():
                lemmak.setdefault(Strong('G%04d' % int(sor[s])).kod, sor[l])
    return lemmak


def lxx_lemmak(b):
    """B35 — a Septuaginta görög szavainak lemmája Strong-számonként ({görög Strong-kód: lemma}; a könyvenkénti
    fájlok rendjében az első), a 9. szakasz LXX-alapvonalának szócsaládjához (a régi `_lxx_lemma`)."""
    def betolt():
        return b._nagy_index('B35', b._utvonalak('B35'), _lemma_index)
    return b.egyszer('B35:lemma', betolt)


_SECE_OSZLOPOK = ('Strong_padded', 'Teljes_szocikk')
_SECE_MEZO_RX = {'G': re.compile(r'\sHebrew:\s(.*?)\sDerivation:'), 'H': re.compile(r'\sGreek:\s(.*?)\sDerivation:')}
_SECE_CIMSZO_VEG = ' ('
# A SECE szólistájának forráshibái (F241 D19, F286 H:1216) a B82 javítótáblában (SEMA 2.95); a sorok indoklása ott áll.
_SECE_JAVITAS_OSZLOPOK = ('strong', 'forras_alak', 'javitott_alak', 'indoklas', 'proveniencia')
_SECE_JAVITAS_STRONG_RX = re.compile(r'^[GH]\d{4}$')
_SECE_JAVITAS_PROV_RX = re.compile(r'^(manual|scope=[^|]+\| forras=[^|]+\| ts=\S.*)$')
# A SECE betűcsere-ítéletei (SEMA 2.96): ítélettábla, nem javítás; a lapgen nem olvassa, a folt-számláló hívja.
_SECE_ITELET_OSZLOPOK = ('strong', 'sece_alak', 'macula_alak', 'itelet', 'indoklas', 'proveniencia')
_SECE_ITELETEK = ('nem_hiba', 'nem_eldontheto')
_SECE_ITELET_STRONG_RX = re.compile(r'^G\d{4}$')   # a görög kötet szócikke (a betűcsere-ok csak ott mér)
# A SECE homonim-alsor gyanúinak ítéletei (SEMA 2.97, DT-F241tmf): ítélettábla, a lapgen nem olvassa.
_HOMONIM_ITELET_OSZLOPOK = ('gorog_strong', 'heber_strong', 'b15_entry_id', 'itelet', 'indoklas', 'proveniencia')
# A B17 pontcím-gyanúinak ítéletei (SEMA 2.98, DT-F241tmf): ítélettábla, a lapgen nem olvassa.
_PONTCIM_ITELET_OSZLOPOK = ('strong', 'sorszam', 'bdb_id', 'utvonal', 'pontcim_alak', 'itelet', 'indoklas',
                            'proveniencia')
_PONTCIM_ITELETEK = ('hiba', 'alak_szerkezeti', 'kontextusfuggo', 'nem_eldontheto')
_SECE_ALSOR_OSZLOPOK = ('gorog_strong', 'heber_strong', 'b15_entry_id', 'forras', 'indok')
_ALAP_HOSSZ = 5
_SZARMAZAS_RX = re.compile(r'\((G\d{4})\)')


def nfc(szoveg):
    return unicodedata.normalize('NFC', szoveg.strip())


class Sece:
    """A kétnyelvű szótár (SECE): szavanként a másik nyelvi megfelelők listája, és a szócikkek címszavai."""

    def __init__(self, b, megfelelok, cimszavak, alsorok, kivetelek=None):
        self._b, self._megfelelok, self.cimszavak, self.alsorok = b, megfelelok, cimszavak, alsorok
        self._kivetelek = kivetelek or {}

    def kivetel(self, strong):
        """(a forrás listájának elemszáma, a javítás által kivett elemek száma) a szóra, ha a javítás (B82, üres
        javított alak) vett ki elemet; különben None (DT-F241dno, 3.)."""
        return self._kivetelek.get(strong.kod)

    def alsor(self, gorog_strong, heber_strong):
        """Forrásolt G–H → B15 alsor-kapcsolat; hiányzó kapcsolatnál None, default fallback marad."""
        return self.alsorok.get((gorog_strong, heber_strong))

    def megfelelok(self, strong):
        """A szó másik nyelvi megfelelői a szótár rendjében, ismétlés nélkül, idézhető forrásszövegként; None, ha a
        szótárnak nincs szócikke a szóra, vagy a szócikkben nincs megfelelő-lista."""
        lista = self._megfelelok.get(strong.kod)
        if not lista:
            return None
        return tuple(self._b.forrasszoveg('B28', 'megfelelo', szo, strong) for szo in lista)


def sece_javitas_ertelmez(szoveg):
    """A SECE-javítótábla (SEMA 2.95) szövegéből {(Strong, a forrás alakja): a javított alak}. Tiszta függvény (fájlt
    nem nyit): a lapgen a B82-n át, a folt-számláló a tábla saját olvasásával hívja. A `#`-sorok és az üres sorok
    kimaradnak; a mezők `split('\\t')`-vel, változatlanul (a kulcs a SECE-listaelem pontos alakja). Az üres
    `javitott_alak` kivétel: az elem a listából kimarad (DT-F241dnm, #21), ezért ilyenkor is kötelező az indoklás. Hibás
    fejléc, mezőszám, Strong-szám, üres forrásalak, azonos vagy szóközzel szegélyezett alak, üres indoklás, hibás
    proveniencia és ismétlődő kulcs: BemenetHiba."""
    fejlec, ki = None, {}
    for n, sor in enumerate(szoveg.split('\n'), 1):
        sor = sor.rstrip('\r')
        if not sor.strip() or sor.startswith('#'):
            continue
        mezok = sor.split('\t')
        if fejlec is None:
            fejlec = tuple(mezok)
            if fejlec != _SECE_JAVITAS_OSZLOPOK:
                raise BemenetHiba('B82: hibás fejléc: %r (várt: %r)' % (fejlec, _SECE_JAVITAS_OSZLOPOK))
            continue
        if len(mezok) != len(fejlec):
            raise BemenetHiba('B82 %d. sor: %d mező, %d várt: %r' % (n, len(mezok), len(fejlec), sor))
        strong, forras_alak, javitott, indoklas, proveniencia = mezok
        if not _SECE_JAVITAS_STRONG_RX.match(strong):
            raise BemenetHiba('B82 %d. sor: hibás Strong-szám: %r' % (n, strong))
        if not forras_alak or forras_alak != forras_alak.strip() or javitott != javitott.strip():
            raise BemenetHiba('B82 %d. sor: üres forrásalak, vagy szóközzel kezdődő/végződő alak: %r' % (n, sor))
        if forras_alak == javitott:
            raise BemenetHiba('B82 %d. sor: a javított alak azonos a forrás alakjával: %r' % (n, sor))
        if not indoklas.strip():
            raise BemenetHiba('B82 %d. sor: üres indoklás: %r' % (n, sor))
        if not _SECE_JAVITAS_PROV_RX.match(proveniencia):
            raise BemenetHiba('B82 %d. sor: hibás proveniencia (`manual` vagy `scope=… | forras=… | ts=…`): %r'
                              % (n, proveniencia))
        if (strong, forras_alak) in ki:
            raise BemenetHiba('B82 %d. sor: ismétlődő kulcs: %r' % (n, (strong, forras_alak)))
        ki[(strong, forras_alak)] = javitott
    if fejlec is None:
        raise BemenetHiba('B82: nincs fejlécsor')
    return ki


def _itelet_tabla(szoveg, nev, oszlopok, kulcs_db, iteletek, mezo_hiba):
    """A kézi ítélettáblák közös értelmezője: {a kulcsoszlopok (az első `kulcs_db`) értéke: a többi mező, sorrendben}.
    A `#`-sorok és az üres sorok kimaradnak; a mezők `split('\\t')`-vel, változatlanul (az alak bájtra nyers, NFC
    nélkül). Közös kapuk: a fejléc pontosan `oszlopok`; a mezőszám; minden kulcsmező nem üres és nincs szélső szóköze;
    az `itelet` a megengedettek egyike; az `indoklas` nem üres; a `proveniencia` `manual` vagy `scope=… | forras=… |
    ts=…`; a kulcs nem ismétlődik. A `mezo_hiba(mezők szótára)` a tábla saját mezőkapuja: hibaszöveg vagy None.
    Hibánál BemenetHiba."""
    fejlec, ki = None, {}
    for n, sor in enumerate(szoveg.split('\n'), 1):
        sor = sor.rstrip('\r')
        if not sor.strip() or sor.startswith('#'):
            continue
        mezok = sor.split('\t')
        if fejlec is None:
            fejlec = tuple(mezok)
            if fejlec != oszlopok:
                raise BemenetHiba('%s: hibás fejléc: %r (várt: %r)' % (nev, fejlec, oszlopok))
            continue
        if len(mezok) != len(fejlec):
            raise BemenetHiba('%s %d. sor: %d mező, %d várt: %r' % (nev, n, len(mezok), len(fejlec), sor))
        m = dict(zip(fejlec, mezok))
        kulcs = tuple(mezok[:kulcs_db])
        if any(not k or k != k.strip() for k in kulcs):
            raise BemenetHiba('%s %d. sor: üres vagy szóközzel kezdődő/végződő kulcsmező: %r' % (nev, n, sor))
        hiba = mezo_hiba(m)
        if hiba:
            raise BemenetHiba('%s %d. sor: %s: %r' % (nev, n, hiba, sor))
        if m['itelet'] not in iteletek:
            raise BemenetHiba('%s %d. sor: az ítélet %r, várt: %s' % (nev, n, m['itelet'], ' / '.join(iteletek)))
        if not m['indoklas'].strip():
            raise BemenetHiba('%s %d. sor: üres indoklás: %r' % (nev, n, sor))
        if not _SECE_JAVITAS_PROV_RX.match(m['proveniencia']):
            raise BemenetHiba('%s %d. sor: hibás proveniencia (`manual` vagy `scope=… | forras=… | ts=…`): %r'
                              % (nev, n, m['proveniencia']))
        if kulcs in ki:
            raise BemenetHiba('%s %d. sor: ismétlődő kulcs: %r' % (nev, n, kulcs))
        ki[kulcs] = tuple(mezok[kulcs_db:])
    if fejlec is None:
        raise BemenetHiba('%s: nincs fejlécsor' % nev)
    return ki


def _sece_itelet_mezok(m):
    if not _SECE_ITELET_STRONG_RX.match(m['strong']):
        return 'hibás Strong-szám (görög, `G####`)'
    return None


def sece_itelet_ertelmez(szoveg):
    """A SECE betűcsere-ítéleteinek táblája (`sece_betucsere_itelet.tsv`, SEMA 2.96) szövegéből
    {(Strong, a SECE alakja, a Macula alakja): (ítélet, indoklás, proveniencia)}. Tiszta függvény (fájlt nem nyit; a
    lapgen nem olvassa, a folt-számláló hívja). A `sece_alak` nyers (NFC nélkül), mint a B82 `forras_alak`-ja. Hibás
    fejléc, mezőszám, Strong-kód, ítélet, üres vagy szóközzel szegélyezett alak, üres indoklás, hibás proveniencia és
    ismétlődő kulcs: BemenetHiba."""
    return _itelet_tabla(szoveg, 'SECE-ítélet', _SECE_ITELET_OSZLOPOK, 3, _SECE_ITELETEK, _sece_itelet_mezok)


def _homonim_itelet_mezok(m):
    if not re.fullmatch(r'G\d{4}', m['gorog_strong']) or not re.fullmatch(r'H\d{4}', m['heber_strong']):
        return 'hibás Strong-pár (`G####`, `H####`)'
    if not re.fullmatch(re.escape(m['heber_strong']) + r'[A-Za-z]?', m['b15_entry_id']):
        return 'a `b15_entry_id` nem a `heber_strong` kódjával kezdődik (`H####` vagy `H####<betű>`)'
    return None


def sece_homonim_itelet_ertelmez(szoveg):
    """A SECE homonim-alsor gyanúinak ítélettáblája (`sece_homonim_itelet.tsv`, SEMA 2.97) szövegéből
    {(görög Strong, héber Strong, B15 entry_id): (ítélet, indoklás, proveniencia)}. Tiszta függvény (fájlt nem nyit;
    a lapgen nem olvassa). Az `entry_id` a B81 szabályával: a héber Strong kódja, legfeljebb egy betűvel. Hibás fejléc,
    mezőszám, Strong-pár, entry_id, ítélet, üres indoklás, hibás proveniencia és ismétlődő kulcs: BemenetHiba."""
    return _itelet_tabla(szoveg, 'SECE-homonim-ítélet', _HOMONIM_ITELET_OSZLOPOK, 3, _SECE_ITELETEK,
                         _homonim_itelet_mezok)


def _pontcim_itelet_mezok(m):
    if not re.fullmatch(r'H\d{4}[a-z]?', m['strong']) or not re.fullmatch(r'[1-9]\d*', m['sorszam']):
        return 'hibás kulcs (`strong`: `H####`, `sorszam`: pozitív egész)'
    if m['bdb_id'] and not re.fullmatch(r'BDB\d+', m['bdb_id']):
        return 'hibás `bdb_id` (üres vagy `BDB<szám>`)'
    if not m['utvonal'] or m['utvonal'] != m['utvonal'].strip():
        return 'üres vagy szóközzel szegélyezett `utvonal`'
    if not m['pontcim_alak'] or m['pontcim_alak'] != m['pontcim_alak'].strip():
        return 'üres vagy szóközzel szegélyezett `pontcim_alak`'
    return None


def pontcim_itelet_ertelmez(szoveg):
    """A B17 pontcím-gyanúinak ítélettáblája (`pontcim_itelet.tsv`, SEMA 2.98) szövegéből
    {(Strong, sorszám): (bdb_id, útvonal, a pontcím alakja, ítélet, indoklás, proveniencia)}. A kulcs a
    `bdb_szakasz_hu.tsv` sorának azonosítója (`strong` + `sorszam`, a mai adaton egyedi); a `bdb_id` és az `utvonal`
    ugyanannak a sornak a tanúja (a hívó veti össze a táblával), a `pontcim_alak` bájtra nyers. Tiszta függvény (fájlt
    nem nyit; a lapgen nem olvassa). Hibás fejléc, mezőszám, kulcs, `bdb_id`, `utvonal`, alak, ítélet, üres indoklás,
    hibás proveniencia és ismétlődő kulcs: BemenetHiba."""
    return _itelet_tabla(szoveg, 'pontcím-ítélet', _PONTCIM_ITELET_OSZLOPOK, 2, _PONTCIM_ITELETEK,
                         _pontcim_itelet_mezok)


def b82_sece_javitas(b):
    """B82 — a SECE szólistájának forráshibái: {(Strong, a forrás alakja): a javított alak; üres: az elem kimarad}
    (SEMA 2.95)."""
    return b.egyszer('B82', lambda: sece_javitas_ertelmez(b._szoveg('B82')))


def b28_sece(b):  # ok: DT1370
    """B28 — a kétnyelvű szótár (SECE) görög és héber kötete: a görög szócikk `Hebrew:`, a héber szócikk `Greek:`
    mezőjének szólistája, és a szócikkek címszava (a szócikk szövegének eleje az első zárójelig)."""
    def betolt():
        megfelelok, cimszavak, kivetelek = {}, [], {}
        javitas = b82_sece_javitas(b)
        for utvonal in b._utvonalak('B28'):
            tabla = b._tabla('B28', utvonal=utvonal, oszlopok=_SECE_OSZLOPOK)
            st, sz = (tabla.oszlop(o) for o in _SECE_OSZLOPOK)
            for sor in tabla.sorok:
                cimszavak.append((sor[sz].split(_SECE_CIMSZO_VEG)[0], sor[st]))
                m = _SECE_MEZO_RX[sor[st][0]].search(sor[sz]) if sor[st][:1] in _SECE_MEZO_RX else None
                if not m:
                    continue
                lista = []
                forras = [e.strip() for e in m.group(1).split(',') if e.strip()]
                kivett = 0
                for nyers in forras:
                    elem = javitas.get((sor[st], nyers), nyers)
                    if not elem:
                        kivett += 1
                    elif elem not in lista:
                        lista.append(elem)
                if kivett:
                    kivetelek[sor[st]] = (len(forras), kivett)
                if lista:
                    megfelelok[sor[st]] = tuple(lista)
        alsorok = b81_sece_homonim_alsor(b)
        return Sece(b, megfelelok, tuple(cimszavak), alsorok, kivetelek)
    return b.egyszer('B28', betolt)


def b81_sece_homonim_alsor(b):
    """B81 — forrásolt G–H Strong-pár → B15 `entry_id` kapcsolat; egy pár csak egyszer, indoklással szerepelhet."""
    def betolt():
        tabla = b._tabla('B81', oszlopok=_SECE_ALSOR_OSZLOPOK)
        alsorok = {}
        for sor in tabla.sorok:
            kulcs = sor[tabla.oszlop('gorog_strong')], sor[tabla.oszlop('heber_strong')]
            entry_id = sor[tabla.oszlop('b15_entry_id')]
            forras = sor[tabla.oszlop('forras')]
            indok = sor[tabla.oszlop('indok')]
            if not (re.fullmatch(r'G\d{4}', kulcs[0]) and re.fullmatch(r'H\d{4}', kulcs[1])
                    and re.fullmatch(re.escape(kulcs[1]) + r'[A-Za-z]?', entry_id)
                    and forras.strip() and indok.strip()):
                raise BemenetHiba('B81: hibás vagy nem bizonyított SECE-alsor kapcsolat: %r' % (sor,))
            if kulcs in alsorok:
                raise BemenetHiba('B81: ismétlődő SECE-alsor kapcsolat: %r' % (kulcs,))
            alsorok[kulcs] = entry_id
        return alsorok
    return b.egyszer('B81', betolt)


def b42_szarmazas(b):
    """B42 — a Strong-szótár származtatás-mezőjében hivatkozott görög Strong-szám: {Strong kódja: a hivatkozott
    Strong kódja} (a szócsalád megállapításához)."""
    def betolt():
        tabla = b._tabla('B42', oszlopok=('Strong-szám', 'Gyök/Származtatás'))
        s, g = tabla.oszlop('Strong-szám'), tabla.oszlop('Gyök/Származtatás')
        ki = {}
        for sor in tabla.sorok:
            m = _SZARMAZAS_RX.search(sor[g])
            if m:
                ki[sor[s]] = m.group(1)
        return ki
    return b.egyszer('B42', betolt)


def lemma_strong_index(b, lemmak):
    """A szóalak → Strong-számok index: a rövid szótárak lemmáiból (`lemmak`: {Strong kódja: (lemma, átírás)}) és a
    kétnyelvű szótár címszavaiból; a kulcs az alak NFC-alakja, az érték a betűutótag nélküli Strong-kódok rendezve.
    A kétnyelvű szótár megfelelő-listája csak a szóalakot adja: a Strong-szám ebből párosul (több találatnál mind)."""
    def epit():
        index = {}
        for strong, (lemma, _atiras) in lemmak.items():
            index.setdefault(nfc(lemma), set()).add(strong[:_ALAP_HOSSZ])
        for cimszo, strong in b28_sece(b).cimszavak:
            if nfc(cimszo):
                index.setdefault(nfc(cimszo), set()).add(strong[:_ALAP_HOSSZ])
        return {alak: tuple(sorted(strongok)) for alak, strongok in index.items()}
    return b.egyszer('lemma_strong_index', epit)
