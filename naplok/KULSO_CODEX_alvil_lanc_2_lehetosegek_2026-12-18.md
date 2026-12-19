# ALVIL-001 — láncmegnevezési lehetőségek, 2026-12-18

## Modell és hatókör

- 1. lépés, független újralevezetés: **gpt-6.1-sol**; forrás: a főmenetet végző alágens `spawn_agent` konfigurációja (`model=gpt-6.1-sol`).
- 2. lépés, lehetőségek és becslések: **gpt-6.1-sol**; ugyanaz a futtatási konfiguráció. A számlálás helyi Python `-B`, TSV-olvasás `split('\t')`, csv nélkül.
- A 3. lépés külön, a rögzített opciók utáni vak vélemény; annak modelladata és eredménye az összesítőben szerepel.

Csak döntés-előkészítés; a kritérium, a motívumhatár és az adatok változatlanok. DeepSeek-eredmény olvasása nélkül készült. A két kijelölt új napló kivételével nincs fájlírás, commit vagy push. A szülőutakon és az érintett alkönyvtárakban nem találtam alkalmazható AGENTS.md-t. Létrehozás előtt egyik célfájl sem létezett.

## Az 1. lépés eredménye

**Egyezik: a jelenlegi lánc H7585, egyetlen láncverse Zsolt 16:10.**

Az `adat/elofordulasok.tsv` 74 ALVIL-001 sorából 64 sor `gerinc_elem=H7585`, 10 sor `gerinc_elem=G0086`; a `strong` mező ugyanezeket adja. Az egyetlen héber Strongból álló, nem tematikus hordozó tehát H7585. Peshat-részszintű sorok a tábla rendjében: Zsolt 16:10; ApCsel 2:27; ApCsel 2:31; Luk 16:23; Jel 6:8. Az első ilyen sor könyve Zsolt, e könyv Peshat-fejezeteinek minimuma és maximuma egyaránt 16. A negatív kritériumban nincs a `lanc_mag` mintájára illeszkedő láncmegnevezés, ezért a kód Zsolt 16–16 tartományt ad. Ebből a motívum saját verseinek és a TAHOT-beli H7585-előfordulásoknak a metszete: Zsolt 16:10.

A TAHOT e versben H7585 alatt `שְׁא֑וֹל` alakot, `שְׁאוֹל` szótövet ad. A Károli: „Mert nem hagyod lelkemet a Seolban; nem engeded, hogy a te szented rothadást lásson.” A `python -B eszkozok/lekerdez.py scan H7585 --szakasz 'Zsolt 16:10'` naplókapcsoló nélküli ellenőrzése: 1 igehely, 1 token.

Levezetési források: `eszkozok/lapgen/szamitas/nyelvi_hatter.py::_lanc_szavak`; `eszkozok/lapgen/bemenet/motivum.py::lanc_mag`; `adat/SEMA.md` 2.53 „A lánc honnan jön”; a sablon „A 4.11 visszhang-blokk szabályai” 0. pontja és hiánymondatai. A kódot nem módosítottam. A sablon szerint az egyverses lánc fennmaradásához is szerkesztői szó kell.

## A lehetőségek közös értelmezése

A következő szövegek a HAMART-001 „az 1Móz 3–9 láncára” és a TEREMT-001 „a szó az 1Móz 1–8 láncára három versben tartozik” szerkezetét követő **javasolt kiegészítések**, nem átírt kritériumok. Az ISTENTISZT-001 kritériuma nem nevez meg ilyen könyv–fejezethatárt, ezért onnan nincs átvehető lánctartomány.

A láncversek mindenhol a **motívum saját, beépített versei ∩ megnevezett könyv és fejezetek ∩ héber H7585** metszete. Nem az egész fejezetsor, nem az összes magyar „sír/pokol/mélység”, és nem a görög fordítás többlete kerülne be. A jelenlegi 64 H7585-sor mindegyikének van pontos TAHOT-versazonosítója; az itt javasolt halmazok minden verse teljesíti a lexikai kritériumot. Ezek a láncból való kihagyások, nem a motívumból történő kizárások.

A 4.11 néven hivatkozott, ma a 9. Hatástörténetben álló ÓSZ-fordítástáblának **mindegyik opciónál 1 H7585-adatsora és 3 összesített fordításcellája** lenne; fejléc, elválasztó, esetleges külön betoldássor és az ÚSZ-ág nincs a sorszámban. A forrás–vers munkacellák becslése külön szám: N láncvers × 3 forrás. Ez **nem ténylegesen kinyert vagy ellenőrzött megfelelők száma**. A kinyerő tábla tartalmát ehhez nem mértem. Betoldást nem feltételeztem.

A sorbecslés kódhelye: `eszkozok/lapgen/szamitas/hatastortenet.py:422` a lánc szavait veszi, `:494` szavanként egy `OszSor`-t épít, benne a `FORDITASOK` három összesített cellájával. Ez szerkezeti becslés: `:417` szerint ókori kinyerési sor vagy lánc hiányában maga a blokk sem készül el. A `:434` a Targum nevezőjét a forrás által fedett versekre szűri. A becslés nem egy most lefuttatott lapgenerálás eredménye.

| Opció | Megnevezés | Láncversek | 4.11 adatsor | Becsült Targum / Vulgata / LXX munkacella | Becsült összes hely / forrással vizsgálható hely |
|---|---|---:|---:|---|---:|
| A | az egyverses lánc marad | 1 | 1 | 1 hiányjelzés / 1 / 1 | 3 / 2 |
| B | az 1Móz 37–44 lánca | 4 | 1 | 4 / 4 / 4 | 12 / 12 |
| C | a Zsolt 16–49 lánca | 6 | 1 | 6 hiányjelzés / 6 / 6 | 18 / 12 |
| D | a Zsolt 6–141 lánca | 15 | 1 | 15 hiányjelzés / 15 / 15 | 45 / 30 |

A zsoltári Targum-helyeknél a szabály szerinti mondat állna: „nincs Targum-forrás (az Onkelos csak a Mózes-könyveket fedi)”; ezek nem számítanak a Targum N-jébe. A B opció Targum-becslése az Onkelos könyvi lefedettségén alapul, nem igazolt szómegfeleléseken. A Vulgata/LXX számai tervezett vizsgálati helyek, nem a helyi forrás meglétének vagy a fordítás azonosságának igazolásai.

Kinyerés nélkül: „a megfelelő kinyerése még nem történt meg”; ellenőrizetlen sorral: „nincs ellenőrzött adat”; ellenőrzött, alak nélküli sorral: „nincs megfelelő szó”. A becslés egyiket sem írja felül.

## A — az egyverses lánc marad

**Pontos döntési szöveg:** „A szó lánca egyverses marad: Zsolt 16:10.” Ez a szerkesztő kifejezett jóváhagyását rögzítené; nem új tartományt kereső szöveg.

**Láncversek (1):** Zsolt 16:10.

**Kockázat:** megmarad a Péter által idézett ígéret központja, de ugyanazon héber szó több versen át megfigyelhető fordítói azonossága nem mérhető a láncon belül. A másik ószövetségi ígéret, Hós 13:14, továbbá Zsolt 49:16 és 1Sám 2:6 a láncon kívül marad. Negatív kritériumba ütköző bekerülés: a meghatározott halmazban 0.

## B — az 1Móz 37–44 lánca

**Pontos javasolt kiegészítés:** „A szó az 1Móz 37–44 láncára négy versben tartozik (37:35, 42:38, 44:29, 44:31).”

**Láncversek (4):** 1Móz 37:35; 1Móz 42:38; 1Móz 44:29; 1Móz 44:31.

**Kockázat:** a József-történet ismétlődő családi gyászformulája összefüggő elbeszélést ad, és mindhárom fordítás vizsgálható lehet; a teljes lexikai motívumot viszont egyetlen élethelyzetre szűkíti a láncban. Zsolt 16:10 és Hós 13:14 egyaránt kimaradna a láncból, velük a forráskivonatban kijelölt két ígéret is. Negatív kritériumba ütköző bekerülés: 0; a magyar „sír/koporsó” mögött mind a négy versben H7585 áll.

## C — a Zsolt 16–49 lánca

**Pontos javasolt kiegészítés:** „A szó a Zsolt 16–49 láncára hat versben tartozik (16:10, 18:6, 30:4, 31:18, 49:15–16).”

**Láncversek (6):** Zsolt 16:10; Zsolt 18:6; Zsolt 30:4; Zsolt 31:18; Zsolt 49:15; Zsolt 49:16.

**Kockázat:** együtt marad a nem elhagyás ígérete, a felhozatal és a kiváltás, de az egymástól távoli zsoltárok határa értelmező válogatás, nem összefüggő elbeszélés. A tartomány a gonoszok Seolját (31:18; 49:15) is felveszi, ezért nem nevezhető kizárólag szabadulási láncnak. Kimarad Zsolt 86:13, Zsolt 139:8 és Hós 13:14. Negatív kritériumba ütköző bekerülés: 0. A hat versben hét H7585-token van; a nevező és a becslés hat versre épül.

## D — a Zsolt 6–141 lánca

**Pontos javasolt kiegészítés:** „A szó a Zsolt 6–141 láncára tizenöt versben tartozik (6:6, 9:18, 16:10, 18:6, 30:4, 31:18, 49:15–16, 55:16, 86:13, 88:4, 89:49, 116:3, 139:8, 141:7).”

**Láncversek (15):** Zsolt 6:6; Zsolt 9:18; Zsolt 16:10; Zsolt 18:6; Zsolt 30:4; Zsolt 31:18; Zsolt 49:15; Zsolt 49:16; Zsolt 55:16; Zsolt 86:13; Zsolt 88:4; Zsolt 89:49; Zsolt 116:3; Zsolt 139:8; Zsolt 141:7.

**Kockázat:** a helyi adatok valamennyi zsoltári H7585-helyét átfogja; megőrzi a jelenlegi horgonyt és a halottak helye, az ítélet, a kiáltás, a szabadulás, az isteni jelenlét különböző használatait. A „lánc” itt könyvön belüli lexikai sor, nem egyetlen történet. A legnagyobb vizsgálati terjedelmű opció; Hós 13:14, 1Sám 2:6 és a József-történet ebben is láncon kívüli. Negatív kritériumba ütköző bekerülés: 0; a közbeeső, H7585 nélküli zsoltárversek nem kerülnek be. A tizenöt versben tizenhat H7585-token van.

## Mérési nyom

A saját `split('\t')`-szűréssel kapott 1 / 4 / 6 / 15 verset a naplózás nélküli `lekerdez.py scan H7585 --szakasz ...` ellenőrizte: `Zsolt 16:10`; `1Móz 37:1-44:34`; `Zsolt 16:1-49:21`; `Zsolt 6:1-141:10`. A CLI a többfejezetes alakot vershatárokkal fogadja el; a kezdeti, puszta fejezethatáros két hívás bemeneti hibát adott, adatmódosítás nélkül, majd a fenti szabályos alakokkal egyező eredmény született. Ez a CLI-szintaxis eltérése, nem a lánc levezetésének bizonytalansága.

A `lanc_mag` jelenlegi mintája egy könyvet és két fejezetszámot olvas (`az? <könyv> <n>–<m> láncára`), ezért a Zsolt 16:10 és Hós 13:14 közös, többkönyves láncát ezek az opciók nem ígérik. A teljes lexikai motívum és a visszhangtábla kijelölt lánca különböző terjedelmű marad.
