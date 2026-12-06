# A generátor javítási módszere — a három tanácsadó összevetése (2026-12-05)

*Az integrátor (local_c5bcb922) írta. Források: `naplok/FABLE_VALASZ_JAVITASI_MODSZER_2026-12-05.md` (Fable 5.2, repót olvasott), `sol_kimenet.md` (GPT-6 Sol, OpenAI) és `gemini_kimenet.md` (Gemini 4 Hydrogen, Google) ebben a mappában. A két külső modell előbb a Fable-javaslat nélkül, vakon válaszolt, utána bírálta azt. Költség: 0,22 USD (`naplo.tsv`). A Gemini vak válasza a 2. kérdésnél csonka (elfogyott a kimeneti keret), a rangsoroló táblája és a bírálata teljes. Javaslat, nem döntés.*

## Amiben mindhárom egyetért
1. **A gyökér:** a kész lap mondatáról nem olvasható vissza, melyik sablonból, milyen értékkel jött; ezért a javító a listán, az olvasó a lapon dolgozik, és minden kör új hibát talál.
2. **A javítás:** a generátor jegyezze fel minden kiírt mondat forrását (sablonkulcs, értékek, hely); ebből teljes mondatfajta-leltár készül a három lapról, nem az észrevett hibák listája.
3. **Hibafajtánkénti javítás, gépi kapuval a kész lapon,** a ma kihagyott három szakaszra (Tartalomjegyzék, Jelmagyarázat, Kolofon) is.
4. **Adatról állító mondat** („minden”, „csak”) csak akkor jelenhet meg, ha a szám igazolja.
5. **A Z16 bemegy,** de nem kiadható lapként; a (2) csomag már a leltárral indul.
6. **Kész eszköz** (helyesírás-ellenőrző, LanguageTool) a mai hibafajtákat nem váltja ki; a helyfüggő értelmi hibát a helyén olvasó független olvasó fogja meg.

## Amiben eltérnek, és a javasolt feloldás
| Kérdés | Fable | Sol | Gemini | Javasolt feloldás |
|---|---|---|---|---|
| Ami egyszer rendben volt, többé nem kell olvasni | igen | **nem**: sablon- vagy szomszédváltozás újranyitja | igen | Sol: a jóváhagyás változásig érvényes, a végén teljes lapolvasás |
| A forrásnyom helye | a sablonhívásnál | **a végső szöveghez kötve** (felülírt, elmaradó mondat is) | a hívásnál nem biztos, hogy elég | Sol: a végső kimenethez kötve, és ezt próba igazolja |
| Gyors próba | határérték-próba generálás nélkül | kiegészítő, nem pótolja a generálást | **gyors ellenőrzés a már kész lapon az 50 perces kör előtt**; A és B egy körben | mindkettő: gyors ellenőrzés a kész lapon, egy kör megspórolva |
| Arany mintalap | nem kell | **néhány jóváhagyott laprész igen** | nem kell | a szerkesztő dönti el, ha a javaslat előkerül |
| Hiányzó elem | — | érvényességi szabály a jóváhagyásra | **súlyossági szűrő** (mi akadályozza a kiadást, mi mehet később); szabály a túlterhelt sablon kettébontására | mindkettő bekerül |
| Ár | 6–7 session, 15–21 session-óra, 5–6 kör, 2–3 nap | 9–18 session, 19–30 session-óra, 3–5 kör | 7–11 session, 12–19 session-óra, 3–5 kör | **15–30 session-óra, 4–5 kör**; a „2–3 nap” mindkét külső modell szerint optimista |

## Az összevont javaslat a szerkesztőnek
A Z16 a 9. gazda javítása után, a végleges állapot zöld kapuival és független ellenőrzésével bemegy, nem kiadható lapként. Utána a generátor feljegyzi minden mondat forrását; ebből teljes leltár készül; egy friss olvasó egyszer a helyén végigolvassa, a hibákat súlyosság szerint sorolja; a javítás hibafajtánként megy, gépi kapuval, amely gyorsan, generálás nélkül is fut a kész lapon; a jóváhagyott mondat változásig érvényes; a végén teljes lapolvasás és záró mérés külön sessionnel. Az ANTROP-001-nél ugyanez: csak az új mondatfajtákat kell olvasni.

**A szerkesztő szava kell:** két korábbi döntést hoz előre (a mondatforrás jelölése a lezárás után; új kapu a próbalapig szünetel; `IRANY.md` 1. pont és „Futó szálak”).

## Második kérdés: miért ilyen bonyolult, és rossz választás volt-e a generátor (`sol_kerdes2.md`, `gemini_kerdes2.md`)
*A szerkesztő, 2026-12-05: „külső modellek szerint ez miért ilyen bonyolult ? a generátor volt a részünkről egy rosszul megválasztott "technológia"?”. Egy kör, 0,07 USD.*
- **Egyetértés:** az elv (a lap adatból generálódik, kézzel nem szerkeszthető) jó; a megvalósítás két pontja rossz volt: túl sok, számokból összerakott generált magyar mondat, és első célként a régi lap betű szerinti visszaadása (F218 brief „Ad” sora), amely a régi lap megfogalmazását konzerválta.
- **Most nem váltanának:** a mai döntés (DT1053) végigviendő; váltás ára Sol szerint 40–100+, Gemini szerint 45–70 session-óra.
- **Új javaslatok (a szerkesztő elé):** (Sol) az ismétlődően hibás, csak számokat felmondó mondatfajta táblára vagy rövid ténycímkére cserélhető (a generátor feladatának szűkítése); (Gemini) megállási pont: 20 session-óránál vagy a második lapnál mérés, és ha a hibák nem fogynak stabilan, irányváltás egy táblás, kevés mondatos generátorra.
- **Óvatosan kezelendő:** a Gemini „70–80% a saját választás” aránya becslés, mérés nélkül; a „17% nyers bemenet” nem belső mező szivárgása, hanem nyers adatérték a lapon.

## Harmadik kérdés: a két gyártó kódolásra szánt csúcsmodellje, a generátor kódjával (`astra_kerdes3.md`, `codex_kerdes3.md`, `argon_kerdes3.md`)
*A szerkesztő, 2026-12-05: „kérdezzük meg a problémáról a google és az opeai kódolásra szánt "zászlóshajó" modeljeit”. GPT-6.2 Astra, GPT-5.3-Codex (OpenAI), Gemini 4 Argon (Google); melléklet: modultérkép, `szoveg.py`, `bemenet/nyelv.py`, a sablontábla eleje, a Z15 mérés, a Z16 átolvasás. 1,14 USD. Szúrópróba: a Z15 szerint egy lapgenerálás 41 mp (igazolva, Z15:25); az Argon sorszámai a `szoveg.py`-ban pontatlanok (az `_osszevon` az 572. sorban áll, nem a 318.-ban).*
- **Egyetértés (mind a három):** az elv jó; a megvalósítás hibája a sok, számokból összerakott mondat és a betű szerinti visszaadás mint első cél; a ma eldöntött módszer jó irány. A szerkezeti ok a kódban: a beágyazott sablonok egyesítésekor (`_osszevon`) a mondat határa és a kulcsa elvész, a kiírt szöveg tartományai csak a fajtát őrzik, és ugyanaz a kulcscsalád több lapszakaszba ír.
- **A forrásnyom helye:** a sablonhívásnál (`Sablonok.__call__`, `sablon()`) a `Lathato` mellé kötött nyom, a végső pozíció a lapíróban (`md/iro`), mellékfájlba; a lap nem változhat (bájtra azonos kimenet kapuval).
- **Gyors próba:** a lapgenerálás maga 41 mp; az 50 perc a tesztsoré. Egy gyors, három lapot egy folyamatban generáló és csak a kész szövegen futó kapu kb. 1,5–2 perc (Argon), a teljes tesztsor csak kötegelt javítás és kiadás előtt.
- **Kiegészítések:** a leltár a három lap egyesített nyomából; a meg nem jelenő, de várt mondatok külön listán; a jóváhagyás a szöveghez, a környezethez és az állítást igazoló adathoz kötve; minden kapuhoz ismerten rossz és helyes példa.
- **A két nyitott javaslat:** (a) táblára cserélés: mind a három igen (az Astra: szelektíven, az indoklás és az értelmezés ne váljon kóddá); (b) megállási pont: mind a három igen, előre rögzített mércével; az Argon szerint bukás esetén sem új generátor kell, hanem a megjelenítő réteg egyszerűsítése helyben (kb. 15–20 session-óra), a bemeneti és számítási réteg és a szivárgásvédelem megmarad.
- **Kiadható lap:** Codex: TEREMT-001-jelölt 16–20 session-óra után; Astra: TEREMT-001 optimista esetben a 26–30. órában, a három lapra nincs védhető 30 órás ígéret; Argon: TEREMT és HAMART a 20., mindhárom a 30. órában (ezt optimistának tartom).

## Negyedik kérdés: hogyan ne essen szét a koordináció a javítás alatt (`astra_kerdes4.md`, `codex_kerdes4.md`, `argon_kerdes4.md`)
*A szerkesztő, 2026-12-05 kb. 22:3x: „arra javaslat hogy mindeközben ne essen szét a koordináció”, pontosítva: „a külső modelektől”. Ugyanaz a három modell (`kerdes4.py`); melléklet: az irány-lap, az integrátor munkarendje, a „Két gép”, a tervlépés-tábla 241-es szála, egy integrátor- és egy gazda-átadó, a gazdáknak szóló döntésfájl eleje és utolsó szakasza; bírálatra az előd integrátor négy pontja. 0,57 USD. Szúrópróba: a tervtábla 241-es szála a Z15-nél áll (igazolva); a `MUNKAMENET.md` „Két gép” pontja „repón kívüli jegyzet nincs” (igazolva, a VPS-sessionre szól), a `CSAPDAK.md` a VPS-jegyzetet „átmenet, nem szabály”-nak mondja; a 8. gazda-átadó #75-ös nyitott kérdése igazolva. Elavult: az Argon 1. lépése a #1028-at még be nem olvasztottnak veszi (bent, 0117e3a1).*
- **Egyetértés (mind a három):** a legnagyobb kockázat, hogy nincs egy hiteles hely: a tervtábla a Z15-nél áll, a gazdák döntései egy repón kívüli, kézzel másolt fájlban élnek, az átadók láncban öröklik az utasítást. Az Astra szerint a legveszélyesebb eset: a következő gazda kifogástalanul végrehajt egy már visszavont megbízást (a 8. átadó még külön PR-nak írja a (2) csomagot, a későbbi döntés ezt tiltja), és a zöld CI ezt nem veszi észre.
- **Az előd négy pontja:** (1) a lépések a tervtáblába — mind a három igen (a Z16-ot is fel kell venni; az Argon: mércével és bemeneti fájllal; a két nyitott javaslat „döntésre vár” tételként, nem elfogadottként). (2) Döntések a repóban, a repón kívüli fájl, az scp és az md5 megszűnik — mind a három igen; a döntés szövege egy helyen (Astra); az Argon szerint ne a gazda ágára commitoljon az integrátor, mert ütközik a gazda pushával. (3) Egy generátor-író — igen; a Codex gépi zárat kér, az Astra szerint a készenléti utód is foglal egy helyet a kettőből. (4) A PR első sora igen, gépi kapuval; **a napi irány-lap-sor mind a háromnál nem**: az irány-lap már túlterhelt (egy bekezdése kb. 5 000 bájt, nyolc kivétellel); az állapot a tervtáblából előállított nézet legyen.
- **Kiegészítések:** a gazda kérdése a repóban, azonosítóval és „blokkolt” állapottal, hogy egy elveszett értesítés ne tüntesse el (Astra; az Argonnál nyitott-kérdés-tábla); a megállási pont mércéje előre (Astra: a 20. óránál minden kiírt mondatnak van nyoma, és legalább egy súlyos hibafajta minden előfordulása javult a három lapon, új súlyos hiba nélkül; ez folytatási küszöb, nem kiadási engedély); egy valódi átadás próbája: a következő gazda chat és külső jegyzet nélkül, a repóból azonosítja a lépését (Astra); az irány-lap karcsúsítása (Codex, Argon); egyetlen, felülíródó átadó a számozott lánc helyett (Argon).
- **Ár (csak a koordináció, a generátorjavítás nélkül):** Astra 2,75–5,5, Codex 8–12,5, Argon kb. 3,5 session-óra (a saját 1–3. lépése). Az Astra: az első átadási próba után ebben a menetben ne épüljön több koordinációs eszköz.

## A javaslatsorok állapota (F255; DT-F241jt, visszamenőleg)
*Minden pont egy sor, állapottal: tervsor (`241 Z…`), döntés, vagy elvetve indokkal. A puszta megállapítás (pl. a „Kiadható lap” becslései, az „Óvatosan kezelendő” megjegyzések) nem javaslat, nincs sora.*

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot |
| --- | --- | --- |
| 1 | (egyetértés 1.) A gyökér: a kész lap mondatáról nem olvasható vissza a forrása; ezt kell megszüntetni | 241 Z17 |
| 2 | (egyetértés 2.) A generátor jegyezze fel minden kiírt mondat forrását; ebből teljes mondatfajta-leltár a három lapról | 241 Z17, 241 Z18 |
| 3 | (egyetértés 3.) Hibafajtánkénti javítás, gépi kapuval a kész lapon, a Tartalomjegyzékre, Jelmagyarázatra, Kolofonra is | 241 Z20 |
| 4 | (egyetértés 4.) „Minden”, „csak” állítás csak a szám igazolásával | 241 Z20e, DT1064 |
| 5 | (egyetértés 5.) A Z16 bemegy, nem kiadható lapként; a (2) csomag a leltárral indul | 241 Z16, 241 Z20a |
| 6 | (egyetértés 6.) Kész eszköz nem váltja ki; a helyfüggő hibát a helyén olvasó független olvasó fogja meg | 241 Z19 |
| 7 | (eltérés) A jóváhagyás változásig érvényes, a végén teljes lapolvasás | 241 Z20c, 241 Z23 |
| 8 | (eltérés) A forrásnyom a végső kimenethez kötve, próbával igazolva | 241 Z17 |
| 9 | (eltérés) Gyors ellenőrzés a kész lapon a hosszú kör előtt; A és B egy körben | 241 Z17, DT1064 |
| 10 | (eltérés) Arany mintalap: néhány jóváhagyott laprész | elvetve: a szerkesztő döntése (DT-F241ja); a környezethez és az igazoló adathoz kötött jóváhagyás (241 Z20c) és a záró teljes lapolvasás (241 Z23) ugyanezt fedi; a mintalap karbantartása többletmunka volna |
| 11 | (eltérés) Ár: 15–30 session-óra, 4–5 kör | DT1053 |
| 12 | (hiányzó elem, Sol) Érvényességi szabály a jóváhagyásra | 241 Z20c |
| 13 | (hiányzó elem, Gemini) Súlyossági szűrő: mi akadályozza a kiadást, mi mehet később | 241 Z19 |
| 14 | (hiányzó elem, Gemini) Szabály a túlterhelt sablon kettébontására | 241 Z20b |
| 15 | (összevont javaslat) Az ANTROP-001-nél csak az új mondatfajták olvasandók | DT1053 |
| 16 | (2. kérdés) Most nincs generátorváltás; a DT1053 végigviendő | DT1053 |
| 17 | (2. kérdés, Sol) Az ismétlődően hibás, számokat felmondó mondatfajta táblára vagy ténycímkére cserélhető | 241 Z22 |
| 18 | (2. kérdés, Gemini) Megállási pont 20 session-óránál vagy a második lapnál, mérés | 241 Z21 |
| 19 | (3. kérdés) A forrásnyom a sablonhívásnál, a végső pozíció a lapíróban, mellékfájlba; a lap bájtra azonos | 241 Z17 |
| 20 | (3. kérdés) Gyors, a három lapot egy folyamatban generáló kapu (kb. 1,5–2 perc); a teljes tesztsor csak a végén | 241 Z17, DT1064 |
| 21 | (3. kérdés) A leltár a három lap egyesített nyomából; a várt, de meg nem jelenő mondatok külön listán | 241 Z18 |
| 22 | (3. kérdés) A jóváhagyás a szöveghez, a környezethez és az állítást igazoló adathoz kötve | 241 Z20c |
| 23 | (3. kérdés) Minden kapuhoz ismerten rossz és helyes példa | 241 Z20d |
| 24 | (3. kérdés) Táblára cserélés szelektíven; az indoklás és az értelmezés nem válik kóddá | 241 Z22, DT1065 |
| 25 | (3. kérdés) Megállási pont előre rögzített mércével; bukásnál a megjelenítő réteg egyszerűsítése helyben, nem új generátor | 241 Z21, DT1065 |
| 26 | (4. kérdés) A módszer lépései a tervlépés-táblába, a Z16-tal együtt; a két nyitott javaslat döntésre váró tételként | DT1063 |
| 27 | (4. kérdés) A gazdáknak szóló döntések a repóban; a repón kívüli fájl, az scp és az md5 megszűnik; az integrátor nem a gazda ágára commitol | 241 Z24 |
| 28 | (4. kérdés) Egyszerre egy generátor-író | DT1063 |
| 29 | (4. kérdés, Codex) Gépi zár a generátor-íróra | elvetve: a szerkesztő a közös magot választotta (DT1063 (a)); a gépi zár a (b) csomag része volt |
| 30 | (4. kérdés) A PR első sora (Mérce · Állapot · Következő · Akadály) marad | DT1063 |
| 31 | (4. kérdés) Napi állapotsor az irány-lapra | elvetve: mindhárom modell ellenezte, a DT1063 kizárja |
| 32 | (4. kérdés) A gazda kérdése a repóban, azonosítóval és várakozó állapottal | 241 Z24 |
| 33 | (4. kérdés, Astra) A megállási pont mércéje előre rögzítve; folytatási küszöb, nem kiadási engedély | 241 Z21 |
| 34 | (4. kérdés, Astra) Egy valódi átadás próbája: a következő gazda a repóból azonosítja a lépését | 241 Z24a |
| 35 | (4. kérdés, Codex, Argon) Az irány-lap karcsúsítása | elvetve: a szerkesztő a közös magot választotta (DT1063 (a)); a karcsúsítás a (b) csomag része volt |
| 36 | (4. kérdés, Argon) Egyetlen, felülíródó átadó a számozott lánc helyett | elvetve: az önálló átadó (E48) és a main-en álló irányító fájl (DT1063) fedi a láncban öröklődő utasítás kockázatát |
| 37 | (4. kérdés) Az állapot a tervtáblából előállított nézet | elvetve: a DT1063 (a) a PR első sorát és a tervtáblát tartja meg, a napi állapotsort kifejezetten elveti |
<!-- /JAVASLAT-MUTATO -->
