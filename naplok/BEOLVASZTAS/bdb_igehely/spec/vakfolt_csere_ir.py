"""vakfolt_csere_ir.py — a vakfolt vak olvasásának `vakfolt_csere.tsv` és `vakfolt_itelet.tsv` adatfájlja (egyszeri, F241 KI23.5).

  python naplok/BEOLVASZTAS/bdb_igehely/spec/vakfolt_csere_ir.py       (a csere-lista vakfolt-sorai NÉLKÜLI valtozas.tsv mellett)

Bemenet: a két olvasó (vak/valasz_vakfolt_1, _2), a harmadik olvasó (vak/valasz_vakfolt_kezi) és a kérdéseik, az olvasóknak adott
jelöltlista (vak/vakfolt_jelolt_olvasott.tsv), a pirosak/vakfolt.tsv; a gépen nem levezethető helyek a `vakfolt_pot.tsv`-ben
(kézzel írt adat: kihagyás, magyar pár, további szomszédhibák). Igehely nincs a kódban. Táblát nem ír."""
import collections
import difflib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kozos import ITT, atir, betu, helyek, ir, itt, kan_helyek, macula, pv, snum, st, strongok, szakaszok  # noqa: E402
import csere_ir as C  # noqa: E402
import igehely as IG  # noqa: E402
import valtozas as V  # noqa: E402

BEM = ['adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv']
ANGOL_HU = {}
for _k, _e in IG.KONYV_EN.items():
    ANGOL_HU[_e] = _k
TOK = re.compile(r'[1-4]?[A-Za-z]+\.?(?= ?\d)|\d+:\d+|\d+|[A-Za-z]+|\s+|.', re.S)


def tokenek(t):
    return [(m.group(), m.start(), m.end()) for m in TOK.finditer(t)]


def reszek(regi, uj):
    """[(a régi szeg kezdete, vége, új szeg)] — a két alak eltérő részei, teljes igehely-jelekre kibővítve."""
    a, b = tokenek(regi), tokenek(uj)
    ops = [list(o) for o in difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in b], autojunk=False).get_opcodes()]
    cs = []
    for tag, i1, i2, j1, j2 in ops:
        if tag == 'equal':
            continue
        if cs and i1 - cs[-1][1] <= 3:
            cs[-1][1], cs[-1][3] = i2, j2
        else:
            cs.append([i1, i2, j1, j2])
    ki = []
    for i1, i2, j1, j2 in cs:
        # addig bővül, amíg a régi szegben áll szám (beszúrásnál a következő számig)
        while not any(re.match(r'\d', x[0]) for x in a[i1:i2]) and i2 < len(a) and j2 < len(b):
            i2, j2 = i2 + 1, j2 + 1
        while not any(re.match(r'\d', x[0]) for x in a[i1:i2]) and i1 > 0:
            i1, j1 = i1 - 1, j1 - 1
        p = a[i1][1] if i1 < len(a) else len(regi)
        q = a[i2 - 1][2] if i2 > i1 else p
        u = uj[b[j1][1] if j1 < len(b) else len(uj):b[j2 - 1][2] if j2 > j1 else (b[j1][1] if j1 < len(b) else len(uj))]
        if ki and p <= ki[-1][1]:
            raise SystemExit('HIBA: átfedő részek: %r → %r' % (regi, uj))
        ki.append((p, q, u))
    return ki


def magyarra(s):
    def csere(m):
        return ANGOL_HU.get(m.group(1), m.group(1)) + ' '
    return re.sub(r'\b([1-4]?[A-Za-z]+)\.? (?=\d)', csere, s)


def egeszek(t):
    # a számozott könyvnév sorszáma („2Móz”, „1Kin”) nem igehely-szám
    return [(int(m.group()), m.start(), m.end()) for m in re.finditer(r'\d+(?!\d|(?:Móz|Sám|Kir|Krón|Sam|Kin|Chr|Macc))', t)]


def magyar_reszlet(strong, sorszam, p, regi, uj):
    """→ (hu_regi, hu_uj, hiba): az angol `regi` (a `p` helyen) magyar párja a számsorozatok egymáshoz igazításával."""
    allapot, cellak = V.fo_cella(strong, sorszam)
    if allapot == 'nincs_magyar':
        return '', '', ''
    if allapot != 'par':
        return '', '', allapot
    jel = cellak[0][1]
    if jel.startswith('sz'):
        en, elt = szakaszok()[strong][sorszam]['szoveg'], 0
    else:
        en, elt = '', 0
        for n, d in szakaszok()[strong].items():
            if n == sorszam:
                elt = len(en)
            en += d['szoveg'] + '\n'
    E = egeszek(en)
    ben = [i for i, x in enumerate(E) if elt + p <= x[1] < elt + p + len(regi)]
    if not ben:
        return '', '', 'az angol szegben nincs szám'
    elott = [m for m in re.finditer(r'\d+', regi)]
    utolso = None
    for k, _j, hu in cellak:
        H = egeszek(hu)
        P = {}
        for m in difflib.SequenceMatcher(None, [x[0] for x in E], [x[0] for x in H], autojunk=False).get_matching_blocks():
            for i in range(m.size):
                P[m.a + i] = m.b + i
        if not all(i in P for i in ben) or [P[i] for i in ben] != list(range(P[ben[0]], P[ben[0]] + len(ben))):
            utolso = utolso or 'a magyar számsor nem igazítható'
            continue
        a, b = H[P[ben[0]]][1], H[P[ben[-1]]][2]
        # a régi alak elején (végén) álló, nem számjegy rész magyarul
        fej = regi[:elott[0].start()]
        farok = regi[elott[-1].end():]
        hfej = magyarra(fej + '1')[:-1]
        if fej and hu[:a].endswith(hfej):
            a -= len(hfej)
        elif fej:
            return '', '', 'a magyar környezet eltér: %r előtt %r' % (hfej, hu[max(0, a - 20):a])
        if farok:
            if not hu[b:].startswith(farok):
                return '', '', 'a magyar környezet eltér a szeg után: %r' % hu[b:b + 20]
            b += len(farok)
        hr = hu[a:b]
        ujh = magyarra(uj)
        # a könyvnév beszúrása elé: ha a magyarban már ott áll könyvnév, nem kettőzünk
        mk = re.match(r'(\S+) (?=\d)', ujh)
        elo = re.search(r'([1-5]?[^\W\d_]+) $', hu[:a])
        if mk and elo and mk.group(1) in IG.KONYV_EN and elo.group(1) in IG.KONYV_EN and not re.match(r'\S+ (?=\d)', hr):
            a -= len(elo.group(0))
            hr = hu[a:b]
        # egyediség minden cellában: balra bővítés
        def db(x):
            return max(len(kan_helyek(c[2], x)) for c in cellak)
        al = a
        while db(hu[al:b]) > 1 and al > 0:
            m = re.search(r'\S+\s*$', hu[:al])
            al = m.start() if m else 0
        return hu[al:b], hu[al:a] + ujh, ''
    return '', '', utolso or 'nincs magyar cella'


def uj_alak(strong, sorszam, regi, uj, k):
    """A pirosak-sorok Károli-nevű javaslata angol alakra: a könyvnév csak akkor íródik ki, ha a régiben áll, vagy a mai
    feloldás más könyvet ad."""
    m = re.match(r'(.*?) ?(\d+):(\d+)$', uj)
    if not m or m.group(1) not in IG.KONYV_EN:
        return uj
    konyv, c, v = m.group(1), m.group(2), m.group(3)
    en = szakaszok()[strong][sorszam]['szoveg']
    p = helyek(en, regi)[k - 1]
    rm = re.search(r'([1-4]?[A-Z][a-z]+)\.? (\d+:\d+)', regi)
    if rm:
        return regi[:rm.start()] + IG.KONYV_EN[konyv] + ' %s:%s' % (c, v) + regi[rm.end():]
    a = [x[:3] for x in IG.verslista(strong)]
    b = [x[:3] for x in IG.verslista(strong, {sorszam: en[:p] + '%s:%s' % (c, v) + en[p + len(regi):]})]
    kulon = list((collections.Counter(b) - collections.Counter(a)).elements())
    return '%s:%s' % (c, v) if (konyv, int(c), int(v)) in kulon else '%s %s:%s' % (IG.KONYV_EN[konyv], c, v)


def idezet(strong, fajlok, minta, uj):
    """A Sefaria-fájl szó szerinti részlete a javított pontnál: a `minta` («…» vagy […] a szám körül) környezete; jelölés
    nélküli mintánál (harmadik olvasó) az új alak utolsó számai körül."""
    helyek_ = []
    m = re.search(r'«(.*?)»', minta) or (list(re.finditer(r'\[([^\]]*\d[^\]]*)\]', minta)) or [None])[-1]
    if m:
        helyek_.append((minta[:m.start()], m.group(1)))
    else:
        t = re.sub(r'^[^:]{0,20}: ', '', minta).strip('…')
        szamok = re.findall(r'\d+:\d+(?:[-–, ]+\d+\b)*|\d+(?:, ?\d+)+', uj) + re.findall(r'\d+:\d+|\d+', uj)[::-1]
        for x in szamok:
            for y in re.finditer(r'(?<![\d:])' + re.escape(x) + r'(?!\d)', t):
                helyek_.append((t[:y.start()], x))
    for elotte, szam in helyek_:
        szam = re.sub(r'<[^>]*>', '', szam)
        elotte = re.sub(r'<[^>]*>?|^[^<]*">|[«»]', '', elotte)
        for hossz in (28, 18, 10, 6, 3, 0):
            q = ((elotte[-hossz:] if hossz else '') + szam).strip()
            for f in fajlok:
                if len(q) >= 4 and C.talalhato('SEFARIA_BDB', f, q):
                    return f, q
    return '', ''


def vers_szo(strong, hely, tipp):
    """A vers idézendő szava: a szócikk Strongja, ennek híján a címszó vagy a `tipp` héber szavai közül a versben álló."""
    q = V.versszo(strong, pv(hely))
    if q != '-':
        return q
    irt = [betu(w) for w in IG.HSZO.findall(tipp) if len(betu(w)) >= 2]
    for w in macula().get(pv(hely), []):
        t = ''.join(m[2] for m in w)
        for x in irt:
            if x in betu(t):
                return t
    return ''


def futtat():
    kulcs = {d['azon']: d for d in itt('vak/kulcs_vakfolt.tsv')}
    V1 = {d['azon']: d for d in itt('vak/valasz_vakfolt_1.tsv')}
    V1.update({d['azon']: d for d in itt('vak/valasz_vakfolt_2.tsv')})
    KQ = {d['azon']: d for d in itt('vak/kerdes_vakfolt_kezi.tsv')}
    KA = {d['azon']: d for d in itt('vak/valasz_vakfolt_kezi.tsv')}
    J = collections.defaultdict(list)
    for d in itt('vak/vakfolt_jelolt_olvasott.tsv'):
        J[d['strong'], d['sorszam'], d['regi']].append(d)
    PIR = {(d['strong'], d['szakasz'], d['javasolt']): d for d in itt('pirosak/vakfolt.tsv')}
    POT = {(d['azon'], d['resz']): d for d in itt('vakfolt_pot.tsv')}
    mar = [d for d in itt('valtozas.tsv') if d['csoport'] != 'KEZIV' and d['tabla'].endswith('bdb_szakaszok.tsv')]

    def span(strong, sorszam, regi, k):
        h = helyek(szakaszok()[strong][sorszam]['szoveg'], regi)
        return (h[k - 1], h[k - 1] + len(regi)) if 0 < k <= len(h) else None

    tetelek = []        # (azon, strong, sorszam, regi, uj, k, sefaria fájlok, idézet-minta, vers-tipp, forrás)
    itelet = []
    kezi_hely = collections.defaultdict(list)
    for a, q in KQ.items():
        v = KA[a]
        s, n = q['strong'], q['szakasz']
        sp = span(s, n, q['regi'], 1)
        kezi_hely[s, n].append((a, sp))
        if v['itelet'] == 'nem_eldontheto':
            itelet.append([a, 'nyitott', s, n, q['regi'], q['uj'], 'a kézi olvasó nem tudta eldönteni: ' + v['indok']])
            continue
        fajlok = [v['sefaria_fajl']] + q['sefaria_fajlok'].split(',') + C.bdb_fajlok(s)
        uj = v['pontos_uj'] if v['itelet'] == 'igazolt' else None
        tetelek.append((a, s, n, q['regi'], uj, 1, fajlok, v['sefaria_idezet'], v['vers_tanu'], 'harmadik olvasó'))
    for a, d in kulcs.items():
        v = V1[a]
        s, n = d['strong'], d['sorszam']
        if d['fajta'] == 'kontroll':
            itelet.append([a, 'kontroll', s, n, d['regi'], d['uj'], v['itelet']])
            continue
        jl = J.get((s, n, d['regi']), [])
        j = next((x for x in jl if x['uj'] == d['uj']), jl[0] if jl else None)
        pir = PIR.get((s, n, d['uj_vers']))
        k = int(j['hanyadik']) if j else 1
        if not k or not span(s, n, d['regi'], k):     # a jelöltlista nem azonosította: a szám-határos egyetlen előfordulás
            t = szakaszok()[s][n]['szoveg']
            jo = [i for i, x in enumerate(helyek(t, d['regi'])) if not re.match(r'\d', t[x + len(d['regi']):])
                  and not (re.match(r'\d', d['regi']) and re.search(r'[\d:]$', t[:x]))]
            k = jo[0] + 1 if len(jo) == 1 else 0
        sp = span(s, n, d['regi'], k)
        kezi = [x for x, y in kezi_hely[s, n] if sp and y and sp[0] < y[1] and y[0] < sp[1]]
        p = POT.get((a, '*'))
        if kezi or p:
            itelet.append([a, 'kézi alak', s, n, d['regi'], d['uj'], '%s: %s' % (', '.join(kezi) or p['azon'],
                                                                                   p['indok'] if p else 'a harmadik olvasó alakja érvényes')])
            continue
        if v['itelet'] != 'igazolt':
            sors = 'elvetve' if POT.get((a, 'elvetve')) else 'nyitott'
            itelet.append([a, sors, s, n, d['regi'], d['uj'], ('elvetve: a mai jó — ' if sors == 'elvetve' else v['itelet'] + ': ')
                           + v['indok']])
            continue
        fajlok = ([j['sefaria_fajl']] if j and j['sefaria_fajl'] else []) + C.bdb_fajlok(s)
        minta = j['sefaria_idezet'] if j else re.sub(r'^[^<]*">', '', pir['sefaria_idezet'])
        tipp = (j['vers_tanu'] if j else '') + ' ' + v['indok'] + ' ' + IG.szegmens(szakaszok()[s][n]['szoveg'],
                                                                                    sp[0] if sp else 0)
        tetelek.append((a, s, n, d['regi'], uj_alak(s, n, d['regi'], d['uj'], k), k, fajlok, minta, tipp, 'két vak olvasó'))
    for (a, resz), p in POT.items():
        if resz == 'szomszed':
            tetelek.append((a, p['strong'], p['sorszam'], p['regi'], p['uj'], int(p['hanyadik']), C.bdb_fajlok(p['strong']),
                            p['sef_idezet'], p['indok'], 'szomszédhiba, a Sefaria és a vers'))

    ki, gond = [], []
    for a, s, n, regi, uj, k, fajlok, minta, tipp, forras in tetelek:
        sp = span(s, n, regi, k)
        if sp is None:
            gond.append((a, 'a régi alak nem áll: %r %d' % (regi, k)))
            continue
        en = szakaszok()[s][n]['szoveg']
        if uj is None or (a, 'r1') in POT:    # kibővített, ill. a listán már álló résztől megnyírt alak: a pótlásfájlban, soronként
            R = []
            for (b, r_), p in sorted(POT.items()):
                if b == a and r_.startswith('r'):
                    R.append((p['regi'], p['uj'], int(p['hanyadik'])))
            reszei = [(helyek(en, r)[h - 1], r, u) for r, u, h in R]
        else:
            reszei = [(sp[0] + x, regi[x:y], u) for x, y, u in reszek(regi, uj)]
        hatas = [(p_, p_ + len(r), r, u) for p_, r, u in reszei]
        atf = [m for m in mar if (m['strong'], m['sorszam']) == (s, n) for sp2 in [span(s, n, m['regi'], 1) if False else None]]
        # a mai lista (vakfolt nélkül) már átírta-e ugyanazt a helyet
        maiak = []
        for m in mar:
            if (m['strong'], m['sorszam']) == (s, n):
                sp2 = span(s, n, m['j_regi'], int(m['hanyadik']))
                if sp2 and any(sp2[0] < y and x < sp2[1] for x, y, _, _ in hatas):
                    maiak.append(m)
        if maiak:
            ujak_ = ' '.join(u for _, _, u in reszei)
            sors = 'már javítva' if all(set(re.findall(r'\d+:\d+', m['j_uj'])) <= set(re.findall(r'\d+:\d+', ujak_))
                                       for m in maiak) else 'ütközik'
            itelet.append([a, sors, s, n, regi, uj or '', 'a lista már írja a helyet: ' + '; '.join(
                '%s %s → %s' % (m['csoport'], m['j_regi'], m['j_uj']) for m in maiak)])
            continue
        uj_en = en
        for p_, r, u in sorted(reszei, reverse=True):
            uj_en = uj_en[:p_] + u + uj_en[p_ + len(r):]
        elotte = collections.Counter(x[:3] for x in IG.verslista(s))
        utana = collections.Counter(x[:3] for x in IG.verslista(s, {n: uj_en}))
        ujak = list((utana - elotte).elements())
        irt = []
        for m in re.finditer(r'(\d+):(\d+)', ' '.join(u for _, _, u in reszei)):
            irt += [v_ for v_ in utana if v_[1:] == (int(m.group(1)), int(m.group(2))) and v_ in ujak]
        celok = list(dict.fromkeys(ujak))
        versek = [st(v_) for v_ in celok if v_[0] in IG.OT]
        tanu_h, hianyzo = [], []
        for h in versek:
            q = vers_szo(s, h, tipp + ' ' + regi)
            (tanu_h if q else hianyzo).append((h, q))
        p = POT.get((a, 'vers'))
        if p:
            tanu_h = [(h, vers_szo(s, h, p['indok'])) for h in p['regi'].split('|')] + tanu_h
            versek = list(dict.fromkeys(versek + p['regi'].split('|')))
            hianyzo = [x for x in hianyzo if x[0] not in p['regi'].split('|')]
        p = POT.get((a, 'idezet'))
        if p:
            f, q = p['sefaria_fajl'], p['sef_idezet']
            if not f:
                f = next((x for x in fajlok if C.talalhato('SEFARIA_BDB', x, q)), '')
            if not f or not C.talalhato('SEFARIA_BDB', f, q):
                f, q = '', ''
        else:
            f, q = idezet(s, fajlok, minta, uj or " ".join(u for _, _, u in reszei))
        gondok = []
        if not q:
            gondok.append('nincs Sefaria-idézet; minta: %s' % minta[-200:])
        if not tanu_h or any(not x[1] for x in tanu_h):
            gondok.append('nincs vers-tanú (%s; hiányzó %s)' % (tanu_h, hianyzo))
        elif hianyzo:
            gondok.append('új vers a szó nélkül: %s' % [x[0] for x in hianyzo])
        # magyar pár
        hu = []
        for p_, r, u in reszei:
            pk = POT.get((a, 'hu:' + r)) or POT.get((a, 'hu'))
            if pk:
                hu.append((pk['regi'], pk['uj'], ''))
            else:
                hu.append(magyar_reszlet(s, n, p_, r, u))
        if any(x[2] for x in hu):
            gondok.append('magyar: %s' % [x[2] for x in hu if x[2]])
        if gondok:
            gond.append((a, '%s sz%s %r → %r | %s' % (s, n, regi, uj, ' // '.join(gondok))))
            continue
        tanu = ' ;; '.join(['SEFARIA_BDB::%s::igazol::(ugyanazon a ponton)' % f]
                           + ['MACULA_HEBER::%s::igazol::%s' % x for x in tanu_h[:4]])
        for i, ((p_, r, u), (hr, hu_u, _)) in enumerate(zip(reszei, hu), 1):
            h = helyek(en, r)
            ki.append(['KEZIV', s, n, h.index(p_) + 1, r, u, hr, hu_u, '|'.join(versek), tanu,
                       '%s %s: %s; a versben %s' % (a, forras, regi + ' → ' + (uj or 'kibővített alak'),
                                                    ', '.join('%s %s' % x for x in tanu_h[:6])), q, a])
        itelet.append([a, 'bekerül', s, n, regi, uj or ' | '.join('%s → %s' % (r, u) for _, r, u in reszei), forras])
    for (a, resz), p in POT.items():
        if resz == 'elvetve_hely':
            itelet.append([a, 'elvetve', p['strong'], p['sorszam'], p['regi'], p['uj'], 'elvetve: a mai jó — ' + p['indok']])
    savok = collections.defaultdict(list)       # egy helyre egy csere
    for x in ki:
        h = helyek(szakaszok()[x[1]][x[2]]['szoveg'], x[4])[x[3] - 1]
        assert not any(h < q and p_ < h + len(x[4]) for p_, q in savok[x[1], x[2]]), ('átfedő vakfolt-cserék', x[:6])
        savok[x[1], x[2]].append((h, h + len(x[4])))
    for x in ki:
        assert not any('\t' in str(y) or '\n' in str(y) for y in x), x
    if not gond or '--reszleges' in sys.argv:
        ir('vakfolt_csere.tsv', 'a vakfolt két tanúval igazolt cseréi (két vak olvasó, ill. a harmadik olvasó pontos alakja)',
           BEM + [C.LISTA + '/' + f for f in ('vak/kulcs_vakfolt.tsv', 'vak/valasz_vakfolt_kezi.tsv', 'vakfolt_pot.tsv')],
           ['csoport', 'strong', 'sorszam', 'hanyadik', 'regi', 'uj', 'hu_regi', 'hu_uj', 'cel_versek', 'tanuk', 'indok', 'sef_idezet',
            'azon'], ki, 'a kezi_potlas.tsv oszlopai + `azon` (V: a két olvasó tétele, K: a harmadiké, SZ: szomszédhiba)')
        ir('vakfolt_itelet.tsv', 'a vakfolt minden olvasott tételének sorsa', BEM + [C.LISTA + '/' + f for f in ('vak/kulcs_vakfolt.tsv', 'vakfolt_pot.tsv')],
           ['azon', 'sors', 'strong', 'sorszam', 'regi', 'uj', 'indok'],
           sorted([[re.sub(r'[\t\r\n]+', ' ', str(y)) for y in x] for x in itelet]))
    for x in ki:
        print('  ', x[12], x[1], x[2], x[3], repr(x[4]), '→', repr(x[5]), '| HU', repr(x[6]), '→', repr(x[7]), '|', x[8], '|', x[11])
    print('GOND', len(gond))
    for x in gond:
        print('  !!', *x)
    print(collections.Counter(x[1] for x in itelet), 'sorok', len(ki), 'tételek', len({x[12] for x in ki}))
    for x in itelet:
        if x[1] not in ('kontroll',):
            if x[1] != 'bekerül':
                print('  ', x[0], x[1], x[2], x[3], x[4], '→', x[5], '|', x[6][:140])


if __name__ == '__main__':
    futtat()
