# Kérdés a Fable-tanácsadónak: a generátor bemenetének normalizálása a 3 kész motívumra, a többi 6 parkolva

*Az integrátor (local_019b5cb6, claude-opus-5-5) állította össze, 2026-12-03 délután. A szerkesztő szava: „Tervezzük el a megoldást. Szerintem a 3 motivumra kellene normalizálni , a többit meg majd megcsináljuk előről?”, majd „kérjünk erre egy fable tanácsadó véleményt”. Korábban ma: „újra egy előre látható hibából, de ismét elkened a plusz munka súlyát”, „ugyanigy rontottuk el az előző generátort is / mindig az egy egy lapra szabott tervvel”.*

## Háttér
- Cél (`IRANY.md` 1. pont): az új lapgenerátor (218c, `eszkozok/lapgen/`) befejezése. Kiadási minimum: a három kész lap (ISTENTISZT-001, TEREMT-001, HAMART-001). A generátor általános jóságát egy befagyasztott motívum próbalapja (ANTROP-001, javítás nélkül) döntötte volna el.
- A szerep: a szerkesztő (ember) dönt az irányról; az integrátor koordinál; a munkát sessionök végzik. Csere 300 ezer tokennél. A keret szoros: a heti keret (minden modell) 76%, a Fable-keret 46%; visszaáll 2026-12-05 14:00.

## Mért tények (2026-12-03)
1. **A próbalap a bemenet-rétegen bukott.** Az ANTROP-001 teljes bemenet-felmérése: 72 olvasó-függvényből 69, 19 szakasz-számításból 16 hibátlan; 10 sor bukik: B04 ×7 (a jelöltnapló `forras_kereses` mezőjének le nem képezett alakjai: „rokon (G…|G…) × (G…|G…) ±1 vers” ×6, „döntési fájl 8. szakasz (migrálva F1.6-ban)” ×1), B47 ×3 (a kézi forrás `motivumok/ANTROP-001.md` proveniencia-sorai jegyzéken kívüli fájlt neveznek: `LXX_OS/genesis.tsv`, `job-lxx.tsv`). Forrás: `naplok/218C_ANTROP001_PROBALAP_2026-12-03.md` a `claude/218c-antrop-probalap` ágon (`git show origin/claude/218c-antrop-probalap:naplok/218C_ANTROP001_PROBALAP_2026-12-03.md`; a legújabb két commit pusholása folyamatban).
2. **A felmérés alulszámol.** Egy leállított próba a 10 sor kihagyásával továbbfutott, és két, eddig eltakart hibát talált: B65 (az ANTROP-001 mind az 5 elutasítási okának hiányzik az `ok_cella` sora az `adat/olvasoi_nevtabla.tsv`-ből; a többi motívumé megvan) és B47 (az `ertelmezes` rés egyetlen forrássora sem nevez jegyzékbeli bemenetet). Ideiglenes pótlás után újabb hiba (B56, címke-eltérés). A felmérés tehát csak az első réteg hibáit látja.
3. **B04 a tíz motívumon** (a generátor `vizsgalt._jeloles`-ével, csak olvasva): ISTENTISZT, TEREMT-001, HAMART, MENNY tiszta; ANTROP 7/22, ALVIL 3/36, HODIT 4/18, KIRALY 8/14, TEREMT-002 16/63 bukó vizsgált sor.
4. **A jelöltnapló mérete** (`adat/jeloltek.tsv` a main 65f4080f-en; az alak a `forras_kereses` első `;` előtti része, a Strong-számok és számok összevonva — egy korábbi, más összevonású mérés 362 alakot adott): 961 sor, 142 alak. A 3 kész motívum: 666 sor (HAMART 448, ISTENTISZT 142, TEREMT-001 76), 110 alak; a többi 6: 295 sor, 32 csak náluk előforduló alak.
5. **A szerződés hiánya.** A `adat/SEMA.md` a `forras_kereses`-t szabad szövegnek írja; a generátor zárt mintalistája a 3 lapra készült. A generátor 29 bemenet-modulja közül 22 használ reguláris kifejezést (`eszkozok/lapgen/bemenet/`); ez felső korlát, mert sok minta jogosan bont szerkezetes azonosítót.
6. **Előzmény.** A TEREMT-001 volt az első próba: 143 tételből 112 generátorhiba (a sablontábla szövege 53%, a közös hely hiánya 30%, nyers bemenet 17%); azóta a generátor ehhez igazodott. Az ALVIL-ről azt hittük, igazodott; nem (3/36). A ma kiderült bemenet-problémát egy korábbi tanácsod (`naplok/FABLE_VALASZ_GENERATOR_KAPUK_2026-11-30.md` 4. pont: ANTROP-001 előmérés) és az F218 független ellenőre (`naplok/F218_jelentes.md` G2) is előre jelezte; egyik sem lett tétel.

## A javasolt terv (az integrátoré; a szerkesztő még nem fogadta el)
0. **Leltár:** a generátor bemenet-olvasói közül melyik olvas szabad szöveget; mezőnként az alakok száma a 3 motívumon (becslés: 1–2 session-óra, lapgen nélkül).
1. **Szerződés a sémában:** a talált mezők zárt értékkészlete (pl. kódolt forrásfajta paraméterekkel); a parkoló 6 motívum listája adatként.
2. **Migráció és íráskori kapu:** a 3 motívum sorai gépileg kódolt alakra, soronkénti összevetéssel; CI-kapu, amely a nem parkoló motívumoknál íráskor bukik a szerződésen kívüli értéken; a névtábla-teljesség (`ok_cella`) és a proveniencia-sorok ugyanígy.
3. **A generátor a kódolt mezőt olvassa,** értékenként teszttel.
4. **A 3 lap újragenerálása** a VPS-en; elfogadás: a visszaesés-kapu 0 eltérést mutat a mai lapokhoz képest.
- **A parkoló 6** (ALVIL, ANTROP, HODIT, KIRALY, MENNY, TEREMT-002): régi lapjaik maradnak (befagyasztva), törlés nincs; ha sorra kerülnek, új jelöltsorokkal, az új kapukon át, előről készülnek. A generátor általánosságát az első előről írt motívum méri.
- **Becslés (×1,7):** az 1–4. lépés 2–3 session, plusz a 0. lépés és a lapgen-futások; összesen kb. 3–4 session. A héten reálisan a 0–1. lépés, talán a 2.

## A kérdések
1. **Jó-e a vágás** (a 3 normalizálva, a 6 parkolva, a próba az első előről írt motívumon)? Mit veszítünk vele, és mi a kockázata (a motívumközi hivatkozások a parkoló motívumokra nem mértek; a régi lapok sorsa)?
2. **A szerződés hatóköre:** hogyan találjuk meg olcsón és teljesen a szabad szöveget olvasó bemeneteket (a 0. lépés módszere)? Mi tartozik bele a ma ismert hármon túl?
3. **A kódolt mező formája:** egy kódolt oszlop paraméterekkel, külön tábla, vagy más? Hogyan igazoljuk a migrációt (elég-e a „3 lap 0 eltérés” elfogadás)?
4. **Az egymást takaró hibák:** hogyan mérjük a bemenet-réteg összes hibáját egy futásban (gyűjtő mód), hogy a következő felmérés ne számoljon alul?
5. **Sorrend és keret:** a heti keret 76%-ánál mi a legolcsóbb, legnagyobb értékű első lépés a héten, és mi várjon 12-05 utánra?
6. **Ami előre látható:** sorold fel, mi fog nagy valószínűséggel elromlani ebben a tervben, mielőtt elkezdjük — ez a szerkesztő fő kifogása.

## Kérés a válasz formájára
- Csak olvass (legfeljebb kb. 25 olvasás vagy lekérdezés); semmit ne írj a válaszfájlon kívül, ne commitolj.
- Jelölés: **[I]** repóadatból vagy élő lekérdezésből igazolt, **[K]** következtetés.
- A válasz első sora a legfontosabb javaslat egy mondatban. Legfeljebb kb. 150 sor.
- A végén **javaslattábla**: egy sor egy különálló javaslat (`#`, `javaslat`, `mit szolgál`, `ár session-órában`, `állapot`); az `állapot` oszlopot hagyd „—”-n, azt az integrátor tölti ki a döntés után.
