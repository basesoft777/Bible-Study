# F241-KU28.9: vak ellenőrzés, 1. lap (162 tétel)

A Brown–Driver–Briggs (BDB) digitális szövegének egyes helyei. Mindegyik helyhez két szövegváltozat tartozik: az egyik a mai szöveg, a másik egy javaslat; hogy melyik melyik, nem látszik, a sorrend véletlen. **A kulcsot (`meres_kulcs.tsv`), a `meres_itelet.tsv`-t és a másik lapot a saját ítéletek előtt nem szabad megnyitni.**

Tételenként: melyik a **hibátlan** szótári szöveg a ⟦HELY⟧ helyén? Betűről betűre kell nézni: héber magánhangzójel, dágés, maqqéf, összetapadt szavak, zárójelpár, szórend, a szomszéd szakasz szélén már ott álló szó, a BDB rövidítései, számok, átírásjelek. A versek (TAHOT) és a Sefaria szövege bizonyíték, de nem mérce: a szótár rövidíthet vagy más alakot is írhat, a Sefaria tévedhet.

Kimenet: `naplok/SZOTAR_ALAP/masodik/meres_ellenor_1.tsv`, tabbal tagolt UTF-8, első sora: `tid\titelet\tjobb\tindok`, utána tételenként egy sor.
- `itelet`: `A` vagy `B` (ez a változat hibátlan, a másik hibás); `egyik_sem` (mindkettőben van hiba); `nem_eldontheto` (az adatból nem dönthető el, vagy mindkettő egyformán jó).
- `jobb`: csak `egyik_sem` esetén `A` vagy `B`, a kevésbé hibás; ha egyforma, és minden más esetben `-`.
- `indok`: egy rövid magyar mondat, tabulátor nélkül.

*proveniencia: scope=a modell által elfogadott sorok a rögzített magú mintából (mag=20261235) | forras=eszkozok/szotar_alap/masodik/meres.py ert; TAHOT, Sefaria-BDB helyi archívum | ts=2026-12-30*

## T7a4319c7b4d8 (H8336 שֵׁשׁ)

> **Az előző szakasz vége:** …II. שֵׁשׁ noun masculine id.; — עַמּוּדֵי שׁ׳ Song 5:15 (in figurative), Est 1:6a, material of pavement 1:6b (see בַּ֫הַט). — I. שֵׁשׁ see שׁדשׁ.

> **Szakasz:** III. שֵׁשׁ noun masculine^Exod 26:1 byssus (loan-word probably from Egyptian šen-suten Reinischap.DHM^VOJ viii (1894), 7 Coptic šens, compare Coptic šent, weave; see M'Lean^Ency.Bib. LINEN; on spinning, weaving, and wearing of linen in Egypt Erman^Aegypten 594 ff.; Eng. Trans. 448 f.); — always absolute שׁ׳ (שׁשׁי Ezek 16:13 is error): — byssus, fine Egyptian linen ( בּוּץ, q. v., is later synonym), i.e. the linen thread (spun by women Exod 35:25), and the material woven from it: used for garments Gen 41:42 (E), Ezek 16:10, 13 (שׁשׁי, read שׁשׁ), Prov 31:22; for sail (in figurative of Tyre as ship) Ezek 27:7 (brought from Egypt); elsewhere P, of priestly vestments Exod 28:5, 39 (twice in verse); 39:3, 27, 28 (twice in verse); also שׁ׳ מָשְׁזָר twisted linen 28:6, 8, 15; 39:2, 5, 8, 28, 29 + 39:24 (read ᵐ5 ⅏ ⟦HELY⟧ Bae); שׁ׳ of hangings, etc., in tabernacle 25:4; 35:6, 23, 25, 35; 38:23, and so שׁ׳ מָשְׁזָר 26:1, 31, 36; 27:9, 16, 18; 36:8, 35, 37; 38:9, 16, 18.

- A: `מ ׳וְשֵׁשׁ`
- B: `וְשֵׁשׁ מ׳`

**Versek (TAHOT):**

- 2Móz 39:24: וַיַּעֲשׂוּ עַל שׁוּלֵי הַמְּעִיל רִמּוֹנֵי תְּכֵלֶת וְאַרְגָּמָן וְתוֹלַעַת שָׁנִי מָשְׁזָר
- 2Móz 39:2: וַיַּעַשׂ אֶת הָאֵפֹד זָהָב תְּכֵלֶת וְאַרְגָּמָן וְתוֹלַעַת שָׁנִי וְשֵׁשׁ מָשְׁזָר
- 2Móz 25:4: וּתְכֵלֶת וְאַרְגָּמָן וְתוֹלַעַת שָׁנִי וְשֵׁשׁ וְעִזִּים
- 2Móz 28:6: וְעָשׂוּ אֶת הָאֵפֹד זָהָב תְּכֵלֶת וְאַרְגָּמָן תּוֹלַעַת שָׁנִי וְשֵׁשׁ מָשְׁזָר מַעֲשֵׂה חֹשֵׁב
- 2Móz 35:6: וּתְכֵלֶת וְאַרְגָּמָן וְתוֹלַעַת שָׁנִי וְשֵׁשׁ וְעִזִּים
- 2Móz 38:23: וְאִתּוֹ אָהֳלִיאָב בֶּן אֲחִיסָמָךְ לְמַטֵּה דָן חָרָשׁ וְחֹשֵׁב וְרֹקֵם בַּתְּכֵלֶת וּבָאַרְגָּמָן וּבְתוֹלַעַת הַשָּׁנִי וּבַשֵּׁשׁ

**Sefaria (tévedhet):** 15; 39:2, 5, 8, 28, 29 + v 24 (read וְשֵׁשׁ מ׳ Sam. 𝔊 Bae); שׁ׳ of hangings, etc., in tabern. 25:4; 35:6, 23, 25, 35; 38:23, and so שׁ׳

## T7dbd69fbc5fb (H0609 אָסָא)

> **Az előző szakasz vége:** …H609. Asa

> **Szakasz:** אָסָא proper name, masculine (perhaps healer) king of Judah, son of Abijam and father of Jehoshaphat 1Kin 15:8-9, 11 ⟦HELY⟧ 1Chr 3:10; 9:16; 2Chron 13:23 28t. 14-21; Jer 41:9. **Perhaps apocopatic theophoric name, compare רְפָאֵל.

> **A következő szakasz eleje:** II. אסה (compare Arabic […] be sorrowful, distressed).…

- A: `24t. 1Kings 15..16.22;`
- B: `+ 24 t. 1Kin 15; 16; 22;`

**Versek (TAHOT):**

- 1Krón 3:10: וּבֶן שְׁלֹמֹה רְחַבְעָם אֲבִיָּה בְנוֹ אָסָא בְנוֹ יְהוֹשָׁפָט בְּנוֹ
- 1Kir 15:8: וַיִּשְׁכַּב אֲבִיָּם עִם אֲבֹתָיו וַיִּקְבְּרוּ אֹתוֹ בְּעִיר דָּוִד וַיִּמְלֹךְ אָסָא בְנוֹ תַּחְתָּיו
- 1Krón 9:16: וְעֹבַדְיָה בֶּן שְׁמַעְיָה בֶּן גָּלָל בֶּן יְדוּתוּן וּבֶרֶכְיָה בֶן אָסָא בֶּן אֶלְקָנָה הַיּוֹשֵׁב בְּחַצְרֵי נְטוֹפָתִי
- 2Krón 14:1: וַיִּשְׁכַּב אֲבִיָּה עִם אֲבֹתָיו וַיִּקְבְּרוּ אֹתוֹ בְּעִיר דָּוִיד וַיִּמְלֹךְ אָסָא בְנוֹ תַּחְתָּיו בְּיָמָיו שָׁקְטָה הָאָרֶץ עֶשֶׂר שָׁנִים
- Jer 41:9: וְהַבּוֹר אֲשֶׁר הִשְׁלִיךְ שָׁם יִשְׁמָעֵאל אֵת כָּל פִּגְרֵי הָאֲנָשִׁים אֲשֶׁר הִכָּה בְּיַד גְּדַלְיָהוּ הוּא אֲשֶׁר עָשָׂה הַמֶּלֶךְ אָסָא מִפְּנֵי בַּעְשָׁא מֶלֶךְ יִשְׂרָאֵל אֹתוֹ מִלֵּא יִשְׁמָעֵאל בֶּן נְתַנְיָהוּ חֲלָלִים

**Sefaria (tévedhet):** king of Judah, son of Abijam and father of Jehoshaphat 1 K 15:8, 9, 11 + 24 times 1 K 15; 16; 22; 1 Ch 3:10 2 Ch 13:23 + 28 times 2 Ch 14–21

## T837753cd7c67 (H6100 עֶצְיוֹן גֶּ֫בֶר)

> **Az előző szakasz vége:** …H6100. Etsyon

> **Szakasz:** Geber עֶצְיוֺן גֶּ֫בֶר proper name, of a location usually Γασιων [Γες] Γαβερ, near Elath at head of Gulf of Akaba 1Kin 9:26 2Chr 8:17, ⟦HELY⟧ גָּ֑בֶר 1Kin 22:49 2Chr 20:36; עֶצְיֹן גָּ֑בֶר Deut 2:8; Num 33:35-36, (P).

- A: `׳י`
- B: `ע׳`

**Versek (TAHOT):**

- 2Krón 8:17: אָז הָלַךְ שְׁלֹמֹה לְעֶצְיוֹן גֶּבֶר וְאֶל אֵילוֹת עַל שְׂפַת הַיָּם בְּאֶרֶץ אֱדוֹם
- 1Kir 22:49: יְהוֹשָׁפָט עָשָׂה אֳנִיּוֹת תַּרְשִׁישׁ לָלֶכֶת אוֹפִירָ הלַזָּהָב וְלֹא הָלָךְ כִּי נִשְׁבְּרוּ אֳנִיּוֹת בְּעֶצְיוֹן גָּבֶר
- 1Kir 9:26: וָאֳנִי עָשָׂה הַמֶּלֶךְ שְׁלֹמֹה בְּעֶצְיוֹן גֶּבֶר אֲשֶׁר אֶת אֵלוֹת עַל שְׂפַת יַם סוּף בְּאֶרֶץ אֱדוֹם
- 2Krón 20:36: וַיְחַבְּרֵהוּ עִמּוֹ לַעֲשׂוֹת אֳנִיּוֹת לָלֶכֶת תַּרְשִׁישׁ וַיַּעֲשׂוּ אֳנִיּוֹת בְּעֶצְיוֹן גָּבֶר
- 5Móz 2:8: וַנַּעֲבֹר מֵאֵת אַחֵינוּ בְנֵי עֵשָׂו הַיֹּשְׁבִים בְּשֵׂעִיר מִדֶּרֶךְ הָעֲרָבָה מֵאֵילַת וּמֵעֶצְיֹן גָּבֶר וַנֵּפֶן וַנַּעֲבֹר דֶּרֶךְ מִדְבַּר מוֹאָב
- 4Móz 33:35: וַיִּסְעוּ מֵעַבְרֹנָה וַיַּחֲנוּ בְּעֶצְיוֹן גָּבֶר

**Sefaria (tévedhet):** nincs

## T9a4bd3259e95 (H5714 עִדּוֹ)

> **Az előző szakasz vége:** …a priestly name עִדּוֺא van d. H. Ginsb (Baer עִדּוֺ) Neh 12:4; א ᵐ5 etc. Αδαιας; also עדיא 12:16 Kt (עֲדָיָא?), Qr עִדּוֺא; א ᵐ5 τῷ Αδδαι, ᵐ5^L τῳ Αδαια.

> **Szakasz:** a seer עִדּוֺ הַחֹזֶה2Chr 12:15 = עִדּוֺ הַנָּכִיא13:22, ᵐ5 Αδ(δ)ω; = ⟦HELY⟧ Ιωηλ(δ).

> **A következő szakasz eleje:** עֹדֵד see עוד.…

- A: `יֶעְדּוֺ9:29,`
- B: `יֶעְדּוֺ 9:29,`

**Versek (TAHOT):**

- 2Krón 9:29: וּשְׁאָר דִּבְרֵי שְׁלֹמֹה הָרִאשֹׁנִים וְהָאֲחֲרוֹנִים הֲלֹא הֵם כְּתוּבִים עַל דִּבְרֵי נָתָן הַנָּבִיא וְעַל נְבוּאַת אֲחִיָּה הַשִּׁילוֹנִי וּבַחֲזוֹת יֶעְדּוֹ הַחֹזֶה עַל יָרָבְעָם בֶּן נְבָט
- 2Krón 13:22: וְיֶתֶר דִּבְרֵי אֲבִיָּה וּדְרָכָיו וּדְבָרָיו כְּתוּבִים בְּמִדְרַשׁ הַנָּבִיא עִדּוֹ
- 2Krón 12:15: וְדִבְרֵי רְחַבְעָם הָרִאשֹׁנִים וְהָאֲחַרוֹנִים הֲלֹא הֵם כְּתוּבִים בְּדִבְרֵי שְׁמַעְיָה הַנָּבִיא וְעִדּוֹ הַחֹזֶה לְהִתְיַחֵשׂ וּמִלְחֲמוֹת רְחַבְעָם וְיָרָבְעָם כָּל הַיָּמִים

**Sefaria (tévedhet):** עִדּוֹ הַחֹזֶה 2 Ch 12:15 = הַנָּבִיא עִדּוֹ 2 Ch 13:22; 𝔊 Αδ(δ)ω; = יֶעְדּוֹ 2 Ch 9:29, Ιωηλ(δ

## Tc9001621d0e8 (H3890 לְוָת)

> **Az előző szakasz vége:** …H3890. levath

> **Szakasz:** לְוָת preposition to, at, beside (derivation uncertain; see K^128n.; perhaps akin to לְוִי לָוָה,, join; לְוָת ᵑ7, Syriac […] to), with מִן, Ezra 4:12 the Jews which came up ⟦HELY⟧ from thee (de chez toi; compare , מִלְּוַת, e.g. Exod 8:8; 9:33 ᵑ7 ᵑ6 = Hebrew מֵעִם).

- A: `מִן־לְוָתָךְ`
- B: `מִן־לְוָתָח`

**Versek (TAHOT):**

- Ezsd 4:12: יְדִיעַ לֶהֱוֵא לְמַלְכָּ אדִּי יְהוּדָיֵ אדִּי סְלִקוּ מִן לְוָתָךְ עֲלֶינָא אֲתוֹ לִירוּשְׁלֶם קִרְיְתָ אמָרָדְתָּ אוּבִישְׁתָּ אבָּנַיִן וְשׁוּרַיָּ אשַׁכְלִילוּ וְאֻשַּׁיָּ איַחִיטוּ
- 2Móz 8:12: וַיֵּצֵא מֹשֶׁה וְאַהֲרֹן מֵעִם פַּרְעֹה וַיִּצְעַק מֹשֶׁה אֶל יְהוָה עַל דְּבַר הַצְפַרְדְּעִים אֲשֶׁר שָׂם לְפַרְעֹה
- 2Móz 9:33: וַיֵּצֵא מֹשֶׁה מֵעִם פַּרְעֹה אֶת הָעִיר וַיִּפְרֹשׂ כַּפָּיו אֶל יְהוָה וַיַּחְדְּלוּ הַקֹּלוֹת וְהַבָּרָד וּמָטָר לֹא נִתַּךְ אָרְצָ ה

**Sefaria (tévedhet):** nincs

## T5d9a5044ad97 (H3620 כְּלוּב)

> **Az előző szakasz vége:** …כְּלוּב proper name, masculine 1. a name in Judah 1Chr 4:11, ᵐ5 Χαλεβ (according to We^Gentib. 20, Hist. 218 = כָּלֵב בֶּן־חֶזְרוֺן; read also for כַּרְמִי 4:1).

> **Szakasz:** father of one of David's officers, according to 1Chr 27:26 (ᵐ5 Ξοβουδ, A Ξαλουβ, ᵐ5^L ⟦HELY⟧

- A: `Ξαλουβ).`
- B: `Χαλουβ).`

**Versek (TAHOT):**

- 1Krón 27:26: וְעַל עֹשֵׂי מְלֶאכֶת הַשָּׂדֶה לַעֲבֹדַת הָאֲדָמָה עֶזְרִי בֶּן כְּלוּב

**Sefaria (tévedhet):** nincs

## T54e1b60310a1 (H2251 חָבַט)

> **Az előző szakasz vége:** …inct from threshing on open floor, with cattle; figurative of י׳s judgment, and subsequent gathering of Israel Isa 27:12 (no object expressed), so Che Di Du; Ges Hi Kn Brd place below 1; VB undecided.

> **Szakasz:** Imperfect יֵחָ֫בֶט Isa 28:27 fennel ⟦HELY⟧ beaten out בַּמַּטֶּה.

> **A következő szakasz eleje:** חֳבָיָה חֲבִיָּה, חֲבָיָה, see below חבה.…

- A: `(קֶצַח)`
- B: `(קֵצַךְ)`

**Versek (TAHOT):**

- Ézs 28:27: כִּי לֹא בֶחָרוּץ יוּדַשׁ קֶצַח וְאוֹפַן עֲגָלָה עַל כַּמֹּן יוּסָּב כִּי בַמַּטֶּה יֵחָבֶט קֶצַח וְכַמֹּן בַּשָּׁבֶט

**Sefaria (tévedhet):** nincs

## Tf33e304ae44b (H6716 צִי)

> **Az előző szakasz vége:** …צִים צִיּים, see I, II. צִ׳. צִין

> **Szakasz:** proper name, of a ⟦HELY⟧ צִן

> **A következő szakasz eleje:** צִינֹק see צנק. צִיעֹר see צער.…

- A: `locationsee`
- B: `location see`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** nincs

## T8e744e1e8d54 (H6739 צְלָא)

> **Az előző szakasz vége:** …H6739. tsela

> **Szakasz:** [צְלָא] verb Pa`el pray (originally bow in prayer) (ᵑ7 id., bow, Pa`el pray, so Syriac […] and Pa.; Assyrian ⟦HELY⟧ entreat (apparently not of prayer to gods Zim^KAT 3. 610 f.); Arabic […] middle of the back, II. pray, Ethiopic […] bow, pray; Sabean צלות shrine Hom^Chr 125; AA 185); — Participle מְצַלֵּא Dan 6:11 (absolute); plural מְצַלַּ֫יִן (K^§ 47a)) Ezra 6:10 (with ל in behalf of).

- A: `ƒullû,`
- B: `ṣullû,`

**Versek (TAHOT):**

- Dán 6:10: וְדָנִיֵּאל כְּדִי יְדַע דִּי רְשִׁים כְּתָבָ אעַל לְבַיְתֵהּ וְכַוִּין פְּתִיחָן לֵהּ בְּעִלִּיתֵהּ נֶגֶד יְרוּשְׁלֶם וְזִמְנִין תְּלָתָה בְיוֹמָ אהוּא בָּרֵךְ עַל בִּרְכוֹהִי וּמְצַלֵּא וּמוֹדֵא קֳדָם אֱלָהֵהּ כָּלקֳבֵל דִּי הֲוָא עָבֵד מִן קַדְמַת דְּנָה
- Ezsd 6:10: דִּי לֶהֱוֹן מְהַקְרְבִין נִיחוֹחִין לֶאֱלָהּ שְׁמַיָּ אוּמְצַלַּיִן לְחַיֵּי מַלְכָּ אוּבְנוֹהִי

**Sefaria (tévedhet):** nincs

## T9cf77d9cdcc0 (H2181 זָנָה)

> **Az előző szakasz vége:** …Perfect3masculine singular זוּנָּה לֹא אַהֲרַיִךְ fornication was not done (in going) after thee Ezek 16:34 (but strike out Co).

> **Szakasz:** Perfect2masculine singular הִזְנֵיתָ Hosea 5:3; 3plural הִזְנוּ 4:10, 18; Exod 34:16; Imperfect וַיֶּ֫זֶן2Chr 21:11; ⟦HELY⟧ Infinitive absolute הַזְנֵה Hosea 4:18; construct הַזְנוֺת2Chr 21:13; suffix לְהַזְנוֺתָהּ Lev 19:29.

> **A következő szakasz eleje:** 1 cause to commit fornication:…

- A: `וַתַּזְנֶה 21:13;`
- B: `וַתַּזְנֶה21:13;`

**Versek (TAHOT):**

- 2Krón 21:13: וַתֵּלֶךְ בְּדֶרֶךְ מַלְכֵי יִשְׂרָאֵל וַתַּזְנֶה אֶת יְהוּדָה וְאֶת יֹשְׁבֵי יְרוּשָׁלִַם כְּהַזְנוֹת בֵּית אַחְאָב וְגַם אֶת אַחֶיךָ בֵית אָבִיךָ הַטּוֹבִים מִמְּךָ הָרָגְתָּ
- 2Krón 21:11: גַּם הוּא עָשָׂה בָמוֹת בְּהָרֵי יְהוּדָה וַיֶּזֶן אֶת יֹשְׁבֵי יְרוּשָׁלִַם וַיַּדַּח אֶת יְהוּדָה
- Hós 4:18: סָר סָבְאָם הַזְנֵה הִזְנוּ אָהֲבוּ הֵבוּ קָלוֹן מָגִנֶּיהָ
- 2Móz 34:16: וְלָקַחְתָּ מִבְּנֹתָיו לְבָנֶיךָ וְזָנוּ בְנֹתָיו אַחֲרֵי אֱלֹהֵיהֶן וְהִזְנוּ אֶת בָּנֶיךָ אַחֲרֵי אֱלֹהֵיהֶן
- Hós 4:10: וְאָכְלוּ וְלֹא יִשְׂבָּעוּ הִזְנוּ וְלֹא יִפְרֹצוּ כִּי אֶת יְהוָה עָזְבוּ לִשְׁמֹר
- Hós 5:3: אֲנִי יָדַעְתִּי אֶפְרַיִם וְיִשְׂרָאֵל לֹא נִכְחַד מִמֶּנִּי כִּי עַתָּה הִזְנֵיתָ אֶפְרַיִם נִטְמָא יִשְׂרָאֵל

**Sefaria (tévedhet):** 3 pl. הִזְנוּ Ho 4:10, 18 Ex 34:16; Impf. וַיֶּ֫זֶן 2 Ch 21:11; וַתַּזְנֶה 2 Ch 21:13; Inf. abs. הַזְנֵה Ho 4:18; cstr. הַזְגוֹת 2 Ch 21:13

## T2fae3579a7b4 (H0727 אֲרוֹן)

> **Az előző szakasz vége:** …א׳ יהוה Josh 4:11 32t. Joshua (J E D) Samuel Kings Chronicles.

> **Szakasz:** א׳ אֱלֹהִים 1Sam 3:3; 4:11; א׳ ⟦HELY⟧ 32t. Samuel, Chronicles (but 14:18 (twice in verse) read ᵐ5 הָאֵפוֺד We Dr), compare א׳ אֱלֹהֵינוּ 1Chr 13:3.

> **A következő szakasz eleje:** e. א׳ אלהי יִשְׂרָאֵל 1Sam 5:7 6t. Samuel, term used only by Philistines; א׳ יהוה אלהי יִשְׂרָאֵל 1Chr 15:12, 14; א׳ יהוה אֱלֹהֵיכֶם Josh 4:5 (JE); א׳ אֲדֹנָי יהוה 1Kin 2:26; א׳ כָּל־הָאָרֶץ אֲדוֺן יחוה…

- A: `הָאֱלֹהִים4:13`
- B: `הָאֱלֹהִים 4:13`

**Versek (TAHOT):**

- 1Sám 4:13: וַיָּבוֹא וְהִנֵּה עֵלִי יֹשֵׁב עַל הַכִּסֵּא יַד דֶּרֶךְ מְצַפֶּה כִּי הָיָה לִבּוֹ חָרֵד עַל אֲרוֹן הָאֱלֹהִים וְהָאִישׁ בָּא לְהַגִּיד בָּעִיר וַתִּזְעַק כָּל הָעִיר
- 1Sám 4:11: וַאֲרוֹן אֱלֹהִים נִלְקָח וּשְׁנֵי בְנֵי עֵלִי מֵתוּ חָפְנִי וּפִינְחָס
- 1Sám 3:3: וְנֵר אֱלֹהִים טֶרֶם יִכְבֶּה וּשְׁמוּאֵל שֹׁכֵב בְּהֵיכַל יְהוָה אֲשֶׁר שָׁם אֲרוֹן אֱלֹהִים
- 1Sám 14:18: וַיֹּאמֶר שָׁאוּל לַאֲחִיָּה הַגִּישָׁ האֲרוֹן הָאֱלֹהִים כִּי הָיָה אֲרוֹן הָאֱלֹהִים בַּיּוֹם הַהוּא וּבְנֵי יִשְׂרָאֵל
- 1Krón 13:3: וְנָסֵבָּה אֶת אֲרוֹן אֱלֹהֵינוּ אֵלֵינוּ כִּי לֹא דְרַשְׁנֻהוּ בִּימֵי שָׁאוּל

**Sefaria (tévedhet):** times Jos (JED) S K Ch. d. א׳ אֱלֹהִים †1 S 3:3; 4:11; א׳ הָאֱלֹהִים 1 S 4:13 + 32 times S Ch (but 1 S 14:18(×2) read הָאֵפוֹד

## T6d4bce754d02 (H0374 אֵיפָה)

> **Az előző szakasz vége:** …13 (twice in verse); 45:24 (3 t. in verse); 46:5 (twice in verse); 46:7 (3 t. in verse); 46:11 (3 t. in verse); 46:14; compare Judg 6:19, but also of food 1Sam 17:17 compare Ruth 2:17 & Isa 5:10 above

> **Szakasz:** receptacle or measure, holding an ephah, in prophetic vision Zech 5:6-7, 8, 9, 10; just measure אֵיפַת־צֶדֶק Lev 19:36 (|| צ ׳הִֶין ׳אַבְנֵיצֿ, ׳מאֹזְנֵיצֿ,) compare Ezek 45:10-11, ⟦HELY⟧ Deut 25:15 (|| אֶבֶן שׁ׳ וָצ׳); of unjust measure אֵיפָה וְאֵיפָה 25:14; Prov 20:10; הַקְטִין א׳ Amos 8:5; אֵיפַת רָזוֺן Micah 6:10. (On the actual size of ephah, compare בַּת).

> **A következő szakasz eleje:** אֵיפֹה see below אַי. P.33…

- A: `שׁלֵמָה וָצ׳ אֵיפָה`
- B: `אֵיפָה שְׁלֵמָה וָצ׳`

**Versek (TAHOT):**

- 5Móz 25:15: אֶבֶן שְׁלֵמָה וָצֶדֶק יִהְיֶה לָּךְ אֵיפָה שְׁלֵמָה וָצֶדֶק יִהְיֶה לָּךְ לְמַעַן יַאֲרִיכוּ יָמֶיךָ עַל הָאֲדָמָה אֲשֶׁר יְהוָה אֱלֹהֶיךָ נֹתֵן לָךְ
- Ez 45:10: מֹאזְנֵי צֶדֶק וְאֵיפַת צֶדֶק וּבַת צֶדֶק יְהִי לָכֶם
- 3Móz 19:36: מֹאזְנֵי צֶדֶק אַבְנֵי צֶדֶק אֵיפַת צֶדֶק וְהִין צֶדֶק יִהְיֶה לָכֶם אֲנִי יְהוָה אֱלֹהֵיכֶם אֲשֶׁר הוֹצֵאתִי אֶתְכֶם מֵאֶרֶץ מִצְרָיִם
- 5Móz 25:14: לֹא יִהְיֶה לְךָ בְּבֵיתְךָ אֵיפָה וְאֵיפָה גְּדוֹלָה וּקְטַנָּה
- Péld 20:10: אֶבֶן וָאֶבֶן אֵיפָה וְאֵיפָה תּוֹעֲבַת יְהוָה גַּם שְׁנֵיהֶם
- Ámós 8:5: לֵאמֹר מָתַי יַעֲבֹר הַחֹדֶשׁ וְנַשְׁבִּירָה שֶּׁבֶר וְהַשַּׁבָּת וְנִפְתְּחָה בָּר לְהַקְטִין אֵיפָה וּלְהַגְדִּיל שֶׁקֶל וּלְעַוֵּת מֹאזְנֵי מִרְמָה

**Sefaria (tévedhet):** אֵיפַת־צֶדֶק Lv 19:36 (‖ מֹאזְנֵי־צ׳, אַבְנֵי־צ׳, הִין צ׳) cf. Ez 45:10, 11; אֵיפָה שְׁלֵמָה וָצ׳ Dt 25:15 (‖ אֶבֶן שׁ׳ וָצ׳); of unjust measure אֵיפָה וְאֵיפָה Dt 25:14

## T4e3214013f63 (H6946 קָדֵשׁ)

> **Az előző szakasz vége:** …II. קָדֵשׁ proper name, of a location (sacred; but perhaps originally קֶדֶשׁ and pointing artificial to distinguish from ק׳ in N); —

> **Szakasz:** Καδης: in south of Judah Gen 16:14 (J), 20:1 (E), in מִדְבַּר פָּארָן Num 13:26 (P), specifically מ׳ צִן 20:1; 33:36, compare ⟦HELY⟧ Psa 29:8; on western border of Edom Num 20:16 (E), 33:37 (P), compare 20:14 (E), 20:22 (P), Judg 11:16-17, (hence Rob^BR ii. 175, 194 sought it at `Ain Weibeh, in west of Arabah); long adobe of Israel during Exodus. Deut 1:46; מֵי מְרִיבַת ק׳ Num 27:14 (compare 20:1-13), Deut 32:51 (P), Ezek 47:19 (read מְרִיבַת), 48:28, compare Deut 33:2 (see קֹדֶשׁ near the end); compare עֵין מִשְׁפָּט Gen 14:7; = ק׳ בַּרְנֵעַ (meaning of ב׳ unknown; ᵐ5 Kings (τοῦ) βαρνη); — Num 32:8 (J), Deut 1:2, 19; 2:14; 9:23; Josh 10:41 (D), Num 34:4; Josh 15:3 (P); — modern ±Ain †adîs (kudais, ), approximately 50 miles south of Beersheba, J.Rowlands (1842) see GWilliams^Holy City, 464 f., and especially HCTrumbull (1881)^Kadesh Barnea, 238-321.

> **A következő szakasz eleje:** 2 Hittite capital on the Orontes, north of Damascus, towards Hamath (Egyptian †dš, †dšu, †dše WMM^As.u.Eur.213 ff.); — 2Sam 24:6 ᵐ5^L We Dr Kit Bu Löhr, reading אֶרֶץ הַחִתִּים קָדֵ֫שָׁה for ׳א חָדְשִׁי…

- A: `׳מ קָדֵשׁ`
- B: `מ׳ קָדֵשׁ`

**Versek (TAHOT):**

- Zsolt 29:8: קוֹל יְהוָה יָחִיל מִדְבָּר יָחִיל יְהוָה מִדְבַּר קָדֵשׁ
- 4Móz 33:36: וַיִּסְעוּ מֵעֶצְיוֹן גָּבֶר וַיַּחֲנוּ בְמִדְבַּר צִן הִוא קָדֵשׁ
- 4Móz 20:1: וַיָּבֹאוּ בְנֵי יִשְׂרָאֵל כָּל הָעֵדָה מִדְבַּר צִן בַּחֹדֶשׁ הָרִאשׁוֹן וַיֵּשֶׁב הָעָם בְּקָדֵשׁ וַתָּמָת שָׁם מִרְיָם וַתִּקָּבֵר שָׁם
- 4Móz 20:16: וַנִּצְעַק אֶל יְהוָה וַיִּשְׁמַע קֹלֵנוּ וַיִּשְׁלַח מַלְאָךְ וַיֹּצִאֵנוּ מִמִּצְרָיִם וְהִנֵּה אֲנַחְנוּ בְקָדֵשׁ עִיר קְצֵה גְבוּלֶךָ
- 4Móz 13:27: וַיֵּלְכוּ וַיָּבֹאוּ אֶל מֹשֶׁה וְאֶל אַהֲרֹן וְאֶל כָּל עֲדַת בְּנֵי יִשְׂרָאֵל אֶל מִדְבַּר פָּארָן קָדֵשָׁ הוַיָּשִׁיבוּ אוֹתָם דָּבָר וְאֶת כָּל הָעֵדָה וַיַּרְאוּם אֶת פְּרִי הָאָרֶץ
- 4Móz 33:37: וַיִּסְעוּ מִקָּדֵשׁ וַיַּחֲנוּ בְּהֹר הָהָר בִּקְצֵה אֶרֶץ אֱדוֹם

**Sefaria (tévedhet):** E), in מִדְבַּר פָּארָן Nu 13:26 (P), specif. מ׳ צִן 20:1; 33:36, cf. מ׳ קָדֵשׁ ψ 29:8; on W. border of Edom Nu 20:16 (E), 33:37

## T3a14f6b1f5d0 (H7058 קֶ֫מַח)

> **Az előző szakasz vége:** …H7058. qemach

> **Szakasz:** קֶ֫מַח noun [masculine] flour, meal; — absolute ק׳ 1Sam 1:24 +, קָ֑מַח Isa 47:2; construct קֶמַח Num 5:15; — Judg 6:19 (material for unleavened cakes), 1Sam 1:24; 28:24; 2Kin 4:41; defined by סֹלֶת (q. v.) Gen 18:6, distinguished from סֹלֶת1Kin 5:2; of barley (שְׂעֹרִים) Num 5:15 (P), but 2Sam 17:28 + ⟦HELY⟧ + other articles of food 1Chron2 Sam 12:41 (van d. H. 1Chr 12:40); kept in a) כַּד 1Kin 17:12, 14, 16; made by grinding Isa 47:2; ק׳ יַעֲשֶׂה צֶמַחבְּלִי Hosea 8:7.

- A: `חִטִּם, שְׂעֹרִים, קָלִי;`
- B: `קָלִי שְׂעֹרִים, חִטִּם,;`

**Versek (TAHOT):**

- 2Sám 17:28: מִשְׁכָּב וְסַפּוֹת וּכְלִי יוֹצֵר וְחִטִּים וּשְׂעֹרִים וְקֶמַח וְקָלִי וּפוֹל וַעֲדָשִׁים וְקָלִי
- 4Móz 5:15: וְהֵבִיא הָאִישׁ אֶת אִשְׁתּוֹ אֶל הַכֹּהֵן וְהֵבִיא אֶת קָרְבָּנָהּ עָלֶיהָ עֲשִׂירִת הָאֵיפָה קֶמַח שְׂעֹרִים לֹא יִצֹק עָלָיו שֶׁמֶן וְלֹא יִתֵּן עָלָיו לְבֹנָה כִּי מִנְחַת קְנָאֹת הוּא מִנְחַת זִכָּרוֹן מַזְכֶּרֶת עָוֹן
- 1Kir 4:22: וַיְהִי לֶחֶם שְׁלֹמֹה לְיוֹם אֶחָד שְׁלֹשִׁים כֹּר סֹלֶת וְשִׁשִּׁים כֹּר קָמַח
- 1Krón 12:39: וַיִּהְיוּ שָׁם עִם דָּוִיד יָמִים שְׁלוֹשָׁה אֹכְלִים וְשׁוֹתִים כִּי הֵכִינוּ לָהֶם אֲחֵיהֶם
- 1Kir 17:12: וַתֹּאמֶר חַי יְהוָה אֱלֹהֶיךָ אִם יֶשׁ לִי מָעוֹג כִּי אִם מְלֹא כַף קֶמַח בַּכַּד וּמְעַט שֶׁמֶן בַּצַּפָּחַת וְהִנְנִי מְקֹשֶׁשֶׁת שְׁנַיִם עֵצִים וּבָאתִי וַעֲשִׂיתִיהוּ לִי וְלִבְנִי וַאֲכַלְנֻהוּ וָמָתְנוּ
- 1Móz 18:6: וַיְמַהֵר אַבְרָהָם הָאֹהֱלָ האֶל שָׂרָה וַיֹּאמֶר מַהֲרִי שְׁלֹשׁ סְאִים קֶמַח סֹלֶת לוּשִׁי וַעֲשִׂי עֻגוֹת

**Sefaria (tévedhet):** 1 K 5:2; of barley (שְׂעֹרִים) Nu 5:15 (P), but 2 S 17:28 + חִטִּם, שְׂעֹרִים, קָלִי; + other articles of food 1 Ch 12:41 (van d. H. v 40); kept

## T3bdb441c4638 (H2738 חָרוּל)

> **Az előző szakasz vége:** …H2738. charul

> **Szakasz:** חָרוּל noun [masculine] a kind of weed, perhaps chickpea (cicercula), see Löw^p. 153 (Syriac ܚܽܘܪܠܴܐ fodder for horses; ᵑ7 Prov 24:31 gives חוּרְלָא) — absolute ח׳ Job 30:7; Zeph 2:9; plural חֲרֻלִים Prov 24:31; — as growing in devastated land, collective Zeph 2:9; in vineyard of slothful, plural כִּסּוּ פניו ח׳ Prov 24:31 (|| ⟦HELY⟧ as sole shelter of certain outcast peoples Job 30:7 (שִׂיחִים).

- A: `קִמְּשׂגִים);`
- B: `קִמְּשׂנִים);`

**Versek (TAHOT):**

- Péld 24:31: וְהִנֵּה עָלָה כֻלּוֹ קִמְּשֹׂנִים כָּסּוּ פָנָיו חֲרֻלִּים וְגֶדֶר אֲבָנָיו נֶהֱרָסָה
- Jób 30:7: בֵּין שִׂיחִים יִנְהָקוּ תַּחַת חָרוּל יְסֻפָּחוּ
- Sof 2:9: לָכֵן חַי אָנִי נְאֻם יְהוָה צְבָאוֹת אֱלֹהֵי יִשְׂרָאֵל כִּי מוֹאָב כִּסְדֹם תִּהְיֶה וּבְנֵי עַמּוֹן כַּעֲמֹרָה מִמְשַׁק חָרוּל וּמִכְרֵה מֶלַח וּשְׁמָמָה עַד עוֹלָם שְׁאֵרִית עַמִּי יְבָזּוּם וְיֶתֶר גּוֹיִי יִנְחָלוּם

**Sefaria (tévedhet):** coll. Zp 2:9; in vineyard of slothful, pl. כִּסּוּ פניו ח׳ Pr 24:31 (‖ קִמְּשׂנִים); as sole shelter of certain outcast peoples Jb 30:7 (שִׂיחִים

## T51964989b7be (H8361 שִׁתִּין)

> **Az előző szakasz vége:** …H8361. shittin

> **Szakasz:** שִׁתִּין noun indeclinable sixty; — אַמִּין שׁ׳ Ezra 6:3 (twice in verse); Dan 3:1; שׁ׳ ⟦HELY⟧ וְתַרְתֵּין 6:1.

> **A következő szakasz eleje:** שִׁתִּין sixty, see שׁדת.…

- A: `שְׁגִין`
- B: `שְׁנִין`

**Versek (TAHOT):**

- Dán 3:1: נְבוּכַדְנֶצַּר מַלְכָּ אעֲבַד צְלֵם דִּי דְהַב רוּמֵהּ אַמִּין שִׁתִּין פְּתָיֵהּ אַמִּין שִׁת אֲקִימֵהּ בְּבִקְעַת דּוּרָא בִּמְדִינַת בָּבֶל
- Dán 5:31: וְדָרְיָוֶשׁ מָדָאָ הקַבֵּל מַלְכוּתָ אכְּבַר שְׁנִין שִׁתִּין וְתַרְתֵּין
- Ezsd 6:3: בִּשְׁנַת חֲדָה לְכוֹרֶשׁ מַלְכָּ אכּוֹרֶשׁ מַלְכָּ אשָׂם טְעֵם בֵּית אֱלָהָ אבִירוּשְׁלֶם בַּיְתָ איִתְבְּנֵא אֲתַר דִּי דָבְחִין דִּבְחִין וְאֻשּׁוֹהִי מְסוֹבְלִין רוּמֵהּ אַמִּין שִׁתִּין פְּתָיֵהּ אַמִּין שִׁתִּין

**Sefaria (tévedhet):** n. indecl. sixty;—אַמִּין שׁ׳ Ezr 6:3(×2); Dn 3:1; שְׁנִין שׁ׳ וְתַרְתֵּין 6:1

## T222abd121c05 (H8532 תְּלָת)

> **Az előző szakasz vége:** …H8532. telath

> **Szakasz:** or telathah תְּלָת noun masculine, תְּלָתָה feminine, three (ᵑ7 Syriac; Biblical Hebrew שִׁלשָׁה שָׁלשָֽׁ,); — masculine תְּלָת before feminine plural noun Dan 7:5; feminine noun omitted 7:8; 7:20; feminine תְּלָתָה before masculine plural noun Dan ⟦HELY⟧ after, 3:24; 6:3; 6:11; 6:14, so אָ֯ Ezra 6:4; יוֺם תְּלָתָה 6:15 third day; suffix תְּלָתֵּהוֺן (K^§ 65, Anm,1) Dan 3:23 the three of them.

- A: `<Bible/CHAPTER VERSE:7:24;`
- B: `7:24;`

**Versek (TAHOT):**

- Dán 3:24: אֱדַיִן נְבוּכַדְנֶצַּר מַלְכָּ אתְּוַהּ וְקָם בְּהִתְבְּהָלָה עָנֵה וְאָמַר לְהַדָּבְרוֹהִי הֲלָא גֻבְרִין תְּלָתָא רְמֵינָא לְגוֹא נוּרָ אמְכַפְּתִין עָנַיִן וְאָמְרִין לְמַלְכָּ איַצִּיבָא מַלְכָּ א
- Dán 6:2: וְעֵלָּא מִנְּהוֹן סָרְכִין תְּלָתָא דִּי דָנִיֵּאל חַד מִנְּהוֹן דִּי לֶהֱוֹן אֲחַשְׁדַּרְפְּנַיָּ אאִלֵּין יָהֲבִין לְהוֹן טַעְמָ אוּמַלְכָּ אלָא לֶהֱוֵא נָזִק
- Dán 6:10: וְדָנִיֵּאל כְּדִי יְדַע דִּי רְשִׁים כְּתָבָ אעַל לְבַיְתֵהּ וְכַוִּין פְּתִיחָן לֵהּ בְּעִלִּיתֵהּ נֶגֶד יְרוּשְׁלֶם וְזִמְנִין תְּלָתָה בְיוֹמָ אהוּא בָּרֵךְ עַל בִּרְכוֹהִי וּמְצַלֵּא וּמוֹדֵא קֳדָם אֱלָהֵהּ כָּלקֳבֵל דִּי הֲוָא עָבֵד מִן קַדְמַת דְּנָה
- Dán 6:13: בֵּאדַיִן עֲנוֹ וְאָמְרִין קֳדָם מַלְכָּ אדִּי דָנִיֵּאל דִּי מִן בְּנֵי גָלוּתָ אדִּי יְהוּד לָא שָׂם עֲלָךְ מַלְכָּ אטְעֵם וְעַל אֱסָרָ אדִּי רְשַׁמְתָּ וְזִמְנִין תְּלָתָה בְּיוֹמָ אבָּעֵא בָּעוּתֵהּ
- Ezsd 6:4: נִדְבָּכִין דִּי אֶבֶן גְּלָל תְּלָתָא וְנִדְבָּךְ דִּי אָע חֲדַת וְנִפְקְתָ אמִן בֵּית מַלְכָּ אתִּתְיְהִב
- Dán 7:20: וְעַל קַרְנַיָּ אעֲשַׂר דִּי בְרֵאשַׁהּ וְאָחֳרִי דִּי סִלְקַת וּנְפַלָה מִן קֳדָמַהּ תְּלָת וְקַרְנָ אדִכֵּן וְעַיְנִין לַהּ וְפֻם מְמַלִּל רַבְרְבָן וְחֶזְוַהּ רַב מִן חַבְרָתַהּ

**Sefaria (tévedhet):** 7:5; n.f. om. v 8, 20; f. תְּלָתָה bef. n.m. pl. 7:24; after, 3:24; 6:3, 11, 14, so א—ָ Ezr 6:4; יוֹם תְּלָתָה 6:15

## T3b5abfab661e (H7919 שָׂכַל)

> **Az előző szakasz vége:** …| יָדַע); הַשְׂכֵּ(י)ל as substantive = insight, understanding: as י׳s gift to ruler and teacher, || דֵּעָה Jer 3:15; || דַּ֫עַת Job 34:35; || מַדָּע Dan 1:17; מוּסַר הַשׂ׳ Prov 1:3; דֶּרֶךְ הַשׂ׳ 21:16.

> **Szakasz:** cause to consider, give insight, teach: י׳ subject, accusative of thing, 1Chr 28:19, accusative of person Psa 32:8; Neh 9:20; Gabriel subject, 2accusative Dan 9:22; לֵב חָכָם subject, accusative of thing Prov 16:23; with לְ, 21:11; הַמַּשְׂכִּילִים שֵׂכֶל טוֺב ⟦HELY⟧ 30:22 (but Be Ke Benz etc. who shewed good skill, that is, in music, 30:21b); (הַ)מַשְׂכִּילִים Dan 11:33, 35; 12:3, 10 the teachers (so Ew Hi Bev; Thes Ke Behrm and others the wise).

> **A következő szakasz eleje:** 5 act circumspectly, prudently: absolute Amos 5:13; Psa 2:10; 36:4; מַשְׂכִּיל as substantive 14:2 = 53:3, Prov 10:5, 19; 14:35; 15:24; 17:2; Job 22:2; אִשָּׁה מַשְׂכָּ֑לֶת Prov 19:14. — Jer 50:9 has גִ…

- A: `לי׳2Chr`
- B: `לי׳ 2Chr`

**Versek (TAHOT):**

- 2Krón 30:22: וַיְדַבֵּר יְחִזְקִיָּהוּ עַל לֵב כָּל הַלְוִיִּם הַמַּשְׂכִּילִים שֵׂכֶל טוֹב לַיהוָה וַיֹּאכְלוּ אֶת הַמּוֹעֵד שִׁבְעַת הַיָּמִים מְזַבְּחִים זִבְחֵי שְׁלָמִים וּמִתְוַדִּים לַיהוָה אֱלֹהֵי אֲבוֹתֵיהֶם
- Péld 21:11: בַּעְנָשׁ לֵץ יֶחְכַּם פֶּתִי וּבְהַשְׂכִּיל לְחָכָם יִקַּח דָּעַת
- Péld 16:23: לֵב חָכָם יַשְׂכִּיל פִּיהוּ וְעַל שְׂפָתָיו יֹסִיף לֶקַח
- 2Krón 30:21: וַיַּעֲשׂוּ בְנֵי יִשְׂרָאֵל הַנִּמְצְאִים בִּירוּשָׁלִַם אֶת חַג הַמַּצּוֹת שִׁבְעַת יָמִים בְּשִׂמְחָה גְדוֹלָה וּמְהַלְלִים לַיהוָה יוֹם בְּיוֹם הַלְוִיִּם וְהַכֹּהֲנִים בִּכְלֵי עֹז לַיהוָה
- Dán 9:22: וַיָּבֶן וַיְדַבֵּר עִמִּי וַיֹּאמַר דָּנִיֵּאל עַתָּה יָצָאתִי לְהַשְׂכִּילְךָ בִינָה
- Dán 11:33: וּמַשְׂכִּילֵי עָם יָבִינוּ לָרַבִּים וְנִכְשְׁלוּ בְּחֶרֶב וּבְלֶהָבָה בִּשְׁבִי וּבְבִזָּה יָמִים

**Sefaria (tévedhet):** subj., acc. rei Pr 16:23; c. לְ, Pr 21:11; הַמַּשְׂכִּילִים שֵׂכֶל טוֹב לי׳ 2 Ch 30:22 (but Be Ke Benz etc. who shewed good skill, sc. in music

## Td95bf33286d3 (H8639 תַּרְדֵּמָה)

> **Az előző szakasz vége:** …H8639. tardemah

> **Szakasz:** תַּרְדֵּמָה noun feminine deep sleep; — absolute ת׳ Gen 2:21 +; construct תַּרְדֵּמַת 1Sam 26:12; — deep sleep, usually with נָפַל + עַל person, and usually by supernatural agency: וַיַפֵּל י׳ א׳ ת׳ עַל Gen 2:21 (J; ᵐ5 ἔκστασις), ת׳ עַל ⟦HELY⟧ 15:12 (J; ᵐ5 id.), Job 4:13 = 33:15 (ᵐ5 [δεινὸς], φόβος), so תַּרְדֵּמַת י׳ 1Sam 26:12 (ᵐ5 θάμβος, result of slothfulness (על and person omitted) Prov 19:15; figurative for insensibility of spirit, נָסַךְ עֲלֵיכֶם י׳ רוּחַ ת׳ Isa 29:10.

- A: `נָָֽפְלָח`
- B: `נָֽפְלָה`

**Versek (TAHOT):**

- 1Móz 15:12: וַיְהִי הַשֶּׁמֶשׁ לָבוֹא וְתַרְדֵּמָה נָפְלָה עַל אַבְרָם וְהִנֵּה אֵימָה חֲשֵׁכָה גְדֹלָה נֹפֶלֶת עָלָיו
- Jób 4:13: בִּשְׂעִפִּים מֵחֶזְיֹנוֹת לָיְלָה בִּנְפֹל תַּרְדֵּמָה עַל אֲנָשִׁים
- 1Móz 2:21: וַיַּפֵּל יְהוָה אֱלֹהִים תַּרְדֵּמָה עַל הָאָדָם וַיִּישָׁן וַיִּקַּח אַחַת מִצַּלְעֹתָיו וַיִּסְגֹּר בָּשָׂר תַּחְתֶּנָּה
- Jób 33:15: בַּחֲלוֹם חֶזְיוֹן לַיְלָה בִּנְפֹל תַּרְדֵּמָה עַל אֲנָשִׁים בִּתְנוּמוֹת עֲלֵי מִשְׁכָּב
- 1Sám 26:12: וַיִּקַּח דָּוִד אֶת הַחֲנִית וְאֶת צַפַּחַת הַמַּיִם מֵרַאֲשֹׁתֵי שָׁאוּל וַיֵּלְכוּ לָהֶם וְאֵין רֹאֶה וְאֵין יוֹדֵעַ וְאֵין מֵקִיץ כִּי כֻלָּם יְשֵׁנִים כִּי תַּרְדֵּמַת יְהוָה נָפְלָה עֲלֵיהֶם

**Sefaria (tévedhet):** sleep, usually c. נָפַל + עַל pers., and usually by supernat. agency: וַיַּפֵּל י׳ א׳ ת׳ עַל Gn 2:21 (J; 𝔊 ἔκστασις), ת׳ נָֽפְלָה עַל 15:12 (J; 𝔊 id.), Jb 4:13

## T2253e8fd3b98 (H2069 זְבַדְיָהוּ)

> **Az előző szakasz vége:** …2Chr 17:8.

> **Szakasz:** an officer of ⟦HELY⟧ 19:11. זְבַדְיָה

> **A következő szakasz eleje:** 3 Benjamites,…

- A: `Jehoshaphat 2Chr`
- B: `Jehoshaphat2Chr`

**Versek (TAHOT):**

- 2Krón 19:11: וְהִנֵּה אֲמַרְיָהוּ כֹהֵן הָרֹאשׁ עֲלֵיכֶם לְכֹל דְּבַר יְהוָה וּזְבַדְיָהוּ בֶן יִשְׁמָעֵאל הַנָּגִיד לְבֵית יְהוּדָה לְכֹל דְּבַר הַמֶּלֶךְ וְשֹׁטְרִים הַלְוִיִּם לִפְנֵיכֶם חִזְקוּ וַעֲשׂוּ וִיהִי יְהוָה עִם הַטּוֹב

**Sefaria (tévedhet):** 1. Levites, a. 1 Ch 26:2; b. 2 Ch 17:8. 2. an officer of Jehoshaphat 2 Ch 19:11. זְבַדְיָה 3. Benjamites, a. 1 Ch 8:15; b. 1 Ch 8

## T92699c9bdd53 (H0061 אֲבָל)

> **Az előző szakasz vége:** …wbeit, but Dan 10:7, 21; Ezra 10:13; 2Chr 1:4; 19:3; 33:17 (compare Arabic بَلْ of a truth, sometimes, from the context, nay rather Qor 2:82; 2:94; 2:110; 2:129; 2:149; 2:165; 2:261; 3:143; 4:52 etc.)

> **Szakasz:** III. אבל (compare Arabic […] able to manage camels, from , collective, Sabean אבל camel DHM^ZMG 1883, 329). On this etymology, form ⟦HELY⟧ needs explanation; GFM (privately) queries whether, if Genuine, name may not be theophoric (x + £l), possibly error for אַדְבְּאֵל; or Aramaic Aph`el from יבל (which in any case may have influenced pronunciation).

- A: `׳אוֺ`
- B: `אוֺ׳`

**Versek (TAHOT):**

- 1Móz 17:19: וַיֹּאמֶר אֱלֹהִים אֲבָל שָׂרָה אִשְׁתְּךָ יֹלֶדֶת לְךָ בֵּן וְקָרָאתָ אֶת שְׁמוֹ יִצְחָק וַהֲקִמֹתִי אֶת בְּרִיתִי אִתּוֹ לִבְרִית עוֹלָם לְזַרְעוֹ אַחֲרָיו
- 1Móz 42:21: וַיֹּאמְרוּ אִישׁ אֶל אָחִיו אֲבָל אֲשֵׁמִים אֲנַחְנוּ עַל אָחִינוּ אֲשֶׁר רָאִינוּ צָרַת נַפְשׁוֹ בְּהִתְחַנְנוֹ אֵלֵינוּ וְלֹא שָׁמָעְנוּ עַל כֵּן בָּאָה אֵלֵינוּ הַצָּרָה הַזֹּאת
- 2Sám 14:5: וַיֹּאמֶר לָהּ הַמֶּלֶךְ מַה לָּךְ וַתֹּאמֶר אֲבָל אִשָּׁה אַלְמָנָה אָנִי וַיָּמָת אִישִׁי
- 1Kir 1:43: וַיַּעַן יוֹנָתָן וַיֹּאמֶר לַאֲדֹנִיָּהוּ אֲבָל אֲדֹנֵינוּ הַמֶּלֶךְ דָּוִד הִמְלִיךְ אֶת שְׁלֹמֹה
- 2Kir 4:14: וַיֹּאמֶר וּמֶה לַעֲשׂוֹת לָהּ וַיֹּאמֶר גֵּיחֲזִי אֲבָל בֵּן אֵין לָהּ וְאִישָׁהּ זָקֵן
- 2Krón 1:4: אֲבָל אֲרוֹן הָאֱלֹהִים הֶעֱלָה דָוִיד מִקִּרְיַת יְעָרִים בַּהֵכִין לוֹ דָּוִיד כִּי נָטָה לוֹ אֹהֶל בִּירוּשָׁלִָם

**Sefaria (tévedhet):** nincs

## T7ef8c48dab74 (H7628 שְׁבִי)

> **Az előző szakasz vége:** …noun masculine whence] שְׁבִיָּה

> **Szakasz:** noun feminine captive (compare Rahlfs^עני u. ענר in Psalm 63); — שׁ׳ בַּת־צִיּוֺן Isa 52:2b (Bev^JPhII. xcii (1888) p.127 ingeniously, ׳וגו הַבַּת, שְׁבִי compare || שְׁבִי, v^a and, on ⟦HELY⟧ Lam 2:13; read also שׁ׳ יְרוּשָׁלָ֑םִ v^a (for שְׁבִי) Oort Bu Du Che^HParticiple Marti.

- A: `{abbrev}הַבּ,`
- B: `הַבּ׳,`

**Versek (TAHOT):**

- Sir 2:13: מָה אֲעִידֵךְ מָה אֲדַמֶּה לָּךְ הַבַּת יְרוּשָׁלִַם מָה אַשְׁוֶה לָּךְ וַאֲנַחֲמֵךְ בְּתוּלַת בַּת צִיּוֹן כִּי גָדוֹל כַּיָּם שִׁבְרֵךְ מִי יִרְפָּא לָךְ
- Ézs 52:2: הִתְנַעֲרִי מֵעָפָר קוּמִי שְּׁבִי יְרוּשָׁלִָם הִתְפַּתְּחִי מוֹסְרֵי צַוָּארֵךְ שְׁבִיָּה בַּת צִיּוֹן

**Sefaria (tévedhet):** nincs

## T3de6d2ec5801 (H8648 תְּרֵין)

> **Az előző szakasz vége:** …תֶּ֫רַח proper name

> **Szakasz:** masculine father of Abraham: (a kind of ibex (compare Assyrian turdâ—u, Arabic […] Nö^ZMG xxxlii (1879), 331, Syriac […] capra cauca-sica), but against this Nö^ZMG xl (1886), 167; proper name, of divinity Jen^ZA vi. 70); — ת׳ Gen 11:25-26, 27 (twice in verse); 11:28, 31, 32 (twice in verse); Josh 24:2; ⟦HELY⟧ Gen 11:24; 1Chr 1:26; Θαρρα, ᵐ5^L Θαρα. — See Selbie^Hast. DB TERAH.

> **A következő szakasz eleje:** 2. location station on Exodus Journey Num 33:27-28, Ταραθ.…

- A: `תָּ֑רַח`
- B: `תָּ֑רַת`

**Versek (TAHOT):**

- 1Móz 11:24: וַיְחִי נָחוֹר תֵּשַׁע וְעֶשְׂרִים שָׁנָה וַיּוֹלֶד אֶת תָּרַח
- Józs 24:2: וַיֹּאמֶר יְהוֹשֻׁעַ אֶל כָּל הָעָם כֹּה אָמַר יְהוָה אֱלֹהֵי יִשְׂרָאֵל בְּעֵבֶר הַנָּהָר יָשְׁבוּ אֲבוֹתֵיכֶם מֵעוֹלָם תֶּרַח אֲבִי אַבְרָהָם וַאֲבִי נָחוֹר וַיַּעַבְדוּ אֱלֹהִים אֲחֵרִים
- 1Krón 1:26: שְׂרוּג נָחוֹר תָּרַח
- 1Móz 11:28: וַיָּמָת הָרָן עַל פְּנֵי תֶּרַח אָבִיו בְּאֶרֶץ מוֹלַדְתּוֹ בְּאוּר כַּשְׂדִּים
- 1Móz 11:25: וַיְחִי נָחוֹר אַחֲרֵי הוֹלִידוֹ אֶת תֶּרַח תְּשַׁע עֶשְׂרֵה שָׁנָה וּמְאַת שָׁנָה וַיּוֹלֶד בָּנִים וּבָנוֹת

**Sefaria (tévedhet):** nincs

## T11d56d31d05e (H6341 פַּח)

> **Az előző szakasz vége:** …H6341. pach

> **Szakasz:** I. פַּח noun masculine^Psa 124:7 bird-trap (compare Wilkinson^Egyptians (1878) ii, 103, 109 f. Dr^Amos 3:5 Hoffm^ZAW iii (1883), 101); **compare also Baldensperger^PEF 1905, 38 ⟦HELY⟧ used now of a trap with a net). — פ׳ absolute Hosea 5:1 +, פָּ֑ךְ Jer 48:44 +; construct פַּךְ Hosea 9:8 +; plural פַּחִים Jer 18:22 +; —

> **A következő szakasz eleje:** 1 literal יַעֲלֶה פ׳ Amos 3:5b (as metaphor; v:a strike out פ׳), Prov 7:23; Eccl 9:12 (with אָחוּז; both in simile).…

- A: `(pahµ`
- B: `(paḥ`

**Versek (TAHOT):**

- Hós 5:1: שִׁמְעוּ זֹאת הַכֹּהֲנִים וְהַקְשִׁיבוּ בֵּית יִשְׂרָאֵל וּבֵית הַמֶּלֶךְ הַאֲזִינוּ כִּי לָכֶם הַמִּשְׁפָּט כִּי פַח הֱיִיתֶם לְמִצְפָּה וְרֶשֶׁת פְּרוּשָׂה עַל תָּבוֹר
- Jer 48:44: הַנָּס מִפְּנֵי הַפַּחַד יִפֹּל אֶל הַפַּחַת וְהָעֹלֶה מִן הַפַּחַת יִלָּכֵד בַּפָּח כִּי אָבִיא אֵלֶיהָ אֶל מוֹאָב שְׁנַת פְּקֻדָּתָם נְאֻם יְהוָה
- Ámós 3:5: הֲתִפֹּל צִפּוֹר עַל פַּח הָאָרֶץ וּמוֹקֵשׁ אֵין לָהּ הֲיַעֲלֶה פַּח מִן הָאֲדָמָה וְלָכוֹד לֹא יִלְכּוֹד
- Hós 9:8: צֹפֶה אֶפְרַיִם עִם אֱלֹהָי נָבִיא פַּח יָקוֹשׁ עַל כָּל דְּרָכָיו מַשְׂטֵמָה בְּבֵית אֱלֹהָיו

**Sefaria (tévedhet):** 103, 109 f. Dr Am 3:5 HoffmZAW iii (1883), 101);* cf. also BaldenspergerPEF 1905, 38 (paḥ used now פ׳ abs. Ho 5:1 +, פָּ֑ח Je 48:44 +; cstr. פַּח Ho

## T349958ba9a1e (H0386 אֵיתָן)

> **Az előző szakasz vége:** …אֵיתָן Gen 49:24 8t.; אֵתָן Job 33:19; suffix אֵיתָנוֺ Exod 14:27; plural אֵיתָנִים Job 12:19; אֵתָנִים 1Kin 8:2; Micah 6:2; (in form, an 'elative,' Ew^§ 162 b = Arabic comparative and superlative); —

> **Szakasz:** ever-flowing (opposed to אַכְזָב), נַחַל אֵיתָן Amos 5:24 an ever-flowing wady, Deut 21:4 (see Dr); as substantive in נַהֲרוֺת אֵיתָּן Psa 74:15 rivers of steady flow; as substantive also Exod 14:27 (J), the sea returned לְאֵיתָנוֺ to its steady flow, יֶרַח הָאֵיתָנִים 1Kin 8:2 month of steady flowings = 7th mo., ⟦HELY⟧ (post-Biblical Tisri).

> **A következő szakasz eleje:** 2 figurative permanent, enduring גּוֺי אֵיתָן הוּא Jer 5:15, i.e. a nation whose numbers never dwindle or fail, imperishable, וְרִיב עֲצָמָיו א׳ Job 33:19 Kt the strife of his bones is constant, Gen 4…

- A: `Oct.-Nov.`
- B: `Oct.-;Nov.`

**Versek (TAHOT):**

- 1Kir 8:2: וַיִּקָּהֲלוּ אֶל הַמֶּלֶךְ שְׁלֹמֹה כָּל אִישׁ יִשְׂרָאֵל בְּיֶרַח הָאֵתָנִים בֶּחָג הוּא הַחֹדֶשׁ הַשְּׁבִיעִי
- 2Móz 14:27: וַיֵּט מֹשֶׁה אֶת יָדוֹ עַל הַיָּם וַיָּשָׁב הַיָּם לִפְנוֹת בֹּקֶר לְאֵיתָנוֹ וּמִצְרַיִם נָסִים לִקְרָאתוֹ וַיְנַעֵר יְהוָה אֶת מִצְרַיִם בְּתוֹךְ הַיָּם

**Sefaria (tévedhet):** its steady flow, יֶרַח הָאֵיתָנִים 1 K 8:2 month of steady flowings = 7th mo., Oct.–Nov. (post-Bibl Tisri). 2. fig. permanent, enduring גּוֹי אֵיתָן הוּא Je 5;15, i. e

## T8f9cff31d354 (H5844 עָטָה)

> **Az előző szakasz vége:** …H5844. atah

> **Szakasz:** I. עָטָה verb wrap oneself, enwrap envelop oneself (Arabic غَطَا cover, conceal; Aramaic extinguish, destroy; Assyrian ⟦HELY⟧ darkness); —

> **A következő szakasz eleje:** Qal Perfect3masculine singular וְע׳ (consecutive) Jer 43:12; 3plural וְעָטוּ (consecutive) Micah 3:7; Imperfect3masculine singular יַעְטֶה Lev 13:45 2t., וַיַּ֫עַט Isa 59:17; 2masculine singular תַּעְ…

- A: `eṭû, be dark, eṭûtu,`
- B: `e‰û, be dark, e‰ûtu,`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** oneself, enwrap, envelop oneself (Arabic غَطَا cover, conceal; Aramaic ܥܛܳܐ extinguish, destroy; Assyrian eṭû, be dark, eṭûtu, darkness);— Qal Pf. 3 ms. וְע׳ (consec.) Je 43:12; 3 pl. וְעָטוּ

## T795156819747 (H6160 עֲרָבָה)

> **Az előző szakasz vége:** …עַרְבָתִי see בֵּית הָעֲרָבָה

> **Szakasz:** V. ערב (√ of following; compare Assyrian erêbu, enter, go in; erêb šamši, sunset; Arabic […] set (distinct from depart, = Sabean עֿרב withdraw, according to DHM^Epigr. Denkm. 27), place of sunset, west; Sabean מערבי מערבם, [not עֿ !] west, western, CIS^iv. p. 199 DHM^l.c.; Ethiopic […] set (of heavenly bodies), so Syriac […]; evening (Lag^BN 64 f.); Zinjirli מערב west; Late Hebrew עֶרֶב = Biblical Hebrew. Hence also ⟦HELY⟧ Europe, Lewy^Fremdw. 139).

- A: `Εὐπώπη,`
- B: `Εὐρώπη,`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** nincs

## T1bef3bb3271f (H3871 לוּחַ)

> **Az előző szakasz vége:** …H3871. luach

> **Szakasz:** לוּחַ noun masculine tablet, board or plank, plate (Late Hebrew id., Aramaic לוּחָא, […]; Arabic […]; (modern pronunciation ⟦HELY⟧ compare e.g. Spiro^Arab.-Eng. Vocab. Buhl), Ethiopic ለውሕ, but Assyrian li±û (as if from לחה) in Dl^HWB 366; see, however, lêjum (lêyum) Jäger^BAS i, 486); — ל׳ absolute Isa 30:8; construct Prov 3:3-4t.; dual לֻחֹתָ֑יִם Ezek 27:5; plural לוחֹת (לֻחוֺת, לֻחֹת) absolute Exod 32:16-17t.; construct Deut 4:13 16t.; —

> **A következő szakasz eleje:** 1 chiefly of stone tablets on which ten words were written Exod 24:12; 31:18b; 32:16 (twice in verse); 32:19 (all E), 34:1 (3 t. in verse); 34:4 (twice in verse); 34:28 (all J), Deut 4:13; 5:19; 9:9-1…

- A: `lûµ, lôµ,`
- B: `lûḥ, lôḥ,`

**Versek (TAHOT):**

- Ézs 30:8: עַתָּה בּוֹא כָתְבָהּ עַל לוּחַ אִתָּם וְעַל סֵפֶר חֻקָּהּ וּתְהִי לְיוֹם אַחֲרוֹן לָעַד עַד עוֹלָם
- Péld 3:3: חֶסֶד וֶאֱמֶת אַל יַעַזְבֻךָ קָשְׁרֵם עַל גַּרְגְּרוֹתֶיךָ כָּתְבֵם עַל לוּחַ לִבֶּךָ
- Ez 27:5: בְּרוֹשִׁים מִשְּׂנִיר בָּנוּ לָךְ אֵת כָּל לֻחֹתָיִם אֶרֶז מִלְּבָנוֹן לָקָחוּ לַעֲשׂוֹת תֹּרֶן עָלָיִךְ
- 2Móz 32:16: וְהַלֻּחֹת מַעֲשֵׂה אֱלֹהִים הֵמָּה וְהַמִּכְתָּב מִכְתַּב אֱלֹהִים הוּא חָרוּת עַל הַלֻּחֹת
- 5Móz 4:13: וַיַּגֵּד לָכֶם אֶת בְּרִיתוֹ אֲשֶׁר צִוָּה אֶתְכֶם לַעֲשׂוֹת עֲשֶׂרֶת הַדְּבָרִים וַיִּכְתְּבֵם עַל שְׁנֵי לֻחוֹת אֲבָנִים

**Sefaria (tévedhet):** NH id., Aramaic לוּחָא, ܠܘܽܚܳܐ; Arabic لَوْحٌ (mod. pron. lûḥ, lôḥ, cf. e.g. SpiroArabic-Eng. Vocab. Buhl), Ethiopic ለውሕ, but Assyrian lêʾu (as if from לחה

## T0cbe2e4cef6e (H3120 יָוָן)

> **Az előző szakasz vége:** …ארנבן proper name, of a location whence wine, so Co Ezek 27:19 for וְיָוָן וְדָן ᵑ0; compare Assyrian wine of Aranabanim.

> **Szakasz:** יָוָן proper name, of a people Ionia ns), Greece (Greek Ἰάονες (i.e. originally Ἰάονες), see also ᵐ5 below; Old Persian Yauna Spieg^APK 237; Assyrian Iamanu (Iavanu) Dl^Pa 248 ff. COT^Gloss; Egyptian Y:e-v:a-n-(n)a, see WMM^369f. compare also 24 ff.; see especially on this word Sta^De Populo Javan 1880) — Ionians, as traders Ezek 27:13, ᵐ5 Ἑλλάς (named with מֶשֶׁךְ תּוּבַל,; in 27:12 תַּרְשִׁישׁ in 27:14 תּוֺגַרְמָה); compare יְוָנִי (adjective, of a people) below; as distant, Isa 66:19, ᵐ5 Ἑλλάς (with ⟦HELY⟧ and הָאִיִּים הָֽרְחֹקִים; list to be emended from ᵐ5 Sta^ib. 5 ff.); called 'son' of Japhet Gen 10:2 (P) = 1Chr 1:5, and 'father' of כִּתִּים תַּרְשִׁישׁ, אֱלִישָׁא, and רֹדָנִים (so read for דֹדָנִים) Gen 10:4 (P) = 1Chr 1:7 (in these ᵐ5 Ιωυναν, see Lag^BN 84 Anm. **); addressed (personified) בָּנַיִךְ יָוָן Zech 9:13 (opposed to בניך צִיּוֺן) ᵐ5 Ἕλληνες, and so in following; מֶלֶךְ יָוָן Dan 8:21 (see מַלְכֵי מָדַי וּפָרָ֑ס 8:20) = king of Greece i.e. kingdom over which Alexander ruled, whose dominion was afterward divided (see 8:22ff.); שַׂר־יָוָן 10:20 of the guardian-angel of Greece (see שַׂר פָּרָס v^a); מַלְכוּת יָוָן 11:2 (v:b פָּרַֹס). — Ezek 27:19 וְיָוָן is textual error, see וְדָן above.

- A: `תּוּבַל לוּד, פּוּל, תַּרְשִׁישׁ,`
- B: `תַּרְשִׁישׁ, פּוּל, לוּד, תּוּבַל,`

**Versek (TAHOT):**

- Ézs 66:19: וְשַׂמְתִּי בָהֶם אוֹת וְשִׁלַּחְתִּי מֵהֶם פְּלֵיטִים אֶל הַגּוֹיִם תַּרְשִׁישׁ פּוּל וְלוּד מֹשְׁכֵי קֶשֶׁת תֻּבַל וְיָוָן הָאִיִּים הָרְחֹקִים אֲשֶׁר לֹא שָׁמְעוּ אֶת שִׁמְעִי וְלֹא רָאוּ אֶת כְּבוֹדִי וְהִגִּידוּ אֶת כְּבוֹדִי בַּגּוֹיִם
- 1Móz 10:2: בְּנֵי יֶפֶת גֹּמֶר וּמָגוֹג וּמָדַי וְיָוָן וְתֻבָל וּמֶשֶׁךְ וְתִירָס
- Ez 27:14: מִבֵּית תּוֹגַרְמָה סוּסִים וּפָרָשִׁים וּפְרָדִים נָתְנוּ עִזְבוֹנָיִךְ
- 1Krón 1:5: בְּנֵי יֶפֶת גֹּמֶר וּמָגוֹג וּמָדַי וְיָוָן וְתֻבָל וּמֶשֶׁךְ וְתִירָס
- Ez 27:12: תַּרְשִׁישׁ סֹחַרְתֵּךְ מֵרֹב כָּל הוֹן בְּכֶסֶף בַּרְזֶל בְּדִיל וְעוֹפֶרֶת נָתְנוּ עִזְבוֹנָיִךְ

**Sefaria (tévedhet):** nincs

## T866435b50040 (H7114 קָצַר)

> **Az előző szakasz vége:** …verb be short (Late Hebrew קָצֵר short, קִצֵּר shorten; Arabic قَصَرَ shorten, be short, with come short of; Jewish-Aramaic קְצַר be short); —

> **Szakasz:** Perfect3masculine singular קָצַר Isa 28:20; Micah 2:7 (SS קְצַר from adjective קָצֵר); 3 feminine singular קָֽצְרָה Isa 50:2; 59:1; Imperfect3feminine singular תִּקְצַר Job 21:4 +, 3 feminine plural תִּקְצֹרְנָה Prov 10:27; Infinitive absolute קָצוֺר Isa 50:2; Passive participle feminine plural קְצֻרוֺת Ezek 42:5; — be short, of bed Isa 28:20 (figurative), of לְשָׁכוֺת Ezek 42:5; especially (figurative) of יַד י׳, i.e. be ineffective, powerless Num 11:23 (JE), with מִן compare Isa 50:2 (+ infinitive absolute), 59:1; with רוּחַ בֶפֶשׁ,, = be impatient (opposed to [אָרַח] Hiph`il 1 (c)): וִתִּק׳ נֶפֶשׁ הָעָם Num 21:4b (JE), of utter discouragement, compare (of רוּחַ) Job 21:4; ⟦HELY⟧ Judg 16:16 i.e. he was worn out (by importunity), so of prophets (representing י׳) Zech 11:8 (ב person) reach limit of patience with, endurance of; of י׳ Judg 10:16 (ב of thing); ק׳ רוּחַ י׳ Micah 2:7 (see above); ק׳ of time Prov 10:27 (years of wicked).

> **A következő szakasz eleje:** Pi`el shorten Perfect3masculine singular קִצַּר יָמַי Psa 102:24.…

- A: `וַתִּק׳ נַפְשׁוֺ`
- B: `׳וַתִּק נַפְשׁוֺ`

**Versek (TAHOT):**

- Bír 16:16: וַיְהִי כִּי הֵצִיקָה לּוֹ בִדְבָרֶיהָ כָּל הַיָּמִים וַתְּאַלֲצֵהוּ וַתִּקְצַר נַפְשׁוֹ לָמוּת
- Jób 21:4: הֶאָנֹכִי לְאָדָם שִׂיחִי וְאִם מַדּוּעַ לֹא תִקְצַר רוּחִי
- 4Móz 21:4: וַיִּסְעוּ מֵהֹר הָהָר דֶּרֶךְ יַם סוּף לִסְבֹב אֶת אֶרֶץ אֱדוֹם וַתִּקְצַר נֶפֶשׁ הָעָם בַּדָּרֶךְ
- Zak 11:8: וָאַכְחִד אֶת שְׁלֹשֶׁת הָרֹעִים בְּיֶרַח אֶחָד וַתִּקְצַר נַפְשִׁי בָּהֶם וְגַם נַפְשָׁם בָּחֲלָה בִי

**Sefaria (tévedhet):** נֶפֶשׁ הָעָם Nu 21:4b (JE), of utter discouragement, cf. (of רוּחַ) Jb 21:4; וַתִּק׳ נַפְשׁוֹ Ju 16:16 i.e. he was worn out (by importunity), so of proph

## T6c35ca663522 (H8252 שָׁקַט)

> **Az előző szakasz vége:** …r יַשְׁקִיט Prov 15:18, יַשְׁקִט Job 34:29; Imperative masculine singular הַשְׁקֵט Isa 7:4; Infinitive absolute הַשְׁקֵט 32:17 +; construct הַשְׁקִיט Psa 94:13, קִט- Job 37:17, קֵט- Isa 57:20; Jer 49:23; —

> **Szakasz:** shew quietness (inner causative), of men Isa 7:4 (+אַל־תִּירָא), of sea 57:20 = Jer 49:23, earth Job 37:17 ( +מִדָּרוֺם); hence Infinitive absolute = substantive, quietness, display of quietness Isa 30:15, עֲבֹדַת הַצְּדָקָה הַשְׁקֵט וָבֶ֫טַח 32:17 the product of righteousness is quietness and security (Du Che^Hpt Marti strike out ⟦HELY⟧ as dittograph from v^a, read הַמִּשְׁפָּט for הַשְׁקֵט, and strike out וָ: the product of justice is security); (presumptuous) security, שַׁלְוַת הַשְׁקֵט Ezek 16:49 (of Sodom).

> **A következő szakasz eleje:** 2 cause quietness: subject י׳ Job 34:29, לְהַשְׁקִיט לוֺ מִימֵי רָ֑ע Psa 94:13; pacify, allay, object רִיב Prov 15:18.…

- A: `הַצּ׳`
- B: `׳הַצּ`

**Versek (TAHOT):**

- Ézs 32:17: וְהָיָה מַעֲשֵׂה הַצְּדָקָה שָׁלוֹם וַעֲבֹדַת הַצְּדָקָה הַשְׁקֵט וָבֶטַח עַד עוֹלָם

**Sefaria (tévedhet):** nincs

## Ta129d6fdd9cd (H4334 מִישׁוֹר)

> **Az előző szakasz vége:** …מִישׁוֺר noun masculine^Jer 48:8 level place, uprightness; — מ׳ Psa 27:11 9t.; מִישֹׁר Zech 4:7 (see Baer) + 12 t.; —

> **Szakasz:** level country, table-land, plain: antith. הר(יםׅ 1Kin 20:23, 25; Zech 4:7; עָקֹב Isa 40:4 מַעֲקַשִּׁים 42:16 + ⟦HELY⟧ 26:10; || עֵמֶק Jer 21:13; הַמִּישׁוֺר specifically of the elevated plateau or table-land between the Arnon and Heshbon Deut 3:10; 4:43; Josh 13:9, 16, 17, 21; 20:8; Jer 48:8, 21.

> **A következő szakasz eleje:** 2 level place (free from obstacles), figurative for place of safety, comfort, and prosperity Psa 26:12; ארח מ׳ 27:11 אֶרֶץ מ׳ 143:10.…

- A: `שְׁפֵלָה 2Chr`
- B: `שְׁפֵלָה2Chr`

**Versek (TAHOT):**

- 2Krón 26:10: וַיִּבֶן מִגְדָּלִים בַּמִּדְבָּר וַיַּחְצֹב בֹּרוֹת רַבִּים כִּי מִקְנֶה רַּב הָיָה לוֹ וּבַשְּׁפֵלָה וּבַמִּישׁוֹר אִכָּרִים וְכֹרְמִים בֶּהָרִים וּבַכַּרְמֶל כִּי אֹהֵב אֲדָמָה הָיָה
- Ézs 42:16: וְהוֹלַכְתִּי עִוְרִים בְּדֶרֶךְ לֹא יָדָעוּ בִּנְתִיבוֹת לֹא יָדְעוּ אַדְרִיכֵם אָשִׂים מַחְשָׁךְ לִפְנֵיהֶם לָאוֹר וּמַעֲקַשִּׁים לְמִישׁוֹר אֵלֶּה הַדְּבָרִים עֲשִׂיתִם וְלֹא עֲזַבְתִּים
- Jer 21:13: הִנְנִי אֵלַיִךְ יֹשֶׁבֶת הָעֵמֶק צוּר הַמִּישֹׁר נְאֻם יְהוָה הָאֹמְרִים מִי יֵחַת עָלֵינוּ וּמִי יָבוֹא בִּמְעוֹנוֹתֵינוּ
- Ézs 40:4: כָּל גֶּיא יִנָּשֵׂא וְכָל הַר וְגִבְעָה יִשְׁפָּלוּ וְהָיָה הֶעָקֹב לְמִישׁוֹר וְהָרְכָסִים לְבִקְעָה
- Zak 4:7: מִי אַתָּה הַר הַגָּדוֹל לִפְנֵי זְרֻבָּבֶל לְמִישֹׁר וְהוֹצִיא אֶת הָאֶבֶן הָרֹאשָׁה תְּשֻׁאוֹת חֵן חֵן לָהּ
- 1Kir 20:23: וְעַבְדֵי מֶלֶךְ אֲרָם אָמְרוּ אֵלָיו אֱלֹהֵי הָרִים אֱלֹהֵיהֶם עַל כֵּן חָזְקוּ מִמֶּנּוּ וְאוּלָם נִלָּחֵם אִתָּם בַּמִּישׁוֹר אִם לֹא נֶחֱזַק מֵהֶם

**Sefaria (tévedhet):** ים) 1 K 20:23, 25 Zc 4:7; עָקֹב Is 40:4; מַעֲקַשִּׁים 42:16; + שְׁפֵלָה 2 Ch 26:10; ‖ עֵמֶק Je 21:13; הַמִּישׁוֹר specifically of the elevated plateau or 3

## Tbb4d9748902b (H4915 מֹ֫שֶׁל)

> **Az előző szakasz vége:** …I. [מָ֫שֶׁל noun [masculine] likeness, one like; only suffix מָשְׁלוֺ Job 41:25 his likeness, i.e. one like him.

> **Szakasz:** II. [מ֫שֶׁל] noun [masculine] dominion; — suffix ⟦HELY⟧ Zech 9:10 (of Messianic king); כְּמָשְׁלוֺ אֲשֶׁר מָשָׁ֑ל Dan 11:4 (of Alexander).

- A: `עַדיָֿםמָשְׁלוֺמִיָּם`
- B: `מָשְׁלוֺ מִיָּם עַד־יָם`

**Versek (TAHOT):**

- Zak 9:10: וְהִכְרַתִּי רֶכֶב מֵאֶפְרַיִם וְסוּס מִירוּשָׁלִַם וְנִכְרְתָה קֶשֶׁת מִלְחָמָה וְדִבֶּר שָׁלוֹם לַגּוֹיִם וּמָשְׁלוֹ מִיָּם עַד יָם וּמִנָּהָר עַד אַפְסֵי אָרֶץ
- Dán 11:4: וּכְעָמְדוֹ תִּשָּׁבֵר מַלְכוּתוֹ וְתֵחָץ לְאַרְבַּע רוּחוֹת הַשָּׁמָיִם וְלֹא לְאַחֲרִיתוֹ וְלֹא כְמָשְׁלוֹ אֲשֶׁר מָשָׁל כִּי תִנָּתֵשׁ מַלְכוּתוֹ וְלַאֲחֵרִים מִלְּבַד אֵלֶּה

**Sefaria (tévedhet):** nincs

## T142bcf82653b (H7462 רָעָה)

> **Az előző szakasz vége:** …H7462. ra

> **Szakasz:** ⟦HELY⟧ רָעָה verb pasture, tend, graze (Assyrian rê°û, verb pasture, noun ruler, Tel Amarna ru—i (as Canaanism) Wkl^No. 181, 11; Arabic رَدَى, Ethiopic […] Aramaic רְעָא, , all = Biblical Hebrew); —

> **A következő szakasz eleje:** Qal Perfect3masculine singular consecutive וְרָעָה Micah 5:3 +, 1 singular suffix consecutive וּרְעִיתִים Ezek 34:13, 3plural suffix consecutive וְרָעוּם Jer 23:4, etc.; Imperfect3masculine singular י…

- A: `I.`
- B: `'ah I.`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** רָעָה vb. pasture, tend, graze (Assyrian rêʾû vb. pasture, n. ruler, TelAm. ruh̬i (as Canaanism) WklNo. 181, 11; Arabic

## T9c7921d87874 (H2761 חֲרַךְ)

> **Az előző szakasz vége:** …H2761. charak

> **Szakasz:** [חֲרַךְ] verb singe (ᵑ7 Syriac; Late Hebrew ⟦HELY⟧ —

> **A következő szakasz eleje:** Hithpa`el Perfect3masculine singular הִתְחָרַךְ Dan 3:27 (of hair).…

- A: `חָרַח);`
- B: `חָרַךְ);`

**Versek (TAHOT):**

- Dán 3:27: וּמִתְכַּנְּשִׁין אֲחַשְׁדַּרְפְּנַיָּ אסִגְנַיָּ אוּפַחֲוָתָ אוְהַדָּבְרֵי מַלְכָּ אחָזַיִן לְגֻבְרַיָּ אאִלֵּךְ דִּי לָא שְׁלֵט נוּרָ אבְּגֶשְׁמְהוֹן וּשְׂעַר רֵאשְׁהוֹן לָא הִתְחָרַךְ וְסָרְבָּלֵיהוֹן לָא שְׁנוֹ וְרֵיחַ נוּר לָא עֲדָת בְּהוֹן

**Sefaria (tévedhet):** חֲרַךְ vb. singe (𝔗 Syriac; NH חָרַךְ);— Hithpa. Pf. 3 ms. הִתְחָרַךְ be singed Dn 3:27 (hair

## Tbcb33b72e7cf (H2266 חָבַר)

> **Az előző szakasz vége:** …Perfect3masculine singular חִבַּר Exod 36:10; 2masculine singular וְחִבַּרְתָּ֫ 26:6 2t.; Imperfect וַיְחַבֵּר 36:10 2t.; suffix וַיְחַבְּרֵהוּ2Chr 20:36; Infinitive construct לְחַבֵּר Exod 36:18; —

> **Szakasz:** make an ally of unite one with, only ויחברהו ⟦HELY⟧ 20:36 and he united him with himself, followed by Infinitive purpose.

> **A következő szakasz eleje:** 2 unite, join (transitive), only Exodus (P), of tabernacle, object the curtains, followed by accusative + אֶלֿ of thing Exod 26:6; 36:10 (twice in verse); 36:13;. followed by accusative only 26:9; 36:…

- A: `עִמּוֺ 2Chr`
- B: `עִמּוֺ2Chr`

**Versek (TAHOT):**

- 2Krón 20:36: וַיְחַבְּרֵהוּ עִמּוֹ לַעֲשׂוֹת אֳנִיּוֹת לָלֶכֶת תַּרְשִׁישׁ וַיַּעֲשׂוּ אֳנִיּוֹת בְּעֶצְיוֹן גָּבֶר

**Sefaria (tévedhet):** Inf. cstr. לְחַבֵּר Ex 36:18;— 1. make an ally of, unite one with, only ויחברהו עִמּוֹ 2 Ch 20:36 and he united him with himself, sq. Inf. of purpose. 2

## Tac5f5fd02e8a (H1129 בָּנָה)

> **Az előző szakasz vége:** …es); Exod 1:11; Num 32:24; Josh 24:13 (all E) Judg 1:26; 18:28 22t. Kings Chronicles + Jer 32:31; Psa 122:3 (passive participle) compare Hab 2:12; of village (חָצֵר) Neh 12:29; see also below rebuild,

> **Szakasz:** i. below; (β) house Gen 33:17 (J), elsewhere in Hexateuch only Deut 6:10; 8:12; Deuteronomy 20:25; 22:8; 28:30; also 2Sam 5:11; 1Kin 22:39; 1Chr 14:1; 2Chr 2:2; Prov 24:27; Amos 5:11; Zeph 1:13; Isa 65:21; Jer 35:7, 9 compare Zech 5:11; as sign of security Ezek 28:26; compare 11:3; of luxury Eccl 2:4 compare Jer 22:14; of permanent residence 1Kin 2:36; Jer 29:5, 28; especially of temple 1Kin 3:1; 1 Kings 5:32; 6:2 + often Samuel Kings Chronicles; figurative of wisdom's house Prov 9:1; especially build temple ליהוה etc. 2Sam 7:5, 7; 1Kin 6:1 (= began to build) + 13 t. Chronicles + Isa 66:1; לְשֵׁם י׳ etc. 2Sam 7:13; 1Kin 5:17 8t. Kings; 13 t. Chronicles; לְךָ ⟦HELY⟧ 20:8; לִהְיוֺת שְׁמִי שָׁם 1Kin 8:16; 2Chr 6:5; לָשׂוּם שְׁמִי שָׁם 1Kin 9:3; object chambers, or stories 6:5, 10, court 6:36; Hosea 8:14 perhaps of idol-temples; compare 1Kin 16:32; Psa 78:69 of Yahweh's building his sanctuary, 147:2 Jerusalem, 127:1 a house; also Amos 9:6 his chambers in the heavens; of Solomon's palace 1Kin 7:1-2, 9:1, 10 +; (γ) of a fortress 2Chr 17:12; 27:4 compare of Tyre Zech 9:3 (מָצוֺר); (δ) of wall 1Kin 3:1; Isa 60:10; Ezek 13:10; 2Chr 33:14 (compare 27:3) Neh 4:4; 6:1 +; (ε) gate 2Kin 15:35 2Chr 27:3; (ζ) tower Isa 5:2; 2Chr 26:9-10, 27:4 compare figurative Song 8:9 & passive participle 4:4 (in simile); (η) siege-works against (עַל־) a city Deut 20:20 (מָצוֺר), Eccl 9:14 (מְצוֺדִים), 2Kin 25:1 = Jer 52:4; Ezek 4:2 (all דָּיֵק), & so (without עַל־) 17:17; 21:27; compare בנה עָלַי, absolute Lam 3:5 (in figurative); (θ) altar Gen 22:9; 35:7; Exod 17:15; 20:25; 24:4; Num 23:1, 14, 29 (all E), Gen 26:25; Exod 32:5 (both J), Josh 22:11 6t. Joshua 22 (all P) Judg 6:28 (passive participle) 21:4 6t. Kings Chronicles; often followed by ליהוה etc. Gen 8:20; 12:7-8, 13:18 (all J), Deut 27:5-6, Josh 8:30 (E) Judg 6:24, 26 8t. Samuel Kings Chronicles; (ι) high places (בָּמָה) 1Kin 11:7; 14:23; 2Kin 17:9; 21:3; 23:13; 2Chr 33:3, 19; Jer 7:31; 19:5; 32:35; compare גַּב Ezek 16:24, 31 (both || רָמָה) & רָמָה 16:25; (κ) צִיּוּן 39:15; also (λ) גִּדְרֹת צאֹן Num 32:16 (E); (μ) מיּ֯סַךְ הַשַּׁבָּת 2Kin 16:18.

> **A következő szakasz eleje:** b. with accusative of material Exod 20:25 (E) 1Kin 6:36; 18:32; 15:22 2Chr 16:6; Ezek 27:5; with בְּ of material 1Kin 6:15-16, 15:17; 2Chr 16:6; compare…

- A: `לְשִׁמְךָ2Chr`
- B: `לְשִׁמְךָ 2Chr`

**Versek (TAHOT):**

- 2Krón 20:8: וַיֵּשְׁבוּ בָהּ וַיִּבְנוּ לְךָ בָּהּ מִקְדָּשׁ לְשִׁמְךָ לֵאמֹר
- 1Kir 8:16: מִן הַיּוֹם אֲשֶׁר הוֹצֵאתִי אֶת עַמִּי אֶת יִשְׂרָאֵל מִמִּצְרַיִם לֹא בָחַרְתִּי בְעִיר מִכֹּל שִׁבְטֵי יִשְׂרָאֵל לִבְנוֹת בַּיִת לִהְיוֹת שְׁמִי שָׁם וָאֶבְחַר בְּדָוִד לִהְיוֹת עַל עַמִּי יִשְׂרָאֵל
- 1Kir 5:3: אַתָּה יָדַעְתָּ אֶת דָּוִד אָבִי כִּי לֹא יָכֹל לִבְנוֹת בַּיִת לְשֵׁם יְהוָה אֱלֹהָיו מִפְּנֵי הַמִּלְחָמָה אֲשֶׁר סְבָבֻהוּ עַד תֵּת יְהוָה אֹתָם תַּחַת כַּפּוֹת רַגְלָי
- 2Krón 6:5: מִן הַיּוֹם אֲשֶׁר הוֹצֵאתִי אֶת עַמִּי מֵאֶרֶץ מִצְרַיִם לֹא בָחַרְתִּי בְעִיר מִכֹּל שִׁבְטֵי יִשְׂרָאֵל לִבְנוֹת בַּיִת לִהְיוֹת שְׁמִי שָׁם וְלֹא בָחַרְתִּי בְאִישׁ לִהְיוֹת נָגִיד עַל עַמִּי יִשְׂרָאֵל
- 2Sám 7:13: הוּא יִבְנֶה בַּיִת לִשְׁמִי וְכֹנַנְתִּי אֶת כִּסֵּא מַמְלַכְתּוֹ עַד עוֹלָם
- 1Kir 9:3: וַיֹּאמֶר יְהוָה אֵלָיו שָׁמַעְתִּי אֶת תְּפִלָּתְךָ וְאֶת תְּחִנָּתְךָ אֲשֶׁר הִתְחַנַּנְתָּה לְפָנַי הִקְדַּשְׁתִּי אֶת הַבַּיִת הַזֶּה אֲשֶׁר בָּנִתָה לָשׂוּם שְׁמִי שָׁם עַד עוֹלָם וְהָיוּ עֵינַי וְלִבִּי שָׁם כָּל הַיָּמִים

**Sefaria (tévedhet):** 1 K 5:17 + 8 times K, 13 times Ch; לְךָ לְשִׁמְךָ 2 Ch 20:8; לִהְיוֹת שְׁמִי שָׁם 1 K 8:16 2 Ch 6:5; לָשׂוּם שְׁמִי שָׁם 1 K 9

## T73a2ab9cb8cb (H7680 שְׂגָא)

> **Az előző szakasz vége:** …[שְׂגָא] verb grow great (׳ס ᵑ7, Syriac […]; see Biblical Hebrew שׂגא (Aramaism in Job); —

> **Szakasz:** Imperfect3masculine singular, יִשְׂגֵּא, of injury Ezra 4:22; ⟦HELY⟧ Daniel 3:31; Dan 6:26.

- A: `שְׁלָֽמְכוֺן יִשְׂ׳`
- B: `׳שְׁלָֽמְכוֺןיִשְׂ`

**Versek (TAHOT):**

- Dán 3:31: נְבוּכַדְנֶצַּר מַלְכָּ אלְכָל עַמְמַיָּ אאֻמַיָּ אוְלִשָּׁנַיָּ אדִּי דָיְרִין בְּכָל אַרְעָ אשְׁלָמְכוֹן יִשְׂגֵּא
- Ezsd 4:22: וּזְהִירִין הֱווֹ שָׁלוּ לְמֶעְבַּד עַל דְּנָה לְמָה יִשְׂגֵּא חֲבָלָ אלְהַנְזָקַת מַלְכִין
- Dán 6:25: בֵּאדַיִן דָּרְיָוֶשׁ מַלְכָּ אכְּתַב לְכָל עַמְמַיָּ אאֻמַיָּ אוְלִשָּׁנַיָּ אדִּי דָיְרִין בְּכָל אַרְעָ אשְׁלָמְכוֹן יִשְׂגֵּא

**Sefaria (tévedhet):** BH שׂנא (Aramaism in Job));— Pe. Impf. 3 ms. יִשְׂגֵּא, of injury Ezr 4:22; שְׁלָֽמְכוֹן יִשְׂ׳ Dn 3:31; 6:26

## T82483d027886 (H4238 מַחֲזִיאֹת)

> **Az előző szakasz vége:** …H4238. Machazioth

> **Szakasz:** מַחֲזִיאֹת proper name, masculine (visions) 1Chr 25:4 (but on this compare RS^OTJC 422; ed. 2. 143), = ⟦HELY⟧ 25:30 a Hemanite chief of a course of singers.

> **A következő szakasz eleje:** II. חזה (√ of following; Arabic […] III., be opposite, front, Lane^537b; see Lg^BN 50 Dr^§ 178, compare Sabean חדֿית preposition opposite DHM in MV).…

- A: `מַהֲזִיאוֺת`
- B: `מַחֲזִיאוֺת`

**Versek (TAHOT):**

- 1Krón 25:30: לִשְׁלֹשָׁה וְעֶשְׂרִים לְמַחֲזִיאוֹת בָּנָיו וְאֶחָיו שְׁנֵים עָשָׂר
- 1Krón 25:4: לְהֵימָן בְּנֵי הֵימָן בֻּקִּיָּהוּ מַתַּנְיָהוּ עֻזִּיאֵל שְׁבוּאֵל וִירִימוֹת חֲנַנְיָה חֲנָנִי אֱלִיאָתָה גִדַּלְתִּי וְרֹמַמְתִּי עֶזֶר יָשְׁבְּקָשָׁה מַלּוֹתִי הוֹתִיר מַחֲזִיאוֹת

**Sefaria (tévedhet):** nincs

## T1cc5580fb52e (H3910 לֹט)

> **Az előző szakasz vége:** …H3910. lot

> **Szakasz:** לֹט noun [masculine] myrrh, or 'ladanum' (Greek), an aromatic gum exuded by leaves of cistus-rose, cistus villosus, Tristr^FFP, 235, and especially Nat. Hist. Bib., 458 ff.; Ri^HWB 897, compare Löw^No. 79 Di^Gen 37:25 Now^Archaeology i. 64 (Sabean לדן, SabDenkm^84; Assyrian ladunu (from Damascus) compare Schr^COT 37:25, MBAk. 1881, pp. 413 ff.; Arabic […], whence Greek λήδανον, λάδανον Hdt^iii. 112); — ⟦HELY⟧ 37:25, merchandise of Ishmaelite caravan, compare 43:11, present to Joseph (both J; ᵐ5 στακτή).

> **A következő szakasz eleje:** לטא (√ of following; meaning unknown).…

- A: `נְכֹאת וּצְרִי וָלֹט`
- B: `נְכאֹת וָלֹט וּצְרִי`

**Versek (TAHOT):**

- 1Móz 37:25: וַיֵּשְׁבוּ לֶאֱכָל לֶחֶם וַיִּשְׂאוּ עֵינֵיהֶם וַיִּרְאוּ וְהִנֵּה אֹרְחַת יִשְׁמְעֵאלִים בָּאָה מִגִּלְעָד וּגְמַלֵּיהֶם נֹשְׂאִים נְכֹאת וּצְרִי וָלֹט הוֹלְכִים לְהוֹרִיד מִצְרָיְמָ ה
- 1Móz 43:11: וַיֹּאמֶר אֲלֵהֶם יִשְׂרָאֵל אֲבִיהֶם אִם כֵּן אֵפוֹא זֹאת עֲשׂוּ קְחוּ מִזִּמְרַת הָאָרֶץ בִּכְלֵיכֶם וְהוֹרִידוּ לָאִישׁ מִנְחָה מְעַט צֳרִי וּמְעַט דְּבַשׁ נְכֹאת וָלֹט בָּטְנִים וּשְׁקֵדִים

**Sefaria (tévedhet):** nincs

## T569ab3eeac31 (H4283 מׇחֳרָת)

> **Az előző szakasz vége:** …H4283. mochorath

> **Szakasz:** or mochoratham מָחֳרָת noun feminine the morrow (the day following a past day) — absolute מ׳ Gen 19:34 +, construct מָחֳרַת Lev 23:11 +; — the morrow, Num 11:32 וְכֹל יוֺם הַמָּחֳרָת; מִמָּחֳרָת = on the morrow, so וַיְהִי מִמָּחֳרָת, Gen 19:34; Exod 18:13; 32:30; Numbers 17:23; Judg 9:42; 21:4; 1Sam 11:11; 18:10; 31:8 (= 1Chr 10:8) 2Kin 8:15; Jer 20:3; (וַיַּשְׁכִּימוּ) וַיַּשְׁכֵּם מִמָּחֳרָת, Exod 32:6; Judg 6:38; 1Sam 5:3-4, Exod 9:6 ממ הזה ׳הדבר י׳ ויעשׂ את, Num 17:6; Josh 5:12; 2Sam 11:12b: מִמָּחֳרַת הַשַּׁבָּת on the morrow of (= after) the sabbath, Lev 23:11, 15, 16, ממ׳ הַפֶּסַח Num 33:3; Josh 5:11, ⟦HELY⟧ (ᵑ0 falsely מִמָּחֳרָת) 1Sam 20:27; of the morrow after a day specified in a law, Lev 19:6 בְּיוֺם זִבְחֲכֶם יֵאָכֵּל וּמִמָּחֳרָת, 7:16. Twice (late) with לְ, Jonah 4:7 לַמָּחֳרָת on the morrow, 1Chr 29:21 לְמָחֳרַת הַיּוֺם הַהוּא. — 1Sam 30:17 strangely וַיַּכֵּם דָּוִד מֵהַנֶּשֶׁף וְעַד־הָעֶרֶב לְמָחֳרָתָם from the dawn to the evening of their following day (We Bu לְהַחֲרִימָם).

- A: `הַשֵּׁנִי מִמָּחֳרַת [ᵐ5 בַּיּוֺם] הַחֹדֶשׁ`
- B: `מִמָּחֳרַת הַחֹדֶשׁ [ᵐ5 בַּיּוֺם] הַשֵּׁנִי`

**Versek (TAHOT):**

- Józs 5:11: וַיֹּאכְלוּ מֵעֲבוּר הָאָרֶץ מִמָּחֳרַת הַפֶּסַח מַצּוֹת וְקָלוּי בְּעֶצֶם הַיּוֹם הַזֶּה
- 4Móz 33:3: וַיִּסְעוּ מֵרַעְמְסֵס בַּחֹדֶשׁ הָרִאשׁוֹן בַּחֲמִשָּׁה עָשָׂר יוֹם לַחֹדֶשׁ הָרִאשׁוֹן מִמָּחֳרַת הַפֶּסַח יָצְאוּ בְנֵי יִשְׂרָאֵל בְּיָד רָמָה לְעֵינֵי כָּל מִצְרָיִם
- 1Sám 20:27: וַיְהִי מִמָּחֳרַת הַחֹדֶשׁ הַשֵּׁנִי וַיִּפָּקֵד מְקוֹם דָּוִד וַיֹּאמֶר שָׁאוּל אֶל יְהוֹנָתָן בְּנוֹ מַדּוּעַ לֹא בָא בֶן יִשַׁי גַּם תְּמוֹל גַּם הַיּוֹם אֶל הַלָּחֶם
- 3Móz 23:11: וְהֵנִיף אֶת הָעֹמֶר לִפְנֵי יְהוָה לִרְצֹנְכֶם מִמָּחֳרַת הַשַּׁבָּת יְנִיפֶנּוּ הַכֹּהֵן
- 3Móz 19:6: בְּיוֹם זִבְחֲכֶם יֵאָכֵל וּמִמָּחֳרָת וְהַנּוֹתָר עַד יוֹם הַשְּׁלִישִׁי בָּאֵשׁ יִשָּׂרֵף
- 2Sám 11:12: וַיֹּאמֶר דָּוִד אֶל אוּרִיָּה שֵׁב בָּזֶה גַּם הַיּוֹם וּמָחָר אֲשַׁלְּחֶךָּ וַיֵּשֶׁב אוּרִיָּה בִירוּשָׁלִַם בַּיּוֹם הַהוּא וּמִמָּחֳרָת

**Sefaria (tévedhet):** nincs

## Td1c07fb71ce3 (H1661 גַּת)

> **Az előző szakasz vége:** …H1661. Gath

> **Szakasz:** II. גַּת proper name, of a location (wine-press) — Philistine city ᵐ5 Γεθ, ᵑ9 Geth, Jos^Ant. vi. 12, 2 etc., Γιττα (ed. Niese), exact site unknown (see GASm^Geog. 194 ff.), named with Gaza and Ashdod Josh 11:22 as home of remaining `Anakim; named with Ashdod, Gaza, Ashkelon and `Ekron 1Sam 6:17; with Ashkelon 1:20; with Ashkelon, ⟦HELY⟧ and Ashdod 2Chr 26:6; מֵעֶקְרוֺן וְעַד־גַּת 1Sam 7:14, compare 17:52b and also 17:52a (read גַּת for ᵐ5 גַּיְא We Dr); called גַּת פְּלִשְׁתִּים Amos 6:2; built up by Rehoboam, according to 2Chr 11:8; taken by Hazael 2Kin 12:18; also 1Sam 5:8; 17:4, 23 (of Goliath), compare 2Sam 21:20, 22 = 1Chr 20:6, 8; 1Sam 21:11; 21:13; 27:2-3, 4, 11; 2Sam 15:18; 1Kin 2:39 (twice in verse); 2:40-41, Psa 56:1; Micah 1:10, 14; 1Chr 7:21; 8:13, also 18:1 (but || מֶתֶג אַמָּה 2Sam 8:1; on change of this into reading in Chronicles see We); with ה locative, גַּ֫תָּה 1Kin 2:40.

- A: `yabne`
- B: `Yabne`

**Versek (TAHOT):**

- 2Krón 26:6: וַיֵּצֵא וַיִּלָּחֶם בַּפְּלִשְׁתִּים וַיִּפְרֹץ אֶת חוֹמַת גַּת וְאֵת חוֹמַת יַבְנֵה וְאֵת חוֹמַת אַשְׁדּוֹד וַיִּבְנֶה עָרִים בְּאַשְׁדּוֹד וּבַפְּלִשְׁתִּים
- 1Sám 1:20: וַיְהִי לִתְקֻפוֹת הַיָּמִים וַתַּהַר חַנָּה וַתֵּלֶד בֵּן וַתִּקְרָא אֶת שְׁמוֹ שְׁמוּאֵל כִּי מֵיְהוָה שְׁאִלְתִּיו
- 1Sám 6:17: וְאֵלֶּה טְחֹרֵי הַזָּהָב אֲשֶׁר הֵשִׁיבוּ פְלִשְׁתִּים אָשָׁם לַיהוָה לְאַשְׁדּוֹד אֶחָד לְעַזָּה אֶחָד לְאַשְׁקְלוֹן אֶחָד לְגַת אֶחָד לְעֶקְרוֹן אֶחָד
- 1Sám 7:14: וַתָּשֹׁבְנָה הֶעָרִים אֲשֶׁר לָקְחוּ פְלִשְׁתִּים מֵאֵת יִשְׂרָאֵל לְיִשְׂרָאֵל מֵעֶקְרוֹן וְעַד גַּת וְאֶת גְּבוּלָן הִצִּיל יִשְׂרָאֵל מִיַּד פְּלִשְׁתִּים וַיְהִי שָׁלוֹם בֵּין יִשְׂרָאֵל וּבֵין הָאֱמֹרִי
- 1Sám 17:52: וַיָּקֻמוּ אַנְשֵׁי יִשְׂרָאֵל וִיהוּדָה וַיָּרִעוּ וַיִּרְדְּפוּ אֶת הַפְּלִשְׁתִּים עַד בּוֹאֲךָ גַיְא וְעַד שַׁעֲרֵי עֶקְרוֹן וַיִּפְּלוּ חַלְלֵי פְלִשְׁתִּים בְּדֶרֶךְ שַׁעֲרַיִם וְעַד גַּת וְעַד עֶקְרוֹן

**Sefaria (tévedhet):** of remaining ʿAnaḳim; named with Ashdod, Gaza, Ashḳelon and ʿEḳron 1 S 6:17; with Ashḳelon 1 S 1:20; with Ashḳelon, Yabne and Ashdod 2 Ch 26:6; מֵעֶקְרוֹן וְעַד־גַּת 1

## T4cd35f35b22e (H3519 כָּבוֹד)

> **Az előző szakasz vége:** …of men, due to a father Mal 1:6; honour done to David by Nathan's prophecy 1Chr 17:18; עשׂה כ׳ לְ2Chr 32:33 do honour to; נתן כ׳ לְ Prov 26:8; || ישׁע Psa 62:8.

> **Szakasz:** of God, כְּבוֺדִי the honour due to me (Yahweh) Isa 42:8; 43:7; 48:11 ⟦HELY⟧ Psa 79:9; נתן כ׳ לְ 1Sam 6:5; Jer 13:16; Mal 2:2; Psa 115:1; שׂים כ׳ לְ Josh 7:19 (J), Isa 42:12; שׂים כ׳ תהלתוֺ Psa 66:2; יהב כ׳ ועז לְ 29:1; 96:7 = 1Chr 16:28; יהב כ׳ שְׁמוֺ לְ Psa 29:2; 96:8 = 1Chr 16:29; זמּר כ׳ שְׁמוֺ Psa 66:2; ספּר כבודו בגוים 96:3 = 1Chr 16:24; כ׳ מלכותך אמר Psa 145:11; נתן כבודי בגוים Ezek 39:21; אֹמֵר כָּבוֺד Psa 29:9 say Glory; יִעְלְזוּ בְּכ׳ exult with (ascriptions of) glory 149:5.

> **A következő szakasz eleje:** 7 glory as the object of honour, reverence and glorifying, כְּבוֺדִי Psa 3:4 my glory (the one whom I glorify); כְּבוֺדָם 106:20 their glory; כְּבוֺדוֺ Jer 2:11.…

- A: `כ׳ שְׁמֶ֑ךָ`
- B: `׳כ שְׁמֶ֑ךָ`

**Versek (TAHOT):**

- Ézs 48:11: לְמַעֲנִי לְמַעֲנִי אֶעֱשֶׂה כִּי אֵיךְ יֵחָל וּכְבוֹדִי לְאַחֵר לֹא אֶתֵּן
- Zsolt 79:9: עָזְרֵנוּ אֱלֹהֵי יִשְׁעֵנוּ עַל דְּבַר כְּבוֹד שְׁמֶךָ וְהַצִּילֵנוּ וְכַפֵּר עַל חַטֹּאתֵינוּ לְמַעַן שְׁמֶךָ
- Ézs 43:7: כֹּל הַנִּקְרָא בִשְׁמִי וְלִכְבוֹדִי בְּרָאתִיו יְצַרְתִּיו אַף עֲשִׂיתִיו
- Ézs 42:8: אֲנִי יְהוָה הוּא שְׁמִי וּכְבוֹדִי לְאַחֵר לֹא אֶתֵּן וּתְהִלָּתִי לַפְּסִילִים
- 1Sám 6:5: וַעֲשִׂיתֶם צַלְמֵי טְחֹרֵיכֶם וְצַלְמֵי עַכְבְּרֵיכֶם הַמַּשְׁחִיתִם אֶת הָאָרֶץ וּנְתַתֶּם לֵאלֹהֵי יִשְׂרָאֵל כָּבוֹד אוּלַי יָקֵל אֶת יָדוֹ מֵעֲלֵיכֶם וּמֵעַל אֱלֹהֵיכֶם וּמֵעַל אַרְצְכֶם
- Jer 13:16: תְּנוּ לַיהוָה אֱלֹהֵיכֶם כָּבוֹד בְּטֶרֶם יַחְשִׁךְ וּבְטֶרֶם יִתְנַגְּפוּ רַגְלֵיכֶם עַל הָרֵי נָשֶׁף וְקִוִּיתֶם לְאוֹר וְשָׂמָהּ לְצַלְמָוֶת וְשִׁית לַעֲרָפֶל

**Sefaria (tévedhet):** of God, כְּבוֹדִי the honour due to me (Yahweh) Is 42:8; 43:7; 48:11 כ׳ שְׁמֶ֑ךָ ψ 79:9; נתן כ׳ לְ 1 S 6:5 Je 13:16 Mal

## T2e650c71930b (H8371 שָׁתַת)

> **Az előző szakasz vége:** …[שָׁתַת] verb set, appoint (poetry) (|| form of שׁית Ges^§ 67ee); —

> **Szakasz:** Perfect3plural כַּצֹּאן לִשְׁאוֺל שַׁתּוּ Psa 49:15 they have been appointed (literally they have appointed them, indefinite subject) like a flock for Sheʾôl, but Gr reads שָׁ֫חוּ (שׁוח), Bae^3יֵחַתּוּ (נחת); שַׁתּוּ בַשָּׁמַים פִּיהֶם 73:9 (|| ⟦HELY⟧

- A: `בָּאָרֶץ תִּהֲלַח וּלְשׁוֺנָם)`
- B: `וּלְשׁוֺנָם תִּהֲלַךְ בָּאָרֶץ)`

**Versek (TAHOT):**

- Zsolt 73:9: שַׁתּוּ בַשָּׁמַיִם פִּיהֶם וּלְשׁוֹנָם תִּהֲלַךְ בָּאָרֶץ

**Sefaria (tévedhet):** She’ôl, but Gr reads שָׁ֫חוּ (שׁוח), Bae 3 יֵחַתּוּ (נחת); שַׁתּוּ בַשָּׁמַיִם פִּיהֶם 73:9 (‖ וּלְשׁוֹנָם תִּהֲלַךְ בָּאָרֶץ

## T032686c86b4c (H3384 יָרָה)

> **Az előző szakasz vége:** …√ √ ירה: I. = throw, compare modern Arabic warra; II. Hiph`il = moisten, compare רוה; III. Hiph`il = teach, compare ראה, Arabic […]; but evidence for this division hardly sufficient) —

> **Szakasz:** Perfect יר׳ Exod 15:4 3t.; 1 singular יָרִיתִי Gen 31:51; Josh 18:6; Imperfect1plural suffix וַנִּירָם Num 21:30 (SS after וְנִינָם ᵐ5, see Ges^§ 76 (2) e); Imperative יְרֵה 2Kin 13:17; Infinitive absolute יָרֹה Exod 19:13 construct לִיר(וֺ)ת Psa 11:2; 64:5; Participle יֹרֶה Prov 26:18; plural יוֺרִים 1Chr 10:3; ⟦HELY⟧ 35:23; —

> **A következő szakasz eleje:** 1 throw, cast, with accusative: cast lots Josh 18:6 (E); army into (בְּ) the sea Exod 15:4 (song).…

- A: `יֹרִים2Chr`
- B: `יֹרִים 2Chr`

**Versek (TAHOT):**

- 2Krón 35:23: וַיֹּרוּ הַיֹּרִים לַמֶּלֶךְ יֹאשִׁיָּהוּ וַיֹּאמֶר הַמֶּלֶךְ לַעֲבָדָיו הַעֲבִירוּנִי כִּי הָחֳלֵיתִי מְאֹד
- 1Krón 10:3: וַתִּכְבַּד הַמִּלְחָמָה עַל שָׁאוּל וַיִּמְצָאֻהוּ הַמּוֹרִים בַּקָּשֶׁת וַיָּחֶל מִן הַיּוֹרִים
- Péld 26:18: כְּמִתְלַהְלֵהַּ הַיֹּרֶה זִקִּים חִצִּים וָמָוֶת
- Zsolt 64:5: לִירוֹת בַּמִּסְתָּרִים תָּם פִּתְאֹם יֹרֻהוּ וְלֹא יִירָאוּ
- Zsolt 11:2: כִּי הִנֵּה הָרְשָׁעִים יִדְרְכוּ ןקֶשֶׁת כּוֹנְנוּ חִצָּם עַל יֶתֶר לִירוֹת בְּמוֹ אֹפֶל לְיִשְׁרֵי לֵב
- 2Móz 19:13: לֹא תִגַּע בּוֹ יָד כִּי סָקוֹל יִסָּקֵל אוֹ יָרֹה יִיָּרֶה אִם בְּהֵמָה אִם אִישׁ לֹא יִחְיֶה בִּמְשֹׁךְ הַיֹּבֵל הֵמָּה יַעֲלוּ בָהָר

**Sefaria (tévedhet):** 17:25, 28, 32, 33, 34, 41 Is 50:10 Je 26:19 Ho 10:3 Jon 1:9 Mal 3:16(×2) ψ 15:4; 22:24; 25:12; 34:10; 112

## Tea0f1b870a33 (H8266 שָׁקַר)

> **Az előző szakasz vége:** …[שָׁקַר] verb denominative do or deal falsely; —

> **Szakasz:** Imperfect2masculine singular; תִּשְׁקֹר Gen 21:23 thou wilt not do falsely to me ⟦HELY⟧

> **A következő szakasz eleje:** Pi`el Perfect1plural שִׁקַּ֫רְ נוּ Psa 44:18; Imperfect3masculine singular יְשַׁקֵּר 1Sam 15:29; 3masculine plural יְשַׁקֵּ֑רוּ Isa 63:8, etc; — deal falsely 1Sam 15:29; Isa 63:8, with ב person Lev 19:11…

- A: `(לִי).`
- B: `(׳לִ).`

**Versek (TAHOT):**

- 1Móz 21:23: וְעַתָּה הִשָּׁבְעָ הלִּי בֵאלֹהִים הֵנָּה אִם תִּשְׁקֹר לִי וּלְנִינִי וּלְנֶכְדִּי כַּחֶסֶד אֲשֶׁר עָשִׂיתִי עִמְּךָ תַּעֲשֶׂה עִמָּדִי וְעִם הָאָרֶץ אֲשֶׁר גַּרְתָּה בָּהּ

**Sefaria (tévedhet):** Qal Impf. 2 ms. תִּשְׁקֹר Gn 21:23 thou wilt not do falsely to me (לִי). Pi. Pf. 1 pl. שִׁקַּ֫רְנוּ ψ 44:18; Impf. 3 ms. יְשַׁקֵּר 1

## Td4f9cfd80ff8 (H7139 קָרַח)

> **Az előző szakasz vége:** …Perfect3plural consecutive קָרְחָה אֵלַיִח וְהִקְרִיחוּ Ezek 27:31 and they shall make a baldness (compare

> **Szakasz:** ⟦HELY⟧ for thee.

> **A következő szakasz eleje:** Hoph`al Participle כָּל־ראִשׁ מֻקְרָח Ezek 29:18 every head made bald (by carrying load).…

- A: `Qal)`
- B: `Qal>)`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** וְהִקְרִיחוּ אֵלַיִךְ קָרְחָה Ez 27:31 and they shall make a baldness (cf. Qal) for thee. Hoph. Pt. כָּל־רֹאשׁ מֻקְרָח Ez 29:18 every head made bald (by carrying load

## T9de57a4d7a78 (H8354 שָׁתָה)

> **Az előző szakasz vége:** …I. שָׁתָה verb drink (Late Hebrew id.; Assyrian šatû, Ethiopic ሰትየ Old Aramaic שתה, Aramaic אִשְׁתִּי שְׁתָא,, [], ; Sabean שתי DHM^ZMG xxxvii (1883), 403 Hom^Chr 124); —

> **Szakasz:** Perfect3masculine singular שׁ׳ Exod 34:28 +, 1 singular שָׁתִ֫יתִי 1Sam 1:15 +, etc.; Imperfect3masculine singular יִשְׁתֶּה Gen 44:5 +, וַיִּשְׁתֶּה 1Kin 19:8, usually וַיֵּשְׁתְּ Gen 9:21+; jussive וְיֵשְׁתְּ 1Kin 13:18; 3feminine singular וַתֵּשְׁתְּ Num 20:11; 2masculine singular with apocope תֵּשְׁתְּ Judg 13:14 +, וַתֵּשְׁתְּ 1Kin 13:22; 1singular וָאֵשְׁתְּ Gen 24:46; 3masculine plural יִשְׁתָּי֑וּן Psa 78:44, etc.; Imperative masculine singular שְׁתֵה Gen 24:14 +, etc.; Infinitive absolute שָׁתֹה Isa 21:5; Jer 49:12 (in 1Sam 1:9 after preposition, anomalous, Ges^§ 113e, omitted by ᵐ5 Th We Dr and modern), שָׁתוֺ Jer 25:28 +, שָׁתוֺת Isa 22:13 (Ges^§ 75n); construct שְׁתוֺ Prov 31:4, שְׁתוֺת Jer 35:8, 14, ⟦HELY⟧ Gen 24:19 +, suffix שְׁתוֺתוֺ 1Kin 13:33, לִשְׁתּוֺתָהּ Isa 51:22 etc.; Participle active שֹׁתֶה 29:8 +, feminine שֹׁתָה Job 6:4, etc.; —

> **A következő szakasz eleje:** 1. a. of man: drink, water, wine, etc., Exod 34:28 (JE), compare 15:24 (J), 1Sam 30:12; Amos 2:8; 4:8; 5:11; Isa 5:22; 62:8-9, Prov 31:4; Judg 13:4, 7, 14 + often (2 t. J E; 6 t. D); by measure (short…

- A: `לִשְׁתֹּת`
- B: `לִשְׁתּתֹ`

**Versek (TAHOT):**

- 1Móz 24:19: וַתְּכַל לְהַשְׁקֹתוֹ וַתֹּאמֶר גַּם לִגְמַלֶּיךָ אֶשְׁאָב עַד אִם כִּלּוּ לִשְׁתֹּת
- Jer 35:8: וַנִּשְׁמַע בְּקוֹל יְהוֹנָדָב בֶּן רֵכָב אָבִינוּ לְכֹל אֲשֶׁר צִוָּנוּ לְבִלְתִּי שְׁתוֹת יַיִן כָּל יָמֵינוּ אֲנַחְנוּ נָשֵׁינוּ בָּנֵינוּ וּבְנֹתֵינוּ
- Péld 31:4: אַל לַמְלָכִים לְמוֹאֵל אַל לַמְלָכִים שְׁתוֹ יָיִן וּלְרוֹזְנִים אֵי שֵׁכָר
- 1Kir 13:33: אַחַר הַדָּבָר הַזֶּה לֹא שָׁב יָרָבְעָם מִדַּרְכּוֹ הָרָעָה וַיָּשָׁב וַיַּעַשׂ מִקְצוֹת הָעָם כֹּהֲנֵי בָמוֹת הֶחָפֵץ יְמַלֵּא אֶת יָדוֹ וִיהִי כֹּהֲנֵי בָמוֹת
- Ézs 51:22: כֹּה אָמַר אֲדֹנַיִךְ יְהוָה וֵאלֹהַיִךְ יָרִיב עַמּוֹ הִנֵּה לָקַחְתִּי מִיָּדֵךְ אֶת כּוֹס הַתַּרְעֵלָה אֶת קֻבַּעַת כּוֹס חֲמָתִי לֹא תוֹסִיפִי לִשְׁתּוֹתָהּ עוֹד
- Ézs 22:13: וְהִנֵּה שָׂשׂוֹן וְשִׂמְחָה הָרֹג בָּקָר וְשָׁחֹט צֹאן אָכֹל בָּשָׂר וְשָׁתוֹת יָיִן אָכוֹל וְשָׁתוֹ כִּי מָחָר נָמוּת

**Sefaria (tévedhet):** 22:13 (Ges§ 75 n); cstr. שְׁתוֹ †Pr 31:4, שְׁתוֹת Je 35:8, 14, לִשְׁתֹּת Gn 24:19 +, sf. שְׁתוֹתוֹ 1 K 13:33, לִשְׁתּוֹתָהּ Is 51:22 etc

## T7c87eea7d7a0 (H0834 אֲשֶׁר)

> **Az előző szakasz vége:** …h 27:8; מֵאֲשֶׁר Judg 16:30; 2Sam 18:18 than those whom; Lev 27:24 לַאֲשֶׁר קָנָהוּ מֵאִתּוֺ to him from whom he bought it, Num 5:7; Isa 24:2 כַּאֲשֶׁר נשֶׁא בוֺ like him against whom there is a creditor.

> **Szakasz:** instances of אֲשֶׁר followed by a pronominal affix, or by מִשָּׁם שָֽׁמָּה, שָׁם,, are so common that the examples cited above will be sufficient. Very rarely there occurs the anomalous construction עִם אֲשֶׁר Gen 31:32 for אֲשֶׁר עִמּוֺ (see 44:9), בַּאֲשֶׁר Isa 47:12 for לַאֲשֶׁר בָּהֶם, אֲשֶׁר for אֲשֶׁרלָ֗֗֗הֶם Ezek 23:40: Psa 119:49 see under ⟦HELY⟧ It is followed by the pronoun in the nominative, in the following cases: — (a) immediately, mostly before an adjective or participle, Gen 9:3 all moving things אֲשֶׁר הוּא־חַי which are living, Lev 11:26; Num 9:13; 14:8, 27; 35:31; Deut 20:20; 1Sam 10:19 (see Dr) 2Kin 25:19 (|| Jer 52:25 היה) 27:9; Ezek 43:19; Hag 1:9; Ruth 4:15; Neh 2:18; Eccl 7:26; before a verb 2Kin 22:13 (omitted 2Chr 34:21). (b) in a negative sentence, at the end: Gen 7:2; 17:12; Num 17:5; Deut 17:15 אֲשֶׁר לֹא אָחִיךָ הוּא who is not thy brother, 20:15; Judg 19:12; 1Kin 8:41 || 9:20 ||. N.B. Psa 16:3 אֲשֶׁר בָּאָרֶץ הֵ֑מָּה is an unparalleled expression for 'who are in the land'; read אֲשֶׁר בָּאָ֑רֶץ הֵמָּה אַדִּירֵי וג׳ 'the saints that are in the land, they (המה) are the nobles, in whom,' etc.

> **A következő szakasz eleje:** 3 sometimes (though rarely) the defining adjunct is a pronoun of 1 or 2 person as well as of 3 person. In such cases it is strictly to be rendered I who . . ., thou who, etc.; Hosea 14:4 אֲשֶׁר־בְּךָ י…

- A: `אשׁר על.`
- B: `על אשׁר.`

**Versek (TAHOT):**

- Zsolt 119:49: זְכֹר דָּבָר לְעַבְדֶּךָ עַל אֲשֶׁר יִחַלְתָּנִי
- Ez 23:40: וְאַף כִּי תִשְׁלַחְנָה לַאֲנָשִׁים בָּאִים מִמֶּרְחָק אֲשֶׁר מַלְאָךְ שָׁלוּחַ אֲלֵיהֶם וְהִנֵּה בָאוּ לַאֲשֶׁר רָחַצְתְּ כָּחַלְתְּ עֵינַיִךְ וְעָדִית עֶדִי
- Ézs 47:12: עִמְדִי נָא בַחֲבָרַיִךְ וּבְרֹב כְּשָׁפַיִךְ בַּאֲשֶׁר יָגַעַתְּ מִנְּעוּרָיִךְ אוּלַי תּוּכְלִי הוֹעִיל אוּלַי תַּעֲרוֹצִי
- 1Móz 44:9: אֲשֶׁר יִמָּצֵא אִתּוֹ מֵעֲבָדֶיךָ וָמֵת וְגַם אֲנַחְנוּ נִהְיֶה לַאדֹנִי לַעֲבָדִים

**Sefaria (tévedhet):** 12 for אֲשֶׁר בָּהֶם, לַאֲשֶׁר for אֲשֶׁר … לָהֶם Ez 23:40: ψ 119:49 see under על אשׁר. It is followed by the pron. in the nomin., in the foll. cases:—(a

## Td29a27617d43 (H4125 מוֹאָבִי)

> **Az előző szakasz vége:** …H4125. Moabi

> **Szakasz:** or Moabiyyah מוֺאֲבִיָּה מ֥וֺאָבִי, adjective, of a people Moabitish; — מ׳ Deut 23:4 2t., מֹאָבִי Ezra 9:1; plural מֹאָבִים Deut 2:11; ׳מוֺאָב 2:29; feminine singular מוֺאֲבִיָּה Ruth 1:22 4t.; ׳מֹאֲב 4:10; ⟦HELY⟧ 24:26; feminine plural מוֺאֲבִיּוֺת 1Kin 11:1; Neh 13:23; מֹאֲב׳ Ruth 1:4: — masculine = a Moabite Deut 23:4; Neh 13:1; הַמ׳ = the Moabite 1Chr 11:46; collective = the Moabites Ezra 9:1, so plural Deut 2:11, 29; feminine plural as adjective נָשִׁים מ׳ Ruth 1:4; as substantive, 1Kin 11:1; Neh 13:23; feminine singular as adjective 2Chr 24:26; especially רוּת הַמ׳ Ruth 1:22; 2:2, 21; 4:5, 10; מ׳ as noun feminine singular 2:6.

> **A következő szakasz eleje:** מוֺאל see מול.…

- A: `מוֺאָבִית 2Chr`
- B: `מוֺאָבִית2Chr`

**Versek (TAHOT):**

- 2Krón 24:26: וְאֵלֶּה הַמִּתְקַשְּׁרִים עָלָיו זָבָד בֶּן שִׁמְעָת הָעַמּוֹנִית וִיהוֹזָבָד בֶּן שִׁמְרִית הַמּוֹאָבִית
- Ruth 4:10: וְגַם אֶת רוּת הַמֹּאֲבִיָּה אֵשֶׁת מַחְלוֹן קָנִיתִי לִי לְאִשָּׁה לְהָקִים שֵׁם הַמֵּת עַל נַחֲלָתוֹ וְלֹא יִכָּרֵת שֵׁם הַמֵּת מֵעִם אֶחָיו וּמִשַּׁעַר מְקוֹמוֹ עֵדִים אַתֶּם הַיּוֹם
- Ruth 1:22: וַתָּשָׁב נָעֳמִי וְרוּת הַמּוֹאֲבִיָּה כַלָּתָהּ עִמָּהּ הַשָּׁבָה מִשְּׂדֵי מוֹאָב וְהֵמָּה בָּאוּ בֵּית לֶחֶם בִּתְחִלַּת קְצִיר שְׂעֹרִים
- 1Kir 11:1: וְהַמֶּלֶךְ שְׁלֹמֹה אָהַב נָשִׁים נָכְרִיּוֹת רַבּוֹת וְאֶת בַּת פַּרְעֹה מוֹאֲבִיּוֹת עַמֳּנִיּוֹת אֲדֹמִיֹּת צֵדְנִיֹּת חִתִּיֹּת
- Neh 13:23: גַּם בַּיָּמִים הָהֵם רָאִיתִי אֶת הַיְּהוּדִים הֹשִׁיבוּ נָשִׁים אַשְׁדֳּדִיּוֹת עַמֳּנִיּוֹת מוֹאֲבִיּוֹת
- 5Móz 2:29: כַּאֲשֶׁר עָשׂוּ לִי בְּנֵי עֵשָׂו הַיֹּשְׁבִים בְּשֵׂעִיר וְהַמּוֹאָבִים הַיֹּשְׁבִים בְּעָר עַד אֲשֶׁר אֶעֱבֹר אֶת הַיַּרְדֵּן אֶל הָאָרֶץ אֲשֶׁר יְהוָה אֱלֹהֵינוּ נֹתֵן לָנוּ

**Sefaria (tévedhet):** מוֹאָב׳ Dt 2:29; fs. מוֹאֲבִיָּה Ru 1:22 + 4 times; מֹאֲב׳ Ru 4:10; מוֹאָבִית 2 Ch 24:26; fpl. מוֹאֲבִיוֹת 1 K 11:1 Ne 13:23; מֹאֲב׳ Ru

## Tdadde3223e67 (H6203 עֹ֫רֶף)

> **Az előző szakasz vége:** …עֹ֫רֶף noun masculine^Deut 31:27 back of neck, neck; — ע׳ absolute Josh 7:12 +; construct Gen 49:8 +; suffix עָרְפִּי Job 16:12, עָרְפְּךָ Deut 31:27, etc.; —

> **Szakasz:** back of neck of fleeing foe יָֽדְךָ בְּע׳ ⟦HELY⟧ Gen 49:8 (poem in J), compare וְאָחַז בְּעָרְפִּי Job 16:12 (figurative); Exod 23:27 (E), Psa 18:41 = 2Sam 22:41; turn (הָפַךְ, פָּנָה) one's back before (לִפְנֵי) a foe Josh 7:8, 12 (JE), absolute Jer 48:39; figurative of apostasy ע׳ פָּנָה אֶל 2:27; 32:33 (opposed to פָּנָה פָנִים) absolute וַיִּתְּנּוּ ע׳2Chr 29:6; of י׳s disfavour ע׳ וְלֹא פָנִים אֶרְאֵם Jer 18:17 with the back and not the face will I look at them.

> **A következő szakasz eleje:** 2 figurative in ׳קְשֵׁהעֿ stiff of neck, i.e. obstinate, of Israel Exod 32:8; 33:3, 5; 34:9 (all J E), Deut 9:6, 13; עָרְפְּךָ הַקָּשֶׁה 31:27; with verb הִקְשָׁה ע׳ i.e. be obstinate, intractable 10:16;…

- A: `וגו׳`
- B: `׳וגו`

**Versek (TAHOT):**

- 1Móz 49:8: יְהוּדָה אַתָּה יוֹדוּךָ אַחֶיךָ יָדְךָ בְּעֹרֶף אֹיְבֶיךָ יִשְׁתַּחֲוּוּ לְךָ בְּנֵי אָבִיךָ
- Jób 16:12: שָׁלֵו הָיִיתִי וַיְפַרְפְּרֵנִי וְאָחַז בְּעָרְפִּי וַיְפַצְפְּצֵנִי וַיְקִימֵנִי לוֹ לְמַטָּרָה
- 2Móz 23:27: אֶת אֵימָתִי אֲשַׁלַּח לְפָנֶיךָ וְהַמֹּתִי אֶת כָּל הָעָם אֲשֶׁר תָּבֹא בָּהֶם וְנָתַתִּי אֶת כָּל אֹיְבֶיךָ אֵלֶיךָ עֹרֶף
- Zsolt 18:41: וְאֹיְבַי נָתַתָּה לִּי עֹרֶף וּמְשַׂנְאַי אַצְמִיתֵם
- 2Sám 22:41: וְאֹיְבַי תַּתָּה לִּי עֹרֶף מְשַׂנְאַי וָאַצְמִיתֵם

**Sefaria (tévedhet):** 16:12, עָרְפְּךָ Dt 31:27, etc.;— 1. back of neck of fleeing foe יָֽדְךָ בְּע׳ אֹיְבֶיךָ Gn 49:8 (poem in J), cf. וְאָחַז בְּעָרְפִּי Jb 16:12 (fig.); Ex 23:27

## Te4de77c53a7e (H6186 עָרַךְ)

> **Az előző szakasz vége:** …able (i.e. dishes in order upon it), שֻׁלְחָן Isa 21:5; Prov 9:2 (figurative of wisdom), Ezek 23:41 (of Jerusalem in figure); Psa 23:5; 78:19 (figurative; subject God); in idolatrous worship Isa 65:11.

> **Szakasz:** arrange a battle, i.e. draw up in battle order, מִלְחָמָה Judg 20:22; 1Sam 17:8; 2Sam 10:8> = 1Chr 19:9; 12:37 (van d. H. v.12:36), 2Chr 14:9, עֹרְכֵי מִלְחָמָה 1Chr 12:34; 12:36 (van d. H. v.12:33; v.12:35); עֱרוּךְ מ׳ Joel 2:5; + אֵת with, i.e. against Judg 20:20; Gen 14:8, ⟦HELY⟧ 13:3; + לִקְרַאת 1Sam 17:2; 1Chr 19:17 b; ע׳ לִקְרַאת מַעֲרָכָה 1Sam 17:21; עָרוּךְ כְּאִישׁ לַמִּלְחָמָה Jer 6:23; 50:42; object omitted Judg 20:22-23, + לִקְרַאת 1Sam 4:2; 2Sam 10:9-10, = 1Chr 19:10-11, 2Sam 10:17; + אֶל against Judg 20:30; Jer 50:14; 1Chr 19:17 a, לְ against Jer 50:9>; — Job 6:4 read יַעַכְרוּנִי Di Bu Du.

> **A következő szakasz eleje:** e. arrange weapons of army in order for battle Jer 46:3; 1Chr 12:9 (van d. H. v.12:8).…

- A: `עִם 2Chr`
- B: `עִם2Chr`

**Versek (TAHOT):**

- 2Krón 13:3: וַיֶּאְסֹר אֲבִיָּה אֶת הַמִּלְחָמָה בְּחַיִל גִּבּוֹרֵי מִלְחָמָה אַרְבַּע מֵאוֹת אֶלֶף אִישׁ בָּחוּר וְיָרָבְעָם עָרַךְ עִמּוֹ מִלְחָמָה בִּשְׁמוֹנֶה מֵאוֹת אֶלֶף אִישׁ בָּחוּר גִּבּוֹר חָיִל
- 1Móz 14:8: וַיֵּצֵא מֶלֶךְ סְדֹם וּמֶלֶךְ עֲמֹרָה וּמֶלֶךְ אַדְמָה וּמֶלֶךְ צְבוֹיִם וּמֶלֶךְ בֶּלַע הִוא צֹעַר וַיַּעַרְכוּ אִתָּם מִלְחָמָה בְּעֵמֶק הַשִּׂדִּים
- Bír 20:20: וַיֵּצֵא אִישׁ יִשְׂרָאֵל לַמִּלְחָמָה עִם בִּנְיָמִן וַיַּעַרְכוּ אִתָּם אִישׁ יִשְׂרָאֵל מִלְחָמָה אֶל הַגִּבְעָה
- 1Sám 17:2: וְשָׁאוּל וְאִישׁ יִשְׂרָאֵל נֶאֶסְפוּ וַיַּחֲנוּ בְּעֵמֶק הָאֵלָה וַיַּעַרְכוּ מִלְחָמָה לִקְרַאת פְּלִשְׁתִּים
- 1Krón 19:17: וַיֻּגַּד לְדָוִיד וַיֶּאֱסֹף אֶת כָּל יִשְׂרָאֵל וַיַּעֲבֹר הַיַּרְדֵּן וַיָּבֹא אֲלֵהֶם וַיַּעֲרֹךְ אֲלֵהֶם וַיַּעֲרֹךְ דָּוִיד לִקְרַאת אֲרָם מִלְחָמָה וַיִּלָּחֲמוּ עִמּוֹ
- Jóel 2:5: כְּקוֹל מַרְכָּבוֹת עַל רָאשֵׁי הֶהָרִים יְרַקֵּדוּ ןכְּקוֹל לַהַב אֵשׁ אֹכְלָה קָשׁ כְּעַם עָצוּם עֱרוּךְ מִלְחָמָה

**Sefaria (tévedhet):** עֱרוּךְ מ׳ Jo 2:5; + אֵת with, i.e. against Ju 20:20 Gn 14:8, עִם 2 Ch 13:3; + לִקְרַאת 1 S 17:2; 1 Ch 19:17b; ע׳ מַעֲרָכָה

## Td7f6a7817e89 (H7626 שֵׁ֫בֶט)

> **Az előző szakasz vége:** …3, p. 641:b), especially

> **Szakasz:** of (12) tribes of Israel, Gen 49:16, 28 (poem in J), Deut 33:5 (poem), Exod 24:4 (E), + often [J E 13 t., D 28 t. (מַטֶּה J E D), P 9 t. (compare Gray^Num 4:18; מ׳ 150 t. + in P); Judges 15 t. (never ⟦HELY⟧ Samuel 14 t. (never ׳מ), Kings 13 t,. (מ׳ 2 t.), Chronicles 15 t. (מ׳ 23 t.), Psalms, 7 t. (never ׳מ), prophets 16 t. (מ׳ Hab 3:9, very dubious)]; Judg 20:12; 1Sam 9:21 read שֵׁבֶט (or שִׁבְטִי Ges^§ 90 I, We Sta^§ 343 e Dr, for שִׁבְטֵי), Vrss (GFM^Ju); שִׁבְטֵי־יָהּ Psa 122:4; שִׁבְטֵי נַחֲלָתֶ֑ךָ Isa 63:17.

> **A következő szakasz eleje:** b. singular of people (of Judah, late) Psa 74:2, but Jer 10:16 = 51:19 strike out שׁ׳ ׳נ Gf Gie Du.…

- A: `׳מ),`
- B: `מ׳),`

**Versek (TAHOT):**

- 4Móz 4:18: אַל תַּכְרִיתוּ אֶת שֵׁבֶט מִשְׁפְּחֹת הַקְּהָתִי מִתּוֹךְ הַלְוִיִּם
- 2Móz 24:4: וַיִּכְתֹּב מֹשֶׁה אֵת כָּל דִּבְרֵי יְהוָה וַיַּשְׁכֵּם בַּבֹּקֶר וַיִּבֶן מִזְבֵּחַ תַּחַת הָהָר וּשְׁתֵּים עֶשְׂרֵה מַצֵּבָה לִשְׁנֵים עָשָׂר שִׁבְטֵי יִשְׂרָאֵל

**Sefaria (tévedhet):** 9 times (cf. Gray Nu 4:18; מ׳ 150 times + in P); Ju 15 times (never מ׳) S 14 times (never מ׳), K 13 times (מ׳ 2 times), Chr 15 times

## T4dd5d560d2e5 (H6814 צֹ֫עַן)

> **Az előző szakasz vége:** …בצענים בְּצַעֲנַנִּים,, perhaps proper name, of a location in Naphtali: אֵלוֺן ב׳ Josh 19:33; Judg 4:11. compare צענים. בצץ (? compare Arabic […] be , i.e. one soft, tender, impossible in body, etc.)

> **Szakasz:** צֹ֫עַן proper name, of a location Τανις: Tanis, in Egypt (Egyptian Da±n§(t) Steind^BAS 600, in Assyrian ‚i°inu, Sa°anu Ib^id.598 ff. Dl^Pa 315); it was built 7 years after Hebron according to Num 13:22; Isa 19:11, 13; 30:4; Ezek 30:14; Psa 78:12; 78:43 modern ⟦HELY⟧ in northwest part of Delta; see also Eb^GS 512 ff. Bd^Lower.Eg.3 (1895), 228 Petrie^Tanis{1885}.

- A: `‚ân,`
- B: `Ṣân,`

**Versek (TAHOT):**

- Zsolt 78:43: אֲשֶׁר שָׂם בְּמִצְרַיִם אֹתוֹתָיו וּמוֹפְתָיו בִּשְׂדֵה צֹעַן
- Zsolt 78:12: נֶגֶד אֲבוֹתָם עָשָׂה פֶלֶא בְּאֶרֶץ מִצְרַיִם שְׂדֵה צֹעַן
- Ez 30:14: וַהֲשִׁמֹּתִי אֶת פַּתְרוֹס וְנָתַתִּי אֵשׁ בְּצֹעַן וְעָשִׂיתִי שְׁפָטִים בְּנֹא
- Ézs 30:4: כִּי הָיוּ בְצֹעַן שָׂרָיו וּמַלְאָכָיו חָנֵס יַגִּיעוּ
- Ézs 19:11: אַךְ אֱוִלִים שָׂרֵי צֹעַן חַכְמֵי יֹעֲצֵי פַרְעֹה עֵצָה נִבְעָרָה אֵיךְ תֹּאמְרוּ אֶל פַּרְעֹה בֶּן חֲכָמִים אֲנִי בֶּן מַלְכֵי קֶדֶם
- 4Móz 13:23: וַיַּעֲלוּ בַנֶּגֶב וַיָּבֹא עַד חֶבְרוֹן וְשָׁם אֲחִימַן שֵׁשַׁי וְתַלְמַי יְלִידֵי הָעֲנָק וְחֶבְרוֹן שֶׁבַע שָׁנִים נִבְנְתָה לִפְנֵי צֹעַן מִצְרָיִם

**Sefaria (tévedhet):** 13:22; Is 19:11, 13; 30:4; Ez 30:14 ψ 78:12, 43; mod. Ṣân, in NW. part of Delta; v. also EbGS 512 ff. Bd.Lower Egyptian 3

## Teac9e0758c8e (H5647 עָבַד)

> **Az előző szakasz vége:** …Qal, with בְּ impersonal Deut 21:3 of a calf with which it has not been worked; hard service with which it was worked with captives Isa 14:3.

> **Szakasz:** Perfect3masculine singular הֶעֱבִיד Ezek 29:18; 2masculine singular suffix הֶעֱבַדְתַּ֫נִי Isa 43:24, הֶעֱבַדְתִּיךָ 43:23, וְהַעֲבַדְתִּיךָ Jer 17:4; Imperfect3masculine singular ⟦HELY⟧ 34:33; 3 masculine plural יַעֲבִדוּ Exod 1:13;

> **A következő szakasz eleje:** Infinitive construct הַעֲבִיד2Chr 2:17; Participle plural מַעֲבִדִים Exod 6:5; —…

- A: `וַיַּעֲבֵד 2Chr`
- B: `וַיַּעֲבֵד2Chr`

**Versek (TAHOT):**

- 2Krón 34:33: וַיָּסַר יֹאשִׁיָּהוּ אֶת כָּל הַתּוֹעֵבוֹת מִכָּל הָאֲרָצוֹת אֲשֶׁר לִבְנֵי יִשְׂרָאֵל וַיַּעֲבֵד אֵת כָּל הַנִּמְצָא בְּיִשְׂרָאֵל לַעֲבוֹד אֶת יְהוָה אֱלֹהֵיהֶם כָּל יָמָיו לֹא סָרוּ מֵאַחֲרֵי יְהוָה אֱלֹהֵי אֲבוֹתֵיהֶם
- Jer 17:4: וְשָׁמַטְתָּה וּבְךָ מִנַּחֲלָתְךָ אֲשֶׁר נָתַתִּי לָךְ וְהַעֲבַדְתִּיךָ אֶת אֹיְבֶיךָ בָּאָרֶץ אֲשֶׁר לֹא יָדָעְתָּ כִּי אֵשׁ קְדַחְתֶּם בְּאַפִּי עַד עוֹלָם תּוּקָד
- 2Móz 1:13: וַיַּעֲבִדוּ מִצְרַיִם אֶת בְּנֵי יִשְׂרָאֵל בְּפָרֶךְ
- Ézs 43:23: לֹא הֵבֵיאתָ לִּי שֵׂה עֹלֹתֶיךָ וּזְבָחֶיךָ לֹא כִבַּדְתָּנִי לֹא הֶעֱבַדְתִּיךָ בְּמִנְחָה וְלֹא הוֹגַעְתִּיךָ בִּלְבוֹנָה
- Ézs 43:24: לֹא קָנִיתָ לִּי בַכֶּסֶף קָנֶה וְחֵלֶב זְבָחֶיךָ לֹא הִרְוִיתָנִי אַךְ הֶעֱבַדְתַּנִי בְּחַטֹּאותֶיךָ הוֹגַעְתַּנִי בַּעֲוֹנֹתֶיךָ

**Sefaria (tévedhet):** and enslave (Hiph.) are denom., cf. also NöZMG xi (1886), 741);— Qal Pf. 3 ms. ע׳ Ez 29:18 +; sf. עֲבָדוֹ Mal 3:18 +; 3 mpl. עָֽבְדוּ Dt 7:4; עָבָ֑דוּ

## T7a00bc05251e (H0235 אָזַל)

> **Az előző szakasz vége:** …אֲזַל verb go, go off (Biblical Hebrew: [rare]); —

> **Szakasz:** Perfect3masculine singular א׳ Dan 2:24 + (אֲזַל֑ 2:17; 6:20); 3plural אֲזַ֫לוּ Ezra 4:23; ⟦HELY⟧ plural אֲוַלְנָא 5:8; Imperative masculine singular (אֲֿחֵת) ֵאוֶל 5:15 (for אֱזַל K^§ § 15 e); 38, 1 c)); —

> **A következő szakasz eleje:** 1 go, go off, with ל location Dan 2:17; 6:19; 6:20; Ezra 4:23 (+ עַל person), 5:8; go and say Dan 2:24, go (and) put Ezra 5:15.…

- A: `1`
- B: `I`

**Versek (TAHOT):**

- Ezsd 4:23: אֱדַיִן מִן דִּי פַּרְשֶׁגֶן נִשְׁתְּוָנָ אדִּי אַרְתַּחְשַׁשְׂתְּ מַלְכָּ אקֱרִי קֳדָם רְחוּם וְשִׁמְשַׁי סָפְרָ אוּכְנָוָתְהוֹן אֲזַלוּ בִבְהִילוּ לִירוּשְׁלֶם עַל יְהוּדָיֵ אוּבַטִּלוּ הִמּוֹ בְּאֶדְרָע וְחָיִל
- Ezsd 5:8: יְדִיעַ לֶהֱוֵא לְמַלְכָּ אדִּי אֲזַלְנָא לִיהוּד מְדִינְתָּ אלְבֵית אֱלָהָ ארַבָּ אוְהוּא מִתְבְּנֵא אֶבֶן גְּלָל וְאָע מִתְּשָׂם בְּכֻתְלַיָּ אוַעֲבִידְתָּ אדָךְ אָסְפַּרְנָא מִתְעַבְדָא וּמַצְלַח בְּיֶדְהֹם
- Dán 6:19: בֵּאדַיִן מַלְכָּ אבִּשְׁפַּרְפָּרָ איְקוּם בְּנָגְהָ אוּבְהִתְבְּהָלָה לְגֻבָּ אדִי אַרְיָוָתָ אאֲזַל
- Dán 2:17: אֱדַיִן דָּנִיֵּאל לְבַיְתֵהּ אֲזַל וְלַחֲנַנְיָה מִישָׁאֵל וַעֲזַרְיָה חַבְרוֹהִי מִלְּתָ אהוֹדַע
- Dán 2:24: כָּלקֳבֵל דְּנָה דָּנִיֵּאל עַל עַל אַרְיוֹךְ דִּי מַנִּי מַלְכָּ אלְהוֹבָדָה לְחַכִּימֵי בָבֶל אֲזַל וְכֵן אֲמַר לֵהּ לְחַכִּימֵי בָבֶל אַל תְּהוֹבֵד הַעֵלְנִי קֳדָם מַלְכָּ אוּפִשְׁרָ אלְמַלְכָּ אאֲחַוֵּא
- Ezsd 5:15: וַאֲמַר לֵהּ אֵל מָאנַיָּ אשֵׂא אֵזֶל אֲחֵת הִמּוֹ בְּהֵיכְלָ אדִּי בִירוּשְׁלֶם וּבֵית אֱלָהָ איִתְבְּנֵא עַל אַתְרֵהּ

**Sefaria (tévedhet):** nincs

## Tc841ac80bc43 (H1961 הָיָה)

> **Az előző szakasz vége:** …הָיָה verb fall out, come to pass, become, be (SI^1; SI^6 היה, ib^3 הית; parallel form of הוה, Arabic […], Aramaic הֲוָא, […]; see הָוָה above) —

> **Szakasz:** Perfect3masculine singular הָיָה Gen 3:1 +; וְהָיָה consecutive 4:14 +; 3 feminine singular הָֽיְתָה 1:2 +; הָיָ֑תָה Isa 14:24 3t.; וְהָֽיְתָה consecutive Gen 9:13 +; ⟦HELY⟧ 9:37 Kt (Qr וְהָֽיְתָה); 2 masculine singular הָיִיתָ Deut 5:15 +; 1 singular הָיִיתִי Gen 31:40; 3 plural הָיוּ 6:4 +; 2 masculine plural ם הֱיִיתֶ Exod 22:20 +; וִהְיִיתֶם consecutive Gen 3:5 +; 1 plural הָיִינוּ Isa 1:9 +; etc.; Imperfect3masculine singular יִהְיֶה Gen 1:29 +; jussive יְהִי1:3 +; יֶהִ֑י Ezek 16:15; וִיהִי Gen 1:6 +; וַיְהִי 1:3 +; וַיֶּ֑הִי Psa 33:9; Ezek 16:19; 3feminine singular תִּהְיֶה Gen 21:30 +; 1 singular אֶהְיֶה Exod 3:12 +; וָאֶהְיֶה2Sam 7:6 9t.; וָאֱהִי Judg 18:4 12t.; 3 masculine plural יִהְיוּ Gen 6:19 +; 3 feminine plural תִּהְיֶינָה Isa 16:2 19t.; תִּהְיֶין֣ Gen 41:36 11t.; וְתִהְיֶנָה Jer 18:21; 48:6; וַתִּהְיֶינָה 2Sam 20:3 6t.; וַתִּהְיֶיןָ Gen 26:35; 1Sam 25:43; וַתִּהְיֶנָה 1Chr 7:15; 2masculine plural תִהְיוּ Gen 34:15 +; תִהְיוּן Exod 22:20; 1plural נִהְיֶה Gen 38:23 +; וַנִּהְיֶה2Sam 11:23; Jer 44:17; וַנְּהִי Num 13:33; Isa 64:5, etc.; Imperative masculine singular הֱיֵה Exod 18:19 +; feminine singular הֲיִי Gen 24:60; masculine plural הֱיוּ Exod 19:15; Num 16:16, וִהְיוּ 1Sam 4:9 6t.; Infinitive absolute הָיוֺ Gen 18:18 3t.; הָיֹה 1Kin 13:32; Ezek 1:3; construct הֱיוֺת Gen 2:18 +, so read probably also for הֱיֵה Ezek 21:15 compare Sm Kö^i. p. 600 f. (Co em. היה־לה to הָהֵל shine, glitter); with prefix בִּהְיוֺת Exod 5:13 +, בִּהְיֹת 19:16 +; לִהְיוֺת Gen 10:8 +, לִהְיֹת Exod 23:1 +; suffix הֱיוֺתִי Jonah 4:2; הֱיוֺתְךָ Judg 18:19 (twice in verse); לִהְיֹתְךָ Deut 26:19, etc.; Participle feminine הוֺיָה Exod 9:3.

> **A következő szakasz eleje:** I. 1. a. Fall out, happen מֶה־הָיָה הַדָּבָר 1Sam 4:16 how has the matter fallen out, (gone, turned out) ? so 2Sam 1:4; מֶה־הָיָה לוֺ Exod 32:1, 23 (both J E) what has happened to him? compare 1Sam 10…

- A: `והית2Kin`
- B: `והית 2Kin`

**Versek (TAHOT):**

- 2Kir 9:37: וְהָיְתָה נִבְלַת אִיזֶבֶל כְּדֹמֶן עַל פְּנֵי הַשָּׂדֶה בְּחֵלֶק יִזְרְעֶאל אֲשֶׁר לֹא יֹאמְרוּ זֹאת אִיזָבֶל
- 1Móz 9:13: אֶת קַשְׁתִּי נָתַתִּי בֶּעָנָן וְהָיְתָה לְאוֹת בְּרִית בֵּינִי וּבֵין הָאָרֶץ
- Ézs 14:24: נִשְׁבַּע יְהוָה צְבָאוֹת לֵאמֹר אִם לֹא כַּאֲשֶׁר דִּמִּיתִי כֵּן הָיָתָה וְכַאֲשֶׁר יָעַצְתִּי הִיא תָקוּם
- 5Móz 5:15: וְזָכַרְתָּ כִּי עֶבֶד הָיִיתָ בְּאֶרֶץ מִצְרַיִם וַיֹּצִאֲךָ יְהוָה אֱלֹהֶיךָ מִשָּׁם בְּיָד חֲזָקָה וּבִזְרֹעַ נְטוּיָה עַל כֵּן צִוְּךָ יְהוָה אֱלֹהֶיךָ לַעֲשׂוֹת אֶת יוֹם הַשַׁבָּת
- 1Móz 1:2: וְהָאָרֶץ הָיְתָה תֹהוּ וָבֹהוּ וְחֹשֶׁךְ עַל פְּנֵי תְהוֹם וְרוּחַ אֱלֹהִים מְרַחֶפֶת עַל פְּנֵי הַמָּיִם
- 1Móz 31:40: הָיִיתִי בַיּוֹם אֲכָלַנִי חֹרֶב וְקֶרַח בַּלָּיְלָה וַתִּדַּד שְׁנָתִי מֵעֵינָי

**Sefaria (tévedhet):** fs. הָֽיְתָה Gn 1:2 +; הָיָתָ֑ה Is 14:24 + 3 times; וְהָֽיְתָה consec. Gn 9:13 +; והית 2 K 9:37 Kt (Qr וְהָיְתָה); 2 ms. הָיִיתָ Dt 5:15 +; 1 s

## T2d6c62e503d7 (H5085 נִדְנֵ֑ה)

> **Az előző szakasz vége:** …preposition on account of (so Galilean Aramaic, D^§ 47, 3), read perhaps in Dan 7:15: see נִדְגֵה.

> **Szakasz:** נִדְנֵ֑ה (Masora Baer) noun [masculine] sheath (לְדָן נְדָן, ᵑ7; see Biblical Hebrew (late) נָדָן, Persian loan-word); — ׳בְּ֗֗֗נ Dan 7:15 my spirit in (its) sheath, i.e. my body; < נִדְנָה emphatic, or suffix נִדְנַהּ (K^§ 54, 3. β)); or (Nö^GGA. 1884, 1022 Bev) נְדָנַהּ; but expression at best strange; read probably ⟦HELY⟧ on account of this (בְּגִין as ᵑ7^J; D^§ 47. 3 (2nd ed. 47. 10)), M^72* compare Buhl Dr.

- A: `דְּנָה בְּגִין`
- B: `בְּגִין דְּנָה`

**Versek (TAHOT):**

- Dán 7:15: אֶתְכְּרִיַּת רוּחִי אֲנָה דָנִיֵּאל בְּגוֹא נִדְנֶה וְחֶזְוֵי רֵאשִׁי יְבַהֲלֻנַּנִי

**Sefaria (tévedhet):** nincs

## T946378e90236 (H9005 ל)

> **Az előző szakasz vége:** …לְ

> **Szakasz:** preposition to, for, in regard to (Moabite, Phoenician ל, Aramaic לְ, Arabic […] Ethiopic […] Assyrian la in lapân = לִפְנֵי, Dl^HWB 530), before tone-syllables usually לָ (Kö^ii. 276 f.); with suffix לִי; לְכָה לְךָ, Gen 27:37; 2Sam 18:22; Isa 3:6, לָ֑ךְ; feminine ⟦HELY⟧ 2Kin 4:2; Song 2:13 Kt (probably North Palestinian dialect : compare Syriac […]); לוֺ (15 t., according to Masoretes, written incorrectly לֹא: see לֹא note); לָהּ; לָהֿ Num 32:42; Zech 5:11; Ruth 2:14; לָ֫נוּ; לָכֶ֫נָה לָכֶם Ezek 13:18 (לָכֶן does not occur); לָהֶם, in poetry לָ֫מוֺ (55 t., including a few cases where, according to many, it stands for לוֺ: compare Ges^§ 103. 2a, n. Di^Isa 44:15. 53, 8), [also לָהֵ֫מָּה Jer 14:16]; לָהֶן [ לָהֵן (q. v.) Ruth 1:13 (twice in verse), לָהֵ֫נָּה5t., see הֵמָּה].

> **A következő szakasz eleje:** Preposition denoting direction (not properly motion, as אֶל) towards, or reference to; and hence used in many varied applications, in some of which the idea of direction predominates, in others that o…

- A: `לֵכִי לָךְ,`
- B: `לָךְ, לֵכִי`

**Versek (TAHOT):**

- 2Kir 4:2: וַיֹּאמֶר אֵלֶיהָ אֱלִישָׁע מָה אֶעֱשֶׂה לָּךְ הַגִּידִי לִי מַה יֶּשׁ לָךְ בַּבָּיִת וַתֹּאמֶר אֵין לְשִׁפְחָתְךָ כֹל בַּבַּיִת כִּי אִם אָסוּךְ שָׁמֶן
- Én 2:13: הַתְּאֵנָה חָנְטָה פַגֶּיהָ וְהַגְּפָנִים סְמָדַר נָתְנוּ רֵיחַ קוּמִי לָךְ רַעְיָתִי יָפָתִי וּלְכִי לָךְ
- Ézs 3:7: כִּי יִתְפֹּשׂ אִישׁ בְּאָחִיו בֵּית אָבִיו שִׂמְלָה לְכָה קָצִין תִּהְיֶה לָּנוּ וְהַמַּכְשֵׁלָה הַזֹּאת תַּחַת יָדֶךָ
- 2Sám 18:22: וַיֹּסֶף עוֹד אֲחִימַעַץ בֶּן צָדוֹק וַיֹּאמֶר אֶל יוֹאָב וִיהִי מָה אָרֻצָה נָּא גַם אָנִי אַחֲרֵי הַכּוּשִׁי וַיֹּאמֶר יוֹאָב לָמָּה זֶּה אַתָּה רָץ בְּנִי וּלְכָה אֵין בְּשׂוֹרָה מֹצֵאת
- 1Móz 27:37: וַיַּעַן יִצְחָק וַיֹּאמֶר לְעֵשָׂו הֵן גְּבִיר שַׂמְתִּיו לָךְ וְאֶת כָּל אֶחָיו נָתַתִּי לוֹ לַעֲבָדִים וְדָגָן וְתִירֹשׁ סְמַכְתִּיו וּלְכָה אֵפוֹא מָה אֶעֱשֶׂה בְּנִי

**Sefaria (tévedhet):** nincs

## T81be36fcd79b (H8210 שָׁפַךְ)

> **Az előző szakasz vége:** …figurative:

> **Szakasz:** י׳ subject, pour out anger, etc.: עֲלֵיהֶם אֶשׁ׳ כַּמַּיִם עֶבְרָתִי Hosea 5:10; שׁ׳ חֲמָתִי עַל Ezek 14:19 8t. Ezekiel; Jer 10:25; Isa 42:25; Psa 79:6 (אֶל and עַל); accusative ח׳ omitted Jer 6:11; with ב of location Lam 2:4; ⟦HELY⟧ Ezek 20:33-34, accusative חֲרוֺן אַפּוֺ Lam 4:11; accusative זַעַם (עַל person) Ezekiel 21:36 3t.; accusative בּוּז contempt, עַל person, Job 12:21 = Psa 107:40; pour their own wickedness עֲלֵיהֶם Jer 14:16 (i.e. requite it); pour out רוּחִי עַל Ezek 39:29, compare Zech 12:10; Joel 3:1; 3:2.

> **A következő szakasz eleje:** b. hum. subject pour out one's heart, etc., לִבֵח כַּמַּיִם Lam 2:19, לְפָנָיו לְבַבְכֶם Psa 62:9 (i.e. before י׳), אֶת־נַפְשִׁי לִפְנֵי י׳ 1Sam 1:15, עָלַי (reflexive; see עַל 1d) Psa 42:5; אֶת־שִׂיחו…

- A: `ח׳ שְׁפוּכָה`
- B: `׳ח שְׁפוּכָה`

**Versek (TAHOT):**

- Ez 20:33: חַי אָנִי נְאֻם אֲדֹנָי יְהוִה אִם לֹא בְּיָד חֲזָקָה וּבִזְרוֹעַ נְטוּיָה וּבְחֵמָה שְׁפוּכָה אֶמְלוֹךְ עֲלֵיכֶם
- Sir 2:4: דָּרַךְ קַשְׁתּוֹ כְּאוֹיֵב נִצָּב יְמִינוֹ כְּצָר וַיַּהֲרֹג כֹּל מַחֲמַדֵּי עָיִן בְּאֹהֶל בַּת צִיּוֹן שָׁפַךְ כָּאֵשׁ חֲמָתוֹ
- Jer 6:11: וְאֵת חֲמַת יְהוָה מָלֵאתִי נִלְאֵיתִי הָכִיל שְׁפֹךְ עַל עוֹלָל בַּחוּץ וְעַל סוֹד בַּחוּרִים יַחְדָּו כִּי גַם אִישׁ עִם אִשָּׁה יִלָּכֵדוּ זָקֵן עִם מְלֵא יָמִים
- Sir 4:11: כִּלָּה יְהוָה אֶת חֲמָתוֹ שָׁפַךְ חֲרוֹן אַפּוֹ וַיַּצֶּת אֵשׁ בְּצִיּוֹן וַתֹּאכַל יְסוֹדֹתֶיהָ
- Zsolt 79:6: שְׁפֹךְ חֲמָתְךָ אֶל הַגּוֹיִם אֲשֶׁר לֹא יְדָעוּךָ וְעַל מַמְלָכוֹת אֲשֶׁר בְּשִׁמְךָ לֹא קָרָאוּ
- Ez 21:31: וְשָׁפַכְתִּי עָלַיִךְ זַעְמִי בְּאֵשׁ עֶבְרָתִי אָפִיחַ עָלָיִךְ וּנְתַתִּיךְ בְּיַד אֲנָשִׁים בֹּעֲרִים חָרָשֵׁי מַשְׁחִית

**Sefaria (tévedhet):** 6 (אֶל et עַל); acc. ח׳ om. Je 6:11; c. ב loc. La 2:4; ח׳ שְׁפוּכָה Ez 20:33, 34; acc. חֲרוֹן אַפּוֹ La 4:11; acc. זַעַם (עַל pers

## T3a776e63b6a1 (H4682 מַצָּה)

> **Az előző szakasz vége:** …[מְצֻקָה] see מצוּקָה below I. צוק

> **Szakasz:** [מֻצֶ֫קֶת] see ⟦HELY⟧ below יצק. מֵצַר see I. צרר.

> **A következő szakasz eleje:** מצר (√ of following)…

- A: `מוּצ׳`
- B: `׳מוּצ`

**Versek (TAHOT):**

- 1Móz 19:3: וַיִּפְצַר בָּם מְאֹד וַיָּסֻרוּ אֵלָיו וַיָּבֹאוּ אֶל בֵּיתוֹ וַיַּעַשׂ לָהֶם מִשְׁתֶּה וּמַצּוֹת אָפָה וַיֹּאכֵלוּ
- 2Móz 12:8: וְאָכְלוּ אֶת הַבָּשָׂר בַּלַּיְלָה הַזֶּה צְלִי אֵשׁ וּמַצּוֹת עַל מְרֹרִים יֹאכְלֻהוּ
- 2Móz 12:15: שִׁבְעַת יָמִים מַצּוֹת תֹּאכֵלוּ אַךְ בַּיּוֹם הָרִאשׁוֹן תַּשְׁבִּיתוּ שְּׂאֹר מִבָּתֵּיכֶם כִּי כָּל אֹכֵל חָמֵץ וְנִכְרְתָה הַנֶּפֶשׁ הַהִוא מִיִּשְׂרָאֵל מִיּוֹם הָרִאשֹׁן עַד יוֹם הַשְּׁבִעִי
- 2Móz 12:17: וּשְׁמַרְתֶּם אֶת הַמַּצּוֹת כִּי בְּעֶצֶם הַיּוֹם הַזֶּה הוֹצֵאתִי אֶת צִבְאוֹתֵיכֶם מֵאֶרֶץ מִצְרָיִם וּשְׁמַרְתֶּם אֶת הַיּוֹם הַזֶּה לְדֹרֹתֵיכֶם חֻקַּת עוֹלָם
- 2Móz 12:18: בָּרִאשֹׁן בְּאַרְבָּעָה עָשָׂר יוֹם לַחֹדֶשׁ בָּעֶרֶב תֹּאכְלוּ מַצֹּת עַד יוֹם הָאֶחָד וְעֶשְׂרִים לַחֹדֶשׁ בָּעָרֶב
- 2Móz 12:20: כָּל מַחְמֶצֶת לֹא תֹאכֵלוּ בְּכֹל מוֹשְׁבֹתֵיכֶם תֹּאכְלוּ מַצּוֹת

**Sefaria (tévedhet):** nincs

## T3dcf2351fa69 (H0679 אַצִּיל)

> **Az előző szakasz vége:** …H679. atstsil

> **Szakasz:** [אַצִּיל noun [feminine] joining, joint (compare elbow) — plural construct אַצִּילֵי יד[י] Ezek 13:18 (on יד compare Sm Co); — joint of hand, i.e. elbow 13:18; אַצִּילוֺת יָדֶיךָ Jer 38:12 arm-joints. — ⟦HELY⟧ Ezek 41:8 obscure; perhaps א׳ is here a technical architectural term to the joining (compare Sm Ke).

- A: `אִַצּילָה׃`
- B: `אַצִּילָה׃`

**Versek (TAHOT):**

- Ez 41:8: וְרָאִיתִי לַבַּיִת גֹּבַהּ סָבִיב סָבִיב מוּסְדוֹת הַצְּלָעוֹת מְלוֹ הַקָּנֶה שֵׁשׁ אַמּוֹת אַצִּילָה
- Jer 38:12: וַיֹּאמֶר עֶבֶד מֶלֶךְ הַכּוּשִׁי אֶל יִרְמְיָהוּ שִׂים נָא בְּלוֹאֵי הַסְּחָבוֹת וְהַמְּלָחִים תַּחַת אַצִּלוֹת יָדֶיךָ מִתַּחַת לַחֲבָלִים וַיַּעַשׂ יִרְמְיָהוּ כֵּן
- Ez 13:18: וְאָמַרְתָּ כֹּה אָמַר אֲדֹנָי יְהוִה הוֹי לִמְתַפְּרוֹת כְּסָתוֹת עַל כָּל אַצִּילֵי יָדַי וְעֹשׂוֹת הַמִּסְפָּחוֹת עַל רֹאשׁ כָּל קוֹמָה לְצוֹדֵד נְפָשׁוֹת הַנְּפָשׁוֹת תְּצוֹדֵדְנָה לְעַמִּי וּנְפָשׁוֹת לָכֶנָה תְחַיֶּינָה

**Sefaria (tévedhet):** joint of hand, i.e. elbow Ez 13:18; אַצִּילוֹת יָדֶיךָ Je 38:12 arm-joints.—אַצִֽילָה ׃ Ez 41:8 is obscure; perhaps א׳ is here a technical architectural term to the joining

## Ta74a3f7e5b77 (H6885 צֹרְפִי)

> **Az előző szakasz vége:** …H6885. tsorephi

> **Szakasz:** צֹרְפִי noun [masculine] collective goldsmiths; — only ⟦HELY⟧ Neh 3:31 i.e. belonging to the goldsmiths, a member of their guild.

- A: `׳בֶּן־הַצּ`
- B: `בֶּן־הַצּ׳`

**Versek (TAHOT):**

- Neh 3:31: אַחֲרָיו הֶחֱזִיק מַלְכִּיָּה בֶּן הַצֹּרְפִי עַד בֵּית הַנְּתִינִים וְהָרֹכְלִים נֶגֶד שַׁעַר הַמִּפְקָד וְעַד עֲלִיַּת הַפִּנָּה

**Sefaria (tévedhet):** nincs

## T59cdd530e844 (H0137 אֲדֹנִי־בֶ֫זֶק)

> **Az előző szakasz vége:** …H137. Adoni

> **Szakasz:** -bezeq אֲדֹנִי־בֶ֫זֶק proper name, masculine (or title) king of Canaanite city Bezek Judg 1:7; without Maqqeph 1:5; 1:6. **Read probably ⟦HELY⟧ see GFM^1:5.

- A: `א׳־צֶ֫דֶק,`
- B: `קּצֶ֫דֶק׳א,`

**Versek (TAHOT):**

- Bír 1:5: וַיִּמְצְאוּ אֶת אֲדֹנִי בֶזֶק בְּבֶזֶק וַיִּלָּחֲמוּ בּוֹ וַיַּכּוּ אֶת הַכְּנַעֲנִי וְאֶת הַפְּרִזִּי
- Bír 1:6: וַיָּנָס אֲדֹנִי בֶזֶק וַיִּרְדְּפוּ אַחֲרָיו וַיֹּאחֲזוּ אֹתוֹ וַיְקַצְּצוּ אֶת בְּהֹנוֹת יָדָיו וְרַגְלָיו
- Bír 1:7: וַיֹּאמֶר אֲדֹנִי בֶזֶק שִׁבְעִים מְלָכִים בְּהֹנוֹת יְדֵיהֶם וְרַגְלֵיהֶם מְקֻצָּצִים הָיוּ מְלַקְּטִים תַּחַת שֻׁלְחָנִי כַּאֲשֶׁר עָשִׂיתִי כֵּן שִׁלַּם לִי אֱלֹהִים וַיְבִיאֻהוּ יְרוּשָׁלִַם וַיָּמָת שָׁם

**Sefaria (tévedhet):** nincs

## Td35f9dd8b2e4 (H7911 שָׁכַח)

> **Az előző szakasz vége:** …H7911. shakach

> **Szakasz:** שָׁכַח verb forget (Late Hebrew id.; Ecclus 45:26c and (Pi`el) Ecclesiasticus 11:25 (twice in verse); Aramaic ⟦HELY⟧ is find); —

> **A következő szakasz eleje:** Qal Perfect3masculine singular שׁ׳ Psa 9:13 +, suffix שְׁכֵחָ֑נִי Isa 49:14; 2feminine singular שָׁכַחְתְּ Jer 13:25; 1plural suffix שְׁכַחֲנוּךָ Psa 44:18, etc.; Imperfect יִשְׁכַּח Deut 4:31 +, etc.; Imp…

- A: `שְׁכַךְ`
- B: `שְׁכַח`

**Versek (TAHOT):**

- 1Móz 27:45: עַד שׁוּב אַף אָחִיךָ מִמְּךָ וְשָׁכַח אֵת אֲשֶׁר עָשִׂיתָ לּוֹ וְשָׁלַחְתִּי וּלְקַחְתִּיךָ מִשָּׁם לָמָה אֶשְׁכַּל גַּם שְׁנֵיכֶם יוֹם אֶחָד
- 1Móz 40:23: וְלֹא זָכַר שַׂר הַמַּשְׁקִים אֶת יוֹסֵף וַיִּשְׁכָּחֵהוּ
- 1Móz 41:30: וְקָמוּ שֶׁבַע שְׁנֵי רָעָב אַחֲרֵיהֶן וְנִשְׁכַּח כָּל הַשָּׂבָע בְּאֶרֶץ מִצְרָיִם וְכִלָּה הָרָעָב אֶת הָאָרֶץ
- 5Móz 4:9: רַק הִשָּׁמֶר לְךָ וּשְׁמֹר נַפְשְׁךָ מְאֹד פֶּן תִּשְׁכַּח אֶת הַדְּבָרִים אֲשֶׁר רָאוּ עֵינֶיךָ וּפֶן יָסוּרוּ מִלְּבָבְךָ כֹּל יְמֵי חַיֶּיךָ וְהוֹדַעְתָּם לְבָנֶיךָ וְלִבְנֵי בָנֶיךָ
- 5Móz 4:23: הִשָּׁמְרוּ לָכֶם פֶּן תִּשְׁכְּחוּ אֶת בְּרִית יְהוָה אֱלֹהֵיכֶם אֲשֶׁר כָּרַת עִמָּכֶם וַעֲשִׂיתֶם לָכֶם פֶּסֶל תְּמוּנַת כֹּל אֲשֶׁר צִוְּךָ יְהוָה אֱלֹהֶיךָ
- 5Móz 4:31: כִּי אֵל רַחוּם יְהוָה אֱלֹהֶיךָ לֹא יַרְפְּךָ וְלֹא יַשְׁחִיתֶךָ וְלֹא יִשְׁכַּח אֶת בְּרִית אֲבֹתֶיךָ אֲשֶׁר נִשְׁבַּע לָהֶם

**Sefaria (tévedhet):** id.; Ecclus 45:26c and (Pi.) 11:25(×2); Aramaic שְׁכַח, ܫܟܰܚ is find);— Qal Pf. 3 ms. שׁ׳ ψ 9:13 +, sf. שְׁכֵחָ֑נִי Is 49:14; 2 fs

## T4fe751b9994f (H1121 בֵּן)

> **Az előző szakasz vége:** …noun relative of age:

> **Szakasz:** of men, שָׁנָה מֵאוֺת בֶּן־הֲמֵשׁ נֹחַ וַיְהִי Gen 5:32; compare 7:6 71t. P; 50:26; Josh 14:7. 14:10; 24:29 (all E); Num 32:11 (J), Deut 31:2; also Judg 2:8; 1Sam 4:15; 2Sam 4:4; 19:33; 19:36; 1Chr 2:21; 23:3, 24, 27; 27:3; 2Chr 24:15; 25:5; 31:16-17, Ezra 3:8; Isa 65:20 (twice in verse); Jer 52:1; 41t. Samuel Kings Chronicles, of kings of accession; note especially (included in above) the phrase מִבֶּן עֶשְׂרִים שָׁנָה וָמָ֑עְלָה Exod 30:14; 38:26; Num 1:3 21t. Numbers 1-3 + 26:2, 4; 32:11; 1Chr 23:24, 27; 2Chr 25:5; Ezra 3:8; compare Lev 27:7; Num 8:24; 26:62; 1Chr 23:3 & without מעלה Num 8:25; 18:16; also מִבֶּן עשׂרים שׁנה וְעַד בֶּן־שִׁשִּׁים שָׁנָה Lev 27:3 compare 27:5; 27:6; מִבֶּן שׁלשׁים שׁנה ומעלה ועד בן־חמשׁים שׁנה Num 4:3 (twice in verse) + 12 t. Numbers 4; מבּן שׁלושׁ שׁנים ⟦HELY⟧ 31:16 compare 31:17; & לְמִבֶּן עשׂרים שׁנה וּלְמָ֑טָּה 1Chr 27:23.

> **A következő szakasz eleje:** b. of animals, (Hexateuch all P, including H) בֶּן־שָׁנָה Exod 12:5; 29:38; Lev 9:3; 23:18-19, Num 7:17 28t. Numbers 7, 28, 29; also Micah 6:6; בֶּן־שְׁנָתוֺ Lev 12:6; 23:12; Num 6:12, 14 12t. Numbers…

- A: `וּלְמַ֫עְלָה 2Chr`
- B: `וּלְמַ֫עְלָה2Chr`

**Versek (TAHOT):**

- 2Krón 31:16: מִלְּבַד הִתְיַחְשָׂם לִזְכָרִים מִבֶּן שָׁלוֹשׁ שָׁנִים וּלְמַעְלָ הלְכָל הַבָּא לְבֵית יְהוָה לִדְבַר יוֹם בְּיוֹמוֹ לַעֲבוֹדָתָם בְּמִשְׁמְרוֹתָם כְּמַחְלְקוֹתֵיהֶם
- 2Krón 31:17: וְאֵת הִתְיַחֵשׂ הַכֹּהֲנִים לְבֵית אֲבוֹתֵיהֶם וְהַלְוִיִּם מִבֶּן עֶשְׂרִים שָׁנָה וּלְמָעְלָ הבְּמִשְׁמְרוֹתֵיהֶם בְּמַחְלְקוֹתֵיהֶם
- 4Móz 4:3: מִבֶּן שְׁלֹשִׁים שָׁנָה וָמַעְלָ הוְעַד בֶּן חֲמִשִּׁים שָׁנָה כָּל בָּא לַצָּבָא לַעֲשׂוֹת מְלָאכָה בְּאֹהֶל מוֹעֵד
- 1Krón 27:23: וְלֹא נָשָׂא דָוִיד מִסְפָּרָם לְמִבֶּן עֶשְׂרִים שָׁנָה וּלְמָטָּה כִּי אָמַר יְהוָה לְהַרְבּוֹת אֶת יִשְׂרָאֵל כְּכוֹכְבֵי הַשָּׁמָיִם
- 3Móz 27:6: וְאִם מִבֶּן חֹדֶשׁ וְעַד בֶּן חָמֵשׁ שָׁנִים וְהָיָה עֶרְכְּךָ הַזָּכָר חֲמִשָּׁה שְׁקָלִים כָּסֶף וְלַנְּקֵבָה עֶרְכְּךָ שְׁלֹשֶׁת שְׁקָלִים כָּסֶף
- 3Móz 27:5: וְאִם מִבֶּן חָמֵשׁ שָׁנִים וְעַד בֶּן עֶשְׂרִים שָׁנָה וְהָיָה עֶרְכְּךָ הַזָּכָר עֶשְׂרִים שְׁקָלִים וְלַנְּקֵבָה עֲשֶׂרֶת שְׁקָלִים

**Sefaria (tévedhet):** ומעלה ועד בן־חמשׁים שׁנה Nu 4:3(×2) + 12 times Nu 4; מבן שׁלושׁ שׁנים וּלְמַ֫עְלָה 2 Ch 31:16 cf. v 17; & לְמִבֶּן עשׂרים שׁנה וּלְמָ֑טָה 1 Ch 27:23. b

## T5cf877b649e3 (H6939 קִדְרוֹן)

> **Az előző szakasz vége:** …lace for refuse 15:13 2Chr 15:16; 2Kin 23:6 (twice in verse); 23:12; 2Chr 29:16; 30:14; Jer 31:40; so שַׁדְמוֺת ק׳ 2Kin 23:4; Κεδρων; compare Rob^Phys. Geogr, 87ff. Buhl^Geogr. 93 Bd^Pal. 3 (1898), 94.

> **Szakasz:** קדשׁ (√ of following; possibly original idea of separation, withdrawal (Baud^Studien, ii Nö^LOB Mar. 22, 1879, 361 RS^Semitic i. 140; 2nd ed. 150); Late Hebrew = Biblical Hebrew; Phoenician קדש holy, מקדש sanctuary; Assyrian ‡adâšu II. I, cleanse (Meissn^Suppl. 84), also ‡adištu, hierodule consecrated to Ištar (compare AJerem^Izdubar 59f.); Arabic […] proper name, of a mountain (Nö^l.c. RS^Proph. ⟦HELY⟧ N. 9); in Arabic otherwise under influence of Hebrew, so Ethiopic; compare קדשׁ ᵑ7 in derived species and derivatives, Syriac […] consecrate, etc.; Palmyrene קדש id.; Aramaic קְדָשָׁא, (ear- or nose-) ring, (originally holy thing, Nö^l.c.); — on whole subject see Baud Nö RS (references above), also HPS^Presb. Rev. 1881, 588ff.; different from חרם see GFM^Ju. p. 36).

- A: `v,`
- B: `see,`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** nincs

## T1684a33f4318 (H5162 נָחַם)

> **Az előző szakasz vége:** …Perfect נֻחָ֑מָה Isa 54:11; Imperfect תְּנֻחָ֑מוּ 66:13; be comforted, consoled.

> **Szakasz:** Hithpa. Perfect 1 singular וְהִנֶּחָ֑מְתּי (for ׳הִתְנ; but strike out Co) Ezek 5:13; Imperfect יִתְנֶחָ֑ם Deut 32:36 2t.; 1 singular ⟦HELY⟧ Psa 119:52; Infinitive הִתְנַחֵם Gen 37:35; Participle מִתְנַחֵם 27:42 —

> **A következő szakasz eleje:** 1 be sorry, have compassion עַל־עֲבָדָיו upon his servants Deut 32:36 = Psa 135:14.…

- A: `אֶתְנֶחָ֑ם`
- B: `אֶתְנֶח֑ם`

**Versek (TAHOT):**

- Zsolt 119:52: זָכַרְתִּי מִשְׁפָּטֶיךָ מֵעוֹלָם יְהוָה וָאֶתְנֶחָם
- 5Móz 32:36: כִּי יָדִין יְהוָה עַמּוֹ וְעַל עֲבָדָיו יִתְנֶחָם כִּי יִרְאֶה כִּי אָזְלַת יָד וְאֶפֶס עָצוּר וְעָזוּב
- 1Móz 37:35: וַיָּקֻמוּ כָל בָּנָיו וְכָל בְּנֹתָיו לְנַחֲמוֹ וַיְמָאֵן לְהִתְנַחֵם וַיֹּאמֶר כִּי אֵרֵד אֶל בְּנִי אָבֵל שְׁאֹלָ הוַיֵּבְךְּ אֹתוֹ אָבִיו
- Ez 5:13: וְכָלָה אַפִּי וַהֲנִחוֹתִי חֲמָתִי בָּם וְהִנֶּחָמְתִּי וְיָדְעוּ כִּי אֲנִי יְהוָה דִּבַּרְתִּי בְּקִנְאָתִי בְּכַלּוֹתִי חֲמָתִי בָּם
- 1Móz 27:42: וַיֻּגַּד לְרִבְקָה אֶת דִּבְרֵי עֵשָׂו בְּנָהּ הַגָּדֹל וַתִּשְׁלַח וַתִּקְרָא לְיַעֲקֹב בְּנָהּ הַקָּטָן וַתֹּאמֶר אֵלָיו הִנֵּה עֵשָׂו אָחִיךָ מִתְנַחֵם לְךָ לְהָרְגֶךָ

**Sefaria (tévedhet):** nincs

## T8bbbd777921c (H4628 מַעֲרָב)

> **Az előző szakasz vége:** …e) Dan 8:5; with ה locative מַעֲרָ֑בָה 1Chr 26:30 westward, followed by לְ = to the west of2Chr 32:30; 33:14, מִמּ׳ לַגִּבְעָה Judg 20:33 according to ᵐ5 (not B) ᵑ9 Be GFM and others (see [ מַעֲרֶה]).

> **Szakasz:** VI. ערב (√ of following; compare Arabic […] be black, crow (raven, rook, etc.); Assyrian ârivu, êribu; Aramaic […], ⟦HELY⟧ all crow, raven).

- A: `עוּרְבָּא,`
- B: `עוְּרְבָּא,`

**Versek (TAHOT):**

- 1Krón 7:28: וַאֲחֻזָּתָם וּמֹשְׁבוֹתָם בֵּית אֵל וּבְנֹתֶיהָ וְלַמִּזְרָח נַעֲרָן וְלַמַּעֲרָב גֶּזֶר וּבְנֹתֶיהָ וּשְׁכֶם וּבְנֹתֶיהָ עַד עַיָּה וּבְנֹתֶיהָ
- 1Krón 26:16: לְשֻׁפִּים וּלְחֹסָה לַמַּעֲרָב עִם שַׁעַר שַׁלֶּכֶת בַּמְסִלָּה הָעוֹלָה מִשְׁמָר לְעֻמַּת מִשְׁמָר
- 1Krón 26:18: לַפַּרְבָּר לַמַּעֲרָב אַרְבָּעָה לַמְסִלָּה שְׁנַיִם לַפַּרְבָּר
- 1Krón 26:30: לַחֶבְרוֹנִי חֲשַׁבְיָהוּ וְאֶחָיו בְּנֵי חַיִל אֶלֶף וּשְׁבַע מֵאוֹת עַל פְּקֻדַּת יִשְׂרָאֵל מֵעֵבֶר לַיַּרְדֵּן מַעְרָבָ הלְכֹל מְלֶאכֶת יְהוָה וְלַעֲבֹדַת הַמֶּלֶךְ
- 2Krón 32:30: וְהוּא יְחִזְקִיָּהוּ סָתַם אֶת מוֹצָא מֵימֵי גִיחוֹן הָעֶלְיוֹן וַיַּישְּׁרֵם לְמַטָּה מַּעְרָבָ הלְעִיר דָּוִיד וַיַּצְלַח יְחִזְקִיָּהוּ בְּכָל מַעֲשֵׂהוּ
- 2Krón 33:14: וְאַחֲרֵי כֵן בָּנָה חוֹמָה חִיצוֹנָה לְעִיר דָּוִיד מַעְרָבָ הלְגִיחוֹן בַּנַּחַל וְלָבוֹא בְשַׁעַר הַדָּגִים וְסָבַב לָעֹפֶל וַיַּגְבִּיהֶהָ מְאֹד וַיָּשֶׂם שָׂרֵי חַיִל בְּכָל הֶעָרִים הַבְּצֻרוֹת בִּיהוּדָה

**Sefaria (tévedhet):** nincs

## T6b386b222b1f (H2396 חִזְקִיָּהוּ)

> **Az előző szakasz vége:** …engthened, י׳ strengtheneth; = Assyrian –aza‡i(i)au, Schr^COT on 2Kin 18:1ff., Jäger^BAS i, 469; compare proper name יחזק on seal Gann^JAs 1883 Feb. — Mar., 134 No. 7; — on formative see Lag^BN 134) —

> **Szakasz:** ᵐ5 Εξεκιας, son of Ahaz, King of Judah, seldom חִזְקִיָּה 2Kin 18:1, 10, 14 (twice in verse); 18:15-16, (twice in verse), also אַנְשֵׁי ח׳ Prov 25:1 ; elsewhere in 2Kings (except 20:10) חִזְקִיָּהוּ: 2Kin 16:20; 18:9 34t., 2 Kings 18-21 || Isa 36:1 31t., Isaiah 36-39; also Jer 26:18-19, 1Chr 3:13; 2Chr 29:18, 27; 30:24; 32:15; in Chronicles ⟦HELY⟧ יְחִזְקִיָּהוּ 1Chr 4:41; 2Chr 28:27 35t. 2 Chron 29-33; also 2Kin 20:10; Jer 15:4, and in title Isa 1:1; יִחִזְקִיָה Hosea 1:1; Micah 1:1 (if י in these three be not text error for וְ).

> **A következő szakasz eleje:** 2 חִזְקִיָּה great-great-grandfather of prophet Zephaniah Zeph 1:1, ᵐ5 τοῦ Εξεκιου, perhaps =…

- A: `use.`
- B: `usually`

**Versek (TAHOT):**

- 2Krón 32:15: וְעַתָּה אַל יַשִּׁיא אֶתְכֶם חִזְקִיָּהוּ וְאַל יַסִּית אֶתְכֶם כָּזֹאת וְאַל תַּאֲמִינוּ לוֹ כִּי לֹא יוּכַל כָּל אֱלוֹהַ כָּל גּוֹי וּמַמְלָכָה לְהַצִּיל עַמּוֹ מִיָּדִי וּמִיַּד אֲבוֹתָי אַף כִּי אֱלֹהֵיכֶם לֹא יַצִּילוּ אֶתְכֶם מִיָּדִי
- 1Krón 4:41: וַיָּבֹאוּ אֵלֶּה הַכְּתוּבִים בְּשֵׁמוֹת בִּימֵי יְחִזְקִיָּהוּ מֶלֶךְ יְהוּדָה וַיַּכּוּ אֶת אָהֳלֵיהֶם וְאֶת הַמְּעוּנִים אֲשֶׁר נִמְצְאוּ שָׁמָּ הוַיַּחֲרִימֻם עַד הַיּוֹם הַזֶּה וַיֵּשְׁבוּ תַּחְתֵּיהֶם כִּי מִרְעֶה לְצֹאנָם שָׁם
- 2Krón 30:24: כִּי חִזְקִיָּהוּ מֶלֶךְ יְהוּדָה הֵרִים לַקָּהָל אֶלֶף פָּרִים וְשִׁבְעַת אֲלָפִים צֹאן וְהַשָּׂרִים הֵרִימוּ לַקָּהָל פָּרִים אֶלֶף וְצֹאן עֲשֶׂרֶת אֲלָפִים וַיִּתְקַדְּשׁוּ כֹהֲנִים לָרֹב
- 2Krón 28:27: וַיִּשְׁכַּב אָחָז עִם אֲבֹתָיו וַיִּקְבְּרֻהוּ בָעִיר בִּירוּשָׁלִַם כִּי לֹא הֱבִיאֻהוּ לְקִבְרֵי מַלְכֵי יִשְׂרָאֵל וַיִּמְלֹךְ יְחִזְקִיָּהוּ בְנוֹ תַּחְתָּיו
- 2Krón 29:18: וַיָּבוֹאוּ פְנִימָה אֶל חִזְקִיָּהוּ הַמֶּלֶךְ וַיֹּאמְרוּ טִהַרְנוּ אֶת כָּל בֵּית יְהוָה אֶת מִזְבַּח הָעוֹלָה וְאֶת כָּל כֵּלָיו וְאֶת שֻׁלְחַן הַמַּעֲרֶכֶת וְאֶת כָּל כֵּלָיו
- 1Krón 3:13: אָחָז בְּנוֹ חִזְקִיָּהוּ בְנוֹ מְנַשֶּׁה בְנוֹ

**Sefaria (tévedhet):** Ch 3:13 2 Ch 29:18, 27; 30:24; 32:15; in Ch usually יְחִזְקִיָּהוּ 1 Ch 4:41 2 Ch 28:27 + 35 times 2 Ch 29–33; also

## T14dd83dc22ba (H1058 בָּכָה)

> **Az előző szakasz vége:** … i. 145; of loud weeping נָשָׂא הַקּוֺל וַיִּב׳ Gen 21:16; 27:38; 29:11; Judg 2:4; 21:2; 1Sam 11:4; 24:17; 2Sam 3:32; 13:36; Job 2:12; Ruth 1:9, 14, compare בּ׳ בְּאָזְנֵי י׳ Num 11:18, also Job 30:31.

> **Szakasz:** with accusative of ⟦HELY⟧ meaning with verb בְּכִי Judg 21:2; 2Sam 13:36; 2Kin 20:3 = Isa 38:3, compare בִּבְכִי 16:9, מִבְּכִי Jer 48:32, & בּ׳ בֶּכֶה חַרְבֶּה Ezra 10:1; followed by קוֺל גָּדוֺל 2Sam 15:23, compare בּ׳ בקול גדול Ezra 3:12; weep bitterly מַר יִב׳ Isa 33:7; also with infinitive absolute weep intensely, grievously 1Sam 1:10; Jer 22:10; Lam 1:2, compare Isa 30:19 & Micah 1:10 (but on text see above)

> **A következő szakasz eleje:** 3 followed by עַל weep upon, i.e. embrace and weep, עַל־צואריו Gen 45:14; 46:29; compare 45:15; 50:1; also בּ׳ עַל־פָּנָיו 2Kin 13:14; see further Gen 33:4; 45:14 & וַיִּבְכּוּ אִישׁ אֶת־רֵעֵהוּ 1Sam 2…

- A: `congnate`
- B: `cognate`

**Versek (TAHOT):**

- Bír 21:2: וַיָּבֹא הָעָם בֵּית אֵל וַיֵּשְׁבוּ שָׁם עַד הָעֶרֶב לִפְנֵי הָאֱלֹהִים וַיִּשְׂאוּ קוֹלָם וַיִּבְכּוּ בְּכִי גָדוֹל
- 2Sám 13:36: וַיְהִי כְּכַלֹּתוֹ לְדַבֵּר וְהִנֵּה בְנֵי הַמֶּלֶךְ בָּאוּ וַיִּשְׂאוּ קוֹלָם וַיִּבְכּוּ וְגַם הַמֶּלֶךְ וְכָל עֲבָדָיו בָּכוּ בְּכִי גָּדוֹל מְאֹד
- 2Kir 20:3: אָנָּה יְהוָה זְכָר נָא אֵת אֲשֶׁר הִתְהַלַּכְתִּי לְפָנֶיךָ בֶּאֱמֶת וּבְלֵבָב שָׁלֵם וְהַטּוֹב בְּעֵינֶיךָ עָשִׂיתִי וַיֵּבְךְּ חִזְקִיָּהוּ בְּכִי גָדוֹל
- Ézs 38:3: וַיֹּאמַר אָנָּה יְהוָה זְכָר נָא אֵת אֲשֶׁר הִתְהַלַּכְתִּי לְפָנֶיךָ בֶּאֱמֶת וּבְלֵב שָׁלֵם וְהַטּוֹב בְּעֵינֶיךָ עָשִׂיתִי וַיֵּבְךְּ חִזְקִיָּהוּ בְּכִי גָדוֹל
- Ézs 16:9: עַל כֵּן אֶבְכֶּה בִּבְכִי יַעְזֵר גֶּפֶן שִׂבְמָה אֲרַיָּוֶךְ דִּמְעָתִי חֶשְׁבּוֹן וְאֶלְעָלֵה כִּי עַל קֵיצֵךְ וְעַל קְצִירֵךְ הֵידָד נָפָל
- Jer 48:32: מִבְּכִי יַעְזֵר אֶבְכֶּה לָּךְ הַגֶּפֶן שִׂבְמָה נְטִישֹׁתַיִךְ עָבְרוּ יָם עַד יָם יַעְזֵר נָגָעוּ עַל קֵיצֵךְ וְעַל בְּצִירֵךְ שֹׁדֵד נָפָל

**Sefaria (tévedhet):** nincs

## T9756b1539294 (H3374 יִרְאָה)

> **Az előző szakasz vége:** …a terror = object of terror, || גֹּבַהּ Ezek 1:18 (strike out Co).

> **Szakasz:** fear of God, reverence, piety יִרְאַת אֱלֹהִים Gen 20:11 (E), 2Sam 23:3; Neh 5:15; יר׳ שַׁדַּי Job 6:14; יר׳ אֱלֹהֵינוּ Neh 5:9; יר׳ ⟦HELY⟧ 19:9; Isa 11:3; 33:6; Psa 34:12; Prov 10:27; 14:26-27, 15:16; 19:23; 22:4; 23:17; || the knowledge (of God) 1:29; 2:5; Isa 11:2; is the beginning of wisdom Psa 111:10; Prov 9:10, and knowledge 1:7; the instruction of wisdom 15:33, is to hate evil 8:13, and it involves departing from evil 16:6; י׳ אֲדֹנָי is wisdom Job 28:28; יִרְאָה is defined by context 15:4; with suffixes these are usually object, fear of him Exod 20:20 (E), of thee Psa 5:8; 90:11; 119:38; Isa 63:17, of me Jer 32:40, but subject, thy fear (i.e. thy religion) Job 4:6; 22:4.

> **A következő szakasz eleje:** 4 יִרְאַת יהוֺה Psa 19:10 the fear of י׳ = the law as revered.…

- A: `יהוה 2Chr`
- B: `יהוה2Chr`

**Versek (TAHOT):**

- 2Krón 19:9: וַיְצַו עֲלֵיהֶם לֵאמֹר כֹּה תַעֲשׂוּ ןבְּיִרְאַת יְהוָה בֶּאֱמוּנָה וּבְלֵבָב שָׁלֵם
- Neh 5:9: וָאוֹמַר לֹא טוֹב הַדָּבָר אֲשֶׁר אַתֶּם עֹשִׂים הֲלוֹא בְּיִרְאַת אֱלֹהֵינוּ תֵּלֵכוּ מֵחֶרְפַּת הַגּוֹיִם אוֹיְבֵינוּ
- Ézs 11:3: וַהֲרִיחוֹ בְּיִרְאַת יְהוָה וְלֹא לְמַרְאֵה עֵינָיו יִשְׁפּוֹט וְלֹא לְמִשְׁמַע אָזְנָיו יוֹכִיחַ
- Ézs 33:6: וְהָיָה אֱמוּנַת עִתֶּיךָ חֹסֶן יְשׁוּעֹת חָכְמַת וָדָעַת יִרְאַת יְהוָה הִיא אוֹצָרוֹ
- Zsolt 34:12: לְכוּ בָנִים שִׁמְעוּ לִי יִרְאַת יְהוָה אֲלַמֶּדְכֶם
- Jób 6:14: לַמָּס מֵרֵעֵהוּ חָסֶד וְיִרְאַת שַׁדַּי יַעֲזוֹב

**Sefaria (tévedhet):** 23:3 Ne 5:15; יר׳ שַׁדַּי Jb 6:14; יר׳ אֱלֹהֵינוּ Ne 5:9; יר׳ יהוה 2 Ch 19:9 Is 11:3; 33:6 ψ 34:12 Pr 10:27

## Tea692148209a (H7902 שְׁכָבָה)

> **Az előző szakasz vége:** …act of lying, as accusative of congnate meaning with verb with שׁכב

> **Szakasz:** 3: שִׁכְבַת־זָ֑רַע Lev 15:18 a man lies with her a lying of seed (in copulation), compare 19:20; Num 5:13; then ( = semen), תֵּצֵא שִׁכְבַת־זָ֑רַע Lev 15:16, 32; 22:4 (+ מִמֶּנּוּ), ⟦HELY⟧ alone 15:17.

> **A következő szakasz eleje:** 2 layer of dew, שִׁכְבַת הַטָּ֑ל Exod 16:13-14, (P).…

- A: `שׁ׳ ז׳`
- B: `שׁ׳ ׳ז`

**Versek (TAHOT):**

- 3Móz 15:17: וְכָל בֶּגֶד וְכָל עוֹר אֲשֶׁר יִהְיֶה עָלָיו שִׁכְבַת זָרַע וְכֻבַּס בַּמַּיִם וְטָמֵא עַד הָעָרֶב
- 3Móz 22:4: אִישׁ אִישׁ מִזֶּרַע אַהֲרֹן וְהוּא צָרוּעַ אוֹ זָב בַּקֳּדָשִׁים לֹא יֹאכַל עַד אֲשֶׁר יִטְהָר וְהַנֹּגֵעַ בְּכָל טְמֵא נֶפֶשׁ אוֹ אִישׁ אֲשֶׁר תֵּצֵא מִמֶּנּוּ שִׁכְבַת זָרַע
- 3Móz 15:16: וְאִישׁ כִּי תֵצֵא מִמֶּנּוּ שִׁכְבַת זָרַע וְרָחַץ בַּמַּיִם אֶת כָּל בְּשָׂרוֹ וְטָמֵא עַד הָעָרֶב
- 4Móz 5:13: וְשָׁכַב אִישׁ אֹתָהּ שִׁכְבַת זֶרַע וְנֶעְלַם מֵעֵינֵי אִישָׁהּ וְנִסְתְּרָה וְהִיא נִטְמָאָה וְעֵד אֵין בָּהּ וְהִוא לֹא נִתְפָּשָׂה
- 3Móz 19:20: וְאִישׁ כִּי יִשְׁכַּב אֶת אִשָּׁה שִׁכְבַת זֶרַע וְהִוא שִׁפְחָה נֶחֱרֶפֶת לְאִישׁ וְהָפְדֵּה לֹא נִפְדָּתָה אוֹ חֻפְשָׁה לֹא נִתַּן לָהּ בִּקֹּרֶת תִּהְיֶה לֹא יוּמְתוּ כִּי לֹא חֻפָּשָׁה

**Sefaria (tévedhet):** then (= semen), תֵּצֵא שִׁכְבַת־זָ֑רַע Lv 15:16, 32 (P) 22:4 (H) (+ מִמֶּנּוּ), שׁ׳ ז׳ alone 15:17 (P). 2. layer of dew, שִׁכְבַת הַטָּ֑ל Ex 16:13, 14 (P

## T536586ecd26e (H4446 מְלֶ֫כֶת)

> **Az előző szakasz vége:** …H4446. meleketh

> **Szakasz:** מְלֶ֫כֶת noun feminine queen (form difficult; compare Ol^§ 147 d Kö^ii, 169 n. Gie^Jer 7:18 Ba^NB 165, Anm. 2; ZMG ⟦HELY⟧ 1887, 606); — only construct מ׳ הַשָּׁמַיִם 7:18 4t. Jeremiah = queen of the heavens, a goddess; identification dubious; perhaps= Ištar, Venus, compare Schr^below and others; (> = מְלֶאכֶת (Manuscripts), construct of מְלָאכָה (see לאך), worship of the heavens (Cast^Lex. Syr.), or creative work of the heavens, collective = צְבָא הַשּׁ׳ host of heaven, Sta^below (compare ᵐ5); see Schr^COT 7:18; SBAk 1886, 477 ff., ZA iii. 1888, 353 ff., iv. 1889, 74 ff. Sta^ZAW 1886, 123 ff. 289 ff. Kue^Ges. Abh. 186 ff. We^Skizzen iii. 38 Nö^ZMG xli. 1889, 710 f. RS^Semitic i. 57, 172 (ed. 2, 57, 189) Grünb^ZMG xiii.1888, 45); — only as worshipped by people of Jerusalem לַעֲשׂוֺת כַּוָּנִים לִמְ׳ הַשּׁ׳ 7:18 (|| הַסֵּךְ נְסָכִים לֵאלֹהִים אֲחֵרִים); לְקַטֵּר לִמ׳ הַשּׁ׳ 44:17-18, 19, 25 (all || הַסֵּךְ לָהּ נְסָכִים).

- A: `xii.`
- B: `xli.`

**Versek (TAHOT):**

- Jer 7:18: הַבָּנִים מְלַקְּטִים עֵצִים וְהָאָבוֹת מְבַעֲרִים אֶת הָאֵשׁ וְהַנָּשִׁים לָשׁוֹת בָּצֵק לַעֲשׂוֹת כַּוָּנִים לִמְלֶכֶת הַשָּׁמַיִם וְהַסֵּךְ נְסָכִים לֵאלֹהִים אֲחֵרִים לְמַעַן הַכְעִסֵנִי

**Sefaria (tévedhet):** nincs

## T0a943027ec37 (H5414 נָתַן)

> **Az előző szakasz vége:** …לוּא Jer 37:4 compare 37:15; put, place, absolute Exod 40:8 (P; || שִׂים, compare 26:32); set up, אֶבֶן מַשְׂכִּית בְּ Lev 26:1 (H; || הֵקִים); + לְ person, lay snare for me Psa 119:110 (in figurative).

> **Szakasz:** figurative, in many ⟦HELY⟧ with עַל, put my spirit upon him Isa 42:1, reproach upon one Jer 23:40, blessing on Mt. Gerizim, etc., Deut 11:29, curses on enemies 30:7; impose tax upon Neh 10:33 compare 2Kin 23:33; נָתַן הוֺד עַל put majesty upon one 1Chr 29:25; Dan 11:21; Num 27:20 (P; מֵהוֺד; compare Psa 21:6); so also perhaps 8:2 hast set thy majesty upon (over) the heavens, compare ᵑ7 ᵑ9 ᵑ6 (read נָתַתָּה for תְּנָה, Hup De Pe Bae and others; other views see in Thes Ew Ol Now Che We Du); = above, וּנְתָ֑נְךָ עֶלְיוֺן עַל־כָּל־גּוֺיֵי הָאָרֶץ Deut 28:1; compare 26:19; put (something) over mouth Micah 3:5 (i.e. stop one's mouth, by a gift); = against נ׳ מָצוֺר עַל־ Ezek 4:2 (siege), compare 4:2 b; with וָאֶתְּנָה אֶת־פָּנַי אֶל־ לְבַקֵּשׁ ֗֗֗ אֲדֹנָי אֶלֿ, Dan 9:3; with בְּ, words into mouth Deut 18:18; Jer 1:9, compare 1Kin 22:23; wisdom into heart, or person, 10:24; Exod 31:6; 36:1-2,(all P), compare Psa 4:8; set peace in earth Lev 26:6 (H); (the idea of) perpetuity (עוֺלָם) in heart Eccl 3:11; a purpose, נ׳ וּלהוֺדוֺת בְּלִבּוֺ Exod 35:34 (P); וְנָתַתִּי אֶת־יָדִי בְּמִצְרַיִם 7:4 (P); אַל־תִּתֵּן דָּם נָקִי בְּקֶרֶב עַמְּךָ Deut 21:8; וַיִּתֵּן חִנּוֺ בְּעֵינֵי Gen 39:21 (J), and he put his favour in the eyes of the prison-keeper (made the keeper favourable to him), compare Exod 3:21; 11:3; 12:36 (all E; compare also 1b, 3 b); with בְּ person = against, in phrase set my face against, oppose Ezek 14:8; 15:7; Lev 17:10; 20:6 (both H); with בֵּין, = put, i.e. make a covenant between Gen 17:2 (P), compa…

> **A következő szakasz eleje:** c. set, appoint, with accusative + עַלֿ over, י׳ hath set a king over you 1Sam 12:13 compare Gen 41:41 (E); with עַלֿ on, נ׳ ישֵׁב עַל־כִּסְאִי 1Kin 1:48; with בְּ in = over, 1Chr 12:9; Neh 13:4; with …

- A: `phrases:`
- B: `phrase:`

**Versek (TAHOT):**

- Ézs 42:1: הֵן עַבְדִּי אֶתְמָךְ בּוֹ בְּחִירִי רָצְתָה נַפְשִׁי נָתַתִּי רוּחִי עָלָיו מִשְׁפָּט לַגּוֹיִם יוֹצִיא
- Jer 23:40: וְנָתַתִּי עֲלֵיכֶם חֶרְפַּת עוֹלָם וּכְלִמּוּת עוֹלָם אֲשֶׁר לֹא תִשָּׁכֵחַ
- 5Móz 11:29: וְהָיָה כִּי יְבִיאֲךָ יְהוָה אֱלֹהֶיךָ אֶל הָאָרֶץ אֲשֶׁר אַתָּה בָא שָׁמָּ הלְרִשְׁתָּהּ וְנָתַתָּה אֶת הַבְּרָכָה עַל הַר גְּרִזִים וְאֶת הַקְּלָלָה עַל הַר עֵיבָל

**Sefaria (tévedhet):** הֵקִים); + לְ pers., lay snare for me ψ 119:110 (in fig.). b. fig., in many phr.: c. עַל, put my spirit upon him Is 42:1, reproach upon one Je 23:40

## T3a94e8ea2bb8 (H8264 שָׁקַק)

> **Az előző szakasz vége:** …[שָׁקַק] verb run, run about, rush (apparently akin to √ I. שׁוק, whence שׁוֺק); —

> **Szakasz:** Imperfect3masculine plural בָּעִיר יָשֹׁקּוּ Joel 2:9, of locusts (|| יְרֻצוּן; > Gr proposes יִסְּקוּ from סלק); Participle שֹׁקֵק Isa 33:4, with ב of thing rush at, upon (like locusts); of roving, ranging bear Prov 28:15 (unless we read ⟦HELY⟧ Toy); figurative of נֶפֶשׁ longing for water Isa 29:8 (|| עָיֵף and, v^a, רֵקָה), Psa 107:9 (|| רְעֵבָה).

> **A következő szakasz eleje:** Hithpalpel Imperfect3masculine plural יִשְׁתַּקְשְׁקוּן Nahum 2:5, of chariots, they rush to and fro.…

- A: `שַׁכּוּל,`
- B: `שָׁקוּל,`

**Versek (TAHOT):**

- Péld 28:15: אֲרִי נֹהֵם וְדֹב שׁוֹקֵק מֹשֵׁל רָשָׁע עַל עַם דָּל
- Ézs 29:8: וְהָיָה כַּאֲשֶׁר יַחֲלֹם הָרָעֵב וְהִנֵּה אוֹכֵל וְהֵקִיץ וְרֵיקָה נַפְשׁוֹ וְכַאֲשֶׁר יַחֲלֹם הַצָּמֵא וְהִנֵּה שֹׁתֶה וְהֵקִיץ וְהִנֵּה עָיֵף וְנַפְשׁוֹ שׁוֹקֵקָה כֵּן יִהְיֶה הֲמוֹן כָּל הַגּוֹיִם הַצֹּבְאִים עַל הַר צִיּוֹן
- Zsolt 107:9: כִּי הִשְׂבִּיעַ נֶפֶשׁ שֹׁקֵקָה וְנֶפֶשׁ רְעֵבָה מִלֵּא טוֹב
- Ézs 33:4: וְאֻסַּף שְׁלַלְכֶם אֹסֶף הֶחָסִיל כְּמַשַּׁק גֵּבִים שׁוֹקֵק בּוֹ

**Sefaria (tévedhet):** rush at, upon (like locusts); of roving, ranging bear Pr 28:15 (unless we read שַׁכּוּל); fig. of נֶפֶשׁ longing for water Is 29:8 (‖ עָיֵף and, v a, רֵקָה

## T03205eb8c89a (H3254 יָסַף)

> **Az előző szakasz vége:** …add (=

> **Szakasz:** Qal), followed by accusative+ עַל 2Kin 20:6; Lev 5:16; Leviticus 5:24; 27:31; Num 5:7; Job 34:37 (Elihu), Psa 61:7; Prov 16:23; Ezek 5:16 (see above), Neh 13:18 + Deut 32:23; followed by accusative+ לְ Gen 30:24; Prov 3:2 gn; followed by accusative+ אֶל 1Kin 10:7 (i.e. thou hast more wisdom and prosperity than is reported); followed by accusative + עִם Prov 10:22; compare וְהוֺסַפְתִּ֫י עַל־כָּל־תְּהִלָּֽתְךָ Psa 71:14 (i. e. increase); וְהוֺסַ֫פְתִּי חכמה על כל־אשׁר־היה לְפָנַי Eccl 1:16 (|| הִגְּדַּ֫לְתִּי) (i.e. gain more); compare 2:9 (|| וְגָדַ֫לְתִּי); ה׳ לכם תבואתו Lev 19:25 (i.e. yield more); וגו אֶתיֿהוהמִ֗֗֗כֹּל לְהַכְעִיס לַעֲשׂוֺת ׳אַחְאָב וַיּ֫וֺסֶף 1Kin 16:33 (did more to provoke); add to, increase (followed by על), no object expressed על־חטאתנו׳ה2Chr 28:13; ⟦HELY⟧ Ezra 10:10; עליו אֵין להוס֔יף Eccl 3:14 (opposed to לִגְרֹעַ), compare Deut 4:2; 13:1; 1Kin 12:11, 14; 1Chr 22:14; 2Chr 10:11, 14; Prov 30:6; Psa 115:14; followed by אֶל (no other object expressed) Ezek 23:14; = give in addition וְאֹסִפָה לך 2Sam 12:8; מַה־יֹּסִיף לָךְ) Psa 120:4 (|| מַה־יִּתֵּן לְךָ); especially in phrase ׳(י יוסיף וכה (לי) לך ) אלהים יעשׂה כה 1Sam 3:17 so may God do to thee and more also, 14:44; 20:13; 25:22; 2Sam 3:9 (וכה יוסיף לו), 3:35; 19:14; 1Kin 2:23; 2Kin 6:31; Ruth 1:17; subject heathen gods 1Kin 19:2; 20:10;

> **A következő szakasz eleje:** c. accusative ה׳ אֹמֶץ add strength = grow stronger Job 17:9, compare Prov 1:5; 9:9; Eccl 1:18 (twice in verse), also Isa 1:5; Prov 16:21; also, where subject different from indirect object 10:27 (ירא…

- A: `ה׳ על־אשׁמת ישׂראל`
- B: `ישׂראל עלאֿשׁמת׳ה`

**Versek (TAHOT):**

- Ezsd 10:10: וַיָּקָם עֶזְרָא הַכֹּהֵן וַיֹּאמֶר אֲלֵהֶם אַתֶּם מְעַלְתֶּם וַתֹּשִׁיבוּ נָשִׁים נָכְרִיּוֹת לְהוֹסִיף עַל אַשְׁמַת יִשְׂרָאֵל
- 2Krón 28:13: וַיֹּאמְרוּ לָהֶם לֹא תָבִיאוּ אֶת הַשִּׁבְיָה הֵנָּה כִּי לְאַשְׁמַת יְהוָה עָלֵינוּ אַתֶּם אֹמְרִים לְהֹסִיף עַל חַטֹּאתֵינוּ וְעַל אַשְׁמָתֵינוּ כִּי רַבָּה אַשְׁמָה לָנוּ וַחֲרוֹן אָף עַל יִשְׂרָאֵל
- Préd 3:14: יָדַעְתִּי כִּי כָּל אֲשֶׁר יַעֲשֶׂה הָאֱלֹהִים הוּא יִהְיֶה לְעוֹלָם עָלָיו אֵין לְהוֹסִיף וּמִמֶּנּוּ אֵין לִגְרֹעַ וְהָאֱלֹהִים עָשָׂה שֶׁיִּרְאוּ מִלְּפָנָיו
- 5Móz 4:2: לֹא תֹסִפוּ עַל הַדָּבָר אֲשֶׁר אָנֹכִי מְצַוֶּה אֶתְכֶם וְלֹא תִגְרְעוּ מִמֶּנּוּ לִשְׁמֹר אֶת מִצְוֹת יְהוָה אֱלֹהֵיכֶם אֲשֶׁר אָנֹכִי מְצַוֶּה אֶתְכֶם
- 5Móz 12:32: אֵת כָּל הַדָּבָר אֲשֶׁר אָנֹכִי מְצַוֶּה אֶתְכֶם אֹתוֹ תִשְׁמְרוּ לַעֲשׂוֹת לֹא תֹסֵף עָלָיו וְלֹא תִגְרַע מִמֶּנּוּ
- 1Kir 12:11: וְעַתָּה אָבִי הֶעְמִיס עֲלֵיכֶם עֹל כָּבֵד וַאֲנִי אוֹסִיף עַל עֻלְּכֶם אָבִי יִסַּר אֶתְכֶם בַּשּׁוֹטִים וַאֲנִי אֲיַסֵּר אֶתְכֶם בָּעַקְרַבִּים

**Sefaria (tévedhet):** add to, increase (sq. על) no obj. expr. ה׳ על־חטאתנו 2 Ch 28:13; ה׳ על־אשׁמת ישׂראל Ezr 10:10; עליו אֵין להוס֔יף Ec 3:14 (opp. לִגְרֹעַ), cf. Dt 4

## Td8d1bca3deed (H6738 צֵל)

> **Az előző szakasz vége:** … 14:2; Psa 144:4 (כְּצֵל עוֺבֵר), Eccl 6:12; 8:13; כְּצֵל נָטוּי of an individual Life near its end Psa 102:12, So כְּצֵל כִּנְטוֺתוֺ 109:23; in simile of emaciated members, וִיצֻרַי כַּצֵּל Job 17:7.

> **Szakasz:** ⟦HELY⟧ see צֶל. above

- A: `צְלָלִים, צִלְלֵי, צִלְלוֺ,`
- B: `צִלְלֵי צְלָלִים, צִלְלוֺ,`

**Versek (TAHOT):**

- 1Móz 19:8: הִנֵּה נָא לִי שְׁתֵּי בָנוֹת אֲשֶׁר לֹא יָדְעוּ אִישׁ אוֹצִיאָה נָּא אֶתְהֶן אֲלֵיכֶם וַעֲשׂוּ לָהֶן כַּטּוֹב בְּעֵינֵיכֶם רַק לָאֲנָשִׁים הָאֵל אַל תַּעֲשׂוּ דָבָר כִּי עַל כֵּן בָּאוּ בְּצֵל קֹרָתִי
- 4Móz 14:9: אַךְ בַּיהוָה אַל תִּמְרֹדוּ וְאַתֶּם אַל תִּירְאוּ אֶת עַם הָאָרֶץ כִּי לַחְמֵנוּ הֵם סָר צִלָּם מֵעֲלֵיהֶם וַיהוָה אִתָּנוּ אַל תִּירָאֻם
- Bír 9:15: וַיֹּאמֶר הָאָטָד אֶל הָעֵצִים אִם בֶּאֱמֶת אַתֶּם מֹשְׁחִים אֹתִי לְמֶלֶךְ עֲלֵיכֶם בֹּאוּ חֲסוּ בְצִלִּי וְאִם אַיִן תֵּצֵא אֵשׁ מִן הָאָטָד וְתֹאכַל אֶת אַרְזֵי הַלְּבָנוֹן
- Bír 9:36: וַיַּרְא גַּעַל אֶת הָעָם וַיֹּאמֶר אֶל זְבֻל הִנֵּה עָם יוֹרֵד מֵרָאשֵׁי הֶהָרִים וַיֹּאמֶר אֵלָיו זְבֻל אֵת צֵל הֶהָרִים אַתָּה רֹאֶה כָּאֲנָשִׁים
- 2Kir 20:9: וַיֹּאמֶר יְשַׁעְיָהוּ זֶה לְּךָ הָאוֹת מֵאֵת יְהוָה כִּי יַעֲשֶׂה יְהוָה אֶת הַדָּבָר אֲשֶׁר דִּבֵּר הָלַךְ הַצֵּל עֶשֶׂר מַעֲלוֹת אִם יָשׁוּב עֶשֶׂר מַעֲלוֹת
- 2Kir 20:10: וַיֹּאמֶר יְחִזְקִיָּהוּ נָקֵל לַצֵּל לִנְטוֹת עֶשֶׂר מַעֲלוֹת לֹא כִי יָשׁוּב הַצֵּל אֲחֹרַנִּית עֶשֶׂר מַעֲלוֹת

**Sefaria (tévedhet):** nincs

## T23bdf0d5c8ff (H7096 קָצָה)

> **Az előző szakasz vége:** …Infinitive קְצוֺת עַמִּים Hab 2:10 cutting off many peoples; Vrss קַצּוֺת (√ קצץ); Gr Now conjecture הֲצִיקוֺתָ.

> **Szakasz:** Infinitive construct לִקַצּוֺת בְּ 2Kin 10:32 to cut off in Israel; read probably לִקְצוֺף to be angry with, ᵑ7 Hi Che^Crit. n. Isa 14:6 (in Commentaries) Kmp^Kau Kit Benz, ᵑ9; Gr לָקוּץ; Participle רַגְלַיִם ⟦HELY⟧ Prov 26:6 (figurative).

> **A következő szakasz eleje:** Hiph`il Perfect3plural הִקְצוּ Lev 14:41, accusative dust; Infinitive construct הִקְצוֺת 14:43, accusative house, in both apparently = קָצַע scrape, scrape off (q. v., 14:41 a), and so probably read, …

- A: `מְקַצֶּה`
- B: `מְקַצֶּח`

**Versek (TAHOT):**

- Péld 26:6: מְקַצֶּה רַגְלַיִם חָמָס שֹׁתֶה שֹׁלֵחַ דְּבָרִים בְּיַד כְּסִיל
- Ézs 14:6: מַכֶּה עַמִּים בְּעֶבְרָה מַכַּת בִּלְתִּי סָרָה רֹדֶה בָאַף גּוֹיִם מֻרְדָּף בְּלִי חָשָׂךְ

**Sefaria (tévedhet):** Is 14:6 (in Comm.) Kmp Kau Benz, 𝔙 Gr לָקוּץ; Pt. מְקַצֶּה רַגְלַיִם Pr 26:6 (fig.). Hiph. Pf. 3 pl. הִקְצוּ Lv 14:41, acc. dust; Inf. cstr. הִקְצוֹת v

## T166e90b04e8f (H0834 אֲשֶׁר)

> **Az előző szakasz vége:** …7:40; 21:8 אֲבִיר הָרֹעִים אֲשֶׁר לְשָׁאוּל the mightiest of Saul's herdmen, 24:5 אֶת־כְּנַף־הַמְּעִיל אֲשֶׁרלְֿשָׁאוּל, 2Sam 2:8 Saul's captain of the host, 1Kin 10:28; 15:20; 22:31; Jer 52:17; Ruth 4:3.

> **Szakasz:** with names of places (especially such as do not readily admit the stative construct) Judg 18:28; 19:14 לְבִנְיָמִין אֲשֶׁר הַגִּבְעָה Gibeah (the hill) of Benjamin, 20:4; 1Sam 17:1; 1Kin 15:27; 16:15; 17:9; 19:3; 2Kin 14:11. compare שֶׁל (q. v.) which in Rabb, like the Aramaic ⟦HELY⟧ […], is in habitual use as a mark of the Genitive. — N.B. In Aramaic also דּי, […], without ל, expresses the Genitive relation, as מִלְּתָא דִי־מַלְכָּא, literally the word, that of the king = the word of the king. The few apparent cases of a similar use of אשׁר are, however, too foreign to the General usage of the language to be regarded otherwise than as due to textual error: 1Sam 13:8 read אֲשֶׁר אָמַר (or שָׂם Exod 19:5) שְׁמוּאֵל (ᵐ5 εἶπε); 1Kin 11:25 supply עָשָׂה (ᵐ5 ἣν ἐποίησεν); 2Kin 25:10 supply אֵת with (as || Jer 52:14); 2Chr 34:22 read וַאֲשֶׁר אָמַר הַמֶּלֶךְ (compare ᵐ5) and those whom the king appointed (abbreviated from 2Kin 22:14); compare Ew^§ 292 a, b with note.

> **A következő szakasz eleje:** 8 אֲשֶׁר becomes, like Aramaic דּי, […], a…

- A: `דִּיל־,`
- B: `-דִּיל,`

**Versek (TAHOT):**

- 2Kir 14:11: וְלֹא שָׁמַע אֲמַצְיָהוּ וַיַּעַל יְהוֹאָשׁ מֶלֶךְ יִשְׂרָאֵל וַיִּתְרָאוּ פָנִים הוּא וַאֲמַצְיָהוּ מֶלֶךְ יְהוּדָה בְּבֵית שֶׁמֶשׁ אֲשֶׁר לִיהוּדָה
- 1Kir 19:3: וַיַּרְא וַיָּקָם וַיֵּלֶךְ אֶל נַפְשׁוֹ וַיָּבֹא בְּאֵר שֶׁבַע אֲשֶׁר לִיהוּדָה וַיַּנַּח אֶת נַעֲרוֹ שָׁם
- 1Kir 17:9: קוּם לֵךְ צָרְפַתָ האֲשֶׁר לְצִידוֹן וְיָשַׁבְתָּ שָׁם הִנֵּה צִוִּיתִי שָׁם אִשָּׁה אַלְמָנָה לְכַלְכְּלֶךָ
- 1Kir 16:15: בִּשְׁנַת עֶשְׂרִים וָשֶׁבַע שָׁנָה לְאָסָא מֶלֶךְ יְהוּדָה מָלַךְ זִמְרִי שִׁבְעַת יָמִים בְּתִרְצָה וְהָעָם חֹנִים עַל גִּבְּתוֹן אֲשֶׁר לַפְּלִשְׁתִּים
- 1Kir 15:27: וַיִּקְשֹׁר עָלָיו בַּעְשָׁא בֶן אֲחִיָּה לְבֵית יִשָּׂשכָר וַיַּכֵּהוּ בַעְשָׁא בְּגִבְּתוֹן אֲשֶׁר לַפְּלִשְׁתִּים וְנָדָב וְכָל יִשְׂרָאֵל צָרִים עַל גִּבְּתוֹן
- 1Sám 17:1: וַיַּאַסְפוּ פְלִשְׁתִּים אֶת מַחֲנֵיהֶם לַמִּלְחָמָה וַיֵּאָסְפוּ שֹׂכֹה אֲשֶׁר לִיהוּדָה וַיַּחֲנוּ בֵּין שׂוֹכֹה וּבֵין עֲזֵקָה בְּאֶפֶס דַּמִּים

**Sefaria (tévedhet):** 19:3; 2 K 14:11. Comp. שֶׁל (q.v.) which in Rabb., like the Aramaic דִּיל-, ܕܺܝܠ, is in habitual use as a mark of the genitive.—N.B. In Aramaic

## Tc2c70076f45f (H1961 הָיָה)

> **Az előző szakasz vége:** …e adjective וַיִּהְיוּ שְׁנֵיהֶם עֲרוּמִּים Gen 2:25, וְהַנָּחָשׁ הָיָה עָרוּם 3:1, בִּהְיוֺתָם כֹּאֲבִים 34:25, וַיְהִי יוֺסֵף יְפֵה־תֹאַר 39:6; Deut 23:15; Josh 19:9; Judg 11:1; Job 1:1, 3b 2Chr 7:21.

> **Szakasz:** followed by predicate noun Gen 1:2; 9:18; 25:3; 36:14; 40:13; 1Sam 17:34, 42; 2Sam 8:10; 20:26; 1Kin 10:6; 2Kin 3:4; 5:1 (twice in verse); 1Chr 9:20; 11:20; 18:10; 26:10; 2Chr 13:7; כִּי לֹא־הָיָה מֶלֶךְ יִשְׂרָאֵל18:32 (|| 1Kin 22:33 כִּי־לֹא־מֶלֶךְ ישׂראל הוּא) +; often of age: וַיְהִי אַבְרָם ⟦HELY⟧ שָׁנָה וְתֵשַׁע שָׁנִים Gen 17:1 (P) 2Kin 8:17; 14:2; 15:2, 33; 18:2; 2Chr 21:20; 27:8 +; followed by predicate Infinitive absolute (very anomal.) וְהַמַּיִם הָיוּ הָלוֺךְ וְחָסוֺר Gen 8:5; = amount to, come to, in enumeration of days of life number of people, amounts of money, etc.: 5:4-5, 8, 11, 14; 9:29; 11:32; 23:1 +; Exod 38:24; Num 1:46, etc.

> **A következő szakasz eleje:** c. followed by adverb & adverbial phrase: לֹא־טוֺב הֱיוֺת הָאָדָם לְבַדּוֺ Gen 2:18 (J) it is not good that the man be alone; כַּנָּשִׁים אֹרַה לְשָׂרָה לִהְיוֺת חָדַל 18:11 (J).…

- A: `בֶּן־תִּשְׁעִים`
- B: `בֶּןתִּֿשְׁעִים`

**Versek (TAHOT):**

- 1Móz 17:1: וַיְהִי אַבְרָם בֶּן תִּשְׁעִים שָׁנָה וְתֵשַׁע שָׁנִים וַיֵּרָא יְהוָה אֶל אַבְרָם וַיֹּאמֶר אֵלָיו אֲנִי אֵל שַׁדַּי הִתְהַלֵּךְ לְפָנַי וֶהְיֵה תָמִים
- 2Kir 8:17: בֶּן שְׁלֹשִׁים וּשְׁתַּיִם שָׁנָה הָיָה בְמָלְכוֹ וּשְׁמֹנֶה שָׁנִים מָלַךְ בִּירוּשָׁלִָם
- 2Kir 14:2: בֶּן עֶשְׂרִים וְחָמֵשׁ שָׁנָה הָיָה בְמָלְכוֹ וְעֶשְׂרִים וָתֵשַׁע שָׁנָה מָלַךְ בִּירוּשָׁלִָם וְשֵׁם אִמּוֹ יְהוֹעַדָּן מִן יְרוּשָׁלִָם
- 2Kir 15:2: בֶּן שֵׁשׁ עֶשְׂרֵה שָׁנָה הָיָה בְמָלְכוֹ וַחֲמִשִּׁים וּשְׁתַּיִם שָׁנָה מָלַךְ בִּירוּשָׁלִָם וְשֵׁם אִמּוֹ יְכָלְיָהוּ מִירוּשָׂלִָם
- 1Kir 22:33: וַיְהִי כִּרְאוֹת שָׂרֵי הָרֶכֶב כִּי לֹא מֶלֶךְ יִשְׂרָאֵל הוּא וַיָּשׁוּבוּ מֵאַחֲרָיו
- 2Kir 18:2: בֶּן עֶשְׂרִים וְחָמֵשׁ שָׁנָה הָיָה בְמָלְכוֹ וְעֶשְׂרִים וָתֵשַׁע שָׁנָה מָלַךְ בִּירוּשָׁלִָם וְשֵׁם אִמּוֹ אֲבִי בַּת זְכַרְיָה

**Sefaria (tévedhet):** 18:32 (‖ 1 K 22:33 כִּי־לֹא־מֶלֶךְ ישׂראל הוּא) +; often of age: וַיְהִי אַבְרָם בֶּן־תִּשְׁעִים שָׁנָה וְתֵשַׁע שָׁנִים Gn 17:1 (P) 2 K 8:17; 14:2; 15

## Tde4c81f281d8 (H2530 חָמַד)

> **Az előző szakasz vége:** … that we should desire him (choose him, be drawn toward him); passive participle collective חֲמוּדוֺ Psa 39:12 his desired things, i. e. chosen, choice, desirable (see Niph`al); so probably Job 20:20.

> **Szakasz:** Participle נֶחְמָד Gen 2:9 2t.; הַנֶּחֱמָדִים Psa 19:11; — desirable: לְמַרְאֶה נ ׳עץ Gen 2:9, ⟦HELY⟧ 3:6, ׳הַנֶּח מִזָּהָב Psa 19:11 which are more desirable than gold; אוֺצָר נֶחְמָד Prov 21:20 desirable, i.e. costly treasure.

> **A következő szakasz eleje:** Pi`el Perfect1singular delight greatly בְּצִלּוֺ ח׳ וְיָשַׁ֫בְתִּי Song 2:3 in his shadow I greatly delighted and sate, i.e. sate with great delight.…

- A: `נ׳ לְהַשְׂכִּיל`
- B: `׳נ לְהַשְׂכִּיל`

**Versek (TAHOT):**

- 1Móz 3:6: וַתֵּרֶא הָאִשָּׁה כִּי טוֹב הָעֵץ לְמַאֲכָל וְכִי תַאֲוָה הוּא לָעֵינַיִם וְנֶחְמָד הָעֵץ לְהַשְׂכִּיל וַתִּקַּח מִפִּרְיוֹ וַתֹּאכַל וַתִּתֵּן גַּם לְאִישָׁהּ עִמָּהּ וַיֹּאכַל
- 1Móz 2:9: וַיַּצְמַח יְהוָה אֱלֹהִים מִן הָאֲדָמָה כָּל עֵץ נֶחְמָד לְמַרְאֶה וְטוֹב לְמַאֲכָל וְעֵץ הַחַיִּים בְּתוֹךְ הַגָּן וְעֵץ הַדַּעַת טוֹב וָרָע
- Zsolt 19:11: הַנֶּחֱמָדִים מִזָּהָב וּמִפַּז רָב וּמְתוּקִים מִדְּבַשׁ וְנֹפֶת צוּפִים
- Péld 21:20: אוֹצָר נֶחְמָד וָשֶׁמֶן בִּנְוֵה חָכָם וּכְסִיל אָדָם יְבַלְּעֶנּוּ

**Sefaria (tévedhet):** nincs

## T885495e5641e (H4390 מָלֵא)

> **Az előző szakasz vége:** …H4390. male

> **Szakasz:** ⟦HELY⟧ verb be full, fill (Late Hebrew id. (Pi`el transitive); Zinjirli מלא (Pi`el transitive) DHM^Sendsch. 60; Assyrian malû (transitive and intransitive) Dl^HWB 409; Arabic […] (transitive) , (intransitive); Ethiopic […] (transitive and intransitive); Aramaic (transitive), מְלָא (intransitive and transitive), Palmyrene proper name מלא = plenitude, Vog^Palm 7, 2 and others; Sabean מלא Os^14 Levy-Os^ZMG xix.1863, 211 f. DHM^ZMG xxix.1875, 595); —

> **A következő szakasz eleje:** Qal Perfect מ׳ Exod 40:34 +; suffix מְלַאוֺ Est 7:5; מָלֵאתָ Job 36:17; מָלֵאתִי Micah 3:8; Jer 6:11; מָלֵ֫תִי Job 32:18; מָֽלְאוּ Gen 29:21 +; מָלוּ Ezek 28:16 (מָלֵאתָ) ᵑ6 ᵐ5 Co); מָלֵ֑אוּ Isa 1:15,…

- A: `or mala מָלֵא`
- B: `מָלֵא`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** מָלֵא vb. be full, fill (NH id. (Pi. trans.); Zinj. מלא (Pi. trans.) DHMSendsch. 60; Assyrian

## T2595a892c9ad (H6951 קָהָל)

> **Az előző szakasz vége:** …company of returning exiles, Jer 31:8; Ezra 2:64 = Neh 7:66.

> **Szakasz:** for religious purposes, to hear words of י׳ at Horeb Deut 5:19, ביום הק׳ 9:10; 10:4 (gloss, not in ᵐ5), 18:16; word of Jeremiah Jer 26:17; 44:15; for feasts, fasts and worship 2Chr 20:5; 30:25 (twice in verse); Neh 5:13; Joel 2:16; Psa 107:32; ק׳ רב 22:26 4t.; וַיֵּאָֽסְפוּ ֗֗֗ ק׳ לרב מְאֹד2Chr 30:13; ק׳ גדול 1Kin 8:65 2Chr 7:8; בתוך ⟦HELY⟧ Psa 22:23.

> **A következő szakasz eleje:** 2 congregation, as organized body:…

- A: `(ה)ק׳ 20:14;`
- B: `(ה)ק׳20:14;`

**Versek (TAHOT):**

- 2Krón 20:14: וְיַחֲזִיאֵל בֶּן זְכַרְיָהוּ בֶּן בְּנָיָה בֶּן יְעִיאֵל בֶּן מַתַּנְיָה הַלֵּוִי מִן בְּנֵי אָסָף הָיְתָה עָלָיו רוּחַ יְהוָה בְּתוֹךְ הַקָּהָל
- Zsolt 22:23: אֲסַפְּרָה שִׁמְךָ לְאֶחָי בְּתוֹךְ קָהָל אֲהַלְלֶךָּ
- 2Krón 7:8: וַיַּעַשׂ שְׁלֹמֹה אֶת הֶחָג בָּעֵת הַהִיא שִׁבְעַת יָמִים וְכָל יִשְׂרָאֵל עִמּוֹ קָהָל גָּדוֹל מְאֹד מִלְּבוֹא חֲמָת עַד נַחַל מִצְרָיִם
- 1Kir 8:65: וַיַּעַשׂ שְׁלֹמֹה בָעֵת הַהִיא אֶת הֶחָג וְכָל יִשְׂרָאֵל עִמּוֹ קָהָל גָּדוֹל מִלְּבוֹא חֲמָת עַד נַחַל מִצְרַיִם לִפְנֵי יְהוָה אֱלֹהֵינוּ שִׁבְעַת יָמִים וְשִׁבְעַת יָמִים אַרְבָּעָה עָשָׂר יוֹם
- 2Krón 30:13: וַיֵּאָסְפוּ יְרוּשָׁלִַם עַם רָב לַעֲשׂוֹת אֶת חַג הַמַּצּוֹת בַּחֹדֶשׁ הַשֵּׁנִי קָהָל לָרֹב מְאֹד
- Zsolt 22:26: מֵאִתְּךָ תְהִלָּתִי בְּקָהָל רָב נְדָרַי אֲשַׁלֵּם נֶגֶד יְרֵאָיו

**Sefaria (tévedhet):** מְאֹד 2 Ch 30:13; ק׳ גדול 1 K 8:65 = 2 Ch 7:8; בתוך (ה)ק׳ 2 Ch 20:14 ψ 22:23. 2. congregation, as organized body: a. of Isr

## T2a0663ac5966 (H2374 חֹזֶה)

> **Az előző szakasz vége:** …H2374. chozeh

> **Szakasz:** חֹזֶה noun masculine seer; — absolute ח׳ Amos 7:12 7t.; construct חֹזֵה 1Chr 21:9 3t.; חוֺזֵה2Chr 35:15; plural חֹזִים Isa 29:10 4t.; ⟦HELY⟧ 33:19 (so read with ᵐ5; ᵑ0 חוֺזָי֑ scribal error) —

> **A következő szakasz eleje:** 1 seer:…

- A: `חוֺזִים 2Chr`
- B: `חוֺזִים2Chr`

**Versek (TAHOT):**

- 2Krón 33:19: וּתְפִלָּתוֹ וְהֵעָתֶר לוֹ וְכָל חַטָּאתוֹ וּמַעְלוֹ וְהַמְּקֹמוֹת אֲשֶׁר בָּנָה בָהֶם בָּמוֹת וְהֶעֱמִיד הָאֲשֵׁרִים וְהַפְּסִלִים לִפְנֵי הִכָּנְעוֹ הִנָּם כְּתוּבִים עַל דִּבְרֵי חוֹזָי
- Ézs 29:10: כִּי נָסַךְ עֲלֵיכֶם יְהוָה רוּחַ תַּרְדֵּמָה וַיְעַצֵּם אֶת עֵינֵיכֶם אֶת הַנְּבִיאִים וְאֶת רָאשֵׁיכֶם הַחֹזִים כִּסָּה
- 2Krón 35:15: וְהַמְשֹׁרֲרִים בְּנֵי אָסָף עַל מַעֲמָדָם כְּמִצְוַת דָּוִיד וְאָסָף וְהֵימָן וִידֻתוּן חוֹזֵה הַמֶּלֶךְ וְהַשֹּׁעֲרִים לְשַׁעַר וָשָׁעַר אֵין לָהֶם לָסוּר מֵעַל עֲבֹדָתָם כִּי אֲחֵיהֶם הַלְוִיִּם הֵכִינוּ לָהֶם
- 1Krón 21:9: וַיְדַבֵּר יְהוָה אֶל גָּד חֹזֵה דָוִיד לֵאמֹר
- Ámós 7:12: וַיֹּאמֶר אֲמַצְיָה אֶל עָמוֹס חֹזֶה לֵךְ בְּרַח לְךָ אֶל אֶרֶץ יְהוּדָה וֶאֱכָל שָׁם לֶחֶם וְשָׁם תִּנָּבֵא

**Sefaria (tévedhet):** 21:9 + 3 times; חוֹזֵה 2 Ch 35:15; pl. חֹזִים Is 29:10 + 4 times; חוֹזִים 2 Ch 33:19 (so read with 𝔊; חוֹזָ֑י MT scribal error)— 1. seer: a. of

## T2b418fcbccfc (H5475 סוֹד)

> **Az előző szakasz vége:** …council, in familiar conversation; —

> **Szakasz:** divan or circle of familiar friends, ס׳ בַּחוּרִים Jer 6:11, ⟦HELY⟧ 15:17; מְתֵי סוֺדִ׳ Job 19:19 men of my intimate circle; עמד בסוד (י׳ׅ Jer 23:18, 22 in the intimate circle of י׳; בסוד אלוה Job 15:8; in bad sense, ס׳ מְרֵעִים Psa 64:3.

> **A következő szakasz eleje:** b. assembly, company, ס׳ יְשָׁרִים Psa 111:1 (|| עֵדָה; סוֺד עמי Ezek 13:9; ס׳ קדשׁים Psa 89:8 (of angels); in bad sense, בסוד בא Gen 49:6 (|| קהל).…

- A: `׳מ משׂחקים`
- B: `ס׳ משׂחקים`

**Versek (TAHOT):**

- Jer 15:17: לֹא יָשַׁבְתִּי בְסוֹד מְשַׂחֲקִים וָאֶעְלֹז מִפְּנֵי יָדְךָ בָּדָד יָשַׁבְתִּי כִּי זַעַם מִלֵּאתָנִי
- Jer 6:11: וְאֵת חֲמַת יְהוָה מָלֵאתִי נִלְאֵיתִי הָכִיל שְׁפֹךְ עַל עוֹלָל בַּחוּץ וְעַל סוֹד בַּחוּרִים יַחְדָּו כִּי גַם אִישׁ עִם אִשָּׁה יִלָּכֵדוּ זָקֵן עִם מְלֵא יָמִים
- Jób 19:19: תִּעֲבוּנִי כָּל מְתֵי סוֹדִי וְזֶה אָהַבְתִּי נֶהְפְּכוּ בִי
- Jer 23:18: כִּי מִי עָמַד בְּסוֹד יְהוָה וְיֵרֶא וְיִשְׁמַע אֶת דְּבָרוֹ מִי הִקְשִׁיב דְּבָרוֹ וַיִּשְׁמָע

**Sefaria (tévedhet):** council, in familiar conversation;— a. divan or circle of familiar friends, ס׳ בַּחוּרִים Je 6:11, ס׳ משׂחקים 15:17; מְתֵי סוֹדִי Jb 19:19 men of my intimate circle; (י׳) עמד

## T63f319d26e79 (H5125 נוּן)

> **Az előző szakasz vége:** …H5125. nun

> **Szakasz:** ⟦HELY⟧ verb propagate, increase (si vera lectio) ( > denominative from נין Hup-Now SS; — Late Hebrew נוּן = fish, so Aramaic נוּנָא, […], Assyrian nunu; —

> **A következő szakasz eleje:** Qal or…

- A: `[נוּן, נִין]`
- B: `[נִין נוּן,]`

**Versek (TAHOT):**

- Zsolt 72:17: יְהִי שְׁמוֹ לְעוֹלָם לִפְנֵי שֶׁמֶשׁ יִנּוֹן שְׁמוֹ וְיִתְבָּרְכוּ בוֹ כָּל גּוֹיִם יְאַשְּׁרוּהוּ

**Sefaria (tévedhet):** nincs

## Ta9ae55a02b3c (H8104 שָׁמַר)

> **Az előző szakasz vége:** …keep, reserve, weeks of harvest Jer 5:24 (ל person).

> **Szakasz:** Perfect3masculine singular ⟦HELY⟧ 2Sam 20:10, etc.; Imperfect3feminine singular תִּשָּׁמֵר Judg 13:13; 2masculine plural תִּשָּׁמַ֑רוּ Exod 23:13; Imperative masculine singular הִשָּׁמֵר Isa 7:4 (לְךָׅ הִדָמשּׁ֫מֶר Gen 24:6 +; feminine singular הִשָּֽׁמְרִי Judg 13:4, etc.; —

> **A következő szakasz eleje:** 1 be on one's guard, with בַּחֶרֶב 2Sam 20:10 by reason of the sword, i.e. against it; with ב temporal 1Sam 19:2, שָׁם 2Kin 6:10; take heed Exod 23:13 (E) Deut 2:4; with מִן person Exod 23:21 (E), Jer …

- A: `נִשְׁמַד`
- B: `נִשְׁמַר`

**Versek (TAHOT):**

- 2Sám 20:10: וַעֲמָשָׂא לֹא נִשְׁמַר בַּחֶרֶב אֲשֶׁר בְּיַד יוֹאָב וַיַּכֵּהוּ בָהּ אֶל הַחֹמֶשׁ וַיִּשְׁפֹּךְ מֵעָיו אַרְצָ הוְלֹא שָׁנָה לוֹ וַיָּמֹת וְיוֹאָב וַאֲבִישַׁי אָחִיו רָדַף אַחֲרֵי שֶׁבַע בֶּן בִּכְרִי
- Bír 13:13: וַיֹּאמֶר מַלְאַךְ יְהוָה אֶל מָנוֹחַ מִכֹּל אֲשֶׁר אָמַרְתִּי אֶל הָאִשָּׁה תִּשָּׁמֵר
- 2Móz 23:13: וּבְכֹל אֲשֶׁר אָמַרְתִּי אֲלֵיכֶם תִּשָּׁמֵרוּ וְשֵׁם אֱלֹהִים אֲחֵרִים לֹא תַזְכִּירוּ לֹא יִשָּׁמַע עַל פִּיךָ

**Sefaria (tévedhet):** 5. keep, reserve, weeks of harvest Je 5:24 (ל pers.). Niph. Pf. 3 ms. נִשְׁמַר 2 S 20:10, etc.; Impf. 3 fs. תִּשָּׁמֵר Ju 13:13; 2

## T7c1b4e1523cd (H2233 זֶ֫רַע)

> **Az előző szakasz vége:** …H2233. zera

> **Szakasz:** זֶ֫רַע noun masculine^Deut 28:38 sowing, seed, offspring (Late Hebrew id., Aramaic זְרַע, […]; Phoenician זרע; Zinjirli id.; Arabic […] seed-produce, seed; Ethiopic ዘርእ Assyrian zêru, cultivated land, Belser^BAS ii. 130, compare Arabic […]) — absolute ז׳ Gen 47:23 ⟦HELY⟧ זָ֑רַע 1:29 +; construct זֶרַע Isa 5:10 +; זְרַע־ Num 11:7; suffix זַרְעִי 1Sam 20:42; 24:22; זַרְעֲךָ Deut 11:10 +; זַרְעֶ֑ךָ Eccl 11:6 +; etc.; plural suffix זַרְעֵיכֶם 1Sam 8:15; —

> **A következő szakasz eleje:** 1 literal:…

- A: `+;`
- B: `=;`

**Versek (TAHOT):**

- 1Móz 47:23: וַיֹּאמֶר יוֹסֵף אֶל הָעָם הֵן קָנִיתִי אֶתְכֶם הַיּוֹם וְאֶת אַדְמַתְכֶם לְפַרְעֹה הֵא לָכֶם זֶרַע וּזְרַעְתֶּם אֶת הָאֲדָמָה
- 1Móz 1:29: וַיֹּאמֶר אֱלֹהִים הִנֵּה נָתַתִּי לָכֶם אֶת כָּל עֵשֶׂב זֹרֵעַ זֶרַע אֲשֶׁר עַל פְּנֵי כָל הָאָרֶץ וְאֶת כָּל הָעֵץ אֲשֶׁר בּוֹ פְרִי עֵץ זֹרֵעַ זָרַע לָכֶם יִהְיֶה לְאָכְלָה
- Ézs 5:10: כִּי עֲשֶׂרֶת צִמְדֵּי כֶרֶם יַעֲשׂוּ בַּת אֶחָת וְזֶרַע חֹמֶר יַעֲשֶׂה אֵיפָה
- 4Móz 11:7: וְהַמָּן כִּזְרַע גַּד הוּא וְעֵינוֹ כְּעֵין הַבְּדֹלַח
- 1Sám 20:42: וַיֹּאמֶר יְהוֹנָתָן לְדָוִד לֵךְ לְשָׁלוֹם אֲשֶׁר נִשְׁבַּעְנוּ שְׁנֵינוּ אֲנַחְנוּ בְּשֵׁם יְהוָה לֵאמֹר יְהוָה יִהְיֶה בֵּינִי וּבֵינֶךָ וּבֵין זַרְעִי וּבֵין זַרְעֲךָ עַד עוֹלָם
- 1Sám 24:22: וְעַתָּה הִשָּׁבְעָ הלִּי בַּיהוָה אִם תַּכְרִית אֶת זַרְעִי אַחֲרָי וְאִם תַּשְׁמִיד אֶת שְׁמִי מִבֵּית אָבִי

**Sefaria (tévedhet):** cultivated land, BelserBAS ii. 130, cf. Arabic زَرْعَةٌ )—abs. ז׳ Gn 47:23 +; זָ֑רַע Gn 1:29 +; cstr. זֶרַע Is 5:10 +; זְרַע־ Nu 11:7; sf. זַרְעִי 1 S

## T389836a4d4be (H7394 רֵכָב)

> **Az előző szakasz vége:** …רֵכָב proper name, masculine (band of riders? compare Arabic رِكَابٌ camels used in journeying); —

> **Szakasz:** ⟦HELY⟧

> **A következő szakasz eleje:** a. in יְהוֺנָדָב בֶּן־ר׳ (Jehu's time, see יְהו׳) 2Kin 10:15, 13, whose descendants [or, the members of whose society, RS^K 15, yet see Nö^ZMG xi (1886). 171] were contemporary with Jeremiah, Jer 35:6…

- A: `Ρηχαβ:`
- B: `Πηχαβ:`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** nincs

## T884e5750e6a1 (H9004 כ)

> **Az előző szakasz vége:** …repeated, כְּכְּ֗֗֗, to signify the completeness of the correspondency between two objects (peculiar to Hebrew):

> **Szakasz:** in a principal clause, Gen 18:25 בָּרָשָׁע כַצַּדִּיק וְהָיָה literally that the like of the righteous be the like of the wicked, i.e. that the righteous be as the wicked, 44:18 ⟦HELY⟧ the like of thee is the like of Pharaoh, i.e. thou art as Pharaoh, Lev 24:22 כַּגֵּר כָּאֶזְרָח יִהְיֶה, 1Kin 22:4 כְעַמְּךָ כְּעַמִּי כָמוֺךָ כָּמֹנִי (Van Dyck ), Hag 2:3 הֲלוֺא כָמֹהוּ כְּאַיִן בְּעֵינֵיכֶם is not the like of it the like of nothing in your eyes ? i.e. is it not like nothing in your eyes ? Psa 139:12 כַּחֲשֵׁיכָה כָּאוֺרָה i.e. the darkness (to thee) is as the light. Usually the first term is the subject and the second is the standard with which it is compared: but occas. the terms are inverted, as Lev 7:7; Num 15:15; Judg 8:18 כמוך כמוהם (Van Dyck ), Hosea 4:9; Isa 24:2, compare 59:18 Note, below)

> **A következő szakasz eleje:** b. in a subordinate clause (to be regarded as subordinated in the accusative to the principal verb); (α) attached to the subject of the principal verb, Lev 24:16 כאזרחי֗֗֗ומת כגר he shall be put to de…

- A: `כפרעה כמיך`
- B: `כמוך כפרעה`

**Versek (TAHOT):**

- 1Móz 44:18: וַיִּגַּשׁ אֵלָיו יְהוּדָה וַיֹּאמֶר בִּי אֲדֹנִי יְדַבֶּר נָא עַבְדְּךָ דָבָר בְּאָזְנֵי אֲדֹנִי וְאַל יִחַר אַפְּךָ בְּעַבְדֶּךָ כִּי כָמוֹךָ כְּפַרְעֹה
- 3Móz 24:22: מִשְׁפַּט אֶחָד יִהְיֶה לָכֶם כַּגֵּר כָּאֶזְרָח יִהְיֶה כִּי אֲנִי יְהוָה אֱלֹהֵיכֶם
- 1Kir 22:4: וַיֹּאמֶר אֶל יְהוֹשָׁפָט הֲתֵלֵךְ אִתִּי לַמִּלְחָמָה רָמֹת גִּלְעָד וַיֹּאמֶר יְהוֹשָׁפָט אֶל מֶלֶךְ יִשְׂרָאֵל כָּמוֹנִי כָמוֹךָ כְּעַמִּי כְעַמֶּךָ כְּסוּסַי כְּסוּסֶיךָ

**Sefaria (tévedhet):** nincs

## Tc03c4ab3b8c4 (H2617 חֶ֫סֶד)

> **Az előző szakasz vége:** …1); — חֶסֶד נַנְשֵׁי men of piety Isa 57:1 (|| צַדִּיק); plural pious acts2Chr 32:32; 35:26; Neh 13:14.

> **Szakasz:** lovely appearance: כָּל־חַסְדּוֺ כְּצִיץ הַשָּׂדֶה Isa 40:6 all its loveliness as the flower of the field (so Thes Hi De Che Di and others; but δόξα ⟦HELY⟧ 1:24 & gloria ᵑ9 favour an original reading הוֺדוֺ Lo or כְּבֹדוֺ Ew, see Br^MP 375; Du הֲדָרוֺ).

> **A következő szakasz eleje:** II. of God: kindness, lovingkindness in condescending to the needs of his creatures. He is חַסְדָּם their goodness favour Jonah 2:9; חַסְדִּי Psa 144:2; אֱלֹהֵי חַסְדִּי God of my kindness Psalm 59:18…

- A: `ᵐ51Pet`
- B: `ᵐ5 1Pet`

**Versek (TAHOT):**

- Ézs 40:6: קוֹל אֹמֵר קְרָא וְאָמַר מָה אֶקְרָא כָּל הַבָּשָׂר חָצִיר וְכָל חַסְדּוֹ כְּצִיץ הַשָּׂדֶה

**Sefaria (tévedhet):** loveliness as the flower of the field (so Thes Hi De Che Di al.; but δόξα 𝔊 1 Pet 1:24 & gloria 𝔙 favour an original reading הוֹדוֹ Lo or כְּבֹדוֹ Ew, see

## T731cac7a78da (H0834 אֲשֶׁר)

> **Az előző szakasz vége:** …ָּנוּ who of those that are ours ? (but Klo Kmp^Kau Benz מְגַלֵּנוּ who betrays us ? compare ᵐ5); Eccl 5:4 than that (compare מֵאֲשֶׁר 3:22), + 2:24 (read מִשֶּׁיּאֹכַל with Ew De, etc.; compare 3:22).

> **Szakasz:** שֶׁל, like אֲשֶׁרלְ (אֲשֶׁר 7b), a mark of the Genitive: thrice, adding slight emphasis to the suffix, Song 1:6 = 8:12 כַּרְמִי שֶׁלִּי my vineyard (literally my vineyard, which is mine), 3:7 מִטָּתוֺ שֶׁלִּשְׁלֹמֹה (so often in Late Hebrew, but without any special emphasis, as Aboth 1:12 שׁלאֿהרן מתלמידיווּ הֲוֵי be of Aaron's disciples, 2:1 שֶׁלמִֿצְוֺת שְׂכָרָן, 2:2; 3:2 שׁלמֿלכות בשׁלומהּ מתפלל הֲוֵי; compare in Syriac, as Luke 6:42 my words, Nö^§ 225). And with בְּשֶׁל בְּ, literally through that which belongs to or concerns, pleonastic for on account of (a late, unidiomatic translation of Aramaic בְּרִיל, from דִּי בְּ,, and לְ, as in Onk Gen 12:13 בדילי on my account, 30:27; 39:5 מָא בְּדִיל יוֺסֵף, בְּדִיל on account of what ? Judg 8:1; 2Sam 9:1; 1Kin 11:12, 39, etc.), Jonah 1:7 בְּשֶׁלְּמִי on account of whom ? (|| 1:8 בַּאֲשֶׁר לְמִי; probably a gloss), 1:12 בְּשֶׁלִּי ⟦HELY⟧ account of me (בְּדִילִי מַן, בְּדִיל ᵑ7); Eccl 8:17 בְּשֶׁל אֲשֶׁר יַעֲמֹל הָאָדָם לְבַקֵּשׁ on account of (the fact) that (= seeing that) man labours, etc. (unidiomatic translation of Aramaic בְּדִיל דְּ because that, as Gen 6:3 בִּסְרָא דְּאִינוּן בְּדִיל, 39:9 אִיתְּתֵיהּ דְּאַתְּ בְּרִיל [for Hebrew בַּאֲשֶׁר אַתְּ אִשְׁתּוֺ]; Palmyrene די בדיל Ldzb^233, — in Tariff 1:4 (Cooke^N. Semitic Inscr. 320) = ἐπειδή).

> **A következő szakasz eleje:** [שֹׁא] see [ שׁוֺא].…

- A: `an`
- B: `on`

**Versek (TAHOT):**

- Jón 1:12: וַיֹּאמֶר אֲלֵיהֶם שָׂאוּנִי וַהֲטִילֻנִי אֶל הַיָּם וְיִשְׁתֹּק הַיָּם מֵעֲלֵיכֶם כִּי יוֹדֵעַ אָנִי כִּי בְשֶׁלִּי הַסַּעַר הַגָּדוֹל הַזֶּה עֲלֵיכֶם
- Préd 9:2: וְרָאִיתִי אֶת כָּל מַעֲשֵׂה הָאֱלֹהִים כִּי לֹא יוּכַל הָאָדָם לִמְצוֹא אֶת הַמַּעֲשֶׂה אֲשֶׁר נַעֲשָׂה תַחַת הַשֶּׁמֶשׁ בְּשֶׁלאֲשֶׁר יַעֲמֹל הָאָדָם לְבַקֵּשׁ וְלֹא יִמְצָא וְגַם אִם יֹאמַר הֶחָכָם לָדַעַת לֹא יוּכַל לִמְצֹא
- Jón 1:8: וַיֹּאמְרוּ אֵלָיו הַגִּידָ הנָּא לָנוּ בַּאֲשֶׁר לְמִי הָרָעָה הַזֹּאת לָנוּ מַה מְּלַאכְתְּךָ וּמֵאַיִן תָּבוֹא מָה אַרְצֶךָ וְאֵי מִזֶּה עַם אָתָּה
- Jón 1:7: וַיֹּאמְרוּ אִישׁ אֶל רֵעֵהוּ לְכוּ וְנַפִּילָה גוֹרָלוֹת וְנֵדְעָה בְּשֶׁלְּמִי הָרָעָה הַזֹּאת לָנוּ וַיַּפִּלוּ גּוֹרָלוֹת וַיִּפֹּל הַגּוֹרָל עַל יוֹנָה
- 1Kir 11:12: אַךְ בְּיָמֶיךָ לֹא אֶעֱשֶׂנָּה לְמַעַן דָּוִד אָבִיךָ מִיַּד בִּנְךָ אֶקְרָעֶנָּה

**Sefaria (tévedhet):** nincs

## T0f9506d9465e (H8064 שָׁמַיִם)

> **Az előző szakasz vége:** …1c; rarely of angels, ׳צ

> **Szakasz:** 1b; before which fowl fly Gen 1:20 (P), compare Deut 4:17; Jer 8:7; Prov 30:19, עוֺף הַשּׁ׳ Gen 2:19 (J), 1:19 (P) + (עוֺף 1), צִפֹּר שׁ׳ Psa 8:9, נִשְׁרֵי שׁ׳ Lam 4:19; as רָקִיע (q. v.) Gen 1:8 (P), Psa 19:2, with waters beneath and above Gen 1:9 (P, compare 1:7), Psa 148:4, darkened with clouds 1Kin 18:45, cleared by wind Job 26:13; whence comes rain Gen 8:2 (J), Judg 5:4; Deut 11:11 +, and dew Gen 27:28 (J), 27:39 (E), Deut 33:28 (poem) +. compare בִּרְכֹת שׁ׳ Gen 49:25 (poem in J), שׁ׳ מֶגֶר Deut 33:13 (poem), but also (destructive) fire 2Kin 1:10 (twice in verse); Job 1:16 + (see also 2a below); ׳הֹבְרֵישׁ Isa 47:13, i.e. astrologers, compare ׳אוֺתוֺתהַשּׁ Jer 10:2; as high Gen 11:4 (J), Amos (:2(opposed to שְׁאוֺל), 11:6 (opposed to אֶרֶץ) +, עַד־לֵב הַשּׁ׳ Deut 4:11;as over all the earth, תַּחַת (כָּלֿ)הַשּׁ׳ Gen 6:17; 7:19 (both P), Deut 2:25; Eccl 1:13 וגו ׳מִתַּחַת (of extermination) Exod 17:14 (E), Deut 7:24; 9:14 +; specifically of Israel, שָׁמֶיךָ 28:23, שְׁמֵיכֶם Lev 26:19 (H); בֵּין הַשּׁ׳ וּבֵין הָאָרֶץ 2Sam 18:9 (hung from tree), 1Chr 21:16 (of angel), compare Ezek 8:3 (Ezekiel in vision), Zech 5:9 (flying ephah); הַשּׁ׳ הַשּׁ׳ מִקְּצֵה וְעַד־קְצֵה of limits of horizon Deut 4:32, compare 30:4; Neh 1:9; Psa 19:7 as made by God Jer 51:15 (opposed to תֵּבֵל), Psa 8:4 +? Deut 11:21; Job 14:12; Psa 89:30; ⟦HELY⟧ וְ(הָ)אָרֶץ = universe (compare in Sabean, SabDenkm^No.41.42, l.3) Deut 3:24 Gen 1:1 (P) + (especially Deuteronomy, Isa^2, Psalms), + הַיָם Exod 20:11; Hag 2:6, etc., + מַיִם מִתַּחַת לָאָרֶץ Exod 20:4= Deut 5:8,.compare Prov 30:4, etc.; opposed to תְּהוֺם 8:27 (+ אֶרֶץ 8:29) שׁ׳ חֲרָשָׁה וְהָאָרֶץ חֲרָשִׁים as part of future glory Isa 65:17; 66:22.

> **A következő szakasz eleje:** b. phrases are: אֲרֻבּוֺת הַשּׁ׳ (letting rain through) Gen 7:11; 8:2 (P), Mal 3:10 (figurative), compare י׳ הֲיַעֲשֶׂה ׳א ׳בַּשּׁ 2Kin 7:2, 19, so דַּלְתֵי שׁ׳ Psa 78:23 (for manna), compare דְָּגַן שׁ׳…

- A: `especially׳(הַ)שּׁ`
- B: `especially (הַ)שּׁ׳`

**Versek (TAHOT):**

- Zsolt 89:30: וְשַׂמְתִּי לָעַד זַרְעוֹ וְכִסְאוֹ כִּימֵי שָׁמָיִם
- Jób 14:12: וְאִישׁ שָׁכַב וְלֹא יָקוּם עַד בִּלְתִּי שָׁמַיִם לֹא יָקִיצוּ וְלֹא יֵעֹרוּ מִשְּׁנָתָם
- 5Móz 11:21: לְמַעַן יִרְבּוּ יְמֵיכֶם וִימֵי בְנֵיכֶם עַל הָאֲדָמָה אֲשֶׁר נִשְׁבַּע יְהוָה לַאֲבֹתֵיכֶם לָתֵת לָהֶם כִּימֵי הַשָּׁמַיִם עַל הָאָרֶץ
- Zsolt 8:4: כִּי אֶרְאֶה שָׁמֶיךָ מַעֲשֵׂי אֶצְבְּעֹתֶיךָ יָרֵחַ וְכוֹכָבִים אֲשֶׁר כּוֹנָנְתָּה
- Jer 51:15: עֹשֵׂה אֶרֶץ בְּכֹחוֹ מֵכִין תֵּבֵל בְּחָכְמָתוֹ וּבִתְבוּנָתוֹ נָטָה שָׁמָיִם
- 5Móz 3:24: אֲדֹנָי יְהוִה אַתָּה הַחִלּוֹתָ לְהַרְאוֹת אֶת עַבְדְּךָ אֶת גָּדְלְךָ וְאֶת יָדְךָ הַחֲזָקָה אֲשֶׁר מִי אֵל בַּשָּׁמַיִם וּבָאָרֶץ אֲשֶׁר יַעֲשֶׂה כְמַעֲשֶׂיךָ וְכִגְבוּרֹתֶךָ

**Sefaria (tévedhet):** nincs

## Tcbe906a75bcc (H3083 יְהוֹנָתָן)

> **Az előző szakasz vége:** …ough-out, with occasional variant reading (י׳ hath given; compare נְתַנְאֵל נְתַנְיָהוּ, אֶלְנָתָן, & references, Temanite רמננתן Hal^RÉJ 1884, ix. 7 f. Nbr^Stud. Bib. i. 211; Sabean והבאום, Hal^10) —

> **Szakasz:** יְהוֺ׳ son of Saul 1Sam 14:6, 8; 18:1 (twice in verse) + 40 t. 1Samuel; 2Sam 1:4 18t. 2Samuel; 1Chr 8:33-34, 9:39-40, = יוֺ׳ 1Sam 13:2, ⟦HELY⟧ 1Samuel; 1Chr 10:2.

> **A következő szakasz eleje:** 2 יְהוֺ׳ son of Abiathar 2Sam 15:27, 36; 17:17, 20; = יוֺ׳ 1Kin 1:42-43,.…

- A: `3 27t.`
- B: `327t.`

**Versek (TAHOT):**

- 1Sám 13:2: וַיִּבְחַר לוֹ שָׁאוּל שְׁלֹשֶׁת אֲלָפִים מִיִּשְׂרָאֵל וַיִּהְיוּ עִם שָׁאוּל אַלְפַּיִם בְּמִכְמָשׂ וּבְהַר בֵּית אֵל וְאֶלֶף הָיוּ עִם יוֹנָתָן בְּגִבְעַת בִּנְיָמִין וְיֶתֶר הָעָם שִׁלַּח אִישׁ לְאֹהָלָיו
- 1Krón 10:2: וַיַּדְבְּקוּ פְלִשְׁתִּים אַחֲרֵי שָׁאוּל וְאַחֲרֵי בָנָיו וַיַּכּוּ פְלִשְׁתִּים אֶת יוֹנָתָן וְאֶת אֲבִינָדָב וְאֶת מַלְכִּי שׁוּעַ בְּנֵי שָׁאוּל
- 1Krón 9:39: וְנֵר הוֹלִיד אֶת קִישׁ וְקִישׁ הוֹלִיד אֶת שָׁאוּל וְשָׁאוּל הוֹלִיד אֶת יְהוֹנָתָן וְאֶת מַלְכִּי שׁוּעַ וְאֶת אֲבִינָדָב וְאֶת אֶשְׁבָּעַל
- 1Krón 8:33: וְנֵר הוֹלִיד אֶת קִישׁ וְקִישׁ הוֹלִיד אֶת שָׁאוּל וְשָׁאוּל הוֹלִיד אֶת יְהוֹנָתָן וְאֶת מַלְכִּי שׁוּעַ וְאֶת אֲבִינָדָב וְאֶת אֶשְׁבָּעַל
- 2Sám 1:4: וַיֹּאמֶר אֵלָיו דָּוִד מֶה הָיָה הַדָּבָר הַגֶּד נָא לִי וַיֹּאמֶר אֲשֶׁר נָס הָעָם מִן הַמִּלְחָמָה וְגַם הַרְבֵּה נָפַל מִן הָעָם וַיָּמֻתוּ וְגַם שָׁאוּל וִיהוֹנָתָן בְּנוֹ מֵתוּ
- 1Sám 18:1: וַיְהִי כְּכַלֹּתוֹ לְדַבֵּר אֶל שָׁאוּל וְנֶפֶשׁ יְהוֹנָתָן נִקְשְׁרָה בְּנֶפֶשׁ דָּוִד וַיֶּאֱהָבֵהוּ יְהוֹנָתָן כְּנַפְשׁוֹ

**Sefaria (tévedhet):** times 2 S; 1 Ch 8:33, 34; 9:39, 40; = יוֹ׳ 1 S 13:2, 3 + 27 times 1 S, 1 Ch 10:2. 2. יְהוֹ׳ son of Abiathar 2 S 15

## T7fbe5eb72f7b (H8267 שֶׁ֫קֶר)

> **Az előző szakasz vége:** …; דבּר שׁ׳ Micah 6:12 + (see [ דָּבַר], דָּבָר); אִמְרֵ י שׁ׳ Isa 32:7; שׂפת(י) שׁ׳ Psa 31:19; 120:2; Prov 10:18; 17:7; טפל שׁ׳ Job 13:4; Psa 119:69, compare 119:163; absolute false ! 2Kin 9:12; Jer 37:14.

> **Szakasz:** falsity, of false or self-deceived prophets: שׁ׳ נכּא prophesy falsely Jer 14:14; 23:25-26, 29:21; + ל person 27:10; 27:14, 16; נ׳ לַשּׁ׳ 27:15; ⟦HELY⟧ 5:31; 20:6; 29:9; מוֺרֶה שׁ׳ Isa 9:14; Hab 2:18; חזה שׁ׳ Zech 10:2; חֲזוֺן שׁ׳ Jer 14:14, etc., (+ 12 t.); רוּח שׁ׳.

> **A következő szakasz eleje:** 5 lie, falsehood, in General: דבר שׁ׳ Psa 101:7 (|| רְמִיָּה); דְּבַר שׁ׳ Prov 13:5; of מִלִּים Job 36:4; לְשׁוֺן שׁ׳ false tongue Prov 6:17; 12:19; 21:6; 26:28; Psa 109:2; of lips Prov 12:22; אִישׁ שׁ׳ 17:…

- A: `׳נ ׳בשׁ`
- B: `נ׳ בשׁ׳`

**Versek (TAHOT):**

- Jer 5:31: הַנְּבִיאִים נִבְּאוּ בַשֶּׁקֶר וְהַכֹּהֲנִים יִרְדּוּ עַל יְדֵיהֶם וְעַמִּי אָהֲבוּ כֵן וּמַה תַּעֲשׂוּ לְאַחֲרִיתָהּ
- Jer 27:15: כִּי לֹא שְׁלַחְתִּים נְאֻם יְהוָה וְהֵם נִבְּאִים בִּשְׁמִי לַשָּׁקֶר לְמַעַן הַדִּיחִי אֶתְכֶם וַאֲבַדְתֶּם אַתֶּם וְהַנְּבִאִים הַנִּבְּאִים לָכֶם
- Jer 20:6: וְאַתָּה פַשְׁחוּר וְכֹל יֹשְׁבֵי בֵיתֶךָ תֵּלְכוּ בַּשֶּׁבִי וּבָבֶל תָּבוֹא וְשָׁם תָּמוּת וְשָׁם תִּקָּבֵר אַתָּה וְכָל אֹהֲבֶיךָ אֲשֶׁר נִבֵּאתָ לָהֶם בַּשָּׁקֶר
- Jer 29:9: כִּי בְשֶׁקֶר הֵם נִבְּאִים לָכֶם בִּשְׁמִי לֹא שְׁלַחְתִּים נְאֻם יְהוָה
- Jer 27:14: וְאַל תִּשְׁמְעוּ אֶל דִּבְרֵי הַנְּבִאִים הָאֹמְרִים אֲלֵיכֶם לֵאמֹר לֹא תַעַבְדוּ אֶת מֶלֶךְ בָּבֶל כִּי שֶׁקֶר הֵם נִבְּאִים לָכֶם
- Ézs 9:15: זָקֵן וּנְשׂוּא פָנִים הוּא הָרֹאשׁ וְנָבִיא מוֹרֶה שֶּׁקֶר הוּא הַזָּנָב

**Sefaria (tévedhet):** 25, 26; 29:21; + ל pers. 27:10, 14, 16; נ׳ לַשּׁ׳ v 15; נ׳ בשׁ׳ 5:31; 20:6; 29:9; מוֹרֶה שׁ׳ Is 9:14 Hb 2:18; חזה שׁ׳

## T7237e3e399be (H6571 פָּרָשׁ)

> **Az előző szakasz vége:** …H6571. parash

> **Szakasz:** II. [פָּרָשׁ] noun [masculine] horse, steed (less common synonym of סוּס ( > explained away by Schw^ZAW viii (1888). 191); Arabic فَرَسٌ horse, mare (often), so Ethiopic […]: compare Sabean פרס horse, Mordtm^Him. Inschr. 70); — Plural פָּרָשִׁים (erroneous for * פְּרָשִׁים Kö^ii. 1, 89) Ezek 27:14 +, suffix פָּרָשָׁיו Isa 28:28; 1Sam 8:11; — steeds Ezek 27:14 ( + סוּסִים, פְּרָדִים), from Togarmah; simile of swiftness Joel 2:4 (|| סוּסִים); probably also Isa 28:28; Jer 46:4 (|| סוּסִים, compare Gf Gie), and perhaps ⟦HELY⟧ 1Sam 8:11 (king subject).

> **A következő szakasz eleje:** II. פָּרָשׁ noun masculine^Nahum 3:3 horseman (i.e. * parrâš, compare Ges^§ 84 b.b; Arabic فَارِسٌ; Ethiopic […]: Aramaic פָּרָשׁ […]); — absolute פ׳ 3:3; Jer 4:29, also פָּרַשׁ Ezek 26:10 (as if constru…

- A: `וגו וְרָצוּ וּבָעָרָשָׁיו בְּמֶרְכַבְחוֺ לוֺ ׳וְשָׂם`
- B: `וְשָׂם לוֺ בְּמֶרְכַּבְתּוֺ וּבְפָרָשָׁיו וְרָצוּ וגו׳`

**Versek (TAHOT):**

- 1Sám 8:11: וַיֹּאמֶר זֶה יִהְיֶה מִשְׁפַּט הַמֶּלֶךְ אֲשֶׁר יִמְלֹךְ עֲלֵיכֶם אֶת בְּנֵיכֶם יִקָּח וְשָׂם לוֹ בְּמֶרְכַּבְתּוֹ וּבְפָרָשָׁיו וְרָצוּ לִפְנֵי מֶרְכַּבְתּוֹ
- Jer 46:4: אִסְרוּ הַסּוּסִים וַעֲלוּ הַפָּרָשִׁים וְהִתְיַצְּבוּ בְּכוֹבָעִים מִרְקוּ הָרְמָחִים לִבְשׁוּ הַסִּרְיֹנֹת
- Ézs 28:28: לֶחֶם יוּדָק כִּי לֹא לָנֶצַח אָדוֹשׁ יְדוּשֶׁנּוּ וְהָמַם גִּלְגַּל עֶגְלָתוֹ וּפָרָשָׁיו לֹא יְדֻקֶּנּוּ
- Jóel 2:4: כְּמַרְאֵה סוּסִים מַרְאֵהוּ וּכְפָרָשִׁים כֵּן יְרוּצוּ ן

**Sefaria (tévedhet):** 4 (‖ סוּסִים); prob. also Is 28:28 Je 46:4 (‖ סוּסִים, cf. Gf Gie), and perhaps וְשָׂם לוֹ בְּמֶרְכַבְתּוֹ וּבְפָרָשָׁיו וְרָצוּ וגו׳ 1 S 8:11 (kg. subj

## T39383d2e1619 (H7114 קָצַר)

> **Az előző szakasz vége:** …id., Perfect3masculine singular הִקְצַרְתָּ יְמֵי וגו׳ Psa 89:46.

> **Szakasz:** II. [קָצַר] verb reap, harvest (Late Hebrew id., also קָצִיר harvest; compare Assyrian ⟦HELY⟧ join together, collect; see Dl^Pr 166 f. Zehnpf^BAS i. 503 (not Syriac ܩܛܰܪ bind, Ethiopic […]: [] constringere, see Nö^ZMG xl (1886), 735)); —

> **A következő szakasz eleje:** Qal Perfect3plural קָצָ֑רוּ Jer 12:13, etc.; Imperfect3masculine singular יִקְצוֺר Isa 17:5; Eccl 11:4 + Prov 22:8 Kt (Qr יִקְצָרֿ); 3 masculine plural יִקְצֹרוּן Ruth 2:9, etc.; Imperative masculine …

- A: `‡aƒâru`
- B: `ḳaṣâru`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** קָצַר vb. reap, harvest (NH id., also קָצִיר harvest; cf. Assyrian ḳaṣâru, join together, collect; v. DlPr 166 f. ZehnpfBAS i. 503 (not Syriac ܩܛܰܪ

## Tf9998013e74b (H3695 כַּסְלֻחִים)

> **Az előző szakasz vége:** …H3695. Kasluchim

> **Szakasz:** כַּסְלֻחִים proper name, of a people Gen 10:14 (ᵐ5 D Ξασμωνιειμ, ᵐ5^L ⟦HELY⟧ E Χαλοειμ) = 1Chr 1:12 (A Χασλωνιειμ, ᵐ5^L Χασλωειμ), among the sons of מִצְרַיִם not identified; conjectures in Thes Di.

> **A következő szakasz eleje:** תָּבוֺר כִּסְלֹת see כְּסֻלּוֺת above…

- A: `Ξασλωνιειμ`
- B: `Χασλωνιειμ`

**Versek (TAHOT):**

- 1Krón 1:12: וְאֶת פַּתְרֻסִים וְאֶת כַּסְלֻחִים אֲשֶׁר יָצְאוּ מִשָּׁם פְּלִשְׁתִּים וְאֶת כַּפְתֹּרִים
- 1Móz 10:14: וְאֶת פַּתְרֻסִים וְאֶת כַּסְלֻחִים אֲשֶׁר יָצְאוּ מִשָּׁם פְּלִשְׁתִּים וְאֶת כַּפְתֹּרִים

**Sefaria (tévedhet):** כַּסְלֻחִים n.pr.gent. Gn 10:14 (𝔊D Χασμωνιειμ, 𝔊L Χασλωνιειμ, E Χαλοειμ) = 1 Ch 1:12 (A Χασλωνιειμ, 𝔊L Χασλωειμ), among the sons of מִצְרַיִם; not

## T6283c495da71 (H4676 מַצֵּבָה)

> **Az előző szakasz vége:** …H4676. matstsebah

> **Szakasz:** מַצֶּ֫בֶת מַצֵּבָה, noun feminine pillar, ⟦HELY⟧ stump; — absolute מַצֵּבָה Hosea 3:4 +,מַצֶּ֫בֶת 2Sam 18:18 a (read ᵐ5 הַמּ׳ Dr Bu Kit), 18:18 b Isa 6:13, construct מַצְּבַת 2Kin 3:2; 10:27, מַצֶּ֫בֶת Gen 35:14, 20; suffix מַצַּבְתָּהּ Isa 6:13; plural absolute מַצֵּבוֺת 1Kin 14:23, construct מַצְּבוֺת 2Kin 10:26, etc.; —

> **A következő szakasz eleje:** 1. a. pillar, as monument, personal memorial 2Sam 18:18 (twice in verse).…

- A: `maṣṣēbā,`
- B: `maƒƒ¢b¹,`

**Versek (TAHOT):**

- Hós 3:4: כִּי יָמִים רַבִּים יֵשְׁבוּ בְּנֵי יִשְׂרָאֵל אֵין מֶלֶךְ וְאֵין שָׂר וְאֵין זֶבַח וְאֵין מַצֵּבָה וְאֵין אֵפוֹד וּתְרָפִים
- 2Sám 18:18: וְאַבְשָׁלֹם לָקַח וַיַּצֶּב לוֹ בְחַיָּיו אֶת מַצֶּבֶת אֲשֶׁר בְּעֵמֶק הַמֶּלֶךְ כִּי אָמַר אֵין לִי בֵן בַּעֲבוּר הַזְכִּיר שְׁמִי וַיִּקְרָא לַמַּצֶּבֶת עַל שְׁמוֹ וַיִּקָּרֵא לָהּ יַד אַבְשָׁלֹם עַד הַיּוֹם הַזֶּה
- Ézs 6:13: וְעוֹד בָּהּ עֲשִׂרִיָּה וְשָׁבָה וְהָיְתָה לְבָעֵר כָּאֵלָה וְכָאַלּוֹן אֲשֶׁר בְּשַׁלֶּכֶת מַצֶּבֶת בָּם זֶרַע קֹדֶשׁ מַצַּבְתָּהּ

**Sefaria (tévedhet):** מַצֵּבָה n.f. pillar, maṣṣēbā, stump; on this v. also Lagrange Études Bibl. 197 ff. and review by BauZMG

## T2be6adeeb54b (H2204 זָקֵן)

> **Az előző szakasz vége:** …זָקֵן verb be or become old (compare, according to Thes, Arabic […] a she-camel that lets her lower lip hang down, see Lane^968; decrepit man) —

> **Szakasz:** Perfect3masculine singular זָקֵן Gen 18:12 14t. (often hard to ⟦HELY⟧ from predicate adjective זָקֵן q. v.); 3feminine singular זָָֽקְנָה Prov 23:22; 2masculine singular זָקַנְתָּ 1Sam 8:5; זָקַ֫נְתָּה Josh 13:1; 1singular זָקַנְתִּי 23:2-3t.; זָקַנְ֑תִּי Gen 18:13; 27:2; Imperfect וַיִּזְקַן2Chr 24:15; — be (or become) old Gen 18:12-13, 19:31; 27:1-2,(all J), 1Sam 2:22; 4:18; 8:1; 8:5; 12:2; 1Sam 17:12; 2Sam 19:33; 1Kin 1:1, 15; 2Kin 4:14; also Gen 24:1 (|| בא בימים), so Josh 13:1 (twice in verse); 23:1-2,(|| here בָּאתִי בימים), 1Chr 23:1 (|| שָׂבַע ימים), 2Chr 24:15 (|| id.); Prov 23:22; Psa 37:25 (opposed to || היה נער); note especially זָקַנְתִּי מִהְיוֺת לאישׁ Ruth 1:12 I am too old to belong to a man (husband).

> **A következő szakasz eleje:** Hiph`il only Imperfect3masculine singular יַזְקִין inchoate shew age, grow old = senescere Ew^§ 122 c, compare Di; of youth Prov 22:6; of tree-root Job 14:8.…

- A: `distinguished`
- B: `distinguish`

**Versek (TAHOT):**

- 1Móz 18:12: וַתִּצְחַק שָׂרָה בְּקִרְבָּהּ לֵאמֹר אַחֲרֵי בְלֹתִי הָיְתָה לִּי עֶדְנָה וַאדֹנִי זָקֵן
- Péld 23:22: שְׁמַע לְאָבִיךָ זֶה יְלָדֶךָ וְאַל תָּבוּז כִּי זָקְנָה אִמֶּךָ
- 1Sám 8:5: וַיֹּאמְרוּ אֵלָיו הִנֵּה אַתָּה זָקַנְתָּ וּבָנֶיךָ לֹא הָלְכוּ בִּדְרָכֶיךָ עַתָּה שִׂימָ הלָּנוּ מֶלֶךְ לְשָׁפְטֵנוּ כְּכָל הַגּוֹיִם

**Sefaria (tévedhet):** decrepit man)— Qal Pf. 3 ms. זָקֵן Gn 18:12 + 14 times (often hard to disting. from pred. adj. זָקֵן q.v.); 3 fs. זָֽקְנָה Pr 23:22; 2 ms

## T5444abab0238 (H8174 שַׁ֫עַף)

> **Az előző szakasz vége:** …H8174. Sha

> **Szakasz:** ⟦HELY⟧ proper name, masculine in clan of Caleb, Σαγαε, A Σαγαφ, ᵐ5^L Σααφ; —

> **A következő szakasz eleje:** 1 שׁ׳ 1Chr 2:49.…

- A: `'aph שַׁ֫עַף`
- B: `שַׁ֫עַף`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** שַׁ֫עַף n.pr.m. in clan of Caleb, Σαγαε, A Σαγαφ, 𝔊L Σααφ;— 1. שׁ׳ 1 Ch 2:49. 2

## T38ac20f7b8e2 (H7565 רֶ֫שֶׁף)

> **Az előző szakasz vége:** …I. רֶ֫שֶׁף noun masculine^Hab 3:5 flame, fire-bolt; — absolute ר׳ Deut 32:24 +; plural רְשָׁפִים Psa 78:48, construct ׳רִשְׁפֵ 76:4, רִשְׁפֵּי Song 8:6; suffix רְשֶׁפֶיהָ 8:6; —

> **Szakasz:** flame: ר׳ ⟦HELY⟧ Song 8:6 its flames (that is of אַהֲבָה, קִנְאָה) are flames of fire; בְּנֵי ר׳ Job 5:7 = sparks; ר׳ = pointed flame of lightning Psa 78:48 (|| בָּרָד); ר׳ קָ֑שֶׁת 76:4 Sharp flames of the bow, figurative for arrows.

> **A következő szakasz eleje:** 2 fire-bolt of יְ׳ bringing pestilence and death, Deut 32:24 (compare Dr; || קֶטֶב מְרִירִי), Hab 3:5 (|| דֶּבֶר).…

- A: `ר׳ אֵשׁ`
- B: `׳ר אֵשׁ`

**Versek (TAHOT):**

- Én 8:6: שִׂימֵנִי כַחוֹתָם עַל לִבֶּךָ כַּחוֹתָם עַל זְרוֹעֶךָ כִּי עַזָּה כַמָּוֶת אַהֲבָה קָשָׁה כִשְׁאוֹל קִנְאָה רְשָׁפֶיהָ רִשְׁפֵּי אֵשׁ שַׁלְהֶבֶתְ יָה
- Jób 5:7: כִּי אָדָם לְעָמָל יוּלָּד וּבְנֵי רֶשֶׁף יַגְבִּיהוּ עוּף

**Sefaria (tévedhet):** 48, cstr. רִשְׁפֵי 76:4, רִשְׁפֵּי Ct 8:6; sf. רְשָׁפֶיהָ v 6;— 1. flame: ר׳ ר׳ אֵשׁ Ct 8:6 its flames (sc. of אַהֲבָה, קִנְאָה) are flames of fire; בְּנֵי

## T43bd379380ae (H2428 חַ֫יִל)

> **Az előző szakasz vége:** …חַיִל גִּבּוֺרֵי מלחמה), 14:7; 16:7; 23:14 +; so usually Jeremiah: Jer 32:2; 34:1 +; frequently Ezekiel: Ezek 17:17; 27:10 +; Dan 11:7, 13, 25 (twice in verse); 11:26; = a band 1Sam 10:26 (ᵑ0, but see

> **Szakasz:** 2, adfin.); of train of Queen of Sheba ח׳ גדול 1Kin 10:2 2Chr 9:1; חֵיל כָּבֵד Isa 36:2 = 2Kin 18:17 a powerful army (on form compare Sta^§ 194 c); also (late) חֵיל הַצָּבָא 1Chr 20:1; 2Chr 26:13, חֵיל עָם Est 8:11; הֲמוֺן חֲיָלִים Dan 11:10; ⟦HELY⟧ 2Sam 24:2 = captain of the host, שָׂרֵי הח׳ 24:4; 24:4; שָׂרֵי הַחֲיָלִים captains of armies (bands, divisions) 1Kin 15:20 2Chr 16:4; 2Kin 25:23; Jer 40:7, 13; 41:11, 13, 16; 42:1, 8; 43:4-5,. פִּקּוּדֵי החִיל Num 31:14 (P). — חֵילוּ Ezek 32:31 omitted by B Hi Co: for חֵילֵךְ 27:11 read probably a proper name, of a location, compare Da; Co proposes חתלון (compare 47:15; 48:1), Hal^MÈl. Epigr. 1874, 69 חלך = Cilicia, see Lag^M i. 211.

> **A következő szakasz eleje:** חַ֫יִל noun masculine power, strength, army (see Biblical Hebrew II. חיל חול,); —…

- A: `׳שַׂר־הח`
- B: `שַׂר־הח׳`

**Versek (TAHOT):**

- 2Sám 24:2: וַיֹּאמֶר הַמֶּלֶךְ אֶל יוֹאָב שַׂר הַחַיִל אֲשֶׁר אִתּוֹ שׁוּט נָא בְּכָל שִׁבְטֵי יִשְׂרָאֵל מִדָּן וְעַד בְּאֵר שֶׁבַע וּפִקְדוּ אֶת הָעָם וְיָדַעְתִּי אֵת מִסְפַּר הָעָם
- Dán 11:10: וּבָנָיו יִתְגָּרוּ וְאָסְפוּ הֲמוֹן חֲיָלִים רַבִּים וּבָא בוֹא וְשָׁטַף וְעָבָר וְיָשֹׁב וְיִתְגָּרֶה עַד מָעֻזּוֹ
- Eszt 8:11: אֲשֶׁר נָתַן הַמֶּלֶךְ לַיְּהוּדִים אֲשֶׁר בְּכָל עִיר וָעִיר לְהִקָּהֵל וְלַעֲמֹד עַל נַפְשָׁם לְהַשְׁמִיד וְלַהֲרֹג וּלְאַבֵּד אֶת כָּל חֵיל עַם וּמְדִינָה הַצָּרִים אֹתָם טַף וְנָשִׁים וּשְׁלָלָם לָבוֹז
- 2Sám 24:4: וַיֶּחֱזַק דְּבַר הַמֶּלֶךְ אֶל יוֹאָב וְעַל שָׂרֵי הֶחָיִל וַיֵּצֵא יוֹאָב וְשָׂרֵי הַחַיִל לִפְנֵי הַמֶּלֶךְ לִפְקֹד אֶת הָעָם אֶת יִשְׂרָאֵל
- 2Krón 26:13: וְעַל יָדָם חֵיל צָבָא שְׁלֹשׁ מֵאוֹת אֶלֶף וְשִׁבְעַת אֲלָפִים וַחֲמֵשׁ מֵאוֹת עוֹשֵׂי מִלְחָמָה בְּכֹחַ חָיִל לַעְזֹר לַמֶּלֶךְ עַל הָאוֹיֵב
- 1Krón 20:1: וַיְהִי לְעֵת תְּשׁוּבַת הַשָּׁנָה לְעֵת צֵאת הַמְּלָכִים וַיִּנְהַג יוֹאָב אֶת חֵיל הַצָּבָא וַיַּשְׁחֵת אֶת אֶרֶץ בְּנֵי עַמּוֹן וַיָּבֹא וַיָּצַר אֶת רַבָּה וְדָוִיד יֹשֵׁב בִּירוּשָׁלִָם וַיַּךְ יוֹאָב אֶת רַבָּה וַיֶּהֶרְסֶהָ

**Sefaria (tévedhet):** 20:1 2 Ch 26:13, חֵיל עָם Est 8:11; הֲמוֹן חֲיָלִים Dn 11:10; שַׂר־הח׳ 2 S 24:2 captain of the host, שָׂרֵי הח׳ v 4, 4; שָׂרֵי

## T95a406968cb3 (H2362 חַוְרָן)

> **Az előző szakasz vége:** …H2362. Chavran

> **Szakasz:** חַוְרָן proper name, of a territory (meaning unknown; conjectures are: — black-land (as basaltic region); supported by black, dialect of Yemen, Maltzan^ZMG 1874, 230, and tokens of immigration from Yemen into Haurân, Wetzst in De^Job 2:598; ZKW 1884, 120; land of caves, Thes Hi-Sm, Porter^Dict. Bib., and hollow, GASm^Geogr. 552, who compare Hebrew חור hole; but this probably from III. חרר, and Arabic […], hollow, different from […]) — district southeast from Mt. Hermon, extending between Jaulan and Lejah, toward Syrian desert; only גְּבוּל חַוְרָ֑ן Ezek 47:16 compare דַּמֶּשֶׂק וּמִבֵּין חַוְשָרן מִבֵּין ⟦HELY⟧ = Assyrian Ḫaurani Dl^Pa 294; ᵐ5 Αυρανιτις, and so Jos^Ant. xiv. 10, 1 etc., Arabic […]. On this district see Wetzst^Hauran, (1860) and in De^Job 2. 597ff. Bd^Pal 195 ff. Schumacher^Across the Jordan, 1889; ZPV xii. 1889, 225 ff. (with map) GASm^Geogr. 552 f. 609 ff.

- A: `47:18;`
- B: `47:18; 47:18;`

**Versek (TAHOT):**

- Ez 47:18: וּפְאַת קָדִים מִבֵּין חַוְרָן וּמִבֵּין דַּמֶּשֶׂק וּמִבֵּין הַגִּלְעָד וּמִבֵּין אֶרֶץ יִשְׂרָאֵל הַיַּרְדֵּן מִגְּבוּל עַל הַיָּם הַקַּדְמוֹנִי תָּמֹדּוּ וְאֵת פְּאַת קָדִימָ ה
- Ez 47:16: חֲמָת בֵּרוֹתָה סִבְרַיִם אֲשֶׁר בֵּין גְּבוּל דַּמֶּשֶׂק וּבֵין גְּבוּל חֲמָת חָצֵר הַתִּיכוֹן אֲשֶׁר אֶל גְּבוּל חַוְרָן

**Sefaria (tévedhet):** desert; only גְּבוּל חַוְרָ֑ן Ez 47:16 cf. מִבֵּין חַוְרָ֥ן וּמִבֵּין דַּמֶּשֶׂק v 18; = Assyrian Ḫaurani DlPa 294; 𝔊 Αυρανιτις, and so JosAnt. xv. 10, 1 etc., Arabic حَوْرَان. On

## T5b74ac7b4660 (H7971 שָׁלַח)

> **Az előző szakasz vége:** …bic سَرَحَ (r = l), send forth, drive cattle to pasture, send messenger, etc., but then different √ for I. שֶׁלַךְ, Arabic […], weapon; Assyrian probably šalû (send, hurl?), whence tešlitu, command); —

> **Szakasz:** Perfect3masculine singular שׁ׳ Gen 42:4 2masculine singular suffix שְׁלַחְתָּ֑נִי Exod 5:22, etc.; Imperfect3masculine singular יִשְׁלַח Gen 3:22 +, 2 feminine plural תִּשְׁלַ֫חְנָה Ezek 23:40 (Judg 5:26 read תִּשְׁלָחֶנָּה? Ges § 47 k); Imperative masculine singular שְׁלַךְ 1Sam 20:31 +, masculine plural שְׁלָ֑חוּ 2Kin 2:17; Infinitive abs. שָׁל(וֺ)ךְַ Num 22:37 +; construct ⟦HELY⟧ 22:15 +, שְׁלַךְ Isa 58:9, suffix שָׁלְחֶ֑ךָ Gen 38:17 etc.; Participle act. שֹׁלֵךְַ Exod 9:14 +, etc.; שָׁלוּחַ 1Kin 14:6 +, etc., —

> **A következő szakasz eleje:** 1 send: human subject, especially…

- A: `שְׁלֹחַ`
- B: `שְׁלֹתַ`

**Versek (TAHOT):**

- 4Móz 22:15: וַיֹּסֶף עוֹד בָּלָק שְׁלֹחַ שָׂרִים רַבִּים וְנִכְבָּדִים מֵאֵלֶּה
- 4Móz 22:37: וַיֹּאמֶר בָּלָק אֶל בִּלְעָם הֲלֹא שָׁלֹחַ שָׁלַחְתִּי אֵלֶיךָ לִקְרֹא לָךְ לָמָּה לֹא הָלַכְתָּ אֵלָי הַאֻמְנָם לֹא אוּכַל כַּבְּדֶךָ
- Ézs 58:9: אָז תִּקְרָא וַיהוָה יַעֲנֶה תְּשַׁוַּע וְיֹאמַר הִנֵּנִי אִם תָּסִיר מִתּוֹכְךָ מוֹטָה שְׁלַח אֶצְבַּע וְדַבֶּר אָוֶן
- 1Móz 38:17: וַיֹּאמֶר אָנֹכִי אֲשַׁלַּח גְּדִי עִזִּים מִן הַצֹּאן וַתֹּאמֶר אִם תִּתֵּן עֵרָבוֹן עַד שָׁלְחֶךָ
- 2Kir 2:17: וַיִּפְצְרוּ בוֹ עַד בֹּשׁ וַיֹּאמֶר שְׁלָחוּ וַיִּשְׁלְחוּ חֲמִשִּׁים אִישׁ וַיְבַקְשׁוּ שְׁלֹשָׁה יָמִים וְלֹא מְצָאֻהוּ
- 2Móz 9:14: כִּי בַּפַּעַם הַזֹּאת אֲנִי שֹׁלֵחַ אֶת כָּל מַגֵּפֹתַי אֶל לִבְּךָ וּבַעֲבָדֶיךָ וּבְעַמֶּךָ בַּעֲבוּר תֵּדַע כִּי אֵין כָּמֹנִי בְּכָל הָאָרֶץ

**Sefaria (tévedhet):** mpl. שְׁלָ֑חוּ 2 K 2:17; Inf. abs. שָׁל(וֹ)חַ Nu 22:37 +; cstr. שְׁלֹחַ v 15 +, שְׁלַח Is 58:9, sf. שָׁלְחֶ֑ךָ Gn 38:17, etc.; Pt. act

## T801586bb9dac (H2063 זֹאת)

> **Az előző szakasz vége:** …עִם זֶה in spite of this Neh 5:18. — On זֶה אֵי which ? אֵי מִזֶּה whence ? לָזֹאת אֵי how ? see below אַי

> **Szakasz:** 2; and on ⟦HELY⟧

> **A következő szakasz eleje:** Note. — זֶה in 1Sam 17:34 (in many editions) is a typographical error (not a Kt) of Jacob b. Chayim's Rabbinic Bible of 1525 for שׂה sheep, which has been perpetuated hence in other subsequent editions…

- A: `הַלֵּזוּ הַלָּזֶה, הַלָּז,.`
- B: `הַלָּז, הַלָּזֶה, הַלֵּזוּ.`

**Versek (TAHOT):**

- 1Móz 2:23: וַיֹּאמֶר הָאָדָם זֹאת הַפַּעַם עֶצֶם מֵעֲצָמַי וּבָשָׂר מִבְּשָׂרִי לְזֹאת יִקָּרֵא אִשָּׁה כִּי מֵאִישׁ לֻקֳחָה זֹּאת
- 1Móz 3:13: וַיֹּאמֶר יְהוָה אֱלֹהִים לָאִשָּׁה מַה זֹּאת עָשִׂית וַתֹּאמֶר הָאִשָּׁה הַנָּחָשׁ הִשִּׁיאַנִי וָאֹכֵל
- 1Móz 3:14: וַיֹּאמֶר יְהֹוָה אֱלֹהִים אֶל הַנָּחָשׁ כִּי עָשִׂיתָ זֹּאת אָרוּר אַתָּה מִכָּל הַבְּהֵמָה וּמִכֹּל חַיַּת הַשָּׂדֶה עַל גְּחֹנְךָ תֵלֵךְ וְעָפָר תֹּאכַל כָּל יְמֵי חַיֶּיךָ
- 1Móz 9:12: וַיֹּאמֶר אֱלֹהִים זֹאת אוֹת הַבְּרִית אֲשֶׁר אֲנִי נֹתֵן בֵּינִי וּבֵינֵיכֶם וּבֵין כָּל נֶפֶשׁ חַיָּה אֲשֶׁר אִתְּכֶם לְדֹרֹת עוֹלָם
- 1Móz 9:17: וַיֹּאמֶר אֱלֹהִים אֶל נֹחַ זֹאת אוֹת הַבְּרִית אֲשֶׁר הֲקִמֹתִי בֵּינִי וּבֵין כָּל בָּשָׂר אֲשֶׁר עַל הָאָרֶץ
- 1Móz 12:7: וַיֵּרָא יְהוָה אֶל אַבְרָם וַיֹּאמֶר לְזַרְעֲךָ אֶתֵּן אֶת הָאָרֶץ הַזֹּאת וַיִּבֶן שָׁם מִזְבֵּחַ לַיהוָה הַנִּרְאֶה אֵלָיו

**Sefaria (tévedhet):** nincs

## T776c0f3ed2cd (H7781 שׁוּפָמִי)

> **Az előző szakasz vége:** …H7781. Shuphami

> **Szakasz:** שׁוּפָּמִי ⟦HELY⟧ of a people of foregoing, with article as collective noun Num 26:39.

- A: `adjective,`
- B: `adjecive,`

**Versek (TAHOT):**

- 4Móz 26:39: לִשְׁפוּפָם מִשְׁפַּחַת הַשּׁוּפָמִי לְחוּפָם מִשְׁפַּחַת הַחוּפָמִי

**Sefaria (tévedhet):** nincs

## T80ac6d84d0b6 (H7628 שְׁבִי)

> **Az előző szakasz vége:** …noun masculine whence] שְׁבִיָּה

> **Szakasz:** noun feminine captive (compare Rahlfs^עני u. ענר in Psalm 63); — שׁ׳ בַּת־צִיּוֺן Isa 52:2b (Bev^JPhII. xcii (1888) p.127 ingeniously, ׳וגו הַבַּת, שְׁבִי compare || שְׁבִי, v^a and, on {abbrev}הַבּ, Lam 2:13; read also שׁ׳ יְרוּשָׁלָ֑םִ v^a (for שְׁבִי) Oort Bu Du ⟦HELY⟧ Marti.

- A: `Che^HParticiple`
- B: `Che^Hpt`

**Versek (TAHOT):**

- Sir 2:13: מָה אֲעִידֵךְ מָה אֲדַמֶּה לָּךְ הַבַּת יְרוּשָׁלִַם מָה אַשְׁוֶה לָּךְ וַאֲנַחֲמֵךְ בְּתוּלַת בַּת צִיּוֹן כִּי גָדוֹל כַּיָּם שִׁבְרֵךְ מִי יִרְפָּא לָךְ

**Sefaria (tévedhet):** nincs

## T3bdcf199e8d2 (H6829 צָפוֹן)

> **Az előző szakasz vége:** …H6829. Tsaphon

> **Szakasz:** II. צָפוֺן proper name, of a location on east bank of Jordan, in tribe of Gad, צ׳ Josh 13:27 (Σαφαν[ων]), צָפ֫וֺנָה Judg 12:1 (βοῤρἇν, ᵐ5^L Σεφηνα); according to Talmud = modern Amateh, north of Jabbok, GFM Buhl^Geogr. 259 (who doubts); ⟦HELY⟧ appears Tel Amarna Wkl^No. 174.

- A: `‚apuna`
- B: `Ṣapuna`

**Versek (TAHOT):**

- Bír 12:1: וַיִּצָּעֵק אִישׁ אֶפְרַיִם וַיַּעֲבֹר צָפוֹנָ הוַיֹּאמְרוּ לְיִפְתָּח מַדּוּעַ עָבַרְתָּ לְהִלָּחֵם בִּבְנֵי עַמּוֹן וְלָנוּ לֹא קָרָאתָ לָלֶכֶת עִמָּךְ בֵּיתְךָ נִשְׂרֹף עָלֶיךָ בָּאֵשׁ

**Sefaria (tévedhet):** βοῤῥᾶν, 𝔊L Σεφηνα); according to Talm. = mod. Amateh, N. of Jabbok, GFM BuhlGeogr. 259 (who doubts); Ṣapuna appears TelAm WklNo. 174

## T2ebca1802f40 (H6960 קָוָה)

> **Az előző szakasz vége:** …II. [קָוָה] verb collect (Late Hebrew Hiph`il collect); —

> **Szakasz:** be collected, Perfect3plural וְנִקְווּ consecutive Jer 3:17 (of nations); Imperfect3masculine plural יִקָּווּ Gen 1:9 (P; of waters; both with אֶל location); so probably of ships (with ל person) Isa 60:9 (for יְקַוּוּ ᵑ0), see I. ⟦HELY⟧

> **A következő szakasz eleje:** Pi`el 1.…

- A: `קזה`
- B: `קוה`

**Versek (TAHOT):**

- Ézs 60:9: כִּי לִי אִיִּים יְקַוּוּ וָאֳנִיּוֹת תַּרְשִׁישׁ בָּרִאשֹׁנָה לְהָבִיא בָנַיִךְ מֵרָחוֹק כַּסְפָּם וּזְהָבָם אִתָּם לְשֵׁם יְהוָה אֱלֹהַיִךְ וְלִקְדוֹשׁ יִשְׂרָאֵל כִּי פֵאֲרָךְ
- 1Móz 1:9: וַיֹּאמֶר אֱלֹהִים יִקָּווּ הַמַּיִם מִתַּחַת הַשָּׁמַיִם אֶל מָקוֹם אֶחָד וְתֵרָאֶה הַיַּבָּשָׁה וַיְהִי כֵן

**Sefaria (tévedhet):** loc.); so prob. of ships (c. ל pers.) Is 60:9 (for MT יְקַוּוּ), v. I. קוה Pi. 1

## T8306052003ae (H8612 תֹּ֫פֶת)

> **Az előző szakasz vége:** …H8612. Topheth

> **Szakasz:** II. תֹּ֫פֶת proper name, of a location in valley of ⟦HELY⟧ south of Jerusalem (etymology doubtful, see GFM^Ency. Bib. MOLECH; RS^Semitic i. 357, 2nd ed. 372, 377 and others think Aramaic, = fire-place, compare שׁפת); — with article הַתּ׳ 2Kin 23:10 5t., article omitted Jer 7:32; 19:11-12, — place of sacrificing children 7:31, compare 7:32a 19:6 (compare 19:5), 2Kin 23:10; to become burial-place Jer 7:32b 19:11; in simile of desecrated city 19:12; 19:13 (מְקוֺם הַתּ׳); scene of a prophecy of Jeremiah, 19:14; — Ταφες, Ταφεθ (compare Lag^BN 78), ᵐ5^L^2Kin 23:10 Θαφφεθ. — See GFM^l.c. Salmond^Hast.DB TOPHET.

- A: `בֶּן־תִנֹּם,`
- B: `בֶּן־הִנֹּם,`

**Versek (TAHOT):**

- 2Kir 23:10: וְטִמֵּא אֶת הַתֹּפֶת אֲשֶׁר בְּגֵי בֶן הִנֹּם לְבִלְתִּי לְהַעֲבִיר אִישׁ אֶת בְּנוֹ וְאֶת בִּתּוֹ בָּאֵשׁ לַמֹּלֶךְ
- Jer 7:32: לָכֵן הִנֵּה יָמִים בָּאִים נְאֻם יְהוָה וְלֹא יֵאָמֵר עוֹד הַתֹּפֶת וְגֵיא בֶן הִנֹּם כִּי אִם גֵּיא הַהֲרֵגָה וְקָבְרוּ בְתֹפֶת מֵאֵין מָקוֹם
- Jer 19:11: וְאָמַרְתָּ אֲלֵיהֶם כֹּה אָמַר יְהוָה צְבָאוֹת כָּכָה אֶשְׁבֹּר אֶת הָעָם הַזֶּה וְאֶת הָעִיר הַזֹּאת כַּאֲשֶׁר יִשְׁבֹּר אֶת כְּלִי הַיּוֹצֵר אֲשֶׁר לֹא יוּכַל לְהֵרָפֵה עוֹד וּבְתֹפֶת יִקְבְּרוּ מֵאֵין מָקוֹם לִקְבּוֹר
- Jer 7:31: וּבָנוּ בָּמוֹת הַתֹּפֶת אֲשֶׁר בְּגֵיא בֶן הִנֹּם לִשְׂרֹף אֶת בְּנֵיהֶם וְאֶת בְּנֹתֵיהֶם בָּאֵשׁ אֲשֶׁר לֹא צִוִּיתִי וְלֹא עָלְתָה עַל לִבִּי
- Jer 19:6: לָכֵן הִנֵּה יָמִים בָּאִים נְאֻם יְהוָה וְלֹא יִקָּרֵא לַמָּקוֹם הַזֶּה עוֹד הַתֹּפֶת וְגֵיא בֶן הִנֹּם כִּי אִם גֵּיא הַהֲרֵגָה
- Jer 19:5: וּבָנוּ אֶת בָּמוֹת הַבַּעַל לִשְׂרֹף אֶת בְּנֵיהֶם בָּאֵשׁ עֹלוֹת לַבָּעַל אֲשֶׁר לֹא צִוִּיתִי וְלֹא דִבַּרְתִּי וְלֹא עָלְתָה עַל לִבִּי

**Sefaria (tévedhet):** nincs

## T4c405c4a5511 (H5404 נֶשֶׁר)

> **Az előző szakasz vége:** …H5404. nesher

> **Szakasz:** נֶשֶׁר noun masculine^Deut 32:11 griffon-vulture, eagle (Late Hebrew id.; Assyrian našru; נַשְׁרָא ᵑ7; Syriac ܢܶܫܪܳܐ Arabic نَسْرٌ vulture (Lane^2780), vulgar Ethiopic Di^641; Sabean נסר proper name, of deity, and ביתן נסר DHM^ZMG. xxix (1875), 600; xxxvii (1883), 356); — absolute נ׳ Hosea 8:1 +; נָָֽשֶׁר Deut 28:49 +; plural נְשָׁרִים 2Sam 1:23 +, construct נִשְׁרֵי Lam 4:19; — sometimes (perhaps not always) the griffon-vulture (Tristr^NHB 172 ff. Dr^Deut 14:12 Now^Archi i. 84 Lane^2780), Micah 1:16 (bald, in simile) flying swiftly to prey Hab 1:8; Job 9:26, compare Prov 30:17 (בְּנֵי־נ׳), unclean Lev 11:13; Deut 14:12; soaring Job 39:27, also in simile Prov 23:5; Isa 40:31; Obadiah 4, building nest high Jer 49:16 (compare also Job 39:27); as swift also 2Sam 1:23, especially of Babylonian and Assyr. invader Jer 4:13; Lam 4:19, compare Hosea 8:1; Deut 28:49; Jer 48:40; 49:22 (all in comparisons), הַנֶּשֶׁר הַגָּדוֺל Ezek 17:3 (figurative of Nebuch.), 17:7 (figurative of king of Egypt); leaving no trace of flight Prov 30:19; as renewing youth (by moulting) Psa 103:5; as training and supporting its young Exod 19:4 (E), Deut 32:11 (song); ⟦HELY⟧ נ׳ of cherubim in vision Ezek 1:10; 10:4. — Only Micah 1:16 seems to compel reference to vulture (on eating fresh carrion by eagles see references in Di^Lev 11:13), and נ׳ may be a more comprehensive word, including both vulture and eagle.

- A: `פְּני`
- B: `פְּנֵי`

**Versek (TAHOT):**

- 5Móz 32:11: כְּנֶשֶׁר יָעִיר קִנּוֹ עַל גּוֹזָלָיו יְרַחֵף יִפְרֹשׂ כְּנָפָיו יִקָּחֵהוּ יִשָּׂאֵהוּ עַל אֶבְרָתוֹ
- 2Móz 19:4: אַתֶּם רְאִיתֶם אֲשֶׁר עָשִׂיתִי לְמִצְרָיִם וָאֶשָּׂא אֶתְכֶם עַל כַּנְפֵי נְשָׁרִים וָאָבִא אֶתְכֶם אֵלָי
- Ez 1:10: וּדְמוּת פְּנֵיהֶם פְּנֵי אָדָם וּפְנֵי אַרְיֵה אֶל הַיָּמִין לְאַרְבַּעְתָּם וּפְנֵי שׁוֹר מֵהַשְּׂמֹאול לְאַרְבַּעְתָּן וּפְנֵי נֶשֶׁר לְאַרְבַּעְתָּן
- Ez 10:4: וַיָּרָם כְּבוֹד יְהוָה מֵעַל הַכְּרוּב עַל מִפְתַּן הַבָּיִת וַיִּמָּלֵא הַבַּיִת אֶת הֶעָנָן וְהֶחָצֵר מָלְאָה אֶת נֹגַהּ כְּבוֹד יְהוָה
- Mik 1:16: קָרְחִי וָגֹזִּי עַל בְּנֵי תַּעֲנוּגָיִךְ הַרְחִבִי קָרְחָתֵךְ כַּנֶּשֶׁר כִּי גָלוּ מִמֵּךְ
- Zsolt 103:5: הַמַּשְׂבִּיַע בַּטּוֹב עֶדְיֵךְ תִּתְחַדֵּשׁ כַּנֶּשֶׁר נְעוּרָיְכִי

**Sefaria (tévedhet):** 103:5; as training and supporting its young Ex 19:4 (E), Dt 32:11 (song); פְּנֵי נ׳ of cherubim in vision Ez 1:10; 10:4.—Only Mi 1:16

## T640d3ed9b336 (H2945 טַף)

> **Az előző szakasz vége:** …H2945. taph

> **Szakasz:** טַף noun masculine collective children (as going with quick, tripping steps; Ethiopic […] Di^1251) — טַף Jer 41:16 11t.; טָ֑ף 40:7 5t.; suffix טַפֵּנוּ Gen 43:8 5t.; טַפְּכֶם 45:19 10t.; טַפָּם 34:29 6t.; never construct and never plural (in 47:24 omitted by ᵐ5, compare Di); — children, little ones, 34:29 (E) + 18 t. J E (Genesis Exodus Numbers), also Deut 1:39 8t. D (including Josh 1:14; 8:35); P only Num 31:9, 17, 18, where note זָכָר בַּטָּ֑ף 31:17 = young boys, and הַטַף בַּנָּשִׁים 31:18 = young girls; also Judg 18:21; 21:10; 2Sam 15:22; Jer 40:7; 41:16; 43:6; Ezek 9:6; 2Chr 20:13; 31:18; Ezra 8:21; Est 3:13; 8:11; the words מְתִים וְנָשִׁים וְהַטָ֑ף Deut 2:34; 3:6 including all inhabitants; so אֲנָשִׁים וְהַנָּשִׁים וְהַטָּף 31:12; Jer 40:7; 43:6; טַף distinguished from בָּחוּר וּבְּתוּלָה Ezek 9:6; also from ⟦HELY⟧ 20:13, and from בְנֵיהֶם וּבְנוֺתֵיהֶם31:18. **Note that the word includes (or implies) women as well as children, in following: Gen 47:12; Exod 12:37 (E), 10:10; 10:24 (J), Num 32:16; 32:17 (J E; compare Di on 32:26).

- A: `בְּנֵיהֶם2Chr`
- B: `בְּנֵיהֶם 2Chr`

**Versek (TAHOT):**

- 2Krón 20:13: וְכָל יְהוּדָה עֹמְדִים לִפְנֵי יְהוָה גַּם טַפָּם נְשֵׁיהֶם וּבְנֵיהֶם
- Ez 9:6: זָקֵן בָּחוּר וּבְתוּלָה וְטַף וְנָשִׁים תַּהַרְגוּ לְמַשְׁחִית וְעַל כָּל אִישׁ אֲשֶׁר עָלָיו הַתָּו אַל תִּגַּשׁוּ וּמִמִּקְדָּשִׁי תָּחֵלּוּ וַיָּחֵלּוּ בָּאֲנָשִׁים הַזְּקֵנִים אֲשֶׁר לִפְנֵי הַבָּיִת
- 2Krón 31:18: וּלְהִתְיַחֵשׂ בְּכָל טַפָּם נְשֵׁיהֶם וּבְנֵיהֶם וּבְנוֹתֵיהֶם לְכָל קָהָל כִּי בֶאֱמוּנָתָם יִתְקַדְּשׁוּ קֹדֶשׁ
- Jer 43:6: אֶת הַגְּבָרִים וְאֶת הַנָּשִׁים וְאֶת הַטַּף וְאֶת בְּנוֹת הַמֶּלֶךְ וְאֵת כָּל הַנֶּפֶשׁ אֲשֶׁר הִנִּיחַ נְבוּזַרְאֲדָן רַב טַבָּחִים אֶת גְּדַלְיָהוּ בֶּן אֲחִיקָם בֶּן שָׁפָן וְאֵת יִרְמְיָהוּ הַנָּבִיא וְאֶת בָּרוּךְ בֶּן נֵרִיָּהוּ
- Jer 40:7: וַיִּשְׁמְעוּ כָל שָׂרֵי הַחֲיָלִים אֲשֶׁר בַּשָּׂדֶה הֵמָּה וְאַנְשֵׁיהֶם כִּי הִפְקִיד מֶלֶךְ בָּבֶל אֶת גְּדַלְיָהוּ בֶן אֲחִיקָם בָּאָרֶץ וְכִי הִפְקִיד אִתּוֹ אֲנָשִׁים וְנָשִׁים וָטָף וּמִדַּלַּת הָאָרֶץ מֵאֲשֶׁר לֹא הָגְלוּ בָּבֶלָ ה
- 5Móz 31:12: הַקְהֵל אֶת הָעָם הָאֲנָשִׁים וְהַנָּשִׁים וְהַטַּף וְגֵרְךָ אֲשֶׁר בִּשְׁעָרֶיךָ לְמַעַן יִשְׁמְעוּ וּלְמַעַן יִלְמְדוּ וְיָרְאוּ אֶת יְהוָה אֱלֹהֵיכֶם וְשָׁמְרוּ לַעֲשׂוֹת אֶת כָּל דִּבְרֵי הַתּוֹרָה הַזֹּאת

**Sefaria (tévedhet):** 12 Je 40:7; 43:6; טַף distinguished from בָּחוּר וּבְתוּלָה Ez 9:6; also from בְּנֵיהֶם 2 Ch 20:13, and from בְּנֵיהֶם וּבְנוֹתֵיהֶם 2 Ch 31:18. Note that the word

## T9bfe2814c693 (H4445 מִלכֹּם)

> **Az előző szakasz vége:** …מַלְכָּם proper name, masculine a Benjamite 1Chr 8:9. ᵐ5 B Μελχας, A Μελχαμ, ᵐ5^L Μελχομ. On Jer 49:1, 3; Zeph 1:5 see מִלְכֹּם.

> **Szakasz:** מִלְכֹּם proper name, of a divinity Milcom, god of Ammonites (compare RS^Semitic i. 67) — מ׳ שִׁקֻּץ עַמֹּנִים 1Kin 11:5 (|| עַשְׁתֹּרֶת); compare מ׳ אֱלֹהֵי בְנֵי עַמּוֺן 11:33 (|| ⟦HELY⟧ so read also (for מֹלֶךְ ᵑ0) 11:7 (|| כְּמוֺשׁ); מ׳ תּוֺעֲבַת בְּנֵי־עַמּוֺן 2Kin 23:13 (|| as 1Kin 11:33); read מִלְכֹּם also for מַלְכָּם Jer 49:1, 3(ᵐ5 Μελχολ, Μελχομ), compare Gie, and Zeph 1:5 (ᵑ9 ᵑ6, compare Now), probably 2Sam 12:30 = 1Chr 20:2 (see מֶלֶךְ 5d), and perhaps Amos 1:15 (whence Jer 49:3; compare Dr Now; — not We GASm).

- A: `׳ע + כְּמוֺשׁ),`
- B: `ע׳ + כְּמוֺשׁ),`

**Versek (TAHOT):**

- 1Kir 11:33: יַעַן אֲשֶׁר עֲזָבוּנִי וַיִּשְׁתַּחֲווּ לְעַשְׁתֹּרֶת אֱלֹהֵי צִדֹנִין לִכְמוֹשׁ אֱלֹהֵי מוֹאָב וּלְמִלְכֹּם אֱלֹהֵי בְנֵי עַמּוֹן וְלֹא הָלְכוּ בִדְרָכַי לַעֲשׂוֹת הַיָּשָׁר בְּעֵינַי וְחֻקֹּתַי וּמִשְׁפָּטַי כְּדָוִד אָבִיו
- 1Kir 11:7: אָז יִבְנֶה שְׁלֹמֹה בָּמָה לִכְמוֹשׁ שִׁקֻּץ מוֹאָב בָּהָר אֲשֶׁר עַל פְּנֵי יְרוּשָׁלִָם וּלְמֹלֶךְ שִׁקֻּץ בְּנֵי עַמּוֹן
- 1Kir 11:5: וַיֵּלֶךְ שְׁלֹמֹה אַחֲרֵי עַשְׁתֹּרֶת אֱלֹהֵי צִדֹנִים וְאַחֲרֵי מִלְכֹּם שִׁקֻּץ עַמֹּנִים
- 2Kir 23:13: וְאֶת הַבָּמוֹת אֲשֶׁר עַל פְּנֵי יְרוּשָׁלִַם אֲשֶׁר מִימִין לְהַר הַמַּשְׁחִית אֲשֶׁר בָּנָה שְׁלֹמֹה מֶלֶךְ יִשְׂרָאֵל לְעַשְׁתֹּרֶת שִׁקֻּץ צִידֹנִים וְלִכְמוֹשׁ שִׁקֻּץ מוֹאָב וּלְמִלְכֹּם תּוֹעֲבַת בְּנֵי עַמּוֹן טִמֵּא הַמֶּלֶךְ

**Sefaria (tévedhet):** שִׁקֻּץ עַמֹּנִים 1 K 11:5 (‖ עַשְׁתֹּרֶת); cf. מ׳ אֱלֹהֵי בְנֵי עַמּוֹן v 33 (‖ ע׳ + כְּמוֹשׁ), so read also (for MT מֹלָךְ v 7 (‖ כְּמוֹשׁ); מ׳ תּוֹעֲבַת בְּנֵי־עַמּוֹן 2 K 23

## T803adeebb82a (H2418 חֲיָא)

> **Az előző szakasz vége:** …H2418. chaya

> **Szakasz:** [חֲיָא] verb live (see Biblical Hebrew ⟦HELY⟧ —

> **A következő szakasz eleje:** Pe`al Imperative לְעָֽלְמִין חֱיִי live for ever! Dan 2:4; 3:9; 5:10; 6:7, 22.…

- A: `חָיָה);`
- B: `תָיָה);`

**Versek (TAHOT):**

- Dán 2:4: וַיְדַבְּרוּ הַכַּשְׂדִּים לַמֶּלֶךְ אֲרָמִית מַלְכָּ אלְעָלְמִין חֱיִי אֱמַר חֶלְמָ אלְעַבְדָךְ וּפִשְׁרָ אנְחַוֵּא
- Dán 3:9: עֲנוֹ וְאָמְרִין לִנְבוּכַדְנֶצַּר מַלְכָּ אמַלְכָּ אלְעָלְמִין חֱיִי
- Dán 5:10: מַלְכְּתָ אלָקֳבֵל מִלֵּי מַלְכָּ אוְרַבְרְבָנוֹהִי לְבֵית מִשְׁתְּיָ אעַלַּת עֲנָת מַלְכְּתָ אוַאֲמֶרֶת מַלְכָּ אלְעָלְמִין חֱיִי אַל יְבַהֲלוּךְ רַעְיוֹנָךְ וְזִיוָיךְ אַל יִשְׁתַּנּוֹ
- Dán 5:19: וּמִן רְבוּתָ אדִּי יְהַב לֵהּ כֹּל עַמְמַיָּ אאֻמַיָּ אוְלִשָּׁנַיָּ אהֲווֹ זָיְעִין וְדָחֲלִין מִן קֳדָמוֹהִי דִּי הֲוָה צָבֵא הֲוָא קָטֵל וְדִי הֲוָה צָבֵא הֲוָה מַחֵא וְדִי הֲוָה צָבֵא הֲוָה מָרִים וְדִי הֲוָה צָבֵא הֲוָה מַשְׁפִּיל
- Dán 6:6: אֱדַיִן סָרְכַיָּ אוַאֲחַשְׁדַּרְפְּנַיָּ אאִלֵּן הַרְגִּשׁוּ עַל מַלְכָּ אוְכֵן אָמְרִין לֵהּ דָּרְיָוֶשׁ מַלְכָּ אלְעָלְמִין חֱיִי
- Dán 6:21: אֱדַיִן דָּנִיֶּאל עִם מַלְכָּ אמַלִּל מַלְכָּ אלְעָלְמִין חֱיִי

**Sefaria (tévedhet):** חֲיָא vb. live (v. BH חָיָה);— Pe. Imv. לְעָֽלְמִין חֱיִי live for ever! Dn 2:4; 3:9; 5:10

## T109008576eb6 (H3368 יָקָר)

> **Az előző szakasz vége:** …c); prized, of חסד י׳ Psa 36:8; = substantive בְּנוֺת מְלָכִים בְּיִקְּרותֶ֑יךָ 45:10 king's daughters are among thy precious ( = dear) ones.

> **Szakasz:** אֶבֶן יְקָרָה collective precious stones, jewels 2Sam 12:30 = 1Chr 20:2; 1Kin 10:2, 10; 10:11 2Chr 9:1, 9, 10; 1Chr 29:3; 2Chr 3:6; 32:27; Ezek 27:22; 28:13 (list of precious stones follows), Dan 11:38; so also Lam 4:2, read אַבְנֵי צִיּוֺן הַיְקָרִים (for ⟦HELY⟧ ᵑ0), see VB; שֹׁהַם יָקָר Job 28:16 (see also Prov 3:15 below b).

> **A következő szakasz eleje:** 2 rare, 1Sam 3:1 (compare √ Hiph`il Isa 13:12).…

- A: `וגו ׳בְּנֵי`
- B: `בְּנֵי וגו׳`

**Versek (TAHOT):**

- Jób 28:16: לֹא תְסֻלֶּה בְּכֶתֶם אוֹפִיר בְּשֹׁהַם יָקָר וְסַפִּיר
- Sir 4:2: בְּנֵי צִיּוֹן הַיְקָרִים הַמְסֻלָּאִים בַּפָּז אֵיכָה נֶחְשְׁבוּ לְנִבְלֵי חֶרֶשׂ מַעֲשֵׂה יְדֵי יוֹצֵר
- Péld 3:15: יְקָרָה הִיא מִפְּנִינִים וְכָל חֲפָצֶיךָ לֹא יִשְׁווּ בָהּ
- Dán 11:38: וְלֶאֱלֹהַּ מָעֻזִּים עַל כַּנּוֹ יְכַבֵּד וְלֶאֱלוֹהַּ אֲשֶׁר לֹא יְדָעֻהוּ אֲבֹתָיו יְכַבֵּד בְּזָהָב וּבְכֶסֶף וּבְאֶבֶן יְקָרָה וּבַחֲמֻדוֹת
- Ez 28:13: בְּעֵדֶן גַּן אֱלֹהִים הָיִיתָ כָּל אֶבֶן יְקָרָה מְסֻכָתֶךָ אֹדֶם פִּטְדָה וְיָהֲלֹם תַּרְשִׁישׁ שֹׁהַם וְיָשְׁפֵה סַפִּיר נֹפֶךְ וּבָרְקַת וְזָהָב מְלֶאכֶת תֻּפֶּיךָ וּנְקָבֶיךָ בָּךְ בְּיוֹם הִבָּרַאֲךָ כּוֹנָנוּ
- Ez 27:22: רֹכְלֵי שְׁבָא וְרַעְמָה הֵמָּה רֹכְלָיִךְ בְּרֹאשׁ כָּל בֹּשֶׂם וּבְכָל אֶבֶן יְקָרָה וְזָהָב נָתְנוּ עִזְבוֹנָיִךְ

**Sefaria (tévedhet):** precious stones follows), Dn 11:38; so also La 4:2, read אַבְנֵי צִיּוֹן הַיְקָרִים (for MT בְּנֵי וגו׳), see VB; שֹׁהַם יָקָר Jb 28:16 (v. also Pr 3:15 sub

## T140ed36ce98e (H5971 עַם)

> **Az előző szakasz vége:** …בַּת־עַמִּי = people personified Isa 22:4; Jer 4:11 7t. Jeremiah + 6:14 (van d. H.; omit בַּת Baer Gi), Lam 2:11; 3:48; 4:3, 6, 10; בְּתוּלַת בַּת־עַמִּי Jer 14:17.

> **Szakasz:** designations of Israel are: ⟦HELY⟧ Deut 7:6 3t., ע׳ קְדוֺשִׁים Dan 8:24, ע׳ (ה)קֹדֶשׁ Isa 62:12; 63:18; Dan 12:7; ע׳ סְגֻלָּה Deut 7:6; 14:2; 26:18.

> **A következő szakasz eleje:** h. of foreign (non-Israel) peoples: ע׳ נָכְרִי Exod 21:8 (E), ע׳ אַחֵר Deut 28:32, and especially from language, ע׳ עִמְקֵי שָׂפָה Ezek 3:5 compare 3:6, כִּלְשׁוֺן עַם וָעָם Neh 13:24 compare Est 1:22 (…

- A: `עַם־קָרוֺשׁ`
- B: `עַם־קָדוֺשׁ`

**Versek (TAHOT):**

- 5Móz 7:6: כִּי עַם קָדוֹשׁ אַתָּה לַיהוָה אֱלֹהֶיךָ בְּךָ בָּחַר יְהוָה אֱלֹהֶיךָ לִהְיוֹת לוֹ לְעַם סְגֻלָּה מִכֹּל הָעַמִּים אֲשֶׁר עַל פְּנֵי הָאֲדָמָה
- Dán 8:24: וְעָצַם כֹּחוֹ וְלֹא בְכֹחוֹ וְנִפְלָאוֹת יַשְׁחִית וְהִצְלִיחַ וְעָשָׂה וְהִשְׁחִית עֲצוּמִים וְעַם קְדֹשִׁים
- Ézs 62:12: וְקָרְאוּ לָהֶם עַם הַקֹּדֶשׁ גְּאוּלֵי יְהוָה וְלָךְ יִקָּרֵא דְרוּשָׁה עִיר לֹא נֶעֱזָבָה
- Ézs 63:18: לַמִּצְעָר יָרְשׁוּ עַם קָדְשֶׁךָ צָרֵינוּ בּוֹסְסוּ מִקְדָּשֶׁךָ
- Dán 12:7: וָאֶשְׁמַע אֶת הָאִישׁ לְבוּשׁ הַבַּדִּים אֲשֶׁר מִמַּעַל לְמֵימֵי הַיְאֹר וַיָּרֶם יְמִינוֹ וּשְׂמֹאלוֹ אֶל הַשָּׁמַיִם וַיִּשָּׁבַע בְּחֵי הָעוֹלָם כִּי לְמוֹעֵד מוֹעֲדִים וָחֵצִי וּכְכַלּוֹת נַפֵּץ יַד עַם קֹדֶשׁ תִּכְלֶינָה כָל אֵלֶּה
- 5Móz 14:2: כִּי עַם קָדוֹשׁ אַתָּה לַיהוָה אֱלֹהֶיךָ וּבְךָ בָּחַר יְהוָה לִהְיוֹת לוֹ לְעַם סְגֻלָּה מִכֹּל הָעַמִּים אֲשֶׁר עַל פְּנֵי הָאֲדָמָה

**Sefaria (tévedhet):** 3, 6, 10; בְּתוּלַת בַּת־עַמִּי Je 14:17. g. designations of Isr. are: עַם־קָדוֹשׁ Dt 7:6 + 3 times, ע׳ קְדוֹשִׁים Dn 8:24, ע׳ (ה)קֹדֶשׁ Is 62:12

## T2ff9420870d1 (H7903 שְׁכֹ֫בֶת)

> **Az előző szakasz vége:** …[שְׁכֹ֫בֶת Lag^BN 179 Ba^NB 144]

> **Szakasz:** noun feminine copulation; — suffix, all with ׃נָהַן אֶת־שְׁכָבְתּוֺ וַיִּתֵּן Num 5:20 (P; בְּ feminine); לֹא תִתֵּן שְׁכָבְתְּךָ לְזָ֑רַע Lev 18:20 (אֶל feminine), ⟦HELY⟧ Leviticus 18:23, compare 20:15 (all H).

- A: `שׁ תִתֵּן לֹא ׳בְּכָלבְּֿהֵמָה`
- B: `בְּכָל־בְּהֵמָה לֹא תִתֵּן שׁ׳`

**Versek (TAHOT):**

- 3Móz 18:23: וּבְכָל בְּהֵמָה לֹא תִתֵּן שְׁכָבְתְּךָ לְטָמְאָה בָהּ וְאִשָּׁה לֹא תַעֲמֹד לִפְנֵי בְהֵמָה לְרִבְעָהּ תֶּבֶל הוּא
- 3Móz 18:20: וְאֶל אֵשֶׁת עֲמִיתְךָ לֹא תִתֵּן שְׁכָבְתְּךָ לְזָרַע לְטָמְאָה בָהּ
- 3Móz 20:15: וְאִישׁ אֲשֶׁר יִתֵּן שְׁכָבְתּוֹ בִּבְהֵמָה מוֹת יוּמָת וְאֶת הַבְּהֵמָה תַּהֲרֹגוּ
- 4Móz 5:20: וְאַתְּ כִּי שָׂטִית תַּחַת אִישֵׁךְ וְכִי נִטְמֵאת וַיִּתֵּן אִישׁ בָּךְ אֶת שְׁכָבְתּוֹ מִבַּלְעֲדֵי אִישֵׁךְ

**Sefaria (tévedhet):** nincs

## T7f9d61dcda31 (H3615 כָּלָה)

> **Az előző szakasz vége:** …ֹתַי בְּחֵקִי Job 19:27; so also 2Sam 13:39 where read וַתֵּכֶל רוּחַ הַמֶּלֶךְ (for הַמּ דָּוִד ׳וַתְּכַל ᵑ0) and the spirit of the king pined to go forth unto Absalom, compare ᵐ5^L We Klo Dr Kit Bu.

> **Szakasz:** come to an end, vanish = perish, be destroyed, by י׳s judgment Isa 1:28 (|| שֶׁבֶר), 16:4 (|| תָּמַם אָפֵס,), 29:20 (|| נִכְרַת אָפֵס,), 31:3 (|| ⟦HELY⟧ וּבַחֶרֶב וּבָרָעָב יִכְלוּ Jer 16:4, compare 44:27 (|| תָּמַם), Ezek 5:12 (|| מוּת, נָפַל), 13:14; Mal 3:6; Psa 37:20 (twice in verse); (|| אבד), Job 4:9 (|| id.), Psa 71:13 (|| בּוֺשׁ); hyperbole, of severe discipline 39:11; 90:7 (|| נבהל); of prosperity of a people Isa 21:16; שֵׁבֶט עֶבְרָתוֺ יִכְלֶה Prov 22:8 the rod of his wrath perishes (> Ew and others is accomplished, of God's wrath). — Dan 12:7 read perhaps קֹדֶשׁ עַם נֹפֵץ יַד וְכִכְלוֺת and when the power of the shatterer of the holy people should come to an end, so Bev after ᵐ5 (for difficult יַד־עַם־קֹדֶשׁ נַפֵּץ וּכְכַלּוֺת ᵑ0) .

> **A következő szakasz eleje:** Pi`el Perfect כִּלָּה Gen 18:33 +, כִּלָּא Prov 16:30 Baer (van d. H כִּלָּה), suffix כִּלָּנוּ 2Sam 21:5, כִּלָּם Lam 2:22; 3feminine singular וְכִלְּתָה consecutive Hosea 11:6, suffix וְכִ֫לַּתּוּ c…

- A: `נפל כשׁל,),`
- B: `כשׁל, נפל),`

**Versek (TAHOT):**

- Ézs 31:3: וּמִצְרַיִם אָדָם וְלֹא אֵל וְסוּסֵיהֶם בָּשָׂר וְלֹא רוּחַ וַיהוָה יַטֶּה יָדוֹ וְכָשַׁל עוֹזֵר וְנָפַל עָזֻר וְיַחְדָּו כֻּלָּם יִכְלָיוּ ן
- Jer 16:4: מְמוֹתֵי תַחֲלֻאִים יָמֻתוּ לֹא יִסָּפְדוּ וְלֹא יִקָּבֵרוּ לְדֹמֶן עַל פְּנֵי הָאֲדָמָה יִהְיוּ וּבַחֶרֶב וּבָרָעָב יִכְלוּ וְהָיְתָה נִבְלָתָם לְמַאֲכָל לְעוֹף הַשָּׁמַיִם וּלְבֶהֱמַת הָאָרֶץ
- Ézs 29:20: כִּי אָפֵס עָרִיץ וְכָלָה לֵץ וְנִכְרְתוּ כָּל שֹׁקְדֵי אָוֶן
- Jer 44:27: הִנְנִי שֹׁקֵד עֲלֵיהֶם לְרָעָה וְלֹא לְטוֹבָה וְתַמּוּ כָל אִישׁ יְהוּדָה אֲשֶׁר בְּאֶרֶץ מִצְרַיִם בַּחֶרֶב וּבָרָעָב עַד כְּלוֹתָם
- Ézs 16:4: יָגוּרוּ בָךְ נִדָּחַי מוֹאָב הֱוִי סֵתֶר לָמוֹ מִפְּנֵי שׁוֹדֵד כִּי אָפֵס הַמֵּץ כָּלָה שֹׁד תַּמּוּ רֹמֵס מִן הָאָרֶץ
- Ez 5:12: שְׁלִשִׁתֵיךְ בַּדֶּבֶר יָמוּתוּ וּבָרָעָב יִכְלוּ בְתוֹכֵךְ וְהַשְּׁלִשִׁית בַּחֶרֶב יִפְּלוּ סְבִיבוֹתָיִךְ וְהַשְּׁלִישִׁית לְכָל רוּחַ אֱזָרֶה וְחֶרֶב אָרִיק אַחֲרֵיהֶם

**Sefaria (tévedhet):** s judgment Is 1:28 (‖ שֶׁבֶר), 16:4 (‖ אָפֵם, תָּמַם), 29:20 (‖ אָפֵם, נִכְרַת), 31:3 (‖ כשׁל, נפל), וּבַחֶרֶב וּבָרָעָב יִכְלוּ Je 16:4, cf. 44:27 (‖ תָּמַם), Ez 5:12 (‖ מוּת

## T9f36ce669c36 (H5140 נָזַל)

> **Az előző szakasz vége:** …distil, of spices בְּשָׂמִים Song 4:16; figurative of words, like dew Deut 32:2 (|| ערף).

> **Szakasz:** Perfect ⟦HELY⟧ Isa 48:21 cause to flow, water from rock (|| זוב). — See also I. זלל.

> **A következő szakasz eleje:** נזם (√ of following; meaning unknown).…

- A: `lyZIhi`
- B: `הִזִּיל`

**Versek (TAHOT):**

- Ézs 48:21: וְלֹא צָמְאוּ בָּחֳרָבוֹת הוֹלִיכָם מַיִם מִצּוּר הִזִּיל לָמוֹ וַיִּבְקַע צוּר וַיָּזֻבוּ מָיִם

**Sefaria (tévedhet):** Ct 4:16; fig. of words, like dew Dt 32:2 (‖ ערף). Hiph. Pf. הִזִּיל Is 48:21 cause to flow, water from rock (‖ זוב).—Vid. also I. זלל

## T40afd5f0950e (H0406 אִכָּר)

> **Az előző szakasz vége:** …H406. ikkar

> **Szakasz:** אִכָּר noun masculine^Joel 1:11 ploughman, husband-man (Arabic […], Aramaic […], ⟦HELY⟧ compare Mishna) א׳ singular absolute Jer 51:23 (+ וְצִמְדּוֺ) Amos 5:16; plural אִכָּרִים Jer 14:4; 31:24 (|| וְנָָֽסְעוּ בָעֵדֶר) 2Chr 26:10 (|| כֹּרְמִים) Joel 1:11 (|| id.,), אִכָּרֵיכֶם Isa 61:5 (|| id.)

> **A következő szakasz eleje:** אַכְשָׁף see כשׁף.…

- A: `אִיבָּרָא,`
- B: `אִיכָּרָא,`

**Versek (TAHOT):**

- Jer 51:23: וְנִפַּצְתִּי בְךָ רֹעֶה וְעֶדְרוֹ וְנִפַּצְתִּי בְךָ אִכָּר וְצִמְדּוֹ וְנִפַּצְתִּי בְךָ פַּחוֹת וּסְגָנִים
- Jóel 1:11: הֹבִישׁוּ אִכָּרִים הֵילִילוּ כֹּרְמִים עַל חִטָּה וְעַל שְׂעֹרָה כִּי אָבַד קְצִיר שָׂדֶה
- Ámós 5:16: לָכֵן כֹּה אָמַר יְהוָה אֱלֹהֵי צְבָאוֹת אֲדֹנָי בְּכָל רְחֹבוֹת מִסְפֵּד וּבְכָל חוּצוֹת יֹאמְרוּ הוֹ הוֹ וְקָרְאוּ אִכָּר אֶל אֵבֶל וּמִסְפֵּד אֶל יוֹדְעֵי נֶהִי
- Jer 14:4: בַּעֲבוּר הָאֲדָמָה חַתָּה כִּי לֹא הָיָה גֶשֶׁם בָּאָרֶץ בֹּשׁוּ אִכָּרִים חָפוּ רֹאשָׁם
- Jer 31:24: וְיָשְׁבוּ בָהּ יְהוּדָה וְכָל עָרָיו יַחְדָּו אִכָּרִים וְנָסְעוּ בַּעֵדֶר

**Sefaria (tévedhet):** nincs

## Ta3b7f5c7ba89 (H6029 עָנַד)

> **Az előző szakasz vége:** …[עָנַד] verb bind around, upon (compare Arabic […] turn aside from way; Syriac […] defecit, defuit; compare also עִמָּדִי (for עִמִּי)); —

> **Szakasz:** Imperfect1singular ⟦HELY⟧ לִי Job 31:36 (object garland, in figure); Imperative suffix עָנְדֵם Prov 6:21 (figurative; || קָשַׁר).

- A: `אֶעֶנְרֶנּוּ`
- B: `אֶעֶנְדֶנּוּ`

**Versek (TAHOT):**

- Jób 31:36: אִם לֹא עַל שִׁכְמִי אֶשָּׂאֶנּוּ אֶעֶנְדֶנּוּ עֲטָרוֹת לִי
- Péld 6:21: קָשְׁרֵם עַל לִבְּךָ תָמִיד עָנְדֵם עַל גַּרְגְּרֹתֶךָ

**Sefaria (tévedhet):** nincs

## Tcb0277ddaa6d (H7130 קֶ֫רֶב)

> **Az előző szakasz vége:** …|| בְּמֵעָיו), compare Isa 19:1 (of nation personified) into his body Psa 109:18 (simile); as seat of life (וַ)תָּשָׁב נֶפֶשׁהַֿיּלֶד עַל־קִרְבּוֺ 1Kin 17:21-22, compare (of idol) Hab 2:19 (see also 2).

> **Szakasz:** = belly, of kine ⟦HELY⟧ Gen 41:21; 14:21

> **A következő szakasz eleje:** c. of city (בְּק׳ within it, מִקּ׳ etc.) Gen 18:24; Judg 18:7; Amos 3:9 + 18:t compare Isa 25:11 בְּק׳ חוּצוֺת 5:25.…

- A: `אֶל־ק׳`
- B: `׳אֶלקֿ`

**Versek (TAHOT):**

- 1Móz 41:21: וַתָּבֹאנָה אֶל קִרְבֶּנָה וְלֹא נוֹדַע כִּי בָאוּ אֶל קִרְבֶּנָה וּמַרְאֵיהֶן רַע כַּאֲשֶׁר בַּתְּחִלָּה וָאִיקָץ
- 1Móz 14:21: וַיֹּאמֶר מֶלֶךְ סְדֹם אֶל אַבְרָם תֶּן לִי הַנֶּפֶשׁ וְהָרְכֻשׁ קַח לָךְ

**Sefaria (tévedhet):** nincs

## Tddca236e5608 (H1323 בַּת)

> **Az előző szakasz vége:** …young women, women Gen 30:13 (J) Prov 31:29; Song 2:2; 6:9; בָּנוֺת בֹּטְחוֺת Isa 32:9; also בַּת הַנָּשִׁים Dan 11:17.

> **Szakasz:** with name of city, land, or people, poetic personification of that city or inhabitants, etc.: בַּת־צִיּוֺן Isa 1:8; 10:32; 16:1; 62:11; Micah 1:13; 4:8, 10, 13; Jer 4:31; 6:2, 23; Zeph 3:14; Zechariah 2:14; Zech 9:9; Psa 9:15; Lam 1:6; 2:1, 4; 4:22; even זִקְנֵי בת־ציון 2:10; חוֺמַת ב׳ צ׳ 2:8; 2:18; also בְּתוּלַת ב׳צֿ׳ 2Kin 19:21 = Isa 37:22; Lam 2:13; שְׁבִּיָּה ב׳צֿ׳ Isa 52:2; ב׳ יְרוּשָׁלַם 2Kin 19:21 = Isa 37:22; Micah 4:8; Zeph 3:14; Zech 9:9; Lam 2:13, 15; compare בַּת־פּוּצַי Zeph 3:10 daughter of my dispersed ones; בַּת־צֹר Psa 45:13; ב׳ בָּבֶל Jer 50:42; 51:33; Psa 137:8; בְּתוּלַת ב׳ בָּבֶל Isa 47:1; see further Zech 2:11; also of Tarshish Isa 23:10, Sidon 23:12 (+ בְּתוּלַת), Dibon Jer 48:18 (+ יוֺשֶׁבֶת), Gallim Isa 10:30; יְֿהוּדָה׳ב בְּתוּלַת Lam 1:15; compare מִבְצְרֵי בַּת יְהוּדָה 2:2; בַּת־עַמִּי daughter of my people Isa 22:4; Jer 4:11; 6:14, 26; 8:11, 19, 21, 22; Jeremiah 8:23; 9:6; Lam 3:48; 4:3, 6, 10, בְּתוּלַת ב׳ י׳ Jer 14:17; בַּת־מִצְרָ֑יִם 46:24; also 46:11 (+ בְּתוּלַת), 46:19 (+ יוֺשֶׁבֶת); ב׳ אֱדוֺם Lam 4:21-22, ב׳ כַּשְׂדִּים Isa 47:1, 5; note הַבַּת הַשּׁוֺבֵבָ֑ה Jer 31:22 (|| בְּתוּלַת יִשְׂרָאֵל 31:21) 49:4 (= Ammon); on ⟦HELY⟧ Ezek 27:6 see below אֲשֻׁרִים p. 81; less often in plural בְּנוֺת הַגּוֺיִם 32:16; ב׳ גּ׳ אַדִּרִם 32:18 (these perhaps below

> **A következő szakasz eleje:** 1i); בְּנוֺת פְּלִשְׁתִּים Ezek 16:27 (in allegory); compare also of Sodom, Samaria, Syria etc. V:44; V:45; V:46; V:46; V:53; V:55; V:55; V:57; V:57; 23:2.…

- A: `בַּתאֲֿשֻׁרִים`
- B: `בַּת־אֲשֻׁרִים`

**Versek (TAHOT):**

- Ez 27:6: אַלּוֹנִים מִבָּשָׁן עָשׂוּ מִשּׁוֹטָיִךְ קַרְשֵׁךְ עָשׂוּ שֵׁן בַּת אֲשֻׁרִים מֵאִיֵּי כִּתִּיִּים
- Jer 49:4: מַה תִּתְהַלְלִי בָּעֲמָקִים זָב עִמְקֵךְ הַבַּת הַשּׁוֹבֵבָה הַבֹּטְחָה בְּאֹצְרֹתֶיהָ מִי יָבוֹא אֵלָי
- Jer 31:21: הַצִּיבִי לָךְ צִיֻּנִים שִׂמִי לָךְ תַּמְרוּרִים שִׁתִי לִבֵּךְ לַמְסִלָּה דֶּרֶךְ הָלָכְתְּ שׁוּבִי בְּתוּלַת יִשְׂרָאֵל שֻׁבִי אֶל עָרַיִךְ אֵלֶּה
- Jer 31:22: עַד מָתַי תִּתְחַמָּקִי ןהַבַּת הַשּׁוֹבֵבָה כִּי בָרָא יְהוָה חֲדָשָׁה בָּאָרֶץ נְקֵבָה תְּסוֹבֵב גָּבֶר
- Ez 32:16: קִינָה הִיא וְקוֹנְנוּהָ בְּנוֹת הַגּוֹיִם תְּקוֹנֵנָּה אוֹתָהּ עַל מִצְרַיִם וְעַל כָּל הֲמוֹנָהּ תְּקוֹנֵנָּה אוֹתָהּ נְאֻם אֲדֹנָי יְהוִה
- Ézs 47:1: רְדִי וּשְׁבִי עַל עָפָר בְּתוּלַת בַּת בָּבֶל שְׁבִי לָאָרֶץ אֵין כִּסֵּא בַּת כַּשְׂדִּים כִּי לֹא תוֹסִיפִי יִקְרְאוּ לָךְ רַכָּה וַעֲנֻגָּה

**Sefaria (tévedhet):** 1, 5; note הַבַּת הַשּׁוֹבֵבָ֑ה Je 31:22 (‖ בְּתוּלַת יִשְׂרָאֵל v 21) 49:4 (= Ammon); on בַּת־אֲשֻׁרִים Ez 27:6 v. sub אֲשֻׁרִים p. 81; less often in pl. בְּנוֹת הַגּוֹיִם

## T81c5f1270a2c (H5838 עֲזַרְיָ֫הוּ)

> **Az előző szakasz vége:** …יָהוּ- a temple captain 2Chr 23:1a (van d. H. יָה+?^margin), 23:1 b.

> **Szakasz:** ⟦HELY⟧ Neh 3:23-24,.

> **A következő szakasz eleje:** 9 יָה+? Zerubbabel Neh 7:7 (שְׂרָיָה || Ezra 2:2).…

- A: `יָה+?`
- B: `־יָה`

**Versek (TAHOT):**

- Neh 3:23: אַחֲרָיו הֶחֱזִיק בִּנְיָמִן וְחַשּׁוּב נֶגֶד בֵּיתָם אַחֲרָיו הֶחֱזִיק עֲזַרְיָה בֶן מַעֲשֵׂיָה בֶּן עֲנָנְיָה אֵצֶל בֵּיתוֹ

**Sefaria (tévedhet):** nincs

## T2560bce888bc (H0894 בָּבֶ֫ל, בָּבֶל)

> **Az előző szakasz vége:** …H894. Babel

> **Szakasz:** בָּבֶ֫ל proper name, of a location Babel, Babylon (in Assyrian written Bab-ilu, gate of god Dl^Pa 212, compare on other hand Jen^Kosmol. 498) — with ָ ה locative בָּבֶ֫לָה Ezek 12:13 +, בָּבֶ֑לָה 2Kin 20:17 +?מִבָּבֶ֫לָה Jer 27:16; — the ancient capital of Babylonia, modern Hillah, situated on Euphrates, in long. approximately ⟦HELY⟧ east, and latitude approximately 320 50° north; Gen 10:10; 11:9 (where name connected with בלל confuse, confound), both J, not elsewhere in Hexateuch; 2Kin 17:24 31t. 2Kings; 18t. Chronicles; Est 2:6; late Psa 87:4; 137:1; 137:8; Isa^2; Isa^3, namely Isa 13:1, 19; 14:4, 22; 21:9; 39:1, 3, 6, 7; 43:14; 47:1; 48:14, 20; Micah 4:10 (but here probably not original, compare RS^Proph. vii. n. 5 & references) Zech 2:11; 6:10; Dan 1:1; Ezek 12:13 19t. Ezekiel; Jer 20:4 (twice in verse); 20:5-6, 165t. Jeremiah — note especially אֶרֶץ בּ׳ 50:28; also of land & people = realm, particular in מֶלֶךְ בּ׳ 2Kin 20:12 of Merodach Baladan; 20:18; 24:1, 7, 11, 12 (twice in verse) + often of Nebuchadrezzar; 25:27 = Jer 52:31 compare 52:34 of Evil-Merodach; Neh 13:6 of Artaxerxes; the city personified as בַּת בָּבֶל Isa 47:1; Jer 50:42. (See Dl^Pa 212 COT Gen 11:9 KG^95.)

> **A következő szakasz eleje:** בָּבֶל proper name, of a location Babylon (Biblical Hebrew id.); — Dan 2:12 15t. Daniel; 9t. Ezra.…

- A: `440 30°`
- B: `44° 30′`

**Versek (TAHOT):**

- 1Móz 10:10: וַתְּהִי רֵאשִׁית מַמְלַכְתּוֹ בָּבֶל וְאֶרֶךְ וְאַכַּד וְכַלְנֵה בְּאֶרֶץ שִׁנְעָר
- 1Móz 11:9: עַל כֵּן קָרָא שְׁמָהּ בָּבֶל כִּי שָׁם בָּלַל יְהוָה שְׂפַת כָּל הָאָרֶץ וּמִשָּׁם הֱפִיצָם יְהוָה עַל פְּנֵי כָּל הָאָרֶץ
- Jer 27:16: וְאֶל הַכֹּהֲנִים וְאֶל כָּל הָעָם הַזֶּה דִּבַּרְתִּי לֵאמֹר כֹּה אָמַר יְהוָה אַל תִּשְׁמְעוּ אֶל דִּבְרֵי נְבִיאֵיכֶם הַנִּבְּאִים לָכֶם לֵאמֹר הִנֵּה כְלֵי בֵית יְהוָה מוּשָׁבִים מִבָּבֶלָ העַתָּה מְהֵרָה כִּי שֶׁקֶר הֵמָּה נִבְּאִים לָכֶם

**Sefaria (tévedhet):** nincs

## Tc17783de3804 (H0241 אֹ֫זֶן)

> **Az előző szakasz vége:** …:5 כְּמוֺ פֶתֶן חֵרֵשׁ יַאְטֵם אָזְנוֺ; א׳ מֵסִיר מִןֿ Prov 28:9 so עֲרֵלָה א׳ their ear is uncircumcised Jer 6:10; הִכְבִּיד א׳ Zech 7:11 compare Isa 48:8; Jer 5:21; Ezek 12:2; compare also Isa 42:20.

> **Szakasz:** of Yahweh, בְּא׳ י׳ after verb of utterance Num 11:18 (J) 14:28 (P) 1Sam 8:21; Ezek 8:18; after עָלָה 2Kin 19:28 = Isa 37:29; after בּוֺא Psa 18:7 compare 2Sam 22:7 where verb omitted; so also (after noun without verb) Num 11:1 (J) בְּא׳ י׳ 1Chr 28:8 nearly = in presence of; incline the ear הִטָּה א׳ 2Kin 19:16 = Isa 37:17; Dan 9:18; Psa 86:1; followed by לְ 17:6; 88:3; 116:2; followed by ⟦HELY⟧ 31:3; 71:2; 102:3; הִקְשִׁיב א׳ 10:17; א׳ קַשֻּׁבוֺת לְ2Chr 6:40; 7:15; compare Psa 130:2; id. followed by אֶל־ Neh 1:6, 11; verb omitted א׳ אֶל־ Psa 34:16; compare Isa 59:1 לֹא כָֽבְדָה א׳; Lam 3:56 אַל־תַּעְלֵם א׳ ל׳.

> **A következő szakasz eleje:** 3 גָּלָה א׳ open ears of, reveal to, subject man 1Sam 20:2, 12, 13; 22:8 (twice in verse); 22:17; Ruth 4:4; subject י׳ 1Sam 9:15; 2Sam 7:27; 1Chr 17:25; ׳גּ ׳א לְמוּסָר Job 36:10, compare 36:15; כָּרָ…

- A: `אֶל־`
- B: `אֶלֿ`

**Versek (TAHOT):**

- Zsolt 31:3: הַטֵּה אֵלַי אָזְנְךָ מְהֵרָה הַצִּילֵנִי הֱיֵה לִי לְצוּר מָעוֹז לְבֵית מְצוּדוֹת לְהוֹשִׁיעֵנִי
- Zsolt 71:2: בְּצִדְקָתְךָ תַּצִּילֵנִי וּתְפַלְּטֵנִי הַטֵּה אֵלַי אָזְנְךָ וְהוֹשִׁיעֵנִי
- Zsolt 102:3: אַל תַּסְתֵּר פָּנֶיךָ מִמֶּנִּי בְּיוֹם צַר לִי הַטֵּה אֵלַי אָזְנֶךָ בְּיוֹם אֶקְרָא מַהֵר עֲנֵנִי
- Zsolt 116:2: כִּי הִטָּה אָזְנוֹ לִי וּבְיָמַי אֶקְרָא
- Zsolt 88:3: תָּבוֹא לְפָנֶיךָ תְּפִלָּתִי הַטֵּה אָזְנְךָ לְרִנָּתִי
- Neh 1:6: תְּהִי נָא אָזְנְךָ קַשֶּׁבֶת וְעֵינֶיךָ פְתֻוּחוֹת לִשְׁמֹעַ אֶל תְּפִלַּת עַבְדְּךָ אֲשֶׁר אָנֹכִי מִתְפַּלֵּל לְפָנֶיךָ הַיּוֹם יוֹמָם וָלַיְלָה עַל בְּנֵי יִשְׂרָאֵל עֲבָדֶיךָ וּמִתְוַדֶּה עַל חַטֹּאות בְּנֵי יִשְׂרָאֵל אֲשֶׁר חָטָאנוּ לָךְ וַאֲנִי וּבֵית אָבִי חָטָאנוּ

**Sefaria (tévedhet):** 18 ψ 86:1; sq. לְ ψ 17:6; 88:3; 116:2; sq. אֶל־ ψ 31:3; 71:2; 102:3; הִקְשִׁיב א׳ ψ 10:17; א׳ קַשֻּׁבוֹת

## Tdb8d973f1d18 (H7448 רֶ֫סֶן)

> **Az előző szakasz vége:** …absolute ר׳ Psa 32:9 restraining mouth of horse or ass (+מֶתֶג); figurative of עַמִּים׳ר עַל־לְחָיֵי י׳, שֵׁם Isa 30:28; ר׳ מִפָּנַי שִׁלֵּ֑חוּ Job 30:11, i.e. threw off restraint.

> **Szakasz:** suffix כֶּפֶל רִסְנוֺ Job 41:5 the double of his jaw, his double jaws (of croc.), si vera l.; connection of meanings strange, || פְּנֵי לְבוּשׁוֺ, whence ⟦HELY⟧ Du conjecture סִיֹנוֺ.

- A: `GHBW right`
- B: `GHBWright`

**Versek (TAHOT):**

- Jób 41:13: מִי גִלָּה פְּנֵי לְבוּשׁוֹ בְּכֶפֶל רִסְנוֹ מִי יָבוֹא

**Sefaria (tévedhet):** jaw, his double jaws (of croc.), si vera l.; connexion of meanings strange, ‖ פְּנֵי לְבוּשׁוֹ, whence GHB Wright Du conj. סִרְיּנוֹ

## T7d68fd6c179c (H3467 יָשַׁע)

> **Az előző szakasz vége:** …be saved in battle, victorious Zech 9:9; Psa 33:16 + 1Sam 14:47 see above; עַם נוֺשַׁע ביהוה Deut 33:29 a people victorious in י׳ (poem), compare Isa 45:17.

> **Szakasz:** Perfect3masculine singular ⟦HELY⟧ 1Sam 9:16; Psa 20:7; הוֺשִׁעַ Zech 12:7; suffix הוֺשִׁיעוֺ Psa 34:7; 1singular הוֺשַׁעְתִּי Isa 43:12 4t., + 14 t. Perfect; Imperfect יְהוֺשִׁיעַ 1Sam 17:47 (see Dr) Psa 116:6; יוֺשִׁיעַ Isa 45:20 6t.; וְישַׁע (jussive) Prov 20:22; וַיּוֺשַׁע Exod 14:30 7t.; וַיּשַׁע 1Sam 23:5 2t.; suffix יוֺשִׁיעֲךָ Hosea 13:10; יוֺשִׁיעֶנּוּ Isa 46:7; ישִׁעֵנוּ 1Sam 10:27; ישַׁעֲכֶם Isa 35:4 (jussive, Dr^§ 47. n. 4), etc.; Imperative הוֺשַׁע Jer 31:7; Psa 86:2; הוֺשִׁיעָה 2Kin 6:26 8t.; הוֺשִׁעָה 2Sam 14:4 19t. Imperative; Infinitive absolute הוֺשֵׁעַ 1Sam 25:26 2t.; construct הוֺשִׁיעַ 14:6 14t. + 2Sam 3:18 (where read אוֺשִׁיעַ Vrss. Ke We Klo Dr Bu and others), + 7 t. Infinitive; Participle מוֺשִׁיעַ Deut 22:27 21t.; suffix מוֺשִׁיעָם Psa 106:21 8t. suffix; plural מוֺשִׁיעִים Obadiah 21; Neh 9:27; —

> **A következő szakasz eleje:** 1 deliver, save (properly give width and breadth to, liberate), in peril, with accusative of person or location Exod 2:17 (E) Judg 6:31; 1Sam 23:2, 5; 2Sam 10:19 = 1Chr 19:19; 2Kin 6:27 (twice in vers…

- A: `הוֺשִׁעַ`
- B: `הוֺשִׁיעַ`

**Versek (TAHOT):**

- 1Sám 9:16: כָּעֵת מָחָר אֶשְׁלַח אֵלֶיךָ אִישׁ מֵאֶרֶץ בִּנְיָמִן וּמְשַׁחְתּוֹ לְנָגִיד עַל עַמִּי יִשְׂרָאֵל וְהוֹשִׁיעַ אֶת עַמִּי מִיַּד פְּלִשְׁתִּים כִּי רָאִיתִי אֶת עַמִּי כִּי בָּאָה צַעֲקָתוֹ אֵלָי
- Zsolt 20:7: עַתָּה יָדַעְתִּי כִּי הוֹשִׁיעַ יְהוָה מְשִׁיחוֹ יַעֲנֵהוּ מִשְּׁמֵי קָדְשׁוֹ בִּגְבֻרוֹת יֵשַׁע יְמִינוֹ
- Zak 12:7: וְהוֹשִׁיעַ יְהוָה אֶת אָהֳלֵי יְהוּדָה בָּרִאשֹׁנָה לְמַעַן לֹא תִגְדַּל תִּפְאֶרֶת בֵּית דָּוִיד וְתִפְאֶרֶת יֹשֵׁב יְרוּשָׁלִַם עַל יְהוּדָה
- Zsolt 34:7: זֶה עָנִי קָרָא וַיהוָה שָׁמֵעַ וּמִכָּל צָרוֹתָיו הוֹשִׁיעוֹ
- Ézs 43:12: אָנֹכִי הִגַּדְתִּי וְהוֹשַׁעְתִּי וְהִשְׁמַעְתִּי וְאֵין בָּכֶם זָר וְאַתֶּם עֵדַי נְאֻם יְהוָה וַאֲנִי אֵל

**Sefaria (tévedhet):** 29 a people victorious in י׳ (poem), cf. Is 45:17. Hiph. Pf. 3 ms. הוֹשִׁיעַ 1 S 9:16 ψ 20:7; הוֹשִׁעַ Zc 12:7; sf. הוֹשִׁיעוֹ ψ

## T044a85489b09 (H1980 הָלַךְ)

> **Az előző szakasz vége:** …; (where apparently rel. clause, her voice like the serpent that moves, i.e. like the rustling sound of a gliding serpent, compare VB); locusts Joel 2:7 (אִישׁ בִּדְרָכָיו), 2:8 (גֶּבֶר בִּמְסִלָּתוֺ).

> **Szakasz:** … t. in verse); moon Job 31:26; wind Psa 78:39; Eccl 1:6 (twice in verse); of streams (הַנְחָלִים) = flow אֶל־הַיָּם 1:7; compare אֶל־מְקוֺם שֶׁהַנְחָלִים הֹלְכִים שָׁם הֵם שָׁבִים לָלֶכֶת 1:7 unto the place whither the streams flow, thither they flow again; also אֲפִיקִים, followed by מַיִם as accusative of that with which, Joel 4:18 || of hills flowing חָלָב, with milk; compare further figurative כָּל־בִּרְכַּיִם תֵּלַכְנָה מַיִם Ezek 7:17; 21:12 all knees shall flow down in water, i.e. be as weak as water; נְהָרוֺת 31:4 (followed by סָבִיב); וְהָלַךְ עַל־כָּל־גְּדוֺתָיו Isa 8:7 i.e. overflow (|| עָלָה עַל־כָּל־אֲפִיקָיו) compare Josh 4:18 (JE); so of water (as SI^4) Isa 8:6; 1Kin 18:35 (לַמִּזְבֵּ֑חַוַיֵּלְכוּ סָבִיב הַמַּיִם), Psa 105:41 (ָהלְכוּ בַּצִיּוֺת נָהָר, they flowed through dry regions as a river); (on Infinitive absolute used of waters of flood, Gen 8:3, 5, compare below 4c (4), (5)); of the sea הַיָּם הוֺלֵךְ וְסֹעֵר Jonah 1:11, 13 was going on and being stormy = was growing more and more stormy (compare below 4d); of wine (יַיִן) Cant 7:10 that goeth down, for my beloved, smoothly (simile); also of lightning go, dart (בָּרָק) Job 38:35, so אֵשׁ Exod 9:23 (E) וַתִּהֲלַךְ אֵשׁ אָ֑רְצָה and fire darted to earth (on form, here & Psa 73:9 below, as intensive, of rapid motion, compare Thes Ew^§ 138 b Kö^i. 415); אֵשׁ לְפָנָיו תֵּלֵךְ 97:3; of torches, in figure of violent breathing of crocodile מִפִּיו לַפִּידִים יַהֲלֹ֑כוּ Job 41:11; of sword אַחֲרַיִךְ תֵּ֫לֶךְ חָ֑רֶב ⟦HELY⟧ 48:2, of arrow בָּרָק Job 20:25 drawn from a wound; of pestilence דֶּבֶר (personified) Psa 91:6 (בָּאֹפֶל), Hab 3:5 (לְפָנָיו); of fame שָׁמְעוֺ הוֺלֵךְ בְּכָל־הַמְּדִינוֺת Est 9:4; of the tongue (bad sense) וּלְשׁוֺנָם תִּהֲלַךְ בָּאָרֶץ Psa 73:9 (compare Exod 9:23 above; || שַׁתּוּ בַשָׁמַיִם פִּיהֶם); of sound of trumpet 19:19 (Participle compare infra 4d); of letters אִגְּרוֺת Neh 6:17 (followed by עַל, unto); of dew (טַל, || עֲנַן־בֹּקֶר) simile of Israel's חֶסֶד Hosea 6:4; compare 13:3 like dew that passeth away; so of עָנָן Job 7:9 כָּלָה עָנָן וַיֵּלַ֑ךְ; of rain הַגֶּשֶׁם חָלַף הָלַךְ לוֺ Song 2:11 the rain is over, it hath taken itself away; of ark of אֲרוֺן י׳) י׳ 1Sam 6:8 depart (compare also 5d); of shadow on dial go forward 2Kin 20:9 (opposed to שׁוּב; || נָטָה 20:20 & יָרַד Isa 38:8); grow, of wicked under figure of tress, יֵלְכוּ גַּםעָֿשׂוּ פֶּ֑רִי Jer 12:2; compare יֵלְכוּ יוֺנְקוֺתָיו Hosea 14:7 his branches shall spread, said of Israel under figure of tree; of name (= fame) 2Chr 26:8 (followed by עַד־לְבֹא מִצְרַיִם); also of a thing that does not actually move; וְהָלַךְ הַגְּבוּל אֶל Josh 17:7 and the boundary went unto etc., compare 16:8 (followed by מִן & ָ ה locative); — in 2Kin 13:21 and it (the dead body) went i.e. was let down into the grave, read וַיֵּלְכוּ for ᵐ5 וַיֵּלֶךְ^L Th Klo, and they went away.

> **A következő szakasz eleje:** 4 The Infinitive absolute is often used…

- A: `Jer`
- B: `% Jer`

**Versek (TAHOT):**

- Jer 48:2: אֵין עוֹד תְּהִלַּת מוֹאָב בְּחֶשְׁבּוֹן חָשְׁבוּ עָלֶיהָ רָעָה לְכוּ וְנַכְרִיתֶנָּה מִגּוֹי גַּם מַדְמֵן תִּדֹּמִּי אַחֲרַיִךְ תֵּלֶךְ חָרֶב
- Jób 20:25: שָׁלַף וַיֵּצֵא מִגֵּוָה וּבָרָק מִמְּרֹרָתוֹ יַהֲלֹךְ עָלָיו אֵמִים
- Jób 41:19: מִפִּיו לַפִּידִים יַהֲלֹכוּ כִּידוֹדֵי אֵשׁ יִתְמַלָּטוּ
- Zsolt 91:6: מִדֶּבֶר בָּאֹפֶל יַהֲלֹךְ מִקֶּטֶב יָשׁוּד צָהֳרָיִם
- Hab 3:5: לְפָנָיו יֵלֶךְ דָּבֶר וְיֵצֵא רֶשֶׁף לְרַגְלָיו

**Sefaria (tévedhet):** of violent breathing of crocodile מִפִּיו לַפִּידִים יַהֲלֹ֑כוּ Jb 41:11; of sword אַחֲרַיִךְ תֵּ֫לֶךְ חָ֑רֶב Je 48:2, of arrow בָּרָק Jb 20:25 drawn from a wound; of pestilence דֶּבֶר (personified

## T17e3021a8db4 (H3272 יָעֵט)

> **Az előző szakasz vége:** …H3272. y

> **Szakasz:** ⟦HELY⟧ verb advise (so Jewish-Aramaic; Biblical Hebrew יעץ); —

> **A következő szakasz eleje:** Ithpa`al Perfect3masculine plural אִתְיָעַ֫טוּ (K^§§ 23, 1. Anm.; 39, 5) Dan 6:8 reciprocal took counsel with each other, followed by infinitive…

- A: `'at, [יְעַט]`
- B: `[יְעַט]`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** יְעַט vb. advise (so JAram.; BH יעץ);—Ithpa. Pf. 3 mpl. אִתְיָעַ֫טוּ (K§§ 23, 1

## T7bfffd3b8caa (H6726 צִיּוֹן)

> **Az előző szakasz vége:** …H6726. Tsiyyon

> **Szakasz:** …Zion (Syriac ܨܶܗܝܘܿܢ, older form, according to Lag^Bn 84, compare 198); — צ׳ 2Sam 5:7 +; צִיּוֺ֫נָה Jer 4:6; — stronghold (of Jebusites), מְצֻדַת צ׳ captured by David, and made his residence 2Sam 5:7 = 1Chr 11:5 (both + הִיא עִיר דָּוִד), on southern part of east hill of Jerusalem, distinct from site of temple 1Kin 8:1 2Chr 5:2 (both מֵעִיר ד׳ הִיא צ׳), not elsewhere in narrative, but often in poets and prophets: as name of Jerusalem, from political point of view (sometimes = inhabitants), Amos 6:7 (|| הַר־שֹׁמְרוֺן), || יְרוּשָׁלַםִ Micah 3:10, 12 = Jer 26:18; Isa 4:3; 30:19; 40:9; 41:27; 52:1; 62:1; 64:9; Zeph 3:16; Zech 1:14, 17; Psalm 51:20 and (בַּת־צ׳) Isa 52:2; Micah 4:8 (|| ׳בַּת־יְרוּשׁ ), Lam 2:13 (|| id.), also (יוֺשֶׁבֶת צ׳) Jer 51:35; = Jerusalem also Isa 14:32; 33:5+, so especially in phrase בְּנוֺת צ׳ 3:16-17, 4:4; Song 3:11, בְּנֵי צ׳ Lam 4:2; Joel 2:23; Psa 149:2 (|| יִשְׂרָזֵל ), cf . Zech 9:13, יָלְדָה צ׳ אֶת־בָּנֶיהָ Isa 66:8, and even הַר־צ׳ 2Kin 19:31 = Isa 37:32 (both || ׳יְרוּשׁ ), 29:8 (|| אֲרִיאֵל 29:7), Obadiah 17, 21; Psa 48:12 (|| בְּנוֺת יְהוֺדָה 125:1; so also הַר־בַּת צ׳ Isa 16:1; and 10:32 Qr (Kt בית ׃ || ׳נִּבְעַת־יְרוּשׁ); compare מְרוֺם־צ׳ Jer 31:12; in following הַר־צ׳ might refer to temple-hill Isa 10:12 (+׳יְרוּשׁ), 31:4 (+גִּבְעָתָהּ = ׳יְרוּשׁ 31:5), Lam 5:18; Joel 3:5 (+ ׳יְרוּשׁ ); specifically of Jerusalem as abode of י׳ and place of his worship Amos 1:2; Isa 31:9; Zech 8:3; Micah 4:2 = Isa 2:3, Joel 4:16; Psa 102:22; 135:21; 147:12 (all || ⟦HELY⟧ 76:3 (|| שָׁלֵם); particular of sanctuary 20:3 (|| קֹדֶשׁ), 14:7 = Psalm 53:7+; of Jerusalem ׳הַרצֿ 48:3 (|| קִרְיַת מֶלֶךְ רָב), 78:68 (|| שֵׁבֶט יְהוּדָה), Isa 24:23 (|| ׳יְרוּשׁ), etc.; הַרֲרֵי צ׳ in same sence Psa 133:3; particularly of sanctuary Isa 4:5 and (|| הַר־קָדְשִׁי) Joel 2:1; Joel 4:17; צ׳ קָדְשִׁי הַרֿ Psa 2:6 is seat of king. — See also צ׳ ישֶׁבֶת ׳הַהרצֿ, ׳בַּתצֿ,, below בַּת,יָשַׁב הַר, .

> **A következő szakasz eleje:** צָיוֺן see ציה. צִיּוּן see צוה above.…

- A: `יְרוּשׁ׳),`
- B: `׳יְרוּשׁ),`

**Versek (TAHOT):**

- Zsolt 76:3: וַיְהִי בְשָׁלֵם סֻכּוֹ וּמְעוֹנָתוֹ בְצִיּוֹן
- Zsolt 147:12: שַׁבְּחִי יְרוּשָׁלִַם אֶת יְהוָה הַלְלִי אֱלֹהַיִךְ צִיּוֹן
- Zsolt 135:21: בָּרוּךְ יְהוָה מִצִּיּוֹן שֹׁכֵן יְרוּשָׁלִָם הַלְלוּ יָהּ
- Zsolt 102:22: לְסַפֵּר בְּצִיּוֹן שֵׁם יְהוָה וּתְהִלָּתוֹ בִּירוּשָׁלִָם
- Jóel 3:16: וַיהוָה מִצִּיּוֹן יִשְׁאָג וּמִירוּשָׁלִַם יִתֵּן קוֹלוֹ וְרָעֲשׁוּ שָׁמַיִם וָאָרֶץ וַיהוָה מַחֲסֶה לְעַמּוֹ וּמָעוֹז לִבְנֵי יִשְׂרָאֵל
- Zsolt 20:3: יִשְׁלַח עֶזְרְךָ מִקֹּדֶשׁ וּמִצִּיּוֹן יִסְעָדֶךָּ

**Sefaria (tévedhet):** 4:2 = Is 2:3; Jo 4:16 ψ 102:22; 135:21; 147:12 (all ‖ יְרוּשׁ׳), 76:3 (‖ שָׁלֵם); partic. of sanctuary 20:3 (‖ קֹדֶשׁ), 14:7 = 53:7 +; of

## T2842e0f16db7 (H9005 ל)

> **Az előző szakasz vége:** …burn into Amos 2:1; Deut 9:21 פעל לְעָפָר דַּק Psa 7:14 maketh into (or to be) flaming ones; ל היה to become, in many different connections, as Gen 2:7 ויהי האדם לנפשׁ חיה became a living soul (see היה

> **Szakasz:** II. 2 e, p. 226 a); ׅ (לנגיד למלך משׁח to anoint so as to be king, as king (German 'zum Konig': compare Old English to, as Judg 17:13 and 'We have Abraham to our father'), 1Sam 9:16; 15:1 etc., צִוָּה לְ to appoint as 13:14; 25:30; לְ שׁת Psa 45:17; even more freely, as דִּבֶּר עָלַי לְמֶלֶךְ 1Kin 14:2, compare 2Sam 3:17; 1Chr 29:23; ל חשׁב to count for (or as) Gen 38:15 + often; Exod 21:7 when a man sells his daughter לְאָמָה for, as, a female slave, Deut 6:8 to bind לְאוֺת for, as, a sign, לְשָׂטָן (יָצָא) הִתְיַצֵּב so as to be an adversary Num 22:22, 32, לְאֹרֵב (הקים) קום 1Sam 22:8, 13, עמד לְ Isa 11:10; Dan 11:1, יצא לַחָפְשִׁי to go forth into the state of one free Exod 21:2 (compare 21:26; 21:27 after שׁלח), 2Kin 25:12; Isa 14:2; Jer 34:11; Psa 48:4 נודע לְ hath made himself known as, 87:4 ⟦HELY⟧ to mention as, Ezek 13:20; in poetry Job 39:16 הִקְשִׁיחַ בָּנֶיהָ לְלֹא־לָהּ treats her young ones hardly (turning them) into none of hers: without a verb (poetry, or late prose) Micah 1:14; Nahum 1:7; Hab 1:11 זוֺ כֹחוֺ לֵאלֹהוֺ, Zech 4:7; Lam 4:3; Job 13:12; Hag 1:9; 1Chr 21:12; 26:29; 28:18b 2Chr 23:4.

> **A következő szakasz eleje:** b. this usage is also combined idiomatically, with great frequency, with a 2nd לְ, of reference (…

- A: `לְ הזכיר`
- B: `הזכיר לְ`

**Versek (TAHOT):**

- Zsolt 87:4: אַזְכִּיר רַהַב וּבָבֶל לְיֹדְעָי הִנֵּה פְלֶשֶׁת וְצוֹר עִם כּוּשׁ זֶה יֻלַּד שָׁם
- Ez 13:20: לָכֵן כֹּה אָמַר אֲדֹנָי יְהוִה הִנְנִי אֶל כִּסְּתוֹתֵיכֶנָה אֲשֶׁר אַתֵּנָה מְצֹדְדוֹת שָׁם אֶת הַנְּפָשׁוֹת לְפֹרְחוֹת וְקָרַעְתִּי אֹתָם מֵעַל זְרוֹעֹתֵיכֶם וְשִׁלַּחְתִּי אֶת הַנְּפָשׁוֹת אֲשֶׁר אַתֶּם מְצֹדְדוֹת אֶת נְפָשִׁים לְפֹרְחֹת
- Jób 39:19: הִקְשִׁיחַ בָּנֶיהָ לְּלֹא לָהּ לְרִיק יְגִיעָהּ בְּלִי פָחַד
- Zsolt 48:4: אֱלֹהִים בְּאַרְמְנוֹתֶיהָ נוֹדַע לְמִשְׂגָּב
- Jer 34:11: וַיָּשׁוּבוּ אַחֲרֵי כֵן וַיָּשִׁבוּ אֶת הָעֲבָדִים וְאֶת הַשְּׁפָחוֹת אֲשֶׁר שִׁלְּחוּ חָפְשִׁים וַיִּכְבְּשׁוּם לַעֲבָדִים וְלִשְׁפָחוֹת
- Ézs 14:2: וּלְקָחוּם עַמִּים וֶהֱבִיאוּם אֶל מְקוֹמָם וְהִתְנַחֲלוּם בֵּית יִשְׂרָאֵל עַל אַדְמַת יְהוָה לַעֲבָדִים וְלִשְׁפָחוֹת וְהָיוּ שֹׁבִים לְשֹׁבֵיהֶם וְרָדוּ בְּנֹגְשֵׂיהֶם

**Sefaria (tévedhet):** nincs

## Tdddae3219495 (H8179 שַׁ֫עַר)

> **Az előző szakasz vége:** …of temple Jer 7:2 (twice in verse); 1Chr 9:23; 16:42 12t. Chronicles, including שַׁעֲרֵי מַחֲנוֺת י׳2Chr 31:2 (see מַחֲנֶה

> **Szakasz:** 1, p. 334), compare Psa 100:4; 118:20, שַׁעֲרֵי צֶדֶק Psalm 118:19; specifically שׁ׳ בִּנְיָמִין הָעֶלְיוֺן Jer 20:2, and (omit ⟦HELY⟧ 2Kin 15:35 2Chr 27:3; Ezek 9:2; 2Chr 23:20, שׁ׳ (בֵּית) י׳ הֶחָדָשׁ Jer 26:10; 36:10, שׁ׳ הַפְּנִימִית הַפּוֺנֶה צָפוֺנָה Ezek 8:3 compare 8:14, 8:5, שׁ׳ הַמִּזְבֵּחַ שַׁעַר בֵּית י׳ הַקַּדְמֹנִי 10:19; 11:1; ׳שׁ שַׁלֶּכֶת 1Chr 26:16; הַמֶּלֶח שַׁעַר 9:18.

> **A következő szakasz eleje:** c. of Ezekiel's temple and courts Ezek 40:3, 6; 44:11, 17 67t. Ezekiel 40-47.…

- A: `׳בִּנְי)`
- B: `בִּנְי׳)`

**Versek (TAHOT):**

- 2Kir 15:35: רַק הַבָּמוֹת לֹא סָרוּ עוֹד הָעָם מְזַבְּחִים וּמְקַטְּרִים בַּבָּמוֹת הוּא בָּנָה אֶת שַׁעַר בֵּית יְהוָה הָעֶלְיוֹן
- Jer 20:2: וַיַּכֶּה פַשְׁחוּר אֵת יִרְמְיָהוּ הַנָּבִיא וַיִּתֵּן אֹתוֹ עַל הַמַּהְפֶּכֶת אֲשֶׁר בְּשַׁעַר בִּנְיָמִן הָעֶלְיוֹן אֲשֶׁר בְּבֵית יְהוָה
- 2Krón 27:3: הוּא בָּנָה אֶת שַׁעַר בֵּית יְהוָה הָעֶלְיוֹן וּבְחוֹמַת הָעֹפֶל בָּנָה לָרֹב
- Ez 9:2: וְהִנֵּה שִׁשָּׁה אֲנָשִׁים בָּאִים מִדֶּרֶךְ שַׁעַר הָעֶלְיוֹן אֲשֶׁר מָפְנֶה צָפוֹנָ הוְאִישׁ כְּלִי מַפָּצוֹ בְּיָדוֹ וְאִישׁ אֶחָד בְּתוֹכָם לָבֻשׁ בַּדִּים וְקֶסֶת הַסֹּפֵר בְּמָתְנָיו וַיָּבֹאוּ וַיַּעַמְדוּ אֵצֶל מִזְבַּח הַנְּחֹשֶׁת
- 2Krón 23:20: וַיִּקַּח אֶת שָׂרֵי הַמֵּאוֹת וְאֶת הָאַדִּירִים וְאֶת הַמּוֹשְׁלִים בָּעָם וְאֵת כָּל עַם הָאָרֶץ וַיּוֹרֶד אֶת הַמֶּלֶךְ מִבֵּית יְהוָה וַיָּבֹאוּ בְּתוֹךְ שַׁעַר הָעֶלְיוֹן בֵּית הַמֶּלֶךְ וַיּוֹשִׁיבוּ אֶת הַמֶּלֶךְ עַל כִּסֵּא הַמַּמְלָכָה
- Zsolt 118:19: פִּתְחוּ לִי שַׁעֲרֵי צֶדֶק אָבֹא בָם אוֹדֶה יָהּ

**Sefaria (tévedhet):** 20, שַׁעֲרֵי צֶדֶק v 19; specif. שׁ׳ בִּנְיָמִין הָעֶלְיוֹן Je 20:2, and (om. בִּנְי׳) 2 K 15:35 = 2 Ch 27:3; Ez 9:2; 2 Ch 23:20, י׳

## Tc5b8bc588826 (H7152 קְרִיּוֹת)

> **Az előző szakasz vége:** …in Judah Josh 15:25 (αἱ πόλεις; whence, as supposed, Judas אִישׁ קְרִיּוֺת), perhaps Ḳaryatên, approximately 12 miles south of Hebron, Buhl^Geogr. 182.

> **Szakasz:** in Moab, Καριωθ, αἱ πόλεις; MI^13 קרית: Jer 48:24, הַקּ׳ 48:41; Amos 2:2; perhaps = Ραββαθ Μωαβ = Μοαβ = Αρεοπολις (Euseb., see Lag^Onom. 277, 60 and others), ⟦HELY⟧ approximately 11 miles south of Arnon, compare Buhl^Geogr. 270.

- A: `modernRabba,`
- B: `modern Rabba,`

**Versek (TAHOT):**

- Ámós 2:2: וְשִׁלַּחְתִּי אֵשׁ בְּמוֹאָב וְאָכְלָה אַרְמְנוֹת הַקְּרִיּוֹת וּמֵת בְּשָׁאוֹן מוֹאָב בִּתְרוּעָה בְּקוֹל שׁוֹפָר
- Jer 48:41: נִלְכְּדָה הַקְּרִיּוֹת וְהַמְּצָדוֹת נִתְפָּשָׂה וְהָיָה לֵב גִּבּוֹרֵי מוֹאָב בַּיּוֹם הַהוּא כְּלֵב אִשָּׁה מְצֵרָה
- Jer 48:24: וְעַל קְרִיּוֹת וְעַל בָּצְרָה וְעַל כָּל עָרֵי אֶרֶץ מוֹאָב הָרְחֹקוֹת וְהַקְּרֹבוֹת

**Sefaria (tévedhet):** nincs

## T4e456349390c (H5920 עַל)

> **Az előző szakasz vége:** … lectio) טוֺבָתִי בַל עָלֶיךָ my welfare is not beyond thee, i.e. does not lie outside thee. — Of time, Lev 15:25 if she has an issue עַל נִדָּתָהּ beyond her time of impurity (compare Isa 32:10, 4b).

> **Szakasz:** It denotes elevation or pre-eminence, as עליון על high (figurative) above, Deut 26:19 al., 28:43 יעלה עליך will go up above thee, compare Prov 31:29; Psa 57:6; Psalm 57:12 be thou exalted above the heavens, 89:8; 95:3; 96:4, etc., Neh 9:5; with words (q. v.) such as נשׂא חזק, גדל, גכר, (Ni. Pi`el Hithpa`el), עזז, and especially those denoting rule or superintendence, as מלך, הפקיד; so with נתן היה, שָׁת,, Gen 41:33, 40, 43 שׂם; 1Sam 18:5; with מֶלֶךְ שַׂר, פָּקִיד,, etc., Gen 41:34; Exod 1:11; 18:21, etc.; absolute 2Sam 8:16 Joab was על־הצבא over the host, 20:23 b. 20:24 1Kin 4:4-6; 1 Kings 5:30; Num 10:14ff.; 1Chr 9:23, 26ff. 27:25ff.; 2Chr 30:17; 31:12; אֲשֶׁר עַל בֵּיתוֺ of Joseph's steward Gen 43:16, 19; 44:1, 4; and in the official titles אֲשֶׁר עַל־הַבַּיִת = the Governor of the Palace Isa 22:15 and elsewhere (see ⟦HELY⟧ 6); עַל־הַמַּם אֲשֶׁר the overseer of the forced labour 1Kin 12:18; אשׁר על־העיר the governor of the city 2Kin 10:5, אשׁר על המלתחה 10:22.

> **A következő szakasz eleje:** 4 It expresses addition (compare ἐπὶ in Greek, e.g.ἐπὶ τούτοις); namely…

- A: `בַּיִת`
- B: `כַּיִת`

**Versek (TAHOT):**

- Ézs 22:15: כֹּה אָמַר אֲדֹנָי יְהוִה צְבָאוֹת לֶךְ בֹּא אֶל הַסֹּכֵן הַזֶּה עַל שֶׁבְנָא אֲשֶׁר עַל הַבָּיִת
- 1Kir 12:18: וַיִּשְׁלַח הַמֶּלֶךְ רְחַבְעָם אֶת אֲדֹרָם אֲשֶׁר עַל הַמַּס וַיִּרְגְּמוּ כָל יִשְׂרָאֵל בּוֹ אֶבֶן וַיָּמֹת וְהַמֶּלֶךְ רְחַבְעָם הִתְאַמֵּץ לַעֲלוֹת בַּמֶּרְכָּבָה לָנוּס יְרוּשָׁלִָם
- 2Kir 10:5: וַיִּשְׁלַח אֲשֶׁר עַל הַבַּיִת וַאֲשֶׁר עַל הָעִיר וְהַזְּקֵנִים וְהָאֹמְנִים אֶל יֵהוּא לֵאמֹר עֲבָדֶיךָ אֲנַחְנוּ וְכֹל אֲשֶׁר תֹּאמַר אֵלֵינוּ נַעֲשֶׂה לֹא נַמְלִיךְ אִישׁ הַטּוֹב בְּעֵינֶיךָ עֲשֵׂה
- 1Móz 44:1: וַיְצַו אֶת אֲשֶׁר עַל בֵּיתוֹ לֵאמֹר מַלֵּא אֶת אַמְתְּחֹת הָאֲנָשִׁים אֹכֶל כַּאֲשֶׁר יוּכְלוּ ןשְׂאֵת וְשִׂים כֶּסֶף אִישׁ בְּפִי אַמְתַּחְתּוֹ
- 1Móz 43:16: וַיַּרְא יוֹסֵף אִתָּם אֶת בִּנְיָמִין וַיֹּאמֶר לַאֲשֶׁר עַל בֵּיתוֹ הָבֵא אֶת הָאֲנָשִׁים הַבָּיְתָ הוּטְבֹחַ טֶבַח וְהָכֵן כִּי אִתִּי יֹאכְלוּ הָאֲנָשִׁים בַּצָּהֳרָיִם

**Sefaria (tévedhet):** על־הארץ upon the earth Gn 1:11, 26; 7:6, etc., ψ 110:6 על ארץ רבה over a wide country; על האדמה upon the ground Ex 20:12 + often, Am 7

## Tfbf2e8933711 (H4480 מִן־)

> **Az előző szakasz vége:** …:47, 52 (see Zerweck^Heb, Präp. Min, 1894): — 1. with verbs expressing (or implying) separation or removal, whether from a person or place, or in any direction, also from guilt, calamity, etc.: — thus

> **Szakasz:** …:10-11, Psa 148:1 of asking or exacting as נָקַם דרשׁ, בקשׁ, שׁאל,,הִנָּקֵם, of delivering, as הציל הושׁיע,, etc., of hiding as העלים נעלם,, etc., of taking or withholding, as מנע חשׂך, לקח,, of keeping (from), as שׁמר נצר,, of being far, or desisting, as רחק Exod 23:7, חֲדַל מִמֶּנּוּ desist from us,14:12, so הֶרֶף Deut 9:14,הֵנִיחַ 12:10, השׁקיט > Psa 94:13, שׁבת Gen 2:2, compare 5:29; note especially the pregnant constructions, שׁפט to judge (and save) from Psa 43:1, followed by מִיַּד 1Sam 24:16 +, ענה to answer (and save) from Psa 22:22, חרשׁ and חשׁה to be silent (turning) from 28:1 (twice in verse), החרישׁו ממני Job 13:13; Jer 38:27; Psa 18:22 ולא רשׁעתי מאלהי not did wickedly (turning) from my God, 30:4 Kt., 73:27, כל־זוֺנֶה ממך, Jer 3:20 מִן בָּגַד (ᵐ5 εἰς = ב), 31:13 with שִׂמַּח (2Chr 20:27), Ezek 27:34; Prov 25:17; הֹקַר רַגְלְךָ מִבֵּית רֵעֶ֫ךָ, Isa 29:4; 63:17; Joel 1:12; Jer 51:5 מֵאֱלֹהָיו אַלְמָן widowed (and severed) from etc., Ezek 44:22; also Judg 7:17 מִמֶּנִּי תִרְאוּ וְכֵן תַּעֲשׂוּ ye shall see from me, i.e. learn what to do by observing me. Some of the verbs mentioned above are construed more precisely with מֵעַל מֵעִם, מֵאֵת,, q. v.: and others, especially מִּלֵּט מּדה, הצּיל, הושׁיע, דרשׁ, לקח,, idiomatic with מִיַּד. With infinitives, see below 7b. often also with adverbs, as מִשָּׁם thence, מֵאַיִן whence ? מִפֹּה מִוֶּה, hence. compare also מִן חָפְשִׁי free (safe) from Job 3:19, עֵזֶר מִצָּרָיו a help from his foes Deut 33:7; Nahum 3:11 מָעוֺז מֵאוֺיֵב, Psa 32:7 ⟦HELY⟧ Psalm 60:13 עֶזְרָת מִצָּ֑ר, Isa 4:6 צֵל מֵחֹרֶב a shadow from, the heat, 25:4. Here also belong 40:15 מַר מִדְּלִי a drop from (hanging from) a bucket; Song 4:1 goats שֶׁגָָּֽלְשׁוּ מהר גלעד that sit up (seeming to hang) from the hills of Gilead (compare Od. 21. 420 ἐκ διφροιο καθήμενος: also the Arabic idiom , literally to be near from a thing): probably also the difficult passage Dan 8:9, and from one of them there came forth אַחַת קֶרֶן מִצְּעִירָה a horn from (being) a little one, i.e. gradually increasing from small beginnings (but ? read צְעִירָה אַחֶרֶת Bev compare 7:8).

> **A következő szakasz eleje:** b. מן also, without a verb of similar significance, sometimes expresses the idea of separation, away from, far from (compare II. 2. 162 φίλης ἀπὸ πατρίδος αἴης): Prov 20:3 מֵרִיב שֶׁכֶת to sit away fro…

- A: `סֵתֶר מִצַּר,`
- B: `מִצַּר סֵתֶר,`

**Versek (TAHOT):**

- Zsolt 32:7: אַתָּה סֵתֶר לִי מִצַּר תִּצְּרֵנִי רָנֵּי פַלֵּט תְּסוֹבְבֵנִי סֶלָה
- Zsolt 60:13: הָבָ הלָּנוּ עֶזְרָת מִצָּר וְשָׁוְא תְּשׁוּעַת אָדָם
- Náh 3:11: גַּם אַתְּ תִּשְׁכְּרִי תְּהִי נַעֲלָמָה גַּם אַתְּ תְּבַקְשִׁי מָעוֹז מֵאוֹיֵב
- Ézs 4:6: וְסֻכָּה תִּהְיֶה לְצֵל יוֹמָם מֵחֹרֶב וּלְמַחְסֶה וּלְמִסְתּוֹר מִזֶּרֶם וּמִמָּטָר
- 5Móz 33:7: וְזֹאת לִיהוּדָה וַיֹּאמַר שְׁמַע יְהוָה קוֹל יְהוּדָה וְאֶל עַמּוֹ תְּבִיאֶנּוּ יָדָיו רָב לוֹ וְעֵזֶר מִצָּרָיו תִּהְיֶה
- Ézs 25:4: כִּי הָיִיתָ מָעוֹז לַדָּל מָעוֹז לָאֶבְיוֹן בַּצַּר לוֹ מַחְסֶה מִזֶּרֶם צֵל מֵחֹרֶב כִּי רוּחַ עָרִיצִים כְּזֶרֶם קִיר

**Sefaria (tévedhet):** nincs

## T169fd6b31485 (H1875 דָּרַשׁ)

> **Az előző szakasz vége:** …t to, seek (compare Arabic دَرَسَ rub over, efface (a site), tread (wheat), figurative read repeatedly, study; beat (a path), discuss, Pa`el practise in; Late Hebrew search out (a meaning), expound) —

> **Szakasz:** Perfect 1Chr 10:14; Imperfect יִדְרשׁ Psa 10:4 +, אֶדְרְשָׁה 1Sam 28:7, נִדְרְשָׁה 1Kin 22:7 +, יִדְרְשׁוּן Isa 55:2; Imperative ⟦HELY⟧ 1Kin 22:5 +; Infinitive absolute דָּרשׁ Lev 10:16; Deut 23:22; construct דְּרשׁ 22:2 + לִדְרָשֿׁ Ezek 14:7, לְדַרְיוֺשׁ (scribal error for לִדְרוֺשׁ Ew^§ 239a Ol^§ 245 g) Ezra 10:16; Participle דֹּרֵשׁ Deut 11:12 10t., דּוֺרֵשׁ 1Chr 28:9 3t.; passive דְּרוּשִׁים Psa 111:2, דְּרוּשָׁה Isa 62:12; synonym בקשׁ; —

> **A következő szakasz eleje:** 1 (tread a place,) resort to, frequent, with religious object, with accusative of location Amos 5:5; 2Chr 1:5, לְ local Deut 12:5.…

- A: `דְּרָשֿׁ`
- B: `דְּרָשׁ־`

**Versek (TAHOT):**

- 1Kir 22:5: וַיֹּאמֶר יְהוֹשָׁפָט אֶל מֶלֶךְ יִשְׂרָאֵל דְּרָשׁ נָא כַיּוֹם אֶת דְּבַר יְהוָה
- Ézs 55:2: לָמָּה תִשְׁקְלוּ כֶסֶף בְּלוֹא לֶחֶם וִיגִיעֲכֶם בְּלוֹא לְשָׂבְעָה שִׁמְעוּ שָׁמוֹעַ אֵלַי וְאִכְלוּ טוֹב וְתִתְעַנַּג בַּדֶּשֶׁן נַפְשְׁכֶם
- 1Kir 22:7: וַיֹּאמֶר יְהוֹשָׁפָט הַאֵין פֹּה נָבִיא לַיהוָה עוֹד וְנִדְרְשָׁה מֵאוֹתוֹ
- 3Móz 10:16: וְאֵת שְׂעִיר הַחַטָּאת דָּרֹשׁ דָּרַשׁ מֹשֶׁה וְהִנֵּה שֹׂרָף וַיִּקְצֹף עַל אֶלְעָזָר וְעַל אִיתָמָר בְּנֵי אַהֲרֹן הַנּוֹתָרִם לֵאמֹר
- 5Móz 23:21: כִּי תִדֹּר נֶדֶר לַיהוָה אֱלֹהֶיךָ לֹא תְאַחֵר לְשַׁלְּמוֹ כִּי דָּרֹשׁ יִדְרְשֶׁנּוּ יְהוָה אֱלֹהֶיךָ מֵעִמָּךְ וְהָיָה בְךָ חֵטְא
- 1Sám 28:7: וַיֹּאמֶר שָׁאוּל לַעֲבָדָיו בַּקְּשׁוּ לִי אֵשֶׁת בַּעֲלַת אוֹב וְאֵלְכָה אֵלֶיהָ וְאֶדְרְשָׁה בָּהּ וַיֹּאמְרוּ עֲבָדָיו אֵלָיו הִנֵּה אֵשֶׁת בַּעֲלַת אוֹב בְּעֵין דּוֹר

**Sefaria (tévedhet):** nincs

## T48fd85de74e2 (H1791 דֵּךְ)

> **Az előző szakasz vége:** …H1791. dek

> **Szakasz:** דֵּךְ demonstrative pronoun masculine this, feminine ⟦HELY⟧ only Ezra; Daniel uses דִּכֵּן (Egyptian and Cappadocian Aramaic זך (CIS^ii. 151 RŠS:361 B S-C^Pap. (feminine דכי דכא, ib.^F 6, 9), Lzb^Eph. i. 67); דֵּיכֵי ᵑ7, feminine דָּח; Arabic ذَاكَ; Ethiopic […] From דָּא זֶה, (feminine), with the affix ך (W^CG 110), thus literally = German dieser da. The plural is אִלֵּךְ, q. v.); — this (always after its substantive), Ezra 5:16 דֵח שֵׁשְׁבַּצַּר, 5:17 בֵּית־אֱלָהָא דֵךְ, 6:7-8, 12; feminine 4:13, 15, 16 (twice in verse); 4:19, 21 all קִרְיְתָא דָךְ, 5:8.

- A: `דָּח;`
- B: `דָּךְ;`

**Versek (TAHOT):**

- Ezsd 5:16: אֱדַיִן שֵׁשְׁבַּצַּר דֵּךְ אֲתָא יְהַב אֻשַּׁיָּ אדִּי בֵית אֱלָהָ אדִּי בִירוּשְׁלֶם וּמִן אֱדַיִן וְעַד כְּעַן מִתְבְּנֵא וְלָא שְׁלִם
- Ezsd 5:17: וּכְעַן הֵן עַל מַלְכָּ אטָב יִתְבַּקַּר בְּבֵית גִּנְזַיָּ אדִּי מַלְכָּ אתַמָּה דִּי בְּבָבֶל הֵן אִיתַי דִּי מִן כּוֹרֶשׁ מַלְכָּ אשִׂים טְעֵם לְמִבְנֵא בֵּית אֱלָהָ אדֵךְ בִּירוּשְׁלֶם וּרְעוּת מַלְכָּ אעַל דְּנָה יִשְׁלַח עֲלֶינָא
- Ezsd 6:7: שְׁבֻקוּ לַעֲבִידַת בֵּית אֱלָהָ אדֵךְ פַּחַת יְהוּדָיֵ אוּלְשָׂבֵי יְהוּדָיֵ אבֵּית אֱלָהָ אדֵךְ יִבְנוֹן עַל אַתְרֵהּ
- Ezsd 4:13: כְּעַן יְדִיעַ לֶהֱוֵא לְמַלְכָּ אדִּי הֵן קִרְיְתָ אדָךְ תִּתְבְּנֵא וְשׁוּרַיָּ היִשְׁתַּכְלְלוּן מִנְדָּה בְלוֹ וַהֲלָךְ לָא יִנְתְּנוּן וְאַפְּתֹם מַלְכִים תְּהַנְזִק
- Ezsd 4:19: וּמִנִּי שִׂים טְעֵם וּבַקַּרוּ וְהַשְׁכַּחוּ דִּי קִרְיְתָ אדָךְ מִן יוֹמָת עָלְמָ אעַל מַלְכִין מִתְנַשְּׂאָה וּמְרַד וְאֶשְׁתַּדּוּר מִתְעֲבֶד בַּהּ
- Ezsd 5:8: יְדִיעַ לֶהֱוֵא לְמַלְכָּ אדִּי אֲזַלְנָא לִיהוּד מְדִינְתָּ אלְבֵית אֱלָהָ ארַבָּ אוְהוּא מִתְבְּנֵא אֶבֶן גְּלָל וְאָע מִתְּשָׂם בְּכֻתְלַיָּ אוַעֲבִידְתָּ אדָךְ אָסְפַּרְנָא מִתְעַבְדָא וּמַצְלַח בְּיֶדְהֹם

**Sefaria (tévedhet):** דֵּךְ demonstr. pr. m. this, f. דָּךְ; only Ezr; Dn uses דִּכֵּן (Egyptian and Cappad. Aramaic זך (CIS ii. 151 RÉS

## T89b8a70a44fc (H6108 עֹ֫צֶם)

> **Az előző szakasz vége:** …עֹ֫צֶם noun [masculine] might, bones; —

> **Szakasz:** might, construct ׳י יָדִי Deut 8:17, ׳י יָָֽדְךָ Job 30:21; suffixעָצְמָהֿ Nahum 3:9 (Ges^§ 93e); + ׳בְּי רוּחז Isa 11:15 (Thes and others; for ⟦HELY⟧ ᵑ0).

> **A következő szakasz eleje:** 2 bones (collective): suffix עָצְמִי Psa 139:15 = my frame.…

- A: `ר ׳בַּעְיָם`
- B: `בַּעְיָם ר׳`

**Versek (TAHOT):**

- Ézs 11:15: וְהֶחֱרִים יְהוָה אֵת לְשׁוֹן יָם מִצְרַיִם וְהֵנִיף יָדוֹ עַל הַנָּהָר בַּעְיָם רוּחוֹ וְהִכָּהוּ לְשִׁבְעָה נְחָלִים וְהִדְרִיךְ בַּנְּעָלִים
- Náh 3:9: כּוּשׁ עָצְמָה וּמִצְרַיִם וְאֵין קֵצֶה פּוּט וְלוּבִים הָיוּ בְּעֶזְרָתֵךְ
- Jób 30:21: תֵּהָפֵךְ לְאַכְזָר לִי בְּעֹצֶם יָדְךָ תִשְׂטְמֵנִי
- 5Móz 8:17: וְאָמַרְתָּ בִּלְבָבֶךָ כֹּחִי וְעֹצֶם יָדִי עָשָׂה לִי אֶת הַחַיִל הַזֶּה

**Sefaria (tévedhet):** nincs

## T54aebaae5666 (H2645 חָפָה)

> **Az előző szakasz vége:** …Participle feminine נֶחְפָּה Psa 68:14 (כנפי יונה נ׳), with בְּ of material.

> **Szakasz:** Perfect (late) ⟦HELY⟧ 2Chr 3:9; Imperfect וַיְחַף2Chr 3:7; suffix וַיְחַפֵּהוּ3:5, 8; overlay followed by 2 accusative (one of material) 3:5 (twice in verse); 3:7-8, 9.

> **A következő szakasz eleje:** I. חֻפָּה II. חֻפָּה see below חפף. below…

- A: `חִפָּה2Che 2Chr 3:8;`
- B: `חִפָּה 2Chr 3:5;`

**Versek (TAHOT):**

- 2Krón 3:8: וַיַּעַשׂ אֶת בֵּית קֹדֶשׁ הַקֳּדָשִׁים אָרְכּוֹ עַל פְּנֵי רֹחַב הַבַּיִת אַמּוֹת עֶשְׂרִים וְרָחְבּוֹ אַמּוֹת עֶשְׂרִים וַיְחַפֵּהוּ זָהָב טוֹב לְכִכָּרִים שֵׁשׁ מֵאוֹת
- 2Krón 3:9: וּמִשְׁקָל לְמִסְמְרוֹת לִשְׁקָלִים חֲמִשִּׁים זָהָב וְהָעֲלִיּוֹת חִפָּה זָהָב
- 2Krón 3:7: וַיְחַף אֶת הַבַּיִת הַקֹּרוֹת הַסִּפִּים וְקִירוֹתָיו וְדַלְתוֹתָיו זָהָב וּפִתַּח כְּרוּבִים עַל הַקִּירוֹת
- 2Krón 3:5: וְאֵת הַבַּיִת הַגָּדוֹל חִפָּה עֵץ בְּרוֹשִׁים וַיְחַפֵּהוּ זָהָב טוֹב וַיַּעַל עָלָיו תִּמֹרִים וְשַׁרְשְׁרוֹת

**Sefaria (tévedhet):** Pt. f. נֶחְפָּה ψ 68:14 (כנפי יונה נ׳), c. בְּ of material. Pi. Pf. (late) חִפָּה 2 Ch 3:5, 9; Impf. וַיְחַף 2 Ch 3:7; sf. וַיְחַפֵּהוּ 2 Ch 3:5, 8

## T4c4715856ad7 (H6726 צִיּוֹן)

> **Az előző szakasz vége:** …H6726. Tsiyyon

> **Szakasz:** צִיּוֺן proper name, of a location Σ(ε)ιων; ⟦HELY⟧ Zion (Syriac ܨܶܗܝܘܿܢ, older form, according to Lag^Bn 84, compare 198); — צ׳ 2Sam 5:7 +; צִיּוֺ֫נָה Jer 4:6; — stronghold (of Jebusites), מְצֻדַת צ׳ captured by David, and made his residence 2Sam 5:7 = 1Chr 11:5 (both + הִיא עִיר דָּוִד), on southern part of east hill of Jerusalem, distinct from site of temple 1Kin 8:1 2Chr 5:2 (both מֵעִיר ד׳ הִיא צ׳), not elsewhere in narrative, but often in poets and prophets: as name of Jerusalem, from political point of view (sometimes = inhabitants), Amos 6:7 (|| הַר־שֹׁמְרוֺן), || יְרוּשָׁלַםִ Micah 3:10, 12 = Jer 26:18; Isa 4:3; 30:19; 40:9; 41:27; 52:1; 62:1; 64:9; Zeph 3:16; Zech 1:14, 17; Psalm 51:20 and (בַּת־צ׳) Isa 52:2; Micah 4:8 (|| ׳בַּת־יְרוּשׁ ), Lam 2:13 (|| id.), also (יוֺשֶׁבֶת צ׳) Jer 51:35; = Jerusalem also Isa 14:32; 33:5+, so especially in phrase בְּנוֺת צ׳ 3:16-17, 4:4; Song 3:11, בְּנֵי צ׳ Lam 4:2; Joel 2:23; Psa 149:2 (|| יִשְׂרָזֵל ), cf . Zech 9:13, יָלְדָה צ׳ אֶת־בָּנֶיהָ Isa 66:8, and even הַר־צ׳ 2Kin 19:31 = Isa 37:32 (both || ׳יְרוּשׁ ), 29:8 (|| אֲרִיאֵל 29:7), Obadiah 17, 21; Psa 48:12 (|| בְּנוֺת יְהוֺדָה 125:1; so also הַר־בַּת צ׳ Isa 16:1; and 10:32 Qr (Kt בית ׃ || ׳נִּבְעַת־יְרוּשׁ); compare מְרוֺם־צ׳ Jer 31:12; in following הַר־צ׳ might refer to temple-hill Isa 10:12 (+׳יְרוּשׁ), 31:4 (+גִּבְעָתָהּ = ׳יְרוּשׁ 31:5), Lam 5:18; Joel 3:5 (+ ׳יְרוּשׁ ); specifically of Jerusalem as abode of י׳ and place of his worship Amos 1:2; Isa 31:9; Zech 8:3; Micah 4:2 = Isa 2:3, Joel 4:16; Psa 102:22; 135:21; 147:12 (all ||…

> **A következő szakasz eleje:** צָיוֺן see ציה. צִיּוּן see צוה above.…

- A: `Ṣîyyôn,`
- B: `‚îyyôn,`

**Versek (TAHOT):**

- 2Sám 5:7: וַיִּלְכֹּד דָּוִד אֵת מְצֻדַת צִיּוֹן הִיא עִיר דָּוִד
- Jer 4:6: שְׂאוּ נֵס צִיּוֹנָ ההָעִיזוּ אַל תַּעֲמֹדוּ כִּי רָעָה אָנֹכִי מֵבִיא מִצָּפוֹן וְשֶׁבֶר גָּדוֹל

**Sefaria (tévedhet):** צִיּוֹן n.pr.loc. Σ(ε)ιων; Ṣîyyôn, Zion (Syriac ܨܶܗܝܘܿܢ, older form, according to LagBN 84, cf. 198);—צ׳

## T24b8ef2e3163 (H4277 מָחַק)

> **Az előző szakasz vége:** …[מֶחְקָר] see חקר.

> **Szakasz:** מחר (√ of following; be in front of meet, compare Assyrian ⟦HELY⟧ Dl^HWB 400 come to meet, receive [compare קִכֵּל], and Id^Prol 93; Sabean מחֿר receive, etc., noun id., token of favour, || gift, נחלת; DHM^ZMG xxxvii. 1883, 408).

- A: `maḫâru,`
- B: `ma—âru,`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** nincs

## T01ccf4166a3e (H3405 יְרִיחוֹ)

> **Az előző szakasz vége:** …H3405. Yericho

> **Szakasz:** or Yerecho or Yerichoh ⟦HELY⟧

> **A következő szakasz eleje:** proper name, of a location Jericho (on form see Baer on Josh 2:1; Jer 39:5 Kö^Einl. 49; √ and meaning dubious; according to Thes and others from רָוַח, = regio fragrans, the district abounding in palm…

- A: `יְרִיחוֺ, יְרִיחֹה, יְרֵחוֺ`
- B: `יְרֵחוֺ יְרִיחֹה, יְרִיחוֺ,`

**Versek (TAHOT):**

- 4Móz 22:1: וַיִּסְעוּ בְּנֵי יִשְׂרָאֵל וַיַּחֲנוּ בְּעַרְבוֹת מוֹאָב מֵעֵבֶר לְיַרְדֵּן יְרֵחוֹ
- 4Móz 26:3: וַיְדַבֵּר מֹשֶׁה וְאֶלְעָזָר הַכֹּהֵן אֹתָם בְּעַרְבֹת מוֹאָב עַל יַרְדֵּן יְרֵחוֹ לֵאמֹר
- 4Móz 26:63: אֵלֶּה פְּקוּדֵי מֹשֶׁה וְאֶלְעָזָר הַכֹּהֵן אֲשֶׁר פָּקְדוּ אֶת בְּנֵי יִשְׂרָאֵל בְּעַרְבֹת מוֹאָב עַל יַרְדֵּן יְרֵחוֹ
- 4Móz 31:12: וַיָּבִאוּ אֶל מֹשֶׁה וְאֶל אֶלְעָזָר הַכֹּהֵן וְאֶל עֲדַת בְּנֵי יִשְׂרָאֵל אֶת הַשְּׁבִי וְאֶת הַמַּלְקוֹחַ וְאֶת הַשָּׁלָל אֶל הַמַּחֲנֶה אֶל עַרְבֹת מוֹאָב אֲשֶׁר עַל יַרְדֵּן יְרֵחוֹ
- 4Móz 33:48: וַיִּסְעוּ מֵהָרֵי הָעֲבָרִים וַיַּחֲנוּ בְּעַרְבֹת מוֹאָב עַל יַרְדֵּן יְרֵחוֹ
- 4Móz 33:50: וַיְדַבֵּר יְהוָה אֶל מֹשֶׁה בְּעַרְבֹת מוֹאָב עַל יַרְדֵּן יְרֵחוֹ לֵאמֹר

**Sefaria (tévedhet):** nincs

## T587e0df67d68 (H5480 סוּךְ)

> **Az előző szakasz vége:** …I. [סִיךְ סוּךְ, verb pour in anointing, anoint (Late Hebrew Aramaic סוּךְ anoint); —

> **Szakasz:** Perfect2feminine singular וָסַכְתְּ consecutive Ruth 3:3; 1singular סָ֑כְתִּי Dan 10:3; Imperfect2masculine singular תָּסוּךְ Deut 28:40; Micah 6:15; 2feminine singular תָּסוּכִי 2Sam 14:2; 1singular suffix וָאֲסֻכֵֿךְ Ezek 16:9; 3masculine plural suffix ⟦HELY⟧ 28:15; also (probably) 3 masculine singular וַ֫יָּסֶךְ 2Sam 12:20 (Ges^§ 73f.); Infinitive absolute סוֺךְ Dan 10:3; apparently Imperfect passive is יִיסָ֔ךְ read יוסך Samaritan, compare Kö^i. 436 (and not

> **A következő szakasz eleje:** Hoph`al, compare Ges^l.c.); — anoint, in the toilet, often after washing; usually…

- A: `וַיְסֻכוּם2Chr`
- B: `וַיְסֻכוּם 2Chr`

**Versek (TAHOT):**

- 2Krón 28:15: וַיָּקֻמוּ הָאֲנָשִׁים אֲשֶׁר נִקְּבוּ בְשֵׁמוֹת וַיַּחֲזִיקוּ בַשִּׁבְיָה וְכָל מַעֲרֻמֵּיהֶם הִלְבִּישׁוּ מִן הַשָּׁלָל וַיַּלְבִּשׁוּם וַיַּנְעִלוּם וַיַּאֲכִלוּם וַיַּשְׁקוּם וַיְסֻכוּם וַיְנַהֲלוּם בַּחֲמֹרִים לְכָל כּוֹשֵׁל וַיְבִיאוּם יְרֵחוֹ עִיר הַתְּמָרִים אֵצֶל אֲחֵיהֶם וַיָּשׁוּבוּ שֹׁמְרוֹן
- Ez 16:9: וָאֶרְחָצֵךְ בַּמַּיִם וָאֶשְׁטֹף דָּמַיִךְ מֵעָלָיִךְ וָאֲסֻכֵךְ בַּשָּׁמֶן
- 2Sám 12:20: וַיָּקָם דָּוִד מֵהָאָרֶץ וַיִּרְחַץ וַיָּסֶךְ וַיְחַלֵּף שִׂמְלֹתָיו וַיָּבֹא בֵית יְהוָה וַיִּשְׁתָּחוּ וַיָּבֹא אֶל בֵּיתוֹ וַיִּשְׁאַל וַיָּשִׂימוּ לוֹ לֶחֶם וַיֹּאכַל
- 2Sám 14:2: וַיִּשְׁלַח יוֹאָב תְּקוֹעָ הוַיִּקַּח מִשָּׁם אִשָּׁה חֲכָמָה וַיֹּאמֶר אֵלֶיהָ הִתְאַבְּלִי נָא וְלִבְשִׁי נָא בִגְדֵי אֵבֶל וְאַל תָּסוּכִי שֶׁמֶן וְהָיִית כְּאִשָּׁה זֶה יָמִים רַבִּים מִתְאַבֶּלֶת עַל מֵת
- Mik 6:15: אַתָּה תִזְרַע וְלֹא תִקְצוֹר אַתָּה תִדְרֹךְ זַיִת וְלֹא תָסוּךְ שֶׁמֶן וְתִירוֹשׁ וְלֹא תִשְׁתֶּה יָּיִן
- Dán 10:3: לֶחֶם חֲמֻדוֹת לֹא אָכַלְתִּי וּבָשָׂר וָיַיִן לֹא בָא אֶל פִּי וְסוֹךְ לֹא סָכְתִּי עַד מְלֹאת שְׁלֹשֶׁת שָׁבֻעִים יָמִים

**Sefaria (tévedhet):** תָּסוּכִי 2 S 14:2; 1 s. sf. וָאֲסֻכֵֿךְ Ez 16:9; 3 mpl. sf. וַיְסֻכוּם 2 Ch 28:15; also (prob.) 3 ms. וַיָּ֫סֶךְ 2 S 12:20 (Ges§ 73

## T78748d5976a6 (H0259 אֶחָד)

> **Az előző szakasz vége:** … 33:14 it = in one way; Prov 28:18 read probably with ᵑ6 Lag Dy Bi בַּשָּׁ֑חַת; Judg 16:28 is rather 'vengeance for one of my two eyes' (see GFM). Jer 10:8 בְּאַחַת probably = in one, altogether. אחד.

> **Szakasz:** one . . . another, the one . . . the other א׳ ⟦HELY⟧ Exod 17:12; 18:3-4, Amos 4:7; 2Sam 12:1; Jer 24:2; 2Chr 3:17; Neh 4:11 +; 2Sam 14:6 read הָאֶחָד אֶת־אָחִיו for ᵐ5 האחד את־האחד We Dr; one after another, one by one, לְאַחַד אֶחָד Isa 27:12 compare Eccl 7:27.

> **A következő szakasz eleje:** 7 as ordinal, first (mostly P & late) Gen 1:5 (P) 2:11 (J) Exod 39:10 (P); absolute Job 42:14, Ezek 10:14 especially of first day of month Exod 40:2 (P) Ezra 3:6; 10:16-17, Neh 8:2; Hag 1:1; first yea…

- A: `֗֗֗ א׳`
- B: `א ׳֗֗֗`

**Versek (TAHOT):**

- 2Móz 17:12: וִידֵי מֹשֶׁה כְּבֵדִים וַיִּקְחוּ אֶבֶן וַיָּשִׂימוּ תַחְתָּיו וַיֵּשֶׁב עָלֶיהָ וְאַהֲרֹן וְחוּר תָּמְכוּ בְיָדָיו מִזֶּה אֶחָד וּמִזֶּה אֶחָד וַיְהִי יָדָיו אֱמוּנָה עַד בֹּא הַשָּׁמֶשׁ
- 2Móz 18:3: וְאֵת שְׁנֵי בָנֶיהָ אֲשֶׁר שֵׁם הָאֶחָד גֵּרְשֹׁם כִּי אָמַר גֵּר הָיִיתִי בְּאֶרֶץ נָכְרִיָּה
- Ámós 4:7: וְגַם אָנֹכִי מָנַעְתִּי מִכֶּם אֶת הַגֶּשֶׁם בְּעוֹד שְׁלֹשָׁה חֳדָשִׁים לַקָּצִיר וְהִמְטַרְתִּי עַל עִיר אֶחָת וְעַל עִיר אַחַת לֹא אַמְטִיר חֶלְקָה אַחַת תִּמָּטֵר וְחֶלְקָה אֲשֶׁר לֹא תַמְטִיר עָלֶיהָ תִּיבָשׁ
- 2Sám 12:1: וַיִּשְׁלַח יְהוָה אֶת נָתָן אֶל דָּוִד וַיָּבֹא אֵלָיו וַיֹּאמֶר לוֹ שְׁנֵי אֲנָשִׁים הָיוּ בְּעִיר אֶחָת אֶחָד עָשִׁיר וְאֶחָד רָאשׁ
- Jer 24:2: הַדּוּד אֶחָד תְּאֵנִים טֹבוֹת מְאֹד כִּתְאֵנֵי הַבַּכֻּרוֹת וְהַדּוּד אֶחָד תְּאֵנִים רָעוֹת מְאֹד אֲשֶׁר לֹא תֵאָכַלְנָה מֵרֹעַ
- 2Krón 3:17: וַיָּקֶם אֶת הָעַמּוּדִים עַל פְּנֵי הַהֵיכָל אֶחָד מִיָּמִין וְאֶחָד מֵהַשְּׂמֹאול וַיִּקְרָא שֵׁם הַיְמָנִי יָכִין וְשֵׁם הַשְּׂמָאלִי בֹּעַז

**Sefaria (tévedhet):** Je 10:8 בְּאַחַת prob. = in one, altogether. 6. one … another, the one … the other א׳ … א׳ Ex 17:12; 18:3, 4 Am 4:7 2 S 12:1 Je

## Tb7894038001e (H7714 שַׁדְרַךְ)

> **Az előző szakasz vége:** …ing dubious; Dl (compare COT Dr) Šudur-Aku, command of Aku; Jen^ThLZ 1895, 328 thinks Persian [*Khšatraka]; Köhler^ZA iv (1889), 50 conjectures מרדך, so Wkl^Altor. Forsch. iii. 47. 57 Zim^KAT 3. 396).

> **Szakasz:** שׁדשׁ (√of following; Sabean ⟦HELY⟧ six SabDenkm^90 Hom^Chrest. 47. 124; Arabic […] sixth (assimilation of last consonant), , six; Ethiopic […] six; Assyrian sudušu (s!) six-fold, seššu, sixth; compare also Aramaic שִׁתָּא שֵׁית,, , six, Nabataean שת, Palmyrene שתא Ldzb^383 SAC^118).

> **A következő szakasz eleje:** שַׁדְרַךְ proper name, masculine (compare Biblical Hebrew id.); — Dan 2:49; 3:12 11t. 3.…

- A: `סדתֿ, סתֿ,`
- B: `סתֿ סדתֿ,,`

**Versek (TAHOT):**

- Dán 1:7: וַיָּשֶׂם לָהֶם שַׂר הַסָּרִיסִים שֵׁמוֹת וַיָּשֶׂם לְדָנִיֵּאל בֵּלְטְשַׁאצַּר וְלַחֲנַנְיָה שַׁדְרַךְ וּלְמִישָׁאֵל מֵישַׁךְ וְלַעֲזַרְיָה עֲבֵד נְגוֹ

**Sefaria (tévedhet):** nincs

## Tdef64e9d3cd5 (H3612 כָּלֵב)

> **Az előző szakasz vége:** …H3612. Kaleb

> **Szakasz:** כָּלֵב proper name, masculine (Nabataean proper name כלבא Eut (Nö)^p. 55. כלבו Vog^Nab. 6; compare also We^Skizzen u. Vorarbeiten iii. 217; on כָּלֵב = dog-clan, see RS^K 17, 190 f., 219, 254); — son of יְפֻנֶּה (ᵐ5 ⟦HELY⟧ compare Lag^BN 78), called הַקְּנִזִּי (see קְנַז) in J E, Num 32:12; Josh 14:6, 14, compare 15:17 = Judg 1:13; 3:9 (where קְנַז is brother of כ׳), also 1Chr 4:15; treated as full Judahite only in P Num 13:6 (see GFM^Ju p. 30 f.) the one of the spies who (with Joshua) reported well of Canaan 14:6, 24, 30, 38; also 26:65; 34:19; Deut 1:36; Josh 14:13; 15:13-14, 16, 18; 21:12 (P = 1Chr 6:41) Judg 1:12, 14, 15, 20 (|| with Joshua 15); = clan of Caleb 1Sam 30:14 (distinguished from Judah). Caleb is called בֶּן־חֶצְרוֺן 1Chr 2:18, compare 2:19; 2:42; 2:46; 2:48; 2:49; 2:50 = כְּלוּבָ֑י 2:9; בְּכָלֵב אֶפְרָתָה 2:24, read perh בָּא כ׳, so ᵑ9 ᵐ5, compare Kau^AT (see אֶפְרָתָה above)

- A: `Ξαλεβ;`
- B: `Χαλεβ;`

**Versek (TAHOT):**

- 4Móz 32:12: בִּלְתִּי כָּלֵב בֶּן יְפֻנֶּה הַקְּנִזִּי וִיהוֹשֻׁעַ בִּן נוּן כִּי מִלְאוּ אַחֲרֵי יְהוָה
- Józs 14:6: וַיִּגְּשׁוּ בְנֵי יְהוּדָה אֶל יְהוֹשֻׁעַ בַּגִּלְגָּל וַיֹּאמֶר אֵלָיו כָּלֵב בֶּן יְפֻנֶּה הַקְּנִזִּי אַתָּה יָדַעְתָּ אֶת הַדָּבָר אֲשֶׁר דִּבֶּר יְהוָה אֶל מֹשֶׁה אִישׁ הָאֱלֹהִים עַל אֹדוֹתַי וְעַל אֹדוֹתֶיךָ בְּקָדֵשׁ בַּרְנֵעַ
- Józs 15:17: וַיִּלְכְּדָהּ עָתְנִיאֵל בֶּן קְנַז אֲחִי כָלֵב וַיִּתֶּן לוֹ אֶת עַכְסָה בִתּוֹ לְאִשָּׁה
- Bír 1:13: וַיִּלְכְּדָהּ עָתְנִיאֵל בֶּן קְנַז אֲחִי כָלֵב הַקָּטֹן מִמֶּנּוּ וַיִּתֶּן לוֹ אֶת עַכְסָה בִתּוֹ לְאִשָּׁה
- Bír 3:9: וַיִּזְעֲקוּ בְנֵי יִשְׂרָאֵל אֶל יְהוָה וַיָּקֶם יְהוָה מוֹשִׁיעַ לִבְנֵי יִשְׂרָאֵל וַיּוֹשִׁיעֵם אֵת עָתְנִיאֵל בֶּן קְנַז אֲחִי כָלֵב הַקָּטֹן מִמֶּנּוּ

**Sefaria (tévedhet):** nincs

## T1562d46c3dc7 (H3426 יֵשׁ)

> **Az előző szakasz vége:** …rases: — (a) after אִם and a participle, where an abiding intention is to be emphasized, Gen 24:42 אם־ישׁך־נא מצליח דרכי if thou art (really), prospering my way, 24:49; 43:4; Judg 6:36 (compare II. אין

> **Szakasz:** 2b). (b) יֵשׁ לְ = has (had), especially with pronouns לְךָ יֵשׁ לִי, יֵשׁ; etc., Gen 33:9 יֶשׁלִֿי רָב I have plenty, 33:11; 43:7 הישׁ לכם אח, 44:20 ישׁ לנו אב זקן, 1Sam 17:46 that they may know כי ישׁ אלהים לישׂראל that Israel has (emphatic) a god, 2Kin 4:2 מַהיֶּֿשׁלָֿכְי what hast thou ? Job 14:7 for a tree has (emphatic) hope (compare Ruth 1:12), Job 25:3; Job 28:1; Job 38:28 ׃הישׁ למטר אב Gen 39:5 (twice in verse); 39:8, ⟦HELY⟧ אשׁר יֶשׁלֿו all that had (39:4 without אשׁר, probably error). (c) with infinitive and לְ, is it possible to... ? 2Kin 4:13; הישׁ לדבר־לך can I speak for thee to the king? 2Chr 25:9; so לְ אִשׁ 2Sam 14:19 (compare אֵין לְ, below II. אַיִן

> **A következő szakasz eleje:** 5). (d)... יֵשׁ אֲשֶׁר (if) it was that... Num 9:20-21, there were some who... (with participle) Neh 5:2-3, 4 (compare Syriac […] for ὃ μὲν... ὃ δὲ ... Matt 13:8; PS^172). (e) יֶשׁלְֿאֵל יָדִי Gen 31:29 …

- A: `כל`
- B: `* F f כל`

**Versek (TAHOT):**

- 1Móz 39:8: וַיְמָאֵן וַיֹּאמֶר אֶל אֵשֶׁת אֲדֹנָיו הֵן אֲדֹנִי לֹא יָדַע אִתִּי מַה בַּבָּיִת וְכֹל אֲשֶׁר יֶשׁ לוֹ נָתַן בְּיָדִי
- 1Móz 39:5: וַיְהִי מֵאָז הִפְקִיד אֹתוֹ בְּבֵיתוֹ וְעַל כָּל אֲשֶׁר יֶשׁ לוֹ וַיְבָרֶךְ יְהוָה אֶת בֵּית הַמִּצְרִי בִּגְלַל יוֹסֵף וַיְהִי בִּרְכַּת יְהוָה בְּכָל אֲשֶׁר יֶשׁ לוֹ בַּבַּיִת וּבַשָּׂדֶה
- 1Móz 39:4: וַיִּמְצָא יוֹסֵף חֵן בְּעֵינָיו וַיְשָׁרֶת אֹתוֹ וַיַּפְקִדֵהוּ עַל בֵּיתוֹ וְכָל יֶשׁ לוֹ נָתַן בְּיָדוֹ
- Jób 38:28: הֲיֵשׁ לַמָּטָר אָב אוֹ מִי הוֹלִיד אֶגְלֵי טָל
- Jób 28:1: כִּי יֵשׁ לַכֶּסֶף מוֹצָא וּמָקוֹם לַזָּהָב יָזֹקּוּ
- Jób 25:3: הֲיֵשׁ מִסְפָּר לִגְדוּדָיו וְעַל מִי לֹא יָקוּם אוֹרֵהוּ

**Sefaria (tévedhet):** nincs

## T2de778985f27 (H1870 דֶּ֫רֶךְ)

> **Az előző szakasz vége:** …habit of animals, ants Prov 6:6 (plural)

> **Szakasz:** figurative of course of life, or action, undertakings, etc. לֹא תַצְלִיחַ אֶת־דְּרָכֶיךָ Deut 28:29 compare Josh 1:8 (D) 1Sam 18:14; 2Sam 22:33 = Psa 18:33; Job 3:23; 8:19; 17:9; 22:28; 24:23; 31:4; 34:21; Psa 10:5; 35:6; 37:5; 37:7; 37:23; 91:11; 102:24; 119:37; 128:1; 139:3; 146:9; Prov 2:8; 3:6, 23; 11:5; 20:24; 29:27; 31:3; Isa 40:27; 45:13; 48:15; 55:8-9, Jer 2:36; 10:23; 12:1; 23:12; Lam 3:9, 11; Hosea 2:8; 9:8; 10:13; Amos 2:7 (ד׳ עְנָוִים); thrice (Chronicles) in summary of a king's life, of Abijah וּדְרָכָיו ⟦HELY⟧ 13:22; of Jotham וְכָל־מִלְחֲמֹתָיו וּדְרָכָיו27:7; of Ahaz וְכָל־דְּרָכָיו הָרִאשֹׁנִים וְהָאַחֲרוֺנִים28:26; ד׳ אֹרְחֹתֶיךָ Isa 3:12 compare also 30:11; and 57:18; = gain 56:11, pleasure, etc. 58:13.

> **A következő szakasz eleje:** 6. a. of moral action and character הִשְׁחִית כָּלבָּֿשָׂר אֶת־דַּרְכּוֺ עַל־הָאָרֶץ Gen 6:12 (P); compare Jer 3:21; יִשְׁמְרוּ אֶת־דַּרְכָּם 1Kin 2:4; 8:25 2Chr 6:16; compare 6:39 6:30; הֵכִין דְּרָכָיו…

- A: `וּדְבָרָיו 2Chr`
- B: `וּדְבָרָיו2Chr`

**Versek (TAHOT):**

- 2Krón 13:22: וְיֶתֶר דִּבְרֵי אֲבִיָּה וּדְרָכָיו וּדְבָרָיו כְּתוּבִים בְּמִדְרַשׁ הַנָּבִיא עִדּוֹ
- 2Krón 27:7: וְיֶתֶר דִּבְרֵי יוֹתָם וְכָל מִלְחֲמֹתָיו וּדְרָכָיו הִנָּם כְּתוּבִים עַל סֵפֶר מַלְכֵי יִשְׂרָאֵל וִיהוּדָה
- Ámós 2:7: הַשֹּׁאֲפִים עַל עֲפַר אֶרֶץ בְּרֹאשׁ דַּלִּים וְדֶרֶךְ עֲנָוִים יַטּוּ וְאִישׁ וְאָבִיו יֵלְכוּ אֶל הַנַּעֲרָה לְמַעַן חַלֵּל אֶת שֵׁם קָדְשִׁי
- Hós 10:13: חֲרַשְׁתֶּם רֶשַׁע עַוְלָתָה קְצַרְתֶּם אֲכַלְתֶּם פְּרִי כָחַשׁ כִּי בָטַחְתָּ בְדַרְכְּךָ בְּרֹב גִּבּוֹרֶיךָ
- Hós 9:8: צֹפֶה אֶפְרַיִם עִם אֱלֹהָי נָבִיא פַּח יָקוֹשׁ עַל כָּל דְּרָכָיו מַשְׂטֵמָה בְּבֵית אֱלֹהָיו
- 2Krón 28:26: וְיֶתֶר דְּבָרָיו וְכָל דְּרָכָיו הָרִאשֹׁנִים וְהָאַחֲרוֹנִים הִנָּם כְּתוּבִים עַל סֵפֶר מַלְכֵי יְהוּדָה וְיִשְׂרָאֵל

**Sefaria (tévedhet):** 2:7 (ד׳ עְנָוִים); thrice (Ch) in summary of a king’s life, of Abijah וּדְרָכָיו וּדְבָרָיו 2 Ch 13:22; of Jotham וְכָל־מִלְחֲמֹתָיו וּדְרָכָיו 2 Ch 27:7; of Ahaz וְכָל

## Tbd2f7dd11a2f (H9004 כ)

> **Az előző szakasz vége:** …8:21 כָּאִישׁ גְּבוּרָתוֺ, Hab 2:5 וְהוּא כַמָּוֶת, Psa 17:14; 89:30 וכסאו כימי שׁמים (of time: so Psalm 17:37), 125:1, etc.; after a verb, כְּ היה to become the like of (like), Gen 3:5 + often (see היה

> **Szakasz:** II. 2 c), compare after שִׂים Gen 13:16 +, נתן 42:30 +, שִׁית Psa 83:12 +, שִׁוָּה 18:34, נֶחְשַׁב 44:23 +, נִמְשַׁל 49:13, הִרְבָּה Gen 22:17 +; add כָּאֵלֶּה כָּזֹאת, the like of this (these), i.e. tale, talia (whether nom. or accusative) Judg 13:23; 15:7; 20:30; Lev 10:19 + (see אֵלֶּה זֹאת,). Cases such as to give or reward a man ⟦HELY⟧ etc., the like of his doings, etc., 2Sam 3:39; 1Kin 8:32; Psa 18:25; 28:4, to speak הזה כדבר or כדברים האלה Gen 18:25; 24:28 +?

> **A következő szakasz eleje:** c. as an accusative of mode or limitation, in or with the like of (= like, as according to, κατά); — (1) expressing conformity to a standard or rule: Gen 1:26 let us make man כדמותנו according to our …

- A: `כמעשׂהו, כרעתו,`
- B: `כרעתו כמעשׂהו,,`

**Versek (TAHOT):**

- 2Sám 3:39: וְאָנֹכִי הַיּוֹם רַךְ וּמָשׁוּחַ מֶלֶךְ וְהָאֲנָשִׁים הָאֵלֶּה בְּנֵי צְרוּיָה קָשִׁים מִמֶּנִּי יְשַׁלֵּם יְהוָה לְעֹשֵׂה הָרָעָה כְּרָעָתוֹ
- 1Kir 8:32: וְאַתָּה תִּשְׁמַע הַשָּׁמַיִם וְעָשִׂיתָ וְשָׁפַטְתָּ אֶת עֲבָדֶיךָ לְהַרְשִׁיעַ רָשָׁע לָתֵת דַּרְכּוֹ בְּרֹאשׁוֹ וּלְהַצְדִּיק צַדִּיק לָתֶת לוֹ כְּצִדְקָתוֹ
- Zsolt 18:25: וַיָּשֶׁב יְהוָה לִי כְצִדְקִי כְּבֹר יָדַי לְנֶגֶד עֵינָיו
- 3Móz 10:19: וַיְדַבֵּר אַהֲרֹן אֶל מֹשֶׁה הֵן הַיּוֹם הִקְרִיבוּ אֶת חַטָּאתָם וְאֶת עֹלָתָם לִפְנֵי יְהוָה וַתִּקְרֶאנָה אֹתִי כָּאֵלֶּה וְאָכַלְתִּי חַטָּאת הַיּוֹם הַיִּיטַב בְּעֵינֵי יְהוָה
- Zsolt 28:4: תֶּן לָהֶם כְּפָעֳלָם וּכְרֹעַ מַעַלְלֵיהֶם כְּמַעֲשֵׂה יְדֵיהֶם תֵּן לָהֶם הָשֵׁב גְּמוּלָם לָהֶם
- Bír 20:30: וַיַּעֲלוּ בְנֵי יִשְׂרָאֵל אֶל בְּנֵי בִנְיָמִן בַּיּוֹם הַשְּׁלִישִׁי וַיַּעַרְכוּ אֶל הַגִּבְעָה כְּפַעַם בְּפָעַם

**Sefaria (tévedhet):** nincs

## Tfe481059ff3d (H0663 אֲפֵק)

> **Az előző szakasz vége:** …H663. Apheq

> **Szakasz:** אֲפִיק אֲפֵק (Judg 1:31) proper name, of a location Aphek (perhaps enclosure, or fortress). **now probable that 1 should include Josh 12:18; 1Sam 4:1; 29:1 and 2Kin 13:22: ᵐ5L; town not near Jezreel, but at north end of philistine plain; compare ᵐ5L^i. with ⟦HELY⟧ 254 Dr^1Sam 29:11 RS^OTJC 2.435 GASm^Geogr. 400 f. Buhl^Geogr. 212 (and N.) Bu^RS 235 f.; more doubtful are 1Kin 20:26; 20:30; 2Kin 13:17 (Kit 1Kin 20:26); these, with Josh 19:30; Judg 1:31, might denote an Aphek near Jezreel.

> **A következő szakasz eleje:** 1 city near Jezreel (Assyrian Apḳu, compare Dl^Pa 287) Josh 12:18; 1Sam 29:1 (אֲפֵ֑קָה, so) 1Kin 20:26, 30 compare 2Kin 13:17…

- A: `We^Comp.`
- B: `We^compare`

**Versek (TAHOT):**

- 1Sám 29:11: וַיַּשְׁכֵּם דָּוִד הוּא וַאֲנָשָׁיו לָלֶכֶת בַּבֹּקֶר לָשׁוּב אֶל אֶרֶץ פְּלִשְׁתִּים וּפְלִשְׁתִּים עָלוּ יִזְרְעֶאל
- 2Kir 13:22: וַחֲזָאֵל מֶלֶךְ אֲרָם לָחַץ אֶת יִשְׂרָאֵל כֹּל יְמֵי יְהוֹאָחָז
- 1Sám 29:1: וַיִּקְבְּצוּ פְלִשְׁתִּים אֶת כָּל מַחֲנֵיהֶם אֲפֵקָ הוְיִשְׂרָאֵל חֹנִים בַּעַיִן אֲשֶׁר בְּיִזְרְעֶאל
- 1Sám 4:1: וַיְהִי דְבַר שְׁמוּאֵל לְכָל יִשְׂרָאֵל וַיֵּצֵא יִשְׂרָאֵל לִקְרַאת פְּלִשְׁתִּים לַמִּלְחָמָה וַיַּחֲנוּ עַל הָאֶבֶן הָעֵזֶר וּפְלִשְׁתִּים חָנוּ בַאֲפֵק
- 1Kir 20:26: וַיְהִי לִתְשׁוּבַת הַשָּׁנָה וַיִּפְקֹד בֶּן הֲדַד אֶת אֲרָם וַיַּעַל אֲפֵקָ הלַמִּלְחָמָה עִם יִשְׂרָאֵל
- Józs 12:18: מֶלֶךְ אֲפֵק אֶחָד מֶלֶךְ לַשָּׁרוֹן אֶחָד

**Sefaria (tévedhet):** not near Jezreel but at N. end of Philistine plain; cf. 𝔊Ll.c. WeComp 254 Dr 1 S 29:11 RSOTJC 2, 435 GASmGeogr. 400 f. BuhlGeogr. 212 (and N.) BuRS 235 f

## Tc8826cf8a0fa (H7812 שָׁחָה)

> **Az előző szakasz vége:** …Imperfect3masculine singular suffix יַשְׁחֶ֑נָּה Prov 12:25, figurative, anxiety depresses it (that is לֵב; opposed to שִׂמֵּחַ).

> **Szakasz:** (Ges^§ 75kk) Perfect3masculine singular הִשְׁתַּחֲוָה Ezek 46:2; 2masculine singular הִשְׁתַּחֲוִ֫יתָ Deut 4:19 3t.; 1 singular הִשְׁתַּחֲוֵ֫יתִי 1Sam 16:4 2t.; 3 masculine plural הִשְׁתַּחֲווּ Jer 8:2, etc.; Imperfect יִשְׁתַּחֲוֶה 2Sam 15:32 3t.; apocopatic יִשְׁתַּ֫חוּ Isa 44:17 +; 3 masculine plural יִשְׁתַּחֲווּ Gen 49:8 +; 2 feminine plural תִּשְׁתַּחֲוֶ֫יןָ 33:6; 37:7, etc.; Imperative feminine singular הִשְׁתַּחֲוִי Psa 45:12; masculine plural הִשְׁתַּחֲווּ 29:2 +; Infinitive construct ⟦HELY⟧ Gen 37:10 +; suffix מִשְׁתַּחֲוֶי 2Kin 5:18 (but ᵑ9 ᵐ5 and modern חֲוֺתוֺ-); Participle מִשְׁתַּחֲוֶה 19:37, etc.; מִשְׁתַּחֲוִיתֶּם Ezek 8:16, read וִים- all modern; —

> **A következő szakasz eleje:** 1 bow down, prostrate oneself, before a monarch or superior, in homage, etc.:…

- A: `הִשְׁתַּחֲוֺת`
- B: `הִשְׁשַׁתַּחֲוֺת`

**Versek (TAHOT):**

- 1Móz 37:10: וַיְסַפֵּר אֶל אָבִיו וְאֶל אֶחָיו וַיִּגְעַר בּוֹ אָבִיו וַיֹּאמֶר לוֹ מָה הַחֲלוֹם הַזֶּה אֲשֶׁר חָלָמְתָּ הֲבוֹא נָבוֹא אֲנִי וְאִמְּךָ וְאַחֶיךָ לְהִשְׁתַּחֲוֹת לְךָ אָרְצָ ה
- Zsolt 29:2: הָבוּ לַיהוָה כְּבוֹד שְׁמוֹ הִשְׁתַּחֲווּ לַיהוָה בְּהַדְרַת קֹדֶשׁ
- 2Kir 5:18: לַדָּבָר הַזֶּה יִסְלַח יְהוָה לְעַבְדֶּךָ בְּבוֹא אֲדֹנִי בֵית רִמּוֹן לְהִשְׁתַּחֲוֹת שָׁמָּ הוְהוּא נִשְׁעָן עַל יָדִי וְהִשְׁתַּחֲוֵיתִי בֵּית רִמֹּן בְּהִשְׁתַּחֲוָיָתִי בֵּית רִמֹּן יִסְלַח יְהוָה לְעַבְדְּךָ בַּדָּבָר הַזֶּה
- Zsolt 45:12: וְיִתְאָו הַמֶּלֶךְ יָפְיֵךְ כִּי הוּא אֲדֹנַיִךְ וְהִשְׁתַּחֲוִי לוֹ
- 2Kir 19:37: וַיְהִי הוּא מִשְׁתַּחֲוֶה בֵּית נִסְרֹךְ אֱלֹהָיו וְאַדְרַמֶּלֶךְ וְשַׂרְאֶצֶר בָּנָיו הִכֻּהוּ בַחֶרֶב וְהֵמָּה נִמְלְטוּ אֶרֶץ אֲרָרָט וַיִּמְלֹךְ אֵסַר חַדֹּן בְּנוֹ תַּחְתָּיו
- 1Móz 37:7: וְהִנֵּה אֲנַחְנוּ מְאַלְּמִים אֲלֻמִּים בְּתוֹךְ הַשָּׂדֶה וְהִנֵּה קָמָה אֲלֻמָּתִי וְגַם נִצָּבָה וְהִנֵּה תְסֻבֶּינָה אֲלֻמֹּתֵיכֶם וַתִּשְׁתַּחֲוֶיןָ לַאֲלֻמָּתִי

**Sefaria (tévedhet):** 7, etc.; Imv. fs. הִשְׁתַּחֲוִי ψ 45:12; mpl. הִשְׁתַּחֲווּ 29:2 +; Inf. cstr. הִשְׁתַּחֲוֹת Gn 37:10 +; sf. הִשְׁתַּחֲוָיָ֙תִי֙ 2 K 5:18 (but 𝔊 𝔙 and mod

## T1def62a88595 (H7031 קַל)

> **Az előző szakasz vége:** …H7031. qal

> **Szakasz:** קַל adjective light, swift, fleet; — masculine singular ק׳ Amos 2:15 +, קָ֑ל ⟦HELY⟧ 2:14; feminine singular קַלָּה Jer 2:23; plural קַלִּים Isa 18:2+; — קַל בְּרַגְלָיו light with his feet Amos 2:15; 2Sam 2:18; ק׳, alone, swift, messengers Isa 18:2, pursuers Lam 4:19 (מִן compare), camel Jer 2:23, cloud Isa 19:1; of swift vanishing of wicked Job 24:18 (Bu קַלּוּ for קַל הוּא); as substantive Amos 2:14; Jer 46:6; Eccl 9:11, = swift (horse) Isa 30:16; קַל as adverb, swiftly (+ מְהֵרָה) 5:26; Joel 4:4.

- A: `Amos`
- B: `vAmos`

**Versek (TAHOT):**

- Ámós 2:14: וְאָבַד מָנוֹס מִקָּל וְחָזָק לֹא יְאַמֵּץ כֹּחוֹ וְגִבּוֹר לֹא יְמַלֵּט נַפְשׁוֹ
- Ámós 2:15: וְתֹפֵשׂ הַקֶּשֶׁת לֹא יַעֲמֹד וְקַל בְּרַגְלָיו לֹא יְמַלֵּט וְרֹכֵב הַסּוּס לֹא יְמַלֵּט נַפְשׁוֹ
- Jer 2:23: אֵיךְ תֹּאמְרִי לֹא נִטְמֵאתִי אַחֲרֵי הַבְּעָלִים לֹא הָלַכְתִּי רְאִי דַרְכֵּךְ בַּגַּיְא דְּעִי מֶה עָשִׂית בִּכְרָה קַלָּה מְשָׂרֶכֶת דְּרָכֶיהָ
- Ézs 18:2: הַשֹּׁלֵחַ בַּיָּם צִירִים וּבִכְלֵי גֹמֶא עַל פְּנֵי מַיִם לְכוּ מַלְאָכִים קַלִּים אֶל גּוֹי מְמֻשָּׁךְ וּמוֹרָט אֶל עַם נוֹרָא מִן הוּא וָהָלְאָה גּוֹי קַו קָו וּמְבוּסָה אֲשֶׁר בָּזְאוּ נְהָרִים אַרְצוֹ
- 2Sám 2:18: וַיִּהְיוּ שָׁם שְׁלֹשָׁה בְּנֵי צְרוּיָה יוֹאָב וַאֲבִישַׁי וַעֲשָׂהאֵל וַעֲשָׂהאֵל קַל בְּרַגְלָיו כְּאַחַד הַצְּבָיִם אֲשֶׁר בַּשָּׂדֶה

**Sefaria (tévedhet):** swift vanishing of wicked Jb 24:18 (Bu קַלּוּ for קַל הוּא); as subst. Am 2:14; Je 46:6; Ec 9:11, = swift (horse) Is 30:16; קַל as adv

## T5e8e56ab7282 (H4938 מִשְׁעֶ֫נֶת)

> **Az előző szakasz vége:** …H4938. mish

> **Szakasz:** ⟦HELY⟧ noun feminine id., see foregoing (masculine and feminine to exhaust the category = support of every kind).

> **A következő szakasz eleje:** מִשְׁעֶ֫נֶת noun feminine staff; — absolute Judg 6:21; 2Kin 4:31; construct 18:21 +; suffix מִשְׁעַנְתּוֺ Exod 21:19; Zech 8:4, etc.; plural suffix מִשְׁעֲנֹתָם Num 21:18; — staff, Exod 21:19 (E) Num 21:…

- A: `מַשְׁעֵנָה`
- B: `'enah מַשְׁעֵנָה`

**Versek (TAHOT):**

- nincs

**Sefaria (tévedhet):** nincs

## T7b6e9a8c4ed8 (H7138 קָרֹב)

> **Az előző szakasz vége:** …+ אֶל person Gen 45:10; Deut 13:8; 22:2; Josh 9:16; 1 Chronicles 12:41 (van d. H. v40); הַקּ׳ אֶל Exod 12:4 the nearest to; with suffix קְרֹבוֺ 32:27, i.e. his neighbour.

> **Szakasz:** absolute (opposed to or + רחוק, oft,= near and far, i.e. all without distinction), Ezek 6:12; Isa 57:19; Prov 27:10; plural Isa 33:13; Jer 25:26; Dan 9:7; Est 9:20; Ezek 22:5; ק׳ of distress, personified, Psa 22:12.; — Ezek 23:5, 12 Co Berthol read קְרוּאִים famous; Toy רַבִּים (compare Jer 39:13); Hpt in Toy Krae conjectures קְרוֺדִים (Assyrian ⟦HELY⟧ warrior).

> **A következő szakasz eleje:** c. of near relationship, + אֶל person2 Sam 2Sam 19:43; Lev 21:2-3, 25:25 (all H), Num 27:11 (P); ל pers Neh 13:4; Ruth 2:20; + מִן compare 3:12; of intimacy, קְרֹבוֺ Psa 15:3 (|| רֵעֵהוּ), קְרוֺבַי Jo…

- A: `ḳurâdu,`
- B: `‡urâ du,`

**Versek (TAHOT):**

- Jer 39:13: וַיִּשְׁלַח נְבוּזַרְאֲדָן רַב טַבָּחִים וּנְבוּשַׁזְבָּן רַב סָרִיס וְנֵרְגַל שַׂר אֶצֶר רַב מָג וְכֹל רַבֵּי מֶלֶךְ בָּבֶל
- Ez 23:5: וַתִּזֶן אָהֳלָה תַּחְתָּי וַתַּעְגַּב עַל מְאַהֲבֶיהָ אֶל אַשּׁוּר קְרוֹבִים

**Sefaria (tévedhet):** read קְרוּאִים famous; Toy רַבִּים (cf. Je 39:13); Hpt in Toy Krae conj. קְרוֹדִים (Assyrian ḳurâdu, warrior). c. of near relationship, + אֶל pers. 2 S 19:43; Lv 21:2

## T8f2b050c4cb8 (H9005 ל)

> **Az előző szakasz vége:** …ith human subject Gen 49:28; Judg 14:7; 1Kin 2:19 and elsewhere (Gie^42f.: אל דבר is more common), יד נשׂא נדר, הגיד, הודה, זמּר, זבח, (in oath) Ezek 20:5-6, 23; Psa 106:26, שָׁר נשׁבע, הריע, קִטֵר, etc.

> **Szakasz:** with verbs of giving, leaving, bringing, offering etc., as הִפִּיל הביא, allot (Josh 13:6), עזב הסגיר, נתן, Psa 16:9 abandon to Sheol Isa 18:6, ⟦HELY⟧ Lev 17:4, שׁוב = to be returned Deut 28:31, השׁיב = bring back 22:1, = requite 2Sam 16:12, שִׁלַּח, etc.

> **A következő szakasz eleje:** d. with verbs of dealing, acting towards (whether with friendly or hostile intent), as ל עשׂה Gen 19:8 + often, ל גמל Isa 3:9; so with חָטָא הֵמַר, הֵרַע, הֵייטִב, to sin against (Gen 20:9 +), אָשָׁם to…

- A: `הקריבּ`
- B: `הקריב`

**Versek (TAHOT):**

- 3Móz 17:4: וְאֶל פֶּתַח אֹהֶל מוֹעֵד לֹא הֱבִיאוֹ לְהַקְרִיב קָרְבָּן לַיהוָה לִפְנֵי מִשְׁכַּן יְהוָה דָּם יֵחָשֵׁב לָאִישׁ הַהוּא דָּם שָׁפָךְ וְנִכְרַת הָאִישׁ הַהוּא מִקֶּרֶב עַמּוֹ
- Ézs 18:6: יֵעָזְבוּ יַחְדָּו לְעֵיט הָרִים וּלְבֶהֱמַת הָאָרֶץ וְקָץ עָלָיו הָעַיִט וְכָל בֶּהֱמַת הָאָרֶץ עָלָיו תֶּחֱרָף
- Zsolt 16:9: לָכֵן שָׂמַח לִבִּי וַיָּגֶל כְּבוֹדִי אַף בְּשָׂרִי יִשְׁכֹּן לָבֶטַח
- 5Móz 28:31: שׁוֹרְךָ טָבוּחַ לְעֵינֶיךָ וְלֹא תֹאכַל מִמֶּנּוּ חֲמֹרְךָ גָּזוּל מִלְּפָנֶיךָ וְלֹא יָשׁוּב לָךְ צֹאנְךָ נְתֻנוֹת לְאֹיְבֶיךָ וְאֵין לְךָ מוֹשִׁיעַ
- Józs 13:6: כָּל יֹשְׁבֵי הָהָר מִן הַלְּבָנוֹן עַד מִשְׂרְפֹת מַיִם כָּל צִידֹנִים אָנֹכִי אוֹרִישֵׁם מִפְּנֵי בְּנֵי יִשְׂרָאֵל רַק הַפִּלֶהָ לְיִשְׂרָאֵל בְּנַחֲלָה כַּאֲשֶׁר צִוִּיתִיךָ
- 5Móz 22:1: לֹא תִרְאֶה אֶת שׁוֹר אָחִיךָ אוֹ אֶת שֵׂיוֹ נִדָּחִים וְהִתְעַלַּמְתָּ מֵהֶם הָשֵׁב תְּשִׁיבֵם לְאָחִיךָ

**Sefaria (tévedhet):** nincs

## Ta853544d645c (H3470 יְשַׁעְיָ֫הוּ)

> **Az előző szakasz vége:** …'yah יְשַׁעְיָ֫הוּ proper name, masculine (salvation of Yah; compare אֱלִישָׁע above; ישעאל on scarab ClGann^JAs 1883, Fev.-Mars, 135, No. 8) —

> **Szakasz:** Isaiah, son of Amos, the prophet: Isa 1:1 15t. Isaiah; 2Kin 19:2 12t. Kings; 2Chr 26:22; 32:20, 32; ᵐ5 ⟦HELY⟧ ᵑ9 Isaias.

> **A következő szakasz eleje:** 2 one of the children of Jeduthun 1Chr 25:3, 15, ᵐ5 Ισαια, etc.…

- A: `Ησαιας,`
- B: `Ηξαιας,`

**Versek (TAHOT):**

- 2Krón 32:20: וַיִּתְפַּלֵּל יְחִזְקִיָּהוּ הַמֶּלֶךְ וִישַׁעְיָהוּ בֶן אָמוֹץ הַנָּבִיא עַל זֹאת וַיִּזְעֲקוּ הַשָּׁמָיִם
- 2Krón 26:22: וְיֶתֶר דִּבְרֵי עֻזִּיָּהוּ הָרִאשֹׁנִים וְהָאֲחֲרֹנִים כָּתַב יְשַׁעְיָהוּ בֶן אָמוֹץ הַנָּבִיא
- 2Kir 19:2: וַיִּשְׁלַח אֶת אֶלְיָקִים אֲשֶׁר עַל הַבַּיִת וְשֶׁבְנָא הַסֹּפֵר וְאֵת זִקְנֵי הַכֹּהֲנִים מִתְכַּסִּים בַּשַּׂקִּים אֶל יְשַׁעְיָהוּ הַנָּבִיא בֶּן אָמוֹץ
- Ézs 1:1: חֲזוֹן יְשַׁעְיָהוּ בֶן אָמוֹץ אֲשֶׁר חָזָה עַל יְהוּדָה וִירוּשָׁלִָם בִּימֵי עֻזִּיָּהוּ יוֹתָם אָחָז יְחִזְקִיָּהוּ מַלְכֵי יְהוּדָה

**Sefaria (tévedhet):** nincs

## T81f97e830c7e (H6970 קוֹעַ)

> **Az előző szakasz vége:** …H6970. Qoa

> **Szakasz:** קוֺעַ proper name, of a people named with Babylonian, Chaldean, Assyrian, (פְּקוֺד וְ)שׁוֺעַ וְק׳ Ezek 23:23 ⟦HELY⟧ identification by Dl^Pa 235 with Assyrian Sutû, Kutû (abbreviated Su (? see שׁוֺעַ) and [by inference] Ku), east of Tigris, on border of Elam and Media; compare COT^23:23 Dr^Hast. iii, KOA; but קוֺעַ = Kutû now doubted by Wkl^Altor, Forsch. ii. 2 (1899), 54.

- A: `Šô±a and †ô±a;`
- B: `Šôʿa and Ḳôʿa;`

**Versek (TAHOT):**

- Ez 23:23: בְּנֵי בָבֶל וְכָל כַּשְׂדִּים פְּקוֹד וְשׁוֹעַ וְקוֹעַ כָּל בְּנֵי אַשּׁוּר אוֹתָם בַּחוּרֵי חֶמֶד פַּחוֹת וּסְגָנִים כֻּלָּם שָׁלִשִׁים וּקְרוּאִים רֹכְבֵי סוּסִים כֻּלָּם

**Sefaria (tévedhet):** nincs

## Tf16b6f1f073c (H5666 עָבָה)

> **Az előző szakasz vége:** …ve), Jer 14:4 **< read חַתּוּ הָאֲדָמָה וְעֹבְדֵי Duhm, compare ᵐ5. חַ֫תָּה ׳ב הָאֲדָמָה on account of the ground, (which) is dismayed, Job 20:2 וּבַעֲבוּר חוּשִׁי בִּי read ׳וב זֹאת, or וּבַעֲבוּרָהּ.

> **Szakasz:** followed by infinitive (compare לְמַעַן), in order to, Exod 9:16 ב׳ הַרְאֹתְךָ אֶת־כֹּחִי, 1Sam 1:6; 2Sam 10:3 ⟦HELY⟧ 18:18: so לְבַעֲבוּר Exod 20:20; 2Sam 14:20; 17:14; בעבור לְ 1Chr 19:3 (|| 2Sam 10:3, no לְ).

> **A következő szakasz eleje:** 2 as…

- A: `את־העיר ׳ב הֲּקֹר,`
- B: `ב׳ חֲקֹר את־העיר,`

**Versek (TAHOT):**

- 2Sám 10:3: וַיֹּאמְרוּ שָׂרֵי בְנֵי עַמּוֹן אֶל חָנוּן אֲדֹנֵיהֶם הַמְכַבֵּד דָּוִד אֶת אָבִיךָ בְּעֵינֶיךָ כִּי שָׁלַח לְךָ מְנַחֲמִים הֲלוֹא בַּעֲבוּר חֲקוֹר אֶת הָעִיר וּלְרַגְּלָהּ וּלְהָפְכָהּ שָׁלַח דָּוִד אֶת עֲבָדָיו אֵלֶיךָ
- 2Sám 18:18: וְאַבְשָׁלֹם לָקַח וַיַּצֶּב לוֹ בְחַיָּיו אֶת מַצֶּבֶת אֲשֶׁר בְּעֵמֶק הַמֶּלֶךְ כִּי אָמַר אֵין לִי בֵן בַּעֲבוּר הַזְכִּיר שְׁמִי וַיִּקְרָא לַמַּצֶּבֶת עַל שְׁמוֹ וַיִּקָּרֵא לָהּ יַד אַבְשָׁלֹם עַד הַיּוֹם הַזֶּה
- 1Sám 1:6: וְכִעֲסַתָּה צָרָתָהּ גַּם כַּעַס בַּעֲבוּר הַרְּעִמָהּ כִּי סָגַר יְהוָה בְּעַד רַחְמָהּ
- 2Móz 20:20: וַיֹּאמֶר מֹשֶׁה אֶל הָעָם אַל תִּירָאוּ כִּי לְבַעֲבוּר נַסּוֹת אֶתְכֶם בָּא הָאֱלֹהִים וּבַעֲבוּר תִּהְיֶה יִרְאָתוֹ עַל פְּנֵיכֶם לְבִלְתִּי תֶחֱטָאוּ
- 2Sám 14:20: לְבַעֲבוּר סַבֵּב אֶת פְּנֵי הַדָּבָר עָשָׂה עַבְדְּךָ יוֹאָב אֶת הַדָּבָר הַזֶּה וַאדֹנִי חָכָם כְּחָכְמַת מַלְאַךְ הָאֱלֹהִים לָדַעַת אֶת כָּל אֲשֶׁר בָּאָרֶץ
- 2Sám 17:14: וַיֹּאמֶר אַבְשָׁלוֹם וְכָל אִישׁ יִשְׂרָאֵל טוֹבָה עֲצַת חוּשַׁי הָאַרְכִּי מֵעֲצַת אֲחִיתֹפֶל וַיהוָה צִוָּה לְהָפֵר אֶת עֲצַת אֲחִיתֹפֶל הַטּוֹבָה לְבַעֲבוּר הָבִיא יְהוָה אֶל אַבְשָׁלוֹם אֶת הָרָעָה

**Sefaria (tévedhet):** nincs

## T0d1f1c7dd317 (H4672 מָצָא)

> **Az előző szakasz vége:** …מֹצָא see מוֺוצָא below יצא. p. 425f

> **Szakasz:** ⟦HELY⟧ see נצב.

- A: `מַצָּב, מֻצָּב, מַצָּבָה, מַצֵּבָה, מַצֶּ֫בֶת,`
- B: `מַצֶּ֫בֶת מַצֵּבָה מַצָּבָה, נֻצָּב, מַצָּב,`

**Versek (TAHOT):**

- 2Krón 31:1: וּכְכַלּוֹת כָּל זֹאת יָצְאוּ כָּל יִשְׂרָאֵל הַנִּמְצְאִים לְעָרֵי יְהוּדָה וַיְשַׁבְּרוּ הַמַּצֵּבוֹת וַיְגַדְּעוּ הָאֲשֵׁרִים וַיְנַתְּצוּ אֶת הַבָּמוֹת וְאֶת הַמִּזְבְּחֹת מִכָּל יְהוּדָה וּבִנְיָמִן וּבְאֶפְרַיִם וּמְנַשֶּׁה עַד לְכַלֵּה וַיָּשׁוּבוּ כָּל בְּנֵי יִשְׂרָאֵל אִישׁ לַאֲחֻזָּתוֹ לְעָרֵיהֶם
- 1Móz 2:20: וַיִּקְרָא הָאָדָם שֵׁמוֹת לְכָל הַבְּהֵמָה וּלְעוֹף הַשָּׁמַיִם וּלְכֹל חַיַּת הַשָּׂדֶה וּלְאָדָם לֹא מָצָא עֵזֶר כְּנֶגְדּוֹ
- 1Móz 4:14: הֵן גֵּרַשְׁתָּ אֹתִי הַיּוֹם מֵעַל פְּנֵי הָאֲדָמָה וּמִפָּנֶיךָ אֶסָּתֵר וְהָיִיתִי נָע וָנָד בָּאָרֶץ וְהָיָה כָל מֹצְאִי יַהַרְגֵנִי
- 1Móz 4:15: וַיֹּאמֶר לוֹ יְהוָה לָכֵן כָּל הֹרֵג קַיִן שִׁבְעָתַיִם יֻקָּם וַיָּשֶׂם יְהוָה לְקַיִן אוֹת לְבִלְתִּי הַכּוֹת אֹתוֹ כָּל מֹצְאוֹ
- 1Móz 6:8: וְנֹחַ מָצָא חֵן בְּעֵינֵי יְהוָה
- 1Móz 8:9: וְלֹא מָצְאָה הַיּוֹנָה מָנוֹחַ לְכַף רַגְלָהּ וַתָּשָׁב אֵלָיו אֶל הַתֵּבָה כִּי מַיִם עַל פְּנֵי כָל הָאָרֶץ וַיִּשְׁלַח יָדוֹ וַיִּקָּחֶהָ וַיָּבֵא אֹתָהּ אֵלָיו אֶל הַתֵּבָה

**Sefaria (tévedhet):** nincs
