#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""beir_proza.py — a jóváhagyott próza-cserék beírása a KI16.8 listáiból (F241-KI23.26). Új szöveget nem ír: minden mondat a listákból.

    python …/foproba/beir_proza.py [--ts NAP]          próba, nem ír
    python …/foproba/beir_proza.py [--ts NAP] --ir     beírás; bármely eltérésnél semmi nem íródik

Bemenet: naplok/KI16_8_ELOKESZITES/{javasolt_mondatok,pr1349,n218}.tsv. A csere a megadott sorban áll, pontosan egyszer; a beszúrások
(forrássor, két NAPLO-bekezdés) a cserék után, hátulról előre, hogy a sorszámok ne mozduljanak. A pr1349 1. és 4. sora ugyanaz a hely,
mint a HM117 és az IM027: egyszer íródik, a végén ellenőrizve. A 7. (teszt) és a 8. (döntésfájl) sor nem próza: a futólap szerint megy.
Az 575 forrássora az ATADO.md 2. pontjából. A NAPLO-sorok dátuma a listáé (a javítás szövegének napja)."""
import argparse
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
GY = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
K = 'naplok/KI16_8_ELOKESZITES/'
ELOF, NEV = 'adat/elofordulasok.tsv', 'adat/olvasoi_nevtabla.tsv'
HAM = 'motivumok/HAMART-001.md'
MODSZERTAN_SOR = 147
F575 = (' · a négy szó általános használatú versei: scope=HAMART-001, blokk-sorok H0127: 1Kir 7:46; H2403: 1Kir 8:36; H2555: 1Krón 12:17; '
        'H7843: 1Krón 20:1 | forras=adat/jeloltek.tsv | n=575 = 173 + 255 + 36 + 111 | ts=%s*')
# N218: a három új olvasói név (ATADO.md, „Amit a KI16.8 `irhato` mezője ma nem enged”); eredet: a kézi forrássor olvasói neve
NEVEK = [('kezi_forrasfajl', 'naplok/F123_teljesseg_HAMART-001.tsv', 'a szócikk teljességmérése'),
         ('kezi_forrasfajl', 'naplok/F123_teljesseg_HAMART-001_blokkok.tsv', 'a csoportos kizárások listája'),
         ('forras', 'B45', 'a kapcsolat-tábla')]
EREDET = 'olvasoi_forrasnev (a kézi forrássor olvasói neve)'


CRLF = set()        # a Windows-munkafán CRLF-es fájl a saját sorvégével íródik vissza


def olvas(rel):
    with open(os.path.join(GY, *rel.split('/')), encoding='utf-8', newline='') as f:
        s = f.read()
    if '\r\n' in s:
        CRLF.add(rel)
        s = s.replace('\r\n', '\n')
    return s.split('\n')


def lista(nev):
    s = [x.split('\t') for x in olvas(K + nev) if x and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ts', required=True)
    ap.add_argument('--ir', action='store_true')
    a = ap.parse_args()
    T, hiba, db = {}, [], dict(mondat=0, forrassor=0, bekezdes=0, nev=0)

    def t(ut):
        if ut not in T:
            T[ut] = olvas(ut)
        return T[ut]

    def cserel(ut, sor, regi, uj, mi, fajta):
        x = t(ut)[sor - 1] if sor <= len(t(ut)) else ''
        if x.count(regi) != 1:
            hiba.append('%s %d. sor: a régi szöveg %d-szer áll: %s' % (ut, sor, x.count(regi), mi))
            return
        T[ut][sor - 1] = x.replace(regi, uj)
        db[fajta] += 1

    for r in lista('javasolt_mondatok.tsv'):
        if not r['allapot'].startswith('jóváhagyva'):
            hiba.append('nem jóváhagyott mondat: ' + r['azonosito'])
        elif r['fajl'].startswith('motivumok/'):
            cserel(r['fajl'], int(r['sor_vagy_igehely']), r['regi_mondat'], r['uj_mondat'], r['azonosito'], 'mondat')
        else:
            e = t(ELOF)
            fej = next(x for x in e if x and not x.startswith('#')).split('\t')
            jo = [i for i, x in enumerate(e) if x and (m := dict(zip(fej, x.split('\t')))).get('id') == r['motivum']
                  and m['igehely'] == r['sor_vagy_igehely'] and r['regi_mondat'] in m['kapcsolodas']]
            if len(jo) != 1:
                hiba.append('%s: a kapcsolodas mondata %d sorban áll: %s' % (ELOF, len(jo), r['azonosito']))
                continue
            cserel(ELOF, jo[0] + 1, r['regi_mondat'], r['uj_mondat'], r['azonosito'], 'mondat')
    # N218 és a két forrássor: ugyanabban a sorban több szegmens is lehet, ezért soronként, pontosan egyszer
    for r in lista('n218.tsv'):
        cserel(r['fajl'], int(r['sor']), r['regi'], r['uj'], 'N218 ' + r['hely'], 'forrassor')
    pr = {int(r['sorszam']): r for r in lista('pr1349.tsv')}
    for n in (5, 9):
        cserel(pr[n]['fajl'], int(pr[n]['sor_ma']), pr[n]['regi'], pr[n]['uj'], 'pr1349 %d' % n, 'forrassor')
    s = t(HAM)[MODSZERTAN_SOR - 1]
    if s.startswith('*Proveniencia: ') and s.endswith('*') and 'n=575' not in s:
        T[HAM][MODSZERTAN_SOR - 1] = s[:-1] + F575 % a.ts
        db['forrassor'] += 1
    else:
        hiba.append('%s %d. sor: nem a Módszertan forrássora' % (HAM, MODSZERTAN_SOR))
    for n in (1, 4):
        if '\n'.join(t(pr[n]['fajl'])).count(pr[n]['uj']) != 1:
            hiba.append('pr1349 %d: az új szöveg nem áll pontosan egyszer' % n)
    for n in sorted((2, 3, 6), key=lambda n: -int(re.search(r'\d+', pr[n]['sor_ma'])[0])):
        x, i = t(pr[n]['fajl']), int(re.search(r'\d+', pr[n]['sor_ma'])[0])
        if x[i] != '' or not x[i - 1]:
            hiba.append('%s: a(z) %d. sor után nem üres sor áll' % (pr[n]['fajl'], i))
            continue
        x[i:i] = ['', pr[n]['uj']]
        db['bekezdes'] += 1
    nt = t(NEV)
    for tipus, kulcs, nev in NEVEK:
        if any(x.split('\t')[:2] == [tipus, kulcs] for x in nt):
            hiba.append('%s: már van sora: %s %s' % (NEV, tipus, kulcs))
            continue
        utolso = max(i for i, x in enumerate(nt) if x.split('\t')[0] == tipus)
        nt.insert(utolso + 1, '\t'.join((tipus, kulcs, nev, EREDET)))
        db['nev'] += 1
    for h in hiba:
        print('HIBA: ' + h)
    print('mondat: %(mondat)d, forrássor: %(forrassor)d, új bekezdés: %(bekezdes)d, névtábla: %(nev)d' % db + ', hiba: %d' % len(hiba))
    if hiba:
        return 1
    if a.ir:
        for ut, x in T.items():
            with open(os.path.join(GY, *ut.split('/')), 'w', encoding='utf-8', newline='') as f:
                f.write(('\r\n' if ut in CRLF else '\n').join(x))
        print('beírva: ' + ', '.join(sorted(T)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
