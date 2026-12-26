"""lap_nevsor.py — a KI23.7 nem írható (nyitott) helyei közül a négy lap szavaira esők, név szerint (lap_nevsor.tsv, LAP_NEVSOR.md).

  python lap_nevsor.py --gyoker <állapot> --listak <bdb_jel listamappa>                 # kész listákból (a lánc vége: <munka>/fa és
                                                                                        #   <munka>/fa/naplok/BEOLVASZTAS/bdb_jel)
  python lap_nevsor.py --gyoker <állapot> --listak <m> --futtat --munka <új mappa>      # a listákat átfedő mappán újraszámolja
        [--listak-x11a <jelek.py-lista --eredeti nélküli változata: az X11 kérdéses helyeinek jelöléséhez>] [--elozo <régi nyitva.tsv>]

`--futtat`: az állapotra symlinkekkel átfedő mappa (valódi csak az eszkozok/beolvaszto két alaki táblája és a
naplok/BEOLVASZTAS/{bdb_jel,bdb_igehely}); benne vak_meres.py, jel_csere.py --tablak, patch, jel_csere.py, kieses.py,
kieses_csere.py. A `--listak` jel_*.tsv-jét a jelek.py-nak ugyanezen az állapoton kell előállítania (a script ellenőrzi a hash-t).
Az állapotba semmi nem íródik. Írás: csak ez a mappa (lap_nevsor.tsv, LAP_NEVSOR.md) és a --munka."""
import argparse
import collections
import datetime
import os
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
from kozos import ITT, fajl_hash, ir, szotarak, tabla  # noqa: E402
import jel_csere as JC  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

EN, FO = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
REL = 'naplok/BEOLVASZTAS'
LAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')
NEVES = []
# ezek a csere/ki23_7_nyitva.tsv-ből jönnek a táblába (a döntés utáni okkal); a „Megnevezett helyek” is onnan veszi őket
NEVES_NYITVA = ('H6307', 'H8130', 'H6808', 'H5265')
# (strong, a vers-hivatkozás sorszáma a bdb_vers_jelentes.tsv-ben — nem szakaszszám —, a szótárban álló, helyes) — az OLVASAS_70 nyolc téves sora
TEVES = [('H0269', '35', '5:12', '5:1'), ('H1431', '58', '5:15', '5:13'), ('H3045', '107', '13:14', '13:4'), ('H4671', '7', '13:8', '13:3'),
         ('H6440', '26', '35:29', '34:29'), ('H6440', '27', '35:35', '34:35'), ('H8127', '53', '5:15', '5:14'), ('H8382', '5', '5:2', '4:2')]
FAJTA = ['rövidítőjel', 'rövidítőjel, csak a vak minta pótlására vár', 'I1/J1 (zárójel előtti szóköz, jelsorrend)', 'kiesés/írásjel (X3, X6–X10)', 'rafe és belső számláló (X4, X5)',
         'versszám-átváltás', 'egyéb, név szerint']
FEJ = ['lap', 'szo_szerepe', 'strong', 'nyelv', 'szakasz', 'csoport', 'ok', 'regi', 'uj', 'kornyezet', 'x11_kerdeses']


def fut(parancs, cwd, **kw):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8', GIT_OPTIONAL_LOCKS='0')
    env.setdefault('PARDES_TANU_BDB', os.path.expanduser('~/tanu_archivum/pardes_tanu/bdb/api'))
    r = subprocess.run(parancs, cwd=cwd, env=env, capture_output=True, **kw)
    if r.returncode:
        raise SystemExit('HIBA (%s):\n%s\n%s' % (' '.join(parancs), r.stdout.decode('utf-8', 'replace')[-2000:],
                                                r.stderr.decode('utf-8', 'replace')[-3000:]))
    return r.stdout.decode('utf-8', 'replace')


def atfed(forras, cel, valodi):
    """`cel` = `forras` symlinkekkel; a `valodi` alatti útvonalak mappái valódiak, a megnevezett fájlok másolatok."""
    os.makedirs(cel)
    for n in os.listdir(forras) if os.path.isdir(forras) else ():
        alatta = [v[1:] for v in valodi if v[0] == n]
        f, c = os.path.join(forras, n), os.path.join(cel, n)
        if not alatta:
            os.symlink(f, c)
        elif [] in alatta:
            if os.path.isfile(f):
                shutil.copyfile(f, c)
        else:
            atfed(f, c, alatta)


def futtat(gyoker, listak, munka):
    if os.path.exists(munka):
        if not os.path.exists(os.path.join(munka, '.lap_nevsor')):
            raise SystemExit('HIBA: a --munka létezik és nem ennek a szkriptnek a mappája: %s' % munka)
        shutil.rmtree(munka)        # a symlinkeket törli, a céljukat nem követi
    jel, ig = REL + '/bdb_jel', REL + '/bdb_igehely'
    atfed(gyoker, munka, [p.split('/') for p in ('eszkozok/beolvaszto/alaki_mintak.tsv', 'eszkozok/beolvaszto/alaki_iteletek.tsv', jel, ig)])
    open(os.path.join(munka, '.lap_nevsor'), 'w').close()
    w = os.path.join(munka, *jel.split('/'))
    os.makedirs(os.path.join(w, 'csere'))
    os.makedirs(os.path.join(munka, *ig.split('/')))
    shutil.copyfile(os.path.join(ITT, '..', 'bdb_igehely', 'lap_nyitott.py'), os.path.join(munka, ig, 'lap_nyitott.py'))
    for n in os.listdir(ITT):
        if n.endswith('.py'):
            shutil.copyfile(os.path.join(ITT, n), os.path.join(w, n))
    for n in ('vak', 'folt'):
        shutil.copytree(os.path.join(ITT, n), os.path.join(w, n))
    for n in os.listdir(listak):
        if n.endswith(('.tsv', '.md')):
            shutil.copyfile(os.path.join(listak, n), os.path.join(w, n))
    shutil.copyfile(os.path.join(listak, 'csere', 'ki23_7_nyitva.tsv') if os.path.exists(os.path.join(listak, 'csere', 'ki23_7_nyitva.tsv'))
                    else os.path.join(ITT, 'csere', 'ki23_7_nyitva.tsv'), os.path.join(w, 'csere', 'ki23_7_nyitva.tsv'))
    py = lambda *a: fut([sys.executable, os.path.join(w, a[0])] + list(a[1:]), munka)  # noqa: E731
    py('vak_meres.py')
    py('jel_csere.py', '--gyoker', munka, '--tablak')
    folt = os.path.join(w, 'folt', 'alaki_tablak.patch')
    with open(folt, 'rb') as f:
        be = f.read().replace(b'\r\n', b'\n')
    cel = [os.path.join(munka, 'eszkozok', 'beolvaszto', n) for n in ('alaki_mintak.tsv', 'alaki_iteletek.tsv')]
    if any(os.path.islink(c) for c in cel):
        raise SystemExit('HIBA: az alaki tábla symlink maradt')
    fut(['patch', '-p1', '-N', '--no-backup-if-mismatch'], munka, input=be)
    print(py('jel_csere.py', '--gyoker', munka).strip())
    print(py('kieses.py', '--gyoker', munka).split('\n')[0])
    print(py('kieses_csere.py', '--gyoker', munka).split('\n')[0])
    return w


def szakasz_of(kulcs):
    m = re.search(r'(sorszam|jelentes_szam)=([^|]+)', kulcs)
    if not m:
        return ''
    return ('sz' if m.group(1) == 'sorszam' else '') + m.group(2)


def strong_of(kulcs):
    m = re.search(r'strong=(H\d+)', kulcs)
    return m.group(1) if m else ''


NY = {EN: 'angol', FO: 'magyar'}


def kulcs4(r):
    return r['tabla'], r['kulcs'], r['elofordulas'], r['regi']


def fajta(cs):
    if cs.startswith(('I1', 'J1')):
        return FAJTA[2]
    if re.match(r'X(3|6|7|8|9|10)\b', cs):
        return FAJTA[3]
    if re.match(r'X[45]\b', cs):
        return FAJTA[4]
    if cs.startswith('átváltás'):
        return FAJTA[5]
    if cs.startswith(('név szerint', 'ki23_7')):
        return FAJTA[6]
    return FAJTA[1] if cs == 'kapu_minta' else FAJTA[0]


def gyujt(a, w):
    """A nyitott helyek: szótárak (strong, nyelv, szakasz, csoport, ok, regi, uj, kornyezet, x11); és a frissesség-jegyzet."""
    G, ki, megj = a.gyoker, [], []
    fej = open(os.path.join(w, 'jel_felretett.tsv'), encoding='utf-8').readline()
    for rel in (EN, FO):
        if '%s@%s' % (rel, fajl_hash(G, rel)[:12]) not in fej:
            if a.futtat:
                raise SystemExit('HIBA: a jel_*.tsv nem ennek az állapotnak a listája (%s): futtasd a jelek.py-t' % rel)
            megj.append('jel_*.tsv: korábbi állapot listája (%s hash-e eltér; a lánc végén ez a várt: a listák az írás előtt készültek)' % rel)
    x11a = None
    if a.listak_x11a:
        x11a = {kulcs4(r) + (r['uj'],) for r in szotarak(a.listak_x11a, 'jel_valtozasok.tsv')}

    def add(strong, nyelv, sz, cs, ok, regi='', uj='', korny='', x11='nem'):
        ki.append(dict(strong=strong, nyelv=nyelv, szakasz=sz, csoport=cs, ok=ok, regi=regi, uj=uj, kornyezet=korny, x11=x11))

    def x11(r, cs):
        if not cs.startswith('X11'):
            return 'nem'
        return 'ismeretlen' if x11a is None else 'igen' if kulcs4(r) + (r['uj'],) in x11a else 'nem'

    alap = re.search(r'alap=([0-9a-f]+)', ''.join(open(os.path.join(w, 'csere', 'rovidites_nyitva.tsv'), encoding='utf-8').readlines()[:2]))
    head = JC.modulok(os.path.abspath(G))[0].commit_sha(G, 'HEAD')
    megj.append('rovidites_nyitva.tsv: alap %s, az állapot HEAD-je %s' % (alap.group(1)[:9] if alap else '?', head[:9]))
    for r in szotarak(w, 'csere/rovidites_nyitva.tsv'):
        add(strong_of(r['kulcs']), NY[r['tabla']], szakasz_of(r['kulcs']), r['okkod'], r['ok'], r['regi'], r['uj'], r['kornyezet'],
            x11(r, r['okkod']))

    # X3–X10: ami a kiesés-listában írható (vagy már jelölt), nem nyitott; a nyitott kiesés oka a sorhoz kerül
    kz = szotarak(w, 'csere/kieses_nyitva.tsv')
    ksor = {kulcs4(r): r for r in kz}
    igazolt = {kulcs4(r) for r in szotarak(w, 'kieses_igazolt.tsv')}
    irhato = igazolt - set(ksor)
    jelolt = {k for k, r in ksor.items() if r['allapot'] != 'nyitva'}
    kimarad = collections.Counter()
    jn = szotarak(w, 'jel_nyitott.tsv')
    for r in jn:
        cs = r['csoport']
        if not re.match(r'X(3|4|5|6|7|8|9|10)\b', cs):
            continue
        k = kulcs4(r)
        if k in irhato or k in jelolt:
            kimarad['írható „[…]”' if k in irhato else 'már jelölt'] += strong_of(r['kulcs']) in a.szavak
            continue
        kk = ksor.get(k)
        add(strong_of(r['kulcs']), NY[r['tabla']], szakasz_of(r['kulcs']), cs.split(':')[0],
            cs + ('; kiesés: ' + kk['ok'] + ' (' + kk['hianyzo_szo'] + ')' if kk else ''), r['regi'], r['uj'], r['kornyezet'])
    if not set(ksor) <= {kulcs4(r) for r in jn}:
        raise SystemExit('HIBA: a kieséslista olyan helyet ad, amely a jel_nyitott.tsv-ben nincs')
    megj.append('a négy lap szavain a X3–X10 sorokból kimaradt, mert nem nyitott: %s' % (dict(kimarad) or 'semmi'))

    for r in szotarak(w, 'csere/ki23_7_nyitva.tsv'):
        for sz in r['szakasz'].split(','):
            add(r['strong'], '—', 'sz' + sz.strip(), 'ki23_7_nyitva', '%s: %s' % (r['mi'], r['ok']))
    with open(os.path.join(w, 'atvaltas_nyitott.tsv'), encoding='utf-8') as f:
        af = f.readline()
    frissek = all('%s@%s' % (rel, fajl_hash(G, rel)[:12]) in af for rel in (EN, FO))
    megj.append('atvaltas_nyitott.tsv: %s' % ('friss' if frissek else 'NEM FRISS (korábbi állapot táblahash-eivel; az átváltás nem futott újra)'))
    V = {(r['strong'], r['sorszam']): r for r in szotarak(G, 'adat/bdb_vers_jelentes.tsv')}

    def szak(s, n):
        x = V[s, n]['szakasz_sorszam']
        return 'sz' + x if x else '—'

    for r in szotarak(w, 'atvaltas_nyitott.tsv'):
        if V[r['strong'], r['sorszam']]['nyers'] != r['nyers']:
            raise SystemExit('HIBA: az atvaltas_nyitott.tsv hivatkozás-sorszáma elcsúszott: %s %s' % (r['strong'], r['sorszam']))
        add(r['strong'], 'angol', szak(r['strong'], r['sorszam']), 'átváltás nyitott' + ('' if frissek else ' (nem friss)'),
            'vers_feloldas=%s; MT %s' % (r['vers_feloldas'], r['mt_vers']), r['nyers'], r['karoli_vers'])

    for s, sz, mi in NEVES:
        add(s, '—', sz, 'név szerint: %s' % s, mi)
    add('H3823', 'angol', szak('H3823', '3'), 'név szerint: H3823', 'Én 5:6 nem eldönthető (OLVASAS_70); hivatkozás-sorszám 3', '5:6')
    for s, n, rossz, jo in TEVES:
        mt = V[s, n]['mt_vers']
        if mt.endswith(' ' + jo):       # a KI23.5 javította a számot: a sor átváltást kapott, nem nyitott
            if not V[s, n]['karoli_vers']:
                raise SystemExit('HIBA: javított szám átváltás nélkül: %s %s' % (s, n))
            continue
        allapot = 'az állapotban ma is %s (helyes: %s)' % (mt, jo)
        add(s, 'angol', szak(s, n), 'név szerint: OLVASAS_70 téves', 'hivatkozás-sorszám %s; átváltásból kimarad; %s' % (n, allapot),
            rossz, jo)
    return ki, megj, kz


def rovid(s, n=70):
    s = s.replace('|', '¦')
    return s if len(s) <= n else s[:n - 1] + '…'


def fo():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--gyoker', required=True)
    p.add_argument('--listak', required=True)
    p.add_argument('--listak-x11a')
    p.add_argument('--futtat', action='store_true')
    p.add_argument('--munka')
    p.add_argument('--elozo', help='korábbi rovidites_nyitva.tsv az összevetéshez')
    a = p.parse_args()
    os.environ['GIT_OPTIONAL_LOCKS'] = '0'
    a.gyoker, a.listak = os.path.abspath(a.gyoker), os.path.abspath(a.listak)
    if a.futtat:
        if not a.munka:
            raise SystemExit('HIBA: --futtat mellé --munka kell')
        w = futtat(a.gyoker, a.listak, os.path.abspath(a.munka))
    else:
        w = a.listak
    SZ = JC.lap_szavak(a.gyoker)
    a.szavak = SZ
    helyek, megj, kz = gyujt(a, w)
    mind = [h for h in helyek if h['csoport'] == 'név szerint: OLVASAS_70 téves']
    helyek = [h for h in helyek if h['strong'] in SZ]
    for i, h in enumerate(helyek):
        h['id'] = i
    sorok = [dict(h, lap=m, szerep=SZ[h['strong']][m]) for h in helyek for m in SZ[h['strong']]]
    rend = lambda s: (LAPOK.index(s['lap']), s['szerep'] != 'gerinc', s['strong'], FAJTA.index(fajta(s['csoport'])),  # noqa: E731
                      [int(x) for x in re.findall(r'\d+', s['szakasz'])], s['nyelv'], s['id'])
    sorok.sort(key=rend)
    forras = 'lap_nevsor.py + %s; állapot %s@%s, %s@%s' % (
        'csere/rovidites_nyitva.tsv, jel_nyitott.tsv, kieses_nyitva.tsv, ki23_7_nyitva.tsv, atvaltas_nyitott.tsv, lap_nyitott.py szavak()'
        + (' (a listák ebben a futásban átfedő mappán újraszámolva)' if a.futtat else ''),
        EN, fajl_hash(a.gyoker, EN)[:12], FO, fajl_hash(a.gyoker, FO)[:12])
    scope = 'a négy lap (%s) szavaira eső nem írható KI23.7-helyek; állapot: %s' % (', '.join(LAPOK), a.gyoker)
    ir('lap_nevsor.tsv', scope, FEJ, [[s['lap'], s['szerep'], s['strong'], s['nyelv'], s['szakasz'], s['csoport'], s['ok'], s['regi'],
                                      s['uj'], s['kornyezet'], s['x11']] for s in sorok], forras)

    lemma = {r[0]: r[1] for r in tabla(a.gyoker, 'konkordancia/Strong_szotar.tsv')[1] if len(r) > 1}
    nev = lambda s: '%s %s' % (lemma.get(s, '?'), s)  # noqa: E731
    gerinc_id = {s['id'] for s in sorok if s['szerep'] == 'gerinc'}
    rov = [h for h in helyek if fajta(h['csoport']) in FAJTA[:2]]
    minta = [h for h in helyek if fajta(h['csoport']) == FAJTA[1]]
    rovg = [h for h in rov if h['id'] in gerinc_id]
    nrov_all = sum(1 for r in szotarak(w, 'csere/rovidites_nyitva.tsv') if not r['okkod'].startswith(('I1', 'J1')))
    md = ['# KI23.7 — a négy lap szavaira eső nyitott BDB-helyek', '',
          '**Mért: %d egyszeri nem írható hely esik a négy lap szavaira (ebből %d rövidítőjel; a gerinc-szavakon %d, ebből %d rövidítőjel); '
          'a teljes BDB %d nyitott rövidítőjeléből. Ebből %d rövidítőjelből %d (gerincen %d) csak azért nyitott, mert a vak minta 50 sor alá '
          'esett.**' % (len(helyek), len(rov), len(gerinc_id), len(rovg), nrov_all, len(rov), len(minta),
                       sum(h['id'] in gerinc_id for h in minta)), '',
          '*Proveniencia: scope=%s | forras=%s | ts=%s*' % (scope, forras, datetime.date.today()), '',
          'Generált (lap_nevsor.py), kézzel nem szerkeszthető. Egy sor = egy hely (szótárrész + előfordulás); a tételes lista: `lap_nevsor.tsv`. '
          '`gerinc` = a motívum előfordulás-tábláiban álló Strong, `lapon` = csak a generált lapon említett.', '']
    md += ['## Összesítő', '', '| Fajta | %s | egyszer (több lap egyszer) | ebből több lapra esik |' % ' | '.join(LAPOK),
           '|---|' + '---|' * (len(LAPOK) + 2)]
    tobb = {i for i, n in collections.Counter(s['id'] for s in sorok).items() if n > 1}
    for f in FAJTA + [None]:
        s_ = [s for s in sorok if f is None or fajta(s['csoport']) == f]
        cellak = ['%d (g %d)' % (sum(s['lap'] == m for s in s_), sum(s['lap'] == m and s['szerep'] == 'gerinc' for s in s_)) for m in LAPOK]
        md.append('| %s | %s | %d | %d |' % (f or '**Összesen**', ' | '.join(cellak), len({s['id'] for s in s_}),
                                           len({s['id'] for s in s_} & tobb)))
    md += ['', '(g N) = ebből gerinc-szón. Az „egyszer” oszlopban a gerinc az, ami bármelyik lapon gerinc.', '',
           '### Csoportkódonként (egyszer számolva)', '', '| Csoport | angol | magyar | — | gerinc |', '|---|---|---|---|---|']
    kod = lambda h: h['csoport'] if not h['csoport'].startswith('név') else 'név szerint'  # noqa: E731
    for c in sorted({kod(h) for h in helyek}):
        h_ = [h for h in helyek if kod(h) == c]
        md.append('| %s | %d | %d | %d | %d |' % (c, sum(h['nyelv'] == 'angol' for h in h_), sum(h['nyelv'] == 'magyar' for h in h_),
                                               sum(h['nyelv'] == '—' for h in h_), sum(h['id'] in gerinc_id for h in h_)))
    md += ['', 'X11 kérdéses (külön vak mintára vár; a lazább jelek.py-futásban írható): %d hely.'
           % sum(h['x11'] == 'igen' for h in helyek), '', '## Megnevezett helyek', '']
    nyitvan = [(r['strong'], 'sz' + r['szakasz'], '%s: %s' % (r['mi'], r['ok']))
               for r in szotarak(w, 'csere/ki23_7_nyitva.tsv') if r['strong'] in NEVES_NYITVA]
    for s, sz, mi in NEVES + nyitvan + [('H3823', 'hiv. 3', 'Én 5:6 nem eldönthető')] + [(s, 'hiv. ' + n, 'OLVASAS_70 téves') for s, n, _r, _j in TEVES]:
        lapok = ', '.join('%s (%s)' % x for x in sorted(SZ.get(s, {}).items())) or 'egyik lap szava sem'
        extra = [h['ok'] for h in helyek if h['strong'] == s and h['csoport'] == 'név szerint: OLVASAS_70 téves' and 'sorszám %s;' % sz[5:] in h['ok']]
        if mi == 'OLVASAS_70 téves' and all(s != x['strong'] or 'sorszám %s;' % sz[5:] not in x['ok'] for x in mind):
            mi = 'OLVASAS_70 téves volt; a KI23.5 javította a számot, átváltást kapott'
        md.append('- %s %s — %s: %s%s' % (nev(s), sz, mi, lapok, '; ' + extra[0] if extra else ''))
    md += ['', '## Frissesség', ''] + ['- ' + m for m in megj] + [
        '- kieses_nyitva.tsv: %s; a teljes BDB-ben %d nyitott, %d már jelölt.' % (
            'ebben a futásban a mai állapotra újraszámolva (a jelek beírása ELŐTT; a lánc a jelek utáni állapoton futtatja)' if a.futtat
            else 'a --listak mappából', sum(r['allapot'] == 'nyitva' for r in kz), sum(r['allapot'] != 'nyitva' for r in kz))]
    if a.elozo:
        md += osszevet(a, w, SZ)

    for m in LAPOK:
        md += ['', '## %s' % m]
        for szerep, cim in (('gerinc', 'Gerinc-szavak'), ('lapon', 'Csak a lapon említett szavak')):
            s_ = [s for s in sorok if s['lap'] == m and s['szerep'] == szerep]
            md += ['', '### %s — %s: %d hely' % (m, cim, len(s_)), '']
            if not s_:
                continue
            md += ['| Szó | szakaszok | rövidítőjel | rj. mintapótlás | I1/J1 | X3, X6–X10 | X4, X5 | átváltás | egyéb |', '|' + '---|' * 9]
            for st in sorted({s['strong'] for s in s_}):
                t = [s for s in s_ if s['strong'] == st]
                szk = sorted({s['szakasz'] for s in t}, key=lambda x: [int(n) for n in re.findall(r'\d+', x)] or [10 ** 6])
                md.append('| %s | %s | %s |' % (nev(st), ', '.join(szk), ' | '.join(
                    str(sum(fajta(s['csoport']) == f for s in t) or '') for f in FAJTA)))
        t = [s for s in sorok if s['lap'] == m and s['szerep'] == 'gerinc' and fajta(s['csoport']) in FAJTA[:2]]
        t.sort(key=lambda s: fajta(s['csoport']) != FAJTA[0])        # stabil: előbb az érdemben nyitottak
        nm = sum(fajta(s['csoport']) == FAJTA[1] for s in t)
        md += ['', '### %s — a gerinc-szavak rövidítőjel-sorai tételesen: %d (érdemben nyitott %d, mintapótlásra vár %d)'
               % (m, len(t), len(t) - nm, nm)]
        elozo = None
        for s in t:
            if (s['strong'], fajta(s['csoport'])) != elozo:
                md += ['', '**%s**%s' % (nev(s['strong']), ' — mintapótlásra vár' if fajta(s['csoport']) == FAJTA[1] else ''), '']
                elozo = s['strong'], fajta(s['csoport'])
            i = s['kornyezet'].find(s['regi'], max(0, min(40, len(s['kornyezet'])) - len(s['regi'])))
            i = max(i, 0)
            korny = s['kornyezet'][max(0, i - 25):i + len(s['regi']) + 20]
            md.append('- %s %s, %s%s: `%s` → `%s` — …%s…' % (s['szakasz'], s['nyelv'], s['csoport'], ' (X11 kérdéses)' if s['x11'] == 'igen' else '',
                                                        rovid(s['regi'], 30), rovid(s['uj'], 30), rovid(korny)))
    with open(os.path.join(ITT, 'LAP_NEVSOR.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(md) + '\n')
    print('\n'.join(md[:md.index('## Frissesség') + 40]))
    print('lap_nevsor.tsv: %d sor, %d egyszeri hely' % (len(sorok), len(helyek)))


def osszevet(a, w, SZ):
    """A korábbi rovidites_nyitva.tsv és a mai összevetése hely szerint (tábla, kulcs, régi, környezet)."""
    with open(a.elozo, encoding='utf-8') as f:
        fej = f.readline()
    L = [x.rstrip('\n').split('\t') for x in open(a.elozo, encoding='utf-8') if not x.startswith('#')]
    E = [dict(zip(L[0], x)) for x in L[1:]]
    M = szotarak(w, 'csere/rovidites_nyitva.tsv')
    ma_irt = collections.Counter()
    for c in szotarak(w, 'csere/rovidites_jel.tsv'):
        ma_irt[c['tabla'], c['kulcs'], c['regi']] += 1
    teljes = lambda r: (r['tabla'], r['kulcs'], r['regi'], r['kornyezet'])  # noqa: E731
    lapos = lambda r: strong_of(r['kulcs']) in SZ  # noqa: E731
    ce, cm = collections.Counter(map(teljes, E)), collections.Counter(map(teljes, M))
    ki = ['', '## Eltérés a korábbi listától', '', 'Korábbi: `%s` (%s).' % (a.elozo, re.sub(r'^.*(alap=\S+).*$', r'\1', fej.strip())), '',
          '| | teljes BDB | a négy lap szavain |', '|---|---|---|',
          '| korábbi nyitott (I1/J1-gyel) | %d | %d |' % (len(E), sum(map(lapos, E))),
          '| mai nyitott (I1/J1-gyel) | %d | %d |' % (len(M), sum(map(lapos, M)))]
    for cim, forras, mas in (('csak a mai listában', M, ce), ('csak a korábbiban', E, cm)):
        maradek = collections.Counter(mas)
        kul = []
        for r in forras:
            if maradek[teljes(r)]:
                maradek[teljes(r)] -= 1
            else:
                kul.append(r)
        ki.append('| %s (tábla+kulcs+régi+környezet) | %d | %d |' % (cim, len(kul), sum(map(lapos, kul))))
        for k, n in sorted(collections.Counter(r['okkod'] for r in kul).items()):
            ki.append('| – ebből %s | %d | %d |' % (k, n, sum(r['okkod'] == k and lapos(r) for r in kul)))
    kodok = sorted({r['okkod'] for r in E} | {r['okkod'] for r in M})
    ki += ['', '| okkód | korábbi (ebből lap) | mai (ebből lap) |', '|---|---|---|']
    for k in kodok:
        ki.append('| %s | %d (%d) | %d (%d) |' % (k, sum(r['okkod'] == k for r in E), sum(r['okkod'] == k and lapos(r) for r in E),
                                                sum(r['okkod'] == k for r in M), sum(r['okkod'] == k and lapos(r) for r in M)))
    return ki


if __name__ == '__main__':
    fo()
