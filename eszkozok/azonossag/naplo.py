#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A `--negy-szam` mód: a KI23.1 beolvasztási naplójának értelmezése, visszajátszása és a helyek ítélete.

A megfeleltetés (a napló formája, tábla -> szótár és nyelv) itt van egy helyen.
"""
import collections
import functools
import difflib
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemzo  # noqa: E402
import itelet  # noqa: E402

NAPLO_MAPPA = 'naplok/BEOLVASZTAS'
NAPLO_CIM = '# BEOLVASZTÁSI NAPLÓ'
NAPLO_OSZLOPOK = ('azon', 'lanc', 'fajta', 'tabla', 'kulcs', 'mezo', 'pozicio', 'regi', 'uj', 'ok', 'tanuk', 'indok',
                  'proveniencia', 'vonatkozik')
FAJTAK = ('csere', 'visszavonas', 'szarmaztatott')
FORDITASOK = 'adat/forditasok.tsv'
# (tábla, mező) -> (szótár vagy None = a kulcs `szotar` mezője, nyelv, a Strong kulcsoszlopa)
TABLAK = {
    ('adat/bdb_szakaszok.tsv', 'szoveg'): ('BDB', 'angol', 'strong'),
    ('adat/bdb_szakaszok.tsv', 'jel'): ('BDB', 'angol', 'strong'),
    ('adat/bdb_szakasz_hu.tsv', 'szoveg_hu'): ('BDB', 'magyar', 'strong'),
    ('adat/thayer_szakaszok.tsv', 'szoveg'): ('Thayer', 'angol', 'strong'),
    ('adat/thayer_szakaszok.tsv', 'jel'): ('Thayer', 'angol', 'strong'),
    (FORDITASOK, 'forditas_hu'): (None, 'magyar', 'strong'),
    ('konkordancia/SECE_G_teljes.tsv', 'Teljes_szocikk'): ('SECE', 'angol', 'Strong_padded'),
    ('konkordancia/SECE_H_teljes.tsv', 'Teljes_szocikk'): ('SECE', 'angol', 'Strong_padded'),
    ('konkordancia/LSJ_teljes.tsv', 'Teljes_szocikk'): ('LSJ', 'angol', 'Strong_padded'),
}
# KI23.3 (kapitányi döntés, 2026-12-23): a modul helykitöltő szövegének kiürítése. Csak ez az `ok`, csak a LSJ-tábla
# üresre játszott cellája és csak a kiürítési listán (`KIURITES_LISTA`) álló kulcs mérhető keret nélkül; a listán kívüli
# kiürítés `H` (nem számít találatnak), minden más üres cella a megszokott ágon.
KIURITES_OK = 'lsj_potszoveg_torles'
KIURITES_TABLA = 'konkordancia/LSJ_teljes.tsv'
KIURITES_LISTA = 'naplok/BEOLVASZTAS/tobbi/lsj_potszoveg_csere.tsv'
LISTAN_KIVUL = 'a kiürített cella nincs a kiürítési listán (lsj_potszoveg_csere.tsv)'
NINCS_BLOKK = 'az olvasó erre a szóra nem ad blokkot'     # a meres.py `olvaso` üzenete, szó szerint


class NaploHiba(Exception):
    pass


def kulcs_bont(kulcs):
    ki = {}
    for resz in (kulcs or '').split('|'):
        oszlop, jel, ertek = resz.partition('=')
        if not jel or not oszlop or oszlop in ki:
            raise NaploHiba('hibás kulcs: %r' % kulcs)
        ki[oszlop] = ertek
    return ki


def naplo_olvas(ut, lanc):
    """(alap, sorok) egy naplófájlból; minden alaki hiba NaploHiba."""
    with open(ut, encoding='utf-8-sig', newline='') as f:
        sorok = [x.rstrip('\r') for x in f.read().split('\n')]
    if not sorok or not sorok[0].startswith(NAPLO_CIM):
        raise NaploHiba('%s: nem beolvasztási napló' % ut)
    mezok = dict(x.split('=', 1) for x in sorok[0].split(' | ')[1:] if '=' in x)
    if not re.fullmatch(r'[0-9a-f]{40}', mezok.get('alap', '')):
        raise NaploHiba('%s: az első sorban nincs teljes `alap` commit' % ut)
    adat = [x for x in sorok[1:] if x and not x.startswith('#')]
    if not adat or tuple(adat[0].split('\t')) != NAPLO_OSZLOPOK:
        raise NaploHiba('%s: hibás fejléc' % ut)
    ki = []
    for n, x in enumerate(adat[1:], 1):
        m = x.split('\t')
        if len(m) != len(NAPLO_OSZLOPOK):
            raise NaploHiba('%s: a %d. sor mezőszáma hibás' % (ut, n))
        r = dict(zip(NAPLO_OSZLOPOK, m))
        if r['fajta'] not in FAJTAK:
            raise NaploHiba('%s: %s: ismeretlen fajta: %r' % (ut, r['azon'], r['fajta']))
        if r['lanc'] != lanc or mezok.get('lanc') != lanc:
            raise NaploHiba('%s: %s: a lánc nem %r' % (ut, r['azon'], lanc))
        if not r['pozicio'].isdigit():
            raise NaploHiba('%s: %s: hibás pozíció' % (ut, r['azon']))
        kulcs_bont(r['kulcs'])
        ki.append(r)
    return mezok['alap'], ki


def kiuritesi_kulcsok(gyoker):
    """A kiürítésre szánt LSJ-cellák kulcsai (`Strong_padded=G0002`) a `gyoker` listájából; hiányzó listánál üres halmaz."""
    ut = os.path.join(gyoker, *KIURITES_LISTA.split('/'))
    if not os.path.isfile(ut):
        return frozenset()
    with open(ut, encoding='utf-8-sig', newline='') as f:
        adat = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.rstrip('\r') and not x.startswith('#')]
    if not adat or 'kulcs' not in adat[0]:
        raise NaploHiba('%s: nincs `kulcs` oszlop' % ut)
    i = adat[0].index('kulcs')
    return frozenset(m[i] for m in adat[1:] if len(m) > i)


class Tabla:
    def __init__(self, szoveg, nev):
        self.fej, self.sorok = None, []
        for x in szoveg.lstrip('\ufeff').split('\n'):
            x = x.rstrip('\r')
            if not x or x.startswith('#'):
                continue
            if self.fej is None:
                self.fej = x.split('\t')
            else:
                self.sorok.append(x.split('\t'))
        if self.fej is None:
            raise NaploHiba('%s: nincs fejléc' % nev)
        self.nev, self._ix = nev, {}

    def keres(self, kulcs):
        oszlopok = tuple(sorted(kulcs))
        if any(o not in self.fej for o in oszlopok):
            raise NaploHiba('%s: ismeretlen kulcsoszlop: %s' % (self.nev, ', '.join(oszlopok)))
        if oszlopok not in self._ix:
            d = collections.defaultdict(list)
            hely = [self.fej.index(o) for o in oszlopok]
            for i, s in enumerate(self.sorok):
                d[tuple(s[j] if j < len(s) else None for j in hely)].append(i)
            self._ix[oszlopok] = d
        t = self._ix[oszlopok].get(tuple(kulcs[o] for o in oszlopok), [])
        if len(t) != 1:
            raise NaploHiba('%s: a kulcs %d sorra illik: %r' % (self.nev, len(t), kulcs))
        return t[0]

    def cella(self, i, mezo):
        if mezo not in self.fej or self.fej.index(mezo) >= len(self.sorok[i]):
            raise NaploHiba('%s: nincs `%s` mező' % (self.nev, mezo))
        return self.sorok[i][self.fej.index(mezo)]


def git_olvaso(gyoker, sha):
    cache = {}

    def olvas(rel):
        if rel not in cache:
            r = subprocess.run(['git', '-C', gyoker, 'show', '%s:%s' % (sha, rel)], capture_output=True)
            if r.returncode:
                raise NaploHiba('git show %s:%s: %s' % (sha[:9], rel, r.stderr.decode('utf-8', 'replace').strip()))
            cache[rel] = r.stdout.decode('utf-8-sig')
        return cache[rel]
    return olvas


class Cella:
    """Egy cella visszajátszása: a mai szöveg és a módosított szakaszok (kezd, veg, eredeti szöveg, csere-azonosítók)."""

    def __init__(self, szoveg):
        self.alap = self.szoveg = szoveg
        self.csoportok = []

    def lep(self, p, regi, uj, azon):
        if self.szoveg[p:p + len(regi)] != regi:
            raise NaploHiba('%s: a %d. karakternél nem a `regi` áll' % (azon, p))
        veg = p + len(regi)
        erintett = [g for g in self.csoportok if g[0] <= veg and p <= g[1]]
        kezd = min([p] + [g[0] for g in erintett])
        vege = max([veg] + [g[1] for g in erintett])
        eredeti, i = [], kezd
        for g in sorted(erintett):
            eredeti.append(self.szoveg[i:g[0]])
            eredeti.append(g[2])
            i = g[1]
        eredeti.append(self.szoveg[i:vege])
        azonok = [a for g in erintett for a in g[3]] + ([azon] if azon else [])
        d = len(uj) - len(regi)
        tobbi = [[g[0] + d, g[1] + d, g[2], g[3]] if g[0] > vege else g for g in self.csoportok if g not in erintett]
        self.csoportok = tobbi + [[kezd, vege + d, ''.join(eredeti), azonok]]
        self.szoveg = self.szoveg[:p] + uj + self.szoveg[veg:]

    def alakok(self, g, elotag='', utotag=''):
        """(szó szerinti, jel-sorozat) keretpár a módosított szakaszhoz, mindkettő (előtte, utána) vagy None. A keret
        addig bővül, amíg az utána-alak a Strong teljes várt szövegében (`elotag` + a mai cella + `utotag`)
        egyértelmű, és az előtte-alak ott az utána-alakon kívül nem áll. A keret szövege a végállapoté."""
        s, a, b = self.szoveg, g[0], g[1]
        egesz = elotag + s + utotag
        egesz_lit, egesz_jel = megjelenitett(egesz), jelek(egesz)
        lit = jel = None
        jel_nincs = False
        kor = 2
        while True:
            i, j = a, b
            while i > 0 and not s[i - 1].isspace():
                i -= 1
            while j < len(s) and not s[j].isspace():
                j += 1
            for _ in range(kor):
                while i > 0 and s[i - 1].isspace():
                    i -= 1
                while i > 0 and not s[i - 1].isspace():
                    i -= 1
                while j < len(s) and s[j].isspace():
                    j += 1
                while j < len(s) and not s[j].isspace():
                    j += 1
            utana = s[i:j]
            elotte = s[i:a] + g[2] + s[b:j]
            if lit is None:
                e, u = megjelenitett(elotte), megjelenitett(utana)
                ut_h = _helyek_szovegben(u, egesz_lit)
                if len(ut_h) == 1 and not _kivul(_helyek_szovegben(e, egesz_lit), ut_h):
                    lit = (e, u)
            # Ha a teljes cella jel-sorozata a cserével együtt sem változik (írásjel-csere), egyetlen kereté sem: a jel-
            # keretet nem keressük tovább. Ugyanaz az eredmény, de nem elemezzük a cellát szavanként bővülő keretben.
            if jel is None and kor == 10 and not jel_nincs:
                konyv = _konyv_vegen(elotag)
                jel_nincs = jelek(s[:a] + g[2] + s[b:], konyv) == jelek(s, konyv)
            if jel is None and not jel_nincs:
                konyv = _konyv_vegen(elotag + s[:i])
                e, u = jelek(elotte, konyv), jelek(utana, konyv)
                ut_h = _helyek_sorban(u, egesz_jel)
                if e != u and len(ut_h) == 1 and not _kivul(_helyek_sorban(e, egesz_jel), ut_h):
                    jel = (e, u)
            if (lit and (jel or jel_nincs)) or (i == 0 and j == len(s)):
                return lit, jel
            kor += 1


    def horgony(self, g):
        """A hely bemérése a környező szavakkal, ha a megjelenítő a keretet átírja: (bal szavak, jobb szavak, a köztük
        álló szöveg a végállapotban, a kivett, a beírt részlet). A szavak listája a cella szélén rövidebb lehet."""
        s, a, b = self.szoveg, g[0], g[1]
        bal = list(_HORGONYSZO.finditer(s, 0, a))
        bal = [m for m in bal if m.end() < a or not s[a:a + 1].isalpha()][-HORGONY_SZO:]
        jobb = [m for m in _HORGONYSZO.finditer(s, b) if m.start() > b or not s[max(0, b - 1):b].isalpha()][:HORGONY_SZO]
        kezd = bal[-1].end() if bal else 0
        veg = jobb[0].start() if jobb else len(s)
        return ([m.group(0) for m in bal], [m.group(0) for m in jobb], tomor(s[kezd:veg]), tomor(g[2]), tomor(s[a:b]))


HORGONY_SZO = 3
_HORGONYSZO = re.compile(r'[A-Za-zÀ-ɏ]{3,}')


def tomor(szoveg):
    """Szóközök nélkül, megjelenített alakban: az írásjelcserék összevetéséhez."""
    return re.sub(r'\s+', '', megjelenitett(szoveg))


_IDEZOJEL = str.maketrans({c: "'" for c in '„”“‘’‚"»«'})


def _takart(t):
    """A lap írásjel-takarítása (üres zárójel, kettőzött elválasztó) utáni alak, a tömör szövegen."""
    t = re.sub(r'\(\)', '', t)
    return re.sub(r'[,;.]+(?=\))', '', re.sub(r'[,;.]*([,;.])', r'\1', t)).rstrip(',;.')


def horgony_itelet(horgony, reszek):
    """(ítélet, ok) a környező szavakkal bemért helyen. `-` csak akkor, ha a környező szavak sem állnak a szövegben."""
    bal, jobb, vart, kivett, beirt = horgony
    if not bal and not jobb:
        return 'H', 'a helynek nincs bemérhető környezete'
    koz = r'[^A-Za-zÀ-ɏ]*(?:[A-Za-zÀ-ɏ]{1,2}(?![A-Za-zÀ-ɏ])[^A-Za-zÀ-ɏ]*)*'

    def minta(szavak):
        return koz.join(re.escape(w) for w in szavak)
    talalt, lat = [], False
    for r in reszek:
        t = megjelenitett(r)
        if bal and jobb:
            rx = r'(?<![A-Za-zÀ-ɏ])%s(?P<hely>.{0,%d}?)(?<![A-Za-zÀ-ɏ])%s(?![A-Za-zÀ-ɏ])' % (
                minta(bal), 2 * len(vart) + 60, minta(jobb))
        elif bal:
            rx = r'(?<![A-Za-zÀ-ɏ])%s(?P<hely>[^\n]{0,%d})' % (minta(bal), 2 * len(vart) + 60)
        else:
            rx = r'(?P<hely>.{0,%d}?)(?<![A-Za-zÀ-ɏ])%s(?![A-Za-zÀ-ɏ])' % (len(vart) + 4, minta(jobb))
        talalt += [tomor(m.group('hely')) for m in re.finditer(rx, t)]
        lat = lat or any(sz and re.search(r'(?<![A-Za-zÀ-ɏ])%s(?![A-Za-zÀ-ɏ])' % minta(sz), t) for sz in (bal, jobb))
    if not talalt:
        return ('H', 'a hely környezete látszik, a hely nem mérhető be') if lat else ('-', 'nem jelenik meg')
    if len(set(talalt)) > 1:
        return 'H', 'a környező szavak több helyre illenek'
    t = talalt[0]
    if t == vart:
        return 'J', ''
    # az idézőjelet a lap egységesíti; ha maga a csere is csak idézőjel, a különbség megmarad
    if kivett.translate(_IDEZOJEL) != beirt.translate(_IDEZOJEL):
        t, vart, kivett, beirt = (x.translate(_IDEZOJEL) for x in (t, vart, kivett, beirt))
        if t == vart:
            return 'J', ''
    if kivett and t.count(kivett) > vart.count(kivett):
        return 'R', 'a kivett részlet a helyén még áll: %r; ott: %r, várt: %r' % (kivett, t, vart)
    if not re.search(r'\w', kivett + beirt) and _takart(t) == _takart(vart):
        return 'J', ''              # írásjelcsere: a kivett nincs ott, a többi különbség a lap takarítása
    if (beirt and t.count(beirt) < vart.count(beirt)) or not (kivett or beirt):
        return 'H', 'a beírt részlet a helyén nem látszik: %r; ott: %r, várt: %r' % (beirt, t, vart)
    if kivett and kivett in vart:       # a kivett részlet máshol jogosan is áll: a darabszám nem bizonyít
        return 'H', 'a megjelenítő átírja a környezetet, a csere nem igazolható: %r' % t
    return 'J', ''


@functools.lru_cache(maxsize=8192)
def megjelenitett(szoveg):
    """Összevetéshez: NFC, irányjelek, jelölés nélkül, egyszeres szóközökkel."""
    s = re.sub(r'<[^>]+>', '', szoveg.replace('\\n', ' '))
    return elemzo.normalizal(re.sub(r'[*`_^]', '', s))


_JEGYZET = re.compile(r'\(\s*héber számozás:[^)]*\)|\(a Károli-fordításban[^)]*\)')
_SZO = re.compile(r'[A-Za-zÀ-ɏ]{3,}')


@functools.lru_cache(maxsize=4096)
def jelek(szoveg, kezdo=None):
    """A megjelenítés átalakításaira érzéketlen jel-sorozat: latin betűs szavak (legalább 3 betű) és igehelyek."""
    s = megjelenitett(szoveg)
    ki = [(m.start(), (m.group(0).lower(),)) for m in _SZO.finditer(_JEGYZET.sub(lambda m: ' ' * len(m.group(0)), s))]
    for h in elemzo.hivatkozasok(s, kezdo):
        for f, v in sorted(elemzo.azonositok(h)):
            ki.append((h.kezd, ('#', h.konyv, f, v)))
    return [x for _p, x in sorted(ki, key=lambda x: x[0])]


def _konyv_vegen(szoveg, farok=1500):
    """Az utolsó hivatkozás könyve. A könyvnév felülírja az örökölt állapotot, ezért elég a szöveg vége; ha abban nincs
    ismert könyvű hely, a vizsgált vég nő (hosszú szócikknél a teljes előtag elemzése helyenként perceket adna össze)."""
    while farok < len(szoveg):
        i = szoveg.find(' ', len(szoveg) - farok)
        if i < 0:
            break
        h = _hivek(megjelenitett(szoveg[i:]))
        if h and h[-1].konyv:
            return h[-1].konyv
        farok *= 4
    h = _hivek(megjelenitett(szoveg))
    return h[-1].konyv if h else None


def _helyek_szovegben(keret, szoveg):
    """Az alak egész szavas előfordulásai (átfedők is); mindkettő `megjelenitett` alakban."""
    if not keret:
        return []
    return [(m.start(1), m.end(1)) for m in re.finditer(r'(?<!\S)(?=(%s)(?!\S))' % re.escape(keret), szoveg)]


def _helyek_sorban(keret, sor):
    n = len(keret)
    if not n:
        return []
    elso = keret[0]
    return [(i, i + n) for i in range(len(sor) - n + 1) if sor[i] == elso and sor[i:i + n] == keret]


def _kivul(elotte, utana):
    """Az előtte-alak azon találatai, amelyek nem egy utána-alak találatán belül vannak."""
    return [x for x in elotte if not any(c <= x[0] and x[1] <= d for c, d in utana)]


def keret_itelet(keretek, reszek):
    """'R' (az előtte-alak áll), 'J' (csak az utána-alak), None (egyik sem) a megjelenített szövegrészeken; előbb szó
    szerint, majd jel-sorozattal."""
    lit, jel = keretek
    for keret, alakit, keres in ((lit, megjelenitett, _helyek_szovegben), (jel, jelek, _helyek_sorban)):
        if not keret or keret[0] == keret[1]:
            continue
        e_volt = u_volt = False
        for r in reszek:
            x = alakit(r)
            u = keres(keret[1], x)
            u_volt = u_volt or bool(u)
            e_volt = e_volt or bool(_kivul(keres(keret[0], x), u))
        if e_volt:
            return 'R'
        if u_volt:
            return 'J'
    return None


@functools.lru_cache(maxsize=4096)
def _hely_szamlalo(s):
    return collections.Counter((h.konyv, h.fej, h.vers) for h in elemzo.hivatkozasok(s) if h.konyv)


def hiv_valtozas(cella_alap, cella_veg, g):
    """A csoport által eltávolított és hozzáadott hivatkozások (halmaz)."""
    a, b, eredeti = g[0], g[1], g[2]
    elotte = cella_veg[:a] + eredeti + cella_veg[b:]

    x, y = _hely_szamlalo(elotte), _hely_szamlalo(cella_veg)
    return set((x - y)), set((y - x))


_BETUSOR = re.compile(r'[^\W\d_]+(?:[\u0300-\u036f\u0591-\u05c7]+[^\W\d_]*)*')


_LATIN = re.compile(r'[A-Za-zÀ-ɏ]+$')


def kivett_szavak(cella_veg, g):
    """A csere által kivett szavak, amelyek a másik nyelvben is hibának számítanak: nem latin szó, vagy elírás."""
    a, b, eredeti = g[0], g[1], g[2]
    i, j = a, b
    while i > 0 and not cella_veg[i - 1].isspace():
        i -= 1
    while j < len(cella_veg) and not cella_veg[j].isspace():
        j += 1

    def szavak(s):
        return collections.Counter(_BETUSOR.findall(megjelenitett(s)))
    elotte, utana = szavak(cella_veg[i:a] + eredeti + cella_veg[b:j]), szavak(cella_veg[i:j])
    kivett, beirt = elotte - utana, utana - elotte
    # latin betűs szó csak elírás-javításként vethető össze a másik nyelvvel (Verfiuchung → Verfluchung): a fordítás
    # (Aeschylus → Aiszkhülosz) régi szava az angolban jogosan áll
    return [w for w in kivett if not _LATIN.match(w) or
            (len(w) >= 4 and any(difflib.SequenceMatcher(None, w.lower(), x.lower()).ratio() >= 0.8 for x in beirt))]


@functools.lru_cache(maxsize=4096)
def _hivek(szoveg):
    """Az elemző eredménye gyorsítótárazva (a hívók nem módosítják)."""
    return tuple(elemzo.hivatkozasok(szoveg))


def _db_hiv(reszek, c):
    e = [elemzo.szamol(_hivek(r), [c]) for r in reszek] or [(0, 0)]
    return max(x[0] for x in e), max(x[1] for x in e)


def _db_szo(reszek, szo):
    return max((len(elemzo.szo_helyek(megjelenitett(r), szo)) for r in reszek), default=0)


def masik_nyelv(reszek, alap_reszek, levett, uj, szavak, varhato):
    """(ítélet, ok) azon a szövegen, amelynek nyelvét a csere nem írja: a régi nem állhat többször, mint a javított
    nyelv várt szövegében (`varhato`); `J` csak akkor, ha a hely ott látszik. `alap_reszek`: ugyanez a réteg az
    alapállapotban (None: nem renderelhető)."""
    if not (levett or uj):
        for w in szavak:
            if _db_szo(reszek, w) > _db_szo([varhato], w):
                return 'R', 'a kivett szó a másik nyelvben még áll: %r' % w
        return '-', 'szövegcsere, a másik nyelv szövege más'
    for c in levett:
        n, ketes = _db_hiv(reszek, c)
        if n > _db_hiv([varhato], c)[0]:
            return 'R', 'a régi hivatkozás %s %d:%d még áll' % c
        if ketes:
            return 'H', 'kétes: %d:%d ismeretlen könyvvel áll' % c[1:]
    if uj and all(_db_hiv(reszek, c)[0] >= max(1, _db_hiv([varhato], c)[0]) for c in uj):
        return 'J', ''
    if alap_reszek is None:
        return 'H', 'a hely nem látszik, és az alapállapot nem mérhető'
    eltunt = any(_db_hiv(reszek, c)[0] < _db_hiv(alap_reszek, c)[0] for c in levett)
    if eltunt and all(_db_hiv(reszek, c)[0] > _db_hiv(alap_reszek, c)[0] for c in uj):
        return 'J', ''
    if levett and not any(_db_hiv(alap_reszek, c)[0] for c in levett):
        return '-', 'a hely a másik nyelvben nem jelenik meg'
    if not any(_db_hiv(alap_reszek, c)[0] for c in set(levett) | set(uj)):
        return '-', 'a hely a másik nyelvben nem jelenik meg'
    if not uj:
        return '-', 'törlés: a megmaradt hivatkozás a másik nyelvben nem azonosítható'
    return 'H', 'az új hivatkozás nem látszik, pedig a hely az alapállapotban megjelent'


_REND = {'R': 3, 'H': 2, 'J': 1, '-': 0}


def _rosszabb(x, y):
    return y if _REND[y[0]] > _REND[x[0]] else x


class Hely:
    def __init__(self, azon, szotar, strong, nyelv, tabla, mezo, kulcs, cella, csoport, ok=''):
        self.azon, self.szotar, self.strong, self.nyelv = azon, szotar, strong, nyelv
        self.tabla, self.mezo, self.kulcs, self.cella, self.csoport = tabla, mezo, kulcs, cella, csoport
        self.ok = ok


def helyek(sorok, olvaso):
    """A napló élő csere-sorai helyekként (a visszavont kimarad, a származtatott nem hely) a visszajátszás után, és a
    cellák: ({(tábla, sorindex, mező): Cella}, [Hely], tábláк)."""
    visszavont = {r['vonatkozik'] for r in sorok if r['fajta'] == 'visszavonas'}
    azonok = {r['azon'] for r in sorok if r['fajta'] == 'csere'}
    if visszavont - azonok:
        raise NaploHiba('visszavonás ismeretlen sorra: %s' % ', '.join(sorted(visszavont - azonok)))
    tablak, cellak, info = {}, {}, {}
    for r in sorok:
        if r['fajta'] == 'szarmaztatott':
            continue
        kulcs = kulcs_bont(r['kulcs'])
        if (r['tabla'], r['mezo']) not in TABLAK:
            raise NaploHiba('%s: nincs mérő ehhez: tábla %r, mező %r' % (r['azon'], r['tabla'], r['mezo']))
        szotar, nyelv, st_oszlop = TABLAK[(r['tabla'], r['mezo'])]
        szotar = szotar or kulcs.get('szotar')
        if r['tabla'] == FORDITASOK and szotar not in ('BDB', 'Thayer'):
            raise NaploHiba('%s: nincs mérő a %r fordítás-sorhoz' % (r['azon'], szotar))
        strong = kulcs.get(st_oszlop) or ''
        if re.fullmatch(r'[HG]\d{1,3}', strong):
            strong = strong[0] + strong[1:].zfill(4)
        if not re.fullmatch(r'[HG]\d{4}[a-z]?', strong):
            raise NaploHiba('%s: a kulcsban nincs `%s` Strong' % (r['azon'], st_oszlop))
        if r['tabla'] not in tablak:
            tablak[r['tabla']] = Tabla(olvaso(r['tabla']), r['tabla'])
        t = tablak[r['tabla']]
        i = t.keres(kulcs)
        ck = (r['tabla'], i, r['mezo'])
        if ck not in cellak:
            cellak[ck] = Cella(t.cella(i, r['mezo']))
        cellak[ck].lep(int(r['pozicio']), r['regi'], r['uj'], r['azon'] if r['fajta'] == 'csere' else None)
        if r['fajta'] == 'csere' and r['azon'] not in visszavont:
            info[r['azon']] = (ck, szotar, strong, nyelv, kulcs, r['ok'])
    ki = []
    for azon, (ck, szotar, strong, nyelv, kulcs, ok) in info.items():
        g = next(g for g in cellak[ck].csoportok if azon in g[3])
        ki.append(Hely(azon, szotar, strong, nyelv, ck[0], ck[2], kulcs, ck, g, ok))
    return cellak, ki, tablak


def vart_szoveg(cellak, tablak, hely):
    """A szótár-nyelv réteg végállapot szerint várt szövege a Strongra (az alap táblája a visszajátszott cellákkal)."""
    t = tablak[hely.tabla]
    st_oszlop = TABLAK[(hely.tabla, hely.mezo)][2]
    i_st = t.fej.index(st_oszlop)
    if not hasattr(t, 'strong_sorok'):
        t.strong_sorok = {}
        for i, s in enumerate(t.sorok):
            if len(s) > i_st:
                t.strong_sorok.setdefault((i_st, s[i_st]), []).append(i)
    szurt = []
    for i in sorted({i for k in {hely.strong, hely.kulcs.get(st_oszlop)} for i in t.strong_sorok.get((i_st, k), ())}):
        if hely.tabla == FORDITASOK and (t.cella(i, 'szotar') != hely.szotar or t.cella(i, 'mezo') != 'forditas_hu'
                                         or t.cella(i, 'allapot') == 'elavult'):
            continue
        c = cellak.get((hely.tabla, i, hely.mezo))
        szurt.append(c.szoveg if c else t.cella(i, hely.mezo))
    return '\n'.join(szurt)


def mai_cella(gyoker, tablak, hely):
    if hely.tabla not in tablak:
        with open(os.path.join(gyoker, hely.tabla), encoding='utf-8-sig', newline='') as f:
            tablak[hely.tabla] = Tabla(f.read(), hely.tabla)
    t = tablak[hely.tabla]
    return t.cella(t.keres(hely.kulcs), hely.mezo)


def naplo_fajlok(gyoker, lanc):
    ut = os.path.join(gyoker, NAPLO_MAPPA, lanc, 'naplo.tsv')
    return [ut] if os.path.isfile(ut) else []


def _reszek(reteg, nyelv, szotar):
    """A megjelenített réteg szövegrészei egy nyelven; None, ha a réteg nem renderelhető."""
    if reteg is None or 'h' in reteg or 'x' in reteg:
        return None
    if 't' in reteg:
        return [reteg['t']]
    hu = [reteg['hu']] + ([reteg['teljes']] if reteg.get('teljes', '').strip() else [])
    if szotar in ('SECE', 'LSJ'):
        return ['\n'.join(hu + [reteg['en']])]
    return [reteg['en']] if nyelv == 'angol' else hu


def _sajat_nyelv(keretek, ma, alap, horgony):
    """(ítélet, ok) egy megjelenített rétegen a csere nyelvén; `ma`, `alap`: szövegrészek (alap: None, ha hibás)."""
    if keretek == (None, None):
        return 'H', 'nem egyértelmű hely'
    e = keret_itelet(keretek, ma)
    if e == 'R':
        return 'R', 'az előtte-alak áll: %r' % ((keretek[0] or keretek[1])[0],)
    if e == 'J':
        return 'J', ''
    e, ok = horgony_itelet(horgony, ma)
    if e != '-':
        return e, ok
    if alap is not None and keret_itelet(keretek, alap) is None and horgony_itelet(horgony, alap)[0] == '-':
        return '-', 'nem jelenik meg'
    return 'H', 'egyik alak sem található, a hely az alapállapotban megjelent, vagy az nem mérhető: %r' % (
        (keretek[0] or keretek[1]),)


def negy_szam(gyoker, lanc, mero, olvaso_gyar=None, fajlok=None, alap_mero_gyar=None):
    """(rendben-e, kimeneti sorok). `mero`: feladat -> {'retegek': ...} a mai fán; `olvaso_gyar`: sha -> (rel ->
    szöveg); `alap_mero_gyar`: sha -> mérő az `alap` commit fáján (nélküle a „nem jelenik meg” nem igazolható: H)."""
    olvaso_gyar = olvaso_gyar or (lambda sha: git_olvaso(gyoker, sha))
    fajlok = naplo_fajlok(gyoker, lanc) if fajlok is None else fajlok
    if not fajlok:
        return False, ['hiányzó napló: %s/%s/naplo.tsv' % (NAPLO_MAPPA, lanc)]
    try:
        alap, sorok = None, []
        for f in fajlok:
            a, s = naplo_olvas(f, lanc)
            alap = alap or a
            sorok += s
        if not sorok:
            return False, ['üres napló']
        cellak, hl, alap_tablak = helyek(sorok, olvaso_gyar(alap))
        if not hl:
            return False, ['nincs élő csere a naplóban (N = 0)']
        valt = {h.azon: hiv_valtozas(cellak[h.cella].alap, cellak[h.cella].szoveg, h.csoport) for h in hl}
        kell = collections.defaultdict(set)
        for h in hl:
            kell[(h.szotar, h.strong)] |= valt[h.azon][1]
        feladat = {'helyek': [{'szotar': s, 'strong': st, 'hivek': sorted(v)} for (s, st), v in sorted(kell.items())]}
        eredmeny = mero(feladat)
        mert = eredmeny['retegek']
        if not mert:
            return False, ['a mérő 0 elemet vizsgált']
        renderhiba = [('mai', eredmeny.get('renderhiba', {}))]
        karoli = {}
        for k, v in eredmeny.get('karoli', {}).items():
            _szotar, strong, hiv = k.split('|')
            konyv, cv = hiv.rsplit(' ', 1)
            karoli[(strong, konyv) + tuple(map(int, cv.split(':')))] = {tuple(map(int, x.split(':'))) for x in v}
        alap_mert = {}
        if alap_mero_gyar:
            alap_eredmeny = alap_mero_gyar(alap)(feladat)
            alap_mert = alap_eredmeny['retegek']
            renderhiba.append(('alap', alap_eredmeny.get('renderhiba', {})))

        # a Strong várt szövege nyelvenként: a csere forrástáblája (BDB magyarnál elsőbb a szakasztábla)
        forras = {}
        for h in sorted(hl, key=lambda h: h.tabla == FORDITASOK):
            forras.setdefault((h.szotar, h.strong, h.nyelv), h)
        varhatok = {k: vart_szoveg(cellak, alap_tablak, h) for k, h in forras.items()}

        mai_tablak = {}
        szamok = {n: [0, 0, collections.Counter()] for n in ('angol', 'magyar', 'cikk', 'olvaso')}
        hibak = []

        def jegyez(nev, h, jegy, ok):
            if jegy == '-':
                szamok[nev][2][ok] += 1
                return
            szamok[nev][1] += 1
            if jegy == 'J':
                szamok[nev][0] += 1
            else:
                hibak.append('%s %s %s %s: %s %s' % (nev, h.azon, h.szotar, h.strong, jegy, ok))

        urithetok = kiuritesi_kulcsok(gyoker)
        karoli_strong = {}
        for x, v in karoli.items():
            karoli_strong.setdefault(x[0], {})[x[1:]] = v
        for sorszam, h in enumerate(hl):
            if sorszam % 2000 == 1999:
                print('... %d/%d hely' % (sorszam + 1, len(hl)), file=sys.stderr, flush=True)
            c = cellak[h.cella]
            kulcs = '%s|%s' % (h.szotar, h.strong)
            retegek, alapr = mert[kulcs], alap_mert.get(kulcs)
            levett, uj = valt[h.azon]
            szavak = kivett_szavak(c.szoveg, h.csoport)
            L = h.nyelv
            M = 'magyar' if L == 'angol' else 'angol'
            sajat = vart_szoveg(cellak, alap_tablak, h)
            i = sajat.find(c.szoveg)
            keretek = c.alakok(h.csoport, sajat[:max(i, 0)], sajat[i + len(c.szoveg):] if i >= 0 else '')
            varhato = varhatok[(h.szotar, h.strong, L)]
            varhato_M = varhatok.get((h.szotar, h.strong, M), varhato)
            urit = h.ok == KIURITES_OK and h.tabla == KIURITES_TABLA and c.szoveg == ''
            kiurites = urit and '|'.join('%s=%s' % x for x in h.kulcs.items()) in urithetok
            # a csere nyelvének nyers rétege: a mai cella
            try:
                cella = mai_cella(gyoker, mai_tablak, h)
                if urit and not kiurites:
                    jegyez(L, h, 'H', LISTAN_KIVUL)
                elif kiurites:
                    jegyez(L, h, 'R' if cella else 'J', 'a mai cella nem üres' if cella else '')
                elif keretek == (None, None):
                    jegyez(L, h, 'H', 'nem egyértelmű hely')
                else:
                    e = keret_itelet(keretek, [cella])
                    jegyez(L, h, e or 'H', '' if e == 'J' else 'a mai cella: %r' % (keretek[0] or keretek[1],))
            except NaploHiba as x:
                jegyez(L, h, 'H', str(x))
            # a másik nyelv nyers rétege
            r = retegek[M]
            if 'x' in r:
                jegyez(M, h, '-', r['x'])
            elif 'h' in r:
                # „-” csak hiányzó adatnál: a mindkét fán hibára futó renderelés nem tűnhet el a számból
                nincs = alapr and 'h' in alapr[M] and not (r.get('kivetel') or alapr[M].get('kivetel'))
                jegyez(M, h, '-' if nincs else 'H', r['h'])
            else:
                jegyez(M, h, *masik_nyelv([r['t']], _reszek(alapr and alapr[M], M, h.szotar), levett, uj, szavak,
                                          varhato_M))
            # cikk
            r = retegek['cikk']
            a_cikk = alapr and alapr['cikk']
            if 'x' in r:
                jegyez('cikk', h, '-', r['x'])
            elif h.tabla == FORDITASOK and h.szotar == 'BDB':
                jegyez('cikk', h, '-', 'a cikk a bdb_szakasz_hu-t olvassa')
            elif 'h' in r:
                jegyez('cikk', h, 'H', r['h'])
            elif h.szotar == 'SECE':
                e_l = elemzo.sece_elemek(c.alap, h.strong)
                u_l = elemzo.sece_elemek(c.szoveg, h.strong)
                if e_l is None or u_l is None:
                    jegyez('cikk', h, 'H', 'nincs megfelelő-lista')
                elif e_l == u_l:
                    jegyez('cikk', h, '-', 'a csere a megfelelő-listán kívüli')
                else:
                    lista = [elemzo.normalizal(x) for x in r['lista']]
                    rossz = [x for x in e_l if x not in u_l and x in lista]
                    hiany = [x for x in u_l if x not in e_l and x not in lista]
                    jegyez('cikk', h, 'R' if rossz else 'H' if hiany else 'J', 'lista: %s %s' % (rossz, hiany))
            else:
                if L == 'magyar':
                    e = _sajat_nyelv(keretek, [r['t']], _reszek(a_cikk, L, h.szotar), c.horgony(h.csoport))
                else:
                    e = masik_nyelv([r['t']], _reszek(a_cikk, 'magyar', h.szotar), levett, uj, szavak,
                                    varhatok.get((h.szotar, h.strong, 'magyar'), varhato))
                if h.szotar == 'BDB':
                    hivek = list(_hivek(r['t']))
                    for k, f, v in sorted(uj):
                        jel = itelet.szam_hiba((k, f, v), karoli.get((h.strong, k, f, v)), hivek,
                                               karoli_strong.get(h.strong, {}))
                        if jel and e[0] != 'R':
                            e = (jel, '%s: %s %d:%d' % (itelet.KAROLI_HIBA[jel], k, f, v))
                jegyez('cikk', h, *e)
            # olvasó
            r = retegek['olvaso']
            a_olv = alapr and alapr['olvaso']
            if urit and not kiurites:
                jegyez('olvaso', h, 'H', LISTAN_KIVUL)
            elif 'h' in r:
                jegyez('olvaso', h, '-' if kiurites and r['h'] == NINCS_BLOKK else 'H', r['h'])
            else:
                e = _sajat_nyelv(keretek, _reszek(r, L, h.szotar), _reszek(a_olv, L, h.szotar),
                                 c.horgony(h.csoport))
                if h.szotar not in ('SECE', 'LSJ') and any(x.strip() for x in _reszek(r, M, h.szotar)):
                    e = _rosszabb(e, masik_nyelv(_reszek(r, M, h.szotar), _reszek(a_olv, M, h.szotar), levett, uj,
                                                 szavak, varhato_M))
                jegyez('olvaso', h, *e)

        rendben = not hibak
        ki = []
        for nev, cim in (('angol', 'angol'), ('magyar', 'magyar'), ('cikk', 'cikk (lap nélkül mérve)'),
                         ('olvaso', 'olvasó')):
            jo, n, okok = szamok[nev]
            sor = '%s %d/%d' % (cim, jo, n)
            if okok:
                sor += '; `-` %d: %s' % (sum(okok.values()), ', '.join('%s (%d)' % x for x in sorted(okok.items())))
            elif not n:
                rendben = False
                sor += '; nem mért és nincs ok'
            eh = ['%s %s %d/%d' % (fa, k, v[0], v[1]) for fa, d in renderhiba for k, v in sorted(d.items()) if k == nev]
            if eh:
                sor += '; renderelési hiba: %s' % ', '.join(eh)
            ki.append(sor)
        return rendben, ki + hibak
    except NaploHiba as e:
        return False, ['naplóhiba: %s' % e]
