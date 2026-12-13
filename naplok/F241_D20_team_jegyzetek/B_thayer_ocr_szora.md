# F241-D20 — THAYER-FORRAS-OCR (321) és THAYER-SZORA (18): teljes osztályozás

*Csak olvasó mérés; a repóban semmi nem módosult. Proveniencia: scope=THAYER-FORRAS-OCR 321/321 + THAYER-SZORA 18/18 számláló-találat | forras=eszkozok/folt_szamlalo.py (ok_thayer_forras_ocr :170, ok_thayer_szora :210), adat/forditasok.tsv × adat/szotar_hu_javitas.tsv (B78), adat/thayer_szakaszok.tsv, konkordancia/Macula_heber_*.tsv, konkordancia/lexikonok_nyers/Thayer.lexicon (SQLite) | ts=2026-12-12*

Szkriptek (nem a repóban): `C:\Users\bases\AppData\Local\Temp\claude\s\513276596537\scratchpad\` — `oc4.py` (osztályozó), `oc8.py` (sorrend-futamok), `oc9.py`, `oc10.py` (ez a jegyzet), `sz1.py`–`sz3.py` (SZORA).

## 1. THAYER-SZORA (18)

**Számláló minta** (`folt_szamlalo.py:216`): `(Septuaginta|LXX)[^.;]{0,80}? szóra[;,.]` — a „the Sept. for X” elliptikus alakját fogja, vagyis „a Septuaginta a X szóra;”.

**Megállapítás: a 18/18 „idiomatikus helyes” besorolás nem áll meg a D19-hez mérve.** A D19 által javított G1941 sz2 (F286 I:549) régi alakja `a Septuaginta nagyon gyakran a קָרָא szóra;` → `… a קָרָא fordítására használja;` (indok: „az ige hiányzik”; `adat/szotar_hu_javitas.tsv` 1425. sor). Ez szerkezetileg azonos a 18 találat 13-ával (az angol is ugyanaz: „the Sept. very often for קָרָא” / „the Sept. for שִׁחֵת”). Felületi (regex) szinten a régi G1941-alak és a 13 elliptikus találat **nem választható szét**; egyetlen valódi szerkezeti különbség van: a mondatrészben (a „Septuaginta” szótól a következő `;` `.` `)` jelig) áll-e ige (`használ`, `adja`, `visszaad`).

| ige a mondatrészben | db | Strong/sz |
|---|---|---|
| IGE van („ezt használja a X szóra”, „… szóra használja”): teljes mondat, bizonyítottan álpozitív | 5 | G1311 sz2, G3507 sz2, G4486 sz2, G4616 sz2, G4639 sz2 |
| NINCS ige (elliptikus, a D19-régi alak szerkezete): ugyanaz a hibaosztály | 13 | G5351 sz2, G2889 sz4, G1727 sz4, G1950 sz2, G1996 sz2, G2479 sz2, G4650 sz2, G4693 sz2, G4931 sz2, G1105 sz2, G3351 sz2, G3388 sz2, G2995 sz2 |

**Javasolt szűkítés** (a régi G1941-alakot még fogja; ellenőrizve: 18 → 13, és a régi szöveg-példányon `True`):

```python
rx = re.compile(r'(Septuaginta|LXX)(?![^.;)]*(?:használ|adja|visszaad))[^.;]{0,80}? szóra[;,.]')
```

A szűkítés csak az 5 bizonyítottan teljes mondatot veszi ki. A 13 maradékot nem szabad szűkítéssel eltüntetni: D19 precedens szerint hiba (hiányzó ige), javítása B78-sorral (`a Septuaginta a X szóra` → `a Septuaginta a X megfelelőjeként` / `… fordítására használja` — a G1941-sor szóhasználatával), vagy a szerkesztő/integrátor kimondja, hogy a D19 egyedi eset volt. Ez tartalmi (magyar szöveg) döntés; javaslat: B78-javítás (13 sor, determinisztikus, indoklás: az angol forrás elliptikus „for”, a magyarból az ige hiányzik).

## 2. THAYER-FORRAS-OCR (321)

A számláló három alfeltétele közül a `fl→fi` német alak **0** találatot ad; a 321 = **176 „ismeretlen héber alak” + 145 „fordított szópár”**.

### 2.1 Fordított szópár (145 találat)

Fontos lelet: a nyers `Thayer.lexicon` (SQLite, `Lexicon(Topic, Definition)`) a héber szósorrendet **vizuális (jobbról balra) sorrendben** tárolja: pl. G2288 `entry="יוּמָת מות"` a 2Móz 21:17 `מוֹת יוּמָת` helyett. Mind a 145 pár ugyanabban a (hibás) sorrendben áll az angol `thayer_szakaszok.tsv`-ben is, tehát a magyar fordítás nem vezette be; a forrásból jön. Ez nem betű-OCR, hanem **szószintű sorrendfordulás** — a számláló neve (OCR) félrevezető, de a hiba valódi.

| kategória | találat | értékelés |
|---|---:|---|
| P1 felsorolás / nem szomszédos (a két szó között `, ` / ` és ` / szöveg áll) | 16 | **álpozitív**: a felsorolás sorrendje szabad (pl. `לֶחֶם, אֹכֶל, מָזון`) |
| P2 szomszédos pár, az egyik tag ≤2 betűs (`אַל`, `חֵן`, `לֹא`, `בְּ`…) | 29 | valódi sorrendfordulás |
| P3 szomszédos pár, a Macula csak a fordított sort ismeri | 100 | valódi sorrendfordulás |
| **P2+P3 összesen** | **129 találat = 126 futam** (116 kéttagú, 8 háromtagú, 2 négytagú), 112 Strong-szakasz, 104 Strong | **valódi, bizonyított**: 120 futamnál a megfordított alak minden szomszédos párja szerepel a Maculában; 6 futam részleges (háromtagú/négytagú, lásd lent) |

Bizonyíték-minta (a lap maga is fordítva mutatja): `אֱלֹהֶיך יְהוָה` (G2316 sz5; a Maculában `יהוה אלהיך` 267×, az álló sorrend 0×), `יוּמָת מות` (G2288 sz3/G5053 sz4; 24×), `אַחֲרֵי הָלַך` (G2064, G0565, G0190; 6×), `הַשָּׁמַיִם צְבָא` (G3772, G1411, G4756; 16×), `לֶחֶם בֵּית` (G0965; 26×).

**Korlát:** a mérés csak azt látja, amit a Macula bizonyít; a Maculában sem fordított, sem álló alakban nem szereplő fordított frázisokat (Targum, mishnai, rövid töredék) a számláló nem fogja, tehát a valódi fordított-sorrendű hely **legalább** 126 futam.

**Futamok teljes listája** (Strong sz: mai alak → javítandó alak; `occ`≠1 jelölve, ott a B78 „pontosan egyszer” kapuja miatt kiterjesztett hibas_alak kell):

- G0106 sz2: `הַמַּצּות חַג` → `חַג הַמַּצּות`
- G0190 sz4: `פְּלֹנִי אַחֲרֵי הָלַך` → `הָלַך אַחֲרֵי פְּלֹנִי` [részleges Macula-igazolás 1/2]
- G0228 sz4: `אֱמֶת אֱלֹהַי` → `אֱלֹהַי אֱמֶת`
- G0264 sz4: `חֲטָאָה חָטָא` → `חָטָא חֲטָאָה`
- G0435 sz7: `נָבִיא אִישׁ` → `אִישׁ נָבִיא`
- G0444 sz16: `סָרִיס אִישׁ` → `אִישׁ סָרִיס`
- G0444 sz16: `כֹּהֵן אִישׁ` → `אִישׁ כֹּהֵן`
- G0444 sz19: `אֱלֹהִים אִישׁ` → `אִישׁ אֱלֹהִים`
- G0565 sz5: `אַחֲרֵי הָלַך` → `הָלַך אַחֲרֵי`
- G0647 sz3: `כְּרִיתֻת סֵפֶר` → `סֵפֶר כְּרִיתֻת`
- G0740 sz4: `לֶחֶם אֲכֹל` → `אֲכֹל לֶחֶם`
- G0743 sz2: `הָרִאשֹׁנִים הַשָּׂרִים` → `הַשָּׂרִים הָרִאשֹׁנִים`
- G0749 sz3: `הָרֹאשׁ כֹּהֵן` → `כֹּהֵן הָרֹאשׁ`
- G0946 sz5: `שֹׁמֵם שִׁקוּץ` → `שִׁקוּץ שֹׁמֵם`
- G0946 sz5: `מְשֹׁמֵם שִׁקוּצִים` → `שִׁקוּצִים מְשֹׁמֵם`
- G0965 sz2: `לֶחֶם בֵּית` → `בֵּית לֶחֶם`
- G0991 sz5: `הַמֶּלֶך פְּנֵי רֹאֵי` → `רֹאֵי פְּנֵי הַמֶּלֶך`
- G1067 sz2: `הִנֹּם גֵּי` → `גֵּי הִנֹּם` [occ=3]
- G1074 sz8: `דּורִים לְדור` → `לְדור דּורִים`
- G1074 sz8: `וָדור לְדור` → `לְדור וָדור`
- G1082 sz2: `כִּנֶּרֶת יָם` → `יָם כִּנֶּרֶת`
- G1082 sz2: `כִּנֲּרות יָם` → `יָם כִּנֲּרות`
- G1084 sz2: `אִשָּׁה יְלוּד` → `יְלוּד אִשָּׁה`
- G1096 sz16: `לְאִישׁ הָיָה` → `הָיָה לְאִישׁ`
- G1184 sz2: `רָצון עֵת` → `עֵת רָצון`
- G1184 sz2: `רָצון שְׁנַת` → `שְׁנַת רָצון`
- G1205 sz3: `אַחֲרַי לְכוּ` → `לְכוּ אַחֲרַי`
- G1242 sz4: `הַבְּרִית אֲרון` → `אֲרון הַבְּרִית`
- G1242 sz4: `חֲדָשָׁה בְּרִית` → `בְּרִית חֲדָשָׁה`
- G1303 sz6: `פּ אֶת בֲּרִית כָּרַת` → `כָּרַת בֲּרִית אֶת פּ` [részleges Macula-igazolás 2/3]
- G1344 sz3: `לְבָבִי זִכִּיתִי` → `זִכִּיתִי לְבָבִי`
- G1391 sz6: `יְהוָה כְּבוד` → `כְּבוד יְהוָה`
- G1399 sz5: `יְהוָה עַבְדֵי` → `עַבְדֵי יְהוָה`
- G1400 sz5: `יְהוָה עַבְדֵי` → `עַבְדֵי יְהוָה`
- G1401 sz5: `יְהוָה עַבְדֵי` → `עַבְדֵי יְהוָה`
- G1411 sz8: `הַשָּׁמַיִם צְבָא` → `צְבָא הַשָּׁמַיִם`
- G1424 sz2: `הַשֶּׁמֶשׁ מְבוא` → `מְבוא הַשֶּׁמֶשׁ`
- G1445 sz2: `הַנָּהָר עֵבֶר` → `עֵבֶר הַנָּהָר`
- G1492 sz9: `וראה בא` → `בא וראה`
- G1515 sz5: `לְשָׁלום לֵך` → `לֵך לְשָׁלום`
- G1538 sz4: `לְאָחִיו אִישׁ` → `אִישׁ לְאָחִיו`
- G1577 sz8: `יְהוָה קֲהַל` → `קֲהַל יְהוָה`
- G1636 sz3: `הַזֵּיתִים הַר` → `הַר הַזֵּיתִים`
- G1654 sz3: `חֶסֶד עָשָׂה` → `עָשָׂה חֶסֶד`
- G1715 sz6: `יְהוָה הואִיל` → `הואִיל יְהוָה`
- G1722 sz34: `בְּ נִשְׁבַּע` → `נִשְׁבַּע בְּ`
- G1799 sz12: `חֵן מָצָא` → `מָצָא חֵן`
- G1909 sz16: `הַיָמִים בְּאַחֲרִית` → `בְּאַחֲרִית הַיָמִים`
- G1909 sz41: `פ עַל בְּרִית כָּרַת` → `כָּרַת בְּרִית עַל פ` [részleges Macula-igazolás 1/3]
- G1941 sz4: `שֵׁם נִקְרָא` → `נִקְרָא שֵׁם`
- G1967 sz2: `חֻקִּי לֶחֶם` → `לֶחֶם חֻקִּי`
- G2064 sz12: `אַחֲרֵי הָלַך` → `הָלַך אַחֲרֵי`
- G2068 sz4: `לֶחֶם אָכַל` → `אָכַל לֶחֶם`
- G2106 sz4: `בְּ חָפֵץ` → `חָפֵץ בְּ`
- G2147 sz8: `בֲּעֵינֵי חֵן מָצָא` → `מָצָא חֵן בֲּעֵינֵי`
- G2198 sz4: `אָנִי חַי` → `חַי אָנִי`
- G2198 sz8: `חַיִּים מַיִם` → `מַיִם חַיִּים`
- G2250 sz6: `וָיום יום` → `יום וָיום`
- G2250 sz7: `עֶבְרָה יום` → `יום עֶבְרָה`
- G2288 sz3: `יוּמָת מות` → `מות יוּמָת`
- G2288 sz4: `לָמוּת חֵטְא` → `חֵטְא לָמוּת`
- G2293 sz2: `תִּירָא אַל` → `אַל תִּירָא`
- G2316 sz5: `אֱלֹהֶיך יְהוָה` → `יְהוָה אֱלֹהֶיך`
- G2316 sz5: `אֱלֹהֵיכֶם יְהוָה` → `יְהוָה אֱלֹהֵיכֶם`
- G2316 sz5: `אֶלֹהֵיהֶם יְהוָה` → `יְהוָה אֶלֹהֵיהֶם`
- G2425 sz3: `לָכֶם רַב` → `רַב לָכֶם`
- G2476 sz6: `נִצַּב עָמַד קוּם` → `קוּם עָמַד נִצַּב` [részleges Macula-igazolás 1/2]
- G2480 sz5: `יָכֹל לֹא` → `לֹא יָכֹל`
- G2588 sz6: `בְּלִבּו אָמַר` → `אָמַר בְּלִבּו`
- G2590 sz3: `בֶּטֶן פְּרִי` → `פְּרִי בֶּטֶן`
- G2659 sz5: `תַּרְדֵּמָה רוּחַ` → `רוּחַ תַּרְדֵּמָה`
- G2659 sz5: `תַּרְעֵלָה יַיִן` → `יַיִן תַּרְעֵלָה`
- G2785 sz2: `גָּדול דַּג` → `דַּג גָּדול`
- G2976 sz2: `עֶזֶר לֹא` → `לֹא עֶזֶר`
- G3004 sz15: `בְּלִבּו אָמַר` → `אָמַר בְּלִבּו`
- G3019 sz4: `לֵוִי בְּנֵי` → `בְּנֵי לֵוִי`
- G3115 sz4: `אַפַּיִם אֶרֶך` → `אֶרֶך אַפַּיִם`
- G3142 sz5: `הָעֵדוּת אֹהֶל` → `אֹהֶל הָעֵדוּת`
- G3152 sz2: `הַהֶבֶל אַחֲרֵי יָלַך` → `יָלַך אַחֲרֵי הַהֶבֶל` [részleges Macula-igazolás 1/2]
- G3318 sz2: `נַהֲרַיִם אֲרַם` → `אֲרַם נַהֲרַיִם`
- G3374 sz2: `שֵׂעָר אַדֶּרֶת` → `אַדֶּרֶת שֵׂעָר`
- G3568 sz9: `עַתָּה עַד` → `עַד עַתָּה`
- G3710 sz2: `אַף חָרָה` → `חָרָה אַף`
- G3772 sz4: `הַשָּׁמַיִם תַּחַת` → `תַּחַת הַשָּׁמַיִם`
- G3772 sz6: `הַשָּׁמַיִם צְבָא` → `צְבָא הַשָּׁמַיִם`
- G3788 sz2: `עַיִן רַע` → `רַע עַיִן`
- G3788 sz2: `בְּאָחִיך עֵינֲך רָעָה` → `רָעָה עֵינֲך בְּאָחִיך` [részleges Macula-igazolás 1/2]
- G3798 sz4: `הָעַרְבַּיִם בֵּין` → `בֵּין הָעַרְבַּיִם`
- G3816 sz4: `יְהוָה עֶבֶד` → `עֶבֶד יְהוָה`
- G3875 sz5: `מֵלִיץ מַלְאָך` → `מַלְאָך מֵלִיץ`
- G3965 sz4: `הָאָבות בֵּית` → `בֵּית הָאָבות`
- G3975 sz2: `לֵב הַשְׁמֵן` → `הַשְׁמֵן לֵב`
- G4009 sz3: `אֶרֶץ אַפְסֵי` → `אַפְסֵי אֶרֶץ`
- G4066 sz2: `הַיַּרְדֵּן כִּכַּר` → `כִּכַּר הַיַּרְדֵּן`
- G4071 sz2: `הַשָׁמַיִם עוף` → `עוף הַשָׁמַיִם`
- G4171 sz4: `מִלְחָמָה עָשָׂה` → `עָשָׂה מִלְחָמָה`
- G4262 sz2: `הַצֹּאן שַׁעַר` → `שַׁעַר הַצֹּאן`
- G4286 sz3: `הַפָנִים לֶחֶם` → `לֶחֶם הַפָנִים`
- G4286 sz3: `הַמַּעֲרֶכֶת לֶחֶם` → `לֶחֶם הַמַּעֲרֶכֶת`
- G4442 sz2: `מֵאֵשׁ מֻצָּל` → `מֻצָּל מֵאֵשׁ`
- G4473 sz2: `הַנִּדָּה מֵי` → `מֵי הַנִּדָּה`
- G4521 sz4: `הַשַּׁבָּת יום` → `יום הַשַּׁבָּת`
- G4523 sz2: `צָדוק בְּנֵי` → `בְּנֵי צָדוק`
- G4532 sz2: `סֻכּו בְּשָׁלֵם וַיְהִי` → `וַיְהִי בְּשָׁלֵם סֻכּו`
- G4592 sz6: `וּמֹפְתִים אֹתות` → `אֹתות וּמֹפְתִים`
- G4622 sz3: `דָּוִד עִיר` → `עִיר דָּוִד`
- G4634 sz4: `הַסֻּכּות חַג` → `חַג הַסֻּכּות`
- G4644 sz2: `עֹרֶף קְשֵׁה` → `קְשֵׁה עֹרֶף`
- G4756 sz5: `הַשָּׁמַיִם צְבָא` → `צְבָא הַשָּׁמַיִם`
- G4991 sz3: `עולָמִים תְּשׁוּעַת` → `תְּשׁוּעַת עולָמִים`
- G4991 sz5: `הַיִשׁוּעָה לַיְהוָה` → `לַיְהוָה הַיִשׁוּעָה`
- G5053 sz4: `יוּמָת מות` → `מות יוּמָת`
- G5207 sz6: `הַכּות בִּן` → `בִּן הַכּות`
- G5207 sz9: `הָאָדָם בְּנֵי` → `בְּנֵי הָאָדָם`
- G5308 sz3: `נְטוּיָה בִּזְרועַ` → `בִּזְרועַ נְטוּיָה`
- G5310 sz4: `עֶלְיון אֵל` → `אֵל עֶלְיון`
- G5310 sz4: `עֶליון יְהוָה` → `יְהוָה עֶליון`
- G5328 sz2: `מִצְרַיִם מֶלֶך פַּרעֹה` → `פַּרעֹה מֶלֶך מִצְרַיִם`
- G5401 sz4: `יְהוָה יִרְאַת` → `יִרְאַת יְהוָה`
- G5401 sz4: `אֱלֹהִים יִרְאַת` → `יִרְאַת אֱלֹהִים`
- G5438 sz5: `כֶּלֶא בֵּית` → `בֵּית כֶּלֶא` [occ=2]
- G5438 sz5: `הַכֶּלֶא בֵּית` → `בֵּית הַכֶּלֶא`
- G5547 sz2: `יְהוָה מְשִׁיחַ` → `מְשִׁיחַ יְהוָה`
- G5590 sz6: `אָדָם נֶפֶשׁ` → `נֶפֶשׁ אָדָם`
- G5604 sz2: `מָוֶת חֶבְלֵי` → `חֶבְלֵי מָוֶת`
- G5614 sz2: `נָּא הושִׁיָעה` → `הושִׁיָעה נָּא`

### 2.2 Ismeretlen héber alak (176 találat)

| kategória | találat | értékelés |
|---|---:|---|
| A1 maqaf-összetétel (`עַל־פִּי`, `אֶל־בֵּיתו`…): minden tagja megvan a Maculában | 32 | **álpozitív, számlálóhiba**: a `HEBER_RX` (`folt_szamlalo.py:35`) a `֑-ׇ` tartományba esik a maqaf (U+05BE) is, a `massalhangzo` (:49) pedig törli, így a két szó egybeolvad (`עלפי`), amely a Maculában nincs |
| A2 arámi / káldeai / rabbinikus / targumi / talmudi szövegkörnyezet (a találat előtti 90 karakterben `káld`, `arám`, `rabbin`, `Talmud`, `Targ`…) | 63 | **álpozitív** (nem OT-héber alak, a Macula héber kötete nem fedi); nem tud viszont kizárni egy OCR-hibát bennük (nem ellenőrizhető) |
| A3 többszörös előtag + Macula-alak (`הַכְּנֶסֶת`, `הַבְּרִית`) | 3 | álpozitív (a számláló csak 1 előtagot vág le) |
| A4 plene/defektív írásváltozat (`הודָה`, `הורָה`, `הֵילִיל`, `צדוקים`, név-változatok), a mássalhangzó-váz megvan a Maculában | 43 | álpozitív (a Thayer-féle szokásos alak; a 7 szakaszban visszatérő `הורָה` rendszeres, nem OCR) |
| B1/B3/C1 kézzel átnézett maradék (nevek: `טָלְמַי`, `נרון`/`קסר`; arámi/arab: `חרמא`, `רָבַק`, `כָּיְפָא`, `נָאִין`, `שְׁבַקתַּנִי`) | 15 | álpozitív (név, arámi, arab gyök, vagy Thayer-féle ritka alak) |
| M2 nem eldönthető (G0002 `אָהַר`, G4965 sz4 `סוכר` ×3, G4433 `נורַשׁ`, G4545 `שְׁמוּעֲאֵל`, G3522 `צוּן`) | 7 | kézi/szerkesztői döntés kell |
| **M1 valódi betű-OCR-hiba (erős jelölt)** | **13** | egy szóalak, egy betűcsere; a Macula igazolja a helyes alakot |

**M1 erős jelöltek (Strong sz: alak → javítás; ok; bizonyíték):**

| Strong | sz | mai alak | helyes alak | betűcsere | bizonyíték |
|---|---|---|---|---|---|
| G5043 | sz4 | הַגְּבִיאִים | הַנְּבִיאִים | נ→ג | „בני הנביאim”, Macula הנביאים |
| G5567 | sz4 | נִנֵן | נִגֵּן | נ/ג | LXX ψάλλω = נִגֵּן és זִמֵּר |
| G1713 | sz5 | סֹחֵד | סֹחֵר | ד→ר | סֹחֵר és רֹכֵל = „kereskedő”; Macula סחר |
| G4614 | sz2 | חוהֵב | חֹרֵב | ר→ה | Hóreb; Macula חורב |
| G0920 | sz2 | יוהָנָן | יוֹחָנָן | ה→ח | Johanan; Macula יוחנן |
| G1478 | sz2 | הִזְקִיָה | חִזְקִיָּה | ה→ח | Ezékiás; Macula חזקיה |
| G2496 | sz2 | יְחורָם | יְהוֹרָם | ח/ה | „akit Jehova felmagasztal” = יהורם; Macula יהורם |
| G0133 | sz2 | הַתּודָד | הַתּוֹדָה | ה→ד | 3Móz 7:13 „זֶבַח הַתּוֹדָה” (a lap idézi) |
| G1286 | sz2 | הִפְחִיר | הִפְחִיד | ד→ר | Jób 4:14 (a lap maga idézi); Macula הפחיד |
| G2283 | sz2 | טָמָר | תָּמָר | ת→ט | Támár = „pálmafa” (a lap magyarázza); Macula תמר |
| G3121 | sz2 | מַחֲלַלְאֵל | מַהֲלַלְאֵל | ח→ה | Mahalalel; Macula מהללאל |
| G4435 | sz2 | אֶנְרוף | אֶגְרוֹף | g→n (נ/ג) | 2Móz 21:18; Ézs 58:4 (a lap idézi) — אגרוף |
| G3326 | sz11 | גִּלְחַם | נִלְחַם | נ/ג | 1Sám 17:33; 1Kir 12:24; Macula נלחם (előző minta is jelölte) |

## 3. Összegzés a számokról

- 321 találat: **álpozitív 16 (P1) + 32 (A1) + 63 (A2) + 3 (A3) + 43 (A4) + 15 (B/C) = 172**; **nem eldönthető 7**; **valódi 129 (sorrend) + 13 (betű) = 142**. A teljes becslés: **~142–149 valódi hibás találat** (~126 sorrendi futam + 13 betű + legfeljebb 7 a nem eldönthetőből), azaz a 321-nek kb. 44–46%-a.
- A 2026-12-11 10-es minta (2 valószínű forráshiba) ezt nem cáfolja, csak nem reprezentatív; az ott „nem bizonyított” sorrendfordulást (G2288 sz3, G1941 sz4 `שֵׁם נִקְרָא`) a teljes halmaz és a Macula-számlálás bizonyítja (a G1941 sz4 `נִקְרָא שֵׁם` fordítottja a Maculában szerepel, az álló sorrend nem).

**Javasolt mérőszűkítés (csak bizonyított álpozitívra):** (1) a tokenizálás maqafnál vágjon (A1, −32; ez a számláló hibája); (2) a „fordított pár” csak a szóközzel szomszédos párra álljon (P1, −16); (3) többszörös előtag lehúzása (A3, −3). (4) A2 (−63) és A4 (−43) kizárása csak kíséretként javasolt: nem OCR-bizonyíték, hanem „a Macula héber kötete nem fedi” — ha nem szűkítjük, mérhető maradékként marad; az A4 kizárása elrejtené az M1 3 tagját (G1478, G0920, G2496), ezért csak a nem OCR-gyanús (nincs betű-összetévesztéses szomszéd) tagokra szabad. A szűkítés után a számláló a valódi ~142–149-re esik, **nem 0-ra**; a 0-hoz a hibákat ki kell javítani.

## 4. Lánc, javítási pont

1. **Gyökér:** `konkordancia/lexikonok_nyers/Thayer.lexicon` (SQLite): a héber szósorrend itt vizuális (fordított), pl. G2288 `יוּמָת מות`; `konkordancia/Thayer_teljes.tsv` és `adat/thayer_szakaszok.tsv` (angol, „nyers”, DT28 szerint nem íródik át) ugyanezt viszi tovább. A betű-OCR-hibák is az angol forrásban vannak (G1286 `הִפְחִיר` az angolban is).
2. **`adat/thayer_forras_javitas.tsv` (SEMA 2.38):** létezik, de **nem erre való**: generált (`eszkozok/thayer_jelolt/forras_javit.py`), egyetlen hibaosztálya a `tsv_szovegvesztes`, vagyis csak hiányzó szöveg beszúrását tudja (`elotte`/`javitott_alak`/`utana`, `allapot` javitva/jelolt_marad); csere vagy sorrendfordítás nincs benne, kézzel nem szerkeszthető. Mai állapot: 15 sor, a fejlécen kívül.
3. **`adat/szotar_hu_javitas.tsv` (SEMA 2.77, B78): az egyetlen működő javítási pont.** Kézi tábla, oszlopok `szotar | strong | kulcs | hibas_alak | javitott_alak | tetel | indok | dontes_ref | proveniencia`; a lapgenerátor betöltéskor pontos egyezéssel alkalmazza (`eszkozok/lapgen/bemenet/szotar_javitas.py`, `b78_szotar_hu_javitas`, hívja `gerinc.py:521,656`); a számláló is ezt a nézetet méri (`folt_szamlalo.py:54-68`: `javit` csak akkor cserél, ha a `hibas_alak` pontosan egyszer áll). Mai méret 1429 sor (670 Thayer). **Precedens:** a D19 G1941 sz7 `יְהוָה בְּשֵׁם קָרָא` → `קָרָא בְּשֵׁם יְהוָה` (1426. sor) pontosan ez a hibaosztály. A `forditasok.tsv` sora nem íródik át (a tábla a magyar szöveg nézetét javítja, DT28), és **újrafordítás nem kell**: a héber futam cseréje determinisztikus (a hibás futam és a megfordított szóalakok a magyar mondatban betűről betűre ugyanazok).
4. A futam megfordítása **teljes futamra** történjen (nem páronként): a háromtagú `בֲּעֵינֵי חֵן מָצָא` két átfedő hibás párt ad. A `occ`≠1 két futamnál (G5438 sz5, G1067 sz2) a hibás alak környezettel bővítendő (a B78 megáll, ha a hibás alak nem pontosan egyszer áll). A sorok generálhatók a Macula-igazolt futamlistából (120 teljes + 6 részleges igazolás), de a javított szöveg a lapon megjelenő új szöveg: integrátori jóváhagyás (`dontes_ref`) kell.
5. A 13 M1 betűjavítás szintén B78-sor (egy héber szóalak cseréje); a 7 M2 előbb kézi döntést kér.
