"""A lassusag_meres.py JSON-kimenetéből a napló táblái (markdown). Használat: python osszefoglal.py <a --ki könyvtár>"""
import json
import os
import statistics
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

K = sys.argv[1] if len(sys.argv) > 1 else '/tmp/meres'


def bet(nev):
    p = os.path.join(K, nev)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None


def ms(x):
    return '%.0f' % (1000 * x) if x >= 0.0095 else '%.1f' % (1000 * x)


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, max(0, int(round(p * len(xs))) - 1))]


def med(xs):
    return statistics.median(xs)


meleg = bet('meleg.json')
if meleg:
    print('### M1. Meleg lapelőállítás (folyamaton belül, lap-LRU kiürítve, n=%d kérés/lap), ms\n' % len(next(iter(meleg.values()))['futasok']))
    print('| lap | URL | valódi teljes (median / p95 / max) | db | python | render | flask | lekérdezés (db) | sor | LRU-találat | 304 | válasz (B) | gzip (B) |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for k, v in meleg.items():
        f = v['futasok']
        u = [x['teljes_ures'] for x in f]
        b = {c: med([x['bontas'][c] for x in f]) for c in ('db', 'python', 'render', 'flask')}
        mu = med([x['teljes_muszerezett'] for x in f])
        sz = {c: round(100 * b[c] / sum(b.values())) for c in b}
        print('| %s | `%s` | %s / %s / %s | %s (%d%%) | %s (%d%%) | %s (%d%%) | %s (%d%%) | %d | %d | %s | %s | %d | %d |' % (
            v['tipus'], v['ut'], ms(med(u)), ms(pct(u, .95)), ms(max(u)), ms(b['db']), sz['db'], ms(b['python']), sz['python'], ms(b['render']), sz['render'],
            ms(b['flask']), sz['flask'], med([x['lekerdezes_db'] for x in f]), med([x['sorok'] for x in f]), ms(med(v['lru_talalat'])), ms(med(v['h304'])),
            v['meret_bajt'], v['meret_gzip']))
    print()

hideg = {}
for nev in ('hideg.json', 'hideg_elso.json', 'hideg_uj.json', 'hideg_elomelegit.json'):
    for k, v in (bet(nev) or {}).items():
        if k.endswith('elomelegit=1') and k.split('|')[0] != 'fej_Zsolt119':
            continue
        hideg.setdefault(k, [])
        if not (nev == 'hideg_elomelegit.json' and k.endswith('elomelegit=0')):
            hideg[k] += v
if hideg:
    print('### M2. Hideg (friss folyamat, kiürített OS-gyorsítótár; n=%d), s\n' % len(max(hideg.values(), key=len)))
    print('| lap | változat | teljes (median / min–max) | db | python | render | flask | lekérdezés | indulás: import + létrehozás | előmelegítés vége |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for k, sor in hideg.items():
        if not sor:
            continue
        kulcs, valt, elo = k.split('|')
        t = [x['teljes'] for x in sor]
        b = {c: med([x['bontas'][c] for x in sor]) for c in ('db', 'python', 'render', 'flask')}
        ind = med([x['import_s'] + x['letrehoz_s'] for x in sor])
        em = [x['elomelegit_s'] for x in sor if x.get('elomelegit_s') is not None]
        print('| %s | %s, %s | %.2f / %.2f–%.2f | %.2f | %.2f | %.2f | %.2f | %d | %.2f | %s |' % (
            kulcs, 'első kérés a folyamat indulása után' if valt == 'elso' else 'új lap bemelegedett folyamatban', elo, med(t), min(t), max(t),
            b['db'], b['python'], b['render'], b['flask'], med([x['lekerdezes_db'] for x in sor]), ind, ('%.2f' % med(em)) if em else '—'))
    print()
    print('A hideg első kérés leglassabb lekérdezései (a futások közül az elsőé):\n')
    for k, sor in hideg.items():
        if k.endswith('elomelegit=0') and '|elso|' in k and sor:
            print('- `%s`: ' % k.split('|')[0] + '; '.join('%s… %.2f s (%d sor)' % (l['sql'][:70], l['t'], l['sor']) for l in sor[0]['leglassabb_lek']))
    print()

http = bet('http.json')
if http:
    print('### M3. HTTP (gunicorn gthread 1×4, loopback, új kapcsolat/kérés), ms; az indulás a `/statusz` első válaszáig: %.1f s\n' % http['inditas_statusz_s'])
    print('| lap | 1. kérés teljes (X-Cache) | LRU-találat: TTFB median | teljes median | p95 | válasz (B) | gzip (B) | letöltés-többlet (teljes−TTFB) |')
    print('|---|---|---|---|---|---|---|---|')
    for k, v in http['oldalak'].items():
        f0 = [x for x in v['futasok'] if 'hiba' not in x]
        if not f0:
            continue
        f = f0[1:] or f0
        tt = [x['teljes'] for x in f]
        print('| %s | %s (%s) | %s | %s | %s | %d | %d | %s |' % (k, ms(f0[0]['teljes']), f0[0]['x_cache'], ms(med([x['ttfb'] for x in f])), ms(med(tt)), ms(pct(tt, .95)), v['meret'], v['meret_gzip'],
                                                         ms(med([x['teljes'] - x['ttfb'] for x in f]))))
    print('\nStatikus erőforrások (az első oldalon hivatkozottak):\n')
    print('| erőforrás | B | gzip B | teljes median (ms) | Cache-Control |')
    print('|---|---|---|---|---|')
    for k, v in http['statikus'].items():
        print('| `%s` | %d | %d | %s | %s |' % (k, v['meret'], v['meret_gzip'], ms(med(v['teljes'])), v['cache_control']))
    print()

lassu = bet('lassu.json')
if lassu:
    print('### M4. A 10 leglassabb lekérdezés (meleg, egy kérésben; a lekérdezés teljes ideje az execute + a sorok olvasása)\n')
    print('| # | idő (ms) | sor | hívás / oldalak | SQL (rövidítve) | terv |')
    print('|---|---|---|---|---|---|')
    for i, x in enumerate(lassu['top'], 1):
        print('| %d | %s | %d | %d / %s | `%s` | %s |' % (i, ms(x['t']), x['sor'], x['hivas'], ', '.join(x['oldalak'][:4]), x['sql'][:150].replace('|', '¦'), '<br>'.join(t.replace('|', '¦') for t in x['terv'][:5])))
    print('\nN+1-gyanú (≥10 azonos SQL egy kérésben):\n')
    for x in lassu['n_plus_1']:
        print('- %s: %d× `%s` (összesen %s ms)' % (x['oldal'], x['db'], x['sql'][:110], ms(x['ossz_t'])))
