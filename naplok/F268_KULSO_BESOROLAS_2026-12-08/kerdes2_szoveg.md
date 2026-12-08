Te egy tapasztalt információs-architektúra- és bibliatudományi digitális kiadás-tervező vagy. Független, őszinte szakvéleményt kérünk, magyarul. Ne udvariaskodj, ne tölts ki hiányt feltevéssel; ahol nem tudsz ítélni, írd „kérdéses”-nek.

## A helyzet
Egy magyar nyelvű bibliaolvasó felületet (Károli-szöveg, rá épített apparátus) tervezünk. Két külön termékrész van: az olvasó (a felület, ahol az olvasó a szöveget és az apparátust használja) és a lexikonlap (egy-egy motívum hosszú, kutatói cikke; ide az olvasó csak átlép). Már van egy lekérdezés-lista és egy interaktív mockup-elemlista; ezek besorolását mi elvégeztük, most Te végzed el vakon, a mi ítéletünk ismerete nélkül.
Az „utak” a hat olvasói út, kérdés-azonosítókkal (az 1.1, 1.2 stb.). A TSV-ben ezekre hivatkozz „1.5” alakban.

## A hat olvasói út és kérdéseik (a „Válaszoló kártya” és a „Megjegyzés” oszlopot kihagytuk)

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



## 1. A 29 olvasói lekérdezés (azonosító | megnevezés | mit ad)
Ezek keresési és megjelenítési kérdések, amelyeket az adatainkra feltehetünk.

P1 | Strong → összes vers | H6754 célem · 17 hely — 1Móz 1:26 „a mi képünkre", 5:3 „az ő ábrázatjára" ← Károli másképp (18)
P2 | magyar szó → Strong-lista | „kép" → H6754 (14) · H8544 (6) · H4541 (3) · G1504 (9)
P3 | Strong → Károli-szóalakok | H6754 „kép" 11 · „ábrázat" 3 · „bálvány" 2 · „árnyék" 1
P4 | két Strong egy versben | H8414 + H0922 → 1Móz 1:2 · Jer 4:23 · Ézs 34:11 (3 vers)
P5 | frázis magyarul és héberül | héber: 11 vers · Károli: 9 · csak héber: 1Kir 18:24, Jóel 2:32
P6 | gyök és származékok | H6754 ◀ gyök צלם · rokon H6757 (halál árnyéka)
P7 | vers → motívumok | 1Móz 1:26 ⭐ Isten képmása (ANTROP-001) Peshat, fő előfordulás · Uralom Remez
P8 | motívum → előfordulások könyvenként | 9 fő előfordulás / 23 igehely-sor · 1Mózes 4 · Zsoltárok 2 · Róma 1 …
P9 | vers → kapcsolatok indoklással | 1Móz 1:26 ↔ 9:6 lexikai + TSK · beépítve · „a vérontás tilalma ugyanaz a צֶלֶם"
P10 | könyv → itt nyíló motívumok | 2Mózes · 3 motívum nyílik itt (publikálási egység)
P11 | TSK + státusz (beépítve / elutasítva / nyitott) | 1Móz 1:26 · TSK 14 · beépítve 9 · elutasítva 3 · nyitott 2
P11b | OpenBible-rangsor | a kereszthivatkozások szavazat szerinti sorrendje (OpenBible)
P12 | csak lexikai kapcsolat (★ lelet-lap) | csak lexikai kapcsolat, amit a hagyomány (TSK) nem jelez: a projekt saját lelete egy külön lapon
P13 | szócikk magyarul, a motívum-tartomány kiemelve | BDB H6754: 1. képmás ◀ ebben a motívumban · 2. bálványkép · 3. árnyék ◆
P14 | LXX-híd | H6754 ──LXX──▶ εἰκών G1504 ──ÚSZ──▶ Róm 8:29 · Kol 1:15 · 2Kor 4:4
P15 | kiejtés | צֶלֶם célem · εἰκών eikón
P16 | szabadszavas keresés a tanulmányokban | „árnyék" → ANTROP-001 tematikus 4. szakasz · HAMART-001 napló
P17 | vers-lap: minden egy képernyőn | a vers lapja: minden egy képernyőn (szöveg, szavak, motívumok, kapcsolatok)
P18 | Károli-rejtett kapcsolat (⚠) | motívum-lapon blokk: „ábrázat" 1Móz 5:3 · „bálvány" 4Móz 33:52 · „árnyék" Zsolt 39:7 — ⚠ a magyar szövegben a párhuzam nem látszik
P19 | hamis magyar párhuzam (⚠) | vers-lapon a szó mellett: ⚠ „kép" Károlinál 3 más gyökre is (H8544, H4541, H6459) — nem ugyanaz a szó
P20 | Károli-változat eltérés (1908 ↔ modern, ↕) | 1908: „ábrázatjára" · modern: „hasonlatosságára" · H1823 ↕
P21 | motívum-metszet (↔) | ↔ ezen a versen 2 motívum találkozik: Isten képmása × Bűn gyűrűzése (1Móz 9:6)
P22 | PaRDeS négy mélység (négy sáv a vers-lapon) | vers-lapon négy sáv: Peshat ▌… (ANTROP) · Remez ▌… (HAMART) · Drash ▌— · Sod ▌— ; az üres sáv is információ
P24 | jelentésréteg-eltolódás (◆) | ◆ Zsolt 39:7 BDB 3. („árnyék") ≠ 1Móz 1:26 BDB 1.
P25 | elutasított hagyomány | Zsolt 8:5 TSK kapcsolja → elutasítva „dicsőség-motívum, nem צֶלֶם"
P26 | LXX-híd mint lelet (★) | Kol 1:15 TSK: nem ★ · 2Kor 4:4 TSK: nem ★ · Róm 8:29 TSK: igen
PD3 | szókártya vers-kontextussal, „Ebben a versben” | a szókártya az adott vers szövegkörnyezetében: „Ebben a versben” (alak, Károli-szó, jelentés)
PD4 | AI- vagy jelentésalapú keresés | AI- vagy jelentésalapú keresés
Pugras | igehely-ugrás | igehely beírása, ugrás a helyre

## 2. A 47 mockup-elem (azonosító | elem | eredet)
A mockupok egy interaktív kísérleti felület elemei. Az „eredet” megmondja, hogy saját adatból, más szoftver mintájából (az F-sor a lenti listára utal), vagy navigációból / kezelőből való-e.

FM1 | Morzsa, könyv- és fejezetválasztó | navigáció / kezelő
FM2 | Kánon-sáv (66 gomb) | navigáció / kezelő
FM3 | Gyorsugró: igehely | navigáció / kezelő
FM4 | Gyorsugró: Strong-szám → szó | saját adat
FM5 | Gyorsugró: szó (jelentés) | saját adat
FM6 | Gyorsugró: motívum-javaslat | saját adat
FM7 | Gyorsugró: „ebben a fejezetben” | navigáció / kezelő
FM8 | Gyorsugró: a teljes Károli szövege | saját adat
FM9 | ‹ › fejezetlépés, `[` `]` | navigáció / kezelő
FM10a | Nézet: Interlineáris | más szoftver mintája (F1), saját adattal
FM10b | Nézet: Munkaasztal | navigáció / kezelő
FM11 | Téma (rendszer/világos/sötét) | navigáció / kezelő
FM12 | Hozzáférési szint-váltó | navigáció / kezelő
FM14 | Forrás-, számláló- és útmutató-doboz | saját adat
FM15 | Jelölő-chipek: kapcsolt szavak, kereszthivatkozás, motívum, témák | saját adat
FM16 | Vers-margójelek `↗n #n Mn` | saját adat
FM17 | Vers-műveletek: Részletek, Kereszthiv. (n), Témák (n) | saját adat
FM18 | Másolás forrással | navigáció / kezelő
FM19 | Szóra koppintás → lebegő szókártya | saját adat
FM20 | Panelfülek: Vers, Szó, Kereszthiv., Témák, Motívum | saját adat
FM21 | Blokk-ugró, „mind össze/szét”, blokkcímre csukás | navigáció / kezelő
FM22 | Panelbeli hivatkozások | navigáció / kezelő
FM23 | Legutóbb (előzmények) | navigáció / kezelő
FM24 | Billentyűk `j k [ ] / g` | navigáció / kezelő
FM25 | Aa: betű, sorköz, család, sorszélesség, versszám, tördelés | navigáció / kezelő
FM26 | Előfordulás-kiemelés, előző/következő/törlés | más szoftver mintája (F7), saját adattal
FM27 | Jobb szélső előfordulás-sáv | más szoftver mintája (F7), saját adattal
FM28 | Kereszthivatkozás-előnézet hoverre és koppintásra | más szoftver mintája (F9), saját adattal
FM29 | „Szövegek megjelenítése a hivatkozások alatt” | más szoftver mintája (F9), saját adattal
FM30 | Interlineáris sor és kapcsoló | más szoftver mintája (F1), saját adattal
FM31 | Fejezet-kalauz, 5 kártya, kattintható sávok | más szoftver mintája (F15)
FM32 | Elemzés fül (szavankénti táblázat) | saját adat
FM33 | ◆ nevek és névkártya | saját adat
FM34 | „nevek” chip | saját adat
FM35 | Párhuzamos nézet: 5 oszlop | más szoftver mintája (F2), saját adattal
FM36 | KWIC: 8 szűrő-tengely, fazettás számlálók | más szoftver mintája (F6), saját adattal
FM37 | KWIC: aktív szűrő-címkék, „Minden szűrő törlése” | más szoftver mintája (F6), saját adattal
FM38 | KWIC: 6 rendezési szempont | más szoftver mintája (F6), saját adattal
FM39 | KWIC: kontextus 4 / 7 / 12 szó | más szoftver mintája (F6), saját adattal
FM40 | KWIC: oszlop-kapcsolók és „pár nélküli versek” | más szoftver mintája (F6), saját adattal
FM41 | KWIC: sor lenyitása | más szoftver mintája (F6), saját adattal
FM42 | KWIC: „Továbbiak” | más szoftver mintája (F6), saját adattal
FM43 | MOT: eloszlás könyvenként, könyvre szűrés | saját adat
FM44 | MOT: ívdiagram | saját adat
FM45 | MOT: előfordulás-lista, elemző panel | saját adat
FM46 | MOT: kizárt jelöltek indok szerint | saját adat
FM47 | MOT: példagombok, igehely-chipek | saját adat

## 3. Más szoftverek felületi funkciói (az F-sorok az eredet oszlopra hivatkoznak)

F1: Interlineáris sor (BLB, STEP, Logos reverse interlinear)
F2: Párhuzamos fordítások oszlopokban (Bible Gateway, BibleHub 5-ig, e-Sword, STEP, Olive Tree)
F3: Szinkron görgetés (Logos link sets, Olive Tree Parallel)
F4: Szóra mutatás: gyors szókártya (Accordance Instant Details, e-Sword Strong-tooltip, STEP hover, BibleHub hover)
F5: Strong-lexikonlap külön oldalon (BLB `/lexicon/g26/…`, BibleHub `/greek/26.htm`)
F6: Egy Strong összes előfordulása, lapozott konkordancia (BLB 116 előfordulás, BibleHub)
F7: Strong előfordulásainak kiemelése a szövegben (Accordance, STEP)
F8: Kereszthivatkozás-panel / betűjelű jegyzetek (BLB, Bible Gateway, BibleHub, STEP)
F9: Hivatkozás-előnézet hoverre (Accordance, Logos, Olive Tree)
F10: Szöveges keresés (BLB `/search/search.cfm`, STEP `/rest/search/masterSearch/`, e-Sword Super Search)
F11: Keresés-szűrők: könyv-/testamentum-tartomány (BibleHub NT/OT, e-Sword, Accordance)
F12: Szabad morfológiai szűrés (BLB szófaj, igeidő, mód…; Accordance címkés keresés)
F13: Szerkezeti keresés oszloponként (Accordance Construct)
F14: Keresési eredmény grafikonja (Accordance Analytics)
F15: Passage/Resource/Exegetical Guide: egy igehelyre minden anyag (Logos, Olive Tree)
F16: Szó- és témalap (Logos Bible Word Study, Factbook; STEP lexikon, szófelhő)
F17: Jegyzet (Bible Gateway fiókkal, e-Sword helyi, Logos felhő)
F18: Kiemelés színnel, címkékkel (e-Sword, Olive Tree, BLB app)
F19: Könyvjelző, előzmény, olvasási hely (STEP süti, BLB app)
F20: Szinkron eszközök közt (Logos Faithlife, Accordance Dropbox, Olive Tree, Bible Gateway fiók)
F21: Jegyzet-export / biztonsági mentés (e-Sword „Backup User Files”)

## A kérés
1. Minden lekérdezésre (a fenti 29-re): hol felel meg? „olvasó” (az olvasó felületén), „lexikonlap” (a motívum cikkének része, az olvasó csak átlép) vagy „kizárandó”; melyik út melyik kérdésére felel (pl. 2.6); egy sor indok. Ha nem tudsz dönteni: „kérdéses”.
2. Minden mockup-elemre (a fenti 47-re): marad (az olvasóba kell) / nem kell / kérdéses; melyik út(ak)ra szolgál (kérdés-azonosítóval vagy úttal, pl. 2.7 vagy 5); egy sor indok.
3. Hiányzó elem vagy lekérdezés: milyen elemre vagy lekérdezésre volna szüksége egy útnak, amely a listákon nincs? Legfeljebb 8, mindegyik egy mondat, az út-kérdés azonosítójával.
4. A válasz végére, két külön kódblokkba, géppel feldolgozható TSV, tabulátorral elválasztva, fejléccel, a megadott azonosítókkal (P…, FM…), pontosan a 29, illetve 47 sorral:
lekerdezes<TAB>hely<TAB>utak<TAB>indok
elem<TAB>sors<TAB>utak<TAB>indok
A „hely” értéke: olvasó / lexikonlap / kizárandó / kérdéses; a „sors” értéke: marad / nem kell / kérdéses. Az „utak” pontosvesszős lista (üres, ha nincs). Az indok egy sor, tabulátor nélkül.
Az 1. és 2. pont tételes ítélete csak a TSV-ben szerepeljen; a 3. pont és egy rövid összefoglaló előtte legyen (összesen legfeljebb kb. 500 szó a TSV-n kívül).
