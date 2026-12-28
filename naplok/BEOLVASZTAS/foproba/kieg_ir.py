#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kieg_ir.py — a naplón kívüli, szándékos táblaváltozás kiegészítő naplója a minőségőrnek (F241-KI23.26).

    python …/foproba/kieg_ir.py --lanc LÁNC --alap COMMIT --tabla ÚT [--tabla ÚT …] [--fejlec ÚT] [--elveszett ATVALTAS_TSV] --indok „…”

Kimenet: naplok/BEOLVASZTAS/<LÁNC>/kieg.tsv (`fajl`, `kulcs`, `iro`, `indok`, `elveszett_vers`). Csak a megnevezett táblák azon
megváltozott kulcsai kapnak sort, amelyeket az alap óta írt lánc-napló nem fed. A megnevezett táblán kívüli, fedetlen változás
név szerint megállít. `--elveszett`: az átváltás tételes táblája (`strong`, `karoli_regi`); az elveszett igazolt hivatkozás csak
akkor kap okot, ha pontosan ennek a sora, különben megáll. A kulcsképzés a minőségőré; a mércét nem írja felül: hogy a változás
jogos-e, azt a lépés saját ellenőrzője méri (atvaltas_ellenoriz.py, jeloles_ellenoriz.py)."""
import argparse
import collections
import contextlib
import io
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
GY = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(GY, 'eszkozok', 'minoseg'))
import minoseg as M  # noqa: E402


def main():
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--lanc', required=True)
    p.add_argument('--alap', required=True)
    p.add_argument('--tabla', action='append', default=[])
    p.add_argument('--fejlec', action='append', default=[])
    p.add_argument('--elveszett')
    p.add_argument('--indok', required=True)
    p.add_argument('--iro', default='claude-opus-5-6')
    a = p.parse_args()
    ref = M.git(GY, 'rev-parse', '--verify', a.alap + '^{commit}').decode().strip()
    cel = os.path.join(GY, M.NAPLO_DIR, a.lanc, 'kieg.tsv')
    if os.path.exists(cel):
        sys.exit('HIBA: már létezik: ' + cel)
    with contextlib.redirect_stdout(io.StringIO()):
        nsorok = M.naplo_olvas(GY, [M.NAPLO_DIR], ref)
        nk = M.naplo_kulcsok(nsorok)
        for ut in a.fejlec:
            nk[ut].add('#fejlec')
        _h, valtozasok, _n = M.bajt_ellenoriz(GY, ref, nk)
    ki, idegen = [(ut, '#fejlec', '') for ut in a.fejlec], collections.Counter()
    for ut, valt in sorted(valtozasok.items()):
        for kulcs, _r, _u in valt:
            if M.fedett(ut, kulcs, nk.get(ut, set())):
                continue
            if ut in a.tabla:
                ki.append((ut, kulcs, ''))
            else:
                idegen[ut] += 1
    if idegen:
        sys.exit('HIBA: naplón kívüli változás nem megnevezett táblában: %s' % dict(idegen))
    if a.elveszett:
        with open(os.path.join(GY, a.elveszett), encoding='utf-8') as f:
            s = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
        van = {(x[s[0].index('strong')], x[s[0].index('karoli_regi')]) for x in s[1:]}
        for szotar, (regi, uj) in M.igazolt_meres(GY, ref).items():
            okolt = collections.Counter((r['kulcs'].split('|')[0], r['elveszett_vers']) for r in nsorok if r.get('elveszett_vers'))
            for (strong, vers), n in sorted(((regi - uj) - okolt).items()):
                if (strong, vers) not in van:
                    sys.exit('HIBA: elveszett igazolt hivatkozás, amely nem az átváltás sora: %s %s %s' % (szotar, strong, vers))
                ki += [(M.VT[szotar][0], strong, vers)] * n
    if not ki:
        sys.exit('HIBA: nincs naplón kívüli változás; a kiegészítő napló nem kell')
    os.makedirs(os.path.dirname(cel), exist_ok=True)
    with open(cel, 'w', encoding='utf-8', newline='\n') as f:
        f.write('fajl\tkulcs\tiro\tindok\telveszett_vers\n')
        f.write(''.join('\t'.join((ut, k, a.iro, a.indok, v)) + '\n' for ut, k, v in ki))
    print('%s/kieg.tsv: %d sor: %s; elveszett igazolt hivatkozás: %d' % (
        a.lanc, len(ki), dict(collections.Counter(x[0] for x in ki)), sum(bool(x[2]) for x in ki)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
