# A Fable-tanácsadó válasza: a generátor javítási módszere

*Fable 5.2 (claude-fable-5-2), alügynökként, 2026-12-05 kb. 21:3x; csak olvasott (13 lekérdezés). Tanácsadói vélemény, nem döntés. A kérdés: `naplok/FABLE_KERDES_JAVITASI_MODSZER_2026-12-05.md` (a szerkesztő pontosításával: „a generátor javitási módszere kell”). Jelölés: **[I]** = repóadatból igazolt, **[K]** = következtetés. Az integrátor (local_c5bcb922) mentette, tartalmi változtatás nélkül. Szúrópróbával igazolva: `TERKEP.md`:5 (1060 sablonkulcs), Z15-mérés:28 (63-ból 15 tovább élt), `szoveg.py`:585 (a fajta-térkép kulcsot nem tárol), `olvasoi_kapu.py`:686 (a névelő-minta csak magánhangzó előtt), a Z16 mondatlistája (154 mondat: 50 új, 104 módosított). A javaslatsorok állapota (F255): lent, a szerkesztő döntése („Igen, így”, 2026-12-05) után.*

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot |
| --- | --- | --- |
| 1 | A Z16 bemegy, de nem kiadható lapként; a (2) csomag a leltárral indul, nem újabb tételkörrel | DT-F241jm |
| 2 | Kulcs-nyom: a generátor minden sablonmondat forrását (kulcs, paraméterek, hely) mellékfájlba jegyzi | DT-F241jm |
| 3 | Mondatfajta-leltár kulcs × paraméterosztály szerint, átolvasott-táblával | DT-F241jm |
| 4 | Határérték-próba lapgenerálás nélkül | DT-F241jm |
| 5 | Osztálykapu a kész lapon (mondatkezdő számjegy, névelő, Strong-szám a szó helyett, ismétlés), a három lapon bukik, a többin figyelmeztet | DT-F241jm |
| 6 | Adatról állító sablon („minden”, „csak”) csak számított feltétellel | DT-F241jm |
| 7 | Sablontáblát érintő PR csak a gépileg újragenerált leltár-különbséggel; az ANTROP-001-nél csak az át nem olvasott párok olvasandók | DT-F241jm |
| 8 | Kész nyelvi eszköz (LanguageTool, HuSpaCy) a mai hibaosztályokra | elvetve: a mai hibaosztályokra a fajta-térképen futó saját szabály pontosabb, mindhárom tanácsadó szerint |
<!-- /JAVASLAT-MUTATO -->


**Ajánlás:** a generátort mondatfajtánként javítsuk, ne észrevett hibánként: a generátor írja ki gépi leltárba, melyik sablonkulcs milyen paraméterrel hol jelent meg, ezt egyszer olvassa át a lapon egy nem-gazda, a nyelvi hibaosztályok pedig a kész lapot néző kapuba kerüljenek. A Z16 menjen be, de a (2) csomag ezzel a leltárral induljon, ne újabb tételkörrel.

| # | Ok, amiért minden kör új hibát talál | Szerep | Bizonyíték |
|---|---|---|---|
| 1 | A javítás egysége a sablonsor, a hiba egysége a megjelenés (kulcs × paraméter × hely), és a kettő között nincs gépi megfeleltetés | **gyökér** | [I] a fajta-térkép csak fajtát tárol, kulcsot nem (`eszkozok/lapgen/szoveg.py`:585–586); [I] 33 új mondatból 12 hibás, 3 meg sem jelent, a #60-at a #107 felülírta (`F241_Z16_atolvasas.md` 1. és 3. pont) |
| 2 | A hibalista az észrevett hibáké, nem a mondatfajtáké | gyökér | [I] a Z15 hat új leletet talált a 112-n kívül, 52 ismétlés-figyelmeztetéssel (`F241_Z15_TEREMT001_meres.md`:40–47) |
| 3 | A kapu a látott példányt fogja, nem az osztályt | következmény (1., 2.) | [I] a névelő-minta csak magánhangzós betű előtt talál, számjegy előtt nem (`olvasoi_kapu.py`:686), így az „a 1Móz” átment |
| 4 | A sablon adatról állít, feltétel nélkül („minden sorára”, „jelentős részét”) | önálló ok | [I] #75: 575 + 14 versnyi sorra nem igaz (átolvasás, 2. pont); [I] Nave-bevezető 1,3%-os témával (Z15-mérés:43) |
| 5 | A mérőminta a szöveget méri, nem a hibát | erősítő | [I] a minta szerint megszűnt 63 tételből 15 a lapon tovább élt (Z15-mérés:28) |
| 6 | A visszaesés-kapu kategóriánként darabszámot vet össze | erősítő | [I] `visszaeses_kapu.py`:4–6; [I] mindhárom lapon RENDBEN, miközben 56 Strong-számos cella áll a HAMART-001-en (`F241_Z16_jelentes.md` mért lelet) |
| 7 | Csak a javított mondatok átolvasása; gazdacserék | tünet | [I] 8 átadó egy nap alatt (az ág `naplok/F241_Z16_ATADO_1..8.md` fájljai) |

## 1. Miért talál minden kör új hibát?

- **A gyökér az 1. sor.** A sablontábla 1060 kulcsot tart [I: `TERKEP.md`:5], de a lapról nem olvasható vissza, melyik mondat melyik kulcsból, milyen paraméterrel jött. A javító ezért a listán dolgozik, az olvasó a lapon.
- **A paraméter-határeset ugyanez a hiány.** A „13 esetben…”, az „1 kulcsszavát sorolja fel” és a „száma A 2” mind olyan érték, amelyet a sablon írója nem látott [I: átolvasás #92, #93, B rész 29/30] [K].
- **A listás jóváhagyás nem véd.** Az első gyökér 274 sora egy listás jóváhagyással ment be [I: `adat/lapgen_sablonok.tsv` `dontes` oszlop, 2026-11-25], és az IRANY már „a jóváhagyottból jött hiba” esetét szabályozza [I: `IRANY.md`:7].
- **Három szakasz kívül esik az olvasói kapun.** A Tartalomjegyzék, a Jelmagyarázat és a Kolofon nem olvasói szöveg a kapu szerint [I: `olvasoi_kapu.py` docstring, 16–18. sor]. A mai hibás mondatok közül négy a Kolofonban, a fejben vagy a Jelmagyarázat rövidítései közt áll (#68, #71, #98, #99) [I: átolvasás; a szakasz-hozzárendelés K].

**Ahol a kérdés nem pontos:**
- A „33 új sablonmondat” az átolvasás idejére igaz; az ág fején a mondatlista 154 mondat, ebből 50 új [I: `F241_Z16_mondatok.md` fejléce]. Legalább 17 új mondatról nem találtam átolvasási adatot.
- A „kb. 6 újragenerálási kör” számot nem tudtam a repóból igazolni.
- A „három gyökér” százalékai a 143-as listára állnak; a Z15 mechanizmus-bontása más felosztás, a kettő nem vethető össze közvetlenül [I: Z15-mérés:5–16].

## 2. Mi a jobb módszer?

Az előd javaslata jó irány, de két ponton gyenge: a leltárt kézi olvasással venné fel, és minden hibát továbbra is az 50 perces körben látna meg. Öt elemet javaslok.

1. **Kulcs-nyom.** A generátor minden sablonmondat kiírásakor mellékfájlba jegyzi: kulcs, paraméterek, motívum, szakasz, sor. A lapra nem kerül. A sablonmondat egy belépési ponton megy át (`s(kulcs, **p)`, `bemenet/nyelv.py`:79 [I]); hogy elég-e ott jegyezni, azt a kódból nem ellenőriztem [K].
2. **Mondatfajta-leltár.** A nyomból kulcsonként a különböző megjelenések listája készül, paraméter-osztályokkal (0, 1, sok; számjeggyel vagy magánhangzóval kezdődő érték; üres). A munka egysége a kulcs × osztály. Mellé egy átolvasott-tábla: ami egyszer a helyén rendben volt, azt többé nem kell olvasni.
3. **Határérték-próba lapgenerálás nélkül.** Minden kulcs kirajzolódik a határértékekkel (n=1, n=0, számjegyes és magánhangzós kezdet), és ezen futnak a nyelvi szabályok. Ez másodpercek alatt megvan [K]; a mai hibák közül a mondatkezdő számot, az „A 2”-t és az n=1 többes számot generálás előtt megfogta volna [K].
4. **Osztálykapu a kész lapon, a meglévő fajta-térképen.** Szabályok: mondatkezdő számjegy, névelő számjegy és rövidítés előtt, Strong-szám a szó neve nélkül, szó szerinti ismétlés. A névelő- és az ismétlés-kapu már így működik [I: `nevelo.py`:8, `ismetles.py`:13]. A kapu a három lapon bukjon, a küszöböt elért többi motívumon (ALVIL-001, ANTROP-001, TEREMT-002) figyelmeztessen; ezek az ágon már generálhatók [I: Z16-jelentés, a 7. gazda lelete].
5. **Adatról állító sablon csak számított feltétellel.** Ahol a mondat „minden”, „csak” vagy „jelentős rész” szót mond, a feltételt a számítási réteg adja, és ha nem teljesül, a mondat elmarad. A #75 átmeneti alakja már ilyen [I: commit 9ea04919].

**Amit nem javaslok:** új „arany” mintalapot. Az ISTENTISZT-001 már az [I: `olvasoi_kapu.py`:136], a szövegegyezéses mérce pedig a régi hibákat őrizte [I: `visszaeses_kapu.py`:8–9].

**Ütközés a korábbi véleményekkel:** nincs. A 11-30-i válasz a visszaesés-kapu darabszámos vakfoltját már jelezte [I: `FABLE_VALASZ_GENERATOR_KAPUK_2026-11-30.md`, 1. pont]; a mai 56 cella ennek mért esete.

## 3. Sorrend és ár

**A Z16 menjen be most.** A tesztsor 584 / 0 bukás, a visszaesés-kapu mindhárom lapon RENDBEN [I: `F241_Z16_ATADO_8.md` Állapot], és a nyitva tartott ág a közös fájlokat foglalja. Feltétele, hogy a 9. gazda javítása (2a79b1fa) után is zöld legyen, és a PR ne nevezze a lapot kiadhatónak.

| Lépés | Session | Session-óra | Újragenerálási kör |
|---|---|---|---|
| A. Kulcs-nyom, leltár-szkript, határérték-próba (a gazda) | 1 | 3–4 | 1 |
| B. Osztálykapuk a hat motívumon (a gazda) | 1 | 2–3 | 1 |
| C. A leltár átolvasása a három lapon (nem a gazda, friss kontextus), integrátori besorolás | 1–2 | 3–5 | 0 |
| D. Javítás hibafajtánként, kötegben; a Strong-számos cellák és a (2) táblaátírása itt | 2 | 5–6 | 2–3 |
| E. Záró teljes lapolvasás és mérés külön sessionnel, egy javítókör | 1 | 2–3 | 1 |
| **Össz.** | **6–7** | **15–21** (a ×1,7 szabállyal 25–35) | **5–6 (kb. 4–5 óra gépidő)** |

- **Mit kap a szerkesztő:** a C lépés után (kb. 1 nap) egy teljes listát a három lap minden mondatfajtájáról, benne a rá váró tartalmi kérdésekkel. Kiadható lapot az E után lát, kb. 2–3 naptári nap múlva [K].
- **Összevetés:** ma kb. 10 óra és 9 gazda ment el úgy, hogy a kör végén új hibafajták álltak.
- **Kockázat 1:** a leltár sok új hibát hozhat (a mai 33-ból 12 arány alapján száz fölött is lehet [K]). Ezt az osztályonkénti javítás kezeli.
- **Kockázat 2:** a kulcs-nyom a központi szövegmodulhoz nyúl; a kimenet nem változhat, ezt a visszaesés-kapu méri.
- **Kockázat 3:** az új kapuk hamis találatai, ezért a többi motívumon előbb csak figyelmeztessenek.

**A szerkesztő szava kell hozzá:** az IRANY szerint a mondatforrás jelöléséről „a lezárás után” döntünk, és új kapu a próbalapig szünetel [I: `IRANY.md`:6–7]. Az A lépés ezt előrehozza. A nyelvi kapura a „Igen, most” már megvan (a kérdésfájl 6. pontja szerint).

## 4. Miért nem így csináltuk az elejétől?

A generátor a régi laphoz mért egyezésre épült [I: `visszaeses_kapu.py`:8–9], a próbája pedig az észrevett hibák listája volt, így a javítás egysége a tétel lett. Az IRANY ezt egyszer már rögzítette: a bukás után „mégis tételenkénti javítás indult” [I: `IRANY.md`:7].

**Ami az ANTROP-001-nél megakadályozza a visszacsúszást:** kapu, nem szándék.
- A sablontáblát érintő PR csak a gépileg újragenerált leltár-különbséggel mehet be (a `TERKEP.md` E46 kapujának mintájára [I: `TERKEP.md`:1]).
- Az ANTROP-001 első generálása kiírja az át nem olvasott kulcs × osztály párokat. Az olvasnivaló így az új mondatfajta lesz, nem a teljes lap [K].

## 5. Kész eszköz

- **Hunspell:** a repóban már használatban van [I: `eszkozok/karoli_modern/hunspell_meres.py`]. Helyesírást fog, a mai hibaosztályok egyikét sem [K].
- **LanguageTool magyar szabálykészlete, HuSpaCy:** emlékezetből tudom, hogy léteznek; nem próbáltam, a weben nem néztem utána. A mai osztályokra a fajta-térképen futó reguláris szabály olcsóbb és pontosabb [K].
- **Claude Code:** a `/code-review` kódot néz, nem nyelvet. A repó `lektor` alágense friss kontextusban olvas, kérdéslistát ad és nem javít. A C lépéshez jó minta, de ma csak a kézi próza jelölt helyeit olvassa, tehát a leltárhoz új megbízás kell [K].
- **Összesen:** kész eszköz a hibaosztályokat nem váltja ki; a helyfüggő értelmi hibát (#68, #75, #113) csak a helyén olvasó független olvasó fogja meg [K].

*Modell: claude-fable-5-2. Csak olvastam, 14 lekérdezéssel. A 2a79b1fa kapujának kódját és az integrátori döntésfájlt nem olvastam (az utóbbi a repón kívül van).*
