#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F281 gépi kapu: a Jónás 1 kivonata (`adat.json`, `adat_nagy.json.gz`) és a kísérleti felület (`kiserlet.html`) formai ellenőrzése.

Az elvárt értékeket a nyers forrásból veszi (`konkordancia/Macula_heber_Jonas.tsv`, `adat/glosszak_heber_hu.tsv`, `Karoli_1908.tsv`), nem a
kivonatból. Azt nem méri, hogy egy magyar jelentés félrevezető-e. Kilépés: 0, ha nincs bukás, különben 1.

Használat: python eszkozok/olvaso_kiserlet/kapu.py [--mappa naplok/f268_kiserlet] [--csak-adat]
"""
import argparse
import base64
import gzip
import json
import os
import re
import sys
from collections import Counter, defaultdict

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import angol  # noqa: E402
import karoli_strong_morf as morf  # noqa: E402

MAPPA = os.path.join(GYOKER, 'naplok', 'f268_kiserlet')
ELEMSZAM = {'kartyak': 136, 'lekerdezesek': 29, 'formak': 68}
SZAKSZO = re.compile(r'\bqal\b|perfectum|participium|consecutivum|\b(?:niph|pi|pu|hiph|hoph|hithp|hitp)[aeiēî]*[`ʿʽ\'’]?[aeiēî]+l\b', re.IGNORECASE)
FEJRESZ = re.compile(r'^\W*(?:főnév|ige|melléknév|határozószó|indulatszó|tulajdonnév|elöljárószó|hímnemű|nőnemű)\b', re.IGNORECASE)
ANGOL_MF = re.compile(r'\b(?:noun|verb|adjective|adverb|preposition|conjunction|particle|pronoun|suffix|article|unknown)\b', re.IGNORECASE)
NYERS_KOD = re.compile(r'\[[^\]]*\?\]|\b[A-Z][a-z]{0,2}[a-z0-9]*\d[a-z]{1,3}\b|\b(?:Nc|Vq|Vh|Vp|Vn|Sp|Rd|Td|To)[a-z0-9]*\b')
SZOFTVERNEV = re.compile(r'\b(?:Logos|Accordance|BLB|Blue Letter|BibleHub|e-Sword|STEP|Olive Tree|Bible Gateway|YouVersion)\b')
SZAB_FELIRAT = 'szokás szerint nincs bekötve'


def massal(t):
    return re.sub('[^א-ת]', '', t or '')


def itt(t):
    """A kártyán álló rövid jelentés: az elöljárós összetétel vers-szabálya (`jp.o` = szabaly) megelőzi a szó rövid jelentését."""
    return t['jp']['szoveg'] if (t.get('jp') or {}).get('o') == 'szabaly' else t['gl']


def tsv(ut):
    fej = None
    with open(os.path.join(GYOKER, ut), encoding='utf-8-sig') as f:
        for sor in f:
            c = sor.rstrip('\r\n').split('\t')
            if not c[0] or c[0].startswith('#'):
                continue
            if fej is None:
                fej = c
                continue
            yield dict(zip(fej, c + [''] * (len(fej) - len(c))))


def forrasok():
    """A nyers forrás: Macula-sorok versenként (szóazonosító szerint), glosszák Strong szerint, Károli-szöveg."""
    mac = defaultdict(list)
    for r in tsv('konkordancia/Macula_heber_Jonas.tsv'):
        if r['karoli'].startswith('Jón 1:') and massal(r['szo']):
            mac[r['karoli']].append((r['xml_id'], massal(r['szo']), r['morf']))
    hu, en = defaultdict(set), defaultdict(set)
    for r in tsv('adat/glosszak_heber_hu.tsv'):
        hu[r['strong']].add(r['glossza_hu'].strip())
        en[r['strong']].add(r['glossza_en'].strip().lower())
    karoli = {}
    with open(os.path.join(GYOKER, 'konkordancia', 'Karoli_1908.tsv'), encoding='utf-8-sig') as f:
        for sor in f:
            c = sor.rstrip('\r\n').split('\t')
            for i, x in enumerate(c[:-1]):
                if re.match(r'^Jón 1:\d+$', x):
                    karoli[x] = c[i + 1:]
    return {'mac': {k: sorted(v) for k, v in mac.items()}, 'hu': hu, 'en': en, 'karoli': karoli}


def betolt(mappa):
    with open(os.path.join(mappa, 'adat.json'), encoding='utf-8') as f:
        d = json.load(f)
    with open(os.path.join(mappa, 'adat_nagy.json.gz'), 'rb') as f:
        d.update(json.loads(gzip.decompress(f.read()).decode('utf-8')))
    return d


def szovegek(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from szovegek(v)
    elif isinstance(x, list):
        for v in x:
            yield from szovegek(v)


def adat_kapu(d, fo):
    """(bukások, számok) az adaton."""
    b, sz = [], Counter()

    def bukas(kod, mi):
        b.append((kod, mi))

    versek = {v['ig']: v for v in d['versek']}
    if set(versek) != set(fo['mac']) or set(versek) != set(fo['karoli']):
        bukas('VERS', 'a versek nem egyeznek a Macula és a Károli verseivel: %s' % sorted(set(versek) ^ set(fo['mac']) | set(versek) ^ set(fo['karoli'])))
    for ig, v in versek.items():
        sz['vers'] += 1
        if not v['el'] or not v['hu']:
            bukas('SZOADAT', '%s: nincs szóadat' % ig)
            continue
        if v['szoveg'] not in fo['karoli'].get(ig, ()):
            bukas('KAROLI', '%s: a szöveg eltér a Károli-forrástól' % ig)
        for w in v['hu']:
            if w['i'] is None or v['szoveg'][w['i']:w['e']] != w['s']:
                bukas('KAROLI', '%s: a(z) %s. szó helye hibás' % (ig, w['n']))
        mac = fo['mac'].get(ig, [])
        if [massal(t['a']) for t in v['el']] != [m[1] for m in mac]:
            bukas('HEBER', '%s: a héber elemek sora eltér a Macula-sortól' % ig)
        else:
            for t, m, te, me in zip(v['el'], mac, [None] + v['el'], [None] + mac):
                if t['kod'] != m[2]:
                    bukas('HEBER', '%s %s: a kód %s, a Maculában %s' % (ig, t['a'], t['kod'], m[2]))
                if te and (te['g'] == t['g']) != (me[0][:-1] == m[0][:-1]):
                    bukas('CSOPORT', '%s %s: az írott szó határa eltér a Maculától' % (ig, t['a']))
        en_n, hu_n = {t['n'] for t in v['el']}, {w['n'] for w in v['hu']}
        for h, e in v['parok']:
            if h not in hu_n or e not in en_n:
                bukas('PAR', '%s: a pár (%s, %s) nem létező szóra mutat' % (ig, h, e))
        for t in v['el']:
            hely = '%s %s %s' % (ig, t['s'], t['a'])
            sz['elem'] += 1
            gl = (t['gl'] or '').strip()
            alap = re.sub(r'[A-Za-z]$', '', t['s'])
            if not gl:
                bukas('GLOSSZA', '%s: nincs magyar rövid jelentés' % hely)
            else:
                if gl not in fo['hu'][t['s']] | fo['hu'][alap]:
                    bukas('GLOSSZA', '%s: „%s” nem a glosszatábla magyar oszlopából való' % (hely, gl))
                if gl.lower() in fo['en'][t['s']] | fo['en'][alap] and not (t['nev'] and gl in v['szoveg']):
                    bukas('ANGOL', '%s: a magyar mezőben az angol forrás áll: „%s”' % (hely, gl))
            jp = (t['jp'] or {}).get('szoveg') or ''
            if not jp:
                bukas('JELENTESPONT', '%s: üres jelentéspont' % hely)
            if jp.lower() in (fo['en'][t['s']] | fo['en'][alap]) - {gl.lower()} or angol.angol_futamok(jp):
                bukas('ANGOL', '%s: angol szöveg a jelentéspontban: „%s”' % (hely, jp[:80]))
            if SZAKSZO.search(jp):
                bukas('JELENTESPONT', '%s: nyelvtani szakszó: „%s”' % (hely, jp[:80]))
            if FEJRESZ.search(jp):
                bukas('JELENTESPONT', '%s: a szócikk nyelvtani fejrésze áll jelentésként: „%s”' % (hely, jp[:80]))
            vart = morf.heber(t['kod'] or '', morf.arami_vers(ig))
            if not t['mf'] or t['mf'] != vart:
                bukas('NYELVTAN', '%s: a nyelvtani sor „%s”, a fordító szerint „%s”' % (hely, t['mf'], vart))
            if ANGOL_MF.search(t['mf'] or '') or NYERS_KOD.search(t['mf'] or ''):
                bukas('NYELVTAN', '%s: nyers kód vagy angol szó: „%s”' % (hely, t['mf']))
        db = Counter(t['g'] for t in v['el'])
        sz['irott_szo'] += len(db)
        sz['tobbelemu'] += sum(1 for n in db.values() if n > 1)

    for g, n in ELEMSZAM.items():
        if len(d['elemek'][g]) != n:
            bukas('JEGYZEK', '%s: %d elem, a várt %d' % (g, len(d['elemek'][g]), n))
        for x in d['elemek'][g]:
            if SZOFTVERNEV.search(x.get('nev', '') + ' ' + x.get('leiras', '')):
                bukas('SZOFTVERNEV', '%s: más szoftver neve a feliraton: „%s”' % (x['id'], x['nev']))
    hs = {t['s'] for v in versek.values() for t in v['el']}
    nevek = {t['s'] for v in versek.values() for t in v['el'] if t['nev']}
    szavak = [('strongok', s, x.get('hu')) for s, x in d.get('strongok', {}).items()]
    szavak += [('kalauz', x['s'], x['hu']) for m in ('kulcsszavak', 'nevek', 'ritka_szavak') for x in d.get('kalauz', {}).get(m, ())]
    for hol, s, hu in szavak:
        alap = re.sub(r'[A-Za-z]$', '', s)
        if s[0] == 'H' and (hu or '') not in fo['hu'][s] | fo['hu'][alap] or angol.angol_futamok(hu or ''):
            bukas('ANGOL', '%s %s: „%s” nem a glosszatábla magyar jelentése' % (hol, s, hu))
        elif s[0] == 'H' and hu.lower() in fo['en'][s] | fo['en'][alap] and s not in nevek:
            bukas('ANGOL', '%s %s: angol jelentés: „%s”' % (hol, s, hu))
    minden_szo = set(d.get('strongok', {}))
    for tar, elemek in (('blokk', d['elemek']['kartyak']), ('valasz', d['elemek']['lekerdezesek'])):
        for e in elemek:
            kid = e['id']
            bl = d[tar].get(kid)
            if not bl or not bl['adat']:
                bukas('BLOKK', '%s: nincs kivonat' % kid)
                continue
            kulcs = set(bl['adat'])
            if bl['hatokor'] == 'vers' and kulcs != set(versek):
                bukas('BLOKK', '%s: nem minden versre készült' % kid)
            if bl['hatokor'] == 'szo' and not (any('@' in x for x in kulcs) or hs <= kulcs or all(x[0] == 'G' for x in kulcs)):
                bukas('BLOKK', '%s: nem minden szóra készült' % kid)
            if tar == 'valasz' and bl['hatokor'] == 'szo' and not minden_szo <= kulcs:
                bukas('BLOKK', '%s: %d kiválasztható szóra nem futott le' % (kid, len(minden_szo - kulcs)))
            for x, h in bl['adat'].items():
                if h is None:
                    sz['nincs_adat'] += 1
                    continue
                sz['blokk'] += 1
                if not re.sub(r'<[^>]+>|\s', '', h):
                    bukas('BLOKK', '%s %s: üres blokk „nincs adat” (null) helyett' % (kid, x))
                sz['angol_maradek'] += h.count('class="en-maradek"')
                if 'en-maradek' in h and kid not in angol.MARADEK:
                    bukas('ANGOL', '%s %s: angol töredék nem szótári blokkban' % (kid, x))
                for g in angol.gyanus(h):
                    bukas('ANGOL', '%s %s: jelöletlen angol szöveg: „%s”' % (kid, x, g[:80]))
            if e.get('nyelv') == 'en' and not any('lang="en"' in h for h in bl['adat'].values() if h) and any(bl['adat'].values()):
                bukas('ANGOL', '%s: angol forrású kártya nyelvjelölés nélkül' % kid)
    elemek = {(t['s'], ig): t for ig, v in versek.items() for t in reversed(v['el'])}
    for x, h in d['blokk'].get('szo.ebben', {'adat': {}})['adat'].items():
        s, ig = x.split('@')
        t = elemek.get((s, ig))
        if t is None:
            bukas('EBBEN', '%s: a kártya szava nem áll a vers szóadatában' % x)
            continue
        kod = re.search(r'\(([A-Za-z0-9]+)\)</p>', h or '')
        lxx = re.search(r'\(LXX\): <[^>]+>([^<]*)<', h or '')
        if not kod or kod.group(1) != t['kod'] or (lxx.group(1) if lxx else None) != t['lxx']:
            bukas('EBBEN', '%s: az „Ebben a versben” kártya alaktana vagy görög szava nem a versbeli szóé' % x)
        sz['ebben'] += 1
    for r in (r for k in d['kwic'].values() for r in k['sorok']):
        if r['ig'] not in d['celvers']:
            bukas('CELVERS', '%s: nincs meg a hivatkozott vers szövege' % r['ig'])
    for t in szovegek(d):
        if '{{' in t or '}}' in t:
            bukas('SABLONJEL', 'kitöltetlen sablonjel: „%s”' % t[:80])
    return b, sz


def html_kapu(nyers, d):
    """(bukások, számok) az elkészült felületen: a kártyasor szerkezete és a beágyazott adat."""
    b, sz = [], Counter()

    def bukas(kod, mi):
        b.append((kod, mi))
    if 'GENERÁLT' not in nyers[:400]:
        bukas('FEJLEC', 'hiányzik a GENERÁLT fejléc')
    if re.search(r'(?:src|href)="(?:https?:)?//', re.sub(r'<script type="application/[^>]*>.*?</script>', '', nyers, flags=re.S)):
        bukas('KULSO', 'a felület külső erőforrást tölt')
    m = re.search(r'<script type="application/octet-stream" id="adat-nagy">([^<]*)</script>', nyers)
    k = re.search(r'<script type="application/json" id="adat">(.*?)</script>', nyers, re.S)
    if not m or not k:
        return b + [('BEAGYAZAS', 'hiányzik a beágyazott adat')], sz
    ben = json.loads(k.group(1))
    ben.update(json.loads(gzip.decompress(base64.b64decode(m.group(1))).decode('utf-8')))
    if ben != d:
        bukas('BEAGYAZAS', 'a beágyazott adat eltér az adat.json és az adat_nagy.json.gz tartalmától: a felületet újra kell építeni')
    test = nyers[nyers.index('<body'):]
    test = re.sub(r'<script\b.*?</script>', '', test, flags=re.S)
    if '{{' in test or '}}' in test:
        bukas('SABLONJEL', 'kitöltetlen sablonjel a felületen')
    fa = angol.Fa(test).gyoker

    def mind(cs, oszt):
        return [x for x in cs.bejar() if x is not cs and oszt in x.osztaly()]
    szak = {x.attr.get('data-ig'): x for x in mind(fa, 'vb')}
    for v in d['versek']:
        ig = v['ig']
        s = szak.get(ig)
        if s is None:
            bukas('KARTYASOR', '%s: a vers nem jelenik meg' % ig)
            continue
        csop = defaultdict(list)
        for t in v['el']:
            csop[t['g']].append(t)
        keretek, folyo = mind(s, 'eszo'), mind(s, 'fszo')
        if len(keretek) != len(csop) or len(folyo) != len(csop):
            bukas('KERET', '%s: %d írott szó, %d keret, %d folyószöveg-szó' % (ig, len(csop), len(keretek), len(folyo)))
            continue
        hu = {w['n']: w['s'] for w in v['hu']}
        for g, ker, fo_ in zip(sorted(csop), keretek, folyo):
            el = csop[g]
            egesz = ''.join(t['a'].rstrip('/') for t in el)
            fej, kart = mind(ker, 'eszo-egesz'), mind(ker, 'ek')
            if [x.attr.get('data-er') for x in kart] != [str(t['n']) for t in el]:
                bukas('KERET', '%s %s: a szó elemei nem külön kártyán állnak' % (ig, egesz))
                continue
            if len(el) > 1:
                gyerek = [x for x in ker.gy if isinstance(x, angol.Csomo)]
                if len(fej) != 1 or fej[0].szoveg().strip() != egesz or gyerek[0] is not fej[0]:
                    bukas('KERET', '%s %s: nincs az egész írott szó az elemek fölött' % (ig, egesz))
                else:
                    sz['bontva'] += 1
            elif fej:
                bukas('KERET', '%s %s: egyelemű szó felső sorral' % (ig, egesz))
            if fo_.szoveg() != egesz:
                bukas('FOLYO', '%s: a folyószövegben „%s”, a kártyán „%s”' % (ig, fo_.szoveg(), egesz))
            for t, c in zip(el, kart):
                sz['kartya'] += 1
                par = ', '.join(hu[h] for h, e in v['parok'] if e == t['n']) or (SZAB_FELIRAT if t['szab'] else '—')
                for oszt, vart in (('alak', t['a'].rstrip('/')), ('str', t['s']), ('gl', itt(t) or ''), ('mf', t['mf']), ('hu', par)):
                    x = mind(c, oszt)
                    if len(x) != 1 or x[0].szoveg().strip() != vart.strip():
                        bukas('KARTYA', '%s %s: a(z) %s mező „%s”, a várt „%s”' % (ig, t['a'], oszt, x[0].szoveg() if x else 'nincs', vart))
        hk = [x.attr.get('data-hu') for x in mind(s, 'hk')]
        if hk != [str(w['n']) for w in v['hu']]:
            bukas('KARTYASOR', '%s: a magyar kártyasor hiányos' % ig)
    return b, sz


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--mappa', default=MAPPA)
    ap.add_argument('--csak-adat', action='store_true', help='a kiserlet.html nélkül (a felület építése előtt)')
    a = ap.parse_args(argv)
    d = betolt(a.mappa)
    b, sz = adat_kapu(d, forrasok())
    if not a.csak_adat:
        ut = os.path.join(a.mappa, 'kiserlet.html')
        if os.path.exists(ut):
            with open(ut, encoding='utf-8') as f:
                b2, sz2 = html_kapu(f.read(), d)
            b += b2
            sz += sz2
        else:
            b.append(('FELULET', 'nincs kiserlet.html'))
    for kod, n in sorted(Counter(k for k, _ in b).items()):
        print('BUKÁS %s: %d' % (kod, n))
        for mi in [m for k, m in b if k == kod][:8]:
            print('   ', mi)
    print('%d bukás | %d vers, %d héber elem, %d írott szó, ebből többelemű %d%s | %d kitöltött blokk, %d „nincs adat”, %d jelölt angol töredék a szótárakban' % (
        len(b), sz['vers'], sz['elem'], sz['irott_szo'], sz['tobbelemu'], '' if a.csak_adat else ', bontva megjelenik %d' % sz['bontva'],
        sz['blokk'], sz['nincs_adat'], sz['angol_maradek']))
    return 1 if b else 0


if __name__ == '__main__':
    sys.exit(main())
