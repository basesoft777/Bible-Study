"""szorend.py — a BDB eldöntetlen szórend-jelöltjeinek ítélete közvetett tanúval (F241 KI23.5, D62; írás nélkül).

Bemenet: `adat/bdb_forras_jelolt.tsv` `heber_sorrend` sorai (jelolt_marad, valodi_sorrend). A szabály a
`naplok/KOZVETETT_TANU_meres/JELENTES.md` 7. pontja, a mai szövegen újraszámolva:
  S = a Sefaria-BDB azonos szókészletű ablakainak rendje; V = az idézett versek rendje (a futam utáni első hivatkozás, a lánc,
  a közvetlenül előtte álló vers); „a mai jó” ítéletet V egyedül nem ad; ha csak V szól, csak a javasolt rend fogadható el.
Fölötte két új zár: (1) ha a mai rend a héber Bibliában szomszédos szavakként áll, az új pedig nem, a sor ellentmondó;
(2) a terv 160 kiesett sora és a KI22.9 ellentmondó sorai név szerint nyitva maradnak.
Kimenet: szorend_osszes.tsv (minden jelölt), szorend_meres.tsv (ismert jó sorokon mért arány). A szkript nem ítél: a vak minta
eredményét a valtozas.py olvassa be."""
import collections
import itertools
import re
import unicodedata

from kozos import (G, HB, ITT, MAKKEF, PRE, alias, helyek, ir, macula, mater, pv, sefaria, sima, snum, strongok, szakaszok,
                   tsv, vaz)
import kozos
import bdb_sefaria_tanu as ST  # noqa: E402
import bdb_szelet as B  # noqa: E402
from heber_sorrend import rafe_bont  # noqa: E402

C = collections.Counter
IRAS = re.compile(r'[,;:.()\[\]׃?!=+|/]|[0-9A-Za-zᵃ-ᵿ]+|\u05c0')
ZAROJEL = re.compile('[()\\[\\]\u05c5]')
LATIN = re.compile('[0-9A-Za-zᵃ-ᵿ]')
IRASJEL = re.compile(r'[,;.:0-9A-Za-z\u05c3\u05c0]')
YHWH = {3068, 3069, 136}
D = ('mai', 'javasolt', 'mas_rend')


def elemek(alak):
    """[(szegmens, váz, rövidítés?, kihagyás előtte?)]; a szegmens írásjelnél lép."""
    ki, seg, kih = [], 0, False
    alak = unicodedata.normalize('NFD', alak).replace(MAKKEF, ' ')
    for t in alak.split():
        if '\u0597' in t and not HB.search(t):
            kih = True
            continue
        for d in rafe_bont(t):
            v = vaz(d)
            m = IRAS.search(d)
            elso = min((d.find(c) for c in d if HB.match(c)), default=-1)
            if m and (elso < 0 or m.start() < elso):
                seg += 1
                m = IRAS.search(d, elso) if elso >= 0 else None
            if v:
                ki.append((seg, v, G in d, kih))
                kih = False
            if m:
                seg += 1
    return ki


def formak(w):
    ki = set()
    for i in range(len(w)):
        if any(x not in PRE for x in w[:i]):
            break
        for j in range(i + 1, len(w) + 1):
            f = ''.join(w[i:j])
            if f:
                ki.add(f)
                ki.add(mater(f))
    return frozenset(x for x in ki if len(x) > 1 or x == ''.join(w))


MK = macula()
VF = {k: [(formak(tuple(m[0] for m in w)), ''.join(m[0] for m in w), {m[1] for m in w}, w) for w in ws] for k, ws in MK.items()}
FORMA_VERS = collections.defaultdict(set)
for _k, _ws in VF.items():
    for _w in _ws:
        for _f in _w[0]:
            FORMA_VERS[_f].add(_k)


def illik(el, w, S):
    seg, v, rov, kih = el
    form, telj, sts, morf = w
    if not rov:
        return v in form or (len(v) > 2 and mater(v) in form)
    if v in ('י', 'יי'):
        return bool(sts & {3068, 3069})
    if v[:-1] in ('ל', 'ב', 'ו', 'ה', 'כ', 'מ', 'ומ', 'וה', 'ול', 'וב') and v[-1] == 'י' and sts & {3068, 3069} \
            and telj.startswith(v[:-1]):
        return True
    if len(v) <= 2:
        for i, m in enumerate(morf):
            if m[1] in S and m[0][:1] == v[-1] and (len(v) == 1 or ''.join(x[0] for x in morf[:i]).endswith(v[:-1])):
                return True
            if m[1] in S and m[0].startswith(v):
                return True
        return False
    return any(f.startswith(v) for f in form)


def van(els, vers, S, gap=2):
    """Az elemek ebben a sorrendben, szegmensenként (legfeljebb `gap` köztes szóval) a versben állnak-e."""
    ws = VF.get(vers)
    if not ws:
        return None
    segs = [list(g) for _, g in itertools.groupby(els, key=lambda e: e[0])]
    if not segs or max(map(len, segs)) < 2:
        return None
    for s in segs:
        ok = False
        for kezd in range(len(ws)):
            if not illik(s[0], ws[kezd], S):
                continue
            p = [kezd]
            for e in s[1:]:
                hat = 15 if e[3] else gap + 1
                p = [q for q in sorted({q for a in p for q in range(a + 1, min(len(ws), a + 1 + hat))}) if illik(e, ws[q], S)]
                if not p:
                    break
            if p:
                ok = True
                break
        if not ok:
            return False
    return True


def itel(fe, je, versek, S):
    a = b = volt = False
    hol = ''
    for v in versek:
        x, y = van(fe, v, S), van(je, v, S)
        if x is None and y is None:
            continue
        volt = True
        a |= bool(x)
        b |= bool(y)
        if (x or y) and not hol:
            hol = kozos.st(v)
    if a and b:
        return 'mindketto', hol, None
    if b:
        # az 1. vak kör lelete (H4691, Sof 1:15): ha a vers más sorrendet is igazol, nem dönt
        if 3 <= len(je) <= 5 and len({e[0] for e in je}) == 1 and not any(e[3] for e in je):
            jv = [x[1] for x in je]
            if any([x[1] for x in p] != jv and van(list(p), v, S) for p in itertools.permutations(je) for v in versek):
                return 'tobb_rend', hol, None
        return 'javasolt', hol, tuple(x[1] for x in je)
    if a:
        return 'mai', hol, tuple(x[1] for x in fe)
    if volt and len({e[0] for e in je}) == 1 and 3 <= len(je) <= 5 and not any(e[3] for e in je):
        jo = {}
        for p in itertools.permutations(je):
            hv = next((v for v in versek if van(list(p), v, S, 0)), None)
            if hv:
                jo[tuple(x[1] for x in p)] = kozos.st(hv)
        if len(jo) == 1:
            r, h = next(iter(jo.items()))
            return 'mas_rend', h, r
    return ('nem_dont' if volt else 'nincs_vers'), hol, None


def biblia(els, S):
    """Szomszédos szavakként áll-e a rend a héber Biblia bármely versében (legalább két teljes szó kell)."""
    if len({e[0] for e in els}) != 1 or any(e[3] for e in els):
        return None
    telj = [e for e in els if not e[2]]
    if len(telj) < 2:
        return None
    hal = None
    for e in telj:
        h = FORMA_VERS.get(e[1], set()) | (FORMA_VERS.get(mater(e[1]), set()) if len(e[1]) > 2 else set())
        hal = h if hal is None else hal & h
    return next((kozos.st(v) for v in sorted(hal) if van(els, v, S, 0)), '')


# ---------------------------------------------------------------- Sefaria
LINK = re.compile(r'<a\b[^>]*?data-ref="([^"]+)"[^>]*>.*?</a>', re.S)
_TOK = {}


def folyam(sn):
    if sn not in _TOK:
        ki = []
        for rid, hw, t, fajl in sefaria().get(sn, []):
            refs = []

            def r(m):
                refs.append(m.group(1))
                return ' \x01%d\x01 ' % (len(refs) - 1)
            t = unicodedata.normalize('NFD', sima(LINK.sub(r, t)).replace(MAKKEF, ' '))
            sor = []
            for m in re.finditer('\x01(\\d+)\x01|[\u0591-\u05f4]+|[^\\s\u0591-\u05f4\x01]+', t):
                if m.group(1):
                    sor.append(('R', ST.ref_versek(refs[int(m.group(1))])))
                elif HB.search(m.group(0)):
                    sor.append(('H', vaz(m.group(0)), G in m.group(0) or '\u05f4' in m.group(0)))
                else:
                    sor.append(('X', m.group(0)))
            ki.append((fajl, sor))
        _TOK[sn] = ki
    return _TOK[sn]


def sef(sn, cel_vazak, ref):
    """→ (szint, {(rend, jelek)}, fájl): az azonos szókészletű ablakok; a hivatkozásban egyezők elsőbbséggel."""
    cel, n, talal = sorted(cel_vazak), len(cel_vazak), []
    for fajl, sor in folyam(sn):
        hs = [i for i, x in enumerate(sor) if x[0] == 'H']
        for a in range(len(hs) - n + 1):
            abl = hs[a:a + n]
            if sorted(sor[i][1] for i in abl) != cel:
                continue
            if any(sor[i][0] == 'R' or (sor[i][0] == 'X' and re.search('[A-Za-z]', sor[i][1])) for i in range(abl[0], abl[-1])):
                continue
            kov = next((sor[i][1] for i in range(abl[-1] + 1, min(len(sor), abl[-1] + 25)) if sor[i][0] == 'R'), None)
            talal.append((bool(kov and ref and ref in kov), tuple(sor[i][1] for i in abl), tuple(sor[i][2] for i in abl), fajl))
    if not talal:
        return ('nincs_szocikk' if not folyam(sn) else 'nincs_benne'), set(), ''
    p = [x for x in talal if x[0]]
    return ('pont' if p else 'szocikk'), {(x[1], x[2]) for x in (p or talal)}, (p or talal)[0][3]


# ---------------------------------------------------------------- hely a mai szövegben
_LAP = {}


def lap(strong):
    if strong not in _LAP:
        s, ofs = '', {}
        for n, d in szakaszok()[strong].items():
            t = B.lapit(d['szoveg'])
            s += ' ' if s else ''
            ofs[n] = (len(s), len(s) + len(t))
            s += t
        _LAP[strong] = (s, ofs, [r for r in B.hivatkozasok(s) if r['konyv'] and not r['okkod'].startswith('sigla_tap')]
                        if B.lapit(s) == s else [])
    return _LAP[strong]


def atomok(t):
    """[(váz, kezdet, vég)] a héber betűt hordozó szóközzel vagy maqqéffel tagolt darabokra."""
    return [(vaz(m.group(0)), m.start(), m.end()) for m in re.finditer('[^\\s\u05be]+', t) if vaz(m.group(0))]


def mai_alak(szoveg, alak, elof):
    """→ (a mai alak, hanyadik, mód). Pontos egyezés, ennek híján egyetlen, azonos betűvázú szósor (a KI23.9 közben javította a
    kötőjelet vagy a betűt)."""
    p = helyek(szoveg, alak)
    if len(p) >= elof:
        return alak, elof, 'pontos'
    if len(p) == 1:
        return alak, 1, 'pontos'
    cel = [x[0] for x in atomok(alak)]
    a = atomok(szoveg)
    ab = [(a[i][1], a[i + len(cel) - 1][2]) for i in range(len(a) - len(cel) + 1)
          if [x[0] for x in a[i:i + len(cel)]] == cel] if cel else []
    if len(ab) != 1:
        return '', 0, 'nincs_meg' if not ab else 'tobb_hely'
    uj = szoveg[ab[0][0]:ab[0][1]]
    return uj, helyek(szoveg, uj).index(ab[0][0]) + 1, 'vaz'


def atrendez(F, rend, jelek, J):
    """A mai szavak a `rend` betűváz-sorban, a rövidítésjel a `jelek` szerint a szó végén. → (új alak, akadály)"""
    a = [(vaz(F[k:v]), F[k:v], k, v) for _, k, v in atomok(F)]
    if len(a) != len(rend):
        return '', 'szoszam'
    kot = {(i, i + 1) for i in range(len(a) - 1) if MAKKEF in F[a[i][3]:a[i + 1][2]]}
    jk = set()
    ja = [(x[0], x[1], x[2]) for x in atomok(J)] if J else []
    for i in range(len(ja) - 1):
        if MAKKEF in J[ja[i][2]:ja[i + 1][1]]:
            jk.add((ja[i][0], ja[i + 1][0]))
    sor = collections.defaultdict(list)
    for i, x in enumerate(a):
        sor[x[0]].append(i)
    if any(len({a[i][1].replace(G, '') for i in v}) > 1 for v in sor.values()):
        return '', 'azonos_vazu_szavak'
    idx = []
    for v in rend:
        if not sor[v]:
            return '', 'szokeszlet'
        idx.append(sor[v].pop(0))
    if sum(x[1].count(G) for x in a) != sum(jelek):
        return '', 'rovidites_jel'
    ki, megtartott = '', 0
    for n, i in enumerate(idx):
        w = a[i][1].replace(G, '') + (G if jelek[n] else '')
        if n:
            elozo = idx[n - 1]
            m = (elozo, i) in kot or (a[elozo][0], a[i][0]) in jk
            megtartott += (elozo, i) in kot
            ki += (MAKKEF if m else ' ')
        ki += w
    if megtartott < len(kot) and not jk:
        return '', 'kotojel'
    return ki, ''


def javaslat(r):
    if r['allapot'] == 'valodi_sorrend':
        return ' '.join(reversed(r['forras_alak'].split()))
    t = r['indok'].split('a szabály javaslata: ', 1)
    return t[1].strip() if len(t) == 2 else ''


def mai_elemek(F, je):
    """A mai betűrend a javaslat rövidítés-jelölésével."""
    hasz, ki = [False] * len(je), []
    for s, v, r, k in elemek(F):
        for i, x in enumerate(je):
            if not hasz[i] and x[1] == v:
                hasz[i] = True
                ki.append((s, v, x[2], k))
                break
        else:
            return None
    return ki if all(hasz) else None


def vizsgal(strong, sorszam, F, J, hanyadik):
    """Egy futam tanúi: dict(S, V, biblia, uj, jelek, d)."""
    s, ofs, refs = lap(strong)
    a, b = ofs[sorszam]
    Fl = B.lapit(F)
    p = a - 1
    for _ in range(hanyadik):
        p = s.find(Fl, p + 1)
    r = dict(kornyezet=s[max(a, p - 90):p + len(Fl) + 110], S='', V='', Vhely='', szint='', fajl='', bmai=None, buj=None, uj=None)
    if p < 0 or p >= b:
        return dict(r, d='hely_nincs')
    e = p + len(Fl)
    kov = [x for x in refs if e <= x['poz'] < b]
    A1, A2 = [], []
    if kov:
        koz = s[e:kov[0]['poz']]
        if not HB.search(koz) and ';' not in koz and len(koz) <= 80:
            A1 = [(kov[0]['konyv'], kov[0]['c'], kov[0]['v'])]
            vp = kov[0]['veg']
            for x in kov[1:9]:
                if HB.search(s[vp:x['poz']]):
                    break
                A2.append((x['konyv'], x['c'], x['v']))
                vp = x['veg']
    elo = [x for x in refs if x['veg'] <= p and p - x['veg'] <= 4 and '(' in s[x['veg']:p]]
    A3 = [(elo[-1]['konyv'], elo[-1]['c'], elo[-1]['v'])] if elo else []
    r['idezett'] = kozos.st(A1[0]) if A1 else ''
    je = elemek(J)
    fe = mai_elemek(F, je)
    if len(je) < 2:
        return dict(r, d='nem_szorend')
    if fe is None:
        return dict(r, d='nem_vetheto')
    S = strongok(strong)
    fv, jv = tuple(x[1] for x in fe), tuple(x[1] for x in je)
    Jj = tuple(x[2] for x in je)
    r['szint'], ablak, r['fajl'] = sef(snum(strong), jv, r['idezett'])
    rendek = {x[0] for x in ablak}
    srend = next(iter(rendek)) if len(rendek) == 1 else None
    r['S'] = r['szint'] if not ablak else 'mindketto' if srend is None else 'mai' if srend == fv else \
        'javasolt' if srend == jv else 'mas_rend'
    vr = [itel(fe, je, x, S) for x in (A1, A2, A3)] if fv != jv else [('nem_dont', '', None)] * 3
    if srend and srend not in (jv, fv) and vr[0][0] not in D:
        # az 1. vak kör lelete (H4932, H0113): a harmadik rendnél a rövidítés szerepe a Sefaria szavaiból jön, nem a gépi javaslatból
        jelo = next(g for o, g in sorted(ablak) if o == srend)
        se = [(0, v, g, False) for v, g in zip(srend, jelo)]
        tar, me = list(se), []
        for v in fv:
            me.append(tar.pop(next(i for i, x in enumerate(tar) if x[1] == v)))
        vr = [itel(me, se, x, S) for x in (A1, A2, A3)]
    r['V'] = '/'.join(x[0] for x in vr)
    av = [x for x in vr if x[2]]
    vrend = av[0][2] if av and len({x[2] for x in av}) == 1 else None
    r['Vhely'] = next((x[1] for x in av if x[2] == vrend), '') if vrend else ''
    tiszta = not IRASJEL.search(F) and len({x[0] for x in je}) == 1
    if fv == jv and srend == fv or fv == jv and srend is None:
        return dict(r, d='csak_jelhely')
    if r['S'] == 'mindketto':
        d = 'ellentmondó' if vrend else 'eldöntetlen'
    elif len({x[2] for x in av}) > 1 or (srend and vrend and srend != vrend):
        d = 'ellentmondó'
    elif srend and vrend:
        d = 'a mai jó: két tanú' if srend == fv else 'két tanú'
    elif srend:
        d = 'a mai jó: Sefaria' if srend == fv else 'csak Sefaria'
    elif vrend:
        d = 'gyenge: a vers a mait' if vrend == fv else 'csak vers' if vrend == jv and tiszta else 'gyenge vers-jel'
    else:
        d = 'eldöntetlen'
    uj = srend or vrend
    if d in ('két tanú', 'csak Sefaria', 'csak vers'):
        ujel = [x for x in je]
        if uj != jv:
            tar, ujel = list(je), []
            for v in uj:
                ujel.append(tar.pop(next(i for i, x in enumerate(tar) if x[1] == v)))
        r['bmai'], r['buj'] = biblia(fe, S), biblia(ujel, S)
        if d != 'két tanú' and r['bmai'] and r['buj'] == '':
            d = 'ellentmondó: a Biblia a mai rendet mutatja'
        r['uj'] = uj
        r['jelek'] = Jj if uj == jv else next((g for o, g in sorted(ablak) if o == uj and sum(g) == sum(Jj)), None)
        r['harmadik'] = uj != jv
        r['jelegyezes'] = d == 'csak vers' or any(o == uj and sum(g) == sum(Jj) and (uj != jv or g == Jj) for o, g in ablak)
    return dict(r, d=d)


def akadaly(F, r):
    if ZAROJEL.search(F):
        return 'zárójel a futamban'
    if LATIN.search(F):
        return 'szigla a futamban'
    if IRASJEL.search(F):
        return 'írásjel a futamban'
    if not r['jelegyezes'] or r['jelek'] is None:
        return 'a rövidítésjel helye eltér'
    return ''


BEM = ['adat/bdb_szakaszok.tsv', 'adat/bdb_forras_jelolt.tsv', 'adat/forditasok.tsv']


def futtat():
    kiesett = {(d['strong'], d['sorszam'], tuple(x[0] for x in atomok(d['mai_alak'])))
               for d in tsv('naplok/TANU_meres/szorend_202.tsv') if d['halmaz'] == 'kiesett'}
    T = tsv('naplok/TANU_meres/szorend.tsv')
    ki229 = {(d['strong'], d['sorszam'], tuple(x[0] for x in atomok(d['mai_alak']))): d for d in T}
    uj251 = {(d['strong'], d['sorszam'], tuple(x[0] for x in atomok(d['mai_alak'])))
             for d in tsv('naplok/TANU_meres/szorend_202.tsv') if d['halmaz'] == 'uj'}
    regi = {(d['strong'], d['sorszam'], tuple(x[0] for x in atomok(d['mai']))): d['dontes']
            for d in tsv('naplok/KOZVETETT_TANU_meres/l11_dontes.tsv')}
    regi_ir = {(d['strong'], d['sorszam'], tuple(x[0] for x in atomok(d['mai'])))
               for d in tsv('naplok/KOZVETETT_TANU_meres/l11_irhato.tsv')}
    gy87 = {(d['strong'], d['sorszam'], tuple(x[0] for x in atomok(d['mai'])))
            for d in tsv('naplok/KOZVETETT_TANU_meres/valodi_sorrend_gyanus.tsv')}
    ki, szam = [], C()
    for h in tsv('adat/bdb_forras_jelolt.tsv'):
        if not h['hiba'].startswith('heber_sorrend'):
            continue
        if h['strong'] not in szakaszok() or h['sorszam'] not in szakaszok()[h['strong']]:
            szam['nincs szakasz'] += 1
            continue
        szoveg = szakaszok()[h['strong']][h['sorszam']]['szoveg']
        F, k, mod = mai_alak(szoveg, h['forras_alak'], int(h['elofordulas'] or 1))
        J = javaslat(h)
        kulcs = (h['strong'], h['sorszam'], tuple(x[0] for x in atomok(h['forras_alak'])))
        uj = akad = ''
        if not F:
            r = dict(d='a mai szövegben nem áll: ' + mod)
        elif not J:
            r = dict(d='nincs javaslat')
        else:
            r = vizsgal(h['strong'], h['sorszam'], F, J, k)
            if r.get('uj'):
                akad = akadaly(F, r)
                if not akad:
                    uj, akad = atrendez(F, r['uj'], r['jelek'], J)
                    if uj and (sorted(vaz(uj)) != sorted(vaz(F)) or uj == F):
                        uj, akad = '', 'az új alak nem ellenőrizhető'
        d = r['d']
        k9 = ki229.get(kulcs)
        jel = 'kiesett_160' if kulcs in kiesett else 'uj_251' if kulcs in uj251 else 'kozos_42' if k9 and k9['beirhato'] == 'igen' else ''
        csop = 'nyitott'
        if uj and (kulcs in gy87 or h['allapot'] == 'valodi_sorrend'):
            csop = 'SZ87' if d in ('két tanú', 'csak Sefaria', 'csak vers') else 'nyitott'
        elif uj and jel == 'kiesett_160':
            if d == 'két tanú':
                csop = 'SZ160'          # a kapitány döntése: a kiesett 160-ból a két tanús írható, egyenkénti olvasás után
            else:
                akad = 'a terv 202-es listájából kiesett 160 egyike, csak egy tanúval: nyitott jelölt marad'
        elif uj and d in ('két tanú', 'csak Sefaria', 'csak vers'):
            csop = {'két tanú': 'SZ2', 'csak Sefaria': 'SZSH' if r['harmadik'] else 'SZS', 'csak vers': 'SZV'}[d]
        ki.append([h['strong'], h['sorszam'], k, h['allapot'], F, uj, d, csop, akad,
                   '' if not r.get('uj') else 'harmadik' if r['harmadik'] else 'javasolt', r.get('S', ''), r.get('szint', ''),
                   r.get('fajl', ''), r.get('V', ''), r.get('Vhely', ''), r.get('idezett', ''),
                   '-' if r.get('bmai') is None else r['bmai'] or 'nincs', '-' if r.get('buj') is None else r['buj'] or 'nincs',
                   jel, regi.get(kulcs, '-'), 'igen' if kulcs in regi_ir else ''])
        szam[d, csop, akad] += 1
    # egy hely kétszer: azonos szakasz, alak, előfordulás
    lat, egy = set(), []
    for s in ki:
        kk = (s[0], s[1], s[4], s[2])
        if s[4] and kk in lat:
            szam['kettőzött jelölt kihagyva'] += 1
            continue
        lat.add(kk)
        egy.append(s)
    ir('szorend_osszes.tsv', 'a BDB nyitott szórend-jelöltjei', BEM,
       ['strong', 'sorszam', 'hanyadik', 'allapot', 'mai', 'uj', 'dontes', 'csoport', 'akadaly', 'rend', 'sefaria', 'szint', 'sefaria_fajl',
        'versek', 'vers_hely', 'idezett_vers', 'biblia_mai', 'biblia_uj', 'ki229', 'regi_dontes', 'regi_irhato'], egy)
    for k, n in szam.most_common():
        print('   ', n, k)
    return egy


def meres():
    """Az ismert jó (már javított, a mai szövegben álló) szórend-sorokon mért tévedés, a teljes anyagon."""
    c = C()
    elt = []
    for h in tsv('archivum/bdb_egyreteg/bdb_forras_javitas.tsv'):
        if h['hiba'] != 'heber_sorrend' or h['allapot'] != 'javitva' or h['strong'] not in szakaszok() \
                or h['sorszam'] not in szakaszok()[h['strong']]:
            continue
        szoveg = szakaszok()[h['strong']][h['sorszam']]['szoveg']
        J, k, mod = mai_alak(szoveg, h['javitott_alak'], int(h['elofordulas'] or 1))
        if not J:
            c['ismert jó, a mai szövegben nem azonosítható'] += 1
            continue
        c['ismert jó, azonosított'] += 1
        fe = [x[1] for x in elemek(J)]
        r = vizsgal(h['strong'], h['sorszam'], J, ' '.join(reversed(J.split())), k)
        tiszta = not (ZAROJEL.search(J) or LATIN.search(J) or IRASJEL.search(J))
        ki = {'mai': 'jó', 'javasolt': 'eltér', 'mas_rend': 'eltér'}.get(r['S'])
        vers = r['V'].split('/')
        vjo = 'mai' in vers and 'javasolt' not in vers and 'mas_rend' not in vers
        vrossz = ('javasolt' in vers or 'mas_rend' in vers) and 'mai' not in vers
        if ki:
            c['Sefaria, minden sor', ki] += 1
            if tiszta:
                c['Sefaria, az írandó fajta (írásjel, zárójel, szigla nélkül)', ki] += 1
                c['Sefaria, az írandó fajta, %s' % r['szint'], ki] += 1
                if len(fe) == 2:
                    c['Sefaria, az írandó fajta, két szó', ki] += 1
                if vjo:
                    c['Sefaria, az írandó fajta, a rendet az idézett vers is igazolja', ki] += 1
                if ki == 'eltér':
                    elt.append([h['strong'], h['sorszam'], J, r['S'], r['szint'], r['fajl'], r['V'], r['Vhely']])
        if tiszta and (vjo or vrossz):
            c['idézett vers, az írandó fajta', 'jó' if vjo else 'eltér'] += 1
        if tiszta and r['S'] == 'mai' and (vjo or vrossz):
            c['idézett vers, ahol a Sefaria a mai rendet igazolja', 'jó' if vjo else 'eltér'] += 1
    sorok = []
    for nev in sorted({k[0] for k in c if isinstance(k, tuple)}):
        j, e = c[nev, 'jó'], c[nev, 'eltér']
        sorok.append([nev, j, j + e, '%d/%d' % (j, j + e), '%.2f' % (100 * j / (j + e))])
    for k in c:
        if not isinstance(k, tuple):
            sorok.append([k, c[k], c[k], '', ''])
    ir('szorend_meres.tsv', 'ismert jó (javitva) szórend-sorok a mai szövegben', ['adat/bdb_szakaszok.tsv',
       'archivum/bdb_egyreteg/bdb_forras_javitas.tsv'], ['meres', 'helyes', 'osszes', 'szampar', 'szazalek'], sorok)
    ir('szorend_meres_eltero.tsv', 'az ismert jó sorok, ahol a Sefaria más rendet ad (írandó fajta)', ['adat/bdb_szakaszok.tsv'],
       ['strong', 'sorszam', 'mai', 'sefaria', 'szint', 'sefaria_fajl', 'versek', 'vers_hely'], elt)
    for s in sorok:
        print('   ', *s)


if __name__ == '__main__':
    print('szórend (%s)' % ITT)
    futtat()
    meres()
