"""F241-KU28.8: a be nem írt jelzések modell-ítéletes próbája.

itelet.py <W> <api> <T> alap | eloszur | epit | szamol | kuld <modell> <kerestol> <kerig> | allapot | ert
W: repó-munkafa, api: a Sefaria-BDB helyi archívuma, T: munkamappa (a kérések, a válaszok; és a bemenet: irt_angol.tsv,
elutasitott.tsv — az első adag listája és a beíró elutasításai). Adatot nem ír. TSV: split/join."""
import collections
import json
import os
import random
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
for _d in ('beiras', 'olvaso', os.path.join('..', 'beolvaszto')):
    sys.path.insert(0, os.path.join(ITT, '..', _d))
import beolvaszt as B  # noqa: E402
import lista  # noqa: E402
import minta_epit as M  # noqa: E402
from helyhez_kot import t, tok, szavak, sefaria, szoveg, parosito, helyben  # noqa: E402

MAG = 20261233
FAJTAK = ['egyeb', 'betucsere', 'szorend', 'rovidites_jel', 'kotojel', 'kodtoredek', 'kieses']
N_FAJTA = 60
OKOK = ('nincs_tanu_helyben', 'nincs_szocikk', 'csak_jel_vagy_koz', 'beiro_elutasitotta', 'szigoruan_kizart', 'ketertelmu_tanu')
AR = {'claude-opus-5-6': (2, 10), 'claude-sonnet-5-6': (1, 5)}      # Batch, USD / millió token (olvaso.py)
MAXT = 32000
VERS_MAX = 6                                                        # a 3 USD plafon miatt nem a szakasz összes verse
ADAG = 45000                                                        # karakter / kérés

UTASITAS = """A Brown–Driver–Briggs (BDB) héber–angol szótár digitális szövegének egyes helyeit vizsgálod. A szöveg gépi átvételből származik, sérülések lehetnek benne.
Minden tételnél kapsz:
- <cimszo>: a szócikk címszava (Strong-szám és héber lemma);
- <szakasz>: a szótár teljes szakasza, a vizsgált hely helyén ⟦HELY⟧ jellel;
- <A> és <B>: két szövegváltozat, amely a ⟦HELY⟧ helyére kerülhet (a sorrend véletlen);
- <versek> (ha van): a vizsgált hely közelében idézett igehelyek héber szövege (TAHOT, kantillációs jelek nélkül, a Károli-számozás szerint; az angol számozás néhol eltér). A héber alakoknál ez erős bizonyíték, de a szótár címszót, ragozott alakot vagy rövidített idézetet is írhat;
- <sefaria> (ha van): a Sefaria digitális BDB-jének részlete a hely környékéről. Ez is gépi átvétel, TÉVEDHET, nem mérce.
Kérdés: melyik a helyes szótári szöveg? Válaszok: "A" = az A a helyes, a B nem; "B" = a B a helyes, az A nem; "egyik_sem" = egyik sem helyes; "nem_tudom" = a rendelkezésre álló adatból nem dönthető el biztosan. A "nem_tudom" és az "egyik_sem" teljes értékű válasz: csak akkor mondj A-t vagy B-t, ha a választott változat minden jelében helyes, ne a "kevésbé rosszat" válaszd.
Az eddigi hibák ilyenek voltak, ezeket minden tételnél külön nézd meg, betűről betűre:
- héber magánhangzójelek és dágés (egy elveszett vagy hozzáadott pont is hiba);
- a szavakat összekötő kötőjel (maqqéf) elvesztése vagy rosszul átvett alakja;
- két szó vagy egy héber szó és egy könyvnév, szám összetapadása;
- a zárójelek párja: a cserével ne maradjon fölös vagy elvesző zárójel a szakaszban;
- a BDB szokásos rövidítései (׳-vel rövidített héber szavak, v., sf., cstr., Pf., Impf., "+" stb.), a szórend, a számok és a latin átírás hosszúságjelei.
Válasz: kizárólag egy JSON-tömb, magyarázat és kódkerítés nélkül, minden tételhez egy elemmel:
[{"id":"…","itelet":"A|B|egyik_sem|nem_tudom","indok":"egy rövid magyar mondat"}]"""


def tsv(ut, oszlop, sorok, pro):
    open(ut, 'w', encoding='utf-8', newline='').write(pro + '\t'.join(oszlop) + '\n' + ''.join(
        '\t'.join(re.sub(r'[\t\r\n]+', ' ', str(x.get(o, ''))) for o in oszlop) + '\n' for x in sorok))


class Adat:
    def __init__(self, W, API, T):
        self.W, self.T, self.API = W, T, API
        n = W + '/naplok/SZOTAR_ALAP/'
        self.L = {r['id']: r for r in t(n + 'olvaso/leletek.tsv')}
        self.H = {r['id']: r for r in t(n + 'olvaso/helyhez_kotott.tsv')}
        self.cel = {(r['strong'], r['sorszam']): r['szoveg'] for r in t(W + '/adat/bdb_szakaszok.tsv')}
        irt = t(T + '/irt_angol.tsv')
        el = {r['indok'].split()[1].rstrip(':') for r in t(T + '/elutasitott.tsv') if r['tabla'].endswith('bdb_szakaszok.tsv')}
        self.irt = {r['indok'].split()[1].rstrip(':'): r for r in irt}
        self.elut = el & set(self.irt)
        self.kihagyott = {r['id']: r['minden_ok'] for r in t(n + 'beiras/kihagyott.tsv') if r['oldal'] == 'angol'}

    def alap(self):
        """{id: (ok, részletes ok)} — az alapsokaság"""
        ki = {}
        for i, r in self.L.items():
            al = self.H[i]['allapot']
            if i in self.irt and i not in self.elut:
                continue
            if r['fajta'] == 'igehely' or al == 'regi_all_helyben' or not r['javitas'] or r['hely'] not in ('egyszer', 'kozelito'):
                continue
            c = self.cel[r['strong'], r['sorszam']]
            s, e, regi, uj = helyben(c, r)
            if regi == uj:
                continue
            if i in self.elut:
                ok, reszl = 'beiro_elutasitotta', 'elutasitott'
            elif al.startswith('igazolt'):
                ok = 'szigoruan_kizart'
                reszl = self.kihagyott.get(i) or ('kozelito_hely' if r['hely'] != 'egyszer' else 'kizart')
            elif al == 'mindketto':
                ok, reszl = 'ketertelmu_tanu', al
            else:
                assert al in OKOK, (i, al)
                ok, reszl = al, al
            ki[i] = (ok, reszl)
        return ki


def sef_reszlet(E, rids, cella, s, e, cache):
    """a Sefaria-szócikk részlete a hely két-két szomszéd szava alapján; '' ha nem található"""
    bal, jobb = szavak(cella[:s], False)[-2:], szavak(cella[e:], False)[:2]
    for q in (bal, jobb):
        if len(q) < 2:
            continue
        j_ = ' ' + ' '.join(q) + ' '
        for rid in rids:
            if rid not in E:
                continue
            if rid not in cache:
                sz = szoveg(E[rid])
                T_ = tok(sz, False)
                cache[rid] = (sz, T_, ' ' + ' '.join(x[0] for x in T_) + ' ')
            sz, T_, j = cache[rid]
            p = j.find(j_)
            if p >= 0:
                p = j[:p].count(' ')
                return re.sub(r'\s+', ' ', sz[T_[max(0, p - 14)][1]:T_[min(len(T_) - 1, p + 18)][2]])
    return ''


def elosztas(csoport, n):
    """{ok: darab} az okok arányában, a legnagyobb maradék módszerével"""
    ossz = sum(len(v) for v in csoport.values())
    n = min(n, ossz)
    kvota = {k: len(v) * n / ossz for k, v in csoport.items()}
    ki = {k: int(q) for k, q in kvota.items()}
    for k in sorted(kvota, key=lambda k: (-(kvota[k] - ki[k]), k))[:n - sum(ki.values())]:
        ki[k] += 1
    return ki


def elo_sorok(W):
    """{(strong, sorszám): élő naplósorok} a BDB-szakaszokra, minden szabványos naplóból"""
    elo = collections.defaultdict(list)
    for u in B.szabvanyos_naplok(W):
        n = B.Naplo.olvas(u)
        if n.fejmezok().get('fajta') == B.SAJAT_SORNAPLO:
            continue
        for s in B._elo_sorok(n.sorok):
            if s['tabla'].endswith('bdb_szakaszok.tsv'):
                k = B.kulcs_bont(s['kulcs'])
                elo[k['strong'], k['sorszam']].append(s)
    return elo


def rovidites_veszit(T, cim, sorok, strong, c, uj_c):
    """Igaz, ha a csere egy élő rövidítés-sor tanúját venné el a cellából; `cim`: a címszóhalmazok gyorsítótára"""
    jelek = [x for x in sorok if B.ALAKI.szabaly_neve(x['tanuk']) == 'rovidites_jel']
    if jelek and strong not in cim:
        cim[strong] = B.cimszo_halmaz(T, strong)
    return any(B.ALAKI.tanu_elveszett(c, cim[strong], uj_c, cim[strong], x['uj']) for x in jelek)


def kozeli_versek(tahot, h_, s, e):
    """[(igehely, héber szöveg)]: a hely ±ABLAK jelnyi környezetében idézett versek, ennek híján a legközelebbiek, legfeljebb
    VERS_MAX; kantillációs jel nélkül. `h_`: a `lista.hivatkozasok` eredménye"""
    h_ = sorted(h_, key=lambda x: max(x[0] - e, s - x[1], 0))
    kozel = [x for x in h_ if x[0] <= e + lista.ABLAK and x[1] >= s - lista.ABLAK] or h_
    return [(h, vers_szoveg(tahot, h)) for h in list(dict.fromkeys(x[2] for x in kozel))[:VERS_MAX]]


def vers_szoveg(tahot, h):
    return re.sub('[\u0591-\u05af\u05bd]', '', tahot.vers(h))


def eloszur(A):
    """a beíró ismert kapuinak előszűrése az alapsokaságon (írás nélkül)"""
    alap = A.alap()
    mt = lista.mt_terkep(A.W)
    letezik = {x.split('\t', 1)[0] for x in open(A.W + '/konkordancia/TAHOT_kivonat.tsv', encoding='utf-8').read().split('\n')}
    J = B.Jegyzek.betolt(A.W)
    elo = elo_sorok(A.W)
    irt_tart = collections.defaultdict(list)
    tart = {}
    for i, r in A.L.items():
        if i in alap or (i in A.irt and i not in A.elut):
            c = A.cel[r['strong'], r['sorszam']]
            s, e, _a, _b = helyben(c, r)
            if i in alap:
                tart[i] = (s, e)
            irt_tart[r['strong'], r['sorszam']].append((s, e, i))
    T = B.Tablak(A.W)
    tilto, hiba = B.tiltolista(A.W, B.ATEMELT.BDB_PROFIL)
    assert not hiba, hiba
    tiltott = collections.defaultdict(list)
    for x in tilto:
        if x['tabla'].endswith('bdb_szakaszok.tsv'):
            k = B.kulcs_bont(x['kulcs'])
            tiltott[k.get('strong'), k.get('sorszam')].append(x)
    cim = {}
    ki = {}
    for i, (ok, reszl) in alap.items():
        r = A.L[i]
        kulcs = r['strong'], r['sorszam']
        c = A.cel[kulcs]
        s, e, regi, uj = helyben(c, r)
        uj_c = c[:s] + uj + c[e:]
        # a ténylegesen változó rész (közös eleje és vége nélkül)
        x1 = len(os.path.commonprefix([regi, uj]))
        x2 = len(os.path.commonprefix([regi[x1:][::-1], uj[x1:][::-1]]))
        d1, d2 = s + x1, e - x2
        f = []
        # 1. a régi alak próbája
        hely = lista.helyek(c, s, e, mt, letezik)
        pr = lista.proba(c, s, regi, uj, hely, 'BDB %s' % r['strong'])
        if pr is None:
            f.append('proba_nincs_igehely')
        else:
            sor = dict(tabla=lista.BDB, kulcs='strong=%s|sorszam=%s' % kulcs, mezo='szoveg', regi=regi, uj=uj,
                       tanuk='', regi_proba=pr)
            baj = B.regi_proba_baj(sor, J, c, s)
            if baj:
                f.append({'regi_proba_nem_eldontheto': 'proba_regi_a_versben',
                          'regi_alak_valos': 'proba_regi_valos'}.get(B.okkod(baj), 'proba_alak'))
        # 2. élő korábbi javítás tanúja veszne el: a csere egy élő naplósor beírt szövegébe vág, vagy a rövidítés-tanú elvész
        for x in elo.get(kulcs, ()):
            # a naplósor mai helye: a beírt szöveg a naplózott pozícióhoz legközelebbi előfordulása
            p = B.elofordulasok(c, x['uj']) if x['uj'] else []
            if p:
                a = min(p, key=lambda q: abs(q - int(x['pozicio'])))
                if a < max(d2, d1 + 1) and d1 < a + len(x['uj']):
                    f.append('elo_javitas_atir')
                    break
        strong = kulcs[0]
        if 'elo_javitas_atir' not in f and rovidites_veszit(T, cim, elo.get(kulcs, ()), strong, c, uj_c):
            f.append('elo_javitas_atir')
        # 3. rögzített korábbi alak vagy teszt (tiltólista; a kizar.tsv okai)
        for x in tiltott.get(kulcs, ()):
            if x.get('uj') and x['uj'] in uj_c and x['uj'] not in c:
                f.append('tiltolista')
                break
        for o in ('teszt_minta', 'mar_beirva', 'tiltolista', 'elutasitott_sorra_epul', 'nyitott_minta', 'kapu49', 'kapu50'):
            if o in reszl and o not in f:
                f.append(o if o != 'tiltolista' else 'tiltolista')
        # 4. fölös vagy elvesző zárójel
        for a, b in ('()', '[]'):
            if uj.count(a) - uj.count(b) != regi.count(a) - regi.count(b):
                f.append('zarojel_egyensuly')
                break
        # 5. két javítás átfedése
        if any(j != i and a < e and s < b for a, b, j in irt_tart[kulcs]):
            f.append('atfedes')
        ki[i] = f
    return alap, ki


def alap_ir(A):
    alap, f = eloszur(A)
    sorok = []
    for i in sorted(alap):
        r = A.L[i]
        c = A.cel[r['strong'], r['sorszam']]
        _s, _e, regi, uj = helyben(c, r)
        sorok.append(dict(id=i, fajta=r['fajta'], ok=alap[i][0], reszletes_ok=alap[i][1], allapot=A.H[i]['allapot'],
                          hely=r['hely'], strong=r['strong'], sorszam=r['sorszam'], regi=regi, uj=uj,
                          kapu_utkozes=';'.join(f[i])))
    ki = A.W + '/naplok/SZOTAR_ALAP/itelet/alap.tsv'
    os.makedirs(os.path.dirname(ki), exist_ok=True)
    tsv(ki, ['id', 'fajta', 'ok', 'reszletes_ok', 'allapot', 'hely', 'strong', 'sorszam', 'regi', 'uj', 'kapu_utkozes'], sorok,
        '# proveniencia: scope=leletek.tsv 18192 jelzése, az első adag (5036 angol sor, 610 elutasítva) nélkül | '
        'forras=eszkozok/szotar_alap/itelet/itelet.py alap | ts=2026-12-30\n')
    print('alap', len(sorok))
    tabla = collections.Counter((x['fajta'], x['ok']) for x in sorok)
    print('fajta', ' '.join(OKOK), 'össz')
    for fa in FAJTAK:
        print(fa, [tabla[fa, o] for o in OKOK], sum(tabla[fa, o] for o in OKOK))
    print('ossz', [sum(tabla[fa, o] for fa in FAJTAK) for o in OKOK])
    print('kapuütközés fajtánként (egy sor több is lehet)')
    for fa in FAJTAK:
        S = [x for x in sorok if x['fajta'] == fa]
        c = collections.Counter(o for x in S for o in x['kapu_utkozes'].split(';') if o)
        print(fa, len(S), 'bármelyik', sum(bool(x['kapu_utkozes']) for x in S), dict(c))
    c = collections.Counter(o for x in sorok for o in x['kapu_utkozes'].split(';') if o)
    print('összes', len(sorok), 'bármelyik', sum(bool(x['kapu_utkozes']) for x in sorok), dict(c))


def epit(A):
    rng = random.Random(MAG)
    alap = A.alap()
    E = sefaria(A.API)
    par = parosito(A.W, E)
    mt = lista.mt_terkep(A.W)
    letezik = {x.split('\t', 1)[0] for x in open(A.W + '/konkordancia/TAHOT_kivonat.tsv', encoding='utf-8').read().split('\n')}
    tahot = M.Tahot(A.W)
    lemma = {r['Strong-szám']: r['Szótő'] for r in t(A.W + '/konkordancia/Strong_szotar.tsv')}
    cache, tetelek = {}, []

    def tetel(csoport, fajta, ok, lid, strong, sorszam, c, s, e, mai, uj, sef):
        versek = kozeli_versek(tahot, lista.hivatkozasok(c, mt, letezik), s, e)
        tetelek.append(dict(csoport=csoport, fajta=fajta, ok=ok, lelet=lid, strong=strong, sorszam=sorszam,
                            cimszo='%s %s' % (strong, lemma.get(strong, '')), mai=mai, uj=uj,
                            szakasz=c[:s] + '⟦HELY⟧' + c[e:], versek='\n'.join('%s: %s' % v for v in versek if v[1]),
                            sefaria=sef))

    def lelet(i, csoport, uj_csere=None):
        r = A.L[i]
        c = A.cel[r['strong'], r['sorszam']]
        s, e, mai, uj = helyben(c, r)
        h = A.H[i]
        sef = h['sefaria_idezet'] or sef_reszlet(E, h['sefaria_rid'].split('|'), c, s, e, cache)
        tetel(csoport, r['fajta'], alap[i][0], i, r['strong'], r['sorszam'], c, s, e, mai, uj_csere or uj, sef)

    hasznalt = set()
    for f in FAJTAK:
        cs = collections.defaultdict(list)
        for i in sorted(alap):
            if A.L[i]['fajta'] == f:
                cs[alap[i][0]].append(i)
        db = elosztas(cs, N_FAJTA)
        for k in OKOK:
            if db.get(k):
                v = rng.sample(cs[k], db[k])
                hasznalt.update(v)
                for i in v:
                    lelet(i, 'minta')
        print(f, 'medence', sum(map(len, cs.values())), 'mintába', {k: n for k, n in db.items() if n})
    # csali (a): a javasolt alak elrontva
    maradek = sorted(set(alap) - hasznalt)
    rng.shuffle(maradek)
    n = 0
    for i in maradek:
        if n == 20:
            break
        r = A.L[i]
        _s, _e, mai, uj = helyben(A.cel[r['strong'], r['sorszam']], r)
        rossz = M.ront(uj, rng)
        if not rossz or szavak(rossz, True) in (szavak(uj, True), szavak(mai, True)):
            continue
        lelet(i, 'csali_a', rossz)
        n += 1
    # csali (b): ma jó (a Sefariával betűre egyező, nem jelzett hely), elrontott „javítással”
    jelzett = {(r['strong'], r['sorszam']) for r in A.L.values()}
    kulcsok = sorted(k for k in A.cel if k not in jelzett and len(A.cel[k]) > 120)
    rng.shuffle(kulcsok)
    kell = {True: 12, False: 8}
    for k in kulcsok:
        if not any(kell.values()):
            break
        rids = par(k[0])[1]
        if not rids:
            continue
        c = A.cel[k]
        w = [m.span() for m in re.finditer(r'\S+', c)]
        if len(w) < 8:
            continue
        for _ in range(12):
            d = rng.choice((1, 2))
            i = rng.randrange(2, len(w) - d - 2)
            s, e = w[i][0], w[i + d - 1][1]
            mai = c[s:e]
            heb = bool(M.HEB.search(mai))
            if not kell[heb] or len(mai) < 4 or '[' in mai or (not heb and not re.search('[a-z]{4}', mai)):
                continue
            a, bal, jobb = szavak(mai, True), szavak(c[:s], True)[-2:], szavak(c[e:], True)[:2]
            if not a or len(bal) < 2 or len(jobb) < 2:
                continue
            q = ' ' + ' '.join(bal + a + jobb) + ' '
            talalt = None
            for rid in rids:
                sz = szoveg(E[rid])
                T_ = tok(sz, True)
                j = ' ' + ' '.join(x[0] for x in T_) + ' '
                p = j.find(q)
                if p >= 0:
                    p = j[:p].count(' ')
                    talalt = re.sub(r'\s+', ' ', sz[T_[max(0, p - 12)][1]:T_[min(len(T_) - 1, p + len(q.split()) + 11)][2]])
                    break
            if talalt is None:
                continue
            rossz = M.ront(mai, rng)
            if not rossz or szavak(rossz, True) == a:
                continue
            tetel('csali_b', '', '', '%s/%s' % k, k[0], k[1], c, s, e, mai, rossz, talalt)
            kell[heb] -= 1
            break
    rng.shuffle(tetelek)
    for n, x in enumerate(tetelek, 1):
        x['tid'] = 'T%03d' % n
        x['uj_betu'] = rng.choice('AB')
    json.dump(tetelek, open(A.T + '/tetelek.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    ker, akt, m = [], [], 0
    for x in tetelek:
        blokk = tetel_szoveg(x)
        if akt and m + len(blokk) > ADAG:
            ker.append(akt)
            akt, m = [], 0
        akt.append(blokk)
        m += len(blokk)
    ker.append(akt)
    json.dump([{'id': 'itelet-%03d' % j, 'szoveg': '\n'.join(a)} for j, a in enumerate(ker)],
              open(A.T + '/keresek.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print('tételek', len(tetelek), dict(collections.Counter(x['csoport'] for x in tetelek)), 'kérés', len(ker),
          'karakter', sum(len(y) for a in ker for y in a), 'verses', sum(bool(x['versek']) for x in tetelek),
          'sefaria', sum(bool(x['sefaria']) for x in tetelek))


def ab(x):
    return (x['uj'], x['mai']) if x['uj_betu'] == 'A' else (x['mai'], x['uj'])


def tetel_szoveg(x):
    a, b = ab(x)
    return ('<tetel id="%s">\n<cimszo>%s</cimszo>\n<szakasz>%s</szakasz>\n<A>%s</A>\n<B>%s</B>\n' % (
        x['tid'], x['cimszo'], x['szakasz'], a, b)
        + ('<versek>\n%s\n</versek>\n' % x['versek'] if x['versek'] else '')
        + ('<sefaria>%s</sefaria>\n' % x['sefaria'] if x['sefaria'] else '') + '</tetel>')


def api(met, ut, **k):
    import requests
    H = {'x-api-key': os.environ['PARDES_API'], 'anthropic-version': '2023-06-01', 'content-type': 'application/json'}
    r = requests.request(met, ut if ut.startswith('http') else 'https://api.anthropic.com/v1/messages' + ut, headers=H,
                         timeout=600, **k)
    if r.status_code != 200:
        print('API-hiba', r.status_code, r.text[:400])
        sys.exit(4)
    return r


def torzs(m, x):
    return {'model': m, 'system': UTASITAS, 'messages': [{'role': 'user', 'content': x['szoveg']}]}


def usage(T):
    """(költség USD, {modell: (bemenet, kimenet, tétel)}) a begyűjtött válaszokból"""
    ossz, ki = 0, collections.defaultdict(lambda: [0, 0])
    for s in (open(T + '/batchek.tsv').read().split('\n') if os.path.exists(T + '/batchek.tsv') else []):
        if not s:
            continue
        i, m = s.split('\t')[:2]
        f = '%s/%s.jsonl' % (T, i)
        if not os.path.exists(f):
            continue
        for l in open(f, encoding='utf-8').read().split('\n'):
            if l:
                q = json.loads(l)['result']
                if q['type'] == 'succeeded':
                    u = q['message']['usage']
                    ki[m][0] += u['input_tokens']
                    ki[m][1] += u['output_tokens']
    for m, (b, k) in ki.items():
        ossz += (b * AR[m][0] + k * AR[m][1]) / 1e6
    return ossz, dict(ki)


def valaszok(T):
    """{modell: {tid: {itelet, indok}}}"""
    V = collections.defaultdict(dict)
    for s in open(T + '/batchek.tsv').read().split('\n'):
        if not s:
            continue
        i, m = s.split('\t')[:2]
        for l in open('%s/%s.jsonl' % (T, i), encoding='utf-8').read().split('\n'):
            if not l:
                continue
            q = json.loads(l)['result']
            if q['type'] != 'succeeded':
                continue
            s_ = ''.join(z.get('text', '') for z in q['message']['content'] if z.get('type') == 'text')
            try:
                for o in json.loads(s_[s_.index('['):s_.rindex(']') + 1]):
                    V[m][str(o.get('id'))] = o
            except Exception:
                print('rossz JSON', m, i, q['message']['stop_reason'])
    return V


def ertekel(A):
    T, KI = A.T, A.W + '/naplok/SZOTAR_ALAP/itelet/'
    L = json.load(open(T + '/tetelek.json', encoding='utf-8'))
    V = valaszok(T)
    M_ = {'o': 'claude-opus-5-6', 's': 'claude-sonnet-5-6'}
    for x in L:
        betu = {x['uj_betu']: 'uj', 'AB'.replace(x['uj_betu'], ''): 'mai'}
        for k, m in M_.items():
            o = V[m].get(x['tid'], {})
            x[k] = betu.get(o.get('itelet'), o.get('itelet') or 'nincs_valasz')
            x[k + '_indok'] = o.get('indok', '')
    pro = ('# proveniencia: scope=próba, 420 jelzés + 40 csali az alap.tsv-ből, mag=%d | forras=claude-opus-5-6 és '
           'claude-sonnet-5-6 Message Batches (eszkozok/szotar_alap/itelet/itelet.py) | ts=2026-12-30\n' % MAG)
    tsv(KI + 'itelet.tsv', ['tid', 'csoport', 'fajta', 'ok', 'lelet', 'strong', 'sorszam', 'mai', 'uj', 'uj_betu', 'o', 's',
                            'o_indok', 's_indok'], L, pro)
    minta = [x for x in L if x['csoport'] == 'minta']

    def sor(nev, S):
        n = len(S)
        o = sum(x['o'] == 'uj' for x in S)
        s = sum(x['s'] == 'uj' for x in S)
        b = sum(x['o'] == 'uj' and x['s'] == 'uj' for x in S)
        e = sum(x['o'] == x['s'] for x in S)
        print('| %s | %d | %d (%.0f%%) | %d (%.0f%%) | %d (%.0f%%) | %d (%.0f%%) |' % (
            nev, n, o, 100 * o / n, s, 100 * s / n, b, 100 * b / n, e, 100 * e / n))
    print('| fajta/ok | n | Opus új | Sonnet új | mindkettő új | egyezés |')
    for f in FAJTAK:
        sor(f, [x for x in minta if x['fajta'] == f])
    for o in OKOK:
        sor(o, [x for x in minta if x['ok'] == o])
    sor('összes', minta)
    for k in 'os':
        print(k, 'ítéletek', dict(collections.Counter(x[k] for x in minta)))
    for g in ('csali_a', 'csali_b'):
        S = [x for x in L if x['csoport'] == g]
        for k in 'os':
            print(g, k, 'elutasított %d/%d' % (sum(x[k] != 'uj' for x in S), len(S)), dict(collections.Counter(x[k] for x in S)),
                  'rontást elfogadott:', [x['tid'] for x in S if x[k] == 'uj'])
    # várható hozam a teljes alapsokaságon, (fajta, ok) rétegenként súlyozva
    alap = [r for r in t(KI + 'alap.tsv')]
    for nev, f in (('Opus', lambda x: x['o'] == 'uj'), ('mindkettő', lambda x: x['o'] == 'uj' and x['s'] == 'uj')):
        for jelleg, szur in (('teljes alapsokaság', lambda r: True), ('kapuütközés nélkül', lambda r: not r['kapu_utkozes'])):
            ossz = collections.Counter()
            for fa in FAJTAK:
                Sf = [x for x in minta if x['fajta'] == fa]
                alt = sum(map(f, Sf)) / len(Sf)
                c = collections.Counter(r['ok'] for r in alap if r['fajta'] == fa and szur(r))
                for ok, n in c.items():
                    S = [x for x in Sf if x['ok'] == ok]
                    ossz[fa] += n * (sum(map(f, S)) / len(S) if S else alt)
            print('várható', nev, jelleg, int(sum(ossz.values())), {k: int(v) for k, v in ossz.items()})
    # független ellenőrzés: minden eltérő (legalább az egyik modell elfogadta) és fajtánként 15 egyező
    rng = random.Random(MAG + 1)
    elter = [x for x in minta if (x['o'] == 'uj') != (x['s'] == 'uj')]
    egyezo = []
    for f in FAJTAK:
        S = [x for x in minta if x['fajta'] == f and x['o'] == 'uj' and x['s'] == 'uj']
        egyezo += rng.sample(S, min(15, len(S)))
    V_ = sorted(elter + egyezo, key=lambda x: x['tid'])
    md = ['# F241-KU28.8: független ellenőrzésre (vak)', '',
          '%d tétel. Tételenként: melyik a helyes szótári szöveg a ⟦HELY⟧ helyén, A vagy B (vagy egyik sem, nem eldönthető)? '
          'A modellek ítélete az `ellenorzendo_kulcs.tsv`-ben van: a saját ítéletek előtt nem nyitandó meg.' % len(V_), '',
          '*proveniencia: scope=itelet.tsv minta-sorai | forras=eszkozok/szotar_alap/itelet/itelet.py ert; TAHOT, '
          'Sefaria-BDB helyi archívum | ts=2026-12-30*', '']
    for x in V_:
        a, b = ab(x)
        md += ['## %s (%s, %s)' % (x['tid'], x['fajta'], x['cimszo']), '', '> **Szakasz:** ' + x['szakasz'].replace('\n', ' '),
               '', '- A: `%s`' % a, '- B: `%s`' % b]
        if x['versek']:
            md += ['', '**Versek (TAHOT):**', ''] + ['- ' + v for v in x['versek'].split('\n')]
        if x['sefaria']:
            md += ['', '**Sefaria (tévedhet):** ' + x['sefaria']]
        md += ['']
    open(KI + 'ellenorzendo.md', 'w', encoding='utf-8', newline='').write('\n'.join(md))
    elterok = {x['tid'] for x in elter}
    for x in V_:
        x['miert'] = 'eltero' if x['tid'] in elterok else 'egyezo_minta'
    tsv(KI + 'ellenorzendo_kulcs.tsv', ['tid', 'miert', 'fajta', 'ok', 'lelet', 'uj_betu', 'o', 's', 'o_indok', 's_indok'],
        V_, pro)
    print('ellenőrzendő', len(V_), 'eltérő', len(elter), 'egyező', len(egyezo))
    ossz, u = usage(T)
    print('költség', ossz, u)
    for k, m in M_.items():
        b, ki_ = u[m]
        ar = (b * AR[m][0] + ki_ * AR[m][1]) / 1e6 / len(L)
        for nev, n in (('alapsokaság', len(alap)), ('kapuütközés nélkül', sum(not r['kapu_utkozes'] for r in alap))):
            print('teljes futás', m, nev, n, '%.2f USD' % (ar * n))


def halozat(T, p, arg):
    ker = json.load(open(T + '/keresek.json', encoding='utf-8'))
    if p == 'szamol':
        for m in AR:
            be = [api('POST', '/count_tokens', json=torzs(m, x)).json()['input_tokens'] for x in ker]
            json.dump(be, open('%s/token_%s.json' % (T, m), 'w'))
            print(m, 'bemenet', sum(be), 'kérés', len(ker), 'bemenet ára %.3f USD' % (sum(be) * AR[m][0] / 1e6))
    elif p == 'kuld':
        m, a, b = arg[0], int(arg[1]), int(arg[2])
        r = api('POST', '/batches', json={'requests': [{'custom_id': x['id'], 'params': dict(torzs(m, x), max_tokens=MAXT)}
                                                       for x in ker[a:b]]}).json()
        open(T + '/batchek.tsv', 'a').write('%s\t%s\t%d\t%d\n' % (r['id'], m, a, b))
        print('beküldve', r['id'], m, a, b)
    else:
        kesz = True
        for s in open(T + '/batchek.tsv').read().split('\n'):
            if not s:
                continue
            i, m = s.split('\t')[:2]
            f = '%s/%s.jsonl' % (T, i)
            if os.path.exists(f):
                continue
            r = api('GET', '/batches/' + i).json()
            print(m, i, r['processing_status'], r['request_counts'])
            if r['processing_status'] == 'ended':
                x = api('GET', r['results_url']).content.decode('utf-8')
                open(f, 'w', encoding='utf-8', newline='').write(x)
                st = collections.Counter()
                for l in x.split('\n'):
                    if l:
                        q = json.loads(l)['result']
                        st[q['message']['stop_reason'] if q['type'] == 'succeeded' else q['type']] += 1
                print('  ', dict(st))
            else:
                kesz = False
        ossz, u = usage(T)
        print('eddigi költség %.4f USD' % ossz, u)
        sys.exit(0 if kesz else 9)


if __name__ == '__main__':
    W, API, T, p = sys.argv[1:5]
    if p in ('szamol', 'kuld', 'allapot'):
        halozat(T, p, sys.argv[5:])
    else:
        A = Adat(W, API, T)
        {'alap': alap_ir, 'epit': epit, 'ert': ertekel}[p](A)
