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

Minden lépés a generátor lezárása után indul (`IRANY.md` 1. szál), kivéve a 0. lépést. Egy lépés = egy session, egy kis PR. A design-skillek a `design:` csomagból jönnek; a frontend-design az Anthropic hivatalos bővítménye, az 5. lépésnél kell bekapcsolni.

| Lépés | Mi történik | Eszköz | Ki dönt | Session-idő |
|---|---|---|---|---|
| **0. Mentés — kész** | A C ág fent van a távoli tárolóban, PR nélkül, csak mentésként (`cd14c899`, 2026-11-30; a szerkesztő: „Igen, töltsd fel”). A main-en semmi nem változott. | `git push` | te (megvolt) | — |
| **1. Leltár és a design system frissítése** | Háromirányú összevetés: A (design system) ↔ B (elfogadott vászon) ↔ C (az ág tokenjei). A különbséglista alapján az A frissül: betűkészlet- és színséma-tokencsoport, a Biblialex név, a megszűnt elemek ki. **Minden komponens forrásjelölést kap: statikus / kliens / API.** A tokenek továbbra is gépi úton jönnek: az `arculat.json` az egyetlen forrás, a szinkron egyirányú. | `design:design-system` | technikai: a session; a név és a kimaradó elemek: te | 1 session, kb. 3 óra |
| **2. Elrendezés** | A tervezőtáblán (D) jóváhagyod a blokk-elrendezést. Utána mockup a Design-vásznon, a frissített design systemmel: **a bibliai navigáció, nulláról** (könyv, fejezet, vers, ugrás igehelyre, előre-hátra, mobilon is), alapnézet (Károli), **szakasz-nézet (a kirakat, DT971)**, szókártya, mobil, offline és „nincs megvéve” állapot. Minden blokkon látszik a forrásjelölés. **A navigáció API nélkül működik:** könyvenként, fejezetenként és versenként stabil URL, a könyv- és fejezetlista statikus fájl, az „ugrás igehelyre” a böngészőben értelmeződik; szervert csak a szabad szöveges keresés kér, vagy azt is statikus index (pl. Pagefind) váltja ki. Offline: az app-héj és a legutóbb olvasott fejezetek (PWA, szűken). | Design-vászon | **te**: az elrendezés | 1 session, kb. 4 óra; a te időd: 1 nézés |
| **3. Bírálat, utána a te nézésed** | Friss kontextusú bírálat a mockupon (hierarchia, következetesség, használhatóság), a javítás a vásznon. Utána egy nézés eléd, a döntések táblájával. | `design:design-critique` | **te**: a végső mockup | < 1 session; a te időd: 1 nézés |
| **4. Specifikáció** | A jóváhagyott mockupból fejlesztői specifikáció: tokenek, blokkok, állapotok, töréspontok és szélső esetek (nincs magyar, jobbról balra írt héber, offline, nincs megvéve), valamint blokkonként **az adatforrás (statikus / kliens / API), az URL-séma és a gyorsítótár-szabály**. Ebből lesz az újraírás briefje (`/befogad`). | `design:design-handoff` | integrátor: a brief | < 1 session |
| **5. Építés** | **Előbb egy szelet:** egy fejezet, egy szó-lap és egy motívumcikk a generátor kimenetéből, statikusan, mélységváltóval, stabil URL-lel (a vélemény 2. lépése); csak ha ez beválik, jön a teljes mag a specifikáció szerint. **Itt lép be a C:** a betűfájlok, a tokencsoportok, a „Megjelenés” menü logikája és a tesztek átültetése. A választott séma ma sütiből, szerveroldalon rajzolódik ki elsőre; a statikus magban ez a böngészőben dől el, a lap elején futó rövid szkripttel (különben az első pillanatban rossz színnel villan fel a lap). Utána a C ág a te szavadra törölhető. | frontend-design (bekapcsolva), a C ág | a session; a brief határa | a brief szerint (az újraírás része) |
| **6. Kapuk** | Akadálymentességi ellenőrzés: kontraszt mind a 10 séma világos és sötét változatán, a 4 betűkészlettel, valamint billentyűzet, érintési célok, jobbról balra írt szöveg. A lelet **gépi kapuvá** válik (kontrasztmérés az `arculat.json`-ból, CI-ben), nem szabálylistává. **Új gépi kapu: az ingyenes út (Károli, navigáció, alapszótár) kikapcsolt API-val is betölt.** A feliratok szövegeinek átnézése: üres állapot, „angol eredeti”, előfizetés. | `design:accessibility-review`, `design:ux-copy` | a feliratok végső szövege: te | 1 session |
| **7. Telefonos próba** | F134, a kész felületen. | — | te | a te időd |

**Később, nem ebben a körben:** `design:user-research` és `design:research-synthesis` a fizetős réteg előtt, néhány próbaolvasóval. Ez külső közlés, a te döntésed.

**Összesen** a 0. lépésen és az építésen túl kb. 4–5 session, 12–15 óra [becslés, ×1,7 nélkül]. A te időd: az elrendezés, két nézés és a feliratok.

## 3. Mikor lép be a C (a be nem olvasztott designok)

- **Most csak a 0. lépés** (mentés; kész). Merge most nem lehet. Az ág a régi szerverre készült, és 876 commitnyira lemaradt; a régi olvasóra az IRÁNY szerint nem költünk. A tartalma ráadásul nem fér a rövid design-sávba sem, mert JS-t, teszteket és szervert is érint.
- **Az 1. lépésben** a tokenjei a különbséglista egyik oldalát adják (mi van kódban, ami a design systemből hiányzik).
- **Az 5. lépésben** átültetve lép be az új magba; ott a licenc-README és a tesztek is jönnek.
- **Utána** az ág és a worktree a te szavadra törlődik. Addig rögzített és védett.

## 4. Döntésre (a tiéd)

1. **A javaslat sorrendje.** Elfogadod-e a 0–7. lépést, a generátor után?
2. ~~**Mentés most.**~~ Eldöntve: „Igen, töltsd fel” (2026-11-30); kész.
3. **A navigáció kiindulópontja.** Mi a legnagyobb baj a maival? Mondd el néhány szóval; a mockup ebből indul.
4. **A design system neve.** Javaslat: a „PaRDeS olvasó” az 1. lépésben „Biblialex olvasó” lesz, ugyanabban az artifactban.
