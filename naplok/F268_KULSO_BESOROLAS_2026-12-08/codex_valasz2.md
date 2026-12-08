<!-- proveniencia: scope=a 29 lekérdezés és a 47 mockup-elem útbesorolása, vak | forras=OpenRouter openai/gpt-5.3-codex (kért: openai/gpt-5.3-codex), provider=OpenAI | költség=0.112637 USD | tokenek=6900+7183 | ts=2026-12-08T18-21-23 -->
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

```tsv
lekerdezes	hely	utak	indok
P1	olvasó	2.7;2.15;5.4	Alap konkordancia-lekérdezés, közvetlenül kell az előfordulásokhoz és szólista nézethez.
P2	olvasó	2.16;5.3	A magyar szó mögötti több eredeti szó szétválasztásához ez a maglekérdezés.
P3	olvasó	2.6;2.16	Megmutatja a Károli-fordítási szórást, ez kell a fordítási mintázatokhoz.
P4	olvasó	5.6	Közvetlenül a két eredeti szó együttállásának keresése.
P5	olvasó	5.2;5.4	A magyar és eredeti frázis összevetése a kifejezéses keresés része.
P6	olvasó	2.12;2.14	Gyök- és rokonsági információ a teljes szó-lap része.
P7	olvasó	4.1;4.2;4.3	A vershez rendelt motívumok alapfeltárása.
P8	olvasó	4.3	A motívum előfordulásainak rövid áttekintése kell a követéshez.
P9	olvasó	1.5;4.3	Indoklásos kapcsolat nélkül a kereszthivatkozás panel tartalmilag gyenge lenne.
P10	kérdéses		Publikálási/szerkesztési nézetnek tűnik, olvasói kérdéshez közvetlenül nem kötött.
P11	olvasó	1.8;1.5	A hagyományos gyűjtemény és saját státusz együtt kell az összevetéshez.
P11b	kérdéses	1.8	Rangsorolás hasznos lehet, de nem kötelező válasz egyik kötelező kérdésre sem.
P12	olvasó	1.5	Saját lexikai lelet közvetlenül a projekt hozzáadott értéke.
P13	olvasó	2.3;2.9	Magyar rövid/teljes jelentésadáshoz központi lekérdezés.
P14	olvasó	2.8;3.5	LXX-híd nélkül a héber–görög átmenet kérdése nem válaszolható meg.
P15	olvasó	2.4	A kiejtési kérdés direkt lekérdezése.
P16	olvasó	5.5	Tanulmány-szabadszavas keresés támogatja a motívumhoz jutást.
P17	olvasó	3.8;3.1;3.3	Egyképernyős vers-összkép a szavankénti tanulmányozás kulcsa.
P18	lexikonlap	4.3;4.5	Kifejezetten motívum-lapi, hosszabb magyarázó blokk.
P19	olvasó	2.16	A hamis magyar párhuzam figyelmeztetését közvetlenül a vers/szó mellett kell adni.
P20	kérdéses	1.1;1.7	Fordításváltozat-eltérés fontos lehet, de a briefben nem kötelező kérdésként szerepel.
P21	olvasó	4.1;4.3	Motívum-metszet segít az azonos versen futó témák értelmezésében.
P22	kérdéses	3.8	A PaRDeS-sáv koncepcionálisan érdekes, de a jelen útlistán nincs explicit igény.
P24	olvasó	2.9;3.3	Jelentéseltolódás kell az adott versbeli jelentéspont megértéséhez.
P25	olvasó	1.8	Az elutasított hagyomány jelölése növeli az átláthatóságot a külső hivatkozásoknál.
P26	olvasó	2.8;3.5;1.5	LXX-híd mint saját lelet a szó- és kereszthivatkozás-útban is releváns.
PD3	olvasó	2.2;2.5	A szókártya verskontextus nélkül nem válaszol pontosan az „itt mit jelent/alak” kérdésre.
PD4	kizárandó		A brief útjai között nincs AI-jelentéskeresési elvárás, scope-növelő.
Pugras	olvasó	5.1;1.2	Alap navigációs funkció, közvetlen igehelyre ugrás.
```

```tsv
elem	sors	utak	indok
FM1	marad	1.2;5.1	Alap navigáció, helyzet és léptetés.
FM2	marad	1.2	Kánon-szintű gyors navigáció hasznos és direkt.
FM3	marad	5.1;1.2	Azonnali igehely-ugrás a keresési út magja.
FM4	marad	5.4;2.1	Strong alapú ugrás kell az eredeti szó-centrikus használathoz.
FM5	marad	5.2;5.5	Jelentés alapú gyorsindítás a keresési belépő.
FM6	marad	5.5;4.2	Motívumra ugrás a témakeresés gyorsítása.
FM7	marad	1.3	Fejezeten belüli áttekintéshez célzott ugró.
FM8	marad	5.2	Teljes szövegben való gyors mozgás/keresés támogatása.
FM9	marad	1.2	Leggyakoribb olvasási művelet, minimális súrlódással.
FM10a	marad	3.1;3.2;3.4	A vers szavankénti tanulmányozásának elsődleges nézete.
FM10b	kérdéses	3.8	A „munkaasztal” szerepe nincs eléggé körülhatárolva a briefben.
FM11	marad	6.3	Olvashatósági és hozzáférhetőségi minimum.
FM12	kérdéses		Az előfizetési/mélységi váltó UX-szerepe még nincs döntve.
FM14	marad	1.8;2.7	Forrás és számlálók nélkül a bizalom és értelmezhetőség gyenge.
FM15	marad	1.5;4.1;1.6	Gyors vizuális jelzések a releváns apparátusra.
FM16	marad	1.5;4.1	Versszintű jelölés növeli a felfedezhetőséget.
FM17	marad	1.5;1.8;4.1	Vershez kötött műveletek gyors elérése.
FM18	marad	1.7	Pontos idézéshez alapfunkció.
FM19	marad	1.4;2.1;2.2	A szóra koppintás a 2. út belépési pontja.
FM20	marad	1.5;2.9;4.2	Panelstruktúra kell a rétegek tiszta szétválasztásához.
FM21	marad	3.8;4.3	Hosszú panelek kezelhetősége nélkül túlterhel a felület.
FM22	marad	1.5;4.5	Panelen belüli hivatkozások az átjárhatóság alapjai.
FM23	kérdéses	1.2	Kényelmi funkció, de nem kritikus útválasz.
FM24	kérdéses		Power-user extra, mobil fókusznál könnyen túlzás.
FM25	marad	6.3	Kis kijelzős olvashatósághoz kötelező finomhangolás.
FM26	marad	2.7;3.1	Előfordulások kiemelése közvetlen tanulmányi segítség.
FM27	kérdéses	2.7;3.1	Hasznos desktopon, de mobilon és egyszerű nézetben túlterhelhet.
FM28	marad	1.5;1.8	Előnézet csökkenti a kontextusvesztést kereszthivatkozásnál.
FM29	marad	1.5;1.8	A hivatkozás alatti szöveg közvetlen választ ad kattintás nélkül.
FM30	marad	3.1;3.2;3.5	Interlineáris kapcsoló a 3. út központi eszköze.
FM31	marad	1.3	Fejezetkalauz explicit brief-követelmény.
FM32	marad	3.1;3.4	Szavankénti táblázat kell a nyelvtani elemzéshez.
FM33	marad	1.6	Személy/hely azonosítására célzott elem.
FM34	marad	1.6	Név-információ gyors jelölése és nyitása.
FM35	marad	1.9;3.6	Párhuzamos nézet kell a fordítás-összevetéshez.
FM36	marad	5.6;5.4;2.7	Fazettás KWIC lefedi az összetett keresési kérdéseket.
FM37	marad	5.6	Szűrők kezelése nélkül a KWIC gyorsan kezelhetetlenné válik.
FM38	marad	5.6	Rendezés szükséges a találatok értelmes feldolgozásához.
FM39	marad	5.6;2.15	Kontextusméret állítás kell a konkordanciaszerű olvasáshoz.
FM40	marad	2.15;5.3	Oszlopkapcsolók és párnélküli sorok a párosítási kérdésekhez kellenek.
FM41	marad	5.6;2.15	Sorlenyitás nélkül kevés a kontextus a döntéshez.
FM42	marad	5.2;5.4	Lapozás/további találat alap keresési viselkedés.
FM43	kérdéses	4.3	Hasznos motívum-áttekintés, de könnyen átcsúszik lexikon-mélységbe.
FM44	nem kell		Nem válaszol közvetlen olvasói kérdésre, inkább vizuális extra.
FM45	kérdéses	4.3;4.4	Lehet rövid olvasói nézet, de jelen formában inkább lexikonos.
FM46	nem kell		Módszertani kutatói részlet, olvasói felületre túl mély.
FM47	marad	4.3;4.5	Példaversekkel jól támogatja a motívumkövetést és átlépést.
```
