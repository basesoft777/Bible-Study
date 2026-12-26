#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F281: az angol szöveg jelölése a blokkok HTML-jében, és a jelöletlen angol felismerése (a kivonat és a kapu közös modulja).

`jelol(kid, html)`: ahol a forrás csak angol (szótárdefiníció, domén, morfológia), a cella vagy bekezdés `lang="en"`-t és
`en-er` osztályt kap, az oszlopfej „(angol eredeti)” feliratot. `gyanus(html)`: a jelöletlen szövegrészek, amelyek angolnak látszanak.
"""
import functools
import os
import re
import sys
from html import escape
from html.parser import HTMLParser

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

URES = {'br', 'hr', 'wbr'}
CIMKE = 'angol eredeti'

# kártya -> az angol tartalmú oszlopok fejléce
OSZLOP = {
    'szo.mcged': {'Glossza'}, 'szo.oshl': {'Angol meghatározás'}, 'szo.sdbh': {'Domén', 'Glossza'}, 'szo.sdgnt': {'Domén', 'Glossza'},
    'szo.szotar': {'Gyök / származtatás'}, 'szo.tbesh': {'Jelentés'}, 'szo.ubs_dbh': {'Domén', 'Glossza (angol)', 'Definíció (angol)'},
    'szo.usz': {'Jelentés (UBS)'}, 'vers.lxx_szavak': {'Morf'}, 'vers.macula_gorog': {'Gloss'}, 'vers.macula_morf': {'Szófaj', 'Gloss'},
    'vers.nave': {'Téma', 'Cím'}, 'vers.ubs': {'Domén', 'Rövid definíció', 'Glosszák'},
}
# kártya -> az angol tartalmú elemek (tag, osztály; '' = bármely osztály)
SZOVEG = {('div', 'szoveg')}
ELEM = {
    'szo.lsj': SZOVEG, 'szo.sece_g': SZOVEG, 'szo.sece_h': SZOVEG, 'szo.thayer': SZOVEG, 'szo.tbesg': SZOVEG, 'szo.tw_g': SZOVEG | {('h4', '')}, 'szo.tw_h': SZOVEG | {('h4', '')},
    'szo.ebben': {('span', 'dom')},
}
# a magyar fordításban benn maradt angol töredék: csak ezekben a szótárakban jelölhető szövegcsomónként (máshol a kapu buktat)
SZOCIKK = {'szo.bdb_apparatus', 'szo.bdb_angol', 'szo.magyar_gorog'}
MARADEK = SZOCIKK | {'t.bdb_aranyminta', 't.bdb_forras_javitas'}   # a két utóbbi a forrást idézi
# angol felismerés futamonként: a magyar ékezetes betűs vagy jellegzetesen magyar szó megszakítja a futamot. Az „a”, „is”, „be”, „as” mindkét
# nyelvben szó, ezért egyik oldalra sem számít.
SZO = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)?")
EN_SZO = frozenset("""the of and to in with from by for was were which that or on at are this these his her him he she it they them their not but into
when who whom whose after before verb noun adjective adverb conjunction preposition see word names name god people father speak dead root article
person human followed especially used denoting between elsewhere only usually often also compare read without against has have had been one
if then than through under over upon would should shall will may might must can could out up down such so all any some each both""".split())
HU_SZO = frozenset("az és hogy nem egy volt meg el mint vagy ige csak itt ott aki ami amely ez ezek azok lesz lenni valaki valami valamit vö ill stb".split())
HU_SZO_TO = re.compile('^(?:szavunk|angol|latinul|görög|kiadás|jegyzet|fejezet|kapcsolat)')
GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HU_BETU = re.compile('[őűáéíóöúü]', re.IGNORECASE)


@functools.lru_cache(maxsize=None)
def magyar_szavak():
    """Az ékezet nélküli magyar szavak („mi”, „amelyet”, „legyenek”): a Károli-szöveg szókészlete a King James szókészlete nélkül."""
    return _szavak('Karoli_1908.tsv') - _szavak('KJV_teljes_szoveg.tsv') - EN_SZO


@functools.lru_cache(maxsize=None)
def _szavak(nev):
    with open(os.path.join(GYOKER, 'konkordancia', nev), encoding='utf-8-sig') as f:
        return set(re.findall(r'[^\W\d_]{2,}', f.read().lower()))


class Csomo:
    def __init__(self, tag, attr):
        self.tag, self.attr, self.gy = tag, attr, []

    def osztaly(self):
        return (self.attr.get('class') or '').split()

    def bejar(self):
        yield self
        for g in self.gy:
            if isinstance(g, Csomo):
                yield from g.bejar()

    def szoveg(self):
        return ''.join(g if isinstance(g, str) else g.szoveg() for g in self.gy)


class Fa(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.gyoker = Csomo(None, {})
        self.verem = [self.gyoker]
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        cs = Csomo(tag, {k: v or '' for k, v in attrs})
        self.verem[-1].gy.append(cs)
        if tag not in URES:
            self.verem.append(cs)

    def handle_endtag(self, tag):
        if tag not in URES and len(self.verem) > 1:
            self.verem.pop()

    def handle_data(self, data):
        self.verem[-1].gy.append(data)


def html_ir(cs):
    belso = ''.join(escape(g, quote=False) if isinstance(g, str) else html_ir(g) for g in cs.gy)
    if cs.tag is None:
        return belso
    if cs.tag in URES:
        return '<%s>' % cs.tag
    a = ''.join(' open' if k == 'open' else ' %s="%s"' % (k, escape(v, quote=True)) for k, v in sorted(cs.attr.items()))
    return '<%s%s>%s</%s>' % (cs.tag, a, belso, cs.tag)


KIVETEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'angol_kivetel.tsv')


def kivetelek(ut=KIVETEL):
    """{(szó, részlet): ok}: a magyar szócikkben jogosan álló angol részek, név szerint (idézett angol fordítás, cím, magyarázott angol szó)."""
    ki = {}
    with open(ut, encoding='utf-8') as f:
        for sor in f:
            c = sor.rstrip('\r\n').split('\t')
            if sor.startswith('#') or c[0] == 'strong':
                continue
            ki[c[0], c[1]] = c[2]
    return ki


def toredekek(html):
    """A magyar szövegben jelölt angol részek (`en-maradek`) szövege."""
    return [x.szoveg() for x in Fa(html).gyoker.bejar() if 'en-maradek' in x.osztaly()] if html and 'en-maradek' in html else []


UBS_JEL = re.compile(r'\{L:([^<>{}]*)(?:<[^<>]*>)?\}(?:\[[a-z]\])?')
UBS_KOD = re.compile(r'\s*\{(?:N|D):[^{}]*\}')
UBS_VERS = re.compile(r'\{S:(\d{3})(\d{3})(\d{3})\d*\}')


@functools.lru_cache(maxsize=None)
def _konyvek():
    """A 66 könyv magyar rövidítése a Biblia sorrendjében (az UBS háromjegyű könyvszáma szerint)."""
    with open(os.path.join(GYOKER, 'konkordancia', 'Konyv_normalizalo_tabla.tsv'), encoding='utf-8-sig') as f:
        ki = [x.split('\t')[1] for x in f if x.strip() and not x.startswith('#')][1:67]
    if ki[0] != '1Móz' or ki[39] != 'Mt' or ki[65] != 'Jel':
        raise RuntimeError('a könyvtábla sorrendje nem a várt')
    return ki


def tiszta(html):
    """A nyers forrásjelek nélkül: a TBESH dőlt betűs jele elem lesz, az UBS belső kódja (lábjegyzet- és doménszám) eltűnik, a szó megmarad."""
    if not html:
        return html
    html = re.sub(r'&lt;(/?i)&gt;', r'<\1>', html)
    if not re.search(r'\{[A-Z]:', html):
        return html
    fa = Fa(html).gyoker
    for cs in fa.bejar():
        for i, g in enumerate(cs.gy):
            if isinstance(g, str):
                g = UBS_KOD.sub('', UBS_JEL.sub(r'\1', g))
                cs.gy[i] = UBS_VERS.sub(lambda m: '%s %d:%d' % (_konyvek()[int(m.group(1)) - 1], int(m.group(2)), int(m.group(3))), g)
    return html_ir(fa)


def _ubs_nyelv(div):
    """Az UBS DNTG egy jelentése: ahol van magyar fordítás, csak a domén angol; ahol nincs, az egész bekezdés. Az ékezet nélküli magyar
    glosszát („Szellem; Isten Szelleme”) a mellette álló magyar meghatározás és az angol szókészlet hiánya igazolja."""
    bek = [(p, ''.join(x if isinstance(x, str) else x.szoveg() if x.tag == 'b' else '' for x in p.gy))
           for p in div.gy if isinstance(p, Csomo) and p.tag == 'p' and 'megj' not in p.osztaly()]
    van = any(HU_BETU.search(t) for _, t in bek)
    for p, t in bek:
        if not HU_BETU.search(t) and not (van and not set(re.findall(r'[^\W\d_]{2,}', t.lower())) & _szavak('KJV_teljes_szoveg.tsv')):
            _angolra(p)
            continue
        p.attr['class'] = ' '.join(p.osztaly() + ['hu-ford'])
        for x in p.gy:
            if isinstance(x, Csomo) and x.tag == 'span' and 'azonosító' not in x.szoveg():
                _angolra(x)


def _angolra(cs):
    """Jelöli az elemet, ha van benne latin betűs szó, és nincs benne már jelölt angol rész (ott a külső szöveg magyar)."""
    if not re.search(r'[A-Za-z]{2}', cs.szoveg()) or any(x.attr.get('lang') == 'en' for x in cs.bejar()):
        return False
    cs.attr['lang'] = 'en'
    cs.attr['class'] = ' '.join(cs.osztaly() + ['en-er'])
    return True


def jelol(kid, html):
    if not html:
        return html
    alap = kid.replace('@g', '')
    fa = Fa(html).gyoker
    for cs in list(fa.bejar()):
        if cs.tag == 'details' and 'angol-eredeti' in cs.osztaly():
            for g in cs.gy:
                if isinstance(g, Csomo) and g.tag != 'summary':
                    g.attr.setdefault('lang', 'en')
        if cs.tag == 'table' and alap in OSZLOP:
            fejek = [x for x in cs.bejar() if x.tag == 'th']
            for i, f in enumerate(fejek):
                if f.szoveg() not in OSZLOP[alap]:
                    continue
                n = [_angolra(td[i]) for tr in cs.bejar() if tr.tag == 'tr'
                     for td in [[x for x in tr.gy if isinstance(x, Csomo) and x.tag == 'td']] if i < len(td)]
                if any(n):
                    f.gy.append(' (%s)' % (CIMKE if all(n) else 'ahol nincs magyar: ' + CIMKE))
        for tag, oszt in ELEM.get(alap, ()):
            if cs.tag == tag and (not oszt or oszt in cs.osztaly()) and not {'forras', 'megj'} & set(cs.osztaly()):
                _angolra(cs)
        if alap == 'szo.ubs_dntg' and 'ubs-jelentes' in cs.osztaly():
            _ubs_nyelv(cs)
        if alap == 'szo.ebben' and 'ubs' in cs.osztaly() and 'még nincs' in cs.szoveg():
            for x in cs.gy:
                if isinstance(x, Csomo) and 'gl' in x.osztaly():
                    x.gy = [g.replace('Glosszák: ', '') if isinstance(g, str) else g for g in x.gy]
                    _angolra(x)
    if alap in MARADEK:
        _maradek_jelol(fa)
    return html_ir(fa)


def angol_futamok(g):
    """[(kezdet, vég)]: az angolnak látszó részek egy szövegben (legalább 3 szó, köztük legalább 2 angol jelzőszó)."""
    szegmensek, akt = [], []
    for m in SZO.finditer(g):
        w = m.group(0).lower()
        if not re.match('[a-zà-ɏ]', w):
            continue   # héber, görög: nem szakít meg és nem számít
        if m.start() and g[m.start() - 1] == '-':
            continue   # magyar rag („-on”, „-to”)
        if HU_BETU.search(w) or w in HU_SZO or HU_SZO_TO.match(w) or w in magyar_szavak():
            szegmensek.append(akt)
            akt = []
        else:
            akt.append((m.start(), m.end(), w in EN_SZO))
    szegmensek.append(akt)
    ki = []
    for s in szegmensek:
        en = [i for i, x in enumerate(s) if x[2]]
        if len(en) < 2:
            continue
        s = s[max(0, en[0] - 3):en[-1] + 7]
        while s and s[0][1] - s[0][0] == 1 and g[s[0][0]] != 'I':   # magyar névelő vagy pontjel („a Journal of”, „b. in”)
            s = s[1:]
        if len(s) >= 3 and len(en) / len(s) >= 0.15:
            ki.append((s[0][0], s[-1][1]))
    return ki


def _magyar_csomok(cs, nyelv='hu'):
    """(szülő, index, szöveg) minden magyarként álló szövegcsomóra; a forrássor és a jelölt nyelvű rész kimarad."""
    nyelv = cs.attr.get('lang') or nyelv
    if 'forras' in cs.osztaly() or nyelv != 'hu':
        return
    for i, g in enumerate(cs.gy):
        if isinstance(g, Csomo):
            yield from _magyar_csomok(g, nyelv)
        else:
            yield cs, i, g


def _maradek_jelol(fa):
    csere = {}
    for cs, i, g in list(_magyar_csomok(fa)):
        f = angol_futamok(g)
        if f:
            csere.setdefault(id(cs), (cs, {}))[1][i] = f
    for cs, helyek in csere.values():
        uj = []
        for i, g in enumerate(cs.gy):
            hely = 0
            for k, v in helyek.get(i, ()):
                sp = Csomo('span', {'class': 'en-maradek', 'lang': 'en'})
                sp.gy.append(g[k:v])
                uj += [g[hely:k], sp]
                hely = v
            uj.append(g[hely:] if hely else g)
        cs.gy = uj


def gyanus(html):
    """A magyarként álló, de angolnak látszó szövegrészek (a forrássor nélkül)."""
    return [g[k:v] for _cs, _i, g in _magyar_csomok(Fa(html).gyoker) for k, v in angol_futamok(g)]
