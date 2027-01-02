#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""szotar_keszit.py — a nyolcadik beírás szótári cserelistája a közös beolvasztóhoz (csere/ismert_szotar.tsv; F241-KI23.26).

    python naplok/BEOLVASZTAS/ismert/szotar_keszit.py --gyoker <munkafa az adat-okok beírása UTÁN, a jelölés ELŐTT>

A `--gyoker` tábláiból csak olvas: a régi alaknak a cellában pontosan egyszer kell állnia; a `cella_hash` ennek a cellának az ujjlenyomata.
Hét technikai sor (NYITOTT_HELYEK_ITELET_2026-12-26.tsv: 25, 58, 149, 155, 191, 193, 195); az angol és a magyar BDB-cella együtt. Ahol a rend
és a betű is változik, két csere készül (előbb az átrendezés, aztán a betű), mint a csere_keszit.py `KET_LEPES` sorainál.
A H8104 Qal 1.b pótlása (`H8104`; a kapitány, 2026-12-27) is itt áll: a két cella a cserék után bájtra a jóváhagyott
`olvasojelek/h8104_javaslat.tsv` szövege, különben megáll.
TSV: split('\\t'); csv modul nincs."""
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
ITT = os.path.dirname(os.path.abspath(__file__))
KI = os.path.join(ITT, 'csere', 'ismert_szotar.tsv')
TS, DT = '2026-12-27', 'DT-F241ismc'
FEJ = ['tabla', 'kulcs', 'mezo', 'elofordulas', 'regi', 'uj', 'ok', 'tanuk', 'indok', 'proveniencia', 'regi_proba', 'cella_hash']
SZAKASZ, FORD = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
SEF = {'H7121': '140a9f4e1dc1bc19aa1e4750fe225b1b', 'H8034': '3288a946c71e7ab0e3c6e95c4e1ef2e5', 'H8104': '85306ec3bcbc6c087aeea9f48fff0a68'}
JAVASLAT = os.path.join(os.path.dirname(ITT), 'olvasojelek', 'h8104_javaslat.tsv')     # a jóváhagyott szöveg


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

# A H8104 Qal 1.b sérült helye: (tétel, ok, (régi, új) az angol cellában, (…) a magyarban, tanúk, régi alak próbája, indok)
AJTO = ('׳הַמּ הַמֶּלֶךְ פֶּית', 'הַמּ׳ פֶּית הַמֶּלֶךְ', 'הַשּׁ׳ פֶּתַח בֵּית הַמֶּלֶךְ')
KEZD = 'שֹׁמֵר ךֵהת הַבַּיִתךֵסעוֺה שׁ׳\'> הַכֵּלִים'
T_AJTO = [sef('H8104', 'הַשּׁ׳ פֶּתַח בֵּית הַמֶּלֶךְ'), 'TAHOT::1Kir 14:27::igazol::פֶּ֖תַח בֵּ֥ית הַ מֶּֽלֶךְ']
T_HAZ = [sef('H8104', 'שׁ׳ הַבַּיִת'), sef('H8104', 'שֹׁמֵר הַכֵּלִים'), 'TAHOT::2Sám 15:16::igazol::שְׁמֹ֥ר הַ בָּֽיִת', 'TAHOT::1Sám 17:22::igazol::שׁוֹמֵ֣ר הַ כֵּלִ֔ים']
H8104 = [
    ('H8104a', 'betucsere', ('שׁ׳ הַמֶּלֶף', 'שׁ׳ הַסַּף'), ('שׁ׳ הַמֶּלֶף', 'שׁ׳ הַסַּף'),
     [sef('H8104', 'שׁ׳ הַסַּף'), 'TAHOT::Jer 35:4::igazol::שֹׁמֵ֥ר הַ סַּֽף'], 'hibas::Jer 35:4::gepi', 'a küszöb őre (Jer 35:4); מלף nem héber szó'),
    ('H8104b', 'szorend', (AJTO[0], AJTO[1]), (AJTO[0], AJTO[1]), T_AJTO, 'hibas::1Kir 14:27; 2Krón 12:10::gepi', 'a király háza ajtajának őrei: a rend'),
    ('H8104c', 'betucsere', (AJTO[1] + ' 1Kin 14:27 2Chr', AJTO[2] + ' 1Kin 14:27 = 2Chr'), (AJTO[1] + ' 1Kir 14:27 2Krón', AJTO[2] + ' 1Kir 14:27 = 2Krón'),
     T_AJTO, 'hibas::1Kir 14:27; 2Krón 12:10::gepi', 'a király háza ajtajának őrei: a betű, a kiesett פֶּתַח és a két párhuzamos hely egyenlőségjele'),
    ('H8104d', 'potlas', (KEZD, 'שׁ׳ הַבַּיִת keep the house (of David\'s concubines) 2Sam 15:16; 16:21; 20:3; שֹׁמֵר הַכֵּלִים'),
     (KEZD, 'שׁ׳ הַבַּיִת őrizni a házat (Dávid ágyasairól) 2Sám 15:16; 16:21; 20:3; שֹׁמֵר הַכֵּלִים'),
     T_HAZ, 'hibas::2Sám 15:16; 2Sám 16:21; 2Sám 20:3; 1Sám 17:22::gepi', 'a HTML-törmelék első fele helyén a bekezdés kiesett szövege'),
    ('H8104e', 'potlas', ('הַכֵּלִים class="hebrew2">שֹׁמֵר <font 20:3; Samuel 2 16:21; Samuel 2 15:16; Samuel 2 concubines) David\'s (of פךֵךֵכ '
                          'ךֵהת הַבַּיִתךֵסעוֺה שׁ׳ 1Sam 17:22', 'הַכֵּלִים 1Sam 17:22'), None,
     T_HAZ, 'hibas::2Sám 15:16; 1Sám 17:22::gepi', 'a HTML-törmelék második fele törölve; a tartalma az előző cserében áll'),
    ('H8104f', 'potlas', None, ('הַכֵּלִים class=„hebrew2”>שֹׁמֵר', 'הַכֵּלִים 1Sám 17:22, שׁ׳ הַבְּגָדִים 2Kir 22:14, שׁ׳ הַפַּרְדֵּס Neh 2:8, '
                                'שׁ׳ הַנָּשִׁים Eszt 2:3, 14, 15, שֹׁמְרִים abszolút használatban Bír 7:19; Jer 51:12.'),
     T_HAZ[1:] + [sef('H8104', x) for x in ('שׁ׳ הַבְּגָדִים', 'שׁ׳ הַפַּרְדֵּס', 'שׁ׳ הַנָּשִׁים', 'שֹׁמְרִים')]
     + ['TAHOT::Bír 7:19::igazol::שֹּֽׁמְרִ֑ים', 'TAHOT::Jer 51:12::igazol::שֹֽׁמְרִ֔ים'], 'hibas::1Sám 17:22; Bír 7:19; Jer 51:12::gepi',
     'a magyar cella a törmeléknél félbeszakadt: a bekezdés vége pótolva; mind a nyolc pótolt versben H8104 áll (TAHOT, olvasojelek/h8104_keszit.py)'),
    ('H8104g', 'betucsere', ('שׁ׳ חַפַּרְדֵּס', 'שׁ׳ הַפַּרְדֵּס'), None,
     [sef('H8104', 'שׁ׳ הַפַּרְדֵּס'), 'TAHOT::Neh 2:8::igazol::הַ פַּרְדֵּ֜ס'], 'hibas::Neh 2:8::gepi', 'a névelő ה-ja helyén ח'),
]


def tabla_alak(s):
    """A sin pontja a tábla szokása szerint előre összetett betű (U+FB2A), a többi jel utána (mint a h8104_keszit.py-ban)."""
    return re.sub('\u05e9([\u0591-\u05c7]*)', lambda m: '\ufb2a' + m[1].replace('\u05c1', '') if '\u05c1' in m[1] else m[0], s)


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

    def fel(tetel, ut, kulcs, mezo, regi, uj, ok, tanuk, proba, indok, dt=DT, prov='%s. technikai sor'):
        c = cella(ut, kulcs, mezo)
        mai = allapot.get((ut, kulcs, mezo), c)
        if mai.count(regi) != 1:
            i = mai.find(uj[:6])
            sys.exit('%s %s: a régi alak %d-szer áll: %s | %s' % (tetel, kulcs, mai.count(regi), regi, mai[max(0, i - 60):i + 80]))
        allapot[ut, kulcs, mezo] = mai.replace(regi, uj)
        ki.append([ut, kulcs, mezo, '1/1', regi, uj, ok, ' ;; '.join(tanuk), 'ismert hely/%s (%s): %s' % (tetel, dt, indok),
                   'scope=F241-KI23.26 %s | forras=naplok/BEOLVASZTAS/ismert/szotar_keszit.py | ts=%s' % (prov.replace('%s', tetel), TS), proba,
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
    cel = {}
    for tetel, ok, en, hu, tanuk, proba, indok in H8104:
        for nyelv, par, ut, kulcs, mezo in (('en', en, SZAKASZ, 'strong=H8104|sorszam=6', 'szoveg'),
                                            ('hu', hu, FORD, 'szotar=BDB|strong=H8104|entry_id=H8104|jelentes_szam=teljes|mezo=forditas_hu', 'forditas_hu')):
            cel[ut] = ut, kulcs, mezo
            if par:
                fel(tetel, ut, kulcs, mezo, *(tabla_alak(x) for x in par), ok, tanuk, proba, indok, 'DT-F241isme', 'H8104 Qal 1.b')
    with open(JAVASLAT, encoding='utf-8') as f:
        jav = [x.split('\t') for x in f.read().split('\n') if x and not x.startswith('#')]
    for r in (dict(zip(jav[0], x)) for x in jav[1:]):
        fej = T[r['fajl']][0]
        if allapot[cel[r['fajl']]] != r['uj'].split('⇥')[fej.index(cel[r['fajl']][2])]:
            sys.exit('H8104: a cserék eredménye nem a jóváhagyott szöveg: ' + r['fajl'])
    with open(KI, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# GENERÁLT: naplok/BEOLVASZTAS/ismert/szotar_keszit.py — kézzel nem szerkesztendő; beírás az adat-okok UTÁN, a jelölés ELŐTT; '
                'lánc: ismert_szotar\n')
        f.write('# proveniencia: scope=a 12 technikai sorból a hét szótári, és a H8104 Qal 1.b | forras=NYITOTT_HELYEK_ITELET_2026-12-26.tsv, olvasojelek/h8104_javaslat.tsv + a --gyoker munkafa '
                'táblái | ts=%s\n' % TS)
        f.write('\n'.join('\t'.join(s) for s in [FEJ] + ki) + '\n')
    print('csere: %d | %s | cella: %d' % (len(ki), dict(collections.Counter(r[6] for r in ki)), len({tuple(r[:3]) for r in ki})))


if __name__ == '__main__':
    main()
