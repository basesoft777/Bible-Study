"""valtozas.py — a KI23.5 teljes változáslistája (F241; írás nélkül): angol cella és magyar párja, cella_hash, elavuló hash-ek.

Bemenet: szorend_osszes.tsv, igehely_osszes.tsv, betu_osszes.tsv, a kézi ítéletek (itelet_kezi.tsv) és a vak minták ítélete
(vak/itelet_*.tsv). Az ítélet kulcsa tartalmi: csoport, Strong, szakasz, régi szöveg, új szöveg; ami már egyik mai sorra sem
illik, név szerint kiírva. A szkript nem ítél: a kézi vagy vak „nyitva” sor kikerül, a hiányzó ítélet nem igazolás.
Kimenet: valtozas.tsv (a beolvasztó alakjában, cellánként hátulról előre, próbán visszajátszva), nyitott.tsv, hatas.tsv."""
import collections
import difflib
import glob
import hashlib
import os
import re

from kozos import (ITT, helyek, ir, itt, macula, magyar, magyar_par, pv, sha1, st, strongok, szakaszok, tsv)
import kozos
import bdb_szelet as B  # noqa: E402

C = collections.Counter
# csoportdöntés a vak minta alapján (a szórend mércéje 0 hiba): a csoport minden sora nyitva
BUKOTT = {'SZSH': 'a csoport vak mintája nem 0 hiba (1. kör 2/50, 2. kör 1/50)'}
NEV = {'SZSH': 'szórend, csak a Sefaria, harmadik rend',
       'SZ2': 'szórend, két tanú', 'SZS': 'szórend, csak a Sefaria', 'SZV': 'szórend, csak az idézett vers',
       'IG2': 'igehely, két tanú', 'IG2H': 'igehely, két tanú, a kiírt héber szóval', 'IG2SZ': 'igehely, két tanú, szomszédos vers',
       'IG2K': 'igehely, két tanú, a két szám héber–Károli számpár',
       'IG44': 'igehely, egy tanú (D86)', 'IG44U': 'igehely, egy tanú, a D86 listáján kívül', 'KISERO': 'kísérő könyvnév (öröklés megőrzése)', 'BT2': 'betűcsere, két tanú',
       'BTS': 'betűcsere, csak a Sefaria', 'BTV': 'betűcsere, csak az idézett vers', 'KEZI': 'név szerinti hely, két tanú, kézi igazolással', 'KEZI44': 'név szerinti hely, a D86 listájáról (H3051)',
       'SZ87': 'szórend, a DT445 87 gyanús sora (tételesen)'}
OKNEV = {'SZ': 'szorend', 'IG': 'igehely', 'KI': 'igehely', 'BT': 'betucsere', 'KE': 'igehely'}

# ---------------------------------------------------------------- a magyar hivatkozás párja
KONYVEK = sorted({k[0] for k in macula()}, key=len, reverse=True)
HU = re.compile(r'(?:(?<![\w])(' + '|'.join(map(re.escape, KONYVEK)) + r')\.? )?(?<![\d:])(\d+):(\d+)')
CV = re.compile(r'(?<![\d:])(\d+):(\d+)')


def hu_lista(t):
    """[(könyv, c, v, a token kezdete (a könyvnévvel), a szám kezdete, vége, kiírt?)]"""
    ki, konyv = [], None
    for m in HU.finditer(t):
        if m.group(1):
            konyv = m.group(1)
        ki.append((konyv, int(m.group(2)), int(m.group(3)), m.start(), m.start(2), m.end(), bool(m.group(1))))
    return ki


def magyar_hivatkozas(strong, sorszam, angol, hanyadik, regi_v, uj_v):
    """→ (állapot, kulcs, cella, [(poz, régi, új)]). Állapot: par | mar_jo | nincs_magyar | nyitott: ok"""
    sorok = magyar().get(strong, [])
    if not sorok:
        return 'nincs_magyar', '', '', []
    sajat = [x for x in sorok if x[1] == 'sz%s' % sorszam]
    if sajat:
        if len(sajat) != 1:
            return 'nyitott: több magyar cella', '', '', []
        en, k, hu = szakaszok()[strong][sorszam]['szoveg'], sajat[0][0], sajat[0][2]
        elt = 0
    else:
        if any(x[1].startswith('sz') for x in sorok):
            return 'nincs_magyar', '', '', []
        if len(sorok) != 1:
            return 'nyitott: több magyar cella', '', '', []
        en, elt = '', 0
        for n, d in szakaszok()[strong].items():
            if n == sorszam:
                elt = len(en)
            en += d['szoveg'] + '\n'
        k, hu = sorok[0][0], sorok[0][2]
    p = elt - 1
    for _ in range(hanyadik):
        p = en.find(angol, p + 1)
    m = CV.search(angol)
    if not m:
        return 'nyitott: a hivatkozás folytatás alakú', k, hu, []
    et = [(x.start(), (int(x.group(1)), int(x.group(2)))) for x in CV.finditer(en)]
    e = next((i for i, x in enumerate(et) if x[0] == p + m.start()), None)
    if e is None:
        return 'nyitott: az angol hely nem azonosítható', k, hu, []
    hl = hu_lista(hu)
    par = None
    for t, a, b, c, d in difflib.SequenceMatcher(None, [x[1] for x in et], [x[1:3] for x in hl], autojunk=False).get_opcodes():
        if a <= e < b and (t == 'equal' or t == 'replace' and b - a == d - c):
            par = c + e - a
    if par is None:
        return 'nyitott: a magyar hely nem azonosítható', k, hu, []
    h = hl[par]
    if h[:3] == tuple(uj_v):
        return 'mar_jo', k, hu, []
    if h[1:3] != tuple(regi_v[1:]):
        return 'nyitott: a magyar más hivatkozást ír (%s)' % st((h[0] or '?',) + h[1:3]), k, hu, []
    szam = '%d:%d' % tuple(uj_v[1:])
    if h[0] == uj_v[0]:
        cs = (h[4], hu[h[4]:h[5]], szam)
    elif h[6]:
        cs = (h[3], hu[h[3]:h[5]], uj_v[0] + ' ' + szam)
    else:
        cs = (h[4], hu[h[4]:h[5]], uj_v[0] + ' ' + szam)
    return 'par', k, hu, [cs + (par,)]


def alkalmaz(t, cserek):
    for p, r, u in sorted(cserek, reverse=True):
        assert t.startswith(r, p), (p, r)
        t = t[:p] + u + t[p + len(r):]
    return t


# ---------------------------------------------------------------- ítéletek
def iteletek():
    """{(a csoport első két betűje, strong, sorszam, regi, uj): (ítélet, ok, forrás)}"""
    ki = {}
    for f in ['itelet_kezi.tsv'] + sorted(os.path.relpath(x, ITT) for x in glob.glob(ITT + '/vak/itelet_*.tsv')):
        for d in itt(f):
            ki.setdefault((d['csoport'][:2], d['strong'], d['sorszam'], d['regi'], d['uj']), []).append((d['itelet'], d['indok'], f))
    return ki


def jeloltek():
    """Egységes sorok: dict(csoport, strong, sorszam, k, regi, uj, tanuk, indok, regi_v, uj_v)"""
    for d in itt('szorend_osszes.tsv'):
        if d['csoport'] == 'nyitott':
            continue
        t = []
        if d['csoport'] != 'SZV' and not (d['csoport'] == 'SZ87' and d['dontes'] == 'csak vers'):
            t.append('SEFARIA_BDB::%s::igazol::(szint: %s)' % (d['sefaria_fajl'], d['szint']))
        if d['csoport'] != 'SZS' and not (d['csoport'] == 'SZ87' and d['dontes'] == 'csak Sefaria'):
            t.append('MACULA_HEBER::%s::igazol::(a szavak rendje)' % d['vers_hely'])
        yield dict(d, k=int(d['hanyadik']), regi=d['mai'], tanuk=' ;; '.join(t), indok=d['dontes'] + ', ' + d['rend'] + ' rend',
                   regi_v=None, uj_v=None)
    for d in itt('igehely_osszes.tsv'):
        if d['csoport'] == 'nyitott' or not d['uj']:
            continue
        t = []
        if d['csoport'] == 'KISERO':
            t.append('ALAKI: a mai feloldás kiírva')
        else:
            if d['csoport'] not in ('IG44', 'IG44U'):
                t.append('SEFARIA_BDB::%s::igazol::(ugyanazon a ponton)' % d['sefaria_fajl'])
            t.append('MACULA_HEBER::%s::igazol::%s' % (d['uj_vers'], versszo(d['strong'], pv(d['uj_vers']))))
        yield dict(d, k=int(d['hanyadik']), tanuk=' ;; '.join(t), indok='%s: %s → %s' % (d['dontes'], d['regi_vers'], d['uj_vers']),
                   regi_v=pv(d['regi_vers']), uj_v=pv(d['uj_vers']))
    for d in itt('betu_osszes.tsv'):
        if d['csoport'] == 'nyitott':
            continue
        t = []
        if d['csoport'] != 'BTV':
            t.append('SEFARIA_BDB::%s::igazol::(a szócikkben)' % d['sefaria_fajl'])
        if d['csoport'] != 'BTS':
            t.append('MACULA_HEBER::%s::igazol::(a szó a versben)' % d['vers_hely'])
        yield dict(d, k=int(d['hanyadik']), regi=d['mai'], tanuk=' ;; '.join(t), indok=d['dontes'], regi_v=None, uj_v=None)
    for d in itt('nevsor_kezi.tsv'):
        yield dict(d, k=int(d['hanyadik']), regi_v=None, uj_v=None)


def versszo(strong, v):
    S = strongok(strong)
    return next((''.join(m[2] for m in w) for w in macula().get(v, []) if any(m[1] in S for m in w)), '-')


BEM = ['adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv', 'adat/bdb_vers_jelentes.tsv', 'adat/bdb_forras_jelolt.tsv']


def futtat():
    IT = iteletek()
    hasznalt = set()
    nyitott, sorok, c = [], [], C()
    ki239 = collections.defaultdict(list)
    lista = 'naplok/BEOLVASZTAS/bdb_pr/listak/vegso_valtozasok_2.tsv'
    if os.path.exists(kozos.ut(lista)):
        for d in tsv(lista):
            if d['cel_tabla'] == 'adat/bdb_szakaszok.tsv' and d['mezo'] == 'szoveg' and d['ok'] != 'kisero':
                ki239[d['cel_kulcs']].append((int(d['pozicio'] or -1), d['regi'], d['uj']))
    cellak = collections.OrderedDict()          # (tábla, kulcs) -> [szöveg, [(poz, regi, uj, sor)]]

    def foglalt(t, k, p, hossz):
        return any(q < p + hossz and p < q + len(r) for q, r, u, s in cellak.get((t, k), ['', []])[1])
    J = list(jeloltek())
    J.sort(key=lambda d: (0 if d['csoport'] in ('KEZI', 'KEZI44') else 1 if d['csoport'][:2] in ('IG', 'KI') else 2))
    for d in J:
        kulcs = (d['csoport'][:2], d['strong'], d['sorszam'], d['regi'], d['uj'])
        it = IT.get(kulcs, [])
        if it:
            hasznalt.add(kulcs)
        rossz = [x for x in it if x[0] != 'igazolt']
        ek = 'strong=%s|sorszam=%s' % (d['strong'], d['sorszam'])
        en = szakaszok()[d['strong']][d['sorszam']]['szoveg']
        h = helyek(en, d['regi'])

        def nyit(ok):
            nyitott.append([d['csoport'], d['strong'], d['sorszam'], d['k'], d['regi'], d['uj'], ok, d['tanuk'], d['indok']])
            c[d['csoport'], 'nyitott', ok.split(':')[0].split('(')[0]] += 1
        if rossz and d['csoport'] not in BUKOTT:
            nyit('ítélet szerint nem igazolt: %s (%s)' % (rossz[0][1], rossz[0][2]))
            continue
        if d['csoport'] in BUKOTT:
            nyit(BUKOTT[d['csoport']])
            continue
        if d['csoport'] == 'SZ87' and not any(x[0] == 'igazolt' for x in it):
            nyit('a DT445 gyanús sora: tételes ítélet kell')
            continue
        if d['csoport'] == 'IG44U' and not any(x[1].startswith('két tanú') for x in it):
            nyit('a D86 44 soros listáján kívül: döntés kell (%s)' % (it[0][0] + ', egyenként átnézve' if it else 'nincs átnézve'))
            continue
        if d['csoport'] == 'IG44' and not any(x[2] == 'itelet_kezi.tsv' for x in it):
            nyit('nincs egyenkénti ítélet (D86)')
            continue
        if len(h) < d['k']:
            nyit('a régi alak nem áll a cellában')
            continue
        p = h[d['k'] - 1]
        if d['csoport'].startswith('KEZI'):
            X = [x for x in magyar().get(d['strong'], []) if x[1] == 'sz' + d['sorszam']] or magyar().get(d['strong'], [])
            hk, _, hu = X[0]
            q = helyek(hu, d['hu_regi'])
            allapot, hcs = ('par', [(q[0], d['hu_regi'], d['hu_uj'])]) if len(q) == 1 else ('nyitott: a kézi magyar hely %d-szer áll' % len(q), [])
        elif d['uj_v']:
            allapot, hk, hu, hcs = magyar_hivatkozas(d['strong'], d['sorszam'], d['regi'], d['k'], d['regi_v'], d['uj_v']) \
                if d['csoport'] != 'KISERO' else ('kisero', '', '', [])
        else:
            allapot, hk, hu, a, b = magyar_par(d['strong'], d['sorszam'], d['regi'], d['k'])
            hcs = [(helyek(hu, d['regi'])[a - 1], d['regi'], d['uj'])] if allapot == 'par' else []
            if allapot in ('alak_nincs', 'darab_elter'):
                hu = hu or '\n'.join(x[2] for x in magyar()[d['strong']])
                allapot = 'mar_jo' if allapot == 'alak_nincs' and helyek(hu, d['uj']) else 'nyitott: a magyar pár %s' % \
                    ('nem található' if allapot == 'alak_nincs' else 'száma eltér')
        if allapot.startswith('nyitott'):
            nyit('a magyar pár nyitott: ' + allapot[9:])
            continue
        if foglalt('adat/bdb_szakaszok.tsv', ek, p, len(d['regi'])) or \
                hcs and foglalt('adat/forditasok.tsv', hk, hcs[0][0], len(hcs[0][1])):
            nyit('ütközik egy másik cserével ugyanazon a helyen: külön körben')
            continue
        # átfed-e a KI23.9 még be nem írt végső listájával
        atf = any(q < p + len(d['regi']) + 3 and p < q + len(r) + 3 for q, r, u in ki239.get(ek, []))
        cellak.setdefault(('adat/bdb_szakaszok.tsv', ek), [en, []])[1].append((p, d['regi'], d['uj'], dict(d, atf=atf, hu=allapot)))
        if hcs:
            q = hcs[0]
            cellak.setdefault(('adat/forditasok.tsv', hk), [hu, []])[1].append((q[0], q[1], q[2], dict(d, atf=atf, hu=allapot)))
        c[d['csoport'], 'írható', allapot] += 1
        c[d['csoport'], 'írható', 'a KI23.9 végső listája is írja' if atf else 'a KI23.9 végső listáján kívül'] += 1
    # kísérő csak a fő cseréjével együtt; és a teljes szócikk újraolvasása: minden elmozduló hivatkozás a célversén áll-e
    for kor in range(40):
        rossz = feloldas(cellak, IT)
        if not rossz:
            break
        for (t, k), ok, i in rossz:
            szoveg, L = cellak[t, k]
            p, r, u, d = L[i]
            cellak[t, k][1][i] = None
            nyitott.append([d['csoport'], d['strong'], d['sorszam'], d['k'], d['regi'], d['uj'], ok, d['tanuk'], d['indok']])
            c[d['csoport'], 'nyitott', ok.split(':')[0]] += 1
            c[d['csoport'], 'írható', d['hu']] -= 1
            c[d['csoport'], 'írható', 'a KI23.9 végső listája is írja' if d['atf'] else 'a KI23.9 végső listáján kívül'] -= 1
            for kk, (sz, M) in cellak.items():
                cellak[kk][1] = [x for x in M if x and not (kk[0].endswith('forditasok.tsv') and x[3]['regi'] == d['regi'] and x[3]['uj'] == d['uj']
                                 and (x[3]['strong'], x[3]['sorszam'], x[3]['k']) == (d['strong'], d['sorszam'], d['k']))]
    else:
        raise SystemExit('HIBA: a feloldás negyven kör után sem egyezik')
    for kk in [kk for kk, x in cellak.items() if not x[1]]:
        del cellak[kk]
    # beolvasztó-alak: cellánként hátulról előre, a k/n a köztes szövegen számolva, visszajátszással ellenőrizve
    ujak = {}
    for (t, k), (szoveg, L) in cellak.items():
        mai = szoveg
        for p, r, u, d in sorted(L, key=lambda x: -x[0]):
            h = helyek(mai, r)
            kk = h.index(p) + 1
            sorok.append([d['csoport'], t, k, 'szoveg' if 'szakaszok' in t else 'forditas_hu', '%d/%d' % (kk, len(h)), r, u,
                          OKNEV[d['csoport'][:2]], d['tanuk'], d['indok'], 'igen' if d['atf'] else '', d['hu'], sha1(szoveg)])
            mai = mai[:p] + u + mai[p + len(r):]
        assert mai == alkalmaz(szoveg, [x[:3] for x in L])
        ujak[t, k] = mai
    ir('valtozas.tsv', 'a KI23.5 írható cseréi (angol és magyar)', BEM,
       ['csoport', 'tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'ki239_atfedes', 'magyar', 'cella_hash'],
       sorok, 'nem beadható változatlanul: a proveniencia, a regi_proba és a Sefaria betű szerinti idézete a beíró gazdáé (ATADO.md)')
    for k in sorted(set(IT) - hasznalt):
        nyitott.append(list(k[:3]) + [0, k[3], k[4], 'ELÁRVULT ÍTÉLET: a mai jelöltek közt nincs ilyen sor', IT[k][0][2], IT[k][0][1]])
    ir('nyitott.tsv', 'tanúval bíró, de nem írható cserék név szerint (a tanú nélküli jelöltek: *_osszes.tsv)', BEM,
       ['csoport', 'strong', 'sorszam', 'hanyadik', 'regi', 'uj', 'ok', 'tanuk', 'indok'], nyitott)
    hatas(cellak, ujak)
    osszesit(c, nyitott)


def feloldas(cellak, IT):
    """A teljes szócikk hivatkozásai a cserék után: ami nem a célversére mozdul, annak az oka (egyszerre szócikkenként egy) vissza."""
    cel = collections.defaultdict(dict)
    for d in itt('igehely_osszes.tsv'):
        if d['csoport'] not in ('nyitott',) and d['uj_vers']:
            cel[d['strong']][int(d['hiv'])] = pv(d['uj_vers'])
    kezi = collections.defaultdict(set)
    for d in itt('nevsor_kezi.tsv'):
        kezi[d['strong']] |= {pv(x) for x in d['cel_versek'].split('|') if x}
    import igehely as IG
    B_ = B.hivatkozasok
    szov = collections.defaultdict(dict)
    for (t, k), (szoveg, L) in cellak.items():
        if t.endswith('bdb_szakaszok.tsv'):
            m = dict(x.split('=', 1) for x in k.split('|'))
            # a szórendcsere felszabadíthat egy eddig fel nem ismert hivatkozást („׳כ2Chr” → „כ׳ 2Chr”): a viszonyítás a csak szórendi alak
            szov[m['strong']][m['sorszam']] = (k, L, alkalmaz(szoveg, [x[:3] for x in L]),
                                               alkalmaz(szoveg, [x[:3] for x in L if x[3]['csoport'][:2] in ('SZ', 'BT')]))
    ki = []
    for strong, S in szov.items():
        if not any(x[3]['csoport'][:2] in ('IG', 'KI', 'KE') for _, L, _, _ in S.values() for x in L):
            continue
        H = IG.hivatkozasok(strong)
        osszes = {r['poz']: n for n, r in enumerate(B_(IG.lap(strong)[0]))}
        idx = {osszes[x['poz']]: j for j, x in enumerate(H)}
        a, b = IG.verslista(strong, {n: x[3] for n, x in S.items()}), IG.verslista(strong, {n: x[2] for n, x in S.items()})
        baj = None
        alap = IG.verslista(strong)
        if len(a) != len(alap):
            sm = difflib.SequenceMatcher(None, [x[:3] for x in alap], [x[:3] for x in a], autojunk=False)
            idx = {q.b + z: idx[q.a + z] for q in sm.get_matching_blocks() for z in range(q.size) if q.a + z in idx}
        if len(a) != len(b):        # kézi csere által felszabadított, a kézi listán álló hivatkozás
            for x in [x for x in b if x[:3] in kezi[strong] and x[:3] not in {y[:3] for y in a}][:max(0, len(b) - len(a))]:
                b.remove(x)
        if len(a) != len(b):
            baj = 'a hivatkozások száma változik'
        else:
            for m, (u, w) in enumerate(zip(a, b)):
                j = idx.get(m)
                if u[:3] != w[:3] and cel[strong].get(j) != w[:3] and w[:3] not in kezi[strong] and not (j is not None and H[j]['vers'] == w[:3]):
                    baj = 'nem igazolt hivatkozás is elmozdul (%s → %s)' % (st(u[:3]) if u[0] else u, st(w[:3]) if w[0] else w)
                    break
        if baj:
            # a szócikk utolsó könyvnév-cseréje kerül vissza, majd újramérés
            for n, (k, L, _, _) in sorted(S.items(), key=lambda x: -int(x[0])):
                i = next((i for i, x in enumerate(L) if x[3]['csoport'][:2] in ('IG', 'KI', 'KE')), None)
                if i is not None:
                    ki.append((('adat/bdb_szakaszok.tsv', k), 'az egész szócikk feloldása: ' + baj, i))
                    break
    return ki


def hatas(cellak, ujak):
    """Elavuló hash-ek, kieső hivatkozások és jelek, javítósorok, belso_fejek."""
    import szakasz_bemenet as SB
    ki = []
    fh = {}
    for d in tsv('adat/forditasok.tsv'):
        if d['szotar'] == 'BDB' and d['mezo'] == 'forditas_hu' and d['jelentes_szam'].startswith('sz'):
            fh[d['strong'], d['jelentes_szam'][2:]] = d['forras_hash']
    jav = collections.defaultdict(list)
    for d in tsv('adat/szotar_hu_javitas.tsv'):
        if d['szotar'] == 'BDB':
            jav[d['strong']].append(d)
    kivul = 0
    for (t, k), uj in ujak.items():
        regi = cellak[t, k][0]
        m = dict(x.split('=', 1) for x in k.split('|'))
        ki.append(['cella_hash', t, k, sha1(regi), sha1(uj)])
        if regi.count('[…]') != uj.count('[…]'):
            ki.append(['KIESŐ JEL', t, k, str(regi.count('[…]')), str(uj.count('[…]'))])
        if t.endswith('bdb_szakaszok.tsv'):
            d = szakaszok()[m['strong']][m['sorszam']]
            if d['belso_fejek']:
                ki.append(['belso_fejek', t, k, d['belso_fejek'], 'hossz %+d' % (len(uj) - len(regi))])
            h = fh.get((m['strong'], m['sorszam']))
            if h:
                ki.append(['forditasok.forras_hash', t, k, h, 'a szakasz új szövegéből'])
            a = [(r['konyv'], r['c'], r['v']) for r in B.hivatkozasok(regi)]
            b = [(r['konyv'], r['c'], r['v']) for r in B.hivatkozasok(uj)]
            if len(a) != len(b):
                ki.append(['HIVATKOZÁSSZÁM VÁLTOZIK', t, k, str(len(a)), str(len(b))])
            for x, y in zip(a, b):
                if x != y and x[0] and y[0]:
                    ki.append(['kieső → új hivatkozás (szakaszon belüli feloldás)', t, k, st(x), st(y)])
        else:
            for j in jav.get(m['strong'], []):
                if j['hibas_alak'] in regi and j['hibas_alak'] not in uj:
                    ki.append(['elavuló javítósor (szotar_hu_javitas)', t, k, j['hibas_alak'], j['javitott_alak']])
    ir('hatas.tsv', 'a változáslista mellékhatásai', BEM + ['adat/szotar_hu_javitas.tsv'], ['fajta', 'tabla', 'kulcs', 'regi', 'uj'], ki)
    print('   ', *C(x[0] for x in ki).most_common(), sep='\n    ')


def osszesit(c, nyitott):
    fej = ['csoport', 'leiras', 'irhato', 'ebbol_ki239_listan', 'magyar_par', 'magyar_mar_jo', 'nincs_magyar', 'nyitott']
    ki = []
    for g in NEV:
        ossz = sum(n for k, n in c.items() if k[0] == g and k[1] == 'írható' and not k[2].startswith('a KI23.9'))
        ny = sum(n for k, n in c.items() if k[0] == g and k[1] == 'nyitott')
        if ossz + ny == 0:
            continue
        ki.append([g, NEV[g], ossz, c[g, 'írható', 'a KI23.9 végső listája is írja'], c[g, 'írható', 'par'], c[g, 'írható', 'mar_jo'],
                   c[g, 'írható', 'nincs_magyar'] + c[g, 'írható', 'kisero'], ny])
    ir('osszesito.tsv', 'csoportonkénti számok', BEM, fej, ki)
    for x in ki:
        print('   ', *x)
    print('   ', *C((x[0], re.sub(r'\(.*|: .*', '', x[6]) if not x[6].startswith('a magyar') else x[6][:60]) for x in nyitott)
          .most_common(40), sep='\n    ')


if __name__ == '__main__':
    print('változáslista')
    futtat()
