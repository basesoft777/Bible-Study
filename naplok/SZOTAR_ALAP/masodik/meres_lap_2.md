# F241-KU28.9: vak ellenőrzés, 2. lap (162 tétel)

A Brown–Driver–Briggs (BDB) digitális szövegének egyes helyei. Mindegyik helyhez két szövegváltozat tartozik: az egyik a mai szöveg, a másik egy javaslat; hogy melyik melyik, nem látszik, a sorrend véletlen. **A kulcsot (`meres_kulcs.tsv`), a `meres_itelet.tsv`-t és a másik lapot a saját ítéletek előtt nem szabad megnyitni.**

Tételenként: melyik a **hibátlan** szótári szöveg a ⟦HELY⟧ helyén? Betűről betűre kell nézni: héber magánhangzójel, dágés, maqqéf, összetapadt szavak, zárójelpár, szórend, a szomszéd szakasz szélén már ott álló szó, a BDB rövidítései, számok, átírásjelek. A versek (TAHOT) és a Sefaria szövege bizonyíték, de nem mérce: a szótár rövidíthet vagy más alakot is írhat, a Sefaria tévedhet.

Kimenet: `naplok/SZOTAR_ALAP/masodik/meres_ellenor_2.tsv`, tabbal tagolt UTF-8, első sora: `tid\titelet\tjobb\tindok`, utána tételenként egy sor.
- `itelet`: `A` vagy `B` (ez a változat hibátlan, a másik hibás); `egyik_sem` (mindkettőben van hiba); `nem_eldontheto` (az adatból nem dönthető el, vagy mindkettő egyformán jó).
- `jobb`: csak `egyik_sem` esetén `A` vagy `B`, a kevésbé hibás; ha egyforma, és minden más esetben `-`.
- `indok`: egy rövid magyar mondat, tabulátor nélkül.

*proveniencia: scope=a modell által elfogadott sorok a rögzített magú mintából (mag=20261235) | forras=eszkozok/szotar_alap/masodik/meres.py ert; TAHOT, Sefaria-BDB helyi archívum | ts=2026-12-30*

## Tb0a85397e0bd (H2287 חָגַג)

> **Az előző szakasz vége:** …H2287. chagag

> **Szakasz:** [חָגַג] verb make pilgrimage, keep a pilgrim-feast (Arabic حَجَّ betake oneself to or towards an object of reverence; make a pilgrimage to Mecca; Sabean חגג make pilgrimage SabDenkm^86. compare 85; Syriac ܚܰܓܺܝ celebrate a feast. In Palmyrene חגגו is proper name Vog^No. 61; compare also Phoenician proper name ⟦HELY⟧ —

> **A következő szakasz eleje:** Qal Perfect2masculine plural חַגֹּתֶם Exod 12:14 2t.; Imperfect2masculine singular תָּחֹג 23:14; Deut 16:15; 3masculine plural יָח֫וֺגּוּ Psa 107:27 (Bö^§ 1118 (2)); וְיָחֹ֫גּוּ Exod 5:1-2;masculine p…

- A: `חגי, חגת);`
- B: `חגת חגי,);`

**Versek (TAHOT):**

- 2Móz 5:1: וְאַחַר בָּאוּ מֹשֶׁה וְאַהֲרֹן וַיֹּאמְרוּ אֶל פַּרְעֹה כֹּה אָמַר יְהוָה אֱלֹהֵי יִשְׂרָאֵל שַׁלַּח אֶת עַמִּי וְיָחֹגּוּ לִי בַּמִּדְבָּר
- 2Móz 12:14: וְהָיָה הַיּוֹם הַזֶּה לָכֶם לְזִכָּרוֹן וְחַגֹּתֶם אֹתוֹ חַג לַיהוָה לְדֹרֹתֵיכֶם חֻקַּת עוֹלָם תְּחָגֻּהוּ
- 2Móz 23:14: שָׁלֹשׁ רְגָלִים תָּחֹג לִי בַּשָּׁנָה
- 3Móz 23:39: אַךְ בַּחֲמִשָּׁה עָשָׂר יוֹם לַחֹדֶשׁ הַשְּׁבִיעִי בְּאָסְפְּכֶם אֶת תְּבוּאַת הָאָרֶץ תָּחֹגּוּ אֶת חַג יְהוָה שִׁבְעַת יָמִים בַּיּוֹם הָרִאשׁוֹן שַׁבָּתוֹן וּבַיּוֹם הַשְּׁמִינִי שַׁבָּתוֹן
- 3Móz 23:41: וְחַגֹּתֶם אֹתוֹ חַג לַיהוָה שִׁבְעַת יָמִים בַּשָּׁנָה חֻקַּת עוֹלָם לְדֹרֹתֵיכֶם בַּחֹדֶשׁ הַשְּׁבִיעִי תָּחֹגּוּ אֹתוֹ
- 4Móz 29:12: וּבַחֲמִשָּׁה עָשָׂר יוֹם לַחֹדֶשׁ הַשְּׁבִיעִי מִקְרָא קֹדֶשׁ יִהְיֶה לָכֶם כָּל מְלֶאכֶת עֲבֹדָה לֹא תַעֲשׂוּ וְחַגֹּתֶם חַג לַיהוָה שִׁבְעַת יָמִים

**Sefaria (tévedhet):** feast. In Palm. חגגו is n.pr. VogNo. 61; cf. also Ph. n.pr. חגי, חגת);— Qal Pf. 2 mpl. חַגֹּתֶם Ex 12:14 + 2 times; Impf. 2 ms

## T3fb13fb0f959 (H6886 צָֽרְפַת)

> **Az előző szakasz vége:** …H6886. Tsarephath

> **Szakasz:** צָֽרְפַת proper name, of a location Σαρεπτα: on coast south of Sidon (? smelting-place; on strange form compare Lag^BN 84; Assyrian Ṣariptu Dl^Pa 284 COT^1Kin 17:9; Egyptian Da-ïra-pu-ti WMM^As.u.Eur.184); — צ׳ Obadiah 20; צָֽרְפָ֫תָה 17:9-10, (so Gi; ⟦HELY⟧ van d. H. Baer); modern Ṣarfend Rob^BR ii. 474 ff. Pietschm^Phön. 58 f..

- A: `־פַ֫תָה`
- B: `פַ֫תָה-`

**Versek (TAHOT):**

- 1Kir 17:9: קוּם לֵךְ צָרְפַתָ האֲשֶׁר לְצִידוֹן וְיָשַׁבְתָּ שָׁם הִנֵּה צִוִּיתִי שָׁם אִשָּׁה אַלְמָנָה לְכַלְכְּלֶךָ

**Sefaria (tévedhet):** ti̥ WMMAs. u. Eur. 184);—צ׳ Ob 20; צָֽרְפָ֫תָה 1 K 17:9, 10 (so Gi; -פַ֫תָה van d. H. Baer); mod. Ṣarfend RobBR ii. 474 ff. PietschmPhön. 58 f

## T0616456c2248 (H5824 עִזְקָא)

> **Az előző szakasz vége:** …H5824. izqah

> **Szakasz:** [עִזְקָה] noun feminine signet-ring (ᵑ7 Syriac; √ עזק = surroung, see Biblical Hebrew); — suffix עִזְקְתֵהּ Dan 6:18; plural construct ⟦HELY⟧ 6:18.

- A: `קָת-`
- B: `־קָת`

**Versek (TAHOT):**

- Dán 6:17: וְהֵיתָיִת אֶבֶן חֲדָה וְשֻׂמַת עַל פֻּם גֻּבָּ אוְחַתְמַהּ מַלְכָּ אבְּעִזְקְתֵהּ וּבְעִזְקָת רַבְרְבָנוֹהִי דִּי לָא תִשְׁנֵא צְבוּ בְּדָנִיֵּאל

**Sefaria (tévedhet):** nincs

## T026aabeef321 (H2474 חַלּוֹן)

> **Az előző szakasz vége:** …H2474. challon

> **Szakasz:** חַלּוֺן noun masculine^Josh 2:18 and feminine^Ezek 40:16 window, absolute הַחַלּוֺן Gen 26:8 12t.; construct חַלּוֺן 8:6; Prov 7:6; suffix חַלּוֺנָו֯ Ezek 40:22; masculine plural חַלּוֺנִים 40:25 3t.; construct חַלּוֺנֵי 1Kin 6:4; suffix חַלּוֺנָי֑ Jer 22:14 (defective plural Ges^§ 87 (1) c, dual Ew^§ 177 a, but read יָ֯ו סָפוֺן Mich Hi Gf Or Gie); חַלּוֺנֵינוּ 9:20; feminine חַלּוֺנוֺת Ezek 40:16 4t.; חַלֹּנוֺת Song 2:9 3t.; window פָּתַח ח׳ open the window Gen 8:6 (P) 2Kin 13:17; עלה בח׳ Jer 9:20; בעד הח׳ through the window Gen 26:8; Josh 2:15 (J) Judg 5:28; 1Sam 19:12; 2Sam 6:16 = 1Chr 15:29; 2Kin 9:30; Joel 2:9; latticed windows 1Kin 6:4; Ezek 40:16; 41:16, 26; בּח׳ Josh 2:18, 21 (J) Prov 7:6; Zeph 2:14; ⟦HELY⟧ 2Kin 9:32; ׳מִן־הח Song 2:9; windows of palace, קָרַע לוֺ חַלּוֺנָי(וׅ Jer 22:14 cutteth him out his windows; of the gates of Ezekiel's temple Ezek 40:16, 22, 25 (twice in verse); 40:29, 33, 36, of the temple itself 41:16 (twice in verse).

- A: `אֶל־הח׳`
- B: `׳אֶל־הח`

**Versek (TAHOT):**

- 2Kir 9:32: וַיִּשָּׂא פָנָיו אֶל הַחַלּוֹן וַיֹּאמֶר מִי אִתִּי מִי וַיַּשְׁקִיפוּ אֵלָיו שְׁנַיִם שְׁלֹשָׁה סָרִיסִים
- Sof 2:14: וְרָבְצוּ בְתוֹכָהּ עֲדָרִים כָּל חַיְתוֹ גוֹי גַּם קָאַת גַּם קִפֹּד בְּכַפְתֹּרֶיהָ יָלִינוּ קוֹל יְשׁוֹרֵר בַּחַלּוֹן חֹרֶב בַּסַּף כִּי אַרְזָה עֵרָה
- Péld 7:6: כִּי בְּחַלּוֹן בֵּיתִי בְּעַד אֶשְׁנַבִּי נִשְׁקָפְתִּי
- Én 2:9: דּוֹמֶה דוֹדִי לִצְבִי אוֹ לְעֹפֶר הָאַיָּלִים הִנֵּה זֶה עוֹמֵד אַחַר כָּתְלֵנוּ מַשְׁגִּיחַ מִן הַחֲלֹּנוֹת מֵצִיץ מִן הַחֲרַכִּים
- Józs 2:18: הִנֵּה אֲנַחְנוּ בָאִים בָּאָרֶץ אֶת תִּקְוַת חוּט הַשָּׁנִי הַזֶּה תִּקְשְׁרִי בַּחַלּוֹן אֲשֶׁר הוֹרַדְתֵּנוּ בוֹ וְאֶת אָבִיךְ וְאֶת אִמֵּךְ וְאֶת אַחַיִךְ וְאֵת כָּל בֵּית אָבִיךְ תַּאַסְפִי אֵלַיִךְ הַבָּיְתָ ה
- Ez 41:16: הַסִּפִּים וְהַחַלּוֹנִים הָאֲטֻמוֹת וְהָאַתִּיקִים סָבִיב לִשְׁלָשְׁתָּם נֶגֶד הַסַּף שְׂחִיף עֵץ סָבִיב סָבִיב וְהָאָרֶץ עַד הַחַלֹּנוֹת וְהַחַלֹּנוֹת מְכֻסּוֹת

**Sefaria (tévedhet):** 41:16, 26; בּח׳ Jos 2:18, 21 (J) Pr 7:6 Zp 2:14; אֶל־הח׳ 2 K 9:32; מִן־הח׳ Ct 2:9; windows of palace, קָרַע לוֹ

## T2ff995c88593 (H3149 יְזִיאֵל)

> **Az előző szakasz vége:** …H3149. Yezivel

> **Szakasz:** or Yeziel ⟦HELY⟧ proper name, masculine one of David's heroes וִיזִו֯אֵל 1Chr 12:3.

> **A következő szakasz eleje:** יִזִּיָּה see below נזה.…

- A: `[יזואל יְזִיאֵל,]`
- B: `[יְזִיאֵל, יזואל]`

**Versek (TAHOT):**

- 1Krón 12:3: הָרֹאשׁ אֲחִיעֶזֶר וְיוֹאָשׁ בְּנֵי הַשְּׁמָעָה הַגִּבְעָתִי וִיזִיאֵל וָפֶלֶט בְּנֵי עַזְמָוֶת וּבְרָכָה וְיֵהוּא הָעֲנְּתֹתִי

**Sefaria (tévedhet):** nincs

## Tcfdf03e11cb1 (H8432 תָּ֫וֶךְ)

> **Az előző szakasz vége:** …H8432. tavek

> **Szakasz:** תָּ֫וֶךְ substantive midst (Late Hebrew id., also denominative תִּוֵּוךְ; √ unknown; not apparently in cognate languages); — absolute תָּ֫וֶךְ Gen 15:10 +; construct תּוֺךְ 1:6 +; תּוֺכִי, תּוֺכוֺ, etc., 2 feminine singular תּוֺכֵּ֫ כִי Psa 116:19; 135:9, תּוֺכֹה Ezek 48:15, 21, תּוֺכֲכֶם Gen 23:9 +, תּוֺכָ֫הְנָה Ezek 16:53 (Ges^§ 91f); — midst, whether of a space or place, a number of people or things, or of a ⟦HELY⟧ absolute Judg 16:29 עַמּוּדֵי הַתָּוֶךְ = the middle columns, Jer 39:3 בַּתָּוֶךְ הַתּ׳, שַׁעַר Gen 15:10 וַיְבַתֵּר אֹתָם בַּתּ׳, Num 35:5 וְהָעִיר בַּתָּוֶךְ, Josh 8:22; Judg 15:4; Isa 66:17 אַחַר אֶחָד בַּתָּוֶךְ; construct 1Kin 8:64 קִדַּשׁ הַמֶּלֶךְ אֶת־תּוֺךְ הֶחָצֵר, Ezek 15:4 וְתוֺכוֺ נָחָר; usually with preposition, as בְּ (often = an emphasis in, in the very heart and midst of), Gen 1:6 בְּתוֺךְ הַמַּיִם, 2:9 בְּת׳ הַגָּן, 9:21 בְּת׳ אָהֳלֹה, 18:24 בְּת׳ הָעִיר, 37:7 בְּת׳ הַשָּׁדֶה, Exod 11:4 אני יוצא בת׳ מצרים, 39:3, Josh 8:9 בְּת׳ הָעָם, Judg 7:16 בת׳ הַכַּ דִּים, 1Kin 3:20 בְּת׳ הַלַּיְלָה; בְּתוֺכָהּ (of land or city) Num 13:32; Isa 7:6, etc.; in Ezekiel בְּתוֺכֵךְ, בְּתוֺכָהּ, etc., of sins done, or judgment to be wrought, in the very midst of Jerusalem, Ezek 5:8, 10; 9:4; 22:3, 7, 9, 13 +; בְּת׳ מֵעַי Psa 22:15; 40:9 בְּת׳ לִבִּי בְּת׳, תּוֺרָֽתְךָ מֵעָ֫י 40:11, compare Prov 4:21; after verbs of motion, = into Exod 14:27; 1Sam 9:14, = through Exod 14:29; Num 33:8; Ezek 9:4; Neh 9:11; of a number of persons = among (not nEcess. of the actual middle), Gen 40:20 בְּת׳ עֲבָדָיו, בְּתוֺכֵנוּ 23:6, בְּתוֺכָם 1Sam 10:10; Job 1:6, etc., הַגָּר בְּתוֺכֲכֶם Lev 17:8, 10, 13 +; = between (of things arranged by twos) Exod 39:25 in P often (12 t.) of the divinE presence, or dwelling, in the midst of Israel, 25:8; 29:45-46, Lev 15:31; 16:16 + (Carpenter^Hex. i. 209, ed. 2, 410; J E D in such cases have always קֶרֶב), so Ezek 37:26, 28; 43:7, 9, compare Hag 2:5; מִן, as Gen …

- A: `linE:`
- B: `line:`

**Versek (TAHOT):**

- Bír 16:29: וַיִּלְפֹּת שִׁמְשׁוֹן אֶת שְׁנֵי עַמּוּדֵי הַתָּוֶךְ אֲשֶׁר הַבַּיִת נָכוֹן עֲלֵיהֶם וַיִּסָּמֵךְ עֲלֵיהֶם אֶחָד בִּימִינוֹ וְאֶחָד בִּשְׂמֹאלוֹ
- Jer 39:3: וַיָּבֹאוּ כֹּל שָׂרֵי מֶלֶךְ בָּבֶל וַיֵּשְׁבוּ בְּשַׁעַר הַתָּוֶךְ נֵרְגַל שַׂר אֶצֶר סַמְגַּר נְבוּ שַׂר סְכִים רַב סָרִיס נֵרְגַל שַׂר אֶצֶר רַב מָג וְכָל שְׁאֵרִית שָׂרֵי מֶלֶךְ בָּבֶל
- Ez 16:53: וְשַׁבְתִּי אֶת שְׁבִיתְהֶן אֶת שְׁבוּת סְדֹם וּבְנוֹתֶיהָ וְאֶת שְׁבוּת שֹׁמְרוֹן וּבְנוֹתֶיהָ וּשְׁבוּת שְׁבִיתַיִךְ בְּתוֹכָהְנָה
- 1Móz 15:10: וַיִּקַּח לוֹ אֶת כָּל אֵלֶּה וַיְבַתֵּר אֹתָם בַּתָּוֶךְ וַיִּתֵּן אִישׁ בִּתְרוֹ לִקְרַאת רֵעֵהוּ וְאֶת הַצִפֹּר לֹא בָתָר
- 1Móz 23:9: וְיִתֶּן לִי אֶת מְעָרַת הַמַּכְפֵּלָה אֲשֶׁר לוֹ אֲשֶׁר בִּקְצֵה שָׂדֵהוּ בְּכֶסֶף מָלֵא יִתְּנֶנָּה לִי בְּתוֹכְכֶם לַאֲחֻזַּת קָבֶר

**Sefaria (tévedhet):** f, תּוֹכֲכֶם Gn 23:9 +, תּוֹכָ֑הְנָה † Ez 16:53 (Ges§ 91 f);—midst, whether of a space or place, a number of people or things, or of a line: abs. †Ju 16:29

## Ta30f9e069728 (H5612 סֵ֫פֶר)

> **Az előző szakasz vége:** …geneal. register, ס׳ תּוֺלְדוֺת Gen 5:1 (P), ס׳ הַיַּ֫חַשׂ Neh 7:5.

> **Szakasz:** law-book, ס׳ הַבְּרִית Exod 24:7 (E), 2Kin 23:2 2Chr 34:30; 2Kin 23:21; ס׳ הַתּוֺרָה Deut 28:61; 29:20; 30:10; 31:26; Josh 1:8; 8:34 (all D), 2Kin 22:8 2Chr 34:15; 2Kin 22:11; Neh 8:3; ס׳ תּוֺרַת אֱלֹהִים Josh 24:26 (E), Neh 8:8 (reading ס׳ תּוֺרַת, so ᵐ5, compare Talmud^Nedarim37b), 8:18; 9:3; ס׳ תּוֺרַת ⟦HELY⟧ 17:9; 34:14; ס׳ תּוֺרַת משֶׁה Josh 8:31; 23:6 (both D), 2Kin 14:6; Neh 8:1; ס׳ משֶׁה2Chr 25:4; 35:12; Neh 13:1.

> **A következő szakasz eleje:** d. book of poems, ס׳ מִלְחֲמֹת י׳ Num 21:14 (JE), ס׳ הַיָּשָׁר Josh 10:13 (JE), 2Sam 1:18.…

- A: `י׳ 2Chr`
- B: `י׳2Chr`

**Versek (TAHOT):**

- 2Krón 17:9: וַיְלַמְּדוּ בִּיהוּדָה וְעִמָּהֶם סֵפֶר תּוֹרַת יְהוָה וַיָּסֹבּוּ בְּכָל עָרֵי יְהוּדָה וַיְלַמְּדוּ בָּעָם
- 2Krón 34:14: וּבְהוֹצִיאָם אֶת הַכֶּסֶף הַמּוּבָא בֵּית יְהוָה מָצָא חִלְקִיָּהוּ הַכֹּהֵן אֶת סֵפֶר תּוֹרַת יְהוָה בְּיַד מֹשֶׁה
- Neh 9:3: וַיָּקוּמוּ עַל עָמְדָם וַיִּקְרְאוּ בְּסֵפֶר תּוֹרַת יְהוָה אֱלֹהֵיהֶם רְבִעִית הַיּוֹם וּרְבִעִית מִתְוַדִּים וּמִשְׁתַּחֲוִים לַיהוָה אֱלֹהֵיהֶם
- Neh 8:18: וַיִּקְרָא בְּסֵפֶר תּוֹרַת הָאֱלֹהִים יוֹם בְּיוֹם מִן הַיּוֹם הָרִאשׁוֹן עַד הַיּוֹם הָאַחֲרוֹן וַיַּעֲשׂוּ חָג שִׁבְעַת יָמִים וּבַיּוֹם הַשְּׁמִינִי עֲצֶרֶת כַּמִּשְׁפָּט
- Józs 8:31: כַּאֲשֶׁר צִוָּה מֹשֶׁה עֶבֶד יְהוָה אֶת בְּנֵי יִשְׂרָאֵל כַּכָּתוּב בְּסֵפֶר תּוֹרַת מֹשֶׁה מִזְבַּח אֲבָנִים שְׁלֵמוֹת אֲשֶׁר לֹא הֵנִיף עֲלֵיהֶן בַּרְזֶל וַיַּעֲלוּ עָלָיו עֹלוֹת לַיהוָה וַיִּזְבְּחוּ שְׁלָמִים
- Józs 23:6: וַחֲזַקְתֶּם מְאֹד לִשְׁמֹר וְלַעֲשׂוֹת אֵת כָּל הַכָּתוּב בְּסֵפֶר תּוֹרַת מֹשֶׁה לְבִלְתִּי סוּר מִמֶּנּוּ יָמִין וּשְׂמֹאול

**Sefaria (tévedhet):** K 22:8 = 2 Ch 34:15, 2 K 22:11; Ne 8:3; †ס׳ תּוֹרַת אֱלֹהִים Jos 24:26 (E), Ne 8:8 (reading ס׳ תּוֹרַת, so 𝔊, cf. Talm. Nedarim 37

## T0cf12943b24c (H2346 חוֹמָה)

> **Az előző szakasz vége:** …H2346. chomah

> **Szakasz:** חוֺמָה noun feminine wall (as protection; construct חמת MI^21; 21) — absolute ח׳ Lev 25:29 59t. (including לְהַחוֺמָה Neh 12:38); חֹמָה Exod 14:29 8t.; construct חוֺמַת Josh 6:5 28t.; suffix חוֺמָתָהּ Nahum 2:6; 3:8; pl, absolute ⟦HELY⟧ 8:5; Isa 26:1; חֹמוֺת Song 5:7; construct חוֺמוֺת Psalm 51:20; חוֺמֹת 2Kin 25:10 9t.; suffix חוֺמֹתַי Isa 56:5; חֹמֹתֶיךָ Deut 28:52; Isa 25:12; חוֺמוֺתַיִךְ Ezek 26:10, 12; 27:11 (twice in verse); חוֺמֹתַיִךְ Isa 49:16 2t.; חֹמֹתַיִךְ 60:10; חֹמוֺתָ֑יִךְ Ezek 26:9; חוֺמוֺתֶיהָ Jer 50:15; חוֺמֹתֶיהָ Psa 55:11; Jer 1:15; dual חוֺמֹתַיִם Isa 22:11; חֹמֹתַיִם 2Kin 25:4 = Jer 52:7; חֹמֹתָ֑יִם 39:4 (on form see Ol^§ 113 a); —

> **A következő szakasz eleje:** 1 usually term for wall of city Deut 28:52; Josh 2:15; 6:5, 20 (all J E), 1Sam 31:10, 12; 2Sam 11:20-21, (twice in verse); 2Kin 18:26-27, = Isa 36:11; 36:12; Amos 1:7; 1:10; 1:14; Isa 2:15; Isaiah 22:…

- A: `חוֺמוֺת 2Chr`
- B: `חוֺמוֺת2Chr`

**Versek (TAHOT):**

- 2Krón 8:5: וַיִּבֶן אֶת בֵּית חוֹרוֹן הָעֶלְיוֹן וְאֶת בֵּית חוֹרוֹן הַתַּחְתּוֹן עָרֵי מָצוֹר חוֹמוֹת דְּלָתַיִם וּבְרִיחַ
- Ézs 26:1: בַּיּוֹם הַהוּא יוּשַׁר הַשִּׁיר הַזֶּה בְּאֶרֶץ יְהוּדָה עִיר עָז לָנוּ יְשׁוּעָה יָשִׁית חוֹמוֹת וָחֵל
- Náh 3:8: הֲתֵיטְבִי מִנֹּא אָמוֹן הַיֹּשְׁבָה בַּיְאֹרִים מַיִם סָבִיב לָהּ אֲשֶׁר חֵיל יָם מִיָּם חוֹמָתָהּ
- Náh 2:5: יִזְכֹּר אַדִּירָיו יִכָּשְׁלוּ בַּהֲלִיכָתָם יְמַהֲרוּ חוֹמָתָהּ וְהֻכַן הַסֹּכֵךְ
- Én 5:7: מְצָאֻנִי הַשֹּׁמְרִים הַסֹּבְבִים בָּעִיר הִכּוּנִי פְצָעוּנִי נָשְׂאוּ אֶת רְדִידִי מֵעָלַי שֹׁמְרֵי הַחֹמוֹת
- Zsolt 51:20: הֵיטִיבָ הבִרְצוֹנְךָ אֶת צִיּוֹן תִּבְנֶה חוֹמוֹת יְרוּשָׁלִָם

**Sefaria (tévedhet):** cstr. חוֹמַת Jos 6:5 + 28 times; sf. חוֹמָתָהּ Na 2:6; 3:8; pl. abs. חוֹמוֹת 2 Ch 8:5; Is 26:1; חֹמוֹת Ct 5:7; cstr. חוֹמוֹת ψ 51:20

## Tf834f7743d24 (H2388 חָזַק)

> **Az előző szakasz vége:** …hence also hold, contain, followed by accusative 2Chr 4:5.

> **Szakasz:** (especially Chronicles) Perfect הִתְחַזַּק2Chr 13:7 3t., etc., Imperfect וַיִּתְחַזֵּק Gen 48:2 7t.; וַיִּתְחַזַּק2Chr 21:4; 32:5; יִתְחַזָּ֑קוּ Ezek 7:13 (but Sm Co read Hiph`il), etc.; Imperative הִתְחַזַּק 1Kin 20:22; הִתְחַזְּקוּ 1Sam 4:9; Infinitive construct ⟦HELY⟧ 13:8; 16:9; Participle מִתְחַזֵּק 2Sam 3:6; Dan 10:21; plural מִתְחַזְּקִים 1Chr 11:10; —

> **A következő szakasz eleje:** 1 strengthen oneself 2Sam 3:6; 1Kin 20:22; 2Chr 1:1; 12:13; 13:21; 21:4; 23:1; 25:11; 27:6; followed by עַל against17:1; gain strength Ezra 7:28; Dan 10:19, compare הִתְח׳ ביהוה 1Sam 30:6; figurative=…

- A: `לְהִתְחַזֵּק2Chr`
- B: `לְהִתְחַזֵּק 2Chr`

**Versek (TAHOT):**

- 2Krón 13:8: וְעַתָּה אַתֶּם אֹמְרִים לְהִתְחַזֵּק לִפְנֵי מַמְלֶכֶת יְהוָה בְּיַד בְּנֵי דָוִיד וְאַתֶּם הָמוֹן רָב וְעִמָּכֶם עֶגְלֵי זָהָב אֲשֶׁר עָשָׂה לָכֶם יָרָבְעָם לֵאלֹהִים
- 2Krón 16:9: כִּי יְהוָה עֵינָיו מְשֹׁטְטוֹת בְּכָל הָאָרֶץ לְהִתְחַזֵּק עִם לְבָבָם שָׁלֵם אֵלָיו נִסְכַּלְתָּ עַל זֹאת כִּי מֵעַתָּה יֵשׁ עִמְּךָ מִלְחָמוֹת
- 1Sám 4:9: הִתְחַזְּקוּ וִהְיוּ לַאֲנָשִׁים פְּלִשְׁתִּים פֶּן תַּעַבְדוּ לָעִבְרִים כַּאֲשֶׁר עָבְדוּ לָכֶם וִהְיִיתֶם לַאֲנָשִׁים וְנִלְחַמְתֶּם
- 2Sám 3:6: וַיְהִי בִּהְיוֹת הַמִּלְחָמָה בֵּין בֵּית שָׁאוּל וּבֵין בֵּית דָּוִד וְאַבְנֵר הָיָה מִתְחַזֵּק בְּבֵית שָׁאוּל
- Dán 10:21: אֲבָל אַגִּיד לְךָ אֶת הָרָשׁוּם בִּכְתָב אֱמֶת וְאֵין אֶחָד מִתְחַזֵּק עִמִּי עַל אֵלֶּה כִּי אִם מִיכָאֵל שַׂרְכֶם
- 1Kir 20:22: וַיִּגַּשׁ הַנָּבִיא אֶל מֶלֶךְ יִשְׂרָאֵל וַיֹּאמֶר לוֹ לֵךְ הִתְחַזַּק וְדַע וּרְאֵה אֵת אֲשֶׁר תַּעֲשֶׂה כִּי לִתְשׁוּבַת הַשָּׁנָה מֶלֶךְ אֲרָם עֹלֶה עָלֶיךָ

**Sefaria (tévedhet):** times; יֶחְזְקוּ Is 28:22; Imv. חֲזַק Dt 12:23 +; חִזְקוּ Dt 31:6 +; Inf. cstr. לְחָזְקָה 2 K 12:13; sf. לְחָזְקָהּ Ez 30:21; Pt. חָזֵק Ex 19:19 2 S

## Tc5857c2f916d (H8451 תּוֹרָה)

> **Az előző szakasz vége:** …law (properly direction): namely

> **Szakasz:** of special laws, singular of Feast of ⟦HELY⟧ Exod 13:9 (J), sabbath 16:4 (J); of direction given by priests in particular case Deut 17:11; of statutes of priest's code Exod 12:49 (P), Lev 6:2; 6:7; 6:18; 7:1, 7, 11, 37; 11:46; 12:7; 13:59; 14:2, 32, 54, 57; 15:32; Num 5:29-30, 6:13, 21 (twice in verse); 15:16, 29; 19:2, 14; 31:21 (P); תּוֺרַת הַבָּיִת Ezek 43:12 (twice in verse); ח ׳בֵּין לְמִצְוָה 2Chr 19:10; plural תּוֺרוֺת laws, || חקים Exod 18:16, 20 (E; of decisions in civil cases given by Moses), Psa 105:45; || מצות Exod 16:28 (J); || מצות, חקות Gen 26:5 (J); || חקים משׁפטים Lev 26:46 (H); || ברית, חק Isa 24:5; || מצות חקים, משׁפטים, Neh 9:13; the laws of the new temple Ezek 43:11; 44:5, 24; those laws in which men should walk Jer 32:23 (Kt).

> **A következő szakasz eleje:** b. of codes of law, (1) הַתּוֺרָה as written in the code of the covenant, || הַמִּצְוָה Exod 24:12 (E); ספר תּוֺרַת אלהים Josh 24:26 (E); probably also Deut 33:4, || משׁפטים 33:10, || בְּרִית Hosea 8:1…

- A: `Maƒƒoth`
- B: `Maṣṣoth`

**Versek (TAHOT):**

- 2Móz 13:9: וְהָיָה לְךָ לְאוֹת עַל יָדְךָ וּלְזִכָּרוֹן בֵּין עֵינֶיךָ לְמַעַן תִּהְיֶה תּוֹרַת יְהוָה בְּפִיךָ כִּי בְּיָד חֲזָקָה הוֹצִאֲךָ יְהֹוָה מִמִּצְרָיִם
- 2Móz 16:4: וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה הִנְנִי מַמְטִיר לָכֶם לֶחֶם מִן הַשָּׁמָיִם וְיָצָא הָעָם וְלָקְטוּ דְּבַר יוֹם בְּיוֹמוֹ לְמַעַן אֲנַסֶּנּוּ הֲיֵלֵךְ בְּתוֹרָתִי אִם לֹא
- 5Móz 17:11: עַל פִּי הַתּוֹרָה אֲשֶׁר יוֹרוּךָ וְעַל הַמִּשְׁפָּט אֲשֶׁר יֹאמְרוּ לְךָ תַּעֲשֶׂה לֹא תָסוּר מִן הַדָּבָר אֲשֶׁר יַגִּידוּ לְךָ יָמִין וּשְׂמֹאל

**Sefaria (tévedhet):** Ch 15:3. 2. law (proposes direction): viz. a. of special laws, sg. of Feast of Maṣṣoth Ex 13:9 (J), sabbath 16:4 (J); of direction given by priests in

## Ta604fbb548d2 (H6969 קִינֵן)

> **Az előző szakasz vége:** …H6969. qonen

> **Szakasz:** [קוֺנֵן] verb denominative Po`l. chant a קִינָה; — Perfect3plural consecutive וְקוֺנְנוּ Ezek 27:32 (עַל person), suffix (cognate) ⟦HELY⟧ 32:16; Imperfect3masculine singular וַיְקֹנֵן 2Sam 1:17 (with accusative of congnate meaning with verb + עַל person), compare (עַל person only), 2Chr 35:25 and (אֶל person) 2Sam 3:33; 3feminine plural תְּקוֺנֶנָּה with accusative of congnate meaning with verb, Ezek 32:16, + עַל person 32:16; Participle as substantive Jer 9:16 (professional) wailing women.

- A: `וְקוֺנְנוּהָ`
- B: `וְקוֺנְוּהָ`

**Versek (TAHOT):**

- Ez 32:16: קִינָה הִיא וְקוֹנְנוּהָ בְּנוֹת הַגּוֹיִם תְּקוֹנֵנָּה אוֹתָהּ עַל מִצְרַיִם וְעַל כָּל הֲמוֹנָהּ תְּקוֹנֵנָּה אוֹתָהּ נְאֻם אֲדֹנָי יְהוִה
- Ez 27:32: וְנָשְׂאוּ אֵלַיִךְ בְּנִיהֶם קִינָה וְקוֹנְנוּ עָלָיִךְ מִי כְצוֹר כְּדֻמָה בְּתוֹךְ הַיָּם
- 2Sám 1:17: וַיְקֹנֵן דָּוִד אֶת הַקִּינָה הַזֹּאת עַל שָׁאוּל וְעַל יְהוֹנָתָן בְּנוֹ

**Sefaria (tévedhet):** nincs

## Tb75580dc8f75 (H2520 חֶלְקָת֙)

> **Az előző szakasz vége:** …H2520. Chelqath

> **Szakasz:** חֶלְקָת֨ proper name, of a location (portion, possession) city in Asher Josh 21:31, ᵐ5 Ξελκατ, A Θελκαθ, ᵐ5^L Ξαλκαθ, = חֶלְקַת 19:25 ᵐ5 Ελεκεθ, A ⟦HELY⟧ ᵐ5^L Ελκαθ.

- A: `Χελκαθ,`
- B: `Ξελκαθ,`

**Versek (TAHOT):**

- Józs 19:25: וַיְהִי גְּבוּלָם חֶלְקַת וַחֲלִי וָבֶטֶן וְאַכְשָׁף
- Józs 21:31: אֶת חֶלְקָת וְאֶת מִגְרָשֶׁהָ וְאֶת רְחֹב וְאֶת מִגְרָשֶׁהָ עָרִים אַרְבַּע

**Sefaria (tévedhet):** nincs

## T2095aafe5469 (H2790 חָרַשׁ)

> **Az előző szakasz vége:** …devise (as one who works in, practises), usually bad sense, object רָעָה Prov 3:29, רַע 6:14; מַחְשְׁבוֺת אָוֶן 6:18, חֹרְשֵׁירַע 12:20; 14:22; but also חֹרְשֵׁי טוֺב 14:22.

> **Szakasz:** ⟦HELY⟧ singular צִיּוֺן שָׂדֶה תֵּחָרֵשׁ Micah 3:12 Zion, as a field she shall be ploughed = Jer 26:18.

> **A következő szakasz eleje:** Hiph`il Participle מַחֲרִישׁ רָעָה עַל־ 1Sam 23:9 fabricating mischief against (see Dr, and compare We).…

- A: `Imperfect 3 feminine`
- B: `Imperfect3feminine`

**Versek (TAHOT):**

- Mik 3:12: לָכֵן בִּגְלַלְכֶם צִיּוֹן שָׂדֶה תֵחָרֵשׁ וִירוּשָׁלִַם עִיִּין תִּהְיֶה וְהַר הַבַּיִת לְבָמוֹת יָעַר
- Jer 26:18: מִיכָה הַמּוֹרַשְׁתִּי הָיָה נִבָּא בִּימֵי חִזְקִיָּהוּ מֶלֶךְ יְהוּדָה וַיֹּאמֶר אֶל כָּל עַם יְהוּדָה לֵאמֹר כֹּה אָמַר יְהוָה צְבָאוֹת צִיּוֹן שָׂדֶה תֵחָרֵשׁ וִירוּשָׁלַיִם עִיִּים תִּהְיֶה וְהַר הַבַּיִת לְבָמוֹת יָעַר

**Sefaria (tévedhet):** 12:20; 14:22; but also חֹרְשֵׁי טוֹב v 22. Niph. Impf. 3 fs. צִיּוֹן שָׂדֶה תֵּחָרֵשׁ Mi 3:12 Zion, as a field she shall be ploughed = Je 26:18. Hiph

## Tc03ab1fa1171 (H6742 צְלִיל)

> **Az előző szakasz vége:** …or tselil צלול Kt, צְלִיל Qr noun masculine cake, round loaf; — צ׳ לֶחֶם שְׂעֹרִים Judg 7:13 (compare GFM).

> **Szakasz:** צלם (√ of following; Nö^ZMG xi (1886), 733 f. compare Arabic […], cut off (e.g. an ear, anose); — Late Hebrew צֶלֶם = Biblical Hebrew, so Assyrian ⟦HELY⟧ Sabean צלם Gildemeister^ZMG xxiv (1870), 180 CIS^iv, no. 2, 1. 4, Aramaic צַלְמָא, , Old Aramaic צלמא, so Nabataean, Palmyrene (also צלמתא of woman's statue)).

- A: `ṣalmu,`
- B: `ƒalmu,`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** nincs

## T2b3cb29f0130 (H3117 יוֹם)

> **Az előző szakasz vége:** …וגו הָאֶחָד יוֺם ׳עַד (ה)׃עַד יום Exod 12:18 until the 21st day, Lev 19:6 +; עַד־יוֺם מוֺתוֺ Judg 13:7; 1Sam 15:35; 2Sam 6:23 +, etc., see also (followed by infinitive)

> **Szakasz:** c above; עַד־הַיּוֺם until to-day, denoting especially permanence of a name or situation, or of result of an event, Gen 19:37-38, (J), 35:20 (E), 2Kin 10:27; Ezek 20:31 ; more often עַד־הַיּוֺם הַזֶּה until this day Gen 26:33 (J), Genesis 32:33 (P or R), 47:26 (J), 48:15 (E), Exod 10:6; Num 22:30 (both J), Deut 2:22; 3:14; 10:8; 11:4; 29:3; 34:6; Josh 4:9; 5:9; 6:25; 7:26 (twice in verse); 8:28-29, 9:27; 13:13; 14:14; 15:63; 16:10 (all J E), 22:3 (D), 22:17 (P), 23:8-9, (D), Judg 1:21, 26; 6:24; 10:4; 15:19; 18:12; 19:30; 1Sam 5:5; 6:18; 8:8; 12:2; 27:6; 29:3, 6, 8; 30:25; 2Sam 4:3; 6:8 = 1Chr 13:11; 2Sam 7:6 = 1Chr 17:5; 2Sam 18:18 + often; עַד־עֶצֶם הַיּוֺם הַזֶּה Josh 10:27 (JE), Ezek 2:3 (compare Lev 23:14 H); עַד־הַיּוֺם הַהוּא Judg 18:1; Neh 8:17. ⟦HELY⟧ once עַל־יוֺם טוֺב 1Sam 25:8 upon a good day, i.e. a day of social cheerfulness, feasting, rejoicing (with rare עַל temporal compare Dr; יוֺם טוֺב also Est 8:17; 9:19, 22, see טוֺב adjective )

- A: `masculine`
- B: `m.`

**Versek (TAHOT):**

- Neh 8:17: וַיַּעֲשׂוּ כָל הַקָּהָל הַשָּׁבִים מִן הַשְּׁבִי סֻכּוֹת וַיֵּשְׁבוּ בַסֻּכּוֹת כִּי לֹא עָשׂוּ מִימֵי יֵשׁוּעַ בִּן נוּן כֵּן בְּנֵי יִשְׂרָאֵל עַד הַיּוֹם הַהוּא וַתְּהִי שִׂמְחָה גְּדוֹלָה מְאֹד
- Bír 18:1: בַּיָּמִים הָהֵם אֵין מֶלֶךְ בְּיִשְׂרָאֵל וּבַיָּמִים הָהֵם שֵׁבֶט הַדָּנִי מְבַקֶּשׁ לוֹ נַחֲלָה לָשֶׁבֶת כִּי לֹא נָפְלָה לּוֹ עַד הַיּוֹם הַהוּא בְּתוֹךְ שִׁבְטֵי יִשְׂרָאֵל בְּנַחֲלָה
- 1Sám 25:8: שְׁאַל אֶת נְעָרֶיךָ וְיַגִּידוּ לָךְ וְיִמְצְאוּ הַנְּעָרִים חֵן בְּעֵינֶיךָ כִּי עַל יוֹם טוֹב בָּנוּ תְּנָ הנָּא אֵת אֲשֶׁר תִּמְצָא יָדְךָ לַעֲבָדֶיךָ וּלְבִנְךָ לְדָוִד
- 3Móz 23:14: וְלֶחֶם וְקָלִי וְכַרְמֶל לֹא תֹאכְלוּ עַד עֶצֶם הַיּוֹם הַזֶּה עַד הֲבִיאֲכֶם אֶת קָרְבַּן אֱלֹהֵיכֶם חֻקַּת עוֹלָם לְדֹרֹתֵיכֶם בְּכֹל מֹשְׁבֹתֵיכֶם
- Ez 2:3: וַיֹּאמֶר אֵלַי בֶּן אָדָם שׁוֹלֵחַ אֲנִי אוֹתְךָ אֶל בְּנֵי יִשְׂרָאֵל אֶל גּוֹיִם הַמּוֹרְדִים אֲשֶׁר מָרְדוּ בִי הֵמָּה וַאֲבוֹתָם פָּשְׁעוּ בִי עַד עֶצֶם הַיּוֹם הַזֶּה
- Józs 10:27: וַיְהִי לְעֵת בּוֹא הַשֶּׁמֶשׁ צִוָּה יְהוֹשֻׁעַ וַיֹּרִידוּם מֵעַל הָעֵצִים וַיַּשְׁלִכֻם אֶל הַמְּעָרָה אֲשֶׁר נֶחְבְּאוּ שָׁם וַיָּשִׂמוּ אֲבָנִים גְּדֹלוֹת עַל פִּי הַמְּעָרָה עַד עֶצֶם הַיּוֹם הַזֶּה

**Sefaria (tévedhet):** 2:3 (cf. Lv 23:14 H); עַד־הַיּוֹם הַהוּא †Ju 18:1 Ne 8:17. m. once עַל־יוֹם טוֹב 1 S 25:8 upon a good day, i.e. a day

## Tc28bf7e3a161 (H4640 מַעֲשַׂי)

> **Az előző szakasz vége:** …2Chr 34:8.

> **Szakasz:** sons of ⟦HELY⟧ 28:7.

> **A következő szakasz eleje:** 6 Levite 1Chr 6:25 reading מַעֲשֵׂיָה for בַּעֲשֵׂיָה ᵑ0 q. v., compare Kit. מַעֲשֵׂיָה of various post-exile men:…

- A: `Ahaz2Chr`
- B: `Ahaz 2Chr`

**Versek (TAHOT):**

- 2Krón 28:7: וַיַּהֲרֹג זִכְרִי גִּבּוֹר אֶפְרַיִם אֶת מַעֲשֵׂיָהוּ בֶּן הַמֶּלֶךְ וְאֶת עַזְרִיקָם נְגִיד הַבָּיִת וְאֶת אֶלְקָנָה מִשְׁנֵה הַמֶּלֶךְ

**Sefaria (tévedhet):** nincs

## Te2c00cee02b9 (H7287 רָדָה)

> **Az előző szakasz vége:** …H7287. radah

> **Szakasz:** I. [רָדָה] verb have dominion, rule, dominate (Late Hebrew ⟦HELY⟧ רָדָא, chastise; Arabic رَدَى tread, trample; Syriac ܪܕܳܐ chastise, also (and so Assyrian radû) go, flow); —

> **A következő szakasz eleje:** Qal Perfect3plural consecutive וְרָדוּ Isa 14:2; Lev 26:17; 2masculine plural רְדִיתֶם Ezek 34:4; Imperfect3masculine singular suffix יִרְדֶּנּוּ Lev 25:53, וַיִּרְדֶּ֑נָּה Lam 1:13, jussive וְיֵרְדְּ…

- A: `רָדָה, ᵑ7^Jon`
- B: `ᵑ7 רָדָה,^Jon`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** רָדָה vb. have dominion, rule, dominate (NH רָדָה, 𝔗Jon רְדָא, chastise; Arabic رَدَى tread, trample; Syriac ܪܕܳܐ chastise, also (and so

## Tdaf9c9475885 (H8548 תָּמִיד)

> **Az előző szakasz vége:** …earliest and oftenest as adverb, continually:

> **Szakasz:** of going on without interruption = continuously, Hosea 12:7; Jer 6:7; Nahum 3:19; Isa 21:8; 49:16; 51:13 (+ כָּל־הַיּוֺם), 52:5 (+ id.), 60:11 (|| יוֺמָם וָלַיְלָה, 62:6 (+ כָּל־הַיּוֺם וְכָל־הַלַּיְלָה), 65:3; Obadiah 16; Hab 1:17; Deut 11:12; 1Kin 10:8 2Chr 9:7; 1Chr 16:11, 37; especially (sometimes hyperbole) in Psalms : Psa 16:8; 25:15; 34:2 (|| בְּכָל־עֵת), 35:27; compare 40:17; 70:5; 38:18; 40:12; 50:8; 51:5; 69:24; 71:6; 71:14; 72:15; 73:23; 74:23; 105:4; 109:15; 109:19; 119:44 (+ לְעוֺלָם וֶָעך׃), Psalm 119:109; ⟦HELY⟧ (so also 16:5, for תומי ᵑ0, Bi Che; תּוֺסיף Ol Bae); Prov 5:19 (|| בִּכָל־עֵת), 6:21; 15:15; 28:14; also Ezek 38:8 (strike out ᵑ6 Co Toy^Hpt. Berthol), Lev 6:6 (P; of fire, || לֹא תִכְבֶּה), and Ezek 46:14 (but ᵐ5 תּ׳ חֻקַּת Co Berthol); also in ritual, Lev 24:8 (H), compare Exod 25:30 (P; shew-bread), Lev 24:2-3, 4 (H), compare Exod 27:20 (P; of lamp), 28:29-30, 38.

> **A következő szakasz eleje:** b. of regular repetition: meals 2Sam 9:7, 10, 13; 2Kin 25:29 = Jer 52:33; journeys 2Kin 4:9; compare Num 9:16; Psa 71:3; of ritual: sacrifice, לַיּוֺם תָּמִיד Exod 29:38; compare 1Chr 16:40; 23:31; 2C…

- A: `v<Bible/VERSE ONLY:119:117`
- B: `119:117`

**Versek (TAHOT):**

- Zsolt 119:109: נַפְשִׁי בְכַפִּי תָמִיד וְתוֹרָתְךָ לֹא שָׁכָחְתִּי
- Zsolt 16:5: יְהוָה מְנָת חֶלְקִי וְכוֹסִי אַתָּה תּוֹמִיךְ גּוֹרָלִי
- Zsolt 119:44: וְאֶשְׁמְרָה תוֹרָתְךָ תָמִיד לְעוֹלָם וָעֶד
- Zsolt 109:19: תְּהִי לוֹ כְּבֶגֶד יַעְטֶה וּלְמֵזַח תָּמִיד יַחְגְּרֶהָ
- Zsolt 109:15: יִהְיוּ נֶגֶד יְהוָה תָּמִיד וְיַכְרֵת מֵאֶרֶץ זִכְרָם
- Péld 5:19: אַיֶּלֶת אֲהָבִים וְיַעֲלַת חֵן דַּדֶּיהָ יְרַוֻּךָ בְכָל עֵת בְּאַהֲבָתָהּ תִּשְׁגֶּה תָמִיד

**Sefaria (tévedhet):** 74:23; 105:4; 109:15, 19; 119:44 (+ לְעוֹלָם וָעֶֽך׃), v 109, 117 (so also ψ 16:5, for MT תומיך, Bi Che; תּוֹסיף Ol Bae); Pr 5:19 (‖ בְּכָל־עֵת

## T4e7dd146779c (H3851 לַ֫הַב)

> **Az előző szakasz vége:** …לַ֫הַב noun masculine flame, blade; — ל׳ absolute Judg 3:22, 22 2t.; construct 13:20 5t.; plural לְהָבִים Isa 13:8; construct לַהֲבֵי 66:15; —

> **Szakasz:** flame of altar, Judg 13:20 (twice in verse) ⟦HELY⟧ ל׳ אֵשׁ אוֺכְלָה, of י׳s is judgement Isa 29:6; 30:30; 66:15 (in all || forces of nature, whirlwind, thunder, earthquake, rain, hail, etc.); figurative פְּנֵי ל׳ פְּנֵיהֶם 13:8 (i.e. hot with excitement, compare Di); simile Joel 2:5 כְּקוֺל ל׳ אֵשׁ (of rush of locusts); figurative of breath of crocodile Job 41:13.

> **A következő szakasz eleje:** 2 of flashing point of spear Job 39:23; blade of sword Nahum 3:3; in prose, Judg 3:22 (twice in verse).…

- A: `׳(ל הַמִּזְבֵּחַׅ)`
- B: `(ל׳ הַמִּזְבֵּחַ)`

**Versek (TAHOT):**

- Bír 13:20: וַיְהִי בַעֲלוֹת הַלַּהַב מֵעַל הַמִּזְבֵּחַ הַשָּׁמַיְמָ הוַיַּעַל מַלְאַךְ יְהוָה בְּלַהַב הַמִּזְבֵּחַ וּמָנוֹחַ וְאִשְׁתּוֹ רֹאִים וַיִּפְּלוּ עַל פְּנֵיהֶם אָרְצָ ה
- Ézs 29:6: מֵעִם יְהוָה צְבָאוֹת תִּפָּקֵד בְּרַעַם וּבְרַעַשׁ וְקוֹל גָּדוֹל סוּפָה וּסְעָרָה וְלַהַב אֵשׁ אוֹכֵלָה
- Ézs 30:30: וְהִשְׁמִיעַ יְהוָה אֶת הוֹד קוֹלוֹ וְנַחַת זְרוֹעוֹ יַרְאֶה בְּזַעַף אַף וְלַהַב אֵשׁ אוֹכֵלָה נֶפֶץ וָזֶרֶם וְאֶבֶן בָּרָד
- Ézs 66:15: כִּי הִנֵּה יְהוָה בָּאֵשׁ יָבוֹא וְכַסּוּפָה מַרְכְּבֹתָיו לְהָשִׁיב בְּחֵמָה אַפּוֹ וְגַעֲרָתוֹ בְּלַהֲבֵי אֵשׁ

**Sefaria (tévedhet):** לַהֲבֵי Is 66:15;— 1. flame, of altar, Ju 13:20(×2) (ל׳ הַמִּזְבֵּהַ); ל׳ אֵשׁ אוֹכְלָה, of י׳’s judgment Is 29:6; 30:30; 66:15 (in all ‖ forces of nature

## T3493156279f6 (H2308 חָדַל)

> **Az előző szakasz vége:** …rbear Judg 15:7; 20:28; Amos 7:5; 1Kin 22:6, 15 2Chr 18:5, 14; Jer 40:4; 41:8; Zech 11:12; Psa 49:9; Job 16:6; 2Chr 25:16; specifically of refusal to hear Ezek 2:5, 7; 3:11, 27 (all opposed to שָׁמַע).

> **Szakasz:** Perfect (contracted) with interrogative particle הֶחֳדַלְתִּי Judg 9:9, 11, 13 should I be made to leave, followed by accusative (compare Kö^i, 240 ff.); **Job 10:20 (but read here probably ᵑ6 ᵐ5 ⟦HELY⟧ Bi Bu Du); but perhaps read הֶחָדַלְתִּי,

> **A következő szakasz eleje:** Qal Perfect Stu Be, compare, for accusative followed by, Job 3:17.…

- A: `חֶלְדִּי יְמֵי`
- B: `יְמֵי חֶלְדִּי`

**Versek (TAHOT):**

- Jób 10:20: הֲלֹא מְעַט יָמַי וַחֲדָל וְשִׁית מִמֶּנִּי וְאַבְלִיגָה מְּעָט

**Sefaria (tévedhet):** Ch 25:16 Jb 10:20 (but read here prob. יְמֵי חֶלְדִּי 𝔊 𝔖 Bi Bu Du); specif. of refusal to hear Ez 2:5, 7; 3:11, 27 (all opp. שָׁמַע). Hoph

## Tfea5caf600b4 (H3887 לִיץ)

> **Az előző szakasz vége:** …id.; verb not in cognates; compare Phoenician מלץ interpreter CIS^22; CIS^44; CIS^88; Arabic لَاصَ is turn aside (intransitive); hence perhaps properly speak indirectly or obliquely, Fl^De Pr.1, 6); —

> **Szakasz:** Perfect3masculine לַצְתָּ Prov 9:12; Imperfect יָלִיץ 3:34 2t.; Participle לֵץ 9:7 11t.; plural לֵצִים Psa 1:1 3t.; — scorn, וְלַצְתָּ לְבַדְּךָ תִשָּׂא Prov 9:12 if thou scornest thou alone shalt bear it (opposed to חָכַמְתָּ), with accusative 14:9; 19:28; ⟦HELY⟧ he (God) scorneth 3:34; הַלֵּץ the scorner is proud and haughty 21:24, delights in scorning 1:22, is incapable of discipline 9:7, reproof 9:8; is 15:12, or rebuke is 13:1, cannot find wisdom 14:6; is an abomination 24:9, should be avoided Psa 1:1; smitten and punished for the benefit of the simple Prov 19:25; 21:11 and banished for the removal of contention 22:10; judgment is prepared for him 19:29; || עָרִיץ Isa 29:20; wine is a scorner Prov 20:1. —

> **A következő szakasz eleje:** Hiph`il Perfect3masculine plural suffix הֱלִיצֻנִי Psa 119:51; Participle מֵלִיץ Gen 42:23; Job 33:23; plural construct מְלִיצֵי2Chr 32:31; suffix מְלִיצַי Job 16:20; מְלִיצֶיךָ Isa 43:27; —…

- A: `with הוּא־יָלִיץ לַלֵּצִים לְ, scorners`
- B: `with לְ, לַלֵּצִים הוּא־יָלִיץ scorners`

**Versek (TAHOT):**

- Péld 19:28: עֵד בְּלִיַּעַל יָלִיץ מִשְׁפָּט וּפִי רְשָׁעִים יְבַלַּע אָוֶן
- Péld 14:9: אֱוִלִים יָלִיץ אָשָׁם וּבֵין יְשָׁרִים רָצוֹן
- Péld 3:34: אִם לַלֵּצִים הוּא יָלִיץ וְלַעֲנָוִים יִתֶּן חֵן
- Péld 21:24: זֵד יָהִיר לֵץ שְׁמוֹ עוֹשֶׂה בְּעֶבְרַת זָדוֹן
- Péld 1:22: עַד מָתַי פְּתָיִם תְּאֵהֲבוּ פֶתִי וְלֵצִים לָצוֹן חָמְדוּ לָהֶם וּכְסִילִים יִשְׂנְאוּ דָעַת
- Péld 9:12: אִם חָכַמְתָּ חָכַמְתָּ לָּךְ וְלַצְתָּ לְבַדְּךָ תִשָּׂא

**Sefaria (tévedhet):** if thou scornest thou alone shalt bear it (opp. חָכַמְתָּ), c. acc. 14:9; 19:28; c. לְ, לַלֵּצִים הוּא־יָלִיץ scorners he (God) scorneth 3:34; הַלֵּץ the scorner is proud and

## Ta1ec51bc4ca5 (H3068 יהוה)

> **Az előző szakasz vége:** …proper name, of deity Yahweh, the proper name of the God of Israel — (

> **Szakasz:** יְהוָֺה ᵑ0^C518 (Qr אֲדֹנָי), or יֱהוִֺה (Qr אֱלֹהִים), in the combinations יהוה אדני & אדני יהוה (see אֲדֹנֶי), and with preposition בַּיהוָֺה, לַיהוָֺה, מֵיהוָֺה (Qr בַּאדֹנָי, לַאדֹנָי, מֵאדֹנָי), do not give the original form. ᵐ5 and other Vrss follow the Qr. On the basis of Exod 20:7; Lev 24:11 יהוה was regarded as a nomen ineffabile (see Philo^de Vita Mosis iii. 519, 529), called by the Jews הַשֵּׁם and by the Samaritans שׁימא. The pronunciation Jehovah was unknown until 1520, when it was introduced by Galatinus; but it was contested by Le Mercier, J. Drusius, and L. Capellus, as against grammatical and historical propriety (compare Bö^§ 88). The traditional Ἰαβέ of Theodoret and Epiphanius, the ⟦HELY⟧ of compound proper name and the contracted form יָהּ all favour יַהְוֶה (compare יַהֲלֹמ֑וּן Psa 74:6; תַּהֲרוּ Isa 33:11), see Lag^Sym i.14 Baud^Studien i.179 ff.; Dr^Stud.Bib.i.1 ff. For Jeve see Sta^ZAW 1881, 346 De^ib.1882, 173 f. & Gn. Excurs. ii.

> **A következő szakasz eleje:** 2 on literature of interpretations see Nes^Eg.67 Dr^l.c. — Many recent scholars explain יַהְוֶה as Hiph`il of היה (=היה) the one bringing into being, life-giver (compare חַוָּה Gen 3:20) Schr HSch; gi…

- A: `יְהוֺֿ יָֿהוּ,`
- B: `יְהוֺ־, ־יָהוּ`

**Versek (TAHOT):**

- Zsolt 74:6: וְעַתָּה פִּתּוּחֶיהָ יָּחַד בְּכַשִּׁיל וְכֵילַפֹּת יַהֲלֹמוּ ן
- Ézs 33:11: תַּהֲרוּ חֲשַׁשׁ תֵּלְדוּ קַשׁ רוּחֲכֶם אֵשׁ תֹּאכַלְכֶם

**Sefaria (tévedhet):** against grammatical and historical propriety (cf. Bö§ 88). The traditional Ἰαβέ of Theodoret and Epiphanius, the ־יָהוּ, יְהוֹ־ of compound n.pr. and the contracted form יָהּ, all favour יַהְוֶה (cf. יַהֲלֹמ֑וּן

## T114ddee8cbb4 (H8064 שָׁמַיִם)

> **Az előző szakasz vége:** …H8064. shamayim

> **Szakasz:** [שָׁמַי] noun masculine^Deut 33:28 only plural שָׁמַ֫יִם (Sta^§324 a) heavens, sky (Late Hebrew id.; Assyrian šamû plural šamê, šamûtu, also šamâmu, compare Phoenician שמם; Sabean סמה Hom^Chr 46, 124; Arabic […] Ethiopic […] Aramaic שְׁמַיָּא ; Palmyrene, Nabataean שמ(י)ן in proper name (compounded with בעל) Lzb^153 GACooke^45; on plural form see Ba^ZMG ⟦HELY⟧ (1888), 341 f.); — absolute שׁ׳ Gen 1:1 +, מָ֑יִם- 2:4 +; הַשָּׁמַ֫יְמָה Exod 9:8 +; construct שְׁמֵי Deut 10:14 9t.; suffix שָׁמֶיךָ Psa 8:4 2t., שָׁמָיו Deut 33:28, שְׁמֵיכֶם Lev 26:19, with verb plural, Hosea 2:23; —

> **A következő szakasz eleje:** 1. a. visible heavens, sky, where stars, etc., are Judg 5:20; Gen 15:5 (J), Deut 4:19; Gen 1:14-15, 17 (P), hence כּוֺכְבֵי הַשּׁ׳ 22:17 (JE) = 9 t. (usually as countless), (כָּלֿ) צְבָא הַשּׁ׳ Deut 4…

- A: `xlii`
- B: `xiii`

**Versek (TAHOT):**

- 1Móz 1:1: בְּרֵאשִׁית בָּרָא אֱלֹהִים אֵת הַשָּׁמַיִם וְאֵת הָאָרֶץ
- 1Móz 2:4: אֵלֶּה תוֹלְדוֹת הַשָּׁמַיִם וְהָאָרֶץ בְּהִבָּרְאָם בְּיוֹם עֲשׂוֹת יְהוָה אֱלֹהִים אֶרֶץ וְשָׁמָיִם
- 2Móz 9:8: וַיֹּאמֶר יְהוָה אֶל מֹשֶׁה וְאֶל אַהֲרֹן קְחוּ לָכֶם מְלֹא חָפְנֵיכֶם פִּיחַ כִּבְשָׁן וּזְרָקוֹ מֹשֶׁה הַשָּׁמַיְמָ הלְעֵינֵי פַרְעֹה
- 5Móz 10:14: הֵן לַיהוָה אֱלֹהֶיךָ הַשָּׁמַיִם וּשְׁמֵי הַשָּׁמָיִם הָאָרֶץ וְכָל אֲשֶׁר בָּהּ

**Sefaria (tévedhet):** nincs

## T6022400535ee (H2502 חָלַץ)

> **Az előző szakasz vége:** …I. חָלַץ verb draw off or out, withdraw, (Late Hebrew id.; Aramaic חֲלַץ; despoil, usually Pa`el etc.; Phoenician proper name חלצבעל Baal has rescued, and חלץ alone; Arabic خَلَصَ withdraw, retire) —

> **Szakasz:** Perfect Hosea 5:6; וְחָֽלְצָה consecutive Deut 25:9; חָֽלְצוּ Lam 4:3; ⟦HELY⟧ singular תַּחֲלֹץ; Passive participle construct חֲלוּץ Deut 25:10; —

> **A következő szakasz eleje:** 1 draw, draw off, with accusative of sandal Deut 25:9; Isa 20:2 (both followed by רֶגֶל with מִן), compare בֵּית חֲלוּץ הַנָּ֑עַל Deut 25:10; draw out, present the breast, of animal giving suck Lam 4:…

- A: `Imperfect 2masculine`
- B: `Imperfect2masculine`

**Versek (TAHOT):**

- Sir 4:3: גַּם תַּנִּים חָלְצוּ שַׁד הֵינִיקוּ גּוּרֵיהֶן בַּת עַמִּי לְאַכְזָר כַּיְעֵנִים בַּמִּדְבָּר
- 5Móz 25:9: וְנִגְּשָׁה יְבִמְתּוֹ אֵלָיו לְעֵינֵי הַזְּקֵנִים וְחָלְצָה נַעֲלוֹ מֵעַל רַגְלוֹ וְיָרְקָה בְּפָנָיו וְעָנְתָה וְאָמְרָה כָּכָה יֵעָשֶׂה לָאִישׁ אֲשֶׁר לֹא יִבְנֶה אֶת בֵּית אָחִיו
- Hós 5:6: בְּצֹאנָם וּבִבְקָרָם יֵלְכוּ לְבַקֵּשׁ אֶת יְהוָה וְלֹא יִמְצָאוּ חָלַץ מֵהֶם
- 5Móz 25:10: וְנִקְרָא שְׁמוֹ בְּיִשְׂרָאֵל בֵּית חֲלוּץ הַנָּעַל

**Sefaria (tévedhet):** withdraw, retire)— Qal Pf. Ho 5:6; וְחָֽלְצָה consec. Dt 25:9; חָֽלְצוּ La 4:3; Impf. 2 ms. תַּחֲלֹץ; Pt. pass. cstr. חֲלוּץ Dt 25:10— 1. draw, draw off, c

## T9b7a6ce07a74 (H7156 קִרְיָתַ֫יִם)

> **Az előző szakasz vége:** …קִרְיָתַ֫יִם proper name, of a location Καριαθαιμ (perhaps double city (dual), yet in General on יִַ֯ם in proper name, of a location see Ges^§ 88c); —

> **Szakasz:** in Moab (MI^10) Jer 48:1 (תָ֑יִם-), 48:23, so קִרְיָתָ֑יְמָה Ezek 25:9 Qr (Kt קריתמה); Reubenite city according to Num 32:37 (תָ֑יִם-) Josh 13:19; שָׁוֵה קִרְיָתָ֑יִם Gen 14:5 plain of Kiryathaim (see שָׁוֵה); modern ⟦HELY⟧ approximately 1 4-Janmiles southeast from (Mt.) ±A‰‰arus (עֲטָרוֺת), and 6 4-Marmiles north-northwest from Dibon; GASm^Geogr. 567 f. Buhl^Geogr. 267.

> **A következő szakasz eleje:** 2 Levitical city in Naphtali 1Chr 6:61, = קַרְתָּן || Josh 21:32 (Θεμμων, ᵐ5^L Καρθαν).…

- A: `Ḳurêyât,`
- B: `†urêyât,`

**Versek (TAHOT):**

- 1Móz 14:5: וּבְאַרְבַּע עֶשְׂרֵה שָׁנָה בָּא כְדָרְלָעֹמֶר וְהַמְּלָכִים אֲשֶׁר אִתּוֹ וַיַּכּוּ אֶת רְפָאִים בְּעַשְׁתְּרֹת קַרְנַיִם וְאֶת הַזּוּזִים בְּהָם וְאֵת הָאֵימִים בְּשָׁוֵה קִרְיָתָיִם
- Józs 13:19: וְקִרְיָתַיִם וְשִׂבְמָה וְצֶרֶת הַשַּׁחַר בְּהַר הָעֵמֶק
- 4Móz 32:37: וּבְנֵי רְאוּבֵן בָּנוּ אֶת חֶשְׁבּוֹן וְאֶת אֶלְעָלֵא וְאֵת קִרְיָתָיִם

**Sefaria (tévedhet):** 37 (-תָ֑יִם) Jos 13:19; שָׁוֵה קִרְיָתָ֑יִם Gn 14:5 plain of Ḳiryathaim (v. שָׁוֵה); mod. Ḳurêyât, c. 1 1/4 m. SE. from (Mt.) ʿAṭṭarus (עֲטָרוֹת), and 6 3/4

## Taa55260989c8 (H5869 עַ֫יִן)

> **Az előző szakasz vége:** … with כָּבֵד Gen 48:10 (E), קוּם 1Sam 4:15; 1Kin 14:4, שָׁעַע Isa 32:3; 6:10 (Hiph`il); with כָּלָה pine, languish, see כ׳ Qal 2 b, Pi`el 2 b, with דָּאַב Psa 88:10, עָשַׁשׁ 6:8; 31:10, דָּלַל Isa 38:14.

> **Szakasz:** with פָּקַח open, after sleep Job 27:19, sleep of death 2Kin 4:35; = keep awake Prov 20:13 (opposed to שֵׁנָה); of new power of vision Gen 3:5, 7 (J), given by God 21:19 (E), 2Kin 6:17 (twice in verse); so (with וַיְגַל) Num 22:31 (JE); = give sight to blind 2Kin 6:20 (twice in verse); Isa 35:5; 42:7; Psa 146:8; of God (י׳) opening his eyes, פָּקַח ע׳ 2Kin 19:16 = Isa 37:17; Dan 9:18, + עַל־ Jer 32:19; Zech 12:4; Job 14:3; ⟦HELY⟧ Gen 44:21 (J) Jer 39:12; 40:4, + לטובה 24:6, + לרעה Amos 9:4; with פָּתַח + אֶל־ 1Kin 8:29 2Chr 6:20; 1Kin 8:52; Neh 1:6, + ל2Chr 6:40; 7:15; + infinitive Neh 1:6. — Num 24:3, 15 see שׁתם

> **A következő szakasz eleje:** k. אוֺר ע׳ etc., = revive, see אור…

- A: `שִׂים ע׳ עַל`
- B: `עַל {abbrev}ע שִׂי֥֥`

**Versek (TAHOT):**

- 1Móz 44:21: וַתֹּאמֶר אֶל עֲבָדֶיךָ הוֹרִדֻהוּ אֵלָי וְאָשִׂימָה עֵינִי עָלָיו
- Jób 14:3: אַף עַל זֶה פָּקַחְתָּ עֵינֶךָ וְאֹתִי תָבִיא בְמִשְׁפָּט עִמָּךְ
- Zak 12:4: בַּיּוֹם הַהוּא נְאֻם יְהוָה אַכֶּה כָל סוּס בַּתִּמָּהוֹן וְרֹכְבוֹ בַּשִּׁגָּעוֹן וְעַל בֵּית יְהוּדָה אֶפְקַח אֶת עֵינַי וְכֹל סוּס הָעַמִּים אַכֶּה בַּעִוָּרוֹן
- Jer 39:12: קָחֶנּוּ וְעֵינֶיךָ שִׂים עָלָיו וְאַל תַּעַשׂ לוֹ מְאוּמָה רָּע כִּי כַּאֲשֶׁר יְדַבֵּר אֵלֶיךָ כֵּן עֲשֵׂה עִמּוֹ
- Jer 32:19: גְּדֹל הָעֵצָה וְרַב הָעֲלִילִיָּה אֲשֶׁר עֵינֶיךָ פְקֻחוֹת עַל כָּל דַּרְכֵי בְּנֵי אָדָם לָתֵת לְאִישׁ כִּדְרָכָיו וְכִפְרִי מַעֲלָלָיו
- Jer 40:4: וְעַתָּה הִנֵּה פִתַּחְתִּיךָ הַיּוֹם מִן הָאזִקִּים אֲשֶׁר עַל יָדֶךָ אִם טוֹב בְּעֵינֶיךָ לָבוֹא אִתִּי בָבֶל בֹּא וְאָשִׂים אֶת עֵינִי עָלֶיךָ וְאִם רַע בְּעֵינֶיךָ לָבוֹא אִתִּי בָבֶל חֲדָל רְאֵה כָּל הָאָרֶץ לְפָנֶיךָ אֶל טוֹב וְאֶל הַיָּשָׁר בְּעֵינֶיךָ לָלֶכֶת שָׁמָּ הלֵךְ

**Sefaria (tévedhet):** Is 37:17, Dn 9:18, + עַל־ Je 32:19; Zc 12:4; Jb 14:3 שִׂים ע׳ עַל Gn 44:21 (J) Je 39:12; 40:4, + לטובה 24:6, + לרעה Am

## T38645fd49a82 (H2782 חָרַץ)

> **Az előző szakasz vége:** …decide 1Kin 20:40 (absolute); so participle pass חרוצים ימיו Job 14:5 his days are determined, fixed (|| מִסְפַּר חדשׁיו), Isa 10:22 כִּלָּיוֺן ח׳; act with decision 2Sam 5:24.

> **Szakasz:** Participle נֶחֱרָצָה Isa 10:23 3t.; נֶחֱרֶצֶת Dan 9:26 (both these forms infinitive construct according to Ba^NB 90); decisive כָּלָה וְנֶח׳ Isa 10:23; 28:22; Dan 9:27 a consumption and strict decision (i.e. that which is strictly determined), כי נ׳ נֶעֱשָׂ֑תָה 11:36; ⟦HELY⟧ 9:26 strict determining of desolation.

- A: `׳נח שֹׁמֵמוֺת`
- B: `נח׳ שֹׁמֵמוֺת`

**Versek (TAHOT):**

- Dán 9:26: וְאַחֲרֵי הַשָּׁבֻעִים שִׁשִּׁים וּשְׁנַיִם יִכָּרֵת מָשִׁיחַ וְאֵין לוֹ וְהָעִיר וְהַקֹּדֶשׁ יַשְׁחִית עַם נָגִיד הַבָּא וְקִצּוֹ בַשֶּׁטֶף וְעַד קֵץ מִלְחָמָה נֶחֱרֶצֶת שֹׁמֵמוֹת
- Dán 11:36: וְעָשָׂה כִרְצוֹנוֹ הַמֶּלֶךְ וְיִתְרוֹמֵם וְיִתְגַּדֵּל עַל כָּל אֵל וְעַל אֵל אֵלִים יְדַבֵּר נִפְלָאוֹת וְהִצְלִיחַ עַד כָּלָה זַעַם כִּי נֶחֱרָצָה נֶעֱשָׂתָה
- Dán 9:27: וְהִגְבִּיר בְּרִית לָרַבִּים שָׁבוּעַ אֶחָד וַחֲצִי הַשָּׁבוּעַ יַשְׁבִּית זֶבַח וּמִנְחָה וְעַל כְּנַף שִׁקּוּצִים מְשֹׁמֵם וְעַד כָּלָה וְנֶחֱרָצָה תִּתַּךְ עַל שֹׁמֵם
- Ézs 28:22: וְעַתָּה אַל תִּתְלוֹצָצוּ פֶּן יֶחְזְקוּ מוֹסְרֵיכֶם כִּי כָלָה וְנֶחֱרָצָה שָׁמַעְתִּי מֵאֵת אֲדֹנָי יְהוִה צְבָאוֹת עַל כָּל הָאָרֶץ
- Ézs 10:23: כִּי כָלָה וְנֶחֱרָצָה אֲדֹנָי יְהוִה צְבָאוֹת עֹשֶׂה בְּקֶרֶב כָּל הָאָרֶץ

**Sefaria (tévedhet):** and strict decision (i.e. that which is strictly determined), כי נ׳ נֶעֱשָׂ֑תָה Dn 11:36; נח׳ שֹׁמֵמוֹת Dn 9:26 strict determining of desolation

## T8ea85ca1763c (H7126 קָרַב)

> **Az előző szakasz vége:** …=

> **Szakasz:** Pa.: with accusative Perfect3masculine plural הַקְרִ֫בוּ Ezra 6:17, Participle active ⟦HELY⟧ 6:10 (ל of deity).

> **A következő szakasz eleje:** 2 bring near: Perfect suffix הַקְרְבוּהִי Dan 7:13 (קֳדָם of deity).…

- A: `מְהַקְרְבִין`
- B: `מְהַקְבִין`

**Versek (TAHOT):**

- Ezsd 6:10: דִּי לֶהֱוֹן מְהַקְרְבִין נִיחוֹחִין לֶאֱלָהּ שְׁמַיָּ אוּמְצַלַּיִן לְחַיֵּי מַלְכָּ אוּבְנוֹהִי
- Ezsd 6:17: וְהַקְרִבוּ לַחֲנֻכַּת בֵּית אֱלָהָ אדְנָה תּוֹרִין מְאָה דִּכְרִין מָאתַיִן אִמְּרִין אַרְבַּע מְאָה וּצְפִירֵי עִזִּין לְחַטָּאָה עַל כָּל יִשְׂרָאֵל תְּרֵי עֲשַׂר לְמִנְיָן שִׁבְטֵי יִשְׂרָאֵל

**Sefaria (tévedhet):** nincs

## T60b0084db550 (H7461 רַ֫עַד)

> **Az előző szakasz vége:** …H7461. ra

> **Szakasz:** ⟦HELY⟧ noun masculine trembling; — יִרְאָה וָר׳ יָבאֹ בִי Psa 55:6; יאֹחֲזֵמוֺ רָ֑עַד Exod 15:15.

> **A következő szakasz eleje:** רְעָדָה noun feminine id.; subject of אָֽחֲזָה Isa 33:14; Psa 48:7; || יִרְאָה 2:11; || פַּחַד Job 4:14.…

- A: `'ad רַ֫עַד`
- B: `רַ֫עַד`

**Versek (TAHOT):**

- Zsolt 55:6: יִרְאָה וָרַעַד יָבֹא בִי וַתְּכַסֵּנִי פַּלָּצוּת
- 2Móz 15:15: אָז נִבְהֲלוּ אַלּוּפֵי אֱדוֹם אֵילֵי מוֹאָב יֹאחֲזֵמוֹ רָעַד נָמֹגוּ כֹּל יֹשְׁבֵי כְנָעַן

**Sefaria (tévedhet):** nincs

## Tc53e45e215a7 (H1875 דָּרַשׁ)

> **Az előző szakasz vége:** …be required, of blood (compare Qal 5) Gen 42:22 (E).

> **Szakasz:** Note. — וְדָרְשׁוּ מֵחָרְבוֺתֵיהֶם and beg out of their desolate places Psa 109:10 (Ki and others ⟦HELY⟧ see Baer); many MSS. read דָּֽרְשׁוּ, so most interpretations; ᵐ5 Hup Bi Che read גֹּרְשׁוּ be driven from.

- A: `wᵉdŏršu,`
- B: `wed©ršu,`

**Versek (TAHOT):**

- Zsolt 109:10: וְנוֹעַ יָנוּעוּ בָנָיו וְשִׁאֵלוּ וְדָרְשׁוּ מֵחָרְבוֹתֵיהֶם

**Sefaria (tévedhet):** nincs

## T9ef9a96cd95b (H1865 דְּרוֹר)

> **Az előző szakasz vége:** …מָר־דְּרוֺר Exod 30:23 (P) i.e. myrrh of flowing, fine-flowing myrrh compare מֹר & Di.

> **Szakasz:** with קרא proclaim liberty, וּקְרָאתֶם דְּרוֺר בָּאָרֶץ לְכָליֿשְׁבֶ֑יהָ Lev 25:10 (H) in Jubilee year, compare Isa 61:1 (|| פְּקַח־קוֺחַ); Jer 34:8, 15, 17 all reference to liberty of Sabbatical year; 34:17 (iron.) lo ! I proclaim to you liberty unto the sword, unto pestilence & unto famine, i.e. liberty to be destroyed by sword, pestilence and famine, (a judgment of Yahweh); ⟦HELY⟧ Ezek 46:17 i.e. year of Jubilee (cf Lev 25:10).

- A: `׳שְׁנַת־הַדּ`
- B: `שְׁנַת־הַדּ׳`

**Versek (TAHOT):**

- Ez 46:17: וְכִי יִתֵּן מַתָּנָה מִנַּחֲלָתוֹ לְאַחַד מֵעֲבָדָיו וְהָיְתָה לּוֹ עַד שְׁנַת הַדְּרוֹר וְשָׁבַת לַנָּשִׂיא אַךְ נַחֲלָתוֹ בָּנָיו לָהֶם תִּהְיֶה
- 3Móz 25:10: וְקִדַּשְׁתֶּם אֵת שְׁנַת הַחֲמִשִּׁים שָׁנָה וּקְרָאתֶם דְּרוֹר בָּאָרֶץ לְכָל יֹשְׁבֶיהָ יוֹבֵל הִוא תִּהְיֶה לָכֶם וְשַׁבְתֶּם אִישׁ אֶל אֲחֻזָּתוֹ וְאִישׁ אֶל מִשְׁפַּחְתּוֹ תָּשֻׁבוּ

**Sefaria (tévedhet):** famine, i.e. liberty to be destroyed by sword, pestilence and famine, (a judgment of Yahweh); שְׁנַת־הַדּ׳ Ez 46:17 i.e. year of Jubilee (cf. Lv 25:10

## T018c01605621 (H8407 תִּגְלַת פִּלְאֶ֫סֶר)

> **Az előző szakasz vége:** …Pileser תַּבְעֵרָה proper name, of a location in the wilderness (burning, compare Num 11:3) 11:3; Deut 9:22.

> **Szakasz:** תִּגְלַת פִּלְאֶ֫סֶר proper name, masculine Tiglathpileser (III), king of Assyria (Zinjirli תגלתפליסר תגלתפלסר,, GACooke^Inscr. 178. 183. 188; = Assyrian Tukulti-apil-êšar-ra Rost^Keilinschr. Tiglath-Pileser III (1893). 42 ⟦HELY⟧ see also Pinches^Ency. Bib. Tp Say^Hast. DB. Tiglath-Pileser); — 2Kin 15:29; 16:10 = ת׳ פְּלֶ֫סֶר 16:7; corrupt תִּלְּגַת פִּלְנְאֶ֫סֶר 1Chr 5:6; 2Chr 28:20, ת׳ פִּלְנֶסֶר 1Chr 5:26; see also פּוּל; — Αλγαθφελλασαρ, Θαλγαθ[λ]φελλασαρ, Θαλγαβανασαρ, etc., ᵐ5^L (Kings) Θεγλαφαλασαρ.

> **A következő szakasz eleje:** [תַּגְמוּל] see גמל. [תִּגְרה] see [גרה].…

- A: `COT^2Kin 15:29;`
- B: `COT^2K15, 29;`

**Versek (TAHOT):**

- 2Kir 15:29: בִּימֵי פֶּקַח מֶלֶךְ יִשְׂרָאֵל בָּא תִּגְלַת פִּלְאֶסֶר מֶלֶךְ אַשּׁוּר וַיִּקַּח אֶת עִיּוֹן וְאֶת אָבֵל בֵּית מַעֲכָה וְאֶת יָנוֹחַ וְאֶת קֶדֶשׁ וְאֶת חָצוֹר וְאֶת הַגִּלְעָד וְאֶת הַגָּלִילָ הכֹּל אֶרֶץ נַפְתָּלִי וַיַּגְלֵם אַשּׁוּרָ ה
- 2Kir 16:10: וַיֵּלֶךְ הַמֶּלֶךְ אָחָז לִקְרַאת תִּגְלַת פִּלְאֶסֶר מֶלֶךְ אַשּׁוּר דּוּמֶּשֶׂק וַיַּרְא אֶת הַמִּזְבֵּחַ אֲשֶׁר בְּדַמָּשֶׂק וַיִּשְׁלַח הַמֶּלֶךְ אָחָז אֶל אוּרִיָּה הַכֹּהֵן אֶת דְּמוּת הַמִּזְבֵּחַ וְאֶת תַּבְנִיתוֹ לְכָל מַעֲשֵׂהוּ
- 2Kir 16:7: וַיִּשְׁלַח אָחָז מַלְאָכִים אֶל תִּגְלַת פְּלֶסֶר מֶלֶךְ אַשּׁוּר לֵאמֹר עַבְדְּךָ וּבִנְךָ אָנִי עֲלֵה וְהוֹשִׁעֵנִי מִכַּף מֶלֶךְ אֲרָם וּמִכַּף מֶלֶךְ יִשְׂרָאֵל הַקּוֹמִים עָלָי

**Sefaria (tévedhet):** תגלתפליסר, GACookeInscr. 178. 183. 188; = Assyrian Tukulti-apil-êšar-ra Rost Keilinschr. TP III (1893), 42 COT 2 K 15:29; v. also PinchesEncy. Bib. TP SayHast. DB. TP);—2 K 15:29

## T4b4985e9071f (H1696 דָבַר)

> **Az előző szakasz vége:** …of price, בְּנַפְשׁוֺ at the cost of his life 1Kin 2:23 (see בְּ III. 3).

> **Szakasz:** with עַל, of the object concerning or about which one speaks Gen 18:19; Num 10:29 (J) Josh 23:14 (D) Judg 9:3; 1Sam 25:30; 1Kin 2:4, 27; 5:13 (twice in verse); 14:2; 22:23 (= 2Chr 18:22), 2Kin 10:10; 19:21 = Isa 37:22; 1Chr 22:11; 2Chr 23:3; Jer 1:16; 18:7-8, 9; 42:19. It may have this sense in most if not all of the following, where RV renders 1Kin 2:18-19, Est 7:9; Jer 18:20 for; 2Chr 32:16; Neh 6:12; Jer 11:17; 16:10; 25:13; 26:13, 19; 35:17; Ezek 36:5; Dan 9:12; 11:36; Hosea 7:13; Amos 3:1 against; and 1Kin 9:5; 2Kin 22:19; Jer 10:1; 19:15 unto (על is used for אל ⟦HELY⟧ 32:19; Jer 6:10; 25:2; 26:2; Hosea 12:11); compare the phrase דבר על לב speak upon the heart, speak kindly, comfort Gen 34:3; 50:21 (E) Judg 19:3; Ruth 2:13; 1Sam 1:13 (seemingly from context על for אל, to her heart, to herself, see Dr), 2Sam 19:8; 2Chr 30:22; 32:6; Isa 40:2; Hosea 2:16.

> **A következő szakasz eleje:** 6 with infin. דבר לעשׂות promise to do Exod 32:14 (J) Deut 1:14; Ezek 6:10; Jonah 3:10; דבר לתת promise to give Deut 19:8; דבר למחות threaten to blot out 2Kin 14:27; compare דבר להזהיר i.e. so as to wa…

- A: `unto2Chr`
- B: `unto 2Chr`

**Versek (TAHOT):**

- 2Krón 32:19: וַיְדַבְּרוּ אֶל אֱלֹהֵי יְרוּשָׁלִָם כְּעַל אֱלֹהֵי עַמֵּי הָאָרֶץ מַעֲשֵׂה יְדֵי הָאָדָם
- Jer 6:10: עַל מִי אֲדַבְּרָה וְאָעִידָה וְיִשְׁמָעוּ הִנֵּה עֲרֵלָה אָזְנָם וְלֹא יוּכְלוּ לְהַקְשִׁיב הִנֵּה דְבַר יְהוָה הָיָה לָהֶם לְחֶרְפָּה לֹא יַחְפְּצוּ בוֹ
- Jer 25:2: אֲשֶׁר דִּבֶּר יִרְמְיָהוּ הַנָּבִיא עַל כָּל עַם יְהוּדָה וְאֶל כָּל יֹשְׁבֵי יְרוּשָׁלִַם לֵאמֹר
- Jer 26:2: כֹּה אָמַר יְהוָה עֲמֹד בַּחֲצַר בֵּית יְהוָה וְדִבַּרְתָּ עַל כָּל עָרֵי יְהוּדָה הַבָּאִים לְהִשְׁתַּחֲוֹת בֵּית יְהוָה אֵת כָּל הַדְּבָרִים אֲשֶׁר צִוִּיתִיךָ לְדַבֵּר אֲלֵיהֶם אַל תִּגְרַע דָּבָר
- Jer 19:15: כֹּה אָמַר יְהוָה צְבָאוֹת אֱלֹהֵי יִשְׂרָאֵל הִנְנִי מֵבִיא אֶל הָעִיר הַזֹּאת וְעַל כָּל עָרֶיהָ אֵת כָּל הָרָעָה אֲשֶׁר דִּבַּרְתִּי עָלֶיהָ כִּי הִקְשׁוּ אֶת עָרְפָּם לְבִלְתִּי שְׁמוֹעַ אֶת דְּבָרָי
- Hós 12:10: וְדִבַּרְתִּי עַל הַנְּבִיאִים וְאָנֹכִי חָזוֹן הִרְבֵּיתִי וּבְיַד הַנְּבִיאִים אֲדַמֶּה

**Sefaria (tévedhet):** 5 2 K 22:19 Je 10:1; 19:15 unto (על is used for אל unto 2 Ch 32:19 Je 6:10; 25:2; 26:2 Ho 12:11); cf. the

## T98cce231b9de (H4480 מִן־)

> **Az előző szakasz vége:** … 1) Deut 25:5 +; אַחַת מֵהֵ֫נָּה Psa 34:21; Isa 34:16; ֗֗֗ מִן מִי Job 5:1; Isa 50:1, אֵין מִן ֗֗֗ 1Sam 14:39; Isa 51:18; 21:11 מה־מלילה how much of the night? 2Chr 31:3 מִן־רְכוּשׁוֺ הַמֶּלָח וּמְנָת.

> **Szakasz:** …ַף לְבָבִי מִיָּמָ֑י my heart reproacheth not one of my days: with אִם, etc. Exod 29:34; Lev 4:2a (compare 4:22; 4:27), 11:32 (מהם), 11:33; 11:35; 11:37-39; 18:29; 25:25; Num 5:6; מִכֹּל anything whatever, Leviticus 5:24; Lev 11:34; compare 1Sam 23:23 (?). (d) peculiarly, with a noun of unity, especially אֶחָד, to express forcibly the idea of a single one: Deut 15:7 if there be a poor man in thy midst, אַחֶיךָ מֵאַחַר any one of thy brethren, Lev 4:2b if he doeth מֵאַחַת מֵהֵ֫נָּה any one of these things, 5:13; Ezek 18:10 אָח וְעָשָׂה מֵאֵלֶּה מֵאַחַד (where אח is a vox nihili) and doeth aught of these things; 1Sam 14:45 if there shall fall מִשַּׂעֲרַת ראֹשׁוֺ אַרְצָה a single hair of his head to the ground! (for שְׂעָרָה as a noun of individual meaning see Ges^§ 122t Dr), compare 2Sam 14:11; 1Kin 1:52. (Probably a rhetorical application of the partitive sense, though the explanation 'starting from one' = 'even one' would also be possible. is used similarly after negative and interrogative particles, not merely with collective nouns, as nought have they of knowledge (Qor 18:4), but also with nouns of unity, as Qor 3:55 Ye have not aught of (= any) god, except Him; 19:19 dost thou perceive even one of them? 6:59 there falleth not even a single leaf (noun of individual meaning) without His knowing it. See further Thes, and W^AG. ii. § 48 f. b), (e) (rare) specifying the objects, or elements, of which a Genus consists (the Arabic […], min of explication, W^AG. ii. § 48 g): Gen 6:2 ⟦HELY⟧ consisting of all whom they chose, 7:22; 9:10; Lev 11:32 (מכל), 1Chr 5:18; Jer 40:7 (מאשׁר); 44:28 and they shall know דְּבַר־מִי יָקוּם מִמֶּנִּי וּמֵהֶם whose word shall stand, consisting of me and of them (defining the Genus embraced by ׃מי compare both (of them), Abel as well as Cain, and Qor 3:193: W^l.c.). — On מֵאַיִן 10:6-7, see אַיִן near the end.

> **A következő szakasz eleje:** 4 of time — namely…

- A: `מכל בחרו אשׁר`
- B: `מכל אשׁר בחרו`

**Versek (TAHOT):**

- 1Móz 6:2: וַיִּרְאוּ בְנֵי הָאֱלֹהִים אֶת בְּנוֹת הָאָדָם כִּי טֹבֹת הֵנָּה וַיִּקְחוּ לָהֶם נָשִׁים מִכֹּל אֲשֶׁר בָּחָרוּ
- 1Móz 7:22: כֹּל אֲשֶׁר נִשְׁמַת רוּחַ חַיִּים בְּאַפָּיו מִכֹּל אֲשֶׁר בֶּחָרָבָה מֵתוּ
- 1Móz 9:10: וְאֵת כָּל נֶפֶשׁ הַחַיָּה אֲשֶׁר אִתְּכֶם בָּעוֹף בַּבְּהֵמָה וּבְכָל חַיַּת הָאָרֶץ אִתְּכֶם מִכֹּל יֹצְאֵי הַתֵּבָה לְכֹל חַיַּת הָאָרֶץ
- 3Móz 11:32: וְכֹל אֲשֶׁר יִפֹּל עָלָיו מֵהֶם בְּמֹתָם יִטְמָא מִכָּל כְּלִי עֵץ אוֹ בֶגֶד אוֹ עוֹר אוֹ שָׂק כָּל כְּלִי אֲשֶׁר יֵעָשֶׂה מְלָאכָה בָּהֶם בַּמַּיִם יוּבָא וְטָמֵא עַד הָעֶרֶב וְטָהֵר
- 1Krón 5:18: בְּנֵי רְאוּבֵן וְגָדִי וַחֲצִי שֵׁבֶט מְנַשֶּׁה מִן בְּנֵי חַיִל אֲנָשִׁים נֹשְׂאֵי מָגֵן וְחֶרֶב וְדֹרְכֵי קֶשֶׁת וּלְמוּדֵי מִלְחָמָה אַרְבָּעִים וְאַרְבָּעָה אֶלֶף וּשְׁבַע מֵאוֹת וְשִׁשִּׁים יֹצְאֵי צָבָא
- Jer 40:7: וַיִּשְׁמְעוּ כָל שָׂרֵי הַחֲיָלִים אֲשֶׁר בַּשָּׂדֶה הֵמָּה וְאַנְשֵׁיהֶם כִּי הִפְקִיד מֶלֶךְ בָּבֶל אֶת גְּדַלְיָהוּ בֶן אֲחִיקָם בָּאָרֶץ וְכִי הִפְקִיד אִתּוֹ אֲנָשִׁים וְנָשִׁים וָטָף וּמִדַּלַּת הָאָרֶץ מֵאֲשֶׁר לֹא הָגְלוּ בָּבֶלָ ה

**Sefaria (tévedhet):** nincs

## Tad1dadd9b837 (H7725 שׁוּב)

> **Az előző szakasz vége:** … so and so, Gen 43:2; 1Sam 1:19; 29:7 (שׁוּב וְלֵךְ בְּשָׁלוֺם), 1Kin 13:22; 2Chr 18:16 (+ בְּשָׁלוֺם) +, (Jer 42:10 read יָשׁוֺב Vrss and modern); followed by infinitive purpose Judg 14:8; 2Sam 6:20 10t.

> **Szakasz:** come back, אֶל person Gen 8:9 (J; + אֶל location), Exod 24:14 (J), 1Sam 23:23 + 2Sam 17:3 (ᵐ5 Ew Th We Dr HPS Bu), 1Kin 12:15 (opposed to הָלַךְ) + 9 t. + (in hostility) Judg 20:48; אֶל location also Zech 8:3 (subject י׳); Josh 22:32 (P) has מֵאֵת person + מִן local + אֶל location + אֶל person; אֶל of thing Ezek 7:13; עַל person Neh 4:6; Micah 5:2 (be reunited to); עַל location 1Kin 17:21-22, ל location Josh 1:15 (R), Zech 1:16 (subject י׳), 2Chr 30:9 + (from exile) 5 t.; ל animal., Job 39:4; ה+? Gen 15:16 (E), 50:14 (J); accusative of location 2Chr 19:8; שָׁם Jer 22:11 (opposed to יָצָא), שָׁ֫מָּה Jeremiah 22:27, הֵ֫נָּה 31:8; absolute Gen 43:10 (J), 2Sam 10:5; 2Kin 1:5; Isa 21:12 (|| אָתָה), Job 39:12 (Kt, so Bu Du; of wild ox), + often; + בְּשָׁלוֺם Judg 8:9; 1Kin 22:28 (שׁוֺב תָּשׁוּב) = 2Chr 18:27, 26; + verb, come back and do so and so, Deut 1:45; 30:8; Jer 37:8; 1Kin 19:7; 20:5; 2Kin 9:36; Psa 60:2 (title), compare Zech 4:1; Dan 11:10, ⟦HELY⟧ Num 35:32 (P), ׳שׁ לָלֶכֶת Eccl 5:14.

> **A következő szakasz eleje:** 4. a. of dying, שׁ׳ אֶלֿ(הֶ)עָפָר Gen 3:19 (twice in verse) (J), Psa 104:29; Eccl 3:20, עַל־עָפָר Job 34:15; שׁ׳ לְאַדְמָתוֺ Psa 146:4, compare אָשׁוּב שָׁ֫מָּה (i.e. בֶּטֶן אִמּוֺ) Job 1:21 (see Di Bu, a…

- A: `שׁ׳ לָשֶׁבֶת`
- B: `׳שׁ לָשֶׁבֶת`

**Versek (TAHOT):**

- 4Móz 35:32: וְלֹא תִקְחוּ כֹפֶר לָנוּס אֶל עִיר מִקְלָטוֹ לָשׁוּב לָשֶׁבֶת בָּאָרֶץ עַד מוֹת הַכֹּהֵן
- Dán 11:10: וּבָנָיו יִתְגָּרוּ וְאָסְפוּ הֲמוֹן חֲיָלִים רַבִּים וּבָא בוֹא וְשָׁטַף וְעָבָר וְיָשֹׁב וְיִתְגָּרֶה עַד מָעֻזּוֹ
- Zak 4:1: וַיָּשָׁב הַמַּלְאָךְ הַדֹּבֵר בִּי וַיְעִירֵנִי כְּאִישׁ אֲשֶׁר יֵעוֹר מִשְּׁנָתוֹ
- Préd 5:15: כַּאֲשֶׁר יָצָא מִבֶּטֶן אִמּוֹ עָרוֹם יָשׁוּב לָלֶכֶת כְּשֶׁבָּא וּמְאוּמָה לֹא יִשָּׂא בַעֲמָלוֹ שֶׁיֹּלֵךְ בְּיָדוֹ
- Zsolt 60:2: בְּהַצּוֹתוֹ אֶת אֲרַם נַהֲרַיִם וְאֶת אֲרַם צוֹבָה וַיָּשָׁב יוֹאָב וַיַּךְ אֶת אֱדוֹם בְּגֵיא מֶלַח שְׁנֵים עָשָׂר אָלֶף
- 2Kir 9:36: וַיָּשֻׁבוּ וַיַּגִּידוּ לוֹ וַיֹּאמֶר דְּבַר יְהוָה הוּא אֲשֶׁר דִּבֶּר בְּיַד עַבְדּוֹ אֵלִיָּהוּ הַתִּשְׁבִּי לֵאמֹר בְּחֵלֶק יִזְרְעֶאל יֹאכְלוּ הַכְּלָבִים אֶת בְּשַׂר אִיזָבֶל

**Sefaria (tévedhet):** 5; 2 K 9:36 ψ 60:2 (title), cf. Zc 4:1; Dn 11:10, שׁ׳ לָשֶׁבֶת Nu 35:32 (P), שׁ׳ לָלֶכֶת Ec 5:14. 4. a. of dying, שׁ׳

## Tc3fed93b5404 (H0753 אֹ֫רֶךְ)

> **Az előző szakasz vége:** …H753. orek

> **Szakasz:** אֹ֫רֶךְ noun [masculine] length — only singular, א׳ absolute Exod 27:1 +; construct Gen 6:15 +; אָרְכּוֺ Exod 25:10 +; ⟦HELY⟧ 3:11; אָרְכָּן Ezek 42:11, etc. —

> **A következő szakasz eleje:** a. length of ark Gen 6:15 (P), of land of Canaan 13:17 (J); most often of ark & other measurements in tabernacle & temple Exod 25:10, 17; 26:2, 8; 27:1, 9 + (22 t. Exodus, P), 1Kin 6:2-3, 20 + (13 t. …

- A: `אָרְכָּם 2Chr`
- B: `אָרְכָּם2Chr`

**Versek (TAHOT):**

- 2Krón 3:11: וְכַנְפֵי הַכְּרוּבִים אָרְכָּם אַמּוֹת עֶשְׂרִים כְּנַף הָאֶחָד לְאַמּוֹת חָמֵשׁ מַגַּעַת לְקִיר הַבַּיִת וְהַכָּנָף הָאַחֶרֶת אַמּוֹת חָמֵשׁ מַגִּיעַ לִכְנַף הַכְּרוּב הָאַחֵר
- 2Móz 25:10: וְעָשׂוּ אֲרוֹן עֲצֵי שִׁטִּים אַמָּתַיִם וָחֵצִי אָרְכּוֹ וְאַמָּה וָחֵצִי רָחְבּוֹ וְאַמָּה וָחֵצִי קֹמָתוֹ
- Ez 42:11: וְדֶרֶךְ לִפְנֵיהֶם כְּמַרְאֵה הַלְּשָׁכוֹת אֲשֶׁר דֶּרֶךְ הַצָּפוֹן כְּאָרְכָּן כֵּן רָחְבָּן וְכֹל מוֹצָאֵיהֶן וּכְמִשְׁפְּטֵיהֶן וּכְפִתְחֵיהֶן
- 1Móz 6:15: וְזֶה אֲשֶׁר תַּעֲשֶׂה אֹתָהּ שְׁלֹשׁ מֵאוֹת אַמָּה אֹרֶךְ הַתֵּבָה חֲמִשִּׁים אַמָּה רָחְבָּהּ וּשְׁלֹשִׁים אַמָּה קוֹמָתָהּ
- 2Móz 27:1: וְעָשִׂיתָ אֶת הַמִּזְבֵּחַ עֲצֵי שִׁטִּים חָמֵשׁ אַמּוֹת אֹרֶךְ וְחָמֵשׁ אַמּוֹת רֹחַב רָבוּעַ יִהְיֶה הַמִּזְבֵּחַ וְשָׁלֹשׁ אַמּוֹת קֹמָתוֹ

**Sefaria (tévedhet):** length—only sg., א׳ abs. Ex 27:1 +; cstr. Gn 6:15; אָרְכּוֹ Ex 25:10 +; אָרְכָּם 2 Ch 3:11; אָרְכָּן Ez 42:11, etc.— a. length of ark Gn 6:15

## T22752166166c (H2249 חָבוֹר)

> **Az előző szakasz vége:** …H2249. Chabor

> **Szakasz:** חָבוֺר proper name, of a river called נְהַר גּוֺזָן 2Kin 17:6 = 18:11; erroneous 1Chr 5:26 ׳וְה גּוֺזָן וּנְהַר וְהָרָא; ᵐ5 ⟦HELY⟧ Greek Ξαβωρας, etc., Assyr. –abur, flowing into Euphrates from East (Dl^Pa 183 ff. KAT^2275. 614 COT^i. 267); see גּוֺזָן.

> **A következő szakasz eleje:** חֲבֻרָתוֺ see חַבּוּרָה above…

- A: `(Χ)αβωρ,`
- B: `(Ξ)αβωρ,`

**Versek (TAHOT):**

- 1Krón 5:26: וַיָּעַר אֱלֹהֵי יִשְׂרָאֵל אֶת רוּחַ פּוּל מֶלֶךְ אַשּׁוּר וְאֶת רוּחַ תִּלְּגַת פִּלְנֶסֶר מֶלֶךְ אַשּׁוּר וַיַּגְלֵם לָראוּבֵנִי וְלַגָּדִי וְלַחֲצִי שֵׁבֶט מְנַשֶּׁה וַיְבִיאֵם לַחְלַח וְחָבוֹר וְהָרָא וּנְהַר גּוֹזָן עַד הַיּוֹם הַזֶּה
- 2Kir 18:11: וַיֶּגֶל מֶלֶךְ אַשּׁוּר אֶת יִשְׂרָאֵל אַשּׁוּרָ הוַיַּנְחֵם בַּחְלַח וּבְחָבוֹר נְהַר גּוֹזָן וְעָרֵי מָדָי
- 2Kir 17:6: בִּשְׁנַת הַתְּשִׁיעִית לְהוֹשֵׁעַ לָכַד מֶלֶךְ אַשּׁוּר אֶת שֹׁמְרוֹן וַיֶּגֶל אֶת יִשְׂרָאֵל אַשּׁוּרָ הוַיֹּשֶׁב אֹתָם בַּחְלַח וּבְחָבוֹר נְהַר גּוֹזָן וְעָרֵי מָדָי

**Sefaria (tévedhet):** nincs

## T6a871f28aca2 (H2474 חַלּוֹן)

> **Az előző szakasz vége:** …H2474. challon

> **Szakasz:** חַלּוֺן noun masculine^Josh 2:18 and feminine^Ezek 40:16 window, absolute הַחַלּוֺן Gen 26:8 12t.; construct חַלּוֺן 8:6; Prov 7:6; suffix חַלּוֺנָו֯ Ezek 40:22; masculine plural חַלּוֺנִים 40:25 3t.; construct חַלּוֺנֵי 1Kin 6:4; suffix חַלּוֺנָי֑ Jer 22:14 (defective plural Ges^§ 87 (1) c, dual Ew^§ 177 a, but read יָ֯ו סָפוֺן Mich Hi Gf Or Gie); חַלּוֺנֵינוּ 9:20; feminine חַלּוֺנוֺת Ezek 40:16 4t.; חַלֹּנוֺת Song 2:9 3t.; window פָּתַח ח׳ open the window Gen 8:6 (P) 2Kin 13:17; עלה בח׳ Jer 9:20; בעד הח׳ through the window Gen 26:8; Josh 2:15 (J) Judg 5:28; 1Sam 19:12; 2Sam 6:16 = 1Chr 15:29; 2Kin 9:30; Joel 2:9; latticed windows 1Kin 6:4; Ezek 40:16; 41:16, 26; בּח׳ Josh 2:18, 21 (J) Prov 7:6; Zeph 2:14; ׳אֶל־הח 2Kin 9:32; ⟦HELY⟧ Song 2:9; windows of palace, קָרַע לוֺ חַלּוֺנָי(וׅ Jer 22:14 cutteth him out his windows; of the gates of Ezekiel's temple Ezek 40:16, 22, 25 (twice in verse); 40:29, 33, 36, of the temple itself 41:16 (twice in verse).

- A: `׳מִן־הח`
- B: `מִן־הח׳`

**Versek (TAHOT):**

- Én 2:9: דּוֹמֶה דוֹדִי לִצְבִי אוֹ לְעֹפֶר הָאַיָּלִים הִנֵּה זֶה עוֹמֵד אַחַר כָּתְלֵנוּ מַשְׁגִּיחַ מִן הַחֲלֹּנוֹת מֵצִיץ מִן הַחֲרַכִּים
- 2Kir 9:32: וַיִּשָּׂא פָנָיו אֶל הַחַלּוֹן וַיֹּאמֶר מִי אִתִּי מִי וַיַּשְׁקִיפוּ אֵלָיו שְׁנַיִם שְׁלֹשָׁה סָרִיסִים
- Sof 2:14: וְרָבְצוּ בְתוֹכָהּ עֲדָרִים כָּל חַיְתוֹ גוֹי גַּם קָאַת גַּם קִפֹּד בְּכַפְתֹּרֶיהָ יָלִינוּ קוֹל יְשׁוֹרֵר בַּחַלּוֹן חֹרֶב בַּסַּף כִּי אַרְזָה עֵרָה
- Péld 7:6: כִּי בְּחַלּוֹן בֵּיתִי בְּעַד אֶשְׁנַבִּי נִשְׁקָפְתִּי
- Józs 2:18: הִנֵּה אֲנַחְנוּ בָאִים בָּאָרֶץ אֶת תִּקְוַת חוּט הַשָּׁנִי הַזֶּה תִּקְשְׁרִי בַּחַלּוֹן אֲשֶׁר הוֹרַדְתֵּנוּ בוֹ וְאֶת אָבִיךְ וְאֶת אִמֵּךְ וְאֶת אַחַיִךְ וְאֵת כָּל בֵּית אָבִיךְ תַּאַסְפִי אֵלַיִךְ הַבָּיְתָ ה
- Jer 22:14: הָאֹמֵר אֶבְנֶה לִּי בֵּית מִדּוֹת וַעֲלִיּוֹת מְרֻוָּחִים וְקָרַע לוֹ חַלּוֹנָי וְסָפוּן בָּאָרֶז וּמָשׁוֹחַ בַּשָּׁשַׁר

**Sefaria (tévedhet):** 18, 21 (J) Pr 7:6 Zp 2:14; אֶל־הח׳ 2 K 9:32; מִן־הח׳ Ct 2:9; windows of palace, קָרַע לוֹ חַלּוֹנָי(ו) Je 22:14 cutteth

## T6872b201e2af (H7156 קִרְיָתַ֫יִם)

> **Az előző szakasz vége:** …קִרְיָתַ֫יִם proper name, of a location Καριαθαιμ (perhaps double city (dual), yet in General on יִַ֯ם in proper name, of a location see Ges^§ 88c); —

> **Szakasz:** in Moab (MI^10) Jer 48:1 (תָ֑יִם-), 48:23, so קִרְיָתָ֑יְמָה Ezek 25:9 Qr (Kt קריתמה); Reubenite city according to Num 32:37 (תָ֑יִם-) Josh 13:19; שָׁוֵה קִרְיָתָ֑יִם Gen 14:5 plain of Kiryathaim (see שָׁוֵה); modern †urêyât, approximately 1 4-Janmiles southeast from (Mt.) ±A‰‰arus (עֲטָרוֺת), and 6 ⟦HELY⟧ north-northwest from Dibon; GASm^Geogr. 567 f. Buhl^Geogr. 267.

> **A következő szakasz eleje:** 2 Levitical city in Naphtali 1Chr 6:61, = קַרְתָּן || Josh 21:32 (Θεμμων, ᵐ5^L Καρθαν).…

- A: `4-Marmiles`
- B: `3/4 miles`

**Versek (TAHOT):**

- 1Móz 14:5: וּבְאַרְבַּע עֶשְׂרֵה שָׁנָה בָּא כְדָרְלָעֹמֶר וְהַמְּלָכִים אֲשֶׁר אִתּוֹ וַיַּכּוּ אֶת רְפָאִים בְּעַשְׁתְּרֹת קַרְנַיִם וְאֶת הַזּוּזִים בְּהָם וְאֵת הָאֵימִים בְּשָׁוֵה קִרְיָתָיִם
- Józs 13:19: וְקִרְיָתַיִם וְשִׂבְמָה וְצֶרֶת הַשַּׁחַר בְּהַר הָעֵמֶק
- 4Móz 32:37: וּבְנֵי רְאוּבֵן בָּנוּ אֶת חֶשְׁבּוֹן וְאֶת אֶלְעָלֵא וְאֵת קִרְיָתָיִם
- Ez 25:9: לָכֵן הִנְנִי פֹתֵחַ אֶת כֶּתֶף מוֹאָב מֵהֶעָרִים מֵעָרָיו מִקָּצֵהוּ צְבִי אֶרֶץ בֵּית הַיְשִׁימֹת בַּעַל מְעוֹן וְקִרְיָתָיְמָ ה
- Jer 48:23: וְעַל קִרְיָתַיִם וְעַל בֵּית גָּמוּל וְעַל בֵּית מְעוֹן
- Jer 48:1: לְמוֹאָב כֹּה אָמַר יְהוָה צְבָאוֹת אֱלֹהֵי יִשְׂרָאֵל הוֹי אֶל נְבוֹ כִּי שֻׁדָּדָה הֹבִישָׁה נִלְכְּדָה קִרְיָתָיִם הֹבִישָׁה הַמִּשְׂגָּב וָחָתָּה

**Sefaria (tévedhet):** v. שָׁוֵה); mod. Ḳurêyât, c. 1 1/4 m. SE. from (Mt.) ʿAṭṭarus (עֲטָרוֹת), and 6 3/4 m. NNW. from Dibon; GASmGeogr. 567 f. BuhlGeogr. 267. 2. Levit. city in Naphtali 1

## T086316663aee (H5518 סִיר)

> **Az előző szakasz vége:** …ס׳ רַחְצִי Psa 60:10 my washing-pot, 108:10.

> **Szakasz:** pots used in sanctuary, Exod 27:3; 38:3 (both P), 1Kin 7:40 (read סִירוֺת for ⟦HELY⟧ ᵑ0, so Manuscripts of HCT ᵑ9 ᵐ5 Th Ke Klo Kmp Benz), 7:45 2Chr 4:11, 16; 2Kin 25:14 = Jer 52:18, also 52:19; 2Chr 35:13; Zech 14:20. — Here belongs probably סִרָה in בּוֺר הַסִּרָה.

> **A következő szakasz eleje:** II. [סִיר] noun [masculine] thorn, hook (ᵑ7 id.; compare סירם in Sabean proper name Hom^ZMG xivi (1892), 532); —…

- A: `כִּיִּרוֺת`
- B: `כִּיֹּרוֺת`

**Versek (TAHOT):**

- 1Kir 7:40: וַיַּעַשׂ חִירוֹם אֶת הַכִּיֹּרוֹת וְאֶת הַיָּעִים וְאֶת הַמִּזְרָקוֹת וַיְכַל חִירָם לַעֲשׂוֹת אֶת כָּל הַמְּלָאכָה אֲשֶׁר עָשָׂה לַמֶּלֶךְ שְׁלֹמֹה בֵּית יְהוָה
- 2Móz 38:3: וַיַּעַשׂ אֶת כָּל כְּלֵי הַמִּזְבֵּחַ אֶת הַסִּירֹת וְאֶת הַיָּעִים וְאֶת הַמִּזְרָקֹת אֶת הַמִּזְלָגֹת וְאֶת הַמַּחְתֹּת כָּל כֵּלָיו עָשָׂה נְחֹשֶׁת
- 2Móz 27:3: וְעָשִׂיתָ סִּירֹתָיו לְדַשְּׁנוֹ וְיָעָיו וּמִזְרְקֹתָיו וּמִזְלְגֹתָיו וּמַחְתֹּתָיו לְכָל כֵּלָיו תַּעֲשֶׂה נְחֹשֶׁת
- 1Kir 7:45: וְאֶת הַסִּירוֹת וְאֶת הַיָּעִים וְאֶת הַמִּזְרָקוֹת וְאֵת כָּל הַכֵּלִים הָאֵלֶּה אֲשֶׁר עָשָׂה חִירָם לַמֶּלֶךְ שְׁלֹמֹה בֵּית יְהוָה נְחֹשֶׁת מְמֹרָט
- 2Krón 4:11: וַיַּעַשׂ חוּרָם אֶת הַסִּירוֹת וְאֶת הַיָּעִים וְאֶת הַמִּזְרָקוֹת וַיְכַל חוּרָם לַעֲשׂוֹת אֶת הַמְּלָאכָה אֲשֶׁר עָשָׂה לַמֶּלֶךְ שְׁלֹמֹה בְּבֵית הָאֱלֹהִים
- 2Kir 25:14: וְאֶת הַסִּירֹת וְאֶת הַיָּעִים וְאֶת הַמְזַמְּרוֹת וְאֶת הַכַּפּוֹת וְאֵת כָּל כְּלֵי הַנְּחֹשֶׁת אֲשֶׁר יְשָׁרְתוּ בָם לָקָחוּ

**Sefaria (tévedhet):** in sanctuary, Ex 27:3; 38:3 (both P), 1 K 7:40 (read סִירוֹת for MT כִּיֹּרוֹת, so Codd. of ℌ 𝔊 𝔙 Th Ke Klo Kmp Benz), v 45 = 2 Ch

## T294b7444e875 (H5117 נוּחַ)

> **Az előző szakasz vége:** …וְהֻנִ֫יחָה Zech 5:11 [so Baer Ginsb; van d. H. והֻנּ׳] read probably וְהִנִּיחֻהָ see above Hiph`il B. 1. B. Participle מֻנָּ֔ח as substantive = space left, open space Ezek 41:9, 11 (twice in verse).

> **Szakasz:** נוֺחַ see נוח Infinitive absolute ⟦HELY⟧ 6:41 see מִנוּחָה. below,

- A: `נוּחַ 2Chr`
- B: `נוּחַ2Chr`

**Versek (TAHOT):**

- 2Krón 6:41: וְעַתָּה קוּמָ היְהוָה אֱלֹהִים לְנוּחֶךָ אַתָּה וַאֲרוֹן עֻזֶּךָ כֹּהֲנֶיךָ יְהוָה אֱלֹהִים יִלְבְּשׁוּ תְשׁוּעָה וַחֲסִידֶיךָ יִשְׂמְחוּ בַטּוֹב

**Sefaria (tévedhet):** Gn 8:4 Nu 11:26; 2 ms. תָּנוּחַ Dn 12:13 etc.; Inf. abs. נוֹחַ Est 9:16, 17, 18; cstr. לָנוּחַ 2 S 21:10; כְּנוֹחַ Nu 11:25 Jos

## T9cd1beea3cbe (H1120 בָּמוֹת)

> **Az előző szakasz vége:** …H1120. Bamoth

> **Szakasz:** בָּמוֺת proper name, of a location (high place or great high place) place in Moab Num 21:19-20, = בָּמוֺת בַּעַל 22:41; Josh 13:17 possibly on Mt. ⟦HELY⟧ compare Di.

- A: `±A‰‰arûs`
- B: `ʿAṭṭarûs`

**Versek (TAHOT):**

- Józs 13:17: חֶשְׁבּוֹן וְכָל עָרֶיהָ אֲשֶׁר בַּמִּישֹׁר דִּיבוֹן וּבָמוֹת בַּעַל וּבֵית בַּעַל מְעוֹן
- 4Móz 22:41: וַיְהִי בַבֹּקֶר וַיִּקַּח בָּלָק אֶת בִּלְעָם וַיַּעֲלֵהוּ בָּמוֹת בָּעַל וַיַּרְא מִשָּׁם קְצֵה הָעָם
- 4Móz 21:19: וּמִמַּתָּנָה נַחֲלִיאֵל וּמִנַּחֲלִיאֵל בָּמוֹת

**Sefaria (tévedhet):** Moab Nu 21:19, 20 = בָּמוֹת בַּעַל Nu 22:41; Jos 13:17 possibly on Mt. ‘Aṭṭarûs cf. Di

## Teb31490760f8 (H3600 כִּיר)

> **Az előző szakasz vége:** …H3600. kir

> **Szakasz:** [כִּיר] noun [masculine] cooking-furnace (Mishna כִּירָה) — frangible, only dual כִּירַיִם Lev 11:35 (with ⟦HELY⟧ perhaps as supporting two pots (Ki); ᵐ5 χυτρόποδες.

- A: `תַּנּזּר),`
- B: `תַּנּוּר),`

**Versek (TAHOT):**

- 3Móz 11:35: וְכֹל אֲשֶׁר יִפֹּל מִנִּבְלָתָם עָלָיו יִטְמָא תַּנּוּר וְכִירַיִם יֻתָּץ טְמֵאִים הֵם וּטְמֵאִים יִהְיוּ לָכֶם

**Sefaria (tévedhet):** nincs

## T79b8d431fe8a (H6355 פַּ֫חַת מוֹאָב)

> **Az előző szakasz vége:** …H6355. Pachath

> **Szakasz:** Moab פַּ֫חַת מוֺאָב proper name, masculine post-exile name; — בֶּן־פ׳ מ׳ Neh 3:11 (Φααβ[θ]μωαβ, ᵐ5^L Ερωμαθ), ׳מ ׳בְּנֵיפֿ Ezra 2:6 = Neh 7:11; Ezra 8:4 (all Φααθμωαβ, etc.), 10:30; פ׳ ⟦HELY⟧ Neh 10:15 (both Φααδ[θ]μωαβ, etc.).

- A: `מ׳`
- B: `׳מ`

**Versek (TAHOT):**

- Neh 10:14: רָאשֵׁי הָעָם פַּרְעֹשׁ פַּחַת מוֹאָב עֵילָם זַתּוּא בָּנִי
- Ezsd 10:30: וּמִבְּנֵי פַּחַת מוֹאָב עַדְנָא וּכְלָל בְּנָיָה מַעֲשֵׂיָה מַתַּנְיָה בְצַלְאֵל וּבִנּוּי וּמְנַשֶּׁה
- Ezsd 8:4: מִבְּנֵי פַּחַת מוֹאָב אֶלְיְהוֹעֵינַי בֶּן זְרַחְיָה וְעִמּוֹ מָאתַיִם הַזְּכָרִים
- Neh 7:11: בְּנֵי פַחַת מוֹאָב לִבְנֵי יֵשׁוּעַ וְיוֹאָב אַלְפַּיִם וּשְׁמֹנֶה מֵאוֹת שְׁמֹנָה עָשָׂר
- Ezsd 2:6: בְּנֵי פַחַת מוֹאָב לִבְנֵי יֵשׁוּעַ יוֹאָב אַלְפַּיִם שְׁמֹנֶה מֵאוֹת וּשְׁנֵים עָשָׂר
- Neh 3:11: מִדָּה שֵׁנִית הֶחֱזִיק מַלְכִּיָּה בֶן חָרִם וְחַשּׁוּב בֶּן פַּחַת מוֹאָב וְאֵת מִגְדַּל הַתַּנּוּרִים

**Sefaria (tévedhet):** nincs

## T18f8a9764553 (H8064 שָׁמַיִם)

> **Az előző szakasz vége:** …11; Hag 2:6, etc., + מַיִם מִתַּחַת לָאָרֶץ Exod 20:4= Deut 5:8,.compare Prov 30:4, etc.; opposed to תְּהוֺם 8:27 (+ אֶרֶץ 8:29) שׁ׳ חֲרָשָׁה וְהָאָרֶץ חֲרָשִׁים as part of future glory Isa 65:17; 66:22.

> **Szakasz:** phrases are: אֲרֻבּוֺת הַשּׁ׳ (letting rain through) Gen 7:11; 8:2 (P), Mal 3:10 (figurative), compare י׳ הֲיַעֲשֶׂה ׳א ׳בַּשּׁ 2Kin 7:2, 19, so דַּלְתֵי שׁ׳ Psa 78:23 (for manna), compare ⟦HELY⟧ שׁ׳, 78:24, לֶחֶם שׁ׳ 105:40; מוֺסְדוֺת הַשּׁ׳ 2Sam 22:8 (|| הָאָרֶץ; in || Psa 18:8 ׳מ חָרִים), שׁ׳ עַמּוּדֵי Job 26:11, חוּג שׁ׳ 22:14; towards the sky is הַשָּׁמַ֫יְמָה Josh 8:20(J), Exod 9:8, 10 (P), Job 2:12; Judg 13:20; 20:40; 2Chr 6:13; עַל־הַשָּׁמַיִם Exod 9:22-23, 10:21-22,(all E), ׳אֶלשֿׁ Deut 32:40 (poem), Dan 12:7, שׁ׳ alone 1Kin 8:22, 54; Job 35:5; Prov 23:5.

> **A következő szakasz eleje:** 2. a. as abode of God (י׳) 1Kin 8:30, 32 +? Psa 2:3; Isa 66:1, etc., compare ׳רֹכֵבשׁ Deut 33:26(poem), Psa 68:34, whence he rains brimstone Gen 19:24 (J), bread Exod 16:4 (E), compare Neh 9:15, casts …

- A: `דְּגַן`
- B: `דְָּגַן`

**Versek (TAHOT):**

- Zsolt 78:24: וַיַּמְטֵר עֲלֵיהֶם מָן לֶאֱכֹל וּדְגַן שָׁמַיִם נָתַן לָמוֹ
- Zsolt 105:40: שָׁאַל וַיָּבֵא שְׂלָו וְלֶחֶם שָׁמַיִם יַשְׂבִּיעֵם
- Zsolt 78:23: וַיְצַו שְׁחָקִים מִמָּעַל וְדַלְתֵי שָׁמַיִם פָּתָח
- 2Sám 22:8: וַיִּתְגָּעַשׁ וַתִּרְעַשׁ הָאָרֶץ מוֹסְדוֹת הַשָּׁמַיִם יִרְגָּזוּ וַיִּתְגָּעֲשׁוּ כִּי חָרָה לוֹ
- 2Kir 7:2: וַיַּעַן הַשָּׁלִישׁ אֲשֶׁר לַמֶּלֶךְ נִשְׁעָן עַל יָדוֹ אֶת אִישׁ הָאֱלֹהִים וַיֹּאמַר הִנֵּה יְהוָה עֹשֶׂה אֲרֻבּוֹת בַּשָּׁמַיִם הֲיִהְיֶה הַדָּבָר הַזֶּה וַיֹּאמֶר הִנְּכָה רֹאֶה בְּעֵינֶיךָ וּמִשָּׁם לֹא תֹאכֵל
- Zsolt 18:8: וַתִּגְעַשׁ וַתִּרְעַשׁ הָאָרֶץ וּמוֹסְדֵי הָרִים יִרְגָּזוּ וַיִּתְגָּעֲשׁוּ כִּי חָרָה לוֹ

**Sefaria (tévedhet):** nincs

## Ta8c726ced9ab (H3254 יָסַף)

> **Az előző szakasz vége:** …be joined, added to (עַל) Num 36:3-4, Jer 36:32; participle absolute is increased Prov 11:24; participle feminine plural = things added, additions (i.e. additional calamities) Isa 15:9.

> **Szakasz:** ⟦HELY⟧ הֹסִיף 2Kin 24:7; הוֺסַ֫פְתָּ 1Kin 10:7, etc.;Imperfect יוֺסִיף Joshua 23:13 +; jussive יוֺסֵף Gen 30:24 +; י֫וֺסֶף (before tone) Prov 1:5; 9:9; וַיּ֫וֺסֶף Isa 7:10 +; וַיּ֫אֹסֶף 1Sam 18:29; 2masculine singular תּוֺסִיף Amos 7:13 +; jussive תֹּסֵף Deut 13:1; תּוֺסַ֑ף Job 40:32; תּוֺסְף Prov 30:6; אוֺסִיף Hosea 1:6 +; volunt. אוֺסֵף 9:15; אֹסֵף Deut 18:16 + Ezek 5:16 (strike out Co); אֹסִ֫פָה 2Sam 12:8 +? Deut 32:23 (for אַסְפֶּה ᵑ0); 3 masculine plural יוֺסִפ֫וּן 1Kin 19:2; 2masculine plural תּוֺסִ֫יפוּ Isa 1:5 +; תִּסִפ֫וּן Gen 44:23 2t.; תּאֹסִפ֫וּן Exod 5:7 (per contr. 2Sam 6:1; Psa 104:29, compare below אסף), etc.; Participle plural מוֺסִיפִים Neh 13:18; Infinitive construct הוֺסִיף Lev 19:25 3t.; —

> **A következő szakasz eleje:** 1 add (=…

- A: `172Perfect`
- B: `Perfect`

**Versek (TAHOT):**

- 2Kir 24:7: וְלֹא הֹסִיף עוֹד מֶלֶךְ מִצְרַיִם לָצֵאת מֵאַרְצוֹ כִּי לָקַח מֶלֶךְ בָּבֶל מִנַּחַל מִצְרַיִם עַד נְהַר פְּרָת כֹּל אֲשֶׁר הָיְתָה לְמֶלֶךְ מִצְרָיִם
- 1Kir 10:7: וְלֹא הֶאֱמַנְתִּי לַדְּבָרִים עַד אֲשֶׁר בָּאתִי וַתִּרְאֶינָה עֵינַי וְהִנֵּה לֹא הֻגַּד לִי הַחֵצִי הוֹסַפְתָּ חָכְמָה וָטוֹב אֶל הַשְּׁמוּעָה אֲשֶׁר שָׁמָעְתִּי
- Józs 23:13: יָדוֹעַ תֵּדְעוּ כִּי לֹא יוֹסִיף יְהוָה אֱלֹהֵיכֶם לְהוֹרִישׁ אֶת הַגּוֹיִם הָאֵלֶּה מִלִּפְנֵיכֶם וְהָיוּ לָכֶם לְפַח וּלְמוֹקֵשׁ וּלְשֹׁטֵט בְּצִדֵּיכֶם וְלִצְנִנִים בְּעֵינֵיכֶם עַד אֲבָדְכֶם מֵעַל הָאֲדָמָה הַטּוֹבָה הַזֹּאת אֲשֶׁר נָתַן לָכֶם יְהוָה אֱלֹהֵיכֶם
- 1Móz 30:24: וַתִּקְרָא אֶת שְׁמוֹ יוֹסֵף לֵאמֹר יֹסֵף יְהוָה לִי בֵּן אַחֵר

**Sefaria (tévedhet):** pt. fem. pl. = things added, additions (i.e additional calamities) Is 15:9. Hiph. Pf. הֹסִיף 2 K 24:7; הוֹסַ֫פְתָּ 1 K 10:7 etc.; Impf.164 יוֹסִיף Jos 23

## T5bfbba90390b (H2505 חָלַק)

> **Az előző szakasz vége:** …II. חָלַק verb be smooth, slippery (Late Hebrew adjective חָלָק smooth, empty, Arabic […] make smooth, lie, forge, fabricate) —

> **Szakasz:** Perfect ח׳ Hosea 10:2-3;masculine plural חָֽלְקוּ Psa 55:22; — smooth, slippery, only figurative: Hosea 10:2 of heart of faithless Israel (so Ew Ke Wü Now RVm), We ⟦HELY⟧ >Vrss (not ᵐ5) Hi St who read חֻלַּק, divided is their heart; ᵐ5 ἐμέρισαν; of words, smooth Psa 55:22 i.e. deceptive (|| רַכּוּ דְבָרָיו מִשֶּׁמֶן).

> **A következő szakasz eleje:** Hiph`il Perfect הֶחֱלִיק Psa 36:3, הֶחֱלִיקָה Prov 2:16; 7:5; Imperfect יַחֲלִיקוּן Psa 5:10; Participle מַחֲלִיק Prov 28:23 2t.; make smooth:…

- A: `FALSE;`
- B: `false;`

**Versek (TAHOT):**

- Hós 10:2: חָלַק לִבָּם עַתָּה יֶאְשָׁמוּ הוּא יַעֲרֹף מִזְבְּחוֹתָם יְשֹׁדֵד מַצֵּבוֹתָם
- Zsolt 55:22: חָלְקוּ מַחְמָאֹת פִּיו וּקֲרָב לִבּוֹ רַכּוּ דְבָרָיו מִשֶּׁמֶן וְהֵמָּה פְתִחוֹת

**Sefaria (tévedhet):** fig.: Ho 10:2 of heart of faithless Isr. (so Ew Ke Wü Now RVm), We false; > Vrss (not 𝔊) Hi St who read חֻלַּק, divided is their heart; 𝔊 ἐμέρισαν; of words

## Tb212c42623dd (H0288 אֲחִימֶ֫לֶךְ)

> **Az előző szakasz vége:** …אֲחִימֶ֫לֶךְ proper name, masculine (brother of Melek, Phoenician חמלכת חמלך,; see also אחיהו above)

> **Szakasz:** priest in Saul's (David's) time 1Sam 21:2 (twice in verse); 21:3; 21:9; 22:14, 16 (אֲחִימֶ֑לֶךְ 1Chr 24:31; Psa 52:2 = (title); son of Ahitub 1Sam 22:9, 11 (compare12); 22:20; father of Abiathar 23:6; 30:7; so also 2Sam 8:17 ᵑ6 Ew We Th Dr; where ⟦HELY⟧ ᵑ0; whence id. wrongly 1Chr 24:6, compare 24:4 (אֲח׳ מִבְּנֵי אִיתָמָר) & 18:16 (where read אֲח׳ for אֲב׳).

> **A következő szakasz eleje:** 2 a Hittite 1Sam 26:6.…

- A: `אחימ ׳בן־אביתר`
- B: `אחימ׳ בן־אביתר`

**Versek (TAHOT):**

- 2Sám 8:17: וְצָדוֹק בֶּן אֲחִיטוּב וַאֲחִימֶלֶךְ בֶּן אֶבְיָתָר כֹּהֲנִים וּשְׂרָיָה סוֹפֵר
- 1Krón 24:6: וַיִּכְתְּבֵם שְׁמַעְיָה בֶן נְתַנְאֵל הַסּוֹפֵר מִן הַלֵּוִי לִפְנֵי הַמֶּלֶךְ וְהַשָּׂרִים וְצָדוֹק הַכֹּהֵן וַאֲחִימֶלֶךְ בֶּן אֶבְיָתָר וְרָאשֵׁי הָאָבוֹת לַכֹּהֲנִים וְלַלְוִיִּם בֵּית אָב אֶחָד אָחֻז לְאֶלְעָזָר וְאָחֻז אָחֻז לְאִיתָמָר
- 1Sám 30:7: וַיֹּאמֶר דָּוִד אֶל אֶבְיָתָר הַכֹּהֵן בֶּן אֲחִימֶלֶךְ הַגִּישָׁ הנָּא לִי הָאֵפֹד וַיַּגֵּשׁ אֶבְיָתָר אֶת הָאֵפֹד אֶל דָּוִד
- 1Krón 24:4: וַיִּמָּצְאוּ בְנֵי אֶלְעָזָר רַבִּים לְרָאשֵׁי הַגְּבָרִים מִן בְּנֵי אִיתָמָר וַיַּחְלְקוּם לִבְנֵי אֶלְעָזָר רָאשִׁים לְבֵית אָבוֹת שִׁשָּׁה עָשָׂר וְלִבְנֵי אִיתָמָר לְבֵית אֲבוֹתָם שְׁמוֹנָה
- 1Sám 23:6: וַיְהִי בִּבְרֹחַ אֶבְיָתָר בֶּן אֲחִימֶלֶךְ אֶל דָּוִד קְעִילָה אֵפוֹד יָרַד בְּיָדוֹ
- 1Sám 22:20: וַיִּמָּלֵט בֵּן אֶחָד לַאֲחִימֶלֶךְ בֶּן אֲחִטוּב וּשְׁמוֹ אֶבְיָתָר וַיִּבְרַח אַחֲרֵי דָוִד

**Sefaria (tévedhet):** 23:6; 30:7; so also 2 S 8:17 𝔖 Ew We Th Dr; where MT אחימ׳ בן־אביתר; whence id. wrongly 1 Ch 24:6, cf. v 4 (אֲח׳ מִבְּנֵי אִיתָמָר

## T2419946513d7 (H3384 יָרָה)

> **Az előző szakasz vége:** …Infinitive construct לִירוֺא בַּחִצִּים2Chr 26:15 shoot with arrows.

> **Szakasz:** Imperfect וַיֹּרא֯וּ 2Sam 11:24 and they shot at (אֶלֿ); Participle plural הַמּוֺרִא֯ים 11:24 the shooters, archers; Kt to be read הַמּוֺרַאִים וַיֹּרִאוּ,; but ⟦HELY⟧ א as superfluous, would read הַמּוֺרִים וַיֹּרוּ, from יָרָה (Bö^§ 1088 (8), (9)).

> **A következő szakasz eleje:** Hoph`al Imperfect only in וּמַרְוֶה גַּם הוּא יוֺרֶ֑א Prov 11:25 he that watereth shall himself also be watered (Fl De MV and others derive — 'non bene,' Thes — from √ רוה, q. v., יוֺרֶא for ֗֗֗ יָרְו…

- A: `Masora nothing`
- B: `Masora, noting`

**Versek (TAHOT):**

- 2Sám 11:24: וַיֹּרוּ הַמּוֹרִים אֶל עֲבָדֶךָ מֵעַל הַחוֹמָה וַיָּמוּתוּ מֵעַבְדֵי הַמֶּלֶךְ וְגַם עַבְדְּךָ אוּרִיָּה הַחִתִּי מֵת

**Sefaria (tévedhet):** nincs

## Ta08a130765eb (H2013 הַס)

> **Az előző szakasz vége:** …H2013. has

> **Szakasz:** הָ֑ס הַס, interjection hush! keep silence (probably onomatopoetic) Judg 3:19 and he said, I have a secret errand unto thee, O king, וַיּאֹמֶר הָ֔ס and he said, Keep silence! Amos 6:10 וְאָמַר הָ֔ס (while burying men in a pestilence), 8:3 (elliptical) in every place: הִשְׁלִיךְ הָֽס they cast them (the corpses) forth, (saying) Hush ! followed by ⟦HELY⟧ Hab 2:20; Zeph 1:7; Zechariah 2:17. Inflected, as though a verb, imperative plural הַ֔סּוּ Neh 8:11 (Ges compares Arabic […] [= הֲלֹם] hither! inflected as an imperative, e.g. , : W^AG i. § 368). Hence as denominative

> **A következő szakasz eleje:** Hiph`il imperfect with apocope וַיַּ֫הַס Num 13:30 and Caleb stilled the people.…

- A: `מִפְּנֵי י׳ (מִפָּנָיו)`
- B: `י מִפְּנֵי ׳(מִפָּנָיו)`

**Versek (TAHOT):**

- Hab 2:20: וַיהוָה בְּהֵיכַל קָדְשׁוֹ הַס מִפָּנָיו כָּל הָאָרֶץ
- Sof 1:7: הַס מִפְּנֵי אֲדֹנָי יְהוִה כִּי קָרוֹב יוֹם יְהוָה כִּי הֵכִין יְהוָה זֶבַח הִקְדִּישׁ קְרֻאָיו
- Zak 2:13: הַס כָּל בָּשָׂר מִפְּנֵי יְהוָה כִּי נֵעוֹר מִמְּעוֹן קָדְשׁוֹ
- Neh 8:11: וְהַלְוִיִּם מַחְשִׁים לְכָל הָעָם לֵאמֹר הַסּוּ כִּי הַיּוֹם קָדֹשׁ וְאַל תֵּעָצֵבוּ
- Ámós 8:3: וְהֵילִילוּ שִׁירוֹת הֵיכָל בַּיּוֹם הַהוּא נְאֻם אֲדֹנָי יְהוִה רַב הַפֶּגֶר בְּכָל מָקוֹם הִשְׁלִיךְ הָס

**Sefaria (tévedhet):** ellipt.) in every place הִשְׁלִיךְ הָֽס׃ they cast them (the corpses) forth, (saying) Hush! sq. (מִפָּנָיו) מִפְּנֵי י׳ Hb 2:20 Zp 1:7 Zc 2:17. Inflected, as though a verb

## T13bc505fe0ec (H7710 שָׁדַף)

> **Az előző szakasz vége:** …[שְׁדַף] verb scorch, blight (Late Hebrew id.; Niph`al, Hithpa`el be blighted; Jewish-Aramaic שְׁדַף Ithpe`el burn (up); Arabic […] IV. be dark); —

> **Szakasz:** Passive participle construct, of ears of grain, שְׁדוּפֹת קָדִים Gen 41:6 scorched by a sirocco, so שְׁדֻפוֺת ק׳ 41:23, ⟦HELY⟧ 41:27 (all E).

- A: `שׁ׳ ׳הַקּ`
- B: `שׁ׳ הַקּ׳`

**Versek (TAHOT):**

- 1Móz 41:27: וְשֶׁבַע הַפָּרוֹת הָרַקּוֹת וְהָרָעֹת הָעֹלֹת אַחֲרֵיהֶן שֶׁבַע שָׁנִים הֵנָּה וְשֶׁבַע הַשִׁבֳּלִים הָרֵקוֹת שְׁדֻפוֹת הַקָּדִים יִהְיוּ שֶׁבַע שְׁנֵי רָעָב
- 1Móz 41:23: וְהִנֵּה שֶׁבַע שִׁבֳּלִים צְנֻמוֹת דַּקּוֹת שְׁדֻפוֹת קָדִים צֹמְחוֹת אַחֲרֵיהֶם
- 1Móz 41:6: וְהִנֵּה שֶׁבַע שִׁבֳּלִים דַּקּוֹת וּשְׁדוּפֹת קָדִים צֹמְחוֹת אַחֲרֵיהֶן

**Sefaria (tévedhet):** nincs

## Tff68732d0bfb (H5666 עָבָה)

> **Az előző szakasz vége:** …preposition:

> **Szakasz:** Gen 3:17 ארורה האדמה בעבורך for thy sake, 8:21 בעבור האדם for man's sake, 12:13 לְמַעַן יִיטַב־לִי בַּעֲבוּרֵךְ, 12:16; 18:26, 29; 26:24, Exod 9:16 ׳ב זֹאת 13:8 ⟦HELY⟧ זה 1Sam 12:22; 2Sam 5:12; 6:12; 7:21; 9:1, 7; Amos 2:6; 8:6 ואביון ב׳ נַעֲלָ֑יִם, Micah 2:10 ׳ב טָמְאָה on account of uncleanness, Psa 106:32; 132:10, etc.; 2Sam 12:21 ב׳ הַיֶּלֶד חַי because of the child, (being) alive (= while he was alive), Jer 14:4 **< read חַתּוּ הָאֲדָמָה וְעֹבְדֵי Duhm, compare ᵐ5. חַ֫תָּה ׳ב הָאֲדָמָה on account of the ground, (which) is dismayed, Job 20:2 וּבַעֲבוּר חוּשִׁי בִּי read ׳וב זֹאת, or וּבַעֲבוּרָהּ.

> **A következő szakasz eleje:** b. followed by infinitive (compare לְמַעַן), in order to, Exod 9:16 ב׳ הַרְאֹתְךָ אֶת־כֹּחִי, 1Sam 1:6; 2Sam 10:3 את־העיר ׳ב הֲּקֹר, 18:18: so לְבַעֲבוּר Exod 20:20; 2Sam 14:20; 17:14; בעבור לְ 1Chr 1…

- A: `ב׳`
- B: `׳ב`

**Versek (TAHOT):**

- 2Móz 13:8: וְהִגַּדְתָּ לְבִנְךָ בַּיּוֹם הַהוּא לֵאמֹר בַּעֲבוּר זֶה עָשָׂה יְהוָה לִי בְּצֵאתִי מִמִּצְרָיִם
- 1Sám 12:22: כִּי לֹא יִטֹּשׁ יְהוָה אֶת עַמּוֹ בַּעֲבוּר שְׁמוֹ הַגָּדוֹל כִּי הוֹאִיל יְהוָה לַעֲשׂוֹת אֶתְכֶם לוֹ לְעָם
- 2Móz 9:16: וְאוּלָם בַּעֲבוּר זֹאת הֶעֱמַדְתִּיךָ בַּעֲבוּר הַרְאֹתְךָ אֶת כֹּחִי וּלְמַעַן סַפֵּר שְׁמִי בְּכָל הָאָרֶץ
- 2Sám 5:12: וַיֵּדַע דָּוִד כִּי הֱכִינוֹ יְהוָה לְמֶלֶךְ עַל יִשְׂרָאֵל וְכִי נִשֵּׂא מַמְלַכְתּוֹ בַּעֲבוּר עַמּוֹ יִשְׂרָאֵל
- 1Móz 26:24: וַיֵּרָא אֵלָיו יְהוָה בַּלַּיְלָה הַהוּא וַיֹּאמֶר אָנֹכִי אֱלֹהֵי אַבְרָהָם אָבִיךָ אַל תִּירָא כִּי אִתְּךָ אָנֹכִי וּבֵרַכְתִּיךָ וְהִרְבֵּיתִי אֶת זַרְעֲךָ בַּעֲבוּר אַבְרָהָם עַבְדִּי
- 2Sám 6:12: וַיֻּגַּד לַמֶּלֶךְ דָּוִד לֵאמֹר בֵּרַךְ יְהוָה אֶת בֵּית עֹבֵד אֱדֹם וְאֶת כָּל אֲשֶׁר לוֹ בַּעֲבוּר אֲרוֹן הָאֱלֹהִים וַיֵּלֶךְ דָּוִד וַיַּעַל אֶת אֲרוֹן הָאֱלֹהִים מִבֵּית עֹבֵד אֱדֹם עִיר דָּוִד בְּשִׂמְחָה

**Sefaria (tévedhet):** nincs

## Tf639c1b62e52 (H1237 בִּקְעָה)

> **Az előző szakasz vége:** …valley (opposed to הַר mountain) Deut 8:7; 11:11; compare Isa 41:18; also 63:14 תֵרֵד בַּבִּקְעָח כַּבְּהֵמָה; in creation-poem Psa 104:8 יַעֲלוּ הָרִים יֵרְדוּ בְקָעוֺת.

> **Szakasz:** plain (sometimes valley-plain, broad valley) Gen 11:2; also Ezek 3:22-23, 8:4; 37:1-2,(עַל־פְּנֵי הַבּ׳) as level, opposed to הָֽרְכָּ סִים Isa 40:4 (|| מִישׁוֺר); elsewhere construct mostly with proper name Deut 34:3 ב׳ יְרֵחוֺ (appositive הַכִּכָּר), ב׳ מִצְפֶה Josh 11:8, ב׳ הַלְּבָנוֺן 11:17; 12:7, ב׳ מִגִדּוֺ2Chr 35:22 compare Zech 12:11, ב׳ אוֺנוֺ Neh 6:2; אָֿוֶן׳ב Amos 1:5 plain of idolatry = Baalbek (Damascus, according to Wetzst in De^Jes 3, 702; ᵐ5 πέδιον ⟦HELY⟧

- A: `Ὤη).`
- B: `Ὤν).`

**Versek (TAHOT):**

- Ámós 1:5: וְשָׁבַרְתִּי בְּרִיחַ דַּמֶּשֶׂק וְהִכְרַתִּי יוֹשֵׁב מִבִּקְעַת אָוֶן וְתוֹמֵךְ שֵׁבֶט מִבֵּית עֶדֶן וְגָלוּ עַם אֲרָם קִירָ האָמַר יְהוָה
- Neh 6:2: וַיִּשְׁלַח סַנְבַלַּט וְגֶשֶׁם אֵלַי לֵאמֹר לְכָ הוְנִוָּעֲדָה יַחְדָּו בַּכְּפִירִים בְּבִקְעַת אוֹנוֹ וְהֵמָּה חֹשְׁבִים לַעֲשׂוֹת לִי רָעָה

**Sefaria (tévedhet):** nincs

## T256f4a7ade02 (H4480 מִן־)

> **Az előző szakasz vége:** … 7:4 יָשָׁר מִמְּסוּכָה the uprightest is (sharper) than a thorn-hedge (but We from), Job 11:7; 28:18; Psa 4:8 מֵעֵת beyond (that of) the time when etc. Ecclesiastes 4:17; Eccl 9:17; compare Ezek 15:2.

> **Szakasz:** מן not unfrequently expresses the idea of a thing being too much for a person, or surpassing his powers: Gen 18:14 ⟦HELY⟧ can a thing be too hard for J.? (so Deut 17:8 +; compare Psa 131:1; 139:6 + ), 32:11 מִן קָטֹנְתִּי, Deut 14:24 כִּי יִרְבֶּה מִמְּךָ הַדֶּרֶךְ = is too great for thee (1Kin 19:7), 1Ki 32:47 מִכֶּם רֵק: so with עָצַם Gen 26:16, כָּבֵד be too heavy for Exod 18:18; Psa 38:5, מָךְ Lev 27:8 (too poor to pay), קָשָׁה Deut 1:7, צַר be too narrow for, 2Kin 6:1; Isa 49:19, קצר 50:2, אָמַץ Psa 18:18, נמני ירום is too high for me 61:3, גָּבַר 65:4; ַהמְעַט מִמְּךָ Job 15:11 too little for thee ? ַהמְעַט מִכֶּם Num 16:9; Isa 7:13; Ezek 34:18 (see מְעַט; also on 16:20); often with an infinitive, as Gen 4:13 מִנְּשׂוֺא עֲוֺנִי גָּדוֺל is greater than I can bear, 30:7 their substance was רַב מִשֶּׁבֶת יַחְדָּו literally great beyond dwelling together = too great for (their) dwelling together, Exod 12:4; Judg 7:2 רַב מִתִּתִּי = too great for me to give, 1Sam 25:17b 1Kin 8:64 מֵהָכִיל רַב, Isa 28:20; 33:19; 59:1; Hab 1:13; Psa 40:6; Ruth 1:12: note especially מִן רַב it is more than that . . . (= there is enough of), Exod 9:28; 1Kin 12:28, followed by substantive Ezek 44:6 (see רַב); and Isa 49:6 וגו לְהָקִים ׳עֶבֶד לִי מִהְיוֺתְךָ נָקֵל too light for thy being my servant was it to raise up, etc., Ezek 8:17 וגו ׳מֵעֲשׂוֺת יִשְׂר לְבֵית ׳הֲנָקֵל was it too trifling to the house of Israel for the doing etc. (less than the doing etc. deserved) ? (but ? read עֲשׂוֺת on analogue of 1Kin 16:31).

> **A következő szakasz eleje:** 7 מן is prefixed to an infin.:…

- A: `הֲיִפָּלֵא מי׳ דָּבָר`
- B: `׳מי הֲיִפָּלֵא דָּבָר`

**Versek (TAHOT):**

- 1Móz 18:14: הֲיִפָּלֵא מֵיְהוָה דָּבָר לַמּוֹעֵד אָשׁוּב אֵלֶיךָ כָּעֵת חַיָּה וּלְשָׂרָה בֵן
- 5Móz 17:8: כִּי יִפָּלֵא מִמְּךָ דָבָר לַמִּשְׁפָּט בֵּין דָּם לְדָם בֵּין דִּין לְדִין וּבֵין נֶגַע לָנֶגַע דִּבְרֵי רִיבֹת בִּשְׁעָרֶיךָ וְקַמְתָּ וְעָלִיתָ אֶל הַמָּקוֹם אֲשֶׁר יִבְחַר יְהוָה אֱלֹהֶיךָ בּוֹ
- Zsolt 131:1: יְהוָה לֹא גָבַהּ לִבִּי וְלֹא רָמוּ עֵינַי וְלֹא הִלַּכְתִּי בִּגְדֹלוֹת וּבְנִפְלָאוֹת מִמֶּנִּי שִׁיר הַמַּעֲלוֹת לְדָוִד
- Zsolt 139:6: פְּלִיאָה דַעַת מִמֶּנִּי נִשְׂגְּבָה לֹא אוּכַל לָהּ
- Zsolt 32:11: שִׂמְחוּ בַיהוָה וְגִילוּ צַדִּיקִים וְהַרְנִינוּ כָּל יִשְׁרֵי לֵב
- 5Móz 14:24: וְכִי יִרְבֶּה מִמְּךָ הַדֶּרֶךְ כִּי לֹא תוּכַל שְׂאֵתוֹ כִּי יִרְחַק מִמְּךָ הַמָּקוֹם אֲשֶׁר יִבְחַר יְהוָה אֱלֹהֶיךָ לָשׂוּם שְׁמוֹ שָׁם כִּי יְבָרֶכְךָ יְהוָה אֱלֹהֶיךָ

**Sefaria (tévedhet):** nincs

## T03123490bc89 (H3336 יֵ֫צֶר)

> **Az előző szakasz vége:** …H3336. yetser

> **Szakasz:** I. ⟦HELY⟧ noun masculine^Isa 26:3 form, framing, purpose; — י׳ Gen 6:5 5t.; יִצְרוֺ Deut 31:21; Hab 2:18; יִצְרֵנוּ Psa 103:14; —

> **A következő szakasz eleje:** 1 pottery, formed by the potter Isa 29:16.…

- A: `יֵ֫צָר`
- B: `יֵ֫צֶר`

**Versek (TAHOT):**

- Ézs 26:3: יֵצֶר סָמוּךְ תִּצֹּר שָׁלוֹם שָׁלוֹם כִּי בְךָ בָּטוּחַ
- 1Móz 6:5: וַיַּרְא יְהוָה כִּי רַבָּה רָעַת הָאָדָם בָּאָרֶץ וְכָל יֵצֶר מַחְשְׁבֹת לִבּוֹ רַק רַע כָּל הַיּוֹם
- 5Móz 31:21: וְהָיָה כִּי תִמְצֶאןָ אֹתוֹ רָעוֹת רַבּוֹת וְצָרוֹת וְעָנְתָה הַשִּׁירָה הַזֹּאת לְפָנָיו לְעֵד כִּי לֹא תִשָּׁכַח מִפִּי זַרְעוֹ כִּי יָדַעְתִּי אֶת יִצְרוֹ אֲשֶׁר הוּא עֹשֶׂה הַיּוֹם בְּטֶרֶם אֲבִיאֶנּוּ אֶל הָאָרֶץ אֲשֶׁר נִשְׁבָּעְתִּי
- Hab 2:18: מָה הוֹעִיל פֶּסֶל כִּי פְסָלוֹ יֹצְרוֹ מַסֵּכָה וּמוֹרֶה שָּׁקֶר כִּי בָטַח יֹצֵר יִצְרוֹ עָלָיו לַעֲשׂוֹת אֱלִילִים אִלְּמִים
- Zsolt 103:14: כִּי הוּא יָדַע יִצְרֵנוּ זָכוּר כִּי עָפָר אֲנָחְנוּ

**Sefaria (tévedhet):** nincs

## Tb7056e06bd02 (H6994 קָטֹן)

> **Az előző szakasz vége:** …er room (specific designation; הַקּ׳) Exod 26:33; 28:29 +; inner room Lev 4:6; 16:2 +, but specific designation קדשׁ הקדשׁים Exod 26:33-34, 1Chr 6:34; שֶׁקֶל הק׳shekel of the sanctuary Exod 30:13 24t. P.

> **Szakasz:** the temple and its precincts2Chr 29:7; Dan 8:13 +; שָׂרֵי ק׳ Isa 43:28; 1Chr 24:5; בְּקָדְשׁוֺ דכּר Psa 60:8 = 108:8 (oracle; al. by his holiness, as נשׁבעתי בקדשׁי 89:36), temple by itself 2Chr 29:5; בית (ה)ק׳ Isa 64:10; 1Chr 29:3; הֵיכַל קדשׁך Psa 5:8 = 138:2; 79:1; הַקּ׳ outer room 1Kin 8:10 2Chr 5:11; courts of priests Ezek 42:14; 44:27 (twice in verse); חצרות קדשׁי Isa 62:9; inner room Ezek 41:21, 23, specifically דְּבִּיר קדשׁך Psa 28:2; קדשׁ הקדשׁים 1Kin 6:16; 7:50; 8:6; 2Chr 3:8, 10; 4:22; 5:7; Ezek 41:4; לִשְׁכוֺת הַקּ׳ 42:13; 44:19; 46:19 (see ⟦HELY⟧ 1c).

> **A következő szakasz eleje:** e. Jerusalem and its hills: מקום קדשׁו Ezra 9:8, עיר הק׳ Isa 48:2; 52:1; Neh 11:1, 18, ׳ע קדשׁך Dan 9:24, הר (ה)ק׳ Isa 11:9 6t. Isa^2; Isa^3; Jer 31:23; Ezek 20:40; Joel 2:1; Joel 4:17; Obadiah 16; Zeph…

- A: `לִשְׁכָּה`
- B: `לִשְׁכָּךְ`

**Versek (TAHOT):**

- Ez 46:19: וַיְבִיאֵנִי בַמָּבוֹא אֲשֶׁר עַל כֶּתֶף הַשַּׁעַר אֶל הַלִּשְׁכוֹת הַקֹּדֶשׁ אֶל הַכֹּהֲנִים הַפֹּנוֹת צָפוֹנָ הוְהִנֵּה שָׁם מָקוֹם בַּיַּרְכָתַיִם יָמָּ ה
- Ez 44:19: וּבְצֵאתָם אֶל הֶחָצֵר הַחִיצוֹנָה אֶל הֶחָצֵר הַחִיצוֹנָה אֶל הָעָם יִפְשְׁטוּ אֶת בִּגְדֵיהֶם אֲשֶׁר הֵמָּה מְשָׁרְתִם בָּם וְהִנִּיחוּ אוֹתָם בְּלִשְׁכֹת הַקֹּדֶשׁ וְלָבְשׁוּ בְּגָדִים אֲחֵרִים וְלֹא יְקַדְּשׁוּ אֶת הָעָם בְּבִגְדֵיהֶם
- Ez 42:13: וַיֹּאמֶר אֵלַי לִשְׁכוֹת הַצָּפוֹן לִשְׁכוֹת הַדָּרוֹם אֲשֶׁר אֶל פְּנֵי הַגִּזְרָה הֵנָּה לִשְׁכוֹת הַקֹּדֶשׁ אֲשֶׁר יֹאכְלוּ שָׁם הַכֹּהֲנִים אֲשֶׁר קְרוֹבִים לַיהוָה קָדְשֵׁי הַקֳּדָשִׁים שָׁם יַנִּיחוּ קָדְשֵׁי הַקֳּדָשִׁים וְהַמִּנְחָה וְהַחַטָּאת וְהָאָשָׁם כִּי הַמָּקוֹם קָדֹשׁ
- Ez 41:4: וַיָּמָד אֶת אָרְכּוֹ עֶשְׂרִים אַמָּה וְרֹחַב עֶשְׂרִים אַמָּה אֶל פְּנֵי הַהֵיכָל וַיֹּאמֶר אֵלַי זֶה קֹדֶשׁ הַקֳּדָשִׁים
- 2Krón 5:7: וַיָּבִיאוּ הַכֹּהֲנִים אֶת אֲרוֹן בְּרִית יְהוָה אֶל מְקוֹמוֹ אֶל דְּבִיר הַבַּיִת אֶל קֹדֶשׁ הַקְּדָשִׁים אֶל תַּחַת כַּנְפֵי הַכְּרוּבִים
- 2Krón 4:22: וְהַמְזַמְּרוֹת וְהַמִּזְרָקוֹת וְהַכַּפּוֹת וְהַמַּחְתּוֹת זָהָב סָגוּר וּפֶתַח הַבַּיִת דַּלְתוֹתָיו הַפְּנִימִיּוֹת לְקֹדֶשׁ הַקֳּדָשִׁים וְדַלְתֵי הַבַּיִת לַהֵיכָל זָהָב

**Sefaria (tévedhet):** nincs

## Tc2e0b7c55d3e (H4865 מִשְׁבְּצוֹת)

> **Az előző szakasz vége:** …מִשְׁבְּצ(וֺ)ת noun feminine^Exod 28:25

> **Szakasz:** plural chequered (or plaited) work, usually of settings for gems; — מ׳ זָהָב (i.e. plaited with gold-thread) for two gems on high priest's ephod (P): Exod 28:11, 13; 39:6, 13, 16; מ׳ absolute 28:14, 25, 39; 39:18; מִמּ׳ ⟦HELY⟧ Psa 45:14 her clothing is of chequer work in wrought with gold; < Krochm Gr Che^comm. {abbrev}לְבוּשָׁהּ ז בְּמִשְׁבְּצוֺת פְּנִינִים (see פְּנִימָה above) pearls in plaited settings of gold (-thread).

- A: `׳ז לְבוּשָׁהּ`
- B: `ז׳ לְבוּשָׁהּ`

**Versek (TAHOT):**

- Zsolt 45:14: כָּל כְּבוּדָּה בַת מֶלֶךְ פְּנִימָה מִמִּשְׁבְּצוֹת זָהָב לְבוּשָׁהּ
- 2Móz 39:18: וְאֵת שְׁתֵּי קְצוֹת שְׁתֵּי הָעֲבֹתֹת נָתְנוּ עַל שְׁתֵּי הַמִּשְׁבְּצֹת וַיִּתְּנֻם עַל כִּתְפֹת הָאֵפֹד אֶל מוּל פָּנָיו
- 2Móz 28:14: וּשְׁתֵּי שַׁרְשְׁרֹת זָהָב טָהוֹר מִגְבָּלֹת תַּעֲשֶׂה אֹתָם מַעֲשֵׂה עֲבֹת וְנָתַתָּה אֶת שַׁרְשְׁרֹת הָעֲבֹתֹת עַל הַמִּשְׁבְּצֹת
- 2Móz 39:6: וַיַּעֲשׂוּ אֶת אַבְנֵי הַשֹּׁהַם מֻסַבֹּת מִשְׁבְּצֹת זָהָב מְפֻתָּחֹת פִּתּוּחֵי חוֹתָם עַל שְׁמוֹת בְּנֵי יִשְׂרָאֵל
- 2Móz 28:11: מַעֲשֵׂה חָרַשׁ אֶבֶן פִּתּוּחֵי חֹתָם תְּפַתַּח אֶת שְׁתֵּי הָאֲבָנִים עַל שְׁמֹת בְּנֵי יִשְׂרָאֵל מֻסַבֹּת מִשְׁבְּצוֹת זָהָב תַּעֲשֶׂה אֹתָם

**Sefaria (tévedhet):** 28:11, 13; 39:6, 13, 16; מ׳ abs. 28:13, 14, 25; 39:18; מִמּ׳ ז׳ לְבוּשָׁהּ ψ 45:14 her clothing is of chequer work in wrought with gold; Comm

## T9b6d8f6f0442 (H4350 מְכוֹנָה)

> **Az előző szakasz vége:** …מְכֹנָה מְכוֺנָה,

> **Szakasz:** noun feminine fixed resting-place, base; — absolute מ׳ 1Kin 7:27 5t.; מְכֹנָה 7:34 (twice in verse); 7:35; suffix מְכֻנָתָתּ Zech 5:11 (Ges^§ 27, 3. R. 1); plural מְכוֺנוֺת Jer 27:19, מְכֹנֹת 1Kin 7:27 12t.; suffix מְכוֺנֹתָ֯ו Ezra 3:3; — base or stand of laver ⟦HELY⟧ 1Kin 7:27 (twice in verse) + 13 t. 1 Kings 7; 2Kin 16:17; 25:13, 16 = Jer 52:17, 20; 27:19; 2Chr 4:14 (twice in verse); of altar Ezra 3:3; of the symbolic ephah Zech 5:11.

- A: `כִּיּוֺד`
- B: `כִּיּוֺר`

**Versek (TAHOT):**

- 1Kir 7:27: וַיַּעַשׂ אֶת הַמְּכֹנוֹת עֶשֶׂר נְחֹשֶׁת אַרְבַּע בָּאַמָּה אֹרֶךְ הַמְּכוֹנָה הָאֶחָת וְאַרְבַּע בָּאַמָּה רָחְבָּהּ וְשָׁלֹשׁ בָּאַמָּה קוֹמָתָהּ
- Ezsd 3:3: וַיָּכִינוּ הַמִּזְבֵּחַ עַל מְכוֹנֹתָיו כִּי בְּאֵימָה עֲלֵיהֶם מֵעַמֵּי הָאֲרָצוֹת וַיַּעֲלוּ עָלָיו עֹלוֹת לַיהוָה עֹלוֹת לַבֹּקֶר וְלָעָרֶב
- 2Kir 16:17: וַיְקַצֵּץ הַמֶּלֶךְ אָחָז אֶת הַמִּסְגְּרוֹת הַמְּכֹנוֹת וַיָּסַר מֵעֲלֵיהֶם אֶת הַכִּיֹּר וְאֶת הַיָּם הוֹרִד מֵעַל הַבָּקָר הַנְּחֹשֶׁת אֲשֶׁר תַּחְתֶּיהָ וַיִּתֵּן אֹתוֹ עַל מַרְצֶפֶת אֲבָנִים
- 2Kir 25:13: וְאֶת עַמּוּדֵי הַנְּחֹשֶׁת אֲשֶׁר בֵּית יְהוָה וְאֶת הַמְּכֹנוֹת וְאֶת יָם הַנְּחֹשֶׁת אֲשֶׁר בְּבֵית יְהוָה שִׁבְּרוּ כַשְׂדִּים וַיִּשְׂאוּ אֶת נְחֻשְׁתָּם בָּבֶלָ ה
- Jer 52:17: וְאֶת עַמּוּדֵי הַנְּחֹשֶׁת אֲשֶׁר לְבֵית יְהוָה וְאֶת הַמְּכֹנוֹת וְאֶת יָם הַנְּחֹשֶׁת אֲשֶׁר בְּבֵית יְהוָה שִׁבְּרוּ כַשְׂדִּים וַיִּשְׂאוּ אֶת כָּל נְחֻשְׁתָּם בָּבֶלָ ה
- Jer 27:19: כִּי כֹה אָמַר יְהוָה צְבָאוֹת אֶל הָעַמֻּדִים וְעַל הַיָּם וְעַל הַמְּכֹנוֹת וְעַל יֶתֶר הַכֵּלִים הַנּוֹתָרִים בָּעִיר הַזֹּאת

**Sefaria (tévedhet):** nincs

## T8886b9574ddd (H2503 חֶ֫לֶץ)

> **Az előző szakasz vége:** …חֶ֫לֶץ proper name, masculine (vigour)

> **Szakasz:** one of David's heroes 2Sam 23:26, ᵐ5 Σελλης, A Ελλης, ᵐ5^L Χαλλης; = 1Chr 11:27 ᵐ5 Ξελλης, ᵐ5^L Ελλης; also 27:10 ᵐ5 ⟦HELY⟧ A ᵐ5^L Ξελλης (in both, Baer חֶלֶץ, van d. H. חֵלֶץ).

> **A következő szakasz eleje:** 2 man of Judah 1Chr 2:39 = חָ֑לֶץ 2:39 ᵐ5 Ξελλης, ᵐ5^L Αλλαν.…

- A: `Ξεσλης,`
- B: `Χεσλης,`

**Versek (TAHOT):**

- 1Krón 27:10: הַשְּׁבִיעִי לַחֹדֶשׁ הַשְּׁבִיעִי חֶלֶץ הַפְּלוֹנִי מִן בְּנֵי אֶפְרָיִם וְעַל מַחֲלֻקְתּוֹ עֶשְׂרִים וְאַרְבָּעָה אָלֶף
- 1Krón 11:27: שַׁמּוֹת הַהֲרוֹרִי חֶלֶץ הַפְּלוֹנִי
- 2Sám 23:26: חֶלֶץ הַפַּלְטִי עִירָא בֶן עִקֵּשׁ הַתְּקוֹעִי

**Sefaria (tévedhet):** nincs

## T17af3cef2687 (H2063 זֹאת)

> **Az előző szakasz vége:** …lement la prefixed, who, which (in origin = Hebrew הַלָּזֶה this, q. v.); Sabean דֿן this, feminine דֿ דֿת, who, which, feminine דֿת (Prä^ZMG. 1872, 419, DHM^ZMG. 1883, 338 f., also^Epigr. Denkm. 65);

> **Szakasz:** Biblical Aramaic דִּי which, דְּנָה דִּכֵּן, דֵּךְ, (q. v.) this, feminine דָּא (= זֹאת), דָּךְ; Palmyrene and Nabataean די which, דנה this; דְּ ᵑ7 which, דֵּיכֵּי דֵּין, this, feminine דָּא; with הא lo! prefixed, ⟦HELY⟧ (Syriac […], contracted from ), ; Syriac […] who, which; Samaritan who, which, this, feminine Mandean ד who, which, דהֿ this (rare), more commonly האזין האדין, (Nö^Mand § 80, 81). Alike in Hebrew and the other dialects, the corresponding plur. is derived from a different source: Hebrew אֵלָּה, Phoenician אל, Ethiopic […] 'ell¥, 'ell¹, these, 'ella, who, Arabic […], these, , owners of, Sabean אלן these, אלי אל, who, which, Aramaic אִלֵּין, with הא lo! prefixed, , Samaritan […], Mandean עלין. Only the Arabic forms its own plural . V. further W^SG 107 ff.) —

> **A következő szakasz eleje:** 1 standing alone:…

- A: `הָדָא הָדֵין,`
- B: `הָדֵין, הָדָא`

**Versek (TAHOT):**

- 1Móz 2:23: וַיֹּאמֶר הָאָדָם זֹאת הַפַּעַם עֶצֶם מֵעֲצָמַי וּבָשָׂר מִבְּשָׂרִי לְזֹאת יִקָּרֵא אִשָּׁה כִּי מֵאִישׁ לֻקֳחָה זֹּאת
- 1Móz 3:13: וַיֹּאמֶר יְהוָה אֱלֹהִים לָאִשָּׁה מַה זֹּאת עָשִׂית וַתֹּאמֶר הָאִשָּׁה הַנָּחָשׁ הִשִּׁיאַנִי וָאֹכֵל
- 1Móz 3:14: וַיֹּאמֶר יְהֹוָה אֱלֹהִים אֶל הַנָּחָשׁ כִּי עָשִׂיתָ זֹּאת אָרוּר אַתָּה מִכָּל הַבְּהֵמָה וּמִכֹּל חַיַּת הַשָּׂדֶה עַל גְּחֹנְךָ תֵלֵךְ וְעָפָר תֹּאכַל כָּל יְמֵי חַיֶּיךָ
- 1Móz 9:12: וַיֹּאמֶר אֱלֹהִים זֹאת אוֹת הַבְּרִית אֲשֶׁר אֲנִי נֹתֵן בֵּינִי וּבֵינֵיכֶם וּבֵין כָּל נֶפֶשׁ חַיָּה אֲשֶׁר אִתְּכֶם לְדֹרֹת עוֹלָם
- 1Móz 9:17: וַיֹּאמֶר אֱלֹהִים אֶל נֹחַ זֹאת אוֹת הַבְּרִית אֲשֶׁר הֲקִמֹתִי בֵּינִי וּבֵין כָּל בָּשָׂר אֲשֶׁר עַל הָאָרֶץ
- 1Móz 12:7: וַיֵּרָא יְהוָה אֶל אַבְרָם וַיֹּאמֶר לְזַרְעֲךָ אֶתֵּן אֶת הָאָרֶץ הַזֹּאת וַיִּבֶן שָׁם מִזְבֵּחַ לַיהוָה הַנִּרְאֶה אֵלָיו

**Sefaria (tévedhet):** nincs

## T9075b0dbaf8e (H7886 שִׁילֹה)

> **Az előző szakasz vége:** …H7886. Shiloh

> **Szakasz:** שִׁילֹה Gen 49:10, apparently noun, but probably = שֶׁלּוֺ he whose it is, or that which belongs to him, see infra; views are: (1) שִׁיל (= שָׁלִיל, Late Hebrew embryo, + suffix הֹ֯ = his son, ᵑ7 Jerome Rabb Calv); -2שִׁילוֺ שִׁלוּ, proper name, of a location (q. v.) Herder De and most (until recently); (3) proper name of Messiah, AV RV Münster (1534) on basis of Talmud Sanh ⟦HELY⟧ groundless; -4 Jerome שׁלה = שָׁלֻחַ, qui mittendus est; (5) שֶׁלֹּה = לוֺ + ᵑ7 שֶׁ,^Onk whose is the kingdom, ᵑ6 whose it is, so Aphr Ephr ᵐ5 ἕως ἂν ἔλθῃ τὰ ἀποκείμενα αὐτῷ (Manuscripts ᾧ ἀπόκειται); so Samaritan שלה, compare אֲשֶׁר לוֺ הַמִּשְׁפָּט Ezek 21:32, Aq Symm Theod Saad; this reading best, but exact translation not certain; see Dr^JPhil. xiv (1885), 1 ff. Gn. 418 ff. Br^MP 95 ff., intr. 238 ff. Poznanvski^Schiloh (1904).

> **A következő szakasz eleje:** שׁילל…

- A: `98:b;`
- B: `98b;`

**Versek (TAHOT):**

- Ez 21:27: עַוָּה עַוָּה עַוָּה אֲשִׂימֶנָּה גַּם זֹאת לֹא הָיָה עַד בֹּא אֲשֶׁר לוֹ הַמִּשְׁפָּט וּנְתַתִּיו
- 1Móz 49:10: לֹא יָסוּר שֵׁבֶט מִיהוּדָה וּמְחֹקֵק מִבֵּין רַגְלָיו עַד כִּי יָבֹא שִׁילוֹ וְלוֹ יִקְּהַת עַמִּים

**Sefaria (tévedhet):** nincs

## Te07079aad787 (H1540 גָּלָה)

> **Az előző szakasz vége:** …Infinitive בְּהִתְגַּלּוֺת לִבּוֺ that his heart may reveal itself Prov 18:2.

> **Szakasz:** ⟦HELY⟧ verb reveal (Biblical Hebrew גָּלָה uncover, reveal); —

> **A következő szakasz eleje:** Pe`al reveal secrets, human agent: Infinitive לְמִגְלֵא Dan 2:47; of God, Participle active גָּלֵא 2:22; 2:28; 2:29; 2:47.…

- A: `[גְּלָא, גְּלָה]`
- B: `[גְּלָה גְּלָא,]`

**Versek (TAHOT):**

- 1Móz 9:21: וַיֵּשְׁתְּ מִן הַיַּיִן וַיִּשְׁכָּר וַיִּתְגַּל בְּתוֹךְ אָהֳלוֹ
- 1Móz 35:7: וַיִּבֶן שָׁם מִזְבֵּחַ וַיִּקְרָא לַמָּקוֹם אֵל בֵּית אֵל כִּי שָׁם נִגְלוּ אֵלָיו הָאֱלֹהִים בְּבָרְחוֹ מִפְּנֵי אָחִיו
- 2Móz 20:26: וְלֹא תַעֲלֶה בְמַעֲלֹת עַל מִזְבְּחִי אֲשֶׁר לֹא תִגָּלֶה עֶרְוָתְךָ עָלָיו
- 3Móz 18:6: אִישׁ אִישׁ אֶל כָּל שְׁאֵר בְּשָׂרוֹ לֹא תִקְרְבוּ לְגַלּוֹת עֶרְוָה אֲנִי יְהוָה
- 3Móz 18:7: עֶרְוַת אָבִיךָ וְעֶרְוַת אִמְּךָ לֹא תְגַלֵּה אִמְּךָ הִוא לֹא תְגַלֶּה עֶרְוָתָהּ
- 3Móz 18:8: עֶרְוַת אֵשֶׁת אָבִיךָ לֹא תְגַלֵּה עֶרְוַת אָבִיךָ הִוא

**Sefaria (tévedhet):** nincs

## T8e6e55ed17ad (H0988 בָּטַל)

> **Az előző szakasz vége:** …[בָּטַל] verb cease (Late Hebrew בָּטֵל, Arabic […], Ethiopic […] both be futile, vain, but Assyrian ba‰âlu, cease Lotz^TP 68, so Aramaic בְּטֵיל, ) —

> **Szakasz:** Perfect ⟦HELY⟧ consecutive Eccl 12:3 and the grinders cease.

> **A következő szakasz eleje:** I. בטן (meaning dubious; √ of following).…

- A: `וּבָֽטְליּ`
- B: `וּבָֽטְלוּ`

**Versek (TAHOT):**

- Préd 12:5: בַּיּוֹם שֶׁיָּזֻעוּ שֹׁמְרֵי הַבַּיִת וְהִתְעַוְּתוּ אַנְשֵׁי הֶחָיִל וּבָטְלוּ הַטֹּחֲנוֹת כִּי מִעֵטוּ וְחָשְׁכוּ הָרֹאוֹת בָּאֲרֻבּוֹת

**Sefaria (tévedhet):** nincs

## Td080d89ca241 (H6732 צִיץ)

> **Az előző szakasz vége:** …H6732. Tsits

> **Szakasz:** III. צִיץ proper name, of a location in מַעֲלֵה הַצּ׳2Chr 20:16; ה perhaps radical, compare Wady ⟦HELY⟧ north of Engedi, Buhl^Geogr. 97; ᵐ5 Ασαε ᵐ5^L τῆς έζοχῆς Ασισα.

- A: `„aƒâƒâ and plateau „aƒâƒâ,`
- B: `Ḥaṣâṣâ and plateau Ḥaṣâṣâ,`

**Versek (TAHOT):**

- 2Krón 20:16: מָחָר רְדוּ עֲלֵיהֶם הִנָּם עֹלִים בְּמַעֲלֵה הַצִּיץ וּמְצָאתֶם אֹתָם בְּסוֹף הַנַּחַל פְּנֵי מִדְבַּר יְרוּאֵל

**Sefaria (tévedhet):** n.pr.loc. in מַעֲלֵה הַצּ׳ 2 Ch 20:16; ה perhaps radical, cf. Wady Ḥaṣâṣâ, and plateau Ḥaṣâṣâ, N. of Engedi, BuhlGeogr. 97; 𝔊 Ασαε, 𝔊L τῆς ἐξοχῆς Ασισα

## T3b6240184fdd (H2342 חוּל)

> **Az előző szakasz vége:** …twist, writhe:

> **Szakasz:** in pain, especially childbirth Isa 26:17; 45:10 ⟦HELY⟧ (|| מה־תוליד; metaphor, of sea 23:4 (|| ילד); Israel 26:18 (|| הרה), 54:1 (|| ילד); Zion 66:7-8, (|| id.), Micah 4:10 (|| גֹּ֫חִי, simile כיולדה; compare see 9), Jer 4:31.

> **A következő szakasz eleje:** b. figurative, be in severe pain, or anguish (mostly in poetry and elevated prose), followed by מפני Deut 2:25 (|| רגז, compare also פַּחַד and יִרְאָה v^a); Ezek 30:16; Psa 96:9; Jer 5:22 (|| ירא); f…

- A: `׳מַה־תח`
- B: `מַה־תח׳`

**Versek (TAHOT):**

- Ézs 45:10: הוֹי אֹמֵר לְאָב מַה תּוֹלִיד וּלְאִשָּׁה מַה תְּחִילִי ן
- Ézs 26:17: כְּמוֹ הָרָה תַּקְרִיב לָלֶדֶת תָּחִיל תִּזְעַק בַּחֲבָלֶיהָ כֵּן הָיִינוּ מִפָּנֶיךָ יְהוָה
- Ézs 23:4: בּוֹשִׁי צִידוֹן כִּי אָמַר יָם מָעוֹז הַיָּם לֵאמֹר לֹא חַלְתִּי וְלֹא יָלַדְתִּי וְלֹא גִדַּלְתִּי בַּחוּרִים רוֹמַמְתִּי בְתוּלוֹת
- Ézs 26:18: הָרִינוּ חַלְנוּ כְּמוֹ יָלַדְנוּ רוּחַ יְשׁוּעֹת בַּל נַעֲשֶׂה אֶרֶץ וּבַל יִפְּלוּ יֹשְׁבֵי תֵבֵל
- Ézs 54:1: רָנִּי עֲקָרָה לֹא יָלָדָה פִּצְחִי רִנָּה וְצַהֲלִי לֹא חָלָה כִּי רַבִּים בְּנֵי שׁוֹמֵמָה מִבְּנֵי בְעוּלָה אָמַר יְהוָה
- Ézs 66:7: בְּטֶרֶם תָּחִיל יָלָדָה בְּטֶרֶם יָבוֹא חֵבֶל לָהּ וְהִמְלִיטָה זָכָר

**Sefaria (tévedhet):** ψ 96:9). 2. twist, writhe: a. in pain, especially childbirth Is 26:17; 45:10 מַה־תח׳ (‖ מה־תוליד); metaph., of sea Is 23:4 (‖ ילד); Israel 26:18 (‖ הרה), 54

## Te4cc29def010 (H2022 הַר)

> **Az előző szakasz vége:** …as scene of massacre, (figurative) Isa 34:3 melting with blood; as place of battle array, height 1Sam 17:3 (twice in verse).

> **Szakasz:** as places of illicit worship Isa 65:7 (|| גְּבָעוֺת) compare Jer 3:6 & apparently 3:25 (|| id.) so הַר־גָּבֹהַּ וְנִשָּׂא Isa 57:7, הֶהָרִים הָרָמִים Deut 12:2 (|| הַגְּבָעוֺת); but Ezek 18:6, 15 read perhaps הַדָּם for הרים compare RS^K 310 & 33:25. ⟦HELY⟧ in various combinations צַד הָהָר 1Sam 23:26 (twice in verse); 2Sam 13:34 side of the mountain, צֵלַע הָהָר 16:13 id.; מֹץ הָרִים Isa 17:13 chaff of mountains; זֶרֶם הָרִים Job 24:8 mountain-shower; צֵל הֶהָרִים Judg 9:36 shadow of the mountains; מִבֵּין שְׁנֵי הָרִים וְהֶהָרִים הָרֵי נְחשֶׁת Zech 6:1; top of mountain usually ראֹשׁ הָהָר Num 14:40, 44; 1Sam 26:13; 2Kin 1:9; as place for beacon Isa 30:17 (|| גִּבְעָה), (compare הַרנִֿשְׁפֶּה 13:2 & נְשׂאֹ־נֵס הָרִים 18:3), ראֹשׁ הֶהָרִים 2:2 = Micah 4:1, ראֹשׁ הָרִים Isa 42:11 (|| סֶלַע as dwelling-place) see also Psa 72:16; רָאשֵׁי הֶהָרִים Gen 8:5; as lurking-places for ambuscade Judg 9:25, 36, places for altars Ezek 6:13 (|| גִּבְעָה רָמָה), for sacrifice Hosea 4:13 (|| הַגְּבָעוֺת); ראֹשׁ הָהָר Josh 15:8 = mountain-ridge, compare 15:9; Judg 16:3; תּוֺעֲפוֺת הָרִים Psa 95:4; foundations of mountains מוֺסְדֵי הָרִים Deut 32:22; Psa 18:8 (|| מוֺסְדוֺת הַשָּׁמַיִם 2Sam 22:8); compare לְקִצְבֵי הָרִים יָרַדְתִּי Jonah 2:7.

> **A következő szakasz eleje:** noun in figure uses: תָּדוּשׁ הָרִים וְתָדֹק וּגְבָעוֺת כַּמֹּץ תָּשִׂים Isa 41:15 figurative of Israel's overcoming its foes; יִתְנַגְּפוּ רַגְלֵיכֶם עַל־הָרֵי נָ֑שֶׁף Jer 13:16 of encountering hopeless…

- A: `masculine`
- B: `m.`

**Versek (TAHOT):**

- Ez 33:25: לָכֵן אֱמֹר אֲלֵיהֶם כֹּה אָמַר אֲדֹנָי יְהֹוִה עַל הַדָּם תֹּאכֵלוּ וְעֵינֵכֶם תִּשְׂאוּ אֶל גִּלּוּלֵיכֶם וְדָם תִּשְׁפֹּכוּ וְהָאָרֶץ תִּירָשׁוּ
- 1Sám 23:26: וַיֵּלֶךְ שָׁאוּל מִצַּד הָהָר מִזֶּה וְדָוִד וַאֲנָשָׁיו מִצַּד הָהָר מִזֶּה וַיְהִי דָוִד נֶחְפָּז לָלֶכֶת מִפְּנֵי שָׁאוּל וְשָׁאוּל וַאֲנָשָׁיו עֹטְרִים אֶל דָּוִד וְאֶל אֲנָשָׁיו לְתָפְשָׂם
- Ez 18:6: אֶל הֶהָרִים לֹא אָכָל וְעֵינָיו לֹא נָשָׂא אֶל גִּלּוּלֵי בֵּית יִשְׂרָאֵל וְאֶת אֵשֶׁת רֵעֵהוּ לֹא טִמֵּא וְאֶל אִשָּׁה נִדָּה לֹא יִקְרָב
- 2Sám 13:34: וַיִּבְרַח אַבְשָׁלוֹם וַיִּשָּׂא הַנַּעַר הַצֹּפֶה אֶת עֵינָיו וַיַּרְא וְהִנֵּה עַם רַב הֹלְכִים מִדֶּרֶךְ אַחֲרָיו בַּמּוֹרָד וַיָּבֹא הַצֹּפֶה וַיַּגֵּד לַמֶּלֶךְ וַיֹּאמַר אֲנָשִׁים רָאִיתִי יֹרְדִים מִדֶּרֶךְ חֹרֹנַיִם מִצַּד הָהָר
- 5Móz 12:2: אַבֵּד תְּאַבְּדוּ ןאֶת כָּל הַמְּקֹמוֹת אֲשֶׁר עָבְדוּ שָׁם הַגּוֹיִם אֲשֶׁר אַתֶּם יֹרְשִׁים אֹתָם אֶת אֱלֹהֵיהֶם עַל הֶהָרִים הָרָמִים וְעַל הַגְּבָעוֹת וְתַחַת כָּל עֵץ רַעֲנָן
- 2Sám 16:13: וַיֵּלֶךְ דָּוִד וַאֲנָשָׁיו בַּדָּרֶךְ וְשִׁמְעִי הֹלֵךְ בְּצֵלַע הָהָר לְעֻמָּתוֹ הָלוֹךְ וַיְקַלֵּל וַיְסַקֵּל בָּאֲבָנִים לְעֻמָּתוֹ וְעִפַּר בֶּעָפָר

**Sefaria (tévedhet):** הַגְּבָעוֹת); but Ez 18:6, 15 read perhaps הַדָּם for הרים cf. RSK 310 & 33:25. m. in various combinations צַד הָהָר 1 S 23:26(×2) 2 S 13:34 side of

## Tf7bcbf96bbcd (H3637 כָּלַם)

> **Az előző szakasz vége:** …נוּ Psa 44:10; 2masculine plural suffix תַּכְלִימוּנִי Job 19:3, ־מוּהָ Ruth 2:15; Infinitive construct הַכְלִים Jer 6:15; Prov 25:8; Participle מַכְלִים Judg 18:7 (but see below), מַכְלִם Job 11:3; —

> **Szakasz:** put to shame = insult, humiliate, with accusative 1Sam 20:34; 25:7 (compare Hoph`al 25:15) Ruth 2:15; Job 19:3; humiliate by rebuke 11:3; humiliate by defeat Prov 25:8; Psa 44:10; cause shame to Prov 28:7; — Judg 18:7 is corrupt (see Be VB GFM; Be proposes מַחְסוֺר כל־דבר there was no lack of anything, for ⟦HELY⟧ ᵑ0; GFM conjectures מְכַלֵּא מִדָּבָר there is no one to restrain (us) from anything in the land).

> **A következő szakasz eleje:** 2 exhibit shame Jer 6:15 (|| בוֺשׁ).…

- A: `ד ׳מַכְלִים`
- B: `מַכְלִים ד׳`

**Versek (TAHOT):**

- Bír 18:7: וַיֵּלְכוּ חֲמֵשֶׁת הָאֲנָשִׁים וַיָּבֹאוּ לָיְשָׁ הוַיִּרְאוּ אֶת הָעָם אֲשֶׁר בְּקִרְבָּהּ יוֹשֶׁבֶת לָבֶטַח כְּמִשְׁפַּט צִדֹנִים שֹׁקֵט וּבֹטֵחַ וְאֵין מַכְלִים דָּבָר בָּאָרֶץ יוֹרֵשׁ עֶצֶר וּרְחֹקִים הֵמָּה מִצִּדֹנִים וְדָבָר אֵין לָהֶם עִם אָדָם
- Péld 28:7: נוֹצֵר תּוֹרָה בֵּן מֵבִין וְרֹעֶה זוֹלְלִים יַכְלִים אָבִיו

**Sefaria (tévedhet):** see Be VB GFM; Be proposes מַחְסוֹר כל־דבר there was no lack of anything, for MT מַכְלִים ד׳; GFM conjectures מְכַלֵּא מִדָּבָר there is no one to restrain (us) from anything in

## Tc48c85577138 (H0834 אֲשֶׁר)

> **Az előző szakasz vége:** …conjunction (compare אֲשֶׁר 8); —

> **Szakasz:** that, after רָאָה Eccl 2:13; 3:18, יָרַע 1:17; 2:14; 9:5; Job 19:19 (?), דִּבֶּר Eccl 2:15, אָמַר 8:14, אוֺת עָשָׂה Judg 6:17; as subject of sentence, Eccl 3:13; 5:15; also in the phrases, (a) what is ... that ? Song 5:9 (usually כִּי; see מָךְ 1d b), מֶה הָיָה שֶּׁ how comes it that ... ? Eccl 7:10; (b) Song 3:4 מֵהֶם שֶׁעָבַרְתּת כִּמְעַט hardly (was it) that (German kaum dass) I had passed, etc., Eccl 7:14 יִמְצָא שֶׁלּאֹ דִּדבְרַת עַל to the intent that ..., 5:15 כָּל־עֻמַּת שֶׁבֶּא exactly as ..., 12:9 ⟦HELY⟧ besides that, שֶּׁ עַד (ּ עַד Judg 5:7) until that Psa 123:2; Song 2:7, 17 + (see III. עַד II 1 a a and b; compare Late Hebrew Yoma 5:1), while 1:12 (ib. 2d); עָשָׂהשֶּׁ to make or cause that ..., Eccl 3:14 (compare Ezek 36:27).

> **A következő szakasz eleje:** b. involving a reason (compare אֲשֶׁר 8c), because, since, Song 1:6 (twice in verse); 5:2; Eccl 2:18 b. Hence שֵׁלָּמָה Song 1:7 since why ? = lest (see מָה 4d b).…

- A: `שֶׁ תֵר`
- B: `יֹתֵר שֶׁ`

**Versek (TAHOT):**

- Préd 12:11: וְיֹתֵר שֶׁהָיָה קֹהֶלֶת חָכָם עוֹד לִמַּד דַּעַת אֶת הָעָם וְאִזֵּן וְחִקֵּר תִּקֵּן מְשָׁלִים הַרְבֵּה
- Bír 5:7: חָדְלוּ פְרָזוֹן בְּיִשְׂרָאֵל חָדֵלּוּ עַד שַׁקַּמְתִּי דְּבוֹרָה שַׁקַּמְתִּי אֵם בְּיִשְׂרָאֵל
- Préd 5:16: וְגַם זֹה רָעָה חוֹלָה כָּל עֻמַּת שֶׁבָּא כֵּן יֵלֵךְ וּמַה יִּתְרוֹן לוֹ שֶׁיַּעֲמֹל לָרוּחַ
- Zsolt 123:2: הִנֵּה כְעֵינֵי עֲבָדִים אֶל יַד אֲדוֹנֵיהֶם כְּעֵינֵי שִׁפְחָה אֶל יַד גְּבִרְתָּהּ כֵּן עֵינֵינוּ אֶל יְהוָה אֱלֹהֵינוּ עַד שֶׁיְּחָנֵּנוּ
- Én 2:7: הִשְׁבַּעְתִּי אֶתְכֶם בְּנוֹת יְרוּשָׁלִַם בִּצְבָאוֹת אוֹ בְּאַיְלוֹת הַשָּׂדֶה אִם תָּעִירוּ וְאִם תְּעוֹרְרוּ אֶת הָאַהֲבָה עַד שֶׁתֶּחְפָּץ
- Préd 7:14: בְּיוֹם טוֹבָה הֱיֵה בְטוֹב וּבְיוֹם רָעָה רְאֵה גַּם אֶת זֶה לְעֻמַּת זֶה עָשָׂה הָאֱלֹהִים עַל דִּבְרַת שֶׁלֹּא יִמְצָא הָאָדָם אַחֲרָיו מְאוּמָה

**Sefaria (tévedhet):** nincs

## Td767e174ac5e (H4615 מַעֲמַקִּים)

> **Az előző szakasz vége:** …מַעֲמַקִּים noun masculine plural depths; — absolute מ׳ Psa 130:1 (figurative); construct literal מַעֲמַקֵּי־יָם Isa 51:10; figurative מ׳ מַיִם Ezek 27:34 (fall of Tyre), Psa 69:3; 69:15 (distress).

> **Szakasz:** I. עמר (√ of following; meaning dubious, perhaps related to Arabic […] be abundant (of water), surpass, overtop; Late Hebrew ⟦HELY⟧ Biblical Hebrew; עֲמִירָא עָוּמְרָא, ᵑ7 = Biblical Hebrew I. עֹמֶר).

- A: `עוֺמֶר, עָמִיר =`
- B: `עָמִיר עוֺמֶר, =`

**Versek (TAHOT):**

- Zsolt 130:1: מִמַּעֲמַקִּים קְרָאתִיךָ יְהוָה שִׁיר הַמַּעֲלוֹת
- Ézs 51:10: הֲלוֹא אַתְּ הִיא הַמַּחֲרֶבֶת יָם מֵי תְּהוֹם רַבָּה הַשָּׂמָה מַעֲמַקֵּי יָם דֶּרֶךְ לַעֲבֹר גְּאוּלִים
- Ez 27:34: עֵת נִשְׁבֶּרֶת מִיַּמִּים בְּמַעֲמַקֵּי מָיִם מַעֲרָבֵךְ וְכָל קְהָלֵךְ בְּתוֹכֵךְ נָפָלוּ
- Zsolt 69:3: טָבַעְתִּי בִּיוֵן מְצוּלָה וְאֵין מָעֳמָד בָּאתִי בְמַעֲמַקֵּי מַיִם וְשִׁבֹּלֶת שְׁטָפָתְנִי
- Zsolt 69:15: הַצִּילֵנִי מִטִּיט וְאַל אֶטְבָּעָה אִנָּצְלָה מִשֹּׂנְאַי וּמִמַּעֲמַקֵּי מָיִם

**Sefaria (tévedhet):** nincs

## Tfede79f83c82 (H8355 שְׁתָה)

> **Az előző szakasz vége:** …H8355. shethah

> **Szakasz:** [שְׁתָה] verb drink ⟦HELY⟧ Syriac […]; see Biblical Hebrew I. שָׁתָה); —

> **A következő szakasz eleje:** Pe`al Perfect3masculine plural אִשְׁתִּיו (K^§ 11, 4, a))Dan 5:3-4, Imperfect3masculine plural יִשְׁתּוֺן 5:2; Participle active שָׁתֵה 5:1, plural שָׁתַ֫יִן; — drink, accusative wine 5:1, 4, + ב of vesse…

- A: `(ᵑ7 שְׁתָא, אִשְׁתִּי,`
- B: `(אִשְׁתִּי שְׁתָא, ᵑ7,`

**Versek (TAHOT):**

- Dán 5:1: בֵּלְשַׁאצַּר מַלְכָּ אעֲבַד לְחֶם רַב לְרַבְרְבָנוֹהִי אֲלַף וְלָקֳבֵל אַלְפָּ אחַמְרָ אשָׁתֵה
- Dán 5:2: בֵּלְשַׁאצַּר אֲמַר בִּטְעֵם חַמְרָ אלְהַיְתָיָה לְמָאנֵי דַּהֲבָ אוְכַסְפָּ אדִּי הַנְפֵּק נְבוּכַדְנֶצַּר אֲבוּהִי מִן הֵיכְלָ אדִּי בִירוּשְׁלֶם וְיִשְׁתּוֹן בְּהוֹן מַלְכָּ אוְרַבְרְבָנוֹהִי שֵׁגְלָתֵהּ וּלְחֵנָתֵהּ
- Dán 5:3: בֵּאדַיִן הַיְתִיו מָאנֵי דַהֲבָ אדִּי הַנְפִּקוּ מִן הֵיכְלָ אדִּי בֵית אֱלָהָ אדִּי בִירוּשְׁלֶם וְאִשְׁתִּיו בְּהוֹן מַלְכָּ אוְרַבְרְבָנוֹהִי שֵׁגְלָתֵהּ וּלְחֵנָתֵהּ
- Dán 5:4: אִשְׁתִּיו חַמְרָ אוְשַׁבַּחוּ לֵאלָהֵי דַּהֲבָ אוְכַסְפָּ אנְחָשָׁ אפַרְזְלָ אאָעָ אוְאַבְנָ א
- Dán 5:23: וְעַל מָרֵא שְׁמַיָּ אהִתְרוֹמַמְתָּ וּלְמָאנַיָּ אדִי בַיְתֵהּ הַיְתִיו קָדָמָךְ וְאַנְתְּ וְרַבְרְבָנָךְ שֵׁגְלָתָךְ וּלְחֵנָתָךְ חַמְרָ אשָׁתַיִן בְּהוֹן וְלֵאלָהֵי כַסְפָּ אוְדַהֲבָ אנְחָשָׁ אפַרְזְלָ אאָעָ אוְאַבְנָ אדִּי לָא חָזַיִן וְלָא שָׁמְעִין וְלָא יָדְעִין שַׁבַּחְתָּ וְלֵאלָהָ אדִּי נִשְׁמְתָךְ בִּידֵהּ וְכָל אֹרְחָתָךְ לֵהּ לָא הַדַּרְתָּ

**Sefaria (tévedhet):** שְׁתָה vb. drink (𝔗 שְׁתָא, אִשְׁתִּי, Syriac ܐܶܫܬܻܝ; v. BH ׃שָׁתָה);— Pe. Pf. 3 mpl. אִשְׁתִּיו

## T706a9ae8c125 (H1157 בַּ֫עַד)

> **Az előző szakasz vége:** …ithout a verb Jonah 2:7 the earth, בְּרִיחֶיהָ בַעֲדִי her bars were upon me (or about me) for ever, Psa 139:11 night shall be the light about me, 3:4 thou מָגֵּן בַּעֲדִי art a shield about me. Hence

> **Szakasz:** after a verb of protecting, Zech 12:8 in that day ⟦HELY⟧ will י׳ give protection about, etc.

> **A következő szakasz eleje:** 2 metaph. on behalf of (ὑπέρ); very frequently after הִתְפַּלֵּל Gen 20:7; Num 21:7; 1Sam 7:5; Psa 72:15 +; also with other verbs of entreating Exod 8:24; 1Sam 7:9, or consulting (דָּרַשׁ) Isa 8:19; 2K…

- A: `יָגֵן י׳ בְּעַד יושׁב ירושׁלם`
- B: `ירושׁלם ׳יָגֵןי יושׁב בְּעַד`

**Versek (TAHOT):**

- Zak 12:8: בַּיּוֹם הַהוּא יָגֵן יְהוָה בְּעַד יוֹשֵׁב יְרוּשָׁלִַם וְהָיָה הַנִּכְשָׁל בָּהֶם בַּיּוֹם הַהוּא כְּדָוִיד וּבֵית דָּוִיד כֵּאלֹהִים כְּמַלְאַךְ יְהוָה לִפְנֵיהֶם

**Sefaria (tévedhet):** shield about me. Hence c. after a vb. of protecting, †Zc 12:8 in that day יָגֵן י׳ בְּעַד יושׁב ירושׁלם will י׳ give protection about, etc. 2. metaph. on behalf of (ὑπέρ); very freq

## T02ea6a4e3ad5 (H7172 קַרְקַע)

> **Az előző szakasz vége:** …H7172. qarqa

> **Szakasz:** I. קַרְקַע noun [masculine] floor (probably reduplication from a √ קרר, or קור; Late Hebrew id., ground, so קַרְקָעִיתָא קַרְקְעָא, ᵑ7; apparently = Assyrian ⟦HELY⟧ ground, earth, Arabic قَرْقَرٌ terra aequabilis mollisque; compare Kö^ii. 1, 91); — absolute ק׳ 1Kin 6:16; 7:7a, קָ֑ע- 7:7b (see below); construct קַרְקַע Num 5:17 +; — floor of temple 1Kin 6:15 (twice in verse); 6:16, 30; 7:7a; 7:7b read probably הַקּוֺרוֺת rafters (compare 6:15 and קוֺרָה) ᵑ9 ᵑ6 Th Sta Kmp^Kau Benz; (earth)- floor of tabernacle Num 5:17; קַרְקַע הַיָּם Amos 9:3 the floor, bottom of the sea.

- A: `ḳaḳḳaru,`
- B: `‡a‡‡aru,`

**Versek (TAHOT):**

- 1Kir 6:16: וַיִּבֶן אֶת עֶשְׂרִים אַמָּה מִיַּרְכְּתֵי הַבַּיִת בְּצַלְעוֹת אֲרָזִים מִן הַקַּרְקַע עַד הַקִּירוֹת וַיִּבֶן לוֹ מִבַּיִת לִדְבִיר לְקֹדֶשׁ הַקֳּדָשִׁים
- 1Kir 7:7: וְאוּלָם הַכִּסֵּא אֲשֶׁר יִשְׁפָּט שָׁם אֻלָם הַמִּשְׁפָּט עָשָׂה וְסָפוּן בָּאֶרֶז מֵהַקַּרְקַע עַד הַקַּרְקָע

**Sefaria (tévedhet):** redupl. from a √ קרר, or קור; NH id., ground, so 𝔗 קַרְקְעָא, קַרְקָעִימָא; appar. = Assyrian ḳaḳḳaru, ground, earth, Arabic قَرْقَرٌ terra aequabilis mollisque; cf. Köii 1, 91

## Tc210ee727e46 (H4480 מִן־)

> **Az előző szakasz vége:** …Out of, Greek ἐκ, Latin ex: thus

> **Szakasz:** מִמִּצְרַיִם out of Egypt: so (a) with verbs of proceeding, removing, expelling, etc., as יָצָא הוֺצִיא, (see יָצָא), שִׁלַּח Gen 3:23, לָקַח 34:26, גָנַב 40:15, הִכְרִית Exod 8:5; Psa 101:8, גֵּרֵשׁ Judg 11:7, etc.; to draw out of water, a pit, etc. Exod 2:10; Psa 40:3; to cast out of the hand Judg 15:17; to rescue out of the mouth Amos 3:12; to drink מִכּוֺס 2Sam 12:3; Deut 30:3 מִן־הָעַמִּים וְקִבֶּצְךָ, Ezek 11:17; 36:24 +: pregnantly with חָרֵד Hosea 10:10-11, רגז Micah 7:17 to tremble (and come) out of, חרג Psa 18:46 (|| 2Sam 22:46 חגר), Psa 74:11; Isa 38:17 חָשַׁק (ni חָשַׂךְ leg.), Ezek 28:16 חִלֵּל, Ezra 2:62; compare ⟦HELY⟧ Deut 31:21, מִלֵּב Psa 31:13. In this application, often made more definite by the use of ֗֗֗ מִקֶּרֶב , ֗֗֗ מִתּוֺךְ out of the midst of. (b) of the place out of which one looks, speaks, exerts power, etc., Gen 4:10; Num 24:19 (Psa 110:1), Deut 4:35 אתֿ השׁמיעך מןהֿשׁמים קלו, Amos 1:2 י׳ מציון ישׁאג, Psa 14:2; 20:3 send thee help מִקֹּדֶשׁ, 14:7 יַעֲנֵהוּ מִשְּׁמֵי קָדְשׁוֺ, 42:7; Psalm 68:36; 85:12; 109:10 מחרבזתיהם ודרשׁו seek (their bread) out of their desolate homes (but Ew De as

> **A következő szakasz eleje:** 1b far from; ᵐ5 Gr Che יְגָֹֽרְשׁוּ let them be driven from), Psa 128:5; 130:1; Job 27:23; Isa 29:18 to see out of darkness, Song 2:9 to look out מִן־הַחַלֹּנוֺת from the windows (usually בעד), 5:4 he …

- A: `מִפֶּה נִשְׁכַּח`
- B: `נִשְׁכַּח מִפֶּה`

**Versek (TAHOT):**

- 5Móz 31:21: וְהָיָה כִּי תִמְצֶאןָ אֹתוֹ רָעוֹת רַבּוֹת וְצָרוֹת וְעָנְתָה הַשִּׁירָה הַזֹּאת לְפָנָיו לְעֵד כִּי לֹא תִשָּׁכַח מִפִּי זַרְעוֹ כִּי יָדַעְתִּי אֶת יִצְרוֹ אֲשֶׁר הוּא עֹשֶׂה הַיּוֹם בְּטֶרֶם אֲבִיאֶנּוּ אֶל הָאָרֶץ אֲשֶׁר נִשְׁבָּעְתִּי
- Ezsd 2:62: אֵלֶּה בִּקְשׁוּ כְתָבָם הַמִּתְיַחְשִׂים וְלֹא נִמְצָאוּ וַיְגֹאֲלוּ מִן הַכְּהֻנָּה
- Zsolt 31:13: נִשְׁכַּחְתִּי כְּמֵת מִלֵּב הָיִיתִי כִּכְלִי אֹבֵד
- Ez 28:16: בְּרֹב רְכֻלָּתְךָ מָלוּ תוֹכְךָ חָמָס וַתֶּחֱטָא וָאֶחַלֶּלְךָ מֵהַר אֱלֹהִים וָאַבֶּדְךָ כְּרוּב הַסֹּכֵךְ מִתּוֹךְ אַבְנֵי אֵשׁ
- Ézs 38:17: הִנֵּה לְשָׁלוֹם מַר לִי מָר וְאַתָּה חָשַׁקְתָּ נַפְשִׁי מִשַּׁחַת בְּלִי כִּי הִשְׁלַכְתָּ אַחֲרֵי גֵוְךָ כָּל חֲטָאָי
- Zsolt 74:11: לָמָּה תָשִׁיב יָדְךָ וִימִינֶךָ מִקֶּרֶב חֵיקְךָ כַלֵּה

**Sefaria (tévedhet):** nincs

## T3f31c53cc138 (H8175 שָׂעַר)

> **Az előző szakasz vége:** …H8175. sa

> **Szakasz:** ⟦HELY⟧ verb denominative bristle, with horror; —

> **A következő szakasz eleje:** Qal Perfect3plural שָֽׂעֲרוּ שַׂעַר Ezek 27:35 (|| רָֽעֲמוּ עַל, שָׁמַם); Imperfect3masculine plural יִשְׂעֲרוּ עָלֶיךָ שַׂעַר 32:10 (|| שָׁמַם Hiph`il); Imperative masculine plural שַׂעֲרוּ Jer 2:12 (|| עַ…

- A: `'ar [שָׂעַר]`
- B: `[שָׂעַר]`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** שָׂעַר vb.denom. bristle, with horror;— Qal Pf. 3 pl. שָֽׂעֲרוּ שַׂעַר Ez 27:35 (‖ שָׁמַם עַל

## T421e2143a6c0 (H0834 אֲשֶׁר)

> **Az előző szakasz vége:** …ָּנוּ who of those that are ours ? (but Klo Kmp^Kau Benz מְגַלֵּנוּ who betrays us ? compare ᵐ5); Eccl 5:4 than that (compare מֵאֲשֶׁר 3:22), + 2:24 (read מִשֶּׁיּאֹכַל with Ew De, etc.; compare 3:22).

> **Szakasz:** שֶׁל, like אֲשֶׁרלְ (אֲשֶׁר 7b), a mark of the Genitive: thrice, adding slight emphasis to the suffix, Song 1:6 = 8:12 כַּרְמִי שֶׁלִּי my vineyard (literally my vineyard, which is mine), 3:7 מִטָּתוֺ שֶׁלִּשְׁלֹמֹה (so often in Late Hebrew, but without any special emphasis, as Aboth 1:12 שׁלאֿהרן מתלמידיווּ הֲוֵי be of Aaron's disciples, 2:1 שֶׁלמִֿצְוֺת שְׂכָרָן, 2:2; 3:2 שׁלמֿלכות בשׁלומהּ מתפלל הֲוֵי; compare in Syriac, as Luke 6:42 my words, Nö^§ 225). And with בְּשֶׁל בְּ, literally through that which belongs to or concerns, pleonastic for on account of (a late, unidiomatic translation of Aramaic ⟦HELY⟧ from דִּי בְּ,, and לְ, as in Onk Gen 12:13 בדילי on my account, 30:27; 39:5 מָא בְּדִיל יוֺסֵף, בְּדִיל on account of what ? Judg 8:1; 2Sam 9:1; 1Kin 11:12, 39, etc.), Jonah 1:7 בְּשֶׁלְּמִי on account of whom ? (|| 1:8 בַּאֲשֶׁר לְמִי; probably a gloss), 1:12 בְּשֶׁלִּי an account of me (בְּדִילִי מַן, בְּדִיל ᵑ7); Eccl 8:17 בְּשֶׁל אֲשֶׁר יַעֲמֹל הָאָדָם לְבַקֵּשׁ on account of (the fact) that (= seeing that) man labours, etc. (unidiomatic translation of Aramaic בְּדִיל דְּ because that, as Gen 6:3 בִּסְרָא דְּאִינוּן בְּדִיל, 39:9 אִיתְּתֵיהּ דְּאַתְּ בְּרִיל [for Hebrew בַּאֲשֶׁר אַתְּ אִשְׁתּוֺ]; Palmyrene די בדיל Ldzb^233, — in Tariff 1:4 (Cooke^N. Semitic Inscr. 320) = ἐπειδή).

> **A következő szakasz eleje:** [שֹׁא] see [ שׁוֺא].…

- A: `בְּרִיל,`
- B: `בְּדִיל,`

**Versek (TAHOT):**

- 1Móz 12:13: אִמְרִי נָא אֲחֹתִי אָתְּ לְמַעַן יִיטַב לִי בַעֲבוּרֵךְ וְחָיְתָה נַפְשִׁי בִּגְלָלֵךְ
- 1Móz 30:27: וַיֹּאמֶר אֵלָיו לָבָן אִם נָא מָצָאתִי חֵן בְּעֵינֶיךָ נִחַשְׁתִּי וַיְבָרֲכֵנִי יְהוָה בִּגְלָלֶךָ
- 1Móz 39:5: וַיְהִי מֵאָז הִפְקִיד אֹתוֹ בְּבֵיתוֹ וְעַל כָּל אֲשֶׁר יֶשׁ לוֹ וַיְבָרֶךְ יְהוָה אֶת בֵּית הַמִּצְרִי בִּגְלַל יוֹסֵף וַיְהִי בִּרְכַּת יְהוָה בְּכָל אֲשֶׁר יֶשׁ לוֹ בַּבַּיִת וּבַשָּׂדֶה

**Sefaria (tévedhet):** nincs

## T43d2ab14579b (H5098 נָהַם)

> **Az előző szakasz vége:** …Participle נֹהֵם Prov 28:15; —

> **Szakasz:** growl, of a lion (namely while it is devouring its prey: opposed to ⟦HELY⟧ of roar with which it springs upon it RS^Proph. 243) Prov 28:15, of Assyr. (under figure of lion) Isa 5:29; followed by עַל (over), 5:30.

> **A következő szakasz eleje:** 2 groan, of sufferer Prov 5:11; Ezek 24:23.…

- A: `שׁאנ,`
- B: `שׁאג,`

**Versek (TAHOT):**

- Péld 28:15: אֲרִי נֹהֵם וְדֹב שׁוֹקֵק מֹשֵׁל רָשָׁע עַל עַם דָּל
- Ézs 5:29: שְׁאָגָה לוֹ כַּלָּבִיא יִשְׁאַג כַּכְּפִירִים וְיִנְהֹם וְיֹאחֵז טֶרֶף וְיַפְלִיט וְאֵין מַצִּיל

**Sefaria (tévedhet):** 15;— 1. growl, of a lion (viz. while it is devouring its prey: opp. שׁאג, of roar with which it springs upon it RSProph. 243) Pr 28:15, of Assyrian

## T7e72a9b72dbe (H6419 פָּלַל)

> **Az előző szakasz vége:** …Generally pray, with אֶל, unto idol Isa 44:17; 45:20; unto Israel 45:14; בוֺא אל־מקדשׁ להתפ׳ 16:12.

> **Szakasz:** pray (to י׳), absolute 1Kin 8:33; 2Kin 6:17; Ezra 10:1; Dan 9:20; 2Chr 6:24; 7:1, 14, with אֶל־י׳ 1Sam 1:26; 8:6; 2Kin 4:33; 6:18; 20:2 = Isa 38:2 2Chr 32:24, + 10 t.; ⟦HELY⟧ אֶל־י׳ תפלה 2Sam 7:27; 1Kin 8:54; על יהוה 1Sam 1:10 (readאֶל); לִפְנֵי 1:12; 1Kin 8:28 + 5t.; with לְ Dan 9:4; with אֶל of thing prayed for 1Sam 1:27; with אֶל against 2Kin 19:20 = Isa 37:21(read עַל); עַל־זֹאת because of this2Chr 32:20; Psa 32:6; with אֶל location: אֶל־הַמָּקוֺם 1Kin 8:29-30, 35 2Chr 6:20-21, 26; אֶל־הַבַּית 1Kin 8:42 2Chr 6:32; with accusative דֶּרֶךְ הָעִיר 1Kin 8:44 2Chr 6:34; דֶּרֶךְ אַרְצָם 1Kin 8:48 2Chr 6:38.

> **A következő szakasz eleje:** 4 of poetical, liturgical prayer, absolute 1Sam 2:1, with אֶל Jonah 2:2.…

- A: `הִתְפ׳`
- B: `׳הִתְפ`

**Versek (TAHOT):**

- 2Krón 32:24: בַּיָּמִים הָהֵם חָלָה יְחִזְקִיָּהוּ עַד לָמוּת וַיִּתְפַּלֵּל אֶל יְהוָה וַיֹּאמֶר לוֹ וּמוֹפֵת נָתַן לוֹ
- 2Sám 7:27: כִּי אַתָּה יְהוָה צְבָאוֹת אֱלֹהֵי יִשְׂרָאֵל גָּלִיתָה אֶת אֹזֶן עַבְדְּךָ לֵאמֹר בַּיִת אֶבְנֶה לָּךְ עַל כֵּן מָצָא עַבְדְּךָ אֶת לִבּוֹ לְהִתְפַּלֵּל אֵלֶיךָ אֶת הַתְּפִלָּה הַזֹּאת
- Ézs 38:2: וַיַּסֵּב חִזְקִיָּהוּ פָּנָיו אֶל הַקִּיר וַיִּתְפַּלֵּל אֶל יְהוָה
- 1Kir 8:54: וַיְהִי כְּכַלּוֹת שְׁלֹמֹה לְהִתְפַּלֵּל אֶל יְהוָה אֵת כָּל הַתְּפִלָּה וְהַתְּחִנָּה הַזֹּאת קָם מִלִּפְנֵי מִזְבַּח יְהוָה מִכְּרֹעַ עַל בִּרְכָּיו וְכַפָּיו פְּרֻשׂוֹת הַשָּׁמָיִם
- 2Kir 20:2: וַיַּסֵּב אֶת פָּנָיו אֶל הַקִּיר וַיִּתְפַּלֵּל אֶל יְהוָה לֵאמֹר
- 2Kir 6:18: וַיֵּרְדוּ אֵלָיו וַיִּתְפַּלֵּל אֱלִישָׁע אֶל יְהוָה וַיֹּאמַר הַךְ נָא אֶת הַגּוֹי הַזֶּה בַּסַּנְוֵרִים וַיַּכֵּם בַּסַּנְוֵרִים כִּדְבַר אֱלִישָׁע

**Sefaria (tévedhet):** K 4:33; 6:18; 20:2 = Is 38:2 = 2 Ch 32:24, + 10 times; הִתְפ׳ תפלה אֶל־י׳ 2 S 7:27;s 1 K 8:54; על יהוה

## Ta93259c57880 (H8349 שָׁשָׁק)

> **Az előző szakasz vége:** …H8349. Shashaq

> **Szakasz:** שָׁשָׁק (Baer Gi; van d. H. ⟦HELY⟧

> **A következő szakasz eleje:** proper name, masculine in Benjamin, 1Chr 8:14, 25; Σωκηλ, Σωιηκ, A Σωσηκ, ᵐ5^L Σισαχ (according to Simon. (Thes) = שַׁקְשַׁק one longed for (√ שׁקק)).…

- A: `שָׁשָׁ֑ק שָׁשַׁק,)`
- B: `שָׁשַׁק, שָׁשָׁ֑ק)`

**Versek (TAHOT):**

- 1Krón 8:14: וְאַחְיוֹ שָׁשָׁק וִירֵמוֹת
- 1Krón 8:25: וְיִפְדְיָה וּפְנוּאֵל בְּנֵי שָׁשָׁק

**Sefaria (tévedhet):** שָׁשָׁק (Baer Gi; van d. H. שָׁשַׁק, שָׁשָׁ֑ק) n.pr.m. in Benjamin, 1 Ch 8:14, 25; Σωκηλ, Σωιηκ, A

## T3d4eed6b23d8 (H5162 נָחַם)

> **Az előző szakasz vége:** …8:6; 18:10; על־הרעה for ill done to others Exod 32:12, 14 (J), Jer 18:8; Joel 2:13; Jonah 3:10; 4:2; אל־הרעה 2Sam 24:16 = 1Chr 21:15 (על), Jer 26:8, 13, 19; 42:10; כְּי Gen 6:6-7, (J), 1Sam 15:11, 35.

> **Szakasz:** comfort oneself, be comforted: absolute Gen 38:12 (J) Psa 77:3; Ezek 31:16; with עַל 2Sam 13:39; Jer 31:15; ⟦HELY⟧ concerning the evil Ezek 14:22; 32:31; אחרי Gen 24:67 (J).

> **A következő szakasz eleje:** 4 comfort oneself, ease oneself, by taking vengeance with מן Isa 1:24; על 57:6.…

- A: `הרעה על,`
- B: `על הרעה,`

**Versek (TAHOT):**

- Jer 31:15: כֹּה אָמַר יְהוָה קוֹל בְּרָמָה נִשְׁמָע נְהִי בְּכִי תַמְרוּרִים רָחֵל מְבַכָּה עַל בָּנֶיהָ מֵאֲנָה לְהִנָּחֵם עַל בָּנֶיהָ כִּי אֵינֶנּוּ
- 2Sám 13:39: וַתְּכַל דָּוִד הַמֶּלֶךְ לָצֵאת אֶל אַבְשָׁלוֹם כִּי נִחַם עַל אַמְנוֹן כִּי מֵת
- Ez 14:22: וְהִנֵּה נוֹתְרָה בָּהּ פְּלֵטָה הַמּוּצָאִים בָּנִים וּבָנוֹת הִנָּם יוֹצְאִים אֲלֵיכֶם וּרְאִיתֶם אֶת דַּרְכָּם וְאֶת עֲלִילוֹתָם וְנִחַמְתֶּם עַל הָרָעָה אֲשֶׁר הֵבֵאתִי עַל יְרוּשָׁלִַם אֵת כָּל אֲשֶׁר הֵבֵאתִי עָלֶיהָ
- Ez 32:31: אוֹתָם יִרְאֶה פַרְעֹה וְנִחַם עַל כָּל הֲמוֹנוֹ חַלְלֵי חֶרֶב פַּרְעֹה וְכָל חֵילוֹ נְאֻם אֲדֹנָי יְהוִה
- Ez 31:16: מִקּוֹל מַפַּלְתּוֹ הִרְעַשְׁתִּי גוֹיִם בְּהוֹרִדִי אֹתוֹ שְׁאוֹלָ האֶת יוֹרְדֵי בוֹר וַיִּנָּחֲמוּ בְּאֶרֶץ תַּחְתִּית כָּל עֲצֵי עֵדֶן מִבְחַר וְטוֹב לְבָנוֹן כָּל שֹׁתֵי מָיִם
- 1Móz 24:67: וַיְבִאֶהָ יִצְחָק הָאֹהֱלָ השָׂרָה אִמּוֹ וַיִּקַּח אֶת רִבְקָה וַתְּהִי לוֹ לְאִשָּׁה וַיֶּאֱהָבֶהָ וַיִּנָּחֵם יִצְחָק אַחֲרֵי אִמּוֹ

**Sefaria (tévedhet):** nincs

## T3bdc30b2a1fb (H7993 שָׁלַךְ)

> **Az előző szakasz vége:** …3, I. חֶבֶל 2); מַשׁ׳ בַּיְאוֺר חַכָּה Isa 19:8 i.e. fishermen; מִנֶּגֶד נַפְשׁוֺ וַיַּשְׁלֵח Judg 9:17, see נֶגֶד 2c; מִשּׁנָּיו אַשׁ׳ טָ֑רֶף Job 29:17 out of his teeth I cast the prey.

> **Szakasz:** Perfect3masculine singular הֻשְׁלַח Dan 8:11; 2masculine singular הָשְׁלַכְתָּ Isa 14:19, etc.; Imperfect2feminine singular וַתֻּשְׁלְכִי Ezek 16:5; 3masculine plural יֻשְׁלָ֑כוּ Isa 34:3; Participle ⟦HELY⟧ 2Sam 20:21, etc.; —

> **A következő szakasz eleje:** 1 be thrown, cast, accusative of head, אֶל person + בְּעַד of wall 2Sam 20:21; carcass, ב location 1Kin 13:24-25, 28; Jer 14:16; לַחֹרֶב 36:30.…

- A: `מֻשְׁלָח`
- B: `מֻשְׁלָךְ`

**Versek (TAHOT):**

- 2Sám 20:21: לֹא כֵן הַדָּבָר כִּי אִישׁ מֵהַר אֶפְרַיִם שֶׁבַע בֶּן בִּכְרִי שְׁמוֹ נָשָׂא יָדוֹ בַּמֶּלֶךְ בְּדָוִד תְּנוּ אֹתוֹ לְבַדּוֹ וְאֵלְכָה מֵעַל הָעִיר וַתֹּאמֶר הָאִשָּׁה אֶל יוֹאָב הִנֵּה רֹאשׁוֹ מֻשְׁלָךְ אֵלֶיךָ בְּעַד הַחוֹמָה
- Ézs 34:3: וְחַלְלֵיהֶם יֻשְׁלָכוּ וּפִגְרֵיהֶם יַעֲלֶה בָאְשָׁם וְנָמַסּוּ הָרִים מִדָּמָם
- Ez 16:5: לֹא חָסָה עָלַיִךְ עַיִן לַעֲשׂוֹת לָךְ אַחַת מֵאֵלֶּה לְחֻמְלָה עָלָיִךְ וַתֻּשְׁלְכִי אֶל פְּנֵי הַשָּׂדֶה בְּגֹעַל נַפְשֵׁךְ בְּיוֹם הֻלֶּדֶת אֹתָךְ
- Ézs 14:19: וְאַתָּה הָשְׁלַכְתָּ מִקִּבְרְךָ כְּנֵצֶר נִתְעָב לְבוּשׁ הֲרֻגִים מְטֹעֲנֵי חָרֶב יוֹרְדֵי אֶל אַבְנֵי בוֹר כְּפֶגֶר מוּבָס

**Sefaria (tévedhet):** Impf. 2 fs. וַתֻּשְׁלְכִי Ez 16:5; 3 mpl. יֻשְׁלָ֑כוּ Is 34:3; Pt. מֻשְׁלָךְ 2 S 20:21, etc.;— 1. be thrown, cast, subj. head, אֶל pers. + בְּעַד

## Ta74cd8d75aff (H4592 מְעַט)

> **Az előző szakasz vége:** …Prov 5:14 (all followed by perfect); Ezek 16:47 כִּמְעַט קָט וַתַּשְׁחִתִי מֵהֶן like a little, and thou hadst done more corruptly than they; Song 3:4 כִּמְעַט שֶׁעָבַרְתִּי מֵהֶם = hardly had I passed.

> **Szakasz:** with imperfect, just, 2Sam 19:37 כמעט יעבר עבדך just would thy servant pass over; lightly, easily, quickly (compare ⟦HELY⟧ ὀλίγου), Psa 2:12 כִּי יִבְעַר כִּמְעַט אַפּוֺ, 81:15; Job 32:22.

> **A következő szakasz eleje:** c. = shortly, 2Chr 12:7.…

- A: `δι᾽`
- B: `δἰ`

**Versek (TAHOT):**

- Zsolt 2:12: נַשְּׁקוּ בַר פֶּן יֶאֱנַף וְתֹאבְדוּ דֶרֶךְ כִּי יִבְעַר כִּמְעַט אַפּוֹ אַשְׁרֵי כָּל חוֹסֵי בוֹ
- Zsolt 81:15: כִּמְעַט אוֹיְבֵיהֶם אַכְנִיעַ וְעַל צָרֵיהֶם אָשִׁיב יָדִי
- Jób 32:22: כִּי לֹא יָדַעְתִּי אֲכַנֶּה כִּמְעַט יִשָּׂאֵנִי עֹשֵׂנִי
- 2Sám 19:36: כִּמְעַט יַעֲבֹר עַבְדְּךָ אֶת הַיַּרְדֵּן אֶת הַמֶּלֶךְ וְלָמָּה יִגְמְלֵנִי הַמֶּלֶךְ הַגְּמוּלָה הַזֹּאת

**Sefaria (tévedhet):** S 19:37 כמעט יעבר עבדך just would thy servant pass over; lightly, easily, quickly (cf. διʼ ὀλίγου), ψ 2:12 כִּי יִבְעַר כִּמְעַט אַפּוֹ, 81:15 Jb 32:22. c. =shortly, 2

## Ta987cda4aae9 (H2102 זִיד)

> **Az előző szakasz vége:** …H2102. zud

> **Szakasz:** or zid ⟦HELY⟧ verb boil up, seethe, act proudly, presumptuously, rebelliously (Late Hebrew Hiph`il הזיד) as Hebrew; Aramaic of Zinjirli זד presumptuous, DHM^Sendsch. 56; Arabic […] (medial ) increase, exceed, exaggerate, e.g. in talk; also Sabean proper name, זיד () DHM^Epigr. Denkm. 44 זידאל Id^ib. 52 (on distinct. between זוד and זיד in Sabean see SabDenkm^64); perhaps also Sabean מזדודן great one, prince, e.g. Sab. Denkm.^89) —

> **A következő szakasz eleje:** Qal Perfect3feminine singular זָ֫דָה Jer 50:29; 3plural זָ֫דוּ Exod 18:11; — of Egyptians, בַּדָּבָר אֲשֶׁר זָדוּ עֲלֵיהֶם 18:11(E) in the matter as to which they acted presumptuously against them; of …

- A: `[זוּד זִיד,]`
- B: `[זִיד, זוּד]`

**Versek (TAHOT):**

- 1Móz 25:29: וַיָּזֶד יַעֲקֹב נָזִיד וַיָּבֹא עֵשָׂו מִן הַשָּׂדֶה וְהוּא עָיֵף
- 2Móz 18:11: עַתָּה יָדַעְתִּי כִּי גָדוֹל יְהוָה מִכָּל הָאֱלֹהִים כִּי בַדָּבָר אֲשֶׁר זָדוּ עֲלֵיהֶם
- 2Móz 21:14: וְכִי יָזִד אִישׁ עַל רֵעֵהוּ לְהָרְגוֹ בְעָרְמָה מֵעִם מִזְבְּחִי תִּקָּחֶנּוּ לָמוּת
- 5Móz 1:43: וָאֲדַבֵּר אֲלֵיכֶם וְלֹא שְׁמַעְתֶּם וַתַּמְרוּ אֶת פִּי יְהוָה וַתָּזִדוּ וַתַּעֲלוּ הָהָרָ ה
- 5Móz 17:13: וְכָל הָעָם יִשְׁמְעוּ וְיִרָאוּ וְלֹא יְזִידוּ ןעוֹד
- 5Móz 18:20: אַךְ הַנָּבִיא אֲשֶׁר יָזִיד לְדַבֵּר דָּבָר בִּשְׁמִי אֵת אֲשֶׁר לֹא צִוִּיתִיו לְדַבֵּר וַאֲשֶׁר יְדַבֵּר בְּשֵׁם אֱלֹהִים אֲחֵרִים וּמֵת הַנָּבִיא הַהוּא

**Sefaria (tévedhet):** זִיד vb. boil up, seethe, act proudly, presumptuously, rebelliously (NH Hiph. הזיד as Heb.; Aramaic of Zinjirli זד presumptuous

## T9cf39d66d8af (H9005 ל)

> **Az előző szakasz vége:** …as periph. for the stative with — (a) לְ אשׁר, as Exod 29:29; 39:1, 39; Lev 7:20-21, 16:6, 15 (see further examples below אשׁר

> **Szakasz:** 7); so שֶׁלִּי Song 1:6; 8:12, שֶׁלָּנוּ 2Kin 6:11. (b) without אשׁר — (a) where it is desired to keep the first noun indeterm., 1Sam 16:18 ראיתי בן לישׁי a son to or of Jesse, 22:20; Gen 41:12; Num 1:4; 7:24; 1Kin 2:39 שׁני עבדים לשׁמעי, 18:22; 2Kin 3:11; Ruth 2:1 etc.; (β) where the Genitive is a compound term, to avoid a series of nouns in the ⟦HELY⟧ Num 1:4 אבותיו לבית ראשׂ, 7:24, 30, 36 etc., 1:21 פקֻדיהם למטה ראובן 1:23; 1:25 etc., 2:9, 16 etc., Josh 21:38; 1Chr 9:23 הַשְּׁעָרִים לְבֵית י׳ 27:3 לְ הראשׁ, 2Chr 19:11; Neh 10:39 etc., occas. also besides, as 1Sam 14:16 לשׁאול הצופים, Exod 31:7 (usually ארון העדות); (γ) where the regens is a proper name, or a compound term, which does not readily admit of being placed in the stative with as (יהודה) דברי הימים למלכי ישׂראל 1Kin 14:19, 29 + often, 1 Kings 5:30 שׂרי הנצבים לְ, 2Kin 11:4 לְ האבות ראשׁי לְ המאות שׂרי Num 36:1; Josh 19:51; 1Chr 8:13 +? Nehemiah Ezra; in dates, as באחד לחדשׁ Gen 8:5, 14; Exod 12:3, 6; Gen 7:11 בשׁנת ֗֗֗ לחיי נח, 16:3; Exod 19:1 . . . לאסא שׁתים בשׁנת לצאת השׁלישׁי בחדשׁ 1Kin 15:25, 28; 16:8 (all + often); other cases, Exod 20:5-6, Lev 13:48; Num 16:22 ( = 27:16) 18:15; Judg 20:10; 2Kin 5:9; Ezek 45:19; Ruth 2:3; 1Chr 4:43; 9:19, 21; 26:19; 2Chr 22:10; 23:4; (δ) with a negative, Gen 15:13 לכם לא כארץ, Jer 5:19; Prov 26:17; Hab 1:6, poetic even alone, 2:6 who increaseth לוֺ לֹא (that which is) not his, Job 18:15 לוֺ בְּלִי, 39:16 לְאֹלָהּ as (

> **A következő szakasz eleje:** 4) those which are not hers; (ε) in poetry, Isa 16:2; 26:7 ארח לצדיק Jer 47:3; Hosea 9:6; Psa 37:16; 49:14; 55:19 (Hi De Ch), 58:5; 73:6; 105:36; 116:15 המותה לחסידיו, 123:4; Jonah 2:3; Eccl 5:11; com…

- A: `stative with`
- B: `status constructus`

**Versek (TAHOT):**

- 4Móz 1:4: וְאִתְּכֶם יִהְיוּ אִישׁ אִישׁ לַמַּטֶּה אִישׁ רֹאשׁ לְבֵית אֲבֹתָיו הוּא
- 4Móz 7:24: בַּיּוֹם הַשְּׁלִישִׁי נָשִׂיא לִבְנֵי זְבוּלֻן אֱלִיאָב בֶּן חֵלֹן
- 4Móz 1:21: פְּקֻדֵיהֶם לְמַטֵּה רְאוּבֵן שִׁשָּׁה וְאַרְבָּעִים אֶלֶף וַחֲמֵשׁ מֵאוֹת
- 4Móz 1:23: פְּקֻדֵיהֶם לְמַטֵּה שִׁמְעוֹן תִּשְׁעָה וַחֲמִשִּׁים אֶלֶף וּשְׁלֹשׁ מֵאוֹת
- 4Móz 1:25: פְּקֻדֵיהֶם לְמַטֵּה גָד חֲמִשָּׁה וְאַרְבָּעִים אֶלֶף וְשֵׁשׁ מֵאוֹת וַחֲמִשִּׁים
- Ruth 2:1: וּלְנָעֳמִי מוֹדַע לְאִישָׁהּ אִישׁ גִּבּוֹר חַיִל מִמִּשְׁפַּחַת אֱלִימֶלֶךְ וּשְׁמוֹ בֹּעַז

**Sefaria (tévedhet):** nincs

## Ta02b85382df0 (H8121 שֶׁ֫מֶשׁ)

> **Az előző szakasz vége:** …figurative of living, חָזָה שׁ׳ Psa 58:9, רָאָה שׁ׳ Exod 6:5; 7:11; 11:7, opposed to תֶּחְשַׁךְ הַשׁ׳ 12:2.

> **Szakasz:** תַּחַת הַשּׁ׳, i. e. on the earth, Eccl 1:3 28t. Ecclesiastes (compare Greek ⟦HELY⟧ Kue^Ond. iii. 196; Ein1. iii. 192).

> **A következő szakasz eleje:** 5 pinnacle, as glittering, shining, plural Isa 54:12 thy pinnacles, battlements (of Zion), so perhaps singular שׁ׳ י׳ וּמָנֵן אֱםהִים Psa 84:12 battlement and shield is י׳ ׳א (Gr Bae Du Buhl; most sun,…

- A: `ὐφ’ ἠλίῳ,`
- B: `ὑφ’ ἡλίῳ,`

**Versek (TAHOT):**

- Préd 1:3: מַה יִּתְרוֹן לָאָדָם בְּכָל עֲמָלוֹ שֶׁיַּעֲמֹל תַּחַת הַשָּׁמֶשׁ

**Sefaria (tévedhet):** nincs

## T32a57e8e0c40 (H6955 קְהָת)

> **Az előző szakasz vége:** …H6955. Qehath

> **Szakasz:** קְהָת proper name, masculine Κααθ: son of Levi Gen 46:11; Exod 6:16; Num 3:17; 1 Chronicles 5:27; 1Chr 6:1; 23:6, compare Exod 6:18; Num 26:58 and ⟦HELY⟧ 16:1; 1Chr 6:23; בְּנֵי ק׳ Exod 6:18 4t. Chronicles; as a division of Levites Num 3:19, 29 9t.; מִשְׁפְּחוֺת ב׳ ק׳ Josh 21:20, 26; 1Chr 6:51, מִשְׁפַּחַת לִב׳ ק׳ v.6:55. — Van d. H. has קֳהָת Num 3:19 7t.

- A: `׳בֶּןקֿ`
- B: `בֶּן־ק׳`

**Versek (TAHOT):**

- 4Móz 16:1: וַיִּקַּח קֹרַח בֶּן יִצְהָר בֶּן קְהָת בֶּן לֵוִי וְדָתָן וַאֲבִירָם בְּנֵי אֱלִיאָב וְאוֹן בֶּן פֶּלֶת בְּנֵי רְאוּבֵן
- 4Móz 26:58: אֵלֶּה מִשְׁפְּחֹת לֵוִי מִשְׁפַּחַת הַלִּבְנִי מִשְׁפַּחַת הַחֶבְרֹנִי מִשְׁפַּחַת הַמַּחְלִי מִשְׁפַּחַת הַמּוּשִׁי מִשְׁפַּחַת הַקָּרְחִי וּקְהָת הוֹלִד אֶת עַמְרָם
- 1Krón 6:38: בֶּן יִצְהָר בֶּן קְהָת בֶּן לֵוִי בֶּן יִשְׂרָאֵל
- 2Móz 6:18: וּבְנֵי קְהָת עַמְרָם וְיִצְהָר וְחֶבְרוֹן וְעֻזִּיאֵל וּשְׁנֵי חַיֵּי קְהָת שָׁלֹשׁ וּשְׁלֹשִׁים וּמְאַת שָׁנָה
- 1Krón 23:6: וַיֶּחָלְקֵם דָּוִיד מַחְלְקוֹת לִבְנֵי לֵוִי לְגֵרְשׁוֹן קְהָת וּמְרָרִי
- 1Krón 6:16: בְּנֵי לֵוִי גֵּרְשֹׁם קְהָת וּמְרָרִי

**Sefaria (tévedhet):** 1 Ch 5:27; 6:1; 23:6, cf. Ex 6:18; Nu 26:58 and בֶּן־ק׳ Nu 16:1; 1 Ch 6:23; בְּנֵי ק׳ Ex 6:18 + 4 times

## T49923213747e (H8147 שְׁנַ֫יִם)

> **Az előző szakasz vége:** …v 24:22 (> their years ᵑ7 ᵑ6 De and others; probably corrupt, see Toy), שְׁנֵינוּ Gen 31:37 2t., שְׁנֵיכֶם 27:45; שְׁתֵּיהֶם (masculine suffix! Ges^§ 135o) Ruth 1:19; 4:11, יֵ֯הֶן 1Sam 25:43; Ezek 23:13.

> **Szakasz:** absolute (1) שְׁנַ֫יִם (90 t.), before plural noun Judg 11:37 26t.; after plural noun 2Sam 1:1; Exod 29:1+ 21 t. (usually P Chronicles), singular noun (collective) Gen 46:27; Num 7:17 11t. Numbers 17; noun omitted Gen 7:2; 44:27 26t.; ⟦HELY⟧ distributive 7:9 +; לִשׁ׳ cut in two 2Kin 3:25; Jer 34:18; = double amount Exod 22:3; 22:6; 22:8 (E); פִּי שׁ׳ Deut 21:17 double portion, + בְּרוּחֲךָ 2Kin 2:9 in (of) thy spirit, + בָּהּ Zechariah 13:8; -2שְׁתַּ֫יִם (55 t.) before plural noun 1Kin 3:16 16t.; after plural noun (usually P and late) 2Chr 24:3 9t.; noun omitted, = two things Isa 51:19; Job 13:20; Prov 30:7; שְׁתַּיִם = twice 2Kin 6:10; Job 40:5; Psa 62:12 (or as Prov 30:7), בִּשׁ׳ Job 33:14 either so, or in two ways RVm (see De); as ordinal בִּשְׁנַת שְׁתַּיִם לְ 1Kin 15:25 9t., etc.; (3) as round number, שְׁנַיִם עֵצִים 17:12 a few sticks (German 'ein paar'), compare 2Kin 9:32; Isa 17:6; שְׁתַּיִם שָׁלשׁ Amos 4:8, פַּעַם וּשְׁתָּ֑יִם Neh 13:20, compare Jer 3:14 אֶחָד מֵעִיר וּשְׁנַיִם מִמִּשְׁפָּחָה = a small number; Ezra 10:13 not for one or two days (but for many), 2Kin 6:10.

> **A következő szakasz eleje:** 2 twelve: with…

- A: `שׁ׳ שׁ׳`
- B: `שׁ׳ ׳שׁ`

**Versek (TAHOT):**

- 1Móz 44:27: וַיֹּאמֶר עַבְדְּךָ אָבִי אֵלֵינוּ אַתֶּם יְדַעְתֶּם כִּי שְׁנַיִם יָלְדָה לִּי אִשְׁתִּי
- 1Móz 7:2: מִכֹּל הַבְּהֵמָה הַטְּהוֹרָה תִּקַּח לְךָ שִׁבְעָה שִׁבְעָה אִישׁ וְאִשְׁתּוֹ וּמִן הַבְּהֵמָה אֲשֶׁר לֹא טְהֹרָה הִוא שְׁנַיִם אִישׁ וְאִשְׁתּוֹ
- 1Móz 7:9: שְׁנַיִם שְׁנַיִם בָּאוּ אֶל נֹחַ אֶל הַתֵּבָה זָכָר וּנְקֵבָה כַּאֲשֶׁר צִוָּה אֱלֹהִים אֶת נֹחַ
- 2Kir 3:25: וְהֶעָרִים יַהֲרֹסוּ וְכָל חֶלְקָה טוֹבָה יַשְׁלִיכוּ אִישׁ אַבְנוֹ וּמִלְאוּהָ וְכָל מַעְיַן מַיִם יִסְתֹּמוּ וְכָל עֵץ טוֹב יַפִּילוּ עַד הִשְׁאִיר אֲבָנֶיהָ בַּקִּיר חֲרָשֶׂת וַיָּסֹבּוּ הַקַּלָּעִים וַיַּכּוּהָ
- Jer 34:18: וְנָתַתִּי אֶת הָאֲנָשִׁים הָעֹבְרִים אֶת בְּרִתִי אֲשֶׁר לֹא הֵקִימוּ אֶת דִּבְרֵי הַבְּרִית אֲשֶׁר כָּרְתוּ לְפָנָי הָעֵגֶל אֲשֶׁר כָּרְתוּ לִשְׁנַיִם וַיַּעַבְרוּ בֵּין בְּתָרָיו
- 1Móz 46:27: וּבְנֵי יוֹסֵף אֲשֶׁר יֻלַּד לוֹ בְמִצְרַיִם נֶפֶשׁ שְׁנָיִם כָּל הַנֶּפֶשׁ לְבֵית יַעֲקֹב הַבָּאָה מִצְרַיְמָ השִׁבְעִים

**Sefaria (tévedhet):** Nu 7:17 + 11 times Nu 17; n. om. Gn 7:2; 44:27 + 26 times; שׁ׳ שׁ׳ distrib. Gn 7:9 +; לִשׁ׳ cut in two †2 K 3:25; Je 34

## Tfc7ce0c201e3 (H1768 דִּי)

> **Az előző szakasz vége:** …for עַל דִּבְרַת דִּי and כָּלקֳֿבֵל דִּי see [ דִּבְרָה] and קֳבֵל.

> **Szakasz:** כְּ particle like, as, about (Biblical Hebrew כְּ, q. v.); — like, as Dan 2:40 כְּפַרְוְלָא תַּקִּיפָא, 4:5; 4:32; 5:1 +; according to 4:32 ⟦HELY⟧ and according to his will he doeth, Ezra 6:9, 18 +; about (as Biblical Hebrew 1a: compare Zinjirli Lzb^444 [ן] מלכ כשלשן), Dan 4:16 כְּשָׁעָה חֲדָה, 6:1; with infinitive (Biblical Hebrew 3b), 6:21 לִגֻבָּא מִקְרְנֵהּ וּכְ and as he drew near, etc. Cpds.: — דִי כְּ and כִּדְנָה, see דִּי and דָּאנה; כַּחֲדָה; together, see חַד (sub אחד).

- A: `עָכֵד מִצְבְּיֵהּ וּכְּ`
- B: `וּכְמִצְבְּיֵהּ עָבֵד`

**Versek (TAHOT):**

- Dán 4:32: וְכָל דָּיְרֵי אַרְעָ אכְּלָה חֲשִׁיבִין וּכְמִצְבְּיֵהּ עָבֵד בְּחֵיל שְׁמַיָּ אוְדָיְרֵי אַרְעָ אוְלָא אִיתַי דִּי יְמַחֵא בִידֵהּ וְיֵאמַר לֵהּ מָה עֲבַדְתְּ
- Dán 5:1: בֵּלְשַׁאצַּר מַלְכָּ אעֲבַד לְחֶם רַב לְרַבְרְבָנוֹהִי אֲלַף וְלָקֳבֵל אַלְפָּ אחַמְרָ אשָׁתֵה
- Dán 4:5: וְעַד אָחֳרֵין עַל קָדָמַי דָּנִיֵּאל דִּי שְׁמֵהּ בֵּלְטְשַׁאצַּר כְּשֻׁם אֱלָהִי וְדִי רוּחַ אֱלָהִין קַדִּישִׁין בֵּהּ וְחֶלְמָ אקָדָמוֹהִי אַמְרֵת
- Ezsd 6:9: וּמָה חַשְׁחָן וּבְנֵי תוֹרִין וְדִכְרִין וְאִמְּרִין לַעֲלָוָן לֶאֱלָהּ שְׁמַיָּ אחִנְטִין מְלַח חֲמַר וּמְשַׁח כְּמֵאמַר כָּהֲנַיָּ אדִי בִירוּשְׁלֶם לֶהֱוֵא מִתְיְהֵב לְהֹם יוֹם בְּיוֹם דִּי לָא שָׁלוּ
- Dán 2:40: וּמַלְכוּ רְבִיעָאָה תֶּהֱוֵא תַקִּיפָה כְּפַרְזְלָ אכָּלקֳבֵל דִּי פַרְזְלָ אמְהַדֵּק וְחָשֵׁל כֹּלָּ אוּכְפַרְזְלָ אדִּי מְרָעַע כָּל אִלֵּין תַּדִּק וְתֵרֹעַ

**Sefaria (tévedhet):** nincs

## T937c2ecbc41b (H2196 זָעַף)

> **Az előző szakasz vége:** …[זַעַף] verb be out of humour, vexed; be enraged (Aramaic rage against, זְעַף to storm, זַעֲפָא storm; compare Samaritan blow, breathe) —

> **Szakasz:** Imperfect יִזְעַף Prov 19:3; ⟦HELY⟧ 26:19; Infinitive זַעְפּוֺ26:19; Participle plural זֹעֲפִים Gen 40:6; Dan 1:10; —

> **A következő szakasz eleje:** 1 be out of humour Gen 40:6 (E); dejected, of face Dan 1:10; followed by עַל Prov 19:3 fret against (AV).…

- A: `וַיִּזְעַף2Chr`
- B: `וַיִּזְעַף 2Chr`

**Versek (TAHOT):**

- 2Krón 26:19: וַיִּזְעַף עֻזִּיָּהוּ וּבְיָדוֹ מִקְטֶרֶת לְהַקְטִיר וּבְזַעְפּוֹ עִם הַכֹּהֲנִים וְהַצָּרַעַת זָרְחָה בְמִצְחוֹ לִפְנֵי הַכֹּהֲנִים בְּבֵית יְהוָה מֵעַל לְמִזְבַּח הַקְּטֹרֶת
- Péld 19:3: אִוֶּלֶת אָדָם תְּסַלֵּף דַּרְכּוֹ וְעַל יְהוָה יִזְעַף לִבּוֹ
- 1Móz 40:6: וַיָּבֹא אֲלֵיהֶם יוֹסֵף בַּבֹּקֶר וַיַּרְא אֹתָם וְהִנָּם זֹעֲפִים
- Dán 1:10: וַיֹּאמֶר שַׂר הַסָּרִיסִים לְדָנִיֵּאל יָרֵא אֲנִי אֶת אֲדֹנִי הַמֶּלֶךְ אֲשֶׁר מִנָּה אֶת מַאֲכַלְכֶם וְאֶת מִשְׁתֵּיכֶם אֲשֶׁר לָמָּה יִרְאֶה אֶת פְּנֵיכֶם זֹעֲפִים מִן הַיְלָדִים אֲשֶׁר כְּגִילְכֶם וְחִיַּבְתֶּם אֶת רֹאשִׁי לַמֶּלֶךְ

**Sefaria (tévedhet):** זְעַף to storm, זַעֲפָא storm; cf. Sam. ࠆࠏࠐblow, breathe)— Qal Impf. יִזְעַף Pr 19:3; וַיִּזְעַף 2 Ch 26:19; Inf. וַעְפּוֹ 2 Ch 26:19; Pt. pl. זֹעֲפִים Gn 40:6

## T64bb40b6bdc3 (H3045 יָדַע)

> **Az előző szakasz vége:** …; 5:21; 6:11; 6:16; Ezra 4:15, so (of God) Dan 4:22; participle active absolute 5:23 having capacity of knowledge; passive in periphrase conjugation, subject clause + ל person 3:18; Ezra 4:12-13, 5:8.

> **Szakasz:** Perfect3masculine singular הוֺדַע Dan 2:15 +, suffix הוֺדְעָךְ 2:29, 2masculine singular suffix הוֺדַעְתַּ֫נִי 2:23, ⟦HELY⟧ 2:23 1plural הוֺדַ֫עְנָא Ezra 4:14; Imperfect3masculine singular יְהוֺדַע Dan 2:25, suffix יְהוֺדְעִנַּ֑נִי 7:16, etc. (see K^§ 43 c)); Infinitive לְהוֺדָעָה 5:8, suffix לְהוֺדָעֻתַ֫נִי 4:15; 5:16, etc.; Participle active plural מְהוֺדְעִין 4:4 +; — cause to know, inform : ל person Ezra 4:14, + accusative of thing Dan 2:15, 17, 25, 30; 4:4; 5:8, 17, so (sf, person) 2:5, 9, 26; 4:3; 4:15; 5:15-16, 7:16, and (subject God) 2:23; ל person + object clause Ezra 4:16; 7:24, so (of God) Dan 2:28-29, 45, and (suffix person) V:23; accusative of person only Ezra 5:10; 7:25.

- A: `תֶּ֑נָה-`
- B: `־תֶּ֑נָא`

**Versek (TAHOT):**

- Dán 2:23: לָךְ אֱלָהּ אֲבָהָתִי מְהוֹדֵא וּמְשַׁבַּח אֲנָה דִּי חָכְמְתָ אוּגְבוּרְתָ איְהַבְתְּ לִי וּכְעַן הוֹדַעְתַּנִי דִּי בְעֵינָא מִנָּךְ דִּי מִלַּת מַלְכָּ אהוֹדַעְתֶּנָא
- Ezsd 4:14: כְּעַן כָּלקֳבֵל דִּי מְלַח הֵיכְלָ אמְלַחְנָא וְעַרְוַת מַלְכָּ אלָא אֲרִיךְ לַנָא לְמֶחֱזֵא עַל דְּנָה שְׁלַחְנָא וְהוֹדַעְנָא לְמַלְכָּ א
- Dán 2:29: אַנְתְּ מַלְכָּ ארַעְיוֹנָךְ עַל מִשְׁכְּבָךְ סְלִקוּ מָה דִּי לֶהֱוֵא אַחֲרֵי דְנָה וְגָלֵא רָזַיָּ אהוֹדְעָךְ מָה דִי לֶהֱוֵא
- Dán 2:15: עָנֵה וְאָמַר לְאַרְיוֹךְ שַׁלִּיטָ אדִי מַלְכָּ אעַל מָה דָתָ אמְהַחְצְפָה מִן קֳדָם מַלְכָּ אאֱדַיִן מִלְּתָ אהוֹדַע אַרְיוֹךְ לְדָנִיֵּאל
- Dán 2:25: אֱדַיִן אַרְיוֹךְ בְּהִתְבְּהָלָה הַנְעֵל לְדָנִיֵּאל קֳדָם מַלְכָּ אוְכֵן אֲמַר לֵהּ דִּי הַשְׁכַּחַת גְּבַר מִן בְּנֵי גָלוּתָ אדִּי יְהוּד דִּי פִשְׁרָ אלְמַלְכָּ איְהוֹדַע
- Dán 7:16: קִרְבֵת עַל חַד מִן קָאֲמַיָּ אוְיַצִּיבָ אאֶבְעֵא מִנֵּהּ עַל כָּל דְּנָה וַאֲמַר לִי וּפְשַׁר מִלַּיָּ איְהוֹדְעִנַּנִי

**Sefaria (tévedhet):** nincs

## T875a6a8ca580 (H6181 עֶרְיָה)

> **Az előző szakasz vége:** …H6181. eryah

> **Szakasz:** ⟦HELY⟧ noun feminine nakedness; — always absolute ע׳; — בּֿשֶׁת׳ע Micah 1:11 (in) nakedness, (in) shame (figurative of town Shaphir); of Jerusalem עֵרֹם וְע׳ Ezek 16:7 3t. (see עֵרֹם below II. עור); of bow Hab 3:9 (see עור).

- A: `עֶרְיָה6:00 AM`
- B: `עֶרְיָה`

**Versek (TAHOT):**

- Mik 1:11: עִבְרִי לָכֶם יוֹשֶׁבֶת שָׁפִיר עֶרְיָה בֹשֶׁת לֹא יָצְאָה יוֹשֶׁבֶת צַאֲנָן מִסְפַּד בֵּית הָאֵצֶל יִקַּח מִכֶּם עֶמְדָּתוֹ

**Sefaria (tévedhet):** nincs

## T52bd16b57b81 (H7024 קִיר)

> **Az előző szakasz vége:** …ק׳ מוֺאָב Isa 15:1, possibly Rabba, south of Arnon, see Buhl^Geogr.270.

> **Szakasz:** ק׳ חֶ֫רֶשׂ Jer 48:31, 36, ק׳ חָ֑רֶשׂ Isa 16:11 = ק׳ חֲרֶ֫שֶׂת 16:7, ק׳ ⟦HELY⟧ 2Kin 3:25 (Gi ק׳ חֲרָ֑שֶׁת), perhaps Kerak, south of Rabba, see Buhl^lb., and compare (on Kerak) Palmer^Des. of Exodus 2.472 Dowling^PEQ. Oct. 1896, 327, especially Mauss in de Luynes^Voyage à la Mer Morte (1864), ii. 106 ff., iii (Atlas, near the end), 13 plural

> **A következő szakasz eleje:** III. קִיר proper name, of a territory or people ק׳ original house of Aram Amos 9:7; קִ֫ירָה as place of exile 1:5; 2Kin 16:9 (ᵐ5 τὴν πόλιν); קִיר as people in Assyrian army Isa 22:6 (22:5 see I. קִיר …

- A: `חֲרָ֑שֶׂת`
- B: `חֲדָ֑שֶׂת`

**Versek (TAHOT):**

- 2Kir 3:25: וְהֶעָרִים יַהֲרֹסוּ וְכָל חֶלְקָה טוֹבָה יַשְׁלִיכוּ אִישׁ אַבְנוֹ וּמִלְאוּהָ וְכָל מַעְיַן מַיִם יִסְתֹּמוּ וְכָל עֵץ טוֹב יַפִּילוּ עַד הִשְׁאִיר אֲבָנֶיהָ בַּקִּיר חֲרָשֶׂת וַיָּסֹבּוּ הַקַּלָּעִים וַיַּכּוּהָ
- Ézs 16:7: לָכֵן יְיֵלִיל מוֹאָב לְמוֹאָב כֻּלֹּה יְיֵלִיל לַאֲשִׁישֵׁי קִיר חֲרֶשֶׂת תֶּהְגּוּ אַךְ נְכָאִים
- Ézs 16:11: עַל כֵּן מֵעַי לְמוֹאָב כַּכִּנּוֹר יֶהֱמוּ וְקִרְבִּי לְקִיר חָרֶשׂ
- Jer 48:31: עַל כֵּן עַל מוֹאָב אֲיֵלִיל וּלְמוֹאָב כֻּלֹּה אֶזְעָק אֶל אַנְשֵׁי קִיר חֶרֶשׂ יֶהְגֶּה

**Sefaria (tévedhet):** חֶ֫רֶשׂ Je 48:31, 36, ק׳ חָ֑רֶשׂ Is 16:11 = ק׳ חֲרֶ֫שֶׂת Is 16:7, ק׳ חֲרָ֑שֶׂת 2 K 3:25 (Gi ק׳ חֲרָ֑שֶׁת), perhaps Kerak, S. of Rabba, v. Buhl

## Teb95e8a33e73 (H2896 טוֹב)

> **Az előző szakasz vége:** …, prosperous journey; מנחה כי טוב Gen 49:15 (poem); of unity of brethren מה טוב ומה נעים Psa 133:1 how good and how pleasant it is! טוב לְ (יהיה) it shall be well for Eccl 2:3; 6:12; 8:12-13, (compare

> **Szakasz:** verb 3); הֲטוֺב כִּי Job 13:9 will it be advantageous that (see 5). feminine עשׂה הטוב בעיני do what is pleasing in the eyes of Gen 16:5 (J), Judg 19:24; 1Sam 1:23; 3:18; 14:40; 2Sam ⟦HELY⟧ = 1Chr 19:13; 2Sam 19:19; 19:28; 19:39; 2Kin 10:5; 20:3 = Isa 38:3; 1Chr 21:23 = 2Sam 24:22 where object of העלה; בע (ה)טוב (כל) (כ) ׳עשׂה Gen 19:8 (J), Judg 10:15; 1Sam 11:10; 14:36; Est 3:11; בע ׳ו(כ)הישׁר עשׂה (כ)הטוב) Deut 12:28; Josh 9:25 (D), 2Chr 14:1; Jer 26:14, compare Est 8:8; nouns reversed Deut 6:18; עשׂה הטוֺב והישׁר לפני2Chr 31:20; טוב בע׳ in other combinations Num 36:6 (P), Jer 40:4; ראה הטוב והישׁר 2Kin 10:3; דבּר ט׳ 1Kin 22:13 2Chr 18:12; Num 10:29 (J), 1Sam 19:4; Est 7:9; דבּר מטוב עד־רע speak either good or bad Gen 31:24, 29 (E); למרע ועד טוב 2Sam 13:22; רע או טוב Gen 24:50 (J); התנבא ט׳ 1Kin 22:8, 18 2Chr 18:17; compare 1Kin 22:13 2Chr 18:12.

> **A következő szakasz eleje:** 3 good, excellent of its kind:…

- A: `10:12`
- B: `10:12>`

**Versek (TAHOT):**

- 2Sám 10:12: חֲזַק וְנִתְחַזַּק בְּעַד עַמֵּנוּ וּבְעַד עָרֵי אֱלֹהֵינוּ וַיהוָה יַעֲשֶׂה הַטּוֹב בְּעֵינָיו
- 1Krón 19:13: חֲזַק וְנִתְחַזְּקָה בְּעַד עַמֵּנוּ וּבְעַד עָרֵי אֱלֹהֵינוּ וַיהוָה הַטּוֹב בְּעֵינָיו יַעֲשֶׂה
- 1Sám 14:40: וַיֹּאמֶר אֶל כָּל יִשְׂרָאֵל אַתֶּם תִּהְיוּ לְעֵבֶר אֶחָד וַאֲנִי וְיוֹנָתָן בְּנִי נִהְיֶה לְעֵבֶר אֶחָד וַיֹּאמְרוּ הָעָם אֶל שָׁאוּל הַטּוֹב בְּעֵינֶיךָ עֲשֵׂה
- 1Sám 3:18: וַיַּגֶּד לוֹ שְׁמוּאֵל אֶת כָּל הַדְּבָרִים וְלֹא כִחֵד מִמֶּנּוּ וַיֹּאמַר יְהוָה הוּא הַטּוֹב בְּעֵינָיו יַעֲשֶׂה
- 2Sám 19:18: וְעָבְרָה הָעֲבָרָה לַעֲבִיר אֶת בֵּית הַמֶּלֶךְ וְלַעֲשׂוֹת הַטּוֹב בְּעֵינָיו וְשִׁמְעִי בֶן גֵּרָא נָפַל לִפְנֵי הַמֶּלֶךְ בְּעָבְרוֹ בַּיַּרְדֵּן
- 1Sám 1:23: וַיֹּאמֶר לָהּ אֶלְקָנָה אִישָׁהּ עֲשִׂי הַטּוֹב בְּעֵינַיִךְ שְׁבִי עַד גָּמְלֵךְ אֹתוֹ אַךְ יָקֵם יְהוָה אֶת דְּבָרוֹ וַתֵּשֶׁב הָאִשָּׁה וַתֵּינֶק אֶת בְּנָהּ עַד גָּמְלָהּ אֹתוֹ

**Sefaria (tévedhet):** 2. be glad, joyful טוֹב לֵב Ju 16:25 (Qr), 1 S 25:36 2 S 13:28 Est 1:10 (v. טוּב 2 c). 3. of rank, position, claim: הֲטוֹב טוֹב אתה

## T04dcc01dc916 (H4480 מִן־)

> **Az előző szakasz vége:** …e and

> **Szakasz:** is not always clearly defined): Exod 2:23 they sighed מן־העבדה on account of the bondage, 6:9; 15:23; Deut 7:7 not מֵרֻבְּכֶם through, by reason of, your numbers did J. set his love upon you, Josh 22:24 to do a thing מִדְּאָנָה out of carefulness, 2Sam 23:4 מִנֹּגַהּ, 1Kin 14:4; Isa 53:5 wounded ⟦HELY⟧ on account of our transgressions, bruised מֵעֲוֺנוֺתֵינוּ, 53:8; Job 4:19; Obadiah 10; Hab 2:17; Psa 6:8 מִכַּעַס עיני עשׁשׁה from vexation (compare Job 17:7: Psa 31:10 ׳ב), 31:12; 38:19 I am concerned on account of my sin, Prov 20:4 מֵחֹרֶף עצל לא יחרשׁ by reason of the winter, Job 22:4 הֲמִיִּרְאָ֑תְךָ יֹכִיחֶ֑ךָ on account of thy fear of him? Song 3:8; Ruth 1:13 כִּי־מַר־לִי מְאֹד מִכֶּם because of you: see also Deut 28:34, 67; 32:19; Judg 2:18; Isa 65:14; Jer 12:4; 24:2 מֵרֹעַ, 50:13; 51:5 b (Ew Ke), Ezek 7:27 (but read probably with ᵑ9 ᵑ6 ᵐ5 Co כְּדרכם), 16:61; 35:11 (AV out of), 45:20; Micah 2:12; 7:13; Psa 5:11; 12:6; 107:17; 119:53; Gen 49:12 red of eyes מִיָּ֑יִן, and white of teeth מֵחָלָב. Often also in מֵרֹב from the abundance of, absolute for abundance, with many different verbs, as 16:10 לֹא יִסָּפֵר מֵרֹב Josh 9:13; 1Sam 1:16, etc. Similarly in מִבִּלְתִּי מִבְּלִי, מֵאֵין, (pp. 35, 115, 117); and before an infinitive (7a), and in מֵאֲשֶׁר (p. 84).

> **A következő szakasz eleje:** g. the cause being conceived as regulative, מן occasionally approaches in sense to according to (compare Latin ex more, ex lege), Jonah 3:7 proclaimed in Nineveh מטעם המלך וגדליו at, by, in accordance…

- A: `מִפְּשָׁעֵינוּ`
- B: `מִמְּשָׁעֵינוּ`

**Versek (TAHOT):**

- Ézs 53:5: וְהוּא מְחֹלָל מִפְּשָׁעֵנוּ מְדֻכָּא מֵעֲוֹנֹתֵינוּ מוּסַר שְׁלוֹמֵנוּ עָלָיו וּבַחֲבֻרָתוֹ נִרְפָּא לָנוּ
- 1Kir 14:4: וַתַּעַשׂ כֵּן אֵשֶׁת יָרָבְעָם וַתָּקָם וַתֵּלֶךְ שִׁלֹה וַתָּבֹא בֵּית אֲחִיָּה וַאֲחִיָּהוּ לֹא יָכֹל לִרְאוֹת כִּי קָמוּ עֵינָיו מִשֵּׂיבוֹ
- 2Sám 23:4: וּכְאוֹר בֹּקֶר יִזְרַח שָׁמֶשׁ בֹּקֶר לֹא עָבוֹת מִנֹּגַהּ מִמָּטָר דֶּשֶׁא מֵאָרֶץ
- Ézs 53:8: מֵעֹצֶר וּמִמִּשְׁפָּט לֻקָּח וְאֶת דּוֹרוֹ מִי יְשׂוֹחֵחַ כִּי נִגְזַר מֵאֶרֶץ חַיִּים מִפֶּשַׁע עַמִּי נֶגַע לָמוֹ
- Jób 4:19: אַף שֹׁכְנֵי בָתֵּי חֹמֶר אֲשֶׁר בֶּעָפָר יְסוֹדָם יְדַכְּאוּם לִפְנֵי עָשׁ
- Hab 2:17: כִּי חֲמַס לְבָנוֹן יְכַסֶּךָּ וְשֹׁד בְּהֵמוֹת יְחִיתַן מִדְּמֵי אָדָם וַחֲמַס אֶרֶץ קִרְיָה וְכָל יֹשְׁבֵי בָהּ

**Sefaria (tévedhet):** nincs

## T1a6a1590aac7 (H8141 שָׁנָה)

> **Az előző szakasz vége:** …H8141. shanah

> **Szakasz:** שָׁנָה noun feminine (on apparent exception see Albr^ZAW xvi (1896), 46) year (etymology see √); — absolute שׁ׳ Amos 2:10 +; construct שְׁנַת Gen 41:50 +; suffix שְׁנָתוֺ Ezek 46:13 +, שְׁנָתָהּ Lev 14:10 2t.; dual שְׁנָתַיִם Amos 1:1 +, תָ֑יִם- 1Kin 15:25 +; plural שָׁנִים Exod 21:2 +, construct שְׁנֵי Gen 23:1 24t., שְׁנוֺת Deut 32:7-8t. (in poetry and late); suffix שְׁנָיו Lev 25:52 4t. suffix; שְׁנוֺתַי Isa 38:15; Psa 31:11, שְׁנוֺתָם 78:33 8t. suffix; — year, as division of time, Exod 23:14, 17 3t. בַּשָּׁנָה +, etc.; רֵשִׁית הַשּׁ׳ Deut 11:12, opposed to אַחֲרִית הַשּׁ׳ 11:12, צֵאת הַשּׁ׳ Exod 23:16, תְּקוּפַת הַשּׁ׳ 34:22; 2Chr 24:23, תְּשׁוּבַת הַשּׁ׳ 2Sam 11:1 +, etc.; בָּא שָׁנָה 2Kin 13:20, read ᵐ5 שׁ׳ כְּבֹא Bur, בארץ שׁ׳ בְשׁ׳ Kit, compare ׳שׁ ׳בְשׁ = year by year 1Sam 1:7 +; בַּשָּׁנָה Benz, compare Neh 10:33; so ⟦HELY⟧ Deut 14:22, שׁ׳ אַחֲרֵי שׁ׳ 2Sam 21:1, בְּכָל־שׁ׳ וְשׁ׳ Est 9:21, 27; especially of duration of life; פ חַיֵּי שְׁנֵי ׳(יְמֵי) Gen 23:1; 25:7 + (P); שְׁנֵיהֶם Job 36:11 +, שְׁנוֺתַי Psa 31:11 (|| חַיַּי), etc.; of God Job 10:5; Psa 102:25; 102:28; in phrase of age, see בֵּן

> **A következő szakasz eleje:** 9, בַּת…

- A: `שׁ׳ שׁ׳`
- B: `שׁ׳ ׳שׁ`

**Versek (TAHOT):**

- 5Móz 14:22: עַשֵּׂר תְּעַשֵּׂר אֵת כָּל תְּבוּאַת זַרְעֶךָ הַיֹּצֵא הַשָּׂדֶה שָׁנָה שָׁנָה
- Neh 10:32: וְהֶעֱמַדְנוּ עָלֵינוּ מִצְוֹת לָתֵת עָלֵינוּ שְׁלִשִׁית הַשֶּׁקֶל בַּשָּׁנָה לַעֲבֹדַת בֵּית אֱלֹהֵינוּ
- 2Sám 21:1: וַיְהִי רָעָב בִּימֵי דָוִד שָׁלֹשׁ שָׁנִים שָׁנָה אַחֲרֵי שָׁנָה וַיְבַקֵּשׁ דָּוִד אֶת פְּנֵי יְהוָה וַיֹּאמֶר יְהוָה אֶל שָׁאוּל וְאֶל בֵּית הַדָּמִים עַל אֲשֶׁר הֵמִית אֶת הַגִּבְעֹנִים
- 1Sám 1:7: וְכֵן יַעֲשֶׂה שָׁנָה בְשָׁנָה מִדֵּי עֲלֹתָהּ בְּבֵית יְהוָה כֵּן תַּכְעִסֶנָּה וַתִּבְכֶּה וְלֹא תֹאכַל
- Eszt 9:21: לְקַיֵּם עֲלֵיהֶם לִהְיוֹת עֹשִׂים אֵת יוֹם אַרְבָּעָה עָשָׂר לְחֹדֶשׁ אֲדָר וְאֵת יוֹם חֲמִשָּׁה עָשָׂר בּוֹ בְּכָל שָׁנָה וְשָׁנָה

**Sefaria (tévedhet):** שׁ׳ בְשׁ׳ = year by year 1 S 1:7 +; בַּשָּׁנָה Benz, cf. Ne 10:33; so שׁ׳ שׁ׳ Dt 14:22, שׁ׳ אַחֲרֵי שׁ׳ 2 S 21:1, בְּכָל־שׁ׳ וְשׁ׳ Est

## T9f9e516437b1 (H4144 מוֹסָד)

> **Az előző szakasz vége:** …H4144. mosad

> **Szakasz:** [מוֺסָד] noun masculine^Psa 18:8 foundation; — plural absolute מוֺסָדוֺת Jer 51:26; construct מוֺסְדוֺת Psa 18:16 2t.; מֹסְדוֺת 2Sam 22:16; מוֺסְדֵי Deut 32:22 6t.; מֹסְדֵי Micah 6:2; — foundations אֶבֶן למ׳ Jer 51:26; מוֺסְדֵי אֶרֶץ foundations of the earth Micah 6:2; Isa 24:18; Jer 31:37; Psa 82:5; Prov 8:29; מ׳ ⟦HELY⟧ Isa 40:21; מ׳ תֵּבֵל Psa 18:16 = 2Sam 22:16; מ׳ הרים Deut 32:22; Psa 18:8; 2Sam 22:8 has (less well) מ׳ שׁמים; מ׳ דור־ודור Isa 58:12 (|| חָרְבוֺת עולם) i.e. ancient foundations, now ruined.

- A: `׳הא`
- B: `הא׳`

**Versek (TAHOT):**

- Ézs 40:21: הֲלוֹא תֵדְעוּ הֲלוֹא תִשְׁמָעוּ הֲלוֹא הֻגַּד מֵרֹאשׁ לָכֶם הֲלוֹא הֲבִינֹתֶם מוֹסְדוֹת הָאָרֶץ
- Péld 8:29: בְּשׂוּמוֹ לַיָּם חֻקּוֹ וּמַיִם לֹא יַעַבְרוּ פִיו בְּחוּקוֹ מוֹסְדֵי אָרֶץ
- Zsolt 82:5: לֹא יָדְעוּ וְלֹא יָבִינוּ בַּחֲשֵׁכָה יִתְהַלָּכוּ יִמּוֹטוּ כָּל מוֹסְדֵי אָרֶץ
- Zsolt 18:16: וַיֵּרָאוּ אֲפִיקֵי מַיִם וַיִּגָּלוּ מוֹסְדוֹת תֵּבֵל מִגַּעֲרָתְךָ יְהוָה מִנִּשְׁמַת רוּחַ אַפֶּךָ
- Jer 31:37: כֹּה אָמַר יְהוָה אִם יִמַּדּוּ שָׁמַיִם מִלְמַעְלָ הוְיֵחָקְרוּ מוֹסְדֵי אֶרֶץ לְמָטָּה גַּם אֲנִי אֶמְאַס בְּכָל זֶרַע יִשְׂרָאֵל עַל כָּל אֲשֶׁר עָשׂוּ נְאֻם יְהוָה
- 2Sám 22:16: וַיֵּרָאוּ אֲפִקֵי יָם יִגָּלוּ מֹסְדוֹת תֵּבֵל בְּגַעֲרַת יְהוָה מִנִּשְׁמַת רוּחַ אַפּוֹ

**Sefaria (tévedhet):** nincs

## Tc86be64e18cd (H5065 נָגַשׂ)

> **Az előző szakasz vége:** …H5065. nagas

> **Szakasz:** [נָגַשׂ verb press, drive, oppress, exact (Assyrian ⟦HELY⟧ throw down, overthrow, Dl^HWB 448; Arabic نَجَشَ rouse and drive game, drive vehemently; Ethiopic ነግሠ reign, wield power, king); —

> **A következő szakasz eleje:** Qal Perfect נ׳ 2Kin 23:25; Imperfect יִגּשֹׁ Deut 15:2; 2masculine singular תִּגּשֹׁ 15:3; 2masculine plural תִּנְגּ֑שֹׁוּ Isa 58:3; — Participle נֹגֵשׂ 9:3 +, etc.; —…

- A: `naga&198;šu,`
- B: `nagâšu,`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** נָגַשׂ vb. press, drive, oppress, exact (Assyrian nagâšu, throw down, overthrow, DlHWB 448; Arabic نَجَشَ rouse and drive game, drive

## Ta8c43c5cb0b0 (H5920 עַל)

> **Az előző szakasz vége:** …; 30:16; Deut 27:13 there shall stand עַל־הַקְּלָלָה (|| 27:12 לְבָרֵךְ), Psa 89:4 עַל־מַה־שָּׁוְא בָּרָאתָ כָל־בְּנֵי־אָדָם unto what vanity hast thou created, etc.! Prov 29:5b 2Chr 23:18; Eccl 3:17.

> **Szakasz:** (e) Of a condition, or attendant circumstances (rare; so , W^AG ii § 59 e): Psa 50:5 עֲלֵי זָ֑בַח׃ upon, with sacrifice, 92:4 עֲלי עָשׂוֺר וגו׳ with a ten-stringed instrument, with a harp, with sounding music on a lyre; עַל רִיב upon occasion of a law-suit Exod 23:2; Ezek 44:24, עַל יוֺם טוֺב 1Sam 25:8 (compare at a time of. . . Qor 28:14), Neh 12:22 (? read עַד BeRy), Isa 18:4 כְּחֹם צַח עֲלֵי אוֺר at time of sunshine, 64:11 עַל אֵלֶּה, Jer 8:18; ⟦HELY⟧ at time of sorrow, 16:7 (but Gie עַל אָבֵל to): with abstract substantives to form a periphrase for adverbs, Leviticus 5:22 and swear עַל שֶׁקֶר upon falseness = falsely, 6:14 = 8:11 to heal a wound עַל נְקַלָּה lightly, easily, Psa 31:24 עַל יֶתֶר = abundantly, Isa 60:7 עַל רָצוֺן = acceptably (compare = with delight).

> **A következő szakasz eleje:** (f) It hence acquires the force of in spite of, notwithstanding (so , W^AG ii. § 59 h), Job 10:7 עַל דַּעְתְּךָ in spite of thy knowing, 34:6 על משׁפטי notwithstanding my right I am to be a liar (Di De…

- A: `עֲלֵי יָגוֺן`
- B: `יָגוֺן עֲלֵי`

**Versek (TAHOT):**

- Jer 8:18: מַבְלִיגִיתִי עֲלֵי יָגוֹן עָלַי לִבִּי דַוָּי
- Jer 16:7: וְלֹא יִפְרְסוּ לָהֶם עַל אֵבֶל לְנַחֲמוֹ עַל מֵת וְלֹא יַשְׁקוּ אוֹתָם כּוֹס תַּנְחוּמִים עַל אָבִיו וְעַל אִמּוֹ
- Ézs 64:11: הַעַל אֵלֶּה תִתְאַפַּק יְהוָה תֶּחֱשֶׁה וּתְעַנֵּנוּ עַד מְאֹד
- Ézs 18:4: כִּי כֹה אָמַר יְהוָה אֵלַי אֶשְׁקֳטָה וְאַבִּיטָה בִמְכוֹנִי כְּחֹם צַח עֲלֵי אוֹר כְּעָב טַל בְּחֹם קָצִיר
- Neh 12:22: הַלְוִיִּם בִּימֵי אֶלְיָשִׁיב יוֹיָדָע וְיוֹחָנָן וְיַדּוּעַ כְּתוּבִים רָאשֵׁי אָבוֹת וְהַכֹּהֲנִים עַל מַלְכוּת דָּרְיָוֶשׁ הַפָּרְסִי
- 3Móz 6:3: אוֹ מָצָא אֲבֵדָה וְכִחֶשׁ בָּהּ וְנִשְׁבַּע עַל שָׁקֶר עַל אַחַת מִכֹּל אֲשֶׁר יַעֲשֶׂה הָאָדָם לַחֲטֹא בָהֵנָּה

**Sefaria (tévedhet):** 4 כְּחֹם צַח עֲלֵי אוֹר at time of sunshine, 64:11 עַל אֵלֶּה, Je 8:18 עֲלֵי יָגוֹן at time of sorrow, 16:7 (but Gie עַל אָבֵל to): with abstr. substs

## Tad1502c3a94c (H0668 אַפִּרְיוֹן)

> **Az előző szakasz vége:** …ible Shemitic etymology; perhaps (so RS in Yule^Glossary of Anglo-Indian words, 502) Sanskrit paryanka, litter-bed, 'palankeen;' perhaps (if poem be late) Greek φορεῖον; — ᵐ5 has φορεῖον, ᵑ9 ferculum,

> **Szakasz:** Syriac ܦܽܘܪܝܳܐ (and ) PS^3073; Sota 9:14 and Talmud אַפִּרְיוֺן, Talmud also פּוֺרְיָא and פּוֺרְיוֺן, Levy^NHWB i.150, iv. 17.) Song 3:9 א׳ ⟦HELY⟧

- A: `עָשָׂה לוֺ הַמֶּלֶךְ שְׁלֹמֹה.`
- B: `שְׁלֹמֹה הֶמֶּלֶח לוֺ עָשָׂה.`

**Versek (TAHOT):**

- Én 3:9: אַפִּרְיוֹן עָשָׂה לוֹ הַמֶּלֶךְ שְׁלֹמֹה מֵעֲצֵי הַלְּבָנוֹן

**Sefaria (tévedhet):** Talm אַפִּרְיוֹן, Talm also פּוֹרְיָא and פּוֹרְיוֹן, LevyNHWB i. 150, iv. 17.) Ct 3:9 א׳ עָשָׂה לוֹ הַמֶּלֶךְ שְׁלֹמֹה

## Teb639c8edeba (H7683 שָׁגַג)

> **Az előző szakasz vége:** …Perfect שָׁגָג֛ Lev 5:18; Participle שֹׁגֵג Job 12:16; Psa 119:67; feminine שֹׁגֶ֫גֶת Num 15:28; —

> **Szakasz:** ⟦HELY⟧ mentally Job 12:16.

> **A következő szakasz eleje:** 2 sin ignorantly, inadvertently, Lev 5:18; Num 15:28 (P), compare Psa 119:67. — בְּשַׁגָּם Gen 6:3 perhaps Infinitive construct suffix, by reason of their going astray, see Ges^§ 67p Ew Dr and others; …

- A: `err,`
- B: `err,.`

**Versek (TAHOT):**

- Jób 12:16: עִמּוֹ עֹז וְתוּשִׁיָּה לוֹ שֹׁגֵג וּמַשְׁגֶּה

**Sefaria (tévedhet):** שֹׁגֵג Jb 12:16 ψ 119:67; f. שֹׁגֶ֫גֶת Nu 15:28;— 1. error, mentally Jb 12:16. 2. sin ignorantly, inadvertently, Lv 5:18; Nu 15:28 (P), cf. ψ 119:67

## T15c6396bba1b (H6213 עָשָׂה)

> **Az előző szakasz vége:** …H6213. asah

> **Szakasz:** I. עָשָׂה verb do, make (Late Hebrew = Biblical Hebrew; MI^23, 26 עשתי, l.^3; l.^9 ואעש, l.^24 Imperative עשו; Old Hebrew proper name ⟦HELY⟧ not Aramaic, and not certainly found in South Semitic languages; on Sabean see especially DHM^SB Berl. Akkadian 1886, 849); —

> **A következő szakasz eleje:** Qal Perfect3masculine singular Gen 3:1 +, suffix עָשָׂהוּ Hosea 8:6 +; 3 feminine singular עָֽשְׂתָה Deut 22:21 +, וְעָשָׂת consecutive Lev 25:21; 2masculine singular עָשִׂיתָ Gen 3:14 +, etc.; Imperfect3…

- A: `מעשיהו אלעשה, עשיו,;`
- B: `עשיו, אלעשה, מעשיהו;`

**Versek (TAHOT):**

- 1Móz 1:7: וַיַּעַשׂ אֱלֹהִים אֶת הָרָקִיעַ וַיַּבְדֵּל בֵּין הַמַּיִם אֲשֶׁר מִתַּחַת לָרָקִיעַ וּבֵין הַמַּיִם אֲשֶׁר מֵעַל לָרָקִיעַ וַיְהִי כֵן
- 1Móz 1:11: וַיֹּאמֶר אֱלֹהִים תַּדְשֵׁא הָאָרֶץ דֶּשֶׁא עֵשֶׂב מַזְרִיעַ זֶרַע עֵץ פְּרִי עֹשֶׂה פְּרִי לְמִינוֹ אֲשֶׁר זַרְעוֹ בוֹ עַל הָאָרֶץ וַיְהִי כֵן
- 1Móz 1:12: וַתּוֹצֵא הָאָרֶץ דֶּשֶׁא עֵשֶׂב מַזְרִיעַ זֶרַע לְמִינֵהוּ וְעֵץ עֹשֶׂה פְּרִי אֲשֶׁר זַרְעוֹ בוֹ לְמִינֵהוּ וַיַּרְא אֱלֹהִים כִּי טוֹב
- 1Móz 1:16: וַיַּעַשׂ אֱלֹהִים אֶת שְׁנֵי הַמְּאֹרֹת הַגְּדֹלִים אֶת הַמָּאוֹר הַגָּדֹל לְמֶמְשֶׁלֶת הַיּוֹם וְאֶת הַמָּאוֹר הַקָּטֹן לְמֶמְשֶׁלֶת הַלַּיְלָה וְאֵת הַכּוֹכָבִים
- 1Móz 1:25: וַיַּעַשׂ אֱלֹהִים אֶת חַיַּת הָאָרֶץ לְמִינָהּ וְאֶת הַבְּהֵמָה לְמִינָהּ וְאֵת כָּל רֶמֶשׂ הָאֲדָמָה לְמִינֵהוּ וַיַּרְא אֱלֹהִים כִּי טוֹב
- 1Móz 1:26: וַיֹּאמֶר אֱלֹהִים נַעֲשֶׂה אָדָם בְּצַלְמֵנוּ כִּדְמוּתֵנוּ וְיִרְדּוּ בִדְגַת הַיָּם וּבְעוֹף הַשָּׁמַיִם וּבַבְּהֵמָה וּבְכָל הָאָרֶץ וּבְכָל הָרֶמֶשׂ הָרֹמֵשׂ עַל הָאָרֶץ

**Sefaria (tévedhet):** MI23.26 עשתי, l.3.9 ואעש, l.24 Imv. עשו; OH n.pr. עשיו, אלעשה, מעשיהו; not Aramaic, and not certainly found in S. Sem. lang.; on Sab. v. especially

## Tee2ff16fba7f (H5410 נְתִיבָה)

> **Az előző szakasz vége:** …see אַל a above; others read אֶלֿ, and either translate נ׳ by-paths (Hi Str), or substitute a synonym of 'wickedness' (compare Now Frankenb; Perles^Analekten 87 f. נִתְעָבִים after Levy^ChWB i. 28 b).

> **Szakasz:** נְתִיבָה noun feminine id.; — absolute נ׳ Isa 43:16, suffix נְתִּיבָתִי Job 30:13 2t. נְתִיבָתָם Prov 1:15; plural absolute ⟦HELY⟧ 8:2 +; construct id. Job 38:20 +; suffix נְתִיבֹתַי 19:8; Lam 3:9, נְתִיבֹתָיו Job 24:13, etc.; — path:

> **A következő szakasz eleje:** 1 lit הֹלְכֵי נְתִיבוֺת Judg 5:6 goers on paths, i.e. travellers, Prov 8:2; Isa 58:12 (Oort Lag Klo נְתִיצוֺת but against this Du); path through sea 43:16 (in figurative); of path to house of (personi…

- A: `נְתִיבוֺת`
- B: `נְתִיכוֺת`

**Versek (TAHOT):**

- Péld 8:2: בְּרֹאשׁ מְרוֹמִים עֲלֵי דָרֶךְ בֵּית נְתִיבוֹת נִצָּבָה
- Péld 1:15: בְּנִי אַל תֵּלֵךְ בְּדֶרֶךְ אִתָּם מְנַע רַגְלְךָ מִנְּתִיבָתָם
- Jób 38:20: כִּי תִקָּחֶנּוּ אֶל גְּבוּלוֹ וְכִי תָבִין נְתִיבוֹת בֵּיתוֹ
- Jób 30:13: נָתְסוּ נְתִיבָתִי לְהַוָּתִי יֹעִילוּ לֹא עֹזֵר לָמוֹ
- Jób 19:8: אָרְחִי גָדַר וְלֹא אֶעֱבוֹר וְעַל נְתִיבוֹתַי חֹשֶׁךְ יָשִׂים
- Sir 3:9: גָּדַר דְּרָכַי בְּגָזִית נְתִיבֹתַי עִוָּה

**Sefaria (tévedhet):** nincs

## Tf029369bcdf4 (H0652 אֹ֫פֶל)

> **Az előző szakasz vége:** …אֹ֫פֶל noun masculine Job 3:6 darkness, gloom (only in poetry) -א׳ always absolute —

> **Szakasz:** darkness,, of night Psa 91:6 (opposed to צָֽהֳרַיִם deep in the earth,אֶבֶן א׳ Job 28:3 ⟦HELY⟧ darkness, gloom of underworld 10:22 (twice in verse) (|| צַלְמָוֶת עֵיפָפָה׳א חשֶׁח אֶרֶץ); personified 3:6 that night — let darkness take it יִקָּחֵהוּ א׳; figurative of spiritual darkness Isa 29:18 (|| חשֵׁח); of secrecy, treachery Psa 11:2.

> **A következő szakasz eleje:** 2 especially figurative of calamity, Job 23:17 (|| ך חשׁ q. v.), 30:26 (opposed to אוֺר ).…

- A: `(|| חשֶׁךְ, צַלְמָוֶת);`
- B: `(|| צַלְמָוֶת חשֶׁח);`

**Versek (TAHOT):**

- Jób 28:3: קֵץ שָׂם לַחֹשֶׁךְ וּלְכָל תַּכְלִית הוּא חוֹקֵר אֶבֶן אֹפֶל וְצַלְמָוֶת
- Jób 10:22: אֶרֶץ עֵיפָתָה כְּמוֹ אֹפֶל צַלְמָוֶת וְלֹא סְדָרִים וַתֹּפַע כְּמוֹ אֹפֶל
- Zsolt 91:6: מִדֶּבֶר בָּאֹפֶל יַהֲלֹךְ מִקֶּטֶב יָשׁוּד צָהֳרָיִם
- Jób 3:6: הַלַּיְלָה הַהוּא יִקָּחֵהוּ אֹפֶל אַל יִחַדְּ בִּימֵי שָׁנָה בְּמִסְפַּר יְרָחִים אַל יָבֹא

**Sefaria (tévedhet):** of night ψ 91:6 (opp. צָֽהֳרָֽיִם); deep in the earth, אֶבֶן א׳ Jb 28:3 (‖ חֹשֶׁךְ, צַלְמָוֶת); darkness, gloom of underworld Jb 10:22(×2) (‖ אֶרֶץ חֹשֶׁךְ, א׳ עֵיפָפָה, צַלְמָוֶת); personif

## T4b29c5c9c9d6 (H5186 נָטָה)

> **Az előző szakasz vége:** …usually turn, incline, with accusative, in many senses:

> **Szakasz:** literally turn ass into (accusative) road Num 22:23 (JE); take aside 2Sam 3:27 (accusative of person + ⟦HELY⟧ 6:10 (accusative of thing + accusative = to) = 1Chr 13:13 (אֶל־); incline, turn jar of water Gen 24:14 (J; to give drink); intransitive only יַטּוּ עַל־ Amos 2:8 on garments taken in pledge they recline, and הַטּוּ מִנֵּי־אֹרַח Isa 30:11 turn aside, out of the path (i.e. do not interfere with us; || סוּרוּ מִנֵּי־דֶרֶךְ).

> **A következő szakasz eleje:** b. figurative, הַמַּטִּים עֲקַלְקַלּוֺתָם Psa 125:5 those turning aside their crooked (ways), i.e. making their ways crooked; compare (negative) Job 23:11.…

- A: `אֶלֿ),`
- B: `אֶל־),`

**Versek (TAHOT):**

- 2Sám 6:10: וְלֹא אָבָה דָוִד לְהָסִיר אֵלָיו אֶת אֲרוֹן יְהוָה עַל עִיר דָּוִד וַיַּטֵּהוּ דָוִד בֵּית עֹבֵד אֱדוֹם הַגִּתִּי
- 2Sám 3:27: וַיָּשָׁב אַבְנֵר חֶבְרוֹן וַיַּטֵּהוּ יוֹאָב אֶל תּוֹךְ הַשַּׁעַר לְדַבֵּר אִתּוֹ בַּשֶּׁלִי וַיַּכֵּהוּ שָׁם הַחֹמֶשׁ וַיָּמָת בְּדַם עֲשָׂה אֵל אָחִיו
- 1Krón 13:13: וְלֹא הֵסִיר דָּוִיד אֶת הָאָרוֹן אֵלָיו אֶל עִיר דָּוִיד וַיַּטֵּהוּ אֶל בֵּית עֹבֵד אֱדֹם הַגִּתִּי
- 4Móz 22:23: וַתֵּרֶא הָאָתוֹן אֶת מַלְאַךְ יְהוָה נִצָּב בַּדֶּרֶךְ וְחַרְבּוֹ שְׁלוּפָה בְּיָדוֹ וַתֵּט הָאָתוֹן מִן הַדֶּרֶךְ וַתֵּלֶךְ בַּשָּׂדֶה וַיַּךְ בִּלְעָם אֶת הָאָתוֹן לְהַטֹּתָהּ הַדָּרֶךְ
- 1Móz 24:14: וְהָיָה הַנַּעֲרָ אֲשֶׁר אֹמַר אֵלֶיהָ הַטִּי נָא כַדֵּךְ וְאֶשְׁתֶּה וְאָמְרָה שְׁתֵה וְגַם גְּמַלֶּיךָ אַשְׁקֶה אֹתָהּ הֹכַחְתָּ לְעַבְדְּךָ לְיִצְחָק וּבָהּ אֵדַע כִּי עָשִׂיתָ חֶסֶד עִם אֲדֹנִי

**Sefaria (tévedhet):** acc.) road Nu 22:23 (JE); take aside 2 S 3:27 (acc. pers. + אֶל־), 6:10 (acc. rei + acc. = to) = 1 Ch 13:13 (אֶל־); incline, turn jar of water

## T732bb6548eb8 (H7530 רֶ֫צֶף)

> **Az előző szakasz vége:** …H7530. Retseph

> **Szakasz:** רֶ֫צֶף proper name, of a location conquered by Assyr. (Assyrian ⟦HELY⟧ COT^2Kin 19:12 Schr^KGF 167 Dl^Pa 297; probably = Ρ̓ησάφα Ptol^see 18); — 19:12 = Isa 37:12, Ραφε(ι)ς, Ραφεθ; modern Ruƒâfa, between Palmyra and the Euphrates Dl^l.c. Peters^Nippur i. 105.

- A: `Raṣappa,`
- B: `Raƒappa,`

**Versek (TAHOT):**

- 2Kir 19:12: הַהִצִּילוּ אֹתָם אֱלֹהֵי הַגּוֹיִם אֲשֶׁר שִׁחֲתוּ אֲבוֹתַי אֶת גּוֹזָן וְאֶת חָרָן וְרֶצֶף וּבְנֵי עֶדֶן אֲשֶׁר בִּתְלַאשָּׂר
- Ézs 37:12: הַהִצִּילוּ אוֹתָם אֱלֹהֵי הַגּוֹיִם אֲשֶׁר הִשְׁחִיתוּ אֲבוֹתַי אֶת גּוֹזָן וְאֶת חָרָן וְרֶצֶף וּבְנֵי עֶדֶן אֲשֶׁר בִּתְלַשָּׂר

**Sefaria (tévedhet):** nincs

## T4583307793f9 (H2437 חִירָה)

> **Az előző szakasz vége:** …H2437. Chirah

> **Szakasz:** ⟦HELY⟧ proper name, masculine (√ חור but meaning dubious) an Adullamite, friend of Judah Gen 38:1, 12 (both J), ᵐ5 Ειρας.

> **A következő szakasz eleje:** חוּרָם see חִירָם below אחה אַח, above.…

- A: `חִירָה`
- B: `הִירָה`

**Versek (TAHOT):**

- 1Móz 38:1: וַיְהִי בָּעֵת הַהִוא וַיֵּרֶד יְהוּדָה מֵאֵת אֶחָיו וַיֵּט עַד אִישׁ עֲדֻלָּמִי וּשְׁמוֹ חִירָה

**Sefaria (tévedhet):** nincs

## T2941095124a1 (H2335 חוֹזַי)

> **Az előző szakasz vége:** …H2335. Chozay

> **Szakasz:** ⟦HELY⟧ 33:19 see below חזה.

> **A következő szakasz eleje:** חוח (√ of following, meaning dubious).…

- A: `חוֺזָ֑י2Chr`
- B: `חוֺזָ֑י 2Chr`

**Versek (TAHOT):**

- 2Krón 33:19: וּתְפִלָּתוֹ וְהֵעָתֶר לוֹ וְכָל חַטָּאתוֹ וּמַעְלוֹ וְהַמְּקֹמוֹת אֲשֶׁר בָּנָה בָהֶם בָּמוֹת וְהֶעֱמִיד הָאֲשֵׁרִים וְהַפְּסִלִים לִפְנֵי הִכָּנְעוֹ הִנָּם כְּתוּבִים עַל דִּבְרֵי חוֹזָי

**Sefaria (tévedhet):** חוֹזָ֑י 2 Ch 33:19 v. sub חזה

## T6f8bb19c396d (H1036 בֵּית לְעַפְרָה)

> **Az előző szakasz vége:** …בֵּית מִלּוֺא see מִלּוֺא below מלא.

> **Szakasz:** ⟦HELY⟧ see בֵּית בַּעַל מְעוֺן above

- A: `מְעוֺן בֵּית`
- B: `בֵּית מְעוֺן`

**Versek (TAHOT):**

- Mik 1:10: בְּגַת אַל תַּגִּידוּ בָּכוֹ אַל תִּבְכּוּ בְּבֵית לְעַפְרָה עָפָר הִתְפַּלָּשִׁי

**Sefaria (tévedhet):** nincs

## T51609b1caee1 (H7112 קָצַץ)

> **Az előző szakasz vége:** …H7112. qatsats

> **Szakasz:** [קָצַץ] verb cut off (Late Hebrew id., also קֵץ end; Assyrian ⟦HELY⟧ hew off, cut off, ‡iƒƒatu, boundary stone, Belser^BAS ii. 120, 139, compare Hilpr^Assyriaca i. 12; Arabic قَصَّ cut, clip, cut off; Aramaic קְצַץ, cut off, קִיצָּא, end);-

> **A következő szakasz eleje:** Qal Perfect2masculine singular consecutive וְקַצֹּתָה Deut 25:12 (accusative כַּפָּהּ); Participle pass plural construct קְצוּצֵי פֵאָה Jer 9:25; 25:23; 49:32 (see פֵּאָה 1).…

- A: `‡aƒâƒu,`
- B: `ḳaṣâṣu,`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** קָצַץ vb. cut off (NH id., also קֵץ end; Assyrian ḳaṣâṣu, hew off, cut off, kiṣṣatu, boundry-stone, Belser BAS ii. 120, 139, cf. Hilpr

## T237284af2fa9 (H0006 אָבַד)

> **Az előző szakasz vége:** …אָבַד verb perish (MI אבד, Assyrian abâtu Dl^W 184 Aramaic אֲבַד, ). —

> **Szakasz:** Perfect א׳ Num 21:30 +; אָֽבְדוּ Psa 10:16 + (+ Ezek 6:3 ᵐ5 Co) etc.; Imperfect יאֹבַד Job 3:3; Jer 4:9; יאֹבֵ֑דּ Job 20:7 2t.; 3 feminine singular תּאֹבַד Deut ⟦HELY⟧ תּאֹבֵ֑ד Job 8:13 3t.; יאֹבְדוּ Judg 5:31 3t.; יאֹבֵ֑דוּ Job 4:9 +; 3 feminine plural וַתּאֹבַדְנָה 1Sam 9:3; תּאֹבֵדוּן Deut 4:26 +; נאֹבֵ֑ד Jonah 1:6; 3:9; נאֹבְדָה 1:14, etc.; Infinitive absolute אָבדֹ Deut 4:26 2t.; construct אֲבדֹ 7:20; Prov 11:10; אֲבָדְךָ Deut 28:20; אָבְדֶ֑ךָ 28:22; אֲבָדְכֶם Josh 23:13; אָבְדָם Obadiah 12; Prov 28:28; Participle אוֺבֵד Deut 26:5 + 7:t.; construct אֹבַד 32:28 (before ע ? see Di. Bö^§ 378); etc.

> **A következő szakasz eleje:** 1 perish, die, of individuals (mostly late) Numbers 17:27 (|| נוע & (v.Numbers 17:28) מות, (also Deut 26:5 ? compare below) Jonah 1:6, 14; Job 31:19; compare 29:13; Prov 31:6; Est 4:14, 16 (twice in v…

- A: `22:3-4t.;`
- B: `22:3 4t.;`

**Versek (TAHOT):**

- 5Móz 22:3: וְכֵן תַּעֲשֶׂה לַחֲמֹרוֹ וְכֵן תַּעֲשֶׂה לְשִׂמְלָתוֹ וְכֵן תַּעֲשֶׂה לְכָל אֲבֵדַת אָחִיךָ אֲשֶׁר תֹּאבַד מִמֶּנּוּ וּמְצָאתָהּ לֹא תוּכַל לְהִתְעַלֵּם
- Jób 8:13: כֵּן אָרְחוֹת כָּל שֹׁכְחֵי אֵל וְתִקְוַת חָנֵף תֹּאבֵד
- Bír 5:31: כֵּן יֹאבְדוּ כָל אוֹיְבֶיךָ יְהוָה וְאֹהֲבָיו כְּצֵאת הַשֶּׁמֶשׁ בִּגְבֻרָתוֹ וַתִּשְׁקֹט הָאָרֶץ אַרְבָּעִים שָׁנָה
- Jób 20:7: כְּגֶלֲלוֹ לָנֶצַח יֹאבֵד רֹאָיו יֹאמְרוּ אַיּוֹ
- Jer 4:9: וְהָיָה בַיּוֹם הַהוּא נְאֻם יְהוָה יֹאבַד לֵב הַמֶּלֶךְ וְלֵב הַשָּׂרִים וְנָשַׁמּוּ הַכֹּהֲנִים וְהַנְּבִיאִים יִתְמָהוּ
- Jób 4:9: מִנִּשְׁמַת אֱלוֹהַ יֹאבֵדוּ וּמֵרוּחַ אַפּוֹ יִכְלוּ

**Sefaria (tévedhet):** 3:3 Je 4:9; יֹאבֵ֑ד Jb 20:7 + 2 times; 3 fs. תֹּאבַד Dt 22:3 + 4 times; תֹּאבֵ֑ד Jb 8:13 + 3 times; יֹאבְדוּ Ju 5:31 + 3 times; יֹאבֵ֑דוּ

## Tec85238a6441 (H7563 רָשָׁע)

> **Az előző szakasz vége:** …רָשָׁע adjective wicked, criminal; — absolute ר׳ Gen 18:23 +; plural רְשָׁעִים Isa 13:11 +; construct רִשְׁעֵי Psa 75:9 3t. feminine singular רְשָׁעָה Ezek 3:18 (strike out Co), 3:19 (רָשָׁע Co); —

> **Szakasz:** usually as substantive, one guilty of crime, deserving punishment; sometimes also wicked; opposed to צַדִּיק; רָשָׁע Exod 2:13; 23:1 (E), Deut 25:2; Prov 17:23; 18:5; 25:5; Job 9:22, 24; collective Gen 18:23, 25 (twice in verse) (J) Micah 6:10; Prov 3:33; 28:4, רשׁעים 1Sam 24:14; Jer 5:26; Prov 19:28; 20:26; 29:12, אנשׁים רשׁעים 2Sam 4:11 (murderers), רָשָׁע לָמוּת Num 35:31 (P) guilty of death, מוֺשֵׁל ר׳ Prov 28:15, compare 29:2, הִצְדִּיק ר׳ Exod 23:7 (E) Isa 5:23; Prov 17:15; הִרְשִׁיעַ ר׳ Deut 25:1; 1Kin 8:32 = השׁיב ⟦HELY⟧ 6:23; אמר לר׳ צַדִּיק Prov 24:24.

> **A következő szakasz eleje:** 2 guilty of hostility to God or his people, wicked enemies: רשׁע singular Psa 17:13 6t. Psalms; Isa 26:10; collective Psa 9:6; 9:17; 10:2 6t. Psalms; Isa 11:4; Hab 3:13; רשׁעים Psa 3:8; 7:10; 9:18 5t. P…

- A: `לְרָשָׁע 2Chr`
- B: `לְרָשָׁע2Chr`

**Versek (TAHOT):**

- 2Krón 6:23: וְאַתָּה תִּשְׁמַע מִן הַשָּׁמַיִם וְעָשִׂיתָ וְשָׁפַטְתָּ אֶת עֲבָדֶיךָ לְהָשִׁיב לְרָשָׁע לָתֵת דַּרְכּוֹ בְּרֹאשׁוֹ וּלְהַצְדִּיק צַדִּיק לָתֶת לוֹ כְּצִדְקָתוֹ
- 1Kir 8:32: וְאַתָּה תִּשְׁמַע הַשָּׁמַיִם וְעָשִׂיתָ וְשָׁפַטְתָּ אֶת עֲבָדֶיךָ לְהַרְשִׁיעַ רָשָׁע לָתֵת דַּרְכּוֹ בְּרֹאשׁוֹ וּלְהַצְדִּיק צַדִּיק לָתֶת לוֹ כְּצִדְקָתוֹ
- 5Móz 25:1: כִּי יִהְיֶה רִיב בֵּין אֲנָשִׁים וְנִגְּשׁוּ אֶל הַמִּשְׁפָּט וּשְׁפָטוּם וְהִצְדִּיקוּ אֶת הַצַּדִּיק וְהִרְשִׁיעוּ אֶת הָרָשָׁע
- Péld 24:24: אֹמֵר לְרָשָׁע צַדִּיק אָתָּה יִקְּבֻהוּ עַמִּים יִזְעָמוּהוּ לְאֻמִּים
- Péld 17:15: מַצְדִּיק רָשָׁע וּמַרְשִׁיעַ צַדִּיק תּוֹעֲבַת יְהוָה גַּם שְׁנֵיהֶם
- Ézs 5:23: מַצְדִּיקֵי רָשָׁע עֵקֶב שֹׁחַד וְצִדְקַת צַדִּיקִים יָסִירוּ מִמֶּנּוּ

**Sefaria (tévedhet):** 5:23; Pr 17:15; הִרְשִׁעַ ר׳ Dt 25:1 1 K 8:32 = השׁיב לְרָשָׁע 2 Ch 6:23; אמר לר׳ צַדִּיק Pr 24:24. 2. guilty of hostility to

## T1213dad58f9a (H3814 לָאט)

> **Az előző szakasz vége:** …לָאט Judg 4:21, etc., see לוּט.

> **Szakasz:** ⟦HELY⟧ noun [masculine] secrecy, mystery; — absolute לָט 1Sam 18:22 2t., לָאט Judg 4:21; plural suffix לָטֵיהֶם Exod 7:22 2t.; לַהֲטֵיהֶם 7:11; — always with ׃בְּ

> **A következő szakasz eleje:** 1 בַּלָּט = secretly 1Sam 18:22; 24:5; Ruth 3:7; so בַּלָּאט Judg 4:21.…

- A: `לָאט לָּט,`
- B: `לָט, לָאט`

**Versek (TAHOT):**

- 1Sám 18:22: וַיְצַו שָׁאוּל אֶת עֲבָדָיו דַּבְּרוּ אֶל דָּוִד בַּלָּט לֵאמֹר הִנֵּה חָפֵץ בְּךָ הַמֶּלֶךְ וְכָל עֲבָדָיו אֲהֵבוּךָ וְעַתָּה הִתְחַתֵּן בַּמֶּלֶךְ
- Bír 4:21: וַתִּקַּח יָעֵל אֵשֶׁת חֶבֶר אֶת יְתַד הָאֹהֶל וַתָּשֶׂם אֶת הַמַּקֶּבֶת בְּיָדָהּ וַתָּבוֹא אֵלָיו בַּלָּאט וַתִּתְקַע אֶת הַיָּתֵד בְּרַקָּתוֹ וַתִּצְנַח בָּאָרֶץ וְהוּא נִרְדָּם וַיָּעַף וַיָּמֹת
- 2Móz 7:22: וַיַּעֲשׂוּ כֵן חַרְטֻמֵּי מִצְרַיִם בְּלָטֵיהֶם וַיֶּחֱזַק לֵב פַּרְעֹה וְלֹא שָׁמַע אֲלֵהֶם כַּאֲשֶׁר דִּבֶּר יְהוָה

**Sefaria (tévedhet):** nincs

## T6fdcb1d08b9c (H2177 זַן)

> **Az előző szakasz vége:** …H2177. zan

> **Szakasz:** זַן noun [masculine] (late) kind, sort (Aramaic […], זַן √ dubious; compare De Psa 144:13) — מִזַּן אֶל זַן 144:13 from kind to kind, i.e. all sorts, kinds; plural ⟦HELY⟧ 16:14 (various) sorts.

> **A következő szakasz eleje:** זנב (√ of following; meaning unknown).…

- A: `וּזְנִים 2Chr`
- B: `וּזְנִים2Chr`

**Versek (TAHOT):**

- 2Krón 16:14: וַיִּקְבְּרֻהוּ בְקִבְרֹתָיו אֲשֶׁר כָּרָה לוֹ בְּעִיר דָּוִיד וַיַּשְׁכִּיבֻהוּ בַּמִּשְׁכָּב אֲשֶׁר מִלֵּא בְּשָׂמִים וּזְנִים מְרֻקָּחִים בְּמִרְקַחַת מַעֲשֶׂה וַיִּשְׂרְפוּ לוֹ שְׂרֵפָה גְּדוֹלָה עַד לִמְאֹד
- Zsolt 144:13: מְזָוֵינוּ מְלֵאִים מְפִיקִים מִזַּן אֶל זַן צֹאונֵנוּ מַאֲלִיפוֹת מְרֻבָּבוֹת בְּחוּצוֹתֵינוּ

**Sefaria (tévedhet):** מִזַּן אֶל זַן ψ 144:13 from kind to kind, i.e. all sorts, kinds; pl. וּזְנִים 2 Ch 16:14 (various) sorts

## T6ba995eaf599 (H7043 קָלַל)

> **Az előző szakasz vége:** …H7043. qalal

> **Szakasz:** [קָלַל] verb be slight, swift, trifling (probably originally be light; Late Hebrew [קָלַל], קִלֵּל קַל,=Biblical Hebrew; Assyrian ⟦HELY⟧ II. despise, dishonour; so Tel Amarna (apparently Canaanism); Arabic قَلَّ be small, scanty; Sabean קללם scanty Hal 143.8f. (compare Fell^ZMG liv (1900), 246); Ethiopic ቀለለ be light, Small, easy; II. despise; Targum קְלַל, Syriac […] = Biblical Hebrew; also (see

> **A következő szakasz eleje:** Pilpel, etc.) Arabic قَلْقَلَ shake, […]: vibrate, whirl (of sword), : see be shaken; — Schw^ZAW xi (1891), 170 ff. thinks shake original, see מַקֵּל); —…

- A: `ḳalâlu`
- B: `‡alâlu`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** be slight, swift, trifling (prob. orig. be light; NH [קָלַל], קַל, קִלֵּל = BH; Assyrian ḳalálu ii. despise, dishonour; so Tel Am (appar. Canaanism); Arabic قَلَّ be small, scanty

## T211acaf74f3b (H4677 מְצֹבָיָה)

> **Az előző szakasz vége:** …ceding proper name seems to call for adjective, of a people, but form not suitable, and possibly derivation unknown; Be conjecture מִצֹּבָה, from ‚œba; ᵐ5 ὁ Μειναβεια, Μεσωβια, Μασαβια; ᵑ9 de Masobia.

> **Szakasz:** מְצָד, [מְצֹדָה], מְצֻדָה see ⟦HELY⟧

- A: `צוד.`
- B: `צור.`

**Versek (TAHOT):**

- 1Krón 11:47: אֱלִיאֵל וְעוֹבֵד וְיַעֲשִׂיאֵל הַמְּצֹבָיָה

**Sefaria (tévedhet):** nincs

## T05fbae281d19 (H3548 כֹּהֵן)

> **Az előző szakasz vége:** …, היה ל׳ לכהן 17:10, 12, 13; 18:4, 19; הַכֹּהֵן 18:6; 18:17; 18:18; 18:20; 18:24; 18:27. He was captured by the Danites, and he and his line became priests at Dan until the Exile, 18:19; 18:19; 18:30.

> **Szakasz:** Jeroboam עשׂה כהנים 1Kin 12:31 of those not מבני לוי, as כ׳ (הַ)בָּמוֺת priests of (the) high places 12:32; 13:2, 33 (twice in verse) = כ׳ ⟦HELY⟧ 11:15; Amaziah (of this class) was כ׳ בית־אל Amos 7:10; see also 2Chr 13:9; called by Chronicler כ׳ לְלֹא אלהים 13:9; yet Hosea rebukes them as priests of י׳ Hosea 4:4, 9; 5:1; 6:9; at the Exile they were deported by the Assyrians 2Kin 17:27-28,.

> **A következő szakasz eleje:** c. the people imported into Samaria made some of themselves כ׳ במות to worship י׳ the God of the land 2Kin 17:32.…

- A: `לבמות 2Chr`
- B: `לבמות2Chr`

**Versek (TAHOT):**

- 2Krón 11:15: וַיַּעֲמֶד לוֹ כֹּהֲנִים לַבָּמוֹת וְלַשְּׂעִירִים וְלָעֲגָלִים אֲשֶׁר עָשָׂה
- 1Kir 13:2: וַיִּקְרָא עַל הַמִּזְבֵּחַ בִּדְבַר יְהוָה וַיֹּאמֶר מִזְבֵּחַ מִזְבֵּחַ כֹּה אָמַר יְהוָה הִנֵּה בֵן נוֹלָד לְבֵית דָּוִד יֹאשִׁיָּהוּ שְׁמוֹ וְזָבַח עָלֶיךָ אֶת כֹּהֲנֵי הַבָּמוֹת הַמַּקְטִרִים עָלֶיךָ וְעַצְמוֹת אָדָם יִשְׂרְפוּ עָלֶיךָ
- 1Kir 12:32: וַיַּעַשׂ יָרָבְעָם חָג בַּחֹדֶשׁ הַשְּׁמִינִי בַּחֲמִשָּׁה עָשָׂר יוֹם לַחֹדֶשׁ כֶּחָג אֲשֶׁר בִּיהוּדָה וַיַּעַל עַל הַמִּזְבֵּחַ כֵּן עָשָׂה בְּבֵית אֵל לְזַבֵּחַ לָעֲגָלִים אֲשֶׁר עָשָׂה וְהֶעֱמִיד בְּבֵית אֵל אֶת כֹּהֲנֵי הַבָּמוֹת אֲשֶׁר עָשָׂה
- Ámós 7:10: וַיִּשְׁלַח אֲמַצְיָה כֹּהֵן בֵּית אֵל אֶל יָרָבְעָם מֶלֶךְ יִשְׂרָאֵל לֵאמֹר קָשַׁר עָלֶיךָ עָמוֹס בְּקֶרֶב בֵּית יִשְׂרָאֵל לֹא תוּכַל הָאָרֶץ לְהָכִיל אֶת כָּל דְּבָרָיו
- 2Krón 13:9: הֲלֹא הִדַּחְתֶּם אֶת כֹּהֲנֵי יְהוָה אֶת בְּנֵי אַהֲרֹן וְהַלְוִיִּם וַתַּעֲשׂוּ לָכֶם כֹּהֲנִים כְּעַמֵּי הָאֲרָצוֹת כָּל הַבָּא לְמַלֵּא יָדוֹ בְּפַר בֶּן בָּקָר וְאֵילִם שִׁבְעָה וְהָיָה כֹהֵן לְלֹא אֱלֹהִים
- 1Kir 12:31: וַיַּעַשׂ אֶת בֵּית בָּמוֹת וַיַּעַשׂ כֹּהֲנִים מִקְצוֹת הָעָם אֲשֶׁר לֹא הָיוּ מִבְּנֵי לֵוִי

**Sefaria (tévedhet):** high places 1 K 12:32; 13:2, 33(×2) = כ׳ לבמות 2 Ch 11:15; Amaziah (of this class) was כ׳ בית־אל Am 7:10; v. also 2 Ch 13:9

## Tfe28c32703c5 (H2076 זָבַח)

> **Az előző szakasz vége:** …slaughter in divine judgment Ezek 39:17-19 with accusative זִבְחִי (Gog and Magog as feast for vultures), 1Kin 13:2; 2Kin 23:20 (priests of high-places on their own altars).

> **Szakasz:** Perfect זִבַּח2Chr 33:22, זִבְּחוּ Psa 106:38, זִבֵּ֑חוּ Hosea 12:12; Imperfect יְזַבֵּחַ Hab 1:16, יְזַבֵּ֑חוּ Hosea 4:13-14, 11:2 (7 t. Imperfect); Infinitive construct לְזַבֵּחַ 1Kin 12:32; Participle מְזַבֵּחַ 3:3, plural ⟦HELY⟧ 5:6 8t., מְזַבְּחוֺת 1Kin 11:8; — sacrifice,

> **A következő szakasz eleje:** 1 of the abundant sacrifices made to Yahweh by Solomon 1Kin 8:5 2Chr 5:6, and Hezekiah 30:22, and probably intensive; but…

- A: `מְזַבְּחִים 2Chr`
- B: `מְזַבְּחִים2Chr`

**Versek (TAHOT):**

- 2Krón 5:6: וְהַמֶּלֶךְ שְׁלֹמֹה וְכָל עֲדַת יִשְׂרָאֵל הַנּוֹעָדִים עָלָיו לִפְנֵי הָאָרוֹן מְזַבְּחִים צֹאן וּבָקָר אֲשֶׁר לֹא יִסָּפְרוּ וְלֹא יִמָּנוּ מֵרֹב
- 1Kir 3:3: וַיֶּאֱהַב שְׁלֹמֹה אֶת יְהוָה לָלֶכֶת בְּחֻקּוֹת דָּוִד אָבִיו רַק בַּבָּמוֹת הוּא מְזַבֵּחַ וּמַקְטִיר
- 1Kir 11:8: וְכֵן עָשָׂה לְכָל נָשָׁיו הַנָּכְרִיּוֹת מַקְטִירוֹת וּמְזַבְּחוֹת לֵאלֹהֵיהֶן
- 1Kir 12:32: וַיַּעַשׂ יָרָבְעָם חָג בַּחֹדֶשׁ הַשְּׁמִינִי בַּחֲמִשָּׁה עָשָׂר יוֹם לַחֹדֶשׁ כֶּחָג אֲשֶׁר בִּיהוּדָה וַיַּעַל עַל הַמִּזְבֵּחַ כֵּן עָשָׂה בְּבֵית אֵל לְזַבֵּחַ לָעֲגָלִים אֲשֶׁר עָשָׂה וְהֶעֱמִיד בְּבֵית אֵל אֶת כֹּהֲנֵי הַבָּמוֹת אֲשֶׁר עָשָׂה
- Hós 11:2: קָרְאוּ לָהֶם כֵּן הָלְכוּ מִפְּנֵיהֶם לַבְּעָלִים יְזַבֵּחוּ וְלַפְּסִלִים יְקַטֵּרוּ ן
- Hós 4:13: עַל רָאשֵׁי הֶהָרִים יְזַבֵּחוּ וְעַל הַגְּבָעוֹת יְקַטֵּרוּ תַּחַת אַלּוֹן וְלִבְנֶה וְאֵלָה כִּי טוֹב צִלָּהּ עַל כֵּן תִּזְנֶינָה בְּנוֹתֵיכֶם וְכַלּוֹתֵיכֶם תְּנָאַפְנָה

**Sefaria (tévedhet):** S 15:12; Pt. act. זֹבֵחַ Ex 13:15 + 8 times, זוֹבֵחַ Is 66:3, pl. זֹבְחִים Lv 17:5 + (20 times Pt.)— I. slaughter for sacrifice 1. c. acc. of a. kind

## T4d181bd2e4e4 (H7639 שְׂבָכָה)

> **Az előző szakasz vége:** …probably window-lattice 2Kin 1:2.

> **Szakasz:** net-ornament on pillars, 1Kin 7:17 (twice in verse) **(for שׁבעה) Bö Th Sta Klo Kmp Benz Kit Bur; (omitted by ᵐ5 Kit Benz), 7:18; 20(corrupt, compare Kit Benz), ⟦HELY⟧ 2Chr 4:12-13, (twice in verse); 2Kin 25:17 (twice in verse) || Jer 52:22-23,.

> **A következő szakasz eleje:** 3 network, toils, for catching animals (figurative) Job 18:8 (+ צַמִּים פַּךְ, רֶשֶׁת,).…

- A: `V:41; V:42; V:42;`
- B: `7:41; 7:42 (twice in verse);`

**Versek (TAHOT):**

- 2Krón 4:12: עַמּוּדִים שְׁנַיִם וְהַגֻּלּוֹת וְהַכֹּתָרוֹת עַל רֹאשׁ הָעַמּוּדִים שְׁתָּיִם וְהַשְּׂבָכוֹת שְׁתַּיִם לְכַסּוֹת אֶת שְׁתֵּי גֻּלּוֹת הַכֹּתָרוֹת אֲשֶׁר עַל רֹאשׁ הָעַמּוּדִים
- 1Kir 7:18: וַיַּעַשׂ אֶת הָעַמּוּדִים וּשְׁנֵי טוּרִים סָבִיב עַל הַשְּׂבָכָה הָאֶחָת לְכַסּוֹת אֶת הַכֹּתָרֹת אֲשֶׁר עַל רֹאשׁ הָרִמֹּנִים וְכֵן עָשָׂה לַכֹּתֶרֶת הַשֵּׁנִית
- 2Kir 25:17: שְׁמֹנֶה עֶשְׂרֵה אַמָּה קוֹמַת הָעַמּוּד הָאֶחָד וְכֹתֶרֶת עָלָיו נְחֹשֶׁת וְקוֹמַת הַכֹּתֶרֶת שָׁלֹשׁ אַמּוֹת וּשְׂבָכָה וְרִמֹּנִים עַל הַכֹּתֶרֶת סָבִיב הַכֹּל נְחֹשֶׁת וְכָאֵלֶּה לַעַמּוּד הַשֵּׁנִי עַל הַשְּׂבָכָה
- Jer 52:22: וְכֹתֶרֶת עָלָיו נְחֹשֶׁת וְקוֹמַת הַכֹּתֶרֶת הָאַחַת חָמֵשׁ אַמּוֹת וּשְׂבָכָה וְרִמּוֹנִים עַל הַכּוֹתֶרֶת סָבִיב הַכֹּל נְחֹשֶׁת וְכָאֵלֶּה לַעַמּוּד הַשֵּׁנִי וְרִמּוֹנִים

**Sefaria (tévedhet):** 1:2. 2. net-ornament on pillars, 1 K 7:17(×2) (om. 𝔊 Kit Benz), v 18, 20 (crpt., (cf. Kit Benz), v 41, 42(×2) 2 Ch 4:12, 13(×2

## T670bc700447a (H5766 עָ֫וֶל)

> **Az előző szakasz vége:** …hteousness, wrong; — ע׳ Psa 37:1 24t., + 1. עוֺלָה Isa 61:8 (read probably עַוְלָה); עַוְלָ֫תָה Psa 125:3; Psalm 92:16 (Qr) + 2 t.; עֹלָ֫תָה Psalm 92:16 (Kt) Job 5:16; plural עוֺלוֺת Psa 58:3; 64:7; —

> **Szakasz:** violent deeds of injustice, בְּנֵי עַוְלָה 2Sam 3:34; 7:10 = 1Chr 17:9; ⟦HELY⟧ Psa 89:23, compare בְּנֵי עַלְוָה Hosea 10:9 (read עַוְלָה Now); אישׁ מרמה וע׳ Psa 43:1; בע׳ Isa 61:8; || דַּם Micah 3:10; Hab 2:12; עשׂה ע׳ Psa 37:1; Zeph 3:5, 13; פעל ע׳ Psa 58:3; 119:3; Job 36:23; שׁלח בע׳ ידים Psa 125:3.

> **A következő szakasz eleje:** 2 injustice of speech: דבּר ע׳ Job 13:7; 27:4; לשׁונכם ע׳ תהגה Isa 59:3; בלשׁוני ע׳ Job 6:30; ע׳ בשׂפה נמצא לא Mal 2:6; ע׳ קפצה פיה Psa 107:42; Job 5:16.…

- A: `בֶּן־ע׳`
- B: `׳בֶּןעֿ`

**Versek (TAHOT):**

- Zsolt 89:23: לֹא יַשִּׁא אוֹיֵב בּוֹ וּבֶן עַוְלָה לֹא יְעַנֶּנּוּ
- 1Krón 17:9: וְשַׂמְתִּי מָקוֹם לְעַמִּי יִשְׂרָאֵל וּנְטַעְתִּיהוּ וְשָׁכַן תַּחְתָּיו וְלֹא יִרְגַּז עוֹד וְלֹא יוֹסִיפוּ בְנֵי עַוְלָה לְבַלֹּתוֹ כַּאֲשֶׁר בָּרִאשׁוֹנָה
- 2Sám 7:10: וְשַׂמְתִּי מָקוֹם לְעַמִּי לְיִשְׂרָאֵל וּנְטַעְתִּיו וְשָׁכַן תַּחְתָּיו וְלֹא יִרְגַּז עוֹד וְלֹא יֹסִיפוּ בְנֵי עַוְלָה לְעַנּוֹתוֹ כַּאֲשֶׁר בָּרִאשׁוֹנָה
- 2Sám 3:34: יָדֶךָ לֹא אֲסֻרוֹת וְרַגְלֶיךָ לֹא לִנְחֻשְׁתַּיִם הֻגָּשׁוּ כִּנְפוֹל לִפְנֵי בְנֵי עַוְלָה נָפָלְתָּ וַיֹּסִפוּ כָל הָעָם לִבְכּוֹת עָלָיו
- Hós 10:9: מִימֵי הַגִּבְעָה חָטָאתָ יִשְׂרָאֵל שָׁם עָמָדוּ לֹא תַשִּׂיגֵם בַּגִּבְעָה מִלְחָמָה עַל בְּנֵי עַלְוָה
- Zsolt 43:1: שָׁפְטֵנִי אֱלֹהִים וְרִיבָ הרִיבִי מִגּוֹי לֹא חָסִיד מֵאִישׁ מִרְמָה וְעַוְלָה תְפַלְּטֵנִי

**Sefaria (tévedhet):** nincs

## Ta16a0265244b (H6381 פָּלָא)

> **Az előző szakasz vége:** …do a hard or difficult thing: הפ׳ נֶדֶר (לִנְדֹּר) make a hard vow Lev 27:2; Num 6:2 (compare Pi`el).

> **Szakasz:** make wonderful, do wondrously: of God, הפ׳ מַכּוֺת make plagues wonderful (exceptional), Deut 28:59; הפ׳ עֵצָה Isa 28:29 make counsel wondrous, 29:14 do wonderfully with people, + הַפְלֵא וָפֶלֶא; עשׂה עמכם לה׳ Joel 2:26 dealt with you doing wondrously; הפ׳ חַסְדּוֺ לִי Psa 31:22; הפ׳ ⟦HELY⟧ 26:15 did marvelously in receiving help; of the temple גָּדוֺל וְהַפְלֵא2:8 (Kö^Synt. § 318 e).

> **A következő szakasz eleje:** 3 of God, מַפְלִא לעשׂות Judg 13:19 working wonders in doing.…

- A: `לְהֵעָזֵר 2Chr`
- B: `לְהֵעָזֵר2Chr`

**Versek (TAHOT):**

- 2Krón 26:15: וַיַּעַשׂ בִּירוּשָׁלִַם חִשְּׁבֹנוֹת מַחֲשֶׁבֶת חוֹשֵׁב לִהְיוֹת עַל הַמִּגְדָּלִים וְעַל הַפִּנּוֹת לִירוֹא בַּחִצִּים וּבָאֲבָנִים גְּדֹלוֹת וַיֵּצֵא שְׁמוֹ עַד לְמֵרָחוֹק כִּי הִפְלִיא לְהֵעָזֵר עַד כִּי חָזָק
- Zsolt 31:22: בָּרוּךְ יְהוָה כִּי הִפְלִיא חַסְדּוֹ לִי בְּעִיר מָצוֹר
- Jóel 2:26: וַאֲכַלְתֶּם אָכוֹל וְשָׂבוֹעַ וְהִלַּלְתֶּם אֶת שֵׁם יְהוָה אֱלֹהֵיכֶם אֲשֶׁר עָשָׂה עִמָּכֶם לְהַפְלִיא וְלֹא יֵבֹשׁוּ עַמִּי לְעוֹלָם
- 2Krón 2:9: וּלְהָכִין לִי עֵצִים לָרֹב כִּי הַבַּיִת אֲשֶׁר אֲנִי בוֹנֶה גָּדוֹל וְהַפְלֵא

**Sefaria (tévedhet):** לה׳ Jo 2:26 dealt with you doing wondrously; הפ׳ חַסְדּוֹ לִי ψ 31:22; הפ׳ לְהֵעָזֵר 2 Ch 26:15 did marvellously in receiving help; of the temple גָּדוֹל וְהַפְלֵא 2 Ch

## Tc9e476b829a7 (H9008 ה)

> **Az előző szakasz vége:** …ncertain, Exod 2:7 הַאֵלֵךְ shall I go and call thee a nurse ? 1Sam 23:11 הֲיַסְגִּרֻנִי will the men of Keilah deliver me into his hand ? הֲיֵרֵד שָׁאוּל will Saul come down ? Job 1:8; and frequently.

> **Szakasz:** often in questions, expressed in a tone of surprise, or put rhetorically, to which a negative answer is expected (= Latin num ?): Gen 4:9 הֲשֹׁמֵר אָחִי אָנֹכִי Amos I my brother's keeper ? 18:17 shall I hide from Abraham that which I am about to do ? 30:2; 50:19; Num 11:23 a Deut 4:33 הֲשָׁמַע עַם֗֗֗ Did a people ever hear the voice of God speaking out of the midst of the fire, . . . and live ? 20:19 (read with ᵑ9 ᵑ6 ᵑ7 ᵐ5 Ew Ke Di etc. הֶאָדָם for הָאָדָם), 2Sam 7:5 ַהאַתָּה תִּבְנֶה־לִּי בַיִת (altered in 1Chr 17:4 to the negative ⟦HELY⟧ 2Kin 6:22 הַאֲשֶׁר שָׁבִיתָ ֗֗֗ those whom thou hast taken captive with thy sword and with thy bow, wilt thou smite ? Isa 28:24; 36:12; a 57:6; 58:5; Jer 15:12; 16:20; Amos 5:25; Psa 50:13; Job 8:11; 15:7-8, 11; 38:12, 16, 17, 22 etc.; before an infinitive absolute (Ew^§ 328 a) Jer 7:9; Job 40:2 and probably Micah 2:7 (read הֶאָמוֺר: ). After a protasis, הִנֵההֲ֗֗֗ Num 22:38; 2Kin 7:2, 19; Jer 32:27; Ezek 17:10; after הֵן Jer 3:1; Hag 2:12: compare after זוּלַי Gen 24:5; after אִם Job 14:14 אִם יָמוּת גֶּבֶר הֲיִחְיֶה a man dieth, shall he live ? Occasionally, one or more words precede הֲ (in the same clause) for special emphasis: 2Sam 7:7; Job 34:31 כִּי אֶל־אֵל הֶאָמַר for to God did one ever say. . .. Neh 13:27; Jer 22:15 (הֲלֹא), compare 23:26.

> **A következő szakasz eleje:** c. it is used in questions which, by seeming to make doubtful what cannot be denied, have the force of an impassioned or indignant affirmation: Gen 27:36 ('dubitantis speciem prae se fert Esavus, ut e…

- A: `לֹא אַתָּה תִּבְנֶה וג׳),`
- B: `וג תִּבְנֶה אַתָּה ׳לֹא),`

**Versek (TAHOT):**

- 2Kir 6:22: וַיֹּאמֶר לֹא תַכֶּה הַאֲשֶׁר שָׁבִיתָ בְּחַרְבְּךָ וּבְקַשְׁתְּךָ אַתָּה מַכֶּה שִׂים לֶחֶם וָמַיִם לִפְנֵיהֶם וְיֹאכְלוּ וְיִשְׁתּוּ וְיֵלְכוּ אֶל אֲדֹנֵיהֶם
- 1Krón 17:4: לֵךְ וְאָמַרְתָּ אֶל דָּוִיד עַבְדִּי כֹּה אָמַר יְהוָה לֹא אַתָּה תִּבְנֶה לִּי הַבַּיִת לָשָׁבֶת
- 2Sám 7:5: לֵךְ וְאָמַרְתָּ אֶל עַבְדִּי אֶל דָּוִד כֹּה אָמַר יְהוָה הַאַתָּה תִּבְנֶה לִּי בַיִת לְשִׁבְתִּי
- Ézs 28:24: הֲכֹל הַיּוֹם יַחֲרֹשׁ הַחֹרֵשׁ לִזְרֹעַ יְפַתַּח וִישַׂדֵּד אַדְמָתוֹ

**Sefaria (tévedhet):** nincs

## T8e0f74d9c622 (H5057 נָגִיד)

> **Az előző szakasz vége:** …H5057. nagid

> **Szakasz:** נָגִיד noun masculine leader (literally probably one in front), ruler, prince; — absolute נ׳ 1Sam 9:16 31t.; construct נְגִיד (נְגִד) 2Kin 20:5-6t.; plural נְגִידִים Job 29:10 3t.; ⟦HELY⟧ 35:8; — ruler, prince Psalm 76:13; Prov 28:16; Job 29:10; 31:37 (in simile). Especially

> **A következő szakasz eleje:** 1 of king of Israel: of Saul מָשַׁח לְנ׳ עַל (+ accusative of person), 1Sam 9:16 (subject prophet), compare of Solomon, subject people, 1Chr 29:22; 1Sam 10:1 (subject י׳); of David צִוָּהוּ לְנ׳ עַל 1S…

- A: `נְגִידֵי2Chr`
- B: `נְגִידֵי 2Chr`

**Versek (TAHOT):**

- 2Krón 35:8: וְשָׂרָיו לִנְדָבָה לָעָם לַכֹּהֲנִים וְלַלְוִיִּם הֵרִימוּ חִלְקִיָּה וּזְכַרְיָהוּ וִיחִיאֵל נְגִידֵי בֵּית הָאֱלֹהִים לַכֹּהֲנִים נָתְנוּ לַפְּסָחִים אַלְפַּיִם וְשֵׁשׁ מֵאוֹת וּבָקָר שְׁלֹשׁ מֵאוֹת
- Jób 29:10: קוֹל נְגִידִים נֶחְבָּאוּ וּלְשׁוֹנָם לְחִכָּם דָּבֵקָה
- Zsolt 76:13: יִבְצֹר רוּחַ נְגִידִים נוֹרָא לְמַלְכֵי אָרֶץ
- Péld 28:16: נָגִיד חֲסַר תְּבוּנוֹת וְרַב מַעֲשַׁקּוֹת שֹׂנֵא בֶצַע יַאֲרִיךְ יָמִים
- 2Kir 20:5: שׁוּב וְאָמַרְתָּ אֶל חִזְקִיָּהוּ נְגִיד עַמִּי כֹּה אָמַר יְהוָה אֱלֹהֵי דָּוִד אָבִיךָ שָׁמַעְתִּי אֶת תְּפִלָּתֶךָ רָאִיתִי אֶת דִּמְעָתֶךָ הִנְנִי רֹפֶא לָךְ בַּיּוֹם הַשְּׁלִישִׁי תַּעֲלֶה בֵּית יְהוָה
- Jób 31:37: מִסְפַּר צְעָדַי אַגִּידֶנּוּ כְּמוֹ נָגִיד אֲקָרֲבֶנּוּ

**Sefaria (tévedhet):** cstr. נְגִיד (נְגִד) 2 K 20:5 + 6 times; pl. נְגִידִים Jb 29:10 + 3 times; נְגִידֵי 2 Ch 35:8;—ruler, prince ψ 76:13 Pr 28:16 Jb 29:10

## T142fc395c3a0 (H0681 אֵ֫צֶל)

> **Az előző szakasz vége:** …t 16:21; 1Kin 2:29; Amos 2:8 +; of a locality (compare II. אֵת 2) Deut 11:30 beside the terebinths of Moreh, 1Kin 1:9; 4:12; Jer 41:17. After a verb of motion (late) Dan 8:7, 17; compare 2Chr 28:15 b.

> **Szakasz:** with מִן, מֵאֵצֶל from proximity to, from beside (compare מֵאֵת, מֵעִם): 1Sam 20:41 (read with ⟦HELY⟧ ᵐ5 from beside the mound); Ezek 40:7 contiguous to, beside (מִן 3c); with suffix 1Sam 17:30 וַיָּסָב מֵאֶצְלוֺ and he turned about from beside him, 1Kin 3:20; 20:36; Ezek 10:16.

- A: `הָאַרְגָּב מֵאֵצֶל`
- B: `מֵאֵצֶל הָאַרְגָּב`

**Versek (TAHOT):**

- 1Sám 20:41: הַנַּעַר בָּא וְדָוִד קָם מֵאֵצֶל הַנֶּגֶב וַיִּפֹּל לְאַפָּיו אַרְצָ הוַיִּשְׁתַּחוּ שָׁלֹשׁ פְּעָמִים וַיִּשְּׁקוּ אִישׁ אֶת רֵעֵהוּ וַיִּבְכּוּ אִישׁ אֶת רֵעֵהוּ עַד דָּוִד הִגְדִּיל
- Ez 40:7: וְהַתָּא קָנֶה אֶחָד אֹרֶךְ וְקָנֶה אֶחָד רֹחַב וּבֵין הַתָּאִים חָמֵשׁ אַמּוֹת וְסַף הַשַּׁעַר מֵאֵצֶל אוּלָם הַשַּׁעַר מֵהַבַּיִת קָנֶה אֶחָד
- 1Sám 17:30: וַיִּסֹּב מֵאֶצְלוֹ אֶל מוּל אַחֵר וַיֹּאמֶר כַּדָּבָר הַזֶּה וַיְשִׁבֻהוּ הָעָם דָּבָר כַּדָּבָר הָרִאשׁוֹן

**Sefaria (tévedhet):** מִן, מֵאֵצֶל from proximity to, from beside (cf. מֵאֵת, מֵעִם): †1 S 20:41 (read with 𝔊 מֵאֵצֶל הָאַרְגָּב from beside the mound); Ez 40:7 contiguous to, beside (מִן 1 c); with

## T7486f4ac5f35 (H9000 )

> **Az előző szakasz vége:** …ּם) is more usual in this sense); Gen 34:28; Num 9:14; Josh 9:23; 2Sam 5:8 (text dubious), Isa 16:5; 38:15; Jer 13:14; 21:6; 32:14 (text dubious) 32:20; 40:8; Psa 76:7; Job 34:29; Dan 8:13; Neh 12:28.

> **Szakasz:** a repetition of the same word with וְ interposed expresses (a) diversity (rare), Deut 25:13 אֶבֶן וָאֶבֶן a weight and a weight, i.e. different weights (explained by גְּדֹלָה וּקְטַנָּה), 25:14; Prov 20:23; Psa 12:3 ⟦HELY⟧ with a heart and a heart = with a double heart, 1Chr 12:33 בְּלֹא לֵב וָלֵב; (b) distribution (except in דֹּר וָדֹר Deut 32:7; Isa 13:20 +?^Intr. 505) Psa 87:5; 1Chr 26:13 לְשַׁעַר וָשָֽׁעַר׃ = for every gate, 28:14 (twice in verse); 2Chr 8:14; 34:13; 35:15; Ezra 10:14 זִקְנֵי עִיר וָעִיר elders of every city, Neh 13:24; Est 1:8, 22 (twice in verse); 2:12; 3:4, 12 (4 t. in verse); 8:9 (twice in verse); strengthened by כָּלֿ2Chr 11:12 בכל עיר ועיר in every several city, 19:5; 28:25; 31:19; 32:28; Est 2:11 בכל־יום ויום, 3:14; 4:3; 8:11, 13, 17 (twice in verse); 9:21, 27, 28; Psalm 45:18; Psa 145:13 (common in post-Biblical Hebrew, especially with כל).

> **A következő szakasz eleje:** j. it is used in the formulation of proverbs (the Vav adaequationis, הִשְׁתַּוָּאָה וָו) as Prov 17:3; 25:3, 20, 25 cold waters to a thirsty soul and good news from a far country (i.e. they are like ea…

- A: `בְּלֵב וָלֵב`
- B: `וָלֵב בְּלֵב`

**Versek (TAHOT):**

- Zsolt 12:3: שָׁוְא יְדַבְּרוּ אִישׁ אֶת רֵעֵהוּ שְׂפַת חֲלָקוֹת בְּלֵב וָלֵב יְדַבֵּרוּ
- Péld 20:23: תּוֹעֲבַת יְהוָה אֶבֶן וָאָבֶן וּמֹאזְנֵי מִרְמָה לֹא טוֹב
- 5Móz 25:14: לֹא יִהְיֶה לְךָ בְּבֵיתְךָ אֵיפָה וְאֵיפָה גְּדוֹלָה וּקְטַנָּה
- 1Krón 12:32: וּמִבְּנֵי יִשָּׂשכָר יוֹדְעֵי בִינָה לַעִתִּים לָדַעַת מַה יַּעֲשֶׂה יִשְׂרָאֵל רָאשֵׁיהֶם מָאתַיִם וְכָל אֲחֵיהֶם עַל פִּיהֶם
- 5Móz 32:7: זְכֹר יְמוֹת עוֹלָם בִּינוּ שְׁנוֹת דּוֹר וָדוֹר שְׁאַל אָבִיךָ וְיַגֵּדְךָ זְקֵנֶיךָ וְיֹאמְרוּ לָךְ

**Sefaria (tévedhet):** nincs

## T277047e18be4 (H3027 יָד)

> **Az előző szakasz vége:** …e Biblical Hebrew); — construct י׳ Ezra 5:12 +; emphatic יְדָא Dan 5:5, 24; suffix יְדִי 3:15, יְדָךְ 3:17, יְדֵהּEzra 6:12, יֶדְהֹם (K^§ 53. 2. a)) 5:8, etc.; dual absolute בִּידַ֫יִן Dan 2:34, 45; —

> **Szakasz:** hand of man Dan 2:34, 45; Ezra 5:8; 6:12, and (in vision) Dan 5:5 (twice in verse); 5:24; figurative ⟦HELY⟧ in thy possession Ezra 7:14, 25; figurative of God Ezra 4:32.

> **A következő szakasz eleje:** 2 power, of man Dan 2:38; 3:15, 17; 7:28; Ezra 5:12, of God Dan 5:23; of lion 6:28 (al. paw).…

- A: `בִּידָךְ`
- B: `בִּידָח`

**Versek (TAHOT):**

- Dán 5:24: בֵּאדַיִן מִן קֳדָמוֹהִי שְׁלִיַחַ פַּסָּ אדִי יְדָ אוּכְתָבָ אדְנָה רְשִׁים
- Ezsd 7:14: כָּלקֳבֵל דִּי מִן קֳדָם מַלְכָּ אוְשִׁבְעַת יָעֲטֹהִי שְׁלִיחַ לְבַקָּרָא עַל יְהוּד וְלִירוּשְׁלֶם בְּדָת אֱלָהָךְ דִּי בִידָךְ
- Dán 5:5: בַּהּ שַׁעֲתָ הנְפַקָה אֶצְבְּעָן דִּי יַד אֱנָשׁ וְכָתְבָן לָקֳבֵל נֶבְרַשְׁתָּ אעַל גִּירָ אדִּי כְתַל הֵיכְלָ אדִּי מַלְכָּ אוּמַלְכָּ אחָזֵה פַּס יְדָ הדִּי כָתְבָה
- Ezsd 6:12: וֵאלָהָ אדִּי שַׁכִּן שְׁמֵהּ תַּמָּה יְמַגַּר כָּל מֶלֶךְ וְעַם דִּי יִשְׁלַח יְדֵהּ לְהַשְׁנָיָה לְחַבָּלָה בֵּית אֱלָהָ אדֵךְ דִּי בִירוּשְׁלֶם אֲנָה דָרְיָוֶשׁ שָׂמֶת טְעֵם אָסְפַּרְנָא יִתְעֲבִד
- Ezsd 5:8: יְדִיעַ לֶהֱוֵא לְמַלְכָּ אדִּי אֲזַלְנָא לִיהוּד מְדִינְתָּ אלְבֵית אֱלָהָ ארַבָּ אוְהוּא מִתְבְּנֵא אֶבֶן גְּלָל וְאָע מִתְּשָׂם בְּכֻתְלַיָּ אוַעֲבִידְתָּ אדָךְ אָסְפַּרְנָא מִתְעַבְדָא וּמַצְלַח בְּיֶדְהֹם
- Dán 2:34: חָזֵה הֲוַיְתָ עַד דִּי הִתְגְּזֶרֶת אֶבֶן דִּי לָא בִידַיִן וּמְחָת לְצַלְמָ אעַל רַגְלוֹהִי דִּי פַרְזְלָ אוְחַסְפָּ אוְהַדֵּקֶת הִמּוֹן

**Sefaria (tévedhet):** of: (1) lit. מַטְּךָ אֲשֶׁר בְּיָדֶ֑ךָ Gn 38:18 (J) thy staff which is in thy hand, Ex 7:17 (J), 17:9 (E), 32:15 Nu 22:23, 31 Jos 5:13

## T9ac5da3c5b82 (H4687 מִצְוָה)

> **Az előző szakasz vége:** … עשׂח המ׳ 6:25; 15:5; ׳(ה)מ צוּה אשׁר) 26:13; 30:11; 31:5; סוּר מִן המ׳ 17:20; מ׳ הֵפַר Num 15:31 (P); || תּוֺרָה Exod 24:12 (R^D) Josh 22:5 (D) 2Chr 14:3; 31:21; +מִשְׁפָּטִים חֻקִּים, Deut 5:28; 6:1 +.

> **Szakasz:** plural of commands of D and later codes with 2 plural (ye shall, shall not; Br^Hex. new ed., 246 ff.), Lev 4:2 5t. P, Isa 48:18 25t. (late; especially Psa 119:20 t.); שׁמר מ׳ Exod 20:6 (R) Lev 22:31 (H) Deut 4:2 10t. D, 1Kin 14:8; 2Kin 18:6 5t.; עשׂה מ׳ Lev 26:14 (H) + 5 t.; שׁמע מ׳ Deut 11:13 4t.; המ׳ אשׁר צוּה Lev 27:34 (H); עבר מ׳ Deut 26:13; 2Chr 24:20; עזב מ׳ 1Kin 18:18; 2Kin 17:16; Ezra 9:10; הפר מ׳ 9:14; in combinations, especially by Redactors and late writers; order various: (1) with חֻקִּים Exod 15:26 (R^D) Deut 4:40; Ezra 7:11 +; ⟦HELY⟧ Deut 26:17; 1Kin 8:58; Neh 1:7; 10:30; + תורות משׁפטים, 9:13; + תורה 9:14; + עדוֺת Deut 6:17; 1Chr 29:19; 2Chr 34:31. (2) with חֻקּוֺת Lev 26:3 (H) Deut 6:2; 10:13 + 9t.; ׳ח + משׁפטים Lev 26:15; Deut 8:11; 11:1; 30:16; 1Kin 6:12 + משׁפטים תורה, Psa 89:32, + עֵדְוֺת משׁפטים, 1Kin 2:3; + תּוֺרוֺת Gen 26:5 (R^D); +עדוֺת 2Kin 23:3. (3) with משׁפטים Num 36:13 (P) 1Chr 28:7; Neh 9:29; Dan 9:5; with תורות Exod 16:28 (R), with ערות Neh 9:34.

> **A következő szakasz eleje:** c. of special commands of God 1Sam 13:13; 1Kin 13:21; 2Chr 29:25; Neh 13:5; Mal 2:1, 4; Job 23:12.…

- A: `ח׳ + משׁפטים`
- B: `׳ח + משׁפטים`

**Versek (TAHOT):**

- 5Móz 26:17: אֶת יְהוָה הֶאֱמַרְתָּ הַיּוֹם לִהְיוֹת לְךָ לֵאלֹהִים וְלָלֶכֶת בִּדְרָכָיו וְלִשְׁמֹר חֻקָּיו וּמִצְוֹתָיו וּמִשְׁפָּטָיו וְלִשְׁמֹעַ בְּקֹלוֹ
- Ezsd 7:11: וְזֶה פַּרְשֶׁגֶן הַנִּשְׁתְּוָן אֲשֶׁר נָתַן הַמֶּלֶךְ אַרְתַּחְשַׁסְתְּא לְעֶזְרָא הַכֹּהֵן הַסֹּפֵר סֹפֵר דִּבְרֵי מִצְוֹת יְהוָה וְחֻקָּיו עַל יִשְׂרָאֵל
- 1Kir 8:58: לְהַטּוֹת לְבָבֵנוּ אֵלָיו לָלֶכֶת בְּכָל דְּרָכָיו וְלִשְׁמֹר מִצְוֹתָיו וְחֻקָּיו וּמִשְׁפָּטָיו אֲשֶׁר צִוָּה אֶת אֲבֹתֵינוּ
- 5Móz 4:40: וְשָׁמַרְתָּ אֶת חֻקָּיו וְאֶת מִצְוֹתָיו אֲשֶׁר אָנֹכִי מְצַוְּךָ הַיּוֹם אֲשֶׁר יִיטַב לְךָ וּלְבָנֶיךָ אַחֲרֶיךָ וּלְמַעַן תַּאֲרִיךְ יָמִים עַל הַאֲדָמָה אֲשֶׁר יְהוָה אֱלֹהֶיךָ נֹתֵן לְךָ כָּל הַיָּמִים
- Neh 1:7: חֲבֹל חָבַלְנוּ לָךְ וְלֹא שָׁמַרְנוּ אֶת הַמִּצְוֹת וְאֶת הַחֻקִּים וְאֶת הַמִּשְׁפָּטִים אֲשֶׁר צִוִּיתָ אֶת מֹשֶׁה עַבְדֶּךָ
- 2Móz 15:26: וַיֹּאמֶר אִם שָׁמוֹעַ תִּשְׁמַע לְקוֹל יְהוָה אֱלֹהֶיךָ וְהַיָּשָׁר בְּעֵינָיו תַּעֲשֶׂה וְהַאֲזַנְתָּ לְמִצְוֹתָיו וְשָׁמַרְתָּ כָּל חֻקָּיו כָּל הַמַּחֲלָה אֲשֶׁר שַׂמְתִּי בְמִצְרַיִם לֹא אָשִׂים עָלֶיךָ כִּי אֲנִי יְהוָה רֹפְאֶךָ

**Sefaria (tévedhet):** writers; order various: (1) with חֻקִּים Ex 15:26 (RD) Dt 4:40; Ezr 7:11 +; ח׳ + משׁפטים Dt 26:17; 1 K 8:58; Ne 1:7; 10:30; + משׁפטים, תורות

## Tb853acdcd1cb (H0571 אֱמֶת)

> **Az előző szakasz vége:** …stability, continuance: שָׁלוֺם וֶאֱמֶת peace and stability Isa 39:8 (= 2Kin 20:19) Est 9:30; Jer 33:6; Zech 8:19, compare שׁלום אמת Jer 14:13.

> **Szakasz:** faithfulness, reliableness: (a) of men אִישׁ אֱמֶת faithful man Neh 7:2; אנשׁי אמת Exod 18:21 (E); ⟦HELY⟧ walk in faithfulness, faithfully 1Kin 2:4; 3:6; 2Kin 20:3; Isa 38:3 compare 1Sam 12:24; of י׳, בַּאֲמִתֶּ֑ךָ, Psa 25:5; 26:3; 86:11; עיר האמת Zech 8:3; of men Psa 45:5; 51:8; 2Chr 31:20; 32:1; Prov 29:14; Isa 10:20; 42:3; 48:1; בא׳ ובתמים Judg 9:16, 19; Josh 24:14; חֶסֶד וֶאֱ׳ mercy and faithfulness Prov 3:3; 14:22; 16:6; 20:28; Hosea 4:1, & the phrase עשׂה חסד ואמת Gen 24:49; 47:29; Josh 2:14 (J) 2Sam 15:20. (b) an attribute of God Psa 54:7; 71:22; Isa 38:18-19, 61:8; נתן אמת Micah 7:20; אמת עשׂה Ezek 18:9; Neh 9:33; עשׂה חסד ואמת Gen 32:11 (J) 2Sam 2:6; רב חסד ואמת abundant in mercy and faithfulness Exod 34:6 (J) Psa 86:15; these attributes are also associated 40:11; 40:12; 61:8; 115:1; 138:2; Isa 16:5; Gen 24:27 (J); they are messengers of God to men Psa 57:4; 85:11; 89:15 compare 43:3; כל ארחות י׳ חסד ואמת 25:10; the faithfulness of God endureth for ever 117:2; he keepeth it for ever 146:6; it reacheth unto the skies 57:11; 108:5; it is shield & buckler 91:4; he is אל אמת 31:6 = אלהי אמת2Chr 15:3; אֱמֶת is also associated with the divine ישׁר Psa 111:8; צֶדֶק 85:12; צְדָקָה Zech 8:8; מִשְׁפָּט Psa 111:7; Jer 4:2; & salvation Psa 69:14.

> **A következő szakasz eleje:** 4 truth (a) as spoken: דבר אמת speak truth 1Kin 22:16; 2Chr 18:15; Jer 9:4; Zech 8:16; Psa 15:2; דִּבְרֵי א׳ Eccl 12:10; אֱמֶת הַדָּבָר the thing is certainly true Deut 13:15; 17:4; אִמְרֵי אֱמֶת = אמ…

- A: `הָלַךְ בֶּאֱמֶת`
- B: `בֶּאֱמֶת הָלַח`

**Versek (TAHOT):**

- 2Móz 18:21: וְאַתָּה תֶחֱזֶה מִכָּל הָעָם אַנְשֵׁי חַיִל יִרְאֵי אֱלֹהִים אַנְשֵׁי אֱמֶת שֹׂנְאֵי בָצַע וְשַׂמְתָּ עֲלֵהֶם שָׂרֵי אֲלָפִים שָׂרֵי מֵאוֹת שָׂרֵי חֲמִשִּׁים וְשָׂרֵי עֲשָׂרֹת
- Neh 7:2: וָאֲצַוֶּה אֶת חֲנָנִי אָחִי וְאֶת חֲנַנְיָה שַׂר הַבִּירָה עַל יְרוּשָׁלִָם כִּי הוּא כְּאִישׁ אֱמֶת וְיָרֵא אֶת הָאֱלֹהִים מֵרַבִּים
- 1Kir 2:4: לְמַעַן יָקִים יְהוָה אֶת דְּבָרוֹ אֲשֶׁר דִּבֶּר עָלַי לֵאמֹר אִם יִשְׁמְרוּ בָנֶיךָ אֶת דַּרְכָּם לָלֶכֶת לְפָנַי בֶּאֱמֶת בְּכָל לְבָבָם וּבְכָל נַפְשָׁם לֵאמֹר לֹא יִכָּרֵת לְךָ אִישׁ מֵעַל כִּסֵּא יִשְׂרָאֵל
- 1Kir 3:6: וַיֹּאמֶר שְׁלֹמֹה אַתָּה עָשִׂיתָ עִם עַבְדְּךָ דָוִד אָבִי חֶסֶד גָּדוֹל כַּאֲשֶׁר הָלַךְ לְפָנֶיךָ בֶּאֱמֶת וּבִצְדָקָה וּבְיִשְׁרַת לֵבָב עִמָּךְ וַתִּשְׁמָר לוֹ אֶת הַחֶסֶד הַגָּדוֹל הַזֶּה וַתִּתֶּן לוֹ בֵן יֹשֵׁב עַל כִּסְאוֹ כַּיּוֹם הַזֶּה
- 2Kir 20:3: אָנָּה יְהוָה זְכָר נָא אֵת אֲשֶׁר הִתְהַלַּכְתִּי לְפָנֶיךָ בֶּאֱמֶת וּבְלֵבָב שָׁלֵם וְהַטּוֹב בְּעֵינֶיךָ עָשִׂיתִי וַיֵּבְךְּ חִזְקִיָּהוּ בְּכִי גָדוֹל
- Ézs 38:3: וַיֹּאמַר אָנָּה יְהוָה זְכָר נָא אֵת אֲשֶׁר הִתְהַלַּכְתִּי לְפָנֶיךָ בֶּאֱמֶת וּבְלֵב שָׁלֵם וְהַטּוֹב בְּעֵינֶיךָ עָשִׂיתִי וַיֵּבְךְּ חִזְקִיָּהוּ בְּכִי גָדוֹל

**Sefaria (tévedhet):** a) of men אִישׁ אֱמֶת faithful man Ne 7:2; אנשׁי אמת Ex 18:21 (E); הָלַךְ בֶּאֱמֶת walk in faithfulness, faithfully 1 K 2:4; 3:6 2 K 20:3

## Tc331a5bbdb23 (H3830 לְבוּשׁ)

> **Az előző szakasz vége:** …ative uses: — as changed Psa 102:27 (simile of heavens and earth), as covering 104:6 (simile of deep upon earth); of cloud as garment of sea Job 38:9, simile of terrestrial objects in the light 38:14.

> **Szakasz:** ⟦HELY⟧ noun masculine garment (Biblical Hebrew id.); — suffix לְבוּשֵׁהּ Dan 7:9; plural suffix לְבוּשֵׁיהוֺם 3:21.

> **A következő szakasz eleje:** לָה see לָאabove…

- A: `[לְְבוּשׁ]`
- B: `[לְבוּשׁ]`

**Versek (TAHOT):**

- Dán 7:9: חָזֵה הֲוֵית עַד דִּי כָרְסָוָן רְמִיו וְעַתִּיק יוֹמִין יְתִב לְבוּשֵׁהּ כִּתְלַג חִוָּר וּשְׂעַר רֵאשֵׁהּ כַּעֲמַר נְקֵא כָּרְסְיֵהּ שְׁבִיבִין דִּי נוּר גַּלְגִּלּוֹהִי נוּר דָּלִק
- Dán 3:21: בֵּאדַיִן גֻּבְרַיָּ אאִלֵּךְ כְּפִתוּ בְּסַרְבָּלֵיהוֹן פַּטְּשֵׁיהוֹן וְכַרְבְּלָתְהוֹן וּלְבֻשֵׁיהוֹן וּרְמִיו לְגוֹא אַתּוּן נוּרָ איָקִדְתָּ א

**Sefaria (tévedhet):** nincs

## Te1d74f6a0e15 (H9005 ל)

> **Az előző szakasz vége:** …Psa 21:9, הגיע Exod 4:25, נצמד Num 25:5, קרוב (adjective) Ruth 2:20; out of connection with a verb (almost = עַד), Josh 16:1; Psa 59:14; Job 28:3; Neh 3:15; 2Chr 33:14, and correl. to מִן (see מִן 5).

> **Szakasz:** with verbs of motion,as שָׁב בא הלך, etc. (not so common as אל, or the simple accusative with or without ה locative) — (a) with places, rare in early prose, Josh 1:15; 8:14; Judg 1:34; 20:10 (but see GFM), 1Sam 9:12; 20:25; 2Kin 3:27, except in particular phrases, namely למקומו Gen 18:33, לדרכו 32:2, לאהליו 1Sam 4:10 (also with other suffixes: all these + often, especially with שׂוב and הלך, or preceded by distributive לאהליו(ךׅ אישׁ, also, without verb, as exclamation, 2Sam 20:1; 1Kin 12:16), לארצו Gen 30:25+, אִישׁ לִירֻשָּׁתוֺ Deut 3:20, אישׁ לנחלתו Josh 24:28 +, אישׁ לעירו 1Sam 8:22; Neh 13:10: often In late Hebrew, as Job 4:5; 1Chr 4:39, 42; 5:26; 12:1; 12:9; 22:18; 24:19; 2Chr 1:3; 8:17 + often Chronicles, Ezra 2:68 +, Neh 10:35ff.; Est 6:4; Psa 96:8; 132:7; 146:4: לירושׁלם Jer 3:17b (omitted by ᵐ5), Zech 1:16, and often Chronicles Ezra Nehemiah (as 2Chr 11:14; 19:1; 30:3, 11), לשׁמרון18:2; 28:8-9, לבבל Jer 51:2; Ezra 2:1; 1Chr 9:1; 2Chr 36:7 (but earlier always ⟦HELY⟧ or בבלה); and in poetry Judg 5:11; Isa 22:1; 23:17; 49:18; 51:14 (pregnantly) ימות לשׁחת, 59:20; 60:4-5, 7; 65:12; Jer 31:17; 48:15; 50:27; Micah 1:12; Zech 9:12; Psa 7:8; 68:19; 74:3; Song 4:16; 5:1; 6:2; 7:13 נשׁכימה לכרמים, Job 10:19; 20:6; לְ הוציא Psa 18:20; 66:12, לאור Micah 7:9; Job 12:22. ל יוּבַל Hosea 10:6 + : without a verb, Isa 23:5; Hosea 7:12. Also לָאָרֶץ, with many verbs, both in sense down to the earth, Isa 14:12; 21:9; 28:2; Amos 3:14; 5:7; Ezek 26:11; Psa 7:6 +, with חִלֵּל (pregnantly) 74:7; 89:40, and idiomatically with ישׁב to sit on the earth, Isa 3:26; 47:1; Job 2:13 +, without verb Isa 26:9: so לֶעָפָר Job 7:21; Psa 7:6, לשׁחת הוריד Ezek 28:8. (b) with persons, not very common, Deut 32:35; Isa 31:6; 57:9; Jer 3:22 אָתָנוּ לָ֑ךְ, Psa 45:15; 119:79; Job 18:14; 1Chr 12:16; Neh 6:19, לְעַמִּי Num 24:14; Ruth 1:10: לְ בא, especially with pronoun לָהּ לְךָ, etc. (friendly) 2Sam 12:4; Zech 9:9; Amos 6:1, (hostile) 2Sam 5:23; Jer 46:22; 49:9; 50:26; 51:48, 53; with athing as subject Deut 33:16 (לראשׁ), 2Sam 24:13; Isa 47:9; Job 3:25 (compare Isa 66:4), Jer 4:12; Jeremiah 22:33 בְּבאֹ לָךְ חֲבָלִים (so Hosea 13:13; Isa 66:7). And with verbs of placing (where עַל would be more usually) Psa 21:4 תָּשִׁית לְראֹשׁוֺ עֲטֶרֶת פָּז, 22:16; 66:12, with לְכִסֵּא 9:5; 132:11; 132:12; Job 36:7: compare הִשְׁתַּחֲוָה לְאַפָּיוּ, נָפַל, Gen 48:12 + (also א ׳עַל).

> **A következő szakasz eleje:** h. expressing direction towards (without contact), לאחור backwards Jer 7:24, לַחוּץ outwards Psa 41:7, למעלה upwards, למטה downwards; to scatter לכל רוח Jer 49:32 compare 49:36; Ezek 5:10 +, (רוחות לא…

- A: `ירושׁלם, שׁמרון, בבל`
- B: `בבל שׁמרון, ירושׁלם,`

**Versek (TAHOT):**

- 2Krón 36:7: וּמִכְּלֵי בֵּית יְהוָה הֵבִיא נְבוּכַדְנֶאצַּר לְבָבֶל וַיִּתְּנֵם בְּהֵיכָלוֹ בְּבָבֶל
- Bír 5:11: מִקּוֹל מְחַצְצִים בֵּין מַשְׁאַבִּים שָׁם יְתַנּוּ צִדְקוֹת יְהוָה צִדְקֹת פִּרְזֹנוֹ בְּיִשְׂרָאֵל אָז יָרְדוּ לַשְּׁעָרִים עַם יְהוָה
- 1Krón 9:1: וְכָל יִשְׂרָאֵל הִתְיַחְשׂוּ וְהִנָּם כְּתוּבִים עַל סֵפֶר מַלְכֵי יִשְׂרָאֵל וִיהוּדָה הָגְלוּ לְבָבֶל בְּמַעֲלָם
- Ézs 22:1: מַשָּׂא גֵּיא חִזָּיוֹן מַה לָּךְ אֵפוֹא כִּי עָלִית כֻּלָּךְ לַגַּגּוֹת
- Ezsd 2:1: וְאֵלֶּה בְּנֵי הַמְּדִינָה הָעֹלִים מִשְּׁבִי הַגּוֹלָה אֲשֶׁר הֶגְלָה נְבוּכַדְנֶצַּר מֶלֶךְ בָּבֶל לְבָבֶל וַיָּשׁוּבוּ לִירוּשָׁלִַם וִיהוּדָה אִישׁ לְעִירוֹ
- Ézs 23:17: וְהָיָה מִקֵּץ שִׁבְעִים שָׁנָה יִפְקֹד יְהוָה אֶת צֹר וְשָׁבָה לְאֶתְנַנָּה וְזָנְתָה אֶת כָּל מַמְלְכוֹת הָאָרֶץ עַל פְּנֵי הָאֲדָמָה

**Sefaria (tévedhet):** nincs

## T9e523365812b (H3511 כְּאֵב)

> **Az előző szakasz vége:** …H3511. keeb

> **Szakasz:** כְּאֵב noun masculine^Job 2:13 pain; — כ׳ absolute 2:13; Isa 17:11; construct 65:14; suffix כְּאֵבִי Job 16:6 2t.; — pain, mental and physical 2:13; 16:6 perhaps also Psa 39:3; כּ׳ אָנוּשׁ (in disappointment and disaster) Isa 17:11 (|| נַחֲלָה from חָלָה); mental, ⟦HELY⟧ 65:14 (|| שֵׁבֶר רוּחַ) so Jer 15:18 (|| מַכָּה figurative)

- A: `לֵֿב׳כּ`
- B: `כּ׳ לֵב`

**Versek (TAHOT):**

- Ézs 65:14: הִנֵּה עֲבָדַי יָרֹנּוּ מִטּוּב לֵב וְאַתֶּם תִּצְעֲקוּ מִכְּאֵב לֵב וּמִשֵּׁבֶר רוּחַ תְּיֵלִילוּ
- Jer 15:18: לָמָּה הָיָה כְאֵבִי נֶצַח וּמַכָּתִי אֲנוּשָׁה מֵאֲנָה הֵרָפֵא הָיוֹ תִהְיֶה לִי כְּמוֹ אַכְזָב מַיִם לֹא נֶאֱמָנוּ
- Ézs 17:11: בְּיוֹם נִטְעֵךְ תְּשַׂגְשֵׂגִי וּבַבֹּקֶר זַרְעֵךְ תַּפְרִיחִי נֵד קָצִיר בְּיוֹם נַחֲלָה וּכְאֵב אָנוּשׁ
- Zsolt 39:3: נֶאֱלַמְתִּי דוּמִיָּה הֶחֱשֵׁיתִי מִטּוֹב וּכְאֵבִי נֶעְכָּר
- Jób 16:6: אִם אֲדַבְּרָה לֹא יֵחָשֵׂךְ כְּאֵבִי וְאַחְדְּלָה מַה מִנִּי יַהֲלֹךְ
- Jób 2:13: וַיֵּשְׁבוּ אִתּוֹ לָאָרֶץ שִׁבְעַת יָמִים וְשִׁבְעַת לֵילוֹת וְאֵין דֹּבֵר אֵלָיו דָּבָר כִּי רָאוּ כִּי גָדַל הַכְּאֵב מְאֹד

**Sefaria (tévedhet):** nincs

## Ta0639c7dc9dc (H4302 מַטָּע)

> **Az előző szakasz vége:** …solute מ׳ Ezek 34:29; construct מַטַּע Isa 61:3; suffix מַטָּעוֺ 60:21 (Kt; Qr מַטָּעַי); מַטָּעָהּ Ezek 17:7, also 31:4, but read ᵐ5 מַטָּעֹה Hi Co Berthol Toy; plural construct מַטָּעֵי Micah 1:6; —

> **Szakasz:** planting-place, מַטָּעֵי כָ֑רֶם Micah 1:6 planting-place for a vineyard, so Ezek 31:4 (read מַטָּעֹה, see above); probably also ׳מ לְשֵׁם < read ᵐ5 ⟦HELY⟧ Co Berthol Toy i.e. peaceful (fruitful) planting-place; compare עֲרֻגוֺת מ׳ 17:7 = beds where it was planted.

> **A következő szakasz eleje:** 2 act of planting נֵצֶר מ׳ Isa 60:21 shoot of his (my) planting (figurative of people).…

- A: `מ׳ שָׁלֹם`
- B: `׳מ שָׁלֹם`

**Versek (TAHOT):**

- Ez 31:4: מַיִם גִּדְּלוּהוּ תְּהוֹם רֹמְמָתְהוּ אֶת נַהֲרֹתֶיהָ הֹלֵךְ סְבִיבוֹת מַטָּעָהּ וְאֶת תְּעָלֹתֶיהָ שִׁלְחָה אֶל כָּל עֲצֵי הַשָּׂדֶה
- Ez 17:7: וַיְהִי נֶשֶׁר אֶחָד גָּדוֹל גְּדוֹל כְּנָפַיִם וְרַב נוֹצָה וְהִנֵּה הַגֶּפֶן הַזֹּאת כָּפְנָה שָׁרֳשֶׁיהָ עָלָיו וְדָלִיּוֹתָיו שִׁלְחָה לּוֹ לְהַשְׁקוֹת אוֹתָהּ מֵעֲרֻגוֹת מַטָּעָהּ
- Mik 1:6: וְשַׂמְתִּי שֹׁמְרוֹן לְעִי הַשָּׂדֶה לְמַטָּעֵי כָרֶם וְהִגַּרְתִּי לַגַּי אֲבָנֶיהָ וִיסֹדֶיהָ אֲגַלֶּה

**Sefaria (tévedhet):** Qr מַטָּעַי); מַטָּעָהּ Ez 17:7, also 31:4, but read מַטָּעֹה 𝔊 Hi Co Berthol Toy; pl. cstr. מַטָּעֵי Mi 1:6;— 1. planting-place, מַטָּעֵי כָ֑רֶם Mi 1:6 planting-place

## T3b1ee053c377 (H4421 מִלְחָמָה)

> **Az előző szakasz vége:** …H4421. milchamah

> **Szakasz:** …ִלְחָמוֺת Isa 42:13; 1Chr 28:3; אַנְשֵׁי מִלְחַמְתָּהּ Jer 50:30 her men of war, compare Isa 41:12; Ezek 27:10, 27; אִישׁ מִלְחֲמוּת תֹּעִי 2Sam 8:10 a man of battles of Toi, i.e. his frequent opponent (see Dr), = 1Chr 18:10; seldom גִּבּוֺר מ׳ Psa 24:8 (of י׳), גִּבּוֺרֵי מ׳2Chr 13:3; שָׂרֵי מִלְחָמוֺת32:6; עַם הַמּ׳ Josh 8:1, 3; 10:7; 11:7, compare 8:11 (all J E), compare also 1Sam 13:16 add. ᵐ5 We Dr, compare Klo; אַנְשֵׁי חַיִל לַמּ׳ Jer 48:14; צְבָא מ׳ battle-host Isa 13:4, so צ׳ הַמּ׳ Num 31:14 (P); also גְּדוּדֵי צְבָא מ׳ 1Chr 7:4, יֹצְאֵי צ׳ לַמּ׳ 7:11 אַנְשֵׁי צָבָא לַמּ׳ 12:9 (8 van d. H) ; weapons of war, (ה)כְּלֵי מ׳ Judg 18:11, 17; Jer 21:4; 51:20; 1Chr 12:34 (33 van d. H), also figurative 2Sam 1:27 ׅ || (גִבּוֺרִים; כְּלֵי צְבָא מ׳ 1Chr 12:38 (37 van d. H); קֶשֶׁת מ׳ Zech 9:10; 10:4; כְּלֵי מִלְחַמְתּוֺ his weapons of war 1Sam 8:12; Deut 1:41, compare Judg 18:16; Ezekiel 32:27; דִּבְרֵי הַמּ׳ = the news of the battle 2Sam 11:18-19, + 11:22 add. ᵐ5 The We Klo Dr Bu. Frequently combined with verbs are: עָרַךְ מ׳ draw up battle-line Judg 20:22 +, followed by אֵת with = against Gen 14:8; Judg 20:20, followed by עִם2Chr 13:3; אסר המּ׳ i. e. begin the battle 1Kin 20:14, compare 2Chr 13:3; וַתִּקְרַב הַמּ׳ 1Kin 20:29 and the battle was joined; עָשָׂה מ׳ make war Prov 20:8; 24:6; 1Chr 22:8, followed by אֵת with Gen 14:2; Josh 11:18 (D), followed by עִם Deut 20:12, 20; 1Chr 5:10, 19; יָצָא לַמּ׳ עִם Judg 20:14, 20, 28, with עַל 1Kin 8:44; 2Chr 6:34; הָלַךְ לַמּ׳ עִם 2Kin 8:28; ⟦HELY⟧ Judg 20:23, with בְּ 1Sam 7:10; 2Sam 10:13, absolute Jer 46:3; וַתְּהִי הַמּ׳ עִם 2Sam 21:18-19, with בֵּין 3:1, compare 3:6 +; קִדַּשׁ מ׳ consecrate war, i.e. open a campaign (with sacred rites, Che) Micah 3:5; Jer 6:4 (both withעל), Joel 4:9; compare וְהַמּ׳ הִדְבִּיקָתְהוּ Judg 20:42 and the battle clung to them; וַתַּעֲלֶה הַמּ׳ 1Kin 22:35 and the battle rose (high) = 2Chr 18:34; וַתִּטּשׁ הַמּ׳ 1Sam 4:2, read וַתֵּט הַמּ׳ (ᵐ5 We Klo Bu, compare Dr) and the battle inclined (in favour of one side); הַמּ׳ נָפוֺצֶת 2Sam 18:8 Qr the battle was spread (extended), so read 1Sam 14:24 add. ᵐ5 The We Klo Dr; תָּקוּם עָלַי מ׳ Psa 27:3 if war rise against me; הַמּ׳ כָּבֵ֑דָה Judg 20:34 the battle was severe, compare וַתִּכְבַּד הַמּ׳ אֶל־שָׁאוּל 1Sam 31:3 = 1Chr 10:3 (על for אל); so וַתְּהִי הַמּ׳ חֲזָקָה 1Sam 14:52, חָזַק מִמֶּנּוּ הַמּ׳ 2Kin 3:26; וַתְּהִי הַמּ׳ קָשָׁה 2Sam 2:17: compare כֹּבֶד מ׳ Isa 21:15, עֱזוּז מ׳ 42:25.

- A: `נגשׁ לַמּ׳ עַם`
- B: `נגשׁ לַמּ׳ עִם`

**Versek (TAHOT):**

- Bír 20:23: וַיַּעֲלוּ בְנֵי יִשְׂרָאֵל וַיִּבְכּוּ לִפְנֵי יְהוָה עַד הָעֶרֶב וַיִּשְׁאֲלוּ בַיהוָה לֵאמֹר הַאוֹסִיף לָגֶשֶׁת לַמִּלְחָמָה עִם בְּנֵי בִנְיָמִן אָחִי וַיֹּאמֶר יְהוָה עֲלוּ אֵלָיו
- 2Kir 8:28: וַיֵּלֶךְ אֶת יוֹרָם בֶּן אַחְאָב לַמִּלְחָמָה עִם חֲזָהאֵל מֶלֶךְ אֲרָם בְּרָמֹת גִּלְעָד וַיַּכּוּ אֲרַמִּים אֶת יוֹרָם
- 1Sám 7:10: וַיְהִי שְׁמוּאֵל מַעֲלֶה הָעוֹלָה וּפְלִשְׁתִּים נִגְּשׁוּ לַמִּלְחָמָה בְּיִשְׂרָאֵל וַיַּרְעֵם יְהוָה בְּקוֹל גָּדוֹל בַּיּוֹם הַהוּא עַל פְּלִשְׁתִּים וַיְהֻמֵּם וַיִּנָּגְפוּ לִפְנֵי יִשְׂרָאֵל
- 2Krón 6:34: כִּי יֵצֵא עַמְּךָ לַמִּלְחָמָה עַל אוֹיְבָיו בַּדֶּרֶךְ אֲשֶׁר תִּשְׁלָחֵם וְהִתְפַּלְלוּ אֵלֶיךָ דֶּרֶךְ הָעִיר הַזֹּאת אֲשֶׁר בָּחַרְתָּ בָּהּ וְהַבַּיִת אֲשֶׁר בָּנִיתִי לִשְׁמֶךָ
- 2Sám 10:13: וַיִּגַּשׁ יוֹאָב וְהָעָם אֲשֶׁר עִמּוֹ לַמִּלְחָמָה בַּאֲרָם וַיָּנֻסוּ מִפָּנָיו
- 1Kir 8:44: כִּי יֵצֵא עַמְּךָ לַמִּלְחָמָה עַל אֹיְבוֹ בַּדֶּרֶךְ אֲשֶׁר תִּשְׁלָחֵם וְהִתְפַּלְלוּ אֶל יְהוָה דֶּרֶךְ הָעִיר אֲשֶׁר בָּחַרְתָּ בָּהּ וְהַבַּיִת אֲשֶׁר בָּנִתִי לִשְׁמֶךָ

**Sefaria (tévedhet):** עַל 1 K 8:44 2 Ch 6:34; הָלַךְ לַמּ׳ עִם 2 K 8:28; נגשׁ לַמּ׳ עִם Ju 20:23, c. בְּ 1 S 7:10 2 S 10:13, abs

## Tee0bb40551fb (H5838 עֲזַרְיָ֫הוּ)

> **Az előző szakasz vége:** …priests:

> **Szakasz:** ⟦HELY⟧ 1Kin 4:2 = יָה- 1 Chronicles 5:36; 1 Chronicles 5:37; Ezra 7:3.

> **A következő szakasz eleje:** b. יָה- 1 Chronicles 5:35 (twice in verse).…

- A: `־יָהוּ`
- B: `יָהוּ-`

**Versek (TAHOT):**

- 1Kir 4:2: וְאֵלֶּה הַשָּׂרִים אֲשֶׁר לוֹ עֲזַרְיָהוּ בֶן צָדוֹק הַכֹּהֵן
- 1Krón 6:10: וְיוֹחָנָן הוֹלִיד אֶת עֲזַרְיָה הוּא אֲשֶׁר כִּהֵן בַּבַּיִת אֲשֶׁר בָּנָה שְׁלֹמֹה בִּירוּשָׁלִָם
- 1Krón 6:11: וַיּוֹלֶד עֲזַרְיָה אֶת אֲמַרְיָה וַאֲמַרְיָה הוֹלִיד אֶת אֲחִיטוּב
- Ezsd 7:3: בֶּן אֲמַרְיָה בֶן עֲזַרְיָה בֶּן מְרָיוֹת

**Sefaria (tévedhet):** nincs

## T8bfcab4f113f (H2046 הִתּוּךְ)

> **Az előző szakasz vége:** …H2046. hittuk

> **Szakasz:** הִתּוּךְ noun [masculine] a melting (Hophal-formative, dissimilated from הֻתּוּךְ, according to Ba^NB § 102 d); — construct ⟦HELY⟧ כֶּסֶף בְּתוֺךְ כּוּר Ezek 22:22 like a melting of silver in a smelting-pot.

- A: `כְּהִתּוּךָ`
- B: `כְּהִתּוּךְ`

**Versek (TAHOT):**

- Ez 22:22: כְּהִתּוּךְ כֶּסֶף בְּתוֹךְ כּוּר כֵּן תֻּתְּכוּ בְתוֹכָהּ וִידַעְתֶּם כִּי אֲנִי יְהוָה שָׁפַכְתִּי חֲמָתִי עֲלֵיכֶם

**Sefaria (tévedhet):** nincs

## T48fd73b815df (H0907 בַּד)

> **Az előző szakasz vége:** …III. [בַּד] noun masculine only Plural בַּדִּים.

> **Szakasz:** empty, idle talk (Phoenician CIS^3, 6 listen not to בדנם = Hebrew בַּדֵּיהֶם; compare vain talk), especially with collateral idea of imaginary pretensions or claims: Job 11:3 בַּדֶּיךָ ⟦HELY⟧ thy idle talk brings men to silence (|| וַתִּלְעַג), Isa 16:6 (of Moab) לֹא כֵן בַּדָּיו his boastings are not right (unfounded), hence Jer 48:30.

> **A következő szakasz eleje:** b. concrete empty talkers, praters (compare Late Hebrew בַּדָּאָה, Syriac ܒܳܕܽܘܝܳܐ, liar), of false prophets, Isa 44:25; Jer 50:36.…

- A: `מְתִים יַחֲרִישׁוּ`
- B: `מְתִיםיַחֲרִישׁוּ`

**Versek (TAHOT):**

- Jób 11:3: בַּדֶּיךָ מְתִים יַחֲרִישׁו וַתִּלְעַג וְאֵין מַכְלִם
- Ézs 16:6: שָׁמַעְנוּ גְאוֹן מוֹאָב גֵּא מְאֹד גַּאֲוָתוֹ וּגְאוֹנוֹ וְעֶבְרָתוֹ לֹא כֵן בַּדָּיו

**Sefaria (tévedhet):** ܐ vain talk), especially with collat. idea of imaginary pretensions or claims: Jb 11:3 בַּדֶּיךָ מְתִים יַחֲרִישׁוּ thy idle talk brings men to silence (‖ וַתִּלְעַג), Is 16:6 (of Moab) לֹא

## Tf9899f74355a (H7651 שֶׁ֫בַע)

> **Az előző szakasz vége:** …ם Gen 33:3 (J), Lev 4:6 (P) + 17 t.; שׁ׳ בָּאַמָּה רָחְבָּהּ 1Kin 6:6; after noun Ezek 40:20, 26; noun omitted Job 5:19; Prov 6:16, + (= שׁ׳ פְּעָמִים) Lev 26:18, 21, 24, 28 (H), Psa 119:164; Prov 24:16

> **Szakasz:** שִׁבְעָה before masculine plural noun Num 23:1 (3 t. in verse) (E) + 40 t. + Job 42:13 (read שׁ׳ for שִׁבְעָ֫נָה Ges^§ 97c and most); + (distributive) ⟦HELY⟧ Zech 4:2; after noun Gen 7:4 (J), Exod 25:37 (P) + 12 t. (P Chronicles Daniel Proverbs); noun omitted 1Sam 2:5 9t., including שׁ׳ as ordinal, see below; but read שְׂבָכָה for שִׁבְעָה 1Kin 7:17 (twice in verse) ᵐ5 Th Kmp Klo Benz Kit Bur; also שׁ׳ ׳שׁ distributive = 7 each Gen 7:2-3,(J); as predicate 46:25 (P),

> **A következő szakasz eleje:** c. שִׁבְעַת, before plural noun Num 23:4 (E), 8:2 (P), Ezek 45:23 (twice in verse); Job 2:13 (twice in verse) + 97 t., incl שׁ׳ יָמִים Gen 8:10 (J), + 88 t. + Ezek 45:21 (read שִׁבְעַת for שְׁבֻעוֺת Vrss …

- A: `שׁ׳ וְשׁ׳`
- B: `׳שׁ ׳וְשׁ`

**Versek (TAHOT):**

- Zak 4:2: וַיֹּאמֶר אֵלַי מָה אַתָּה רֹאֶה וָאֹמַר רָאִיתִי וְהִנֵּה מְנוֹרַת זָהָב כֻּלָּהּ וְגֻלָּהּ עַל רֹאשָׁהּ וְשִׁבְעָה נֵרֹתֶיהָ עָלֶיהָ שִׁבְעָה וְשִׁבְעָה מוּצָקוֹת לַנֵּרוֹת אֲשֶׁר עַל רֹאשָׁהּ
- 1Móz 7:4: כִּי לְיָמִים עוֹד שִׁבְעָה אָנֹכִי מַמְטִיר עַל הָאָרֶץ אַרְבָּעִים יוֹם וְאַרְבָּעִים לָיְלָה וּמָחִיתִי אֶת כָּל הַיְקוּם אֲשֶׁר עָשִׂיתִי מֵעַל פְּנֵי הָאֲדָמָה
- 2Móz 25:37: וְעָשִׂיתָ אֶת נֵרֹתֶיהָ שִׁבְעָה וְהֶעֱלָה אֶת נֵרֹתֶיהָ וְהֵאִיר עַל עֵבֶר פָּנֶיהָ
- Jób 42:13: וַיְהִי לוֹ שִׁבְעָנָה בָנִים וְשָׁלוֹשׁ בָּנוֹת
- 4Móz 23:1: וַיֹּאמֶר בִּלְעָם אֶל בָּלָק בְּנֵה לִי בָזֶה שִׁבְעָה מִזְבְּחֹת וְהָכֵן לִי בָּזֶה שִׁבְעָה פָרִים וְשִׁבְעָה אֵילִים
- 1Sám 2:5: שְׂבֵעִים בַּלֶּחֶם נִשְׂכָּרוּ וּרְעֵבִים חָדֵלּוּ עַד עֲקָרָה יָלְדָה שִׁבְעָה וְרַבַּת בָּנִים אֻמְלָלָה

**Sefaria (tévedhet):** times + Jb 42:13 (read שׁ׳ for שִׁבְעָ֫נָה Ges§ 97 c and most); + (distrib.) שׁ׳ וְשׁ׳ Zc 4:2; after n. Gn 7:4 (J), Ex 25:37 (P) + 12 times (P

## T1d0ccff8c15e (H5221 נָכָה)

> **Az előző szakasz vége:** …:13 (מֵהֶם); with accusative of person + accusative of congnate meaning with verb Josh 10:20 (JE), Est 9:5, etc.; kill unwittingly, unintentionally הִכָּה בִבְלִי דַ֫עַת Deut 19:4; Josh 20:5 (both D).

> **Szakasz:** Smite = attack, attack and destroy a company Gen 32:9, 12; 34:30; Josh 8:21; Judg 8:11; 9:43; 2Kin 8:21; 2Chr 21:9; attack and capture a city Judg 1:8 1:12 = Josh 15:16 (JE), 7:3; 10:4 (JE), 1Sam 30:1; 1Kin 15:20 2Chr 16:4; 2Kin 15:16 (twice in verse); 1Chr 20:1; 2Chr 14:13; Jer 47:1; tents 1Chr 4:41; 2Chr 14:14; = sack a city לְפִי־חֶרֶב (slaying inhabitants), Josh 8:24; 19:47 (both J E), 10:28, 30, 32, 35, 37 compare 10:39 (all D), Judg 1:25; 20:37; 2Sam 15:14; especially defeat king or army (involving often overthrow, pursuit and slaughter), — approximately 95 t., — Gen 14:5, 15, 17; Num 14:45; 21:24 (JE), Josh 8:12; 10:10 (+ accusative of congnate meaning with verb), 10:10 (עַד location), 11:8 (twice in verse) (all J E), Deut 1:4; 2:33; 3:3; 4:46; 7:2; 29:6; Josh 10:33, 40 (מִןו֯עד location), 12:1, 6, 12; 13:12 (all D); Judg 1:5, 17; 1Sam 11:11 (עד temporal), 2Kin 13:17 (עַד־כַּלֵּה), 2Kin 3:24a + 3:24b (where read וַיָּבֹאוּ בוֺא וְהַכּוֺת and they went on defeating), Isa 10:20; Jer 37:10, etc.; insert וַיַּךְ or הִכָּה in 2Sam 8:13 Th Ke Kit Bu compare Dr, after ᵐ5; with ב object 1Sam 14:31; 23:2 (twice in verse) (ה locative — מִן); + לְפִי חֶרֶב Judg 20:48, etc.; of gods causing ⟦HELY⟧ 28:23; smite land = conquer, subjugate, sometimes ravage, Gen 14:7; Josh 10:40 (D), 1Sam 27:9; Jer 43:11; 46:13, compare Isa 14:6 (accusative of congnate meaning with verb); subject י׳ Num 32:4 (P); of י׳ smiting sea וְהִכָּה בַיָּם גַּלִּים Zech 10:11 (Bev^JPhoenician xviii. 35 (1889), 88 proposes גבלים).

> **A következő szakasz eleje:** 4 Of God,…

- A: `defeat2Chr`
- B: `defeat 2Chr`

**Versek (TAHOT):**

- 2Krón 28:23: וַיִּזְבַּח לֵאלֹהֵי דַרְמֶשֶׂק הַמַּכִּים בּוֹ וַיֹּאמֶר כִּי אֱלֹהֵי מַלְכֵי אֲרָם הֵם מַעְזְרִים אוֹתָם לָהֶם אֲזַבֵּחַ וְיַעְזְרוּנִי וְהֵם הָיוּ לוֹ לְהַכְשִׁילוֹ וּלְכָל יִשְׂרָאֵל
- Bír 20:48: וְאִישׁ יִשְׂרָאֵל שָׁבוּ אֶל בְּנֵי בִנְיָמִן וַיַּכּוּם לְפִי חֶרֶב מֵעִיר מְתֹם עַד בְּהֵמָה עַד כָּל הַנִּמְצָא גַּם כָּל הֶעָרִים הַנִּמְצָאוֹת שִׁלְּחוּ בָאֵשׁ
- 1Móz 14:7: וַיָּשֻׁבוּ וַיָּבֹאוּ אֶל עֵין מִשְׁפָּט הִוא קָדֵשׁ וַיַּכּוּ אֶת כָּל שְׂדֵה הָעֲמָלֵקִי וְגַם אֶת הָאֱמֹרִי הַיֹּשֵׁב בְּחַצְצֹן תָּמָר
- Józs 10:40: וַיַּכֶּה יְהוֹשֻׁעַ אֶת כָּל הָאָרֶץ הָהָר וְהַנֶּגֶב וְהַשְּׁפֵלָה וְהָאֲשֵׁדוֹת וְאֵת כָּל מַלְכֵיהֶם לֹא הִשְׁאִיר שָׂרִיד וְאֵת כָּל הַנְּשָׁמָה הֶחֱרִים כַּאֲשֶׁר צִוָּה יְהוָה אֱלֹהֵי יִשְׂרָאֵל
- 1Sám 27:9: וְהִכָּה דָוִד אֶת הָאָרֶץ וְלֹא יְחַיֶּה אִישׁ וְאִשָּׁה וְלָקַח צֹאן וּבָקָר וַחֲמֹרִים וּגְמַלִּים וּבְגָדִים וַיָּשָׁב וַיָּבֹא אֶל אָכִישׁ
- 1Sám 23:2: וַיִּשְׁאַל דָּוִד בַּיהוָה לֵאמֹר הַאֵלֵךְ וְהִכֵּיתִי בַּפְּלִשְׁתִּים הָאֵלֶּה וַיֹּאמֶר יְהוָה אֶל דָּוִד לֵךְ וְהִכִּיתָ בַפְּלִשְׁתִּים וְהוֹשַׁעְתָּ אֶת קְעִילָה

**Sefaria (tévedhet):** 31; 23:2(×2) (ה loc.—מִן); + לְפִי חֶרֶב Ju 20:48, etc.; of gods causing defeat 2 Ch 28:23; smite land = conquer, subjugate, sometimes ravage, Gn 14:7; Jos 10:40

## T05e8c1880b09 (H4853 מַשָּׂא)

> **Az előző szakasz vége:** …H4853. massa

> **Szakasz:** ⟦HELY⟧ מַשָּׂא noun masculine^Psa 38:5 load, burden, lifting, bearing, tribute; — מ׳ absolute Neh 13:19 +; construct 2Kin 5:17 +; suffix מַשָּׂאוֺ Exod 23:5 2t.; מַשַּׂאֲכֶם Deut 1:12; מַשָּׂאָם Num 4:27 2t.; —

> **A következő szakasz eleje:** 1 load, burden of ass Exod 23:5 (E), mules 2Kin 5:17, camels 8:9, compare Isa 46:1-2, hanging on a peg 22:25 (figurative); forbidden on Sabbath Jer 17:21-22, 24, 27; Neh 13:15, 19; figurative of peopl…

- A: `' II.`
- B: `II.`

**Versek (TAHOT):**

- Zsolt 38:5: כִּי עֲוֹנֹתַי עָבְרוּ רֹאשִׁי כְּמַשָּׂא כָבֵד יִכְבְּדוּ מִמֶּנִּי
- Neh 13:19: וַיְהִי כַּאֲשֶׁר צָלֲלוּ שַׁעֲרֵי יְרוּשָׁלִַם לִפְנֵי הַשַּׁבָּת וָאֹמְרָ הוַיִּסָּגְרוּ הַדְּלָתוֹת וָאֹמְרָ האֲשֶׁר לֹא יִפְתָּחוּם עַד אַחַר הַשַּׁבָּת וּמִנְּעָרַי הֶעֱמַדְתִּי עַל הַשְּׁעָרִים לֹא יָבוֹא מַשָּׂא בְּיוֹם הַשַּׁבָּת
- 2Kir 5:17: וַיֹּאמֶר נַעֲמָן וָלֹא יֻתַּן נָא לְעַבְדְּךָ מַשָּׂא צֶמֶד פְּרָדִים אֲדָמָה כִּי לוֹא יַעֲשֶׂה עוֹד עַבְדְּךָ עֹלָה וָזֶבַח לֵאלֹהִים אֲחֵרִים כִּי אִם לַיהוָה

**Sefaria (tévedhet):** nincs

## Td9c971cf8531 (H2635 חֲסַף)

> **Az előző szakasz vége:** …H2635. chasaph

> **Szakasz:** חֲסַף noun [masculine] clay, potsherd (ᵑ7 id.; Christian-Palestinian Aramaic clay vessel, plural potsherds Schulth^68, Syriac […] potsherd; חצְבָא ᵑ7, Late Hebrew חָצָב clay vessel; Assyrian ⟦HELY⟧ id., jar (PS^1238), whence Arabic خَزَفٌ pottery Frä^169, but Sabean חסף jar, acc to Hom^ZMG xlvi (1892), 532; compare Ethiopic […] jar (transposed; Di^1265); see Biblical Hebrew [חַסְפַּם]); — ח׳ absolute Dan 2:41 (ח׳ פֶּחָר יְ), חֲסַ֑ף 2:33. 2:42; construct ח׳ טִינָא 2:41. 2:43; emphatic חַסְפָּא 2:34. 2:35. 2:43.v: 45.

- A: `—aƒbu,`
- B: `ḫaṣbu,`

**Versek (TAHOT):**

- Dán 2:41: וְדִי חֲזַיְתָה רַגְלַיָּ אוְאֶצְבְּעָתָ אמִנְּהֵן חֲסַף דִּי פֶחָר וּמִנְּהֵין פַּרְזֶל מַלְכוּ פְלִיגָה תֶּהֱוֵה וּמִן נִצְבְּתָ אדִי פַרְזְלָ אלֶהֱוֵא בַהּ כָּלקֳבֵל דִּי חֲזַיְתָה פַּרְזְלָ אמְעָרַב בַּחֲסַף טִינָ א
- Dán 2:33: שָׁקוֹהִי דִּי פַרְזֶל רַגְלוֹהִי מִנְּהֵין דִּי פַרְזֶל וּמִנְּהֵין דִּי חֲסַף
- Dán 2:42: וְאֶצְבְּעָת רַגְלַיָּ אמִנְּהֵין פַּרְזֶל וּמִנְּהֵין חֲסַף מִן קְצָת מַלְכוּתָ אתֶּהֱוֵה תַקִּיפָה וּמִנַּהּ תֶּהֱוֵה תְבִירָה
- Dán 2:43: וְדִי חֲזַיְתָ פַּרְזְלָ אמְעָרַב בַּחֲסַף טִינָ אמִתְעָרְבִין לֶהֱוֹן בִּזְרַע אֲנָשָׁ אוְלָא לֶהֱוֹן דָּבְקִין דְּנָה עִם דְּנָה הֵא כְדִי פַרְזְלָ אלָא מִתְעָרַב עִם חַסְפָּ א
- Dán 2:34: חָזֵה הֲוַיְתָ עַד דִּי הִתְגְּזֶרֶת אֶבֶן דִּי לָא בִידַיִן וּמְחָת לְצַלְמָ אעַל רַגְלוֹהִי דִּי פַרְזְלָ אוְחַסְפָּ אוְהַדֵּקֶת הִמּוֹן
- Dán 2:35: בֵּאדַיִן דָּקוּ כַחֲדָה פַּרְזְלָ אחַסְפָּ אנְחָשָׁ אכַּסְפָּ אוְדַהֲבָ אוַהֲווֹ כְּעוּר מִן אִדְּרֵי קַיִט וּנְשָׂא הִמּוֹן רוּחָ אוְכָל אֲתַר לָא הִשְׁתֲּכַח לְהוֹן וְאַבְנָ אדִּי מְחָת לְצַלְמָ אהֲוָת לְטוּר רַב וּמְלָת כָּל אַרְעָ א

**Sefaria (tévedhet):** potsherds Schulth 68, Syriac ܚܶܨܦܳܐ potsherd; 𝔗 חַצְבָא, NH חָצָב clay vessel; Assyrian ḫaṣbu, id.; ܚܨܰܦ jar (PS 1238), whence Arabic خَزَفٌ pottery Frä 169

## T9cef04263d70 (H7843 שָׁחַת)

> **Az előző szakasz vége:** …H7843. shachath

> **Szakasz:** [שָׁחַת] verb go to ruin (?), only derived species (Late Hebrew Hiph`il = Biblical Hebrew, Ecclus. שחיתה Ecclesiasticus 30:11 corrupt act; Arabic سَحَتَ extirpate; Ethiopic ሰሐጠ injure, violate; Tel Amarna šaḫâtu is fall (especially of city), be prostrate (? of land), perhaps Canaanism (see Wkl^TelAm. Vocab.), Assyrian possibly šêtu, flee, escape (compare אבד); Old Aramaic (Zinjirli) שחת destroy Lzb^374, Aramaic שְׁחַת, […] (assimilation of […]), ⟦HELY⟧ — very improbable Gerber^179denominative from שַׁחַת); —

> **A következő szakasz eleje:** Niph`al be marred, spoiled, Perfect3masculine singular נִשְׁחַת, of waistcloth Jer 13:7, vessel 18:4; be injured, or even (hyperb.) ruined, Imperfect3feminine singular תִּשָּׁחֵת Exod 8:20 (J) of land …

- A: `multilate;`
- B: `mutilate;`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** nincs

## T7641dcf1c167 (H4487 מָנָה)

> **Az előző szakasz vége:** …be reckoned, assigned (a place), of servant of י׳ Isa 53:12 (with אֶת פּשְׁעִים).

> **Szakasz:** (late and in poetry) (Biblical Aramaic and ᵑ7. מַנִּי); — Perfect מִנָּה Dan 1:10-11, מִנּוּ Job 7:3; Imperfect וַיְמַן Jonah 2:1 4t.; Imperative מַן Psa 61:8; appoint, ordain, food Dan 1:10, 1:5 (followed by לְ), officer 1:11 (followed by על); nights of weariness (לֵילוֺת עָמָל) Job 7:3 (subject indefinite; followed by לְ); in story of Jonah, object. fish Jonah 2:1, ricinus 4:6; worm 4:7, wind 4:8 (all subject ⟦HELY⟧ object חֶסֶד וֶאֱמֶת Psa 61:8 (subject י׳).

> **A következő szakasz eleje:** Pu`al Participle plural מְמֻנִּים 1Chr 9:29 appointed, of porters (followed by עַל).…

- A: `י׳);`
- B: `b>י׳);`

**Versek (TAHOT):**

- Jón 4:8: וַיְהִי כִּזְרֹחַ הַשֶּׁמֶשׁ וַיְמַן אֱלֹהִים רוּחַ קָדִים חֲרִישִׁית וַתַּךְ הַשֶּׁמֶשׁ עַל רֹאשׁ יוֹנָה וַיִּתְעַלָּף וַיִּשְׁאַל אֶת נַפְשׁוֹ לָמוּת וַיֹּאמֶר טוֹב מוֹתִי מֵחַיָּי
- Zsolt 61:8: יֵשֵׁב עוֹלָם לִפְנֵי אֱלֹהִים חֶסֶד וֶאֱמֶת מַן יִנְצְרֻהוּ
- Jón 4:7: וַיְמַן הָאֱלֹהִים תּוֹלַעַת בַּעֲלוֹת הַשַּׁחַר לַמָּחֳרָת וַתַּךְ אֶת הַקִּיקָיוֹן וַיִּיבָשׁ
- Jón 4:6: וַיְמַן יְהוָה אֱלֹהִים קִיקָיוֹן וַיַּעַל מֵעַל לְיוֹנָה לִהְיוֹת צֵל עַל רֹאשׁוֹ לְהַצִּיל לוֹ מֵרָעָתוֹ וַיִּשְׂמַח יוֹנָה עַל הַקִּיקָיוֹן שִׂמְחָה גְדוֹלָה
- Jón 2:1: וַיְמַן יְהוָה דָּג גָּדוֹל לִבְלֹעַ אֶת יוֹנָה וַיְהִי יוֹנָה בִּמְעֵי הַדָּג שְׁלֹשָׁה יָמִים וּשְׁלֹשָׁה לֵילוֹת

**Sefaria (tévedhet):** obj. fish Jon 2:1, ricinus 4:6, worm v 7, wind v 8 (all subj. י׳); obj. חֶסֶד וֶאֱמֶת ψ 61:8 (subj. י׳). Pu. Pt. pl. מְמֻנִּים 1 Ch

## Tad313d5680b4 (H2667 חֹ֫פֶשׁ)

> **Az előző szakasz vége:** …H2667. chophesh

> **Szakasz:** חֹ֫פֶשׁ noun [masculine] very dubious; only לְרִכְבָּה ⟦HELY⟧ Ezek 27:20 wide-spread (?) garments for riding, i.e. saddle-cloths, according to Thes Sm Co Da and others; but meaning spread for √ purely conjectural; Gr suggests, plausibly, חֵ֫פֶץ (q. v.)

- A: `בִּגְדֵי־תֹ֫פֶשׁ`
- B: `בִּגְדֵי־חֹ֫פֶשׁ`

**Versek (TAHOT):**

- Ez 27:20: דְּדָן רֹכַלְתֵּךְ בְבִגְדֵי חֹפֶשׁ לְרִכְבָּה

**Sefaria (tévedhet):** חֹ֫פֶשׁ n.[m.] very dub.; only בִּגְדֵי־חֹ֫פֶשׁ לְרִכְבָּה Ez 27:20 wide-spread (?) garments for riding, i.e. saddle-cloths, according to Thes Sm Co Da al

## Tc0fffaeafe51 (H3559 כּוּן)

> **Az előző szakasz vége:** …Perfect be established: מי׳ מִצְעֲדֵי־גֶבֶר כּוֺנָ֑נוּ Psa 37:23 from י׳ are a man's steps established; = be prepared כּוֺנָנ֑וּ Ezek 28:13 but strike out Co Da after A B ᵑ6 and others

> **Szakasz:** Imperfect; be established, of house, 3 masculine singular יִתְכּוֺנָ֑ן Prov 24:3 (|| יִבָּנֶה), of nation, 2 feminine singular תִּכּוֺנָ֑נִי (Ges^§ 54. 2. b) Isa 54:14; 3feminine singular תִּכּוֺנֵן = be restored, of city Num 21:27 (J E; || תִּבָּנֶה); set oneself, take one's ⟦HELY⟧ plural יִכּוֺנָ֑נוּ Psa 59:5.

- A: `stand3masculine`
- B: `stand 3masculine`

**Versek (TAHOT):**

- Zsolt 59:5: בְּלִי עָוֹן יְרוּצוּ ןוְיִכּוֹנָנוּ עוּרָ הלִקְרָאתִי וּרְאֵה
- 4Móz 21:27: עַל כֵּן יֹאמְרוּ הַמֹּשְׁלִים בֹּאוּ חֶשְׁבּוֹן תִּבָּנֶה וְתִכּוֹנֵן עִיר סִיחוֹן
- Ézs 54:14: בִּצְדָקָה תִּכּוֹנָנִי רַחֲקִי מֵעֹשֶׁק כִּי לֹא תִירָאִי וּמִמְּחִתָּה כִּי לֹא תִקְרַב אֵלָיִךְ

**Sefaria (tévedhet):** a road Dt 19:3, a sacrifice Zp 1:7, ambuscades Je 51:12, one’s work Pr 24:27, materials for (לְ) temple 1 Ch 22:3, 14, also v 14

## T458a1f7d8986 (H8064 שָׁמַיִם)

> **Az előző szakasz vége:** …osh 8:20(J), Exod 9:8, 10 (P), Job 2:12; Judg 13:20; 20:40; 2Chr 6:13; עַל־הַשָּׁמַיִם Exod 9:22-23, 10:21-22,(all E), ׳אֶלשֿׁ Deut 32:40 (poem), Dan 12:7, שׁ׳ alone 1Kin 8:22, 54; Job 35:5; Prov 23:5.

> **Szakasz:** as abode of God (י׳) 1Kin 8:30, 32 +? Psa 2:3; Isa 66:1, etc., compare ׳רֹכֵבשׁ Deut 33:26(poem), Psa 68:34, whence he rains brimstone Gen 19:24 (J), bread Exod 16:4 (E), compare Neh 9:15, casts hailstones Josh 11:11 (E), talks with Israel Exod 20:22 (E; Gi 20:19) +, compare Gen 21:17; 22:11, 15 (E), looks down Deut 26:15 +, hears his people Psa 20:7+ 10 t. Chronicles, etc.; he thunders בַּשּׁ׳ 1Sam 2:10; Psa 18:14,|| ⟦HELY⟧ 2Sam 22:14; he bends (נטה) שׁ׳ to come down 22:10= Psa 18:10, compare 144:5 and (rend) Isa 63:19; נִפְּתְּחוּ הַשּׁ׳ Ezek 1:1 in vision of God, compare שַׁעַר הַשּׁ׳ Gen 28:17 (E; + אֱלֹהִים בֵּית); though even שְׁמֵי הַשּׁ׳ the highest heuvens cannot hold him Deut 10:14; 1Kin 8:27; 2Chr 6:18, 2:5; Neh 9:6; Psa 148:4, שְׁמֵי שְׁמֵי־קֶדֶם 68:34; he is called אֱלֹהֵי הַשּׁ׳ (post-exilic title) Ezra 1:2 2Chr 36:23; + 11 t. Ezra Nehemiah; Jonah 1:9 (compare Aramaic, Dan 2:18-19, 37, 44; in Gen 24:7 add with הָאָרֶץ וֵאלֹהֵי ᵐ5, as 24:3), ׳אֵלהַֿשׁ Psa 136:26; his sword is בַּשׁ׳ Isa 34:5, but also his חֶסֶד Psa 36:6, צֶדֶק 85:12, אֱמוּנָח 89:3, his word fixed 119:89. — שׁ׳ are שָׁמָיו (of Israel) Deut 33:28 (poem), שְׁמֵיכֶם Lev 26:19; שָׁמֶיךָ Psa 8:4; 144:5, שְׁמֵי י׳ Lam 3:66, שׁ׳ קָדְשׁוֺ Psa 20:7.

> **A következő szakasz eleje:** b. Elijah taken up הַשּׁ׳ in whirlwind 2Kin 2:1, compare 2:11.…

- A: `׳מִןשֿׁ`
- B: `מִן־שׁ׳`

**Versek (TAHOT):**

- 2Sám 22:14: יַרְעֵם מִן שָׁמַיִם יְהוָה וְעֶלְיוֹן יִתֵּן קוֹלוֹ
- Zsolt 18:14: וַיַּרְעֵם בַּשָּׁמַיִם יְהוָה וְעֶלְיוֹן יִתֵּן קֹלוֹ בָּרָד וְגַחֲלֵי אֵשׁ
- 1Sám 2:10: יְהוָה יֵחַתּוּ מְרִיבָיו עָלָיו בַּשָּׁמַיִם יַרְעֵם יְהוָה יָדִין אַפְסֵי אָרֶץ וְיִתֶּן עֹז לְמַלְכּוֹ וְיָרֵם קֶרֶן מְשִׁיחוֹ
- 2Sám 22:10: וַיֵּט שָׁמַיִם וַיֵּרַד וַעֲרָפֶל תַּחַת רַגְלָיו
- Zsolt 18:10: וַיֵּט שָׁמַיִם וַיֵּרַד וַעֲרָפֶל תַּחַת רַגְלָיו
- Zsolt 20:7: עַתָּה יָדַעְתִּי כִּי הוֹשִׁיעַ יְהוָה מְשִׁיחוֹ יַעֲנֵהוּ מִשְּׁמֵי קָדְשׁוֹ בִּגְבֻרוֹת יֵשַׁע יְמִינוֹ

**Sefaria (tévedhet):** nincs

## T0bae56a55b0d (H3833 לָבִיא)

> **Az előző szakasz vége:** …H3833. labiy

> **Szakasz:** ⟦HELY⟧ noun [masculine, feminine] lion; — only plural and figurative of foes נַפְשִׁי בְּתוֺךְ לְבָאִם Psa 57:5; of Assyrians לִבְאֹתָ֑יו Nahum 2:13 (|| גֹּרֹתָיו; suffix reference to אַרְיֵה).

> **A következő szakasz eleje:** לְבִיָּא noun feminine lioness (on format see Lag^BN 93); — Ezek 19:2 (|| אֲרָיוֺת) figurative of mother of Israel…

- A: `[לְבִי]`
- B: `' [לְבִי]`

**Versek (TAHOT):**

- Zsolt 57:5: נַפְשִׁי בְּתוֹךְ לְבָאִם אֶשְׁכְּבָה לֹהֲטִים בְּנֵי אָדָם שִׁנֵּיהֶם חֲנִית וְחִצִּים וּלְשׁוֹנָם חֶרֶב חַדָּה

**Sefaria (tévedhet):** nincs

## T5f93a231fa5f (H4676 מַצֵּבָה)

> **Az előző szakasz vége:** … where insert מ׳, or read מ׳ for מִזְבֵּחַ ᵑ0 (We Di Now^Archaeology ii.18), set up (שׂים), חציב הרים, in token of an agreement 31:45, 51, 52 (twice in verse) (all E); over grave 35:20 (twice in verse)

> **Szakasz:** especially of sacred stones or pillars in connection with altar, erected (בנה) by Moses Exod 24:4 (E; 12 pillars), Hosea 3:4; 10:1-2, Isa 19:19; conjecture also 2Kin 12:10 for מִזְבֵּחַ ᵑ0 Sta^ZAW v (1885), 296 Now^Archaeology l.c., but dubious, see Benz^on the passage; (usually + אֲשֵׁרִים etc.): of Canaanites Exod 23:24 (E), 34:13 (J), Deut 7:5; 12:3 compare מ׳ הַבַּעַל 2Kin 3:2; 10:26-27, Tyre, מ׳ עֻזֵּךְ, Ezek 26:11, of obelisks of Heliopolis in Egypt; condemned for Israel by Deuteronomic code, and Deuteronomist redaction of Kings: Deut 16:22; 1Kin 14:23; 2Kin 17:10; 18:4; 23:14; 2Chr 14:2; 31:1; compare Micah 5:12; Lev 26:1 (H). — On ⟦HELY⟧ see further Now^Archaeology ii.18 f. Benz^Archaeology 380 f. Dr^Deut 16:21f. We^Skizzen iii.99, 165 RS^Sem.i.184 ff. 437.f; 2d ed. 204 ff. 456 f.; K. 50. **On this see also Lagrange^Études Bibl. 197 ff. and review by Bau^ZMG lvii (1903), 830; also GFM^EB MASSEBAH Sta^Bib. Theol. i. § 55 OCWhitehouse^Hast. DB PILLAR. — Judg 9:6 see [ נָצַב] Hoph`al 2. stock, stump of tree Isa 6:13 a (in simile), so 6:13 b (figurative; but probably strike out as gloss).

- A: `maƒƒ¢b¹`
- B: `maṣṣēbā`

**Versek (TAHOT):**

- 3Móz 26:1: לֹא תַעֲשׂוּ לָכֶם אֱלִילִם וּפֶסֶל וּמַצֵּבָה לֹא תָקִימוּ לָכֶם וְאֶבֶן מַשְׂכִּית לֹא תִתְּנוּ בְּאַרְצְכֶם לְהִשְׁתַּחֲוֹת עָלֶיהָ כִּי אֲנִי יְהוָה אֱלֹהֵיכֶם
- Mik 5:13: וְהִכְרַתִּי פְסִילֶיךָ וּמַצֵּבוֹתֶיךָ מִקִּרְבֶּךָ וְלֹא תִשְׁתַּחֲוֶה עוֹד לְמַעֲשֵׂה יָדֶיךָ
- 2Krón 31:1: וּכְכַלּוֹת כָּל זֹאת יָצְאוּ כָּל יִשְׂרָאֵל הַנִּמְצְאִים לְעָרֵי יְהוּדָה וַיְשַׁבְּרוּ הַמַּצֵּבוֹת וַיְגַדְּעוּ הָאֲשֵׁרִים וַיְנַתְּצוּ אֶת הַבָּמוֹת וְאֶת הַמִּזְבְּחֹת מִכָּל יְהוּדָה וּבִנְיָמִן וּבְאֶפְרַיִם וּמְנַשֶּׁה עַד לְכַלֵּה וַיָּשׁוּבוּ כָּל בְּנֵי יִשְׂרָאֵל אִישׁ לַאֲחֻזָּתוֹ לְעָרֵיהֶם
- 2Krón 14:3: וַיָּסַר אֶת מִזְבְּחוֹת הַנֵּכָר וְהַבָּמוֹת וַיְשַׁבֵּר אֶת הַמַּצֵּבוֹת וַיְגַדַּע אֶת הָאֲשֵׁרִים
- 2Kir 23:14: וְשִׁבַּר אֶת הַמַּצֵּבוֹת וַיִּכְרֹת אֶת הָאֲשֵׁרִים וַיְמַלֵּא אֶת מְקוֹמָם עַצְמוֹת אָדָם
- 2Kir 18:4: הוּא הֵסִיר אֶת הַבָּמוֹת וְשִׁבַּר אֶת הַמַּצֵּבֹת וְכָרַת אֶת הָאֲשֵׁרָה וְכִתַּת נְחַשׁ הַנְּחֹשֶׁת אֲשֶׁר עָשָׂה מֹשֶׁה כִּי עַד הַיָּמִים הָהֵמָּה הָיוּ בְנֵי יִשְׂרָאֵל מְקַטְּרִים לוֹ וַיִּקְרָא לוֹ נְחֻשְׁתָּן

**Sefaria (tévedhet):** 14;, 2 Ch 14:2; 31:1; cf. Mi 5:12; Lv 26:1 (H).—On maṣṣēbā v. further NowArch. ii. 18 f. BenzArch. 380 f. Dr Dt. 16:21 f

## T604892028aee (H0921 בְּדַר)

> **Az előző szakasz vége:** …H921. bedar

> **Szakasz:** [בְּדַר] verb Pa`el scatter (so ᵑ7 Syriac; Biblical Hebrew ⟦HELY⟧ — Imperative masculine plural וּבַדַּ֫רוּ Dan 4:11 (accusative of thing).

- A: `[בָּוַר]);`
- B: `[בָּזַר]);`

**Versek (TAHOT):**

- Dán 4:11: קָרֵא בְחַיִל וְכֵן אָמַר גֹּדּוּ אִילָנָ אוְקַצִּצוּ עַנְפוֹהִי אַתַּרוּ עָפְיֵהּ וּבַדַּרוּ אִנְבֵּהּ תְּנֻד חֵיוְתָ אמִן תַּחְתּוֹהִי וְצִפְּרַיָּ אמִן עַנְפוֹהִי

**Sefaria (tévedhet):** nincs

## Tf5ae20a24f96 (H7293 רַ֫הַב)

> **Az előző szakasz vége:** …H7293. Rahab

> **Szakasz:** רַ֫הַב noun [masculine] literally storm, arrogance, but only as names, ⟦HELY⟧ — absolute ר׳ Isa 30:7, רָ֑הַב Job 9:13 +; —

> **A következő szakasz eleje:** 1 mythical sea monster (compare Barton^JAOS xiv.1 (1891), 22 f.): עֹזְרֵי ר׳ Job 9:13; || יָם 26:12; Psa 89:11; || תַּנִּין Isa 51:9.…

- A: `v. infr.;`
- B: `v, infr;`

**Versek (TAHOT):**

- Ézs 30:7: וּמִצְרַיִם הֶבֶל וָרִיק יַעְזֹרוּ לָכֵן קָרָאתִי לָזֹאת רַהַב הֵם שָׁבֶת
- Jób 9:13: אֱלוֹהַּ לֹא יָשִׁיב אַפּוֹ תַּחְתָּיו שָׁחֲחוּ עֹזְרֵי רָהַב

**Sefaria (tévedhet):** רַ֫הַב n.[m.] lit. storm, arrogance, but only as names, v. infr.;—abs. ר׳ Is 30:7, רָ֑הַב Jb 9:13 +;— 1. mythical sea monster (cf. Barton

## T4df93ba85220 (H5061 נֶ֫גַע)

> **Az előző szakasz vége:** …stroke, wound, inflicted by man on man Deut 17:8; 21:5 (|| רִיב, Prov 6:33.

> **Szakasz:** stroke, metaphor, especially of a disease, regarded as sent by a divine chastisement, Gen 12:17 (J), Exod 11:1 (E), 2Sam 7:14 (נ׳ בְנֵי אָדָם, || שֵׁבֶט אֲנָשִׁים, i.e. customary, ordinary), 1Kin 8:37 2Chr 6:28 (both || מַחֲלָה); 1Kin 8:38 (נ׳ לְבָבוֺ = 2Chr 6:29 (נִגְעוֺ); Psa 91:10 (|| רָעָה); of Israel 38:12; 39:11 (|| תִּגְרַת יָָֽדְךָ), 89:33 (|| ⟦HELY⟧ see also Isa 53:8 (of suffering servant of י׳, נֶגַע לָ֑מוֺ).

> **A következő szakasz eleje:** 3 mark (60 t. Lev 13, 14), indeterm. Lev 13:5-6, (מִסְפַּחַת), 13:17; 13:29; 13:30; 13:32; 13:43; 13:44; of leprosy, regarded as the heavy touch or stroke of a disease, נ׳ צָרַ֫עַת 13:2 +; 13:51 (צָרַ…

- A: `שֵׁכֶט);`
- B: `שֵׁבֶט);`

**Versek (TAHOT):**

- Zsolt 89:33: וּפָקַדְתִּי בְשֵׁבֶט פִּשְׁעָם וּבִנְגָעִים עֲוֹנָם
- Ézs 53:8: מֵעֹצֶר וּמִמִּשְׁפָּט לֻקָּח וְאֶת דּוֹרוֹ מִי יְשׂוֹחֵחַ כִּי נִגְזַר מֵאֶרֶץ חַיִּים מִפֶּשַׁע עַמִּי נֶגַע לָמוֹ
- Zsolt 39:11: הָסֵר מֵעָלַי נִגְעֶךָ מִתִּגְרַת יָדְךָ אֲנִי כָלִיתִי
- Zsolt 38:12: אֹהֲבַי וְרֵעַי מִנֶּגֶד נִגְעִי יַעֲמֹדוּ וּקְרוֹבַי מֵרָחֹק עָמָדוּ
- Zsolt 91:10: לֹא תְאֻנֶּה אֵלֶיךָ רָעָה וְנֶגַע לֹא יִקְרַב בְּאָהֳלֶךָ
- 2Krón 6:29: כָּל תְּפִלָּה כָל תְּחִנָּה אֲשֶׁר יִהְיֶה לְכָל הָאָדָם וּלְכֹל עַמְּךָ יִשְׂרָאֵל אֲשֶׁר יֵדְעוּ אִישׁ נִגְעוֹ וּמַכְאֹבוֹ וּפָרַשׂ כַּפָּיו אֶל הַבַּיִת הַזֶּה

**Sefaria (tévedhet):** 29 (נִגְעוֹ); ψ 91:10 (‖ רָעָה); of Israel 38:12; 39:11 (‖ תִּגְרַת יָֽדְךָ), 89:33 (‖ שֵׁבֶט); v. also Is 53:8 (of suffering servant of י׳, נֶגַע לָ֑מוֹ). 3. mark

## T2c2d3edf9d77 (H2336 חוֹחַ)

> **Az előző szakasz vége:** …late,

> **Szakasz:** hook or ring, in jaw of crocodile with תִּקֹּב Job 40:26 (|| בְּאַפּוֺ אַגְמֹן הֲתָשִׂים); of captive וַיִּלְכְּדוּ אֶת־מְנַשֶּׁה ⟦HELY⟧ 33:11 (compare חַח).

- A: `בַּחֹחִים 2Chr`
- B: `בַּחֹחִים2Chr`

**Versek (TAHOT):**

- 2Krón 33:11: וַיָּבֵא יְהוָה עֲלֵיהֶם אֶת שָׂרֵי הַצָּבָא אֲשֶׁר לְמֶלֶךְ אַשּׁוּר וַיִּלְכְּדוּ אֶת מְנַשֶּׁה בַּחֹחִים וַיַּאַסְרֻהוּ בַּנְחֻשְׁתַּיִם וַיּוֹלִיכֻהוּ בָּבֶלָ ה
- Jób 41:2: הֲתָשִׂים אַגְמוֹן בְּאַפּוֹ וּבְחוֹחַ תִּקּוֹב לֶחֱיוֹ

**Sefaria (tévedhet):** jaw of crocodile c. תִּקֹּב Jb 40:26 (‖ הֲתָשִׂים אַגְמֹן בְּאַפּוֹ); of captive וַיִּלְכְּדוּ אֶת־מְנַשֶּׁה בַּחֹחִים 2 Ch 33:11 (cf. חַח

## T6bf14c153ee1 (H7156 קִרְיָתַ֫יִם)

> **Az előző szakasz vége:** …קִרְיָתַ֫יִם proper name, of a location Καριαθαιμ (perhaps double city (dual), yet in General on יִַ֯ם in proper name, of a location see Ges^§ 88c); —

> **Szakasz:** in Moab (MI^10) Jer 48:1 (תָ֑יִם-), 48:23, so קִרְיָתָ֑יְמָה Ezek 25:9 Qr (Kt קריתמה); Reubenite city according to Num 32:37 (תָ֑יִם-) Josh 13:19; שָׁוֵה קִרְיָתָ֑יִם Gen 14:5 plain of Kiryathaim (see שָׁוֵה); modern †urêyât, approximately 1 4-Janmiles southeast from (Mt.) ⟦HELY⟧ (עֲטָרוֺת), and 6 4-Marmiles north-northwest from Dibon; GASm^Geogr. 567 f. Buhl^Geogr. 267.

> **A következő szakasz eleje:** 2 Levitical city in Naphtali 1Chr 6:61, = קַרְתָּן || Josh 21:32 (Θεμμων, ᵐ5^L Καρθαν).…

- A: `ʿAṭṭarus`
- B: `±A‰‰arus`

**Versek (TAHOT):**

- 1Móz 14:5: וּבְאַרְבַּע עֶשְׂרֵה שָׁנָה בָּא כְדָרְלָעֹמֶר וְהַמְּלָכִים אֲשֶׁר אִתּוֹ וַיַּכּוּ אֶת רְפָאִים בְּעַשְׁתְּרֹת קַרְנַיִם וְאֶת הַזּוּזִים בְּהָם וְאֵת הָאֵימִים בְּשָׁוֵה קִרְיָתָיִם

**Sefaria (tévedhet):** 5 plain of Ḳiryathaim (v. שָׁוֵה); mod. Ḳurêyât, c. 1 1/4 m. SE. from (Mt.) ʿAṭṭarus (עֲטָרוֹת), and 6 3/4 m. NNW. from Dibon; GASmGeogr. 567 f. BuhlGeogr. 267

## T6ece66a23e03 (H3247 יְסוֹד)

> **Az előző szakasz vége:** …undation, base, absolute יְסוֺד Hab 3:13 2t.; construct id. Exod 29:12 9t.; suffix יְסֹדוֺ; Ezek 13:14; יְסוֺדָם Job 4:19; 22:16; וִיסֹדֶיהָ Micah 1:6; יְסֹדֹתֶיהָ Lam 4:11; יְסוֺדוֺתֶיהָ Ezek 30:4; —

> **Szakasz:** foundation of city (wall) Micah 1:6; Psa 137:7, compare Lam 4:11; figurative of Egypt Ezek 30:4; שַׁעַר הַיְסוֺד2Chr 23:5 one of gates of temple (but read ⟦HELY⟧ סוּר 2Kin 11:6 or ׳שׁ סוּס [rather ׳שׁ הַסּוּסִים] Th Klo); figurative of men יס׳ בֶּעָפָר; || שֹׁכְנֵי בָֽתֵּי חֹמֶר Job 4:19, compare 22:16; of righteous Prov 10:25; of hostile prince under figure of house Hab 3:13 (details obscure, v^b probably corrupt, see We); of false prophecies under figure of wall of defence Ezek 13:14.

> **A következő szakasz eleje:** 2 base, bottom, of altar Exod 29:12; Lev 4:7, 18, 25, 30, 34; 5:9; 8:15; 9:9 (all P).…

- A: `שׁ׳`
- B: `׳שׁ`

**Versek (TAHOT):**

- 2Kir 11:6: וְהַשְּׁלִשִׁית בְּשַׁעַר סוּר וְהַשְּׁלִשִׁית בַּשַּׁעַר אַחַר הָרָצִים וּשְׁמַרְתֶּם אֶת מִשְׁמֶרֶת הַבַּיִת מַסָּח
- 2Krón 23:5: וְהַשְּׁלִשִׁית בְּבֵית הַמֶּלֶךְ וְהַשְּׁלִשִׁית בְּשַׁעַר הַיְסוֹד וְכָל הָעָם בְּחַצְרוֹת בֵּית יְהוָה
- Ez 30:4: וּבָאָה חֶרֶב בְּמִצְרַיִם וְהָיְתָה חַלְחָלָה בְּכוּשׁ בִּנְפֹל חָלָל בְּמִצְרָיִם וְלָקְחוּ הֲמוֹנָהּ וְנֶהֶרְסוּ יְסוֹדֹתֶיהָ
- Sir 4:11: כִּלָּה יְהוָה אֶת חֲמָתוֹ שָׁפַךְ חֲרוֹן אַפּוֹ וַיַּצֶּת אֵשׁ בְּצִיּוֹן וַתֹּאכַל יְסוֹדֹתֶיהָ
- Zsolt 137:7: זְכֹר יְהוָה לִבְנֵי אֱדוֹם אֵת יוֹם יְרוּשָׁלִָם הָאֹמְרִים עָרוּ עָרוּ עַד הַיְסוֹד בָּהּ
- Jób 4:19: אַף שֹׁכְנֵי בָתֵּי חֹמֶר אֲשֶׁר בֶּעָפָר יְסוֹדָם יְדַכְּאוּם לִפְנֵי עָשׁ

**Sefaria (tévedhet):** Ez 30:4; שַׁעַר הַיְסוֹד 2 Ch 23:5 one of gates of temple (but read שׁ׳ סוּר 2 K 11:6 or שׁ׳ סוּם [rather שׁ׳ הַסּוּסִים] Th Klo); fig

## T532fd907cd53 (H3988 מָאַס)

> **Az előző szakasz vége:** …, knowledge Hosea 4:6, divine תורה Amos 2:4; Isa 5:24; דבר 1Sam 15:23, 26, חקות Ezek 20:24, חקים2Kin 17:15; מוסר Job 5:17; Prov 3:11; variant reading things Isa 8:6; Ezek 21:15; Psa 118:22; Job 31:13.

> **Szakasz:** with בְ God rejects men 2Kin 17:20; Jer 6:30; 31:37; Psa 78:59; 78:67, that in which man confides Jer 2:37; men reject evil Isa 7:15-16, divine תורה Jer 6:19, דבר Isa 30:12; Jer 8:9 חקות Lev 26:15 (H); משׁפטים 26:43 (H), Ezek 5:6; 20:13, 16; ⟦HELY⟧ things, Num 14:31 (J) Isa 33:15; Jer 4:30; Psa 106:24.

> **A következő szakasz eleje:** 2 despise, with accusative, God subject שׂנאתי מאסתי חגיכם Amos 5:21 I hate, I despise your feasts; elsewhere men subject גם עוילים מ׳ בי Job 19:18 even young children despise me; אמ׳ חיי 9:21 I despis…

- A: `variant reading`
- B: `various`

**Versek (TAHOT):**

- Ez 20:13: וַיַּמְרוּ בִי בֵית יִשְׂרָאֵל בַּמִּדְבָּר בְּחֻקּוֹתַי לֹא הָלָכוּ וְאֶת מִשְׁפָּטַי מָאָסוּ אֲשֶׁר יַעֲשֶׂה אֹתָם הָאָדָם וָחַי בָּהֶם וְאֶת שַׁבְּתֹתַי חִלְּלוּ מְאֹד וָאֹמַר לִשְׁפֹּךְ חֲמָתִי עֲלֵיהֶם בַּמִּדְבָּר לְכַלּוֹתָם
- 4Móz 14:31: וְטַפְּכֶם אֲשֶׁר אֲמַרְתֶּם לָבַז יִהְיֶה וְהֵבֵיאתִי אֹתָם וְיָדְעוּ אֶת הָאָרֶץ אֲשֶׁר מְאַסְתֶּם בָּהּ
- Ez 5:6: וַתֶּמֶר אֶת מִשְׁפָּטַי לְרִשְׁעָה מִן הַגּוֹיִם וְאֶת חֻקּוֹתַי מִן הָאֲרָצוֹת אֲשֶׁר סְבִיבוֹתֶיהָ כִּי בְמִשְׁפָּטַי מָאָסוּ וְחֻקּוֹתַי לֹא הָלְכוּ בָהֶם
- Ézs 33:15: הֹלֵךְ צְדָקוֹת וְדֹבֵר מֵישָׁרִים מֹאֵס בְּבֶצַע מַעֲשַׁקּוֹת נֹעֵר כַּפָּיו מִתְּמֹךְ בַּשֹּׁחַד אֹטֵם אָזְנוֹ מִשְּׁמֹעַ דָּמִים וְעֹצֵם עֵינָיו מֵרְאוֹת בְּרָע
- 3Móz 26:43: וְהָאָרֶץ תֵּעָזֵב מֵהֶם וְתִרֶץ אֶת שַׁבְּתֹתֶיהָ בָּהְשַׁמָּה מֵהֶם וְהֵם יִרְצוּ אֶת עֲוֹנָם יַעַן וּבְיַעַן בְּמִשְׁפָּטַי מָאָסוּ וְאֶת חֻקֹּתַי גָּעֲלָה נַפְשָׁם
- Jer 4:30: וְאַתְּ שָׁדוּד מַה תַּעֲשִׂי כִּי תִלְבְּשִׁי שָׁנִי כִּי תַעְדִּי עֲדִי זָהָב כִּי תִקְרְעִי בַפּוּךְ עֵינַיִךְ לַשָּׁוְא תִּתְיַפִּי מָאֲסוּ בָךְ עֹגְבִים נַפְשֵׁךְ יְבַקֵּשׁוּ

**Sefaria (tévedhet):** 9, חקות Lv 26:15 (H); משׁפטים v 43 (H), Ez 5:6; 20:13, 16; var. things, Nu 14:31 (J) Is 33:15; Je 4:30 ψ 106:24. 2. despise

## Tcc885f8030e8 (H6566 פָּרַשׂ)

> **Az előző szakasz vége:** …hr 6:12; of almsgiving, כַּפָּהּ פָּֽרְשָׂה לֶעָנִי Prov 31:20; פ׳ יַד, with עַל of thing, Lam 1:10 of enemy's greed (si vera lectio, see Bu); spread out = display וּכְסִיל יִפְרשֹׁ אִוֶּלֶת Prov 13:16.

> **Szakasz:** spread covering over 2Sam 17:19 (מָסָךְ + עַל־פְּנֵי of thing), הַמַּכְבֵּר over (עַל) face of another 2Kin 8:15, כָּנָף skirt, עַל person Ruth 3:9; Ezek 16:8 (figurative of י׳); בֶּגֶּד with עַל of thing Num 4:7-8, ⟦HELY⟧ 13 with מִלְמָ֑עְלָה v6; כְּסוּי with עַל of thing 4:14; אֶת־הָאֹהֶל, with עַל־הַמִּשְׁכָּן Exod 40:19; שַׁחַר פָּרֻשׂ עַל־הֶהָרִים Joel 2:2; of י׳ פ׳ עָנָן לְמָסָךְ Psa 105:39. — Micah 3:3; Lam 4:4 see פָּרַס.

> **A következő szakasz eleje:** Niph`al Imperfect3masculine plural יִכָר֑שׂוּ Ezek 17:21 they shall be scattered לְכָל־רוּחַ; 34:12 read probably Participle צאֹן נִפְרָשׂוֺת for שׁוֺת-, Hä Krae; on emendation of context see especially …

- A: `11,`
- B: `:4:11,`

**Versek (TAHOT):**

- 4Móz 4:7: וְעַל שֻׁלְחַן הַפָּנִים יִפְרְשׂוּ בֶּגֶד תְּכֵלֶת וְנָתְנוּ עָלָיו אֶת הַקְּעָרֹת וְאֶת הַכַּפֹּת וְאֶת הַמְּנַקִּיֹּת וְאֵת קְשׂוֹת הַנָּסֶךְ וְלֶחֶם הַתָּמִיד עָלָיו יִהְיֶה
- 4Móz 4:14: וְנָתְנוּ עָלָיו אֶת כָּל כֵּלָיו אֲשֶׁר יְשָׁרְתוּ עָלָיו בָּהֶם אֶת הַמַּחְתֹּת אֶת הַמִּזְלָגֹת וְאֶת הַיָּעִים וְאֶת הַמִּזְרָקֹת כֹּל כְּלֵי הַמִּזְבֵּחַ וּפָרְשׂוּ עָלָיו כְּסוּי עוֹר תַּחַשׁ וְשָׂמוּ בַדָּיו
- Ez 16:8: וָאֶעֱבֹר עָלַיִךְ וָאֶרְאֵךְ וְהִנֵּה עִתֵּךְ עֵת דֹּדִים וָאֶפְרֹשׂ כְּנָפִי עָלַיִךְ וָאֲכַסֶּה עֶרְוָתֵךְ וָאֶשָּׁבַע לָךְ וָאָבוֹא בִבְרִית אֹתָךְ נְאֻם אֲדֹנָי יְהוִה וַתִּהְיִי לִי
- Ruth 3:9: וַיֹּאמֶר מִי אָתּ וַתֹּאמֶר אָנֹכִי רוּת אֲמָתֶךָ וּפָרַשְׂתָּ כְנָפֶךָ עַל אֲמָתְךָ כִּי גֹאֵל אָתָּה
- 2Móz 40:19: וַיִּפְרֹשׂ אֶת הָאֹהֶל עַל הַמִּשְׁכָּן וַיָּשֶׂם אֶת מִכְסֵה הָאֹהֶל עָלָיו מִלְמָעְלָ הכַּאֲשֶׁר צִוָּה יְהוָה אֶת מֹשֶׁה
- 2Kir 8:15: וַיְהִי מִמָּחֳרָת וַיִּקַּח הַמַּכְבֵּר וַיִּטְבֹּל בַּמַּיִם וַיִּפְרֹשׂ עַל פָּנָיו וַיָּמֹת וַיִּמְלֹךְ חֲזָהאֵל תַּחְתָּיו

**Sefaria (tévedhet):** 3:9 Ez 16:8 (fig. of י׳); בֶּגֶד c. עַל rei Nu 4:7,8,11,13, c. מִלְמָ֑עְלָה v 6; כְּסוּי c. עַל rei v 14; אֶת־הָאֹהֶל, c

## T7a26d32504cd (H3126 יוֹנֵק)

> **Az előző szakasz vége:** …H3126. yoneq

> **Szakasz:** יוֺנֵק noun masculine young plant, sapling (sucker) — Isa 53:2 (|| ⟦HELY⟧ in simile of the suffering servant of י׳.

- A: `שׂרֶשׁ)`
- B: `שֹׁרֶשׁ)`

**Versek (TAHOT):**

- Ézs 53:2: וַיַּעַל כַּיּוֹנֵק לְפָנָיו וְכַשֹּׁרֶשׁ מֵאֶרֶץ צִיָּה לֹא תֹאַר לוֹ וְלֹא הָדָר וְנִרְאֵהוּ וְלֹא מַרְאֶה וְנֶחְמְדֵהוּ

**Sefaria (tévedhet):** nincs

## T1f4a4f67954b (H7428 רִמֹּן פָּ֑רֶץ)

> **Az előző szakasz vége:** …H7428. Rimmon

> **Szakasz:** ⟦HELY⟧ פָּ֑רֶץ proper name, of a location station of Israel in wilderness, Num 33:19-20, (P), Ρεμμων, Ραμμων.

> **A következő szakasz eleje:** רִמּוֺנוֺ 1Chron 1Chr 6:22 see IV. רִמּוֺן…

- A: `Parets רִמֹּן`
- B: `רִמֹּן`

**Versek (TAHOT):**

- 4Móz 33:19: וַיִּסְעוּ מֵרִתְמָה וַיַּחֲנוּ בְּרִמֹּן פָּרֶץ

**Sefaria (tévedhet):** nincs

## T7965d754bae6 (H7219 רֹאשׁ)

> **Az előző szakasz vége:** …II. ראשׁ and ( Deut 32:32) רוֺשׁ noun masculine^32:33 a bitter and poisonous herb, then venom, always figurative; —

> **Szakasz:** a bitter and poisonous herb, + (or ||) לַעֲנָה Deut 29:17; Lam 3:19, so (מֵי ראֹשׁ) Jer 9:14; 23:15; מֵי ר׳ (without ׳ל) 8:14; ⟦HELY⟧ Deut 32:32 (|| מְרֹרֹת); ראֹשׁ וּתְלָאָה Lam 3:5; ר׳ alone Psa 69:22, כָּראֹשׁ מִשְׁפָּטוּפָּרַח Hosea 10:4, הְפַכְתֶּם לר׳ מִשְׁפָּט Amos 6:12.

> **A következő szakasz eleje:** 2 venom, of serpents, ר׳ פְּתָנִים Deut 32:33; Job 20:16.…

- A: `עִנְּבֵי־רוֺשׁ`
- B: `עִנְּכֵירֿוֺשׁ`

**Versek (TAHOT):**

- 5Móz 32:32: כִּי מִגֶּפֶן סְדֹם גַּפְנָם וּמִשַּׁדְמֹת עֲמֹרָה עֲנָבֵמוֹ עִנְּבֵי רוֹשׁ אַשְׁכְּלֹת מְרֹרֹת לָמוֹ
- Jer 8:14: עַל מָה אֲנַחְנוּ יֹשְׁבִים הֵאָסְפוּ וְנָבוֹא אֶל עָרֵי הַמִּבְצָר וְנִדְּמָה שָּׁם כִּי יְהוָה אֱלֹהֵינוּ הֲדִמָּנוּ וַיַּשְׁקֵנוּ מֵי רֹאשׁ כִּי חָטָאנוּ לַיהוָה
- Jer 23:15: לָכֵן כֹּה אָמַר יְהוָה צְבָאוֹת עַל הַנְּבִאִים הִנְנִי מַאֲכִיל אוֹתָם לַעֲנָה וְהִשְׁקִתִים מֵי רֹאשׁ כִּי מֵאֵת נְבִיאֵי יְרוּשָׁלִַם יָצְאָה חֲנֻפָּה לְכָל הָאָרֶץ
- Jer 9:15: לָכֵן כֹּה אָמַר יְהוָה צְבָאוֹת אֱלֹהֵי יִשְׂרָאֵל הִנְנִי מַאֲכִילָם אֶת הָעָם הַזֶּה לַעֲנָה וְהִשְׁקִיתִים מֵי רֹאשׁ
- Sir 3:5: בָּנָה עָלַי וַיַּקַּף רֹאשׁ וּתְלָאָה
- Sir 3:19: זְכָר עָנְיִי וּמְרוּדִי לַעֲנָה וָרֹאשׁ

**Sefaria (tévedhet):** 3:19, so (מֵי רֹאשׁ) Je 9:14; 23:15; מֵי ר׳ (without ל׳) 8:14; עִנְּבֵי־רוֹשׁ Dt 32:32 (‖ מְרֹרֹת); רֹאשׁ וּתְלָאָה La 3:5; ר׳ alone ψ 69:22

## Tb37b2cf33d11 (H8412 תַּדְמֹר)

> **Az előző szakasz vége:** …H8412. Tadmor

> **Szakasz:** or Tammor תַּדְמֹר proper name, of a location built by Solomon, according to 1Kin 9:18 Qr = 2Chr 8:8; Tadmor = Palmyra (RS^Ency. Brit. (9) PALMYRA Mommsen^Röm. Geschichte. ⟦HELY⟧ 423, compare Lag^BN 125); but read in both places תָּמָר Th RS^l.c. Mommsen^l.c. Kmp Benz Kit Bur Reckend^ZMG xiii (1888), 402 Lag^l.c. GASm^Geogr, 270, N. 2; 580, N. 2; see II. תָּמָר.

- A: `v.`
- B: `see`

**Versek (TAHOT):**

- 2Krón 8:8: מִן בְּנֵיהֶם אֲשֶׁר נוֹתְרוּ אַחֲרֵיהֶם בָּאָרֶץ אֲשֶׁר לֹא כִלּוּם בְּנֵי יִשְׂרָאֵל וַיַּעֲלֵם שְׁלֹמֹה לְמַס עַד הַיּוֹם הַזֶּה
- 1Kir 9:18: וְאֶת בַּעֲלָת וְאֶת תַּדְמֹר בַּמִּדְבָּר בָּאָרֶץ

**Sefaria (tévedhet):** 2 Ch 8:8; Tadmor = Palmyra (RSEncy. Brit. (9) Palmyra Mommsen Röm. Gesch. v. 423, cf. LagBN 125); but read in both places תָּמָר Th RSl.c. Mommsen l.c. Kmp Benz Kit

## T66f154b1a22e (H3784 כָּשַׁף)

> **Az előző szakasz vége:** …H3784. kashaph

> **Szakasz:** כִּשֵּׁף verb Pi`el denominative practice sorcery (Assyrian kašâpu, id.); — Perfect3masculine singular: וְעוֺנֵן וְנִחֵשׁ וְכִשֵּׁף וְעָשָׂה אוֺב וְיִדְּעוֺנִ֑י2Chr 33:6 (of Manasseh); elsewhere only Participle as substantive masculine singular sorcerer, in Israel, מְכַשֵּׁף Deut 18:10 (following קֹסֵם קְסָמִים מְעוֺנֵן וּמְנַחֵשׁ); feminine singular מְכַשֵּׁפָה = sorceress Exod 22:17 (E); masculine plural מְכַשְּׁפִים Mal 3:5 (named with adulterers and falseswearers); of diviners, or astrologers in Egypt (חַרְטֻמִּים q. v.) Exod 7:11 (P; || חֲכָמִים); in Babylon Dan 2:2 (+ ⟦HELY⟧

- A: `כַּשְׂדִּים אַשָּׁפִים, חַרְטֻמִּים,).`
- B: `חַרְטֻמִּים, אַשָּׁפִים, כַּשְׂדִּים).`

**Versek (TAHOT):**

- Dán 2:2: וַיֹּאמֶר הַמֶּלֶךְ לִקְרֹא לַחַרְטֻמִּים וְלָאַשָּׁפִים וְלַמְכַשְּׁפִים וְלַכַּשְׂדִּים לְהַגִּיד לַמֶּלֶךְ חֲלֹמֹתָיו וַיָּבֹאוּ וַיַּעַמְדוּ לִפְנֵי הַמֶּלֶךְ
- 2Móz 7:11: וַיִּקְרָא גַּם פַּרְעֹה לַחֲכָמִים וְלַמְכַשְּׁפִים וַיַּעֲשׂוּ גַם הֵם חַרְטֻמֵּי מִצְרַיִם בְּלַהֲטֵיהֶם כֵּן

**Sefaria (tévedhet):** nincs

## T249126b214b3 (H7193 קַשְׂקֶ֫שֶׂת)

> **Az előző szakasz vége:** …קַשׁ see קשׁשׁ.

> **Szakasz:** קשׁא (√ of following; compare Arabic […], Ethiopic […] Late Hebrew קִשּׁוּת, Punic κισσου Löw^p. 408, all cucumber (s) (Löw^p. 330), so probably Assyrian ⟦HELY⟧ compare Syriac […] id. (Lexicons), ᵑ7^Jer i. Num 11:4 plural קַטַּיָּיא (ט for ת after ק); Greek σίκυος σικύη Lag^Arm. Stud. § 1975; M ii. 356 Lewy^Fremdw. 30).

- A: `ḳiššû;`
- B: `‡iššû;`

**Versek (TAHOT):**

- 4Móz 11:4: וְהָאסַפְסֻף אֲשֶׁר בְּקִרְבּוֹ הִתְאַוּוּ תַּאֲוָה וַיָּשֻׁבוּ וַיִּבְכּוּ גַּם בְּנֵי יִשְׂרָאֵל וַיֹּאמְרוּ מִי יַאֲכִלֵנוּ בָּשָׂר

**Sefaria (tévedhet):** nincs

## T71cb0579cfc6 (H7175 קֶ֫רֶשׁ)

> **Az előző szakasz vége:** …H7175. qeresh

> **Szakasz:** קֶ֫רֶשׁ noun masculine^Exod 26:16 board, boards; — absolute ק׳ 26:18 +, קָ֑רֶשׁ 26:20 +; suffix ⟦HELY⟧ Ezek 27:6; plural קְרָשִׁים 27:15 +; construct קַרְשֵׁי 27:26 +; suffix קְרָשָׁיו 35:11 +; —

> **A következő szakasz eleje:** 1 collective boards, of deck Ezek 27:6 (of Tyre under figure of ship).…

- A: `קַרְשֵׁח`
- B: `קַרְשֵׁךְ`

**Versek (TAHOT):**

- Ez 27:6: אַלּוֹנִים מִבָּשָׁן עָשׂוּ מִשּׁוֹטָיִךְ קַרְשֵׁךְ עָשׂוּ שֵׁן בַּת אֲשֻׁרִים מֵאִיֵּי כִּתִּיִּים
- 2Móz 26:20: וּלְצֶלַע הַמִּשְׁכָּן הַשֵּׁנִית לִפְאַת צָפוֹן עֶשְׂרִים קָרֶשׁ
- 2Móz 26:18: וְעָשִׂיתָ אֶת הַקְּרָשִׁים לַמִּשְׁכָּן עֶשְׂרִים קֶרֶשׁ לִפְאַת נֶגְבָּ התֵימָנָ ה
- Ez 27:15: בְּנֵי דְדָן רֹכְלַיִךְ אִיִּים רַבִּים סְחֹרַת יָדֵךְ קַרְנוֹת שֵׁן וְהָבְנִים הֵשִׁיבוּ אֶשְׁכָּרֵךְ
- Ez 27:26: בְּמַיִם רַבִּים הֱבִיאוּךְ הַשָּׁטִים אֹתָךְ רוּחַ הַקָּדִים שְׁבָרֵךְ בְּלֵב יַמִּים
- 2Móz 26:16: עֶשֶׂר אַמּוֹת אֹרֶךְ הַקָּרֶשׁ וְאַמָּה וַחֲצִי הָאַמָּה רֹחַב הַקֶּרֶשׁ הָאֶחָד

**Sefaria (tévedhet):** n.m. Ex 26:16 board, boards;—abs. ק׳ Ex 26:18 +, קָ֑רֶשׁ v 20 +; sf. קַרְשֵׁךְ Ez 27:6; pl. קְרָשִׁים v 15 +; cstr. קַרְשֵׁי v 26 +; sf. קְרָשָׁיו 35

## T016f45ead1f1 (H6113 עָצַר)

> **Az előző szakasz vége:** … 13:15-16, in Job with ע׳ בְּמִלִּין בְּ, Job 4:2, compare 29:9, so בַּמַּיִם 12:15; ע׳ בְּעַמִּי 1Sam 9:17 is rule over, etc. (si vera lectio); insert also (with other words) 10:1 ᵐ5 We Dr and others

> **Szakasz:** (late) retain, with accusative כֹּחַ2Chr 13:20; 22:9; Dan 10:8, 16; 11:6; + infinitive = be able to 1Chr 29:14; 2Chr 2:5; omit ⟦HELY⟧ (+ עִמְּךָ), 20:37 (+ infinitive).

> **A következő szakasz eleje:** Niph`al be restrained, stayed, of plague: Perfect 3 feminine singular נֶעֱצָ֑רָה Numbers 17:15; Imperfect3feminine singular תֵּעָצַר 2 Samuel 24:21 = 1Chr 21:22, וַתֵּעָצַר Num 17:13; 25:8 (P) 2Sam 24…

- A: `כֹּחַ 14:10`
- B: `כֹּחַ14:10`

**Versek (TAHOT):**

- 2Krón 14:11: וַיִּקְרָא אָסָא אֶל יְהוָה אֱלֹהָיו וַיֹּאמַר יְהוָה אֵין עִמְּךָ לַעְזוֹר בֵּין רַב לְאֵין כֹּחַ עָזְרֵנוּ יְהוָה אֱלֹהֵינוּ כִּי עָלֶיךָ נִשְׁעַנּוּ וּבְשִׁמְךָ בָאנוּ עַל הֶהָמוֹן הַזֶּה יְהוָה אֱלֹהֵינוּ אַתָּה אַל יַעְצֹר עִמְּךָ אֱנוֹשׁ
- 2Krón 2:6: וּמִי יַעֲצָר כֹּחַ לִבְנוֹת לוֹ בַיִת כִּי הַשָּׁמַיִם וּשְׁמֵי הַשָּׁמַיִם לֹא יְכַלְכְּלֻהוּ וּמִי אֲנִי אֲשֶׁר אֶבְנֶה לּוֹ בַיִת כִּי אִם לְהַקְטִיר לְפָנָיו
- 2Krón 20:37: וַיִּתְנַבֵּא אֱלִיעֶזֶר בֶּן דֹּדָוָהוּ מִמָּרֵשָׁה עַל יְהוֹשָׁפָט לֵאמֹר כְּהִתְחַבֶּרְךָ עִם אֲחַזְיָהוּ פָּרַץ יְהוָה אֶת מַעֲשֶׂיךָ וַיִּשָּׁבְרוּ אֳנִיּוֹת וְלֹא עָצְרוּ לָלֶכֶת אֶל תַּרְשִׁישׁ
- 1Krón 29:14: וְכִי מִי אֲנִי וּמִי עַמִּי כִּי נַעְצֹר כֹּחַ לְהִתְנַדֵּב כָּזֹאת כִּי מִמְּךָ הַכֹּל וּמִיָּדְךָ נָתַנּוּ לָךְ
- Dán 11:6: וּלְקֵץ שָׁנִים יִתְחַבָּרוּ וּבַת מֶלֶךְ הַנֶּגֶב תָּבוֹא אֶל מֶלֶךְ הַצָּפוֹן לַעֲשׂוֹת מֵישָׁרִים וְלֹא תַעְצֹר כּוֹחַ הַזְּרוֹעַ וְלֹא יַעֲמֹד וּזְרֹעוֹ וְתִנָּתֵן הִיא וּמְבִיאֶיהָ וְהַיֹּלְדָהּ וּמַחֲזִקָהּ בָּעִתִּים
- Dán 10:8: וַאֲנִי נִשְׁאַרְתִּי לְבַדִּי וָאֶרְאֶה אֶת הַמַּרְאָה הַגְּדֹלָה הַזֹּאת וְלֹא נִשְׁאַר בִּי כֹּח וְהוֹדִי נֶהְפַּךְ עָלַי לְמַשְׁחִית וְלֹא עָצַרְתִּי כֹּחַ

**Sefaria (tévedhet):** able to 1 Ch 29:14 2 Ch 2:5; om. כֹּחַ 14:10 (+ עִמְּךָ), 20:37 (+ inf.). Niph. be restrained, stayed, of plague: Pf. 3 fs. נֶעֱצָ֑רָה Nu 17:15; Impf

## T6ff23861fe97 (H2530 חָמַד)

> **Az előző szakasz vége:** …Perfect1singular delight greatly בְּצִלּוֺ ח׳ וְיָשַׁ֫בְתִּי Song 2:3 in his shadow I greatly delighted and sate, i.e. sate with great delight.

> **Szakasz:** [חֲמוּדָה] noun feminine desirableness, preciousness — Plural absolute חֲמוּדוֺת Dan 9:23; חֲמוּדֹת Ezra 8:27; חֲמֻדוֺת2Chr 20:25 4t.; חֲמֻדֹת Gen 27:15; construct חֲמֻדוֺת Dan 11:43; — desirable, choice things i.e. garments Gen 27:15 (|| בגדים); compare Dan 11:38 (|| אבן יקרה), 11:43 (חֲמֻדוֺת מִצְרַיִם); = precious things Ezra 8:27 (as gold); כלי ח׳2Chr 20:25; לֶחֶם ח׳ Dan 10:3; of man only ⟦HELY⟧ Dan 10:11, 19, and, without ח׳ אָ֫תָּה אישׁ, 9:23 thou art a precious treasure (on construction see Dr^§ 189, 2; see Bev and compare negative חמד Isa 53:2).

- A: `אִישׁ־ח׳`
- B: `׳אִישׁחֿ`

**Versek (TAHOT):**

- Dán 10:11: וַיֹּאמֶר אֵלַי דָּנִיֵּאל אִישׁ חֲמֻדוֹת הָבֵן בַּדְּבָרִים אֲשֶׁר אָנֹכִי דֹבֵר אֵלֶיךָ וַעֲמֹד עַל עָמְדֶךָ כִּי עַתָּה שֻׁלַּחְתִּי אֵלֶיךָ וּבְדַבְּרוֹ עִמִּי אֶת הַדָּבָר הַזֶּה עָמַדְתִּי מַרְעִיד
- Dán 10:3: לֶחֶם חֲמֻדוֹת לֹא אָכַלְתִּי וּבָשָׂר וָיַיִן לֹא בָא אֶל פִּי וְסוֹךְ לֹא סָכְתִּי עַד מְלֹאת שְׁלֹשֶׁת שָׁבֻעִים יָמִים
- 2Krón 20:25: וַיָּבֹא יְהוֹשָׁפָט וְעַמּוֹ לָבֹז אֶת שְׁלָלָם וַיִּמְצְאוּ בָהֶם לָרֹב וּרְכוּשׁ וּפְגָרִים וּכְלֵי חֲמֻדוֹת וַיְנַצְּלוּ לָהֶם לְאֵין מַשָּׂא וַיִּהְיוּ יָמִים שְׁלוֹשָׁה בֹּזְזִים אֶת הַשָּׁלָל כִּי רַב הוּא
- Dán 9:23: בִּתְחִלַּת תַּחֲנוּנֶיךָ יָצָא דָבָר וַאֲנִי בָּאתִי לְהַגִּיד כִּי חֲמוּדוֹת אָתָּה וּבִין בַּדָּבָר וְהָבֵן בַּמַּרְאֶה
- Ezsd 8:27: וּכְפֹרֵי זָהָב עֶשְׂרִים לַאֲדַרְכֹנִים אָלֶף וּכְלֵי נְחֹשֶׁת מֻצְהָב טוֹבָה שְׁנַיִם חֲמוּדֹת כַּזָּהָב
- Dán 11:43: וּמָשַׁל בְּמִכְמַנֵּי הַזָּהָב וְהַכֶּסֶף וּבְכֹל חֲמֻדוֹת מִצְרָיִם וְלֻבִים וְכֻשִׁים בְּמִצְעָדָיו

**Sefaria (tévedhet):** nincs
