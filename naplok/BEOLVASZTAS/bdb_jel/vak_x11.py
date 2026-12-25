"""vak_x11.py — az X11-ből kikerült (ma írhatónak számító) rövidítőjel-helyek vak mintája és kiértékelése.

  python vak_x11.py populacio --mai <a/> --eredeti <b/> --regi-allapot <mappa adat/-tal> --gyoker KLON
      -> x11_populacio.tsv (a helyek rétegezve: valodi / cellaszomszed / bizonytalan)
  python vak_x11.py minta --gyoker KLON [--lapok <mappa>] [--ujra]
      -> <lapok>/<k>/lap<k>.md + vak/kulcs_x11.tsv, vak/x11_kimaradt.tsv
  python vak_x11.py ertekel [--lapok <mappa>] [--ujra]
      <lapok>/<k>/valasz.tsv -> vak/valasz_x<k>.tsv, vak/eredmeny_x11.tsv, MERES_x11.md
A `--ki <mappa>` a repóba írt fájlok helyét írja felül (próbához). A szkript nem ítél."""
import argparse
import bisect
import collections
import datetime
import difflib
import hashlib
import os
import random
import re
import sys
import unicodedata

sys.dont_write_bytecode = True      # a csak olvasható klónba __pycache__ se kerüljön
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from kozos import ITT, cella_hash, fajl_hash, ir, szotarak, tabla  # noqa: E402

EN, FO = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
NYELVEK = ('angol', 'magyar')
MAG = 2381
N_MINTA, N_X11V, N_VALODI, N_KONTROLL, LAPMERET = 50, 60, 50, 12, 65
SZOMSZEDOS = ('megelozo', 'kovetkezo')     # valódi szomszéd szóval versengő tétel
TIPUSOK = SZOMSZEDOS + ('jel_helye', 'nem_kepezheto')
KUSZOB, MIN_ITELT = 98, 50
LAPOK = os.path.expanduser('~/.pardes/ki23_7/vak8')
VALASZOK = ('1', '2', 'egyik_sem', 'nem_dont')
MAI_FEJ = ['csoport', 'tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'kornyezet', 'tanu', 'cella_hash']
KULCS_FEJ = ['azon', 'minta', 'csoport', 'reteg', 'nyelv', 'helyes', 'kontroll', 'alt_tipus', 'lap', 'strong', 'kulcs', 'elofordulas',
             'regi', 'uj', 'kornyezet', 'lap_kornyezet', 'alak1', 'alak2']
_LATIN = re.compile(r'[A-Za-zÀ-ɏ]+|\d+')


def nyelv_(t):
    return 'angol' if t == EN else 'magyar'


def importal(nev, gyoker):
    """A jelek.py / vak_minta2.py importkor argparse-t futtat: a saját --gyoker-ével töltjük be."""
    regi, sys.argv = sys.argv, [nev, '--gyoker', gyoker]
    try:
        return __import__(nev)
    finally:
        sys.argv = regi


def cellak(gyoker):
    """{(tábla, kulcs): cellaszöveg} a jelek.py kulcsképzésével."""
    ki = {}
    for r in szotarak(gyoker, EN):
        ki[(EN, 'strong=%s|sorszam=%s' % (r['strong'], r['sorszam']))] = r['szoveg']
    for r in szotarak(gyoker, FO):
        if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu':
            ki[(FO, 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu' % (
                r['strong'], r['entry_id'], r['jelentes_szam']))] = r['forditas_hu']
    return ki


# ---------------------------------------------------------------- populacio

class Cella:
    """Egy cella a latin szavak/számok szerint hézagokra bontva; a hely megfeleltetése a két oldal hézagai között."""

    def __init__(self, s, G):
        self.s, self.G = s, G
        m = list(_LATIN.finditer(s))
        self.szavak = [x.group(0) for x in m]
        self.kezd = [x.start() for x in m]
        self.veg = [x.end() for x in m]
        self.gereses = [i for i, c in enumerate(s) if c == G]

    def hezag(self, i):
        """Az (i-1). és az i. latin szó közti szakasz határai; i: 0 … len(szavak)."""
        return (self.veg[i - 1] if i else 0), (self.kezd[i] if i < len(self.szavak) else len(self.s))

    def melyik(self, poz):
        return bisect.bisect_right(self.veg, poz)

    def jelek(self, i):
        if not 0 <= i <= len(self.szavak):
            return []
        a, b = self.hezag(i)
        return [g for g in self.gereses if a <= g < b]


def parositas(x, y):
    m = {}
    for a, b, n in difflib.SequenceMatcher(None, x.szavak, y.szavak, autojunk=False).get_matching_blocks():
        for k in range(n):
            m[a + k] = b + k
    return m


def heber(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if 'א' <= c <= 'ת')   # az előre összetett alakok (שׁ) miatt NFD


def szomszedok(c, g):
    """A jel előtti és utáni héber szó mássalhangzói (a jel két oldala)."""
    elotte = re.findall('[א-ת֑-ׇ]+', unicodedata.normalize('NFD', c.s[max(0, g - 40):g]))
    utana = re.findall('[א-ת֑-ׇ]+', unicodedata.normalize('NFD', c.s[g + 1:g + 41]))
    return (heber(elotte[-1]) if elotte else ''), (heber(utana[0]) if utana else '')


def megfelel(x, g, y, m):
    """Az `x` cella `g` jelének párja `y`-ban. -> (y-jel vagy None, y-hézag vagy None, indok)."""
    i = x.melyik(g)
    e = -1 if i == 0 else m.get(i - 1)
    u = len(y.szavak) if i == len(x.szavak) else m.get(i)
    if e is None or u is None or u != e + 1:
        return None, None, 'a szomszédos latin szavak nem feleltethetők meg'
    xj, yj = x.jelek(i), y.jelek(u)
    if len(xj) != len(yj):
        return None, u, 'a hézagban eltér a jelek száma (%d / %d)' % (len(xj), len(yj))
    n = xj.index(g)
    a, b = x.hezag(i)
    c, d = y.hezag(u)
    if heber(x.s[a:b]) != heber(y.s[c:d]) and szomszedok(x, g) != szomszedok(y, yj[n]):
        return None, u, 'a hézag héber szövege és a jel szomszédai eltérnek'
    return yj[n], u, 'egyértelmű'


def kozel(c, u, kj):
    """Van-e ket_jel-hely a `c` cella u. hézagában vagy a két szomszédosban."""
    return any(set(c.jelek(u + e)) & kj for e in (-1, 0, 1))


def ket_jelek(J, c):
    """A cella ket_jel-helyeinek elülső jelei."""
    ki = set()
    if c.G not in c.s:
        return ki
    for _n, k, v, _u, _x in J.geres_helyek(c.s)[0]:
        if J.ket_jel(c.s, k, v):
            ki.add(c.s.find(c.G, k, v))
    return ki


def populacio(a):
    J = importal('jelek', a.gyoker)
    G = J.G
    _f, A = tabla(a.mai, 'jel_valtozasok.tsv')
    _f, B = tabla(a.eredeti, 'jel_nyitott.tsv')
    if _f != MAI_FEJ:
        sys.exit('HIBA: váratlan fejléc: %s' % _f)
    for mappa, nev in ((a.mai, 'jel_valtozasok.tsv'), (a.eredeti, 'jel_nyitott.tsv')):
        with open(os.path.join(mappa, nev), encoding='utf-8') as f:
            elso = f.readline()
        for rel in (EN, FO):
            if '%s@%s' % (rel, fajl_hash(a.gyoker, rel)[:12]) not in elso:
                sys.exit('HIBA: a(z) %s/%s nem a --gyoker mai %s táblájából készült' % (mappa, nev, rel))
    x11 = {tuple(r[1:7]) for r in B if r[0].startswith('X11')}
    pop = [r for r in A if tuple(r[1:7]) in x11]

    mai, regi = cellak(a.gyoker), cellak(a.regi_allapot)
    mai_c, regi_c, par = {}, {}, {}

    def ketto(kulcs):
        if kulcs not in par:
            mai_c[kulcs], regi_c[kulcs] = Cella(mai[kulcs], G), Cella(regi[kulcs], G)
            par[kulcs] = (parositas(mai_c[kulcs], regi_c[kulcs]), parositas(regi_c[kulcs], mai_c[kulcs]))
        return mai_c[kulcs], regi_c[kulcs], par[kulcs]

    sorok, indokok = [], collections.Counter()
    regi_ket = {}
    for r in pop:
        d = dict(zip(MAI_FEJ, r))
        kulcs = (d['tabla'], d['kulcs'])
        if cella_hash(mai[kulcs]) != d['cella_hash']:
            sys.exit('HIBA: elavult cella: %s %s' % kulcs)
        helyek = [m.start() for m in re.finditer(re.escape(d['regi']), mai[kulcs])]
        k = helyek[int(d['elofordulas']) - 1]
        g = mai[kulcs].find(G, k, k + len(d['regi']))
        if kulcs not in regi:
            reteg, indok = 'bizonytalan', 'a cella a régi állapotban nincs meg'
        elif g < 0:
            reteg, indok = 'bizonytalan', 'a helyben nincs jel'
        else:
            x, y, (m, _v) = ketto(kulcs)
            if kulcs not in regi_ket:
                regi_ket[kulcs] = ket_jelek(J, y)
            kj = regi_ket[kulcs]
            yg, u, indok = megfelel(x, g, y, m)
            if yg is not None:
                reteg = 'valodi' if yg in kj else 'cellaszomszed'
            elif u is not None and not kozel(y, u, kj):
                reteg, indok = 'cellaszomszed', 'a régi cella megfelelő hézagában és a szomszédaiban nincs ket_jel-hely'
            else:
                reteg = 'bizonytalan'
        indokok[(reteg, indok)] += 1
        sorok.append(r + [reteg])

    # a régi ket_jel-helyek sorsa a mai cellákban (minden cella, nem csak a populációé)
    sors = collections.Counter()
    for kulcs, s in regi.items():
        if G not in s:
            continue
        ny = nyelv_(kulcs[0])
        kj = ket_jelek(J, Cella(s, G))
        if not kj:
            continue
        if mai.get(kulcs) == s:
            sors[(ny, 'megmaradt')] += len(kj)
            continue
        if kulcs not in mai:
            sors[(ny, 'bizonytalan')] += len(kj)
            continue
        x, y, (_m, v) = ketto(kulcs)
        mkj = ket_jelek(J, x)
        for g in kj:
            mg, u, _i = megfelel(y, g, x, v)
            if mg is not None:
                sors[(ny, 'megmaradt' if mg in mkj else 'eltunt')] += 1
            else:       # ha a mai hézagban és a szomszédaiban nincs ket_jel-hely, a régi hely biztosan eltűnt
                sors[(ny, 'eltunt' if u is not None and not kozel(x, u, mkj) else 'bizonytalan')] += 1

    forras = 'vak_x11.py populacio + a/jel_valtozasok.tsv ∩ b/jel_nyitott.tsv (X11) + ' + ', '.join(
        '%s@%s (régi: %s)' % (rel, fajl_hash(a.gyoker, rel)[:12], fajl_hash(a.regi_allapot, rel)[:12]) for rel in (EN, FO))
    os.makedirs(a.ki, exist_ok=True)
    ir(os.path.join(a.ki, 'x11_populacio.tsv'), 'az X11-ből kikerült mai jelöltek, angol és magyar réteg',
       MAI_FEJ + ['retegek'], sorok, forras)
    print('populáció: %d hely' % len(sorok))
    db = collections.Counter((nyelv_(r[1]), r[-1]) for r in sorok)
    for ny in NYELVEK:
        print('  %s: %d — %s' % (ny, sum(v for k, v in db.items() if k[0] == ny),
                                ', '.join('%s %d' % (t, db[(ny, t)]) for t in ('valodi', 'cellaszomszed', 'bizonytalan'))))
    for (reteg, indok), n in sorted(indokok.items()):
        print('  indok: %s — %s: %d' % (reteg, indok, n))
    print('régi ket_jel-helyek sorsa a mai cellákban:')
    for ny in NYELVEK:
        t = {k: sors[(ny, k)] for k in ('megmaradt', 'eltunt', 'bizonytalan')}
        print('  %s: összes %d, ma is ket_jel %d, eltűnt %d, nem dönthető %d' % (ny, sum(t.values()), t['megmaradt'], t['eltunt'],
                                                                             t['bizonytalan']))
    print('  eltűnt összesen: %d (nem dönthető: %d)' % (sum(sors[(n, 'eltunt')] for n in NYELVEK),
                                                     sum(sors[(n, 'bizonytalan')] for n in NYELVEK)))


# ---------------------------------------------------------------- minta

def minta(a):
    kulcs_ut = os.path.join(a.ki, 'vak', 'kulcs_x11.tsv')
    kiadott = [os.path.join(d, f) for d, _a, fs in os.walk(a.lapok) for f in fs]
    if any(os.path.basename(f) == 'valasz.tsv' for f in kiadott):
        sys.exit('HIBA: a lapok mappájában már van valasz.tsv: a lapokat nem írom felül: %s' % a.lapok)
    if (os.path.exists(kulcs_ut) or kiadott) and not a.ujra:
        sys.exit('HIBA: a kulcs_x11.tsv vagy a lapok már megvannak: kiadott lapot nem írok felül (--ujra nélkül)')
    V = importal('vak_minta2', a.gyoker)
    import vak_iteletek as VI
    itelt = VI.iteletek()
    pop = szotarak(a.ki, 'x11_populacio.tsv')
    rnd = random.Random(MAG)

    def itelt_(r):
        x = itelt.get((r['kulcs'], r['elofordulas'], r['regi'], r['uj']))
        return bool(x) and x[1] == r['kornyezet']

    def kepez(r):
        st, sz, s = V.cella(r['tabla'], r['kulcs'])
        if cella_hash(s) != r['cella_hash']:
            sys.exit('HIBA: elavult cella: %s' % r['kulcs'])
        k = [m.start() for m in re.finditer(re.escape(r['regi']), s)][int(r['elofordulas']) - 1]
        x = V.tetel(st, sz, s, k, k + len(r['regi']), r['uj'], r['csoport'])
        if not x:
            return None, 'a V.tetel nem képez tételt'
        _korny, helyes, masik, _tip = x
        if helyes == masik:
            return None, 'a két alak azonos'
        szavak = set(re.findall('(%s)%s' % (V.SZO, V.G), r['uj']))
        if szavak and not any(w + V.G in helyes for w in szavak):
            return None, 'a helyesnek képzett alak nem az `uj` szavára teszi a jelet'
        return (st, sz, s, k, x), ''

    tetelek, kimaradt, merleg, tipusok = [], [], [], []
    rnd_p = random.Random(MAG + 1)      # külön forrás: a véletlen 50 és az X11V húzása változatlan marad
    for ny in NYELVEK:
        sorok = [r for r in pop if nyelv_(r['tabla']) == ny]
        szabad = [r for r in sorok if not itelt_(r)]
        rnd.shuffle(szabad)
        kepzett = {id(r): kepez(r) for r in sorok}
        tip = {k: (x[4][3] if x else 'nem_kepezheto') for k, (x, _m) in kepzett.items()}
        for t in TIPUSOK:
            tipusok.append([ny, t, sum(tip[id(r)] == t for r in sorok), sum(tip[id(r)] == t and itelt_(r) for r in sorok),
                            sum(tip[id(r)] == t for r in szabad)])

        def huz(csop, lista, kell, veve):
            ki, n = [], 0
            for r in lista:
                if n == kell:
                    break
                if id(r) in veve:
                    continue
                x, miert = kepzett[id(r)]
                if not x:
                    kimaradt.append([csop, ny, r['retegek'], r['csoport'], r['tabla'], r['kulcs'], r['elofordulas'], r['regi'], r['uj'],
                                     miert])
                    veve.add(id(r))
                    continue
                veve.add(id(r))
                n += 1
                ki.append((r, x))
            return ki

        veve = set()
        veletlen = huz('veletlen', szabad, N_MINTA, veve)
        lista_v = [r for r in szabad if r['retegek'] != 'cellaszomszed' and id(r) not in veve]
        rnd.shuffle(lista_v)
        x11v = huz('X11V', lista_v, N_X11V, veve)
        # X11P: a véletlen 50 mellé a valódi kétválasztósakból pótlás; a húzás a véletlen 50-en kívüli egész halmazból megy
        # (az X11V-sorokat is beleértve), így a kettő együtt egyszerű véletlen minta a kétválasztós helyekből
        megvan = sum(tip[id(r)] in SZOMSZEDOS for r, _x in veletlen)
        lista_p = [r for r in szabad if tip[id(r)] in SZOMSZEDOS]
        rnd_p.shuffle(lista_p)
        x11p = huz('X11P', lista_p, max(0, N_VALODI - megvan), {id(r) for r, _x in veletlen})
        atvett = {id(r) for r, _x in x11p}
        x11v = [(r, x) for r, x in x11v if id(r) not in atvett]
        for csop, lista, o in (('veletlen', veletlen, len(szabad)), ('X11V', x11v, len(lista_v)),
                               ('X11P', x11p, len(lista_p) - megvan)):
            for r, x in lista:
                tetelek.append(x + ({'minta': csop, 'csoport': r['csoport'], 'reteg': r['retegek'], 'nyelv': ny, 'kontroll': 'nem',
                                     'kulcs': r['kulcs'], 'elof': r['elofordulas'], 'regi': r['regi'], 'uj': r['uj'],
                                     'kornyezet': r['kornyezet']},))
            merleg.append((ny, csop, len(lista), o))
        print('%s: populáció %d, ebből már vakon ítélt (kihagyva) %d' % (ny, len(sorok), len(sorok) - len(szabad)))

    foglalt = {(r['kulcs'], r['regi']) for r in pop}
    jeloltek = V.kontrollok()
    rnd.shuffle(jeloltek)
    kdb = collections.Counter()
    # a kontroll a lapok tételeinek legalább 10%-a (k >= n/9), nyelvenként fele-fele, mind valódi szomszéddal
    kell_k = max(N_KONTROLL, -(-len(tetelek) // 9))
    kell_k += kell_k % 2
    for tabla_, kulcs, g, szo in jeloltek:
        ny = nyelv_(tabla_)
        if kdb[ny] == kell_k // 2 or (kulcs, szo + V.G) in foglalt:
            continue
        st, sz, s = V.cella(tabla_, kulcs)
        x = V.tetel(st, sz, s[:g] + s[g + 1:], g - len(szo), g, szo + V.G, 'G2' if rnd.random() < 0.5 else 'G1')
        if not x or x[3] == 'jel_helye' or x[1] == x[2]:
            continue
        kdb[ny] += 1
        tetelek.append((st, sz, s, g, x, {'minta': 'kontroll', 'csoport': 'KONTROLL', 'reteg': '-', 'nyelv': ny, 'kontroll': 'igen',
                                          'kulcs': kulcs, 'elof': str(s[:g].count(V.G) + 1), 'regi': szo + V.G, 'uj': szo + V.G,
                                          'kornyezet': '-'}))
    if sum(kdb.values()) < kell_k:
        sys.exit('HIBA: csak %d kontroll képezhető' % sum(kdb.values()))

    rnd.shuffle(tetelek)
    lapszam = max(1, (len(tetelek) + LAPMERET - 1) // LAPMERET)
    lapok, kulcsok = [[] for _ in range(lapszam)], []
    egysor = lambda x: re.sub(r'\s+', ' ', x)  # noqa: E731
    for i, (st, sz, s, k, (korny, helyes, masik, tip), m) in enumerate(tetelek):
        az = hashlib.sha1(('%s|%s|%s|%s|x11' % (m['kulcs'], m['elof'], m['regi'], m['kontroll'])).encode('utf-8')).hexdigest()[:10]
        par = [helyes, masik]
        rnd.shuffle(par)
        idezet = ''.join('- idézett vers (%s): %s\n' % x for x in V.vers(st, sz, s, k))
        lapok[i % lapszam].append('### %s\n- szócikk: %s %s\n- környezet: %s\n%s- 1: %s\n- 2: %s\n' % (
            az, st, V.LEM.get(st, ''), egysor(korny), idezet, egysor(par[0]), egysor(par[1])))
        kulcsok.append([az, m['minta'], m['csoport'], m['reteg'], m['nyelv'], str(par.index(helyes) + 1), m['kontroll'], tip,
                        str(i % lapszam + 1), st, m['kulcs'], m['elof'], m['regi'], m['uj'], m['kornyezet'], egysor(korny),
                        egysor(par[0]), egysor(par[1])])
    if len({x[0] for x in kulcsok}) != len(kulcsok):
        sys.exit('HIBA: ütköző azonosító')

    if a.ujra:
        for f in kiadott:
            if re.fullmatch(r'lap\d+\.md', os.path.basename(f)):
                os.remove(f)
    for i, l in enumerate(lapok, 1):
        mappa = os.path.join(a.lapok, str(i))
        os.makedirs(mappa, exist_ok=True)
        with open(os.path.join(mappa, 'lap%d.md' % i), 'w', encoding='utf-8', newline='\n') as f:
            f.write(V.FEJ % ('%d. lap, %d tétel' % (i, len(l))) + '\n'.join(l))
    os.makedirs(os.path.join(a.ki, 'vak'), exist_ok=True)
    forras = 'vak_x11.py minta (mag=%d) + x11_populacio.tsv@%s' % (MAG, fajl_hash(a.ki, 'x11_populacio.tsv')[:12])
    ir(kulcs_ut, 'az X11-ből kikerült helyek vak mintája és kontrollja', KULCS_FEJ, kulcsok, forras)
    ir(os.path.join(a.ki, 'vak', 'x11_kimaradt.tsv'), 'a mintába húzott, de tételként nem képezhető helyek',
       ['minta', 'nyelv', 'reteg', 'csoport', 'tabla', 'kulcs', 'elofordulas', 'regi', 'uj', 'ok'], kimaradt, forras)
    ir(os.path.join(a.ki, 'vak', 'x11_tipusok.tsv'), 'a populáció a másik alak típusa szerint',
       ['nyelv', 'alt_tipus', 'populacio', 'itelt', 'huzhato'], tipusok, forras)
    print('populáció típusonként (nyelv, típus: összes / ebből már ítélt / húzható):')
    for ny, t, o, i_, h in tipusok:
        print('  %s %s: %d / %d / %d' % (ny, t, o, i_, h))
    for ny, csop, n, o in merleg:
        print('  %s %s: %d tétel (%d húzható sorból)' % (ny, csop, n, o))
    db = collections.Counter((r[4], r[1], r[3]) for r in kulcsok)
    for k, n in sorted(db.items()):
        print('    %s %s %s: %d' % (k + (n,)))
    print('kontroll: %d (%s); kimaradt: %d' % (sum(kdb.values()), dict(kdb), len(kimaradt)))
    for i, l in enumerate(lapok, 1):
        print('lap: %s — %d tétel' % (os.path.join(a.lapok, str(i), 'lap%d.md' % i), len(l)))


# ---------------------------------------------------------------- ertekel

def valaszok(a, K):
    """Beolvas és ellenőriz minden lapot, mielőtt bármit írna."""
    A, hibak, nyers = {}, [], {}
    for lap in sorted({k['lap'] for k in K}, key=int):
        ut = os.path.join(a.lapok, lap, 'valasz.tsv')
        if not os.path.exists(ut):
            hibak.append('%s. lap: hiányzik: %s' % (lap, ut))
            continue
        with open(ut, encoding='utf-8-sig', newline='') as f:
            szoveg = f.read().replace('\r\n', '\n')
        nyers[lap] = szoveg
        kell = {k['azon'] for k in K if k['lap'] == lap}
        latott = set()
        for n, sor in enumerate(szoveg.split('\n'), 1):
            if not sor.strip() or sor.startswith('#') or (n == 1 and sor.startswith('azon\t')):
                continue
            m = sor.split('\t')
            az = m[0].strip()
            v = m[1].strip() if len(m) > 1 else ''
            if az not in kell:
                hibak.append('%s. lap %d. sor: ismeretlen azonosító: %r' % (lap, n, az))
            elif az in latott:
                hibak.append('%s. lap %d. sor: kettőzött azonosító: %s' % (lap, n, az))
            elif v not in VALASZOK:
                hibak.append('%s. lap %d. sor: érvénytelen válasz: %r' % (lap, n, v))
            else:
                A[az] = (v, ' '.join(x.strip() for x in m[2:]).strip())
            latott.add(az)
        for az in sorted(kell - latott):
            hibak.append('%s. lap: hiányzó azonosító: %s' % (lap, az))
    if hibak:
        sys.exit('HIBA: a válaszok nem értékelhetők, semmit nem írtam:\n  ' + '\n  '.join(hibak))
    return A, nyers


def arany(sorok):
    n = len(sorok)
    h = sum(r['egyezik'] == 'igen' for r in sorok)
    return h, n, ('%.1f%%' % (100.0 * h / n) if n else 'n/a')


def ertekel(a):
    K = szotarak(a.ki, os.path.join('vak', 'kulcs_x11.tsv'))
    A, nyers = valaszok(a, K)
    for lap, szoveg in nyers.items():
        hova = os.path.join(a.ki, 'vak', 'valasz_x%s.tsv' % lap)
        if os.path.exists(hova) and not a.ujra:
            with open(hova, encoding='utf-8', newline='') as f:
                if f.read() != szoveg:
                    sys.exit('HIBA: a meglévő másolat eltér a válaszfájltól (--ujra nélkül nem írom felül): %s' % hova)
    for lap, szoveg in nyers.items():
        with open(os.path.join(a.ki, 'vak', 'valasz_x%s.tsv' % lap), 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)
    for k in K:
        k['valasz'], k['indok'] = A[k['azon']]
        k['egyezik'] = 'igen' if k['valasz'] == k['helyes'] else 'nem'
    forras = 'vak_x11.py ertekel + vak/kulcs_x11.tsv@%s + vak/valasz_x*.tsv' % fajl_hash(a.ki, 'vak/kulcs_x11.tsv')[:12]
    fej = KULCS_FEJ + ['valasz', 'egyezik', 'indok']
    ir(os.path.join(a.ki, 'vak', 'eredmeny_x11.tsv'), 'az X11-ből kikerült helyek vak ítéletei', fej, [[k[n] for n in fej] for k in K], forras)

    md = ['# X11 — az X11-ből kikerült rövidítőjel-helyek vak mintája (a `vak_x11.py ertekel` állítja elő; kézzel nem szerkeszthető)', '',
          '# proveniencia: scope=az X11-ből kikerült helyek vak mintája, angol és magyar | forras=%s | ts=%s' % (forras, datetime.date.today()),
          '']
    pop = szotarak(a.ki, 'x11_populacio.tsv')
    T = szotarak(a.ki, os.path.join('vak', 'x11_tipusok.tsv'))
    reteg = collections.Counter(r['retegek'] for r in pop)
    md += ['**A populáció %d helyéből %d volt maga is régi `ket_jel`-hely** (cellaszomszéd: %d, nem dönthető: %d): a minta túlnyomórészt '
           'olyan helyeket mér, amelyek csak a megváltozott cella azonos alakja miatt számítottak X11-nek.'
           % (len(pop), reteg['valodi'], reteg['cellaszomszed'], reteg['bizonytalan']), '',
           '## Kettős mérce (nyelvenként mindkettő kell; küszöb ≥%d%%; `nem_dont` és `egyik_sem` nem helyes)' % KUSZOB, '',
           '- **véletlen**: a véletlen minta, legalább %d ítélt;' % MIN_ITELT,
           '- **kétválasztós**: a véletlen minta valódi szomszéddal versengő tételei + `X11P`, legalább %d ítélt (vagy mind, ha a '
           'még nem ítélt ilyen hely ennél kevesebb).' % N_VALODI, '',
           '| nyelv | véletlen: helyes/ítélt | arány | | kétválasztós: helyes/ítélt | arány | | mérce |', '|---|---|---|---|---|---|---|---|']
    for ny in NYELVEK:
        kell = min(N_VALODI, sum(int(r['huzhato']) for r in T if r['nyelv'] == ny and r['alt_tipus'] in SZOMSZEDOS))
        sor, jo = [], []
        for halmaz, legalabb in (([k for k in K if k['nyelv'] == ny and k['minta'] == 'veletlen'], MIN_ITELT),
                                 ([k for k in K if k['nyelv'] == ny and k['minta'] in ('veletlen', 'X11P')
                                   and k['alt_tipus'] in SZOMSZEDOS], kell)):
            h, n, ar = arany(halmaz)
            jo.append(n > 0 and n >= legalabb and h * 100 >= KUSZOB * n)
            sor += ['%d/%d' % (h, n), ar, 'eléri' if jo[-1] else 'nem éri el']
        md.append('| %s | %s | %s |' % (ny, ' | '.join(sor), '**eléri**' if all(jo) else '**nem éri el**'))
    md += ['', '## A populáció a másik alak típusa szerint', '', '| nyelv | típus | összes | már ítélt | húzható |', '|---|---|---|---|---|']
    md += ['| %s | %s | %s | %s | %s |' % (r['nyelv'], r['alt_tipus'], r['populacio'], r['itelt'], r['huzhato']) for r in T]
    for cim, mezok in (('Csoportonként (minta, jelcsoport)', ('minta', 'csoport')), ('Rétegenként (minta, réteg)', ('minta', 'reteg')),
                       ('A másik alak típusa szerint (`jel_helye`: nincs szomszéd héber szó, a tétel könnyű)', ('minta', 'alt_tipus'))):
        md += ['', '## ' + cim, '', '| nyelv | %s | %s | helyes/ítélt | arány |' % mezok, '|---|---|---|---|---|']
        cs = collections.defaultdict(list)
        for k in K:
            if k['kontroll'] == 'nem':
                cs[(k['nyelv'],) + tuple(k[m] for m in mezok)].append(k)
        for kk in sorted(cs):
            md.append('| %s | %s | %s | %d/%d | %s |' % (kk + arany(cs[kk])))
    md += ['', '## Rétegenként, minden minta együtt (nem véletlen minta: tájékoztató)', '', '| nyelv | réteg | helyes/ítélt | arány |',
           '|---|---|---|---|']
    for ny in NYELVEK:
        for t in ('valodi', 'cellaszomszed', 'bizonytalan'):
            md.append('| %s | %s | %d/%d | %s |' % ((ny, t) + arany([k for k in K if k['nyelv'] == ny and k['reteg'] == t])))
    md += ['', '## Kontroll', '', '| nyelv | helyes/ítélt | arány |', '|---|---|---|']
    for ny in NYELVEK:
        md.append('| %s | %d/%d | %s |' % ((ny,) + arany([k for k in K if k['nyelv'] == ny and k['kontroll'] == 'igen'])))
    rossz = [k for k in K if k['egyezik'] == 'nem']
    md += ['', '## Nem egyező tételek (%d)' % len(rossz)]
    for k in sorted(rossz, key=lambda k: (k['kontroll'], k['nyelv'], k['minta'], k['strong'], k['azon'])):
        md += ['', '### %s — %s, %s, %s, %s, réteg: %s' % (k['azon'], k['strong'], k['nyelv'], k['minta'], k['csoport'], k['reteg']), '',
               '- hely: `%s`, előfordulás %s' % (k['kulcs'], k['elofordulas']),
               '- környezet: %s' % k['lap_kornyezet'],
               '- 1: %s%s' % (k['alak1'], ' (a kulcs szerinti)' if k['helyes'] == '1' else ''),
               '- 2: %s%s' % (k['alak2'], ' (a kulcs szerinti)' if k['helyes'] == '2' else ''),
               '- válasz: %s' % k['valasz'],
               '- indok: %s' % (k['indok'] or '—')]
    with open(os.path.join(a.ki, 'MERES_x11.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(md) + '\n')
    print('\n'.join(md[:md.index('## Kontroll') + 8]))
    print('nem egyező: %d; napló: %s' % (len(rossz), os.path.join(a.ki, 'MERES_x11.md')))


def fo():
    p = argparse.ArgumentParser(description=__doc__)
    al = p.add_subparsers(dest='parancs', required=True)
    x = al.add_parser('populacio')
    for n in ('--mai', '--eredeti', '--regi-allapot', '--gyoker'):
        x.add_argument(n, required=True)
    y = al.add_parser('minta')
    y.add_argument('--gyoker', required=True)
    z = al.add_parser('ertekel')
    for q in (x, y, z):
        q.add_argument('--ki', default=ITT)
    for q in (y, z):
        q.add_argument('--lapok', default=LAPOK)
        q.add_argument('--ujra', action='store_true')
    a = p.parse_args()
    for n in ('mai', 'eredeti', 'regi_allapot', 'gyoker', 'ki', 'lapok'):
        if getattr(a, n, None):
            setattr(a, n, os.path.abspath(getattr(a, n)))
    {'populacio': populacio, 'minta': minta, 'ertekel': ertekel}[a.parancs](a)


if __name__ == '__main__':
    fo()
