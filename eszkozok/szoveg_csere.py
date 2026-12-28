#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
szoveg_csere.py -- táblavezérelt szövegcsere bizonyíték-kapuval (F241).

Futtatás: python eszkozok/szoveg_csere.py <fa gyökere> <tábla.tsv> [--ellenoriz]

A tábla TAB-tagolt, fejléccel: `azonosito, fajl, regi, uj, alap, bizonyitek`. Soronként a `regi` pontosan egyszer
áll a `fajl`-ban (a 【NAPLO kezdetű sorok nem számítanak): a csere `uj`-ra. A sor „már kész”, ha az `uj` pontosan
egyszer áll, és a `regi` az `uj`-on kívül nem; az ilyen sorok azonosítója külön ki van írva. Minden sor az eredeti
szövegen dől el: egy fájlon belül egymásba érő sorok (az egyik `regi`-je a másik `uj`-ában vagy `regi`-jében,
átfedő hely, vagy olyan eredmény, amelyen a második futás nem „már kész”) hibás táblát jelentenek.
Bármely hibánál hibalista, 1-es kilépőkód, és SEMMI nem íródik. Az írás ideiglenes fájlokon és `os.replace`-en át
megy, hibánál az eredeti tartalom visszaáll. A `--ellenoriz` csak ellenőriz, nem ír.

A `bizonyitek` kötelező: legalább egy `útvonal:sorszám` (vagy `útvonal:tól-ig`) hivatkozás egy `adat/`,
`konkordancia/`, `naplok/` vagy `motivumok/` alatti fájlra. A fájl létezik a fában, a sorszám a fájlon belül van,
a sor (tartománynál a két végpont) nem üres; az útvonal nem léphet ki a fából. A sorszám nélkül említett útvonal nem
bizonyíték, de nem is hiba. Nem bizonyíték (hiba): a célfájl
olyan sora, amelyben a sor `regi` vagy `uj` szövege áll; nem `.md` fájlban a `#` kezdetű kommentsor; `.tsv`
fejlécsora. Minden `útvonal:sorszám` alakú hivatkozás ellenőrzött, és a négy mappa egyikére mutató, ilyen alakban
fel nem dolgozható szöveg is hiba. Más mappára mutató hivatkozás (például repón kívüli `be/...`) megengedett, de
önmagában nem elég. A vesszővel folytatott csupasz sorszám nem ellenőrzött.

KORLÁT: a kapu azt igazolja, hogy a hivatkozott sor létezik, azt NEM, hogy a mondat igaz; azt az
állítás-ellenőr ítéli.
"""

import os
import re
import shutil
import stat
import sys
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

OSZLOPOK = ('azonosito', 'fajl', 'regi', 'uj', 'alap', 'bizonyitek')
NEM_URES = ('azonosito', 'fajl', 'regi', 'uj', 'bizonyitek')
ADAT_MAPPAK = ('adat', 'konkordancia', 'naplok', 'motivumok')
_ELVALASZTO = r'\s:;,=*!?+|<>(){}\[\]`\'"„”“«»‹›’‘—'
_SORSZAM = r':(\d+)(?:[-–—‒‐‑−](\d+))?(?!\w)'
# bármely útvonal:sorszám (a fából kilépés kiszűréséhez)
HIVATKOZAS = re.compile(r'((?:(?<![^\W\d_])[A-Za-z]:(?=[/\\]))?[^%s]*[/\\][^%s]*)%s'
                        % (_ELVALASZTO, _ELVALASZTO, _SORSZAM))
# a négy adatmappa egyikére mutató szöveg kezdete, és az onnan elvárt teljes alak
ADAT_KEZDET = re.compile(r'(?<![\w./\\])(?:\.[/\\])?(?:%s)[/\\]' % '|'.join(ADAT_MAPPAK), re.IGNORECASE)
ADAT_HIVATKOZAS = re.compile(r'([^%s]*\.[A-Za-z0-9]+)%s' % (_ELVALASZTO, _SORSZAM))
# „útvonal:sorszám”-nak látszó, de fel nem dolgozható alak: szóköz a kettőspont körül vagy egy mappanévben
ADAT_GYANUS = re.compile(r'[^%s]*(?: [^%s/]*/[^%s]*)*\s*:\s*\d' % ((_ELVALASZTO,) * 3))


def _naplo(sor):
    return sor.startswith('【NAPLO')


def _faban(fa, ut):
    """A fán belüli teljes útvonal, vagy None, ha az `ut` kilép a fából (abszolút, `..`, linken át)."""
    ut = ut.replace('\\', '/')
    if ut.startswith('/') or re.match(r'[A-Za-z]:', ut) or '..' in ut.split('/'):
        return None
    gyoker = os.path.realpath(fa)
    teljes = os.path.realpath(os.path.join(gyoker, ut))
    try:
        if os.path.commonpath([gyoker, teljes]) != gyoker:
            return None
    except ValueError:
        return None
    return teljes


def _fajlsorok(teljes):
    with open(teljes, 'rb') as f:
        darabok = f.read().split(b'\n')
    if darabok and not darabok[-1]:
        darabok.pop()
    return darabok


def _fejlec_index(sorok):
    for i, sor in enumerate(sorok):
        s = sor.lstrip(b'\xef\xbb\xbf').strip()
        if s and not s.startswith(b'#'):
            return i
    return None


def _nem_bizonyitek(teljes, sorok, tol, ig, cel, szovegek):
    """Az ok, ha a tartomány valamelyik sora nem lehet bizonyíték; különben None."""
    kis = teljes.lower()
    onmaga = bool(cel) and os.path.isfile(cel) and os.path.samefile(teljes, cel)
    fejlec = _fejlec_index(sorok) if kis.endswith('.tsv') else None
    for i in range(tol - 1, ig):
        if i == fejlec:
            return 'a TSV fejlécsora nem bizonyíték'
        if not kis.endswith('.md') and sorok[i].lstrip(b'\xef\xbb\xbf').startswith(b'#'):
            return 'kommentsor nem bizonyíték'
        if onmaga and any(sz.encode('utf-8') in sorok[i] for sz in szovegek):
            return 'a célfájl cserélendő vagy csere utáni sora nem bizonyíték'
    return None


def _hivatkozas_hiba(fa, ut, tol, ig, gyorstar, cel, szovegek):
    teljes = _faban(fa, ut)
    if teljes is None:
        return 'az útvonal kilép a fából'
    if not os.path.isfile(teljes):
        return 'nincs ilyen fájl'
    reszek = os.path.relpath(teljes, os.path.realpath(fa)).replace('\\', '/').split('/')
    if reszek[0] not in ADAT_MAPPAK:
        return 'az útvonal nem adatmappába vezet'
    if teljes not in gyorstar:
        gyorstar[teljes] = _fajlsorok(teljes)
    sorok = gyorstar[teljes]
    if tol < 1 or ig < tol or ig > len(sorok):
        return 'a sorszám a fájlon kívül van (%d sor)' % len(sorok)
    if not sorok[tol - 1].strip() or not sorok[ig - 1].strip():
        return 'a hivatkozott sor üres'
    return _nem_bizonyitek(teljes, sorok, tol, ig, cel, szovegek)


def bizonyitek_hibak(fa, szoveg, gyorstar, cel=None, szovegek=()):
    """A `bizonyitek` mező hibái; üres lista, ha rendben. `cel`, `szovegek`: a célfájl és a sor `regi`/`uj` szövege."""
    hibak, ervenyes = [], 0
    for talalat in HIVATKOZAS.finditer(szoveg):
        if _faban(fa, talalat.group(1)) is None:
            hibak.append('%s: az útvonal kilép a fából' % talalat.group(0))
    for kezdet in ADAT_KEZDET.finditer(szoveg):
        talalat = ADAT_HIVATKOZAS.match(szoveg, kezdet.start())
        if not talalat:
            if ADAT_GYANUS.match(szoveg, kezdet.start()):  # a puszta, sorszám nélküli útvonal csak említés
                hibak.append('„%s”: fel nem dolgozható hivatkozás (kell: útvonal:sorszám)'
                             % szoveg[kezdet.start():kezdet.start() + 40])
            continue
        ut, tol, ig = talalat.group(1), int(talalat.group(2)), talalat.group(3)
        if _faban(fa, ut) is None:
            continue  # a kilépést az első menet már jelentette
        ok = _hivatkozas_hiba(fa, ut, tol, int(ig) if ig else tol, gyorstar, cel, szovegek)
        if ok:
            hibak.append('%s: %s' % (talalat.group(0), ok))
        else:
            ervenyes += 1
    if not hibak and not ervenyes:
        hibak.append('nincs ellenőrizhető adatsor-hivatkozás (útvonal:sorszám; %s alatt)'
                     % ', '.join(m + '/' for m in ADAT_MAPPAK))
    return hibak


def tabla_olvas(tabla):
    """(sorok szótárként, hibák)."""
    with open(tabla, encoding='utf-8-sig', newline='') as f:
        sorok = [s.rstrip('\r\n').split('\t') for s in f if s.strip()]
    if not sorok:
        return [], ['üres tábla']
    fej = sorok[0]
    hianyzo = [o for o in OSZLOPOK if o not in fej]
    if hianyzo:
        return [], ['hiányzó oszlop: %s' % ', '.join(hianyzo)]
    rekordok, hibak = [], []
    for szam, mezok in enumerate(sorok[1:], start=1):
        if len(mezok) != len(fej):
            hibak.append('%d. adatsor: %d mező a %d helyett' % (szam, len(mezok), len(fej)))
            continue
        r = dict(zip(fej, mezok))
        ures = [o for o in NEM_URES if not r[o].strip()]
        if ures:
            hibak.append('%d. adatsor (%s): üres mező: %s' % (szam, r['azonosito'], ', '.join(ures)))
            continue
        rekordok.append(r)
    return rekordok, hibak


def _helyek(sorok, minta):
    """A minta minden (átfedő is) előfordulása: (sorindex, kezdet, vég); a 【NAPLO sorok nélkül."""
    ki = []
    for i, sor in enumerate(sorok):
        if _naplo(sor):
            continue
        k = sor.find(minta)
        while k >= 0:
            ki.append((i, k, k + len(minta)))
            k = sor.find(minta, k + 1)
    return ki


def _allapot(sorok, regi, uj):
    """('kesz' | 'csere' | 'hiba', a sor helye vagy None, regi db, uj db)."""
    h_regi, h_uj = _helyek(sorok, regi), _helyek(sorok, uj)
    if len(h_uj) == 1:
        i, k, v = h_uj[0]
        if all(j == i and k <= a and b <= v for j, a, b in h_regi):
            return 'kesz', h_uj[0], len(h_regi), 1
    if len(h_regi) == 1:
        return 'csere', h_regi[0], 1, len(h_uj)
    return 'hiba', None, len(h_regi), len(h_uj)


def _fajl_terv(sorok, rekordok):
    """Egy fájl sorai az eredeti szövegen: (új sorok, cserék száma, kész rekordok, hibák)."""
    hibak, helyek, kesz = [], [], []
    for i, a in enumerate(rekordok):
        for b in rekordok[i + 1:]:
            for x, y in ((a, b), (b, a)):
                if x['regi'] in y['uj'] or x['regi'] in y['regi']:
                    hibak.append('%s és %s: egymásba érő sorok (az egyik `regi`-je a másik szövegében áll)'
                                 % (y['azonosito'], x['azonosito']))
                    break
    for r in rekordok:
        allapot, hely, n_regi, n_uj = _allapot(sorok, r['regi'], r['uj'])
        if allapot == 'hiba':
            hibak.append('%s (%s): regi %d-szor, uj %d-szor' % (r['azonosito'], r['fajl'], n_regi, n_uj))
            continue
        helyek.append((hely, allapot, r))
        if allapot == 'kesz':
            kesz.append(r)
    helyek.sort(key=lambda h: h[0])
    for (a, _s, ra), (b, _t, rb) in zip(helyek, helyek[1:]):
        if a[0] == b[0] and b[1] < a[2]:
            hibak.append('%s és %s: átfedő hely' % (ra['azonosito'], rb['azonosito']))
    if hibak:
        return sorok, 0, kesz, hibak
    uj_sorok, csere = list(sorok), 0
    for (i, k, v), allapot, r in reversed(helyek):
        if allapot == 'csere':
            uj_sorok[i] = uj_sorok[i][:k] + r['uj'] + uj_sorok[i][v:]
            csere += 1
    for r in rekordok:
        if _allapot(uj_sorok, r['regi'], r['uj'])[0] != 'kesz':
            hibak.append('%s (%s): a csere után a második futás nem lenne „már kész”' % (r['azonosito'], r['fajl']))
    return uj_sorok, csere, kesz, hibak


def _ideiglenes(cel, adat):
    fd, ut = tempfile.mkstemp(prefix='.szoveg_csere_', suffix='.tmp', dir=os.path.dirname(cel))
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(adat)
        shutil.copymode(cel, ut)
    except BaseException:
        _torol(ut)
        raise
    return ut


def _torol(ut):
    if os.path.exists(ut):
        os.chmod(ut, stat.S_IWRITE | stat.S_IREAD)
        os.remove(ut)


def ir(valtozasok):
    """`valtozasok`: {célfájl: (eredeti bájtok, új bájtok)}. Hibánál a már cserélt fájlok visszaállnak."""
    ideiglenes, cserelt = {}, []
    try:
        for cel, (_regi, uj) in valtozasok.items():
            ideiglenes[cel] = _ideiglenes(cel, uj)
        for cel, ut in ideiglenes.items():
            os.replace(ut, cel)
            cserelt.append(cel)
    except BaseException:
        for cel in cserelt:
            eredeti = valtozasok[cel][0]
            try:
                os.replace(_ideiglenes(cel, eredeti), cel)
            except OSError:
                with open(cel, 'wb') as f:
                    f.write(eredeti)
        raise
    finally:
        for ut in ideiglenes.values():
            _torol(ut)


def futtat(fa, tabla, csak_ellenoriz=False):
    rekordok, hibak = tabla_olvas(tabla)
    eredeti, fajlonkent, gyorstar = {}, {}, {}
    for r in rekordok:
        nev = '%s (%s)' % (r['azonosito'], r['fajl'])
        teljes = _faban(fa, r['fajl'])
        hibak.extend('%s: %s' % (nev, h) for h in
                     bizonyitek_hibak(fa, r['bizonyitek'], gyorstar, teljes, (r['regi'], r['uj'])))
        if teljes is None:
            hibak.append('%s: a célfájl útvonala kilép a fából' % nev)
            continue
        if teljes not in eredeti:
            if not os.path.isfile(teljes):
                hibak.append('%s: nincs ilyen célfájl' % nev)
                continue
            with open(teljes, 'rb') as f:
                eredeti[teljes] = f.read()
        fajlonkent.setdefault(teljes, []).append(r)
    valtozasok, csere, kesz = {}, 0, []
    for teljes, sajat in fajlonkent.items():
        try:
            szoveg = eredeti[teljes].decode('utf-8')
        except UnicodeDecodeError:
            hibak.append('%s: a célfájl nem UTF-8' % sajat[0]['fajl'])
            continue
        uj_sorok, n, k, h = _fajl_terv(szoveg.split('\n'), sajat)
        hibak.extend(h)
        csere += n
        kesz.extend(k)
        uj_szoveg = '\n'.join(uj_sorok)
        if uj_szoveg != szoveg:
            valtozasok[teljes] = (eredeti[teljes], uj_szoveg.encode('utf-8'))
    if hibak:
        print('HIBA, semmi nem íródott:\n' + '\n'.join(hibak))
        return 1
    for r in kesz:
        print('MÁR KÉSZ: %s (%s): a `regi` nem áll külön, az `uj` igen; első futásnál ellenőrizd a `regi`-t'
              % (r['azonosito'], r['fajl']))
    if csak_ellenoriz:
        print('ellenőrzés rendben; cserélendő: %d, már kész: %d (semmi nem íródott)' % (csere, len(kesz)))
        return 0
    try:
        ir(valtozasok)
    except OSError as e:
        print('HIBA az írásnál, az eredeti tartalom visszaállt: %s' % e)
        return 1
    print('csere: %d, már kész: %d, módosított fájl: %d' % (csere, len(kesz), len(valtozasok)))
    return 0


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    csak_ellenoriz = '--ellenoriz' in argv
    argv = [a for a in argv if a != '--ellenoriz']
    if len(argv) != 2 or any(a.startswith('--') for a in argv):
        print('használat: szoveg_csere.py <fa gyökere> <tábla.tsv> [--ellenoriz]', file=sys.stderr)
        return 2
    return futtat(argv[0], argv[1], csak_ellenoriz)


if __name__ == '__main__':
    sys.exit(main())
