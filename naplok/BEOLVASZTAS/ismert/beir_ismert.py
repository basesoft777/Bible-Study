#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""beir_ismert.py — a nyolcadik beírás soros listájának beírása (F241-KI23.26); szöveget nem fogalmaz, minden a listából jön.

    python naplok/BEOLVASZTAS/ismert/beir_ismert.py --lepes ismert_szotar|ismert_lap [--gyoker .]          próba, nem ír
    python naplok/BEOLVASZTAS/ismert/beir_ismert.py --lepes ismert_szotar|ismert_lap [--gyoker .] --ir     beírás

Bemenet: `lap_csere.tsv` (vagy `--lista`). A hely azonosítója a teljes régi sor (mondatnál a mondat), sorszám soha; mindnek pontosan
egyszer kell állnia, az új sor nem állhat még a fájlban. Egyetlen eltérésnél semmit nem ír. Az `ismert_lap` lépés a Károli–Strong
párosítás javító válaszfájlját is létrehozza (`ezs_javito.jsonl` → f22/valaszok/sonnet/Ezs_javito.jsonl; meglévőt nem ír felül)."""
import argparse
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.abspath(os.path.join(ITT, '..', '..', '..'))
JAVITO = ('ezs_javito.jsonl', 'f22/valaszok/sonnet/Ezs_javito.jsonl')


def beir(sorok, olvas):
    """(fájl → új sorlista, hibák, darabszámok). `olvas(ut)` → a fájl sorai; a bemenetet nem módosítja."""
    T, hiba, db = {}, [], dict(csere=0, uj_sor=0, mondat=0)
    for r in sorok:
        ut, muv = r['fajl'], r['muvelet']
        regi, uj = (r[o].replace('⇥', '\t').replace('DT~F', 'DT-F') for o in ('regi', 'uj'))
        t = T.setdefault(ut, list(olvas(ut)))
        if muv not in db or regi == uj or not regi or not uj:
            hiba.append('%s: hibás listasor (%s)' % (r['azonosito'], muv))
            continue
        if muv == 'mondat':
            n = '\n'.join(t).count(regi)
        else:
            n = t.count(regi)
        if n != 1:
            hiba.append('%s %s: a régi alak %d-szer áll: %s' % (r['azonosito'], ut, n, regi[:90]))
            continue
        if muv != 'mondat' and uj in t:
            hiba.append('%s %s: az új sor már áll' % (r['azonosito'], ut))
            continue
        if muv != 'mondat' and not regi.startswith('#') and uj.count('\t') != regi.count('\t'):
            hiba.append('%s %s: eltérő mezőszám' % (r['azonosito'], ut))
            continue
        if muv == 'csere':
            t[t.index(regi)] = uj
        elif muv == 'uj_sor':
            t.insert(t.index(regi) + 1, uj)
        else:
            T[ut] = '\n'.join(t).replace(regi, uj).split('\n')
        db[muv] += 1
    return T, hiba, db


def lista(ut):
    with open(ut, encoding='utf-8') as f:
        s = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    for x in s:
        if len(x) != len(s[0]):
            raise SystemExit('%s: hibás mezőszám: %s' % (ut, x[0]))
    return [dict(zip(s[0], x)) for x in s[1:]]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--lepes', required=True, choices=('ismert_szotar', 'ismert_lap'))
    ap.add_argument('--gyoker', default=GY)
    ap.add_argument('--lista', default=os.path.join(ITT, 'lap_csere.tsv'))
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    crlf = {}

    def olvas(ut):
        with open(os.path.join(a.gyoker, *ut.split('/')), encoding='utf-8', newline='') as f:
            s = f.read()
        crlf[ut] = '\r\n' in s
        return s.replace('\r\n', '\n').split('\n')
    T, hiba, db = beir([r for r in lista(a.lista) if r['lepes'] == a.lepes], olvas)
    javito = os.path.join(a.gyoker, *JAVITO[1].split('/'))
    kell = a.lepes == 'ismert_lap' and any(ut.startswith('adat/karoli_strong/') for ut in T)
    if kell and os.path.exists(javito):
        hiba.append('már van javító válaszfájl: ' + JAVITO[1])
    for h in hiba:
        print('HIBA: ' + h)
    print('%s: csere: %d, új sor: %d, mondat: %d, új fájl: %d, fájl: %d, hiba: %d' % (
        a.lepes, db['csere'], db['uj_sor'], db['mondat'], kell, len(T), len(hiba)))
    if hiba:
        return 1
    if a.ir:
        for ut, t in T.items():
            with open(os.path.join(a.gyoker, *ut.split('/')), 'w', encoding='utf-8', newline='') as f:
                f.write(('\r\n' if crlf[ut] else '\n').join(t))
        if kell:
            with open(os.path.join(ITT, JAVITO[0]), 'rb') as f, open(javito, 'wb') as g:
                g.write(f.read())
        print('beírva: ' + ', '.join(sorted(T)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
