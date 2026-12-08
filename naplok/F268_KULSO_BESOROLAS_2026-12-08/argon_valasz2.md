<!-- proveniencia: scope=a 29 lekérdezés és a 47 mockup-elem útbesorolása, vak | forras=OpenRouter google/gemini-4-argon (kért: google/gemini-4-argon), provider=Google | költség=0.128332 USD | tokenek=7008+5015 | ts=2026-12-08T18-23-02 -->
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

```tsv
lekerdezes	hely	utak	indok
P1	olvasó	2.7;2.15;5.4	Alapvető konkordancia-lekérdezés a szókártyán (R1), a szó-lapon (R3) és a keresőben (K).
P2	olvasó	2.16;5.3	Megmutatja, mely héber/görög szavakat fordít a Károli egy adott magyar szóval (K és R1).
P3	olvasó	2.6	A Strong-számhoz tartozó Károli-fordítási változatok eloszlása az R1 szókártyán.
P4	olvasó	5.6	Két eredeti szó együttes előfordulásának lekérdezése a keresőlapon (K).
P5	kérdéses	5.2;5.6	A magyar kifejezéskeresés az 5.2 része, de a héber–magyar fráziskülönbség-elemzésnek nincs explicit kérdése az utakban.
P6	olvasó	2.12;2.14	Gyök- és rokonszó-információk a teljes mélységű R3 szó-lapon.
P7	olvasó	4.1;4.2	Vershez kötődő motívumok jelzése és rövid azonosítása az R2 rétegen (a PaRDeS címke kérdéses).
P8	kérdéses	4.3;4.5	Rövid listaként a 4.3 (olvasó R2) része, teljes könyvenkénti bontásban a lexikonlapra (L) tartozik.
P9	olvasó	1.5;4.3	Saját kereszthivatkozások és motívum-kapcsolatok rövid indoklással az R2 rétegen.
P10	kizárandó		Szerkesztői/publikálási egységre vonatkozó metaadat, egyik olvasói út kérdésére sem válaszol.
P11	kérdéses	1.8	A TSK megjelenítése az 1.8 része (R2), de a belső szerkesztői státuszok (beépítve/elutasítva/nyitott) a kutatói lexikonlapra tartoznak.
P11b	olvasó	1.8	Hagyományos/külső kereszthivatkozások (OpenBible) megjelenítése és rangsorolása az R2 panelen.
P12	lexikonlap	4.5	A kutatási leletek külön lapon való tárgyalása meghaladja az olvasó kereteit, a lexikonlap része.
P13	olvasó	2.2;2.9;3.3	Magyar nyelvű szótári jelentések az adott versre érvényes jelentéspont kiemelésével (R1, R2, R3).
P14	olvasó	2.8;3.5	A héber szó LXX-megfelelője és újszövetségi továbbélése az R1 és R2 rétegen.
P15	olvasó	2.4	Az eredeti szó kiejtése az R1 szókártyán.
P16	lexikonlap	4.4;4.5	A tanulmányok szövegében való keresés a lexikonlap (L) funkciója; az olvasóban csak átlépés van (DT1074).
P17	olvasó	3.1;3.2;3.3;3.4;3.5	A vers-nézet (R2) alaplekérdezése, amely összefogja a vers szavankénti és kapcsolati apparátusát.
P18	lexikonlap	4.5	Kifejezetten a motívum-lapon megjelenő elemző blokk a Károli által elfedett lexikai kapcsolatokról.
P19	olvasó	2.16	Hamis magyar párhuzamok jelzése közvetlenül az R1 szókártyán.
P20	kérdéses	1.4	Az 1.4 a régies szavak mai jelentését kéri; az 1908-as és modern revíziók összevetése csak részben fedi ezt.
P21	kérdéses	4.1;4.3	Több motívum találkozása egy versben; jelzésként R2 (olvasó), elemzésként lexikonlap.
P22	kizárandó		A PaRDeS négy értelmezési sávja egyetlen olvasói út kérdései között sem szerepel.
P24	olvasó	2.9;3.3	Jelentésréteg-eltolódás jelzése a szótári pontok között az R2 és R3 rétegen.
P25	lexikonlap	4.5	A hagyományos kereszthivatkozások kutatói elutasításának indoklása a lexikonlapra tartozik, nem az olvasóba.
P26	lexikonlap	4.5	Az LXX-híd tudományos leletként való összevetése a TSK-val kutatói tartalom (lexikonlap).
PD3	olvasó	2.1;2.2;2.3;2.5	Az R1 szókártya alapvető kontextuális adatai az adott versre vetítve.
PD4	kérdéses	5.5	Az 5. út nem említ AI-keresést, de a motívumok fogalmi megtalálását (5.5) szolgálhatja a K rétegen.
Pugras	olvasó	1.2;5.1	Alapvető igehely-navigáció az A0 rétegen.
```

---

### 2. A 47 mockup-elem besorolása (TSV)

```tsv
elem	sors	utak	indok
FM1	marad	1.2;5.1	Alapvető helymeghatározás és könyv/fejezet-navigáció az A0 rétegen.
FM2	kérdéses	1.2;5.1	66 gombos kánon-sáv kis kijelzőn (6.3) és egyszerű A0 alapnézeten (DT1092) zsúfolt; lenyíló menüben viszont maradhat.
FM3	marad	1.2;5.1	Gyors igehely-ugrás, az 1.2 és 5.1 közvetlen megvalósítása.
FM4	marad	5.4	Strong-szám alapú gyorskeresés az 5.4 kérdésre.
FM5	marad	5.2;5.3	Magyar szó és jelentés alapú keresés az 5.2 és 5.3 kérdésekre.
FM6	marad	5.5	Motívum-keresés automatikus kiegészítéssel a keresőlapon (K).
FM7	kérdéses	1.3;5.2	Fejezeten belüli keresés/ugrás az utakon nincs külön nevesítve, de az 1.3-at támogathatja.
FM8	marad	5.2	Szabadszavas keresés a teljes Károli-szövegben (5.2).
FM9	marad	1.2	Fejezetléptetés előre/hátra az A0 alapnézeten.
FM10a	nem kell	3.1;3.8	Globális interlineáris nézet helyett a brief a vers-nézetet és a „kibontott részt” (R2, DT1091) írja elő.
FM10b	nem kell		A többpaneles „Munkaasztal” nézet idegen a réteg-modelltől (A0–R3) és a mobilos olvasástól (6.3).
FM11	marad	6.3	Olvashatóságot támogató alapbeállítás (világos/sötét téma) az A0 rétegen.
FM12	kérdéses		A jogosultság a 7. lépés témája (DT1088), de az apparátus rétegeinek ki/bekapcsolása (DT1092) szükséges.
FM14	nem kell		Felületi meta-elem (számláló/útmutató doboz), egyetlen olvasói kérdésre sem válaszol, terheli az A0 réteget.
FM15	kérdéses	1.5;3.2;3.3;3.5;4.1	Az R2 kapcsolóihoz (jelentéspont, Károli-pár, LXX) jó, de az A0-n sérti a DT1092-t, a „témák” pedig nem definiáltak.
FM16	marad	1.5;4.1	Saját kereszthivatkozás és motívum jelzése a vers mellett (0–1 koppintás, DT1094).
FM17	kérdéses	1.5;1.8;3.1;4.1	A versszámra koppintás (R2) kiváltja; a külön „Témák” gomb nem felel meg egyik útnak sem.
FM18	marad	1.7	Pontos idézés és másolás forrásmegjelöléssel 1 koppintásra (A0).
FM19	marad	2.1;2.2;2.3;2.4;2.5;2.6;2.7;2.8;2.16	Az R1 réteg (szókártya) alapvető interakciós mintája szóra koppintáskor.
FM20	kérdéses	1.5;2.1;3.1;4.1	A „Témák” fül nem szerepel a tervben, és a munkaasztal-szerű panelfülek ütközhetnek az R1/R2/R3 hierarchiával.
FM21	marad	2.9;6.3	Hosszabb szócikkek és listák (R2, R3) áttekinthetőségét és mobilos használatát (6.3) segítő UI-elem.
FM22	marad	1.5;1.8;2.7;2.10;4.3	A paneleken belüli igehelyek kattinthatósága alapvető a továbblépéshez.
FM23	kérdéses	1.2	Hasznos navigációs segédelem (előzmények), de egyik út kérdése sem kéri expliciten.
FM24	kérdéses	1.2	Asztali billentyűparancsok; nem ártanak, de a koppintás-alapú és mobilos (6. út) tervben másodlagosak.
FM25	marad	1.1;6.3	Tipográfiai beállítások a Károli-szöveg (1.1) és a kis kijelző (6.3) olvashatóságához.
FM26	kérdéses	2.7;3.2	Szóelőfordulások kiemelése a fejezetben hasznos, de a kérdések között nincs külön nevesítve.
FM27	nem kell		Jobb szélső előfordulás-sáv (minimap) kis kijelzőn (6.3) nem működik, és az A0 egyszerűségét (DT1092) rontja.
FM28	marad	1.5;1.8;2.10;4.3	Kereszthivatkozások gyors elolvasása helyben (R2, R3) a kontextus elhagyása nélkül.
FM29	marad	1.5;1.8;4.3	A hivatkozott versek szövegének kibontása a kereszthivatkozás-panelen (R2).
FM30	marad	3.1;3.2;3.3;3.4;3.5	Az R2 vers-nézet (és kibontott rész) alapvető megjelenítési módja a három kapcsolóval.
FM31	marad	1.3	A fejezetkalauz (DT1090) közvetlen megvalósítása 1 koppintásra az A0 rétegen.
FM32	marad	3.1;3.2;3.3;3.4;3.5	A vers szavankénti elemzése táblázatos formában az R2 rétegen (különösen jó mobilra az interlineáris helyett).
FM33	marad	1.6	Személyek és helyek (entitások) magyarázó kártyája 1 koppintásra (R1).
FM34	nem kell	1.6	Az A0 alapnézeten alapból nincs chip-sáv (DT1092); a névkártyának (1.6) közvetlenül a névre koppintva kell nyílnia.
FM35	kérdéses	1.9;2.15;3.5	5 oszlopos párhuzamos nézet mobilon (6.3) használhatatlan; az 1.9 (KJV) és 3.5 (LXX) célzott kapcsolót igényel.
FM36	nem kell	2.15	8-tengelyes fazettás KWIC szűrő túlbonyolított kutatói eszköz, egyetlen olvasói kérdés sem kér ilyen mélységű szűrést.
FM37	nem kell	2.15	Az FM36 túlméretezett szűrőrendszerének segédeleme, az olvasóban nincs rá szükség.
FM38	kérdéses	2.7;2.15	Alapvető rendezés (kanonikus vs. Károli-alak szerint) segíti a 2.15-öt, de 6 szempont túlzás.
FM39	nem kell	2.15	4/7/12 szavas KWIC kontextus-állító felesleges mikro-vezérlő; a 2.15 teljes verset vagy fix kontextust kér.
FM40	marad	2.15	A 2.15 kifejezetten kéri az összes előfordulást egymás alatt a Károli-párral és az LXX-szel (R3).
FM41	marad	2.7;2.15	A konkordancia-sorok lenyitása a teljes vers elolvasásához az R3 rétegen.
FM42	marad	2.7;2.15	Hosszú előfordulás-listák fokozatos betöltése/lapozása (R1-ről R3-ra vagy R3-on belül).
FM43	nem kell	4.3;4.5	Motívumok könyvenkénti eloszlása és szűrése a lexikonlapra (L) tartozik, nem az olvasóba (DT1074).
FM44	nem kell	4.5	Motívum-ívdiagram tipikus kutatói lexikonlap-elem (L), az olvasó R2 rétegét túlterheli.
FM45	kérdéses	4.3;4.5	Rövid hivatkozáslistaként indoklással a 4.3 része (R2), de teljes „elemző panelként” a lexikonlapra (L) tartozik.
FM46	nem kell	4.5	A motívumból kizárt jelöltek és indokaik tisztán kutatói apparátus, a lexikonlapra (L) tartozik.
FM47	marad	4.2;4.3	A motívum rövid bemutatása és igehely-chipjei az R2 rétegen a 4.2 és 4.3 megválaszolására.
```
