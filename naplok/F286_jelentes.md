# F286 — záró friss olvasás a három próbalapon: jelentés

**A szerkesztő szava:** „A javaslat szerint megyünk tovább. Te készítesz el minden feladat briefet. És inditod el őket. Párhozamosan ha lehetséges.” — a mért eredmény: a lapon látható hibahelyek száma laponként **TEREMT 16 → 24, HAMART 45 → 115, ISTENTISZT 12 → 55 (73 → 194)**. A friss olvasás **144 új helyet** talált (T 19, H 80, I 45), ebből **36 S1**. **A 36 S1-ből 27 igazolt hamis**, 9 nem hamis, 0 nem eldönthető (9.). A 9 nem hamis hely nélkül a szám 185 (T/H/I 22/110/53). A Z19-lista mérce szerint élő 73 helyéből 24 valójában javult, csak a mérce nem látja; 49 él tovább, és él a mérce által „nem igazolt” H:2599 is (50).

**Mért lelet:** 194 látható hibahely a három lapon (73-at mutatott a mérce). A növekedés oka nem romlás. 133 új hely már a Z19-kori lapon is ott állt, csak a Z19 olvasása nem jelölte. 11 új hely a Z19 óta került a lapra; ebből 3 S1 (T:853, I:808, I:1423). ⛔ F241-K35 (lent, 6.).

`scope=TEREMT-001, HAMART-001, ISTENTISZT-001 (TUDOMANYOS), a main c8237d4e (az F285 merge-e) generátorából | forras=lapgen_helyszam.py --general a gépsorban (133 mp) → ~/.pardes/f286/main; 8 friss opus olvasó alágens; naplok/F286_olvasoi_talalatok.tsv (207 sor); a mérce: adat/lapgen_helyszam.tsv (F267-lista, 294 hely) | ts=2026-12-09T19:59+01:00`

*FELADATOK #286 · brief: `F286_ZARO_OLVASAS_BRIEF.md` · a session: F286 záró olvasó (claude-opus-5-5, VPS; a kért modell opus, egyezik), indult 2026-12-09 19:43 · ág: `claude/f286-zaro-olvasas` · kiegészítés az indító sessiontől (az integrátor, local_b40a6dd8): F241-K27 és F241-K32 helyenként, a mérce (`eszkozok/lapgen_helyszam.py`) érintetlen.*

## 1. A számok laponként

| lap | előtte (mérce) | a mércéből valójában javult | mérce szerint él, az olvasás szerint is | új, látható (S1/S2/S3/S4) | **utána** | új, külső tudáson múló (nem számolt) |
|---|---|---|---|---|---|---|
| TEREMT-001 | 16 | 11 | 5 | 19 (3/5/0/11) | **24** | 1 |
| HAMART-001 | 45 | 11 | 35 | 80 (25/26/9/20) | **115** | 13 |
| ISTENTISZT-001 | 12 | 2 | 10 | 45 (8/31/1/5) | **55** | 21 |
| **összesen** | **73** | **24** | **50** | **144 (36/62/10/36)** | **194** | **35** |

- **Előtte:** a `lapgen_helyszam.py` a main F285 utáni lapján: élő 16/45/12. Nem igazolt 1/1/2: T:212, H:2599, I:124, I:1565.
- **A mérce táblája** (`adat/lapgen_helyszam.tsv`) eddig az F282 alapvonalát mutatta (22/129/21). Most a mai lapon újraírva (`--ir`): 16/45/12. A négy „nem igazolt” sor `ok` cellájában az F286 döntése áll (2. szakasz). A kód és a helylista nem változott.
- **A „valójában javult” 24 hely** (T/H/I 11/11/2): a K32 tíz helyéből 9 (3.), a K32-n kívül 15 (4.). A HAMART élő 35 helyében benne a H:2599 (2.). Ezeknél az F267-idézet szövege a lapon maradt, a hiba megszűnt körülötte. A K27 négy helyét a mérce eleve nem élőnek veszi; a döntés (mind eltűnt) a számot nem változtatja.
- **Új hely:** az olvasó sora, amely a mai mérce egyik élő helyével sem azonos. A forrásosztály a nyomból: adat (BDB/Thayer-idézet) 51, sablon 46, próza 29, indoklás-mező 12, ismeretlen 6.
- **Régi vagy új szöveg.** Az idézet 133 új helynél a Z19-kori lapon (`~/.pardes/f267_gyors`) is szó szerint áll: ezek a Z19 olvasásából kimaradtak. 11 helynél az idézet a Z19 óta került a lapra.
- **Az olvasó a mérce 73 élő helyéből 26-ot jelölt újra** („maradt”). A többi 47-et egyenként a lapon néztem meg: 24 javult (3., 4.), 23 él (4.).

## 2. F241-K27 — a négy „nem igazolt” hely (és az ötödik)

| hely | a Z19-idézet és baj | a mai lap (idézet) | döntés |
|---|---|---|---|
| T:212 (`idezet:B09`, S1) | „ἄβυσσον (abüsszon) \| — \| bezárt mélység”: a „—” szerint a szótár nem ad jelentést, a 4.2 szerint igen | 212. sor: „mélységbe — ἄβυσσον (abüsszon) \| (a) \| bezárt mélység \| …”; a 221. sor: „(a) Szócikk egésze — mélység: a tenger mélye és az alvilág, a halottak és a démonok lakóhelye.” | **eltűnt (javítva):** a jelentés-cella a szócikk egészére utal, nincs ellentmondás |
| H:724 (`proza:indoklas_kh`, S2) | „nem a negatív kritérium lexémája.” (önismétlő, érthetetlen) | 684. sor: „…a קָלַל (qalal, …) szava áll bennük, de a lánc egyik szava sem: ez az átok-szó nem tartozik a lánc szavai közé.”; a „lexémalist…” szó a lapon 0× | **eltűnt (javítva)**; a mérce ma maga is javítottnak méri |
| I:124 (kulcs nélkül, S1) | „\| A szavak minden előfordulása \| 204 \|”: a „minden” hamis, a 204 együttes előfordulás | 124. sor: „\| A szavak együttes előfordulása \| 204 \| A teljes Ó- és Újszövetség versei, amelyekben a motívum héber, ill. görög szavai együtt állnak \|” | **eltűnt (javítva)** |
| I:1565 (`proza:valtozas`, S1) | „(560 vers, ebből 456 a teljes szókeresés öt csoportos sorában)”: ellentmond az 579/470-nek | 1543. sor: „…verseket számol, nem táblasorokat (az akkori mérés szerint 560 vers, ebből 456 …)”; a változásjegyzék az 1. kiadás akkori állapotát írja, a mai 599 − 20 = 579 (112. sor) nem ütközik vele | **eltűnt (javítva)**; ugyanezen a soron az S2 „Az arany lap első kiadása” él (az olvasó is jelölte) |
| H:2599 (`proza:indoklas_kh`, S4; a mai „nem igazolt”, a K27-ben nem szerepelt) | „A Zsolt 127:2 kivételesen tartalmazza a rokon”: a (b) jegyzet szövege soronként ismétlődik | 2589. sortól: „Az emberi fáradság/hiábavalóság … A Zsolt 127:2 kivételesen tartalmazza a rokon עֶצֶב (ecev, „fáradság”) szót …” a Préd-sorokban újra; az olvasó a 2674. sorban külön jelölte | **él** (a kulcs ma `proza:olvasoi_indoklas`, ezért nem igazolja a mérce) |

A K27 válasza szerint: a négy hely eldöntve, egyik sem kerül a lap élő listájára. A H:2599 a HAMART élő 35 helyében számol.

## 3. F241-K32 — a 10 „a mérce nem látja” hely

| hely | a Z19-idézet és baj | a mai lap (idézet) | döntés |
|---|---|---|---|
| T:1315 (S4) | „*Refer others to github.com/STEPBible as the source of the data.*” — angol licencszöveg felvezetés nélkül | 1313. sor: „**A licencek előírt forrásmegjelölései** (a licencadó szövegével, eredeti nyelven):”; 1317. sor: „*STEPBible-adatok:* Data created by … · Refer others to github.com/STEPBible as the source of the data. …” | **javult** |
| T:1317 (S2) | „*(You MAY make changes yourself, …)*” — önálló sor, nem derül ki, kire vonatkozik | ugyanaz az 1317. sor a „STEPBible-adatok:” címke és a bevezető alatt | **javult** (a bevezető megmondja, hogy szándékosan eredeti nyelvű licencadói szöveg) |
| T:1329 (S2) | „*Országos Széchényi Könyvtár, … (MEK 00161)*” — címke nélkül | 1329. sor: „*Károli-fordítás (1908):* Országos Széchényi Könyvtár, Magyar Elektronikus Könyvtár (MEK 00161)” | **javult** |
| H:3260 (S4) | „*LXX morphology data by Seth Kushniryk, CC BY 4.0” — ugyanaz a forrás kétszer | 3242. sor: „*lxx-morph:* lxx-morph, © Seth Kushniryk, CC BY 4.0, github.com/OpenScriptorium/lxx-morph. LXX morphology data by Seth Kushniryk, CC BY 4.0, derived from …” | **él**: egy sorba került, de a szerző és a licenc egy soron belül kétszer áll (a TEREMT 1315. sorában ugyanígy) |
| T:762 (S2) | „- **1.** mélység, a föld alatti vizeké” — csak az 1. félkövér | 768–772. sor: „- **1.** …”, „- **2.** (mély) tenger”, … „- **5.** örvény”; a 774. sor szerint mind az öt pontnak van motívumhelye | **javult** |
| I:659 (S2) | „Qal 1.a — a szótár csak alakot közöl (19 hely)” — hiányzó szülőpontok | 659–661. sor: „  - Qal 1 *(külön meghatározás nélkül)*” / „    - Qal 1.a — …”; Qal 2, Qal 4 szülőpont is áll, a Qal 3-mal egy szinten | **javult** |
| I:795 (S2) | „2.a rendszerint személyé” — a 2.a az 1. alatt | 798–799. sor: „  - 2\. *(külön meghatározás nélkül)*” / „    - 2.a rendszerint személyé” | **javult** |
| H:1267 (S2) | „1 helyen több” — csonka | 1268. sor: „διαφθείρω … 1 újszövetségi hely: 1 helyen több lehetséges jelentés” | **javult** |
| H:1269 (S2) | „1 helyen több” | 1270. sor: „ἐπικατάρατος … 1 újszövetségi hely: 1 helyen egy jelentés” | **javult** (a csonka alak eltűnt; a mérce a 2140. és 2142. sor azonos szövegét számolja itt) |
| H:1271 (S2) | „1 helyen több” | 1272. sor: „κατάρα … 1 újszövetségi hely: 1 helyen egy jelentés” | **javult** (mint fent) |

Összesen 9 javult, 1 él (H:3260).

## 4. A mérce további vakfoltja: 15 javult hely a K32-n kívül, és a nem jelölt élő helyek

Az olvasó a mérce 73 élő helyéből 47-et nem jelölt (a K32 tíz helyével együtt). Ezeket a lapon egyenként megnéztem. **A K32-n kívül 15 hely javult**, a K32 mintájára, mert az F267-idézet általános mondatrész, amely a lap más soraiban is áll:

| helyek | a Z19-baj | a mai lap | döntés |
|---|---|---|---|
| H:723, 724, 725, 726, 728, 736, 738, 739 (`k3.miert.teljesseg.halo.csoport`, S1) | „a közös ok alapján kizárt 71 versből itt csak az első szerepel”: az „első” betűrendi (1Kir/1Krón) | a csoportsorok ma kánoni első versnél állnak: 679. „1Móz 1:25”, 680. „1Móz 2:17”, 684. „1Móz 8:11”, 688. „1Móz 13:10”, 691. „1Móz 18:20”, 692. „1Móz 24:41”, 695. „1Móz 37:34”, 703. „2Móz 23:1” (a Z19-ben: 1Kir 1:52, 2:8, 7:46, 8:31, 8:36, 1Krón 7:22, 12:17, 20:1). Szúrópróba: az 1Móz 8:8 nem a qalal-csoport tagja (`adat/jeloltek.tsv` 512. sor: egyenként elutasítva) | **javult** (8 S1) |
| T:589–594 (`proza:indoklas_kh` / `olvasoi_indoklas`, S1) | „fordítása, nem a tehómé”: újszövetségi versnél a héber szóhoz mér | 595–600. sor: „Mt 18:6 … nem az abüsszoszé”, „Luk 6:48 … nem az abüsszoszé”, „Ján 4:11 … nem az abüsszoszé”, „2Kor 11:25 … nem az abüsszoszé”; újszövetségi sorban „nem a tehómé” 0× | **javult** (6 S1; a T:589 is) |
| T:23 (`proza:kivonat`, S1) | „pedig 96 más versben … fordítanak”: a 3. szakasz 94-et ír | 23. sor: „… pedig 96 más versben más héber vagy görög szót fordítanak; ezek közül 94 a kizárt helyek egy közös csoportjában áll, kettő (Ézs 44:27, 2Pét 2:4) külön.” | **javult** |

A maradék **23 nem jelölt hely él** a lapon (az F267-idézet és a baj változatlan): T:7 (a „lánc” magyarázat nélkül), T:744 (a 4.1–4.7 kettős számozása), T:1124 (angol műcím; az olvasó a szomszédos 1126. sort jelölte), T:1226 („kiadás előtti változat, még nem idézhető”), H:470, H:623, H:852 (JSir-sorrend), H:852 (az `ISMETLODO` gyűjtősor), H:915, H:927, H:1147, H:1193, H:1788, H:1885, H:2042, H:2190, H:2217, H:2677, I:1059, I:1230, I:1286, I:1390, I:1435. Mellettük él a K32-es H:3260 (3.).

## 5. Az új helyek

**A teljes lista:** `naplok/F286_olvasoi_talalatok.tsv`, 207 sor. A sorok az alábbiak szerint oszlanak meg:

| sorfajta | db |
|---|---|
| maradt (a mérce élő helye) | 27 |
| új, látható | 144 |
| új, külső tudáson múló (`kulso`) | 35 |
| elvetve | 1 |

A 35 külső sor, a Z19 szabálya szerint, a számba nem kerül. Ezek versszámok, évszázadok és torzult héber alakok a BDB-idézetben. A repó adatával egyiket sem vetettem össze; a Z19-ben a hasonlók többsége adat-eredetű volt (N280).

**Az új S1 helyek (36):**

| hely | idézet | baj (az olvasóé) | forrás | szöveg |
|---|---|---|---|---|
| H:457 | „A szövetség átkai között egy mondat a föld termésére szól” | A lap maga is szövetségi átoknak nevezi a helyet, a 7. sor szerint viszont nem tartozik ide az a hely, amely az átkot a szövetség rendjében mondja ki. A felvétel ellentmond a lap saját kizárási szabályának, és a lap nem indokolja a kivételt. | `proza:kapcsolodas` | régi szöveg |
| H:675 | „(182 eset, 1654 vers)” | A cím 182 esetet ígér, de a táblázatnak csak 176 sora van, így a szám nem egyezik a látható táblázattal. | `k3.csoport.cim.vers` | régi szöveg |
| H:662 | „A test enyészete vagy romlandósága, nem a föld romlása” | A sor egyik példája a Luk 12:33, amely a (x) jegyzet szerint a moly rágásáról szól, nem a test enyészetéről, így a „Mit jelent” oszlop nem illik a példához. | `proza:ok_leiras_cella` | régi szöveg |
| H:939 | „A hely a szomszédos vers, a Róm 8:21 folytatása” | A Róm 8:20 a 8:21 előtt áll, ezért nem lehet a 8:21 folytatása. | `proza:indoklas_kh` | régi szöveg |
| H:954 | „A motívumot 10 héber szó és 5 görög szó hordozza” | A felsorolt szavak között ott a רַע, az אָלָה és az אָבַל, holott a 3. szakasz szerint „nem a motívum lexémája”, ill. nem a lánc szava. | `s4.bevezeto` | régi szöveg |
| H:964, 965, 967, 968, 969, 970, 972, 975, 976 | „אָבַל (ával)” … „κατάρα (katara)” (az áttekintő tábla 9 sora) | A tábla helyszáma eltér a 4.2-es szócikk félkövér motívumhelyeinek számától (pl. ával 2 ↔ 3; adámá 10 ↔ 17; árar 4 ↔ 6; ra 1 ↔ 5), magyarázat nélkül. | `idezet:B10`, ill. kulcs nélkül | régi szöveg |
| H:1094 | „a Septuaginta főként כְּלָלָה megfelelője” | Rossz a héber szó: a helyes alak a קְלָלָה, ahogy a lap 1218. sora is írja. | `idezet:B14` | régi szöveg |
| H:1200 | „zálogba venni” | A διαφθείρω héber megfelelőjeként a חָבַל homonim rossz jelentése áll („zálogba venni”), a 756. sor „megromlik”-ot ad. | `idezet:B15` | régi szöveg |
| H:1216 | „felmenni: emelkedni” | A κατάρα megfelelőjeként az עָלָה (H5927, „felmenni”) áll az אָלָה (H0423, „átok”) helyett. | `idezet:B15` | régi szöveg |
| H:1335 | „kapuk 1Sám 3:26” | Rossz könyvhivatkozás: a szótár az Ézs 3:26-ra utal; a lap maga is jelzi, hogy Károlinál ilyen vers nincs. | `idezet:B18` | régi szöveg |
| H:1480 | „1Sám 26:29” | Rossz versszám: a hely az 1Sám 26:19, ahogy a lap 734. sora is írja. | `idezet:B18` | régi szöveg |
| H:1804 | „Ézs 36:10 (a versben kétszer) = 18:25” | A „18:25” a 2Kir 18:25, a lap Ézsaiáshoz köti („nincs ilyen vers”). | `idezet:B18` | régi szöveg |
| H:1804 | „a zsoltárfeliratokban: Péld 57:1” | A zsoltárfeliratok a Zsolt 57–59; a lap „Péld”-et ír. | `idezet:B18` | régi szöveg |
| H:1835 | „igazságos, igazság, igazságtalan, igazságtalanság, megigazít, megigazulás” | A חָמָס mellett a „megigazít, megigazulás” domén-címke félrevezető jelentést sugall. | `idezet:B14` | régi szöveg |
| H:1843 | „kívánság, kéjes, szenvedély, vágy” | A שָׁחַת mellett a domén-címke félrevezető jelentést sugall. | `idezet:B14` | régi szöveg |
| H:2374 | „A motívum 49 helye közül 25 helyhez” | A helyek száma itt 49, a 4.10-ben és az 5. szakaszban 48; az eltérésnek nincs magyarázata. | `s6.olvasoi` | régi szöveg |
| H:3077 | „Ezékielnél az erőszak és a megtelés szava három tárggyal áll” | A 7. szakasz Ezékieltől négy helyet kapcsol ide (az Ez 28:16-ot is). | `proza:ertelmezes` | régi szöveg |
| I:808 | „A szótár idézi, de a jelentéspont nem azonosítható: 1Móz 4:26, 1Kir 18:24.” | A lap 831. sora szerint a BDB az 1Móz 4:26-ot a 3. pontban idézi (motívumhelyként kiemelve). Ellenőriztem: igaz. | `s4.p2.helyein.pont_nelkul` | **új szöveg** |
| I:831 | „26:35” | Motívumhelyként kiemelt „26:35”, holott a 2. szakasz lábjegyzete szerint sajtóhiba (1Móz 26:25). | `idezet:B18` | régi szöveg |
| I:1050 | „és a motívum 2 helyét nem találja meg” | A 4.10 szerint a „név” a 2Móz 33:19-ben és a 34:5-ben is áll, a „név” szóra kereső megtalálja őket. | `s4.p14.kov.rejtettel` | régi szöveg |
| I:1071 | „ugyanazt a határt rajzolja meg, amelyet a motívum a név után álló szóval húz meg” | A motívum a Baál nevével álló 1Kir 18:25–26-ot kivételként benne tartja, a két határ nem ugyanaz. | `proza:miert_fontos` | régi szöveg |
| I:1450 | „A motívumhoz az a hely tartozik, ahol a név után az Úr neve áll.” | A lap másutt kimondja a kivételt (1Kir 18:25–26); itt kivétel nélküli szabály. | `proza:ertelmezes` | régi szöveg |
| I:1454 | „a többi erős kapcsolat a Genezis helyeit és az 1Móz 4:26-ot köti a későbbi helyekhez” | A 2Móz 33:19 → 34:5 is biztos kapcsolat, nem genezisbeli. | `proza:ertelmezes` | régi szöveg |
| I:1186 | „A Treasury of Scripture Knowledge utalása innen: a Zak 13:9, ide: a Róm 10:12.” | A 6. szakasz szerint a TSK a Róm 10:12-re az ApCsel 2:21-ről utal (29 szavazat). | `s6.miert.tsk.cel` | régi szöveg |
| I:1423 | „a Vulgata egyiknél sem használja mindkét szövetségben ugyanazt a latin szócsaládot” | A táblázat szerint a Vulgata az invoc- szócsaládot mindkét szövetségben használja. | `s9.usz.bevezeto.szopar.nulla` | **új szöveg** |
| T:150 | „Jel 11:7</a>: bezárt mélység.” | A Luk 8:31, Jel 9:11, 11:7, 17:8 funkciója „bezárt mélység”, a Kivonat (19. sor) szerint ezeken a helyeken „nem a bezárásról van szó”. | `d14.hely` | régi szöveg |
| T:853 | „A szavak jelentése a motívum minden helyén egyértelmű.” | Ugyanez a pont (857. sor): „33 helyen egy jelentés, 2 helyhez a szótár nem rendel jelentést”. Ellenőriztem: igaz. Az F285 9.5-ös „minden helyén” mondata (`Fok.MIND`). | `s4.p9.kov.mind` | **új szöveg** |
| T:1152 | „A „mélység színe” kifejezés mindkét helyen áll” | Az előtte említett két hely a Péld 8:24 és 8:27, a 8:24-ben nincs „mélység színe”. | `proza:ertelmezes` | régi szöveg |

A tábla 28 sora 36 helyet ad (a H:964–976 kilenc hely egy sorban). Az olvasói ítéletet a T:853 és az I:808 helyen a lapon igazoltam. A H:2219 („a 2543 találat 98%-a nem a motívumhoz tartozik”) **elvetve**: a 2066 a hamis párhuzam száma (a magyar szó áll, az eredeti nem), nem a nem-motívum találatoké. A 98% a 2543-hoz mérve összefér a motívum 49 helyével. A többi 33 S1 az olvasó ítélete, ellenőrzés nélkül.

**A Z19 óta a lapra került új helyek (11):**
- S1: T:853, I:808, I:1423;
- S2: H:1400, 1748, 1804 (`idezet:B18`, a BDB-idézet új tagolása); H:1944 („SECE”); H:3172 (Kolofon, dátum); I:535, I:831 (BDB/Thayer); I:1427 (csonka Vulgata-mondat, a K19/K21 mintaívből).

## 6. ⛔ Kérdés az integrátornak (F241-K35, `var`)

**F241-K35 (2026-12-09, az F286 záró olvasója):** A friss olvasás 144 új látható helyet talált (T/H/I 19/80/45; 36 S1, ebből 3 a Z19 óta került a lapra: T:853, I:808, I:1423). A látható szám így 73 helyett 194. Két döntés kell:
1. **Felvehetők-e az F286 új helyei a mérce helylistájába?** Most az F267 listája a mérce bemenete. Az F286 listája (vagy a kettő egyesítése) lenne az új bemenet. Ez a `lapgen_helyszam.py` bemenetét bővíti, a kódját nem; a K32 mintájú 24 vakfoltot viszont csak `FELTETELEK`-sor vagy új idézet tünteti el. Ajánlásom: egyesítés, a 24 javult helyre a mostani jelentés döntésével, külön kis PR-ban.
2. **Melyik vonal javítsa a 36 új S1 helyet?** A három „új szöveg” S1 (T:853 az F285 9.5-ös mondata; I:808 a 4.2 „helyein” sora; I:1423 a Vulgata bevezető mondata) generátoros visszaesés. A többi S1 adat-eredetű (BDB/Thayer-idézet, 13) vagy próza (8), illetve sablon (12).

A DT1126 szerint egyik lap sem kiadható: a listájukon élő hely van.

## 7. A menet és a technikai döntések (DT920)

- **Modell:** a session tényleges modellje `claude-opus-5-5`, a kért opus; egyezik. Mind a 8 olvasó alágens opus (az ügynökhívás `model: opus`).
- **Alap:** az F285 merge-e (#1156, c8237d4e); a háttérfigyelő 19:43-kor indult, a merge 19:45 körül jött meg. Az F283 (#1135) és az F284 (#1151) bent (`git merge-base --is-ancestor`).
- **A lapok:** `python eszkozok/gepsor.py futtat --kizarolagos -- python eszkozok/lapgen_helyszam.py --general --lapok ~/.pardes/f286/main --hely-tsv …`, a gépsorban (üres sor, 133 mp, kilépés 0), a VPS Python 3.11-es környezetében. A gyors próbát és a teljes kaput nem futtattam: a diff nem érinti a lapot.
- **„Maradjon egy olvasó”:** egy olvasó menete. A Z19 módszerével a lapokat címsor-határon 8 részre bontottam (≤ ~111 ezer karakter; a HAMART 2. része üres sornál vált, mert a 3. szakaszban nincs belső címsor), részenként egy friss alágens, azonos utasítással (a Z19 súlyossága és sorformátuma; más fájlt nem nyithatott). A bontó szkript igazolja, hogy a részek hézag és átfedés nélkül lefedik a lapokat (1332 + 3261 + 1619 sor).

  | rész | sorok | karakter |
  |---|---|---|
  | TEREMT r01 | 1–858 | 100 465 |
  | TEREMT r02 | 859–1332 | 69 314 |
  | HAMART r01 | 1–643 | 95 239 |
  | HAMART r02 | 644–1682 | 110 606 |
  | HAMART r03 | 1683–2727 | 104 886 |
  | HAMART r04 | 2728–3261 | 62 720 |
  | ISTENTISZT r01 | 1–952 | 111 483 |
  | ISTENTISZT r02 | 953–1619 | 72 776 |

- **Idézet-ellenőrzés:** az idézetnek a jelzett sorban vagy ±2 soron belül kell állnia. Normalizálásként a `lapgen_helyszam.py` `latszo`, ill. `nyers` függvénye fut. 209 sorból **2 esett ki** (H:1094 „γῆ κatάρας ἐγγύς…”, H:1925 „…καταράομαi…”: az olvasó latin betűt kevert a görögbe). 0 sor sorszáma javult.
- **Kulcs:** a `<ID>_nyom.tsv` legbelső `hely`-sora az idézet kezdőpozícióján. Ahol nincs ilyen, ott `-`.
- **Összevetés a Z19-cel:** egy olvasói sor akkor „maradt”, ha a mérce egyik élő F267-helyének idézete ugyanabban a mai sorban áll, és a két idézetben van legalább 12 karakteres közös szakasz. Egy élő helyhez legfeljebb egy olvasói sor tartozik, amíg van szabad hely. Négy véletlen egyezést kézzel bontottam (H:2140↔1267, H:2219↔2657, H:2782↔463, T:584↔589: azonos mondatrész, más baj). A H:2674-et kézzel a H:2599-hez kötöttem.
- **Nem változott:** `eszkozok/`, `lexikon/`, a helylista (`naplok/F267_olvasoi_talalatok.tsv`). Az `adat/lapgen_helyszam.tsv` számai a `--ir` kimenetei; az `ok` cellába 4 sor került, szkripttel, sor-összevetéssel.

## 8. Amit az olvasás nem látott

- Egy olvasó egy menete nem talál meg minden hibát. Erre bizonyíték, hogy a Z19 olvasóiból 133 mai új hely kimaradt; a mostani olvasásból is maradhatott ki hely.
- A 35 `kulso` ítéletet nem vetettem össze a repó adatával.
- A 33 nem ellenőrzött S1 az olvasó ítélete.
- A KIZARASOK nézetet nem olvastam: a brief és a Z19 is a TUDOMANYOS nézetet kérte.

## 9. Az új S1 helyek ellenőrzése a repó adatával (az integrátor kérésére, F241-K35 után)

`scope=a 36 új S1 hely (naplok/F286_olvasoi_talalatok.tsv, s1_itelet oszlop) | forras=élő lekérés helyenként: a mai lap sora (~/.pardes/f286/main), adat/elofordulasok.tsv, jeloltek.tsv, kapcsolatok.tsv, konkordancia/TAHOT_kivonat.tsv, Karoli_1908.tsv, BDB_teljes_unabridged.tsv, Strong_szotar.tsv, Macula héber, SECE, tW, TSK, Vulgata_Clementina; 3 friss opus alágens, azonos utasítással | ts=2026-12-09`

**Eredmény: 36 S1-ből 27 igazolt hamis, 9 nem hamis, 0 nem eldönthető a repóból.**

Forrásosztály szerint:

| osztály | igazolt hamis | nem hamis |
|---|---|---|
| adat (BDB/Thayer/SECE-idézet, `idezet:B<nn>`) | 12 | 3 |
| sablon | 6 | 3 |
| próza | 6 | 1 |
| indoklás-mező | 1 | 0 |
| ismeretlen (kulcs nélkül) | 2 | 2 |
| **összesen** | **27** | **9** |

- **Az adat-eredetű igazolt hamis helyek:** a H:1094, H:1335, H:1480 és a H:1804 két helye. A lap itt hűen adja a forrás hibás alakját (BDB-könyvfeloldás, Thayer-elírás), a javítás az adat-konverzió dolga (vö. N280).
- **A H:964–972 öt táblasora:** a 4. szakasz áttekintő táblája. Az adat `strong` mezőjében fő szóként álló sorokat számolja, a TAHOT viszont a szót több motívumhelyen igazolja. Ez a K10 számolási szabályának (a TAHOT szerint) megsértése.
- **A 9 nem hamis hely:** az olvasó tévedett. A 2. és a 4. szakasz számaiban benne maradnak, a 185-ös szám nélkülük számol.

| hely | osztály | ítélet | forrás | indok |
|---|---|---|---|---|
| H:457 | `proza` | **igazolt hamis** | adat/elofordulasok.tsv: HAMART-001 5Móz 28:18; lap 7., 664., 931. sor | Az adat felveszi az 5Móz 28:18-at (a föld szavával, 664., 931. sor), a 7. sor viszont kivétel nélkül kizárja a szövetség rendjében kimondott átkot: a lap két helye ellentmond, a hamis mondat a 7. sorban áll. |
| H:675 | `sablon` | **igazolt hamis** | lap 679–853. sor (a táblázat sorai) | A cím alatti táblázatnak 176 adatsora van (egy eset egy sor), a „182 eset” nem egyezik a látható táblázattal. |
| H:662 | `proza` | **igazolt hamis** | adat/jeloltek.tsv: HAMART-001 Luk 12:33; konkordancia/Karoli_1908.tsv: Luk 12:33 | A Luk 12:33 indoka „Moly rágása…”, a Károli-vers „sem a moly meg nem emészti”: a test enyészetéről szóló oszlopba nem illik példának. |
| H:939 | `indoklas_mezo` | **igazolt hamis** | konkordancia/Karoli_1908.tsv: Róm 8:20, Róm 8:21 | A Károliban a 8:21 folytatja a 8:20-at („Azzal a reménységgel…”), nem fordítva. |
| H:954 | `sablon` | **igazolt hamis** | adat/elofordulasok.tsv: HAMART-001 strong mező; lap 680., 692., 695. sor | A ra, az álá és az ával csak tematikus helyek strong-értéke, a 680., 692. és 695. sor szerint nem a motívum lexémái: a „hordozza” ellentmond a lapnak és az adatnak. |
| H:964 | `adat` | **igazolt hamis** | konkordancia/TAHOT_kivonat.tsv: Jer 12:4, Jer 23:10, Hós 4:3 (H0056) | A TAHOT szerint a szó három motívumhelyen áll (az 1324. sor is), a tábla 2-t ír, mert az adatban csak 2 sor fő szava a H0056. |
| H:965 | `adat` | **igazolt hamis** | konkordancia/TAHOT_kivonat.tsv: 1Móz 4:11, 5:29, 12:3, 5Móz 28:18, Ez 12:19 (H0127) | A TAHOT további motívumhelyeken is igazolja a szót (az 1363. sor 17-et sorol), a „10” csak a fő szavas sorok száma. |
| H:967 | `adat` | **igazolt hamis** | konkordancia/TAHOT_kivonat.tsv: 1Móz 3:17, 5:29 (H0779) | A TAHOT szerint a szó az 1Móz 3:17-ben és az 5:29-ben is áll: 6 hely (1469. sor), nem 4. |
| H:968 | `ismeretlen` | **igazolt hamis** | konkordancia/TAHOT_kivonat.tsv: Hós 10:8 H2403; adat/elofordulasok.tsv: HAMART-001 Hós 10:8 | A TAHOT szerint a chattát a Hós 10:8-ban is áll, 2 helyen, nem 1-en; az 1 abból jön, hogy az adat strong mezőjében a Hós 10:8-nál H6975 áll. |
| H:969 | `adat` | **igazolt hamis** | konkordancia/TAHOT_kivonat.tsv: 1Móz 6:11 (H2555) | A TAHOT szerint a szó az 1Móz 6:11-ben is áll (fő szava H7843): 13 hely (1587. sor), nem 12. |
| H:970 | `ismeretlen` | **igazolt hamis** | konkordancia/TAHOT_kivonat.tsv: 1Móz 3:17 H6093; adat/elofordulasok.tsv: HAMART-001 1Móz 3:16 | A TAHOT szerint az iccávón az 1Móz 3:17-ben is áll, az adat is „mindháromszor ebben a láncban (1Móz 3:16, 3:17, 5:29)”: 3 hely, nem 2. |
| H:972 | `adat` | **igazolt hamis** | konkordancia/TAHOT_kivonat.tsv: 1Móz 8:21, Jer 6:7, 12:4, 23:10 (H7451) | A TAHOT szerint a szó további négy motívumhelyen áll, a tábla „1” értéke hamis. |
| H:975 | `ismeretlen` | **nem hamis** | adat/elofordulasok.tsv: HAMART-001 Gal 3:13-14 | Az adatban a Gal 3:13-14 egyetlen hely; az 1060. sor ugyanennek két versét sorolja, az 1 hely helyes. |
| H:976 | `ismeretlen` | **nem hamis** | adat/elofordulasok.tsv: HAMART-001 Zsid 6:7-8 | Az adatban a Zsid 6:7-8 egyetlen hely; az 1085. sor ugyanennek két versét sorolja, az 1 hely helyes. |
| H:1094 | `adat` | **igazolt hamis** | konkordancia/Strong_szotar.tsv: H7045; Macula héber: G2671 megfeleltetés | A Thayer-forrás כְּלָלָה-t ír, ilyen lemma nincs; a Macula a κατάρα-t 23-szor a H7045 קְלָלָה-hoz illeszti: elírás (adat-eredetű). |
| H:1200 | `adat` | **igazolt hamis** | konkordancia/BDB_teljes_unabridged.tsv: H2254 „II. חָבַל act corruptly”; Macula: Mik 2:10, Préd 5:5 | A διαφθείρω-hoz illesztett előfordulás a II. חָבַל („romlottan cselekszik”), a „zálogba venni” a rossz homonim jelentése. |
| H:1216 | `adat` | **igazolt hamis** | konkordancia/SECE_G_teljes.tsv: G2671; Macula: G2671 megfeleltetés | A Macula a κατάρα-t a H0423 אָלָה-hoz illeszti, a H5927-hez egyszer sem: a lap a SECE עָלָה alakját rossz Strong-számhoz kötötte. |
| H:1335 | `adat` | **igazolt hamis** | konkordancia/Karoli_1908.tsv: Ézs 3:27; konkordancia/TAHOT_kivonat.tsv: Ézs 3:27 H0056 | Az 1Sám 3 a 21. versnél véget ér; a kapuk gyásza az Ézs 3:26 (Károli 3:27): a BDB-forrás „1 Samuel” könyvfeloldása hibás (adat-eredetű). |
| H:1480 | `adat` | **igazolt hamis** | konkordancia/TAHOT_kivonat.tsv: 1Sám 26:19 H0779 | Az 1Sám 26:29 nincs, az אָרַר az 1Sám 26:19-ben áll (a lap 734. sora is): adat-eredetű elírás. |
| H:1804 | `adat` | **igazolt hamis** | konkordancia/TAHOT_kivonat.tsv: 2Kir 18:25 H7843; BDB: H7843 | A BDB „Isa 36:10 … = 18:25” helye a 2Kir 18:25, a lap Ézsaiáshoz köti („nincs ilyen vers”). |
| H:1804 | `adat` | **igazolt hamis** | konkordancia/TAHOT_kivonat.tsv: Zsolt 57:1 H0516 | A Példabeszédeknek nincs 57. fejezete; az altashét-felirat a Zsolt 57:1: a BDB-forrás „Prov” feloldása hibás. |
| H:1835 | `adat` | **nem hamis** | konkordancia/tW_szocikkek.tsv: kt/justice (H2555) | A címke a tW szócikk címe, amely a H2555-öt felsorolja; a 4.3 a címkéket szócikkcímként adja, nem jelentésként. |
| H:1843 | `adat` | **nem hamis** | konkordancia/tW_szocikkek.tsv: other/lust (H7843) | A tW „lust, passion, desire” szócikke felsorolja a H7843-at; szócikkcím, nem jelentés. |
| H:2374 | `sablon` | **nem hamis** | adat/elofordulasok.tsv: HAMART-001 (49 sor) | Az adatban 49 hely van, a 2309. sor 48-a ószövetségi vers, nem hely: nincs ellentmondás. |
| H:3077 | `proza` | **igazolt hamis** | adat/elofordulasok.tsv: HAMART-001 Ez 7:23, 8:17, 12:19, 28:16 | Az adatban Ezékieltől négy hely tartozik a motívumhoz, az Ez 28:16 negyedik tárggyal: a „három tárggyal” hamis. |
| I:808 | `sablon` | **igazolt hamis** | konkordancia/BDB_teljes_unabridged.tsv: H8034 (lap 831. és 835. sor) | A BDB H8034-szócikke az 1Móz 4:26-ot a 3. pontban, az 1Kir 18:24-et a 4. pontban idézi (a lap 831. és 835. sora is), így a jelentéspont azonosítható. |
| I:831 | `adat` | **nem hamis** | konkordancia/BDB_teljes_unabridged.tsv: H8034 („26:35”); lap 210. sor | A BDB szövegében „26:35” áll, a lap betű szerint idézi, és a jelölés címe (1Móz 26:25) meg a 210. sori lábjegyzet kimondja, hogy sajtóhiba. |
| I:1050 | `sablon` | **igazolt hamis** | konkordancia/Karoli_1908.tsv: 2Móz 33:19, 2Móz 34:5; ISTENTISZT-001_nyom.tsv: s4.p14.rejtett.sor | A 2 „meg nem talált” hely a 2Móz 33:19 és a 34:5, a Károliban ott „az Úr nevét”, ill. „nevén kiáltá” áll, a „név” szóra keresés mindkettőt megtalálja. |
| I:1071 | `proza` | **igazolt hamis** | adat/elofordulasok.tsv: ISTENTISZT-001 1Kir 18:24–26; lap 835. sor | Az 1Kir 18:25–26 a Baál nevével is előfordulás, a BDB 4. pontja az Úr nevét hívó 1Kir 18:24-et is a hamis istenekhez sorolja: a két határ nem ugyanaz. |
| I:1450 | `proza` | **igazolt hamis** | adat/elofordulasok.tsv: ISTENTISZT-001 1Kir 18:25, 18:26 | Az adat a motívumban tartja az 1Kir 18:25–26-ot, ahol a név után nem az Úr neve áll (a lap 1482. sora: „kimondott kivétel”), a mondat kivétel nélküli szabályként hamis. |
| I:1454 | `proza` | **igazolt hamis** | adat/kapcsolatok.tsv: ISTENTISZT-001 2Móz 33:19 → 2Móz 34:5 | A magas bizonyosságú kapcsolatok között a 2Móz 33:19 → 34:5 nem genezisbeli, és több genezisbeli kapcsolat a Genezisen belül marad. |
| I:1186 | `sablon` | **nem hamis** | konkordancia/TSK_kereszthivatkozasok.tsv: Zak 13:9 → Róm 10:12; adat/jeloltek.tsv: ISTENTISZT-001 Róm 10:12 | A TSK-ban a Zak 13:9 → Róm 10:12 (18) és az ApCsel 2:21 → Róm 10:12 (29) is áll, a jelölt sor forrásai közt mindkettő; a mondat igaz, az egyiket nevezi meg. |
| I:1423 | `sablon` | **igazolt hamis** | konkordancia/Vulgata_Clementina.tsv: 1Móz 4:26, 1Móz 12:8, Jóel 2:32, ApCsel 2:21; lap 1426. sor | A Vulgata mindkét szövetségben az invoc- szócsaládot használja (ApCsel 2:21, Jóel 2:32 „invocaverit”, 1Móz 4:26 „invocare”), a lap táblázata szerint is 4/4 és 12/13. |
| T:150 | `sablon` | **nem hamis** | adat/elofordulasok.tsv: TEREMT-001 Luk 8:31, Jel 9:11, 11:7, 17:8 (funkcio) | Az adat funkció-mezője mind a négy helyen „bezárt mélység”; a 19. sor a verscselekményről szól, a hely kategóriáját nem cáfolja. |
| T:853 | `sablon` | **igazolt hamis** | adat/elofordulasok.tsv: TEREMT-001 Jób 38:16, Jób 38:30, Zsolt 42:8 (jelentes_szam) | A három hely jelentes_szam mezője üres (a lap 857. sora: 2 helyhez nincs jelentés), a Zsolt 135:6 bizonytalan (774. sor): nem minden helyen egyértelmű. |
| T:1152 | `proza` | **nem hamis** | konkordancia/Karoli_1908.tsv: 1Móz 1:2, Péld 8:27 | A kifejezés az 1Móz 1:2-ben és a Péld 8:27-ben áll; a megjelölés kétértelmű (a Péld 8:24-ben nincs), de nem hamis. |

## Zárás

- **Elkészült:** `naplok/F286_olvasoi_talalatok.tsv` (207 sor), `adat/lapgen_helyszam.tsv` (a mai lapon: 16/45/12, a K27-döntésekkel az `ok` cellákban), ez a jelentés.
- **Számok:**
  - látható hibahely T/H/I: 16/45/12 → 24/115/55 (73 → 194);
  - új: 144 (36 S1);
  - a mérce vakfoltja: 24 javult hely;
  - K27: 4/4 eltűnt (a H:2599 él);
  - K32: 9/10 javult, a H:3260 él.
- **Kapuk:** `lapgen_helyszam.py --kapu` a mai lapon: rendben. A `push_elott.py --gyors` eredménye a PR-ban.
- **S1-ellenőrzés (9.):** 36-ból 27 igazolt hamis, 9 nem hamis.
- **F241-K35:** (2a) T:853, I:808, I:1423 → F291 (az integrátor); (1) és (2b) a szerkesztőre vár; a mérce nem bővül.
- **PR:** a merge az integrátoré.
