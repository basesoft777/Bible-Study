#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gepsor_var.py -- megvárja egy gépsor-feladat (`eszkozok/gepsor.py`) vagy egy kimeneti logfájl végét; a végén a kilépési kódot és a
log HIBA/RENDBEN összesítő sorait írja ki. Arra való, hogy egy session `run_in_background`-dal indítsa, és a vége ébressze fel.

Használat (a repó gyökeréből):
    python eszkozok/gepsor_var.py --leiras "lapgen-tesztek"                  # a helyi sor jegye eltűnéséig
    python eszkozok/gepsor_var.py --azonosito 12345 --vps                    # a jegy pid-je; a VPS sorát ssh-n át kérdezi
    python eszkozok/gepsor_var.py --log /tmp/f241d20_fej2_pushelott.log --vps    # a log záró soráig (EXIT / PUSHELOTT EXIT n)
    --max-perc N  felső korlát (alap 120); --varakozas MP  a kérdezés köze másodpercben (sor: 30, log: 60)

Kilépési kód: a feladaté, ha a log `EXIT <n>` sorából kiolvasható (a gépsor a kilépési kódot nem tárolja: jegy-módban 0, ha a jegy
eltűnt); 3: nincs ilyen jegy; 124: a --max-perc letelt; 2: hibás hívás vagy a VPS nem elérhető.
A VPS-hívás: `ssh -o ConnectTimeout=20 -o BatchMode=yes biblialex-vps`, hívásonként legfeljebb 20 mp.
"""

import argparse
import os
import re
import subprocess
import sys
import time

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)

VPS_GAZDA = 'biblialex-vps'
SSH_IDO = 20
ZARO = re.compile(r'\bEXIT\b[\s:=]*(-?\d+)?')
OSSZESITO = re.compile(r'HIBA|RENDBEN')


class Elerhetetlen(Exception):
    pass


def vps_fut(parancs, ido=SSH_IDO):
    """Egy parancs a VPS-en, legfeljebb `ido` mp-ig; a stdout-ot adja."""
    try:
        p = subprocess.run(['ssh', '-o', 'ConnectTimeout=%d' % ido, '-o', 'BatchMode=yes', VPS_GAZDA, 'timeout %d %s' % (ido, parancs)],
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=ido + 5)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise Elerhetetlen(str(e))
    if p.returncode == 255:
        hiba = (p.stderr or '').strip().splitlines()
        raise Elerhetetlen(hiba[-1] if hiba else 'ssh hiba')
    return p.stdout


def sor_sorai(vps=False, vps_repo='~/Bible-Study'):
    """A gépsor jegyeinek leíró sorai (a `gepsor.py allapot` sorai a fejléc nélkül)."""
    if vps:
        kimenet = vps_fut('cd %s && (python3 eszkozok/gepsor.py allapot || python eszkozok/gepsor.py allapot)' % vps_repo)
        return [s for s in kimenet.splitlines() if re.search(r'\bpid \d+,', s)]
    import gepsor
    return ['%s %s' % (('fut' if el else 'HALOTT'), gepsor._jegy_leiras(adat)) for _n, adat, el, _ok in gepsor.allapot()]


def log_sorai(ut, vps=False, sorok=200):
    """A logfájl utolsó `sorok` sora; hiányzó fájl: []."""
    if vps:
        return vps_fut('tail -n %d %s' % (sorok, ut)).splitlines()
    try:
        with open(ut, encoding='utf-8', errors='replace') as f:
            return f.read().splitlines()[-sorok:]
    except OSError:
        return []


def zaro_kod(sorok):
    """Ha az utolsó nem üres sor záró (EXIT / PUSHELOTT EXIT n): a kód (szám nélkül 0); különben None."""
    for s in reversed(sorok):
        if s.strip():
            m = ZARO.search(s)
            if not m:
                return None
            return int(m.group(1)) if m.group(1) is not None else 0
    return None


def osszesito(sorok, legfeljebb=15):
    return [s.strip() for s in sorok if OSSZESITO.search(s)][-legfeljebb:]


def egyezik(sorok, leiras=None, azonosito=None):
    return [s for s in sorok if (not leiras or leiras in s) and (not azonosito or ('pid %s,' % azonosito) in s)]


def var_log(ut, vps, max_mp, koz, sorok_fn=None, alvas=time.sleep, ora=time.monotonic):
    sorok_fn = sorok_fn or (lambda: log_sorai(ut, vps))
    kezdet = ora()
    while True:
        sorok = sorok_fn()
        kod = zaro_kod(sorok)
        if kod is not None:
            return kod, sorok
        if ora() - kezdet >= max_mp:
            return 124, sorok
        alvas(koz)


def var_jegy(leiras, azonosito, vps, max_mp, koz, vps_repo='~/Bible-Study', sorok_fn=None, alvas=time.sleep, ora=time.monotonic):
    sorok_fn = sorok_fn or (lambda: sor_sorai(vps, vps_repo))
    kezdet = ora()
    latta = False
    while True:
        talalat = egyezik(sorok_fn(), leiras, azonosito)
        if talalat:
            latta = True
        elif latta:
            return 0
        else:
            return 3
        if ora() - kezdet >= max_mp:
            return 124
        alvas(koz)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Megvárja egy gépsor-feladat vagy egy logfájl végét.')
    ap.add_argument('--leiras', help='a gépsor-jegy leírásának részlete')
    ap.add_argument('--azonosito', help='a gépsor-jegy pid-je')
    ap.add_argument('--log', help='kimeneti logfájl útvonala; a vég: az utolsó sorban EXIT / PUSHELOTT EXIT <n>')
    ap.add_argument('--vps', action='store_true', help='a VPS-en kérdez (ssh biblialex-vps)')
    ap.add_argument('--vps-repo', default='~/Bible-Study', help='a repó útvonala a VPS-en (jegy-módhoz)')
    ap.add_argument('--max-perc', type=float, default=120.0)
    ap.add_argument('--varakozas', type=float, default=None, help='a kérdezés köze mp-ben')
    a = ap.parse_args(argv)
    if not (a.log or a.leiras or a.azonosito):
        print('HIBA: --log, --leiras vagy --azonosito kell', file=sys.stderr)
        return 2
    max_mp = a.max_perc * 60
    try:
        if a.log:
            kod, sorok = var_log(a.log, a.vps, max_mp, a.varakozas or 60.0)
            print('A log vége: %s (EXIT %s)' % (a.log, 'időtúllépés' if kod == 124 else kod))
            for s in osszesito(sorok):
                print(s)
            return kod
        kod = var_jegy(a.leiras, a.azonosito, a.vps, max_mp, a.varakozas or 30.0, a.vps_repo)
    except Elerhetetlen as e:
        print('VPS: nem elérhető (%s)' % e, file=sys.stderr)
        return 2
    print({0: 'A gépsor-jegy eltűnt (a feladat véget ért; a gépsor a kilépési kódot nem tárolja).',
           3: 'Nincs ilyen jegy a sorban (már lezárult, vagy nem létezett).',
           124: 'Időtúllépés: a jegy még a sorban van.'}[kod])
    return kod


if __name__ == '__main__':
    sys.exit(main())
