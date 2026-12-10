---
feladat: 296
cim: Egységes koordinációs munkafolyamat és a kontextusátadás hasznának mérése
kod: KOORDINACIOS_WORKFLOW
tipus: feladat
fazis: folyamat
modell: sonnet
sav: SYSTEMS
allapot: lezarva
alap: bcd6aa0e
merce_vakfolt: a teljes dokumentációs nyomvonal önmagában nem bizonyítja, hogy kevesebb token, várakozás vagy hiba keletkezik; a becsült megtakarítás nem mérés
szerkeszto_szava: „csináld meg” / „vizsgáld meg igazolt e a kontextus átadás haszna” (2026-12-10, chat)
ad: egyetlen, végrehajtható koordinációs folyamat, amely megőrzi az eredeti célt, kezeli a párhuzamosságot és az átadást, és mérhetővé teszi a ráfordítást és eredményt
kovetkezo: Te: opcionális jövőbeli mérés, ha összehasonlítható menetek rendelkezésre állnak
kovetelmeny: [KOV-F296-1, KOV-F296-2]
munka: folyamat
olvas: [CLAUDE.md, IRANY.md, MUNKAMENET.md, BRIEF_SABLON.md, CSAPDAK.md, DONTESEK.md, adat/SEMA.md, eszkozok/feladatok.py, eszkozok/teszt_feladatok.py, naplok/F241_IRANYITAS.md, naplok/FOLYAMAT_VS_MUNKA_MERES_2026-12-07.md, naplok/F243_TANULSAG_TERVEZET.md, naplok/F243_memoria_tabla.md, naplok/F243_jelentes.md, naplok/F241_GAZDA5_atado_2026-12-09.md, naplok/F241_GAZDA6_atado_2026-12-09.md, naplok/F291_jelentes.md, naplok/FABLE_KERDES_LASSITOK_2026-12-01.md, naplok/FABLE_VALASZ_LASSITOK_2026-12-01.md]
ir: [CLAUDE.md, MUNKAMENET.md, .claude/commands/kovetkezo.md, .claude/agents/kodolo-sonnet.md, .claude/skills/celorzo/SKILL.md, .gitignore, BRIEF_SABLON.md, adat/SEMA.md, eszkozok/feladatok.py, eszkozok/koordinacios_meres.py, eszkozok/teszt_feladatok.py, adat/kovetelmenyek.tsv, adat/koordinacios_menetek.tsv, naplok/F296_jelentes.md]
fugg: []
nem_fugg: [123, 156, 292]
---

# F296 — Egységes koordinációs munkafolyamat

*FELADATOK #296 · Modell: sonnet · v1 · 2026.12.10 · a szerkesztő kérése alapján*

## 1. Cél

A projektmunka koordinációja egy végigkövethető folyamatban működjön: az eredeti szerkesztői igényből legyen ellenőrizhető brief, abból kiosztott és ütközésmentes munka, a döntések és átadások maradjanak visszakereshetők, a lezárás pedig bizonyítsa az elfogadási feltételek teljesülését.

A koordinációs rendszer ne tekintse a dokumentum meglétét eredménybizonyítéknak. Minden fontos állításnál különüljön el a géppel ellenőrzött tény, a kézi mérés, a becslés és a tartalmi ítélet.

## 2. Hatókör

### Benne van

- A jelenleg szétszórt koordinációs szabályok és döntések egy folyamatábrába és végrehajtható munkarendbe rendezése; az ellentmondó szabályoknál a legutóbbi, forrással igazolt döntés az irányadó.
- A szerkesztői igény → követelmény → brief → munka → bizonyíték → független ellenőrzés → merge/lezárás lánc.
- Az integrátor, a munkát végző session, a végrehajtó, az elemző és a független ellenőr döntési határai.
- Párhuzamos munkák előzetes függőségi, fájlütközési, adatfogyasztói és erőforrás-vizsgálata; a legfeljebb két munkasession szabályának alkalmazása.
- A sessionindítás, modell/effort megválasztás, állapotjelzés, megállási pont, kontextusátadás, folytatás és lezárás egységes adatmezői.
- Költség-, token-, várakozás-, újragenerálás-, javítókör- és minőségi mérés. A kódolási token csak akkor jelenthető, ha munkamenet-adatból külön mérhető; becslésként nem címkézhető át mérésnek.
- A kontextusátadás hasznának bizonyíték-alapú értékelése, külön kezelve az automatikus tömörítés okozta információvesztéstől.
- Gépileg ellenőrizhető szerkezeti feltételek és az emberi tartalmi felülvizsgálat elválasztása.

### Nincs benne

- A jelenlegi irány (`IRANY.md`) vagy szerkesztői döntések megváltoztatása.
- A már rögzített, területspecifikus szabályok felülírása (például az értelmező próza „egy kéz” szabálya, kiadott lap jóváhagyása, modell- vagy VPS-korlátok).
- A munkák automatikus tartalmi jóváhagyása vagy annak állítása, hogy egy gépi ellenőrzés megérti az eredeti célt.
- Minden régi feladat visszamenőleges átírása. A visszamenőleges mintavétel csak az alapméréshez és a tanulságok ellenőrzéséhez kell.
- Külső üzenet, közzététel, merge vagy push felhatalmazás nélkül.

## 3. Tényalap és a kontextusátadás előzetes megítélése

Az alábbiakat a brief írásakor külön kell kezelni; a koordinációs szabály önmagában nem bizonyítja saját hasznát.

1. **A veszteség kockázata dokumentált.** A DT1079 szerint a 218c tervező gazdájánál a nem beállított cserehatár miatt automatikus tömörítés történt; a részletes kódértés elveszett (`DONTESEK.md`, DT1079; `naplok/F241_IRANYITAS.md`, D5). Ez a tömörítés kockázatát bizonyítja, nem az átadás megtakarítását.
2. **Átadás utáni folytatás dokumentált, de csak részleges eredménnyel.** A gazda 5 átadója F284 után előkészítette az F285-öt; a gazda 6 az F285-öt lezárta, a #1156 PR-ja bekerült, a main-en futó teljes kapu 53 lépésen 0 HIBA volt. Az utána indult F291 jelentése a 12 vizsgált helyből 6 javulását rögzíti, közülük 4-et a helyszám eltűntként számolt, de az egyik okát nem igazolta a mérce; további 6 helyen a munkát meg kellett állítani (`naplok/F241_GAZDA5_atado_2026-12-09.md`; `naplok/F241_GAZDA6_atado_2026-12-09.md`; `naplok/F291_jelentes.md`). Ez azt igazolja, hogy a munka átadás után folytatódott, de nem választja el az átadó hatását a gazda, a brief, a mérce és a kód minőségétől.
3. **Az új session betanulási költsége mérve van, a haszon nincs.** A 2026-12-05–07. heti mérésben 12 munkasessionből 10 első commitja előtt összesen 39,0 keret-egység fogyott; ez felső korlát, mert az első valódi munka is benne lehet. A 14 integrátor-session első commit előtti költsége összesen 25,0 egység volt. A 64 ezer token/session és a további 34 egység viszont becslés (`naplok/FOLYAMAT_VS_MUNKA_MERES_2026-12-07.md`, 2. pont). Ez költséget mutat, nem nettó hasznot.
4. **A rövidített memória nem azonos a jó átadással.** Az F243 tervezet szerint mintegy 60 tanulságot kellett 30 sor/4000 bájt korlátba sűríteni; egyes szabályok nem mindig betöltött repófájlba kerültek (`naplok/F243_TANULSAG_TERVEZET.md`, 1–2. pont). Az F243 memória-tábla kulcsszavas szabályhelyhez kötést dokumentál (`naplok/F243_memoria_tabla.md`, 28. sor), az F243 jelentése pedig rögzíti, hogy a memória a jelentés idején még változatlan volt (`naplok/F243_jelentes.md`, első mérési sor). Ez a kivonatolás korlátját és az állandó repóbeli forrás értékét támasztja alá; önmagában nem bizonyítja, hogy egy átadó a teljes kontextust veszteség nélkül továbbadja.
5. **Következtetés:** az átadó haszna **nem igazolt nettó hatásként**. A kockázatkezelési indoka erős, és van sikeres folytatási példa; ugyanakkor a váltás token- és betanulási költsége is mérhető. Nincs összehasonlítható, azonos feladatú folytatás/átadás mérés, és nincs olyan adat, amely a kontextusvesztésből megelőzött hibák számát vagy értékét számszerűsítené.

### A koordináció szempontjából releváns szabályleltár

| Terület | Hatályos szabály és forrás | F296 kezelése |
|---|---|---|
| Aktív munkaszálak | Egyszerre legfeljebb két futó szál; `IRANY.md` „Futó szálak”, `MUNKAMENET.md` párhuzamosítási szabályai. | Új munka előtt a kapacitást és a függéseket ellenőrizni kell; ez a korlát változatlan. |
| Fájl- és adatütközés | Kiosztáskor olvasási/írási fájlok, adatgazda és függés vizsgálandó; `BRIEF_SABLON.md`, `python eszkozok/feladatok.py fuggesek`. | Egy közös fájlnak egy aktív írója van; az adatfogyasztók sorrendje a kiosztás része. |
| Általános kontextusváltás | Körülbelül 300 ezer tokennél teljes átadó a lépéshatáron; `CLAUDE.md` 10. pont. | A váltás előtt ellenőrizni kell a tényleges keretet, a hátralévő munka becslését és az átadó forrásait. |
| Integrátor és területi gazda | Az integrátor nem cserél automatikusan; a területi gazda saját, friss döntése és küszöbe az irányadó; `IRANY.md` „Így dolgozunk”, `MUNKAMENET.md` „Lépéshatári átadás”, `naplok/F241_IRANYITAS.md`. | Nem vezetünk be egyetlen új, minden szerepre érvényes plafont; a szerep- és feladatszintű kivételek maradnak hatályban. |
| Brief és döntés | A cél, mérce-vakfolt, szó szerinti szerkesztői igény, döntési határ és megállás a briefben él; `BRIEF_SABLON.md`, DT952/DT1124. | A KOV-nyomvonal ezeket összeköti; a gépi kapu csak szerkezeti épséget ellenőriz. |
| Független ellenőrzés és merge | Az ellenőrzés a pontos PR-fejen, a projekt kapui és a fennálló jóváhagyási szabályok mellett történik; `CLAUDE.md`, `MUNKAMENET.md`. | A workflow megőrzi ezt a feltételt; PR és merge most nem készült, a merge utáni ellenőrzés ezért nem futott. |
| Token és ráfordítás | `keret_meres.py` JSONL `usage` adat, a korábbi heti mérés kézi munkasáv-besorolással; `naplok/FOLYAMAT_VS_MUNKA_MERES_2026-12-07.md`. | A mérő nyers tokent számol a megadott sessionökre; kódírási token nem választható külön, a kézi idő- és provenienciaadat nem lesz automatikusan mért adat. |

**Feloldott küszöbértelmezés:** a 300 ezres általános szabály nem írja felül az integrátor vagy a területi gazda dokumentált eltérését. A `CLAUDE.md`, az `IRANY.md` és az `F241` irányfájl együtt olvasandó; az F296 ezeket nem módosítja.

## 4. A kanonikus munkafolyamat

### 4.1. Igény rögzítése és feladatfelvétel

1. Az integrátor az eredeti kérés szó szerinti idézetét és forrását rögzíti; nem alakítja át a mérhető helyettesítő kedvéért.
2. Minden igényt külön `KOV-…` azonosítóhoz köt. A rekord legalább az eredeti idézetet, az értelmezett célt, a kötelező korlátot, az elfogadási feltételt és a bizonyítékot tartalmazza (`adat/kovetelmenyek.tsv`, SEMA 2.90).
3. A brief rögzíti az alapállapotot (`alap`), a vakfoltot (`merce_vakfolt`), az eredeti szerkesztői szót (`szerkeszto_szava`), a munkafajtát, az olvasott/írt fájlokat, a függéseket, az eredményt, a megállási pontokat és a következő lépést.
4. Az integrátor a cél és mérce összhangját tartalmilag felülvizsgálja. Ha a mérce az eredeti cél helyett csak könnyebben mérhető helyettesítőt mér, a brief nem indulhat.
5. Új briefet a `/befogad` vesz nyilvántartásba; a feladat végleges száma és állapota a generált `FELADATOK.md`-ben él. A brief a gazda kontextusában készül el csere előtt, ha a döntés anyaga ott van (DT1124).

### 4.2. Kiosztás és párhuzamosítás

Indítás előtt az integrátor rövid kiosztási táblát készít:

| Mező | Kötelező tartalom |
|---|---|
| Feladat / KOV-azonosító | mit teljesít |
| Felelős | egy gazda/session, aki az eredményért felel |
| Írási terület | pontos fájlok; megosztott fájl egy időben egy írónál |
| Függőségek | szükséges merge, adat, döntés vagy futás |
| Párhuzamosság | függetlenül indulhat-e; miért |
| Erőforrás | gép/gépsor, modell, effort, becsült token- és időigény |
| Ellenőrzés | elfogadási mérce, kapu, független olvasó |

- Egyszerre legfeljebb két munkasession futhat a meglévő döntés szerint; a felmérés is munkának számít.
- Párhuzamosan csak olyan feladat indulhat, amelynek írási területe és bemenete nem függ a másik még változó eredményétől. Közös adatfogyasztóknál előbb az adat gazdája és az átkötés sorrendje legyen rögzítve.
- Közös fájlok, lapgenerálás, nehéz teszt és gépsor kizárólagossága ütemezett. A session nem állítja le másik session futását.
- Minden munkához egy felelős gazda tartozik; az integrátor irányít és döntési útvonalat kezel, nem lesz még egy, párhuzamosan szerkesztő végrehajtó.
- Modellváltás futó session közben csak előre becsült költséggel és kifejezett jóváhagyással történhet; az indításkor kell a feladathoz illő olcsóbb modellt választani.

#### Alügynök vagy Agent Teams: repo-alapú alkalmassági döntés

**Döntés: előbb ugyanazon gazdameneten belüli modellbontás, Agent Teams pedig a közvetlen egyeztetést és a gyorsabb befejezést igénylő párhuzamos munkákhoz.** A F241 DT1064 már jóváhagyta az Opus-tervező/ellenőrző és Sonnet-kódoló felosztást; ennek külön kódoló alügynöke a `kodolo-sonnet`. Ez közvetlenül kezeli azt a felhasználói tapasztalatot, hogy több F241-gazdamenet ugyanazt a generátorkódot tanulta újra, és nem indít minden javításhoz új fő sessiont (`naplok/F241_GAZDA5_atado_2026-12-09.md`, `naplok/F241_GAZDA6_atado_2026-12-09.md`; `naplok/F241_IRANYITAS.md`, DT1064). A 2026-12-07-i mérés 14 integrátor-sessionnél 25,0 keret-egységet mért az első commit előtt; a 12 munka-sessionből 10-nél 39,0 egység volt az első commit előtti költség, de ez felső korlát, mert az első valódi munka is beleszámíthat. Ezek a koordinációs/kontextus-terhelés tényét mutatják, nem a Team hatását (`naplok/FOLYAMAT_VS_MUNKA_MERES_2026-12-07.md`, 2. pont).

Generátorcsomagnál egy kijelölt kódgazda egyszer elkészítheti és közvetlenül megoszthatja a kódtérképet, függéseket, hibafajtákat és bizonyítékokat; a többi tag csak ezután veszi át a saját, külön írási területét vagy tesztjét. Ez a Team várható előnye: csökkentheti a gazdamenetek közötti ismételt feltérképezést és az integrátor közvetítését. Nem szünteti meg teljesen a kontextusátadást, mert minden Team-tag külön session és külön kontextus; az első tag tudása nem válik automatikusan közössé. A hasznot itt a tartós kódtérkép és a célzott közvetlen üzenet adná.

Az Agent Teams közvetlen agent–agent kommunikációt biztosíthat, és a valóban független feladatok párhuzamos végzésével rövidebb falióra-időhöz vezethet; ez a cél szempontjából külön többlet, de jelenleg hipotézis, mert nincs repo-beli Team-előtte/utána mérés. A Team akkor illeszkedik, ha a résztvevők egymás köztes eredményét használják, a technikai egyeztetést közvetlenül végzik, és az egyes fájloknak kijelölt egyetlen írójuk van. A két szálra vonatkozó jelenlegi korlát nem az Agent Teams ellen szóló fő érv; a munkacsomagok és a meglévő erőforrás-korlátok együttesét kell figyelembe venni. A javasolt szereptábla ezért **feladatonként aktiválható felelősségi szerepek**, nem hat állandóan futó agent. Integrátor a Team lead marad; fejlesztő/elemző szerep csak elkülöníthető feladatnál indul; tesztelő és auditor elkülönül a szerzőtől; főkoordinátori és területi vezetői szerep nem ad új döntési jogot.

Az Agent Teams kísérleti, alapból kikapcsolt Claude Code-funkció; a közös projektbeállításban való bekapcsolás a névvel indított alügynököket is Teamként kezelheti, és külön agent-sessionök miatt nagyobb tokenköltségű. Emiatt ne legyen globális/alapértelmezett: csak az adott interaktív munkamenetben kapcsolódjon be, ha a brief legalább két önálló részfeladatot vagy párhuzamos, egymással egyeztetendő hipotézisvizsgálatot tartalmaz. Ezt a workflow javaslatként rögzíti, nem bizonyított költségcsökkentésként. Forrás: [Claude Code Agent Teams dokumentáció](https://code.claude.com/docs/en/agent-teams), ellenőrizve 2026-12-10.

### 4.3. Végrehajtás és állapot

- Egy munkasession egy feladatot és egy briefet visz; a munkát a brief fájljai és a PR állapotsora teszik visszakereshetővé, nem az integrátor memóriája.
- A gazda lépéshatárnál rögzíti: kész állapot, következő lépés, mérés/bizonyíték, nyitott kérdés, felhasznált idő és token, várakozás, döntés. A `fut` állapot nem helyettesíti a következő konkrét teendőt.
- Új tartalmi igény, határváltozás, új ID, kiadott lapot érintő módosítás vagy a briefben nem szereplő, visszafordíthatatlan döntés megállási pont. Az integrátor technikai kérdésben dönthet az érvényes felhatalmazás szerint; szerkesztői határ, irányváltás és más fenntartott döntés a szerkesztőé.
- A döntéshez azonosító, szó szerinti kérdés/válasz, dátum, döntéshozó, indok és érintett session/feladat tartozik. Új döntés/nyitott tétel az ágban csak helyőrzővel kerülhet be.

### 4.4. Kontextus és átadás

1. Az átadás nem automatikus cél, és a kontextusméret önmagában nem elégséges ok. A cserejelzés tartalmazza a felhasználást, a hátralévő munka becsült tokenigényét, az új értelmező munka meglétét, az elvégzendő következő lépéseket és azt, hogy az aktuális session folytatása biztonságosan elfér-e.
2. A hatályos feladatszintű küszöböket és kivételeket az `IRANY.md`, a brief és a `MUNKAMENET.md` együtt szabályozza. Ezeket a munka nem írhatja át; eltérés esetén a legújabb szerkesztői döntés az irányadó. A sessionváltás előtt ellenőrizni kell az automatikus tömörítés és a tényleges tokenhatár beállítását.
3. Ha a döntés anyaga a leköszönő sessionben van, előbb az készíti el a következő briefet és az indítási csomagot; az utód nem írhatja meg ezeket pusztán az átadó összefoglalójából (DT1124).
4. Az átadó a repóban lévő, forrással hivatkozott állapotra mutat; minden döntést, nyitott kérdést, futó parancsot, fájlírási határt és következő mérhető lépést megnevez. Nem másolja be nagy fájlok nyers tartalmát, és nem pótolja a forrásfájlokat.
5. Az utód első lépése: modell és ág/worktree ellenőrzése; aktuális `origin/main` és irányfájl beolvasása; átadóhivatkozások és nyitott kérdések ellenőrzése; alapmérés/PR/CI állapot ellenőrzése. Eltérést még munka előtt jelez.
6. A kényelmesen folytatható feladatot nem kell csak a szabály kedvéért átadni. A 100 ezer token alatti hátralévő igény és új értelmező munka hiánya esetén a jelenlegi szabály szerint a 400 ezres határig folytatás ajánlható; generátor-gazdára a saját irányfájl hatályos eltérése érvényes (DT1125, DT1067, F241 D5/D10/D13).
7. Az integrátor sessionváltása külön rend: az integrátor nem cserél automatikusan 300 ezernél vagy naponta; ha tényleges csere kell, az utód az irányító állapotból indul, az előd nem archiválja magát, és az átadó önálló.

**Proaktivitási lelet.** A „miért nem javasoltad / miért nem a teljes célt követted?” visszatérő kérdését a repo több időpontban rögzíti: 2026-12-01-én a szerkesztő már az integrátor diszpécser-szerepét és a proaktivitás hiányát kifogásolta (`naplok/FABLE_KERDES_LASSITOK_2026-12-01.md`, 1., 5. tény és 3. kérdés); 2026-12-09/10-én a generátor céljától a próbalapi foltok felé eltérő munkát kifogásolta (`naplok/F241_IRANYITAS.md`, D19–D20; `CSAPDAK.md`, „Mért kár”). Ez a jelen chatben ismét megjelent a teljes feladat folytatására vonatkozó kérésben. A visszatérés okára van közvetlen repo-bizonyíték: (1) a `CLAUDE.md` „Csak a kért lépés” és „Új ötlet” szabálya az új munkát szerkesztői engedélyhez köti; (2) a 2026-12-07-i DT1085 kifejezetten kikapcsolta az integrátor figyelő- és közvetítő körét, csak az eredményjelzések ébresztik (`MUNKAMENET.md`, „Az integrátor munkarendje”); (3) a látható helyszámra optimalizáló mérce laponkénti foltozást ösztönzött, míg a kért cél a generátor javítása volt (`CSAPDAK.md`, F243 és D20). Következtetés: nem a modell önálló kezdeményezőképességének hiánya az egyetlen, vagy fő magyarázat; a folyamat a hatókörön kívüli munkát bünteti, a célon belüli következő lépés folytatását pedig nem kényszeríti ki, és korábban a mérce el is terelte a céltól.

**Skill-lelet.** A repóban nincs `.claude/skills/` könyvtár vagy saját `SKILL.md`; vannak viszont projekt-parancsok a `.claude/commands/` alatt és célagentek a `.claude/agents/` alatt. A helyi Claude Code-profilban van fiókszinkronos `skill-creator`, `deep-research` és más általános skill, de nincs Bible-Study célkövető vagy generátorkód-skill; a VPS-sessionök ténylegesen betöltött személyes skilljeit a repo nem bizonyítja. A Fable 2026-12-01-i válasza a gazda-cseréhez készülő saját skillt nem tartotta megtérülőnek (`naplok/FABLE_VALASZ_LASSITOK_2026-12-01.md`, 4. szakasz), de ez nem vizsgálta a most feltárt visszatérő célkövetési hibát. Következtetés: a skill teljes hiánya nem magyarázza önmagában a reaktivitást; a hiányzó láncszem az, hogy nincs kötelező, feladattípushoz kötött skill-felderítés és nincs egy célőrző eljárás, amely a már engedélyezett cél következő lépését érvényesíti. A skill betöltése önmagában nem ad jogosultságot és nem pótolja a workflow-ban hiányzó cselekvési szabályt.

**Korrekció a briefen belül.** Az elfogadott KOV-cél minden szükséges, hatókörön belüli lépésre felhatalmazás: a gazda minden mérföldkőnél összeveti az állapotot az eredeti céllal, megnevezi és végrehajtja a következő engedélyezett lépést; nem kér újabb „mehet”-et egy már elfogadott brief részlépéseihez. Csak szerkesztői/fenntartott döntésnél, hatókörbővítésnél vagy tiltott visszafordíthatatlan műveletnél áll meg. Magas ítélőképességű kódterületnél az Opus-tervező/ellenőrző és Sonnet-kódoló bontás az elsődleges költségcsökkentő eszköz (F241 DT1064; `/kovetkezo` és `kodolo-sonnet`); Agent Teamet akkor adjon hozzá, ha a résztvevők közti közvetlen egyeztetés a párhuzamos munka vagy függésfeloldás miatt a befejezési időt is csökkentheti. A gyorsabb befejezés várható előny, nem repo-méréssel igazolt eredmény; mérni kell a falióra-időt, teljes tokeneket, javítóköröket és az elfogadási pontot.

### 4.5. Mérési napló és a haszon vizsgálata

Minden feladat jelentése ugyanazokat az adatokat adja meg, amennyiben a környezet szolgáltatja:

- modell, feladat, session/szerep, kezdő és záró idő, kontextus/token állapot a lépéshatárokon;
- teljes tokenfelhasználás; ha elérhető, külön input, cache-read/cache-write és output; kódírásra jutó token csak akkor, ha a forrásadat ténylegesen elkülöníti;
- első hasznos változtatásig vagy commitig eltelt idő/token; betanulás, tényleges munka és gépsor-várakozás külön oszlopban, ha szétválasztható;
- átadók száma, átadóírás és utód-betanulás költsége, átadó után visszakérdezések és újraolvasott források;
- módosított fájlok/elfogadási pontok, regressziók, review-leletek, javítókörök, CI/kapufutások és ismételt generálások;
- elkészült eredmény és határidő; minden becslés `becslés`, minden forrás nélküli következtetés `manual` címkét kap.

**Opcionális későbbi pilot:** ha a projekt később számszerűsíteni akarja az átadás költségét/hasznát, legalább három teljes, előre párosított menetet lehet gyűjteni. Egy párban azonos munkafajta és legfeljebb 1,5-szeres eltérésű, induláskor rögzített becsült sessionóra legyen; az egyik menetben legyen átadás, a másikban ne. Értelmező feladatot ne hasonlítsunk mechanikus kódoláshoz, és a minőségi kapuk ne lazuljanak. Ez a mérés jövőbeli kiegészítés: **nem feltétele ennek a feladatnak vagy a workflow bevezetésének**. A jelenlegi értékelésből is levonható és levonandó a következtetés: az átadás nettó haszna nincs okságilag igazolva. Ha nincs megfelelő összehasonlítás, „nem összehasonlítható” marad; nem állítható, hogy az átadás hasznos vagy káros.

Elsődleges mutató: **teljes feladatköltség a lezárt elfogadási pontig**, a gazda és utód tokenjeivel, átadóírással, integrátori munkával, várakozással, újragenerálással és javítókörökkel együtt. Másodlagos mutató a hibás/kimaradt döntés vagy cél, amelyet az átadás előzött meg, illetve az utód kérdései. Külön közlendő a medián és a feladatok nyers sora; kis elemszámnál nem állítható általános oksági hatás.

### 4.6. Független ellenőrzés, kapuk, merge

1. A gazda a brief elfogadási feltételeihez kötött változáslistát, mérési eredményt és nyitott pontokat ad át; az első jelentéssor a szerkesztő eredeti mondatára válaszol.
2. A kódellenőrzés és a tartalmi ellenőrzés nem azonos. A független ellenőr a diffet és a követelmény-bizonyítékot külön értékeli; a gépi kapu csak az általa lefedett tulajdonságot igazolja.
3. Minden ellenőri lelet sorsa: javítva, egy sor indokkal elvetve, vagy döntésre megállítva. Tartalmi vagy célhűségi kérdést nem lehet csendben elvetni.
4. A PR merge-feltétele a hatályos `CLAUDE.md`/`MUNKAMENET.md` szabály: pontos fejen zöld CI, szükséges független ellenőrzés lezárva, nyitott kérdések eldöntve, kiadott lap és felhasználói jóváhagyás védve; „bent” csak az `--is-ancestor` ellenőrzés után.
5. Merge után a main állapotot és a generált kimenetet ellenőrizni kell. Az integrátor vagy a feladat gazdája egy zárójelentésben összesíti az eredményt, költséget, eltéréseket és a maradékot.

## 5. Megvalósítási lépések

1. **Szabályleltár:** az 1–4. pont szerinti meglévő szabályok pontos forrásának táblája; ellentmondásnál idézett döntés, hatály és feloldás. Külön kiemelni a kontextusküszöbök szerep szerinti eltéréseit.
2. **Kanonikus munkafolyamat:** rövid folyamatábra és szerep-/döntési mátrix a `MUNKAMENET.md` megfelelő részeiben; a részletszabályok maradjanak egyetlen kanonikus helyen, másutt hivatkozással.
3. **Követelmény-nyomvonal:** briefmező, `adat/kovetelmenyek.tsv` séma, brief-mátrix, átadó- és jelentéshivatkozás; `feladatok.py ellenoriz` csak teljességet, formátumot és azonosítókapcsolatot kényszerítsen ki. A jelentés ezt külön nevezze meg, mint nem gépesíthető tartalmi ítéletet.
4. **Átadó hasznának mérési terv:** meglévő, valóban hozzáférhető tokenadat-források leltára; mezőszintű proveniencia; mintaválasztás és összehasonlíthatósági szabály. Ha a használati adat API-ja/naplója nem érhető el vagy a kódolási token nem választható le, a hiányt mondja ki; ne készítsen proxyból pontos tokenállítást.
5. **Minta és próba:** a workflow-t ezen a feladaton végig kell vezetni a brief → követelmény → megvalósítás → ellenőrzés → jelentés láncon. Átadásos folytatást csak akkor kell futtatni, ha a feladat ténylegesen sessionváltást igényel; a lépést nem kell mesterségesen előidézni. Az átadás hasznát mérő jövőbeli pilot külön, opcionális adatgyűjtés.
6. **Kapu és tesztek:** új mező és ellenőrzési esetek tesztje; a meglévő `eszkozok/teszt_feladatok.py` célzott lefuttatása. A változott dokumentáció/kapu projektellenőrzései is fussanak a `CLAUDE.md` szerint. Hibás vagy kétértelmű mérésnél a kapu álljon meg, ne adjon hamis zöldet.
7. **Független audit és javítás:** az auditor a briefet és az implementáció diffjét az eredeti szerkesztői igényhez viszonyítja; a saját fejlesztői session nem lehet az egyetlen jóváhagyó.
8. **Összevonás:** csak a hatályos merge-feltételek után. A feladat lezárásához nem kell PR-t nyitni, merge-elni vagy a későbbi összehasonlító pilotot bevárni; ha PR készül, annak ellenőrzési kapui változatlanul kötelezők.

## 6. Elfogadási feltételek

- [x] Az eredeti felhasználói igényből minden követelményhez egyedi azonosító, szó szerinti idézet, cél, kötelező korlát, elfogadási feltétel és bizonyíték vezet.
- [x] Az integrátor, gazda, végrehajtó, elemző és független ellenőr feladata, jogosultsága és döntési határa dokumentált, a meglévő döntések sérelme nélkül.
- [x] A párhuzamosítás előtti írási terület, adatfüggőség, gépsor és kapusorrend rögzítésének szabálya beépült; közös fájl egyidejű írását tiltja.
- [x] A megállási pontok, kérdésút, döntésforrás, brief-állapot és merge-feltételek végrehajtható munkarendben szerepelnek.
- [x] A kontextusátadó jegyzet követelményei és forráshivatkozásai rögzítve vannak; a döntésanyagot nem rekonstruálhatja az utód pusztán összefoglalóból.
- [x] Az átadás előnye nincs bizonyított tényként beállítva; a jelentés a bizonyítékokat, költséget és korlátokat külön kezeli.
- [x] A rendelkezésre álló források és korlátaik dokumentáltak; az átadás nettó hatását nem állítjuk bizonyítottnak. A jövőbeli pilot opcionális.
- [x] A brief-ellenőrző a nyomvonal hiányát/eltérését jelzi; a tesztek fedik a jó, hiányzó, ismétlődő és hibás azonosítójú eseteket.
- [x] A gépi ellenőrzés nem állít tartalmi célhűséget; a workflow ezt az emberi ellenőrzéstől elválasztja.
- [x] A PR-hez szükséges független ellenőrzés feltételei rögzítve vannak. Most nem készült PR, így ez a feltétel nem alkalmazandó.
- [x] A jelentés az eredeti igényre felel, közli a mért eredményeket, becsléseket, korlátokat és opcionális további mérést.

## 7. Döntésnapló

- A feladat nem módosíthatja önállóan az `IRANY.md` projektirányát, a szerepkörök már jóváhagyott döntéseit vagy a szerkesztő fenntartott döntési jogát.
- Ha a jelen brief és egy régebbi szabály eltér, előbb azonosítsa a legfrissebb dátumozott döntést. Nem hozhat létre párhuzamos, egymásnak ellentmondó küszöbszabályt.
- A kontextusátadás nettó haszna a jelenlegi bizonyítékok szerint nincs igazolva. A pilot lehet későbbi adatgyűjtés, nem lezárási feltétel; oksági eredményt csak tényleges összehasonlító mérés alapján szabad közölni.

## 8. Jelentés és átadás

Jelentés: `naplok/F296_jelentes.md`. Az első tartalmi sor szó szerint idézi a `szerkeszto_szava` mezőt, majd röviden válaszol rá. A jelentés külön táblában sorolja a bizonyítéktípust (mért/becslés/manual), eredményt és korlátot. Ha PR készül, a független ellenőr jelentése szó szerint kerül bele. A végén ≤20 soros zárás; az opcionális későbbi pilot nem lezárási feltétel.

## Követelmény-nyomvonal

| Azonosító | Értelmezett cél | Kötelező korlát | Elfogadási feltétel | Bizonyíték |
| --- | --- | --- | --- | --- |
| KOV-F296-1 | teljes koordinációs munkafolyamat megvalósítása | csak repo-módosítások, nincs push vagy merge | dokumentált folyamat és gépi nyomvonal-ellenőrzés működik; a tesztek zöldek | diff, MUNKAMENET, brief-ellenőrző tesztfutás |
| KOV-F296-2 | az átadás hasznának bizonyíték-alapú értékelése és mérési eszköz | nettó oksági hatás nem állítható kontrollált összevetés nélkül | a meglévő bizonyítékok és korlátaik dokumentáltak; a nettó haszon nincs bizonyítottnak feltüntetve; jövőbeli pilot nem lezárási feltétel | F296 zárójelentés, mérési séma, repo-források |
