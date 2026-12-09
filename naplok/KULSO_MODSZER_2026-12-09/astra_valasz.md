<!-- proveniencia: scope=F280 enyhe kör módszerkérdés | forras=OpenRouter openai/gpt-6.2-astra (kért: openai/gpt-6.2-astra), provider=OpenAI | ts=2026-12-09T09-33-14 -->
# Külső modell válasza: az F280 enyhe kör módszerkérdése

[K] Tartsátok meg az okcsoportonkénti javítást, de a következő csomagot a három lapon igazolt hibahelyek várható csökkenése alapján válasszátok ki, és ne fizessetek minden okcsoport után külön teljes kaput.

### 1. Hol rossz a módszer? Fontossági sorrend

1. **Nem azt jelentitek, amit el akartok érni.** [T] A G1+G9 után a gyors próba 174 helyett 163 találatot adott. A 174-ből kb. 90 két zajos detektorhoz, kb. 59 egy körön kívüli prózahibához, kb. 22 a célzott jelenségekhez tartozik. A brief viszont a kész lapot kéri számon a Z19 olvasói helylistáján. Az ismert-lista sem helyettesíti ezt: 15 sor kiment, 15 új bekerült; a későbbi 141 is kivételsorok, nem olvasói helyek száma (`F280_ENYHE_KOR_BRIEF.md`, 4. §; `naplok/F280_jelentes.md`, 3. rész; helyzetleírás, „Mért tények”). [K] A szerkesztő jogosan kifogásolja az órák árát, de **nem tudjuk, hogy 4,2 óra alatt csak 11 látható hiba szűnt-e meg**. A 11 találatnyi nettó változásból sem ez, sem az ellenkezője nem következik.

2. **A javítás egysége helyes, a szállításé túl kicsi.** [T] Az első kb. 1,75 munkaóra a mintaívre, a CI-re és a gyökérjavításra ment; a kiadott HAMART-lap változatlansága ott *sikerfeltétel* volt. A G1+G9 kódolása és javítóköre kb. 2,4 óra volt, a teljes kapun felül (`naplok/F280_jelentes.md`, 1–3. rész, „Munkaidő”). [K] Az első 4,2 óra nem állandósult javítási sebesség. A hátralévő öt PR viszont öt kb. 50 perces teljes kaput jelentene: ez már a kód megírása előtt **4 óra 10 perc VPS-idő**, nem ugyanennyi aktív session-munka. Egy gyökérhez kell saját próba; külön szállítás nem feltétlenül kell.

3. **A hatókör és a szerkesztő sikerkritériuma eltér.** [T] A 62 nem prózai *fajta* nem 62 *hely*. A 122 enyhe prózahely, a táblára cserélés és a zajszűkítés kívül esik az F280-on; még a jóváhagyott sablonok között is van olyan, amelyik ma egyik lapon sem jelenik meg (`F280_ENYHE_KOR_BRIEF.md`, 1–2. §; `naplok/F280_jelentes.md`, „Talált hibák”, 1.9). [K] A generátor befejezése indokolt cél, de nem azonos a leggyorsabb lapjavulással. Látens hibára ne könyveljetek látható nyereséget. Az ANTROP nyolc futása külön veszteség: amikor arra kerül a sor, egy bemeneti ellenőrzés **az összes** hiányzó névtáblakulcsot sorolja fel, ne csak az elsőt (helyzetleírás, „Mért tények”).

4. **Szerephiba van, átadási válságra nincs bizonyíték.** [T] A hibaszám az integrátoré; neki a mondatot a helyén kell ellenőriznie. A független ellenőr talált valódi hibát, például számozásfüggő sorösszevonást és az átírás után elnémuló állítás-ellenőrzést (`IRANY.md`, „Futó szálak”, 1.; `MUNKAMENET.md`, „Az integrátor munkarendje”, 1–2.; `naplok/F280_jelentes.md`, 2–3. rész). [K] A javítótól független eredménymérés maradt el. Nem az ellenőrt vagy a gazdát cserélném le.

### 2. Döntés a négy javaslatról

1. **Igen.** [K] Nem új mérce kell, hanem a brief meglévő mércéjének kötelező kiírása: ugyanazon olvasói helyekből mennyi maradt nyitva az előző és a mostani fejen, lapra bontva. A gyors próba őr, nem eredménykimutatás.
2. **Nem, most nem.** [K] Egy óra detektorhangolástól **0 látható hely** javul. Akkor vegyétek elő, ha mérten blokkolja a szállítást; a zajjal együtt eltűnő valódi találatokat rögzített pozitív példákkal kell védeni (`F280_ENYHE_KOR_BRIEF.md`, 2. §).
3. **Módosítva.** [K] Két csomagot javaslok: a meglévő kapukkal mérhető megjelenítő- és egyedi javításokat együtt, a G6/G11 készlapi saját kapuit külön; a 7. lépés tételeit a tényleges függésük szerint osszátok be. Így öt helyett két teljes kapu és két független ellenőrzés kell: **150 perc VPS-idő** takarítható meg anélkül, hogy mind az öt lépés hibái egyszerre kerülnének az ellenőrhöz (`naplok/F280_MINTAIV.md`, 11. §). A kis PR szabályát ehhez kifejezetten módosítani kell (`IRANY.md`, „Így dolgozunk”).
4. **Módosítva.** [K] A próza külön jóváhagyással, külön változáscsomagban maradjon, de a hozamát **most** mérjétek fel. Ha a szerkesztő elsőbbséget ad a látható javulásnak, a legnagyobb igazolt prózacsoport előrevehető; ez prioritásváltás, nem F280-eredmény. A kb. 59 HAMART-találatot nem szabad hozzáadni a 122 prózahelyhez megfeleltetés nélkül.

### 3. Egy szám, amely nem a session beszámolóján múlik

[K] A kanonikus szám legyen **a nyitott, igazolt olvasói hibahelyek száma a három lapon**. Az integrátor a meglévő Z19-listát rögzített alapverzióhoz köti; egy hely kulcsa a lap, a forrásnyom, az előfordulás és a kifogás, nem a változó sorszám. A mérő ugyanazon bemenetből előállított lapokon ellenőriz. Egy hely csak akkor zárulhat, ha a kívánt tartalom a helyén, jóváhagyott alakban jelenik meg, vagy éppen az elhagyása volt jóváhagyva. Az eltűnt horgony, a megváltozott mondat vagy a törölt detektorminta önmagában nem siker. Nem gépesíthető tartalmi döntésnél az integrátor elfogadása a konkrét laprészlethez kötött; változáskor érvényét veszti.

[K] A CI írja a PR első sorát az alap- és fejverzióból: **nyitott előtte → utána; különbség laponként**. Az új igazolt hiba növeli, a visszatérő újranyitja a számlálót; a javító saját PR-jában nem törölhet helyet vagy lazíthat elvárást. Ugyanez a lista adja az okcsoportonkénti hozamot az ütemezéshez. A gyors próba és a visszaesés-kapu lépésenként marad, a teljes kapu a csomag végső fején fut. Kimarad a kézi haladásjelentés, a változatlan mintamondatok ismételt engedélyezése és az okcsoportonkénti merge. A záró friss lapolvasás marad: az alaplista nem látja a korábban észre sem vett hibát (`IRANY.md`, „Futó szálak”, 1., DT1053).

### 4. Végrehajtás és várható hozam

[K] Az alábbiak **tervezési becslések a mostani állapottól**, nem mért teljesítmények. A melléklet nem közli a 3–7. lépés helyszámait; konkrét darabszámot az első lépés után lehet vállalni.

| Sorrend | Session-óra | Újonnan megszűnő látható hely a három lapon |
|---|---:|---|
| 1. A futó G2 lezárása; Z19 alap–G1–G2 visszamérése, a helyszámláló és a PR-sor bekötése. | 1–2 | **0** a méréstől; a két korábbi javítás hozamát visszamenőleg kimutatja, nem számolja újra nyereségként. |
| 2. A meglévő kapus csomag, a legtöbb igazolt helyet javító gyökérrel kezdve. | 2–4 | **A hely**: az 1. lépésben előre felsorolt, erre a csomagra eső különböző helyek száma. Teljesítés: A-ból A lezárt hely. |
| 3. G6/G11, majd a szükséges adatjavítások saját ellenőrzésükkel; láthatatlan adatjavulásért nincs pont. | 2–4 | **B hely**, ugyanígy előre megszámolva, az A-val való átfedés nélkül. |
| 4. Külön felhatalmazással a HAMART prózacsoport javítása a forrásban. | 1–3 | **Kb. 59**, *ha* az egyeztetés 59 különálló, javítandó Z19-helyet igazol; különben az igazolt kisebb szám. |
| 5. Friss záró olvasás, a nyitott lista egyeztetése. | 1–2 | **0** a méréstől; új lelet esetén a nyitott szám nőhet. |

[K] Az első lépés kimenete nélkül az **A + B** helyére írt bármely szám találgatás lenne. Ha egy csomag hozama nulla vagy aránytalanul kicsi, azt *kódolás előtt* kell a szerkesztő elé vinni: generátor-biztonságot vásárol vele, nem óránkénti lapjavulást.
