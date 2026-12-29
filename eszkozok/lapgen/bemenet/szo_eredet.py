"""lapgen.bemenet.szo_eredet — a 4.8 pont (Nyelvi háttér) szó-eredet sorainak bemenete (F263, DT1040).

A szó eredetét a közös kiolvasó adja (`eszkozok/szo_eredet.py`, F262: `kiolvas(strong, csalad=False)`), a generátor nem
számol újra. A kiolvasó tábláit a jegyzék bemenetei nyitják (B42 Strong-szótár, B30 OSHL, B26 LSJ, B79 Thayer), így az
olvasás a naplóba és a bemenet-hash őrbe kerül; a kiolvasó ugyanazt a mappát olvassa (`konkordancia/`).

Forrásonként egy állítás, és a hallgatás is állítás (`CLAUDE.md` 3. szabály):
  héber:  Strong (a „from H…” egy lépés), a gyök: az OSHL gyöke (a BDB-azonosítóval kötve, de OSHL-ként megnevezve,
          F241-KI16.6), ennek híján a BDB szócikkfejének gyöke;
  görög:  Strong (G-számos hivatkozás), Thayer, LSJ (a szócikk fejének zárójeles eredete).

A Thayer- és az LSJ-fej zárójel-kinyerése a kiolvasóban heurisztika (F262 jelentés: az LSJ-sorok kb. harmada nem
eredet, a Thayerből 40-ből 4–5 hamis). A lapra csak a gépi szűrő átengedte állítás kerül: a zárójel kizárólag görög
szótári alakok felsorolása (opcionális „from” előtaggal), minden alak Strong-szótári címszó, és egyik sem a szó saját
alakja. Ami nem megy át, az állításként „szűrt” hallgatás: a lap kimondja, hogy a szótár megjegyzést tesz, de azt a
gép nem tudja megbízhatóan eredetként olvasni (nem zaj, és nem csend).

A nyers szöveg csak `Forrasszoveg` burkolóban hagyja el a réteget; az összevetés kulcsai (`kulcsok`) belső értékek.
"""
import dataclasses
import enum
import re
import unicodedata
from typing import Optional, Tuple

import szo_eredet as kiolvaso

from lapgen.bemenet import gerinc as gerinc_be
from lapgen.bemenet.jegyzek import BemenetHiba
from lapgen.szoveg import Strong

B_STRONG, B_OSHL, B_LSJ, B_THAYER = 'B42', 'B30', 'B26', 'B79'
_STRONG_OSZLOPOK = ('Strong-szám', 'Szótő')
_SZOCIKK_OSZLOPOK = ('Strong_padded', 'Teljes_szocikk')
_OSHL_OSZLOPOK = ('strong', 'gyok', 'oshl_id', 'etym_tipus', 'etym_cel', 'bdb_id', 'lemma')

_GOROG = r'[Ͱ-Ͽἀ-῿]{2,}'
_GOROG_LISTA = re.compile(r'^(?:from\s+)?(%s)((?:(?:\s*,\s*|\s+and\s+|\s+or\s+)%s)*)$' % (_GOROG, _GOROG))
_GOROG_SZO = re.compile(_GOROG)
_GOROG_BARMELY = re.compile(r'[Ͱ-Ͽἀ-῿]+')   # a Strong szóval megnevezett eredeténél az egybetűs alak (α, fosztóképző) is szó
# a zárójel elején álló görög szavak felsorolása, utána angol glossza vagy megjegyzés („ψύχω, to breathe, blow”); a
# tagokat vessző vagy „and” köti („κατά and ἄρα, cf. German …”, F241-KI16.6 EREDET-SZURO); a „vagy” (or) nem: az
# alternatív eredet, nem összetétel, és az ág a Strong-származtatás pontos megerősítését kéri
_GOROG_ELEJE = re.compile(r'^(?:from\s+)?(%s(?:(?:\s*,\s*|\s+and\s+)%s)*)\s*(?:,|;|$)' % (_GOROG, _GOROG))
_MAX_ALAK = 4


class Forras(enum.Enum):
    STRONG = 'strong'
    BDB_GYOK = 'bdb_gyok'     # a BDB szócikkfejének gyöke (B18)
    OSHL_GYOK = 'oshl_gyok'   # az OSHL gyöke: a BDB-azonosítóval kötve, de nem a BDB szövege (F241-KI16.6 OSHL-BDB)
    THAYER = 'thayer'
    LSJ = 'lsj'


class Hallgatas(enum.Enum):
    """Miért nincs állítás: a forrás nem nevez meg eredetet (`NINCS`), vagy a szócikk feje megjegyzést tesz, de a
    gépi szűrő nem tudta megbízható eredetként olvasni (`SZURT`)."""
    NINCS = 'nincs'
    SZURT = 'szurt'
    NINCS_SZOCIKK = 'nincs_szocikk'   # a szótár táblájában nincs szócikk a szóhoz (nem a fej hallgat)


@dataclasses.dataclass(frozen=True)
class Allitas:
    """Egy forrás állítása a szó eredetéről. `tartalom` az idézhető szöveg (állításnál), `hallgatas` az ok (hallgatásnál);
    pontosan az egyik áll. A `kulcsok` az összevetés belső kulcsai (a lapon nem jelennek meg)."""
    forras: Forras
    tartalom: Optional[object]
    hallgatas: Optional[Hallgatas]
    kulcsok: frozenset


@dataclasses.dataclass(frozen=True)
class SzoEredet:
    strong: Strong
    allitasok: Tuple[Allitas, ...]


def norm_gorog(szoveg):
    return kiolvaso.norm_gorog(szoveg)


_HEBER_FINALIS = str.maketrans('ךםןףץ', 'כמנפצ')


def norm_heber(szoveg):
    """Magánhangzó- és jelölésmentes mássalhangzó-váz (a sin/szin pont és a hangjelölés nélkül; a végső betű normál)."""
    d = unicodedata.normalize('NFD', szoveg)
    return ''.join(c for c in d if not unicodedata.combining(c) and 'א' <= c <= 'ת').translate(_HEBER_FINALIS)


def zarojel_szuro(zarojel, sajat_lemma, cimszavak, megerosites=frozenset()):
    """A Thayer-/LSJ-fej zárójelének gépi szűrője. Az átengedett alakok listáját adja (a forrás írásmódjával), vagy
    None, ha a zárójel nem tiszta eredet-felsorolás. Szabály: (1) a zárójel kizárólag görög szavak felsorolása
    (vessző, „and”, „or”), legfeljebb egy „from” előtaggal; (2) legfeljebb 4 alak (`_MAX_ALAK`); (3) minden alak Strong-szótári
    címszó (a ragozott alak és a jegyzet kiesik); (4) egyik sem a szó saját alakja. `cimszavak`: a normalizált
    görög Strong-címszavak halmaza. Kivétel az (1) alól: ha a zárójel görög szavakkal kezdődik, és ezek (normalizálva)
    pontosan a Strong-származtatás szavai (`megerosites`), a Thayer/LSJ megerősíti a Strongot, és a kezdő szavak
    állnak a lapon (a glossza nem; „ψύχω, to breathe, blow”)."""
    if not zarojel:
        return None
    m = _GOROG_LISTA.match(zarojel.strip())
    if m is None:
        eleje = _GOROG_ELEJE.match(zarojel.strip())
        if eleje is None or not megerosites:
            return None
        alakok = _GOROG_SZO.findall(eleje.group(1))
        if frozenset(norm_gorog(a) for a in alakok) != megerosites or norm_gorog(sajat_lemma) in megerosites:
            return None
        return alakok
    alakok = _GOROG_SZO.findall(zarojel)
    if not alakok or len(alakok) > _MAX_ALAK:
        return None
    sajat = {norm_gorog(sajat_lemma)} | {norm_gorog(t) for t in _GOROG_SZO.findall(sajat_lemma)}   # a többszavas címszó tagjai is
    for alak in alakok:
        n = norm_gorog(alak)
        if n not in cimszavak or n in sajat:
            return None
    return alakok


def _tablak_naplozasa(b, heber):
    """A kiolvasó tábláinak olvasása a jegyzéken át (napló, hash): héberül a Strong-szótár és az OSHL, görögül a
    Strong-szótár, az LSJ és a Thayer. A Strong-címszavak (görög) halmazát adja."""
    strong = b._tabla(B_STRONG, oszlopok=_STRONG_OSZLOPOK)
    if heber:
        b._tabla(B_OSHL, oszlopok=_OSHL_OSZLOPOK)
        return frozenset()
    b._tabla(B_LSJ, oszlopok=_SZOCIKK_OSZLOPOK)
    b._tabla(B_THAYER, oszlopok=_SZOCIKK_OSZLOPOK)
    s, sz = strong.oszlop('Strong-szám'), strong.oszlop('Szótő')
    return frozenset(norm_gorog(sor[sz]) for sor in strong.sorok if sor[s].startswith('G'))


def _sorok(eredmeny, forras, cimke):
    return [s for s in eredmeny['sorok'] if s['forras'] == forras and s['cimke'].startswith(cimke)]


def b79_szo_eredet(b, strong):  # ok: DT1040
    """B42+B30+B26+B79 — egy Strong-szám eredetállításai forrásonként (l. a modul leírását)."""
    azonosito = 'B79'   # a jegyzék sora (B_THAYER): a Thayer-tábla az eredetsor bemenete
    if not isinstance(strong, Strong):
        raise BemenetHiba('%s: Strong-szám kell, nem %s' % (azonosito, type(strong).__name__))
    cimszavak = b.egyszer('szo_eredet_cimszavak_%s' % ('h' if strong.heber else 'g'),
                          lambda: _tablak_naplozasa(b, strong.heber))
    try:
        e = kiolvaso.kiolvas(strong.kod, konk=b._teljes_utvonal('konkordancia'), csalad=False)
    except ValueError as hiba:
        raise BemenetHiba('%s: %s' % (azonosito, hiba)) from None
    if strong.heber:
        allitasok = _heber(b, strong, e)
    else:
        allitasok = _gorog(b, strong, e, cimszavak)
    _kiolvaso_egyezes(e, allitasok, strong)
    return SzoEredet(strong, tuple(allitasok))


def _hivatkozott_szavak(sor, strong):
    """A Strong-sor hivatkozott szavai; a szótárban nem álló hivatkozás BemenetHiba (a részleges lista nem áll
    teljesként, és a hiány nem lesz „nincs eredet” hallgatás)."""
    if not sor:
        return []
    hivatkozasok = sor[0]['adat']['hivatkozasok']
    if any(not szo for _kod, szo in hivatkozasok):
        raise BemenetHiba('B42: %s Strong-származtatása a szótárban nem álló számra hivatkozik' % strong.kod)
    return [szo for _kod, szo in hivatkozasok]


def egyesitett_kulcs(kulcsok):
    """Az összevetés kulcsainak összefűzése (rendezve): az összetétel és tagjai egyeznek (πρόφημι ~ πρό, φημί)."""
    return ''.join(sorted(kulcsok))


def _strong_hallgatas(e):
    """A Strong hallgatásának oka: ha a nyers származtatás-mező hivatkozást nevez (pl. „plural of H433”, „H3091”: nem
    „from” hivatkozás, vagy héber szó görög szócikken), a Strong megjegyzést tesz, a gép nem tudja eredetként olvasni
    (`SZURT`); egyébként (üres mező, „a primitive root”) `NINCS`."""
    return Hallgatas.SZURT if _strong_hivatkozik(e) else Hallgatas.NINCS


_HIVATKOZAS = re.compile(r'[HG]\d{1,4}|[א-ת]|[Ͱ-Ͽἀ-῿]')


def _strong_hivatkozik(e):
    """A Strong nyers származtatás-mezője hivatkozást vagy szót nevez (H/G-szám, héber vagy görög betű): a „a primitive
    root” és az üres mező nem."""
    nyers = _sorok(e, 'Strong', 'származtatás (nyers)')
    return bool(nyers) and _HIVATKOZAS.search(nyers[0]['szoveg']) is not None


def _kiolvaso_egyezes(e, allitasok, strong):
    """Önellenőrzés: a lapra került állítás/hallgatás a kiolvasó soraival egyezik (nincs néma kimaradás): a nem üres
    Strong-mező nem lehet „nincs”; a Thayer-/LSJ-fej `adat`-sora állítás vagy „szűrt”, nem „nincs”."""
    for a in allitasok:
        if a.forras is Forras.STRONG:
            if a.hallgatas is Hallgatas.NINCS and _strong_hivatkozik(e):
                raise BemenetHiba('B79: %s Strong-mezője nem üres, de a lap „nincs eredet” hallgatást kapna' % strong.kod)
        elif a.forras in (Forras.THAYER, Forras.LSJ):
            nev = 'Thayer' if a.forras is Forras.THAYER else 'LSJ'
            if a.hallgatas is not None and any('adat' in s for s in _sorok(e, nev, 'fej zárójele')) \
                    and a.hallgatas is not Hallgatas.SZURT:
                raise BemenetHiba('B79: %s %s-szócikkének feje adatot ad, de a lap hallgatást kapna' % (strong.kod, nev))


def _forras(b, b_id, mezo, ertek, strong):
    return b.forrasszoveg(b_id, mezo, ertek, strong.kod)


def _heber(b, strong, e):
    ki = []
    # --- Strong: a „from H…” egy lépés ---
    sor = [s for s in _sorok(e, 'Strong', 'származtatás (from') if 'adat' in s]
    szavak = _hivatkozott_szavak(sor, strong)
    if szavak:   # a Strong-szám nem áll a lapon (olvasói kapu BELSO: a Strong-szám a szó mellett belső jelölés)
        ki.append(Allitas(Forras.STRONG, _forras(b, B_STRONG, 'szarmaztatas', ', '.join(szavak), strong), None,
                          frozenset(norm_heber(szo) for szo in szavak)))
    else:
        ki.append(Allitas(Forras.STRONG, None, _strong_hallgatas(e), frozenset()))
    # --- a gyök: az OSHL gyöke (a saját forrásnevével), ennek híján a BDB szócikkfejéé ---
    # Az OSHL gyöke a BDB-azonosítóval kötött, de nem a BDB szövege (HAMART אֲדָמָה: OSHL אדם, a BDB feje √דם): a lap
    # nem mondhatja a BDB-ének (F241-KI16.6 OSHL-BDB, H29).
    gyokok = []
    for s in _sorok(e, 'OSHL', 'gyök'):
        if 'adat' in s and s['adat']['gyok'] not in gyokok:
            gyokok.append(s['adat']['gyok'])
    if gyokok:
        ki.append(Allitas(Forras.OSHL_GYOK, _forras(b, B_OSHL, 'gyok', ', '.join(gyokok), strong), None,
                          frozenset(norm_heber(g) for g in gyokok)))
    else:
        ki.append(_fej_gyok(b, strong) or Allitas(Forras.BDB_GYOK, None, Hallgatas.NINCS, frozenset()))
    return ki


_FEJ_GYOK_HEBER_RX = re.compile('^[\u0590-\u05ff\ufb1d-\ufb4f]+$')   # csak héber szó (a héber blokk és a megjelenítési alakok, pl. שׁ egy kódponton); farokkal nem (a gazda, F270)
_FEJ_GYOK_KIMONDOTT = ('ismeretlen', 'kétséges')   # a B18 fej magyar alakjai: a BDB maga mondja ki, hogy a gyök nem ismert


def _fej_gyok(b, strong):
    """A BDB-gyök állítása a B18 szócikkfejből (F270 HF40), ha az OSHL nem ad gyököt: a fej gyök-része (`fej_rovid`)
    akkor állítás, ha egyetlen héber szó (a kulcs a szó váza; a héber kezdetű, de magyar farokkal folytatódó kivágás nem az), vagy a BDB maga kimondja, hogy a gyök
    „ismeretlen” / „kétséges” (kulcs nélkül: az összevetésbe nem kerül). Más kivonat (a `fej_alap_gyok` rossz kivágása:
    „-ből származtatja”, „I. אלה”, „path”) nem megbízható gyök: None, a hallgatás marad. A fej alapjelentésének hibája
    (`GerincHiba`) itt sem némul el: a 4.8 `fej_rovid` hívása ugyanezt a hibát a lapon úgyis dobja; ez az ág a
    hallgatásnál marad."""
    try:
        fej = gerinc_be.gerinc(b).fej_rovid(strong)
    except gerinc_be.GerincHiba:
        return None
    if fej is None or fej.gyok is None:
        return None
    szoveg = fej.gyok.ertek
    heber = _FEJ_GYOK_HEBER_RX.match(szoveg)
    if heber:
        kulcsok = frozenset([norm_heber(heber.group(0))])
    elif szoveg in _FEJ_GYOK_KIMONDOTT:
        kulcsok = frozenset()
    else:
        return None
    return Allitas(Forras.BDB_GYOK, fej.gyok, None, kulcsok)


def _gorog(b, strong, e, cimszavak):
    ki = []
    sajat = e['szo']
    sor = [s for s in _sorok(e, 'Strong', 'származtatás (G-számos') if 'adat' in s]
    strong_kulcsok = frozenset()
    szavak = _hivatkozott_szavak(sor, strong)
    if szavak:   # a Strong-szám nem áll a lapon (olvasói kapu BELSO)
        strong_kulcsok = frozenset(norm_gorog(szo) for szo in szavak)
        ki.append(Allitas(Forras.STRONG, _forras(b, B_STRONG, 'szarmaztatas', ', '.join(szavak), strong), None,
                          strong_kulcsok))
    else:
        # a Strong nem Strong-számmal, hanem szóval nevezi meg az eredetet („επι, καλεω”: összetett szó): a lap kimondja
        nyers = _sorok(e, 'Strong', 'származtatás (nyers)')
        szavak = _GOROG_BARMELY.findall(nyers[0]['szoveg']) if nyers else []
        if szavak:
            strong_kulcsok = frozenset(norm_gorog(s) for s in szavak)
            ki.append(Allitas(Forras.STRONG, _forras(b, B_STRONG, 'szarmaztatas', ', '.join(szavak), strong), None,
                              strong_kulcsok))
        else:
            ki.append(Allitas(Forras.STRONG, None, _strong_hallgatas(e), frozenset()))
    for forras, b_id, forras_neve in ((Forras.THAYER, B_THAYER, 'Thayer'), (Forras.LSJ, B_LSJ, 'LSJ')):
        sorok = [s for s in _sorok(e, forras_neve, 'fej zárójele') if 'adat' in s]
        if not sorok:
            nincs_szocikk = any('nincs szócikk' in s['szoveg'] for s in _sorok(e, forras_neve, 'fej zárójele'))
            ki.append(Allitas(forras, None, Hallgatas.NINCS_SZOCIKK if nincs_szocikk else Hallgatas.NINCS, frozenset()))
            continue
        alakok = zarojel_szuro(sorok[0]['adat']['zarojel'], sajat, cimszavak, strong_kulcsok)
        if alakok is None:
            ki.append(Allitas(forras, None, Hallgatas.SZURT, frozenset()))
        else:
            ki.append(Allitas(forras, _forras(b, b_id, 'eredet', ', '.join(alakok), strong), None,
                              frozenset(norm_gorog(a) for a in alakok)))
    return ki
