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
A `forras_hash` nem változik (az angol forrás ugyanaz), csak a `forditas_hu`.

    python eszkozok/bdb_hu_szir_jelolo.py        # száraz
    python eszkozok/bdb_hu_szir_jelolo.py --ir   # adat/forditasok.tsv + bdb_szakasz_hu.tsv újragenerálás
I/O: split('\t') / '\t'.join (csv modul nélkül); írás előtt sor-összevetés.
"""
import argparse
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bdb_jelolt'))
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


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    import szakasz_bemenet as sb
    tsv = {s.split('\t')[0]: s.split('\t')[2] for s in R.tsv_sorok()[1:] if s}
    fsor = R.ford_sorok()
    fej = next(s for s in fsor if s.startswith('szotar\t')).split('\t')
    ix = {n: i for i, n in enumerate(fej)}
    szak, valt, marad, db_ossz = {}, 0, [], 0
    uj_sorok = list(fsor)
    for i, s in enumerate(fsor):
        if not s.startswith('BDB\t'):
            continue
        p = s.split('\t')
        if p[ix['allapot']] == 'elavult':
            continue
        st, j = p[ix['strong']], p[ix['jelentes_szam']]
        if not (j.startswith('sz') or j == 'teljes'):
            continue          # jelentés-szintű sor (2.c, 3 …): az angol párja nem a teljes szócikk, a mérés műterméke
        if j.startswith('sz'):
            if st not in szak:
                szak[st] = {'sz%d' % x['sorszam']: x['szoveg'] for x in (sb.szakaszok(st) or [])}
            en = szak[st].get(j, '')
        else:
            en = tsv.get(st, '')
        seq = R.en_seq(en)
        if sum(1 for _n, jl in seq if jl) <= p[ix['forditas_hu']].count(R.JELOLO):
            continue
        r = jelol(p[ix['forditas_hu']], seq)
        if r is None:
            marad.append((st, j))
            continue
        p[ix['forditas_hu']] = r[0]
        uj_sorok[i] = '\t'.join(p)
        valt += 1
        db_ossz += r[1]
    print('javított sor: %d (beszúrt jelölő %d); nincs javítás (a nyelvnév-sorozat nem egyezik): %d %s' % (valt, db_ossz, len(marad), marad))
    if not a.ir:
        return
    if len(uj_sorok) != len(fsor) or any(x != y and x.split('\t')[:5] != y.split('\t')[:5] for x, y in zip(fsor, uj_sorok)):
        sys.exit('kulcs- vagy sorszám-eltérés; nem írom')
    with open(R.FORD, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(uj_sorok))
    r = subprocess.run([sys.executable, os.path.join(R.GYOKER, 'eszkozok', 'bdb_jelolt', 'hu_illeszt.py'), '--ts', R.HU_ILLESZT_TS],
                       cwd=R.GYOKER, capture_output=True, text=True, encoding='utf-8')
    if r.returncode:
        sys.exit('hu_illeszt hiba:\n%s' % r.stderr[-2000:])


if __name__ == '__main__':
    main()
