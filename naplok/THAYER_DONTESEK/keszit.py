#!/usr/bin/env python
"""F241-KI23.10: a három Thayer-döntéstábla determinisztikus generátora (a B78 sorai a nyers magyar cellára vetítve).

  elveszett_elem.tsv  a B78 eltüntetné a hiány nyomát: minden üres helyre látható „[…]” jelölés, a kikövetkeztetett helyeken „[<vers>]” (mind nyitott)
  kotott_sorrend.tsv  a táblabeli sorrendhez kötött B78-sorok sorrendfüggetlen alakban
  glossza.tsv         a `thayer_fej_glossza`-t elmozdító B78-sorok

`python naplok/THAYER_DONTESEK/keszit.py` ír; `--ellenoriz` nem ír, a lemezen lévővel bájtra összevet (eltérés: 1).
"""
import collections
import hashlib
import os
import re
import subprocess
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(ITT))
sys.path[:0] = [ITT, os.path.join(GYOKER, 'eszkozok'), os.path.join(GYOKER, 'eszkozok', 'beolvaszto'), os.path.join(GYOKER, 'archivum', 'thayer_normalizalo')]

import beolvaszt as B  # noqa: E402
import mer_modszer as M  # noqa: E402
import szotari_glossza as SG  # noqa: E402
import thayer_proba as TP  # noqa: E402

OSZLOPOK = B.CSERE_OSZLOPOK + ('dontes', 'csoport')
FEJ = ('# GENERÁLT: naplok/THAYER_DONTESEK/keszit.py — F241-KI23.10 döntéstábla; kézzel nem szerkesztendő '
       '(oszlopok: eszkozok/beolvaszto/teszt_beolvaszto.py TERV_OSZLOPOK).')
GOROG = M.GR
nrm = M.nrm
def tsv(rel):
    with open(os.path.join(GYOKER, *rel.split('/')), encoding='utf-8') as f:
        sorok = [x.rstrip('\n').rstrip('\r') for x in f.read().split('\n') if x and not x.startswith('#')]
    return sorok[0].split('\t'), [x.split('\t') for x in sorok[1:]]


class Tanu:
    """Egy görög szóadat-tanú (TAGNT vagy Macula): versenként a szavak sora és a Strongok."""

    def __init__(self, rel, hely, szo, strong):
        fej, sorok = tsv(rel)
        a, b, c = fej.index(hely), fej.index(szo), fej.index(strong)
        self.versek = collections.OrderedDict()          # vers -> [(normalizált, nyers szó, Strong-cella)]
        self.strongok = collections.defaultdict(set)
        for r in sorok:
            for v in r[a].split(';'):
                v = v.strip()
                self.versek.setdefault(v, []).append((nrm(r[b]), r[b], r[c]))
                for s in re.findall(r'G\d+', r[c]):
                    self.strongok[v].add('G%04d' % int(s[1:]))

TAGNT = Tanu('konkordancia/TAGNT_kivonat.tsv', 'Igehely', 'Ragozott alak', 'Strong-szám')
MACULA = Tanu('konkordancia/Macula_gorog.tsv', 'karoli', 'szo', 'strong')
MINDKETTO = [v for v in TAGNT.versek if v in MACULA.versek]
JEGYZEK = B.Jegyzek.betolt(GYOKER)

_fej, _sorok = tsv('konkordancia/Thayer_teljes.tsv')
THAYER = {r[_fej.index('Strong_padded')]: r[_fej.index('Teljes_szocikk')] for r in _sorok
          if len(r) > _fej.index('Teljes_szocikk')}


def tetel(nev, hely, itelet, idezet):
    assert JEGYZEK.idezet_megvan(nev, hely, idezet), 'nincs ott az idézet: %s %s %r' % (nev, hely, idezet)
    assert '::' not in idezet and ';;' not in idezet, idezet
    return '%s::%s::%s::%s' % (nev, hely, itelet, idezet)


def szo_tanu(tanu, nev, vers, strong, itelet, alak=None):
    """A vers első, a `strong` címszóhoz tartozó (ha `alak` adott: azzal egyező) szava tanútételként."""
    for n, nyers, cella in tanu.versek.get(vers, []):
        if strong in {'G%04d' % int(s[1:]) for s in re.findall(r'G\d+', cella)} and alak in (None, n):
            idezet = nyers if len(B._norm(nyers)) >= 2 else cella
            return tetel(nev, vers, itelet, idezet)
    raise AssertionError('nincs ilyen szó: %s %s %s %s' % (nev, vers, strong, alak))


def ket_tanu(vers, strong, itelet, alak=None):
    return [szo_tanu(TAGNT, 'TAGNT', vers, strong, itelet, alak),
            szo_tanu(MACULA, 'MACULA_GOROG', vers, strong, itelet, alak)]


# ---------------------------------------------------------------------------
# A B78 sorai, a nyers cellák és a nyers cellára vetített változások
# ---------------------------------------------------------------------------
# A sorszám (`B78 <n>. sor`, `b78:<n>`) a javítótábla sora a `B78_REF` commitban; a listák és a naplók erre hivatkoznak. A
# KI23.9 azóta BDB-sorokat vett ki a táblából, ezért a szám nem a mai fájlból jön; ha egy Thayer-sor is változott, megáll.
B78_REF = '4f6b7d45d'


def _b78_sorok(szoveg):
    s = [x.rstrip('\r').split('\t') for x in szoveg.split('\n')]
    return collections.OrderedDict((i + 1, r) for i, r in enumerate(s) if r[0] == 'Thayer')


with open(os.path.join(GYOKER, 'adat', 'szotar_hu_javitas.tsv'), encoding='utf-8') as _f:
    _mai = _b78_sorok(_f.read())
B78 = _b78_sorok(subprocess.run(['git', '-C', GYOKER, 'show', B78_REF + ':adat/szotar_hu_javitas.tsv'],
                                capture_output=True, check=True).stdout.decode('utf-8'))
if list(B78.values()) != list(_mai.values()):
    sys.exit('HIBA: a szotar_hu_javitas.tsv Thayer-sorai a %s óta változtak' % B78_REF)
TABLAK = B.Tablak(GYOKER)
_f = TABLAK.tabla(B.FORDITASOK)
CELLA, KULCS = {}, {}
for _i in _f.adat_sorok():
    if _f.cella(_i, 'szotar') == 'Thayer' and _f.cella(_i, 'mezo') == 'forditas_hu' \
            and _f.cella(_i, 'allapot') != 'elavult':
        _k = _f.cella(_i, 'strong'), _f.cella(_i, 'jelentes_szam')
        assert _k not in CELLA
        CELLA[_k], KULCS[_k] = _f.cella(_i, 'forditas_hu'), TP._kulcs(_f, _i)
CSOPORT = collections.OrderedDict()
for _n, _r in B78.items():
    CSOPORT.setdefault((_r[1], _r[2]), []).append(_n)


def vetit(k):
    """A cella B78-cseréi a tábla rendjében. -> (B78 utáni szöveg, {sor: (a, b, új) a nyers cellán},
    {sor: a hibas_alak nyers kezdőpozíciója, ha a nyersben betű szerint áll ott, különben None})."""
    nyers = CELLA[k]
    most, terkep = nyers, list(range(len(nyers)))
    valtozas, hely = {}, {}
    for n in CSOPORT[k]:
        h, j = B78[n][3], B78[n][4]
        p = most.find(h)
        assert p >= 0, (n, h)
        pre = len(os.path.commonprefix([h, j]))
        suf = len(os.path.commonprefix([h[pre:][::-1], j[pre:][::-1]]))
        uj = j[pre:len(j) - suf]
        regi = terkep[p + pre:p + len(h) - suf]
        if regi:
            a, b = regi[0], regi[-1] + 1 if regi[-1] is not None else None
            assert None not in regi and regi == list(range(a, b)), ('egymásra épülő változás', n)
        else:
            a = terkep[p + pre - 1] + 1 if pre else terkep[p]
            b = a
        valtozas[n] = (a, b, uj)
        t = terkep[p:p + len(h)]
        hely[n] = t[0] if t[0] is not None and t == list(range(t[0], t[0] + len(h))) and nyers[t[0]:t[0] + len(h)] == h \
            else None
        terkep[p:p + len(h)] = t[:pre] + [None] * len(uj) + t[len(h) - suf:]
        most = most[:p] + j + most[p + len(h):]
    vart = nyers
    for a, b, uj in sorted(valtozas.values(), reverse=True):
        vart = vart[:a] + uj + vart[b:]
    assert vart == most, ('a vetített változások nem adják a B78 eredményét', k)
    return most, valtozas, hely


VETITES = {k: vetit(k) for k in CSOPORT}


def elofordulas(szoveg, resz, p):
    pozik = B.elofordulasok(szoveg, resz)
    return '%d/%d' % (pozik.index(p) + 1, len(pozik))


def nyers_hely(n):
    """(cellakulcs, a hibas_alak nyers pozíciója) a betű szerint illeszkedő B78-sorra."""
    k = B78[n][1], B78[n][2]
    p = VETITES[k][2][n]
    assert p is not None, ('a hibas_alak nem áll a nyers cellában', n)
    return k, p


def sor(n, csoport, regi, uj, elof, ok, dontes, tanuk, indok):
    k = B78[n][1], B78[n][2]
    prov = ('scope=F241-KI23.10 %s | forras=adat/szotar_hu_javitas.tsv %d. sor × adat/forditasok.tsv | cella_sha1=%s '
            '| ts=2026-12-22' % (csoport, n, hashlib.sha1(CELLA[k].encode('utf-8')).hexdigest()))
    assert regi != uj and regi in CELLA[k], (n, regi, uj)
    return dict(tabla=B.FORDITASOK, kulcs=KULCS[k], mezo='forditas_hu', elofordulas=elof, regi=regi, uj=uj, ok=ok,
                tanuk=' ;; '.join(tanuk), indok=indok, proveniencia=prov, dontes=dontes, csoport=csoport)


# ---------------------------------------------------------------------------
# elveszett_elem
# ---------------------------------------------------------------------------
def gorog_szavak(elotte):
    m = M.frz.search(elotte)
    return [w for w in (nrm(x) for x in m[1].split()) if w] if m else []


def elso_alak(vers, strong, szavak):
    """A kifejezés első olyan szava, amely a versben mindkét tanúnál a címszóhoz tartozik; None, ha nincs."""
    for w in szavak:
        if all(any(x[0] == w and strong in {'G%04d' % int(s[1:]) for s in re.findall(r'G\d+', x[2])}
                   for x in t.versek[vers]) for t in (TAGNT, MACULA)):
            return w
    return None


_RES = re.compile(r', ?;(?: ?;)*')
_JEGY = re.compile('\\d+|[Ͱ-Ͽἀ-῿]+|[\u0591-\u05f4]+')


def jegyek(s):
    return [(nrm(m[0]) or m[0], m.start(), m.end()) for m in _JEGY.finditer(s)]


def egyezo(a, b):
    n = 0
    while n < min(len(a), len(b)) and a[n] == b[n]:
        n += 1
    return n


def idezet_resz(szoveg, a, b):
    """Szóhatárra igazított részlet; a `;;` és `::` előtt vágva."""
    a, b = max(0, a), min(len(szoveg), b)
    while a > 0 and not szoveg[a - 1].isspace():
        a -= 1
    while b < len(szoveg) and not szoveg[b].isspace():
        b += 1
    reszek = re.split(r';;|::', szoveg[a:b])
    return max(reszek, key=len).strip()


def res_parosit(en, cella, p, q):
    """A magyar rés (cella[p:q]) angol párja `en`-ben: (kezdet, vég), ha a környező számok és görög/héber szavak
    egyezése egyértelmű legjobbat ad (legalább 2 egyező jegy); különben None."""
    elotte = [j[0] for j in jegyek(cella[:p])][::-1]
    utana = [j[0] for j in jegyek(cella[q:q + 80])]
    pontok = []
    for m in _RES.finditer(en):
        e = [j[0] for j in jegyek(en[max(0, m.start() - 160):m.start()])][::-1]
        u = [j[0] for j in jegyek(en[m.end():m.end() + 80])]
        pontok.append((egyezo(elotte, e) + egyezo(utana, u), m.start(), m.end()))
    pontok.sort(reverse=True)
    if pontok and pontok[0][0] >= 2 and (len(pontok) == 1 or pontok[1][0] < pontok[0][0]):
        return pontok[0][1], pontok[0][2]
    return None


def angol_res(strong, cella, p, q):
    """(pontos, idézet): az angol szócikk ugyanazon rése (`res_parosit`), különben a rés környékének egy ott meglévő
    részlete (THAYER-tanúidézethez)."""
    en = THAYER[strong]
    talalt = res_parosit(en, cella, p, q)
    if talalt:
        return True, idezet_resz(en, talalt[0] - 30, talalt[1] + 12)
    angol = jegyek(en)
    elotte = [j[0] for j in jegyek(cella[:p])][::-1][:12]
    for n in (3, 2, 1):                                   # a réshez legközelebbi, az angolban egyszer álló jegysor
        for i in range(len(elotte) - n + 1):
            minta = elotte[i:i + n][::-1]
            talalat = [x for x in range(len(angol) - n + 1) if [j[0] for j in angol[x:x + n]] == minta]
            if len(talalat) == 1:
                return False, idezet_resz(en, angol[talalat[0]][1] - 10, angol[talalat[0] + n - 1][2] + 10)
    raise AssertionError('nincs idézhető angol részlet a rés környékén: %s %r' % (strong, cella[max(0, p - 80):q + 40]))


SZAKASZ = {(r[M.st], 'sz' + r[M.so]): r[M.si] for r in M.Z}
VALODI = M.valodi_resek()
assert [('%s sz%s %s' % (s, n, v)) for s, n, _a, _b, v in VALODI] == [
    'G1039 sz2 Jel 18:16', 'G2078 sz5 Jel 1:17', 'G2094 sz2 Zsid 3:17', 'G2296 sz2 Mt 9:33', 'G2296 sz2 Luk 1:63',
    'G3326 sz20 Jel 7:9', 'G3854 sz2 ApCsel 10:33', 'G4071 sz2 Mk 4:32', 'G4127 sz4 Jel 9:20',
    'G4334 sz3 Mt 26:73', 'G4540 sz4 ApCsel 8:9', 'G4605 sz2 Mk 7:31', 'G4930 sz2 Mt 13:49',
    'G5040 sz2 1Ján 3:18', 'G5552 sz2 Jel 9:20'], VALODI
# (strong, szakasz, angol kezdet) -> (vers, a vak ítélő egyezik)
_VAK_ITELET, _VAK_GEPI = M.vak_tabla('vak_itelet.tsv'), M.vak_tabla('vak_gepi.tsv')
EGYETLEN = {}
for _n, (_s, _sz, _a, _b, _v) in enumerate(VALODI, 1):
    _id = 'B%02d' % _n
    assert _VAK_GEPI[_id][0] == _v
    EGYETLEN[_s, 'sz' + _sz, _a] = _v, _VAK_ITELET[_id][0] == _v


def jeloltkereses(k, cella, p, q):
    """(módszer, jelöltek, rés) a magyar rés angol párján, a mért függvényekkel; módszer None, ha nincs angol pár,
    'nincs', ha lefutott, de üres, 'egyik_sem', ha egyik módszer sem alkalmazható."""
    en = SZAKASZ[k]
    res = res_parosit(en, cella, p, q)
    if res is None:
        return None, [], None
    m = M.RES.match(en, res[0])
    elo, uto = en[:m.start()], en[m.end():]
    mar = {M.o(x) for x in M.ref.finditer(en)}
    g = M.modI(k[0], elo, mar)
    f = M.modF(k[0], elo, uto, mar)
    assert not (g and f and len(g) == 1 and len(f) == 1), (k, p)
    if g and len(g) == 1:
        return 'idezetes', [M.VL[i] for i in g], m
    if f:
        return 'felsorolasos', [M.VL[i] for i in f], m
    if g:
        return 'idezetes', [M.VL[i] for i in sorted(g)], m
    return ('nincs' if g is not None or f is not None else 'egyik_sem'), [], m


def elveszett_elem():
    ki, merleg, felhasznalt = [], collections.Counter(), {}
    for n, r in B78.items():
        if 'elveszett elem' not in r[6]:
            continue
        k, p0 = nyers_hely(n)
        strong, cella, hibas = k[0], CELLA[k], r[3]
        resek = list(re.finditer(r',(?: ?;)+', hibas))
        assert len(resek) == 1 and r[4] == hibas[:resek[0].start()] + re.sub(r'^,(?: ?;)+', ';', hibas[resek[0].start():]), \
            (n, hibas, r[4])
        m = resek[0]
        darab = m[0].count(';')
        uj = hibas[:m.start()] + ',' + ' […];' * darab + hibas[m.end():]
        p, q = p0 + m.start(), p0 + m.end()

        modszer, jeloltek, rm = jeloltkereses(k, cella, p, q)
        dontes, ok, tanuk, jel = 'nyitott', 'tartalmi:elveszett_elem', None, None
        kettos = darab > 1 or (rm is not None and rm[1].count(';') > 1)
        kulcs = (strong, k[1], rm.start()) if rm is not None else None
        if modszer is None:
            szoveg = 'a rés az angol szakaszban nem rendelhető egyértelműen, jelölt nem adható'
            merleg['nincs angol pár'] += 1
        elif kulcs in EGYETLEN and not kettos:
            vers, egyezik = EGYETLEN[kulcs]
            assert jeloltek == [vers] and egyezik and modszer == 'felsorolasos', (n, jeloltek, vers)
            assert kulcs not in felhasznalt, ('két B78-sor ugyanarra az angol résre', n, felhasznalt[kulcs])
            felhasznalt[kulcs] = n
            ok, jel = 'tartalmi:elveszett_elem:kikovetkeztetett', vers
            tanuk = ket_tanu(vers, strong, 'nem_dont')
            merleg['kikövetkeztetett (felsorolasos_azonos_fejezet)'] += 1
        elif modszer == 'idezetes' and len(jeloltek) == 1:
            szoveg = 'egyetlen jelölt: %s; idezetes módszer, 87,3%%, 98%% alatt' % jeloltek[0]
            if M.ordv[jeloltek[0]] in {M.o(x) for x in M.ref.finditer(SZAKASZ[k])}:
                szoveg += '; a szakasz ezt a verset máshol már hivatkozza'
                merleg['idézetes egyetlen, már hivatkozott'] += 1
            if kettos:
                szoveg += '; csak az első hiányzó elemre'
            tanuk = ket_tanu(jeloltek[0], strong, 'nem_dont',
                             elso_alak(jeloltek[0], strong, gorog_szavak(SZAKASZ[k][:rm.start()])))
            merleg['idézetes egyetlen'] += 1
        elif modszer == 'egyik_sem':
            szoveg = 'egyik módszer sem alkalmazható (a rés környezete nem felismert hivatkozás vagy görög kifejezés)'
            merleg['egyik módszer sem alkalmazható'] += 1
        elif not jeloltek:
            szoveg = 'nincs jelölt'
            merleg['nincs jelölt'] += 1
        else:
            nev = 'idézetes, címszó-szűrés nélkül' if modszer == 'idezetes' else 'felsorolásos'
            miert = ''
            if kettos:
                miert = ', kettős rés'
            elif modszer == 'felsorolasos' and len(jeloltek) == 1:
                miert = ', más fejezet'
            if len(jeloltek) <= 5:
                szoveg = 'nem egyértelmű (%s%s), jelöltek: %s' % (nev, miert, ', '.join(jeloltek))
                merleg['listázott jelöltek' + miert] += 1
            else:
                szoveg = 'nem egyértelmű (%s%s): %d jelölt' % (nev, miert, len(jeloltek))
                merleg['5-nél több jelölt'] += 1

        if jel is not None:
            uj = hibas[:m.start()] + ', [%s];' % jel + hibas[m.end():]
            # a fajta a mérés szabálya szerint: puszta hivatkozás után, ha a rés előtt közvetlenül igehely áll
            if M.refz.search(SZAKASZ[k][:rm.start()].rstrip(' ,')):
                fajta = 'puszta'
                arany = '651/662 = 98,3%, bővebben 1105/1121 a puszta hivatkozás utáni fajtán'
            else:
                fajta = 'megjegyzes'
                arany = '13/15, bővebben 21/23 a megjegyzés utáni fajtán'
            merleg['kikövetkeztetett, %s után' % fajta] += 1
            vak = 'egyezik, de nem kizárólagos (több köztes jelölt)' if n == 676 else 'egyezik'
            indok = ('B78 %d. sor; kikovetkeztetett; módszer: felsorolasos_azonos_fejezet, 664/677 = 98,1%% a teljes '
                     'anyagon; %s; a vak ítélő: %s; a látszó jelölés szövege a szerkesztőé (D62 5.); a szerkesztő '
                     'döntése, 2026-12-22: „Maradjon nyitva”' % (n, arany, vak))
        else:
            pontos, idezet = angol_res(strong, cella, p, q)
            tanuk = (tanuk or []) + [tetel('THAYER', strong, 'nem_dont', idezet)]
            indok = ('B78 %d. sor: a törölt vessző a hiány egyetlen nyoma, ezért marad, és a hiányzó elem helyén „[…]” '
                     'áll; %s.' % (n, szoveg))
        ki.append(sor(n, 'elveszett_elem', hibas, uj, elofordulas(cella, hibas, p0), ok, dontes, tanuk, indok))
    assert len(ki) == 151, len(ki)
    assert (merleg['kikövetkeztetett, megjegyzes után'], merleg['kikövetkeztetett, puszta után']) == (13, 2), merleg
    hianyzo = ['%s sz%s %s' % (s, sz, v) for s, sz, a, _b, v in VALODI if (s, 'sz' + sz, a) not in felhasznalt]
    return ki, merleg, hianyzo


# ---------------------------------------------------------------------------
# kotott_sorrend
# ---------------------------------------------------------------------------
def kotott_sorok():
    ki = set()
    for k, v in CSOPORT.items():
        for j, n in enumerate(v):
            for m in v[:j]:
                if B78[n][3] not in CELLA[k].replace(B78[m][3], '\0', 1):
                    ki |= {n, m}
    return ki


def minimal(k, n):
    """(regi, uj, elofordulas): a legrövidebb egyedi nyers környezet, amely más sor változását nem érinti."""
    nyers, valtozas = CELLA[k], VETITES[k][1]
    a, b, uj = valtozas[n]
    also, felso = 0, len(nyers)
    for m, (c, d, _u) in valtozas.items():
        if m == n:
            continue
        assert d <= a or c >= b, ('átfedő változások', n, m)
        if d <= a:
            also = max(also, d if d > c else c)
        else:
            felso = min(felso, c if d > c else d)
    for hossz in range(max(1, b - a), felso - also + 1):
        for x in range(max(also, b - hossz), min(a, felso - hossz) + 1):
            regi = nyers[x:x + hossz]
            ujra = nyers[x:a] + uj + nyers[b:x + hossz]
            if ujra and len(B.elofordulasok(nyers, regi)) == 1:
                return regi, ujra, '1/1'
    x, y = (a, b) if b > a else (a - 1, a)
    return nyers[x:y], nyers[x:a] + uj + nyers[b:y], elofordulas(nyers, nyers[x:y], x)


def sorrend_proba(k, alakok):
    """A cella összes cseréje sorrendfüggetlen alakban, előre és hátra, a B78 eredményével vetve össze."""
    for rend in (CSOPORT[k], CSOPORT[k][::-1]):
        t = CELLA[k]
        for n in rend:
            regi, uj, elof = alakok[n]
            i, db = map(int, elof.split('/'))
            pozik = B.elofordulasok(t, regi)
            assert len(pozik) == db, ('sorrendfüggő', k, n, regi, elof, len(pozik))
            p = pozik[i - 1]
            t = t[:p] + uj + t[p + len(regi):]
        assert t == VETITES[k][0], ('a sorrendfüggetlen alak mást ad', k)


def kotott_sorrend():
    kotott = kotott_sorok()
    alakok = {}
    for k in sorted({(B78[n][1], B78[n][2]) for n in kotott}):
        cella_alakok = {n: minimal(k, n) for n in CSOPORT[k]}
        sorrend_proba(k, cella_alakok)
        alakok.update(cella_alakok)
    ki, nem = [], 0
    for n in sorted(kotott):
        r = B78[n]
        strong = r[1]
        regi, uj, elof = alakok[n]
        illik = r[3] in CELLA[r[1], r[2]]
        nem += not illik
        allas = 'a hibas_alak a nyers szövegben áll' if illik else 'a hibas_alak a nyers szövegre nem illeszkedik'
        dontes = 'nyitott'
        if '[ET]' in r[3]:
            assert r[3].replace(' [ET]', '') == r[4], n
            ok = 'alaki:et_jel'
            tanuk = [tetel('THAYER', strong, 'nem_dont', '[ET]')]
            mi = 'alaki; a KI23.12 veszi fel a beolvasztó listájára (D62 7.)'
        else:
            ok = 'tartalmi:zarojel'
            if n == 883:
                assert strong == 'G0240' and r[3].startswith('(ους')
                dontes = 'csere'
                tanuk = ket_tanu('Mt 24:10', strong, 'igazol', nrm('ἀλλήλους'))
                mi = 'a „(ους” nyitó zárójelének nincs párja, a Mt 24:10 ἀλλήλους alakját a TAGNT és a Macula igazolja'
            elif n == 882:
                tanuk = [tetel('LSJ', strong, 'nem_dont', 'ἀλλήλους, ας')]
                mi = ('az LSJ a tárgyesetet „ἀλλήλους, ας” alakban adja, de nőnemű tárgyeset az ÚSZ-ben nincs, ezért a '
                      '„(ας” javítását két tanú nem igazolja')
            else:
                assert n in (865, 905) and strong == 'G0193', n
                tanuk = [tetel('LSJ', strong, 'nem_dont', 'ἀκρατ-ής, ές, (κράτος)')]
                mi = 'az LSJ nem adja a kérdéses birtokos esetű végződést, a zárójel tanúval nem igazolható'
        indok = 'B78 %d. sor: %s; %s.' % (n, mi, allas)
        ki.append(sor(n, 'kotott_sorrend', regi, uj, elof, ok, dontes, tanuk, indok))
    assert (len(ki), nem) == (66, 33), (len(ki), nem)
    return ki


def tablarend_fuggo():
    """A `kotott_sorrend`-en kívüli, táblarendtől függő sorok: (amelynek a hibás alakja a nyersben többször áll,
    amelynek egy ilyen sor előtt kell lefutnia)."""
    fugg, elozo = set(), set()
    for k, v in CSOPORT.items():
        for j, n in enumerate(v):
            for i in range(j):                            # az i. előző nélkül a sor elakad vagy többször áll
                szoveg = CELLA[k]
                for q, m in enumerate(v[:j]):
                    if q != i:
                        szoveg = szoveg.replace(B78[m][3], B78[m][4], 1)
                if szoveg.count(B78[n][3]) != 1:
                    fugg.add(n)
                    elozo.add(v[i])
    kotott = kotott_sorok()
    tobbszor = sorted(fugg - kotott)
    elotte = sorted(elozo - kotott - fugg)          # ami maga is többször áll, az az első csoportban van
    assert (len(tobbszor), len(elotte)) == (11, 13), (tobbszor, elotte)
    assert all(CELLA[B78[n][1], B78[n][2]].count(B78[n][3]) > 1 for n in tobbszor), tobbszor
    return tobbszor, elotte


# ---------------------------------------------------------------------------
# glossza
# ---------------------------------------------------------------------------
CSERE_TANU = {                                  # Strong: (ragozott alak, LSJ-idézet vagy None, vers vagy None)
    'G0026': ('ἀγάπης', None, None),
    'G0290': ('ἀμπελῶνος', 'ῶνος, ὁ', 'Mt 20:8'),
    'G0020': ('ἀγαλλιάσεως', 'εως, ἡ', 'Zsid 1:9'),
    'G0105': ('ἀετοῦ', 'οῦ, ὁ', 'Jel 8:13'),
    'G0041': ('ἁγιότητος', 'ητος, ἡ', 'Zsid 12:10'),
    'G0351': ('ἀνακρίσεως', 'εως, ἡ', 'ApCsel 25:26'),
    'G0219': ('ἀλεκτοροφωνίας', None, 'Mk 13:35'),
    'G0250': ('ἀλόης', None, 'Ján 19:39'),
    'G0018': ('ἀγαθή', 'ή, όν', None),
}
NYITOTT_TANU = {                                # Strong: (LSJ-idézet, indok)
    'G0016': ('ἀγαθο-ποιία, ἡ', 'az LSJ nem adja a birtokos végződést, és az ÚSZ-ben nincs birtokos alak'),
    'G0335': ('ἀναίδεια', 'az LSJ nem adja a birtokos végződést, és az ÚSZ-ben nincs birtokos alak'),
    'G0081': ('ητος, ἡ', 'egytanús: a végződést csak az LSJ adja'),
    'G0144': ('εως, ἡ', 'egytanús: a végződést csak az LSJ adja'),
    'G0027': ('ή, όν', 'a szöveg ῆ-t ír, az LSJ ή-t'),
    'G0021': ('ἀγαλλι-άω', 'igevégződés: az LSJ az összevonatlan alakot adja'),
    'G0208': ('ἀκῡρόω', 'igevégződés: az LSJ az összevonatlan alakot adja'),
    'G4750': ('στόμα, τό', 'a „ς(” jelének szerepe tanúval nem igazolható'),
}


def glossza_cellak():
    ki = {}
    for k in CSOPORT:
        regi, uj = SG.thayer_fej_glossza(CELLA[k]), SG.thayer_fej_glossza(VETITES[k][0])
        if regi != uj and UTVONAL.get(k) == 'fej':
            ki[k] = (regi or 'nincs', uj or 'nincs')
    return ki


_szakasz = TABLAK.tabla('adat/thayer_szakaszok.tsv')
UTVONAL = {(_szakasz.cella(i, 'strong'), 'sz' + _szakasz.cella(i, 'sorszam')): _szakasz.cella(i, 'utvonal')
           for i in _szakasz.adat_sorok()}


def glossza():
    cellak = glossza_cellak()
    assert len(cellak) == 18, len(cellak)
    ki = []
    for n in sorted(n for k in cellak for n in CSOPORT[k]):
        r = B78[n]
        k, p = nyers_hely(n)
        strong = r[1]
        regi, uj, dontes = r[3], r[4], 'nyitott'
        ok = 'tartalmi:szoveg' if strong == 'G0012' else 'tartalmi:zarojel'
        if strong == 'G0012':
            if n == 3:
                assert regi.count('(ος,') == 1
                uj = regi.replace('(ος,', 'ος,')
                tanuk = [tetel('LSJ', strong, 'nem_dont', 'ἄβυσσος, ον')]
                mi = ('a B78 az „ος” végződést is törli; a várt alakban csak az „ος” előtti „(” esik ki, a végződés '
                      'marad')
            elif 'Aeschylus' in regi:
                tanuk = [tetel('LSJ', strong, 'nem_dont', 'A. Th. 948')]
                mi = 'egytanús: a mű feloldását csak az LSJ támasztja alá'
            else:
                tanuk = [tetel('THAYER', strong, 'nem_dont', angol_resz(strong, regi))]
                mi = 'fordítási vagy rövidítés-feloldási javítás, amelyhez a tanúrendnek nincs eszköze'
        elif strong in CSERE_TANU:
            alak, lsj, vers = CSERE_TANU[strong]
            dontes = 'csere'
            if vers is None:
                vers = next((v for v in MINDKETTO
                             if any(x[0] == nrm(alak) and x[1].lower() == alak_ekezet(x[1], alak)
                                    and strong in TAGNT.strongok[v] for x in TAGNT.versek[v])
                             and (lsj or any(x[0] == nrm(alak) for x in MACULA.versek[v]))), None)
                assert vers, (strong, alak)
            tanuk = [szo_tanu(TAGNT, 'TAGNT', vers, strong, 'igazol', nrm(alak))]
            tanuk = ([tetel('LSJ', strong, 'igazol', lsj)] + tanuk) if lsj else \
                tanuk + [szo_tanu(MACULA, 'MACULA_GOROG', vers, strong, 'igazol', nrm(alak))]
            mi = ('a végződés a címszó ragozása, nem zárójeles közbevetés; két független tanú igazolja (%s, %s)'
                  % (alak, vers))
        else:
            lsj, mi = NYITOTT_TANU[strong]
            tanuk = [tetel('LSJ', strong, 'nem_dont', lsj)]
        indok = 'B78 %d. sor: %s. glossza: %s → %s' % (n, mi, cellak[k][0], cellak[k][1])
        ki.append(sor(n, 'glossza', regi, uj, elofordulas(CELLA[k], regi, p), ok, dontes, tanuk, indok))
    assert len(ki) == 24, len(ki)
    return ki


def alak_ekezet(nyers, alak):
    """Az `alak`, ha a `nyers` szó ékezetesen is az (a tompa ékezet éles ékezetnek számít); különben None."""
    def norm(s):
        s = unicodedata.normalize('NFD', s.lower()).replace('\u0300', '\u0301')
        return unicodedata.normalize('NFC', ''.join(c for c in s if c.isalpha() or unicodedata.combining(c)))
    return nyers.lower() if norm(nyers) == norm(alak) else None


def angol_resz(strong, magyar):
    """A magyar javítandó részlet angol megfelelőjének környéke: a közös görög szó vagy szám körüli részlet."""
    en = THAYER[strong]
    for minta in re.findall(r'%s|\d+(?:, ?\d+)+|\d{2,}' % GOROG, magyar):
        p = en.find(minta)
        if len(minta) >= 3 and p >= 0:
            return idezet_resz(en, p - 30, p + len(minta) + 10)
    for minta in ('B. D.', 'the deep'):
        if minta.split()[0] in magyar or "tenger" in magyar and minta == 'the deep':
            p = en.find(minta)
            if p >= 0:
                return idezet_resz(en, p - 30, p + 40)
    raise AssertionError('nincs angol megfelelő: %s %r' % (strong, magyar))


def bajtok(sorok):
    for r in sorok:
        assert not any('\t' in r[o] or '\n' in r[o] or '\r' in r[o] for o in OSZLOPOK), r
    return ''.join(x + '\n' for x in [FEJ, '\t'.join(OSZLOPOK)]
                   + ['\t'.join(r[o] for o in OSZLOPOK) for r in sorok]).encode('utf-8')


def main(argv):
    el, merleg, hianyzo = elveszett_elem()
    halmazok = {'elveszett_elem': el, 'kotott_sorrend': kotott_sorrend(), 'glossza': glossza()}
    fajlsorok = [{int(re.search(r'javitas\.tsv (\d+)\. sor', r['proveniencia'])[1]) for r in v}
                 for v in halmazok.values()]
    assert sum(map(len, fajlsorok)) == len(set().union(*fajlsorok)) == 241, 'a halmazok metszete nem üres'
    elteres = 0
    for nev, sorok in halmazok.items():
        ut = os.path.join(ITT, nev + '.tsv')
        uj = bajtok(sorok)
        if '--ellenoriz' in argv:
            jo = B.fajl_bajtok(ut) == uj
            elteres += not jo
            print('%s: %s' % (nev, 'azonos' if jo else 'ELTÉR'))
        else:
            with open(ut, 'wb') as f:
                f.write(uj)
        print('%s: %d sor, %s' % (nev, len(sorok), dict(collections.Counter(r['dontes'] for r in sorok))))
    print('elveszett_elem jelöltek:', dict(merleg))
    tobbszor, elotte = tablarend_fuggo()
    print('táblarendtől függő, a 66-on kívül: %d sor' % (len(tobbszor) + len(elotte)))
    print('  a hibás alak a nyersben többször áll (%d): %s' % (len(tobbszor), tobbszor))
    print('  egy ilyen sor előtt kell lefutnia (%d): %s' % (len(elotte), elotte))
    print('a 15 valódi résből B78-sor nélkül vagy nem rendelhető:', hianyzo or 'nincs')
    return 1 if elteres else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
