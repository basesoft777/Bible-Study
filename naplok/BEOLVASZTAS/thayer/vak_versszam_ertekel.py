#!/usr/bin/env python
"""241 KI23.4: a versszám-lista kétféle ítéletének összevetése (adattáblát nem ír).

  python naplok/BEOLVASZTAS/thayer/vak_versszam_ertekel.py [--ellenoriz]

Bemenet: `vak/versszam_kulcs.tsv` (gépi válasz), `vak/versszam_valasz_1..3.tsv` (három vak olvasó), `vak/versszam_elso98.tsv`
(a 98 kétes sor első ítélete), és a Tervező név szerint megítélt sorai (`TERVEZO`). Kimenet: `vak/versszam_itelet.tsv`; ezt
olvassa az `osz_szamozas.py`. Szabály: egyező ítélet érvényes; eltérőnél a sor `nyitott`, a mai link nem változik. A
könyvszabály és az „egyetlen jelölt” gépi válasza önmagában nem ítélet a váltás mellett: csak az egyező vak olvasat teszi írhatóvá.
"""
import collections
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
VAK = os.path.join(ITT, 'vak')
KI = os.path.join(VAK, 'versszam_itelet.tsv')
# naplok/THAYER_143_VERSSZAM_tervezo.md 1. szakasz: a gépi választ felülbíráló ítéletek
TERVEZO = {'G3772:189': ('marad', 'Dán 4:23'), 'G2428:1': ('atvaltas', 'Jób 41:3'), 'G0194:2': ('atvaltas', 'Jer 25:15'),
           'G2372:20': ('atvaltas', 'Jer 25:15'), 'G5578:19': ('atvaltas', 'Jer 27:9'), 'G2250:224': ('marad', 'Sof 1:18')}
GEPI = {'atvaltas': 'atvaltas', 'valtozatlan': 'marad'}
FEJ = ['sorkulcs', 'csoport', 'thayer_szam', 'elso_olvaso', 'elso_itelet', 'elso_vers', 'vak_itelet', 'vak_vers', 'vak_biztossag',
       'vegso', 'vegso_vers', 'vak_tanu', 'vak_indok']


def tabla(nev):
    with open(os.path.join(VAK, nev), encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    return [dict(zip(s[0], r + [''] * (len(s[0]) - len(r)))) for r in s[1:]]


def itelet():
    vak = {}
    for i in (1, 2, 3):
        for r in tabla('versszam_valasz_%d.tsv' % i):
            assert r['sorszam'] not in vak, r['sorszam']
            vak[r['sorszam']] = r
    elso = {r['sorszam']: (r['itelet'], r['karoli_vers']) for r in tabla('versszam_elso98.tsv')}
    kulcs = tabla('versszam_kulcs.tsv')
    assert set(vak) == {k['sorszam'] for k in kulcs}
    assert set(TERVEZO) <= {k['sorkulcs'] for k in kulcs}
    ki = []
    for k in kulcs:
        v = vak[k['sorszam']]
        if k['sorkulcs'] in TERVEZO:
            ki_, a = 'tervezo', TERVEZO[k['sorkulcs']]
        elif k['sorszam'] in elso:
            ki_, a = 'gazda', elso[k['sorszam']]
        else:
            ki_, a = 'gep', (GEPI[k['gepi_teendo']], k['gepi_uj'])
        b = (v['itelet'], v['karoli_vers'])
        egyezik = a == b and a[0] != 'nem_eldontheto'
        ki.append([k['sorkulcs'], k['csoport'], k['thayer_szam'], ki_, a[0], a[1], b[0], b[1], v['biztossag'],
                   a[0] if egyezik else 'nyitott', a[1] if egyezik else '', v['tanu'], v['indok']])
    return ki


def main():
    ki = itelet()
    t = '\n'.join(['# GENERÁLT: naplok/BEOLVASZTAS/thayer/vak_versszam_ertekel.py — kézzel nem szerkesztendő', '\t'.join(FEJ)]
                  + ['\t'.join(x) for x in ki]) + '\n'
    for (cs, veg), n in sorted(collections.Counter((x[1], x[9]) for x in ki).items()):
        print('%-26s %-12s %d' % (cs, veg, n))
    print('osszesen', dict(collections.Counter(x[9] for x in ki)))
    if '--ellenoriz' in sys.argv:
        with open(KI, encoding='utf-8', newline='') as f:
            jo = f.read() == t
        print('egyezik' if jo else 'ELTÉR')
        return int(not jo)
    with open(KI, 'w', encoding='utf-8', newline='') as f:
        f.write(t)
    return 0


if __name__ == '__main__':
    sys.exit(main())
