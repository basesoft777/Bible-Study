**Lelet:** a mockupok 45 interaktív eleméből 30 statikus (S), 6 kliensindexes (K), 3 szerver (A), 3 felhasználói adat (U), 3-ra nincs megoldás (N); a tervben szereplő, de még nem mockupolt 8 elemből 3 S, 1 K, 2 A, 2 U; a 30 vizsgált szoftverfunkcióból 12 S, 5 K, 3 A, 6 U, 4 N; a tervezőtábla 122 tartalmi blokkja közül 117 S, 4 A, 1 N (a bibliaválasztó 5 kártyája az S-ben). Röviden: a felület statikusan megoldható, kivéve a szabad morfológiai és szerkezeti keresést, a hangot, a kvízt, a szókártya vers-kontextusát és a héber frázis-keresést; a párhuzamos nézet megoldható, de nincs tervben.

*A szerkesztő kérdése szó szerint: „Biblia tanulmányozó szoftverek felülete - sessionben is vizsgáld meg amockupokat / megoldhatók statikusan?” A kérdés: a bibliatanulmányozó szoftverek felületi funkciói és a mi mockupjaink megoldhatók-e a DT990 szerinti statikus olvasóval (statikus mag + vékony API; előre generált fejezet-, szó- és cikklapok; élőben csak a jogosultság/fizetős blokk és a keresés; offline csomagok). Felmérés: csak olvasás és webes kutatás, kód és adat nem készült; döntést nem hoz. Az ADATVAGYON lekérdezéseit nem ismétlem: `naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md` (PRE).*

*Modell: `claude-sonnet-5-5`. Proveniencia: scope=a repó olvasói tervei és mockup-szkriptjei, a design system és a blokk-tervezőtábla artifactja, a négy webes és négy asztali program nyilvános oldalai, MDN/caniuse | forras=lásd a sorok forrásoszlopát | ts=2026-12-01. A webes részt három alügynök gyűjtötte (csak olvasás); az állításokat forrásoszlop nélkül nem veszem át. Próbaépítés, böngészős mérés nem futott.*

## Kategóriák

- **S — statikus:** előre gyártott lap vagy töredék, vagy tiszta kliens-JS külön adat nélkül.
- **K — kliensindex:** a böngésző letöltött indexből vagy adatcsomagból dolgozik (offline csomag, szólaponkénti adat).
- **A — szerver kell:** élő API (a DT990-ben megnevezett keresés, jogosultság, fizetős blokk, belépés).
- **U — felhasználói adat:** a böngészőben tárolt saját adat (beállítás, hely, jegyzet); eszközök közti szinkron szerver (A).
- **N — nincs megoldás/terv:** a tervekben nincs, vagy a kért funkcióhoz nincs olyan megoldás, amely a mai tervbe belefér.

Rövidítések: DS = design system artifact (`claude.ai/artifact/AtQvPhFShiG71apnGPm2AU`, `project/components/<Név>/README.md`); TT = blokk-tervezőtábla (`claude.ai/artifact/TLL6q6XUeSRyLis2Qu1r9o`, `kartyak.json`); OFF = `naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md`; FAB = `naplok/FABLE_VALASZ_STATIKUS_OLVASO_2026-11-30.md`; ARCH = `naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md`; M0, M4 = `naplok/OLVASO_ALAPNEZET_M0.md`, `_M4.md`; KONK = `eszkozok/olvaso_mockup/konk_sablon.html`; vN = `eszkozok/olvaso_mockup/valt/vN.js:1`; PRE = a fenti előzmény-fájl; MDN = `developer.mozilla.org/en-US/docs/Web/API/…`.

## 1. A mi mockupjaink — minden interaktív elem

A mockup-források: a 9. változat és a nyolc régi változat (M0 §2.1; v1–v8), az olvasói konkordancia-mockup (KONK), a design system 23 komponense (DS), a blokk-tervezőtábla 122 kártyája (3. szakasz).

| # | Elem (honnan) | Kat. | Hogyan oldható meg | Forrás |
|---|---|---|---|---|
| M1 | Ragadós fejléc, logó (DS Fejlec) | S | CSS | DS Fejlec/README |
| M2 | Könyvválasztó morzsa „1Móz 1 ▾”, 66 könyv műfajszínnel, fejezetrács (DS KonyvValaszto) | S | a könyvlista a lapba vagy kis statikus JSON-ba; JS nélkül a könyv lapjára visz | DS KonyvValaszto/README |
| M3 | Fejezetléptető ‹ › | S | link az előző/következő statikus fejezetre | DS Fejlec/README |
| M4 | Kereső: igehely-ugrás és javaslatlista (Ctrl+K) | K | a könyvlistából kliensben; „böngészőben is megoldható” | DS Kereso/README; PRE „B” |
| M5 | Kereső: Strong-szám → ugrás a szólapra | S | az URL a Strong-számból képezhető; a szólap előre gyártott | PRE „A”; OFF:176 |
| M6 | Kereső: magyar szó → Strong-lista, találatlap (`/kereses`) | A | élő végpont (`kereses.py`); offline FTS-index 1,6 MB (K) | PRE „B”; OFF:44, 187 |
| M7 | Kereső: magyar és héber frázis | N | a tervben csak magyar szó, igehely, Strong, cím; frázis a mai végponton él | PRE „D1”; ARCH:14 |
| M8 | Kánon-sáv (SVG, 66 link) | S | építéskor SVG | DS KanonSav/README |
| M9 | „Legutóbb” helyek | U | helyi tár (az első változatban nincs szinkron) | DS Fejlec/README; OFF:134 |
| M10 | Aa-menü: betűméret, sorköz, betűcsalád, sorszélesség, versenként új sor (= v4) | U | CSS-osztályok + `localStorage` (`pardes_aa`) | DS AaMenu/README; v4 |
| M11 | Chip: „Strong számok” aláhúzás ki/be | S | osztályváltás; a beállítás megőrzése U | DS Chip/README |
| M12 | Chip: „Tanulmányok jelölése” | S | ugyanígy | DS Chip/README, TanulmanyJel/README |
| M13 | ⚙ menü: téma (Rendszer/Világos/Sötét) | U | a lap elején futó szkript, `localStorage`; CSP-ben nem lehet inline | DS Fejlec/README; M0 §3 (CSP sor); OFF/design-munkafolyamat 2. lépés |
| M14 | ⚙ menü: interlineáris réteg kapcsoló (v3) | S | a csempék adata fejezetenként külön statikus fájl, a választás `localStorage`-ban | FAB:27; v3 |
| M15 | ⚙ menü: szint- és jogosultságváltó (belső kiadás) | A | nyilvános kiadásban nincs; a jog a szerver által kiadott jegy | DS Fejlec/README; OFF:67 |
| M16 | Navigációs lap mobilon (⌕: kereső + kánon-sáv + Legutóbb) | S | CSS/JS; JS nélkül `:target` | DS NavigaciosLap/README; MDN `:target` |
| M17 | Tájoló pirula görgetésre | S | Intersection Observer | M0 §2.1; MDN Intersection_Observer_API |
| M18 | Kijelölt vers kiemelése, vers-horgony | S | `#v3` horgony a fejezetfájlban (a vers külön lap helyett: FAB) | FAB:26 |
| M19 | Versszámra koppintás → verspanel | S | előre gyártott töredék (~8,1 KB gzip, összesen ~250 MB) vagy a fejezetfájlba ágyazva; mérés nincs | OFF:209; FAB:26 |
| M20 | Verspanel fülei: Vers · Kereszthiv. · Témák · Motívum | S | a fülek tartalma a töredék része; JS nélkül link | DS Fulek/README |
| M21 | Szóra koppintás → szókártya | S | előre gyártott töredék (~5,6 KB gzip, összesen ~80 MB); alapszótár offline 1,44 MB (K) | OFF:207–208, 29 |
| M22 | Szókártya „Ebben a versben” (vers-kontextus) | N | (szó × vers) nem gyártható; javaslat: kliensoldali szűrés a betöltött verspanelből | PRE „D3”; FAB:10 |
| M23 | BDB vers szerinti jelölése a szólapon („a BDB itt idézi”) | N | ugyanaz a gyökér, mint M22; a vers → jelentéspont adat 0,91 MB gzip, kliensben illeszthető | DS BdbVersJeloles/README; OFF:179 |
| M24 | Részletek oldalblokk ≥ 900 px (ragadós) | S | CSS | DS ReszletekLap/README |
| M25 | Alsó lap < 900 px: 48vh, ⤢ teljes nézet, fogantyú-húzás, Esc | S | CSS + pointer-események | DS ReszletekAlsoLap/README; M0 §2.1 |
| M26 | Előzménylánc ‹ (a lapok verme, 20) | S | kliens állapot; panelállapot az URL-ben `history.pushState` | M0 §2.1; MDN History_API |
| M27 | Üres állapot: útmutató, forrás, számlálók | S | | DS Utmutato/README, SzamlaloCimkek/README |
| M28 | Fejezet-kalauz: 5 kártya sávdiagrammal (kulcsszavak, személyek és helyek, témák, motívumok, kereszthivatkozás-célok) (v5) | S | fejezetenként a generátor számolja ki; a F134 brief kihagyta, nem technikai okból | M0 §2.1; `F134_OLVASO_ALAPNEZET_BRIEF.md:37` |
| M29 | Kalauz-sor kattintása → a vers vagy szó nyílik a megfelelő fülön | S | link/horgony + panel | M0 §2.1 |
| M30 | „Másolás forrással” (mockupban megvolt, DT465 kivette) | S | `navigator.clipboard.writeText` (HTTPS) | M4 §5; MDN Clipboard/writeText |
| M31 | Előfordulás-kiemelés: a kattintott Strong minden előfordulása (v1) | S | fejezeten belül `data-strong` osztályváltás; a könyvek közti sáv K vagy a szólap. A v1.js egészét nem olvastam végig | v1 |
| M32 | Kereszthivatkozás-előnézet hoverre/koppintásra (v2) | K | a célvers szövege kell: Károli csomag 2,2 MB, vagy a generátor a célvers szövegét a lapba teszi | v2; OFF:44 |
| M33 | Vers-elemző táblázat (v6) | S | a vers-töredék táblázatai | v6 |
| M34 | Személy- és helykártya (v7, TIPNR) | S | szólap/töredék | v7 |
| M35 | Párhuzamos oszlopok és szinkron görgetés (v8) | K | fordításonként külön fejezetfájl, a kliens a vers-horgony szerint párosít; ~~nincs a blokk-jegyzékben~~ **döntés (DT-F990c): „Igen, később” — a blokk-jegyzékbe bekerül, de nem az első kiadásba; előtte költségbecslés** | v8; TT |
| M36 | Bibliaválasztó (Modern Károli, TAHOT, TAGNT, LXX, KJV) | S | fordításonként/rétegenként fejezetfájl; a KJV-címkék licence tisztázatlan | TT `biblia.*`; TT globális kérdés 4 |
| M37 | Konkordancia: „egy pillantásra” sáv, eloszlás könyvenként (SVG) | S | építéskor | KONK:166, 168 |
| M38 | Konkordancia: a panelek egymást szűrik (könyvre kattintás) | K | a szó KWIC-adata szólaponként JSON; gyakori szónál (pl. H3068) mérete **nem mért** | KONK:140–142 |
| M39 | KWIC rendezés (6 szempont), kontextus (4/7/12 szó), kapcsolók, „Továbbiak” | K | ugyanabból a szólaponkénti adatból | KONK:240–256 |
| M40 | „+ ugyanabban a versben” második Strong-feltétel | K | Strong → vers index (1,09 MB gzip) metszete | KONK:148; PRE „C”; OFF:189 |
| M41 | Jelentés-, vonzat-, társszó-panelek (gépi) | S | előre gyártott blokkok | KONK:174, 196, 229 |
| M42 | Szócsoport: írott szó szerinti keret (F233) | S | generátor | `F233_OLVASO_SZOCSOPORT_DESIGN_BRIEF.md` |
| M43 | Lexikonlap: tartalomjegyzék, jelmagyarázat, kizárt helyek melléklete, kolofon, 40 szakasz | S | generált lap (`# GENERÁLT`), horgonyok | TT `lex.*` |
| M44 | Lexikonlap és szólap: fizetős mély blokkok (kutatói apparátus, motívumcikk mély részei) | A | a fájlban csak azonosítós helyőrző; a tartalom jegyre, `private, no-store` fejléccel | FAB:33; OFF:84 |
| M45 | Tanulmány-margójel ▸ és a `/tanulmany/<id>` lap | S | előre gyártott | DS TanulmanyJel/README |

### Amit a mockupok még nem mutatnak (a tervben szerepel, mockup nincs; előzetes besorolás)

| # | Elem | Kat. | Megjegyzés | Forrás |
|---|---|---|---|---|
| X1 | A bibliai navigáció újra (nulláról) | S | a statikus könyv- és fejezetlista API nélkül; a mockup a design-menet 3. lépésében készül | OFF/design-munkafolyamat 2. szakasz 3. lépés (`naplok/OLVASO_DESIGN_MUNKAFOLYAMAT_2026-11-30.md:38`) |
| X2 | Szakasz-nézet (a kirakat, DT971) | S | előre gyártott szakaszlap; fizetős része A | uo.:38; `IRANY.md:12` |
| X3 | Mélységváltó (rövid/tanulmányi/teljes) | U | a mélység olvasói beállítás: a böngészőben rejt/mutat; a nagy „teljes” külön töredékből | ARCH:10; FAB:32 |
| X4 | Offline letöltés gomb, „a böngésző törölte” állapot | K | service worker + Cache Storage; iOS-ön persist-kérés és ellenőrzés | OFF:43–44, 160; MDN Service_Worker_API |
| X5 | „Nincs megvéve”, belépés, előfizetés- és modulvétel | A | jogosultság-jegy kiállítás, fizetési adapter | OFF:67, 146–157 |
| X6 | Eszköz-leválasztás (3 eszköz) | A | fiókfelület | OFF:94 |
| X7 | „Angol eredeti” jelölés a hiányzó magyar helyén | S | építéskor a blokkra | OFF:25 |
| X8 | Olvasási hely, könyvjelző (első változat: helyi) | U | `localStorage`/IndexedDB; a szinkron a 2. változatban A | OFF:134 |

## 2. Más szoftverek felületi funkciói

Forrásminősítés: „kivonat” = csak keresési kivonat volt, a lap (Logos, Olive Tree súgó) 403-at adott; „nem ell.” = a lekérésből nem dönthető el.

| # | Funkció (szoftver) | Kat. | Statikusan | Forrás |
|---|---|---|---|---|
| F1 | Interlineáris sor (BLB, STEP, Logos reverse interlinear) | S | fejezetenkénti statikus adat; csak címkézett szövegnél | blueletterbible.org/tools/interlinear/tr/jhn/1/1-51/ ; stepweb.atlassian.net/wiki/display/SUG/Quick+overview ; FAB:27 |
| F2 | Párhuzamos fordítások oszlopokban (Bible Gateway, BibleHub 5-ig, e-Sword, STEP, Olive Tree) | K | fordításonként fejezetfájl, kliens-összefésülés; BibleHub verslapja ~42 fordítást mutat egymás alatt (S) | biblegateway.com/passage/?search=John+3%3A16&version=NASB;KJV;NIV;ESV;NKJV&interface=print ; biblehub.com/parallel/john/1.htm ; biblehub.com/john/3-16.htm ; e-sword.net/android/tutorial.htm |
| F3 | Szinkron görgetés (Logos link sets, Olive Tree Parallel) | S | JS a közös vers-horgonyra; a két oszlop szinkronjára nincs MDN-forrás, mérni kell; Logosnál helyi | logos.com/features/link-sets (kivonat) ; olivetree.com/blog/?p=47506 ; MDN Intersection_Observer_API |
| F4 | Szóra mutatás: gyors szókártya (Accordance Instant Details, e-Sword Strong-tooltip, STEP hover, BibleHub hover) | S | előre gyártott töredék; érintésen `@media (hover: none)` | accordancefiles1.com/helpfiles/AndroidMobile/Advanced/Content/Topics/04_Work/instant_details.htm ; e-sword.net/mac/help.htm ; MDN `@media/hover` |
| F5 | Strong-lexikonlap külön oldalon (BLB `/lexicon/g26/…`, BibleHub `/greek/26.htm`) | S | 14 347 szó-lap | blueletterbible.org/lexicon/g26/kjv/tr/0-1/ ; biblehub.com/greek/26.htm ; PRE „A” |
| F6 | Egy Strong összes előfordulása, lapozott konkordancia (BLB 116 előfordulás, BibleHub) | S | a szólap előre gyártott listája (KWIC szűrők K, M38) | blueletterbible.org/lexicon/g26/kjv/tr/0-1/ ; biblehub.com/greek/26.htm |
| F7 | Strong előfordulásainak kiemelése a szövegben (Accordance, STEP) | S | a fejezeten belül; a STEP-nél a kiemelés megvalósítása nem ell. | M31; stepbibleguide.blogspot.com/p/stepbible-interface.html |
| F8 | Kereszthivatkozás-panel / betűjelű jegyzetek (BLB, Bible Gateway, BibleHub, STEP) | S | előre gyártott blokk | biblegateway.com/passage/?search=John+3%3A16&version=NIV ; biblehub.com/john/3-16.htm |
| F9 | Hivatkozás-előnézet hoverre (Accordance, Logos, Olive Tree) | K | Károli csomag vagy a lapba tett célvers | accordancefiles1.com/helpfiles/Win13/content/topics/01_welcome_help/introduction_to_accordance.htm ; OFF:44 |
| F10 | Szöveges keresés (BLB `/search/search.cfm`, STEP `/rest/search/masterSearch/`, e-Sword Super Search) | A | online élő; offline FTS-index (K); a STEP szerver Java/Lucene | stepbible.org/rest/search/masterSearch/version=ESV%7Creference=Gen.1.1/?lang=en ; github.com/STEPBible/step ; e-sword.net/changes.html |
| F11 | Keresés-szűrők: könyv-/testamentum-tartomány (BibleHub NT/OT, e-Sword, Accordance) | K | az FTS-index könyvoszlopa; hogy a mi tervünk ezt tartalmazza-e, nem ell. | biblehub.com/tips.htm ; e-sword.net/android/tutorial.htm |
| F12 | Szabad morfológiai szűrés (BLB szófaj, igeidő, mód…; Accordance címkés keresés) | N | az adat megvan (`token_macula`), a szűrő előre nem gyártható; az ADATVAGYON nem tartalmazza (PRE); a token-index kliensméret nem mért | blueletterbible.org/help/index.cfm ; accordancebible.com/forums/topic/23635-search-help-in-hebrew/ |
| F13 | Szerkezeti keresés oszloponként (Accordance Construct) | N | héber szintaxis-adatbázis és szerveres/nagy kliensindex kell; nincs terv | accordancefiles1.com/helpfiles/OSX13/content/topics/06_braa/perform_a_simple_construct_search.htm |
| F14 | Keresési eredmény grafikonja (Accordance Analytics) | S | rögzített lekérdezésekre SVG (M37); tetszőleges keresésre nem | accordancefiles1.com/helpfiles/Win13/content/topics/01_welcome_help/introduction_to_accordance.htm |
| F15 | Passage/Resource/Exegetical Guide: egy igehelyre minden anyag (Logos, Olive Tree) | S | fejezet-kalauz (M28), vers-töredék; Logosnál egy szakasz internetet kér | logos.com/passage-guide ; help.olivetree.com/hc/en-us/articles/45629042819341-Android-Resource-Guide (kivonat) |
| F16 | Szó- és témalap (Logos Bible Word Study, Factbook; STEP lexikon, szófelhő) | S | szólap, motívumlap; a szófelhők mechanizmusa nem ell. | support.logos.com/hc/en-us/articles/360018172651 ; stepweb.atlassian.net/wiki/display/SUG/Quick+overview |
| F17 | Jegyzet (Bible Gateway fiókkal, e-Sword helyi, Logos felhő) | U | helyi tár + export; a Safari 7 nap után törölhet | e-sword.net/android/tutorial.htm ; biblegateway.com/plus/ ; OFF:160 |
| F18 | Kiemelés színnel, címkékkel (e-Sword, Olive Tree, BLB app) | U | `localStorage`/IndexedDB; az átfedő kiemelés tárolási alakját nem vizsgáltam | e-sword.net/changes.html ; olivetree.com/blog/?p=43361 |
| F19 | Könyvjelző, előzmény, olvasási hely (STEP süti, BLB app) | U | helyi tár | stepbibleguide.blogspot.com/p/personal.html (másodlagos) |
| F20 | Szinkron eszközök közt (Logos Faithlife, Accordance Dropbox, Olive Tree, Bible Gateway fiók) | A | a DT988 szerint 2. változat; fiók és szerver | community.logos.com/discussion/comment/1022386 (fórum) ; accordancefiles1.com/helpfiles/OSX13/content/topics/10_ref/prefs/syncing.htm ; OFF:134 |
| F21 | Jegyzet-export / biztonsági mentés (e-Sword „Backup User Files”) | U | `<a download>` blobból; a Safari-törlés miatt az egyetlen biztos mentés | e-sword.net/android/tutorial.htm ; MDN HTML/Reference/Elements/a |
| F22 | Szövegbeállítások: betű, méret, téma, Strong ki/be (BLB, Bible Gateway, YouVersion-minta v4) | U | `localStorage`; a BLB iOS-en nem működő méretszabályzója nem ell. | blueletterbible.org/kjv/jhn/3/16/s_1000016 ; biblegateway.com/plus/ |
| F23 | Offline használat (STEP asztali, Olive Tree, BLB CD) | K | service worker + Cache/IndexedDB, 6–25 MB; a STEP asztali a szervert (Tomcat) a gépre hozza | stepbible.org/downloads.jsp ; olivetree.com/blog/?p=43361 ; OFF:44, 228 |
| F24 | Olvasási terv, emlékeztető (Olive Tree, BLB, Bible Gateway) | U | a terv-adat statikus; a haladás helyi; a megvalósításukat nem vizsgáltam; **nincs tervünkben** | olivetree.com/blog/?p=47506 (kivonat) ; blueletterbible.org/ |
| F25 | Hang (BibleHub, Bible Gateway „Listen”) | N | hangadat nincs a tervben; nem ellenőriztem, van-e a repóban | biblehub.com/john/3-16.htm ; biblegateway.com/passage/?search=John+3%3A16&version=NIV |
| F26 | Memorizálás, kvíz (BibleHub) | N | nincs terv | biblehub.com/ |
| F27 | Idézési formátum, másolás forrással (BLB MLA/APA/SBL) | S | kliens-JS | blueletterbible.org/kjv/jhn/3/16/s_1000016 |
| F28 | Nyomtatási nézet (Bible Gateway `interface=print`) | S | `@media print` CSS | biblegateway.com/passage/?search=John+3%3A16&version=NASB;KJV;NIV;ESV;NKJV&interface=print |
| F29 | Fizetős réteg, fiók (Bible Gateway Plus, Logos) | A | jogosultság-jegy, szerveroldali kiadás (DT990, DT963–DT964) | biblegateway.com/plus/ ; OFF:67 |
| F30 | Hivatkozás-gyorskereső (igehely beírása) | K | a könyvlistából kliensben; a programokról forrás nincs (Logos, Olive Tree), a mi M4-ünk | M4 sor |

## 3. A tervezőtábla 122 kártyája (tartalmi blokkok, nem interaktív elemek)

Forrás: TT `kartyak.json` (122 kártya: 59 blokk, 40 lexikon-szakasz, 18 be nem kötött tábla, 5 bibliaválasztó; olvasva 2026-12-01).

| Csoport | Kártya | Kat. | Megjegyzés |
|---|---|---|---|
| vers.*, szo.*, szoveg.* blokkok | 59 − 4 − 1 = 54 | S | a verspanel és a szókártya töredékei |
| kereses.strong / szo / frazis / heber | 4 | A | online élő; offline Strong és magyar szó K; héber frázis N (M7) |
| szo.ebben | 1 | N | vers-kontextus (M22) |
| biblia.* | 5 | S | KJV licenc: szerkesztő |
| lex.* szakaszok | 40 | S | a kézi próza és a gépi szakasz is előre generált |
| t.* (be nem kötött) | 18 | S | az adat megvan; a bekötés döntés |

A fizetős határ a kártyák zömén **üres**: csak a BDB, a Thayer és a Strong–Károli kártyáin van kiinduló érték (TT globális kérdés 2). Hogy melyik blokk lesz „A” (szerveroldali kiadás), a szerkesztő tervezőtábla-kitöltésétől függ, ezért a kártyák besorolása itt a statikus alakra vonatkozik.

## 4. Szerver kell (A) — javaslattal

| Sor | Mi | Javaslat | Ki dönt |
|---|---|---|---|
| M6 | magyar szó → Strong-lista, találatlap | a mai `kereses.py` a vékony API-ban marad (DT990 már kimondja); offline FTS (K) | technikai |
| M15, X5, X6, M44, F29 | jogosultság-jegy, fizetős blokk kiadása, belépés, eszközleválasztás | a DT963–DT988 szerinti vékony API; a kliensoldali jegy-ellenőrzés nem védelem (a tartalom és a kulcs letölthető), a védelem a szerveroldali kiadás | technikai (a tartalom a szerkesztőé: DT985 eldöntve) |
| F20 | eszközök közti szinkron | a DT988 szerint nincs az első változatban; 2. változatban olvasási hely és könyvjelző | szerkesztő (eldöntve: DT988) |

## 5. Nincs megoldás (N) — javaslattal

| Sor | Mi | Javaslat | Ki dönt |
|---|---|---|---|
| M22, M23 | szókártya vers-kontextussal; BDB vers-jelölés | kis töredék vagy a verspanelből szűrés; K-megoldás (0,91 MB `bdb_vers_jelentes`); PRE „D3”, N259 | technikai |
| M7 | magyar és héber frázis | a mai végpont az API-ban; offline csak magyar frázis (FTS5), héber csak online | technikai; ha az offline hiányt jelezni kell: szerkesztő |
| F12 | szabad morfológiai szűrés (BLB, Accordance) | tervbe nincs; opció: előre gyártott lapok rögzített kombinációkra, kutatói réteg, szerveres szűrő | **szerkesztő** — eldöntve (DT-F990d): „Később, fizetősen” — kutatói rétegként, szerveren, a fizetős csomagban; most csak feljegyzés |
| F13 | szerkezeti keresés (Accordance Construct) | egyik meglévő tervbe sem fér | **szerkesztő** — eldöntve (DT-F990d): „Később, fizetősen” |
| F24 | olvasási terv | a terv-adat S, a haladás U | **szerkesztő** — eldöntve (DT-F990e): „Olvasási terv igen” — feljegyzésbe kerül későbbre |
| F25, F26 | hang, kvíz | nincs adat, nincs terv | **szerkesztő** — eldöntve (DT-F990e): a hang és a kvíz nem |

### Kliensindex, de a tervben nincs (K)

M35 (párhuzamos oszlopok és szinkron görgetés) és F2: megoldható, de nincs a blokk-jegyzékben és nincs költségbecslés. Eldöntve (DT-F990c): „Igen, később” — a blokk-jegyzékbe bekerül, de nem az első kiadásba; előtte költségbecslés (a v8 mockup Bible Gateway/Accordance mintájú). M38–M40 (KWIC): a szólaponkénti adat mérete mérésre vár.

## 6. Amit nem ellenőriztem, és ellentmondások

- Logos, Olive Tree súgólapok 403-at adtak; az ilyen sorok csak kivonatból valók. A Logos hover-előnézetre, az Olive Tree/e-Sword keresésére és szövegbeállítására nincs forrás.
- STEP: a hover-felugró és az előfordulás-keresés élő vagy kliensoldali volta nem ellenőrzött. BLB: a versszintű panelek AJAX-kérésének URL-jét nem néztem.
- A kétoszlopos szinkron görgetésre, a magyar Pagefind-stemmingre, a Pagefind héber/görög diakritika-kezelésére, a cross-document View Transitions böngészőverzióira nincs forrás; kísérlettel mérendő. A Pagefind héberre csak UI-fordítást ad, stemminget nem (pagefind.app/docs/multilingual/).
- A `localStorage` kvótája az MDN-en egyszer 5, másutt 10 MiB; `try/catch` kell (developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria).
- A CSS anchor positioning és a Navigation API nem mindenhol teljes (caniuse.com/css-anchor-positioning; Navigation API Safari 26.2+); a felugróknál tartalék kell, a History API az alap.
- Az sql.js-httpvfs csak `Accept-Ranges`/206-os statikus hoszton működik (github.com/phiresky/sql.js-httpvfs); a repó egyetlen terve sem használja, csak lehetőségként.
- A 250 MB-os verspanel- és 80 MB-os szókártya-összeg a mai kód becslése (OFF:209); a statikus gyártás ideje 15–50 ezer lapra nem mért (FAB:44).
- v1.js, v2.js, v8.js teljes kódját nem olvastam végig; a mockup-HTML-eket (4,8 MB) nem rendereltem újra.
- Az artifact-ok (DS, TT) olvasott állapota: DS verzió `1796117438-6a25`, TT `1795461118-131d`.
