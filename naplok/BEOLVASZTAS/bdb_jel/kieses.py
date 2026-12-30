"""kieses.py — 8. döntés: az X3, X6–X10 írásjelhelyek közül azok, ahol a kiesés soronként igazolt: a Sefaria-BDB ugyanott
(a két-két szomszédos szóval azonosítva) olyan nem latin betűs szót mutat, amely a cellából hiányzik.

  python kieses.py --gyoker <próbamásolat>    # kieses_igazolt.tsv
Az angol hely a tanúval igazolódik; a magyar hely az angol párjából (ugyanaz a szakasz, jel és héber/szám szomszéd)."""
import argparse
import collections
import functools
import glob
import json
import os
import re
import sys
import unicodedata

from kozos import ITT, ir, fajl_hash, szotarak

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--gyoker', required=True)
a = p.parse_args()
SEF = os.environ['PARDES_TANU_BDB']
EN, FO = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
IRAS = [('heber', '\u0590-\u05ff\ufb1d-\ufb4f'), ('arab', '\u0600-\u06ff\u0750-\u077f'), ('szir', '\u0700-\u074f'),
        ('gorog', '\u0370-\u03ff\u1f00-\u1fff'), ('etiop', '\u1200-\u137f'), ('szamaritan', '\u0800-\u083f')]
TOKEN = re.compile(r'(?:[^\W_]|[\u0591-\u05c7\u064b-\u065f\u0670\u0711\u0730-\u074a\u0300-\u036f])+')


@functools.lru_cache(None)
def iras(t):
    return next((n for n, r in IRAS if re.search('[%s]' % r, t)), None)


@functools.lru_cache(None)
def alak(t):
    d = unicodedata.normalize('NFKD', t)
    return ''.join(c for c in d if not unicodedata.combining(c)).lower().replace('ך', 'כ').replace('ם', 'מ').replace(
        'ן', 'נ').replace('ף', 'פ').replace('ץ', 'צ')


@functools.lru_cache(None)
def szavak(s):
    return [(alak(m.group(0)), m.start(), m.end()) for m in TOKEN.finditer(s) if alak(m.group(0))]


@functools.lru_cache(None)
def egyezik(x, y):
    """Latin szónál a rövidítés eltérése belefér (Exod / Ex, Gen / Gn): azonos kezdőbetű és részsorozat."""
    if x == y:
        return True
    if iras(x) or iras(y) or x.isdigit() or y.isdigit() or x[0] != y[0]:
        return False
    r, h = sorted((x, y), key=len)
    it = iter(h)
    return len(r) > 1 and all(c in it for c in r)


FAJL = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(SEF, '*.json'))):
    with open(f, encoding='utf-8') as fh:
        j = json.load(fh)
    for x in j:
        if x.get('parent_lexicon') == 'BDB Augmented Strong':
            n = re.match(r'\d+', str(x.get('strong_number', '')))
            if n:
                FAJL[int(n.group(0))].append(f)
CACHE = {}


def ertekek(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str):
                if k in ('definition', 'headword'):
                    yield v
            else:
                yield from ertekek(v)
    elif isinstance(o, list):
        for v in o:
            yield from ertekek(v)


def sefaria(strong):
    """[(fájl, címke nélküli szöveg, szavak)] a szócikk BDB-bejegyzéseiből (a definíciók a dokumentum sorrendjében)."""
    n = int(re.match(r'H0*(\d+)', strong).group(1))
    if n not in CACHE:
        ki = []
        for f in dict.fromkeys(FAJL.get(n, [])):
            with open(f, encoding='utf-8') as fh:
                j = json.load(fh)
            t = ' '.join(ertekek([x for x in j if x.get('parent_lexicon') in ('BDB Dictionary', 'BDB Aramaic Dictionary')]))
            t = re.sub(r'<[^>]*>', '', t)
            ki.append((os.path.basename(f), t, szavak(t)))
        CACHE[n] = ki
    return CACHE[n]


@functools.lru_cache(None)
def szokincs(fajl, t):
    return frozenset(x[0] for x in szavak(t))


def keres(strong, s, k, v):
    """(írás, hiányzó szavak, idézet, fájl) vagy (None, ok)."""
    w = szavak(s)
    bal = [x for x in w if x[2] <= k][-2:]
    jobb = [x for x in w if x[1] >= v][:2]
    if len(bal) < 2 or not jobb:
        return None, 'kevés szomszéd szó'
    van = {x[0] for x in szavak(s[max(0, k - 80):v + 80])}
    talalat = []
    for fajl, t, sw in sefaria(strong):
        jeloltek = {y for y in szokincs(fajl, t) if egyezik(y, bal[1][0])}
        for i in range(1, len(sw)):
            if sw[i][0] not in jeloltek or not egyezik(sw[i - 1][0], bal[0][0]):
                continue
            for g in range(0, 5):
                r = sw[i + 1 + g:i + 1 + g + len(jobb)]
                if len(r) == len(jobb) and all(egyezik(x[0], y[0]) for x, y in zip(r, jobb)):
                    talalat.append((g, fajl, t, sw, i))
                    break
    if not talalat:
        return None, 'a hely nem azonosítható a Sefariában'
    if any(x[0] == 0 for x in talalat):
        return None, 'a Sefaria ugyanott nem mutat többletszót'
    g, fajl, t, sw, i = min(talalat, key=lambda x: x[0])
    hiany = [x for x in sw[i + 1:i + 1 + g] if iras(x[0]) and x[0] not in van]
    if not hiany:
        return None, 'a többlet latin betűs, vagy a cellában a közelben megvan'
    idezet = t[sw[i][1]:sw[i + g + len(jobb)][2]] if i + g + len(jobb) < len(sw) else t[sw[i][1]:sw[i][1] + 60]
    if len(idezet) > 60:
        idezet = t[hiany[0][1]:hiany[-1][2]][:60]
    return (iras(hiany[0][0]), ' '.join(t[x[1]:x[2]] for x in hiany), ' '.join(idezet.split()), fajl), ''


def cellak():
    en = {'strong=%s|sorszam=%s' % (r['strong'], r['sorszam']): r['szoveg'] for r in szotarak(a.gyoker, EN)}
    hu = {'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu' % (r['strong'], r['entry_id'], r['jelentes_szam']):
          r['forditas_hu'] for r in szotarak(a.gyoker, FO) if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu'}
    return {EN: en, FO: hu}


def kulcsjegy(s, k, v):
    """A hely nyelvfüggetlen jegye: a két-két szomszédos héber szó vagy szám."""
    w = [x for x in szavak(s) if iras(x[0]) or x[0].isdigit()]
    return tuple(x[0] for x in [y for y in w if y[2] <= k][-2:]), tuple(x[0] for x in [y for y in w if y[1] >= v][:2])


def fo():
    C = cellak()
    helyek = [r for r in szotarak(ITT, 'jel_nyitott.tsv') if r['csoport'].split(':')[0] in ('X3', 'X6', 'X7', 'X8', 'X9', 'X10')]
    ki, ok_db, igazolt, db = [], collections.Counter(), {}, collections.Counter()
    for r in sorted(helyek, key=lambda r: r['tabla'] != EN):
        s = C[r['tabla']][r['kulcs']]
        k = [m.start() for m in re.finditer(re.escape(r['regi']), s)][int(r['elofordulas']) - 1]
        v = k + len(r['regi'])
        st = re.search(r'strong=(H[^|]*)', r['kulcs']).group(1)
        cs = r['csoport'].split(':')[0]
        if r['tabla'] == EN:
            sz = 'sz' + r['kulcs'].split('sorszam=')[1]
            x, ok = keres(st, s, k, v)
            if x:
                igazolt.setdefault((st, sz, r['regi'], kulcsjegy(s, k, v)), x)
        else:
            sz = r['kulcs'].split('jelentes_szam=')[1].split('|')[0]
            x = igazolt.get((st, sz, r['regi'], kulcsjegy(s, k, v)))
            if not x and sz == 'teljes':
                x = next((y for key, y in igazolt.items() if key[0] == st and key[2] == r['regi'] and key[3] == kulcsjegy(s, k, v)), None)
            ok = 'nincs igazolt angol párja'
        if not x:
            ok_db[(r['tabla'], ok)] += 1
            continue
        db[(r['tabla'], cs, x[0])] += 1
        ki.append([cs, r['tabla'], r['kulcs'], r['elofordulas'], r['regi'], x[0], x[1], x[2], x[3], s[max(0, k - 50):v + 30],
                   r['cella_hash']])
    ir('kieses_igazolt.tsv', 'X3, X6–X10 írásjelhelyek; a Sefaria-BDB-vel igazolt kiesések',
       ['csoport', 'tabla', 'kulcs', 'elofordulas', 'regi', 'iras', 'hianyzo_szo', 'idezet', 'sefaria_fajl', 'kornyezet',
        'cella_hash'], ki, 'kieses.py + jel_nyitott.tsv + Sefaria-BDB archívum + %s@%s' % (EN, fajl_hash(a.gyoker, EN)[:12]))
    print('vizsgált: %d, igazolt: %d' % (len(helyek), len(ki)))
    print(sorted(db.items()))
    print(ok_db.most_common())


if __name__ == '__main__':
    fo()
