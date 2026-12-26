"""regi_proba_meres.py — a nem héber (igehely-) cserék régi alakjának mérése (F241-KI23.5; ~/.pardes/zarolista_1515/REGI_PROBA_ALAK.md).

A `csere_ir.py` futtatja. A csere-lista minden `nem_keresheto` próbájú sorára megméri: a régi hivatkozás versében áll-e a szócikk szava (Strong-szám és
betűváz szerint), az újéban áll-e. Az adattáblákat a lista fejlécének `alap` commitjából olvassa, ezért a beírás után
újrafuttatva is ugyanazt adja. Adattáblát nem ír.
    python3 naplok/BEOLVASZTAS/bdb_igehely/regi_proba_meres.py        (kimenet: regi_proba_meres.tsv ugyanitt)
Próbafuttatás a mappán kívülről: KI235_ITT=<lánc mappája> KI235_KI=<kimeneti fájl>."""
import collections
import hashlib
import importlib.util
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True
ITT = os.environ.get('KI235_ITT') or os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
KI = os.environ.get('KI235_KI') or os.path.join(ITT, 'regi_proba_meres.tsv')
UT = 'naplok/BEOLVASZTAS/bdb_igehely/regi_proba_meres.tsv'
os.environ['KI235_GYOKER'] = REPO
sys.path.insert(0, ITT)
import kozos as K  # noqa: E402

with open(os.path.join(ITT, 'csere/ki23_5.tsv'), encoding='utf-8', newline='') as _f:
    _SOROK = _f.read().split('\n')
ALAP = next(m[1] for m in (re.match(r'# alap=([0-9a-f]{40})', s) for s in _SOROK) if m)
_tsv = K.tsv


def _alap_tsv(rel):
    """Az `adat/` tábláit a lista alap-commitjából adja."""
    if not rel.startswith('adat/'):
        return _tsv(rel)
    t = subprocess.run(['git', '-C', REPO, 'show', '%s:%s' % (ALAP, rel)], capture_output=True, check=True).stdout.decode('utf-8-sig')
    fej, ki = None, []
    for s in t.split('\n'):
        s = s.rstrip('\r')
        if not s or s.startswith('#'):
            continue
        m = s.split('\t')
        if fej is None:
            fej = m
            continue
        ki.append(dict(zip(fej, m + [''] * (len(fej) - len(m)))))
    return ki


K.tsv = _alap_tsv
import igehely as IG  # noqa: E402

_sp = importlib.util.spec_from_file_location('osszevet', os.path.join(REPO, 'naplok/BEOLVASZTAS/bdb_pr/megjelenites/osszevet.py'))
O = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(O)
HU = O.Hivatkozas(O.tahot())
MAC, VS, VB = K.macula(), K.versstrong(), K.versszavak()
CV = re.compile(r'(\d+):(\d+)')
MT = collections.defaultdict(set)
for _d in K.tsv('konkordancia/Karoli_versmegfeleltetes.tsv'):
    _a, _m = _d['igehely_karoli'], _d['igehely_mt']
    if re.fullmatch(r'\d+:\d+', _m):
        _m = _a.rpartition(' ')[0] + ' ' + _m
    if K.pv(_a) and K.pv(_m):
        MT[K.pv(_a)].add(K.pv(_m))


def kulcs(k):
    return dict(x.split('=', 1) for x in k.split('|'))


def lista():
    fej, ki = None, []
    for s in _SOROK:
        if not s or s.startswith('#'):
            continue
        m = s.split('\t')
        if fej is None:
            fej = m
            continue
        ki.append(dict(zip(fej, m)))
    return ki


def lejatszas(L):
    eredeti = {}
    for r in K.tsv('adat/bdb_szakaszok.tsv'):
        eredeti['adat/bdb_szakaszok.tsv', 'strong=%s|sorszam=%s' % (r['strong'], r['sorszam']), 'szoveg'] = r['szoveg']
    for r in K.tsv('adat/forditasok.tsv'):
        if r['szotar'] == 'BDB':
            eredeti['adat/forditasok.tsv', 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=%s'
                    % (r['strong'], r['entry_id'], r['jelentes_szam'], r['mezo']), 'forditas_hu'] = r['forditas_hu']
    most = {}
    for r in L:
        c = (r['tabla'], r['kulcs'], r['mezo'])
        t = most.get(c, eredeti.get(c))
        k, n = map(int, r['elofordulas'].split('/'))
        P = K.helyek(t, r['regi'])
        if len(P) != n:
            raise SystemExit('HIBA: k/n nem egyezik: %s %s %s' % (r['kulcs'], r['regi'], r['elofordulas']))
        p = P[k - 1]
        most[c] = t[:p] + r['uj'] + t[p + len(r['regi']):]
        r['_elott'], r['_utan'], r['_p'], r['_cella'] = t, most[c], p, c
    return most


def fejek(strong):
    ki = set()
    for n in K.strongok(strong):
        if n in IG.FO:
            ki.add(IG.FO[n])
    return {x for x in ki if len(x) >= 2}


def szo(strong, v):
    """'' ha a versben nincs; különben a talált mód."""
    if v not in MAC:
        return ''
    m = []
    if VS[v] & K.strongok(strong):
        m.append('Strong')
    F = fejek(strong)
    if F & VB[v] or {K.mater(f) for f in F if len(f) >= 3} & {K.mater(x) for x in VB[v] if len(x) >= 3}:
        m.append('betűváz')
    return '+'.join(m)


en_beirt = collections.defaultdict(dict)    # strong -> {sorszam: szöveg}
L = lista()
VEG = lejatszas(L)
VEG_EN = collections.defaultdict(dict)
for (t, k, m), v in VEG.items():
    if t.endswith('bdb_szakaszok.tsv'):
        VEG_EN[kulcs(k)['strong']][kulcs(k)['sorszam']] = v


def sor_nelkul(r):
    """A cella végállapota e sor nélkül. A lista cellánként hátulról előre halad: a sor helyét csak a mögötte álló (a szövegben
    előrébb eső) sorok tolják el."""
    p = r['_p'] + sum(len(q['uj']) - len(q['regi']) for q in CELLA[r['_cella']][r['_n'] + 1:] if q['_p'] < r['_p'])
    v = VEG[r['_cella']]
    if not v.startswith(r['uj'], p):
        raise SystemExit('HIBA: a sor nem áll a végállapotban: %s %s' % (r['kulcs'], r['uj']))
    return v[:p] + r['regi'] + v[p + len(r['uj']):]


CELLA = collections.defaultdict(list)
for _r in L:
    _r['_n'] = len(CELLA[_r['_cella']])
    CELLA[_r['_cella']].append(_r)


def jeloltje(tabla, kulcs_, regi, uj):
    return JELOLT.get((tabla, kulcs_, regi, uj))


# a csere-sor jelöltje: az angol sor és a magyar párja ugyanaz a jelölt
JELOLT = {(x['tabla'], x['kulcs'], x['regi'], x['uj']): tuple(x[o] for o in ('csoport', 'strong', 'sorszam', 'hanyadik', 'j_regi', 'j_uj'))
          for x in K.itt('valtozas.tsv')}


def refek(strong, csere):
    return [x[:3] for x in IG.verslista(strong, csere)]


def cv3(q):
    return (q[0],) + tuple(map(int, q[1].split(':')))


def valtozas(a, b, regi_szoveg):
    """A két hivatkozáslista különbsége; ha a csere saját számai is köztük vannak, csak azok."""
    a, b = collections.Counter(a), collections.Counter(b)
    regi, ujak = list((a - b).elements()), list((b - a).elements())
    sajat = {(int(x), int(y)) for x, y in CV.findall(regi_szoveg)}
    if any(x[1:] in sajat for x in regi):
        regi = [x for x in regi if x[1:] in sajat]
    return regi, ujak


def kulcsa(r):
    return (kulcs(r['kulcs'])['strong'], tuple(CV.findall(r['regi'])), tuple(CV.findall(r['uj'])),
            kulcs(r['kulcs']).get('sorszam') or kulcs(r['kulcs'])['jelentes_szam'][2:])


KELL = {kulcsa(r) for r in L if r['tabla'].endswith('forditasok.tsv') and 'nem_keresheto' in r['regi_proba']}
EN = collections.defaultdict(list)
for r in L:
    if not r['tabla'].endswith('bdb_szakaszok.tsv'):
        continue
    s, sn = kulcs(r['kulcs'])['strong'], kulcs(r['kulcs'])['sorszam']
    if 'nem_keresheto' in r['regi_proba'] or kulcsa(r) in KELL:
        cs = dict(en_beirt[s])
        cs[sn] = r['_elott']
        a = refek(s, cs)
        cs[sn] = r['_utan']
        regi, ujak = valtozas(a, refek(s, cs), r['regi'])
        # a végállapot e sor nélkül ↔ a végállapot (a kísérő könyvnév és a könyvet öröklő szám csak így mérhető)
        cs = dict(VEG_EN[s])
        r['_vegref'] = valtozas(refek(s, dict(cs, **{sn: sor_nelkul(r)})), refek(s, cs), r['regi'])
        if not regi and not ujak:
            regi, ujak = r['_vegref']
        r['_ref'] = (regi, ujak)
        EN[kulcsa(r)].append(r['_ref'])
    en_beirt[s][sn] = r['_utan']


def hu_ref(r):
    regi, ujak = valtozas([cv3(q) for q in HU.refs(r['_elott']).elements()], [cv3(q) for q in HU.refs(r['_utan']).elements()], r['regi'])
    if not regi and not ujak:
        regi, ujak = valtozas([cv3(q) for q in HU.refs(sor_nelkul(r)).elements()],
                              [cv3(q) for q in HU.refs(VEG[r['_cella']]).elements()], r['regi'])
    return regi, ujak


def leir(v):
    return K.st(v) if v[0] else '?? %d:%d' % v[1:]


def versleir(strong, v):
    if not v[0]:
        return 'ismeretlen könyv'
    if v not in MAC:
        return 'nincs ilyen vers'
    return szo(strong, v) or 'nincs benne'


HIANY = ('nincs ilyen vers', 'nincs benne', 'ismeretlen könyv')


def tanu_szavak(r):
    q = []
    for t in r['tanuk'].split(' ;; '):
        x = t.split('::', 3)
        if len(x) == 4 and x[0] in ('MACULA_HEBER', 'TAHOT') and x[2] == 'igazol':
            q += [w for w in map(K.betu, re.split(r'[\s\u05be/]+', x[3])) if len(w) >= 2]
    return q


def meres(r, strong, regi, ujak):
    """→ (eredmeny, mit_mert)"""
    rv = [versleir(strong, v) for v in regi]
    uv = [versleir(strong, v) for v in ujak]
    leiras = 'régi %s; új %s' % (', '.join('%s: %s' % (leir(v), x) for v, x in zip(regi, rv)) or '-',
                                 ', '.join('%s: %s' % (leir(v), x) for v, x in zip(ujak, uv)) or '-')
    regi_van = any(x not in HIANY for x in rv)
    uj_van = [x for x in uv if x not in HIANY]
    if regi and ujak and not regi_van and uj_van and not all(x == 'ismeretlen könyv' for x in rv):
        e = 'a szócikk szava a régi igehely(ek)en nincs, az újon ott van (Strong/betűváz)'
        if len(uj_van) < len(uv):
            e += ', de nem minden új helyen'
        if any(u in MT.get(o, ()) for o in regi for u in ujak):
            e += '; Károli/héber számozásváltás'
        return 'hibas', '%s: %s' % (e, leiras)
    if regi and not ujak and all(x == 'nincs ilyen vers' for x in rv) and not CV.search(r['uj']):
        return 'hibas', 'a régi igehely nem létezik, az új alak fejezetfelsorolás: %s' % leiras
    if regi and not ujak and all(x == 'nincs benne' for x in rv):
        fej = [int(x) for x in re.findall(r'(?<![\d:])\d+(?![\d:])', r['uj'])]
        if not CV.search(r['uj']) and len(fej) > 1:          # „13:14” → „13, 14”: két fejezet
            van = [next((v for v in MAC if v[:2] == (regi[0][0], f) and szo(strong, v)), None) for f in fej]
            if all(van):
                return 'hibas', 'a szócikk szava a régi igehelyen nincs, az új alak minden fejezetében áll (%s): %s' % (
                    ', '.join(map(leir, van)), leiras)
        marad = [(regi[0][0], int(c), int(x)) for c, x in CV.findall(r['uj'])]
        if marad and all(szo(strong, v) for v in marad):     # „16:18, 14” → „16:14”: az elhagyott vers a hibás
            return 'hibas', 'a szócikk szava az elhagyott igehelyen nincs, a megmaradón áll (%s): %s' % (
                ', '.join(map(leir, marad)), leiras)
    q = tanu_szavak(r)
    if q and regi and ujak:
        def benne(v):
            return v in MAC and any(w in VB[v] or w in ''.join(K.betu(m[2]) for sz in MAC[v] for m in sz) for w in q)
        if all(v[0] and not benne(v) for v in regi) and any(benne(v) for v in ujak):
            return 'hibas', 'a sor héber vers-tanújának szava a régi igehely(ek)en nincs, az újon ott van: %s' % leiras
    if regi and ujak and regi_van and not uj_van:
        return 'jo', 'a szócikk szava a régi igehelyen ott van, az újon nincs: %s' % leiras
    if not regi or not ujak:
        ok = 'a felismerő nem lát összevethető régi/új hivatkozást'
    elif regi_van:
        ok = 'a szócikk szava a régi igehelyen is áll'
    elif all(x == 'ismeretlen könyv' for x in rv):
        ok = 'a régi hely könyve ismeretlen'
    else:
        ok = 'a szócikk szava egyik igehelyen sincs'
    return 'nem_merheto', '%s: %s' % (ok, leiras)


bemenet = []
for p in ('konkordancia/TAHOT_kivonat.tsv', 'konkordancia/Karoli_versmegfeleltetes.tsv'):
    bemenet.append('%s@%s' % (p, K.fajl_hash(p)))
prov = 'scope=ki23_5 nem_keresheto sorok | forras=adat@%s + konkordancia/Macula_heber_*.tsv + %s | ts=%s' % (
    ALAP[:9], ' + '.join(bemenet), next(m[1] for m in (re.search(r'ts=(\S+)', s) for s in _SOROK[:3]) if m))
hanyadik = collections.Counter()
ANGOL = {}          # jelölt -> az angol sor `hibas` mérése
sorok, latott = [], set()
for r in L:
    if 'nem_keresheto' not in r['regi_proba']:
        continue
    s = kulcs(r['kulcs'])['strong']
    hu = r['tabla'].endswith('forditasok.tsv')
    if hu:
        kk = kulcsa(r)
        i = hanyadik[kk]
        hanyadik[kk] += 1
        E = EN.get(kk)
        regi, ujak = E[min(i, len(E) - 1)] if E else ([], [])
        if not regi or not ujak:
            regi, ujak = hu_ref(r)
    else:
        regi, ujak = r['_ref']
    e, mit = meres(r, s, regi, ujak)
    if e != 'hibas' and not hu:
        e2, mit2 = meres(r, s, *r['_vegref'])
        if e2 == 'hibas':
            e, mit = e2, 'a többi csere után: ' + mit2
    j = jeloltje(r['tabla'], r['kulcs'], r['regi'], r['uj'])
    if j and not hu and e == 'hibas':
        ANGOL[j] = mit
    elott = r['_elott'][:r['_p']]
    if e != 'hibas' and r['uj'] == ' ' + r['regi'] and r['regi'][0].isalnum() and elott[-1:].isdigit():       # „15:15Jer 8:2”
        e, mit = 'hibas', 'a régi alakban a könyvnév az előző versszámhoz tapad („%s%s”), az új alak szóközzel választja el; az igehely nem változik' % (
            elott.split()[-1], r['regi'])
    if e != 'hibas' and hu and j in ANGOL and r['regi'].strip() != r['uj'].strip():
        # folytatás alakú magyar szám („10-11, 13”): a pár az angol sor
        e, mit = 'hibas', 'az angol párjának mérése (ugyanaz a hivatkozás): ' + ANGOL[j]
    sk = hashlib.sha1('\x1f'.join(r[o] for o in ('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj')).encode('utf-8')).hexdigest()[:16]
    if sk in latott:
        raise SystemExit('HIBA: ismétlődő sorkulcs %s' % sk)
    latott.add(sk)
    sorok.append([sk, r['tabla'], r['kulcs'], r['mezo'], r['regi'], r['uj'], mit, e, prov])
with open(KI, 'w', encoding='utf-8', newline='\n') as f:
    f.write('\t'.join(('sorkulcs', 'tabla', 'kulcs', 'mezo', 'regi', 'uj', 'mit_mert', 'eredmeny', 'proveniencia')) + '\n')
    for x in sorok:
        if any('\t' in v or '\n' in v for v in x):
            raise SystemExit('HIBA: tab a mezőben')
        f.write('\t'.join(x) + '\n')
print(KI, len(sorok), dict(collections.Counter((x[1][5:8], x[7]) for x in sorok)))
