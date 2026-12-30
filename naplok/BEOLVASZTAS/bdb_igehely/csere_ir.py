"""csere_ir.py — a KI23.5 beadható csere-listája a `valtozas.tsv`-ből (F241; adattáblát nem ír).

  python naplok/BEOLVASZTAS/bdb_igehely/csere_ir.py        (előtte: valtozas.py)

Kimenet:
  csere/ki23_5.tsv          a beolvasztó Csere-TSV-je. EGY fájl: egy cella cseréi egymásra épülnek (a `k/n` a köztes szövegre
                            szól, hátulról előre), és ugyanabban a cellában szórend, igehely, betű és kötés is állhat; külön
                            fájlokra bontva a `k/n` a fájlok sorrendjétől függne.
  csere/kimaradt.tsv        ami a `valtozas.tsv`-ben áll, de a listába nem került, név szerint, okkal (nem találunk ki ítéletet)
  mert_szorend.tsv, mert_betu.tsv, mert_igehely.tsv   a mért tanúk soronkénti eredménytáblái (rövid bizonyító idézettel, D92)
  MERES.md                  a mért módszerek számpárjai (a `*_meres.tsv` és a `vak/eredmeny.tsv` mai értékeiből)
  egyenkent_atnezett.tsv    az 50 alatti vak mintát kiváltó, egyenként átnézett sorok zárt listája (D86, D96, D95)

Tanúidézet: a Sefaria-idézet a fájl címke nélküli szövegének szó szerinti, rövid részlete (a kapu keresési alakjában); a
Macula-idézet a vers `szo` alakjai. Mindkettőt a beolvasztó `idezet_megvan` függvénye itt is visszakeresi. A régi alak
próbáját (`regi_proba`) a beolvasztó `regi_proba_baj` függvénye itt is lefuttatja: ami fennakad, a `kimaradt.tsv`-be megy."""
import collections
import difflib
import functools
import glob
import hashlib
import importlib.util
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

from kozos import (ITT, REPO, SEF_MAPPA, TS, betu, fajl_hash, helyek, ir, itt, macula, magyar, pv, sha1, st, strongok,
                   szakaszok, tsv, vaz)
sys.path.insert(0, ITT)
sys.path.insert(1, os.path.join(REPO, 'eszkozok', 'beolvaszto'))
import beolvaszt as BO  # noqa: E402
import csonk  # noqa: E402
import igehely as IG  # noqa: E402
import magyar_par as MP  # noqa: E402
import valtozas as V  # noqa: E402
from szorend import elemek, formak, illik, lap  # noqa: E402
import szorend as SZ  # noqa: E402

LISTA = 'naplok/BEOLVASZTAS/bdb_igehely'
CSERE_FEJ = ['tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia', 'regi_proba', 'cella_hash']
JEGYZEK = BO.Jegyzek.betolt(REPO)
# a kapu foltjainak alapja (a mi águnk + a KI23.18 kódága); a `belso_fejek` követését ennek a `fej_kovetes`-e adja
ALAP_GYOKER = os.environ.get('KI235_ALAP') or os.path.join(os.path.expanduser('~/.pardes/ki23_5'), 'proba9', 'alap')
_sp = importlib.util.spec_from_file_location('atemelt_alap', os.path.join(ALAP_GYOKER, 'eszkozok', 'beolvaszto', 'atemelt.py'))
ATEMELT_ALAP = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(ATEMELT_ALAP)


# ---------------------------------------------------------------- mérés
def meres_tabla(nev):
    return {d['meres']: (int(d['helyes']), int(d['osszes'])) for d in itt(nev)}


def meresek():
    """{módszer: dict(hibafajta, ut, idezet, szkript, kuszob, teljes, fajta, vak, forras)}; minden szám fájlból."""
    sz, be = meres_tabla('szorend_meres.tsv'), meres_tabla('betu_meres.tsv')
    vak = {d['csoport']: (int(d['jó']), int(d['minta'])) for d in itt('vak/eredmeny.tsv')}

    def osszeg(*p):
        return tuple(map(sum, zip(*p)))
    ig = osszeg(vak['IG44'], vak['IG44U'])
    ki = collections.OrderedDict()

    def m(nev, hibafajta, ut, idezet, szkript, kuszob, teljes, fajta, vakm, forras):
        ki[nev] = dict(hibafajta=hibafajta, ut=ut, idezet=idezet, szkript=szkript, kuszob=kuszob, teljes=teljes, fajta=fajta,
                       vak=vakm, forras=forras)
    m('SEFARIA_BDB_SZOREND', 'szorend', 'mert_szorend.tsv', 'sefaria_idezet', 'szorend.py', '98',
      sz['Sefaria, minden sor'], sz['Sefaria, az írandó fajta (írásjel, zárójel, szigla nélkül)'], vak['2. kör: SZS-javasolt'],
      'szorend_meres.tsv: „Sefaria, minden sor” (teljes), „Sefaria, az írandó fajta” (fajta); vak/eredmeny.tsv: „2. kör: SZS-javasolt”')
    m('BDB_VERS_SZOREND', 'szorend', 'mert_szorend.tsv', 'vers_idezet', 'szorend.py', '-',
      sz['idézett vers, az írandó fajta'], sz['idézett vers, az írandó fajta'], vak['2. kör: SZV'],
      'szorend_meres.tsv: „idézett vers, az írandó fajta”; vak/eredmeny.tsv: „2. kör: SZV”')
    s = osszeg(be['pe_mem, Sefaria'], be['res_dalet, Sefaria'])
    m('SEFARIA_BDB_BETU', 'betucsere', 'mert_betu.tsv', 'sefaria_idezet', 'betu.py', '98', s, s, vak['BT-BTS'],
      'betu_meres.tsv: „pe_mem, Sefaria” + „res_dalet, Sefaria”; vak/eredmeny.tsv: „BT-BTS” (50 alatt: D95)')
    s = osszeg(be['pe_mem, idézett vers'], be['res_dalet, idézett vers'])
    m('BDB_VERS_BETU', 'betucsere', 'mert_betu.tsv', 'vers_idezet', 'betu.py', '-', s, s, vak['BT-BTV'],
      'betu_meres.tsv: „pe_mem, idézett vers” + „res_dalet, idézett vers”; vak/eredmeny.tsv: „BT-BTV” (50 alatt: D95)')
    m('BDB_VERS_IGEHELY', 'igehely', 'mert_igehely.tsv', 'vers_idezet', 'igehely.py', '-', ig, ig, vak['IG44'],
      'vak/eredmeny.tsv: „IG44” + „IG44U” (minden csak versre támaszkodó, egyenként ítélt hely: teljes és fajta), „IG44” (vak; '
      '50 alatt: D86, D96)')
    return ki


def arany(p):
    return '%d.%d' % divmod(p[0] * 1000 // p[1], 10)


def meres_megjegyzes(szsh=None):
    """A két mért tanú vak számpárjának korlátja (ELLENOR_KI23_5, 6. tétel): {módszer: mondat}. `szsh`: az erre hivatkozó
    SZSH-sorok száma a listában (None: szám nélkül)."""
    vak = {d['csoport']: '%d/%d' % (int(d['jó']), int(d['minta'])) for d in itt('vak/eredmeny.tsv')}
    return collections.OrderedDict([
        ('BDB_VERS_IGEHELY', 'A vak %s csak az IG44 csoporté; az IG44U saját mintája %s volt, a két rossz helyet kihagytuk, a '
                             'többit az F241-D96 engedi.' % (vak['IG44'], vak['IG44U'])),
        ('SEFARIA_BDB_SZOREND', 'A vak %s az SZS javasolt rendű mintájáé; az erre hivatkozó %sSZSH-sorok saját mintái %s és '
                                '%s voltak, ezek a sorok mind egyenkénti `igazolt` ítélettel írhatók.' % (
                                    vak['2. kör: SZS-javasolt'], '' if szsh is None else '%d ' % szsh, vak['SZS-harmadik'],
                                    vak['2. kör: SZS-harmadik']))])


def meres_md(M, szsh=None):
    sorok = ['# KI23.5 — a mért tanúk mérése (a `csere_ir.py` állítja elő; kézzel nem szerkeszthető)', '',
             '# proveniencia: scope=a mért módszerek számpárjai | forras=%s | ts=%s' % (' + '.join(
                 '%s@%s' % (f, fajl_hash(LISTA + '/' + f)) for f in
                 ('szorend_meres.tsv', 'betu_meres.tsv', 'vak/eredmeny.tsv')), TS), '',
             '| módszer | teljes anyag | hibafajta | vak minta | arány | forrás |', '|---|---|---|---|---:|---|']
    for nev, m in M.items():
        sorok.append('| %s (és `_HU` párja) | %d/%d | %d/%d | %d/%d | %s | %s |' % (
            (nev,) + m['teljes'] + m['fajta'] + m['vak'] + (arany(m['fajta']), m['forras'])))
    sorok += ['', 'A `_HU` sor ugyanaz a mérés: a magyar cella az angol hely párja, külön ítélet nem készült róla.',
              'Kivétel a `BDB_VERS_IGEHELY_HU`: nem a mért arány az alapja, hanem az F241-D86 és az F241-D96; csak a zárt, egyenként '
              'átnézett lista (`egyenkent_atnezett.tsv`) „igazolt” során tanú, ha az angol párja ugyanazt cseréli.',
              'Ahol a `kuszob` „-” (idézett vers), a gép a teljes és a hibafajta arányát nem küszöbli, csak a vak mintát.', '']
    for nev, mondat in meres_megjegyzes(szsh).items():
        sorok += ['- `%s`: %s' % (nev, mondat)]
    sorok += ['']
    with open(os.path.join(ITT, 'MERES.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(sorok))


# ---------------------------------------------------------------- számozás
@functools.lru_cache(None)
def mt2karoli():
    """{MT-vers: Károli-vers}. A vershelyek itt MT-számozásúak (`kozos.macula`), a beolvasztó tanútáblái Károli-számozás
    szerint kulcsoltak. Forrás: a Macula `karoli` oszlopa; ahol üres, a `Karoli_versmegfeleltetes.tsv` `igehely_mt` oszlopa."""
    ki = {}
    for p in sorted(glob.glob(os.path.join(REPO, 'konkordancia', 'Macula_heber_*.tsv'))):
        sorok = tsv(p)
        konyv = collections.Counter(d['karoli'].rsplit(' ', 1)[0] for d in sorok if d['karoli']).most_common(1)[0][0]
        for d in sorok:
            m = re.match(r'\S+ (\d+):(\d+)!', d['ref'])
            if m and d['karoli']:
                ki.setdefault((konyv, int(m.group(1)), int(m.group(2))), d['karoli'].split(';')[0])
    for d in tsv('konkordancia/Karoli_versmegfeleltetes.tsv'):
        v = pv(d['igehely_mt'] if ' ' in d['igehely_mt'] else '%s %s' % (d['igehely_karoli'].rsplit(' ', 1)[0], d['igehely_mt']))
        if v:
            ki.setdefault(v, d['igehely_karoli'])
    return ki


def kar(hely):
    """MT-hely → a kapu tábláiban kereshető (Károli) név; a Siralmak a hivatkozásokban `JSir`, a táblákban `Sir`."""
    v = pv(hely)
    if not v:
        return hely
    if v[0] in ('JSir', 'Sir'):
        return 'Sir %d:%d' % v[1:]
    return mt2karoli().get(v, hely)


@functools.lru_cache(None)
def tahot():
    ki = collections.defaultdict(list)
    for d in tsv('konkordancia/TAHOT_kivonat.tsv'):
        ki[d['Igehely']].append(d['Ragozott alak'])
    return ki


def heber_tanu(hely, q):
    """A vers idézete a kapuban kereshető tanúval: (tanú, hely, idézet). A Macula `karoli` oszlopa sok versnél üres (ott a
    kapu a verset nem látja): akkor ugyanaz a héber szöveg a TAHOT sorain, ugyanazokkal a betűkkel."""
    h = kar(hely)
    if talalhato('MACULA_HEBER', h, q):
        return 'MACULA_HEBER', h, q
    cel, W = betu(q), tahot().get(h, [])
    for i in range(len(W)):
        for j in range(i + 1, min(len(W), i + 24) + 1):
            x = betu(''.join(W[i:j]))
            if x == cel:
                t = ''.join(W[i:j])
                if talalhato('TAHOT', h, t):
                    return 'TAHOT', h, t
            if not cel.startswith(x):
                break
    return None


# ---------------------------------------------------------------- tanúidézetek
@functools.lru_cache(None)
def sef_szovegek(fajl):
    """A fájl BDB-szócikkeinek headword/definition szövegei (nyersen, címkékkel), mint a kapu keresésében."""
    with open(os.path.join(SEF_MAPPA, fajl), encoding='utf-8') as f:
        j = json.load(f)
    cikkek = [x for x in j if x.get('parent_lexicon') in ('BDB Dictionary', 'BDB Aramaic Dictionary')]
    return tuple(BO._szovegertekek(cikkek, {'headword', 'definition'}))


def tiszta(t):
    return re.sub('<[^>]*>', '', t)


def bdb_fajlok(strong):
    return list(dict.fromkeys(x[3] for x in IG.sefaria().get(IG.snum(strong), [])))


TOK = re.compile('[\u0591-\u05bd\u05bf-\u05f4]+')


def sef_szavak(fajl, uj, ref=''):
    """A leghosszabb, legfeljebb ~60 jeles egymást követő héber szósor, amely az új alak szavait adja sorban."""
    cel = [betu(w) for w in re.split('[\\s\u05be]+', uj) if betu(w)]
    if not cel:
        return ''
    for alakito in (betu, vaz):
        c = [alakito(w) for w in re.split('[\\s\u05be]+', uj) if betu(w)]
        for n in range(len(c), 0 if len(c) == 1 else 1, -1):
            talalt = []
            for a in range(len(c) - n + 1):
                for t in sef_szovegek(fajl):
                    s = tiszta(t)
                    m = [x for x in TOK.finditer(s) if betu(x.group())]
                    for i in range(len(m) - n + 1):
                        if [alakito(x.group()) for x in m[i:i + n]] == c[a:a + n] \
                                and not re.search('[A-Za-z]{2,}', s[m[i].start():m[i + n - 1].end()]):
                            q = s[m[i].start():m[i + n - 1].end()]
                            talalt.append((bool(ref) and ref.split()[-1] not in s[m[i + n - 1].end():m[i + n - 1].end() + 80],
                                           len(q), q))
            if talalt:
                return min(talalt)[2]
    # tapadt szóalak (elveszett kötőjel: „מִשְׁפְּטֵי־י׳”): a Sefaria szava az új alak elejét vagy végét adja, legalább 4 betű
    for w in cel:
        for t in sef_szovegek(fajl):
            for x in TOK.finditer(tiszta(t)):
                y = betu(x.group())
                if len(y) >= 4 and (w.startswith(y) or w.endswith(y)) and len(w) - len(y) <= 2:
                    return x.group()
    return ''


def farok(elotte, felirat):
    """A link előtti utolsó szó + a kiírt felirat, egy sorból, legfeljebb ~60 jel."""
    elotte = elotte.split('\n')[-1]
    m = re.search(r'(\S+\s*){1,2}$', elotte)
    q = (m.group(0) if m else '') + felirat
    return q[-60:].lstrip() if len(q) > 60 else q.lstrip()


def sef_link(fajl, versek, irt=None):
    """Az a link, amelynek célja a `versek` egyike (a kiírt szám egyezése elöl): idézet = szomszéd szó + felirat."""
    jo = []
    for t in sef_szovegek(fajl):
        for m in IG.LINKF.finditer(t):
            v = IG.ST.ref_versek(m.group(1))
            if v and pv(v[0]) in versek:
                felirat = tiszta(m.group(2))
                sz = re.findall(r'\d+', felirat)
                egyezik = bool(sz) and int(sz[-1]) == pv(v[0])[2]
                jo.append((not egyezik, versek.index(pv(v[0])), len(jo), farok(tiszta(t[:m.start()]), felirat)))
    return min(jo)[3] if jo else ''


def sef_szam(fajl, uj):
    """A címke nélküli szövegben az új szám (fejezet:vers, vagy „28, 29” fejezetpár) a szomszéd szóval."""
    mintak = [r'\d+:\d+'] + [r'(?<![\d:])\d+[,;] \d+(?![\d:])']
    for minta in mintak:
        for x in re.findall(minta, uj):
            for t in sef_szovegek(fajl):
                s = tiszta(t)
                m = re.search(r'(?<![\d:])' + re.escape(x) + r'(?![\d:])', s)
                if m:
                    return farok(s[:m.start()], m.group(0))
    return ''


@functools.lru_cache(None)
def felszini():
    """→ (`kozos.macula()`, amely már a vers felszíni szórendjében ad, [a versek, amelyeknél a tábla fájlsorrendje ettől
    eltér]). Ezeknél a `rend_baj` külön is visszaellenőrzi a szórendcserét."""
    ref = {}
    for p in sorted(glob.glob(os.path.join(REPO, 'konkordancia', 'Macula_heber_*.tsv'))):
        sorok = tsv(p)
        konyv = collections.Counter(d['karoli'].rsplit(' ', 1)[0] for d in sorok if d['karoli']).most_common(1)[0][0]
        for d in sorok:
            m = re.match(r'\S+ (\d+):(\d+)!(\d+)', d['ref'])
            if m:
                L = ref.setdefault((konyv, int(m.group(1)), int(m.group(2))), [])
                if not L or L[-1] != int(m.group(3)):
                    L.append(int(m.group(3)))
    return macula(), {v for v, n in ref.items() if n != sorted(n)}


def vers_rend(strong, v, alak):
    """Áll-e az alak szórendje a vers felszíni sorrendjében (`szorend.van`); None: nem ítélhető."""
    ws = felszini()[0].get(v)
    if not ws:
        return None
    k = ('felszini',) + v
    SZ.VF[k] = [(formak(tuple(m[0] for m in w)), ''.join(m[0] for m in w), {m[1] for m in w}, w) for w in ws]
    return SZ.van(elemek(alak), k, strongok(strong))


def rend_baj(d):
    """A szórendcsere verseinek ellenőrzése felszíni sorrendben, ahol a tábla sorrendje eltér."""
    rossz = felszini()[1]
    mai, uj = d['regi'], d.get('egyesitett', (d['uj'], d['uj']))[0]
    for x in dict.fromkeys((d.get('vers_hely'), d.get('idezett_vers'))):
        v = pv(x) if x and x != '-' else None
        if not v or v not in rossz:
            continue
        a, b = vers_rend(d['strong'], v, mai), vers_rend(d['strong'], v, uj)
        if a and not b:
            return '%s felszíni szórendje a mai rendet mutatja' % x
        if x == d.get('vers_hely') and d['csoport'] != 'SZS' and b is False and fajta(d) != 'sef':
            return '%s felszíni szórendje nem igazolja az új rendet (a vers-tanú a tábla fájlsorrendjéből jött)' % x
    return ''


def vers_szo(strong, v):
    s = V.versszo(strong, v)
    return '' if s == '-' else s


def vers_kiirt(d, v):
    """A hivatkozás előtt kiírt héber szó a versben (az IG2H tanúja nem a címszó, hanem a kiírt alak)."""
    H = IG.hivatkozasok(d['strong'])
    x = H[int(d['hiv'])]
    seg = IG.szegmens(lap(d['strong'])[0], x['poz'])
    for w in reversed(IG.HSZO.findall(seg)):
        c = betu(w)
        if len(c) >= 3:
            for m in macula().get(v, []):
                t = ''.join(y[2] for y in m)
                if c in betu(t):
                    return t
    return ''


def vers_sorrend(strong, v, uj):
    """Az érintett szavak a vers sorrendjében: a `szorend.illik` szerint egyező szavak legrövidebb láncának szakasza."""
    ws = felszini()[0].get(v) or felszini()[0].get(('Sir', v[1], v[2]))
    if not ws:
        return ''
    S = strongok(strong)
    VF = [(formak(tuple(m[0] for m in w)), ''.join(m[0] for m in w), {m[1] for m in w}, w) for w in ws]
    els = elemek(uj)
    segs = collections.OrderedDict()
    for e in els:
        segs.setdefault(e[0], []).append(e)
    seg = max(segs.values(), key=len)
    lancok = [[k] for k in range(len(VF)) if illik(seg[0], VF[k], S)]
    for e in seg[1:]:
        hat = 15 if e[3] else 3
        uj_l = [l + [q] for l in lancok for q in range(l[-1] + 1, min(len(VF), l[-1] + 1 + hat)) if illik(e, VF[q], S)]
        if not uj_l:
            break
        lancok = uj_l
    if not lancok:
        return ''
    l = min(lancok, key=lambda x: x[-1] - x[0])
    q = ' '.join(''.join(m[2] for m in ws[i]) for i in range(l[0], l[-1] + 1))
    return q if len(q) <= 80 else ''.join(m[2] for m in ws[l[0]])


def vers_betu(v, uj):
    ws = macula().get(v) or []
    x = betu(uj)
    for w in ws:
        t = ''.join(m[2] for m in w)
        if x and x in betu(t):
            return t
    return ''


# ---------------------------------------------------------------- soronkénti tanúk
def tetel(nev, hely, idezet):
    return '%s::%s::igazol::%s' % (nev, hely, idezet)


def talalhato(nev, hely, idezet):
    return bool(idezet) and ';;' not in idezet and '\t' not in idezet and '\n' not in idezet \
        and JEGYZEK.idezet_megvan(nev, hely, idezet)


def fajta(d):
    """→ 'ketto' | 'sef' (egytanús, Sefaria) | 'vers' (egytanús, idézett vers)."""
    g, dt = d['csoport'], d.get('dontes', '')
    if g in ('SZS', 'SZSH', 'BTS') or g in ('SZ7', 'SZ87') and dt == 'csak Sefaria':
        return 'sef'
    if g in ('SZV', 'BTV', 'IG44', 'KEZI44') or g == 'SZ87' and dt == 'csak vers':
        return 'vers'
    if g == 'IG44U' and not d.get('ketto'):
        return 'vers'
    return 'ketto'


def sef_idezet(d, ok):
    """→ (fájl, idézet) a Sefaria-tanúnak."""
    g = d['csoport']
    if g.startswith(('SZ', 'BT')):
        f = d.get('sefaria_fajl')
        if not f:
            m = re.search(r'SEFARIA_BDB::([0-9a-f]+\.json)', d['tanuk'])
            f = m.group(1) if m else ''
        uj = d['uj']
        for fajl in [f] + bdb_fajlok(d['strong']):
            if fajl:
                q = sef_szavak(fajl, uj, d.get('idezett_vers', ''))
                if q:
                    return fajl, q
        return f, ''
    if g in ('IG2', 'IG2H', 'IG2SZ', 'IG2K'):
        q = IG.illeszt(d['strong'])[int(d['hiv'])]
        t, a, b = q[5]
        return q[1], farok(tiszta(t[:a]), tiszta(t[a:b]))
    if g == 'IG44U':                                    # H1984: a második tanú a kézi ítélet fájlja
        f = d['ketto']
        return f, sef_link(f, [d['uj_v']])
    if g == 'KISERO':
        q = IG.illeszt(d['strong']).get(int(d['hiv']))
        if not q or q[0] != d['uj_v']:
            return '', ''
        t, a, b = q[5]
        return q[1], farok(tiszta(t[:a]), tiszta(t[a:b]))
    # KEZI: a sor fájlja; a `sef_idezet` oszlop a javított pont kézzel választott idézete
    f = re.search(r'SEFARIA_BDB::([0-9a-f]+\.json)', d['tanuk']).group(1)
    if d.get('sef_idezet'):
        return f, d['sef_idezet']
    if ok == 'betucsere':
        return f, sef_szavak(f, d['uj'])
    celok = [pv(x) for x in d.get('cel_versek', '').split('|') if pv(x)]
    uj_cv = [(int(a), int(b)) for a, b in V.CV.findall(d['uj'])]
    celok.sort(key=lambda v: v[1:] not in uj_cv)
    return f, sef_szam(f, d['uj']) or sef_link(f, celok)


def vers_tetelek(d, ok):
    """A Macula-tételek (hely, idézet)."""
    g, s = d['csoport'], d['strong']
    if g.startswith('SZ'):
        v = d.get('vers_hely')
        return [(v, vers_sorrend(s, pv(v), d['uj']))] if v else []
    if g.startswith('BT'):
        v = d.get('vers_hely')
        return [(v, vers_betu(pv(v), d['uj']))] if v else []
    if g.startswith('KEZI'):
        ki = []
        for t in d['tanuk'].split(' ;; '):
            r = t.split('::', 3)
            if r[0] != 'MACULA_HEBER':
                continue
            q = vers_szo(s, pv(r[1])) if r[3].startswith('(') else r[3]
            if not q:                       # a kiírt (nem címszó) héber szó, amelyet a sor indoka megnevez
                irt = [betu(w) for w in IG.HSZO.findall(d['indok'] + ' ' + d['regi']) if len(betu(w)) >= 3]
                q = next((t for w in macula().get(pv(r[1]), []) for t in [''.join(m[2] for m in w)]
                          if any(x in betu(t) for x in irt)), '')
            if q:
                ki.append((r[1], q))
        return ki[:4]
    v = st(d['uj_v'])
    return [(v, vers_szo(s, d['uj_v']) or (vers_kiirt(d, d['uj_v']) if d.get('hiv') else ''))]


def tanuk(d, ok, kulcs, magyar_sor, M):
    """→ (tanúmező, eredménytábla-sor vagy None, hiba)"""
    if d['csoport'] == 'KOT':
        ki = []
        for t in d['tanuk'].split(' ;; '):
            r = t.split('::', 3)
            if r[0] == 'MACULA_HEBER':
                x = heber_tanu(r[1], r[3])
                if not x:
                    return '', None, 'a héber vers-idézet nem található (%s)' % r[1]
                ki.append(tetel(*x))
                continue
            if not talalhato(r[0], r[1], r[3]):
                return '', None, 'a %s idézet nem található (%s)' % (r[0], r[1])
            ki.append(t)
        return ' ;; '.join(ki), None, ''
    f = fajta(d)
    if d['csoport'].startswith('SZ'):
        baj = rend_baj(d)
        if baj:
            return '', None, baj
    sef_f = sef_q = ''
    if f in ('ketto', 'sef'):
        sef_f, sef_q = sef_idezet(d, ok)
        if not talalhato('SEFARIA_BDB', sef_f, sef_q):
            return '', None, 'nincs visszakereshető Sefaria-idézet (%s)' % (sef_f or 'nincs fájl')
    VT = []
    if f in ('ketto', 'vers'):
        VT = [x for x in (heber_tanu(h, q) for h, q in vers_tetelek(d, ok) if q) if x]
        if not VT:
            return '', None, 'nincs visszakereshető héber vers-idézet (Macula, TAHOT)'
    ki = ([tetel('SEFARIA_BDB', sef_f, sef_q)] if sef_f else []) + [tetel(*x) for x in VT]
    if f == 'ketto':
        return ' ;; '.join(ki), None, ''
    alap = {'szorend': 'SZOREND', 'betucsere': 'BETU', 'igehely': 'IGEHELY'}[ok]
    nev = ('SEFARIA_BDB_' if f == 'sef' else 'BDB_VERS_') + alap
    q = sef_q if f == 'sef' else VT[0][2]
    ki.append(tetel('%s%s@%s' % (nev, '_HU' if magyar_sor else '', arany(M[nev]['fajta'])), kulcs, q))
    sor = dict(kulcs=kulcs, strong=d['strong'], sorszam=d['sorszam'], regi=d['regi'], uj=d['uj'],
               sefaria_idezet=sef_q, sefaria_fajl=sef_f, vers=VT[0][1] if VT else '', vers_idezet=VT[0][2] if VT else '')
    return ' ;; '.join(ki), (M[nev]['ut'], sor), ''


# ---------------------------------------------------------------- a régi alak próbája
# H6985/2: a szócikk egyetlen hivatkozását („Ez 16:47”) a felismerő könyv nélkül olvassa, ezért a kézi ítélet helye itt áll
KEZI_HELY = {('H6985', '2'): 'Ez 16:47'}


@functools.lru_cache(None)
def regi_iteletek():
    """{(strong, sorszam, régi, új): (ki, dátum, miért)}: a `regi_itelet.tsv` kézi sorai és a `vak/itelet_regi.tsv`
    `igazolt` sorai (a 4. vak kör)."""
    ki = {}
    for x in itt('vak/itelet_regi.tsv'):
        if x['itelet'] == 'igazolt':
            ki[x['strong'], x['sorszam'], x['regi'], x['uj']] = ('vak olvasó %s' % x['azon'], TS, x['indok'])
    for x in itt('regi_itelet.tsv'):
        ki[x['strong'], x['sorszam'], x['regi'], x['uj']] = (x['ki'], x['datum'], x['miert'])
    return ki


def kezi_mezo(d, helyek_, kereses):
    """A `nem_eldontheto` próbamező a sor kézi ítéletével, vagy None."""
    x = regi_iteletek().get((d['strong'], d['sorszam'], d['regi'], d['uj']))
    if not x:
        return None
    ki, datum, miert = (re.sub(r'\||::', ';', y) for y in x)
    return 'nem_eldontheto::%s::%s::kezi: %s | %s | %s' % ('; '.join(helyek_), kereses, ki, datum, miert)


# {(strong, sorszam): {a csere előtti vers: a cserék utáni vers}} azokra a hivatkozásokra, amelyek a végső cellában már sehol
# nem állnak; a `futtat` tölti
VEGSO = {}


def vegso_versek(strong, sorszam, uj_szoveg):
    """A szakasz cseréi után eltűnő hivatkozások és az őket a helyükön váltó hivatkozások."""
    a = [x[:3] for x in IG.verslista(strong)]
    b = [x[:3] for x in IG.verslista(strong, {sorszam: uj_szoveg})]
    ki, ott = {}, set(b)
    for t, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if t == 'replace' and j - i == l - k:
            ki.update((x, y) for x, y in zip(a[i:j], b[k:l]) if x not in ott and y[0])
    return ki


def proba_vers(d, x):
    """A próba helye a cella végső állapotának hivatkozása szerint (ELLENOR_KI23_5, 4. tétel)."""
    v = pv(x)
    y = VEGSO.get((d['strong'], d['sorszam']), {}).get(v)
    return st(y) if y else x


def helyei(d, ok):
    """A gépi keresés helyei héber szót változtató sornál (Károli-név): a tanúversek, ennek híján a szócikkben a hely utáni
    (előtti) első létező hivatkozás."""
    ki = [kar(proba_vers(d, x)) for x in (d.get('vers_hely'), d.get('idezett_vers')) if x and x != '-' and pv(x)]
    ki = [x for x in ki if JEGYZEK.igehely_letezik(x)]
    if not ki:
        s, ofs, _ = lap(d['strong'])
        jel = d['sorszam'].split('/')[0].replace('sz', '')
        a = ofs[jel][0] if jel in ofs else 0
        p = s.find(IG.B.lapit(d['regi']), a)
        p = a if p < 0 else p
        refs = IG.B.hivatkozasok(s)
        for r in [r for r in refs if r['poz'] >= p] + [r for r in refs if r['poz'] < p][::-1]:
            h = kar(proba_vers(d, st((r['konyv'], r['c'], r['v'])))) if r['konyv'] else ''
            if h and JEGYZEK.igehely_letezik(h):
                ki = [h]
                break
    if not ki:
        ki = [kar(proba_vers(d, h)) for _n, h, _i, _q in BO.tanu_bont(d['tanuk']) or () if pv(h)][:1]
    return list(dict.fromkeys(ki))


def regi_helyek(d):
    """→ (a régi hely(ek), új helyek, a hiba; a „régi helyen is áll” hibánál a helyek is megvannak): igehelynél a felismerő szerint a sor által megváltoztatott hivatkozások régi
    helye; a gép azt nézi, hogy a szócikk szava ott nem áll."""
    if d.get('regi_v'):
        if d['csoport'] == 'KISERO':
            return [st(d['regi_v'])], [], ''
        if d['regi_v'] in macula() and IG.VS[d['regi_v']] & strongok(d['strong']):
            return [st(d['regi_v'])], [st(d['uj_v'])], 'a szócikk szava a régi helyen is áll'
        return [st(d['regi_v'])], [st(d['uj_v'])], ''
    en = szakaszok()[d['strong']][d['sorszam']]['szoveg']
    p = helyek(en, d['regi'])[d['k'] - 1]     # a jelölt eredeti (nem hosszabbított) alakja
    a = [x[:3] for x in IG.verslista(d['strong'])]
    b = [x[:3] for x in IG.verslista(d['strong'], {d['sorszam']: en[:p] + d['uj'] + en[p + len(d['regi']):]})]
    regi = list((collections.Counter(a) - collections.Counter(b)).elements())
    ujak = list((collections.Counter(b) - collections.Counter(a)).elements())
    # a következő, öröklött könyvű hivatkozás elmozdulása nem ennek a sornak a régi helye (azt a kísérő csere rendezi)
    sajat = {(int(c_), int(v_)) for c_, v_ in V.CV.findall(d['regi'])}
    if any(x[1:] in sajat for x in regi):
        regi, ujak = [x for x in regi if x[1:] in sajat], [x for x in ujak]
    if not regi:
        konyv = re.sub(r'[\d:,; .+()=-]', '', d['uj']) != re.sub(r'[\d:,; .+()=-]', '', d['regi'])
        if konyv and V.CV.findall(d['uj']) == V.CV.findall(d['regi']):
            return ['kisero'], [], ''
        return [], [], 'a gép nem azonosítja a régi helyet'
    S = strongok(d['strong'])
    if any(v in macula() and IG.VS[v] & S for v in regi):
        return [st(v) for v in regi], [st(v) for v in ujak], \
            'a szócikk szava a régi helyen is áll (%s)' % ', '.join(st(v) for v in regi if v in macula() and IG.VS[v] & S)
    return [st(v) for v in regi], [st(v) for v in ujak], ''


def proba(d, ok, r, szoveg, poz):
    """→ (a `regi_proba` mező, a kimaradás oka)"""
    szavak, szosor = BO.valtozo_heber(szoveg, poz, r['regi'], r['uj'])
    if szavak or szosor:
        h = helyei(d, ok)
        if not h and kezi_mezo(d, ['-'], 'gepi') and (d['strong'], d['sorszam']) in KEZI_HELY:
            h = [KEZI_HELY[d['strong'], d['sorszam']]]
        if not h:
            return '', 'kézi ítélet kell: nincs megnézhető bibliai hely a héber változáshoz'
        mezo = 'hibas::%s::gepi' % '; '.join(h)
    else:
        regi, ujak, hiba = regi_helyek(d)
        if hiba.startswith('a szócikk szava a régi helyen is áll'):
            mezo = kezi_mezo(d, regi, 'nem_keresheto: nem héber szó változik; a szócikk szava a régi helyen is áll')
            if mezo and BO.regi_proba_baj(dict(r, regi_proba=mezo), JEGYZEK, szoveg, poz) is None:
                return mezo, ''
        if hiba == 'a gép nem azonosítja a régi helyet' and d.get('cel_versek'):
            # a felismerő a hivatkozást nem olvassa („v.12:7”): a próba helye a kézi ítélet célverse
            h = [x for x in d['cel_versek'].split('|') if x]
            mezo = kezi_mezo(d, h, 'nem_keresheto: a felismerő ezt a hivatkozás-alakot nem olvassa')
            if mezo and BO.regi_proba_baj(dict(r, regi_proba=mezo), JEGYZEK, szoveg, poz) is None:
                return mezo, ''
        if hiba:
            return '', 'kézi ítélet kell: ' + hiba
        if regi == ['kisero'] or d['csoport'] == 'KISERO':
            h = [x for x in d.get('cel_versek', '').split('|') if x] if regi == ['kisero'] else regi
            mezo = 'hibas::%s::nem_keresheto: kísérő könyvnév, a fő csere mellett a könyvnév nélkül rosszul öröklődne' % '; '.join(h[:2])
        else:
            mezo = 'hibas::%s::nem_keresheto: nem héber szó változik; a gép szerint a szócikk szava a régi helyen nincs' \
                % '; '.join(list(dict.fromkeys(regi + ujak))[:8])
    baj = BO.regi_proba_baj(dict(r, regi_proba=mezo), JEGYZEK, szoveg, poz)
    if baj and mezo.startswith('hibas::') and baj.startswith('regi_proba_nem_eldontheto'):
        uj_mezo = kezi_mezo(d, mezo.split('::')[1].split('; '), 'gepi')
        if uj_mezo:
            mezo, baj = uj_mezo, BO.regi_proba_baj(dict(r, regi_proba=uj_mezo), JEGYZEK, szoveg, poz)
    elif baj is None and d['strong'] == 'H6985' and kezi_mezo(d, mezo.split('::')[1].split('; '), 'gepi'):
        mezo = kezi_mezo(d, mezo.split('::')[1].split('; '), 'gepi')
    return (mezo, '') if baj is None else ('', baj)


# ---------------------------------------------------------------- nyitott
KIMARADT_OK = 'a csere-listából kimaradt: '


def nyitott_kimaradt(L):
    """A `csere/kimaradt.tsv` sorai is nyitott helyek: a `nyitott.tsv` végére kerülnek (az előző futás ilyen sorai helyett)."""
    with open(os.path.join(ITT, 'nyitott.tsv'), encoding='utf-8', newline='') as f:
        sorok = f.read().split('\n')
    fej = next(s for s in sorok if s.startswith('csoport\t')).split('\t')
    i_ok = fej.index('ok')
    ki = [s for s in sorok if s and not (s[0] != '#' and s.split('\t')[i_ok].startswith(KIMARADT_OK))]
    for x, h in L:
        uj = [x['csoport'], x['strong'], x['sorszam'], '0', x['j_regi'], x['j_uj'], KIMARADT_OK + h, '-', '-']
        ki.append('\t'.join(uj + V.nyitott_cella(x['strong'], x['sorszam'], x['j_regi'], 0)))
    with open(os.path.join(ITT, 'nyitott.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(ki) + '\n')
    print('  -> nyitott.tsv: +%d kimaradt sor' % len(L))


# ---------------------------------------------------------------- futtatás
def hosszabbit(t, p, r, L, beirt):
    """Ha a csere betűre azonos egy már élő naplósorral (ugyanaz a cella, másik előfordulás), a `regi` és az `uj` elé
    annyi szó kerül a cellából, hogy egyedi legyen (a beolvasztó szabálya). → (p, regi, uj)"""
    regi, uj = r['regi'], r['uj']
    masok = [(q, x) for q, x in L if q != p]
    while BO._csere_azonossag(dict(r, regi=regi, uj=uj)) in beirt:
        m = re.search(r'\S+\s*$', t[:p])
        if not m or any(q < p and m.start() < q + len(x['regi']) for q, x in masok):
            raise SystemExit('HIBA: nem tehető egyedivé: %s %s %r' % (r['tabla'], r['kulcs'], regi))
        p, regi, uj = m.start(), t[m.start():p] + regi, t[m.start():p] + uj
    return p, regi, uj


def tiltott(cellak, keszek, kimarad, talalatok=None):
    """A tiltólista-kapu (a KI23.9 elvetett cseréi) előre: azok a sorok, amelyek egy tiltott változást hoznának vissza,
    kimaradnak (a kísérő párjukkal, a magyarral együtt)."""
    tilto, hiba = BO.tiltolista(REPO)
    if hiba:
        raise SystemExit('HIBA: tiltólista: ' + hiba)
    A = BO.ATEMELT
    nyers = BO.Tablak(REPO, BO.git_olvaso(REPO, BO.Naplo.olvas(os.path.join(REPO, *A.NAPLO.split('/'))).alap))
    mai_t = BO.Tablak(REPO)

    def cella(T, tabla, kulcs, mezo):
        a = T.tabla(tabla)
        return a.cella(a.keres(kulcs), mezo)
    for t in tilto:
        nev = BO._cellanev(t)
        for ck, L in cellak.items():
            if BO._cellanev(dict(tabla=ck[0], kulcs=ck[1], mezo=L[0][1]['mezo'])) != nev:
                continue
            regi = cella(nyers, ck[0], ck[1], L[0][1]['mezo'])
            alap = cella(mai_t, ck[0], ck[1], L[0][1]['mezo'])

            def vegso(ki_veve):
                m = alap
                for p, x in L:
                    e = keszek.get((ck, p))
                    if e and e[0] not in kimarad and (ck, p) not in ki_veve:
                        _, r, _, p2 = e
                        m = m[:p2] + r['uj'] + m[p2 + len(r['regi']):]
                return m
            if not A.tilto_el(t, regi, vegso(())):
                continue
            aktiv = [(ck, p) for p, _ in L if (ck, p) in keszek and keszek[ck, p][0] not in kimarad]
            egyenkent = [k_ for k_ in aktiv if A.tilto_el(t, regi, vegso([x for x in aktiv if x != k_]))]
            for k_ in egyenkent or aktiv:
                jk = keszek[k_][0]
                if talalatok is not None:
                    talalatok.setdefault(jk, {})[t['_sor']] = t
                kimarad.setdefault(jk, (dict(csoport=jk[0], strong=jk[1], sorszam=jk[2], j_regi=jk[4], j_uj=jk[5]),
                                        'tiltólistás cserét hozna vissza (a lista %d. sora: „%s” → „%s”)' % (t['_sor'], t['regi'], t['uj'])))


def fej_var(cellak, keszek, kimarad):
    """A `belso_fejek` pozícióját a beolvasztó (KI23.18 `fej_lep`) minden láncon követi. Ahol a követés után sem a jelére
    mutat, a szakasz sorai név szerint várnak (a kiírás különben megáll)."""
    for ck, L in cellak.items():
        if not ck[0].endswith('bdb_szakaszok.tsv'):
            continue
        m = dict(x.split('=', 1) for x in ck[1].split('|'))
        d = szakaszok()[m['strong']][m['sorszam']]
        fejek = d.get('belso_fejek')
        if not fejek:
            continue
        t = d['szoveg']
        for p, x in L:
            e = keszek.get((ck, p))
            if e and e[0] not in kimarad:
                t = t[:e[3]] + e[1]['uj'] + t[e[3] + len(e[1]['regi']):]
                fejek = ATEMELT_ALAP.fej_kovetes(fejek, t, e[3], e[1]['regi'], e[1]['uj']) or fejek
        if not ATEMELT_ALAP.fej_baj(fejek, t):
            continue
        for p, x in L:
            if (ck, p) in keszek:
                jk = keszek[ck, p][0]
                kimarad.setdefault(jk, (dict(csoport=jk[0], strong=jk[1], sorszam=jk[2], j_regi=jk[4], j_uj=jk[5]),
                                        'belso_fejek: a jel követés után sem a helyén áll'))


def vegso_cellak(cellak, keszek, ki_veve):
    """A listába kerülő cserék a `valtozas.orokles_maradek` alakjában."""
    ki = collections.OrderedDict()
    for ck, L in cellak.items():
        for p, x in L:
            e = keszek.get((ck, p))
            if e and e[0] not in ki_veve:
                ki.setdefault(ck, [None, []])[1].append((e[3], e[1]['regi'], e[1]['uj'], x))
    for ck, v in ki.items():
        v[0] = EREDETI[ck]
    return ki


def orokles_ellenorzes(cellak, keszek, ki_veve):
    """A végső listában egyetlen magyar hivatkozás sem örökölhet más könyvet (a magyar könyvöröklés szabálya)."""
    baj = V.orokles_maradek(vegso_cellak(cellak, keszek, ki_veve))
    assert not baj, ('magyar könyvöröklés a végső listában', [(k, h[:3], u) for k, h, u in baj])


# ---------------------------------------------------------------- tiltólista
TILTO_NYITVA = {('H6213', '15'): 'nyitva: a „Ginsb; 32:22 van d. H.” szembeállítás miatt (a gazda)'}
# a Sefaria-idézet soronkénti átnézése (38 jelölt, 2026-12-24): mind kiírja az új számot vagy alakot ugyanazon a ponton
SEFARIA_NEM_IGAZOL = {}
SEFARIA_MEGJEGYZES = {('H4148', '4'): 'a Sefaria a ponton „1:2”-t ír, a könyvet a bekezdés eleje („in Proverbs”) és a link célja adja'}
KERDES_FEJ = ['csoport', 'strong', 'sorszam', 'regi', 'uj', 'tanu_1', 'tanu_2', 'tahot_tanu', 'tiltas_oka', 'tilto_forras',
              'tilto_sorok', 'tilto_regi', 'tilto_uj', 'beadhato', 'dontes']


def tahot_tanu(hely, q):
    """Ugyanaz a héber idézet a TAHOT sorain (a tiltólistáról lekerülés ezt a tanút kéri), vagy None."""
    cel, W = betu(q), tahot().get(hely, [])
    for i in range(len(W)):
        for j in range(i + 1, min(len(W), i + 24) + 1):
            x = betu(''.join(W[i:j]))
            if x == cel and talalhato('TAHOT', hely, ''.join(W[i:j])):
                return tetel('TAHOT', hely, ''.join(W[i:j]))
            if not cel.startswith(x):
                break
    return None


def tilto_dontes(cellak, keszek, kimarad, talalatok):
    """A tiltólistán álló jelöltek (a gazda 1. döntése, 2026-12-24): lekerül, ha a két független tanú a Sefaria (a kiírt új
    számmal vagy alakkal, ugyanazon a ponton) és a vers (Macula/TAHOT, együtt egy tanú). A lekerülők kikerülnek a
    `kimarad`-ból, és a fő listába kerülnek; a döntés soronként a `csere/tilto_kerdes.tsv`-ben áll."""
    jk_sorai = collections.OrderedDict()
    for k_, (jk, r, _e, _p) in keszek.items():
        if jk in talalatok:
            jk_sorai.setdefault(jk, []).append((k_, r))
    allapot, tahotok = {}, {}
    for jk, L in jk_sorai.items():
        r = next((r for _k, r in L if r['tabla'].endswith('bdb_szakaszok.tsv')), L[0][1])
        T = [q for q in r['tanuk'].split(' ;; ')]
        if (jk[1], jk[2]) in TILTO_NYITVA:
            allapot[jk] = TILTO_NYITVA[jk[1], jk[2]]
            continue
        if any('@' in q.split('::')[0] for q in T) or not any(q.startswith('SEFARIA_BDB::') for q in T):
            allapot[jk] = 'nem: nincs két tanú (egytanús, mért)'
            continue
        if (jk[1], jk[2]) in SEFARIA_NEM_IGAZOL:
            allapot[jk] = 'nem: ' + SEFARIA_NEM_IGAZOL[jk[1], jk[2]]
            continue
        t = None
        for q in T:
            n, h, _i, idz = q.split('::', 3)
            if n == 'TAHOT':
                t = q
            elif n == 'MACULA_HEBER':
                t = t or tahot_tanu(h, idz)
        if not t:
            allapot[jk] = 'nem: a héber tanú TAHOT-idézete nem állítható elő'
            continue
        tahotok[jk], allapot[jk] = t, 'igen'
    # egy tiltósor csak akkor vehető le, ha minden jelölt beadható, amelyik érinti; a belső fejek is álljanak
    for _ in range(5):
        maradhat = {s for jk, a in allapot.items() if a != 'igen' for s in talalatok[jk]}
        for jk, a in list(allapot.items()):
            if a == 'igen' and set(talalatok[jk]) & maradhat:
                allapot[jk] = 'nem: a tiltósora egy nem beadható jelöltet is tilt'
        K = {jk: v for jk, v in kimarad.items() if allapot.get(jk) != 'igen'}
        fej_var(cellak, keszek, K)
        rossz = [jk for jk, a in allapot.items() if a == 'igen' and jk in K]
        if not rossz:
            break
        for jk in rossz:
            allapot[jk] = 'nem: ' + K[jk][1]
    kerdes = []
    for jk, L in jk_sorai.items():
        r = next((r for _k, r in L if r['tabla'].endswith('bdb_szakaszok.tsv')), L[0][1])
        T = r['tanuk'].split(' ;; ')
        S = [talalatok[jk][n] for n in sorted(talalatok[jk])]
        jo = allapot[jk] == 'igen'
        dontes = ('lekerül: Sefaria és vers (a gazda, %s)' % TS) if jo else 'tiltva marad'
        if (jk[1], jk[2]) in SEFARIA_MEGJEGYZES:
            dontes += '; ' + SEFARIA_MEGJEGYZES[jk[1], jk[2]]
        kerdes.append([jk[0], jk[1], jk[2], jk[4], jk[5], T[0], ' ;; '.join(T[1:]), tahotok.get(jk, ''),
                       ' | '.join(t['ok'] for t in S), ' | '.join(t['forras'] for t in S),
                       ' | '.join(str(t['_sor']) for t in S), ' | '.join(t['regi'] for t in S),
                       ' | '.join(t['uj'] for t in S), allapot[jk], dontes])
    bem = ['adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv', LISTA + '/valtozas.tsv',
           'naplok/BEOLVASZTAS/bdb_pr/elutasitott_cserek.tsv']
    ir('csere/tilto_kerdes.tsv', 'a tiltólistán álló jelöltek', bem, KERDES_FEJ, kerdes)
    for jk, a in allapot.items():
        if a == 'igen':
            kimarad.pop(jk, None)
    print('  tiltólistás jelölt: %d; %s' % (len(kerdes), dict(collections.Counter(a for a in allapot.values()))))


def magyar_parok(sorok):
    """A `_HU` mért tanús sorok `indok`-jába a pár jele (`par=<angol kulcs>#<k/n>#<hash>`), ugyanazzal a számítással, mint a
    kapué. `sorok`: [(jelölt, csere-sor, a cella a csere előtt, pozíció)], cellánként a beadás sorrendjében. Egy angol sor egy
    magyar cellában egyszer lehet pár. → azok a jelöltek, amelyeknek nincs párja."""
    T = szakaszok()
    en = collections.defaultdict(list)
    for jk, r, t, p in sorok:
        if r['tabla'].endswith('bdb_szakaszok.tsv'):
            m = dict(x.split('=', 1) for x in r['kulcs'].split('|'))
            en[m['strong']].append((jk, r, m['sorszam'], MP.par_valtozas(t, p, r['regi'], r['uj'])))
    hasznalt, nincs = set(), []
    for jk, r, t, p in sorok:
        if not r['tabla'].endswith('forditasok.tsv') or '_HU@' not in r['tanuk']:
            continue
        m = dict(x.split('=', 1) for x in r['kulcs'].split('|'))
        el, meg, horgony, n = MP.par_valtozas(t, p, r['regi'], r['uj'])
        jo = []
        for jk2, e, sorszam, v in en[m['strong']]:
            if not (el or meg) or v[:2] != (el, meg) or (r['kulcs'], id(e)) in hasznalt \
                    or not MP.par_szakasz_illik(m['jelentes_szam'], sorszam, T[m['strong']][sorszam]['utvonal']):
                continue
            n2 = v[3]
            if m['jelentes_szam'] == 'teljes':
                n2 += sum(MP.par_darab(MP.par_jelek(d['szoveg']), v[2]) for s, d in T[m['strong']].items()
                          if int(s) < int(sorszam))
            if n2 == n:
                jo.append((jk2 != jk, e))
        if not jo:
            nincs.append(jk)
            continue
        e = min(jo, key=lambda x: x[0])[1]
        hasznalt.add((r['kulcs'], id(e)))
        r['indok'] += ' | par=%s#%s#%s' % (e['kulcs'], e['elofordulas'], MP.par_hash(e['regi'], e['uj']))
    return nincs


def jelolt_index():
    J, _, _ = V.egyesit(list(V.jeloltek()), V.iteletek())
    kezi = {(x['strong'], x['sorszam'], x['regi'], x['uj']): x for x in itt('itelet_kezi.tsv')}
    ki = {}
    for d in J:
        k = (d['csoport'], d['strong'], d['sorszam'], str(d['k']), d['regi'], d['uj'])
        if d['csoport'] == 'IG44U':
            x = kezi.get((d['strong'], d['sorszam'], d['regi'], d['uj']))
            m = re.search(r'\(([0-9a-f]{8})[^)]*\.json\)', x['indok']) if x and x['indok'].startswith('két tanú') else None
            if m:
                d = dict(d, ketto=os.path.basename(glob.glob(os.path.join(SEF_MAPPA, m.group(1) + '*.json'))[0]))
        ki[k] = d
    return ki


EREDETI = {}
D_LISTA = {'IG44': 'D86', 'KEZI44': 'D86', 'IG44U': 'D96', 'BTS': 'D95', 'BTV': 'D95'}


def futtat(nem_mert):
    """A lista megírása; a `nem_mert` ({jelölt: ok}) jelöltjei kimaradnak. → (a listasorok jelöltjükkel, az alap)"""
    M = meresek()
    JI = jelolt_index()
    alap = subprocess.run(['git', '-C', REPO, 'rev-parse', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    # a cellák eredeti szövege és a `valtozas.tsv` sorainak helye benne (hátulról előre: a hely a köztes szövegen is ugyanaz)
    eredeti = {}
    for s, sz in szakaszok().items():
        for n, d in sz.items():
            eredeti['adat/bdb_szakaszok.tsv', 'strong=%s|sorszam=%s' % (s, n)] = d['szoveg']
    for s, L in magyar().items():
        for k, _, t in L:
            eredeti['adat/forditasok.tsv', k] = t
    EREDETI.update(eredeti)
    cellak, mai = collections.OrderedDict(), {}
    for x in itt('valtozas.tsv'):
        ck = (x['tabla'], x['kulcs'])
        t = mai.get(ck, eredeti[ck])
        assert sha1(eredeti[ck]) == x['cella_hash'], ck
        p = helyek(t, x['regi'])[int(x['elofordulas'].split('/')[0]) - 1]
        mai[ck] = t[:p] + x['uj'] + t[p + len(x['regi']):]
        cellak.setdefault(ck, []).append((p, x))
    for (t_, k_), uj_szoveg in mai.items():
        if t_.endswith('bdb_szakaszok.tsv'):
            m_ = dict(y.split('=', 1) for y in k_.split('|'))
            VEGSO[m_['strong'], m_['sorszam']] = vegso_versek(m_['strong'], m_['sorszam'], uj_szoveg)
    kimarad, keszek, tablak, c = {}, {}, collections.defaultdict(list), collections.Counter()
    naplo_ut = BO.naplo_alapertelmezett(REPO, 'bdb_igehely')
    beirt = BO.mar_beirt(REPO, BO.Naplo.uj('bdb_igehely', alap), naplo_ut)
    bovitett = 0
    for ck, L in cellak.items():
        t = eredeti[ck]
        for p, x in L:
            jk = (x['csoport'], x['strong'], x['sorszam'], x['hanyadik'], x['j_regi'], x['j_uj'])
            d = JI[jk]
            if jk in nem_mert:
                kimarad.setdefault(jk, (x, nem_mert[jk]))
                continue
            magyar_sor = x['tabla'].endswith('forditasok.tsv')
            kulcs, ok = x['kulcs'], x['ok']
            r = dict(tabla=x['tabla'], kulcs=kulcs, mezo=x['mezo'], regi=x['regi'], uj=x['uj'], ok=ok, indok=x['indok'])
            p2, r['regi'], r['uj'] = hosszabbit(t, p, r, L, beirt)
            bovitett += p2 != p
            r['tanuk'], eredmeny, hiba = tanuk(d, ok, kulcs, magyar_sor, M)
            if not hiba:
                r['regi_proba'], hiba = proba(d, ok, r, t, p2)
            if hiba:
                kimarad.setdefault(jk, (x, hiba))
                continue
            r['proveniencia'] = 'scope=KI23.5 %s %s sz%s | forras=adat/bdb_szakaszok.tsv@%s + %s/valtozas.tsv | ts=%s' % (
                x['csoport'], x['strong'], x['sorszam'], HASH, LISTA, TS)
            r['indok'] = '%s %s: %s' % (x['csoport'], x['strong'], x['indok'])
            keszek[ck, p] = (jk, r, eredmeny, p2)
    # ha a kísérőnek nincs tanúja, a fő cseréjével együtt marad nyitva (és fordítva)
    hiv = {(JI[k_]['strong'], int(JI[k_]['hiv'])): k_ for k_ in JI if JI[k_].get('hiv') not in (None, '')}
    for x in itt('igehely_osszes.tsv'):
        if x['csoport'] != 'KISERO':
            continue
        fo = [hiv.get((x['strong'], int(i))) for i in x['kiseret'].split(': ')[1].split('|')]
        sajat = hiv.get((x['strong'], int(x['hiv'])))
        parja = [k_ for k_ in [sajat] + fo if k_]
        baj = next((k_ for k_ in parja if k_ in kimarad), None)
        if baj:
            for k_ in parja:
                kimarad.setdefault(k_, (dict(csoport=k_[0], strong=k_[1], sorszam=k_[2], j_regi=k_[4], j_uj=k_[5]),
                                        'a kísérő és a fő csere együtt: %s' % kimarad[baj][1]))
    talalatok = {}
    tiltott(cellak, keszek, kimarad, talalatok)
    fej_var(cellak, keszek, kimarad)
    tilto_dontes(cellak, keszek, kimarad, talalatok)
    sorok, lista, parhoz = [], [], []
    for ck, L in cellak.items():
        t = eredeti[ck]
        m = t
        for p, x in L:                  # a `valtozas.tsv` sorrendje: cellánként hátulról előre
            if (ck, p) not in keszek or keszek[ck, p][0] in kimarad:
                continue
            jk, r, eredmeny, p2 = keszek[ck, p]
            h = helyek(m, r['regi'])
            r['elofordulas'] = '%d/%d' % (h.index(p2) + 1, len(h))
            r['cella_hash'] = sha1(t)
            sorok.append(r)
            parhoz.append((jk, r, m, p2))
            m = m[:p2] + r['uj'] + m[p2 + len(r['regi']):]
            c[x['csoport'], x['tabla'].split('/')[1]] += 1
            if eredmeny:
                tablak[eredmeny[0]].append(eredmeny[1])
            dl = D_LISTA.get(x['csoport'])
            if dl and any('@' in q.split('::')[0] for q in r['tanuk'].split(' ;; ')):
                lista.append([r['tabla'], r['kulcs'], r['mezo'], r['regi'], r['uj'], 'igazolt', dl])
    orokles_ellenorzes(cellak, keszek, set(kimarad))
    baj = csonk.maradek(vegso_cellak(cellak, keszek, set(kimarad)))
    assert not baj, ('könyvnév-csonk a végső listában', baj)
    nincs_par = magyar_parok(parhoz)
    assert not nincs_par, ('magyar sor angol pár nélkül', nincs_par)
    # az angol cellák elöl: a kapu a magyar sorhoz már elfogadott angol párt kér (a `k/n` cellánként értendő)
    parhoz.sort(key=lambda x: not x[1]['tabla'].endswith('bdb_szakaszok.tsv'))
    bem = ['adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv', LISTA + '/valtozas.tsv']
    lista_ir(parhoz, alap)
    ir('csere/kimaradt.tsv', 'a valtozas.tsv-ből a csere-listába nem került sorok', bem,
       ['csoport', 'strong', 'sorszam', 'regi', 'uj', 'ok'],
       [[x['csoport'], x['strong'], x['sorszam'], x['j_regi'], x['j_uj'], h] for x, h in kimarad.values()])
    nyitott_kimaradt([(x, h) for x, h in kimarad.values()])
    meres_md(M, len({(jk[1], jk[2], jk[4], jk[5]) for jk, r, _m, _p in parhoz
                     if jk[0] == 'SZSH' and 'SEFARIA_BDB_SZOREND@' in r['tanuk']}))
    fej = ['kulcs', 'strong', 'sorszam', 'regi', 'uj', 'sefaria_idezet', 'sefaria_fajl', 'vers', 'vers_idezet']
    for nev, L in sorted(tablak.items()):
        ir(nev, 'a mért tanúk soronkénti eredménye', bem, fej, [[x[o] for o in fej] for x in L])
    ir('egyenkent_atnezett.tsv', 'az 50 alatti vak mintát kiváltó, egyenként átnézett sorok (D86, D96, D95)', bem,
       ['tabla', 'kulcs', 'mezo', 'regi', 'uj', 'itelet', 'dontes'], lista)
    for k, n in sorted(c.items()):
        print('   ', *k, n)
    print('  sorok: %d, kimaradt jelölt: %d, hosszabb környezettel: %d' % (len(sorok), len(kimarad), bovitett))
    for x, h in kimarad.values():
        print('    KIMARADT %s %s sz%s %s → %s: %s' % (x['csoport'], x['strong'], x['sorszam'], x['j_regi'], x['j_uj'], h[:200]))
    return parhoz, alap


def lista_ir(parhoz, alap):
    os.makedirs(os.path.join(ITT, 'csere'), exist_ok=True)
    ir('csere/ki23_5.tsv', 'a KI23.5 beadható cseréi', ['adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv', LISTA + '/valtozas.tsv'],
       CSERE_FEJ, [[r[o] for o in CSERE_FEJ] for _jk, r, _m, _p in parhoz], 'alap=%s | lánc=bdb_igehely' % alap)


# ---------------------------------------------------------------- a nem héber cserék mért régi alakja (REGI_PROBA_ALAK.md)
MERES_TSV = 'regi_proba_meres.tsv'


def sorkulcs(r):
    return hashlib.sha1('\x1f'.join(r[o] for o in ('tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj')).encode('utf-8')).hexdigest()[:16]


def merve():
    """A lista a mért próbákkal: a nem héber cserék régi alakját a `regi_proba_meres.py` a kész listán méri meg. A `hibas` sor
    mezője a mérési tábla sorára mutat; amelyik nem mérhető és kézi ítélete sincs, kimarad (névvel nyitott), és a lista újraépül."""
    nem_mert = {}
    while True:
        parhoz, alap = futtat(nem_mert)
        subprocess.run([sys.executable, '-B', os.path.join(ITT, 'regi_proba_meres.py')], check=True)
        E = {x['sorkulcs']: x for x in itt(MERES_TSV)}
        sorok = [x for x in parhoz if 'nem_keresheto' in x[1]['regi_proba']]
        assert len(E) == len(sorok) and all(sorkulcs(x[1]) in E for x in sorok), 'a mérési tábla nem a listáé'
        uj = {}
        for jk, r, _m, _p in sorok:
            e = E[sorkulcs(r)]
            if e['eredmeny'] != 'hibas' and '::kezi:' not in r['regi_proba']:
                uj.setdefault(jk, 'a régi alak próbája %s: %s' % (
                    'szerint a mai jó' if e['eredmeny'] == 'jo' else 'nem mérhető', e['mit_mert']))
        if not uj:
            break
        nem_mert.update(uj)
    c = collections.Counter()
    for _jk, r, m, p in sorok:
        k = sorkulcs(r)
        if E[k]['eredmeny'] == 'hibas':
            r['regi_proba'] = 'hibas::%s::nem_keresheto: merve: %s/%s#%s' % (r['regi_proba'].split('::')[1], LISTA, MERES_TSV, k)
            baj = BO.regi_proba_baj(r, JEGYZEK, m, p)
            assert baj is None, (r['kulcs'], baj)
            c['mérve'] += 1
        else:
            c['kézi ítélet'] += 1
    lista_ir(parhoz, alap)
    print('  a nem héber cserék régi próbája: %s; nem mérhető, kimaradt jelölt: %d' % (dict(c), len(nem_mert)))


HASH = fajl_hash('adat/bdb_szakaszok.tsv')

if __name__ == '__main__':
    print('csere-lista')
    merve()
