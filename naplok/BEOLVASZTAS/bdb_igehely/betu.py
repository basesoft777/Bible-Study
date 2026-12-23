"""betu.py — a BDB eldöntetlen פ/מ és ר/ד betűcseréi közvetett tanúval, a javasolt alakkal együtt (F241 KI23.5, D62).

Bemenet: `adat/bdb_forras_jelolt.tsv` pe_mem és res_dalet nyitott sorai. Tanú: a hivatkozott vers (V) és a Sefaria szócikke (S).
Írható: V vagy S csak a másik betűs alakot mutatja, a másik tanú nem a mait; a vers csak legalább három betűs, nem rövidített
alaknál számít. Az új alak a mai pontozott szóból készül, csak a cserélt betűk változnak; ha a tanúban ugyanaz a szó más
mássalhangzóval áll, a sor nyitva marad.
Kimenet: betu_osszes.tsv, betu_meres.tsv."""
import collections
import re
import unicodedata

from kozos import G, betu, helyek, ir, itt, sefaria, sima, snum, st, szakaszok, tsv, versszavak
from szorend import lap, mai_alak

C = collections.Counter
VB = versszavak()
PAR = {'פ': 'מ', 'ף': 'ם', 'מ': 'פ', 'ם': 'ף', 'ר': 'ד', 'ד': 'ר'}
_W = {}


def sef_szavak(strong):
    n = snum(strong)
    if n not in _W:
        ki = collections.defaultdict(set)
        for rid, hw, t, fajl in sefaria().get(n, []):
            for w in re.findall('[\u0591-\u05f4]+', unicodedata.normalize('NFD', sima(t))):
                if betu(w):
                    ki[betu(w)].add(fajl)
        _W[n] = ki
    return _W[n]


def valtozatok(alak, hiba):
    """[(új alak)]: az alak minden, a hiba betűpárján belüli cseréje; a szóvégi betű a helyének megfelelő alakban."""
    kor = 'פףמם' if hiba.startswith('pe') or 'pe_mem' in hiba else 'רד'
    nfd = unicodedata.normalize('NFD', alak)
    ix = [i for i, c in enumerate(nfd) if c in kor][:4]
    ki = []
    for m in range(1, 2 ** len(ix)):
        b = list(nfd)
        for n, i in enumerate(ix):
            if m >> n & 1:
                b[i] = PAR[b[i]]
        ki.append(''.join(b))
    return ki


def vizsgal(strong, sorszam, alak, k, hiba):
    s, ofs, refs = lap(strong)
    a, b = ofs[sorszam]
    p = a - 1
    for _ in range(k):
        p = s.find(alak, p + 1)
    r = dict(V='nincs vers', S='nincs szócikk', uj='', hely='', fajl='', kornyezet=s[max(a, p - 90):p + len(alak) + 90])
    if p < 0 or p >= b:
        return dict(r, d='hely_nincs')
    e = p + len(alak)
    x, rov = betu(alak), G in alak
    val = {}
    for u in valtozatok(alak, hiba):
        val.setdefault(betu(u), u)
    kov = [q for q in refs if e <= q['poz'] <= e + 90 and ';' not in s[e:q['poz']]][:1]
    if kov:
        v = (kov[0]['konyv'], kov[0]['c'], kov[0]['v'])
        r['hely'] = st(v)
        f = VB.get(v, ())
        if f and len(x) >= 2:
            m = any(y.startswith(x) and len(y) > len(x) for y in f) if rov else x in f
            j = {z for z in val if (any(y.startswith(z) and len(y) > len(z) for y in f) if rov else z in f)}
            r['V'] = 'mindkettő' if m and j else 'mai' if m else 'másik' if len(j) == 1 else 'több' if j else 'egyik sem'
            r['Vu'] = j
    w = sef_szavak(strong)
    if w:
        m, j = x in w, {z for z in val if z in w}
        r['S'] = 'mindkettő' if m and j else 'mai' if m else 'másik' if len(j) == 1 else 'több' if j else 'egyik sem'
        r['Su'] = j
        r['fajl'] = sorted(w[next(iter(j))])[0] if len(j) == 1 else ''
    V = r['V'] if len(x) >= 3 and not rov else 'gyenge (%s)' % r['V'] if r['V'] in ('mai', 'másik') else r['V']
    r['V'] = V
    if V == 'másik' and r['S'] == 'másik':
        d = 'két tanú' if r['Vu'] == r['Su'] else 'ellentmondó'
        z = next(iter(r['Vu']))
    elif V == 'másik' and r['S'] in ('mai', 'mindkettő') or r['S'] == 'másik' and V in ('mai', 'mindkettő'):
        d, z = 'ellentmondó', ''
    elif r['S'] == 'másik':
        d, z = ('csak Sefaria' if 'mai' not in V else 'ellentmondó'), next(iter(r['Su']))
    elif V == 'másik':
        d, z = 'csak vers', next(iter(r['Vu']))
    elif 'mai' in (V, r['S']):
        d, z = 'a mai jó', ''
    else:
        d, z = 'eldöntetlen', ''
    r['uj'] = unicodedata.normalize('NFC', val[z]) if d in ('két tanú', 'csak Sefaria', 'csak vers') else ''
    return dict(r, d=d)


BEM = ['adat/bdb_szakaszok.tsv', 'adat/bdb_forras_jelolt.tsv', 'adat/forditasok.tsv']


def futtat():
    ki, c = [], C()
    for h in tsv('adat/bdb_forras_jelolt.tsv'):
        if h['hiba'] not in ('pe_mem', 'res_dalet') or h['allapot'] != 'jelolt_marad':
            continue
        F = h['forras_alak']
        if h['strong'] not in szakaszok() or h['sorszam'] not in szakaszok()[h['strong']]:
            c['nincs szakasz'] += 1
            continue
        szoveg = szakaszok()[h['strong']][h['sorszam']]['szoveg']
        # a jelölt szó sorszáma a javítás előtti szövegre szól: az előfordulás csak akkor biztos, ha a szó egyszer áll
        F2, k, mod = mai_alak(szoveg, F, int(h['elofordulas'] or 1))
        if not F2:
            ki.append([h['strong'], h['sorszam'], 0, 0, h['hiba'], F, '', 'a mai szövegben nem áll: ' + mod, 'nyitott', '', '', '', '', ''])
            c['nem áll', h['hiba']] += 1
            continue
        db = len(helyek(szoveg, F2))
        r = vizsgal(h['strong'], h['sorszam'], F2, k, h['hiba'])
        cs = {'két tanú': 'BT2', 'csak Sefaria': 'BTS', 'csak vers': 'BTV'}.get(r['d'], 'nyitott')
        ak = ''
        if cs != 'nyitott' and h['indok'].startswith('nyersen áll'):
            cs, ak = 'nyitott', 'a KI23.9 átolvasása nyitva hagyta'
        elif cs != 'nyitott' and db > 1 and not h['elofordulas']:
            cs, ak = 'nyitott', 'több azonos alak a szakaszban'
        ki.append([h['strong'], h['sorszam'], k, db, h['hiba'], F2, r['uj'], r['d'], cs, ak, r['V'], r['hely'], r['S'], r['fajl']])
        ki[-1].append(r['kornyezet'])
        c[h['hiba'], r['d'], cs, ak] += 1
    ki = [x + [''] * (15 - len(x)) for x in ki]
    egy, lat = [], set()
    for x in ki:
        kk = tuple(x[:7])
        if kk not in lat:
            egy.append(x)
        lat.add(kk)
    ir('betu_osszes.tsv', 'a BDB nyitott פ/מ és ר/ד jelöltjei', BEM, ['strong', 'sorszam', 'hanyadik', 'darab', 'hiba', 'mai', 'uj', 'dontes',
       'csoport', 'akadaly', 'vers', 'vers_hely', 'sefaria', 'sefaria_fajl', 'kornyezet'], egy)
    for k, n in c.most_common():
        print('   ', n, k)


def meres():
    c = C()
    for h in tsv('archivum/bdb_egyreteg/bdb_forras_javitas.tsv'):
        if h['hiba'] not in ('pe_mem', 'res_dalet') or h['allapot'] != 'javitva' or h['sorszam'] not in szakaszok().get(h['strong'], {}):
            continue
        szoveg = szakaszok()[h['strong']][h['sorszam']]['szoveg']
        if not helyek(szoveg, h['javitott_alak']):
            c[h['hiba'], 'nem azonosítható'] += 1
            continue
        r = vizsgal(h['strong'], h['sorszam'], h['javitott_alak'], 1, h['hiba'])
        for t in 'VS':
            if r[t] in ('mai', 'másik'):
                c['%s, %s' % (h['hiba'], {'V': 'idézett vers', 'S': 'Sefaria'}[t]), 'jó' if r[t] == 'mai' else 'eltér'] += 1
    sorok = []
    for n in sorted({k[0] for k in c if k[1] in ('jó', 'eltér')}):
        j, e = c[n, 'jó'], c[n, 'eltér']
        sorok.append([n, j, j + e, '%d/%d' % (j, j + e), '%.2f' % (100 * j / (j + e))])
        print('   ', *sorok[-1])
    ir('betu_meres.tsv', 'ismert jó (javitva) betűcserék a mai szövegben', ['adat/bdb_szakaszok.tsv',
       'archivum/bdb_egyreteg/bdb_forras_javitas.tsv'], ['meres', 'helyes', 'osszes', 'szampar', 'szazalek'], sorok)


if __name__ == '__main__':
    print('betűcsere')
    futtat()
    meres()
