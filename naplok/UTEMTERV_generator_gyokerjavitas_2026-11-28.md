# Ütemterv: a generátor gyökérjavítása (gazda: az integrátor; a szerkesztő 2026-11-24: „te vieszed végig az ütemezést”)

A szerkesztő döntései (2026-11-24 este, szó szerint): „nem lesz plusz keret. mérci kikapcsolhatok , te vieszed végig az ütemezést”; korábban: „ezt a folyamatot kell a leggyorsabban kiküszöbölni / kiderült hogy a generátor nem jó - és újabb foltozás indult”; „akkor rögtön javítjuk is a generátort?” (11-23).

Alap: a TEREMT-001 112 generátorhibája három gyökérre: (1) a sablontábla szövege 59 (53%), (2) a közös hely hiánya 34 (30%), (3) nyers bemenet 19 (17%) — `TEREMT001_generatorhibak_mechanizmus.md/.tsv` (ebben a mappában). Okvizsgálat: `OKVIZSGALAT_TEREMT112_foltozas.md`.

## Egy gazda (a szerkesztő, 2026-11-25: „Igen, egy gazda”)
- A generátort a nyitás után egyetlen session-vonal viszi végig (a 218c-szál; a session kontextus-plafonnál cserélhető, átadó jegyzettel, de egyszerre csak egy dolgozik a generátoron). Nincs szeletelés, nincs párhuzamos generátor-session; a gazda subagentet használhat olvasásra, mérésre.
- A mellékszálak a nyitásnál lezárulnak: a kapu-session a mérce-PR-ral és a #880-nal, a gépsor az F0.47-tel, a #821-session a #878-cal; utána archiválhatók (a szerkesztő szavára). Az L8, az N-F240b és a lapnév-PR a próbalap utánig vár.
- A mérést nem a gazda írja: az elvárt szöveg a szerkesztő jóváhagyása, a hibaszámot a próbalapon az integrátor számolja (mechanizmus-tábla).

## Szabályok erre a menetre
- Gyökerenként egy PR; a teljes push előtti kapu a PR végén egyszer (a gyors próba munka közben).
- **A hash-mérce szünetel a sablontábla átírása alatt** (a szerkesztő szava). Helyette a mérés: (a) a 112 hibából mennyi marad (a mechanizmus-tábla tételeinek gépi/kézi összevetése az újragenerált TEREMT-001-en); (b) a 0. kapu kategóriái (belső szó, ANGOL_SOR, ONREF, MOTIVUM_ID stb.) nem nőhetnek a régi laphoz képest. A hash-mércét a 218c végén egyszer frissítjük, okonként.
- Soronkénti ⛔ kérdés nincs: a sablonsorok új szövegét a szerkesztő EGY nézetben hagyja jóvá (szakaszonként, régi → új).
- Leletet a session jelentéséből teljesen, számmal adom tovább („mellékesen” is); „X rendezi” csak igazolva.
- Egyszerre csak a generátor fut; a többi szál (L8, N-F240b, lapnév-PR, karcsúsítás, Fable-tanácsadó) szünetel a mérésig.

## Menet (a keret 11-28 14:00-kor nullázódik; addig semmi új)
0a. **11-28, első: a karcsúsítás** (a szerkesztő: „a gazda - generátor előtt fusson”; irány: „Igen, így”) — bemenet: `KULSO_ATNEZES/karcs_diff_batch_bn8B3dYL/karcs_diff_1.txt` (A: új CLAUDE.md, B: áthelyezések, C: törlés csak az 5 teljes kapusnál) + KÉT JAVÍTÁS: „munkát csak a szerkesztő, vagy a szerkesztő felhatalmazásával az integrátor szavára”, és „Merge csak a szerkesztőtől vagy az integrátortól.” (INTEGRATOR_JEGYZET_531c6212), egy rövid session, a diff merge előtt a szerkesztő elé; utána indul a generátor-gazda.
0. **11-28, nyitás (blokkolók):** F0.47 gyorsítótár (`claude/lapgen-teszt-gyorsitotar`, teljes kapu → PR → merge) — minden további lépést gyorsít; kapu-session mérce-PR (`claude/merce-hash-821`, a 20 + 11 sor és az S9A-D15 99→101 okával) → merge; #876, #877; #878 (a 2060 soros jelzésváltozás okával és a három lapra mért hatással); #880 (F0.48).
1. **1. gyökér — a sablontábla (11-28 – 11-30):** egy session (Opus, egy kéz, egy menet): a `adat/lapgen_sablonok.tsv` (~1020 sor) közül a három lapon megjelenő sorok gépi listája, majd az összes egyben olvasói mondattá írva (forrásszabály: a sablon csak a saját adatunkról állít; belső szó, önhivatkozó „lap”, készítői mondat nincs; nyelvtani illesztés paraméterenként). A félbehagyott D23-sablonsor-, ONREF-, szakszó- (D25) munka ebbe olvad. A szerkesztő egy nézetben jóváhagyja. Egy PR.
   - **Mérés az 1. után:** TEREMT-001 újragenerálva; a 112-ből maradék, mechanizmusonként. Döntési pont: ha az (1) gyökér tételei nagyrészt eltűntek → tovább; ha nem → megállás, ok.
2. **3. gyökér — nyers bemenet javítótáblán át (a gazda, az 1. mérése után; nem párhuzamos session):** a 19 tétel (BDB, Thayer, tanú-adat) javítótáblába (`*_forras_javitas.tsv` minta), a nyers nem kerülhet a lapra. Egy PR.
3. **2. gyökér — egy mennyiség, egy hely (az 1. mérése után):** a 34 tétel (ismétlődő tartalom, kétforrású összesítés): egy számítás egy modulban, a blokkok hivatkoznak. Egy PR.
4. **Próbalap:** egy befagyasztott motívumból a generátor javítás nélkül lapot ad (`generalt_proba/`, nem kiadás; a „nincs új lexikonlap” szabályt nem sérti). A szerkesztő olvassa, az integrátor mechanizmus szerint számol. Ez dönti el, hogy jó-e a generátor.
5. **A 218c hátralévő része:** független ellenőrzés, ISTENTISZT-001 2. kiadása a nézéssel, HAMART-001 és TEREMT-001 kiadása; a hash-mérce egyszeri frissítése okonként.

Becslés: 1–4. kb. 1 hét 11-28-tól (a korábbi csúszás ×1,7-ével kb. 12-08 körül a próbalap); a mérés dönt, nem a dátum.
