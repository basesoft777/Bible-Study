#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: a beadandó LSJ-cellák minden görög–görög kötőjeles alakja a Perseus-LSJ címszavai ellen.

    python naplok/BEOLVASZTAS/tobbi/lsj_kotojel.py --perseus MAPPA [--ellenoriz]

Az alak kötőjel, ékezet és hosszúságjel nélkül, kisbetűvel (ς, ϲ = σ) vagy a `main` szócikkek címszava (`cimszo`, az első
egyező szócikk azonosítójával), vagy a `lsj_kotojel_kivetel.tsv` kézzel átnézett sora (`atnezett`). Ami egyik sem
(`ismeretlen`), és a fölösleges kivétel is: 1-es kód, névvel. `--ellenoriz`: nem ír, a tárolt `lsj_kotojel.tsv`-vel vet
össze. TSV-olvasás split('\t'), írás '\t'.join.
"""
import argparse
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
sys.path[:0] = [ITT, os.path.join(GY, 'eszkozok')]
import lsj_forras_javit as J  # noqa: E402

LISTA, KIVETEL = 'lsj_kotojel.tsv', 'lsj_kotojel_kivetel.tsv'
_GO = '[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f]'
ALAK = re.compile(r'(?<!%s)(?<!-)%s+(?:-%s+)+' % (_GO, _GO, _GO))


def alap(s):
    """Kötőjel, ékezet és hosszúságjel nélkül, kisbetűvel."""
    return ''.join(c for c in unicodedata.normalize('NFD', s) if c.isalnum()).lower().replace('ς', 'σ').replace('ϲ', 'σ')


def tsv(nev):
    with open(os.path.join(ITT, nev), encoding='utf-8-sig') as f:
        s = [x.rstrip('\r') for x in f.read().split('\n') if x.strip() and not x.startswith('#')]
    fej = s[0].split('\t')
    return [dict(zip(fej, x.split('\t'))) for x in s[1:]]


def beadando_alakok():
    """{(strong, alak)} a `lsj_csere_irhato.tsv` új celláiból."""
    return {(r['kulcs'].partition('=')[2], m) for r in tsv('lsj_csere_irhato.tsv') for m in ALAK.findall(r['uj'])}


def kivetelek():
    return {(r['strong'], r['alak']): r for r in tsv(KIVETEL)}


def sorok(alakok, cimszavak, kivetel):
    """-> (a lista sorai, hibák). `cimszavak`: {alap-alak: azonosító}."""
    ki, hiba = [], []
    for s, a in sorted(alakok):
        k = alap(a.replace('-', ''))
        if k in cimszavak:
            ki.append((s, a, 'cimszo', cimszavak[k], ''))
            if (s, a) in kivetel:
                hiba.append('fölösleges kivétel (címszó): %s %s' % (s, a))
        elif (s, a) in kivetel and kivetel[(s, a)]['indok'].strip():
            ki.append((s, a, 'atnezett', '', kivetel[(s, a)]['indok']))
        else:
            ki.append((s, a, 'ismeretlen', '', ''))
            hiba.append('ismeretlen, nem átnézett alak: %s %s' % (s, a))
    hiba += ['fölösleges kivétel (nincs ilyen alak): %s %s' % k for k in sorted(set(kivetel) - set(alakok))]
    return ki, hiba


def szoveg(ki):
    return ''.join('\t'.join(x) + '\n' for x in [('strong', 'alak', 'eredmeny', 'azonosito', 'indok')] + ki)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--perseus', required=True)
    ap.add_argument('--ellenoriz', action='store_true')
    a = ap.parse_args(argv)
    cimszavak = {}
    for e in J.perseus_beolvas(a.perseus):
        cimszavak.setdefault(alap(e['key_uni']), e['file'].replace('grc.lsj.perseus-', '').replace('.xml', '') + '#' + e['id'])
    ki, hiba = sorok(beadando_alakok(), cimszavak, kivetelek())
    uj = '# GENERÁLT: naplok/BEOLVASZTAS/tobbi/lsj_kotojel.py | scope=lsj_csere_irhato.tsv kötőjeles alakjai | forras=PerseusDL/lexica@%s | ts=2026-12-25\n' % J.PERSEUS_COMMIT + szoveg(ki)
    ut = os.path.join(ITT, LISTA)
    if a.ellenoriz:
        with open(ut, encoding='utf-8') as f:
            if f.read() != uj:
                hiba.append('%s eltér a mai számítástól' % LISTA)
    else:
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(uj)
    print('kötőjeles alak: %d (címszó %d, átnézett %d, ismeretlen %d)' % (
        len(ki), sum(1 for x in ki if x[2] == 'cimszo'), sum(1 for x in ki if x[2] == 'atnezett'),
        sum(1 for x in ki if x[2] == 'ismeretlen')))
    for h in hiba:
        print('HIBA: %s' % h)
    return 1 if hiba else 0


if __name__ == '__main__':
    sys.exit(main())
