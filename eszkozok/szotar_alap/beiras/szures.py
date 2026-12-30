"""F241-KU28.7: a Sefariával helyben igazolt javítások szűrése (a kivételek): szures.py <W>.

Kimenet: {id: (ok|None, adat)} a `valogat()` függvényből; a lista.py írja ki. TSV: split/join."""
import collections
import difflib
import hashlib
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

MAQQEF, RAFE = '\u05be', '\u05bf'
FAJTAK = ('egyeb', 'szorend', 'betucsere', 'rovidites_jel', 'kotojel', 'kieses', 'kodtoredek')

# Az ellenőr (MINTA_ELLENORZES.md, a repón kívül) által hibásnak, nem tökéletesnek vagy eldöntetlennek ítélt mintasorok.
ELLENOR = ('T426 '                                                              # észre nem vett rontás
           'T468 T316 T029 T451 T174 T199 '                                     # 70-es olvasat: nem tökéletes
           'T017 T102 T050 T135 T138 T133 T148 T127 T238 T047 T188 T284 T362 T290 T477 T143 T095 '  # további nem tökéletes
           'T079 T268 T449').split()                                            # nem eldönthető


# Az 1. adag javítóköre (független ellenőr, 2026-12-30): a jelzés tartománya vagy javaslata itt pótolva, a Sefaria szerint.
# id -> (a tartomány utáni, a `regi`-hez veendő szöveg, az `uj` vagy None: a javaslaté)
KEZI = {'L01620': (' בְּאֵר מַיִם חַיִּים גַּנִּים מַעְיַן', None),          # a fordított idézet maradéka kétszer adta a verset
        'L09013': (' נָהָר וְעַד לְמִנִּי יָבוֺא וְעָדֶיךָ', None),
        'L10179': ('', 'נָתַתָּה … נ׳ לְהִתְנוֺסֵס')}                        # a kihagyásjel a rövidítés előtt áll


def t(f):
    s = [x for x in open(f, encoding='utf-8', newline='').read().split('\n') if x and x[0] != '#']
    h = s[0].split('\t')
    return [dict(zip(h, x.split('\t'))) for x in s[1:]]


def helyben(cella, r):
    """a jelzés helye szóhatárig tágítva: (kezdet, vég, régi, új) — a helyhez_kot.py szerint"""
    k = int(r['kezdet'])
    v = k + int(r['hossz'])
    s, e = k, v
    while s > 0 and not cella[s - 1].isspace():
        s -= 1
    while e < len(cella) and not cella[e].isspace():
        e += 1
    return s, e, cella[s:e], cella[s:k] + r['javitas'] + cella[v:e]


def alap(s):
    """pontozás és ékezet nélkül"""
    return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c))


def heber_csupasz(s):
    return re.sub('[^\u05d0-\u05ea]', '', unicodedata.normalize('NFD', s))


HEB_SZO = re.compile('[\u05d0-\u05ea\u0591-\u05bd\u05bf\u05c1-\u05c7\u05f3\u05f4]+')


def maqqef_vesztes(regi, uj, sef):
    """(A) a javaslat kevesebb maqqéfot (vagy rafévá sérültet) tart meg; (B) a Sefaria maqqéffel köti, a javaslat nem."""
    if uj.count(MAQQEF) < regi.count(MAQQEF) + regi.count(RAFE):
        return True
    parok = set()
    for m in re.finditer('(%s)%s(?=(%s))' % (HEB_SZO.pattern, MAQQEF, HEB_SZO.pattern), sef):
        parok.add((heber_csupasz(m.group(1)), heber_csupasz(m.group(2))))
    if not parok:
        return False
    szavak = list(HEB_SZO.finditer(uj))
    for a, b in zip(szavak, szavak[1:]):
        koz = uj[a.end():b.start()]
        if MAQQEF not in koz and not koz.strip() and (heber_csupasz(a.group()), heber_csupasz(b.group())) in parok:
            return True
    return False


LATIN = re.compile(r'(?:[A-Za-z\u00c0-\u024f\u1e00-\u1eff\u02bc\u02be\u02bf][\u0300-\u036f]*)+')


def ekezet_elter(regi, uj, sef):
    """A javaslat megváltozott latin szava a Sefariában csak más hosszúságjellel / ékezettel áll."""
    nfc = lambda s: unicodedata.normalize('NFC', s).lower()
    sefa = collections.defaultdict(set)
    for w in LATIN.findall(unicodedata.normalize('NFC', sef)):
        sefa[alap(w).lower()].add(nfc(w))
    regik = {nfc(w) for w in LATIN.findall(unicodedata.normalize('NFC', regi))}
    for w in LATIN.findall(unicodedata.normalize('NFC', uj)):
        n = nfc(w)
        if n in regik:
            continue
        a = alap(w).lower()
        if a in sefa and n not in sefa[a]:
            return True
    return False


ERINTKEZIK = re.compile('[\u05d0-\u05ea\u0591-\u05c7][A-Za-z0-9]|[A-Za-z0-9][\u05d0-\u05ea]')


def osszetapad(regi, uj, sef):
    """héber betű és latin/szám (könyvnév) közt nincs hely; vagy két régi szó egyetlen olyan szóvá olvad, amely a
    Sefariában nem áll egy szóként (a szétszakadt szó Sefaria-igazolt összeillesztése nem tapasztás)"""
    if ERINTKEZIK.search(uj):
        return True
    r = regi.split()
    ujak = uj.split()
    csupasz = lambda w: re.sub(r'[\W_]', '', alap(w)).lower()
    sefa = {csupasz(w) for w in sef.split()}
    return any(a + b in ujak and a + b not in r and csupasz(a + b) not in sefa for a, b in zip(r, r[1:]))


def szam_torol(regi, uj):
    """számjegy tűnik el úgy, hogy a helyére sem betű, sem számjegy nem kerül (az „1.c.” → „l.c.” betűjavítás nem törlés)"""
    if not collections.Counter(c for c in regi if c.isdigit()) - collections.Counter(c for c in uj if c.isdigit()):
        return False
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, regi, uj, autojunk=False).get_opcodes():
        ki = sum(c.isdigit() for c in regi[i1:i2])
        be = sum(c.isalnum() for c in uj[j1:j2])
        if op != 'equal' and ki > be:
            return True
    return False


FUTAM = '[\u0591-\u05f4\ufb1d-\ufb4f ,;:()\\[\\].\u2026]*'
FUTAM_ELOTT, FUTAM_UTAN = re.compile(FUTAM + r'\Z'), re.compile(FUTAM)


def kettozes(cella, s, e, regi, uj, sef):
    """[héber szó], amelyet (legalább két betűvel) az `uj` hoz be, a `regi`-ben nem áll, de a cserével határos héber
    futamban már ott van: a javaslat a mellette álló szöveget is magában foglalja, a beírás megkettőzné. Nem jelez, ha
    az így előálló futam betűi egyben állnak a Sefariában (ott is kétszer van a szó)."""
    elott, utan = FUTAM_ELOTT.search(cella[:s]).group(), FUTAM_UTAN.match(cella[e:]).group()
    if heber_csupasz(elott + uj + utan) in heber_csupasz(sef):
        return []
    szavak = lambda x: collections.Counter(w for w in map(heber_csupasz, HEB_SZO.findall(unicodedata.normalize('NFD', x)))
                                           if len(w) > 1)
    futam = szavak(elott + ' ' + utan)
    return sorted(w for w in szavak(uj) - szavak(regi) if w in futam)


def valogat(W):
    L = {r['id']: r for r in t(W + '/naplok/SZOTAR_ALAP/olvaso/leletek.tsv')}
    H = {r['id']: r for r in t(W + '/naplok/SZOTAR_ALAP/olvaso/helyhez_kotott.tsv')}
    cel = {(r['strong'], r['sorszam']): r['szoveg'] for r in t(W + '/adat/bdb_szakaszok.tsv')}
    itel = {r['tid']: r for r in t(W + '/naplok/SZOTAR_ALAP/olvaso/minta_itelet.tsv') if r['csoport'] == 'minta'}
    rossz = {r['lelet']: 'mintaban_hibas' for r in itel.values() if r['kategoria'] != 'helyes'}
    for x in ELLENOR:
        rossz.setdefault(itel[x]['lelet'], 'ellenor_hibas_vagy_eldontetlen')
    ki = {}
    for i in sorted(H):
        r = L[i]
        if not (H[i]['allapot'].startswith('igazolt') and r['hely'] == 'egyszer' and r['fajta'] != 'igehely'):
            continue
        cella = cel[r['strong'], r['sorszam']]
        okok = []
        if hashlib.sha1(cella.encode('utf-8')).hexdigest()[:12] != r['cella_sha1']:
            okok.append('cella_hash_elter')
            ki[i] = dict(okok=okok, fajta=r['fajta'], strong=r['strong'], sorszam=r['sorszam'], s=0, e=0, regi='', uj='')
            continue
        k, h = int(r['kezdet']), int(r['hossz'])
        assert cella[k:k + h] == r['idezet'], (i, cella[k:k + h], r['idezet'])
        s, e, regi, uj = helyben(cella, r)
        if i in KEZI:
            tobb, uj_kezi = KEZI[i]
            assert cella[e:e + len(tobb)] == tobb, (i, cella[e:e + len(tobb)])
            e, regi, uj = e + len(tobb), regi + tobb, uj_kezi or uj
        sef = H[i]['sefaria_idezet']
        if r['fajta'] == 'kodtoredek':
            okok.append('kodtoredek')
        if i in rossz:
            okok.append(rossz[i])
        if maqqef_vesztes(regi, uj, sef):
            okok.append('maqqef_vesztes')
        if ekezet_elter(regi, uj, sef):
            okok.append('ekezet_elter')
        if osszetapad(regi, uj, sef):
            okok.append('osszetapad')
        if szam_torol(regi, uj):
            okok.append('szam_torol')
        if uj.count('\U0001d50a') > regi.count('\U0001d50a'):
            okok.append('g_jel')
        if kettozes(cella, s, e, regi, uj, sef):
            okok.append('kettozes')
        if regi == uj:
            okok.append('nincs_valtozas')
        ki[i] = dict(okok=okok, fajta=r['fajta'], strong=r['strong'], sorszam=r['sorszam'], s=s, e=e, regi=regi, uj=uj,
                     idezet=sef, rid=H[i]['sefaria_rid'])
    # átfedés: ugyanabban a cellában két (bármely, a medencébe tartozó) javítás szóhatárig tágított tartománya metszi egymást
    cellak = collections.defaultdict(list)
    for i, x in ki.items():
        cellak[x['strong'], x['sorszam']].append(i)
    for ids in cellak.values():
        ids.sort(key=lambda i: (ki[i]['s'], ki[i]['e']))
        veg, elozo = -1, None
        for i in ids:
            x = ki[i]
            if x['s'] < veg:
                for j in (elozo, i):
                    if 'atfedes' not in ki[j]['okok']:
                        ki[j]['okok'].append('atfedes')
            if x['e'] > veg:
                veg, elozo = x['e'], i
    return ki, cel


if __name__ == '__main__':
    ki, _ = valogat(sys.argv[1])
    print('medence', len(ki))
    elso = collections.Counter(x['okok'][0] if x['okok'] else 'bent' for x in ki.values())
    osszes = collections.Counter(o for x in ki.values() for o in x['okok'])
    print('elso ok', dict(elso))
    print('minden ok', dict(osszes))
    print('bent fajtankent', dict(collections.Counter(x['fajta'] for x in ki.values() if not x['okok'])))
    for o in ('maqqef_vesztes', 'ekezet_elter', 'osszetapad', 'szam_torol', 'kettozes'):
        S = [x for x in ki.values() if o in x['okok'] and x['fajta'] != 'kodtoredek']
        print(o, len(S), dict(collections.Counter(x['fajta'] for x in S)))
        for x in S[:int(sys.argv[2]) if len(sys.argv) > 2 else 8]:
            print('   ', x['fajta'], repr(x['regi']), '->', repr(x['uj']))
