#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F281 kivonat: a Jónás 1 adata a kísérleti olvasófelülethez (`naplok/f268_kiserlet/adat.json`).

Csak olvas: a `pardes.db`-t (`sqlite_epit.py --mod teljes`), a `konkordancia/` TSV-it és a naplókat. Az olvasó-szerver blokkjait
importálja, nem módosítja. A szerződés: `eszkozok/olvaso_kiserlet/README.md`. `null` = lefutott, nincs találat.
Determinisztikus: két futás a `meta.ts`-en kívül bájtra azonos.

Használat: python eszkozok/olvaso_kiserlet/kivonat.py --db <pardes.db> [--ki <adat.json>]
"""
import argparse
import copy
import dataclasses
import difflib
import functools
import gzip
import json
import os
import re
import subprocess
import sys
import time
from collections import Counter
from html import escape
from html.parser import HTMLParser

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for _p in (os.path.join(GYOKER, 'eszkozok', 'olvaso_szerver'), os.path.join(GYOKER, 'eszkozok'), os.path.dirname(os.path.abspath(__file__))):
    sys.path.insert(0, _p)

import adatbazis  # noqa: E402
import angol  # noqa: E402
import blokkok  # noqa: E402
import folytatas  # noqa: E402
import jegyzek  # noqa: E402
import karoli_strong_morf as morf  # noqa: E402
import kereses  # noqa: E402
import kiejtes_szolg  # noqa: E402
import lekerdezesek as q  # noqa: E402
import oldalak  # noqa: E402
import szocsoport  # noqa: E402

KONYV, FEJEZET = 'Jón', 1
KONK = os.path.join(GYOKER, 'konkordancia')
KI_ALAP = os.path.join(GYOKER, 'naplok', 'f268_kiserlet', 'adat.json')
NAGY = ('blokk', 'valasz', 'kwic', 'celvers')   # külön, tömörített fájlba (adat_nagy.json.gz)
LIMIT = 60
HIBAK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ismert_hibak.tsv')
# a szerver-kártyák, amelyekben a szó rövid jelentése saját cellában vagy sorban áll, és az oszlopok fejléce
JEL_KARTYA = {'szo.ebben', 'szo.szotar', 'szo.tbesh', 'szo.tbesg'}
JEL_OSZLOP = {'Rövid jelentés', 'Gloss'}
SZAB_STRONG = {'H9009', 'H0853', 'H9012', 'H9013'}
NYELVTAN_SZAKSZO = re.compile(r'\bqal\b|perfectum|participium|consecutivum|\b(?:niph|pi|pu|hiph|hoph|hithp|hitp)[aeiēî]*[`ʿʽ\'’]?[aeiēî]+l\b', re.IGNORECASE)
NINCS_KULON_SOR = ('Ennek a Strong-számnak a szövegtáblákban nincs külön előfordulása: ragozott alak száma, a szó a szótári alakjának számánál '
                   'van számolva.')
KATEGORIA_HU = {'kotoszo': 'kötőszó', 'eloljaro': 'elöljárószó', 'nevmas': 'névmás', 'partikula': 'partikula', 'tagadoszo': 'tagadószó',
                'nevelo': 'névelő', 'vonatkozo_nevmas': 'vonatkozó névmás', 'targyrag': 'tárgyjelölő', 'affixum': 'toldalék'}


def _nyelvtani_kod(c):
    return ''.join(x for x in c or '' if 'א' <= x <= 'ת')


def norm_ut(ut):
    """A BDB-útvonal a záró „/-” szegmensek nélkül (a vers-jelentés és a szakasztábla alakja így egyezik)."""
    r = (ut or '').split('/')
    while r and r[-1] == '-':
        r.pop()
    return '/'.join(r)


def tsv(nev):
    """A konkordancia TSV sorai dict-ként (a `#` sorok kimaradnak, az első további sor a fejléc)."""
    fej = None
    with open(os.path.join(KONK, nev), encoding='utf-8-sig') as f:
        for sor in f:
            sor = sor.rstrip('\r\n')
            if not sor or sor.startswith('#'):
                continue
            c = sor.split('\t')
            if fej is None:
                fej = c
                continue
            yield dict(zip(fej, c + [''] * (len(fej) - len(c))))


def _memoizal(*nevek):
    """Index nélküli táblákat olvasó szerver-lekérdezések gyorsítótára (csak a futás idejére; a hívó másolatot kap)."""
    for nev in nevek:
        eredeti = getattr(q, nev)
        tar = {}

        @functools.wraps(eredeti)
        def f(con, *a, _e=eredeti, _t=tar):
            if a not in _t:
                _t[a] = _e(con, *a)
            return copy.deepcopy(_t[a])

        setattr(q, nev, f)


folytatas.bekot(blokkok.bdb_tagolas)   # a BDB-kártyán a folytatás-szakasz magyar helyén ne az angol álljon
_memoizal('ubs_dbh', 'ubs_dbh_hu', 'bdb_vers_jelentes', 'vers_szabaly', 'thayer_vers_pontok', 'bdb_szakasz_hu_sorok')


# ------------------------------------------------------------------------------------------------------------- HTML-tisztítás
class _Csomo:
    def __init__(self, tag, attr):
        self.tag, self.attr, self.gy = tag, attr, []


class Tisztito(HTMLParser):
    """A README 5. szabálya: csak class/lang/dir/open/data-strong/data-ig/data-jel marad; a szerver-hivatkozásból data-* lesz."""
    URES = {'br', 'hr', 'img', 'input', 'meta', 'link', 'wbr', 'source'}
    ELDOB = {'input', 'button', 'meter', 'svg', 'img', 'meta', 'link', 'form', 'select', 'option'}

    def __init__(self, slug_kk):
        super().__init__(convert_charrefs=True)
        self.slug_kk = slug_kk
        self.gyoker = _Csomo(None, {})
        self.verem = [self.gyoker]

    def _href(self, href):
        m = re.match(r'^/szo/([HG]\d+[A-Za-z]?)$', href)
        if m:
            return {'data-strong': m.group(1)}
        m = re.search(r'[?&]szo=([HG]\d+[A-Za-z]?)', href)
        if m:
            return {'data-strong': m.group(1)}
        m = re.match(r'^/([^/?#]+)/(\d+)(?:/(\d+))?(?:[?#].*)?$', href)
        if m and m.group(1) in self.slug_kk:
            kk = self.slug_kk[m.group(1)]
            return {'data-ig': '%s %s:%s' % (kk, m.group(2), m.group(3)) if m.group(3) else '%s %s' % (kk, m.group(2))}
        return {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        ki = {}
        for k in ('class', 'lang', 'dir', 'open', 'data-strong', 'data-ig', 'data-jel'):
            if k in a and (a[k] or k == 'open'):
                ki[k] = a[k] or ''
        if tag == 'a':
            ki.update(self._href(a.get('href') or ''))
            if not ('data-strong' in ki or 'data-ig' in ki):
                tag = 'span'
        elif tag in self.ELDOB:
            if tag not in self.URES:
                self.verem.append(_Csomo(None, {}))
                self.verem[-2].gy.append(self.verem[-1])
            return
        cs = _Csomo(tag, ki)
        self.verem[-1].gy.append(cs)
        if tag not in self.URES:
            self.verem.append(cs)

    def handle_endtag(self, tag):
        if tag in self.URES or len(self.verem) < 2:
            return
        self.verem.pop()

    def handle_data(self, data):
        self.verem[-1].gy.append(data)

    def _ir(self, cs, ki):
        belso = []
        for g in cs.gy:
            if isinstance(g, str):
                belso.append(escape(g, quote=False))
            else:
                self._ir(g, belso)
        t = ''.join(belso)
        if cs.tag is None:
            ki.append(t)
            return
        if cs.tag in ('br', 'hr', 'wbr'):
            ki.append('<%s>' % cs.tag)
            return
        if cs.tag == 'abbr' or (cs.tag == 'span' and not cs.attr):
            ki.append(t)
            return
        if not t.strip() and cs.tag not in ('td', 'th', 'tr'):
            if t:
                ki.append(' ')
            return
        a = ''.join(' %s="%s"' % (k, escape(v, quote=True)) if k != 'open' else ' open' for k, v in sorted(cs.attr.items()))
        ki.append('<%s%s>%s</%s>' % (cs.tag, a, t, cs.tag))

    def eredmeny(self):
        ki = []
        self._ir(self.gyoker, ki)
        return ''.join(ki)


# ------------------------------------------------------------------------------------------------------------------- kivonó
class Kivonat:
    def __init__(self, db_ut):
        self.db = adatbazis.Adatbazis(db_ut, 'belso')
        self.con = self.db.kapcsolat()
        self.kz = oldalak.Kozos(self.con)
        self.versek = [r[0] for r in self.con.execute('SELECT igehely FROM vers WHERE konyv=? AND fejezet=? ORDER BY CAST(vers AS INTEGER)', (KONYV, FEJEZET))]
        self.sorrend = self.kz.vers_sorrend
        self.hianyok = []
        self.jp_visszaeses = 0
        self._vers = {}
        self._jp = {}
        self._glossza = {}
        self._szoveg = {}
        self._hu_tok = {}
        self._funkcio = {}
        self._hu_strong = None
        self.elemzett = {ig: self.vers_elemek(ig) for ig in self.versek}
        self.hs = sorted({t['s'] for ig in self.versek for t in self.elemzett[ig]['el'] if t['s']})
        gs = set()
        for ig in self.versek:
            gs.update(x['strong'] for x in q.lxx_szavak_sorrendben(self.con, ig) if x['strong'])
            gs.update(t['lxx_s'] for t in self.elemzett[ig]['el'] if t['lxx_s'])
        self.gs = sorted(gs)

    # -------------------------------------------------------------------------------- alapok
    def tisztit(self, html):
        t = Tisztito(self.kz.slug_kk)
        t.feed(str(html))
        t.close()
        return t.eredmeny()

    def q1(self, sql, *p):
        return self.con.execute(sql, p).fetchall()

    def vers_szoveg(self, ig):
        if ig not in self._szoveg:
            self._szoveg[ig] = q.karoli_szoveg(self.con, ig) or ''
        return self._szoveg[ig]

    def hu_tokenek(self, ig):
        """A vers Károli-szavai a szövegbeli helyükkel; csak egész szó számít találatnak („e” nem az „Egymásnak” része)."""
        if ig not in self._hu_tok:
            szoveg, hu, poz = self.vers_szoveg(ig), [], 0
            for n, szo in self.q1("SELECT sorszam, szo FROM token_karoli WHERE igehely=? AND oldal='hu' ORDER BY CAST(sorszam AS INTEGER)", ig):
                m = re.compile(r'(?<!\w)%s(?!\w)' % re.escape(szo)).search(szoveg, poz)
                hu.append({'n': int(n), 's': szo, 'i': m.start() if m else None, 'e': m.end() if m else None})
                poz = m.end() if m else poz
            self._hu_tok[ig] = hu
        return self._hu_tok[ig]

    def glossza(self, s):
        """(magyar glossza, forrásjelölés) a `glosszak_heber_hu` fő sorából; betűutótagnál az alapszám is."""
        if s not in self._glossza:
            r = None
            for k in (s, re.sub(r'[A-Za-z]$', '', s or '')):
                r = self.q1("SELECT glossza_hu, entry_id, modell FROM glosszak_heber_hu WHERE strong=? AND fo='igen' AND glossza_hu<>'' ORDER BY rowid LIMIT 1", k)
                if r:
                    break
            self._glossza[s] = (r[0][0], 'glosszak_heber_hu:%s (%s)' % (r[0][1], r[0][2])) if r else (None, None)
        return self._glossza[s]

    def gor_hu(self, g):
        return q.glossza_gorog_hu(self.con, g) or None

    def gyak(self, s):
        """Előfordulás a Bibliában; görög szónál az Újszövetség és a Septuaginta együtt."""
        return self.q1('SELECT COUNT(*) FROM token_strong WHERE strong=?', s)[0][0] + (self.gyak_lxx(s) if s.startswith('G') else 0)

    def gyak_lxx(self, g):
        """A Septuaginta tokenjei a Károliban is meglévő versekben (a két szövegváltozatú könyveknél mindkettőből)."""
        return self.q1('SELECT COUNT(*) FROM lxx_token t JOIN vers v ON v.igehely=t.karoli_igehely WHERE t.strong=?', g)[0][0]

    def jelentes(self, gl, s, ig=None):
        """A magyar rövid jelentés minden táblázatban innen jön: a `data-jel` (szó, vers) alapján a felület teszi mellé az „ismert hiba”
        címkét (`sablon.js` `jelolHiba`), az `ismert_hibak` egyetlen listájából."""
        return '<span class="jelentes" data-jel="%s">%s</span>' % (self.e(s + ('@' + ig if ig else '')), self.e(gl)) if gl and s else self.e(gl or '—')

    def illesztett_macula(self, ig, th):
        """A Macula-sorok a TAHOT-elemekhez, írásjelek nélküli mássalhangzós sorozat-illesztéssel (a Macula `xml_id` sorrendjében).
        A Macula táblasorrendje mondattani (Jón 1:9, 1:14), ezért a pozíció szerinti párosítás hibás volna."""
        mac = sorted(q.macula(self.con, ig), key=lambda m: m['xml_id'])
        a = [_nyelvtani_kod(w['heber']) for w in th]
        b = [_nyelvtani_kod(m['szo']) for m in mac]
        ki = [None] * len(th)
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
                for i, j in zip(range(i1, i2), range(j1, j2)):
                    ki[i] = mac[j]
        return mac, ki

    def kontext(self, ig=None, strong=None):
        K = oldalak.Kontekst(self.con, self.kz, ig=ig, strong=strong)
        if ig in self._vers:
            K._memo['macula'] = [dict(m) for m in self._vers[ig]['mac']]
            K._memo['heber_csempek'] = self._vers[ig]['csempek']
        return K

    def vers_elemek(self, ig):
        con = self.con
        sorok = [r for r in q.eredeti_szavak(con, ig) if r[1] == 'H']
        alap = [{'strong': q.hnorm(r[2]) or r[2], 'heber': r[3]} for r in sorok]
        mac, par = self.illesztett_macula(ig, alap)
        ures = {'xml_id': None, 'strong': None, 'morf': None, 'lxx': None, 'lxx_strong': None, 'szo': '', 'szofaj': None, 'lxx_rahlfs': ''}
        K = oldalak.Kontekst(con, self.kz, ig=ig)
        K._memo['macula'] = [dict(m) if m else dict(ures) for m in par]
        csempek = blokkok._heber_csempek(K)
        if len(csempek) != len(sorok):
            raise RuntimeError('a héber csempék száma eltér: %s' % ig)
        self._vers[ig] = {'mac': mac, 'csempek': csempek}
        csoport = szocsoport.heber_csoport(
            [{'s': w['strong'] or '', 'w': szocsoport.macula_szo(m['xml_id']) if m else None} for w, m in zip(csempek, par)],
            [w['atiras'] or '' for w in csempek])
        szoveg, hu = self.vers_szoveg(ig), self.hu_tokenek(ig)
        for w in hu:
            if w['i'] is None:
                self.hianyok.append('%s: a(z) „%s” Károli-token nem található a vers szövegében (i/e = null)' % (ig, w['s']))
        er_n = {r[0] for r in sorok}
        parok = sorted({(int(h), int(e)) for h, e in self.q1('SELECT hu_sorszam, er_sorszam FROM token_par WHERE igehely=?', ig) if int(e) in er_n})
        paros = {e for _, e in parok}
        el, szavak = [], []
        for g in sorted(set(csoport)):   # a kiejtés az egész írott szóé (a szolgáltatás a tő sorában adja)
            cs = [w for w, x in zip(csempek, csoport) if x == g]
            egesz = ''.join((w['heber'] or '').rstrip('/') for w in cs)
            szavak.append({'g': g, 'a': egesz, 'db': len(cs), 'k': ''.join(w['atiras'] or '' for w in cs) or kiejtes_szolg.HK.kiejt(egesz) or ''})
            if not szavak[-1]['k']:
                self.hianyok.append('%s %s: nincs kiejtés' % (ig, egesz))
        kiejt = {x['g']: x['k'] for x in szavak if x['db'] == 1}
        for r, w, m, g in zip(sorok, csempek, par, csoport):
            n, s = r[0], w['strong']
            gl, gf = self.glossza(s)
            kod = (m and m['morf']) or ''
            mf = (morf.heber(kod, morf.arami_vers(ig)) or '') if kod else ''
            nyt = bool(w['nyelvtani'])
            if not gl:
                self.hianyok.append('%s %s %s: nincs magyar glossza' % (ig, s, w['heber']))
            if not mf:
                self.hianyok.append('%s %s %s: nincs nyelvtani sor (kód: %r)' % (ig, s, w['heber'], kod))
            gy = self.gyak(s)
            cs = w['macula'] or {}
            el.append({'n': n, 'a': w['heber'], 'k': kiejt.get(g, ''), 's': s, 'gl': gl, 'gl_forras': gf, 'mf': mf, 'kod': kod or None,
                       'g': g, 'szab': s in SZAB_STRONG and n not in paros, 'nyt': nyt, 'nev': kod == 'Np',
                       'lxx': cs.get('lxx') or None, 'lxx_s': cs.get('lxx_strong') or None, 'gyak': gy, 'ritka': gy < 50,
                       'jp': None})
        return {'el': el, 'szavak': szavak, 'hu': hu, 'parok': [list(p) for p in parok], 'szoveg': szoveg}

    # -------------------------------------------------------------------------------- jelentéspont
    def bdb_strong(self, s):
        a = q.bdb_alias(self.con, s)
        return a['tabla_strong'] if a else s

    def bdb_idez(self, s, ig):
        """A vershez tartozó biztos BDB-idézet (rész, útvonal) helye, a legmélyebb pont elöl; None, ha nincs. Az útvonal részenként ismétlődhet
        (H1961: I. Qal/1/a és II. Qal/1/a), ezért a rész is kell."""
        r = self.q1("SELECT resz, utvonal, CAST(sorszam AS INTEGER) FROM bdb_vers_jelentes WHERE strong=? AND karoli_vers=? AND szurt='0' "
                    "AND bizonyossag='biztos' AND utvonal NOT IN ('fej','tagolatlan')", self.bdb_strong(s), ig)
        if not r:
            return None
        r.sort(key=lambda x: (-len(norm_ut(x[1]).split('/')), x[2]))
        return (r[0][0] or '', r[0][1])

    def bdb_pont(self, sorok, fo, ide):
        """A szakasztábla pontja az útvonal szerint (a két tábla szócikk-azonosítója eltérő alakú), a fő szócikk elöl."""
        resz, utvonal = ide
        jel = [r for r in sorok if (r['resz'] or '') == resz and norm_ut(r['utvonal']) == norm_ut(utvonal) and r['szoveg_hu']]
        jel.sort(key=lambda r: r['bdb_id'] != fo)
        return jel[0] if jel else None

    def jp(self, s, ig, nyt, gl, gyak):
        kulcs = (s, ig)
        if kulcs not in self._jp:
            self._jp[kulcs] = self._jp_szamol(s, ig, nyt, gl, gyak)
        return self._jp[kulcs]

    def _jp_szamol(self, s, ig, nyt, gl, gyak):
        rovid = {'o': 'rovid', 'szoveg': gl, 'utvonal': None}
        if nyt:
            return {'o': 'nyelvtani', 'szoveg': gl, 'utvonal': None}
        sz = [x for x in q.vers_szabaly(self.con, s, ig) or [] if x['glossza']]
        if sz:   # `adat/vers_szabaly_pont.tsv`: az elöljárós összetétel jelentése ebben a versben (H6440: „elől, színe elől”)
            return {'o': 'szabaly', 'szoveg': sz[0]['glossza'], 'utvonal': None}
        ts = self.bdb_strong(s)
        if not q.bdb_angol(self.con, ts):
            return {'o': 'nincs_szocikk', 'szoveg': gl, 'utvonal': None}
        sorok = q.bdb_szakasz_hu_sorok(self.con, ts) or {}
        sorok = [sorok[k] for k in sorted(sorok, key=lambda x: int(x) if str(x).isdigit() else 0)]
        fo = Counter(r['bdb_id'] for r in sorok).most_common(1)[0][0] if sorok else None
        pontok = [r for r in sorok if r['bdb_id'] == fo and r['utvonal'] not in ('cim', 'fej', '') and r['szoveg_hu']]
        o, pont = None, None
        ide = self.bdb_idez(s, ig)
        if ide:
            pont = self.bdb_pont(sorok, fo, ide)
            o = 'bdb_idezi' if pont else None
        if o is None and gyak < 50 and len(pontok) <= 1:
            pont = pontok[0] if pontok else next((r for r in sorok if r['bdb_id'] == fo and r['utvonal'] == 'fej' and r['szoveg_hu']), None)
            o = 'egy_jelentes' if pont else None
        if o is None:
            return rovid
        if o == 'egy_jelentes':
            # az egyjelentésű szócikk szövege a nyelvtani fejrésszel kezdődik (F268 hibája): a mezőben a magyar jelentés áll
            return {'o': o, 'szoveg': gl, 'utvonal': pont['utvonal']}
        if NYELVTAN_SZAKSZO.search(pont['szoveg_hu']):
            return dict(rovid, visszaeses=o)
        return {'o': o, 'szoveg': pont['szoveg_hu'], 'utvonal': pont['utvonal']}

    def itt(self, t):
        """A kártyán álló rövid jelentés: az összetétel vers-szabálya elsőbbséget kap a szó rövid jelentésével szemben."""
        return t['jp']['szoveg'] if t['jp'] and t['jp']['o'] == 'szabaly' else t['gl']

    def jp_kitolt(self):
        for ig in self.versek:
            for t in self.elemzett[ig]['el']:
                j = dict(self.jp(t['s'], ig, t['nyt'], t['gl'], t['gyak']))
                if j.pop('visszaeses', None):
                    self.jp_visszaeses += 1
                t['jp'] = j

    # -------------------------------------------------------------------------------- közös HTML-elemek
    def tabla(self, fej, sorok, osszes=None):
        """Táblázat kész (escape-elt) cellákból; `osszes` > a sorok száma esetén „az első N a(z) M-ből” felirat."""
        ki = ''
        if osszes is not None and osszes > len(sorok):
            ki = '<p class="megj">az első %d a(z) %d-ből</p>' % (len(sorok), osszes)
        return ki + '<div class="tabla-doboz"><table class="adat"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
            ''.join('<th>%s</th>' % escape(f) for f in fej), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in s) for s in sorok))

    def doboz(self, cim, torzs, forras):
        return '<section class="blokk"><h3>%s</h3>%s<p class="forras">Forrás: %s</p></section>' % (escape(cim), torzs, escape(forras))

    def e(self, x):
        return escape(str(x if x is not None else ''), quote=False)

    def he(self, x):
        return '<span class="heb" lang="he" dir="rtl">%s</span>' % self.e(x)

    def gr(self, x):
        return '<span class="gor" lang="grc">%s</span>' % self.e(x)

    def st(self, s):
        return '<a class="strong" data-strong="%s">%s</a>' % (s, s) if s else ''

    def iglink(self, ig):
        return '<a class="igehely" data-ig="%s">%s</a>' % (self.e(ig), self.e(ig))

    def lemma(self, s):
        """(lemma HTML, magyar glossza) egy Strong-számra (H: strong_szotar + glossza; G: strong_szotar + TBESG-fordítás)."""
        r = q.rovid_szotar(self.con, [s]).get(s)
        lem = r[0] if r else ''
        if s.startswith('H'):
            return self.he(lem), self.glossza(s)[0] or '—'
        return self.gr(lem), self.gor_hu(s) or '—'

    def forras_hu(self, bid, tablak=None):
        b = blokkok.BLOKK_ID[bid]
        return str(blokkok._forras_olvasoi(blokkok.forras_sor(b, self.kz))).replace('Forrás és licenc: ', '')

    # -------------------------------------------------------------------------------- szerver-blokkok
    def szerver_blokk(self, bid, ig=None, strong=None):
        K = self.kontext(ig=ig, strong=strong)
        K.magyar_ok = True
        b = blokkok.BLOKK_ID[bid]
        adat = b.fetch(K)
        torzs = b.render(adat, K) if adat else None
        if bid == 'szo.nyelvtani' and torzs:
            # a szerver a kategória belső kulcsát írja ki („eloljaro”)
            torzs = re.sub(r'(Nyelvtani Strong-szám \()(\w+)(\))', lambda m: m.group(1) + KATEGORIA_HU.get(m.group(2), m.group(2)) + m.group(3), str(torzs))
            torzs = blokkok.Markup(torzs)
        if not torzs:
            return None
        # a blokk_html a már kiszámolt adatot és törzset kapja (nem számol újra)
        egyszer = dataclasses.replace(b, fetch=lambda _K: adat, render=lambda _d, _K: torzs)
        return self.tisztit(blokkok.blokk_html(egyszer, K))

    # -------------------------------------------------------------------------------- saját rendelésű kártyák
    def heber_csempe(self, ig):
        v = self.elemzett[ig]
        csop = {}
        for t in v['el']:
            csop.setdefault(t['g'], []).append(t)
        ki = []
        szavak = {x['g']: x for x in v['szavak']}
        for g in sorted(csop):
            elemek = ''.join(
                '<div class="he-szo%s" data-strong="%s"><span class="he" lang="he">%s</span><span class="at">%s</span><span class="gl">%s</span>'
                '<span class="st">%s</span><span class="mf">%s</span></div>' % (
                    ' nyelvtani' if t['nyt'] else '', t['s'], self.e(t['a']), self.e(t['k']), self.jelentes(self.itt(t), t['s'], ig), t['s'], self.e(t['mf']))
                for t in csop[g])
            fejlec = ('<p class="he-szocsoport-fej"><span class="he" lang="he">%s</span> <span class="at">%s</span></p>' % (self.e(szavak[g]['a']), self.e(szavak[g]['k'] or '—'))
                      if len(csop[g]) > 1 else '')
            ki.append('<div class="he-szocsoport">%s<div class="he-szocsoport-csempek">%s</div></div>' % (fejlec, elemek))
        return self.doboz('Héber szöveg', '<div class="heber-sor" lang="he" dir="rtl">%s</div>' % ''.join(ki), self.forras_hu('vers.heber_csempe'))

    def eredeti(self, ig):
        sorok, elozo, szavak = [], None, {x['g']: x for x in self.elemzett[ig]['szavak']}
        for t in self.elemzett[ig]['el']:   # az írott szó és a kiejtése egyszer, az első elemének sorában
            x = szavak[t['g']]
            sorok.append(['%s %s' % (self.he(x['a']), self.e(x['k'] or '—')) if t['g'] != elozo else '',
                          self.he(t['a']), self.jelentes(self.itt(t), t['s'], ig), self.st(t['s'])])
            elozo = t['g']
        return self.doboz('Eredeti szavak (héber)', self.tabla(['Írott szó és kiejtése', 'Eleme', 'Rövid jelentés', 'Strong'], sorok), self.forras_hu('vers.eredeti'))

    def tipnr(self, ig):
        sorok, lat = [], set()
        for n, _v, s, ny in q.tipnr(self.con, ig):
            s = q.hnorm(s) if s else None
            if not s or s in lat:
                continue
            lat.add(s)
            sorok.append([self.jelentes(self.glossza(s)[0], s, ig), self.st(s), self.e(ny or '')])
        if not sorok:
            return None
        return self.doboz('Tulajdonnevek a versben', self.tabla(['Név', 'Strong', 'Nyelv'], sorok), self.forras_hu('vers.tipnr'))

    def lxx_bridge(self, s):
        sorok = []
        for c, g in q.lxx_bridge_h(self.con, s)[:LIMIT]:
            lem, gl = self.lemma(g)
            sorok.append([self.st(g), lem, self.jelentes(gl, g), str(c)])
        if not sorok:
            return None
        return self.doboz('Görög megfelelő (Septuaginta)', self.tabla(['Görög Strong', 'Szótő', 'Jelentés', 'Darab'], sorok, len(q.lxx_bridge_h(self.con, s))),
                          self.forras_hu('szo.lxx_bridge'))

    def heber_hatter(self, g):
        sorok = []
        for c, h in q.lxx_bridge_g(self.con, g)[:10]:
            lem, gl = self.lemma(h)
            sorok.append([self.st(h), lem, self.jelentes(gl, h), str(c)])
        if not sorok:
            return None
        return self.doboz('Héber háttér (Septuaginta)', self.tabla(['Héber Strong', 'Szótő', 'Jelentés', 'Darab'], sorok, len(q.lxx_bridge_g(self.con, g))),
                          self.forras_hu('szo.heber_hatter'))

    def oshl_csalad(self, s):
        d = q.oshl_csalad(self.con, s)
        if not d or not d['csaladok']:
            return None
        ki = ''
        for cs in d['csaladok']:
            gy = cs['gyok']
            sorok = []
            for t in [gy] + list(cs['tagok']):
                ts = q.hnorm(t[1]) if t[1] else None
                sorok.append([self.st(ts), self.he(t[2]), self.jelentes(self.glossza(ts)[0] if ts else None, ts)])
            ki += '<h4>Gyök: %s</h4>%s' % (self.he(gy[2]), self.tabla(['Strong', 'Lemma', 'Jelentés'], sorok))
        return self.doboz('Rokon szavak (gyökcsalád)', ki, self.forras_hu('szo.oshl_csalad'))

    def kiejtes(self, s):
        k = q.szo_kiejtes(self.con, s, (q.rovid_szotar(self.con, [s]).get(s) or ('',))[0])
        if not k:
            return None
        lem, _ = self.lemma(s)
        return self.doboz('Kiejtés', '<p>%s <b>%s</b></p>' % (lem, self.e(k)), 'a közös kiejtés-szolgáltatás (TBESH-lemma, TBESG-átírás, gépi szabály)')

    # ---------------- konkordancia-TSV kártyák
    def tartomany_index(self, nev, kezd, veg):
        """{vers: [sorok]} a tartományos igehelyű TSV-ből; a fejezet verseit érintő sor minden érintett versnél megjelenik."""
        ki = {ig: [] for ig in self.versek}
        lo, hi = self.sorrend[self.versek[0]], self.sorrend[self.versek[-1]]
        feloldatlan = 0
        for r in tsv(nev):
            a, b = r[kezd], (r.get(veg) or r[kezd]) if veg else r[kezd]
            if a not in self.sorrend or b not in self.sorrend:
                if a.startswith(KONYV + ' ') or b.startswith(KONYV + ' '):
                    feloldatlan += 1
                continue
            x, y = self.sorrend[a], self.sorrend[b]
            if x > hi or y < lo:
                continue
            for ig in self.versek:
                if x <= self.sorrend[ig] <= y:
                    ki[ig].append(r)
        if feloldatlan:
            self.hianyok.append('%s: %d sor igehelye nem oldható fel a Károli-versekre' % (nev, feloldatlan))
        return ki

    def targum(self, idx, ig):
        r = idx[ig]
        if not r:
            return None
        ki = ''.join('<p class="targum"><b>%s</b> <span lang="arc" dir="rtl">%s</span></p>' % (self.e(x['targum']), self.e(x['szoveg'])) for x in r)
        return self.doboz('Targum (arám fordítás)', ki, 'konkordancia/Targum_PD.tsv (közkincs)')

    def vulgata(self, idx, ig):
        r = idx[ig]
        if not r:
            return None
        return self.doboz('Vulgata (latin)', ''.join('<p lang="la">%s</p>' % self.e(x['szoveg']) for x in r), 'konkordancia/Vulgata_Clementina.tsv (közkincs)')

    def glossa(self, idx, ig):
        r = idx[ig]
        if not r:
            return None
        ki = ''.join('<p lang="la">%s</p>' % self.e(x['jegyzet']) for x in r[:LIMIT])
        if len(r) > LIMIT:
            ki = '<p class="megj">az első %d a(z) %d-ből</p>' % (LIMIT, len(r)) + ki
        return self.doboz('Glossa Ordinaria (latin)', ki, 'konkordancia/Glossa_Ordinaria.tsv (közkincs)')

    def atyak(self, idx, mu, ig):
        r = sorted(idx[ig], key=lambda x: (int(x['ev']) if x['ev'].isdigit() else 9999, x['atya'], int(x['mu_id']) if x['mu_id'].isdigit() else 0))
        if not r:
            return None
        sorok = [[self.e(x['atya']), self.e((mu.get(x['mu_id']) or {}).get('mu', '')), self.e(x['ev']),
                  self.e(x['igehely_kezdet'] + ('–' + x['igehely_veg'] if x['igehely_veg'] else ''))] for x in r[:LIMIT]]
        return self.doboz('Egyházatyák (angol eredeti nevek és címek)', '<div lang="en">%s</div>' % self.tabla(['Szerző', 'Mű', 'Év', 'Hely'], sorok, len(r)),
                          'konkordancia/Tanu_atyak_index.tsv és Tanu_atyak_mu.tsv (közkincs-dedikáció)')

    def rabbi(self, idx, ig):
        r = idx[ig]
        if not r:
            return None
        sorok = [[self.e(x['kategoria']), self.e(x['mu']), self.e(x['darab']), self.e(x['hely'])] for x in r[:LIMIT]]
        return self.doboz('Rabbinikus helyek (angol nevek)', '<div lang="en">%s</div>' % self.tabla(['Kategória', 'Mű', 'Darab', 'Hely'], sorok, len(r)),
                          'konkordancia/Tanu_rabbinikus_index.tsv')

    # ---------------- t.* táblák
    def sql_tabla(self, cim, forras, fej, sql, p, formaz=None, osszes_sql=None):
        sorok = self.con.execute(sql, p).fetchall()
        if not sorok:
            return None
        ossz = self.con.execute(osszes_sql, p).fetchone()[0] if osszes_sql else len(sorok)
        cell = formaz or (lambda r: [self.e(x) for x in r])
        return self.doboz(cim, self.tabla(fej, [cell(r) for r in sorok[:LIMIT]], ossz), forras)

    def t_tabla(self, kid, k):
        """A `t.*` kártyák tartalma; `k` Strong-szám vagy igehely."""
        q_ = lambda cim, tabla, fej, sql, p=(k,), f=None, o=None: self.sql_tabla(cim, 'a pardes.db `%s` táblája' % tabla, fej, sql, p, f, o)
        if kid == 't.bdb_aranyminta':
            return q_('BDB-minőségminta', 'bdb_aranyminta', ['Szakasz', 'Útvonal', 'Cím', 'Megjegyzés'], 'SELECT szakasz, utvonal, cim, megjegyzes FROM bdb_aranyminta WHERE strong=? ORDER BY rowid')
        if kid == 't.thayer_aranyminta':
            return q_('Thayer-minőségminta', 'thayer_aranyminta', ['Igehely', 'Útvonal', 'Ítélet'], 'SELECT arany_konyv_vers, arany_utvonal, itelet FROM thayer_aranyminta WHERE strong=? ORDER BY rowid')
        if kid == 't.bdb_forras_javitas':
            return q_('A BDB-forrás javított helyei', 'bdb_forras_javitas', ['Hibás alak', 'Javított alak', 'Állapot'],
                      'SELECT forras_alak, javitott_alak, allapot FROM bdb_forras_javitas WHERE strong=? ORDER BY rowid', o='SELECT COUNT(*) FROM bdb_forras_javitas WHERE strong=?')
        if kid == 't.bdb_igehely_javitas':
            return q_('BDB igehely-javítások', 'bdb_igehely_javitas', ['Forráshivatkozás', 'Javított', 'Állapot'],
                      'SELECT forras_hivatkozas, javitott_hivatkozas, allapot FROM bdb_igehely_javitas WHERE strong=? ORDER BY rowid')
        if kid == 't.bdb_jp_sefaria':
            return q_('BDB-hivatkozás Sefaria-azonosítója', 'bdb_jp_sefaria', ['Héber (MT) vers', 'Sefaria-azonosító', 'Illesztés'],
                      'SELECT mt_vers, sefaria_rid, illesztes FROM bdb_jp_sefaria WHERE strong=? ORDER BY rowid LIMIT 60', o='SELECT COUNT(*) FROM bdb_jp_sefaria WHERE strong=?')
        if kid == 't.bdb_karoli':
            return q_('A BDB idézett alakja és a Károli szava', 'bdb_karoli', ['Károli-alak', 'Magas', 'Alacsony', 'Példaversek'],
                      "SELECT karoli_alak, magas, alacsony, pelda_versek FROM bdb_karoli WHERE strong=? AND tipus='alak' ORDER BY rowid LIMIT 60",
                      o="SELECT COUNT(*) FROM bdb_karoli WHERE strong=? AND tipus='alak'")
        if kid == 't.karoli_variancia':
            return q_('Hányféle Károli-szóval fordítja a szót könyvenként', 'karoli_variancia', ['Könyv', 'Károli-alakok száma', 'Előfordulás'],
                      "SELECT konyv, COUNT(*), SUM(CAST(darab AS INTEGER)) FROM karoli_variancia WHERE tipus='strong_szoalak' AND kulcs=? GROUP BY konyv ORDER BY 3 DESC, 1")
        if kid == 't.kiejtes_heber_kivetelek':
            return q_('A magyaros kiejtés kivétele', 'kiejtes_heber_kivetelek', ['Kiejtés', 'Indok'], 'SELECT ertek, indok FROM kiejtes_heber_kivetelek WHERE strong=?')
        if kid == 't.lexikon_hivatkozasok':
            return q_('A lexikon szótári hivatkozásai (angol eredeti)', 'lexikon_hivatkozasok', ['Szótár', 'Jelentésszám', 'Szöveg'],
                      'SELECT szotar, jelentes_szam, szoveg_en FROM lexikon_hivatkozasok WHERE strong=? ORDER BY rowid',
                      f=lambda r: [self.e(r[0]), self.e(r[1]), '<span lang="en">%s</span>' % self.e(r[2])])
        if kid == 't.strong_parok':
            return q_('Gyakran együtt álló szavak' + (' az Újszövetségben' if k.startswith('G') else ''), 'strong_parok', ['Strong', 'Versek száma'],
                      'SELECT s, n FROM (SELECT b AS s, n FROM strong_parok WHERE a=? UNION ALL SELECT a, n FROM strong_parok WHERE b=?) ORDER BY n DESC, s LIMIT 30',
                      (k, k), lambda r: [self.st(r[0]), str(r[1])])
        if kid == 't.frazis_pozicio':
            return q_('A pár szóhelyei', 'frazis_pozicio', ['Oldal', 'Sorszám', 'Strong', 'Szó'],
                      'SELECT oldal, sorszam, strong, szo FROM frazis_pozicio WHERE igehely=? ORDER BY oldal, CAST(sorszam AS INTEGER) LIMIT 60',
                      o='SELECT COUNT(*) FROM frazis_pozicio WHERE igehely=?')
        if kid == 't.igehely_tartomany':
            return q_('Igehely-tartományok feloldása', 'igehely_tartomany', ['Tábla', 'Tartomány'], 'SELECT forras_tabla, ertek FROM igehely_tartomany WHERE igehely=? ORDER BY rowid')
        if kid == 't.jeloltek':
            return q_('A vizsgált és kizárt helyek döntésnaplója', 'jeloltek', ['Motívum', 'Igehely', 'Döntés', 'Indoklás'],
                      'SELECT id, igehely, dontes, indoklas FROM jeloltek WHERE igehely=? OR cel_igehely=? ORDER BY rowid', (k, k))
        if kid == 't.karoli_strong_kivonat':
            return q_('A párosítás mintakivonata', 'karoli_strong_kivonat', ['Strong', 'Károli-szó', 'Azonosítás módja', 'Megbízhatóság'],
                      'SELECT strong, karoli_szo, azonositas_modja, megbizhatosag FROM karoli_strong_kivonat WHERE igehely=? ORDER BY rowid',
                      f=lambda r: [self.st(r[0]), self.e(r[1]), self.e(r[2]), self.e(r[3])])
        if kid == 't.motivum_kapcsolatok':
            return q_('Motívumközi kapcsolatok', 'motivum_kapcsolatok', ['Motívum', 'Igehely', 'Másik motívum', 'Igehely', 'Indoklás'],
                      'SELECT id_a, igehely_a, id_b, igehely_b, indoklas FROM motivum_kapcsolatok WHERE igehely_a=? OR igehely_b=? ORDER BY rowid', (k, k))
        if kid == 't.tematikus_sajat_szo':
            return q_('A tematikus hely saját szava', 'tematikus_sajat_szo', ['Motívum', 'Strong'], 'SELECT id, strong FROM tematikus_sajat_szo WHERE igehely=?')
        if kid == 't.visszhang_megfelelok':
            return q_('A kulcsszó az ókori fordításokban', 'visszhang_megfelelok', ['Forrás', 'Alak', 'Jelentés', 'Motívum'],
                      'SELECT forras, alak, jelentes, motivum FROM visszhang_megfelelok WHERE igehely=? ORDER BY rowid')
        if kid == 't.visszhang_tanuk':
            return q_('Ókori értelmezők a vershez', 'visszhang_tanuk', ['Tanú', 'Mű', 'Kor', 'Kapcsolat'],
                      'SELECT tanu, mu, kor, kapcsolat FROM visszhang_tanuk WHERE igehely=? ORDER BY rowid')
        raise RuntimeError('ismeretlen t-kártya: %s' % kid)

    # ---------------- jelentéspont és nyelvtani szavak vers szerint
    def jelentespont_kartya(self, ig):
        cimke = {'bdb_idezi': 'a szótár idézi a verset', 'egy_jelentes': 'egy jelentése van', 'rovid': 'rövid jelentés', 'nyelvtani': 'nyelvtani elem', 'szabaly': 'elöljárós összetétel',
                 'nincs_szocikk': 'nincs szótári szócikk'}
        sorok = [[self.he(t['a']), self.st(t['s']), self.jelentes(t['jp']['szoveg'], t['s'], ig), self.e(cimke[t['jp']['o']])] for t in self.elemzett[ig]['el']]
        return self.doboz('A szó jelentése ebben a versben', self.tabla(['Alak', 'Strong', 'Jelentés', 'A forrás'], sorok), 'BDB magyar fordítása; glosszak_heber_hu')

    def nyelvtani_kartya(self, ig):
        sorok = []
        for t in self.elemzett[ig]['el']:
            if not t['nyt']:
                continue
            r = self.q1('SELECT kategoria FROM grammatikai_strongok WHERE strong=?', t['s'])
            v = q.vers_nyelvtani(self.con, t['s'])
            szerep = v[0] if v else KATEGORIA_HU.get(r[0][0], '—') if r else '—'
            sorok.append([self.he(t['a']), self.st(t['s']), self.e(szerep), self.jelentes(t['gl'], t['s'], ig)])
        if not sorok:
            return None
        return self.doboz('Nyelvtani szavak a versben', self.tabla(['Alak', 'Strong', 'Szerep', 'Jelentés'], sorok), 'grammatikai_strongok; vers_nyelvtani_lista')

    # ---------------- bibliaválasztó és szövegoszlop
    def fejezet_bek(self, soraim):
        return ''.join('<p><a class="igehely" data-ig="%s">%d</a> %s</p>' % (ig, int(ig.rsplit(':', 1)[1]), s) for ig, s in soraim)

    def biblia(self, kid):
        con = self.con
        if kid == 'biblia.modern':
            sz, _ = q.modern_fejezet(con, KONYV, FEJEZET)
            sorok = [(ig, self.e(sz[ig])) for ig in self.versek if ig in sz]
            cim, forr = 'Modernizált Károli', 'a pardes.db `szoveg_modern` táblája'
        elif kid in ('biblia.tahot', 'biblia.tagnt'):
            ny = 'H' if kid == 'biblia.tahot' else 'G'
            d = q.eredeti_fejezet(con, KONYV, FEJEZET, ny)
            sorok = [(ig, self.he(self.heber_szoveg(ig)) if ny == 'H' else self.gr(' '.join(a for _, a, _ in d[ig]))) for ig in self.versek if ig in d]
            cim, forr = ('Héber szöveg (TAHOT)' if ny == 'H' else 'Görög Újszövetség (TAGNT)'), 'a pardes.db `token_eredeti` táblája'
        elif kid == 'biblia.lxx':
            d = q.lxx_fejezet(con, KONYV, FEJEZET)
            sorok = [(ig, self.gr(' '.join(x[2] for x in d[ig]))) for ig in self.versek if ig in d]
            cim, forr = 'Septuaginta (LXX)', 'a pardes.db `lxx_token` táblája'
        else:
            sz, _ = q.kjv_fejezet(con, KONYV, FEJEZET)
            sorok = [(ig, '<span lang="en">%s</span>' % self.e(' '.join(x[1] for x in sz[ig]))) for ig in self.versek if ig in sz]
            cim, forr = 'King James (angol eredeti)', 'a pardes.db `szoveg_kjv` táblája'
        if not sorok:
            return None
        return self.doboz(cim, self.fejezet_bek(sorok), forr)

    def szovegoszlop(self, par):
        sorok = []
        for ig in self.versek:
            v = self.elemzett[ig]
            szoveg = v['szoveg']
            if par:
                paros = {}
                par_db = q.hu_par_szavak(self.con, ig)
                szofaj = q.szofajok(self.con, {p[2] for _, ps in par_db.values() for p in ps})
                for h, (_, ps) in par_db.items():   # több pár közül a tartalmas szó a fő (a szerver szabálya)
                    fo = q.fo_szo(ps, self.kz.nyelvtani, szofaj)
                    paros[int(h)] = fo[0] if fo else q.hnorm(ps[0][2]) or ps[0][2]
                reszek, poz = [], 0
                for w in v['hu']:
                    if w['i'] is None or w['n'] not in paros:
                        continue
                    reszek.append(self.e(szoveg[poz:w['i']]))
                    reszek.append('<a class="par" data-strong="%s">%s</a>' % (paros[w['n']], self.e(szoveg[w['i']:w['e']])))
                    poz = w['e']
                reszek.append(self.e(szoveg[poz:]))
                sorok.append((ig, ''.join(reszek)))
            else:
                sorok.append((ig, self.e(szoveg)))
        return self.doboz('Szövegoszlop (párosított szavakkal)' if par else 'Károli-szöveg', self.fejezet_bek(sorok),
                          'Károli 1908; Károli–Strong párosítás (modell-kimenet)' if par else 'Károli 1908 (közkincs)')

    # ---------------- keresés
    def keres_blokk(self, tipus, szoveg):
        """Egy valódi keresés a szerver keresőjével: (összes versszám, HTML-töredék)."""
        k = kereses.Kerdes(tipus, szoveg, kereses.normalizal(tipus, szoveg))
        t = kereses.keres(self.con, k, self.sorrend)
        oldal, _ = kereses.lap(t, -1, meret=LIMIT)
        sorok = [[self.iglink(r['ig']), self.tisztit(r['html'])] for r in kereses.lap_sorai(self.con, self.kz, t, oldal, k)]
        n = len(t.versek)
        ki = '<h4>Keresés: %s — %d vers</h4>' % (self.e(szoveg), n)
        return ki + (self.tabla(['Igehely', 'Károli-szöveg'], sorok, n) if sorok else '<p class="ures">nincs találat</p>')

    def keresesek(self, cim, lista, forr):
        return self.doboz(cim, ''.join(self.keres_blokk(t, s) for t, s in lista), forr)

    # ---------------- szó-lekérdezések segédei
    def szo_helyek(self, s):
        def reszlet(tabla, oszlop):
            alap = 'FROM %s t JOIN vers v ON v.igehely=t.%s WHERE t.strong=?' % (tabla, oszlop)
            n = self.q1('SELECT COUNT(DISTINCT v.igehely) ' + alap, s)[0][0]
            sorok = self.q1('SELECT DISTINCT v.igehely, v.karoli_szoveg, v.sorrend %s ORDER BY v.sorrend LIMIT ?' % alap, s, LIMIT)
            return n, self.tabla(['Igehely', 'Károli-szöveg'], [[self.iglink(a), self.e(b)] for a, b, _ in sorok], n) if sorok else ''
        n, ki = reszlet('token_strong', 'igehely')
        if not s.startswith('G'):
            return self.doboz('Az összes vers (%d)' % n, ki, 'token_strong, vers') if n else None
        m, lxx = reszlet('lxx_token', 'karoli_igehely')   # a görög szó a Septuagintában is áll (a Jónás 1-ből is onnan választható)
        if not n + m:
            return self.doboz('Az összes vers', '<p class="ures">%s</p>' % NINCS_KULON_SOR, 'token_strong, lxx_token')
        return self.doboz('Az összes vers (%d)' % (n + m), '<h4>Septuaginta, a görög Ószövetség: %d vers</h4>%s<h4>Újszövetség: %d vers</h4>%s'
                          % (m, lxx, n, ki), 'lxx_token (a Károliban is meglévő versek), token_strong, vers')

    # -------------------------------------------------------------------------------- KWIC
    def kwic(self, strongok):
        con = self.con
        sorrend = self.sorrend
        cache_mac, cache_tok = {}, {}
        ki = {}
        for s in strongok:
            ossz = self.gyak(s)
            poz = self.q1('SELECT t.igehely, t.sorszam FROM token_strong t JOIN vers v ON v.igehely=t.igehely WHERE t.strong=? ORDER BY v.sorrend, CAST(t.sorszam AS INTEGER) LIMIT ?', s, LIMIT)
            sorok = []
            for ig, n in poz:
                if ig not in cache_tok:
                    cache_tok[ig] = {int(r[0]): (r[1], r[3]) for r in q.eredeti_szavak(con, ig)}
                n = int(n)
                ny, alak = cache_tok[ig].get(n, ('', ''))
                mf, lxx = '', None
                if ny == 'H':
                    if ig not in cache_mac:
                        th = [{'heber': a} for _, (nn, a) in sorted(cache_tok[ig].items()) if nn == 'H']
                        ns = [nr for nr, (nn, _) in sorted(cache_tok[ig].items()) if nn == 'H']
                        cache_mac[ig] = dict(zip(ns, self.illesztett_macula(ig, th)[1]))
                    m = cache_mac[ig].get(n)
                    if m:
                        mf = (morf.heber(m['morf'], morf.arami_vers(ig)) or '') if m['morf'] else ''
                        lxx = m.get('lxx_rahlfs') or m.get('lxx') or None
                par = self.q1('SELECT hu_szo, hu_sorszam FROM token_par WHERE igehely=? AND er_sorszam=? ORDER BY CAST(hu_sorszam AS INTEGER)', ig, n)
                sorok.append({'ig': ig, 'alak': alak, 'mf': mf, 'karoli': ', '.join(r[0] for r in par) or None, 'lxx': lxx})
                if par:   # a pár helye a vers szövegében: a kiemelés ezt jelöli, nem hasonló szót keres
                    hely = {w['n']: [w['i'], w['e']] for w in self.hu_tokenek(ig) if w['i'] is not None}
                    sorok[-1]['h'] = [hely[int(r[1])] for r in par if int(r[1]) in hely]
            if s.startswith('G'):
                usz, lxx = ossz - self.gyak_lxx(s), self.kwic_lxx(s)
                ki[s] = {'ossz': ossz, 'reszek': [{'nev': 'Septuaginta', 'ossz': ossz - usz, 'db': len(lxx)}, {'nev': 'Újszövetség', 'ossz': usz, 'db': len(sorok)}],
                         'sorok': lxx + sorok}
            else:
                ki[s] = {'ossz': ossz, 'sorok': sorok}
        return ki

    def kwic_lxx(self, g):
        return [{'ig': ig, 'alak': alak, 'mf': '', 'karoli': None, 'lxx': None} for ig, alak in self.q1(
            'SELECT v.igehely, t.szoalak FROM lxx_token t JOIN vers v ON v.igehely=t.karoli_igehely WHERE t.strong=? '
            'ORDER BY v.sorrend, t.szovegforma, CAST(t.pozicio AS INTEGER), t.rowid LIMIT ?', g, LIMIT)]

    # -------------------------------------------------------------------------------- kártyák
    def blokk_osszes(self, kartyak, t0=None):
        vk = self.versek
        con = self.con
        hs, gs = self.hs, self.gs
        atyak_mu = {r['mu_id']: r for r in tsv('Tanu_atyak_mu.tsv')}
        targum = self.tartomany_index('Targum_PD.tsv', 'igehely', None)
        vulg = self.tartomany_index('Vulgata_Clementina.tsv', 'igehely', None)
        glossa = self.tartomany_index('Glossa_Ordinaria.tsv', 'igehely', None)
        atyak = self.tartomany_index('Tanu_atyak_index.tsv', 'igehely_kezdet', 'igehely_veg')
        rabbi = self.tartomany_index('Tanu_rabbinikus_index.tsv', 'igehely_kezdet', 'igehely_veg')
        rokon = {}
        for r in tsv('BDB_rokon_irasok.tsv'):
            rokon.setdefault(r['strong'], []).append(r)
        mot_db = self.motivum_db()
        ki = {}
        for k in kartyak:
            kid, hat = k['id'], k['hatokor']
            adat = {}
            alap = kid.replace('@g', '')
            sh = gs if kid.endswith('@g') else hs
            if kid.startswith('kiserlet.'):
                adat = {ig: self.opc(self.kiserlet(kid, ig)) for ig in vk}
            elif kid.startswith('lex.'):
                if mot_db:
                    raise RuntimeError('a fejezetben motívumhely van (%d): a lexikon-szakaszt ki kell dolgozni' % mot_db)
                adat['fejezet'] = None
                k['megjegyzes'] = 'a fejezet verseiben az elofordulasok és a kapcsolatok táblában nincs motívumhely'
            elif kid == 'vers.verslancok':
                adat = {ig: None for ig in vk}
                k['megjegyzes'] = 'nincs helyi tábla: a versláncok licence nincs megadva, engedély nélkül nem vehető át'
            elif kid == 'vers.heber_csempe':
                adat = {ig: self.tisztit(self.heber_csempe(ig)) for ig in vk}
            elif kid == 'vers.eredeti':
                adat = {ig: self.tisztit(self.eredeti(ig)) for ig in vk}
            elif kid == 'vers.tipnr':
                adat = {ig: self.opc(self.tipnr(ig)) for ig in vk}
            elif kid == 'vers.jelentespont':
                adat = {ig: self.tisztit(self.jelentespont_kartya(ig)) for ig in vk}
            elif kid == 'vers.nyelvtani':
                adat = {ig: self.opc(self.nyelvtani_kartya(ig)) for ig in vk}
            elif kid == 'vers.targum':
                adat = {ig: self.opc(self.targum(targum, ig)) for ig in vk}
            elif kid == 'vers.vulgata':
                adat = {ig: self.opc(self.vulgata(vulg, ig)) for ig in vk}
            elif kid == 'vers.glossa':
                adat = {ig: self.opc(self.glossa(glossa, ig)) for ig in vk}
            elif kid == 'vers.atyak':
                adat = {ig: self.opc(self.atyak(atyak, atyak_mu, ig)) for ig in vk}
            elif kid == 'vers.rabbinikus':
                adat = {ig: self.opc(self.rabbi(rabbi, ig)) for ig in vk}
            elif kid in ('vers.valtozat', 'vers.gorog_morf', 'vers.lxx_tobblet'):
                adat = {ig: None for ig in vk}
                k['megjegyzes'] = self.ures_ellenorzes(kid)
            elif kid.startswith('biblia.'):
                adat = {'fejezet': self.opc(self.biblia(kid))}
            elif kid == 'szoveg.karoli':
                adat = {'fejezet': self.tisztit(self.szovegoszlop(False))}
            elif kid == 'szoveg.par':
                adat = {'fejezet': self.tisztit(self.szovegoszlop(True))}
            elif kid.startswith('kereses.'):
                adat = {'fejezet': self.tisztit(self.kereses_kartya(kid))}
            elif kid == 'szo.kiejtes':
                adat = {s: self.opc(self.kiejtes(s)) for s in hs + gs}
            elif kid == 'szo.rokon_nyelvek':
                adat = {s: self.opc(self.rokon(rokon, s)) for s in hs}
            elif kid.startswith('t.'):
                if hat == 'szo':
                    lista = gs if kid == 't.thayer_aranyminta' else hs + gs if kid in ('t.strong_parok', 't.lexikon_hivatkozasok') else hs
                else:
                    lista = vk
                adat = {x: self.opc(self.t_tabla(kid, x)) for x in lista}
            elif kid == 'szo.ebben':
                adat = {'%s@%s' % (s, ig): self.szerver_blokk(alap, ig=ig, strong=s) for ig in vk for s in self.vers_strongok(ig)}
            elif alap in ('szo.lxx_bridge', 'szo.heber_hatter', 'szo.oshl_csalad'):
                f = {'szo.lxx_bridge': self.lxx_bridge, 'szo.heber_hatter': self.heber_hatter, 'szo.oshl_csalad': self.oshl_csalad}[alap]
                adat = {s: self.opc(f(s)) for s in (gs if alap == 'szo.heber_hatter' else hs)}
            elif alap in blokkok.BLOKK_ID:
                b = blokkok.BLOKK_ID[alap]
                if b.oldal == 'vers':
                    adat = {ig: self.szerver_blokk(alap, ig=ig) for ig in vk}
                else:
                    if b.oldal == 'szo_g':
                        sh = gs
                    elif b.oldal == 'szo_h':
                        sh = hs
                    adat = {s: self.szerver_blokk(alap, strong=s) for s in sh}
                    if alap == 'szo.bdb_apparatus':
                        for ig in vk:
                            for s in self.vers_strongok(ig):
                                if self.bdb_idez(s, ig):
                                    adat['%s@%s' % (s, ig)] = self.szerver_blokk(alap, ig=ig, strong=s)
                    elif alap == 'szo.magyar_gorog':
                        for ig in vk:
                            for g in sorted({x['strong'] for x in q.lxx_szavak_sorrendben(con, ig) if x['strong']}):
                                if q.thayer_vers_pontok(con, g, ig):
                                    adat['%s@%s' % (g, ig)] = self.szerver_blokk(alap, ig=ig, strong=g)
            else:
                raise RuntimeError('nincs kivonó a kártyához: %s' % kid)
            ki[kid] = {'hatokor': hat, 'adat': {x: self.jelentes_jel(alap, x, angol.jelol(kid, h if kid == 't.bdb_forras_javitas' else angol.tiszta(h))) for x, h in adat.items()}}   # az a kártya a forrás jeleit idézi
            if kid == 'szo.bdb_angol':
                k['nyelv'] = 'vegyes'   # a magyar fordítás áll elöl, alatta az angol eredeti
            if t0:
                halad(kid, t0)
        return ki

    def jelentes_jel(self, kid, kulcs, html):
        """A szerver kártyáin is a `jelentes` jelét kapja a szó rövid jelentése, és a szócikk hibás pontja (`ismert_hibak.tsv`, `szocikk`):
        a felület így pontosan arra a szövegre teszi az „ismert hiba” címkét, amelyik hibás."""
        s = kulcs.split('@')[0]
        pont = {r['latszik'] for r in hiba_sorok() if r['mezo'] == 'szocikk' and r['strong'] == s} if kid == 'szo.bdb_apparatus' else set()
        if not html or not (pont or kid in JEL_KARTYA):
            return html
        gl = (self.gor_hu(s) if s.startswith('G') else self.glossza(s)[0]) if kid in JEL_KARTYA else None
        fa = angol.Fa(html).gyoker
        celok = [x for x in fa.bejar() if x.tag == 'p' and 'glossza-sor' in x.osztaly()]
        for t in (x for x in fa.bejar() if x.tag == 'table'):
            fejek = [x.szoveg() for x in t.bejar() if x.tag == 'th']
            for tr in (x for x in t.bejar() if x.tag == 'tr'):
                celok += [td for f, td in zip(fejek, [x for x in tr.gy if isinstance(x, angol.Csomo) and x.tag == 'td']) if f in JEL_OSZLOP]

        def burkol(cs, i, szoveg, jel):
            sp = angol.Csomo('span', {'class': 'jelentes', 'data-jel': jel})
            sp.gy.append(szoveg)
            e, u = cs.gy[i].split(szoveg, 1)
            cs.gy[i:i + 1] = [x for x in (e, sp, u) if x]
        for cs in celok if gl else ():
            if cs.gy and isinstance(cs.gy[0], str) and cs.gy[0].replace('Glossza: ', '').strip() == gl:
                burkol(cs, 0, gl, kulcs)
        for cs in list(fa.bejar()) if pont else ():
            if len(cs.gy) == 1 and isinstance(cs.gy[0], str) and cs.gy[0].strip().rstrip('.') in pont:
                burkol(cs, 0, cs.gy[0].strip(), kulcs)
        return angol.html_ir(fa)

    def kiserlet(self, kid, ig):
        """A két kapcsolható elemkártya-kiegészítés adata versenként."""
        el = self.elemzett[ig]['el']
        if kid == 'kiserlet.lxx_elem':
            sorok = [[self.he(t['a']), self.gr(t['lxx']), self.st(t['lxx_s'])] for t in el if t['lxx']]
            return self.doboz('Görög (LXX) megfelelő elemenként', self.tabla(['Héber elem', 'LXX', 'Görög Strong'], sorok), 'token_macula, lxx_token') if sorok else None
        sorok = [[self.he(t['a']), '<a class="szolap" data-ig="%s" data-strong="%s">szó-lap (%s)</a>' % (self.e(ig), t['s'], t['s'])] for t in el if not t['nyt']]
        return self.doboz('Szó-lap (csak futó helyi olvasóval nyílik)', self.tabla(['Héber elem', 'Hivatkozás'], sorok), 'az olvasó-szerver szó-lapja') if sorok else None

    def opc(self, html):
        return self.tisztit(html) if html else None

    def vers_strongok(self, ig):
        return sorted({t['s'] for t in self.elemzett[ig]['el'] if t['s']})

    def vers_gorog(self, ig):
        return sorted({t['lxx_s'] for t in self.elemzett[ig]['el'] if t['lxx_s']})

    def motivum_db(self):
        n = 0
        for ig in self.versek:
            n += len(q.motivum_elofordulasok(self.con, ig)) + len(q.kapcsolatok(self.con, ig))
        return n

    def ures_ellenorzes(self, kid):
        """A három TSV-alapú, a fejezetre üres kártya: a fájlt ténylegesen végigolvassa, és ha van sor, megáll."""
        if kid == 'vers.valtozat':
            nev, sorok = 'TAGNT_valtozatok.tsv', sum(1 for r in tsv('TAGNT_valtozatok.tsv') if r['igehely'].startswith(KONYV + ' %d:' % FEJEZET))
        elif kid == 'vers.gorog_morf':
            nev, sorok = 'Macula_gorog.tsv', 0
            with open(os.path.join(KONK, nev), encoding='utf-8-sig') as f:
                sorok = sum(1 for s in f if (KONYV + ' %d:' % FEJEZET) in s)
        else:
            nev = 'LXX_tobblet_szakaszok.tsv'
            sorok = sum(1 for r in tsv(nev) if r['Karoli_igehely_probalt'].startswith(KONYV + ' %d:' % FEJEZET))
        if sorok:
            raise RuntimeError('%s: %d sor a fejezetre, a(z) %s kártyát ki kell dolgozni' % (nev, sorok, kid))
        return 'a konkordancia/%s teljes átolvasása: a fejezetre nincs sor' % nev

    def rokon(self, rokon, s):
        r = rokon.get(s)
        if not r:
            return None
        sorok, lat = [], set()
        for x in r:
            if (x['nyelv'], x['szoalak']) not in lat:
                lat.add((x['nyelv'], x['szoalak']))
                sorok.append([self.e(x['nyelv']), self.e(x['szoalak'])])
        return self.doboz('Rokon nyelvi szavak (arab, szír, etióp)', self.tabla(['Nyelv', 'Szóalak'], sorok[:LIMIT], len(sorok)), 'konkordancia/BDB_rokon_irasok.tsv (BDB)')

    def kereses_kartya(self, kid):
        ker = {'kereses.strong': ('Keresés Strong-számra', [('strong', 'H3220'), ('strong', 'H5591'), ('strong', 'H0591')]),
               'kereses.szo': ('Keresés magyar szóra', [('szo', 'tenger'), ('szo', 'hajó'), ('szo', 'sors')]),
               'kereses.frazis': ('Keresés magyar kifejezésre', [('frazis', 'színe elől'), ('frazis', 'nagy vihar'), ('frazis', 'az emberek')]),
               'kereses.heber': ('Keresés héber kifejezésre', [('heber', 'מלפני יהוה'), ('heber', 'אל הים'), ('heber', 'רוח גדולה')])}[kid]
        return self.keresesek(ker[0], ker[1], 'a szerver keresője (token_strong, token_karoli, vers)')


    # -------------------------------------------------------------------------------- lekérdezések
    def valasz_osszes(self, lekerdezesek):
        vk, hs = self.versek, self.hs
        ki = {}
        for k in lekerdezesek:
            kid = k['id']
            f = getattr(self, 'l_' + kid, None)
            if f is None:
                raise RuntimeError('nincs válaszadó a lekérdezéshez: %s' % kid)
            hat = k['hatokor']
            if hat == 'szo':
                if kid == 'PD3':
                    adat = {'%s@%s' % (s, ig): self.opc(f(s, ig)) for ig in vk for s in self.vers_strongok(ig) + self.vers_gorog(ig)}
                    adat.update({s: None for s in hs + self.gs})   # a versben nem álló szóra a kérdésnek nincs válasza
                else:
                    adat = {s: self.opc(f(s)) for s in hs + self.gs}
            elif hat == 'vers':
                adat = {ig: self.opc(f(ig)) for ig in vk}
            else:
                adat = {'fejezet': self.opc(f())}
            ki[kid] = {'hatokor': hat, 'adat': adat}
        return ki

    def l_P1(self, s):
        return self.szo_helyek(s)

    def l_P2(self):
        ki = ''
        for szo in ('tenger', 'hajó', 'sors'):
            sorok = []
            for s, n in q.kereses_szo_strongjai(self.con, szo):
                lem, gl = self.lemma(s)
                sorok.append([self.st(s), lem, self.jelentes(gl, s), str(n)])
            ki += '<h4>Magyar szó: %s</h4>%s' % (szo, self.tabla(['Strong', 'Szótő', 'Jelentés', 'Darab'], sorok) if sorok else '<p class="ures">nincs találat</p>')
        return self.doboz('Mely eredeti szavak állnak a magyar szó mögött?', ki, 'token_par (modell-kimenet), strong_szotar')

    def karoli_alakok(self, s):
        """[(alak, db)] csökkenő sorrendben, vágás nélkül (a szerver `karoli_alakok` csak az első nyolcat adja)."""
        c = Counter(q.csupasz_alak(hu) for (hu,) in self.q1('SELECT hu_szo FROM token_par WHERE strong=?', s))
        c.pop('', None)
        c.pop(None, None)
        return sorted(c.items(), key=lambda x: (-x[1], x[0]))

    def l_P3(self, s):
        lista = self.karoli_alakok(s)
        if not lista:
            return None
        return self.doboz('Károli-szóalakok (%d párosított előfordulás%s)' % (sum(n for _, n in lista), ' az Újszövetségben' if s.startswith('G') else ''),
                          self.tabla(['Károli-alak', 'Darab'], [[self.e(a), str(n)] for a, n in lista[:LIMIT]], len(lista)), 'token_par (modell-kimenet)')

    def l_P4(self):
        lista = [('strong', 'H3220 H5591'), ('strong', 'H1486 H5307'), ('strong', 'H2904 H3220')]
        return self.keresesek('Két szó egy versben', lista, 'token_strong, vers')

    def l_P5(self):
        lista = [('frazis', 'színe elől'), ('frazis', 'nagy vihar'), ('frazis', 'az emberek'), ('heber', 'מלפני יהוה'), ('heber', 'אל הים'), ('heber', 'רוח גדולה')]
        return self.keresesek('Frázis magyarul és héberül', lista, 'a szerver keresője')

    def l_P6(self, s):
        if s.startswith('G'):   # görög gyökcsalád-tábla nincs
            return None
        return self.oshl_csalad(s)

    def l_P7(self, ig):
        r = q.motivum_elofordulasok(self.con, ig)
        if not r:
            return None
        return self.doboz('Motívumok', self.tabla(['Motívum', 'Cím', 'Funkció'], [[self.e(x[0]), self.e(x[7]), self.e(x[2])] for x in r]), 'elofordulasok')

    def _motivum_nincs(self):
        n = self.motivum_db()
        if n:
            raise RuntimeError('a fejezetben motívumadat van (%d): a lekérdezést ki kell dolgozni' % n)
        return None

    def l_P8(self):
        return self._motivum_nincs()

    def l_P9(self, ig):
        r = q.kapcsolatok(self.con, ig)
        if not r:
            return None
        return self.doboz('Kapcsolatok', self.tabla(['Forrás', 'Cél', 'Típus', 'Funkció'], [[self.iglink(a), self.iglink(b), self.e(t), self.e(f)] for a, b, _c, t, f, _z in r]), 'kapcsolatok')

    def l_P10(self):
        elso = {}
        for mid, ig in self.q1('SELECT id, igehely FROM elofordulasok ORDER BY rowid'):
            alap = ig.split('-')[0]
            if alap in self.sorrend and (mid not in elso or self.sorrend[alap] < self.sorrend[elso[mid]]):
                elso[mid] = alap
        itt = sorted((m, ig) for m, ig in elso.items() if ig.startswith(KONYV + ' '))
        if not itt:
            return None
        return self.doboz('A könyvben nyíló motívumok', self.tabla(['Motívum', 'Első előfordulás'], [[self.e(m), self.iglink(ig)] for m, ig in itt]), 'elofordulasok')

    def l_P11(self, ig):
        r = q.tsk(self.con, ig)
        dont = self.q1('SELECT id, igehely, dontes, indoklas FROM jeloltek WHERE igehely=? OR cel_igehely=? ORDER BY rowid', ig, ig)
        if not r and not dont:
            return None
        r = sorted(r, key=lambda x: (-int(x[1]), x[0]))
        ki = ''
        if r:
            ki += self.tabla(['Hivatkozás', 'Szavazat'], [[self.iglink(c), str(v)] for c, v in r[:LIMIT]], len(r))
        if dont:
            ki += '<h4>Döntésnapló ehhez a vershez</h4>' + self.tabla(['Motívum', 'Igehely', 'Döntés', 'Indoklás'], [[self.e(x) for x in s] for s in dont])
        else:
            ki += '<p class="megj">Beépítési státusz: ehhez a vershez nincs bejegyzés a döntésnaplóban.</p>'
        return self.doboz('Kereszthivatkozások és státuszuk', ki, 'tsk, jeloltek')

    def l_P11b(self, ig):
        r = sorted(q.tsk(self.con, ig), key=lambda x: (-int(x[1]), x[0]))
        if not r:
            return None
        sorok = [[str(i + 1), self.iglink(c), str(v)] for i, (c, v) in enumerate(r[:LIMIT])]
        return self.doboz('Rangsor az OpenBible szavazatai szerint', self.tabla(['Sorrend', 'Hivatkozás', 'Szavazat'], sorok, len(r)), 'tsk (OpenBible)')

    def l_P12(self):
        return self._motivum_nincs()

    def l_P13(self, s):
        m = q.motivum_helyek_szo(self.con, s)
        if not m:
            return None
        hu = q.bdb_szakasz_hu_sorok(self.con, self.bdb_strong(s)) or {}
        hu = [hu[k] for k in sorted(hu, key=lambda x: int(x) if str(x).isdigit() else 0)]
        ki = ''
        for mid, (sajat, _mind) in sorted(m.items()):
            cim = self.q1('SELECT cim FROM motivumok WHERE id=?', mid)
            pontok = {}
            for ig in sorted(sajat):
                for x in ig.split('-')[:1]:
                    ide = self.bdb_idez(s, x)
                    if ide:
                        p = self.bdb_pont(hu, None, ide)
                        if p:
                            pontok.setdefault((p['utvonal'], p['szoveg_hu']), []).append(x)
            ki += '<h4>%s — %s</h4>' % (mid, self.e(cim[0][0] if cim else ''))
            if pontok:
                ki += self.tabla(['Jelentéspont', 'Szöveg', 'A motívum helyei'],
                                 [[self.e('.'.join(x for x in u.split('/') if x != '-')), self.e(t), ', '.join(self.iglink(i) for i in h)]
                                  for (u, t), h in sorted(pontok.items())])
            else:
                ki += '<p class="megj">A motívum %d helyén nincs jelentésponthoz kötött szótári idézet.</p>' % len(sajat)
        return self.doboz('A szócikk motívum-tartománya', ki, 'elofordulasok, bdb_vers_jelentes, bdb_szakasz_hu')

    def l_P14(self, s):
        if s.startswith('G'):
            return self.heber_hatter(s)
        return self.lxx_bridge(s)

    def l_P15(self, s):
        sorok = []
        for x in [s] + [x for _c, x in (q.lxx_bridge_g if s.startswith('G') else q.lxx_bridge_h)(self.con, s)[:3]]:
            lem, _ = self.lemma(x)
            k = q.szo_kiejtes(self.con, x, (q.rovid_szotar(self.con, [x]).get(x) or ('',))[0])
            if k:
                sorok.append([self.st(x), lem, self.e(k)])
        if not sorok:
            return None
        return self.doboz('Kiejtés (héber és görög megfelelő)', self.tabla(['Strong', 'Szótő', 'Kiejtés'], sorok), 'közös kiejtés-szolgáltatás, lxx_bridge')

    def l_P16(self):
        tanulmanyok = self.q1('SELECT s.tanulmany_id, t.cim, t.tartomany, s.szoveg FROM tanulmany_szoveg s JOIN tanulmany t ON t.tanulmany_id=s.tanulmany_id ORDER BY s.tanulmany_id')
        ki = ''
        for szo in ('tenger', 'hajó', 'Ninive'):
            sorok = []
            for tid, cim, tart, szoveg in tanulmanyok:
                i = szoveg.lower().find(szo.lower())
                if i < 0:
                    continue
                reszlet = re.sub(r'\s+', ' ', re.sub(r'[*#`|>\[\]]', ' ', szoveg[max(0, i - 80):i + 80])).strip()
                sorok.append([self.e(blokkok.tanulmany_nev(tart, cim)), '…' + self.e(reszlet) + '…'])
            ki += '<h4>Keresés a tanulmányokban: %s — %d tanulmány</h4>' % (szo, len(sorok))
            ki += self.tabla(['Tanulmány', 'Részlet'], sorok[:LIMIT], len(sorok)) if sorok else '<p class="ures">nincs találat</p>'
        return self.doboz('Szabadszavas keresés a tanulmányokban', ki, 'tanulmany_szoveg')

    def l_P17(self, ig):
        v = self.elemzett[ig]
        n_tsk = len(q.tsk(self.con, ig))
        n_kh = len(q.kh(self.con, ig))
        n_mot = len(q.motivum_elofordulasok(self.con, ig))
        n_kap = len(q.kapcsolatok(self.con, ig))
        sorok = [[self.he(t['a']), self.jelentes(self.itt(t), t['s'], ig), self.st(t['s'])] for t in v['el']]
        ki = '<p>%s</p><p class="megj">Héber elemek: %d · kereszthivatkozás (TSK): %d · Károli-hivatkozás: %d · motívum: %d · kapcsolat: %d</p>%s' % (
            self.e(v['szoveg']), len(v['el']), n_tsk, n_kh, n_mot, n_kap, self.tabla(['Alak', 'Rövid jelentés', 'Strong'], sorok))
        return self.doboz('A vers egy képernyőn', ki, 'vers, token_eredeti, glosszak_heber_hu, tsk, kh, elofordulasok, kapcsolatok')

    def l_P18(self):
        return self._motivum_nincs()

    def funkcioszo(self, s):
        """Elöljáró, névelő, kötőszó, névmás stb.: a magyar rag vagy névelő is ezt fordítja, ezért nem „más szó”."""
        if s not in self._funkcio:
            szf = q.szofajok(self.con, {s}).get(s) or ''
            self._funkcio[s] = (s.startswith('H9') or s in self.kz.nyelvtani or bool(self.q1('SELECT 1 FROM grammatikai_strongok WHERE strong=?', s))
                                or any(f in szf for f in ('elöljárószó', 'kötőszó', 'partikula', 'névmás', 'indulatszó', 'névelő')))
        return self._funkcio[s]

    def mas_szavak(self, kis, s):
        """[(Strong, darab)]: hányszor áll ugyanaz a magyar szó más eredeti szó párjaként. Ahol a magyar szó e szónak is párja, a másik egy
        kifejezés tagja („sóstenger”: H3220 + H4417), nem más szó."""
        c = Counter(x for strongok in self.hu_strongjai(kis) if s not in strongok for x in strongok)
        return sorted(c.items(), key=lambda x: (-x[1], x[0]))

    def hu_strongjai(self, kis):
        """A magyar szó előfordulásai: helyenként a párosított Strong-számok halmaza."""
        if self._hu_strong is None:
            self._hu_strong = {}
            for hu, ig, n, s in self.con.execute('SELECT hu_szo_kis, igehely, hu_sorszam, strong FROM token_par'):
                self._hu_strong.setdefault(hu, {}).setdefault((ig, n), set()).add(s)
        return self._hu_strong.get(kis, {}).values()

    def l_P19(self, s):
        if self.funkcioszo(s):
            return None
        sorok = []
        for alak, n in self.karoli_alakok(s):
            masok = [(x, m) for x, m in self.mas_szavak(kereses.szo_kis(alak), s) if x[0] == s[0] and not self.funkcioszo(x)]
            if masok:
                sorok.append([self.e(alak), str(n), ', '.join('%s %s (%d)' % (self.st(x), self.lemma(x)[0], m) for x, m in masok[:8])
                              + (' és még %d' % (len(masok) - 8) if len(masok) > 8 else '')])
        if not sorok:
            return None
        return self.doboz('Ugyanazt a magyar szót más eredeti szóra is használja a Károli', '<p class="megj">Azonos nyelvű tartalmas szavak; az elöljárók és névelők, '
                          'és az ugyanazzal a magyar szóval fordított kifejezés többi tagja nélkül.</p>' + self.tabla(['Károli-alak', 'E szóval', 'Más szavak is (darab)'], sorok[:LIMIT], len(sorok)), 'token_par (modell-kimenet)')

    def l_P20(self, ig):
        r = self.q1('SELECT szoveg FROM szoveg_modern WHERE igehely=?', ig)
        if not r:
            return None
        a, b = self.vers_szoveg(ig).split(), r[0][0].split()
        sorok = []
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag != 'equal':
                sorok.append([self.e(' '.join(a[i1:i2]) or '—'), self.e(' '.join(b[j1:j2]) or '—')])
        if not sorok:
            return None
        return self.doboz('A Károli-változatok eltérése', self.tabla(['Károli 1908', 'Modernizált'], sorok), 'vers, szoveg_modern')

    def l_P21(self, ig):
        r = q.motivum_elofordulasok(self.con, ig)
        if len({x[0] for x in r}) < 2:
            return None
        return self.doboz('Motívum-metszet', self.tabla(['Motívum', 'Cím'], [[self.e(x[0]), self.e(x[7])] for x in r]), 'elofordulasok')

    def l_P22(self, ig):
        r = q.motivum_elofordulasok(self.con, ig)
        if not r:
            return None
        return self.doboz('PaRDeS-szintek', self.tabla(['Motívum', 'Szint', 'Funkció'], [[self.e(x[0]), self.e(x[8]), self.e(x[2])] for x in r]), 'elofordulasok')

    def l_P24(self):
        return self._motivum_nincs()

    def l_P25(self):
        sorok = []
        for ig in self.versek:
            for mid, i, ind in self.q1("SELECT id, igehely, indoklas FROM jeloltek WHERE igehely=? AND dontes='elutasítva' ORDER BY rowid", ig):
                sorok.append([self.e(mid), self.iglink(i), self.e(ind)])
        if not sorok:
            return None
        return self.doboz('Elutasított kapcsolatok a fejezetben', self.tabla(['Motívum', 'Igehely', 'Az elutasítás indoka'], sorok), 'jeloltek')

    def l_P26(self):
        sorok = []
        for ig in self.versek:
            sorok.extend(q.lxx_dontesek(self.con, ig))
        if not sorok:
            return None
        return self.doboz('LXX-híd mint lelet', self.tabla(['Motívum', 'Igehely'], [[self.e(x[0]), self.iglink(x[1])] for x in sorok]), 'lxx_dontesek')

    def l_Pugras(self):
        sorok = []
        for be in ('Jón 1:3', 'Jon 1.3', 'Jón 1,16'):
            cel = oldalak.ugras_celpont(self.kz, be)
            m = re.match(r'^/([^/]+)/(\d+)/(\d+)$', cel or '')
            ig = '%s %s:%s' % (self.kz.slug_kk[m.group(1)], m.group(2), m.group(3)) if m and m.group(1) in self.kz.slug_kk else None
            sorok.append([self.e(be), self.iglink(ig) if ig else '—', self.e(self.vers_szoveg(ig)) if ig else '—'])
        return self.doboz('Igehely-ugrás', self.tabla(['Beírt szöveg', 'Cél', 'Vers'], sorok), 'a szerver ugrás-feloldója (oldalak.ugras_celpont)')

    def l_PD3(self, s, ig):
        sorok = []
        for t in self.elemzett[ig]['el']:
            if s not in (t['s'], t['lxx_s']):
                continue
            par = ', '.join(w['s'] for w in self.elemzett[ig]['hu'] if [w['n'], t['n']] in self.elemzett[ig]['parok'])
            lx = self.gr(t['lxx']) if t['lxx'] else '—'
            sorok.append([self.he(t['a']), self.e(par or '—'), self.jelentes(t['jp']['szoveg'], t['s'], ig), self.e(t['mf']), lx])
        if not sorok:
            return None
        return self.doboz('Ebben a versben', '<p class="megj">%s</p>%s' % (self.e(ig), self.tabla(['Alak', 'Károli', 'Jelentés', 'Nyelvtan', 'LXX'], sorok)),
                          'token_par, token_macula, BDB, glosszak_heber_hu')

    def l_PD4(self):
        return ('<section class="blokk"><h3>AI- vagy jelentésalapú keresés</h3><p class="ures">Ezt a lekérdezést az olvasóterv kizárta '
                '(3b: „most ne”), ezért nem futott.</p></section>')

    # -------------------------------------------------------------------------------- további szakaszok
    def versek_adat(self):
        ki = []
        for ig in self.versek:
            v = self.elemzett[ig]
            ki.append({'ig': ig, 'v': int(ig.rsplit(':', 1)[1]), 'szoveg': v['szoveg'], 'hu': v['hu'], 'el': v['el'], 'szavak': v['szavak'], 'parok': v['parok']})
        return ki

    def strongok(self):
        ki = {}
        for s in self.hs:
            lem = (q.rovid_szotar(self.con, [s]).get(s) or (None,))[0]
            gy = self.gyak(s)
            r = q.szo_kiejtes(self.con, s, lem or '')
            ki[s] = {'lemma': lem, 'kiejtes': r or None, 'hu': self.glossza(s)[0], 'gyak': gy, 'ritka': gy < 50,
                     'nev': any(t['nev'] for ig in self.versek for t in self.elemzett[ig]['el'] if t['s'] == s)}
        for g in self.gs:
            lem = (q.rovid_szotar(self.con, [g]).get(g) or (None,))[0]
            gy = self.gyak(g)
            tip = self.q1('SELECT 1 FROM tipnr WHERE strong=? LIMIT 1', g)
            ki[g] = {'lemma': lem, 'kiejtes': q.szo_kiejtes(self.con, g) or None, 'hu': self.gor_hu(g), 'gyak': gy, 'ritka': gy < 50, 'nev': bool(tip)}
        return ki

    def heber_szoveg(self, ig):
        """A vers folyó héber szövege: az írott szó elemei egybeírva."""
        csop = {}
        for t in self.elemzett[ig]['el']:
            csop.setdefault(t['g'], []).append(t['a'].rstrip('/'))
        return ' '.join(''.join(csop[g]) for g in sorted(csop))

    def parhuzamos(self):
        con = self.con
        modern, _ = q.modern_fejezet(con, KONYV, FEJEZET)
        kjv, _ = q.kjv_fejezet(con, KONYV, FEJEZET)
        bsb = q.bsb_fejezet(con, KONYV, FEJEZET)
        lxx = q.lxx_fejezet(con, KONYV, FEJEZET)
        ki = {}
        for ig in self.versek:
            ki[ig] = {'karoli': self.vers_szoveg(ig), 'modern': modern.get(ig),
                      'heber': self.heber_szoveg(ig) or None,
                      'lxx': ' '.join(x[2] for x in lxx.get(ig, [])) or None,
                      'kjv': ' '.join(x[1] for x in kjv.get(ig, [])) or None,
                      'bsb': ' '.join(x[0] for x in bsb.get(ig, [])) or None}
        return ki

    def kalauz(self):
        db = Counter(t['s'] for ig in self.versek for t in self.elemzett[ig]['el'] if not t['nyt'] and not t['nev'])
        kulcs = [{'s': s, 'hu': self.glossza(s)[0], 'db': n} for s, n in sorted(db.items(), key=lambda x: (-x[1], x[0]))[:8]]
        nevek = sorted({t['s'] for ig in self.versek for t in self.elemzett[ig]['el'] if t['nev']})
        ritka = sorted({t['s'] for ig in self.versek for t in self.elemzett[ig]['el'] if t['ritka'] and not t['nyt']})
        sajat = [ig for ig in self.versek if q.motivum_elofordulasok(self.con, ig) or q.kapcsolatok(self.con, ig)]
        elter = []
        for ig in self.versek:
            for o, kjv, mt in self.q1('SELECT osztaly, kjv_igehely, mt_igehely FROM vers_szamozas WHERE igehely=?', ig):
                sz = ig.split(' ', 1)[1]
                if (kjv and kjv.split()[-1] != sz) or (mt and mt.split()[-1] != sz):
                    elter.append({'ig': ig, 'kjv': kjv, 'mt': mt})
        return {'kulcsszavak': kulcs, 'nevek': [{'s': s, 'hu': self.glossza(s)[0]} for s in nevek],
                'ritka_szavak': [{'s': s, 'lemma': (q.rovid_szotar(self.con, [s]).get(s) or (None,))[0], 'hu': self.glossza(s)[0], 'gyak': self.gyak(s)} for s in ritka],
                'sajat_hivatkozas': sajat, 'versszam_elteres': elter,
                'kh_ossz': sum(len(q.kh(self.con, ig)) for ig in self.versek), 'tsk_ossz': sum(len(q.tsk(self.con, ig)) for ig in self.versek)}

    def konyvek(self):
        cs = []
        for kod, nev, n, _szin in oldalak.MUFAJOK:
            cs.extend([nev] * n)
        kk = self.kz.konyvek
        if len(kk) != len(cs):
            raise RuntimeError('a könyvek száma nem egyezik a műfaji csoportokkal')
        return [{'kk': k, 'nev': n, 'fejezetek': len(self.kz.fejezet_szam[k]), 'mufaj': m} for (k, _s, n, _r), m in zip(kk, cs)]


def hiba_sorok():
    """Az `ismert_hibak.tsv` sorai (megjegyzés és fejléc nélkül)."""
    with open(HIBAK, encoding='utf-8') as f:
        c = [x.rstrip('\r\n').split('\t') for x in f if not x.startswith('#')]
    return [dict(zip(c[0], x)) for x in c[1:]]


def ismert_hibak(versek, strongok, blokk):
    """Az ismert hibák a mai adattal összevetve. `latszik`: a hibás szöveg, ahogy a lapon áll (a címke csak erre kerül); `ig` null: mindenhol.
    Ha a szöveg már nem áll az adatban, `megszunt`."""
    ki = []
    el = {(t['s'], v['ig']): t for v in versek for t in reversed(v['el'])}
    for r in hiba_sorok():
        s, ig = r['strong'], None if r['igehely'] == '*' else r['igehely']
        alap = {'strong': s, 'ig': ig, 'mezo': r['mezo'], 'helyes': r['helyes'], 'leiras': r['indok'], 'forras': '%s (%s)' % (r['forras'], r['talalta'])}
        if r['mezo'] == 'nincs':
            for kid in ('szo.bdb_apparatus', 'szo.bdb_angol'):
                ki.append(dict(alap, kartya=kid, latszik=None, megszunt=blokk[kid]['adat'].get(s) is not None))
            continue
        latszik, van = r['latszik'], False
        if r['mezo'] == 'rovid':
            van = (strongok[s]['hu'] if ig is None else el[s, ig]['gl']) == latszik
        elif r['mezo'] == 'pont':
            jp = el[s, ig]['jp']['szoveg'] or ''
            van = jp.startswith(latszik)
            latszik = jp if van else latszik
        elif r['mezo'] == 'szocikk':
            van = 'data-jel="%s">%s' % (s, latszik) in (blokk['szo.bdb_apparatus']['adat'].get(s) or '')
        else:
            raise RuntimeError('ismeretlen mező az ismert_hibak.tsv-ben: %s' % r['mezo'])
        ki.append(dict(alap, latszik=latszik, megszunt=not van))
    with open(os.path.join(GYOKER, 'motivumok', 'ALVIL-001.md'), encoding='utf-8') as f:
        m = re.search(r'RÉS-KEZDET: kivonat -->(.*?)<!-- RÉS-VÉGE', f.read(), re.S)
    ki.append({'kartya': 'lex.kivonat', 'ig': None, 'leiras': 'az ALVIL-001 lexikonlap kivonata üres volt', 'forras': 'naplok/F268_JAVITAS_2026-12-08.md 5.',
               'megszunt': bool(m and m.group(1).strip())})
    jogos = angol.kivetelek()   # az idézett angol fordítás és a cím nem hiba
    for kid in sorted(angol.SZOCIKK):
        for s in sorted({x.split('@')[0] for x, h in blokk[kid]['adat'].items() if any((x.split('@')[0], r) not in jogos for r in angol.toredekek(h))}):
            ki.append({'kartya': kid, 'strong': s, 'ig': None, 'leiras': 'a magyar szócikkben fordítatlan angol részlet maradt', 'forras': 'gépi keresés (angol.py)',
                       'megszunt': False})
    return ki


def csak_hibak(ut):
    """A kész adat.json-ban csak az elemjegyzéket és az ismert hibákat frissíti (a teljes kivonat 7–14 perc)."""
    with open(ut, encoding='utf-8') as f:
        d = json.load(f)
    with open(nagy_ut(ut), 'rb') as f:
        blokk = json.loads(gzip.decompress(f.read()).decode('utf-8'))['blokk']
    regi = {x['id']: x for x in d['elemek']['kartyak']}
    d['elemek'] = jegyzek.jegyzek()
    for x in d['elemek']['kartyak']:   # ezt a kettőt a kivonat számolja
        x['nyelv'], x['megjegyzes'] = regi[x['id']]['nyelv'], regi[x['id']]['megjegyzes']
    d['ismert_hibak'] = ismert_hibak(d['versek'], d['strongok'], blokk)
    kis_ir(ut, d)
    print('kész: %d ismert hiba' % len(d['ismert_hibak']))


def kis_ir(ut, d):
    with open(ut, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(d, ensure_ascii=False, sort_keys=True, indent=1) + '\n')


def celvers_kigyujt(k, kwic, *szotarak):
    igek = {r['ig'] for x in kwic.values() for r in x['sorok']}
    for sz in szotarak:
        for e in sz.values():
            for h in e['adat'].values():
                if h:
                    igek.update(re.findall(r'data-ig="([^"]+)"', h))
    ki = {}
    for ig in sorted(igek):
        t = q.karoli_szoveg(k.con, ig)
        if t:
            ki[ig] = t
    return ki


def halad(mit, t0):
    print('%s: %.0f s' % (mit, time.time() - t0), file=sys.stderr, flush=True)


def epit(db_ut):
    t0 = time.time()
    jz = jegyzek.jegyzek()
    k = Kivonat(db_ut)
    k.jp_kitolt()
    halad('alap és jelentéspont', t0)
    blokk = k.blokk_osszes(jz['kartyak'], t0)
    valasz = k.valasz_osszes(jz['lekerdezesek'])
    halad('lekérdezések', t0)
    kwic = k.kwic(sorted(k.hs + k.gs))
    halad('kwic', t0)
    celvers = celvers_kigyujt(k, kwic, blokk, valasz)
    commit = subprocess.run(['git', 'log', '-1', '--format=%H', '--', 'adat', 'konkordancia'], cwd=GYOKER, capture_output=True, text=True, check=True).stdout.strip()
    db_ts = k.kz.meta.get('epites_ts', '')
    adat = {
        'meta': {
            'proveniencia': 'scope=%s %d, %d vers | forras=pardes.db (sqlite_epit.py --mod teljes), konkordancia/*.tsv, naplok/ jegyzékek | ts=%s (adatbázis-építés)'
                            % (KONYV, FEJEZET, len(k.versek), db_ts),
            'ts': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'adat_commit': commit, 'db_epites_ts': db_ts,
            'kivonat_parancs': 'python eszkozok/olvaso_kiserlet/kivonat.py --db <pardes.db>', 'jp_visszaeses': k.jp_visszaeses},
        'elemek': jz, 'versek': k.versek_adat(), 'strongok': k.strongok(), 'blokk': blokk, 'valasz': valasz, 'kwic': kwic,
        'celvers': celvers, 'parhuzamos': k.parhuzamos(), 'kalauz': k.kalauz(), 'konyvek': k.konyvek(), 'ismert_hibak': None}
    adat['ismert_hibak'] = ismert_hibak(adat['versek'], adat['strongok'], blokk)
    return adat, k


def nagy_ut(ut):
    return re.sub(r'\.json$', '', ut) + '_nagy.json.gz'


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--db')
    ap.add_argument('--csak-hibak', action='store_true', help='csak az elemjegyzék és az ismert hibák frissítése a kész adat.json-ban')
    ap.add_argument('--ki', default=KI_ALAP)
    a = ap.parse_args()
    if a.csak_hibak:
        return csak_hibak(a.ki)
    if not a.db:
        ap.error('a --db kötelező')
    t0 = time.time()
    adat, k = epit(a.db)
    os.makedirs(os.path.dirname(os.path.abspath(a.ki)), exist_ok=True)
    nagy = {x: adat.pop(x) for x in NAGY}
    kis_ir(a.ki, adat)
    s = json.dumps(nagy, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    with open(nagy_ut(a.ki), 'wb') as f:
        f.write(gzip.compress(s.encode('utf-8'), 9, mtime=0))
    for h in k.hianyok:
        print('HIÁNY:', h)
    print('kész: %s, %d bájt, %.0f s' % (a.ki, len(s.encode('utf-8')), time.time() - t0))


if __name__ == '__main__':
    main()
