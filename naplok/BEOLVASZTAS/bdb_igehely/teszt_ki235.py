"""teszt_ki235.py — a KI23.5 javítókör állító ellenőrzései a kész listákon (F241; írás nélkül).

  python naplok/BEOLVASZTAS/bdb_igehely/teszt_ki235.py [MAPPA]      (a `futtat.py`/`csere_ir.py` után)

`MAPPA`: a vizsgált listák mappája (alapból ez a mappa; más mappával egy korábbi állapot mérhető ugyanezzel a mércével).
A tételek az `ELLENOR_KI23_5.md` jelentés pontjai; minden tétel külön OK / BUKIK sort ad; bukásnál a kilépési kód 1."""
import collections
import os
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from kozos import ITT, atir, helyek, itt, kan_helyek, magyar, nfd, pv, st, szakaszok, tsv
sys.path.insert(0, ITT)
import csonk  # noqa: E402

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


if __name__ == '__main__':
    bukott = 0
    for f in (a_konyvnev_csonk, b_nyitott, c_uj_cserek, d_magyar_par, e_tanuidezet, f_regi_proba, g_h3051, h_meres,
              j_minosegor_ok):
        try:
            f()
            print('OK    %s' % f.__name__)
        except (AssertionError, KeyError, StopIteration, IndexError, OSError) as e:
            bukott += 1
            print('BUKIK %s: %s: %s' % (f.__name__, type(e).__name__, str(e)[:400]))
    print('%d tétel, %d bukott | %s' % (9, bukott, MAPPA))
    sys.exit(1 if bukott else 0)
