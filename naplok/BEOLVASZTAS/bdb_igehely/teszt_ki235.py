"""teszt_ki235.py — a KI23.5 javítókör állító ellenőrzései a kész listákon (F241; írás nélkül).

  python naplok/BEOLVASZTAS/bdb_igehely/teszt_ki235.py [MAPPA]      (a `futtat.py`/`csere_ir.py` után)

`MAPPA`: a vizsgált listák mappája (alapból ez a mappa; más mappával egy korábbi állapot mérhető ugyanezzel a mércével).
A tételek az `ELLENOR_KI23_5.md` jelentés pontjai; minden tétel külön OK / BUKIK sort ad; bukásnál a kilépési kód 1."""
import collections
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

import kozos
kozos.beiras_elotti()
from kozos import ITT, SEF_MAPPA, atir, helyek, itt, kan_helyek, magyar, nfd, pv, st, szakaszok, tsv
sys.path.insert(0, ITT)
import csonk  # noqa: E402
import ellentmondas as EM  # noqa: E402
import kihagyas  # noqa: E402

MAPPA = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else ITT
EN, HU = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'


def lista(nev):
    return tsv(os.path.join(MAPPA, nev))


L = lista('csere/ki23_5.tsv')
NY = lista('nyitott.tsv')


def cellak():
    """A lista alkalmazása a táblákra → ({cella: (eredeti, [(hely az eredetiben, régi, új, sor)])}, {cella: végső})."""
    eredeti = {(EN, 'strong=%s|sorszam=%s' % (s, n)): d['szoveg'] for s, sz in szakaszok().items() for n, d in sz.items()}
    eredeti.update({(HU, k): t for s, M in magyar().items() for k, _, t in M})
    mai, sorok = {}, collections.defaultdict(list)
    for r in L:
        ck = (r['tabla'], r['kulcs'])
        t = mai.get(ck, eredeti[ck])
        p = helyek(t, r['regi'])[int(r['elofordulas'].split('/')[0]) - 1]
        mai[ck] = t[:p] + r['uj'] + t[p + len(r['regi']):]
        sorok[ck].append((p, r['regi'], r['uj'], r))
    # cellánként hátulról előre: a hely a köztes szövegen az eredeti hely
    return {ck: (eredeti[ck], S) for ck, S in sorok.items()}, mai


C, VEGSO = cellak()


def vegso(strong, sorszam, nyelv='en'):
    if nyelv == 'en':
        ck = (EN, 'strong=%s|sorszam=%s' % (strong, sorszam))
        return VEGSO.get(ck, szakaszok()[strong][sorszam]['szoveg'])
    k = next(k for k, j, _ in magyar()[strong] if j == 'sz%s' % sorszam or j == 'teljes' and len(magyar()[strong]) == 1)
    return VEGSO.get((HU, k), dict((x[0], x[2]) for x in magyar()[strong])[k])


def sorai(strong, sorszam=None):
    return [r for r in L if ('strong=%s|' % strong) in r['kulcs'] and (sorszam is None or r['kulcs'].endswith(
        'sorszam=%s' % sorszam) or r['kulcs'].endswith('jelentes_szam=sz%s|mezo=forditas_hu' % sorszam))]


def a_konyvnev_csonk():
    baj = csonk.maradek(C)
    assert not baj, '%d csonk, pl. %s' % (len(baj), [(c[1][:30], x) for c, x in baj[:3]])


def b_nyitott():
    arva = [r for r in NY if r['ok'].startswith('ELÁRVULT')]
    assert not arva, '%d „ELÁRVULT” sor' % len(arva)
    bent = []
    for r in NY:
        ck = (EN, 'strong=%s|sorszam=%s' % (r['strong'], r['sorszam']))
        if ck not in C:
            continue
        eredeti, S = C[ck]
        h = helyek(eredeti, r['regi'])
        irt = {p for p, regi, uj, _ in S if (regi, uj) == (r['regi'], r['uj'])}
        k = int(r['hanyadik'])
        # a nyitott sor saját előfordulása (sorszám nélküli sornál: minden előfordulás) íródik a listából
        if h and (k and len(h) >= k and h[k - 1] in irt or not k and set(h) <= irt):
            bent.append((r['strong'], r['sorszam'], r['regi']))
    assert not bent, 'a listában lévő csere nyitottként is áll: %s' % bent[:5]
    van = {(r['strong'], r['sorszam']) for r in NY}
    kell = [('H4671', '2'), ('H8382', '4'), ('H3190', '12'), ('H6213', '15'), ('H1931', '13'), ('H4758', '5'), ('H8313', '5'),
            ('H6471', '8'), ('H0113', '3'), ('H3176', '4'), ('H6285', '2')] + [tuple(x.split('/')) for x in (
                'H1144/3 H1875/4 H1908/7 H1961/11 H2086/2 H2851/2 H3063/11 H3588/20 H3947/12 H4046/5 H4679/2 H4829/2 H4940/7 '
                'H5594/3 H5930/3 H6327/3 H7184/2 H8179/3 H8487/3').split()]
    hiany = [x for x in kell if x not in van]
    assert not hiany, 'hiányzó név szerinti hely: %s' % hiany
    assert sum((r['strong'], r['sorszam']) == ('H1144', '3') for r in NY) >= 2, 'H1144/3: két hely kell'
    ures = [(r['strong'], r['sorszam'], r['regi']) for r in NY if r.get('tabla', '-') == '-'
            and r['sorszam'] in szakaszok().get(r['strong'], {}) and kan_helyek(szakaszok()[r['strong']][r['sorszam']]['szoveg'], r['regi'])]
    assert not ures, 'kitöltetlen tabla/nyelv/cella_hash: %s' % ures[:5]
    hianyos = [r['strong'] for r in NY if not r.get('cella_hash') or not r['ok']]
    assert not hianyos, 'üres oszlop: %s' % hianyos[:5]


def c_uj_cserek():
    for s, n, kell, nem in (('H1870', '6', '40:24; 40:24', '43:24'), ('H1624', '7', '14:10', '14:19')):
        for ny in ('en', 'hu'):
            t = vegso(s, n, ny)
            assert kell in t and nem not in t, '%s/%s %s: nem %s' % (s, n, ny, kell)
    assert 'Ezek 3:8 brow' in vegso('H4696', '2') and 'Ez 3:8 homlok' in vegso('H4696', '2', 'hu'), 'H4696/2'
    assert 'Amos 5:20 +' in vegso('H5051', '2') and 'Ámós 5:20 +' in vegso('H5051', '2', 'hu'), 'H5051/2'


def d_magyar_par():
    assert [x[1] for x in kan_helyek('a שׂ b', '\ufb2b')] == ['שׂ'], 'kanonikus keresés'
    assert atir('שׂם א', '\ufb2bם א', 'א \ufb2bם') == 'א שׂם', 'a csere a cella bájtjaival'
    jel = ('\ufb2a', '\ufb2b', '\ufb2c', '\ufb2d', '\u05c1', '\u05c2')
    kevert = [(r['kulcs'][:40], r['regi']) for r in L if r['tabla'] == HU and r['ok'] == 'szorend'
              and [r['regi'].count(j) for j in jel] != [r['uj'].count(j) for j in jel]]
    assert not kevert, 'a magyar cella alakja keveredik: %s' % kevert[:3]
    hamis = []
    for r in NY:
        if 'magyar pár nem található' in r['ok']:
            M = magyar().get(r['strong'], [])
            sajat = [x for x in M if x[1] == 'sz' + r['sorszam']] or M
            if any(kan_helyek(t, r['regi']) for _, _, t in sajat):
                hamis.append((r['strong'], r['sorszam']))
    assert not hamis, '%d „nem található”, pedig a magyar cellában kanonikusan áll: %s' % (len(hamis), hamis[:5])


def e_tanuidezet():
    assert not [r for r in sorai('H4735', '4') if 'רֹעֵי' in r['regi']], 'H4735/4 (רעי) a listában van'
    for s, n, q in (('H7704', '19', 'Mi 2:2, 4'), ('H4803', '7', 'only Ez 21: v 14'), ('H4803', '7', 'v 16 (del. Co)'),
                    ('H2091', '8', '1 Ch 28. 29 (David'), ('H2574', '2', 'so also Ez 47, 48:')):
        assert any(('::igazol::%s' % q) in r['tanuk'] for r in sorai(s, n)), '%s/%s: nincs „%s” idézet' % (s, n, q)


def f_regi_proba():
    R = [r for r in sorai('H8609', '3') if r['ok'] == 'szorend']
    assert R and all(r['regi_proba'].startswith('nem_eldontheto::Préd 3:7::') and '::kezi:' in r['regi_proba'] for r in R), \
        'H8609/3: %s' % [r['regi_proba'][:60] for r in R]
    import csere_ir as CI
    baj, memo = [], {}
    for r in L:
        if r['tabla'] != EN or not r['regi_proba'].endswith('::gepi'):
            continue
        k = dict(x.split('=', 1) for x in r['kulcs'].split('|'))
        ck = (k['strong'], k['sorszam'])
        if ck not in memo:
            memo[ck] = {CI.kar(st(v)) for v in CI.vegso_versek(ck[0], ck[1], VEGSO[EN, r['kulcs']])}
        rossz = set(r['regi_proba'].split('::')[1].split('; ')) & memo[ck]
        if rossz:
            baj.append((ck, sorted(rossz)))
    assert not baj, '%d próba a javítás előtti hivatkozáson: %s' % (len(baj), baj[:4])


def g_h3051():
    R = [r for r in sorai('H3051', '16') if r['regi'] in ('Ezra 5:28', 'Ezsd 5:28', ' 5:14; be given', ' 5:14; átadatik')]
    assert len(R) == 4, len(R)
    assert all('SEFARIA_BDB::' in r['tanuk'] and '@' not in r['tanuk'] for r in R), 'nem két tanús'
    n = len(lista('egyenkent_atnezett.tsv'))
    assert n == 136, 'a zárt lista %d soros' % n


def h_meres():
    with open(os.path.join(MAPPA, 'MERES.md'), encoding='utf-8') as f:
        t = f.read()
    assert '15/17' in t and '48/50' in t and '49/50' in t, 'a 6. tétel két mondata hiányzik'


def j_minosegor_ok():
    R = {(r['kulcs'].split('|')[0], r.get('elveszett_vers')) for r in lista('kieg_m1.tsv') if r.get('indok', '').strip()
         and r['fajl'] == 'adat/bdb_vers_jelentes.tsv'}
    assert {('H4803', 'Ezsd 9:3'), ('H5262', '4Móz 28:24')} <= R, 'nincs naplózott ok (kieg_m1.tsv): %s' % R


# ---------------------------------------------------------------- a vakfolt vak olvasása
_HIV = re.compile(r'(?:(?<![A-Za-z\u00c0-\u024f])([1-5]?[A-Z\u00c0-\u0170][a-z\u00e0-\u0171]+)\.? )?(?<![\d:])(\d+)(?::(\d+))?(?!\d|st|nd|rd|th)')


def parok(t, csak_konyv=False):
    """A szöveg számai fejezet:vers párrá feloldva (a fejezet a megelőző „c:v”-ből öröklődik)."""
    ki, fej = collections.Counter(), ''
    for m in _HIV.finditer(t):
        if m.group(3):
            fej = m.group(2)
            ki['%s:%s' % (fej, m.group(3))] += 1
        else:
            ki['%s:%s' % (fej, m.group(2))] += 1
    return ki


def _versek(t):
    ki = collections.Counter()
    for x, db in parok(t).items():
        ki[x.split(':')[1]] += db
    return ki


def _valtozas(regi, uj):
    """(a hivatkozások, amelyeket a javaslat hozzátesz; amelyeket elvesz; a beszúrt könyvnevek száma)"""
    a, b = parok(regi), parok(uj)
    konyv = sum(1 for m in _HIV.finditer(uj) if m.group(1)) - sum(1 for m in _HIV.finditer(regi) if m.group(1))
    return b - a, a - b, max(0, konyv)


def _sorsok():
    """A vak olvasás tételei az olvasók válaszaiból (nem a `vakfolt_csere.tsv`-ből): [(azon, sors, strong, sorszám, régi, új)];
    sors: kell | kontroll | nyitott | elvetve. A harmadik olvasó alakja váltja a két olvasóét (`vakfolt_itelet.tsv`)."""
    kulcs = {d['azon']: d for d in itt('vak/kulcs_vakfolt.tsv')}
    V = {d['azon']: d for d in itt('vak/valasz_vakfolt_1.tsv')}
    V.update({d['azon']: d for d in itt('vak/valasz_vakfolt_2.tsv')})
    J = {d['azon']: d for d in itt('vakfolt_itelet.tsv')}
    KQ = {d['azon']: d for d in itt('vak/kerdes_vakfolt_kezi.tsv')}
    assert kulcs and J and KQ, 'hiányzó olvasói tábla'
    for a, d in kulcs.items():
        sors = J[a]['sors']
        if d['fajta'] == 'kontroll':
            yield a, 'kontroll', d['strong'], d['sorszam'], d['regi'], d['uj']
        elif sors == 'kézi alak':
            continue
        elif V[a]['itelet'] == 'igazolt':
            assert sors in ('bekerül', 'már javítva'), '%s: igazolt, de %s' % (a, sors)
            yield a, 'kell', d['strong'], d['sorszam'], d['regi'], d['uj']
        else:
            yield a, J[a]['sors'], d['strong'], d['sorszam'], d['regi'], d['uj']
    for d in itt('vak/valasz_vakfolt_kezi.tsv'):
        q = KQ[d['azon']]
        sors = 'nyitott' if d['itelet'] == 'nem_eldontheto' else 'kell'
        yield d['azon'], sors, q['strong'], q['szakasz'], q['regi'], q['uj'] if sors == 'nyitott' else d['pontos_uj']


def k_vakfolt_igazolt_benne():
    """Minden igazolt tétel a listában: az új hivatkozás a csere utáni szakaszban több, a régi kevesebb, angolul és magyarul."""
    import igehely as IG
    baj = []
    for a, sors, s, n, regi, uj in _sorsok():
        if sors != 'kell':
            continue
        hozza, elvesz, _ = _valtozas(regi, uj)
        eredeti = szakaszok()[s][n]['szoveg']
        veg = vegso(s, n)
        # fejezet nélküli javaslatnál („, 11” → „, 15”) csak a versszám vethető össze (a fejezet a szakaszból öröklődik)
        fejezetes = ':' in regi and ':' in uj          # „12; 29:12, 17” → „12, 17”: az új alakban nincs fejezet
        kulcs = (lambda t: parok(t)) if fejezetes else (lambda t: _versek(t))
        hozza, elvesz = (hozza, elvesz) if fejezetes else (_versek(uj) - _versek(regi), _versek(regi) - _versek(uj))
        jo = not (hozza - kulcs(veg)) and all(kulcs(veg)[x] < kulcs(eredeti)[x] for x in elvesz)
        # ha a javaslat kiírja a könyvet, a felismerő a csere utáni szakaszban azt a könyvet olvassa
        for m in _HIV.finditer(uj):
            if m.group(1) and m.group(3) and m.group(1) in csonk.KONYV and '%s:%s' % m.group(2, 3) in hozza:
                k_ = csonk.KONYV[m.group(1)]
                v = ({'Ám': 'Ámós', 'Sir': 'JSir'}.get(k_, k_), int(m.group(2)), int(m.group(3)))
                jo = jo and v in {x[:3] for x in IG.verslista(s, {n: veg})}
        # magyar pár: a szakasz `sz<n>` cellájában, ennek híján az összefüggő fordításban
        m = [x for x in magyar().get(s, []) if x[1] == 'sz%s' % n] or \
            [x for x in magyar().get(s, []) if x[1] == 'teljes' and not any(y[1].startswith('sz') for y in magyar()[s])]
        if m:
            jo = jo and (HU, m[0][0]) in VEGSO and not (hozza - kulcs(VEGSO[HU, m[0][0]]))
        if not jo:
            baj.append('%s %s/%s „%s”' % (a, s, n, regi))
    assert not baj, '%d igazolt tétel nincs (teljesen) a listában: %s' % (len(baj), baj[:5])


def l_vakfolt_elvetett_nincs_benne():
    """Sem kontroll, sem elutasított (a mai jó), sem nyitott javaslat nincs a listában."""
    baj, db = [], collections.Counter()
    for a, sors, s, n, regi, uj in _sorsok():
        if sors == 'kell':
            continue
        db[sors] += 1
        hozza, elvesz, _ = _valtozas(regi, uj)
        for r in sorai(s, n):
            if r['tabla'] != EN:
                continue
            h, e, _k = _valtozas(r['regi'], r['uj'])
            if hozza and elvesz and not (hozza - h) and not (elvesz - e):
                baj.append('%s (%s) %s/%s „%s” → „%s”' % (a, sors, s, n, regi, uj))
    assert db['kontroll'] == 14 and db['elvetve'] and db['nyitott'], db
    assert not baj, '%d nem igazolt javaslat a listában: %s' % (len(baj), baj[:5])
    ny = {(r['strong'], r['sorszam'], r['regi']) for r in NY}
    el = [(d['strong'], d['sorszam'], d['regi']) for d in itt('vakfolt_itelet.tsv') if d['sors'] == 'elvetve']
    assert ('H4480', '21', '28:18') in el and not set(el) & ny, 'elvetett hely nyitottként áll: %s' % (set(el) & ny)
    hiany = [(d['strong'], d['sorszam'], d['regi']) for d in itt('vakfolt_jelolt.tsv')
             if (d['strong'], d['sorszam'], d['regi']) not in ny]
    hiany += [(d['strong'], d['sorszam'], d['regi']) for d in itt('igehely_kiesett.tsv') if d['ok'] == 'szamozasi_elteres'
              and d['csereben_javitva'] != 'igen' and (d['strong'], d['sorszam'], d['regi']) not in ny]
    assert not hiany, '%d nyitott jelölt nincs a nyitott.tsv-ben: %s' % (len(hiany), hiany[:5])


def m_konyvnev_es_tartomany():
    """Nincs kettőzött könyvnév, és nincs hamis tartomány: a csere után álló új „a-b” növekvő, és a Sefaria is tartományt vagy
    szomszédos számokat ír."""
    ket = re.compile(r'(?<![\w])([1-5]?[A-Z\u00c0-\u0170][a-z\u00e0-\u0171]+)\.? \1\.? ?(?=\d)')
    tart = re.compile(r'(?<![\d:])(?:(\d+):)?(\d+)-(\d+)(?![\d:])')
    baj = []
    for ck, (eredeti, S) in C.items():
        veg = VEGSO[ck]
        if len(ket.findall(veg)) > len(ket.findall(eredeti)):
            baj.append(('kettőzött könyvnév', ck[1], ket.findall(veg)))
        uj_t = collections.Counter(m.groups()[1:] for m in tart.finditer(veg)) - collections.Counter(
            m.groups()[1:] for m in tart.finditer(eredeti))
        for a, b in uj_t:
            fajlok = {f for x in S for f in re.findall(r'SEFARIA_BDB::([0-9a-f]+\.json)', x[3]['tanuk'])}
            szov = ''
            for f in fajlok:
                with open(os.path.join(SEF_MAPPA, f), encoding='utf-8') as g:
                    szov += re.sub('<[^>]*>', '', g.read())
            if not (int(a) < int(b) and re.search(r'(?<!\d)%s\s?(?:[-–—]|\\u2013|,\s?)\s?%s(?!\d)' % (a, b), szov)):
                baj.append(('tartomány', ck[1], '%s-%s' % (a, b)))
    assert not baj, '%d: %s' % (len(baj), baj[:5])


def n_kihagyasjel():
    """Egyetlen csere sem veszít kihagyásjelet, a cellák jelszáma sem változik; a jel a Sefaria vagy a kézi sor helyén áll."""
    minta = dict(kulcs='-', regi='\u0597\u0597\u0597 אֶל הִנְנִי', uj='הִנְנִי אֶל')
    assert kihagyas.elveszett([minta]) and not kihagyas.elveszett([dict(minta, uj='הִנְנִי אֶל \u0597\u0597\u0597')]), 'a mérce nem jelez'
    baj = kihagyas.elveszett(L)
    assert not baj, '%d csere kihagyásjelet veszít: %s' % (len(baj), baj[:4])
    cella = [ck[1] for ck, (t, _S) in C.items() if sorted(kihagyas.jelek(t)) != sorted(kihagyas.jelek(VEGSO[ck]))]
    assert not cella, 'a cella jelszáma változik: %s' % cella[:4]
    H = {(x['tabla'], x['kulcs'], x['regi'], x['uj']) for x in lista('kihagyas_hely.tsv')}
    assert len(H) >= 112, 'a kihagyásjeles cserék száma: %d' % len(H)
    van = {(r['tabla'], r['kulcs'], r['regi'], r['uj']) for r in L}
    assert H <= van, 'kihagyásjeles hely nincs a listában: %s' % sorted(H - van)[:3]
    for s, n, kell in (('H0413', '7', 'הִנְנִי אֶל ֗֗֗'), ('H3956', '5', 'ל׳ ֗֗֗ תְּמַהֵר לְדַבֵּר'), ('H7453', '4', 'אִישׁ ֗֗֗ רֵעֵהוּ'),
                       ('H0518', '7', 'אִם ֗֗֗ עֲשִׂיתֶם')):
        for ny in ('en', 'hu'):
            if ny == 'en' or len(magyar()[s]) == 1:
                assert nfd(kell) in nfd(vegso(s, n, ny)), '%s/%s %s: nem „%s”' % (s, n, ny, kell)


def o_regi_proba_merve():
    """A nem héber cserék régi alakja mért (a mérési tábla `hibas` sorára mutat) vagy egyenként ítélt; puszta állítás nincs."""
    import csere_ir as CI
    M = collections.defaultdict(list)
    for x in lista('regi_proba_meres.tsv'):
        M[x['sorkulcs']].append(x)
    baj, db = [], collections.Counter()
    for r in L:
        if 'nem_keresheto' not in r['regi_proba']:
            continue
        m = re.fullmatch(r'hibas::[^:].*::nem_keresheto: merve: naplok/BEOLVASZTAS/bdb_igehely/regi_proba_meres\.tsv#([0-9a-f]{16})',
                         r['regi_proba'])
        if m:
            x = M.get(m.group(1), [])
            db['mért'] += 1
            if len(x) != 1 or m.group(1) != CI.sorkulcs(r) or x[0]['eredmeny'] != 'hibas' or not x[0]['mit_mert'] \
                    or any(x[0][o] != r[o] for o in ('tabla', 'kulcs', 'mezo', 'regi', 'uj')):
                baj.append((r['kulcs'], r['regi']))
        elif re.match(r'nem_eldontheto::.+::nem_keresheto: .+::kezi: [^|]+\| \d{4}-\d\d-\d\d \| .{20,}', r['regi_proba']):
            db['kézi'] += 1
        else:
            baj.append((r['kulcs'], r['regi_proba'][:80]))
    assert not baj, '%d nem mért próba: %s' % (len(baj), baj[:4])
    assert db['mért'] > 2000, db
    ki = {(x['strong'], x['sorszam']) for x in lista('csere/kimaradt.tsv') if 'nem mérhető' in x['ok']}
    assert ki and ki <= {(x['strong'], x['sorszam']) for x in NY}, 'nem mérhető sor nincs a nyitott listán: %s' % ki


def p_nyitott_oka():
    """A nyitott sor oka mondat, nem a szkript belső üzenete, és a régi alak a mai vagy a csere utáni cellában áll."""
    gepi = [(r['strong'], r['ok']) for r in NY if re.search(
        r'ELÁRVULT|nem található|KeyError|jelöltek közt nincs|külön körben|után új$|^nincs egyenkénti|^nem egyesíthető', r['ok'])]
    assert not gepi, '%d gépi szöveg az ok helyén: %s' % (len(gepi), gepi[:4])
    baj = []
    for r in NY:
        if r['sorszam'].endswith('/forditas_hu'):
            t = [t for _, j, t in magyar()[r['strong']] if j == r['sorszam'].split('/')[0]]
        else:
            t = [vegso(r['strong'], r['sorszam'])]
        if not any(kan_helyek(x, r['regi']) for x in t):
            baj.append((r['strong'], r['sorszam'], r['regi']))
    assert not baj, '%d nyitott sor régi alakja nem áll a csere utáni cellában: %s' % (len(baj), baj[:6])


def q_betuhiba():
    """A tíz korábbi, két tanúval igazolt betűhiba a csere után egyik nyelvben sem áll."""
    for s, n, kell, nem in (('H7451', '14', 'אִישׁ רע', 'אושׁ'), ('H0113', '3', 'אֲדוֺן כָּל־הָאָרֶץ', 'אֲרוֺן'),
                            ('H3068', '21', 'יהוה שׁלום', 'שׁלים'), ('H1288', '8', 'מברכיך ברוך', 'מברכך'),
                            ('H1984', '23', 'הַמִּתְהַלֲלִים בָּאֱלִילִים', 'בָּאֱלִלִים'), ('H4672', '5', 'אָז הָיִיתִי', 'הָיִתִי'),
                            ('H7965', '6', 'ולשׁלומים לְמוֺקֵשׁ', 'לְמקֵשׁ'), ('H8138', '7', 'קוּמִי נָא וְהִשְׁתַּנִּית', 'קוּמִי וְהִשְׁתַּנִּית'),
                            ('H0413', '14', 'וַיַּמְלִכֵהוּ אֶל ֗֗֗ וְאֶל ֗֗֗ וְאֶל ֗֗֗ וְעַל ֗֗֗ וְעַל ֗֗֗ וְעַל', 'וְ֗֗֗אֶל'),
                            ('H1980', '21', 'הֹלֵךְ ֗֗֗ הָלוֺךְ וִיְקַלֵּל', 'הָ֗֗֗לוֺךְ')):
        M = [x for x in magyar()[s] if x[1] == 'sz' + n] or [x for x in magyar()[s] if x[1] == 'teljes']
        for ny, t in (('en', vegso(s, n)), ('hu', VEGSO.get((HU, M[0][0]), M[0][2]))):
            assert kan_helyek(t, kell) and not kan_helyek(t, nem), '%s/%s %s: nem „%s”' % (s, n, ny, kell)


def r_zart_igehely_par():
    """A `BDB_VERS_IGEHELY_HU` minden sora a zárt listán „igazolt”, és az angol párja ugyanazt a hivatkozást cseréli."""
    import csere_ir as CI
    E = {tuple(r[o] for o in ('tabla', 'kulcs', 'mezo', 'regi', 'uj', 'itelet')) for r in lista('egyenkent_atnezett.tsv')}
    EN_ = {(r['kulcs'], r['elofordulas'], CI.MP.par_hash(r['regi'], r['uj'])): r for r in L if r['tabla'] == EN}
    S, baj = [r for r in L if 'BDB_VERS_IGEHELY_HU@' in r['tanuk']], []
    for r in S:
        m = re.search(r' \| par=(.+)#(\d+/\d+)#([0-9a-f]{12})', r['indok'])
        e = EN_.get(m.groups()) if m else None
        szam = lambda x: re.findall(r'\d+', x)
        if not e or 'BDB_VERS_IGEHELY@' not in e['tanuk'] or (szam(e['regi'])[-2:], szam(e['uj'])[-2:]) != (szam(r['regi'])[-2:], szam(r['uj'])[-2:]) \
                or any(tuple(x[o] for o in ('tabla', 'kulcs', 'mezo', 'regi', 'uj')) + ('igazolt',) not in E for x in (r, e)):
            baj.append((r['kulcs'], r['regi'], r['uj'], e and (e['regi'], e['uj'])))
    assert len(S) == 54 and not baj, (len(S), baj[:5])


def s_ellentmondo_csak_marad():
    """A kész listán az `ellentmondas.merd()` csak a `kizart_kezi.tsv` `marad` sorain mond ellentmondást (kb. 40 s)."""
    minta = EM.itel('H8178', 'עַל נָשַׁמּוּ', 'נָשַׁמּוּ עַל', [('Jób 18:20', EM.karbol('Jób 18:20'))])
    assert minta and minta['itelet'] == 'ellentmond', 'a mérce nem jelez: %s' % minta
    marad = {(x['strong'], x['regi'], x['uj']) for x in itt('kizart_kezi.tsv') if x['mod'] == 'marad'}
    van = {(EM.kulcs_adat(r['kulcs'])[0], r['regi'], r['uj']) for r, e, _f, _p in EM.merd()[0] if e['itelet'] == 'ellentmond'}
    assert van == marad, 'ellentmond, de nem `marad`: %s; `marad`, de nem ellentmond: %s' % (sorted(van - marad)[:4], sorted(marad - van))


def t_nincs_tapadt_jel():
    assert kihagyas.tapad('לִהְיוֺת\u0597\u0597\u0597 שׂרֵר') and not kihagyas.tapad('לִהְיוֺת \u0597\u0597\u0597 שׂרֵר'), 'a mérce nem jelez'
    baj = [(r['kulcs'], r['uj']) for r in L if kihagyas.tapad(r['uj'])]
    assert not baj, '%d tapadt kihagyásjel: %s' % (len(baj), baj[:4])


def _kizart_baj(lista_, nyitott):
    """A kizárt helyek, amelyek a listán állnak, vagy nincsenek névvel a nyitottak közt."""
    kezi = itt('kizart_kezi.tsv')
    marad = {(x['strong'], x['regi'], x['uj']) for x in kezi if x['mod'] == 'marad'}
    K = [(x['strong'], x['szakasz'], x['nyelv'], x['regi'], x['uj'], 'ellentmondó tanúvers') for x in itt('ellentmondas.tsv')
         if (x['strong'], x['regi'], x['uj']) not in marad]
    for x in kezi:
        if x['mod'] == 'kiesik':
            K += [(x['strong'], x['szakasz'], 'angol', x['regi'], x['uj'], x['ok']),
                  (x['strong'], x['szakasz'], 'magyar', x['regi'].split()[-1], x['uj'].split()[-1], x['ok'])]
    van = {(r['tabla'] == HU,) + EM.kulcs_adat(r['kulcs']) + (r['regi'], r['uj']) for r in lista_}
    ny = [(r['strong'], r['sorszam'], r['ok']) for r in nyitott]
    baj = [('a listán', s, n, ny_) for s, n, ny_, r, u, _o in K if (ny_ == 'magyar', s, n, r, u) in van]
    baj += [('nincs nyitottként', s, n) for s, n, ny_, _r, _u, ok in K
            if ny_ == 'angol' and not any(a == s and b == n and o.startswith(ok) for a, b, o in ny)]
    return baj


def u_kizart_helyek():
    minta = dict(tabla=EN, kulcs='strong=H5057|sorszam=6', regi='1Chr 12:27', uj='1Chr 12:28')
    assert ('a listán', 'H5057', '6', 'angol') in _kizart_baj([minta], NY) and _kizart_baj([], []), 'a mérce nem jelez'
    baj = _kizart_baj(L, NY)
    assert not baj, '%d: %s' % (len(baj), baj[:5])


TETELEK = (a_konyvnev_csonk, b_nyitott, c_uj_cserek, d_magyar_par, e_tanuidezet, f_regi_proba, g_h3051, h_meres, j_minosegor_ok,
           k_vakfolt_igazolt_benne, l_vakfolt_elvetett_nincs_benne, m_konyvnev_es_tartomany, n_kihagyasjel, o_regi_proba_merve,
           p_nyitott_oka, q_betuhiba, r_zart_igehely_par,
           s_ellentmondo_csak_marad, t_nincs_tapadt_jel, u_kizart_helyek)

if __name__ == '__main__':
    bukott = 0
    for f in TETELEK:
        try:
            f()
            print('OK    %s' % f.__name__)
        except (AssertionError, KeyError, StopIteration, IndexError, OSError) as e:
            bukott += 1
            print('BUKIK %s: %s: %s' % (f.__name__, type(e).__name__, str(e)[:400]))
    print('%d tétel, %d bukott | %s' % (len(TETELEK), bukott, MAPPA))
    sys.exit(1 if bukott else 0)
