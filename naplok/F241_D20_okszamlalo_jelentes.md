# F241-D20 — számláló-felülvizsgálat és generátormérés (2026-12-10)

## Hatókör és mérce

D20-ban az adattáblás okonkénti szám a fő mérce. A lapmutató külön hatásadat, nem adjuk hozzá az adattáblás számhoz. A lapoldali mérés négy friss, külső `lexikon2` előnézetet használ: HAMART-001, ISTENTISZT-001, TEREMT-001 és az ANTROP-001 próbalap. A kiadott lapfájlok változatlanok. KIRALY-001, MENNY-001 és HODIT-001 kimarad.

## Eredmények

| Ok | Teljes adat | Négy előnézet | Állapot |
|---|---:|---:|---|
| `szotari_jel` | **7 645 nyers jel** | HAMART 3, ISTENTISZT 2, TEREMT 0, ANTROP 4; összesen **9** | Leltár, nem hibaszám. A 9 lapelőfordulás is csak nyers jelölés, nem javítandó hiba. |
| `pontcim` | — | — | Nem mérhető teljes okcsoportként. A korábbi 704-es heurisztika álpozitív; a `pontcim_marker` 0-ja csak a marker-illesztést méri, nem zárja le a B17-et. |
| `sece_homonim` | — | — | A teljes, 1 597 lehetséges G–H jelöltpár nincs végigvizsgálva; `NotImplementedError` nem nulla. |
| `sece_homonim_g1311_h2254` | **1 → 0** | **1 F286-hiba → 0 maradék** | Javítva az új `lexikon2` adatútban; lásd alább. |

A korábbi 108-as lapérték régi, túl tág fájlkörből származott, nem adható hozzá a 7 645-höz. Az új lapmutató a négy megnevezett előnézetre szűkül. A mérési TSV: `naplok/F241_D20_okszamlalo_utana_2026-12-10.tsv`; az első futás történeti összehasonlításként megmarad az `elso_futas` fájlban.

## G1311–H2254 javítás

Az F286 HAMART-001 lelete a G1311 „elpusztítani” görög szóhoz társított H2254-nél a „zálogba venni” glosszát találta. A Macula Mik 2:10 és Préd 5:5 helyen a H2254B jelentést támasztja alá. A H2254B glosszája „elpusztítani”.

Az első módosítás tévesen a régi `lexikon_general.py` útvonalat érintette, ezért a `lexikon2` előnézeten nem változtatott. A javítás most a tényleges `lapgen.szamitas.szotari_sece` útban választja ki a B15 `entry_id=H2254B` sort, kizárólag a forrással igazolt G1311–H2254 párhoz. A friss HAMART-előnézetben ez a sor „elpusztítani”; a G5351–H2254 sor továbbra is „zálogba venni”, mert ahhoz nincs igazolt alsor-hozzárendelés. Az F286 H:1200-as helyszáma nem Strong-szám: az érintett Strong H2254.

## Pontcím és szótári jelölések

A 704-es számlálás 576 címsort és 128 üres útvonalú sort vett hibának, de ez nem bizonyít jelentés nélküli pontcímet. A BDB-pontok forrás- és magyar táblájának teljes joinja hiánytalan; ez a jelölők elvesztését méri, a címek szemantikáját nem. Az F286 négy B17-megfigyeléséből az ISTENTISZT H7121 Qal 5.a/5.b különbsége valódi glosszavesztés volt, és a lapgen2 rövid glosszája már helyesen kiírja a `ל` és `אֶל` elöljárót. A három HAMART-megfigyelés is valós megjelenítési hiányt talált: a H0779 Pi'el, a H0127 „6” és a H2403 „1.b” kibontott címe nem mutatta a jelentést, noha a forrásszövegben közvetlenül alatta ott volt. Ez nem forrásadat-hiba: a cím-generálás hagyta ki a glosszát.

## 2026-12-11 — B17 kibontott cím javítása

Az `eszkozok/lapgen/bemenet/kartya_lap.py` a kibontott BDB-szakasz címe előtt nem futtatta le az olvasói réteg alakkövető glosszaszabályát. A javítás a már forrásrészlet-kapuval ellenőrzött glosszát teszi a címbe; nyers szótári adatot nem ír át. A friss, külső HAMART-001 előnézetben a három cím most „Pi'el — átkozni, átok alá vetni”, „6 — az egész föld, a lakott föld”, illetve „1.b — Isten ellen”. Az ISTENTISZT H7121 korábbi javításával együtt mind a négy F286 B17-megfigyelés láthatóan rendezett a friss előnézeteken.

A négy külső előnézetet (HAMART-001, ISTENTISZT-001, TEREMT-001, ANTROP-001) újrageneráltam. A kiadott `lexikon/` fájlokhoz nem nyúltam. A négy lapon a BDB-apparátus 28 félkövér pontfejlécét néztem végig; mindegyikben szerepel jelentés. A külön `pontcim_lap_jelolt` mérő a jelentés nélkülinek látszó, puszta pontjel-fejléceket keresi, értéke 0. Ez csak a négy előnézet szintaktikai hatásmutatója; a teljes B17-hibaszámláló továbbra sincs meg, ezért a teljes csoport nem zárható le és nem tekintendő nullának. A mérés a `F241_D20_okszamlalo_utana_2026-12-11.tsv` fájlban van.

Az ISTENTISZT-001 H7121 kártyáján az F286 két Qal 5 alpontot azonosnak talált (`+ személy`). A magyar BDB-forrássorok és az `adat/bdb_aranyminta.tsv` mintája igazolja a különbséget: Qal 5.a `ל + személy`, Qal 5.b `אֶל + személy`. A `szotari_glossza.py` a héber elöljárót automatikusan lecsupaszította a rövid glosszából. A szabály most megtartja a héber előtagot, ha azt `+` szerkezet követi; friss `lexikon2` előnézetben mindkét megkülönböztető alak megjelenik. Ez egy F286-megfigyelést old fel; a teljes B17 mérő ettől még nincs meg.

A közös glosszaszabály módosítása után mind a négy külső előnézetet újrageneráltam. A 7 645 adattáblás nyers jel és a külön lapmutató 9-es értéke változatlan; a `pontcim` és a teljes `sece_homonim` továbbra is üres, `NotImplementedError` állapotú. A friss mérés a `F241_D20_okszamlalo_utana_2026-12-10.tsv` fájlban van (2026-12-10T19:44:25Z).

A 7 645 érték a BDB és Thayer `forditas_hu` celláiban a hét jel nyers részsztring-előfordulása (`ᵐ5`, `ᵑ6`, `Kt`, `Qr`, `Jastr`, `We`, `Dy`); mintánként: ᵐ5 3 899, ᵑ6 438, Kt 918, Qr 927, Jastr 58, We 1 368, Dy 37. Az öt ASCII minta teljes betűhatárral 7 218 találatot adott (Kt 915, Qr 926, Jastr 55, We 967, Dy 18); a különbség jórészt nevek belsejében álló részsztring. A `We lag das Paradies?` teljes szóként is előfordul, ezért az egészszavas illesztés sem igazolja, hogy a találat hiba. Helyes szótári forrássort nem írunk át pusztán a jelölés miatt. A négy friss lap 9 teljes szóhatáros találatának mintája: ANTROP 4 `We`, HAMART 3 `We`, ISTENTISZT 1 `Jastr` és 1 `Dy`; ezek mind szakirodalmi hivatkozás részei. A minta így megerősíti, hogy a 7 645 nyers jel-leltár, nem 7 645 hibás adat; a rövid hivatkozásnevek olvasói feloldása külön kérdés.

## ANTROP-001 előnézet

Az előnézet korábban elakadt, mert a kézi kivonat a lap eleji határkritériumot hosszú szakaszokon megismételte. A kritériumkapu helyesen jelezte a tartalmi ismétlést. A kivonatból kikerült az ismételt szabálymagyarázat; a Fil 1:27, Mt 12:18 és a közeli verspárok különálló határeset-megfigyelései megmaradtak. A B02 kritérium nem változott, a kritériumkapu most átengedte a lapot. A B79 forrás olvasói neve is bekerült, így az előnézet elkészül.

Az ANTROP kimenetben maradt 9 szótári nyersjel-figyelmeztetés és 19 ismétlődő szósor-figyelmeztetés. Ezek jelzések, nem automatikusan hibák; egyenkénti ok nélkül nem alakítjuk őket javítási számmá.

## Nyitott munka

- A B17 teljes, renderelt pontcím mércéje még nyitott: a teljes BDB-sorhalmazon külön kell azonosítani a valódi glosszahiányt, a morfológiai/alaklistás szerkezetet és az igehely utáni glosszát. A hat új morfológiai minta javítása és a négy F286-lelet önmagában nem ad teljes okonkénti számot.
- A SECE-homonim teljes leltára forrásbizonyítékkal, állapotokkal és lefedettséggel. A korábbi 1 597 jelöltpár-szám nem reprodukálható: nincs dokumentált képzési szabálya. A 39 `Macula_heber_*.tsv` táblában 14 990 különböző, nem üres G–H Strong-pár van; ez tág jelölthalmaz, nem hibaszám. A 1 597-es és a 14 990-es érték eltérő scope, egyik sem a hibaok mértéke.
- Mintavételi jelölt: G1311–H2717. A teljes Macula-adatban két pontos Strong-pár van (Bír 16:7!11, 16:8!10), mindkettő „they.have/had.been.dried”. A H2717B („pusztává lenni; elpusztítani”) érvényes szótári jelentés; a tokenek nem igazolják a teljes G–H sor B15 alsorának hibáját. Új globális felülírást nem indokolt alkalmazni. A H2254 mintában a G1311|H2254 → H2254B hozzárendelést két konkrét tokenhely és a B15 A/B glosszakülönbsége igazolja; ez marad a külön, kész okcsoport.
- A THAYER-SZORA 18 mintatalálat mondatszintű vizsgálata. A regex-találat nem automatikusan hiba; a D19-ben javított G1941-es eset nem maradt a 18 között.

## 2026-12-11 — B17: morfológiai glosszakihagyások

A teljes `bdb_szakasz_hu.tsv` táblában 5 158 nem üres, illesztett szakaszsor van a vizsgált scope-ban. A korábbi glosszakivonó 485 sorra nem adott címezhető glosszát. Ez csak forrásjelölt-leltár: alakragozási és pusztán szerkezeti sorok is vannak köztük, ezért nem hibaszám. A 704-es markerheurisztikát továbbra sem használjuk. *Proveniencia: scope=bdb_szakasz_hu.tsv illeszkedik, nem üres, nem cim/fej | forras=hibaok_szamlalo.py::tsv_sorok + kartya_lap.py::_szakasz_glossza, BDB-join strong+sorszam | ts=2026-12-11.*

A `kartya_lap.py` új, szűk BDB-morfológiai tartalékszabálya két forrásszerkezetből vesz át glosszát: zárójeles eredetmagyarázat után a morfológiai alaklista előtt álló jelentésből, illetve a morfológiai alaknév után kettősponttal bevezetett jelentésből. A szabály csak a felsorolt BDB igei címkéknél fut, és a meglévő `_forras_ertek` kapu minden glosszát szó szerinti B18-részletként ellenőriz. Hat új sort emel ki: H0006 Haph'el „elpusztítani”, H0006 Hoph'al „elpusztíttatni”, H0559 Hiph'il „kijelenteni, ünnepélyesen elismerni”, H3045 Pu'al „ismert”, H4390 Pu'al „megtöltött, azaz drágakövekkel kirakott” és H5800 Pu'al „elhagyatottnak lenni, városról”. A B18-forrássorokat nem módosítottam.

A hat újonnan felismert sor mindegyikénél kézzel ellenőriztem, hogy a glossza a forrássor szó szerinti részlete. Ez célzott szabályellenőrzés, nem teljes adattáblás B17-mérés és nem teljes tesztfutás. A négy D20-előnézetben ezek a Strong-számok nem fordulnak elő BDB-kártyaként, így ez a javítás nem változtat a négy lap hatásmutatóján; a lapokat e változás miatt nem generáltam újra. Kiadott `lexikon/` laphoz nem nyúltam.

Az F286-leletek azért konkrét lapokon jelentek meg, mert az olvasó a három kiadott motívumlap ténylegesen megjelenő kártyáit vizsgálta. A H0779, H0127 és H2403 érintett BDB-pontjai a HAMART-001-en, a H7121 Qal 5.a/5.b pedig az ISTENTISZT-001-en jelenik meg; ez a mintavétel nem állítja, hogy a teljes BDB-táblában csak ezek a hiányok vannak. A 2026-12-11 06:41–06:42 UTC módosítású négy külső előnézeten mind a négy konkrét megjelenés ellenőrizhető; a lapok nem kerültek kiadott `lexikon/` fájlba.

A teljes táblás leltárban 5 158 az illesztett, nem üres, nem fej/cím BDB-szakasz. A mostani generátor-glossza nélkül 479 sor marad; a kézi szakaszcímkéket is alkalmazva 478, mert a `szotar_szakasz_cimke.tsv` egy további H7121 Qal 3.b címet ad. Ez a két szám jelöltleltár, nem hibaszám: az alak- és szerkezeti sorokat, valamint a versfordításokat még el kell választani a valódi glosszakihagyásoktól. A 478 sor forrásszöveggel, meglévő kézi címkével és üres besorolás/indok mezővel a `F241_D20_B17_glossza_nelkul_leltar_2026-12-11.tsv` fájlban van. A teljes összevetés alapján a bizonyított kihagyásokat a generátorban javítom; forrásadatot csak a `forditasok.tsv` forrásszöveg ellenőrzése után változtatok.

A leltár 161–320. adatsorának első kézi besorolása: 38 bizonyítható glosszakihagyás, 99 alak-/szerkezeti vagy külön glossza nélküli sor, 23 kontextusfüggő eset. Ez csak részeredmény; a teljes adattáblás B17 számláló mindaddig nyitott, amíg a további leltárrészeket is besoroljuk, a kontextusfüggő sorokat pedig forráshely alapján eldöntjük.

**Határ a gyökérok-méréssel:** ez a B17 leltár azt vizsgálja, hogy egy már megadott BDB-szakasz magyar szövegéből a címet előállító réteg kinyeri-e a glosszát. Nem igazolja, hogy az `adat/bdb_vers_jelentes.tsv` a bibliai előfordulást a helyes BDB-ponthoz rendeli. Ez külön hibaok: az F185 seed-103 vak mérése 188/200 (94,0%) volt, és az N142 a 12 akkori eltérés osztályait nyitva hagyta. Az N212 később négy ismétlődő szerkezeti szabályt javított; ezért az N142 tizenkét sora történeti mintalelet, nem a mai tábla újramért hibaszáma. Az N143 a sorbelső fejjel a DT727 szerint lezárult; az N144 (440, fában csomópont nélküli útvonal) külön nyitott tétel. A Sefaria-tanú a jelenlegi repóban DT892 óta be van kapcsolva; az N212 előtti 3040 jelzés 2546-ra csökkent. Ezt a tanút a B17 glosszajavítás nem helyettesíti. *Proveniencia: scope=F185 seed-103, N142–N144, F197/N212 aktuális repóállapot | forras=naplok/F185_jelentes.md; naplok/F197_jelentes.md; NYITOTT_FELADATOK.md 899, 904, 922–924; eszkozok/olvaso_szerver/bdb_vers_jelentes.py | ts=2026-12-11.*

A seed-103 azonos 200 sorának visszamenőleges összevetése a mostani `adat/bdb_vers_jelentes.tsv` táblával 190/200 egyezést ad (95,0%), 10 maradó eltéréssel: N004, N028, N040, N058, N061, N076, N094, N105, N122, N124. N013 és N071 a jelenlegi táblában már egyezik az arannyal. Mind a 10 maradó sor `ketes:jp_tanu_elter`; ezért ezek továbbra is számlált nyitott eltérések, de gyenge jelölés mellett állnak, nem biztos jelentéspontként. Ez ugyanazon, korábban szabályhangolásra használt seed retrospektív mérése, nem új független vak próba. *Proveniencia: scope=BDB_SZELETELO_M2_minta_seed103_kulcs.tsv (200 sor) + seed103_kitoltott_B.tsv | forras=adat/bdb_vers_jelentes.tsv; F185_seed103_osszevet.py szabályai (bont, bont_kitoltott, fo), join=Strong+sorszam | ts=2026-12-11.*

A többi, glossza nélkül maradó sor nem minősíthető automatikusan hibásnak. További kézi ellenőrzés viszont talált olyan lehetséges kihagyást, ahol a magyar jelentés az igehely után áll: H3885 Hithpalpel „lakik, megmarad, a sasról”, H0270 Pi'el „tárgyesettel körülzár, beborít” és H2790 Hiph'il „gonoszságot kovácsol ellene”. Ezeket a BDB angol forrással egyeztettem. Nem került rájuk automatikus szabály: az igehely utáni magyar szöveg lehet jelentés, de más sorokban versfordítás is (például H3427 Hoph'al). Ezt a teljes mintát külön kell mérni és osztályozni.

A `pontcim` teljes adattáblás számlálója ezért továbbra is `NotImplementedError`, nem nulla. A négy F286-oldali B17-lelet javítva van, és a hat új forrásszerkezetű jelöltnél a generátor glosszát ad; ez még nem zárja le a teljes B17 okcsoportot.

## 2026-12-11 — az olvasói BDB-glossza útvonalának egyeztetése

A rövid pontcím `_szakasz_glossza` útja már felismerte a B18-ban a morfológiai blokk előtt/után álló, szó szerinti jelentést; az ugyanabból a forrásból készülő olvasói apparátus `_olvasoi` útja nem. Az utóbbihoz a meglévő, szűk `_bdb_morfo_glossza` szabályt kötöttem be. A teljes illesztett BDB-szakasztáblában 7 korábban üres olvasói glosszát érint: H0006/17, H0006/18, H0559/8, H3045/28, H4390/18, H5800/30 és H7592/14. Az első hatot az előző kör forrásszöveg alapján vizsgálta; a H7592/14 „ad, kölcsönad kérésre…” jelentése a B18 sorában a morfológiai lista előtt áll. A forrásrészlet-kapu változatlan.

Az egész `_szakasz_glossza` út átvétele 460 olvasói sort módosított volna; a mintában „korábban”, „consecutivummal”, „mint” is jelentésként szerepelt. Ezt a széles összevonást elvetettem. A 7 sor a teljes adattábla **érintett sorainak száma**, nem a B17 teljes hibaszáma; a 478 soros jelöltleltár osztályozása és a teljes B17-számláló továbbra is nyitott. A 321–478. leltárszeletben az angol BDB és a B18 együttes ellenőrzése további 23 erős glosszakihagyás-jelöltet adott, többféle szerkezetből; az idézet utáni szöveg automatikus átvétele versfordításokat is tévesen glosszává tenne.

Ellenőrzés: a teljes illesztett BDB-szakasztábla összevetése a morfológiai szabályból 7 új olvasói értéket talált; a `teszt_kartya.py` 36 próbája sikeres. A régebbi címjavítás miatt a horgonnyal illesztett szakasz próbájának forrásrészlet-kapu bemenetét is pótoltam. A 460 eltérésből 454-et a korábbi `gondolatjel_utani_glossza` tartalék adna; ez a szabály vegyesen talál valódi jelentést és nem jelentés jellegű mondatrészt, ezért külön, bizonyítékos gyökérok-vizsgálatot igényel.

Az előnézetek a `D:\Claude\Bible-Study\mm-okszamlalo-D20-preview-20261210\lexikon\` mappában készülnek. Nem írjuk felül a `lexikon/` kiadott lapjait. A D20 javítási munka nem része a dokumentációs köteg-PR-nak, a külső modell-összevetésnek vagy a HAMART C5 javító kiadásának.

## 2026-12-11 — a kibontott cím túl tág tartalékának visszavonása

Az a7d3fadbd a korábbi tartalékot újonnan a kibontott BDB-pontok címéhez is bekötötte. A teljes forrássorban kereső tartalék helyes jelentés mellett nyelvtani megjegyzést vagy versfordítást is találhat: H0113/3-ban az „úr, gazda” helyett „korábban”, H0270/3-ban a „megragad, megfog” helyett „mint” az eredmény. A szó szerinti B18-részlet kapuja ezt a jelentésbeli tévedést nem szűri ki. Az új kiterjesztést visszavettem: a kibontott BDB-cím a forrás elején felismert jelentést vagy az explicit morfológiai szerkezetből kinyert glosszát kapja.

Az előző bekezdések négy F286-leletre tett állítása történeti állapot: a szűkítés után a HAMART H0127 és H2403 címe megmarad, a H0779 Pi'el „átkozni, átok alá vetni” kibontott cím **ismét hiányzik**; az idézet megmarad. Az ISTENTISZT H7121 korábbi, elöljárót megtartó javítása ettől független. A három lapon új előnézet vagy friss helyszám e módosítás után nem készült. A régebbi, összecsukott ágon meglévő tartalék külön felülvizsgálatot igényel.

Az eredeti BDB.lexicon HTML-ben az angol jelentések és más szövegek kiemelése megmaradt, amelyet a sima szöveges adat elveszít. H0270/3 esetén a „grasp, take hold of” kiemelt, a téves első „mint” megfelelője nem; a kiemelés máskor példafordítást vagy alakot is jelöl, ezért csak a szakaszhoz és magyar fordításhoz bizonyíthatóan illesztve használható. A DT225 forráskorlátja is ellenőrzendő. A H0113 ellenpéldát a kártyateszt védi; a `teszt_kartya.py` 37 próbája sikeres.

Másik igazolt gyökérok: a HAMART tövises kizárásainál közös B76-szövegben szerepel a csak Jób 31:40-re vonatkozó rész; a Zsolt 127:2 saját megjegyzése is más versekhez tartozó közös szövegben ismétlődik. A közös és versenkénti indoklásokat az adatmodellben kell szétválasztani, a döntési forrás és a hash-kapu megtartásával. Ezt itt még nem módosítottam.

## 2026-12-11 — az egyes és többes szám utáni BDB-jelentés

A párhuzamos forrásvizsgálat pontosította az előző bekezdést: a Jób 31:40 és a Zsolt 127:2 mondata a döntési indokban közös, tényszerű példa, amely több soron ismétlődik. Az ismétlés önmagában nem bizonyítja, hogy a mondat a többi versről állít valótlan dolgot; a jóváhagyott döntésnaplót emiatt nem írtuk át. Ha később külön olvasói változat készül, a hash és az igehely együttes ellenőrzésére, valamint az eltérő olvasói szövegek összevonásának megakadályozására is szükség van.

A H0113 forrása viszont konkrét glosszakinyerési hibát mutat: a magyar BDB „egyes szám: úr, gazda” szerkezetéből az olvasói szabály a nyelvtani előtag miatt nem vette át a jelentést, más tartalék pedig később a „korábban” szót találhatta meg. A közös BDB-glosszafüggvény most felismeri a közvetlenül „egyes szám:” vagy „többes szám:” után álló jelentést; a forrásszöveget, a címke elsőbbségét és a forrásrészlet-kaput megőrzi. Az eredeti angol és magyar szakasz egyaránt igazolja a H0113 „úr, gazda” és „urak, királyok” jelentéseit.

Az illesztett, nem üres és nem fej/cím BDB-szakaszok teljes összevetése 7 változó sort adott: H0113/3 és /4, H1697/30, H2450/6, H2708/3 és /4, H6666/14. A kinyert jelentések a megfelelő angol BDB-szakaszokkal összhangban állnak; az üres „többes szám:” példa továbbra sem kap jelentést, a „status constructus” nem lesz a glossza része. Ez 7 érintett sor, nem a teljes B17-hibaszám. A `teszt_f270_b.py` 19 tesztje és a két érintett kibontottkártya-teszt sikeres; új lapelőnézet nem készült.

A kibővített ellenőrzésben a teljes `teszt_kartya.py` 37 tesztje is sikeres.

A nyers BDB.lexicon kiemelésein alapuló további ötletet nem kötöttük be: DT225 szerint e forrás a szakasztáblához csak azonosító- és osztály-metaadatként használható, a szöveg és a bekezdéstörés forrása DictBDB.json (DONTESEK.md). A kiemelés emellett példafordítást is jelölhet.

## 2026-12-11 — alak utáni BDB-jelentés és a Zsolt 69:3 indoklása

A BDB-szakasz elején álló explicit nyelvtani alak és egyetlen héber alak közvetlenül utáni magyar meghatározást a közös glosszaszabály most akkor olvassa ki, ha azt közvetlen igehely követi. Az alaktani „consecutivummal” és „suffixummal” nem jelentés. Az illesztett BDB-szakaszok teljes összevetése 12 új értéket talált: H0398/14, H0779/4–6, H0954/14, H1058/10, H1431/23, H1540/23, H2114/11, H2603/15, H3885/11, H7646/18. A 12 sort a megfelelő angol BDB-vel egyenként összevetettük; a hasonló 6 „consecutivummal” sor nem kap jelentést. Más szerkezetekre az eredmény nem általánosítható.

A külső `D:/Claude/Bible-Study/D20-root-preview/lexikon/HAMART-001_TUDOMANYOS.md` előnézetben H0779 Pi'el kibontott címe ismét „átkozni, átok alá vetni” (1497. sor), a szó szerinti B18-részlet-kapu mellett. A `teszt_f270_b.py` 20, a `teszt_kartya.py` 37 próbája sikeres.

A TEREMT-001 1Sám 17:49-et és Zsolt 69:3-at összesítő B04-indoklásában a Zsolt „örvény” szavához hibásan a שִׁבֹּלֶת (sibbólet) volt rendelve. A Károli, TAHOT és Macula alapján a „mély” a מְצוֹלָה, az „örvény” a מַעֲמַקִּים, az „áradat” a שִׁבֹּלֶת megfelelője. A döntés forrásindoklását javítottuk az `adat/jeloltek.tsv` TEREMT-001 / 1Sám 17:49 sorában; a két versre vonatkozó kizárási döntés változatlan. Az eredeti szöveg a git előző állapotában visszakereshető; nincs a sorhoz kapcsolt B76-hash.

A TEREMT előtte–utána külső előnézetei a `D:/Claude/Bible-Study/D20-root-preview/lexikon/` és `D:/Claude/Bible-Study/D20-root-after/lexikon/` alatt vannak. A javított mondat az új előnézetben megjelenik; a látható összevetésben a külön „A Károli mélység-szava más szót fordít” okcímke elmarad, mert a meglévő címkeismétlés-szabály a részszó-egyezéseket ismétlésnek veszi. Az indoklás és a kizárás marad; a címkeismétlés általános felülvizsgálata nyitott. A B76-kapu 12 tesztje sikeres. A kiadott lap nem változott.

A SECE-homonim párszintű általánosítást külön ellenpélda korlátozza: a Macula G2326–H7105 párjánál az aratás és az ág/lombozat BDB-homonimja is előfordul. A görög–héber tokenpárok és a B15–BDB alsorok teljes forrásolt megfeleltetése nem ismert. A G1311–H2254 → H2254B jelenlegi egyedi javítását a két megtalált Macula-token és a görög szó szótári jelentése támogatja, de e két tanú nem bizonyít teljes SECE-lefedettséget. A teljes SECE-számláló továbbra sem nulla, hanem nincs implementálva.

## 2026-12-11 — az eltűnő okcímke gyökéroka

A TEREMT 1Sám 17:49 során a `cimke_tartalom_ismetles` azért távolította el az „a Károli mélység-szava más szót fordít” címkét, mert a címke egyes hosszú szavait a teljes indoklás különböző részeiben részszóként megtalálta. Ez nem igazolta a teljes állítást: a „más szót” feltételt nem vizsgálta. A függvény most a teljes címke egymás melletti szavait keresi, kis- és nagybetűt, illetve írásjeleket normalizálva. A 3. és 6. szakasz egyaránt ezt használja. Az egyértelmű egyezés, az ellentétes címkevég és a szétszórt részszavak külön tesztet kaptak.

A négy vizsgált motívum döntéssorain az eredeti tartalmi szabály önmagában 52 soron hagyta el a címkét; ezek nem mind tévesek. Az új TEREMT-előnézetben az 1Sám 17:49 okcímkéje újra látható. A Jel 21:1 sorában ugyanakkor a „csak tematikus párhuzam, lexikai kapcsolat nélkül” címke és az indoklás ugyanazt más szórendben közli, ezért a szigorúbb szabály mellett ismétlés látható a 3. és 6. szakaszban. Ez ismert kompromisszum; a jelentésbeli egyezés további, forrással ellenőrzött kezelése nyitott.

A külön `cimke_ismetles` régi kezdetszabály is elhagyhatja a címke vessző utáni feltételét. Ennek szigorítását kipróbáltuk, de a jelenlegi szerkezeti kapu több valóban ismétlődő kezdésre megállt; a próbaváltozatot visszavontuk. A szabály és a kapu közös gyökérok-vizsgálata nyitott, nem tekintjük javítottnak.

F266 smoke: `python eszkozok/gepsor.py futtat --kizarolagos --leiras ... -- python eszkozok/lapgen_gyors_proba.py --kimenet D:/Claude/Bible-Study/D20-cimke-smoke --peldak 1`. Mindhárom lap generálása és nyom-visszaolvasása sikerült, a kapu viszont 1-es kóddal BUKÁS: TEREMT 3, HAMART 6, ISTENTISZT 7 nem zajos találat. A korábbi külső előnézeteken `--csak-kapu` futtatva ugyanezek a laponkénti összesek 3/6/7; a korábbi és friss előnézetek nem teljesen azonos időpontúak, ezért ez az összeg-összevetés nem bizonyít minden egyedi jelzés változatlanságát. A régi Z19 helyszámmutató T/H/I 15/26/6. A kiadott lapok nem változtak.

## 2026-12-11 — smoke-jelzések és a régi címkeszabály

A 16 nem zajos smoke-jelzés tételes összevetése a korábbi mentett előnézetekkel (lap, nézet, hibatípus, nyomkulcs és detektorrészlet) 16/16 egyezést ad; két HAMART-találat sorszáma hat sorral arrébb került. Az egyedi vizsgálat 5 valódi névelőhibát, 8 helyes megfogalmazásra adott szám-egyeztetési jelzést és 3 számjeggyel kezdődő táblázatcellát talált. Utóbbiakra tartalmi hiba nem igazolt.

Az öt névelőhiba két közös sablonból eredt: `kz.lista_cim` és `kz.forrassorok.bevezeto` rögzített „A” betűt írt a szám elé. Mindkettő a meglévő, kiejtés szerint választó `|A` sablonmódosítót használja. Az új külső előnézetben például „Az 575 vers” és „Az 1.2. pontban” áll; a `teszt_nevelo.py` 13 tesztje sikeres. A háromlapos F266 smoke újrafutásában mind az öt névelőjelzés eltűnt: a nem zajos szám TEREMT/HAMART/ISTENTISZT 3/6/7 → 2/4/5. A futás a megmaradt 11 jelzés miatt továbbra is 1-es kilépési kódú BUKÁS, a régi Z19 helyszám 15/26/6. A találatok `D:/Claude/Bible-Study/D20-nevelo-smoke.tsv` fájlban vannak.

A régi `cimke_ismetles` és a kész lap `szerkezet._ismetli` kapuja egymástól külön, közös kezdőszavak alapján döntött. Így a „fizikai pusztítás, nem erkölcsi megromlás” címke második fele elhagyható volt akkor is, ha az indoklás csak „Fizikai pusztítás” szavakkal kezdődött; a kapu ugyanazt a részleges ismétlést teljesnek tekintette. Mindkét hely most a `lapgen/cimke_ismetles.py` közös szabályát használja: a teljes címke egymás melletti szavait vagy az ismert „a formula nincs a versben” / „nincs meg a formula a versben” szórendi változatot ellenőrzi. Az eredeti tartalmi szabály is a közös modulból használja a teljes kifejezés keresését.

A részleges közös kezdet most megmarad, ha a teljes állítás nem bizonyíthatóan ismétlődik; ezért néhány soron részleges szóismétlés látható lehet. A teljes négy motívumos döntéssor-vizsgálat a régi kezdetszabály szigorításánál HAMART 64, ISTENTISZT 34, TEREMT 29, ANTROP 2 korábban elnyomott címke visszatérését jelezte; ezek döntéssorok, nem laphely- vagy hibaszámok. Az új GK-26 mutációs próba mind a hat ténylegesen hibás változatot megfogta, köztük a teljes címkeismétlést; a részleges, eltérő tartalmú példa nem akad fenn. A szerkezeti kapu felismerési feltétele változott, nem lett kikapcsolva.

## 2026-12-11 — az egyenlőségjeles BDB-szakasz és a smoke maradéka

A párhuzamos BDB-vizsgálat szerint a magyar szakasz egy héber kifejezéssel és „=” jellel is kezdődhet. A korábbi glosszakinyerő a kifejezésnél vagy az egyenlőségjelnél levágott, és a jelentés így nem jutott el a közös generátorútra. Egy először kipróbált, az első igehelyig tartó széles kivágást visszavontunk: a független ellenőrzés H1323/18, H1818/11 és H1121/9 esetén a szakasz további jelentését találta meg az első igehely után.

Az ezután kipróbált szűk szabály csak az egész szakaszra illeszkedő szerkezetet fogadta el: héber kifejezés, egyenlőségjel, magyar jelentés, egyetlen könyves igehely, szakaszvég. A teljes illesztett magyar BDB-szakasztáblán két sort érintett volna: H1121/5 „unokatestvérek” és H1323/8 „unokatestvér”; a megfelelő angol BDB-szakaszok mindkettőt igazolják. A felhasználó kérésére a BDB-munkát felfüggesztettük, a kísérleti kód és teszt visszavonva; ez a két változás nem része a generátornak. A két jelölt nem teljes B17-hibaszám.

A 11 megmaradt smoke-jelzés közül három a számmal kezdődő táblázatcellára vonatkozó tipográfiai jelzés; nyolc a szám-egyeztetési mérőben a 0/1 értékek vagy kvantorok együttállása miatt keletkező gyanújelzés. A mai szabály nem vizsgálja, hogy a szám és a kvantor ugyanarra a mennyiségre vonatkozik-e; például a „további 1 kapcsolat” önmagában nem egyeztetési hiba, mégis meglévő teszt vár rá találatot. A detektor javításához a szám és az állítás kapcsolatának általános kezelése és valóban hibás ellenpéldák kellenek; sablononkénti kizárással nem nulláztuk le a mérőt.

A három mérőlap valós hibáinak okcsoportonkénti teljes, összehasonlítható számát a jelenlegi számlálók nem adják meg. A D19 PR a dokumentált F286-listájából 18 eltűnt helyet sorol a generátor-mondatokhoz és 7-et a BDB-hivatkozásjavításhoz; e részletek önmagukban nem bizonyítják a fennmaradó teljes hibaállomány sorrendjét. A 7 645 nyers jel és a 478 B17-jelölt nem hibaszám.

## 2026-12-11 — az UBS-cella közös héber versszáma

A felhasználó kérésére a BDB-szálról áttértünk más generátorhibára. F286 I:198: az ISTENTISZT Jóel 2:32 sorának UBS-cellája a héber Jóel 3:5 megjegyzést háromszor írta ki. A bemeneti adatot külön ellenőriztük: a `konkordancia/Karoli_versmegfeleltetes.tsv` Jóel 2:32-höz Jóel 3:5-öt rendel, és az `UBS_DBH_referenciak.tsv` a H7121 két, illetve H8034 egy érintett jelentését ugyanehhez a héber vershez köti. Ebben a megfigyelt esetben nem eltérő forrásérték, hanem a megjelenítő jelentésenkénti ismétlése az ok.

Az `elofordulas.py::_ubs` most akkor teszi egyszer a cella végére a megjegyzést, ha a cellában valamennyi tokennek van jelentése, és minden megjelenő jelentés ugyanazt a nem üres héber verset hordozza. Eltérő vagy hiányzó értéknél az eredeti, jelentésenkénti hozzárendelés megmarad. A célzott teszt az egy, három, két tokenes, eltérő és hiányzó esetet fedi; a külső `D:/Claude/Bible-Study/D20-ubs-kozos/lexikon/ISTENTISZT-001_TUDOMANYOS.md` előnézetben a három megjegyzés egyre csökkent, az összes glossza és a Jóel 3:5 megmaradt. Ez egy igazolt lapjelenség, nem a teljes hibacsoport mértéke.
