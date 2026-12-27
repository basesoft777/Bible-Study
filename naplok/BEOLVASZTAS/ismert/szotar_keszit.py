#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""szotar_keszit.py — a nyolcadik beírás szótári cserelistája a közös beolvasztóhoz (csere/ismert_szotar.tsv; F241-KI23.26).

    python naplok/BEOLVASZTAS/ismert/szotar_keszit.py --gyoker <munkafa az adat-okok beírása UTÁN, a jelölés ELŐTT>

A `--gyoker` tábláiból csak olvas: a régi alaknak a cellában pontosan egyszer kell állnia; a `cella_hash` ennek a cellának az ujjlenyomata.
Hét technikai sor (NYITOTT_HELYEK_ITELET_2026-12-26.tsv: 25, 58, 149, 155, 191, 193, 195); az angol és a magyar BDB-cella együtt. Ahol a rend
és a betű is változik, két csere készül (előbb az átrendezés, aztán a betű), mint a csere_keszit.py `KET_LEPES` sorainál.
TSV: split('\\t'); csv modul nincs."""
import argparse
import collections
import hashlib
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
KI = os.path.join(ITT, 'csere', 'ismert_szotar.tsv')
TS, DT = '2026-12-27', 'DT-F241ismc'
FEJ = ['tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia', 'regi_proba', 'cella_hash']
SZAKASZ, FORD = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
SEF = {'H7121': '140a9f4e1dc1bc19aa1e4750fe225b1b', 'H8034': '3288a946c71e7ab0e3c6e95c4e1ef2e5'}


def sef(strong, idezet):
    return 'SEFARIA_BDB::%s.json::igazol::%s' % (SEF[strong], idezet)


# (tétel, Strong, szakasz, ok, [(régi, új) az angol cellában], [(…) a magyarban], tanúk, régi alak próbája, indok)
DICSERET = ('בֵּרַח הוֺדָה, הִזְכִּיר, חִלֵּל,,', 'חִלֵּל, הִזְכִּיר, הוֺדָה, בֵּרַח,', 'הִלֵּל, הִזְכִּיר, הוֺדָה, בֵּרַךְ,')
# a cella a sínt egy jellel írja (U+FB2A): az új alak is így áll
ZS49 = ('ק׳ עֲלֵי׳בֵּ\ufb2a', 'ק׳ בְּ\ufb2a׳ עֲלֵי')
T_DICS = [sef('H8034', 'הִלֵּל, הִזְכִּיר, הוֹדָה, בֵּרַךְ'), 'TAHOT::1Krón 16:4::igazol::הַזְכִּיר֙']
T_ANGY = [sef('H8034', 'מַלְאַךְ י׳, י׳ says שְׁמִי בְּקִרְבּוֹ'), 'TAHOT::2Móz 23:21::igazol::שְׁמִ֖ י בְּ קִרְבּֽ וֹ']
T_ZS49 = [sef('H7121', 'בְּשׁ׳ עֲלֵי'), 'TAHOT::Zsolt 49:12::igazol::שְׁמוֹתָ֗ ם עֲלֵ֣י']
SOROK = [
    ('58', 'H2403', '19', 'betucsere', [('הַטָּאָה', 'חַטָּאָה')], [('הַטָּאָה', 'חַטָּאָה')],
     ['TAHOT::Ezsd 6:17::igazol::חַטָּאָ֤ה', 'SECE_H::H2402::igazol::חַטָּאָה'], 'hibas::Ezsd 6:17::gepi',
     'a keré alakja: ח helyén ה (a Sefaria-másolatban az arámi szócikk nincs meg)'),
    ('155', 'H7121', '14', 'szorend', [ZS49], [ZS49], T_ZS49,
     'hibas::Zsolt 49:12::gepi', 'a két szó rendje és pontozása („alébbés”, ilyen szó nincs)'),
    ('191a', 'H8034', '9', 'szorend', [(DICSERET[0], DICSERET[1])], [(DICSERET[0], DICSERET[1])], T_DICS, 'hibas::1Krón 16:4::gepi',
     'a dicséret igéi: a rend'),
    ('191b', 'H8034', '9', 'betucsere', [(DICSERET[1], DICSERET[2])], [(DICSERET[1], DICSERET[2])], T_DICS, 'hibas::1Krón 16:4::gepi',
     'a dicséret igéi: a betű (ה helyén ח, ך helyén ח)'),
    ('193', 'H8034', '9', 'igehely', [('love Isa 56:5', 'love Isa 56:6')], [('a szereteté Ézs 56:5', 'a szereteté Ézs 56:6')],
     [sef('H8034', 'love Is 56:6'), 'TAHOT::Ézs 56:6::igazol::אַהֲבָה֙ אֶת שֵׁ֣ם יְהוָ֔ה', 'KAROLI::Ézs 56:6::igazol::hogy szeressék az Úr nevét'],
     'hibas::Ézs 56:5::nem_keresheto: nem héber szó változik; az 56:5 az örök névről szól', 'az Úr nevének szeretete'),
    ('195a', 'H8034', '9', 'szorend', [('of י׳ י׳, מַלְאַךָ says', 'of מַלְאַךָ י׳, י׳ says')],
     [('a ׳י י-ról ׳מַלְאַךָ ezt mondja:', 'a מַלְאַךָ י׳-ról י׳ ezt mondja:')], T_ANGY, 'hibas::2Móz 23:21::gepi',
     'az Úr beszél az angyaláról, nem az angyal az Úrról: a rend'),
    ('195b', 'H8034', '9', 'betucsere', [('of מַלְאַךָ י׳, י׳ says', 'of מַלְאַךְ י׳, י׳ says')],
     [('a מַלְאַךָ י׳-ról', 'a מַלְאַךְ י׳-ról')], T_ANGY, 'hibas::2Móz 23:21::gepi', 'az angyal szava: a záró kaf pontozása'),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--gyoker', required=True, help='munkafa az adat-okok beírása után')
    gy, T, allapot, ki = ap.parse_args().gyoker, {}, {}, []

    def cella(ut, kulcs, mezo):
        if ut not in T:
            with open(os.path.join(gy, *ut.split('/')), encoding='utf-8', newline='') as f:
                T[ut] = [x.rstrip('\r').split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
        fej = T[ut][0]
        felt = [(fej.index(k), v) for k, v in (x.split('=', 1) for x in kulcs.split('|'))]
        jo = [r for r in T[ut][1:] if all(r[i] == v for i, v in felt)]
        if len(jo) != 1:
            sys.exit('%s %s: %d sorra illik' % (ut, kulcs, len(jo)))
        return jo[0][fej.index(mezo)]

    def fel(tetel, ut, kulcs, mezo, regi, uj, ok, tanuk, proba, indok):
        c = cella(ut, kulcs, mezo)
        mai = allapot.get((ut, kulcs, mezo), c)
        if mai.count(regi) != 1:
            i = mai.find(uj[:6])
            sys.exit('%s %s: a régi alak %d-szer áll: %s | %s' % (tetel, kulcs, mai.count(regi), regi, mai[max(0, i - 60):i + 80]))
        allapot[ut, kulcs, mezo] = mai.replace(regi, uj)
        ki.append([ut, kulcs, mezo, '1/1', regi, uj, ok, ' ;; '.join(tanuk), 'ismert hely/%s (%s): %s' % (tetel, DT, indok),
                   'scope=F241-KI23.26 %s. technikai sor | forras=naplok/BEOLVASZTAS/ismert/szotar_keszit.py | ts=%s' % (tetel, TS), proba,
                   hashlib.sha1(c.encode('utf-8')).hexdigest()])

    for tetel, st, sz, ok, en, hu, tanuk, proba, indok in SOROK:
        for regi, uj in en:
            fel(tetel, SZAKASZ, 'strong=%s|sorszam=%s' % (st, sz), 'szoveg', regi, uj, ok, tanuk, proba, indok)
        for regi, uj in hu:
            fel(tetel, FORD, 'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=teljes|mezo=forditas_hu' % (st, st), 'forditas_hu', regi, uj, ok,
                tanuk, proba, indok)
    fel('149', FORD, 'szotar=Thayer|strong=G1941|entry_id=G1941|jelentes_szam=sz7|mezo=forditas_hu', 'forditas_hu',
        'mint Xenophón, Cyril 7, 1, 35;', 'mint Xenophón, Kürupaideia 7, 1, 35;', 'forditas',
        ['LSJ::G0872::igazol::X. Cyr. 7.1.36', 'BDB::H4099::igazol::Xen^Cyr'],
        'hibas::1Móz 4:26::nem_keresheto: műcím, nem héber szó változik',
        'Xenophón művének címe: a két tanú a mű szokásos rövidítését igazolja („Cyr.”, a 7. könyv 1. fejezetével), nem ezt a mondatot; a '
        'magyar cím a „teljes” cella magyarázata szerint')
    # a TBESG rövid jelentése: a beolvasztó a folt/00_beolvaszto_tbesg.patch után írhatja
    fel('25', FORD, 'szotar=TBESG|strong=G1093|entry_id=G1093|jelentes_szam=rovid|mezo=glosszak_hu', 'forditas_hu', 'föld: bolygó', 'föld',
        'forditas', ['LXX_PAROK::1Móz 3:19::igazol::G1093', 'KAROLI::1Móz 3:19::igazol::visszatérsz a földbe'],
        'hibas::1Móz 3:19::nem_keresheto: magyar szó, nem héber szó változik',
        'a TBESG.txt három sora (earth: planet / country / soil) közül az első szűkítése az 1Móz 3:19, 3:23 talajára nem áll')
    with open(KI, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# GENERÁLT: naplok/BEOLVASZTAS/ismert/szotar_keszit.py — kézzel nem szerkesztendő; beírás az adat-okok UTÁN, a jelölés ELŐTT; '
                'lánc: ismert_szotar\n')
        f.write('# proveniencia: scope=a 12 technikai sorból a hét szótári | forras=NYITOTT_HELYEK_ITELET_2026-12-26.tsv + a --gyoker munkafa '
                'táblái | ts=%s\n' % TS)
        f.write('\n'.join('\t'.join(s) for s in [FEJ] + ki) + '\n')
    print('csere: %d | %s | cella: %d' % (len(ki), dict(collections.Counter(r[6] for r in ki)), len({tuple(r[:3]) for r in ki})))


if __name__ == '__main__':
    main()
