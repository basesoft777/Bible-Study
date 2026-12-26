#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F241 KI16.7: a pr1355_atvitel.tsv beírása a teljes régi sor szerint; a sorszám nem számít.

    python naplok/KI16_7_ELOKESZITES/beir_1355.py [--gyoker <munkafa>]          próba, nem ír
    python naplok/KI16_7_ELOKESZITES/beir_1355.py [--gyoker <munkafa>] --ir     beírás

`atviheto`: a régi sor pontosan egyszer áll a táblában, és az új váltja. `uj_sor`: a listában közvetlenül előtte álló sor
után kerül be. `szerkesztore_var`: nem íródik be (az ellenőr M2 tétele). Bármely eltérésnél semmi nem íródik."""
import argparse
import hashlib
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--gyoker', default=os.path.dirname(os.path.dirname(ITT)))
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    with open(os.path.join(ITT, 'pr1355_atvitel.tsv'), encoding='utf-8') as f:
        s = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    T, hiba, db, elozo = {}, [], {'atviheto': 0, 'uj_sor': 0, 'szerkesztore_var': 0}, None
    for r in (dict(zip(s[0], x)) for x in s[1:]):
        ut, regi, uj = r['tabla'], r['regi_sor'].replace('⇥', '\t'), r['uj_sor'].replace('⇥', '\t')
        if ut not in T:
            with open(os.path.join(a.gyoker, ut), encoding='utf-8', newline='') as f:
                T[ut] = f.read().split('\n')
        t, nev = T[ut], '%s %s' % (ut, r['kulcs'][:90])
        if hashlib.sha1(uj.encode()).hexdigest() != r['uj_sor_sha1'] or uj in t:
            hiba.append('sérült vagy már beírt új sor: ' + nev)
        elif r['allapot'] == 'atviheto' and t.count(regi) == 1:
            t[t.index(regi)] = uj
            db['atviheto'] += 1
        elif r['allapot'] == 'uj_sor' and elozo and elozo[0] == ut and t.count(elozo[1]) == 1:
            t.insert(t.index(elozo[1]) + 1, uj)
            db['uj_sor'] += 1
        elif r['allapot'] == 'szerkesztore_var':
            db['szerkesztore_var'] += 1
            print('SZERKESZTŐRE VÁR, nem íródik be: ' + nev)
        else:
            hiba.append('nem írható (%s, a régi sor %d-szer áll): %s' % (r['allapot'], t.count(regi) if regi else 0, nev))
        elozo = (ut, uj)
    for h in hiba:
        print('HIBA: ' + h)
    print('csere: %(atviheto)d, új sor: %(uj_sor)d, szerkesztőre vár: %(szerkesztore_var)d' % db + ', hiba: %d' % len(hiba))
    if a.ir and not hiba:
        for ut, t in T.items():
            with open(os.path.join(a.gyoker, ut), 'w', encoding='utf-8', newline='') as f:
                f.write('\n'.join(t))
        print('beírva')
    return 1 if hiba else 0


if __name__ == '__main__':
    sys.exit(main())
