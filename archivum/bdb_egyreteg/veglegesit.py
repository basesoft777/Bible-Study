#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV, egyszeri migráció (F241-KI23.9): a BDB-ág végleges beírása egyetlen változáslistából.

`lista`    a döntésekből (átolvasás, harmadik alak, jelek, vak minták, saját igazolás) a teljes változáslista
           (vegso_valtozasok.tsv) a kiinduló állapothoz (a735301f1) képest, a kivétel- és tiltólista alapadatai.
`beir`     `--gyoker MAPPA`: a lista beírása a MAPPA tábláiba egyetlen futással; tervezett / tényleges / listán kívüli.
`naplo`    `--gyoker MAPPA`: a végleges napló, nyitott_cserek.tsv, jel_kivetelek.tsv, elutasitott_cserek.tsv,
           kieg_fejlec.tsv és a naplo_osszegzes.md eleje a MAPPA állapotából.
TSV: split / join, csv modul nélkül.
"""
import collections
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
os.environ.setdefault('PARDES_TANU_BDB', os.path.expanduser('~/tanu_archivum/pardes_tanu/bdb/api'))
ESZKOZ = os.path.expanduser('~/wt-ki23-9-atemelt/eszkozok/beolvaszto')
import vers_proba as V  # noqa: E402
import dontes_vegrehajt as D  # noqa: E402
import jel_igen_eset as J  # noqa: E402
import sefaria_tanu_meres as S  # noqa: E402
import importlib.util  # noqa: E402
from kotes_hatarjel import tabla  # noqa: E402

_spec = importlib.util.spec_from_file_location('atemelt', os.path.join(ESZKOZ, 'atemelt.py'))
AT = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(AT)

B, GY, MAPPA, EN, HU = V.B, V.GY, V.MAPPA, V.EN_UT, V.HU_UT
JELOLT = 'adat/bdb_forras_jelolt.tsv'
KIND = 'a735301f1'                      # a kiinduló (mai) állapot
ELOTTE = 'cb0f8a7bb~1'                  # a 2026-12-23-i első döntés előtti napló: minden javítás tartalma
ALAP = 'bf3ead404'
LISTA = MAPPA + 'vegso_valtozasok.tsv'
FORCED = MAPPA + 'sajat_igazolas_nelkul.tsv'
ADAT = MAPPA + 'vegso_allapot.json'
POT = '[…]'
DONTES = 'a szerkesztő, 2026-12-23: a már élő BDB-javítás marad, ha a csoportja mintája legalább 98%-ban jó'
MEZO = {EN: 'szoveg', HU: 'forditas_hu'}
HU_KULCS = ('szotar', 'strong', 'entry_id', 'jelentes_szam', 'mezo')
VAK5 = ('bdb_pr-33946', 'bdb_pr-27924', 'bdb_pr-37920', 'bdb_pr-36706', 'bdb_pr-34011')
SZERKEZETI4 = ('bdb_pr-21466', 'bdb_pr-33758', 'bdb_pr-33881', 'bdb_pr-34063')
JEL17 = {tuple(x.split(':')) for x in (
    'H1558:2 H1826:2 H1992:4 H3426:4 H3541:8 H3557:2 H3594:2 H3832:2 H4984:2 H5130:2 H5234:3 H5373:2 H5414:2 H5749:2 '
    'H7136:2 H7363:4 H8130:2').split()}
# a magyar pár, ahol a gépi párosítás nem egyértelmű: a jel előtti szöveg (kézzel kiválasztva)
MAGYAR_KEZI = {'bdb_pr-08336': '(Az arab ', 'bdb_pr-29201': 'szíriai ', 'bdb_pr-29527': 'így szír ',
               'bdb_pr-30078': 'parancs, arab ', 'bdb_pr-32938': '(ᵑ7; szír ', 'bdb_pr-37883': '(Az arabban ',
               'bdb_pr-33946': 'vö. szír ', 'bdb_pr-27924': 'és az arab '}
NORM_OK = set(AT._OK_OSZTALY) | set(AT._EGYEB_OK)

# ---------------------------------------------------------------- harmadik alak: (átolvasás-azonosító) ->
# (szavak a csere előtt, szavak utána, új alak, TAHOT-vers, új héber szavak | új igehely)
HARMADIK = {
    'ig-014': (0, 1, 'דִּכְרִין', 'Ezsd 6:9', 'דכרינ'),
    'ig-030': (0, 0, 'כְּבוֺד', 'Eszt 1:4', 'כבוד'),
    'ig-041': (0, 0, 'נְוָלִי', 'Dán 2:5', 'נולי'),
    'ig-045': (0, 0, 'זָכָר),', '4Móz 5:3', 'זכר'),
    'ig-059': (0, 0, 'מִסְפַּר־צְעָדַי Job', 'Jób 31:37', 'מספר־צעדי'),
    'ig-072': (0, 0, 'יִזָּרַע', 'Náh 1:14', 'יזרע'),
    'ig-116': (0, 0, '(לַמֶּלֶךְ)', 'Neh 6:7', 'למלכ'),
    'ig-126': (0, 0, 'מזבח(ה)', '3Móz 14:20', 'מזבחה'),
    'ig-391': (0, 0, 'זָכָר-val),', '4Móz 5:3', 'זכר'),
    'me-001': (0, 0, '(עָפָר מִן־הָא׳);', '1Móz 2:7', 'עפר'),
    'me-018': (0, 0, 'חֶרֶב אֶל־הַבַּדִּים', 'Jer 50:36', 'חרב אל הבדימ'),
    'me-024': (0, 0, 'וַיִּרְכַּב עַל־כְּרוּב', '2Sám 22:11', 'וירכב על כרוב'),
    'me-040': (0, 0, 'חַרְבּוֺ אֶל־נְדָנָהּ׃', '1Krón 21:27', 'חרבו אל נדנה'),
    'me-048': (0, 0, 'פִּי הַבְּאֵר', '1Móz 29:3', 'פי הבאר'),
    'me-051': (0, 0, 'שַׁעַר הַפּ׳', '2Kir 14:13', 'שער'),
    'ig-593': (0, 0, 'שַׁעַר הַפּ׳', '2Kir 14:13', 'שער'),
    'me-052': (0, 0, 'פְּרִי הָאֲדָמָה', '1Móz 4:3', 'פרי האדמה'),
    'me-080': (0, 0, 'מֵעַל־פְּנֵי הָאֲדָמָה),', '5Móz 6:15', 'מעל פני האדמה'),
    'ig-316': (0, 0, 'בשׂמ(ים),', '2Móz 30:23', 'בשמימ'),
    'ig-509': (0, 0, 'מְשֶׁלֶמְיָ֫ה(וּ)', '1Krón 9:21', 'משלמיה'),
    # igehely: (előtte, utána, a teljes új szakasz, TAHOT-vers, az új igehely)
    'ig-129': (0, 0, '13:10;', '5Móz 13:9', '5Móz 13:10'),
    'ig-130': (0, 1, '2Sám 2:26;', '2Sám 2:26', '2Sám 2:26'),
    'ig-134': (0, 1, 'Zak 13:8;', 'Zak 13:8', 'Zak 13:8'),
    'ig-162': (0, 0, '118:19;', 'Zsolt 118:19', 'Zsolt 118:19'),
    'ig-194': (1, 0, '4Móz 4:33;', '4Móz 4:33', '4Móz 4:33'),
    'ig-195': (1, 0, '4Móz 4:39;', '4Móz 4:39', '4Móz 4:39'),
    'ig-196': (1, 0, '4Móz 4:43;', '4Móz 4:43', '4Móz 4:43'),
    'me-257': (1, 0, '4Móz 4:31;', '4Móz 4:31', '4Móz 4:31'),
    'ig-240': (1, 0, 'Bír 9:47),', 'Bír 9:47', 'Bír 9:47'),
    'ig-244': (0, 0, '30:10;', 'Ez 30:10', 'Ez 30:10'),
    'ig-322': (0, 0, '42:13', 'Jób 42:13', 'Jób 42:13'),
    'ig-323': (0, 0, '25:17', '1Móz 25:17', '1Móz 25:17'),
    'ig-367': (0, 0, '21:20', '1Krón 21:20', '1Krón 21:20'),
    'ig-420': (1, 0, 'Ez 21:20', 'Ez 21:20', 'Ez 21:20'),
    'ig-425': (0, 1, 'JSir 3:54', 'JSir 3:54', 'JSir 3:54'),
    'ig-438': (0, 1, '4Móz 22:30;', '4Móz 22:30', '4Móz 22:30'),
    'ig-450': (0, 1, 'Eszt 3:8', 'Eszt 3:8', 'Eszt 3:8'),
    'ig-465': (0, 0, '32:26;', 'Ez 32:26', 'Ez 32:26'),
    'me-088': (0, 1, '3Móz 7:33;', '3Móz 7:33', '3Móz 7:33'),
    'me-139': (0, 1, '4Móz 17:25;', '4Móz 17:10', '4Móz 17:25'),
    'me-219': (0, 1, 'Ruth 2:11;', 'Ruth 2:11', 'Ruth 2:11'),
    'me-241': (0, 1, 'Zak 11:17', 'Zak 11:17', 'Zak 11:17'),
    'me-263': (1, 0, 'Jer 14:22;', 'Jer 14:22', 'Jer 14:22'),
    'me-266': (0, 1, '5Móz 16:19;', '5Móz 16:19', '5Móz 16:19'),
    'me-301': (0, 1, '1Móz 15:13', '1Móz 15:13', '1Móz 15:13'),
    'me-313': (0, 1, '5Móz 32:38;', '5Móz 32:38', '5Móz 32:38'),
    'me-339': (0, 0, '29:33;', '4Móz 29:33', '4Móz 29:33'),
    'me-361': (0, 1, 'Bír 4:15', 'Bír 4:15', 'Bír 4:15'),
    'me-367': (0, 1, '4Móz 4:8', '4Móz 4:8', '4Móz 4:8'),
    'me-375': (0, 1, 'Neh 13:15;', 'Neh 13:15', 'Neh 13:15'),
    'me-386': (0, 1, 'Préd 7:29;', 'Préd 7:29', 'Préd 7:29'),
    'me-398': (0, 1, 'Ez 12:25;', 'Ez 12:25', 'Ez 12:25'),
    'me-401': (0, 1, 'Hag 2:18;', 'Hag 2:18', 'Hag 2:18'),
    'me-415': (0, 1, '2Kir 10:23', '2Kir 10:23', '2Kir 10:23'),
    'me-447': (0, 1, '4Móz 32:23', '4Móz 32:23', '4Móz 32:23'),
    'me-517': (0, 1, 'Zsolt 75:11;', 'Zsolt 75:11', 'Zsolt 75:11'),
    'me-558': (0, 1, 'Ézs 32:14;', 'Ézs 32:14', 'Ézs 32:14'),
}


def git(ref, p):
    return subprocess.run(['git', '-C', GY, 'show', ref + ':' + p], capture_output=True, check=True).stdout.decode('utf-8')


def kulcs_of(p, sor):
    if p == EN:
        return 'strong=%s|sorszam=%s' % (sor['strong'], sor['sorszam'])
    return '|'.join('%s=%s' % (c, sor[c]) for c in HU_KULCS)


def tablak(szovegek):
    """{(tábla, kulcs): {oszlop: érték}} a két adattáblából (BDB)."""
    ki = {}
    for p in (EN, HU):
        ix, sorok = tabla(szovegek(p).split('\n'))
        for _n, m in sorok:
            d = dict(zip(ix, m))
            if p == HU and (d['szotar'] != 'BDB' or d['mezo'] != 'forditas_hu'):
                continue
            ki[(p, kulcs_of(p, d))] = d
    return ki


def naplo_sorok(szoveg):
    s = szoveg.split('\n')
    ix = s[1].split('\t')
    return [dict(zip(ix, m)) for m in (x.split('\t') for x in s[2:]) if len(m) == len(ix)]


def tsv(p):
    with open(os.path.join(GY, p), encoding='utf-8') as f:
        s = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]]


RO = {'re': re, 'MAQQEF': '\u05be'}


def _rovidites_betolt():
    src = git(ALAP, 'eszkozok/bdb_rovidites.py')
    exec(src[src.index('_MQ_TA = '):src.index('def heber_sorrend_javit')], RO)


_rovidites_betolt()


def alef_sorok():
    """{(tábla, strong, szakasz): {álefes alak: darab}} a nyitott_kotesek.tsv álefes soraiból."""
    ki = collections.defaultdict(collections.Counter)
    with open(os.path.join(GY, MAPPA, 'nyitott_kotesek.tsv'), encoding='utf-8') as f:
        for x in f.read().split('\n'):
            m = x.split('\t')
            if len(m) == 6 and '(álef áll a határon)' in m[5]:
                mag = m[3].lstrip('׳').rstrip(',')
                ki[(EN if m[0] == 'en' else HU, m[1], m[2])][mag] += 1
    if sum(sum(c.values()) for c in ki.values()) != 12:
        raise SystemExit('HIBA: nem 12 álefes sor')
    return ki


# ------------------------------------------------------------------------------------------------ idézetek
class Idezo:
    def __init__(self, v):
        self.v, self.sef, self.memo = v, D.Sefaria(v.konyv), {}
        self.jegyzek = B.Jegyzek.betolt(GY)

    def szovegek(self, st):
        """[(fájl, csupasz szöveg, [(kezd, vég, kanonikus igehely)])]"""
        if st not in self.memo:
            ki = []
            for _r, (fajl, e) in sorted(self.sef.cikkek(st).items(), key=lambda x: str(x[0])):
                for s in B._szovegertekek(e, {'headword', 'definition'}):
                    t, linkek = '', []
                    for resz in re.split(r'(<a [^>]*?data-ref="[^"]+"[^>]*>.*?</a>)', s):
                        m = re.match(r'<a [^>]*?data-ref="([^"]+)"[^>]*>(.*?)</a>', resz)
                        x = B._CIMKE_RX.sub('', m[2] if m else resz)
                        if m:
                            r = re.match(r'(.+?) (\d+)[:.](\d+)', m[1])
                            k = r and self.v.konyv.get(r[1].replace(' ', ''))
                            if k:
                                linkek.append((len(t), len(t) + len(x), '%s %d:%d' % (k, int(r[2]), int(r[3]))))
                        t += x
                    ki.append((fajl, t, linkek))
            self.memo[st] = ki
        return self.memo[st]

    def idezet(self, st, fajta_horgony, jo):
        """A legrövidebb (fájl, idézet), amelyre `jo(fájl, idézet, igehelyek)` igaz; a horgonyok a keresés kiindulói."""
        for k in (25, 50, 100, 200, 400, 2000):
            for fajl, t, linkek in self.szovegek(st):
                for a, z in fajta_horgony(t, linkek):
                    i, j = max(a - k, 0), min(z + k, len(t))
                    while i > 0 and not t[i - 1].isspace():
                        i -= 1
                    while j < len(t) and not t[j].isspace():
                        j += 1
                    q = ' '.join(t[i:j].split())
                    if q and ';;' not in q and '::' not in q and jo(fajl, q, [h for x, y, h in linkek if x >= i and y <= j]):
                        return fajl, q
        return None

    def sefaria_tetel(self, st, regi, uj, cella, hivek):
        """A `SEFARIA_BDB` tétel, amely a csere saját igazolása (minden új elem benne); `hivek`: az új igehelyek."""
        ujszo = set((collections.Counter(AT.szavak(uj)) - collections.Counter(AT.szavak(regi))).elements())
        ujszam = set((collections.Counter(AT.szamok(uj)) - collections.Counter(AT.szamok(regi))).elements())
        ujheb = set((collections.Counter(AT.mssh(uj)) - collections.Counter(AT.mssh(regi))).elements())

        def horgony(t, linkek):
            ki = [(a, z) for a, z, h in linkek if h in hivek]
            if not ki:
                for szam in ujszam:
                    ki += [(m.start(), m.end()) for m in re.finditer(r'(?<![\d:])%s(?![\d])' % re.escape(szam), t)]
            if not ki:
                for w in ujszo:
                    w = w.split(':')[-1] if not w.startswith('könyv:') else None
                    if w:
                        ki += [(m.start(), m.end()) for m in re.finditer(re.escape(w), t)]
            if not ki and ujheb:
                for m in re.finditer('[\u0591-\u05f4]+', t):
                    if set(AT.mssh(m[0])) & ujheb:
                        ki.append((m.start(), m.end()))
            if not ki:
                i = t.find(' '.join(uj.split()))
                if i >= 0:
                    ki.append((i, i + len(uj)))
            return ki[:12]

        def jo(fajl, q, hv):
            if hivek and not hivek & set(hv):
                return False
            return AT.igazolas_hianya(regi, uj, [(fajl, q)], cella) is None
        t = self.idezet(st, horgony, jo)
        if t and self.jegyzek.idezet_megvan('SEFARIA_BDB', *t):
            return 'SEFARIA_BDB::%s::igazol::%s' % t
        return ''

    def tahot_tetelek(self, st, regi, uj, cella, idezett, hivek_uj, hivek_regi):
        """`TAHOT` tételek az új igehelyekre (a versben a Strong áll, a régiében nem), ill. az új héber szavakra."""
        k, ki = V.strong_kulcs(st), []
        for h in sorted(hivek_uj):
            if h in self.v.vers:
                szo = [w[1] for w in self.v.vers[h] if k in w[2]]
                regiben = any(k in w[2] for r in hivek_regi if r in self.v.vers for w in self.v.vers[r])
                if szo and not regiben:
                    ki.append((h, szo[0]))
        p = self.v.proba(st, idezett, regi, uj, '', '')
        if p['eredmeny'] == 'uj' and V.valtozo(regi, uj)[1]:
            ki += p['uj']
        ki = [(h, q.strip()) for h, q in ki if self.jegyzek.idezet_megvan('TAHOT', h, q.strip())]
        return ['TAHOT::%s::igazol::%s' % x for x in dict.fromkeys(ki)]


def hianyzik(tetelek, regi, uj, cella):
    t = [x.split('::', 3) for x in tetelek]
    return AT.igazolas_hianya(regi, uj, [(x[1], x[3]) for x in t], cella)


def kell_igazolas(ok, regi, uj):
    return AT.ok_osztaly(ok) in AT.IGAZOLANDO or bool(AT.idegen_valtozas(regi, uj, ok))


def ok_norm(ok):
    ki = []
    for p in ok.split('+'):
        a = p.replace('azonositatlan:', '')
        ki.append(p if p in NORM_OK else a if a in NORM_OK else 'azonositatlan:' + a)
    return '+'.join(ki)


# ------------------------------------------------------------------------------------------------ magyar jel
NYELV = {'arabic': 'arab', 'ethiopic': 'etióp', 'syriac': 'szír'}


def horgony_jelek(t):
    """A két nyelvben közös jelek: héber szó, szám, idegen írás, sziglum (nagybetűs latin)."""
    return [('h', D.mh(m['heb'])) if m['heb'] else ('n', m['num']) if m['num'] else ('f', D.irott(m['f'])) if m['f']
            else ('w', m['w']) for m in J.TOK.finditer(t)
            if m['num'] or m['f'] or (m['heb'] and D.mh(m['heb'])) or (m['w'] and m['w'][0].isupper())]


def magyar_jel(hu, en, q):
    """A `hu` cella azon „[…]” helye, amely az `en[q:q+3]` jel párja: (pozíció, pontszám) vagy None."""
    elott = J.jelek(en[max(q - 60, 0):q].split(POT)[-1], {})
    nyelv = next((NYELV[x[0]] for x in reversed(elott) if x[0] in NYELV), None)
    a, b = horgony_jelek(en[max(q - 90, 0):q]), horgony_jelek(en[q + 3:q + 93])
    ki = []
    for m in re.finditer(re.escape(POT), hu):
        h = m.start()
        x, y = horgony_jelek(hu[max(h - 90, 0):h]), horgony_jelek(hu[h + 3:h + 93])
        p = sum((collections.Counter(a[-4:]) & collections.Counter(x[-5:])).values()) \
            + sum((collections.Counter(b[:4]) & collections.Counter(y[:5])).values())
        if a[-1:] == x[-1:] and a:
            p += 2
        if b[:1] == y[:1] and b:
            p += 2
        if nyelv and nyelv in hu[max(h - 25, 0):h].lower():
            p += 3
        elif nyelv:
            p -= 3
        ki.append((p, h))
    ki.sort(reverse=True)
    if not ki or ki[0][0] < 6 or (len(ki) > 1 and ki[1][0] == ki[0][0]):
        return None
    return ki[0][1], ki[0][0]


# ------------------------------------------------------------------------------------------------ lista
def lista():
    v = V.Versek()
    idezo = Idezo(v)
    regi_np = {r['azon']: r for r in naplo_sorok(git(ELOTTE, MAPPA + 'naplo.tsv')) if r['fajta'] == 'csere'}
    mai_np = {r['azon']: r for r in naplo_sorok(git(KIND, MAPPA + 'naplo.tsv')) if r['fajta'] == 'csere'}
    nyers = tablak(lambda p: git(ALAP, p))
    mai = tablak(lambda p: git(KIND, p))
    jelolt_t = tablak(lambda p: git(ELOTTE, p))

    cellak = collections.defaultdict(list)                   # (tábla, kulcs) -> azonok, pozíció szerint
    rp = {}
    for a, r in regi_np.items():
        cellak[(r['tabla'], r['kulcs'])].append(a)
    for c, azonok in cellak.items():
        azonok.sort(key=lambda a: int(regi_np[a]['pozicio']))
        e = 0
        for a in azonok:
            r = regi_np[a]
            rp[a] = int(r['pozicio']) - e
            e += len(r['uj']) - len(r['regi'])
            if nyers[c][MEZO[c[0]]][rp[a]:rp[a] + len(r['regi'])] != r['regi']:
                raise SystemExit('HIBA: nyers pozíció: %s' % a)

    # a mai állapot mint döntés
    mai_uj = {a: mai_np[a]['uj'] if a in mai_np else None for a in regi_np}
    dontes = dict(mai_uj)
    ok_miert = {a: 'mai' for a in regi_np}

    A = {x['azon']: x for x in tsv(MAPPA + 'atolvasas.tsv')}
    ig_of = {}
    for x in A.values():
        for a in x['naplo_azonok'].split(';'):
            ig_of[a] = x
            if x['forras'] == 'visszaallitott':
                dontes[a] = regi_np[a]['uj'] if x['dontes'] == 'javitott' else None
                ok_miert[a] = 'átolvasás %s' % x['azon']
            elif x['dontes'] == 'nyers':
                dontes[a] = None
                ok_miert[a] = 'átolvasás %s: %s' % (x['azon'], x['eredmeny'])

    # jelek
    jel = tsv(MAPPA + 'jel_igen_eset.tsv')
    kivetel = {}                                             # azon -> ok
    jel_vissza = []
    for x in jel:
        a = x['naplo_azon']
        k = (x['strong'], x['szakasz'])
        if a in VAK5:
            kivetel[a] = 'a vak mintában hamis jel'
        elif a in SZERKEZETI4:
            kivetel[a] = 'azonos szerkezetű hely („above” / „Schw”): nincs kiesett szó'
        elif x['csoport'] == '2':
            if k in JEL17:
                r = regi_np[a]
                c = (r['tabla'], r['kulcs'])
                en = jelolt_t[c]['szoveg']
                p = int(r['pozicio'])
                q_ = x['sefaria_idezet']
                jk = J.jelek(q_, v.konyv)
                van = False
                for m_ in re.finditer(re.escape(POT), r['uj']):
                    q = p + m_.start()
                    elott = J.jelek(en[max(q - 60, 0):q], v.konyv)[-1:]
                    van = van or any(y[3] == 'f' for i, z in enumerate(jk) if elott and J.illik(z, elott[0])
                                     for y in jk[i + 1:i + 6])
                if not van:
                    kivetel[a] = '2. csoport, a 17 között: az idézetben 5 szón belül nincs idegen írás'
                    print('  17-ből kimarad:', a, k, q_)
                else:
                    jel_vissza.append(a)
            else:
                kivetel[a] = '2. csoport: a Sefaria folyamatos szöveget ír'
        else:
            jel_vissza.append(a)
    talalt17 = {(x['strong'], x['szakasz']) for x in jel if x['csoport'] == '2'} & JEL17
    if talalt17 != JEL17:
        print('  a 17 közül nincs a 2. csoportban:', sorted(JEL17 - talalt17))
    for a in jel_vissza:
        dontes[a], ok_miert[a] = regi_np[a]['uj'], 'jel vissza'
    for a in kivetel:
        dontes[a], ok_miert[a] = None, 'jel kivétel'

    # vak minták rontott cseréi (31 + 4) és a H4828 / H1928 / H1909 párok
    with open(os.path.join(GY, MAPPA, 'vak/rontott.tsv'), encoding='utf-8') as f:
        rontott = {x.split('\t')[1] for x in f.read().split('\n')[1:] if x}
    uk = {x['vak_azon']: x for x in tsv(MAPPA + 'vak/utana_kulcs.tsv')}
    uj4 = {uk[x['vak_azon']]['naplo_azon'] for x in tsv(MAPPA + 'vak/utana_itelet.tsv')
           if x['jobb'] == uk[x['vak_azon']]['regi_betuje']}
    if len(rontott) != 31 or len(uj4) != 4:
        raise SystemExit('HIBA: rontott %d + %d' % (len(rontott), len(uj4)))
    par = {'bdb_pr-06880', 'bdb_pr-06882', 'bdb_pr-06813', 'bdb_pr-58055', 'bdb_pr-58056', 'bdb_pr-58776'}
    for a in list(uj4):
        r = regi_np[a]
        st = re.search(r'strong=([^|]+)', r['kulcs'])[1]
        par |= {b for b, s in regi_np.items() if (s['regi'], s['uj']) == (r['regi'], r['uj'])
                and re.search(r'strong=%s(\||$)' % st, s['kulcs'])}
    rontott_mind = rontott | uj4 | par
    for a in rontott_mind:
        if a in ig_of and A and (ig_of[a]['forras'] == 'megmaradt' or ig_of[a]['dontes'] == 'nyers'
                                 or a in (uj4 | par)):
            pass
        if a in ig_of and ig_of[a]['dontes'] == 'javitott' and dontes[a] is not None:
            print('  rontott, de az átolvasás javítottat ír:', a, ig_of[a]['azon'])
        dontes[a], ok_miert[a] = None, 'a vak mintában rontott'

    # saját igazolás híján nyersre (a #1456 eszközének próbájából)
    forced = {}
    if os.path.exists(os.path.join(GY, FORCED)):
        forced = {x['naplo_azon']: x['ok'] for x in tsv(FORCED)}
    for a in forced:
        dontes[a], ok_miert[a] = None, 'saját igazolás nélkül'

    # harmadik alak
    atvitt = {}                                              # (tábla, kulcs) -> [(rs, re, új, adat)]
    harmadik, elbukott = [], []
    for ig, (elott, utan, uj, vers, elem) in HARMADIK.items():
        x = A[ig]
        for a in x['naplo_azonok'].split(';'):
            r = regi_np[a]
            c = (r['tabla'], r['kulcs'])
            t = nyers[c][MEZO[c[0]]]
            rs, re_ = rp[a], rp[a] + len(r['regi'])
            for _ in range(elott):
                rs = t.rfind(' ', 0, max(rs - 1, 0)) + 1
            for _ in range(utan):
                m = re.compile(r'\s*\S+').match(t, re_)
                re_ = m.end() if m else re_
            st = re.search(r'strong=([^|]+)', r['kulcs'])[1]
            seg = t[rs:re_]
            cella = t[:rs] + uj + t[re_:]
            igehely = re.match(r'.+ (\d+):(\d+)$', elem)
            k = V.strong_kulcs(st)
            jelolt = ''
            tahot, sef = '', ''
            if vers in v.vers:
                if igehely:
                    szo = [w[1] for w in v.vers[vers] if k in w[2]]
                    tahot = szo[0] if szo else ''
                    cv = '%s:%s' % (igehely[1], igehely[2])

                    def horgony(t_, linkek, cel=elem):
                        return [(a_, z) for a_, z, h in linkek if h == cel]
                    q = idezo.idezet(st, horgony, lambda f, q_, hv, cel=elem: cel in hv
                                     and igehely[2] in AT.szamok(q_)[-30:] + re.findall(r'\d+', q_))
                    sef = q
                else:
                    minta = V.szavak(elem.replace('־', ' '))
                    w = v.vers[vers]
                    for i in range(len(w) - len(minta) + 1):
                        if all(y[0].endswith(b) or y[0] == b for y, (b, _r) in zip(w[i:], minta)):
                            tahot = ''.join(y[1] for y in w[i:i + len(minta)])
                            break
                    kell = [b for b, _r in minta]

                    def horgony(t_, linkek, kell=kell):
                        return [(m.start(), m.end()) for m in re.finditer('[\u0591-\u05f4]+', t_)
                                if any(y.endswith(kell[0]) for y in AT.mssh(m[0]))]

                    def jo(f, q_, hv, kell=kell, t=t, rs=rs, re_=re_):
                        szavai = AT.mssh(q_)
                        if not all(any(y.endswith(b) for y in szavai) for b in kell):
                            return False
                        kornyezet = set(AT.mssh(t[max(rs - 120, 0):rs] + ' ' + t[re_:re_ + 120])) - set(kell)
                        szam = set(re.findall(r'\d+:\d+', t[max(rs - 80, 0):re_ + 80]))
                        return bool({y for y in kornyezet if len(y) > 2} & set(szavai) or szam & set(AT.szamok(q_)))
                    sef = idezo.idezet(st, horgony, jo)
            if tahot and sef and idezo.jegyzek.idezet_megvan('TAHOT', vers, tahot.strip()) \
                    and idezo.jegyzek.idezet_megvan('SEFARIA_BDB', *sef):
                tanuk = 'TAHOT::%s::igazol::%s ;; SEFARIA_BDB::%s::igazol::%s' % ((vers, tahot.strip()) + sef)
                atvitt.setdefault(c, []).append((rs, re_, uj if seg != uj else seg, dict(
                    azon=a, tanuk=tanuk, ig=ig, rejected=r['uj'])))
                dontes[a], ok_miert[a] = None, 'harmadik alak'
                harmadik.append((ig, a, seg, uj))
            else:
                elbukott.append((ig, a, uj, 'vers: %s' % ('igen' if tahot else 'nem'),
                                 'Sefaria: %s' % ('igen' if sef else 'nem')))
    # a többi harmadik alak (nincs mindkét tanú, vagy nem egyértelmű): nyers, nyitott listában a javasolt alakkal
    javasolt = {}
    for ig, x in A.items():
        if 'harmadik' in x['megjegyzes']:
            for a in x['naplo_azonok'].split(';'):
                javasolt[a] = (x['megjegyzes'], x['idezet'])
    harm_ok = {h[1] for h in harmadik}

    # magyar jelek ki (a kivételek párja)
    magyar_ki, magyar_nincs, mar = [], [], set()
    for a, ok in kivetel.items():
        r = regi_np[a]
        c = (r['tabla'], r['kulcs'])
        en = jelolt_t[c]['szoveg']
        st, sz = (z.split('=')[1] for z in c[1].split('|'))
        for q, (d, h) in [(int(r['pozicio']) + m_.start(), dh) for m_ in re.finditer(re.escape(POT), r['uj'])
                          for dh in nyers.items()]:
            if d[0] != HU or h['strong'] != st or h['jelentes_szam'] not in ('sz' + sz, 'teljes'):
                continue
            t = h['forditas_hu']
            m = magyar_jel(t, en, q) if POT in t else None
            if a in MAGYAR_KEZI and POT in t:
                i_ = t.find(MAGYAR_KEZI[a] + POT)
                m = (i_ + len(MAGYAR_KEZI[a]), 99) if i_ >= 0 else m
            if m is None:
                magyar_nincs.append((a, st, sz, h['jelentes_szam'], POT in t))
                continue
            i = m[0]
            if (d, i) in mar:
                continue
            mar.add((d, i))
            rs, re_ = (i - 1, i + 3) if t[i - 1:i] == ' ' else (i, i + 4 if t[i + 3:i + 4] == ' ' else i + 3)
            # a csere nem üres régi és új résszel: az előtte álló szóval
            rs = t.rfind(' ', 0, rs) + 1
            uj = (t[rs:i].rstrip() if t[i - 1:i] == ' ' else t[rs:i]) + t[i + 3:re_]
            magyar_ki.append((d, rs, re_, uj, a, ok, t[max(i - 50, 0):i + 40]))
    for d, rs, re_, uj, a, ok, idez in magyar_ki:
        atvitt.setdefault(d, []).append((rs, re_, uj, dict(azon='jel:' + a, tanuk='', ig='', magyar_jel=ok)))

    # a 12 álefes kötés (1cf70d523 nyersre állította): a kötőjeles alak marad (a szerkesztő, 2026-12-23)
    alef = alef_sorok()
    for (p_, st, sz), magok in alef.items():
        c = (p_, ('strong=%s|sorszam=%s' % (st, sz)) if p_ == EN else
             next(k for (t_, k), h in nyers.items() if t_ == HU and h['strong'] == st and h['jelentes_szam'] == sz))
        t = nyers[c][MEZO[c[0]]]
        for mag, db in magok.items():
            helyek = [m.start() for m in re.finditer(re.escape(mag), t)]
            if len(helyek) != db:
                raise SystemExit('HIBA: %s %s: %d álefes hely, %d várt' % (st, mag, len(helyek), db))
            for i in helyek:
                uj = RO['maqqef_alef_javit'](mag)
                if uj == mag or uj.count('\u05be') != 1:
                    raise SystemExit('HIBA: maqqef_alef_javit: %s' % mag)
                atvitt.setdefault(c, []).append((i, i + len(mag), uj, dict(
                    azon='alef:%s:%s:%s:%d' % (p_ == EN and 'en' or 'hu', st, sz, i), tanuk='', ig='')))

    # H0108 sz4: a nyers TSV-ben „1Arabic” állt, ezért a szabály eddig nem látta a kiesést (F240 L8-D1)
    for p_, kulcs_, nev_ in ((EN, 'strong=H0108|sorszam=4', 'Arabic'),
                             (HU, next(k for (t_, k), h in nyers.items() if t_ == HU and h['strong'] == 'H0108'
                                       and h['jelentes_szam'] == 'sz4'), 'arab')):
        c = (p_, kulcs_)
        t = nyers[c][MEZO[p_]]
        helyek = [m.start() for m in re.finditer(r'%s(?= \w)' % nev_, t)]
        if len(helyek) != 1:
            raise SystemExit('HIBA: H0108: %d hely' % len(helyek))
        i = helyek[0]
        atvitt.setdefault(c, []).append((i, i + len(nev_), nev_ + ' ' + POT, dict(
            azon='l8:%s:H0108' % ('en' if p_ == EN else 'hu'), tanuk='', ig='')))

    # a saját idézet nélkül nyersre állított idegen szó helye nem maradhat jelöletlen: a jel áll a helyén
    for a in forced:
        r = regi_np[a]
        if r['tabla'] != EN or not re.search('[\u0600-\u08ff\u1200-\u139f]', r['uj']) or POT in r['uj']:
            continue
        c = (r['tabla'], r['kulcs'])
        atvitt.setdefault(c, []).append((rp[a], rp[a] + len(r['regi']), r['regi'] + ' ' + POT, dict(
            azon='l8:en:' + a, tanuk='', ig='')))

    # a végleges csereintervallumok a nyers cellákon
    vegso = {}                                               # cella -> [(rs, re, új, meta)]
    for c in set(cellak) | set(atvitt):
        t = nyers[c][MEZO[c[0]]]
        lista_ = [(rp[a], rp[a] + len(regi_np[a]['regi']), dontes[a], dict(azon=a)) for a in cellak.get(c, [])
                  if dontes[a] is not None and dontes[a] != regi_np[a]['regi']]
        for rs, re_, uj, meta in atvitt.get(c, []):
            bent = [x for x in lista_ if x[0] < re_ and rs < x[1]]
            if bent:                                          # átfedés: egy cserévé
                a_, z_ = min([rs] + [x[0] for x in bent]), max([re_] + [x[1] for x in bent])
                s = t[a_:rs] + uj + t[re_:z_]
                for x in sorted(bent, reverse=True):
                    if x[1] <= rs:
                        s = s[:x[0] - a_] + x[2] + s[x[1] - a_:]
                    elif x[0] >= re_:
                        d_ = len(uj) - (re_ - rs)
                        s = s[:x[0] - a_ + d_] + x[2] + s[x[1] - a_ + d_:]
                    else:
                        print('  átfedés (a harmadik alak / jel felülírja):', meta.get('azon'), x[3]['azon'])
                        meta.setdefault('elnyelt', []).append(x[3]['azon'])
                    lista_.remove(x)
                meta['osszevont'] = [x[3]['azon'] for x in bent]
                rs, re_, uj = a_, z_, s
            lista_.append((rs, re_, uj, meta))
        lista_.sort(key=lambda x: x[0])
        for x, y in zip(lista_, lista_[1:]):
            if x[1] > y[0]:
                raise SystemExit('HIBA: átfedő cserék: %s %s' % (x[3], y[3]))
        vegso[c] = lista_

    # a mai cellához mért változások
    valtozasok = []
    for c, lista_ in sorted(vegso.items()):
        t = nyers[c][MEZO[c[0]]]
        most = [(rp[a], rp[a] + len(regi_np[a]['regi']), mai_uj[a], a) for a in cellak.get(c, [])
                if mai_uj[a] is not None and mai_uj[a] != regi_np[a]['regi']]
        e, s = 0, t
        for rs, re_, uj, _a in sorted(most):
            s = s[:rs + e] + uj + s[re_ + e:]
            e += len(uj) - (re_ - rs)
        if s != mai[c][MEZO[c[0]]]:
            raise SystemExit('HIBA: a mai cella nem épül újra: %s' % (c,))
        iv = sorted([(x[0], x[1]) for x in most] + [(x[0], x[1]) for x in lista_])
        regiok = []
        for a_, z_ in iv:
            if regiok and a_ < regiok[-1][1]:
                regiok[-1][1] = max(regiok[-1][1], z_)
            else:
                regiok.append([a_, z_])

        def szakasz(cserek, a_, z_):
            r_, i = '', a_
            for x in sorted(cserek, key=lambda x: x[0]):
                if x[0] >= a_ and x[1] <= z_:
                    r_ += t[i:x[0]] + x[2]
                    i = x[1]
            return r_ + t[i:z_]
        for a_, z_ in regiok:
            elotte, utana = szakasz(most, a_, z_), szakasz(lista_, a_, z_)
            if elotte == utana:
                continue
            p = a_ + sum(len(x[2]) - (x[1] - x[0]) for x in most if x[1] <= a_)
            if not elotte:
                raise SystemExit('HIBA: üres régi rész: %s %d' % (c, a_))
            forras = [x[3] for x in most if x[0] >= a_ and x[1] <= z_] + [
                x[3]['azon'] for x in lista_ if x[0] >= a_ and x[1] <= z_]
            forras = list(dict.fromkeys(forras))
            miert = '; '.join(dict.fromkeys(ok_miert.get(f, 'magyar jel ki' if f.startswith('jel:') else
                                                         'álefes kötés vissza' if f.startswith('alef:') else
                                                         'jelöletlen kiesés (H0108)' if f.startswith('l8:') else 'mai')
                                            for f in forras))
            cella = s
            hely = [m.start() for m in re.finditer('(?=%s)' % re.escape(elotte), cella)]
            valtozasok.append([c[0], c[1], MEZO[c[0]], '%d/%d' % (hely.index(p) + 1, len(hely)), str(p), elotte, utana,
                               miert, ';'.join(forras)])

    # kísérő mezők: eredet, belso_fejek (angol), forras_hash (magyar), bdb_forras_jelolt
    cel = {}
    for c in set(vegso) | set(k for k in mai if mai[k][MEZO[k[0]]] != nyers[k][MEZO[k[0]]]):
        t = nyers[c][MEZO[c[0]]]
        e = 0
        for rs, re_, uj, _m in vegso.get(c, []):
            t = t[:rs + e] + uj + t[re_ + e:]
            e += len(uj) - (re_ - rs)
        cel[c] = t
    veg = lambda c: cel.get(c, mai[c][MEZO[c[0]]])

    def osztaly_nev(a):
        if a.startswith('alef:'):
            return ['maqqef']
        if a.startswith('l8:'):
            return ['hivatkozas']
        return [x for x in ok_norm(regi_np[a]['ok']).replace('azonositatlan:', '').split('+')] if a in regi_np else ['egyeb']
    kisero = []

    def kis(c, mezo, uj):
        if mai[c][mezo] != uj:
            kisero.append([c[0], c[1], mezo, '-', '0', mai[c][mezo], uj, 'kisero', ''])
    sha = lambda jel_, t: hashlib.sha1(' '.join(x for x in (jel_, t) if x).encode('utf-8')).hexdigest()
    # a hamis jel kivétele a nyers TSV-től jóváhagyott eltérés: a szakasz nem „nyers” (teszt_bont Nezet)
    hamis = {(EN, regi_np[a]['kulcs']) for a in kivetel}
    for c in mai:
        if c[0] != EN:
            continue
        t = veg(c)
        if t == nyers[c]['szoveg']:
            kis(c, 'belso_fejek', nyers[c]['belso_fejek'])
            kis(c, 'eredet', 'javitott:hivatkozas' if c in hamis else 'nyers')
        elif t != mai[c]['szoveg'] or mai[c]['eredet'] == 'nyers':
            bf = jelolt_t[c]['belso_fejek'] or mai[c]['belso_fejek']
            kis(c, 'belso_fejek', S.M.fej_igazit(t, bf)[0] if bf else bf)
            marad = set()
            for _a, _z, _u, m in vegso.get(c, []):
                marad |= {'maqqef' if x.startswith(('sef_', 'vers_')) or x in ('egyeb', 'szorend') else x
                          for x in osztaly_nev(m['azon'])}
            jo = [x for x in (jelolt_t[c]['eredet'].split(':', 1) + [''])[1].split(',') if x]
            kis(c, 'eredet', 'javitott:' + ','.join([x for x in jo if x in marad] or jo or sorted(marad)))
    # forras_hash: minden BDB `sz<n>` sor a végleges angol szakasz SHA-1-e (a 13. szabály mércéje); a `teljes` sor
    # forrása nem a szakasztábla, az nem változik
    sha = lambda jel_, t: hashlib.sha1(' '.join(x for x in (jel_, t) if x).encode('utf-8')).hexdigest()
    szakasz = {(mai[c]['strong'], mai[c]['sorszam']): c for c in mai if c[0] == EN}
    for c in mai:
        if c[0] != HU:
            continue
        m_ = re.fullmatch(r'sz(\d+)', mai[c]['jelentes_szam'])
        if m_:
            sz = szakasz[(mai[c]['strong'], m_[1])]
            kis(c, 'forras_hash', sha(mai[sz]['jel'], veg(sz)))
    # bdb_forras_jelolt: a döntés előtti sorok + a visszaállított (élő javítás nélküli) angol cserék
    alap_j = git(ELOTTE, JELOLT).split('\n')
    mai_j = git(KIND, JELOLT).split('\n')
    ji = {c_: i for i, c_ in enumerate(next(x for x in alap_j if x and not x.startswith('#')).split('\t'))}
    megvan = {tuple(x.split('\t')[ji[k]] for k in ('strong', 'sorszam', 'forras_alak', 'javitott_alak'))
              for x in alap_j if x and not x.startswith('#')}
    elo = {m['azon'] for l in vegso.values() for *_x, m in l} | {a for l in vegso.values() for *_x, m in l
                                                                 for a in m.get('osszevont', [])}
    uj_j = []
    for a, r in sorted(regi_np.items()):
        if r['tabla'] != EN or a in elo:
            continue
        st, sz = (z.split('=')[1] for z in r['kulcs'].split('|'))
        k = (st, sz, r['regi'], r['uj'])
        if k in megvan:
            continue
        megvan.add(k)
        sor = {'strong': st, 'sorszam': sz, 'bdb_id': mai[(EN, r['kulcs'])]['bdb_id'], 'hiba': r['ok'], 'szo_sorszam': '',
               'elofordulas': '1', 'forras_alak': r['regi'], 'javitott_alak': r['uj'], 'allapot': 'jelolt_marad',
               'indok': 'nyersen áll (a szerkesztő, 2026-12-23): ' + ok_miert[a],
               'proveniencia': 'scope=%s | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23' % st, 'tanu': ''}
        uj_j.append('\t'.join(sor[c_] for c_ in ji))
    cel_j = (alap_j[:-1] + uj_j + ['']) if alap_j[-1] == '' else alap_j + uj_j
    mc, cc = collections.Counter(x for x in mai_j if x), collections.Counter(x for x in cel_j if x)
    for x in (mc - cc).elements():
        kisero.append([JELOLT, '', '#sor', '-', '0', json.dumps(x, ensure_ascii=False), '""', 'kisero', ''])
    for x in (cc - mc).elements():
        kisero.append([JELOLT, '', '#sor', '-', '0', '""', json.dumps(x, ensure_ascii=False), 'kisero', ''])

    V.tsv_ir('vegso_valtozasok.tsv', 'A végleges beírás teljes változáslistája a %s állapothoz képest (F241-KI23.9). '
             'pozicio: a mai cellában; `kisero`: kísérő mező. | forras=archivum/bdb_egyreteg/veglegesit.py | '
             'ts=2026-12-23' % KIND,
             ['tabla', 'kulcs', 'mezo', 'elofordulas', 'pozicio', 'regi', 'uj', 'ok', 'forras_azon'], valtozasok + kisero)
    with open(os.path.join(GY, ADAT), 'w', encoding='utf-8') as f:
        json.dump({'vegso': [[c[0], c[1], l] for c, l in sorted(vegso.items())], 'ok_miert': ok_miert,
                   'kivetel': kivetel, 'magyar_ki': [[x[0][1], x[4], x[5], x[6]] for x in magyar_ki],
                   'magyar_nincs': magyar_nincs, 'harmadik': harmadik, 'elbukott': elbukott, 'javasolt': javasolt,
                   'rontott': sorted(rontott_mind), 'forced': forced, 'dontes': dontes}, f, ensure_ascii=False)
    print('változás:', len(valtozasok), dict(collections.Counter(x[0] for x in valtozasok)), 'kísérő:', len(kisero),
          dict(collections.Counter(x[2] for x in kisero)))
    print('harmadik kéttanús:', len(harmadik), 'csere;', len({h[0] for h in harmadik}), 'átolvasás-sor | nyersen:',
          len({a for a in javasolt if a not in harm_ok}), 'naplósor')
    print('jel vissza', len(jel_vissza), 'kivétel', len(kivetel), 'magyar jel ki', len(magyar_ki),
          'magyar pár nélkül', len(magyar_nincs))


# ------------------------------------------------------------------------------------------------ beírás
def olvas_fajl(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return f.read()


def beir(gyoker):
    with open(os.path.join(GY, LISTA), encoding='utf-8') as f:
        L = [x.split('\t') for x in f.read().split('\n')[2:] if x]
    fajlok = {p: olvas_fajl(os.path.join(gyoker, p)).split('\n') for p in (EN, HU, JELOLT)}
    for p in fajlok:
        if '\n'.join(fajlok[p]) != git(KIND, p):
            raise SystemExit('HIBA: %s nem a kiinduló állapot' % p)
    index, oszl = {}, {}
    for p in (EN, HU):
        ix, sorok = tabla(fajlok[p])
        oszl[p] = ix
        for n, m in sorok:
            d = dict(zip(ix, m))
            index[(p, kulcs_of(p, d))] = n
    cellak = collections.defaultdict(list)
    jel_ki, jel_be = collections.Counter(), []
    for x in L:
        if x[0] == JELOLT:
            regi, uj = json.loads(x[5]), json.loads(x[6])
            if regi:
                jel_ki[regi] += 1
            if uj:
                jel_be.append(uj)
        else:
            cellak[(x[0], x[1], x[2])].append(x)
    vegrehajtva = 0
    for (p, kulcs, mezo), l in cellak.items():
        n = index[(p, kulcs)]
        m = fajlok[p][n].split('\t')
        i = oszl[p][mezo]
        if l[0][7] == 'kisero':
            (x,) = l
            if m[i] != x[5]:
                raise SystemExit('HIBA: %s %s %s: a régi érték nem egyezik' % (p, kulcs, mezo))
            m[i] = x[6]
            vegrehajtva += 1
        else:
            t = m[i]
            for x in sorted(l, key=lambda x: -int(x[4])):
                q = int(x[4])
                if t[q:q + len(x[5])] != x[5]:
                    raise SystemExit('HIBA: %s %s: a %d. helyen nem a `regi` áll' % (p, kulcs, q))
                t = t[:q] + x[6] + t[q + len(x[5]):]
                vegrehajtva += 1
            m[i] = t
        fajlok[p][n] = '\t'.join(m)
    j = []
    for x in fajlok[JELOLT]:
        if jel_ki[x]:
            jel_ki[x] -= 1
            vegrehajtva += 1
        else:
            j.append(x)
    if j[-1] == '':
        j = j[:-1] + jel_be + ['']
    else:
        j += jel_be
    vegrehajtva += len(jel_be)
    fajlok[JELOLT] = j
    # listán kívüli változás: minden eltérő cellának a listában kell állnia, és a listabeli eredményt adnia
    kivul = collections.Counter()
    for p in (EN, HU):
        regi = git(KIND, p).split('\n')
        if len(regi) != len(fajlok[p]):
            raise SystemExit('HIBA: sorszám %s' % p)
        nev = {n: k for (pp, k), n in index.items() if pp == p}
        fej = list(oszl[p])
        for n, (a, b) in enumerate(zip(regi, fajlok[p])):
            if a != b:
                for i, (u, w) in enumerate(zip(a.split('\t'), b.split('\t'))):
                    if u != w and (p, nev.get(n), fej[i]) not in cellak:
                        kivul[p] += 1
    for p, t in fajlok.items():
        with open(os.path.join(gyoker, p), 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(t))
    terv = collections.Counter(x[0] for x in L)
    print('tervezett:', len(L), dict(terv))
    print('tényleges:', vegrehajtva)
    print('listán kívüli: angol %d, magyar %d' % (kivul[EN], kivul[HU]))
    for p in (EN, HU, JELOLT):
        print('sha256', p, hashlib.sha256(open(os.path.join(gyoker, p), 'rb').read()).hexdigest())


# ------------------------------------------------------------------------------------------------ napló
def ki_tsv(gyoker, nev, megj, fej, sorok):
    with open(os.path.join(gyoker, MAPPA, nev), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(['# ' + megj, '\t'.join(fej)]
                          + ['\t'.join(' '.join(x.split()) if ('\t' in x or '\n' in x or '\r' in x) else x
                                       for x in s) for s in sorok]) + '\n')


def naplo(gyoker):
    v = V.Versek()
    idezo = Idezo(v)
    with open(os.path.join(GY, ADAT), encoding='utf-8') as f:
        A_ = json.load(f)
    regi_np = {r['azon']: r for r in naplo_sorok(git(ELOTTE, MAPPA + 'naplo.tsv')) if r['fajta'] == 'csere'}
    mai_np = {r['azon']: r for r in naplo_sorok(git(KIND, MAPPA + 'naplo.tsv')) if r['fajta'] == 'csere'}
    nyers = tablak(lambda p: git(ALAP, p))
    veg = tablak(lambda p: olvas_fajl(os.path.join(gyoker, p)))
    atolv = {a: x for x in tsv(MAPPA + 'atolvasas.tsv') for a in x['naplo_azonok'].split(';')}
    jel = {x['naplo_azon']: x for x in tsv(MAPPA + 'jel_igen_eset.tsv')}
    ell = set()
    for ref in (ELOTTE, KIND):
        s = git(ref, MAPPA + 'ellentmondas.tsv').split('\n')
        ell |= {x.split('\t')[0] for x in s[2:] if x and x.split('\t')[-1] != 'uj'}
    with open(os.path.join(GY, MAPPA, 'ellentmondas.tsv'), encoding='utf-8') as f:
        ell_mind = {x.split('\t')[0] for x in f.read().split('\n')[2:] if x}
    ell_mind |= {x.split('\t')[0] for x in git(ELOTTE, MAPPA + 'ellentmondas.tsv').split('\n')[2:] if x}

    # az angol szakaszok a magyar `teljes` sorok idézett verseihez
    parok = collections.defaultdict(list)
    for c_t, c_k, lista_ in A_['vegso']:
        if c_t == EN:
            st, sz = (z.split('=')[1] for z in c_k.split('|'))
            for rs, re_, uj, _m in lista_:
                parok[(st,) + tuple(map(tuple, V.valtozo(nyers[(EN, c_k)]['szoveg'][rs:re_], uj)))].append(sz)

    def idezett(c, st, sz, regi, uj, cella, p):
        if c[0] == EN:
            return v.idezett(cella, p)
        cimek = [sz[2:]] if sz.startswith('sz') else parok.get((st,) + tuple(map(tuple, V.valtozo(regi, uj))), [])
        ki = []
        for z in cimek:
            d = veg.get((EN, 'strong=%s|sorszam=%s' % (st, z)))
            if d:
                ki += [h for h in v.idezett(d['szoveg'], len(d['szoveg']) // 2) if h not in ki]
        return ki or v.idezett(cella[max(p - 300, 0):p + 300], min(p, 300))

    sorok, bukik, sorszam = [], [], [max(int(a.rsplit('-', 1)[1]) for a in regi_np)]
    stat = collections.Counter()
    sorrend = sorted(A_['vegso'], key=lambda x: (x[0] != EN, min([int(regi_np[m['azon']]['azon'][-5:])
                                                                  for *_y, m in x[2] if m['azon'] in regi_np] or [10**6])))
    for c_t, c_k, lista_ in sorrend:
        c = (c_t, c_k)
        t, cella = nyers[c][MEZO[c_t]], veg[c][MEZO[c_t]]
        k = dict(z.split('=') for z in c_k.split('|'))
        st = k['strong']
        sz = k.get('sorszam') or k['jelentes_szam']
        e = 0
        for rs, re_, uj, meta in lista_:
            p = rs + e
            e += len(uj) - (re_ - rs)
            regi = t[rs:re_]
            if regi == uj:
                continue
            if cella[p:p + len(uj)] != uj:
                raise SystemExit('HIBA: %s: a napló nem egyezik a cellával' % meta['azon'])
            a = meta['azon']
            alap_ = None if a.startswith(('alef:', 'l8:')) else regi_np.get(a) or regi_np[a[4:]]
            if a.startswith('l8:'):
                sorszam[0] += 1
                azon = B.azonosito('bdb_pr', sorszam[0])
                ok, osz, tanuk = 'hivatkozas', 'kiesesjel', ['ATEMELT::kiesesjel']
                indok = ('jelöletlen kiesés: a nyelvnév után a „[…]” jel (F240 L8-D1 szabálya, az `en_jelol` is ezt adja)%s; '
                         'döntés: ' % ('; a beírt idegen szónak nem volt saját idézete (%s)' % a.split(':')[2]
                                       if a.split(':')[2].startswith('bdb_pr-') else '') + DONTES)
                prov = 'scope=%s | forras=eszkozok/bdb_rokon_kieses.py en_jelol | ts=2026-12-23' % st
                alap_st = st
            elif a.startswith('alef:'):
                sorszam[0] += 1
                azon = B.azonosito('bdb_pr', sorszam[0])
                ok, osz = 'maqqef', 'kotojel'
                indok = ('a maqqéf helyén álló álef feloldása (maqqef_alef_javit, F241-KI16-B0-10); döntés: ' + DONTES)
                prov = 'scope=%s | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23' % st
                alak = uj
                sef = idezo.idezet(st, lambda t_, l_, alak=alak: [(m.start(), m.end()) for m in
                                                                 re.finditer(re.escape(alak), t_)],
                                   lambda f, q, h, alak=alak: ''.join(alak.split()) in ''.join(q.split()))
                if not sef:
                    mss = AT.mssh(alak)
                    sef = idezo.idezet(st, lambda t_, l_: [(m.start(), m.end()) for m in
                                                          re.finditer('[\u0591-\u05f4]+', t_)
                                                          if AT.mssh(m[0])[:1] == mss[:1]][:20],
                                       lambda f, q, h, mss=mss: ' %s ' % ' '.join(mss) in ' %s ' % ' '.join(AT.mssh(q)))
                tanuk = ['ATEMELT::kotojel'] + (['SEFARIA_BDB::%s::igazol::%s' % sef] if sef else [])
                stat['álefes kötés, Sefaria-tétel %s' % ('van' if sef else 'nincs')] += 1
            elif a.startswith('jel:'):
                sorszam[0] += 1
                azon = B.azonosito('bdb_pr', sorszam[0])
                ok = 'hivatkozas'
                indok = 'a magyar „[…]” jel ki, mert az angol párja hamis jel: %s (%s)' % (meta['magyar_jel'], a[4:])
                prov = 'scope=%s | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23' % st
                tanuk = ['ATEMELT::kiesesjel']
                osz = 'kiesesjel'
            else:
                azon = a
                ok = ok_norm(alap_['ok'])
                for b in meta.get('osszevont', []):
                    if b != a and not b.startswith('jel:'):
                        ok = '+'.join(dict.fromkeys(ok.split('+') + ok_norm(regi_np[b]['ok']).split('+')))
                indok = alap_['indok'].split(' | döntés: ')[0].split(' | részleges')[0]
                prov = alap_['proveniencia']
                forras = mai_np.get(a) or alap_
                ket = [x for x in forras['tanuk'].split(' ;; ') if x.startswith(('TAHOT::', 'SEFARIA_BDB::'))]
                if meta.get('tanuk'):
                    tanuk = meta['tanuk'].split(' ;; ')
                    osz = 'harmadik'
                    indok = 'harmadik alak két tanúval (átolvasás %s); a javasolt „%s” elvetve | %s' % (
                        meta['ig'], meta['rejected'], indok)
                elif uj.count(POT) != regi.count(POT):
                    tanuk, osz = ['ATEMELT::kiesesjel'], 'kiesesjel'
                elif (any(x.startswith('TAHOT::') for x in ket) and any(x.startswith('SEFARIA_BDB::') for x in ket)
                      and uj == alap_['uj']):
                    tanuk, osz = ket, 'ket_tanu'
                else:
                    osz = AT.ok_osztaly(ok)
                    tanuk = ['ATEMELT::' + osz]
                    if kell_igazolas(ok, regi, uj):
                        tanuk += igazolas(v, idezo, st, c, sz, a, regi, uj, cella, p, atolv.get(a),
                                          idezett, ket)
                        hiany = hianyzik(tanuk[1:], regi, uj, cella) if tanuk[1:] else 'a sornak nincs saját tanúja'
                        if hiany:
                            bukik.append([a, 'angol' if c_t == EN else 'magyar', st, sz, osz, ok, regi, uj, hiany,
                                          'van' if tanuk[1:] else 'nincs'])
                if osz != 'harmadik' and osz != 'ket_tanu' and not a.startswith(('alef:', 'l8:')):
                    if a in ell_mind:
                        indok += ' | a Sefaria-cikk a nyers alakot (is) írja; a helyet a vers, ill. a soronkénti átolvasás dönti el'
                    indok += ' | döntés: ' + DONTES
            stat[('marad', osz, c_t == EN)] += 1
            sorok.append({'azon': azon, 'lanc': 'bdb_pr', 'fajta': 'csere', 'tabla': c_t, 'kulcs': c_k,
                          'mezo': MEZO[c_t], 'pozicio': str(p), 'regi': regi, 'uj': uj, 'ok': ok,
                          'tanuk': ' ;; '.join(tanuk), 'indok': ' '.join(indok.split()), 'proveniencia': prov,
                          'vonatkozik': ''})

    # származtatott és pótló sorok
    alap_sha = subprocess.run(['git', '-C', GY, 'rev-parse', ALAP], capture_output=True, check=True,
                              text=True).stdout.strip()
    allapot = B.Allapot(B.Tablak(GY, B.git_olvaso(GY, alap_sha)))
    ma = B.Tablak(gyoker)

    def uj_azon():
        return B.azonosito('bdb_pr', len(ki) + 1)
    ki, irt, terkep = [], set(), {}
    for r in sorok:
        regi_azon, r['azon'] = r['azon'], uj_azon()                # a beolvasztó folytonos sorszámot vár
        terkep[r['azon']] = regi_azon
        ki.append(r)
        ck = allapot.cellakulcs(r)
        if r['tabla'] == EN:
            irt.add(r['kulcs'])
        for d in allapot.lep(r):
            ki.append(B._szarmaztatott_sor(uj_azon(), 'bdb_pr', d))
            stat['forras_hash (motor)'] += 1
    # azok a szakaszok, amelyeknek minden javítása nyersre állt, de a fordításuk hash-e a javított szövegé volt: a
    # `forras_hash_potlas` csak a lánc által írt szakaszra szólhat, ezért a történet naplóba kerül (csere + visszavonás)
    rp = nyers_hely(regi_np, nyers)
    hu_t = ma.tabla(HU)
    for i in hu_t.adat_sorok():
        m_ = re.fullmatch('sz([0-9]+)', hu_t.cella(i, 'jelentes_szam'))
        if hu_t.cella(i, 'szotar') != 'BDB' or hu_t.cella(i, 'mezo') != 'forditas_hu' or not m_:
            continue
        kulcs = 'strong=%s|sorszam=%s' % (hu_t.cella(i, 'strong'), m_[1])
        d = veg[(EN, kulcs)]
        h0 = allapot.tablak.tabla(HU).cella(i, 'forras_hash')
        h1 = hu_t.cella(i, 'forras_hash')
        if kulcs in irt or h0 == h1:
            continue
        a, r_ = next((a, r_) for a, r_ in sorted(regi_np.items()) if r_['tabla'] == EN and r_['kulcs'] == kulcs
                     and nyers[(EN, kulcs)]['szoveg'][rp[a]:rp[a] + len(r_['regi'])] == r_['regi'])
        ok = ok_norm(r_['ok'])
        cs = {'azon': uj_azon(), 'lanc': 'bdb_pr', 'fajta': 'csere', 'tabla': EN, 'kulcs': kulcs, 'mezo': 'szoveg',
              'pozicio': str(rp[a]), 'regi': r_['regi'], 'uj': r_['uj'], 'ok': ok,
              'tanuk': 'ATEMELT::' + AT.ok_osztaly(ok),
              'indok': 'visszavont javítás (%s): a szakasz története a forras_hash pótlásához; döntés: %s' % (a, DONTES),
              'proveniencia': r_['proveniencia'], 'vonatkozik': ''}
        ki.append(cs)
        for d_ in allapot.lep(cs):
            ki.append(B._szarmaztatott_sor(uj_azon(), 'bdb_pr', d_))
        vv = dict(cs, azon=uj_azon(), fajta='visszavonas', regi=r_['uj'], uj=r_['regi'], tanuk='', vonatkozik=cs['azon'],
                  indok='a javítás nyersre állt: %s' % A_['ok_miert'][a])
        ki.append(vv)
        for d_ in allapot.lep(vv):
            ki.append(B._szarmaztatott_sor(uj_azon(), 'bdb_pr', d_))
        irt.add(kulcs)
        stat['visszavont csere+visszavonás pár'] += 1
    nem = []
    for tab, mezok, kulcsok in ((HU, ('forras_hash', 'megjegyzes'), HU_KULCS), (EN, ('belso_fejek',), ('strong', 'sorszam'))):
        a_, m_ = allapot.tablak.tabla(tab), ma.tabla(tab)
        for i0, i in zip(a_.adat_sorok(), m_.adat_sorok()):
            for mezo in mezok:
                x, y = a_.cella(i0, mezo), m_.cella(i, mezo)
                if x == y:
                    continue
                kulcs = '|'.join('%s=%s' % (o, m_.cella(i, o)) for o in kulcsok)
                if mezo == 'forras_hash':
                    sz_ = re.fullmatch('sz([0-9]+)', m_.cella(i, 'jelentes_szam'))
                    if not sz_ or 'strong=%s|sorszam=%s' % (m_.cella(i, 'strong'), sz_[1]) not in irt:
                        nem.append((kulcs, x, y))
                    ok = 'forras_hash_potlas'
                else:
                    ok = 'metaadat'
                ki.append({'azon': uj_azon(), 'lanc': 'bdb_pr', 'fajta': 'szarmaztatott', 'tabla': tab, 'kulcs': kulcs,
                           'mezo': mezo, 'pozicio': '0', 'regi': x, 'uj': y, 'ok': ok, 'tanuk': '',
                           'indok': 'a beolvasztás kísérő mezője (%s); döntés: %s' % (mezo, DONTES),
                           'proveniencia': 'scope=%s | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23'
                           % m_.cella(i, 'strong'), 'vonatkozik': ''})
                a_.ir(i0, mezo, y)
                stat[ok + ' ' + mezo] += 1
    for tab, mezok in ((EN, ('jel', 'szoveg', 'belso_fejek')), (HU, ('forditas_hu', 'forras_hash', 'megjegyzes'))):
        a_, m_ = allapot.tablak.tabla(tab), ma.tabla(tab)
        for mezo in mezok:
            if any(a_.cella(i0, mezo) != m_.cella(i, mezo) for i0, i in zip(a_.adat_sorok(), m_.adat_sorok())):
                raise SystemExit('HIBA: %s.%s nem épül újra' % (tab, mezo))
    print('forras_hash pótlás, amelynek a szakaszát a napló nem írta:', len(nem))
    fej = ('%s | lanc=bdb_pr | alap=%s | fogyasztó nem olvassa | uj_oszlop=%s:eredet | fejsor=%s'
           % (B.NAPLO_CIM, alap_sha, EN, EN))
    with open(os.path.join(gyoker, MAPPA, 'naplo.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join([fej, '\t'.join(B.NAPLO_OSZLOPOK)]
                          + ['\t'.join(s[o] for o in B.NAPLO_OSZLOPOK) for s in ki]) + '\n')
    ki_tsv(gyoker, 'kieg_fejlec.tsv', 'Kiegészítő sor a minőségőrnek (F241-KI23.9): új oszlop és fejsorok a táblában.',
           ['fajl', 'kulcs', 'iro', 'indok'],
           [[EN, '#fejlec', 'claude-sonnet-5-6', 'új `eredet` oszlop és gondozott fejsorok (F241-BDB1)']])
    for b_ in bukik:
        b_[0] = next(k_ for k_, v_ in terkep.items() if v_ == b_[0]) + ' (korábbi: %s)' % b_[0]
    ki_tsv(gyoker, 'azon_terkep.tsv', 'A végleges napló azonosítói és a korábbiak (F241-KI23.9). Az átolvasás, a vak '
           'minták, a nyitott és a tiltólista a korábbiakat használja.', ['vegleges_azon', 'korabbi_azon'],
           [list(x) for x in terkep.items()])
    bukik_fej = ['naplo_azon', 'nyelv', 'strong', 'szakasz', 'osztaly', 'ok', 'regi', 'uj', 'hiany', 'idezet']
    ki_tsv(gyoker, 'sajat_igazolas_hianya.tsv', 'Cserék, amelyeknek a saját tanúja nem fed le minden új elemet '
           '(F241-KI23.9).', bukik_fej, bukik)
    for x, y in sorted(stat.items(), key=str):
        print(x, y)
    print('saját igazolás hiányos:', len(bukik), dict(collections.Counter((b[4], b[9]) for b in bukik)))
    listak(gyoker, A_, regi_np, nyers, veg, [dict(r, azon=terkep[r['azon']]) for r in sorok], ell, jel, atolv)
    with open(os.path.join(GY, MAPPA, 'nyitott_kotesek.tsv'), encoding='utf-8') as f:
        kot = f.read().split('\n')
    kot = [x for x in kot if '(álef áll a határon)' not in x]
    with open(os.path.join(gyoker, MAPPA, 'nyitott_kotesek.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(kot))
    print('nyitott kötés:', sum(1 for x in kot if x and not x.startswith('#')) - 1)


def igazolas(v, idezo, st, c, sz, a, regi, uj, cella, p, x, idezett, ket):
    """A csere saját igazoló tételei; üres, ha nincs."""
    jel_ = []
    if x and x['dontes'] == 'javitott':
        s_ = re.search(r'S:([0-9a-f]+\.json)', x['tanu'])
        for resz in x['idezet'].split(' | '):
            q = ' '.join(resz[2:].split()) if resz[:2] in ('S:', 'V:') else ' '.join(resz.split())
            if not q or ';;' in q or '::' in q:
                continue
            if resz.startswith('V:'):
                h = re.search(r'V:([^;]+)', x['tanu'])
                if h and idezo.jegyzek.idezet_megvan('TAHOT', h[1].strip(), q):
                    jel_.append('TAHOT::%s::igazol::%s' % (h[1].strip(), q))
            elif s_ and idezo.jegyzek.idezet_megvan('SEFARIA_BDB', s_[1], q):
                jel_.append('SEFARIA_BDB::%s::igazol::%s' % (s_[1], q))
    jel_ += [t for t in ket if t not in jel_]
    if jel_ and hianyzik(jel_, regi, uj, cella) is None:
        return jel_
    ra = D.resz(cella[:p] + regi + cella[p + len(uj):], p, regi, len(regi), v.konyv)[1]
    ua = D.resz(cella, p, uj, len(uj), v.konyv)[1]
    hr = {x_[2:] for x_ in ra if x_.startswith('R:')}
    hu_ = {x_[2:] for x_ in ua if x_.startswith('R:')} - hr
    verz = idezett(c, st, sz, regi, uj, cella, p)
    tamogatott = bool(x and x['dontes'] == 'javitott') or idezo.sef.helyen(st, cella, p, regi, uj) or \
        v.proba(st, verz, regi, uj, cella[max(p - 300, 0):p], cella[p + len(uj):p + len(uj) + 12])['eredmeny'] == 'uj'
    if not tamogatott:
        return jel_
    tet = idezo.tahot_tetelek(st, regi, uj, cella, verz, hu_, hr - hu_)
    for t in ([], tet):
        for n in range(1, len(t) + 1):
            if hianyzik(jel_ + t[:n], regi, uj, cella) is None:
                return jel_ + t[:n]
    sef = idezo.sefaria_tetel(st, regi, uj, cella, hu_)
    if sef:
        return jel_ + [sef]
    for n in range(len(tet) + 1):
        for extra in ([idezo.sefaria_tetel(st, regi, uj, cella, set())] if n == 0 else []):
            if extra and hianyzik(jel_ + [extra], regi, uj, cella) is None:
                return jel_ + [extra]
    return jel_ + tet


def jel_kivetelek(gyoker, kiv):
    """Az 50. szabály névszerinti listája: csak a kapu által ténylegesen jelzett helyek (nem illeszkedő sor sértés),
    mindegyik egy kivételhez kötve. A kapu kódja a mi águnké (eszkozok/bdb_rokon_kieses.py)."""
    sys.path.insert(0, os.path.join(GY, 'eszkozok'))
    import bdb_rokon_kieses as RK
    helyek = []
    for strong, n, t in RK.KK.gondozott_sorok(gyoker):
        for h in RK.en_helyek(t):
            if h[3] in ('arva', 'glossza', 'hamis_jelolt'):
                helyek.append((strong, str(n), 'angol', t, h[0]))
        for m in RK.EN_TAPADT_JELOLT.finditer(t):
            helyek.append((strong, str(n), 'angol', t, m.start()))
    for x in olvas_fajl(os.path.join(gyoker, HU)).split('\n'):
        m_ = x.rstrip('\r').split('\t')
        if m_[0] == 'BDB' and m_[7] != 'elavult':
            for m in RK._hu_arva_helyek(m_[6]):
                helyek.append((m_[1], re.sub(r'^sz(?=\d)', '', m_[3]), 'magyar', m_[6], m.start()))
    indok = {}
    for st, sz, ny, _alak, ok, idez in kiv:
        indok.setdefault((st, sz, ny), (ok, idez))
        indok.setdefault((st, ny), (ok, idez))
    ki, kivul = [], []
    for st, sz, ny, t, poz in helyek:
        alak = t[max(poz - 12, 0):poz + 28]
        ok = indok.get((st, sz, ny)) or (indok.get((st, ny)) if sz == 'teljes' else None)
        if ok:
            ki.append([st, sz, ny, alak, ok[0], ok[1]])
        else:
            kivul.append((st, sz, ny, alak))
    ki_tsv(gyoker, 'jel_kivetelek.tsv', 'Az 50. szabály név szerinti kivételei (F241-KI23.9): jel nélkül álló hely, '
           'ahol a forrásban nincs kiesett szó. Egy sor egy helyet ment. | forras=archivum/bdb_egyreteg/veglegesit.py',
           ['strong', 'szakasz', 'nyelv', 'alak', 'ok', 'idezet'], ki)
    print('50. szabály: jelzett hely', len(helyek), 'kivétellel fedett', len(ki), 'fedetlen', len(kivul), kivul[:8])


def nyers_hely(regi_np, nyers):
    """{azon: a csere helye a nyers cellában}."""
    cellak, ki = collections.defaultdict(list), {}
    for a, r in regi_np.items():
        cellak[(r['tabla'], r['kulcs'])].append(a)
    for l in cellak.values():
        e = 0
        for a in sorted(l, key=lambda a: int(regi_np[a]['pozicio'])):
            ki[a] = int(regi_np[a]['pozicio']) - e
            e += len(regi_np[a]['uj']) - len(regi_np[a]['regi'])
    return ki


def listak(gyoker, A_, regi_np, nyers, veg, sorok, ell, jel, atolv):
    """nyitott_cserek.tsv, jel_kivetelek.tsv, elutasitott_cserek.tsv, az összegző tábla."""
    elo = set()
    for _t, _k, l in A_['vegso']:
        for rs, re_, uj, m in l:
            elo.add(m['azon'])
            elo |= set(m.get('osszevont', []))
    harm_elvetett = {m['azon']: m for _t, _k, l in A_['vegso'] for *_y, m in l if m.get('rejected')}
    kulcs_of_ = lambda r: dict(z.split('=') for z in r['kulcs'].split('|'))
    nyitott, tilt = [], []
    for a, r in sorted(regi_np.items()):
        if a in elo and a not in harm_elvetett:
            continue
        k = kulcs_of_(r)
        nyelv = 'angol' if r['tabla'] == EN else 'magyar'
        sz = k.get('sorszam') or k['jelentes_szam'].replace('sz', '')
        if a in harm_elvetett:
            miert, forras = 'harmadik alak került be helyette', 'atolvasas.tsv %s' % harm_elvetett[a]['ig']
        else:
            miert = A_['ok_miert'][a]
            forras = ('vak minta' if a in A_['rontott'] else 'jel_igen_eset.tsv' if a in A_['kivetel']
                      else 'atolvasas.tsv' if a in atolv else 'ellentmondas.tsv' if a in ell
                      else 'sajat_igazolas_nelkul.tsv' if a in A_['forced'] else 'a döntés (2026-12-23)')
            if miert == 'mai':
                miert = 'nyersen maradt (a szerkesztő döntése, 2026-12-23)'
            if a in ell:
                miert += '; ellentmondó hely, a vers nem az új alakot igazolja'
        jav = A_['javasolt'].get(a)
        mai_alak = r['regi']
        if a in harm_elvetett:
            mai_alak = next(uj for _t, _k, l in A_['vegso'] for _a, _z, uj, m in l if m is harm_elvetett[a])
        nyitott.append([nyelv, k['strong'], sz, mai_alak, r['uj'], r['ok'], miert, a,
                        jav[0] if jav else '', jav[1] if jav else ''])
        tilt.append([r['tabla'], r['kulcs'], MEZO[r['tabla']], r['regi'], r['uj'], miert, forras, a])
    ki_tsv(gyoker, 'nyitott_cserek.tsv', 'Elvetett, nyitott BDB-cserék (F241-KI23.9): a mai alak a nyers, ill. a két '
           'tanúval beírt harmadik alak. | forras=archivum/bdb_egyreteg/veglegesit.py | ts=2026-12-23',
           ['nyelv', 'strong', 'szakasz', 'mai_alak', 'elvetett_alak', 'osztaly', 'ok', 'naplo_azon', 'javasolt_alak',
            'tanu_idezet'], nyitott)
    # ha ugyanaz a csere ugyanabban a cellában máshol jogos (pl. „Hab” → „Psa” egy zsoltárlistában), az elvetett sor a
    # helyet a nyers szöveg következő szavaival együtt nevezi meg
    elok = {(s['tabla'], s['kulcs'], s['mezo'], s['regi'], s['uj']) for s in sorok}
    hely = nyers_hely(regi_np, nyers)
    bovitve = 0
    for x in tilt:
        a = x.pop()
        t = nyers[(x[0], x[1])][x[2]]
        veg_ = hely[a] + len(x[3])
        regi_, uj_ = x[3], x[4]
        while tuple(x[:3]) + (regi_, uj_) in elok and veg_ < len(t):
            m = re.compile(r'\s*\S+').match(t, veg_)
            regi_, uj_, veg_ = regi_ + m[0], uj_ + m[0], m.end()
        if regi_ != x[3]:
            x[3], x[4] = regi_, uj_
            x[5] += ' (a hely a következő szavakkal együtt azonosítva)'
            bovitve += 1
    print('tiltólista: környezettel bővített sor', bovitve)
    ki_tsv(gyoker, 'elutasitott_cserek.tsv', 'Tiltólista (F241-KI23.9): elvetett cserék; egy sem lehet élő naplósor.',
           ['tabla', 'kulcs', 'mezo', 'regi', 'uj', 'ok', 'forras'], tilt)
    tiltott = {tuple(x[:5]) for x in tilt}
    metszet = [s for s in sorok if (s['tabla'], s['kulcs'], s['mezo'], s['regi'], s['uj']) in tiltott]
    print('tiltólista:', len(tilt), 'metszet az élő cserékkel:', len(metszet), [s['azon'] for s in metszet[:8]])

    kiv = []
    for a, ok in sorted(A_['kivetel'].items()):
        r = regi_np[a]
        k = kulcs_of_(r)
        x = jel.get(a, {})
        kiv.append([k['strong'], k['sorszam'], 'angol', r['uj'], ok, x.get('sefaria_idezet', '')])
    for kulcs, a, ok, idez in A_['magyar_ki']:
        k = dict(z.split('=') for z in kulcs.split('|'))
        kiv.append([k['strong'], k['jelentes_szam'].replace('sz', ''), 'magyar', idez, ok,
                    jel.get(a, {}).get('sefaria_idezet', '')])
    ki_tsv(gyoker, 'jel_kivetelek_mind.tsv', 'A „[…]” jel minden kivétele (F241-KI23.9): a jel nem került vissza, a '
           'magyarból kikerült; az 50. szabály mentességi listája a jel_kivetelek.tsv.',
           ['strong', 'szakasz', 'nyelv', 'alak', 'ok', 'idezet'], kiv)
    jel_kivetelek(gyoker, kiv)

    # magyar jel nélkül maradt helyek
    hu_nelkul = []
    for a, x in sorted(jel.items()):
        if a in elo and x['a_magyarban_all_e_jel'] != 'igen':
            hu_nelkul.append([x['strong'], x['szakasz'], a, x['kornyezet']])
    ki_tsv(gyoker, 'jel_magyar_nelkul.tsv', 'Visszaírt angol jelek, amelyeknek a magyarban nincs párja (F241-KI23.9).',
           ['strong', 'szakasz', 'naplo_azon', 'angol_kornyezet'], hu_nelkul)

    # összegző tábla
    st = collections.defaultdict(collections.Counter)

    def oszt(ok, regi, uj):
        o = AT.ok_osztaly(ok_norm(ok))
        return o
    mai_azon = {r['azon'] for r in naplo_sorok(git(KIND, MAPPA + 'naplo.tsv'))}
    for s in sorok:
        ny = 'angol' if s['tabla'] == EN else 'magyar'
        if s['tanuk'].startswith('ATEMELT::kiesesjel'):
            st[('kiesesjel', ny)]['jel kivétel' if s['uj'].count(POT) < s['regi'].count(POT)
                                  else 'marad' if s['azon'] in mai_azon else 'jel visszaírva'] += 1
        else:
            o = oszt(s['ok'], s['regi'], s['uj'])
            st[(o, ny)]['harmadik' if s['indok'].startswith('harmadik alak') else 'marad'] += 1
    for a, r in regi_np.items():
        if a in elo:
            continue
        ny = 'angol' if r['tabla'] == EN else 'magyar'
        if a in A_['kivetel']:
            st[('kiesesjel', ny)]['jel kivétel'] += 1
        else:
            st[(oszt(r['ok'], r['regi'], r['uj']), ny)]['nyers'] += 1
    for kulcs, _a, _ok, _i in A_['magyar_ki']:
        pass
    oszlopok = ('marad', 'nyers', 'harmadik', 'jel visszaírva', 'jel kivétel')
    md = ['## A végleges állapot (2026-12-23)', '',
          'scope=naplo.tsv, nyitott_cserek.tsv, jel_kivetelek.tsv | forras=archivum/bdb_egyreteg/veglegesit.py | '
          'ts=2026-12-23', '',
          '| osztály | nyelv | megmaradt | nyersre | harmadik alakkal javított | jel visszaírva | jel kivétel |',
          '|---|---|---|---|---|---|---|']
    ossz = collections.Counter()
    for (o, ny), c in sorted(st.items()):
        md.append('| %s | %s | %s |' % (o, ny, ' | '.join(str(c[k]) for k in oszlopok)))
        for k in oszlopok:
            ossz[(ny, k)] += c[k]
    for ny in ('angol', 'magyar'):
        md.append('| **összes** | %s | %s |' % (ny, ' | '.join('**%d**' % ossz[(ny, k)] for k in oszlopok)))
    md += ['', 'A magyar „jel kivétel” oszlop a magyarból kivett jelet hordozó naplósorokat számolja. Visszaírt angol '
           'jel magyar pár nélkül: %d (`jel_magyar_nelkul.tsv`). Tiltólista: `elutasitott_cserek.tsv` (%d sor).'
           % (len(hu_nelkul), len(tilt)), '', 'Az alábbi szakaszok a korábbi állapotok mérései.', '']
    with open(os.path.join(GY, MAPPA, 'naplo_osszegzes.md'), encoding='utf-8') as f:
        s_ = f.read()
    s_ = git(KIND, MAPPA + 'naplo_osszegzes.md')
    cim, _, tobbi = s_.partition('\n')
    with open(os.path.join(gyoker, MAPPA, 'naplo_osszegzes.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(cim + '\n\n' + '\n'.join(md) + tobbi)
    print('\n'.join(md[4:]))


if __name__ == '__main__':
    if sys.argv[1] == 'naplo':
        naplo(sys.argv[sys.argv.index('--gyoker') + 1])
    elif sys.argv[1] == 'lista':
        lista()
    elif sys.argv[1] == 'beir':
        beir(sys.argv[sys.argv.index('--gyoker') + 1])
