#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lap_hibaszam.py -- F241-KI16.4: a lapszintű hibaszám gépi kapuja (E56; terv: `naplok/F241_KI16_TERV_2026-12-21.md` 5. pont).

A KI16 tizennégy oka (terv 3. pont) a kész lap szövegén számolódik (`eszkozok/ki16_szamlalo/{generator,adat,proza}.py`,
interfész: `OK_IDK` és `talalatok(lap_id, szoveg) -> [(ok_id, sor, idezet)]`). A mérés két fájl:
  - `adat/lap_hibaszam.tsv` (SEMA 2.105): (ok, lap) -> szám, a mért fej és a mért lap sha256-ja; a gép írja (`--meres`);
  - `naplok/KI16_meres/lapmeres/<fej7>.tsv`: a gép írta találatlista (`lap sor ok_id idezet`);
  - `naplok/KI16_meres/lapmeres/<fej7>_kimaradt.tsv`: a gép írta lista a nem generálható lapokról (`lap ok`; üresen is).
A mért lapok (KI22.17): az `adat/motivumok.tsv` minden motívuma, a kimaradtak nélkül; kézi laplista nincs. Kimaradni csak
a lapok mappájának `NEM_GENERALHATO.tsv`-jében okkal felsorolt lap tud; a két kiadandó lap nem maradhat ki, és az alapon
mért lap nem tűnhet el, akkor sem, ha a motívum kikerült a táblából (F3).
A kivételek: `adat/lap_hibaszam_kivetelek.tsv` (SEMA 2.106), döntéssel.

A kapu megbukik (a terv 5. pontja), ha
  F1 elavult a mérés: a mért fej óta lapbemenet (vagy a mérő) változott; vagy nincs mérés, pedig lap változhatott;
  F2 kézi a szám: a tábla száma nem egyezik a gép írta találatlistával (vagy a lapon újraszámolt számmal / sha256-tal);
  F3 nő a szám: bármely (ok, lap) száma nagyobb, mint az alapon; ha a mérő az alap óta változott, az alap lapjainak az új
     mérővel újramért számához mérünk (`--alap-ujramer`; nincs vagy hibás újramérés: BUKÁS), a mérés javulása nem romlás;
  F4 kint maradt egy kész ok: a nulla-mérce két lapján (D112: HAMART-001, ISTENTISZT-001) a kész ok találata nem 0, és kivétel
     sem takarja (a kivétel nem nulla: a lap állapota KIVÉTEL, nem KÉSZ; 0-s számú pár kivétele felesleges, az is F4);
  F5 nincs indoka a kivételnek: a kivétel DT-száma nincs a döntések közt, és a szerkesztő „…” idézett mondata sem áll;
  F6 egy PR-ban a mérő és a javítás: ugyanaz a diff írja a mérőt és a lapbemenetet;
  F7 hibás a séma.
KI16-K (a szerkesztő, 2026-12-22: „Igen, add át”): a kivétel nem vonódik le a hibaszámból, külön számként áll, és csak igazolt
`forras-egyedi` hibára vehető fel (`osztaly`, `besorolta`; különben F5). További feltételek:
  F8 nem teljes a mérés (csak `--ki18-kapu`): a 14 ok valamelyikének számlálója nem `teljes` hatókörű (`adat/hibaokok.tsv`);
  F9 jelöletlen a kivétel: a `jeloles` szövege nem áll a lapon legalább annyiszor, ahány találatot a kivétel takar; a
     `--ki18-kapu`-nál lap nélkül (`--egyezes` / `--elonezet-gyoker`) nem igazolható, az is F9.
A „nem tudom” állapot sosem zöld: nincs mérés, feloldhatatlan ref, hiányzó lap vagy számláló BUKÁS.

Lapbemenet (F1, F6; tág definíció, a szűkítés KU6-jelölt): `eszkozok/lapgen/` (tesztek és .md nélkül), a lapkód
(`lexikon_general.py`, `nevelo.py`, `nyilt_mag_*.py` a `_kapu` nélkül, `sqlite_epit.py`) és az általuk importált
`eszkozok/` modulok (az import-gráf lezártja), `motivumok/`, `konkordancia/` minden fájlja, az `adat/lapgen_bemenetek.tsv`
aktív sorainak útjai (`<ID>` és `*` mintaként), és az az `adat/` alatti fájl, amelynek nevét a lapkód említi (a kapu- és
mérési táblák nélkül, ha a jegyzék sem sorolja). Mérő (F1, F6): `eszkozok/ki16_szamlalo/` (tesztek nélkül) és a
`naplok/KI16_meres/` adatfájljai (a `lapmeres/` és a vizsgalista nélkül).

Kijárat: a lapbemenetet érintő PR a saját fejére újramérve zöld (`--meres`, lásd `KIJARAT`); a KI16.5 alapmérése előtt
minden ilyen PR bukik, és az üzenet ezt kimondja.

Kész ok: a `--zart` lista, az `adat/hibaokok.tsv` `kesz` állapotú KI16-okai, a `--ki18-kapu`-nál mind a 14.

Használat:
    python eszkozok/lap_hibaszam.py --kapu [--alap origin/main] [--elonezet-gyoker <mappa>] [--zart OK,OK,...]
    python eszkozok/lap_hibaszam.py --ki18-kapu [--alap origin/main] [--egyezes <mappa>]
    python eszkozok/lap_hibaszam.py --generalj --elonezet-gyoker <repón kívüli mappa>
    python eszkozok/lap_hibaszam.py --meres --elonezet-gyoker <mappa> [--fej <commit>]
A `<mappa>`: benne `lexikon/<ID>_TUDOMANYOS.md` (vagy `lap/lexikon/…`), a `FEJ` fájl és (ha van) a
`NEM_GENERALHATO.tsv`; a `--generalj` mindhármat megírja a HEAD-hez, minden motívumra. A táblákat a kapu a fej commitjából olvassa
(előbb commitolj). A CI nem generál lapot: ott a `szabalyok.py` E56-ja hívja az `ellenoriz`-t (`kotelezo=False`, a
`futtat.py` diffjének alapjával és fejével: `DIFF_ALAP`, `DIFF_FEJ`).
Kilépési kód: 0 zöld, 1 BUKÁS, 2 használati vagy git-hiba.
"""
import argparse
import ast
import codecs
import datetime
import fnmatch
import hashlib
import importlib.util
import io
import os
import re
import subprocess
import sys
import tokenize
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MERO_KONYVTAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ki16_szamlalo')

TABLA = 'adat/lap_hibaszam.tsv'
KIVETELEK = 'adat/lap_hibaszam_kivetelek.tsv'
HIBAOKOK = 'adat/hibaokok.tsv'
JEGYZEK = 'adat/lapgen_bemenetek.tsv'
LISTA_MAPPA = 'naplok/KI16_meres/lapmeres'
MERO_MAPPA = 'eszkozok/ki16_szamlalo/'
MERO_ADAT_MAPPA = 'naplok/KI16_meres/'
VIZSGALISTA = 'naplok/KI16_meres/ki15_leletek.tsv'
DONTESEK = 'DONTESEK.md'
DONTES_UJ_MAPPA = 'dontesek/uj'

KIJARAT = ('python eszkozok/lap_hibaszam.py --generalj --elonezet-gyoker <repón kívüli mappa>, majd '
           'python eszkozok/lap_hibaszam.py --meres --elonezet-gyoker <ugyanaz a mappa> --fej HEAD, '
           'végül a tábla (adat/lap_hibaszam.tsv) és a találatlista (naplok/KI16_meres/lapmeres/) commitja')

# F1-felmentés (számkiosztás): a számkiosztó Action a helyőrzőket végleges számra cseréli lapbemenetben is. Kimondott,
# állandó lista: {fájl: (a fejléc, a lapra nem kerülő proveniencia-oszlop neve)}. A `dontes` oszlopot a lapgen beolvassa,
# de a `SablonSor` nem veszi át (`lapgen/bemenet/nyelv.py`, `b66_sablonok`), így nem kerül a lapra.
NEM_LAPRA_MEZOK = {
    'adat/lapgen_sablonok.tsv': (('kulcs', 'mondat', 'parameterek', 'szakasz', 'eredet', 'dontes'), 'dontes'),
}
SZAMNAPLO = 'adat/szamkiosztas_naplo.tsv'
SZAMNAPLO_OSZLOPOK = ('helyorzo', 'vegleges', 'datum', 'forras')
SZAMNAPLO_REF = 'refs/remotes/origin/main'   # a párok csak a main-ből jöhetnek, a munkafából vagy az ágból soha
HELYORZO_RX = re.compile(r'(?<!\w)(?:DT|N)-F[0-9A-Za-z]+(?!\w)')   # csak teljes azonosító

TABLA_OSZLOPOK = ('ok_id', 'lap', 'szam', 'fej', 'lap_sha256', 'proveniencia')
KIVETEL_OSZLOPOK = ('ok_id', 'lap', 'db', 'dontes', 'szerkeszto_idezet', 'indok', 'osztaly', 'besorolta', 'jeloles',
                   'proveniencia')
LISTA_OSZLOPOK = ('lap', 'sor', 'ok_id', 'idezet')
ALAP_UJRA_OSZLOPOK = ('ok_id', 'lap', 'szam_regi_mero', 'szam_uj_mero')

LAPOK_KIADANDO = ('HAMART-001', 'ISTENTISZT-001')
# F241 D112 (a D98 négy lapja helyett): a nulla-mérce a két kiadandó lapra szól (F4, a kivételtábla F7-e, F9, a --ki18-kapu).
LAPOK_MERCE = LAPOK_KIADANDO
MOTIVUMOK = 'adat/motivumok.tsv'
NEM_GENERALHATO = 'NEM_GENERALHATO.tsv'          # a lapok mappájában
KIMARADT_OSZLOPOK = ('lap', 'ok')
OK_SZOVEG_MAX = 300

# A terv 3. pontjának 14 oka, rétegenként (a mérő moduljai szerint).
OKOK_RETEG = {
    'generator': ('KI-ATLAG', 'EREDET-SZURO', 'F-TART', 'OSHL-BDB', 'LXX-TOCSALAD', 'LXX-TOKEN', 'NEV-DOMAIN'),
    'adat': ('K-INDOK', 'THAYER-OCR', 'L11-SORREND', 'L12-BETUCSERE', 'BDB-VERSHIV', 'USZ-ONOMA'),
    'proza': ('PROZA-TENY',),
}
MERO_MODULOK = ('generator', 'adat', 'proza')
OKOK = tuple(o for m in MERO_MODULOK for o in OKOK_RETEG[m])

# Az `adat/` kapu-, mérési és tervtáblái: a lapkód említheti őket (kapukód, megjegyzés), de a név szerinti keresés nem
# teszi őket lapbemenetté; ha a jegyzék (`adat/lapgen_bemenetek.tsv`) aktív sora sorolja, a jegyzék dönt (tág oldal).
STDLIB_NEVEK = frozenset(getattr(sys, 'stdlib_module_names', ())) | frozenset(sys.builtin_module_names)
NEM_LAPBEMENET = frozenset((
    'lap_hibaszam.tsv', 'lap_hibaszam_kivetelek.tsv', 'hibaokok.tsv', 'hibaok_kivetel.tsv', 'szamlalo_meresek.tsv',
    'kapu_modok.tsv', 'javitosor_ok.tsv', 'terv_lepesek.tsv', 'terv_taskok.tsv', 'terv_bemenetek.tsv', 'auditok.tsv',
    'szerep_szerzodesek.tsv', 'terv_inditas.tsv',
))
LAPKOD_FAJLOK = ('eszkozok/lexikon_general.py', 'eszkozok/nevelo.py', 'eszkozok/sqlite_epit.py')
LAPKOD_MAPPA = 'eszkozok/lapgen/'
TESZT_RX = re.compile(r'(^|/)(teszt|test)_[^/]*$|(^|/)tesztek/')
BAJTKOD_RX = re.compile(r'(^|/)__pycache__/|\.py[co]$')
NYILT_MAG_RX = re.compile(r'^eszkozok/nyilt_mag_[^/]*\.py$')
# Név szerinti felismerés csak adat-kiterjesztésekre (a `.md` dokumentum, a `.jsonl` nem adat-tábla) és a lapkód nem-megjegyzés
# szövegére (KI16.4 Opus-kör E1: az `adat/SEMA.md` és a `*_hivasok.jsonl` a lapkód megjegyzéseiben szerepelt).
ADAT_KITERJESZTESEK = ('tsv', 'txt', 'json', 'csv')
FAJLNEV_RX = re.compile(r'([\w\-]+\.(?:%s))(?![\w])' % '|'.join(ADAT_KITERJESZTESEK))   # ékezetes név is (külső bírálat #1354)

HEX40_RX = re.compile(r'^[0-9a-f]{40}$')
HEX64_RX = re.compile(r'^[0-9a-f]{64}$')
PROV_GEP_RX = re.compile(r'^scope=.+ \| forras=.*lap_hibaszam\.py --meres.* \| ts=.+$')
PROV_RX = re.compile(r'^(manual|scope=.+ \| forras=.+ \| ts=.+)$')
DT_RX = re.compile(r'(?<![0-9A-Za-z])DT(?:\d+[a-z]?|-F[0-9A-Za-z]+)(?![0-9A-Za-z])')
DONTES_MEZO_RX = re.compile(r'^(?:-|DT(?:\d+[a-z]?|-F[0-9A-Za-z]+)(?:\s*[,;]\s*DT(?:\d+[a-z]?|-F[0-9A-Za-z]+))*)$')
IDEZET_MEZO_RX = re.compile(r'^(?:-|„[^”]*”)$')
DT_SOR_RX = re.compile(r'^\|\s*(DT(?:\d+[a-z]?|-F[0-9A-Za-z]+))\s*\|', re.MULTILINE)
IDEZET_RX = re.compile(r'„([^”]*)”')
IDEZET_MIN_KAR = 15     # a szerkesztő idézett mondatának minimuma: legalább ennyi nem szóköz jel ...
IDEZET_MIN_SZO = 3      # ... és legalább ennyi szó (gépileg csak az alak ellenőrizhető, a szó szerintiség nem)
LISTA_FEJ_RX = re.compile(r'^# fej=([0-9a-f]{40})\b')

FELTETELEK = {
    'F1': 'elavult a mérés',
    'F2': 'kézi a szám',
    'F3': 'nő a szám',
    'F4': 'kint maradt egy kész ok',
    'F5': 'nincs indoka a kivételnek',
    'F6': 'egy PR-ban a mérő és a javítás',
    'F7': 'hibás a séma',
    'F8': 'nem teljes hatókörű mérés',
    'F9': 'jelöletlen a kivétel',
    'EGYEZES': 'a KI18-lap nem a mért lap',
}


class GitHiba(Exception):
    pass


# ----------------------------------------------------------------------------- git
def git(root, *args):
    try:
        return subprocess.check_output(['git', '-c', 'core.quotepath=false'] + list(args), cwd=root,
                                       stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return None


def utvonal(u):
    """Repó-relatív út `/`-rel; a Git által idézőjelezett (oktális escape-es, ékezetes) utat visszafejti."""
    u = (u or '').strip()
    if len(u) >= 2 and u[0] == '"' and u[-1] == '"':
        try:
            return codecs.escape_decode(u[1:-1].encode('utf-8'))[0].decode('utf-8')
        except (ValueError, UnicodeDecodeError):
            return u[1:-1]
    return u.replace('\\', '/')


def rev(root, ref):
    """A ref teljes hash-e, vagy None."""
    if not ref:
        return None
    ki = git(root, 'rev-parse', '--verify', '-q', '%s^{commit}' % ref)
    return ki.strip() if ki and ki.strip() else None


def alap_ref(root):
    """A tartalék alap (ha a hívó nem ad diff-alapot): `origin/main`, ha feloldható; különben None."""
    return 'origin/main' if rev(root, 'origin/main') else None


def valtozott_fajlok(root, alap, fej='HEAD'):
    """A diff (merge-base(alap, fej)..fej) fájljai; GitHiba, ha nem számolható."""
    mb = git(root, 'merge-base', alap, fej)
    if not mb or not mb.strip():
        raise GitHiba('a merge-base nem számolható: %s..%s' % (alap, fej))
    ki = git(root, 'diff', '--name-only', '--no-renames', mb.strip(), fej)   # átnevezésnél a régi és az új út is (E2)
    if ki is None:
        raise GitHiba('a diff nem számolható: %s..%s' % (mb.strip(), fej))
    return [utvonal(x) for x in ki.split('\n') if x.strip()]


def git_szoveg_pontos(root, ref, ut):
    """A fájl tartalma a `ref` commitban, szigorú UTF-8 dekódolással (a két szöveg egyezése = bájtazonosság); None, ha
    nem olvasható."""
    try:
        return subprocess.check_output(['git', 'cat-file', 'blob', '%s:%s' % (ref, ut)], cwd=root,
                                       stderr=subprocess.DEVNULL).decode('utf-8')
    except (subprocess.CalledProcessError, OSError, UnicodeDecodeError):
        return None


# ----------------------------------------------------------------------------- F1: számkiosztás-felmentés
def _naplo_sorok(szoveg):
    """A számkiosztási napló (helyőrző, végleges, dátum, forrás) sorai halmazként; None, ha a fejléc hibás."""
    sorok = [tuple(m) for _n, m in tsv(szoveg)]
    if not sorok or sorok[0] != SZAMNAPLO_OSZLOPOK:
        return None
    return {m for m in sorok[1:] if len(m) == len(SZAMNAPLO_OSZLOPOK)}


def uj_szamparok(root, mert_fej):
    """{helyőrző: végleges} az origin/main naplójának a mért fej óta felvett soraiból; a kétértelmű helyőrző kimarad.
    None, ha az origin/main vagy a napló nem olvasható."""
    fo = rev(root, SZAMNAPLO_REF)
    if fo is None:
        return None
    mai = git_szoveg_pontos(root, fo, SZAMNAPLO)
    regi = git_szoveg_pontos(root, mert_fej, SZAMNAPLO)
    if mai is None or regi is None:
        return None
    mai, regi = _naplo_sorok(mai), _naplo_sorok(regi)
    if mai is None or regi is None:
        return None
    jeloltek = {}
    for m in mai - regi:
        jeloltek.setdefault(m[0], set()).add(m[1])
    return {h: next(iter(v)) for h, v in jeloltek.items() if len(v) == 1}


def csak_szamkiosztas(root, ut, mert_fej, fej):
    """Igaz, ha az `ut` lapbemenet mért fejbeli változata a lapra nem kerülő oszlopában a helyőrzőket végleges számra
    cserélve bájtra azonos a fejbelivel. Minden kétség (nem listázott fájl, eltérő fejléc, olvashatatlan napló) hamis."""
    if ut not in NEM_LAPRA_MEZOK:
        return False
    fejlec, oszlop = NEM_LAPRA_MEZOK[ut]
    regi, uj = git_szoveg_pontos(root, mert_fej, ut), git_szoveg_pontos(root, fej, ut)
    parok = uj_szamparok(root, mert_fej)
    if regi is None or uj is None or not parok:
        return False
    sorok = regi.split('\n')
    idx = None
    for i, sor in enumerate(sorok):
        if not sor or sor.startswith('#'):
            continue
        mezok = sor.split('\t')
        if idx is None:     # az első adatsor a fejléc; az oszlopot név szerint keressük
            if tuple(mezok[:-1] + [mezok[-1].rstrip('\r')]) != fejlec:
                return False
            idx = fejlec.index(oszlop)
        elif len(mezok) == len(fejlec):
            mezok[idx] = HELYORZO_RX.sub(lambda m: parok.get(m.group(0), m.group(0)), mezok[idx])
            sorok[i] = '\t'.join(mezok)
    return idx is not None and '\n'.join(sorok) == uj


# ----------------------------------------------------------------------------- fájlok
def olvas(root, ut, ref=None):
    """A fájl szövege: `ref` esetén a commitból (`git show`), különben a munkafából; None, ha nincs."""
    if ref is not None:
        return git(root, 'show', '%s:%s' % (ref, ut))
    p = os.path.join(root, *ut.split('/'))
    if not os.path.isfile(p):
        return None
    with open(p, 'rb') as f:
        return f.read().decode('utf-8')


def ref_fajlok(root, ref, mappa):
    ki = git(root, 'ls-tree', '-r', '--name-only', ref, '--', mappa)
    return [x.strip() for x in (ki or '').split('\n') if x.strip()]


def tsv(szoveg):
    """[(sorszám, mezők)] a nem `#` és nem üres sorokra (`split('\\t')`, nem csv)."""
    ki = []
    for n, s in enumerate((szoveg or '').lstrip('\ufeff').replace('\r\n', '\n').split('\n'), 1):
        if s and not s.startswith('#'):
            ki.append((n, s.split('\t')))
    return ki


def lapok(root, ref=None):
    """A mérendő lapok: az `adat/motivumok.tsv` `id` oszlopa a ref-ben (ref nélkül a munkafában), fájlsorrendben.
    ValueError, ha nem olvasható, üres, vagy az azonosítók hibásak (a „nem tudom” nem zöld)."""
    t = tsv(olvas(root, MOTIVUMOK, ref))
    if not t or 'id' not in t[0][1]:
        raise ValueError('a lapok listája (%s) nem olvasható: nincs `id` oszlop' % MOTIVUMOK)
    i = t[0][1].index('id')
    ki = [m[i].strip() if len(m) > i else '' for _n, m in t[1:]]
    if not ki:
        raise ValueError('a lapok listája (%s) üres' % MOTIVUMOK)
    if any(not x for x in ki) or len(set(ki)) != len(ki):
        raise ValueError('a lapok listájában (%s) üres vagy kétszer álló azonosító van' % MOTIVUMOK)
    return ki


def kimaradt_ut(fej):
    return '%s/%s_kimaradt.tsv' % (LISTA_MAPPA, fej[:7])


def kimaradt_ertelmez(szoveg, nev, ismert):
    """({lap: ok}, hibák [(sor, üzenet)]) a `lap<TAB>ok` listából (`NEM_GENERALHATO.tsv` és `<fej7>_kimaradt.tsv`)."""
    t = tsv(szoveg)
    if not t or tuple(t[0][1]) != KIMARADT_OSZLOPOK:
        return {}, [(1, '%s: a fejléc nem `%s`' % (nev, ' '.join(KIMARADT_OSZLOPOK)))]
    ki, hibak = {}, []
    for n, m in t[1:]:
        if len(m) != len(KIMARADT_OSZLOPOK):
            hibak.append((n, '%s: mezőszám %d, várt 2' % (nev, len(m))))
        elif m[0] not in ismert:
            hibak.append((n, '%s: ismeretlen lap: %r (nincs a %s-ben)' % (nev, m[0], MOTIVUMOK)))
        elif not m[1].strip():
            hibak.append((n, '%s: a %s lap kimaradásának oka üres' % (nev, m[0])))
        elif m[0] in LAPOK_KIADANDO:
            hibak.append((n, '%s: a kiadandó %s lap nem maradhat ki' % (nev, m[0])))
        elif m[0] in ki:
            hibak.append((n, '%s: a %s lap kétszer áll' % (nev, m[0])))
        else:
            ki[m[0]] = m[1]
    return ki, hibak


def lap_ut(gyoker, lap):
    """A mappában a lap útja (`lexikon/<ID>_TUDOMANYOS.md`, vagy `lap/lexikon/…`); None, ha nincs."""
    for al in (('lexikon',), ('lap', 'lexikon')):
        p = os.path.join(gyoker, *al, '%s_TUDOMANYOS.md' % lap)
        if os.path.isfile(p):
            return p
    return None


def lap_fej_hibaja(gyoker, fej_hash, root=None, lb=None):
    """None, ha a lapok mappájában a `FEJ` fájl (40 jegyű hash, a generálás commitja) a mért fejet nevezi meg, vagy annak olyan
    őse, amelytől a mért fejig nincs lapbemenet- vagy mérőváltozás (`root` és `lb` kell hozzá; különben csak a pontos egyezés);
    különben a hiba szövege. BOM-tűrő. Ez nem hamisításbiztos (a `kesz` a kapitány gépén újraszámol sha256-tal), de a régi lap
    új fejhez rendelését kizárja (külső bírálat, #1354; KI16.4 Opus-kör E3)."""
    p = os.path.join(gyoker, 'FEJ')
    if not os.path.isfile(p):
        return 'a lapok mappájában nincs `FEJ` fájl (a lapok generálásának commitja): a lapok származása nem igazolt (%s)' % gyoker
    with open(p, encoding='utf-8-sig') as f:
        v = f.read().strip()
    if v == fej_hash:
        return None
    nem_mert = 'a lapok `FEJ` fájlja (%s) nem a mért fej (%s): a lapok más commitból generálódtak' % (v[:12] or '-', fej_hash[:12])
    if root is None or lb is None or not HEX40_RX.match(v) or rev(root, v) is None:
        return nem_mert
    if subprocess.call(['git', 'merge-base', '--is-ancestor', v, fej_hash], cwd=root,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) != 0:
        return nem_mert
    d = git(root, 'diff', '--name-only', '--no-renames', v, fej_hash)
    if d is None or any(f.strip() and (lapbemenet_e(f.strip(), lb) or mero_e(f.strip())) for f in d.split('\n')):
        return nem_mert + '; közte lapbemenet vagy mérő változott'
    return None


def sha256_fajl(p):
    """A lap SHA-256-ja a CRLF -> LF normalizált bájtokra (platformfüggetlen lenyomat; Codex #1354)."""
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read().replace(b'\r\n', b'\n')).hexdigest()


def lap_szoveg(p):
    with open(p, 'rb') as f:
        return unicodedata.normalize('NFC', f.read().decode('utf-8'))


# ----------------------------------------------------------------------------- lapbemenet
def teszt_e(ut):
    """Tesztkód: csak .py fájl (a `konkordancia/test_*.tsv`-féle adat nem teszt)."""
    return ut.endswith('.py') and bool(TESZT_RX.search(ut))


def lapkod_e(ut):
    """A lapkód magja (az import-gráf kiindulópontjai)."""
    if TESZT_RX.search(ut) or not ut.endswith('.py'):
        return False
    if ut.startswith(LAPKOD_MAPPA) or ut in LAPKOD_FAJLOK:
        return True
    return bool(NYILT_MAG_RX.match(ut)) and not ut.endswith('_kapu.py')


def _relut(root, p):
    return os.path.relpath(p, root).replace(os.sep, '/')


def kod_megjegyzes_nelkul(szoveg):
    """A Python-forrás szövege a `#` megjegyzések nélkül (tokenize; hibánál a sorkezdő `#` sorok kihagyása)."""
    try:
        tokenek = list(tokenize.generate_tokens(io.StringIO(szoveg).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return '\n'.join(x for x in szoveg.split('\n') if not x.lstrip().startswith('#'))
    sorok = szoveg.split('\n')
    for t in tokenek:
        if t.type == tokenize.COMMENT:
            r, c = t.start
            sorok[r - 1] = sorok[r - 1][:c]
    return '\n'.join(sorok)


def _importok(szoveg):
    """[(szint, modul, [nevek])] a forrás import-utasításaiból (ast; szintaxishibánál regex)."""
    try:
        fa = ast.parse(szoveg)
    except (SyntaxError, ValueError):
        ki = []
        for m in re.finditer(r'^\s*(?:from\s+(\.*)([\w\.]*)\s+import\s+([\w, ]+)|import\s+([\w\., ]+))', szoveg, re.M):
            if m.group(4):
                ki += [(0, x.strip().split(' ')[0], []) for x in m.group(4).split(',') if x.strip()]
            else:
                ki.append((len(m.group(1)), m.group(2), [x.strip() for x in m.group(3).split(',') if x.strip()]))
        return ki
    ki = []
    for n in ast.walk(fa):
        if isinstance(n, ast.Import):
            ki += [(0, a.name, []) for a in n.names]
        elif isinstance(n, ast.ImportFrom):
            ki.append((n.level or 0, n.module or '', [a.name for a in n.names]))
    return ki


def import_lezart(root, kezdo_e=None):
    """Az `eszkozok/` alatti .py fájlok, amelyeket a lapkód (közvetlenül vagy áttételesen) importál, a lapkóddal együtt.
    `kezdo_e(út)`: más kezdőhalmaz (F241-KI26.1: a javítóréteg-kapu az olvasót is innen indítja); alap: `lapkod_e`."""
    kezdo_e = kezdo_e or lapkod_e
    eszk = os.path.join(root, 'eszkozok')
    kezdo = []
    for d, _al, fs in os.walk(eszk):
        if '__pycache__' in d:
            continue
        for f in fs:
            ut = _relut(root, os.path.join(d, f))
            if kezdo_e(ut):
                kezdo.append(ut)
    latott, sor = set(kezdo), list(kezdo)
    while sor:
        ut = sor.pop()
        p = os.path.join(root, *ut.split('/'))
        try:
            with open(p, 'rb') as h:
                szoveg = h.read().decode('utf-8', errors='replace')
        except OSError:
            continue
        sajat = os.path.dirname(p)
        for szint, modul, nevek in _importok(szoveg):
            if szint:
                alapok = [sajat]
                for _ in range(szint - 1):
                    alapok = [os.path.dirname(alapok[0])]
            else:
                alapok = [eszk, sajat, os.path.join(eszk, 'lapgen'), root]
            reszek = [x for x in modul.split('.') if x]
            for alap in alapok:
                jeloltek = []
                if reszek:
                    jeloltek += [os.path.join(alap, *reszek) + '.py', os.path.join(alap, *reszek, '__init__.py')]
                for nev in nevek:
                    if nev != '*':
                        jeloltek.append(os.path.join(alap, *(reszek + [nev])) + '.py')
                for j in jeloltek:
                    j = os.path.normpath(j)
                    if not os.path.isfile(j) or not os.path.normpath(j).startswith(os.path.normpath(eszk) + os.sep):
                        continue
                    jut = _relut(root, j)
                    if TESZT_RX.search(jut) or jut.startswith(MERO_MAPPA) or jut in latott:
                        continue
                    latott.add(jut)
                    sor.append(jut)
    return latott


REGRESSZIO = 'eszkozok/lapgen/regresszio.py'


def hash_or_kivetel(root):
    """A lapgen bemenet-hash őrének kivételei (`eszkozok/lapgen/regresszio.py` `HASH_OR_KIVETEL`, N240, DT920: a B51,
    `DONTESEK.md` és `dontesek/uj/*.md`), a forrásból olvasva, végrehajtás nélkül (ast). A lap a B51-ből csak a hivatkozott
    döntések dátumát és érvényességét olvassa; ha az változik, a lap szövege változik, és a mérés elkapja. Ha a konstans
    nem olvasható, nincs kivétel (a tág oldal)."""
    try:
        with open(os.path.join(root, *REGRESSZIO.split('/')), 'rb') as f:
            fa = ast.parse(f.read().decode('utf-8'))
    except (OSError, SyntaxError, ValueError):
        return frozenset()
    for n in fa.body:
        if isinstance(n, ast.Assign) and any(isinstance(c, ast.Name) and c.id == 'HASH_OR_KIVETEL' for c in n.targets):
            ertek = n.value
            if isinstance(ertek, ast.Call) and ertek.args:
                ertek = ertek.args[0]
            try:
                return frozenset(ast.literal_eval(ertek))
            except ValueError:
                return frozenset()
    return frozenset()


def jegyzek_mintak(root):
    """Az `adat/lapgen_bemenetek.tsv` aktív sorainak útjai, glob-mintaként (`<ID>` -> `*`), és maga a jegyzék; a
    bemenet-hash őr kivételsorai (`hash_or_kivetel`, ma a B51) nélkül."""
    ki = [JEGYZEK]
    t = tsv(olvas(root, JEGYZEK))
    if not t or 'utvonal' not in t[0][1]:
        return ki
    kivetel = hash_or_kivetel(root)
    i_id = t[0][1].index('id') if 'id' in t[0][1] else None
    i_ut = t[0][1].index('utvonal')
    i_all = t[0][1].index('allapot') if 'allapot' in t[0][1] else None
    for _n, m in t[1:]:
        if len(m) <= i_ut or (i_all is not None and (len(m) <= i_all or m[i_all].strip() != 'aktiv')):
            continue
        if i_id is not None and len(m) > i_id and m[i_id].strip() in kivetel:
            continue
        for resz in m[i_ut].split(';'):
            resz = re.sub(r'<[^>]+>', '*', resz.strip())
            if resz and resz != '-':
                ki.append(resz)
    return ki


class Lapbemenet(object):
    """A lapbemenet-definíció adatai egy gyökérre (a munkafából számolva)."""

    def __init__(self, root):
        self.root = root
        self.kod = import_lezart(root)
        self.mintak = jegyzek_mintak(root)
        nevek, modulok = set(), set()
        for ut in self.kod:
            try:
                with open(os.path.join(root, *ut.split('/')), 'rb') as h:
                    szoveg = h.read().decode('utf-8', errors='replace')
            except OSError:
                continue
            nevek.update(FAJLNEV_RX.findall(kod_megjegyzes_nelkul(szoveg)))
            for _szint, modul, nevlista in _importok(szoveg):
                modulok.update(x for x in modul.split('.') if x)
                modulok.update(nevlista)
        # E6: csak a lapgen-lánc moduljai; a standard könyvtár nevei (os, json, ...) nem, kivéve ha a láncban ilyen nevű repó-modul áll
        lanc_nevek = set()
        for ut in self.kod:
            t = os.path.basename(ut)[:-3] if ut.endswith('.py') else ''
            lanc_nevek.add(os.path.basename(os.path.dirname(ut)) if t == '__init__' else t)
        modulok = {x for x in modulok if x in lanc_nevek or x not in STDLIB_NEVEK}
        self.nevek, self.modulok = nevek, modulok
        self.adat_fajlok = set()
        for d, _al, fs in os.walk(os.path.join(root, 'adat')):
            for f in fs:
                if f in nevek and f not in NEM_LAPBEMENET:
                    self.adat_fajlok.add(_relut(root, os.path.join(d, f)))


def adat_lapbemenet(root):
    return Lapbemenet(root)


def lapbemenet_e(ut, lb):
    ut = utvonal(ut)
    if BAJTKOD_RX.search(ut) or teszt_e(ut):
        return False
    if ut.startswith(LAPKOD_MAPPA):
        return not ut.endswith('.md')
    if ut in lb.kod or lapkod_e(ut):
        return True
    if ut.startswith('motivumok/') or ut.startswith('konkordancia/'):
        return True
    if ut in lb.adat_fajlok:
        return True
    if any(fnmatch.fnmatchcase(ut, m) for m in lb.mintak):
        return True
    # törölt (a fejben már nem álló) fájl: ha a lapkód a nevét említi vagy a modulját importálja, lapbemenet volt
    if not os.path.exists(os.path.join(lb.root, *ut.split('/'))):
        alap = os.path.basename(ut)
        if ut.startswith('adat/') and alap in lb.nevek and alap not in NEM_LAPBEMENET:
            return True
        if ut.startswith('eszkozok/') and ut.endswith('.py') and alap[:-3] in lb.modulok:
            return True
    return False


def mero_e(ut):
    ut = utvonal(ut)
    if BAJTKOD_RX.search(ut) or teszt_e(ut):
        return False
    if ut.startswith(MERO_MAPPA):
        return True
    return ut.startswith(MERO_ADAT_MAPPA) and not ut.startswith(LISTA_MAPPA + '/') and ut != VIZSGALISTA


def kapufajl_e(ut):
    """A kapu fájljai, és a döntések (a kivétel döntése utólag nem törölhető csendben; Codex #1354)."""
    ut = utvonal(ut)
    return (ut in (TABLA, KIVETELEK, HIBAOKOK, DONTESEK) or ut.startswith(LISTA_MAPPA + '/')
            or (ut.startswith(DONTES_UJ_MAPPA + '/') and ut.endswith('.md')))


def lista_ut(fej):
    return '%s/%s.tsv' % (LISTA_MAPPA, fej[:7])


# ----------------------------------------------------------------------------- mérő
def mero_betolt(mero_konyvtar=None):
    """{modul: (OK_IDK, talalatok)} a meglévő modulokra, és a hiányzók/hibásak listája ([(modul, ok)]).
    Bájtkódot nem ír (a mérő mappájában nem keletkezik `__pycache__/`)."""
    konyvtar = mero_konyvtar or MERO_KONYVTAR
    modulok, hianyok = {}, []
    if konyvtar not in sys.path:
        sys.path.insert(0, konyvtar)
    regi = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        for nev in MERO_MODULOK:
            p = os.path.join(konyvtar, nev + '.py')
            if not os.path.isfile(p):
                hianyok.append((nev, 'nincs meg: %s' % p))
                continue
            try:
                spec = importlib.util.spec_from_file_location('ki16_szamlalo_%s_%d' % (nev, abs(hash(p))), p)
                m = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(m)
                okok, fv = tuple(m.OK_IDK), m.talalatok
            except Exception as e:   # a hibás mérő nem zöld: hiányként jelentjük
                hianyok.append((nev, 'nem tölthető be: %s: %s' % (type(e).__name__, e)))
                continue
            idegen = [o for o in okok if o not in OKOK]
            if idegen:
                hianyok.append((nev, 'ismeretlen ok az OK_IDK-ban: %s' % ', '.join(idegen)))
                continue
            modulok[nev] = (okok, fv)
    finally:
        sys.dont_write_bytecode = regi
    if not hianyok:
        lefedett = {o for okok, _ in modulok.values() for o in okok}
        if lefedett != set(OKOK):
            hianyok.append(('*', 'az OK_IDK uniója nem a 14 ok; hiányzik: %s' % ', '.join(sorted(set(OKOK) - lefedett))))
    return modulok, hianyok


def lapot_mer(modulok, lap, szoveg):
    """[(ok_id, sor, idezet)] a lap szövegére, minden modullal; a sorszám 1-től (mint a találatlistában)."""
    ki = []
    for nev in MERO_MODULOK:
        okok, fv = modulok[nev]
        for ok, sor, idezet in fv(lap, szoveg):
            if ok not in okok:
                raise ValueError('a %s modul idegen okot adott: %s' % (nev, ok))
            if int(sor) < 1:
                raise ValueError('a %s modul 1-nél kisebb sorszámot adott (%s, %s, %r)' % (nev, ok, lap, sor))
            ki.append((ok, int(sor), str(idezet)))
    return ki


# ----------------------------------------------------------------------------- döntések
def _dt_sorok(szoveg, ki):
    for sor in (szoveg or '').replace('\r\n', '\n').split('\n'):
        m = DT_SOR_RX.match(sor)
        if m:
            ki[m.group(1)] = ki.get(m.group(1), '') + sor


def dontes_szamok(root, ref=None):
    """{DT: a táblasor szövege} a ref-ben (vagy a munkafában): a `DONTESEK.md` és a `dontesek/uj/*.md` táblasorai."""
    ki = {}
    _dt_sorok(olvas(root, DONTESEK, ref), ki)
    if ref is not None:
        utak = [u for u in ref_fajlok(root, ref, DONTES_UJ_MAPPA) if u.endswith('.md')]
    else:
        mappa = os.path.join(root, *DONTES_UJ_MAPPA.split('/'))
        utak = ['%s/%s' % (DONTES_UJ_MAPPA, f) for f in (os.listdir(mappa) if os.path.isdir(mappa) else []) if f.endswith('.md')]
    for u in utak:
        _dt_sorok(olvas(root, u, ref), ki)
    return ki


def szo_egyezes(azonosito, szoveg):
    """Az azonosító szóhatáros előfordulása a szövegben (a `KI-ATLAG` nem találja a `KI-ATLAG2`-t, a `HAMART-001` a `HAMART-0010`-t;
    KI16.4 Opus-kör E4)."""
    return re.search(r'(?<![\w-])%s(?![\w-])' % re.escape(azonosito), szoveg or '') is not None


def idezet_ervenyes(szoveg):
    """Igaz, ha a mezőben áll „…” idézet legalább IDEZET_MIN_KAR nem szóköz jellel és IDEZET_MIN_SZO szóval."""
    for m in IDEZET_RX.finditer(szoveg or ''):
        belso = m.group(1)
        szavak = [w for w in belso.split() if sum(c.isalpha() for c in w) >= 2]
        kulonbozo = {w.casefold() for w in szavak}   # E5: az ismételt „xx xx xx …” nem idézet
        if len(re.sub(r'\s', '', belso)) >= IDEZET_MIN_KAR and len(szavak) >= IDEZET_MIN_SZO and len(kulonbozo) >= IDEZET_MIN_SZO:
            return True
    return False


# ----------------------------------------------------------------------------- táblák
def tabla_ertelmez(szoveg, nev=TABLA, ismert=None):
    """(sorok {(ok, lap): (sorszám, dict)}, hibák [(sor, üzenet)]); a hibák F7. `ismert`: a megengedett lapok (None: bármely
    nem üres azonosító, az alap és a régi tábla saját lapjaira)."""
    sorok, hibak = {}, []
    t = tsv(szoveg)
    if not t:
        return sorok, [(1, '%s: nincs fejlécsor' % nev)] if szoveg is not None else []
    n0, fej = t[0]
    if tuple(fej) != TABLA_OSZLOPOK:
        return sorok, [(n0, '%s: a fejléc eltér (várt: %s)' % (nev, ' '.join(TABLA_OSZLOPOK)))]
    for n, mezok in t[1:]:
        if len(mezok) != len(TABLA_OSZLOPOK):
            hibak.append((n, 'mezőszám %d, várt %d' % (len(mezok), len(TABLA_OSZLOPOK))))
            continue
        d = dict(zip(TABLA_OSZLOPOK, mezok))
        if d['ok_id'] not in OKOK:
            hibak.append((n, 'ismeretlen ok: %r (a 14 ok egyike kell)' % d['ok_id']))
        if not d['lap'].strip() or (ismert is not None and d['lap'] not in ismert):
            hibak.append((n, 'ismeretlen lap: %r (az %s azonosítója kell)' % (d['lap'], MOTIVUMOK)))
        if not re.fullmatch(r'[0-9]+', d['szam']):
            hibak.append((n, 'a `szam` nemnegatív egész kell legyen, nem %r' % d['szam']))
        if not HEX40_RX.match(d['fej']):
            hibak.append((n, 'a `fej` teljes (40 jegyű) commit-hash kell legyen, nem %r' % d['fej']))
        if not HEX64_RX.match(d['lap_sha256']):
            hibak.append((n, 'a `lap_sha256` 64 jegyű kis hex kell legyen, nem %r' % d['lap_sha256']))
        kulcs = (d['ok_id'], d['lap'])
        if kulcs in sorok:
            hibak.append((n, 'a (%s, %s) pár kétszer áll' % kulcs))
        sorok[kulcs] = (n, d)
    return sorok, hibak


def sajat_lapok(sorok):
    """A tábla saját lapjai, az első előfordulás sorrendjében."""
    ki = []
    for (_o, l), _ in sorted(sorok.items(), key=lambda x: x[1][0]):
        if l not in ki:
            ki.append(l)
    return ki


def tabla_teljesseg(sorok, mertek=None):
    """A nem üres tábla F7-hibái: mind a 14 ok × lap pár, egy fej, laponként egy sha. `mertek`: az elvárt lapok (None: a
    tábla saját lapjai, teljes téglalap)."""
    hibak = []
    mertek = sajat_lapok(sorok) if mertek is None else mertek
    hiany = [(o, l) for o in OKOK for l in mertek if (o, l) not in sorok]
    if hiany:
        hibak.append((0, 'hiányzó (ok, lap) pár: %d db (pl. %s); a mérés mind a 14 okot × %d lapot írja'
                      % (len(hiany), ', '.join('%s/%s' % p for p in hiany[:3]), len(mertek))))
    fejek = {d['fej'] for _, d in sorok.values()}
    if len(fejek) > 1:
        hibak.append((0, 'a táblában több mért fej áll (%s): egy mérés egy fej' % ', '.join(sorted(f[:7] for f in fejek))))
    for lap in sajat_lapok(sorok):
        shak = {d['lap_sha256'] for (o, l), (_, d) in sorok.items() if l == lap}
        if len(shak) > 1:
            hibak.append((0, 'a %s lapnak több sha256-ja áll a táblában' % lap))
    return hibak


def kivetel_ertelmez(szoveg, dt_ismert=None):
    """(kivételek {(ok, lap): (sorszám, dict)}, hibák [(feltétel, sor, üzenet)]). `dt_ismert`: a definiált DT-számok
    (None: nem vetjük össze)."""
    kiv, hibak = {}, []
    if szoveg is None:
        return kiv, hibak
    t = tsv(szoveg)
    if not t:
        return kiv, [('F7', 1, '%s: nincs fejlécsor' % KIVETELEK)]
    n0, fej = t[0]
    if tuple(fej) != KIVETEL_OSZLOPOK:
        return kiv, [('F7', n0, '%s: a fejléc eltér (várt: %s)' % (KIVETELEK, ' '.join(KIVETEL_OSZLOPOK)))]
    for n, mezok in t[1:]:
        if len(mezok) != len(KIVETEL_OSZLOPOK):
            hibak.append(('F7', n, 'mezőszám %d, várt %d' % (len(mezok), len(KIVETEL_OSZLOPOK))))
            continue
        d = dict(zip(KIVETEL_OSZLOPOK, mezok))
        jo = True
        if d['ok_id'] not in OKOK:
            hibak.append(('F7', n, 'ismeretlen ok: %r' % d['ok_id']))
            jo = False
        if d['lap'] not in LAPOK_MERCE:
            hibak.append(('F7', n, 'kivétel csak a nulla-mérce lapjaira (%s) állhat, nem %r: a többi lapon a szám nem nőhet, '
                                   'kivétellel sem' % (', '.join(LAPOK_MERCE), d['lap'])))
            jo = False
        if not re.fullmatch(r'[1-9][0-9]*', d['db']):
            hibak.append(('F7', n, 'a `db` pozitív egész kell legyen (a kivétel nem nulla), nem %r' % d['db']))
            jo = False
        if not d['indok'].strip():
            hibak.append(('F7', n, 'az `indok` üres'))
            jo = False
        if len(d['jeloles'].strip()) < 3:
            hibak.append(('F7', n, 'a `jeloles` üres: a lapon maradó kivételt az olvasónak jelölni kell, a jelölés szó szerinti szövegével'))
            jo = False
        if d['osztaly'].strip() != 'forras-egyedi' or d['besorolta'].strip() in ('', '-'):
            hibak.append(('F5', n, 'a (%s, %s) kivétel nem igazolt `forras-egyedi` (osztaly=%r, besorolta=%r): az osztályt a '
                                   'független ellenőr adja' % (d['ok_id'], d['lap'], d['osztaly'], d['besorolta'])))
            jo = False
        if not PROV_RX.match(d['proveniencia']):
            hibak.append(('F7', n, 'a `proveniencia` nem `manual` és nem `scope=… | forras=… | ts=…`'))
            jo = False
        if not DONTES_MEZO_RX.match(d['dontes'].strip()):
            hibak.append(('F7', n, 'a `dontes` csak `-` vagy DT-szám(ok) lehet (vesszővel), nem %r' % d['dontes']))
            jo = False
        if not IDEZET_MEZO_RX.match(d['szerkeszto_idezet'].strip()):
            hibak.append(('F7', n, 'a `szerkeszto_idezet` csak `-` vagy egyetlen „…” idézet lehet, nem %r' % d['szerkeszto_idezet']))
            jo = False
        dtk = DT_RX.findall(d['dontes'])
        ismeretlen = [x for x in dtk if dt_ismert is not None and x not in dt_ismert]
        targyidegen = [x for x in dtk if dt_ismert is not None and x in dt_ismert
                       and not (szo_egyezes(d['ok_id'], dt_ismert[x]) and szo_egyezes(d['lap'], dt_ismert[x]))]
        if targyidegen:
            hibak.append(('F5', n, 'a (%s, %s) kivétel döntése (%s) nem erről a párról szól: a döntés sorában nem áll az ok és '
                                   'a lap azonosítója' % (d['ok_id'], d['lap'], ', '.join(targyidegen))))
            jo = False
        if ismeretlen:
            hibak.append(('F5', n, 'a (%s, %s) kivétel döntése (%s) nincs a `DONTESEK.md`-ben és a `dontesek/uj/*.md`-ben'
                          % (d['ok_id'], d['lap'], ', '.join(ismeretlen))))
            jo = False
        elif not dtk and not idezet_ervenyes(d['szerkeszto_idezet']):
            hibak.append(('F5', n, 'a (%s, %s) kivételnek nincs döntése: sem létező DT-szám a `dontes`-ben, sem a szerkesztő '
                                   '„…” idézett mondata (legalább %d jel és %d szó) a `szerkeszto_idezet`-ben'
                          % (d['ok_id'], d['lap'], IDEZET_MIN_KAR, IDEZET_MIN_SZO)))
            jo = False
        kulcs = (d['ok_id'], d['lap'])
        if kulcs in kiv:
            hibak.append(('F7', n, 'a (%s, %s) kivétel kétszer áll' % kulcs))
            jo = False
        if jo:
            kiv[kulcs] = (n, d)
    return kiv, hibak


def lista_ertelmez(szoveg, ut, ismert=None):
    """(számok {(ok, lap): db}, a lista fej-megjegyzése, hibák [(sor, üzenet)]); a hibák F2. A sorszám 1-től."""
    szamok, hibak = {}, []
    fej_megj = None
    for s in (szoveg or '').replace('\r\n', '\n').split('\n'):
        m = LISTA_FEJ_RX.match(s)
        if m:
            fej_megj = m.group(1)
            break
    t = tsv(szoveg)
    if not t or tuple(t[0][1]) != LISTA_OSZLOPOK:
        return szamok, fej_megj, [(1, '%s: a találatlista fejléce nem `%s`' % (ut, ' '.join(LISTA_OSZLOPOK)))]
    for n, mezok in t[1:]:
        if len(mezok) != len(LISTA_OSZLOPOK) or (ismert is not None and mezok[0] not in ismert) or not mezok[0] or mezok[2] not in OKOK \
                or not re.fullmatch(r'[1-9][0-9]*', mezok[1]):
            hibak.append((n, '%s: hibás találatsor' % ut))
            continue
        kulcs = (mezok[2], mezok[0])
        szamok[kulcs] = szamok.get(kulcs, 0) + 1
    return szamok, fej_megj, hibak


def kesz_okok(root, zart=None, ki18=False, ref=None):
    if ki18:
        return set(OKOK)
    ki = set(zart or ())
    t = tsv(olvas(root, HIBAOKOK, ref))
    if t and 'ok_id' in t[0][1] and 'allapot' in t[0][1]:
        i_ok, i_all = t[0][1].index('ok_id'), t[0][1].index('allapot')
        for _n, m in t[1:]:
            if len(m) > max(i_ok, i_all) and m[i_ok] in OKOK and m[i_all].strip() == 'kesz':
                ki.add(m[i_ok])
    return ki


def nem_teljes_okok(root, ref):
    """[(ok, hatókör)]: a 14 ok közül azok, amelyek számlálója a ref `adat/hibaokok.tsv`-je szerint nem `teljes` hatókörű."""
    hat = {}
    t = tsv(olvas(root, HIBAOKOK, ref))
    if t and 'ok_id' in t[0][1] and 'szamlalo_hatokor' in t[0][1]:
        i_ok, i_h = t[0][1].index('ok_id'), t[0][1].index('szamlalo_hatokor')
        hat = {m[i_ok]: m[i_h].strip() for _n, m in t[1:] if len(m) > max(i_ok, i_h)}
    return [(o, hat.get(o) or 'nincs megadva') for o in OKOK if hat.get(o) != 'teljes']


# ----------------------------------------------------------------------------- F3 mérőváltozásnál: az alap újramérése
MERO_BEMENETEK = ('konkordancia/TAHOT_kivonat.tsv', 'konkordancia/Konyv_normalizalo_tabla.tsv',
                  'konkordancia/Karoli_versmegfeleltetes.tsv')   # amit az adat.py olvas
ALAP_UJRA_FEJ_RX = re.compile(r'^# alap_fej=([0-9a-f]{40}) \| mero=([0-9a-f]{64}) \| lap_sha256=(\S+)')


def mero_hash(root, ref):
    """A mérő (mero_e: a számlálók és az adatuk, tesztek nélkül) sha256-ja a `ref` commitban; None, ha nem számolható.
    Két ref mérője pontosan akkor azonos, ha a hash egyezik."""
    fajlok = set()
    for mappa in (MERO_MAPPA.rstrip('/'), MERO_ADAT_MAPPA.rstrip('/')):
        ki = git(root, 'ls-tree', '-r', '--name-only', ref, '--', mappa)
        if ki is None:
            return None
        fajlok |= {utvonal(x) for x in ki.split('\n') if x.strip()}
    h = hashlib.sha256()
    for f in sorted({x for x in fajlok if mero_e(x)} | set(MERO_BEMENETEK)):
        t = olvas(root, f, ref)
        if t is None and f in MERO_BEMENETEK:
            t = ''   # a bemenet nincs meg ezen a commiton (üres hash-tartalom)
        if t is None:
            return None
        h.update(f.encode('utf-8') + b'\0' + t.encode('utf-8') + b'\0')
    return h.hexdigest()


def alap_ujra_ut(alap_tabla_fej, mero):
    return '%s/alap_%s_%s.tsv' % (LISTA_MAPPA, alap_tabla_fej[:7], mero[:7])


def alap_ujra_lista_ut(alap_tabla_fej, mero):
    return '%s/alap_%s_%s_lista.tsv' % (LISTA_MAPPA, alap_tabla_fej[:7], mero[:7])


def alap_ujra_ertelmez(szoveg, alaplapok):
    """(fej, mero, {lap: sha}, {(ok, lap): (régi, új)}, hibák) a gép írta alap-újramérés fájlból; `alaplapok`: az alap
    táblájának lapjai."""
    sorok = (szoveg or '').replace('\r\n', '\n').split('\n')
    m = ALAP_UJRA_FEJ_RX.match(sorok[0]) if sorok else None
    if not m:
        return None, None, {}, {}, ['a fejléc (`# alap_fej=… | mero=… | lap_sha256=…`) hibás']
    shak = {}
    for x in m.group(3).split(','):
        l, _, v = x.partition(':')
        shak[l] = v
    hibak, szamok = [], {}
    if len(sorok) < 2 or sorok[1].split('\t') != list(ALAP_UJRA_OSZLOPOK):
        hibak.append('az oszlopfejléc hibás')
    for sor in sorok[2:]:
        if not sor.strip():
            continue
        m2 = sor.split('\t')
        if len(m2) != 4 or m2[0] not in OKOK or m2[1] not in alaplapok or not m2[2].isdigit() or not m2[3].isdigit():
            hibak.append('hibás sor: %r' % sor[:60])
            continue
        szamok[(m2[0], m2[1])] = (int(m2[2]), int(m2[3]))
    if not hibak and len(szamok) != len(OKOK) * len(alaplapok):
        hibak.append('nem teljes: %d pár a %d-ból' % (len(szamok), len(OKOK) * len(alaplapok)))
    return m.group(1), m.group(2), shak, szamok, hibak


def alap_ujra_ellenorzes(root, alap, fej_hash, alap_sorok):
    """F3 mérőváltozásnál: ({(ok, lap): (régi, új)}, None) vagy (None, hiba). A „nem tudom” nem zöld."""
    fejek = {d['fej'] for (_, d) in alap_sorok.values()}
    if len(fejek) != 1:
        return None, 'az alap táblája nem egyetlen mért fejre szól: az alap nem mérhető újra'
    afej = next(iter(fejek))
    mh = mero_hash(root, fej_hash)
    if mh is None:
        return None, 'a fej mérője nem hash-elhető'
    ut = alap_ujra_ut(afej, mh)
    sz = olvas(root, ut, fej_hash)
    if sz is None:
        return None, ('a mérő az alap (%s) óta változott, és nincs alap-újramérés (%s): az alap száma az új mérővel nem ismert. '
                      'Kijárat: python eszkozok/lap_hibaszam.py --alap-ujramer --alap-elonezet-gyoker <az alap lapjainak mappája> '
                      '--alap %s --fej HEAD, majd a fájl commitja' % (alap, ut, alap))
    alaplapok = sajat_lapok(alap_sorok)
    f, mero, shak, szamok, hibak = alap_ujra_ertelmez(sz, alaplapok)
    if hibak:
        return None, 'az alap-újramérés (%s) hibás: %s' % (ut, '; '.join(hibak[:2]))
    if f != afej or mero != mh:
        return None, 'az alap-újramérés (%s) fejléce nem az alap mért fejére (%s) és a fej mérőjére szól' % (ut, afej[:7])
    for l in alaplapok:
        tsha = next((d['lap_sha256'] for (o, ll), (_, d) in alap_sorok.items() if ll == l), None)
        if shak.get(l) != tsha:
            return None, 'az alap-újramérés (%s) lapja (%s) nem az alap mért lapja' % (ut, l)
    lut = alap_ujra_lista_ut(afej, mh)
    lsz = olvas(root, lut, fej_hash)
    if lsz is None:
        return None, 'az alap-újramérésnek (%s) nincs gép írta találatlistája (%s): a szám nem számolható újra' % (ut, lut)
    lszamok, lfej, lhibak = lista_ertelmez(lsz, lut, set(alaplapok))
    if lhibak or lfej != afej:
        return None, 'az alap-újramérés találatlistája (%s) hibás vagy nem az alap mért fejére szól' % lut
    for k in [(o, l) for o in OKOK for l in alaplapok]:
        if lszamok.get(k, 0) != szamok[k][1]:
            return None, 'az alap-újramérés (%s) új-mérős száma (%s, %s) %d, a gép írta találatlistában %d' % (ut, k[0], k[1], szamok[k][1], lszamok.get(k, 0))
    for k, (_, d) in alap_sorok.items():
        if d['szam'].isdigit() and k in szamok and szamok[k][0] != int(d['szam']):
            return None, 'az alap-újramérés (%s) régi száma (%s, %s) nem az alap táblájáé' % (ut, k[0], k[1])
    return szamok, None


# ----------------------------------------------------------------------------- a kapu
def ellenoriz(root=None, alap='origin/main', fej='HEAD', valtozott=None, zart=None, ki18=False,
              elonezet=None, egyezes=None, kotelezo=True, mero_konyvtar=None):
    """A kapu. Visszaad: (bukások [(feltétel, fájl, sor, üzenet)], állapot {(ok, lap): 'KÉSZ'|'KIVÉTEL'|'NYITOTT'}).

    A táblákat a `fej` commitjából olvassa. `kotelezo=False` (CI, E56): ha a diff (`valtozott`) sem lapbemenetet, sem
    mérőt, sem kapufájlt nem érint, nincs mérés; üres táblát csak akkor fogad el, ha a diff lapbemenetet nem érint, az
    alapon sincs mérés, és kész KI16-ok sincs. `kotelezo=True` (CLI): az üres tábla mindig BUKÁS."""
    root = root or ROOT
    buk = []

    def b(felt, fajl, sor, uzenet):
        buk.append((felt, fajl, sor, uzenet))

    fej_hash = rev(root, fej)
    if fej_hash is None:
        b('F1', TABLA, 0, 'a fej (%s) nem oldható fel' % fej)
        return buk, {}
    if valtozott is None:
        if alap is None:
            b('F1', TABLA, 0, 'nincs alap-ref: a diff és a növekedés nem mérhető')
            return buk, {}
        try:
            valtozott = valtozott_fajlok(root, alap, fej_hash)
        except GitHiba as e:
            b('F1', TABLA, 0, str(e))
            return buk, {}
    valtozott = [utvonal(f) for f in valtozott if f and f.strip()]
    lb = adat_lapbemenet(root)
    lapbe = sorted(f for f in valtozott if lapbemenet_e(f, lb))
    mero = sorted(f for f in valtozott if mero_e(f))
    if not kotelezo and not lapbe and not mero and not any(kapufajl_e(f) for f in valtozott):
        return [], {}

    # F6: a mérő és a lapbemenet egy diffben
    if lapbe and mero:
        b('F6', mero[0], 0, 'ugyanez a diff írja a mérőt (%s) és a lapbemenetet (%s): előbb a mérő, külön PR-ban'
          % (', '.join(mero[:2]), ', '.join(lapbe[:2])))

    try:
        osszes = lapok(root, fej_hash)
    except ValueError as e:
        b('F7', MOTIVUMOK, 0, str(e))
        return buk, {}
    for l in LAPOK_KIADANDO:
        if l not in osszes:
            b('F7', MOTIVUMOK, 0, 'a kiadandó %s lap nincs a motívumok közt' % l)

    # F7/F5: séma
    szoveg = olvas(root, TABLA, fej_hash)
    if szoveg is None:
        b('F7', TABLA, 0, 'a tábla hiányzik')
        sorok = {}
    else:
        sorok, hibak = tabla_ertelmez(szoveg, ismert=set(osszes))
        for n, u in hibak:
            b('F7', TABLA, n, u)
    # a mért lapok: minden motívum, a tábla fejéhez tartozó, gép írta kimaradt-fájl lapjai nélkül (KI22.17)
    kimaradt = {}
    if sorok:
        kfej = next(iter(sorok.values()))[1]['fej']
        kut = kimaradt_ut(kfej)
        ksz = olvas(root, kut, fej_hash)
        if ksz is None:
            b('F7', kut, 0, 'a mért fejhez (%s) nincs kimaradt-lista (üresen is állnia kell): a mérendő lapok köre nem '
                            'ismert' % kfej[:7])
        else:
            elso = ksz.lstrip('\ufeff').split('\n', 1)[0].rstrip('\r')
            m = LISTA_FEJ_RX.match(elso)
            if not m or m.group(1) != kfej or not PROV_GEP_RX.match(elso.partition(' | ')[2]):
                b('F2', kut, 1, 'az első sor nem a gép írta `# fej=<a tábla feje> | scope=… | forras=…--meres… | ts=…`')
            kimaradt, khib = kimaradt_ertelmez(ksz, kut, set(osszes))
            for n, u in khib:
                b('F7', kut, n, u)
    mertek = [l for l in osszes if l not in kimaradt]
    if sorok:
        for n, u in tabla_teljesseg(sorok, mertek):
            b('F7', TABLA, n, u)
        for l in sajat_lapok(sorok):
            if l in kimaradt:
                b('F7', TABLA, 0, 'a %s lap a táblában is és a kimaradt-listában is áll' % l)
    kszoveg = olvas(root, KIVETELEK, fej_hash)
    if kszoveg is None:
        b('F7', KIVETELEK, 0, 'a kivételtábla hiányzik (fejléccel, üresen is állnia kell)')
    kiv, khibak = kivetel_ertelmez(kszoveg, dontes_szamok(root, fej_hash))
    for felt, n, u in khibak:
        b(felt, KIVETELEK, n, u)

    alap_sorok = {}
    if alap is not None:
        alap_letezik = git(root, 'cat-file', '-e', '%s:%s' % (alap, TABLA)) is not None
        alap_szoveg = git(root, 'show', '%s:%s' % (alap, TABLA))
        if alap_letezik and alap_szoveg is None:
            b('F3', TABLA, 0, 'az alap (%s) táblája nem olvasható: a növekedés nem mérhető' % alap)
        elif alap_szoveg is not None:
            alap_sorok, ahibak = tabla_ertelmez(alap_szoveg)
            if ahibak or (alap_sorok and tabla_teljesseg(alap_sorok)):
                b('F3', TABLA, 0, 'az alap (%s) táblája hibás vagy nem teljes (a saját lapjaira mind a 14 ok kell): a '
                                  'növekedés nem mérhető' % alap)
            if sorok:     # lazítás ellen: az alapon mért lap nem tűnhet el (a motívum törlésével sem)
                for l in sajat_lapok(alap_sorok):
                    if l not in sajat_lapok(sorok):
                        b('F3', TABLA, 0, 'az alapon (%s) mért %s lap a fej táblájából eltűnt' % (alap, l))
    elif sorok:
        b('F1', TABLA, 0, 'nincs alap-ref: a növekedés (F3) nem mérhető')
    kesz = kesz_okok(root, zart, ki18, fej_hash)
    if alap is not None and not ki18:
        kesz |= kesz_okok(root, None, False, alap)   # a kész állapot a kapun át nem vonható vissza (Codex #1354)

    if not sorok:
        # Bootstrap-mentesség: ha az alapon még nincs kapu (`eszkozok/lap_hibaszam.py`), ezt a PR-t hozza be a kaput; a
        # CI-ben nincs mihez mérni, a „nincs mérés” itt nem bukik. Amint a kapu a main-en áll, a szabály teljes.
        mb = git(root, 'merge-base', alap, fej_hash) if alap is not None else None
        fo = rev(root, 'origin/main')
        fo_nincs = fo is None or git(root, 'cat-file', '-e', '%s:eszkozok/lap_hibaszam.py' % fo) is None
        if not kotelezo and mb and fo_nincs and git(root, 'cat-file', '-e', '%s:eszkozok/lap_hibaszam.py' % mb.strip()) is None:
            return buk, {}   # ez az E56 saját bevezető PR-jára szól: a PR alapján (merge-base) még nincs kapu
        if kotelezo or lapbe or alap_sorok or kesz:
            ok = ('a diff lapbemenetet érint (%s)' % ', '.join(lapbe[:3]) if lapbe else
                  'az alapon van mérés, a fejen nincs' if alap_sorok else
                  'kész KI16-ok áll (%s), a kész állapot mérés nélkül nem igazolható' % ', '.join(sorted(kesz)) if kesz else
                  'a kapu mérést követel')
            alapmeres = '' if alap_sorok else 'a KI16.5 alapmérés hiányzik (`%s` üres); ' % TABLA
            b('F1', TABLA, 0, '%snincs mérés, pedig %s: a „nem tudom” nem zöld. Kijárat: %s' % (alapmeres, ok, KIJARAT))
        return buk, {}

    tabla_fej = next(iter(sorok.values()))[1]['fej']

    # F2: kézi a szám -- a gép írta proveniencia és találatlista
    for (o, l), (n, d) in sorted(sorok.items()):
        if not PROV_GEP_RX.match(d['proveniencia']):
            b('F2', TABLA, n, 'a (%s, %s) proveniencia nem a gépé (`scope=… | forras=…lap_hibaszam.py --meres… | ts=…`): '
                              'a számot a `--meres` írja' % (o, l))
            break
    lut = lista_ut(tabla_fej)
    lszoveg = olvas(root, lut, fej_hash)
    if lszoveg is None:
        b('F2', lut, 0, 'a mért fejhez (%s) nincs gép írta találatlista' % tabla_fej[:7])
    else:
        lszamok, lfej, lhibak = lista_ertelmez(lszoveg, lut, set(mertek))
        for n, u in lhibak:
            b('F2', lut, n, u)
        if lfej != tabla_fej:
            b('F2', lut, 1, 'a találatlista `# fej=` sora (%s) nem a tábla fejére (%s) szól' % (lfej, tabla_fej))
        for (o, l), (n, d) in sorted(sorok.items()):
            if d['szam'].isdigit() and int(d['szam']) != lszamok.get((o, l), 0):
                b('F2', TABLA, n, 'a (%s, %s) száma %s, a gép írta találatlistában %d' % (o, l, d['szam'], lszamok.get((o, l), 0)))

    # F1: elavult a mérés
    if not HEX40_RX.match(tabla_fej) or rev(root, tabla_fej) is None:
        b('F1', TABLA, 0, 'a mért fej (%s) nem oldható fel' % tabla_fej)
    elif subprocess.call(['git', 'merge-base', '--is-ancestor', tabla_fej, fej_hash], cwd=root,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) != 0:
        b('F1', TABLA, 0, 'a mért fej (%s) nem őse a fejnek (%s)' % (tabla_fej[:7], fej_hash[:7]))
    else:
        d = git(root, 'diff', '--name-only', '--no-renames', tabla_fej, fej_hash)
        if d is None:
            b('F1', TABLA, 0, 'a mért fej óta a diff nem számolható')
        else:
            uj = [f for f in d.split('\n') if f.strip() and (lapbemenet_e(f.strip(), lb) or mero_e(f.strip()))]
            felmentett = [f for f in uj if csak_szamkiosztas(root, utvonal(f), tabla_fej, fej_hash)]
            if felmentett:
                print('F1: számkiosztás miatt felmentve (csak a lapra nem kerülő proveniencia-oszlop helyőrzői cserélődtek, '
                      'origin/main naplója szerint): %s' % ', '.join(felmentett))
                uj = [f for f in uj if f not in felmentett]
            if uj:
                b('F1', TABLA, 0, 'a mért fej (%s) óta lapbemenet vagy mérő változott (%s%s): újramérés kell. Kijárat: %s'
                  % (tabla_fej[:7], ', '.join(uj[:3]), ', …' if len(uj) > 3 else '', KIJARAT))

    # F3: nő a szám. Ha a mérő az alapon és a fejen azonos, a fejet az alap tábla-számához mérjük; ha a mérő változott
    # (mérő-PR), az alap számát az alap lapjain az új mérővel újramérték (`--alap-ujramer`), és a fejet ehhez mérjük:
    # a mérés javulása nem a lap romlása. Nincs vagy hibás újramérés: BUKÁS („nem tudom” sosem zöld).
    ujra, ujra_vart = {}, False
    if alap_sorok and alap is not None:
        _ah, _fh = mero_hash(root, alap), mero_hash(root, fej_hash)
        if _ah is None or _fh is None:
            b('F3', TABLA, 0, 'a mérő hash-e nem számolható (alap: %s): az F3 nem mérhető' % alap)
        elif _ah != _fh:
            ujra_vart = True
            ujra, _hiba = alap_ujra_ellenorzes(root, alap, fej_hash, alap_sorok)
            if _hiba:
                b('F3', TABLA, 0, _hiba)
                ujra = {}
    for (o, l), (n, d) in sorted(sorok.items()):
        a = alap_sorok.get((o, l))
        if a and d['szam'].isdigit() and a[1]['szam'].isdigit():
            if (o, l) in ujra:
                regi_a, uj_a = ujra[(o, l)]
                if int(d['szam']) > uj_a:
                    b('F3', TABLA, n, 'a (%s, %s) száma nőtt: alap (régi mérő) %d → alap (új mérő) %d → fej %s; a mérés javulása %d, '
                                      'a lap romlása %d (alap: %s)' % (o, l, regi_a, uj_a, d['szam'], uj_a - regi_a,
                                                                       int(d['szam']) - uj_a, alap))
            elif int(d['szam']) > int(a[1]['szam']) and not ujra_vart:
                b('F3', TABLA, n, 'a (%s, %s) száma nőtt: %s → %s (alap: %s)' % (o, l, a[1]['szam'], d['szam'], alap))

    # F4: kint maradt egy kész ok; az állapot
    allapot = {}
    for (o, l), (n, d) in sorted(sorok.items()):
        szam = int(d['szam']) if d['szam'].isdigit() else -1
        k = kiv.get((o, l))
        if szam == 0:
            allapot[(o, l)] = 'KÉSZ'
            if k:
                b('F4', KIVETELEK, k[0], 'a (%s, %s) száma 0, a kivétel felesleges: a kész állapot kivétel nélkül áll; töröld' % (o, l))
        elif k and szam <= int(k[1]['db']):
            allapot[(o, l)] = 'KIVÉTEL'
        else:
            allapot[(o, l)] = 'NYITOTT'
            if o in kesz and l in LAPOK_MERCE:
                b('F4', TABLA, n, 'a kész ok (%s) a nulla-mércés %s lapon %d találatot mutat%s' % (
                    o, l, szam, ', több, mint a kivétel (%s)' % k[1]['db'] if k else ', és nincs rá kivétel'))

    # a KI18 előtt a mérce minden lapja mért (a ki nem mért lap nem 0)
    if ki18:
        for l in LAPOK_MERCE:
            if l not in mertek:
                b('F4', TABLA, 0, 'a nulla-mércés %s lap nincs mérve (kimaradt vagy nincs a motívumok közt): a „nem tudom” '
                                  'nem zöld' % l)

    # F8/F9 (KI16-K): a mérés hatóköre és a kivétel jelölése
    if ki18:
        for o, h in nem_teljes_okok(root, fej_hash):
            b('F8', HIBAOKOK, 0, 'a(z) %s számlálójának hatóköre `%s`, nem `teljes`: a „nem tudom” nem zöld' % (o, h))
    lapmappa, jelolesek = egyezes or elonezet, {}
    for (o, l), a_ in sorted(allapot.items()):
        if a_ != 'KIVÉTEL':
            continue
        kn, kd = kiv[(o, l)]
        p = lap_ut(lapmappa, l) if lapmappa else None
        if p is None:
            if ki18:
                b('F9', KIVETELEK, kn, 'a (%s, %s) kivétel jelölése lap nélkül nem igazolható: add meg a lapok mappáját (--egyezes)' % (o, l))
            continue
        jel = unicodedata.normalize('NFC', kd['jeloles'].strip())
        jelolesek.setdefault((l, jel), []).append((o, kn, int(sorok[(o, l)][1]['szam'])))
        if any(len(m) == len(LISTA_OSZLOPOK) and m[0] == l and m[3].strip() == jel for _n, m in tsv(lszoveg)):
            b('F9', KIVETELEK, kn, 'a (%s, %s) kivétel `jeloles`-e maga a talált hibás szöveg, nem jelölés: `%s`' % (o, l, jel))
    for (l, jel), tetelek in sorted(jelolesek.items()):     # a közös jelölés darabszáma a kivételek közt oszlik meg
        kell, db = sum(x[2] for x in tetelek), lap_szoveg(lap_ut(lapmappa, l)).count(jel)
        if db < kell:
            b('F9', KIVETELEK, tetelek[0][1], 'a %s lapon a `%s` jelölés %d helyen áll, a kivételek (%s) %d találatot takarnak: '
              'néma kivétel nincs' % (l, jel, db, ', '.join(x[0] for x in tetelek), kell))

    # a lapon újraszámolt szám és sha256 (`--elonezet-gyoker`, a `kesz` a kapitány gépén)
    if elonezet:
        _tfejek = {d['fej'] for (_, d) in sorok.values()}
        if len(_tfejek) == 1:
            _h = lap_fej_hibaja(elonezet, next(iter(_tfejek)), root, lb)
            if _h:
                b('F2', TABLA, 0, _h)
        modulok, hianyok = mero_betolt(mero_konyvtar)
        for nev, u in hianyok:
            b('F2', MERO_MAPPA + nev + '.py', 0, 'a számláló %s: a lapon nem számolható újra' % u)
        # a kimaradt-lista nem térhet el attól, amit a lapok generálása mondott (hiányzó fájl = üres lista)
        np, mappa_kimaradt = os.path.join(elonezet, NEM_GENERALHATO), {}
        if os.path.isfile(np):
            with open(np, encoding='utf-8-sig') as f:
                mappa_kimaradt, nhib = kimaradt_ertelmez(f.read(), NEM_GENERALHATO, set(osszes))
            for _n, u in nhib:
                b('F2', TABLA, 0, u)
        if set(mappa_kimaradt) != set(kimaradt):
            b('F2', TABLA, 0, 'a kimaradt-lista lapjai (%s) nem a mappa %s lapjai (%s)'
              % (', '.join(sorted(kimaradt)) or '-', NEM_GENERALHATO, ', '.join(sorted(mappa_kimaradt)) or '-'))
        for lap in kimaradt:
            if lap_ut(elonezet, lap) is not None:
                b('F2', TABLA, 0, 'a %s lap kimaradtnak van jelölve, pedig megvan a mappában (%s)' % (lap, elonezet))
        for lap in mertek:
            p = lap_ut(elonezet, lap)
            if p is None:
                b('F2', TABLA, 0, 'a %s lap nincs meg a mappában (%s)' % (lap, elonezet))
                continue
            sha = sha256_fajl(p)
            tsha = next((d['lap_sha256'] for (o, l), (_, d) in sorok.items() if l == lap), None)
            if sha != tsha:
                b('F2', TABLA, 0, 'a %s lap sha256-ja (%s) nem a mért (%s)' % (lap, sha[:12], (tsha or '-')[:12]))
            if hianyok:
                continue
            szamok = {}
            try:
                talalt = lapot_mer(modulok, lap, lap_szoveg(p))
            except ValueError as e:
                b('F2', MERO_MAPPA, 0, str(e))
                continue
            for o, _s, _i in talalt:
                szamok[o] = szamok.get(o, 0) + 1
            for o in OKOK:
                if (o, lap) in sorok and sorok[(o, lap)][1]['szam'].isdigit() \
                        and int(sorok[(o, lap)][1]['szam']) != szamok.get(o, 0):
                    b('F2', TABLA, sorok[(o, lap)][0], 'a (%s, %s) a lapon újraszámolva %d, a táblában %s'
                      % (o, lap, szamok.get(o, 0), sorok[(o, lap)][1]['szam']))

    # KI18: sha-egyezés a mért lapokkal
    if egyezes:
        for lap in mertek:
            p = lap_ut(egyezes, lap)
            tsha = next((d['lap_sha256'] for (o, l), (_, d) in sorok.items() if l == lap), None)
            if p is None:
                b('EGYEZES', TABLA, 0, 'a %s lap nincs meg a KI18-mappában (%s)' % (lap, egyezes))
            elif sha256_fajl(p) != tsha:
                b('EGYEZES', TABLA, 0, 'a %s KI18-lap sha256-ja (%s) eltér a mérttől (%s): megállás'
                  % (lap, sha256_fajl(p)[:12], (tsha or '-')[:12]))
    return buk, allapot


# ----------------------------------------------------------------------------- a mérés írása
def meres(root, gyoker, fej='HEAD', mero_konyvtar=None, ts=None):
    """Minden generálható lap mérése és a három fájl írása (tábla, találatlista, kimaradt-lista). Visszaad: (tábla út,
    lista út); ValueError hiba esetén (nem ír)."""
    fej_hash = rev(root, fej)
    if fej_hash is None:
        raise ValueError('a fej (%s) nem oldható fel' % fej)
    modulok, hianyok = mero_betolt(mero_konyvtar)
    if hianyok:
        raise ValueError('a mérő nem teljes: ' + '; '.join('%s: %s' % h for h in hianyok))
    hiba = lap_fej_hibaja(gyoker, fej_hash, root, adat_lapbemenet(root))
    if hiba:
        raise ValueError(hiba)
    osszes = lapok(root, fej_hash)
    for l in LAPOK_KIADANDO:
        if l not in osszes:
            raise ValueError('a kiadandó %s lap nincs a motívumok közt' % l)
    kimaradt = {}
    np = os.path.join(gyoker, NEM_GENERALHATO)
    if os.path.isfile(np):
        with open(np, encoding='utf-8-sig') as f:
            kimaradt, khib = kimaradt_ertelmez(f.read(), NEM_GENERALHATO, set(osszes))
        if khib:
            raise ValueError('; '.join(u for _n, u in khib))
    mertek = [l for l in osszes if l not in kimaradt]
    talalat, shak = [], {}
    for lap in osszes:
        p = lap_ut(gyoker, lap)
        if lap in kimaradt:
            if p is not None:
                raise ValueError('a %s lap megvan a mappában, és nem generálhatónak is fel van sorolva (%s)' % (lap, NEM_GENERALHATO))
            continue
        if p is None:
            raise ValueError('a %s lap nincs meg a mappában (%s), és nincs felsorolva okkal (%s)' % (lap, gyoker, NEM_GENERALHATO))
        shak[lap] = sha256_fajl(p)
        for o, s, i in lapot_mer(modulok, lap, lap_szoveg(p)):
            talalat.append((lap, s, o, re.sub(r'[\t\r\n]+', ' ', i)))
    szamok = {}
    for lap, _s, o, _i in talalat:
        szamok[(o, lap)] = szamok.get((o, lap), 0) + 1
    ts = ts or datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    prov = 'scope=%s | forras=python eszkozok/lap_hibaszam.py --meres (eszkozok/ki16_szamlalo/{%s}.py) | ts=%s' % (
        ', '.join(mertek), ','.join(MERO_MODULOK), ts)
    regi = olvas(root, TABLA)
    megj = [s for s in (regi or '').replace('\r\n', '\n').split('\n') if s.startswith('#')]
    sorok = ['\t'.join(TABLA_OSZLOPOK)]
    for o in OKOK:
        for lap in mertek:
            sorok.append('\t'.join((o, lap, str(szamok.get((o, lap), 0)), fej_hash, shak[lap], prov)))
    uj = '\n'.join(megj + sorok) + '\n'
    # írás előtti összevetés (CLAUDE.md „TSV-olvasás”): a régi kulcsok okai ismertek, az új szöveg visszaolvasva ugyanaz
    regi_sorok, _ = tabla_ertelmez(regi) if regi is not None else ({}, [])
    if {o for o, _l in regi_sorok} - set(OKOK):
        raise ValueError('a régi táblában a 14 okon kívüli pár áll; megállás')
    vissza, vhibak = tabla_ertelmez(uj, ismert=set(mertek))
    if vhibak or {k: int(d['szam']) for k, (_, d) in vissza.items()} != {(o, l): szamok.get((o, l), 0) for o in OKOK for l in mertek}:
        raise ValueError('az írandó tábla visszaolvasva eltér a mérttől; megállás')
    lut = lista_ut(fej_hash)
    lista = ['# fej=%s | %s' % (fej_hash, prov), '\t'.join(LISTA_OSZLOPOK)]
    lista += ['\t'.join((lap, str(s), o, i)) for lap, s, o, i in sorted(talalat, key=lambda r: (mertek.index(r[0]), r[1], r[2]))]
    kim = ['# fej=%s | %s' % (fej_hash, prov), '\t'.join(KIMARADT_OSZLOPOK)]
    kim += ['\t'.join((l, kimaradt[l])) for l in osszes if l in kimaradt]
    os.makedirs(os.path.join(root, *LISTA_MAPPA.split('/')), exist_ok=True)
    for ut, szoveg in ((lut, '\n'.join(lista) + '\n'), (kimaradt_ut(fej_hash), '\n'.join(kim) + '\n'), (TABLA, uj)):
        with open(os.path.join(root, *ut.split('/')), 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)
    return TABLA, lut


def alap_ujramer(root, gyoker, alap='origin/main', fej='HEAD', mero_konyvtar=None):
    """Az alap lapjainak újramérése a fej mérőjével (F3, ha a mérő az alap óta változott). Az alap lapjai a `gyoker` mappában
    állnak, és sha256-juk egyezik az alap táblájának mért lapjaival (különben megáll). Írja: `alap_ujra_ut(…)`. Visszaad: az út."""
    fej_hash, alap_hash = rev(root, fej), rev(root, alap)
    if fej_hash is None or alap_hash is None:
        raise ValueError('az alap (%s) vagy a fej (%s) nem oldható fel' % (alap, fej))
    if fej_hash != rev(root, 'HEAD'):
        raise ValueError('a fej (%s) nem a HEAD: a számot a munkafa mérője adja, a hash a fej commitjáé; csak --fej HEAD' % fej)
    ah, fh = mero_hash(root, alap_hash), mero_hash(root, fej_hash)
    if ah is None or fh is None:
        raise ValueError('a mérő hash-e nem számolható')
    if ah == fh:
        raise ValueError('a mérő az alap és a fej közt azonos: nincs mit újramérni')
    _st = git(root, 'status', '--porcelain', '--', MERO_MAPPA, MERO_ADAT_MAPPA, *MERO_BEMENETEK, ':!' + LISTA_MAPPA, ':!' + VIZSGALISTA)
    if _st is None or _st.strip():
        raise ValueError('a mérő fájljai nincsenek commitolva: a hash a fej commitjára szól; előbb commitolj')
    asz = git(root, 'show', '%s:%s' % (alap_hash, TABLA))
    if asz is None:
        raise ValueError('az alap táblája nem olvasható')
    asorok, ahibak = tabla_ertelmez(asz)
    if ahibak or not asorok or tabla_teljesseg(asorok):
        raise ValueError('az alap táblája hibás vagy nem teljes')
    alaplapok = sajat_lapok(asorok)
    fejek = {d['fej'] for (_, d) in asorok.values()}
    if len(fejek) != 1:
        raise ValueError('az alap táblája nem egyetlen mért fejre szól')
    afej = next(iter(fejek))
    modulok, hianyok = mero_betolt(mero_konyvtar)
    if hianyok:
        raise ValueError('a mérő nem teljes: ' + '; '.join('%s: %s' % h for h in hianyok))
    szamok, shak, talalat = {}, {}, []
    for lap in alaplapok:
        p = lap_ut(gyoker, lap)
        if p is None:
            raise ValueError('a %s lap nincs meg a mappában (%s)' % (lap, gyoker))
        shak[lap] = sha256_fajl(p)
        tsha = next(d['lap_sha256'] for (o, l), (_, d) in asorok.items() if l == lap)
        if shak[lap] != tsha:
            raise ValueError('a %s lap sha256-ja (%s) nem az alap mért lapja (%s): nem az alap lapjait kaptam'
                             % (lap, shak[lap][:12], tsha[:12]))
        for o, _s, _i in lapot_mer(modulok, lap, lap_szoveg(p)):
            szamok[(o, lap)] = szamok.get((o, lap), 0) + 1
            talalat.append((lap, _s, o, re.sub(r'[\t\r\n]+', ' ', _i)))
    ts = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    sorok = ['# alap_fej=%s | mero=%s | lap_sha256=%s | forras=python eszkozok/lap_hibaszam.py --alap-ujramer (az alap lapjai, a fej mérője) | ts=%s'
             % (afej, fh, ','.join('%s:%s' % (l, shak[l]) for l in alaplapok), ts), '\t'.join(ALAP_UJRA_OSZLOPOK)]
    for o in OKOK:
        for lap in alaplapok:
            sorok.append('\t'.join((o, lap, asorok[(o, lap)][1]['szam'], str(szamok.get((o, lap), 0)))))
    ut = alap_ujra_ut(afej, fh)
    os.makedirs(os.path.join(root, *LISTA_MAPPA.split('/')), exist_ok=True)
    with open(os.path.join(root, *ut.split('/')), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(sorok) + '\n')
    lista = ['# fej=%s | mero=%s | forras=python eszkozok/lap_hibaszam.py --alap-ujramer (az alap lapjai, a fej mérője) | ts=%s' % (afej, fh, ts),
             '\t'.join(LISTA_OSZLOPOK)]
    lista += ['\t'.join((lap, str(sn), o, i)) for lap, sn, o, i in sorted(talalat, key=lambda r: (alaplapok.index(r[0]), r[1], r[2]))]
    with open(os.path.join(root, *alap_ujra_lista_ut(afej, fh).split('/')), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lista) + '\n')
    return ut


# ----------------------------------------------------------------------------- a lapok generálása
def _kimaradas_oka(lap, kimenet, kod, van_lap):
    """A kimaradás oka, ha a generátor kimenete igazolja (`eszkozok/lapgen/fo.py`): 1-es kilépés `BUKÁS (<ID>)` sorral, vagy
    0-s kilépés lapfájl nélkül, `nincs kész szakasz` sorral. Különben None: nem tudjuk, miért nincs lap."""
    sorok = [s.strip() for s in kimenet.split('\n')]
    if kod == 1:
        jel = [s for s in sorok if s.startswith('BUKÁS (%s)' % lap)]
    elif kod == 0 and not van_lap:
        jel = [s for s in sorok if s.startswith('%s: nincs kész szakasz' % lap)]
    else:
        jel = []
    if not jel:
        return None
    szoveg = re.sub(r'\s+', ' ', jel[0])
    return szoveg if len(szoveg) <= OK_SZOVEG_MAX else szoveg[:OK_SZOVEG_MAX - 1] + '…'


def generalj(root, gyoker, ki=None):
    """A HEAD minden motívumának lapja a repón kívüli `gyoker` mappába (`lexikon/`), a `NEM_GENERALHATO.tsv` és a `FEJ`
    fájl. A lapgent alfolyamatként hívja (nem importálja). Visszaad: {lap: ok} a kimaradtakra; ValueError, ha nem futhat."""
    ki = ki or sys.stdout
    gy, k = os.path.realpath(root), os.path.realpath(gyoker)
    if k == gy or k.startswith(gy.rstrip(os.sep) + os.sep):
        raise ValueError('a mappa nem lehet a repón belül: %s' % gyoker)
    fej_hash = rev(root, 'HEAD')
    if fej_hash is None:
        raise ValueError('a HEAD nem oldható fel')
    for al in (('lexikon',), ('lap', 'lexikon')):
        d = os.path.join(gyoker, *al)
        if os.path.isdir(d) and os.listdir(d):
            raise ValueError('a mappa nem üres (%s): a korábbi lapok nem keveredhetnek be; adj új mappát' % d)
    st = git(root, 'status', '--porcelain', '--untracked-files=all', '--no-renames')
    if st is None:
        raise ValueError('a munkafa állapota nem olvasható')
    lb = adat_lapbemenet(root)
    piszkos = [u for u in (utvonal(s[3:]) for s in st.split('\n') if s.strip()) if lapbemenet_e(u, lb)]
    if piszkos:
        raise ValueError('commitolatlan lapbemenet (%s): a `FEJ` a HEAD-et nevezné meg, a lap a munkafából készülne'
                         % ', '.join(piszkos[:3]))
    osszes = lapok(root, 'HEAD')
    os.makedirs(os.path.join(gyoker, 'lexikon'), exist_ok=True)
    for regi in ('FEJ', NEM_GENERALHATO):
        if os.path.exists(os.path.join(gyoker, regi)):
            os.remove(os.path.join(gyoker, regi))
    kimaradt = {}
    env = dict(os.environ, PYTHONIOENCODING='utf-8')
    for lap in osszes:
        p = subprocess.run([sys.executable, os.path.join(root, 'eszkozok', 'general.py'), '--cel', 'lexikon2', '--id', lap,
                            '--kimenet', os.path.abspath(gyoker)], cwd=root, env=env,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        kimenet = p.stdout.decode('utf-8', errors='replace')
        lapfajl = os.path.join(gyoker, 'lexikon', '%s_TUDOMANYOS.md' % lap)
        if p.returncode == 0 and os.path.isfile(lapfajl):
            print('%s: elkészült' % lap, file=ki, flush=True)
            continue
        ok = _kimaradas_oka(lap, kimenet, p.returncode, os.path.isfile(lapfajl))
        if ok is None:     # memóriahiány, traceback, jel, hívási hiba: nem a lap tulajdonsága
            raise ValueError('a %s lap generálása váratlanul állt meg (kilépési kód %d): %s'
                             % (lap, p.returncode, ' / '.join(kimenet.strip().split('\n')[-3:])[-OK_SZOVEG_MAX:]))
        kimaradt[lap] = ok
        for f in os.listdir(os.path.join(gyoker, 'lexikon')):
            if f.startswith(lap + '_'):
                os.remove(os.path.join(gyoker, 'lexikon', f))
        print('%s: NEM GENERÁLHATÓ: %s' % (lap, kimaradt[lap]), file=ki, flush=True)
    if rev(root, 'HEAD') != fej_hash:
        raise ValueError('a HEAD a generálás közben megváltozott: a lapok származása nem egyértelmű')
    with open(os.path.join(gyoker, NEM_GENERALHATO), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(['\t'.join(KIMARADT_OSZLOPOK)] + ['\t'.join(x) for x in kimaradt.items()]) + '\n')
    with open(os.path.join(gyoker, 'FEJ'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(fej_hash + '\n')
    return kimaradt


# ----------------------------------------------------------------------------- CLI
def kiir(buk, allapot, szamok=None):
    for felt, fajl, sor, u in buk:
        print('BUKÁS [%s %s] %s%s: %s' % (felt, FELTETELEK.get(felt, ''), fajl, ':%d' % sor if sor else '', u))
    mertek = []
    for _o, l in list(allapot or {}) + list(szamok or {}):
        if l not in mertek:
            mertek.append(l)
    mertek.sort(key=lambda l: (l not in LAPOK_KIADANDO, l))
    if allapot:
        print('lap\t' + '\t'.join(mertek))
        for o in OKOK:
            print(o + '\t' + '\t'.join(allapot.get((o, l), '-') for l in mertek))
    if szamok:
        for l in mertek:
            kivett = sum(n for (o, l2), n in szamok.items() if l2 == l and allapot.get((o, l)) == 'KIVÉTEL')
            ossz = sum(n for (o, l2), n in szamok.items() if l2 == l)
            print('%s: hibaszám %d (ebből javítatlan %d, igazolt kivétel %d)' % (l, ossz, ossz - kivett, kivett))
    print('E56: %s' % ('BUKÁS (%d)' % len(buk) if buk else 'ZÖLD'))


def main(argv=None):
    ap = argparse.ArgumentParser(description='F241-KI16.4: a lapszintű hibaszám kapuja (E56).')
    mod = ap.add_mutually_exclusive_group(required=True)
    mod.add_argument('--kapu', action='store_true', help='a hét bukási feltétel (terv 5. pont)')
    mod.add_argument('--ki18-kapu', action='store_true', help='a KI18 előfeltétele: a nulla-mérce két lapján mind a 14 ok 0 vagy igazolt, jelölt kivétel, teljes hatókörű méréssel')
    mod.add_argument('--meres', action='store_true', help='minden generálható lap mérése; írja a táblát, a találatlistát és a kimaradt-listát')
    mod.add_argument('--generalj', action='store_true', help='a HEAD minden motívumának lapja az --elonezet-gyoker mappába (lapgen, 3–4 GB)')
    mod.add_argument('--alap-ujramer', action='store_true', help='F3 mérőváltozásnál: az alap lapjainak újramérése a fej mérőjével')
    ap.add_argument('--alap', default='origin/main')
    ap.add_argument('--fej', default='HEAD')
    ap.add_argument('--elonezet-gyoker', help='a mért lapok mappája (lexikon/<ID>_TUDOMANYOS.md)')
    ap.add_argument('--alap-elonezet-gyoker', help='(--alap-ujramer) az alap mért lapjainak mappája')
    ap.add_argument('--zart', default='', help='vesszős ok-lista: ezekre kötelező a 0 vagy a kivétel')
    ap.add_argument('--egyezes', help='(--ki18-kapu) a KI18-lapok mappája: sha256-egyezés a mérttel')
    ap.add_argument('--mero-konyvtar', help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    zart = [z.strip() for z in a.zart.split(',') if z.strip()]
    idegen = [z for z in zart if z not in OKOK]
    if idegen:
        ap.error('ismeretlen ok a --zart-ban: %s' % ', '.join(idegen))
    if a.egyezes and not a.ki18_kapu:
        ap.error('az --egyezes csak a --ki18-kapu mellett áll')
    if a.generalj:
        if not a.elonezet_gyoker:
            ap.error('a --generalj mellé --elonezet-gyoker kell')
        try:
            kimaradt = generalj(ROOT, a.elonezet_gyoker)
        except ValueError as e:
            print('HIBA: %s' % e, file=sys.stderr)
            return 1
        return 1 if set(kimaradt) & set(LAPOK_KIADANDO) else 0
    if a.meres:
        if not a.elonezet_gyoker:
            ap.error('a --meres mellé --elonezet-gyoker kell')
        try:
            t, l = meres(ROOT, a.elonezet_gyoker, a.fej, a.mero_konyvtar)
        except ValueError as e:
            print('HIBA: %s' % e, file=sys.stderr)
            return 1
        print('írva: %s, %s' % (t, l))
        return 0
    if a.alap_ujramer:
        if not a.alap_elonezet_gyoker:
            ap.error('az --alap-ujramer mellé --alap-elonezet-gyoker kell')
        try:
            u = alap_ujramer(ROOT, a.alap_elonezet_gyoker, a.alap, a.fej, a.mero_konyvtar)
        except ValueError as e:
            print('HIBA: %s' % e, file=sys.stderr)
            return 1
        print('írva: %s' % u)
        return 0
    if rev(ROOT, a.alap) is None:
        print('HIBA: az alap (%s) nem oldható fel' % a.alap, file=sys.stderr)
        return 2
    buk, allapot = ellenoriz(ROOT, alap=a.alap, fej=a.fej, zart=zart, ki18=a.ki18_kapu,
                             elonezet=a.elonezet_gyoker, egyezes=a.egyezes, kotelezo=True,
                             mero_konyvtar=a.mero_konyvtar)
    sorok, _h = tabla_ertelmez(olvas(ROOT, TABLA, rev(ROOT, a.fej)))
    kiir(buk, allapot, {k: int(d['szam']) for k, (_n, d) in sorok.items() if d['szam'].isdigit()})
    return 1 if buk else 0


if __name__ == '__main__':
    sys.exit(main())
