#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""h8104_keszit.py — javaslat a H8104 (שׁמר) Qal 1.b sérült helyére, a nyolcadik beírás listájának alakjában (F241-KI23.26). Az `adat/`-ot NEM írja.

    PARDES_TANU_BDB=<archívum> python naplok/BEOLVASZTAS/olvasojelek/h8104_keszit.py --gyoker <munkafa az adat-okok lépése UTÁN, a jelölés ELŐTT>

Kimenet: `h8104_javaslat.tsv` (két `csere` sor: a 6. angol sor és a teljes magyar cikk). A régi részletnek pontosan egyszer kell
állnia; minden új héber alaknak benne kell lennie a Sefaria-BDB archívum BDB10398 cikkében, és minden pótolt versben a TAHOT-nak
H8104-et kell adnia; különben megáll. TSV: split('\\t'); csv modul nincs; a tabulátor a listában ⇥."""
import argparse
import html
import json
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
FEJ = ['azonosito', 'pont', 'lepes', 'fajl', 'muvelet', 'kulcs', 'regi', 'uj', 'dontes', 'ki_dontott']
SEF = '85306ec3bcbc6c087aeea9f48fff0a68.json'
SZ, FO = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
# (angol régi, angol új, magyar régi, magyar új, az új héber alakok)
SAF = ('שׁ׳ הַמֶּלֶף', 'שׁ׳ הַסַּף')
AJTO = ('׳הַמּ הַמֶּלֶךְ פֶּית 1%s 14:27 2%s 12:10', 'הַשּׁ׳ פֶּתַח בֵּית הַמֶּלֶךְ 1%s 14:27 = 2%s 12:10')
KEZD = 'שֹׁמֵר ךֵהת הַבַּיִתךֵסעוֺה שׁ׳\'> הַכֵּלִים class='
EN = [SAF, tuple(x % ('Kin', 'Chr') for x in AJTO),
      (KEZD + '"hebrew2">שֹׁמֵר <font 20:3; Samuel 2 16:21; Samuel 2 15:16; Samuel 2 concubines) David\'s (of פךֵךֵכ ךֵהת הַבַּיִתךֵסעוֺה שׁ׳ 1Sam 17:22',
       'שׁ׳ הַבַּיִת keep the house (of David\'s concubines) 2Sam 15:16; 16:21; 20:3; שֹׁמֵר הַכֵּלִים 1Sam 17:22'),
      ('שׁ׳ חַפַּרְדֵּס Neh 2:8', 'שׁ׳ הַפַּרְדֵּס Neh 2:8')]
HU = [SAF, tuple(x % ('Kir', 'Krón') for x in AJTO),
      (KEZD + '„hebrew2”>שֹׁמֵר',
       'שׁ׳ הַבַּיִת őrizni a házat (Dávid ágyasairól) 2Sám 15:16; 16:21; 20:3; שֹׁמֵר הַכֵּלִים 1Sám 17:22, שׁ׳ הַבְּגָדִים 2Kir 22:14, '
       'שׁ׳ הַפַּרְדֵּס Neh 2:8, שׁ׳ הַנָּשִׁים Eszt 2:3, 14, 15, שֹׁמְרִים abszolút használatban Bír 7:19; Jer 51:12.')]
HEBER = ['שׁ׳ הַסַּף', 'הַשּׁ׳ פֶּתַח בֵּית הַמֶּלֶךְ', 'שׁ׳ הַבַּיִת', 'שֹׁמֵר הַכֵּלִים', 'שׁ׳ הַבְּגָדִים', 'שׁ׳ הַפַּרְדֵּס', 'שׁ׳ הַנָּשִׁים', 'שֹׁמְרִים']
VERSEK = ['Jer 35:4', '1Kir 14:27', '2Krón 12:10', '2Sám 15:16', '2Sám 16:21', '2Sám 20:3', '1Sám 17:22', '2Kir 22:14', 'Neh 2:8',
          'Eszt 2:3', 'Eszt 2:14', 'Eszt 2:15', 'Bír 7:19', 'Jer 51:12']
MEGJ = (' · F241-KI23.26: a Qal 1.b HTML-törmelékkel félbeszakadt vége pótolva, három héber alak javítva | scope=H8104 Qal/1/b | '
        'forras=Sefaria-BDB api/%s BDB10398 + konkordancia/TAHOT_kivonat.tsv; fordítás: manual (claude-opus-5-6) | ts=2026-12-27' % SEF)


def tabla_alak(s):
    """A sin pontja a tábla szokása szerint előre összetett betű (U+FB2A), a többi jel utána, a régi sorrendben."""
    return re.sub('\u05e9([\u0591-\u05c7]*)', lambda m: '\ufb2a' + m[1].replace('\u05c1', '') if '\u05c1' in m[1] else m[0], s)


def olvas(gy, ut):
    with open(os.path.join(gy, *ut.split('/')), encoding='utf-8', newline='') as f:
        return f.read().replace('\r\n', '\n').split('\n')


def sor(gy, ut, **kulcs):
    s = [x for x in olvas(gy, ut) if x and not x.startswith('#')]
    fej = s[0].split('\t')
    jo = [x.split('\t') for x in s[1:] if all(x.split('\t')[fej.index(k)] == v for k, v in kulcs.items())]
    if len(jo) != 1:
        sys.exit('%s %s: %d sorra illik' % (ut, kulcs, len(jo)))
    return fej, jo[0]


def cserel(t, parok):
    for regi, uj in ((tabla_alak(a), tabla_alak(b)) for a, b in parok):
        if t.count(regi) != 1:
            sys.exit('a régi részlet %d-szer áll: %s' % (t.count(regi), regi))
        t = t.replace(regi, uj)
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--gyoker', required=True)
    gy = ap.parse_args().gyoker
    with open(os.path.join(os.environ['PARDES_TANU_BDB'], SEF), encoding='utf-8') as f:
        cikk = [e for e in json.load(f) if e.get('rid') == 'BDB10398']
    sef = html.unescape(re.sub(r'<[^>]*>', '', json.dumps(cikk, ensure_ascii=False)))
    for h in HEBER:
        if h not in sef:
            sys.exit('a Sefaria-cikkben nem áll: ' + h)
    tahot = [x.split('\t') for x in olvas(gy, 'konkordancia/TAHOT_kivonat.tsv')]
    for v in VERSEK:
        if not any(x[0] == v and 'H8104' in x[1] for x in tahot if len(x) > 1):
            sys.exit('a TAHOT-ban a versben nincs H8104: ' + v)
    ki = []
    for azon, ut, kulcs, mezok in (
            ('O8104a', SZ, dict(strong='H8104', sorszam='6'), lambda m: dict(szoveg=cserel(m['szoveg'], EN), eredet='javitott:heber_sorrend,hivatkozas_kezi,pe_mem')),
            ('O8104b', FO, dict(szotar='BDB', strong='H8104', entry_id='H8104', jelentes_szam='teljes', mezo='forditas_hu'),
             lambda m: dict(forditas_hu=cserel(m['forditas_hu'], HU), megjegyzes=m['megjegyzes'] + MEGJ))):
        fej, regi = sor(gy, ut, **kulcs)
        uj = dict(zip(fej, regi))
        uj.update(mezok(uj))
        ki.append([azon, 'H8104 Qal 1.b (olvasói összevetés)', 'ismert_szotar', ut, 'csere', ' | '.join('%s=%s' % x for x in kulcs.items()),
                   '⇥'.join(regi), '⇥'.join(uj[o] for o in fej), 'nyitott: javaslat', 'javaslat (a végrehajtó, claude-opus-5-6); a kapitány dönt'])
    fejsor = ['# GENERÁLT: naplok/BEOLVASZTAS/olvasojelek/h8104_keszit.py — JAVASLAT, jóváhagyás előtt nem írható be; ⇥ = tabulátor',
              '# proveniencia: scope=H8104 Qal/1/b, az adat-okok lépése utáni, a jelölés előtti állapot | forras=Sefaria-BDB api/%s BDB10398 + '
              'konkordancia/TAHOT_kivonat.tsv (H8104, %d vers); a magyar szöveg manual | ts=2026-12-27' % (SEF, len(VERSEK))]
    with open(os.path.join(ITT, 'h8104_javaslat.tsv'), 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(fejsor + ['\t'.join(x) for x in [FEJ] + ki]) + '\n')
    print('javaslat: %d sor; héber alak a Sefariában: %d/%d; vers a TAHOT-ban: %d/%d' % (len(ki), len(HEBER), len(HEBER), len(VERSEK), len(VERSEK)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
