# KI23.7 — a négy lap szavaira eső nyitott BDB-helyek

**Mért: 1017 egyszeri nem írható hely esik a négy lap szavaira (ebből 285 rövidítőjel; a gerinc-szavakon 131, ebből 76 rövidítőjel); a teljes BDB 3859 nyitott rövidítőjeléből. Ebből 285 rövidítőjelből 0 (gerincen 0) csak azért nyitott, mert a vak minta 50 sor alá esett.**

*Proveniencia: scope=a négy lap (HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001) szavaira eső nem írható KI23.7-helyek; állapot: /home/biblialex/.pardes/ki23_7/veg3/fa | forras=lap_nevsor.py + csere/rovidites_nyitva.tsv, jel_nyitott.tsv, kieses_nyitva.tsv, ki23_7_nyitva.tsv, atvaltas_nyitott.tsv, lap_nyitott.py szavak(); állapot adat/bdb_szakaszok.tsv@14555804defa, adat/forditasok.tsv@a9b02a4e8854 | ts=2026-12-26*

Generált (lap_nevsor.py), kézzel nem szerkeszthető. Egy sor = egy hely (szótárrész + előfordulás); a tételes lista: `lap_nevsor.tsv`. `gerinc` = a motívum előfordulás-tábláiban álló Strong, `lapon` = csak a generált lapon említett.

## Összesítő

| Fajta | HAMART-001 | ISTENTISZT-001 | TEREMT-001 | ANTROP-001 | egyszer (több lap egyszer) | ebből több lapra esik |
|---|---|---|---|---|---|---|
| rövidítőjel | 103 (g 20) | 140 (g 40) | 3 (g 3) | 39 (g 13) | 285 | 0 |
| rövidítőjel, csak a vak minta pótlására vár | 0 (g 0) | 0 (g 0) | 0 (g 0) | 0 (g 0) | 0 | 0 |
| I1/J1 (zárójel előtti szóköz, jelsorrend) | 3 (g 0) | 9 (g 2) | 0 (g 0) | 0 (g 0) | 12 | 0 |
| kiesés/írásjel (X3, X6–X10) | 63 (g 4) | 270 (g 8) | 3 (g 3) | 17 (g 3) | 353 | 0 |
| rafe és belső számláló (X4, X5) | 95 (g 14) | 234 (g 10) | 2 (g 2) | 29 (g 7) | 360 | 0 |
| versszám-átváltás | 2 (g 0) | 1 (g 0) | 0 (g 0) | 2 (g 0) | 5 | 0 |
| egyéb, név szerint | 0 (g 0) | 0 (g 0) | 2 (g 2) | 0 (g 0) | 2 | 0 |
| **Összesen** | 266 (g 38) | 654 (g 60) | 10 (g 10) | 87 (g 23) | 1017 | 0 |

(g N) = ebből gerinc-szón. Az „egyszer” oszlopban a gerinc az, ami bármelyik lapon gerinc.

### Csoportkódonként (egyszer számolva)

| Csoport | angol | magyar | — | gerinc |
|---|---|---|---|---|
| I1 | 7 | 5 | 0 | 2 |
| N0 | 0 | 1 | 0 | 0 |
| N1 | 25 | 29 | 0 | 21 |
| N2 | 12 | 18 | 0 | 10 |
| N3 | 53 | 64 | 0 | 20 |
| X11 | 23 | 26 | 0 | 17 |
| X12 | 0 | 1 | 0 | 1 |
| X2 | 15 | 18 | 0 | 7 |
| X3 | 1 | 0 | 0 | 0 |
| X4 | 143 | 166 | 0 | 22 |
| X5 | 0 | 51 | 0 | 11 |
| X6 | 107 | 121 | 0 | 5 |
| X7 | 20 | 25 | 0 | 4 |
| X9 | 38 | 41 | 0 | 9 |
| ki23_7_nyitva | 0 | 0 | 2 | 2 |
| átváltás nyitott (nem friss) | 5 | 0 | 0 | 0 |

X11 kérdéses (külön vak mintára vár; a lazább jelek.py-futásban írható): 0 hely.

## Megnevezett helyek

- שָׂנֵא H8130 sz2 — etióp jel helye: a Sefaria egyedül csak a D62-ben felsorolt sorokra elég, a jel áthelyezése nem ilyen; kapitányi döntés, 2026-12-25: egyik lap szava sem
- נָסַע H5265 sz10 — szórend: a TAHOT sorrendje eltér, a D62 3. pontja szerint az ellentmondó tanú kizár; kapitányi döntés, 2026-12-25: egyik lap szava sem
- צָעָה H6808 sz2 — a „compare also );” / „vö. is );” mögül kiesett arab szó (Sefaria: „cf. also صَغِىَ”): névvel nyitva; kapitányi döntés, 2026-12-25: egyik lap szava sem
- פַּדָּן H6307 sz3 — magyar: hamis „[…]” jel („az arab […] földrajz”): a jel téves (dd1db877a), a törlés a mai kapun tanú nélkül nem írható; kiadás utánra: egyik lap szava sem
- לִבֵּב H3823 hiv. 3 — Én 5:6 nem eldönthető: egyik lap szava sem
- אָחוֹת H0269 hiv. 35 — OLVASAS_70 téves: egyik lap szava sem
- גָּדַל H1431 hiv. 58 — OLVASAS_70 téves volt; a KI23.5 javította a számot, átváltást kapott: egyik lap szava sem
- יָדַע H3045 hiv. 107 — OLVASAS_70 téves volt; a KI23.5 javította a számot, átváltást kapott: egyik lap szava sem
- מוֹץ H4671 hiv. 7 — OLVASAS_70 téves: egyik lap szava sem
- פָּנֶה H6440 hiv. 26 — OLVASAS_70 téves volt; a KI23.5 javította a számot, átváltást kapott: HAMART-001 (lapon)
- פָּנֶה H6440 hiv. 27 — OLVASAS_70 téves volt; a KI23.5 javította a számot, átváltást kapott: HAMART-001 (lapon)
- שֵׁן H8127 hiv. 53 — OLVASAS_70 téves volt; a KI23.5 javította a számot, átváltást kapott: egyik lap szava sem
- תָּאַם H8382 hiv. 5 — OLVASAS_70 téves: egyik lap szava sem

## Frissesség

- jel_*.tsv: korábbi állapot listája (adat/bdb_szakaszok.tsv hash-e eltér; a lánc végén ez a várt: a listák az írás előtt készültek)
- jel_*.tsv: korábbi állapot listája (adat/forditasok.tsv hash-e eltér; a lánc végén ez a várt: a listák az írás előtt készültek)
- rovidites_nyitva.tsv: alap 381f9bd0e, az állapot HEAD-je f5c3f5596
- a négy lap szavain a X3–X10 sorokból kimaradt, mert nem nyitott: {'írható „[…]”': 21}
- atvaltas_nyitott.tsv: NEM FRISS (korábbi állapot táblahash-eivel; az átváltás nem futott újra)
- kieses_nyitva.tsv: a --listak mappából; a teljes BDB-ben 163 nyitott, 0 már jelölt.

## HAMART-001

### HAMART-001 — Gerinc-szavak: 38 hely

| Szó | szakaszok | rövidítőjel | rj. mintapótlás | I1/J1 | X3, X6–X10 | X4, X5 | átváltás | egyéb |
|---|---|---|---|---|---|---|---|---|
| אָבַל H0056 | sz5 |  |  |  |  | 2 |  |  |
| אֲדָמָה H0127 | sz5, teljes | 2 |  |  |  | 1 |  |  |
| אָרַר H0779 | sz3, teljes |  |  |  |  | 2 |  |  |
| חַטָּאת H2403 | sz6, sz7, sz10, sz15, sz17, sz19, teljes | 12 |  |  | 2 |  |  |  |
| חָמָס H2555 | sz2, teljes | 2 |  |  |  |  |  |  |
| רַע H7451 | sz9, teljes |  |  |  | 2 | 3 |  |  |
| שָׁחַת H7843 | sz5, sz8, sz10, teljes | 4 |  |  |  | 6 |  |  |

### HAMART-001 — Csak a lapon említett szavak: 228 hely

| Szó | szakaszok | rövidítőjel | rj. mintapótlás | I1/J1 | X3, X6–X10 | X4, X5 | átváltás | egyéb |
|---|---|---|---|---|---|---|---|---|
| אָבַד H0006 | sz2, sz4, sz5, sz7, teljes | 4 |  |  | 4 | 2 |  |  |
| אָטָד H0329 | sz5 |  |  |  | 2 |  |  |  |
| אֶ֫רֶץ H0776 | sz2, sz17, teljes | 2 |  |  |  | 3 |  |  |
| בָּרַךְ H1288 | sz11, sz12, teljes | 3 |  |  | 5 | 2 |  |  |
| דָּם H1818 | sz2, sz6, sz15, sz22, teljes |  |  |  | 10 | 5 |  |  |
| חָבַל H2254 | sz2, sz7, sz8, sz12 |  |  |  | 2 | 4 | 1 |  |
| חֶ֫בֶל H2256 | sz11, teljes |  |  | 2 |  |  |  |  |
| חוֹחַ H2336 | sz5 |  |  |  | 2 |  |  |  |
| חָמַס H2554 | sz4 | 2 |  |  |  |  |  |  |
| חָרֵב H2717 | sz9 |  |  |  | 2 |  |  |  |
| חׇרְבָּה H2723 | sz4 | 2 |  |  | 2 |  |  |  |
| מָלֵא H4390 | sz2, sz3, sz8, sz10, sz13, teljes | 2 |  | 1 | 7 | 5 |  |  |
| נוּס H5127 | sz4, sz13, teljes |  |  |  |  | 10 |  |  |
| סוּת H5497 | sz2 |  |  |  | 2 |  |  |  |
| סִיר H5518 | sz8 |  |  |  | 2 |  |  |  |
| סִרְפָּד H5636 | sz2 |  |  |  | 2 |  |  |  |
| עָלָה H5927 | sz5, sz7, sz22, sz45, sz46, sz51, teljes | 6 |  |  |  | 13 |  |  |
| עֶ֫צֶב H6089 | sz4, sz6 | 6 |  |  |  | 2 |  |  |
| פָּלַל H6419 | sz3, sz4, sz7, teljes | 6 |  |  |  | 6 |  |  |
| פָּנֶה H6440 | sz5, sz7, sz14, sz15, sz17, sz43, sz48, sz50, sz53, sz54, sz59, sz60, sz62, sz68, teljes | 30 |  |  | 12 | 16 | 1 |  |
| קִמּוֹשׂ H7057 | sz3 |  |  |  | 2 |  |  |  |
| קֵץ H7093 | sz2, teljes |  |  |  |  | 3 |  |  |
| רִיק H7324 | sz2, sz6 |  |  |  | 3 |  |  |  |
| שְׁבוּעָה H7621 | sz4 | 2 |  |  |  |  |  |  |
| שֶׁ֫בֶר H7667 | sz3 | 2 |  |  |  |  |  |  |
| שֹׁד H7701 | sz3 | 2 |  |  |  |  |  |  |
| שָׁדַד H7703 | sz5 |  |  |  |  | 2 |  |  |
| שַׁ֫חַת H7845 | sz4 | 2 |  |  |  | 6 |  |  |
| שָׁמַד H8045 | teljes |  |  |  |  | 2 |  |  |
| שַׁמָּה H8047 | sz4 | 2 |  |  |  |  |  |  |
| שָׁמֵם H8074 | sz13, sz20, teljes | 6 |  |  |  |  |  |  |
| שְׁמָמָה H8077 | sz2 | 4 |  |  |  |  |  |  |

### HAMART-001 — a gerinc-szavak rövidítőjel-sorai tételesen: 20 (érdemben nyitott 20, mintapótlásra vár 0)

**אֲדָמָה H0127**

- teljes magyar, N3: `׳מִן` → `מִן׳` — …׳); így az állatok 2:19 (׳מִן־הָא); oltár 2Móz 20…
- sz5 angol, N3: `׳מִן` → `מִן׳` — …־הָא׳); so animals 2:19 (׳מִן־הָא); altar Exod 20…

**חַטָּאת H2403**

- teljes magyar, N1: `׳מֵ` → `מֵ׳` — …lanság bűneitől, mind P: ׳מֵ ׳ח 4Móz 8:7: a bűnt…
- teljes magyar, N1: `׳ת` → `ת׳` — …int); — status absolutus ׳ת Ezsd 6:17 Kt, Qr הַ…
- teljes magyar, N1: `׳ח` → `ח׳` — …ְּחוֺתֵיכֶם וּלְקַרְנוֺת ׳ח לִבָּם עַל־לוּחַ חֲ…
- teljes magyar, N2: `ה ׳` → `ה׳ ` — …3:12; -2 megbocsátással: ה ׳נשׂא 2Móz 10:17; 32:3…
- teljes magyar, N2: `על ׳` → `על׳ ` — …ַדָּה ח׳ 4Móz 5:7 (P); ה על ׳התודה Neh 1:6; 9:2. …
- teljes magyar, X11: `׳ח` → `ח׳` — …ág bűneitől, mind P: ׳מֵ ׳ח 4Móz 8:7: a bűntől …
- sz6 angol, N2: `על ׳` → `על׳ ` — …וַדָּה ח׳ Num 5:7 (P); ה על ׳התודה Neh 1:6; 9:2.…
- sz7 angol, N2: `ה ׳` → `ה׳ ` — …13:12; -2by forgiveness: ה ׳נשׂא Exod 10:17; 32:3…
- sz10 angol, N1: `׳ח` → `ח׳` — …ְּחוֺתֵיכֶם וּלְקַרְנוֺת ׳ח לִבָּם עַל־לוּחַ חֲ…
- sz17 angol, N1: `׳מֵ` → `מֵ׳` — …nial uncleanness, all P: ׳מֵ ׳ח Num 8:7 water of…
- sz17 angol, X11: `׳ח` → `ח׳` — … uncleanness, all P: ׳מֵ ׳ח Num 8:7 water of pu…
- sz19 angol, N1: `׳ת` → `ת׳` — …g to SAC^51); — absolute ׳ת Ezra 6:17 Kt, Qr הַ…

**חָמָס H2555**

- teljes magyar, N1: `׳א` → `א׳` — … (a 2Sám 22:49 a későbbi ׳א חמסים alakot adja, …
- sz2 angol, N1: `׳א` → `א׳` — …2Sam 22:49 has the later ׳א חמסים, compare belo…

**שָׁחַת H7843**

- teljes magyar, N1: `׳מ` → `מ׳` — …J), Jer 22:7; Ézs 54:16, ׳מ גּוֺיִם Jer 4:7, רו…
- teljes magyar, N3: `׳הַמּ` → `הַמּ׳` — …gyes szám gyűjtőnévként (׳הַמּ Ges^§ 126l; a puszt…
- sz8 angol, N1: `׳מ` → `מ׳` — …J), Jer 22:7; Isa 54:16, ׳מ גּוֺיִם Jer 4:7, רו…
- sz8 angol, N3: `׳הַמּ` → `הַמּ׳` — …:1; singular collective (׳הַמּ Ges^§ 126l; the des…

## ISTENTISZT-001

### ISTENTISZT-001 — Gerinc-szavak: 60 hely

| Szó | szakaszok | rövidítőjel | rj. mintapótlás | I1/J1 | X3, X6–X10 | X4, X5 | átváltás | egyéb |
|---|---|---|---|---|---|---|---|---|
| קָרָא H7121 | sz15, sz20, sz42, sz43, teljes | 14 |  |  | 2 | 2 |  |  |
| שֵׁם H8034 | sz2, sz4, sz5, sz7, sz8, sz9, részlet, teljes | 26 |  | 2 | 6 | 8 |  |  |

### ISTENTISZT-001 — Csak a lapon említett szavak: 594 hely

| Szó | szakaszok | rövidítőjel | rj. mintapótlás | I1/J1 | X3, X6–X10 | X4, X5 | átváltás | egyéb |
|---|---|---|---|---|---|---|---|---|
| אַ֫יִן H0369 | sz9, sz15, sz16, sz17, sz18, sz21, sz22, teljes | 2 |  |  | 79 | 2 |  |  |
| אֶל H0413 | sz2, sz4, sz6, sz7, sz8, sz9, sz11, sz13, sz14, teljes | 7 |  |  | 16 | 12 |  |  |
| אֱלֹהִים H0430 | sz2, sz13, sz15, sz16, teljes | 14 |  |  | 2 | 1 |  |  |
| אָמַר H0559 | sz2, sz6, sz7, sz9, teljes |  |  |  | 6 | 7 |  |  |
| בּוֹא H0935 | sz4, sz5, sz6, sz7, sz12, sz14, sz16, sz21, sz23, sz24, sz31, sz32, sz39, teljes | 2 |  |  | 2 | 55 |  |  |
| דָבַר H1696 | sz6, teljes |  |  |  |  | 12 |  |  |
| הָיָה H1961 | sz7, sz11, sz12, sz17, sz28, sz30, sz36, teljes | 6 |  |  | 9 | 9 |  |  |
| זָכַר H2142 | sz2, sz3, sz8, sz9, sz36, sz43, sz50, sz51, teljes | 2 |  | 1 | 5 | 16 |  |  |
| זָעַק H2199 | sz3, sz6, sz7, sz8, sz9, sz10, sz13, sz16, teljes | 4 |  |  |  | 16 |  |  |
| יהוה H3068 | sz4, sz6, sz21, sz25, sz26, teljes | 6 |  |  | 14 | 7 |  |  |
| יְשׁוּעָה H3444 | sz5, sz6, teljes | 2 |  |  |  | 2 |  |  |
| כֹּל H3605 | sz2, sz4, sz5, sz6, sz8, sz9, sz15, sz17, sz18, teljes | 4 |  |  | 38 | 28 |  |  |
| לָקַח H3947 | sz3, sz8, sz15, sz29, sz30, sz34, sz37, teljes | 3 |  | 3 | 6 | 12 |  |  |
| מִזְבֵּחַ H4196 | sz2, sz16, teljes |  |  |  |  | 5 |  |  |
| מָצָא H4672 | sz3, sz4, sz5, sz13, sz22, sz32, sz37, sz47, teljes | 6 |  |  | 18 | 10 |  |  |
| נָקַב H5344 | sz3, sz8 |  |  |  | 2 | 2 |  |  |
| עָנָה H6030 | sz10, sz11, sz12, sz22, teljes | 6 |  |  | 4 | 6 |  |  |
| עָשָׂה H6213 | sz18, sz23, sz25, sz33, teljes | 10 |  | 1 | 2 | 3 |  |  |
| קָרָא H7122 | teljes | 2 |  |  |  | 5 |  |  |
| רוּם H7311 | sz2, sz9, sz21, sz23, sz31, sz32, sz36, teljes | 14 |  |  | 5 | 8 |  |  |
| רוּם H7312 | sz3 |  |  |  | 2 |  |  |  |
| שׂוּם H7760 | sz2, sz6, sz8, sz12, sz18, sz23, teljes | 2 |  |  | 10 |  |  |  |
| שָׁכַן H7931 | sz3, teljes |  |  |  |  | 4 |  |  |
| ב H9003 | sz2, sz6, sz12, sz19, sz26, sz27, sz33, sz36, sz40, sz42, sz44, sz45, sz56, teljes | 8 |  | 2 | 42 | 2 | 1 |  |

### ISTENTISZT-001 — a gerinc-szavak rövidítőjel-sorai tételesen: 40 (érdemben nyitott 40, mintapótlásra vár 0)

**קָרָא H7121**

- teljes magyar, N2: `יִקּ ׳` → `יִקּ׳ ` — …etni Ézs 43:7; 48:1. (7) יִקּ ׳בְּיִצְתָק זָ֑רַע ךְ…
- teljes magyar, N3: `׳יִצ` → `יִצ׳` — …ַע ךְָָ 1Móz 21:12, azaz ׳יִצ által neveztetik ne…
- teljes magyar, N3: `׳יִש` → `יִש׳` — …ö. Qal 5 f); participium ׳יִש מְקרָאִי 48:12.…
- teljes magyar, N3: `׳לַזּ` → `לַזּ׳` — …ּבַ֑ח, olv. valószínűleg ׳לַזּ, l. HPS), 16:5 ( + …
- teljes magyar, N3: `׳קוֺ` → `קוֺ׳` — …tni, Ézs 48:8; Ez 10:13 (׳קוֺ); וְקֹרָא consecuti…
- teljes magyar, N3: `׳לַזּ` → `לַזּ׳` — …׳לַזּ, l. HPS), 16:5 ( + ׳לַזּ), 1Kir 19:26 és más…
- teljes magyar, X2: `׳וְנִקְרָא` → `—` — … Jer 19:6. (2) ונו שְׁמוֺ ׳וְנִקְרָא 5Móz 25:10, így 1Mó…
- sz20 angol, N3: `׳לַזּ` → `לַזּ׳` — …ַּזָּבַ֑ח, read probably ׳לַזּ see HPS), 16:5 ( + …
- sz20 angol, N3: `׳לַזּ` → `לַזּ׳` — …׳לַזּ see HPS), 16:5 ( + ׳לַזּ), 1 Kings 19:26 + (…
- sz42 angol, N2: `יִקּ ׳` → `יִקּ׳ ` — …ּשֵׁם Isa 43:7; 48:1. (7) יִקּ ׳בְּיִצְתָק זָ֑רַע ךְ…
- sz42 angol, N3: `׳יִצ` → `יִצ׳` — …21:12, i.e. in (through) ׳יִצ shall seed be recko…
- sz42 angol, X2: `׳וְנִקְרָא` → `—` — … Jer 19:6. (2) ונו שְׁמוֺ ׳וְנִקְרָא Deut 25:10, so Gen …
- sz43 angol, N3: `׳יִש` → `יִש׳` — …are Qal 5 f); Participle ׳יִש מְקרָאִי 48:12.…
- sz43 angol, N3: `׳קוֺ` → `קוֺ׳` — …d, Isa 48:8; Ezek 10:13 (׳קוֺ); וְקֹרָא consecuti…

**שֵׁם H8034**

- teljes magyar, N1: `׳פ` → `פ׳` — …:17 (mindkettő J); ׳בְּשׁ ׳פ: mint valakinek a k…
- teljes magyar, N1: `׳ק` → `ק׳` — …őször (a Hexateuchban) a ׳ק ׳בְּשׁ ׳י kifejezésb…
- teljes magyar, N3: `׳תָּפַשׁ` → `תָּפַשׁ׳` — …:11 (a versben kétszer); ׳תָּפַשׁ ׳י Péld 30:9; נִקְר…
- teljes magyar, X11: `׳י` → `י׳` — …(1), vö. Józs 7:9; ׳בְּשׁ ׳י, azaz mint az ő kép…
- teljes magyar, X11: `׳י` → `י׳` — …11; 31:4 és máshol; a ׳שׁ ׳י hatalmas cselekvő, …
- teljes magyar, X11: `׳בְּשׁ` → `בְּשׁ׳` — …ör (a Hexateuchban) a ׳ק ׳בְּשׁ ׳י kifejezésben 1Mó…
- teljes magyar, X11: `׳י` → `י׳` — …Hexateuchban) a ׳ק ׳בְּשׁ ׳י kifejezésben 1Móz 4…
- teljes magyar, X11: `׳י` → `י׳` — …yakran; a nép eljön ׳לְשׁ ׳י Józs 9:9 (R^D), így…
- teljes magyar, X11: `׳י` → `י׳` — …resik Zsolt 83:17; ׳בְּשׁ ׳י-val esküdni 1Sám 20…
- teljes magyar, X11: `׳י` → `י׳` — …ersben kétszer); ׳תָּפַשׁ ׳י Péld 30:9; נִקְרָא …
- teljes magyar, X12: `׳י` → `י׳` — …וּרָֽתְךָ), vö. 124:8; a ׳י י-ról ׳מַלְאַךָ ezt…
- teljes magyar, X2: `׳וְנַעֲשֶׂח` → `—` — …szerezni magának שׁ לָנוּ ׳וְנַעֲשֶׂח 1Móz 11:4 (J), וַיַ…
- teljes magyar, X2: `׳חָבוּלי` → `—` — …2; Zsolt 8:10 és máshol; ׳חָבוּלי שְׁמוֺ כְּבוֺד 29:2;…
- teljes magyar, X2: `׳מַלְאַךָ` → `—` — …), vö. 124:8; a ׳י י-ról ׳מַלְאַךָ ezt mondja: שְׁמִי ב…
- sz4 angol, N1: `׳פ` → `פ׳` — …re 33:17 (both J); ׳בְּשׁ ׳פ as the representati…
- sz5 angol, X2: `׳וְנַעֲשֶׂח` → `—` — …e oneself a name שׁ לָנוּ ׳וְנַעֲשֶׂח Gen 11:4 (J), וַיַּ…
- sz7 angol, N1: `׳ק` → `ק׳` — …(in Hexateuch) in phrase ׳ק ׳בְּשׁ ׳י Gen 4:26 (…
- sz7 angol, X11: `׳בְּשׁ` → `בְּשׁ׳` — … Hexateuch) in phrase ׳ק ׳בְּשׁ ׳י Gen 4:26 (J), ca…
- sz7 angol, X11: `׳י` → `י׳` — …euch) in phrase ׳ק ׳בְּשׁ ׳י Gen 4:26 (J), call …
- sz8 angol, N3: `׳תָּפַשׁ` → `תָּפַשׁ׳` — …t 5:11 (twice in verse); ׳תָּפַשׁ ׳י Prov 30:9; נִקְר…
- sz8 angol, X11: `׳י` → `י׳` — … often; people come ׳לְשׁ ׳י Josh 9:9 (R^D), so …
- sz8 angol, X11: `׳י` → `י׳` — … 83:17; swear with ׳בְּשׁ ׳י 1Sam 20:42; Deut 6:…
- sz8 angol, X11: `׳י` → `י׳` — …twice in verse); ׳תָּפַשׁ ׳י Prov 30:9; נִקְרָא …
- sz8 angol, X11: `׳י` → `י׳` — … compare Josh 7:9; ׳בְּשׁ ׳י, i.e. as his repres…
- sz9 angol, X11: `׳י` → `י׳` — …5; Psa 25:11; 31:4 +; ׳שׁ ׳י is powerful agent, …
- sz9 angol, X2: `׳חָבוּלי` → `—` — …; Psa 8:2; Psalm 8:10 +; ׳חָבוּלי שְׁמוֺ כְּבוֺד 29:2;…

## TEREMT-001

### TEREMT-001 — Gerinc-szavak: 10 hely

| Szó | szakaszok | rövidítőjel | rj. mintapótlás | I1/J1 | X3, X6–X10 | X4, X5 | átváltás | egyéb |
|---|---|---|---|---|---|---|---|---|
| תְּהוֹם H8415 | sz5, sz8, sz10, sz11, teljes | 3 |  |  | 3 | 2 |  | 2 |

### TEREMT-001 — Csak a lapon említett szavak: 0 hely


### TEREMT-001 — a gerinc-szavak rövidítőjel-sorai tételesen: 3 (érdemben nyitott 3, mintapótlásra vár 0)

**תְּהוֹם H8415**

- teljes magyar, N3: `׳אֶלתֿ` → `אֶלתֿ׳` — …24; átvitt értelemben ׳ת ׳אֶלתֿ קוֺרַא Zsolt 42:8 (…
- teljes magyar, N3: `׳רַבָּה` → `רַבָּה׳` — …emben ua.); ת מַעְיְנוֺת ׳רַבָּה 1Móz 7:11; 8:2 (P; …
- sz5 angol, N3: `׳אֶלתֿ` → `אֶלתֿ׳` — …ob 41:24; figurative, ׳ת ׳אֶלתֿ קוֺרַא Psa 42:8 (¦¦…

## ANTROP-001

### ANTROP-001 — Gerinc-szavak: 23 hely

| Szó | szakaszok | rövidítőjel | rj. mintapótlás | I1/J1 | X3, X6–X10 | X4, X5 | átváltás | egyéb |
|---|---|---|---|---|---|---|---|---|
| חַי H2416 | sz4, sz21, teljes | 4 |  |  |  | 3 |  |  |
| נֶ֫פֶשׁ H5315 | sz16, sz33, sz37, teljes | 9 |  |  | 3 | 4 |  |  |

### ANTROP-001 — Csak a lapon említett szavak: 64 hely

| Szó | szakaszok | rövidítőjel | rj. mintapótlás | I1/J1 | X3, X6–X10 | X4, X5 | átváltás | egyéb |
|---|---|---|---|---|---|---|---|---|
| אִישׁ H0376 | sz2, teljes | 2 |  |  |  | 5 |  |  |
| לֵב H3820 | sz2, sz13, sz16, sz20, teljes |  |  |  |  | 8 |  |  |
| לֵבָב H3824 | sz8, sz15, teljes | 4 |  |  | 2 | 5 |  |  |
| נְשָׁמָה H5397 | sz6 | 2 |  |  |  |  |  |  |
| קָדִים H6921 | sz5, teljes | 10 |  |  |  | 1 |  |  |
| רוּחַ H7307 | sz10, sz11, sz15, sz31, sz40, sz41, sz43, sz46, sz47, teljes | 6 |  |  | 10 | 1 | 2 |  |
| רוּחַ H7308 | sz6 | 2 |  |  |  |  |  |  |
| שָׁאַף H7602 | sz7 |  |  |  | 2 | 2 |  |  |

### ANTROP-001 — a gerinc-szavak rövidítőjel-sorai tételesen: 13 (érdemben nyitott 13, mintapótlásra vár 0)

**חַי H2416**

- teljes magyar, N1: `׳חַ` → `חַ׳` — …14:19; ׳י נַפְשְׁךָ וְחֵי ׳חַ amint Jahve él, és …
- teljes magyar, N2: `נ ׳` → `נ׳ ` — …26; 2Kir 2:2, 4, 6; 4:30 נ ׳וְחֵי חַיֶּךָ 2Sám 1…
- sz4 angol, N1: `׳חַ` → `חַ׳` — …14:19; ׳י נַפְשְׁךָ וְחֵי ׳חַ as Yahweh liveth an…
- sz4 magyar, N1: `׳חַ` → `חַ׳` — …14:19; ׳י נַפְשְׁךָ וְחֵי ׳חַ amint él Jahve, és …

**נֶ֫פֶשׁ H5315**

- teljes magyar, N1: `׳ב` → `ב׳` — … אחרי-val Zsolt 63:9; ׳נ ׳ב חשׁקה a lélek kötődi…
- teljes magyar, N1: `׳ל` → `ל׳` — …nem gondolhatjuk, hogy a ׳ל az értelemre, a ׳נ …
- teljes magyar, N2: `הנ ׳` → `הנ׳ ` — …, 11 (mind H); מן הַהִוא הנ ׳נכרתה az a személy k…
- teljes magyar, N2: `נ ׳` → `נ׳ ` — …nedés, gyűlölet, bosszú: נ ׳תֵּקַע מן a lélek el…
- teljes magyar, N2: `נ ׳` → `נ׳ ` — …ől Jer 6:8; Ez 23:17-18, נ ׳נקעה מן 23:18, 22, 2…
- teljes magyar, N3: `׳בג` → `בג׳` — …vagy: magadban, vö. 4b); ׳בג שׁער כמו Péld 23:7: …
- teljes magyar, X11: `נ ׳` → `נ׳ ` — … 19:15: tétlen ember; ׳נ נ ׳תחת személy személy …
- sz37 angol, N1: `׳ל` → `ל׳` — …unless we may think that ׳ל is used of intellec…
- sz37 magyar, N1: `׳ל` → `ל׳` — …nem gondolhatjuk, hogy a ׳ל az értelemre, a ׳נ …
