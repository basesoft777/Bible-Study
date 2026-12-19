# KÜLSŐ VÉLEMÉNY (DeepSeek Pro, csak olvasó) | modell=gpt-6.3-astra | ts=2026-12-16T09:57

*Átnevezve 2026-12-19-én (régi név: `KULSO_DEEPSEEK_SECE_betucsere_2026-12-15.md`): a fájlt nem a DeepSeek, hanem a Codex írta (a kiírás hibás névhasználata); a tartalom változatlan, csak a hivatkozások igazodtak.*

A „DeepSeek Pro” a kért fejléc és fájlnév része. A vizsgálatot az OpenAI Codex végezte a fenti modellel. Az időpont budapesti helyi idő. A javaslatok szerkesztői ellenőrzésre készültek.

## A 226 betűcsere-gyanú eredménye

**65 valódi hiba, 67 álpozitív és 94 nyitott eset.** A 65 javítási javaslat közül egyik sem szerepel már azonos görög szám és forrásalak alatt az adat/sece_javitas.tsv táblában. Minden sor állapota `uj`.

| Javaslat | Biztos | Valószínű | Összesen |
|---|---:|---:|---:|
| VALODI | 38 | 27 | 65 |
| ALPOZITIV | 50 | 17 | 67 |
| NEM_ELDONTHETO | 0 | 94 | 94 |
| Összesen | 88 | 138 | 226 |

Az álpozitív jelzések megoszlása

- `egyeb` · 21
- `alakvaltozat` · 8
- `onallo_szo` · 13
- `mas_alakban_benne` · 8
- `nevmasi_toldalek` · 17
- `lxx_szovegvaltozat` · 0

## Kalibráció a K54 mintáján

**18 egyezés és 2 eltérés.** A próba nem volt vak. A megadott oszlopszámoktól eltérően a kulcs a második, az ítélet a negyedik mezőben állt, így az első négy mező kiírásakor a címkéket is láttam. A feladat a négy valódi hibát előre megnevezte. Az eredmény utólagos egyezésként értékelhető. A K54 első húsz nyitott esetét hasonlítottam össze, az utolsó két kontrollt kihagytam. A héber megjelenítési alakokat csak az összevetéshez bontottam fel.

Mind a négy ismert hibát alátámasztotta a szótár és a megjelölt Macula-hely. A G0455, G5166, G0880 és G3474 részletes tanúi az alábbi listán szerepelnek. Az eltéréseknél a K54 ítélete áll elöl.

- G3870 חָלַם ~ חמם · NEM_ELDONTHETO → ALPOZITIV. A Zsolt 126:1-ben a BDB H2492 álmodókat jelölő alakjának görög párja παρακεκλημένοι. Ez igazolja a fordítási kapcsolatot, a szövegeltérés okát nyitva hagyom.
- G2992 זֵר ~ הר · ALPOZITIV → NEM_ELDONTHETO. A 2Móz 19:18 végén כל ההר helyén πᾶς ὁ λαός áll. Ez nem igazolja a זֵר „szegély” helyességét vagy a הר szótári cserét. A héber előzményt igazoló tanú kell.

## Javasolt javítások

A sorok az eredeti sorrendet követik. A jelölt alakot a SECE héber kötetének címszava vagy ott közölt változata szerint adom meg. A G3474 kétszer azonos elemet tartalmaz, ezért a szerkesztésnél külön vizsgálandó, melyik előfordulást érinti a csere.

- **G0064 ἀγρεύω** · צוּר → **צוּד** (valószínű) · PRO 6:26!12 תָצֽוּד ↔ ἀγρεύει. BDB H6696 körülzár, H6679 vadászik. A Péld 6:26 és a Jób 10:16 vadászati igéje pontosan a görög szócikk első jelentése.
- **G0092 ἀδίκημα** · חָמַם → **חָמָס** (biztos) · 2SA 22:49!6 חֲמָסִ֖ים ↔ ἀδικημάτων. BDB H2552 felmelegszik, H2555 erőszak, jogtalanság. Az ἀδίκημα sérelmet jelöl, a többes főnév az utóbbit igazolja.
- **G0093 ἀδικία** · אַוָּה → **אָוֶן** (biztos) · JOB 36:10!7 אָֽוֶן ↔ ἀδικίας. BDB H0185 kívánság, H0205 gonoszság. A Jób 36:10 és a Zsolt 28:3 szövege is az igazságtalanságról szól. A Hós 10:10-ben az ἀδικίαις a vers végén áll.
- **G0101 ἀδυνατέω** · מוּת → **מֹוט** (valószínű) · LEV 25:35!4 מָ֥טָה ↔ ἀδυνατήσῃ. BDB H4191 meghal, H4131 kifejezetten a 3Móz 25:35 kézgyengesége. A görög ἀδυνατήσῃ ταῖς χερσίν ugyanazt a képet adja.
- **G0114 ἀθετέω** · אָמַר → **עָמַר** (valószínű) · DEU 21:14!13 תִתְעַמֵּ֣ר ↔ ἀθετήσεις. BDB H0559 mond, H6014 az 5Móz 21:14-ben zsarnokian bánik valakivel. A görög szócikk semmibe vesz, megsért értelme és az οὐκ ἀθετήσεις tiltás ezt támogatja.
- **G0140 αἱρετίζω** · עָוָה → **אָוָה** (valószínű) · PSA 132:14!8 אִוִּתִֽי ↔ ᾑρετισάμην. BDB H5753 elgörbít, H0183 kíván. A Zsolt 132:13–14-ben a lakóhely kiválasztását az אוה két alakja fejezi ki az ᾑρετίσατο és ᾑρετισάμην mellett.
- **G0246 ἀλλόφυλος** · עָרַם → **אֲרָם** (valószínű) · 2KI 8:28!10 אֲרָ֖ם ↔ ἀλλοφύλων. BDB H6191 ravasz, H6192 felhalmozódik, H0758 Arám. A 2Kir 8:28 „Arám királya” címében βασιλέως ἀλλοφύλων áll. Ez népnévi megfelelés.
- **G0402 ἀναχωρέω** · עָלַע → **עָלָה** (valószínű) · NUM 16:24!5 הֵֽעָלוּ֙ ↔ ἀναχωρήσατε. BDB H5966 a Jób 39:30 ivásra vonatkozó igéje, H5927 visszavonulást is jelent. A 4Móz 16:24-ben a felszólítás a sátortól való eltávolodást kéri.
- **G0430 ἀνέχομαι** · עָרַךְ → **אָרַךְ** (biztos) · JOB 6:11!8 אַאֲרִ֥יךְ ↔ ἀνέχεταί. BDB H6186 sorba rendez, H0748 a Jób 6:11 kifejezésében kifejezetten türelemmel kitart. Az ἀνέχομαι ezt a türelmet fejezi ki.
- **G0455 ἀνοίγω** · קָרָא → **קָרַע** (biztos) · ISA 63:19!11 קָרַ֤עְתָּ ↔ ἀνοίξῃς. BDB H7121 hív, H7122 találkozik, H7167 az ég felszakítása Ézs 63:19-ben. Ugyanott a קרא másik görög igét kap (ISA 63:19!7 ἐπεκλήθη).
- **G0683 ἀπωθέομαι** · גָּאַל → **גָּעַל** (valószínű) · EZK 16:45!11 גָּֽעֲ֨לוּ֙ ↔ ἀπωσαμένων. BDB H1350 megvált, H1351 beszennyez, H1602 megutál. Ez utóbbi szócikk az Ez 16:45 elutasító gesztusát is idézi.
- **G0683 ἀπωθέομαι** · נָתַשׁ → **נָטַשׁ** (biztos) · JER 7:29!11 יִּטֹּ֖שׁ ↔ ἀπώσατο. BDB H5428 gyökerestül kitép, H5203 elhagy, elvet (Jer 7:29). Az 1Sám 12:22-ben a nép, a 2Kir 21:14-ben az örökség az elvetés tárgya.
- **G0684 ἀπώλεια** · רָאָה → **רָעָה** (valószínű) · ISA 47:11!3 רָעָ֗ה ↔ ἀπώλεια. BDB H7200 lát, H7451 rossz, baj. A TAHOT Ézs 47:11-ben a nőnemű csapásnevet adja, a görög pusztulást jelöl.
- **G0863 ἀφίημι** · נָתַשׁ → **נָטַשׁ** (valószínű) · JER 12:7!4 נָטַ֖שְׁתִּי ↔ ἀφῆκα. BDB H5428 kitép, H5203 elhagy. A Jer 12:7-ben az örökség elhagyását a נָטַשְׁתִּי és az ἀφῆκα jelöli, a ház elhagyásának külön igéje van.
- **G0877 ἀφροσύνη** · שָׂכַל → **סָכָל** (biztos) · ECC 10:3!10 סָכָ֥ל ↔ ἀφροσύνη. BDB H7919 okosan jár el, H5530 bolond. A Préd 10:3 főneve a görög bolondság megfelelője. A H5529 másik versben, a Préd 10:6-ban áll.
- **G0880 ἄφωνος** · עָלַם → **אָלַם** (biztos) · ISA 53:7!13 נֶאֱלָ֑מָה ↔ ἄφωνος. BDB H5956 elrejt, H5957 időtartam, H0481 nifalban megnémul. Ézs 53:7-ben a héber ige ragozott alakja dönt, a H0483 melléknév másik címszó.
- **G0948 βδελύσσω** · גָּאַל → **גָּעַל** (biztos) · LEV 26:11!5 תִגְעַ֥ל ↔ βδελύξεται. BDB H1350 megvált, H1351 beszennyez, H1602 undorodik. A 3Móz 26:11-et a H1602 idézi, a görög βδελύξεται ezt az érzést fejezi ki.
- **G1265 διαμένω** · נָתַר → **נָטַר** (valószínű) · JER 3:5!1 יִנְטֹ֣ר ↔ διαμενεῖ. BDB H5425 felugrik, H5201 a Jer 3:5-ben haragot tart. A διαμενεῖ εἰς τὸν αἰῶνα a harag fennmaradására kérdez rá.
- **G1282 διαπρίω** · סוּר → **שׂוּר** (biztos) · 1CH 20:3!6 יָּ֨שַׂר ↔ διέπρισεν. BDB H5493 félrefordul, H7787 fűrészel az 1Krón 20:3-ban. A SECE a διαπρίω szó szerinti jelentéseként a szétfűrészelést adja.
- **G1285 διασαφέω** · בָּעַר → **בָּאַר** (biztos) · DEU 1:5!7 בֵּאֵ֛ר ↔ διασαφῆσαι. BDB H1197 ég, felemészt, H0874 világossá tesz. Az 5Móz 1:5 törvénymagyarázatát a H0874 külön idézi.
- **G1451 ἐγγύς** · עָצֵל → **אֵצֶל** (biztos) · JER 35:4!14 אֵ֨צֶל֙ ↔ ἐγγὺς. BDB H6102 rest, H0681 mellett. A Jer 35:4 helyhatározóját a görög ἐγγύς közvetlenül visszaadja.
- **G1459 ἐγκαταλείπω** · נָתַשׁ → **נָטַשׁ** (biztos) · DEU 32:15!7 יִּטֹּשׁ֙ ↔ ἐγκατέλιπεν. BDB H5428 kitép, H5203 elhagy. Az 5Móz 32:15 az Isten elhagyására adott szótári példa, a két versgyakoriság is ezt támogatja.
- **G1587 ἐκλείπω** · עָבַד → **אָבַד** (valószínű) · JER 7:28!14 אָֽבְדָה֙ ↔ ἐξέλιπεν. BDB H5647 dolgozik, szolgál, H0006 elvész. A Jer 7:28-ban a hűség megszűnését fejezi ki az ἐξέλιπεν.
- **G1587 ἐκλείπω** · עָמָל → **אָמַל** (valószínű) · NAM 1:4!12 אֻמְלָֽל ↔ ἐξέλιπεν. BDB H5999 fáradság, baj, H0535 ellankad. A Náh 1:4 növényzetének hervadását az utóbbi ige adja vissza.
- **G1842 ἐξολοθρεύω** · עָבַד → **אָבַד** (biztos) · EZK 6:3!22 אִבַּדְתִּ֖י ↔ ἐξολεθρευθήσεται. BDB H5647 szolgál, H0006 elpusztul, műveltető használatban elpusztít. Az Ez 6:3-ban a magaslatok megsemmisítéséről van szó.
- **G1937 ἐπιθυμέω** · תַּעָב → **תָּאַב** (biztos) · PSA 119:40!2 תָּאַ֣בְתִּי ↔ ἐπεθύμησα. BDB H8581 utál, H8373 vágyakozik. A Zsolt 119:40-ben a H8373 az idézett ige, a pontozás a SECE_H címalakja.
- **G1943 ἐπικαλύπτω** · שָׂכָר → **סָכַר** (valószínű) · GEN 8:2!1 יִּסָּֽכְרוּ֙ ↔ ἐπεκαλύφθησαν. BDB H7939 bér, H5534 elzár. Az 1Móz 8:2 forrásainak elzárására a görög a befedés igéjét használja.
- **G1971 ἐπιποθέω** · אָרַג → **עָרַג** (biztos) · PSA 42:2!2 תַּעֲרֹ֥ג ↔ ἐπιποθεῖ. TAHOT H6165 vágyakozik, BDB H0707 sző. A BDB-ben a Zsolt 42:2 עָרַג szövege a H6166 sorba csúszott. A számot a TAHOT és a SECE_H igazolja.
- **G2053 ἔριον** · אָמַר → **עֲמַר** (biztos) · DAN 7:9!15 עֲמַ֣ר ↔ ἔριον. BDB H0559 mond, H6015 arámi gyapjú. Dán 7:9-ben a gyapjú szó szerinti megfelelője áll, Ézs 1:18-ban a „mond” más mondatrész.
- **G2222 ζωή** · חָבָה → **חַוָּה** (biztos) · GEN 3:20!5 חַוָּ֑ה ↔ ζωή. BDB H2247 elrejtőzik, H2332 Éva neve az élethez kapcsolódik. Az 1Móz 3:20 névadásában a görög ζωή magát a nevet fordítja.
- **G2309 θέλω** · עָוָה → **אָוָה** (biztos) · JOB 23:13!6 אִוְּתָ֣ה ↔ ἠθέλησεν. BDB H5753 elgörbít, H0183 kíván. A Jób 23:13-ban a lélek kívánságát jelöli az ἠθέλησεν.
- **G2380 θύω** · שָׁחַת → **שָׁחַט** (biztos) · JDG 12:6!14 יִּשְׁחָט֖וּ ↔ ἔθυσαν. BDB H7843 megront, elpusztít, H7819 levág. A 2Móz 12:21 és a 2Krón 29:22 áldozati vágásánál is az utóbbi ige áll.
- **G2478 ἰσχυρός** · עָצָב → **עָצַם** (valószínű) · DAN 11:23!7 עָצַ֖ם ↔ ἰσχυρὸν. BDB H6091 bálvány, H6105 hatalmassá válik. A Dán 11:23 igealakja a megerősödést jelöli. A listán szereplő עָצוּם külön melléknév.
- **G2561 κάκωσις** · רָאָה → **רָעָה** (valószínű) · EST 8:6!5 רָעָ֖ה ↔ κάκωσιν. BDB H7200 lát, H7451 baj, rossz. Az Eszt 8:6 a népet fenyegető bajt jelöli. A látásnak ugyanott külön igéje van.
- **G2563 κάλαμος** · עֵת → **עֵט** (biztos) · PSA 45:2!10 עֵ֤ט ↔ κάλαμος. BDB H6256 idő, H5842 íróvessző. A SECE a κάλαμος íróeszköz jelentését is megadja, a zsoltár az írnok tollát említi.
- **G2819 κλῆρος** · פָּרַר → **פּוּר** (biztos) · EST 9:26!9 פּ֔וּר ↔ κλήρους. TAHOT H6565 megtör, BDB H6332 sors. Az Eszt 9:26 a פּוּר nevét magyarázza, a κλήρους a kisorsolt sorsokra utal.
- **G2827 κλίνω** · מוּת → **מֹוט** (valószínű) · PSA 46:7!3 מָ֣טוּ ↔ ἔκλιναν. BDB H4191 meghal, H4131 meginog. A Zsolt 46:7-ben a királyságok meginognak, a Zsolt 104:5-ben a föld nem inog meg (οὐ κλιθήσεται).
- **G2928 κρύπτω** · לָעַט → **לָאַט** (valószínű) · 2SA 19:5!2 לָאַ֣ט ↔ ἔκρυψεν. BDB H3938 mohón nyel, H3813 befed. A 2Sám 19:5-ben az arc elrejtése לָאַט. A BDB a לוט gyököt is mérlegeli, a javítás a tényleges H3813 címszava.
- **G2933 κτῆμα** · שָׂרָה → **שָׂדֶה** (valószínű) · PRO 23:10!5 שְׂדֵ֥י ↔ κτῆμα. BDB H8280 kitart, H8282 fejedelemasszony, H8283 Sára, H7704 mező. A Péld 23:10 az árvák földjét nevezi birtoknak.
- **G2983 λαμβάνω** · שָׁוָה → **שָׁבָה** (valószínű) · 2CH 14:14!5 יִּשְׁבּ֨וּ ↔ ἔλαβον. BDB H7737 egyenlővé tesz, elhelyez, H7617 foglyul ejt. A 2Krón 14:15-ben a zsákmányolt nyáj mellett ἔλαβον áll.
- **G3306 μένω** · עָרַךְ → **אָרַךְ** (valószínű) · ECC 7:15!12 מַאֲרִ֖יךְ ↔ μένων. BDB H6186 elrendez, H0748 hosszan tart. A Préd 7:15-ben a מַאֲרִיךְ tartós fennmaradást jelöl, görögül μένων.
- **G3313 μέρος** · קְנָת → **קְצָת** (valószínű) · EXO 38:5!5 קְּצָוֺ֖ת ↔ μερῶν. BDB H7079 Kenát város, H7117 vég, szélső rész. A 2Móz 38:5 peremét a BDB idézi. Dán 1:2-ben a כלי előtti קְצָת párja ἀπὸ μέρους.
- **G3474 μωρός** · שָׂכַל → **סָכָל** (biztos) · JER 5:21!5 סָכָ֖ל ↔ μωρὸς. BDB H7919 értelmesen jár el, H5530 bolond (Jer 5:21). A Zsolt 94:8-ban a μωροί a כסילים párja. A megkettőzött SECE-elem két helyéről külön nem lehet dönteni.
- **G3491 ναῦς** · עָנִי → **אֳנִי** (biztos) · 1KI 9:26!1 אֳנִ֡י ↔ ναῦν. BDB H6041 szegény, H0590 hajó, hajóhad. Az 1Kir 9:26 hajóépítése a H0590 szótári példája.
- **G3710 ὀργίζω** · עָנֵף → **אָנַף** (biztos) · 1KI 11:9!1 יִּתְאַנַּ֥ף ↔ ὠργίσθη. BDB H6058 dús ágú, H0599 haragszik. Az 1Kir 11:9 haragot jelölő igéjét a görög ὠργίσθη adja vissza.
- **G3727 ὅρκος** · עָלָה → **אָלָה** (biztos) · PRO 29:24!6 אָלָ֥ה ↔ ὅρκου. BDB H5927 felmegy, H0423 eskü. A Péld 29:24-ben a hallott eskü a főnév. A 2Móz 13:19-ben a felvitel külön cselekvés.
- **G3727 ὅρκος** · שֶׁוַע → **שָׁבַע** (valószínű) · EXO 13:19!8 הַשְׁבֵּ֨עַ ↔ ὅρκῳ. SECE_H H7773 kiáltás, BDB H7650 esküszik. A 2Móz 13:19-ben a הַשְׁבֵּעַ הִשְׁבִּיעַ párja ὅρκῳ ὥρκισεν. A héber alak az ige főnévi igeneve.
- **G3728 ὁρκωμοσία** · עָלָה → **אָלָה** (biztos) · EZK 17:18!2 אָלָ֖ה ↔ ὁρκωμοσίαν. BDB H5927 felmegy, H0423 eskü. Az Ez 17:18-ban a megszegett eskü főneve áll. A SECE-listában csak ez az egy tétel van.
- **G3786 ὄφελος** · יָאַל → **יָעַל** (biztos) · JOB 15:3!7 יוֹעִ֥יל ↔ ὄφελος. BDB H2973 balgán viselkedik, H2974 hajlandó, H3276 használ. A Jób 15:3 kérdése a haszonra vonatkozik. A SECE_H második alakját követem.
- **G3860 παραδίδωμι** · עָנָה → **אָנָה** (valószínű) · EXO 21:13!5 אִנָּ֣ה ↔ παρέδωκεν. TAHOT H6030 válaszol, H6031 megaláz, BDB H0579 a 2Móz 21:13-ban valakinek a kezébe juttat. A παρέδωκεν εἰς τὰς χεῖρας ugyanezt fejezi ki.
- **G3975 παχύνω** · עָוָה → **עָבָה** (biztos) · DEU 32:15!5 עָבִ֣יתָ ↔ ἐπαχύνθη. BDB H5753 elgörbít, H5666 meghízik. Az 5Móz 32:15-ben a görög és a héber ige is a meghízást jelöli.
- **G4009 πέρας** · קְנָת → **קְצָת** (biztos) · PSA 65:9!3 קְ֭צָוֺת ↔ πέρατα. BDB H7079 Kenát város, H7117 vég. A BDB éppen a Zsolt 65:9-ben említi a föld végeit, görögül πέρατα.
- **G4129 πληθύνω** · עָרַךְ → **אָרַךְ** (valószínű) · 1KI 3:14!11 הַאַרַכְתִּ֖י ↔ πληθυνῶ. BDB H6186 elrendez, H0748 az 1Kir 3:14-ben meghosszabbítja a napokat. A görög a napok megsokasításával adja ezt vissza.
- **G4143 πλοῖον** · עֳנִי → **אֳנִי** (biztos) · ISA 33:21!15 אֳנִי ↔ πλοῖον. BDB H6040 nyomorúság, H0590 hajóhad. Az Ézs 33:21 hajója אֳנִי, a listában az אֳנִיָּה külön címszó (H0591).
- **G4255 προαιρέομαι** · בָּתַר → **בָּחַר** (biztos) · PRO 1:29!8 בָחָֽרוּ ↔ προείλαντο. BDB H1334 kettévág, H0977 választ. A Péld 1:29-ben a választás igéje áll, és a versszámok is ezt erősítik.
- **G4360 προσοχθίζω** · גָּאַל → **גָּעַל** (valószínű) · LEV 26:44!10 גְעַלְתִּי ↔ προσώχθισα. BDB H1350 megvált, H1351 beszennyez, H1602 megutál. A 3Móz 26:15,30,44 visszatérő elutasító fordulata és a görög ige együtt igazolja.
- **G4420 πτέρυξ** · עֵבֶר → **אֵבֶר** (biztos) · PSA 55:7!5 אֵ֭בֶר ↔ πτέρυγας. BDB H5676 túlsó oldal, H0083 evezőtoll, szárny. A Zsolt 55:7 galambszárnya a H0083 szótári példája.
- **G4531 σαλεύω** · רָחֵק → **רָחַף** (valószínű) · JER 23:9!5 רָֽחֲפוּ֙ ↔ ἐσαλεύθη. BDB H7369 távoli, H7363 elernyed. A Jer 23:9 csontjainak megremegését a BDB is itt tárgyalja, a görög ἐσαλεύθη ugyanennek az állítmánya.
- **G4655 σκότος** · אֵיפָה → **עֵיפָה** (biztos) · JOB 10:22!2 עֵיפָ֨תָ ↔ σκότους. BDB H0374 éfa, űrmérték, H5890 sötétség. A Jób 10:22 éppen a sötétség földje a H5890 szócikkben.
- **G4745 στοά** · עַתִּיק → **אַתִּיק** (biztos) · EZK 42:3!14 אַתִּ֖יק ↔ στοαὶ. BDB H6267 régi, SECE_H H6268 idős, BDB H0862 karzat. Az Ez 42:3-ban kétszer áll a SECE_H második alakja.
- **G4766 στρώννυμι** · יָצָא → **יָצַע** (biztos) · EST 4:3!18 יֻצַּ֖ע ↔ ἔστρωσαν. BDB H3318 kimegy, H3331 leterít. Az Eszt 4:3-ban zsákruhát és hamut terítenek le. A SECE_H második alakja a TAHOT lemmája is.
- **G4863 συνάγω** · עָצָר → **אָצַר** (valószínű) · ISA 39:6!9 אָצְר֧וּ ↔ συνήγαγον. BDB H6113 visszatart, H0686 elraktároz. Ézs 39:6-ban az atyák összegyűjtött javait jelöli a συνήγαγον. Neh 6:10-ben az עצור párja συνεχόμενος.
- **G5166 τρυγάω** · עָרָה → **אָרָה** (biztos) · PSA 80:13!4 אָר֗וּ ↔ τρυγῶσιν. BDB H6168 lemeztelenít, H0717 leszed. A H0717 külön idézi a Zsolt 80:13 szőlőszedését, amely a τρυγάω saját jelentése.
- **G5442 φυλάσσω** · נָתַר → **נָטַר** (biztos) · SNG 1:6!18 נָטָֽרְתִּי ↔ ἐφύλαξα. BDB H5425 felugrik, H5201 őriz. Az Én 1:6 szőlőőrzését a H5201 szócikk külön idézi.
- **G5622 ὠφέλεια** · יָאַל → **יָעַל** (biztos) · JOB 21:15!6 נּ֝וֹעִ֗יל ↔ ὠφέλεια. BDB H2973 balgán viselkedik, H2974 hajlandó, H3276 hasznot hoz. A Jób 21:15 a szolgálat hasznáról kérdez. A SECE_H második alakját követem.

## Módszer és korlátok

A 39 héber Macula-fájlban a görög Strong-kód és a héber lemma alapján kerestem meg a morfémákat. A TSV az első találat azonosítóját, a héber felszíni alakot, a görög szóalakot és az összes találat számát közli. A görög Macula újszövetségi anyaga csak lemmaellenőrzésre szolgált. Ahol a görög kód üres vagy eltér, a külön jelölt alakpárnál a görög szóalakot az LXX_OS adataival is összevetettem. Az alak szerinti keresésben az ékezeteket és a szóvégi szigmát egységesítettem. A puszta alaki egyezéshez mindig szükség volt szövegkörnyezetre vagy szótári adatra.

A BDB jelentéseit, ragozott példáit és vershelyeit a TAHOT lemmáival és a SECE mindkét kötetével vetettem össze. A SECE két kötetének kölcsönös utalása egyetlen forrásnak számít. A számláló hibáját azonos szócikkben közölt alakváltozat, a már felsorolt másik elem vagy a Macula Sp kódú toldaléka is igazolhatja. Az utóbbi esetben a döntés csak az adott cseregyanút zárja le. A G0757 és G0756 ἄρχω jelentései azonos görög alakot adhatnak, ezért a G0757 besorolása a SECE közös jelentésleírását követi.

A LXX_versszintu_parok.tsv csak 26 héber számra terjed ki, és görög nyelvtani szűrést is alkalmaz. A lefedett, ellenőrizhető pároknál megadtam a tábla adatát. Külön mértem az LXX_OS könyvfájlok és a TAHOT közös, különböző Károli-igehelyeit minden vizsgált számhoz, nyelvtani szűrés nélkül. A két számítás azonos alapanyagú. A Macula-oldali szám után a pontozott SECE-címszóhoz tartozó számok következnek, az azonosakat egyszer írtam ki. A homonimák gyakoriságát külön számoltam. A „nincs lefedve” hiányzó adatsort jelez. A mért nulla is csak a kódolt, összekapcsolható helyekre vonatkozik. A vershatár, a görög kódolás és a névalak eltérhet. Ézs 63:19-ben például a Macula és a TAHOT vershatára eltér.

A közös vers önmagában nem szóillesztés. Egy-két közös vers alapján nem zártam le ügyet. Az idézett rövid szövegpároknál a konkrét mondatrészt, az ige vonzatát vagy a Macula közvetlen alakpárját is ellenőriztem. A biztos minősítést közvetlen és egyértelmű tanúra tartottam fenn. A nyitott sorokban a kötelező kétértékű mezőben a valoszinu az elégtelen bizonyíték miatti fenntartást jelöli.

## Amit nem tudtam eldönteni

- A gyakori névmások, kötőszók és mennyiségjelzők sok azonos verset adnak. A teljes kifejezés fordításának tagolása nélkül a nagy szám félrevezető.
- Egy görög ige olykor több héber szót, máskor egy állandó szókapcsolatot fordít. A kétszer szereplő vagy két külön elemhez is közel álló alakokat eredeti szótári versjegyzék különíthetné el.
- A hely- és személynevek, a rokon gyökök és az eltérő pontozások több értelmezést engednek. A közvetlen szótári előzmény vagy egy második, egyértelműen illesztett példa hiányzik.
- A mirtuszok és hegyek, illetve a hegy és a nép eltérése fordítási vagy szövegtörténeti kérdés. A görög eltérésből önmagában nem állapítható meg a héber előzmény. Ezért nem alkalmaztam az lxx_szovegvaltozat osztályt.
