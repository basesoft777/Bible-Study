<!-- proveniencia: scope=a koordináció megtartása a javítás alatt | forras=OpenRouter google/gemini-4-argon (kért: google/gemini-4-argon), provider=Google | ts=2026-12-05T22-22-22 -->
# Kérdés a kódolásra szánt csúcsmodellnek: a koordináció megtartása

**Szüntessétek meg a repón kívüli, scp-zett döntésfájlokat és a láncolt átadókra épülő memóriát: minden állapotot, tervlépést és ügynök-kommunikációt kényszerítsetek git-alapú, CI-kapuval védett kanonikus TSV-táblákba, mielőtt az új módszer elindul.** [K]

---

### 1. A koordináció szétesésének legnagyobb kockázatai (Rangsor)

1. **A repón kívüli döntésfájl és a kézi `scp` + `md5` szinkronizáció összeomlása (Kritikus)**
   *Tények:* A gazdák döntései egy 62 KB-os, 26 szakaszos, repón kívüli fájlban (`INTEGRATOR_DONTESEK_218c.md`) élnek, amelyet az integrátor Python-szkripttel (CRLF-re ügyelve) szerkeszt, majd `scp`-vel másol a VPS-re és `md5`-tel ellenőriz (`Integrátor-átadó`, 1. bek.) [T]. Ez nyíltan szembemegy a saját szabályotokkal: „repón kívüli jegyzet nincs” (`MUNKAMENET.md` „Az integrátor munkarendje / Két gép”) [T], miközben a `CSAPDAK.md` („Két gép / Üzenet a VPS-ről”) szerint ez „átmenet, nem szabály” [T].
   *Következtetés:* 15–30 session-óra alatt további ~6–10 integrátor- és ~15 gazda-csere lesz [K]. Egyetlen elfelejtett `scp`, elrontott 3. sor vagy elcsúszott hash miatt a VPS-en futó gazda elavult utasításból fog dolgozni, ami 50 perces újragenerálásokat tesz tönkre [K].

2. **Kontextusszennyezés és fókuszvesztés az olvashatatlan `IRANY.md` és a láncolt átadók miatt (Magas)**
   *Tények:* Az `IRANY.md` „Futó szálak” szakasza ~5 000 bájt egyetlen bekezdésben, 8 darab beágyazott „kivétellel” (`IRANY.md` „Futó szálak”) [T]. A Z16 kör 9 gazdát és 8 láncolt átadót fogyasztott el, ahol a 8. gazda még mindig a 7. átadó 8. pontjára és annak scratchpadjára hivatkozik (`naplok/F241_Z16_ATADO_8.md` „Állapot”, „Munkamód”) [T]. Az integrátor ma 3-szor, összesen 23-szor cserélt (`A gazdáknak szóló döntésfájl`, 3. sor) [T].
   *Következtetés:* Az LLM-ek figyelmi mechanizmusa (attention) elvérzik az 5 000 bájtos, többszörösen felülírt folyószövegen („kivétel kivétele”) és a 8 generációs „telefonjáték” átadókon [K]. Az ügynökök hallucinálni fogják a hatókört, vagy kiesnek belőle (ahogy a 2. gyökér Sol-terve is kiesett korábban az átadókból: `IRANY.md` „Futó szálak / Második kivétel” [T]) [K].

3. **Terv-valóság szakadás az elavult `adat/terv_lepesek.tsv` miatt (Magas)**
   *Tények:* A CI-vel védett `adat/terv_lepesek.tsv` a 241-es szálon Z15-nél megáll; sem a 9 sessiont felemésztő Z16, sem az új módszer (DT-F241jm) nincs benne (`adat/terv_lepesek.tsv`) [T].
   *Következtetés:* A kanonikus terv vakon repül; az új módszer 5–6 fázisa gépi sorvezető nélkül szét fog esni az átadások során [K].

4. **Kommunikációs vakság a két gép között (`SendMessage` blokkolás és 400 karakteres hack) (Közepes/Magas)**
   *Tények:* A VPS-ről érkező `SendMessage`-et az app visszatartja (`CSAPDAK.md` „Két gép / Üzenet a VPS-ről”) [T]. A 8. gazda kérdése a #75-ről emiatt nem lett visszaigazolva (`naplok/F241_Z16_ATADO_8.md` „Nyitott kérdések 1.”), korábban a 15. gazda javaslata is beragadt [T]. A kerülőút a záró üzenet első 400 karaktere + fájl az ágon [T].
   *Következtetés:* Az aszinkron, félvak üzenetküldés üresjáratot vagy rossz feltételezésből indított 50 perces futásokat okoz [K].

5. **Gépsor-torlódás és rejtett környezeti függőségek a VPS-en (Közepes)**
   *Tények:* A 8. gazda 25 percet várt a gépsorra egy másik session 1 órás `push_elott.py` futása miatt, és az alaplapokat a 7. gazda lokális scratchpadjából másolta (`naplok/F241_Z16_ATADO_8.md` „Munkamód”) [T].
   *Következtetés:* Bár a gyors próba 41 mp-re csökkenti a 3 lap generálását (`Integrátor-átadó` „Új a kódolómodellek válaszából”) [T], a scratchpadokba rejtett bázisállapotok és a rosszul ütemezett teljes kapuk továbbra is órákat égetnek el [K].

---

### 2. Az előző integrátor négy javaslatának bírálata

1. **Tervlépés-tábla (`terv_lepesek.tsv`) használata átadók helyett:** **MÓDOSÍTVA.**
   A lépések, állapotok, PR-ok és a 20 órás megállási pont mércéjének felvétele az `adat/terv_lepesek.tsv`-be kötelező (`adat/terv_lepesek.tsv`) [T, K]. Az átadót azonban nem lehet teljesen elhagyni, mert egy futó PR közbeni 300 ezres kontextus-csere (`IRANY.md` „Így dolgozunk”) technikai részmegoldásokat hagy hátra; ehelyett az átadó egyetlen, felülíródó állapotfájl legyen (`naplok/F241_AKTIV_ATADO.md`), láncolás (`_1`..`_8`) nélkül [K].

2. **Döntések az ágon (`dontesek/uj/` és `naplok/`) a repón kívüli jegyzet és `scp` helyett:** **MÓDOSÍTVA.**
   Az `scp` és a 62 KB-os repón kívüli fájl (`Integrátor-átadó`, 1. bek.) azonnali elhagyása életmentő [T, K]. Viszont ha az integrátor a futó gazda *saját ágára* commitol döntést, az git pull/push ütközést okoz a VPS-en dolgozó gazdánál; ezért az integrátor a döntéseket és a briefet a `main`-re (vagy a `terv_lepesek.tsv` bemeneti oszlopába) commitolja, a gazda pedig onnan olvas (`git fetch origin main`) [K].

3. **Egyszerre egy generátor-író; a következő gazda készenlétben a mostani kör beolvasztásáig:** **IGEN.**
   Az alkalmazás korlátja miatt esemény-indította fordulóban nem indítható session (`MUNKAMENET.md` „Az integrátor munkarendje / Sessionindítás”) [T], a közös generátorfájlok és az egyszerre 1 lapgen-osztályú futás korlátja (`CSAPDAK.md` „Két gép”) [T] miatt pedig a párhuzamos generátor-írás garantált merge-konfliktust és gépsor-dugót okozna [K].

4. **Minden PR első sora (Mérce · Állapot · Következő · Akadály) és naponta egy irány-lap-sor az állapotról:** **MÓDOSÍTVA.**
   A PR első sora már most is szabály (`IRANY.md` „Így dolgozunk”) [T], ezt CI-kapuval kell kikényszeríteni [K]. Azonban az `IRANY.md`-be tilos napi állapot-sorokat írni: a fájl már most is 5 000 bájtos bekezdést tartalmaz (`IRANY.md` „Futó szálak”) [T]; a napi operatív állapot helye az `adat/terv_lepesek.tsv`, az `IRANY.md`-t radikálisan tömöríteni kell [K].

---

### 3. Mi hiányzik, és mit kell elhagyni?

**Hiányzó, gépi kapuval védett mechanizmusok (nem emlékezeten múlik):**
1. **Bemenet- és átadó-őr kapu a `terv_lepesek.tsv`-hez:** Az `IRANY.md` („Futó szálak / Második kivétel”) már említi a lépés bemenetének sorhoz kötését [T]. Az `adat/terv_lepesek.tsv` kapjon egy `bemenet_fajl` és egy `merce` oszlopot [K]. A `push_elott.py` buktassa el a PR-t, ha (a) a PR nem hivatkozik nyitott `terv_lepesek.tsv` lépésre, (b) a lépéshez nincs létező `bemenet_fajl` a repóban, vagy (c) új sorszámozott átadó (`*_ATADO_[0-9]*.md`) keletkezett egyetlen, felülírt `naplok/<SZAL>_ATADO.md` helyett [K].
2. **Strukturált kérdés-válasz (Q&A) csatorna gitben a `SendMessage` helyett:** Mivel a VPS `SendMessage` megbízhatatlan (`CSAPDAK.md` „Két gép / Üzenet a VPS-ről”) [T], vezessetek be egy `adat/nyitott_kerdesek.tsv` fájlt (`kerdes_id`, `ag`, `kerdes`, `opciok`, `valasz`, `allapot`) [K]. Ha a gazda elakad, ide ír és pushol; a CI jelzi a nyitott kérdést; az integrátor a választ commitolja. Nincs elveszett üzenet, nincs 400 karakteres csonkolás [K].
3. **Gyors próba (`--gyors-lapok`) bekötése a helyi/VPS pre-push hookba:** Az integrátor-átadó rögzíti, hogy 3 lap generálása 41 mp, az 50 perc a tesztsoré (`Integrátor-átadó` „Új a kódolómodellek válaszából”) [T]. A hibafajtánkénti javításnál a `push_elott.py` alapértelmezettként csak a 41 mp-es 3-lapos generálást és a kész lapot néző új hibafajta-kapukat futtassa; az 50 perces teljes tesztsort csak a Z16 zárásakor és az új módszer megállási/záró pontjainál kérje [K].
4. **Kanonikus alaplap-tároló (`gepsor.py alaplapok`):** A 8. gazda a 7. gazda scratchpadjából másolta az alaplapokat (`naplok/F241_Z16_ATADO_8.md` „Munkamód”) [T]. A visszaesés-kapu alaplapjait egy szkript determinisztikusan, a `main` adott commitjáról (`/home/biblialex/pardes/alaplapok/<commit_hash>/`) állítsa elő és cache-elje a VPS-en, hogy session-független legyen [K].

**Mit kell azonnal elhagyni (felesleges / duplikál):**
- **Elhagyni:** A repón kívüli `INTEGRATOR_DONTESEK_218c.md` fájlt, a `fej3.py` szkriptet, az `scp`-zést és az `md5` ellenőrzést (`Integrátor-átadó`, 1. bek.) [T, K]. (Teljes duplikáció a git repóval és a `dontesek/` mappával).
- **Elhagyni:** A sorszámozott gazda-átadókat (`F241_Z16_ATADO_1..8.md`) és a repón kívüli `INTEGRATOR_NAPLO_<id>.md` fájlokat (`Integrátor-átadó`, 1. bek.) [T, K].
- **Elhagyni:** Az `IRANY.md` „Futó szálak” alatti 5 000 bájtos történeti naplózást (a 8 kivétel krónikáját, a már lezárt PR-ok felsorolását) [T, K]. Az `IRANY.md` valóban legfeljebb 40 rövid sor legyen (ahogy a fejléce előírja: `IRANY.md`, 1. sor [T]), minden operatív részlet menjen a `terv_lepesek.tsv`-be [K].
- **Elhagyni:** Az integrátor azonosítójának (`local_...`) körbeküldését minden cserénél (`MUNKAMENET.md` „Az integrátor munkarendje / Helye”) [T], amint a kommunikáció git/PR alapúvá válik [K].

---

### 4. Végrehajtási terv (Legfeljebb 5 lépés, sorrendben)

1. **A Z16 lezárása és a függő dokumentum-ág (`generator-modszer-kulso2`) beolvasztása (Ár: ~1,5 session-óra)**
   *Lépés:* Az integrátor átolvassa a Z16 új mondatait (`atolvas.py`), beolvasztja a Z16 PR-t, a PR #1027-et (folyamatjavítások, E48 átadó-kapu) és a helyi worktree-ben ragadt `claude/generator-modszer-kulso2` ágat (`Integrátor-átadó` „Futó”, „Ág, amely még nincs pusholva”) [T, K]. A (2) csomagot hivatalosan lezárja mint külön kört [T].
   *Mit nyer a szerkesztő:* Tiszta `main` ág, 0 futó örökség-PR, az új módszer tiszta lappal indul [K].

2. **Kanonikus terv- és irány-takarítás (`terv_lepesek.tsv` + `IRANY.md`) (Ár: ~1 session-óra)**
   *Lépés:* Az új módszer (DT-F241jm) összes lépése bekerül az `adat/terv_lepesek.tsv`-be (`Z17_forrasnyom_es_kapuk`, `Z18_friss_olvaso`, `Z19_hibafajta_javitasok`, `Z20_megallasi_pont_20h`, `Z21_zaro_meres`), rögzített mércével és bemeneti fájl-hivatkozással (beleértve a számokat felmondó mondatok táblára cserélését és a 20 órás megállási pontot) [K]. Ezzel egy időben az `IRANY.md` 5 000 bájtos bekezdése 10 soros, kivételmentes állapottá tömörül [K].
   *Mit nyer a szerkesztő:* Az ügynökök indulási kontextusa radikálisan tisztul, a 20 órás megállási pont és az új módszer gépi kapuval védett törvénnyé válik [K].

3. **A repón kívüli döntésfájl és `scp` kiváltása git-alapú briefre (Ár: ~1 session-óra)**
   *Lépés:* A 62 KB-os `INTEGRATOR_DONTESEK_218c.md` utolsó, még érvényes szakasza bekerül a repóba (`naplok/F241_BRIEF_UJ_MODSZER.md`), a `terv_lepesek.tsv` `Z17` sora erre mutat [K]. A repón kívüli fájl és az `scp` munkarend törlődik; a sorszámozott átadókat az E48 kapu (PR #1027) tiltja [T, K].
   *Mit nyer a szerkesztő:* Megszűnik az integrátor-cserék legfőbb hibaforrása és adminisztrációs rezsije; a VPS és a helyi gép szinkronja 100%-ban git-alapú lesz [K].

4. **A 41 mp-es gyors próba és a kész lapot néző kapuk megépítése (A+B lépés) (Ár: ~3–4 session-óra, 1 teljes újragenerálás)**
   *Lépés:* A készenlétben indított új VPS-gazda megvalósítja a mondatforrás-nyomot mellékfájlba (`Lathato` mellé kötve, a lap bájtra azonos), a mondatfajta-leltárt, a kész lapot néző hibafajta-kapukat, valamint a 3 lapot egy folyamatban (~41 mp alatt) ellenőrző gyors próbát (`Integrátor-átadó` „Új a kódolómodellek válaszából”, `A gazdáknak szóló döntésfájl` utolsó szakasz) [T, K].
   *Mit nyer a szerkesztő:* A következő javítási körök visszacsatolási ideje 50 percről ~1 percre esik, és minden mondat pontos sablonforrása gépi adogatható leltárban áll [K].

5. **Egyszeri friss olvasó (C lépés) és kötegelt javítás a 20 órás megállási pontig (Ár: ~10–14 session-óra, 2–3 újragenerálás)**
   *Lépés:* Egy külön, friss olvasó-session a 3 lapon és a leltáron egyszeri, súlyosság szerinti hibajegyzéket készít (beleértve a táblára cserélendő szám-mondatokat) (`IRANY.md` 1. pont) [T, K]. Ezután egyetlen gazda-vonal hibafajtánként (a 41 mp-es gyors kapuval) javít a 20 session-órás megállási pontig, ahol az integrátor a rögzített mérce alapján mér [T, K].
   *Mit nyer a szerkesztő:* Kiszámítható, költségplafonnal (20 óra) védett haladás, ahol a javító nem a saját munkáját méri, és a koordináció nem esik szét a session-cserék alatt [K].
