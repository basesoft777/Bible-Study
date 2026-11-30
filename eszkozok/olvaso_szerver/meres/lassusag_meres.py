"""Az olvasó-szerver lassúságának szétmérése (olvasó-újraépítés 1. lépése, naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md 4. szakasz).

CSAK MÉR, a szerverkódhoz nem nyúl: a mérés a futás idejére, a folyamaton belül (monkey-patch) köti be az időmérőket:
  - `Adatbazis._uj`: az sqlite3 kapcsolat időmérő alosztálya (execute + minden fetch/iteráció = „db”; SQL, paraméter, sorszám, idő naplózva);
  - `jinja2.Template.render`: „render”;
  - az `OldalGyar` lap-előállító metódusai: „python” (a lekérdezésen és a sablonon kívüli lapelőállítás: blokkok, szöveg-összefűzés);
  - ami a lap-előállításon kívül van (Flask útválasztás, kulcs/ETag, gyorsítótár, válasz): „flask”.
A kategóriák kizárólagosak (verem): a beágyazott idő nem számít kétszer. A műszerezés maga is mér ~1–2 µs-ot soronként (a __next__ miatt);
ezért a `ures` mód a műszerezetlen valódi teljes időt is méri, és a napló mindkettőt közli.

Módok (rootként a WSL `pardes` disztribúcióban, mert a hideg méréshez `drop_caches` kell):
  meleg      folyamaton belüli ismétlések (lap-LRU kiürítve minden kérés előtt = valódi lapelőállítás), bontással; + LRU-találat és 304
  hideg      friss folyamat, kiürített OS-gyorsítótár: az első kérés (`elso`) vagy egy már bemelegedett folyamat új lapja kiürített OS-gyorsítótárral (`uj_lap`)
  http       valódi gunicorn (gthread, 1 worker, 4 szál, a gunicorn_conf.py szerint) HTTP-n: TTFB, letöltés, méret, tömörített méret, statikus erőforrások
  lassu      a meleg futás lekérdezés-naplójából a legszélesebb/leglassabb lekérdezések + EXPLAIN QUERY PLAN
Minden mód JSON-t ír a --ki könyvtárba; az `osszefoglal` a naplóba kerülő táblákat adja.

Használat (a repó gyökeréből, rootként WSL-ben):
  wsl -d pardes -u root -- env PARDES_DB=/home/basesoft/pardes/pardes.db PYTHONDONTWRITEBYTECODE=1 \
      /home/basesoft/pardes/eszkozok/olvaso_szerver/.venv/bin/python /mnt/e/.../eszkozok/olvaso_szerver/meres/lassusag_meres.py meleg --ki /tmp/meres
"""
import argparse
import gzip
import http.client
import json
import os
import re
import sqlite3
import statistics
import subprocess
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

T0 = time.perf_counter()
D = os.path.dirname(os.path.abspath(__file__))
SZERVER = os.path.dirname(D)
sys.path.insert(0, SZERVER)
perf = time.perf_counter

# --- az oldaltípusok -------------------------------------------------------------------------------------------------------------------
# (kulcs, típus, URL-sablon; a {slug:…} a könyvkód ASCII-sított alakja futáskor)
OLDALAK = [
    ('fej_1Moz1', 'Károli-fejezet', '/1Moz/1'),
    ('fej_1Moz3', 'Károli-fejezet', '/1Moz/3'),
    ('fej_Zsolt23', 'Károli-fejezet', '/Zsolt/23'),
    ('fej_Zsolt119', 'Károli-fejezet (a leghosszabb)', '/Zsolt/119'),
    ('fej_Ez1', 'Károli-fejezet', '/Ez/1'),
    ('fej_Rom8', 'Károli-fejezet (ÚSZ)', '/Rom/8'),
    ('szo_H0430', 'szó-lap héber (gyakori)', '/szo/H0430'),
    ('szo_H1254', 'szó-lap héber (közepes)', '/szo/H1254'),
    ('szo_H0216', 'szó-lap héber (ritkább)', '/szo/H0216'),
    ('szo_G3056', 'szó-lap görög', '/szo/G3056'),
    ('szo_G0026', 'szó-lap görög', '/szo/G0026'),
    ('mot_1Moz1v1', 'motívumcikk / tanulmány', '/tanulmany/1Moz_1v1'),
    ('mot_1Moz1v2', 'motívumcikk / tanulmány', '/tanulmany/1Moz_1v2-2v3'),
    ('ker_szo', 'keresés: magyar szó', '/kereses?szo=szeretet'),
    ('ker_szo2', 'keresés: magyar szó (gyakori)', '/kereses?szo=Isten'),
    ('ker_strong', 'keresés: Strong', '/kereses?strong=H0430'),
    ('ker_frazis', 'keresés: frázis', '/kereses?frazis=Isten+szeretete'),
    ('ker_heber', 'keresés: héber', '/kereses?heber=%D7%91%D7%A8%D7%90%D7%A9%D7%99%D7%AA'),
    ('frag_szo', 'töredék /r/szo', '/r/szo/H0430'),
    ('frag_vers', 'töredék /r/vers', '/r/vers/1Moz/1/1'),
]
MODOSITO = {'ker_szo': None}      # üres hely: ha egy URL-t felül kell írni a futás során


def kozepertek(xs):
    xs = sorted(xs)
    if not xs:
        return {}
    n = len(xs)
    p95 = xs[min(n - 1, max(0, int(round(0.95 * n)) - 1))]
    return {'n': n, 'min': xs[0], 'median': statistics.median(xs), 'p95': p95, 'max': xs[-1], 'atlag': sum(xs) / n}


# --- az időmérők -----------------------------------------------------------------------------------------------------------------------
class Profil:
    def __init__(self):
        self.be = False
        self.reset()

    def reset(self):
        self.t = {'flask': 0.0, 'python': 0.0, 'db': 0.0, 'render': 0.0}
        self.verem = ['flask']
        self.utolso = perf()
        self.lek = []
        self.render_db = 0

    def _acc(self):
        n = perf()
        self.t[self.verem[-1]] += n - self.utolso
        self.utolso = n

    def be_(self, kat):
        if self.be:
            self._acc()
            self.verem.append(kat)

    def ki_(self):
        if self.be:
            self._acc()
            self.verem.pop()


P = Profil()


class IdoCursor(sqlite3.Cursor):
    def execute(self, sql, params=()):
        rec = {'sql': ' '.join(sql.split()), 'params': params, 't': 0.0, 'sor': 0}
        self._rec = rec
        P.lek.append(rec)
        P.be_('db')
        t = perf()
        try:
            return super().execute(sql, params)
        finally:
            rec['t'] += perf() - t
            P.ki_()

    def _fetch(self, nev, *a):
        P.be_('db')
        t = perf()
        try:
            return getattr(super(), nev)(*a)
        finally:
            self._rec['t'] += perf() - t
            P.ki_()

    def fetchall(self):
        r = self._fetch('fetchall')
        self._rec['sor'] += len(r)
        return r

    def fetchone(self):
        r = self._fetch('fetchone')
        self._rec['sor'] += 1 if r is not None else 0
        return r

    def fetchmany(self, *a):
        r = self._fetch('fetchmany', *a)
        self._rec['sor'] += len(r)
        return r

    def __next__(self):
        P.be_('db')
        t = perf()
        try:
            r = super().__next__()
            self._rec['sor'] += 1
            return r
        finally:
            self._rec['t'] += perf() - t
            P.ki_()


class IdoKapcsolat(sqlite3.Connection):
    def execute(self, sql, params=()):
        cur = self.cursor(IdoCursor)
        return cur.execute(sql, params)


def bekot(profil_be=True):
    """A monkey-patch: a szerver modulok importálása után hívandó."""
    import adatbazis
    import jinja2
    import oldalak

    def _uj(self):
        con = sqlite3.connect('file:%s?mode=ro' % self.ut, uri=True, check_same_thread=False, factory=IdoKapcsolat if profil_be else sqlite3.Connection)
        con.execute('PRAGMA query_only=ON')
        if self.mmap_bajt:
            con.execute('PRAGMA mmap_size=%d' % int(self.mmap_bajt))
        con.set_authorizer(self._authorizer)
        return con
    adatbazis.Adatbazis._uj = _uj
    if not profil_be:
        return
    eredeti_render = jinja2.Template.render

    def render(self, *a, **k):
        P.be_('render')
        try:
            return eredeti_render(self, *a, **k)
        finally:
            P.ki_()
    jinja2.Template.render = render
    for nev in ('kezdolap', 'konyv_lap', 'fejezet_lap', 'szo_lap', 'szo_fragment', 'vers_fragment', 'kereses_lap', 'tanulmany_lap', 'hiba_lap'):
        f = getattr(oldalak.OldalGyar, nev, None)
        if f is None:
            continue

        def csomag(f):
            def w(*a, **k):
                P.be_('python')
                try:
                    return f(*a, **k)
                finally:
                    P.ki_()
            return w
        setattr(oldalak.OldalGyar, nev, csomag(f))


def drop_caches():
    os.sync()
    with open('/proc/sys/vm/drop_caches', 'w') as f:
        f.write('3')


def app_keszit(profil=True, elomelegit=False):
    t = perf()
    import alkalmazas
    import_s = perf() - t
    bekot(profil)
    t = perf()
    app = alkalmazas.letrehoz(elomelegit_ki=elomelegit)
    letrehoz_s = perf() - t
    return app, import_s, letrehoz_s


def kerj(client, ut, profil=True, fejlec=None):
    """Egy kérés a belső klienssel; (válasz, teljes_s, bontás)."""
    P.reset()
    P.be = profil
    P.utolso = perf()
    t = perf()
    r = client.get(ut, headers=fejlec or {})
    teljes = perf() - t
    if profil:
        P._acc()
    P.be = False
    adat = r.get_data()
    return r, teljes, dict(P.t), list(P.lek), len(adat)


# --- meleg -----------------------------------------------------------------------------------------------------------------------------
def meleg(a):
    app, _, _ = app_keszit(profil=True)
    ex = app.extensions['pardes']
    c = app.test_client()
    cache = ex['cache']
    # a bemelegítés: a BDB-javítótábla és a kozos, a sablonok (nem számít bele)
    import blokkok
    blokkok.bdb_rovidites.betolt_javitasok()
    for _, _, ut in OLDALAK:
        cache.urit()
        kerj(c, ut, profil=False)
    ki = {}
    lek_ossz = {}
    for kulcs, tipus, ut in OLDALAK:
        sorok = []
        for i in range(a.ismetles):
            cache.urit()
            r, teljes, bontas, lek, meret = kerj(c, ut, profil=True)
            cache.urit()
            _, ures, _, _, _ = kerj(c, ut, profil=False)         # műszerezetlen valódi idő (a bontás a műszerezett futásé)
            sorok.append({'allapot': r.status_code, 'teljes_muszerezett': teljes, 'teljes_ures': ures, 'bontas': bontas, 'lekerdezes_db': len(lek),
                          'sorok': sum(l['sor'] for l in lek), 'meret': meret})
            if i == 0:
                lek_ossz[kulcs] = [{'sql': l['sql'], 'params': [str(x) for x in l['params']], 't': l['t'], 'sor': l['sor']} for l in lek]
        # a lap-LRU-találat és a 304
        cache.urit()
        r0, *_ = kerj(c, ut, profil=False)
        etag = r0.headers.get('ETag')
        talalat = [kerj(c, ut, profil=False)[1] for _ in range(a.ismetles)]
        h304 = [kerj(c, ut, profil=False, fejlec={'If-None-Match': etag})[1] for _ in range(a.ismetles)]
        ki[kulcs] = {'tipus': tipus, 'ut': ut, 'futasok': sorok, 'lru_talalat': talalat, 'h304': h304,
                     'meret_bajt': sorok[0]['meret'], 'meret_gzip': len(gzip.compress(r0.get_data())), 'x_cache': r0.headers.get('X-Cache'), 'cache_control': r0.headers.get('Cache-Control')}
        print(kulcs, ut, 'status', sorok[0]['allapot'], 'median_ures_ms %.1f' % (1000 * statistics.median(x['teljes_ures'] for x in sorok)), flush=True)
    os.makedirs(a.ki, exist_ok=True)
    json.dump(ki, open(os.path.join(a.ki, 'meleg.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(lek_ossz, open(os.path.join(a.ki, 'lekerdezesek.json'), 'w', encoding='utf-8'), ensure_ascii=False)


# --- hideg -----------------------------------------------------------------------------------------------------------------------------
def hideg(a):
    """Egy friss folyamat; `elso`: az első kérés a kiürített OS-gyorsítótárral; `uj_lap`: bemelegedett folyamat (1Moz/1 + szó-lap), majd a kiürített OS-gyorsítótárral egy új lap."""
    app, import_s, letrehoz_s = app_keszit(profil=True, elomelegit=(a.elomelegit == 1))
    c = app.test_client()
    ex = app.extensions['pardes']
    elomelegit_s = None
    if a.elomelegit == 1:
        t = perf()
        ex['elomelegitve'].wait(120)
        elomelegit_s = perf() - t
    if a.valt == 'uj_lap':
        import blokkok
        blokkok.bdb_rovidites.betolt_javitasok()
        kerj(c, '/1Moz/2', profil=False)
        kerj(c, '/szo/H0216', profil=False)
        kerj(c, '/kereses?szo=szeretet', profil=False)
        ex['cache'].urit()
    drop_caches()
    r, teljes, bontas, lek, meret = kerj(c, a.ut, profil=True)
    print(json.dumps({'ut': a.ut, 'valt': a.valt, 'elomelegit': a.elomelegit, 'status': r.status_code, 'teljes': teljes, 'bontas': bontas, 'lekerdezes_db': len(lek),
                      'leglassabb_lek': sorted(({'sql': l['sql'][:160], 't': l['t'], 'sor': l['sor']} for l in lek), key=lambda x: -x['t'])[:3],
                      'meret': meret, 'import_s': import_s, 'letrehoz_s': letrehoz_s, 'elomelegit_s': elomelegit_s, 'folyamat_ota_s': perf() - T0}, ensure_ascii=False))


def hideg_vezerlo(a):
    ki = {}
    for kulcs, tipus, ut in OLDALAK:
        if kulcs not in a.oldalak.split(','):
            continue
        for valt in ('elso', 'uj_lap'):
            for elo in ((0, 1) if (valt == 'elso' and a.elomelegit_is) else (0,)):
                sorok = []
                if a.valtozat != 'mind' and a.valtozat != valt:
                    continue
                for i in range(a.ismetles):
                    if valt == 'elso':
                        drop_caches()         # az `uj_lap` változatnál a folyamat maga ürít a bemelegítés UTÁN
                    p = subprocess.run([sys.executable, os.path.abspath(__file__), 'hideg_egy', '--ut', ut, '--valt', valt, '--elomelegit', str(elo)],
                                       capture_output=True, text=True, encoding='utf-8', env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
                    if p.returncode != 0 or not p.stdout.strip():
                        print('HIBA', kulcs, valt, p.stderr[-500:], flush=True)
                        continue
                    sorok.append(json.loads(p.stdout.strip().splitlines()[-1]))
                ki['%s|%s|elomelegit=%d' % (kulcs, valt, elo)] = sorok
                if sorok:
                    print(kulcs, valt, elo, 'median_s %.2f' % statistics.median(x['teljes'] for x in sorok), flush=True)
    os.makedirs(a.ki, exist_ok=True)
    json.dump(ki, open(os.path.join(a.ki, a.kifajl), 'w', encoding='utf-8'), ensure_ascii=False)


# --- http ------------------------------------------------------------------------------------------------------------------------------
def http_mod(a):
    port = a.port
    env = dict(os.environ, PARDES_BIND='127.0.0.1:%d' % port, PYTHONDONTWRITEBYTECODE='1')
    gun = os.path.join(os.path.dirname(sys.executable), 'gunicorn')
    t0 = perf()
    srv = subprocess.Popen([gun, '-c', os.path.join(SZERVER, 'gunicorn_conf.py'), 'alkalmazas:letrehoz()'], cwd=SZERVER, env=env,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, preexec_fn=os.setsid)
    try:
        for _ in range(400):
            try:
                c = http.client.HTTPConnection('127.0.0.1', port, timeout=2)
                c.request('GET', '/statusz')
                c.getresponse().read()
                break
            except OSError:
                time.sleep(0.05)
        elso_statusz = perf() - t0
        ki = {'inditas_statusz_s': elso_statusz, 'oldalak': {}, 'statikus': {}}

        def hiv(ut, fejlec=None, uj=True):
            t = perf()
            c = http.client.HTTPConnection('127.0.0.1', port, timeout=60)
            c.request('GET', ut, headers=fejlec or {})
            r = c.getresponse()
            ttfb = perf() - t
            adat = r.read()
            tel = perf() - t
            c.close()
            return r, ttfb, tel, adat
        # a bemelegítés (ne a hálózatot mérjük az első kérésnél): az előmelegítő szál várakozása
        time.sleep(a.var)
        for kulcs, tipus, ut in OLDALAK:
            sorok = []
            for i in range(a.ismetles):
                try:
                    r, ttfb, tel, adat = hiv(ut)
                except OSError as e:
                    print('IDOTULLEPES', kulcs, ut, i, e, flush=True)
                    sorok.append({'hiba': str(e)})
                    continue
                sorok.append({'ttfb': ttfb, 'teljes': tel, 'status': r.status, 'x_cache': r.getheader('X-Cache')})
            r, _, _, adat = hiv(ut)
            ki['oldalak'][kulcs] = {'ut': ut, 'futasok': sorok, 'meret': len(adat), 'meret_gzip': len(gzip.compress(adat)),
                                    'statikus_hivatkozasok': sorted(set(re.findall(r'(?:href|src)="(/(?:statikus|arculat\.css)[^"]*)"', adat.decode('utf-8', 'replace'))))}
        # a statikus erőforrások
        hiv_ossz = set()
        for v in ki['oldalak'].values():
            hiv_ossz.update(v['statikus_hivatkozasok'])
        for ut in sorted(hiv_ossz):
            ts, ms = [], 0
            for _ in range(a.ismetles):
                r, ttfb, tel, adat = hiv(ut)
                ts.append(tel)
                ms = len(adat)
            ki['statikus'][ut] = {'meret': ms, 'meret_gzip': len(gzip.compress(adat)), 'teljes': ts, 'cache_control': r.getheader('Cache-Control'), 'status': r.status}
        os.makedirs(a.ki, exist_ok=True)
        json.dump(ki, open(os.path.join(a.ki, 'http.json'), 'w', encoding='utf-8'), ensure_ascii=False)
        print('http kész', len(ki['oldalak']), len(ki['statikus']), flush=True)
    finally:
        import signal
        try:
            os.killpg(os.getpgid(srv.pid), signal.SIGTERM)
        except OSError:
            pass


# --- lassú lekérdezések + terv ---------------------------------------------------------------------------------------------------------
def lassu(a):
    lek = json.load(open(os.path.join(a.ki, 'lekerdezesek.json'), encoding='utf-8'))
    con = sqlite3.connect('file:%s?mode=ro' % os.environ['PARDES_DB'], uri=True)
    rows = []
    for kulcs, ll in lek.items():
        szamlalo = {}
        for l in ll:
            szamlalo[l['sql']] = szamlalo.get(l['sql'], 0) + 1
        for l in ll:
            rows.append({'oldal': kulcs, 'sql': l['sql'], 'params': l['params'], 't': l['t'], 'sor': l['sor'], 'ismetles_a_kerésben': szamlalo[l['sql']]})
    rows.sort(key=lambda x: -x['t'])
    egyedi_sql, top = {}, []
    for x in rows:                              # SQL-sablononként a leglassabb példány; az oldalak és a hívásszám összegezve
        e = egyedi_sql.get(x['sql'])
        if e is None:
            e = egyedi_sql[x['sql']] = dict(x, oldalak=[], hivas=0)
            top.append(e)
        if x['oldal'] not in e['oldalak']:
            e['oldalak'].append(x['oldal'])
        e['hivas'] += 1
    top = top[:a.top]
    for x in top:
        try:
            p = x['params']
            terv = [r[3] for r in con.execute('EXPLAIN QUERY PLAN ' + x['sql'], tuple(_tipus(v) for v in p))]
        except Exception as e:
            terv = ['(terv nem elérhető: %s)' % e]
        x['terv'] = terv
    # N+1: az azonos SQL ismétlődése egy kérésen belül
    n1 = [r for r in rows if r['ismetles_a_kerésben'] >= 10]
    egyedi = {}
    for r in n1:
        k = (r['oldal'], r['sql'])
        e = egyedi.setdefault(k, {'oldal': r['oldal'], 'sql': r['sql'], 'db': r['ismetles_a_kerésben'], 'ossz_t': 0.0})
        e['ossz_t'] += r['t']
    json.dump({'top': top, 'n_plus_1': sorted(egyedi.values(), key=lambda x: -x['ossz_t'])[:15]}, open(os.path.join(a.ki, 'lassu.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('lassu kész', len(rows), 'lekérdezés,', len(top), 'a top')


def _tipus(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mod', choices=['meleg', 'hideg', 'hideg_egy', 'http', 'lassu'])
    ap.add_argument('--ki', default='/tmp/meres')
    ap.add_argument('--ismetles', type=int, default=7)
    ap.add_argument('--ut')
    ap.add_argument('--valt', default='elso')
    ap.add_argument('--elomelegit', type=int, default=0)
    ap.add_argument('--elomelegit-is', dest='elomelegit_is', action='store_true')
    ap.add_argument('--oldalak', default='fej_1Moz1,fej_Zsolt119,szo_H0430,szo_G3056,mot_1Moz1v1,ker_szo,ker_frazis')
    ap.add_argument('--port', type=int, default=8777)
    ap.add_argument('--var', type=float, default=15.0)
    ap.add_argument('--valtozat', default='mind', choices=['mind', 'elso', 'uj_lap'])
    ap.add_argument('--kifajl', default='hideg.json')
    ap.add_argument('--top', type=int, default=10)
    a = ap.parse_args()
    {'meleg': meleg, 'hideg': hideg_vezerlo, 'hideg_egy': hideg, 'http': http_mod, 'lassu': lassu}[a.mod](a)


if __name__ == '__main__':
    main()
