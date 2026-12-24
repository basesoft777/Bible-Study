#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ARCHÍV (F241-KI23.9): vak minták a közös napló igazolatlan cseréiből, rögzített maggal. Ítéletet nem hoz.

Csoportok (kategoriak.tsv): „egyik sem”, „nincs cikk” osztályonként 50–50 sor, és 50 sor a csak mássalhangzós
egyezésekből. Az azonos angol–magyar változásból egy. Kimenet: naplok/BEOLVASZTAS/bdb_pr/vak/<név>_vak.tsv (az ítélő
csak ezt kapja) és <név>_kulcs.tsv. TSV: split / join.
"""
import collections
import os
import random
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import vers_proba as V  # noqa: E402

MAG, DB = 20261223, 50
SORREND = ('atiras', 'res_dalet', 'pe_mem', 'hivatkozas', 'B78', 'maqqef', 'heber_sorrend')


def osztaly(ok):
    o = ['hivatkozas' if x.startswith('hivatkozas') or x == 'igehely' else x for x in ok.split('+')]
    return next((x for x in SORREND if x in o), 'egyeb')


def jegy(t):
    return ' '.join(re.findall(r'[א-ת]+|\d+|[A-Za-z]+', V.M.nfd(t).translate(str.maketrans('', '', ''.join(
        map(chr, range(0x591, 0x5c8)))))))


def lapok_ir(v, n, cserek, lapok, rnd, mag):
    """A vak lapok és a kulcsok kiírása: {név: [(napló azon, csoport)]}."""
    for nev in sorted(lapok):
        tetelek = lapok[nev]
        rnd.shuffle(tetelek)
        lap, kulcs = [], []
        for i, (azon, csoport) in enumerate(tetelek, 1):
            r = cserek[azon]
            st, sz = n.kulcs(r)
            p, cella = int(r['pozicio']), n.cella(r)
            vak = '%s-%03d' % (nev, i)
            alakok = [('regi', r['regi']), ('uj', r['uj'])]
            rnd.shuffle(alakok)
            szoveg = '%s___%s' % (cella[max(p - 160, 0):p], cella[p + len(r['uj']):p + len(r['uj']) + 160])
            idezett = n.idezett(r)
            futam = [f for t in V.valtozo(r['regi'], r['uj']) for f in t]
            talalt = [h for h in idezett if any(v.talal(h, f, st) for f in futam)]
            versek = []
            for h in n.proba(r)['versek'] + talalt + idezett:
                if h in v.vers and h not in versek and len(versek) < 8:
                    versek.append(h)
            # a sorrend igehely szerint: a próba sorrendje elárulná, melyik alakhoz talált verset
            versek.sort()
            lap.append([vak, st, sz] + [x[1] or '(üres)' for x in alakok] + [szoveg, ' | '.join(
                '%s: %s' % (h, v.szoveg(h)) for h in versek)])
            kulcs.append([vak, azon, csoport, 'A' if alakok[0][0] == 'regi' else 'B',
                          'A' if alakok[0][0] == 'uj' else 'B'])
        fej = 'F241-KI23.9 vak minta (%s, mag %d). ' % (nev, mag)
        V.tsv_ir('vak/%s_vak.tsv' % nev, fej + 'A és B a két alak véletlen sorrendben; ___ a vitatott hely.',
                 ['vak_azon', 'strong', 'szakasz', 'A', 'B', 'szovegkornyezet', 'idezett_versek_TAHOT'], lap)
        V.tsv_ir('vak/%s_kulcs.tsv' % nev, fej + 'KULCS: az ítélő nem kapja meg.',
                 ['vak_azon', 'naplo_azon', 'csoport', 'regi_betuje', 'uj_betuje'], kulcs)


def utana():
    """150 sor a megmaradt cserékből (a döntés után): osztályarányosan, osztályonként legalább 10, a korábbi
    mintában szereplők nélkül."""
    mag, osszes, legalabb = 20261224, 150, 10
    v = V.Versek()
    n = V.Naplo(v)
    cserek = {r['azon']: r for _i, r in n.cserek()}
    volt = set()
    mappa = os.path.join(V.GY, V.MAPPA, 'vak')
    for f in os.listdir(mappa):
        if f.endswith('_kulcs.tsv') and not f.startswith('utana'):
            with open(os.path.join(mappa, f), encoding='utf-8') as g:
                volt |= {x.split('\t')[1] for x in g.read().split('\n')[2:] if x}
    kulcs = lambda r: (n.kulcs(r)[0], jegy(r['regi']), jegy(r['uj']))
    latott = {kulcs(cserek[a]) for a in volt if a in cserek}
    csop = collections.defaultdict(list)
    for azon, r in sorted(cserek.items(), key=lambda x: (not x[1]['tabla'].endswith('szakaszok.tsv'), x[0])):
        k = kulcs(r)
        if azon in volt or k in latott:
            continue
        latott.add(k)
        osz = next((x[9:] for x in r['tanuk'].split(' ;; ') if x.startswith('ATEMELT::')), 'ket_tanu')
        csop[osz].append(azon)
    kvota = {o: min(legalabb, len(x)) for o, x in csop.items()}
    maradt = osszes - sum(kvota.values())
    teljes = sum(len(x) - kvota[o] for o, x in csop.items())
    pontos = {o: maradt * (len(x) - kvota[o]) / teljes for o, x in csop.items()}
    for o in csop:
        kvota[o] += int(pontos[o])
    for o in sorted(csop, key=lambda o: (int(pontos[o]) - pontos[o], o))[:osszes - sum(kvota.values())]:
        kvota[o] += 1
    rnd = random.Random(mag)
    lap = []
    for o in sorted(csop):
        lap += [(a, o) for a in rnd.sample(sorted(csop[o]), kvota[o])]
        print(o, 'egyedi:', len(csop[o]), 'minta:', kvota[o])
    print('összes', len(lap))
    lapok_ir(v, n, cserek, {'utana': lap}, rnd, mag)
    return 0


def main():
    v = V.Versek()
    n = V.Naplo(v)
    cserek = {r['azon']: r for _i, r in n.cserek()}
    with open(os.path.join(V.GY, V.MAPPA, 'kategoriak.tsv'), encoding='utf-8') as f:
        kat = [x.split('\t') for x in f.read().split('\n')[2:] if x]
    csoportok, latott = collections.defaultdict(list), set()
    for k in sorted(kat, key=lambda k: (k[1] != 'angol', k[0])):
        azon, _ny, strong, _sz, ok, kategoria, egyezes = k[:7]
        csoport = ('egyik_sem' if kategoria.startswith('6') else 'nincs_cikk' if kategoria.startswith('7')
                   else 'massalhangzos' if egyezes == 'mássalhangzós' else None)
        if not csoport:
            continue
        r = cserek[azon]
        kulcs = (csoport, strong, jegy(r['regi']), jegy(r['uj']))
        if kulcs in latott:
            continue
        latott.add(kulcs)
        nev = 'massalhangzos' if csoport == 'massalhangzos' else osztaly(ok)
        csoportok[(nev, csoport)].append(azon)
    rnd = random.Random(MAG)
    lapok = collections.defaultdict(list)
    for kulcs in sorted(csoportok):
        sorok = sorted(csoportok[kulcs])
        minta = rnd.sample(sorok, min(DB, len(sorok)))
        lapok[kulcs[0]] += [(azon, kulcs[1]) for azon in minta]
        print(kulcs, 'egyedi:', len(sorok), 'minta:', len(minta))
    os.makedirs(os.path.join(V.GY, V.MAPPA, 'vak'), exist_ok=True)
    lapok_ir(v, n, cserek, lapok, rnd, MAG)
    return 0


if __name__ == '__main__':
    sys.exit(utana() if sys.argv[1:] == ['utana'] else main())
