"""F241 (KI23.13): a Karoli_versmegfeleltetes.tsv ÓSZ-sorai `igehely_mt` értékének mérése két szövegtanúval.

A tanú: a Károli-vers héber Strong-halmaza (konkordancia/TAHOT_kivonat.tsv).
B tanú: a sor `igehely_kjv`-je szerinti KJV-vers Strong-halmaza (konkordancia/KJV_Strongs_teljes.tsv).
MT-oldal: konkordancia/Macula_heber_*.tsv `ref` + `strong` (a `karoli` oszlop csak a fájl→könyv hozzárendelésre).
Ellenpróba (KI22.2): MT-versenként a héber Strong-halmaz hány %-a áll az egyes Károli-versekben.
Láncpróba: a végső MT-oszlop könyvenként, Károli-sorrendben, az MT lineáris indexén +1-gyel lép; minden más lépés
kiírandó (a `mindketto_mai` ezért önmagában nem igazolás).

Csak a saját mappájába ír (<ki>.tsv, <ki>_osszegzes.md). Futtatás:
  python naplok/BEOLVASZTAS/versszam/versszam_meres.py [--tabla <tábla útja>] [--ki <kimenet törzsneve>]
Alapértelmezés: a konkordancia/ mai táblája, --ki meres_utana. A javítás előtti mérés (meres.tsv) megismétlése:
  git show <javítás előtti commit>:konkordancia/Karoli_versmegfeleltetes.tsv > <ideiglenes fájl>
  python .../versszam_meres.py --tabla <ideiglenes fájl> --ki meres
TSV-olvasás split('\\t'), írás '\\t'.join (a csv modul nélkül).
"""
import argparse
import hashlib
import math
import os
import re
import sys
import time
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
K = os.path.join(ROOT, 'konkordancia')

TS = '2026-12-22'
TABLA = os.path.join(K, 'Karoli_versmegfeleltetes.tsv')
ITELET = os.path.join(ITT, 'itelet.tsv')
MIN_PONT = 0.30        # közvetlen döntés: legkisebb pont
MIN_ELONY = 0.15       # közvetlen döntés: előny a második előtt
MAX_RES = 25           # közrefogott döntés: legfeljebb ennyi nem horgony vers a két horgony között
MAX_LEMARADAS = 0.15   # közrefogott döntés: a lineáris megfelelő legfeljebb ennyivel maradhat el a legjobbtól
OSSZEVONAS_ELONY = 0.15
EP_MIN = 0.80          # ellenpróba: legkisebb lefedés
EP_ELONY = 0.30        # ellenpróba: előny a második előtt
EPS = 1e-9
STRONG_MAX = 8674      # e fölött affixum- (H9xxx) vagy morfológiai kód, nem Strong-szó

HIANYZO = ['4Móz 13:1', 'Jób 39:1', 'Jób 39:2', 'Jób 39:3', 'Préd 2:1', 'Préd 9:1', 'Préd 9:2', 'Préd 12:1', 'Préd 12:2']
KATEGORIAK = ['mindketto_uj', 'mindketto_mai', 'egy_uj', 'egy_mai', 'ellentmond', 'egyik_sem', 'hianyzo_sor']
ONELLENORZES = [('Mal 4:1', '3:19'), ('Ézs 9:1', '8:23'), ('Ézs 9:2', '9:1'), ('Jóel 2:28', '3:1'), ('1Móz 1:1', '1:1'),
                ('Préd 9:12', '9:10'), ('4Móz 13:34', '13:33'), ('Hós 2:1', '2:4')]


def sorok(path):
    with open(path, encoding='utf-8') as f:
        for s in f:
            s = s.rstrip('\r\n')
            if s and not s.startswith('#'):
                yield s.split('\t')


def strongok(cella):
    """A cella Strong-számai egységes alakban (H<szám>, vezető nulla és betű-utótag nélkül); több szám is lehet."""
    out = []
    for m in re.finditer(r'H0*(\d+)', cella):
        n = int(m.group(1))
        if 0 < n <= STRONG_MAX:
            out.append('H%d' % n)
    return out


def cv(s):
    c, v = s.split(':')
    return int(c), int(v)


def vs(k):
    return '%d:%d' % k


def rend(hely):
    konyv, s = hely.rsplit(' ', 1)
    return (konyv, cv(s))


class Konyv:
    """Egy könyv MT-oldala: lineáris versek, Strong-halmazok, IDF-súlyok."""

    def __init__(self, mt):
        self.kulcs = sorted(mt)
        self.halmaz = [mt[k] for k in self.kulcs]
        self.index = {k: i for i, k in enumerate(self.kulcs)}
        n = len(self.kulcs)
        df = Counter(x for h in self.halmaz for x in h)
        self.w = {x: math.log(1 + n / d) for x, d in df.items()}
        self.w0 = math.log(1 + n)   # az MT-könyvben elő nem forduló Strong súlya (df=1-ként)
        self.osszeg = [self.suly(h) for h in self.halmaz]
        self.fej = defaultdict(list)
        for i, k in enumerate(self.kulcs):
            self.fej[k[0]].append(i)

    def suly(self, h):
        return math.fsum(self.w.get(x, self.w0) for x in h)

    def jeloltek(self, c):
        return [i for cc in range(c - 2, c + 3) for i in self.fej.get(cc, [])]

    def pont(self, t, st, i):
        kozos = t & self.halmaz[i]
        if not kozos:
            return 0.0
        k = self.suly(kozos)
        return k / (st + self.osszeg[i] - k)


def kozvetlen(kv, t, c):
    """Egy Károli-vers egy tanúja: jelöltek pontozása, közvetlen döntés és összevonás-jelzés."""
    st = kv.suly(t)
    jel = kv.jeloltek(c)
    pontok = sorted(((kv.pont(t, st, i), i) for i in jel), key=lambda x: (-x[0], x[1]))
    r = {'t': t, 'st': st, 'mt': None, 'szint': 'nem_dont', 'pont': 0.0, 'legjobb': None, 'masodik': None,
         'ossz': None}
    if not pontok:
        return r
    r['pont'], r['legjobb'] = pontok[0]
    r['masodik'] = pontok[1] if len(pontok) > 1 else None
    masodik = pontok[1][0] if len(pontok) > 1 else 0.0
    if not t:
        return r
    if r['pont'] >= MIN_PONT - EPS and r['pont'] - masodik >= MIN_ELONY - EPS:
        r['mt'], r['szint'] = r['legjobb'], 'kozvetlen'
    # összevonás: két lineárisan szomszédos MT-vers uniója
    halmaz = set(jel)
    legjobb_unio = None
    for i in jel:
        if i + 1 not in halmaz or not (t & kv.halmaz[i]) or not (t & kv.halmaz[i + 1]):
            continue
        u = kv.halmaz[i] | kv.halmaz[i + 1]
        kozos = kv.suly(t & u)
        p = kozos / (st + kv.suly(u) - kozos)
        if p - r['pont'] >= OSSZEVONAS_ELONY - EPS and (legjobb_unio is None or p > legjobb_unio[0]):
            legjobb_unio = (p, i)
    if legjobb_unio:
        r['ossz'] = legjobb_unio
        r['mt'], r['szint'] = legjobb_unio[1], 'osszevonas'
    return r


def kozrefog(kv, lin, res):
    """lin: a könyv Károli-versei sorrendben; res: {vers: kozvetlen() eredménye}. Helyben módosít."""
    horgony = [(0, 0)]
    for a, k in enumerate(lin, 1):
        r = res.get(k)
        if r and r['szint'] == 'kozvetlen':
            horgony.append((a, r['mt'] + 1))
    horgony.append((len(lin) + 1, len(kv.kulcs) + 1))
    for (a, x), (b, y) in zip(horgony, horgony[1:]):
        if b - a != y - x or b - a - 1 > MAX_RES:
            continue
        for i in range(a + 1, b):
            r = res.get(lin[i - 1])
            if not r or r['szint'] != 'nem_dont':
                continue
            j = x + (i - a) - 1
            p = kv.pont(r['t'], r['st'], j)
            if r['pont'] - p > MAX_LEMARADAS + EPS:
                r['lemarad'] = (p, j)
                continue
            r['mt'], r['szint'], r['pont'] = j, 'kozrefogott', p


def ellenproba(kar, mt):
    """KI22.2: MT-vers -> Károli-vers, ha a lefedés >= EP_MIN és EP_ELONY-nyel megelőzi a másodikat."""
    fej = defaultdict(list)
    for k in sorted(kar):
        fej[k[0]].append(k)
    out = defaultdict(list)
    for m in sorted(mt):
        h = mt[m]
        if not h:
            continue
        p = sorted(((len(h & kar[k]) / len(h), k) for cc in range(m[0] - 1, m[0] + 2) for k in fej.get(cc, [])),
                   key=lambda x: (-x[0], x[1]))
        if p and p[0][0] >= EP_MIN - EPS and p[0][0] - (p[1][0] if len(p) > 1 else 0.0) >= EP_ELONY - EPS:
            out[p[0][1]].append(m)
    return out


def adatok(tabla_ut=TABLA):
    hu2st = {p[1]: p[0] for p in sorok(os.path.join(K, 'Konyv_normalizalo_tabla.tsv')) if len(p) > 1}
    hu2st.setdefault('Sir', hu2st.get('JSir'))
    tabla = {}
    for p in sorok(tabla_ut):
        if p[0] != 'igehely_karoli':
            p += [''] * (6 - len(p))
            assert p[0] not in tabla, p[0]
            tabla[p[0]] = p
    konyvek = {k.rsplit(' ', 1)[0] for k in tabla}
    lin = defaultdict(list)
    for p in sorok(os.path.join(K, 'Karoli_1908.tsv')):
        m = re.match(r'^(.+) (\d+):(\d+)$', p[0])
        if m and m.group(1) in konyvek:
            lin[m.group(1)].append((int(m.group(2)), int(m.group(3))))
    for b in lin:
        lin[b].sort()
    mt = {}
    tobbes = 0
    for fn in sorted(os.listdir(K)):
        if not (fn.startswith('Macula_heber_') and fn.endswith('.tsv')):
            continue
        it = sorok(os.path.join(K, fn))
        fej = next(it)
        ir, ist, ik = fej.index('ref'), fej.index('strong'), fej.index('karoli')
        d, konyv = {}, None
        for p in it:
            m = re.match(r'^\S+ (\d+):(\d+)!', p[ir])
            assert m, (fn, p[ir])
            if konyv is None:
                km = re.match(r'^(.+) \d+:\d+$', p[ik].split(';')[0])
                konyv = km.group(1) if km else None
            x = strongok(p[ist])
            tobbes += len(x) > 1
            d.setdefault((int(m.group(1)), int(m.group(2))), set()).update(x)
        assert konyv and konyv not in mt, (fn, konyv)
        mt[konyv] = d
    assert konyvek <= set(mt), konyvek - set(mt)
    tahot = defaultdict(dict)
    for p in sorok(os.path.join(K, 'TAHOT_kivonat.tsv')):
        m = re.match(r'^(.+) (\d+):(\d+)$', p[0])
        if m and len(p) > 1:
            x = strongok(p[1])
            tobbes += len(x) > 1
            tahot[m.group(1)].setdefault((int(m.group(2)), int(m.group(3))), set()).update(x)
    kjv = defaultdict(dict)
    for p in sorok(os.path.join(K, 'KJV_Strongs_teljes.tsv')):
        m = re.match(r'^([^.]+)\.(\d+)\.(\d+)$', p[0])
        if m and len(p) > 2:
            x = strongok(p[2])
            tobbes += len(x) > 1
            kjv[m.group(1)].setdefault((int(m.group(2)), int(m.group(3))), set()).update(x)
    f146 = {}
    for p in sorok(os.path.join(ROOT, 'naplok', 'F146_mt_felmeres.tsv')):
        if p[0] != 'konyv':
            f146[p[3]] = p[6]
    return hu2st, tabla, konyvek, lin, mt, tahot, kjv, f146, tobbes


def pontszoveg(kv, par):
    return '' if par is None else '%s=%.3f' % (vs(kv.kulcs[par[1]]), par[0])


def dontes_pont(r):
    """A döntés pontja: összevonásnál az unió pontja, különben a döntött (döntés híján a legjobb) versé."""
    return r['ossz'][0] if r['ossz'] else r['pont']


def lanc(ss, lin, mt, oszlop):
    """Láncpróba a `oszlop` MT-értékein: -> [(hely, előző hely, előző MT, MT, lépés, kihagyott MT-versek)].

    A lépés az MT lineáris indexének különbsége; minden, ami nem +1, sértés. A könyv vége külön tétel.
    """
    ert = {s['hely']: s[oszlop] for s in ss}
    ki = []
    for konyv in sorted(lin):
        kulcs = sorted(mt[konyv])
        ix = {k: i for i, k in enumerate(kulcs)}
        e, eh = -1, ''
        for k in lin[konyv]:
            hely = '%s %s' % (konyv, vs(k))
            i = ix.get(cv(ert[hely])) if ert.get(hely) else None
            if i is None:
                ki.append((hely, eh, vs(kulcs[e]) if e >= 0 else '', ert.get(hely) or '', None, []))
                continue
            if i - e != 1:
                ki.append((hely, eh, vs(kulcs[e]) if e >= 0 else '', vs(kulcs[i]), i - e,
                           [vs(m) for m in kulcs[e + 1:i]]))
            e, eh = i, hely
        if e != len(kulcs) - 1:
            ki.append((konyv + ' vége', eh, vs(kulcs[e]), '', None, [vs(m) for m in kulcs[e + 1:]]))
    return ki


def lanc_szoveg(t):
    hely, eh, emt, m, lepes, kih = t
    return '%s → %s: MT %s → %s, lépés %s%s' % (
        eh or '(könyv eleje)', hely, emt or '-', m or '-', 'nincs' if lepes is None else lepes,
        ', kihagyott MT: ' + ', '.join(kih[:6]) + (' …' if len(kih) > 6 else '') if kih else '')


def meres(tabla_ut=TABLA):
    hu2st, tabla, konyvek, lin, mt, tahot, kjv, f146, tobbes = adatok(tabla_ut)
    sorok_ki, ep_mind = [], {}
    for konyv in sorted(konyvek):
        kv = Konyv(mt[konyv])
        kj = kjv[hu2st[konyv]]
        th = tahot[konyv]
        a_res, b_res, talalt = {}, {}, {}
        for k in lin[konyv]:
            hely = '%s %s' % (konyv, vs(k))
            row = tabla.get(hely)
            assert row or hely in HIANYZO, hely
            a_res[k] = kozvetlen(kv, th.get(k, set()), k[0])
            if row and row[1]:
                b_res[k] = kozvetlen(kv, kj.get(cv(row[1]), set()), k[0])
            elif not row:
                t = th.get(k, set())
                st = kv.suly(t)
                jel = []
                for kk in sorted(kj):
                    if abs(kk[0] - k[0]) <= 2:
                        kozos = kv.suly(t & kj[kk])
                        u = st + kv.suly(kj[kk]) - kozos
                        jel.append((kozos / u if u else 0.0, kk))
                p, kk = min(jel, key=lambda x: (-x[0], x[1]))
                talalt[k] = (kk, p)
                b_res[k] = kozvetlen(kv, kj[kk], k[0])
        kozrefog(kv, lin[konyv], a_res)
        kozrefog(kv, lin[konyv], b_res)
        ep = ellenproba(th, mt[konyv])
        for k, v in ep.items():
            ep_mind['%s %s' % (konyv, vs(k))] = [vs(m) for m in v]
        # megosztott: szomszédos Károli-versek ugyanarra az MT-versre
        megoszt = defaultdict(list)
        for tanu, res in (('A', a_res), ('B', b_res)):
            for k1, k2 in zip(lin[konyv], lin[konyv][1:]):
                r1, r2 = res.get(k1), res.get(k2)
                if r1 and r2 and r1['mt'] is not None and r1['mt'] == r2['mt']:
                    for k, m in ((k1, k2), (k2, k1)):
                        megoszt[k].append('%s:megosztott %s->MT %s' % (tanu, vs(m), vs(kv.kulcs[r1['mt']])))
        for k in lin[konyv]:
            hely = '%s %s' % (konyv, vs(k))
            row = tabla.get(hely)
            a, b = a_res[k], b_res.get(k)
            a_mt = vs(kv.kulcs[a['mt']]) if a['mt'] is not None else ''
            b_mt = vs(kv.kulcs[b['mt']]) if b and b['mt'] is not None else ''
            mai = row[2] if row and row[2] else vs(k)
            if not row:
                kat = 'hianyzo_sor'
            elif a_mt and b_mt:
                kat = 'ellentmond' if a_mt != b_mt else ('mindketto_mai' if a_mt == mai else 'mindketto_uj')
            elif a_mt or b_mt:
                kat = 'egy_mai' if (a_mt or b_mt) == mai else 'egy_uj'
            else:
                kat = 'egyik_sem'
            jelz, megj = [], []
            for tanu, r in (('A', a), ('B', b)):
                if not r:
                    continue
                if r['ossz']:
                    p, i = r['ossz']
                    jelz.append('%s:%s+%s=%.3f' % (tanu, vs(kv.kulcs[i]), vs(kv.kulcs[i + 1]), p))
                if r['ossz']:
                    megj.append('%s legjobb egyes %s' % (tanu, pontszoveg(kv, (r['pont'], r['legjobb']))))
                if r['mt'] is None:
                    megj.append('%s legjobb %s' % (tanu, pontszoveg(kv, None if r['legjobb'] is None
                                                                   else (r['pont'], r['legjobb']))))
                if 'lemarad' in r:
                    megj.append('%s a lineáris megfelelő lemarad: %s' % (tanu, pontszoveg(kv, r['lemarad'])))
                if not r['t']:
                    megj.append('%s: üres Strong-halmaz' % tanu)
            jelz += megoszt.get(k, [])
            if k in talalt:
                megj.insert(0, 'B: talált KJV %s=%.3f' % (vs(talalt[k][0]), talalt[k][1]))
            sorok_ki.append({
                'hely': hely, 'konyv': konyv, 'k': k, 'kjv': row[1] if row else '', 'mt_mai': row[2] if row else '',
                'osztaly': row[3] if row else '', 'forras': row[4] if row else '', 'kat': kat, 'mai': mai,
                'a_mt': a_mt, 'a_szint': a['szint'], 'a_pont': '%.3f' % dontes_pont(a),
                'a_masodik': pontszoveg(kv, a['masodik']),
                'b_mt': b_mt, 'b_szint': b['szint'] if b else 'nincs_kjv', 'b_pont': '%.3f' % dontes_pont(b) if b else '',
                'b_masodik': pontszoveg(kv, b['masodik']) if b else '',
                'ossz': ' | '.join(jelz), 'ep': ';'.join(ep_mind.get(hely, [])), 'f146': f146.get(hely, ''),
                'megj': ' | '.join(megj)})
    assert len(sorok_ki) == len(tabla) + sum(1 for h in HIANYZO if h not in tabla), (len(sorok_ki), len(tabla))
    sorok_ki.sort(key=lambda s: (s['konyv'], s['k']))
    for s in sorok_ki:
        dont = s['a_mt'] or s['b_mt']
        s['javasolt'] = dont if s['kat'] in ('mindketto_uj', 'egy_uj', 'hianyzo_sor') and dont else (
            '' if s['kat'] == 'hianyzo_sor' else s['mai'])
    lancok = {o: lanc(sorok_ki, lin, mt, o) for o in ('javasolt', 'mai')}
    sertett = {t[0]: t for t in lancok['javasolt']}
    for s in sorok_ki:
        s['lanc'] = s['hely'] in sertett
        if s['lanc']:
            s['megj'] = ' | '.join(x for x in (s['megj'], 'lánc: ' + lanc_szoveg(sertett[s['hely']])) if x)
    return sorok_ki, f146, tobbes, lancok


def itelet():
    """A kézi ítélet (itelet.tsv): {hely: (itelet_mt, dontes, indok)}; ha nincs fájl, üres."""
    if not os.path.exists(ITELET):
        return {}
    return {p[0]: (p[1], p[2], p[3]) for p in sorok(ITELET) if p[0] != 'igehely_karoli'}


def fejlec(n, tabla_ut):
    with open(tabla_ut, 'rb') as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    return ('scope=ÓSZ, %d Károli-vers (a megfeleltetés-tábla sorai és a benne hiányzók a %d ismert hiányból) | '
            'forras=TAHOT_kivonat.tsv + KJV_Strongs_teljes.tsv + Macula_heber_*.tsv (ref, strong) + '
            'Karoli_versmegfeleltetes.tsv (sha256=%s) + Karoli_1908.tsv + Konyv_normalizalo_tabla.tsv + '
            'naplok/F146_mt_felmeres.tsv + itelet.tsv | eszkoz=naplok/BEOLVASZTAS/versszam/versszam_meres.py | ts=%s'
            % (n, len(HIANYZO), sha, TS))


def tetel(s):
    return '%s (mai %s; A %s %s; B %s %s; ellenpróba %s)' % (
        s['hely'], s['mai'], s['a_mt'] or '-', s['a_szint'], s['b_mt'] or '-', s['b_szint'], s['ep'] or '-')


def fejezetenkent(lista, fv):
    d = defaultdict(list)
    for s in lista:
        d[(s['konyv'], s['k'][0])].append(fv(s))
    return ['- **%s %d** (%d): %s' % (k, c, len(v), ', '.join(v)) for (k, c), v in sorted(d.items())]


def rovid(s):
    ert = [x for x in ('A=' + s['a_mt'] if s['a_mt'] else '', 'B=' + s['b_mt'] if s['b_mt'] else '') if x]
    return '%d→%s' % (s['k'][1], '/'.join(ert) if ert else '–')


def osszegzes(ss, lancok, tabla_ut):
    ures = [s for s in ss if s['kat'] != 'hianyzo_sor' and not s['mt_mai']]
    kit = [s for s in ss if s['mt_mai']]
    cu, ck = Counter(s['kat'] for s in ures), Counter(s['kat'] for s in kit)
    hiany = [s for s in ss if s['kat'] == 'hianyzo_sor']
    md = ['# proveniencia: ' + fejlec(len(ss), tabla_ut), '', '# Versszám-mérés: összegzés', '',
          'Küszöbök: közvetlen ≥ %.2f és előny ≥ %.2f; közrefogott rés ≤ %d, lemaradás ≤ %.2f; összevonás-előny ≥ %.2f; '
          'ellenpróba ≥ %d%% és előny ≥ %d százalékpont.' % (MIN_PONT, MIN_ELONY, MAX_RES, MAX_LEMARADAS,
                                                           OSSZEVONAS_ELONY, EP_MIN * 100, EP_ELONY * 100),
          '', '## Kategóriák', '', '| kategória | üres igehely_mt | kitöltött | összes |', '|---|---:|---:|---:|']
    for k in KATEGORIAK:
        n = len(hiany) if k == 'hianyzo_sor' else cu[k] + ck[k]
        md.append('| %s | %s | %s | %d |' % (k, '–' if k == 'hianyzo_sor' else cu[k],
                                            '–' if k == 'hianyzo_sor' else ck[k], n))
    md.append('| összesen | %d | %d | %d |' % (len(ures), len(kit), len(ss)))
    md += ['', '## Döntési szintek', '', '| tanú | ' + ' | '.join(['kozvetlen', 'kozrefogott', 'osszevonas', 'nem_dont',
                                                               'nincs_kjv']) + ' |', '|---|---:|---:|---:|---:|---:|']
    for t in 'ab':
        c = Counter(s[t + '_szint'] for s in ss)
        md.append('| %s | %d | %d | %d | %d | %d |' % (t.upper(), c['kozvetlen'], c['kozrefogott'], c['osszevonas'],
                                                     c['nem_dont'], c['nincs_kjv']))
    gyenge = [s for s in ss for t in 'ab' if s[t + '_szint'] == 'osszevonas'
              and float(re.search(t.upper() + r':\d+:\d+\+\d+:\d+=([\d.]+)', s['ossz']).group(1)) < MIN_PONT]
    md += ['', 'Összevonás-döntés %.2f alatti uniópontszámmal (tanúnként számolva): %d.' % (MIN_PONT, len(gyenge))]
    md += ['', '## Hiányzó sorok', '']
    md += ['- %s; %s' % (tetel(s), s['megj']) for s in hiany]
    for kat in ('mindketto_uj', 'egy_uj', 'ellentmond', 'egyik_sem'):
        lista = [s for s in ss if s['kat'] == kat]
        md += ['', '## %s (%d sor), fejezetenként (Károli-vers→MT)' % (kat, len(lista)), '']
        md += fejezetenkent(lista, rovid)

    for nev, oszlop in (('a javasolt végső oszlopon', 'javasolt'), ('a mért tábla mai oszlopán (üres = Károli-szám)', 'mai')):
        md += ['', '## Láncpróba %s: %d sértés' % (nev, len(lancok[oszlop])), '']
        md += ['- ' + lanc_szoveg(t) for t in lancok[oszlop]]
    it = itelet()
    elt = [s for s in ss if s['kat'] in ('mindketto_uj', 'egy_uj', 'ellentmond', 'egyik_sem')]
    magy = [s for s in elt if s['hely'] in it]
    md += ['', '## Kézi ítélettel magyarázott eltérés: %d; ítélet nélküli eltérés: %d' % (len(magy), len(elt) - len(magy)), '']
    md += ['- %s · ítélet: %s (%s) — %s' % (tetel(s), it[s['hely']][0] or 'üres', it[s['hely']][1], it[s['hely']][2])
           for s in magy]

    f_elt, f_nincs, f_impl = [], [], []
    for s in ss:
        ert = {x for x in (s['a_mt'], s['b_mt']) if x}
        if s['f146']:
            if not ert:
                f_nincs.append('- %s: F146=%s, itt nincs döntés' % (s['hely'], s['f146']))
            elif ert != {s['f146']}:
                f_elt.append('- F146=%s · %s' % (s['f146'], tetel(s)))
        elif s['osztaly'] in ('KJV', 'KEZI') and not s['mt_mai'] and ert and ert != {'%d:%d' % s['k']}:
            f_impl.append('- %s' % tetel(s))
    md += ['', '## Eltérés az F146-tól (a f146 fájl mt_jaccard értéke ≠ itteni döntés): %d' % len(f_elt), ''] + f_elt
    md += ['', '## F146-ban szerepel, itt egyik tanú sem dönt: %d' % len(f_nincs), ''] + f_nincs
    md += ['', '## Üres KJV/KEZI sor, nincs a f146 fájlban (ott MT = Károli), itt más döntés: %d' % len(f_impl), '']
    md += f_impl

    def ep_elter(s, ertek):
        return bool(s['ep']) and bool(ertek) and ertek not in s['ep'].split(';')

    e_dont = [s for s in ss if ep_elter(s, s['a_mt']) or ep_elter(s, s['b_mt'])]
    e_kit = [s for s in kit if ep_elter(s, s['mai'])]
    e_ures = [s for s in ss if not s['mt_mai'] and ep_elter(s, s['mai'])]
    n_ep = sum(1 for s in ss if s['ep'])
    md += ['', '## Ellenpróba', '', 'Az ellenpróba %d Károli-versre adott MT-párt.' % n_ep,
           '', '### Eltérés a döntött MT-től (A vagy B): %d' % len(e_dont), '']
    md += ['- ' + tetel(s) for s in e_dont]
    md += ['', '### Kitöltött igehely_mt, az ellenpróba mást ad: %d' % len(e_kit), '']
    md += ['- ' + tetel(s) for s in e_kit]
    md += ['', '### Üres igehely_mt (mai = Károli-szám) vagy hiányzó sor, az ellenpróba mást ad: %d' % len(e_ures), '']
    md += ['- ' + tetel(s) for s in e_ures]
    return md, cu, ck, len(e_dont), len(e_kit), len(e_ures), len(f_elt), len(f_nincs), len(f_impl)


def main():
    ap = argparse.ArgumentParser(description='Versszám-mérés két szövegtanúval.')
    ap.add_argument('--tabla', default=TABLA, help='a mérendő megfeleltetés-tábla')
    ap.add_argument('--ki', default='meres_utana', help='a kimenet törzsneve a saját mappában')
    arg = ap.parse_args()
    assert os.path.basename(arg.ki) == arg.ki, arg.ki
    t0 = time.time()
    ss, f146, tobbes, lancok = meres(arg.tabla)
    fej = ['igehely_karoli', 'igehely_kjv', 'igehely_mt_mai', 'osztaly', 'forras', 'kategoria', 'a_mt', 'a_szint',
           'a_pont', 'a_masodik', 'b_mt', 'b_szint', 'b_pont', 'b_masodik', 'osszevonas', 'ellenproba_mt', 'f146_mt',
           'megj']
    kulcs = ['hely', 'kjv', 'mt_mai', 'osztaly', 'forras', 'kat', 'a_mt', 'a_szint', 'a_pont', 'a_masodik', 'b_mt',
             'b_szint', 'b_pont', 'b_masodik', 'ossz', 'ep', 'f146', 'megj']
    ki = ['# proveniencia: ' + fejlec(len(ss), arg.tabla), '\t'.join(fej)]
    ki += ['\t'.join(s[k] for k in kulcs) for s in ss if s['lanc'] or not (s['kat'] == 'mindketto_mai' and not s['mt_mai'])]
    md, cu, ck, ed, ek, eu, fe, fn, fi = osszegzes(ss, lancok, arg.tabla)
    for nev, tartalom in ((arg.ki + '.tsv', ki), (arg.ki + '_osszegzes.md', md)):
        ut = os.path.join(ITT, nev)
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(tartalom) + '\n')
        with open(ut, 'rb') as f:
            print('%s: %d sor, sha256=%s' % (nev, len(tartalom), hashlib.sha256(f.read()).hexdigest()))
    print('több Strong-számot tartalmazó cellák: %d' % tobbes)
    print('üres:', dict(cu))
    print('kitöltött:', dict(ck))
    print('ellenpróba-eltérés: döntött %d, kitöltött %d, üres %d; F146-eltérés %d, ott-döntés-itt-nem %d, implicit %d'
          % (ed, ek, eu, fe, fn, fi))
    print('láncpróba-sértés: javasolt %d, mai %d' % (len(lancok['javasolt']), len(lancok['mai'])))
    print('mindketto_uj (ha <= 30):', [(s['hely'], s['mai'], s['a_mt']) for s in ss if s['kat'] == 'mindketto_uj']
          if sum(s['kat'] == 'mindketto_uj' for s in ss) <= 30 else 'sok')
    print('önellenőrzés:')
    idx = {s['hely']: s for s in ss}
    for hely, vart in ONELLENORZES:
        s = idx[hely]
        ok = s['a_mt'] in (vart, '') and s['b_mt'] in (vart, '') and (s['a_mt'] or s['b_mt'])
        print('  %s várt %s: %s | %s | A=%s %s %s | B=%s %s %s | %s | %s' % (
            hely, vart, 'RENDBEN' if ok else 'NEM JÖN KI', s['kat'], s['a_mt'], s['a_szint'], s['a_pont'],
            s['b_mt'], s['b_szint'], s['b_pont'], s['ossz'], s['megj']))
    print('futásidő: %.1f s' % (time.time() - t0))


if __name__ == '__main__':
    main()
