<!-- proveniencia: scope=a 29 lekérdezés és a 47 mockup-elem útbesorolása, vak | forras=OpenRouter openai/gpt-6.2-astra (kért: openai/gpt-6.2-astra), provider=OpenAI | költség=0.242714 USD | tokenek=6900+4343 | ts=2026-12-08T18-19-39 -->
**Összefoglaló.** A választóvonal az, hogy a versből induló olvasó mire kap választ helyben. A „melyik másik igehelyre mutat ez a vers, és miért?” az olvasó kérdése; a motívum teljes bizonyításmenete a lexikonlapé. A teljes szótár és a konkordancia viszont terjedelmétől függetlenül az olvasóhoz tartozik: mindkettőre van kifejezett szó-lapi kérdés. A `4.5` a lexikonlaphoz sorolt tételeknél az átlépést jelöli, nem a cikkanyag megismétlését a vers mellett.

A mintafunkció önmagában nem követelmény. A „nem kell” az adott mockup-megoldásra vonatkozik, nem feltétlenül az általa támogatott műveletre. Különösen fontos ez kis képernyőn: egy koppintható hivatkozás hasznos lehet anélkül, hogy minden hivatkozott szöveghez külön megjelenítési mód kellene.

**Hiányzó elemek vagy lekérdezések — nyolc elsőbbségi tétel:**

1. **1.4:** Régies Károli-szó → az adott helyen érvényes mai magyar megfelelő kell, nem az eredeti lemma általános meghatározása.
2. **1.9:** A vershez egy koppintással megnyitható KJV-sor kell, amely az angol szavak eredeti szópárjait is megmutatja.
3. **2.9; 2.10; 2.11:** Az R3 szótári nézete külön jelölje a vershez rendelt jelentéspontot, oldja fel a szócikk igehelyidézeteit Károli-szövegre, és tegye elérhetővé az „angol eredeti” szócikket.
4. **3.4:** A vers tokenjeihez magyar alaktani feloldás és a funkciószavak helyi szerepének rövid magyarázata kell.
5. **3.6:** Helyhez kötött görög szövegvariáns-jelzés kell, amely megnevezi az összevetett szövegeket, és nem állít bizonyosságot ott, ahol a Károli követett olvasata kérdéses.
6. **3.7:** Igehelyenkénti számozási megfeleltetés kell, amely az eltérő vershatárt is jelzi, nem csupán egy másik versszámot ír ki.
7. **4.2; 4.4; 4.5:** Rövid motívumkártya kell magyar meghatározással, a vershez tartozó tanulmány megjelölésével és közvetlen cikkhivatkozással.
8. **6.1; 6.2:** Offline csomag- és állapotjelzés kell, amely megkülönbözteti a készüléken ténylegesen olvasható Károli-szöveget a helyben elérhető szókártyaadatoktól.

```tsv
lekerdezes	hely	utak	indok
P1	olvasó	2.7;5.4	A lemma előfordulásszáma és verslistája ugyanazt a kérdést szolgálja a szókártyáról és a keresőből.
P2	olvasó	5.3;2.16	A magyar keresőszóból elérhető eredeti lemmák listája a hamis párhuzam ellenőrzésére is alkalmas.
P3	olvasó	2.6	A lemma felől mutatja meg a Károli eltérő fordításait és gyakoriságukat.
P4	olvasó	5.6	Két lemma versenkénti metszetét adja, nem pusztán két külön találati listát.
P5	olvasó	5.2	A magyar találatsor közvetlen válasz; a héber frázissal való eltérés külön tanulmányi kiegészítés, nem a magyar találat feltétele.
P6	kérdéses	2.12	A gyökcsalád nem jelentésmező; a kapcsolat fajtája és a példabeli rokonság igazolása nélkül kérdéses a találat értéke.
P7	olvasó	4.1	A vershez rendelt motívumokat azonosítja; a tagság jelzéséhez nem kell a teljes cikk.
P8	lexikonlap	4.5	A könyvenkénti teljes eloszlás a motívum áttekintése, nem a vers melletti rövid, indokolt helyválogatás.
P9	olvasó	1.5;4.3	A célvers mellett a kapcsolat okát is megadja; a motívumkérdéshez az azonos motívumhoz tartozó kapcsolatok valók.
P10	kizárandó		A publikálási egységek könyvenkénti nyitása szerkesztési szempont, nem fejezetkalauz és nem vershez kötött motívumválasz.
P11	olvasó	1.8	A TSK-javaslatokat az olvasó külső hivatkozásként láthatja; az elfogadási státusz külön projektítélet, nem a TSK véleménye.
P11b	olvasó	1.8	A külső panelben forrással közölhető az OpenBible sorrendje; a szavazatszám nem exegetikai bizonyíték.
P12	lexikonlap	4.5	A külön leletlap feladata a lexikai kapcsolat bemutatása és a TSK-val való összevetés; a céligehely ettől még szerepelhet a vers paneljében.
P13	lexikonlap	4.5	A kiemelés a motívumhoz, nem az adott vershez rendel jelentéstartományt; így nem helyettesíti a vershez kötött szótári nézetet.
P14	olvasó	2.8;3.5	A héber–LXX megfeleltetés szó- és versszinten használható; az újszövetségi lemmaegyezés önmagában nem idézetkapcsolat.
P15	olvasó	2.4	Az eredeti írás mellé adott magyar ejtési támpont közvetlen szókártyaválasz.
P16	olvasó	5.5	A kereső a motívumcikk szövegéből is találhat motívumot; az eredmény szakaszra mutató link, nem a tanulmány olvasóbeli másolata.
P17	olvasó	1.5;3.1;4.1	A vers az összetartozó adatok közös belépője; ez R2-n hasznos, de nem követelmény mindent egyszerre láthatóvá tenni.
P18	lexikonlap	4.5	A különböző magyar fordításokból összeállított érvelés itt egy konkrét motívumcikk blokkja, nem általános szógyakorisági lista.
P19	olvasó	2.16	A kiválasztott magyar szó mellett jelzi, ha más helyeken eltérő eredeti lemmának felel meg.
P20	kizárandó		A két magyar kiadás összevetésére nincs megadott kérdés; nem válasz sem a régies szó magyarázatára, sem a görög szövegváltozatra.
P21	olvasó	4.1	A versnél mindkét motívum megnevezhető ugyanabban a tagsági listában; a metszethez nem szükséges külön nézet.
P22	lexikonlap	4.5	A négy értelmezési sáv a motívumelemzés módszerét mutatja; a tagság rövid válaszához az üres sávok nem szükségesek.
P24	lexikonlap	4.5	Két hely jelentéspontjának eltérése a motívum érveléséhez tartozik; nem azonos az egyes versben érvényes jelentés megadásával.
P25	lexikonlap	4.5	Annak részletes indoklása, hogy egy hagyományos párhuzam miért nem motívumpélda, a cikkbe való; a rövid státuszt P11 hordozza.
P26	lexikonlap	4.5	Az LXX-kapcsolat TSK-hoz mért többlete kutatási állítás, nem maga a szókártyán kért görög megfelelő.
PD3	olvasó	2.1;2.2;2.5	Az előforduláshoz köti az eredeti szót, alakját és helyi jelentését, nem csak a lemma címszavát nyitja meg.
PD4	kérdéses	5.5	A jelentés szerinti motívumkeresés szolgálhatná ezt a kérdést, de nincs megadva sem a keresett korpusz, sem a visszaadott találat.
Pugras	olvasó	5.1	A beírt igehely közvetlenül megnyitható anélkül, hogy szöveges találatok közt kellene keresni.
```

```tsv
elem	sors	utak	indok
FM1	marad	1.2	A morzsa jelzi a jelenlegi helyet, a választó pedig könyv- és fejezetváltást ad.
FM2	nem kell	1.2	A könyvválasztó mellett a 66 külön gomb ugyanazt a navigációs feladatot ismétli, különösen nagy helyigénnyel telefonon.
FM3	marad	5.1	Közvetlen felületi belépő az igehely-ugráshoz.
FM4	marad	5.4	Pontos lemmaazonosítóval a szóhoz vezet; a keresési választ az onnan elérhető előfordulások adják.
FM5	kérdéses	5.3	A jelentés szerinti címszójavaslat nem feltétlenül a beírt Károli-szó tényleges eredeti párjait adja.
FM6	marad	5.5	A motívumjavaslat közvetlenül választható találattá teszi a motívumot.
FM7	kérdéses	5.2;1.3	Az „ebben a fejezetben” feliratból nem derül ki, hogy helyi szövegkeresést vagy tartalmi kalauzt nyit.
FM8	marad	5.2	A teljes magyar szöveg keresése adja a magyar szó- és kifejezéstalálatokat.
FM9	marad	1.2	A két fejezetléptető az olvasás menetében használható; a gyorsbillentyű csak kiegészítő.
FM10a	marad	3.1;3.2;3.8	Az interlineáris megjelenítést R2-ben, egész részre is elérhetővé kell tenni, az FM30-cal közös vezérléssel.
FM10b	nem kell		A külön munkaasztal célja nincs a kérdésekhez kötve; a tanulmányozásnak már van vers- és szó-lapi rétege.
FM11	kérdéses	6.3	A téma támogathatja az olvashatóságot, de a kis kijelző kérdéséből a külön háromállású kezelő szükségessége nem következik.
FM12	nem kell		A hozzáférési szint nem olvasói út vagy tanulmányi mélység; a jogosultság külön tervezési lépés.
FM14	kérdéses	1.3	A forrásmegjelölés értékes, de nem derül ki, hogy az összevont doboz útmutatója ténylegesen a fejezet tartalmáról szól-e.
FM15	kérdéses	1.5;4.1	A jelölések egy része indokolt, de nem világos a chipek rétege és viszonya a már meglévő margójelhez.
FM16	marad	1.5;4.1	A0-n csak a saját kereszthivatkozás jele maradjon; a részletesebb számlálók és a motívumjel R2-be valók.
FM17	marad	1.5;1.8;4.1	A kiválasztott versből közvetlen belépést ad az apparátushoz, állandó A0-eszköztár nélkül.
FM18	marad	1.7	A másolt szöveghez tartozó igehely és kiadás együtt teszi pontosan azonosíthatóvá az idézetet.
FM19	marad	2.1;2.2;2.3;2.5	Az egykoppintásos R1-belépő megőrzi a vers kontextusát; telefonon a kártya ne igényeljen rámutatást.
FM20	kérdéses	1.5;1.8;4.1	A panelrészek indokoltak, de a Témák és Motívum különválasztása, valamint az öt fül közötti út nincs tisztázva.
FM21	kérdéses	3.8	A hosszú rész kezelése indokolt lehet, de a blokkok határa és az összesített vezérlő viszonya a három tartalmi kapcsolóhoz kérdéses.
FM22	marad	1.5;2.10;4.5	A panelben közölt célhelynek vagy cikknek megnyithatónak kell lennie.
FM23	nem kell		A korábban megnyitott helyek visszakeresése nem szerepel a megadott kérdések között.
FM24	nem kell	1.2;5.1	A fejezetlépés és az ugrás már elérhető; külön gyorsbillentyű-készlet nem szükséges a megadott utak teljesítéséhez.
FM25	marad	6.3	A betűméret, sorköz és tördelés igazítása érdemben segíti a kis képernyős olvasást; nem kell minden beállítást A0-n mutatni.
FM26	marad	2.7	A szövegbeli találatok kiemelése és léptetése megmutatja a helyi előfordulásokat; az összes helyhez lista is kell.
FM27	nem kell	2.7	A szélső sáv megismétli a találatjelzést, de nem helyettesíti az azonosítható verslistát.
FM28	marad	1.5;1.8	A célvers elolvasható a kiinduló vers elhagyása nélkül; a koppintás az elsődleges telefonos művelet.
FM29	kérdéses	1.5;1.8	A több célvers együttes olvasása hasznos lehet, de nem világos, mikor ér többet a hosszú panel az egyedi előnézetnél.
FM30	marad	3.1;3.2;3.8	Az eredeti sorrendet és a bekapcsolható Károli-párt a sor jeleníti meg; az FM10a ne legyen második, független üzemmód.
FM31	marad	1.3	A szakaszokhoz ugrást adó kalauz közvetlenül válaszol a fejezet tartalmára; a kártyák száma nem követelmény.
FM32	marad	3.1;3.3;3.4	A szavankénti táblázat alkalmas a sorrend, a helyi jelentés és az alaktani magyarázat rendezett bemutatására.
FM33	marad	1.6	A névkártya közvetlen személy- vagy helyazonosítást ad; az állandó A0-jelölés nem szükséges hozzá.
FM34	nem kell	1.6	A név megnyitásához nem kell külön chip, ha a névkártya magáról a névről elérhető.
FM35	nem kell	1.9	Az ötoszlopos összevetés nem ad szóillesztést; a kérdéshez célzott KJV-sor szükséges.
FM36	kérdéses	2.15	A teljes előforduláslistát segítheti a szűrés, de a nyolc tengely tartalma és szükségessége nincs megadva.
FM37	kérdéses	2.15	Az aktív szűrés láthatósága és törlése fontos, ha lesz fazettás szűrés; önmagában nem indokolja annak bevezetését.
FM38	nem kell	2.15	Az összes hely egymás alatti összevetéséhez nem követelmény hat rendezési mód.
FM39	kérdéses	2.15	A környezet kell az összevetéshez, de a három rögzített ablakhossz előnye a versenkénti sorral szemben nincs megadva.
FM40	marad	2.15	A Károli-pár és az LXX külön oszlopban összevethető; a pár nélküli előfordulások se tűnjenek el a teljes listából.
FM41	marad	2.15	A tömör előfordulássorból helyben megnyitható a bővebb verskörnyezet.
FM42	marad	2.7;2.15	A hosszú lista folytathatósága szükséges, hogy a kezdő találatcsoport ne tűnjön a teljes konkordanciának.
FM43	nem kell	4.5	A teljes motívumeloszlás könyvszűrővel a lexikonlap feladata, nem a vers melletti válaszé.
FM44	nem kell		A diagram olvasóbeli szükségességét nem támasztja alá kérdés; a kapcsolat okát egy ív önmagában nem mondja meg.
FM45	nem kell	4.3;4.5	Az olvasóba rövid, indokolt helylista kell; a teljes motívumlista elemző panellel a cikkhez tartozik.
FM46	nem kell	4.5	A kizárt motívumjelöltek indok szerinti vizsgálata kutatói cikkanyag, nem a vershez tartozó pozitív kapcsolatok listája.
FM47	kérdéses	4.3	A céligehelyre vezető chip hasznos, de nem derül ki, hogy a példagombok indokolt kapcsolatra vagy csupán a mockup mintáira mutatnak.
```
