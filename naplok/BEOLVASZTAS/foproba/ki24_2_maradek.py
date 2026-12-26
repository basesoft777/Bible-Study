#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ki24_2_maradek.py — mi marad a KI24.2 előkészített listájából a főpróba szótári beírásai után (F241-KI23.26).

    python naplok/BEOLVASZTAS/foproba/ki24_2_maradek.py [--gyoker .] [--ki KI24_2_maradek.tsv]

Bemenet: `ki24_2/lista.tsv` és `ki24_2/javaslat.tsv` (a `claude/f241-ki24-2-elokeszites` ág e7817c516 fejéről; az ág csak a helyi
gépen áll), és a `--gyoker` fa táblái a B, a C, a jel-lánc és a KI16.7 beírása UTÁN. A #1355-tel közös helyeket a KI16.7 listája
vagy már a C lista írja: innen kimaradnak, de a mért állapotuk itt is áll. Soronként: a régi és az új alak darabszáma a mai
cellában, és hogy kész-e. A döntést (elfogadott-e) a `DONTES` névsora adja, a szkript nem ítél. TSV: split('\\t')."""
import argparse
import os
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
FEJ = ('azon', 'csoport', 'nyelv', 'tabla', 'kulcs', 'mezo', 'regi', 'uj', 'regi_db', 'uj_db', 'allapot', 'indok')
# név szerinti döntések: azon + nyelv -> (állapot, indok)
DONTES = {
    ('k-20', 'angol'): ('nyitott', 'a C lista csak a rendet írja („עָשָׁה לוֺ”); a שׂ pontjának javítása (עָשָׂה) csak a KI24.2 listáján áll, vak ítélettel, elfogadás nélkül'),
    ('k-20', 'magyar'): ('nyitott', 'a C lista csak a rendet írja („עָשָׁה לוֺ”); a שׂ pontjának javítása (עָשָׂה) csak a KI24.2 listáján áll, vak ítélettel, elfogadás nélkül'),
    ('k-27', 'angol'): ('kimarad', 'a D94 szerint az angol cella nem változik'),
    ('k-27', 'magyar'): ('kimarad', 'a D94 helyesbítő megjegyzését a KI16.7 listája írja'),
    ('v-01', 'angol'): ('kimarad', 'a C lista írja (ki23_5.tsv IG2 H7121: „Psa 3:5”, két tanúval); a „+” helyett „;” csak írásjel, nem elfogadott csere'),
    ('v-01', 'magyar'): ('kimarad', 'a C lista írja (ki23_5.tsv IG2 H7121: „Zsolt 3:5”, két tanúval); az „és máshol” előtti írásjel nem elfogadott csere'),
    ('v-02', 'angol'): ('kimarad', 'a KI23.9 már beírta'),
    ('v-02', 'magyar'): ('kimarad', 'a KI23.9 már beírta'),
    ('v-03', 'verstábla'): ('kimarad', 'ma is jó, csere nincs'),
    ('h-01', 'verstábla'): ('kimarad', 'nem csere, hanem kódsor: KAROLI_SZAMU_HELY (F241-KI23.26); az újragenerálás írja'),
    ('g-01', 'magyar'): ('kimarad', 'a KI16.7 listája írja, a D93 szövegével'),
    ('g-02', 'magyar'): ('kimarad', 'a KI16.7 listája írja, a D93 szövegével'),
    ('g-01', 'angol'): ('nyitott', 'új elfogadás kell: a D93 a magyar szöveget mondja ki, az angol Thayer-cellát nem'),
    ('g-02', 'angol'): ('nyitott', 'új elfogadás kell: a D93 a magyar szöveget mondja ki, az angol Thayer-cellát nem'),
    ('g-03', 'angol'): ('nyitott', 'új elfogadás kell: a tanújegyzékben nincs tanú a „Verfluchung” alakra; a magyar párját a B lista írja'),
}


def tsv(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.strip() and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--gyoker', default=os.path.abspath(os.path.join(ITT, '..', '..', '..')))
    ap.add_argument('--ki')
    a = ap.parse_args()
    lista = tsv(os.path.join(ITT, 'ki24_2', 'lista.tsv'))
    tablak = {}
    ki, hiba = [], []
    for r in lista:
        if r['tabla'] not in tablak:
            tablak[r['tabla']] = tsv(os.path.join(a.gyoker, *r['tabla'].split('/')))
        k = [x.split('=', 1) for x in r['kulcs'].split('|')]
        t = [x for x in tablak[r['tabla']] if all(x[o] == e for o, e in k)]
        if len(t) != 1:
            hiba.append('%s %s: a kulcs %d sorra illik' % (r['azon'], r['nyelv'], len(t)))
            continue
        cella, regi, uj = (unicodedata.normalize('NFD', x) for x in (t[0][r['mezo']], r['regi'], r['uj']))
        rd, ud = cella.count(regi), cella.count(uj)
        if (r['azon'], r['nyelv']) in DONTES:
            allapot, indok = DONTES[r['azon'], r['nyelv']]
        elif r['csoport'] == '1355':
            allapot, indok = 'kimarad', 'a #1355-tel közös hely: a KI16.7 vagy a C listája írja'
            if rd and r['regi'] != r['uj'] and not ud:
                allapot, indok = 'nyitott', 'a #1355-tel közös hely, de a régi alak a szótári beírások után is áll'
            elif not ud:
                indok += '; a mai alak nem betű szerint ez: köztes lépés volt, vagy a beírt lista alakja pontosabb'
        else:
            hiba.append('%s %s: nincs döntés' % (r['azon'], r['nyelv']))
            continue
        ki.append([r['azon'], r['csoport'], r['nyelv'], r['tabla'], r['kulcs'], r['mezo'], r['regi'], r['uj'], str(rd), str(ud), allapot, indok])
    if hiba:
        sys.exit('ÁLLJ: ' + '; '.join(hiba))
    c = {}
    for x in ki:
        c[x[10]] = c.get(x[10], 0) + 1
    print('sor: %d; %s' % (len(ki), ', '.join('%s %d' % x for x in sorted(c.items()))))
    for x in ki:
        if x[10] != 'kimarad' or 'nem betű szerint' in x[11]:
            print('  %s %s: régi %s, új %s: %s — %s' % (x[0], x[2], x[8], x[9], x[10], x[11]))
    if a.ki:
        with open(a.ki, 'w', encoding='utf-8', newline='\n') as f:
            f.write('# A KI24.2 előkészített listájának állása a főpróba szótári beírásai után | GENERÁLT: naplok/BEOLVASZTAS/foproba/ki24_2_maradek.py\n'
                    '# proveniencia: scope=ki24_2/lista.tsv (%d sor) | forras=claude/f241-ki24-2-elokeszites e7817c516 + a száraz futás táblái | ts=2026-12-26\n'
                    % len(lista) + '\n'.join('\t'.join(x) for x in [FEJ] + ki) + '\n')


if __name__ == '__main__':
    main()
