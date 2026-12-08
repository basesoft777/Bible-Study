# F268, 2. kör: a lekérdezések és a mockup-elemek útbesorolása, három külső modell és a mi besorolásunk

**Lelet:** a 29 lekérdezésből mindhárom modell **14** soron ért egyet a 3b-vel (48%), legalább kettő eltér **6** soron; a 47 mockup-elemből mindhárom **20** elemen egyezik a 3. szakasszal (43%), legalább kettő eltér **18** elemen. Modellenként: lekérdezés GPT-6.2 Astra 24/29, GPT-5.3 Codex 21/29, Gemini 4 Argon 19/29; elem GPT-6.2 Astra 28/47, GPT-5.3 Codex 36/47, Gemini 4 Argon 27/47.

Egyezés lekérdezésnél: azonos „hely” (olvasó / lexikonlap / kizárandó); a mi „olvasó + lexikonlap” soraink (P11, P13) bármelyiket elfogadják; a mi „a mockupon dől el” sorunk (P10) a „kérdéses”-sel egyezik; a mi „olvasó, részben” soraink (P20, P22) „olvasó”-nak számítanak. Elemnél: azonos „sors” (marad / nem kell / kérdéses; a mi „a mockupon” sorunk, FM31 = kérdéses). A hiányzó TSV-sor eltérés. Az útkérdések egyezését nem pontoztam; a sorokban látszanak. A modellek vakon kapták a kérdést (osztály, hely, hordozott kártya, sors és megjegyzés nélkül).

## Modellek

- GPT-6.2 Astra: scope=a 29 lekérdezés és a 47 mockup-elem útbesorolása, vak / forras=OpenRouter openai/gpt-6.2-astra (kért: openai/gpt-6.2-astra), provider=OpenAI / költség=0.242714 USD / tokenek=6900+4343 / ts=2026-12-08T18-19-39; TSV-sor: lekérdezés 29/29, elem 47/47
- GPT-5.3 Codex: scope=a 29 lekérdezés és a 47 mockup-elem útbesorolása, vak / forras=OpenRouter openai/gpt-5.3-codex (kért: openai/gpt-5.3-codex), provider=OpenAI / költség=0.112637 USD / tokenek=6900+7183 / ts=2026-12-08T18-21-23; TSV-sor: lekérdezés 29/29, elem 47/47
- Gemini 4 Argon: scope=a 29 lekérdezés és a 47 mockup-elem útbesorolása, vak / forras=OpenRouter google/gemini-4-argon (kért: google/gemini-4-argon), provider=Google / költség=0.128332 USD / tokenek=7008+5015 / ts=2026-12-08T18-23-02; TSV-sor: lekérdezés 29/29, elem 47/47

## Lekérdezések, ahol legalább két modell eltér a 3b-től

| pont | lekérdezés | mi (hely; út) | GPT-6.2 Astra | GPT-5.3 Codex | Gemini 4 Argon |
|---|---|---|---|---|---|
| 8 | motívum → előfordulások könyvenként | lexikonlap; 4.5 | lexikonlap; 4.5: A könyvenkénti teljes eloszlás a motívum áttekintése, nem a vers melletti rövid… | olvasó; 4.3: A motívum előfordulásainak rövid áttekintése kell a követéshez. | kérdéses; 4.3;4.5: Rövid listaként a 4.3 (olvasó R2) része, teljes könyvenkénti bontásban a lexiko… |
| 10 | könyv → itt nyíló motívumok | a mockupon; (1.3) | kizárandó; –: A publikálási egységek könyvenkénti nyitása szerkesztési szempont, nem fejezetk… | kérdéses; –: Publikálási/szerkesztési nézetnek tűnik, olvasói kérdéshez közvetlenül nem kötö… | kizárandó; –: Szerkesztői/publikálási egységre vonatkozó metaadat, egyik olvasói út kérdésére… |
| 20 | Károli-változat eltérés (1908 ↔ modern, ↕) | olvasó, részben; 1.4 | kizárandó; –: A két magyar kiadás összevetésére nincs megadott kérdés; nem válasz sem a régie… | kérdéses; 1.1;1.7: Fordításváltozat-eltérés fontos lehet, de a briefben nem kötelező kérdésként sz… | kérdéses; 1.4: Az 1.4 a régies szavak mai jelentését kéri; az 1908-as és modern revíziók össze… |
| 22 | PaRDeS négy mélység (négy sáv a vers-lapon) | olvasó, részben; 1.5 | lexikonlap; 4.5: A négy értelmezési sáv a motívumelemzés módszerét mutatja; a tagság rövid válas… | kérdéses; 3.8: A PaRDeS-sáv koncepcionálisan érdekes, de a jelen útlistán nincs explicit igény. | kizárandó; –: A PaRDeS négy értelmezési sávja egyetlen olvasói út kérdései között sem szerepe… |
| 24 | jelentésréteg-eltolódás (◆) | lexikonlap; (2.2) | lexikonlap; 4.5: Két hely jelentéspontjának eltérése a motívum érveléséhez tartozik; nem azonos … | olvasó; 2.9;3.3: Jelentéseltolódás kell az adott versbeli jelentéspont megértéséhez. | olvasó; 2.9;3.3: Jelentésréteg-eltolódás jelzése a szótári pontok között az R2 és R3 rétegen. |
| D4 | AI- vagy jelentésalapú keresés | kizárva; — | kérdéses; 5.5: A jelentés szerinti motívumkeresés szolgálhatná ezt a kérdést, de nincs megadva… | kizárandó; –: A brief útjai között nincs AI-jelentéskeresési elvárás, scope-növelő. | kérdéses; 5.5: Az 5. út nem említ AI-keresést, de a motívumok fogalmi megtalálását (5.5) szolg… |

## Mockup-elemek, ahol legalább két modell eltér a 3. szakasztól

| elem | megnevezés | mi (sors; út) | GPT-6.2 Astra | GPT-5.3 Codex | Gemini 4 Argon |
|---|---|---|---|---|---|
| FM2 | Kánon-sáv (66 gomb) | marad; 1 | nem kell; 1.2: A könyvválasztó mellett a 66 külön gomb ugyanazt a navigációs feladatot ismétli… | marad; 1.2: Kánon-szintű gyors navigáció hasznos és direkt. | kérdéses; 1.2;5.1: 66 gombos kánon-sáv kis kijelzőn (6.3) és egyszerű A0 alapnézeten (DT1092) zsúf… |
| FM7 | Gyorsugró: „ebben a fejezetben” | marad; 5 | kérdéses; 5.2;1.3: Az „ebben a fejezetben” feliratból nem derül ki, hogy helyi szövegkeresést vagy… | marad; 1.3: Fejezeten belüli áttekintéshez célzott ugró. | kérdéses; 1.3;5.2: Fejezeten belüli keresés/ugrás az utakon nincs külön nevesítve, de az 1.3-at tá… |
| FM12 | Hozzáférési szint-váltó | nem kell; — | nem kell; –: A hozzáférési szint nem olvasói út vagy tanulmányi mélység; a jogosultság külön… | kérdéses; –: Az előfizetési/mélységi váltó UX-szerepe még nincs döntve. | kérdéses; –: A jogosultság a 7. lépés témája (DT1088), de az apparátus rétegeinek ki/bekapcs… |
| FM14 | Forrás-, számláló- és útmutató-doboz | nem kell; — | kérdéses; 1.3: A forrásmegjelölés értékes, de nem derül ki, hogy az összevont doboz útmutatója… | marad; 1.8;2.7: Forrás és számlálók nélkül a bizalom és értelmezhetőség gyenge. | nem kell; –: Felületi meta-elem (számláló/útmutató doboz), egyetlen olvasói kérdésre sem vál… |
| FM15 | Jelölő-chipek: kapcsolt szavak, kereszthivatkozás… | marad; 1, 2, 4 | kérdéses; 1.5;4.1: A jelölések egy része indokolt, de nem világos a chipek rétege és viszonya a má… | marad; 1.5;4.1;1.6: Gyors vizuális jelzések a releváns apparátusra. | kérdéses; 1.5;3.2;3.3;3.5;4.1: Az R2 kapcsolóihoz (jelentéspont, Károli-pár, LXX) jó, de az A0-n sérti a DT109… |
| FM20 | Panelfülek: Vers, Szó, Kereszthiv., Témák, Motívum | marad; 1, 2, 3, 4 | kérdéses; 1.5;1.8;4.1: A panelrészek indokoltak, de a Témák és Motívum különválasztása, valamint az öt… | marad; 1.5;2.9;4.2: Panelstruktúra kell a rétegek tiszta szétválasztásához. | kérdéses; 1.5;2.1;3.1;4.1: A „Témák” fül nem szerepel a tervben, és a munkaasztal-szerű panelfülek ütközhe… |
| FM23 | Legutóbb (előzmények) | marad; 1 | nem kell; –: A korábban megnyitott helyek visszakeresése nem szerepel a megadott kérdések kö… | kérdéses; 1.2: Kényelmi funkció, de nem kritikus útválasz. | kérdéses; 1.2: Hasznos navigációs segédelem (előzmények), de egyik út kérdése sem kéri explici… |
| FM24 | Billentyűk `j k [ ] / g` | marad; 1 | nem kell; 1.2;5.1: A fejezetlépés és az ugrás már elérhető; külön gyorsbillentyű-készlet nem szüks… | kérdéses; –: Power-user extra, mobil fókusznál könnyen túlzás. | kérdéses; 1.2: Asztali billentyűparancsok; nem ártanak, de a koppintás-alapú és mobilos (6. út… |
| FM29 | „Szövegek megjelenítése a hivatkozások alatt” | nem kell; 1 | kérdéses; 1.5;1.8: A több célvers együttes olvasása hasznos lehet, de nem világos, mikor ér többet… | marad; 1.5;1.8: A hivatkozás alatti szöveg közvetlen választ ad kattintás nélkül. | marad; 1.5;1.8;4.3: A hivatkozott versek szövegének kibontása a kereszthivatkozás-panelen (R2). |
| FM31 | Fejezet-kalauz, 5 kártya, kattintható sávok | kérdéses; 1 | marad; 1.3: A szakaszokhoz ugrást adó kalauz közvetlenül válaszol a fejezet tartalmára; a k… | marad; 1.3: Fejezetkalauz explicit brief-követelmény. | marad; 1.3: A fejezetkalauz (DT1090) közvetlen megvalósítása 1 koppintásra az A0 rétegen. |
| FM34 | „nevek” chip | marad; 1 | nem kell; 1.6: A név megnyitásához nem kell külön chip, ha a névkártya magáról a névről elérhe… | marad; 1.6: Név-információ gyors jelölése és nyitása. | nem kell; 1.6: Az A0 alapnézeten alapból nincs chip-sáv (DT1092); a névkártyának (1.6) közvetl… |
| FM35 | Párhuzamos nézet: 5 oszlop | marad; 1, 3 | nem kell; 1.9: Az ötoszlopos összevetés nem ad szóillesztést; a kérdéshez célzott KJV-sor szük… | marad; 1.9;3.6: Párhuzamos nézet kell a fordítás-összevetéshez. | kérdéses; 1.9;2.15;3.5: 5 oszlopos párhuzamos nézet mobilon (6.3) használhatatlan; az 1.9 (KJV) és 3.5 … |
| FM36 | KWIC: 8 szűrő-tengely, fazettás számlálók | marad; 2, 5 | kérdéses; 2.15: A teljes előforduláslistát segítheti a szűrés, de a nyolc tengely tartalma és s… | marad; 5.6;5.4;2.7: Fazettás KWIC lefedi az összetett keresési kérdéseket. | nem kell; 2.15: 8-tengelyes fazettás KWIC szűrő túlbonyolított kutatói eszköz, egyetlen olvasói… |
| FM37 | KWIC: aktív szűrő-címkék, „Minden szűrő törlése” | marad; 2, 5 | kérdéses; 2.15: Az aktív szűrés láthatósága és törlése fontos, ha lesz fazettás szűrés; önmagáb… | marad; 5.6: Szűrők kezelése nélkül a KWIC gyorsan kezelhetetlenné válik. | nem kell; 2.15: Az FM36 túlméretezett szűrőrendszerének segédeleme, az olvasóban nincs rá szüks… |
| FM38 | KWIC: 6 rendezési szempont | marad; 2, 5 | nem kell; 2.15: Az összes hely egymás alatti összevetéséhez nem követelmény hat rendezési mód. | marad; 5.6: Rendezés szükséges a találatok értelmes feldolgozásához. | kérdéses; 2.7;2.15: Alapvető rendezés (kanonikus vs. Károli-alak szerint) segíti a 2.15-öt, de 6 sz… |
| FM39 | KWIC: kontextus 4 / 7 / 12 szó | marad; 2, 5 | kérdéses; 2.15: A környezet kell az összevetéshez, de a három rögzített ablakhossz előnye a ver… | marad; 5.6;2.15: Kontextusméret állítás kell a konkordanciaszerű olvasáshoz. | nem kell; 2.15: 4/7/12 szavas KWIC kontextus-állító felesleges mikro-vezérlő; a 2.15 teljes ver… |
| FM45 | MOT: előfordulás-lista, elemző panel | nem kell; 4 | nem kell; 4.3;4.5: Az olvasóba rövid, indokolt helylista kell; a teljes motívumlista elemző panell… | kérdéses; 4.3;4.4: Lehet rövid olvasói nézet, de jelen formában inkább lexikonos. | kérdéses; 4.3;4.5: Rövid hivatkozáslistaként indoklással a 4.3 része (R2), de teljes „elemző panel… |
| FM47 | MOT: példagombok, igehely-chipek | nem kell; 4 | kérdéses; 4.3: A céligehelyre vezető chip hasznos, de nem derül ki, hogy a példagombok indokol… | marad; 4.3;4.5: Példaversekkel jól támogatja a motívumkövetést és átlépést. | marad; 4.2;4.3: A motívum rövid bemutatása és igehely-chipjei az R2 rétegen a 4.2 és 4.3 megvál… |

## Hiányzó elem vagy lekérdezés, amire egy útnak szüksége volna (modellenként, a válasz szövege a TSV előtt)

### GPT-6.2 Astra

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

### GPT-5.3 Codex

Röviden: a mag jó, de a készlet túlnőtt a briefen. A „szó” és „vers szavanként” út lefedése erős; a „motívum” körül több elem átcsúszik kutatói/lexikonos mélységbe, amit az olvasóban vissza kell vágni. A legnagyobb kockázat most nem adat, hanem fókusz: túl sok „lehetne még” (KWIC- és MOT-analitika), miközben az offline, versszámozás-eltérés és idézés-export még nincs végig specifikálva.

**Hiányzó elemek / lekérdezések (max 8):**
1. **6.1**: Kell egy „offline csomagállapot” lekérdezés/elem (mi van letöltve, mikor frissült, mekkora, mi érhető el net nélkül).
2. **6.2**: Kell egy mezőszintű „offline elérhetőség” jelzés a szókártyán (melyik adat lokális, melyik hálózatos).
3. **3.7**: Kell külön versszámozás-térkép lekérdezés (MT/LXX/KJV/Károli eltérések explicit megfeleltetéssel).
4. **1.7**: Kell idézés-export formátumválasztó (rövid/hosszú hivatkozás, fordítás-jelölés, vágólap).
5. **5.1**: Kell toleráns igehely-parser (magyar rövidítések, elgépelés, „Jn3,16” típusok).
6. **1.9**: Kell explicit versszintű KJV-token igazítási lekérdezés (nem csak párhuzamos oszlop).
7. **4.4**: Kell „van-e tanulmány erről a versről” típusozva (motívumcikk, napló, rövid jegyzet).
8. **3.4**: Kell morfológiai jelmagyarázat-réteg a funkciószavakhoz (névelő/kötőszó/tárgyjelölő közérthető magyarázata).

### Gemini 4 Argon

### Összefoglaló szakvélemény

Az információs architektúra gerince – a két külön termékrész (olvasó vs. lexikonlap) és az olvasón belüli rétegek (`A0`, `R1`, `R2`, `R3`, `K`), valamint a „Károli-szövegtől számított koppintások” elve – tiszta és védhető. A jelenlegi lekérdezés- és mockup-lista azonban még egy korábbi, szétválasztás előtti állapotot tükröz, és három ponton feszíti szét a megadott kereteket:

1. **A lexikonlap betüremkedése az olvasóba:** A mockup `MOT:` elemei (FM43–FM47) és a kutatói motívum-lekérdezések (P12, P16, P18, P25, P26) a motívumok belső érvrendszerét és elutasított jelöltjeit modellezik. Ha ezek bekerülnek az olvasó `R2` rétegébe, felborul a DT1074 szabály (a motívumcikk nem része az olvasónak), és az `R2` vers-nézet kutatói adatbázis-felületté válik.
2. **A „Munkaasztal” és az „5 oszlopos párhuzamos nézet” túlburjánzása:** A mockup számos eleme (FM10b, FM20, FM27, FM35, valamint a 8-tengelyes KWIC szűrők: FM36–FM39) asztali, többpaneles konkordancia-szoftvert (Logos/Accordance minta) épít, miközben a 6. út (telefon, kis kijelző, offline) és az egyszerű `A0` alapnézet (DT1092) szigorú fegyelmet követel.
3. **Adatmodell-inkonzisztencia:** A lekérdezésekben szereplő PaRDeS-sávok (P22), TSK-státuszok (P11) és „témák” (FM15, FM17, FM20) nem szerepelnek a hat olvasói út kérdései között. Ezeket vagy ki kell zárni az olvasóból, vagy át kell vinni a lexikonlapra.

---

### 3. Hiányzó elemek és lekérdezések (a hat út kérdéseihez képest)

1. **1.4:** Hiányzik a Károli régies szavait mai magyar nyelven magyarázó lekérdezés és az ezt `A0` rétegen, 1 koppintásra megjelenítő UI-elem (a P20 csak 1908 vs. modern revízió-eltérést ad, nem archaizmus-szótárt).
2. **1.9:** Hiányzik a King James (KJV) versszöveget és az angol–eredeti szó-összerendelést lekérdező adatkapcsolat és annak célzott `A0` kapcsolója (az FM35 5-oszlopos nézete túl nehéz és nem specifikus erre).
3. **2.10:** Hiányzik az a lekérdezés és `R3` nézet-elem, amely egy szótári szócikkben (pl. BDB) hivatkozott igehelyek mellé közvetlenül behúzza a Károli-szöveget.
4. **2.11 / 2.13 / 2.14:** Hiányzik az `R3` szó-lapon az eredeti angol szócikket (DT991), a Biblián kívüli görög (LSJ) adatokat és a sémi rokon nyelveket megjelenítő lekérdezés és szekció-elem.
5. **3.6:** Hiányzik az újszövetségi szövegkritikai eltéréseket (Textus Receptus vs. mai kritikai szöveg) lekérdező adat és ennek `R2` jelzése.
6. **3.7:** Hiányzik a versszámozási eltéréseket (magyar Károli vs. BHS héber / LXX görög / angol) kimutató lekérdezés és `R2` figyelmeztető elem.
7. **3.8:** Hiányzik az `R2` réteget egyetlen vers helyett egy teljes szövegrészre/fejezetre kiterjesztő („kibontott rész”, DT1091) vezérlőelem.
8. **6.1 / 6.2:** Hiányzik a PWA / offline állapotot, a helyi gyorsítótár telítettségét és az offline elérhető `R1` szókártya-adatok körét jelző felületi elem.

---

### 1. A 29 olvasói lekérdezés besorolása (TSV)


## Javaslatok

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot |
| --- | --- | --- |
| 1 | a 6 vitatott lekérdezés kipróbálása a kísérleti felület vitatott csoportjában | #268 |
| 2 | a 18 vitatott mockup-elem kipróbálása a kísérleti felület vitatott csoportjában | #268 |
| 3 | felületi elem a versszám-eltéréshez (3.7), a KJV-szópárosításhoz (1.9), a pontos idézéshez (1.7), a funkciószavak nyelvtanához (3.4) és az offline állapothoz (6.1–6.2) | #268 |
<!-- /JAVASLAT-MUTATO -->
