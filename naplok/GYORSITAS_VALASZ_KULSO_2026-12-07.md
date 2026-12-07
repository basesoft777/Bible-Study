# Külső modellek válaszai a gyorsítási kérdésre (2026-12-07)

## OpenAI — openai/gpt-6.2-astra-pro (kért: openai/gpt-6.2-astra-pro)
token: be 9122, ki 2774; költség: 0.17506 USD; előbb sikertelen: []

**A három próbalap kiadásához gyökérokonként javítanék, de továbbra is látható hibahelyenként fogadnám el az eredményt.** Első csomag a kb. 13 generátoros S1-hely; utána az enyhébb kör. A 23 súlyos prózahelynek és a 4 súlyos adathibának már most legyen külön gazdája: a generátoros PR elfogadása nem azonos a kiadás elfogadásával.

### A három legjobb gyorsítás

| Lépés | Becsült nyereség és ár | Visszaesési kockázat és védelem |
|---|---|---|
| **1. Egy javítási egység = egy közös ok, nem egy hibafajta.** Az enyhébb körben például a 9 néveltérésnél a magyarázat ugyanabból az oszlopleíróból vegye a nevet, mint a táblafej. | A saját becsléseitek szerint **21–27 helyett 9–12 aktív óra**, azaz 9–18 óra nyereség. Ár: az ok → sablonsor → érintett hely megfeleltetés ellenőrzése; az adatjavítást külön kell kezelni. | A közös módosítás korábban jó sorokat is elronthat. A három teljes lap diffjében az előre felsorolt helyeken **kívüli** változásokat is ellenőrizzétek. |
| **2. Egy paraméterezett kimeneti kapu okonként, külön teszteset minden javított fajtára.** A 12 egyeztetési fajtához ne 12 ellenőrzőprogram készüljön. A kész Markdownon ellenőrizzétek a mondatalakot; a három lapon hiányzó 0/1/több ágat kis tesztbemenettel állítsátok elő. | Ha az első közös kapu után az egyeztetésnél és a 9 néveltérésnél a további 19 eset egyenként csak 5 perccel olcsóbb, az **kb. 1,6 óra bruttó**. Ár: a közös tesztsegéd megírása; ezt az első csoporton mérjétek. | A túl általános állítás hamisan zöld lehet. Minden eset bukjon a régi, és menjen át az új kimeneten; a várt értéket ne a hibásnak vélt megjelenítő számítsa. |
| **3. Egyszeri mondatdöntés, közös gyors próba és diff.** A szerkesztő előre a tényleges értékekkel kitöltött változatokat hagyja jóvá. Két szál külön modulon dolgozhat; az összeillesztett csomaghoz egyetlen háromlapos futás készüljön. | Egy, a 3. körhöz hasonló visszavonás elkerülése **több mint 1 aktív órát** érhet. Ár: előzetes mintázás és szerkesztői döntés. Az összevont futások nyeresége főleg átfutási idő. | Ne legyen óriáscsomag: okonként külön commit, hogy egy váratlan diff elkülöníthető legyen. |

Ezek **nem összeadható** becslések: a közös kapu megtakarítása részben már benne lehet a 9–12 órában. A táblacserét most kihagynám: 6–10 óráért csak 23 helyet szüntetne meg.

### Mit vonnék össze?

A külön jelentést váltsa ki a PR-ban az érintett helyek listája, a jóváhagyott minta, a diff és a kapueredmény. Az integrátor és a friss szemű ellenőr ugyanazt a generált példányt nézze, ne generáljon újra. S1-nél maradjon független **tartalmi** ellenőrzés: a nyelvtanilag jó, de hamis állítást a sablonkapu nem fogja meg.

A 18 és 60 perces kapukról **ne az időtartam alapján döntsetek**. Ha a 60 perces futás bizonyíthatóan tartalmazza ugyanazt az 501 tesztet ugyanolyan környezetben, ugyanazon a végső commiton a külön 18 perces ismétlés elhagyható. Addig maradjon mindkettő; fejlesztés közben célzott teszt, merge előtt teljes lefedettség és változatlan visszaesés-kapu. A várakozási perc nem automatikusan munkaidő-megtakarítás.

### Szerkezeti megoldás

Bevett minta a **típusos köztes reprezentáció és korlátozott nyelvi realizáló**. A szám és a mondatág ugyanabból a gyűjteményből származzon; a névelőt a megjelenített alakhoz válassza a realizáló; belső azonosító ne legyen szövegként kiírható. A pontszám és magyarázata ugyanarra a típusos mércére hivatkozzon. Ez a *szétcsúszást* kizárhatja, a közösen használt, de eleve rosszul kiválasztott mércét nem: ahhoz független várt eredmény kell.

Kiadás előtt csak egy érintett sabloncsaládon próbálnám ki. **Tervezési keret, nem mért adat:** 10–20 soros pilotra 1–2 munkanap; 300 sorra, soronként 10–20 perc migrációval és ellenőrzéssel, további nagyságrendileg 50–100 óra. A teljes átállásról a pilot után döntsetek, ne tegyétek a mostani kiadás feltételévé.

## Google — google/gemini-4-neon (kért: google/gemini-4-neon)
token: be 1653, ki 5488; költség: 0.087279 USD; előbb sikertelen: []

### 1. A három leghatékonyabb gyorsító lépés

1. **Sablonmotor-szintű gyökérok-javítás + univerzális kimeneti linter (táblacsere helyett)**
   A 62 enyhe fajta fele 3–4 motorhibából fakad (12 egyeztetés, 7 névelő, 9 oszlop-/táblanév, kód-kiszivárgás). A táblacsere (6–10 óra / 23 hely) rossz megtérülésű; ehelyett a `megjelenítés` rétegben kell javítani: kötelező 0/1/N sablon-validátor, automatikus `a/az` névelő-illesztés, központi oszlopnév-regiszter, és egyetlen kimeneti linter (belső kód, Strong-szám, nyelvhelyességi minták) a 62 egyedi kapu helyett.
   - **Megtakarítás:** 5–7 munkaóra (a 9–12 órás enyhe kör 4–5 órára csökken).
   - **Ár:** 2–3 munkaóra motor- és linter-fejlesztés.
   - **Kockázat:** Közepes – az automatikus névelőnél előfordulhat ritka kivétel (mozaikszók, idegen szavak). A 3 próbalap diffje azonnal kiszűri, visszaesés-kockázat alacsony.

2. **Aranypéldány-diff (snapshot) a 3 próbalapra + előnézeti szkript a szerkesztőnek**
   A 3 generált Markdown-lap verziókövetett `git diff`-je kiváltja a szöveges jelentések írását és a legtöbb egyedi kaput. Új vagy átírt mondatnál egy apró előnézeti szkript kinyomtatja a 0/1/N mintákat a szerkesztőnek kódolás előtt, megelőzve a 3. körhöz hasonló visszavonásokat.
   - **Megtakarítás:** 2–3 munkaóra (az 1,0 órás körönkénti fix rezsi felét-kétharmadát elviszi).
   - **Ár:** ~0,5 munkaóra (normalizált diff + sablon-előnézet).
   - **Kockázat:** Alacsony – ha a lapokban van nem determinisztikus elem (pl. időbélyeg), azt a diff előtt ki kell szűrni.

3. **Kötegelés 4 nagy körbe + gyors render-unit-tesztek**
   A 13 súlyos hely menjen 1 körben, a 24 enyhe gyökérok max. 3 tematikus kötegben (1: motor/névelő/egyeztetés, 2: metaadat-nevek/kereszthivatkozások, 3: 12 egyedi). Az olcsóbb kódoló modell fejlesztés közben csak mp-es unit-teszteket futtasson a sablonmotorra, ne a teljes `lapgen`-t (ami RAM-korlát miatt sorosít).
   - **Megtakarítás:** 2–3 munkaóra (kevesebb kontextusépítés és integrációs kör).
   - **Ár:** ~0,5 óra a sablonmotor leválasztott tesztkeretére.
   - **Kockázat:** Alacsony–közepes – nagy PR-nél nehezebb a részleges visszavonás; kötegenként okcsoportonkénti külön commitokkal kezelhető.

---

### 2. Elhagyható vagy összevonható lépések (visszaesés-védelem megtartásával)

- **60 perces VPS push-kapu:** *Ritkítandó.* Ne menjen minden kör/PR előtt. Elég éjszakánként vagy mérföldkő-merge előtt (a 13 súlyos után, illetve az enyhe kötegek végén), ha a 4 perces CI + a 3 próbalap diffje zöld.
- **18 perces tesztsor (501 teszt):** *Kettébontandó.* 501 teszt csak azért 18 perc, mert nehéz integrációs/fájlgeneráló eseteket tartalmaz. Válasszátok le a gyors unit-teszteket (<30 mp) lokális fejlesztéshez; a lassú rész menjen CI-n vagy merge-kor.
- **Hibafajtánkénti új kapu:** *S2–S4 hibáknál elhagyandó.* Egyedi kapu csak a maradék 13 S1 (tartalmi/logikai ellentmondás) hibához kell. Enyhe hibáknál a **hibaosztály-szintű linter** + a **3 próbalap snapshot-diffje** erősebb védelmet ad (minden jövőbeli lapra is hat), töredék kóddal.
- **Opus által írt jelentés:** *Elhagyandó.* A `git diff` a 3 próbalapon + egy automatikus 5 soros kapu-összesítő pontosabb az integrátornak, és 0 perc modellidő.
- **Független ellenőr (friss kontextus):** *Szűkítendő.* Csak S1 (számítási/logikai) javításoknál maradjon. S2–S4 sablon- és névelőjavításoknál a snapshot-diff és az integrátor áttekintése mellett tiszta többletmunka.

---

### 3. Bevett NLG-technikák a hibaosztályok szerkezeti kizárására

Igen, négy klasszikus szöveggenerálási minta együttesen, fajtánkénti foltozás nélkül zárja ki ezeket – nem csak a 3 próbalapon, hanem a teljes korpuszon:

1. **Típusos nézetmodell (ViewModel) a `számítás` és `megjelenítés` között:** A táblázat és a magyarázó mondat ugyanabból a lezárt objektumból dolgozzon. A szám–mondat összhangot és a hivatkozott pontszám helyességét a ViewModel-konstruktor **invariánsokkal (assert)** garantálja még sablonkitöltés előtt. Belső kód ne kerülhessen nyers stringként a kontextusba (csak formázott, megjeleníthető típusok).
2. **Központi séma-regiszter a tábla-/oszlopnevekhez:** A sablonokban ne beégetett szövegként szerepeljen oszlop- vagy táblanév, hanem kulcsként (`{label:oszlop_id}`), így a magyarázat és a táblafejléc elcsúszása (9 fajta, 17 hely) szerkezetileg lehetetlen.
3. **Betöltéskori sablon-validátor (lint a 300+ TSV-sorra):** Minden számlálót tartalmazó sablonsornál kötelezővé teszi a `0 / 1 / N` változatot és a helyőrzők típusellenőrzését. Hiányzó ág esetén a generátor el sem indul.
4. **Felszíni realizátor (Surface Realizer) + kimeneti szerződés:** Központi posztprocesszor a render végén, amely kezeli a magyar `a/az` névelő-illesztést (kivételszótárral), és lebuktatja a kiszivárgó belső kódokat, Strong-számokat vagy kitöltetlen mezőket.

**Bevezetési költség (~300 sablonsorra):**
- Sablon-validátor + `a/az` realizátor + kimeneti linter: **2–3 munkaóra**.
- Oszlopnév-regiszter és ViewModel-invariánsok bekötése az érintett (~40–60) magyarázó sablonra és számítási pontra: **2–3 munkaóra**.
- **Összesen 4–6 munkaóra** – olcsóbb, mint a 62 fajta okcsoportos foltozása (9–12 óra), és végleg lezárja ezeket a hibaosztályokat a többi lexikonlapon is.
