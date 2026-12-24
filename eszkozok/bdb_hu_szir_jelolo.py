#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bdb_hu_szir_jelolo.py — F0.81 B: a „szíriai” után kimaradt kiesés-jelölő a magyar BDB-sorokban (L8 maradék, N252).

Az F240.L8 magyar illesztője (`bdb_rokon_kieses.hu_jelol`) a „szíriai” szót földrajzi jelzőnek veszi (NEM_HU_TOLDALEK:
„iai”), ezért a „Syriac […]” magyar párja („szíriai …”) jelölő nélkül maradt (24 sorban kevesebb magyar jelölő, mint angol).

Szabály (szigorú; hiányt nem találgat): egy BDB-sorban a magyar nyelvnév-sorozat (arab / etióp / szír + toldalék, az angolban
szóként álló „Arabic”-féle alakok nélkül) csak akkor kap jelölőt, ha pontosan egyezik az angol pár jelölt-nyelvnév
sorozatával (`bdb_rokon_kieses.en_seq`); ekkor minden nyelvnév után, ahol az angol jelölt és a magyar nem, „ […]” áll;
a forrás saját üres „[]” zárójele érintetlen marad. Ahol a sorozat nem egyezik (a fordító a nyelvnevet is elhagyta), nincs javítás: a sor
a listán marad, a hely a Sefaria-körre vár.
F241-KI23.9: az angol pár a gondozott `adat/bdb_szakaszok.tsv` (a nyers TSV archívum). Az `--ir` ág kivezetve: megáll; a
javítás a közös beolvasztóval megy (eszkozok/beolvaszto/beolvaszt.py).

    python eszkozok/bdb_hu_szir_jelolo.py        # mérés (írás nincs)
I/O: split('\t') (csv modul nélkül).
"""
import argparse
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bdb_konyvketto_javit as KK  # noqa: E402
import bdb_rokon_kieses as R  # noqa: E402

NEV = re.compile(r'(?<![\w^.-])(?:ó-|észak-|új)?(arab|etióp|szír)([a-záéíóöőúüű]*)(?![\w-])', re.I)
NEM_NYELV = ('ic',)          # „Arabic” (angol irodalmi cím a magyar szövegben): nem nyelvnév


def jelol(hu, en_seq):
    """(új magyar szöveg, beszúrás-darab) vagy None, ha a nyelvnév-sorozat nem egyezik az angollal."""
    nevek = [m for m in NEV.finditer(hu) if not m.group(2).lower().startswith(NEM_NYELV)]
    if [m.group(1).lower() for m in nevek] != [ny for ny, _ in en_seq]:
        return None
    ki, p, db = [], 0, 0
    for m, (_ny, jelolt) in zip(nevek, en_seq):
        if jelolt and not re.match(r'\s*\[…\]', hu[m.end():]):
            ki += [hu[p:m.end()], ' ' + R.JELOLO]
            p = m.end()
            db += 1
    ki.append(hu[p:])
    uj = ''.join(ki)
    uj = re.sub(re.escape(R.JELOLO) + r' +([;:.),])', R.JELOLO + r'\1', uj)
    return uj, db


def angol_parok(sorok):
    """A gondozott szövegből: {(strong, `sz<n>` vagy 'teljes'): angol szöveg}; `sorok`: (strong, sorszám, szöveg)."""
    ki, egesz = {}, {}
    for st, n, t in sorok:
        ki[st, 'sz%s' % n] = t
        egesz.setdefault(st, []).append((int(n), t))
    for st, v in egesz.items():
        ki[st, 'teljes'] = ' '.join(t for _n, t in sorted(v))
    return ki


def meres(ford, parok):
    """(a javítható sorok [(strong, szakasz, új szöveg, beszúrás-darab)], a nem egyeztethetők [(strong, szakasz)]).
    `ford`: a forditasok.tsv sorai (fejléccel)."""
    fej = next(s for s in ford if s.startswith('szotar\t')).rstrip('\r').split('\t')
    ix = {n: i for i, n in enumerate(fej)}
    javithato, marad = [], []
    for s in ford:
        if not s.startswith('BDB\t'):
            continue
        p = s.rstrip('\r').split('\t')
        if p[ix['allapot']] == 'elavult':
            continue
        st, j = p[ix['strong']], p[ix['jelentes_szam']]
        if not (j.startswith('sz') or j == 'teljes'):
            continue          # jelentés-szintű sor (2.c, 3 …): az angol párja nem a teljes szócikk, a mérés műterméke
        seq = R.en_seq(parok.get((st, j), ''))
        if sum(1 for _n, jl in seq if jl) <= p[ix['forditas_hu']].count(R.JELOLO):
            continue
        r = jelol(p[ix['forditas_hu']], seq)
        if r is None:
            marad.append((st, j))
        else:
            javithato.append((st, j, r[0], r[1]))
    return javithato, marad


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ir', action='store_true', help='kivezetve: megáll, a javítás helyét megnevezve')
    a = ap.parse_args()
    if a.ir:
        KK.ir_tiltas('bdb_hu_szir_jelolo.py')
    with open(os.path.join(R.GYOKER, 'adat', 'forditasok.tsv'), encoding='utf-8', newline='') as f:
        ford = f.read().split('\n')
    javithato, marad = meres(ford, angol_parok(KK.gondozott_sorok()))
    print('javítható sor: %d (beszúrandó jelölő %d): %s' % (len(javithato), sum(x[3] for x in javithato),
                                                         [x[:2] for x in javithato]))
    print('nincs javítás (a nyelvnév-sorozat nem egyezik): %d %s' % (len(marad), marad))


if __name__ == '__main__':
    main()
