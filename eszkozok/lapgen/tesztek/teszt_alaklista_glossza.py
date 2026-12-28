"""DT-F241tmj/tm11: az alaklistával nyíló BDB-szakasz glosszája (C–H csoport) és a gondolatjeles tartalék kapuja.

A tesztek a javítás nélkül buknának: a `szotari_glossza.alaklista_utani_glossza`, az igehely/egyenlőségjel utáni
előtag-levágás és a gondolatjeles tartalék zárójel- és nyelvtani-alak kapuja a javítás előtt nem létezett. A szövegek az
`adat/bdb_szakasz_hu.tsv` sorainak (B78 után) rövidített, szó szerinti részletei.
"""
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import szotari_glossza as S  # noqa: E402
from lapgen.bemenet import kartya as K  # noqa: E402
from lapgen.bemenet import kartya_lap as KL  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')


class AlaklistaGlossza(unittest.TestCase):
    def test_igehely_utan(self):    # C, H3615/23
        hu = 'Pu`al perfectum 3. többes szám כָּלּוּ Zsolt 72:20 befejeztetni, véget érni; imperfectum 3. hímnemű többes szám וַיְכֻלּוּ 1Móz 2:1 elkészíttetni (P).'
        self.assertEqual(KL._szakasz_glossza('Pu`al', None, hu, False), 'befejeztetni, véget érni')

    def test_pontosvesszo_es_kotojel(self):    # C, H0270/4
        hu = 'Niph`al perfectum 3. többes szám נאֹחֲזוּ Józs 22:9; imperativus הֵאָֽחֲזוּ 34:10; participium נֶאֱחָז 1Móz 22:13; — megfogatik 1Móz 22:13.'
        self.assertEqual(S.alaklista_utani_glossza('Niph`al', hu), 'megfogatik')

    def test_nem_glossza_marad_ures(self):
        # csak alaklista (H0006/3): nincs jelentés
        self.assertIsNone(S.alaklista_utani_glossza('Qal', 'Qal perfectum ׳א 4Móz 21:30 és máshol; אָֽבְדוּ Zsolt 10:16 + stb.; imperfectum יאֹבַד Jób 3:3'))
        # kettősponttal bevezetett magyarázat, idézett mondat, ragozott alak
        # a használati leírás („kölcsönös értelemben:”) nem glossza, de a kettőspont utáni meghatározás igen (F241-D20, G4)
        self.assertEqual(S.alaklista_utani_glossza('Niph`al', 'Niph`al perfectum נִדְבְּרוּ Mal 3:16; kölcsönös értelemben: beszélni egymással, társalogni, Mal 3:16'),
                         'beszélni egymással, társalogni')
        self.assertIsNone(S.alaklista_utani_glossza('Qal', 'Qal perfectum נִכְסָ֑תָּה Dán 5:10 beiktattam királyomat'))
        self.assertIsNone(S.alaklista_utani_glossza('Qal', 'Qal participium רֹכֵב Bír 5:10 majdnem = a kánaániták földje'))

    def test_egyenlosegjel_es_igehely_elotag(self):    # D H0310/17, E H1121/5
        self.assertEqual(S.bdb_olvasoi_glossza('c.', None, 'c. עַלאַֿחֲרֵי Ez 41:15 mellett, valaminek a hátánál.'), 'mellett, valaminek a hátánál')
        self.assertEqual(S.bdb_olvasoi_glossza('b.', None, 'b. דֹדֵיהֶן בְּנֵי = unokatestvérek 4Móz 36:11.'), 'unokatestvérek')
        self.assertIsNone(S.bdb_olvasoi_glossza('d.', None, 'd. דִּי עַל Dán 3:19 nem kötőszó, hanem azt jelenti: azon felül, ami ...'))

    def test_hebrew_elotag_bovitve_es_leiro(self):    # F H4100/23, H H5750/6
        self.assertEqual(S.bdb_olvasoi_glossza('a.', None, 'a. בַּמָּה_9, בַּמֶּה_19 miben ? 2Móz 22:26; Bír 16:5'), 'miben ?')
        self.assertEqual(S.alaklista_utani_glossza('a.', 'a. (a) a folytatódást, kitartást kifejezve, rendszerint a múltban: még, mindig, 1Móz 18:22'), 'még, mindig')


class GondolatjelKapu(unittest.TestCase):
    def test_zarojelben_allo_gondolatjel(self):    # H9003/15
        hu = ('A בְּ az állítmányt vezeti be (a Beth essentiae, — gyakori az arabban: Qor 2:79 és Isten nem hívők '
              '[vö. a francia en — en honnête homme]; l. W^AG ii. § 56 a): tudniillik')
        self.assertIsNone(K.gondolatjel_utani_glossza(hu))

    def test_nyelvtani_alak_nem_jelentes(self):    # H4672/25
        hu = '2. nőnemű egyes szám נִמְצָאַיִךְ Ézs 22:3; נִמְצָאוֺת 1Móz 19:15; Bír 20:48; — a Qal szenvedő alakja, megtalálják:'
        self.assertIsNone(K.gondolatjel_utani_glossza(hu))
        self.assertIsNone(KL._szakasz_glossza('2', None, hu, False))

    def test_valodi_jelentes_megmarad(self):
        self.assertEqual(K.gondolatjel_utani_glossza('Qal perfectum גָּדַר Jób 19:8; — befal, elzár; ...'), 'befal, elzár')


class PontcimGyokerokok(unittest.TestCase):
    """F241-D20, `pontcim` ok: a BDB-szakaszglossza szabályai (G1–G4 és a „fordított” osztály). A szövegek az
    `adat/bdb_szakasz_hu.tsv` sorainak rövidített, szó szerinti részletei; az elvárt érték a `pontcim_itelet.tsv` glosszája."""

    # G1: a gondolatjel utáni kivágás a héber betűnél, igehelynél, számjegynél áll meg; a szakaszszám-jel ugorható; a csonka
    # záró tag („amelyet בְּ követ”) elmarad; a mondatközi („és — uralkodott helyette”) és a törzsnévre utaló gondolatjel nem glossza
    def test_g1_heber_es_igehely_elott(self):    # H0270/3
        hu = ('Qal perfectum אָחַז 2Móz 15:14; imperfectum יאֹחֱזוּךְ Jer 13:21, stb.; — mint ׳פ gutturális וַיֶּאֱחֹז Bír 16:3; '
              'participium; — megragad, megfog, amelyet בְּ követ 1Móz 25:26; 2Móz 4:4')
        self.assertEqual(K.gondolatjel_utani_glossza(hu), 'megragad, megfog')

    def test_g1_szakaszszam_es_zaro_tag(self):    # H1121/3, H3925/3
        self.assertEqual(K.gondolatjel_utani_glossza('Qal perfectum בֵּן 1Móz 4:25 és máshol, stb.; — 1 fiú, fiúgyermek, asszonytól született 1Móz 4:25; 16:11'),
                         'fiú, fiúgyermek, asszonytól született')
        self.assertEqual(K.gondolatjel_utani_glossza('Qal perfectum לְמוּדֵי 1Krón 5:8; — tanul valamit, tárgyesettel 5Móz 5:1; Zsolt 119:7'),
                         'tanul valamit')

    def test_g1_nem_glossza_marad_ures(self):    # H4191/5, H3885/16
        self.assertIsNone(K.gondolatjel_utani_glossza('Qal imperfectum 1Móz 36:33 és meghalt, és — uralkodott helyette 1Móz 36:34'))
        self.assertIsNone(K.gondolatjel_utani_glossza('Hiph`il perfectum הֲלִינֹתֶם 4Móz 14:29; — zúgolódik = Niph`al, amelyet על követ 17:3 (E)'))

    # G2: az alaklista ciklusa átlép a `Kt`/`Qr`, `N-szer`, szögletes zárójelen, a vonzatmegjegyzésen; a „tárgyesettel” előtag ugorható
    def test_g2_elotag_es_vonzat(self):    # H0270/5, H2734/11
        self.assertEqual(S.alaklista_utani_glossza('Pi`el', 'Pi`el participium מְאַחֵז Jób 26:9 tárgyesettel körülzár, beborít (így asszír Dl^W, 294. o.), bezár).'),
                         'körülzár, beborít')
        self.assertEqual(S.alaklista_utani_glossza('Niph`al', 'Niph`al perfectum נִחֲרוּֿ amelyet בְּ követ Én 1:6 (Bö^ii. 379 De Kö^1. 551 szerint) haragszik valakire; participium'),
                         'haragszik valakire')

    def test_g2_szer_es_kettospont_a_vegen(self):    # H2505/27, H5221/5
        self.assertEqual(S.alaklista_utani_glossza('Hiph`il', 'Hiph`il perfectum הֶחֱלִיק Zsolt 36:3; participium מַחֲלִיק Péld 28:23 2-szer; simává tesz:'), 'simává tesz')
        self.assertEqual(S.alaklista_utani_glossza('Pu`al', 'Pu`al perfectum נֻכָּ֑תָה 2Móz 9:31; 3. többes szám נֻכּוּ 9:32 (J), mindkettő: leveretni a jégeső által.'),
                         'leveretni a jégeső által')

    def test_g2_zarojeles_megjegyzes_a_glossza_resze(self):    # H5157/12
        self.assertEqual(S.alaklista_utani_glossza('Hithpa`el', 'Hithpa`el infinitivus הִתְנַחֵל 32:18; földet (tárgyeset) magáénak vesz, 33:54; 34:13 (P)'),
                         'földet (tárgyeset) magáénak vesz')

    # G3: az alakcímke-sorozat (+ héber alak) után közvetlenül álló meghatározás
    def test_g3_alakcimke_utan(self):    # H0441/4, H0631/11, H1730/5, H6381/7
        self.assertEqual(S.alaklista_utani_glossza('2.', '2. hímnemű főnév barát, bizalmas Zsolt 55:14 (|| מְיֻדָּע) Mik 7:5'), 'barát, bizalmas')
        self.assertEqual(S.alaklista_utani_glossza('Niph`al', 'Niph`al perfectum fogságba esik אֻסְּרוּ Ézs 22:3; אֻסָּ֑רוּ'), 'fogságba esik')
        self.assertEqual(S.alaklista_utani_glossza('Qal', 'többes szám elvont szerelem Péld 7:18; Én 1:2,'), 'elvont szerelem')
        self.assertEqual(S.alaklista_utani_glossza('Qal', 'participium főnévként csodálatos dolgok Jób 37:14 (Isten tettei),'), 'csodálatos dolgok')

    # G4: az egyenlőségjel és a kettőspont utáni meghatározás
    def test_g4_egyenlosegjel(self):    # H6106/5, H1323/16
        self.assertEqual(KL._szakasz_glossza('b.', None, 'b. ׳ע + בָּשָׂר = test, Jób 2:5, többes szám = testalkat Jer 20:9', False), 'test')
        self.assertEqual(KL._szakasz_glossza('4', None, '4 többes szám = falvak, város neve után, וּבְכָלבְּֿנֹתֶיהָ 4Móz 21:25', False), 'falvak')
        # az igehely után álló egyenlőségjel nem a szakasz meghatározása
        self.assertIsNone(S.egyenlosegjel_utani_glossza('Qal', 'Qal perfectum אָחַז Jer 13:21 = gyermeket szülni, stb.'))

    def test_g4_kettospont(self):    # H1696/5, H7392/7
        self.assertEqual(S.alaklista_utani_glossza('Qal', 'Qal participium רֹכֵב stb., főnévként, lovas: אֲתֹנוֺת Bír 5:10'), 'lovas')

    # a névelővel nyíló, igehely utáni meghatározás (G5): a főnévi csoport glossza, az -ról/-ről használati leírás nem
    def test_g5_nevelovel_nyilo_meghatarozas(self):    # H0319/5, H4325/18
        hu = 'c. ׳א הַגּוֺיִם Jer 50:12 a nemzetek utolsó, leghátsó (Babilonról), szemben a הגוים ראשׁית szóval Ámós 6:1'
        self.assertEqual(KL._szakasz_glossza('c.', None, hu, False), 'a nemzetek utolsó, leghátsó')
        self.assertIsNone(KL._szakasz_glossza('c.', None, 'c. שְׁאוֺן מַיִם Ézs 17:12-13, a rohanó népekről.', False))

    # „fordított”: nem-jelentés szó, nyelvtani megjegyzés vagy igehely-fordítás nem lehet glossza (az üres jobb a hamisnál)
    def test_forditott_igehely_forditas_ures(self):    # H3198/13, H7462/21, H8085/37
        self.assertIsNone(KL._szakasz_glossza('Niph`al', None, 'Niph`al imperfectum וְנִוָָּֽכְחָה Ézs 1:18 jöjjetek hát és vitatkozzunk együtt; participium', False))
        self.assertIsNone(KL._szakasz_glossza('Qal', None, 'Qal imperativus וּרְעֵה Zsolt 37:3 ápold a hűséget (Hup-Now RV Che Du Dr); > táplálkozz', False))
        self.assertIsNone(KL._szakasz_glossza('Pi`el', None, 'Pi`el imperfectum וַיְשַׁמַּע 1Sám 15:4 hallatott a néppel (tárgyeset), hogy meghallja', False))

    def test_forditott_nem_jelentes_szo(self):
        for g in ('talán', 'valószínűleg csonka tulajdonnév', 'és máshol', 'összesen 142-szer', 'teljesen kétséges', 'többnyire folyamokról értik',
                  'ismertem őt', 'ifjúságom vétkei', 'elűzik, mint a hegyek pelyváját'):
            self.assertTrue(S.versfordites_gyanus(g), g)
        for g in ('megragad, megfog', 'kihúzatik, eltávolíttatik', 'a szövetség ládája', 'szertartásilag tiszta', 'átszúrt, halálosan megsebesített',
                  'felemeltetnek, a szarvakról', 'próféta', 'időtartam mértékeként', 'elsüllyesztetnek', 'kimérik, mint árat'):
            self.assertFalse(S.versfordites_gyanus(g), g)

    def test_gazda_javitasai(self):
        # jövő idejű versfordítás (H2490/33), az önálló „hogy” kötőszó-glossza (H1768/11), a forrás által vitatott „=” (H6106/8)
        self.assertTrue(S.versfordites_gyanus('szorongani fognak egy keveset a teher miatt'))
        self.assertFalse(S.versfordites_gyanus('hogy'))
        self.assertTrue(S.versfordites_gyanus('hogy felhasználja őket'))
        self.assertIsNone(S.egyenlosegjel_utani_glossza('e.', 'e. egyes szám = külső test JSir 4:7 Ew Th és mások, de kétséges; '
                                                                 'Bi Bu a korall csontjai'))

    def test_tartalek_nyelvtani_megjegyzes(self):
        self.assertTrue(S.versfordites_gyanus('határozószóként', tartalek=True))
        self.assertFalse(S.versfordites_gyanus('határozószóként', tartalek=False))     # a régi (nem tartalék) ágban ez már előfordult

    # a záró tisztító (F241-D20, `pontcim` kör, S1-lelet): a jelentés után vesszővel folytatódó nyelvtani/használati tag elmarad
    def test_zaro_tisztito_farok(self):
        for nyers, vart in (('kíván, alanya rendszerint', 'kíván'), ('hosszú, alany', 'hosszú'), ('ugrik, átugrik tárgyesettel', 'ugrik, átugrik'),
                            ('felnyal (utána tárgyesettel)', 'felnyal'), ('ömlik, esőről', 'ömlik, esőről'), ('betörni, suffixum követi', 'betörni'),
                            ('uralkodók, hatalmasok, ||', 'uralkodók, hatalmasok'), ('megvilágosodni a hajnalról', 'megvilágosodni'),
                            ('őröl, asszonyi munka, tárgyesettel, malomkövekkel', 'őröl, asszonyi munka'),
                            ('gerundivum, dicsérendő, dicséretre méltó', 'dicsérendő, dicséretre méltó'), ('főnév kereskedő, árus', 'kereskedő, árus'),
                            ('leselkedők id quod', 'leselkedők'), ('a földről, süllyed', 'a földről, süllyed'),
                            ('beültetnek, képletesen, = megalapíttatnak', 'beültetnek, képletesen, = megalapíttatnak'),
                            ('kiszolgáltatva, kirendelve (harcosokról)', 'kiszolgáltatva, kirendelve (harcosokról)')):
            self.assertEqual(S.zaro_tisztito(nyers), vart, nyers)
        self.assertIsNone(S.zaro_tisztito('id quod'))

    def test_tartalek_nyelvtani_szo_ures(self):    # H1624/6, H2363/4, H5956/3, H0888/3, H3569/3, H3039/5
        hu = 'Qal imperfectum 3. hímnemű egyes szám יֵלֶךְ Gen 1:1 apokopéval, stb.'
        for g in ('apokopéval', 'cstr', 'coh', 'személytelenül', 'a főnévvel egyeztetve', 'elvont főnévként', 'rokon értelmű', 'ritkán', 'személy'):
            self.assertTrue(S.versfordites_gyanus(g, tartalek=True), g)
        for g in ('kíván', 'a nemzetek utolsó, leghátsó', 'elvont szerelem', 'megbetegít, az igével rokon értelmű'):
            self.assertFalse(S.versfordites_gyanus(g, tartalek=True), g)

    def test_versforditas_visszahato_birtokos_szam(self):    # H2614/3, H2616/3, H3584/3, H8192/4, H7971/21, H7604/10, H0974/11
        for g in ('megfojtotta magát', 'kedvesnek mutatod magad', 'testem lesoványodott (elfogyott) a kövérségtől', 'csontjai szabaddá váltak',
                  'leveleket küldtek', 'a városnak 100 marad', 'a próba megtörtént', 'leborul előtte', 'bőröm után'):
            self.assertTrue(S.versfordites_gyanus(g), g)
        for g in ('megbetegíti magát', 'felemeli magát, mint az oroszlán', 'akik idegen feleséget vettek', 'hazatért számkivetettek',
                  'a Qal 2 passzívja', 'a 15. osztály papja'):
            self.assertFalse(S.versfordites_gyanus(g), g)

    # a fordított-szűrő szűkítése (az Opus-minősítő „elveszett” osztálya): a valódi glossza nem esik ki
    def test_forditott_szuro_szukitese(self):    # H2388/44, H8127/3, H3588/25, H3808/20, H9000/9, H4672/12, H7639/3, H1984/10, H2747/3, H4217/3
        for g in ('fog vagy tart valamit', 'fog', 'hogy ha', 'és nem', 'és pedig', 'És, amely összekapcsol szavakat', 'teljesen kiderít, kutat',
                  'valószínűleg ablakrács', 'többnyire dicsér', 'talán szövet, szőnyeg', 'vésőeszköz, amellyel Áron megformálta',
                  'fazekasáru, a fazekas formálta', 'napkelte mindig az égbolt tájáról', 'valószínűleg Jabboktól délre'):
            self.assertFalse(S.versfordites_gyanus(g), g)
        for g in ('talán', 'talán körülzár', 'teljesen kiűzte a zsidókat', 'mégis fel fogják', 'szorongani fognak egy keveset'):
            self.assertTrue(S.versfordites_gyanus(g), g)

    def test_szakasz_glossza_tartalek_tovabblep(self):    # H2836/3: a szűrő által elutasított gondolatjeles jelölt után az alaklista-ág ad glosszát
        hu = ('Qal perfectum ׳ח 5Móz 7:7 összesen 4-szer; חָֽשְׁקָה 1Móz 34:8; — ragaszkodik, csak átvitt értelemben = szeret, egy nőt בְּ követ 1Móz 34:8')
        self.assertEqual(KL._szakasz_glossza('Qal', None, hu, False), 'ragaszkodik')

    # `pontcim` 3. kör (a maradék romlás szűkítéssel): a záró tisztító igei vagy „azaz”-os tagot nem vág, a nem-jelentés előtag a
    # glosszát nem dobja, a tartalék-ág idézett példa-szava nem glossza
    def test_zaro_tisztito_nem_vag_igei_es_azaz_tagot(self):    # A1: H4390/18, H1826/7, H1819/3, H3932/3, H7114/8, H1644/5, H3932/4
        for nyers, vart in (('megtöltött, azaz drágakövekkel kirakott', 'megtöltött, azaz drágakövekkel kirakott'),
                            ('elnémíttatik, azaz elpusztíttatik', 'elnémíttatik, azaz elpusztíttatik'),
                            ('hasonló, hasonlít', 'hasonló, hasonlít'),
                            ('gúnyol, kigúnyol, csúfra tart, Jeruzsálemről, amint diadalmaskodik az ellenségen',
                             'gúnyol, kigúnyol, csúfra tart, Jeruzsálemről, amint diadalmaskodik az ellenségen'),   # a régi lapon is így (lapi mérés)
                            ('aratni, a termés tárgyesetével', 'aratni'),
                            ('kiűzni, elűzni, a Hexateuchban mind J E, beleértve', 'kiűzni, elűzni'),
                            ('nép, amelynek nyelve dadogó', 'nép, amelynek nyelve dadogó')):
            self.assertEqual(S.zaro_tisztito(nyers), vart, nyers)

    def test_elotag_nem_dobja_a_glosszat(self):    # A2: H1659/3, H3803/5, H4864/10, H0947/5, H1801/3
        for g in ('ua., tapogatózni, valami után tapogatózni', 'kétséges, koronákat vet ki'):
            self.assertFalse(S.versfordites_gyanus(g, tartalek=True), g)
        self.assertFalse(S.versfordites_gyanus('talán általánosabban is, ajándék, adomány elöljárótól'))
        self.assertTrue(S.versfordites_gyanus('talán általánosabban is'))
        hu = 'Qal participium דּוֺלֵג Sof 1:9 ugráló, névelővel az ugráló עלהַֿמִּפְתָּן; ᵐ5 1Sám 5:5 ὑπερβαίνοντες'
        self.assertEqual(KL._szakasz_glossza('Qal', None, hu, False), 'ugráló, névelővel az ugráló')
        hu = 'Hithpolel participium nőnemű מִתְבּוֺסֶסֶת Ez 16:6, 22 — a csecsemő tagjainak vak mozgásairól, kirúg (erre-arra), átvitt értelemben Jeruzsálemről.'
        self.assertEqual(KL._szakasz_glossza('Hithpolel', None, hu, False), 'a csecsemő tagjainak vak mozgásairól, kirúg')

    def test_zarojel_a_kifejezes_kozepen(self):    # H4842/5, H5127/7, H1641/7: a rövid zárójeles megjegyzés elmarad, a folytatás a glossza része
        for jel, hu, vart in (('2', '2 ׳בְּמ 2Krón 16:14 kenőcstartóban (?), vagy kenőcskeverékként.', 'kenőcstartóban, vagy kenőcskeverékként'),
                              ('4', '4 ׳נ עַלסֿוּס Ézs 30:16 repül (a támadásra) lovon.', 'repül lovon'),
                              ('Hithpo`el', 'Hithpo`el מִתְגּוֺרֵ֑ר סַעַר Jer 36:23 egy (söprő) zúgó forgószél (|| 23:19 מִתְחוֺלֵל áll).', 'egy zúgó forgószél')):
            self.assertEqual(KL._szakasz_glossza(jel, None, hu, False), vart)

    def test_idezett_pelda_nem_glossza(self):    # B: H5301/5, H7096/5, H2232/15, H2696/3, H1602/5, H6617/4, H5640/7, H4105/4
        for jel, hu in (('Pu`al', 'Pu`al perfectum נֻמָּ֑ח לֹא אֵשׁ Jób 20:26 tűz, amelyet nem fújt (semmilyen emberi lehelet). Így talán 4Móz 21:30 is'),
                        ('Hiph`il', 'Hiph`il perfectum 3. többes szám הִקְצוּ 3Móz 14:41, tárgyesettel por; infinitivus constructus הִקְצוֺת 14:43'),
                        ('e.', 'e. יִקְצֹ֑רוּ בְּרִנָּה בדמעה הזרעים Zsolt 126:5 a szenvedés metaforája, amelyet öröm követ.'),
                        ('a.', 'a. חֶצְרוֺן Józs 15:3 hely Júda legszélső déli részén, + אַדָּ֫רָה = חֲצַראַֿדָּר (l. ott) 4Móz 34:4.'),
                        ('Niph`al', 'Niph`al גִּבּוֺרִים מָגֵן נִגְעַל 2Sám 1:21 a hősök pajzsa bemocskolódott RVm VB Kirkp. de < elvettetett, elhajíttatott (utálattal) Dr'),
                        ('Hithpa`el', 'Hithpa`el imperfectum 2. hímnemű egyes szám תִּתְמַּתָּ֑ל עִקֵּשׁ עִםֿ Zsolt 18:27 a csavarttal csavarosan bánsz = 2Sám 22:27'),
                        ('Pi`el', 'Pi`el perfectum 3. többes szám suffixummal סִתְּמוּם 1Móz 26:16; imperfectum וַיְסַתְּמוּם 26:18, mindkettő kutak teljes betömésére (R^JE).'),
                        ('2.', '2. hímnemű a hamis próféta Semája őse Neh 6:10.')):
            self.assertIsNone(KL._szakasz_glossza(jel, None, hu, False), hu)

    def test_ures_tisztitas_a_regi_ertek_marad(self):    # B: a vesszővel záruló szó, amelyet nem mellékmondat követ, valódi glossza (H0954/8, H8610/7)
        hu = 'Hiph`il 1. הֱבִישׁוֺתָ Zsolt 44:8; imperfectum תָּבִישׁוּ 14:6; megszégyenít, participium מֵבִישׁ Péld 10:5'
        self.assertEqual(S.alaklista_utani_glossza('Hiph`il 1.', hu), 'megszégyenít')

    # a gazda 3. körös szabályai (pontcim, 0 romlás a régi laphoz)
    def test_pelda_farok_ragos_tag(self):
        hu = 'Qal perfectum גָּדַע JSir 2:3; — levág, kettévág, botot Zak 11:10, 14; metaforikusan'
        self.assertEqual(KL._pelda_farok_le('levág, kettévág, botot', hu), 'levág, kettévág')
        # a rag nélküli szinonima marad (H1197/19)
        hu2 = 'Niph`al participium נִבְעָרָ֑ה Ézs 19:11; — balga, esztelen 19:11 (עצה)'
        self.assertEqual(KL._pelda_farok_le('balga, esztelen', hu2), 'balga, esztelen')

    def test_hivatkozo_mondat(self):
        hu = 'infinitivus לְדַאֲבָה Jer 31:12; — 31:25-ben דָּֽאֲבָה נֶפֶשׁ áll, éhségről (|| עֲיֵפָ֑ה נֶפֶשׁ)'
        self.assertTrue(KL._hivatkozo_mondatban('áll', hu))

    def test_tobbnyire_elotag_utan(self):
        self.assertEqual(KL._elotag_utani_glossza('többnyire a személy tárgyesetével összegyűjt, egybehív, +'), 'összegyűjt, egybehív')
        self.assertEqual(KL._elotag_utani_glossza('többnyire az eljövendő időtartamról, jövőbeli kor'), 'jövőbeli kor')
        self.assertIsNone(KL._elotag_utani_glossza('többnyire folyamokról értik'))
        self.assertIsNone(KL._elotag_utani_glossza('többnyire többes számban'))

    # a külső bírálat (#1224) tételei
    def test_kulso_biralat(self):
        self.assertEqual(K.gondolatjel_utani_glossza('Niph`al participium נִלְעַג Ézs 33:19; — nép, amelynek nyelve dadogó Ézs 33:19'),
                         'nép, amelynek nyelve dadogó')                                                    # 2.
        self.assertFalse(S.versfordites_gyanus('a víz felett'))                                             # 3.
        self.assertEqual(K.gondolatjel_utani_glossza('Qal perfectum אָרוֺן 1Sám 4:3; — a szövetség ládája; — láda 2Kir 12:10'),
                         'a szövetség ládája')                                                             # 4.
        self.assertIsNone(K.gondolatjel_utani_glossza('Qal 3:5; — az értelemről vö 1Kir 3:9'))             # 4. (vonzat, rövidítés)
        self.assertEqual(KL._pelda_farok_le('keres, kutat', 'Pi`el perfectum בִּקֵּשׁ; — keres, kutat Zsolt 1:1'), 'keres, kutat')  # 5.
        self.assertEqual(S.zaro_tisztito('letérni az útról'), 'letérni az útról')                          # 6.
        self.assertFalse(KL._zarojelnel_csonka('a város', 'a város (falai) mellett 1Sám 5:1; — a város 2Sám 3:4'))  # 7.
        # 12.: a tartomány a héber és a fölötte álló nem latin jeleket ütközőként fedi (a felbontott „יִ” literál helyett explicit)
        self.assertTrue(re.search(r'[֐-ﭏ]', 'Ζαρε ᵐ5') is not None)

    def test_birtokos_nevmassal(self):
        self.assertFalse(S.versfordites_gyanus('az én dicsőségem, költőien a tisztesség székhelye a belső emberben'))
        self.assertTrue(S.versfordites_gyanus('ifjúságom vétkei'))



# A lapi (összevont egységű) mérés romlásainak javításai (F241-D20, pontcim; naplok/F241_pontcim_lapi_valtozasok.tsv)
class PontcimLapiMeres(unittest.TestCase):
    def test_hasznalati_es_mint_farok_marad(self):    # H3885/12, H6743/5, H3925/5: a levágás rövidülés-romlás volt
        for g in ('lakik, megmarad, a sasról', 'boldogul, a gonoszok útjáról', 'kiképzett, mint katonák', 'a támadókról, kialszanak, elolttatnak'):
            self.assertEqual(S.zaro_tisztito(g), g)

    def test_ua_elotag(self):    # H1659/3, H4222/4
        self.assertEqual(S.zaro_tisztito('ua., tapogatózni, valami után tapogatózni'), 'tapogatózni, valami után tapogatózni')
        self.assertIsNone(S.zaro_tisztito('ua., az ellenség fölötti ujjongásról'))

    def test_alany_megjegyzes_nem_glossza(self):    # H7430/3+4: „— 1 alany a föld, …”
        hu = 'Qal imperfectum 3. nőnemű egyes szám תִּרָמשֹׁ 1Móz 9:2 összesen 2-szer; — 1 alany a föld, ת אֲשֶׁר ׳כֹּל הָאֲדָמָה mindaz, amivel a föld nyüzsög'
        self.assertIsNone(K.gondolatjel_utani_glossza(hu))

    def test_mindig_megszoritas_marad(self):    # H5545/3; a magányos záró „, mindig” elmarad (H5046/6)
        self.assertEqual(K.gondolatjel_utani_glossza('Qal imperativus סְלַח 4Móz 14:19; — megbocsátani, kegyelmezni, mindig Istenről 2Móz 34:9'),
                         'megbocsátani, kegyelmezni, mindig Istenről')
        self.assertEqual(K.gondolatjel_utani_glossza('Hoph`al perfectum הֻגַּד Józs 9:24; — elmondatni, bejelentetni, hírül adatni, mindig לְ '
                                                     'elöljáróval'), 'elmondatni, bejelentetni, hírül adatni')

    def test_nev_szerinti_kivetel_a_regi_kimenet(self):    # H3334/4+7; kibontott cím: H1602/5, H7667/6
        hu = 'Qal perfectum 3. hímnemű egyes szám צָרַר Hós 4:19; — köt vagy felköt, a dagasztóteknőkről 2Móz 12:34 (E)'
        # F241-KI23.7: a H3334 kivétele adat, nem kód (naplok/BEOLVASZTAS/bdb_jel/folt/cimke.patch): a cím a címketáblában áll, és a
        # glossza abból jön; a kódbeli kivételtábla üres
        gyoker = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
        with open(os.path.join(gyoker, 'adat', 'szotar_szakasz_cimke.tsv'), encoding='utf-8', newline='') as f:
            cimkek = [x.rstrip('\r').split('\t') for x in f.read().split('\n')]
        cimke = [x[5] for x in cimkek if x[:4] == ['BDB', 'H3334', 'BDB7254', 'Qal/-/-']]
        self.assertEqual(cimke, ['szűkös, szorongatott, szorult helyzetben van'])
        self.assertEqual(KL._szakasz_glossza('Qal', cimke[0], hu, False, ('BDB7254', 'Qal/-/-')), cimke[0])
        self.assertEqual(KL._PONTCIM_REGI_KIMENET_KIVETEL, {})
        self.assertEqual(KL._szakasz_glossza('Qal', None, hu, False), 'köt vagy felköt, a dagasztóteknőkről')
        hu = 'Niph`al גִּבּוֺרִים מָגֵן נִגְעַל 2Sám 1:21 a hősök pajzsa bemocskolódott RVm VB Kirkp. de < elvettetett, elhajíttatott (utálattal) Dr'
        self.assertIsNone(KL._kibontott_cim('Niph`al', hu, False, ('BDB1713', "Niph'al/-/-")))   # a közös utószűrő viszi el (kivétel nélkül)
        self.assertEqual(KL._kibontott_cim('4', '4 הַשְּׁבָרִים Józs 7:5, talán (Di Benn Steuern) a kőbányák mint tulajdonnév, helynév, ᵑ9 Sabarim (> הִשָּֽׁבְרָם ᵑ7 ᵑ6 ᵐ5). — שִׁבְרִי Ez 32:9, olv. ᵐ5 שִׁבְיְךָ Co Sta Berthol Krae (nem Toy).', False, ('BDB8443', '-/4/-')), 'talán a kőbányák mint tulajdonnév, helynév')   # szerkezeti szabály (R2), nem kivétel
        # a kivétel csak a BDB-re szól, a kézi címkét nem írja felül
        self.assertEqual(KL._szakasz_glossza('Qal', 'kézi címke', hu, False, ('BDB7254', 'Qal/-/-')),
                         KL._szakasz_glossza('Qal', 'kézi címke', hu, False))

    # 2. javítókör (a független ellenőr K1, K3, K4 lelete; DT1211)
    def test_rol_felsorolas_elso_alanya(self):    # H1438/7, H0622/3: a következő tag is „-ról” → a farok elmarad
        hu = 'Niph`al perfectum נִגְדַּע Ám 3:14; — levágatik, oltárszarvakról 3:14, bálványokról Ez 6:6 (|| נשׁבר)'
        self.assertEqual(KL._rol_felsorolas_le('levágatik, oltárszarvakról', hu), 'levágatik')
        hu = '— összegyűjtetni, emberekről Ézs 24:22; Hós 10:10, Ez 38:12; zsákmányról Ézs 33:4; vagyonról Zak 14:14.'
        self.assertEqual(KL._rol_felsorolas_le('összegyűjtetni, emberekről', hu), 'összegyűjtetni')

    def test_rol_egyetlen_vagy_megszorito_marad(self):    # H1468/3, H5545/3, H3885/12
        hu = '— elmúlni, az idősek életéről, Zsolt 90:10 חִישׁ גָּז; tranzitív átvinni, alany a szél, tárgy a fürjek a tengerről, 4Móz 11:31'
        self.assertEqual(KL._rol_felsorolas_le('elmúlni, az idősek életéről', hu), 'elmúlni, az idősek életéről')
        hu = '— megbocsátani, kegyelmezni, mindig Istenről: absolute 4Móz 14:20; לְ-val a bűnről 2Móz 34:9'
        self.assertEqual(KL._rol_felsorolas_le('megbocsátani, kegyelmezni, mindig Istenről', hu),
                         'megbocsátani, kegyelmezni, mindig Istenről')
        hu = 'Hithpalpel imperfectum יִתְלֹנָ֑ן Jób 39:28 lakik, megmarad, a sasról; átvitt értelemben שַׁדַּי בְּצֵל Zsolt 91:1 arról, aki bízik'
        self.assertEqual(KL._rol_felsorolas_le('lakik, megmarad, a sasról', hu), 'lakik, megmarad, a sasról')

    def test_rol_fo_ag_ore(self):    # a fő ági vágás őre: a maradék nem lehet használati/nyelvtani jelző, a levágott tag nem magyarázat
        hu = 'Qal 5 Átvitten, mély álomról Péld 19:15; a halálról Zsolt 13:4'
        self.assertEqual(KL._rol_fo_ag_vagas('Átvitten, mély álomról', hu), 'Átvitten, mély álomról')
        hu = '2.b átvitt értelemben, Júda bálványimádásáról Jer 2:21; Izráelről Ez 17:5'
        self.assertEqual(KL._rol_fo_ag_vagas('átvitt értelemben, Júda bálványimádásáról', hu), 'átvitt értelemben, Júda bálványimádásáról')
        hu = 'Qal 1 d hallani valamiről, valakiről 1Móz 14:14; a hírről 2Sám 13:21'
        self.assertEqual(KL._rol_fo_ag_vagas('hallani valamiről, valakiről', hu), 'hallani valamiről, valakiről')
        hu = 'Qal 1 félrefordulni, letérni útjáról 1Sám 6:12; a gonoszokról Péld 4:27'   # igei levágott tag (H5493)
        self.assertEqual(KL._rol_fo_ag_vagas('félrefordulni, letérni útjáról', hu), 'félrefordulni, letérni útjáról')
        hu = '1 patak, szűk medrében rohanó vízről (mind a קִישֹׁן -ról) Bír 5:21'   # a folytatás „-ról” tagja zárójelben (H5158)
        self.assertEqual(KL._rol_fo_ag_vagas('patak, szűk medrében rohanó vízről', hu), 'patak, szűk medrében rohanó vízről')

    def test_rol_fo_ag_ore_nem_fogadja_a_peldatagot(self):    # F241-KI16-B0-6 elvetve (Opus-ellenőr, #1320): az őr szándékosan szűkebb
        # a következő hosszabb „-ról” tag megszorító/használati tag, nem párhuzamos alany; a vágás TILOS. H4687 BDB6980 3: a 3.
        # jelentést („parancs”, testvérei: „emberé”, „Istené”) éppen „a bölcsesség szabályzatáról” különbözteti meg
        hu = ('3 parancs, egyes számban, a bölcsesség szabályzatáról Péld 19:16, || תורה 6:23, || דבר 13:13; többes számban az egyes '
              'parancsokról 2:1; 3:1; 4:4; 7:1-2,.')
        self.assertEqual(KL._rol_fo_ag_vagas('parancs, egyes számban, a bölcsesség szabályzatáról', hu),
                         'parancs, egyes számban, a bölcsesség szabályzatáról')
        # H7430 BDB7970 Qal/2/c: a „különösen …” tag az első részhalmaza; a c. (szárazföldi) a b.-vel (vízi) áll szemben
        hu = ('c. általában mozog, minden szárazföldi állatról, עַלהָֿאָרֶץ 1Móz 1:28; 7:21; 8:19 (mind P); különösen az éjjel portyázó '
              'vadállatokról Zsolt 104:20.')
        self.assertEqual(KL._rol_fo_ag_vagas('általában mozog, minden szárazföldi állatról', hu),
                         'általában mozog, minden szárazföldi állatról')

    def test_rol_felsorolas_a_fo_agon_is(self):    # H8074 BDB8796 Qal/1: a közös utószűrő (fő ág, kibontott cím, token) is leveszi
        hu = ('1 elpusztul, Támárról 2Sám 13:20 (azaz megfosztatott, vagy elhagyatott; mások megrémült), személyről másutt késői JSir 1:16; '
              'שֹׁמֵמָה נְתָנַנִי 1:13; — rendszerint országról, stb.')
        self.assertEqual(KL._bdb_utoszuro('elpusztul, Támárról', hu), 'elpusztul')
        # ellenpélda: egyetlen használati tag marad (H3885/12)
        hu = 'Hithpalpel imperfectum יִתְלֹנָ֑ן Jób 39:28 lakik, megmarad, a sasról; átvitt értelemben שַׁדַּי בְּצֵל Zsolt 91:1 arról, aki bízik'
        self.assertEqual(KL._bdb_utoszuro('lakik, megmarad, a sasról', hu), 'lakik, megmarad, a sasról')

    def test_kibontott_cim_utoszuro(self):    # K3: a kibontott cím a jelentések rendjével azonos utószűrőn megy át
        self.assertIsNone(KL._bdb_utoszuro('a városnak 100 marad', 'Qal — a városnak 100 marad Ámós 5:3'))
        self.assertEqual(KL._bdb_utoszuro('élelemnek leölik (alany állat)', 'Niph`al — élelemnek leölik (alany állat) 1Kir 1:9'),
                         'élelemnek leölik')

    def test_token_glossza_a_kibontott_lanccal(self):    # K1: a 2. tábla token-jelentése a kivételt és az utószűrőt is látja
        self.assertEqual(KL.szakasz_token_glossza('4', '', '4 הַשְּׁבָרִים Józs 7:5, talán (Di Benn Steuern) a kőbányák mint tulajdonnév, helynév, ᵑ9 Sabarim (> הִשָּֽׁבְרָם ᵑ7 ᵑ6 ᵐ5). — שִׁבְרִי Ez 32:9, olv. ᵐ5 שִׁבְיְךָ Co Sta Berthol Krae (nem Toy).', ('BDB8443', '-/4/-')), 'talán a kőbányák mint tulajdonnév, helynév')
        hu = 'Niph`al גִּבּוֺרִים מָגֵן נִגְעַל 2Sám 1:21 a hősök pajzsa bemocskolódott RVm VB Kirkp. de < elvettetett, elhajíttatott (utálattal) Dr'
        self.assertIsNone(KL.szakasz_token_glossza('Niph`al', '', hu, ('BDB1713', "Niph'al/-/-")))

    def test_fej_kivetel(self):    # K1: H3227 fej-glossza: a kivétel kiváltva (R11), a kulcs nincs a szótárban
        from lapgen.bemenet import gerinc as GB
        self.assertNotIn('BDB3571', GB._PONTCIM_REGI_FEJ_KIVETEL)
        self.assertEqual(GB.fej_glossza_szocikk('BDB0', 'fej: ház, otthon — 1'), GB._fej_glossza('fej: ház, otthon — 1'))

    def test_l_utalas_nem_szakaszbetu(self):    # code-review 2.: „— l. még …” nem ad glosszát
        self.assertIsNone(K.gondolatjel_utani_glossza('Qal perfectum שָׁאַל 1Sám 1:20; — l. még lent'))

class HeberVagasCsonkaMondat(unittest.TestCase):
    """A héber szónál a mondat közepén történt vágás (K57 ANTROP-001, H5315 1.b/1.d): csonka mondat, nem meghatározás."""

    def test_hogy_es_mind(self):
        self.assertIsNone(S.olvasoi_glossza('1.d', '', 'd. gyakran kívánják, hogy a נפשׁ megszabaduljon: a Seoltól Zsolt 16:10'))
        self.assertIsNone(S.olvasoi_glossza('1.b', '', 'b. mind a belső נפשׁ, mind a külső בשׂר közös alapon nyugvónak'))

    def test_vonatkozo_nevmas_tag_elmarad(self):
        self.assertEqual(S.olvasoi_glossza('1', '', '1 becses tulajdon, különleges kincs, amelyet סְגֻלָּה jelöl'), 'becses tulajdon, különleges kincs')

    def test_ellenpelda(self):
        self.assertEqual(S.olvasoi_glossza('1', '', '1 hajnal שַׁחַר Jób 3:9'), 'hajnal')
        self.assertEqual(S.olvasoi_glossza('4.b', '', 'b. idő, hely vagy mód szavai után, úgy hogy אֲשֶׁר ekkor'), 'idő, hely vagy mód szavai után')

if __name__ == '__main__':
    unittest.main()


# A név szerinti kivételek kiváltása szerkezeti szabállyal (F241-D20, #1224, 3. javítókör; a szerkesztő: „az okot javítjuk, nem a lapot”):
# a célegység új kimenete és az „ennek nem szabad változnia” ellenpéldák. Szabályonként egy teszt (R1–R11).
class PontcimKivetelSzabalyok(unittest.TestCase):
    def test_r1_heber_elotag_zarojel_vonzatjelolo(self):    # H4743/4
        hu = '4 . a sorvadásról (בְּ) miatt, büntetésül a gonoszságért Ez 4:17; 24:23; 33:10; 3Móz 26:39 (a versben kétszer).'
        self.assertFalse(KL._zarojelnel_csonka('a sorvadásról', hu))
        self.assertEqual(KL._szakasz_glossza("Niph'al 4", None, hu, False), 'a sorvadásról')
        # a teljes héber szót vagy határozószót tartalmazó zárójel a kifejezés közepén áll: a glossza csonka marad
        self.assertTrue(KL._zarojelnel_csonka('a föld', '5 a föld (הָאֲדָמָה) színe (= felszíne) 1Móz 2:6'))
        self.assertTrue(KL._zarojelnel_csonka('a szakállra', 'd. a szakállra (על) lefolyó olajról stb. Zsolt 133:2'))
        self.assertTrue(KL._zarojelnel_csonka('az embertől', '1 az embertől (אָדָם) különböző élőlényekről 1Móz 8:1'))

    def test_r2_bizonytalan_elotag_meghatarozassal(self):    # H4464/2, H4709/2, H4853/4, H7667/4
        for g in ('talán átvitt értelemben gyűjtőnévi, kevert népességről', 'valószínűleg Jabboktól délre',
                  'talán ami hordoztatik, hozatik, azaz adó', 'talán a kőbányák mint tulajdonnév, helynév'):
            self.assertFalse(S.versfordites_gyanus(g), g)
        # szerkezeti jegy nélkül a bizonytalan előtagú mondat nem meghatározás (a független ellenőr 3. köre)
        self.assertTrue(S.versfordites_gyanus('valószínűleg a nép elhagyta őt'))
        # a puszta előtag, az előtag + egyetlen szó, az előtag + nyelvtani/meta szó üres marad
        for g in ('talán', 'valószínűleg', 'talán olv', 'talán határozószó', 'talán körülzár', 'valószínűleg csonka tulajdonnév',
                  'valószínűleg felcserélve', 'talán melléknév, népről többes szám névelővel', 'talán a tűzről',
                  'valószínűleg Júda nagy síkságának közelében, Jeruzsálemtől nyugatra…'):
            self.assertTrue(S.versfordites_gyanus(g), g)
        h7667 = '4 הַשְּׁבָרִים Józs 7:5, talán (Di Benn Steuern) a kőbányák mint tulajdonnév, helynév, ᵑ9 Sabarim (> הִשָּֽׁבְרָם ᵑ7 ᵑ6 ᵐ5). — שִׁבְרִי Ez 32:9, olv. ᵐ5 שִׁבְיְךָ Co Sta Berthol Krae (nem Toy).'
        self.assertEqual(S.bdb_olvasoi_glossza('4', '', h7667), 'talán a kőbányák mint tulajdonnév, helynév')   # a sigla-zárójel elmarad
        self.assertEqual(S.olvasoi_glossza('1', '', '1 הַשְּׁבָרִים Józs 7:5, talán (Di Benn Steuern) a kőbányák, helynév'),
                         'talán a kőbányák, helynév')

    def test_r3_kent_vegu_szo_nem_ige(self):    # H6343/3
        self.assertFalse(S.versfordites_gyanus('az istenség megjelöléseként'))
        self.assertTrue(S.versfordites_gyanus('a próba megtörtént'))      # az igekötős múlt idejű ige továbbra is igehely-fordítás
        self.assertFalse(S.versfordites_gyanus('a víz felett'))

    def test_r4_heber_elotag_nem_nyeli_el_a_magyar_zarojelet(self):    # H3076/8
        hu = '8 ׳יוֺ (és így az összes következő) egy zsidó századparancsnok, Jeruzsálem eleste után 2Kir 25:23; Jer 40:8, 13, 15, 16; 41:11'
        self.assertEqual(S.olvasoi_glossza('8', '', hu), 'egy zsidó századparancsnok, Jeruzsálem eleste után')
        self.assertEqual(S.bdb_olvasoi_glossza('8', '', hu), 'egy zsidó századparancsnok, Jeruzsálem eleste után')
        # a rövid (ötszavasnál rövidebb) magyar zárójel a régi úton megy: nem változik
        self.assertEqual(S.olvasoi_glossza('1', '', 'a. אַף (névelő nélkül) valószínűleg x Jób 1:1'), 'névelő nélkül) valószínűleg x')

    def test_r5_igei_elemet_hordozo_rol_kifejezes(self):    # H2628/Qal, H3886/Qal
        hu = 'Qal imperfectum הָאַרְבֶּה יַחְסְלֶנּוּ 5Móz 28:38 a termést pusztító sáskákról.'
        self.assertEqual(S.alaklista_utani_glossza('Qal', hu), 'a termést pusztító sáskákról')
        self.assertEqual(KL._szakasz_glossza('Qal', None, hu, False), 'a termést pusztító sáskákról')
        # a puszta használati kör üres marad
        self.assertIsNone(S.alaklista_utani_glossza('Qal', 'Qal perfectum x Mik 1:16 a tengerről.'))
        self.assertIsNone(S.alaklista_utani_glossza('Qal', 'Qal perfectum x Mik 1:16 az összes ujjról.'))
        hu = 'Qal perfectum 3. többes szám וְלָע֫וּ consecutivummal Abd 16 (Ges^§ 67 R. 12); — absolute, átvitt értelemben népekről, amelyek isznak (az ítélet poharából). — Hi De: vadul beszélni, l. II.לוע.'
        self.assertEqual(KL._szakasz_glossza('Qal', None, hu, False), 'átvitt értelemben népekről, amelyek isznak')
        self.assertEqual(S.zaro_tisztito('absolute, átvitt értelemben népekről, amelyek isznak'), 'átvitt értelemben népekről, amelyek isznak')
        # a -ról taghoz nem tartozó vonatkozó mellékmondat továbbra is elmarad
        self.assertEqual(S.zaro_tisztito('nép, amelyek isznak'), 'nép')
        # a nyelvtani előtag magában továbbra is nem jelentés
        self.assertTrue(S.versfordites_gyanus('absolute, ritkán', True))

    def test_r6_rol_tag_pelda_elott(self):    # H3369/Qal
        hu = 'Qal perfectum יָק֫שְׁתִּי Jer 50:24; — csapdákat állít, átvitt értelemben a gonoszok terveiről 141:9 (rokon értelmű tárgyesettel az igével); a ׳י Babilon elpusztítására szőtt tervéről Jer 50:24 נלכדר וגם לך יקשׁתי; participium főnévként csalétekkel dolgozók, madarászok Zsolt 124:7 (vö. 141:9) hasonlat'
        self.assertEqual(KL._rol_felsorolas_le('csapdákat állít, átvitt értelemben a gonoszok terveiről', hu), 'csapdákat állít')
        self.assertEqual(KL._szakasz_glossza('Qal', None, hu, False), 'csapdákat állít')

    def test_r7_teves_horgony_a_sajat_szamjel_elott(self):    # H4191/Hiph'il 1
        hu = 'Hiph`il perfectum הֵמִית 1Sám 17:35 és máshol stb.; — megölni, halálra adni 1 abszolút használatban Jób 9:23, egyébként tárgyesettel, alanya ember,'
        self.assertIsNone(KL._szakasz_glossza("Hiph'il 1", None, hu, False))
        # a szülő törzs saját szakaszán a gondolatjeles glossza megmarad
        self.assertEqual(KL._gondolatjel_glossza("Hiph'il", hu), 'megölni, halálra adni')

    def test_r8_igenevek_utani_egyszavas_pelda(self):    # H4529/Hiph'il
        hu = 'Hiph`il perfectum 3. többes szám הִמְסִיו Józs 14:8; — feloldódni, olvadni késztet, jég 147:18; hiperb. אַמְּסֶה 6:7 könnyeimmel ágyamat feloldódni késztetem'
        self.assertEqual(KL._pelda_farok_le('feloldódni, olvadni késztet, jég', hu), 'feloldódni, olvadni késztet')
        # a szinonima-sor (melléknevek, melléknévi igenév) marad
        hu2 = 'Niph`al participium נִבְעָרָ֑ה Ézs 19:11; — balga, esztelen 19:11 (עצה)'
        self.assertEqual(KL._pelda_farok_le('balga, esztelen', hu2), 'balga, esztelen')
        hu3 = 'Niph`al perfectum נִמְהָ֑רָה Jób 5:13; — siettetik = aggódó, megzavart נְמְהֲרֵילֵֿב 35:4;'
        self.assertEqual(KL._pelda_farok_le('siettetik = aggódó, megzavart', hu3), 'siettetik = aggódó, megzavart')

    def test_r9_felszolito_pelda_fordites(self):    # H7139/Qal
        hu = 'Qal imperfectum 3. hímnemű többes szám יִקְרְחוּ 3Móz 21:5 Qr (> Kt יקרחה; || יְגַלֵּ֑חוּ vö. 5Móz 14:1); imperativus nőnemű egyes szám עַל וָגֹ֫זִּי קָרְחִי Mik 1:16 csinálj kopaszságot... miatt.'
        self.assertIsNone(S.alaklista_utani_glossza('Qal', hu))
        # nem felszólító módú jelölt az imperativus után is glossza
        self.assertEqual(S.alaklista_utani_glossza('Qal', 'Qal imperativus nőnemű egyes szám עַל קָרְחִי Mik 1:16 kopaszodni.'), 'kopaszodni')
        # a csonkítatlan felszólító alak a szótár saját glosszája (EN „bow down”; adat/pontcim_itelet.tsv H7812/3: hiba, arany)
        self.assertEqual(S.alaklista_utani_glossza('Qal', 'Qal imperativus nőnemű egyes szám שְׁחִי Ézs 51:23 hajolj le.'), 'hajolj le')

    def test_r10_zarojeles_betoldas_az_egyenlosegjel_utan(self):    # H8548/2.c
        hu = 'c. (késői) ׳הַת egyedül = napi (reggeli és esti) égőáldozat (Now^Archaeology ii. 222 k.) Dán 8:11-12, 13; 11:31; 12:11'
        self.assertEqual(S.egyenlosegjel_utani_glossza('2.c', hu), 'napi (reggeli és esti) égőáldozat')
        # a nagybetűs (forrás-) zárójel és a zárójel utáni igehely továbbra is vág
        self.assertEqual(S.egyenlosegjel_utani_glossza('2.c', 'c. ׳הַת = test (Zsolt 1:1) Jób 2:5'), 'test')
        # a vesszős zárójel nem betoldás: a vágás a zárójelnél marad (a záró szűrővel egy minta)
        self.assertEqual(S.egyenlosegjel_utani_glossza('2.c', 'c. ׳הַת = napi (reggeli, esti) égőáldozat Dán 8:11'), 'napi')

    def test_r11_heber_pelda_a_kettospont_utan(self):    # H3227/fej
        from lapgen.bemenet import gerinc as GB
        hu = 'I. יְמִינִי melléknév Kt jobb kéz, jobbról: יָכִין הימיגי שֵׁם 2Krón 3:17 a jobbon lévőnek neve Jákin volt; הימיני צִדְּךָ Ez 4:6 a te jobb oldalad (Qr mindkettőben הַיְמָנִי, l. alább)'
        self.assertEqual(GB._fej_glossza(hu), 'jobb kéz, jobbról')
        self.assertEqual(GB.fej_glossza_szocikk('BDB3571', hu), 'jobb kéz, jobbról')
        self.assertEqual(GB._fej_glossza('II. אָמוֺן főnév hímnemű művész, építész: אָמוֺן אֶצְלוֺ Péld 8:30 mellette voltam építész — 2'), 'művész, építész')
        # héber példa nélküli fej és a kétséges előtag a régi úton megy
        self.assertEqual(GB._fej_glossza('fej: ház, otthon — 1'), 'ház, otthon')
