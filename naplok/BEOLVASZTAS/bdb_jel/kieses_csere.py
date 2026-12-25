"""kieses_csere.py — a kieses_igazolt.tsv helyeiből a beolvasztó „[…]” cseréi (DT-F241kibdca; F241 KI23.7).

  python kieses_csere.py --gyoker <állapot> [--ki <mappa>] [--alap <a repóban álló commit>]
      csere/kieses_jel.tsv (Csere-TSV), csere/kieses_egytanu.tsv (a kapu zárt listája), csere/kieses_nyitva.tsv,
      csere/kieses_proba_meres.tsv (a régi alak mérése, kieses_proba_meres.py; listára csak a `hibas` sor kerül)
Sorrend bármelyik állapoton: jelek.py → kieses.py → kieses_csere.py. Az elavult `cella_hash`-ű sor nyitva marad.

Egy hely = a cella két szomszédos (nem arab, szír, etióp) szava közti rész. Az angol helyet a Sefaria-BDB ugyanazon
szavak közti szövege méri: minden ott álló, a cellában se szóval, se „[…]” jellel nem fedett arab/szír/etióp szakasz egy jel;
ha a jelek helye vagy száma nem egyértelmű, a hely nyitva. A magyar hely az angol párja tervét kapja (azonos írásjelsor és
azonos héber/szám szomszéd, mindkét cellában ugyanannyiszor)."""
import datetime
import argparse
import collections
import functools
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata

sys.dont_write_bytecode = True
import kieses_proba_meres as PM  # noqa: E402
from kozos import szotarak  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
EN, FO = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
NYELV = {EN: 'angol', FO: 'magyar'}
IRHATO_IRAS = ('arab', 'szir', 'etiop')
IRAS = [('heber', '\u0590-\u05ff\ufb1d-\ufb4f'), ('arab', '\u0600-\u06ff\u0750-\u077f'), ('szir', '\u0700-\u074f'),
        ('gorog', '\u0370-\u03ff\u1f00-\u1fff'), ('etiop', '\u1200-\u137f'), ('szamaritan', '\u0800-\u083f')]
J = '[…]'
TOKEN = re.compile(r'(?:[^\W_]|[\u0591-\u05c7\u064b-\u065f\u0670\u0711\u0730-\u074a\u0300-\u036f])+')
ALTOKEN = re.compile(r'\[…\]|' + TOKEN.pattern + r'|\S')
CIMKE = re.compile(r'<[^>]*>')
FEJ = ['tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia', 'regi_proba', 'cella_hash']
LISTA_FEJ = ['tabla', 'kulcs', 'elofordulas', 'cella_hash', 'sefaria_fajl']
NAP = datetime.date.today().isoformat()


@functools.lru_cache(None)
def iras(t):
    return next((n for n, r in IRAS if re.search('[%s]' % r, t)), None)


@functools.lru_cache(None)
def alak(t):
    d = unicodedata.normalize('NFKD', t)
    return ''.join(c for c in d if not unicodedata.combining(c)).lower().replace('ך', 'כ').replace('ם', 'מ').replace(
        'ן', 'נ').replace('ף', 'פ').replace('ץ', 'צ')


@functools.lru_cache(None)
def egyezik(x, y):
    """Mint a kieses.py-ban: latin szónál a rövidítés eltérése belefér (azonos kezdőbetű és részsorozat)."""
    if x == y:
        return True
    if iras(x) or iras(y) or x.isdigit() or y.isdigit() or x[0] != y[0]:
        return False
    r, h = sorted((x, y), key=len)
    it = iter(h)
    return len(r) > 1 and all(c in it for c in r)


@functools.lru_cache(None)
def vazszavak(s):
    """A váz: minden szó, az arab, szír és etióp kivételével: (alak, kezdet, vég)."""
    return [(alak(m.group(0)), m.start(), m.end()) for m in TOKEN.finditer(s)
            if alak(m.group(0)) and iras(m.group(0)) not in IRHATO_IRAS]


@functools.lru_cache(None)
def jelek(s):
    """A rész egységei: (egység, kezdet, vég); arab/szír/etióp szófutam és „[…]” = 'GAP' (a szóközzel elválasztottak egy)."""
    ki = []
    for m in ALTOKEN.finditer(s):
        t = m.group(0)
        if t != J and not alak(t) and TOKEN.fullmatch(t) or t in ('—', '׳'):
            continue            # magában álló mellékjel; a gondolatjelet és a gerest a Sefaria elhagyja, ill. átteszi
        e = 'GAP' if t == J or iras(t) in IRHATO_IRAS and TOKEN.fullmatch(t) else alak(t) if TOKEN.fullmatch(t) else t
        if e == 'GAP' and ki and ki[-1][0] == 'GAP' and not s[ki[-1][2]:m.start()].strip():
            ki[-1] = ('GAP', ki[-1][1], m.end())
            continue
        ki.append((e, m.start(), m.end()))
    return ki


def helyek_a_cellaban(s):
    """{a hely bal szavának indexe: (kezdet, vég)} a váz szomszédos szavai között (-1: a cella eleje)."""
    w = vazszavak(s)
    hatar = [0] + [x for t in w for x in (t[1], t[2])] + [len(s)]
    return {i - 1: (hatar[2 * i], hatar[2 * i + 1]) for i in range(len(w) + 1)}


FAJL = collections.defaultdict(list)


def archivum():
    for f in sorted(glob.glob(os.path.join(os.environ['PARDES_TANU_BDB'], '*.json'))):
        with open(f, encoding='utf-8') as fh:
            for x in json.load(fh):
                n = re.match(r'\d+', str(x.get('strong_number', '')))
                if n and x.get('parent_lexicon') == 'BDB Augmented Strong':
                    FAJL[int(n.group(0))].append(f)


def ertekek(o, jo=False):
    if isinstance(o, str):
        if jo:
            yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from ertekek(v, k in ('definition', 'headword') and not isinstance(v, dict))
    elif isinstance(o, list):
        for v in o:
            yield from ertekek(v, jo)


@functools.lru_cache(None)
def sefaria(strong):
    """[(fájl, összefűzött szöveg, [(kezdet, vég) értékenként], vázszavak)]."""
    ki = []
    for f in dict.fromkeys(FAJL.get(int(re.match(r'H0*(\d+)', strong).group(1)), [])):
        with open(f, encoding='utf-8') as fh:
            j = json.load(fh)
        reszek, hatar, p = [], [], 0
        for v in ertekek([x for x in j if x.get('parent_lexicon') in ('BDB Dictionary', 'BDB Aramaic Dictionary')]):
            v = CIMKE.sub('', v)
            reszek.append(v)
            hatar.append((p, p + len(v)))
            p += len(v) + 1
        t = ' '.join(reszek)
        ki.append((os.path.basename(f), t, hatar, vazszavak(t)))
    return ki


def beagyazasok(cella, sef):
    """A cella egységsorának minden beágyazása a Sefariáéba -> {résenkénti fedetlen GAP-ek: (sef GAP-indexek)}."""
    ki = {}

    def lep(i, j, parok):
        if len(ki) > 1:
            return
        if i == len(cella):
            fedett = {b for _a, b in parok}
            resek = collections.defaultdict(list)
            for n, e in enumerate(sef):
                if e[0] == 'GAP' and n not in fedett:
                    resek[sum(b < n for _a, b in parok)].append(n)
            ki[tuple(sorted(resek))] = dict(resek)
            return
        for n in range(j, len(sef) - (len(cella) - i) + 1):
            if cella[i][0] == sef[n][0]:
                lep(i + 1, n + 1, parok + [(i, n)])
    lep(0, 0, [])
    return ki


def angol_terv(strong, s, i):
    """A hely terve: ({'rések': [...], 'fajl', 'idezet', 'szavak'}, None) vagy (None, ok). `i`: a bal szó indexe."""
    w = vazszavak(s)
    a, b = helyek_a_cellaban(s)[i]
    bal, jobb = w[max(0, i - 1):i + 1], w[i + 1:i + 3]
    if len(bal) < 2 or not jobb:
        return None, 'kevés szomszéd szó'
    cella = jelek(s[a:b])
    eredmeny, ok = [], 'a hely nem azonosítható a Sefariában'
    for fajl, t, hatar, sw in sefaria(strong):
        horgony = bal + jobb
        for n in range(len(sw) - len(horgony) + 1):
            if not all(egyezik(x[0], y[0]) for x, y in zip(horgony, sw[n:n + len(horgony)])):
                continue
            sa, sb = sw[n + 1][2], sw[n + 2][1]
            sef = jelek(t[sa:sb])
            jelolt = beagyazasok(cella, sef)
            if len(jelolt) != 1:
                eredmeny.append(None)
                ok = 'a cella írásjelei nem illeszkednek a Sefariára' if not jelolt else 'a jel helye nem egyértelmű'
                continue
            resek = next(iter(jelolt.values()))
            # a meglévő jel / szó melletti (köztes egység nélküli) szakasz ugyanaz a kiesés
            uj = [r for r in sorted(resek) if not (r and cella[r - 1][0] == 'GAP' or r < len(cella) and cella[r][0] == 'GAP')]
            futam = [sef[m] for r in uj for m in resek[r]]
            szavak = [x for g in futam for x in TOKEN.findall(t[sa + g[1]:sa + g[2]]) if alak(x)]
            idezet = ''
            if futam:
                x, y = sa + min(g[1] for g in futam), sa + max(g[2] for g in futam)
                v = next((h for h in hatar if h[0] <= x and y <= h[1]), None)
                if not v:
                    eredmeny.append(None)
                    ok = 'az idézet két Sefaria-mezőre esne'
                    continue
                # a tanúmező elválasztói (`;;`, `::`) nem állhatnak az idézetben: ott vágunk, ahol a szavakat nem érinti
                tol = max([v[0], x - 25] + [m.start() + 1 for m in re.finditer(';(?=;)|:(?=:)', t[:x])])
                ig = min([v[1], y + 25] + [y + m.start() + 1 for m in re.finditer(';(?=;)|:(?=:)', t[y:])])
                idezet = ' '.join(t[tol:ig].split())
                if ';;' in idezet or '::' in idezet:
                    eredmeny.append(None)
                    ok = 'az idézetben elválasztójel áll'
                    continue
            eredmeny.append({'resek': uj, 'fajl': fajl, 'idezet': idezet, 'szavak': szavak, 'fedett': not uj and any(
                e[0] == 'GAP' for e in sef)})
    jok = [e for e in eredmeny if e]
    if not jok:
        return None, ok
    if len({tuple(e['resek']) for e in jok}) > 1:
        return None, 'a Sefaria-találatok eltérő jelszámot adnak'
    e = jok[0]
    if not e['resek'] and not e['fedett']:
        return None, 'a Sefaria ezen a helyen nem mutat arab/szír/etióp szót'
    return e, None


def beszur(resz, resek):
    """A részbe a megadott résekbe (a cella egységei elé sorszámmal) „[…]” kerül; csak jel és szóköz jön hozzá."""
    e = jelek(resz)
    for r in sorted(resek, reverse=True):
        p = e[r][1] if r < len(e) else (e[-1][2] if e else 0)
        if r == len(e):
            p = len(resz.rstrip())
            p = max(p, e[-1][2] if e else 0)
        elott, utan = resz[:p], resz[p:]
        x = J
        if elott and not elott[-1].isspace() and elott[-1] not in '([':
            x = ' ' + x
        elif not elott and r:
            x = ' ' + x
        if utan and (utan[0].isalnum() or utan[0] in '([+=<>'):
            x += ' '
        resz = elott + x + utan
    return resz


def csak_jel(regi, uj):
    lap = lambda s: ''.join(s.replace(J, '').split())   # noqa: E731
    return uj.count(J) > regi.count(J) and lap(regi) == lap(uj) and \
        TOKEN.findall(regi.replace(J, ' ')) == TOKEN.findall(uj.replace(J, ' '))


def elofordulasok(szoveg, resz):
    ki, p = [], szoveg.find(resz)
    while p >= 0:
        ki.append(p)
        p = szoveg.find(resz, p + 1)
    return ki


def jegy(s, a, b):
    w = [x for x in vazszavak(s) if iras(x[0]) or x[0].isdigit()]
    return tuple(x[0] for x in [y for y in w if y[2] <= a][-2:]), tuple(x[0] for x in [y for y in w if y[1] >= b][:2])


def alairas(s, a, b):
    return tuple(e[0] for e in jelek(s[a:b]))


def tiltott_cellak(gyoker, cserek):
    sys.path.insert(0, os.path.join(os.path.abspath(gyoker), 'eszkozok', 'beolvaszto'))
    import atemelt as A
    import beolvaszt as B
    elotte, utana = B.Tablak(gyoker), B.Tablak(gyoker)
    for c in cserek:
        t = utana.tabla(c['tabla'])
        i = t.keres(c['kulcs'])
        s = t.cella(i, c['mezo'])
        p = B.elofordulasok(s, c['regi'])[int(c['elofordulas'].split('/')[0]) - 1]
        t.ir(i, c['mezo'], s[:p] + c['uj'] + s[p + len(c['regi']):])
    erintett = {(c['tabla'], c['kulcs']) for c in cserek}
    ki = set()
    for profil in A.PROFILOK:
        sorok, hiba = B.tiltolista(gyoker, profil)
        if hiba:
            raise SystemExit('HIBA: tiltólista: %s' % hiba)
        if not sorok:
            continue
        mar = {(x['_sor'], h) for x, hely, _a in B.tilto_talalatok(gyoker, sorok, elotte, profil) for h in hely}
        for x, hely, _a in B.tilto_talalatok(gyoker, sorok, utana, profil):
            if any((x['_sor'], h) not in mar for h in hely):
                if (x['tabla'], x['kulcs']) not in erintett:
                    raise SystemExit('HIBA: tiltólistás találat nem írt cellán: %s %s' % (x['tabla'], x['kulcs']))
                ki.add((x['tabla'], x['kulcs']))
    return ki


def fo():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--gyoker', required=True)
    p.add_argument('--ki', default=os.path.join(ITT, 'csere'))
    p.add_argument('--alap', help='a fejléc alap-commitja (alapesetben a --gyoker HEAD-je)')
    a = p.parse_args()
    archivum()
    C = {}
    for r in szotarak(a.gyoker, EN):
        C[EN, 'strong=%s|sorszam=%s' % (r['strong'], r['sorszam'])] = r['szoveg']
    for r in szotarak(a.gyoker, FO):
        if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu':
            C[FO, 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu'
              % (r['strong'], r['entry_id'], r['jelentes_szam'])] = r['forditas_hu']
    L = szotarak(ITT, 'kieses_igazolt.tsv')
    kulcsok = {r['azon']: r for r in szotarak(ITT, 'vak/kulcs_kieses.tsv')}
    rossz = {}
    for f in ('vak/valasz_k1.tsv', 'vak/valasz_k2.tsv'):
        for v in szotarak(ITT, f):
            k = kulcsok[v['azon']]
            if k['fajta'] == 'valodi' and v['valasz'] in ('nem', 'nem_dont'):
                rossz[k['tabla'], k['kulcs'], k['elofordulas'], k['regi']] = (v['azon'], v['valasz'])
    nyitva, teendo_nelkul = [], []       # (nyelv, iras, strong, kulcs, elofordulas, regi, ok)
    helyek = collections.defaultdict(list)          # (tabla, kulcs, bal szó) -> sorok
    mintas = {}

    def nyit(r, ok, lista=nyitva):
        lista.append((NYELV[r['tabla']], r['iras'], re.search(r'strong=(H\d+)', r['kulcs']).group(1), r['tabla'], r['kulcs'],
                      r['elofordulas'], r['regi'], r['hianyzo_szo'], ok))

    for r in L:
        t, k = r['tabla'], r['kulcs']
        s = C.get((t, k))
        if s is None or hashlib.sha1(s.encode('utf-8')).hexdigest() != r['cella_hash']:
            nyit(r, 'elavult cella_hash: futtasd újra a jelek.py + kieses.py sort')
            continue
        pz = elofordulasok(s, r['regi'])
        n = int(r['elofordulas'])
        if len(pz) < n:
            nyit(r, 'a `regi` előfordulása nincs a cellában')
            continue
        x, y = pz[n - 1], pz[n - 1] + len(r['regi'])
        # a hely: amelyikbe a `regi` első nem szóköz jele esik
        q = x + len(r['regi']) - len(r['regi'].lstrip())
        i = next((i for i, (b, e) in helyek_a_cellaban(s).items() if b <= q < e), None)
        if i is None:
            nyit(r, 'a `regi` nem esik szóközti helyre')
            continue
        helyek[t, k, i].append(r)
        if (t, k, r['elofordulas'], r['regi']) in rossz:
            mintas[t, k, i] = rossz[t, k, r['elofordulas'], r['regi']]

    def tiltas(t, k, i, sorok):
        strong = re.search(r'strong=(H\d+)', k).group(1)
        if strong == 'H6307' and (k.endswith('sorszam=3') or 'jelentes_szam=sz3|' in k):
            return 'H6307 sz3: visszavont hamis jel'
        if strong == 'H6808' and t == FO and 'jelentes_szam=sz2|' in k:
            return 'nyitva az átadó szerint'
        if any(r['iras'] not in IRHATO_IRAS for r in sorok):
            return 'nincs saját vak minta'
        if (t, k, i) in mintas:
            return 'a vak mintában hibásnak ítélt valódi sor (%s: %s)' % mintas[t, k, i]
        return None

    tervek, angolok = {}, collections.defaultdict(list)     # (strong, sz) -> [(aláírás, jegy, terv | ok, szöveg)]
    for (t, k, i), sorok in sorted(helyek.items()):
        if t != EN:
            continue
        strong = re.search(r'strong=(H\d+)', k).group(1)
        s = C[t, k]
        b, e = helyek_a_cellaban(s)[i]
        ok = tiltas(t, k, i, sorok)
        terv = None
        if not ok:
            terv, ok = angol_terv(strong, s, i)
        angolok[strong, 'sz' + k.split('sorszam=')[1]].append((alairas(s, b, e), jegy(s, b, e), terv, ok, k))
        tervek[t, k, i] = (terv, ok)
    for (t, k, i), sorok in sorted(helyek.items()):
        if t != FO:
            continue
        strong = re.search(r'strong=(H\d+)', k).group(1)
        sz = k.split('jelentes_szam=')[1].split('|')[0]
        s = C[t, k]
        b, e = helyek_a_cellaban(s)[i]
        ok = tiltas(t, k, i, sorok)
        terv = None
        if not ok:
            al, jg = alairas(s, b, e), jegy(s, b, e)
            jel = [x for key, v in angolok.items() if key[0] == strong and (sz == 'teljes' or key[1] == sz)
                   for x in v if x[0] == al and x[1] == jg]
            magyar = sum(alairas(s, *h) == al and jegy(s, *h) == jg for h in helyek_a_cellaban(s).values())
            if not jel:
                ok = 'nincs azonos írásjelsorú és szomszédú angol pár'
            elif any(x[2] is None for x in jel):
                ok = 'az angol pár nyitva: %s' % next(x[3] for x in jel if x[2] is None)
            elif len({tuple(x[2]['resek']) for x in jel}) > 1:
                ok = 'az angol párok eltérő jelszámot adnak'
            else:
                angol_db = sum(alairas(C[EN, ek], *h) == al and jegy(C[EN, ek], *h) == jg
                               for ek in {x[4] for x in jel} for h in helyek_a_cellaban(C[EN, ek]).values())
                if magyar != angol_db:
                    ok = 'a hely az angol és a magyar cellában nem ugyanannyiszor áll (%d/%d)' % (angol_db, magyar)
                else:
                    terv = jel[0][2]
        tervek[t, k, i] = (terv, ok)

    cellankent = collections.defaultdict(list)
    for (t, k, i), sorok in helyek.items():
        terv, ok = tervek[t, k, i]
        if terv is None:
            for r in sorok:
                nyit(r, ok)
        elif not terv['resek']:
            for r in sorok:
                nyit(r, 'már jelölt: a meglévő „[…]” fedi', teendo_nelkul)
        else:
            cellankent[t, k].append((i, terv, sorok))
    commit = subprocess.run(['git', '-C', a.gyoker, 'rev-parse', '--verify', (a.alap or 'HEAD') + '^{commit}'],
                            capture_output=True, text=True, check=True).stdout.strip()
    mert_cellak, hashek = PM.cellak_beolvas(a.gyoker)
    mertek = []
    cserek, lista, irt, tobbszavas = [], [], [], []
    for (t, k), v in sorted(cellankent.items()):
        eredeti = szoveg = C[t, k]
        h = hashlib.sha1(eredeti.encode('utf-8')).hexdigest()
        h0 = helyek_a_cellaban(eredeti)
        cel, cellae = eredeti, []
        for i, terv, sorok in sorted(v, key=lambda x: -x[0]):           # hátulról előre
            b, e = h0[i]
            regi = szoveg[b:e]
            assert regi == eredeti[b:e]
            uj = beszur(regi, terv['resek'])
            if not regi or not csak_jel(regi, uj) or uj.count(J) - regi.count(J) != len(terv['resek']):
                for r in sorok:
                    nyit(r, 'a csere nem tiszta jelbeszúrás')
                continue
            pz = elofordulasok(szoveg, regi)
            elof = '%d/%d' % (pz.index(b) + 1, len(pz))
            strong = re.search(r'strong=(H\d+)', k).group(1)
            prov = 'scope=%s %s | forras=kieses_csere.py + Sefaria-BDB %s | elofordulas=%s | cella_sha1=%s | ts=%s' % (
                strong, NYELV[t], terv['fajl'], elof, h, NAP)
            jelolt = dict(zip(FEJ, [t, k, 'forditas_hu' if t == FO else 'szoveg', elof, regi, uj, 'hivatkozas',
                                         'SEFARIA_BDB::%s::igazol::%s' % (terv['fajl'], terv['idezet']),
                                         'kiesett %s szó helyén „[…]” (DT-F241kibdca)' % '/'.join(
                                             sorted({r['iras'] for r in sorok})), prov,
                                         '-', h]))
            # a régi alak mérése a kaputól és a fenti tervtől függetlenül; a sorait a PM.sorok adja (egy sorra egy mérés)
            m = PM.mer_sor(jelolt, szoveg, mert_cellak, hashek, NAP)
            mertek.append(m)
            if m['eredmeny'] != 'hibas':
                for r in sorok:
                    nyit(r, 'régi próba %s: %s' % (m['eredmeny'], m['mit_mert']),
                         teendo_nelkul if m['eredmeny'] == 'jo' else nyitva)
                continue
            jelolt['regi_proba'] = PM.proba_mezo(jelolt, '%s %s %s' % (strong, NYELV[t], elof))
            cellae.append(jelolt)
            lista.append((t, k, elof, h, terv['fajl']))
            szoveg = szoveg[:b] + uj + szoveg[e:]
            cel = cel[:b] + uj + cel[e:]
            irt += sorok
            if len(terv['szavak']) > 1 or any(len(r['hianyzo_szo'].split()) > 1 for r in sorok):
                tobbszavas.append((NYELV[t], k, ' '.join(terv['szavak']), len(terv['resek']), regi.count(J), regi, uj))
        # a teljes cella visszajátszása
        proba = eredeti
        for c in cellae:
            pz = elofordulasok(proba, c['regi'])
            x, n = map(int, c['elofordulas'].split('/'))
            assert len(pz) == n, (k, c['regi'])
            proba = proba[:pz[x - 1]] + c['uj'] + proba[pz[x - 1] + len(c['regi']):]
        assert proba == cel and ''.join(proba.replace(J, '').split()) == ''.join(eredeti.replace(J, '').split()), k
        assert '[…] […]' not in proba or '[…] […]' in eredeti, (k, proba)
        cserek += cellae
    # a tiltólista (a beolvasztó saját mérése): amelyik cellát a jel után tiltottnak látná, az nyitva marad
    for t, k in sorted(tiltott_cellak(a.gyoker, cserek)):
        kesz = [r for r in irt if (r['tabla'], r['kulcs']) == (t, k)]
        for r in kesz:
            nyit(r, 'a tiltólista a jel beírása után a cellát tiltottnak méri')
        irt = [r for r in irt if (r['tabla'], r['kulcs']) != (t, k)]
        cserek = [c for c in cserek if (c['tabla'], c['kulcs']) != (t, k)]
        lista = [x for x in lista if x[:2] != (t, k)]
        mertek = [m for m in mertek if (m['tabla'], m['kulcs']) != (t, k) or m['eredmeny'] != 'hibas']
        tobbszavas = [x for x in tobbszavas if (FO if x[0] == 'magyar' else EN, x[1]) != (t, k)]
    os.makedirs(a.ki, exist_ok=True)

    def ir(nev, megj, fej, sorok):
        ut = os.path.join(a.ki, nev)
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(''.join('# %s\n' % m for m in megj) + '\t'.join(fej) + '\n')
            f.write(''.join('\t'.join(str(x) for x in s) + '\n' for s in sorok))
        return ut

    assert len({m['sorkulcs'] for m in mertek}) == len(mertek), 'ismétlődő sorkulcs'
    PM.ir(os.path.join(a.ki, 'kieses_proba_meres.tsv'), mertek)
    ir('kieses_jel.tsv', ['F241-KI23.7 kiesésjel-cserék; alap-commit: %s; lánc: ki23_7k' % commit,
                          'proveniencia: scope=kieses_igazolt.tsv írható helyei | forras=kieses_csere.py | ts=%s' % NAP],
       FEJ, [[c[o] for o in FEJ] for c in cserek])
    ut = ir('kieses_egytanu.tsv', ['A kapu zárt listája: itt egy tanú (Sefaria) elég a „[…]” jelhez (DT-F241kibdca)',
                                   'proveniencia: scope=kieses_jel.tsv | forras=kieses_csere.py | ts=%s' % NAP],
            LISTA_FEJ, lista)
    ir('kieses_nyitva.tsv', ['proveniencia: scope=kieses_igazolt.tsv nem írt sorai | forras=kieses_csere.py | alap=%s | ts=%s'
                             % (commit, NAP)],
       ['nyelv', 'iras', 'strong', 'tabla', 'kulcs', 'elofordulas', 'regi', 'hianyzo_szo', 'allapot', 'ok'],
       [x[:8] + ('nyitva', x[8]) for x in sorted(nyitva)] + [x[:8] + ('teendo_nelkul', x[8]) for x in sorted(teendo_nelkul)])
    ir('kieses_tobbszavas.tsv', ['proveniencia: scope=több kiesett szavas írt helyek | forras=kieses_csere.py | ts=%s' % NAP],
       ['nyelv', 'kulcs', 'sefaria_szavak', 'uj_jel', 'meglevo_jel', 'regi', 'uj'], tobbszavas)
    print('bemeneti sor: %d; írható sor: %d; nyitott: %d; teendő nélkül: %d' % (len(L), len(irt), len(nyitva), len(teendo_nelkul)))
    print('csere-sor: %d (jel: %d), ebből angol %d, magyar %d' % (
        len(cserek), sum(c['uj'].count(J) - c['regi'].count(J) for c in cserek), sum(c['tabla'] == EN for c in cserek),
        sum(c['tabla'] == FO for c in cserek)))
    print('többszavas írt hely: %d' % len(tobbszavas))
    print('régi próba: %s' % sorted(collections.Counter((NYELV[m['tabla']], m['eredmeny']) for m in mertek).items()))
    for cim, lst in (('írható', [(NYELV[r['tabla']], r['iras']) for r in irt]), ('nyitott', [(x[0], x[1]) for x in nyitva]),
                     ('teendő nélkül', [(x[0], x[1]) for x in teendo_nelkul])):
        print(cim, sorted(collections.Counter(lst).items()))
    for k, v in collections.Counter((x[8].split(' (')[0], x[1]) for x in nyitva).most_common():
        print('  nyitva', v, k)
    print('lista sha1: %s' % hashlib.sha1(open(ut, 'rb').read()).hexdigest())


if __name__ == '__main__':
    fo()
