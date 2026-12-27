#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F241-KI23.20: egy szótári csere-lista gépi zárólistája a független ellenőr ELŐTT, egy paranccsal.

    python eszkozok/zarolista.py LÁNC                 # tobbi (A) | thayer (B) | bdb_igehely (C) | bdb_jel (C)
      [--ref REF]         a szál commitja (alap: a HEAD; ekkor a munkafa legyen tiszta)
      [--alap REF]        a szál kiinduló állapota (alap: a gyűjtőág és a REF merge-base-e)
      [--csak MINTA,…]    csak az ilyen nevű tételek (a név eleje, pl. „2.,3.”); a végeredmény ekkor legfeljebb RÉSZLEGES
      [--kapu-nelkul]     a gyors kapu kimarad; a végeredmény ekkor legfeljebb RÉSZLEGES
      [--pr-cim CÍM]      a gyors kapunak átadott PR-cím (a leválasztott fejű klónból nem olvasható ki)
      [--munka MAPPA]     a klónok helye (alap: ideiglenes mappa, a végén törlődik; megadva megmarad)
      [--helyi]           nehéz futás a helyi (Windows-) gépen is
      [--lista]           csak a tételek felsorolása

A mérce a szálak közös szerződése („A lista szerződése”): a listát megnyitja, eldobható klónon (próbamásolat) a lánc
lépéseivel (`LANCOK`) beírja, és a VÉGÁLLAPOTOT méri. A repó munkafájába semmi nem ír; a gyors kapu a beírt próbamásolat
saját klónjában, utoljára fut.

Tételek: 0. tiszta fa, érintetlen `adat/` és `konkordancia/`; a gyűjtőág most lekért feje óta nem változott beolvasztó, szabály, cella · 1. csere-lista (alap-commit, `cella_hash`, tanú, `regi_proba`,
proveniencia, elavulás) · 2. próbamásolat (foltok, beírás, 0 elutasított, minden beadott sor a naplóban) · 3. utómérés
archívummal és nélküle · 4. tesztek · 5. olvasói összevetés, 0 romlott hely · 6. négy szám · 7. minőségőr · 8. a négy lap nyitott
helyei név szerint (D98) · 9. nincs nyitott kérdés · 10. közös listaszűrő (a K5 hét tétele) · 11. gyanúlisták · 12. gyors kapu.

Állapot: ÁTMENT / KIVÉTEL (név szerint várt bukás, `KIVETELEK`) / BUKOTT / GYANÚ / NEM MÉRHETŐ / KIHAGYVA. A GYANÚ géppel el nem
dönthető, név szerint kiírt hely; nem átmenés, amíg a szál mappájának `zarolista_atnezett.tsv`-je (szuro, azon, itelet, indok,
atnezte) indokkal le nem zárja; az `azon` a kiírt azonosító. Ami hiányzik, nem futott vagy
nem olvasható, az NEM MÉRHETŐ, és az összesítő BUKOTT. A kivétel csak pontosan a felsorolt hibajelekre áll, és teszt esetén
csak akkor, ha az alap fáján is ugyanaz bukik; a nem használt kivétel maga is bukás. Kilépési kód: 0 csak ÁTMENT összesítőnél;
1 különben; 2, ha a futás el sem indult.

Ha a lánc naplói már a REF-ben állnak (a beírás megtörtént), a lépések kimaradnak, és a lista sorait a naplókkal veti össze.
A B lánc jegyzéksorát (`beolvaszt.py lenyomat --csere`) csak a próbamásolatba írja: a 0 elutasított ezzel a feltétellel igaz, a
tétel ezt kiírja. A `bdb_jel` lépései a C szál `ujrafuttat.sh`-ja szerint állnak, végigfuttatva még nem voltak.
"""
import argparse
import ast
import collections
import concurrent.futures
import difflib
import glob
import hashlib
import importlib.util
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(ITT)
sys.path.insert(0, ITT)
import lxx_strong_javitas  # noqa: E402  (a nyers LXX-híd útvonala; a zárólista a tábla tartalmát nem olvassa)
import push_elott  # noqa: E402  (a modul-említés felismerése: `gyors_tesztek`)

ATMENT, BUKOTT, NEM_MERHETO, KIHAGYVA, KIVETEL, GYANU = 'ÁTMENT', 'BUKOTT', 'NEM MÉRHETŐ', 'KIHAGYVA', 'KIVÉTEL', 'GYANÚ'
SZALAK = 3
GYUJTO = 'origin/claude/f241-egyadat-gyujto'
NAPLO_CIM = '# BEOLVASZTÁSI NAPLÓ'
B = 'naplok/BEOLVASZTAS/'
BEOLVASZT = 'eszkozok/beolvaszto/beolvaszt.py'

# A szálak eltérő fájlneveit és menetét csak ez a tábla ismeri. `listak`: (fájl a mappában, a naplója lánca, fajta): `csere` a közös
# beolvasztó TSV-je, `kiurites` ugyanez saját sornaplóval (tanú és régi próba nélkül), `sorlista` a `sornaplo.py` sorlistája.
# `lepesek`: a próbamásolat felépítése sorban (`_lep`); a `folt_ha_van` hiányzó foltnál kimarad (a hibás folt ott is megállít), a
# `{hu_ts}` a `bdb_szakasz_hu.tsv` fejlécének `--ts` napja. `olvaso`: a szál összevetője; `{proba}`, `{elotte}` (az alap fája), `{alap}`,
# `{ki}` helyettesítve; 'BDB' a beépített burkoló. `negy_szam`: a mérendő naplók lánca, a lista mindegyike. `nyitott`: (fájl, fajta).
LANCOK = {
    'tobbi': {
        'mappa': B + 'tobbi',
        'listak': [('lsj_csere_irhato.tsv', 'lsj', 'csere'), ('lsj_potszoveg_csere.tsv', 'lsj_uritett', 'kiurites'),
                   ('lxx_csere_irhato.tsv', 'lxx', 'csere'), ('hid_sorlista.tsv', 'lxx_hid', 'sorlista'),
                   ('kh_sorlista.tsv', 'karoli_kh', 'sorlista')],
        'lepesek': [('parancs', [B + 'tobbi/proba_beiras.py', '--gyoker', '{proba}', '--ir'])],
        'folt': ['folt/*.patch'],
        'tablak': ['konkordancia/LSJ_teljes.tsv', 'konkordancia/Karoli_kereszthivatkozasok.tsv',
                   'konkordancia/Karoli_KH_javitott.tsv', 'konkordancia/Karoli_versmegfeleltetes.tsv',
                   lxx_strong_javitas.BRIDGE.replace(os.sep, '/'), 'adat/lsj_forras_javitas.tsv', 'adat/lxx_strong_javitas.tsv',
                   'adat/javitosor_ok.tsv'],
        'tesztek': [B + 'tobbi/teszt_*.py', 'eszkozok/teszt_karoli_kh_mek.py',
                    'eszkozok/teszt_versmegf_javitas.py', 'eszkozok/teszt_lsj_forras_javit.py'],
        'olvaso': [[B + 'tobbi/olvaso_osszevet.py', '--elotte', '{elotte}', '--utana', '{proba}', '--ki', '{ki}']],
        'negy_szam': ['lsj', 'lsj_uritett', 'lxx', 'lxx_hid', 'karoli_kh'],
        'nyitott': ('lsj_zaras.tsv', 'allapot'), 'negy_lap': 'nyitott_negy_lap.tsv',
        'jelentes': ['MERES.md', 'A_SZAL_JAVITAS.md'],
    },
    'thayer': {
        'mappa': B + 'thayer',
        'listak': [('irhato_csereterv.tsv', 'thayer', 'csere')],
        'lepesek': [('folt_ha_van', 'folt/elotte/*.patch'),     # a beolvasztót bővíti: a jegyzéksor és a beírás már ezzel fut
                    ('thayer_jegyzek', 'irhato_csereterv.tsv'), ('beolvaszt', 'irhato_csereterv.tsv', 'thayer'),
                    ('folt', 'folt/*.patch'),
                    ('parancs', ['eszkozok/bdb_jelolt/hu_illeszt.py', '--ts', '{hu_ts}'])],
        'folt': ['folt/elotte/*.patch', 'folt/*.patch'],
        'tablak': ['adat/thayer_szakaszok.tsv', 'adat/thayer_vers_jelentes.tsv', 'adat/thayer_forras_javitas.tsv',
                   'adat/forditasok.tsv', 'adat/szotar_hu_javitas.tsv', 'adat/javitosor_ok.tsv'],
        'tesztek': [B + 'thayer/teszt_*.py', 'eszkozok/thayer_jelolt/teszt_*.py'],
        'olvaso': [[B + 'thayer/osszevet_thayer.py', '--alap', '{alap}', '--ki', '{ki}', '--gyoker', '{proba}']],
        'negy_szam': ['thayer'],
        'nyitott': ('nyitott_nev_szerint.tsv', 'csere'), 'negy_lap': 'nyitott_negy_lap.tsv',
        'jelentes': ['JELENTES.md'],
    },
    'bdb_igehely': {
        'mappa': B + 'bdb_igehely',
        'listak': [('csere/ki23_5.tsv', 'bdb_igehely', 'csere')],
        'lepesek': [('kod', 'origin/claude/f241-ki23-18-bdb-kod'), ('folt', 'folt/tilto_lekerult.patch'),
                    ('folt', 'folt/mert_tanuk.patch'), ('folt', 'folt/beolvaszt_egyenkent.patch'),
                    ('folt', 'folt/tesztek_varthato.patch'),     # a `bdb_jel` is örökli: a ráillő `teszt_gerinc.patch` a KI23.7 dolga
                    ('beolvaszt', 'csere/ki23_5.tsv', 'bdb_igehely'),
                    ('parancs', ['eszkozok/bdb_jelolt/hu_illeszt.py', '--ts', '{ts}']),
                    ('folt', 'folt/szotar_hu_javitas.patch'),
                    ('parancs', ['eszkozok/olvaso_szerver/bdb_vers_jelentes.py', '--ts', '{ts}'])],
        'folt': ['folt/*.patch'],
        'tablak': ['adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv', 'adat/bdb_vers_jelentes.tsv',
                   'adat/bdb_forras_jelolt.tsv', 'adat/forditasok.tsv'],
        'tesztek': ['eszkozok/bdb_jelolt/teszt_*.py', 'eszkozok/olvaso_szerver/teszt_bdb_vers_jelentes.py',
                    'eszkozok/teszt_bdb_egyreteg.py'],
        'olvaso': [[B + 'bdb_igehely/osszevet_ki235.py', '--alap', '{alap}', '--ki', '{ki}'], 'BDB'],
        'negy_szam': ['bdb_igehely'],
        'nyitott': ('nyitott.tsv', 'csere'), 'negy_lap': 'lap_nyitott.tsv',
        'jelentes': ['JELENTES.md'],
    },
    'bdb_jel': {
        'mappa': B + 'bdb_jel',
        'listak': [('csere/ki23_7_kivetelek.tsv', 'ki23_7', 'csere'), ('csere/h0423_szorend.tsv', 'ki23_7h', 'csere'),
                   ('csere/kieses_jel.tsv', 'kieses', 'csere')],
        'lepesek': [('lanc', 'bdb_igehely'), ('folt', 'folt/kieses_kapu.patch'),
                    ('beolvaszt', 'csere/ki23_7_kivetelek.tsv', 'ki23_7'), ('beolvaszt', 'csere/h0423_szorend.tsv', 'ki23_7h'),
                    ('beolvaszt', 'csere/kieses_jel.tsv', 'kieses'),
                    ('parancs', ['eszkozok/bdb_jelolt/hu_illeszt.py', '--ts', '{ts}']),
                    ('folt', 'folt/atvaltas.patch'), ('folt', 'folt/cimke.patch'), ('folt', 'folt/teszt_gerinc.patch'),
                    ('folt', 'folt/olvaso_elrejt.patch'),
                    ('parancs', ['eszkozok/olvaso_szerver/bdb_vers_jelentes.py', '--ts', '{ts}'])],
        'folt': ['folt/*.patch'],
        'tablak': ['adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv', 'adat/bdb_vers_jelentes.tsv',
                   'adat/forditasok.tsv', 'adat/szotar_hu_javitas.tsv', 'adat/szotar_szakasz_cimke.tsv',
                   'adat/javitosor_ok.tsv', 'adat/kapcsolatok.tsv'],
        'tesztek': ['eszkozok/lapgen/tesztek/teszt_kartya.py', 'eszkozok/teszt_szotari_gerinc.py',
                    'eszkozok/olvaso_szerver/teszt_bdb_vers_jelentes.py', 'eszkozok/teszt_forditas_kapuk.py',
                    'eszkozok/teszt_bdb_egyreteg.py'],
        'olvaso': ['BDB'],
        'negy_szam': ['ki23_7', 'ki23_7h', 'kieses'],
        'nyitott': ('atvaltas_nyitott.tsv', 'csere'), 'negy_lap': 'lap_nyitott.tsv',
        'jelentes': ['JELENTES.md'],
    },
}
# Név szerint várt bukás: (lánc, a tétel teljes neve, a hibajelek pontos halmaza, indok). Általános elnézés nincs: más vagy több
# hibajel ugyanabban a tételben BUKOTT, és tesztnél az alap fáján is pontosan ezeknek kell bukniuk.
KIVETELEK = (
    ('thayer', '4. teszt: eszkozok/thayer_jelolt/teszt_lanc.py',
     ('FAIL: test_ellenoriz (__main__.Betolto.test_ellenoriz): AssertionError: 17220 != 17219',),
     'a teszt rögzített szakaszszáma a gyűjtőágon is elavult (17 220 sor áll a táblában); a listától független, '
     'az ellenőr leletét l. a #1515 jelentésében (E7)'),
    ('thayer', '4. teszt: eszkozok/bdb_jelolt/teszt_szakasz_bemenet.py',
     ("FAIL: test_kezi_regi_sor_dt_f128f (__main__.EmelesSzakaszag.test_kezi_regi_sor_dt_f128f): AssertionError: Lists differ: "
      "[('—', 'sonnet'), ('—', 'sonnet'), ('—', 'so[95 chars]et')] != [('sz1', 'sonnet'), ('sz2', 'sonnet')]",),
     'a gyűjtőágon is bukik (naplok/F241_KI23_9_jelentes.md, „Tesztek, amelyek a gyűjtőágon is buknak”); a BDB fordítási sorait nézi, '
     'a Thayer-lista nem érinti'),
    ('thayer', '4. törölt tesztek', ('az alap óta eltűnt teszt: eszkozok/lapgen/tesztek/teszt_thayer_normalizalo.py',),
     'a 01. folt a kivezetett Thayer-normalizálóval együtt az archívumba viszi (naplok/BEOLVASZTAS/thayer/folt/01_normalizalo_ki.patch)'),
)
LAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')      # D98

LAPGEN_ZAR = threading.Lock()   # egyszerre egy lapgen-teszt (3–4 GB)
VPS_UZENET = (
    'zarolista: MEGÁLL: a teljes zárólista nehéz futás (klónok, beírás, tesztek, négy szám), a helyi gépen nem indul.\n'
    'Futtasd a VPS-en: pushold az ágat, majd\n'
    '  ssh biblialex-vps\n'
    '  cd /home/biblialex/Bible-Study && git fetch origin\n'
    '  ~/Bible-Study/.venv/bin/python eszkozok/zarolista.py <lánc> --ref origin/<ág>\n'
    'Ha szándékosan mégis helyben (az integrátor szavára): --helyi.')

Tetel = collections.namedtuple('Tetel', 'nev allapot megj jelek')
Tetel.__new__.__defaults__ = ('', ())


class Allj(Exception):
    """A próbamásolat egy lépése nem ment végig."""


def helyben_megall(helyi, os_nev=None):
    return (os.name if os_nev is None else os_nev) == 'nt' and not helyi


def ut(gyoker, rel):
    return os.path.join(gyoker, *rel.split('/'))


def git_kod(gyoker, *args):
    r = subprocess.run(['git', '-C', gyoker, '-c', 'core.quotepath=false'] + list(args), capture_output=True,
                       encoding='utf-8', errors='replace')
    return r.returncode, r.stdout or '', (r.stderr or '').strip()


def git(gyoker, *args):
    kod, ki, hiba = git_kod(gyoker, *args)
    if kod:
        raise Allj('git %s: %s' % (' '.join(args), hiba[:300]))
    return ki


def futtat(gyoker, argv, env=None):
    """(kilépési kód, kimenet) a `gyoker` fában, a parancs első eleme pythonfájl vagy `-m`."""
    r = subprocess.run([sys.executable, '-B'] + argv, cwd=gyoker, capture_output=True, encoding='utf-8', errors='replace',
                       stdin=subprocess.DEVNULL, env=dict(os.environ, PYTHONIOENCODING='utf-8', **(env or {})))
    return r.returncode, (r.stdout or '') + (r.stderr or '')


def utolso(kimenet):
    sorok = [s.strip() for s in kimenet.splitlines() if s.strip()]
    hibas = [s for s in sorok if 'HIBA' in s or 'FAIL' in s or 'Error' in s or 'ÁLLJ' in s]
    return (hibas or sorok or ['nincs kimenet'])[-1][:300]


def tsv(utvonal):
    """(a `#` elősorok, fejléc, [sor-dict]); hiányzó, üres vagy hibás mezőszámú fájl: ValueError."""
    try:
        with open(utvonal, encoding='utf-8-sig', newline='') as f:
            sorok = [s.rstrip('\r') for s in f.read().split('\n')]
    except (OSError, UnicodeDecodeError) as e:
        raise ValueError('nem olvasható: %s' % e)
    elo, i = [], 0
    while i < len(sorok) and (not sorok[i] or sorok[i].startswith('#')):
        elo.append(sorok[i])
        i += 1
    if i >= len(sorok):
        raise ValueError('üres fájl')
    fej, ki = sorok[i].split('\t'), []
    for n, s in enumerate(sorok[i + 1:], i + 2):
        if not s or s.startswith('#') and '\t' not in s:
            continue
        m = s.split('\t')
        if len(m) != len(fej):
            raise ValueError('%d. sor: %d mező (%d kell)' % (n, len(m), len(fej)))
        ki.append(dict(zip(fej, m), _sor=str(n)))
    return elo, fej, ki


def torol(mappa):
    def irhatova(f, p, _e):
        os.chmod(p, stat.S_IWRITE)
        f(p)
    if os.path.isdir(mappa):
        shutil.rmtree(mappa, onerror=irhatova)


def klon(repo, ref, cel):
    """Eldobható klón a `ref`-en, LF sorvéggel (mint a CI), a repó távoli ágmutatóival."""
    r = subprocess.run(['git', 'clone', '-q', '--shared', '--no-checkout', repo, cel], capture_output=True)
    if r.returncode:
        raise Allj('git clone: %s' % r.stderr.decode('utf-8', 'replace').strip()[:300])
    for k, v in (('core.autocrlf', 'false'), ('core.longpaths', 'true'), ('core.fsync', 'none'), ('gc.auto', '0'), ('user.name', 'zarolista'),
                 ('user.email', 'zarolista@localhost')):
        git(cel, 'config', k, v)
    git(cel, 'fetch', '-q', repo, '+refs/remotes/origin/*:refs/remotes/origin/*')
    kod, url, _ = git_kod(repo, 'config', '--get', 'remote.origin.url')
    if kod == 0 and url.strip():
        git(cel, 'remote', 'set-url', 'origin', url.strip())
    git(cel, 'checkout', '-q', '--detach', ref)
    return cel


class Kor:
    """Egy futás környezete: a repó, a mért commit, az alap, a klónok."""

    def __init__(self, repo, lanc, leiras, ref, alap, munka):
        self.repo, self.lanc, self.leiras, self.ref, self.alap, self.munka = repo, lanc, leiras, ref, alap, munka
        self.proba, self.hiba, self.naplok = None, 'a próbamásolat nem készült el', []
        self.gyujto_fej, self.hu_irt, self.hu_baj = None, set(), []
        self._elotte, self._zar, self.alap_tesztek = None, threading.Lock(), {}

    def rel(self, fajl):
        return self.leiras['mappa'] + '/' + fajl

    def elotte(self):
        """Az alap commit fája (lustán)."""
        with self._zar:
            if self._elotte is None:
                self._elotte = klon(self.repo, self.alap, os.path.join(self.munka, 'elotte'))
        return self._elotte


# ---------------------------------------------------------------- 0. az ág
def tetel_fa(k, ref_adott, beirt):
    nev = '0. tiszta fa, érintetlen táblák'
    jelek = []
    if not ref_adott:
        jelek += ['nem commitolt: ' + s for s in git(k.repo, 'status', '--porcelain', '-uno').splitlines()]
        jelek += ['nem követett: ' + s for s in git(k.repo, 'ls-files', '--others', '--exclude-standard', '--', 'eszkozok', 'adat',
                                                    'konkordancia', k.leiras['mappa']).splitlines()]
    if not beirt:
        jelek += ['az ág írja a táblát: ' + s for s in
                  git(k.repo, 'diff', '--name-only', k.alap, k.ref, '--', 'adat', 'konkordancia').splitlines()]
    return Tetel(nev, BUKOTT if jelek else ATMENT, 'a beírás már az ágon van' if beirt and not jelek else '', tuple(jelek))


def folt_lepesek(leiras, fajtak=('kod', 'folt', 'folt_ha_van')):
    """[(lépés, a lánc leírása)] a megadott fajtákra, az örökölt (`lanc`) lépésekkel a helyükön."""
    for x in leiras['lepesek']:
        if x[0] == 'lanc':
            yield from folt_lepesek(LANCOK[x[1]], fajtak)
        elif x[0] in fajtak:
            yield x, leiras


def tetel_mai_fej(k, beirt):
    """A gyűjtőág MAI fejére a szál beolvasztva, majd a lánc kódága és foltjai sorban, beírás nélkül: a nem illő folt név szerint."""
    nev = '0. a foltok a gyűjtőág mai fején'
    if beirt:
        return Tetel(nev, ATMENT, 'a beírás már az ágon van; a foltokat a 2. tétel nézi a fán')
    if not k.gyujto_fej:
        return Tetel(nev, NEM_MERHETO, 'a gyűjtőág mai feje nem ismert')
    g = klon(k.repo, k.gyujto_fej, os.path.join(k.munka, 'mai_fej'))
    jelek, db = [], 0
    for ref in [k.ref] + [x[1] for x, _l in folt_lepesek(k.leiras, ('kod',))]:
        kod, ki, hiba = git_kod(g, 'merge', '-q', '--no-edit', ref)
        if kod:
            utkozik = git(g, 'diff', '--name-only', '--diff-filter=U').split()
            return Tetel(nev, BUKOTT, 'gyűjtőág: %s' % k.gyujto_fej[:9],
                         ('nem olvasztható be: %s: %s' % (ref[:40], ', '.join(utkozik) or hiba[:200]),))
    for lep, leiras in folt_lepesek(k.leiras, ('folt', 'folt_ha_van')):
        foltok = sorted(glob.glob(ut(glob.escape(g), leiras['mappa'] + '/' + lep[1])))
        if not foltok and lep[0] == 'folt':
            jelek.append('nincs ilyen folt: %s/%s' % (leiras['mappa'], lep[1]))
        for p in foltok:
            db += 1
            kod, _, hiba = git_kod(g, 'apply', '--whitespace=nowarn', p)
            if kod:
                jelek.append('nem illő folt: %s: %s' % (os.path.relpath(p, g).replace('\\', '/'), ' '.join(hiba.split())[:250]))
            else:
                ment(g, os.path.basename(p))
    return Tetel(nev, BUKOTT if jelek else ATMENT, 'gyűjtőág: %s, folt: %d' % (k.gyujto_fej[:9], db), tuple(jelek))


def tetel_gyujto(k):
    """A gyűjtőág friss fejéhez mér: a szál alapja óta változott beolvasztó, szabály, jegyzék vagy listázott cella mellett a szál
    száma („0 elutasított”) a régi állapotra szól."""
    nev = '0. a gyűjtőág friss feje'
    ag = GYUJTO.partition('/')[2]
    kod, _, hiba = git_kod(k.repo, 'fetch', '-q', 'origin', '+refs/heads/%s:refs/remotes/%s' % (ag, GYUJTO))
    if kod:
        return Tetel(nev, NEM_MERHETO, 'a gyűjtőág nem kérhető le: ' + hiba[:200])
    fej = k.gyujto_fej = git(k.repo, 'rev-parse', GYUJTO).strip()
    if git_kod(k.repo, 'merge-base', '--is-ancestor', k.ref, fej)[0] == 0:
        return Tetel(nev, ATMENT, 'a mért commit már a gyűjtőágon van (%s)' % fej[:9])
    kozos = git(k.repo, 'merge-base', fej, k.ref).strip()
    valtozott = git(k.repo, 'diff', '--name-only', kozos, fej).splitlines()
    jelek = ['a gyűjtőágon változott: ' + f for f in valtozott if f.startswith('eszkozok/beolvaszto/') and not f.endswith('.md')]
    for fajl, _lanc, fajta in k.leiras['listak']:
        sorok, tablak = tsv(ut(k.proba, k.rel(fajl)))[2], {}
        for r in sorok:
            if r['tabla'] not in valtozott:
                continue
            if fajta == 'sorlista':
                jelek.append('%s: a gyűjtőágon változott a tábla: %s' % (fajl, r['tabla']))
                continue
            if r['tabla'] not in tablak:
                tablak[r['tabla']] = TablaOlvaso(k.repo, r['tabla'], fej)
            t = tablak[r['tabla']]
            s = t.mind(**dict(x.split('=', 1) for x in r['kulcs'].split('|')))
            if len(s) != 1 or hashlib.sha1(t.cella(s[0], r['mezo']).encode('utf-8')).hexdigest() != r['cella_hash']:
                jelek.append('%s %s. sor: a cella a gyűjtőágon már más: %s' % (fajl, r['_sor'], r['kulcs']))
    return Tetel(nev, BUKOTT if jelek else ATMENT, 'gyűjtőág: %s, közös ős: %s' % (fej[:9], kozos[:9]), tuple(dict.fromkeys(jelek)))


# ---------------------------------------------------------------- 1. a csere-lista
def lista_hibak(k, fajl, fajta, gyoker, elavulas=True):
    """(hibák, sorok száma) egy listára: megnyitja, minden sorát megnézi, és az elavulást a közös beolvasztóval méri."""
    rel = k.rel(fajl)
    try:
        elo, fej, sorok = tsv(ut(gyoker, rel))
    except ValueError as e:
        return ['%s: %s' % (rel, e)], 0
    baj = []
    if not sorok:
        baj.append('%s: 0 sor' % rel)
    m = re.search(r'\balap(?:-commit)?[=:]\s*([0-9a-f]{7,40})\b', '\n'.join(elo))
    if not m:
        baj.append('%s: a fejlécben nincs alap-commit (`alap=`)' % rel)
    elif git_kod(k.repo, 'cat-file', '-e', m[1] + '^{commit}')[0]:
        baj.append('%s: az alap-commit nincs a repóban: %s' % (rel, m[1][:12]))
    kell = ('tabla', 'sor_hash', 'tanuk', 'indok', 'proveniencia') if fajta == 'sorlista' else \
        ('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia', 'regi_proba', 'cella_hash')
    hianyzik = [o for o in kell if o not in fej]
    if hianyzik:
        return baj + ['%s: hiányzó oszlop: %s' % (rel, ', '.join(hianyzik))], len(sorok)
    hashmezo = 'sor_hash' if fajta == 'sorlista' else 'cella_hash'
    for r in sorok:
        h = []
        if not re.fullmatch(r'[0-9a-f]{40}', r[hashmezo]) and not (fajta == 'sorlista' and r.get('muvelet') == 'sor_beszuras'):
            h.append('üres vagy hibás ' + hashmezo)
        if not (r['proveniencia'].startswith('manual') or all(x in r['proveniencia'] for x in ('scope=', 'forras=', 'ts='))):
            h.append('hiányos proveniencia')
        if not r['indok'].strip():
            h.append('üres indok')
        if fajta == 'csere':
            if r['tanuk'].strip() in ('', '-'):
                h.append('üres tanú')
            elif r['regi_proba'].strip() in ('', '-') and not r['tanuk'].startswith(('ALAKI::', 'ATEMELT::')):
                h.append('üres régi próba')
        baj += ['%s %s. sor (%s): %s' % (rel, r['_sor'], r.get('kulcs') or r.get('azon', ''), x) for x in h]
    if fajta != 'sorlista' and elavulas and sorok:
        kod, ki = futtat(gyoker, [BEOLVASZT, 'hash', rel, '--gyoker', gyoker])
        baj += [x for x in ki.splitlines() if x.startswith(('elavult: ', 'hiányzó hash: '))]
        db = re.search(r'(?m)^sor: (\d+),', ki)
        if not db or int(db[1]) != len(sorok):
            baj.append('%s: az elavulás-mérés nem futott le minden sorra: %s' % (rel, utolso(ki)))
        elif kod and not any(x.startswith(('elavult', 'hiányzó')) for x in ki.splitlines()):
            baj.append('%s: elavulás-mérés: %s' % (rel, utolso(ki)))
    return baj, len(sorok)


def tetel_lista(k, gyoker, beirt):
    baj, db = [], []
    for fajl, _lanc, fajta in k.leiras['listak']:
        b, n = lista_hibak(k, fajl, fajta, gyoker, elavulas=not beirt)
        baj += b
        db.append('%s: %d sor' % (fajl, n))
    if not db:
        return Tetel('1. csere-lista', BUKOTT, 'a láncnak nincs listája')
    return Tetel('1. csere-lista', BUKOTT if baj else ATMENT, '; '.join(db), tuple(baj))


# ---------------------------------------------------------------- 2. a próbamásolat
def ment(gyoker, uzenet):
    git(gyoker, 'add', '-A')
    if git(gyoker, 'status', '--porcelain'):
        git(gyoker, 'commit', '-q', '-m', 'F241: zárólista-próba: ' + uzenet)


def _lista_ts(k, leiras):
    for fajl, _l, _f in leiras['listak']:
        try:
            m = re.search(r'\bts=(\d{4}-\d\d-\d\d)', '\n'.join(tsv(ut(k.proba, leiras['mappa'] + '/' + fajl))[0]))
        except ValueError:
            continue
        if m:
            return m[1]
    raise Allj('a listák fejlécében nincs `ts=`')


def _olvas(utvonal):
    try:
        with open(utvonal, encoding='utf-8-sig') as f:
            return f.read()
    except OSError:
        return ''


def _szo(strong):
    return strong[:1] + strong[1:].lstrip('0')


def irt_szakaszok(k, leiras):
    """{(strong, szakasz)}: a lánc listái (az örököltekéi is) által ténylegesen írt BDB-szakaszok."""
    ki = set()
    for x in leiras['lepesek']:
        if x[0] == 'lanc':
            ki |= irt_szakaszok(k, LANCOK[x[1]])
    for fajl, _lanc, fajta in leiras['listak']:
        if fajta == 'sorlista':
            continue
        try:
            sorok = tsv(ut(k.proba, leiras['mappa'] + '/' + fajl))[2]
        except ValueError:
            continue                    # a hiányzó listát az 1. tétel nevezi meg; itt a halmaz szűkebb, tehát szigorúbb
        for r in sorok:
            m = dict(p.split('=', 1) for p in r.get('kulcs', '').split('|') if '=' in p)
            n = m.get('sorszam') or re.sub(r'^sz', '', m.get('jelentes_szam', ''))
            if r.get('tabla') in (SZOTAR_SZAKASZ['BDB'], BDB_HU) or r.get('tabla') == FORDITASOK and m.get('szotar') == 'BDB':
                ki.add((_szo(m.get('strong', '')), n))
    return ki


def hu_illeszt_baj(elotte, utana, irt):
    """A `bdb_szakasz_hu.tsv` változott sorai, amelyek szakaszát a lista nem írja; csak a `#` fejléc térhet el szabadon."""
    a, b = (collections.Counter(s for s in x.split('\n') if s and not (s.startswith('#') and '\t' not in s)) for x in (elotte, utana))
    kulcsok = {tuple(s.split('\t')[:2]) for s in list(a - b) + list(b - a)}
    return ['BDB %s sz%s: a hu_illeszt sora megváltozott, a csereterv ezt a szakaszt nem írja' % x
            for x in sorted(kulcsok) if (_szo(x[0]), x[-1]) not in irt]


def _hu_ts(k):
    try:
        with open(ut(k.proba, BDB_HU), encoding='utf-8-sig') as f:
            m = re.search(r'--ts (\d{4}-\d\d-\d\d)', f.readline())
    except OSError:
        m = None
    if not m:
        raise Allj('a %s fejlécében nincs `--ts`' % BDB_HU)
    return m[1]


def _lep(k, leiras, lep, naplo):
    """A próbamásolat egy lépése; megállásnál Allj. `naplo`: a kiírandó megjegyzések."""
    g, fajta = k.proba, lep[0]
    if fajta == 'lanc':
        for x in LANCOK[lep[1]]['lepesek']:
            _lep(k, LANCOK[lep[1]], x, naplo)
        return
    if fajta == 'kod':
        kod, _, hiba = git_kod(g, 'merge', '-q', '--no-edit', lep[1])
        if kod:
            raise Allj('a kódág nem olvasztható be: %s %s' % (lep[1], hiba[:200]))
        naplo.append('kódág: %s@%s' % (lep[1], git(g, 'rev-parse', '--short', lep[1]).strip()))
    elif fajta in ('folt', 'folt_ha_van'):
        foltok = sorted(glob.glob(ut(glob.escape(g), leiras['mappa'] + '/' + lep[1])))
        if not foltok and fajta == 'folt':
            raise Allj('nincs ilyen folt: %s/%s' % (leiras['mappa'], lep[1]))
        for p in foltok:
            kod, _, hiba = git_kod(g, 'apply', '--whitespace=nowarn', p)
            if kod:
                raise Allj('a folt nem alkalmazható: %s: %s' % (os.path.basename(p), hiba[:200]))
            k.foltok.append(os.path.basename(p))
            ment(g, os.path.basename(p))
    elif fajta == 'thayer_jegyzek':
        fej = git(g, 'rev-parse', 'HEAD').strip()
        kod, ki = futtat(g, [BEOLVASZT, 'lenyomat', leiras['mappa'] + '/naplo.tsv', '--csere', leiras['mappa'] + '/' + lep[1],
                             '--alap', fej, '--gyoker', g])
        m = re.search(r'bajt=(\d+) sha1=(\S+) tilto_bajt=(\d+) tilto_sha1=(\S+)', ki)
        if kod or not m:
            raise Allj('a jegyzéksor lenyomata nem készült el: %s' % utolso(ki))
        kod, ki = futtat(g, ['-c', 'import sys; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "eszkozok/beolvaszto"); '
                                   'import atemelt; p = atemelt.THAYER_PROFIL; print("\\t".join((p.lanc, p.naplo, p.dontes, p.tilto)))'])
        p = ki.strip().split('\t')
        if kod or len(p) != 4:
            raise Allj('a jegyzék láncprofilja nem olvasható: %s' % utolso(ki))
        with open(ut(g, 'eszkozok/beolvaszto/atemelt_naplok.tsv'), 'ab') as f:
            f.write(('\t'.join([p[0], p[1], m[1], m[2], p[2], p[3], m[3], m[4], '-', '-', '-']) + '\n').encode('utf-8'))
        k.beiras_alap = fej
        naplo.append('FELTÉTEL: a 0 elutasított csak a próbamásolatba írt jegyzéksorral (`atemelt_naplok.tsv`) igaz; az ágon ez nincs meg')
        return                          # a jegyzéksor és a beírás egy commit
    elif fajta == 'beolvaszt':
        rel = leiras['mappa'] + '/' + lep[1]
        alap = getattr(k, 'beiras_alap', None) or git(g, 'rev-parse', 'HEAD').strip()
        kod, ki = futtat(g, [BEOLVASZT, 'beolvaszt', rel, '--lanc', lep[2], '--alap', alap, '--ir', '--gyoker', g])
        m = re.search(r'elutasított: (\d+)', ki)
        if m:
            k.elutasitott[rel] = int(m[1])
        if kod:
            raise Allj('%s: %s' % (rel, ' / '.join(x.strip() for x in ki.splitlines() if 'elutasít' in x or 'HIBA' in x)[:400] or utolso(ki)))
    elif fajta == 'parancs':
        argv = [x.format(proba=g, ts=_lista_ts(k, leiras) if '{ts}' in x else '', hu_ts=_hu_ts(k) if '{hu_ts}' in x else '')
                for x in lep[1]]
        hu = os.path.basename(argv[0]) == 'hu_illeszt.py'
        elotte = _olvas(ut(g, BDB_HU)) if hu else ''
        kod, ki = futtat(g, argv)
        if hu and not kod:
            k.hu_baj += hu_illeszt_baj(elotte, _olvas(ut(g, BDB_HU)), k.hu_irt)
        for n, x in enumerate(re.findall(r'elutasított: (\d+)', ki)):
            k.elutasitott['%s #%d' % (os.path.basename(argv[0]), n + 1)] = int(x)
        if kod:
            raise Allj('%s: kód %d: %s' % (argv[0], kod, utolso(ki)))
    else:
        raise Allj('ismeretlen lépés: %s' % fajta)
    ment(g, fajta)


def lista_a_naploban(k):
    """A beadott sorok, amelyek a lánc naplójában nem állnak; hibás vagy idegen láncú napló is hiba."""
    baj, db = [], 0
    k.naplok = []
    for fajl, lanc, fajta in k.leiras['listak']:
        rel = B + lanc + '/naplo.tsv'
        try:
            elo, _fej, sorok = tsv(ut(k.proba, rel))
        except ValueError as e:
            baj.append('%s: %s' % (rel, e))
            continue
        m = re.search(r'\| lanc=([^ |]+)', elo[0] if elo else '')
        if not (elo and elo[0].startswith(NAPLO_CIM)) and fajta != 'sorlista':
            baj.append('%s: nem beolvasztási napló' % rel)
            continue
        if fajta != 'sorlista' and (not m or m[1] != lanc) or any(r.get('lanc', lanc) != lanc for r in sorok):
            baj.append('%s: a napló lánca nem %s, hanem %s' % (rel, lanc, m[1] if m else '?'))
            continue
        k.naplok.append(rel)
        try:
            lista = tsv(ut(k.proba, k.rel(fajl)))[2]
        except ValueError as e:
            baj.append('%s: %s' % (fajl, e))
            continue
        halott = {r['vonatkozik'] for r in sorok if r['fajta'] == 'visszavonas'}
        if fajta == 'sorlista':         # a `sornaplo.py` a listasor azonosítóját a naplósor kulcsába írja (`…|lista_azon=…`)
            db += len(lista)
            van = collections.Counter((r['kulcs'].rpartition('lista_azon=')[2], r['tabla'], r['mezo'], r['regi'], r['uj']) for r in sorok
                                      if r['fajta'] == 'csere' and r['azon'] not in halott)
            baj += ['%s %s. sor nincs a naplóban: %s' % (fajl, r['_sor'], r['azon']) for r in lista
                    if van[r['azon'], r['tabla'], r['muvelet'], r['regi'], r['uj']] != 1]
            if sum(van.values()) != len(lista):
                baj.append('%s: %d élő sor a naplóban, %d a listában' % (rel, sum(van.values()), len(lista)))
            continue
        van = collections.Counter((r['tabla'], r['kulcs'], r['mezo'], r['regi'], r['uj']) for r in sorok
                                  if r['fajta'] == 'csere' and r['azon'] not in halott)
        for r in lista:
            t = (r['tabla'], r['kulcs'], r['mezo'], r['regi'], r['uj'])
            db += 1
            if van[t] < 1:
                baj.append('%s %s. sor nincs a naplóban: %s' % (fajl, r['_sor'], r['kulcs']))
            van[t] -= 1
    return baj, db


def tetel_masolat(k, beirt):
    """A próbamásolat felépítése; a `k.proba` csak sikernél használható (`k.hiba` üres)."""
    nev, megj = '2. próbamásolat, 0 elutasított sor', []
    k.foltok, k.elutasitott, k.hu_baj = [], {}, []
    k.hu_irt = irt_szakaszok(k, k.leiras)
    try:
        if not beirt:
            for lep in k.leiras['lepesek']:
                _lep(k, k.leiras, lep, megj)
    except Allj as e:
        k.hiba = 'a próbamásolat megállt: %s' % e
        return Tetel(nev, BUKOTT, '; '.join(megj), (str(e),))
    baj = ['%s: %d elutasított sor' % x for x in k.elutasitott.items() if x[1]]
    if not beirt and not k.elutasitott:
        baj.append('a beírás nem írta ki az elutasított sorok számát')
    b, db = lista_a_naploban(k)
    baj += b
    minden = {os.path.basename(p) for m in k.leiras['folt'] for p in glob.glob(ut(glob.escape(k.proba), k.rel(m)))}
    if k.leiras['folt'] and not minden:
        baj.append('nincs folt a mappában: %s' % ', '.join(k.leiras['folt']))
    if beirt:                           # a beírás commitjában a foltoknak is a fán kell lenniük
        baj += ['a folt nincs (vagy nem így van) a fán: %s' % p for p in sorted(minden)
                if git_kod(k.proba, 'apply', '-R', '--check', '--whitespace=nowarn', next(
                    x for m in k.leiras['folt'] for x in glob.glob(ut(glob.escape(k.proba), k.rel(m))) if os.path.basename(x) == p))[0]]
    sajat_foltos = any(x[0] in ('folt', 'folt_ha_van') for x in k.leiras['lepesek'])
    if not beirt and sajat_foltos:
        baj += ['a folt nincs a lépések közt, nem próbált: %s' % p for p in sorted(minden - set(k.foltok))]
    megj.append('beadott sor: %d, elutasított: %d, folt: %d' % (db, sum(k.elutasitott.values()), len(minden)))
    if not baj:
        k.hiba = ''
    else:
        k.hiba = 'a próbamásolat hibás (2. tétel)'
    return Tetel(nev, BUKOTT if baj else ATMENT, '; '.join(megj), tuple(baj))


# ---------------------------------------------------------------- 3. utómérés
def archivum_ut(gyoker):
    """A Sefaria-archívum mappája (`PARDES_TANU_BDB`, különben a tanújegyzék útja); None, ha nincs benne szócikkfájl."""
    mappa = os.environ.get('PARDES_TANU_BDB')
    if not mappa:
        try:
            with open(ut(gyoker, 'eszkozok/beolvaszto/tanuk.tsv'), encoding='utf-8') as f:
                sorok = [s.split('\t') for s in f.read().split('\n')]
        except OSError:
            return None
        mappa = next((s[4] for s in sorok if s[0] == 'SEFARIA_BDB' and len(s) > 4), '')
    if mappa and not os.path.isabs(mappa):
        mappa = os.path.join(gyoker, mappa)
    return mappa if mappa and glob.glob(os.path.join(glob.escape(mappa), '*.json')) else None


def tetel_utomeres(k, archivumos):
    nev = '3. utómérés, %s' % ('archívummal' if archivumos else '--archivum-nelkul')
    if not k.naplok:
        return Tetel(nev, NEM_MERHETO, 'a láncnak nincs beolvasztási naplója')
    argv = [BEOLVASZT, 'utomeres'] + k.naplok + ['--gyoker', k.proba]
    if archivumos:
        if not archivum_ut(k.proba):
            return Tetel(nev, NEM_MERHETO, 'nincs Sefaria-archívum (PARDES_TANU_BDB)')
        kod, ki = futtat(k.proba, argv)
    else:
        # meglévő archívumnál a kapcsoló hatástalan, ezért üres mappára mutatunk (a CI helyzete)
        with tempfile.TemporaryDirectory(dir=k.munka) as ures:
            kod, ki = futtat(k.proba, argv + ['--archivum-nelkul'], {'PARDES_TANU_BDB': ures})
    jo = kod == 0 and re.search(r'(?m)^RENDBEN', ki)
    return Tetel(nev, ATMENT if jo else BUKOTT, '%d napló; %s' % (len(k.naplok), 'RENDBEN' if jo else utolso(ki)))


# ---------------------------------------------------------------- 4. tesztek
def minden_teszt(gyoker):
    ki = []
    for g in ('eszkozok', 'naplok/BEOLVASZTAS'):
        ki += glob.glob(os.path.join(gyoker, *g.split('/'), '**', 'teszt_*.py'), recursive=True)
    return sorted(os.path.relpath(u, gyoker).replace('\\', '/') for u in ki if not u.endswith('_seged.py'))     # a segédmodul nem teszt


def tabla_toke(rel):
    t = os.path.splitext(os.path.basename(rel))[0]
    return 'Macula_heber' if t.startswith('Macula_heber') else t


def tesztek(gyoker, leiras, valtozott):
    """(a futtatandó tesztfájlok, a leírás 0 találatos mintái)."""
    ki, hianyzo = set(), []
    for minta in leiras['tesztek']:
        t = glob.glob(os.path.join(gyoker, *minta.split('/')))
        if not t:
            hianyzo.append(minta)
        ki |= {os.path.relpath(u, gyoker).replace('\\', '/') for u in t}
    mind = minden_teszt(gyoker)
    tablak = set(leiras['tablak']) | {f for f in valtozott if f.endswith('.tsv') and f.startswith(('adat/', 'konkordancia/'))}
    modulok = [f for f in valtozott if f.endswith('.py') and f.startswith(('eszkozok/', 'naplok/BEOLVASZTAS/'))
               and not os.path.basename(f).startswith(('teszt_', 'test_', '__'))]
    mintak = [re.compile(r'(?<![A-Za-z0-9_])%s(?![A-Za-z0-9_])' % re.escape(tabla_toke(t))) for t in tablak]
    mintak += [re.compile(r'(?<![A-Za-z0-9_])%s(?![A-Za-z0-9_])' % re.escape(os.path.basename(m))) for m in modulok]

    def olvas(t):
        with open(os.path.join(gyoker, *t.split('/')), encoding='utf-8', errors='replace') as f:
            return f.read()
    ki |= {t for t in mind if any(m.search(olvas(t)) for m in mintak)}
    ki |= set(push_elott.gyors_tesztek([f for f in valtozott if not f.startswith('naplok/')], mind, olvas))
    ki |= {f for f in valtozott if f in mind}
    return sorted(ki), hianyzo


def teszt_parancs(t, forras):
    if t.startswith('eszkozok/olvaso_szerver/'):
        return ['eszkozok/teszt_futtat.py', '--fajl', os.path.splitext(os.path.basename(t))[0]]
    if '__main__' in forras or 'TestCase' not in forras:
        return [t]                      # futtatható, vagy modulszintű állításokból álló szkript
    return ['-m', 'unittest', t]


def nem_futo_teszt(forras):
    """Miért nem bizonyít semmit egy 0 kóddal, `Ran N tests` nélkül lefutott tesztfájl; None, ha állít, és a tesztjeit hívja is."""
    fa = ast.parse(forras)
    if any(isinstance(x, ast.ClassDef) and any('TestCase' in ast.dump(b) for b in x.bases) for x in ast.walk(fa)):
        return 'TestCase-osztály van, de egy teszt sem futott'
    nevek = {x.id for x in ast.walk(fa) if isinstance(x, ast.Name)}
    if not nevek & {'globals', 'vars', 'dir', 'locals', 'getmembers'}:          # a neveket maga felsoroló futtató mindet eléri
        nem = [x.name for x in fa.body if isinstance(x, ast.FunctionDef) and x.name.startswith('test') and x.name not in nevek]
        if nem:
            return 'a tesztfüggvényt semmi nem hívja: ' + ', '.join(nem[:5])
    if not any(isinstance(x, (ast.Assert, ast.Raise)) or isinstance(x, ast.Attribute) and x.attr == 'exit' for x in ast.walk(fa)):
        return 'a szkript nem állít semmit'
    return None


NINCS_HIBASOR = 'nem bizonyított: a kimenetből nem nyerhető ki hibasor'
LEVAGOTT = 'nem bizonyított: a hibalista levágott'
FEJLEC_RX = re.compile(r'^(?:\[[^\]]*\]\s*)?(?:BUKÁS|BUKOTT|BUKIK|HIBA|HIBÁK|FAIL|ERROR|ELTÉRÉS)\s*:$')
LEVAGAS_RX = re.compile(r'(?:…|\.{3})\s*(?:és\s+)?(?:még|további)\s+\d+|\bés\s+(?:még|további)\s+\d+\b|,\s*pl\.\s*\[')
HIBASOR_RX = re.compile(r'^(?:\[[^\]]*\]\s*)?(?:[-*]\s+)?`?(?:BUKÁS|BUKOTT|BUKIK|HIBA|FAIL|ERROR|ELTÉRÉS|NEM OK|ÁLLJ)\b'
                        r'|(?:^|[:\s])(?:HIBA|BUKÁS|BUKOTT|FAIL)$')
KIVETEL_SOR_RX = re.compile(r'[A-Za-z_][A-Za-z0-9_.]*(?:Error|Exception|Exit|Allj)\b')


def hibasorok(ki):
    """A nem unittest alakú kimenet MINDEN hibasora, az ismétlődés darabszámával; a puszta fejléc („HIBA:”) helyett az alatta álló
    tételek, a kivétel sora a dobó forrássorral együtt (az üzenet nélküli `assert` ettől más)."""
    sorok, jelek = ki.splitlines(), []
    for i, s in enumerate(sorok):
        t = s.strip()
        if FEJLEC_RX.match(t):
            for x in sorok[i + 1:]:
                if not (x.strip() and (x[:1].isspace() or x.startswith(('- ', '* ')))):
                    break
                if not HIBASOR_RX.search(x.strip()):      # az önmagában is hibasor alakút a külső kör veszi fel
                    jelek.append('%s %s' % (t, x.strip()))
        elif HIBASOR_RX.search(t):
            jelek.append(t)
        elif s == s.lstrip() and KIVETEL_SOR_RX.match(t):
            hely = next((sorok[j + 1].strip() for j in range(i - 1, -1, -1) if sorok[j].startswith('  File "')), '')
            if hely or ':' in t:
                jelek.append('%s | %s' % (t, hely) if hely else t)
    return tuple(sorted(jelek))


def bukasjelek(ki):
    """A bukó tesztek neve és az utolsó hibasoruk, más alakú kimenetnél az összes hibasor: ez a kivétel pontos azonosítója."""
    jelek = []
    for r in re.split(r'(?m)^={20,}\s*$', ki)[1:]:
        r = re.split(r'(?m)^Ran \d+ test', r)[0]
        sorok = [s.strip() for s in r.splitlines() if s.strip() and not re.fullmatch(r'-{20,}', s.strip())]
        if sorok and re.match(r'(FAIL|ERROR): ', sorok[0]):
            hiba = next((s for s in reversed(sorok[1:]) if re.match(r'[A-Za-z_.]*(Error|Exception|Exit)\b', s)), sorok[-1])
            jelek.append('%s: %s' % (sorok[0], hiba[:200]))
    ki_jelek = tuple(sorted(jelek)) or hibasorok(ki) or (NINCS_HIBASOR,)
    return ki_jelek + ((LEVAGOTT,) if LEVAGAS_RX.search(ki) else ())


def nem_bizonyitott(jelek):
    return NINCS_HIBASOR in jelek or LEVAGOTT in jelek


def teszt_futas(gyoker, t):
    """(állapot, megjegyzés, hibajelek) egy tesztfájlra."""
    with open(ut(gyoker, t), encoding='utf-8', errors='replace') as f:
        forras = f.read()
    argv = teszt_parancs(t, forras)
    if t.startswith('eszkozok/lapgen/'):
        with LAPGEN_ZAR:
            kod, ki = futtat(gyoker, argv)
    else:
        kod, ki = futtat(gyoker, argv)
    ismert = re.findall(r'ISMERT HELYI bukás \([^)]*\): \S+ -- (.+)', ki)
    if ismert:                          # a `teszt_futtat.py` kódja ilyenkor 0; itt csak a név szerinti `KIVETELEK` enged el bukást
        return BUKOTT, 'ismert helyi bukás, kód %d' % kod, tuple(sorted('ismert helyi: ' + x.strip() for s in ismert for x in s.split(',')))
    if kod and not (kod == 5 and re.search(r'(?m)^NO TESTS RAN', ki)):       # a Python 3.12 óta az üres teszt kódja 5
        jelek = bukasjelek(ki)
        return BUKOTT, 'kód %d%s' % (kod, '; utolsó sor: ' + utolso(ki) if NINCS_HIBASOR in jelek else ''), jelek
    n = sum(int(x) for x in re.findall(r'\bRan (\d+) tests? in\b', ki))
    kihagyott = sum(int(x) for x in re.findall(r'\bskipped=(\d+)', ki))
    if re.search(r'\bRan \d+ tests? in\b', ki):
        if n - kihagyott < 1:
            return NEM_MERHETO, '%d teszt, ebből kihagyva %d: egy sem futott' % (n, kihagyott), ()
        return ATMENT, '%d teszt%s' % (n, ', KIHAGYVA %d' % kihagyott if kihagyott else ''), ()
    baj = nem_futo_teszt(forras)
    if baj:
        return NEM_MERHETO, baj, ()
    return ATMENT, 'szkript: %s' % utolso(ki)[:80], ()


def tetel_torolt_teszt(k):
    """Az alapon még meglévő, a végállapotból hiányzó (törölt, átnevezett, elvitt) tesztfájlok; megengedni csak név szerinti kivétel tudja."""
    t = [f for f in git(k.proba, 'diff', '--name-only', '--no-renames', '--diff-filter=D', k.alap, 'HEAD').splitlines()
         if os.path.basename(f).startswith('teszt_') and f.endswith('.py')]
    return Tetel('4. törölt tesztek', BUKOTT if t else ATMENT, '', tuple('az alap óta eltűnt teszt: ' + f for f in t))


def alap_teszt(k, t):
    """Ugyanez a teszt az alap fáján (egyszer fut); None, ha ott nincs ilyen fájl."""
    if t not in k.alap_tesztek:
        k.alap_tesztek[t] = teszt_futas(k.elotte(), t) if os.path.isfile(ut(k.elotte(), t)) else None
    return k.alap_tesztek[t]


def tetel_teszt(k, t):
    """A bukás mellé kiírja, hogy az alapon is ugyanez bukik-e: ez csak tájékoztat, felmenteni a név szerinti kivétel tud."""
    allapot, megj, jelek = teszt_futas(k.proba, t)
    if allapot == BUKOTT:
        a = alap_teszt(k, t)
        if a is not None and a[0] == BUKOTT and nem_bizonyitott(jelek + a[2]):
            megj += '; az alappal való azonosság nem bizonyított'
        else:
            megj += '; az alapon ' + ('nincs ilyen teszt' if a is None else 'pontosan ugyanez bukik' if a[0] == BUKOTT and sorted(a[2]) == sorted(jelek)
                                      else 'más bukik' if a[0] == BUKOTT else a[0])
    return Tetel('4. teszt: ' + t, allapot, megj, jelek)


# ---------------------------------------------------------------- 5. olvasói összevetés
def olvaso_ertekel(kod, ki):
    """(állapot, megjegyzés, jelek) az összevető kimenetéből: a kiírt szám, a besorolatlan sor és a kilépési kód együtt."""
    jelek = tuple(s.strip() for s in ki.splitlines() if re.match(r'\s*(romlott|megjelenítési hiba): ', s))
    m = re.findall(r'roml(?:ott|ó) hely: ([^;\n]*)', ki)
    szamok = re.findall(r'\d+', m[-1]) if m else []
    if not szamok:
        return NEM_MERHETO, 'nincs „romlott hely” szám: ' + utolso(ki), jelek
    n = sum(map(int, szamok))
    nyers = sum(int(x) for x in re.findall(r'besorolás nélkül: (\d+)', ki))
    vizsgalt = [int(x) for x in re.findall(r'\bvizsgált\b[^\d\n]*(\d+)', ki)]
    if not vizsgalt:
        return NEM_MERHETO, 'az összevető nem írja ki, hány helyet vizsgált', jelek
    if not all(vizsgalt):               # egy üres réteg is nem mért réteg
        return NEM_MERHETO, '0 vizsgált hely%s' % (' (%d rétegből %d)' % (len(vizsgalt), vizsgalt.count(0)) if len(vizsgalt) > 1 else ''), jelek
    megj = 'romlott hely: %d%s%s' % (n, ', besorolatlan: %d' % nyers if nyers else '', ', kód %d' % kod if kod else '')
    return ATMENT if n == 0 and nyers == 0 and kod == 0 else BUKOTT, megj, jelek


def tetel_olvaso(k, osszevet, sorszam):
    if osszevet == 'BDB':
        nev = '5. olvasói összevetés: beépített BDB'
        argv = [os.path.abspath(__file__), '--bdb-olvaso', '--elotte', k.elotte(), '--utana', k.proba]
    else:
        nev = '5. olvasói összevetés: ' + osszevet[0]
        if not os.path.isfile(ut(k.proba, osszevet[0])):
            return Tetel(nev, NEM_MERHETO, 'nincs ilyen fájl a szál ágán')
        ki_mappa = os.path.join(k.munka, 'olvaso_%d' % sorszam)
        os.makedirs(ki_mappa, exist_ok=True)
        argv = [x.format(elotte=k.elotte() if '{elotte}' in x else '', proba=k.proba, alap=k.alap, ki=ki_mappa) for x in osszevet]
    kod, ki = futtat(k.proba, argv)
    return Tetel(nev, *olvaso_ertekel(kod, ki))


def osszevet_modul(gyoker):
    spec = importlib.util.spec_from_file_location('bdb_osszevet', ut(gyoker, B + 'bdb_pr/megjelenites/osszevet.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _resz_romlas(o, strong, regi, uj, hiv, tanu):
    """Egy bekezdés romlásai az `osszevet.py` mércéjével."""
    ki = []
    a, b = collections.Counter(o.runs(regi)), collections.Counter(o.runs(uj))
    if any(tanu(f) for f in (a - b).elements()) and any(not tanu(f) for f in (b - a).elements()):
        ki.append('tanúsított héber alak helyett tanúsítatlan')
    ra, rb = hiv.refs(regi), hiv.refs(uj)
    jo_el = [q for q in (ra - rb).elements() if hiv.jo(strong, q)]
    jo_uj = [q for q in (rb - ra).elements() if hiv.jo(strong, q)]
    if len(jo_el) > len(jo_uj):
        ki.append('elveszett hivatkozás: %d' % (len(jo_el) - len(jo_uj)))
    if uj.count('[…]') > regi.count('[…]'):
        ki.append('több […]')
    return ki


def romlas_parok(o, strong, regi, uj, hiv, tanu):
    """Egy szócikk romlásai nyelvenként és bekezdésenként: az egyik helyen elveszett hivatkozást másik hely nem fedi el.
    `regi`, `uj`: {nyelv: szöveg}, vagy None, ha az olvasó nem ad blokkot. -> [(nyelv, jelzés, régi bekezdés, új bekezdés)];
    az eltűnt blokknál a nyelv „-”, a régi bekezdés a teljes régi szöveg."""
    if regi == uj or regi is None:
        return []
    if uj is None:
        return [('-', 'a blokk eltűnt', '\n'.join(regi[n] for n in sorted(regi)), '')]
    ki = []
    for nyelv in sorted(set(regi) | set(uj)):
        a = [s for s in regi.get(nyelv, '').split('\n') if s.strip()]
        b = [s for s in uj.get(nyelv, '').split('\n') if s.strip()]
        for muv, i, j, m, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if muv == 'equal':
                continue
            parok = list(zip(a[i:j], b[m:n])) if j - i == n - m else [('\n'.join(a[i:j]), '\n'.join(b[m:n]))]
            for x, y in parok:
                ki += [(nyelv, r, x, y) for r in _resz_romlas(o, strong, x, y, hiv, tanu)]
    return ki


def romlas_szoveg(parok):
    """A `romlas_parok` jelzései a kiírt alakjukban."""
    return [j if nyelv == '-' else '%s: %s' % (nyelv, j) for nyelv, j, _x, _y in parok]


def romlas(o, strong, regi, uj, hiv, tanu):
    """A `romlas_parok` jelzései, szövegpár nélkül."""
    return romlas_szoveg(romlas_parok(o, strong, regi, uj, hiv, tanu))


def jelzes_ujjlenyomat(strong, nyelv, jelzes, regi, uj):
    """Egy jelzés lenyomata a két bekezdéssel együtt: ha a szövegpárban bármi más vész el, a jelzés új."""
    return hashlib.sha1('\0'.join((strong, nyelv, jelzes, regi, uj)).encode('utf-8')).hexdigest()[:16]


NINCS_BLOKK = 'az olvasó erre a szóra nem ad blokkot'       # `azonossag/meres.py`: csak ez a „nincs adat”, minden más hiba


def bdb_kinyer(gyoker, meres_mappa):
    """{strong: {nyelv: szöveg} | None (nincs blokk) | {'kivetel': üzenet}} a `gyoker` fa MINDEN BDB-szócikkére, a saját
    megjelenítőjével. Szűkítés nincs: a címke, a versjelentés és a közös kód változása így nem maradhat ki."""
    sys.path.insert(0, meres_mappa)
    import meres
    fa = meres.Fa(gyoker)
    ki = {}
    for s in sorted({r['strong'] for r in fa.tabla('adat/bdb_szakaszok.tsv')}):
        r = fa.olvaso('BDB', s)
        if 'h' in r:
            ki[s] = None if r['h'] == NINCS_BLOKK and not r.get('kivetel') else {'kivetel': r['h']}
        else:
            ki[s] = {n: r[n] for n in ('hu', 'en', 'teljes') if r.get(n)}
    return ki


def bdb_itelet(regi, uj, romlott):
    """(a kiírandó sorok, romlott hely, megjelenítési hiba) a két kinyerésből; `romlott`: (strong, regi, uj) -> okok."""
    sorok, n, hiba, elter, ures = [], 0, 0, 0, 0
    for s in sorted(set(regi) | set(uj)):
        a, b = regi.get(s), uj.get(s)
        ures += a is None and b is None         # egyik fán sincs blokkja: nem vizsgált szócikk
        kiv = [(nev, x['kivetel']) for nev, x in (('előtte', a), ('utána', b)) if x and 'kivetel' in x]
        if kiv:
            hiba += 1
            sorok.append('megjelenítési hiba: %s: %s' % (s, '; '.join('%s: %s' % x for x in kiv)))
            continue
        elter += a != b
        okok = romlott(s, a, b)
        if okok:
            n += 1
            sorok.append('romlott: %s: %s' % (s, '; '.join(okok)))
    return sorok + ['vizsgált szócikk: %d, blokk nélkül: %d, eltérő: %d, megjelenítési hiba: %d' % (len(set(regi) | set(uj)) - ures, ures, elter, hiba),
                    'romlott hely: %d' % n], n, hiba


def bdb_olvaso(elotte, utana, jelzesek=None):
    """`jelzesek`: ide írja JSON-ban a jelzéseket tételesen (strong, nyelv, jelzes, ujjlenyomat, regi, uj)."""
    fak = []
    with tempfile.TemporaryDirectory() as d:
        for i, g in enumerate((elotte, utana)):
            cel = os.path.join(d, '%d.json' % i)
            r = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), '--kinyer', os.path.abspath(g), '--ki', cel],
                               env=dict(os.environ, PYTHONIOENCODING='utf-8'))
            if r.returncode:
                print('HIBA: a kinyerés elbukott: %s' % g)
                return 2
            with open(cel, encoding='utf-8') as f:
                fak.append(json.load(f))
    o = osszevet_modul(utana)
    if archivum_ut(utana):
        os.environ['PARDES_TANU_BDB'] = archivum_ut(utana)     # az `osszevet.py` csak a környezetből olvassa
    se = o.sefaria()
    versek = o.tahot()
    tb = '|'.join(''.join(o.mss(w[1]).replace('|', '') for w in ws) for ws in versek.values())
    hiv = o.Hivatkozas(versek)
    memo = {}

    def tanu(x):
        if x not in memo:
            memo[x] = x in se or x in tb
        return memo[x]
    tetelek = []

    def romlott(s, a, b):
        parok = romlas_parok(o, s, a, b, hiv, tanu)
        tetelek.extend(dict(strong=s, nyelv=ny, jelzes=j, ujjlenyomat=jelzes_ujjlenyomat(s, ny, j, x, y), regi=x, uj=y) for ny, j, x, y in parok)
        return romlas_szoveg(parok)
    sorok, n, hiba = bdb_itelet(fak[0], fak[1], romlott)
    if jelzesek:
        with open(jelzesek, 'w', encoding='utf-8') as f:
            json.dump(tetelek, f, ensure_ascii=False)
    print('\n'.join(sorok))
    return 1 if n or hiba else 0


# ---------------------------------------------------------------- 6–7. négy szám, minőségőr
def negy_belso(gyoker, lanc):
    """Belső mód a próbamásolat saját eszközeivel: a négy szám és a minőségőr külön ítélettel (a `--negy-szam` egy kódot ad)."""
    sys.path.insert(0, ut(gyoker, 'eszkozok/azonossag'))
    import teszt_azonossag as T
    sm = getattr(T, 'sormero', None)      # a gyűjtőágon még nincs sormero.py
    if sm and sm.illik(gyoker, lanc):     # sorművelet-láncok (lxx, lxx_hid, karoli_kh), mint a `teszt_azonossag.negy_szam`-ban
        jo, sorok = sm.negy_szam(gyoker, lanc)
    else:
        jo, sorok = T.naplo.negy_szam(gyoker, lanc, lambda f: T.mero(gyoker, f), None, None, T.alap_mero)
    print('\n'.join(sorok))
    print('NÉGY SZÁM: %s' % ('OK' if jo else 'SÉRÜL'), flush=True)
    m_jo, uzenet = T.minosegor(lanc, gyoker)
    print(uzenet)
    print('MINŐSÉG: %s' % ('OK' if m_jo else 'SÉRÜL'))
    return 0


def negy_ertekel(kod, ki):
    """A két tétel (állapot, megjegyzés, jelek) párja; ítéletsor nélkül NEM MÉRHETŐ."""
    elso, _, masodik = ki.partition('NÉGY SZÁM: ')
    szamok = [s.strip() for s in elso.splitlines() if re.search(r'\d+/\d+', s)]
    m = re.search(r'(?m)^MINŐSÉG: (\S+)', ki)
    if kod or masodik[:2] not in ('OK', 'SÉ'):
        negy = (NEM_MERHETO, utolso(ki), ())
    elif masodik.startswith('OK') and szamok:
        negy = (ATMENT, '; '.join(szamok[:4]), ())
    else:
        negy = (BUKOTT, '; '.join(szamok[:4]), tuple(s.strip() for s in elso.splitlines() if s.strip() and s.strip() not in szamok[:4]))
    if kod or not m or 'MINŐSÉGŐR: ' not in masodik:
        minoseg = (NEM_MERHETO, 'nincs minőségőr-eredmény: ' + utolso(ki), ())
    else:
        jelek = tuple(s.strip() for s in masodik.splitlines() if re.match(r'\s*M\d.*HIBA', s))
        minoseg = (ATMENT, '', ()) if m[1] == 'OK' and 'MINŐSÉGŐR: OK' in masodik and not jelek else (BUKOTT, '; '.join(jelek), jelek)
    return negy, minoseg


def tetel_negy(k, lanc):
    kod, ki = futtat(k.proba, [os.path.abspath(__file__), '--negy-belso', lanc, '--gyoker', k.proba])
    negy, minoseg = negy_ertekel(kod, ki)
    return [Tetel('6. négy szám: ' + lanc, *negy), Tetel('7. minőségőr: ' + lanc, *minoseg)]


# ---------------------------------------------------------------- 8–9. a négy lap, nyitott kérdés
def lapszavak(gyoker):
    """{strong: [lap]} a négy lap saját szavaira (gerinc és perem), a lapgenerátor függvényeivel."""
    sys.path.insert(0, ut(gyoker, 'eszkozok'))
    import ellenoriz as E
    import general as G
    import lexikon_general as LG
    _, sorok = G.tsv_beolvas(ut(gyoker, 'adat/elofordulasok.tsv'))
    idk = G.elofordulasok_id_szerint(sorok)
    ki = collections.defaultdict(list)
    for m in LAPOK:
        tok = LG.motivum_strong_tokenek(idk.get(m, []))
        for t in sorted(set(tok) | set(LG.rokon_szavak_strongok(idk.get(m, []), tok))):
            if m not in ki[E._strong_padded(t)]:
                ki[E._strong_padded(t)].append(m)
    return {str(x): v for x, v in ki.items()}


def nyitott_sorok(k):
    """A szál nyitott listájának sorai egységes alakban: strong, szakasz, regi, uj, ok, nyelv."""
    fajl, fajta = k.leiras['nyitott']
    _elo, fej, sorok = tsv(ut(k.proba, k.rel(fajl)))
    if 'strong' not in fej or 'ok' not in fej:
        raise ValueError('%s: nincs `strong` vagy `ok` oszlop' % fajl)
    if fajta == 'allapot':
        sorok = [r for r in sorok if r['allapot'] == 'nyitott']
    return [dict(r, szakasz=re.sub(r'^sz', '', r.get('szakasz') or r.get('sorszam') or '')) for r in sorok]


def tetel_negy_lap(k):
    nev = '8. a négy lap nyitott helyei (D98)'
    fajl = k.leiras['negy_lap']
    try:
        elo, fej, sorok = tsv(ut(k.proba, k.rel(fajl)))
        nyitott = nyitott_sorok(k)
    except ValueError as e:
        return Tetel(nev, NEM_MERHETO, 'nincs olvasható névsor: %s: %s' % (fajl, e))
    if not {'lap', 'strong', 'szakasz', 'ok'} <= set(fej):
        return Tetel(nev, NEM_MERHETO, '%s: a `lap`, `strong`, `szakasz`, `ok` oszlop kell' % fajl)
    baj = [] if elo else ['%s: nincs proveniencia-fejléc' % fajl]
    baj += ['%s %s. sor: hiányzó lap, szó vagy ok' % (fajl, r['_sor']) for r in sorok if not (r['lap'] and r['strong'] and r['ok'])]
    kod, ki = futtat(k.proba, [os.path.abspath(__file__), '--lapszavak', '--gyoker', k.proba])
    try:
        szavak = json.loads(ki.strip().splitlines()[-1]) if kod == 0 else {}
    except (ValueError, IndexError):
        szavak = {}
    ures = [m for m in LAPOK if not any(m in v for v in szavak.values())]
    if ures:
        return Tetel(nev, NEM_MERHETO, 'a lapok szólistája nem készült el (%s): %s' % (', '.join(ures), utolso(ki)))
    van = {(r['strong'], re.sub(r'^(?:hu |en )?(?:sz)?', '', r['szakasz'])) for r in sorok}       # a hely szó és szakasz együtt („hu sz4” = 4)
    baj += ['%s sz%s (%s): nyitott hely a lap saját szaván, de nincs a %s névsorában' % (r['strong'], r['szakasz'], ', '.join(szavak[r['strong']]), fajl)
            for r in nyitott if r['strong'] in szavak and (r['strong'], r['szakasz']) not in van]
    return Tetel(nev, BUKOTT if baj else ATMENT, 'név szerint: %d hely; a lapok saját szava: %d; nyitott sor összesen: %d'
                 % (len(sorok), len(szavak), len(nyitott)), tuple(dict.fromkeys(baj)))


KERDES_RX = re.compile(r'⛔|\bKÉRDÉS\b|^#+.*\b[Kk]érdés(ek)?\b|\bdöntendő\b|\bdöntést kér\b|\bdöntésre vár\b|^\W*[Nn]yitott kérdés\W*:', re.M)
NINCS_KERDES_RX = re.compile(r'(?im)^[^\w\n]*nyitott kérdés[^\w\n]*:[^\w\n]*(?:0|nincs)[^\w\n]*$')       # a sor csak ennyi


def tetel_kerdes(k):
    """A jelentésnek ki kell mondania („Nyitott kérdés: nincs”), és kérdésjelölés nem maradhat benne."""
    nev, jelek, kimondva = '9. nincs nyitott kérdés', [], False
    for fajl in k.leiras['jelentes']:
        try:
            with open(ut(k.proba, k.rel(fajl)), encoding='utf-8') as f:
                szoveg = f.read()
        except OSError:
            return Tetel(nev, NEM_MERHETO, 'nincs jelentés: %s' % fajl)
        kimondva |= bool(NINCS_KERDES_RX.search(szoveg))
        jelek += ['%s:%d: %s' % (fajl, n, s.strip()[:160]) for n, s in enumerate(szoveg.split('\n'), 1)
                  if KERDES_RX.search(s) and not NINCS_KERDES_RX.search(s)]
    if not kimondva:
        jelek.append('egyik jelentés sem mondja ki: „Nyitott kérdés: nincs”')
    return Tetel(nev, BUKOTT if jelek else ATMENT, '', tuple(jelek))


# ---------------------------------------------------------------- 10–11. közös listaszűrő (a két ellenőri kör ismétlődő hibái)
HB, GR, LA = 'א-ת\u0591-\u05c7\ufb1d-\ufb4f', '\u0370-\u03ff\u1f00-\u1fff', 'A-Za-zÀ-ɏ'
HIV_RX = re.compile(r'(?<![\d:])(\d{1,3}):(\d{1,3})((?:\s?(?:[,–-])\s?\d{1,3}(?![\d:]))*)')
VEG = str.maketrans('ךםןףץ', 'כמנפצ')
SZOTAR_SZAKASZ = {'Thayer': 'adat/thayer_szakaszok.tsv', 'BDB': 'adat/bdb_szakaszok.tsv'}
FORDITASOK, BDB_HU = 'adat/forditasok.tsv', 'adat/bdb_szakasz_hu.tsv'
LXX_KONYV = {'Bölcs': 'Wisdom of Solomon', 'Wis': 'Wisdom of Solomon', 'Sirák': 'Sirach', 'Bar': 'Baruch', 'Tób': 'Tobit', 'Jud': 'Judith',
             '1Mak': '1 Maccabees', '2Mak': '2 Maccabees', '3Mak': '3 Maccabees', '4Mak': '4 Maccabees'}
# a könyvnevek szótárbeli alakjai és csonkjai, amelyek a normalizáló táblában nem állnak
KONYV_ALAK = {'Én': 'song ct cant', 'Préd': 'eccl ec', 'Mik': 'micah mi', 'Zak': 'zech ze', 'Sof': 'zeph', 'Péld': 'prov', '1Krón': '1chr 1ch', '2Krón': '2chr 2ch',
              '1Kir': '1kin 1kings 1k', '2Kir': '2kin 2kings 2k', '1Sám': '1sam 1s', '2Sám': '2sam 2s', 'Bír': 'judg ju', 'Józs': 'josh jos', '2Móz': 'exod ex',
              '5Móz': 'deut dt', 'Ámós': 'amos am', 'Jóel': 'joel jo', 'Jón': 'jonah jon', 'Ézs': 'isaiah is', 'Abd': 'obad ob', 'Ez': 'ezek ez', 'Zsolt': 'psalm ps',
              '1Móz': 'gn', '3Móz': 'lv', '4Móz': 'nu', 'Ruth': 'ruth ru', 'Eszt': 'esth', 'Neh': 'ne', 'Jer': 'je', 'Hós': 'hosea ho', 'Mal': 'ma', 'Dán': 'dn'}
NEM_CSONK = {'a', 'az', 'e', 'és', 'i', 'in', 'is', 'o', 'as', 'at', 'on', 'so', 'of', 'pl'}     # „is”: angol ige is; a többi kötő- vagy elöljárószó
GEPI_OK_RX = re.compile(r'ELÁRVULT|nem található|Traceback|KeyError|jelöltek közt nincs')
LATIN_CIM_RX = re.compile(r'\b(?:Quaest|Index|Indic|Lex|Lexic|Observ|Observat|Opusc|Comm|Comment|Commentt|Animadv|Disput|Dissert|Vindic|Proleg|Prolegom|Schol|Gramm|'
                          r'Graec|graec|graecit|Thes|Thesaur|Spicil|Exercit|Epist|Specim|Synon|Emendat|Anecd|Bibl|Hist|Vit|Fragm|ad|sub)\.?(?:\s+[a-z]+\.?){0,2}\s*$')


def commit_szoveg(gyoker, ref, rel):
    r = subprocess.run(['git', '-C', gyoker, 'show', '%s:%s' % (ref, rel)], capture_output=True)
    if r.returncode:
        raise ValueError('nem olvasható: %s:%s' % (ref[:9], rel))
    return r.stdout.decode('utf-8-sig')


class TablaOlvaso:
    """Egy TSV cellái kulcsoszlopok szerint; `ref` nélkül a fa mai állapota, különben a commité."""

    def __init__(self, gyoker, rel, ref=None):
        if ref:
            szoveg = commit_szoveg(gyoker, ref, rel)
        else:
            with open(ut(gyoker, rel), encoding='utf-8-sig', newline='') as f:
                szoveg = f.read()
        sorok = [s.rstrip('\r') for s in szoveg.split('\n')]
        sorok = [s for s in sorok if s and not (s.startswith('#') and '\t' not in s)]
        self.fej = sorok[0].split('\t')
        self.sorok = [s.split('\t') for s in sorok[1:]]
        self.i = {o: n for n, o in enumerate(self.fej)}
        self._index = {}

    def mind(self, **kulcs):
        o = tuple(sorted(kulcs))
        if o not in self._index:
            d, hely = collections.defaultdict(list), [self.i[x] for x in o]
            for s in self.sorok:
                d[tuple(s[h] if h < len(s) else '' for h in hely)].append(s)
            self._index[o] = d
        return self._index[o].get(tuple(kulcs[x] for x in o), [])

    def cella(self, sor, mezo):
        return sor[self.i[mezo]] if self.i[mezo] < len(sor) else ''


class Vegallapot:
    """A próbamásolat végállapota a szűrőnek: a lista által írt cellák előtte és utána, és az angol–magyar párok."""

    def __init__(self, gyoker, ref, listak, mert_ref=None, mappa=''):
        """`listak`: [(a lista neve, [sor-dict])] a beolvasztó csere-alakjában; `ref`: az alap; `mert_ref`, `mappa`: a vizsgált commit és
        a lánc mappája, ahonnan a `merve:` mérési táblák olvasandók."""
        self.mert_ref, self.mappa, self._meresek = mert_ref, mappa, {}
        self.gy, self.ref, self._t, self._tanu, self._mt = gyoker, ref, {}, None, None
        self.sorok = [dict(r, _lista=nev) for nev, l in listak for r in l]
        self.cellak = {}                                        # (tábla, kulcs, mező) -> (előtte, utána)
        for r in self.sorok:
            k = (r['tabla'], r['kulcs'], r['mezo'])
            if k not in self.cellak:
                self.cellak[k] = (self._cella(k, ref), self._cella(k, None))
        self.konyvek = self._konyvek()

    def tabla(self, rel, ref=None):
        if (rel, ref) not in self._t:
            self._t[rel, ref] = TablaOlvaso(self.gy, rel, ref)
        return self._t[rel, ref]

    def _cella(self, k, ref):
        t = self.tabla(k[0], ref)
        s = t.mind(**dict(x.split('=', 1) for x in k[1].split('|')))
        if len(s) != 1:
            raise ValueError('%s: a kulcs %d sorra illik: %s' % (k[0], len(s), k[1]))
        return t.cella(s[0], k[2])

    def _konyvek(self):
        """{kisbetűs, szóköz nélküli alak: magyar rövidítés}"""
        t, ki = self.tabla('konkordancia/Konyv_normalizalo_tabla.tsv'), {}
        for s in t.sorok:
            hu = t.cella(s, 'Magyar rövidítés')
            for x in [hu, t.cella(s, 'STEPBible-rövidítés')] + t.cella(s, 'Forrás-alakok').split(',') + KONYV_ALAK.get(hu, '').split():
                if x.strip():
                    ki.setdefault(re.sub(r'[\s.]', '', x).lower(), hu)
        ki.update({x.lower(): x for x in LXX_KONYV})
        return ki

    def konyv(self, szoveg):
        """A hivatkozás előtti szövegben az utolsó könyvnév magyar rövidítése; '' , ha nincs."""
        for m in reversed(list(re.finditer(r'((?:[1-5]\s?)?[A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóöőúüű]{1,11})\.?\s+(?=\d)', szoveg))):
            if self.konyvek.get(re.sub(r'\s', '', m[1]).lower()):
                return self.konyvek[re.sub(r'\s', '', m[1]).lower()]
        return ''

    def tanu(self):
        """{igehely: a versben álló Strong-számok} a TAGNT, a TAHOT és az LXX_OS bibliai kánonon kívüli könyveiből."""
        if self._tanu is None:
            d = collections.defaultdict(set)
            for rel in ('konkordancia/TAGNT_kivonat.tsv', 'konkordancia/TAHOT_kivonat.tsv'):
                t = self.tabla(rel)
                for s in t.sorok:
                    d[t.cella(s, 'Igehely')] |= {'%s%04d' % (a, int(n)) for a, n in re.findall(r'([GH])0*(\d+)', t.cella(s, 'Strong-szám'))}
            vissza = {v: k for k, v in reversed(list(LXX_KONYV.items()))}
            for u in glob.glob(ut(glob.escape(self.gy), 'konkordancia/LXX_OS/*.tsv')):
                if os.path.basename(u).startswith('karoli_'):
                    continue
                t = TablaOlvaso(self.gy, 'konkordancia/LXX_OS/' + os.path.basename(u))
                if 'igehely_lxx' not in t.i:
                    continue
                for s in t.sorok:
                    k, _, cv = t.cella(s, 'igehely_lxx').rpartition(' ')
                    if k in vissza and t.cella(s, 'strong').isdigit():
                        d['%s %s' % (vissza[k], cv)].add('G%04d' % int(t.cella(s, 'strong')))
            self._tanu = d
        return self._tanu

    def szamai(self, hely):
        """Egy „Jer 9:12” alakú hely (fejezet, vers) számai a Károli és a héber számozásban is."""
        if self._mt is None:
            self._mt, t = collections.defaultdict(set), self.tabla('konkordancia/Karoli_versmegfeleltetes.tsv')
            for s in t.sorok:
                kar, mt = t.cella(s, 'igehely_karoli'), t.cella(s, 'igehely_mt')
                if re.fullmatch(r'\d+:\d+', mt):
                    konyv = kar.rpartition(' ')[0]
                    self._mt[kar] |= hivatkozasok(mt)
                    self._mt['%s %s' % (konyv, mt)] |= hivatkozasok(kar.rpartition(' ')[2])
        return hivatkozasok(hely) | self._mt.get(hely, set())

    def meres_baja(self, r, kereses):
        """A `nem_keresheto: merve: <tsv>#<sorkulcs>` hivatkozás hibája, vagy None: a tábla a vizsgált commitban áll, a sorkulcs egyszer
        szerepel, a mért csere pontosan a listasoré, és az eredmény `hibas`."""
        m = re.fullmatch(r'nem_keresheto: *merve: *(\S+\.tsv)#(.+)', kereses.strip())
        if not m:
            return 'nincs mérési táblára mutató hivatkozás (`merve: <tsv>#<sorkulcs>`)'
        rel, kulcs = m.groups()
        if not self.mert_ref or not self.mappa or '..' in rel.split('/') or not rel.startswith(self.mappa + '/'):
            return 'a mérési tábla nem a lánc mappájában áll: ' + rel
        if rel not in self._meresek:
            d = collections.defaultdict(list)
            try:
                sorok = [s.rstrip('\r').split('\t') for s in commit_szoveg(self.gy, self.mert_ref, rel).split('\n') if s.strip() and not s.startswith('#')]
                for s in sorok[1:]:
                    d[dict(zip(sorok[0], s)).get('sorkulcs', '')].append(dict(zip(sorok[0], s)))
            except (ValueError, IndexError):
                d = None
            self._meresek[rel] = d
        if self._meresek[rel] is None:
            return 'a mérési tábla nem áll a vizsgált commitban: ' + rel
        t = self._meresek[rel].get(kulcs, [])
        if len(t) != 1:
            return 'a sorkulcs %d-szer áll a mérési táblában' % len(t)
        t = t[0]
        elter = [o for o in ('tabla', 'kulcs', 'mezo', 'regi', 'uj') if t.get(o) != r[o]]
        if elter:
            return 'a mért sor nem ez a csere, eltér: ' + ', '.join(elter)
        if t.get('eredmeny') != 'hibas':
            return 'a mérés eredménye nem `hibas`, hanem `%s`' % t.get('eredmeny', '')
        if len(t.get('mit_mert', '').split()) < 3 or not re.match(r'scope=.*forras=.*ts=', t.get('proveniencia', '')):
            return 'a mérési sorból hiányzik, mit mért, vagy a proveniencia'
        return None

    def par(self, k):
        """(szótár, strong, szakasz, angol mai, magyar mai) egy szakaszcellához; None, ha nem szakasz."""
        m = dict(x.split('=', 1) for x in k[1].split('|'))
        szotar = m.get('szotar') or next((s for s, t in SZOTAR_SZAKASZ.items() if t == k[0]), 'BDB' if k[0] == BDB_HU else '')
        n = m.get('sorszam') or re.sub(r'^sz', '', m.get('jelentes_szam', ''))
        if szotar not in SZOTAR_SZAKASZ or not n.isdigit():
            return None
        t = self.tabla(SZOTAR_SZAKASZ[szotar])
        a = t.mind(strong=m['strong'], sorszam=n)
        f = self.tabla(FORDITASOK)
        h = [s for st in dict.fromkeys((m['strong'], m['strong'][0] + str(int(m['strong'][1:])))) for s in
             f.mind(szotar=szotar, strong=st, jelentes_szam='sz' + n, mezo='forditas_hu')]
        return (szotar, m['strong'], n, ' '.join(x for x in (t.cella(a[0], 'jel'), t.cella(a[0], 'szoveg')) if x) if a else '',
                f.cella(h[0], 'forditas_hu') if h else '')


def hely_nev(k):
    m = dict(x.split('=', 1) for x in k[1].split('|') if '=' in x)
    nyelv = 'en' if k[0] in SZOTAR_SZAKASZ.values() else 'hu' if k[0] in (FORDITASOK, BDB_HU) else os.path.basename(k[0])
    return '%s/%s %s' % (m.get('strong') or k[1], re.sub(r'^sz', '', m.get('sorszam') or m.get('jelentes_szam') or ''), nyelv)


def hivatkozasok(szoveg):
    """A szövegben álló (fejezet, vers) párok, a felsorolások és tartományok kibontva."""
    ki = set()
    for m in HIV_RX.finditer(szoveg):
        f, v = int(m[1]), int(m[2])
        ki.add((f, v))
        for jel, x in re.findall(r'([,–-])\s?(\d{1,3})', m[3]):
            ki |= {(f, y) for y in (range(v, int(x) + 1) if jel != ',' and v < int(x) < v + 60 else [int(x)])}
            v = int(x)
    return ki


def vaz(s):
    """Héber mássalhangzóváz vagy ékezet nélküli görög szó."""
    s = unicodedata.normalize('NFD', unicodedata.normalize('NFKC', s))
    return ''.join(c for c in s.translate(VEG).lower() if 'א' <= c <= 'ת' or 'α' <= c <= 'ω').replace('ς', 'σ')


def szavai(s):
    return [x for x in (vaz(w) for w in re.split(r'[\s־,;.()\[\]]+', s)) if x]


def rokon(a, b):
    """Két szóváz lehet-e ugyanaz a szó (a teljes és a hiányos írás, a toldalék nem számít)."""
    a, b = (re.sub('[וי]', '', x) or x for x in (a, b))
    return a in b or b in a


# Egy szűrő: Vegallapot, a nyitott lista sorai, a lánc neve -> (biztos hibák, gyanúk, megjegyzés). A gyanú géppel el nem dönthető.
def szuro_tartomany(v, _nyitott, _lanc):
    """K5/1: zárójeles második számból („3:12 (13)”: más számozás) tartomány („3:12–13”)."""
    biztos, gyanu, uj_db = [], [], 0
    rx = re.compile(r'(?<![\d:])(\d{1,3}):(\d{1,3})\s?[–-]\s?(\d{1,3})(?![\d:])')
    for k, (elott, utan) in v.cellak.items():
        regi = collections.Counter(m.groups() for m in rx.finditer(elott))
        for m in rx.finditer(utan):
            if regi[m.groups()] > 0:
                regi[m.groups()] -= 1
                continue
            uj_db += 1
            f, a, b = m.groups()
            if not re.search(r'(?<![\d:])%s:%s\s*[(\[]\s*(?:(?:[1-5]\s?)?[^\W\d]{1,12}\.?\s+)?(?:%s:)?%s(?![\d:])' % (f, a, f, b), elott):
                continue
            konyv, strong = v.konyv(utan[:m.start()] + ' 1'), hely_nev(k).split('/')[0]
            strong = strong[0] + strong[1:].zfill(4)
            versek = [v.tanu().get('%s %s:%s' % (konyv, f, x)) for x in (a, b)]
            nev = '%s: „%s” (%s): a régi alakban a %s zárójeles, eltérő számozású szám' % (hely_nev(k), m[0], konyv or 'ismeretlen könyv', b)
            if None in versek:
                gyanu.append(nev + '; tanú nem dönt')
            elif not all(strong in x for x in versek):
                biztos.append(nev + '; a címszó nem áll mindkét versben')
    return biztos, gyanu, 'új tartomány: %d' % uj_db


def hivatkozas_kornyezet(v, bal, jobb):
    """A „[…]” szomszédja hivatkozás-e: közvetlenül előtte vagy utána könyvnév, vagy fejezet:vers áll."""
    bal = re.sub(r'(?:\[…\]|[\s;,>().])+$', '', re.sub(r'\([^()]{0,60}\)\s*[,;]?\s*$', '', bal))
    jobb = re.sub(r'^(?:\[…\]|[\s;,>().])+', '', re.sub(r'^\s*[,;]?\s*\([^()]{0,60}\)', '', jobb))
    if re.search(r'\d{1,3}:\d{1,3}[\d,\s–-]*f{0,2}$', bal[-24:]) or re.match(r'(?:(?:[1-5]\s?)?[^\W\d]{1,12}\.?\s+)?\d{1,3}:\d{1,3}', jobb):
        return True
    m = re.search(r'((?:[1-5]\s?)?[^\W\d]{2,12})\.?$', bal)
    return bool(m and re.sub(r'\s', '', m[1]).lower() in v.konyvek and m[1][:1].upper() == m[1][:1])


def szuro_mondat(v, nyitott, lanc):
    """K5/2: a szócikk végi mondat („… kiesett egy igehely”) csak ott igaz, ahol a jel hivatkozások között áll."""
    gyanu, db = [], 0
    if lanc not in MONDATOS_LANCOK:
        uj = sum(b.count('[…]') > a.count('[…]') for a, b in v.cellak.values())
        return [], [], 'a lánc nem ír igehely-mondatot; új „[…]” jelű cella: %d' % uj
    nyitva = {(r['strong'], r['szakasz']) for r in nyitott if '[…]' in r.get('uj', '')}
    for k, (elott, utan) in v.cellak.items():
        if k[0] not in (FORDITASOK, BDB_HU) or utan.count('[…]') <= elott.count('[…]'):
            continue                                            # a mondat a magyar szócikk végén áll
        for m in re.finditer(re.escape('[…]'), utan):
            db += 1
            if not hivatkozas_kornyezet(v, utan[max(0, m.start() - 90):m.start()], utan[m.end():m.end() + 90]):
                h = hely_nev(k)
                if tuple(h.split(' ')[0].split('/')) not in nyitva:
                    gyanu.append('%s: „%s”: a jel környezete nem hivatkozás' % (h, utan[max(0, m.start() - 40):m.end() + 25]))
    return [], gyanu, 'megnézett jel: %d' % db


def szuro_osszetapadt(v, _nyitott, _lanc):
    """K5/3: ahol az angol szakaszban a görög vagy héber szó mellett szóköz áll, a magyar pár ne írja egybe; és a lista írta cellában a
    görög–héber futam ne tapadjon latin betűhöz."""
    biztos, gyanu, latott = [], [], set()
    idegen = re.compile('[%s%s]' % (HB, GR))
    # a tapadás helye a latin betűs szó és az iránya: ha a lista csak a másik írású szót cseréli, a hely régi
    tapad = re.compile('(?<=[{i}])(?P<utan>[{l}]{{2,}})|(?P<elott>[{l}]+)(?=[{i}])'.format(i=HB + GR, l=LA))

    def helyek(szoveg):
        return [(m, (m.lastgroup, m[0])) for m in tapad.finditer(szoveg)]
    for k, (elott, utan) in v.cellak.items():
        p = v.par(k)
        if p and p[:3] not in latott:
            latott.add(p[:3])
            angol, magyar = p[3], p[4]
            szavak = angol.split()
            for a, b in zip(szavak, szavak[1:]):
                a, b = a.strip('.,;:()[]<>'), b.strip('.,;:()[]<>')
                if a and b and idegen.search(a[-1]) and idegen.search(b) and a + b in magyar and a + ' ' + b not in magyar and a + b not in angol:
                    biztos.append('%s/%s hu: „%s” az angolban külön: „%s %s”' % (p[1], p[2], a + b, a, b))
        regi = collections.Counter(h for _m, h in helyek(elott))
        for m, h in helyek(utan):
            uj = regi[h] < 1
            regi[h] -= 1
            resz = utan[max(0, m.start() - 12):m.end() + 12]
            (biztos if uj else gyanu).append('%s: „%s”: %s összetapadt írások' % (hely_nev(k), resz, 'a lista írta' if uj else 'már előtte is'))
    return biztos, gyanu, 'megnézett szakaszpár: %d' % len(latott)


def szuro_hash(v, _nyitott, _lanc):
    """K5/4: a végállapot minden szakaszos fordítássorának `forras_hash`-e a mai angol szakaszé, akár írta a lánc, akár nem."""
    biztos, db = [], 0
    szotarak = {s for s, t in SZOTAR_SZAKASZ.items() if any(k[0] == t or k[0] == FORDITASOK and 'szotar=' + s in k[1] or k[0] == BDB_HU and s == 'BDB'
                                                              for k in v.cellak)}
    if not szotarak:
        return [], [], 'a lista nem ír szakaszt'
    f = v.tabla(FORDITASOK)
    regi_f = {tuple(s[f.i[o]] for o in ('szotar', 'strong', 'entry_id', 'jelentes_szam')): f.cella(s, 'forras_hash') for s in v.tabla(FORDITASOK, v.ref).sorok
              if len(s) == len(f.fej) and f.cella(s, 'mezo') == 'forditas_hu'}

    def sha(t, strong, n):
        s = t.mind(strong=strong, sorszam=n)
        return hashlib.sha1(' '.join(x for x in (t.cella(s[0], 'jel'), t.cella(s[0], 'szoveg')) if x).encode('utf-8')).hexdigest() if len(s) == 1 else None
    for s in f.sorok:
        szotar, n = f.cella(s, 'szotar'), f.cella(s, 'jelentes_szam')
        if szotar not in szotarak or f.cella(s, 'mezo') != 'forditas_hu' or not re.fullmatch(r'sz\d+', n):
            continue
        strong = f.cella(s, 'strong')
        strong = strong[0] + strong[1:].zfill(4)
        mai = sha(v.tabla(SZOTAR_SZAKASZ[szotar]), strong, n[2:])
        if mai is None:
            continue
        db += 1
        if f.cella(s, 'forras_hash') != mai:
            regen = regi_f.get(tuple(f.cella(s, o) for o in ('szotar', 'strong', 'entry_id', 'jelentes_szam')))
            elotte = regen == sha(v.tabla(SZOTAR_SZAKASZ[szotar], v.ref), strong, n[2:])
            biztos.append('%s %s/%s: elavult forras_hash (%s)' % (szotar, strong, n[2:], 'a lista után lett az' if elotte else 'már a lista előtt'))
    return biztos, [], 'megnézett fordítássor: %d; a lista után lett elavult: %d' % (db, sum('a lista után' in x for x in biztos))


def szuro_proba(v, _nyitott, _lanc):
    """K5/5: a „hibás” ítélet mögött lefutott próba áll (nem héber cserénél a szál megnyitott mérési táblája, `Vegallapot.meres_baja`), és a héber alak próbája a cella végső hivatkozásán futott."""
    biztos, gyanu, db, mert = [], [], 0, 0
    for r in v.sorok:
        x = r.get('regi_proba', '').split('::')
        if len(x) < 3:
            continue
        db += 1
        nev = '%s %s. sor, %s' % (r['_lista'], r['_sor'], hely_nev((r['tabla'], r['kulcs'], r['mezo'])))
        if x[0] == 'hibas' and x[2].startswith('nem_keresheto'):
            baj = v.meres_baja(r, x[2])
            if baj:
                biztos.append('%s: „hibas” ítélet lefutott próba nélkül (%s): %s' % (nev, x[2][:70], baj))
            else:
                mert += 1
        elif x[2] == 'gepi':
            helyek = set().union(*(v.szamai(h.strip()) for h in x[1].split(';')))
            if helyek and not helyek & hivatkozasok(v.cellak[r['tabla'], r['kulcs'], r['mezo']][1]):
                gyanu.append('%s: a próba helye (%s) nem áll a cella végső szövegében' % (nev, x[1]))
    return biztos, gyanu, 'megnézett próba: %d, mérési táblával igazolt: %d' % (db, mert)


KETTOZOTT_RX = re.compile(r'(?<![^\W\d_])((?:(?<![\d:])[1-5]\s?)?[^\W\d_]{1,8})\.?\s+((?:[1-5]\s?)?[A-ZÁÉÍÓÖŐÚÜŰ][^\W\d_]{0,11})\.?\s+\d{1,3}:\d{1,3}')


def kettozottek(v, szoveg):
    """[(csonk, könyvnév, környezet)]: a hivatkozás könyvneve előtt ugyanannak a könyvnek a csonkja vagy neve áll."""
    ki = []
    for m in KETTOZOTT_RX.finditer(szoveg):
        cs, k = (re.sub(r'\s', '', x).lower() for x in m.groups())
        konyv = v.konyvek.get(k)
        if not konyv or cs in NEM_CSONK or len(cs) < 2:
            continue
        nevek = [n for n, h in v.konyvek.items() if h == konyv]
        szam = cs[:1] if cs[:1].isdigit() else ''
        if any(n.startswith(cs) for n in nevek) or szam and any(n.startswith(szam) and set(cs[1:]) <= set(n[1:]) for n in nevek):
            ki.append((m[1], m[2], m[0]))
    return ki


def szuro_kettozott(v, _nyitott, _lanc):
    """K5/6: az új könyvnév előtt nem maradhat a régi csonk („Jer Jer 8:2”)."""
    biztos, gyanu = [], []
    for k, (elott, utan) in v.cellak.items():
        regi = collections.Counter(kettozottek(v, elott))
        for x in kettozottek(v, utan):
            if regi[x] > 0:
                regi[x] -= 1
                gyanu.append('%s: „%s”: már a lista előtt is kettőzött' % (hely_nev(k), x[2]))
            else:
                biztos.append('%s: „%s”: kettőzött könyvnév' % (hely_nev(k), x[2]))
    return biztos, gyanu, 'megnézett cella: %d' % len(v.cellak)


# Döntés szerint név szerint nyitott helyek, amelyeknek a nyitott listán állniuk kell (forrás: ELLENOR_KI23_5.md 2. tétele, a KI23_5_dontesek alapján);
# a `/` utáni szám a `nyitott.tsv` `sorszam`-a, vagyis szakaszszám, nem a `bdb_vers_jelentes` hivatkozás-sorszáma
NYITOTT_KELL = {'bdb_igehely': ('H4671/2', 'H8382/4', 'H3190/', 'H6213/15', 'H1931/13', 'H4758/5')}
MONDATOS_LANCOK = ('thayer',)       # a szócikk végén: „A […] helyen a forrásszövegből kiesett egy igehely.” (D84)


def szuro_nyitott(v, nyitott, lanc):
    """K5/7: a nyitott sor cellájában ma a régi alak áll, az oka tartalmi, és minden döntés szerint nyitott hely rajta van."""
    biztos, gyanu, van = [], [], set()
    irt = {(k[0], hely_nev(k).split(' ')[0]) for k in v.cellak}
    for r in nyitott:
        hely = '%s/%s' % (r['strong'], r['szakasz'])
        van |= {hely, r['strong'] + '/'}
        if not r['ok'].strip() or r['ok'].strip() == '-':
            biztos.append('%s: nyitott sor ok nélkül' % hely)
        elif GEPI_OK_RX.search(r['ok']):
            biztos.append('%s: gépi üzenet az ok helyén: %s' % (hely, r['ok'][:80]))
        if not r.get('regi') or not r['szakasz'].isdigit() or r['regi'] == r.get('uj'):
            continue
        szotar = 'Thayer' if r['strong'].startswith('G') else 'BDB'
        rel = SZOTAR_SZAKASZ[szotar]
        p = v.par((rel, 'strong=%s|sorszam=%s' % (r['strong'], r['szakasz']), 'szoveg'))
        szovegek = [x for x, nyelv in zip(p[3:], ('angol', 'magyar')) if r.get('nyelv', '') in ('', '-', nyelv, {'angol': 'en', 'magyar': 'hu'}[nyelv], 'hu+en')]
        sz = [unicodedata.normalize('NFD', x) for x in szovegek if x]
        regi, uj = (unicodedata.normalize('NFD', r.get(o, '')) for o in ('regi', 'uj'))
        if sz and not any(regi in x for x in sz):
            if uj and any(uj in x for x in sz):
                biztos.append('%s: rendezett, mégis nyitott: a cellában már a „%s” áll' % (hely, r['uj'][:60]))
            else:
                gyanu.append('%s: a régi alak nem áll a cellában: „%s”%s' % (hely, r['regi'][:60], ' (a lista írta a szakaszt)' if (rel, hely) in irt else ''))
    biztos += ['%s: döntés szerint nyitott, de nincs a listán' % x for x in NYITOTT_KELL.get(lanc, ()) if x not in van]
    return biztos, gyanu, 'nyitott sor: %d' % len(nyitott)


def szuro_tanuidezet(v, _nyitott, _lanc):
    """Gyanúlista: a tanúidézet egyetlen betű, más szó, a sorrendet nem mutató egy szó, vagy nem írja ki az új számot."""
    gyanu, db = [], 0
    for r in v.sorok:
        tetelek = [t.split('::', 3) for t in r['tanuk'].split(' ;; ')]
        tetelek = [t for t in tetelek if len(t) == 4 and t[0] not in ('THAYER', 'ATEMELT', 'ALAKI')]
        if not tetelek:
            continue
        db += 1
        regi, uj = szavai(r['regi']), szavai(r['uj'])
        igazol = [t for t in tetelek if t[2] == 'igazol']
        baj = []
        if (regi or uj) and regi != uj and not igazol:
            baj.append('egy tanú sem igazol')
        for t in tetelek:
            jeltelen = re.sub(r'(?<!\w)ψ(?!\w)', ' ', t[3])                # „ψ 3:5”: a Zsoltárok BDB-jele, nem görög szó
            q, rovid = szavai(jeltelen), {vaz(x) for x in re.findall(r'[%s]+(?=׳)' % HB, jeltelen)}     # „פ׳”: a szócikk szavának rövidítése
            if q and sum(map(len, q)) == 1 and not rovid and not re.search(r'[%s\d]' % LA, jeltelen):    # „ב loc. Gn 30:38” teljes idézet
                baj.append('egybetűs idézet: %s %s „%s”' % (t[0], t[1], t[3]))
            elif q and (regi or uj) and regi != uj and not any(
                    a in rovid and (b.startswith(a) or a.startswith(b)) or min(len(a), len(b)) > 1 and rokon(a, b) for a in q for b in set(regi + uj)):
                baj.append('más szó: %s %s „%s”' % (t[0], t[1], t[3][:40]))
        if len(uj) > 1 and sorted(regi) == sorted(uj) and regi != uj and igazol and not any(len(szavai(t[3])) > 1 for t in igazol):
            baj.append('a sorrendet egyetlen szó idézete nem igazolja')
        if r['ok'] == 'igehely':
            for t in tetelek:
                # a fejezet az idézet előtt is állhat („v 22”), a versszámnak benne kell lennie
                hianyzik = {h[1] for h in hivatkozasok(r['uj']) - hivatkozasok(r['regi'])} - {int(x) for x in re.findall(r'\d+', t[3])}
                if t[0] == 'SEFARIA_BDB' and hianyzik:
                    baj.append('az idézetben nincs benne: %s: „%s”' % (', '.join(map(str, sorted(hianyzik))), t[3][:40]))
        if baj:
            gyanu.append('%s %s. sor, %s: %s' % (r['_lista'], r['_sor'], hely_nev((r['tabla'], r['kulcs'], r['mezo'])), '; '.join(baj)))
    return [], gyanu, 'megnézett tanús sor: %d' % db


def szuro_latin_cim(v, _nyitott, _lanc):
    """Gyanúlista: névalak-magyarítás latin műcím vagy rövidítés mellett („Quaest. Lucian” → „Quaest. Lukianosz”)."""
    gyanu, db = [], 0
    for r in v.sorok:
        if not re.fullmatch(r'[%s .\'’-]+' % LA, r['regi']) or not re.fullmatch(r'[%s .\'’-]+' % LA, r['uj']) or r['tabla'] not in (FORDITASOK, BDB_HU):
            continue
        db += 1
        utan = v.cellak[r['tabla'], r['kulcs'], r['mezo']][1]
        for m in re.finditer(r'(?<!\w)%s(?!\w)' % re.escape(r['uj']), utan):
            if LATIN_CIM_RX.search(utan[max(0, m.start() - 40):m.start()]):
                gyanu.append('%s %s. sor, %s: „%s” → „%s”: „%s”' % (r['_lista'], r['_sor'], hely_nev((r['tabla'], r['kulcs'], r['mezo'])), r['regi'], r['uj'],
                                                            utan[max(0, m.start() - 30):m.end() + 10]))
                break
    return [], gyanu, 'megnézett névcsere: %d' % db


SZUROK = (('10. szűrő: hamis tartomány', szuro_tartomany), ('10. szűrő: hamis „kiesett igehely” mondat', szuro_mondat),
          ('10. szűrő: összetapadt szavak', szuro_osszetapadt), ('10. szűrő: elavult forras_hash', szuro_hash),
          ('10. szűrő: próba nélküli „hibas”', szuro_proba), ('10. szűrő: kettőzött könyvnév', szuro_kettozott),
          ('10. szűrő: a nyitott lista valódisága', szuro_nyitott), ('11. gyanúlista: tanúidézet', szuro_tanuidezet),
          ('11. gyanúlista: latin műcím magyarítása', szuro_latin_cim))
ATNEZETT = 'zarolista_atnezett.tsv'     # a szál mappájában: szuro, azon, itelet (jo), indok, atnezte; soronként egy átnézett gyanú


def gyanu_azon(nev, szoveg):
    return hashlib.sha1((nev + '|' + szoveg).encode('utf-8')).hexdigest()[:12]


def szuro_tetelek(v, nyitott, lanc, atnezett=()):
    """A szűrők tételei. Biztos hiba: BUKOTT. Gyanú: GYANÚ, név szerint, azonosítóval; csak a szál átnézett-listájának indokolt sora
    zárja le. A lista nem használt sora is hiba (elavult vagy téves átnézés)."""
    ki, jo, baj = [], {}, []
    for r in atnezett:
        if r['itelet'] != 'jo' or len(r['indok'].split()) < 3 or not r['atnezte'].strip():
            baj.append('%s: hiányos átnézés (jo ítélet, legalább háromszavas indok és név kell)' % r['azon'])
        else:
            jo[r['azon']] = r
    for nev, f in SZUROK:
        try:
            biztos, gyanu, megj = f(v, nyitott, lanc)
        except Exception as e:                      # egy szűrő hibája ne vigye el a többit; átmenés nem lehet belőle
            ki.append(Tetel(nev, NEM_MERHETO, '%s: %s' % (type(e).__name__, str(e)[:200])))
            continue
        nyers = [(gyanu_azon(nev, g), g) for g in dict.fromkeys(gyanu)]
        elo = [(a, g) for a, g in nyers if jo.pop(a, None) is None]
        jelek = ['hiba: ' + b for b in dict.fromkeys(biztos)] + ['gyanú [%s]: %s' % x for x in elo]
        megj += '; biztos hiba: %d, gyanú: %d, átnézve: %d' % (len(set(biztos)), len(elo), len(nyers) - len(elo))
        ki.append(Tetel(nev, BUKOTT if biztos else GYANU if elo else ATMENT, megj, tuple(jelek)))
    baj += ['%s: az átnézett gyanú ma nem áll fenn' % a for a in jo]
    if baj:
        ki.append(Tetel('11. átnézett gyanúk listája', BUKOTT, '', tuple(baj)))
    return ki


def tetel_szuro(k):
    listak = [(f, tsv(ut(k.proba, k.rel(f)))[2]) for f, _l, fajta in k.leiras['listak'] if fajta != 'sorlista']
    atnezett = tsv(ut(k.proba, k.rel(ATNEZETT)))[2] if os.path.exists(ut(k.proba, k.rel(ATNEZETT))) else []
    return szuro_tetelek(Vegallapot(k.proba, k.alap, listak, k.ref, k.leiras['mappa']), nyitott_sorok(k), k.lanc, atnezett)


# ---------------------------------------------------------------- 12. kapu
def tetel_kapu(k, nelkul, pr_cim):
    """A próbamásolat beírt, foltozott, commitolt állapotát méri. A gyors kapu ír a fába (`helyorzo_atiras.py --ir`,
    `generalt_nezetek.py --ir`), ezért saját klónban fut."""
    nev = '12. gyors kapu'
    if nelkul:
        return Tetel(nev, KIHAGYVA, '--kapu-nelkul')
    if k.hiba:
        return Tetel(nev, NEM_MERHETO, 'a beírt állapot nincs meg: ' + k.hiba)
    g = klon(k.proba, git(k.proba, 'rev-parse', 'HEAD').strip(), os.path.join(k.munka, 'kapu'))
    kod, ki = futtat(g, ['eszkozok/push_elott.py', '--gyors'] + (['--pr-cim', pr_cim] if pr_cim else []))
    if 'nincs mit futtatni' in ki:
        return Tetel(nev, NEM_MERHETO, 'a kapu nem futott: ' + utolso(ki))
    if kod in (2, 3, 4):
        return Tetel(nev, NEM_MERHETO, 'kód %d: %s' % (kod, utolso(ki)))
    return Tetel(nev, ATMENT if kod == 0 else BUKOTT, '' if kod == 0 else 'kód %d' % kod,
                 () if kod == 0 else tuple(s.strip() for s in ki.splitlines() if s.startswith('HIBA')) or (utolso(ki),))


# ---------------------------------------------------------------- kivételek, összesítő
def kivetelek_alkalmazasa(k, tetelek, kivetelek=None, teljes=False):
    """A név szerint várt bukások; más hibajelre, az alapon nem bukó tesztre vagy zöld tételre a kivétel nem áll. `teljes`: minden tétel
    futott, tehát a nem létező tételre szóló (elárvult) kivétel is hiba."""
    ki = {t.nev: t for t in tetelek}
    baj = []
    for lanc, nev, jelek, indok in KIVETELEK if kivetelek is None else kivetelek:
        if lanc != k.lanc:
            continue
        if nev not in ki:
            if teljes:
                baj.append('%s: elárvult kivétel, ilyen tétel nem futott' % nev)
            continue
        t = ki[nev]
        if t.allapot != BUKOTT or sorted(t.jelek) != sorted(jelek):
            baj.append('%s: a kivétel nem illik a mai eredményre (%s)' % (nev, t.allapot))
            continue
        if nev.startswith('4. teszt: '):
            a = alap_teszt(k, nev[len('4. teszt: '):])
            if a is None or a[0] != BUKOTT or sorted(a[2]) != sorted(jelek) or nem_bizonyitott(jelek):
                baj.append('%s: az alapon nem ugyanez bukik, a bukás a szálé' % nev)
                continue
        ki[nev] = t._replace(allapot=KIVETEL, megj='várt bukás: ' + indok)
    if baj:
        ki['0. kivétellista'] = Tetel('0. kivétellista', BUKOTT, '', tuple(baj))
    return list(ki.values())


# ezek nélkül nincs ÁTMENT, akkor sem, ha a futás hibából kihagyta őket (a név eleje)
KOTELEZO = ('0. tiszta fa', '0. a gyűjtőág friss feje', '0. a foltok a gyűjtőág mai fején', '1. csere-lista', '2. próbamásolat', '3. utómérés, archívummal', '3. utómérés, --archivum-nelkul',
            '4. teszt: ', '5. olvasói összevetés', '6. négy szám', '7. minőségőr', '8. a négy lap', '9. nincs nyitott kérdés',
            '10. szűrő: ', '11. gyanúlista: ', '12. gyors kapu')


def vegeredmeny(tetelek, reszleges=False):
    allapotok = {t.allapot for t in tetelek}
    if not tetelek or allapotok - {ATMENT, KIVETEL, KIHAGYVA}:
        return BUKOTT
    if reszleges or KIHAGYVA in allapotok:
        return 'RÉSZLEGES'
    return ATMENT


def hianyzo_tetelek(tetelek):
    return [Tetel(n, NEM_MERHETO, 'a kötelező tétel nem futott') for n in KOTELEZO if not any(t.nev.startswith(n) for t in tetelek)]


def biztosan(nev, f, *args):
    """Mindig tétellista; a kivétel nem átmenés."""
    try:
        t = f(*args)
        t = t if isinstance(t, list) else [t]
    except (Exception, SystemExit) as e:
        return [Tetel(nev, NEM_MERHETO, '%s: %s' % (type(e).__name__, str(e)[:300]))]
    for x in t:                         # a hosszú futás követhető legyen; az ítélet a végén, rendezve áll
        print('... %s: %s' % (x.nev, x.allapot), file=sys.stderr, flush=True)
    return t


def masolat_feladatok(k):
    """[(név, függvény, argumentumok)] a kész próbamásolaton; egymással párhuzamosan futhatnak, a másolatot nem írják."""
    valtozott = [f for f in git(k.proba, 'diff', '--name-only', k.alap, 'HEAD').splitlines() if os.path.isfile(ut(k.proba, f))]
    futok, hianyzo = tesztek(k.proba, k.leiras, valtozott)
    ki = [('3. utómérés, archívummal', tetel_utomeres, k, True), ('3. utómérés, --archivum-nelkul', tetel_utomeres, k, False)]
    ki += [('4. törölt tesztek', tetel_torolt_teszt, k)]
    ki += [('4. teszt: ' + t, tetel_teszt, k, t) for t in futok]
    ki += [('4. teszt: ' + m, Tetel, '4. teszt: ' + m, NEM_MERHETO, 'a lánc leírásában áll, de nincs ilyen fájl ezen az ágon') for m in hianyzo]
    ki += [('5. olvasói összevetés: %s' % (o if o == 'BDB' else o[0]), tetel_olvaso, k, o, i) for i, o in enumerate(k.leiras['olvaso'])]
    ki += [('6. négy szám: ' + x, tetel_negy, k, x) for x in k.leiras['negy_szam']]
    ki += [('8. a négy lap nyitott helyei (D98)', tetel_negy_lap, k), ('9. nincs nyitott kérdés', tetel_kerdes, k),
           ('10. szűrő', tetel_szuro, k)]
    return ki


def futas(k, ref_adott=False, csak=(), kapu_nelkul=False, pr_cim=''):
    """A teljes menet; -> tétellista. A gyors kapu utoljára, külön klónban."""
    def kell(nev):
        return not csak or any(nev.startswith(c) for c in csak)
    beirt = all(git_kod(k.repo, 'cat-file', '-e', '%s:%s%s/naplo.tsv' % (k.ref, B, l))[0] == 0 for _f, l, _t in k.leiras['listak'])
    k.proba = klon(k.repo, k.ref, os.path.join(k.munka, 'proba'))
    tetelek = biztosan('0. tiszta fa, érintetlen táblák', tetel_fa, k, ref_adott, beirt)
    tetelek += biztosan('0. a gyűjtőág friss feje', tetel_gyujto, k)
    tetelek += biztosan('0. a foltok a gyűjtőág mai fején', tetel_mai_fej, k, beirt)
    tetelek += biztosan('1. csere-lista', tetel_lista, k, k.proba, beirt)
    tetelek += biztosan('2. próbamásolat, 0 elutasított sor', tetel_masolat, k, beirt)
    if any(x[0] == 'parancs' and x[1][0].endswith('hu_illeszt.py') for x, _l in folt_lepesek(k.leiras, ('parancs',))) and not beirt:
        tetelek.append(Tetel('2. hu_illeszt: a BDB-tábla csak a lista szakaszain változhat', NEM_MERHETO, k.hiba) if k.hiba else
                       Tetel('2. hu_illeszt: a BDB-tábla csak a lista szakaszain változhat', BUKOTT if k.hu_baj else ATMENT, '',
                             tuple(k.hu_baj)))
    if k.hiba:
        tetelek += [Tetel(n, NEM_MERHETO, k.hiba) for n in KOTELEZO[5:-1]]
    else:
        elotte = git(k.proba, 'status', '--porcelain', '-uno')
        feladatok = [f for f in masolat_feladatok(k) if kell(f[0]) or f[0].startswith('6.') and kell('7.') or f[0].startswith('10.') and kell('11.')]
        with concurrent.futures.ThreadPoolExecutor(SZALAK) as tar:
            for j in [tar.submit(biztosan, f[0], f[1], *f[2:]) for f in feladatok]:
                tetelek += j.result()
        utana = git(k.proba, 'status', '--porcelain', '-uno')
        if elotte != utana:
            tetelek.append(Tetel('2. a próbamásolat a mérés alatt megváltozott', BUKOTT, '', tuple(utana.splitlines())))
    if kell('12. gyors kapu'):
        tetelek += biztosan('12. gyors kapu', tetel_kapu, k, kapu_nelkul, pr_cim)
    tetelek = kivetelek_alkalmazasa(k, tetelek, teljes=not csak and not k.hiba)
    if not csak:
        tetelek += hianyzo_tetelek(tetelek)
    return [t for t in tetelek if kell(t.nev) or t.nev[:2] in ('0.', '1.', '2.')]


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('lanc', nargs='?')
    ap.add_argument('--gyoker', default=ROOT)
    ap.add_argument('--ref')
    ap.add_argument('--alap')
    ap.add_argument('--csak', default='')
    ap.add_argument('--kapu-nelkul', action='store_true')
    ap.add_argument('--pr-cim', default='')
    ap.add_argument('--munka')
    ap.add_argument('--helyi', action='store_true')
    ap.add_argument('--lista', action='store_true')
    for x in ('--bdb-olvaso', '--lapszavak'):
        ap.add_argument(x, action='store_true', help=argparse.SUPPRESS)
    for x in ('--elotte', '--utana', '--jelzesek', '--kinyer', '--ki', '--negy-belso'):
        ap.add_argument(x, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if a.kinyer:
        kimenet, sys.stdout = sys.stdout, sys.stderr
        ki = bdb_kinyer(a.kinyer, os.path.join(a.kinyer, 'eszkozok', 'azonossag'))
        sys.stdout = kimenet
        with open(a.ki, 'w', encoding='utf-8') as f:
            json.dump(ki, f, ensure_ascii=False)
        return 0
    if a.bdb_olvaso:
        return bdb_olvaso(a.elotte, a.utana, a.jelzesek)
    if a.negy_belso:
        return negy_belso(os.path.abspath(a.gyoker), a.negy_belso)
    if a.lapszavak:
        ki = lapszavak(os.path.abspath(a.gyoker))
        print(json.dumps(ki, ensure_ascii=False))
        return 0
    if a.lanc not in LANCOK:
        ap.error('a lánc: %s' % ', '.join(LANCOK))
    leiras = LANCOK[a.lanc]
    if a.lista:
        for n in KOTELEZO:
            print('  ' + n)
        return 0
    if helyben_megall(a.helyi):
        print(VPS_UZENET)
        return 2
    repo = os.path.abspath(a.gyoker)
    munka = os.path.abspath(a.munka) if a.munka else tempfile.mkdtemp(prefix='zarolista_')
    try:
        ref = git(repo, 'rev-parse', '--verify', (a.ref or 'HEAD') + '^{commit}').strip()
        alap = git(repo, 'rev-parse', '--verify', a.alap + '^{commit}').strip() if a.alap else git(repo, 'merge-base', GYUJTO, ref).strip()
        if alap == ref:
            raise Allj('az alap és a mért commit ugyanaz (%s): önmagával összevetve minden zöld lenne; add meg a beírás előtti commitot: --alap' % ref[:9])
        benne = [l for _f, l, _t in leiras['listak'] if git_kod(repo, 'cat-file', '-e', '%s:%s%s/naplo.tsv' % (alap, B, l))[0] == 0]
        if benne:
            raise Allj('a beírás naplója már az alapban (%s) áll: %s; add meg a beírás előtti commitot: --alap' % (alap[:9], ', '.join(benne)))
        if a.munka and os.path.isdir(munka) and os.listdir(munka):
            raise Allj('a --munka mappa nem üres: %s' % munka)
        os.makedirs(munka, exist_ok=True)
        os.makedirs(os.path.join(munka, 'tmp'), exist_ok=True)      # a tesztek ideiglenes fájljai a klónok meghajtóján, és velük törlődnek
        for x in ('TMP', 'TEMP', 'TMPDIR'):
            os.environ[x] = os.path.join(munka, 'tmp')
        print('zárólista: lánc=%s | ref=%s | alap=%s' % (a.lanc, ref[:9], alap[:9]), flush=True)
        csak = tuple(x.strip() for x in a.csak.split(',') if x.strip())
        if archivum_ut(repo):           # a klónok gyerekfolyamatai is ezt lássák (a jegyzékbeli út a repóhoz képest is állhat)
            os.environ['PARDES_TANU_BDB'] = archivum_ut(repo)
        k = Kor(repo, a.lanc, leiras, ref, alap, munka)
        tetelek = futas(k, bool(a.ref), csak, a.kapu_nelkul, a.pr_cim)
    except Allj as e:
        print('zarolista: MEGÁLL: %s' % e)
        return 2
    finally:
        if not a.munka:
            torol(munka)
    tetelek.sort(key=lambda t: int(t.nev.split('.')[0]))
    for t in tetelek:
        print('%-11s %s%s' % (t.allapot, t.nev, ' | ' + t.megj if t.megj else ''))
        for j in t.jelek:
            print('              - ' + j)
    db = collections.Counter(t.allapot for t in tetelek)
    v = vegeredmeny(tetelek, bool(csak))
    print('ÖSSZESÍTŐ: %s | %s' % (v, ', '.join('%s: %d' % x for x in sorted(db.items()))))
    return 0 if v == ATMENT else 1


if __name__ == '__main__':
    sys.exit(main())
