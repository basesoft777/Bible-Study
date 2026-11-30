# Az olvasó újraírásának design-munkafolyamata — javaslat

*Az integrátor (local_25dec3c6) javaslata, 2026-11-30. A szerkesztő kérése: „dolgozz ki erre egy workflows / vedd figyelmbe van már design system - ezt lehet nem kell újra irni, és vannak nem mergelt disignok egy pr ben - ezt is ki kell találni mikor lépjenek be a munkafolyamatba.” Előzmény: a design-skillek az újraírásnál jönnek, a mai olvasón nem (a szerkesztő: „várjon az újraírásig”; `IRANY.md` „Utána”, #931). Ez javaslat; a döntéseket a 4. pont sorolja fel.*

## 1. Ami már megvan (élő ellenőrzés, 2026-11-30)

| # | Mi | Hol | Állapot |
|---|---|---|---|
| A | **Design system „PaRDeS olvasó”** | artifact `AtQvPhFShiG71apnGPm2AU` (a fiók egyetlen Design System típusú artifactja) | Utolsó frissítés 2026-11-11 (F195, #692). A tokenek gépi úton jönnek: `konfig/arculat.json` → `eszkozok/olvaso_szerver/arculat_szinkron.py` → `tokens.json`, `tokens.css`, `bundle.css`. A README és a komponenskártyák kézzel készültek, és a **mai** olvasót írják le (Károli-alapnézet, alsó lap / oldalblokk, Aa, kereső, kánon-sáv, szótári kártya). |
| B | **Elfogadott betű és szín** | Design-vászon „Olvasó: elfogadott betű és szín” (`K3BdHcDEDReDYAVSmYUrx6`, 2026-11-21); az A-t telepítve használja | 10 elfogadott színséma világosban és sötétben (Klasszikus, Papír, Pala, Olajzöld, Szépia, Sarki, Pasztell, Retró, Rózsakvarc, Felhőfehér), viszonyításul az eredeti szerver-téma; 3 elfogadott betűkészlet (A: Literata + Inter, B: Newsreader + Geist, C: Inter) és a mostani; egy betű × szín mátrix. Az „Új fontok” lap üres („következő lépés”). |
| C | **A be nem olvasztott design-kód** | ág `claude/betu-szin-valaszto-a1599e`, worktree `E:/Claude/Bible-Study/betu-szin-valaszto-a1599e`, rögzített session | **Nincs PR, és a távoli tárolóban sincs meg: csak ezen a gépen él.** 6 commit (2026-11-16–17, „DESIGN-elonezet”); 54 fájl, +2 440 sor. Tartalma: a három betűkészlet saját tárolású betűi (OFL 1.1), betűkészlet- és színséma-tokenek, a „Megjelenés” menü (süti, első kirajzolás a választottal), tesztek (`teszt_megjelenes.py`), +6 színséma. A main 876 commitot ment előre; a fejléc még a régi „Logosz-lexikon” nevet írja. |
| D | **Blokk-tervezőtábla** | artifact `TLL6q6XUeSRyLis2Qu1r9o` (2026-11-23) | Nézet × nyelv × mélység × jogosultság; **az elrendezésed vár** (`IRANY.md` „Utána”). |
| E | **Keret** | `naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md`, DT990, DT991; `naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md`, DT983–DT988 | Statikus mag + vékony API, a blokk-jegyzék adatként, letisztult alapnézet; „angol eredeti” jelölés; offline és előfizetés. Sorrend: generátor → alap olvasó → szakasz-nézet → fizetős réteg (DT972). |

**A bibliai navigáció** (a szerkesztő, 2026-11-30: „a biblia navigációt teljes mértékben újra kell irni”): a mai navigációs elemek (bibliaválasztó, F210; könyvválasztó; kánon-sáv; a navigációs alsó lap) a design systemben megmaradnak a régi olvasó leírásaként, de az újraírás **nem ezekből indul**. A navigáció saját mockupot és saját specifikációt kap a 2–4. lépésben.

**Ebből:** a design systemet **nem kell újraírni**. A token-rétege gépi, a szerkezete jó. Hiányzik belőle a B (az elfogadott betűk és színek), a D-ből jövő új blokkok, a szakasz-nézet és a Biblialex név. Ez frissítés, nem újraírás. A C kódja a **régi** szerverre készült. Az újraíráskor nem merge-elni kell, hanem a hasznos részét **átültetni** az új statikus magba: a betűfájlokat a licencekkel, a tokencsoportokat, a választó logikáját és a teszteket.

**A statikus mag + vékony API minden lépést formál** (DT990; a szerkesztő, 2026-11-30: „Igen, írd be”). A keret: a ritkán változó tartalom (Károli, szó-lap, motívumcikk) előre generált és statikusan kiszolgált; élő lekérdezés csak a keresés, a bejelentkezés, a fizetős blokk és később a saját jegyzet; a mélység olvasói beállítás, nem külön tartalom (`naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md` 1., 2., 6., 7. pont). Ezért minden blokk és komponens három forrás egyikéből jön:
- **statikus:** a generátor előre kiírja, gyorsítótárból jön;
- **kliens:** a böngészőben dől el (mélységváltó, betű, szín, téma, ugrás igehelyre);
- **API:** élő kérés (keresés, belépés, jogosultság, fizetős blokk, jegyzet).
Az ingyenes út (Károli, navigáció, alapszótár, DT983) API nélkül is működik.

## 2. A munkafolyamat

**Kevés kör, hosszú tervezés az ágas előnézeten.**

A szerkesztő (2026-11-30): „nem akarok sok kört futni ebben , inkább legyen hosszab a tervezés egy gyors ágas nézeten + hogyan tervezzük meg a blokokat erre már van valahol egy artifact felmérés - ez is a láncba be kell rakni”.

Ezért nincs külön mockup-, bírálati és specifikációs kör. A tervezés **egyetlen hosszú menet**, rögtön kódban, az ágas előnézeten (8775–8779; `MUNKAMENET.md` „Rövid sávok”). Te élőben nézed és igazíttatod, ahogy a rövid design-sávban. Amit jóváhagysz, az már maga a statikus szelet, nem kell külön lefordítani kódra. A design-skillek a menet **belsejében** futnak, alügynökként vagy a session saját lépéseként, és nem kérnek tőled külön nézést. Minden lépés a generátor lezárása után indul (`IRANY.md` 1. szál), kivéve a 0. lépést.

| Lánc | Mi történik | Eszköz | A te részed | Session-idő |
|---|---|---|---|---|
| **0. Mentés — kész** | A C ág fent van a távoli tárolóban, PR nélkül (`cd14c899`, 2026-11-30; a szerkesztő: „Igen, töltsd fel”). | `git push` | megvolt | — |
| **1. Blokkok: a tervezőtábla** | A blokkokat a meglévő felmérésen tervezzük: **„Biblialex blokk-tervezőtábla”** (D; artifact `TLL6q6XUeSRyLis2Qu1r9o`, kiinduló állapot `olvaso-alapvonal-2026-11-23`, `a3405522`). Hat oszlop (versnézet, szónézet héber, szónézet görög, keresés, lexikoncikk, nem kell); kártyánként magyar és angol cím, HU/EN láthatóság, mélység, jogosultság, adatminta, forrás, licenc. **Saját időbeosztásod szerint** töltöd ki: a 7 általános kérdés (a mélységi fokozatok, a jogosultság általános szabálya, a modulok, a KJV-címkék, az angol alapszöveg, kell-e külön fejezetlap oszlop, a mélységi tartalom) és a kártyák. A „JSON másolása” gomb kimenete a repóba kerül adatként: ez a **blokk-jegyzék** (az olvasó ebből renderel). A tervezőtábla `jog` mezőjét az offline terv két új mezővel bővíti (`naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md`); ez a kitöltés előtt kerül a táblára. | a tervezőtábla | a kitöltés (aszinkron, nem kör) | a JSON átvétele < 1 óra |
| **2. Előkészítés, nézés nélkül** | Egy session előkészíti a hosszú menetet. A design system (A) frissítése: a B elfogadott betűi és színei, a C tokenjei, a Biblialex név, forrásjelölés (statikus / kliens / API). A statikus szelet váza a generátor kimenetéből: egy fejezet, egy szó-lap, egy motívumcikk, a blokk-jegyzékből renderelve, stabil URL-lel. **A statikus gyártás a meglévő lapgyárra épül, új sablonmotor nélkül** (`naplok/OLVASO_STATIKUS_GENERATOR_FELMERES_2_2026-11-30.md`): (1) URL-lista az adatbázisból (fejezet, szólap, cikk; kézi lista nem); (2) párhuzamos író a `oldalak.OldalGyar`-ral, az `export.py` váz kiterjesztéseként (becslés: egy szálon fejezet kb. 2 perc, szólap kb. 30 perc; 8 szálon 10–20 perc); (3) ami nem fér a statikus lapba: az interlineáris sor kapcsolója a böngészőbe kerül vagy kimarad, a paraméteres változatok (`?szo=`, `?ful=`, `?biblia=`, `?vers=`), a keresés és a fizetős blokk élő; (4) nginx: `try_files` a kész fájlra, különben a Flask; `gzip_static`; (5) kapu: az URL-lista egyezik a szerver útvonalaival, és mintalapok bájtra azonosak az élővel. Kb. 2,5–4 session-óra. A gépezet sablonfüggetlen: ma a régi olvasót fagyasztaná, az újraírás sablonjait ugyanígy viszi. Az élesítés a VPS-re kerüléskor számít (DT298). **A Fable-tanácsadó véleménye** (`naplok/FABLE_VALASZ_STATIKUS_OLVASO_2026-11-30.md`): csak az újraírásban, nem a mai olvasóra; a 2,5–4 óra a vázra igaz, kitehető állapotig 4–7 óra; hiányzik a szóra koppintás töredékeinek kezelése, a hivatkozás-ellenőrző kapu, a biztonsági fejlécek az nginxben, az atomi újraépítés jegyzékkel, a gyorsítótár-ürítés és a telepítés leírása; vers-lap helyett fejezet + horgony; az interlineáris adat fejezetenként külön statikus fájl, a választás `localStorage`-ban; fizetős tartalom semmilyen formában nem kerülhet a fájlba (kapu a blokkazonosítókra). Egy 5000 lapos, repón kívüli próbaépítés (kb. 1 óra) méri meg az építési időt, a memóriát és a helyigényt; **ez a 2. lépés elején fut, nem most** (a szerkesztő, 2026-11-30: „Majd az újraírásnál”). **Itt lép be a C:** a betűfájlok a licencekkel, a tokencsoportok, a választó logikája (a lap elején futó szkripttel, nem sütiből) és a tesztek. Az ágas előnézet indítható állapotban várja a következő lépést. | `design:design-system`, frontend-design (bekapcsolva), a C ág | — | 1 session, kb. 4–5 óra |
| **3. A hosszú tervezés az ágas előnézeten** | **Egy ülés, ameddig kell.** Élőben, a valódi adaton: **a bibliai navigáció nulláról** (könyv, fejezet, vers, ugrás igehelyre, előre-hátra, mobilon; stabil URL, statikus könyv- és fejezetlista, API nélkül), alapnézet (Károli), **szakasz-nézet (a kirakat, DT971)**, szókártya, mélységváltó, offline és „nincs megvéve” állapot, betű és szín. Közben, kérés nélkül: bírálat friss kontextusú alügynökkel (`design:design-critique`), kontraszt- és billentyűzet-ellenőrzés (`design:accessibility-review`), feliratjavaslatok (`design:ux-copy`); ezek javaslatként jönnek eléd. A végén a session leírja a jóváhagyott állapotot (blokkok, adatforrás, URL-séma, gyorsítótár-szabály, szélső esetek; `design:design-handoff`), és ebből lesz az építés briefje. | ágas előnézet, a `design:` skillek | **egy hosszú nézés**; a nézett hash a PR feje (DT886) | 1 hosszú session (Opus, high); a te időd egy ülés |
| **4. Építés és kapuk** | A teljes mag a brief szerint, a jóváhagyott szeletre építve. Gépi kapuk: kontrasztmérés az `arculat.json`-ból mind a 10 sémára világosban és sötétben, a 4 betűkészlettel; az ingyenes út (Károli, navigáció, alapszótár) kikapcsolt API-val is betölt; a jóváhagyott szelet nem romlik (visszaesés-kapu). | frontend-design, a kapuk | csak ha a kapu vagy a brief határa kérdést vet fel | a brief szerint |
| **5. Telefonos próba** | F134, a kész felületen. | — | te | a te időd |

### A skillek lépésenként

| Skill | Lépés | Mit csinál nálunk | Kimenet | Ki futtatja, mikor |
|---|---|---|---|---|
| — | 1. Blokkok | Skill nincs: a blokk-döntés a tiéd, a tervezőtáblán. | blokk-jegyzék (JSON → repó) | te, aszinkron |
| `design:design-system` | 2. Előkészítés | A design system (A) összevetése az elfogadott vászonnal (B) és a C ág tokenjeivel; a frissítés: betűkészlet- és színséma-csoport, Biblialex név, forrásjelölés (statikus / kliens / API) komponensenként, a megszűnt elemek ki. | frissített design system + a különbséglista a naplóban | az előkészítő session, az elején |
| frontend-design (bekapcsolandó bővítmény) | 2. Előkészítés és 4. Építés | A statikus szelet és a teljes mag kódja **a design system tokenjeivel** (nem a saját ízlésével); a választott betű és szín a lap elején futó szkripttel. | kód az ágon | az előkészítő és az építő session |
| `design:design-critique` | 3. Tervezőülés | Minden nagyobb nézetváltozat (navigáció, szakasz-nézet, szókártya, mobil) után egy friss kontextusú alügynök nézi a képernyőképet és a kódot: hierarchia, következetesség, használhatóság. | rövid javaslatlista, eléd, élőben döntesz | a tervező session, kérés nélkül, az ülés közben |
| `design:accessibility-review` | 3. Tervezőülés és 4. Kapuk | Az ülésen: kontraszt a választott sémákon, billentyűzet, érintési cél (≥ 44 px), jobbról balra írt héber. Az építésnél a leletből gépi kapu lesz: kontrasztmérés az `arculat.json`-ból mind a 10 sémára, világosban és sötétben, a 4 betűkészlettel. | élő javítás; CI-kapu | a tervező session; a kaput az építő session írja |
| `design:ux-copy` | 3. Tervezőülés | A feliratok javaslata a `feliratok.tsv`-be: üres állapot („ehhez a vershez nincs adat”), „angol eredeti”, „nincs megvéve”, offline, hibaüzenetek, HU és EN. | javaslat, te hagyod jóvá | a tervező session, az ülés végén egyben |
| `design:design-handoff` | 3. Tervezőülés vége | A jóváhagyott állapot leírása: blokkok, adatforrás, URL-séma, gyorsítótár-szabály, állapotok, töréspontok, szélső esetek. | az építés briefje (`/befogad`) | a tervező session, zárásként |
| `design:user-research`, `design:research-synthesis` | később | Próbaolvasói teszt a fizetős réteg előtt. | — | a te döntésed (külső közlés) |

A frontend-design bővítményt a 2. lépés előtt kell bekapcsolni: egy kattintás, ingyenes. A többi `design:` skill már elérhető.

**A te köreid:** a tervezőtábla kitöltése (aszinkron), egy hosszú élő nézés, és a telefonos próba. A korábbi két nézés és a külön feliratkör beolvad a 3. lépésbe.

**Később, nem ebben a körben:** `design:user-research` és `design:research-synthesis` a fizetős réteg előtt, néhány próbaolvasóval. Ez külső közlés, a te döntésed.

**Munkaigény** (a 0. lépésen és az építésen túl): kb. 2 session, a hosszú tervezőmenettel együtt 8–12 óra [becslés, ×1,7 nélkül].

## 3. Mikor lép be a C (a be nem olvasztott designok)

- **Most csak a 0. lépés** (mentés; kész). Merge most nem lehet. Az ág a régi szerverre készült, és 876 commitnyira lemaradt; a régi olvasóra az IRÁNY szerint nem költünk. A tartalma ráadásul nem fér a rövid design-sávba sem, mert JS-t, teszteket és szervert is érint.
- **A 2. lépésben** átültetve lép be: a tokenjei a design system frissítésének egyik bemenetei, a kódja pedig a statikus szeletbe kerül. A betűket és a színeket így a 3. lépésben már élőben, a valódi lapon nézed.
- **Utána** az ág és a worktree a te szavadra törlődik. Addig rögzített és védett.

## 4. Döntésre (a tiéd)

1. **A lánc.** Elfogadod-e a 0–5. lépést, a generátor után?
2. ~~**Mentés most.**~~ Eldöntve: „Igen, töltsd fel” (2026-11-30); kész.
3. **A navigáció kiindulópontja.** Mi a legnagyobb baj a maival? Mondd el néhány szóval; a 3. lépés ebből indul.
4. **A design system neve.** Javaslat: a „PaRDeS olvasó” a 2. lépésben „Biblialex olvasó” lesz, ugyanabban az artifactban.
5. **A tervezőtábla kitöltése.** Mehet-e már most, a generátorral párhuzamosan? Csak a te időd kell hozzá, kódot nem érint; ha a generátor után kezded, a 2. lépés addig vár.

## 5. Felmérési jegyzet — ne kelljen újra kutatni

*A szerkesztő (2026-11-30): „de mindezeket jegyzeteljük is, ne kelljen újra kutatni”. Ami 2026-11-30-án kiderült, forrással; új kutatás előtt ezt olvasd.*

**A design-skillek** (a `design:` bővítmény, Anthropic, be van kapcsolva; a hivatalos katalógusból, ts=2026-11-30):

| Skill | Mire való | Nálunk |
|---|---|---|
| `design:accessibility-review` | WCAG 2.1 AA: kontraszt, billentyűzet, érintési cél, képernyőolvasó | 3. és 4. lépés (fent) |
| `design:design-system` | a design system átnézése: égetett értékek, elnevezés, komponensváltozatok leírása | 2. lépés |
| `design:design-critique` | szerkezetes bírálat képernyőképen vagy mockupon: használhatóság, hierarchia, következetesség | 3. lépés |
| `design:design-handoff` | fejlesztői specifikáció a kész tervből: tokenek, állapotok, töréspontok, szélső esetek | 3. lépés vége |
| `design:ux-copy` | feliratok, hibaüzenetek, üres állapotok, gombfeliratok | 3. lépés |
| `design:user-research`, `design:research-synthesis` | felhasználói kutatás tervezése és összegzése | később, a te döntéseddel |

A bővítmény Figma-, Notion- és egyéb összekötői nincsenek hitelesítve, de egyik skillhez sem kellenek.

**Más design-skillek** (a szerkesztő kérdése: „ezek :frontend-design, Impeccable, Taste, Ui Ux Pro Max?”):
- **frontend-design:** az Anthropic hivatalos bővítménye a katalógusban (plugin „frontend-design”, upstream `anthropics/claude-plugins-official`, `plugins/frontend-design`; ts=2026-11-30). Kész felületet ír kódban, kidolgozott tipográfiával és térközökkel; nem bírál, hanem épít. Nincs bekapcsolva; a 2. lépés előtt kell. A saját ízlése helyett a design system tokenjeit kell használnia.
- **Impeccable, Taste, UI UX Pro Max:** a bővítmény-katalógusban nincsenek (keresés 2026-11-30). Közösségi GitHub-repókban terjednek; a leírásuk emlékezetből, nem ellenőrizve: design-nyelv és csiszoló parancsok; a gépies megjelenés elkerülése; kereshető stílus-, paletta- és betűpár-gyűjtemény. **Nem használjuk:** ellenőrizetlen külső forrásból kellene letölteni őket, és nálunk az ízlést a jóváhagyott design system és az `arculat.json` adja.

**A meglévő design-anyag** helye és állapota: az 1. pont táblája (A–E). Az artifactok listája (`Artifact list`) további régi olvasó-mockupokat is mutat (2026-10-13 – 10-22: párhuzamos, interlineáris, vers-elemző, névkártyás olvasó stb.). Ezek a régi olvasó előtti ötletek, a mai irányhoz nem kötelezők.

**Statikus lapgyártók és statikus keresés:** `naplok/OLVASO_STATIKUS_GENERATOR_FELMERES_2026-11-30.md` (2026-11-30). Röviden: a Biblialex-lapjainkat egyetlen kész eszköz sem gyártja le; a legkisebb saját kód a meglévő Python-generátor + Jinja2-sablonok + Pagefind Python-API + szűk service worker (kb. 8–12 session-óra). Tartalék út: Hugo (kb. 49 ezer lap 111 s alatt, 2023-as fórummérés). A Pagefind magyarra és görögre tövez, héberre nem. Mintának jó: a Free Use Bible API fejezetenkénti statikus JSON-ja és a SermonIndex Hugo-esete. **A második, hosszabb felmérés** (`naplok/OLVASO_STATIKUS_GENERATOR_FELMERES_2_2026-11-30.md`; a szerkesztő: „keressünk újra statikus gyártókat”, „inkább tartson tovább a kutatás”): **új sablon nem kell.** A repóban megvan a Flasktól független lapgyár (`oldalak.OldalGyar`) és az export-váz (`eszkozok/olvaso_szerver/export.py`, #76 M2; ellenőrizve 2026-11-30); ezt kell kiterjeszteni az összes lapra (URL-lista a DB-ből, párhuzamos író, nginx `try_files` élő tartalékkal): kb. 2,5–4 session-óra a 8–12 helyett. A Frozen-Flask, a Datasette, az Evidence, az Observable, a Quarto és a kész bibliai olvasók nem csökkentik a munkát (indok a fájlban). Gyors első lépésként a Cloudflare + nginx gyorsítótár 1–1,5 óra, de nem valódi statikus réteg. Nyitott: a vers-lapok (31 102) statikusak legyenek-e; a rétegváltás kliensoldalra kerül-e; a Cloudflare-szabály fiókművelet. A mért adat: `naplok/OLVASO_LASSUSAG_MERES_2026-11-30.md` (DB 1,18 GB; becsült építés fejezet kb. 2 perc, szó-lap kb. 30 perc egy szálon). **A keresés a meglévő keresőre épül** (a szerkesztő, 2026-11-30: „de van már működő kereső”): az `eszkozok/olvaso_szerver/kereses.py` (F76 M3, 2026-10-14 – 10-22: Strong-szám, magyar szó pontosan / szótári alakkal / Strong-ágon, magyar és héber frázis) a vékony API keresője marad (DT990: a keresés élő lekérdezés); a Pagefind csak kiegészítő lehetőség az offline vagy API nélküli útra, nem csere. A bemenet-tűrés továbbfejlesztése (F147, `F147_OLVASO_KERESO_BRIEF.md`: igehely-felismerés szóköz és vessző nélkül, magyarázó üres találat, elgépelés- és ékezetjavaslat) befogadva 2026-10-29, de nem indult; a main-en a keresőkód 11-24 óta nem változott (ellenőrizve 2026-11-30). VPS-re az olvasó nem került ki (az M6 a szerkesztő döntésére vár, DT298); a futó példány a helyi tükör (8765/8766/8768) az asztali checkoutból, amely a main 2026-11-24-i állapotán áll (#881). Nyitott: a Python-építés ideje 15–50 ezer lapra nem mért (egy 5000 lapos próbaépítés dönt), a héber keresés próbát kér, és a fizetős blokk nem kerülhet a statikus lapba.
