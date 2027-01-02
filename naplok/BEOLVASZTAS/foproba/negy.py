#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""negy.py — egy lánc négy száma a beírt fán, a minőségőr nélkül (azt a főpróba lépésenként egyszer futtatja; F241-KI23.26).

    python naplok/BEOLVASZTAS/foproba/negy.py LÁNC

A mérő az `eszkozok/zarolista.py` `negy_belso` útja: a sorművelet-láncokat (lxx, lxx_hid, karoli_kh) a `sormero` méri.
A TBESG rövid jelentésének (nyolcadik lista, G1093) nincs mérője az `azonossag` csomagban, és emiatt az egész lánc mérés nélkül állna
meg: ezeket a sorokat a szkript kiveszi a mérendők közül, és a cellájukat közvetlenül méri (az alap cellája a cserével = a mai cella).
Utolsó sora: „NÉGY SZÁM <lánc>: OK | SÉRÜL; <a számok>”. Kilépési kód: 0 OK, 1 SÉRÜL (a sorok fent)."""
import os
import re
import subprocess
import sys
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
GY = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(GY, 'eszkozok', 'azonossag'))
import teszt_azonossag as T  # noqa: E402


FORD = 'adat/forditasok.tsv'


def tbesg_nelkul(lanc, d):
    """(naplófájlok a TBESG-sorok nélkül, jó, mérendő TBESG-sor); ha nincs ilyen sor: (None, 0, 0)."""
    ut = os.path.join(GY, 'naplok', 'BEOLVASZTAS', lanc, 'naplo.tsv')
    with open(ut, encoding='utf-8', newline='') as f:
        s = f.read().split('\n')
    fej = next(x for x in s if x and not x.startswith('#')).split('\t')
    sorok = [dict(zip(fej, x.split('\t'))) for x in s if x and not x.startswith('#')][1:]
    ki = [r for r in sorok if r['tabla'] == FORD and 'szotar=TBESG' in r['kulcs'].split('|')]
    if not ki:
        return None, 0, 0
    kivett = {r['azon'] for r in ki}
    if any(r['fajta'] != 'csere' for r in ki) or any(r['vonatkozik'] in kivett for r in sorok):
        sys.exit('a TBESG-sornak visszavonása vagy származtatott sora van: ezt a cellamérő nem kezeli')
    uj = os.path.join(d, 'naplo.tsv')
    with open(uj, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(x for x in s if x.split('\t')[0] not in kivett))
    alap = re.search(r'alap=([0-9a-f]{40})', s[0])[1]
    regi = subprocess.run(['git', '-C', GY, 'show', '%s:%s' % (alap, FORD)], capture_output=True, check=True).stdout.decode('utf-8')
    with open(os.path.join(GY, FORD), encoding='utf-8', newline='') as f:
        mai = f.read()

    def cella(t, r):
        t = [x.rstrip('\r').split('\t') for x in t.split('\n') if x and not x.startswith('#')]
        felt = [(t[0].index(k), v) for k, v in (x.split('=', 1) for x in r['kulcs'].split('|'))]
        jo = [x for x in t[1:] if all(x[i] == v for i, v in felt)]
        return jo[0][t[0].index(r['mezo'])] if len(jo) == 1 else None
    jo = 0
    for r in ki:
        a, m, p = cella(regi, r), cella(mai, r), int(r['pozicio'])
        jo += a is not None and a[p:p + len(r['regi'])] == r['regi'] and a[:p] + r['uj'] + a[p + len(r['regi']):] == m
    return [uj], jo, len(ki)


def main():
    if len(sys.argv) != 2:
        sys.exit('használat: negy.py LÁNC')
    lanc = sys.argv[1]
    sm = getattr(T, 'sormero', None)
    if sm and sm.illik(GY, lanc):
        jo, sorok = sm.negy_szam(GY, lanc)
    else:
        with tempfile.TemporaryDirectory() as d:
            fajlok, tj, tn = tbesg_nelkul(lanc, d)
            jo, sorok = T.naplo.negy_szam(GY, lanc, lambda f: T.mero(GY, f), None, fajlok, T.alap_mero)
        if tn:
            jo = jo and tj == tn
            sorok.append('TBESG-cella (azonossági mérő nélkül, közvetlenül): %d/%d' % (tj, tn))
    print('\n'.join(sorok))
    szamok = [' '.join(s.split()) for s in sorok if re.search(r'\d+/\d+', s)][:6]
    print('NÉGY SZÁM %s: %s; %s' % (lanc, 'OK' if jo else 'SÉRÜL', '; '.join(szamok)))
    return 0 if jo else 1


if __name__ == '__main__':
    sys.exit(main())
