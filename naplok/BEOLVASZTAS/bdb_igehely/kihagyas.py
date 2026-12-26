"""kihagyas.py — a kihagyásjel („֗֗֗”, a Sefaria szövegében „…”) megtartása a KI23.5 cseréiben (F241; írás nélkül).

A `szorend.py` a javasolt rendet a jel nélkül adja. A kapitány döntése (2026-12-25, a D79-cel egyezően): a jel megmarad, a mai
alakjában, a Sefaria szerinti helyén. A `javit` a cserék `uj` mezőjét egészíti ki; a jelöltek (`j_uj`, az ítéletek kulcsa)
változatlanok. A hely géppel: az új szósor a szócikk Sefaria-szövegében, közte és közvetlenül utána ugyanannyi „…”, mint a régi
alakban a jel, és csak egyféle elrendezés; különben a `kihagyas_kezi.tsv` soronkénti, indokolt helye dönt. Ha a kézi hely a
gépivel ellenkezik, a futás megáll. Hely nélkül a csere kikerül (nyitott).
Tapadt jel (héber betűhöz, ponthoz vagy ׳ elé tapad az új alakban; `tapad`): a jelet le kell venni, és a gépi hely teszi
vissza önállóan; hely nélkül a csere kikerül.
Kimenet: `kihagyas_hely.tsv` (minden kiegészített hely, a bizonyító idézettel)."""
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

from kozos import MAKKEF, betu, ir, itt, sefaria, sima, snum, strongok

JEL = re.compile('\u0597{2,}|…|\\.{2,}')
_ONALLO = re.compile('(?:\u0597{2,}|…|\\.{2,})$')
_TOK = re.compile('(?P<w>[\u0591-\u05bd\u05bf-\u05f4]+)|(?P<e>…|\\.{2,})|(?P<x>[^\\s\u05be]+)')


TAPADT_JEL = re.compile('\u0597{2,}')


def jelek(t):
    return JEL.findall(t)


def tapad(t):
    """A nem önálló jelek: (egyezés, elöl tapad?, hátul tapad?). Tapad: héber jel (betű, pont) vagy ׳ áll mellette."""
    ki = []
    for m in TAPADT_JEL.finditer(t):
        a = t[m.start() - 1] if m.start() else ' '
        b = t[m.end()] if m.end() < len(t) else ' '
        h = lambda x: '\u0591' <= x <= '\u05f4' and x != '\u05be'
        if h(a) or h(b):
            ki.append((m, h(a), h(b)))
    return ki


def _szavak(uj):
    """[(betűk, a szóköz szerinti token sorszáma)]; a kötőjeles alak több szó, egy token."""
    return [(betu(r), i) for i, w in enumerate(uj.split()) for r in w.split(MAKKEF) if betu(r)]


def gepi_hely(strong, uj, n):
    """→ (a jelek helye: a hányadik token elé [len = a végére], fájl, idézet) vagy None, ha nincs egyetlen egyező elrendezés."""
    W = _szavak(uj)
    db, talalt = len(uj.split()), {}
    for s in sorted(strongok(strong)):
        for _rid, _cim, nyers, fajl in sefaria().get(s, []):
            t = sima(nyers)
            T = [(m.lastgroup, betu(m.group()) if m.lastgroup == 'w' else m.group(), m.start(), m.end()) for m in _TOK.finditer(t)]
            for a in range(len(T)):
                if T[a][0] != 'w' or T[a][1] != W[0][0]:
                    continue
                hely, k, i = [], 0, a
                while i < len(T) and k < len(W):
                    if T[i][0] == 'e':
                        hely.append(W[k][1])
                    elif T[i][0] == 'w' and T[i][1] == W[k][0]:
                        k += 1
                    else:
                        break
                    i += 1
                if k < len(W):
                    continue
                while i < len(T) and T[i][0] == 'e' and len(hely) < n:
                    hely.append(db)
                    i += 1
                if len(hely) == n:
                    talalt.setdefault(tuple(hely), (fajl, t[T[a][2]:T[i - 1][3]].replace('\n', ' ')))
    if len(talalt) != 1:
        return None
    (hely, (fajl, idezet)), = talalt.items()
    return hely, fajl, idezet


def beszur(uj, hely, jel):
    """A `jel` jelei az `uj` tokenjei elé (a `len` hely: a végére), a mai jellel."""
    tok, ki, k = uj.split(' '), [], 0
    for i in range(len(tok) + 1):
        while k < len(hely) and hely[k] == i:
            ki.append(jel[k])
            k += 1
        ki += tok[i:i + 1]
    assert k == len(hely), (uj, hely)
    return ' '.join(ki)


def _kezi_hely(x):
    """A kézi `uj_jellel` alak jeleinek helye; a jel nélküli szövegnek betűre az `uj`-nak kell lennie."""
    hely, i, marad = [], 0, []
    for w in x['uj_jellel'].split(' '):
        if _ONALLO.match(w):
            hely.append(i)
        else:
            marad.append(w)
            i += 1
    assert ' '.join(marad) == x['uj'], ('kihagyas_kezi.tsv: a jelen kívül is eltér', x)
    return tuple(hely)


def javit(cellak):
    """A jelet vesztő cserék kiegészítése. → [(cella, a sor jelöltje)]: a hely nélkül maradt cserék (a hívó veszi ki)."""
    kezi = {(x['strong'], x['sorszam'], x['regi'], x['uj']): x for x in itt('kihagyas_kezi.tsv')}
    ki, nincs, memo, hasznalt = [], [], {}, set()
    for ck, (_szoveg, L) in cellak.items():
        for i, (p, r, u, d) in enumerate(L):
            a, b = jelek(r), jelek(u)
            if tapad(u):
                assert a and len(a) == len(b), ('tapadt jel: a jelek száma eltér', ck, r, u)
                tiszta = ' '.join(TAPADT_JEL.sub('', u).split())
                g = gepi_hely(d['strong'], tiszta, len(a))
                if not g:
                    nincs.append((ck, d))
                    continue
                uj = beszur(tiszta, g[0], a)
                assert jelek(uj) == a and not tapad(uj), ('a jel tapadt marad', ck, uj)
                L[i] = (p, r, uj, d)
                ki.append([ck[0], ck[1], d['strong'], d['sorszam'], r, uj, 'gépi', g[1], g[2],
                           'a tapadt jel levéve, a Sefaria „…” helyére önállóan'])
                continue
            if len(a) == len(b):
                continue
            k = (d['strong'], d['sorszam'], d['regi'], d['uj'])
            assert not b and u.split(' ') and len(u.split()) == len(d['uj'].split()), ('a jel részben vész el', ck, r, u)
            if k not in memo:
                g, x = gepi_hely(d['strong'], d['uj'], len(a)), kezi.get(k)
                if x:
                    hasznalt.add(k)
                    h = _kezi_hely(x)
                    assert len(h) == len(a), ('kihagyas_kezi.tsv: a jelek száma', k)
                    assert not g or g[0] == h, ('a kézi hely a Sefaria ellen szól', k, h, g)
                    memo[k] = (h, 'kézi', g[1] if g else x['fajl'], g[2] if g else x['idezet'], x['indok'])
                else:
                    memo[k] = g and (g[0], 'gépi', g[1], g[2], 'a „…” a Sefaria szövegében ugyanitt')
            if not memo[k]:
                nincs.append((ck, d))
                continue
            h, mod, fajl, idezet, indok = memo[k]
            uj = beszur(u, h, a)
            assert jelek(uj) == a
            L[i] = (p, r, uj, d)
            ki.append([ck[0], ck[1], d['strong'], d['sorszam'], r, uj, mod, fajl, idezet, indok])
    arva = set(kezi) - hasznalt
    assert not arva, ('kihagyas_kezi.tsv: fel nem használt sor', arva)
    ir('kihagyas_hely.tsv', 'a cserékben megtartott kihagyásjelek helye', ['adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'],
       ['tabla', 'kulcs', 'strong', 'sorszam', 'regi', 'uj', 'mod', 'sefaria_fajl', 'idezet', 'indok'], ki)
    print('  kihagyásjel megtartva: %d csere (gépi %d, kézi %d), hely nélkül %d' % (
        len(ki), sum(x[6] == 'gépi' for x in ki), sum(x[6] == 'kézi' for x in ki), len(nincs)))
    return nincs


def elveszett(sorok):
    """[(kulcs, régi, új)]: azok a csere-sorok, amelyekben a jelek (száma vagy alakja) nem marad meg."""
    return [(r['kulcs'], r['regi'], r['uj']) for r in sorok if sorted(jelek(r['regi'])) != sorted(jelek(r['uj']))]
