"""Plusz-felmérés, 2. kör: Károli-arány pontosítása, a kirakat-fejezetek, funkciószók nélküli arány, ÚSZ→ÓSZ kereszthivatkozás."""
import sys, glob, re
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
R = 'D:/Claude/Bible-Study/gallant-pare-7fc426/'


def sorok(p):
    with open(p, encoding='utf-8') as f:
        fej = None
        for s in f:
            s = s.rstrip('\n').rstrip('\r')
            if not s or s.startswith('#'):
                continue
            m = s.split('\t')
            if fej is None:
                fej = m; continue
            yield dict(zip(fej, m))


def norm(st, el):
    m = re.match(el + r'0*(\d+)', st or '')
    return el + m.group(1).zfill(4) if m else None


def pct(a, b):
    return f'{a} / {b} = {100*a/b:.1f}%' if b else f'{a} / 0'

# 1. Károli: magyar token tartalmas héber/görög párral (bármely rész nem H9)
st = defaultdict(Counter)
for p in glob.glob(R + 'adat/karoli_strong/szavak_*.tsv'):
    rs = list(sorok(p))
    el = 'H' if any('H' in (r.get('strong') or '') for r in rs) else 'G'
    for r in rs:
        if r['oldal'] != 'hu':
            if el == 'G':
                s = r.get('strong') or ''
                st['Ger']['tok'] += 1
                if s != 'G3588':
                    st['Ger']['nemnevelo'] += 1
                    if r['allapot'] == 'parositva':
                        st['Ger']['nemnevelo_par'] += 1
            continue
        k = st[el]; k['hu'] += 1
        if r['allapot'] == 'parositva':
            k['par'] += 1
            reszek = [x for x in (r.get('strong') or '').split('+') if x]
            if any(not x.startswith('H9') for x in reszek):
                k['tart'] += 1
        k['allapot_' + r['allapot']] += 1
for el in ('H', 'G'):
    k = st[el]
    print(f'Károli {el}: magyar {k["hu"]}, párosítva {pct(k["par"], k["hu"])}, tartalmas pár a párosítottakon {pct(k["tart"], k["par"])}, a minden magyar tokenen {pct(k["tart"], k["hu"])}; betoldás {k["allapot_betoldas"]}, függőben {k["allapot_fuggoben"]}')
g = st['Ger']
print('Görög token névelő nélkül, Károli-párral:', pct(g['nemnevelo_par'], g['nemnevelo']))

# 2. A kirakat-fejezetek és a funkciószók
def pontszam(p):
    c = Counter(); van = set()
    for r in sorok(p):
        van.add(r['strong'])
        if r['utvonal'] not in ('cim', 'fej'):
            c[r['strong']] += 1
    return c, van


def tokenek(p, el, kihagy9):
    out = []
    for r in sorok(p):
        for part in (r['Strong-szám'] or '').split('+'):
            s = norm(part, el)
            if s and not (kihagy9 and s.startswith('H9')):
                out.append((r['Igehely'], s))
    return out

bpont, bvan = pontszam(R + 'adat/bdb_szakaszok.tsv')
bidez = set((r['strong'], r['karoli_vers']) for r in sorok(R + 'adat/bdb_vers_jelentes.tsv') if r['szurt'] == '0' and r['utvonal'] not in ('fej', 'tagolatlan'))
tpont, tvan = pontszam(R + 'adat/thayer_szakaszok.tsv')
tidez = set((r['strong'], r['karoli_vers']) for r in sorok(R + 'adat/thayer_vers_jelentes.tsv') if r['utvonal'] != 'fej')
heb = tokenek(R + 'konkordancia/TAHOT_kivonat.tsv', 'H', True)
gor = tokenek(R + 'konkordancia/TAGNT_kivonat.tsv', 'G', False)

# funkciószók [definíció]: héber tárgyjelölő, elöljárók, kötő- és viszonyszók; görög névelő, kötőszók, névmás, elöljárók
HFUNK = {'H0853', 'H0413', 'H5921', 'H0834', 'H3588', 'H3808', 'H3605', 'H4480', 'H5973', 'H0854', 'H0518', 'H3651', 'H1571', 'H0408', 'H2009', 'H6440'}
GFUNK = {'G3588', 'G2532', 'G0846', 'G1161', 'G1722', 'G3756', 'G1519', 'G3739', 'G3778', 'G3754', 'G1063', 'G1537', 'G1909', 'G3361', 'G4314', 'G2443', 'G0575', 'G1223', 'G3326', 'G3767', 'G0235', 'G5259', 'G4012', 'G5613', 'G2596', 'G1473', 'G4771', 'G1438'}


def osszeg(tok, pontsz, van, idez, szuro, funk=frozenset()):
    c = Counter()
    for v, s in tok:
        if not szuro(v) or s not in van:
            continue
        if s in funk:
            c['funkcio'] += 1
        elif (s, v) in idez:
            c['pontos'] += 1
        elif pontsz[s] <= 1:
            c['trivialis'] += 1
        else:
            c['kozelito'] += 1
    n = c['pontos'] + c['trivialis'] + c['kozelito']
    return c, n


def ki(nev, c, n):
    jo = c['pontos'] + c['trivialis']
    print(f'  {nev}: pontos {c["pontos"]}, triv {c["trivialis"]}, közelítő {c["kozelito"]}, funkciószó {c["funkcio"]} → pontos+triv {pct(jo, n)}')

print('A kirakat-fejezetek (szócikk nélküli Strong kihagyva):')
for nev, tok, pa in [('Jónás 1', heb, (bpont, bvan, bidez)), ('Jakab 1', gor, (tpont, tvan, tidez)), ('Márk 1', gor, (tpont, tvan, tidez))]:
    kv = nev.replace('Jónás', 'Jón').replace('Jakab', 'Jak').replace('Márk', 'Mk')
    sz = lambda v, kv=kv: v.startswith(kv + ':')
    c, n = osszeg(tok, *pa, sz)
    ki(nev + ', minden szó', c, n)
    c, n = osszeg(tok, *pa, sz, HFUNK if tok is heb else GFUNK)
    ki(nev + ', funkciószók külön', c, n)
print('Teljes korpusz, funkciószók külön:')
c, n = osszeg(heb, bpont, bvan, bidez, lambda v: True, HFUNK); ki('ÓSZ', c, n)
c, n = osszeg(gor, tpont, tvan, tidez, lambda v: True, GFUNK); ki('ÚSZ', c, n)
print('A javítandó (Strong, vers) párok (közelítő, funkciószók nélkül):')
for nev, tok, pa, funk in [('ÓSZ', heb, (bpont, bvan, bidez), HFUNK), ('ÚSZ', gor, (tpont, tvan, tidez), GFUNK)]:
    pont, van, idez = pa
    parok = set((s, v) for v, s in tok if s in van and s not in funk and (s, v) not in idez and pont[s] > 1)
    sc = Counter(s for s, v in parok)
    print(f'  {nev}: {len(parok)} pár, {len(sc)} Strong; a 100 leggyakoribb Strong {sum(n for _, n in sc.most_common(100))} pár; a 300 leggyakoribb {sum(n for _, n in sc.most_common(300))}')
    # arany: a BDB/Thayer által idézett, többpontos párok száma ugyanezeknél a Strongoknál
    arany = Counter(s for s, v in idez if s in sc)
    print(f'    aranymintának használható idézett pár ugyanezeknél a Strongoknál: {sum(arany.values())}; Strong, amelynél < 10 idézett pár van: {sum(1 for s in sc if arany[s] < 10)}')
# szócikk nélküli héber Strongok
hn = Counter(s for v, s in heb if s not in bvan)
print('Héber szócikk nélküli Strong', len(hn), 'token', sum(hn.values()), hn.most_common(8))

# 3. ÚSZ → ÓSZ kereszthivatkozás (Károli-KH) a görög „idézet” helyett
kh = list(sorok(R + 'konkordancia/Karoli_KH_javitott.tsv'))
NT = {'Matt', 'Mark', 'Luke', 'John', 'Acts', 'Rom', '1Cor', '2Cor', 'Gal', 'Eph', 'Phil', 'Col', '1Thess', '2Thess', '1Tim', '2Tim', 'Titus', 'Phlm', 'Heb', 'Jas', '1Pet', '2Pet', '1John', '2John', '3John', 'Jude', 'Rev', 'Mat', 'Mar', 'Luk', 'Joh', 'Act', 'Php', 'Tit', 'Jam', '1Jn', '2Jn', '3Jn', 'Jud', '1Th', '2Th', '1Co', '2Co'}
ki_ = Counter()
for r in kh:
    a = r['igehely'].split('.')[0]; b = r['kapcsolodo'].split('.')[0]
    ki_[(a in NT, b in NT)] += 1
print('Károli-KH (javított) sor', len(kh), '; (forrás ÚSZ, cél ÚSZ):', ki_.most_common(), '; szint:', Counter(r['szint'] for r in kh).most_common())
print('könyvkódok mintája', Counter(r['igehely'].split('.')[0] for r in kh).most_common(70)[40:70])
