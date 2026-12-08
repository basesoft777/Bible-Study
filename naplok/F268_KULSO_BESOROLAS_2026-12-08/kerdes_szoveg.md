Te egy tapasztalt információs-architektúra- és bibliatudományi digitális kiadás-tervező vagy. Független, őszinte szakvéleményt kérünk, magyarul. Ne udvariaskodj, ne tölts ki hiányt feltevéssel; ahol nem tudsz ítélni, írd „kérdéses”-nek.

## A helyzet
Egy magyar nyelvű bibliaolvasó felület (Károli-szöveg, rá épített apparátus) kártyákból áll: egy kártya egy adat- vagy tartalomblokk, amelyet az olvasó látni kaphat (egy szó panelján, egy vers nézetén, a keresőben stb.). Összesen 134 kártyánk van. Nem mindegyik kell az olvasónak: van, ami munkaadat, van, ami a motívum-lexikonlapé, van, ami máshol ingyen és jobban megvan. A kártyák besorolását az olvasói utakra mi már elvégeztük; most Te végzed el vakon, a mi ítéletünk ismerete nélkül, hogy összevethessük.
Megjegyzés: a görög Strong-szótári glossza ma 100%-ban magyar (nem 4,9%); ha egy leírás ennek ellentmondana, ez az irányadó.

## A hat olvasói út és kérdéseik (a terv 2.1-2.7 szakasza; a „Válaszoló kártya” és a „Megjegyzés” oszlopot kihagytuk)
Az 1.1, 1.2 stb. a kérdés azonosítója; az utak a TSV-ben „1.5” alakban hivatkozzanak a kérdésekre.

### 2.1 Hogyan olvasd

- **Az utak sorrendje** (az integrátor döntése, 2026-12-06, a pluszunk felmérése szerint; a szerkesztő: „igen újra vezessük át”): ige, szó, vers szavanként, motívum, keresés, telefon.
- **Változat:** a terv a magyar változatra szól (a mérce: „magyarul ad választ”); az angol változat (biblialex.org/en) olvasójának útjai külön terv, később (N285). Az angol szótárak (BDB, Thayer, SDBH, LSJ) tartalomként a magyar változatban is megmaradnak a szó-lapon, „angol eredeti” jelöléssel (DT991); csak az angol felület útjai későbbiek.
- **A mérce** (a brief 3. szakasza): egy kártya akkor kell, ha egy út kérdésére válaszol; magyarul ad választ, vagy „angol eredeti” jelölést kap (DT991); megmondható, hány koppintásra van a Károli-szövegtől. Rangsor: ★ = magyarul csak mi adjuk; a többit az olvasó máshol is megkapja.
- **Mélység:** rövid / tanulmányi / teljes (a tervezőtábla javasolt fokozatai; a szerkesztő még nem erősítette meg, `F268_dontesi_lista.md` 1.4).
- **Réteg:**
  - `A0` — alapnézet: a fejezetlap Károli-szövege
  - `R1` — szókártya: szóra koppintás
  - `R2` — vers nézet: versszámra koppintás; egész részre bekapcsolva a kibontott rész
  - `R3` — szó-lap, teljes mélység: a szókártyáról tovább
  - `K` — keresőlap
  - `L` — lexikonlap (átlépés; nem az olvasó része)
- **Alapállás:** be/ki az adott rétegen. Az alapnézet egyszerű, az apparátus rétegenként kapcsolható, az előfizetésen belül (DT1092): az `A0` rétegen alapból csak a Károli-szöveg, a navigáció és a saját kereszthivatkozás jele áll (DT1094 pontosítja).
- **Koppintás:** a Károli-szövegtől számolva (0 = az alapnézeten látszik).
- A jogosultság és a kiszolgálás módja (statikus, kliens, szerver) itt nem szerepel: a 7. lépésé (DT1088).

### 2.2 1. út — Igét olvas

*A Károli-szöveget olvassa fejezetenként; minden más egy koppintásra.*

| # | Az olvasó kérdése | Mélység | Réteg | Koppintás |
|---|---|---|---|---|
| 1.1 | Mit mond a szöveg? | rövid | A0 | 0 |
| 1.2 | Hol vagyok, hogyan lépek a következő fejezetre? | — | A0 | 0 |
| 1.3 | Mi van ebben a fejezetben? (fejezetkalauz, DT1090) | rövid | A0 | 1 |
| 1.4 | Mit jelent ez a régies szó mai nyelven? | rövid | A0 | 1 |
| 1.5 | Hova utal ez a vers máshol a Bibliában? (Kereszthivatkozás panel, saját rész) | rövid | R2 | 0–1 |
| 1.6 | Ki ez a személy, hol ez a hely? | rövid | R1 | 1 |
| 1.7 | Hogyan idézem pontosan? | — | A0 | 1 |
| 1.8 | Mit mondanak a hagyományos kereszthivatkozás-gyűjtemények? (Kereszthivatkozás panel, külső rész) | rövid | R2 | 1 |
| 1.9 | Hogyan szól ez a vers a King James-fordításban, és melyik angol szó melyik eredeti szónak felel meg? | rövid | A0 | 1 |

### 2.3 2. út — Egy szóra kíváncsi

*Egy Károli-szóra koppint, és tudni akarja, mi áll mögötte.*

| # | Az olvasó kérdése | Mélység | Réteg | Koppintás |
|---|---|---|---|---|
| 2.1 | Milyen héber vagy görög szó áll a Károli szava mögött? | rövid | R1 | 1 |
| 2.2 | Mit jelent itt, ebben a versben? | rövid | R1 | 1 |
| 2.3 | Mit jelent röviden, magyarul? | rövid | R1 | 1 |
| 2.4 | Hogyan ejtem ki? | rövid | R1 | 1 |
| 2.5 | Milyen alakban áll itt? | rövid | R1 | 1 |
| 2.6 | Hogyan fordítja a Károli máshol ezt a szót? | tanulmányi | R1 | 1 |
| 2.7 | Hányszor és hol fordul elő? | tanulmányi | R1 | 1–2 |
| 2.8 | Mi a görög megfelelője a Septuagintában, ill. a héber háttere? | tanulmányi | R1 | 1 |
| 2.9 | Mit mond róla a teljes szótár, és melyik pontja érvényes ebben a versben? | teljes | R3 | 2 | 2.10 | Hol idézi a szótár ezt a szót, és mi áll ott a Károliban? | teljes | R3 | 2 | 2.11 | Mit mond az eredeti angol szócikk? | teljes | R3 | 2–3 | 2.12 | Melyik jelentésmezőbe tartozik, mik a rokon szavai? | teljes | R3 | 2–3 | 2.13 | Mit jelentett a Biblián kívüli görögben? | teljes | R3 | 3 | 2.14 | Milyen rokon szava van az arabban, a szírben, az etiópban? | teljes | R3 | 2 | 2.15 | Hogyan áll a szó az összes helyén, egymás alatt, a Károli-párral és az LXX-szel? | teljes | R3 | 2 | 2.16 | Ugyanezt a magyar szót más eredeti szóra is használja-e a Károli? (hamis párhuzam) | tanulmányi | R1 | 1 |

### 2.4 3. út — Egy verset szavanként tanulmányoz (vers nézet; kibontott rész)

*Egy verset nyit ki az apparátusával; ugyanez a réteg egész részre bekapcsolva a kibontott rész (DT1091). Három kapcsoló: jelentéspont, Károli-pár, LXX.*

| # | Az olvasó kérdése | Mélység | Réteg | Koppintás |
|---|---|---|---|---|
| 3.1 | Milyen szavak állnak a versben az eredetiben, sorrendben? | tanulmányi | R2 | 1 |
| 3.2 | Melyik Károli-szó melyik eredeti szónak felel meg? (Károli-pár kapcsoló) | tanulmányi | R2 | 1 |
| 3.3 | Mit jelent itt, ebben a versben ez a szó? (jelentéspont kapcsoló) | tanulmányi | R2 | 1 |
| 3.4 | Milyen nyelvtani alakban áll, és mit tesz itt a névelő, a kötőszó, a tárgyjelölő? | tanulmányi | R2 | 1 |
| 3.5 | Mit tett a görög fordító? (LXX kapcsoló) | tanulmányi | R2 | 1 |
| 3.6 | Ugyanazt a görög szöveget fordította-e a Károli, mint a mai kritikai szöveg? | tanulmányi | R2 | 1 |
| 3.7 | Más-e itt a versszám, mint a héberben, az angolban vagy a görögben? | rövid | R2 | 1 |
| 3.8 | Hogyan látszik mindez egy egész részen? | tanulmányi | R2 | 1 |

### 2.5 4. út — Egy motívumot követ végig (kis rész)

*A versnél jelzést lát, átlép a motívumra; a motívumcikk megjelenítése nem része az olvasónak (DT1074).*

| # | Az olvasó kérdése | Mélység | Réteg | Koppintás |
|---|---|---|---|---|
| 4.1 | Tartozik-e ez a vers egy motívumhoz? | rövid | R2 | 0–1 |
| 4.2 | Mi ez a motívum röviden? | rövid | R2 | 1 |
| 4.3 | Mely más helyek tartoznak ugyanehhez a motívumhoz, és miért? | rövid | R2 | 1 |
| 4.4 | Van-e tanulmány erről a versről? | rövid | R2 | 1 |
| 4.5 | Hol olvashatom végig? | — | L | 2 |

### 2.6 5. út — Keres

*Igehelyet, magyar szót, kifejezést vagy eredeti szót keres.*

| # | Az olvasó kérdése | Mélység | Réteg | Koppintás |
|---|---|---|---|---|
| 5.1 | Hol van ez az igehely? | — | A0 | 1 |
| 5.2 | Hol szerepel ez a magyar szó vagy kifejezés? | rövid | K | 1 |
| 5.3 | Melyik héber vagy görög szót fordítja a Károli ezzel a magyar szóval? | rövid | K | 1 |
| 5.4 | Hol áll ez a héber vagy görög szó? | rövid | K | 1 |
| 5.5 | Melyik motívum szól erről? | rövid | K | 1 |
| 5.6 | Melyik versben áll együtt ez a két héber vagy görög szó? | tanulmányi | K | 1–2 |

### 2.7 6. út — Telefonon, offline olvas

*Kis kijelzőn, gyakran net nélkül olvas.*

| # | Az olvasó kérdése | Mélység | Réteg | Koppintás |
|---|---|---|---|---|
| 6.1 | Olvashatom-e net nélkül? | rövid | A0 | 0 |
| 6.2 | Mit érek el net nélkül egy szóról? | rövid | R1 | 1 |
| 6.3 | Olvasható-e kis kijelzőn? | — | A0 | 0 |



## A 134 kártya (azonosító | típus | mit kap az olvasó)
Típusok: blokk (kész tartalomblokk), lexikon-szakasz (a motívum lexikonlapjának egy szakasza), be nem kötött tábla (adat, amely még nincs blokkba kötve), bibliaválasztó (a fejezetlap szövegváltozata).

azonosító | típus | mit kap az olvasó
`biblia.kjv` | bibliaválasztó | bibliaválasztó: KJV
`biblia.lxx` | bibliaválasztó | bibliaválasztó: Septuaginta
`biblia.modern` | bibliaválasztó | a Károli modernizált helyesírással
`biblia.tagnt` | bibliaválasztó | bibliaválasztó: görög Újszövetség
`biblia.tahot` | bibliaválasztó | bibliaválasztó: héber Ószövetség
`kereses.frazis` | blokk | keresés magyar kifejezésre
`kereses.heber` | blokk | keresés héber kifejezésre: a versek a Károli szavával
`kereses.strong` | blokk | keresés Strong-számra: a versek a Károli szavával
`kereses.szo` | blokk | keresés magyar szóra, szótári alakkal (ragozott alakok együtt)
`lex.1` | lexikon-szakasz | a motívum lexikonlapjának `1` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.10` | lexikon-szakasz | a motívum lexikonlapjának `10` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.11` | lexikon-szakasz | a motívum lexikonlapjának `11` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.12` | lexikon-szakasz | a motívum lexikonlapjának `12` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.1_1` | lexikon-szakasz | a motívum lexikonlapjának `1_1` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.1_2` | lexikon-szakasz | a motívum lexikonlapjának `1_2` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.1_3` | lexikon-szakasz | a motívum lexikonlapjának `1_3` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.1_4` | lexikon-szakasz | a motívum lexikonlapjának `1_4` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.1_5` | lexikon-szakasz | a motívum lexikonlapjának `1_5` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.2` | lexikon-szakasz | a motívum lexikonlapjának `2` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.2_1` | lexikon-szakasz | a motívum lexikonlapjának `2_1` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.3` | lexikon-szakasz | a motívum lexikonlapjának `3` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4` | lexikon-szakasz | a motívum lexikonlapjának `4` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_1` | lexikon-szakasz | a motívum lexikonlapjának `4_1` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_10` | lexikon-szakasz | a lexikonlap 4_10 alszakasza: a szó magyaros kiejtésének adata
`lex.4_11` | lexikon-szakasz | a motívum lexikonlapjának `4_11` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_12` | lexikon-szakasz | a motívum lexikonlapjának `4_12` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_13` | lexikon-szakasz | a motívum lexikonlapjának `4_13` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_14` | lexikon-szakasz | a motívum lexikonlapjának `4_14` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_2` | lexikon-szakasz | a motívum lexikonlapjának `4_2` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_3` | lexikon-szakasz | a motívum lexikonlapjának `4_3` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_4` | lexikon-szakasz | a motívum lexikonlapjának `4_4` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_5` | lexikon-szakasz | a motívum lexikonlapjának `4_5` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_6` | lexikon-szakasz | a motívum lexikonlapjának `4_6` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_7` | lexikon-szakasz | a motívum lexikonlapjának `4_7` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_8` | lexikon-szakasz | a motívum lexikonlapjának `4_8` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.4_9` | lexikon-szakasz | a motívum lexikonlapjának `4_9` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.5` | lexikon-szakasz | a motívum lexikonlapjának `5` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.6` | lexikon-szakasz | a motívum lexikonlapjának `6` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.6_minosites` | lexikon-szakasz | a motívum lexikonlapjának `6_minosites` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.7` | lexikon-szakasz | a motívum lexikonlapjának `7` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.7_alatamasztas` | lexikon-szakasz | a motívum lexikonlapjának `7_alatamasztas` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.8` | lexikon-szakasz | a motívum lexikonlapjának `8` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.9` | lexikon-szakasz | a motívum lexikonlapjának `9` szakasza (a számozás a lap szakaszszáma; az „_” alszakaszt jelöl)
`lex.egyszeru_kolofon` | lexikon-szakasz | a lexikonlap egyszerű kolofonja (a lap készítésének adatai)
`lex.jelmagyarazat` | lexikon-szakasz | a lexikonlap jelmagyarázata és rövidítései
`lex.kivonat` | lexikon-szakasz | a motívum kivonata: a neve és az első mondata, a lexikonlapról
`lex.kolofon` | lexikon-szakasz | a lexikonlap kolofonja
`lex.miert_fontos` | lexikon-szakasz | a lexikonlap „Miért fontos ez a lelet” szakasza
`lex.tartalom` | lexikon-szakasz | a lexikonlap tartalomjegyzéke
`szo.bdb_angol` | blokk | a BDB angol nyers szövege
`szo.bdb_apparatus` | blokk | a teljes BDB-szócikk magyarul, a versben érvényes pont kiemelve
`szo.ebben` | blokk | a szó ebben a versben: alak, Károli-szó, glossza
`szo.elofordulas` | blokk | hányszor és hány könyvben fordul elő
`szo.elofordulas@g` | blokk | hányszor és hány könyvben fordul elő
`szo.heber_hatter` | blokk | melyik héber szót fordítja a görög szó a Septuagintában
`szo.karoli_alakok` | blokk | milyen Károli-szavakkal fordítja, hányszor, mennyire pontosan
`szo.karoli_alakok@g` | blokk | milyen Károli-szavakkal fordítja, mennyire pontosan
`szo.kiejtes` | blokk | a szó magyaros kiejtése
`szo.lsj` | blokk | az LSJ klasszikus görög szótár
`szo.lxx_bridge` | blokk | a héber szó görög megfelelői a Septuagintában
`szo.magyar_gorog` | blokk | a teljes Thayer-szócikk magyarul, a versben érvényes pont kiemelve
`szo.mcged` | blokk | Mounce rövid szótára
`szo.nyelvtani` | blokk | a szó-panel szűrője: a nyelvtani szavak (névelő, tárgyjelölő, kötőszó) elkülönítése; 126 Strong
`szo.oshl` | blokk | TWOT- és BDB-azonosító
`szo.oshl_csalad` | blokk | rokon szavak (gyökcsalád) magyar glosszával
`szo.rokon_nyelvek` | blokk | a héber szó arab, szír és etióp rokona a BDB szerint
`szo.sdbh` | blokk | szemantikai domén (SDBH)
`szo.sdgnt` | blokk | szemantikai domén (SDGNT)
`szo.sece_g` | blokk | a Strong rövid angol szócikke (görög)
`szo.sece_h` | blokk | a Strong rövid angol szócikke (héber)
`szo.szotar` | blokk | a Strong-szótár szava magyar glosszával
`szo.szotar@g` | blokk | a Strong-szótár görög szava magyar glosszával
`szo.tbesg` | blokk | a STEPBible rövid görög szótára
`szo.tbesh` | blokk | a STEPBible bővített Strong-szócikke
`szo.thayer` | blokk | a Thayer angol szövege
`szo.tw_g` | blokk | translationWords fogalom-szócikk (angol fordítói segédlet)
`szo.tw_h` | blokk | translationWords fogalom-szócikk (angol fordítói segédlet)
`szo.ubs_dbh` | blokk | az UBS héber szótár teljes szócikke
`szo.ubs_dntg` | blokk | az UBS görög szótár szócikke
`szo.usz` | blokk | az ÚSZ-előfordulások versekkel
`szoveg.karoli` | blokk | a fejezet szövegoszlopa: Károli
`szoveg.par` | blokk | a szövegoszlopban a párosított szó koppintásra a szó-panelt nyitja
`t.bdb_aranyminta` | be nem kötött tábla | a BDB-fordítás minőségmintája
`t.bdb_forras_javitas` | be nem kötött tábla | a BDB-forrás javított helyei
`t.bdb_igehely_javitas` | be nem kötött tábla | a BDB igehely-javításai
`t.bdb_jp_sefaria` | be nem kötött tábla | a BDB-hivatkozás Sefaria-azonosítója
`t.bdb_karoli` | be nem kötött tábla | a BDB idézett alakja és a Károli szava
`t.frazis_pozicio` | be nem kötött tábla | a pár szóhelyei a kiemeléshez
`t.igehely_tartomany` | be nem kötött tábla | igehely-tartományok feloldása
`t.jeloltek` | be nem kötött tábla | a vizsgált és kizárt helyek döntésnaplója
`t.karoli_strong_kivonat` | be nem kötött tábla | a párosítás mintakivonata
`t.karoli_variancia` | be nem kötött tábla | hányféle Károli-szóval fordítja a szót könyvenként
`t.kiejtes_heber_kivetelek` | be nem kötött tábla | a magyaros kiejtés kivétele
`t.lexikon_hivatkozasok` | be nem kötött tábla | a lexikon szótári hivatkozásai
`t.motivum_kapcsolatok` | be nem kötött tábla | motívumközi kapcsolatok
`t.strong_parok` | be nem kötött tábla | mely szavak állnak gyakran együtt egy versben
`t.tematikus_sajat_szo` | be nem kötött tábla | a tematikus hely saját szava
`t.thayer_aranyminta` | be nem kötött tábla | a Thayer minőségmintája
`t.visszhang_megfelelok` | be nem kötött tábla | a kulcsszó az ókori fordításokban, magyar magyarázattal
`t.visszhang_tanuk` | be nem kötött tábla | ókori értelmezők a vershez
`vers.atyak` | blokk | mely egyházatyák magyarázzák a verset (szerző, mű, év, hivatkozás)
`vers.bsb` | blokk | angol szó szavanként (BSB); ÓSZ 21 422 vers; CC0
`vers.eredeti` | blokk | az eredeti szó, kiejtés, rövid jelentés
`vers.glossa` | blokk | a középkori Glossa Ordinaria jegyzete a vershez
`vers.gorog_morf` | blokk | a görög szó igealakja és szófaja magyarul feloldva
`vers.heber_csempe` | blokk | a héber szöveg szavanként, átírással
`vers.jelentespont` | blokk | a szó jelentése ebben a versben, a forrás jelölésével (a szótár idézi / egy jelentése van / közelítő)
`vers.kapcsolat` | blokk | igehely-kapcsolatok a motívumon belül
`vers.karoli` | blokk | a Károli-fordítás verse
`vers.kh` | blokk | a Károli saját kereszthivatkozásai, a MEK-kiadással megerősítve
`vers.kjv` | blokk | angol szó szavanként (KJV + Strong)
`vers.lxx_csempe` | blokk | a Septuaginta görög szövege
`vers.lxx_dontes` | blokk | hogyan fordította a Septuaginta a kulcsszót, és miért érdekes
`vers.lxx_par` | blokk | a héber és a görög szó együttes előfordulása a versben (statisztika, csak a motívumok 26 héber szavára)
`vers.lxx_szavak` | blokk | a Septuaginta szavai elemzéssel
`vers.lxx_tobblet` | blokk | a Septuaginta többlete és számozási eltérése
`vers.lxx_versszam` | blokk | a vers helye a Septuagintában
`vers.macula_gorog` | blokk | a héber szó görög (LXX) megfelelője szóhoz illesztve
`vers.macula_morf` | blokk | a héber igealak kódja és a szófaj
`vers.morf_hu` | blokk | a héber igealak magyarul feloldva
`vers.motivum` | blokk | a motívum, amelyhez a vers tartozik
`vers.nave` | blokk | témák a vershez (Nave): 156 214 sor; a témanevek angolok (magyar 0,5%)
`vers.nyelvtani` | blokk | a nyelvtani szavak szerepe (névelő, tárgyjelölő, kötőszó) a versben, a szótári pont helyett
`vers.par` | blokk | a Károli szava mellett az eredeti szó és Strong-száma
`vers.rabbinikus` | blokk | a vers rabbinikus helyei (Talmud, Midrás, Misna)
`vers.tanulmany` | blokk | a lexikon tanulmányai erről a versről
`vers.targum` | blokk | a vers arám fordítása (Onkelos, Jonatán)
`vers.tipnr` | blokk | a vers tulajdonnevei
`vers.tsk` | blokk | kereszthivatkozások (TSK, OpenBible-szavazattal)
`vers.ubs` | blokk | az UBS-szótár jelentése erre az előfordulásra
`vers.valtozat` | blokk | hol áll a Károli szava olyan görög olvasaton, amely a kritikai szövegben (NA28) nincs, és fordítva
`vers.verslancok` | blokk | egyházatyai versláncok: mely verseket idézi együtt egy szerző
`vers.versszamozas` | blokk | a vers száma a héber (MT) és az angol (KJV) Bibliában
`vers.vulgata` | blokk | a vers latinul (Vulgata Clementina)

## A kérés
1. Minden kártyára, mind a 134-re: kell-e az olvasónak (igen / nem / kérdéses); melyik út(ak) melyik kérdésére felel (pl. 2.1, 3.3); egy sor indok. „Kell” az, ha legalább egy kérdésre válaszol, és az olvasó nem kap rá jobb magyar vagy ingyenes forrást más kártyától. Ahol egy kártya csak adatként kell egy másik mögött, az is „igen”, az indokban jelezd.
2. Hiányzó út vagy útkérdés: melyik valódi olvasói kérdésre (vagy útra) nincs kártya? Legfeljebb 8, mindegyik egy mondat.
3. A 10 kártya, amitől a felület a leggazdagabb lenne (azonosítók, egy-egy mondat indokkal).
4. A válasz végére, egyetlen kódblokkba, géppel feldolgozható TSV, tabulátorral elválasztva, fejléccel, pontosan 134 sorral (a leírásbeli azonosítókkal, visszaidézőjel nélkül):
kartya<TAB>kell<TAB>utak<TAB>indok
Az „utak” a kérdés-azonosítók pontosvesszős listája (üres, ha nem kell), a „kell” értéke: igen / nem / kérdéses. Az indok egy sor, tabulátor nélkül.
A TSV-blokk legyen a válasz utolsó eleme; az 1-3. pont előtte, tömören (összesen legfeljebb kb. 700 szó a TSV-n kívül).
