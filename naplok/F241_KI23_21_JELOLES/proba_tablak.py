"""proba_tablak.py — a `folytatas` oszlop és a fogyasztók átváltásának bizonyítása próbamásolaton (F241-KI23.21).

python proba_tablak.py REGI UJ KIMENET   REGI: klón az átváltás előtti kóddal (f9636c22d); UJ: klón az új kóddal. Mindkettő `scratch` alatt.
(1) régi kód, oszlop nélkül és oszloppal: a generált táblák törzse azonos; (2) új kód, oszlop nélkül: azonos a régivel; (3) új kód, a beíró
egyetlen parancsával: a kimenet eltérései név szerint a KIMENET mappába; (4) a megjelenítő függvények szavanként, a négy lap szavaira
soronként; (5) a kapuk és a tesztek a beírt állapoton zöldek. A `#` fejlécsorok (bemenet- és kód-hash) nem számítanak a törzsbe.
"""
import collections
import json
import os
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
REGI, UJ, KI = (os.path.abspath(x) for x in sys.argv[1:4])
for p in (REGI, UJ):
    if 'scratch' not in p.replace('\\', '/').split('/'):
        raise SystemExit('csak próbaklónon futhat')
TS = '2026-12-24'
TABLA, HU, VJ, SZP = ('adat/%s.tsv' % x for x in ('bdb_szakaszok', 'bdb_szakasz_hu', 'bdb_vers_jelentes', 'vers_szabaly_pont'))
NEGY = ('H2403', 'H7451', 'H7843', 'H8034')
bukas = []


def fut(gy, cim, *a, vart=0, bemenet=None):
    t = time.time()
    r = subprocess.run([sys.executable] + list(a), cwd=gy, env=dict(os.environ, PYTHONIOENCODING='utf-8'), capture_output=True, text=True,
                       encoding='utf-8', input=bemenet)
    jo = r.returncode == vart
    bukas.extend([] if jo else [cim])
    print('\n### %s | %s | rc=%d | %.0f mp\n%s' % (cim, 'OK' if jo else 'ELTÉR', r.returncode, time.time() - t, (r.stdout + r.stderr).strip()[-1500:]), flush=True)
    return r.stdout


def torzs(gy, rel):
    with open(os.path.join(gy, *rel.split('/')), encoding='utf-8', newline='') as f:
        return [x.rstrip('\r') for x in f.read().split('\n') if x and not x.startswith('#')]


def general(gy, cim):
    fut(gy, cim + ': magyar illesztés', 'eszkozok/bdb_jelolt/hu_illeszt.py', '--ts', TS)
    fut(gy, cim + ': versjelentés', 'eszkozok/olvaso_szerver/bdb_vers_jelentes.py', '--ts', TS)
    fut(gy, cim + ': versszabály', 'eszkozok/vers_szabaly_pont.py', '--ts', TS)
    return {x: torzs(gy, x) for x in (HU, VJ, SZP)}


def azonos(cim, a, b):
    for x in a:
        jo = a[x] == b[x]
        bukas.extend([] if jo else ['%s %s' % (cim, x)])
        print('%s | %s | %s (%d sor)' % (cim, x, 'azonos' if jo else 'ELTÉR %d sor' % sum(p != q for p, q in zip(a[x], b[x])), len(a[x])), flush=True)


MEGJ = r'''
import sys, json, re
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'eszkozok')
import bdb_tagolas as BT
def tab(p):
    r = [x.rstrip('\r\n').split('\t') for x in open(p, encoding='utf-8', newline='') if x.strip() and not x.startswith('#')]
    return [dict(zip(r[0], m)) for m in r[1:]]
sz, hu = {}, {}
for r in tab('adat/bdb_szakaszok.tsv'): sz.setdefault(r['strong'], []).append(r)
for r in tab('adat/bdb_szakasz_hu.tsv'): hu.setdefault(r['strong'], {})[r['sorszam']] = r
ref = lambda t: len(re.findall(r'\d+:\d+', t or ''))
for s in sorted(sz):
    k, e = BT.szocikkek(sz[s], hu.get(s, {}), lambda u: u)
    fej = []
    fa = {n: BT.szeletelo_alak(sz[s], hu.get(s, {}) if n == 'hu' else {}, n, lambda t: fej.append(t) or {}, ref) for n in ('hu', 'en')}
    print(json.dumps([s, k, sorted(map(str, e.items())), fa['hu'], fa['en'], fej], ensure_ascii=False))
'''


def megjelenites(gy, cim):
    return {x[0]: x[1:] for x in map(json.loads, fut(gy, cim, '-', bemenet=MEGJ).split('\n')[:-1])}


def lapos(x, ut=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from lapos(v, '%s.%s' % (ut, k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from lapos(v, '%s[%d]' % (ut, i))
    else:
        yield ut, x


def teszt(t):
    """A teszt a beírt állapoton; ami a régi kódon, a beírás előtti táblákkal is piros, az nem ennek a munkának a hibája, név szerint kiírva."""
    def futas(gy):
        r = subprocess.run([sys.executable, t], cwd=gy, env=dict(os.environ, PYTHONIOENCODING='utf-8'), capture_output=True, text=True, encoding='utf-8')
        return r.returncode, set(re.findall(r'^(?:FAIL|ERROR): (\w+)', r.stdout + r.stderr, re.M)), r.stdout + r.stderr
    kod, uj, ki = futas(UJ)
    regi = set()
    if kod:
        subprocess.run(['git', '-C', REGI, 'checkout', '-q', '--', 'adat'], check=True)
        regi = futas(REGI)[1]
    jo = not kod or (uj and uj <= regi)
    bukas.extend([] if jo else ['(5) ' + t])
    print('\n### (5) %s | %s | piros: %s; a régi kódon is piros: %s' % (t, 'OK' if jo else 'ELTÉR', sorted(uj) or 0, sorted(uj & regi) or 0), flush=True)
    if not jo:
        print(ki[-1500:], flush=True)


def main():
    os.makedirs(KI, exist_ok=True)
    r0 = general(REGI, 'régi kód, oszlop nélkül')
    m0 = megjelenites(REGI, 'megjelenítés, régi kód')
    fut(UJ, 'oszlop a régi klónba', 'eszkozok/bdb_jelolt/folytatas_jelolt.py', 'oszlop', '--cel', os.path.join(REGI, *TABLA.split('/')), '--ir')
    azonos('(1) régi kód, oszloppal', r0, general(REGI, 'régi kód, oszloppal'))
    fut(REGI, '(1) a teljes szócikk nézete', 'eszkozok/bdb_jelolt/nezet_ellenoriz.py')
    azonos('(2) új kód, oszlop nélkül', r0, general(UJ, 'új kód, oszlop nélkül'))
    subprocess.run(['git', '-C', UJ, 'checkout', '-q', '--', 'adat'], check=True)
    fut(UJ, '(3) a beíró parancsa', 'eszkozok/bdb_jelolt/folytatas_jelolt.py', 'ujraszamol', '--ts', TS, '--ir')
    fut(UJ, '(3) versszabály', 'eszkozok/vers_szabaly_pont.py', '--ts', TS)
    fut(UJ, '(3) a teljes szócikk nézete', 'eszkozok/bdb_jelolt/nezet_ellenoriz.py')
    r3 = {x: torzs(UJ, x) for x in (HU, VJ, SZP)}
    for rel in r0:
        fej, c = r0[rel][0].split('\t'), collections.Counter()
        kihagy = [i for i, o in enumerate(fej) if o == 'proveniencia']
        ki = ['strong\tsorszam\toszlop\tregi\tuj']
        if len(r0[rel]) != len(r3[rel]):
            bukas.append('(3) %s sorszáma' % rel)
        for a, b in zip(r0[rel][1:], r3[rel][1:]):
            x, y = a.split('\t'), b.split('\t')
            for i, o in enumerate(fej):
                if x[i] != y[i]:
                    c[o] += 1
                    if i not in kihagy:
                        ki.append('\t'.join((x[fej.index('strong')], x[fej.index('sorszam')] if 'sorszam' in fej else x[1], o, x[i][:120], y[i][:120])))
        print('(3) %s eltérő cellái: %s; a négy lap szavaira: %d' % (rel, dict(c), sum(x.split('\t')[0] in NEGY for x in ki[1:])), flush=True)
        with open(os.path.join(KI, 'proba_%s' % rel.split('/')[1]), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(['# proveniencia: scope=%s, a régi kód és a beírt próbaállapot eltérése | forras=proba_tablak.py | ts=%s' % (rel, TS)] + ki) + '\n')
    m3 = megjelenites(UJ, '(4) megjelenítés, beírt állapot')
    ki, c = ['strong\tnezet\thely\tregi\tuj'], collections.Counter()
    for s in sorted(set(m0) | set(m3)):
        for nev, a, b in zip(('kartya', 'elnyelt', 'olvaso_hu', 'olvaso_en', 'fej'), m0.get(s, []), m3.get(s, [])):
            if a != b:
                c[nev] += 1
                x, y = dict(lapos(a)), dict(lapos(b))
                for h in sorted(set(x) | set(y)):
                    if x.get(h) != y.get(h):
                        ki.append('\t'.join((s, nev, h, str(x.get(h))[:120], str(y.get(h))[:120])).replace('\n', ' '))
    print('(4) eltérő szavak nézetenként: %s; a négy lap eltérő helyei:' % dict(c))
    for x in ki[1:]:
        if x.split('\t')[0] in NEGY:
            print('  ' + x)
    with open(os.path.join(KI, 'proba_megjelenites.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(['# proveniencia: scope=bdb_tagolas.szocikkek és szeletelo_alak minden BDB-szóra | forras=proba_tablak.py | ts=%s' % TS] + ki) + '\n')
    for t in ('eszkozok/teszt_bdb_folytatas.py', 'eszkozok/bdb_jelolt/teszt_hu_illeszt.py', 'eszkozok/teszt_bdb_tagolas.py', 'eszkozok/bdb_jelolt/teszt_bont.py',
              'eszkozok/teszt_bdb_egyreteg.py', 'eszkozok/olvaso_szerver/teszt_bdb_vers_jelentes.py'):
        teszt(t)
    fut(UJ, '(5) ellenoriz 26., 52., 53. szabály', '-', bemenet="import sys; sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0,'eszkozok')\n"
        "import ellenoriz as E\nr=[f('adat') for f in (E.szabaly26_bdb_szakasz_hu, E.szabaly52_bdb_folytatas, E.szabaly53_ures_magyar)]\n"
        "[print(x.verdict, x.n, x.cim, x.megjegyzes, (x.peldak or [])[:5] if x.verdict == 'SÉRTÉS' else '') for x in r]\nsys.exit(any(x.verdict == 'SÉRTÉS' for x in r))\n")
    print('\nEREDMÉNY: %s' % ('MINDEN VÁRT' if not bukas else 'ELTÉR: ' + '; '.join(bukas)))
    return 1 if bukas else 0


if __name__ == '__main__':
    sys.exit(main())
