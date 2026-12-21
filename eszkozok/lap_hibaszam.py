#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lap_hibaszam.py -- F241-KI16.4: a lapszintű hibaszám gépi kapuja (E56; terv: `naplok/F241_KI16_TERV_2026-12-21.md` 5. pont).

A KI16 tizennégy oka (terv 3. pont) a kész lap szövegén számolódik (`eszkozok/ki16_szamlalo/{generator,adat,proza}.py`,
interfész: `OK_IDK` és `talalatok(lap_id, szoveg) -> [(ok_id, sor, idezet)]`). A mérés két fájl:
  - `adat/lap_hibaszam.tsv` (SEMA 2.105): (ok, lap) -> szám, a mért fej és a mért lap sha256-ja; a gép írja (`--meres`);
  - `naplok/KI16_meres/lapmeres/<fej7>.tsv`: a gép írta találatlista (`lap sor ok_id idezet`).
A kivételek: `adat/lap_hibaszam_kivetelek.tsv` (SEMA 2.106), döntéssel.

A kapu megbukik (a terv 5. pontja), ha
  F1 elavult a mérés: a mért fej óta lapbemenet (vagy a mérő) változott; vagy nincs mérés, pedig lap változhatott;
  F2 kézi a szám: a tábla száma nem egyezik a gép írta találatlistával (vagy a lapon újraszámolt számmal / sha256-tal);
  F3 nő a szám: bármely (ok, lap) száma nagyobb, mint az alapon (origin/main);
  F4 kint maradt egy kész ok: a két kiadandó lapon (HAMART-001, ISTENTISZT-001) a kész ok találata nem 0, és kivétel
     sem takarja (a kivétel nem nulla: a lap állapota KIVÉTEL, nem KÉSZ; 0-s számú pár kivétele felesleges, az is F4);
  F5 nincs indoka a kivételnek: a kivételsorban nincs DT-szám és a szerkesztő „…” idézett mondata sem;
  F6 egy PR-ban a mérő és a javítás: ugyanaz a diff írja az `eszkozok/ki16_szamlalo/`-t és a lapbemenetet;
  F7 hibás a séma.
A „nem tudom” állapot sosem zöld: nincs mérés, feloldhatatlan ref, hiányzó lap vagy számláló BUKÁS.

Lapbemenet (F1, F6): `eszkozok/lapgen/` (tesztek és .md nélkül), `eszkozok/lexikon_general.py`, `eszkozok/nevelo.py`,
`eszkozok/nyilt_mag_*.py` (a `_kapu` nélkül), `eszkozok/sqlite_epit.py`, `motivumok/`, `konkordancia/*.tsv`, és az
`adat/*.tsv` közül az, amelynek nevét a lapkód (az előbbi .py fájlok) említi, a kapu- és mérési táblák (`NEM_LAPBEMENET`) nélkül.

Kész ok: a `--zart` lista, az `adat/hibaokok.tsv` `kesz` állapotú KI16-okai, a `--ki18-kapu`-nál mind a 14.

Használat:
    python eszkozok/lap_hibaszam.py --kapu [--alap origin/main] [--elonezet-gyoker <mappa>] [--zart OK,OK,...]
    python eszkozok/lap_hibaszam.py --ki18-kapu [--alap origin/main] [--egyezes <mappa>]
    python eszkozok/lap_hibaszam.py --meres --elonezet-gyoker <mappa> [--fej <commit>]
A `<mappa>`: benne `lexikon/<ID>_TUDOMANYOS.md` (vagy `lap/lexikon/…`). A CI nem generál lapot: ott a `szabalyok.py`
E56-ja hívja az `ellenoriz`-t (`kotelezo=False`: a nem érintett diff nem mér; az érintett a fenti szabállyal).
Kilépési kód: 0 zöld, 1 BUKÁS, 2 használati vagy git-hiba.
"""
import argparse
import datetime
import hashlib
import importlib.util
import os
import re
import subprocess
import sys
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
LISTA_MAPPA = 'naplok/KI16_meres/lapmeres'
MERO_MAPPA = 'eszkozok/ki16_szamlalo/'

TABLA_OSZLOPOK = ('ok_id', 'lap', 'szam', 'fej', 'lap_sha256', 'proveniencia')
KIVETEL_OSZLOPOK = ('ok_id', 'lap', 'db', 'dontes', 'szerkeszto_idezet', 'indok', 'proveniencia')
LISTA_OSZLOPOK = ('lap', 'sor', 'ok_id', 'idezet')

LAPOK_KIADANDO = ('HAMART-001', 'ISTENTISZT-001')
LAPOK_NEM_NO = ('TEREMT-001', 'ANTROP-001')
LAPOK = LAPOK_KIADANDO + LAPOK_NEM_NO

# A terv 3. pontjának 14 oka, rétegenként (a mérő moduljai szerint).
OKOK_RETEG = {
    'generator': ('KI-ATLAG', 'EREDET-SZURO', 'F-TART', 'OSHL-BDB', 'LXX-TOCSALAD', 'LXX-TOKEN', 'NEV-DOMAIN'),
    'adat': ('K-INDOK', 'THAYER-OCR', 'L11-SORREND', 'L12-BETUCSERE', 'BDB-VERSHIV', 'USZ-ONOMA'),
    'proza': ('PROZA-TENY',),
}
MERO_MODULOK = ('generator', 'adat', 'proza')
OKOK = tuple(o for m in MERO_MODULOK for o in OKOK_RETEG[m])

# Az `adat/` kapu-, mérési és tervtáblái: a lapkód említheti őket (kapukód, megjegyzés), de a lap szövegét nem adják.
NEM_LAPBEMENET = frozenset((
    'lap_hibaszam', 'lap_hibaszam_kivetelek', 'hibaokok', 'hibaok_kivetel', 'szamlalo_meresek', 'kapu_modok',
    'javitosor_ok', 'terv_lepesek', 'terv_taskok', 'terv_bemenetek', 'auditok', 'szerep_szerzodesek',
))
LAPKOD_FAJLOK = ('eszkozok/lexikon_general.py', 'eszkozok/nevelo.py', 'eszkozok/sqlite_epit.py')
LAPKOD_MAPPA = 'eszkozok/lapgen/'
TESZT_RX = re.compile(r'(^|/)(teszt|test)_[^/]*$|(^|/)tesztek/')
NYILT_MAG_RX = re.compile(r'^eszkozok/nyilt_mag_[^/]*\.py$')
TSV_NEV_RX = re.compile(r'([A-Za-z0-9_]+)\.tsv')

HEX40_RX = re.compile(r'^[0-9a-f]{40}$')
HEX64_RX = re.compile(r'^[0-9a-f]{64}$')
PROV_GEP_RX = re.compile(r'^scope=.+ \| forras=.*lap_hibaszam\.py --meres.* \| ts=.+$')
PROV_RX = re.compile(r'^(manual|scope=.+ \| forras=.+ \| ts=.+)$')
DT_RX = re.compile(r'(?<![0-9A-Za-z])DT(?:\d+[a-z]?|-F[0-9A-Za-z]+)(?![0-9A-Za-z])')
IDEZET_RX = re.compile(r'„[^”]*\S[^”]*”')
LISTA_FEJ_RX = re.compile(r'^# fej=([0-9a-f]{40})\b')

FELTETELEK = {
    'F1': 'elavult a mérés',
    'F2': 'kézi a szám',
    'F3': 'nő a szám',
    'F4': 'kint maradt egy kész ok',
    'F5': 'nincs indoka a kivételnek',
    'F6': 'egy PR-ban a mérő és a javítás',
    'F7': 'hibás a séma',
    'EGYEZES': 'a KI18-lap nem a mért lap',
}


class GitHiba(Exception):
    pass


# ----------------------------------------------------------------------------- git
def git(root, *args):
    try:
        return subprocess.check_output(['git'] + list(args), cwd=root, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
    except (subprocess.CalledProcessError, OSError):
        return None


def rev(root, ref):
    """A ref teljes hash-e, vagy None."""
    ki = git(root, 'rev-parse', '--verify', '-q', '%s^{commit}' % ref)
    return ki.strip() if ki and ki.strip() else None


def alap_ref(root):
    """A CI és a push_elott alapja: `origin/main`, ha feloldható; különben None."""
    return 'origin/main' if rev(root, 'origin/main') else None


def valtozott_fajlok(root, alap, fej='HEAD'):
    """A diff (merge-base(alap, fej)..fej) fájljai; GitHiba, ha nem számolható."""
    mb = git(root, 'merge-base', alap, fej)
    if not mb or not mb.strip():
        raise GitHiba('a merge-base nem számolható: %s..%s' % (alap, fej))
    ki = git(root, 'diff', '--name-only', mb.strip(), fej)
    if ki is None:
        raise GitHiba('a diff nem számolható: %s..%s' % (mb.strip(), fej))
    return [x.strip() for x in ki.split('\n') if x.strip()]


# ----------------------------------------------------------------------------- fájlok
def olvas(root, ut):
    p = os.path.join(root, *ut.split('/'))
    if not os.path.isfile(p):
        return None
    with open(p, 'rb') as f:
        return f.read().decode('utf-8')


def tsv(szoveg):
    """[(sorszám, mezők)] a nem `#` és nem üres sorokra (`split('\\t')`, nem csv)."""
    ki = []
    for n, s in enumerate((szoveg or '').replace('\r\n', '\n').split('\n'), 1):
        if s and not s.startswith('#'):
            ki.append((n, s.split('\t')))
    return ki


def lap_ut(gyoker, lap):
    """A mappában a lap útja (`lexikon/<ID>_TUDOMANYOS.md`, vagy `lap/lexikon/…`); None, ha nincs."""
    for al in (('lexikon',), ('lap', 'lexikon')):
        p = os.path.join(gyoker, *al, '%s_TUDOMANYOS.md' % lap)
        if os.path.isfile(p):
            return p
    return None


def sha256_fajl(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def lap_szoveg(p):
    with open(p, 'rb') as f:
        return unicodedata.normalize('NFC', f.read().decode('utf-8'))


# ----------------------------------------------------------------------------- lapbemenet
def lapkod_e(ut):
    if TESZT_RX.search(ut) or not ut.endswith('.py'):
        return False
    if ut.startswith(LAPKOD_MAPPA) or ut in LAPKOD_FAJLOK:
        return True
    return bool(NYILT_MAG_RX.match(ut)) and not ut.endswith('_kapu.py')


def adat_lapbemenet(root):
    """Az `adat/*.tsv` lapbemeneti táblái: a nevüket a lapkód említi, és nem kapu-/mérési tábla."""
    nevek = set()
    for d, _al, fs in os.walk(os.path.join(root, 'eszkozok')):
        for f in fs:
            ut = os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/')
            if not lapkod_e(ut):
                continue
            try:
                with open(os.path.join(d, f), 'rb') as h:
                    nevek.update(TSV_NEV_RX.findall(h.read().decode('utf-8', errors='replace')))
            except OSError:
                continue
    return {n for n in nevek if n not in NEM_LAPBEMENET and os.path.isfile(os.path.join(root, 'adat', n + '.tsv'))}


def lapbemenet_e(ut, adat_tablak):
    ut = ut.replace('\\', '/')
    if TESZT_RX.search(ut):
        return False
    if ut.startswith(LAPKOD_MAPPA):
        return not ut.endswith('.md')
    if lapkod_e(ut):
        return True
    if ut.startswith('motivumok/'):
        return True
    if ut.startswith('konkordancia/') and ut.endswith('.tsv'):
        return True
    m = re.match(r'^adat/([A-Za-z0-9_]+)\.tsv$', ut)
    return bool(m) and m.group(1) in adat_tablak


def mero_e(ut):
    ut = ut.replace('\\', '/')
    return ut.startswith(MERO_MAPPA) and not TESZT_RX.search(ut)


def kapufajl_e(ut):
    ut = ut.replace('\\', '/')
    return ut in (TABLA, KIVETELEK) or ut.startswith(LISTA_MAPPA + '/')


def lista_ut(fej):
    return '%s/%s.tsv' % (LISTA_MAPPA, fej[:7])


# ----------------------------------------------------------------------------- mérő
def mero_betolt(mero_konyvtar=None):
    """{modul: (OK_IDK, talalatok)} a meglévő modulokra, és a hiányzók/hibásak listája ([(modul, ok)])."""
    konyvtar = mero_konyvtar or MERO_KONYVTAR
    modulok, hianyok = {}, []
    if konyvtar not in sys.path:
        sys.path.insert(0, konyvtar)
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
    if not hianyok:
        lefedett = {o for okok, _ in modulok.values() for o in okok}
        if lefedett != set(OKOK):
            hianyok.append(('*', 'az OK_IDK uniója nem a 14 ok; hiányzik: %s' % ', '.join(sorted(set(OKOK) - lefedett))))
    return modulok, hianyok


def lapot_mer(modulok, lap, szoveg):
    """[(ok_id, sor, idezet)] a lap szövegére, minden modullal."""
    ki = []
    for nev in MERO_MODULOK:
        okok, fv = modulok[nev]
        for ok, sor, idezet in fv(lap, szoveg):
            if ok not in okok:
                raise ValueError('a %s modul idegen okot adott: %s' % (nev, ok))
            ki.append((ok, int(sor), str(idezet)))
    return ki


# ----------------------------------------------------------------------------- táblák
def tabla_ertelmez(szoveg, nev=TABLA):
    """(sorok {(ok, lap): (sorszám, dict)}, hibák [(sor, üzenet)]); a hibák F7."""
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
        if d['lap'] not in LAPOK:
            hibak.append((n, 'ismeretlen lap: %r (%s)' % (d['lap'], ', '.join(LAPOK))))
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


def tabla_teljesseg(sorok):
    """A nem üres tábla F7-hibái: mind az 56 pár, egy fej, laponként egy sha."""
    hibak = []
    hiany = [(o, l) for o in OKOK for l in LAPOK if (o, l) not in sorok]
    if hiany:
        hibak.append((0, 'hiányzó (ok, lap) pár: %d db (pl. %s); a mérés mind a 14 okot × 4 lapot írja'
                      % (len(hiany), ', '.join('%s/%s' % p for p in hiany[:3]))))
    fejek = {d['fej'] for _, d in sorok.values()}
    if len(fejek) > 1:
        hibak.append((0, 'a táblában több mért fej áll (%s): egy mérés egy fej' % ', '.join(sorted(f[:7] for f in fejek))))
    for lap in LAPOK:
        shak = {d['lap_sha256'] for (o, l), (_, d) in sorok.items() if l == lap}
        if len(shak) > 1:
            hibak.append((0, 'a %s lapnak több sha256-ja áll a táblában' % lap))
    return hibak


def kivetel_ertelmez(szoveg):
    """(kivételek {(ok, lap): (sorszám, dict)}, hibák [(feltétel, sor, üzenet)])."""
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
        if d['lap'] not in LAPOK_KIADANDO:
            hibak.append(('F7', n, 'kivétel csak a kiadandó lapra (%s) állhat, nem %r: a többi lapon a szám nem nőhet, '
                                   'kivétellel sem' % (', '.join(LAPOK_KIADANDO), d['lap'])))
            jo = False
        if not re.fullmatch(r'[1-9][0-9]*', d['db']):
            hibak.append(('F7', n, 'a `db` pozitív egész kell legyen (a kivétel nem nulla), nem %r' % d['db']))
            jo = False
        if not d['indok'].strip():
            hibak.append(('F7', n, 'az `indok` üres'))
            jo = False
        if not PROV_RX.match(d['proveniencia']):
            hibak.append(('F7', n, 'a `proveniencia` nem `manual` és nem `scope=… | forras=… | ts=…`'))
            jo = False
        if not DT_RX.search(d['dontes']) and not IDEZET_RX.search(d['szerkeszto_idezet']):
            hibak.append(('F5', n, 'a (%s, %s) kivételnek nincs döntése: sem DT-szám a `dontes`-ben, sem a szerkesztő „…” '
                                   'idézett mondata a `szerkeszto_idezet`-ben' % (d['ok_id'], d['lap'])))
            jo = False
        kulcs = (d['ok_id'], d['lap'])
        if kulcs in kiv:
            hibak.append(('F7', n, 'a (%s, %s) kivétel kétszer áll' % kulcs))
            jo = False
        if jo:
            kiv[kulcs] = (n, d)
    return kiv, hibak


def lista_ertelmez(szoveg, ut):
    """(számok {(ok, lap): db}, a lista fej-megjegyzése, hibák [(sor, üzenet)]); a hibák F2."""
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
        if len(mezok) != len(LISTA_OSZLOPOK) or mezok[0] not in LAPOK or mezok[2] not in OKOK \
                or not re.fullmatch(r'[1-9][0-9]*', mezok[1]):
            hibak.append((n, '%s: hibás találatsor' % ut))
            continue
        kulcs = (mezok[2], mezok[0])
        szamok[kulcs] = szamok.get(kulcs, 0) + 1
    return szamok, fej_megj, hibak


def kesz_okok(root, zart=None, ki18=False):
    if ki18:
        return set(OKOK)
    ki = set(zart or ())
    t = tsv(olvas(root, HIBAOKOK))
    if t and 'ok_id' in t[0][1] and 'allapot' in t[0][1]:
        i_ok, i_all = t[0][1].index('ok_id'), t[0][1].index('allapot')
        for _n, m in t[1:]:
            if len(m) > max(i_ok, i_all) and m[i_ok] in OKOK and m[i_all].strip() == 'kesz':
                ki.add(m[i_ok])
    return ki


# ----------------------------------------------------------------------------- a kapu
def ellenoriz(root=None, alap='origin/main', fej='HEAD', valtozott=None, zart=None, ki18=False,
              elonezet=None, egyezes=None, kotelezo=True, mero_konyvtar=None):
    """A kapu. Visszaad: (bukások [(feltétel, fájl, sor, üzenet)], állapot {(ok, lap): 'KÉSZ'|'KIVÉTEL'|'NYITOTT'}).

    `kotelezo=False` (CI, E56): ha a diff (`valtozott`) sem lapbemenetet, sem mérőt, sem kapufájlt nem érint, nincs
    mérés; üres táblát csak akkor fogad el, ha a diff lapbemenetet nem érint, és az alapon sincs mérés.
    `kotelezo=True` (CLI): az üres tábla mindig BUKÁS."""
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
            valtozott = valtozott_fajlok(root, alap, fej)
        except GitHiba as e:
            b('F1', TABLA, 0, str(e))
            return buk, {}
    adat_tablak = adat_lapbemenet(root)
    lapbe = sorted(f for f in valtozott if lapbemenet_e(f, adat_tablak))
    mero = sorted(f for f in valtozott if mero_e(f))
    if not kotelezo and not lapbe and not mero and not any(kapufajl_e(f) for f in valtozott):
        return [], {}

    # F6: a mérő és a lapbemenet egy diffben
    if lapbe and mero:
        b('F6', mero[0], 0, 'ugyanez a diff írja a mérőt (%s) és a lapbemenetet (%s): előbb a mérő, külön PR-ban'
          % (', '.join(mero[:2]), ', '.join(lapbe[:2])))

    # F7/F5: séma
    szoveg = olvas(root, TABLA)
    if szoveg is None:
        b('F7', TABLA, 0, 'a tábla hiányzik')
        sorok = {}
    else:
        sorok, hibak = tabla_ertelmez(szoveg)
        for n, u in hibak:
            b('F7', TABLA, n, u)
        if sorok:
            for n, u in tabla_teljesseg(sorok):
                b('F7', TABLA, n, u)
    kiv, khibak = kivetel_ertelmez(olvas(root, KIVETELEK))
    if olvas(root, KIVETELEK) is None:
        b('F7', KIVETELEK, 0, 'a kivételtábla hiányzik (fejléccel, üresen is állnia kell)')
    for felt, n, u in khibak:
        b(felt, KIVETELEK, n, u)

    alap_sorok = {}
    if alap is not None:
        alap_szoveg = git(root, 'show', '%s:%s' % (alap, TABLA))
        if alap_szoveg is not None:
            alap_sorok, _ = tabla_ertelmez(alap_szoveg)
    elif sorok:
        b('F1', TABLA, 0, 'nincs alap-ref: a növekedés (F3) nem mérhető')

    if not sorok:
        if kotelezo or lapbe or alap_sorok:
            ok = ('a diff lapbemenetet érint (%s)' % ', '.join(lapbe[:3]) if lapbe else
                  'az alapon van mérés, a fejen nincs' if alap_sorok else 'a kapu mérést követel')
            b('F1', TABLA, 0, 'nincs mérés, pedig %s: a „nem tudom” nem zöld (`--meres`, KI16.5)' % ok)
        return buk, {}

    tabla_fej = next(iter(sorok.values()))[1]['fej']

    # F2: kézi a szám -- a gép írta proveniencia és találatlista
    for (o, l), (n, d) in sorted(sorok.items()):
        if not PROV_GEP_RX.match(d['proveniencia']):
            b('F2', TABLA, n, 'a (%s, %s) proveniencia nem a gépé (`scope=… | forras=…lap_hibaszam.py --meres… | ts=…`): '
                              'a számot a `--meres` írja' % (o, l))
            break
    lut = lista_ut(tabla_fej)
    lszoveg = olvas(root, lut)
    if lszoveg is None:
        b('F2', lut, 0, 'a mért fejhez (%s) nincs gép írta találatlista' % tabla_fej[:7])
    else:
        lszamok, lfej, lhibak = lista_ertelmez(lszoveg, lut)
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
        d = git(root, 'diff', '--name-only', tabla_fej, fej_hash)
        if d is None:
            b('F1', TABLA, 0, 'a mért fej óta a diff nem számolható')
        else:
            uj = [f for f in d.split('\n') if f.strip() and (lapbemenet_e(f.strip(), adat_tablak) or mero_e(f.strip()))]
            if uj:
                b('F1', TABLA, 0, 'a mért fej (%s) óta lapbemenet vagy mérő változott (%s%s): újramérés kell'
                  % (tabla_fej[:7], ', '.join(uj[:3]), ', …' if len(uj) > 3 else ''))

    # F3: nő a szám
    for (o, l), (n, d) in sorted(sorok.items()):
        a = alap_sorok.get((o, l))
        if a and d['szam'].isdigit() and a[1]['szam'].isdigit() and int(d['szam']) > int(a[1]['szam']):
            b('F3', TABLA, n, 'a (%s, %s) száma nőtt: %s → %s (alap: %s)' % (o, l, a[1]['szam'], d['szam'], alap))

    # F4: kint maradt egy kész ok; az állapot
    kesz = kesz_okok(root, zart, ki18)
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
            if o in kesz and l in LAPOK_KIADANDO:
                b('F4', TABLA, n, 'a kész ok (%s) a kiadandó %s lapon %d találatot mutat%s' % (
                    o, l, szam, ', több, mint a kivétel (%s)' % k[1]['db'] if k else ', és nincs rá kivétel'))

    # a lapon újraszámolt szám és sha256 (`--elonezet-gyoker`, a `kesz` a kapitány gépén)
    if elonezet:
        modulok, hianyok = mero_betolt(mero_konyvtar)
        for nev, u in hianyok:
            b('F2', MERO_MAPPA + nev + '.py', 0, 'a számláló %s: a lapon nem számolható újra' % u)
        for lap in LAPOK:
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
            for o, _s, _i in lapot_mer(modulok, lap, lap_szoveg(p)):
                szamok[o] = szamok.get(o, 0) + 1
            for o in OKOK:
                if (o, lap) in sorok and sorok[(o, lap)][1]['szam'].isdigit() \
                        and int(sorok[(o, lap)][1]['szam']) != szamok.get(o, 0):
                    b('F2', TABLA, sorok[(o, lap)][0], 'a (%s, %s) a lapon újraszámolva %d, a táblában %s'
                      % (o, lap, szamok.get(o, 0), sorok[(o, lap)][1]['szam']))

    # KI18: sha-egyezés a mért lapokkal
    if egyezes:
        for lap in LAPOK:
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
    """A négy lap mérése és a két fájl írása. Visszaad: (tábla út, lista út); ValueError hiba esetén (nem ír)."""
    fej_hash = rev(root, fej)
    if fej_hash is None:
        raise ValueError('a fej (%s) nem oldható fel' % fej)
    modulok, hianyok = mero_betolt(mero_konyvtar)
    if hianyok:
        raise ValueError('a mérő nem teljes: ' + '; '.join('%s: %s' % h for h in hianyok))
    talalat, shak = [], {}
    for lap in LAPOK:
        p = lap_ut(gyoker, lap)
        if p is None:
            raise ValueError('a %s lap nincs meg a mappában (%s)' % (lap, gyoker))
        shak[lap] = sha256_fajl(p)
        for o, s, i in lapot_mer(modulok, lap, lap_szoveg(p)):
            talalat.append((lap, s, o, re.sub(r'[\t\r\n]+', ' ', i)))
    szamok = {}
    for lap, _s, o, _i in talalat:
        szamok[(o, lap)] = szamok.get((o, lap), 0) + 1
    ts = ts or datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    prov = 'scope=%s | forras=python eszkozok/lap_hibaszam.py --meres (eszkozok/ki16_szamlalo/{%s}.py) | ts=%s' % (
        ', '.join(LAPOK), ','.join(MERO_MODULOK), ts)
    regi = olvas(root, TABLA)
    megj = [s for s in (regi or '').replace('\r\n', '\n').split('\n') if s.startswith('#')]
    sorok = ['\t'.join(TABLA_OSZLOPOK)]
    for o in OKOK:
        for lap in LAPOK:
            sorok.append('\t'.join((o, lap, str(szamok.get((o, lap), 0)), fej_hash, shak[lap], prov)))
    uj = '\n'.join(megj + sorok) + '\n'
    # írás előtti összevetés (CLAUDE.md „TSV-olvasás”): a régi kulcsok az újban, az új szöveg visszaolvasva ugyanaz
    regi_sorok, _ = tabla_ertelmez(regi) if regi is not None else ({}, [])
    if set(regi_sorok) - {(o, l) for o in OKOK for l in LAPOK}:
        raise ValueError('a régi táblában a 14 okon kívüli pár áll; megállás')
    vissza, vhibak = tabla_ertelmez(uj)
    if vhibak or {k: int(d['szam']) for k, (_, d) in vissza.items()} != {(o, l): szamok.get((o, l), 0) for o in OKOK for l in LAPOK}:
        raise ValueError('az írandó tábla visszaolvasva eltér a mérttől; megállás')
    lut = lista_ut(fej_hash)
    lista = ['# fej=%s | %s' % (fej_hash, prov), '\t'.join(LISTA_OSZLOPOK)]
    lista += ['\t'.join((lap, str(s), o, i)) for lap, s, o, i in sorted(talalat, key=lambda r: (LAPOK.index(r[0]), r[1], r[2]))]
    os.makedirs(os.path.join(root, *LISTA_MAPPA.split('/')), exist_ok=True)
    with open(os.path.join(root, *lut.split('/')), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lista) + '\n')
    with open(os.path.join(root, *TABLA.split('/')), 'w', encoding='utf-8', newline='\n') as f:
        f.write(uj)
    return TABLA, lut


# ----------------------------------------------------------------------------- CLI
def kiir(buk, allapot):
    for felt, fajl, sor, u in buk:
        print('BUKÁS [%s %s] %s%s: %s' % (felt, FELTETELEK.get(felt, ''), fajl, ':%d' % sor if sor else '', u))
    if allapot:
        print('lap\t' + '\t'.join(LAPOK))
        for o in OKOK:
            print(o + '\t' + '\t'.join(allapot.get((o, l), '-') for l in LAPOK))
    print('E56: %s' % ('BUKÁS (%d)' % len(buk) if buk else 'ZÖLD'))


def main(argv=None):
    ap = argparse.ArgumentParser(description='F241-KI16.4: a lapszintű hibaszám kapuja (E56).')
    mod = ap.add_mutually_exclusive_group(required=True)
    mod.add_argument('--kapu', action='store_true', help='a hét bukási feltétel (terv 5. pont)')
    mod.add_argument('--ki18-kapu', action='store_true', help='a KI18 előfeltétele: mind a 14 ok kész a két kiadandó lapon')
    mod.add_argument('--meres', action='store_true', help='a négy lap mérése; írja a táblát és a találatlistát')
    ap.add_argument('--alap', default='origin/main')
    ap.add_argument('--fej', default='HEAD')
    ap.add_argument('--elonezet-gyoker', help='a mért lapok mappája (lexikon/<ID>_TUDOMANYOS.md)')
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
    if rev(ROOT, a.alap) is None:
        print('HIBA: az alap (%s) nem oldható fel' % a.alap, file=sys.stderr)
        return 2
    buk, allapot = ellenoriz(ROOT, alap=a.alap, fej=a.fej, zart=zart, ki18=a.ki18_kapu,
                             elonezet=a.elonezet_gyoker, egyezes=a.egyezes, kotelezo=True,
                             mero_konyvtar=a.mero_konyvtar)
    kiir(buk, allapot)
    return 1 if buk else 0


if __name__ == '__main__':
    sys.exit(main())
