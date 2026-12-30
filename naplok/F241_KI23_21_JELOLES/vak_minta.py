"""vak_minta.py — a jelöltlista vak mintája (F241-KI23.21): osztályonként 50 valódi sor és 10 kontroll, keverve.

Osztályok: `zarojel`, `utalas` (jelet kapó sorok), `vegyes` (a KI23.21 szerint hamis, szövegbeli bizonyíték nélkül), `nem_hamis` (a
KI23.21 szerint nem hamis: ez a besorolás elmulasztott sorait méri). A kontroll az első kettőben rontás: a sor elé egy másik,
mondatvéggel záruló, kiegyenlített zárójelű szövegvég kerül, így a megmutatott részletben láthatóan nem folytatás. A másik kettőben a
kontroll ismert folytatás (zárójeles jelölt). A rontás láthatóságát a szkript ellenőrzi, különben megáll.

Kimenet: vak/feladat.md (az olvasónak), vak/kulcs.tsv (az olvasónak NEM adandó). Futtatás: python vak_minta.py
"""
import os
import random
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(ITT))
sys.path[:0] = [os.path.join(GYOKER, 'eszkozok', 'bdb_jelolt'), os.path.join(GYOKER, 'eszkozok')]
import bdb_folytatas as F  # noqa: E402
import folytatas_jelolt as J  # noqa: E402

SEED, N, KONTROLL, VEG, ELEJE = 24122, 50, 10, 220, 200


def main():
    rnd = random.Random(SEED)
    sorok = J.tabla_olvas(os.path.join(GYOKER, *J.TABLA.split('/')))
    elozo = {}
    for cs in F.strongonkent(sorok).values():
        for r, _b, e in F.bizonyitekok([dict(x, folytatas='') for x in cs]):
            elozo[(r['strong'], r['sorszam'])] = e
    szoveg = {(r['strong'], r['sorszam']): r for r in sorok}
    jel = J.tabla_olvas(os.path.join(GYOKER, *J.JELOLTEK.split('/')))
    ki21 = J.tabla_olvas(os.path.join(GYOKER, *J.KI23_21.split('/')))
    k = lambda x: (x['strong'], x['sorszam'])                                                                  # noqa: E731
    benne = {k(x) for x in jel}
    osztaly = {'zarojel': [k(x) for x in jel if x['osztaly'] == 'zarojel'], 'utalas': [k(x) for x in jel if x['osztaly'] == 'utalas'],
               'vegyes': [k(x) for x in jel if x['ok'] == 'vegyes'],
               'nem_hamis': [k(x) for x in ki21 if not x['osztaly'].startswith('hamis') and k(x) not in benne]}

    def veg(t):
        """A megmutatott szövegvég: legalább VEG karakter, de az utolsó nyitott zárójel is látszik (legfeljebb 600-ig)."""
        p = max(0, len(t) - VEG)
        if F.nyitott_zarojel(t) and not F.nyitott_zarojel(t[p:]):
            m = 0
            for i in range(len(t) - 1, -1, -1):
                m += (t[i] == ')') - (t[i] == '(')
                if m < 0:
                    p = max(min(p, i - 40), len(t) - 600, 0)
                    break
        return ('…' if p else '') + t[p:]
    lezart = [kk for kk, r in szoveg.items() if r['jelolo'] == 'point' and len(r['szoveg']) > VEG
              and re.search(r'[a-z0-9]\.$', r['szoveg'].strip()) and not re.search(r'\b(?:see|compare|cf)\.$', r['szoveg'].strip())
              and r['szoveg'].count('(') == r['szoveg'].count(')') and not F.nyitott_zarojel(r['szoveg'])]
    tetelek = []
    for nev in ('zarojel', 'utalas', 'vegyes', 'nem_hamis'):
        valasztott = rnd.sample(sorted(osztaly[nev]), min(N, len(osztaly[nev])))
        tetelek += [(nev, kk, '', veg(elozo[kk]), szoveg[kk], 'F' if nev in ('zarojel', 'utalas') else '?') for kk in valasztott]
        if nev in ('zarojel', 'utalas'):
            for kk in rnd.sample(sorted(set(osztaly[nev]) - set(valasztott)), KONTROLL):
                mas = rnd.choice([x for x in lezart if x[0] != kk[0]])
                t = szoveg[mas]['szoveg'].strip()[-VEG:]
                t = '…' + t[t.index(' '):]
                if F.nyitott_zarojel(t) or not t.endswith('.') or F.bizonyitek(t, szoveg[kk]):
                    raise SystemExit('a rontás nem látszik: %s %s' % (kk, mas))
                tetelek.append((nev, kk, 'rontott: %s %s vége' % mas, t, szoveg[kk], 'O'))
        else:
            for kk in rnd.sample(sorted(osztaly['zarojel']), KONTROLL):
                tetelek.append((nev, kk, 'ismert folytatás', veg(elozo[kk]), szoveg[kk], 'F'))
    rnd.shuffle(tetelek)
    os.makedirs(os.path.join(ITT, 'vak'), exist_ok=True)
    f = ['# Vak feladat: hol kezdődik valódi szakasz a BDB angol szövegében', '',
         'Minden tételnél két szövegrész áll: **A** egy szakasz vége, **B** a táblában utána következő sor eleje. Csak a megmutatott '
         'szövegből ítélj; táblát, listát, naplót ne nyiss meg. A tételek egy része kontroll.', '',
         'Ítélet soronként, tabulátorral (`azon`, `itelet`, `megjegyzes`):', '',
         '- `F`: B az A mondatának, zárójelének vagy hivatkozásának a folytatása (a kettő közé nem való szakaszhatár).',
         '- `O`: B önálló szakasz, új bekezdés, új címszó vagy önálló utalósor.',
         '- `N`: a két részletből nem eldönthető.', '',
         'Példa: „… (see רֹעַ” / „4); בֶּצַע רע …”: `F`.', '']
    kulcs = ['# KULCS, az olvasónak NEM adandó. seed=%d; `vart`: F folytatás, O önálló, ? mérendő (nincs előre ismert ítélet).' % SEED,
             'azon\tosztaly\tstrong\tsorszam\tkontroll\tvart']
    for i, (nev, kk, kontroll, a, r, vart) in enumerate(tetelek, 1):
        b = F.teljes_szoveg(r)
        f += ['## T%03d' % i, '', '> **A:** %s' % a, '', '> **B:** %s' % (b[:ELEJE] + ('…' if len(b) > ELEJE else '')), '']
        kulcs.append('\t'.join(('T%03d' % i, nev, kk[0], kk[1], kontroll or '-', vart)))
    for nev, t in (('feladat.md', f), ('kulcs.tsv', kulcs)):
        with open(os.path.join(ITT, 'vak', nev), 'w', encoding='utf-8', newline='\n') as g:
            g.write('\n'.join(t).rstrip('\n') + '\n')
    print('tétel: %d; %s' % (len(tetelek), {n: len(v) for n, v in osztaly.items()}))


if __name__ == '__main__':
    main()
