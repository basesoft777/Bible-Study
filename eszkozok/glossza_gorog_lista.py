#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""N177 — a görög (TBESG) rövid jelentések teljes-tábla listája a `glossza_api_koteg.py` láncához.

A lánc bemenete a #121 `lista` kimenete (lexikonlap-alapú). Ez a szkript ugyanazt a TSV-alakot állítja elő a teljes táblára:
minden olyan görög Strongra, amelyet a fogyasztók (szókártya, `sqlite_epit.py` → `glossza_gorog_hu`, a kötet görög ága)
olvasnak (`konkordancia/Strong_szotar.tsv` `G####` sora), és amelynek a TBESG-ben van rövid jelentése, de az
`adat/forditasok.tsv`-ben nincs nem-elavult `TBESG | <Strong> | <Strong> | rovid | glosszak_hu` sora.

  --ki F             a lista-TSV (a #121 FEJLEC-e, allapot=hianyzik); a repón kívülre írandó
  --minta N [--mag M]  csak N sor, determinisztikus véletlen mintával (próbafutás)
  --kizar F          a Strongok (soronként egy), amelyeket kihagy (pl. a próba már lefordított sorai)

A forrásszöveg a `glossza_lexikon_forditas.forras_szoveg` feloldójából jön (egy feloldó, nem másolat). Olvasás split('\\t')-bel.
"""
import argparse
import os
import random
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
if ITT not in sys.path:
    sys.path.insert(0, ITT)

import glossza_lexikon_forditas as GLF  # noqa: E402

G_STRONG = re.compile(r'^G\d{4}$')


def fogyaszto_strongok():
    """A `Strong_szotar.tsv` négyjegyű görög Strongjai (a fogyasztók sora; az összetett `G####+G####` és az ötjegyű kiesik)."""
    ut = os.path.join(GLF.KONKORDANCIA, 'Strong_szotar.tsv')
    ki = []
    with open(ut, encoding='utf-8') as f:
        next(f)
        for l in f:
            s = l.split('\t', 1)[0]
            if G_STRONG.match(s):
                ki.append(s)
    return ki


def meglevo_rovid():
    """A forditasok.tsv nem-elavult TBESG rövid glosszák Strongjai."""
    ki = set()
    for r in GLF.tsv_sorok(GLF.FORDITASOK):
        if (r.get('szotar') == 'TBESG' and r.get('jelentes_szam') == 'rovid' and r.get('mezo') == 'glosszak_hu'
                and r.get('allapot') != 'elavult' and r.get('forditas_hu')):
            ki.add(r['strong'])
    return ki


def lista_sorok(kizar=()):
    van = meglevo_rovid()
    cache = {}
    ki, nincs_forras = [], []
    for s in fogyaszto_strongok():
        if s in van or s in kizar:
            continue
        kulcs = {'szotar': 'TBESG', 'strong': s, 'entry_id': s, 'jelentes_szam': 'rovid', 'mezo': 'glosszak_hu'}
        forras = GLF.forras_szoveg(kulcs, cache=cache)
        if not forras:
            nincs_forras.append(s)
            continue
        ki.append((kulcs, forras))
    return ki, nincs_forras, len(van)


def main(argv=None):
    p = argparse.ArgumentParser(description='N177 teljes-tábla lista a glossza-lánchoz')
    p.add_argument('--ki', required=True)
    p.add_argument('--minta', type=int)
    p.add_argument('--mag', type=int, default=177)
    p.add_argument('--kizar')
    a = p.parse_args(argv)
    if os.path.abspath(a.ki).startswith(os.path.dirname(ITT)):
        raise SystemExit('a --ki a repón kívüli könyvtárba írjon')
    kizar = set()
    if a.kizar:
        with open(a.kizar, encoding='utf-8') as f:
            kizar = {l.strip() for l in f if l.strip()}
    sorok, nincs, van = lista_sorok(kizar)
    if a.minta:
        sorok = random.Random(a.mag).sample(sorok, min(a.minta, len(sorok)))
        sorok.sort(key=lambda x: x[0]['strong'])
    with open(a.ki, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(GLF.FEJLEC) + '\n')
        for k, forras in sorok:
            sor = [k['szotar'], k['strong'], k['entry_id'], k['jelentes_szam'], k['mezo'], GLF.sha1(forras), str(len(forras)),
                   'hianyzik', forras.replace('\t', ' ')]
            f.write('\t'.join(sor) + '\n')
    print('lista: %d sor (már van magyar: %d; forrás nélkül: %d; kizárt: %d) -> %s' % (len(sorok), van, len(nincs), len(kizar), a.ki))
    if nincs:
        print('  forrás nélküli Strongok: %s' % ', '.join(nincs[:20]))
    return 0


if __name__ == '__main__':
    sys.exit(main())
