# Az ADATVAGYON_TERV lekérdezései a statikus olvasóval (DT990) — működnek-e? (2026-12-01)

*A szerkesztő kérdése: „a lekerédezések a tervben működnek statikus lappal. mert ezt sehol nem láttam”. Sonnet-alügynök, csak olvasott; az integrátor a D-sorok forrását maga ellenőrizte (`kereses.py:9–21`, `OLVASO_ARCHITEKTURA_VELEMENY:14`, `ADATVAGYON_TERV.md:183, :223`).*

**Lelet:** 29 olvasói lekérdezésből 21 előre legyártható statikus lapként (A; a fizetős blokkok szerverről), 2 szerver kell (B), 1 böngészőben egy letöltött indexből (C), **4-re nincs terv (D)**. *Kiegészítés 2026-12-06 (a lap végén): a felület-session 12 mockupjának 47 eleméből 29 S, 12 K, 2 A, 3 U, 1 N; a két felmérés 10 megoldás nélküli pontjából 5-re van statikus út (a D1 és D2 is), 3-ra nincs (D4, F12, F13), 2 elvetve (hang, kvíz).*

## A — előre legyártható (21)
Strong → versek, → Károli-szóalakok, gyök/származékok, szócikk/LXX-híd/kiejtés, rejtett kapcsolat, hamis párhuzam, vers → motívumok, vers-lap és négy mélység, kapcsolatok, TSK, Károli-változat, motívum-metszet, ◆, elutasított hagyomány, LXX-lelet, motívum → előfordulások, könyv → nyíló motívumok, ★ lelet-lap, openbible-rangsor. Feltétel: a fizetős mélységű blokk helyőrző + szerveroldali kiadás; a vers-lap alakja (fejezetfájl + horgony) nyitott.

## B — szerver kell (2)
Magyar szó → Strong-lista; igehely-ugrás (ez böngészőben is megoldható).

## C — letöltött index (1)
Két Strong egy versben (offline Strong → vers index, 1,09 MB; online a mai `/kereses?strong=H1+H2`).

## D — nincs rá terv (4)
1. **Magyar és héber frázis-keresés** (ADATVAGYON:183; ma él: `kereses.py` `frazis=`, `heber=`, előtag-toleranciával). Az architektúra-vélemény keresése csak „magyar szó, igehely, Strong, motívumcím” (ARCH:14). Javaslat: a mai végpont marad a vékony API-ban, névvel a tervben; offline a magyar frázis FTS5-tel, a héber csak online. Technikai; ha az offline hiányt jelezni kell: szerkesztő.
2. **Szabadszavas keresés a tanulmányokban** (ADATVAGYON:223). Javaslat: építéskor készült statikus index (9 cikk, ~0,37 MB). A fizetős cikk szövege nem kerülhet nyilvános indexbe → **mit kereshet a nem fizető (cím / kivonat / teljes szöveg): a szerkesztő dönt**.
3. **Szó-kártya vers-kontextussal** („Ebben a versben”; ma `/r/szo/<strong>?ig=`, `alkalmazas.py:248–259`; nincs az ADATVAGYON-ban). (szó × vers) nem gyártható ki; javaslat: kis töredék vagy szűrés a betöltött verspanelből. Technikai.
4. **AI/jelentés-alapú keresés** (ADATVAGYON:491, :437): kizárva („most ne”, ARCH:16); teendő nincs.

Az ADATVAGYON-ban nincs: könyv/szófaj/morfológia szerinti szűrés, párhuzamos fordítások, statisztika. A ritka együttállás (23) belső munkalap.

Nem ellenőrzött: `olvaso.js`, `oldalak.py` (a 3. megoldásához); a motívumlapok teljes száma; a tervezőtábla; nem futott semmi.


## A felület-session mockupjai és az összevont terv, 2026-12-06

*A szerkesztő kérése szó szerint: „Most nézd át a Biblia tanulmányozó szoftverek felülete - mockupjait . Mérd fel , ha lehet összegzőin tervezd meg , hogy ezeket hogyan lehet/lehetne statikusan megoldani. Kerüljön az előző terv-felmérésbe.” Modell: `claude-sonnet-5-5`. Csak dokumentum és mérés; döntés nem született, munka nem indult. Az olvasó-munka a próbalapig szünetel (`IRANY.md`), ez a felmérés a szerkesztő kérésére fut.*

**Lelet:** a „Biblia tanulmányozó szoftverek felülete” session (880 üzenet) 12 mockupot készített; interaktív elemeik 47 sort adnak, ebből 29 S, 12 K, 2 A, 3 U, 1 N (14 elem nem szerepelt a [felület-felmérésben](OLVASO_FELULET_STATIKUSAN_2026-12-01.md), 3 részben eltér tőle, 30 azonosan besorolt). A két felmérés 10 megoldás nélküli pontjából 5-re van statikus út (K vagy S), 3-ra nincs (D4 AI-keresés; F12 szabad morfológiai szűrés és F13 szerkezeti keresés, mindkettő DT1000 szerint szerveres), 2 elvetve (hang, kvíz: DT1001). Két besorolás a 12-01-hez képest megváltozik: a párhuzamos nézet K helyett S (a mockup egy fejezeti töredékből rajzolja), és a Károli-szöveg teljes keresése A helyett K (statikus index, mért 2,5 MB gzip). A mockup-technikai leírás hét szerver-töredék végpontot ír elő; ezek mindegyikének van statikus megfelelője (lent).

*Proveniencia: scope=a session átirata (list_events, a saját üzenetei), a 10 artifact (get_artifact: cím és verzió), a KWIC-artifact HTML-je, a repóba archivált építő-szkriptek (`eszkozok/olvaso_mockup/`), a docs-leírás (`/r/…` végpontok), a `pardes.db` (építés 2026-11-22T17:57:40Z, csak olvasás) | forras=a sorok forrásoszlopa; mérések: `naplok/OLVASO_STATIKUS_MOCKUP_2026-12-06/mere/*.py` | ts=2026-12-06. A mockupok a `pardes.db` 2026-10-14-i építéséből készültek, a mérések újabb adatbázison futottak.*

Rövidítések: FM = az alábbi elemsorok; M# és F# = a [felület-felmérés](OLVASO_FELULET_STATIKUSAN_2026-12-01.md) sorai; D1–D4 = a fenti lekérdezés-felmérés D-sorai; `n2:` = `eszkozok/olvaso_mockup/nav2_sablon.html`; `vN:` = `eszkozok/olvaso_mockup/valt/vN.js`; `konk:` = `konk_sablon.html`; `mot:` = `sablon.html`.

### 1. Leltár: 12 mockup

| Kód | Mockup | Link | Forrás a repóban | A 12-01 lefedte? |
|---|---|---|---|---|
| MOT | Motívumlap-mockup (ISTENTISZT-001: eloszlás, ívdiagram, elemző panel, kizárt jelöltek) | volt: `claude.ai/artifact/Vn2DRnCugmwL1B7n28KwYq`; a konkordancia-mockup **felülírta ugyanazon a linken**, ma nem érhető el | `eszkozok/olvaso_mockup/sablon.html` | nem |
| KONK | Olvasói konkordancia-mockup (H7121, 681 vers) | [Vn2DRnC…](https://claude.ai/artifact/Vn2DRnCugmwL1B7n28KwYq), verzió `1792084214-f57d` | `konk_sablon.html` | igen (M37–M41) |
| ALAP | Olvasófelület-mockup (Ez 37 a szerver teljes tartalmával) | [Scybm5a…](https://claude.ai/artifact/Scybm5aoGkc7N4Q3EYgm3r), `1792091902-30d0` | `nav2_sablon.html`, `valtozat_epit.py` | részben |
| V1 | Előfordulás-kiemelő | [TvgKVcf…](https://claude.ai/artifact/TvgKVcfaDVsANmzQ2o4uXH), `1792091904-3d3e` | `valt/v1.js` | M31 (a kódot nem olvasták végig) |
| V2 | Hivatkozás-előnézetes | [VViZjCB…](https://claude.ai/artifact/VViZjCBg5czGpDf1jsAdkA), `1792091907-f72b` | `valt/v2.js` | M32 (uo.) |
| V3 | Interlineáris | [XmqWavf…](https://claude.ai/artifact/XmqWavfxpmEaQkquWi2Eno), `1792091909-dd92` | `valt/v3.js` | M14 |
| V4 | Állítható szövegű (Aa; azóta az alap része) | [9VJANDY…](https://claude.ai/artifact/9VJANDYrky97L4RWjQphTo), `1792091912-8e40` | `valt/v4.js` | M10 |
| V5 | Fejezet-kalauzos | [YTTW5QZ…](https://claude.ai/artifact/YTTW5QzYje2V4DtTPWYvEr), `1792091914-5c2f` | `valt/v5.js` | M28–M29 |
| V6 | Vers-elemző (Elemzés fül) | [F1UfXxm…](https://claude.ai/artifact/F1UfXxm4FFeq4S8RWhfMof), `1792091916-b866` | `valt/v6.js` | M33 |
| V7 | Névkártyás (TIPNR) | [J2d1LtN…](https://claude.ai/artifact/J2d1LtNmoBD5FYaH7Pz3uT), `1792091918-3a02` | `valt/v7.js` | M34 |
| V8 | Párhuzamos (Károli, héber, LXX, BSB, KJV) | [KhMThfr…](https://claude.ai/artifact/KhMThfriz8Zf398JYBSizH), `1792091921-99ab` | `valt/v8.js` | M35 (a kódot nem olvasták végig) |
| KWIC | Önálló KWIC-konkordancia (H7121) | [7SHiDZX…](https://claude.ai/artifact/7SHiDZX8fRV54vWd3EyN47), `1792406770-bfa6` | **nincs a repóban** (a HTML-t megnyitottam) | **nem** |

Nem mockup, de a tárgyhoz tartozik: „PaRDeS olvasó – mockupok technikai leírása” (docs-dokumentum, `claude.ai/code/artifact/75fcc0fc-659b-4f7a-ba9d-028a84a63543`). Szerver-töredék végpontokat ír elő: a mai `/r/vers/…` és `/r/szo/<strong>` mellé `/r/vers-szoveg`, `/r/interlinearis/<slug>/<fej>`, `/r/parhuzamos/<slug>/<fej>?osz=…`, `/r/nev/<strong>`, `/r/kwic/<strong>?szuro=…&rend=…&lap=…`, `/r/javaslat` (HTML-töredék, LRU-gyorsítótárral és ETaggel). A DT990 szerint ezek előre gyártott fájlok; az egyes végpontok megfelelőjét a 3. szakasz mondja ki.

A 9 ALAP+V-lap egyetlen építőből készül, ugyanaz a kód, változatonként egy kiegészítéssel; a 12-01 az alap elemeit főleg a design system README-iből sorolta be, ezért itt a mockup saját kódjából néztem újra.

### 2. Elemek (47)

Kategóriák: S, K, A, U, N, mint a 12-01-ben. A 13. számot („A mockup magyarázó számai” kapcsoló) kihagytam: mockup-segéd, nem funkció.

| FM | Elem | Mockup-hely | Kat. | Megoldás | 12-01 |
|---|---|---|---|---|---|
| 1 | Morzsa, könyv- és fejezetválasztó | `n2:139, 407–428` | S | statikus könyvlista | M2 |
| 2 | Kánon-sáv (66 gomb) | `n2:258–263` | S | építéskor | M8 |
| 3 | Gyorsugró: igehely | `n2:436–440` | K | a könyvlistából kliensben | M4 |
| 4 | Gyorsugró: Strong-szám → szó | `n2:441–443` | S | az URL a számból | M5 |
| 5 | Gyorsugró: szó (jelentés) | `n2:444–446` (a mockup csak a fejezet szavaiban keres) | A | online végpont, offline index | M6 |
| 6 | Gyorsugró: motívum-javaslat | `n2:447–448` | K | kis címjegyzék (`adat/motivumok.tsv`: 10 sor) | új |
| 7 | Gyorsugró: „ebben a fejezetben” | `n2:449–450` | S | kliens-JS a betöltött fejezeten | új |
| 8 | Gyorsugró: a teljes Károli szövege („a szerveren még nincs”) | `n2:451` | K | statikus index, 3. szakasz P1 | F10 (A) |
| 9 | ‹ › fejezetlépés, `[` `]` billentyű | `n2:146, 490, 499` | S | link a szomszéd fejezetre | M3 |
| 10a | Nézet: Interlineáris | `n2:152, 482` | S | a V3 rétege | M14 |
| 10b | Nézet: **Munkaasztal** | `n2:152, 482` (csak jelzés) | N | nincs specifikáció | új |
| 11 | Téma (rendszer/világos/sötét) | `n2:154, 481` | U | `localStorage` | M13 |
| 12 | Hozzáférési szint-váltó | `n2:156, 483` | A | a jegyet a szerver adja | M15 |
| 14 | Forrás-, számláló- és útmutató-doboz | `n2:166, 486` | S | | új |
| 15 | Jelölő-chipek: kapcsolt szavak, kereszthivatkozás, motívum, témák | `n2:169–174, 487` | S | CSS-osztály; a beállítás U | M11 (részben) |
| 16 | Vers-margójelek `↗n #n Mn` | `n2:280–286` | S | a generátor írja a számot a fejezetfájlba; a mockup a 28 vers-töredéket (15 MB nyers, 3,6 MB gzip, a session mérése) a böngészőben elemzi, ez nem skálázódik | új |
| 17 | Vers-műveletek: Részletek, Kereszthiv. (n), Témák (n) | `n2:306–312` | S | | M18–M19 |
| 18 | Másolás forrással | `n2:314–318` | S | `clipboard` | M30 |
| 19 | Szóra koppintás → lebegő szókártya | `n2:321–340` | S | szó-töredék | M21 |
| 20 | Panelfülek: Vers, Szó, Kereszthiv., Témák, Motívum | `n2:354–357` | S | | M20 |
| 21 | Blokk-ugró, „mind össze/szét”, blokkcímre csukás | `n2:374–381` | S | | új |
| 22 | Panelbeli hivatkozások (szó, vers; a többi „a szerveren működik”) | `n2:382–393` | S | statikus URL | új |
| 23 | Legutóbb (előzmények) | `n2:402–404` | U | | M9 |
| 24 | Billentyűk `j k [ ] / g` | `n2:492–500` | S | | új |
| 25 | Aa: betű, sorköz, család, sorszélesség, versszám, tördelés | `v4` | U | `localStorage` | M10 |
| 26 | Előfordulás-kiemelés, előző/következő/törlés | `v1:5–25` | S | `data-strong` | M31 |
| 27 | Jobb szélső előfordulás-sáv | `v1:26–35` | S | | M31 |
| 28 | Kereszthivatkozás-előnézet hoverre és koppintásra | `v2:5–28` | K | megosztott Károli-csomag, P4 | M32 |
| 29 | „Szövegek megjelenítése a hivatkozások alatt” | `v2:30–38` | K | ugyanaz | új |
| 30 | Interlineáris sor és kapcsoló | `v3` | S | a generátor írja a héber szót és a glosszát a szóra | M14 |
| 31 | Fejezet-kalauz, 5 kártya, kattintható sávok | `v5` | S | a generátor számolja (a mockup a böngészőben) | M28–M29 |
| 32 | Elemzés fül (szavankénti táblázat) | `v6` | S | a vers-töredék `vers.par`, `vers.eredeti`, `vers.morf_hu` blokkjai | M33 |
| 33 | ◆ nevek és névkártya | `v7` | S | egy névfájl, P5 | M34 |
| 34 | „nevek” chip | `v7` | S | | új |
| 35 | Párhuzamos nézet: kapcsoló, 5 oszlop-chip, jobb panel, sor → vers | `v8` | S (a 12-01: K) | fejezeti töredék, P6 | M35 |
| 36 | KWIC: 8 szűrő-tengely, fazettás számlálók (VAGY egy tengelyen, ÉS tengelyek közt) | KWIC `#tengelyek`; `konk:166–230` | K | szólaponkénti fájl, P3 | M38 |
| 37 | KWIC: aktív szűrő-címkék ×, „Minden szűrő törlése” | KWIC `#aktiv`; `konk:440–442` | K | ugyanaz | M38 |
| 38 | KWIC: 6 rendezési szempont | KWIC `#o-rend`; `konk:242` | K | ugyanaz | M39 |
| 39 | KWIC: kontextus 4 / 7 / 12 szó | KWIC `#o-ctx`; `konk:251` | K | ugyanaz | M39 |
| 40 | KWIC: oszlop-kapcsolók és „pár nélküli versek” | KWIC `#o-heb #o-mor #o-lxx #o-par`; `konk:252–255` | K | ugyanaz | M39 |
| 41 | KWIC: sor lenyitása (teljes vers, kiemelés, token-adatok) | `konk:481` | K | ugyanaz | M39 |
| 42 | KWIC: „Továbbiak” (40, majd 60-asával) | KWIC `#tobb`; `konk:494` | K | ugyanaz | M39 |
| 43 | MOT: eloszlás könyvenként, könyvre szűrés | `mot:112, 220` | S | a lexikonlap beágyazott előfordulás-listája | M37, M43 |
| 44 | MOT: ívdiagram hover és kattintás | `mot:119, 247–248` | S | SVG és `data-` | új |
| 45 | MOT: előfordulás-lista, elemző panel kattintásra | `mot:127, 278–335` | S | a lap része | új |
| 46 | MOT: kizárt jelöltek indok szerint csoportosítva | `mot:133` | S | | új (M43 melléklete) |
| 47 | MOT: példagombok, igehely-chipek | `mot:300, 316, 335` | S | | új |

Összeg: **47 elem: 29 S, 12 K, 2 A, 3 U, 1 N.** Új a 12-01-hez képest 14 elem (6, 7, 10b, 14, 16, 21, 22, 24, 29, 34, 44–47), részben eltér 3 (8: más osztállyal; 15; 35: más osztállyal), vagyis 17 sor érinti a 12-01-et. A KWIC-sorok (36–42) mindkét KWIC-mockupban ugyanazok; a KWIC-artifact a leírásban szerveroldali megvalósítást ír elő (`szo.kwic` blokk, `/r/kwic/…`, SQL-lel), ez a DT990-ben szólaponkénti fájl.

### 3. Mérések és tervek

A mérések a `pardes.db` 2026-11-22-i építésén futottak (csak olvasás); a szkriptek a `naplok/OLVASO_STATIKUS_MOCKUP_2026-12-06/mere/` mappában vannak. Minden méret JSON, gzip 6-os fokozaton; ami nincs mérve, jelölve.

| Mérés | Eredmény |
|---|---|
| KWIC, H7121 (a mockup szava) | 682 sor, 209 627 B nyers, 56 780 B gzip; szöveg nélkül 97 320 / 12 455 B |
| KWIC, H3068 | 5 481 sor, 1 607 373 / 357 091 B; szöveg nélkül 729 799 / 49 561 B |
| KWIC, minden héber Strong | 8 194 szó, 265 237 (Strong, vers) pár; összesen 79,4 MB nyers / 22,9 MB gzip (szólaponként tömörítve), szöveg nélkül 35,6 MB / 5,3 MB; legnagyobb fájl (H0853) 437 995 B gzip; medián 504 B, p90 3 882 B, p99 41 841 B; 26 szó > 100 KB, egy sem > 1 MB |
| Károli szóalak-index | 62 109 szó, 511 134 posting; 2 638 254 B nyers / 1 008 708 B gzip |
| Károli vers-csomag | 31 158 vers; 4 636 978 / 1 497 016 B |
| Héber mássalhangzós index | 18 372 alak, 350 548 posting; 1 263 936 / 454 895 B |
| Héber vers-csomag | 23 031 vers; 5 794 338 / 1 435 768 B |
| LXX (Károli-kulcsú), BSB, KJV vers-csomag | 22 822 vers 7,60 MB / 1,69 MB; 21 424 vers 2,94 / 0,89; KJV (`szoveg_kjv`, teljes szöveg) 31 078 vers 4,59 / 1,33 |
| Névkártya-adat | 3 460 név (TIPNR Strong szerint), 231 138 B nyers / 41 426 B gzip egy fájlban |
| Kereszthivatkozás célversek fejezetbe ágyazva, csak `kh` | 1 176 fejezet, 45 099 célvers, 3 080 577 B gzip összesen; fejezetenként medián 2 049, p90 5 322, max 20 815 B (Neh 9) |
| ugyanez `kh` + `tsk` | 25 128 667 B gzip összesen; medián 19 282, max 90 476 B (Zsolt 119); Ez 37: 382 célvers, 24 230 B |
| Párhuzamos, Ez 37, 5 oszlop | 28 vers, 29 225 B nyers |

Nem mért: a KWIC jelentés- (BDB) és vonzat-mezője (a `bdb_jelentes_igehely` és a `vonzat_token` nincs a db-ben, a mockup szkriptjei számolták), a görög (ÚSZ) szavak KWIC-adata, a fejezet-kalauz és az interlineáris réteg mérete, a keresési indexek egyezése a mai `kereses.py` előtag-toleranciájával, a magyar szótövezés.

**P1. Magyar szó- és frázis-keresés a Károliban (FM8, D1, M7).** Statikus szóalak-index és a Károli vers-csomag: összesen kb. 2,5 MB gzip. Szóra a posting-lista, előtagra a rendezett szólista, frázisra a szavak metszete és részlánc-ellenőrzés a jelölt versek szövegén; online és offline ugyanaz. A mai `kereses.py` a vékony API-ban tartalék marad (technikai). Ez a lekérdezés-felmérés D1 „offline FTS5” javaslatát váltja ki: nem kell FTS5, a kliens indexe elég.

**P2. Héber frázis-keresés (D1, M7).** Mássalhangzós index és a héber vers-csomag: kb. 1,9 MB gzip, letölthető kutatói csomag, nem alapcsomag. Az előtagolt alakokat (ו, ב, ל, …) a kliens a 18 372 alak közti végződés-illesztéssel kezeli. A nem fizető hatóköre a szerkesztőé (N259).

**P3. KWIC (FM36–42, M38–M40).** Szólaponként egy előre gyártott fájl (`kwic/<strong>`): sor = igehely, héber alak, morf, LXX szó és Strong, Károli-pár pozíciók, a vers szövege. A szűrés, a fazettás számlálás, a rendezés és a lapozás a kliensben fut a letöltött soron; a gyakori szónál is 0,4 MB alatt marad (mért). Online szöveggel; az offline csomag szöveg nélkül (5,3 MB) plusz a Károli-csomag (1,5 MB). A `/r/kwic` szerver-töredék helyett.

**P4. Kereszthivatkozás-előnézet (FM28–29, M32).** A megosztott Károli vers-csomagból (1,5 MB gzip), az első rámutatáskor tölt le és gyorsítótáraz; az offline csomagban már benne van. Fejezetbe ágyazni nem érdemes (`kh`+`tsk`: 25,1 MB duplázva). A versszámozási lyukak (a mockupban a Hós 2:23, 1 a 273-ból) a generátor TVTMS-leképezésén múlnak (N-F79b).

**P5. Névkártya (FM33–34).** Egyetlen névfájl (41 KB gzip, 3 460 név), az első névkattintásra tölt; a „ebben a fejezetben” rész kliens. A `/r/nev` helyett.

**P6. Párhuzamos nézet (FM35, M35).** Fejezetenként egy előre gyártott töredék az öt oszloppal, az oszlopok kapcsolása kliens; nem kell fordításonként külön fájl és kliens-összefésülés. Offline: a rétegenkénti vers-csomagok, összesen kb. 6,85 MB gzip (Károli 1,50, héber 1,44, LXX 1,69, BSB 0,89, KJV 1,33). A mockup KJV-oszlopa csak a Strong-címkés szavakat fűzte össze (a session hibaként jelezte); a teljes KJV-szöveg ma megvan a db-ben (`szoveg_kjv`, 31 078 vers). Hogy ez nyilvános kiadásba kerülhet-e (a `kjv` tábla Strong-címkéi GPL-eredetűek), szerkesztői kérdés (TT globális kérdés 4). A BSB-tábla csak 21 424 verset fed; az okát nem vizsgáltam. A költségbecslés, amelyet a DT999 az első kiadás elé írt elő, ez a mérés.

**P7. Szókártya vers-kontextus és BDB vers-jelölés (FM32, M22, M23, D3).** A vers-töredék már tartalmazza a szavankénti sorokat (a V6 Elemzés-fül ezt mutatja be: `vers.par`, `vers.eredeti`, `vers.morf_hu`). Az „Ebben a versben” a szólap és a betöltött vers kliensoldali összeillesztése (`?ig=`); a BDB vers-jelöléshez a vers-töredékbe kerül a (Strong → jelentés-sorszám) lista, a szólap ez alapján emel ki. Az adat a db-ben megvan (`bdb_vers_jelentes`: 162 053 sor); a mérete az OFF:179 szerint 0,91 MB gzip, nem mértem újra.

**P8. Fejezet-szintű összesítések (FM16, 30, 31).** A fejezet-kalauz, a margójel-számok és az interlineáris réteg adatát a generátor számolja fejezetenként, és a fejezetfájlba vagy mellé írja; a mockup a böngészőben a vers-töredékekből számol, és ez nem skálázódik. A 12-01 M28-ja ugyanezt mondta; most a mockup kódja igazolja. Méret nem mért (az interlineáris réteghez 598 715 `token_par` sor tartozik); a technikai leírás szerint a beágyazott interlineáris réteg +20–30% lapméretet adna, ezért külön töredéket javasol (a leírás állítása, nem mért).

**P9. Szabadszavas keresés a tanulmányokban (D2).** A lekérdezés-felmérés javaslata marad: építési idejű index (9 cikk, kb. 0,37 MB). Mit kereshet a nem fizető, a szerkesztő dönti (N259 (2)); nem mértem újra.

**P10. Munkaasztal (FM10b).** A mockup csak jelzi („ugyanez a fejléc és panel, más szövegoszlop”), specifikáció nincs. Statikus út van (a panelek S, az elrendezés U), de mit kell tudnia, azt nem írta le senki: előbb a szerkesztő mondja ki, kell-e.

**P11. Gyorsugró: motívum-javaslat (FM6).** Kis címjegyzék (10 motívum, a tárgyalt cím és ID), a fenti közös csomagokkal együtt.

**P12. AI- és jelentés-alapú keresés (D4).** Nincs statikus út. Kizárva („most ne”, ARCH:16); nincs teendő.

**P13. A korábban eldöntött, megoldás nélküli pontok.** F12 szabad morfológiai szűrés és F13 szerkezeti keresés: szerveres, fizetős rétegként később (DT1000), nincs statikus út. Hang és kvíz: nem (DT1001). Olvasási terv: igen, a terv-adat S és a haladás U (DT1001).

### 4. Javaslattábla

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot |
|---|---|---|
| 1 | A Károli teljes szövegű és frázis-keresése statikus szóalak-indexből és vers-csomagból (kb. 2,5 MB gzip), az FTS5 helyett | elvetve: az olvasó újraíródik, követelményjelöltként megmarad (N274, KU6-takarítás, 2026-12-22) |
| 2 | A héber frázis-keresés letölthető kutatói csomagként (kb. 1,9 MB gzip), nem az alapcsomagban | elvetve: az olvasó újraíródik, követelményjelöltként megmarad (N274, KU6-takarítás, 2026-12-22) |
| 3 | A KWIC szólaponkénti előre gyártott fájlból (a legnagyobb 0,44 MB gzip), a `/r/kwic` szerver-töredék helyett | elvetve: az olvasó újraíródik, követelményjelöltként megmarad (N275, KU6-takarítás, 2026-12-22) |
| 4 | A kereszthivatkozás-előnézet és a közös vers-csomagok (Károli 1,5 MB, névfájl 41 KB, motívum-címjegyzék) egy közös statikus adatcsomag-készletből | elvetve: az olvasó újraíródik, követelményjelöltként megmarad (N276, KU6-takarítás, 2026-12-22) |
| 5 | A párhuzamos nézet fejezeti töredékként (S), rétegenkénti offline csomagokkal (kb. 6,85 MB gzip) | DT999 |
| 6 | A teljes KJV-szöveg és a BSB-hiány (21 424 vers) tisztázása a párhuzamos nézethez | elvetve: az olvasó újraíródik, követelményjelöltként megmarad (N278, KU6-takarítás, 2026-12-22) |
| 7 | A szókártya vers-kontextusa és a BDB vers-jelölés a vers-töredékből, szerver nélkül | elvetve: az olvasó újraíródik, követelményjelöltként megmarad (N259, KU6-takarítás, 2026-12-22) |
| 8 | A fejezet-kalauz, a margójel-számok és az interlineáris réteg számolása a generátorban, a mockup böngészős számolása helyett | elvetve: az olvasó újraíródik, követelményjelöltként megmarad (N279, KU6-takarítás, 2026-12-22) |
| 9 | A tanulmány-keresés építési idejű indexe és a nem fizetők hatóköre | elvetve: az olvasó újraíródik, követelményjelöltként megmarad (N259, KU6-takarítás, 2026-12-22) |
| 10 | A Munkaasztal-nézet: kell-e, és mit tud | elvetve: az olvasó újraíródik, követelményjelöltként megmarad (N277, KU6-takarítás, 2026-12-22) |
| 11 | Az AI- és jelentés-alapú keresés | elvetve: kizárva („most ne”, ARCH:16), nincs statikus út |
| 12 | A szabad morfológiai szűrés és a szerkezeti keresés szerveres, fizetős rétegként | DT1000 |
| 13 | Az olvasási terv bevétele (S + U), a hang és a kvíz nem | DT1001 |
<!-- /JAVASLAT-MUTATO -->

### 5. Amit nem ellenőriztem

- A KWIC-artifact script-részét (a HTML 233–408. sora) nem olvastam; az elemeket a HTML-ből és a session leírásából vettem. A KONK-ot a repóban archivált sablonból néztem, az artifactot nem renderelve.
- A 10 régebbi artifactból csak a cím és a verzió van ellenőrizve (`get_artifact`); a tartalmukat az archivált építő-szkriptekből vettem, amelyek a README szerint ugyanezeket állítják elő. Eltérés nem kizárt.
- A mérések adatbázisa újabb a mockupokénál (2026-10-14 helyett 2026-11-22); más számok jöhetnek, a nagyságrend nem várható eltérőnek.
- A docs-leírást a végpontlistáig olvastam (158 601 karakter, szkripttel kigyűjtve); a panelek tartalmi leírását nem.
- A KWIC mérése a Macula-tokenekre (héber) vonatkozik; a mockup szerinti jelentés- és vonzat-szűrőket nem tartalmazza.
- A javaslatok N-helyőrzői (`N274`–`N279`) az ág `nyitott/uj/` fájljában állnak; a betűk ütközését a CI (E26) ellenőrzi.
