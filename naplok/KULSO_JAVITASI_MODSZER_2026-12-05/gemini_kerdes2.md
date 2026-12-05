<!-- proveniencia: scope=miért bonyolult, rossz technológia-e a generátor | forras=OpenRouter google/gemini-4-hydrogen (kért: google/gemini-4-hydrogen), provider=Google | ts=2026-12-05T21-27-18 -->
# Kérdés: miért ilyen bonyolult, és rossz választás volt-e a generátor

Az adatból való generálás elve helyes, de a megvalósítás – 127 modulból és egy 1060 soros sablontáblából magyar prózát gyártani a régi lap betű szerinti reprodukálásáért – rossz architekturális és szövegminőségi döntés volt.

### 1. Miért ilyen bonyolult a javítás? (Feladat természete vs. saját választás)

**[Tény]** Az új generátor 127 modulból és egy 1060 soros sablontáblából áll; egy lap újragenerálása tesztekkel kb. 50 perc; az AI-sessionök 300 ezer tokennél cserélnek (legutóbb egy nap alatt 9 váltás történt); a 33 új sablonmondatból 12 a kész lapon hibásnak bizonyult (a mondatlistán nem látszott), és két régi hibafajta visszatért.

**[Következtetés]** A bonyolultságnak legfeljebb 20–30%-a fakad a feladat természetéből (a magyar névszói/számnév-egyeztetés, ragozás és a szigorú hivatkozási fegyelem valóban kényes). A probléma **70–80%-a a saját választásotok következménye**, három okból:
1. **Szétaprózott, AI-ellenes architektúra:** A 10 153 soros monolitot 127 modulra és egy külső sablontáblára szedték szét. Ezt a szétosztott logikát egy 300 ezer tokenes AI-session nem látja át egyszerre. A napi 9 átadás-átvételnél elkerülhetetlen a kontextusvesztés – ezért térnek vissza a régi hibafajták.
2. **Működésképtelen visszacsatolási hurok:** Az 50 perces generálási-tesztelési ciklus megöli az iterációt. Az AI-sessionök gyakorlatilag vakon vagy részadatokból javítanak, így csak utólag, az emberi átolvasáskor derül ki, hogy az új mondat a környezetében hibás.
3. **Kontextus nélküli szövegépítés:** A mondatok izolált, táblázatos kezelése elszakítja a prózát a bekezdés-szintű koherenciától; ez magyarázza a hibák magas, 53%-os sablonszöveg-arányát.

---

### 2. Rossz technológia volt-e? Mi lett volna jobb?

**[Tény]** A kanonikus adatokat TSV-táblák tartalmazzák, a lexikonlap ennek generált nézete (kézi szerkesztése tilos), az értelmező próza kézi forrásfájlba kerül. Most 3 lap készül, később sok motívum következik. Az új generátor első célja a régi jóváhagyott lap betű szerinti visszaadása és a belső mezők szűrése volt; ennek ellenére a 112 generátorhibából 30% a közös hely hiánya, 17% pedig nyers bemenet szivárgása lett.

**[Következtetés]**
- **(a) Az adatból való generálás elve: Jó döntés.** Sok motívum skáláján a kereszthivatkozások és számadatok konzisztenciáját csak az „egyetlen igazságforrás” (TSV) és a nézetek gépi előállítása garantálja.
- **(b) A megvalósítás módja: Rossz döntés.** A régi lap betű szerinti másolása („golden master” kényszer) rossz célkitűzés volt: konzerválta az előző, toldozott rendszer szövegstruktúráját, és megakadályozta egy tiszta belső adatmodell kialakítását (innen a 17% nyers bemenet-szivárgás és a 30% strukturális hiány). Emellett magyar nyelven számadatokból több száz sablonmondattal folyószöveget összerakni törékeny, és szükségszerűen mesterkélt „sablonmagyar” prózát szül.

**Mi lett volna jobb választás?**
1. **Kevesebb generált mondat, több táblázat:** A statisztikai tényeket („2 görög szócsalád, ebből 1…”) fölösleges erőltetett összekötő mondatokká fűzni; egy 1 300 soros lexikonlapnál a strukturált táblázat vagy tömör adatblokk áttekinthetőbb és hibamentes.
2. **Szigorú ViewModel + egyszerű sablonmotor:** A TSV-adatokat egyetlen, típusos köztes adatmodellbe kellett volna szűrni (ami technikailag lehetetlenné teszi a nyers belső mezők kijutását), majd egy szabványos sablonmotorral (pl. Jinja2) megjeleníteni, 127 modul helyett tiszta adat-nézet rétegekkel.
3. **Hibrid próza:** A gép csak tényblokkokat és táblákat generáljon; ha valóban kell összekötő próza, azt írja meg az AI kézi forrásba az értelmező szöveghez hasonlóan, hagyja jóvá a szerkesztő, és egy gyors ellenőrző szkript csak azt validálja, hogy a szövegben szereplő számok egyeznek a TSV-vel.

---

### 3. Irányváltás vagy a generátor javítása?

**[Tény]** A TEREMT-001 lapon 112-ből még 50 generátorhiba él. A mai döntés (mondatforrás-naplózás, teljes leltár, helyben átolvasás, gépi kapuk) becsült igénye 15–30 session-óra.

**[Következtetés]**
- **A mostani 3 lapra még NE cseréljétek le a rendszert, hanem vigyétek végig a mai tervet – de szigorú módosítással.** Egy tiszta új generátor (ViewModel + egyszerű sablonmotor + táblásított szövegcsökkentés) megépítése és a 3 lapra való beüzemelése reálisan **45–70 session-órát** vinne el. A mai döntés irányvonala (forráskövetés + hibafajtánkénti gépi kapu) logikus tűzoltás a 3 lap lezárásához.
- **Kockázat a becslésben:** Ha a javítás közben továbbra is 50 perces ciklusokkal dolgoztok, a 15–30 óra irreálisan optimista; a regressziók miatt könnyen 40–50 órára csúszik. Az első lépésben kötelező másodperces, izolált egységteszteket építeni a mondatfajták köré, hogy ne a 50 perces futás végén derüljön ki a hiba.
- **Irányváltási pont (Stop-loss):** Húzzatok kemény határt **20 session-óránál**, illetve a **2. motívumlap legenerálásánál**. Ha 20 óra után a TEREMT-001 hibaszáma nem csökken stabilan egy számjegyűre, ha újabb régi hibafajták térnek vissza, vagy ha a 2. lapnál is tucatnyi új mondathiba ugrik elő: **azonnal álljatok le a javítással**. A „sok motívum” fázis előtt ebben az esetben már olcsóbb és biztonságosabb a váltás egy lecsupaszított, táblázat-domináns, ViewModel + Jinja2 alapú generátorra (45–70 session-óra), elengedve a régi lap betű szerinti reprodukálását.
