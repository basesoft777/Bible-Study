#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
elozmeny.py -- mi készült már egy témában: kereső a naplók, briefek, döntések és a helyi tudástár címeiben.

Miért: 2027-01-02-án háromszor indult felmérés olyasmire, ami kész volt (a szerkesztő: „ismét olyan ami már elvégeztünk”;
a kapura: „Igen, készüljön”). A kapu: `eszkozok/elozmeny_or.py`; a szabály helye: `.claude/commands/gazda-indit.md` 6. pont.

Hol keres: `naplok/**/*.md`, a gyökér briefjei és tervei (`*BRIEF*.md`, `*TERV*.md`), a `DONTESEK.md` és a
`dontesek/uj/*.md` sorai (soronként egy tétel), és a helyi tudástár (`PARDES_TUDASTAR`, alapból `C:/Users/bases/Bible-Study-tudastar`; a hiánya nem hiba) `.md` és `.tsv` fájljai. A tudástár
`sajat/` és `beszelgetesek/nyers/` mappája kimarad, és a gépi másolatoké is (`kivonatok/`, `koztes/`, `tmp/`).
Jegyzéktáblák a tudástárban (soronként egy tétel, a találat elöl áll, a kiírt fájl a sorban hivatkozott, létező irat, ennek híján a jegyzék):
bármely .md „felmértük” vagy „kész felmérés” címsora alatti kétoszlopos tábla, és a `KEZDD_ITT.md` „Témák” táblája (a „Téma”, a „Mire ad választ”
cella és az „Így is keresed” vesszős kifejezései külön-külön). Itt az összetett szó két fele külön szóban is megállhat („adatkínálat”: „az adat”,
`vers_kinalat.md`).
Mit néz: a fájlnevet, a címsorokat és az első sorokat, nem a teljes szöveget. Találat: a téma szavai EGY helyen együtt állnak (fájlnév + egy
címsor, vagy fájlnév + első sorok); két szóig mind, három szótól a kétharmaduk. A vesszővel elválasztott megnevezések külön
keresések („adatkínálat, hasznos blokk”): ugyanaz a téma más néven is álljon a hívásban. Kis- és nagybetű, ékezet nem számít; a szó elejének
egyezése elég (ragozás). Az általános szó (felmérés, mérés, leltár …) nem téma, a keresésből kimarad.

CLI:
    python eszkozok/elozmeny.py keres <szavak>[, <más néven>]     legfeljebb 10 sor: fájl | címsor | dátum
Kilépési kód: 0 (találat nélkül is), 2 hívási hiba (nincs témaszó).
"""
import math
import os
import re
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TUDASTAR = os.environ.get('PARDES_TUDASTAR') or 'C:/Users/bases/Bible-Study-tudastar'
KIHAGY = ('/sajat/', '/beszelgetesek/nyers/', '/kivonatok/', '/koztes/', '/tmp/')
LEGFELJEBB = 10
OLVAS_MAX = 200000   # karakter fájlonként
ELSO_SOROK = 600     # karakter
ALTALANOS = ('felmer', 'meres', 'leltar', 'kutat', 'terkep', 'feltar', 'gyujt', 'osszegyujt', 'kigyujt', 'vizsgal', 'elemzes', 'attekint',
             'nincs', 'minden', 'teljes', 'vagy', 'hogy', 'amit')
DATUM = re.compile(r'20\d\d[-_.]\d\d[-_.]\d\d')
JEGYZEK_CIM = ('felmertuk', 'kesz felmeres')
CIMSOR = re.compile(r'\n#{1,4}\s+(.+)')   # a „\n#” betűpárra ugorva keres, jóval gyorsabb a soreleji (re.M) mintánál
HIVATKOZAS = re.compile(r'\]\(([^)]+)\)|`([^`]+)`')
SZALAK = 16   # egyidejű fájlolvasás (hideg lemeznél a megnyitás a drága)


EKEZET = str.maketrans('áéíóöőúüű', 'aeiooouuu')
RAG = ('nak', 'nek', 'ban', 'ben', 'bol', 'rol', 'tol', 'val', 'vel', 'hoz', 'hez', 'nal', 'nel', 'ok', 'ek', 'ak', 'ot', 'et', 'at', 'ra', 're',
       'ja', 'je', 'k', 't')


def normal(s):
    """Kisbetűs, ékezet nélküli alak (magyar betűk; betűnkénti felbontás helyett táblával, mert fájlok ezrein fut)."""
    return unicodedata.normalize('NFC', s).lower().translate(EKEZET)


def szoto(w):
    """A szó eleje egy rag és a tővégi a/e nélkül; legalább 4 betű marad."""
    for rag in RAG:
        if w.endswith(rag) and len(w) - len(rag) >= 4:
            w = w[:-len(rag)]
            break
    return w[:-1] if len(w) >= 6 and w[-1] in 'ae' else w


def tovek(szavak):
    """A téma szavainak töve; 3 betűnél rövidebb és általános szó nélkül."""
    ki = []
    for w in re.findall(r'[^\W_]+', normal(szavak)):
        if len(w) < 3 or w.startswith(ALTALANOS):
            continue
        t = szoto(w)
        if t not in ki:
            ki.append(t)
    return ki


def _minta(t):
    return re.compile(r'(?<![^\W_])' + re.escape(t))


class _Osszetett:
    """A tő egy szó elején áll, vagy két, legalább 4 betűs fele külön-külön (összetett szó a jegyzéksorokban)."""

    def __init__(self, t):
        self.egesz = _minta(t)
        self.felek = [(_minta(t[:i]), _minta(t[i:])) for i in range(4, len(t) - 3)]

    def search(self, szoveg):
        return self.egesz.search(szoveg) or any(a.search(szoveg) and b.search(szoveg) for a, b in self.felek)


def csoportok(szavak, minta=_minta):
    """A vesszővel elválasztott megnevezések külön keresések: [[(tő mintája), …], …]."""
    return [[minta(t) for t in tov] for tov in map(tovek, re.split(r'[,|/]', szavak)) if tov]


def pont(csop, szoveg):
    """0, ha egyik megnevezés sem áll együtt a (normalizált) szövegben; különben 1-10: a legjobb megnevezés szavainak egyező hányada."""
    legjobb = 0
    for tov in csop:
        n = sum(1 for t in tov if t.search(szoveg))
        if n >= (len(tov) if len(tov) <= 2 else math.ceil(len(tov) * 2 / 3)):
            legjobb = max(legjobb, 10 * n // len(tov))
    return legjobb


def _olvas(ut):
    try:
        with open(ut, encoding='utf-8', errors='replace') as f:
            return f.read(OLVAS_MAX)
    except OSError:
        return None


def _fajlok(gyoker, tudastar):
    """(kiírt út, teljes út, a repóé-e) minden keresett fájlra."""
    for nev in sorted(os.listdir(gyoker)):
        if nev.endswith('.md') and ('BRIEF' in nev or 'TERV' in nev):
            yield nev, os.path.join(gyoker, nev), True
    for alap, kiterj, repo in ((os.path.join(gyoker, 'naplok'), ('.md',), True), (tudastar, ('.md', '.tsv'), False)):
        for mappa, almappak, nevek in os.walk(alap):
            if not repo:   # a kihagyott mappákba be se lépjen
                almappak[:] = [a for a in almappak if not any(k in os.path.join(mappa, a, '')[len(alap):].replace('\\', '/') for k in KIHAGY)]
            for nev in nevek:
                ut = os.path.join(mappa, nev).replace('\\', '/')
                if not nev.endswith(kiterj) or (not repo and any(k in ut[len(alap):] for k in KIHAGY)):
                    continue
                yield (os.path.relpath(ut, gyoker).replace('\\', '/') if repo else ut), ut, repo


def _tablak(szoveg):
    """(a tábla fölötti utolsó címsor, fejléccellák, adatsorok celláinak listája) a markdown-szöveg minden táblájára."""
    cim, tabla = '', []
    for sor in szoveg.split('\n') + ['']:
        s = sor.strip()
        if s.startswith('|'):
            tabla.append([c.strip() for c in re.split(r'(?<!\\)\|', s.strip('|'))])
            continue
        if len(tabla) > 2 and set(''.join(tabla[1])) <= set('-: '):
            yield cim, tabla[0], tabla[2:]
        tabla = []
        m = re.match(r'#{1,4}\s+(.+)', s)
        if m:
            cim = m.group(1)


def _hivatkozott(cella, mappak):
    """A cellában hivatkozott (`…` vagy markdown-link) első létező fájl teljes útja, vagy None."""
    for link, kod in HIVATKOZAS.findall(cella):
        h = (link or kod).split('#')[0].strip()
        for mappa in mappak:
            ut = os.path.abspath(os.path.join(mappa, h))
            if h and os.path.isfile(ut):
                return ut.replace('\\', '/')
    return None


def _jegyzek(ut, szoveg, gyoker, tudastar):
    """(fájl, tételcím, [külön keresett egységek], dátum) egy tudástárbeli .md jegyzéktábláinak soraira."""
    kezdd = os.path.normcase(os.path.abspath(ut)) == os.path.normcase(os.path.abspath(os.path.join(tudastar, 'KEZDD_ITT.md')))
    mappak = (os.path.dirname(ut), tudastar, gyoker)
    for cim, fej, adatsorok in _tablak(szoveg):
        cim = normal(cim)
        temak = kezdd and cim.strip() == 'temak'
        if not temak and not (len(fej) == 2 and any(j in cim for j in JEGYZEK_CIM)):
            continue
        for cellak in adatsorok:
            if len(cellak) != len(fej):
                continue
            if temak:
                o = {normal(n): c for n, c in zip(fej, cellak)}
                targy, cel = o.get('tema', ''), o.get('elobb ezt olvasd', '')
                egysegek = [targy, o.get('mire ad valaszt', '')] + o.get('igy is keresed', '').split(',')
                targy = 'téma: ' + targy
            else:
                targy, cel = cellak
                egysegek = [targy + ' ' + cel]
                targy = 'felmértük: ' + targy
            d = DATUM.search(' '.join(cellak)) or DATUM.search(szoveg[:1500])
            yield (_hivatkozott(cel, mappak) or ut, targy, egysegek, re.sub(r'[_.]', '-', d.group(0)) if d else '')


def _dontesek(gyoker):
    uj = os.path.join(gyoker, 'dontesek', 'uj')
    utak = [os.path.join(gyoker, 'DONTESEK.md')]
    utak += [os.path.join(uj, n) for n in sorted(os.listdir(uj))] if os.path.isdir(uj) else []
    for ut in utak:
        if not os.path.exists(ut):
            continue
        with open(ut, encoding='utf-8', errors='replace') as f:
            for sor in f:
                m = re.match(r'\|\s*(DT-?\w+)\s*\|([^|]*)\|(.{0,400})', sor)
                if m:
                    d = DATUM.findall(sor)
                    yield (os.path.relpath(ut, gyoker).replace('\\', '/') + ' ' + m.group(1), m.group(2).strip(), m.group(3),
                           max(d) if d else '')


def keres(szavak, gyoker=None, tudastar=None, kihagy=()):
    """[(fájl, címsor, dátum)], a legjobb elöl, legfeljebb 10. `kihagy`: fájlutak, amelyek nem számítanak (a feladat saját briefje)."""
    gyoker, tudastar = gyoker or GYOKER, tudastar or TUDASTAR
    csop = csoportok(szavak)
    if not csop:
        return []
    ki, jegyzek = [], []   # (pont, dátum, fájl, címsor)
    ossze = csoportok(szavak, _Osszetett)
    kihagyott = {os.path.normcase(os.path.abspath(k)) for k in kihagy}
    fajlok = [x for x in _fajlok(gyoker, tudastar) if os.path.normcase(os.path.abspath(x[1])) not in kihagyott]
    with ThreadPoolExecutor(SZALAK) as szalak:
        szovegek = list(szalak.map(_olvas, [ut for _, ut, _ in fajlok]))
    for (nev, ut, repo), szoveg in zip(fajlok, szovegek):
        if szoveg is None:
            continue
        md = nev.endswith('.md')
        cimek = CIMSOR.findall('\n' + szoveg) if md else []
        minden_cim = normal(' '.join(cimek))
        if not repo and md and (any(j in minden_cim for j in JEGYZEK_CIM) or os.path.basename(nev) == 'KEZDD_ITT.md'):
            for f, targy, egysegek, datum in _jegyzek(ut, szoveg, gyoker, tudastar):
                n = max(pont(ossze, normal(e)) for e in egysegek)
                if n and os.path.normcase(os.path.abspath(f)) not in kihagyott:
                    jegyzek.append((n, datum, f, targy))
        alap = normal(os.path.basename(nev))
        elso = cimek[0] if cimek else szoveg.strip().split('\n')[0]
        # gyors szűrő: ami az összes résszel együtt sem áll össze, az részenként sem
        if not pont(csop, ' '.join((alap, minden_cim, normal(elso + ' ' + szoveg[:ELSO_SOROK])))):
            continue
        legjobb = (0, '')
        for suly, resz, mutat in [(3, '', elso), (3, elso, elso), (1, szoveg[:ELSO_SOROK], elso)] + [(2, c, c) for c in cimek[1:]]:
            n = pont(csop, alap + ' ' + normal(resz))
            if n and n * 10 + suly > legjobb[0]:
                legjobb = (n * 10 + suly, mutat)
        if legjobb[0]:
            d = DATUM.search(os.path.basename(nev)) or DATUM.search(szoveg[:1500])
            datum = re.sub(r'[_.]', '-', d.group(0)) if d else ''
            ki.append((legjobb[0], datum, nev, legjobb[1]))
    for nev, targy, eleje, datum in _dontesek(gyoker):
        n = pont(csop, normal(targy + ' ' + eleje))
        if n:
            ki.append((n * 10 + (2 if pont(csop, normal(targy)) else 1), datum, nev, targy))
    for lista in (jegyzek, ki):
        lista.sort(key=lambda x: (x[0], x[1]), reverse=True)
    egyedi, latott = [], set()
    for _, d, f, c in jegyzek:   # a jegyzéktalálat elöl; soronként egy tétel
        if (f, c) not in latott:
            latott.update({(f, c), os.path.normcase(os.path.abspath(f))})
            egyedi.append((f, c, d))
    for _, d, f, c in ki:   # ugyanaz az irat a repóban és a tudástárban, vagy jegyzéktalálatként már elöl: egy találat
        kulcs = c if f.endswith('.md') and len(c) > 20 else f
        if kulcs not in latott and os.path.normcase(os.path.abspath(os.path.join(gyoker, f))) not in latott:
            latott.add(kulcs)
            egyedi.append((f, c, d))
    return [(f, re.sub(r'\s+', ' ', c)[:110], d or 'dátum nélkül') for f, c, d in egyedi[:LEGFELJEBB]]


def sorok(talalatok):
    return '\n'.join(' | '.join(t) for t in talalatok)


def main(argv):
    if len(argv) < 3 or argv[1] != 'keres' or not tovek(' '.join(argv[2:])):
        print('Használat: python eszkozok/elozmeny.py keres <szavak> (legalább egy témaszó; a „felmérés”, „leltár” önmagában nem téma)',
              file=sys.stderr)
        return 2
    print(sorok(keres(' '.join(argv[2:]))) or 'nincs találat')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
