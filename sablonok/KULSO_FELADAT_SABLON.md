# Külső modellnek (Codex, DeepSeek) szóló feladat — sablon

*Felvette: az F241 orkesztrátora, a szerkesztő kérésére, 2026-12-16. A szerkesztő megfigyelése: „megfogalmazása most a legjobb … ongoing goalra és todokra bontotta, ez egyik feladatnál sem tette”. A minta: `naplok/KULSO_DEEPSEEK_ALVIL_visszhang_kerdes_2026-12-16.md`. A külső modell válasza adat, nem döntés (`CSAPDAK.md` „Külső modell (Codex)”).*

## Ami a mintát a többitől megkülönbözteti

1. **A címben a cél és a forma.** Például: „… (egymásra épülő csomag)”. A modell már az elején tudja, hogy több lépés vár rá.
2. **Saját szakaszcím a lépésláncnak, a megállási feltétellel.** A minta címe: „A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott”. Ez cél, mérföldkövek és kapu egyben.
3. **Minden lépés saját alcím (`### 1.`, `### 2.` …)**, nem egy közös „Lépések” felsorolás pontja. Ebből lesz a modell teendőlistája.
4. **A lépés terméke a következő lépés bemenete.** Az 1. lépésnek saját kimeneti fájlja van, a 2. erre épül. A köztes eredmény kézzelfogható, ezért a modell ellenőrzőpontként kezeli.
5. **Lépésenként a megállás oka kimondva.** Például: „Ha a szabály két úton is olvasható, vagy a lánc üres, itt állj meg.” Az üres eredmény elfogadott.
6. **A hatókör határa kimondva.** Például: „A LXX-oszlop nem a te feladatod.”
7. **Minta és korábbi bírálat megnevezve.** A meglévő sorok, és az ellenőri jelentés, hogy mit kifogásoltak.
8. **A meglévő szkriptek átadva** (a szerkesztő, 2026-12-16: „Máskor ha van valamire scriptünk adjuk át”). Külön szakaszban: melyik `eszkozok/` szkript mit csinál, melyik alparancs futtatható csak olvasva, és mit tilos futtatni írással vagy letöltéssel. Saját kódot a külső modell csak ott ír, ahol nincs meglévő szkript, és ezt az összesítő megnevezi. A kiíró a kiírás előtt `eszkozok/`-ban rákeres (`grep -l`), van-e már eszköz a lépéshez.
10. **Fizetős API-feladatnál a kiírás előtt költségbecslés** (a szerkesztő, 2026-12-16: „kár volt ezt elpocsékolni, te is jelezhetted volna”: egy Opus-ügynök 13 tételen kb. 9 USD-t fogyasztott, korlát nélkül). A becslés bemenete: a tételek száma, a bemenet mérete tételenként és a modell ára; ezt ×1,7-tel kell szorozni, és a kiírásban a szerkesztő elé kerül. A forma **tételenként egy, kóddal előre összerakott kérés**, nem ügynöki hurok. Lépcsőzés: olcsó modell az első körben, drága csak a vitás tételekre. Batch, ha nem sürgős. A költéshatár **kemény korlát a Console-on vagy a harnessben**, nem a modellre bízva. A 300 KB fölötti forrásfájl soha nem megy egészben a kontextusba.
11. **DeepSeekben (DSH) a többlépéses feladat csapatmódban fut** (`/agent-teams`; a szerkesztő, 2026-12-16: „ez jobb futás mint a sima subagent-es”). Az ok: átláthatóság, folytathatóság, jóváhagyás indulás előtt. **A hatékonysága (idő, költség) nincs mérve.** A projekt maga sem közöl mérést (README, 2026-12-17), és a mi egy-egy futásunk különböző feladaton ment. Csapatfutásnál a tagonkénti tokenhasználat és az idő az összesítőbe kerül, hogy idővel összevethető legyen. A kiírás lépései lesznek a feladatgráf. A beosztás:
    - **pro megvalósító** a kódra és az ítéletre;
    - **flash gyűjtő** a tömeges kiolvasásra (ítéletet nem hoz);
    - **pro ellenőr** `review`/`verification` feladattal, „pass” ítélettel;
    - **effort**: mechanikus megvalósítás és mérés `medium`; `high` csak az ítélő/ellenőrnek és a határ-/tervezésmunkának (`MUNKAMENET.md` „Sessionindítás”); fizetős, nem sürgős gyűjtés/mérés `low`/`off`-ra vehető;
    - **verifikáció és sandbox**: a tag munkamappája `workspace-write`; a Windows ACL-háttér így `partial` védelemmel fut, és a workspace-gyökéren öröklődő tiltó ACE miatt a munkamappán belül is csak a legfelső szintre lehet írni — beágyazott könyvtár létrehozása és bármilyen törlés `PermissionError [WinError 5]`. A valódi alfolyamatot (`sys.executable`) indító teszt `tempfile.mkdtemp`-je a rendszer-TEMP-be ír, amit ugyanez tilt. Ez DSH-confinement, nem kódhiba; nincs olyan beállítás, ami a Windows-alfolyamatok írását bővítené, egyedül a `danger-full-access` lépi át. Ezért az ilyen tesztet csak a kapitány futtatja, egyetlen `danger-full-access` eszkalációval, TMP-felülírás nélkül (a teszt a saját tempjét a `tearDown`-ban törli); a tag a kódot és a teljes diffet adja, tesztfuttatást nem bízunk rá.

    A függés nélküli lépések **külön tagra** kerülnek, hogy párhuzamosan fussanak (egy tag egyszerre egy feladatot tart). **A feladatgráf utolsó feladata mindig a kimenetek megírása** (az összevont diff és az összesítő, a kérdésfájl „Kimenet” és „Összesítő” szakasza szerint), saját felelőssel, a `review` előtt. Ennek hiányában a kapu-gyorsítás csapata (2026-12-17) mind a hét feladatot lezárta, `pass` ítélettel, de a két végső fájlt senki nem írta meg. A jóváhagyás kézi. Az állapotkönyvtár (`stateDir`) és minden ideiglenes mappa **a repón kívül** van. A kiírás első sora: „Csak ezt a feladatfájlt hajtsd végre; más kérdésfájlt ne kezdj el.”
12. **Próba vagy mérés csak jóváhagyott próbatervvel** (a szerkesztő, 2026-12-20: „ez megint nagy pocsékolás volt”, „Ez kerüljük el a jövőben”). Az eset: egy MiniMax-próba három futása egymás után hiúsult meg, mindegyik hibája csak a futás után derült ki: (a) ügynökhurok mentés nélkül, 137 hívás, kb. 5,2 M token, eredmény nélkül; (b) hiányzó effort-paraméter, az M4 alapértelmezett `max`-szal futott; (c) kivonatos bemenet, amelyből a helyes válasz nem volt eldönthető, és a tételek többségének a megoldása sem volt ismert. Ezért külső modell (próba, mérés, ellenőri kör) indítása előtt a kiíró egy rövid próbatervet tesz a szerkesztő elé, és csak a jóváhagyása után indít:
    - **mit mér** a próba, és mi a siker mércéje;
    - **ismert megoldás:** mely tételeknek tudjuk a helyes válaszát (csak ezek pontozhatók; a többi modell ítélete nem igazság);
    - **eldönthető bemenet:** a válasz a modellnek adott bemenetből eldönthető-e (kivonatnál tételenként minden hivatkozott adat benne van);
    - **a hívás alakja:** közvetlen, eszköz nélküli hívás, streaminggel és azonnali mentéssel; az effort kifejezett paraméterként (MiniMaxnál `output_config.effort`), nem a kliensre bízva; ügynökhurok csak indokkal, lépés- és időkorláttal;
    - **ráfordítás:** a hívások száma és a token nagyságrendje (×1,7, 10. pont), és a megállási szabály.
    - **adatelőkészítésnél** a próbaterv előtt egy Sonnet-alágens lefuttatja a repó determinisztikus lépéseit; próbaterv csak a maradékra készül, Sonnettel (F241 D50).
13. **Kódoló vagy ítélő külső modellnél a mérce és a szabály előbb a teljes adaton** (a szerkesztő, 2026-12-21: „Miért hibázik ennyit a Minimax? Jól lett neki megfogalmazva a feladat?”, majd: „mehet”). Az eset (#1317): a MiniMax első futása minden tesztet zöldre hozott, közben a teljes táblán 91 jó glosszát rontott el. Egy példákból írt szabály általános formában 45–50 jó értéket rontott volna, öt esetre pedig nem volt szabály. A kiíró ezért a kiírás előtt:
    - **változás-kaput tesz a mércébe a teljes táblán:** csak név szerint engedett helyen változhat érték, minden más változás bukás;
    - **a szabályt maga futtatja a teljes adaton**, és a kiírásba írja, hány helyet érint; példákból írt szabály mérés nélkül nem adható ki;
    - **minden ki nem mondott esetre alapértelmezést ad:** ha nincs szabály, az érték üres, és a modell `RÉSZLEGES: <kérdés>`-sel megáll, nem kódol tételenkénti kivételt;
    - **a feladat területének `CSAPDAK.md`-szakaszát** (pl. „Adatkorlátok”, verszámozás) és a vonatkozó döntéseket az előszóba másolja, mert a klónban a repó szabálytudása nincs meg (#1340: Károli/MT-verskeverés és arámi álpozitív).
9. **Egy kiírás, utólagos rész nélkül.** A később hozzáírt „2. rész” kiegészítés nem lesz a modell tervének része: a modell az eredeti, egylépéses feladatra tervez.

A többi kiírás egy „Lépések” felsorolást és egy közös kimenetet adott, ezért a modell egy feladatnak látta. Ez megfigyelés a kiírások különbségéből, a modell belső működését nem mértük.

## Váz

```
# Feladat a <modell>nek — <tárgy> (<egymásra épülő csomag | egylépéses>), <dátum>
*Kiadta: … a szerkesztő szavára („<szó szerint>”). Alap: <döntés/tétel>. A kimeneted <jelöltlista/kinyerés>, nem végleges adat.*
**Modell:** fő menet `<név>`, `effort=<szint>`; második kéz alágense: `<név>` (Codexben: fő menet `gpt-6.1-sol` (a luna lassú, a szerkesztő, 2026-12-16), alágens `gpt-5.6-luna`; **astra soha**, mert nem fér az 5 órás keretbe — a szerkesztő, 2026-12-16; a modellt mindig névvel).

## Meglévő szkriptek — ezeket használd, ne írj újat helyettük
(szkript · mit csinál · mi futtatható olvasva · mi tilos)

## Munkamód — kötelező
(csak olvas; pontosan mely új fájlokat írja; nem commitol, nem pushol; TSV: split('\t'); tanú nélkül nincs ítélet; hiányt nem tölt ki)

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott
### 1. <lépés> — bemenet, szabály, **kimenet: <fájl>**, megállási feltétel
### 2. <lépés, az 1. kimenetére építve> — …
### 3. …
(ami nem a modell feladata, itt kimondva)

## Kimenet
(fájlonként oszlopok vagy szerkezet; fejléc: KÜLSŐ VÉLEMÉNY | modell=<tényleges> | ts=…)

## Összesítő
(számok; ahol megállt, miért; „Amit nem tudtam eldönteni”)
```
