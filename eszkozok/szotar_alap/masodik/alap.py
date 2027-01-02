"""F241-KU28.9 (A): a 2. javításadag alapja az 1. adag utáni szövegre: alap.py <W> <api> <T>

Bemenet: naplok/SZOTAR_ALAP/itelet/alap.tsv (11 096 jelzés), leletek.tsv, az 1. adag naplója. Kimenet a
naplok/SZOTAR_ALAP/masodik/ alá: alap.tsv (megítélendő cserék; egy sor egy vagy több összevont jelzés) és elbiralt.tsv
(ami kimarad, okkal). A T munkamappába csak a tiltólista-próba listája kerül. Adattáblát nem ír. TSV: split/join."""
import collections
import difflib
import functools
import hashlib
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
for _d in ('itelet', 'beiras', 'olvaso', os.path.join('..', 'beolvaszto')):
    sys.path.insert(0, os.path.join(ITT, '..', _d))
import beolvaszt as B  # noqa: E402
import helyhez_kot as HK  # noqa: E402
import itelet as I  # noqa: E402
import lista  # noqa: E402
import minta_epit as M  # noqa: E402
import szures  # noqa: E402
import tilto_elo  # noqa: E402

t = HK.t
KI = '/naplok/SZOTAR_ALAP/masodik/'
LANC = 'sef_opus_bdb'
SZOMSZED = 200                          # a szomszéd szakaszokból átvett jelek
HELY_MAX = 40                           # ennyi megnézett hely kerül a `regi_proba` mezőbe
ROGZITETT = ('teszt_minta', 'tiltolista', 'kapu50', 'kapu49', 'nyitott_minta', 'mar_beirva', 'elutasitott_sorra_epul')
JELTABLA = {'¹': 'ā', '¥': 'ū', '¢': 'ē', '³': 'ǧ', '±': 'ʿ', '°': 'ʾ', 'ƒ': 'ṣ', '‡': 'ḳ', '‰': 'ṭ', '—': 'ḫ'}
OSZLOPOK = ('id', 'leletek', 'fajta', 'strong', 'sorszam', 'kezdet', 'cella_sha1', 'regi', 'uj', 'ut', 'kezi', 'helyek',
            'sefaria_allapot', 'sefaria_rid', 'sefaria_idezet')
KINT = ('id', 'allapot', 'ok', 'fajta', 'strong', 'sorszam', 'regi', 'uj', 'reszlet')


def sha(s):
    return hashlib.sha1(s.encode('utf-8')).hexdigest()[:12]


# --- a jelzések áthelyezése a mai szövegre -------------------------------------------------------------------------
def muveletek(a, b, el=0):
    """[(kezdet, vég, új szöveg)]: az a -> b változás elemi lépései, `el` eltolással"""
    return [(el + i1, el + i2, b[j1:j2]) for op, i1, i2, j1, j2 in
            difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op != 'equal']


def visszaallit(mai, cserek):
    """(az 1. adag előtti szöveg, a mai szöveg jeleinek régi helye vagy -1)"""
    regi = mai
    for r in reversed(cserek):
        p = int(r['pozicio'])
        assert regi[p:p + len(r['uj'])] == r['uj'], r['azon']
        regi = regi[:p] + r['regi'] + regi[p + len(r['uj']):]
    eredet = list(range(len(regi)))
    for r in cserek:
        p = int(r['pozicio'])
        for a, b, uj in reversed(muveletek(r['regi'], r['uj'], p)):
            eredet[a:b] = [-1] * len(uj)
    assert len(eredet) == len(mai)
    return regi, eredet


def athelyez(regi, mai, eredet, hol, muv):
    """egy régi művelet a mai szövegen: (kezdet, vég, új), 'kesz' (már beírva) vagy None (az 1. adag mást írt ide).
    `hol`: régi hely -> mai hely a megmaradt jelekre"""
    a, b, uj = muv
    i = a - 1
    while i >= 0 and i not in hol:
        i -= 1
    j = b
    while j < len(regi) and j not in hol:
        j += 1
    k, v = hol[i] + 1 if i >= 0 else 0, hol[j] if j < len(regi) else len(mai)
    if mai[k:v] == regi[i + 1:a] + uj + regi[b:j]:
        return 'kesz'
    if i == a - 1 and j == b and mai[k:v] == regi[a:b]:
        return k, v, uj
    return None


def _betuk(s):
    """[(alapjel, rendezett mellékjelek, kezdet, vég)]: a szöveg betűnként, a mellékjelek sorrendjétől függetlenül"""
    ki = []
    for i, ch in enumerate(s):
        for x in unicodedata.normalize('NFD', ch):
            if ki and unicodedata.combining(x):
                ki[-1] = (ki[-1][0], tuple(sorted(ki[-1][1] + (x,))), ki[-1][2], i + 1)
            else:
                ki.append((x, (), i, i + 1))
    return ki


def pontos_hely(c, idezet, k):
    """a jelzés idézetének pontos (kezdet, vég) helye a `k` közelében, betűhatáron; None, ha nem áll a szövegben. A leletek
    `kozelito` helye egy-két jellel elcsúszhat, és ott a javítás mellé a régi szélső jel is bent maradna."""
    a, b = _betuk(c), _betuk(idezet)
    for alak in (lambda x: x[:2], lambda x: x[0]):          # előbb mellékjelre pontosan, aztán alapjelre
        x, y = [alak(z) for z in a], [alak(z) for z in b]
        jo = [i for i in range(len(x) - len(y) + 1) if x[i] == y[0] and x[i:i + len(y)] == y]
        if jo:
            i = min(jo, key=lambda i: abs(a[i][2] - k))
            return a[i][2], a[i + len(y) - 1][3]
    return None


def szohatar(c, s, e):
    if s == e:                                  # puszta beszúrás két szóköz közt: az előző szó is kell
        while s > 0 and c[s - 1].isspace():
            s -= 1
    while s > 0 and not c[s - 1].isspace():
        s -= 1
    while e < len(c) and not c[e].isspace():
        e += 1
    return s, e


def osszevon(c, lel):
    """`lel`: {id: műveletek a mai szövegen}. -> [(kezdet, vég, új, [id…])], {kimaradt id: a nyertes id}
    Az átfedő (szóhatárig tágított) jelzések egy cserévé olvadnak. Ha ugyanarra a jelre kettő is ír, a nagyobb az alap: a
    kisebb beleolvad, ha az új szava már benne áll, vagy a régi szava ott pontosan egyszer áll (ekkor kicserélődik)."""
    def hatar(mm):
        return szohatar(c, min(x[0] for x in mm), max(x[1] for x in mm))

    def alkalmaz(mm, s, e):
        ki, p = '', s
        for a, b, u in sorted(mm):
            ki += c[p:a] + u
            p = b
        return ki + c[p:e]
    csop = [[hatar(mm), [i]] for i, mm in lel.items()]
    csop.sort(key=lambda x: x[0])
    ki = []
    for (s, e), ids in csop:
        if ki and s < ki[-1][0][1]:
            ki[-1][0] = (ki[-1][0][0], max(e, ki[-1][0][1]))
            ki[-1][1] += ids
        else:
            ki.append([(s, e), ids])
    eredmeny, vesztes = [], {}
    for _h, ids in ki:
        jo, bent, utkozo = [], [], []
        for i in sorted(ids, key=lambda i: (-sum(b - a + len(u) for a, b, u in lel[i]), i)):
            uj = [m for m in lel[i] if m not in jo]
            if any(a <= y and x <= b for a, b, _u in uj for x, y, _v in jo):
                utkozo.append(i)
            else:
                jo += uj
                bent.append(i)
        s, e = hatar(jo)
        szoveg = alkalmaz(jo, s, e)
        for i in utkozo:
            s2, e2 = hatar(lel[i])
            regi, uj = (x.strip(' ,.;:()[]') for x in (c[s2:e2], alkalmaz(lel[i], s2, e2)))
            if len(uj) > 1 and uj in szoveg:
                bent.append(i)
            elif len(regi) > 1 and szoveg.count(regi) == 1 and not unicodedata.combining((szoveg.split(regi)[1] + ' ')[0]):
                szoveg = szoveg.replace(regi, uj)
                bent.append(i)
            else:
                vesztes[i] = bent[0]
        eredmeny.append((s, e, szoveg, sorted(bent)))
    return eredmeny, vesztes


# --- a három gépi szűrő ---------------------------------------------------------------------------------------------
def szakaszhatar(elozo, c, s, e, uj, koveto):
    """a hely a szakasz szélén áll, és a hozzáadott szó már ott van a szomszéd szakasz szélén"""
    hozza = collections.Counter(HK.szavak(uj, False)) - collections.Counter(HK.szavak(c[s:e], False))
    betuk = lambda x: sum(ch.isalnum() for ch in x)
    no = betuk(uj) - betuk(c[s:e])                      # szócsere vagy szétválasztás nem hozzáadás
    for szomszed, tav in ((HK.szavak(elozo, False)[-6:], HK.szavak(c[:s], False)),
                          (HK.szavak(koveto, False)[:6], HK.szavak(c[e:], False))):
        kozos = set(hozza) & set(szomszed)
        if len(tav) <= 3 and kozos and no >= min(map(betuk, kozos)):
            return 'a szomszéd szakaszban is áll: ' + ' '.join(sorted(kozos))
    return None


def atirasjel(regi, uj):
    """a rögzített átírásjel (latin betű mellett) nem a tábla szerinti betűvé válik"""
    n = lambda s: unicodedata.normalize('NFC', s).lower()
    for jel, betu in JELTABLA.items():
        szel = r'(?:(?<=[^\W\d_])%s|%s(?=[^\W\d_]))' % (jel, jel)
        tunt = len(re.findall(szel, regi)) - uj.count(jel)
        if tunt > 0 and not B._HEBER_JEL_RX.search(uj) and n(uj).count(betu) - n(regi).count(betu) < tunt:
            return '%s helyére %s kell' % (jel, betu)
    return None


MEGJEGYZES = re.compile(r'[őűŐŰ]|\b(?:az|és|jel|törlendő|helyesen|külön|után|végére|elejére|idézet|hivatkozáshoz|hiányzik|helyett|kell)\b')


def megjegyzes(regi, uj):
    """az olvasó magyar megjegyzése a javaslat szövegében"""
    m = MEGJEGYZES.search(uj)
    return m.group() if m and not MEGJEGYZES.search(regi) else None


def _heber_parok(s):
    """a csak szóközzel vagy maqqéffel elválasztott szomszédos héber szavak mássalhangzós párjai"""
    m = [(x.start(), x.end(), B._massalhangzok(x.group())) for x in B._HEBER_SZO_RX.finditer(s)]
    return [(x[2], y[2]) for x, y in zip(m, m[1:]) if not re.sub(r'[\s\u05be\u200b-\u200f\u0591-\u05c7]', '', s[x[1]:y[0]]) and min(len(x[2]), len(y[2])) > 1]


def forditott(regi, uj, tanuk):
    """bent maradó fordított szórend: két szomszédos héber szó a mai szövegbeli sorrendben marad, de a tanúk (vers, Sefaria)
    csak fordítva hozzák"""
    hasonlo = lambda a, b: difflib.SequenceMatcher(None, a, b).ratio() >= 0.6
    kell = set().union(*map(_heber_parok, tanuk)) if tanuk else set()
    regik = _heber_parok(regi)
    for a, b in _heber_parok(uj):
        if a != b and (b, a) in kell and (a, b) not in kell and any(hasonlo(a, x) and hasonlo(b, y) for x, y in regik):
            return '%s %s' % (b, a)
    return None


@functools.lru_cache(maxsize=None)
def _gyors_blokkok(a, b):
    """az `alaki_szabalyok._blokkok` megfelelője egyetlen cserére: a közös eleje és vége külön, csak a közepe megy difflibbe
    (tízezer jeles `teljes` cellán az eredeti fél perc). Csak ebben az előszűrésben él; a beolvasztó kapuja a sajátját futtatja."""
    x = len(os.path.commonprefix([a, b]))
    y = len(os.path.commonprefix([a[x:][::-1], b[x:][::-1]]))
    koz = difflib.SequenceMatcher(None, a[x:len(a) - y], b[x:len(b) - y], autojunk=False).get_matching_blocks()[:-1]
    return tuple([(0, 0, x)] + [(x + i, x + j, n) for i, j, n in koz] + [(len(a) - y, len(b) - y, y)])


B.ALAKI._blokkok = _gyors_blokkok


class Rovidites:
    """Az élő `rovidites_jel` sorok őre: melyik csere venné el egy ilyen sor tanúját (a beolvasztó `_fuggo_rovidites` kapuja
    ezért az egész listát megállítja). A tanú a Strong címszava is lehet, ezért címsor cseréjénél a Strong minden sorát nézi,
    a magyarokat is."""

    def __init__(self, A):
        self.sorok, self.szoveg = collections.defaultdict(list), {}
        for (strong, sorszam), c in A.cel.items():
            self.szoveg[self.kulcs(strong=strong, sorszam=sorszam)] = c
        for strong, cellak in A.ford.items():
            for r in cellak:
                self.szoveg[self.kulcs(**{o: r[o] for o in ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo')})] = r['forditas_hu']
        for x, _n in B._rovidites_sorok(A.W, A.W + '/-'):
            k = B.kulcs_bont(x['kulcs'])
            if x['mezo'] in ('szoveg', 'forditas_hu') and self.kulcs(**k) in self.szoveg:
                self.sorok[k['strong']].append((self.kulcs(**k), x['uj']))
        self.lemmak, self.fejek, self.cimek = A.lemmak, A.fejek, {}

    @staticmethod
    def kulcs(**k):
        return tuple(sorted(k.items()))

    def cim(self, strong, kulcs=None, uj=None):
        """a Strong címszavai; `kulcs`, `uj`: egy címsor új szövegével"""
        fejek = [self.kulcs(strong=strong, sorszam=x) for x in self.fejek.get(strong, ())]
        return B.ALAKI.cimszavak(self.lemmak.get(strong, []), [uj if k == kulcs else self.szoveg[k] for k in fejek])

    def veszit(self, strong, uj, **k):
        """igaz, ha a cella `uj` szövege egy élő sor tanúját elvenné"""
        if strong not in self.sorok:
            return False
        kulcs = self.kulcs(strong=strong, **k)
        if strong not in self.cimek:
            self.cimek[strong] = self.cim(strong)
        regi_cim = self.cimek[strong]
        uj_cim = self.cim(strong, kulcs, uj) if k.get('sorszam') in self.fejek.get(strong, ()) else regi_cim
        return any(B.ALAKI.tanu_elveszett(self.szoveg[h], regi_cim, uj if h == kulcs else self.szoveg[h], uj_cim, x)
                   for h, x in self.sorok[strong] if h == kulcs or uj_cim != regi_cim)

    def ir(self, strong, uj, **k):
        self.szoveg[self.kulcs(strong=strong, **k)] = uj
        self.cimek.pop(strong, None)


class Alap:
    """a táblák egyszeri beolvasása; az A, a C és a próba közös adata"""

    def __init__(self, W, API):
        self.W = W
        n = W + '/naplok/SZOTAR_ALAP/'
        self.cel, self.jel, self.belso = {}, {}, {}
        self.sorrend, self.fejek = collections.defaultdict(list), collections.defaultdict(list)
        self.utvonal, self.ford, self.lemmak = {}, collections.defaultdict(list), collections.defaultdict(list)
        for r in t(W + '/' + lista.BDB):
            self.cel[r['strong'], r['sorszam']] = r['szoveg']
            self.jel[r['strong'], r['sorszam']] = r['jel']
            self.belso[r['strong'], r['sorszam']] = r['belso_fejek']
            self.sorrend[r['strong']].append(r['sorszam'])
            self.utvonal[r['strong'], r['sorszam']] = r['utvonal']
            if r['utvonal'] == r['jelolo'] == 'fej':
                self.fejek[r['strong']].append(r['sorszam'])
        for v in self.sorrend.values():
            v.sort(key=int)
        self.L = {r['id']: r for r in t(n + 'olvaso/leletek.tsv')}
        self.jelzes = t(n + 'itelet/alap.tsv')
        self.cserek = collections.defaultdict(list)
        for r in B.Naplo.olvas(W + '/naplok/BEOLVASZTAS/%s/naplo.tsv' % LANC).sorok:
            if r['fajta'] in ('csere', 'visszavonas') and (r['tabla'], r['mezo']) == (lista.BDB, 'szoveg'):
                k = B.kulcs_bont(r['kulcs'])
                self.cserek[k['strong'], k['sorszam']].append(r)
        self.E = HK.sefaria(API)
        self.par = HK.parosito(W, self.E)
        self.kereso = HK.Kereso(self.E)
        self.mt = lista.mt_terkep(W)
        self.tahot = M.Tahot(W)
        self.letezik = set(self.tahot.v)
        self.strong_vers = collections.defaultdict(dict)
        for h, szavak in self.tahot.v.items():
            for st, _a in szavak:
                m = re.match(r'H\d{4}', st)
                if m:
                    self.strong_vers[m.group()][h] = 1
        self.J = B.Jegyzek.betolt(W)
        for r in t(W + '/' + lista.FORD):
            if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu':
                self.ford[r['strong']].append(r)
        for r in t(W + '/konkordancia/Strong_szotar.tsv'):
            self.lemmak[r['Strong-szám']].append(r['Szótő'])
        self.lemma = {k: v[-1] for k, v in self.lemmak.items()}
        self.rov = Rovidites(self)
        ut = W + '/naplok/BEOLVASZTAS/%s/naplo.tsv' % LANC
        self.beirt = set(B.mar_beirt(W, B.Naplo.olvas(ut), ut))       # az élő cserék azonossága, minden láncból

    def vers_szavak(self, h):
        """a vers héber szavai pontozva (prefixszel és prefix nélkül), az új alak kereséséhez"""
        if h not in self.versszo:
            self.versszo[h] = set(B._heber_szavak(' '.join([self.tahot.vers(h)] + [a for _st, a in self.tahot.v.get(h, ())])))
        return self.versszo[h]

    def szomszed(self, strong, sorszam):
        v = self.sorrend[strong]
        i = v.index(sorszam)
        if i + 1 == len(v):
            return self.cel[strong, v[i - 1]] if i else '', ''
        k = strong, v[i + 1]
        return self.cel[strong, v[i - 1]] if i else '', ('%s %s' % (self.jel[k], self.cel[k])).strip()

    def proba(self, strong, c, s, regi, uj):
        """(út: '' | 'tahot', a versek, ahol a régi alak áll, helyek) a régi alak próbájához; helyek = None: nincs vers"""
        szavak, szosor = B.valtozo_heber(c, s, regi, uj)
        if not szavak and not szosor:
            return '', [], []
        hely = lista.helyek(c, s, s + len(regi), self.mt, self.letezik)
        ut = ''
        if not hely:
            ut, hely = 'tahot', list(self.strong_vers.get(strong, ()))
        if not hely:
            return ut, [], None
        talalt = [h for h in hely if any((B.regi_alak_helyen(x, h, self.J) or (0,))[0] for x in
                                         szavak + ([szosor] if szosor else []))]
        return ut, talalt, list(dict.fromkeys(talalt[:HELY_MAX // 2] + hely))[:HELY_MAX]

    def regi_szoveg(self, kulcs):
        """(az 1. adag előtti szöveg, a mai jelek régi helye, régi hely -> mai hely)"""
        regi, eredet = visszaallit(self.cel[kulcs], self.cserek.get(kulcs, []))
        return regi, eredet, {o: i for i, o in enumerate(eredet) if o >= 0}

    def epit(self):
        kint, cellak = [], collections.defaultdict(list)

        def ki(r, allapot, ok, reszlet=''):
            kint.append(dict(r, allapot=allapot, ok=ok, reszlet=reszlet))
        for r in self.jelzes:
            okok = [o for o in ROGZITETT if o in r['kapu_utkozes'] or 'proba:' + o in r['reszletes_ok']]
            if r['fajta'] == 'kieses':
                ki(r, 'kint', 'kieses')
            elif okok:
                ki(r, 'mar_beirva' if okok == ['mar_beirva'] else 'kint', okok[0] if okok[0] == 'mar_beirva' else 'rogzitett_alak',
                   ';'.join(okok))
            else:
                cellak[r['strong'], r['sorszam']].append(r)
        elo = I.elo_sorok(self.W)
        sorok = []
        for kulcs, rr in sorted(cellak.items()):
            c = self.cel[kulcs]
            regi_c, eredet, hol = self.regi_szoveg(kulcs)
            # a korábbi láncok élő sorainak ténylegesen átírt része a mai szövegben (a legközelebbi előfordulás)
            foglalt = []
            for x in elo.get(kulcs, ()):
                p = B.elofordulasok(c, x['uj']) if x['uj'] and x['lanc'] != LANC else []
                if p:
                    a = min(p, key=lambda q: abs(q - int(x['pozicio'])))
                    foglalt += [o[:2] for o in muveletek(x['uj'], x['regi'], a)]
            lel, idez, adat = {}, {}, {r['id']: r for r in rr}
            for r in rr:
                L = self.L[r['id']]
                assert L['cella_sha1'] == sha(regi_c), r['id']
                hely = pontos_hely(regi_c, L['idezet'], int(L['kezdet']))
                if hely is None:
                    ki(r, 'nyitott', 'hely_nem_talalhato')
                    continue
                k, v = hely
                muv = [athelyez(regi_c, c, eredet, hol, m) for m in muveletek(regi_c[k:v], L['javitas'], k)]
                if not muv:
                    ki(r, 'kint', 'nincs_valtozas')
                    continue
                if None in muv:
                    ki(r, 'kint', 'elo_javitas', 'az 1. adag sorát írná át')
                elif all(m == 'kesz' for m in muv):
                    ki(r, 'mar_beirva', 'mar_beirva')
                else:
                    muv = [m for m in muv if m != 'kesz']
                    if any(a < y and x < b or a == b and x < a < y for a, b, _u in muv for x, y in foglalt):
                        ki(r, 'kint', 'elo_javitas', 'korábbi lánc sorát írná át')
                    else:
                        lel[r['id']] = muv
                        idez[r['id']] = [hol[x] for x in (k, v - 1) if x in hol]    # a teljes idézet (a szórend-szűrőnek)
            if not lel:
                continue
            cserek, vesztes = osszevon(c, lel)
            for i, nyertes in sorted(vesztes.items()):
                ki(adat[i], 'tartalek', 'atfedes_ellentmondo', nyertes)
            elozo, koveto = self.szomszed(*kulcs)
            hivat = lista.hivatkozasok(c, self.mt, self.letezik)
            rids = self.par(kulcs[0])[1]
            for s, e, uj, ids in cserek:
                regi = c[s:e]
                s1, e1 = szohatar(c, min([s] + sum((idez.get(i, []) for i in ids), [])),
                                  max([e] + [x + 1 for i in ids for x in idez.get(i, [])]))
                fajta = max(ids, key=lambda i: (B.MERT_FAJTA_KUSZOB[adat[i]['fajta']], len(adat[i]['regi'])))
                fajta = adat[fajta]['fajta']
                al, rid, idezet = self.kereso.allapot(rids, c, s, e, regi, uj) if rids else ('nincs_szocikk', '', '')
                versek = [v for _h, v in I.kozeli_versek(self.tahot, hivat, s, e)]
                sef = idezet or I.sef_reszlet(self.E, rids, c, s, e, self.sefcache)
                ut, kezi, helyek = self.proba(kulcs[0], c, s, regi, uj)
                ok = None
                if not uj or '\t' in uj or not regi:
                    ok = 'ures_alak', ''
                elif any(uj.count(a) - uj.count(b) != regi.count(a) - regi.count(b) for a, b in ('()', '[]')):
                    ok = 'zarojel', ''
                elif al == 'regi_all_helyben':
                    ok = 'sefaria_a_mait', ''
                elif megjegyzes(regi, uj):
                    ok = 'megjegyzes_a_javaslatban', megjegyzes(regi, uj)
                else:
                    for nev, x in (('szakaszhatar', szakaszhatar(elozo, c, s, e, uj, koveto)), ('atirasjel', atirasjel(regi, uj)),
                                   ('forditott_szorend', forditott(c[s1:s] + regi + c[e:e1], c[s1:s] + uj + c[e:e1], versek + [sef]))):
                        if x:
                            ok = nev, x
                            break
                ketto = szures.kettozes(c, s, e, regi, uj, sef) if not ok else []
                if ketto:
                    ok = 'kettozes', 'a csere mellett már áll: ' + ' '.join(ketto)
                if not ok and self.rov.veszit(kulcs[0], c[:s] + uj + c[e:], sorszam=kulcs[1]):
                    ok = 'elo_javitas', 'élő rövidítés-sor tanúja veszne el'
                if not ok and helyek is None:
                    ok = 'nincs_megnezheto_vers', 'a szócikknek nincs TAHOT-verse'
                if ok:
                    for i in ids:
                        ki(dict(adat[i], regi=regi, uj=uj), 'nyitott' if ok[0] == 'nincs_megnezheto_vers' else 'kint', *ok)
                    continue
                sorok.append(dict(
                    id='+'.join(ids[:1] + ['%d' % (len(ids) - 1)] * (len(ids) > 1)), leletek=';'.join(ids), fajta=fajta,
                    strong=kulcs[0], sorszam=kulcs[1], kezdet=s, cella_sha1=sha(c), regi=regi, uj=uj,
                    ut='osszevont' if len(ids) > 1 else ut or ('kezi' if kezi else 'sima'), kezi='; '.join(kezi[:6]) or '-',
                    helyek='; '.join(helyek), sefaria_allapot=al, sefaria_rid=rid, sefaria_idezet=sef))
        return sorok, kint

    sefcache, versszo = {}, {}


def tilto_szur(A, sorok, kint, T):
    """a tiltólistával ütköző cserék ki (memóriában, mintha minden sor átmenne): angol oldalon a sor, magyar oldalon csak a
    párja esik ki (`hu_kint`). A szűkült listán addig ismétli, amíg új ütközés nincs."""
    import cserelista as CS
    os.makedirs(T, exist_ok=True)
    csere, kizar, hu = T + '/tilto_csere.tsv', T + '/tilto_kizar.tsv', set()
    while True:
        L = CS.epit(A, sorok, {r['id']: ('-', '-') for r in sorok}, collections.defaultdict(lambda: '0.0'), proba=False, hu_kint=hu)
        open(csere, 'w', encoding='utf-8', newline='').write('\t'.join(lista.OSZLOPOK) + '\n' + ''.join(
            '\t'.join(r[o] for o in lista.OSZLOPOK) + '\n' for r in L.angol + L.magyar))
        open(kizar, 'w').close()
        tilto_elo.main(A.W, csere, kizar)
        talalt = {tuple(x.split('\t')[:2]) for x in open(kizar, encoding='utf-8').read().split('\n') if x}
        if not talalt:
            return sorok, L
        for r in sorok:
            angol = (r['id'], 'angol') in talalt
            if angol or (r['id'], 'magyar') in talalt:
                hu.add(r['id'])
                for i in r['leletek'].split(';'):
                    kint.append(dict(r, id=i, allapot='kint' if angol else 'hu_kint', ok='tiltolista',
                                     reszlet='elutasitott_cserek' if angol else 'csak a magyar párja ütközik'))
        assert {i for i, _o in talalt} <= hu
        sorok = [r for r in sorok if (r['id'], 'angol') not in talalt]


def main(W, API, T):
    A = Alap(W, API)
    sorok, kint = A.epit()
    sorok, L = tilto_szur(A, sorok, kint, T)
    os.makedirs(W + KI, exist_ok=True)
    pro = ('# proveniencia: scope=itelet/alap.tsv %d jelzése az 1. adag utáni bdb_szakaszok.tsv-n | '
           'forras=eszkozok/szotar_alap/masodik/alap.py; TAHOT, Macula, Sefaria-BDB helyi archívum | ts=2026-12-30\n' % len(A.jelzes))
    I.tsv(W + KI + 'alap.tsv', OSZLOPOK, sorok, pro)
    I.tsv(W + KI + 'elbiralt.tsv', KINT, kint, pro)
    bent = sum(len(r['leletek'].split(';')) for r in sorok)
    hu = [r for r in kint if r['allapot'] == 'hu_kint']
    assert bent + len(kint) - len(hu) == len(A.jelzes) == len({i for r in sorok for i in r['leletek'].split(';')} | {r['id'] for r in kint})
    print('jelzés', len(A.jelzes), 'bent', bent, 'csere', len(sorok), 'kimarad', len(kint) - len(hu))
    print('csere fajtánként', dict(collections.Counter(r['fajta'] for r in sorok).most_common()))
    print('csere utanként', dict(collections.Counter(r['ut'] for r in sorok).most_common()), 'kézi ítélet kell',
          sum(r['kezi'] != '-' for r in sorok))
    print('kimarad', dict(collections.Counter((r['allapot'], r['ok']) for r in kint).most_common()))
    print('lista, ha minden sor átmenne: angol', len(L.angol), 'magyar', len(L.magyar), 'kihagyva',
          dict(collections.Counter(x[1:] for x in L.kihagyott).most_common()))


if __name__ == '__main__':
    main(*sys.argv[1:4])
