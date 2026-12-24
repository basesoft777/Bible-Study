#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F241-KI23.20: egy szótári lánc gépi zárólistája a független ellenőr ELŐTT, egy paranccsal.

    python eszkozok/zarolista.py LÁNC                 # tobbi | thayer | bdb_igehely | bdb_jel (a VPS-en)
    python eszkozok/zarolista.py LÁNC --lista         # csak a tételek felsorolása, semmit nem futtat
      [--alap REF]        a lánc kiinduló állapota (alap: a gyűjtőág és a HEAD merge-base-e)
      [--naplo UT]        napló a lánc naplómappája helyett (ismételhető)
      [--kapu-nelkul]     a gyors kapu kimarad; a végeredmény ekkor legfeljebb RÉSZLEGES
      [--helyi]           nehéz futás a helyi (Windows-) gépen is

Tételek: (1) a beolvasztó utómérése archívummal és `--archivum-nelkul`; (2) a lánc leírásának tesztjei és minden teszt,
amely a lánc által írt táblát vagy módosított modult név szerint említi; (3) olvasói összevetés, 0 romlott hely; (4)
gyors kapu. Állapot tételenként: ÁTMENT / BUKOTT / NEM MÉRHETŐ (a NEM MÉRHETŐ nem átmenés). Kilépési kód: 0 csak ha
minden tétel átment; 1 különben; 2 ha a futás el sem indult. A független tételek legfeljebb 3 szálon futnak.

Olvasói összevetés: ha a lánc naplómappájában van `olvaso_osszevet.py` (`--elotte MAPPA --utana MAPPA`, a végén
`romlott hely: N`), az fut (ma: tobbi). A BDB-láncokra a beépített burkoló (`--bdb-olvaso`): az olvasó BDB-blokkja a két
fán (`azonossag/meres.py`), a romlás mércéje a `bdb_pr/megjelenites/osszevet.py` függvényeivel (az maga az archivált
javítótáblát kéri, ezért a mai alapon nem futtatható). A thayer láncra nincs olvasói összevetés (a BDB-mérce héber
versre és ószövetségi hivatkozásra szól): NEM MÉRHETŐ, amíg a lánc nem ad `olvaso_osszevet.py`-t.
"""
import argparse
import collections
import concurrent.futures
import glob
import importlib.util
import json
import os
import re
import subprocess
import sys
import tarfile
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

ATMENT, BUKOTT, NEM_MERHETO, KIHAGYVA = 'ÁTMENT', 'BUKOTT', 'NEM MÉRHETŐ', 'KIHAGYVA'
SZALAK = 3
GYUJTO = 'origin/claude/f241-egyadat-gyujto'
NAPLO_CIM = '# BEOLVASZTÁSI NAPLÓ'

# lánc → naplómappa, a lánc által írt táblák (a tervtábla írható köre), saját tesztfájlok (glob; 0 találat = NEM MÉRHETŐ)
LANCOK = {
    'tobbi': {
        'mappa': 'naplok/BEOLVASZTAS/tobbi',
        'tablak': ['konkordancia/LSJ_teljes.tsv', 'konkordancia/Karoli_kereszthivatkozasok.tsv',
                   'konkordancia/Karoli_KH_javitott.tsv', 'konkordancia/Karoli_versmegfeleltetes.tsv',
                   lxx_strong_javitas.BRIDGE.replace(os.sep, '/'), 'adat/lsj_forras_javitas.tsv', 'adat/lxx_strong_javitas.tsv',
                   'adat/javitosor_ok.tsv'],
        'tesztek': ['naplok/BEOLVASZTAS/tobbi/teszt_*.py', 'eszkozok/teszt_karoli_kh_mek.py',
                    'eszkozok/teszt_versmegf_javitas.py', 'eszkozok/teszt_lsj_forras_javit.py'],
        'olvaso': None,
    },
    'thayer': {
        'mappa': 'naplok/BEOLVASZTAS/thayer',
        'tablak': ['adat/thayer_szakaszok.tsv', 'adat/thayer_vers_jelentes.tsv', 'adat/thayer_forras_javitas.tsv',
                   'adat/forditasok.tsv', 'adat/szotar_hu_javitas.tsv', 'adat/javitosor_ok.tsv'],
        'tesztek': ['naplok/BEOLVASZTAS/thayer/teszt_*.py', 'eszkozok/thayer_jelolt/teszt_*.py',
                    'eszkozok/lapgen/tesztek/teszt_thayer_normalizalo.py'],
        'olvaso': None,
    },
    'bdb_igehely': {
        'mappa': 'naplok/BEOLVASZTAS/bdb_igehely',
        'tablak': ['adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv', 'adat/bdb_vers_jelentes.tsv',
                   'adat/bdb_forras_jelolt.tsv', 'adat/forditasok.tsv'],
        'tesztek': ['eszkozok/bdb_jelolt/teszt_*.py', 'eszkozok/olvaso_szerver/teszt_bdb_vers_jelentes.py',
                    'eszkozok/teszt_bdb_egyreteg.py'],
        'olvaso': 'BDB',
    },
    'bdb_jel': {
        'mappa': 'naplok/BEOLVASZTAS/bdb_jel',
        'tablak': ['adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv', 'adat/bdb_vers_jelentes.tsv',
                   'adat/forditasok.tsv', 'adat/szotar_hu_javitas.tsv', 'adat/szotar_szakasz_cimke.tsv',
                   'adat/javitosor_ok.tsv', 'adat/kapcsolatok.tsv'],
        'tesztek': ['eszkozok/lapgen/tesztek/teszt_kartya.py', 'eszkozok/teszt_szotari_gerinc.py',
                    'eszkozok/olvaso_szerver/teszt_bdb_vers_jelentes.py', 'eszkozok/teszt_forditas_kapuk.py',
                    'eszkozok/teszt_bdb_egyreteg.py'],
        'olvaso': 'BDB',
    },
}
# a BDB olvasói megjelenítését adó kód: ha ez változik, minden szócikket össze kell vetni, nem csak a változott sorúakat
BDB_KOD = ('eszkozok/bdb_rovidites.py', 'eszkozok/bdb_tagolas.py', 'eszkozok/olvaso_szerver/')
BDB_TABLAK = ('adat/bdb_szakaszok.tsv', 'adat/bdb_szakasz_hu.tsv', 'adat/forditasok.tsv')
# a két fa kibontott részei
FA_MAPPAK = ('adat', 'konkordancia', 'eszkozok', 'archivum', 'sablonok', 'naplok/BEOLVASZTAS')

LAPGEN_ZAR = threading.Lock()   # egyszerre egy lapgen-teszt (3–4 GB)
VPS_UZENET = (
    'zarolista: MEGÁLL: a teljes zárólista nehéz futás (utómérés, tesztek, két fa összevetése), a helyi gépen nem indul.\n'
    'Futtasd a VPS-en: pushold az ágat, majd\n'
    '  ssh biblialex-vps\n'
    '  cd /home/biblialex/Bible-Study && git fetch origin && git checkout <ág> && git pull --ff-only\n'
    '  ~/Bible-Study/.venv/bin/python eszkozok/zarolista.py <lánc>\n'
    'Ha szándékosan mégis helyben (az integrátor szavára): --helyi.')

Tetel = collections.namedtuple('Tetel', 'nev allapot megj')


def helyben_megall(helyi, os_nev=None):
    return (os.name if os_nev is None else os_nev) == 'nt' and not helyi


def git(gyoker, *args):
    r = subprocess.run(['git', '-C', gyoker, '-c', 'core.quotepath=false'] + list(args), capture_output=True,
                       encoding='utf-8', errors='replace')
    if r.returncode:
        raise SystemExit('zarolista: git %s: %s' % (' '.join(args), (r.stderr or '').strip()))
    return r.stdout


def valtozott_fajlok(gyoker, alap):
    """Az alap óta a munkafában változott, törölt és új fájlok."""
    ki = git(gyoker, 'diff', '--name-only', alap).splitlines()
    ki += git(gyoker, 'ls-files', '--others', '--exclude-standard').splitlines()
    return sorted(set(x for x in ki if x))


def futtat(gyoker, argv, env=None):
    """(kilépési kód, kimenet)."""
    r = subprocess.run([sys.executable, '-B'] + argv, cwd=gyoker, capture_output=True, encoding='utf-8', errors='replace',
                       env=dict(os.environ, PYTHONIOENCODING='utf-8', **(env or {})))
    return r.returncode, (r.stdout or '') + (r.stderr or '')


def utolso(kimenet):
    sorok = [s.strip() for s in kimenet.splitlines() if s.strip()]
    hibas = [s for s in sorok if 'HIBA' in s or 'FAIL' in s or 'Error' in s]
    return (hibas or sorok or ['nincs kimenet'])[-1][:200]


# ---------------------------------------------------------------- 1. utómérés
def naplok(gyoker, leiras):
    ki = []
    for u in sorted(glob.glob(os.path.join(gyoker, *leiras['mappa'].split('/'), '*naplo*.tsv'))):
        with open(u, encoding='utf-8-sig', errors='replace') as f:
            if f.readline().startswith(NAPLO_CIM):
                ki.append(u)
    return ki


def archivum_ut(gyoker):
    """A Sefaria-archívum mappája (`PARDES_TANU_BDB`, különben a tanújegyzék útja); None, ha nincs benne szócikkfájl."""
    ut = os.environ.get('PARDES_TANU_BDB')
    if not ut:
        try:
            with open(os.path.join(gyoker, 'eszkozok', 'beolvaszto', 'tanuk.tsv'), encoding='utf-8') as f:
                sorok = [s.split('\t') for s in f.read().split('\n')]
        except OSError:
            return None
        ut = next((s[4] for s in sorok if s[0] == 'SEFARIA_BDB' and len(s) > 4), '')
    if ut and not os.path.isabs(ut):
        ut = os.path.join(gyoker, ut)
    return ut if ut and glob.glob(os.path.join(glob.escape(ut), '*.json')) else None


def tetel_utomeres(gyoker, naplo_utak, archivumos):
    nev = '1. utómérés, %s' % ('archívummal' if archivumos else '--archivum-nelkul')
    if not naplo_utak:
        return Tetel(nev, NEM_MERHETO, 'a láncnak nincs beolvasztási naplója')
    argv = ['eszkozok/beolvaszto/beolvaszt.py', 'utomeres'] + list(naplo_utak) + ['--gyoker', gyoker]
    if archivumos:
        if not archivum_ut(gyoker):
            return Tetel(nev, NEM_MERHETO, 'nincs Sefaria-archívum (PARDES_TANU_BDB)')
        kod, ki = futtat(gyoker, argv)
    else:
        # meglévő archívumnál a kapcsoló hatástalan, ezért üres mappára mutatunk (a CI helyzete)
        with tempfile.TemporaryDirectory() as ures:
            kod, ki = futtat(gyoker, argv + ['--archivum-nelkul'], {'PARDES_TANU_BDB': ures})
    return Tetel(nev, ATMENT if kod == 0 else BUKOTT, '%d napló; %s' % (len(naplo_utak), utolso(ki)))


# ---------------------------------------------------------------- 2. tesztek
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


def tetel_teszt(gyoker, t):
    nev = '2. teszt: ' + t
    with open(os.path.join(gyoker, *t.split('/')), encoding='utf-8', errors='replace') as f:
        forras = f.read()
    if t.startswith('eszkozok/olvaso_szerver/'):
        argv = ['eszkozok/teszt_futtat.py', '--fajl', os.path.splitext(os.path.basename(t))[0]]
    elif '__main__' in forras:
        argv = [t]
    else:
        argv = ['-m', 'unittest', t]
    if t.startswith('eszkozok/lapgen/'):
        with LAPGEN_ZAR:
            kod, ki = futtat(gyoker, argv)
    else:
        kod, ki = futtat(gyoker, argv)
    if re.search(r'(?m)^Ran 0 tests', ki):
        return Tetel(nev, NEM_MERHETO, '0 teszt futott')
    return Tetel(nev, ATMENT if kod == 0 else BUKOTT, '' if kod == 0 else utolso(ki))


# ---------------------------------------------------------------- 3. olvasói összevetés
def fa_kibontas(gyoker, alap, cel):
    """Az `alap` commit kellő mappái a `cel`-be (git archive: a repó nyilvántartásához nem nyúl)."""
    mappak = [m for m in FA_MAPPAK if git(gyoker, 'ls-tree', alap, '--', m).strip()]
    tar = os.path.join(cel, 'fa.tar')
    git(gyoker, 'archive', '--format=tar', '-o', tar, alap, '--', *mappak)
    ki = os.path.join(cel, 'fa')
    with tarfile.open(tar) as f:
        if hasattr(tarfile, 'data_filter'):
            f.extractall(ki, filter='data')
        else:
            f.extractall(ki)
    os.remove(tar)
    return ki


def tetel_olvaso(gyoker, leiras, alap, valtozott):
    nev = '3. olvasói összevetés'
    sajat = leiras['mappa'] + '/olvaso_osszevet.py'
    if os.path.isfile(os.path.join(gyoker, *sajat.split('/'))):
        argv = [sajat]
    elif leiras.get('olvaso') == 'BDB':
        argv = [os.path.abspath(__file__), '--bdb-olvaso']
    else:
        return Tetel(nev, NEM_MERHETO, 'erre a láncra nincs olvasói összevetés (nincs %s; a BDB-burkoló nem alkalmazható)' % sajat)
    if not any(f.startswith(('adat/', 'konkordancia/', 'eszkozok/')) for f in valtozott):
        return Tetel(nev, NEM_MERHETO, 'az alap óta sem adat, sem kód nem változott: nincs mit összevetni')
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        elotte = fa_kibontas(gyoker, alap, d)
        kod, ki = futtat(gyoker, argv + ['--elotte', elotte, '--utana', gyoker])
    m = re.findall(r'(?m)^romlott hely: (\d+)', ki)
    if not m:
        return Tetel(nev, NEM_MERHETO, 'nincs „romlott hely” szám: ' + utolso(ki))
    n = int(m[-1])
    return Tetel(nev, ATMENT if n == 0 and kod == 0 else BUKOTT, 'romlott hely: %d' % n)


def osszevet_modul(gyoker):
    ut = os.path.join(gyoker, 'naplok', 'BEOLVASZTAS', 'bdb_pr', 'megjelenites', 'osszevet.py')
    spec = importlib.util.spec_from_file_location('bdb_osszevet', ut)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def romlas(o, strong, regi, uj, hiv, tanu):
    """Egy szócikk romlásai az `osszevet.py` mércéjével. `regi`, `uj`: a megjelenített szöveg, vagy None, ha nincs blokk."""
    if regi == uj:
        return []
    if uj is None:
        return ['a blokk eltűnt']
    if regi is None:
        return []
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


def szovegge(o):
    if isinstance(o, str):
        return [o]
    if isinstance(o, dict):
        o = list(o.values())
    return [x for v in o for x in szovegge(v)] if isinstance(o, (list, tuple)) else []


def bdb_sorok(gyoker, rel):
    """{strong: sorok} a BDB-t hordozó táblából."""
    ki = collections.defaultdict(list)
    try:
        with open(os.path.join(gyoker, *rel.split('/')), encoding='utf-8-sig') as f:
            sorok = [s for s in f.read().split('\n') if s and not s.startswith('#')]
    except OSError:
        return ki
    if not sorok:
        return ki
    fej = sorok[0].split('\t')
    i = fej.index('strong')
    for s in sorok[1:]:
        x = s.split('\t')
        if 'szotar' in fej and x[fej.index('szotar')] != 'BDB':
            continue
        ki[x[i]].append(s)
    return ki


def bdb_erintett(elotte, utana):
    """A két fa között érintett BDB-Strongok; ha a megjelenítő kód változott, az összes."""
    def kod(g):
        ki = {}
        for k in BDB_KOD:
            ut = os.path.join(g, *k.rstrip('/').split('/'))
            for f in ([ut] if os.path.isfile(ut) else glob.glob(os.path.join(ut, '*.py'))):
                if not os.path.basename(f).startswith('teszt_'):
                    with open(f, 'rb') as h:
                        ki[os.path.relpath(f, g)] = h.read().replace(b'\r\n', b'\n')
        return ki
    ki, mind = set(), set()
    for rel in BDB_TABLAK:
        a, b = bdb_sorok(elotte, rel), bdb_sorok(utana, rel)
        ki |= {s for s in set(a) | set(b) if sorted(x.rstrip('\r') for x in a.get(s, [])) !=
               sorted(x.rstrip('\r') for x in b.get(s, []))}
        if rel == 'adat/bdb_szakaszok.tsv':
            mind = set(a) | set(b)
    return sorted(mind | ki if kod(elotte) != kod(utana) else ki)


def bdb_kinyer(gyoker, meres_mappa, strongok):
    """{strong: az olvasó BDB-blokkjának szövege vagy None} a `gyoker` fa saját megjelenítőjével (külön folyamatban hívandó)."""
    sys.path.insert(0, meres_mappa)
    import meres
    fa = meres.Fa(gyoker)
    ki = {}
    for s in strongok:
        r = fa.olvaso('BDB', s)
        ki[s] = None if 'h' in r else '\n'.join(szovegge(r))
    return ki


def bdb_olvaso(gyoker, elotte, utana):
    strongok = bdb_erintett(elotte, utana)
    if not strongok:
        print('0 érintett BDB-szócikk: nincs mit összevetni')
        return 2
    fak = []
    with tempfile.TemporaryDirectory() as d:
        for i, g in enumerate((elotte, utana)):
            ut = os.path.join(d, '%d.json' % i)
            r = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), '--kinyer', os.path.abspath(g),
                                '--ki', ut], input=' '.join(strongok).encode(),
                               env=dict(os.environ, PYTHONIOENCODING='utf-8'))
            if r.returncode:
                print('HIBA: a kinyerés elbukott: %s' % g)
                return 2
            with open(ut, encoding='utf-8') as f:
                fak.append(json.load(f))
    o = osszevet_modul(gyoker)
    if archivum_ut(gyoker):
        os.environ['PARDES_TANU_BDB'] = archivum_ut(gyoker)     # az `osszevet.py` csak a környezetből olvassa
    se = o.sefaria()
    versek = o.tahot()
    tb = '|'.join(''.join(o.mss(w[1]).replace('|', '') for w in ws) for ws in versek.values())
    hiv = o.Hivatkozas(versek)
    memo = {}

    def tanu(x):
        if x not in memo:
            memo[x] = x in se or x in tb
        return memo[x]
    n, eltero = 0, 0
    for s in strongok:
        regi, uj = fak[0].get(s), fak[1].get(s)
        eltero += regi != uj
        okok = romlas(o, s, regi, uj, hiv, tanu)
        if okok:
            n += 1
            print('romlott: %s: %s' % (s, '; '.join(okok)))
    print('vizsgált szócikk: %d, eltérő: %d' % (len(strongok), eltero))
    print('romlott hely: %d' % n)
    return 1 if n else 0


# ---------------------------------------------------------------- 4. kapu és összesítő
def tetel_kapu(gyoker, nelkul):
    nev = '4. gyors kapu'
    if nelkul:
        return Tetel(nev, KIHAGYVA, '--kapu-nelkul')
    kod, ki = futtat(gyoker, ['eszkozok/push_elott.py', '--gyors'])
    return Tetel(nev, ATMENT if kod == 0 else (NEM_MERHETO if kod == 2 else BUKOTT), '' if kod == 0 else utolso(ki))


def vegeredmeny(tetelek):
    allapotok = {t.allapot for t in tetelek}
    for a, v in ((BUKOTT, BUKOTT), (NEM_MERHETO, 'NEM ÁTMENT (van nem mérhető)'), (KIHAGYVA, 'RÉSZLEGES')):
        if a in allapotok:
            return v
    return ATMENT if tetelek else NEM_MERHETO


def biztosan(nev, f, *args):
    try:
        return f(*args)
    except (Exception, SystemExit) as e:
        return Tetel(nev, NEM_MERHETO, '%s: %s' % (type(e).__name__, str(e)[:200]))


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('lanc', nargs='?')
    ap.add_argument('--gyoker', default=ROOT)
    ap.add_argument('--alap')
    ap.add_argument('--naplo', action='append')
    ap.add_argument('--kapu-nelkul', action='store_true')
    ap.add_argument('--helyi', action='store_true')
    ap.add_argument('--lista', action='store_true')
    ap.add_argument('--bdb-olvaso', action='store_true', help=argparse.SUPPRESS)
    ap.add_argument('--elotte', help=argparse.SUPPRESS)
    ap.add_argument('--utana', help=argparse.SUPPRESS)
    ap.add_argument('--kinyer', help=argparse.SUPPRESS)
    ap.add_argument('--ki', help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if a.kinyer:
        meres_mappa = os.path.join(ITT, 'azonossag')
        strongok = sys.stdin.read().split()
        kimenet, sys.stdout = sys.stdout, sys.stderr
        ki = bdb_kinyer(a.kinyer, meres_mappa, strongok)
        sys.stdout = kimenet
        with open(a.ki, 'w', encoding='utf-8') as f:
            json.dump(ki, f, ensure_ascii=False)
        return 0
    if a.bdb_olvaso:
        return bdb_olvaso(a.utana, a.elotte, a.utana)
    if a.lanc not in LANCOK:
        ap.error('a lánc: %s' % ', '.join(LANCOK))
    if not a.lista and helyben_megall(a.helyi):
        print(VPS_UZENET)
        return 2
    gyoker, leiras = os.path.abspath(a.gyoker), LANCOK[a.lanc]
    alap = git(gyoker, 'rev-parse', '--verify', a.alap + '^{commit}').strip() if a.alap else \
        git(gyoker, 'merge-base', GYUJTO, 'HEAD').strip()
    valtozott = valtozott_fajlok(gyoker, alap)
    naplo_utak = [os.path.abspath(n) for n in a.naplo] if a.naplo else naplok(gyoker, leiras)
    futok, hianyzo = tesztek(gyoker, leiras, valtozott)

    feladatok = [('1. utómérés, archívummal', tetel_utomeres, gyoker, naplo_utak, True),
                 ('1. utómérés, --archivum-nelkul', tetel_utomeres, gyoker, naplo_utak, False)]
    feladatok += [('2. teszt: ' + t, tetel_teszt, gyoker, t) for t in futok]
    feladatok += [('3. olvasói összevetés', tetel_olvaso, gyoker, leiras, alap, valtozott),
                  ('4. gyors kapu', tetel_kapu, gyoker, a.kapu_nelkul)]
    print('zárólista: lánc=%s | alap=%s | változott fájl: %d | napló: %d' % (a.lanc, alap[:9], len(valtozott), len(naplo_utak)))
    if a.lista:
        for f in feladatok:
            print('  ' + f[0])
        for m in hianyzo:
            print('  2. teszt: %s (nincs ilyen fájl)' % m)
        return 0
    with concurrent.futures.ThreadPoolExecutor(SZALAK) as tar:
        jovok = [tar.submit(biztosan, f[0], f[1], *f[2:]) for f in feladatok]
        tetelek = [j.result() for j in jovok]
    tetelek += [Tetel('2. teszt: ' + m, NEM_MERHETO, 'a lánc leírásában áll, de nincs ilyen fájl ezen az ágon') for m in hianyzo]
    tetelek.sort(key=lambda t: t.nev[:2])
    for t in tetelek:
        print('%-11s %s%s' % (t.allapot, t.nev, ' | ' + t.megj if t.megj else ''))
    db = collections.Counter(t.allapot for t in tetelek)
    v = vegeredmeny(tetelek)
    print('ÖSSZESÍTŐ: %s | átment %d, bukott %d, nem mérhető %d, kihagyva %d'
          % (v, db[ATMENT], db[BUKOTT], db[NEM_MERHETO], db[KIHAGYVA]))
    return 0 if v == ATMENT else 1


if __name__ == '__main__':
    sys.exit(main())
