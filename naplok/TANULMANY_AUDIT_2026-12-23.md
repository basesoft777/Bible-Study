# GENERÁLT: eszkozok/ellenorzes/tanulmany_audit.py — kézzel nem szerkesztendő.

# Tanulmány-audit (CI jelentés mód)

*F37 T3 · jelentés mód: minden tanulmányfájl, nem bukik · commit `aaef0ad18` · 2026-12-23 · proveniencia: `scope=23 tanulmányfájl | forras=eszkozok/ellenorzes/tanulmany_audit.py | ts=2026-12-23T22:26Z`*

A „szint módosításnál” oszlop azt mutatja, mi lenne a találat szintje, ha egy PR az adott sort módosítaná (a kötelező mód csak az új vagy módosított sort bünteti, D8; az E20 fájlszintű: a módosított tanulmányon mindig piros). Javítást ez a jelentés nem végez (DT-F37-5).

## Összesítő szabályonként

| Szabály | Mit néz | Találat | Fájl | Szint módosításnál |
|---|---|---|---|---|
| E20 | kötelező szakasz (a Tanulmány sablonból) | 0 | 0 | — |
| E13 | kiejtés a héber/görög szó mellett (volt E21) | 151 | 21 | HIBA |
| E8 | versformátum (volt E22) | 0 | 0 | — |
| E9 | angol „sense” (volt E23) | 0 | 0 | — |
| E12 | naplójellegű szöveg 【NAPLO】 blokkon kívül (volt E24) | 187 | 23 | FIGYELMEZTETES |
| E2 | „ellenőrizve” jelölés proveniencia nélkül | 0 | 0 | — |
| E15 | SzPA-idézet hossza | 0 | 0 | — |

## Fájlonként

| Tanulmány | E20 | E13 | E8 | E9 | E12 | E2 | E15 |
|---|---|---|---|---|---|---|---|
| `genezis/1Moz_10v1-11v32_bovitett.md` | · | 6 | · | · | 7 | · | · |
| `genezis/1Moz_12v1-20_bovitett.md` | · | 11 | · | · | 11 | · | · |
| `genezis/1Moz_13v1-18_bovitett.md` | · | 9 | · | · | 7 | · | · |
| `genezis/1Moz_14_bovitett.md` | · | 7 | · | · | 7 | · | · |
| `genezis/1Moz_15_bovitett.md` | · | 2 | · | · | 5 | · | · |
| `genezis/1Moz_16_bovitett.md` | · | 6 | · | · | 4 | · | · |
| `genezis/1Moz_1v1_bovitett.md` | · | 13 | · | · | 11 | · | · |
| `genezis/1Moz_1v2-2v3_bovitett.md` | · | 19 | · | · | 23 | · | · |
| `genezis/1Moz_2v4-7_bovitett.md` | · | 4 | · | · | 7 | · | · |
| `genezis/1Moz_2v8-25_bovitett.md` | · | 6 | · | · | 8 | · | · |
| `genezis/1Moz_3v1-6_bovitett.md` | · | 6 | · | · | 10 | · | · |
| `genezis/1Moz_3v7-24_bovitett.md` | · | 10 | · | · | 15 | · | · |
| `genezis/1Moz_4v1-24_bovitett.md` | · | 4 | · | · | 6 | · | · |
| `genezis/1Moz_4v25-5v32_bovitett.md` | · | 7 | · | · | 10 | · | · |
| `genezis/1Moz_6v1-8_bovitett.md` | · | 10 | · | · | 9 | · | · |
| `genezis/1Moz_6v9-22_bovitett.md` | · | 7 | · | · | 11 | · | · |
| `genezis/1Moz_7v1-24_bovitett.md` | · | 6 | · | · | 9 | · | · |
| `genezis/1Moz_8v1-22_bovitett.md` | · | 8 | · | · | 5 | · | · |
| `genezis/1Moz_9v1-17_bovitett.md` | · | 3 | · | · | 4 | · | · |
| `genezis/1Moz_9v18-29_bovitett.md` | · | 4 | · | · | 7 | · | · |
| `ujszovetseg/1Thessz_5v23_bovitett.md` | · | · | · | · | 2 | · | · |
| `ujszovetseg/Rom_8v10_bovitett.md` | · | 3 | · | · | 4 | · | · |
| `ujszovetseg/Zsid_4v12_bovitett.md` | · | · | · | · | 5 | · | · |

## Találatok

### `genezis/1Moz_10v1-11v32_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 8 | HIBA | kiejtes nelkul: מִגְדָּל/אֲגַדְּלָה -- *v7 — 2026.09.03 (Sod-pont kiegészítve a מִגְדָּל/אֲגַדְּלָה [11:4↔12:2] közös |
| E13 | 9 | HIBA | kiejtes nelkul: גדל -- גדל gyök lelettel — ellentétes visszhang: Bábel önerőből, Ábrám ajándékba |
| E13 | 174 | HIBA | kiejtes nelkul: גדל -- A מִגְדָּל ("torony", 11:4) és az אֲגַדְּלָה ("naggyá teszem", 12:2) azonos גדל gyökből képződik — nem tematikus, hanem  |
| E13 | 212 | HIBA | kiejtes nelkul: שֵׁם -- A 2/a-2/e technikasor lefutott a study kulcsszavaira. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárt két korábban  |
| E13 | 218 | HIBA | kiejtes nelkul: צַיִד גִּבּוֹר -- \| צַיִד גִּבּוֹר (H6679/H6718) \| ✅ \| H6679↔H6718 kölcsönös/denominatív, egy gyökcsalád — triviális \| 18 / 19 \| nincs öná |
| E13 | 222 | HIBA | kiejtes nelkul: שָׁמַיִם -- \| שֵׁם / sém (H8034) \| ✅ \| két Strong-only javaslat (← H7760 "elhelyezni"; ← H8064 "ég") — **egyik sem BDB-igazolt** ("√ |
| E12 | 6 | FIGYELMEZTETES | *v8 — 2026.12.23 (F75, 8. menet: a „hetven nép” vitatott pontja megnevezett képviselőkkel [John Day; Augustinus, a saját számával], a Peshat erre utal |
| E12 | 8 | FIGYELMEZTETES | *v7 — 2026.09.03 (Sod-pont kiegészítve a מִגְדָּל/אֲגַדְּלָה [11:4↔12:2] közös |
| E12 | 13 | FIGYELMEZTETES | *v6 — 2026.08.15 (Alkalmazás pont kiegészítve nevesített tanítói szemszögekkel: Derek Prince — Blessing and Curses [Kánaán-átok, 9:25-27↔10:15-19]; Ke |
| E12 | 120 | FIGYELMEZTETES | Ehhez a mintázathoz egy önálló lexikai szál is társul: a **migdal** ("torony", 11:4) ugyanabból a **גדל** ("naggyá lenni/válni") gyökből képződik, min |
| E12 | 212 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study kulcsszavaira. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárt két korábban dokumentálatlan O |
| E12 | 227 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv', 'TAHOT_kivonat.tsv'. |
| E12 | 231 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Belső önellenőrzés |

### `genezis/1Moz_12v1-20_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 10 | HIBA | kiejtes nelkul: גדל -- *v3 — 2026.09.03 (גדול/אגדלה polyptoton hozzáadva a kulcsszótáblához és a Peshat-ponthoz — a "nagy nemzet" [12:2] és a " |
| E13 | 11 | HIBA | kiejtes nelkul: מִזְבֵּחַ -- *v2 — 2026.08.24 (2. pont táblázata kiegészítve pontos vers-hozzárendeléssel [Vers oszlop], tartalmi változás nélkül — a |
| E13 | 25 | HIBA | kiejtes nelkul: יְהוָה אמר -- Mózesként azonosított szerző/redaktor (hagyomány szerint), aki a Sínai-pusztai Izrael számára rögzíti ősei történetét —  |
| E13 | 76 | HIBA | kiejtes nelkul: גדל -- \| 12:2 \| אֲגַדְּלָה \| *agaddelá* \| H1431 \| "naggyá teszem" [a nevedet] — ugyanaz a גדל gyök, mint az előző sorban (גּוֹי |
| E13 | 91 | HIBA | kiejtes nelkul: πνεῦμα/ψυχή -- *Megjegyzés: e szakaszban πνεῦμα/ψυχή megkülönböztetés nem releváns — a fejezet nem tartalmazza egyik kulcsfogalmat sem. |
| E13 | 99 | HIBA | kiejtes nelkul: גדל -- YHWH radikális elhívással szólítja meg Ábrámot: három lépésben szakítja el korábbi identitásától — föld, rokonság, atyai |
| E13 | 135 | HIBA | kiejtes nelkul: ἐνευλογηθήσονται -- > *(kulcsszó: **áldás** — héberül *berachá*/*nivrechú*, a Septuaginta ἐνευλογηθήσονται kifejezésén keresztül közvetítve  |
| E13 | 177 | HIBA | kiejtes nelkul: גּוֹי -- A 2/a-2/e technikasor lefutott a study kulcsszavaira. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárt két korábban  |
| E13 | 184 | HIBA | kiejtes nelkul: גּוֹי גָּדוֹל -- \| גּוֹי גָּדוֹל (H1471+H1419) \| ✅ \| H1471 ← H1465 "hátrész/tömeg" — **Strong-only, BDB nem ad gyököt** — elutasítva; H14 |
| E13 | 188 | HIBA | kiejtes nelkul: קָרָא בְשֵׁם יְהוָה -- \| קָרָא בְשֵׁם יְהוָה (H7121+H8034) \| ✅ \| H7121 nincs/bizonytalan (primitív, esetleg H7122); H8034 két Strong-only javas |
| E13 | 190 | HIBA | kiejtes nelkul: נְגָעִים גְּדֹלִים -- \| נְגָעִים גְּדֹלִים (H5061+H1419) \| ✅ \| H5061←H5060 "érinteni" triviális; H1419←H1431 (l. fent) \| 78 / 526 \| nincs önál |
| E12 | 5 | FIGYELMEZTETES | *v5 — 2026.12.23 (F75, TM5.1. menet: a 6. szakasz „Alkalmazás és tanítványság” része a nevesített tanítókkal törölve; más tartalmi változás nincs)* |
| E12 | 6 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: *v4 — 2026.09.03 (Retroaktív „7. Lexikai audit — módszertani napló" |
| E12 | 7 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: szakasz felvéve, a v16 sablon kötelező elemének visszamenőleges |
| E12 | 8 | FIGYELMEZTETES | pótlása — a 2026.09.03-i eredeti audit eredményének formalizálása, új |
| E12 | 10 | FIGYELMEZTETES | *v3 — 2026.09.03 (גדול/אגדלה polyptoton hozzáadva a kulcsszótáblához és a Peshat-ponthoz — a "nagy nemzet" [12:2] és a "naggyá teszem nevedet" [12:2]  |
| E12 | 11 | FIGYELMEZTETES | *v2 — 2026.08.24 (2. pont táblázata kiegészítve pontos vers-hozzárendeléssel [Vers oszlop], tartalmi változás nélkül — a TAHOT_kivonat.tsv alapján a l |
| E12 | 12 | FIGYELMEZTETES | *v1 — 2026.08.15* |
| E12 | 144 | FIGYELMEZTETES | > 📎 Bővebben, a motívum kézi forrásában: 'motivumok/ISTENTISZT-001.md', „3. A PaRDeS keretrendszer — a motívum egészére alkalmazva” szakasz (Segítségü |
| E12 | 177 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study kulcsszavaira. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárt két korábban dokumentálatlan O |
| E12 | 183 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: \| בְּרָכָה / berachá (H1293) \| ✅ \| ← H1288 (*barakh*, "áldani") triviális (a H1288-kérdés önálló, nagyobb téma, l. korrekciós Code-prompt |
| E12 | 192 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv', 'TAHOT_kivonat.tsv'. |

### `genezis/1Moz_13v1-18_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 14 | HIBA | kiejtes nelkul: שָׂא -- study szövegében kétszer [13:10, 13:14] megjelenő שָׂא...עֵינָיו |
| E13 | 20 | HIBA | kiejtes nelkul: יהוה -- J4-torzítása [יהוה gyakorisága] tisztázva)* |
| E13 | 124 | HIBA | kiejtes nelkul: קָרָא בְשֵׁם יְהוָה -- **Segítségül hívta az Úr nevét (קָרָא בְשֵׁם יְהוָה)** — ⭐ **ez a harmadik előfordulás, elérte az emlékeztető küszöböt.* |
| E13 | 164 | HIBA | kiejtes nelkul: קָרָא, נָשָׂא, עַיִן, רָאָה, אֶרֶץ -- A 2/a-2/e technikasor lefutott a study mind a 7 kulcsszó-sorára. A 2/f (rögzült szópár együttes-előfordulás) már korábba |
| E13 | 168 | HIBA | kiejtes nelkul: קָרָא בְשֵׁם יְהוָה -- \| קָרָא בְשֵׁם יְהוָה (H7121+H3068) \| ✅ \| H7121 nincs (primitív gyök); H3068 ← "lenni" közismert, nem hoz új tartalmat \| |
| E13 | 171 | HIBA | kiejtes nelkul: רָעִים וְחַטָּאִים -- \| רָעִים וְחַטָּאִים (H7451+H2400) \| ✅ \| H7451←H7489 triviális (l. '1Moz_3v1-6'); H2400 ← "vétkezni" triviális \| 662 / 1 |
| E13 | 172 | HIBA | kiejtes nelkul: שָׂא נָא עֵינֶיךָ -- \| שָׂא נָא עֵינֶיךָ (H5375+H5869) \| ✅ \| l. fenti sor \| l. fenti sor \| l. fenti sor (2/f) \| nem releváns \| megerősítve \| |
| E13 | 174 | HIBA | kiejtes nelkul: וַיִּבֶן -- \| וַיִּבֶן...מִזְבֵּחַ (H1129+H4196) \| ✅ \| H1129 ← "építeni" triviális; H4196 ← "áldozni" triviális \| 376 / 401 \| nincs  |
| E13 | 178 | HIBA | kiejtes nelkul: יהוה -- **J4-torzítás tisztázva:** a kockázat-riport által jelzett magas ("5523 sosem idézett") szám kizárólag a יהוה (H3068) re |
| E12 | 13 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: *v3 — 2026.09.04 (Retroaktív 2/f-audit [protokoll v5] elvégezve: a |
| E12 | 18 | FIGYELMEZTETES | *v2 — 2026.09.03 (Új, kötelező 7. szakasz — Lexikai audit — felvéve; |
| E12 | 128 | FIGYELMEZTETES | > 📎 Bővebben, a motívum kézi forrásában: 'motivumok/ISTENTISZT-001.md', „3. A PaRDeS keretrendszer — a motívum egészére alkalmazva” szakasz (Segítségü |
| E12 | 164 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study mind a 7 kulcsszó-sorára. A 2/f (rögzült szópár együttes-előfordulás) már korábban (2026.09.04) le |
| E12 | 176 | FIGYELMEZTETES | *A 2026-12-23-án javított három szám szó-előfordulás, az 'n' az igehelyek száma: H5869 887, 'scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H5 |
| E12 | 180 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** 'Strong_szotar.tsv', 'TAHOT_kivonat.tsv'. |
| E12 | 184 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Önellenőrzés (belső, a végleges válasz előtt lefuttatva) |

### `genezis/1Moz_14_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 8 | HIBA | kiejtes nelkul: חנך -- nincs új tartalmi lelet; a study saját חנך [chanikáv/chanukká] |
| E13 | 76 | HIBA | kiejtes nelkul: πνεῦμα/ψυχή -- **πνεῦμα/ψυχή-megjegyzés:** e fejezetben egyik szó sem fordul elő — nem releváns. |
| E13 | 169 | HIBA | kiejtes nelkul: יַיִן, קֹנֵה, יָד -- A 2/a-2/e technikasor lefutott a study mind a 7 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a |
| E13 | 175 | HIBA | kiejtes nelkul: לֶחֶם וָיַיִן -- \| לֶחֶם וָיַיִן (H3899+H3196) \| ✅ \| H3899 ← "harcolni" valódi gyök-egybeesés, BDB nem ad etimológiát, study nem is állít |
| E13 | 177 | HIBA | kiejtes nelkul: קֹנֵה שָׁמַיִם וָאָרֶץ -- \| קֹנֵה שָׁמַיִם וָאָרֶץ (H7069) \| ✅ \| nincs (primitív gyök, "venni/birtokolni" — a study már tárgyalja a "birtokosa/alk |
| E13 | 178 | HIBA | kiejtes nelkul: עֶשֶׂר -- \| מַעֲשֵׂר / maaszér (H4643) \| ✅ \| ← עֶשֶׂר "tíz" triviális \| 32 \| nincs önálló \| nem releváns \| megerősítve \| |
| E13 | 183 | HIBA | kiejtes nelkul: βασιλεύς -- **LXX-híd, ellenőrizve, nincs teendő:** Zsid 7:2 ↔ βασιλεύς (G0935) és G4532 — a study 4. pontja már explicit idézi és t |
| E12 | 5 | FIGYELMEZTETES | *v4 — 2026.12.23 (F75, 2. menet: az 1Móz 14:22 kulcsszava H5375 helyett H7311, a héber alakkal együtt, a 2. és a 7. szakasz táblájában; a krisztofánia |
| E12 | 7 | FIGYELMEZTETES | *v3 — 2026.09.03 (Új, kötelező 7. szakasz — Lexikai audit — felvéve; |
| E12 | 11 | FIGYELMEZTETES | *v2 — 2026.08.16 (kiegészítve: az Ábrám-Sodoma király esküjéhez [14:22-23] korábban jelzett tanítói gap pótolva — Kenneth Copeland Ministries elsődleg |
| E12 | 128 | FIGYELMEZTETES | 📎 Bővebben, önálló tematikus feldolgozásban: 'Melkizedek_tematikus.md' (Melkizedek — király-pap rendje, kenyér és bor — a motívum teljes kánoni íve: 2 |
| E12 | 130 | FIGYELMEZTETES | 📎 Bővebben, önálló tematikus feldolgozásban: 'Rafaim_tematikus.md' (Rafeusok/óriás-népek — a 14:5-ben dokumentált רְפָאִים/Zuzim/Émim népcsoportot a t |
| E12 | 169 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study mind a 7 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a korábban dokumen |
| E12 | 185 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv', 'TAGNT_kivonat.tsv'. |

### `genezis/1Moz_15_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 156 | HIBA | kiejtes nelkul: אָמַן, חָשַׁב, צְדָקָה, עָנָה -- A 2/a-2/e technikasor lefutott a study mind a 11 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta  |
| E13 | 172 | HIBA | kiejtes nelkul: δικαιοσύνη -- **LXX-híd, ellenőrizve, nincs teendő:** Róm 4:3 ↔ δικαιοσύνη (G1343) és λογίζομαι (G3049) — a study 4. pontja már explic |
| E12 | 12 | FIGYELMEZTETES | *v2 — 2026.09.03 (Formázási hiba javítva: két nyers, meg nem jelenített |
| E12 | 156 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study mind a 11 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a korábban dokume |
| E12 | 174 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv', 'TAGNT_kivonat.tsv'. |
| E12 | 178 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Motívum-napló frissítés |
| E12 | 180 | FIGYELMEZTETES | Ez a tanulmány több új, illetve ismétlődő motívumot azonosított (hit mint betudott igazság — 15:6, első előfordulás, a tanulmány munkahipotézise szeri |

### `genezis/1Moz_16_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 9 | HIBA | kiejtes nelkul: יהוה -- J4-torzítása [יהוה gyakorisága] tisztázva)* |
| E13 | 79 | HIBA | kiejtes nelkul: πνεῦμα/ψυχή -- *Megjegyzés a πνεῦμα/ψυχή megkülönböztetésről:* e szakaszban egyik szó héber megfelelője (*rúach*/*nefes*) sem fordul el |
| E13 | 179 | HIBA | kiejtes nelkul: עָצַר, מַלְאָךְ, בְּאֵר לַחַי רֹאִי -- A 2/a-2/e technikasor lefutott a study mind a 7 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a |
| E13 | 186 | HIBA | kiejtes nelkul: מַלְאַךְ יְהוָה -- \| מַלְאַךְ יְהוָה (H4397+H3068) \| ✅ \| H4397 ← "elküldeni, mint megbízottat" — elveszett gyök; H3068 ← "lenni" közismert  |
| E13 | 187 | HIBA | kiejtes nelkul: שמע -- \| יִשְׁמָעֵאל / Jismáél (H3458) \| ✅ \| ← שמע "hallani" — már kifejtve a 6. pontban \| 48 \| ✅ már beépítve ("Isten meghallj |
| E13 | 193 | HIBA | kiejtes nelkul: Ἁγάρ -- **LXX-híd, ellenőrizve, nincs teendő:** Gal 4:24-25 ↔ Ἁγάρ (G0028) — a 4. pont már explicit, névvel tárgyalja ezt a kapc |
| E12 | 5 | FIGYELMEZTETES | *v3 — 2026.12.23 (F75, 10. menet: a Sod pusztai mintázata a Remezre vezetve, Illés és Krisztus párhuzama feltételes alakban; öt Strong-szám négyjegyűr |
| E12 | 7 | FIGYELMEZTETES | *v2 — 2026.09.03 (Új, kötelező 7. szakasz — Lexikai audit — felvéve; |
| E12 | 179 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study mind a 7 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a korábban dokumen |
| E12 | 195 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** 'Strong_szotar.tsv', 'TAGNT_kivonat.tsv'. |

### `genezis/1Moz_1v1_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 12 | HIBA | kiejtes nelkul: הַשָּׁמַיִם/הָאָרֶץ -- study szövegében ténylegesen együtt szereplő הַשָּׁמַיִם/הָאָרֶץ merizmus |
| E13 | 17 | HIBA | kiejtes nelkul: בְּרֵאשִׁית -- *v5 — 2026.09.02 (teljes lexikai újraaudit: mind az 5 tartalmi szó [בְּרֵאשִׁית, |
| E13 | 18 | HIBA | kiejtes nelkul: בָּרָא, אֱלֹהִים, הַשָּׁמַיִם, הָאָרֶץ -- בָּרָא, אֱלֹהִים, הַשָּׁמַיִם, הָאָרֶץ] önállóan, a teljes BDB-szócikkből |
| E13 | 20 | HIBA | kiejtes nelkul: בָּרָא -- a jelenlegi értelmezés megerősítve, eltérés nélkül; 1 szónál [בָּרָא] új, |
| E13 | 23 | HIBA | kiejtes nelkul: ἀρχή -- Ján 1:1 és Zsid 1:10 megerősítve [közös szó: ἀρχή, azonos jelentésárnyalat], |
| E13 | 89 | HIBA | kiejtes nelkul: ἐν ἀρχῇ ἐποίησεν ὁ θεὸς -- *📚 Lexikai megerősítés (2026.09.02):* ez nem csak tartalmi, hanem szó szerint lexikai visszhang. A LXX Genezis 1:1 (ἐν ἀ |
| E13 | 125 | HIBA | kiejtes nelkul: κατ -- > *"...Te Uram kezdetben (κατ' ἀρχάς) alapítottad a földet és a te kezeidnek művei az egek..."* **(kulcsszó: kezdetben — |
| E13 | 140 | HIBA | kiejtes nelkul: ἀρχή -- > ⚠️ **Lexikai figyelmeztetés (2026.09.02):** a Kol 1:16 idézet **helyesen NEM** a ἀρχή-szóegyezésre épül (bár a vers ké |
| E13 | 178 | HIBA | kiejtes nelkul: בְּרֵאשִׁית -- \| בְּרֵאשִׁית (H7225) \| ✅ \| nincs \| 51 \| nincs önálló \| nem releváns \| megerősítve, nincs eltérés \| |
| E13 | 188 | HIBA | kiejtes nelkul: ἀρχή -- \| Ján 1:1 \| ἀρχή (G0746) \| igen \| igen (1. jelentés mindkét helyen) \| ✅ megerősítve \| |
| E13 | 189 | HIBA | kiejtes nelkul: ἀρχή -- \| Zsid 1:10 \| ἀρχή (G0746) \| igen \| igen \| ✅ megerősítve, ÚJ idézetként felvéve \| |
| E13 | 190 | HIBA | kiejtes nelkul: ἀρχή -- \| Kol 1:16 \| ἀρχή (G0746) \| igen \| **NEM** (3. jelentés ott) \| ⚠️ hamis pozitív, dokumentálva \| |
| E13 | 191 | HIBA | kiejtes nelkul: θεός -- \| Zsid 11:3 \| — \| — \| — \| nincs releváns közös szó (csak generikus θεός) \| |
| E12 | 11 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: *v6 — 2026.09.04 (Retroaktív 2/f-audit [protokoll v5] elvégezve: a |
| E12 | 17 | FIGYELMEZTETES | *v5 — 2026.09.02 (teljes lexikai újraaudit: mind az 5 tartalmi szó [בְּרֵאשִׁית, |
| E12 | 28 | FIGYELMEZTETES | *v4 — 2026.08.24 (2. pont táblázata kiegészítve pontos vers-hozzárendeléssel [Vers oszlop], tartalmi változás nélkül — a teljes tanulmány egyetlen ver |
| E12 | 29 | FIGYELMEZTETES | *v3 — 2026.07.30 (nevesített tanítói szemszög részletesen kifejtve)* |
| E12 | 34 | FIGYELMEZTETES | *Ellenőrzés a 'PaRDeS_motivumok.md' alapján: eddig nem készült önálló tanulmány 1Mózesből (a könyv csak keresztutalásként szerepelt — 1Móz 2:7 az 1The |
| E12 | 89 | FIGYELMEZTETES | *📚 Lexikai megerősítés (2026.09.02):* ez nem csak tartalmi, hanem szó szerint lexikai visszhang. A LXX Genezis 1:1 (ἐν ἀρχῇ ἐποίησεν ὁ θεὸς...) és Ján |
| E12 | 124 | FIGYELMEZTETES | > 🔗 ⇒ **Zsid 1:10** *(beteljesedés, ÚJ, 2026.09.02)* |
| E12 | 140 | FIGYELMEZTETES | > ⚠️ **Lexikai figyelmeztetés (2026.09.02):** a Kol 1:16 idézet **helyesen NEM** a ἀρχή-szóegyezésre épül (bár a vers később, a "ἀρχαὶ" — "fejedelemsé |
| E12 | 142 | FIGYELMEZTETES | > *Ismétlődő motívum korábbi tanulmányodból: Zsid 4:12 (2026.07.28) — "ige mint megtestesült Logosz", ott Ján 1:1,14 kapcsolódással. Ez a 2. előfordul |
| E12 | 172 | FIGYELMEZTETES | ## 7. Lexikai audit — módszertani napló (2026.09.02, oszlop-bővítve 2026.09.05, 3/b terv) |
| E12 | 193 | FIGYELMEZTETES | **Amit ez a módszer NEM tett meg** (átláthatóság kedvéért): nem futott le formális "13-as kör" szűrés (ez a tanulmány nem tagja annak a listának). Az  |

### `genezis/1Moz_1v2-2v3_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 13 | HIBA | kiejtes nelkul: תֹהוּ וָבֹהוּ -- תֹהוּ וָבֹהוּ [H8414/H0922] szópár teljes körű együttes-előfordulás |
| E13 | 24 | HIBA | kiejtes nelkul: בָּרַךְ -- és nyelvészetileg túlállító volt. A "## 7. Lexikai audit" szakasz בָּרַךְ |
| E13 | 28 | HIBA | kiejtes nelkul: תְהוֹם -- *v4 — 2026.09.02 (teljes lexikai újraaudit a szakasz kulcsszavain: תְהוֹם, |
| E13 | 31 | HIBA | kiejtes nelkul: תְהוֹם/הום -- תְהוֹם/הום-gyök "morajlás" etimológia MEGERŐSÍTVE, helyes forrással |
| E13 | 33 | HIBA | kiejtes nelkul: צֶלֶם -- helyesbítve; (2) צֶלֶם [celem] etimológiai háttere ["kifaragott/kivésett |
| E13 | 37 | HIBA | kiejtes nelkul: φῶς -- estek át: φῶς [Ján 1:5, 2Kor 4:6], εἰκών [Kol 1:15 + Kol 3:10, Ef 4:24, |
| E13 | 38 | HIBA | kiejtes nelkul: θῆλυ -- 2Kor 3:18, 1Kor 11:7 — kibővítve], θῆλυ [Mt 19:4, Mk 10:6 — ÚJ idézet], |
| E13 | 39 | HIBA | kiejtes nelkul: ἕβδομος -- ἕβδομος+καταπαύω [Zsid 4:4 — pontosítás Zsid 4:9-11 mellett].)* |
| E13 | 41 | HIBA | kiejtes nelkul: צֶלֶם -- *v3 — 2026.08.24 (2. pont táblázatai kiegészítve pontos vers-hozzárendeléssel [Vers oszlop], tartalmi változás nélkül —  |
| E13 | 98 | HIBA | kiejtes nelkul: הום -- **⚠️ Megjegyzés a תְהוֹם (*tehóm*) gyökeréről (helyesbítve, 2026.09.02):** a szó a הום-gyökből ered — ezt a BDB **nem**  |
| E13 | 104 | HIBA | kiejtes nelkul: πνεῦμα -- **⚠️ Megjegyzés a רוּחַ (*ruach*) fordításáról:** A Károli "Isten Lelke" fordítása itt is elmossa a *ruach* elsődleges j |
| E13 | 257 | HIBA | kiejtes nelkul: ἄρσεν καὶ θῆλυ -- > **Lexikailag igazolt idézet**: Jézus a válás kérdésében szó szerint az 1Móz 1:27 LXX-fordítását idézi ("ἄρσεν καὶ θῆλυ |
| E13 | 267 | HIBA | kiejtes nelkul: φῶς -- > Pál kifejezetten az 1Móz 1:3 teremtő szavát vonatkoztatja az újjászületés belső megvilágosodására — ugyanaz a szó (φῶς |
| E13 | 269 | HIBA | kiejtes nelkul: תֹהוּ וָבֹהוּ -- **Remez** — [a תֹהוּ וָבֹהוּ formátlan/üres kezdőállapot mint a teremtés-előtti negatív minta — ugyanez a ritka szópár a |
| E13 | 340 | HIBA | kiejtes nelkul: זָכָר/נְקֵבָה -- \| זָכָר/נְקֵבָה (H2145+H5347) \| ✅ \| nincs \| 82 / 22 \| nincs önálló \| ✅ θῆλυ (G2338), Mt 19:4/Mk 10:6 \| megerősítve \| |
| E13 | 341 | HIBA | kiejtes nelkul: שָׁבַת -- \| שָׁבַת (H7673) \| ✅ \| nincs \| 71 \| nincs önálló \| ✅ ἕβδομος+καταπαύω, Zsid 4:4 \| megerősítve \| |
| E13 | 342 | HIBA | kiejtes nelkul: בָּרַךְ -- \| בָּרַךְ (H1288) \| ✅ \| nincs \| 330 \| nincs önálló (apró etimológiai adalék, l. 2. pont) \| nem releváns \| megerősítve \| |
| E13 | 343 | HIBA | kiejtes nelkul: קָדַשׁ -- \| קָדַשׁ (H6942) \| ✅ \| nincs \| 171 \| nincs önálló \| nem releváns \| megerősítve \| |
| E13 | 347 | HIBA | kiejtes nelkul: תֹהוּ וָבֹהוּ -- **2/f — Rögzült szópár együttes-előfordulás ellenőrzése (2026.09.04, protokoll v5):** a תֹהוּ וָבֹהוּ (H8414/H0922) szóp |
| E12 | 12 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: *v6 — 2026.09.04 (Retroaktív 2/f-audit [protokoll v5] elvégezve: a |
| E12 | 17 | FIGYELMEZTETES | motívumnapló-felvétel [PaRDeS_motivumok.md] külön, még hátralévő lépés.)* |
| E12 | 19 | FIGYELMEZTETES | *v5 — 2026.09.03 (Csonkítva a וַיְבָרֶךְ/H1288 etimológiai megjegyzés a |
| E12 | 28 | FIGYELMEZTETES | *v4 — 2026.09.02 (teljes lexikai újraaudit a szakasz kulcsszavain: תְהוֹם, |
| E12 | 32 | FIGYELMEZTETES | [H1949, l. 2. pont] — a korábbi, tévesen "nem igazolható" minősítés |
| E12 | 41 | FIGYELMEZTETES | *v3 — 2026.08.24 (2. pont táblázatai kiegészítve pontos vers-hozzárendeléssel [Vers oszlop], tartalmi változás nélkül — a TAHOT_kivonat.tsv alapján mi |
| E12 | 42 | FIGYELMEZTETES | *v2 — 2026.08.15 (kiegészítve: Nevesített tanítói szemszög az Alkalmazás pontban — Capps, Hagin, Copeland, Derek Prince, Wigglesworth)* |
| E12 | 48 | FIGYELMEZTETES | *Ellenőrzés a 'PaRDeS_motivumok.md' alapján: már készült tanulmány 1Mózesből (1Móz 1:1), ezért ez a pont aktiválódik.* Az előző tanulmány a "Kezdetben |
| E12 | 98 | FIGYELMEZTETES | **⚠️ Megjegyzés a תְהוֹם (*tehóm*) gyökeréről (helyesbítve, 2026.09.02):** a szó a הום-gyökből ered — ezt a BDB **nem** a תְהוֹם (H8415) szócikke alat |
| E12 | 138 | FIGYELMEZTETES | **⚠️ Megjegyzés a צֶלֶם (celem) vershez rendeléséről (TÖBBSZÖRÖS ELŐFORDULÁS, PONTOSÍTANDÓ):** a szó a 'TAHOT_kivonat.tsv' szerint mindkét versben elő |
| E12 | 143 | FIGYELMEZTETES | visszhang (ÚJ, 2026.09.02, teljes-előfordulás feltárás alapján):** a BDB |
| E12 | 194 | FIGYELMEZTETES | **📚 Lexikai ellenőrzés (2026.09.02):** mindhárom ige teljes BDB-szócikke ellenőrizve — nincs eltérés a jelenlegi értelmezéstől. Egy apró etimológiai a |
| E12 | 215 | FIGYELMEZTETES | pozitív kijelentésének (l. 2. pont lexikai kiegészítése). |
| E12 | 255 | FIGYELMEZTETES | > 🔗 ⇒ **Mt 19:4 / Mk 10:6** *(beteljesedés, ÚJ, 2026.09.02)* |
| E12 | 265 | FIGYELMEZTETES | > 🔗 ⇒ **Ján 1:5 / 2Kor 4:6** *(beteljesedés, ÚJ, 2026.09.02)* |
| E12 | 271 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: > 🔗 ↔ **Jer 4:23** *(párhuzam, ÚJ, 2026.09.04, retroaktív 2/f-audit)* |
| E12 | 275 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: > 🔗 ↔ **Ézs 34:11** *(párhuzam, ÚJ, 2026.09.04, retroaktív 2/f-audit)* |
| E12 | 287 | FIGYELMEZTETES | > **📚 Pontosítás (2026.09.02, LXX-alapú lexikai audit):** a ténylegesen **szó szerinti** idézet nem ez a szakasz, hanem **Zsid 4:4** ("Mert így szólot |
| E12 | 301 | FIGYELMEZTETES | 📎 Bővebben, önálló tematikus feldolgozásban: 'archivum/TEREMT-001/Tehom_tematikus.md' (a *tehóm*/ἄβυσσος [*abüsszosz*] — mélység motívuma — az 1:2-ben |
| E12 | 330 | FIGYELMEZTETES | ## 7. Lexikai audit — módszertani napló (2026.09.02, oszlop-bővítve 2026.09.05, 3/b terv) |
| E12 | 342 | FIGYELMEZTETES | \| בָּרַךְ (H1288) \| ✅ \| nincs \| 330 \| nincs önálló (apró etimológiai adalék, l. 2. pont) \| nem releváns \| megerősítve \| |
| E12 | 347 | FIGYELMEZTETES | **2/f — Rögzült szópár együttes-előfordulás ellenőrzése (2026.09.04, protokoll v5):** a תֹהוּ וָבֹהוּ (H8414/H0922) szópár teljes körű ellenőrzése ('T |
| E12 | 349 | FIGYELMEZTETES | **Amit ez a módszer NEM tett meg:** az audit a motívumnaplóba ('PaRDeS_motivumok.md') nem írt. Azóta mindkét lelet szerepel benne: a *tohú vavohú* 'TE |

### `genezis/1Moz_2v4-7_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 12 | HIBA | kiejtes nelkul: נֶפֶשׁ -- *v4 — 2026.09.03 (Pontosítás a 7. szakaszban: a נֶפֶשׁ←נָפַשׁ [H5314] |
| E13 | 15 | HIBA | kiejtes nelkul: נֶפֶשׁ -- *v3 — 2026.09.03 (Vitatott pont kiegészítve a נֶפֶשׁ [nefesh] BDB- |
| E13 | 166 | HIBA | kiejtes nelkul: יָצַר -- **Elutasított/triviálisnak minősített Origin-lánc-elemek:** תוֹלְדוֹת (H8435) ← H3205 "nemzeni" (triviális); יָצַר (H333 |
| E13 | 168 | HIBA | kiejtes nelkul: ψυχή -- **LXX-híd, ellenőrizve, nincs teendő:** 1Kor 15:45 ↔ G5590 (ψυχή)/G2198 (ζάω) — a Sod blokk már explicit idézi és magyar |
| E12 | 12 | FIGYELMEZTETES | *v4 — 2026.09.03 (Pontosítás a 7. szakaszban: a נֶפֶשׁ←נָפַשׁ [H5314] |
| E12 | 15 | FIGYELMEZTETES | *v3 — 2026.09.03 (Vitatott pont kiegészítve a נֶפֶשׁ [nefesh] BDB- |
| E12 | 18 | FIGYELMEZTETES | *v2 — 2026.08.24 (2. pont táblázata kiegészítve pontos vers-hozzárendeléssel [Vers oszlop], tartalmi változás nélkül — minden szó egyértelműen 2:4-hez |
| E12 | 19 | FIGYELMEZTETES | *v1 — 2026.07.31* |
| E12 | 25 | FIGYELMEZTETES | *Ellenőrzés a 'PaRDeS_motivumok.md' alapján: két korábbi tanulmány készült már 1Mózesből — 1Móz 1:1 (a teremtő szó / creatio ex nihilo témában) és 1Mó |
| E12 | 131 | FIGYELMEZTETES | **Ismétlődő motívum korábbi tanulmányodból:** a "lehelet / élet lehelete" motívum már szerepel a 'PaRDeS_motivumok.md' naplóban (1Móz 2:7 ← 1Thessz 5: |
| E12 | 170 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** a fenti adatok a 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv' és 'TAGNT_kivonat.tsv' fájlokból származnak. |

### `genezis/1Moz_2v8-25_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 14 | HIBA | kiejtes nelkul: עֲרוּמִּים -- *v4 — 2026.09.03 (Remez-pont kiegészítve az עֲרוּמִּים [2:25] / עָרוּם [3:1] |
| E13 | 17 | HIBA | kiejtes nelkul: μέσῳ -- kereszthivatkozás kiegészítve a μέσῳ [„közepette"] lexikai párhuzammal |
| E13 | 20 | HIBA | kiejtes nelkul: גַּן -- *v3 — 2026.08.24 (2. pont táblázatai kiegészítve pontos vers-hozzárendeléssel [Vers oszlop], tartalmi változás nélkül —  |
| E13 | 175 | HIBA | kiejtes nelkul: ἐν -- > Az Éden kertjéből kitiltott **élet fája** a Jelenések könyvében, az új teremtésben tér vissza — a kezdet és a vég össz |
| E13 | 228 | HIBA | kiejtes nelkul: לֹא, טוֹב, אִשָּׁה, אִישׁ, דָּבַק, אֶחָד -- A 2/a-2/e technikasor lefutott a study mind a 14 kulcsszavára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a k |
| E13 | 235 | HIBA | kiejtes nelkul: עֵץ הַדַּעַת טוֹב וָרָע -- \| עֵץ הַדַּעַת טוֹב וָרָע (H6086+H1847) \| ✅ \| H1847←H3045 "tudni" triviális \| 92 \| nincs önálló \| nem releváns \| megerős |
| E12 | 14 | FIGYELMEZTETES | *v4 — 2026.09.03 (Remez-pont kiegészítve az עֲרוּמִּים [2:25] / עָרוּם [3:1] |
| E12 | 20 | FIGYELMEZTETES | *v3 — 2026.08.24 (2. pont táblázatai kiegészítve pontos vers-hozzárendeléssel [Vers oszlop], tartalmi változás nélkül — a TAHOT_kivonat.tsv alapján a  |
| E12 | 21 | FIGYELMEZTETES | *v2 — 2026.07.31 (javítva: a szó szerinti tükörfordítás pótolva minden kulcsszövegnél)* |
| E12 | 70 | FIGYELMEZTETES | **⚠️ Megjegyzés a גַּן (gan) vershez rendeléséről:** a szó a 'TAHOT_kivonat.tsv' szerint mindkét versben előfordul — 1Móz 2:8-ban ("kertet ültetett Éd |
| E12 | 89 | FIGYELMEZTETES | **Ismétlődő motívum korábbi tanulmányodból:** az ember méltóságáról és felelősségi köréről szóló motívum ("uralom-megbízás") már szerepel a 'PaRDeS_mo |
| E12 | 98 | FIGYELMEZTETES | **⚠️ Megjegyzés az עֵזֶר כְּנֶגְדּוֹ (ézer kenegdó) vershez rendeléséről:** ez a pontos kifejezés szó szerint megismétlődik 1Móz 2:20-ban is ("nem tal |
| E12 | 228 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study mind a 14 kulcsszavára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a korábban a prózába |
| E12 | 249 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv', 'TAHOT_kivonat.tsv', 'TAGNT_kivonat.tsv', 'LXX_kivonat_Genezis.tsv' |

### `genezis/1Moz_3v1-6_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 6 | HIBA | kiejtes nelkul: נָחָשׁ/נָחַשׁ -- *v6 — 2026.09.03 (Új megjegyzés a נָחָשׁ/נָחַשׁ gyök-kapcsolat helyes |
| E13 | 9 | HIBA | kiejtes nelkul: נָחָשׁ -- *v5 — 2026.08.24 (2. pont táblázata kiegészítve pontos vers-hozzárendeléssel [Vers oszlop], tartalmi változás nélkül — a |
| E13 | 55 | HIBA | kiejtes nelkul: נָחָשׁ -- **Megjegyzés a נָחָשׁ gyök-kapcsolatáról:** a Strong-szótár a נָחָשׁ ("kígyó") főnevet a נָחַשׁ ("jósolni, varázsolni")  |
| E13 | 144 | HIBA | kiejtes nelkul: עָרוּם, תִגְּעוּ, פֶּן־תְּמֻתוּן, יֹדְעֵ -- A 2/a-2/e technikasor lefutott a study kulcsszavaira. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a korábban d |
| E13 | 151 | HIBA | kiejtes nelkul: פֶּן־תְּמֻתוּן -- \| פֶּן־תְּמֻתוּן (H6435+H4191) \| ✅ \| H6435←H6437 "fordulni" triviális; H4191 nincs (primitív gyök) \| 133 / 840 \| nincs ö |
| E13 | 152 | HIBA | kiejtes nelkul: יֹדְעֵי טוֹב וָרָע -- \| יֹדְעֵי טוֹב וָרָע (H3045+H2896+H7451) \| ✅ \| H3045 nincs (primitív gyök); H2896←H2895 triviális (l. '1Moz_2v8-25'); H7 |
| E12 | 5 | FIGYELMEZTETES | *v7 — 2026.12.23 (F75, TM5.1. menet: a 6. szakasz „Alkalmazás és tanítványság” része a nevesített tanítókkal törölve; más tartalmi változás nincs)* |
| E12 | 6 | FIGYELMEZTETES | *v6 — 2026.09.03 (Új megjegyzés a נָחָשׁ/נָחַשׁ gyök-kapcsolat helyes |
| E12 | 9 | FIGYELMEZTETES | *v5 — 2026.08.24 (2. pont táblázata kiegészítve pontos vers-hozzárendeléssel [Vers oszlop], tartalmi változás nélkül — a TAHOT_kivonat.tsv alapján a l |
| E12 | 10 | FIGYELMEZTETES | *v4 — 2026.08.21 (javítva: a "0. Sorozat-kontextus" pontban a kronológiailag helytelen hivatkozás — 1Móz 5 és 1Móz 10-11 mint "korábbi" előzmény — elt |
| E12 | 53 | FIGYELMEZTETES | **⚠️ Megjegyzés a נָחָשׁ (nachás, "kígyó") vershez rendeléséről:** a szó a 'TAHOT_kivonat.tsv' szerint háromszor fordul elő a szakaszban — 1Móz 3:1-be |
| E12 | 115 | FIGYELMEZTETES | **Motívum-napló ellenőrzés:** a 'PaRDeS_motivumok.md' fájl jelenlegi kulcsszó-indexében egyik itt azonosított motívum sem szerepelt korábban, tehát mi |
| E12 | 144 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study kulcsszavaira. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a korábban dokumentálatlan עָ |
| E12 | 148 | FIGYELMEZTETES | \| נָחָשׁ / nachás (H5175) \| ✅ \| ↔ H5172 ("jósolni") — Strong fordított irányt ad, BDB "denominative from נָחָשׁ" a helyes irányt mutatja \| 31 \| ✅ beép |
| E12 | 159 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv', 'TAHOT_kivonat.tsv', 'TAGNT_kivonat.tsv'. |
| E12 | 163 | FIGYELMEZTETES | *Belső önellenőrzés: kiejtés ✓, ⚠️ + nevesített képviselők ✓, arányok ✓, kereszthivatkozás-formátum, cím, idézett szöveg és kulcsszó-zárójel ✓, Sod fe |

### `genezis/1Moz_3v7-24_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 7 | HIBA | kiejtes nelkul: עֵרֻמִּם -- retroaktívan: mind a 18 kulcsszó BDB-ellenőrizve. A v.7 עֵרֻמִּם |
| E13 | 115 | HIBA | kiejtes nelkul: πνεῦμα/ψυχή -- **Megjegyzés πνεῦμα/ψυχή vonatkozásában:** ebben a szakaszban nem fordul elő sem a *pneuma*, sem a *pszükhé* megfelelője |
| E13 | 187 | HIBA | kiejtes nelkul: אָרוּר -- 📎 Bővebben, önálló tematikus feldolgozásban: 'Bun_kovetkezmenyeinek_gyuruzese_tematikus.md' ("A bűn következményeinek gy |
| E13 | 224 | HIBA | kiejtes nelkul: חֲגֹרֹת -- \| חֲגֹרֹת (H2290) \| ✅ \| igen → H2296 (*chágar*, "felövezni") \| 8 \| nincs önálló \| nem releváns \| triviális, megerősítve  |
| E13 | 227 | HIBA | kiejtes nelkul: זֶרַע -- \| זֶרַע (H2233) \| ✅ \| igen → H2232 (*zára*, "vetni") \| 229 \| nincs önálló \| nem releváns \| triviális, megerősítve \| |
| E13 | 229 | HIBA | kiejtes nelkul: עָקֵב -- \| עָקֵב (H6119) \| ✅ \| igen → H6117 (*áqáv*, "sarkon fogni, kicselezni" — a Jákób-név gyöke) \| 14 \| dokumentálva, nem tar |
| E13 | 230 | HIBA | kiejtes nelkul: עִצְּבוֹנֵךְ -- \| עִצְּבוֹנֵךְ (H6093) \| ✅ \| igen → H6087 (*ácáv*, "fájni, bánkódni") \| 3 \| nincs önálló \| nem releváns \| triviális, meg |
| E13 | 235 | HIBA | kiejtes nelkul: כָּתְנוֹת -- \| כָּתְנוֹת (H3801) \| ✅ \| nincs (ismeretlen eredetű gyök) \| 29 \| nincs önálló \| nem releváns \| megerősítve, nincs eltéré |
| E13 | 237 | HIBA | kiejtes nelkul: כְּרֻבִים -- \| כְּרֻבִים (H3742) \| ✅ \| nincs (bizonytalan eredetű) \| 91 \| nincs önálló \| nem releváns \| megerősítve, nincs eltérés \| |
| E13 | 238 | HIBA | kiejtes nelkul: לַהַט -- \| לַהַט (H3858) \| ✅ \| igen → H3857 (*láhat*, "lángolni") \| 1 \| nincs önálló \| nem releváns \| triviális, megerősítve \| |
| E12 | 5 | FIGYELMEZTETES | *v4 — 2026.12.23 (F75, TM5.1. menet: a 6. szakasz „Alkalmazás és tanítványság” része a nevesített tanítókkal törölve, a „Kiegészítő megjegyzés” alszak |
| E12 | 6 | FIGYELMEZTETES | *v3 — 2026.09.04 (Teljes lexikai audit [protokoll 2/a-2/f] elvégezve, |
| E12 | 7 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: retroaktívan: mind a 18 kulcsszó BDB-ellenőrizve. A v.7 עֵרֻמִּם |
| E12 | 8 | FIGYELMEZTETES | Strong-számának 2026.08.24 óta nyitott kérdése LEZÁRVA — a felhasználó |
| E12 | 13 | FIGYELMEZTETES | *v2 — 2026.08.24 (2. pont táblázatai kiegészítve pontos vers-hozzárendeléssel [Vers oszlop], tartalmi változás nélkül — minden szó egyértelműen versre |
| E12 | 14 | FIGYELMEZTETES | *v1 — 2026.07.31* |
| E12 | 54 | FIGYELMEZTETES | \| 3:7 \| עֵרֻמִּם \| erumím \| H5903 (*erom*) \| mezítelenek — javítva 2026.09.04-én, l. "## 7." szakasz \| |
| E12 | 187 | FIGYELMEZTETES | 📎 Bővebben, önálló tematikus feldolgozásban: 'Bun_kovetkezmenyeinek_gyuruzese_tematikus.md' ("A bűn következményeinek gyűrűzése — átok, föld és romlás |
| E12 | 215 | FIGYELMEZTETES | ## 7. Lexikai audit — módszertani napló (2026.09.04, oszlop-bővítve 2026.09.05, 3/b terv) |
| E12 | 217 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: *Ez a szakasz nem PaRDeS-tartalom, hanem a retroaktív 2/a-2/f technikasor átlátható dokumentálása.* |
| E12 | 241 | FIGYELMEZTETES | **A v.7 עֵרֻמִּם (*erumím*) Strong-számának javítása — indoklás:** a 2026.08.24-i, emberi döntésre váró tétel lezárva. Friss 'TAHOT_kivonat.tsv'-ellen |
| E12 | 253 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Önellenőrzés |
| E12 | 258 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Kiegészítés (2026.08.01) |
| E12 | 260 | FIGYELMEZTETES | A Hós 6:7-tel kapcsolatos, "szövetség Ádámmal" vitatott kérdés — kiegészítő igehelyekkel (Jób 31:33, Zsolt 82:7, Hós 8:1, Róm 5:12-14) — bekerült a fe |
| E12 | 264 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Következő lépés a sorozatban |

### `genezis/1Moz_4v1-24_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 76 | HIBA | kiejtes nelkul: נוֹד -- \| 4:12 \| נָע וָנָד \| *ná vánád* \| H5128/H5110 \| „bujdosó és kóborló" — igepár, gyök szerint rokon a „Nód" (נוֹד) helynév |
| E13 | 102 | HIBA | kiejtes nelkul: רֹבֵץ -- - A „bűn az ajtó előtt leselkedik" (רֹבֵץ) kép egy ragadozó állat lapulására utaló szó — ugyanez a mintázat (a fenyegeté |
| E13 | 166 | HIBA | kiejtes nelkul: חַטָּאת -- 📎 Bővebben, önálló tematikus feldolgozásban: 'Bun_kovetkezmenyeinek_gyuruzese_tematikus.md' ("A bűn következményeinek gy |
| E13 | 201 | HIBA | kiejtes nelkul: Ἅβελ -- **LXX-híd, ellenőrizve, nincs teendő:** a jelzett görög szavak (Ἅβελ G0006, Κάϊν G2535, δῶρον G1435, προσφέρω G4374, θυσ |
| E12 | 14 | FIGYELMEZTETES | *v2 — 2026.09.03 (Új, kötelező 7. szakasz — Lexikai audit — felvéve; |
| E12 | 166 | FIGYELMEZTETES | 📎 Bővebben, önálló tematikus feldolgozásban: 'Bun_kovetkezmenyeinek_gyuruzese_tematikus.md' ("A bűn következményeinek gyűrűzése — átok, föld és romlás |
| E12 | 205 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** a fenti adatok a 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv' és 'TAGNT_kivonat.tsv' fájlokból származnak. |
| E12 | 209 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Terminológiai és formai önellenőrzés |
| E12 | 221 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Javasolt következő igeszakasz |
| E12 | 223 | FIGYELMEZTETES | A 'PaRDeS_motivumok.md' „Feldolgozott igeszakaszok" táblázata szerint a sorozat logikus következő lépése **1Móz 4:25 – 5:32** (Séth vonala, a Sétita g |

### `genezis/1Moz_4v25-5v32_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 15 | HIBA | kiejtes nelkul: צֶלֶם/דְּמוּת -- ellenőrizve, Origin-lánc követve. Új 2/f-lelet: a צֶלֶם/דְּמוּת szópár |
| E13 | 92 | HIBA | kiejtes nelkul: πνεῦμα/ψυχή -- **Megjegyzés a πνεῦμα/ψυχή-párhuzamhoz:** ebben a szakaszban a *ruach* (szellem) vagy *nefes* (lélek) szavak nem forduln |
| E13 | 193 | HIBA | kiejtes nelkul: תּוֹלְדֹת -- \| תּוֹלְדֹת (H8435) \| ✅ \| igen → H3205 (*jálad*, "szülni") \| 39 \| nincs önálló \| nem releváns \| triviális, megerősítve \| |
| E13 | 194 | HIBA | kiejtes nelkul: דְּמוּת -- \| דְּמוּת (H1823) \| ✅ \| igen → H1819 (*dámáh*, "hasonlítani") \| 25 \| ✅ 2/f lelet, l. lent \| nem releváns \| triviális, me |
| E13 | 195 | HIBA | kiejtes nelkul: צֶלֶם -- \| צֶלֶם (H6754) \| ✅ \| nincs (bizonytalan eredetű) \| 17 \| ✅ 2/f lelet, l. lent \| nem releváns \| megerősítve \| |
| E13 | 198 | HIBA | kiejtes nelkul: נֹחַ / יְנַחֲמֵנוּ -- \| נֹחַ / יְנַחֲמֵנוּ (H5146+H5162) \| ✅ \| H5146 ← H5118 ("nyugalom") — BDB az 5:29 névmagyarázatot "hagyományos etimológi |
| E13 | 202 | HIBA | kiejtes nelkul: צֶלֶם -- **2/f — Rögzült szópár együttes-előfordulás ellenőrzése:** a צֶלֶם (H6754) és דְּמוּת (H1823) szavak teljes körű ellenőr |
| E12 | 13 | FIGYELMEZTETES | *Bővített PaRDeS-tanulmány — v2, 2026.09.04 (Teljes lexikai audit |
| E12 | 14 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: [protokoll 2/a-2/f] elvégezve, retroaktívan: mind a 7 kulcsszó BDB- |
| E12 | 100 | FIGYELMEZTETES | A szakasz két, jól elkülöníthető egységből áll. A 4:25-26 lezárja a Kain-elbeszélést: Éva egy „másik magot" kap Ábel helyett — Séthet —, majd Séth fiá |
| E12 | 154 | FIGYELMEZTETES | **Módszertani pontosítás (konkordancia-ellenőrzés után):** a לָקַח *laqach* (H3947) ige, amellyel 5:24 Isten cselekvését leírja, **966-szor** fordul e |
| E12 | 186 | FIGYELMEZTETES | ## 7. Lexikai audit — módszertani napló (2026.09.04, oszlop-bővítve 2026.09.05, 3/b terv) |
| E12 | 188 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: *Ez a szakasz nem PaRDeS-tartalom, hanem a retroaktív 2/a-2/f technikasor átlátható dokumentálása.* |
| E12 | 200 | FIGYELMEZTETES | *A H1980 és a H3947 száma a 2026-12-23-i lekérdezésből, szó-előfordulásban (az 'n' az igehelyek száma): 'scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv |
| E12 | 202 | FIGYELMEZTETES | **2/f — Rögzült szópár együttes-előfordulás ellenőrzése:** a צֶלֶם (H6754) és דְּמוּת (H1823) szavak teljes körű ellenőrzése ('TAHOT_kivonat.tsv') meg |
| E12 | 206 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Formai önellenőrzés |
| E12 | 223 | FIGYELMEZTETES | **Kapcsolódó motívum-forrás:** 📎 Bővebben, a motívum kézi forrásában: 'motivumok/ISTENTISZT-001.md', „3. A PaRDeS keretrendszer — a motívum egészére a |

### `genezis/1Moz_6v1-8_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 16 | HIBA | kiejtes nelkul: עצ״ב -- lexikai kapcsolatokat [jetzer/jacar, עצ״ב-lánc]; a study megfogalmazása |
| E13 | 109 | HIBA | kiejtes nelkul: πνεῦμα/ψυχή -- ### Megjegyzés a πνεῦμα/ψυχή-párhuzamról |
| E13 | 123 | HIBA | kiejtes nelkul: יצ״ר -- A יֵצֶר (*jetzer*, "hajlam/formálás") szó ugyanabból a יצ״ר gyökből származik, mint a 2:7-ben használt וַיִּיצֶר (*vajji |
| E13 | 127 | HIBA | kiejtes nelkul: חֵן -- A szöveg tanítása kettős. Egyfelől az emberi szív romlottsága nem elszigetelt eset (mint Kainnál), hanem egyetemes állap |
| E13 | 131 | HIBA | kiejtes nelkul: וַיִּתְעַצֵּב -- A Peshat/Remez rétegekből ténylegesen levezethető mélység: Isten "bánkódása" (וַיִּתְעַצֵּב) ugyanazzal a szógyökkel fej |
| E13 | 154 | HIBA | kiejtes nelkul: יצ״ר -- > 🔗 **1Móz 2:7** — „...és **formálta** (וַיִּיצֶר, *vajjitzer* — kulcsszó: formálás, ugyanaz a יצ״ר gyök, mint a *jetzer |
| E13 | 160 | HIBA | kiejtes nelkul: עצ״ב -- > 🔗 **1Móz 3:17** — „...átkozott legyen a föld te miattad, **fáradságos munkával** (בְּעִצָּבוֹן, *be'itzavon* — kulcssz |
| E13 | 162 | HIBA | kiejtes nelkul: וַיִּתְעַצֵּב -- *Miért kapcsolódik:* Isten "bánkódása" (6:6, וַיִּתְעַצֵּב) szó szerint ugyanazt a gyököt használja, amellyel Ő maga súj |
| E13 | 178 | HIBA | kiejtes nelkul: רַע -- 📎 Bővebben, önálló tematikus feldolgozásban: 'Bun_kovetkezmenyeinek_gyuruzese_tematikus.md' ("A bűn következményeinek gy |
| E13 | 221 | HIBA | kiejtes nelkul: נִחַם, עָצַב, מָחָה -- A 2/a-2/e technikasor lefutott a study mind a 11 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta  |
| E12 | 14 | FIGYELMEZTETES | *v2 — 2026.09.03 (Új, kötelező 7. szakasz — Lexikai audit — felvéve; |
| E12 | 178 | FIGYELMEZTETES | 📎 Bővebben, önálló tematikus feldolgozásban: 'Bun_kovetkezmenyeinek_gyuruzese_tematikus.md' ("A bűn következményeinek gyűrűzése — átok, föld és romlás |
| E12 | 180 | FIGYELMEZTETES | 📎 Bővebben, önálló tematikus feldolgozásban: 'Isten_fiai_Nefilim_Gibborim_tematikus.md' ("Isten fiai — Nefilim — Gibborim" motívum-komplexum — a 6:2/6 |
| E12 | 208 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Formai önellenőrzés (elvégezve) |
| E12 | 221 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study mind a 11 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a נִחַם, עָצַב, מ |
| E12 | 238 | FIGYELMEZTETES | - 'scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H1121 \| n=3659 \| ts=2026-12-23T17:27Z' (3659 igehely, 4943 szó-előfordulás) |
| E12 | 239 | FIGYELMEZTETES | - 'scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H1320 \| n=241 \| ts=2026-12-23T17:27Z' (241 igehely, 270 szó-előfordulás) |
| E12 | 240 | FIGYELMEZTETES | - 'scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H7307 \| n=348 \| ts=2026-12-23T17:06Z' (348 igehely, 378 szó-előfordulás) |
| E12 | 242 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv', 'TAHOT_kivonat.tsv'. |

### `genezis/1Moz_6v9-22_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 10 | HIBA | kiejtes nelkul: מַבּוּל -- nincs új tartalmi lelet; a מַבּוּל-etimológia [יבל] BDB által explicit |
| E13 | 137 | HIBA | kiejtes nelkul: πνεῦμα/ψυχή -- ### Megjegyzés a πνεῦμα/ψυχή-párhuzamról |
| E13 | 163 | HIBA | kiejtes nelkul: עֲצֵי־גֹפֶר -- **A "gófer-fa" azonosítása** — az עֲצֵי־גֹפֶר kifejezés a Szentírásban kizárólag itt fordul elő (hapax legomenon), így p |
| E13 | 197 | HIBA | kiejtes nelkul: שָׁחַת -- 📎 Bővebben, önálló tematikus feldolgozásban: 'Bun_kovetkezmenyeinek_gyuruzese_tematikus.md' ("A bűn következményeinek gy |
| E13 | 203 | HIBA | kiejtes nelkul: תָּמִים -- **Rabbinikus hang:** a תָּמִים... בְּדֹרֹתָיו ("feddhetetlen... nemzedékei között") kifejezés klasszikus vitát váltott k |
| E13 | 227 | HIBA | kiejtes nelkul: שָׁחַת, תֵּבָה, עֲצֵי־גֹפֶר -- A 2/a-2/e technikasor lefutott a study mind a 10 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta  |
| E13 | 238 | HIBA | kiejtes nelkul: יבל -- \| מַבּוּל / mabbúl (H3999) \| ✅ \| ← יבל BDB "derivation dubious... but improbable" \| 13 \| nincs önálló \| nem releváns \| e |
| E12 | 9 | FIGYELMEZTETES | *v2 — 2026.09.03 (Új, kötelező 7. szakasz — Lexikai audit — felvéve; |
| E12 | 61 | FIGYELMEZTETES | - 'scope=range:1Móz 6:17 \| forras=TAHOT_kivonat.tsv \| strong=H7307 \| n=1 \| ts=2026-12-23T15:20Z' |
| E12 | 62 | FIGYELMEZTETES | - 'scope=range:1Móz 6 \| forras=TAHOT_kivonat.tsv \| strong=H2416 \| n=2 \| ts=2026-12-23T15:20Z' (6:17, 6:19) |
| E12 | 63 | FIGYELMEZTETES | - 'scope=range:1Móz 6 \| forras=TAHOT_kivonat.tsv \| strong=H5315 \| n=0 \| ts=2026-12-23T15:20Z' |
| E12 | 197 | FIGYELMEZTETES | 📎 Bővebben, önálló tematikus feldolgozásban: 'Bun_kovetkezmenyeinek_gyuruzese_tematikus.md' ("A bűn következményeinek gyűrűzése — átok, föld és romlás |
| E12 | 227 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study mind a 10 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a korábban dokume |
| E12 | 243 | FIGYELMEZTETES | - 'scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H7307 \| n=348 \| ts=2026-12-23T15:20Z' (348 vers, 378 szó) |
| E12 | 244 | FIGYELMEZTETES | - 'scope=TAHOT-teljes \| forras=TAHOT_kivonat.tsv \| strong=H2416 \| n=449 \| ts=2026-12-23T15:20Z' (449 vers, 498 szó) |
| E12 | 245 | FIGYELMEZTETES | - 'scope=TAHOT-teljes+TAGNT-teljes \| forras=TAGNT_kivonat.tsv+TAHOT_kivonat.tsv \| strong=H7307+H2416 \| n=14 \| ts=2026-12-23T15:20Z' |
| E12 | 247 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv', 'TAHOT_kivonat.tsv'. |
| E12 | 251 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Formai önellenőrzés (elvégezve) |

### `genezis/1Moz_7v1-24_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 145 | HIBA | kiejtes nelkul: πνεῦμα/ψυχή -- ### Megjegyzés a πνεῦμα/ψυχή-párhuzamról |
| E13 | 189 | HIBA | kiejtes nelkul: רוּחַ -- *Miért kapcsolódik:* a BDB szócikk (H5397) saját maga veti össze a két igehelyet: a 2:7-es *nismat chajjím* ("élet lehel |
| E13 | 207 | HIBA | kiejtes nelkul: שאר -- *Miért kapcsolódik:* Noé — "csak Noé marada meg" (23. v.) — a Szentírás első, névvel jelölt megmaradó maradéka; irányjel |
| E13 | 217 | HIBA | kiejtes nelkul: בְּעֶצֶם הַיּוֹם הַזֶּה -- **Rabbinikus hang:** a Bereseit Rabbá (32-33) klasszikus hagyománya szerint a hét napos haladék (4, 10. v.) Metusélah gy |
| E13 | 250 | HIBA | kiejtes nelkul: וַיִּשָּׁאֶר אַךְ -- \| וַיִּשָּׁאֶר אַךְ (H7604+H0389) \| ✅ \| H0389 ← H0403 ("bizonyára") — triviális \| H7604: 133 / H0389: 161 \| ✅ dokumentál |
| E13 | 267 | HIBA | kiejtes nelkul: λείπω -- - ✅ Sod fegyelem: a maradék-elv (Róm 9:27) kapcsolat gyök-szintű lexikai adatokkal (héber שאר, görög λείπω) alátámasztva |
| E12 | 6 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: *v3 — 2026.09.03 (Retroaktív „7. Lexikai audit — módszertani napló" |
| E12 | 7 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: szakasz felvéve, a v16 sablon kötelező elemének visszamenőleges |
| E12 | 8 | FIGYELMEZTETES | pótlása — a 2026.09.03-i eredeti audit eredményének formalizálása, új |
| E12 | 10 | FIGYELMEZTETES | *v2 — 2026.09.03 (Róm 9:27 gyök-szintű lexikai alátámasztás hozzáadva; új Remez-pont: nismat chajjím [2:7] ↔ nismat rúach chajjím [7:22] dekreáció-pár |
| E12 | 211 | FIGYELMEZTETES | 📎 Bővebben, önálló tematikus feldolgozásban: 'Tehom_tematikus.md' (a *tehóm*/ábüσσος — mélység motívuma — a 7:11-ben dokumentált dekreációt a teljes g |
| E12 | 241 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study mind a 6 kulcsszó-sorára (2. pont táblázatai: táhór, tehóm, arubbot hasámájim, szágár, nismat rúac |
| E12 | 254 | FIGYELMEZTETES | **Elutasított leletek:** a Róm 9:27 kereszthivatkozás Strong-szám-szinten üres metszetet ad (a kockázat-riport ezt piros zászlóként jelezte) — ez NEM  |
| E12 | 256 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** a fenti adatok a 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv', 'TAHOT_kivonat.tsv', 'TAGNT_kivonat.tsv' és 'LXX_k |
| E12 | 260 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Formai önellenőrzés (elvégezve) |

### `genezis/1Moz_8v1-22_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 6 | HIBA | kiejtes nelkul: נוח -- *v2 — 2026.09.03 (Sod-pont kiegészítve a נוח gyök-hármas lelettel — Noé |
| E13 | 7 | HIBA | kiejtes nelkul: מָנוֹחַ -- neve, a galamb מָנוֹחַ-a és a נִיחֹחַ [kedves illat, 21. v.] mind ugyanabból |
| E13 | 125 | HIBA | kiejtes nelkul: πνεῦμα/ψυχή -- ### Megjegyzés a πνεῦμα/ψυχή-párhuzamról |
| E13 | 149 | HIBA | kiejtes nelkul: נוח -- Ez a gyök-mintázat a fejezet zárómondatában is folytatódik: amikor Isten "megérzi a kedves illatot" (רֵיחַ הַנִּיחֹחַ, * |
| E13 | 153 | HIBA | kiejtes nelkul: אֲרָרָט -- **Az Ararát-hegy azonosítása** — a héber „Ararát" (אֲרָרָט) az ókori Urartu királyság térségére utal, amely a mai Örmény |
| E13 | 229 | HIBA | kiejtes nelkul: פָּרוּ וְרָבוּ -- A 2/a-2/e technikasor lefutott a study mind a 7 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a |
| E13 | 235 | HIBA | kiejtes nelkul: עֲלֵה־זַיִת -- \| עֲלֵה־זַיִת (H5929+H2132) \| ✅ \| H5929 ← "felemelkedni" triviális; H2132 ← H2099 nem ad új tartalmat \| 18 / 38 \| nincs  |
| E13 | 238 | HIBA | kiejtes nelkul: רֵיחַ הַנִּיחֹחַ -- \| רֵיחַ הַנִּיחֹחַ (H7381+H5207) \| ✅ \| H5207 ← H5117 (*nuach*, "pihenni") — Noé nevével (נֹחַ) és a study saját *manoach |
| E12 | 6 | FIGYELMEZTETES | *v2 — 2026.09.03 (Sod-pont kiegészítve a נוח gyök-hármas lelettel — Noé |
| E12 | 199 | FIGYELMEZTETES | 📎 Bővebben, önálló tematikus feldolgozásban: 'Tehom_tematikus.md' (a *tehóm*/ábüσσος — mélység motívuma — a 8:2-ben dokumentált helyreállítást a telje |
| E12 | 229 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study mind a 7 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a korábban dokumen |
| E12 | 243 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv'. |
| E12 | 247 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Formai önellenőrzés (elvégezve) |

### `genezis/1Moz_9v1-17_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 10 | HIBA | kiejtes nelkul: קֶשֶׁת, עוֹלָם -- nincs új tartalmi lelet; két ígéretes etimológia [קֶשֶׁת, עוֹלָם] |
| E13 | 104 | HIBA | kiejtes nelkul: πνεῦμα/ψυχή -- ### Megjegyzés a πνεῦμα/ψυχή-párhuzamról |
| E13 | 198 | HIBA | kiejtes nelkul: צֶלֶם -- A 2/a-2/e technikasor lefutott a study mind a 7 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a |
| E12 | 9 | FIGYELMEZTETES | *v2 — 2026.09.03 (Új, kötelező 7. szakasz — Lexikai audit — felvéve; |
| E12 | 198 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: A 2/a-2/e technikasor lefutott a study mind a 7 kulcsszó-sorára. 2026.09.05-i retroaktív ellenőrzés (3/b terv) lezárta a korábban dokumen |
| E12 | 210 | FIGYELMEZTETES | **Forrás-hivatkozási fegyelem:** 'Strong_szotar.tsv', 'BDB_teljes_unabridged.tsv'. |
| E12 | 214 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Formai önellenőrzés (elvégezve) |

### `genezis/1Moz_9v18-29_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 86 | HIBA | kiejtes nelkul: πνεῦμα/ψυχή -- ### Megjegyzés a πνεῦμα/ψυχή-párhuzamról |
| E13 | 100 | HIBA | kiejtes nelkul: יֶפֶת -- Noé "a föld embere" (*is há'adámá*) kifejezés visszautal Ádámra, akit a föld porából (*adámá*) formáltak (2:7) — Noé egy |
| E13 | 116 | HIBA | kiejtes nelkul: עֶרְוַת אָבִיו רָאָה -- **Khám vétkének pontos természete — lexikai alapú kiegészítés (ÚJ, 2026.09.04, retroaktív lexikai audit).** A fenti (5.  |
| E13 | 184 | HIBA | kiejtes nelkul: עֶרְוָה -- \| עֶרְוָה (H6172) \| ✅ \| igen → H6168 (*áráh*, "lemeztelenít") \| 54 \| ✅ új ⚠️ vitatott pont a "## 3." szakaszban \| nem re |
| E12 | 11 | FIGYELMEZTETES | *v2 — 2026.09.04 (Teljes lexikai audit [protokoll 2/a-2/f] elvégezve, |
| E12 | 12 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: retroaktívan: mind a 6 kulcsszó BDB-ellenőrizve. Új ⚠️ vitatott pont |
| E12 | 116 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: **Khám vétkének pontos természete — lexikai alapú kiegészítés (ÚJ, 2026.09.04, retroaktív lexikai audit).** A fenti (5. pontban idézett)  |
| E12 | 146 | FIGYELMEZTETES | *Miért kapcsolódik:* **tematikus, nem lexikai kapocs** — ha Jáfet lakása Sém sátraiban a Sém Istenéhez tartozó közösségbe való befogadást jelenti (l.  |
| E12 | 176 | FIGYELMEZTETES | ## 7. Lexikai audit — módszertani napló (2026.09.04, oszlop-bővítve 2026.09.05, 3/b terv) |
| E12 | 178 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: *Ez a szakasz nem PaRDeS-tartalom, hanem a retroaktív 2/a-2/f technikasor átlátható dokumentálása.* |
| E12 | 191 | FIGYELMEZTETES | naplojellegu szoveg 【NAPLO】 blokkon kivul: ## Formai önellenőrzés (elvégezve) |

### `ujszovetseg/1Thessz_5v23_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E12 | 6 | FIGYELMEZTETES | *v1 — 2026.07.28* |
| E12 | 11 | FIGYELMEZTETES | *Ellenőrzés a 'PaRDeS_motivumok.md' alapján: ez az első tanulmány 1Thesszalonikából — nincs korábbi tanulmány ugyanabból a könyvből, ezért ez a pont k |

### `ujszovetseg/Rom_8v10_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E13 | 51 | HIBA | kiejtes nelkul: ζωή -- **⚠️ Megjegyzés a πνεῦμα (*pneuma*) fordításáról:** A Károli itt "lélek"-nek fordítja a πνεῦμα szót, holott a görög nem  |
| E13 | 66 | HIBA | kiejtes nelkul: πνεῦμα -- ⚠️ **Vitatott pont:** a πνεῦμα (8:10) az ember saját szellemére vagy a bennük lakó Szent Szellemre utal-e? |
| E13 | 68 | HIBA | kiejtes nelkul: πνεῦμα -- - **Gordon Fee** (*God's Empowering Presence*, pünkösdi/Assemblies of God hátterű) erőteljesen a Szent Szellem olvasata  |
| E12 | 6 | FIGYELMEZTETES | *v2 — 2026.07.30 (Alkalmazás pont Derek Prince tanítása alapján)* |
| E12 | 11 | FIGYELMEZTETES | *Ellenőrzés a 'PaRDeS_motivumok.md' alapján: eddig nem készült önálló tanulmány a Rómaiakhoz írt levélből (csak keresztutalásként szerepelt Róm 8:23 é |
| E12 | 108 | FIGYELMEZTETES | **Ismétlődő motívum korábbi tanulmányodból:** a "test mint a megváltás tárgya" motívum már szerepel a 'PaRDeS_motivumok.md' naplóban (Róm 8:23; 1Kor 1 |
| E12 | 137 | FIGYELMEZTETES | *v2 — 2026.07.30: az Alkalmazás és tanítványság pont kibővítve és forrásolva Derek Prince tanítása alapján.* |

### `ujszovetseg/Zsid_4v12_bovitett.md`

| Szabály | Sor | Szint módosításnál | Részlet |
|---|---|---|---|
| E12 | 7 | FIGYELMEZTETES | *v1 — 2026.07.28* |
| E12 | 12 | FIGYELMEZTETES | *Ellenőrzés a 'PaRDeS_motivumok.md' alapján: ez az első tanulmány a Zsidókhoz írt levélből — nincs korábbi tanulmány ugyanabból a könyvből, ezért ez a |
| E12 | 55 | FIGYELMEZTETES | **Ismétlődő motívum korábbi tanulmányodból:** a *pneuma*/*pszükhé* megkülönböztetés motívuma már szerepel a 'PaRDeS_motivumok.md' naplóban, az 1Thessz |
| E12 | 144 | FIGYELMEZTETES | *v2 — 2026.07.28: kiegészítve Jel 1:16 második Remez-kereszthivatkozással (δίστομος szómegfelelés).* |
| E12 | 145 | FIGYELMEZTETES | *v3 — 2026.07.30: az Alkalmazás és tanítványság pont kibővítve és forrásolva Derek Prince tanítása alapján.* |
