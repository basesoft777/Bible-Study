#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
folt_kapu.py -- F294 (FELADATOK #294): a folt-kapu (E49). Javítósor csak okhoz kötve, számlálóval igazolva.

A szabály (egy hely: `CSAPDAK.md` „Az ok javul, nem a lap”): generált vagy adathibát az okán javítunk (generátor,
tábla); javítósor csak okhoz kötve, számlálóval igazolva; laponkénti folt nincs.

Mit néz a kapu (base..head, a változott állapotra):
  1. a leltározott javítótáblákban (`LELTAR_TABLAK`) és kódbeli javítószótárakban (`kod_szotarak`) a base-hez képest
     ÚJ kulcsot (új sort, ill. új szótárkulcsot);
  2. minden új kulcsnak sora kell az `adat/javitosor_ok.tsv`-ben (`tabla`, `kulcs`, `ok_id`);
  3. az ok az `adat/hibaokok.tsv`-ben áll, kitöltött számlálóval (`szamlalo`), `utana` értékkel és provenienciával;
  4. `egyedi` állapotú oknál a számláló `elotte` értéke legfeljebb az okhoz kötött javítósorok száma (a hiba máshol
     nem fordul elő: ez a feltétele annak, hogy egy-egy sor elég legyen);
  5. a két tábla sémája (SEMA 2.88, 2.89) a fej-állapotban mindig;
KI16-K (a szerkesztő, 2026-12-22: „Védjük ki!”; „Igen, mehet” az egyrétegű forrásra; `adat/SEMA.md` 2.88, 2.89, 2.93, 2.106):
  6. a `kesz` és az `egyedi` ok számlálója `teljes` hatókörű (`szamlalo_hatokor`); a `kesz` ok maradéka (`utana`) 0, és minden
     kivételsora igazolt `forras-egyedi` (a fej-állapotban mindig);
  7. a meglévő sor módosítása (a javítást hordozó mezőkben; a kísérő mezők nélkül: `KISERO_OSZLOPOK`) is kötésköteles;
  8. a javítóréteg leltára befagyasztva (`fagyasztas_vizsgalat`): új `*_javitas*` / `*_kezi*` tábla, új kódbeli
     javítószótár, a `forras_javit.py` KEZI-listáinak új vagy módosult sora HIBA (a javítás a forrásadatban áll); tábla
     csak akkor kerülhet le a leltárról, ha a fájlja is megszűnt (beolvadt a forrásadatba);
  9. a két kivételtábla (`KIVETEL_TABLAK`) új, módosult vagy átsorolt sora csak `forras-egyedi`, kitöltött `besorolta`-val,
     `teljes` hatókörű okhoz, amelynek `elotte` értéke legfeljebb a hozzá kötött sorok száma; a régi, besorolatlan sor JELZÉS;
 10. a hibajavító diffben (új vagy módosult kulcs, új kivétel) a változott `naplok/F*_jelentes.md` fájl- vagy szakasz-első
     sora „Hibajavítás (ok): N; folt (kézi sor/kivétel): M”, M legalább az új vagy módosult kézi sorok és kivételsorok száma; a hozzáadott sorban a
     „0 találat” nem állhat nem `teljes` hatókörű ok azonosítójával.
Hatály: a kapu merge-e utáni új sorok. A régi sorokat nem kell visszamenőleg bekötni (a base-ben már álló kulcs nem új).
Javítóréteg-kapu (F241-KI26.1, `--javitoreteg`, a munkakönyvtáron; `adat/SEMA.md` 2.78, `kapu_modok.tsv` `javitoreteg`):
betöltés és megjelenítés között nem fut adatjavítás, a lapgenben és az olvasóban nincs cikkazonosítós feltétel.
  T a javítótábla (`adat/`, `konkordancia/` `*_javitas*` / `*_kezi*` .tsv; a prózanapló nélkül) nem üres: sorszám és olvasók;
  O a megjelenítési út javítótáblát említ (név, azonosító, import, szöveg-literál; a megjegyzés és a docstring nem). A
    megjelenítési út: a lapkód, az olvasó-szerver, az általuk importált vagy fájlútról betöltött `eszkozok/` modulok (a
    `*_kapu.py` is), és a nem Python megjelenítési fájlok (sablon, .js, .css, konfiguráció);
  C ugyanott cikkazonosító vagy annak nagybetűs töve bármely szövegállandóban, az írásmódtól függetlenül;
  J javító nevű függvény hívása, importja (álnéven is), továbbadása vagy `javit…=` argumentum: adatjavításnak számít, ha a neve nincs a zárt listán.
    Adatjavítás az, ami betöltés és megjelenítés között szótári szöveget, igehelyet vagy Strong-számot cserél; a névelő-,
    írásjel- és kiejtés-formázó nem az;
  E (csak `--javitoreteg` a parancssorból) elszámolatlan mérés: az `eszkozok/elszamolas/` jegyzék-ellenőrzése
    (`jegyzek_hibak`): ítéletet hordozó fájl besorolás nélkül.
Kivétel csak a `JAVITORETEG_KIVETEL` zárt listán, fajtánként (modul, tábla, feltétel, hívás), indokkal és a tartalom
ujjlenyomatával: új név vagy megváltozott tartalom (új cikk, új adatjavítás ugyanazon név alatt) lelet.
T, O, C, J, E módja a kapcsolótáblából: `figyelmeztet` = FIGYELMEZTETÉS, kilépési kód 0; `bukik` vagy hiányzó sor = HIBA.

A számlálót a kapu nem futtatja (lassú lehet); a `--futtat` kapcsoló lefuttatja, és az utolsó kiírt egész számot az
`utana` értékkel veti össze.

Használat:
    python eszkozok/folt_kapu.py                       # origin/main..HEAD
    python eszkozok/folt_kapu.py --alap <ref> [--fej <ref>]
    python eszkozok/folt_kapu.py --futtat [--minden]   # a számlálók futtatása (az új sorok okai, ill. minden ok)
    python eszkozok/folt_kapu.py --leltar              # a leltár kiírása
    python eszkozok/folt_kapu.py --javitoreteg         # a javítóréteg-kapu (F241-KI26.1)
Kilépési kód: 0 rendben, 1 hiba, 2 használati vagy git-hiba.
"""
import argparse
import ast
import hashlib
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HIBAOKOK = 'adat/hibaokok.tsv'
JAVITOSOR_OK = 'adat/javitosor_ok.tsv'
HIBAOK_OSZLOPOK = ('ok_id', 'leiras', 'lanc_pont', 'szamlalo', 'szamlalo_hatokor', 'elotte', 'utana', 'allapot', 'proveniencia')
JAVITOSOR_OSZLOPOK = ('tabla', 'kulcs', 'ok_id')
LANC_PONTOK = ('nyers', 'konverzio', 'tabla', 'generator')
ALLAPOTOK = ('nyitott', 'kesz', 'egyedi')
# KI16-K (a szerkesztő, 2026-12-22: „Védjük ki!”): a számláló hatóköre. `teljes`: általános szabály a teljes forráson/adaton
# (minden sor, ill. minden motívum minden lapja); `lap`: általános szabály, de csak kijelölt lapokon; `lista`: az ismert hibás
# alakok/helyek rögzített listája. A `kesz` és az `egyedi` állapot csak `teljes` hatókörrel állhat: a listás vagy lapra
# szűkített számláló a javítás után körben forgó 0-t mér (CSAPDAK „Az ok javul, nem a lap”).
HATOKOROK = ('teljes', 'lap', 'lista')
TELJES_HATOKORU_ALLAPOTOK = ('kesz', 'egyedi')
KULCS_ELVALASZTO = '|'

# KI16-K: a kivételsor osztálya. `forras-egyedi`: a nyers forrás egyedi digitalizálási hibája, független tanúval, és a teljes
# forrásra futó számláló szerint máshol nincs ilyen; az osztályt a független ellenőr adja (`besorolta`), nem a javító.
# `rendszer`: feldolgozói vagy többhelyes hiba (a feldolgozó javul, nem kivétel). `-`: a KI16-K előtti, besorolatlan sor.
OSZTALYOK = ('forras-egyedi', 'rendszer')
BESOROLATLAN = '-'
# A `forras_javit.py` kódba írt kézi listái (befagyasztva): új vagy módosult soruk HIBA, a javítás a forrásadatban áll.
KEZI_FORRAS_KOD = 'eszkozok/bdb_jelolt/forras_javit.py'
FAGYASZTOTT_LISTAK = ('KEZI', 'KEZI_HIVATKOZAS', 'KEZI_SZOVEG', 'KEZI_HEBER_SORREND')
# A befagyasztott leltár (KI16-K): a javítótábla és a kódbeli javítószótár névmintája.
FAGYASZTOTT_KONYVTARAK = ('adat/', 'konkordancia/', 'eszkozok/', 'f22/')
FAGYASZTOTT_TABLA_RX = re.compile(r'(?:^|_)(?:javitas(?:ok)?|kezi)(?:[_.]|$)[^/]*$', re.IGNORECASE)
FAGYASZTOTT_KIT = ('.tsv', '.csv', '.json', '.jsonl', '.txt')
# Név szerint engedett tábla a befagyasztott leltárban: út -> (indok, az adatsorok ujjlenyomata a fejléccel, `#` sorok nélkül).
# A tartalma csak a rögzített lehet: minden eltérés HIBA.
NEVESITETT_ENGEDELY = {
    'adat/bdb_jp_kezi.tsv': ('a DT749 kézzel igazolt jelentéspontja, BDB-idézettel (a kapitány döntése, 2026-12-28)', '706077c107ae'),
}
FAGYASZTOTT_KOD_RX = re.compile(r'^_?(?:[A-Z0-9_]*_)?(?:JAVITAS(?:OK)?|KEZI)(?:_[A-Z0-9_]*)?$')
FAGYASZTOTT_KOD_KIHAGY_RX = re.compile(r'_(?:OSZLOPOK|FEJLEC|FEJ|MEZOK|RX|UT|TIPUS|TIPUSOK|ALLAPOT|ALLAPOTOK|CIMKE|MAPPAK)$')   # séma- és útállandó, nem javítás
# A „meglévő sor módosítása” (KI16-K 3.) a javítást hordozó mezőkre számít; a kísérő mezők (indok, proveniencia, dátum,
# hivatkozás, osztály) változása nem új javítás (az `osztaly` átsorolását a kézi tábla szabálya külön méri).
KISERO_OSZLOPOK = frozenset(('indok', 'indoklas', 'megjegyzes', 'proveniencia', 'datum', 'tetel', 'dontes_ref', 'forras',
                             'tanu', 'modul_hash', 'osztaly'))
# A kivétel is folt (KI16-K): külön szám, nem nulla. A két kivételtábla és kulcsa. A
# `bemenet_teljesseg_kivetelek.tsv` kapu-kivétel (DT1222), nem hibajavítás: nem tartozik ide.
KIVETEL_TABLA = 'adat/hibaok_kivetel.tsv'
KIVETEL_KULCS = ('ok_id', 'kulcs')
LAP_KIVETEL_TABLA = 'adat/lap_hibaszam_kivetelek.tsv'
KIVETEL_TABLAK = {KIVETEL_TABLA: KIVETEL_KULCS, LAP_KIVETEL_TABLA: ('ok_id', 'lap')}
# KI16-K 4. (szabályhely: `BRIEF_SABLON.md` „Jelentés”): a hibajavító diff jelentésének (a diffben változott
# `naplok/F*_jelentes.md`) első sora, a fájl vagy egy szakasz első tartalmi sora.
JELENTES_GLOB_RX = re.compile(r'^naplok/F[^/]*_jelentes\.md$')
JELENTES_SOR_RX = re.compile(r'^\*{0,2}Hibajavítás \(ok\):\*{0,2} *(\d+); *folt \(kézi sor/kivétel\): *(\d+)\b')
NULLA_TALALAT_RX = re.compile(r'(?<![\d.,])0 találat')

# A leltár (F294 1.): adattábla -> a sort azonosító kulcsoszlopok (a mai adaton egyediek, 2026-12-10 mérve).
# A prózajavítás (`adat/lap_javitasok.tsv`, /lap-javit) nem tartozik ide; a `Karoli_KH_javitott.tsv` generált nézet,
# a `jegyzet_leltar_kivetelek.tsv` folyamat-kivétel (jegyzetfájl), nem adat- vagy generált hiba javítása.
LELTAR_TABLAK = {
    'adat/szotar_hu_javitas.tsv': ('szotar', 'strong', 'kulcs', 'hibas_alak'),            # B78
    'adat/thayer_forras_javitas.tsv': ('strong', 'sorszam', 'tsv_poz'),
    'adat/bdb_forras_javitas.tsv': ('strong', 'sorszam', 'bdb_id', 'szo_sorszam', 'elofordulas', 'forras_alak'),
    'adat/bdb_igehely_javitas.tsv': ('strong', 'forras_hivatkozas'),
    'adat/lsj_forras_javitas.tsv': ('strong', 'tipus', 'perseus_kulcs'),
    'adat/lxx_strong_javitas.tsv': ('alak_norm', 'hibas_strong'),
    'adat/kiejtes_kivetelek.tsv': ('nyelv', 'alak'),
    'adat/kiejtes_heber_kivetelek.tsv': ('strong',),
    'konkordancia/Karoli_versmegfeleltetes_javitas.tsv': ('igehely_karoli', 'igehely_kjv'),
    'adat/sece_homonim_alsor.tsv': ('gorog_strong', 'heber_strong'),  # B81
    'adat/sece_javitas.tsv': ('strong', 'forras_alak'),  # B82 (a szotari.py `_SECE_JAVITAS` szótárából, F241-D20)
}
# Ismert, név szerint megadott megszűnés: a leltározott tábla, amelynek fájlja hiányozhat, mert a tartalma beolvadt a
# forrásadatba (tábla -> az utódok útvonalai; mindegyiknek állnia kell, adatsorral, különben
# HIBA: `hianyzo_utodok`). A fájl ilyenkor az `archivum/` alá kerülhet; más helyre átnevezve továbbra is HIBA. Amíg a fájl
# megvan, a tábla ugyanúgy kötésköteles, mint a többi; minden más leltározott tábla hiánya HIBA.
MEGSZUNT_TABLAK = {
    'adat/bdb_forras_javitas.tsv': ('adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv'),     # F241 KI23.9
}
ARCHIVUM = 'archivum/'
# Kódbeli javítószótárak: az `eszkozok/lapgen/` (a tesztek nélkül) modulszintű `*_JAVITAS*` / `*_KIVETEL*` nevű dict-,
# set- vagy frozenset-literálja; a tábla neve a javitosor_ok-ban `<fájl>:<név>`.
KOD_KONYVTAR = 'eszkozok/lapgen/'
KOD_NEV_RX = re.compile(r'^_?[A-Z0-9_]*(?:JAVITAS|KIVETEL)[A-Z0-9_]*$')
# Hívással épített kivételszótár: (fájl, szótárnév) -> a feltöltő függvény neve; a kulcsok a hívás 2. és további
# szöveg-argumentumai (`_k(tő, *alakok)`): a `karoli_szotari_alak` kivételei.
KOD_HIVASOS = {('eszkozok/szoto/hibrid.py', 'KIVETEL'): '_k'}
# A mintára illeszkedő, de nem adat- vagy generált hibát javító szótárak, indokkal.
KOD_KIZART = {
    ('eszkozok/lapgen/regresszio.py', 'HASH_OR_KIVETEL'): 'a hash-őr kivétel-listája (kapu-kivétel), nem hibajavítás',
}


# ----------------------------------------------------------------------------- git
def git(root, *args):
    try:
        return subprocess.check_output(['git'] + list(args), cwd=root, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return None


_OLVASOTT = {}     # {(gyökér, teljes commit-hash, út): szöveg vagy None}


class GitHiba(RuntimeError):
    """A git-lekérés nem futott le: a kapu nem ítélhet zöldet."""


def git_kell(root, *args):
    """A git kimenete; hibánál GitHiba (a néma üres eredmény zöldnek látszana)."""
    ki = git(root, *args)
    if ki is None:
        raise GitHiba('a git-lekérés nem futott le: git %s' % ' '.join(args))
    return ki


def fajl_refnel(root, ref, ut):
    """A fájl szövege a ref-nél (None, ha ott nincs ilyen fájl; git-hibánál GitHiba); ref=None: a munkakönyvtár."""
    if ref is None:
        p = os.path.join(root, *ut.split('/'))
        if not os.path.exists(p):
            return None
        with open(p, encoding='utf-8') as f:
            return f.read()
    if (root, ref, ut) in _OLVASOTT:
        return _OLVASOTT[(root, ref, ut)]
    szoveg = git(root, 'show', '%s:%s' % (ref, ut))
    if szoveg is None and git_kell(root, 'ls-tree', '--name-only', ref, '--', ut).strip():
        raise GitHiba('a fájl nem olvasható: %s:%s' % (ref, ut))
    if re.fullmatch(r'[0-9a-f]{40}', ref):      # csak a teljes hash tartalma változatlan; az ág és a HEAD elmozdulhat
        _OLVASOTT[(root, ref, ut)] = szoveg
    return szoveg


def fajlok_refnel(root, ref, konyvtar):
    if ref is None:
        ki = []
        alap = os.path.join(root, *konyvtar.rstrip('/').split('/'))
        for d, _al, fs in os.walk(alap):
            for f in fs:
                ki.append(os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/'))
        return sorted(ki)
    return sorted(x for x in git_kell(root, 'ls-tree', '-r', '--name-only', ref, '--', konyvtar).splitlines() if x)


# ----------------------------------------------------------------------------- TSV (split, nem csv)
def tsv_sorok(szoveg):
    """(fejléc, [(sorszám 1-alapú, mezők)]) a `#`-sorok és üres sorok nélkül."""
    fej, ki = None, []
    for n, sor in enumerate((szoveg or '').split('\n'), 1):
        sor = sor.rstrip('\r')
        if not sor.strip() or sor.startswith('#'):
            continue
        if fej is None:
            fej = sor.split('\t')
            continue
        ki.append((n, sor.split('\t')))
    return fej or [], ki


def tabla_tartalma(szoveg, oszlopok):
    """{kulcs: (első sorszám, tartalom)}; a tartalom a nem kísérő oszlopok (név, érték) párjai (KI16-K 3.: a meglévő sor
    módosítása). Hiányzó kulcsoszlopnál ValueError."""
    fej, sorok = tsv_sorok(szoveg)
    if not fej:
        return {}
    hiany = [o for o in oszlopok if o not in fej]
    if hiany:
        raise ValueError('hiányzó kulcsoszlop: %s' % ', '.join(hiany))
    ix = [fej.index(o) for o in oszlopok]
    tart_ix = [(i, o) for i, o in enumerate(fej) if o not in KISERO_OSZLOPOK]
    ki = {}
    for n, r in sorok:
        k = KULCS_ELVALASZTO.join(r[i].strip() if i < len(r) else '' for i in ix)
        if k not in ki:
            ki[k] = (n, tuple((o, r[i].strip() if i < len(r) else '') for i, o in tart_ix))
    return ki


def tabla_kulcsai(szoveg, oszlopok):
    """{kulcs: első sorszám}; hiányzó kulcsoszlopnál ValueError."""
    return dict((k, v[0]) for k, v in tabla_tartalma(szoveg, oszlopok).items())


# ----------------------------------------------------------------------------- a kézi listák és a kivételtáblák (KI16-K)
def _modul_ertekek(forras):
    """[(név, értékcsomópont)] a modulszintű (annotált is) értékadásokból."""
    try:
        fa = ast.parse(forras or '')
    except SyntaxError:
        return []
    ki = []
    for st in fa.body:
        if isinstance(st, ast.Assign):
            ki += [(c.id, st.value) for c in st.targets if isinstance(c, ast.Name)]
        elif isinstance(st, ast.AnnAssign) and isinstance(st.target, ast.Name) and st.value is not None:
            ki.append((st.target.id, st.value))
    return ki


BOVITO_HIVASOK = ('append', 'extend', 'insert', 'update', 'add', 'setdefault')


def kezi_kod_sorai(forras):
    """{(lista, a sor vagy utasítás szövege): sorszám} a `forras_javit.py` kódba írt kézi listáira: a literál elemei, és minden
    más bővítés (`+=`, `+`, `append`/`extend`/…, indexelt értékadás) is."""
    try:
        fa = ast.parse(forras or '')
    except SyntaxError:
        return {}
    ki = {}
    for st in ast.walk(fa):
        if isinstance(st, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            celok = st.targets if isinstance(st, ast.Assign) else [st.target]
            for c in celok:
                nev = c.value if isinstance(c, ast.Subscript) else c
                if not (isinstance(nev, ast.Name) and nev.id in FAGYASZTOTT_LISTAK) or st.value is None:
                    continue
                if isinstance(c, ast.Name) and isinstance(st.value, (ast.List, ast.Tuple)):
                    for e in st.value.elts:
                        ki.setdefault((nev.id, ast.dump(e)), e.lineno)
                else:
                    ki.setdefault((nev.id, ast.dump(st)), st.lineno)
        elif (isinstance(st, ast.Call) and isinstance(st.func, ast.Attribute) and st.func.attr in BOVITO_HIVASOK
                and isinstance(st.func.value, ast.Name) and st.func.value.id in FAGYASZTOTT_LISTAK):
            ki.setdefault((st.func.value.id, ast.dump(st)), st.lineno)
    return ki


def ismetlodo_kulcsok(szoveg, oszlopok):
    """[(sorszám, kulcs)]: a tábla másodszor álló kulcsai."""
    fej, sorok = tsv_sorok(szoveg)
    if any(o not in fej for o in oszlopok):
        return []
    latott, ki = set(), []
    for n, r in sorok:
        k = KULCS_ELVALASZTO.join(r[fej.index(o)].strip() if fej.index(o) < len(r) else '' for o in oszlopok)
        if k in latott:
            ki.append((n, k))
        latott.add(k)
    return ki


def kivetel_sorok(root, ref, ut):
    """({kulcs: (sorszám, dict)}, fejléc) egy kivételtáblából a ref-nél."""
    fej, sorok = tsv_sorok(fajl_refnel(root, ref, ut))
    ki = {}
    for n, r in sorok:
        d = dict((o, r[i].strip() if i < len(r) else '') for i, o in enumerate(fej))
        ki.setdefault(KULCS_ELVALASZTO.join(d.get(o, '') for o in KIVETEL_TABLAK[ut]), (n, d))
    return ki, fej


def igazolt_kivetel(d):
    """Igazolt-e a kivételsor: `forras-egyedi`, és a besorolója nevezett."""
    return d.get('osztaly', '') == 'forras-egyedi' and d.get('besorolta', '').strip() not in ('', BESOROLATLAN)


# ----------------------------------------------------------------------------- kódbeli szótárak (AST)
def _kulcs_szoveg(node):
    try:
        v = ast.literal_eval(node)
    except (ValueError, SyntaxError, TypeError):
        return ast.unparse(node) if hasattr(ast, 'unparse') else ast.dump(node)
    if isinstance(v, tuple):
        return KULCS_ELVALASZTO.join(str(x) for x in v)
    return str(v)


def _ertek_szoveg(node):
    return ast.unparse(node) if hasattr(ast, 'unparse') else ast.dump(node)


def _literal_elemek(value):
    """A dict kulcsai (értékkel), ill. a set/frozenset/set() elemei [(kulcs, sor, érték)]; None, ha nem ilyen literál."""
    if isinstance(value, ast.Dict):
        return [(_kulcs_szoveg(k), k.lineno, _ertek_szoveg(v)) for k, v in zip(value.keys, value.values) if k is not None]
    if isinstance(value, ast.Set):
        return [(_kulcs_szoveg(e), e.lineno, '') for e in value.elts]
    if (isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id in ('set', 'frozenset')
            and len(value.args) == 1 and isinstance(value.args[0], (ast.Set, ast.List, ast.Tuple))):
        return [(_kulcs_szoveg(e), e.lineno, '') for e in value.args[0].elts]
    if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id in ('set', 'frozenset', 'dict') \
            and not value.args and not value.keywords:
        return []
    return None


def modul_szotarai_tartalma(forras, ut):
    """{szótárnév: {kulcs: (sor, érték)}} egy modul szövegéből (modulszint)."""
    try:
        fa = ast.parse(forras or '')
    except SyntaxError:
        return {}
    ki = {}
    for st in fa.body:
        cel, ertek = None, None
        if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name):
            cel, ertek = st.targets[0].id, st.value
        elif isinstance(st, ast.AnnAssign) and isinstance(st.target, ast.Name) and st.value is not None:
            cel, ertek = st.target.id, st.value
        if cel is None or not KOD_NEV_RX.match(cel) or (ut, cel) in KOD_KIZART:
            continue
        elemek = _literal_elemek(ertek)
        if elemek is not None:
            ki[cel] = dict((k, (n, (('ertek', e),))) for k, n, e in reversed(elemek))
    for (fajl, nev), fv in KOD_HIVASOS.items():
        if fajl != ut:
            continue
        kulcsok = {}
        for node in ast.walk(fa):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == fv:
                for a in node.args[1:]:
                    if isinstance(a, ast.Constant) and isinstance(a.value, str):
                        kulcsok.setdefault(a.value, (a.lineno, (('to', _ertek_szoveg(node.args[0])),)))
        ki[nev] = kulcsok
    return ki


def modul_szotarai(forras, ut):
    """{szótárnév: {kulcs: sor}} egy modul szövegéből (modulszint)."""
    return dict((nev, dict((k, v[0]) for k, v in d.items())) for nev, d in modul_szotarai_tartalma(forras, ut).items())


def kod_szotarak_tartalma(root, ref):
    """{'<fájl>:<név>': {kulcs: (sor, tartalom)}} a ref-nél."""
    utak = [u for u in fajlok_refnel(root, ref, KOD_KONYVTAR)
            if u.endswith('.py') and '/tesztek/' not in u and not os.path.basename(u).startswith('teszt_')]
    utak += sorted({f for f, _n in KOD_HIVASOS})
    ki = {}
    for ut in utak:
        forras = fajl_refnel(root, ref, ut)
        if forras is None:
            continue
        for nev, kulcsok in modul_szotarai_tartalma(forras, ut).items():
            ki['%s:%s' % (ut, nev)] = kulcsok
    return ki


def kod_szotarak(root, ref):
    """{'<fájl>:<név>': {kulcs: sor}} a ref-nél."""
    return dict((t, dict((k, v[0]) for k, v in d.items())) for t, d in kod_szotarak_tartalma(root, ref).items())


def leltar_tartalma(root, ref):
    """({tábla: {kulcs: (sor, tartalom)}}, [hibaüzenet]) a teljes leltárra a ref-nél."""
    ki, hibak = {}, []
    for ut, oszlopok in LELTAR_TABLAK.items():
        try:
            ki[ut] = tabla_tartalma(fajl_refnel(root, ref, ut), oszlopok)
        except ValueError as e:
            hibak.append((ut, 0, str(e)))
            ki[ut] = {}
    ki.update(kod_szotarak_tartalma(root, ref))
    return ki, hibak


def hianyzo_tablak(root, ref):
    """[tábla]: a leltározott, de a ref-nél nem álló táblák, az ismert megszűnések (`MEGSZUNT_TABLAK`) nélkül."""
    return [ut for ut in LELTAR_TABLAK if ut not in MEGSZUNT_TABLAK and fajl_refnel(root, ref, ut) is None]


def hianyzo_utodok(root, ref):
    """[(megszűnt tábla, utód, ok)]: a ref-nél nem álló, ismert megszűnésű táblák utódai közül a hiányzók és az adatsor
    nélküliek (0 bájt, csak fejléc vagy csak üres sor)."""
    ki = []
    for ut, utodok in MEGSZUNT_TABLAK.items():
        if fajl_refnel(root, ref, ut) is not None:
            continue
        for utod in utodok:
            szoveg = fajl_refnel(root, ref, utod)
            if szoveg is None:
                ki.append((ut, utod, 'hiányzik'))
            elif not tsv_sorok(szoveg)[1]:
                ki.append((ut, utod, 'nincs adatsora'))
    return ki


def _megszunes_merendo(root, alap, ut):
    """Az alapnál állt a tábla, vagy (ha már ott is megszűnt) bármelyik utódja: a diff az utódot később sem ürítheti ki."""
    return any(fajl_refnel(root, alap, u) is not None for u in (ut,) + tuple(MEGSZUNT_TABLAK[ut]))


def leltar_kulcsai(root, ref):
    """({tábla: {kulcs: sor}}, [hibaüzenet]) a teljes leltárra a ref-nél."""
    t, hibak = leltar_tartalma(root, ref)
    return dict((tb, dict((k, v[0]) for k, v in d.items())) for tb, d in t.items()), hibak


# ----------------------------------------------------------------------------- az ok-táblák
def _egesz(x):
    try:
        return int(x.strip())
    except (ValueError, AttributeError):
        return None


def ok_tablak(root, ref):
    """(okok {ok_id: dict + '_sor'}, kotesek {(tabla, kulcs): (ok_id, sor)}, kotott_db {ok_id: n}, hibák)."""
    hibak = []
    okok, kotesek, kotott_db = {}, {}, {}
    szoveg = fajl_refnel(root, ref, HIBAOKOK)
    if szoveg is None:
        hibak.append((HIBAOKOK, 0, 'hiányzik a hibaokok táblája (SEMA 2.88)'))
    else:
        fej, sorok = tsv_sorok(szoveg)
        if tuple(fej) != HIBAOK_OSZLOPOK:
            hibak.append((HIBAOKOK, 0, 'a fejléc eltér a várttól: %s' % '\t'.join(HIBAOK_OSZLOPOK)))
        else:
            for n, r in sorok:
                d = dict(zip(HIBAOK_OSZLOPOK, r + [''] * (len(HIBAOK_OSZLOPOK) - len(r))))
                d = {k: v.strip() for k, v in d.items()}
                d['_sor'] = n
                if not d['ok_id']:
                    hibak.append((HIBAOKOK, n, 'üres ok_id'))
                    continue
                if d['ok_id'] in okok:
                    hibak.append((HIBAOKOK, n, 'ismétlődő ok_id: %s' % d['ok_id']))
                if d['lanc_pont'] not in LANC_PONTOK:
                    hibak.append((HIBAOKOK, n, '%s: érvénytelen lanc_pont (%r; %s)' % (d['ok_id'], d['lanc_pont'], '|'.join(LANC_PONTOK))))
                if d['allapot'] not in ALLAPOTOK:
                    hibak.append((HIBAOKOK, n, '%s: érvénytelen allapot (%r; %s)' % (d['ok_id'], d['allapot'], '|'.join(ALLAPOTOK))))
                if d['szamlalo_hatokor'] not in HATOKOROK:
                    hibak.append((HIBAOKOK, n, '%s: érvénytelen szamlalo_hatokor (%r; %s)'
                                  % (d['ok_id'], d['szamlalo_hatokor'], '|'.join(HATOKOROK))))
                elif d['allapot'] in TELJES_HATOKORU_ALLAPOTOK and d['szamlalo_hatokor'] != 'teljes':
                    hibak.append((HIBAOKOK, n, '%s: `%s` állapot csak `teljes` hatókörű számlálóval állhat (a mai: `%s`) -- a '
                                  'listás vagy lapra szűkített számláló nem igazolja a kész állapotot; az ok `nyitott`, amíg a '
                                  'számláló a teljes forráson nem fut (CSAPDAK „Az ok javul, nem a lap”)'
                                  % (d['ok_id'], d['allapot'], d['szamlalo_hatokor'])))
                for o in ('elotte', 'utana'):
                    if d[o] and (_egesz(d[o]) is None or _egesz(d[o]) < 0):
                        hibak.append((HIBAOKOK, n, '%s: a(z) %s nem nemnegatív egész (%r)' % (d['ok_id'], o, d[o])))
                if d['allapot'] == 'kesz' and _egesz(d['utana']) not in (0, None):
                    hibak.append((HIBAOKOK, n, '%s: `kesz` állapot %s javítatlan maradékkal: a kész ok maradéka 0, különben '
                                  '`nyitott` (CSAPDAK „Az ok javul, nem a lap”)' % (d['ok_id'], d['utana'])))
                okok[d['ok_id']] = d
    szoveg = fajl_refnel(root, ref, JAVITOSOR_OK)
    if szoveg is None:
        hibak.append((JAVITOSOR_OK, 0, 'hiányzik a javítósor–ok kötőtábla (SEMA 2.89)'))
    else:
        fej, sorok = tsv_sorok(szoveg)
        if tuple(fej) != JAVITOSOR_OSZLOPOK:
            hibak.append((JAVITOSOR_OK, 0, 'a fejléc eltér a várttól: %s' % '\t'.join(JAVITOSOR_OSZLOPOK)))
        else:
            for n, r in sorok:
                tabla, kulcs, ok_id = (r + ['', '', ''])[:3]
                tabla, kulcs, ok_id = tabla.strip(), kulcs.strip(), ok_id.strip()
                if not (tabla and kulcs and ok_id):
                    hibak.append((JAVITOSOR_OK, n, 'üres mező (tabla, kulcs, ok_id mind kötelező)'))
                    continue
                if ok_id not in okok:
                    hibak.append((JAVITOSOR_OK, n, 'ismeretlen ok_id: %s (nincs sora a %s-ben)' % (ok_id, HIBAOKOK)))
                if tabla not in LELTAR_TABLAK and ':' not in tabla:
                    hibak.append((JAVITOSOR_OK, n, 'a tábla nincs a leltárban: %s' % tabla))
                if (tabla, kulcs) in kotesek:
                    hibak.append((JAVITOSOR_OK, n, 'ismétlődő kötés: %s / %s' % (tabla, kulcs)))
                kotesek[(tabla, kulcs)] = (ok_id, n)
                kotott_db[ok_id] = kotott_db.get(ok_id, 0) + 1
    return okok, kotesek, kotott_db, hibak


# ----------------------------------------------------------------------------- a kapu
def _elter(regi, uj):
    """Eltér-e a két tartalom a mindkét oldalon meglévő mezőkben (az új oszlop felvétele nem a sorok módosítása)."""
    r, u = dict(regi), dict(uj)
    return any(r[o] != u[o] for o in r if o in u)


def valtozott_kulcsok(root, alap, fej):
    """([(tábla, kulcs, sor a fejben, 'új'|'módosult')], hibák): a fejben álló, a base-ben nem álló, ill. a base-hez képest
    a javítást hordozó mezőiben megváltozott kulcsok (KI16-K 3.: a meglévő sor módosítása is kötésköteles)."""
    alap_k, _h1 = leltar_tartalma(root, alap)
    fej_k, h2 = leltar_tartalma(root, fej)
    ki = []
    for tabla, kulcsok in sorted(fej_k.items()):
        regi = alap_k.get(tabla, {})
        for k, (n, tart) in sorted(kulcsok.items(), key=lambda x: x[1][0]):
            if k not in regi:
                ki.append((tabla, k, n, 'új'))
            elif _elter(regi[k][1], tart):
                ki.append((tabla, k, n, 'módosult'))
    return ki, h2


def uj_kulcsok(root, alap, fej):
    """([(tábla, kulcs, sor a fejben)], hibák): az új és a módosult kulcsok (a régi hívók alakja)."""
    v, h = valtozott_kulcsok(root, alap, fej)
    return [(t, k, n) for t, k, n, _m in v], h


def _javitotabla_e(ut):
    nev = os.path.basename(ut)
    return (ut.startswith(FAGYASZTOTT_KONYVTARAK) and nev.lower().endswith(FAGYASZTOTT_KIT) and '/tesztek/' not in ut
            and FAGYASZTOTT_TABLA_RX.search(nev) is not None)


def _gyujtemeny_e(ertek):
    """Gyűjtemény-értékű-e a kifejezés: literál, tuple, comprehension, gyűjteményt adó hívás vagy ezek összege. A szöveg, a
    szám, az útépítés és a fordított minta nem az."""
    if isinstance(ertek, (ast.Dict, ast.List, ast.Set, ast.Tuple, ast.DictComp, ast.ListComp, ast.SetComp, ast.GeneratorExp)):
        return True
    if isinstance(ertek, ast.BinOp) and isinstance(ertek.op, (ast.Add, ast.BitOr)):
        return _gyujtemeny_e(ertek.left) or _gyujtemeny_e(ertek.right)
    if isinstance(ertek, ast.Call):
        fv = ertek.func
        nev = fv.id if isinstance(fv, ast.Name) else fv.attr if isinstance(fv, ast.Attribute) else ''
        return nev in ('dict', 'list', 'set', 'frozenset', 'tuple', 'OrderedDict', 'defaultdict', 'MappingProxyType',
                       'loads', 'load', 'literal_eval', 'fromkeys')
    return False


def _javitoszotarak(forras, ut):
    """{név: sorszám}: a modul gyűjtemény-értékű, javítószótár-nevű állandói (a `KOD_KIZART` nélkül)."""
    ki = {}
    for nev, ertek in _modul_ertekek(forras):
        lapgen = ut.startswith(KOD_KONYVTAR) and KOD_NEV_RX.match(nev)
        if (ut, nev) in KOD_KIZART or FAGYASZTOTT_KOD_KIHAGY_RX.search(nev) or not (lapgen or FAGYASZTOTT_KOD_RX.match(nev)):
            continue
        if _gyujtemeny_e(ertek):
            ki[nev] = ertek.lineno
    return ki


def _leltar_kodbol(forras):
    """A `LELTAR_TABLAK` kulcsai egy folt_kapu.py-forrásból (a szöveg-literál kulcsok)."""
    for nev, ertek in _modul_ertekek(forras):
        if nev == 'LELTAR_TABLAK' and isinstance(ertek, ast.Dict):
            return {k.value for k in ertek.keys if isinstance(k, ast.Constant) and isinstance(k.value, str)}
    return set()


def valtozott_fajlok(root, alap, fej):
    """A base és a fej (None: a munkakönyvtár, a nem követett fájlokkal) közt változott utak."""
    ki = git_kell(root, '-c', 'core.quotepath=false', 'diff', '--name-only', '--no-renames', alap, *([fej] if fej else [])).split('\n')
    if fej is None:
        ki += git_kell(root, '-c', 'core.quotepath=false', 'ls-files', '--others', '--exclude-standard').split('\n')
    return sorted({u.strip() for u in ki if u.strip()})


def fagyasztas_vizsgalat(root, alap, fej):
    """KI16-K 8.: hibák, ha a diff új javítóréteget hoz (tábla, kódbeli szótár, KEZI-sor), vagy a leltárról élő táblát vesz le."""
    hibak = []
    miert = ('javítóréteg nincs: a javítás a forrásadatban áll, a nyerset csak az import olvassa (CSAPDAK „Az ok javul, nem a lap”)')
    for ut in valtozott_fajlok(root, alap, fej):
        teszt = os.path.basename(ut).startswith(('teszt_', 'test_')) or '/tesztek/' in ut
        if _javitotabla_e(ut):
            if ut not in NEVESITETT_ENGEDELY and fajl_refnel(root, alap, ut) is None and fajl_refnel(root, fej, ut) is not None:
                hibak.append((ut, 0, 'új javítótábla; a leltár befagyasztva -- ' + miert))
        elif ut.startswith('eszkozok/') and ut.endswith('.py') and not teszt:
            uj = fajl_refnel(root, fej, ut)
            if uj is None:
                continue
            regi = fajl_refnel(root, alap, ut)
            regi_nevek = _javitoszotarak(regi, ut)
            for nev, n in sorted(_javitoszotarak(uj, ut).items(), key=lambda x: x[1]):
                if nev not in regi_nevek:
                    hibak.append((ut, n, 'új kódbeli javítószótár: %s; a leltár befagyasztva -- %s' % (nev, miert)))
            if ut == KEZI_FORRAS_KOD:
                regi_sorok = kezi_kod_sorai(regi)
                for (nev, k), n in sorted(kezi_kod_sorai(uj).items(), key=lambda x: x[1]):
                    if (nev, k) not in regi_sorok:
                        hibak.append((ut, n, 'új vagy módosult sor a %s kézi listában; a lista befagyasztva -- %s' % (nev, miert)))
    for ut, (_indok, rogzitett) in sorted(NEVESITETT_ENGEDELY.items()):
        szoveg = fajl_refnel(root, fej, ut)
        if szoveg is None:
            continue
        sorok = [x for x in szoveg.replace('\r\n', '\n').split('\n') if x and not x.startswith('#')]
        mert = hashlib.sha1('\n'.join(sorok).encode('utf-8')).hexdigest()[:12]
        if mert != rogzitett:
            hibak.append((ut, 0, 'a név szerint engedett tábla tartalma eltér a rögzítettől (ujjlenyomat: %s, a rögzített: %s); '
                          'a leltár befagyasztva -- %s' % (mert, rogzitett, miert)))
    sajat = 'eszkozok/folt_kapu.py'
    regi_leltar = _leltar_kodbol(fajl_refnel(root, alap, sajat))
    uj_kod = fajl_refnel(root, fej, sajat)
    atnevezett = set()
    for s in git_kell(root, '-c', 'core.quotepath=false', 'diff', '--name-status', '-M', '--diff-filter=R', alap,
                      *([fej] if fej else [])).split('\n'):
        m = s.split('\t')
        if len(m) == 3 and m[1] in LELTAR_TABLAK:
            atnevezett.add(m[1])
            if m[1] in MEGSZUNT_TABLAK and m[2].startswith(ARCHIVUM):
                continue        # ismert megszűnés: a régi fájl archiválva, élő eszköz nem olvassa
            hibak.append((m[2], 0, 'a leltározott %s átnevezve: a javítótábla új néven is javítóréteg -- %s' % (m[1], miert)))
    mai_leltar = set(LELTAR_TABLAK) if uj_kod is None else _leltar_kodbol(uj_kod)
    for ut in hianyzo_tablak(root, fej):
        if ut in mai_leltar and ut not in atnevezett and fajl_refnel(root, alap, ut) is not None:
            hibak.append((ut, 0, 'a leltározott tábla megszűnt, de nem ismert megszűnés (MEGSZUNT_TABLAK): a kapu némán nulla '
                          'sort látna; a tartalma csak a forrásadatba olvasztva szűnhet meg, név szerint'))
    for ut, utod, ok in hianyzo_utodok(root, fej):
        if ut in mai_leltar and _megszunes_merendo(root, alap, ut):
            hibak.append((utod, 0, 'a megszűnt %s utódja %s (MEGSZUNT_TABLAK): a megszűnés csak a teljes, adatsort tartalmazó '
                          'utódokkal ismert' % (ut, ok)))
    if regi_leltar and uj_kod is not None:
        for ut in sorted(regi_leltar - _leltar_kodbol(uj_kod)):
            if fajl_refnel(root, fej, ut) is not None:
                hibak.append((sajat, 0, 'a %s lekerült a leltárról, de a tábla él: csak a forrásadatba olvasztás után, a fájl '
                              'megszűnésével kerülhet le' % ut))
    return hibak


def kivetel_vizsgalat(root, alap, fej, okok, kotott_db):
    """(hibák, jelzések, új/módosult/átsorolt kivételsorok száma) a két kivételtáblára (KI16-K 9.)."""
    hibak, jelzesek, uj_db = [], [], 0
    forras_db = {}
    for _k, (_n, d) in kivetel_sorok(root, fej, KIVETEL_TABLA)[0].items():
        forras_db[d.get('ok_id', '')] = forras_db.get(d.get('ok_id', ''), 0) + 1
    for _k, (_n, d) in kivetel_sorok(root, fej, LAP_KIVETEL_TABLA)[0].items():
        forras_db[d.get('ok_id', '')] = forras_db.get(d.get('ok_id', ''), 0) + (_egesz(d.get('db', '')) or 0)
    for ut in KIVETEL_TABLAK:
        if fajl_refnel(root, fej, ut) is None:
            continue
        sorok, fejlec = kivetel_sorok(root, fej, ut)
        hiany = [o for o in KIVETEL_TABLAK[ut] + ('osztaly', 'besorolta') if o not in fejlec]
        if hiany:
            hibak.append((ut, 0, 'hiányzó oszlop: %s (SEMA 2.93, 2.106)' % ', '.join(hiany)))
            continue
        regi = kivetel_sorok(root, alap, ut)[0]
        besorolatlan = {}
        for k, (n, d) in sorted(sorok.items(), key=lambda x: x[1][0]):
            ok = okok.get(d['ok_id'])
            igazolt = igazolt_kivetel(d)
            if ok is not None and ok['allapot'] == 'kesz' and not igazolt:
                hibak.append((ut, n, 'a `kesz` ok (%s) kivétele nem igazolt `forras-egyedi`: %s -- a kivétel nem nulla, az ok '
                              '`nyitott`' % (d['ok_id'], k)))
            r = regi.get(k)
            if r is None:
                mi = 'új'
            elif any(r[1].get(o, '') != d[o] for o in fejlec if o not in KISERO_OSZLOPOK and o in r[1] and o != 'besorolta'):
                mi = 'módosult'
            elif (r[1].get('osztaly') or BESOROLATLAN, r[1].get('besorolta') or BESOROLATLAN) != (d['osztaly'], d['besorolta']):
                mi = 'átsorolt'
            else:
                if not igazolt:
                    besorolatlan[d['ok_id']] = besorolatlan.get(d['ok_id'], 0) + 1
                continue
            uj_db += mi != 'átsorolt'
            if d['osztaly'] not in OSZTALYOK:
                hibak.append((ut, n, '%s kivételsor érvénytelen osztállyal (%r; %s): %s' % (mi, d['osztaly'], '|'.join(OSZTALYOK), k)))
            elif not igazolt and d['osztaly'] == 'forras-egyedi':
                hibak.append((ut, n, '%s kivételsor `besorolta` nélkül: %s -- az osztályt a független ellenőr adja, nem a javító' % (mi, k)))
            elif d['osztaly'] == 'rendszer':
                if mi != 'átsorolt':
                    hibak.append((ut, n, '%s kivételsor `rendszer` osztállyal: %s -- a feldolgozói vagy többhelyes hiba nem '
                                  'kivétel, az okán javul' % (mi, k)))
            elif ok is None:
                hibak.append((ut, n, '%s kivételsor ismeretlen okkal: %s (nincs sora a %s-ben)' % (mi, k, HIBAOKOK)))
            elif ok['szamlalo_hatokor'] != 'teljes':
                hibak.append((ut, n, '%s kivételsor (%s) oka nem `teljes` hatókörű számlálóval áll (`%s`): előbb álnegatív-próba a '
                              'teljes forráson' % (mi, k, ok['szamlalo_hatokor'])))
            else:
                elotte, db = _egesz(ok['elotte']), kotott_db.get(d['ok_id'], 0) + forras_db.get(d['ok_id'], 0)
                if elotte is None or elotte > db:
                    hibak.append((ut, n, '%s `forras-egyedi` kivételsor (%s), de az ok számlálója %s előfordulást mért, és csak %d '
                                  'sor kötött hozzá: a hiba máshol is áll, nem egyedi' % (mi, k, ok['elotte'] or '-', db)))
        if besorolatlan:
            jelzesek.append((ut, 0, 'átmeneti: %d régi kivételsor igazolt `forras-egyedi` osztály nélkül (%s); az okuk nem lehet `kesz`'
                             % (sum(besorolatlan.values()), ', '.join('%s: %d' % x for x in sorted(besorolatlan.items())))))
    return hibak, jelzesek, uj_db


def _hozzaadott_sorok(root, alap, fej, ut):
    """A fájl base..fej diffjében hozzáadott sorok szövege (fej=None: a munkakönyvtár)."""
    args = ['diff', '--no-color', '-U0', alap] + ([fej] if fej else []) + ['--', ut]
    ki = []
    for s in git_kell(root, *args).split('\n'):
        if s.startswith('+') and not s.startswith('+++'):
            ki.append(s[1:].rstrip('\r'))
    return ki


def valtozott_jelentesek(root, alap, fej):
    args = ['diff', '--name-only', alap] + ([fej] if fej else [])
    return sorted(u for u in git_kell(root, *args).split('\n') if JELENTES_GLOB_RX.match(u.strip()))


def szakasz_elso_sorai(szoveg):
    """A fájl és minden `#`-fejléces szakasz első tartalmi sora (üres sor, HTML-megjegyzés és `---` nélkül)."""
    ki, var = [], True
    for s in (szoveg or '').split('\n'):
        t = s.strip()
        if t.startswith('#'):
            var = True
            continue
        if not t or t.startswith('<!--') or t == '---':
            continue
        if var:
            ki.append(t)
            var = False
    return ki


def jelentes_vizsgalat(root, alap, fej, okok, folt_db, javitas_volt):
    """KI16-K 4.: hibák a diffben változott jelentésekre. (a) Ha a diff javítósort hoz vagy módosít, egy változott
    `naplok/F*_jelentes.md` fájl vagy szakasz első tartalmi sora „Hibajavítás (ok): N; folt (kézi sor/kivétel): M”,
    és M legalább az új vagy módosult kézi sorok és kivételsorok száma; (b) a „0 találat” hozzáadott sorban nem állhat nem `teljes`
    hatókörű ok azonosítójával."""
    hibak = []
    jelentesek = valtozott_jelentesek(root, alap, fej)
    nem_teljes = sorted((i for i, o in okok.items() if o['szamlalo_hatokor'] != 'teljes'), key=len, reverse=True)
    for ut in jelentesek:
        for s in _hozzaadott_sorok(root, alap, fej, ut):
            if not NULLA_TALALAT_RX.search(s):
                continue
            talalt = [i for i in nem_teljes if re.search(r'(?<![\w-])%s(?![\w-])' % re.escape(i), s)]
            if talalt:
                hibak.append((ut, 0, '„0 találat” nem `teljes` hatókörű számlálóval (%s): a listás vagy lapra szűkített '
                              'számláló 0-ja nem igazolja a javítást (BRIEF_SABLON „Jelentés”): %s' % (', '.join(talalt), s[:120])))
    if not javitas_volt:
        return hibak
    sorok = []
    for ut in jelentesek:
        uj_sorok = {s.strip() for s in _hozzaadott_sorok(root, alap, fej, ut)}
        for t in szakasz_elso_sorai(fajl_refnel(root, fej, ut)):
            m = JELENTES_SOR_RX.match(t)
            if m and t in uj_sorok:     # a régi szakasz sora nem jelenti ezt a diffet
                sorok.append((ut, int(m.group(1)), int(m.group(2))))
    if not sorok:
        hibak.append((jelentesek[0] if jelentesek else 'naplok/', 0,
                      'a diff javítósort hoz vagy módosít, de a diffben változott jelentés (naplok/F*_jelentes.md) egyik fájl- '
                      'vagy szakasz-első sora sem „**Hibajavítás (ok):** N; folt (kézi sor/kivétel): M” (BRIEF_SABLON „Jelentés”)'))
    elif max(m for _u, _n, m in sorok) < folt_db:
        hibak.append((sorok[0][0], 0, 'a jelentés első sorának foltszáma (M=%d) kevesebb, mint a diff új vagy módosult '
                      'kézi sorainak és kivételsorainak száma (%d)' % (max(m for _u, _n, m in sorok), folt_db)))
    return hibak


def kezi_db(root, fej, valtozott):
    """A változott javítósorok közül a kéziek száma: a `manual` provenienciájú vagy proveniencia-oszlop nélküli táblasor és a
    kódbeli szótár kulcsa; a gép írta (`scope=…`) sor nem kézi."""
    db, gepi = 0, {}
    for tabla, kulcs, _n, _mi in valtozott:
        if tabla in LELTAR_TABLAK and tabla not in gepi:
            fejl, sorok = tsv_sorok(fajl_refnel(root, fej, tabla))
            ix = [fejl.index(o) for o in LELTAR_TABLAK[tabla]]
            ip = fejl.index('proveniencia') if 'proveniencia' in fejl else None
            gepi[tabla] = set() if ip is None else {
                KULCS_ELVALASZTO.join(r[i].strip() if i < len(r) else '' for i in ix) for _s, r in sorok
                if len(r) > ip and r[ip].strip().startswith('scope=')}
        db += kulcs not in gepi.get(tabla, ())
    return db


def vizsgalat(alap, fej, root=None):
    """(hibák, jelzések) -- [(fájl, sor, üzenet)]."""
    root = root or ROOT
    okok, kotesek, kotott_db, hibak = ok_tablak(root, fej)
    valtozott, lh = valtozott_kulcsok(root, alap, fej)
    hibak = list(hibak) + list(lh)
    for ut, oszlopok in list(LELTAR_TABLAK.items()) + list(KIVETEL_TABLAK.items()):
        hibak += [(ut, n, 'kétszer álló kulcs: %s -- a második sort a kapu nem látná' % k)
                  for n, k in ismetlodo_kulcsok(fajl_refnel(root, fej, ut), oszlopok)]
    for tabla, kulcs, n, mi in valtozott:
        fajl = tabla.split(':', 1)[0]
        kotes = kotesek.get((tabla, kulcs))
        if kotes is None:
            hibak.append((fajl, n, '%s javítósor ok nélkül: %s / %s -- köss okhoz a %s-ben (tabla, kulcs, ok_id), az okot a %s-ben '
                          'számlálóval add meg; generált vagy adathibát az okán javíts (generátor, tábla), nem laponként (CSAPDAK '
                          '„Az ok javul, nem a lap”)' % (mi, tabla, kulcs, JAVITOSOR_OK, HIBAOKOK)))
            continue
        ok_id = kotes[0]
        ok = okok.get(ok_id)
        if ok is None:
            continue    # az ismeretlen ok_id-t a táblahiba már jelenti
        hiany = [o for o in ('szamlalo', 'utana', 'proveniencia') if not ok[o]]
        if hiany:
            hibak.append((fajl, n, 'a(z) %s / %s javítósor oka (%s) hiányos: üres %s -- az ok összes előfordulását számláló '
                          'parancs és az utána mért szám kell' % (tabla, kulcs, ok_id, ', '.join(hiany))))
            continue
        if ok['allapot'] == 'egyedi':
            elotte = _egesz(ok['elotte'])
            db = kotott_db.get(ok_id, 0)
            if elotte is None:
                hibak.append((fajl, n, 'az egyedi ok (%s) `elotte` értéke üres: a számláló mérte előfordulásszám kell' % ok_id))
            elif elotte > db:
                hibak.append((fajl, n, 'az egyedi ok (%s) számlálója %d előfordulást mért, de csak %d javítósor kötött hozzá: '
                              'a hiba máshol is áll, nem egyedi -- javítsd az okán (generátor, tábla)' % (ok_id, elotte, db)))
    hibak += fagyasztas_vizsgalat(root, alap, fej)
    kh, jelzesek, kivetel_db = kivetel_vizsgalat(root, alap, fej, okok, kotott_db)
    hibak += kh
    hibak += jelentes_vizsgalat(root, alap, fej, okok, kivetel_db + kezi_db(root, fej, valtozott), bool(valtozott) or kivetel_db > 0)
    return hibak, jelzesek


def ellenoriz(alap, fej, root=None):
    """[(fájl, sor, üzenet)] -- üres lista: rendben."""
    return vizsgalat(alap, fej, root)[0]


def szamlalok_futtatasa(root, ok_idk, okok, idokorlat=1800):
    """[(ok_id, mért szám vagy None, üzenet)] -- a számláló utolsó kiírt egész száma, az `utana`-hoz mérve."""
    ki = []
    for ok_id in ok_idk:
        ok = okok.get(ok_id)
        if not ok or not ok['szamlalo']:
            ki.append((ok_id, None, 'nincs számláló'))
            continue
        try:
            p = subprocess.run(ok['szamlalo'], shell=True, cwd=root, capture_output=True, timeout=idokorlat,
                               env=dict(os.environ, PYTHONIOENCODING='utf-8'))
        except subprocess.TimeoutExpired:
            ki.append((ok_id, None, 'időtúllépés (%d mp)' % idokorlat))
            continue
        kimenet = p.stdout.decode('utf-8', errors='replace')
        szamok = re.findall(r'-?\d+', kimenet)
        if p.returncode not in (0, 1) or not szamok:
            ki.append((ok_id, None, 'a számláló nem adott számot (kilépési kód %d)' % p.returncode))
            continue
        mert = int(szamok[-1])
        utana = _egesz(ok['utana'])
        ki.append((ok_id, mert, 'egyezik az utana értékkel' if mert == utana else 'ELTÉR: utana=%s' % ok['utana']))
    return ki


# ----------------------------------------------------------------------------- javítóréteg-kapu (F241-KI26.1)
KAPU_MODOK = 'adat/kapu_modok.tsv'
JAVITORETEG_KAPCSOLO = 'javitoreteg'
MOTIVUMOK = 'adat/motivumok.tsv'
JAVITOTABLA_MAPPAK = ('adat/', 'konkordancia/')
# A javítóréteg-kapu zárt kivétellistája, EGY helyen (F241-KI26.1): kulcs -> (indok, ujjlenyomat). Új név vagy megváltozott
# tartalom csak ide írva megy át; az új ujjlenyomatot a lelet kiírja, átírni a változás átnézése után szabad. A halott
# bejegyzést a `teszt_folt_kapu.JavitoretegKivetel` fogja. `modul`: út (a modul leleteit nem nézi; ujjlenyomat: a kör többi
# moduljában használt nevei és függvényeik törzse). `tabla`: út (a tartalom; a `CSAK_FEJLEC` tábláinál a fejléc). `feltetel`:
# (fájl, a cikkazonosítót hordozó legkülső függvény vagy modulszintű név) (az azonosítót hordozó utasítások). `hivas`:
# (fájl, hívott név) (a hívó utasítások és a függvény törzse; sablonnál a sor).
JAVITORETEG_KIVETEL = {
    'modul': {'eszkozok/ellenoriz.py': ('a repó adat- és lapellenőrzője, a lapra nem ír; a kör csak a rögzített neveit használja (a hivatkozott moduljai benne vannak)', 'c26dd4521563')},
    'tabla': {
        'adat/lap_javitasok.tsv': ('a prózajavítás naplója (/lap-javit), nem adatot javító tábla', '6b6443564f11'),
        'adat/kiejtes_kivetelek.tsv': ('a kiejtés-formázó kivételszótára, szótári szöveget, igehelyet, Strong-számot nem cserél', '799bcece31bc'),
        'adat/kiejtes_heber_kivetelek.tsv': ('a héber kiejtés-formázó kivételszótára, szótári szöveget nem cserél', 'e896e47343b6'),
        'adat/sece_homonim_alsor.tsv': ('a SECE homonim-alsorok jegyzéke (bemenő adat), nem cserél szöveget', '06e6145f6b05'),
    },
    'feltetel': {
        ('eszkozok/sqlite_epit.py', 'probak'): ('az adatbázis-építő önpróbája: elvárt értéket vet össze, megjelenítést nem vezérel', '5d4f22dbe19d'),
        ('eszkozok/general.py', 'K9_KULON_BLOKK_ID'): ('a generátor belépőpontjának hiánylista-bontása, szótári szöveget nem javít', '620bca85ae43'),
        ('eszkozok/olvasoi_kapu.py', 'KAPUK'): ('az olvasói kapu szabályleírásai (tételszám a mondatban), feltételt nem vezérel', '0c98d6011128'),
        ('eszkozok/olvasoi_kapu.py', 'ARANY'): ('az olvasói kapu mércelapja: ellenőriz, megjelenítést nem vezérel', 'dfc929d394ae'),
        ('eszkozok/lexikon_general.py', 'KETRETEGU_BDB_KARTYA'): ('szerkezeti kapcsoló, szöveget nem javít; a halmaz megszűnéséig', 'c5e78345afac'),
        ('eszkozok/lexikon_general.py', 'UJ_LAPSZERKEZET'): ('szerkezeti kapcsoló, szöveget nem javít; a halmaz megszűnéséig', '50afd1dff651'),
    },
    'hivas': {
        ('eszkozok/karoli_modern_export.py', 'nevelo_javit'): ('névelő-formázó (a/az), nem adatjavítás', 'a0418dfde994'),
        ('eszkozok/karoli_strong_export.py', 'nevelo_javit'): ('névelő-formázó (a/az), nem adatjavítás', 'bc13eb287087'),
        ('eszkozok/olvaso_szerver/szokartya_szoveg.py', 'geresh_javit'): ('a rövidítőjel helye (írásjel-formázó), betűt, szót nem cserél', '28c5e303bd57'),
        ('eszkozok/lapgen/munkaszo.py', '_tabla_javit'): ('a tábla ismétlődő mondatait jegyzetbe rendező tördelés', '5808cd445cd7'),
        ('eszkozok/lsj_forras_javit.py', 'JavitasHiba'): ('kivételosztály, nem javítás', 'ca36fc74f624'),
        ('eszkozok/lxx_os_import.py', 'lefedettseg_javit_konyv'): ('importkor futó, fájlt író lépés, a betöltés előtt', '3087e25eaa4e'),
        ('eszkozok/bdb_tagolas.py', 'javit'): ('paraméter-horog: javítást egy hívó sem ad át (a `javit=` argumentumot a kapu fogja)', '4f51f0b8a7d3'),
        ('eszkozok/lapgen/bemenet/gerinc.py', 'forras_javitott'): ('a példahely okkódjának olvasása (jelölés), cserét nem végez', 'ba9d72a5c61d'),
        ('eszkozok/lapgen/bemenet/gerinc.py', 'forras_javitott='): ('a példahely jelölő mezőjének átadása, cserét nem végez', 'd386a5eebef7'),
        ('eszkozok/lapgen/szamitas/kolofon.py', 'javitasok='): ('a kolofon javítási dátumai (a prózanapló), cserét nem végez', '00f9dd160dcf'),
        ('eszkozok/lapgen/szamitas/kolofon.py', 'javitasok'): ('ugyanaz a dátummező, az olvasása', 'ba812e2ee62a'),
        ('eszkozok/lapgen/megjelenites/md/kolofon.py', 'javitasok'): ('ugyanaz a dátummező, a kiírása', '75adb8cbfe3d'),
        ('eszkozok/lapgen/szamitas/szotari_gerinc.py', 'forras_javitott'): ('a példahely jelölő mezőjének olvasása, cserét nem végez', '6a03383f5e4e'),
        ('eszkozok/nyilt_mag_szovegek.py', 'nevelo_javit'): ('névelő-formázó (a/az), nem adatjavítás', 'f323622aa96e'),
        ('eszkozok/nyilt_mag_export.py', 'nevelo_javit'): ('névelő-formázó (a/az), nem adatjavítás', 'a48cb437ea65'),
        ('eszkozok/nyilt_mag_export.py', 'kh_javitott'): ('az ellenőrzött Károli-KH tábla szintjeinek számlálása, helyet nem cserél', 'feaec0d8abaf'),
        ('eszkozok/olvaso_szerver/konfig/feliratok.tsv', 'kezi_identitas_javitas'): ('a versmegfeleltetés forrásának olvasói felirata', 'e989a8d77455'),
        ('eszkozok/lapgen/bemenet/nyelvi_hatter.py', 'b77_lsj_forras_javitas'): ('jelző mondatot ad a lapra, szótári szöveget nem cserél', '0c9e31a803dc'),
        ('eszkozok/lapgen/bemenet/kereszthiv.py', '_javitott_epit'): ('az ellenőrzött Károli-KH tábla betöltése (sorválogatás), helyet nem cserél', 'faf1143e77a3'),
        ('eszkozok/lapgen/bemenet/kereszthiv.py', 'b72_karoli_kh_javitott'): ('az ellenőrzött Károli-KH tábla betöltése (sorválogatás), helyet nem cserél', '62a7ef2296de'),
        ('eszkozok/karoli_kh_szuro.py', '_javitott'): ('az ellenőrzött Károli-KH tábla betöltése (sorválogatás), helyet nem cserél', 'a7978b337daf'),
    },
}
# Növekvő napló: a sorai a rendes menetben szaporodnak, ezért csak a fejléce rögzített.
CSAK_FEJLEC = frozenset({'adat/lap_javitasok.tsv'})
# A `kivétel` / `alsor` nevű tábla a megjelenítési úton csak a zárt listáról olvasható.
KIVETELNEV_RX = re.compile(r'kivetel|alsor', re.IGNORECASE)
ELSZAMOLAS_MAPPA = 'eszkozok/elszamolas'
MOTIVUM_ID_RX = re.compile(r'^([A-Z]+-\d{3})\t', re.M)
JAVITO_HIVAS_RX = re.compile(r'javit', re.IGNORECASE)
# A nem Python megjelenítési fájlok: az olvasó-szerver és a lapgen mappájában mind, máshol az, amelyikre a kód hivatkozik.
SABLON_KIT = ('.js', '.mjs', '.html', '.htm', '.css', '.json', '.toml', '.svg', '.j2', '.jinja', '.jinja2', '.tmpl', '.tpl')
SABLON_MAPPAK = ('eszkozok/olvaso_szerver/', 'eszkozok/lapgen/')
SABLON_KONFIG_RX = re.compile(r'^eszkozok/olvaso_szerver/konfig/[^/]+\.tsv$')
UTROL_TOLTOK = frozenset({'spec_from_file_location', 'SourceFileLoader', 'load_source', 'run_path'})
NEVROL_TOLTOK = frozenset({'import_module', '__import__', 'run_module'})


def _szoveg(root, ut):
    with open(os.path.join(root, *ut.split('/')), encoding='utf-8', errors='replace') as f:
        return f.read()


def javitoreteg_mod(root):
    """`figyelmeztet` / `bukik` a kapcsolótábla `javitoreteg` sorából; hiányzó tábla vagy sor: `bukik`; egyéb érték: ValueError."""
    ut = os.path.join(root, *KAPU_MODOK.split('/'))
    if not os.path.isfile(ut):
        return 'bukik'
    sorok = [m for _n, m in tsv_sorok(_szoveg(root, KAPU_MODOK))[1] if m[0] == JAVITORETEG_KAPCSOLO]
    if not sorok:
        return 'bukik'
    if len(sorok) > 1 or len(sorok[0]) < 2 or sorok[0][1] not in ('figyelmeztet', 'bukik'):
        raise ValueError('%s: a `%s` kapcsoló kétszer áll vagy ismeretlen módú' % (KAPU_MODOK, JAVITORETEG_KAPCSOLO))
    return sorok[0][1]


def javitotablak(root):
    """A meglévő javítótáblák útjai."""
    return sorted(u for m in JAVITOTABLA_MAPPAK for u in fajlok_refnel(root, None, m)
                  if u.endswith('.tsv') and _javitotabla_e(u) and u not in JAVITORETEG_KIVETEL['tabla'])


def _tabla_to(ut):
    """A táblanév töve az `as`/`asok` rag nélkül (`lsj_forras_javitas` -> `lsj_forras_javit`): a modult is megtalálja."""
    return re.sub(r'as(?:ok)?$', '', os.path.splitext(os.path.basename(ut))[0])


def _fa(x):
    """Forrásszövegből szintaxisfa; a kész fát változatlanul adja."""
    return ast.parse(x) if isinstance(x, str) else x


def _bejar(fa):
    """A fa minden csomópontja, egyszer bejárva (a lista a fán marad: a kör 200 modulját több keresés is olvassa)."""
    if not hasattr(fa, 'bejart'):
        fa.bejart = list(ast.walk(fa))
    return fa.bejart


def _docstringek(fa):
    return {id(n.value) for n in _bejar(fa) if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)}


def _nevek(n, docstringek):
    """A csomópont azonosítói és szöveg-literáljai."""
    if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docstringek:
        return [n.value]
    if isinstance(n, ast.Name):
        return [n.id]
    if isinstance(n, ast.Attribute):
        return [n.attr]
    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return [n.name]
    if isinstance(n, ast.alias):
        return [n.name, n.asname or '']
    if isinstance(n, ast.ImportFrom):
        return [n.module or '']
    return []


def _emlitesek(forras, tovek):
    """{tő: első sorszám}: mely javítótábla-tövet említi a modul."""
    fa = _fa(forras)
    docstringek, ki = _docstringek(fa), {}
    for n in _bejar(fa):
        for s in _nevek(n, docstringek):
            for to in tovek:
                if to.lower() in s.lower():
                    sor = getattr(n, 'lineno', 0)
                    ki[to] = min(ki.get(to, sor), sor)
    return ki


def _hivott(n):
    """A hívás célnevének utolsó tagja (`a.b.f(...)` -> `f`)."""
    return n.func.id if isinstance(n.func, ast.Name) else n.func.attr if isinstance(n.func, ast.Attribute) else ''


def _literal(n):
    return n.value if isinstance(n, ast.Constant) and isinstance(n.value, str) else None


def azonosito_rx(idk):
    """Cikkazonosító (kis- és nagybetűvel is) vagy a nagybetűs töve önálló szóként (`HAMART`, `HAMART-`)."""
    tovek = sorted({i.rsplit('-', 1)[0] for i in idk})
    return re.compile(r'(?i:(?<![A-Z0-9])(?:%s)(?![0-9]))|(?<![A-Z0-9])(?:%s)(?![A-Z0-9])'
                      % ('|'.join(map(re.escape, sorted(idk))), '|'.join(map(re.escape, tovek))))


def _gazdak(fa):
    """A sor -> név függvény: a legkülső függvény, osztály vagy modulszintű értékadás neve, ezek híján `<modul>`."""
    tartomanyok = []
    for n in fa.body:
        cel = n.targets[0] if isinstance(n, ast.Assign) else getattr(n, 'target', None)
        nev = getattr(n, 'name', None) or (cel.id if isinstance(cel, ast.Name) else None)
        if nev:
            tol = min([n.lineno] + [d.lineno for d in getattr(n, 'decorator_list', [])])
            tartomanyok.append((tol, n.end_lineno, nev))
    return lambda sor: next((nev for tol, ig, nev in tartomanyok if tol <= sor <= ig), '<modul>')


def _azonosito_allandok(fa, idk):
    """[(csomópont, [azonosítók])]: a cikkazonosítót hordozó szövegállandók, a docstringek nélkül."""
    rx, docstringek, ki = azonosito_rx(idk), _docstringek(fa), []
    for n in _bejar(fa):
        if isinstance(n, ast.Constant) and isinstance(n.value, (str, bytes)) and id(n) not in docstringek:
            talalt = rx.findall(n.value if isinstance(n.value, str) else n.value.decode('utf-8', 'replace'))
            if talalt:
                ki.append((n, talalt))
    return ki


def cikkazonosito_feltetelek(forras, idk):
    """[(sor, azonosító, név)]: a modul minden szövegállandója, amelyben cikkazonosító vagy annak töve áll, az írásmódtól
    függetlenül (összehasonlítás, `match`, szótárkulcs és -index, argumentum, `split`, reguláris kifejezés, SQL).
    A docstring és a megjegyzés nem számít. A név a kivétellista kulcsa (`_gazdak`)."""
    if not idk:
        return []
    fa = _fa(forras)
    gazda = _gazdak(fa)
    return sorted({(n.lineno, i, gazda(n.lineno)) for n, talalt in _azonosito_allandok(fa, idk) for i in talalt})


def _fuggvenynevek(fak):
    """A javító nevű függvények és osztályok neve a megadott szintaxisfákban."""
    return {n.name for fa in fak for n in _bejar(fa)
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and JAVITO_HIVAS_RX.search(n.name)}


def javito_csomopontok(fa, fuggvenyek=frozenset(), modulok=frozenset()):
    """{név: [csomópont]}: javító nevű hívás, `javit…=` argumentum, és a javító függvény hívás nélküli használata: import
    (álnéven is, az eredeti nevén), továbbadás, értékül adás, `getattr`. A `fuggvenyek` az ismert javító függvények,
    a `modulok` a javító nevű modulok neve; a javító nevű adatváltozó átadása nem lelet."""
    sajat, helyi, hivasfej = set(), set(), set()
    for n in _bejar(fa):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            sajat.add(n.name)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            sajat.update(a.asname or a.name for a in n.names)
        elif isinstance(n, ast.arg):
            helyi.add(n.arg)
        elif isinstance(n, ast.Name) and not isinstance(n.ctx, ast.Load):
            helyi.add(n.id)
        elif isinstance(n, ast.Call):
            hivasfej.add(id(n.func))
    ki = {}

    def lelet(nev, n):
        if nev and JAVITO_HIVAS_RX.search(nev):
            ki.setdefault(nev, []).append(n)

    for n in _bejar(fa):
        if isinstance(n, ast.Call):
            lelet(_hivott(n), n)
            for k in n.keywords:
                lelet('%s=' % k.arg if k.arg else '', n)
            if _hivott(n) in ('getattr', 'attrgetter', 'methodcaller'):
                for p in n.args:
                    lelet(_literal(p), n)
        elif isinstance(n, ast.Import):
            for a in n.names:
                lelet(a.name.split('.')[-1], n)
        elif isinstance(n, ast.ImportFrom):
            for a in n.names:
                if a.name in fuggvenyek or a.name in modulok:
                    lelet(a.name, n)
        elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and id(n) not in hivasfej:
            if n.id in fuggvenyek and (n.id in sajat or n.id not in helyi):
                lelet(n.id, n)
        elif isinstance(n, ast.Attribute) and isinstance(n.ctx, ast.Load) and id(n) not in hivasfej:
            if n.attr in fuggvenyek:
                lelet(n.attr, n)
    return ki


def javito_hivasok(fa, fuggvenyek=frozenset(), modulok=frozenset()):
    """{név: első sor} a `javito_csomopontok` leleteiből."""
    return {nev: min(n.lineno for n in cs) for nev, cs in javito_csomopontok(fa, fuggvenyek, modulok).items()}


# ---- a kivételek tartalma: az ujjlenyomat a forrásszövegből készül (nem `ast.dump`-ból), így Python-verziótól független
def _ujjlenyomat(reszek):
    return hashlib.sha256('\n'.join(' '.join(r.split()) for r in reszek).encode('utf-8')).hexdigest()[:12]


def _utasitasok(forras, fa, csomopontok):
    """A csomópontokat hordozó legszűkebb utasítások szövege, megjegyzés nélkül, a forrás sorrendjében."""
    import lap_hibaszam as LH
    keresett, talalt = {id(n) for n in csomopontok}, {}

    def bejar(n, utasitas):
        if isinstance(n, ast.stmt):
            utasitas = n
        if id(n) in keresett and utasitas is not None:
            talalt[id(utasitas)] = utasitas
        for gy in ast.iter_child_nodes(n):
            bejar(gy, utasitas)

    bejar(fa, None)
    sorok = LH.kod_megjegyzes_nelkul(forras).split('\n')
    return ['\n'.join(sorok[u.lineno - 1:u.end_lineno]) for u in sorted(talalt.values(), key=lambda u: (u.lineno, u.col_offset))]


def feltetel_ujjlenyomat(forras, fa, idk, nev):
    """A `nev` alatt álló, cikkazonosítót hordozó utasítások ujjlenyomata."""
    gazda = _gazdak(fa)
    return _ujjlenyomat(_utasitasok(forras, fa, [n for n, _t in _azonosito_allandok(fa, idk) if gazda(n.lineno) == nev]))


def hivas_ujjlenyomat(ut, nev, forrasok, fuggvenyek, modulok):
    """A hívó utasítások és a hívott függvény törzsének ujjlenyomata. `forrasok`: út -> (forrás, szintaxisfa). A
    függvényt előbb a hívó modulban, aztán a kör többi moduljában keresi; paraméternek nincs törzse."""
    forras, fa = forrasok[ut]
    reszek = _utasitasok(forras, fa, javito_csomopontok(fa, fuggvenyek, modulok).get(nev, []))

    def torzs(u):
        f, a = forrasok[u]
        return _utasitasok(f, a, [n for n in _bejar(a) if getattr(n, 'name', None) == nev
                                  and isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))])

    sajat = torzs(ut)
    if not sajat and not any(isinstance(n, ast.arg) and n.arg == nev for n in _bejar(fa)):
        sajat = [r for u in sorted(forrasok) for r in torzs(u)]
    return _ujjlenyomat(reszek + sajat)


def modul_hasznalat(kizart, fak):
    """A kizárt modulból a kör többi moduljában használt nevek (`*`: csillagos import)."""
    nev, ki = os.path.splitext(os.path.basename(kizart))[0], set()
    for ut, fa in fak.items():
        if ut == kizart:
            continue
        alnevek = set()
        for n in _bejar(fa):
            if isinstance(n, ast.Import):
                alnevek |= {a.asname or a.name for a in n.names if a.name.split('.')[-1] == nev}
            elif isinstance(n, ast.ImportFrom):
                if (n.module or '').split('.')[-1] == nev:
                    ki |= {a.name for a in n.names}
                alnevek |= {a.asname or a.name for a in n.names if a.name == nev}
        if not alnevek:
            continue
        for n in _bejar(fa):
            if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id in alnevek:
                ki.add(n.attr)
            elif isinstance(n, ast.Call) and _hivott(n) == 'getattr' and len(n.args) > 1 and getattr(n.args[0], 'id', '') in alnevek:
                ki.add(_literal(n.args[1]) or '*')
    return ki


def modul_ujjlenyomat(kizart, forras, fak):
    """A kizárt modulból használt nevek és a függvényeik törzsének ujjlenyomata."""
    nevek = modul_hasznalat(kizart, fak)
    return _ujjlenyomat(sorted(nevek) + _utasitasok(forras, fak[kizart], [n for n in fak[kizart].body if getattr(n, 'name', None) in nevek]))


def tabla_ujjlenyomat(root, ut, csak_fejlec=False):
    """A kivételtábla ujjlenyomata: a teljes tartalom, vagy (növekvő naplónál) csak a fejléc."""
    sorok = [x for x in _szoveg(root, ut).replace('\r\n', '\n').split('\n') if x and not x.startswith('#')]
    return hashlib.sha256('\n'.join(sorok[:1] if csak_fejlec else sorok).encode('utf-8')).hexdigest()[:12]


# ---- a vizsgált kör
def _nevindex(fajlok):
    """{fájlnév: [utak]}"""
    ki = {}
    for u in fajlok:
        ki.setdefault(u.rsplit('/', 1)[-1], []).append(u)
    return ki


def _utvegek(index, veg):
    return {u for u in index.get(veg.rsplit('/', 1)[-1], ()) if u == veg or u.endswith('/' + veg)}


def _hivatkozott_fajlok(fa, index, kitok):
    """A `kitok` végű szövegállandók `eszkozok/` alatti fájljai; az `os.path.join` megelőző literáljai szűkítik az utat."""
    ki, kesz = set(), set()
    for n in _bejar(fa):
        if isinstance(n, ast.Call) and _hivott(n) in ('join', 'joinpath') and n.args and (_literal(n.args[-1]) or '').endswith(kitok):
            reszek = []
            for p in reversed(n.args):
                if _literal(p) is None:
                    break
                reszek.insert(0, _literal(p))
            talalat = _utvegek(index, '/'.join(reszek).replace('\\', '/').lstrip('./'))
            if talalat:
                ki |= talalat
                kesz.add(id(n.args[-1]))
    for n in _bejar(fa):
        s = _literal(n)
        if s and id(n) not in kesz and s.endswith(kitok) and not re.search(r'\s', s):
            ki |= _utvegek(index, s.replace('\\', '/').lstrip('./'))
    return ki


def _betolto_nevek(fa):
    """Azok a függvénynevek, amelyek törzse fájlútról vagy névről tölt be modult."""
    if not any(isinstance(n, ast.Call) and _hivott(n) in UTROL_TOLTOK | NEVROL_TOLTOK for n in _bejar(fa)):
        return set()
    return {f.name for f in _bejar(fa) if isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef))
            and any(isinstance(n, ast.Call) and _hivott(n) in UTROL_TOLTOK | NEVROL_TOLTOK for n in ast.walk(f))}


def dinamikus_modulok(root, ut, fa, index, betoltok):
    """(a modulból fájlútról vagy névről betöltött `eszkozok/` modulok, van-e feloldatlan útról töltés). Ide tartozik a
    `sys.path` bővítése után, almappából importált modul is."""
    ki, utrol = set(), False
    for n in _bejar(fa):
        if isinstance(n, (ast.Import, ast.ImportFrom)) and not getattr(n, 'level', 0):
            for m in ([a.name for a in n.names] if isinstance(n, ast.Import) else [n.module or '']):
                elso = m.split('.')[0]
                if elso and elso not in sys.stdlib_module_names and not any(
                        os.path.exists(os.path.join(root, *(alap + '/' + elso + v).split('/')))
                        for alap in ('eszkozok', os.path.dirname(ut), 'eszkozok/lapgen') for v in ('', '.py')):
                    ki |= _utvegek(index, m.replace('.', '/') + '.py')
        elif isinstance(n, ast.Call):
            utrol |= _hivott(n) in UTROL_TOLTOK
            if _hivott(n) in betoltok | NEVROL_TOLTOK:
                for p in list(n.args) + [k.value for k in n.keywords]:
                    if _literal(p):
                        ki |= _utvegek(index, _literal(p).replace('.', '/') + '.py')
    if utrol:
        ki |= _hivatkozott_fajlok(fa, index, ('.py',))
    return {u for u in ki if u != ut}, utrol and not ki


def megjelenitesi_kor(root):
    """({modul: szintaxisfa}, sablonok, feloldatlanok): a lapkód, az olvasó-szerver, az általuk importált vagy fájlútról betöltött
    `eszkozok/` modulok (a `*_kapu.py` is); a nem Python megjelenítési fájlok; a feloldhatatlan betöltésű modulok."""
    import lap_hibaszam as LH
    minden = [u for u in fajlok_refnel(root, None, 'eszkozok/')
              if not LH.TESZT_RX.search(u) and not re.search(r'/(?:__pycache__|\.venv|node_modules)/', u)
              and not u.startswith(LH.MERO_MAPPA) and u != 'eszkozok/folt_kapu.py']
    pyk, tobbi = [u for u in minden if u.endswith('.py')], [u for u in minden if u.endswith(SABLON_KIT)]
    index = _nevindex(pyk)
    fak, betoltok, nyitottak = {}, set(), {}
    uj = {u for u in pyk if LH.lapkod_e(u) or u.startswith('eszkozok/olvaso_szerver/')}
    while uj:
        uj = {u for u in LH.import_lezart(root, uj.__contains__) if u.endswith('.py')} - set(fak)
        regi_betoltok = set(betoltok)
        for u in uj:
            try:
                fak[u] = ast.parse(_szoveg(root, u).lstrip('\ufeff'))
            except (SyntaxError, ValueError):
                fak[u] = ast.Module(body=[], type_ignores=[])     # a vizsgálat leletként jelzi
            betoltok |= _betolto_nevek(fak[u])
        # új betöltő függvénynél minden modul újra: a hívása más modulban is állhat
        nezendo, uj = (set(fak) if betoltok != regi_betoltok else uj) - set(JAVITORETEG_KIVETEL['modul']), set()
        for u in nezendo:
            be, nyitottak[u] = dinamikus_modulok(root, u, fak[u], index, betoltok)
            uj |= be - set(fak)
    tobbi_index = _nevindex(tobbi)
    sablonok = {u for u in tobbi if u.startswith(SABLON_MAPPAK)} | {u for u in minden if SABLON_KONFIG_RX.match(u)}
    for u in fak:
        sablonok |= _hivatkozott_fajlok(fak[u], tobbi_index, SABLON_KIT)
    return fak, sorted(sablonok), sorted(u for u, nyitott in nyitottak.items() if nyitott)


def megjelenitesi_modulok(root):
    """A `megjelenitesi_kor` Python-moduljai."""
    return sorted(megjelenitesi_kor(root)[0])


def _sablon_kod(szoveg):
    """A sablon szövege a sor elején kezdődő megjegyzések nélkül, a sorszámokat megtartva. A kód mögötti megjegyzés benne
    marad (a tág oldal): egy szövegben álló `//` így nem takar el kódot."""
    return re.sub(r'(?ms)^[ \t]*(?:/\*.*?\*/|<!--.*?-->|\{#.*?#\}|//[^\n]*)', lambda m: '\n' * m.group(0).count('\n'), szoveg)


def sablon_leletek(szoveg, idk, tovek):
    """[(sor, fajta, név, a sor szövege)]: cikkazonosító (`feltetel`), javítótábla vagy javító név (`hivas`) egy nem
    Python megjelenítési fájlban."""
    ki, rx = [], azonosito_rx(idk) if idk else None
    for n, sor in enumerate(_sablon_kod(szoveg.replace('\r\n', '\n')).split('\n'), 1):
        ki += [(n, 'feltetel', i, sor) for i in sorted(set(rx.findall(sor)) if rx else ())]
        nevek = set(re.findall(r'\w*javit\w*', sor, re.I)) | {t for t in tovek if t.lower() in sor.lower()}
        ki += [(n, 'hivas', x, sor) for x in sorted(nevek)]
    return ki


def javitoreteg_vizsgalat(root):
    """[(fájl, sor, üzenet)]: a T, O, C, J pont leletei."""
    leletek = []
    tablak = javitotablak(root)
    tovek = sorted({_tabla_to(t) for t in tablak} | {_tabla_to(t) for t in LELTAR_TABLAK if _javitotabla_e(t)})
    fak, sablonok, feloldatlanok = megjelenitesi_kor(root)
    megj = set(fak) - set(JAVITORETEG_KIVETEL['modul'])
    leletek += [(u, 0, 'a fájlútról betöltött modul útja nem oldható fel: a kapu nem ítélhet zöldet') for u in feloldatlanok]
    leletek += [(u, 0, 'a kivételtábla tartalma eltér a kivétellistán rögzítettől (ujjlenyomat: %s, a listán: %s)' % (uj, k[1]))
                for u, k in sorted(JAVITORETEG_KIVETEL['tabla'].items()) if os.path.isfile(os.path.join(root, *u.split('/')))
                for uj in [tabla_ujjlenyomat(root, u, u in CSAK_FEJLEC)] if uj != k[1]]
    kivetel_tovek = sorted({os.path.splitext(os.path.basename(u))[0]
                            for m in JAVITOTABLA_MAPPAK for u in fajlok_refnel(root, None, m)
                            if u.endswith('.tsv') and KIVETELNEV_RX.search(os.path.basename(u))
                            and u not in JAVITORETEG_KIVETEL['tabla']})
    idk = set()
    if os.path.isfile(os.path.join(root, *MOTIVUMOK.split('/'))):
        idk = set(MOTIVUM_ID_RX.findall(_szoveg(root, MOTIVUMOK).replace('\r\n', '\n')))
    if not idk:
        leletek.append((MOTIVUMOK, 0, 'nincs motívum-azonosító: a cikkazonosítós feltétel nem kereshető'))
    forrasok = {ut: (_szoveg(root, ut).lstrip('\ufeff'), fa) for ut, fa in fak.items()}
    fuggvenyek = _fuggvenynevek(fak.values())
    jmodulok = {n for n in (os.path.splitext(os.path.basename(u))[0] for u in fak) if JAVITO_HIVAS_RX.search(n)}
    for ut, k in sorted(JAVITORETEG_KIVETEL['modul'].items()):
        uj = modul_ujjlenyomat(ut, forrasok[ut][0], fak) if ut in fak else k[1]
        if uj != k[1]:
            leletek.append((ut, 0, 'a kizárt modulból a megjelenítési kör mást használ, mint amit a kivétellista rögzít: %s '
                            '(ujjlenyomat: %s, a listán: %s)' % (', '.join(sorted(modul_hasznalat(ut, fak))), uj, k[1])))

    def kivetel(fajta, ut, nev, ujj):
        """Igaz, ha a név a listán áll és a tartalma a rögzített; eltérő tartalomnál lelet, és szintén igaz."""
        k = JAVITORETEG_KIVETEL[fajta].get((ut, nev))
        if k is None:
            return False
        uj = ujj()
        if uj != k[1]:
            leletek.append((ut, 0, 'a kivétel tartalma megváltozott: %s (%s; ujjlenyomat: %s, a listán: %s)' % (nev, fajta, uj, k[1])))
        return True

    for ut in sablonok:
        for sor, fajta, nev, szoveg in sablon_leletek(_szoveg(root, ut), idk, tovek):
            if not kivetel(fajta, ut, nev, lambda: _ujjlenyomat([szoveg])):
                leletek.append((ut, sor, ('cikkazonosítós feltétel a lapgenben vagy az olvasóban: %s (sablon)' if fajta == 'feltetel'
                                          else 'javítás a betöltés és megjelenítés között: javító név a sablonban: %s') % nev))
    olvasok = {}                                    # tő -> [modul:sor]
    for ut in sorted(u for u in fajlok_refnel(root, None, 'eszkozok/') if u.endswith('.py')):
        nev = os.path.basename(ut)
        if nev.startswith(('teszt_', 'test_')) or '/tesztek/' in ut or ut == 'eszkozok/folt_kapu.py':
            continue
        forras = forrasok[ut][0] if ut in forrasok else _szoveg(root, ut).lstrip('\ufeff')
        try:
            fa = fak[ut] if ut in fak and fak[ut].body else ast.parse(forras)
            em = _emlitesek(fa, tovek)
            feltetelek = cikkazonosito_feltetelek(fa, idk) if ut in megj else []
            kivetel_em = _emlitesek(fa, kivetel_tovek) if ut in megj else {}
        except (SyntaxError, ValueError):
            leletek.append((ut, 0, 'a modul nem elemezhető: a kapu nem ítélhet zöldet'))
            continue
        for to, sor in em.items():
            olvasok.setdefault(to, []).append('%s:%d' % (ut, sor))
        if ut not in megj:
            continue
        if em:
            leletek.append((ut, min(em.values()), 'javítás a betöltés és megjelenítés között: a megjelenítési modul '
                            'javítótáblát olvas vagy alkalmaz (%s)' % ', '.join('%s*, %d. sor' % x for x in sorted(em.items()))))
        for to, sor in sorted(kivetel_em.items()):
            leletek.append((ut, sor, 'a kivétellistán nem szereplő kivételtáblát olvas: %s' % to))
        kivett = {nev for nev in sorted({x[2] for x in feltetelek})
                  if kivetel('feltetel', ut, nev, lambda: feltetel_ujjlenyomat(forras, fa, idk, nev))}
        for nev in sorted({x[2] for x in feltetelek} - kivett):       # nevenként egy lelet, minden azonosítóval
            itt = [(sor, i) for sor, i, x in feltetelek if x == nev]
            leletek.append((ut, itt[0][0], 'cikkazonosítós feltétel a lapgenben vagy az olvasóban: %s (%s)'
                            % (', '.join(sorted({i for _s, i in itt})), nev)))
        hivasok = {fn: sor for fn, sor in sorted(javito_hivasok(fa, fuggvenyek, jmodulok).items())
                   if not kivetel('hivas', ut, fn, lambda: hivas_ujjlenyomat(ut, fn, forrasok, fuggvenyek, jmodulok))}
        if hivasok:
            leletek.append((ut, min(hivasok.values()), 'javítás a betöltés és megjelenítés között: javító hívás: %s'
                            % ', '.join(sorted(hivasok))))
    for t in tablak:
        db = len(tsv_sorok(_szoveg(root, t))[1])
        if not db:
            continue
        ki = olvasok.get(_tabla_to(t), [])
        itt = [x for x in ki if x.rsplit(':', 1)[0] in megj]
        mas = [x for x in ki if x not in itt]
        leletek.append((t, 0, 'a javítótábla nem üres: %d sor; olvassa a megjelenítési úton: %s; más: %s'
                        % (db, ', '.join(itt) or 'senki', ', '.join(mas) or 'senki')))
    return leletek


def elszamolatlan_meresek(root):
    """E pont: az `eszkozok/elszamolas/` jegyzék-ellenőrzésének hibái leletként (ítélet-fájl besorolás nélkül)."""
    mappa = os.path.join(root, *ELSZAMOLAS_MAPPA.split('/'))
    sys.path.insert(0, mappa)
    import elszamolas as E
    hibak = E.jegyzek_hibak(root, E.jegyzek(os.path.join(mappa, 'tablak.tsv')), E.profilok(os.path.join(mappa, 'profilok.tsv')))
    return [(ELSZAMOLAS_MAPPA + '/tablak.tsv', 0, 'elszámolatlan mérés: %s' % h) for h in hibak]


def javitoreteg_futtat(root, elszamolas=False):
    """A `--javitoreteg` kimenete és kilépési kódja."""
    try:
        mod = javitoreteg_mod(root)
        leletek = javitoreteg_vizsgalat(root)
        if elszamolas:
            leletek += elszamolatlan_meresek(root)
    except (ValueError, OSError, ImportError, GitHiba) as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 2
    cimke = 'HIBA' if mod == 'bukik' else 'FIGYELMEZTETÉS'
    for f, n, u in leletek:
        print('%s  %s:%d  %s' % (cimke, f, n, u))
    print('javítóréteg-kapu (mód: %s): %d lelet' % (mod, len(leletek)))
    return 1 if leletek and mod == 'bukik' else 0


def main():
    ap = argparse.ArgumentParser(description='Folt-kapu (E49): javítósor csak okhoz kötve, számlálóval igazolva.')
    ap.add_argument('--alap', default=None, help='a base ref (alap: a merge-base az origin/main-nel)')
    ap.add_argument('--fej', default='HEAD', help='a fej ref (alap: HEAD; „-”: a munkakönyvtár)')
    ap.add_argument('--futtat', action='store_true', help='a számlálók futtatása és az utana értékkel összevetése')
    ap.add_argument('--minden', action='store_true', help='a --futtat minden okra (nem csak az új sorokéira)')
    ap.add_argument('--leltar', action='store_true', help='a leltár kiírása')
    ap.add_argument('--javitoreteg', action='store_true', help='a javítóréteg-kapu (F241-KI26.1), a munkakönyvtáron')
    a = ap.parse_args()
    if a.javitoreteg:
        return javitoreteg_futtat(ROOT, elszamolas=True)
    fej = None if a.fej == '-' else a.fej
    if a.leltar:
        k, h = leltar_kulcsai(ROOT, fej)
        for tabla in sorted(k):
            if tabla in MEGSZUNT_TABLAK and fajl_refnel(ROOT, fej, tabla) is None:
                print('%s\tmegszűnt, beolvadt: %s' % (tabla, ', '.join(MEGSZUNT_TABLAK[tabla])))
            else:
                print('%s\t%d kulcs' % (tabla, len(k[tabla])))
        h += [(ut, 0, 'a leltározott tábla hiányzik') for ut in hianyzo_tablak(ROOT, fej)]
        h += [(utod, 0, 'a megszűnt %s utódja %s' % (ut, ok)) for ut, utod, ok in hianyzo_utodok(ROOT, fej)]
        for f, n, u in h:
            print('HIBA  %s:%d  %s' % (f, n, u))
        return 1 if h else 0
    alap = a.alap
    if alap is None:
        alap = (git(ROOT, 'merge-base', 'origin/main', 'HEAD') or '').strip()
        if not alap:
            print('HIBA: nincs merge-base az origin/main-nel; add meg: --alap <ref>', file=sys.stderr)
            return 2
    try:
        hibak, jelzesek = vizsgalat(alap, fej)
    except GitHiba as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 2
    for f, n, u in hibak:
        print('HIBA  %s:%d  %s' % (f, n, u))
    for f, n, u in jelzesek:
        print('JELZÉS  %s:%d  %s' % (f, n, u))
    rc = 1 if hibak else 0
    if a.futtat:
        okok, kotesek, _db, _h = ok_tablak(ROOT, fej)
        if a.minden:
            idk = sorted(okok)
        else:
            ujak, _ = uj_kulcsok(ROOT, alap, fej)
            idk = sorted({kotesek[(t, k)][0] for t, k, _n in ujak if (t, k) in kotesek})
        for ok_id, mert, uz in szamlalok_futtatasa(ROOT, idk, okok):
            print('%s  %s: %s (%s)' % ('RENDBEN' if uz.startswith('egyezik') else 'HIBA', ok_id,
                                       '-' if mert is None else mert, uz))
            if not uz.startswith('egyezik'):
                rc = 1
    if rc == 0:
        print('RENDBEN  folt-kapu (E49): %s..%s' % (alap[:12], fej or 'munkakönyvtár'))
    return rc


if __name__ == '__main__':
    sys.exit(main())
