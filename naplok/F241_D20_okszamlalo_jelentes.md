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

A teljes `bdb_szakasz_hu.tsv` táblában 5 158 nem üres, illesztett szakaszsor van a vizsgált scope-ban. A korábbi glosszakivonó 485 sorra nem adott címezhető glosszát. Ez csak forrásjelölt-leltár: alakragozási és pusztán szerkezeti sorok is vannak köztük, ezért nem hibaszám. A 704-es markerheurisztikát továbbra sem használjuk.

A `kartya_lap.py` új, szűk BDB-morfológiai tartalékszabálya két forrásszerkezetből vesz át glosszát: zárójeles eredetmagyarázat után a morfológiai alaklista előtt álló jelentésből, illetve a morfológiai alaknév után kettősponttal bevezetett jelentésből. A szabály csak a felsorolt BDB igei címkéknél fut, és a meglévő `_forras_ertek` kapu minden glosszát szó szerinti B18-részletként ellenőriz. Hat új sort emel ki: H0006 Haph'el „elpusztítani”, H0006 Hoph'al „elpusztíttatni”, H0559 Hiph'il „kijelenteni, ünnepélyesen elismerni”, H3045 Pu'al „ismert”, H4390 Pu'al „megtöltött, azaz drágakövekkel kirakott” és H5800 Pu'al „elhagyatottnak lenni, városról”. A B18-forrássorokat nem módosítottam.

A hat újonnan felismert sor mindegyikénél kézzel ellenőriztem, hogy a glossza a forrássor szó szerinti részlete. Ez célzott szabályellenőrzés, nem teljes adattáblás B17-mérés és nem teljes tesztfutás. A négy D20-előnézetben ezek a Strong-számok nem fordulnak elő BDB-kártyaként, így ez a javítás nem változtat a négy lap hatásmutatóján; a lapokat e változás miatt nem generáltam újra. Kiadott `lexikon/` laphoz nem nyúltam.

A többi, glossza nélkül maradó sor nem minősíthető automatikusan hibásnak. További kézi ellenőrzés viszont talált olyan lehetséges kihagyást, ahol a magyar jelentés az igehely után áll: H3885 Hithpalpel „lakik, megmarad, a sasról”, H0270 Pi'el „tárgyesettel körülzár, beborít” és H2790 Hiph'il „gonoszságot kovácsol ellene”. Ezeket a BDB angol forrással egyeztettem. Nem került rájuk automatikus szabály: az igehely utáni magyar szöveg lehet jelentés, de más sorokban versfordítás is (például H3427 Hoph'al). Ezt a teljes mintát külön kell mérni és osztályozni.

A `pontcim` teljes adattáblás számlálója ezért továbbra is `NotImplementedError`, nem nulla. A négy F286-oldali B17-lelet javítva van, és a hat új forrásszerkezetű jelöltnél a generátor glosszát ad; ez még nem zárja le a teljes B17 okcsoportot.

Az előnézetek a `D:\Claude\Bible-Study\mm-okszamlalo-D20-preview-20261210\lexikon\` mappában készülnek. Nem írjuk felül a `lexikon/` kiadott lapjait. A D20 javítási munka nem része a dokumentációs köteg-PR-nak, a külső modell-összevetésnek vagy a HAMART C5 javító kiadásának.
