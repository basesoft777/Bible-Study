#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""zaras.py -- F241-KI16.8: a próza zárása a legutolsó adatírás és a mondatok beírása után, egy parancsként.

    python naplok/KI16_8_ELOKESZITES/zaras.py          # állapot: mi változott az előkészítés óta (nem ír)
    python naplok/KI16_8_ELOKESZITES/zaras.py --ir     # ha nincs nyitott tétel: az adat/proza_forras.tsv megírása

Nyitott tétel, és ilyenkor az `--ir` nem ír:
- hamis ítéletű mondat, amely még változatlanul a motívumfájlban áll;
- ítélet nélküli (új vagy a javaslattól eltérően átírt) mondat;
- állítás, amelynek a forrássora megváltozott vagy eltűnt az előkészítés óta: újra kell olvasni. Az újraolvasott és
  igaznak talált állítás azonosítója az `--elfogad` fájlba kerül (soronként egy azonosító).
A hash-t a `proza_allitas.py --frissesseg-ir` számolja; itt semmi nem írja kézzel.
"""
import argparse
import os
import sys
import tempfile

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ITT)
import keszit as K  # noqa: E402


def olvas(nev):
    with open(os.path.join(ITT, nev), encoding='utf-8') as f:
        s = [x.rstrip('\n').split('\t') for x in f if x.strip()]
    return [dict(zip(s[0], r)) for r in s[1:]]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ir', action='store_true', help='a tábla megírása, ha nincs nyitott tétel')
    ap.add_argument('--elfogad', help='az újraolvasott, igaznak talált állítások azonosítói, soronként egy')
    ap.add_argument('--tabla', help='a céltábla (alapértelmezés: adat/proza_forras.tsv)')
    ap.add_argument('--mappa', help='a motívumfájlok mappája (próbához)')
    a = ap.parse_args()
    if a.mappa:
        K.EG.MAPPA = os.path.abspath(a.mappa)
    elfogadva = set(open(a.elfogad, encoding='utf-8').read().split()) if a.elfogad else set()
    allitasok, bemenet = olvas('allitasok.tsv'), olvas('proza_forras_bemenet.tsv')
    # egy javaslat több mondat is lehet (IM027): a bontás ugyanaz, mint az egységeké
    uj = {j['azonosito']: K.P.mondatok(j['uj_mondat']) for j in olvas('javasolt_mondatok.tsv')}
    mai = {(x[1], x[2] == 'kapcsolodas', x[4]) for x in K.EG.mind()}

    fr, valtozott = K.Gyors(K.GY, K.EG.MAPPA), {}
    for r in olvas('alap_hash.tsv'):
        try:
            if fr.hash(r['forrasfajl'], r['kulcs']) != r['hash']:
                valtozott[r['forrasfajl'], r['kulcs']] = 'megváltozott'
        except K.P.FrissHiba as h:
            valtozott[r['forrasfajl'], r['kulcs']] = str(h)

    hamis, ujraolvas, javitva, eltunt, ismert, mondat = [], [], [], [], set(), {}
    for s in allitasok:
        kapcs = s['hely'] == 'kapcsolodas'
        regi, uj_m = (s['motivum'], kapcs, s['allitas']), {(s['motivum'], kapcs, x) for x in uj.get(s['azonosito'], ())}
        ismert |= {regi} | uj_m
        kesz = bool(uj_m) and uj_m <= mai
        if kesz:
            javitva.append(s['azonosito'])
            mondat[s['motivum'], s['allitas']] = uj[s['azonosito']]
        elif regi not in mai:
            eltunt.append(s['azonosito'])
            continue
        else:
            mondat[s['motivum'], s['allitas']] = [s['allitas']]
            if s['itelet'] == 'hamis':
                hamis.append(s)
        kulcsok = {tuple(x.rstrip(']').split(' [', 1)) for x in s['forrassor'].split('; ') if x != '–'}
        # a `kapcsolodas` mondat saját adatsora a mondat javításával együtt változik: az nem jel
        kulcsok -= {k for k in kulcsok if kapcs and k[0] == 'adat/elofordulasok.tsv' and kesz}
        if (t := sorted(kulcsok & set(valtozott))) and s['azonosito'] not in elfogadva:
            ujraolvas.append((s, t))
    itelet_nelkul = sorted(mai - ismert)

    print('állítás: %d · javaslat szerint javítva: %d · eltűnt vagy átírt: %d · megváltozott forrássor: %d' % (
        len(allitasok), len(javitva), len(eltunt), len(valtozott)))
    print('\nHamis mondat, amely még a helyén áll: %d' % len(hamis))
    for s in hamis:
        print('  %s %s:%s | %s' % (s['azonosito'], s['motivum'], s['sor_vagy_igehely'], s['allitas'][:110]))
    print('\nÍtélet nélküli mondat: %d' % len(itelet_nelkul))
    for m, k, t in itelet_nelkul:
        print('  %s%s | %s' % (m, ' (kapcsolodas)' if k else '', t[:140]))
    print('\nÚjraolvasandó állítás (a forrássora változott): %d' % len(ujraolvas))
    for s, t in ujraolvas:
        print('  %s %s:%s | %s' % (s['azonosito'], s['motivum'], s['sor_vagy_igehely'], s['allitas'][:90]))
        for x in t:
            print('      %s [%s]: %s' % (x[0], x[1], valtozott[x]))
    nyitott = len(hamis) + len(itelet_nelkul) + len(ujraolvas)
    print('\nNYITOTT TÉTEL: %d' % nyitott)
    if not a.ir:
        return 0
    if nyitott:
        print('Nem írtam: előbb a nyitott tételek.')
        return 1
    sorok = ['\t'.join(['id', 'allitas', 'forrasfajl', 'kulcs'])]
    for b in bemenet:
        if (b['id'], b['allitas']) in mondat:
            sorok += ['\t'.join([b['id'], x, b['forrasfajl'], b['kulcs']]) for x in mondat[b['id'], b['allitas']]]
    fd, ut = tempfile.mkstemp(suffix='.tsv')
    with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(sorok) + '\n')
    try:
        return K.P.frissesseg_ir(ut, a.tabla, mappa=K.EG.MAPPA)
    finally:
        os.remove(ut)


if __name__ == '__main__':
    sys.exit(main())
