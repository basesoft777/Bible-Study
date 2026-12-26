#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F281: a BDB-szakaszok összefűzése a kísérleti olvasó magyar kártyájához (egy szabály, egy hely).

A magyar fordítás táblájában (`adat/bdb_szakasz_hu.tsv`) sok sor magyar cellája üres, mert a nyers angol szótár egy hivatkozás közepén
kezd új bekezdést: a sor az előző szakasz folytatása, a magyar szövege abban áll. A közös tagoló (`bdb_tagolas.szeletelo_alak`) ilyenkor
az angolt írja a magyar helyére. Az `osszefuz` ezt váltja ki: a folytatás nem kap külön szöveget; ha egy jelentéspontnak egyáltalán nincs
saját magyar szövege, jelölt magyar felirat áll ott. Az angol eredeti a kártya csukott „Angol eredeti” részében változatlan.

A készülő közös összefűzőre (a szakasztábla `folytatas` oszlopa, F241) itt, az `osszefuz`-ben kell átállni; más hely nem dönt.
"""
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

MASUTT = '[Ennek a pontnak itt nincs külön magyar szövege: a fordítás egy másik pontnál, összevonva adja.]'
NINCS = '[Ehhez a ponthoz nincs külön magyar szöveg.]'
HIVATKOZAS = re.compile(r'\d+:\d+')
HEBER = re.compile('[א-ת]{2,}')


def tanuk(szoveg):
    """A szöveg nyelvtől független elemei: igehely-számok és héber szavak (pontozás nélkül)."""
    s = re.sub('[֑-ׇ]', '', unicodedata.normalize('NFD', szoveg or ''))
    return HIVATKOZAS.findall(s) + HEBER.findall(s)


def magyar(h):
    """A sor használható magyar szövege; az `elakad` kategória szövege nem az (a közös tagoló szabálya)."""
    return (h or {}).get('szoveg_hu') if (h or {}).get('kategoria') != 'elakad' else None


def sorol(sorok, hu):
    """[(sor, állapot)] a címsorok nélkül; állapot: `magyar` | `folytatas` (a magyar szöveg az előző szakaszban áll) | `masutt` (a szócikk
    másik szakaszában) | `nincs`. A tanú az igehely és a héber szó: legalább a felének ott kell állnia. Tanú nélküli sornál a tábla
    `jelolo_nelkul` kategóriája dönt (SEMA 2.32: a sor szövege az előző szakaszban halad)."""
    rend = sorted((r for r in sorok if r['utvonal'] != 'cim'), key=lambda r: int(r['sorszam']))
    szovegek = {r['sorszam']: set(tanuk(magyar(hu.get(r['sorszam'])))) for r in rend if magyar(hu.get(r['sorszam']))}
    ki, elozo = [], None
    for r in rend:
        if r['sorszam'] in szovegek:
            elozo = r['sorszam']
            ki.append((r, 'magyar'))
            continue
        t = tanuk(r.get('szoveg'))

        def benne(n):
            return n is not None and 2 * sum(x in szovegek[n] for x in t) >= len(t)
        if t:
            a = 'folytatas' if benne(elozo) else 'masutt' if any(benne(n) for n in szovegek) else 'nincs'
        else:
            a = 'folytatas' if elozo is not None and (hu.get(r['sorszam']) or {}).get('kategoria') == 'jelolo_nelkul' else 'nincs'
        ki.append((r, a))
    return ki


def osszefuz(sorok, hu):
    """(sorok, hu) a közös tagolónak: minden sornak van magyar szövege, vagy üres (az előző szakasz folytatása). Felirat a pont első
    során áll, ha a pontnak (rész és útvonal) egyetlen sora sem ad magyar szöveget; a fejhez (cím utáni szöveg) nem kell."""
    allapot = sorol(sorok, hu)
    hely = lambda r: (r.get('bdb_id', ''), r.get('resz') or '', r['utvonal'])   # noqa: E731
    van = {hely(r) for r, a in allapot if a == 'magyar'}
    uj, uj_hu = [r for r in sorok if r['utvonal'] == 'cim'], {n: h for n, h in hu.items() if magyar(h)}
    for r, a in allapot:
        if a != 'magyar':
            felirat = ''
            if hely(r) not in van and (r['utvonal'] != 'fej' or a == 'nincs'):
                felirat = MASUTT if a in ('folytatas', 'masutt') else NINCS
                van.add(hely(r))
            r = dict(r, szoveg=felirat)
        uj.append(r)
    return sorted(uj, key=lambda r: int(r['sorszam'])), uj_hu


def bekot(tagolas):
    """A közös tagoló magyar ágát az összefűzött sorokkal hívatja (csak ebben a folyamatban; a modul fájlja nem változik)."""
    eredeti = tagolas.szeletelo_alak
    if getattr(eredeti, 'osszefuzott', False):
        return

    def szeletelo_alak(sorok, hu, nyelv, fej_elemzo, *a, **k):
        if nyelv == 'hu':
            cim = next((r.get('szoveg') or '' for r in sorok if r['utvonal'] == 'cim'), '')
            sorok, hu = osszefuz(sorok, hu)
            if re.search('[A-Za-z]{3}', re.sub(r'^H\d+\..*', '', cim)):
                # az elemző a címsort a magyar fej elé írja; ha a címsor nem „H1234. átírás”, hanem angol szöveg (H9009), a fej első
                # héber betűje a címszó
                eredeti_elemzo = fej_elemzo
                fej_elemzo = lambda t: eredeti_elemzo('H0000. - %s %s' % ((re.findall('[א-ת]', t) or [''])[0], t) if t else t)   # noqa: E731
        return eredeti(sorok, hu, nyelv, fej_elemzo, *a, **k)
    szeletelo_alak.osszefuzott = True
    tagolas.szeletelo_alak = szeletelo_alak
