#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
F241_Z16_csere.py -- a Z16 javítókör sablon- és névtábla-cseréinek egyetlen helye (munkaeszköz, nem a generátor része).

Bemenet: `naplok/F241_Z16_cserek.txt` (soronként ` ¦ `-vel elválasztva: tetel, tabla, kulcs, uj, parameterek, hol, és
opcionálisan a meglévő sablonsor `dontes` mezője, ha a szerkesztő már döntött róla; `#` kezdetű sor megjegyzés); a `tabla` értéke
`sablon` (adat/lapgen_sablonok.tsv, kulcs = kulcs) vagy `nev` (adat/olvasoi_nevtabla.tsv, kulcs = `tipus|kulcs`).
Új sablonsornál (a kulcs még nincs a táblában) a `parameterek` és a `hol` mező szakasza kötelező.
Új névtábla-sornál (a `tipus|kulcs` még nincs a táblában) a `hol` mező kötelező.
A változott sor `eredet=uj`, a sablonsoré `dontes=var` lesz. Írás előtt a többi sort az eredetivel összeveti,
és eltérésnél megáll (CLAUDE.md „TSV-olvasás”). A régi és az új szöveg a `naplok/F241_Z16_mondatok.tsv`-be kerül.

Használat: python naplok/F241_Z16_csere.py [--ir]
"""

import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SABLON = os.path.join(GYOKER, 'adat', 'lapgen_sablonok.tsv')
NEV = os.path.join(GYOKER, 'adat', 'olvasoi_nevtabla.tsv')
CSEREK = os.path.join(GYOKER, 'naplok', 'F241_Z16_cserek.txt')
NAPLO = os.path.join(GYOKER, 'naplok', 'F241_Z16_mondatok.tsv')
REGI_REF = 'origin/main'


def sorok(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        return f.read().split('\n')


def regi_szoveg(rel, kulcs_fn):
    """A main-beli (eredeti) érték kulcsonként, hogy a napló a valódi régi szöveget mutassa."""
    import subprocess
    try:
        ki = subprocess.run(['git', '-C', GYOKER, 'show', f'{REGI_REF}:{rel}'], capture_output=True, check=True)
    except subprocess.CalledProcessError:
        return {}
    eredm = {}
    for s in ki.stdout.decode('utf-8').split('\n'):
        if not s or s.startswith('#'):
            continue
        m = s.split('\t')
        k, v = kulcs_fn(m)
        if k is not None:
            eredm[k] = v
    return eredm


def main():
    ir = '--ir' in sys.argv
    cserek = []
    for s in sorok(CSEREK):
        if not s.strip() or s.startswith('#'):
            continue
        m = [x.strip() for x in s.split(' ¦ ')]
        if len(m) not in (6, 7):
            sys.exit(f'HIBA: rossz oszlopszám a cseretáblában: {s[:80]}')
        cserek.append(m + [''] * (7 - len(m)))
    regi_s = regi_szoveg('adat/lapgen_sablonok.tsv', lambda m: (m[0], m[1]) if len(m) >= 2 and m[0] != 'kulcs' else (None, None))
    regi_n = regi_szoveg('adat/olvasoi_nevtabla.tsv',
                         lambda m: (f'{m[0]}|{m[1]}', m[2]) if len(m) >= 3 and m[0] != 'tipus' else (None, None))
    s_sorok, n_sorok = sorok(SABLON), sorok(NEV)
    s_idx = {s.split('\t')[0]: i for i, s in enumerate(s_sorok) if s and not s.startswith('#')}
    n_idx = {'|'.join(s.split('\t')[:2]): i for i, s in enumerate(n_sorok) if s and not s.startswith('#')}
    s_uj, n_uj = list(s_sorok), list(n_sorok)
    naplo = ['tetel\ttabla\tkulcs\tregi\tuj\thol']
    for tetel, tabla, kulcs, uj, param, hol, dontes in cserek:
        if tabla == 'sablon':
            if kulcs in s_idx:
                m = s_uj[s_idx[kulcs]].split('\t')
                m[1] = uj
                if param:
                    m[2] = param
                m[4], m[5] = 'uj', dontes or 'var'
                s_uj[s_idx[kulcs]] = '\t'.join(m)
            else:
                if not param or not hol:
                    sys.exit(f'HIBA: új sablonkulcs ({kulcs}) paraméter vagy szakasz nélkül')
                szakasz = hol.split(' ')[0]
                sor = '\t'.join([kulcs, uj, param, szakasz, 'uj', 'var'])
                ures = len(s_uj) - 1 if s_uj[-1] == '' else len(s_uj)
                s_uj.insert(ures, sor)
                s_idx = {s.split('\t')[0]: i for i, s in enumerate(s_uj) if s and not s.startswith('#')}
            naplo.append('\t'.join([tetel, tabla, kulcs, regi_s.get(kulcs, '(új kulcs)'), uj, hol]))
        elif tabla == 'nev':
            if kulcs not in n_idx:
                if not hol:
                    sys.exit(f'HIBA: új névtábla-kulcs ({kulcs}) a hely nélkül')
                tipus, _, nkulcs = kulcs.partition('|')
                ures = len(n_uj) - 1 if n_uj[-1] == '' else len(n_uj)
                n_uj.insert(ures, '\t'.join([tipus, nkulcs, uj, 'uj']))
                n_idx = {'|'.join(s.split('\t')[:2]): i for i, s in enumerate(n_uj) if s and not s.startswith('#')}
            m = n_uj[n_idx[kulcs]].split('\t')
            m[2] = uj
            m[3] = 'uj'
            n_uj[n_idx[kulcs]] = '\t'.join(m)
            naplo.append('\t'.join([tetel, tabla, kulcs, regi_n.get(kulcs, ''), uj, hol]))
        else:
            sys.exit(f'HIBA: ismeretlen tábla: {tabla}')
    # Összevetés: csak a cserélt sorok változhattak (az új kulcsok sora hozzáadás).
    erintett_s = {c[2] for c in cserek if c[1] == 'sablon'}
    for s in s_sorok:
        if s and not s.startswith('#') and s.split('\t')[0] not in erintett_s and s not in s_uj:
            sys.exit(f'HIBA: nem érintett sablonsor változott: {s[:80]}')
    erintett_n = {c[2] for c in cserek if c[1] == 'nev'}
    for s in n_sorok:
        if s and not s.startswith('#') and '|'.join(s.split('\t')[:2]) not in erintett_n and s not in n_uj:
            sys.exit(f'HIBA: nem érintett névtáblasor változott: {s[:80]}')
    print(f'{len(cserek)} csere ({len(erintett_s)} sablon, {len(erintett_n)} név)')
    if ir:
        with open(SABLON, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(s_uj))
        with open(NEV, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(n_uj))
        with open(NAPLO, 'w', encoding='utf-8', newline='') as f:
            f.write('\n'.join(naplo) + '\n')
        print('megírva')


if __name__ == '__main__':
    main()
