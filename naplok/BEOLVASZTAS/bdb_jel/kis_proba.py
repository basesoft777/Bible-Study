"""kis_proba.py — az ujrafuttat.sh 2–4. lépésének próbája memóriában, a bemenet írása nélkül.

  python3 kis_proba.py [--lepes mind|23|3|4] [--klon <a KI23.5-tel beírt állapot>] [--alap /dev/shm/ki23_7_proba] [--megtart]
Két külön repó, párhuzamosan (a konkordancia mindkettőben link a bemenetre, az előzmény a bemenet objektumaiból jön):
  r3 = 2. és 3. lépés, majd az üres lista próbája: az írt táblák és a naplók TELJES másolatban — a beolvasztó a naplók elejét
       hash-sel rögzíti, a mért tanúk listái a teljes tábla kulcsaira szólnak, szűkített táblán nem fut;
  r4 = 4. lépés: a BDB-táblák és a BDB szócikktábla 55 szócikkre szűkítve; a listái a teljes futás listáival vetődnek össze.
`--lepes 3` a 2. lépés nélkül futtatja az r3-at (a 2. lépés visszavonása kb. 20 perc).
A lépések száma itt a régi (2026-12-26 előtti) sorrendé: 2 = elavult sorok, 3 = kivételek, 4 = átváltás; az `ujrafuttat.sh`-ban az
átváltás ma a 2., és a sorrend próbája a `MEGALL=4 ujrafuttat.sh` (ez a szkript az új sorrenddel nem futott). A lépések szövege az `ujrafuttat.sh`-ból van kivágva (ami ott változik, itt is az fut). Eltérés a valódi futástól: a `hely`
(szabad-hely őr) üres, az `atv` másolat megmarad az összevetéshez. Utómérés és visszajátszás nem fut."""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

W = os.path.dirname(os.path.abspath(__file__))
REL = 'naplok/BEOLVASZTAS/bdb_jel'
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--klon', default=os.path.expanduser('~/.pardes/ki23_5/utod/j5/proba9/klon'))
p.add_argument('--alap', default='/dev/shm/ki23_7_proba')
p.add_argument('--lepes', choices=('mind', '23', '3', '4'), default='mind')
p.add_argument('--megtart', action='store_true', help='a mappa a végén megmarad')
a = p.parse_args()
K, D = os.path.abspath(a.klon), os.path.abspath(a.alap)
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8')
ENV.setdefault('PARDES_TANU_BDB', os.path.expanduser('~/tanu_archivum/pardes_tanu/bdb/api'))
T0 = time.time()
SZUKITETT = ('bdb_szakaszok.tsv', 'bdb_szakasz_hu.tsv', 'forditasok.tsv', 'bdb_vers_jelentes.tsv', 'bdb_jp_sefaria.tsv',
             'bdb_karoli.tsv', 'bdb_forras_jelolt.tsv', 'szotar_hu_javitas.tsv')


def ido(mit):
    print('[%5.1f s] %s' % (time.time() - T0, mit), flush=True)


def fut(parancs, cwd, **kw):
    r = subprocess.run(parancs, cwd=cwd, capture_output=True, env=ENV, **kw)
    if r.returncode:
        raise SystemExit('HIBA (%s):\n%s\n%s' % (' '.join(parancs), r.stdout.decode('utf-8', 'replace')[-2000:],
                                                r.stderr.decode('utf-8', 'replace')[-3000:]))
    return r.stdout.decode('utf-8', 'replace')


def tabla(ut):
    fej, sorok = None, []
    with open(ut, encoding='utf-8', newline='') as f:
        for x in f:
            if x.startswith('#'):
                continue
            m = x.rstrip('\r\n').split('\t')
            if fej is None:
                fej = m
            else:
                sorok.append(m)
    return fej, sorok


def szotarak(ut):
    fej, sorok = tabla(ut)
    return [dict(zip(fej, s)) for s in sorok]


def strongok():
    """A próba szócikkei és az, hogy melyik miért van benne."""
    miert = {}

    def fel(mi, lista):
        for s in lista:
            miert.setdefault(s, mi)

    # a generátor és a mérce név szerinti jegyzékei (nélkülük a generátor / osszevet.py megáll)
    fel('lovak', ['H0705', 'H5483', 'H6505', 'H7651', 'H1980'])
    fel('nyitott', ['H0269', 'H3823', 'H4671', 'H8382'])
    fel('téves sor', ['H1431', 'H3045', 'H6440', 'H8127'])
    fel('3. / 2. lépés', ['H3334', 'H0423', 'H6307'])
    fel('próbasértés', ['H7451'])
    for nev in ('FORRAS_HIBA', 'JELENTESPONT_KEZI'):
        kod = ('import sys; sys.path[:0]=["eszkozok","eszkozok/olvaso_szerver"]; import bdb_vers_jelentes as v; '
               'print(" ".join(sorted({k[0] for k in v.%s})))' % nev)
        fel(nev, fut([sys.executable, '-c', kod], K).split())
    tab = szotarak(os.path.join(W, 'atvaltas_tabla.tsv'))

    def elso(szuro, n):
        ki = []
        for r in tab:
            if szuro(r) and r['strong'] not in ki:
                ki.append(r['strong'])
        return ki[:n]

    fel('1Móz 50:23', elso(lambda r: r['mt_vers'] == '1Móz 50:23', 9))
    fel('1Móz 5:32', elso(lambda r: r['mt_vers'] == '1Móz 5:32', 2))
    fel('Hós 13', elso(lambda r: r['mt_vers'].startswith('Hós 13'), 4))
    fel('Préd 4:17', elso(lambda r: r['mt_vers'] == 'Préd 4:17', 2))
    fel('Préd 5:12', elso(lambda r: r['mt_vers'] == 'Préd 5:12', 2))
    fel('Zsolt', elso(lambda r: r['mt_vers'].startswith('Zsolt'), 3))
    cikk = szotarak(os.path.join(W, 'atvaltas_cikk.tsv'))
    fajtak = sorted({r['fajta'] for r in cikk})
    for f in fajtak:
        ki = [r['strong'] for r in cikk if r['fajta'] == f]
        fel('cikk: ' + f, list(dict.fromkeys(ki))[:2])
    fel('cikk: JSir', [r['strong'] for r in cikk if 'JSir' in r['kornyezet_uj']][:3])
    erintett = {r['strong'] for r in tab} | {r['strong'] for r in cikk}
    fel('nem változhat', [s for s in ('H0001', 'H0007', 'H0120', 'H1697', 'H2617', 'H7225', 'H8064', 'H0776') if s not in erintett][:5])
    return miert


def szukit(be, ki, S, oszlop='strong'):
    with open(be, encoding='utf-8', newline='') as f, open(ki, 'w', encoding='utf-8', newline='') as g:
        fej = None
        for x in f:
            if x.startswith('#') or not x.strip():
                g.write(x)
                continue
            m = x.rstrip('\r\n').split('\t')
            if fej is None:
                fej = m.index(oszlop)
                g.write(x)
            elif m[fej] in S:
                g.write(x)


def epit(nev, S):
    """A próba-repó; `S`: a próba szócikkei, None: teljes táblák."""
    r = os.path.join(D, nev)
    os.makedirs(r)
    fut(['git', 'init', '-q'], r)
    kozos_git = fut(['git', 'rev-parse', '--path-format=absolute', '--git-common-dir'], K).strip()
    with open(os.path.join(r, '.git/objects/info/alternates'), 'w') as f:
        f.write(os.path.join(kozos_git, 'objects') + '\n')
    mappak = ['eszkozok', 'lexikon', 'sablonok', 'motivumok', 'naplok/TANU_ARCHIVUM', 'naplok/THAYER_DONTESEK',
              'naplok/BEOLVASZTAS/versszam'] if S else ['eszkozok', 'lexikon', 'sablonok', 'motivumok', 'naplok/TANU_ARCHIVUM',
                                                       'naplok/THAYER_DONTESEK', 'naplok/BEOLVASZTAS']
    for m in mappak:
        if os.path.isdir(os.path.join(K, m)):
            shutil.copytree(os.path.join(K, m), os.path.join(r, m), symlinks=True,
                            ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '*.db', 'bdb_jel'))
    for n in os.listdir(os.path.join(K, 'naplok')):
        if re.match(r'(.*\.py|F85_.*\.tsv)$', n):
            shutil.copy2(os.path.join(K, 'naplok', n), os.path.join(r, 'naplok', n))
    # a lánc kódja a MUNKAFÁBÓL (a javításokkal együtt), a nagy jel_*.tsv nélkül
    shutil.copytree(W, os.path.join(r, REL), ignore=shutil.ignore_patterns('jel_*.tsv', '__pycache__', 'kis_proba.py'))
    os.makedirs(os.path.join(r, 'konkordancia'))
    for n in os.listdir(os.path.join(K, 'konkordancia')):
        be, ki = os.path.join(K, 'konkordancia', n), os.path.join(r, 'konkordancia', n)
        if S and n == 'BDB_teljes_unabridged.tsv':     # a példahely-tábla generátora ennek minden szócikkét bejárja
            szukit(be, ki, S, 'Strong_padded')
        else:
            os.symlink(be, ki)
    os.makedirs(os.path.join(r, 'adat'))
    for n in os.listdir(os.path.join(K, 'adat')):
        be, ki = os.path.join(K, 'adat', n), os.path.join(r, 'adat', n)
        if n in SZUKITETT:                              # ezeket írhatja a lánc: mindig valódi fájl
            szukit(be, ki, S) if S else shutil.copy2(be, ki)
        elif os.path.isdir(be) or os.path.getsize(be) > 1500000:
            os.symlink(be, ki)
        else:
            shutil.copy2(be, ki)
    ido('%s: mappa kész' % nev)
    # a szűkített bemenetből újra a két származtatott tábla (különben a fejléc hash-e elavult), a MÓDOSÍTATLAN kódból; az
    # adatsoraik legyenek azonosak a teljes tábla ugyanazon soraival
    for t, szkript in (('bdb_szakasz_hu', 'eszkozok/bdb_jelolt/hu_illeszt.py'),
                       ('bdb_vers_jelentes', 'eszkozok/olvaso_szerver/bdb_vers_jelentes.py')) if S else ():
        ut = os.path.join(r, 'adat', t + '.tsv')
        with open(ut, encoding='utf-8') as f:
            ts = re.search(r'--ts (\S+)', f.readline()).group(1)
        regi = tabla(ut)[1]
        fut([sys.executable, szkript, '--ts', ts], r)
        uj = tabla(ut)[1]
        elter = set(map(tuple, regi)) ^ set(map(tuple, uj))
        ido('szűkített %s: %d sor, a bemenet soraitól eltér: %d' % (t, len(uj), len(elter)))
        for x in sorted(elter)[:6]:
            print('    eltér:', [v[:60] for v in x[:9]])
    return r


def commit(r):
    fut(['git', 'add', '-A', '-f', '.'], r)
    szulo = fut(['git', 'rev-parse', 'HEAD'], K).strip()
    fa = fut(['git', 'write-tree'], r).strip()
    c = fut(['git', '-c', 'user.name=proba', '-c', 'user.email=proba@localhost', 'commit-tree', fa, '-p', szulo,
             '-m', 'kis proba alapja'], r).strip()
    fut(['git', 'update-ref', 'HEAD', c], r)
    fut(['git', 'config', 'user.name', 'proba'], r)
    fut(['git', 'config', 'user.email', 'proba@localhost'], r)


def blokk(sh, kezd, veg):
    i = sh.index('\n' + kezd) + 1
    return sh[i:sh.index('\n' + veg, i) + 1]


def meghajto(r, nev, lepesek):
    with open(os.path.join(W, 'ujrafuttat.sh'), encoding='utf-8') as f:
        sh = f.read()
    m = os.path.join(D, 'm_' + nev)
    os.makedirs(m)
    fej = ('set -euo pipefail\nBE=' + K + '\nFA=%s\nM=%s\nW=$FA/%s\nREL=%s\nBEOLV=eszkozok/beolvaszto/beolvaszt.py\nTS=$(date +%%F)\n'
           'NAPLOK=(naplok/BEOLVASZTAS/bdb_pr/naplo.tsv naplok/BEOLVASZTAS/bdb_igehely/naplo.tsv)\n') % (r, m, REL, REL)
    fej += blokk(sh, 'ment() {', 'lep 1.') + 'hely() { :; }\n'
    ut = os.path.join(D, nev + '.sh')
    with open(ut, 'w', encoding='utf-8') as f:
        f.write(fej + lepesek(sh))
    return ut


def l3(sh):
    l2 = blokk(sh, 'lep 3.', 'lep 4.')
    harom = blokk(sh, 'lep 4.', 'lep 5.')
    ciklus = harom[harom.index('\nfor par in') + 1:harom.index('\ndone\n') + 6]
    # `if` feltételében a `set -e` nem hatna: a 2. lépés ezért külön alhéjban fut, a kódja utána olvasva
    ketto = ('PROBA_ALAP=$(git -C "$FA" rev-parse HEAD)\nKEZD=$SECONDS\nset +e\n(\nset -e\n' + l2 + ')\nKOD=$?\nset -e\n'
            'if [ $KOD = 0 ]; then echo "2. LEPES: RENDBEN ($((SECONDS-KEZD)) s)"; else echo "2. LEPES: MEGALLT, kod $KOD '
            '($((SECONDS-KEZD)) s)"; git -C "$FA" reset -q --hard "$PROBA_ALAP"; fi\n')
    if a.lepes == '3':
        ketto = 'PROBA_ALAP=$(git -C "$FA" rev-parse HEAD)\n'
    return (ketto + 'KEZD=$SECONDS\n' + harom +
            'head -3 "$W"/csere/ki23_7_kivetelek.tsv "$W"/csere/h0423_szorend.tsv | cut -c1-200\n'
            'echo "ALAP_COMMIT=$ALAP_COMMIT"; grep -ohP "\\balap(?:-commit)?[=:]\\s*[0-9a-f]{7,40}" "$W"/csere/ki23_7_kivetelek.tsv "$W"/csere/h0423_szorend.tsv\n'
            'git -C "$BE" cat-file -e "$ALAP_COMMIT^{commit}" && echo "az alap-commit a bemeneti repoban megvan"\n'
            'for f in ki23_7_kivetelek h0423_szorend; do cp "$W/csere/$f.tsv" "$M/$f.beirt.tsv"; done\n'
            'cat "$M"/beolvaszt_ki23_7.log "$M"/beolvaszt_ki23_7h.log | tail -40\nls "$M"/elutasitott_* 2>/dev/null || true\n'
            'git -C "$FA" diff --stat "$PROBA_ALAP" HEAD -- adat naplok/BEOLVASZTAS/bdb_igehely/mert_szorend.tsv\n'
            'python "$W/cellak.py" "$FA"\necho "3. LEPES: RENDBEN ($((SECONDS-KEZD)) s)"\n'
            'echo "=== ures lista probaja (masodik generalas a beiras utan)"\n'
            'python "$W/h0423_csere.py" --gyoker "$FA" --alap "$ALAP_COMMIT"\n'
            'python "$W/kivetel_csere.py" --gyoker "$FA" --alap "$ALAP_COMMIT"\n' + ciklus)


def l4(sh):
    negy = blokk(sh, 'lep 2.', 'lep 3.').replace('rm -rf "${ATV:?}"\n', '')
    return 'KEZD=$SECONDS\n' + negy + 'cat "$M/atvaltas.log"\necho "4. LEPES: RENDBEN ($((SECONDS-KEZD)) s)"\n'


def osszevet_listak(r, S):
    """A kis próba listái a teljes futás listáinak ugyanazon szócikkeivel."""
    for nev, el in (('atvaltas_tabla.tsv', ('sor_hash',)), ('atvaltas_cikk.tsv', ('cikk_hash',)), ('atvaltas_nyitott.tsv', ())):
        k = []
        for ut in (os.path.join(W, nev), os.path.join(r, REL, nev)):
            k.append({tuple(v for o, v in x.items() if o not in el) for x in szotarak(ut) if x['strong'] in S})
        regi, uj = k
        print('%s: a teljes lista e szócikkeire %d sor, a kis próba %d; csak a teljesben %d, csak a kicsiben %d' % (
            nev, len(regi), len(uj), len(regi - uj), len(uj - regi)))
        for cim, h in (('csak teljes', regi - uj), ('csak kicsi', uj - regi)):
            for x in sorted(h)[:8]:
                print('   ', cim, [v[:90] for v in x])


def nyitott_ellenorzes(r):
    """A kimaradó (nyitott / téves) számok a táblában és a két cikk-képben."""
    vj = szotarak(os.path.join(r, 'adat/bdb_vers_jelentes.tsv'))
    kep = {}
    for n in ('elotte', 'utana'):
        with open(os.path.join(D, 'm_r4', 'atv', 'kep_%s.json' % n), encoding='utf-8') as f:
            kep[n] = json.load(f)['cikk']
    for st, sz, rx in (('H0269', '35', r'5:1[0-9]'), ('H1431', '58', r'5:1[345]'), ('H3045', '107', r'13:(4|14)(?!\d)'),
                       ('H4671', '7', r'13:[389](?!\d)'), ('H6440', '26', r'3[45]:29'), ('H6440', '27', r'3[45]:35|, 35(?!\d)'),
                       ('H8127', '53', r'5:1[45]'), ('H8382', '5', r'[45]:[23](?!\d)'), ('H3823', '3', r'5:[67](?!\d)')):
        for x in vj:
            if x['strong'] == st and x['sorszam'] == sz:
                print('%s/%s tábla: mt=%s károli=%s (%s)' % (st, sz, x['mt_vers'], x['karoli_vers'] or '—', x['vers_feloldas']))
        for n in ('elotte', 'utana'):
            t = kep[n].get(st, '')
            talal = [re.sub(r'\s+', ' ', t[max(0, m.start() - 12):m.end() + 28]) for m in re.finditer(rx, t)]
            print('    cikk %s: %s' % (n, talal[:4]))


def foltok_teljes():
    """A négy folt egymás után, írás nélkül a bemeneten: az érintett fájlok másolatán."""
    cel = os.path.join(D, 'foltok')
    os.makedirs(cel)
    for nev in ('atvaltas', 'cimke', 'olvaso_elrejt'):
        ut = os.path.join(W, 'folt', nev + '.patch')
        with open(ut, encoding='utf-8') as f:
            fajlok = re.findall(r'(?m)^diff --git a/(\S+) ', f.read())
        for x in fajlok:
            if not os.path.exists(os.path.join(cel, x)) and os.path.exists(os.path.join(K, x)):
                os.makedirs(os.path.dirname(os.path.join(cel, x)), exist_ok=True)
                shutil.copy2(os.path.join(K, x), os.path.join(cel, x))
        for parancs in (['git', 'apply', '--check', '-v', ut], ['git', 'apply', '--whitespace=nowarn', ut]):
            res = subprocess.run(parancs, cwd=cel, capture_output=True, env=dict(ENV, GIT_CEILING_DIRECTORIES=D))
            if res.returncode:
                print('folt %s: NEM megy fel: %s' % (nev, res.stderr.decode()[-1500:]))
                break
        else:
            print('folt %s: felmegy a bemenet %d fájljára' % (nev, len(fajlok)))


def alap_probak():
    """A négy csere-generátor --alap kapcsolója: a kettő a 3. lépésben fut; a jel_csere és a kieses_csere itt csak a súgóig."""
    for n in ('jel_csere.py', 'kieses_csere.py', 'kivetel_csere.py', 'h0423_csere.py'):
        with open(os.path.join(W, n), encoding='utf-8') as f:
            kod = f.read()
        compile(kod, n, 'exec')
        print('--alap %s: %s' % (n, "add_argument('--alap'" in kod))


CELLAK = '''import sys
sys.stdout.reconfigure(encoding='utf-8')
for rel, mezo, kulcsok in (
        ('adat/bdb_szakaszok.tsv', 'szoveg', {('H3334', '4'), ('H3334', '8'), ('H0423', '2')}),
        ('adat/forditasok.tsv', 'forditas_hu', {('H3334', 'sz4'), ('H3334', 'sz8'), ('H0423', 'sz2')})):
    fej = None
    with open(sys.argv[1] + '/' + rel, encoding='utf-8', newline='') as f:
        for x in f:
            if x.startswith('#'):
                continue
            m = x.rstrip('\\r\\n').split('\\t')
            if fej is None:
                fej = m
                continue
            d = dict(zip(fej, m))
            k = (d['strong'], d.get('sorszam') or d.get('jelentes_szam'))
            if k in kulcsok and d.get('szotar', 'BDB') == 'BDB' and d.get('mezo', 'forditas_hu') == 'forditas_hu':
                s = d[mezo]
                for jel in ('1Sam', '1Sám', '2Chr', '2Krón', '2Ch', '24:41'):
                    i = s.find(jel)
                    if i >= 0:
                        print('  %s %s %s: …%s…' % (rel[5:-4], k[0], k[1], s[max(0, i - 75):i + 14]))
'''


def lenyomat():
    h = hashlib.sha1(fut(['git', 'status', '--porcelain'], K).encode())
    h.update(fut(['git', 'rev-parse', 'HEAD'], K).encode())
    for m in ('adat', 'konkordancia', 'eszkozok', 'naplok'):
        for gy, _, fajlok in sorted(os.walk(os.path.join(K, m))):
            for n in sorted(fajlok):
                s = os.lstat(os.path.join(gy, n))
                h.update(('%s/%s %d %d' % (gy, n, s.st_size, s.st_mtime_ns)).encode())
    return h.hexdigest()


def meret(ut):
    return fut(['du', '-sm', ut], '/').split()[0]


if os.path.exists(D):
    raise SystemExit('HIBA: a mappa már létezik: %s' % D)
os.makedirs(D)
elotte = lenyomat()
try:
    repok, futok = {}, {}
    if a.lepes in ('mind', '4'):
        S = set(strongok())
        ido('szócikk (4. lépés): %d (%s)' % (len(S), ' '.join(sorted(S))))
        repok['r4'] = epit('r4', S)
        foltok_teljes()
        alap_probak()
    if a.lepes != '4':
        repok['r3'] = epit('r3', None)
        with open(os.path.join(repok['r3'], REL, 'cellak.py'), 'w', encoding='utf-8') as f:
            f.write(CELLAK)
    for nev in sorted(repok):
        commit(repok[nev])
        ut = meghajto(repok[nev], nev, l3 if nev == 'r3' else l4)
        futok[nev] = subprocess.Popen(['bash', ut], stdout=open(os.path.join(D, nev + '.log'), 'w'),
                                      stderr=subprocess.STDOUT, env=ENV)
    csucs = int(meret(D))
    ido('%s elindult, mappa: %d MB' % (', '.join(sorted(futok)), csucs))
    while any(x.poll() is None for x in futok.values()):
        time.sleep(5)
        csucs = max(csucs, int(meret(D)))
    for nev, x in sorted(futok.items()):
        print('\n########## %s (kód %d)' % (nev, x.returncode))
        with open(os.path.join(D, nev + '.log'), encoding='utf-8', errors='replace') as f:
            print(f.read())
    bukott = sorted(n for n, x in futok.items() if x.returncode)
    ido('lépések kész; a mappa csúcsa kb. %d MB' % csucs)
    if 'r4' in futok and futok['r4'].returncode == 0:
        osszevet_listak(repok['r4'], S)
        nyitott_ellenorzes(repok['r4'])
finally:
    print('a bemenet változatlan: %s' % (lenyomat() == elotte))
    if not a.megtart:
        shutil.rmtree(D)
    ido('vége')
if bukott:
    sys.exit('BUKOTT: %s' % ', '.join(bukott))
