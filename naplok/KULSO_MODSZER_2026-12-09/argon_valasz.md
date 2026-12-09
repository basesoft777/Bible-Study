<!-- proveniencia: scope=F280 enyhe kör módszerkérdés | forras=OpenRouter google/gemini-4-argon (kért: google/gemini-4-argon), provider=Google | ts=2026-12-09T09-35-18 -->
# Külső modell válasza: az F280 enyhe kör módszerkérdése

**Azonnal vonjátok össze az F280 hátralévő lépéseit egyetlen PR-ba, cseréljétek le a zajos „gyors próba” jelentését a Z19 olvasói helylista gépi mérésére, és az F280 után azonnal a prózai hibákat (122 enyhe hely + 59 Strong-szám) javítsátok, mert a látható hibák kétharmada ott van [K].**

---

### 1. Hol rossz a módszer? (Okok rangsorolva)

**1. A lépésméret és a körítés aránytalansága (A fő időrabló) [K]**
A módszer 38 előre jóváhagyott mondatot (`naplok/F280_jelentes.md`, 1. rész [T]) 8 különálló PR-ra szabdal (`naplok/F280_MINTAIV.md`, „## 11.” [T]). Egyetlen PR átfutási rezsije: gyors próba (~12 perc) + teljes kapu (~50 perc) + független ellenőr + javítókör + CI + merge [T]. Az 1. lépésnél (G1+G9) az érdemi munka 1,5 óra volt, amire rájött 0,9 óra ellenőr-javítókör és az 50 perces teljes kapu (`naplok/F280_jelentes.md`, 3. rész [T]). Ha 8 lépést külön PR-ban visztek végig, csak a gépi kapuk és az ellenőri körök ~10–12 órát égetnek el a 6–8 órás összbecslésből (`F280_ENYHE_KOR_BRIEF.md`, Fejléc [T]), miközben a mondatokat a szerkesztő már egyben jóváhagyta (`F280_ENYHE_KOR_BRIEF.md`, „## 5.” [T]) [K].

**2. Korrupt mérce és vakrepülés (A látszat-kudarc oka) [K]**
A brief előírja, hogy a javulást a Z19 olvasói helylistáján, számmal kell mérni (`F280_ENYHE_KOR_BRIEF.md`, „## 4.” [T]). Ezt senki nem jelentette [T]. Helyette a „gyors próba” számait (31→28, 103→102, 40→33) vitték a szerkesztő elé (`naplok/F280_jelentes.md`, 3. rész [T]). Ennek a 174-es alapvonalnak a 85%-a (59 prózahiba + ~90 hamis riasztás) teljesen immunis a jelenlegi sablonjavításokra [T]. Egy olyan mérőszámot mutattok a szerkesztőnek, ami a terv hibátlan teljesülése esetén is csak 174-ről 152-re (12%-kal) csökkenne [T, K]. Emellett az osztálykapu „ismert” listája sem fogyott (146 → 146, mert 15 törölt sor helyére 15 új zajsort vettek fel, `naplok/F280_jelentes.md`, 3. rész [T]), megsértve a brief elfogadási feltételét (`F280_ENYHE_KOR_BRIEF.md`, „## 4.” [T]) [K].

**3. A javítás tárgya (Rossz sorrend az értékteremtésben) [K]**
A szerkesztő a három próbalapon akar látható javulást (`IRANY.md`, „## Futó szálak” 1. [T]). Jelenleg a generátorkódot és a sablonokat csiszoljátok ~22 látható hibahelyért [T], miközben a három lapon 122 enyhe prózai hibahely (`F280_ENYHE_KOR_BRIEF.md`, „## 2.” [T]) és a HAMART lapon 59 prózai Strong-szám hiba [T] érintetlenül áll. A látható hibák ~89%-át (181 vs. 22) a jelenlegi kör szándékosan kizárja (`F280_ENYHE_KOR_BRIEF.md`, „## 2.” [T]), így a befektetett munkaóra és a lapon érzékelhető tisztulás aránya katasztrofális [K].

**4. Szerepek és folyamat-túlbiztosítás (Rejtett súrlódás) [K]**
- **Az integrátor mulasztása:** A `MUNKAMENET.md` („Az integrátor munkarendje” 1–2. [T]) szerint az integrátor „a szerkesztő szeme” és „az út őre”, aki a becslés 1,5×-esénél megáll. Itt 4,2 óra ment el a 8 lépés első negyedére [T], az integrátor mégsem állította le a PR-onkénti darabolást, és átengedte a rossz mércét a szerkesztőnek [K].
- **Független ellenőr nem-kiadható lapon:** Az `IRANY.md` („## Futó szálak” 1., DT1064 [T]) rögzíti a szerkesztő szavát: a Z16 könnyített zárással megy be, független ellenőr nélkül, mert a lapok nem kiadhatók. Ennek ellenére az F280-ban minden részlépésen független ellenőr fut (`naplok/F280_jelentes.md`, 1., 2., 3. rész [T]), ami lépésenként ~1 órás javítóhurokba kényszeríti az Opus/Sonnet párost apróságokért (pl. sorszám-elírás a jelentésben, `naplok/F280_jelentes.md`, 1. rész 4–5. tétel [T]) [K].
- **Infrastruktúra-súrlódás:** A VPS tokenje nem pusholhat workflow-fájlt (`naplok/F280_jelentes.md`, 1. rész „## A menet” 4. [T]), így a tesztbekötést vissza kellett vonni és átpasszolni az integrátornak [T]. A generátor az első hiányzó névtábla-sornál megáll, ami az ANTROP-001-nél 8 egymás utáni futást igényelt 1 helyett [T].

---

### 2. Az integrátor négy javaslatának bírálata

1. **Új mérce (PR első sora = Z19 helylistából eltűnt hibák száma):** **MÓDOSÍTVA.** Az irány helyes és a briefben eredetileg is ez szerepelt (`F280_ENYHE_KOR_BRIEF.md`, „## 4.” [T]), de nem bízható a session kézi számolására: egyetlen gépi szkriptnek kell kiadnia a Z19 alaplistájából még fennálló és az eltűnt hibák számát [K].
2. **A két zajos detektor szűkítése (~1 session-óra):** **NEM.** Most, amikor a szerkesztő a lassúságot kifogásolja [T], tilos újabb 1 órát kapu-szépítésre költeni, ami 0 látható hibát tüntet el a lapról [K]. A két zajos detektort egyszerűen vegyétek ki a fő összesítésből (vagy némítsátok el őket a jelentésben) 5 perc alatt [K].
3. **A hátralévő 3–7. lépés egy körben (egy ág, végén 1× teljes kapu és 1× ellenőr):** **IGEN.** Ez takarítja meg a legtöbb üresjáratot: 4×50 perc kapufutást és 4×~1 óra ellenőri javítóhurkot (~6–7 munkaórát) vág le azonnal, miközben a mondatok már jóvá vannak hagyva (`naplok/F280_jelentes.md`, 1. rész [T]) [K].
4. **A próza 122 helye és a HAMART prózahibái külön kérdés, utána:** **MÓDOSÍTVA.** Nem „külön kérdés”, hanem az F280 összevont PR-ja utáni **azonnali, kötelező következő lépés** [K]. Amíg ez a ~181 hibahely a lapon van [T], a szerkesztő soha nem fogja elfogadhatónak látni a lapok minőségét [K].

---

### 3. Mit tennék másként? (Gépi mechanizmusok és elhagyandó terhek)

**Bevezetendő gépi mechanizmusok (session-jóindulattól független):**
1. **Kanonikus Z19-mérőkapu (`merce_z19.py`):** A Z19 olvasói helylista minden tételéhez rendeljetek egy egyszerű szöveges/regex keresőmintát (amely a hibás szövegrészt vagy a jóváhagyott új mondatot ellenőrzi a generált markdownban) [K]. A `push_elott.py` (és a gyors próba) első kimeneti sora kötelezően ez legyen: `Z19 LÁTHATÓ HIBÁK (TEREMT / HAMART / ISTENTISZT): X -> Y (eltűnt: Z)` [K]. Ha a PR nem csökkenti a számot (és nem `ci-fix` címkéjű), a kapu megbukik [K].
2. **Ismert-lista növekedési tilalom (`sablon_osztalykapu_ismert.tsv`):** A `push_elott.py` egyszerű sorszám- és diff-ellenőrzéssel buktassa el a futást, ha az `ismert.tsv`-be új sor kerül [K]. Ez gépi úton kikényszeríti a brief szabályát („az ismert-lista csak fogy”, `F280_ENYHE_KOR_BRIEF.md`, „## 4.” [T]), megakadályozva a G1+G9-nél történt 15/15-ös csere-trükköt (`naplok/F280_jelentes.md`, 3. rész [T]) [K].
3. **Gyűjtő-validáció a bemeneten:** A generátor ne az első hiányzó névtábla-sornál dobjon kivételt [T], hanem egy 5 soros elő-ellenőrző gyűjtse össze az *összes* hiányzó kulcsot egy futásban, és egyszerre írja ki őket [K].

**Amit azonnal elhagynék a mostani rendből:**
1. **A PR-onkénti darabolást jóváhagyott mintaív után:** Ha a szerkesztő egy mintaívet egyben jóváhagyott (`F280_ENYHE_KOR_BRIEF.md`, „## 5.” [T]), a végrehajtás egyetlen ág és egyetlen PR [K].
2. **A köztes teljes kapukat és független ellenőröket:** Lépésközben kizárólag a célzott pytest (pl. `teszt_f280_g1.py`, néhány másodperc) és a sablon-osztálykapu (lapgenerálás nélkül, `IRANY.md`, Tizenegyedik kivétel [T]) futhat [K]. A 12 perces gyors próba csak egyszer, a kódolás végén; az 50 perces teljes kapu és a független ellenőr csak a teljes F280 legvégén egyszer [K].
3. **A jelentés-szépítő javítóköröket:** A független ellenőr (DT919) csak kód-, adat- vagy lap-hibát jelenthet blokkoló `ELTÉRÉS`-ként; napló- és brief-adminisztrációs elírásokért (`naplok/F280_jelentes.md`, 1. rész 2–5. tétel, 2. rész 3., 5. tétel [T]) tilos újabb kódíró és kapufuttató kört indítani [K].

---

### 4. Javasolt végrehajtási terv (Legfeljebb 5 lépés)

| # | Lépés | Ár (session-óra) | Várható eredmény (eltűnő látható hibahely a 3 lapon) |
|---|---|---|---|
| **1.** | **A futó G2 (2. lépés) lezárása és a kanonikus Z19-számláló bekötése:** A már kapun futó G2 PR beolvasztása; a két zajos detektor leválasztása a főszámról; a Z19 helylista-ellenőrző szkript bekötése a `push_elott.py` első sorába. | **0,5 óra** | **~5–6 hibahely eltűnik** (a G2 7 tételéből; plusz ~90 hamis riasztás kikerül a jelentett számból) [K]. |
| **2.** | **Az F280 maradékának (3–7. lépés + G10/HF56 adatlépések) összevont végrehajtása:** Egyetlen ágon, okcsoportonkénti commitokkal, közben csak másodperces modul-tesztekkel. A legvégén 1× gyors próba, 1× teljes kapu, 1× független ellenőr, 1× merge (`naplok/F280_MINTAIV.md`, „## 11.” alapján). | **2,5 – 3,0 óra** | **~15–17 hibahely eltűnik** (a 62 nem-prózai hibafajta maradéka a három lapon lenullázódik) [T, K]. |
| **3.** | **A HAMART-001 59 prózai Strong-szám hibájának gépi/táblás tisztítása:** A kézi prózában maradt nyers Strong-számok (59 előfordulás [T]) kötegelt cseréje a meglévő szótári megjelenítő/névtábla alapján, egyetlen PR-ban. | **1,0 – 1,5 óra** | **59 hibahely eltűnik** (a HAMART lap fő hibacsoportja egyszerre tisztul) [T, K]. |
| **4.** | **A próza 122 enyhe helyének kötegelt javítása:** A Z19 helylistában már azonosított 122 prózai hibahely (`F280_ENYHE_KOR_BRIEF.md`, „## 2.” [T]) javítási mintaívének legenerálása egy körben → szerkesztői jóváhagyás → beemelés egyetlen PR-ban. | **2,0 – 2,5 óra** | **122 hibahely eltűnik** (a három próbalap összes ismert enyhe prózai hibája) [T, K]. |

**Összesen:** **6,0 – 7,5 session-óra** alatt **~200 látható hibahely** tűnik el a három lapról (óránként ~27–33 valódi, lapon látható hiba), szemben a jelenlegi módszerrel, amely 4,2 óra alatt ~11-et tüntetett el [T, K].
