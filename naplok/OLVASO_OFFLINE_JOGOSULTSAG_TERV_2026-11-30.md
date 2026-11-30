# Az olvasó offline elérése és a jogosultságok (előfizetés, megvett modulok) — terv mért adattal (2026-11-30)

*Készítette: az offline-terv sessionje (`claude-opus-5-5`), az integrátor megbízásából. A szerkesztő szava (2026-11-30): „Ez a legfontosabb. Ráadásul kezelnie kell az előfizetést, vagy a megvásárolt modulokat. Szerintem ez a legfontosabb , mert az egyik legnagyobb olvasói elvárás.” Ez terv és mérés, nem megvalósítás: kód, fiók, fizetési szolgáltató nincs benne. A mérések a 2. részben, a források a 3.-ban.*

*Kiindulás (nem nyitom újra): statikus mag + vékony API, nem SPA; a fizetős blokkot a szerver adja ki (`naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md`); a blokk-jegyzék adat (nézet × nyelv × mélység × jogosultság, „a jogosultság a mélység határa”); a Strong–Károli-párosítás ingyenes, a BDB és a Thayer az ingyenes rétegben rövidebb jelentéssel látszik (a szerkesztő, 2026-11-23); a megvett cikk vagy kötet önálló, nem függ az előfizetéstől (2026-11-05).*

**Rögzített döntés (DT963; a szerkesztő, 2026-11-30, az integrátoron át, szó szerint):** „30 napos mindenelőfizetés / auto megújul”. Vagyis egyetlen előfizetés van, amely mindent tartalmaz, 30 napos időszakkal, automatikus megújulással. A D3, a D6 és a D7 erre épül. **Második döntés (DT964; a szerkesztő, 2026-11-30, az integrátoron át, szó szerint):** „a modulok külön-külön is megvehetők - pél. BDB/Thayer - és a motívum cikkek is”. Vagyis az előfizetés mellett a BDB teljes, a Thayer teljes és a motívumcikkek egyenként is megvehetők; a kutatói apparátus csak az előfizetésben van.

## 0. Mi az alapszótár? (amit minden olvasó ingyen, net nélkül is lát egy szóra koppintva)

Az olvasó egy héber vagy görög szóra koppint, és egy kártyát kap. Az **alapszótár** a kártyának az a része, amely mindenkinek ingyenes, és az ingyenes letöltéssel (D1 (b)) offline is megvan. Mért lefedettség a teljes Strong-szótáron (héber 8 718, görög 5 629 szám) és zárójelben a bibliai szövegben ténylegesen előfordulókon (héber 8 557, görög 5 420); `naplok/OLVASO_OFFLINE_meres_alapszotar.tsv`.

| mező a kártyán | forrás | héber | görög | az alapszótárban? |
|---|---|---|---|---|
| szótő (héber/görög alak) | Strong-szótár | 100% | 100% | igen |
| kiejtés (magyaros) | Strong-szótár | 100% | 96,6% (99,9%) | igen |
| szófaj | Strong-szótár | 99,5% | 75,9% (77,6%) | igen |
| **alapjelentés** a kártya fejében (a mai olvasó tartalék-sorrendje, DT-F213a: magyar glossza → magyar BDB-fejsor → angol) | héber: a TBESH-glossza magyar fordítása; görög: a TBESG-glossza magyar fordítása, ennek híján az angol TBESG-glossza | **magyar 100%** | **magyar 4,8%** (269), angol 94,8%, semmi 0,5% (26) | igen |
| angol rövid jelentés | Strong-szótár | 99,7% | 100% | igen |
| BDB rövid jelentés (héber) | a tagolt BDB fejsora + a legfelső jelentéspontok rövidítve | magyar 92,8% (93,7%) | — | **javaslat: igen**, a szerkesztő 11-23-i szava szerint („a BDB az ingyenesben is megjelenik, rövidebb jelentéssel”) |
| Thayer rövid jelentés (görög) | a Thayer fejsora + a legfelső jelentéspontok rövidítve | — | **magyar 6,3%** (354), angol 96,4% | **javaslat: igen** (ugyanígy) — magyarul ma 354 szóra |
| előfordulás, Károli-alakok | Strong–Károli-párosítás | 100% | 100% | igen (a párosítás ingyenes, 11-23) |
| teljes BDB / Thayer, LSJ, UBS, tW, OSHL, LXX-híd | — | | | nem: modul vagy nyílt kiegészítő (D7) |

**Ami ebből az olvasónak következik:** héber szónál az ingyenes kártya magyarul szól (a glossza 100%, a rövid BDB 93%). Görög szónál ma **angolul**: a magyar alapjelentés 269 szóra, a magyar Thayer 354 szóra van meg; a többi kb. 5 300 szó rövid magyar jelentése a még el nem indított fordítás (N177, #24; pénzes döntés, az IRANY „Rád vár” sorában). Ezt a kártya jelölje („angol eredeti”), ahogy a hiányzó fordítás kezelésére a vélemény 3.2. pontja javasolja.

**A rövid jelentés** e mérésben: a szócikk fejsora és a legfelső szintű jelentéspontok, egyenként 120 karakterre vágva (hivatkozások, példák, alpontok nélkül). Ez mérési feltevés: a „rövid” mélység pontos tartalmát a blokk-tervezőtáblán a szerkesztő dönti el (ott ma üres).

**Mért méret (gzip):** fej + alapjelentés + angol rövid jelentés + magyar glossza 0,31 MB; rövid BDB magyarul 0,74 MB (8 090 szó); rövid Thayer angolul 0,39 MB (5 423 szó) → **az alapszótár együtt ≈ 1,44 MB**. (A 2.1 első változatában az `alap_szotar` csak a Strong-szótárat és a glosszát mérte, a rövid BDB/Thayer nélkül; ezt itt egyeztettem, az összegek már ezzel számolnak.)

## 1. Döntési pontok

Mindegyiknél: mit tapasztal az olvasó → javaslat → indok → alternatíva. A „Te döntesz” jelű pont a szerkesztőé; a többi technikai, azt a megvalósító session dönti el, ha nincs ellenvetés.

### D1. Mit visz magával az olvasó net nélkül? (három fokozat) — **Te döntesz**

**Eldöntve, a javaslat szerint** (DT-F0oa; a szerkesztő, 2026-11-30: „1-6 rendben”).

*Az olvasó szemével:* „Amit egyszer kinyitottam, az a vonaton is megnyílik. Ha akarom, egy gombbal letöltöm az egész Károlit a szókártyákkal. Ha előfizető vagyok, az előfizetés mélységét is.”

| fokozat | mit tartalmaz | kinek | mért méret (tömörítve) |
|---|---|---|---|
| **(a) automatikus** | az alkalmazás kerete + az utoljára olvasott fejezetek (javaslat: 50), a megnyitott szókártyák, verspanelek és cikkek | mindenkinek, belépés nélkül | egy mai fejezetlap átlag 80 KB nyersen, **12,8 KB** tömörítve; 50 fejezet ≈ 0,64 MB; egy szókártya ≈ 5,6 KB, egy verspanel ≈ 8,1 KB |
| **(b) választható letöltés** | Károli 1908 egészben vagy könyvenként, szónkénti Strong-párosítással; az alapszótár (0. rész); offline keresés (szó, Strong) | mindenkinek, ingyen | Károli + párosítás 2,2 MB; könyvenként 0,9 KB (2Ján) – 87 KB (Zsolt), medián 12 KB (csak szöveg); alapszótár 1,44 MB; keresőindex 1,6 + 1,1 MB → **együtt ≈ 6,3 MB** |
| **(c) előfizetői csomag** | amit az előfizetés ad: teljes BDB, teljes Thayer, motívumcikkek, kutatói apparátus, eredeti nyelvű szöveg; illetve a külön megvett modul vagy cikk (DT964) | előfizetőnek, ill. a modul vagy cikk vevőjének | teljes BDB (magyar + angol + vershez rendelés) 7,1 MB; Thayer (angol + magyar) 2,6 MB; 9 motívumcikk 0,37 MB; eredeti nyelvű szöveg 3,5 MB → **minden együtt ≈ 25 MB** adatként; előrenderelt kártyaként ≈ 95 MB (D2, 2.2) |

**Javaslat:** a három fokozat így, a (b) ingyenes. A teljes offline csomag kb. 25 MB tömörítve (adat alakban): egy telefon tárhelyének töredéke, mobilneten egy-két perc (2.3).
**Indok:** a tárhely nem korlát (2.3: minden mai böngésző a lemez 10–60%-át engedi egy oldalnak); a valódi kockázat a törlés (iOS) és a letöltési idő. A (b) ingyenessége illik a konszenzushoz (a Károli és az alapszótár ingyenes) és a 11-05-i döntéshez (a párosítás nyílt adat). Az offline Károli ingyenes letöltése nem rontja az előfizetést: a fizetős érték a mélység, nem a szöveg.
**Alternatíva:** (1) az offline letöltés maga is fizetős kényelem (a 11-05-i jegyzet még így írta: „fizetős: … offline csomag”). Ellene: a Károli és a párosítás nyílt (CC BY / közkincs), bárki jogszerűen összerakhatja (`naplok/kutatas_2026-10-27/jelentesek/Elofizetes_es_tamogatoi_modell.md` 112. sor), és a konszenzus szerint a közkincs szöveg fal mögé tétele rosszul fogadott. (2) Csak (a), letöltés nélkül (a külső vélemények „szűk PWA”-ja). Ellene: a szerkesztő szerint az offline „az egyik legnagyobb olvasói elvárás”, és a teljes csomag mérve kicsi.

### D2. Milyen alakban kerül a készülékre? — technikai, a megvalósítóé

*Az olvasó szemével:* nem látja; csak azt, hogy a letöltés gyors, és offline ugyanazt a kártyát kapja, mint online.

**Mért tény (2.2):** a mai olvasó minden blokkot egyszerre renderel. Egy szókártya átlag 22 KB nyersen, 5,6 KB tömörítve; az összes szókártya együtt ≈ **80 MB** tömörítve (héber 48, görög 32), ugyanaz adatként ≈ 23 MB: az előrenderelt HTML kb. 3,5-ször nagyobb. Az összes **verspanel** ≈ **250 MB** tömörítve (versenként 8 KB; a legnagyobb blokkok a héber szócsempe, a párosítás-táblázat, az eredeti szöveg, az LXX-csempe), holott a tartalmuk nagy része a szöveg- és tokencsomagokból (2.1, ≈ 7 MB) újraépíthető. A fejezetlapok együtt 15 MB.

**Javaslat:** (1) a **fejezetlap** és a **szókártya** offline is előrenderelt HTML-töredékként megy, de **blokkonként** (a blokk-jegyzék egy sora = egy töredék, `id`, nyelv, mélység, jogosultság, csomag mezőkkel), csomagonként és könyv- vagy Strong-tartományonként darabolva; a kliens nem renderel, csak összerak és szűr (mélység, jogosultság). Így egy renderelő marad (a generátor). A teljes szókártya-állomány ≈ 80 MB, ebből az ingyenes alapszótár töredékei kis rész (0. rész). (2) A **verspanel** offline csak az (a) fokozatban (amit megnyitott) és a Károli + párosítás blokkjával megy; a nehéz tábla-blokkok (csempe, morfológia, LXX-táblák) online maradnak (`offline=csak_online`, D7), amíg az első próba mást nem mutat.
**Indok:** egy renderelő, eltérő megjelenés kockázata nélkül; a 80 MB a tárhelyhez képest kicsi (2.3), a letöltési idő viszont 2 Mbit/s-on kb. 5 perc, ezért a csomag modulonként és darabonként tölthető. A verspanel 250 MB-ja nem fér a „néhány tíz MB” keretbe.
**Alternatíva:** nyers adat (TSV/SQLite) + kliensoldali sablon: a legkisebb (≈ 25 MB minden együtt, 2.1), a verspanel is offline mehetne, de két renderelő kell, az eltérő megjelenés kockázatával. Ha az első próbán a 80 MB letöltése soknak bizonyul, erre lehet váltani a szókártyánál.

### D3. Honnan tudja az olvasó gépe offline, mihez van joga? — **eldöntve** (30 napos, mindent tartalmazó, automatikusan megújuló előfizetés); **Te döntesz** a türelmi idő hosszáról

**A türelmi idő eldöntve, a javaslat szerint: 7 nap** (DT-F0ob; a szerkesztő, 2026-11-30: „1-6 rendben”).

*Az olvasó szemével:* „Előfizettem: harminc napig mindent látok, net nélkül is, és ha nem mondom le, magától megújul. Ha közben nem volt netem, az első kapcsolódáskor a gépem megtudja, hogy megújult.”

**Javaslat:** **aláírt, lejáratos jogosultság-jegy** (token). A szerver állítja ki belépéskor, és minden online induláskor csendben újat ad; a kliens a beépített nyilvános kulccsal ellenőrzi (Web Crypto `verify`, ECDSA P-256). Tartalma: fiók álnév-azonosítója, eszköz-azonosító, a jog fajtája (`elofizetes`, `probaido`, és modulonként vagy cikkenként `vasarlas`, DT964), a **30 napos időszak vége**, a jegy kiállítása és az **offline érvényesség vége = az időszak vége + türelmi idő** (javaslat: 7 nap).
- *Automatikus megújulás:* a szolgáltató a 30. napon terhel; a sikeres megújulás eseménye (D10) a jogosultság-táblában meghosszabbítja az időszakot. A gép ezt **az első online induláskor** kapja meg az új jegyben. Ha a gép az időszak végén és a türelmi időben végig offline, a fizetős réteg zárolódik (az adat megmarad), és a következő online induláskor, ha a megújulás megtörtént, letöltés nélkül újra nyílik.
- *Sikertelen terhelés:* a türelmi idő erre is szolgál (a szolgáltató újrapróbál); ha a türelmi idő végéig sincs sikeres terhelés, a jog `lejart`, a D6 szerint.
- *Próbaidő* (a 10-28-i jegyzet: 14 nap, kártya nélkül): ugyanez a jegy, `probaido` fajtával és rövidebb véggel, automatikus megújulás nélkül.
- *Megvett modul, cikk vagy kötet* (DT964): a jegyben vég nélkül áll a megvett kiadásra és annak javításaira; nem függ az előfizetéstől (11-05: „a megvett cikk/kötet önálló”). A kötet a jegyben a benne foglalt cikkek listájaként áll, így a cikk- és a kötetvétel ugyanazon a cikkszintű jogon fut.
**Indok:** a szerveroldali kiadás elve (fizetős blokk csak jogosultsággal) online így marad; offline a jegy a szerver „aláírt mondata” arról, mit adott ki, és meddig. Folyamatos net és titok a kliensen nem kell (csak nyilvános kulcs). A 30 napos időszakhoz igazított jegy azt is jelenti, hogy lemondás után legfeljebb az időszak végéig + türelmi időig olvasható offline, amit az olvasó amúgy is kifizetett. Az ECDSA P-256 a Web Crypto része (MDN); az Ed25519 is szerepel a `verify` leírásában, de a böngészős támogatását nem ellenőriztem, ezért **bizonytalan**, nem erre építek.
**Alternatíva (a türelmi időre):** 3 nap (szigorúbb, de egy hosszú hétvégi tábor kieshet) vagy 14 nap (kényelmesebb, de a sikertelen terhelés után két hétig ingyenes).

### D4. Mennyire védjük a letöltött fizetős tartalmat? — **Te döntesz**

**Eldöntve, a javaslat szerint** (DT-F0oc; a szerkesztő, 2026-11-30: „1-6 rendben”).

*Az olvasó szemével:* „A letöltött cikk az én eszközömön van; a lap lábában ott a fiókom azonosítója, és a feltételekben áll, hogy nem adhatom tovább.”

**Tény:** a letöltött tartalmat nem lehet tökéletesen védeni. Ha a kliens meg tudja jeleníteni, a visszafejtéshez szükséges kulcs is a kliensen van; a „nem exportálható” Web Crypto-kulcs csak az exportot (`exportKey`, `wrapKey`) tiltja, a használatot nem (MDN `CryptoKey.extractable`). Aki a fejlesztői eszközzel a megjelenített lapot menti, a titkosítást megkerüli.

**Javaslat (három réteg, titkosítás nélkül):**
1. **Szerveroldali kiadás:** a fizetős csomagot a szerver csak érvényes jegyre adja ki (online és letöltéskor); nyilvános URL-en, rejtett HTML-ben nincs fizetős szöveg (ezt a konszenzus már kimondta).
2. **Fiókhoz kötött jelölés (vízjel):** minden fizetős csomag fejlécében és a megjelenített lap lábában a fiók álnév-azonosítója és a letöltés ideje. Ha egy csomag kiszivárog, látszik, honnan.
3. **Licencfeltétel:** a felhasználási feltételek tiltják a továbbadást; a megsértés a fiók megszüntetésével jár.
**Indok:** a titkosítás itt sokba kerül (kulcskezelés, eszközönkénti újracsomagolás vagy kulcscsere, lassabb mobil-megnyitás, hibakeresés), és a fenti tény miatt csak az alkalmi másolást nehezíti, amit a vízjel és a feltétel is visszatart. Ezen felül: a BY-SA licencű források (LSJ, SDBH, SDGNT, UBS DBH/DNTG, tW; `licencek` tábla) **nem tehetők technikai korlátozás mögé** (DT-F86c javaslata; jogi megerősítése a DT-F33j jogászi kérdés része). A titkosítás tehát csak a zárt saját rétegre (javított BDB, magyar Thayer, motívumcikkek) állhatna, ami külön csomagolást kívánna amúgy is.
**Alternatíva:** az F86 DT-F86b javaslata: titkosított gyorsítótár, nem exportálható kulcs, bérleti idő, előfizetőnkénti vízjel. A vízjel és a bérleti idő (D3 jegy) e terv része is; csak a titkosítás marad ki. Ha a szerkesztő a titkosítást kéri, a 2.5 szerint beilleszthető a zárt rétegre, a BY-SA réteget nem érintve.

### D5. Hány eszközön lehet offline? — **Te döntesz**

**Eldöntve, a javaslat szerint: 3 eszköz** (DT-F0od; a szerkesztő, 2026-11-30: „1-6 rendben”).

**Javaslat:** fiókonként **3 eszköz** egyidejűleg tart offline fizetős csomagot; a negyediknél az olvasó a fiókjában leválaszt egyet (önkiszolgáló, nincs ügyfélszolgálat). Online olvasásra nincs eszközkorlát.
**Indok:** a jellemző olvasó telefon + tablet/laptop + asztali gép; a korlát a fiókmegosztást fékezi, az önkiszolgáló leválasztás a gépcserét nem bünteti. Az eszköz-azonosító a telepítéskor generált véletlen azonosító (nem ujjlenyomat, nincs személyes adat).
**Alternatíva:** 2 eszköz (szigorúbb), vagy korlát nélkül, csak vízjellel (egyszerűbb, a megosztás ellen gyengébb).

### D6. Mi történik lejáratkor a letöltött fizetős tartalommal? — **Te döntesz**

**Eldöntve, a javaslat szerint** (DT-F0oe; a szerkesztő, 2026-11-30: „1-6 rendben”).

*Az olvasó szemével:* „Lemondtam (vagy nem sikerült a terhelés). A kifizetett 30 nap végéig minden megy; utána a Károli, az alapszótár és a keresés marad, az előfizetéses mélység lezárul, és a gép szól, hogy a letöltött előfizetői csomag 30 nap múlva törlődik, hacsak újra elő nem fizetek.”

**Javaslat:** lemondáskor a jog a folyó 30 napos időszak végéig él (nincs azonnali levágás, nincs időarányos visszatérítés a jogosultság oldalán; a pénzügyi szabály nem e terv tárgya). Lejáratkor (időszak vége + türelmi idő, D3) az előfizetői csomag **zárolódik** (nem jelenik meg), de **30 napig a gépen marad**; újra-előfizetéskor azonnal, letöltés nélkül nyílik. 30 nap után a kliens törli. Az ingyenes réteg sosem zárolódik; a megvett modul, cikk vagy kötet sem (DT964): ezek lemondás után is nyílnak.
**Indok:** a megújítás így kényelmes (nincs újraletöltés), és a zárolt csomag a vízjel és a feltétel miatt nem nagyobb kockázat, mint bármely letöltött tartalom. Ez a DT-F86g javaslatának pontosítása (ott a türelmi idő hossza és a törlés ideje nyitott volt).
**Alternatíva:** azonnali törlés lejáratkor (a DT-F86g egyik változata): egyszerűbb, de újrakezdéskor újra le kell tölteni.

### D7. Milyen csomagokra bomlik a tartalom, és hogyan látszik ez a tervezőtáblán? — eldöntve: minden az előfizetésben (DT963), és mellette a BDB, a Thayer és a motívumcikkek külön is megvehetők (DT964)

**Javasolt csomag-egységek** (a 2026-10-28-i és 11-23-i döntésekből és a 11-30-i „mindenelőfizetésből”, a mért méretekkel). Az előfizetés **mindent** tartalmaz, ami nem ingyenes. A csomag-egységek a letöltés, a frissítés és a licenc darabolását adják, és ugyanezek a megvehető egységek (DT964).

| csomag | tartalom (blokkok) | ingyenes | előfizetésben | megvehető külön? | offline-fokozat | méret (gzip) | licenc-korlát |
|---|---|---|---|---|---|---|---|
| **Alap** | Károli 1908, modernizált Károli, Strong–Károli-párosítás, az alapszótár (0. rész), navigáció, keresés | igen | igen | — | (a) + (b) | 6,3 MB (+1,35 MB a modern Károli) | közkincs / CC BY: nyílt |
| **BDB teljes** | a tagolt magyar BDB, az angol forrásszöveg, a vershez rendelt jelentés | rövid mélységig (0. rész) | igen | **igen** (DT964) | (c) | 7,1 MB | a javított BDB-réteg zárt adat (2026-11-14), zárható |
| **Thayer teljes** | a magyar Thayer (354 szó kész), az angol forrásszöveg | rövid mélységig | igen | **igen** (DT964) | (c) | 2,6 MB | közkincs + saját fordítás: zárható |
| **Motívumcikk** és **motívumkötet** (pl. Genezis I., 8–10 motívum) | a motívumcikkek teljes mélysége | a kivonat (DT-F86a) | igen | **igen, cikkenként és kötetként is** (DT964; 11-05: a megvett cikk vagy kötet önálló; a 10-28-i terv kötetára ~21 990 Ft), örök a megvett kiadásra | (c), cikkenként darabolva | ≈ 41 KB / cikk (9 cikk 0,37 MB) | saját próza: zárható |
| **Kutatói apparátus** | mély blokkok a vers- és szónézetben (LXX-híd, hatástörténet, kereszthivatkozás-gráf részletei, ★ leletek, kizárások) | nem | igen | nem (csak előfizetés; DT964 nem említi) | (c), a nehéz verspanel-blokkok `csak_online` (D2) | a blokk-jegyzék végleges listájától függ (2.2) | vegyes: a blokkonkénti licenc dönti |
| **Eredeti nyelvű szöveg** | héber és görög szöveg Strong-számmal és kiejtéssel | nyitott | igen | nem | (b) vagy (c) | 3,5 MB | CC BY: nyílt, nem zárható kizárólagosan |
| **Nyílt kiegészítő** | LSJ, UBS DBH/DNTG, SDBH/SDGNT, tW | igen (vagy kimarad) | igen | nem | (b) | LSJ 3,2 MB + UBS 1,2 MB | **BY-SA: nem zárható** (DT-F86c) |

**Miért fér el mindkét vételi mód (DT964):** a jog cikkszintű (`jogosultsag.modul` = `cikk:<ID>`, `bdb`, `thayer`); a kötet a vételkor a benne foglalt cikkek jogaivá bomlik, ezért a cikk- és a kötetvétel, valamint az előfizetés ugyanazt a csomagot nyitja, kétszeres letöltés nélkül. Ami e terven kívül marad és a szerkesztőé: az árak, és hogy a már megvett cikk ára beszámít-e a kötetébe (a 10-28-i „a befizetett díj beszámít” elv kiterjesztése).

**A tervezőtáblán** (a 2026-11-23-i blokk-tervezőtábla `jog` mezője ma: `ingyenes`, `elofizeto`, `modul`, `modul_hatar`, értékük a mélységi fokozat) két új mezőt javaslok kártyánként:
- `offline`: `auto` (a megnyitott lappal együtt gyorsítótárazódik) | `letoltheto` (a (b) csomagban) | `modulcsomag` (a (c) csomagban, a `modul` szerint) | `csak_online` (soha nem kerül a készülékre; pl. licenc miatt, vagy mert élő lekérdezés);
- `csomag`: a csomag azonosítója (pl. `alap`, `bdb`, `thayer`, `kotet-genezis-1`, `kutatoi`, `nyilt-bysa`).
A szabály: egy blokk offline-fokozata nem lehet „lazább”, mint a jogosultsága (`modul`-os blokk nem lehet `letoltheto`), és BY-SA licencű blokk nem lehet `modulcsomag`. Ezt gépi kapu ellenőrzi a jegyzéken (a licenc a `licencek` táblából jön).
**Alternatíva (a csomag-egységekre):** az előfizetés egyetlen letöltendő csomag. Egyszerűbb, de egy hibajavítás az egészet újratölti (D9 ezt darabolással kerüli), és a BY-SA rész nem válik el a zárt résztől (DT-F86c).

### D8. Kell-e szinkron az első változatba (olvasási hely, könyvjelző, jegyzet)? — **Te döntesz**

**Eldöntve, a javaslat szerint** (DT-F0of; a szerkesztő, 2026-11-30: „1-6 rendben”).

**Javaslat:** **az első változatban nincs szinkron**: az olvasási hely és a könyvjelző a készüléken marad (helyi tár). A második változatban belépett olvasónak az olvasási hely és a könyvjelző szinkronizál (kicsi adat, az utolsó írás nyer). Jegyzet csak igazolt olvasói igény után (a három külső vélemény közül kettő így javasolta).
**Indok:** a szinkronhoz fiók kell az ingyenes olvasónak is, ez adatvédelmi és üzemeltetési teher; az offline olvasás szinkron nélkül teljes értékű. A jogosultság-jegy (D3) a fiókot már kezeli, így a 2. változat szinkronja erre épülhet.
**Alternatíva:** szinkron az elejétől, a fizetős fiókoknak (a Grok-vélemény szerint a szinkron fizetős érték is lehet).

### D9. Hogyan frissül a letöltött tartalom? — technikai, a megvalósítóé

**Javaslat:** a csomag verziója = a generátor **kiadása** (a kiadás egy tag; minden csomag manifestje: `csomag`, `verzio`, `elozo_verzio`, darabonként `sha256` és méret, `licenc`, `jog`, proveniencia). A csomag darabokból áll (Károli: könyvenként; szókártya: Strong-tartományonként; cikk: cikkenként). Frissítéskor a kliens a manifestet tölti le, és **csak a megváltozott hash-ű darabokat**. Bájtszintű delta (bsdiff és társai) nem kell.
**Indok:** mért méretek mellett (egy könyv szövege medián 12 KB, egy cikk ≈ 41 KB tömörítve, a teljes csomag ≈ 25 MB) a darab-szintű csere a változások zömét néhány száz KB-ból hozza; egy helyesírási javítás a teljes csomag helyett egy könyvet cserél. A darab-hash determinisztikus generátort kíván (a 218c generátor eleve hash-kapus). Az F86 eseménycsatornája (merge-enkénti delta) ettől külön marad: az a projekt történéseit mutatja, nem az olvasói tartalmat.
**Alternatíva:** (1) mindig teljes csomag: egyszerűbb, de minden kiadás 5–25 MB letöltés. (2) Delta-lánc (DT-F86b/F86e minta): a lánc megszakadásakor úgyis teljes csomag kell; a darabolás ezt eleve kiváltja.

### D10. Fizetés → jogosultság: a felület (szolgáltató nélkül) — technikai, a megvalósítóé

**Javaslat:** a kliens soha nem a fizetési szolgáltatótól tudja a jogát, csak a saját jogosultság-végpontunktól (a D3 jegyből). A szolgáltató felől egy **adapter** fogadja a webhookot, és normalizált eseménnyé alakítja:

```
esemeny(esemeny_id EGYEDI, szolgaltato, tipus, fiok, termek, idoszak_vege, osszeg_ft, ts, nyers_hash)
  tipus ∈ {vasarlas, elofizetes_indul, elofizetes_megujul, terheles_sikertelen, elofizetes_lemondva, elofizetes_lejar,
           visszaterites, vitatott, probaido_indul}
jogosultsag(fiok, modul, fajta ∈ {elofizetes, vasarlas, probaido, intezmenyi}, kiadas_tol, ervenyes_ig (üres = örök),
            forras_esemeny, allapot ∈ {aktiv, lemondva_a_vegeig, lejart, visszavont})
eszkoz(fiok, eszkoz_id, elso_ts, utolso_ts, aktiv)
```
Előfizetésnél a `modul` értéke `minden` (DT963). Szabályok: az esemény idempotens (`esemeny_id` egyszer), a webhook aláírását az adapter ellenőrzi, a `jogosultsag` csak eseményből változik (kézi módosítás is esemény, `szolgaltato=kezi`), visszatérítés és vitatott fizetés `visszavont` (a következő jegymegújítás már nem tartalmazza). A modul-azonosító ugyanaz, mint a tervezőtábla `csomag` mezője (D7), így a jegyzék, a jog és a csomag egy kulcson fut. Az intézményi licenc (EISZ-típus, a 10-27-i jelentés) ugyanebbe a táblába fér (`fajta=intezmenyi`).
**Indok:** a szolgáltató cserélhető (SimplePay, Barion, Stripe, App Store), a kliens és a csomag-kiadás nem változik. Számlázás és pénz e menetben nincs.

### Ami a megvalósításhoz kell még (nem döntés, ismert kockázat)
- **iOS-törlés:** a WebKit 2020-as szabálya szerint a Safari a szkriptből írt tárat (IndexedDB, Cache Storage, service worker) 7 napnyi Safari-használat után törli, ha az olvasó közben nem lépett kapcsolatba az oldallal; a főképernyőre tett webalkalmazásnak saját napszámlálója van. A 2023-as WebKit-írás a 7 napot nem ismétli, de az LRU-törlést igen; tartós (persistent) módot a Safari 17 heurisztikával ad, például főképernyős alkalmazásnak. **Következmény:** a (b) és (c) letöltésnél az olvasót a főképernyőre telepítésre kell terelni, a kliens kérjen `navigator.storage.persist()`-et, és minden induláskor ellenőrizze, megvan-e a csomag (ha nincs: „A letöltött tartalmat a böngésző törölte, letöltöm újra?”). Csendes offline-hiba nem lehet (Grok-vélemény: „»elmentettem« állapot, ami net nélkül üres”).
- **Az első offline próba** (a megvalósítás első lépése, nem e menet része): service worker egy fejezetre és egy szókártyára, iOS Safari főképernyőn és Android Chrome-on, a 7 napos szabály élő ellenőrzésével.

## 2. Mérések

Proveniencia minden sorhoz a TSV-kben. Adatforrás: a fő checkout `pardes.db`-je (építés: 2026-11-22T17:57:40Z), csak olvasva; a lapok a mai olvasó kódjával (`origin/main` 158af1df), `kereskedelmi` kiadásban, a legmagasabb hozzáférési szinten (minden blokk) renderelve.

### 2.1 Adatcsomagok tömör alakban (`naplok/OLVASO_OFFLINE_meres_adat.py` → `naplok/OLVASO_OFFLINE_meres_adat.tsv`)

| csomag | nyers | gzip -9 | xz -9 |
|---|---|---|---|
| Károli 1908 szöveg (31 158 vers) | 4,35 MB | **1,45 MB** | 1,11 MB |
| Károli + szónkénti Strong (a szöveg helyett) | 7,64 MB | **2,20 MB** | 1,51 MB |
| modernizált Károli | 4,15 MB | 1,35 MB | 1,03 MB |
| eredeti nyelvű szöveg, héber (alak, Strong, kiejtés) | 11,16 MB | 2,68 MB | 1,29 MB |
| eredeti nyelvű szöveg, görög | 3,54 MB | 0,85 MB | 0,44 MB |
| alap szótár (Strong-szótár + magyar glossza, 14 347 szó) | 0,93 MB | **0,31 MB** | 0,24 MB |
| BDB angol szakaszok | 7,79 MB | 3,00 MB | 2,19 MB |
| BDB magyar szakaszok | 8,43 MB | 3,16 MB | 2,29 MB |
| BDB vershez rendelt jelentés | 4,33 MB | 0,91 MB | 0,69 MB |
| Thayer angol szakaszok | 5,29 MB | 1,97 MB | 1,37 MB |
| Thayer magyar | 1,74 MB | 0,62 MB | 0,46 MB |
| LSJ (BY-SA) | 8,19 MB | 3,23 MB | 2,23 MB |
| UBS DBH + DNTG (BY-SA) | 4,87 MB | 1,17 MB | 0,70 MB |
| motívumcikkek (9 `_TUDOMANYOS`, a repó mai állapota) | 1,48 MB | **0,37 MB** | 0,23 MB |
| — ebből a legnagyobb: HAMART-001 | 0,49 MB | 0,11 MB | 0,08 MB |
| igeszakasz-tanulmányok (24) | 0,61 MB | 0,20 MB | 0,16 MB |
| keresőindex: FTS5 a Károlira, csak index | 2,54 MB | **1,59 MB** | 1,35 MB |
| keresőindex: FTS5 a szöveggel együtt | 7,13 MB | 3,29 MB | 2,63 MB |
| keresőindex: Strong → versek | 2,67 MB | **1,09 MB** | 0,67 MB |
| *összevetés: a teljes `pardes.db`* | *1 180 MB* | | |

Könyvenként (Károli szöveg, gzip): legkisebb 2Ján 0,9 KB, medián 12 KB, legnagyobb Zsolt 87 KB; Ruth 5,5 KB, Mk 30 KB, Ján 37 KB, Mt 47 KB.

A táblázat `alap szótár` sora csak a Strong-szótár és a magyar glossza; az alapszótár a 0. rész szerint ehhez még a rövid BDB (magyar, 0,74 MB) és a rövid Thayer (angol, 0,39 MB) jelentését veszi, együtt 1,44 MB (`naplok/OLVASO_OFFLINE_meres_alapszotar.tsv`).

**Összegek (gzip, számítás):** ingyenes (b) csomag = Károli + párosítás 2,20 + alapszótár 1,44 + FTS-index 1,59 + Strong-index 1,09 = **6,32 MB** (a modern Károlival 7,7 MB). Minden együtt = (b) 6,32 + eredeti szöveg 3,53 + BDB 7,07 + Thayer 2,59 + LSJ 3,23 + UBS 1,17 + cikkek és tanulmányok 0,57 = **≈ 24,5 MB**; a kutatói apparátus blokkjaival kerekítve **≈ 25 MB** (adat alakban; előrenderelt HTML-ként a szókártyák 80 MB-ja és a fejezetlapok 15 MB-ja miatt ≈ 95 MB, D2).

A brotli (a webes kiszolgálás szokásos tömörítése) nincs telepítve a gépen, ezért nem mértem; az xz -9 a felső becslés helyett áll. A tömör alak egy lehetséges formátum (soronként egy vers vagy szócikk), nem specifikáció.

### 2.2 A mai olvasó renderelt lapjai (`naplok/OLVASO_OFFLINE_meres_lapok.py` → `naplok/OLVASO_OFFLINE_meres_lapok.tsv`)

A mai olvasó kódjával (`oldalak.OldalGyar`, WSL venv, a WSL-natív `pardes.db`, azonos építés), `kereskedelmi` kiadásban, minden blokk látható szinten. Szókártya és verspanel: seedelt minta (seed 20261130), 300 darab, a teljes állományra felszorozva (**becslés**, nem teljes renderelés).

| mi | darab | nyers | gzip -9 | megjegyzés |
|---|---|---|---|---|
| fejezetlap (alapréteg, az egész Biblia) | 1 189 | 94,7 MB (átlag 80 KB) | **15,2 MB** (átlag 12,8 KB) | könyvenként egy csomagban gzip: 14,7 MB; 1Móz 0,65 MB, Zsolt 1,56 MB, Ján 0,29 MB, Ruth 0,05 MB |
| szókártya, héber | 300 minta / 8 718 | átlag 22,3 KB | átlag 5,6 KB → **≈ 48 MB** összesen | a legnagyobb blokk a tagolt BDB (`szo.bdb_apparatus`, a nyers HTML 45%-a), utána tW, UBS DBH, TBESH, Károli-alakok |
| szókártya, görög | 299 minta / 5 629 | átlag 19,6 KB | átlag 5,6 KB → **≈ 32 MB** összesen | a legnagyobb a magyar Thayer-blokk (`szo.magyar_gorog`, 23%), utána LSJ, ÚSZ-előfordulás, tW, Thayer angol |
| verspanel (minden fül) | 300 minta / 31 158 | átlag 55,5 KB | átlag 8,1 KB → **≈ 250 MB** összesen | a legnagyobb blokkok: héber szócsempe 16%, párosítás-táblázat 14%, eredeti szöveg 10%, LXX-csempe 7%, MACULA-morfológia 7% |
| igeszakasz-tanulmány lap | 24 | 16–60 KB | 6–20 KB | |

Az alapszótár blokkjai (Strong-szótár, TBESH/TBESG, előfordulás, Károli-alakok) a héber kártyán együtt átlag ≈ 4,2 KB nyers; a többi a mélyebb blokkoké. A teljes blokkonkénti bontás a TSV-ben.

**Az alapszótár mérése** (`naplok/OLVASO_OFFLINE_meres_alapszotar.py` → `.tsv`): a 0. rész táblázata. A kártyafej alapjelentését a mai olvasó saját függvénye (`blokkok.alapjelentes`) adta minden Strong-számra, tehát az arány az, amit az olvasó ma mutat.

### 2.3 Böngészős tárhely (elsődleges források, 2026-11-30-án olvasva)

| böngésző | egy oldal (origin) kerete | törlés | tartós mód |
|---|---|---|---|
| Chrome / Chromium (asztal, Android) | a lemez 60%-a, best-effort és persistent módban is; a böngésző összesen 80% [MDN] | tárhelyhiánykor LRU, origin egészben [MDN] | `persist()` prompt nélkül, a felhasználó oldalhasználata alapján [MDN] |
| Firefox | best-effort: a lemez 10%-a vagy 10 GiB (a kisebb); persistent: 50%, legfeljebb 8 TiB [MDN] | LRU tárhelyhiánykor [MDN] | `persist()` felugró engedélykéréssel [MDN] |
| Safari 17+ (macOS 14, iOS 17) böngészőben | a lemez kb. 60%-a; összesen 80% [WebKit 2023, MDN] | túllépéskor, tárhelyhiánykor vagy ha az oldalt egy ideje nem használták, LRU [WebKit 2023]; a 7 napos szabály: szkriptből írt tár (IndexedDB, Cache, service worker, localStorage) törlése 7 nap Safari-használat után, ha nem volt interakció [WebKit 2020; MDN] | Safari 17-től `persist()`; heurisztika, pl. főképernyős alkalmazás [WebKit 2023]; persistent mód: „kizárható” a törlésből, nem garancia |
| iOS főképernyős webalkalmazás | ugyanaz, mint a böngészőben [WebKit 2023; MDN] | saját napszámláló, „nem várjuk, hogy az első fél adatai törlődjenek” [WebKit 2020] | a heurisztika kedvez neki [WebKit 2023] |
| iOS más böngészők (Chrome iOS-en) | WebKit-szabály; az EU-ban iOS 17.4-től saját motor szabálya is lehet [MDN] | | |

A Cache Storage, az IndexedDB és az OPFS **közös** origin-keretből gazdálkodik; túllépéskor `QuotaExceededError` [MDN]. A `localStorage` külön, 5 MiB [MDN]. A `navigator.storage.estimate()` becslést ad, nem pontos értéket [MDN].

**Következtetés (számítás):** a 25 MB-os teljes csomag egy 64 GB-os telefonon a 60%-os keret kb. 0,07%-a; a keret nem korlát. A kockázat a Safari törlése (D1, „Ami a megvalósításhoz kell”). Letöltési idő (számítás, nem mérés): 25 MB 10 Mbit/s-on ≈ 20 s, 2 Mbit/s-on ≈ 100 s; az ingyenes 6,3 MB 2 Mbit/s-on ≈ 25 s; az előrenderelt 95 MB 2 Mbit/s-on ≈ 6,5 perc, 10 Mbit/s-on ≈ 76 s. **Bizonytalan:** a web.dev cikk (dátum nélkül) régebbi Safari-számokat (kb. 1 GB, 200 MB-os engedélykérés) és külön iOS-tárolót a telepített PWA-nak említ; ezeket a 2023-as WebKit-írás felülírja, nem építek rájuk. A 7 napos szabály Safari 17+ alatti érvényét egyik forrás sem mondja ki újra: élő próbával kell igazolni (1. rész vége).

### 2.4 Web Crypto (D3, D4)
- `CryptoKey.extractable`: hamis értéknél az `exportKey()` és a `wrapKey()` kivételt dob; a kulcs használatáról (pl. visszafejtés ugyanazon az originen) a lap nem szól — vagyis a nem exportálható kulcs a használatot nem tiltja [MDN].
- `SubtleCrypto.verify()`: ugyanazokat az algoritmusokat támogatja, mint a `sign()`, köztük az ECDSA és az Ed25519 [MDN]; a böngészőnkénti Ed25519-támogatást nem ellenőriztem (**bizonytalan**).
- Hogy a `CryptoKey` IndexedDB-be menthető-e (structured clone), az MDN `CryptoKey` lapja nem mondja ki; a D4 javaslata nem épít rá.

### 2.5 Ha mégis titkosítás kell (a D4 alternatívája)
A zárt saját réteget (javított BDB, magyar Thayer, motívumcikkek: ≈ 10 MB gzip) csomagonként AES-GCM-mel, eszközönként kiadott, nem exportálható kulccsal lehetne titkosítani; a BY-SA csomag és az ingyenes réteg titkosítatlan marad. Ára: kulcskiadó végpont, eszközönkénti kulcscsere, megnyitáskor visszafejtés. A védelmi nyereség a 2.4 első pontja miatt kicsi.

## 3. Források
- [MDN] Storage quotas and eviction criteria — https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria (a lap utolsó módosítása 2026-01-05); StorageManager.persist() — https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/persist; CryptoKey.extractable — https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/extractable; SubtleCrypto.verify() — https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/verify
- [WebKit 2023] Updates to Storage Policy, 2023-08-10 — https://webkit.org/blog/14403/updates-to-storage-policy/
- [WebKit 2020] Full Third-Party Cookie Blocking and More, 2020-03-24 — https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/
- web.dev: Storage for the web — https://web.dev/articles/storage-for-the-web (dátum nélkül; csak a bizonytalan pontnál idézve)
- Repó: `naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md`, `naplok/OLVASO_ARCHITEKTURA_kulso_valaszok_2026-11-26.md`, `F86_ELOFIZETES_FEED_BRIEF.md` (DT-F86a–g, N-F86c), `naplok/kutatas_2026-10-27/jelentesek/Elofizetes_es_tamogatoi_modell.md`, `eszkozok/olvaso_szerver/konfig/hozzaferes.toml`, a `pardes.db` `licencek` táblája; a blokk-tervezőtábla (2026-11-23, a `jog` mező); a szerkesztő korábbi döntései (2026-10-28, 11-05, 11-14, 11-23) a memória-archívumból.

*Proveniencia (a dokumentum egészére): scope=offline- és jogosultságterv, mérés a pardes.db-n és a mai olvasón | forras=pardes.db (epites_ts=2026-11-22T17:57:40Z), origin/main 158af1df, MDN/WebKit (fent) | ts=2026-11-30*
