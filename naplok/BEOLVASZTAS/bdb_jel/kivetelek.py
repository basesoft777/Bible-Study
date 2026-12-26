"""kivetelek.py — az öt B78-javítósor, a H3334, a H0423 és a hét kódbeli kézi kivétel tételes listája (`kivetelek.tsv`).

Az ítélet kézi (claude-opus-5-6, 2026-12-23), a tanú idézve; a szkript csak azt ellenőrzi, hogy a régi alak ma hányszor áll a cellában, és a
`cella_hash`-t adja hozzá. allapot: `javaslat` (két tanú, vagy a kód fölösleges), `nyitva` (egy tanú, ütköző szabály vagy tartalmi kérdés)."""
import os
import re
import sys
import unicodedata

import kozos
from kozos import REPO, cella_hash, fajl_hash, ir, szotarak

if sys.argv[1:2] == ['--gyoker']:      # a mai alap: a próbamásolat
    REPO = kozos.REPO = os.path.abspath(sys.argv[2])

EN, FO = 'adat/bdb_szakaszok.tsv', 'adat/forditasok.tsv'
TETEL = [  # csoport, strong, szakasz, angol (régi, új), magyar (régi, új), állapot, tanú és indok
    ('B78', 'H8085', 27, ('Gen 21:7;', 'Gen 21:17;'), ('1Móz 21:7;', '1Móz 21:17;'), 'javaslat',
     'TAHOT 1Móz 21:17: H8085 kétszer, 21:7-ben nem; Sefaria-BDB: Gn 21:17 (a B78-sor idézete, DT1221)'),
    ('B78', 'H8085', 27, ('Deuteronomy 3:36', 'Deuteronomy 3:26'), ('5Móz 3:36', '5Móz 3:26'), 'javaslat',
     'TAHOT 5Móz 3:26: H8085; 3:36 vers nincs; Sefaria-BDB: Dt 3:26 + 12 times (a B78-sor idézete, DT1221)'),
    ('B78', 'H8415', 10, None, ('[תַּחְפֻּכָה] l. הפך. תָּו l. תוה. alább,', ''), 'nyitva',
     'puszta törlés: a kapu elutasítja; a következő szócikkek utalói az angolban is itt állnak (döntés: F241 D41, O81)'),
    ('B78', 'H8415', 11, None, ('תּוֺא l. תְּאוֺ. [תּוֺאָם] l. תאם.', ''), 'nyitva', 'puszta törlés, mint a 10. szakasz'),
    ('B78', 'H6340', 7, None, ('I, II. פַּח l. פחח.', ''), 'nyitva', 'puszta törlés; a következő szócikk utalója az angolban is itt áll'),
    ('H3334', 'H3334', 4, ('בִּכְנָפֶיהָ אֹתָהּ רוּחַ צָרַר', 'צָרַר רוּחַ אֹתָהּ בִּכְנָפֶיהָ'),
     ('בִּכְנָפֶיהָ אֹתָהּ רוּחַ צָרַר', 'צָרַר רוּחַ אֹתָהּ בִּכְנָפֶיהָ'), 'nyitva',
     'az idézett Hós 4:19 (TAHOT) szó szerint: צרר רוח אותה בכנפיה; egy tanú, a második (Sefaria) helyben nem elérhető'),
    ('H3334', 'H3334', 4, ('הַחַיִּים בִּצְרוֺר צְרוּרָה נֶפֶשׁ ׳י,', 'נֶפֶשׁ י׳ צְרוּרָה בִּצְרוֺר הַחַיִּים,'),
     ('הַחַיִּים בִּצְרוֺר צְרוּרָה נֶפֶשׁ ׳י', 'נֶפֶשׁ י׳ צְרוּרָה בִּצְרוֺר הַחַיִּים'), 'nyitva',
     'az idézett 1Sám 25:29 (TAHOT): נפש אדני צרורה בצרור החיים; a „י׳” helyén a versben אדני áll, a jel gazdája kérdéses; egy tanú'),
    ('H3334', 'H3334', 8, ('לוֺ, לְעֶזְרָה', 'לְעֶזְרָה לוֺ,'), ('לוֺ, לְעֶזְרָה', 'לְעֶזְרָה לוֺ,'), 'nyitva',
     'az idézett 2Krón 28:21 (TAHOT): לעזרה לו; egy tanú, a vessző helye kérdéses'),
    ('H3334', 'H3334', 8, ('לוֺ לְצָרָה אִם כִּי', 'כִּי אִם לְצָרָה לוֺ'), ('לוֺ לְצָרָה אִם כִּי', 'כִּי אִם לְצָרָה לוֺ'), 'nyitva',
     'szövegjavítási javaslat a BDB-ben, a héber Bibliában nincs ilyen szöveg: a TAHOT nem tanú'),
    ('H3334 kód', 'H3334', 7, None, None, 'nyitva',
     '`kartya_lap.py` `_PONTCIM_REGI_KIMENET_KIVETEL[(BDB7254, Qal/-/-)]`: a kézi cím helye az adat/szotar_szakasz_cimke.tsv; a kulcsa '
     '(bdb_id + útvonal) a 4. és a 7. szakaszra egyszerre illik, mert az útvonaluk azonos; külön útvonal kell, vagy a kód marad'),
    ('H0423', 'H0423', 2, ('24:11 +', '24:41 +'), ('24:11 +', '24:41 +'), 'javaslat',
     'TAHOT 1Móz 24:41: H0423 kétszer (אָלָתִי), 24:11-ben nem; Sefaria-BDB más helyet ad (TANU_meres/bdb_szabaly_vershiv.tsv @73); a magyar már 24:41'),
    ('H0423', 'H0423', 3, ('באלה בא', 'בא באלה'), ('באלה בא', 'בא באלה'), 'nyitva',
     'az idézett Neh 10:30 (Károli 10:29; TAHOT): באים באלה; egy tanú'),
    ('H0423', 'H0423', 3, ('באלה הביא', 'הביא באלה'), ('באלה הביא', 'הביא באלה'), 'nyitva',
     'az idézett Ez 17:13 (TAHOT): ויבא אתו באלה; egy tanú'),
    ('H0423', 'H0423', 2, ('אָלָתוֺ אָלָתִי,', 'אָלָתִי, אָלָתוֺ'), ('אָלָתוֺ אָלָתִי,', 'אָלָתִי, אָלָתוֺ'), 'nyitva',
     'két felsorolt alak sorrendje: versből nem dönthető; a vessző a két szó között állt'),
    ('kód: FORRAS_HIBA', 'H5591', 2, None, None, 'javaslat',
     '(H5591, 422) törölhető: az adat már Jón 1:4, 12; a táblában csak az okkódból tűnik el a „forras_hiba” (forras_javitas marad)'),
    ('kód: FORRAS_HIBA', 'H7913', 2, ('Psa 9:8', 'Psa 9:18'), ('Zsolt 9:8', 'Zsolt 9:18'), 'javaslat',
     'TAHOT Zsolt 9:18: H7913 (שכחי אלהים), 9:8-ban nem; Sefaria-BDB: Zsolt 9:18 (KOZVETETT_TANU_meres/hiv_sorok.tsv: két tanú); utána a kódsor törölhető'),
    ('kód: FORRAS_HIBA', 'H7804', 3, ('3:13;', '3:15;'), ('3:13;', '3:15;'), 'javaslat',
     'TAHOT Dán 3:15: H7804 (ישיזבנכון), 3:13-ban nem; Sefaria-BDB más helyet ad (bdb_szabaly_vershiv.tsv @535: Dán 3:15); utána a kódsor törölhető; '
     'az előtte álló romlott héber alak külön nyitott'),
    ('kód: FORRAS_HIBA', 'H1802', 3, ('2:6, 19', '2:16, 19'), ('2:6, 19', '2:16, 19'), 'nyitva',
     'TAHOT 2Móz 2:16: H1802, 2:6-ban nem; a Sefaria-tábla a 2:6-ot nem találja, új helyet nem ad: egy tanú (a D62 szerint kettő kell)'),
    ('kód: FORRAS_HIBA', 'H3051', 16, ('Ezra 7:4, 6,', 'Dan 7:4, 6,'), ('Ezsd 7:4, 6,', 'Dán 7:4, 6,'), 'nyitva',
     'TAHOT Dán 7:4, 7:6 (H3052): יהיב; Ezsd 7:4, 6-ban nincs; egy tanú. A csere a 7:14 és 7:22 öröklését is jóra viszi (Dán 7:14, 22: יהיב); '
     'az „Ezra 5:28; 7:12; 7:27” is Dániel (TAHOT: Dán 7:12, 27: יהיבת; 5:28), együtt kell írni, és utána az 5:14 elé „Ezra” kell'),
    ('kód: JELENTESPONT_KEZI', 'H7585', 7, None, None, 'javaslat',
     '(H7585, 2807) törölhető: a kivétel nélkül is a -/2/b ponton áll, `biztos`; csak a „jp_kezi” okkód tűnik el'),
    ('kód: JELENTESPONT_KEZI', 'H7451', 15, None, None, 'nyitva',
     '(H7451, 3531) a pont a kivétel nélkül is -/10/c, de a sor `biztos` helyett `ketes:jp_tanu_elter` lesz; a HAMART-001 szava: a kézi '
     'igazolásnak adatbeli hely kell, vagy a kétes jel visszatér'),
]


def alakja(szoveg, regi):
    """A `regi` tényleges alakja a cellában: a pontozás jelsorrendjétől függetlenül keresve."""
    if regi in szoveg:
        return regi
    minta = ''.join(('[ש\ufb2a\ufb2b]' if c == 'ש' else re.escape(c)) + '[\u0591-\u05c7]*' if 'א' <= c <= 'ת' else '' if unicodedata.combining(c) else re.escape(c)
                    for c in unicodedata.normalize('NFD', regi))
    m = re.search(minta, szoveg)
    return m.group(0) if m else regi


cella = {}
for r in szotarak(REPO, EN):
    cella[(EN, r['strong'], int(r['sorszam']))] = ('strong=%s|sorszam=%s' % (r['strong'], r['sorszam']), 'szoveg', r['szoveg'])
for r in szotarak(REPO, FO):
    if r['szotar'] == 'BDB' and r['mezo'] == 'forditas_hu' and (r['jelentes_szam'].startswith('sz') or r['jelentes_szam'] == 'teljes'):
        cella[(FO, r['strong'], r['jelentes_szam'])] = (
            'szotar=BDB|strong=%s|entry_id=%s|jelentes_szam=%s|mezo=forditas_hu' % (r['strong'], r['entry_id'], r['jelentes_szam']),
            'forditas_hu', r['forditas_hu'])
sorok = []
for cs, st, sz, en, hu, all_, tanu in TETEL:
    for t, par in ((EN, en), (FO, hu)):
        if par is None:
            if en is None and hu is None and t == EN:
                sorok.append([cs, all_, 'kód', '%s sz%d' % (st, sz), '—', '—', '—', '—', tanu, '—'])
            continue
        # a magyar szöveg szakaszonként („sz27”) vagy az egész szócikkre egy cellában („teljes”) áll
        kulcs, mezo, s = cella.get((t, st, 'sz%d' % sz) if t == FO else (t, st, sz)) or cella[(t, st, 'teljes')]
        par = (alakja(s, par[0]), par[1])
        if '\ufb2a' in par[0]:                # a cella a sin/sín összetett betűit használja
            par = (par[0], unicodedata.normalize('NFD', par[1]).replace('\u05e9\u05c1', '\ufb2a'))
        db = s.count(par[0])
        a = all_ if db == 1 else 'már kész' if par[1] and par[1] in s else 'nem illik (%d)' % db
        sorok.append([cs, a, t, kulcs, mezo, db, par[0], par[1] or '(törlés)', tanu, cella_hash(s)])
ir('kivetelek.tsv', 'BDB: H8085, H8415, H6340, H3334, H0423 és a hét kódbeli kivétel', ['csoport', 'allapot', 'tabla', 'kulcs', 'mezo', 'ma_hanyszor',
   'regi', 'uj', 'tanu_es_indok', 'cella_hash'], sorok, 'kivetelek.py (kézi ítélet) + ' + ', '.join(
       '%s@%s' % (r, fajl_hash(REPO, r)[:12]) for r in (EN, FO, 'konkordancia/TAHOT_kivonat.tsv')))
for s in sorok:
    print(s[0], '|', s[1], '|', s[2][5:16], s[3][:60], s[5], s[6], '→', s[7])
