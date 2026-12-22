#!/usr/bin/env python
"""tanu.py — F241 KI22.9: a két tanúval igazolt BDB-igehelyek és szórendek listája, és a tanúarchívum hash-listája.

Tanúk (D56; „beírás csak két független tanúval, az egyik szerkesztett adat”):
  SEFARIA_BDB  a Sefaria BDB-feldolgozása (gépi szöveg; csak jelez), repón kívül: D:\\pardes_tanu\\bdb\\api (PARDES_TANU_BDB);
  TAHOT        héber Biblia (szerkesztett), igehelyhez: áll-e a szócikk szava a hivatkozott versben (MT → Károli: bdb_vers_jelentes);
  MACULA_HEBER héber Biblia (szerkesztett), szórendhez: a szavak egymás utáni sorrendje a teljes Bibliában, szóhatárral.
Egytanús sor nem javaslat (`beirhato` = `nem`). A tanúmező alakja: `NEV::hely::itelet::idezet`, ` ;; ` jellel (KI23.1).

Alparancsok (a repó gyökeréből):
  python eszkozok/tanu/tanu.py igehely     a 652 angol igehely (és a kiegészítő) → naplok/TANU_meres/igehely.tsv
  python eszkozok/tanu/tanu.py szorend     a `heber_sorrend` / `jelolt_marad` jelöltek → naplok/TANU_meres/szorend.tsv
  python eszkozok/tanu/tanu.py hash        a tanúarchívum sha256-listája → naplok/TANU_ARCHIVUM/hash_helyi.tsv
  python eszkozok/tanu/tanu.py hash-tavoli --ssh biblialex-vps --ut '~/tanu_archivum/pardes_tanu'  → hash_vps.tsv
  python eszkozok/tanu/tanu.py hash-osszevet
Az alap-commit (`--alap`, alapból ALAP) a mért adat: a BDB új alapja. A Sefaria szövege a követett listákba nem kerül
(csak a lenyomata); a betű szerinti idézet: `--idezettel <repón kívüli mappa>`. Adatot nem ír, az archívumból csak olvas.
TSV: split('\\t') / '\\t'.join, csv modul nélkül.
"""
import argparse
import collections
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

D = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(D))
ALAP = 'cd1ebe1f3cc4efb070d1daac1771d1025a323bfc'
CACHE = os.environ.get('PARDES_TANU_BDB', r'D:\pardes_tanu\bdb\api')
ARCHIVUM = r'D:\pardes_tanu'
MERES = os.path.join(REPO, 'naplok', 'TANU_meres')
ARCH_KI = os.path.join(REPO, 'naplok', 'TANU_ARCHIVUM')
LISTA652 = 'naplok/BDB_ANGOL_IGEHELY_MARADEK_2026-12-22.tsv'
JELOLT = 'adat/bdb_forras_jelolt.tsv'
SZAKASZOK = 'adat/bdb_szakaszok.tsv'
KIEGESZITO = os.path.join(D, 'kiegeszito_igehely.tsv')
KIVETELEK = os.path.join(D, 'kivetel_igehely.tsv')

VEGSO = str.maketrans('ךםןףץ', 'כמנפצ')
GERES = '׳'
HEB_FUTAM = re.compile('[\u0591-\u05c2\u05c4-\u05c7\u05d0-\u05ea\u05f3\u05f4 ־]+')
HOSSZU_HEB = re.compile('^[\u0591-\u05c2\u05c4-\u05c7\u05d0-\u05ea\u05f3\u05f4 ־]+$')
LINK_RX = re.compile(r'<a\b[^>]*?data-ref="([^"]+)"[^>]*>(.*?)</a>', re.S)
CIMKE_RX = re.compile(r'<[^>]+>')


# ------------------------------------------------------------------ közös

def vaz(s):
    """Mássalhangzó-váz (NFD, csak betű, végső alak → alap)."""
    return ''.join(c for c in unicodedata.normalize('NFD', s) if 'א' <= c <= 'ת').translate(VEGSO)


def szoveg_git(alap, ut):
    r = subprocess.run(['git', 'show', '%s:%s' % (alap, ut)], cwd=REPO, capture_output=True)
    if r.returncode:
        raise SystemExit('git show %s:%s: %s' % (alap, ut, r.stderr.decode('utf-8', 'replace')))
    return r.stdout.decode('utf-8')


def tsv_szoveg(t):
    fej, ki = None, []
    for s in t.split('\n'):
        s = s.rstrip('\r')
        if not s or s.startswith('#'):
            continue
        m = s.split('\t')
        if fej is None:
            fej = m
            continue
        ki.append(dict(zip(fej, m + [''] * (len(fej) - len(m)))))
    return ki


def tsv_ir(ut, fejlec_megjegyzes, oszlopok, sorok):
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        for m in fejlec_megjegyzes:
            f.write('# %s\n' % m)
        f.write('\t'.join(oszlopok) + '\n')
        for s in sorok:
            ertek = [str(s.get(o, '')) for o in oszlopok]
            assert not any('\t' in v or '\n' in v for v in ertek), ertek
            f.write('\t'.join(ertek) + '\n')


IDEZETTEL = False


def idezet_ki(szoveg):
    """A Sefaria szövege a repóba nem kerül (LICENC.txt 5.): a követett listában csak a lenyomata áll; a betű szerinti
    idézet a `--idezettel` futás repón kívüli kimenetében."""
    return szoveg if IDEZETTEL else idezet_lenyomat(szoveg)


def idezet_lenyomat(szoveg):
    # a sortörést a tanúmező úgyis szóközre cseréli: ugyanarra a szövegre ugyanaz a lenyomat
    return 'sha256:' + hashlib.sha256(re.sub(r'[\t\r\n]+', ' ', szoveg).encode('utf-8')).hexdigest()[:16]


def tanu_tetel(nev, hely, itelet, idezet):
    return '%s::%s::%s::%s' % (nev, hely, itelet, re.sub(r'[\t\r\n]+', ' ', idezet))


def nem_szam(strong):
    return str(int(re.match(r'^H0*(\d+)', strong).group(1)))


# ------------------------------------------------------------------ Sefaria

def _szovegek(x):
    if isinstance(x, dict):
        for v in x.values():
            yield from _szovegek(v)
    elif isinstance(x, list):
        for v in x:
            yield from _szovegek(v)
    elif isinstance(x, str):
        yield x


def sefaria_betolt(cache=CACHE):
    """{Strong-szám: [(fájlnév, [HTML-szöveg])]} a BDB-bejegyzésekből (fájlnév szerint rendezve, determinisztikus)."""
    ki = collections.defaultdict(list)
    for nev in sorted(os.listdir(cache)):
        if not nev.endswith('.json'):
            continue
        try:
            with open(os.path.join(cache, nev), encoding='utf-8') as f:
                adat = json.load(f)
        except ValueError:
            continue
        for e in adat if isinstance(adat, list) else []:
            if e.get('parent_lexicon') not in ('BDB Dictionary', 'BDB Aramaic Dictionary'):
                continue
            html = list(_szovegek(e.get('content')))
            for n in e.get('strong_numbers') or []:
                ki[str(n)].append((nev, html))
    return dict(ki)


CV_RX = re.compile(r'(\d+):(\d+)')


def sefaria_linkek(bejegyzesek, ref_versek):
    """[[link, …] szócikkenként]: link = (fájlnév, versek, adat-c:v, látható c:v | None, idézet), a szövegbeli sorrendben."""
    ki = []
    for nev, htmlek in bejegyzesek:
        lista = []
        for h in htmlek:
            for m in LINK_RX.finditer(h):
                versek = ref_versek(m.group(1))
                if not versek:
                    continue
                latszik = CIMKE_RX.sub('', m.group(2)).strip()
                cv = CV_RX.search(latszik)
                idezet = latszik
                if len(idezet) < 4:
                    # a puszta versszám nem idézet: a látható előzményével együtt
                    idezet = (CIMKE_RX.sub('', h[:m.start()])[-16:] + idezet).strip()
                t = _vers_bont(versek[0])
                lista.append((nev, versek, (t[1], t[2]), (int(cv.group(1)), int(cv.group(2))) if cv else None, idezet))
        ki.append(lista)
    return ki


def _illik_cv(cv, link):
    return cv in (link[2], link[3])


def _ponton(mi, i, linkek, j):
    """A `linkek[j]` ugyanazon a ponton áll-e, mint a mi `mi[i]` hivatkozásunk: mindkét oldali szomszéd egyezik (egy
    többlet-link megengedett); szélső helyen a meglévő oldal két szomszédja."""
    def oldal(d, k):
        return any(0 <= j + d * x < len(linkek) and _illik_cv(mi[i + d * k], linkek[j + d * x]) for x in (k, k + 1))
    bal, jobb = i - 1 >= 0, i + 1 < len(mi)
    if bal and jobb:
        return oldal(-1, 1) and oldal(1, 1)
    if not bal and not jobb:
        return len(linkek) == 1
    d = -1 if bal else 1
    return oldal(d, 1) and (not 0 <= i + 2 * d < len(mi) or oldal(d, 2))


def _konyv(vers):
    return vers.rsplit(' ', 1)[0]


def sefaria_a_ponton(mi, celok, szocikkek, uj, regi):
    """→ (ítélet, link | None, előfordulás). `mi`: a mi szócikkünk hivatkozásainak (fejezet, vers) sora; `celok`: a régi
    helyet viselő hivatkozások indexei benne. Minden cél külön ítéletet kap (a többi lehet jogos másik idézet): igazol: a
    Sefaria ugyanazon a ponton az új helyet idézi; cafol: a régit; mas: harmadikat; nem_dont: a pont nem azonosítható vagy
    nem egyértelmű. Egy cél `igazol` → a sor igazolt, az előfordulás `k/n`; több igazolt célnál `k,l/n`."""
    u, r = _vers_bont(uj), _vers_bont(regi)
    if not u or not r:
        return 'nem_dont', None, ''
    celonkent = []
    for i in celok:
        itelet = {}
        for linkek in szocikkek:
            for j, link in enumerate(linkek):
                if not _ponton(mi, i, linkek, j):
                    continue
                uj_itt = uj in link[1] and link[3] in (None, (u[1], u[2]))
                regi_itt = (r[1], r[2]) in (link[2], link[3]) and _konyv(link[1][0]) == r[0]
                fajta = 'igazol' if uj_itt and not regi_itt else 'cafol' if regi_itt and not uj_itt else 'mas'
                itelet.setdefault(fajta, link)
        celonkent.append(next(iter(itelet.items())) if len(itelet) == 1 else ('nem_dont', None))
    igazolt = [k for k, (f, _l) in enumerate(celonkent) if f == 'igazol']
    if igazolt:
        return 'igazol', celonkent[igazolt[0]][1], '%s/%d' % (','.join(str(k + 1) for k in igazolt), len(celok))
    fajtak = {f for f, _l in celonkent}
    if len(fajtak) != 1:
        return 'nem_dont', None, ''
    return celonkent[0][0], celonkent[0][1], ''


def sefaria_futamok(bejegyzesek):
    """[(fájlnév, [(váz, eredeti szó, kezdet, vég, futam)])] — egybefüggő héber futamok; a ׃ és ׀ határ."""
    ki = []
    for nev, htmlek in bejegyzesek:
        for h in htmlek:
            t = unicodedata.normalize('NFD', CIMKE_RX.sub('', h))
            for darab in re.split('[׃׀]', t):
                for m in HEB_FUTAM.finditer(darab):
                    futam = m.group(0)
                    szavak = [(vaz(w.group(0)), w.group(0), w.start(), w.end(), futam)
                              for w in re.finditer('[^ ־]+', futam) if vaz(w.group(0))]
                    if szavak:
                        ki.append((nev, szavak))
    return ki


# ------------------------------------------------------------------ igehely

def igehely_itel(sef, biblia_uj, biblia_regi):
    """Tiszta ítéletfüggvény → (biblia, osztaly). `sef`: a Sefaria ítélete a javítandó ponton."""
    bib = 'igazol' if biblia_uj and not biblia_regi else 'cafol' if biblia_regi and not biblia_uj else 'nem_dont'
    if sef == 'igazol' and bib == 'igazol':
        osz = 'ket_tanu'
    elif sef == 'cafol' and bib == 'igazol':
        osz = 'ellentmondo'
    elif sef == 'cafol':
        osz = 'gyanus_magyar'
    elif sef == 'mas':
        osz = 'mas_helyet_idez'
    else:
        osz = 'vegyes'
    return bib, osz


def _vers_bont(s):
    m = re.match(r'^(\S+) (\d+):(\d+)$', s.strip())
    return (m.group(1), int(m.group(2)), int(m.group(3))) if m else None


class Biblia:
    """TAHOT (a `bdb_vers_jelentes` MT → Károli átkulcsolásával) az igehelyekhez."""

    def __init__(self):
        sys.path.insert(0, os.path.join(REPO, 'eszkozok'))
        sys.path.insert(0, os.path.join(REPO, 'eszkozok', 'olvaso_szerver'))
        import bdb_szelet as B
        import bdb_vers_jelentes as V
        import bdb_sefaria_tanu as ST
        self.V, self.B, self.ref_versek = V, B, ST.ref_versek
        self.K = B._konyvtabla()
        _en, _lem, _bid, vm_k, vm_mt, elv, tahot, f85 = V.betolt()
        self.versek, _, self.mt2k = self.K.macula_betolt()
        self.vm_k, self.vm_mt, self.elv, self.tahot, self.f85 = vm_k, vm_mt, elv, tahot, f85
        self.alakok = collections.defaultdict(list)
        for d in V.tsv_sorok(V.TAHOT):
            m = re.match(r'^H0*(\d+)', d.get('Strong-szám', ''))
            if m:
                self.alakok[(d['Igehely'], int(m.group(1)))].append(d['Ragozott alak'])

    def hivatkozas_sor(self, szakaszok):
        """[(sorszam, (fejezet, vers), könyv)] a szócikk szakaszaiból, sorrendben (az örökölt könyvvel)."""
        return [(n, (h['c'], h['v']), h['konyv']) for n, sz in szakaszok for h in self.B.hivatkozasok(sz)]

    def karoli_kulcs(self, hely):
        """A magyar MT-vers Károli-kulcsa (a tanúk kulcsa), vagy None."""
        t = _vers_bont(hely)
        if not t or t[2] not in self.versek.get(t[0], {}).get(t[1], ()):
            return None
        konyv, c, v = t
        mt, kar, _vm, _k = self.V.mt_karoli(self.K, self.versek, self.mt2k, self.vm_k, self.vm_mt, self.elv, konyv, c, v)
        return self.f85.get(mt) or self.V.EZS3.get(mt) or kar or '%s %d:%d' % (self.V.KAROLI_KONYV.get(konyv, konyv), c, v)

    def vers(self, strong, hely):
        """(van-e a Strong a versben, Károli-kulcs, idézet). Nem létező vagy nem olvasható vers: (False, '', '')."""
        t = _vers_bont(hely)
        if not t:
            return False, '', ''
        konyv, c, v = t
        if v not in self.versek.get(konyv, {}).get(c, ()):
            return False, '', ''
        kulcs = self.karoli_kulcs(hely)
        alakok = self.alakok.get((kulcs, int(nem_szam(strong))))
        if alakok:
            return True, kulcs, alakok[0]
        return False, kulcs, ''


def igehely_bemenet(alap):
    sorok = []
    for s in tsv_szoveg(szoveg_git(alap, LISTA652)):
        sorok.append({'forras': 'lista652', 'strong': s['strong'], 'sorszam': s['sorszam'], 'angol_alak': s['angol_alak'],
                      'regi': s['magyar_volt'], 'uj': s['magyar_most']})
    with open(KIEGESZITO, encoding='utf-8', newline='') as f:
        for s in tsv_szoveg(f.read()):
            sorok.append({'forras': 'kiegeszito', 'strong': s['strong'], 'sorszam': s['sorszam'],
                          'angol_alak': s['angol_alak'], 'regi': s['regi'], 'uj': s['uj']})
    return sorok


def szakaszok_betolt(alap):
    ki = collections.defaultdict(list)
    for s in tsv_szoveg(szoveg_git(alap, SZAKASZOK)):
        ki[s['strong']].append((s['sorszam'], s['szoveg']))
    return ki


def kivetelek_betolt():
    """{(strong, régi hely)}: gépi egyezés ellenére nem beírható, indokkal (kivetel_igehely.tsv)."""
    with open(KIVETELEK, encoding='utf-8', newline='') as f:
        return {(s['strong'], s['regi']) for s in tsv_szoveg(f.read())}


def igehely(alap, cache=CACHE, bib=None, sef=None, bemenet=None, szakaszok=None):
    bib = bib or Biblia()
    sef = sef if sef is not None else sefaria_betolt(cache)
    szakaszok = szakaszok or szakaszok_betolt(alap)
    kivetelek = kivetelek_betolt()
    ki = []
    for s in bemenet or igehely_bemenet(alap):
        st = s['strong']
        mi_sor = bib.hivatkozas_sor(szakaszok.get(st, []))
        mi = [cv for _n, cv, _k in mi_sor]
        r = _vers_bont(s['regi'])
        # a lista `sorszam`-a nem mindig a szakasztábláé: ha ott nincs a hely, a szócikk többi szakaszában keresünk
        # csak az a hivatkozás cél, amelyik ma a régi könyvben oldódik fel (az azonos c:v más könyvben jogos idézet)
        mind = [i for i, (_n, cv, k) in enumerate(mi_sor) if r and cv == (r[1], r[2]) and k in (r[0], None)]
        celok = [i for i in mind if mi_sor[i][0] == s['sorszam']] or mind
        sv, link, elofordulas = sefaria_a_ponton(mi, celok, sefaria_linkek(sef.get(nem_szam(st), []), bib.ref_versek), s['uj'], s['regi'])
        bu, ku, au = bib.vers(st, s['uj'])
        br, kr, ar = bib.vers(st, s['regi'])
        bv, osz = igehely_itel(sv, bu, br)
        if (st, s['regi']) in kivetelek:
            osz = 'kivetel'
        if link:
            tanuk = [tanu_tetel('SEFARIA_BDB', link[0], 'nem_dont' if sv == 'mas' else sv, idezet_ki(link[4]))]
        else:
            tanuk = [tanu_tetel('SEFARIA_BDB', '-', 'nem_dont', '-')]
        if bv == 'igazol':
            tanuk.append(tanu_tetel('TAHOT', ku, 'igazol', au))
        elif bv == 'cafol':
            tanuk.append(tanu_tetel('TAHOT', kr, 'cafol', ar))
        else:
            tanuk.append(tanu_tetel('TAHOT', ku or '-', 'nem_dont', '-'))
        ki.append(dict(s, sefaria=sv, biblia=bv, elofordulas=elofordulas, osztaly=osz, beirhato='igen' if osz == 'ket_tanu' else 'nem',
                       tanuk=' ;; '.join(tanuk),
                       proveniencia='scope=%s | forras=eszkozok/tanu/tanu.py igehely (alap=%s) | ts=%s' % (st, alap[:9], TS)))
    return ki


IGEHELY_OSZLOPOK = ['forras', 'strong', 'sorszam', 'angol_alak', 'regi', 'uj', 'elofordulas', 'sefaria', 'biblia', 'osztaly', 'beirhato',
                    'tanuk', 'proveniencia']


# ------------------------------------------------------------------ szórend

KIHAGYAS = '֗֗֗'
SZELSO = '.,;:׃ '


def jelolt_szavak(alak):
    """[(váz, eredeti, rövidítés?)], vagy None, ha a futam belsejében írásjel/sziglum áll. A szavak bájtra eredetiek."""
    a = alak.strip().rstrip(SZELSO)
    if not HOSSZU_HEB.match(a) or '׃' in a or '׀' in a:
        return None
    return [(vaz(w), w, GERES in w) for w in re.split('[ ־]+', a) if vaz(w)]


def rendek(szavak, futamok):
    """A tanú egybefüggő ablakai, amelyek szókészlete egyezik: {váz-rend: (fájlnév, idézet)}."""
    cel = sorted(s[0] for s in szavak)
    n = len(cel)
    ki = {}
    for nev, f in futamok:
        for i in range(len(f) - n + 1):
            ablak = f[i:i + n]
            if sorted(w[0] for w in ablak) == cel:
                # az idézet a tanú betű szerinti részlete (a maqqéf is), hogy gépileg visszakereshető legyen
                ki.setdefault(tuple(w[0] for w in ablak), (nev, ablak[0][4][ablak[0][2]:ablak[-1][3]]))
    return ki


def atrendez(mai_alak, rend, tanu_szavak):
    """→ (új alak, akadály). Az eredeti szavak a tanú rendjében. Kötőjel csak ott marad, ahol a mai pár egymás mellett
    marad; a rövidítésjel a tanú szavának végén álló jelet követi. Akadály: `kotojel` (a mai kötés elveszne),
    `rovidites_jel` (a jelek száma eltér, vagy nincs hova tenni)."""
    a = mai_alak.strip()
    torzs = a.rstrip(SZELSO)
    veg = a[len(torzs):]
    darabok = re.split('([ ־]+)', torzs)
    szavak, kotott = [], []
    for k in range(0, len(darabok), 2):
        if vaz(darabok[k]):
            if szavak:
                kotott.append('־' in darabok[k - 1])
            szavak.append(darabok[k])
    sorban = collections.defaultdict(collections.deque)
    for i, w in enumerate(szavak):
        sorban[vaz(w)].append(i)
    index = [sorban[v].popleft() for v in rend]
    akadaly = ''
    ki = [szavak[i] for i in index]
    if sum(w.count(GERES) for w in ki) != sum(w.count(GERES) for w in tanu_szavak):
        akadaly = 'rovidites_jel'
    else:
        for n, w in enumerate(ki):
            jel = tanu_szavak[n].count(GERES)
            if w.count(GERES) != jel or (jel and not w.endswith(GERES)):
                if jel and not tanu_szavak[n].endswith(GERES):
                    akadaly = 'rovidites_jel'
                    break
                ki[n] = w.replace(GERES, '') + GERES * jel
    if sum(kotott) != sum(kotott[i] for n, i in enumerate(index[:-1]) if index[n + 1] == i + 1):
        akadaly = akadaly or 'kotojel'
    uj = ki[0]
    for n in range(1, len(ki)):
        i = index[n - 1]
        uj += ('־' if index[n] == i + 1 and kotott[i] else ' ') + ki[n]
    return uj + veg, akadaly


PREFIXUM = {'', 'ו', 'ה', 'ב', 'כ', 'ל', vaz('מ'), 'ש'}


class Sorrend:
    """MACULA_HEBER: a szavak sorrendje a Bibliában, szóhatárral (egy szó = azonos `ref`; a prefixum leválasztva is illik)."""

    def __init__(self, sorok=None):
        self.versek = collections.OrderedDict()
        if sorok is None:
            sorok = self._olvas()
        utolso = None
        for ref, karoli, szo in sorok:
            szavak = self.versek.setdefault(karoli, [])
            if ref != utolso:
                szavak.append([])
                utolso = ref
            szavak[-1].append(szo)
        # `False`: a szó és a prefixum nélküli alakja (a tanú rendjéhez); `True`: a toldalék nélküli is (a mai rend cáfolatához:
        # a hiánya csak így bizonyít)
        self.alak = {False: {}, True: {}}
        self.index = {False: collections.defaultdict(set), True: collections.defaultdict(set)}
        for k, szavak in self.versek.items():
            for i, morf in enumerate(szavak):
                n = len(morf)
                szoros = {vaz(''.join(morf[j:])) for j in range(n)
                          if all(vaz(m) in PREFIXUM for m in morf[:j])} - {''}
                laza = {vaz(''.join(morf[j:m])) for j in range(n) for m in range(j + 1, n + 1)} - {''}
                for tag, formak in ((False, szoros), (True, laza)):
                    self.alak[tag][(k, i)] = formak
                    for f in formak:
                        self.index[tag][f].add((k, i))
        self.cache = {}

    @staticmethod
    def _olvas():
        kmap = os.path.join(REPO, 'konkordancia')
        for nev in sorted(os.listdir(kmap)):
            if not (nev.startswith('Macula_heber_') and nev.endswith('.tsv')):
                continue
            with open(os.path.join(kmap, nev), encoding='utf-8', newline='') as f:
                for d in tsv_szoveg(f.read()):
                    if d['karoli']:
                        yield d['ref'], d['karoli'], d['szo']

    def _illik(self, poz, v, rov, tag):
        formak = self.alak[tag].get(poz, ())
        return any(f.startswith(v) for f in formak) if rov else v in formak

    def talal(self, szavak, rend=None, tag=False):
        """Az első (vers, idézet), ahol a szavak ebben a rendben egymás után állnak; None, ha sehol. `tag`: a toldalék is
        leválasztható."""
        rov = {s[0]: s[2] for s in szavak}
        sor = rend or tuple(s[0] for s in szavak)
        kulcs = (tag, sor, tuple(sorted(k for k, r in rov.items() if r)))
        if kulcs in self.cache:
            return self.cache[kulcs]
        horgony = next((i for i, v in enumerate(sor) if not rov[v]), None)
        talalat = None
        if horgony is not None:
            for k, i in sorted(self.index[tag].get(sor[horgony], ())):
                kezd = i - horgony
                if kezd < 0:
                    continue
                if all(self._illik((k, kezd + j), v, rov[v], tag) for j, v in enumerate(sor)):
                    idezet = ''.join(''.join(self.versek[k][kezd + j]) for j in range(len(sor)))
                    talalat = (k, idezet)
                    break
        self.cache[kulcs] = talalat
        return talalat

    def versekben(self, szavak, rend, versek):
        """Az első (vers, idézet) a megadott versek közül, ahol a szavak ebben a rendben állnak; különben None."""
        rov = {s[0]: s[2] for s in szavak}
        for k in sorted(versek):
            sz = self.versek.get(k, [])
            for i in range(len(sz) - len(rend) + 1):
                if all(self._illik((k, i + j), v, rov[v], False) for j, v in enumerate(rend)):
                    return k, ''.join(''.join(sz[i + j]) for j in range(len(rend)))
        return None


def szorend_itel(mai_rend, tanu_rendek, biblia_mai, biblia_tanu, teljes_szavak=2, biblia_mai_laza=None):
    """→ (osztaly, biblia). `tanu_rendek`: a tanúban talált rendek; `biblia_*`: talált-e a Bibliában. Egyetlen teljes
    (nem rövidített) szó mellett a Biblia nem dönt: a rövidítés kezdőbetűre illik, ez nem igazolás."""
    if not tanu_rendek:
        return 'nincs_benne', 'nem_dont'
    if mai_rend in tanu_rendek:
        return ('mai_jo' if len(tanu_rendek) == 1 else 'kettos'), 'nem_dont'
    if len(tanu_rendek) > 1:
        return 'tobb_mas_rend', 'nem_dont'
    laza = biblia_mai if biblia_mai_laza is None else biblia_mai_laza
    bib = 'igazol' if biblia_tanu and not laza else 'cafol' if biblia_mai and not biblia_tanu else 'nem_dont'
    if bib == 'igazol' and teljes_szavak < 2:
        bib = 'nem_dont'
    return 'mas_rend', bib


def szorend(alap, cache=CACHE, sef=None, sorrend=None, jeloltek=None, bib=None):
    sef = sef if sef is not None else sefaria_betolt(cache)
    sorrend = sorrend or Sorrend()
    bib_o = bib or Biblia()
    idezett = {}
    if jeloltek is None:
        jeloltek = [s for s in tsv_szoveg(szoveg_git(alap, JELOLT))
                    if s['hiba'] == 'heber_sorrend' and s['allapot'] == 'jelolt_marad']
    futam_cache = {}
    szaml = collections.Counter()
    ki = []
    for s in jeloltek:
        st = s['strong']
        if KIHAGYAS in s['forras_alak']:
            szaml['kihagyas'] += 1
            continue
        szavak = jelolt_szavak(s['forras_alak'])
        if szavak is None:
            szaml['irasjel'] += 1
            continue
        teljes = [x for x in szavak if not x[2]]
        if len(szavak) < 2 or not teljes:
            szaml['nem_merheto'] += 1
            continue
        num = nem_szam(st)
        if not sef.get(num):
            szaml['nincs_szocikk'] += 1
            continue
        if num not in futam_cache:
            futam_cache[num] = sefaria_futamok(sef[num])
        tr = rendek(szavak, futam_cache[num])
        mai = tuple(x[0] for x in szavak)
        osz, _ = szorend_itel(mai, tr, False, False)
        if osz != 'mas_rend':
            szaml[osz] += 1
            continue
        rend = next(iter(tr))
        bm = sorrend.talal(szavak)
        bml = sorrend.talal(szavak, tag=True)
        bt = sorrend.talal(szavak, rend)
        osz, bib = szorend_itel(mai, tr, bm, bt, len(teljes), bml)
        szaml[osz] += 1
        szaml['biblia_' + bib] += 1
        nev, idezet = tr[rend]
        if num not in idezett:
            refs = {v for linkek in sefaria_linkek(sef[num], bib_o.ref_versek) for link in linkek for v in link[1]}
            idezett[num] = {k for k in map(bib_o.karoli_kulcs, refs) if k}
        sajat = sorrend.versekben(szavak, rend, idezett[num]) if bt else None
        bt = sajat or bt
        uj, akadaly = atrendez(s['forras_alak'], rend, [w for w in re.split('[ ־]+', idezet) if vaz(w)])
        if bib != 'igazol':
            akadaly = ''
        elif not sajat:
            akadaly = 'nem_idezett'
        if akadaly:
            szaml['akadaly_' + akadaly] += 1
        tanuk = [tanu_tetel('SEFARIA_BDB', nev, 'igazol', idezet_ki(idezet))]
        if bib == 'igazol':
            tanuk.append(tanu_tetel('MACULA_HEBER', bt[0], 'igazol', bt[1]))
        elif bib == 'cafol':
            tanuk.append(tanu_tetel('MACULA_HEBER', bm[0], 'cafol', bm[1]))
        else:
            tanuk.append(tanu_tetel('MACULA_HEBER', '-', 'nem_dont', '-'))
        ki.append({'strong': st, 'sorszam': s['sorszam'], 'bdb_id': s['bdb_id'], 'szo_sorszam': s['szo_sorszam'],
                   'elofordulas': s['elofordulas'], 'mai_alak': s['forras_alak'], 'tanu_alak': uj, 'biblia': bib,
                   'biblia_idezett': 'igen' if bib == 'igazol' and sajat else 'nem' if bib == 'igazol' else '-',
                   'akadaly': akadaly, 'beirhato': 'igen' if bib == 'igazol' and not akadaly else 'nem', 'tanuk': ' ;; '.join(tanuk),
                   'proveniencia': 'scope=%s | forras=eszkozok/tanu/tanu.py szorend (alap=%s) | ts=%s' % (st, alap[:9], TS)})
    return ki, szaml


SZOREND_OSZLOPOK = ['strong', 'sorszam', 'bdb_id', 'szo_sorszam', 'elofordulas', 'mai_alak', 'tanu_alak', 'biblia', 'biblia_idezett',
                    'akadaly', 'beirhato',
                    'tanuk', 'proveniencia']


# ------------------------------------------------------------------ archívum

def hash_helyi(gyoker):
    sorok = []
    for alap, _mappak, fajlok in os.walk(gyoker):
        for nev in fajlok:
            ut = os.path.join(alap, nev)
            h = hashlib.sha256()
            meret = 0
            with open(ut, 'rb') as f:
                for darab in iter(lambda: f.read(1 << 20), b''):
                    h.update(darab)
                    meret += len(darab)
            sorok.append((os.path.relpath(ut, gyoker).replace(os.sep, '/'), meret, h.hexdigest()))
    return sorted(sorok)


def hash_tavoli(host, ut):
    """A távoli mappa (rel. út, méret, sha256) listája; csak olvas."""
    parancs = "cd %s && find . -type f -printf '%%s %%P\\0' && printf '\\1' && find . -type f -print0 | xargs -0 sha256sum" % ut
    r = subprocess.run(['ssh', '-o', 'BatchMode=yes', host, parancs], capture_output=True)
    if r.returncode:
        raise SystemExit('ssh: ' + r.stderr.decode('utf-8', 'replace'))
    meretek_r, hash_r = r.stdout.split(b'\x01', 1)
    meretek = {}
    for t in meretek_r.decode('utf-8').split('\0'):
        if t:
            m, rel = t.split(' ', 1)
            meretek[rel] = int(m)
    sorok = []
    for s in hash_r.decode('utf-8').split('\n'):
        if s:
            h, rel = s.lstrip('\\').split('  ', 1)
            rel = rel[2:] if rel.startswith('./') else rel
            sorok.append((rel, meretek[rel], h.lstrip('\\')))
    return sorted(sorok)


def hash_ir(ut, sorok, hol):
    tsv_ir(ut, ['F241 KI22.9 — a tanúarchívum sha256-listája (%s); tartalom a repóba nem kerül (D:\\pardes_tanu\\bdb\\LICENC.txt).' % hol,
                'scope=pardes_tanu | forras=eszkozok/tanu/tanu.py hash | ts=%s' % TS],
           ['ut', 'meret', 'sha256'], [{'ut': u, 'meret': m, 'sha256': h} for u, m, h in sorok])


def hash_olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return {s['ut']: (s['meret'], s['sha256']) for s in tsv_szoveg(f.read())}


def hash_kulonbseg(a, b):
    """(hiányzik b-ben, csak b-ben, eltérő) rendezett listák."""
    return sorted(set(a) - set(b)), sorted(set(b) - set(a)), sorted(k for k in set(a) & set(b) if a[k] != b[k])


# ------------------------------------------------------------------ main

TS = '2026-12-22'


def main(argv=None):
    global TS
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('parancs', choices=['igehely', 'szorend', 'hash', 'hash-tavoli', 'hash-osszevet'])
    p.add_argument('--alap', default=ALAP)
    p.add_argument('--ts', default=TS)
    p.add_argument('--idezettel', metavar='MAPPA', help='betű szerinti Sefaria-idézetekkel, repón KÍVÜLI mappába')
    p.add_argument('--gyoker', default=ARCHIVUM)
    p.add_argument('--ssh', default='biblialex-vps')
    p.add_argument('--ut', default='~/tanu_archivum/pardes_tanu')
    a = p.parse_args(argv)
    TS = a.ts
    global IDEZETTEL
    meres = MERES
    if a.idezettel:
        meres = os.path.abspath(a.idezettel)
        if meres.startswith(REPO + os.sep) or meres == REPO:
            raise SystemExit('--idezettel: a Sefaria-szöveg a repóba nem írható')
        IDEZETTEL = True
    if a.parancs == 'igehely':
        sorok = igehely(a.alap)
        tsv_ir(os.path.join(meres, 'igehely.tsv'),
               ['F241 KI22.9 — kéttanús BDB-igehely-lista. Beírható csak a `beirhato=igen` sor; fogyasztó (KI23.5) nem írhat mást.'],
               IGEHELY_OSZLOPOK, sorok)
        for forras in ('lista652', 'kiegeszito'):
            r = [s for s in sorok if s['forras'] == forras]
            print(forras, len(r), dict(collections.Counter(s['osztaly'] for s in r)),
                  'sefaria/biblia', dict(collections.Counter((s['sefaria'], s['biblia']) for s in r)))
    elif a.parancs == 'szorend':
        sorok, szaml = szorend(a.alap)
        tsv_ir(os.path.join(meres, 'szorend.tsv'),
               ['F241 KI22.9 — kéttanús BDB-szórend-lista (a Sefaria más rendet ad). Beírható csak a `beirhato=igen` sor.',
                'A többi osztály darabszáma: ' + ', '.join('%s=%d' % kv for kv in sorted(szaml.items()))],
               SZOREND_OSZLOPOK, sorok)
        print('mas_rend sorok:', len(sorok), 'beirhato:', sum(s['beirhato'] == 'igen' for s in sorok))
        print(dict(sorted(szaml.items())))
    elif a.parancs == 'hash':
        sorok = hash_helyi(a.gyoker)
        hash_ir(os.path.join(ARCH_KI, 'hash_helyi.tsv'), sorok, 'helyi gép: ' + a.gyoker)
        print(len(sorok), 'fájl', sum(s[1] for s in sorok), 'bájt')
    elif a.parancs == 'hash-tavoli':
        sorok = hash_tavoli(a.ssh, a.ut)
        hash_ir(os.path.join(ARCH_KI, 'hash_vps.tsv'), sorok, 'második gép: %s:%s' % (a.ssh, a.ut))
        print(len(sorok), 'fájl', sum(s[1] for s in sorok), 'bájt')
    else:
        x = hash_olvas(os.path.join(ARCH_KI, 'hash_helyi.tsv'))
        y = hash_olvas(os.path.join(ARCH_KI, 'hash_vps.tsv'))
        hianyzik, tobblet, elter = hash_kulonbseg(x, y)
        print('helyi %d, második gép %d; hiányzik %d, többlet %d, eltérő %d' % (len(x), len(y), len(hianyzik), len(tobblet), len(elter)))
        for nev, lista in (('hiányzik', hianyzik), ('többlet', tobblet), ('eltérő', elter)):
            for k in lista[:20]:
                print(' ', nev, k)
        return 1 if hianyzik or tobblet or elter or not x else 0
    return 0


if __name__ == '__main__':
    sys.exit(main())
