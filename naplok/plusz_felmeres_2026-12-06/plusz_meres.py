"""Plusz-felmérés (2026-12-06): a héber (BDB) és a görög (Thayer) oldal versre érvényes jelentéspontjának
lefedése, Károli-pár, LXX / héber háttér. Csak olvas; split('\t'), csv nélkül."""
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
                fej = m
                continue
            yield dict(zip(fej, m))


def norm(st, el):
    m = re.match(el + r'0*(\d+)', st or '')
    return el + m.group(1).zfill(4) if m else None


def pct(a, b):
    return f'{a} / {b} = {100*a/b:.1f}%' if b else f'{a} / 0'

# ---------- HÉBER ----------
print('=== HÉBER ===')
vj = list(sorok(R + 'adat/bdb_vers_jelentes.tsv'))
elo = [r for r in vj if r['szurt'] == '0']
print('bdb_vers_jelentes sor', len(vj), 'élő', len(elo))
print('utvonal (élő):', Counter('fej' if r['utvonal'] == 'fej' else 'tagolatlan' if r['utvonal'] == 'tagolatlan' else 'pont' for r in elo))
pont = [r for r in elo if r['utvonal'] not in ('fej', 'tagolatlan')]
print('jelentéspontos', len(pont), 'biztos', sum(r['bizonyossag'] == 'biztos' for r in pont))
print('vers_feloldas:', Counter(r['vers_feloldas'] for r in vj).most_common())
fj = Counter(r['allapot'] for r in sorok(R + 'adat/bdb_forras_javitas.tsv'))
print('bdb_forras_javitas allapot:', fj.most_common())
fo = defaultdict(set)
for r in sorok(R + 'adat/forditasok.tsv'):
    if r['allapot'] != 'elavult' and r['forditas_hu'].strip():
        fo[r['szotar']].add(r['strong'])
print('fordítás Strong:', {k: len(v) for k, v in fo.items()})

# jelentéspontszám Strongonként
def pontszam(p):
    c = Counter(); van = set()
    for r in sorok(p):
        s = r['strong']; van.add(s)
        if r['utvonal'] not in ('cim', 'fej'):
            c[s] += 1
    return c, van

bpont, bvan = pontszam(R + 'adat/bdb_szakaszok.tsv')
bidez = set((r['strong'], r['karoli_vers']) for r in pont)
bidez_mt = set((r['strong'], r['mt_vers']) for r in pont)

tahot = []
for r in sorok(R + 'konkordancia/TAHOT_kivonat.tsv'):
    for part in (r['Strong-szám'] or '').split('+'):
        s = norm(part, 'H')
        if s and not s.startswith('H9'):
            tahot.append((r['Igehely'], s))
hfrek = Counter(s for _, s in tahot)
print('TAHOT vers-szó (H9xxx nélkül)', len(tahot), 'Strong', len(hfrek))


def osztalyoz(tok, pontsz, van, idez, frek, kuszob=None, konyv=None):
    c = Counter(); kozel = Counter()
    for v, s in tok:
        if konyv and not konyv(v):
            continue
        if kuszob and frek[s] >= kuszob:
            continue
        if s not in van:
            c['nincs_szocikk'] += 1; continue
        if (s, v) in idez:
            c['pontos'] += 1
        elif pontsz[s] <= 1:
            c['trivialis'] += 1
        else:
            c['kozelito'] += 1; kozel[s] += 1
    return c, kozel


def kiir(nev, c):
    n = sum(c.values()); jo = c['pontos'] + c['trivialis']
    print(f'  {nev}: n={n} pontos={c["pontos"]} triv={c["trivialis"]} közelítő={c["kozelito"]} szócikk nélkül={c["nincs_szocikk"]} → pontos+triv {pct(jo, n)}')

for nev, pref in [('Jónás', 'Jón '), ('Ruth', 'Ruth '), ('Zsoltárok', 'Zsolt ')]:
    for k in (None, 100, 50):
        c, _ = osztalyoz(tahot, bpont, bvan, bidez, hfrek, k, lambda v, p=pref: v.startswith(p))
        kiir(f'{nev} <{k}', c)
c1, _ = osztalyoz(tahot, bpont, bvan, bidez, hfrek, None, lambda v: v.startswith('1Móz ') and int(v.split()[1].split(':')[0]) <= 11)
kiir('1Móz 1-11 minden', c1)
for k in (None, 100, 50):
    c, koz = osztalyoz(tahot, bpont, bvan, bidez, hfrek, k)
    kiir(f'TELJES ÓSZ <{k}', c)
    if k is None:
        hkoz = koz; hossz = sum(c.values())
print('  a közelítő vers-szavak leggyakoribb Strongjai (teljes ÓSZ):')
kum = 0; tot = sum(hkoz.values())
for i, (s, n) in enumerate(hkoz.most_common(100), 1):
    kum += n
    if i <= 15 or i in (20, 50, 100):
        print(f'   {i:3} {s} {n} pontszám={bpont[s]} kum={kum} ({100*kum/tot:.1f}% a közelítőkből, {100*kum/hossz:.1f}% minden szóból)')
# MT-számmal is (ellenőrzés)
c, _ = osztalyoz(tahot, bpont, bvan, bidez | bidez_mt, hfrek)
kiir('TELJES ÓSZ, Károli- vagy MT-kulccsal', c)

# Károli-pár ÓSZ és ÚSZ
nyelv = {}
stat = defaultdict(Counter)
for p in glob.glob(R + 'adat/karoli_strong/szavak_*.tsv'):
    rs = list(sorok(p))
    el = 'H' if any((r.get('strong') or '').startswith('H') for r in rs) else 'G'
    for r in rs:
        s = r.get('strong') or ''
        k = stat[el]
        if r['oldal'] == 'hu':
            k['hu'] += 1
            if r['allapot'] == 'parositva':
                k['hu_par'] += 1
                if s and not s.startswith('H9'):
                    k['hu_tart'] += 1
        else:
            k['er'] += 1
            if r['allapot'] == 'parositva':
                k['er_par'] += 1
                if not s.startswith('H9'):
                    k['er_tart'] += 1
            if not s.startswith('H9'):
                k['er_nem9'] += 1
for el, k in stat.items():
    print(f'Károli {el}: magyar token {k["hu"]}, párosítva {pct(k["hu_par"], k["hu"])}, tartalmas (H9 nélkül) {pct(k["hu_tart"], k["hu"])}; eredeti token {k["er"]}, párosítva {pct(k["er_par"], k["er"])}, H9 nélkül {pct(k["er_tart"], k["er_nem9"])}')

# Macula héber LXX
mt = 0; mg = 0; gorog_hasznalat = Counter()
for p in glob.glob(R + 'konkordancia/Macula_heber_*.tsv'):
    for r in sorok(p):
        mt += 1
        if (r.get('gorog_lxx') or '').strip():
            mg += 1
        g = norm(r.get('gorog_strong'), 'G')
        if g:
            gorog_hasznalat[g] += 1
print('Macula héber token', pct(mg, mt), '; görög Strong LXX-ben', len(gorog_hasznalat))

# ---------- GÖRÖG ----------
print('\n=== GÖRÖG ===')
USZ = ['Mt', 'Mk', 'Lk', 'Ján', 'ApCsel', 'Róm', '1Kor', '2Kor', 'Gal', 'Ef', 'Fil', 'Kol', '1Thessz', '2Thessz', '1Tim', '2Tim', 'Tit', 'Filem', 'Zsid', 'Jak', '1Pét', '2Pét', '1Ján', '2Ján', '3Ján', 'Júd', 'Jel']
tagnt = []
for r in sorok(R + 'konkordancia/TAGNT_kivonat.tsv'):
    for part in (r['Strong-szám'] or '').split('+'):
        s = norm(part, 'G')
        if s:
            tagnt.append((r['Igehely'], s))
konyvek_tagnt = Counter(v.split()[0] for v, _ in tagnt)
print('TAGNT vers-szó', len(tagnt), 'könyvek', len(konyvek_tagnt), sorted(konyvek_tagnt)[:30])
gfrek = Counter(s for _, s in tagnt)
tv = list(sorok(R + 'adat/thayer_vers_jelentes.tsv'))
tk = Counter(r['konyv'] for r in tv)
usz_k = set(konyvek_tagnt)
tv_usz = [r for r in tv if r['konyv'] in usz_k]
print('thayer_vers_jelentes sor', len(tv), 'Strong', len(set(r['strong'] for r in tv)), '; ÚSZ-könyvben', len(tv_usz), '; ÓSZ/egyéb', len(tv) - len(tv_usz))
print('utvonal:', Counter('fej' if r['utvonal'] == 'fej' else 'pont' for r in tv).most_common(), '; ÚSZ-ben:', Counter('fej' if r['utvonal'] == 'fej' else 'pont' for r in tv_usz).most_common())
print('Filem/Júd sor:', tk.get('Filem'), tk.get('Júd'))
tpont, tvan = pontszam(R + 'adat/thayer_szakaszok.tsv')
tidez = set((r['strong'], r['karoli_vers']) for r in tv if r['utvonal'] != 'fej')
print('Thayer Strong szakasztáblában', len(tvan), '; ≤1 jelentéspontú', sum(1 for s in tvan if tpont[s] <= 1))
pelda = [(r['strong'], r['karoli_vers']) for r in tv_usz[:3]]
print('kulcsminta', pelda, [v for v, s in tagnt[:3]])

for nev in ['Filem', 'Júd', '2Ján', 'Jak', 'Gal', 'Mk', 'Ján']:
    for k in (None, 100, 50):
        c, _ = osztalyoz(tagnt, tpont, tvan, tidez, gfrek, k, lambda v, n=nev: v.split()[0] == n)
        kiir(f'{nev} <{k}', c)
for k in (None, 100, 50):
    c, koz = osztalyoz(tagnt, tpont, tvan, tidez, gfrek, k)
    kiir(f'TELJES ÚSZ <{k}', c)
    if k is None:
        gkoz = koz; gossz = sum(c.values()); gc = c
print('  a közelítő vers-szavak leggyakoribb Strongjai (teljes ÚSZ):')
kum = 0; tot = sum(gkoz.values())
for i, (s, n) in enumerate(gkoz.most_common(100), 1):
    kum += n
    if i <= 15 or i in (20, 50, 100):
        print(f'   {i:3} {s} {n} pontszám={tpont[s]} kum={kum} ({100*kum/tot:.1f}% a közelítőkből, {100*kum/gossz:.1f}% minden szóból)')
# szócikk nélküli Strongok
nsz = Counter(s for v, s in tagnt if s not in tvan)
print('szócikk nélküli TAGNT-Strong', len(nsz), 'token', sum(nsz.values()), nsz.most_common(5))
# héber háttér: NT-token, amelynek Strongja az LXX-ben héber szó megfelelője
for kuszob in (1, 2):
    hat = sum(1 for _, s in tagnt if gorog_hasznalat[s] >= kuszob)
    strongs = set(s for _, s in tagnt)
    print(f'héber háttér (LXX-ben ≥{kuszob}x): token {pct(hat, len(tagnt))}; Strong {pct(sum(1 for s in strongs if gorog_hasznalat[s] >= kuszob), len(strongs))}')
# Thayer javítások
print('thayer_forras_javitas:', Counter(r['allapot'] for r in sorok(R + 'adat/thayer_forras_javitas.tsv')).most_common())
try:
    sj = list(sorok(R + 'adat/szotar_hu_javitas.tsv'))
    print('szotar_hu_javitas fej', list(sj[0].keys())[:8], 'sor', len(sj))
    kulcs = [k for k in sj[0] if k in ('szotar', 'forras', 'lexikon')]
    if kulcs:
        print(' szótáranként', Counter(r[kulcs[0]] for r in sj).most_common())
except FileNotFoundError:
    print('szotar_hu_javitas nincs')
print('TAGNT_valtozatok sor', sum(1 for _ in sorok(R + 'konkordancia/TAGNT_valtozatok.tsv')), '; SBLGNT_apparatus sor', sum(1 for _ in sorok(R + 'konkordancia/SBLGNT_apparatus.tsv')))
print('nem_tr_parositott sor', sum(1 for _ in sorok(R + 'adat/karoli_strong/nem_tr_parositott.tsv')))
