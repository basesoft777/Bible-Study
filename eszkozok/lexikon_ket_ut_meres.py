#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lexikon_ket_ut_meres.py -- B4 (KEZI_FOLTOK felmérés): a lexikonlap kétféle
generálása bájtra egyezik-e.

A nulláról generált lap (a belépési pont: `generalt_nezetek.lexikon_general`, a
kiadott lap kiadás módban) és a helyben frissített lap (ugyanez, a kimeneti könyvtárban már meglévő lappal:
a `--ir` útja) összevetése négy bemenetre: a friss kimenetre, a commitolt lapra,
és a commitolt lap CRLF-es munkapéldányára (a core.autocrlf=true checkout esete),
nyersen és LF-re normalizálva. A PARDES_DATUM a commitolt lap első GENERÁLT
jelölőjének ts= dátuma (mint az E28-ban). A repóba nem ír; minden kimenet
ideiglenes könyvtárba megy.

Az új generátor (átállt motívum) a meglévő fájlt nem olvassa, ott a „helyben” ágnak nincs értelme: csak a
`nulláról == commitolt` mérés fut.

A CI-kapu az E28 (eszkozok/ellenorzes/szabalyok.py, `_e28_helyben_ag`): az csak
a generált nézetek jegyzékének lapjain fut (adat/generalt_nezetek.tsv G01, F217); ez a szkript mind a 9 lapot méri.

Futtatás: python eszkozok/lexikon_ket_ut_meres.py [ID ...]   (ID nélkül: mind)
Régi generátoros lapnál négy generálás (kb. 6 perc), az új generátornál egy.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'eszkozok'))
import general as G  # noqa: E402
import generalt_nezetek as GN  # noqa: E402

TS = re.compile(r'GENERÁLT[^\n]*?\bts=(\d{4}-\d{2}-\d{2})')
CRLF, LF = b'\r\n', b'\n'


def lap_idk():
    return sorted(f[:-len('_TUDOMANYOS.md')] for f in os.listdir(os.path.join(ROOT, 'lexikon'))
                  if f.endswith('_TUDOMANYOS.md'))


def general(mid, datum, kimenet, bemenet=None):
    """A lap bájtjai; `bemenet` megadásakor az már a kimeneti könyvtárban áll (helyben frissítés)."""
    ut = os.path.join(kimenet, 'lexikon', mid + '_TUDOMANYOS.md')
    if bemenet is not None:
        os.makedirs(os.path.dirname(ut))
        with open(ut, 'wb') as f:
            f.write(bemenet)
    kod, uzenet = GN.lexikon_general(mid, kimenet, datum, ROOT)
    if kod:
        raise RuntimeError('%s: a lapgenerátor %d kóddal állt le: %s' % (mid, kod, uzenet.strip()[-400:]))
    with open(ut, 'rb') as f:
        return f.read()


def elso_elteres(a, b):
    a, b = a.decode('utf-8').split('\n'), b.decode('utf-8').split('\n')
    for i in range(max(len(a), len(b))):
        x = a[i] if i < len(a) else None
        y = b[i] if i < len(b) else None
        if x != y:
            return '%d. sor: %r | %r (sorok: %d / %d)' % (i + 1, (x or '')[:90], (y or '')[:90], len(a), len(b))
    return None


def meres(mid):
    """[(címke, eltérés-szöveg vagy None)]."""
    commitolt = subprocess.run(['git', 'show', 'HEAD:lexikon/%s_TUDOMANYOS.md' % mid], cwd=ROOT,
                               capture_output=True, check=True).stdout
    datum = TS.search(commitolt.decode('utf-8')).group(1)
    if G.lexikon_generator(mid, ROOT) == 'uj':
        tmp = tempfile.mkdtemp(prefix='ketut_')
        try:
            friss = general(mid, datum, tmp)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        return datum, [('nulláról == commitolt', elso_elteres(commitolt.replace(CRLF, LF), friss.replace(CRLF, LF)))]
    tk = [tempfile.mkdtemp(prefix='ketut_') for _ in range(4)]
    try:
        friss = general(mid, datum, tk[0])
        helyben_friss = general(mid, datum, tk[1], friss)
        helyben_comm = general(mid, datum, tk[2], commitolt)
        helyben_crlf = general(mid, datum, tk[3], commitolt.replace(CRLF, LF).replace(LF, CRLF))
    finally:
        for t in tk:
            shutil.rmtree(t, ignore_errors=True)
    return datum, [
        ('nulláról == commitolt', elso_elteres(commitolt, friss)),
        ('helyben(nulláról) == nulláról', elso_elteres(friss, helyben_friss)),
        ('helyben(commitolt) == nulláról', elso_elteres(friss, helyben_comm)),
        ('helyben(CRLF) == nulláról', elso_elteres(friss, helyben_crlf)),
    ]


def main(argv):
    hibas = 0
    for mid in argv or lap_idk():
        datum, sorok = meres(mid)
        uj = G.lexikon_generator(mid, ROOT) == 'uj'
        print('%s (PARDES_DATUM=%s, %s mód%s)' % (mid, datum, 'kiadás' if GN.kiadott(mid, ROOT) else 'munka',
                                                 ', új generátor: helyben-ág nem értelmezett' if uj else ''))
        for cimke, el in sorok:
            print('  %-32s %s' % (cimke, 'IGEN' if el is None else 'NEM — ' + el))
            # a nulláról == commitolt csak a migrált nézeten elvárás (E28); a két út egyezése mindenhol
            # az új generátornál ez az egyetlen mérés, ezért ott az eltérés hiba
            if el is not None and (uj or not cimke.startswith('nulláról')):
                hibas += 1
        sys.stdout.flush()
    print('eltérés: %d' % hibas)
    return 1 if hibas else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
