#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sablon_osztalykapu.py -- F275: a sablontábla osztálykapuja, lapgenerálás nélkül (F241 D8 2., DT1083).

Az `adat/lapgen_sablonok.tsv` minden sorát a paraméterei típusából képzett próbaértékekkel tölti ki, a lapgen saját
sablonmotorján át (`lapgen.szoveg.SablonSor`, `sablon()`, `kiiras()`; importálva, nem másolva), és a kimeneten a
meglévő hibafajta-kapuk közül kettőt futtat (`lapgen.hibafajta.talalatok`: `SZAM_EGYEZTETES`, `NEVELO_SZAM`). Mellé
a sablonsor szövegén statikus szabályok futnak. Egy találat: (sorkulcs, szabály).

    python eszkozok/sablon_osztalykapu.py              # jelentés a mai találatokról (szabályonként)
    python eszkozok/sablon_osztalykapu.py --kapu       # kapu: új találat és elavult ismert sor HIBA (kilépés 1)
    python eszkozok/sablon_osztalykapu.py --tsv F      # minden találat TSV-be (kulcs, szabály, próba, részlet)
    python eszkozok/sablon_osztalykapu.py --ismert-ir  # az ismert-lista írása: csak fogyhat (új sort nem vesz fel,
                                                         ha a lista már létezik); új listát csak üres helyre ír

Szabályok (a hibafajta-csoport a `naplok/S2S4_FELMERES_2026-12-07.md` 2. pontjából):

  SZAM_EGYEZTETES   (G1) a `lapgen.hibafajta` kapuja a kitöltött sablonsoron (szám 0, 1, 2, 5, 1000; lista üres, egy-,
                    háromelemű). Az a próba, amelyhez a sornak testvér-változata van (`<szülő>.egy`, `.nulla`, `.ures`),
                    nem fut: azt az esetet a testvérsor viszi. A szűkítés paraméterenként hat: csak az a számos
                    paraméter marad 0/1 próba nélkül, amely egyedüliként esik ki a változatból (l.
                    `_kizart_osztalyok`). Egyszerre
                    egy paraméter változik, a többi az alapértékén: az ellentmondó kombináció („1 verséből 2”) zaj.
  NEVELO_SZAM       (G2) a `lapgen.hibafajta` kapuja: rossz névelő szám vagy könyvrövidítés előtt, a kitöltött soron.
  SZAM_VALTOZAT     (G1) a sor szám- vagy listaparamétert kap, a szövegében számhoz kötött szó áll (`ezek`, `közülük`,
                    `mind`, `többi`, …, vagy a lista mellett többes számú főnév), és nincs egy-/nullaelemes testvér-
                    változata: egy elemre is többes szám jelenik meg. Fordítva: egyes számú mutató (`ezt a helyet`) után
                    kettőspont és lista.
  NEVELO_ROGZITETT  (G2, a brief (a) szabálya) változó mező előtt rögzített „a/az” áll a `{x|a}` módosító helyett.
  NEVELO_HIANY      (G2) szakasz- vagy pontszám (`{sz}.{p}`, `{sz}. szakasz`) névelő nélkül.
  KOD_NYERS         (G4, a brief (b) szabálya) Strong-szám vagy azonosító típusú paraméter (`strong`, `motivum`,
                    `lista(strong)`) nyersen a látható szövegben, nem link- vagy HTML-attribútum-célban, nem `<sup>`-ban és
                    nem a szótári címke („{strong} — szó”) alakjában.
  HIVATKOZAS        (G5, a brief (c) szabálya) oszlopnév a mondatban szövegként („„X” oszlop”, „A X oszlop”), és a név
                    nem a szakasz egyik táblafej-állandója (`*.fejlec.*` sor; ha a szakasznak nincs, bármelyik): a lap
                    a fejet állandóból írja, a mondat mást mond.

Ismert bukások: `adat/sablon_osztalykapu_ismert.tsv` (SEMA 2.86); a lista csak fogyhat: új találat HIBA, a listán álló,
de már nem bukó sor is HIBA (a sort törölni kell). A kézi bővítést a `--alap <ref>` fogja meg (a CI-ben a cél ághoz
mérve): a ref listáján nem álló sor HIBA, kivéve, ha az `ok` mezője a szerkesztő jóváhagyását viszi
(`jóváhagyta: DT<nnnn>`, ágon `DT-F<nn>`). A fájlnév szándékosan nem `adat/lapgen_`-kezdetű (a `push_elott.py`
`LAP_KOD` mintája különben a lapgen-tesztsort kérné).

Mit nem lát: a valós adatból kitöltött lapot (a tartalmi hibát, a táblán kívüli értékkészletet, pl. „magas/közepes”
a „biztos” oszlop mellett), a kártya jelentésfáját (G6) és a pont-hozzárendelést (G11); a paraméter nélküli, rögzített
sor számegyeztetését (pl. `s8.kov.szomszedos`: a sor nem tudja, hány elemre áll); a táblasorként (`|`-kezdetű) kiírt
sor számegyeztetését (a `hibafajta` a táblát nem méri); a `lathato` mezőbe beágyazott (másik sablonsorból kitöltött)
számos szöveget (a mező próbája rögzített szó; HF60, HF85, HF91).

Hol szigorúbb a lapnál: a cellába kerülő, de nem `|`-vel kezdődő sablont (pl. `s9.egy.*`) szabad mondatként méri, a
lapon viszont a hibafajta a táblasort nem méri (`cs.szerep`). Hol durva: a `hibafajta._szam_nyommal` a mondat bármely
kvantora miatt minden 0/1 osztályú számot jelez, a nem darabszámot (versszám, százaléklista hossza) is; ezek az
ismert-listán „zaj (a hibafajta mintája durva)” ítéletet kapnak, a javításuk a `hibafajta.py` gazdájáé.
"""
import argparse
import datetime
import os
import re
import subprocess
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from lapgen import hibafajta  # noqa: E402
from lapgen.megjelenites.md.iro import KeszSor  # noqa: E402
from lapgen.szoveg import (Horgony, Igehely, Kezi, MotivumId, Nev, SablonHiba, SablonSor, Strong,  # noqa: E402
                           SzovegHiba, kiiras, nevelo, proza, sablon)

SABLONTABLA = os.path.join(ROOT, 'adat', 'lapgen_sablonok.tsv')
ISMERT = os.path.join(ROOT, 'adat', 'sablon_osztalykapu_ismert.tsv')
KONYVTABLA = os.path.join(ROOT, 'konkordancia', 'Konyv_normalizalo_tabla.tsv')
NEVTABLA = os.path.join(ROOT, 'adat', 'olvasoi_nevtabla.tsv')
ISMERT_FEJ = ('kulcs', 'szabaly', 'ok')

SZABALYOK = (
    ('SZAM_EGYEZTETES', 'G1', 'a kitöltött sor egy- vagy nullaelemes számmal többes számú fordulatot ad (hibafajta-kapu)'),
    ('NEVELO_SZAM', 'G2', 'a kitöltött sorban rossz névelő áll szám vagy könyvrövidítés előtt (hibafajta-kapu)'),
    ('SZAM_VALTOZAT', 'G1', 'számhoz kötött szó a sorban, egy-/nullaelemes változat nélkül'),
    ('NEVELO_ROGZITETT', 'G2', 'rögzített „a/az” változó mező előtt, a `{x|a}` módosító helyett'),
    ('NEVELO_HIANY', 'G2', 'szakasz- vagy pontszám névelő nélkül'),
    ('KOD_NYERS', 'G4', 'Strong-szám vagy azonosító nyersen a látható szövegben'),
    ('HIVATKOZAS', 'G5', 'oszlopnév szövegként, amely nem a szakasz táblafej-állandója'),
)
SZABALY_NEVEK = tuple(s[0] for s in SZABALYOK)
KAPU_FAJTAK = ('SZAM_EGYEZTETES', 'NEVELO_SZAM')

# --- próbaértékek -----------------------------------------------------------------------------------------------------
SZAM_PROBAK = (0, 1, 2, 5, 1000)
SZAM_ALAP = 2
TIZEDES_PROBAK = (0, 1, 2.5)
TIZEDES_ALAP = 2.5
LATHATO_PROBAK = ('kert', 'alma', 'עָצַב', '[alma](#proba)')   # mással- és magánhangzós, héber szó, link
IGEHELY_PROBAK = ('Mt 5:3', '1Móz 3:16', 'Ézs 1:1', '5Móz 6:4')
STRONG_PROBAK = ('H1234', 'G0026')
NEV_PROBAK = ('kert', 'alma')
LISTA_HOSSZAK = (0, 1, 3)
LISTA_ALAP = 3


def _lathato(szoveg):
    return proza(Kezi(szoveg, 'osztalykapu_proba'))


def _skalar_probak(tipus, arg):
    """A skalár típus próbaértékei: [(címke, érték)], az első az alap."""
    if tipus == 'szam':
        return [(str(SZAM_ALAP), SZAM_ALAP)] + [(str(v), v) for v in SZAM_PROBAK if v != SZAM_ALAP]
    if tipus == 'tizedes':
        return [(str(TIZEDES_ALAP), TIZEDES_ALAP)] + [(str(v), v) for v in TIZEDES_PROBAK if v != TIZEDES_ALAP]
    if tipus == 'lathato':
        return [(s, _lathato(s)) for s in LATHATO_PROBAK]
    if tipus in ('igehely', 'konyvrov', 'versresz'):
        return [(s, Igehely(s)) for s in IGEHELY_PROBAK]
    if tipus == 'strong':
        return [(s, Strong(s)) for s in STRONG_PROBAK]
    if tipus == 'motivum':
        return [('PROBA-001', MotivumId('PROBA-001'))]
    if tipus == 'horgony':
        return [('proba', Horgony('proba'))]
    if tipus == 'datum':
        return [('2026-01-05', datetime.date(2026, 1, 5))]
    if tipus == 'nev':
        nevek = _NEVEK.get(arg) or ()
        valasztott = [n for n in nevek if nevelo(n) == 'a'][:1] + [n for n in nevek if nevelo(n) == 'az'][:1]
        return [(s, Nev(arg or 'proba', 'proba', s)) for s in (valasztott or NEV_PROBAK)]
    raise SablonHiba('ismeretlen paramétertípus a próbához: %r' % tipus)


def _probak(tipus, arg):
    """A paraméter próbaértékei: [(címke, osztály, érték)], az első az alap ('tobb' osztályú, ha számos)."""
    if tipus == 'lista':
        elem_tipus, _, elem_arg = arg.partition(':')
        elemek = [v for _c, v in _skalar_probak(elem_tipus, elem_arg)]
        ki = []
        for n in (LISTA_ALAP,) + tuple(h for h in LISTA_HOSSZAK if h != LISTA_ALAP):
            ertek = [elemek[i % len(elemek)] for i in range(n)]
            ki.append(('lista[%d]' % n, '0' if n == 0 else '1' if n == 1 else 'tobb', ertek))
        return ki
    ki = []
    for c, v in _skalar_probak(tipus, arg):
        if tipus in ('szam', 'tizedes'):
            osztaly = '0' if v == 0 else '1' if v == 1 else 'tobb'
        else:
            osztaly = ''
        ki.append((c, osztaly, v))
    return ki


class TablaHiba(ValueError):
    pass


# --- a tábla ----------------------------------------------------------------------------------------------------------
def tabla_be(ut=SABLONTABLA):
    """[(kulcs, mondat, parameterek, szakasz)] a sablontábla sorai (split('\\t'), a megjegyzés- és fejsor nélkül)."""
    with open(ut, encoding='utf-8') as f:
        sorok = f.read().split('\n')
    ki, fej = [], None
    for sor in sorok:
        if not sor.strip() or sor.startswith('#'):
            continue
        m = sor.rstrip('\r').split('\t')
        if fej is None:
            fej = m
            continue
        if len(m) < len(fej):
            raise TablaHiba('%s: %r sor: %d mező (%d kell)' % (ut, m[0], len(m), len(fej)))
        d = dict(zip(fej, m))
        ki.append((d['kulcs'], d['mondat'], d['parameterek'], d.get('szakasz', '')))
    return ki


def konyvek_be(ut=KONYVTABLA):
    """A magyar könyvrövidítések (a normalizáló tábla 2. oszlopa); a `hibafajta` névelő- és igehely-mintájához."""
    with open(ut, encoding='utf-8') as f:
        sorok = f.read().split('\n')
    return tuple(s.split('\t')[1].strip() for s in sorok[1:] if s.strip() and len(s.split('\t')) > 1)


def nevtabla_be(ut=NEVTABLA):
    """{típus: (olvasói név, …)} az olvasói névtáblából (a `nev(T)` mező valódi próbaértékei)."""
    with open(ut, encoding='utf-8') as f:
        sorok = [s.rstrip('\r') for s in f.read().split('\n') if s.strip() and not s.startswith('#')]
    fej = sorok[0].split('\t')
    ti, ni = fej.index('tipus'), fej.index('olvasoi_nev')
    ki = {}
    for s in sorok[1:]:
        m = s.split('\t')
        if len(m) <= max(ti, ni):
            raise TablaHiba('%s: %r sor: %d mező' % (ut, m[0], len(m)))
        ki.setdefault(m[ti], []).append(m[ni])
    return {k: tuple(v) for k, v in ki.items()}


_NEVEK = {}   # a `meres()` tölti: a névtábla, a `nev(T)` próbáihoz


# --- testvér-változatok -----------------------------------------------------------------------------------------------
EGY_UTOTAG = ('egy', 'egyes', 'egyetlen', 'egyverses', 'egy_vers')
NULLA_UTOTAG = ('nulla', 'ures', 'nincs')


def _utotagok(kulcs, kulcsok):
    """{változat-utótag: {a változat sorkulcsai}}: a sor gyerek-változatai (`<kulcs>.<x>`, a mélyebb sorok is), és ha
    a sor maga a `.tobb` változat, a testvérei (`<szülő>.<x>`). A testvér más sorhoz is tartozhat (pl.
    `s9.usz.bevezeto.egy` a szülő egyes változata, nem a `s9.usz.bevezeto.tematikus`-é), ezért csak a `.tobb` sornál
    számít."""
    szulo, _, sajat = kulcs.rpartition('.')
    ki = {}
    for k in kulcsok:
        if k != kulcs and k.startswith(kulcs + '.'):
            ki.setdefault(k[len(kulcs) + 1:].split('.')[0], set()).add(k)
        elif sajat == 'tobb' and szulo and k != kulcs and k.startswith(szulo + '.') and k.count('.') == kulcs.count('.'):
            ki.setdefault(k.rpartition('.')[2], set()).add(k)
    return ki


def szamos_parameterek(sor):
    """A sor szám-, tizedes- és listaparamétereinek neve."""
    return frozenset(n for n, (t, _a) in sor.parameterek.items() if t in _SZAMOS)


def _kizart_osztalyok(kulcs, kulcsok, sajat_szamos=None):
    """{osztály: {paraméternév}}: a számos próbák közül azok, amelyeket a sor változata visz (nem ez a sor).
    `<kulcs>.egy` / `.egyes` / `.egyverses` változat: az '1' próba nem fut; `.nulla` / `.ures` / `.nincs`: a '0'.
    Paraméterenként (a gazda 1. pontja, #1081): csak az a számos paraméter, amely a sorban megvan, a változatban
    (és annak mélyebb soraiban) nincs (pl. `d14.bontas` → `.egy`: a `reszek`, nem az `n`). A kizárást a változat
    tényleges paraméterei döntik el, nem az utótag (a gazda 2. átnézése, #1081): csak az a változat szűkít, amelyből
    pontosan egy számos paraméter esik ki. Ha egy sem (a változat mindet megtartja), nem tudni, melyiket rögzíti; ha
    több (pl. `s4.p6.tars.nincs`: `n`, `p`, `tarsak`, a „nincs adat” ág, `lxx.py` 231–232), a változat nem egy szám
    0/1 esetét viszi, hanem másik ágat: mindkét esetben nincs szűkítés, a próba fut. A `kulcsok` {kulcs: számos paraméterek}; halmaz
    esetén (a változatok paraméterei ismeretlenek) a sor minden számos paramétere kizárt. Szűkítés (F275, technikai): a
    generátor ilyenkor a változatot választja, a próba azon fut. A sor saját utótagja nem szűkít (az utótag gyakran
    másra vonatkozik, pl. `s4.p6.tars.ures`, amely szabad `n`-nel fut; a független ellenőr 1. köre)."""
    sajat = frozenset(sajat_szamos if sajat_szamos is not None else
                      (kulcsok.get(kulcs, ()) if isinstance(kulcsok, dict) else ()))
    ki = {}
    for utotag, valtozatok in _utotagok(kulcs, kulcsok).items():
        osztaly = '1' if utotag in EGY_UTOTAG else '0' if utotag in NULLA_UTOTAG else None
        if osztaly is None:
            continue
        if isinstance(kulcsok, dict):
            kiesik = sajat - set().union(*(kulcsok[v] for v in valtozatok))
            if len(kiesik) != 1:
                continue
        else:
            kiesik = sajat or {'*'}
        ki.setdefault(osztaly, set()).update(kiesik)
    return ki


def _kizart(kizart, osztaly, nev):
    return nev in kizart.get(osztaly, ()) or '*' in kizart.get(osztaly, ())


# --- kitöltés és a két hibafajta-kapu ---------------------------------------------------------------------------------
def _keszsor(lathato):
    k = kiiras(lathato)
    return KeszSor(k.szoveg, k.tartomanyok, tuple((a, b, h, '') for a, b, h in k.nyom))


def kitoltesek(sor, kizart=()):
    """[(próba-leírás, osztály, KeszSor)]: az alapkitöltés, és paraméterenként a többi próbaérték (a többi paraméter
    alapértékén). A `kizart` ({osztály: {paraméternév}}) próbája nem fut."""
    probak = {nev: _probak(t, a) for nev, (t, a) in sor.parameterek.items()}
    alap = {nev: p[0][2] for nev, p in probak.items()}
    ki = []
    ki.append(('alap', '', _keszsor(sablon(sor, **alap))))
    for nev, lista in probak.items():
        for cimke, osztaly, ertek in lista[1:]:
            if osztaly and _kizart(kizart or {}, osztaly, nev):
                continue
            param = dict(alap)
            param[nev] = ertek
            ki.append(('%s=%s' % (nev, cimke), osztaly, _keszsor(sablon(sor, **param))))
    return ki


# a nullaelemes próba csak akkor számít, ha a sor számhoz kötött szót mond: a puszta „0” a sorban (a hibafajta „nulla:”
# találata) a generátor szűrésén múlik (a nullaelemes sort a hívó többnyire ki sem írja), a sorból nem ítélhető meg
_SZAMHOZ_KOTOTT_RX = re.compile(
    r'(?<![^\W_])(?:[Mm]ind|[Mm]indegyik\w*|[Mm]indkét\w*|közülük|közül|[Vv]alamennyi\w*|[Öö]sszes(?!en)\w*|[Tt]ovábbi|'
    r'száma|[Ee]zek\w*|[Tt]öbbi\w*)(?![^\W_])')


def kapu_talalatok(sor, kulcsok, konyvek, sablon_mondatok):
    """{szabály: [(próba, részlet)]}: a két hibafajta-kapu találatai soronként és szabályonként (próbánként az első).
    A '0' osztályú próba `SZAM_EGYEZTETES`-találata csak akkor marad, ha a nullázott mező közelében (`_KOZEL` karakter)
    számhoz kötött szó áll (`_SZAMHOZ_KOTOTT_RX`): a puszta „0” a sorban (a hibafajta „nulla:” találata) a generátor
    szűrésén múlik, a sorból nem ítélhető meg."""
    ki = {}
    kizart = _kizart_osztalyok(sor.kulcs, kulcsok, szamos_parameterek(sor))
    for proba, osztaly, ks in kitoltesek(sor, kizart):
        if not ks.szoveg:
            continue
        lattak = set()
        for t in hibafajta.talalatok([ks], sablon_mondatok, konyvek):
            if t.fajta not in KAPU_FAJTAK or t.fajta in lattak:
                continue
            if osztaly == '0' and t.fajta == 'SZAM_EGYEZTETES' and not _kotott_szo_kozel(sor, proba.partition('=')[0]):
                continue
            lattak.add(t.fajta)
            ki.setdefault(t.fajta, []).append((proba, t.reszlet))
    return ki


def _kotott_szo_kozel(sor, nev):
    """Áll-e számhoz kötött szó a `nev` mező valamelyik helyőrzőjétől legfeljebb `_KOZEL` karakterre."""
    maszkolt = _HELYORZO_RX.sub(lambda x: ' ' * len(x.group(0)), sor.mondat)
    helyek = [h for h in _HELYORZO_RX.finditer(sor.mondat) if h.group(1) == nev]
    for t in _SZAMHOZ_KOTOTT_RX.finditer(maszkolt):
        if any(min(abs(t.start() - h.end()), abs(h.start() - t.end())) <= _KOZEL for h in helyek):
            return True
    return False


# a `{x}.` sorszám vagy pontszám, nem elemszám: utána helyőrző, vagy szóköz és kisbetű, helyőrző, link
_SORSZAM_UTAN_RX = re.compile(r'\.(?:\{|\d|\s+[a-záéíóöőúüű{\[(])')


def _szamlalok(sor, resz):
    """A tagmondat számláló (szám-, tizedes- és lista-) helyőrzői; a sorszám (`{x}.`) nem az."""
    ki = []
    for h in _HELYORZO_RX.finditer(resz):
        tipus = sor.parameterek.get(h.group(1), ('', ''))[0]
        if tipus not in _SZAMOS:
            continue
        if tipus != 'lista' and _SORSZAM_UTAN_RX.match(resz, h.end()):
            continue
        ki.append(h)
    return ki


# --- statikus szabályok -----------------------------------------------------------------------------------------------
_HELYORZO_RX = re.compile(r'\{([a-z][a-z0-9_]*)(?:\|([^{}]*))?\}')
_SZAMOS = ('szam', 'tizedes', 'lista')

# számhoz kötött szavak egy elemre: a többes számú mutató és névmás, a kvantor. Szűkítés (F275): a „többi”, az „összesen”
# nem számít (a „többi” a maradékra mond, nem a számra; az „összesen 1” helyes), és a szó legfeljebb `_KOZEL` karakterre
# álljon a szám- vagy listamezőtől, ugyanabban a mondatban
_TOBBES_SZO_RX = re.compile(
    r'(?<![^\W_])(?:[Ee]zek\w*|[Aa]zok\w*|közülük|[Mm]ind|[Mm]indegyik\w*|[Mm]indkét\w*|[Vv]alamennyi\w*|'
    r'[Öö]sszes(?!en)\w*)(?![^\W_])')
_KOZEL = 40
# egyes számú mutató („ezt a helyet”), utána ugyanabban a tagmondatban kettőspont és lista
_EGYES_MUTATO_RX = re.compile(r'(?<![^\W_])(?:[Ee]z|[Ee]zt|[Ee]nnek|[Ee]bben|[Ee]hhez|[Ee]rre|[Ee]bből|[Ee]rről)'
                              r'\s+az?\s+\w+[^;:.]*:\s*$')
# többes számú főnév közvetlenül a lista előtt („szavak: {l}”) vagy után („{l} helyeken”)
_TOBBES_FONEV = (r'\w+(?:[aeoöuü]?k|[aeoöuü]?k(?:at|et|ot|öt|on|en|ön|ban|ben|ba|be|ra|re|hoz|hez|höz|nak|nek|ból|'
                 r'ből|ról|ről|tól|től|kal|kel))')
_LISTA_ELOTT_RX = re.compile(r'(?<![^\W_])(%s):\s*$' % _TOBBES_FONEV)
_LISTA_UTAN_RX = re.compile(r'^\s+(%s)(?![^\W_])' % _TOBBES_FONEV)
_NEM_TOBBES = frozenset(('cikk', 'szók'))
_MONDATHATAR_RX = re.compile(r'(?<=[.!?])\s+(?=[A-ZÁÉÍÓÖŐÚÜŰ{*<])|;\s+')


def _mondatok(mondat):
    """[(kezdet, vég)] a sablonmondat tagmondatai (pont, felkiáltó- és kérdőjel, pontosvessző után)."""
    ki, k = [], 0
    for m in _MONDATHATAR_RX.finditer(mondat):
        ki.append((k, m.start()))
        k = m.end()
    ki.append((k, len(mondat)))
    return ki


def szam_valtozat(sor, kulcsok):
    """[részlet]: számhoz kötött szó a szám- vagy listamező közelében, ha az egy-/nullaelemes esetet nem viszi
    változat; egyes számú mutató, utána lista, ha a többelemű esetet nem viszi változat."""
    kizart = _kizart_osztalyok(sor.kulcs, kulcsok, szamos_parameterek(sor))
    m = sor.mondat
    ki = []
    for a, b in _mondatok(m):
        resz = m[a:b]
        helyek = [(h, sor.parameterek.get(h.group(1), ('', ''))[0]) for h in _HELYORZO_RX.finditer(resz)]
        szamos = [h for h in _szamlalok(sor, resz) if not _kizart(kizart, '1', h.group(1))]
        if szamos:
            maszkolt = _HELYORZO_RX.sub(lambda x: ' ' * len(x.group(0)), resz)
            for t in _TOBBES_SZO_RX.finditer(maszkolt):
                tav = min(min(abs(t.start() - h.end()), abs(h.start() - t.end())) for h in szamos)
                if tav <= _KOZEL:
                    ki.append('egy elemre is „%s”: %s' % (t.group(0), _kornyezet(resz, t.start(), 80)))
                    break
            for h, t in helyek:
                if t != 'lista' or _kizart(kizart, '1', h.group(1)):
                    continue
                elo = _LISTA_ELOTT_RX.search(resz[:h.start()])
                utan = _LISTA_UTAN_RX.match(resz[h.end():])
                for f in (elo, utan):
                    if f and f.group(1).lower() not in _NEM_TOBBES and len(f.group(1)) > 3:
                        ki.append('egyelemű listára is „%s”: %s' % (f.group(1), _kornyezet(resz, h.start(), 80)))
        if _szamlalok(sor, resz):
            for h, t in helyek:
                if t == 'lista' and _EGYES_MUTATO_RX.search(_HELYORZO_RX.sub('X', resz[:h.start()])):
                    ki.append('egyes számú mutató, utána lista: %s' % _kornyezet(resz, 0, 90))
    return _egyedi(ki)


_JELOLES = '*_„"»([<'
_ROGZITETT_RX = re.compile(r'(?<![^\W_])([Aa]z?)\s+[*_„"»(\[]*\{([a-z][a-z0-9_]*)(\|[^{}]*)?\}')


def nevelo_rogzitett(sor, nevtabla=None):
    """[részlet]: rögzített „a/az” közvetlenül változó mező előtt (a horgony nem látható, nem számít). A `nev(T)` mező
    nem találat, ha a névtábla T típusának minden neve a rögzített névelőt kívánja (a név nem változó kezdetű)."""
    ki = []
    for m in _ROGZITETT_RX.finditer(sor.mondat):
        tipus, arg = sor.parameterek.get(m.group(2), ('', ''))
        if tipus in ('horgony', ''):
            continue
        if _celban(sor.mondat, m.start()):
            continue
        if tipus == 'nev' and nevtabla and arg in nevtabla:
            alakok = {nevelo(n) for n in nevtabla[arg]}
            if alakok == {m.group(1).lower()}:
                continue
        ki.append('„%s {%s}”: %s' % (m.group(1), m.group(2), _kornyezet(sor.mondat, m.start(), 70)))
    return _egyedi(ki)


# pontszám: `{sz}.{p}` (tartománnyal is: `{sz}.{e}–{sz}.{u}`), utána pont/szakasz; vagy `{sz}. szakasz|pont`
_PONTSZAM_RX = re.compile(
    r'(?:\{[a-z][a-z0-9_]*(?:\|[^{}]*)?\}\.)+\{[a-z][a-z0-9_]*\}(?:–\{[a-z][a-z0-9_]*\}\.\{[a-z][a-z0-9_]*\})?'
    r'\.?\s*(?:\]\(#[^)]*\)\s*)?(?:pont|szakasz|alpont)\w*'
    r'|\{[a-z][a-z0-9_]*(?:\|[^{}]*)?\}\.\s*(?:\]\(#[^)]*\)\s*)?(?:pont|szakasz|alpont)\w*')
_NEVELO_ELOTT_RX = re.compile(r'(?<![^\W_])[Aa]z?\s*$')
_MODOSITOS_RX = re.compile(r'^\{[a-z][a-z0-9_]*\|[aA](?::[a-z0-9_]+)?\}')


def nevelo_hiany(sor):
    """[részlet]: szakasz- vagy pontszám (`{sz}.{p} pont`, `{sz}. szakasz`) a `{x|a}` módosító és rögzített névelő nélkül.
    A sor elején álló pontszám nem találat (címsor, címke vagy beszúrt hivatkozás: a névelőt a befogadó mondat adja)."""
    ki = []
    for m in _PONTSZAM_RX.finditer(sor.mondat):
        kezdet = m.start()
        if _MODOSITOS_RX.match(sor.mondat[kezdet:]):
            continue
        elso = _HELYORZO_RX.match(sor.mondat, kezdet)
        if not elso or sor.parameterek.get(elso.group(1), ('', ''))[0] not in ('szam', 'tizedes'):
            continue
        if _celban(sor.mondat, kezdet):
            continue
        elotte = sor.mondat[:kezdet].rstrip(_JELOLES + '[ ')
        if not elotte or _NEVELO_ELOTT_RX.search(elotte):
            continue
        ki.append('névelő nélkül: %s' % _kornyezet(sor.mondat, kezdet, 70))
    return _egyedi(ki)


_KOD_TIPUSOK = ('strong', 'motivum')
_SUP_RX = re.compile(r'<sup\b[^>]*>[^<]*$')
_CIMKE_UTAN_RX = re.compile(r'^\s+—\s+')
_STRONG_CIMKE_RX = re.compile(r'Strong\S*(?:\s+\S+){0,2}\s*:\s*\**\s*$')
_ZAROJELES_CIMKE_RX = re.compile(r'\(\s*$')


def kod_nyers(sor):
    """[részlet]: `strong` / `motivum` / `lista(strong)` paraméter a látható szövegben. Nem találat (a típus
    megjelenítője): link- vagy attribútum-cél, `<sup>`, a szótári címke („{strong} — szó”), a „Strong-szám:” címke
    utáni érték, a zárójeles címke („({strong}: …”, „„{cim}” ({motivum})”), az URL-út („/{motivum}”), és a sor, amelyben
    a szót adó látható mező is áll („**{szo}** · {strong}”; legfeljebb `_KOZEL` karakterre). A csak a mezőből álló sor (táblacella) nem ítélhető meg: a
    helye a hívótól függ (vakfolt)."""
    if _HELYORZO_RX.fullmatch(sor.mondat.strip()):
        return []
    lathato_helyek = [h for h in _HELYORZO_RX.finditer(sor.mondat)
                      if sor.parameterek.get(h.group(1), ('', ''))[0] == 'lathato']
    ki = []
    for m in _HELYORZO_RX.finditer(sor.mondat):
        tipus, arg = sor.parameterek.get(m.group(1), ('', ''))
        if not (tipus in _KOD_TIPUSOK or (tipus == 'lista' and arg.partition(':')[0] in _KOD_TIPUSOK)):
            continue
        elotte = sor.mondat[:m.start()]
        if _celban(sor.mondat, m.start()) or _SUP_RX.search(elotte) or elotte.endswith('/'):
            continue
        if _CIMKE_UTAN_RX.match(sor.mondat[m.end():]) or _STRONG_CIMKE_RX.search(elotte):
            continue
        if _ZAROJELES_CIMKE_RX.search(elotte):
            continue
        if tipus == 'strong' and any(min(abs(m.start() - h.end()), abs(h.start() - m.end())) <= _KOZEL
                                     for h in lathato_helyek):
            continue
        ki.append('{%s} (%s) nyersen: %s' % (m.group(1), tipus if tipus != 'lista' else 'lista(%s)' % arg,
                                             _kornyezet(sor.mondat, m.start(), 70)))
    return _egyedi(ki)


def _celban(mondat, hely):
    """A hely link célban (`](…)`), HTML-attribútum értékében (`="…"`) vagy HTML-tagen belül áll-e."""
    elotte = mondat[:hely]
    link = elotte.rfind('](')
    if link >= 0 and ')' not in elotte[link:]:
        return True
    tag = elotte.rfind('<')
    if tag >= 0 and '>' not in elotte[tag:]:
        return True
    return False


_OSZLOP_IDEZETT_RX = re.compile(r'„([^”]{1,60})”\s+oszlop\w*')
_OSZLOP_NEV_RX = re.compile(r'(?<![^\W_])[Aa]z?\s+([A-ZÁÉÍÓÖŐÚÜŰ][\w-]*(?:\s+[\w-]+)?)\s+oszlop\w*')


def fejlec_allandok(tabla):
    """{szakasz főszáma: {fejnév (kisbetűvel)}} a `*.fejlec.*` sorokból; a '*' kulcs alatt mind."""
    ki = {'*': set()}
    for kulcs, mondat, _p, szakasz in tabla:
        if '.fejlec.' in kulcs or kulcs.endswith('.fejlec'):
            nev = ' '.join(_HELYORZO_RX.sub('X', mondat).split()).lower()
            ki.setdefault(szakasz.split('.')[0], set()).add(nev)
            ki['*'].add(nev)
    return ki


def hivatkozas(sor, fejek):
    """[részlet]: oszlopnév a mondatban („„X” oszlop”, „A X oszlop”, X legfeljebb két szó), amely nem egyezik (kisbetűvel)
    a szakasz egyik táblafej-állandójával; ha a szakasznak nincs fejállandója, egyikkel sem."""
    sajat = fejek.get(sor.szakasz.split('.')[0]) or fejek['*']
    mondat = _HELYORZO_RX.sub('X', sor.mondat)
    ki = []
    nevek = [m.group(1) for m in _OSZLOP_IDEZETT_RX.finditer(mondat)]
    for m in _OSZLOP_NEV_RX.finditer(mondat):
        if '„' not in m.group(0) and '”' not in m.group(0):
            nevek.append(m.group(1))
    for nev in nevek:
        n = ' '.join(nev.split()).lower()
        if n in sajat or 'x' in n.split():
            continue
        ki.append('„%s” oszlop: nincs ilyen táblafej (%s. szakasz)' % (nev, sor.szakasz or '?'))
    return _egyedi(ki)


def _kornyezet(szoveg, hely, hossz):
    return ' '.join(szoveg[max(0, hely - 20):hely + hossz].split())[:110]


def _egyedi(lista):
    ki = []
    for x in lista:
        if x not in ki:
            ki.append(x)
    return ki


# --- a teljes tábla ---------------------------------------------------------------------------------------------------
def meres(tabla=None, konyvek=None):
    """(talalatok, hibak): talalatok = [(kulcs, szabály, próba, részlet)], soronként és szabályonként egy; hibak = a be
    nem tölthető vagy ki nem tölthető sorok [(kulcs, üzenet)]."""
    tabla = tabla if tabla is not None else tabla_be()
    konyvek = konyvek if konyvek is not None else konyvek_be()
    kulcsok = {}   # {kulcs: számos paraméterek}, a paraméterenkénti szűkítéshez
    for kulcs, mondat, parameterek, szakasz in tabla:
        try:
            kulcsok[kulcs] = szamos_parameterek(SablonSor(kulcs, mondat, parameterek, szakasz=szakasz))
        except (SablonHiba, SzovegHiba):
            kulcsok[kulcs] = frozenset()
    sablon_mondatok = {t[0]: t[1] for t in tabla}
    fejek = fejlec_allandok(tabla)
    nevtabla = nevtabla_be()  # TablaHiba: a main kezeli
    _NEVEK.clear()
    _NEVEK.update(nevtabla)
    talalatok, hibak = [], []
    for kulcs, mondat, parameterek, szakasz in tabla:
        try:
            sor = SablonSor(kulcs, mondat, parameterek, szakasz=szakasz)
        except (SablonHiba, SzovegHiba) as e:
            hibak.append((kulcs, 'nem tölthető be: %s' % e))
            continue
        try:
            kapu = kapu_talalatok(sor, kulcsok, konyvek, sablon_mondatok)
        except (SablonHiba, SzovegHiba) as e:
            hibak.append((kulcs, 'nem tölthető ki: %s' % e))
            kapu = {}
        for fajta in KAPU_FAJTAK:
            if fajta in kapu:
                talalatok.append((kulcs, fajta, ', '.join(p for p, _r in kapu[fajta]), kapu[fajta][0][1]))
        for szabaly, reszletek in (('SZAM_VALTOZAT', szam_valtozat(sor, kulcsok)),
                                   ('NEVELO_ROGZITETT', nevelo_rogzitett(sor, nevtabla)),
                                   ('NEVELO_HIANY', nevelo_hiany(sor)),
                                   ('KOD_NYERS', kod_nyers(sor)),
                                   ('HIVATKOZAS', hivatkozas(sor, fejek))):
            if reszletek:
                talalatok.append((kulcs, szabaly, 'statikus', ' | '.join(reszletek)))
    return talalatok, hibak


# --- ismert-lista -----------------------------------------------------------------------------------------------------
class IsmertHiba(ValueError):
    pass


def ismert_be(ut=ISMERT):
    """{(kulcs, szabály): ok}; hiányzó fájl: üres. Hibás fejléc, mezőszám, szabálynév, üres ok vagy ismétlődő kulcs:
    IsmertHiba."""
    if not os.path.exists(ut):
        return {}
    with open(ut, encoding='utf-8') as f:
        return ismert_szovegbol(f.read(), ut)


def ismert_szovegbol(szoveg, ut):
    """Az `ismert_be` elemzése a fájl szövegén (az `ut` csak az üzenethez)."""
    sorok = [s.rstrip('\r') for s in szoveg.split('\n')]
    sorok = [s for s in sorok if s.strip() and not s.startswith('#')]
    if not sorok or tuple(sorok[0].split('\t')) != ISMERT_FEJ:
        raise IsmertHiba('%s: a fejléc nem %s' % (ut, '\t'.join(ISMERT_FEJ)))
    ki = {}
    for n, s in enumerate(sorok[1:], start=2):
        m = s.split('\t')
        if len(m) != len(ISMERT_FEJ):
            raise IsmertHiba('%s %d. adatsor: %d mező (%d kell)' % (ut, n, len(m), len(ISMERT_FEJ)))
        kulcs, szabaly, ok = m
        if szabaly not in SZABALY_NEVEK:
            raise IsmertHiba('%s %d. adatsor: ismeretlen szabály: %s' % (ut, n, szabaly))
        if not ok.strip():
            raise IsmertHiba('%s %d. adatsor: üres ok' % (ut, n))
        if (kulcs, szabaly) in ki:
            raise IsmertHiba('%s %d. adatsor: ismétlődő kulcs: %s %s' % (ut, n, kulcs, szabaly))
        ki[(kulcs, szabaly)] = ok
    return ki


def osszevet(talalatok, ismert):
    """(uj, elavult): az új találatok [(kulcs, szabály, próba, részlet)] és a már nem bukó ismert sorok [(kulcs, szabály)]."""
    van = {(t[0], t[1]) for t in talalatok}
    uj = [t for t in talalatok if (t[0], t[1]) not in ismert]
    elavult = sorted(k for k in ismert if k not in van)
    return uj, elavult


# a szerkesztő jóváhagyta bővítés jele az `ok` mezőben (a döntés száma, ágon a helyőrzője)
JOVAHAGYAS_RX = re.compile(r'jóváhagyta: (?:DT\d+|DT-F[0-9A-Za-z]+)')


def alap_be(ref, ut=ISMERT):
    """Az ismert-lista a `ref` git-állapotban: {(kulcs, szabály): ok}, vagy None, ha ott még nincs lista. A nem
    létező `ref` IsmertHiba (a CI ne menjen át csendben, ha az alap letöltése elmaradt)."""
    if subprocess.run(['git', 'rev-parse', '--verify', '--quiet', ref + '^{commit}'], cwd=ROOT,
                      capture_output=True).returncode != 0:
        raise IsmertHiba('az alap (%s) nem érhető el a git-ben' % ref)
    rel = os.path.relpath(ut, ROOT).replace(os.sep, '/')
    p = subprocess.run(['git', 'show', '%s:%s' % (ref, rel)], cwd=ROOT, capture_output=True)
    if p.returncode != 0:
        return None
    return ismert_szovegbol(p.stdout.decode('utf-8'), '%s:%s' % (ref, rel))


def bovules(ismert, alap):
    """[(kulcs, szabály)]: az ismert-lista sorai, amelyek az alapon nem álltak, és az `ok` mezőjük nem viszi a
    szerkesztői jóváhagyás jelét (`JOVAHAGYAS_RX`). A „csak fogyhat” szabály CI-kapuja (a gazda 4. pontja, #1081)."""
    return sorted(k for k, ok in ismert.items() if k not in alap and not JOVAHAGYAS_RX.search(ok))


def ismert_ir(talalatok, ut=ISMERT, proveniencia=''):
    """Az ismert-lista írása a mai találatokból. Ha a lista létezik, csak fogyhat: új sor esetén IsmertHiba, és nem ír.
    A meglévő sor `ok`-ja marad; új fájlban az ok a találat részlete. A létező, de üres lista sem bővülhet."""
    regi = ismert_be(ut)
    if os.path.exists(ut):
        uj, _ = osszevet(talalatok, regi)
        if uj:
            raise IsmertHiba('az ismert-lista csak fogyhat; %d új találat nem vehető fel (első: %s %s)'
                             % (len(uj), uj[0][0], uj[0][1]))
    sorok = []
    for kulcs, szabaly, proba, reszlet in sorted(talalatok, key=lambda t: (t[0], SZABALY_NEVEK.index(t[1]))):
        ok = regi.get((kulcs, szabaly)) or ('%s [%s]' % (reszlet, proba) if proba != 'statikus' else reszlet)
        sorok.append('\t'.join((kulcs, szabaly, ok.replace('\t', ' ').replace('\n', ' '))))
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        if proveniencia:
            f.write('# ' + proveniencia + '\n')
        f.write('\t'.join(ISMERT_FEJ) + '\n')
        for s in sorok:
            f.write(s + '\n')
    return len(sorok)


# --- főprogram --------------------------------------------------------------------------------------------------------
def _szabalyonkent(talalatok):
    ki = {s: 0 for s in SZABALY_NEVEK}
    for t in talalatok:
        ki[t[1]] += 1
    return ki


def main(argv=None):
    ap = argparse.ArgumentParser(description='A sablontábla osztálykapuja, lapgenerálás nélkül (F275).')
    ap.add_argument('--kapu', action='store_true', help='új találat vagy elavult ismert sor: kilépés 1')
    ap.add_argument('--tsv', help='minden találat TSV-be')
    ap.add_argument('--ismert-ir', action='store_true', help='az ismert-lista írása (csak fogyhat)')
    ap.add_argument('--tabla', default=SABLONTABLA, help=argparse.SUPPRESS)
    ap.add_argument('--ismert', default=ISMERT, help=argparse.SUPPRESS)
    ap.add_argument('--alap', help='git-ref (a CI-ben a cél ág): az ismert-lista ehhez képest nem bővülhet, csak a '
                                   'jóváhagyott sorral (`jóváhagyta: DT<nnnn>` az ok mezőben)')
    ap.add_argument('--alap-fajl', help=argparse.SUPPRESS)   # a tesztnek: az alap lista fájlból
    a = ap.parse_args(argv)

    kezdet = time.monotonic()
    try:
        tabla = tabla_be(a.tabla)
        talalatok, hibak = meres(tabla)
    except TablaHiba as e:
        print('HIBA %s' % e)
        return 1
    ido = time.monotonic() - kezdet
    db = _szabalyonkent(talalatok)
    print('sablon_osztalykapu: %d sor, %d találat (%s), %.1f s' % (
        len(tabla), len(talalatok), ', '.join('%s %d' % (s, db[s]) for s in SZABALY_NEVEK), ido))
    for kulcs, uzenet in hibak:
        print('HIBA %s: %s' % (kulcs, uzenet))
    if a.tsv:
        with open(a.tsv, 'w', encoding='utf-8', newline='\n') as f:
            f.write('kulcs\tszabaly\tproba\treszlet\n')
            for t in talalatok:
                f.write('\t'.join(x.replace('\t', ' ') for x in t) + '\n')
    try:
        if a.ismert_ir:
            ts = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
            prov = 'scope=adat/lapgen_sablonok.tsv (%d sor) | forras=eszkozok/sablon_osztalykapu.py | ts=%s' % (
                len(tabla), ts)
            n = ismert_ir(talalatok, a.ismert, prov)
            print('ismert-lista írva: %s (%d sor)' % (os.path.relpath(a.ismert, ROOT), n))
            return 0
        ismert = ismert_be(a.ismert)
        if a.alap_fajl:
            alap, alap_nev = ismert_be(a.alap_fajl), a.alap_fajl
        elif a.alap:
            alap, alap_nev = alap_be(a.alap, a.ismert), a.alap
        else:
            alap = alap_nev = None
    except IsmertHiba as e:
        print('HIBA %s' % e)
        return 1
    bovult = []
    if alap_nev and alap is None:
        print('az alapon (%s) nincs ismert-lista: nincs mihez mérni a bővülést' % alap_nev)
    elif alap_nev:
        bovult = bovules(ismert, alap)
        print('az alaphoz (%s) képest: %d ismert sor, jóváhagyás nélküli új sor: %d' % (alap_nev, len(alap), len(bovult)))
        for kulcs, szabaly in bovult:
            print('HIBA az ismert-lista bővült (csak fogyhat): %s %s' % (kulcs, szabaly))
    uj, elavult = osszevet(talalatok, ismert)
    print('ismert: %d, új: %d, elavult ismert sor: %d' % (len(ismert), len(uj), len(elavult)))
    for kulcs, szabaly, proba, reszlet in uj:
        print('HIBA új találat: %s %s [%s] %s' % (kulcs, szabaly, proba, reszlet))
    for kulcs, szabaly in elavult:
        print('HIBA elavult ismert sor (a hiba eltűnt, töröld a listáról): %s %s' % (kulcs, szabaly))
    if bovult:
        print('A sablontábla osztálykapuja BUKOTT: az ismert-lista csak fogyhat. Új sor csak szerkesztői jóváhagyással '
              'kerülhet rá: az `ok` mezőbe `jóváhagyta: DT<nnnn>` (ágon `DT-F<nn>`; SEMA 2.86).')
        return 1
    if a.kapu and (uj or elavult or hibak):
        print('A sablontábla osztálykapuja BUKOTT: az új találatot javítsd a sablonsorban; az ismert-lista csak fogyhat. '
              'Az elavult sort (a hiba eltűnt) a `python eszkozok/sablon_osztalykapu.py --ismert-ir` törli a listáról.')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
