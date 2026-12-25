#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3 száraz próba: a négy javítóréteg (LSJ, LXX, versmegfeleltetés, Károli-kereszthivatkozás) cseréinek listája és
mérése. Adatot nem ír; csak a saját mappájába (és az ideiglenes mappába) ír. A beolvasztót csak `--ir` nélkül hívja.

    python naplok/BEOLVASZTAS/tobbi/szaraz_proba.py <lsj|lxx|versmegf|kh|mind> [--perseus MAPPA] [--ellenoriz]

`--ellenoriz`: nem ír, újraszámol a mai fán, és a tárolt listákkal soronként összeveti; eltérésnél felsorol, 1-es kód.

A PERSEUS MÉRÉSÉNEK SZABÁLYA (a mérés előtt rögzítve)
------------------------------------------------------
Összevetés: M = a modul cellája (`LSJ_teljes.Teljes_szocikk`), P = a módszer adta Perseus `main` szócikkek szövege
(fájl, azonosító szerint rendezve, szóközzel összefűzve). Módszer: TBESG-lemma -> `J.kulcs_pontos`; üres vagy csonka
(`J.csonka`) találat: `nincs_talalat`, nem kerül a nevezőbe.
  * görög váz: NFD, csak görög betű, kisbetű, ς és ϲ = σ; a váz 5-gramjai (pozíciónként);
  * angol tartalmi szó: 4 betűnél hosszabb latin betűs szó, kisbetűvel; kimarad az érvényes római szám, a bibliai
    könyvnév-rövidítés (`KONYVROV`) és a `cross` (a modul ezt írja a Perseus `<xr>` eleme helyére);
  * `gorog_mp` / `angol_mp` = M elemeinek hányada, amely megvan P-ben; `gorog_pm` / `angol_pm` = fordítva. Ha a forrás
    oldal üres: 1,0. Ha a váz 5 betűnél rövidebb: 1,0, ha részsorozata a másiknak, különben 0,0.
  * m = min(gorog_mp, angol_mp), p = min(gorog_pm, angol_pm).
Ítélet a t küszöbön (0,90 / 0,95 / 0,99), ebben a sorrendben:
  1. `tobblet_homograf`: P több szócikkből áll; egy szócikk „idegen”, ha a saját elemeinek (min. görög/angol) kevesebb
     mint a fele van meg M-ben; van idegen és nem idegen is, és M a nem idegenek összefűzésében >= t arányban megvan;
  2. `teljes`: m >= t és p >= t;
  3. `modul_csonkolt`: m >= t (a modul a Perseus-szöveg része), p < t;
  4. `modul_hosszabb`: p >= t, m < t;
  5. `mas_szocikk` (hiba): m < 0,5 és p < 0,5;
  6. `ketes`: minden más.
`teljes_arany` = teljes / nevező. `ugyanaz_arany` = (teljes + modul_csonkolt + modul_hosszabb) / nevező. A
`tobblet_homograf` egyikbe sem számít bele.

A MÓDSZEREK ÉP MEGFELELŐJE
--------------------------
  * `gepi_lemma_egyezes`: ép sor, ahol a pontos kulcs talál;
  * `kezi_lemma_valtozat`: ép sor, ahol pontos kulcs nincs, laza (`J.kulcs_laza`) van (kézi jóváhagyás nélkül);
  * `dontes_pontos`, `dontes_szulo`: kézi döntés; gépi megfelelőjük nincs, nem mérhető (számot nem adunk).

A RÉGI ALAK PRÓBÁJA
-------------------
LSJ: `hibas` csak A-osztályú sornál, ahol a régi cella EGÉSZE a modul sablonmondata (`sablon`): görög címszó +
név-helyőrző, vagy + „no Definition found”, vagy tiszta Strong-mondat (van benne G-szám, azon kívül számjegy, LSJ
nemjelölés („, ὁ,”) nincs, legfeljebb 300 karakter). Minden más: `nem_eldontheto` kézi ítélet nélkül (nem írható be).
LXX: a régi Strong ugyanazon az ékezet nélküli alakon a TAGNT-ben és az LXX_OS-ben. Ha a token saját versében áll:
`valos_hely`; ha csak máshol: `nem_eldontheto`; ha sehol: `hibas`.
"""
import argparse
import collections
import hashlib
import os
import re
import subprocess
import sys
import tempfile
import unicodedata

sys.dont_write_bytecode = True
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok', 'beolvaszto'))

import beolvaszt as B  # noqa: E402
import karoli_kh_szuro as K  # noqa: E402
import lsj_elotag as EL  # noqa: E402
import lsj_forras_javit as J  # noqa: E402
import lxx_strong_javitas as L  # noqa: E402
import versmegf_javitas as V  # noqa: E402

TS = '2026-12-23'
TS_UJSOR = '2026-12-25'          # a módosuló javítótábla-sorok `proveniencia` dátuma
VALTOZAS = 'lsj_javitosor_valtozas.tsv'
KONK = os.path.join(GYOKER, 'konkordancia')
CSERE_FEJ = list(B.CSERE_OSZLOPOK) + ['regi_proba', 'cella_hash']
KUSZOBOK = (0.90, 0.95, 0.99)
OSSZEVETES = 'naplok/LSJ_PERSEUS_OSSZEVETES_2026-11-24.md'
HIBAOSZT = 'LSJ_HIBAOSZTALYOK_2026-11-24_strongok.tsv'
BDONT = 'LSJ_B_DONTESEK_2026-11-24.tsv'


# A már kiosztott helyőrzők végleges száma (`adat/szamkiosztas_naplo.tsv`; E26). A források (`adat/lxx_strong_javitas.tsv`,
# `eszkozok/` sorai) még a régi alakot hordozzák, a listákba a végleges kerül (mint a `helyorzo_atiras.py` után).
KIOSZTOTT = (('N-F231a', 'N247'), ('DT-F117a', 'DT204'), ('DT-F146b', 'DT398'))


def vegleges(s):
    for regi, uj in KIOSZTOTT:
        s = s.replace(regi, uj)
    return s


def sha1(s):
    return hashlib.sha1(s.encode('utf-8')).hexdigest()


def rel(ut):
    return os.path.join(GYOKER, *ut.split('/'))


def olvas_sorok(ut):
    """A fájl sorai sorvég nélkül, a záró üres sor nélkül."""
    with open(ut, encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r') for x in f.read().split('\n')]
    while s and s[-1] == '':
        s.pop()
    return s


class Kimenet:
    """Egy lista: név, proveniencia (`scope=… | forras=…`), fejléc, sorok, a sort azonosító oszlopok."""

    def __init__(self, nev, scope, forras, fej, sorok, kulcs):
        self.nev, self.fej, self.kulcs = nev, list(fej), kulcs
        self.cim = '# GENERÁLT: naplok/BEOLVASZTAS/tobbi/szaraz_proba.py | scope=%s | forras=%s | ts=%s' % (scope, forras, TS)
        self.sorok = [[str(x) for x in r] for r in sorok]
        for r in self.sorok:
            assert len(r) == len(self.fej), (nev, r[:3])
            assert not any('\t' in x or '\n' in x or '\r' in x for x in r), (nev, r[:3])

    def szoveg(self):
        return ''.join(x + '\n' for x in [self.cim, '\t'.join(self.fej)] + ['\t'.join(r) for r in self.sorok])

    def ir(self):
        szoveg = self.szoveg()
        with open(os.path.join(ITT, self.nev), 'w', encoding='utf-8', newline='\n') as f:
            f.write(szoveg)

    def ellenoriz(self):
        """[eltérés-leírás] a tárolt fájlhoz képest."""
        ut = os.path.join(ITT, self.nev)
        if not os.path.exists(ut):
            return ['%s: hiányzik' % self.nev]
        t = [x for x in olvas_sorok(ut) if not x.startswith('# ')]
        if not t or t[0].split('\t') != self.fej:
            return ['%s: a fejléc eltér' % self.nev]
        ix = [self.fej.index(o) for o in self.kulcs]

        def bont(sorok):
            d, db = {}, collections.Counter()
            for r in sorok:
                k = tuple(r[i] for i in ix)
                db[k] += 1
                d[k + (db[k],)] = r
            return d
        regi, uj = bont([x.split('\t') for x in t[1:]]), bont(self.sorok)
        ki = ['%s: a tárolt sor ma nem áll elő: %s' % (self.nev, ' | '.join(k[:-1])) for k in regi if k not in uj]
        ki += ['%s: új sor: %s' % (self.nev, ' | '.join(k[:-1])) for k in uj if k not in regi]
        for k in regi:
            if k in uj and regi[k] != uj[k]:
                o = [self.fej[i] for i in range(len(self.fej)) if i >= len(regi[k]) or regi[k][i] != uj[k][i]]
                ki.append('%s: eltér: %s (%s)' % (self.nev, ' | '.join(k[:-1]), ', '.join(o)))
        return ki


# ===========================================================================
# 1. LSJ
# ===========================================================================
def perseus_ellenoriz(mappa):
    """A 27 XML megléte és SHA-256-a az összevetés-napló listája szerint."""
    with open(rel(OSSZEVETES), encoding='utf-8') as f:
        lista = dict((n, h) for h, n in re.findall(r'^([0-9a-f]{64})\s+(grc\.lsj\.perseus-eng\d+\.xml)$', f.read(), re.M))
    if len(lista) != 27:
        raise SystemExit('HIBA: a naplóban %d XML-hash áll 27 helyett' % len(lista))
    van = sorted(x for x in os.listdir(mappa) if x.startswith('grc.lsj.perseus-eng') and x.endswith('.xml'))
    if set(van) != set(lista):
        raise SystemExit('HIBA: a Perseus-mappa fájljai eltérnek: hiányzik %s; többlet %s' % (
            sorted(set(lista) - set(van)), sorted(set(van) - set(lista))))
    for n in van:
        h = hashlib.sha256()
        with open(os.path.join(mappa, n), 'rb') as f:
            for blokk in iter(lambda: f.read(1 << 20), b''):
                h.update(blokk)
        if h.hexdigest() != lista[n]:
            raise SystemExit('HIBA: %s SHA-256 eltér' % n)
    print('perseus: 27/27 XML megvan, SHA-256 egyezik (%s)' % OSSZEVETES)


def azon(e):
    return e['file'].replace('grc.lsj.perseus-', '').replace('.xml', '') + '#' + e['id']


_GOROG = re.compile('[\u0370-\u03ff\u1f00-\u1fff]')
_ROMAI = re.compile(r'm{0,4}(cm|cd|d?c{0,3})(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})')
KONYVROV = frozenset(('cross', 'judges', 'kings', 'chron', 'chronicles', 'psalm', 'psalms', 'isaiah', 'jerem', 'ezech',
                      'daniel', 'matth', 'corinth', 'galat', 'ephes', 'philipp', 'coloss', 'thess', 'timoth', 'philem',
                      'peter', 'apocal', 'genes', 'exodus', 'levit', 'numbers', 'deuter', 'joshua', 'samuel', 'proverbs'))


def vaz(s):
    d = unicodedata.normalize('NFD', s.replace('ϲ', 'σ'))
    return ''.join(c for c in d if _GOROG.match(c) and unicodedata.category(c).startswith('L')).lower().replace('ς', 'σ')


def gramok(v):
    return [v[i:i + 5] for i in range(len(v) - 4)]


def szavak(s):
    return [w for w in (x.lower() for x in re.findall(r'[A-Za-z]+', s))
            if len(w) > 4 and w not in KONYVROV and not _ROMAI.fullmatch(w)]


class Elemzett:
    def __init__(self, szoveg):
        self.v = vaz(szoveg)
        self.g = gramok(self.v)
        self.gs = set(self.g)
        self.e = szavak(szoveg)
        self.es = set(self.e)


def gorog_fed(a, b):
    """a görög vázának hányada b-ben."""
    if not a.v:
        return 1.0
    if not a.g:
        return 1.0 if a.v in b.v else 0.0
    return sum(1 for x in a.g if x in b.gs) / len(a.g)


def angol_fed(a, b):
    return sum(1 for x in a.e if x in b.es) / len(a.e) if a.e else 1.0


def merj(modul, talalat):
    """(gorog_mp, gorog_pm, angol_mp, angol_pm, idegen szócikkek, a modul fedése a nem idegenekben vagy None)."""
    m = Elemzett(modul)
    p = Elemzett(' '.join(e['text'] for e in talalat))
    mertek = (gorog_fed(m, p), gorog_fed(p, m), angol_fed(m, p), angol_fed(p, m))
    idegen, maradek = [], None
    if len(talalat) > 1:
        sajat = []
        for e in talalat:
            x = Elemzett(e['text'])
            (idegen if min(gorog_fed(x, m), angol_fed(x, m)) < 0.5 else sajat).append(e)
        if idegen and sajat:
            s = Elemzett(' '.join(e['text'] for e in sajat))
            maradek = min(gorog_fed(m, s), angol_fed(m, s))
        else:
            idegen = []
    return mertek + (idegen, maradek)


def itelet(mertek, t):
    gmp, gpm, amp, apm, idegen, maradek = mertek
    m, p = min(gmp, amp), min(gpm, apm)
    if idegen and maradek >= t:
        return 'tobblet_homograf'
    if m >= t:
        return 'teljes' if p >= t else 'modul_csonkolt'
    if p >= t:
        return 'modul_hosszabb'
    return 'mas_szocikk' if m < 0.5 and p < 0.5 else 'ketes'


OSZTALYOK_M = ('teljes', 'modul_csonkolt', 'modul_hosszabb', 'tobblet_homograf', 'mas_szocikk', 'ketes')


def tbesg_kodok():
    """{G####: nyelvtani kód} a Strong első TBESG-sorából (a `J.tbesg_lemmak` sorválasztásával)."""
    ki = {}
    with open(rel('konkordancia/TBESG.txt'), encoding='utf-8-sig') as f:
        for sor in f.read().split('\n'):
            p = sor.split('\t')
            if len(p) > 6 and re.match(r'^G\d{4}[a-zA-Z]?$', p[0]):
                ki.setdefault('G%04d' % int(p[0][1:5]), p[5].strip())
    return ki


def szofaj(kod):
    k = kod.split(' / ')[0].split('+')[0].strip()
    if not k:
        return 'nincs_kod'
    nyelv, _, resz = k.partition(':')
    if nyelv == 'N' or resz == 'N-PRI':
        return 'tulajdonnév'
    fej = resz.split('-')[0]
    return {'N': 'főnév', 'V': 'ige', 'A': 'melléknév', 'ADV': 'határozó'}.get(fej, 'egyéb')


_CIMSZO = r'[^A-Za-z0-9]*'   # görög címszó (a modul hibás `ì` jelével együtt): latin alapbetű és számjegy nélkül
_NEV_RX = re.compile(_CIMSZO + r'This entry is a name, title, city, people, river, ?land,? or tribe and is not Defined by LSJ '
                               r'\(Note: ?there are some exceptions they will have there definitions\)(?: found)?')
_NINCS_RX = re.compile(_CIMSZO + r'no Definition found')


def sablon(cella):
    """A cella egészét kitevő modul-sablon neve, vagy ''."""
    c = cella.strip()
    if _NEV_RX.fullmatch(c):
        return 'nev_helyorzo'
    if _NINCS_RX.fullmatch(c):
        return 'no_definition'
    if len(c) <= 300 and re.search(r'\bG\d{1,4}\b', c) and not re.search(r'\d', re.sub(r'\bG\d{1,4}\b', '', c)) \
            and not re.search(r', (?:ὁ|ἡ|τό|οἱ|αἱ|τά)[,.]', c):
        return 'strong_mondat'
    return ''


def ts_nelkul(sor):
    """A javítótábla-sor mezői a `proveniencia` dátuma nélkül."""
    return [re.sub(r'ts=\S+', 'ts=', sor[o]) if o == 'proveniencia' else sor[o] for o in J.FEJLEC]


def javitotabla(gyoker=GYOKER, lista=None):
    """A javítótábla a módosuló sorokkal (`lsj_javitosor_valtozas.tsv`) fedve: ez a beírás utáni állapot."""
    tabla = J.betolt(os.path.join(gyoker, J.TABLA))
    sorok = [x.split('\t') for x in olvas_sorok(lista or os.path.join(ITT, VALTOZAS)) if not x.startswith('# ')]
    for r in sorok[1:]:
        d = dict(zip(sorok[0], r))
        tabla[d['strong']] = {o: d[o] for o in J.FEJLEC}
    return tabla


def lsj(perseus_mappa):
    if not perseus_mappa:
        raise SystemExit('HIBA: az lsj részhez --perseus MAPPA kell')
    perseus_ellenoriz(perseus_mappa)
    perseus = J.perseus_beolvas(perseus_mappa)
    print('perseus: %d `main` szócikk' % len(perseus))
    J.perseus_beolvas = lambda _m: perseus               # a `keszit` ugyanezt a beolvasást kapja

    tabla = J.betolt()
    nyers = J.nyers_tabla()
    lemma = J.tbesg_lemmak(rel(J.TBESG))
    kodok = tbesg_kodok()
    pontos, laza = {}, {}
    for e in perseus:
        pontos.setdefault(J.kulcs_pontos(e['key_uni']), []).append(e)
        laza.setdefault(J.kulcs_laza(e['key_uni']), []).append(e)
    per_azon = {azon(e): e for e in perseus}

    # -- 0) a mai újraszámolás: ahol a friss sor eltér (a `ts=` nem számít), a listák a friss sorból készülnek --------
    uj_sorok = J.keszit(perseus_mappa, '2026-11-24', GYOKER)
    friss = {x[0]: dict(zip(J.FEJLEC, x)) for x in uj_sorok}
    valtozo, hatalyos = [], dict(tabla)
    for s in sorted(set(friss) & set(tabla)):
        if ts_nelkul(friss[s]) == ts_nelkul(tabla[s]):
            continue
        sor = dict(friss[s], proveniencia=re.sub(r'ts=\S+', 'ts=' + TS_UJSOR, friss[s]['proveniencia']))
        hatalyos[s] = sor
        valtozo.append([sor[o] for o in J.FEJLEC] + [sha1('\t'.join(tabla[s][o] for o in J.FEJLEC))])
    potlas = EL.potlasok()
    print('lsj: módosuló javítósor %d: %s' % (len(valtozo), ' '.join(x[0] for x in valtozo)))

    # -- a) csere-lista --------------------------------------------------------------------------------------------
    mai = [[s, 'G%d' % int(s[1:]), t] for s, t in nyers.items()]
    javitott = {r[0]: r[2] for r in J.alkalmaz(mai, 0, 2, hatalyos)[0]}
    csere, kisero, nincs = [], [], []
    statisztika = collections.Counter()
    for s in sorted(hatalyos):
        r, regi = hatalyos[s], nyers[s]
        if r['tipus'] == 'nincs_szocikk':
            nincs.append([s, r['osztaly'], r['modszer'], regi, sha1(regi), 'nyitott'])
            continue
        uj = EL.javit(s, javitott[s])      # DT-F241kac: a Perseus-forrás hibás előtagja javítva
        assert regi and uj != regi, s
        azonok = r['perseus_azonosito'].split(';')
        tanuk = []
        for a in azonok:
            fej = per_azon[a]['text'][:80]
            fej = fej[:fej.rfind(' ')] if len(per_azon[a]['text']) > 80 and ' ' in fej else fej
            fej = fej.split(';;')[0].strip()
            assert len(fej) > 1, (s, a)
            tanuk.append('PERSEUS_XML::%s::igazol::%s' % (a, fej))
        if s in potlas:
            tanuk.append('TAGNT::%s::igazol::%s' % (potlas[s]['tagnt_hely'], potlas[s]['tagnt_idezet']))
        a_oszt = r['osztaly'].startswith('A')
        sab = sablon(regi)
        eltunik, szosor = B.valtozo_heber(regi, 0, regi, uj)
        kereses = 'gepi' if eltunik or szosor else 'nem_keresheto: görög szócikk, héber szó nem változik'
        if a_oszt and sab:
            proba = 'hibas::%s %s::%s' % (HIBAOSZT, s, kereses)
            indok = 'A régi cella egésze a modul sablonmondata (%s, %s); a helyére a Perseus-LSJ szócikke (%s).' % (
                r['osztaly'], sab, r['perseus_kulcs'])
        elif a_oszt:
            proba = 'nem_eldontheto::%s %s::%s' % (HIBAOSZT, s, kereses)
            indok = '%s; a régi cella egésze géppel nem igazolt sablonmondat; a Perseus-LSJ szócikke (%s).' % (
                r['osztaly'], r['perseus_kulcs'])
        else:
            proba = 'nem_eldontheto::%s %s::%s' % (BDONT, s, kereses)
            indok = '%s; döntéstábla: naplok/%s, %s sor (%s); a Perseus-LSJ szócikke (%s).' % (
                r['osztaly'], BDONT, s, r['modszer'], r['perseus_kulcs'])
        csere.append([J.NYERS.replace(os.sep, '/'), 'Strong_padded=' + s, 'Teljes_szocikk', '1/1', regi, uj,
                      'lsj_potszoveg_perseus', ' ;; '.join(tanuk), indok,
                      'scope=%s | forras=adat/lsj_forras_javitas.tsv × PerseusDL/lexica@%s %s | ts=%s'
                      % (s, J.PERSEUS_COMMIT, ' '.join(azonok), TS), proba, sha1(regi)])
        allapot = proba.split('::')[0]
        statisztika[(r['osztaly'][0], sab or '-', allapot)] += 1
        kisero.append([s, r['tipus'], r['osztaly'], r['modszer'], kodok.get(s, ''), szofaj(kodok.get(s, '')),
                       r['perseus_kulcs'], r['perseus_azonosito'], len(azonok), sab or '-', allapot])
    print('lsj: tábla %d sor: %s' % (len(tabla), dict(collections.Counter(r['tipus'] for r in hatalyos.values()))))
    print('lsj: csere %d, nincs_szocikk %d' % (len(csere), len(nincs)))
    print('lsj: régi próba (osztálybetű, sablon, eredmény): %s' % sorted(statisztika.items()))
    print('lsj: homográfok száma a csere-sorokban: %s' % sorted(collections.Counter(x[8] for x in kisero).items()))

    # -- b) reprodukálhatóság --------------------------------------------------------------------------------------
    elteres = []
    for s in sorted(set(friss) | set(tabla)):
        if s not in friss or s not in tabla:
            elteres.append([s, 'sor', 'csak a táblában' if s in tabla else 'csak az újraszámolásban'])
            continue
        for o in J.FEJLEC:
            if friss[s][o] != tabla[s][o]:
                elteres.append([s, o, sha1(friss[s][o])])
    szovegek = [s for s in tabla if tabla[s]['tipus'] != 'nincs_szocikk']
    egyez_sz = sum(1 for s in szovegek if s in friss and friss[s]['szoveg'].encode() == tabla[s]['szoveg'].encode())
    egyez_d = sum(1 for s in tabla if s in friss and all(friss[s][o] == tabla[s][o] for o in
                                                        ('tipus', 'osztaly', 'modul_hash', 'perseus_kulcs',
                                                         'perseus_azonosito', 'modszer', 'jelzes')))
    print('lsj: reprodukálás: szöveg bájtra %d/%d; döntés %d/%d (újraszámolt sor %d); eltérő cella %d' % (
        egyez_sz, len(szovegek), egyez_d, len(tabla), len(uj_sorok), len(elteres)))

    # -- c, d) mérés -----------------------------------------------------------------------------------------------
    ep = sorted(s for s in nyers if s not in tabla)
    meres, adat = [], []
    for s in ep:
        lem = lemma.get(s, '')
        kod = kodok.get(s, '')
        talalat, mod = pontos.get(J.kulcs_pontos(lem), []) if lem else [], 'gepi_lemma_egyezes'
        if not talalat and lem:
            talalat, mod = laza.get(J.kulcs_laza(lem), []), 'kezi_lemma_valtozat'
        talalat = sorted(talalat, key=lambda e: (e['file'], e['id']))
        if not talalat:
            mod = 'nincs_talalat' if lem else 'nincs_tbesg_lemma'
        elif J.csonka(' '.join(e['text'] for e in talalat)):
            mod = 'csonka_' + mod
        mert = merj(nyers[s], talalat) if talalat and not mod.startswith('csonka_') else None
        it = [itelet(mert, t) for t in KUSZOBOK] if mert else ['-'] * len(KUSZOBOK)
        adat.append((s, mod, szofaj(kod), mert, it))
        meres.append([s, lem, kod, szofaj(kod), mod, ';'.join(e['key'] for e in talalat),
                      ';'.join(azon(e) for e in talalat), len(talalat)]
                     + (['%.4f' % mert[i] for i in (0, 1, 2, 3)] + [';'.join(azon(e) for e in mert[4]) or '-']
                        if mert else ['-'] * 5) + it + [sha1(nyers[s])])
    print('lsj: ép sor %d; módszer szerint: %s' % (len(ep), sorted(collections.Counter(x[1] for x in adat).items())))

    irando = [(x[3], x[5]) for x in kisero]             # (módszer, szófaj)
    gepi = [x for x in adat if x[1] in ('gepi_lemma_egyezes', 'nincs_talalat', 'nincs_tbesg_lemma', 'csonka_gepi_lemma_egyezes')]
    kezi = [x for x in adat if x[1] in ('kezi_lemma_valtozat', 'csonka_kezi_lemma_valtozat')]
    osszegzes = []

    def csoport(tipus, nev, sorok, ir_db):
        nevezo = [x for x in sorok if x[3] is not None]
        nincs_t = sum(1 for x in sorok if x[1].startswith('nincs'))
        csonka = sum(1 for x in sorok if x[1].startswith('csonka_'))
        for i, t in enumerate(KUSZOBOK):
            c = collections.Counter(x[4][i] for x in nevezo)
            n = len(nevezo)
            jo = c['teljes'] + c['modul_csonkolt'] + c['modul_hosszabb']
            osszegzes.append([tipus, nev, '%.2f' % t, ir_db, len(sorok), nincs_t, csonka, n]
                             + [c[o] for o in OSZTALYOK_M]
                             + ['%d/%d' % (c['teljes'], n), '%d/%d' % (jo, n),
                                '%.1f' % (100 * c['teljes'] / n) if n else '-', '%.1f' % (100 * jo / n) if n else '-'])

    csoport('teljes_ep_anyag', 'gépi módszer (pontos kulcs)', gepi, len(csere))
    for nev, sorok in (('gepi_lemma_egyezes', gepi), ('kezi_lemma_valtozat', kezi)):
        csoport('modszer', nev, sorok, sum(1 for m, _ in irando if m == nev))
    for sz in sorted({x[2] for x in adat} | {s for _, s in irando}):
        csoport('szofaj', sz, [x for x in gepi if x[2] == sz], sum(1 for _, s in irando if s == sz))
    for nev, sorok in (('gepi_lemma_egyezes', gepi), ('kezi_lemma_valtozat', kezi)):
        for sz in sorted({s for m, s in irando if m == nev}):
            csoport('modszer×szofaj', '%s / %s' % (nev, sz), [x for x in sorok if x[2] == sz],
                    sum(1 for m, s in irando if m == nev and s == sz))
    for nev in ('dontes_pontos', 'dontes_szulo'):
        ir_db = sum(1 for m, _ in irando if m == nev)
        osszegzes.append(['modszer', nev + ' (gépi megfelelő nincs, nem mérhető)', '-', ir_db] + ['-'] * (len(osszegzes[0]) - 4))
    dp = [s for s in tabla if tabla[s]['modszer'] == 'dontes_pontos']
    dp_azon = sum(1 for s in dp if sorted(tabla[s]['perseus_azonosito'].split(';')) ==
                  sorted(azon(e) for e in pontos.get(J.kulcs_pontos(lemma.get(s, '')), [])))
    print('lsj: dontes_pontos: %d sor, ebből a gépi módszer ugyanezt a szócikk-halmazt adná: %d' % (len(dp), dp_azon))
    print('lsj: szófaj az írandó sorokban: %s' % sorted(collections.Counter(s for _, s in irando).items()))
    for r in osszegzes:
        if r[0] in ('teljes_ep_anyag', 'modszer', 'szofaj'):
            print('  ' + ' | '.join(str(x) for x in r))
    mert_ir = []                                         # ugyanez a mérték az írandó sorokon (tájékozódásul)
    for s in sorted(hatalyos):
        if hatalyos[s]['tipus'] != 'nincs_szocikk':
            mert_ir.append(merj(nyers[s], [per_azon[a] for a in hatalyos[s]['perseus_azonosito'].split(';')]))
    for t in KUSZOBOK:
        print('lsj: (írandó sorok, régi cella × új szócikk, t=%.2f) %s' % (
            t, sorted(collections.Counter(itelet(m, t) for m in mert_ir).items())))

    # -- e) ellentmondó tanú ----------------------------------------------------------------------------------------
    szotar = {}
    for r in L.tsv(rel('konkordancia/Strong_szotar.tsv'))[1]:
        if r['Strong-szám'].startswith('G'):
            szotar[L.strong_g(r['Strong-szám'])] = [x.strip() for x in r['Szótő'].split(',') if x.strip()]
    macula = collections.defaultdict(set)
    for r in L.tsv(rel('konkordancia/Macula_gorog.tsv'))[1]:
        macula[re.sub(r'[a-zA-Z]$', '', L.strong_g(r['strong']))].add(r['lemma'])
    ellent, db = [], collections.Counter()
    for x in kisero:
        s = x[0]
        perseus_l = [per_azon[a]['key_uni'] for a in x[7].split(';')]
        for forras, lemmak in (('Strong_szotar', szotar.get(s, [])), ('TBESG', [J.lemma_alakja(s, lemma[s])] if lemma.get(s) else []),
                               ('Macula_gorog', sorted(macula.get(s, ())))):
            if not lemmak:
                db[(forras, 'nincs_adat')] += 1
                continue
            p = {J.kulcs_pontos(v) for v in perseus_l} & {J.kulcs_pontos(v) for v in lemmak}
            if p:
                db[(forras, 'egyezik')] += 1
                continue
            lz = {J.kulcs_laza(v) for v in perseus_l} & {J.kulcs_laza(v) for v in lemmak}
            db[(forras, 'eltér')] += 1
            ellent.append([s, x[1], x[3], forras, ';'.join(perseus_l), ';'.join(lemmak), 'igen' if lz else 'nem'])
    print('lsj: lemma-összevetés a csere-sorokon: %s' % sorted(db.items()))
    print('lsj: eltérő Strong-szám legalább egy forrásnál: %d' % len({x[0] for x in ellent}))

    scope = 'LSJ_teljes.tsv × adat/lsj_forras_javitas.tsv'
    forr = 'PerseusDL/lexica@%s (27 XML)' % J.PERSEUS_COMMIT
    return [
        Kimenet('lsj_csere.tsv', scope + ' (perseus_csere+perseus_szulo)', forr, CSERE_FEJ, csere, ['kulcs']),
        Kimenet('lsj_kiserolap.tsv', scope + ' (a csere-sorok)', forr,
                ['strong', 'tipus', 'osztaly', 'modszer', 'szofaj_kod', 'szofaj', 'perseus_kulcs', 'perseus_azonosito',
                 'homografok_szama', 'sablon', 'regi_proba_eredmeny'], kisero, ['strong']),
        Kimenet(VALTOZAS, 'J.keszit × adat/lsj_forras_javitas.tsv, a módosuló sorok', forr,
                list(J.FEJLEC) + ['regi_sor_hash'], valtozo, ['strong']),
        Kimenet('lsj_nincs_szocikk.tsv', scope + ' (tipus=nincs_szocikk)', 'adat/lsj_forras_javitas.tsv',
                ['strong', 'osztaly', 'modszer', 'regi', 'cella_hash', 'allapot'], nincs, ['strong']),
        Kimenet('lsj_reprodukalas.tsv', 'J.keszit × adat/lsj_forras_javitas.tsv, eltérő cellák', forr,
                ['strong', 'oszlop', 'ujraszamolt_sha1'], elteres, ['strong', 'oszlop']),
        Kimenet('lsj_meres.tsv', 'LSJ_teljes.tsv javítótáblán kívüli sorai', forr,
                ['strong', 'tbesg_lemma', 'szofaj_kod', 'szofaj', 'modszer', 'perseus_kulcs', 'perseus_azonosito',
                 'szocikkek_szama', 'gorog_mp', 'gorog_pm', 'angol_mp', 'angol_pm', 'idegen_szocikk', 'itelet_090',
                 'itelet_095', 'itelet_099', 'cella_hash'], meres, ['strong']),
        Kimenet('lsj_meres_osszegzes.tsv', 'lsj_meres.tsv összegzése', forr,
                ['csoport_tipus', 'csoport', 'kuszob', 'irando_db', 'ep_sorok', 'nincs_talalat', 'csonka', 'nevezo']
                + list(OSZTALYOK_M) + ['teljes_arany', 'ugyanaz_arany', 'teljes_szazalek', 'ugyanaz_szazalek'],
                osszegzes, ['csoport_tipus', 'csoport', 'kuszob']),
        Kimenet('lsj_ellentmondas.tsv', 'a csere-sorok Perseus-lemmája × Strong_szotar, TBESG, Macula_gorog (pontos kulcs)',
                forr, ['strong', 'tipus', 'modszer', 'forras', 'perseus_lemma', 'forras_lemma', 'laza_egyezes'], ellent,
                ['strong', 'forras']),
    ]


# ===========================================================================
# 2. LXX
# ===========================================================================
def strong_reszek(s):
    return [L.strong_g(x) for x in s.split('+') if x.strip()]


def lxx_fogyasztok():
    """A nyers Macula `gorog_strong` / `lxx_bridge.tsv` olvasói: (fájl, minta, mit, segéden át, Károli–Strong lánc, megjegyzés)."""
    lista = (
        ('eszkozok/f08/f08_bemenet.py', r"Macula_heber_\*|w\['gorog_strong'\]", 'gorog_strong', 'nem', 'igen (F08)',
         'naplót ír; a 44. kapu kivétellistáján'),
        ('eszkozok/macula_chi_xi_felmeres.py', r"s\[i\['gorog_strong'\]\]", 'gorog_strong', 'nem', 'nem',
         'F115 felmérés; kivétellistán'),
        ('eszkozok/lxx_bridge_egyezes.py', r"^BRIDGE = ", 'lxx_bridge.tsv', 'nem', 'nem', 'F43 felmérés; kivétellistán'),
        ('eszkozok/olvaso_pilot/felmeres.py', r"^BRIDGE_MIN = ", 'lxx_bridge.tsv (count minimuma)', 'nem', 'nem',
         'pilot-mérés; kivétellistán'),
        ('naplok/plusz_felmeres_2026-12-06/plusz_meres.py', r"norm\(r\.get\('gorog_strong'\)", 'gorog_strong', 'nem', 'nem',
         'egyszeri mérés; a kapu nem nézi (eszkozok/ kívüli)'),
        ('eszkozok/f17/macula_futtat.py', r"a\.get\('greekstrong'", 'forrás-XML greekstrong (a TSV írója)', 'nem', 'nem',
         'a nyers oszlopot írja; újrafuttatása felülírná a beírt cserét'),
        ('eszkozok/fj2/macula.py', r"w\.get\('greekstrong'\) or '-'", 'forrás-XML greekstrong, nem a TSV oszlopa', '-',
         'a TSV-t nem olvassa (fj2)', 'F06 naplót ír'),
        ('eszkozok/f08/f08_dontesek.py', r"^M = 'Macula_heber", 'a Maculát nem olvassa (forráscímke)', '-',
         'nem (F08, gorog_strong az LXX_OS-ből)', 'adat/lxx_dontesek.tsv előállítója'),
        ('eszkozok/sqlite_epit.py', r"LXJ\.javit\(|LXJ\.bridge_sorok\(", 'gorog_strong, lxx_bridge.tsv', 'igen', 'nem',
         'pardes.db: token_macula, lxx_bridge'),
        ('eszkozok/bdb_adatblokk.py', r"LXJ\.bridge_sorok\(", 'lxx_bridge.tsv', 'igen', 'nem', ''),
        ('eszkozok/olvaso_pilot/adat.py', r"LXJ\.javit\(|LXJ\.bridge_sorok\(", 'gorog_strong, lxx_bridge.tsv', 'igen', 'nem', ''),
        ('eszkozok/beolvaszto/beolvaszt.py', r"LXJ\.javit\(|LXJ\.macula_tokenek\(", 'gorog_strong (tanú)', 'igen', 'nem',
         'a KI23.3 után a README szerint kikerül'),
    )
    ki = []
    for fajl, minta, mit, seged, kk, megj in lista:
        sorok = [str(i + 1) for i, s in enumerate(olvas_sorok(rel(fajl))) if re.search(minta, s)]
        ki.append([fajl, ';'.join(sorok) or 'NEM TALÁLHATÓ', mit, seged, kk, megj])
    karoli = []
    for mappa in ('eszkozok/karoli_strong', 'eszkozok/karoli_modern'):
        karoli += [mappa + '/' + n for n in sorted(os.listdir(rel(mappa))) if n.endswith('.py')]
    karoli += ['eszkozok/' + n for n in sorted(os.listdir(rel('eszkozok')))
               if re.fullmatch(r'(f3_4_\w+|merge_karoli_szofaj)\.py', n)]
    talalt = [f for f in karoli if re.search(r'Macula_heber|lxx_bridge|lxx_strong_javitas',
                                             '\n'.join(olvas_sorok(rel(f))))]
    ki.append(['eszkozok/karoli_strong/, karoli_modern/, f3_4_*.py, merge_karoli_szofaj.py', '-',
               '%d fájlból %d nevezi meg a Maculát vagy a hidat%s' % (len(karoli), len(talalt),
                                                                  ': ' + ', '.join(talalt) if talalt else ''),
               '-', 'nem (Karoli_Strong_*)' if not talalt else 'IGEN', ''])
    return ki


def proba_futtat(sorok, nev):
    """A beolvasztó próbamódban (`--ir` nélkül): (kimenet, {okkód: darab}, kilépési kód)."""
    with tempfile.TemporaryDirectory() as d:
        ut, elut = os.path.join(d, nev + '.tsv'), os.path.join(d, nev + '_elutasitott.tsv')
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(''.join('\t'.join(x) + '\n' for x in [CSERE_FEJ] + sorok))
        r = subprocess.run([sys.executable, rel('eszkozok/beolvaszto/beolvaszt.py'), 'beolvaszt', ut, '--lanc', nev,
                            '--elutasitott', elut], capture_output=True, text=True, encoding='utf-8',
                           env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
        fajlban = os.path.exists(elut)
    fej = [x for x in r.stdout.split('\n') if x.startswith(('csere:', 'próba:', 'cella_hash'))]
    okok = {}
    for x in r.stdout.split('\n'):
        if x.startswith('elutasítás okai:'):
            okok = dict((k, int(v)) for k, v in (y.strip().split('=') for y in x.split(':', 1)[1].split(',')))
    if r.stderr.strip():
        fej.append(r.stderr.strip())
    return fej, okok, r.returncode, fajlban


def lxx():
    jt = L.javitasok()
    szabaly = {(r['alak_norm'], L.strong_g(r['hibas_strong'])): r for r in L.tsv(rel('adat/lxx_strong_javitas.tsv'))[1]}
    tokenek, idk = [], collections.Counter()
    for f in L.macula_fajlok(KONK):
        nev = 'konkordancia/' + os.path.basename(f)
        sorok = L.tsv(f)[1]
        sajat = collections.Counter(r['xml_id'] for r in sorok)
        idk.update(sajat)
        for r in sorok:
            g, jv = L.javit(r.get('gorog_lxx', ''), r.get('gorog_strong', ''), jt)
            if jv:
                assert sajat[r['xml_id']] == 1, 'az xml_id nem egyedi a fájlban: %s' % r['xml_id']
                tokenek.append((nev, r, g))
    print('lxx: szabály %d, érintett token %d; kétszer álló xml_id az összes Maculában: %d' % (
        len(jt), len(tokenek), sum(1 for v in idk.values() if v > 1)))

    versek = {v for _n, r, _g in tokenek for v in r['karoli'].split(';') if v}
    alakok = {L.alak_norm(r['gorog_lxx']) for _n, r, _g in tokenek}
    parok = collections.defaultdict(list)
    for r in L.tsv(rel('konkordancia/LXX_versszintu_parok.tsv'))[1]:
        if r['igehely'] in versek:
            parok[r['igehely']].append(r)
    tagnt = collections.defaultdict(list)                # alak -> [sor]
    for r in L.tsv(rel('konkordancia/TAGNT_kivonat.tsv'))[1]:
        a = L.alak_norm(r['Ragozott alak'])
        if a in alakok:
            tagnt[a].append(r)
    lxxos = collections.defaultdict(list)                # alak -> [(hely, Strong)]
    for n in sorted(os.listdir(os.path.join(KONK, 'LXX_OS'))):
        if not n.endswith('.tsv'):
            continue
        fej, sorok = L.tsv(os.path.join(KONK, 'LXX_OS', n))
        if 'szoalak' not in fej:
            continue
        for r in sorok:
            a = L.alak_norm(r['szoalak'])
            if a in alakok:
                lxxos[a].append((r['igehely_karoli'] or r['igehely_lxx'], L.strong_g(r['strong'])))

    csere, kisero, irhato = [], [], []
    for nev, r, uj in tokenek:
        regi = r['gorog_strong']
        assert re.fullmatch(r'G\d{4}', regi) and (not uj or re.fullmatch(r'G\d{4}', uj)), (regi, uj)
        alak = L.alak_norm(r['gorog_lxx'])
        sz = szabaly[(alak, L.strong_g(regi))]
        hely = [v for v in r['karoli'].split(';') if v]
        tanuk, csaladok, heber_is = [], [], '-'
        if uj:
            p = [x for v in hely for x in parok.get(v, ()) if L.strong_g(x['gorog_strong']) == uj]
            if p:
                azonos = [x for x in p if x['heber_strong'] == r['strong']]
                x = (azonos or p)[0]
                heber_is = 'igen' if azonos else 'nem'
                tanuk.append('LXX_PAROK::%s::igazol::%s' % (x['igehely'], x['gorog_strong']))
                csaladok.append('lxx')
            t = [x for x in tagnt.get(alak, ()) if uj in strong_reszek(x['Strong-szám'])]
            if t:
                x = t[0]
                tanuk += ['TAGNT::%s::igazol::%s' % (x['Igehely'], x['Ragozott alak']),
                          'TAGNT::%s::igazol::%s' % (x['Igehely'], x['Strong-szám'])]
                csaladok.append('stepbible')
        regi_t = [x['Igehely'] for x in tagnt.get(alak, ()) if L.strong_g(regi) in strong_reszek(x['Strong-szám'])]
        regi_l = [h for h, s in lxxos.get(alak, ()) if s == L.strong_g(regi)]
        helyek = list(dict.fromkeys(regi_t + regi_l))
        if helyek:
            eredmeny = 'valos_hely' if set(helyek) & set(hely) else 'nem_eldontheto'
        else:
            eredmeny, helyek = 'hibas', hely or [r['ref']]
        proba = '%s::%s::nem_keresheto: görög Strong-szám cseréje, héber szó nem változik (keresés: TAGNT, LXX_OS)' % (
            eredmeny, '; '.join(helyek))
        hianya = 'tanu_nelkul' if not csaladok else 'egytanus' if len(set(csaladok)) < 2 else ''
        if not uj:
            allapot = 'nincs_strong'
        elif eredmeny != 'hibas':
            allapot = eredmeny
        else:
            allapot = hianya or 'irhato'
        indok = vegleges('%s Macula %s: %s → %s.' % (sz['indok'], r['ref'], r['szo'], r['gorog_lxx']))
        sor = [nev, 'xml_id=' + r['xml_id'], 'gorog_strong', '1/1', regi, uj, 'lxx_strong_' + sz['ok'], ' ;; '.join(tanuk),
               indok, 'scope=xml_id=%s %s | forras=adat/lxx_strong_javitas.tsv (%s, %s) × konkordancia/LXX_versszintu_parok.tsv'
               ' × konkordancia/TAGNT_kivonat.tsv × konkordancia/LXX_OS/*.tsv | ts=%s'
               % (r['xml_id'], r['karoli'] or r['ref'], sz['alak_norm'], sz['hibas_strong'], TS), proba, sha1(regi)]
        csere.append(sor)
        if allapot == 'irhato':
            irhato.append(sor)
        kisero.append([r['xml_id'], nev, r['karoli'], r['ref'], r['gorog_lxx'], alak, regi, uj, sz['ok'], allapot,
                       '+'.join(sorted(set(csaladok))) or '-', heber_is, eredmeny, len(regi_t), len(regi_l),
                       '; '.join(helyek) if eredmeny != 'hibas' else '-'])
    for cim, f in (('állapot', lambda x: x[9]), ('tanúcsaládok (van Strong)', lambda x: x[10] if x[7] else None),
                   ('régi alak próbája', lambda x: x[12]), ('nincs_strong × próba', lambda x: x[12] if not x[7] else None),
                   ('LXX_PAROK a token héber Strongjával is', lambda x: x[11] if x[11] != '-' else None)):
        print('lxx: %s: %s' % (cim, sorted(collections.Counter(f(x) for x in kisero if f(x) is not None).items())))
    print('lxx: szabályonként (alak, régi→új, állapot, db): ')
    for k, n in sorted(collections.Counter((x[5], x[6], x[7] or '-', x[9]) for x in kisero).items()):
        print('  %s %s→%s %s %d' % (k + (n,)))

    for nev, sorok in (('lxx_irhato', irhato), ('lxx_mind', csere)):
        if sorok:
            ki, okok, kod, _ = proba_futtat(sorok, nev)
            print('lxx: beolvasztó próbamód, %s (%d sor): kód %d; %s; okkódok: %s' % (nev, len(sorok), kod, ' / '.join(ki), okok))

    # -- d) híd ------------------------------------------------------------------------------------------------------
    nyers = olvas_sorok(rel('adat/kulso/lxx_bridge.tsv'))
    adatsor = [x for x in nyers if x and not x.startswith('#')][1:]
    regi = {}
    for x in adatsor:
        h, g, n = x.split('\t')
        assert (h, g) not in regi, (h, g)
        regi[(h, g)] = (n, x)
    uj = {(x['hebrew_strong'], x['greek_strong']): x['count'] for x in L.bridge_sorok()}
    hid = []
    tabla = 'adat/kulso/lxx_bridge.tsv'
    for k, (n, x) in regi.items():
        if k not in uj:
            hid.append(['eltunik', tabla, k[0], k[1], n, '', sha1(x), sha1(n)])
        elif uj[k] != n:
            hid.append(['modosul', tabla, k[0], k[1], n, uj[k], sha1(x), sha1(n)])
    hid += [['uj', tabla, k[0], k[1], '', n, '-', '-'] for k, n in uj.items() if k not in regi]
    db = collections.Counter(x[0] for x in hid)
    print('lxx: híd: nyers %d sor → javított %d; %s; a beolvasztó nem tudja (sor beszúrása/törlése): %d' % (
        len(regi), len(uj), dict(sorted(db.items())), db['uj'] + db['eltunik']))
    fogy = lxx_fogyasztok()
    scope = 'adat/lxx_strong_javitas.tsv × konkordancia/Macula_heber_*.tsv'
    return [
        Kimenet('lxx_csere.tsv', scope, 'LXX_versszintu_parok.tsv + TAGNT_kivonat.tsv + LXX_OS/*.tsv', CSERE_FEJ, csere,
                ['kulcs']),
        Kimenet('lxx_kiserolap.tsv', scope, 'LXX_versszintu_parok.tsv + TAGNT_kivonat.tsv + LXX_OS/*.tsv',
                ['xml_id', 'tabla', 'karoli', 'ref', 'gorog_lxx', 'alak_norm', 'regi', 'uj', 'ok', 'allapot', 'tanu_csaladok',
                 'lxx_parok_azonos_heber', 'regi_alak_proba', 'regi_tagnt_db', 'regi_lxx_os_db', 'regi_helyek'], kisero,
                ['xml_id']),
        Kimenet('lxx_bridge_valtozas.tsv', 'adat/kulso/lxx_bridge.tsv × L.bridge_sorok()',
                'adat/lxx_strong_javitas.tsv + konkordancia/Macula_heber_*.tsv',
                ['muvelet', 'tabla', 'hebrew_strong', 'greek_strong', 'regi_count', 'uj_count', 'sor_hash', 'cella_hash'], hid,
                ['hebrew_strong', 'greek_strong']),
        Kimenet('lxx_fogyasztok.tsv', 'a nyers gorog_strong / lxx_bridge.tsv olvasói (kézzel összeállított lista, gépi sorszám)',
                'eszkozok/ + naplok/*.py', ['fajl', 'sorok', 'mit_olvas', 'segeden_at', 'karoli_strong_lanc', 'megjegyzes'],
                fogy, ['fajl']),
    ]


# ===========================================================================
# 3. Versmegfeleltetés
# ===========================================================================
def versmegf():
    jav = V.betolt()
    sorok = olvas_sorok(V.TABLA)
    adat = {k: ln.split('\t') for k, ln in V._bont(sorok)[2].items()}
    elo = V._naplo_elo(V.NAPLO)
    ki = []
    for k in sorted(jav):
        t = adat.get(k)
        jv = dict(zip(V.FEJ[1:], jav[k]))
        kulonb = [o for o in V.FEJ[1:] if t is None or t[V.FEJ.index(o)] != jv[o]]
        if k in elo:
            allapot, mezok = 'naplo_irta', ';'.join(m for m in V.FEJ if m in elo[k])
        elif not kulonb:
            allapot, mezok = 'azonos', '-'
        else:
            allapot, mezok = 'elter', ';'.join(kulonb) if t is not None else 'nincs sor'
        ki.append([k, jav[k][2], jav[k][3], allapot, mezok, ';'.join(kulonb) or '-',
                   sha1('\t'.join(t)) if t else '-'])
    db = collections.Counter(x[3] for x in ki)
    print('versmegf: javítósor %d; %s; napló élő verse %d, ebből a javítótáblában is: %d; fő tábla %d adatsor' % (
        len(jav), dict(sorted(db.items())), len(elo), len(set(elo) & set(jav)), len(adat)))
    for x in ki:
        if x[3] != 'azonos':
            print('  %s %s: napló-mezők %s; a javítótáblától eltérő: %s' % (x[0], x[3], x[4], x[5]))

    def proba(f):
        try:
            return 'átmegy (%s)' % f()
        except (AssertionError, KeyError) as e:
            return 'MEGÁLL: %s: %s' % (type(e).__name__, str(e)[:200])
    print('versmegf: naplo_or(tábla, javitas=a mai 436): %s' % proba(lambda: V.naplo_or(sorok, javitas=jav)))
    print('versmegf: naplo_or(tábla, javitas={}): %s' % proba(lambda: V.naplo_or(sorok, javitas={})))
    for nev, jv in (('a mai javítótáblával', None), ('üres javítótáblával', {})):
        def fut(jv=jv):
            uj = V.javit(sorok, javitas=jv, naplo=lambda *_a: None)
            a = [x for x in sorok if not x.startswith('#')]
            b = [x for x in uj if not x.startswith('#')]
            return 'adatsorok %s; `#` sorok: %d → %d' % (
                'bájtra azonosak' if a == b else 'ELTÉRNEK', len(sorok) - len(a), len(uj) - len(b))
        print('versmegf: javit(mai tábla) %s: %s' % (nev, proba(fut)))
    # őr-hatás: egy csak a javítótáblából élő sort visszarontva (a másolaton) a két őr mit mond
    csak_jav = [x[0] for x in ki if x[3] == 'azonos']
    k = csak_jav[0]
    rontott = [ln for ln in sorok if ln.split('\t')[0] != k]
    print('versmegf: próba — %s sora törölve a tábla másolatából: naplo_or(mai javítótábla): %s' % (
        k, proba(lambda: V.naplo_or(rontott, javitas=jav))))
    print('versmegf: próba — ugyanez: naplo_or(javitas={}): %s' % proba(lambda: V.naplo_or(rontott, javitas={})))
    print('versmegf: a javítótábla nélkül napló-őr alá nem eső javítósor: %d' % len(set(jav) - set(elo)))

    r = subprocess.run(['git', '-C', GYOKER, '-c', 'core.quotepath=off', 'grep', '-n', '-E',
                        'versmegfeleltetes_javitas|versmegf_javitas|VERSMEGF_JAVITAS', '--', 'eszkozok', 'adat',
                        'konkordancia', 'naplok/*.py', '.github', ':!naplok/BEOLVASZTAS/tobbi'], capture_output=True, text=True, encoding='utf-8')
    helyek = []
    for s in r.stdout.split('\n'):
        if s:
            f, n, szoveg = s.split(':', 2)
            helyek.append([f, n, 'név szerinti hivatkozás', vegleges(' '.join(szoveg.split())[:160])])
    for f, minta in (('eszkozok/versmegf_javitas.py', r'def betolt|def naplo_or|def halmaz_or|def javit|naplo_or\(ki'),
                     ('naplok/KAROLI_KK4_tabla_veglegesit.py', r'versmegf_javitas'),
                     ('eszkozok/teszt_versmegf_javitas.py', r'V\.betolt\(|def test_javitas_halmaz_teljes|436|def test_javitotabla'
                                                            r'|def test_kk4_ujrafuttatas|def test_javit_hivja|def test_idempotens_a_tablan'
                                                            r'|def test_fejlec_jegyzet'),
                     ('eszkozok/folt_kapu.py', r'Karoli_versmegfeleltetes_javitas'),
                     ('adat/SEMA.md', r'F117|versmegfeleltetes_javitas')):
        for i, s in enumerate(olvas_sorok(rel(f))):
            if re.search(minta, s):
                helyek.append([f, str(i + 1), 'rendezendő hely', vegleges(' '.join(s.split())[:160])])
    helyek.sort(key=lambda x: (x[0], int(x[1]), x[2]))
    print('versmegf: helyek: %d sor, %d fájl' % (len(helyek), len({x[0] for x in helyek})))
    return [
        Kimenet('versmegf_elszamolas.tsv', 'Karoli_versmegfeleltetes_javitas.tsv minden sora × a fő tábla × a versszám-napló',
                'konkordancia/Karoli_versmegfeleltetes.tsv + naplok/BEOLVASZTAS/versszam/naplo.tsv',
                ['igehely_karoli', 'osztaly', 'javito_forras', 'allapot', 'naplo_mezok', 'javitotablatol_eltero', 'sor_hash'],
                ki, ['igehely_karoli']),
        Kimenet('versmegf_helyek.tsv', 'a javítótáblát és a modult megnevező helyek', 'git grep + névre célzott keresés',
                ['fajl', 'sor', 'fajta', 'szoveg'], helyek, ['fajl', 'sor', 'fajta']),
    ]


# ===========================================================================
# 4. Károli-kereszthivatkozás
# ===========================================================================
def kh():
    elfogadott = K.egyedi(K._nyers_sorok() + K.mek_sorok())
    elfogadott = [r for r in elfogadott if K.elfogad(r['Igehely'], r['Kapcsolódó igehely'])]
    jav = {}
    for x in [s for s in olvas_sorok(K.JAVITOTT) if s and not s.startswith('#')][1:]:
        m = x.split('\t')
        assert (m[0], m[1]) not in jav, m[:2]
        jav[(m[0], m[1])] = m
    nyers = [s for s in olvas_sorok(K.NYERS) if s and not s.startswith('#')]
    fej, nyers = nyers[0].split('\t'), nyers[1:]
    assert len(nyers) == len(K._nyers_sorok()), 'a nyers tábla sorszáma eltér'
    disp = 'Kapcsolódó igehely magyar megjelenítése'
    ki, latott, marad = [], set(), []
    for x in nyers:
        r = dict(zip(fej, x.split('\t')))
        k = K.kulcs(r)
        j = jav.get(k)
        szint = j[2] if j else 'nincs'
        if k in latott:
            muv = 'torol_kettozott'
        elif szint != 'megerositett':
            muv = 'torol_' + szint
        else:
            marad.append(k)
            latott.add(k)
            continue
        latott.add(k)
        ki.append([muv, k[0], k[1], r[disp], szint, j[3] if j else '-', j[4] if j else '-', sha1(x)])
    uj = []
    for r in K.mek_sorok():
        k = K.kulcs(r)
        if k not in latott and K.elfogad(*k):
            latott.add(k)
            uj.append(k)
            ki.append(['uj_mek', k[0], k[1], r[disp], jav[k][2], jav[k][3], jav[k][4], '-'])
    print('kh: elfogadott (egyedi + elfogad): %d; fő tábla %d sor, javított tábla %d sor' % (
        len(elfogadott), len(nyers), len(jav)))
    print('kh: marad %d; %s; marad + új = %d' % (
        len(marad), sorted(collections.Counter(x[0] for x in ki).items()), len(marad) + len(uj)))
    assert set(marad) | set(uj) == {K.kulcs(r) for r in elfogadott}
    forr = collections.Counter(jav[K.kulcs(r)][3] for r in elfogadott)
    print('kh: a %d elfogadott sor forrás szerint: %s' % (len(elfogadott), sorted(forr.items())))
    # könyvnév-alakok: a MEK-sorok repó-alakja a HunKar-tábla alakjával
    hun = collections.defaultdict(collections.Counter)
    for x in nyers:
        r = dict(zip(fej, x.split('\t')))
        m = re.match(r'^(\S+) \d', r[disp])
        if m:
            hun[r['Kapcsolódó igehely'].split('.')[0]][m.group(1)] += 1
    mas = collections.Counter()
    for r in K.mek_sorok():
        konyv = r['Kapcsolódó igehely'].split('.')[0]
        nev = r[disp].split(' ')[0]
        if hun.get(konyv) and nev not in hun[konyv]:
            mas[(konyv, nev, hun[konyv].most_common(1)[0][0])] += 1
    print('kh: MEK-sor, amelynek könyvneve eltér a fő tábla alakjától: %d (%d könyv), pl. %s' % (
        sum(mas.values()), len(mas), ['%s/%s %d' % (a, b, n) for (_k, a, b), n in mas.most_common(5)]))
    return [Kimenet('kh_valtozas.tsv', 'Karoli_kereszthivatkozasok.tsv → a megerősített sorok halmaza',
                    'konkordancia/Karoli_KH_javitott.tsv + eszkozok/karoli_kh_szuro.py',
                    ['muvelet', 'igehely', 'kapcsolodo', 'magyar_megjelenites', 'szint', 'forras', 'indok', 'sor_hash'], ki,
                    ['muvelet', 'igehely', 'kapcsolodo'])]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('resz', choices=('lsj', 'lxx', 'versmegf', 'kh', 'mind'))
    ap.add_argument('--perseus', metavar='MAPPA')
    ap.add_argument('--ellenoriz', action='store_true')
    a = ap.parse_args()
    reszek = ('lxx', 'versmegf', 'kh', 'lsj') if a.resz == 'mind' else (a.resz,)
    if 'lsj' in reszek and not a.perseus:
        raise SystemExit('HIBA: az lsj részhez --perseus MAPPA kell')
    futtatok = {'lsj': lambda: lsj(os.path.abspath(a.perseus)), 'lxx': lxx, 'versmegf': versmegf, 'kh': kh}
    hibak = []
    for r in reszek:
        for k in futtatok[r]():
            if a.ellenoriz:
                e = k.ellenoriz()
                hibak += e
                print('ellenőrzés %s: %d sor, eltérés %d' % (k.nev, len(k.sorok), len(e)))
            else:
                k.ir()
                print('írva: %s (%d sor)' % (k.nev, len(k.sorok)))
    for h in hibak[:200]:
        print('ELTÉRÉS', h)
    if len(hibak) > 200:
        print('… még %d' % (len(hibak) - 200))
    return 1 if hibak else 0


if __name__ == '__main__':
    sys.exit(main())
