"""Görög (Thayer) oldal a #900 szerkezetében: vers–jelentéspont tábla szerkezete, (Strong, vers) lefedés,
verssorrendes szelet oldalszáma (a #900 2.3 szabályával), magyarul és angolul. Csak olvas, split('\t')."""
import sys, re
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
R = 'D:/Claude/Bible-Study/gallant-pare-7fc426/'


def sorok(p):
    fej = None
    for s in open(p, encoding='utf-8'):
        s = s.rstrip('\r\n')
        if not s or s.startswith('#'):
            continue
        m = s.split('\t')
        if fej is None:
            fej = m; continue
        yield dict(zip(fej, m))


def norm(st):
    m = re.match(r'G0*(\d+)', st or '')
    return 'G' + m.group(1).zfill(4) if m else None

# szakaszok: angol és magyar szöveg
en = {}; pont = defaultdict(list); van = set()
for r in sorok(R + 'adat/thayer_szakaszok.tsv'):
    s = r['strong']; van.add(s)
    en[(s, r['sorszam'])] = (r['jel'] + ' ' + r['szoveg']).strip()
    if r['utvonal'] not in ('cim', 'fej'):
        pont[s].append(r['sorszam'])
hu = {}
for r in sorok(R + 'adat/forditasok.tsv'):
    if r['szotar'] == 'Thayer' and r['allapot'] != 'elavult' and r['jelentes_szam'].startswith('sz'):
        hu[(r['strong'], r['jelentes_szam'][2:])] = r['forditas_hu']
teljes_en = defaultdict(int); teljes_hu = defaultdict(int)
for (s, n), t in en.items():
    teljes_en[s] += len(t)
for (s, n), t in hu.items():
    teljes_hu[s] += len(t)
print('Thayer teljes szöveg: angol', sum(teljes_en.values()), 'magyar', sum(teljes_hu.values()))

tv = list(sorok(R + 'adat/thayer_vers_jelentes.tsv'))
fej_tobbpont = sum(1 for r in tv if r['utvonal'] == 'fej' and len(pont[r['strong']]) >= 2)
fej_egy = sum(1 for r in tv if r['utvonal'] == 'fej' and len(pont[r['strong']]) < 2)
print('vers–jelentéspont: fej sor többpontos Strongban', fej_tobbpont, '; legfeljebb egypontos Strongban', fej_egy,
      '; ≤1 pontos Strong', sum(1 for s in van if len(pont[s]) <= 1), '/', len(van))
idez = defaultdict(set)
for r in tv:
    if r['utvonal'] != 'fej':
        idez[(r['strong'], r['karoli_vers'])].add(r['szakasz'])

tok = []
for r in sorok(R + 'konkordancia/TAGNT_kivonat.tsv'):
    for part in (r['Strong-szám'] or '').split('+'):
        s = norm(part)
        if s:
            tok.append((r['Igehely'], s))
frek = Counter(s for _, s in tok)
parok = set((s, v) for v, s in tok if s in van)
fed = sum(1 for p in parok if p in idez)
triv = sum(1 for (s, v) in parok if (s, v) not in idez and len(pont[s]) <= 1)
tobb = [(s, v) for (s, v) in parok if (s, v) not in idez and len(pont[s]) >= 2]
print('(Strong, vers) pár Thayer-szócikkes Strongra', len(parok), '; Thayer-idézett', fed, f'({100*fed/len(parok):.1f}%)',
      '; többpontos, nem idézett', len(tobb), 'Strong', len(set(s for s, v in tobb)))


def szelet(konyv, kuszob=None):
    """#900 2.3: versfej 10, bejegyzés az első (Strong, pont) előfordulásnál; pontos: 60 + a pont szövege;
    triviális: a teljes szócikk; közelítő: 60 + az első pont első 300 karaktere (Strongonként egyszer); igehely 12."""
    latott = set(); kozel_latott = set(); versek = set()
    c = Counter(); kar = {'en': 0, 'hu': 0}; bej = 0
    for v, s in tok:
        if v.split()[0] != konyv or s not in van:
            continue
        if kuszob and frek[s] >= kuszob:
            continue
        if v not in versek:
            versek.add(v); kar['en'] += 10; kar['hu'] += 10
        c['szo'] += 1
        if (s, v) in idez:
            c['pontos'] += 1
            for n in idez[(s, v)]:
                if (s, n) not in latott:
                    latott.add((s, n)); bej += 1
                    kar['en'] += 72 + len(en.get((s, n), '')); kar['hu'] += 72 + len(hu.get((s, n), ''))
        elif len(pont[s]) <= 1:
            c['triv'] += 1
            if (s, 'T') not in latott:
                latott.add((s, 'T')); bej += 1
                kar['en'] += 12 + teljes_en[s]; kar['hu'] += 12 + teljes_hu[s]
        else:
            c['kozel'] += 1
            if s not in kozel_latott:
                kozel_latott.add(s); bej += 1
                n0 = pont[s][0]
                kar['en'] += 72 + min(300, len(en.get((s, n0), ''))); kar['hu'] += 72 + min(300, len(hu.get((s, n0), '')))
    jo = c['pontos'] + c['triv']
    return (f"{konyv} <{kuszob}: vers-szó {c['szo']}, pontos {c['pontos']} + triv {c['triv']} = {jo} ({100*jo/max(1,c['szo']):.1f}%), "
            f"közelítő {c['kozel']}, bejegyzés {bej}; angol {kar['en']} kar = {kar['en']/1800:.0f} A5 / {kar['en']/3200:.0f} A4; "
            f"magyar {kar['hu']} kar = {kar['hu']/1800:.0f} A5 / {kar['hu']/3200:.0f} A4")

for k in ['2Ján', 'Filem', 'Júd', 'Jak', 'Gal', 'Mk', 'Ján']:
    for ku in (50, 100, None):
        print(szelet(k, ku))
# teljes ÚSZ ritka szavas szelet: könyvenként összegezve
for ku in (50, 100):
    ossz = {'en': 0, 'hu': 0}
    for k in sorted(set(v.split()[0] for v, _ in tok)):
        sor = szelet(k, ku)
        m = re.search(r'angol (\d+) kar.*magyar (\d+) kar', sor)
        ossz['en'] += int(m.group(1)); ossz['hu'] += int(m.group(2))
    print(f"mind a 27 könyv <{ku}: angol {ossz['en']} kar = {ossz['en']/1800:.0f} A5; magyar {ossz['hu']} kar = {ossz['hu']/1800:.0f} A5")
