# A kizárási indoklások
*Gépi kivonat a repóból; a számok az eredeti fájl sorszámai. Hivatkozz így: eredeti fájl:sor.*

## Elutasított sorok az adat/jeloltek.tsv-ben (main e500e14ca)
HAMART-001: 358 sor, 174 különböző indoklás
ISTENTISZT-001: 119 sor, 47 különböző indoklás
TEREMT-002: 63 sor, 29 különböző indoklás
ALVIL-001: 62 sor, 59 különböző indoklás
TEREMT-001: 40 sor, 36 különböző indoklás
ANTROP-001: 22 sor, 22 különböző indoklás
KIRALY-001: 13 sor, 5 különböző indoklás
HODIT-001: 4 sor, 4 különböző indoklás
MENNY-001: 1 sor, 1 különböző indoklás

## A 2026-12-29-én javított 11 indoklás: vers | régi | új (PR 1551, még nincs a main-en)
tetel	mai	uj
HAMART-001 Jer 7:23	Engedetlenség/számonkérés általános témája; nincs kapocs a föld-átok szerkezethez	Az engedelmesség parancsa általános témaként; nincs kapocs a föld-átok szerkezethez
HAMART-001 Róm 14:2	A „mezőnek fűve” táplálék-motívuma; nem a tövis-átok	A zöldség mint táplálék; nem a tövis-átok
HAMART-001 Zsolt 104:15	A „mezőnek fűve” táplálék-motívuma; nem a tövis-átok	A bor, az olaj és a kenyér mint táplálék; nem a tövis-átok
HAMART-001 Jób 33:27	Az „Isten látja/letekint” toposza, ill. a „minden test” kifejezés — nem a sáchat szerkezethez	A vers elején a KJV Isten letekintését olvassa („He looketh upon men”), a Károli az ember énekét; egyik olvasat sem tartozik a sáchat szerkezetéhez
HAMART-001 1Pét 3:19	Noé alakja és az özönvíz-narratíva újszövetségi felidézése; a motívum (az átok/romlás terjedése) nem tárgyuk	Noét és az özönvizet a következő vers (1Pét 3:20) idézi fel; a motívum (az átok és a romlás terjedése) nem tárgya
HAMART-001 Józs 6:26	Az אָרַר (árar) itt rituális, jogi vagy indulati átok-kimondás (áldás-átok formula pátriárkai áldásban, keserű víz próbája, Bálám, eskü, önátok, prófétai feddés) — nincs meg a következmény-terjedés szerkezete: nem egy elkövetett tett hatása száll át egy harmadik közegre. Az אָרַר (árar) önmagában nem a motívum, csak egyik eszköze: a motívumot az אָרַר (árar) és az אֲדָמָה (adámá) együttállása és a fokozás sora hordozza	Jogi átok: aki Jérikhót megépíti, a fiai életével fizet érte. A következmény az építő házát éri, nem a földet, és a hely nem idézi az 1Móz 3–9 láncát
HAMART-001 Dán 8:24	Fizikai pusztítás (épületek, országok, szőlő), nem erkölcsi megromlás	Fizikai pusztítás (épületek, országok, népek, szőlő), nem erkölcsi megromlás
HAMART-001 2Pét 1:4	A „romlandóság” antropológiai/eszkatológiai használatban (feltámadás-test, testi vetés); kizárólag a Róm 8:21 köti a teremtett világ állapotához	A romlottság itt erkölcsi: a kívánságban van; a teremtett világ állapotához csak a Róm 8:21 köti a szót
HAMART-001 2Pét 2:19	A „romlandóság” antropológiai/eszkatológiai használatban (feltámadás-test, testi vetés); kizárólag a Róm 8:21 köti a teremtett világ állapotához	A romlottság itt erkölcsi rabság („a romlottság szolgái”); a teremtett világ állapotához csak a Róm 8:21 köti a szót
HAMART-001 Kol 2:22	A „romlandóság” antropológiai/eszkatológiai használatban (feltámadás-test, testi vetés); kizárólag a Róm 8:21 köti a teremtett világ állapotához	A romlás itt a dolgok elhasználódása („elfogyasztásra vannak rendelve”); a teremtett világ állapotához csak a Róm 8:21 köti a szót
ISTENTISZT-001 1Krón 13:6	Szenvedő (passzív) szerkezet: a נִקְרָא … עַל (nikrá … al) azt mondja, hogy az Úr neve egy házon, a ládán vagy a népen áll, vagyis az övé. Ez hovatartozás, nem a név segítségül hívása; a negatív kritérium kizárja.	Szenvedő (passzív) szerkezet: a נִקְרָא (nikrá), itt az עַל (al) elöljáró nélkül, azt mondja, hogy a láda az Úr nevéről neveztetik, vagyis az övé. Ez hovatartozás, nem a név segítségül hívása; a negatív kritérium kizárja.


## A csoportmagyarázatok és címkék ugyanabban a PR-ban
--- a/adat/elutasitasi_okok.tsv
+++ b/adat/elutasitasi_okok.tsv
+91	HAMART-001	nem lexikai rokona|tematikus párhuzam|kizárólag tematikus	csak tematikus párhuzam, a lánc szava nélkül	a kapcsolat tartalmi, a lánc szava nem áll a versben	scope=manual | forras=F241-KI18: a közös tematikus-párhuzam ok saját címkéje és magyarázata a HAMART-001-en (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | ts=2026-12-29
-101	HAMART-001	\(árar\) itt rituális	átok-kimondás, a következmény továbbterjedése nélkül	rituális, jogi vagy indulati átok; a hely nem mondja, hogy egy tett következménye továbbterjed	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04
+101	HAMART-001	\(árar\) itt rituális|^jogi átok:	átok-kimondás, a következmény földre terjedése nélkül	rituális, jogi vagy indulati átok; a hely nem mondja, hogy egy tett következménye a földre továbbterjed	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04 || F241-KI18: a címke és a magyarázat, a minta bővítése (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | forras=manual | ts=2026-12-29
-105	HAMART-001	engedetlenség/számonkérés	általános engedetlenség-téma, a föld-átok szerkezete nélkül	általában szól az engedetlenségről, a föld átkának szerkezete nélkül	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04
-106	HAMART-001	Isten látja/letekint	más szókapcsolat (Isten letekint, minden test), nem a romlás szerkezete	más szókapcsolat (Isten letekint, minden test), nem a romlás láncához tartozik	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04
+105	HAMART-001	engedetlenség/számonkérés|^az engedelmesség parancsa	az engedelmesség vagy az engedetlenség általános témája, a föld-átok szerkezete nélkül	általában szól az engedelmességről vagy az engedetlenségről, a föld átkának szerkezete nélkül	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04 || F241-KI18: a címke és a magyarázat, a minta bővítése (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | forras=manual | ts=2026-12-29
+106	HAMART-001	Isten látja/letekint|isten letekintését olvassa	más szókapcsolat (Isten letekint, minden test), nem a romlás szerkezete	más szókapcsolat (Isten letekint, minden test), nem a romlás láncához tartozik	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04 || F241-KI18: a minta bővítése (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | forras=manual | ts=2026-12-29
-108	HAMART-001	fizikai pusztítás	fizikai pusztítás, nem erkölcsi megromlás	épület, ország vagy termés fizikai pusztulása, nem erkölcsi megromlás	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04
-109	HAMART-001	romlandóság|moly rágása	romlás más értelemben, nem a genezisi szerkezet	a test enyészete vagy más romlás (moly rágása, az elme megromlása), nem a föld romlása	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04
+108	HAMART-001	fizikai pusztítás	fizikai pusztítás, nem erkölcsi megromlás	épület, ország, nép vagy termés fizikai pusztulása, nem erkölcsi megromlás	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04 || F241-KI18: a magyarázat (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | forras=manual | ts=2026-12-29
+109	HAMART-001	romlandóság|moly rágása|^a rom(?:lottság|lás) itt 	romlás más értelemben, nem a genezisi szerkezet	a test enyészete vagy más romlás (moly rágása, az elme megromlása), nem a föld romlása	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04 || F241-KI18: a minta bővítése (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | forras=manual | ts=2026-12-29
-113	HAMART-001	emberi átkozódás|emberi beszéd	emberi átkozódás, nem a genezisi lánc folytatása	ember átkoz embert vagy tárgyat; nem a Genezis átkának folytatása	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04
-114	HAMART-001	mezőnek fűve	a mező füve mint táplálék, nem a tövis-átok	a mező füve mint táplálék, nem az átkozott föld tövise	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04
-115	HAMART-001	noé alakja|özönvíz ítélete	az özönvíz-elbeszélés felidézése, az átok terjedése nélkül	Noé vagy az özönvíz felidézése, az átok terjedése nélkül	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával); DT1370: a minta igazítása | ts=2026-11-04
-116	HAMART-001	bujdosás/száműzetés	száműzetés-büntetés, a föld kulcsszava nélkül	a bujdosás büntetés, de a föld szava nem áll a versben	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04
+113	HAMART-001	emberi átkozódás|emberi beszéd	átkozódás vagy átok-szó más értelemben, nem a genezisi lánc folytatása	ember átkoz embert vagy tárgyat, vagy az átok szava ítéletben, jellemzésként áll; nem a Genezis átkának folytatása	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04 || F241-KI18: a címke és a magyarázat (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | forras=manual | ts=2026-12-29
+114	HAMART-001	mezőnek fűve|mint táplálék; nem a tövis-átok	növény vagy más étel mint táplálék, nem a tövis-átok	növény vagy más étel mint táplálék, nem az átkozott föld tövise	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04 || F241-KI18: a címke és a magyarázat, a minta bővítése (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | forras=manual | ts=2026-12-29
+115	HAMART-001	noé alakja|özönvíz ítélete|^noét és az özönvizet	az özönvíz-elbeszélés felidézése, az átok terjedése nélkül	Noé vagy az özönvíz felidézése a versben vagy ugyanabban a szakaszban, az átok terjedése nélkül	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával); DT1370: a minta igazítása | ts=2026-11-04 || F241-KI18: a magyarázat, a minta bővítése (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | forras=manual | ts=2026-12-29 || F241-KI18: a magyarázat pontosítása, a 2Pét 3:10 és 3:12 özönvize a 3:6-ban áll (a szerkesztő, 2026-12-29: „Igen, javí
+116	HAMART-001	bujdosás/száműzetés	száműzetés-büntetés, a föld kulcsszava nélkül	a bujdosás büntetés a versben vagy a következő versben, de a föld szava nem áll a versben	scope=manual | forras=F123.EGYEB, az indoklások mért mintáiból (a felhasználó, 2026-11-04: „ne legyen olyan indok, hogy egyéb”, „sehol”; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-04 || F241-KI18: a magyarázat (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | forras=manual | ts=2026-12-29
-124	HAMART-001	szövetségi rend	a föld elvesztése vagy terméketlensége a szövetségi rendben, nem a lánc	a föld elvesztése vagy terméketlensége a szövetség rendjében, a Genezisre való visszautalás nélkül	scope=manual | forras=F123 HAMART-001 új cikk, U2 (DT683; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-05
+124	HAMART-001	szövetségi rend	a föld elvesztése, terméketlensége vagy termésének megóvása a szövetségi rendben, nem a lánc	a föld elvesztése, terméketlensége vagy termésének megóvása a szövetség rendjében, a Genezisre való visszautalás nélkül	scope=manual | forras=F123 HAMART-001 új cikk, U2 (DT683; az orkesztrátor döntése a felhasználó felhatalmazásával) | ts=2026-11-05 || F241-KI18: a címke és a magyarázat (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | forras=manual | ts=2026-12-29
-126	HAMART-001	szövetségi átok-formula|a szövetség rendjében, a föld szava nélkül	szövetségi átok-formula, az átok mellett a föld szava nélkül	a szövetség átkait mondja ki az átok igéjével, de a föld (adámá) szava nélkül; a negatív kritérium szerint a szövetségi átok csak akkor tartozik ide, ha a versben az átok igéje és a föld szava együtt áll, mint az 1Móz 3:17-ben	scope=manual | forras=F123 HAMART-001 határkör (naplok/HATAR_HAMART-001.md K7, DT685) | ts=2026-11-08 || F241-K37 (C): a címke és a megjegyzés alakja (DT1208; a szerkesztő, 2026-12-14: „Igen, (C) mehet”) | forras=manual | ts=2026-12-14
+126	HAMART-001	szövetségi átok-formula|a szövetség rendjében, a föld szava nélkül	szövetségi átok-formula, az átok mellett a föld szava nélkül	a szövetség átkait mondja ki az átok szavával, de a föld (adámá) szava nélkül; a negatív kritérium szerint a szövetségi átok csak akkor tartozik ide, ha a versben az átok igéje és a föld szava együtt áll, mint az 1Móz 3:17-ben	scope=manual | forras=F123 HAMART-001 határkör (naplok/HATAR_HAMART-001.md K7, DT685) | ts=2026-11-08 || F241-K37 (C): a címke és a megjegyzés alakja (DT1208; a szerkesztő, 2026-12-14: „Igen, (C) mehet”) | forras=manual | ts=2026-12-14 || F241-KI18: a magyarázat (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | forras=manual | ts=
-128	HAMART-001	elnyeli a sárkány folyóvizét	csak tematikus párhuzam, lexikai kapcsolat nélkül	a kapcsolat tartalmi, a szó nem közös	scope=manual | forras=F241-KI23.26, 7. pont: a Jel 12:16 új indoka a meglévő okhoz (DT1320) | ts=2026-12-27
+128	HAMART-001	elnyeli a sárkány folyóvizét	csak tematikus párhuzam, a lánc szava nélkül	a kapcsolat tartalmi, a lánc szava nem áll a versben	scope=manual | forras=F241-KI23.26, 7. pont: a Jel 12:16 új indoka a meglévő okhoz (DT1320) | ts=2026-12-27 || F241-KI18: a címke és a magyarázat (a szerkesztő, 2026-12-29: „Igen, mehetnek”) | forras=manual | ts=2026-12-29


## Az átnézés szabálya, amellyel a 20 hiba kiderült (412 egyedi tétel; két független olvasás, eltérésnél harmadik)
## Mit ellenőrzünk
A HAMART-001 és az ISTENTISZT-001 elutasított sorainak (358 és 119; `adat/jeloltek.tsv`) olvasónak látszó indoklását: IGAZ-E, amit a mondat a versről állít. A motívum határa, a kizárás és a kutatói besorolás NEM kérdés; javaslat sem születik rá.

**Hiba (HAMIS):** a mondat tényállítása ellentmond a vers szövegének vagy az adatnak: rossz héber/görög szó vagy annak rossz jelentése; „a szó nem áll a versben”, pedig áll (vagy fordítva); rossz alany, igetörzs, beszélő, helyzet; rossz vers; a csoportcím ténye erre a versre nem igaz.
**Nem hiba:** vitatható értelmezés; stílus; tömör vagy általános, de igaz mondat; hiányzó részlet. A csoportos mondat egy versre akkor hamis, ha arra a versre a ténye nem igaz, nem akkor, ha a zárójeles példái közül csak egy illik rá.
**NEM ELDÖNTHETŐ:** a csomagban nincs hozzá tanú. Emlékezetből tilos pótolni.

## Ítélet
Tételenként: IGAZ / HAMIS / NEM ELDÖNTHETŐ; HAMIS-nál a hamis szövegrész szó szerint, a bizonyíték (a vers szava, Strong-szám, alak) és a javasolt igaz mondat a mai mondat legkisebb változtatásával.
Két független olvasás (A és B) ugyanarra a csomagra, egymás eredménye nélkül. Hibának csak az számít, amit mindkettő HAMIS-nak talál; az eltérő tétel harmadik, célzott ítéletet kap a teljes forrásból.


### naplok/F241_IRANYITAS.md:692-699
692: ### D73 — a KI22.18 a Károli-háló soraira szűkül, a funkciójuk szerint (a szerkesztő, 2026-12-23)
693: - **Döntés** (szó szerint; a 631 sor újraolvasására: „ez olyan mintha újra irnánk a kutatást, nem tartom jónak”; „Akkor ez csak a károli layer kiegészitése volt”; „De vegyük fel a feladatba ennek e tisztázását, de a funkciója szerint”; a célról: „negativ/pozitiv -keresdd vissza pontosabban a célt”).
694: - **Tartalom:** a korábbi kutatói döntések, elutasítások és a határ nem nyílnak újra. A visszakeresett cél (DT548, a `sablonok/` 9. fájljának öt szabálya közül a 2., DT564, DT683):
695:   - **pozitív:** kimaradt-e hely a motívumból (a Károli-háló olyan verset is elér, amelyet a héber vagy görög szókeresés nem láthat; pl. a Jel 22:3 a DT683 (D) szerint így lett tematikus hely);
696:   - **negatív:** a határ megrajzolása: ugyanaz a magyar szó áll, de más lexéma van mögötte, ezért a vers kint marad. A másik lexéma megnevezése a funkció része, ezért pontosnak kell lennie.
697: - **A KI22.18 terméke:** sorlista a két céllal; a megnevezett lexéma ellenőrzése csak a Károli-háló soraiban; javasolt helyes lexéma, bizonytalannál lexéma nélküli mondat; mondatminta a szerkesztő jóváhagyására, a beírás a KI16.7-é.
698: - **Érinti:** KI22.18, KI16.7. A K-INDOK négy ismert sora (`adat/jeloltek.tsv` 660, 661, 693, 927) változatlanul a KI16.7 dolga. (Módosítja: D77.)
699: 

### adat/SEMA.md:334-384
334: ### 2.4 `jeloltek.tsv` — a kereszthivatkozás-napló gépi alakja
335: 
336: Kulcs: `id` + `igehely` + `jelolt_tipus` + `cel_id` (DT277 (i), #127; előtte `id` + `igehely`); a `kapcsolat` jelöltnél `cel_id` helyett `cel_igehely` (F212, C6: egy forrás-helyről több cél).
337: **Ez a tábla a rendszer legfontosabb szerkezeti javítása.**
338: 
339: A tábla két jelöltfajtát hordoz, és ez az egyetlen kapu mindkettőhöz (2. szabály):
340: **előfordulás-jelölt** (`jelolt_tipus=elofordulas`: a motívum lehetséges előfordulása) és
341: **motívumközi jelölt** (`jelolt_tipus=motivumkozi`: az `id` motívum `igehely`-e és a `cel_id`
342: motívum `cel_igehely`-e közötti lehetséges kapcsolat; a döntés után a `motivum_kapcsolatok.tsv`
343: sora lesz belőle, 2.33). **Minden előfordulás-jelöltet olvasó eszköz csak az `elofordulas`
344: sorokat olvassa** (`general.elofordulas_jeloltek`; DT279 (1): `general.py`,
345: `lexikon_general.py`, `ellenoriz.py`, `jelolt.py`, `nem_vizsgalt.py`, `betolt.py`,
346: `karoli_ellenorzes.py`, `ellenorzes/szabalyok.py`, `sqlite_epit.py`) — a motívumközi jelölt
347: nem kizárt hely, nem a motívum vizsgált verse, és nem igazol előfordulást.
348: 
349: | Mező | Típus | Kötelező | Leírás |
350: |---|---|---|---|
351: | `id` | motívum-id | ✔ | |
352: | `igehely` | `IGEHELY` | ✔ | Motívumközi jelöltnél az `id` motívum oldali igehely. |
353: | `forras_kereses` | szabad szöveg | ✔ | Melyik lekérdezés hozta elő (`scan H7497`, `TSK 1Móz 6:4`, `Károli-KH`). |
354: | `dontes` | zárt | ✔ | `beépítve` \| `elutasítva` \| `nyitva`. |
355: | `indoklas` | szabad szöveg | ✔ | `elutasítva` esetén **kötelezően érdemi**. Egészséges jel, ha sok az *„elutasítva, mert csak a fölérendelt fogalmon keresztül tartozna ide"* tétel. **Olvasói szöveg** (F123.INDOKLAS, 2026-11-04): a döntés tartalmát mondja ki (pl. „a motívumba csak az a hely tartozik, ahol a besém után a JHVH áll”), belső jel nélkül — döntés-azonosító (DT/N/F), fájlnév, `manual`, „gerinc” nem állhat benne (az `olvasoi_kapu.BELSO` mintái; kapu: `ellenoriz.py` 29. szabály, gátló). A ` \| ` utáni rész a korábbi minősítés (`korábban (…): …`); a generátor lábjegyzetbe teszi. |
356: | `karoli_szo` | szabad szöveg | | L. 2.4.1. |
357: | `azonositas_modja` | `AZONOSITAS_MODJA` | | |
358: | `megbizhatosag` | `MEGBIZHATOSAG` | | |
359: | `datum` | `DATUM` | ✔ | |
360: | `jelolt_tipus` | zárt | ✔ | `elofordulas` \| `motivumkozi` (DT277) \| `kapcsolat` (F212, C6, N151, DT759: a motívumon belüli igehely-pár jelöltje — az `igehely` a kapcsolat forrása, a `cel_igehely` a célja, a `cel_id` üres; a `beépítve` jelölt a `kapcsolatok.tsv` sora lesz (2.3), és az `ellenoriz.py` 2/b. szabálya szerint a kapcsolat-jelöltes motívum minden kapcsolat-sora mögött beépített kapcsolat-jelölt áll; a mérés bizonyítékai és a kapcsolat típusa a `dontes_ref`-ben; előfordulást nem igazol, a nyílt mag kizárásai nem viszik; az első 103 sor: a HAMART-001, `naplok/F212_kapcsolat_atkoltoztet.py`). A #127 előtti 627 sor `elofordulas`. |
361: | `cel_id` | motívum-id | `motivumkozi`-nál ✔, egyébként üres | A kapcsolat másik motívuma; létező, a sajáttól eltérő ID. A `kapcsolat` jelöltnél üres. |
362: | `cel_igehely` | `IGEHELY`-lista (`; `-vel elválasztva) | `motivumkozi`-nál és `kapcsolat`-nál ✔, egyébként üres | A másik motívum oldali igehely(ek); nem kulcs (DT279). A `kapcsolat` jelöltnél pontosan egy igehely, a motívum saját helye, és kulcs. |
363: | `cel_alpont` | szabad szöveg (a célalpont neve) | | DT277 (C): a kapcsolat célja a másik motívum egy ↳ alpontja. Amíg az alpontnak nincs adatbeli azonosítója, a jelölt `nyitva` marad (az `ellenoriz.py` 2/b. szabálya a `beépítve` + `cel_alpont` párt elutasítja), kapcsolat-sor nem keletkezik belőle. Nem kulcs (DT279). |
364: | `dontes_ref` | szabad szöveg (elemei ` · `-tal elválasztva) | | A döntés gépi nyoma (F123.INDOKLAS, 2026-11-04): a döntés-azonosító(k) (`DT476 K2`, `N59`, `F110`), a hivatkozott fájl(ok) (`naplok/…`, `motivumok.tsv folerendelt_fogalom`), az indoklás proveniencia-sora(i) (`scope=… \| forras=… \| ts=…`), a kinyerés gerinc-eleme (`gerinc: H7121`, DT202 (d)). A nyílt adat kutatója ezen át éri el a döntés forrását (kódkönyv: `DONTESEK.md`, `NYITOTT_FELADATOK.md`); a lapon csak a lábjegyzetben jelenik meg. Üres, ha az indoklás nem hivatkozik semmire. A 2026-11-04-i szétválasztás régi → új alakja soronként: `naplok/INDOKLAS_szetvalasztas.md`. Nem kulcs. |
365: 
366: #### 2.4.1 Miért itt van a `karoli_szo`, és nem máshol
367: 
368: **Ma a napló külön megírandó fájl, tehát el lehet felejteni — 2026.09.10-én négy valódi
369: keresésnél el is felejtődött.** Ugyanaz a kimaradt lépés okozta a négy hiányzó
370: kereszthivatkozás-naplót **és** azt, hogy a nap négy teljes körű scanje egyetlen új
371: join-sort sem termelt (a Rafaim H7497 három új igehelye, a Tehóm H8415 három új verse, a
372: Hádész-scan Hós 13:14-es lelete — egyik sem került be). Egy ok, két nyom.
373: 
374: A Károli-hozzárendelés nem a *szükség*, hanem a **jelöltek tételes minősítése** mentén
375: keletkezik: aki minden találatot végigvisz, az menet közben a Károli-szöveget is megnézi,
376: mert a tartalmi ítélethez kell.
377: 
378: Ezért a `karoli_szo` **fizikailag ugyanaz a sor**, mint a minősítés. Nem lehet elfelejteni
379: azt, ami annak a sornak a mezője, ahol az igehely amúgy is szerepel.
380: 
381: *Megerősítő jel a mérésből:* a naplóval rendelkező tanulmányok sűrűbben járulnak hozzá a
382: join-táblához (Tehóm 24 sor, Segítségül hívni 8), a napló nélküliek ritkábban (Rafaim 6,
383: Hádész 4).
384: 

### adat/SEMA.md:1845-1868
1845: ### 2.43 `elutasitasi_okok.tsv` — az 1/b. blokk elutasítási okainak mintaszótára (ISTENTISZT-001 arany lap, 2026-10-29)
1846: 
1847: **Kézi** (`manual` proveniencia; jóváhagyás: DT425). Az 1/b. blokk („Kizárt és vizsgált helyek”) összesítője a `jeloltek.tsv`
1848: elutasított sorainak `indoklas` mezőjét ezekre a mintákra illeszti (kis-nagybetű nélkül, `sorrend` szerint, az első egyező
1849: dönt; `eszkozok/szerep_kizart.py`). „Egyéb” kategória nincs (F123.EGYEB, a felhasználó, 2026-11-04: „ne legyen olyan
1850: indok, hogy egyéb”, „sehol”): a be nem sorolható indoklásnál — és a `jeloles_oka` által be nem sorolható jelölési forrásnál —
1851: a generálás megáll, a kapu az `ellenoriz.py` 28. szabálya; a javítás új minta ebben a táblában. A `jeloltek.tsv` nem
1852: változik. Olvasás `split('\t')`.
1853: 
1854: | Oszlop | Jelentés |
1855: |---|---|
1856: | `sorrend` | egész; az illesztés sorrendje |
1857: | `id` | `*` (minden motívumra) vagy motívum-id (2.1) |
1858: | `minta` | Python-regex az `indoklas` `\|` előtti részére |
1859: | `cimke` | az elutasítás oka olvasói nyelven (a blokkban ez áll) |
1860: | `megjegyzes` | a minta tartalma röviden |
1861: | `proveniencia` | `scope=manual \| forras=… \| ts=…` |
1862: 
1863: Kulcs: `sorrend` + `id`. Állapot (2026-10-29): 9 `*` sor; a „jogi fellebbezés” (25) a „passzív szerkezet vagy megnevezés” (30) előtt áll, mert a jogi indoklás a negatív kritérium „passzív/megnevezés jellegű vagy jogi használat” szövegét is idézi (ELLENOR_ISTENTISZT_OLVASOI 1.). Állapot (2026-11-04, F123.EGYEB): 15 `*` sor (91–96: másik motívum tárgya,
1864: csak tematikus párhuzam, más jelentés, a fejezet más témája, a tartomány másik verse, hibás forrásadat); motívumsorok:
1865: ALVIL-001 5, ANTROP-001 5, ISTENTISZT-001 3, TEREMT-002 1, HAMART-001 21 (az új motívumsorok sorrendje 101-től, hogy a
1866: korábbi besorolás ne változzon). Mért lefedés: minden lapos motívum minden elutasított sora besorolva, 0 be nem sorolható
1867: (előtte „egyéb”: ISTENTISZT-001 13, HAMART-001 163, HODIT-001 4, KIRALY-001 13, MENNY-001 1, TEREMT-001 2, TEREMT-002 45).
1868: 
