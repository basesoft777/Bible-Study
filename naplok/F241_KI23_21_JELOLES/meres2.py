"""Két könnyű mérés: a KI23.5 lista és a 102 cella átfedése; a páratlan zárójelű magyar cellák és a BDB-ZAROJEL számláló."""
import sys, io, collections, subprocess
sys.stdout.reconfigure(encoding='utf-8')
W = 'D:/Claude/Bible-Study/f241-ki23-21-jeloles/'
sys.path.insert(0, W + 'eszkozok')
import folt_szamlalo as FS
def tab(szoveg):
    r = [x.rstrip('\r').split('\t') for x in szoveg.split('\n') if x.strip() and not x.startswith('#')]
    return [dict(zip(r[0], m)) for m in r[1:]]
def olvas(p): return tab(io.open(W + p, encoding='utf-8', newline='').read())
hu = olvas('adat/bdb_szakasz_hu.tsv'); huk = {(r['strong'], r['sorszam']): r for r in hu}
hatar = olvas('naplok/F241_KI23_21/hatar_lista.tsv')
cs = tab(subprocess.run(['git', '-C', W, 'show', 'origin/claude/f241-ki23-5-szal:naplok/BEOLVASZTAS/bdb_igehely/csere/ki23_5.tsv'], capture_output=True, check=True).stdout.decode('utf-8'))
cella = {(r['strong'], r['sorszam']): r for r in hatar}; st102 = {k[0] for k in cella}
print('határlista cella %d, szó %d; a mai kategóriák: %s' % (len(cella), len(st102), collections.Counter(huk[k]['kategoria'] for k in cella)))
ford = collections.defaultdict(list)
for r in olvas('adat/forditasok.tsv'):
    if r['szotar'] == 'BDB' and r['strong'] in st102: ford[r['strong']].append(r)
print('a szavak fordítássorai:', collections.Counter(len(v) for v in ford.values()))
en, hun, nemtal = [], [], 0; hu_szo = 0; mind_hu = set()
for c in cs:
    k = dict(x.split('=', 1) for x in c['kulcs'].split('|'))
    if c['tabla'].endswith('bdb_szakaszok.tsv'):
        if (k['strong'], k['sorszam']) in cella: en.append((k['strong'], k['sorszam']))
    elif k['strong'] in st102:
        hu_szo += 1
        sorok = [r for r in ford[k['strong']] if all(r.get(a) == b for a, b in k.items() if a not in ('mezo',))]
        if len(sorok) != 1: nemtal += 1; continue
        t = sorok[0]['forditas_hu']; n = int(c['elofordulas'].split('/')[0]); p = -1
        for _ in range(n): p = t.find(c['regi'], p + 1)
        if p < 0: nemtal += 1; continue
        v = p + len(c['regi']); erint = []
        for (s, z), h in cella.items():
            if s != k['strong']: continue
            for a, b in ((h['regi_kezdet'], h['regi_hossz']), (h['uj_kezdet'], h['uj_hossz'])):
                if a and b and int(a) < v and p < int(a) + int(b): erint.append((s, z)); break
        if erint: hun.append((c['regi'], c['uj'])); mind_hu.update(erint)
print('KI23.5 csere: %d; angol csere a 102 cella során: %d (%d cella)' % (len(cs), len(en), len(set(en))))
print('magyar csere a 41 szó valamelyikében: %d; a régi vagy új tartományt éri: %d csere, %d cella; nem található: %d' % (hu_szo, len(hun), len(mind_hu), nemtal))
print('érintett cellák (angol VAGY magyar): %d: %s' % (len(set(en) | mind_hu), ', '.join('%s/%s' % x for x in sorted(set(en) | mind_hu, key=lambda x: (x[0], int(x[1]))))))
# --- zárójel
oszt = {(r['strong'], r['sorszam']): r['osztaly'] for r in olvas('naplok/F241_KI23_21/angol_szakasz_osztaly.tsv')}
print('osztály:', collections.Counter(oszt.values()))
tervezo, tel = set(), set()
for l in io.open('D:/Claude/scratch/kapitany-9abed60c/fable/n2_ki.tsv', encoding='utf-8'):
    t = l.rstrip('\n').split('\t')
    if t[3] == 'bekezdes' and t[0] != 'elozo_nyitott_veg': tervezo.add((t[1], t[2]))
ki21 = {k for k, o in oszt.items() if o == 'hamis'}
print('tervező %d, KI23.21 hamis %d, közös %d' % (len(tervezo), len(ki21), len(tervezo & ki21)))
def bal(t):
    m = 0
    for c in t:
        if c == '(': m += 1
        elif c == ')':
            m -= 1
            if m < 0: return False
    return m == 0
paratlan = {k for k, r in huk.items() if r['szoveg_hu'] and not bal(r['szoveg_hu'])}
def oszt3(h):
    e = {(s, str(int(z) - 1)) for s, z in h}
    return collections.Counter('hamis' if k in h else 'elozo' if k in e else 'mas' for k in paratlan)
print('páratlan zárójelű magyar cella %d; tervező halmazával %s; KI23.21 halmazával %s' % (len(paratlan), dict(oszt3(tervezo)), dict(oszt3(ki21))))
tal = FS.ok_bdb_zarojel(W); kiv = {r['kulcs'] if 'kulcs' in r else list(r.values())[1] for r in olvas('adat/hibaok_kivetel.tsv') if list(r.values())[0] == 'BDB-ZAROJEL'}
print('BDB-ZAROJEL számláló: %d Strong, kivételen kívül %d' % (len(tal), len(set(tal) - kiv)))
hs = {k[0] for k in ki21}
print('  ebből a szóban van hamis szakasz: %d; kivételen kívüliek közül: %d' % (len(set(tal) & hs), len((set(tal) - kiv) & hs)))
ps = {k[0] for k in paratlan}
print('páratlan cellás szó: %d; ebből a számláló nem jelzi (szószinten kiegyenlítődik): %d' % (len(ps), len(ps - set(tal))))
be = {k for k in paratlan if k in ki21 or (k[0], str(int(k[1]) + 1)) in ki21}
print('a hamis/megelőző páratlan cellák: %d, %d szó; a szavukat a számláló jelzi: %d cella; nem jelzi: %d cella' % (len(be), len({k[0] for k in be}), sum(k[0] in set(tal) for k in be), sum(k[0] not in set(tal) for k in be)))
# a hamis sorok előzőhöz fűzése után a páratlan cellák (a valódi maradék)
sorrend = collections.defaultdict(list)
for r in hu: sorrend[r['strong']].append(r)
db = 0
for s, rr in sorrend.items():
    lanc = []
    for r in rr:
        if (s, r['sorszam']) in ki21 and lanc: lanc[-1] += ' ' + r['szoveg_hu']
        else: lanc.append(r['szoveg_hu'])
    db += sum(1 for x in lanc if x.strip() and not bal(x))
print('a hamis sorok összefűzése után páratlan logikai szakasz: %d' % db)
