**Fő lelet:** könyvenkénti BDB-szeletet ma **senki nem kínál** (8 célzott keresés; a legközelebbi, BDB-alapú Armstrong–Busby–Carr csak glosszát adott, és nem kapható); a verssorrendes, ritka szavas (teljes ÓSZ-ben < 50) szeletben **a mai adat a vers-szavak 96%-ához pontos BDB-jelentéspontot ad** (Jónás 125 / 130, Zsoltárok 3 962 / 4 096), egy Jónás-kötet **20 A5 oldal** (héber + Károli szöveggel 27); a vers–jelentéspont tábla „17%”-a (27 232 sor) **mind olyan szócikk (4 977 Strong), amelyet a BDB maga nem tagol — nincs mit javítani**; minden előfordulás jelentésponthoz rendelése finomításként **kb. 110–150 USD** (Sonnet 5.5, Batch, ×1,7), előfeltételként nem kell.

# A BDB-kiadvány többlete — versenytársak, egyszerű és verssorrendes szeletek, jelentéspont-lefedés (2026-11-30)

*Proveniencia: scope=BDB-kiadvány-többlet (A: versenytárs és saját többlet; B: vers–jelentéspont lefedés; C: oldalszám-formátum) | forras=a repó (`adat/bdb_vers_jelentes.tsv`, `adat/bdb_szakaszok.tsv`, `adat/bdb_szakasz_hu.tsv`, `adat/bdb_forras_javitas.tsv`, `adat/bdb_igehely_javitas.tsv`, `adat/karoli_strong/parok_*.tsv`, `konkordancia/TAHOT_kivonat.tsv`, `konkordancia/Macula_heber_*.tsv`, `konkordancia/LXX_versszintu_parok.tsv`, `adat/elofordulasok.tsv`, `adat/motivumok.tsv`) és élő weblapok 2026-11-30 (URL-ek a 1. pontban) | ts=2026-11-30 | modell=claude-opus-5-5. A számok szkripttel számoltak (`split('\t')`), a nyers tábla a kontextusba nem került. Az API-árak a Claude API dokumentációjának 2026-11-03-i gyorsítótárából (Sonnet 5.5: 2 / 10 USD, Haiku 5.5: 0,10 / 0,50 USD, Opus 5.5: 4 / 20 USD millió bemeneti / kimeneti tokenenként; a Batch API −50%). Fizetős API nem futott.*

Ez kutatás, nem megvalósítás: kiadvány és adat nem készült, a repó adata nem változott, külső félnek nem írtam. Előzmény: `naplok/BDB_ELADHATOSAG_FELMERES_2026-11-30.md` (#895); a 2. akadálya (#878, L7) azóta merge-ben van (2026-11-30 09:48, `gh pr view 878`).

---

## 1. (A) Versenytárs-térkép

*Proveniencia: scope=BDB-versenytárs | forras=élő weblapok, lekérve 2026-11-30, egy webes kutató alügynökkel (30 keresés, 35 lapkérés); „L” = a lap beolvasva, „K” = csak keresési kivonat (a lap 403/404/429 hibát adott) | modell=claude-opus-5-5. Az árak a lap szerint, áfa és szállítás nélkül; ahol a lap nem adott árat, azt írom.*

### 1.1 Teljes BDB-kiadások

| Kiadás | Formátum | Könyvenkénti nézet | Ár | Forrás |
|---|---|---|---|---|
| Hendrickson-utánnyomás (`hendricksonpublishers.com/p/the-brown-driver-briggs-hebrew-and-english-lexicon/9781565632066/`) | keménytáblás, 1 232 oldal | nincs | a kiadói lapon összeg nincs; viszonteladói listaár 39,95 USD | L / K |
| Logos „Enhanced BDB” (`logos.com/product/1796`) | szoftver | magában nincs; a Logos „Word List” eszköze egy szakasz lemmáit listázza, a lemma a BDB-re kattintható | 29,99 USD | L |
| Logos „Abridged BDB” (`logos.com/product/677`) | szoftver | nincs | **0 USD** | L |
| Accordance BDB Complete / Abridged | modul | keresés + Analytics adhat szakaszonkénti lexémalistát | 69,90 / 29,90 USD | K |
| Olive Tree BDB (`olivetree.com/store/product/21259`) | alkalmazás | nincs | 24,99 USD | L |
| Bible Hub, Blue Letter Bible, Sefaria, marvel.bible, Open Scriptures | web / XML | teljes szócikk Strongonként; a BLB könyvek szerint csoportosított igehely-indexet ad, szűrő nélkül | ingyenes (Open Scriptures: CC BY 4.0) | L |

### 1.2 Könyvenként szerkesztett olvasói segédletek

| Kiadvány | Mit ad könyvenként | Ár, elérhetőség | Forrás |
|---|---|---|---|
| **Armstrong–Busby–Carr: A Reader's Hebrew-English Lexicon of the OT** (Zondervan, 2013, 720 oldal) | fejezet- és verssorrendben **az ÓSZ-ben 50-nél ritkább szavak** glosszája, a BDB alapján; gyakoriság a könyvben és az ÓSZ-ben; a szócikk végén a BDB oldalszáma | a kiadói lap szerint **„Not available”** | L (`zondervanacademic.com/products/a-readers-hebrew-english-lexicon-of-the-old-testament`) |
| Osborne–Meek: A Book-by-Book Guide to Biblical Hebrew Vocabulary (Hendrickson, 2020, 208 oldal) | könyvenkénti gyakorisági lista, könyvre szabott rövid glossza (forrás: DCH, HALOT, Holladay, BDB); a Tizenkét próféta egy fejezet | Logos 15,99 USD; nyomtatott: a lapon összeg nincs | L |
| BHS: A Reader's Edition (Hendrickson/DBG, 1 792 oldal) | lábjegyzetben a **70-nél ritkább** szavak glosszája és elemzése, a többihez szójegyzék | 69,95 USD-tól | L |
| A Reader's Hebrew Bible, 2. kiadás (Brown–Smith, Zondervan) | lábjegyzetes glossza | 59,71 USD (Christianbook; listaár 89,99) | K |
| GlossaHouse: Jonah, An Illustrated Hebrew Reader's Edition | lábjegyzetes glossza a **100-nál ritkább** szavakhoz, a többihez szójegyzék | a lap nem töltött be | K |
| Tucker: Jonah, A Handbook on the Hebrew Text (Baylor, 132 oldal) | versenkénti nyelvtani-szintaktikai elemzés, nem szótár | 34,99 USD; Logos 16,99 USD | L |

### 1.3 Igaz-e, hogy könyvenkénti BDB-szelet nincs?

**Kiadványként igaz** (8 célzott keresés: „BDB by book”, „Brown-Driver-Briggs Jonah”, „lexicon of Ruth Hebrew”, „book-by-book Hebrew lexicon”, „Hebrew reader's lexicon Genesis” stb.; Amazon, Lulu, Leanpub, Gumroad, Logos, Accordance): olyan kiadványt, amely a BDB szócikkeit vagy jelentéspontjait egy bibliai könyv szerint adja, nem találtunk. Három megszorítás: (1) az Armstrong–Busby–Carr ugyanezt a műfajt adta BDB-alapú **glosszával** (nem szócikkel), és ma nem kapható [értelmezés: a koncepció előzménye, a recenzens ezt idézi majd]; (2) az Osborne–Meek könyvenkénti, kapható és olcsó, de rövid glosszás és több szótárból merít; (3) **funkcióként** a könyvenkénti BDB-nézet a Logosban és az Accordance-ban előállítható (lemmalista → szócikk), kiadványként nem.

### 1.4 Magyar piac

Héber–magyar könyvenkénti szótári segédletnek, héber–magyar interlineáris ÓSZ-nek és Strong-alapú teljes héber–magyar szótárnak **nem találtuk nyomát** (Kálvin, Harmat, Patmos, Szent Jeromos Bibliatársulat, szentiras.hu). Ami van: Egeresi László Sándor: *Bibliai héber–magyar szótár* (Budapest, 2022; egy egyetemi tárgyleírás kötelező irodalomként idézi, bolti lapját és árát nem találtuk — **ez az első ellenőrizendő versenytárs**); Árus László: *Ószövetségi héber–magyar szómagyarázat* (1996, 784 oldal, K); Kustár Zoltán szószedete (1998, jegyzet, K); Pollák Kaim *Héber–magyar teljes szótára* (1881, reprint 1981, antikvár, K); a szeroczei On-line Biblia Strong-keresővel (L). A szeroczei lap „Óhéber szavak” menüjének tartalmát nem láttuk.

### 1.5 Nyomtatás és e-könyv díjai (a (C)-hez is)

Amazon KDP, fekete-fehér, normál méret (`kdp.amazon.com/en_US/help/topic/G201834340`, L): **kb. 100 oldal 2,30 USD / 2,05 EUR** nyomdai költség, **kb. 600 oldal 8,20 USD / 7,95 EUR** (24–110 oldalig fix díj, fölötte oldalanként 0,012 USD). Lulu, 6×9 hüvelyk, 100 oldal, puhatáblás: 4,11 USD (a blogcikk dátuma bizonytalan). Gumroad közvetlen eladás: 10% + 0,50 USD/tranzakció. A Leanpub díjoldala nem töltött be. Példa-ár héber szókincs-e-könyvre: 9 USD (Gumroad, K), 22 USD (SBL Press, K).

## 2. (A) A mi többletünk — mi van kész a repóban, és mit ér

**Javítás az előző felméréshez.** A #895 6.1 pontja a `konkordancia/LXX_versszintu_parok.tsv`-t (104 518 sor) könyvenkénti LXX-megfelelőként sorolta; a tábla valójában **csak 27 héber Strong** sorait hordozza (a motívumkutatás szavai), tehát könyvszelethez nem alap. A teljes LXX-réteg a Macula héber tokenszintű görög megfelelője: `konkordancia/Macula_heber_*.tsv` (39 fájl), **475 911 token, ebből 373 897-nél (78,6%) van görög mező**, 7 369 Strongnál (CC BY 4.0, Biblica; a χ/ξ-csere és a hibás görög Strong javítása: F115, `adat/lxx_strong_javitas.tsv`, 35 sor). Ez szóillesztés, nem versszintű együttelőfordulás.

| # | Többlet | Kész adat (fájl, sor) | Munka a szeletig [becslés ×1,7] | Kinek ér pénzt | Megkülönböztet? |
|---|---|---|---|---|---|
| T1 | **A BDB hivatkozásainak versenkénti feloldása jelentésponthoz** (melyik vers melyik jelentéspont alá tartozik) | `adat/bdb_vers_jelentes.tsv`: 162 053 sor, 161 367 élő; ebből 124 511 jelentéspontos (109 524 `biztos`), 9 886 a szócikk fejében, 26 970 tagolatlan szócikkben; vak mintán 94,0% (`naplok/F185_jelentes.md` 8.) | kész; a szeletben csak szűrés (a #895 6.6 szeletgenerátorának része) | angol és magyar olvasó: a könyvben előforduló helyhez a szócikknek csak az a pontja kell, amely oda vonatkozik | **igen** — a webes BDB-k a szócikket egészben adják (1. pont); a feloldott és ponthoz kötött hivatkozás a mi adatunk |
| T2 | **Javított hivatkozások és héber szöveg** | `adat/bdb_forras_javitas.tsv`: 43 859 sor, ebből `javitva` 21 477 (héber szórend 36 320 jelölt, pe/mem 6 781, hivatkozás 443 + 7 kézi, rés/dálet 252, átírás 43); `adat/bdb_igehely_javitas.tsv`: 93 sor; #821 és #878 (L7) merge-ben | kész; az L8 (kiesett arab/etióp szavak) még nyitott | aki a nyomtatott BDB hibáival dolgozik (diák, lelkész) | **részben** — a hibák javítása eladási érv, de magában láthatatlan; a „javított kiadás” jelölés a front-matterben mondható ki |
| T3 | **MT → Károli versszám-átkulcsolás** | `bdb_vers_jelentes.tsv` `vers_feloldas`: `atkulcsolt` 6 082 + `atkulcsolt_f85` 2 783 + `atkulcsolt_karoli_szoveg` 218 = **9 083 hivatkozás**, ahol a BDB (MT) versszáma más, mint a magyar Bibliáé | kész | **magyar olvasó**: a magyar Bibliában a hivatkozott vers megtalálható | **igen, magyarul** — egyetlen angol BDB-kiadás sem kulcsol Károlira |
| T4 | **Károli–Strong párosítás** | `adat/karoli_strong/parok_*.tsv`: 66 fájl, 598 715 sor (szópár, bizonyossággal; ÓSZ+ÚSZ); a BDB-szócikkekre összesítve `adat/bdb_karoli.tsv` csak 674 Strongra (régi, F80) | a könyvszelethez új összesítés: könyv × Strong → Károli-alakok, kb. 1 nap ×1,7 ≈ 2 nap | **magyar olvasó**: a héber szó mellé a Károli saját szava az adott versben | **igen, magyarul** |
| T5 | **LXX-megfelelő szóillesztéssel** | Macula (lásd fent): 373 897 token görög mezővel | szeletbe: könyv × Strong → görög lemmák gyakorisága, kb. 1 nap ×1,7 ≈ 2 nap; a görög lemma neve az LSJ/BY-SA rétegből nem jöhet (`Elofizetes_es_tamogatoi_modell.md` 49–58.), csak a Strong-számhoz tartozó közkincs alak | angol és magyar haladó olvasó (LXX–ÚSZ kapcsolat) | **részben** — a Logos/Accordance tud héber–görög megfelelést (a CC BY Macula bárkié), de könyvszeletben nyomtatva [értelmezés] nem láttam |
| T6 | **Gyakoriság és első előfordulás könyvenként** | nincs kész tábla; a `TAHOT_kivonat.tsv` (469 300 sor, 8 557 Strong, 2 511 hapax) egy lépésben adja | kb. 0,5 nap ×1,7 ≈ 1 nap | olvasó és tanuló: mit kell megtanulni a könyvhöz (gyakoriság szerinti sorrend) | **nem** — a reader's lexiconok pont ezt adják (1. pont) |
| T7 | **Magyar fordítás jelentéspontonként** | `adat/bdb_szakasz_hu.tsv`: 36 621 szakasz, 8 090 Strong (a fordítás a szakaszokhoz illesztve); `adat/forditasok.tsv` BDB 30 000 sor | a szeletben ugyanaz a szűrés, mint T1 | **magyar olvasó**: héber–magyar teljes szótár ma nincs (1. pont, magyar piac) | **igen, magyarul** — de a gépi fordítás (DT116) és a lektorálatlanság a #895 7. döntése |
| T8 | **Motívumcikkek kapcsolódása** | `adat/motivumok.tsv` 9 motívum; `adat/elofordulasok.tsv` 250 sor, 40 Strong; `lexikon/` 14 lap | nincs munka, de kevés: egy könyvszeletben néhány Strongnál jelenne meg | a lexikon olvasója | **igen, de ma kicsi**: 40 Strong a 8 099-ből; kiadványban mellékes, a lexikonra mutató kereszthivatkozásként van értelme |

**Magyar és angol piac külön [értelmezés a fenti táblából és az 1. pontból]:**
- **Magyar piacon** a T7 + T3 + T4 együtt olyat ad, amit semmi nem ad: a héber szó teljes szótári szócikke magyarul, a könyvben ténylegesen előforduló jelentésponttal, a magyar Biblia versszámával és a Károli saját szavával. Itt maga a magyar szöveg az érték; a versenytárs (ha van) rövid glosszát ad (1. pont, magyar piac). Kockázat: gépi fordítás, lektorálás nélkül (#895 7. döntés).
- **Angol piacon** a BDB szövege ingyen elérhető (Bible Hub, marvel.bible, Sefaria, Open Scriptures), és a könyvenkénti olvasói szótár-műfaj létezik (1. pont). A különbség csak a T1 (jelentéspont-szűrés: „a szócikkből csak az, ami ebben a könyvben érvényes”) + T2 (javított szöveg) + T5 lehet. Ez szűk, de valódi rés; vevője az, aki a BDB-t használja, de a teljes szócikket sokallja.

### 2.1 A reader's lexiconok szerkezete (forrással) és a különbség a miénktől

| Kiadvány | Rendezés | Ritka-szó küszöb (teljes ÓSZ) | Mit ad a szóhoz | Forrásszótár | Forrás |
|---|---|---|---|---|---|
| Armstrong–Busby–Carr | könyvön belül fejezet és vers | **< 50**; függelék: az 50-nél gyakoribb héber (és 10-nél gyakoribb arámi) szavak | glossza + gyakoriság (könyv, ÓSZ) + BDB-oldalszám | BDB | L (kiadói lap); hogy ismétli-e a glosszát, a lap nem mondja |
| Brown–Smith: A Reader's Hebrew Bible | lapalji jegyzet a szöveg alatt | **≤ 100** (arámi ≤ 25); függelék a gyakoriakról | szövegösszefüggéshez igazított glossza | HALOT és BDB | K (recenzió; a kiadói lap 404) |
| BHS: A Reader's Edition | lapalji jegyzet, minden lapon újra | **< 70**; a gyakoriak a kötet végén | glossza + alakelemzés | „általában” HALOT; BDB és DCH a besoroláshoz | L (kiadói lap és a DBG bevezetője) |
| GlossaHouse Jonah reader | lábjegyzet | **< 100** | glossza | — | K |
| Baylor Handbook (Jonah) | versről versre elemzés | — | nyelvtani-szintaktikai magyarázat, nem szótár | — | L |

**Igen, a műfaj így épül:** verssorrend (vagy a szöveg alatti jegyzet), ritka-szó küszöb (50, 70 vagy 100), a gyakoriak külön szójegyzékben. **A különbség a miénktől** [értelmezés]: (1) mindegyik egy-két szavas **glosszát** ad, a miénk a BDB **teljes jelentéspontját** (meghatározás, rokon nyelvi adat, hivatkozások); (2) a glossza a kiadó szerkesztői döntése, a miénk a BDB saját besorolása a versre, ahol a BDB a verset idézi (T1), ezt a forrás igazolja; (3) a miénk ad magyar változatot Károli-szóval és -versszámmal (T3, T4, T7) — ilyen nincs; (4) az egyetlen BDB-alapú (Armstrong–Busby–Carr) nem kapható.

### 2.2 Egyszerű szeletelések — előfordulásonkénti besorolás nélkül

*Proveniencia: scope=BDB-szeletek | forras=`konkordancia/BDB_teljes_unabridged.tsv` (angol teljes szócikk), `adat/forditasok.tsv` (BDB, nem `elavult`: magyar teljes szócikk), `adat/bdb_szakaszok.tsv` + `adat/bdb_szakasz_hu.tsv` (fej és jelentéspont, angol és magyar), `adat/glosszak_heber_hu.tsv` (szójegyzék-sor), `konkordancia/TAHOT_kivonat.tsv` (gyakoriság a teljes ÓSZ-ben, a H9xxx előtagok nélkül), `adat/bdb_vers_jelentes.tsv` | ts=2026-11-30 | modell=claude-opus-5-5. Oldal = karakter / 1 800 (A5) vagy / 3 200 (A4), szedés nélkül (4. pont). Szójegyzék-sor = 25 karakter + glossza. A gyakoriság a TAHOT tokenszáma: a reader's lexiconok számolása ettől eltérhet.*

**Viszonyítás:** a teljes szótár angolul 6 332 490 karakter (3 518 A5 / 1 979 A4 oldal), magyarul 6 490 326 (3 606 / 2 028).

**(1) Betűnkénti kötetek a teljes szótárból.** A héber címszó kezdőbetűje szerint (a `bdb_szakaszok.tsv` fejének első héber betűje, NFD-normalizálva; 44 Strongnál nem állapítható meg). **Mérési csapda:** a פ alá csak 5 Strong esik, mert a forrásban a dagesses pe dagesses memként áll (DT228, a `bdb_forras_javitas.tsv` `pe_mem` sorai): a pe-vel kezdődő szócikkek ma a מ alatt vannak, a kötetbontás csak a javított alakon futhat. A legnagyobb betű így a מ (a pe-vel együtt 1 289 Strong; magyarul 461 A5 / 259 A4 oldal), utána a ש (736 Strong; 325 / 183), az א (316 / 177), az ע (276 / 155), a ח (260 / 146). Hat kb. 600 A5 oldalas kötet adódik (pl. א–ב, ג–ז, ח–י, כ–מ, נ–ע, פ–ת) [javaslat, nem mért szedés]. **Munka:** a közös renderelő (#895 4. pont: kb. 13 munkanap) + kötetbontás 0,5 nap ×1,7 ≈ 1 nap. **Többlet a ma ingyen elérhetőhöz képest:** angolul **nincs** (ugyanaz a szöveg ingyen a weben, a Hendrickson-kötet 39,95 USD, a Logos rövidített BDB 0 USD; a javított hivatkozások, T2, kevés eladási érv); magyarul **maga a fordítás** (1.4: teljes héber–magyar BDB nincs).

**(2) Könyvenként: a ritka szavak teljes szócikkel, a gyakoriak szójegyzékben** (a reader's lexiconok gyakorlata, 2.1):

| Könyv | Strong a könyvben | ritka < 50 | Angol (< 50) | Magyar (< 50) | ritka < 100 | Angol (< 100) | Magyar (< 100) |
|---|---|---|---|---|---|---|---|
| Jónás | 241 | 74 | 79 436 kar — 44 A5 / 25 A4 | 81 110 — 45 / 25 | 99 | 140 297 — 78 / 44 | 146 062 — 81 / 46 |
| Ruth | 301 | 107 | 106 066 — 59 / 33 | 108 743 — 60 / 34 | 137 | 173 880 — 97 / 54 | 179 324 — 100 / 56 |
| 1Mózes | 1 729 | 1 161 | 920 210 — 511 / 288 | 937 524 — 521 / 293 | 1 355 | 1 333 065 — 741 / 417 | 1 368 284 — 760 / 428 |
| Zsoltárok | 2 104 | 1 497 | 1 379 375 — 766 / 431 | 1 414 870 — 786 / 442 | 1 725 | 1 898 740 — 1 055 / 593 | 1 956 932 — 1 087 / 612 |
| mind a 39 könyv | 38 234 könyv×Strong | 22 716 | 19,5 M — 10 822 / 6 087 | 19,9 M — 11 041 / 6 210 | 27 337 | 29,7 M — 16 526 / 9 296 | 30,6 M — 16 990 / 9 557 |

**Munka:** szeletgenerátor (könyv → Strong-lista → gyakorisági szűrés → teljes szócikk / szójegyzék-sor) 2,5 nap ×1,7 ≈ 4 nap + a közös renderelő. **Többlet:** a reader's lexiconok glosszája helyett a **teljes BDB-szócikk** a ritka szavakra (a ritka szó szócikke rövid: Jónásnál a 74 ritka szó átlagosan kb. 1 000 karakter); angolul ez az Armstrong–Busby–Carr (nem kapható) helyét veszi át; magyarul nincs előzmény.

**(3) Könyvenként a mai vers–jelentéspont adattal** (ahol a BDB a könyvben idézi a szót: a fej + az idézett pont(ok); különben a teljes szócikk), minden szóra:

| Könyv | Ponttal / teljes szócikkel | Angol | Magyar |
|---|---|---|---|
| Jónás | 61 / 180 | 872 875 kar — 485 A5 / 273 A4 | 905 030 — 503 / 283 |
| Ruth | 68 / 233 | 950 480 — 528 / 297 | 983 063 — 546 / 307 |
| 1Mózes | 168 / 1 561 | 3 161 682 — 1 756 / 988 | 3 268 761 — 1 816 / 1 021 |
| Zsoltárok | 172 / 1 932 | 3 779 926 — 2 100 / 1 181 | 3 914 260 — 2 175 / 1 223 |

**Ez a változat magában nem olvasóbarát:** a könyvben előforduló gyakori szavaknál a BDB ritkán idézi épp ezt a könyvet, ezért a hatalmas szócikkek (H1961, H5414, H0559 …) egészben maradnak; egy Jónás-kötet így 485 A5 oldal (a #895 6.2 átlagos szakaszhosszal becsült 82 oldala tehát túl optimista volt: a pontos számolás a teljes szócikket a tényleges hosszal veszi). **A ritka-szó szűréssel (2) együtt** viszont a (3) a (2)-n belül finomít: a ritka szavak többsége egyjelentésű vagy a BDB idézi a helyét (lásd 2.3). **Munka:** 2 nap ×1,7 ≈ 3,4 nap + renderelő. **Többlet:** a T1 (jelentéspont-szűrés), amit sehol nem kínálnak.

### 2.3 A verssorrendes változat (Jónás, Zsoltárok)

*Ugyanaz a proveniencia, mint 2.2. Szabály [definíció]: versenként (versfej 10 karakter) a vers szavai (mind, vagy csak a teljes ÓSZ-ben < 100, ill. < 50-szer előfordulók); egy szó (Strong, jelentéspont) párja **az első előfordulásánál** kap bejegyzést (a további előfordulás nem ismétel — az Armstrong–Busby–Carr gyakorlatát a kiadói lap nem mondja ki, 2.1), igehely-jellel (12 karakter). A bejegyzés: **pontos** — a BDB a verset idézi: 60 karakteres fejsor + az idézett jelentéspont szövege; **triviális** — a Strongnak 0 vagy 1 jelentéspontja van: a teljes (rövid) szócikk; **közelítő** — egyébként: fejsor + az első jelentéspont első 300 karaktere, „közelítő” jelöléssel (egyszer Strongonként). Bibliaszöveg: héber a TAHOT szóalakjaiból, a Károli a `Karoli_1908.tsv`-ből (magyar kiadás), a KJV a `KJV_teljes_szoveg.tsv`-ből (angol kiadás).*

| Könyv, szókör | Vers-szó | pontos (BDB) + triviális | csak közelítő | Bejegyzés | Angol szöveg nélkül | Angol héber + KJV szöveggel | Magyar szöveg nélkül | Magyar héber + Károli szöveggel |
|---|---|---|---|---|---|---|---|---|
| Jónás, minden szó | 636 | 227 + 96 = **323 (50,8%)** | 313 | 277 | 164 953 kar — 92 A5 / 52 A4 | 178 224 — 99 / 56 | 167 726 — 93 / 52 | 180 384 — 100 / 56 |
| Jónás, < 100 | 165 | 81 + 78 = **159 (96,4%)** | 6 | 101 | 47 753 — 27 / 15 | 61 024 — 34 / 19 | 48 122 — 27 / 15 | 60 780 — 34 / 19 |
| Jónás, < 50 | 130 | 50 + 75 = **125 (96,2%)** | 5 | 75 | 35 434 — **20 / 11** | 48 705 — 27 / 15 | 35 960 — **20 / 11** | 48 618 — 27 / 15 |
| Zsoltárok, minden szó | 18 574 | 9 403 + 2 298 = **11 701 (63,0%)** | 6 873 | 3 400 | 1 733 143 — 963 / 542 | 2 156 885 — 1 198 / 674 | 1 765 421 — 981 / 552 | 2 166 535 — 1 204 / 677 |
| Zsoltárok, < 100 | 6 199 | 4 021 + 1 805 = **5 826 (94,0%)** | 373 | 1 993 | 822 853 — 457 / 257 | 1 246 595 — 693 / 390 | 836 550 — 465 / 261 | 1 237 664 — 688 / 387 |
| Zsoltárok, < 50 | 4 096 | 2 555 + 1 407 = **3 962 (96,7%)** | 134 | 1 619 | 650 349 — **361 / 203** | 1 074 091 — 597 / 336 | 663 064 — **368 / 207** | 1 064 178 — 591 / 333 |

**A fő lelet:** a ritka szavaknál (< 50 / < 100) **a mai adat a vers-szavak 94–97%-ához pontos jelentéspontot ad** (a BDB idézi a helyet, vagy a szónak egy jelentése van); a „minden előfordulás jelentésponthoz” (3.2) csak a gyakori szavaknál számít, tehát **finomítás, nem előfeltétel**. A közelítő bejegyzés (Jónás < 50: 5 vers-szó, Zsoltárok < 50: 134) jelölve áll.

**A bibliaszöveg mennyivel növel:** Jónás héber 6 642 + Károli 6 016 = **12 658 karakter (+7 A5 / +4 A4 oldal)**, angolul héber + KJV 13 271 (+7 / +4); Zsoltárok héber 194 636 + Károli 206 478 = **401 114 karakter (+223 A5 / +125 A4)**, angolul + KJV 229 106 → 423 742 (+235 / +132). A kis könyvnél a szöveg elhanyagolható, a Zsoltároknál a < 50-es kötetet kb. 60%-kal növeli.

**Munka** [becslés ×1,7]: a verssorrendes szeletgenerátor (vers-iterátor, első előfordulás, a három bejegyzés-típus, jelölés) 3 nap → kb. 5 munkanap; a szöveges változat (héber RTL + Károli/KJV két hasábban vagy egymás alatt) a közös renderelőben +1,5 nap → kb. 2,5 munkanap; a közös renderelő (#895 4. pont) kb. 13 munkanap, egyszer. Az első kötet (Jónás) mintaolvasása 1 nap → 1,7.

**A szövegek licence** (`adat/licencek.tsv`): a héber szöveg a TAHOT-ból (20. sor: CC BY 4.0, megjelölés kötelező, kereskedelmi használat engedett); a Károli 1908 közkincs a mű kora miatt (9. sor, DT-F33e; a digitális forrás licence „tisztázatlan” jelzésű); **a KJV szövege (58. sor) közkincs és szabadon másolható, de az Egyesült Királyságban nyomtatásához és nyomtatott példány behozatalához a Korona szabadalma (letters patent) miatt engedély kell — print-on-demandnál, ahol az Amazon.co.uk az Egyesült Királyságban nyomtat, a KJV-s nyomtatott kiadást az ottani piacról ki kell zárni, vagy KJV nélkül kell kiadni** [értelmezés a licencsorból, nem jogi vélemény].

### 2.4 Rangsor — a legerősebb kiadvány-ötletek

*[értelmezés; a számok a 2.2–2.3 mérései, a kereslet nem mért]*

1. **Magyar BDB-olvasószótár könyvenként, verssorrendben (ritka szavak, < 50 vagy < 100).** *Teológushallgatónak és lelkésznek, aki héberül olvassa Jónást: versről versre a ritka szavak teljes BDB-jelentéspontja magyarul, a Károli versszámával és szavával, a héber és a Károli szöveggel — Jónás kb. 27 A5 oldal, PDF/EPUB és nyomtatás.* Ilyen magyarul nincs (1.4); a T3, T4, T7 itt mind számít. Kockázat: gépi fordítás (DT116, #895 7. döntés).
2. **Angol „BDB Reader's Lexicon” könyvenként, verssorrendben (< 50).** *Aki BDB-vel olvas héberül: az Armstrong–Busby–Carr (nem kapható) helyén, glossza helyett a BDB teljes jelentéspontja a versre — Jónás kb. 20 A5 oldal szöveg nélkül, a Zsoltárok 361; PDF és POD.* Megkülönböztet (1.3), de az angol piacon a Logos/Accordance funkcióként tudja (1.1).
3. **Magyar teljes BDB betűnkénti kötetekben (EPUB/PDF).** *Akinek a teljes héber–magyar szótár kell: hat kb. 600 oldalas kötet, a magyar fordítással.* A #895 terméke; a többlet maga a fordítás.
4. **Könyvszelet ábécérendben (2): ritka szavak teljes szócikkel + szójegyzék.** *Kézikönyvként egy könyv mellé (Jónás 44–81 A5 oldal).* Kevesebb munka, mint az 1–2., de a verssorrend olvasóbarátabb; az 1–2. mellékleteként is kijöhet.
5. **Finomítás később: minden előfordulás jelentésponthoz** (3.2), a gyakori szavak verssorrendes kiadásához; kb. 110–150 USD (Sonnet 5.5, Batch, ×1,7) + kb. 5 munkanap.

---

## 3. (B) A vers–jelentéspont tábla: mi a 17%, és mennyibe kerül a teljes lefedés

### 3.1 A 17% tagolatlan: a BDB maga nem tagol — nincs mit javítani

Mérés a `bdb_vers_jelentes.tsv` 162 053 során (686 kiszűrt, nem bibliai sor nélkül 161 367):

| `utvonal` | Sor | Arány (mind) |
|---|---|---|
| jelentéspont | 124 761 | 77,0% |
| `tagolatlan` | **27 232** | **16,8%** (ez a #895 „17%”-a) |
| `fej` (a szócikk fejében álló hivatkozás) | 10 060 | 6,2% |

- **A 26 970 élő `tagolatlan` sor mind (100%) olyan Strongé, amelynek a BDB-ben nincs jelentéspontja**: a `bdb_szakaszok.tsv` 8 090 Strongja közül **4 977** csak címet és fejet hordoz (a sorok 4 900 Strongon oszlanak meg). Tagolt Strong tagolatlan szakaszára 0 sor esik. Itt a szócikk egyetlen jelentést ad (jellemzően tulajdonnév, ritka szó; pl. H0003 *ʾēb* „friss zöld, hajtás”), tehát **a hozzárendelés nem hiányos, hanem triviálisan teljes**: a vers az egész (rövid) szócikkhez tartozik. Javítani nincs mit; a kiadványban ezeknél a teljes szócikk áll.
- **A `fej` 9 886 élő sora a javítható rész**: 9 425 közülük két- vagy többpontos Strong fejében áll (1 354 Strong; pl. az alaklista „absolute אָב Gen 44:19”). Ezek a BDB-ben alaktani, nem jelentéstani hivatkozások; a vers jelentéspontja a szövegből nem olvasható ki, csak a 3.2 módszerével adható meg.

### 3.2 Minden előfordulás jelentésponthoz (nem csak a BDB által hivatkozottak)

**Lefedettség ma.** A TAHOT-ban 289 755 (Strong, vers) pár esik BDB-szócikkes Strongra (352 218 token). Ebből **121 532 (41,9%)** szerepel a BDB hivatkozásai közt (MT- vagy Károli-versszámmal; az MT-számmal egyedül 39,6% — a TAHOT versszámozása helyenként a Károliéval egyezik, ezt a mintában is láttam, 3.3). A fedetlen 168 223 pár:

| Fedetlen pár | Pár | Mit kell tenni |
|---|---|---|
| tagolatlan Strong (a BDB nem tagol) | 12 765 | semmit: triviális, gépi |
| egyetlen jelentéspontú Strong | 866 | semmit: triviális, gépi |
| Strong a szakasztábla nélkül | 207 | a 9 JSON-kulcs nélküli Strong (SEMA 2.30): explicit hiány |
| **két- vagy többpontos Strong** | **154 385** | **valódi döntés: melyik pont** (1 272 Strong) |

A 154 385 erősen koncentrált: a 20 leggyakoribb Strong adja a 85 282-t, a 100 leggyakoribb a 129 106-ot. Közte 5 nyelvtani előtag (H9003 *bᵉ*, H9005 *wᵉ*, H9009 *hā* stb.) 34 061 párral, és a H0853 (*ʾēt*, tárgyjelölő) 6 600-zal: ezek jelentéspontja olvasónak kevés értéket ad [értelmezés], kihagyhatók; nélkülük **kb. 113 700 pár** a valódi feladat.

**Módszer (javaslat).**
1. A triviális rész (13 631 pár) gépi kitöltése, költség nélkül.
2. **Ingyenes, determinisztikus próbát lemértem, és nem elég jó:** a görög (Macula LXX) megfelelő szerinti szavazás (ugyanaz a Strong, ugyanaz a görög lemma → ugyanaz a pont) kihagyásos méréssel a BDB-hivatkozott, többpontos, `biztos` sorokon (106 497 sor): a sorok 45,3%-ában dönt, és ott **44,8% pontos**; az alapvonal (a Strong leggyakoribb pontja) 38,2%. Ez kiadványba nem elég; legfeljebb a modell bemenetének egyik jele.
3. **Modell-osztályozás Strongonként csoportosítva:** egy kérés = egy Strong jelentéspont-listája (a `bdb_szakaszok.tsv` pontjai, a hivatkozott igehelyek nélkül, gyorsítótárazva) + legfeljebb 40 vers (héber vers a TAHOT angol tükörfordításával, a célszó jelölve); kimenet: versenként egy útvonal vagy „nem dönthető”. A meglévő 109 524 `biztos` BDB-hivatkozás **ingyen aranymintaként** szolgál: a modell ezekre is fut (a válasz elrejtve), és ebből mérhető a pontosság Strongonként; ahol egy Strong 85% alatt marad, ott a hozzárendelés nem kerül a kiadványba (`ketes` jelölés, mint a 2.29-ben).
4. Független, vak emberi minta (200 sor, a seed-103 mintájára) a végleges számhoz.

### 3.3 Pontosság egy kis, ingyenes mintán (saját kontextus, jelölve)

*Proveniencia: scope=B-minta, 20 sor | forras=`adat/bdb_vers_jelentes.tsv` (`biztos`, 2–6 pontos Strong, H9xxx nélkül; 5 329 jelöltből `random.seed(20261130)`), `adat/bdb_szakaszok.tsv` (a pontok szövege, a hivatkozásokat kitörölve, 110 karakterre vágva), `konkordancia/TAHOT_kivonat.tsv` (a vers angol tükörfordítása, a célszó jelölve) | ts=2026-11-30 | modell=claude-opus-5-5, saját kontextusban, nem API; a tippeket a kulcs megnyitása előtt rögzítettem.*

- **Eredmény: 18 / 20 egyezik a BDB pontjával (90%; Wilson 95%: 69,9–97,2%).**
- A 2 eltérés: (1) H3426 *yēš*, Neh 5:2 — a BDB a „különleges fordulatok” (2.c) alá veszi, én a „van, létezik” (2.b) alá: két szomszédos pont, a forrás felosztása finomabb a szövegnél; (2) H0511 *Elkána*, 1Krón 6:12 — **versszámozási hiba**: a TAHOT ugyanezen a számon más verset ad (angol számozás: Cádók-ág), a célszó nincs benne, így vakon a „több lévita” pontot választottam. Ugyanez a hiba a H1908 (1Móz 36:39) sornál is előjött, ott a tipp a pontlistából mégis eltalálta. Tanulság: **a vers szövegét a Károli-kulcson (`karoli_vers`) kell venni, nem az MT-számon**; ez a módszer 3. lépésének feltétele.
- **Korlát:** a minta a BDB által hivatkozott, tehát tipikus helyekből áll; a nem hivatkozott helyek nehezebbek (a BDB a tiszta példát idézi). A Sonnet a valódi futtatásban gyengébb lehet nálam. A 20-as mintából csak annyi következik, hogy a feladat modellel megoldható, és a 85–90% körüli pontosság reális kiinduló feltevés; a valódi számot a 3.2/3. aranymintás mérés adja.

### 3.4 Költség [becslés, ×1,7]

Feltevések: 154 385 pár (felső határ, az előtagokkal), versenként kb. 150 bemeneti token (héber + angol tükörfordítás), kb. 70 kimeneti token (válasz + adaptív gondolkodás alacsony erőfeszítéssel); kérésenként 40 vers, kb. 3 900 kérés, kérésenként átlagosan 3 000 tokenes pontlista (a nagy szócikkeknél 8–10 ezer). Összesen kb. **35 M bemeneti és 11 M kimeneti token**. Ehhez jön a 3.2/3. aranymintás kalibráció (kb. 10 000 hivatkozott sor, a fő futás kb. +6%-a; a táblában nincs benne).

| Modell (Batch API, −50%) | Nyers becslés | ×1,7 | Az előtagok és a H0853 nélkül (×0,74) |
|---|---|---|---|
| Haiku 5.5 (0,05 / 0,25 USD/M) | kb. 4,5 USD | **kb. 8 USD** | kb. 6 USD |
| **Sonnet 5.5** (1 / 5 USD/M) | kb. 90 USD | **kb. 150 USD** | **kb. 110 USD** |
| Opus 5.5 (2 / 10 USD/M) | kb. 180 USD | **kb. 300 USD** | kb. 225 USD |

Batch nélkül a duplája. Javaslat [értelmezés]: Sonnet 5.5 (a repó fordítási láncának modellje), előbb egy 1 Strongos próbakör (kb. 1–2 USD) a 3. lépés aranymintáján; ha a pontosság ≥ 90%, a többi. Haiku a mérés nélkül nem javasolható: a jelentéspont-megkülönböztetés finom (3.3, 1. eltérés). Munka a láncra: kb. 3 nap ×1,7 ≈ 5 munkanap (kérés-összeállítás, batch, kapu, aranymintás mérés, `ketes`-jelölés).

**Kell-e a kiadványhoz? Nem előfeltétel, hanem finomítás.** A ritka szavakra épülő szeletnél (2.3) a mai adat a vers-szavak 94–97%-ához már pontos jelentéspontot ad; a teljes lefedés a gyakori szavaknál számít (minden szóra: Jónás 50,8%, Zsoltárok 63,0% pontos ma), vagyis egy „minden szó” verssorrendes kiadásnál, vagy ha a közelítő bejegyzéseket is pontosra akarjuk cserélni.

---

## 4. (C) Mire vonatkozott az oldalszám

**A felmérés oldalszáma nem mért oldal, hanem karakterszám osztva egy feltételezett oldalkapacitással**, nyomtatott vagy PDF-oldalra értve: a teljes magyar BDB 6 490 419 karaktere 1 800 karakter/oldallal (A5 könyvoldal, kb. 30 sor × 60 karakter, 10–11 pontos betű, egy hasáb) **kb. 3 600 oldal**, 3 200 karakter/oldallal (A4, sűrű szedés) **kb. 2 030 oldal**; a könyvszeletek (#895 6.2, pl. Jónás 82 A5 / 46 A4 oldal) ugyanígy, az angol szöveg karakterszámával. Szedés, betűtípus, héber sorok és címsorok nélkül számolt, ezért ±20–30%-os [becslés]; a szótári kétoszlopos, apró szedés (a nyomtatott BDB-k szedése) ennél jóval kevesebb oldal. **Más formátumban:** (1) **EPUB-ban nincs rögzített oldal** — a szöveg az olvasó eszközéhez és betűméretéhez tördelődik, a „hossz” a fájlméret (a #895 szerint a teljes magyar BDB kb. 2–3 MB) és a tartalomjegyzék tagolása (szócikk, Strong-tartomány); az áruházak egy becsült „nyomtatott hosszt” mutatnak, de az csak jelzés. (2) **Webes szeletben** sincs oldal: egy szócikk vagy egy könyvszelet egy-egy lap, a mérete képernyőnyi görgetés; ott a szócikkszám és a jelentéspont-szám az értelmes méret (Jónás: 246 BDB-szócikkes Strong). (3) **Nyomtatásban (print-on-demand)** az oldal a vágott mérettől (pl. 15,24 × 22,86 cm, „6 × 9 hüvelyk”), a betűtől és a hasábszámtól függ, és **a nyomdai ár oldalszám-arányos** (az 1. pont díjtáblája szerint); a POD-szolgáltatók oldalszám-plafonja miatt a teljes szótár csak több kötetben nyomtatható, egy könyvszelet (50–120 oldal) viszont egy vékony kötet. A tényleges oldalszámot csak egy próbaszedés adja; ezt a kiadvány-előkészítés első lépéseként egy szeleten (pl. Jónás) érdemes lemérni.

**A bibliaszöveg nem volt benne** (a szerkesztő kérdése: „a nyomtatás úgy számoltad hogy maga a biblia szöveget is tartalmazná?”): a #895 oldalszámai csak a szótári szöveget számolják. A szöveggel együtt (2.3): Jónás héber + Károli +12 658 karakter (+7 A5 / +4 A4 oldal), Zsoltárok +401 114 karakter (+223 / +125); angolul héber + KJV: Jónás +13 271, Zsoltárok +423 742 karakter.

---

## A szerkesztő döntései

1. **Melyik kiadvány legyen az első?** A rangsor (2.4) első helyén a magyar, verssorrendes olvasószótár áll (Jónás kb. 27 A5 oldal héber és Károli szöveggel), a másodikon ugyanez angolul (kb. 20 oldal szöveg nélkül); melyikkel induljunk, vagy a teljes magyar BDB betűnkénti köteteivel (#895)?
2. **Milyen ritka-szó küszöböt használjunk?** A reader's lexiconok 50-et, 70-et vagy 100-at használnak (2.1); Jónásnál az 50-es küszöb 130 vers-szót, a 100-as 165-öt ad (2.3), a pontosság mindkettőnél 96% körüli — melyiket választod?
3. **Kerüljön-e a kötetbe a bibliaszöveg?** Jónásnál ez csak +7 A5 oldal, a Zsoltároknál +223 (2.3); az angol kiadásban a KJV az Egyesült Királyságban nyomtatva engedélyköteles, ezért ott a szöveg nélküli vagy KJV nélküli változat a biztonságos — kéred-e a szöveget, és melyik nyelven?
4. **Megismételjük-e a bejegyzést, ha a szó újra előfordul?** A számítás csak az első előfordulásnál ad bejegyzést (2.3); a BHS Reader's Edition minden lapon újra glosszál; az ismétlés a kötetet növeli, de lapozás nélkül olvasható — melyiket szeretnéd?
5. **Kérjük-e a „minden előfordulás jelentésponthoz” finomítást?** Kb. 110–150 USD fizetős API-keret (Sonnet 5.5, Batch, ×1,7) és kb. 5 munkanap, előtte egy 1–2 USD-s próbakör a pontosság mérésére (3.2–3.4); a ritka szavas kiadványhoz nem kell, a „minden szó” változathoz igen. Ez pénzkérdés, a te döntésed.
6. **Megnézzük-e a magyar versenytársat?** Egeresi László Sándor *Bibliai héber–magyar szótára* (2022) a legközelebbi magyar mű, de bolti lapját és árát nem találtuk (1.4); szeretnéd, hogy könyvtári vagy kiadói adatból (külső megkeresés nélkül) tovább kutassam, mit ad?
7. **Elfogadod-e a közelítő bejegyzést jelölve?** Ahol a mai adat nem adja meg a versre a jelentéspontot, ott a szócikk első jelentése áll „közelítő” jelöléssel (Jónás < 50: 5 vers-szó, Zsoltárok < 50: 134); vagy az ilyen szónál inkább a teljes szócikk álljon?
