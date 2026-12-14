# F268, az olvasóterv 2. fázisa: hol ment el? (az integrátor, local_9045ea14, 2026-12-08)

A szerkesztő kérdése (2026-12-08, szó szerint): „Az olvasóterv2 fázis biztos jól lett definiálva? A bemenetej az artifactban lévő mintablokkok voltak, és a adatvagyonterv lekérdezései  és a mockup tervek. A mintákon alaig van tartalom. És a kirakat sem valósult meg. Hol ment el eza  terv?”

## Mérve (scope | forras | ts)
- scope=a mockup adata (Jón 1, Jón 2) | forras=`naplok/f268_mockup/mockup_adat.json` (main 41ca0d45) és a Design-vászon artifact `e4f4122d…` `project/Main.dc.html` (verzió 1796721328-fdb1) | ts=2026-12-08
  - Jón 2: a 11 versből 2-nek van szóadata (2:3, 2:6); a többi 9 versnél csak a szöveg.
  - Jón 1: 409 szó-elem; a `j` (a versre szóló jelentéspont szövege) 183-on van; a közelítő szavaknál ez sokszor a szócikk morfológiai fejrésze (pl. „lőn”: „Qal perfectum 3. hímnemű egyes szám הָיָה…”; „mondván”: „2 megmutatni, kijelenteni, arab …”).
  - Az előtagok glosszája angol („&”, „to”, „from”); a kalauz nevei angolul („Jonah”, „Joppa”, „Hebrews”); a ritka szavak között „flotta” (אֳנִיָּה, hajó).
  - ALVIL-001: üres kivonat; mindkét motívum `kapcsolatok` mezője üres.
  - A mockupot Sonnet-alágens építette, böngészőben nem nyitotta meg (`naplok/F268_OLVASO_TERV.md` 5.); a bírálat, az akadálymentesség és a 6. lépés útpróbája nem futott.
- scope=a tervezőtábla 133 kártyája | forras=artifact `d5408205…` `kartyak.json`, verzió 1796627466-a866 | ts=2026-12-08
  - Minden kártyán egy `minta` mező, átlag 109 karakter (19 kártyán 40 alatt, 54-en 40–99, 19-en 100–159, 41-en 160 fölött); egy példavers (főleg 1Móz 1:2) egy sora vagy leírás.

## A lánc
1. DT1088 (Fable-sorrend): a terv a kártyákból és az olvasói kérdésekből indult; a 47 mockup-elem „formaötlet” lett; a 29 lekérdezés csak a szerkesztő 12-06-i kérdésére került be (3b). A 2–4. lépés kártya-azonosítókat sorolt (kell / nem kell / koppintás), tartalmat nem nézett. A „kész” kártya (alulról számolás: 53/66) azt jelenti, hogy van adat, nem azt, hogy jó.
2. Tartalom először az 5. lépés mockupján jelent meg, a mai nyers adatból, rendereletlenül átadva.
3. A kirakat az olvasótervben a vers nézet / kibontott rész Jónás 1-en (DT1091): ugyanez a mockup. A tartalmát javító munka (BDB/Thayer-maradék, jelentéspont-szabály, görög glossza, H2-besorolás) a külön `naplok/KIRAKAT_TERV_2026-12-07.md`-be került, „terv, nem indult” (a szerkesztő: „mentsük egyenlőre tervként de részletekkel”), és az `IRANY.md` sorrendje is a végére teszi (generátor → alap olvasó → szakasz-nézet → fizetős réteg). Így egyik szál sem vitte a tartalmat.
4. A pluszfelmérés (`naplok/PLUSZ_FELMERES_HEBER_GOROG_2026-12-06.md`) H1-e (funkciószók külön) a mockupban már benne van (Jón 1: 51,3%); a nagy ugrást a H2 (modelles besorolás) adná; ajánlott próbája Jónás 1 91 közelítő szaván 1–2 USD (becslés).

## Ajánlás (a szerkesztő elé vitt)
A 6–9. lépés helyett előbb a mintafejezet tartalma: Jón 1 H2-próba (1–2 USD, becslés), Jón 2 mind a 11 verse szóadattal, magyar nevek és előtag-glosszák, a mockup újraépítése és böngészős nézése; utána a szerkesztő A/B döntése. Kb. 1 session, 3–5 session-óra (becslés ×1,7).

## A két session válasza (2026-12-08, a szerkesztő: „tisztázzuk vele ténylegesen hol ment el, és világos volt e a feladat”)
- local_79d11374 (a terv): a kártyákat metaadatként olvasta, a `minta`-t csak azonosításra; a 29 lekérdezés kimaradt, mert a brief 3. lépése csak a 47 elemet nevezte (igazolva a briefen); a mérce besorolási; a tartalom minősége nem volt feladat, nem kérdezett rá („hiba volt”); a kirakat tartalmának nem volt felelőse.
- local_a85c80ea (a mockup): a Jón 2 szűkítése szándékos (igazolva: `jonas_kivonat.py` 151. sor, csak 2:3 és 2:6); renderelve senki nem látta; a brief 5. lépése szerinti bírálat és akadálymentesség a ⛔ előtt kimaradt (300 ezres kontextusnál zárt); a morfológiai fejrészt látta, de hiánynak nem jelezte; az angol előtagokat nem kezelte.
- Közös: a briefből hiányzott a tartalmi elfogadási feltétel (mit mutasson egy szó) és a kirakat tartalmi felelőse.

## Az olvasóterv egyeztetése a szerkesztővel (2026-12-08; rögzítendő egy doku-PR-ban, DT-pontosításként)
- Jelentéspont a vers nézetben (a DT971 pontosítása): nyitva, ahol a BDB/Thayer idézi a verset, vagy ritka szó; a többinél rövid magyar jelentés, mögötte a szócikk csukva. Szó szerint: „és nyilván ahol a bdb mega jelüli az igehelyet”; „ahol rovid glosza van ott is van bdb se felcsukva ... szerintem? vélemény?” (a 2 ritka, többjelentésű szó: rövid jelentés, az integrátor javaslata).
- Thayer-kirakat is (Máté 12): „viszont kell az angol is, mert kell egy thayer "kirakat" is”; angol nyelvű oldal is: „angol verziójú oldal is kell”.
- Görög rövid jelentés fordítása Batch-en: „ez már most indulhat batch apin” → N177-session (local_90074dfa), plafon 8 USD.
- A kirakat helye: a statikus olvasó mérése: „pont ezen kellene mérni hogy érdemes e most a statikus olvasó”. A döntési szabályt a mérés előtt a szerkesztő elé.
- A kirakatban minden elérhető: „a kirakatban minden elérhető”.
- Mockup a hat útra, a végső felület ezekből: „szerintem de lehet rosszúl gondolom - a hat utra kell mockup - és ezekben a konszenzuds lehez a végső felület”; a forma: egy felület, utanként képsor a vásznon, gépi ütközéstábla (hely × út), útpróba → „igen, így legyen”.
- Nyitva: 4. (angol: csak a két kirakatfejezet?) és 5. (tartalmi elfogadási feltétel a blokk-jegyzékben + gépi kapu, böngészős nézés a szerkesztő elé kerülés előtt).
