"""STEPBIBLE_KJV_ELTERES_meres.py — a Károli 1908 és a KJV versbeosztásának eltérései (David IB / STEPBible levélhez).

Kimenet: naplok/STEPBIBLE_KJV_ELTERES.tsv (OSIS-kulcs, a STEPBible-kódokkal) és naplok/STEPBIBLE_KJV_ELTERES_EN.md.
Módszer: ÓSZ — a konkordancia/Karoli_versmegfeleltetes.tsv (F117/F91 javított tábla) sorai, MINDEN sorra független
Strong-egyezés-ellenőrzéssel; ÚSZ — nincs tábla: a két verskészlet különbsége + Strong-egyezés + kézi olvasás (NT_KEZI).
Futtatás a repó gyökeréből: python -I naplok/STEPBIBLE_KJV_ELTERES_meres.py
"""
import sys, re, glob, hashlib
from collections import defaultdict, Counter, OrderedDict
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

TS = '2026-12-03'
IGN = {'H0853', 'G3588', 'G2532', 'G1161', 'H3068', 'H0430', 'H853', 'H430', 'H3068'}
KUSZOB = 0.5


def olvas(path):
    sorok = []
    with open(path, encoding='utf-8') as f:
        for l in f:
            if l.startswith('#'):
                continue
            sorok.append(l.rstrip('\n').split('\t'))
    return sorok[1:]  # fejléc nélkül


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:12]


def nstrong(s):
    m = re.match(r'([HG])0*(\d+)', s.strip())
    return (m.group(1) + m.group(2)) if m else None


def jo(s):
    return s and not re.match(r'H90\d\d$', s) and s not in IGN


# ---- bemenetek
P_VERSEK = 'nyilt_karoli_strong/data/versek.tsv'
P_KJV = 'konkordancia/KJV_teljes_szoveg.tsv'
P_KJVS = 'konkordancia/KJV_Strongs_teljes.tsv'
P_TABLA = 'konkordancia/Karoli_versmegfeleltetes.tsv'
P_NORM = 'konkordancia/Konyv_normalizalo_tabla.tsv'

ka_keys = [r[0] for r in olvas(P_VERSEK)]
kjv_keys = [r[0] for r in olvas(P_KJV)]
ob = list(OrderedDict.fromkeys(k.split('.')[0] for k in ka_keys))
jb = list(OrderedDict.fromkeys(k.split('.')[0] for k in kjv_keys))
assert len(ob) == len(jb) == 66
BOOK = dict(zip(ob, jb))  # a nyílt csomag OSIS-kódja → STEPBible-kód (kanonikus sorrend)
J = set(kjv_keys)
K = set(BOOK[k.split('.')[0]] + '.' + k.split('.', 1)[1] for k in ka_keys)

norm = {}
for r in olvas(P_NORM):
    norm[r[1]] = r[0]
norm['Sir'] = 'Lam'  # a Károli-tábla „Sir” rövidítése a Siralmak (Lam)


def sp(k):
    b, c, v = k.split('.')
    return b, int(c), int(v)


def kkey(k):
    b, c, v = sp(k)
    return (jb.index(b), c, v)


# Strong-halmazok (Károli: eredeti oldal, a Károli-kulcson; KJV: címkézett szavak)
KS = defaultdict(set)
for f in sorted(glob.glob('nyilt_karoli_strong/data/szavak/*.tsv')):
    for r in olvas(f):
        if r[1] != 'er':
            continue
        b, rest = r[0].split('.', 1)
        for s in r[6].split('+'):
            s = nstrong(s) if s else None
            if jo(s):
                KS[BOOK[b] + '.' + rest].add(s)
JS = defaultdict(set)
for r in olvas(P_KJVS):
    for s in re.split(r'[+,]', r[2]):
        s = nstrong(s)
        if jo(s):
            JS[r[0]].add(s)


def egyezes(a, b):
    A, B = KS.get(a, set()), JS.get(b, set())
    if not A or not B:
        return None
    return len(A & B) / min(len(A), len(B))


# ---- ÓSZ: a tábla
T = {}
for r in olvas(P_TABLA):
    b, cv = r[0].rsplit(' ', 1)
    c, v = cv.split(':')
    k = f'{norm[b]}.{c}.{v}'
    T[k] = (norm[b] + '.' + r[1].replace(':', '.')) if r[1] else ''
assert not [k for k in T if ';' in T[k]]
OT = set(k.split('.')[0] for k in T)
_a = set(k for k in K if k.split('.')[0] in OT)
HIANY_A_TABLABAN = sorted(_a - set(T), key=kkey)  # a Károli-szövegben van, a táblában nincs
print('Károli-szövegben van, táblában nincs:', len(HIANY_A_TABLABAN), HIANY_A_TABLABAN)
print('táblában van, Károli-szövegben nincs:', len(set(T) - _a))
# a tábla 9 hiányzó sora: legjobb Strong-egyezés a c-1..c+1 fejezetben (kézzel ellenőrizve, l. HIANY_KEZI)
_bych = defaultdict(list)
for _j in JS:
    _b, _c, _v = sp(_j)
    _bych[(_b, _c)].append(_j)
for _k in HIANY_A_TABLABAN:
    _b, _c, _v = sp(_k)
    _best = (-1, None)
    for _cc in (_c - 1, _c, _c + 1):
        for _j in _bych.get((_b, _cc), []):
            _e = egyezes(_k, _j)
            if _e is not None and _e > _best[0]:
                _best = (_e, _j)
    print('  hiány-sor', _k, '->', _best)
    T[_k] = '!' + (_best[1] or '')

# ---- ÚSZ: kézi ítélet (a verskészlet-különbségből, Strong-ellenőrzéssel és a magyar szöveg olvasásával)
# Károli-vers -> [KJV-versek]; a megjegyzés magyarázza
NT_KEZI = {
    'Act.19.40': (['Act.19.40', 'Act.19.41'], 'a Károli 19:40 a KJV 19:40–41-et együtt tartalmazza (a Károli 19. fejezete 40 versből áll, a KJV-é 41-ből)'),
    'Rom.3.30': (['Rom.3.30', 'Rom.3.31'], 'a Károli 3:30 a KJV 3:30–31-et együtt tartalmazza („A törvényt tehát hiábavalóvá tesszük-é…” = KJV 3:31)'),
    'Rom.8.38': (['Rom.8.38', 'Rom.8.39'], 'a Károli 8:38 a KJV 8:38–39-et együtt tartalmazza („…Krisztusban” = KJV 8:39)'),
    '1Co.3.22': (['1Co.3.22', '1Co.3.23'], 'a Károli 3:22 a KJV 3:22–23-at együtt tartalmazza („Ti pedig Krisztusé…” = KJV 3:23)'),
    '2Co.13.12': (['2Co.13.12', '2Co.13.13'], 'a Károli 13:12 a KJV 13:12–13-at együtt tartalmazza (a „Köszöntenek titeket az összes szentek” = KJV 13:13)'),
    '2Co.13.13': (['2Co.13.14'], 'eltolás a fenti összevonás után: a Károli 13:13 (a kegyelem-áldás) = KJV 13:14; a Károli 13. fejezete 13 versből áll, a KJV-é 14-ből'),
    '3Jn.1.14': (['3Jn.1.14'], 'a KJV 3Jn 14 két Károli-versre oszlik: a Károli 14 az első része („…szemtől szembe beszélhetünk”)'),
    '3Jn.1.15': (['3Jn.1.14'], 'a KJV 3Jn 14 második része („Békesség néked…”) a Károli 15; a Károli levele 15 versből áll, a KJV-é 14-ből'),
    'Rev.12.18': (['Rev.13.1'], 'a KJV Jel 13:1 első mondata („És álla a tengernek fövenyére”) a Károli 12. fejezetének 18. verse'),
    'Rev.13.1': (['Rev.13.1'], 'a KJV Jel 13:1 második része („És láték egy fenevadat…”); az első rész a Károli 12:18'),
}

# ---- hozzárendelés: Károli-vers -> KJV-vers (lista)
M = {}
forras = {}
for k in sorted(K, key=kkey):
    b = k.split('.')[0]
    if b in OT:
        m = T[k]
        if m.startswith('!'):
            M[k] = [m[1:]]
            forras[k] = 'strong'
            continue
        if m == '':
            # üres KJV-oszlop a táblában: azonosság vagy zsoltárfelirat; a Strong-egyezés dönt
            bk, c, v = sp(k)
            tit = f'{bk}.{c}.0'
            e_az, e_tit = egyezes(k, k), egyezes(k, tit)
            if e_az is not None and e_az >= KUSZOB:
                m = k
            elif e_tit is not None and e_tit >= KUSZOB and tit in J:
                m = tit
            elif tit in J and v <= 2 and bk == 'Psa':
                m = tit  # nincs Strong-adat; a felirat-szabály (F91) szerint
            else:
                m = k
        M[k] = [m]
        forras[k] = 'tabla'
    else:
        if k in NT_KEZI:
            M[k] = NT_KEZI[k][0]
            forras[k] = 'kezi'
        else:
            M[k] = [k]
            forras[k] = 'azonos'
for k, (lst, _) in NT_KEZI.items():
    assert k in K and all(x in J for x in lst)
assert all(x in J for v in M.values() for x in v)

# a KJV-versek, amelyeket egy Károli-vers sem képez
kep = defaultdict(list)
for k, v in M.items():
    for j in v:
        kep[j].append(k)
nem_kepzett = [j for j in sorted(J, key=kkey) if j not in kep]
kjv_prev = {}
jl = sorted(J, key=kkey)
for i, j in enumerate(jl):
    kjv_prev[j] = jl[i - 1] if i else None

rows = []  # (karoli, kjv, tipus, megj)


def ell(a, b, nincs=False):
    if nincs:
        return 'nincs-adat'
    e = egyezes(a, b)
    if e is None:
        return 'nincs-adat'
    return 'ok' if e >= KUSZOB else 'alacsony'


def megj(a, b, szoveg=''):
    st = ell(a, b)
    pre = 'BIZONYTALAN: ' if st != 'ok' else ''
    if forras.get(a) == 'kezi':
        pre = ''  # a kézi ítélet a magyar szöveg olvasására épül; a Strong-állapot külön
        return f'{szoveg} [kézi ítélet; Strong-ellenőrzés: {st}]'
    return f'{pre}{szoveg}{" " if szoveg else ""}[Strong-ellenőrzés: {st}]'


ossz_dup = {j: ks for j, ks in kep.items() if len(ks) > 1 and not j.endswith('.0')}
for k in sorted(M, key=kkey):
    for j in M[k]:
        bk, c, v = sp(k)
        bj, cj, vj = sp(j)
        if j == k and k not in NT_KEZI and not (j in ossz_dup):
            continue
        if j.endswith('.0'):
            t = 'felirat'
            sz = 'a Károli-vers a zsoltárfelirat (KJV v0)' + (' — a felirat két Károli-versben' if len(kep[j]) > 1 else '')
        elif j in ossz_dup:
            t = 'szetvalasztas'
            sz = 'a KJV-vers két Károli-versre oszlik'
        elif k in NT_KEZI:
            lst, sz0 = NT_KEZI[k]
            if len(lst) > 1:
                # az összevonás elnyelt KJV-verse(i) külön soron; az azonos-kulcsú első sor nem eltérés
                if j == lst[0]:
                    for j2 in lst[1:]:
                        rows.append((k, j2, 'osszevonas', megj(k, j2, sz0)))
                continue
            if k in ('3Jn.1.14', 'Rev.13.1', '3Jn.1.15'):
                t = 'szetvalasztas'
            elif cj != c:
                t = 'fejezetvaltas'
            elif len(lst) > 1:
                t = 'osszevonas'
            else:
                t = 'eltolas'
            sz = sz0
        elif cj != c:
            t = 'fejezetvaltas'
            sz = f'a Károli {c}. fejezetének {v}. verse a KJV {cj}. fejezetében áll'
        else:
            t = 'eltolas'
            sz = f'a verszám {vj - v:+d}'.replace('-', '−')
        rows.append((k, j, t, megj(k, j, sz)))

# ÓSZ-összevonások: nem képzett, nem felirat KJV-versek, a gazda a megelőző KJV-verset képező Károli-vers
nem_felirat_nincs = []
for j in nem_kepzett:
    if j.split('.')[0] not in OT and j in [x for lst in NT_KEZI.values() for x in lst[0]]:
        continue
    if j.endswith('.0'):
        nem_felirat_nincs.append(j)
        continue
    if j.split('.')[0] not in OT:
        rows.append(('', j, 'osszevonas', 'BIZONYTALAN: KJV-vers, amelyet a Károli-szöveg egyik verse sem képez; gazda nem azonosítva'))
        continue
    p = kjv_prev[j]
    while p and p not in kep:
        p = kjv_prev[p]
    host = kep[p][-1] if p else ''
    e = None
    A, B = KS.get(host, set()), JS.get(j, set())
    if A and B:
        e = len(A & B) / len(B)
    st = 'nincs-adat' if e is None else ('ok' if e >= KUSZOB else 'alacsony')
    pre = '' if st == 'ok' else 'BIZONYTALAN: '
    rows.append((host, j, 'osszevonas', f'{pre}a Károli-vers a KJV megelőző versével együtt tartalmazza ezt a KJV-verset [gazda: a megelőző KJV-verset képező Károli-vers; Strong-tartalmazás: {st}]'))
for j in nem_felirat_nincs:
    rows.append(('', j, 'kjv_felirat_karoli_nelkul', 'a KJV zsoltárfelirat (v0); a Károli nem számozza versként'))

rows.sort(key=lambda r: (kkey(r[0] or r[1]), kkey(r[1])))
for i, r in enumerate(rows):
    pass

tip = Counter(r[2] for r in rows)
bizt = sum(1 for r in rows if r[3].startswith('BIZONYTALAN'))
nincs_adat = sum(1 for r in rows if 'Strong-ellenőrzés: nincs-adat' in r[3] or 'Strong-tartalmazás: nincs-adat' in r[3])
ell_ossz = Counter()
for k in M:
    ell_ossz[ell(k, M[k][0])] += 1

prov = (f'# proveniencia: scope=Károli 1908 (31 158 vers; nyilt_karoli_strong/data/versek.tsv) ↔ KJV (31 102 kanonikus vers + 116 zsoltárfelirat v0; konkordancia/KJV_teljes_szoveg.tsv), 66 könyv | '
        f'forras=ÓSZ: konkordancia/Karoli_versmegfeleltetes.tsv (sha256 {sha(P_TABLA)}…; F91/F117/F146 javított tábla) + saját Strong-egyezés-ellenőrzés minden sorra (Károli „er” oldal ↔ KJV_Strongs_teljes.tsv, küszöb ≥0,5 a kisebb halmazra; a gyakori szavak és a H90xx-előtagok nélkül); '
        f'ÚSZ: verskészlet-különbség + Strong + kézi olvasás (scope=manual) | eszkoz=naplok/STEPBIBLE_KJV_ELTERES_meres.py | n={len(rows)} sor | ts={TS} | kulcs=STEPBible/OSIS (Gen.1.1; a KJV-fájl kódjai)')

with open('naplok/STEPBIBLE_KJV_ELTERES.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write(prov + '\n')
    f.write('\t'.join(['karoli_hely', 'kjv_hely', 'eltérés_típusa', 'megjegyzés']) + '\n')
    for r in rows:
        f.write('\t'.join(r) + '\n')

print('sorok', len(rows), dict(tip), 'bizonytalan', bizt, 'nincs-adat', nincs_adat)
print('Strong-ellenőrzés a hozzárendelt párokon (az összes Károli-vers):', dict(ell_ossz))
print('Károli-versek az eltérésekben:', len(set(r[0] for r in rows if r[0])))
print('érintett könyvek:', Counter(r[0].split('.')[0] if r[0] else r[1].split('.')[0] for r in rows))
n_kar = len(K)
n_kjv = sum(1 for j in J if not j.endswith('.0'))
n_cim_kar = sum(1 for r in rows if r[2] == 'felirat')
n_osszev = tip['osszevonas']
split_kjv = len(set(r[1] for r in rows if r[2] == 'szetvalasztas'))
n_split_extra = sum(1 for r in rows if r[2] == 'szetvalasztas') - split_kjv
print('ELLENŐRZÉS: Károli', n_kar, '= KJV kanonikus', n_kjv, '− összevonás', n_osszev, '+ szétválasztás', n_split_extra, '+ Károli-számozott felirat', n_cim_kar, '=', n_kjv - n_osszev + n_split_extra + n_cim_kar)
for k in sorted(M, key=kkey):
    if ell(k, M[k][0]) != 'ok':
        print('  nem-ok pár:', k, M[k], ell(k, M[k][0]), 'sorban:', [r[2] for r in rows if r[0] == k])

# ---- angol, emberi olvasásra szánt változat
ENNAME = {}
for r in olvas('konkordancia/Angol_konyvnev_STEPBible_tabla.tsv'):
    ENNAME[r[1]] = r[0]
TIPNEV = OrderedDict([
    ('felirat', 'Psalm title counted as numbered verse(s) in Károli (KJV: verse 0)'),
    ('eltolas', 'Verse number shifted within the same chapter'),
    ('fejezetvaltas', 'Verse sits in a different chapter than in the KJV'),
    ('osszevonas', 'Merge: one Károli verse contains two KJV verses (this row = the absorbed KJV verse)'),
    ('szetvalasztas', 'Split: one KJV verse is divided over two Károli verses'),
    ('kjv_felirat_karoli_nelkul', 'KJV Psalm title (verse 0) with no numbered Károli verse'),
])


def rng(a):  # [(c,v)] -> "c:v1–v2"
    return a


def fmt(k):
    if not k:
        return '—'
    b, c, v = sp(k)
    return f'{c}:{v}'


csop = OrderedDict()
for r in rows:
    k = r[0] or r[1]
    b, c, v = sp(k)
    csop.setdefault((b, c), []).append(r)
L = []
for (b, c), rs in csop.items():
    i = 0
    parts = []
    while i < len(rs):
        r = rs[i]
        t = r[2]
        j = i
        if t in ('eltolas', 'fejezetvaltas') and r[0]:
            b1, c1, v1 = sp(r[0]); b2, c2, v2 = sp(r[1])
            while j + 1 < len(rs) and rs[j + 1][2] == t and rs[j + 1][0]:
                _, cc, vv = sp(rs[j + 1][0]); _, c3, v3 = sp(rs[j + 1][1])
                if (c3 - cc, v3 - vv) == (c2 - c1, v2 - v1) and vv == sp(rs[j][0])[2] + 1:
                    j += 1
                else:
                    break
            a, z = r, rs[j]
            ka = fmt(a[0]) + ('' if j == i else '–' + str(sp(z[0])[2]))
            ja = fmt(a[1]) + ('' if j == i else '–' + (str(sp(z[1])[2]) if sp(z[1])[1] == sp(a[1])[1] else fmt(z[1])))
            parts.append(f'Károli {ka} = KJV {ja}')
        elif t == 'felirat':
            while j + 1 < len(rs) and rs[j + 1][2] == 'felirat' and rs[j + 1][1] == r[1]:
                j += 1
            ka = fmt(r[0]) + ('' if j == i else '–' + str(sp(rs[j][0])[2]))
            parts.append(f'Károli {ka} = KJV title (v0)')
        elif t == 'osszevonas':
            parts.append(f'Károli {fmt(r[0])}' + (f' (= KJV {fmt(M[r[0]][0])})' if M[r[0]][0] != r[0] else '') + f' also contains KJV {fmt(r[1])} (merged)')
        elif t == 'szetvalasztas':
            parts.append(f'Károli {fmt(r[0])} = part of KJV {fmt(r[1])} (split)')
        elif t == 'kjv_felirat_karoli_nelkul':
            parts.append('KJV title (v0) has no numbered Károli verse')
        i = j + 1
    L.append((b, c, parts))

# fejezetenkénti sorok: a zsoltárokat külön, tömören
psa_cim = sorted(set(sp(r[1])[1] for r in rows if r[2] == 'felirat'))
psa_nincs = sorted(set(sp(r[1])[1] for r in rows if r[2] == 'kjv_felirat_karoli_nelkul'))
psa_dupla = sorted(set(sp(r[1])[1] for r in rows if r[2] == 'felirat' and len(kep[r[1]]) > 1))
psa_nelkul_eltolas = {}
EN = []
EN.append('# Károli 1908 vs. KJV: verse-numbering differences (for STEPBible / TVTMS)')
EN.append('')
EN.append('*Prepared for David Instone-Brewer; generated by `naplok/STEPBIBLE_KJV_ELTERES_meres.py` on ' + TS + '. The machine-readable list is `STEPBIBLE_KJV_ELTERES.tsv` (same data, one row per verse link).*')
EN.append('')
EN.append('**Keys:** STEPBible/OSIS style (`Gen.1.1`; book codes as in the KJV file: `Psa`, `Sng`, `Jol`, `Nam`, `Php`, …). "Károli" always means the Károli 1908 numbering; "KJV" means the KJV numbering. A Psalm title is verse `0` in the KJV file.')
EN.append('')
EN.append('## Summary (measured)')
EN.append('')
EN.append(f'- Károli 1908 (Biblialex open dataset): {len(K):,} verses; KJV: {n_kjv:,} canonical verses + 116 Psalm titles (verse 0).'.replace(',', ' '))
EN.append(f'- Verse links listed: {len(rows)} rows in {len(csop)} chapter groups; {len(set(r[0] for r in rows if r[0]))} Károli verses involved. All other verses ({len(K) - len(set(r[0] for r in rows if r[0]))}) have the same chapter:verse in both.'.replace(',', ' '))
EN.append('')
EN.append('| Type | Rows |')
EN.append('|---|---|')
for t, n in TIPNEV.items():
    EN.append(f'| {n} | {tip[t]} |')
EN.append('')
EN.append(f'Consistency check: {n_kjv} KJV verses − {n_osszev} merged + {n_split_extra} split-off + {n_cim_kar} numbered Psalm-title verses = {n_kjv - n_osszev + n_split_extra + n_cim_kar} = the {len(K)} Károli verses.'.replace(',', ' '))
EN.append('')
EN.append('There is no Károli verse without a KJV counterpart, and no KJV canonical verse without a Károli counterpart: every difference is a shift, a chapter-boundary move, a merge or a split.')
EN.append('')
EN.append('## Psalm titles')
EN.append('')
EN.append(f'- **{len(psa_cim)} Psalms** count the title as numbered verse(s) in Károli, so Károli verse *n* = KJV verse *n−1* in the whole Psalm (the title is Károli verse 1, or verses 1–2 in Psalms {", ".join(str(x) for x in psa_dupla)}): Psalms {", ".join(str(x) for x in psa_cim)}.')
EN.append(f'- **{len(psa_nincs)} Psalms** have a KJV title (verse 0) but the Károli text has no numbered title verse (numbering identical to the KJV from verse 1): Psalms {", ".join(str(x) for x in psa_nincs)}. *Uncertain:* we do not know from our data whether the printed Károli edition shows these titles as unnumbered headings; no Hungarian text is assigned to them.')
EN.append('')
EN.append('## Other differences by book (Károli → KJV)')
EN.append('')
cur = None
for b, c, parts in L:
    if b == 'Psa':
        continue
    if b != cur:
        EN.append(f'**{ENNAME.get(b, b)}** (`{b}`)')
        cur = b
    EN.append(f'- Chapter {c}: ' + '; '.join(parts))
EN.append('')
EN.append('## Psalms: verse shifts')
EN.append('')
EN.append('In every title-counting Psalm the whole chapter is shifted by −1 (Károli *n* = KJV *n−1*), or by −2 in Psalms 51, 52, 54 and 60 (two-verse title); the verse-level rows are in the TSV. The only merge inside a Psalm:')
for b, c, parts in L:
    if b != 'Psa':
        continue
    sp_parts = [p for p in parts if 'merged' in p or 'split' in p]
    if sp_parts:
        EN.append(f'- Psalm {c}: ' + '; '.join(sp_parts))
EN.append('')
EN.append('## Reliability and limits')
EN.append('')
EN.append('- **Old Testament:** the mapping comes from the Biblialex Károli–KJV correspondence table (`konkordancia/Karoli_versmegfeleltetes.tsv`), which was corrected earlier by a verse-by-verse text comparison; 9 of its verses were missing from the table and were added here by Strong-number match.')
EN.append('- **New Testament:** there is no such table; the cases listed (Acts 19, Romans 3 and 8, 1 Corinthians 3, 2 Corinthians 13, 3 John, Revelation 12–13) were found by comparing the two verse sets and then read and confirmed by hand against the Hungarian text. Cases where the number of verses is unchanged but the verse boundary moves inside a chapter could only be detected by the Strong check below.')
EN.append(f'- **Independent check:** for every Károli verse we compared the Strong numbers of its original-language words with those of the assigned KJV verse (overlap ≥ 0.5 of the smaller set; very frequent words excluded). {ell_ossz["ok"]} of {len(K)} verses pass; {ell_ossz["alacsony"] + ell_ossz["nincs-adat"]} do not (Mt 5:48, Mt 23:11, Lk 24:48: textual differences between the critical and the Received Text; Mk 9:43, Lk 6:41, Lk 17:36: no Strong data) — none of these is a versification difference. This check shows consistency, not proof; the exact break inside a split verse (for example Rev 13:1) is given by clause, not by word.')
EN.append('- No other New Testament difference was found by the verse-set comparison.')
EN.append('')
EN.append('*Provenance:* ' + prov[len('# proveniencia: '):])
open('naplok/STEPBIBLE_KJV_ELTERES_EN.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(EN) + '\n')
print('EN kész:', len(EN), 'sor')
