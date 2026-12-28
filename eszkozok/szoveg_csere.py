#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
szoveg_csere.py -- táblavezérelt szövegcsere bizonyíték-kapuval (F241).

Futtatás: python eszkozok/szoveg_csere.py <fa gyökere> <tábla.tsv> [--ellenoriz]

A tábla TAB-tagolt, fejléccel: `azonosito, fajl, regi, uj, alap, bizonyitek`. Soronként a `regi` pontosan egyszer
áll a `fajl`-ban (a 【NAPLO kezdetű sorok nem számítanak): a csere `uj`-ra. Ha a `regi` nincs, de az `uj` pontosan
egyszer ott van, a sor kész (idempotens). Bármely hibánál hibalista, 1-es kilépőkód, és SEMMI nem íródik.
A `--ellenoriz` csak ellenőriz, nem ír.

A `bizonyitek` kötelező: legalább egy `útvonal:sorszám` (vagy `útvonal:tól-ig`) hivatkozás egy `adat/`,
`konkordancia/`, `naplok/` vagy `motivumok/` alatti fájlra. A fájl létezik a fában, a sorszám a fájlon belül van,
a sor (tartománynál a két végpont) nem üres; az útvonal nem léphet ki a fából. Más mappára mutató hivatkozás
(például repón kívüli `be/...`) megengedett, de önmagában nem elég. Csak a teljes `útvonal:sorszám` alak
ellenőrzött; a vesszővel folytatott csupasz sorszám nem.

KORLÁT: a kapu azt igazolja, hogy a hivatkozott sor létezik, azt NEM, hogy a mondat igaz; azt az
állítás-ellenőr ítéli.
"""

import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

OSZLOPOK = ('azonosito', 'fajl', 'regi', 'uj', 'alap', 'bizonyitek')
NEM_URES = ('azonosito', 'fajl', 'regi', 'uj', 'bizonyitek')
ADAT_MAPPAK = ('adat', 'konkordancia', 'naplok', 'motivumok')
HIVATKOZAS = re.compile(
    r'(?<![^\s;,(\[`„"])'                       # a hivatkozás szóhatáron kezdődik
    r'((?:[A-Za-z]:)?[^\s:;,()\[\]`„”"]*[/\\][^\s:;,()\[\]`„”"]*\.[A-Za-z0-9]+)'
    r':(\d+)(?:[-–](\d+))?')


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


def bizonyitek_hibak(fa, szoveg, gyorstar):
    """A `bizonyitek` mező hibái; üres lista, ha rendben."""
    hibak, ervenyes = [], 0
    for talalat in HIVATKOZAS.finditer(szoveg):
        ut, tol, ig = talalat.group(1), int(talalat.group(2)), talalat.group(3)
        ig = int(ig) if ig else tol
        jel = talalat.group(0)
        teljes = _faban(fa, ut)
        if teljes is None:
            hibak.append('%s: az útvonal kilép a fából' % jel)
            continue
        reszek = os.path.relpath(teljes, os.path.realpath(fa)).replace('\\', '/').split('/')
        if reszek[0] not in ADAT_MAPPAK:
            continue
        if not os.path.isfile(teljes):
            hibak.append('%s: nincs ilyen fájl' % jel)
            continue
        if teljes not in gyorstar:
            gyorstar[teljes] = _fajlsorok(teljes)
        sorok = gyorstar[teljes]
        if tol < 1 or ig < tol or ig > len(sorok):
            hibak.append('%s: a sorszám a fájlon kívül van (%d sor)' % (jel, len(sorok)))
        elif not sorok[tol - 1].strip() or not sorok[ig - 1].strip():
            hibak.append('%s: a hivatkozott sor üres' % jel)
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


def futtat(fa, tabla, csak_ellenoriz=False):
    rekordok, hibak = tabla_olvas(tabla)
    eredeti, uj_allapot, gyorstar, csere, kesz = {}, {}, {}, 0, 0
    for r in rekordok:
        nev = '%s (%s)' % (r['azonosito'], r['fajl'])
        hibak.extend('%s: %s' % (nev, h) for h in bizonyitek_hibak(fa, r['bizonyitek'], gyorstar))
        teljes = _faban(fa, r['fajl'])
        if teljes is None:
            hibak.append('%s: a célfájl útvonala kilép a fából' % nev)
            continue
        if teljes not in eredeti:
            if not os.path.isfile(teljes):
                hibak.append('%s: nincs ilyen célfájl' % nev)
                continue
            with open(teljes, encoding='utf-8', newline='') as f:
                eredeti[teljes] = f.read()
            uj_allapot[teljes] = eredeti[teljes].split('\n')
        fs = uj_allapot[teljes]

        def helyek(minta):
            return [(i, sor.count(minta)) for i, sor in enumerate(fs) if not _naplo(sor) and minta in sor]

        regi, uj = r['regi'], r['uj']
        h_regi, h_uj = helyek(regi), helyek(uj)
        n_regi, n_uj = sum(n for _i, n in h_regi), sum(n for _i, n in h_uj)
        # az `uj` tartalmazhatja a `regi`-t: ilyenkor a kész állapot az `uj` egyszeri megléte
        if n_uj == 1 and (n_regi == 0 or (regi in uj and n_regi == uj.count(regi))):
            kesz += 1
        elif n_regi == 1:
            i = h_regi[0][0]
            fs[i] = fs[i].replace(regi, uj)
            csere += 1
        else:
            hibak.append('%s: regi %d-szor, uj %d-szor' % (nev, n_regi, n_uj))
    if hibak:
        print('HIBA, semmi nem íródott:\n' + '\n'.join(hibak))
        return 1
    if csak_ellenoriz:
        print('ellenőrzés rendben; cserélendő: %d, már kész: %d (semmi nem íródott)' % (csere, kesz))
        return 0
    valtozott = 0
    for teljes, fs in uj_allapot.items():
        szoveg = '\n'.join(fs)
        if szoveg != eredeti[teljes]:
            with open(teljes, 'w', encoding='utf-8', newline='') as f:
                f.write(szoveg)
            valtozott += 1
    print('csere: %d, már kész: %d, módosított fájl: %d' % (csere, kesz, valtozott))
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
