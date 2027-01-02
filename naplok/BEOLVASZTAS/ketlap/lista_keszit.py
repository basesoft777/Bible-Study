#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lista_keszit.py — a két lap javítólistája (ketlap/javitolista.tsv) a közös beolvasztó alakjában (F241-KI23.26).

    python lista_keszit.py --gyoker FA --lista javitolista.tsv --ki csere/ketlap.tsv [--kimarad HELY …]

A `--gyoker` tábláiból csak olvas: a régi alaknak a cellában (az előző cserék után) pontosan annyiszor kell állnia, ahányat az
`elofordulas` mond; a `cella_hash` a cella mai ujjlenyomata. A H6440/47 kimarad (DT-F241dky). TSV: split('\\t')."""
import argparse
import collections
import hashlib
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
TS = '2026-12-28'
FEJ = ['tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia', 'regi_proba', 'cella_hash']
KIMARAD = ('118/H6440/47',)
# név szerinti engedély (DT-F241dky): egyetlen tanú, az idézetében pontosan az új alak szavai állnak, ebben a rendben
ENGEDELY = ('88', 'H2403/5', 'UJ/H8034/2', 'UJ/H7121/15', 'UJ/H0127/5-par')
TANU_CSERE = {'UJ/H0127/5-par': ('); מַעֲבֵה', ');')}
KI = 'kezi: a két lap javításának gazdája (claude-opus-5-6) | 2026-12-27 | '
VERS = 'nem héber szó változik: '
IGEHELY = ('77', '118/H0329/2', '118/H0776/2', '118/H2717/10', '118/H6440/3', '205', '206/')
FORDITAS = ('49', '137', 'UJ/G2671-ara', 'UJ/H2403/10-heart')
BETU = ('117', '203', 'UJ/H2403/19', 'H8034/8-sin', 'UJ/H6030/10-lamed')
KOTOJEL = ('UJ/H7843/5', 'UJ/H7843/10', '185')
KIESES = ('88',)
# hely -> (helyek, kézi ítélet szövege vagy None); a többinél a tanúk igehelyei és `gepi`
PROBA = {}
HELYEK = {'88': '1Móz 6:12', '137': 'Mk 9:18; Mt 7:6', '49': 'Zsid 6:8; Jak 3:10', 'UJ/G2671-ara': 'Gal 3:13',
          'UJ/H8034/2': 'Ezsd 5:1', 'UJ/H7121/15': 'Jón 3:4; Bír 7:3', 'UJ/H0127/5-par': '1Móz 2:7', 'H2403/5': '2Kir 3:3'}


def resze(hely, csoport):
    return any(hely == x or x.endswith('/') and hely.startswith(x) for x in csoport)


def ok(hely):
    for nev, cs in (('igehely', IGEHELY), ('forditas', FORDITAS), ('betucsere', BETU), ('kotojel', KOTOJEL), ('kieses', KIESES)):
        if resze(hely, cs):
            return nev
    return 'szorend'


def olvas(ut):
    with open(ut, encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x.strip() and not x.startswith('#')]
    return s[0], s[1:]


def heber_szavak(s):
    return re.findall('[\u05d0-\u05ea\ufb1d-\ufb4f][\u0590-\u05ea\u05f3\ufb1d-\ufb4f]*', s)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    for x in ('--gyoker', '--lista', '--ki'):
        ap.add_argument(x, required=True)
    ap.add_argument('--engedely', required=True, help='a név szerinti engedély listája (öt hely; egyben Csere-TSV)')
    ap.add_argument('--proba-tabla', help='hely_id, mezo_tipus, regi_proba: a kézi ítéletek')
    a = ap.parse_args()
    if a.proba_tabla:
        f, s = olvas(a.proba_tabla)
        for r in s:
            d = dict(zip(f, r))
            PROBA[d['hely_id']] = d['itelet']
    fej, sorok = olvas(a.lista)
    T, allapot, ki, eng, baj = {}, {}, [], [], []
    for r in sorok:
        d = dict(zip(fej, r))
        if d['hely_id'] in KIMARAD:
            continue
        ut = d['tabla']
        if ut not in T:
            T[ut] = olvas(os.path.join(a.gyoker, *ut.split('/')))
        tf, ts = T[ut]
        felt = [(tf.index(k), v) for k, v in (x.split('=', 1) for x in d['kulcs'].split('|'))]
        jo = [x for x in ts if len(x) >= len(tf) and all(x[i] == v for i, v in felt)]
        if len(jo) != 1:
            baj.append('%s %s: %d sorra illik' % (d['hely_id'], d['kulcs'], len(jo)))
            continue
        c = jo[0][tf.index(d['mezo'])]
        k3 = (ut, d['kulcs'], d['mezo'])
        mai = allapot.get(k3, c)
        k, n = map(int, d['elofordulas'].split('/'))
        if mai.count(d['regi']) != n:
            baj.append('%s %s: a régi alak %d-szer áll (%d kell): %s' % (d['hely_id'], d['kulcs'], mai.count(d['regi']), n, d['regi']))
            continue
        p = -1
        for _ in range(k):
            p = mai.index(d['regi'], p + 1)
        allapot[k3] = mai[:p] + d['uj'] + mai[p + len(d['regi']):]
        hely = d['hely_id']
        valtozik = collections.Counter(heber_szavak(d['regi'])) != collections.Counter(heber_szavak(d['uj'])) or \
            heber_szavak(d['regi']) != heber_szavak(d['uj'])
        versek = HELYEK.get(hely) or '; '.join(dict.fromkeys(
            x.split('::')[1] for x in d['tanu'].split(' ;; ') if x.split('::')[0] in ('TAHOT', 'TAGNT', 'KAROLI')))
        if hely in PROBA:
            proba = 'nem_eldontheto::%s::gepi::%s%s' % (versek, KI, PROBA[hely])
        elif valtozik:
            proba = 'hibas::%s::gepi' % versek
        else:
            proba = 'hibas::%s::nem_keresheto: %s%s' % (versek, VERS, {'igehely': 'versszám', 'forditas': 'görög szó vagy fordítás'}.get(ok(hely), 'írásjel vagy szórend'))
        indok = 'a két lap javítólistája/%s (szerkesztői döntés az integrátoron át, 2026-12-27)%s' % (
            hely, ': ' + d['megjegyzes'] if d['megjegyzes'].strip() not in ('', '-') else '')
        h = hashlib.sha1(c.encode('utf-8')).hexdigest()
        if hely in ENGEDELY:
            tanu = d['tanu']
            if hely in TANU_CSERE:
                assert tanu.endswith(TANU_CSERE[hely][0]), tanu
                tanu = tanu.replace(*TANU_CSERE[hely])
            eng.append([ut, d['kulcs'], d['mezo'], d['elofordulas'], d['regi'], d['uj'], ok(hely), tanu,
                        'a két lap javítólistája/%s: név szerinti engedély, a Sefaria az egyetlen tanú (DT-F241dky, a kapitány döntése)' % hely,
                        'scope=F241-KI23.26 a két lap javítólistája, %s | forras=ketlap/javitolista.tsv, Sefaria-BDB archívum | elofordulas=%s | '
                        'cella_sha1=%s | ts=%s' % (hely, d['elofordulas'], h, TS), '-', h])
            continue
        ki.append([ut, d['kulcs'], d['mezo'], d['elofordulas'], d['regi'], d['uj'], ok(hely), d['tanu'], indok,
                   'scope=F241-KI23.26 a két lap javítólistája, %s | forras=ketlap/javitolista.tsv + lista_keszit.py | ts=%s' % (hely, TS),
                   proba, h])
    print('csere: %d | hely: %d | cella: %d | %s' % (len(ki), len({r[9] for r in ki}), len(allapot), dict(collections.Counter(r[6] for r in ki))))
    if baj:
        print('NEM ILLIK: %d\n  %s' % (len(baj), '\n  '.join(baj)))
    with open(a.ki, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# GENERÁLT: lista_keszit.py — kézzel nem szerkesztendő; lánc: ketlap\n# proveniencia: scope=a két lap (HAMART-001, ISTENTISZT-001) '
                'javítólistája, H6440/47 nélkül | forras=ketlap/javitolista.tsv + a --gyoker munkafa táblái | ts=%s\n' % TS)
        f.write('\n'.join('\t'.join(s) for s in [FEJ] + ki) + '\n')
    b = ('# Név szerinti engedély (DT-F241dky): a két lap öt egytanús helye; egyben a beírandó Csere-TSV. A lenyomatát a beolvaszt.py '
         'ENGEDELY_LISTAK rögzíti.\n' + '\n'.join('\t'.join(s) for s in [FEJ] + eng) + '\n').encode('utf-8')
    with open(a.engedely, 'wb') as f:
        f.write(b)
    print('engedély: %d csere' % len(eng))
    return 1 if baj else 0


if __name__ == '__main__':
    sys.exit(main())
