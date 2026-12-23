#!/usr/bin/env python
"""241 KI23.4: a versszám-lista kétféle ítéletének összevetése (adattáblát nem ír).

  python naplok/BEOLVASZTAS/thayer/vak_versszam_ertekel.py [--ellenoriz]

Bemenet: `vak/versszam_kulcs.tsv` (gépi válasz), `vak/versszam_valasz_1..3.tsv` (három vak olvasó), `vak/versszam_elso98.tsv`
(a 98 kétes sor első ítélete), a Tervező név szerint megítélt sorai (`TERVEZO`), és a második vak kör (`vak_versszam2.py`):
`versszam2_valasz_zs1..3` (a szóegyezéses zsoltársorok), `_ny` és `_e2` (az eltérő sorok második vak olvasója). Kimenet:
`vak/versszam_itelet.tsv`; ezt olvassa az `osz_szamozas.py`. Szabály: egyező ítélet érvényes; ahol a gép és a vak olvasó eltér,
a két vak olvasó egyező ítélete érvényes (kapitányi döntés, 2026-12-23); különben a sor `nyitott`, a mai link nem változik. A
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
sys.path.insert(0, ITT)
import vak_versszam2 as V2  # noqa: E402

VAK = os.path.join(ITT, 'vak')
KI = os.path.join(VAK, 'versszam_itelet.tsv')
# naplok/THAYER_143_VERSSZAM_tervezo.md 1. szakasz: a gépi választ felülbíráló ítéletek
TERVEZO = {'G3772:189': ('marad', 'Dán 4:23'), 'G2428:1': ('atvaltas', 'Jób 41:3'), 'G0194:2': ('atvaltas', 'Jer 25:15'),
           'G2372:20': ('atvaltas', 'Jer 25:15'), 'G5578:19': ('atvaltas', 'Jer 27:9'), 'G2250:224': ('marad', 'Sof 1:18')}
GEPI = {'atvaltas': 'atvaltas', 'valtozatlan': 'marad'}
FEJ = ['sorkulcs', 'csoport', 'thayer_szam', 'elso_olvaso', 'elso_itelet', 'elso_vers', 'vak_itelet', 'vak_vers', 'vak_biztossag',
       'vegso', 'vegso_vers', 'vak_tanu', 'vak_indok', 'vak2_itelet', 'vak2_vers', 'vak2_biztossag', 'vak2_indok']


def tabla(nev):
    with open(os.path.join(VAK, nev), encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    return [dict(zip(s[0], r + [''] * (len(s[0]) - len(r)))) for r in s[1:]]


def kor2(nevek, kulcsnev):
    """A második kör olvasata: {sorkulcs: (kulcssor, ítélet, vers, biztosság, indok)}; a betű itt lesz vers."""
    val = {}
    for n in nevek:
        v = V2.valasz('versszam2_valasz_%s.tsv' % n)
        assert v is not None and not set(v) & set(val), n
        val.update(v)
    kulcs = tabla('versszam2_kulcs_%s.tsv' % kulcsnev)
    ki = {}
    for k in kulcs:
        a, b, ind = V2.olvasat(kulcs, val)[k['sorkulcs']]
        ki[k['sorkulcs']] = (k,) + ((a, '') if a in V2.EGYEB else ('marad' if a == k['mai'] else 'atvaltas', a)) + (b, ind)
    return ki


def egyezo(b, c):
    """A két vak olvasó ugyanazt ítéli: ugyanaz a vers, vagy mindkettő szerint nincs megfelelő bibliai vers."""
    return bool(b[1]) and b[1] == c[1] or (b[0], c[0]) in (('nincs_link', 'egyik_sem'), ('egyik_sem', 'egyik_sem'))


def itelet():
    vak = {}
    for i in (1, 2, 3):
        for r in tabla('versszam_valasz_%d.tsv' % i):
            assert r['sorszam'] not in vak, r['sorszam']
            vak[r['sorszam']] = r
    elso = {r['sorszam']: (r['itelet'], r['karoli_vers']) for r in tabla('versszam_elso98.tsv')}
    kulcs = tabla('versszam_kulcs.tsv')
    ny, e2, zs = kor2(['ny'], 'ny'), kor2(['e2'], 'e2'), kor2(['zs1', 'zs2', 'zs3'], 'zs')
    assert not set(zs) & {k['sorkulcs'] for k in kulcs}
    var = set()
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
        c = ny[k['sorkulcs']][1:] if k['sorkulcs'] in ny else ('', '', '', '')
        assert not (c[0] and (egyezik or ki_ != 'gep')), k['sorkulcs']
        if not egyezik and ki_ == 'gep':
            var.add(k['sorkulcs'])
        veg = a if egyezik else b if egyezo(b, c) else ('nyitott', '')
        ki.append([k['sorkulcs'], k['csoport'], k['thayer_szam'], ki_, a[0], a[1], b[0], b[1], v['biztossag'],
                   veg[0], veg[1], v['tanu'], v['indok']] + list(c))
    assert var == set(ny), var ^ set(ny)
    elter = set()
    for sk, (k, it, vers, bizt, ind) in zs.items():
        egyezik = vers == k['gepi_uj']
        if not egyezik:
            elter.add(sk)
        c = ('', '', '', '') if egyezik else e2[sk][1:]
        veg = ('atvaltas', vers) if egyezik else (it, vers) if egyezo((it, vers), c) else ('nyitott', '')
        ki.append([sk, k['csoport'], k['thayer_szam'], 'gep', 'atvaltas', k['gepi_uj'], 'atvaltas' if egyezik else it, vers, bizt,
                   veg[0], veg[1], '', ind] + list(c))
    assert elter == set(e2), elter ^ set(e2)
    return ki


def main():
    ki = itelet()
    t = '\n'.join(['# GENERÁLT: naplok/BEOLVASZTAS/thayer/vak_versszam_ertekel.py — kézzel nem szerkesztendő', '\t'.join(FEJ)]
                  + ['\t'.join(x) for x in ki]) + '\n'
    for (cs, veg), n in sorted(collections.Counter((x[1], x[9]) for x in ki).items()):
        print('%-26s %-12s %d' % (cs, veg, n))
    zs = [x for x in ki if x[1] == 'zsoltar_szoegyezes']
    elt = [x for x in zs if x[5] != x[7]]
    print('szóegyezéses zsoltársor: %d, az első vak olvasó eltér: %d (%.1f%%), ebből más vers: %d' % (
        len(zs), len(elt), 100 * len(elt) / len(zs), sum(x[7] != '' for x in elt)))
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
