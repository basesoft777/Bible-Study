#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Teszt-segéd (F241-KI23.9): a szerkesztő döntése szerint nyers alakra állított, nyitott BDB-cserék
(`naplok/BEOLVASZTAS/bdb_pr/nyitott_cserek.tsv`). A rögzített tesztminták ehhez mérnek: a listán álló csere a szövegben a
`mai_alak`-kal áll, minden más javítás a javított alakkal. A lista változhat: darabszám és tétel nincs beégetve."""
import collections
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

NYITOTT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       'naplok', 'BEOLVASZTAS', 'bdb_pr', 'nyitott_cserek.tsv')

# F241-KI23.5: a nyitott lista (befagyott napló) azon sorai, amelyek helyét a `bdb_igehely/csere/ki23_5.tsv` átírta.
# (nyelv, strong, szakasz, a lista mai_alak-ja, az új alak a cellában, az eltűnt alak, még nyitott-e, a csere fájlsora)
# A nem nyitott sor kikerül a nyitott listából (nincs rá mentesség); a nyitott a `mai_alak` helyén az új alakot viseli.
KI235 = (
    ('angol', 'H0220', '2', '(כלבֿהמה)',
     '(כל־בהמה)', '(כלבֿהמה)', False, '4931'),
    ('angol', 'H4136', '9', 'אלמֿול וְאַליִֿרְעוּ, Josh 8:33',
     'אל־מול וְאַליִֿרְעוּ, Josh 8:33', 'אלמֿול', True, '3156'),
    ('angol', 'H8548', '8', 'Neh 10:35',
     'Neh 10:34', 'Neh 10:35', False, '1445'),
    ('magyar', 'H1961', 'teljes', '20:25;',
     '20:26;', '20:25;', False, '5650'),
    ('magyar', 'H4428', 'teljes', '14:7',
     '1Móz 36:31', '1Móz 14:7', False, '6366'),
    ('magyar', 'H6083', 'teljes', '1:7;',
     'Sof 1:17;', 'Sof 1:7;', False, '6739'),
    ('magyar', 'H4148', '4', 'חכמה ומ׳ Ez',
     'חכמה ומ׳ Péld 1:2', 'חכמה ומ׳ Ez', False, '6265'),
    ('magyar', 'H4306', '2', '1Krón',
     '2Krón 6:26', '1Krón 6:26', False, '6288'),
    ('magyar', 'H6213', '33', '17:28;',
     '2Sám 17:23;', '2Sám 17:28;', False, '6753'),
    ('magyar', 'H6213', '38', '4:36',
     '4Móz 4:26', '4Móz 4:36', False, '6756'),
    ('magyar', 'H3117', '24', '29:10',
     '29:20 (E)', '29:10', False, '5927'),
    ('magyar', 'H3117', '45', '20:2',
     'לַיּ׳ 30:2', 'לַיּ׳ 20:2', False, '5929'),
    ('magyar', 'H1004', '4', '1:7;',
     'Én 1:17;', 'Én 1:7;', False, '5499'),
    ('magyar', 'H3027', '7', '21:9',
     '3Móz 21:19', '3Móz 21:9', False, '5887'),
    ('magyar', 'H3027', '28', '11:4;',
     '11:14;', '11:4;', False, '5892'),
    ('magyar', 'H1980', '8', '23:17;',
     '1Sám 23:27;', '1Sám 23:17;', False, '5670'),
    ('magyar', 'H1980', '17', '14:3',
     'Hós 14:7', 'Hós 14:3', False, '5672'),
    ('magyar', 'H1980', '33', '29:8; קֹדֵר אֵלֵךְ',
     '29:3; קֹדֵר אֵלֵךְ', '29:8; קֹדֵר אֵלֵךְ', False, '5675'),
    ('magyar', 'H7725', '13', '15:9',
     'Jer 15:19', 'Jer 15:9', False, '7049'),
    ('magyar', 'H2091', '8', '28:29',
     '1Krón 28; 29 (Dávid', '1Krón 28:29', False, '5208'),
    ('magyar', 'H1320', '5', '1Kir',
     '2Kir 4:34', '1Kir 4:34', False, '5546'),
    ('magyar', 'H3789', '8', 'אֶתהָֿאָרֶץ Bír',
     'אֶת־הָאָרֶץ Józs', 'אֶתהָֿאָרֶץ', False, '6151, 6152'),
    ('magyar', 'H8337', '10', '29:27.',
     '2Krón 29:17.', '2Krón 29:27.', False, '7174'),
    ('magyar', 'H8415', '9', '2. 5. örvény (si vera lectio): הָאָרֶץ תְּהוֺמוֺת',
     '2. 5. örvény (si vera lectio): תְּהוֺמוֺת הָאָרֶץ', 'הָאָרֶץ תְּהוֺמוֺת', False, '9883'),
    ('magyar', 'H2574', '2', '47:48',
     'Ez 47; 48 is:', 'Ez 47:48', False, '5211'),
    ('magyar', 'H5518', '5', 'Ez',
     '2Móz 27:3', 'Ez 27:3', False, '6617'),
    ('magyar', 'H8213', '5', '16:9',
     'Péld 16:19', 'Péld 16:9', False, '7154'),
    ('magyar', 'H5619', '5', 'Ez',
     '2Móz 19:13', 'Ez 19:13', False, '6629'),
    ('magyar', 'H0819', '3', '32:23;',
     '33:23;', '32:23;', False, '5463'),
    ('magyar', 'H4726', '5', 'Ez',
     'Zak 13:1', 'Ez 13:1', False, '6408'),
    ('magyar', 'H5197', '7', '2Móz',
     'Ez 21:2', '2Móz 21:2', False, '6536'),
    ('magyar', 'H5377', '5', '1:7 [BDB: Abd 3:7]; אַליַֿשִּׁאֲךָ',
     '1:7 [BDB: Abd 3:7]; אַל־יַשִּׁאֲךָ', 'אַליַֿשִּׁאֲךָ', False, '8997'),
    ('magyar', 'H4803', '7', '9:20',
     'Ez 21:33, + Ez 21:20', 'Ezsd 9:20', False, '5088'),
    ('magyar', 'H6622', '2', '40:41',
     '1Móz 40; 41 (', '1Móz 40:41', False, '5213'),
    ('magyar', 'H8539', '3', '2Móz',
     'Préd 5:7', '2Móz 5:7', False, '7219'),
    ('magyar', 'H5456', '2', '44:46)',
     'Ézs 44; 46)', 'Ézs 44:46)', False, '5212'),
    ('magyar', 'H7689', '2', 'שַׂגִּיאכֹֿח 37:24.',
     'שַׂגִּיאכֹֿח 37:23.', '37:24', True, '9996'),
    ('magyar', 'H0220', '2', '(כלבֿהמה)',
     '(כל־בהמה)', '(כלבֿהמה)', False, '9978'),
    ('magyar', 'H8548', 'teljes', 'Neh 10:35',
     'Neh 10:34', 'Neh 10:35', False, '7223'),
)

# F241-KI23.7, a C utáni állapoton: a jellista (`bdb_jel/csere/rovidites_jel.tsv`) 11 nyitott helyen csak a rövidítőjelet tette a szó
# végére (a hely nyitva marad), a H6307 hamis „[…]” jele visszavonva (nem nyitott). Az új alak a cseresorokból levezetve, soronként
# igazolva: naplok/BEOLVASZTAS/foproba/VART_ERTEKEK.tsv. Az oszlopok a KI235-éi; az utolsó: lista és fájlsor.
KI237 = (
    ('angol', 'H3963', '2', 'וְל ׳חֹמֶרשְֿׂעֹרִים',
     'וְל׳ חֹמֶרשְֿׂעֹרִים', 'וְל ׳חֹמֶרשְֿׂעֹרִים', True, 'rovidites_jel.tsv 3067'),
    ('magyar', 'H3963', '2', 'וְל ׳חֹמֶרשְֿׂעֹרִים',
     'וְל׳ חֹמֶרשְֿׂעֹרִים', 'וְל ׳חֹמֶרשְֿׂעֹרִים', True, 'rovidites_jel.tsv 17221'),
    ('angol', 'H6133', '2', '׳ע גֵּר מִשְׁמַּחַת Leviticus 25:47',
     'ע׳ גֵּר מִשְׁמַּחַת Leviticus 25:47', '׳ע גֵּר מִשְׁמַּחַת Leviticus 25:47', True, 'rovidites_jel.tsv 5332'),
    ('angol', 'H6285', '5', 'פ ׳קֵדְמָה',
     'פ׳ קֵדְמָה', 'פ ׳קֵדְמָה', True, 'rovidites_jel.tsv 5500'),
    ('magyar', 'H6285', 'teljes', 'פ ׳קֵדְמָה',
     'פ׳ קֵדְמָה', 'פ ׳קֵדְמָה', True, 'rovidites_jel.tsv 11446'),
    ('angol', 'H8089', '2', '׳וְשׁ בְּכָלהַֿמְּדִינוֺת הוֺלֵךְ',
     'וְשׁ׳ בְּכָלהַֿמְּדִינוֺת הוֺלֵךְ', '׳וְשׁ בְּכָלהַֿמְּדִינוֺת הוֺלֵךְ', True, 'rovidites_jel.tsv 7565'),
    ('magyar', 'H8089', '2', '׳וְשׁ בְּכָלהַֿמְּדִינוֺת הוֺלֵךְ',
     'וְשׁ׳ בְּכָלהַֿמְּדִינוֺת הוֺלֵךְ', '׳וְשׁ בְּכָלהַֿמְּדִינוֺת הוֺלֵךְ', True, 'rovidites_jel.tsv 16498'),
    ('angol', 'H8611', '2', 'וְת ׳לְפָנִים',
     'וְת׳ לְפָנִים', 'וְת ׳לְפָנִים', True, 'rovidites_jel.tsv 8119'),
    ('magyar', 'H8611', '2', 'וְת ׳לְפָנִים',
     'וְת׳ לְפָנִים', 'וְת ׳לְפָנִים', True, 'rovidites_jel.tsv 17376'),
    ('magyar', 'H3372', 'teljes', '׳י (אלהיםׅ מלפני',
     'י׳ (אלהיםׅ מלפני', '׳י (אלהיםׅ מלפני', True, 'rovidites_jel.tsv 9806'),
    ('magyar', 'H8312', '3', '(׳שׂ), , ;',
     '(שׂ׳), , ;', '(׳שׂ), , ;', True, 'rovidites_jel.tsv 17001'),
    ('angol', 'H6307', '3', 'Arabic […]',
     'of Arabic geography), see', 'Arabic […]', False, 'h6307_visszavonas.md: bdb_pr-28193'),
    # a név szerinti engedéllyel törölt hamis magyar „[…]” jelek; az új alak a lista `uj` mezője
    ('magyar', 'H1639', '5', 'arab […]',
     'arab lenyel', 'arab […] lenyel', False, 'beolvaszto/nev_engedely/hu_hamis_jel.tsv (DT-F241dkz)'),
    ('magyar', 'H4985', '6', 'szír […]',
     'szír fent', 'szír […] fent', False, 'beolvaszto/nev_engedely/hu_hamis_jel.tsv (DT-F241dkz)'),
    ('magyar', 'H7549', '2', 'szír […]',
     'szír alább', 'szír […] alább', False, 'beolvaszto/nev_engedely/hu_hamis_jel.tsv (DT-F241dkz)'),
    ('magyar', 'H8288', '2', 'arab […]',
     'arab fent', 'arab […] fent', False, 'beolvaszto/nev_engedely/hu_hamis_jel.tsv (DT-F241dkz)'),
)
# F241-KU28.7: a Sefariával helyben igazolt 14 javítás a nyitott helyet is rendbe tette: nem nyitott többé
KU287 = (
    ('magyar', 'H2022', 'teljes', 'הָרִים,;',
     'הָרִים, הֲרָרִים;', 'הֲרָרִים הָרִים,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-07895'),
    ('magyar', 'H6285', 'teljes', 'נ֫גְבָּה)',
     'פ׳ נֶגֶב (נֶ֫גְבָּה)', 'פ נ֫גְבָּה) ׳ֶ נֶגֶב', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-09350'),
    ('magyar', 'H2315', '2', 'חדר,;',
     'חדר, חדרת;', 'חדרת חדר,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-07992'),
    ('magyar', 'H7227', '2', 'רֹב,;',
     'רֹב, רָב־;', 'רָבֿ רֹב,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-09753'),
    ('magyar', 'H0352', '6', 'אֵילָיו,;',
     'אֵילָיו, אֵלָיו;', 'אֵלָיו אֵילָיו,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-07338'),
    ('magyar', 'H1932', '3', 'הוּא,;',
     'הוּא, הִיא;', 'הִיא הוּא,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-07772'),
    ('magyar', 'H2292', '2', 'חגי,;',
     'חגי, חגת;', 'חגת חגי,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-07984'),
    ('magyar', 'H2336', '5', 'מְעָרוֺת,;',
     'מְעָרוֺת, סְלָעִים, צְרִחִים, בֹּרוֺת;', 'בֹּרוֺת צְרִחִים, סְלָעִים, מְעָרוֺת,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-08002'),
    ('magyar', 'H0171', '2', 'אהלבעל,;',
     'אהלבעל, אהלמלך;', 'אהלמלך אהלבעל,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-07295'),
    ('magyar', 'H0485', '2', 'אֲלֻמִּים,;',
     'אֲלֻמִּים, אֲלֻמֹּתֵיכֶם;', 'אֲלֻמֹּתֵיכֶם אֲלֻמִּים,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-07401'),
    ('magyar', 'H5920', '4', 'עָלָו,;',
     'עָלָו, עָלֶיהָ;', 'עָלֶיהָ עָלָו,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-09207'),
    ('magyar', 'H5920', '23', 'מלך,;',
     'מלך, הפקיד;', 'הפקיד מלך,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-09197'),
    ('magyar', 'H5698', '2', 'לֵאָה,;',
     'לֵאָה, רָחֵל;', 'רָחֵל לֵאָה,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-09106'),
    ('magyar', 'H2085', '2', 'זג,;',
     'זג, זוג;', 'זוג זג,;', False, 'sef_opus_bdb/naplo.tsv sef_opus_bdb-07914'),
)
ATIRT = KI235 + KI237 + KU287


def cserek(nyelv):
    """{(strong, szakasz): [sor-dict]} a nyitott listából; `nyelv`: „angol” | „magyar”."""
    with open(NYITOTT, encoding='utf-8', newline='') as f:
        s = [x.rstrip('\r') for x in f.read().split('\n') if x and not x.startswith('#')]
    fej = s[0].split('\t')
    ki = collections.defaultdict(list)
    atirt = {(x[0], x[1], x[2], x[3]): x for x in ATIRT}
    if len(atirt) != len(ATIRT):
        raise AssertionError('KI235, KI237, KU287: ismételt sor')
    talalt = set()
    for x in s[1:]:
        d = dict(zip(fej, x.split('\t')))
        if d['nyelv'] != nyelv:
            continue
        k = (nyelv, d['strong'], d['szakasz'], d['mai_alak'])
        if k in atirt:
            talalt.add(k)
            if not atirt[k][6]:
                continue
            d['mai_alak'] = atirt[k][4]
        ki[(d['strong'], d['szakasz'])].append(d)
    elavult = sorted(k for k in atirt if k[0] == nyelv and k not in talalt)
    if elavult:
        raise AssertionError('KI235, KI237, KU287: nincs ilyen sor a nyitott listában: %r' % elavult)
    return ki


def javitott_valtozatok(szoveg, lista):
    """A cella szövege a nyitott cserékkel visszaírva (a helyet a lista nem rögzíti, ezért két változat: cserénként az első, ill.
    minden előfordulás). Arra való, hogy egy javított alak hiányát a nyitott lista magyarázza-e."""
    egy = mind = szoveg
    for d in sorted(lista, key=lambda d: -len(d['mai_alak'])):
        egy = egy.replace(d['mai_alak'], d['elvetett_alak'], 1)
        mind = mind.replace(d['mai_alak'], d['elvetett_alak'])
    return (egy, mind)


def mai_alakban(alak, lista):
    """A javított alak, benne a nyitott helyek a `mai_alak`-kal (ha a lista egyik eleme sem érinti, változatlan)."""
    for d in lista:
        if d['elvetett_alak'] and d['elvetett_alak'] in alak:
            alak = alak.replace(d['elvetett_alak'], d['mai_alak'])
    return alak
