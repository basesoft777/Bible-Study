#!/usr/bin/env python
"""ARCHÍV, egyszeri migráció (F241-BDB1, 2026-12-22): a beolvasztás második lépése, az első (`beolvaszt.py`, `beolvaszt_hu.py`)
ellenőrzésének leleteivel. Újra nem fut (a kimenete az adat); fogyasztó nem importálja.

  1. SORREND_2: az első lépés alak szerinti kiterjesztése egy fordított futam egy RÉSZÉT cserélte (Bír 14:9 „ואבל וילך הלוך”): az egész
     futam a héber Biblia versének szórendjére áll (a vers a tétel mellett); az angol és a magyar szövegben.
  2. BETU_2: H4480/30 (Ezsd 9:11 מִפֶּה אֶל־פֶּה): a megjelenítés eddig javította, az első lépés kihagyta.
  3. maqqéf: a megjelenítés futó szabálya (`maqqef_javit`, `maqqef_alef_javit`) helyett a bontás az adatba kerül, de csak
     tanúval: (a) a szópár a TAHOT-ban vagy a Sefaria BDB-szövegében egymás mellett áll; (b) az első tag a TAHOT-ban maqqéffel
     kötött szó, és az egybeírt alak nem létező szó; (c) mindkét tag létező szó, az egybeírt alak nem; (d) kötött első tag és
     rövidítés (geres). Különben a nyers (rafés) alak marad (H0643 אַפַּדְֿנוֹ: egy szó).
  4. belso_fejek: a hosszváltozástól elcsúszott eltolások.
  5. a `hivatkozas_kezi` 28 versének magyar párja; a Jer 16:10 típusú könyvfeloldás (KONYV_2, TAHOT-tanúval), a TSV-ben is.
  6. H0127, H7843: a kiesett arab és etióp szó a Sefaria BDB-szövegéből (a `bdb_sefaria_csere.KIVETEL` feloldása), a TSV-ben is.
  7. a jelölt-sorok külön táblába: adat/bdb_forras_jelolt.tsv; a javítótábla az archívumba (git mv, a hívó).

  python archivum/bdb_egyreteg/beolvaszt_2.py [--ir]
TSV: split('\\t') / '\\t'.join, csv modul nélkül.
"""
import collections
import hashlib
import json
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(ITT))
sys.path.insert(0, ITT)
import bdb_rovidites as R  # noqa: E402  (a befagyasztott régi modul)

EN_UT = os.path.join(GYOKER, 'adat', 'bdb_szakaszok.tsv')
HU_UT = os.path.join(GYOKER, 'adat', 'forditasok.tsv')
TSV_UT = os.path.join(GYOKER, 'konkordancia', 'BDB_teljes_unabridged.tsv')
JAV_UT = os.path.join(GYOKER, 'adat', 'bdb_forras_javitas.tsv')
JEL_UT = os.path.join(GYOKER, 'adat', 'bdb_forras_jelolt.tsv')
NAPLO = os.path.join(GYOKER, 'naplok', 'BDB_BEOLVASZTAS_2_2026-12-22.tsv')
TAHOT = os.path.join(GYOKER, 'konkordancia', 'TAHOT_kivonat.tsv')
SEFARIA = 'D:/pardes_tanu/bdb/api'
MEGJ = 'F241-BDB1/2: a javítás beolvasztva (2026-12-22)'

nfd = lambda t: unicodedata.normalize('NFD', t)
VEG = str.maketrans('ךםןףץ', 'כמנפצ')


def pont(t):
    """A pontozott alak kulcsa: betűk (záró alak nélkül) és magánhangzók; dages, rafe, kantilláció, maqqéf nélkül."""
    return ''.join(c for c in nfd(t) if 'א' <= c <= 'ת' or '\u05b0' <= c <= '\u05bb').replace('\u05ba', '\u05b9').translate(VEG)


vaz = lambda t: ''.join(c for c in nfd(t) if 'א' <= c <= 'ת')
SZO = re.compile('[א-ת\ufb1d-\ufb4f][א-ת\ufb1d-\ufb4f\u0591-\u05bd\u05bf-\u05c7]*')

# (Strong, sorszám, a mostani futam mássalhangzó-váza, a helyes sorrend a mostani tagok indexeivel, a vers)
# a „׳” a célban a rövidítés után áll
SORREND_2 = [
    ('H1697', '19', 'בדברי דויד הלל', '2 0 1', '2Krón 29:30'),
    ('H1697', '30', 'דברי על ספר ויתר דברי הימים', '3 0 … 1-2 4 5', '1Kir 14:29'),
    ('H3820', '12', 'אל לב השיב', '2 0 1', 'Ézs 44:19'),
    ('H4100', '15', 'אמרים מה אתם לכם אעשה', '1 2 0 4 3', '2Sám 21:4'),
    ('H5769', '13', 'עד ע אות', "2 0 1'", '5Móz 28:46'),
    ('H8147', '10', 'שנים עשר ביום יום', '2 0 1 3', '4Móz 7:78'),
    ('H1980', '21', 'ואבל וילך הלוך', '1 2 0', 'Bír 14:9'),
    ('H1980', '21', 'וקרב חלוך וילך', '2 1 0', '2Sám 18:25'),
    ('H1980', '21', 'וגדל וילך הלוך', '1 2 0', '1Móz 26:13'),
    ('H7812', '11', 'אפים ארצה כרע', '2 0 1', '2Krón 7:3'),
    ('H5973', '29', 'מעם י סבה היתה כי', "4 3 2 0 1'", '1Kir 12:15'),
    ('H1961', '36', 'לא נ כמהו אשר תסף לא וכמהו', "3 2 0 1' 6 5 4", '2Móz 11:6'),
    ('H4210', '2', 'מ שיר לבני קרח', "1 0' 2 3", 'Zsolt 88:1'),
    ('H6654', '2', 'מוה מצד ההר', '1 2 0', '1Sám 23:26'),
]
# (Strong, sorszám, a hibás igehely, a helyes, hányadik előfordulás a magyar szövegben)
HU_HIV = [
    ('H0215', '7', '42:24', '41:24', 1), ('H1004', '17', '2Krón 10:20', '1Kir 12:20', 1), ('H1004', '17', '2Krón 10:26', '1Kir 12:26', 1),
    ('H1369', '3', '2Móz 9:16', 'Préd 9:16', 1), ('H1389', '5', 'Józs 4:18', 'Jóel 4:18', 1), ('H2530', '9', '5Móz 10:3', 'Dán 10:3', 1),
    ('H3032', '3', 'Józs 4:3', 'Jóel 4:3', 1), ('H3063', '11', 'Jóel 4:30', 'Jóel 4:20', 1), ('H3603', '10', '2Kir 9:14', '1Kir 9:14', 1),
    ('H3808', '18', '1Móz 13:19', '1Móz 13:9', 1), ('H4103', '4', '1Sám 22:5', 'Ézs 22:5', 1), ('H4480', '36', '1Kir 32:47', '5Móz 32:47', 1),
    ('H4480', '20', '1Sám 24:28', '1Sám 14:28', 1), ('H5186', '13', '2Sám 9:15', '2Sám 19:15', 1), ('H5193', '5', '2Sám 17:10', '2Sám 7:10', 1),
    ('H5352', '9', 'Józs 4:21', 'Jóel 4:21', 1), ('H5591', '2', 'Jóel 1:4', 'Jón 1:4', 1), ('H5930', '3', '2Móz 29:28', '2Móz 29:18', 1),
    ('H6605', '12', '2Móz 39:9', '2Móz 39:6', 1), ('H7043', '13', '2Móz 21:27', '2Móz 21:17', 1), ('H7121', '33', '2Sám 18:16', '2Sám 18:18', 1),
    ('H7585', '10', 'Péld 25:11', 'Péld 15:11', 1), ('H7725', '50', '3Móz 5:33', '3Móz 5:23', 1), ('H8034', '7', '26:35', '26:25', 1),
    ('H8319', '2', '3Móz 2:15', 'JSir 2:15', 1), ('H8414', '4', '49:19', '49:4', 1),
]
KONYV_2 = [('H2403', '5', '16:10; Jer 16:18', 'Jer 16:10; 16:18', 'TAHOT: a H2403 a Jer 16:10-ben áll, az Ézs 16:10-ben nem')]
ROKON_2 = [('H0127', 'arab', 'Arabic', ['أَدَمَة', 'دَمَّ']), ('H7843', 'arab', 'Arabic', ['سَحَتَ']), ('H7843', 'etióp', 'Ethiopic', ['ሰሐጠ'])]


def olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return f.read().split('\n')


def tahot():
    versek = collections.OrderedDict()
    for s in olvas(TAHOT)[1:]:
        p = s.split('\t')
        if len(p) > 3:
            versek.setdefault(p[0], []).append((p[1], p[2], p[3]))
    szo, par, kotott, pontos = set(), set(), set(), set()
    for toks in versek.values():
        w, p, elo, elop = [], [], '', ''
        for st, alak, kiejt in toks:
            a = vaz(alak)
            if re.match(r'H900[1-9]$|H9010$', st):
                elo, elop = elo + a, elop + pont(alak)
                continue
            if st.startswith('H90') and w:
                w[-1] += a
                p[-1] += pont(alak)
            else:
                w.append(elo + a)
                p.append(elop + pont(alak))
                elo = elop = ''
            if kiejt.rstrip().endswith('-'):
                kotott.add(w[-1])
        szo.update(w)
        pontos.update(p)
        par.update(zip(w, w[1:]))
    return szo, par, kotott, pontos


def sefaria():
    szo, par = set(), set()

    def lap(x):
        if isinstance(x, dict):
            for v in x.values():
                yield from lap(v)
        elif isinstance(x, list):
            for v in x:
                yield from lap(v)
        elif isinstance(x, str):
            yield x
    for f in os.scandir(SEFARIA):
        with open(f.path, encoding='utf-8') as g:
            try:
                v = json.load(g)
            except ValueError:
                continue
        for e in v if isinstance(v, list) else []:
            if not str(e.get('parent_lexicon', '')).startswith('BDB'):
                continue
            t = nfd(re.sub(r'<[^>]+>', '', ' '.join(lap(e.get('content', {}))))).replace('־', ' ').replace('׳', ' ')
            for fut in re.split(r'[^\u0590-\u05ff\s]+', t):
                w = [vaz(m.group(0)) for m in SZO.finditer(fut)]
                szo.update(w)
                par.update(zip(w, w[1:]))
    return szo, par


class Maqqef:
    ALCA = '\u05c4'                      # ideiglenes jel a nem vizsgált rafék helyén (jel, de nem rafe)

    def __init__(self):
        self.tszo, tpar, self.kotott, self.pontos = tahot()
        sszo, spar = sefaria()
        self.tpar, self.szo, self.par = tpar, self.tszo | sszo, tpar | spar
        self.stat, self.marad = collections.Counter(), collections.Counter()
        self.memo = {}

    def jo(self, bal, jobb, geres, egyben):
        if (bal, jobb) in self.tpar:
            return 'szopar'
        if not geres and egyben in self.pontos:   # a TAHOT-ban egy szó, szópárként nem áll (H0643 אַפַּדְנוֹ)
            return ''
        if (bal, jobb) in self.par:
            return 'szopar'
        egy = (bal.translate(VEG) + jobb) in self.szo or (bal + jobb) in self.szo
        if geres and bal in self.kotott:
            return 'rovidites'
        if not egy and bal in self.kotott and jobb:
            return 'kotott'
        if not egy and len(bal) > 1 and len(jobb) > 1 and bal in self.szo and jobb in self.szo:
            return 'ket_szo'
        return ''

    def javit(self, t, naplo=None):
        """A rafe- és az álef-maqqéfek egyenként, tanúval; a nem igazolt hely nyers marad."""
        if not t or (R.RAFE not in t and 'א' not in t):
            return t
        assert self.ALCA not in t or R.RAFE not in t, 'U+05C4 a szövegben'
        i = 0
        while True:
            i = t.find(R.RAFE, i)
            if i < 0:
                break
            if t[i + 1:i + 2] == '\u05c5':          # „ׅ” = a záró zárójel hibás kódja: „(אֶל־) וישלח”, a maqqéf nem köt át rajta
                i += 1
                continue
            maszk = t[:i].replace(R.RAFE, self.ALCA) + R.RAFE + t[i + 1:].replace(R.RAFE, self.ALCA)
            u = R.maqqef_javit(maszk)
            if u != maszk:
                t2 = self._ha_jo(t, u.replace(self.ALCA, R.RAFE) if self.ALCA not in t else u, 'rafe', naplo)
                if t2 != t:
                    t = t2
                    continue
            i += 1
        poz = 0
        while True:
            m = R._MQ_ALEF.search(t, poz)
            if not m:
                return t
            u = t[:m.end() - 1] + R.MAQQEF + t[m.end():]
            t2 = self._ha_jo(t, u, 'alef', naplo)
            poz = m.end()
            t = t2

    def _ha_jo(self, t, u, fajta, naplo):
        k = next(i for i, (a, b) in enumerate(zip(t, u)) if a != b)
        q = u.find(R.MAQQEF, max(0, k - 1))
        b0 = max((m.end() for m in re.finditer('[^\u0591-\u05bd\u05bf-\u05c7א-ת\ufb1d-\ufb4f]', u[:q])), default=0)
        e = re.match('[א-ת\ufb1d-\ufb4f\u0591-\u05bd\u05bf-\u05c7]*', u[q + 1:]).end() + q + 1
        bal, jobb = vaz(u[b0:q]), vaz(u[q + 1:e])
        # a következő rafés betű a harmadik szó eleje lehet: a jobb tag odáig is vizsgálandó (מִפֶּה־אֶל־פֶּה)
        r = re.search('[א-ת][\u05b0-\u05bd\u05c1\u05c2]*[%s%s]' % (R.RAFE, self.ALCA), u[q + 2:e])
        rovid = u[q + 1:q + 2 + r.start()] if r else ''
        ok = self.jo(bal, jobb, u[e:e + 1] == '׳', pont(u[b0:e])) or (rovid and self.jo(bal, vaz(rovid), False, pont(u[b0:e])))
        self.stat[fajta + ':' + (ok or 'nem igazolt, nyers marad')] += 1
        if not ok:
            self.marad[u[b0:e]] += 1
            return t
        if naplo is not None:
            naplo.append(u[b0:e])
        return u


def sorrend_2(t, minta, cel):
    """A futam (a `minta` váz-sorozata, a tagok közt csak szóköz, maqqéf, geres, „֗”) a `cel` sorrendjében; (új szöveg, darab)."""
    tagok = minta.split(' ')
    m = list(SZO.finditer(t))
    m = [x for x in m if vaz(x.group(0))]
    db, i = 0, 0
    ki, veg = [], 0
    while i + len(tagok) <= len(m):
        ab = m[i:i + len(tagok)]
        if [vaz(x.group(0)) for x in ab] == tagok and all(
                re.fullmatch('[\\s־׳\u0597…]*', t[a.end():b.start()]) for a, b in zip(ab, ab[1:])):
            a, e = ab[0].start(), ab[-1].end()
            # a futamhoz tapadó geres a futam része
            if t[a - 1:a] == '׳' and tagok[0] in ('מ', 'ע', 'י', 'נ'):
                a -= 1
            if t[e:e + 1] == '׳' and len(tagok[-1]) == 1:
                e += 1
            uj = []
            for c in cel.split(' '):
                if c == '…':
                    uj.append('\u0597\u0597\u0597')
                    continue
                g = c.endswith("'")
                x = '־'.join(ab[int(n)].group(0) for n in c.rstrip("'").split('-'))
                uj.append(x + ('׳' if g else ''))
            ki.append(t[veg:a] + ' '.join(uj))
            veg = e
            db += 1
            i += len(tagok)
        else:
            i += 1
    return ''.join(ki) + t[veg:], db


def csere_n(t, regi, uj, k):
    poz = [m.start() for m in re.finditer(r'(?<![\d:\w])' + re.escape(regi) + r'(?![\d])', t)]
    if len(poz) < k:
        return t, 0
    p = poz[k - 1]
    return t[:p] + uj + t[p + len(regi):], 1


def rokon(t, nev, szavak):
    db = 0
    for sz in szavak:
        t, n = re.subn(r'(\b%s) \[…\]' % nev, lambda m: m.group(1) + ' ' + sz, t, count=1)
        db += n
    return t, db


def fej_igazit(regi, uj, bf):
    """A `belso_fejek` eltolásai az új szövegre: a jel eredetihez legközelebbi előfordulása."""
    ki, valt = [], 0
    for x in (bf or '').split(';'):
        if not x:
            continue
        e, jel, ut = x.split('|', 2)
        e = int(e)
        if not uj[e:].startswith(jel):
            hely = [m.start() for m in re.finditer(re.escape(jel), uj)]
            if not hely:
                raise SystemExit('HIBA: a belső fej nincs a szövegben: %r' % x)
            e = min(hely, key=lambda p: abs(p - e))
            valt += 1
        ki.append('%d|%s|%s' % (e, jel, ut))
    return ';'.join(ki), valt


def main():
    ir = '--ir' in sys.argv
    mq = Maqqef()
    stat, naplo = collections.Counter(), []
    sorok = olvas(EN_UT)
    fej = sorok[2].split('\t')
    ix = {c: i for i, c in enumerate(fej)}
    strong, sz, szov, er, bf = (ix[c] for c in ('strong', 'sorszam', 'szoveg', 'eredet', 'belso_fejek'))
    if any('maqqef' in s.split('\t')[er] for s in sorok[3:] if s):
        raise SystemExit('HIBA: a második lépés már lefutott')
    en_uj, valtozott, hash_regi = {}, set(), {}
    for n, s in enumerate(sorok[3:], 3):
        if not s:
            continue
        m = s.split('\t')
        st, k, t0 = m[strong], m[sz], m[szov]
        t, oszt = t0, set()

        def jegyez(osztaly, regi, uj, indok, st=st, k=k):
            naplo.append(('en', st, k, osztaly, regi, uj, indok))
        if (st, k) == ('H4480', '30'):
            i = t.find('Ezra 9:11 ')
            j = t.find(';', i)
            resz = t[i:j]
            uj = resz[:10] + 'מִ' + resz[12:].replace('מ', 'פ') if vaz(resz) == 'ממהאלמה' else None
            if uj is None:
                raise SystemExit('HIBA: H4480/30: %r' % resz)
            t = t[:i] + uj + t[j:]
            oszt.add('pe_mem')
            stat['en_betu_2'] += 1
            jegyez('pe_mem', resz, uj, 'Ezsd 9:11 מִפֶּה אֶל־פֶּה (TAHOT)')
        t_mq, nm = t, []
        t = mq.javit(t, nm)
        if t != t_mq:
            oszt.add('maqqef')
            for x in nm:
                jegyez('maqqef', x.replace('־', ''), x, 'a rafe/álef helyén maqqéf, tanúval')
        for a, b, minta, cel, vers in SORREND_2:
            if (a, b) == (st, k):
                t2, db = sorrend_2(t, minta, cel)
                if db != 1:
                    raise SystemExit('HIBA: SORREND_2 %s/%s %s: %d találat' % (st, k, minta, db))
                t = t2
                oszt.add('heber_sorrend')
                stat['en_sorrend_2'] += 1
                jegyez('heber_sorrend', minta, cel, 'a teljes futam a héber Biblia szórendjében (%s)' % vers)
        for a, b, regi, uj, indok in KONYV_2:
            if (a, b) == (st, k):
                if t.count(regi) != 1:
                    raise SystemExit('HIBA: KONYV_2 %s/%s' % (a, b))
                t = t.replace(regi, uj)
                oszt.add('hivatkozas')
                stat['en_konyv_2'] += 1
                jegyez('hivatkozas', regi, uj, indok)
        for a, _hu, en, szavak in ROKON_2:
            if a == st and '[…]' in t:
                t, db = rokon(t, en, szavak)
                if db:
                    oszt.add('rokon_szo')
                    stat['en_rokon'] += db
                    jegyez('rokon_szo', '[…]', ' '.join(szavak), 'a kiesett szó a Sefaria BDB-szövegéből (konkordancia/BDB_rokon_irasok.tsv)')
        m[bf], v = fej_igazit(t0, t, m[bf])
        stat['belso_fej_igazitva'] += v
        if t != t0 or v:
            regi_o = set() if m[er] == 'nyers' else set(m[er].split(':', 1)[1].split(','))
            m[szov] = t
            if t != t0:
                m[er] = 'javitott:' + ','.join(sorted(regi_o | oszt))
                stat['en_sor'] += 1
                valtozott.add((st, k))
            sorok[n] = '\t'.join(m)
        jel = m[ix['jel']]
        en_uj[(st, k)] = ' '.join(x for x in (jel, t) if x)
        hash_regi[(st, k)] = hashlib.sha1(' '.join(x for x in (jel, t0) if x).encode('utf-8')).hexdigest()
    print('angol:', dict(stat), '\nmaqqéf:', dict(mq.stat), '\nnyers marad (példa):', mq.marad.most_common(60))
    # --- a nyers TSV (a jelentéspont-tábla és az olvasó `teljes` alapja): a könyvfeloldás és a kiesett szavak
    tsv = olvas(TSV_UT)
    tsv_hash = {}
    for n, s in enumerate(tsv):
        m = s.split('\t')
        if len(m) < 3 or m[0] not in ('H2403', 'H0127', 'H7843'):
            continue
        t0 = m[2]
        for a, _b, regi, uj, _i in KONYV_2:
            if a == m[0]:
                assert m[2].count(regi) == 1, a
                m[2] = m[2].replace(regi, uj)
        for a, _hu, en, szavak in ROKON_2:
            if a == m[0]:
                m[2], db = rokon(m[2], en, szavak)
                stat['tsv_rokon'] += db
        tsv_hash[m[0]] = (hashlib.sha1(t0.encode()).hexdigest(), hashlib.sha1(m[2].encode()).hexdigest())
        tsv[n] = '\t'.join(m)
    # --- a magyar fordítás
    hsor = olvas(HU_UT)
    hf = {c: i for i, c in enumerate(hsor[1].split('\t'))}
    hstat, hiv_kesz = collections.Counter(), collections.Counter()
    mq.stat.clear()
    hash_en = {k: hashlib.sha1(v.encode('utf-8')).hexdigest() for k, v in en_uj.items()}
    for n, s in enumerate(hsor[2:], 2):
        m = s.split('\t')
        if not s or m[hf['szotar']] != 'BDB' or m[hf['mezo']] != 'forditas_hu':
            continue
        st, js, t0 = m[hf['strong']], m[hf['jelentes_szam']], m[hf['forditas_hu']]
        t = t0
        szk = js[2:] if js.startswith('sz') else None
        if st == 'H4480' and szk in ('30', None):
            i = t.find('Ezsd 9:11 ')
            if i >= 0:
                j = re.search('[;,.]', t[i + 10:]).start() + i + 10
                resz = t[i:j]
                if vaz(resz) == 'ממהאלמה':
                    t = t[:i] + resz[:10] + 'מִ' + resz[12:].replace('מ', 'פ') + t[j:]
                    hstat['betu_2'] += 1
                else:
                    print('H4480 magyar Ezsd 9:11:', resz)
        t = mq.javit(t)
        for a, b, minta, cel, vers in SORREND_2:
            if a == st and szk in (b, None):
                t, db = sorrend_2(t, minta, cel)
                hstat['sorrend_2'] += db
                if db:
                    naplo.append(('hu', st, js, 'heber_sorrend', minta, cel, vers))
        if m[hf['allapot']] != 'elavult':
            for a, b, regi, uj, k in HU_HIV:
                if a == st and szk in (b, None):
                    t, db = csere_n(t, regi, uj, k)
                    hiv_kesz[(a, b, regi)] += db
                    if db:
                        naplo.append(('hu', st, js, 'hivatkozas_kezi', regi, uj, 'a magyar szöveg az angol javított verséhez'))
        for a, b, regi, uj, indok in KONYV_2:
            if a == st and szk in (b, None):
                hstat['konyv_2'] += t.count(regi)
                t = t.replace(regi, uj)
        for a, hu, _en, szavak in ROKON_2:
            if a == st:
                t, db = rokon(t, hu, szavak)
                hstat['rokon'] += db
        uj_hash = m[hf['forras_hash']]
        if szk is not None and (st, szk) in valtozott:
            if uj_hash == hash_regi[(st, szk)]:          # csak a friss sor kap új hash-t; az elavult elavult marad
                uj_hash = hash_en[(st, szk)]
            else:
                hstat['nem_friss_hash'] += 1
        elif szk is None and st in tsv_hash and uj_hash == tsv_hash[st][0]:
            uj_hash = tsv_hash[st][1]
            hstat['teljes_hash'] += 1
        if t != t0 or uj_hash != m[hf['forras_hash']]:
            hstat['sor'] += 1
            m[hf['forditas_hu']], m[hf['forras_hash']] = t, uj_hash
            mj = m[hf['megjegyzes']]
            m[hf['megjegyzes']] = (mj + '; ' if mj else '') + MEGJ
            hsor[n] = '\t'.join(m)
    print('magyar:', dict(hstat), '\nmaqqéf:', dict(mq.stat))
    print('magyar igehely, nem talált:', [k for k in ((a, b, r) for a, b, r, _u, _k in HU_HIV) if hiv_kesz[k] != 1])
    # --- a jelölttábla
    jsor = olvas(JAV_UT)
    jf = jsor[2].split('\t')
    ai, fa, ja = jf.index('allapot'), jf.index('forras_alak'), jf.index('javitott_alak')
    jel = []
    for s in jsor[3:]:
        m = s.split('\t')
        if s and m[ai] in ('jelolt_marad', 'valodi_mem', 'valodi_sorrend'):
            m[fa], m[ja] = mq.javit(m[fa]), mq.javit(m[ja])      # a jelölt alakja a gondozott szöveg alakja
            jel.append('\t'.join(m))
    print('jelölt:', len(jel), collections.Counter(s.split('\t')[ai] for s in jel))
    if ir:
        for ut, tart in ((EN_UT, sorok), (HU_UT, hsor), (TSV_UT, tsv)):
            with open(ut, 'w', encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(tart))
        with open(JEL_UT, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(['# JELÖLT, NEM JAVÍTÁS (F241-BDB1, 2026-12-22): a BDB-szöveg gyanús vagy megvizsgált helyei, amelyekhez nincs '
                               'igazolt javítás. Megjelenítő és lapgenerátor nem olvassa; a javítás helye az adat/bdb_szakaszok.tsv.',
                               '# forras: adat/bdb_forras_javitas.tsv (archivum/bdb_egyreteg/) jelolt_marad / valodi_mem / valodi_sorrend '
                               'sorai; a készítő: archivum/bdb_egyreteg/forras_javit.py', jsor[2]] + jel) + '\n')
        with open(NAPLO, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(['# IMPORT-NAPLÓ 2 (F241-BDB1, 2026-12-22; archivum/bdb_egyreteg/beolvaszt_2.py). Fogyasztó nem olvassa.',
                               '\t'.join(('nyelv', 'strong', 'hely', 'osztaly', 'regi', 'uj', 'indok'))] + ['\t'.join(x) for x in naplo]) + '\n')
        print('írva')
    return 0


if __name__ == '__main__':
    sys.exit(main())
