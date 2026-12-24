#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F281: az angol szöveg jelölése a blokkok HTML-jében, és a jelöletlen angol felismerése (a kivonat és a kapu közös modulja).

`jelol(kid, html)`: ahol a forrás csak angol (szótárdefiníció, domén, morfológia), a cella vagy bekezdés `lang="en"`-t és
`en-er` osztályt kap, az oszlopfej „(angol eredeti)” feliratot. `gyanus(html)`: a jelöletlen szövegrészek, amelyek angolnak látszanak.
"""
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
    'szo.ubs_dntg': {('p', '')}, 'szo.ebben': {('span', 'dom')},
}
# a magyar fordításban benn maradt angol töredék: csak ezekben a szótárakban jelölhető szövegcsomónként (máshol a kapu buktat)
MARADEK = {'szo.bdb_apparatus', 'szo.bdb_angol', 'szo.magyar_gorog'}
EN_SZO = re.compile(r"\b(the|of|and|to|in|with|from|by|for|is|was|which|that|as|or|on|at|be|verb|noun|see|word|conjunction|preposition|"
                    r"names|god|action|people|father|speak|dead|root|article|names?|person|human)\b", re.IGNORECASE)
HU_SZO = re.compile(r"\b(az?|és|hogy|nem|egy|is|volt|meg|el|mint|vagy|ige|főnév|való)\b|[őűáéíóöúü]", re.IGNORECASE)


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
        if alap == 'szo.ebben' and 'ubs' in cs.osztaly() and 'még nincs' in cs.szoveg():
            for x in cs.gy:
                if isinstance(x, Csomo) and 'gl' in x.osztaly():
                    x.gy = [g.replace('Glosszák: ', '') if isinstance(g, str) else g for g in x.gy]
                    _angolra(x)
    if alap in MARADEK:
        _maradek_jelol(fa)
    return html_ir(fa)


def _angolnak_latszik(g):
    t = re.sub(r'-?(?:on|en|be)/-?\w+|/-?(?:on|en|be)\b', ' ', g)
    return len(EN_SZO.findall(t)) >= 2 and not HU_SZO.search(t)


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
    for cs, i, g in list(_magyar_csomok(fa)):
        if _angolnak_latszik(g):
            sp = Csomo('span', {'class': 'en-maradek', 'lang': 'en'})
            sp.gy.append(g)
            cs.gy[i] = sp


def gyanus(html):
    """A magyarként álló, de angolnak látszó szövegrészek (a forrássor nélkül)."""
    return [g.strip() for _cs, _i, g in _magyar_csomok(Fa(html).gyoker) if _angolnak_latszik(g)]
