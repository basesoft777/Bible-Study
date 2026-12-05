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
