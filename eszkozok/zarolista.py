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
lépéseivel (`LANCOK`) beírja, és a VÉGÁLLAPOTOT méri. A repó munkafájába semmi nem ír; a gyors kapu saját klónban, utoljára fut.

Tételek: 0. tiszta fa, érintetlen `adat/` és `konkordancia/` · 1. csere-lista (alap-commit, `cella_hash`, tanú, `regi_proba`,
proveniencia, elavulás) · 2. próbamásolat (foltok, beírás, 0 elutasított, minden beadott sor a naplóban) · 3. utómérés
archívummal és nélküle · 4. tesztek · 5. olvasói összevetés, 0 romlott hely · 6. négy szám · 7. minőségőr · 8. a négy lap nyitott
helyei név szerint (D98) · 9. nincs nyitott kérdés · 12. gyors kapu.

Állapot: ÁTMENT / KIVÉTEL (név szerint várt bukás, `KIVETELEK`) / BUKOTT / NEM MÉRHETŐ / KIHAGYVA. Ami hiányzik, nem futott vagy
nem olvasható, az NEM MÉRHETŐ, és az összesítő BUKOTT. A kivétel csak pontosan a felsorolt hibajelekre áll, és teszt esetén
csak akkor, ha az alap fáján is ugyanaz bukik; a nem használt kivétel maga is bukás. Kilépési kód: 0 csak ÁTMENT összesítőnél;
1 különben; 2, ha a futás el sem indult.

Ha a lánc naplói már a REF-ben állnak (a beírás megtörtént), a lépések kimaradnak, és a lista sorait a naplókkal veti össze.
A B lánc jegyzéksorát (`beolvaszt.py lenyomat --csere`) csak a próbamásolatba írja: a 0 elutasított ezzel a feltétellel igaz, a
tétel ezt kiírja. A `bdb_jel` lépései a C szál `ujrafuttat.sh`-ja szerint állnak, végigfuttatva még nem voltak.
"""
import argparse
import collections
import concurrent.futures
import difflib
import glob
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

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(ITT)
sys.path.insert(0, ITT)
import lxx_strong_javitas  # noqa: E402  (a nyers LXX-híd útvonala; a zárólista a tábla tartalmát nem olvassa)
import push_elott  # noqa: E402  (a modul-említés felismerése: `gyors_tesztek`)

ATMENT, BUKOTT, NEM_MERHETO, KIHAGYVA, KIVETEL = 'ÁTMENT', 'BUKOTT', 'NEM MÉRHETŐ', 'KIHAGYVA', 'KIVÉTEL'
SZALAK = 3
GYUJTO = 'origin/claude/f241-egyadat-gyujto'
NAPLO_CIM = '# BEOLVASZTÁSI NAPLÓ'
B = 'naplok/BEOLVASZTAS/'
BEOLVASZT = 'eszkozok/beolvaszto/beolvaszt.py'

# A szálak eltérő fájlneveit és menetét csak ez a tábla ismeri. `listak`: (fájl a mappában, a naplója lánca, fajta): `csere` a közös
# beolvasztó TSV-je, `kiurites` ugyanez saját sornaplóval (tanú és régi próba nélkül), `sorlista` a `sornaplo.py` sorlistája.
# `lepesek`: a próbamásolat felépítése sorban (`_lep`). `olvaso`: a szál összevetője; `{proba}`, `{elotte}` (az alap fája), `{alap}`,
# `{ki}` helyettesítve; 'BDB' a beépített burkoló. `negy_szam`: a mérendő naplók lánca. `nyitott`: (fájl, fajta).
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
        'negy_szam': ['lsj', 'lsj_uritett'],
        'nyitott': ('lsj_zaras.tsv', 'allapot'), 'negy_lap': 'nyitott_negy_lap.tsv',
        'jelentes': ['MERES.md', 'A_SZAL_JAVITAS.md'],
    },
    'thayer': {
        'mappa': B + 'thayer',
        'listak': [('irhato_csereterv.tsv', 'thayer', 'csere')],
        'lepesek': [('thayer_jegyzek', 'irhato_csereterv.tsv'), ('beolvaszt', 'irhato_csereterv.tsv', 'thayer'),
                    ('folt', 'folt/*.patch')],
        'folt': ['folt/*.patch'],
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
        self._elotte, self._zar = None, threading.Lock()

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
        git(gyoker, 'commit', '-q', '-m', 'zárólista-próba: ' + uzenet)


def _lista_ts(k, leiras):
    for fajl, _l, _f in leiras['listak']:
        try:
            m = re.search(r'\bts=(\d{4}-\d\d-\d\d)', '\n'.join(tsv(ut(k.proba, leiras['mappa'] + '/' + fajl))[0]))
        except ValueError:
            continue
        if m:
            return m[1]
    raise Allj('a listák fejlécében nincs `ts=`')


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
    elif fajta == 'folt':
        foltok = sorted(glob.glob(ut(glob.escape(g), leiras['mappa'] + '/' + lep[1])))
        if not foltok:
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
        argv = [x.format(proba=g, ts=_lista_ts(k, leiras) if '{ts}' in x else '') for x in lep[1]]
        kod, ki = futtat(g, argv)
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
        if fajta == 'sorlista':
            db += len(lista)
            if len(sorok) < len(lista):
                baj.append('%s: %d sor a naplóban, %d a listában' % (rel, len(sorok), len(lista)))
            continue
        halott = {r['vonatkozik'] for r in sorok if r['fajta'] == 'visszavonas'}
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
    k.foltok, k.elutasitott = [], {}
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
    sajat_foltos = any(x[0] == 'folt' for x in k.leiras['lepesek'])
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
    return sorted(os.path.relpath(u, gyoker).replace('\\', '/') for u in ki)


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


def bukasjelek(ki):
    """A bukó tesztek neve és az utolsó hibasoruk: ez a kivétel pontos azonosítója."""
    jelek = []
    for r in re.split(r'(?m)^={20,}\s*$', ki)[1:]:
        r = re.split(r'(?m)^Ran \d+ test', r)[0]
        sorok = [s.strip() for s in r.splitlines() if s.strip() and not re.fullmatch(r'-{20,}', s.strip())]
        if sorok and re.match(r'(FAIL|ERROR): ', sorok[0]):
            hiba = next((s for s in reversed(sorok[1:]) if re.match(r'[A-Za-z_.]*(Error|Exception|Exit)\b', s)), sorok[-1])
            jelek.append('%s: %s' % (sorok[0], hiba[:200]))
    return tuple(sorted(jelek)) or (utolso(ki),)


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
    if kod and not (kod == 5 and re.search(r'(?m)^NO TESTS RAN', ki)):       # a Python 3.12 óta az üres teszt kódja 5
        return BUKOTT, 'kód %d' % kod, bukasjelek(ki)
    n = sum(int(x) for x in re.findall(r'(?m)^Ran (\d+) tests?\b', ki))
    kihagyott = sum(int(x) for x in re.findall(r'\bskipped=(\d+)', ki))
    if re.search(r'(?m)^Ran \d+ tests?\b', ki):
        if n - kihagyott < 1:
            return NEM_MERHETO, '%d teszt, ebből kihagyva %d: egy sem futott' % (n, kihagyott), ()
        return ATMENT, '%d teszt%s' % (n, ', KIHAGYVA %d' % kihagyott if kihagyott else ''), ()
    if argv == [t] and 'assert' not in forras and not ki.strip():
        return NEM_MERHETO, 'a szkript nem állít és nem ír ki semmit', ()
    if '__main__' not in forras and re.search(r'(?m)^def test_', forras):
        return NEM_MERHETO, 'a tesztfüggvényeket semmi nem hívja', ()
    return ATMENT, 'szkript: %s' % utolso(ki)[:80], ()


def tetel_teszt(k, t):
    allapot, megj, jelek = teszt_futas(k.proba, t)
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
    vizsgalt = re.findall(r'(?m)^vizsgált[^\d\n]*(\d+)', ki)
    if vizsgalt and not any(int(x) for x in vizsgalt):
        return NEM_MERHETO, '0 vizsgált hely', jelek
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


def romlas(o, strong, regi, uj, hiv, tanu):
    """Egy szócikk romlásai nyelvenként és bekezdésenként: az egyik helyen elveszett hivatkozást másik hely nem fedi el.
    `regi`, `uj`: {nyelv: szöveg}, vagy None, ha az olvasó nem ad blokkot."""
    if regi == uj or regi is None:
        return []
    if uj is None:
        return ['a blokk eltűnt']
    ki = []
    for nyelv in sorted(set(regi) | set(uj)):
        a = [s for s in regi.get(nyelv, '').split('\n') if s.strip()]
        b = [s for s in uj.get(nyelv, '').split('\n') if s.strip()]
        for muv, i, j, m, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if muv == 'equal':
                continue
            parok = list(zip(a[i:j], b[m:n])) if j - i == n - m else [('\n'.join(a[i:j]), '\n'.join(b[m:n]))]
            for x, y in parok:
                ki += ['%s: %s' % (nyelv, r) for r in _resz_romlas(o, strong, x, y, hiv, tanu)]
    return ki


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
    sorok, n, hiba, elter = [], 0, 0, 0
    for s in sorted(set(regi) | set(uj)):
        a, b = regi.get(s), uj.get(s)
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
    return sorok + ['vizsgált szócikk: %d, eltérő: %d, megjelenítési hiba: %d' % (len(set(regi) | set(uj)), elter, hiba),
                    'romlott hely: %d' % n], n, hiba


def bdb_olvaso(elotte, utana):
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
    sorok, n, hiba = bdb_itelet(fak[0], fak[1], lambda s, a, b: romlas(o, s, a, b, hiv, tanu))
    print('\n'.join(sorok))
    return 1 if n or hiba else 0


# ---------------------------------------------------------------- 6–7. négy szám, minőségőr
def negy_belso(gyoker, lanc):
    """Belső mód a próbamásolat saját eszközeivel: a négy szám és a minőségőr külön ítélettel (a `--negy-szam` egy kódot ad)."""
    sys.path.insert(0, ut(gyoker, 'eszkozok/azonossag'))
    import teszt_azonossag as T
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
    if not {'lap', 'strong', 'ok'} <= set(fej):
        return Tetel(nev, NEM_MERHETO, '%s: a `lap`, `strong`, `ok` oszlop kell' % fajl)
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
    van = {r['strong'] for r in sorok}
    baj += ['%s sz%s (%s): nyitott hely a lap saját szaván, de nincs a %s névsorában' % (r['strong'], r['szakasz'], ', '.join(szavak[r['strong']]), fajl)
            for r in nyitott if r['strong'] in szavak and r['strong'] not in van]
    return Tetel(nev, BUKOTT if baj else ATMENT, 'név szerint: %d hely; a lapok saját szava: %d; nyitott sor összesen: %d'
                 % (len(sorok), len(szavak), len(nyitott)), tuple(dict.fromkeys(baj)))


KERDES_RX = re.compile(r'⛔|\bKÉRDÉS\b|^#+.*\b[Kk]érdés(ek)?\b|\bdöntendő\b|\bdöntést kér\b|\bdöntésre vár\b', re.M)
NINCS_KERDES_RX = re.compile(r'(?im)^\W*nyitott kérdés\W*:\W*(0\b|nincs\b)')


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


# ---------------------------------------------------------------- 12. kapu
def tetel_kapu(k, nelkul, pr_cim):
    """A gyors kapu ír a fába (`helyorzo_atiras.py --ir`, `generalt_nezetek.py --ir`), ezért saját klónban fut."""
    nev = '12. gyors kapu'
    if nelkul:
        return Tetel(nev, KIHAGYVA, '--kapu-nelkul')
    g = klon(k.repo, k.ref, os.path.join(k.munka, 'kapu'))
    kod, ki = futtat(g, ['eszkozok/push_elott.py', '--gyors'] + (['--pr-cim', pr_cim] if pr_cim else []))
    if 'nincs mit futtatni' in ki:
        return Tetel(nev, NEM_MERHETO, 'a kapu nem futott: ' + utolso(ki))
    if kod in (2, 3, 4):
        return Tetel(nev, NEM_MERHETO, 'kód %d: %s' % (kod, utolso(ki)))
    return Tetel(nev, ATMENT if kod == 0 else BUKOTT, '' if kod == 0 else 'kód %d' % kod,
                 () if kod == 0 else tuple(s.strip() for s in ki.splitlines() if s.startswith('HIBA')) or (utolso(ki),))


# ---------------------------------------------------------------- kivételek, összesítő
def kivetelek_alkalmazasa(k, tetelek, kivetelek=None):
    """A név szerint várt bukások; más hibajelre, az alapon nem bukó tesztre vagy zöld tételre a kivétel nem áll."""
    ki = {t.nev: t for t in tetelek}
    baj = []
    for lanc, nev, jelek, indok in KIVETELEK if kivetelek is None else kivetelek:
        if lanc != k.lanc or nev not in ki:
            continue
        t = ki[nev]
        if t.allapot != BUKOTT or set(t.jelek) != set(jelek):
            baj.append('%s: a kivétel nem illik a mai eredményre (%s)' % (nev, t.allapot))
            continue
        if nev.startswith('4. teszt: '):
            allapot, _, alap_jelek = teszt_futas(k.elotte(), nev[len('4. teszt: '):])
            if allapot != BUKOTT or set(alap_jelek) != set(jelek):
                baj.append('%s: az alapon nem ugyanez bukik, a bukás a szálé' % nev)
                continue
        ki[nev] = t._replace(allapot=KIVETEL, megj='várt bukás: ' + indok)
    if baj:
        ki['0. kivétellista'] = Tetel('0. kivétellista', BUKOTT, '', tuple(baj))
    return list(ki.values())


# ezek nélkül nincs ÁTMENT, akkor sem, ha a futás hibából kihagyta őket (a név eleje)
KOTELEZO = ('0. tiszta fa', '1. csere-lista', '2. próbamásolat', '3. utómérés, archívummal', '3. utómérés, --archivum-nelkul',
            '4. teszt: ', '5. olvasói összevetés', '6. négy szám', '7. minőségőr', '8. a négy lap', '9. nincs nyitott kérdés',
            '12. gyors kapu')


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
    ki += [('4. teszt: ' + t, tetel_teszt, k, t) for t in futok]
    ki += [('4. teszt: ' + m, Tetel, '4. teszt: ' + m, NEM_MERHETO, 'a lánc leírásában áll, de nincs ilyen fájl ezen az ágon') for m in hianyzo]
    ki += [('5. olvasói összevetés: %s' % (o if o == 'BDB' else o[0]), tetel_olvaso, k, o, i) for i, o in enumerate(k.leiras['olvaso'])]
    ki += [('6. négy szám: ' + x, tetel_negy, k, x) for x in k.leiras['negy_szam']]
    ki += [('8. a négy lap nyitott helyei (D98)', tetel_negy_lap, k), ('9. nincs nyitott kérdés', tetel_kerdes, k)]
    return ki


def futas(k, ref_adott=False, csak=(), kapu_nelkul=False, pr_cim=''):
    """A teljes menet; -> tétellista. A gyors kapu utoljára, külön klónban."""
    def kell(nev):
        return not csak or any(nev.startswith(c) for c in csak)
    beirt = all(git_kod(k.repo, 'cat-file', '-e', '%s:%s%s/naplo.tsv' % (k.ref, B, l))[0] == 0 for _f, l, _t in k.leiras['listak'])
    k.proba = klon(k.repo, k.ref, os.path.join(k.munka, 'proba'))
    tetelek = biztosan('0. tiszta fa, érintetlen táblák', tetel_fa, k, ref_adott, beirt)
    tetelek += biztosan('1. csere-lista', tetel_lista, k, k.proba, beirt)
    tetelek += biztosan('2. próbamásolat, 0 elutasított sor', tetel_masolat, k, beirt)
    if k.hiba:
        tetelek += [Tetel(n, NEM_MERHETO, k.hiba) for n in KOTELEZO[3:-1]]
    else:
        elotte = git(k.proba, 'status', '--porcelain', '-uno')
        feladatok = [f for f in masolat_feladatok(k) if kell(f[0]) or f[0].startswith('6.') and kell('7.')]
        with concurrent.futures.ThreadPoolExecutor(SZALAK) as tar:
            for j in [tar.submit(biztosan, f[0], f[1], *f[2:]) for f in feladatok]:
                tetelek += j.result()
        utana = git(k.proba, 'status', '--porcelain', '-uno')
        if elotte != utana:
            tetelek.append(Tetel('2. a próbamásolat a mérés alatt megváltozott', BUKOTT, '', tuple(utana.splitlines())))
    if kell('12. gyors kapu'):
        tetelek += biztosan('12. gyors kapu', tetel_kapu, k, kapu_nelkul, pr_cim)
    tetelek = kivetelek_alkalmazasa(k, tetelek)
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
    for x in ('--elotte', '--utana', '--kinyer', '--ki', '--negy-belso'):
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
        return bdb_olvaso(a.elotte, a.utana)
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
        if a.munka and os.path.isdir(munka) and os.listdir(munka):
            raise Allj('a --munka mappa nem üres: %s' % munka)
        os.makedirs(munka, exist_ok=True)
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
