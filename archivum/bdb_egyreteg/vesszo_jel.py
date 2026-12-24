#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV (F241-KI23.9): a „, ;” helyek jelölése (a kapitány döntése, 2026-12-23): a kiesett idegen (szír, arab, etióp stb.)
szó helyére „[…]” kerül, ha a szócikk Sefaria-idézete ugyanazon a helyen mutatja a kiesett szót. Más karakter nem változik
(a jel melletti vessző és szóköz a `csak_jelet_ir` szerint); az idegen szó nem kerül be. Nyelvnév után a bent lévő alak
(„Arabic […];”, `bdb_rokon_kieses._arva_csere`), szó után a vessző marad („אֶבֶן, […];”). Több kiesett szó: egy jel; több vesszős futamnál a vesszők maradnak („,, , […];”).
"""
import json
import os
import re
import unicodedata

_MEGNEVEZETT = {}

VESSZO = re.compile(r',(?:\s*,)*\s*;')
_NYELV = re.compile(r'(?:Arabic|Ethiopic|Syriac|Aramaic|Samaritan|Mandean|Mandaean|NSyriac|Persian|Assyrian|arab|arabul|etióp|'
                    r'szír|arámi|szamaritánus|mandeus|mandeai|újszír|perzsa|asszír)\s*$')
_JEGY = '\u0591-\u05f4'


def idegen(c):
    k = unicodedata.category(c)
    return k[0] == 'L' and k != 'Lm' and not unicodedata.name(c, '').startswith(('LATIN', 'HEBREW', 'GREEK', 'MATHEMATICAL'))


def _betuk(s):
    """A szó összevethető alakja: héber szónál a mássalhangzók, latinnál a betűk és számok."""
    h = ''.join(c for c in unicodedata.normalize('NFD', s) if '\u05d0' <= c <= '\u05ea')
    return h or ''.join(c for c in s if c.isalnum())


# a Sefaria rövidítése -> a gondozott szöveg szava
_ROVID = {'cf': 'compare', 'v': 'see', 'ar': 'arabic', 'aram': 'aramaic', 'syr': 'syriac', 'eth': 'ethiopic', 'as': 'assyrian',
          'ph': 'phoenician', 'sab': 'sabean', 'nab': 'nabataean', 'nh': 'late', 'talm': 'talmud', 'palm': 'palmyrene',
          'sam': 'samaritan', 'mand': 'mandean', 'egyp': 'egyptian', 'bh': 'biblical'}


def egyezik(a, b):
    """Azonos szó; latin betűsnél a Sefaria rövidítése is („Ar.” = „Arabic”, „cf.” = „compare”, „NH” = „Late Hebrew”)."""
    a, b = a.lower(), b.lower()
    a, b = _ROVID.get(a, a), _ROVID.get(b, b)
    if a == b:
        return True
    return len(a) > 1 and len(b) > 1 and a.isascii() and b.isascii() and (a.startswith(b) or b.startswith(a))


def szavak_elott(t, i, n=3):
    return [_betuk(w) for w in re.split(r'[\s()\[\],;:.]+', t[:i]) if _betuk(w)][-n:]


def szomszedok(t, i, j):
    """(a „, ;” előtti utolsó szó, a „;” utáni első szó) összevethető alakban."""
    elott = szavak_elott(t, i, 1)
    utan = [w for w in re.split(r'[\s()\[\],;:.]+', t[j:]) if _betuk(w)]
    return (elott[0] if elott else ''), (_betuk(utan[0]) if utan else '')


def jelolt_alak(t, i, j):
    """(régi, új) a `t[i:j]` („, ;”) helyen."""
    if t[i:j].count(',') > 1:       # több vessző: mind marad (törlésük a tiltólistás „, ;” → „;” cserét végezné el)
        return t[i:j], t[i:j - 1].rstrip() + ' […];'
    return t[i:j], (' […];' if _NYELV.search(t[:i]) else ', […];')


def _futamok(q):
    """[(kezd, vég, az idegen szavak száma)] az idegen írású futamok (vesszővel, szóközzel, mellékjelekkel)."""
    elvalaszto = lambda c: c in ' ,\u200e\u200f\u05c3()[]' or unicodedata.category(c)[0] == 'M' or c in '\u0700\u0701\u0702'
    i, n = 0, len(q)
    while i < n:
        if not idegen(q[i]):
            i += 1
            continue
        a = b = i
        while b < n and (idegen(q[b]) or unicodedata.category(q[b])[0] == 'M' or q[b] in ' ,\u200e\u200f\u0640'):
            if idegen(q[b]) or unicodedata.category(q[b])[0] == 'M':
                i = b
            b += 1
        yield a, i + 1, len([x for x in q[a:i + 1].split(',') if any(idegen(c) for c in x)])
        i += 1


def _fajlszovegek(idezo, fajl):
    """A megnevezett Sefaria-tanúfájl bejegyzéseinek szövegei (címkék nélkül)."""
    with open(os.path.join(os.environ['PARDES_TANU_BDB'], fajl), encoding='utf-8') as f:
        d = json.load(f)
    def jar(o):
        if isinstance(o, str):
            yield re.sub(r'<[^>]+>', '', o)
        elif isinstance(o, dict):
            for k, x in o.items():
                if k != 'headword':
                    yield from jar(x)
        elif isinstance(o, list):
            for x in o:
                yield from jar(x)
    return [(fajl, t, []) for e in d if str(e.get('parent_lexicon', '')).startswith('BDB') for t in jar(e)]


def megnevezett(st):
    """{fájl}: az átolvasás által ehhez a szócikkhez megnevezett tanúfájlok."""
    if not _MEGNEVEZETT:
        ut = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                          'naplok', 'BEOLVASZTAS', 'bdb_pr', 'vesszo_tanuk.tsv')
        with open(ut, encoding='utf-8') as f:
            for x in f.read().split('\n')[2:]:
                if x:
                    m = x.split('\t')
                    _MEGNEVEZETT.setdefault(m[0], set()).add(m[2])
    return sorted(_MEGNEVEZETT.get(st, ()))


def _helyek(idezo, st):
    saj = list(idezo.szovegek(st))
    van = {f for f, _q, _l in saj}
    for f in megnevezett(st):
        if f not in van:
            saj += _fajlszovegek(idezo, f)
    for fajl, q, _l in saj:
        for a, b, db in _futamok(q):
            yield fajl, q, a, b, db


_SZO_ES_KOZ = re.compile(r'([^\s,;:.()\[\]]+)([\s,;:.()\[\]]*)$')


def _zaro_jelek(koz):
    return koz.count(';') + koz.count(':')


def _kozvetlen(q, a, elvart):
    """A `q[a:]` idegen futam ott áll-e, ahol nálunk a jel: a megelőző szó és a futam közt pontosan annyi „;”/„:” van, mint
    a mi szövegünkben a megelőző szó és a „, ;” közt (`elvart`), és „.” csak latin betűs rövidítés végén („id.”, „NPers.”)."""
    m = _SZO_ES_KOZ.search(q[:a])
    if not m or _zaro_jelek(m[2]) != elvart:
        return False
    return '.' not in m[2] or not any('\u05d0' <= c <= '\u05ea' for c in m[1])


def tanu(idezo, st, t, i, j, szigoru=True):
    """(fájl, idézet, kiesett szavak száma, egyezés módja) a szócikk Sefaria-szövegéből, ha ugyanazon a helyen idegen írás áll
    a „, ;” helyén: ugyanaz a megelőző szó (héber szópárnál a sorrend eltérhet), és vagy ugyanaz a következő szó, vagy a
    megelőző szó után az egész szócikkben egyetlen ilyen hely van; különben None."""
    elott, utan = szomszedok(t, i, j)
    m_ = _SZO_ES_KOZ.search(t[:i])
    elvart = _zaro_jelek(m_[2]) if m_ else 0
    if not elott:
        return None
    heber = lambda w: any('\u05d0' <= c <= '\u05ea' for c in w)
    par = szavak_elott(t, i, 2)
    jeloltek = []
    for fajl, q, b, a, db in _helyek(idezo, st):
        bal = szavak_elott(q, b, 2)
        if not bal or (szigoru and not _kozvetlen(q, b, elvart)):
            continue
        if egyezik(elott, bal[-1]):
            mod = 'azonos megelőző szó'
        elif heber(elott) and len(par) == 2 and all(map(heber, par)) and sorted(par) == sorted(bal):
            mod = 'azonos héber szópár, fordított sorrend'
        else:
            continue
        _e, jobb = szomszedok(q, b, a)
        jeloltek.append((bool(utan) and egyezik(utan, jobb) or not utan, fajl, q, b, a, db, mod))
    jo = [x for x in jeloltek if x[0]]
    if jo:
        mod_ = '%s és következő szó' % jo[0][6]
    elif len({(x[2][max(x[3] - 30, 0):x[4]]) for x in jeloltek}) == 1 and ';' in jeloltek[0][2][jeloltek[0][4]:jeloltek[0][4] + 2]:
        jo, mod_ = jeloltek, '%s; a szócikkben egyetlen ilyen hely' % jeloltek[0][6]
    else:
        return None
    _k, fajl, q, b, a, db, _m = jo[0]
    k, z = max(b - 40, 0), min(a + 30, len(q))
    while k > 0 and not q[k - 1].isspace():
        k -= 1
    while z < len(q) and not q[z].isspace():
        z += 1
    idezet = ' '.join(q[k:z].split())
    if ';;' in idezet or '::' in idezet:
        return None
    return fajl, idezet, db, mod_


def vegso_szoveg(t, lista):
    """(a végső szöveg, [(vég-kezd, vég-vég, listaelem)]) a nyers cellából és a csereintervallumokból."""
    ki, sav, e = '', [], 0
    for x in sorted(lista, key=lambda x: x[0]):
        ki += t[e:x[0]]
        sav.append((len(ki), len(ki) + len(x[2]), x))
        ki += x[2]
        e = x[1]
    return ki + t[e:], sav


def _nyersbe(q, sav):
    return q - sum((b - a) - (x[1] - x[0]) for a, b, x in sav if b <= q)


# (strong, magyar régi, magyar új, Sefaria-fájl, idézet)
PAR_JEL = [
    ('H6539', 'újperzsa , ;', 'újperzsa , […];', 'c6ca6c42e4e3c09f84897bee57fae162.json',
     'NPers. پَارْسِ, فَارْسِ; Arabic'),
    ('H7889', 'arámi is , ;', 'arámi is , […];', 'dba7b020fc8e4e67771671f9ecc838a7.json',
     'Aramaic ܬܘܢ, ܬܳܢ; v. Arabic'),
]


def helyek_jelolese(idezo, nyers, vegso, EN, HU):
    """A végső cellák „, ;” helyei: ahol a Sefaria mutatja a kiesett szót, új csereelem a `vegso`-ba. Vissza:
    (bejelölt sorok, kimaradt sorok) [(nyelv, strong, kulcs, szöveg-környezet, megjegyzés)]."""
    be, ki = [], []
    nem_itt = 'a Sefaria idegen szava nem a jel helyén áll (a „;” után): nyitva, KI23.5'
    cella = {c: vegso_szoveg(nyers[c]['szoveg' if c[0] == EN else 'forditas_hu'], vegso.get(c, [])) for c in nyers}
    angol = {}                                              # (strong, szakasz) -> [(előtte, utána, tanú | None, héber előtte)]
    n = 0

    def betesz(c, veg, sav, m, tanu_, megj):
        nonlocal n
        t = veg
        i, j = m.start(), m.end()
        regi, uj = jelolt_alak(t, i, j)
        k = i
        while k > 0 and t[k - 1].isspace():
            k -= 1
        while k > 0 and not t[k - 1].isspace():
            k -= 1
        regi, uj = t[k:j], t[k:i] + uj
        if any(a < j and k < b for a, b, _x in sav):        # a hely egy meglévő csere darabját érinti
            regi, uj = t[i:j], jelolt_alak(t, i, j)[1]
            if any(a < j and i < b for a, b, _x in sav):
                return False
        elif uj[:1].isspace():
            pass
        rs = _nyersbe(k if len(regi) == j - k else i, sav)
        n += 1
        nyers_t = nyers[c]['szoveg' if c[0] == EN else 'forditas_hu']
        if nyers_t[rs:rs + len(regi)] != regi:
            return False
        vegso.setdefault(c, []).append((rs, rs + len(regi), uj, dict(
            azon='vv:%d:%s' % (n, nyers[c]['strong']), tanuk='SEFARIA_BDB::%s::igazol::%s' % tanu_[:2], ig='eng',
            szavak=tanu_[2], mod=megj)))
        vegso[c].sort(key=lambda x: x[0])
        return True

    for c in sorted((c for c in nyers if c[0] == EN), key=lambda c: (nyers[c]['strong'], int(nyers[c]['sorszam']))):
        d = nyers[c]
        veg, sav = cella[c]
        for m in reversed(list(VESSZO.finditer(veg))):
            r = tanu(idezo, d['strong'], veg, m.start(), m.end())
            mashol = not r and tanu(idezo, d['strong'], veg, m.start(), m.end(), szigoru=False)
            kulcs = (d['strong'], d['sorszam'])
            angol.setdefault(kulcs, []).insert(0, (szomszedok(veg, m.start(), m.end()), r, bool(mashol)))
            sor = ('en', d['strong'], d['sorszam'], veg[max(m.start() - 30, 0):m.end() + 15])
            if r and betesz(c, veg, sav, m, r, r[3]):
                be.append(sor + ('%d kiesett szó; %s' % (r[2], r[3]),))
            else:
                ki.append(sor + (nem_itt if mashol else 'a Sefaria nem mutat ugyanitt kiesett szót' if not r
                                 else 'a hely más javítás darabjában áll',))
    for c in sorted(c for c in nyers if c[0] == HU):
        d = nyers[c]
        veg, sav = cella[c]
        st, js = d['strong'], d['jelentes_szam']
        m_ = re.match(r'sz(\d+)$', js)
        if m_:
            en = angol.get((st, m_[1]), [])
        else:
            en = [x for k in sorted((k for k in angol if k[0] == st), key=lambda k: int(k[1])) for x in angol[k]]
        helyek = list(VESSZO.finditer(veg))
        parok = []
        for sorsz, m in enumerate(helyek):
            elott, _utan = szomszedok(veg, m.start(), m.end())
            heber = any('\u05d0' <= x <= '\u05ea' for x in elott)
            jo = [x for x in en if heber and x[0][0] == elott]
            if len(jo) == 1:
                parok.append(jo[0])
            elif len(en) == len(helyek):
                parok.append(en[sorsz])
            else:
                parok.append(None)
        for m, p in reversed(list(zip(helyek, parok))):
            sor = ('hu', st, js, veg[max(m.start() - 30, 0):m.end() + 15])
            if p is None:
                ki.append(sor + ('az angol párban a hely nincs meg vagy nem egyértelmű',))
            elif p[1] is None:
                ki.append(sor + (nem_itt if p[2] else 'az angol párnál sincs Sefaria-tanú',))
            elif betesz(c, veg, sav, m, p[1], p[1][3]):
                be.append(sor + ('az angol párral',))
            else:
                ki.append(sor + ('a hely más javítás darabjában áll',))
    # a pár, ahol az angolban már áll a jel, a magyarban „, ;” maradt: ugyanaz a jel, a Sefaria saját idézetével
    for st, regi, uj, fajl, idezet in PAR_JEL:
        if not idezo.jegyzek.idezet_megvan('SEFARIA_BDB', fajl, idezet):
            raise SystemExit('HIBA: pár-jel: nincs meg az idézet: %s %s' % (st, idezet))
        cimek = [c for c, d in nyers.items() if c[0] == HU and d['strong'] == st and d['forditas_hu'].count(regi) == 1]
        if not cimek:
            raise SystemExit('HIBA: pár-jel: nincs cella: %s %s' % (st, regi))
        for c in cimek:
            i = nyers[c]['forditas_hu'].index(regi)
            if any(x[0] < i + len(regi) and i < x[1] for x in vegso.get(c, [])):
                raise SystemExit('HIBA: pár-jel átfed: %s %s' % (st, regi))
            n += 1
            vegso.setdefault(c, []).append((i, i + len(regi), uj, dict(
                azon='vv:%d:%s' % (n, st), tanuk='SEFARIA_BDB::%s::igazol::%s' % (fajl, idezet), ig='eng', szavak=1,
                mod='az angol párban a jel már ott áll')))
            vegso[c].sort(key=lambda x: x[0])
            be.append(('hu', st, nyers[c]['jelentes_szam'], regi, 'az angol pár jele szerint'))
            ki[:] = [x for x in ki if not (x[0] == 'hu' and x[1] == st and x[2] == nyers[c]['jelentes_szam'] and regi[-6:] in x[3])]
    return be, ki
