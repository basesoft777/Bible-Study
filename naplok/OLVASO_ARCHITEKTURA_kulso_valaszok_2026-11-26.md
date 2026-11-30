# Olvasói architektúra — a külső modellek teljes válaszai (2026-11-26)

## 1. GPT-6 Sol (OpenAI)

## 1. Trendek: mit érdemes figyelembe venni?

**Jelölés:** **[Tény]** ismert termékfunkció; **[Tapasztalat]** általános terméktervezési minta; **[Feltevés]** Biblialexre vonatkozó, mérendő várakozás. Nincs előttem megbízható, friss 2025–2026-os használati vagy fizetési adat; az alábbiak **nem piaci részesedési állítások**.

- **Mobilon olvasás, asztali gépen mély munka.** A YouVersion és a Dwell mobilközpontú olvasási, illetve hallgatási élményt kínál; a Logos, az Accordance és a STEPBible összetettebb tanulmányozási munkafolyamatokat is támogat. **[Tény]** A Biblialexben valószínűleg mobilon indul sok versolvasás, míg a hosszú motívumcikkek és összevetések nagyobb képernyőn kényelmesebbek. **[Feltevés]**
- **Azonnali szöveg, választható mélység.** A gyors betöltés, a tiszta tipográfia és a fokozatosan megnyitható részletek általában jobb belépést adnak, mint az egyszerre megjelenített összes apparátus. **[Tapasztalat]** Az interlineáris és Strong-adatok értékesek a tanulmányozáshoz, de ne legyenek az alapértelmezett versnézet részei. **[Tapasztalat]**
- **Keresés és átjárhatóság.** A vers-, szó- és témakeresés, valamint a stabil hivatkozások alapvetőek egy lexikonolvasóban. **[Tapasztalat]** A Blue Letter Bible és a STEPBible szöveghez kötött nyelvi eszközei jól mutatják e munkamód jelentőségét; ez nem bizonyítja, hogy minden olvasó ilyen részletességet kér. **[Tény]**
- **Offline, jegyzet, hang.** A letöltött olvasás, kiemelés és jegyzetelés több bibliaalkalmazásban létező funkció. **[Tény]** Hogy a Biblialex magyar célközönsége ezeket a tudományos apparátusnál előbbre sorolja-e, nem tudjuk. **[Feltevés]** A hang hasznos lehet, de jogi, előállítási és üzemeltetési költsége miatt nem következik belőle első körös fejlesztés.
- **MI és közösség.** A természetes nyelvű kérdezés vonzó belépési pont lehet, ám egy tudományos lexikonnál a pontatlan, forrás nélküli válasz különösen káros. **[Tapasztalat]** A közösségi funkciók értéke itt bizonytalan; moderációs terhük biztosan van. **[Feltevés/Tapasztalat]**
- **Előfizetés.** A fizetős tanulmányozó eszközök léteznek, de ebből nem vezethető le a Biblialex fizetési hajlandósága vagy az optimális ár. **[Tény]** Ezt olvasói teszttel kell ellenőrizni.

## 2. Javasolt olvasói architektúra

**Egy gyors, reszponzív, szerveroldalon vagy építéskor renderelt HTML-olvasót javaslok, kevés kliensoldali JavaScripttel — nem teljes SPA-t.** Így a fejezet, vers, szó és cikk közvetlen URL-ről megnyílik, keresőmotorral és megosztott hivatkozással is működik, az olvasás pedig nem vár egy nagy kliensalkalmazás indulására. A meglévő Python-generátor és SQLite erre jó kiindulás.

- **Tartalomkiszolgálás:** a ritkán változó, nyilvános fejezeteket, szólapokat és cikkrészeket építési folyamatban készítsétek elő HTML-ként; statikus kiszolgálással és gyorsítótárral adjátok ki. A drága lekérdezéseket az építési időbe vigyétek át. Kis API maradjon a kereséshez, a bejelentkezéshez és a személyes adatokhoz. A mostani 1–3 másodperces első megnyitást előbb mérjétek szét adatbázis-, sablon- és hálózati időre.
- **Blokk-jegyzék:** ne gyártsatok külön oldalt a nézet × nyelv × mélység × jogosultság minden kombinációjára. Legyen egy verziózott tartalommodell stabil blokkazonosítóval és sorrenddel; a blokkon legyen nézethez tartozás, nyelv, minimális mélység és hozzáférési szabály. A három mélység **olvasói beállítás**, nem három egymástól elszakadó tartalomváltozat. A díjmentes tartalom legyen jól használható önmagában; az előfizetés bővítsen, ne szakítsa meg a vers olvasását.
- **Jogosultság és fizetés:** a fizetős teljes szöveget **ne** küldjétek le elrejtett HTML-ben vagy nyilvános JSON-ban. A védett blokkokat szerver ellenőrizze, és csak jogosult felhasználónak adja ki; a fizetés kezelését külső szolgáltatóra bízzátok. A fizetős határ helyét termékteszt döntse el. A szótári és fordítási adatok közzétételi jogait a csomagok kialakítása előtt ellenőrizzétek.
- **Keresés:** elsőként gyors, ékezetekkel és bibliai hivatkozásokkal jól működő teljes szöveges keresés kell, külön találattípusokkal: vers, címszó, motívumcikk. A meglévő SQLite FTS jó első jelölt; külön keresőszolgáltatást csak mérhető szükség esetén vezessetek be.
- **Offline és kétnyelvűség:** először korlátozott PWA: telepíthetőség, korábban megnyitott nyilvános oldalak gyorsítótárazása, világos offline állapot. Ne ígérjetek rögtön teljes, kereshető offline könyvtárat. A magyar és angol tartalmat azonos fogalmi azonosítókhoz kapcsoljátok, de önálló URL-ekkel és fordítási állapottal kezeljétek; a hiányzó angol részt ne tüntessétek fel kész fordításként.

## 3. Az első három lépés — és ami várhat

1. **Mérjetek és figyeljetek:** lassú útvonalak, keresési hibák, mobilos olvashatóság; rövid feladatpróbák mind a négy célcsoportból.
2. **Készítsetek egy olvasási szeletet:** egy fejezet, egy szólap és egy hosszú motívumcikk gyors, mobilbarát HTML-ben, működő mélységváltással és hivatkozásokkal.
3. **Vezessétek be a blokkmodellt és az előállítási folyamatot**, ellenőrzésekkel: hiányzó fordítás, törött hivatkozás, téves jogosultság, véletlenül közzétett védett tartalom.

**Most ne:** teljes SPA-t, natív alkalmazást, saját keresőinfrastruktúrát, teljes offline szinkront, közösségi rendszert vagy forrás nélküli MI-válaszadót építsetek. Jegyzetelést és hangot csak igazolt olvasói igény és tisztázott jogok után priorizáljatok.

## 4. Fő kockázatok

A túlzsúfolt első képernyő elriasztja az olvasót; a lassú keresés megtöri a kutatási folyamatot. A vers és az alapvető magyarázat közé tett fizetőfal bizalomvesztést okozhat. A „mélység” és „előfizetés” összekeverése zavaró; az elrejtett, de letöltött fizetős adat pedig hozzáférési hiba. Végül a forrásmegjelölés nélküli MI-összefoglaló vagy ellenőrizetlen szótári jogállás a tudományos hitelességet veszélyezteti.

**Öt sorban:**  
Mobilon is kényelmes, gyors HTML-olvasóval induljatok.  
Az alapnézet legyen egyszerű, az apparátus megnyitható.  
A nyilvános tartalmat készítsétek elő; a védettet szerver ellenőrizze.  
Előbb a keresést és a valódi olvasói feladatokat mérjétek.  
Offline, MI és közösség csak későbbi, igazolt igényre épüljön.

## 2. Gemini 4 Hydrogen (Google)

*(Megjegyzés a bizonyossági szintekhez: a nagy bibliai alkalmazások pontos 2024–2026-os belső használati statisztikái nem nyilvánosak, ezért az alábbi állítások nyilvános termékirányokra és UX-mintákra épülnek, pontos számok kitalálása nélkül.)*

---

## 1. Trendek (2024–2026)

* **Mobil kontra asztali használat:** A napi olvasók és hallgatók túlnyomórészt mobilon fogyasztanak tartalmat (YouVersion, Dwell) – *általános tapasztalat*. A mélyebb exegézis, többablakos párhuzamos elemzés és motívumkutatás viszont továbbra is erősen asztali/tabletes műfaj (Logos, Accordance, STEPBible) – *általános tapasztalat*. A lelkészek és hallgatók mindkét környezet között váltanak (útközben olvasás, íróasztalnál jegyzetelés/készülés) – *feltevés*.
* **Sebesség és offline működés:** Az azonnali (szub-másodperces) lapváltás ma alapelvárás; a 1–3 másodperces várakozás gyors lemorzsolódást okoz – *általános tapasztalat*. Az offline elérés templomi, tábori vagy utazási helyzetekben fontos, de főként a bibliai alapszövegnél elvárt, nem feltétlenül a teljes tudományos apparátusnál – *általános tapasztalat*.
* **Fokozatos elmélyülés (progressive disclosure):** A felhasználók idegenkednek a zsúfolt „műszerfal-felületektől” (gyakori kritika a régebbi STEPBible vagy Accordance nézeteknél). A modern olvasók (BibleProject, korszerű tudásbázisok) tiszta szövegképet adnak, és csak kattintásra/lebegtetésre nyitnak meg oldalsávot vagy felugró kártyát – *általános tapasztalat*.
* **Interlineáris nézet és szókártyák:** A folyamatos, két-háromsoros interlineáris nézet mobilon nehezen olvasható; a felhasználók az érinthető szavakat (tap-to-word) részesítik előnyben, ahol a tiszta magyar/eredeti szövegre koppintva nyílik meg a Strong-kártya és a szótár – *általános tapasztalat*.
* **Keresés:** Elvárás a gépelési hibát tűrő, azonnali keresés és a szótári alakra (lemmára/Strong-számra) szűrés a kutatóknál – *általános tapasztalat*. A szemantikus (jelentésalapú) keresés terjedőben van – *ismert tény (termékirányok alapján)*.
* **Jegyzetelés és kiemelés:** Az áhítati és napi appokban (YouVersion, Olive Tree) alapfunkció – *ismert tény*. Egy lexikon- és referenciaolvasónál azonban a felhasználók többsége inkább csak olvas, másol és hivatkozik (mint a Wikipédián vagy a Blue Letter Bible weben), a mély jegyzetelést már meglévő saját eszközében (Word, Notion, Obsidian) végzi – *feltevés*.
* **Hang (audio):** A hangos Biblia népszerű (Dwell, YouVersion) – *ismert tény*. Tudományos motívumlexikon esetében viszont a hangosítás másodlagos az áttekinthető táblázatokhoz és hivatkozásokhoz képest – *feltevés*.
* **MI-alapú funkciók:** A nagy szereplők (pl. Logos Smart Search) bevezették a MI-alapú összegzést és keresést – *ismert tény*. Ugyanakkor a teológiai és kutatói közönség bizalmatlan a generált magyarázatokkal („hallucinációval”) szemben; csak szigorúan forráshoz kötött, ellenőrizhető MI-segítséget fogad el – *általános tapasztalat / feltevés*.
* **Közösségi funkciók:** A közösségi olvasási tervek a tömegappokban működnek (YouVersion) – *ismert tény*. Tudományos lexikonban a nyilvános kommentelés vagy közösségi zaj inkább rontja a hitelességet – *feltevés*.
* **Előfizetési modellek:** Még a hagyományos egyszeri vásárlásos rendszerek is előfizetés felé mozdultak (a Logos 2024-ben előfizetéses csomagokra állt át) – *ismert tény*. Ugyanakkor erős az előfizetés-fáradtság: a felhasználók az alap bibliai szöveget és az alapvető Strong-keresőt ingyen várják el (lásd STEPBible, Blue Letter Bible), és csak a magas hozzáadott értékű szintézisért fizetnek – *általános tapasztalat*. Magyar piacon a fizetési hajlandóság alacsonyabb, mint az angolszász területen – *feltevés*.

---

## 2. Javasolt architektúra

Kis csapatra és alacsony üzemeltetési kapacitásra a **„statikus mag + vékony dinamikus API” (hibrid SSG/Edge) architektúra** a legoptimálisabb. A bibliai szöveg, a Strong-adatok és a motívumcikkek ritkán változnak: felesleges minden megnyitásnál élő Python-szerverrel és SQLite-lekérdezésekkel kiszolgálni őket.

* **Kliens és megjelenítés (Islands / Hibrid statikus oldal + PWA-héj):**
  Ne építsetek nehéz, kliensoldalon mindent újraszámoló SPA-t (az rontja a SEO-t és a mobil teljesítményt). Használjatok előre generált HTML-oldalakat (pl. a meglévő Python-generátorral vagy Astro keretrendszerrel statikus HTML/JSON kimenetre fordítva), kis interaktív kliensoldali komponensekkel (szókártya-fiók, mélységváltó). Ez a **1–3 másodperces indulást 100–200 ms alá csökkenti** CDN-ről (pl. Cloudflare Pages).
* **Adatkiszolgálás és a 4D blokk-jegyzék megvalósítása:**
  A blokk-jegyzék kiváló koncepció, de biztonsági szempontból ketté kell választani:
  1. *Ingyenes réteg (`kezdő` mélység, nyilvános előnézetek):* Build-időben (Python) előre legenerált statikus HTML/JSON blokkok a `nézet × nyelv` kombinációkra. Nulla adatbázis-terhelés, teljes Google-indexelhetőség.
  2. *Előfizetéses réteg (`haladó` és `kutató` blokkok):* **Tilos** ezeket a kliensoldalon egyszerű CSS-sel elrejteni, mert kinyerhetők a forráskódból. A Python-generátor készítsen belőlük kulcs-érték JSON csomagokat, amelyeket csak egy vékony, állapotmentes API (pl. FastAPI vagy Cloudflare Worker) ad ki bejelentkezett token alapján, és a kliens dinamikusan tölt be a blokk-jegyzék megfelelő helyére.
* **Keresés:**
  Kettős megoldás alacsony üzemeltetéssel:
  * *Motívumcikkek és szókártyák:* Statikus, böngészőben futó index (pl. **Pagefind**), amely csak a szükséges indexszeleteket tölti le – nulla szerverüzemeltetés.
  * *Teljes Biblia + Strong/lemma keresés:* A 31 ezer vers kliensre töltése mobilhálózaton túl nagy; ehhez maradjon egy kicsi, **csak olvasható SQLite FTS5** mikroszolgáltatás (előre indexelt táblákkal, így a jelenlegi lassú lekérdezések pár milliszekundumra gyorsulnak).
* **Offline / PWA:**
  A PWA-t *fokozatos kiegészítésként* vezessétek be: a Service Worker tárolja a felületet és a legutóbb olvasott fejezeteket/cikkeket. Ne kényszerítsétek rá a teljes adatbázis azonnali letöltését! Később egy „Károli + alap szókártyák letöltése offline olvasáshoz” gomb (tömörítve kb. 10–20 MB) elegendő.
* **Jogosultság és fizetés:**
  Ne írjatok saját számlázást és hitelesítést. Használjatok menedzselt megoldást (pl. **Supabase Auth vagy Clerk + Stripe Checkout**, magyar számlázáshoz Billingo/Számlázz.hu összekötéssel). A jogosultság egy egyszerű szerepkör (`free` / `pro` / `scholar`) a JWT tokenben, amely közvetlenül meghatározza a maximálisan lekérhető mélység-szintet.
* **Kétnyelvűség (HU/EN):**
  URL-alapú útvonalak (`/hu/...`, `/en/...`) a keresőoptimalizálás miatt. A blokk-jegyzék minden blokkja tartalmazzon nyelvi megjelölést és tartalék (fallback) szabályt: ha egy szótári bejegyzés (pl. LSJ) még nincs magyarítva, a rendszer jelenítse meg az angolt egy apró `[EN]` címkével, ne maradjon üres lyuk.

---

## 3. Prioritás

### Első 3 lépés
1. **Statikus kimenet és sebesség-optimalizálás:** A Python-generátor állítson elő gyors, CDN-ről kiszolgálható HTML/JSON csomagokat a fő olvasási útvonalakra, és kerüljön be az FTS5 index az SQLite-ba. Így azonnal megszűnik az 1–3 másodperces lassulás.
2. **Olvasói UX és 4D blokk-séma rögzítése (először ingyenes mélységekkel):** Tervezzétek meg a tiszta olvasófelületet: érintésre nyíló szókártya-fiók, stabil hivatkozható URL-ek és a `kezdő / haladó / kutató` nézetváltó prototípusa.
3. **Vékony jogosultsági és fizetési réteg bekapcsolása:** A mért felhasználói viselkedés alapján kössétek be a menedzselt auth + Stripe rendszert a `haladó/kutató` blokkok külön API-s kiszolgálására.

### Mit NE csináljunk most
* **Ne fejlesszetek natív mobilappot (iOS/Android)** és ne erőltessétek a teljes offline adatbázis-szinkronizációt az első verzióban.
* **Ne építsetek saját felhasználókezelést, jegyzet-szinkronizációt, kiemelés-tárolót vagy közösségi funkciókat** (kommentek, fórum).
* **Ne integráljatok MI-chatbotot** – a forráskritikus közönségnél a félreértelmezés presztízsveszteséget okoz, miközben a valódi érték a megbízható lexikonanyag.
* **Ne lokalizáljátok azonnal az egész felületet angolra**, amíg a magyar olvasói modell és blokk-felépítés nem bizonyított.

---

## 4. Kockázatok

* **„Teológus-űrhajó” szindróma (túlzsúfoltság):** Ha alapértelmezésben egyszerre látszik a Strong-kód, az LXX-párhuzam, a TSK és a héber ragozás, a kezdő olvasó azonnal bezárja az oldalt. A `kezdő` mélység legyen radikálisan letisztult.
* **Rossz helyre húzott fizetőfal:** A magyar közönség érzékeny rá, ha a Károli-szöveg, az alap Strong-jelentés vagy az alap kereszthivatkozás fizetős (hiszen ezek máshol ingyenesek). Fizetőfal mögé kizárólag az egyedi tudományos szintézis (motívumcikkek mély blokkjai, ókori fordítások, hatástörténet, kutatói táblázatok) kerüljön, egyértelmű „mit kapsz előfizetéssel” előnézettel.
* **Töredezett navigáció és elvesző kontextus:** Bibliai kutatásnál a felhasználó gyorsan ugrik vers → szókártya → motívumcikk → másik vers között. Ha az új felületen nem működik hibátlanul a böngésző „Vissza” gombja, vagy lassú a fióknyitás, az olvasási folyamat szétesik.
* **Idézhetőség hiánya:** Teológusoknak és kutatóknak kellenek a stabil permalinkek (akár vers-, szó- és motívumblokk-szintre is) és egy gombnyomásos hivatkozásmásolás; ha a blokkosítás miatt az URL-ek nem stabilak, a tudományos közönség nem fog rá hivatkozni.

---

## Összefoglaló
A mai bibliaolvasók a mobilon is gyors, letisztult, kattintásra mélyülő felületet várják el, míg a kutatók a megbízható, stabilan hivatkozható forrásmunkát keresik.
Ehhez hagyjátok el a kizárólag élő Python-lekérdezésekre épülő kiszolgálást, és váltsatok statikus CDN-es alapra (ingyenes blokkok) + vékony API-ra (fizetős kutatói blokkok).
Az első fázisban a sebességet (1–3 s megszüntetése), a tiszta érintésalapú szókártya-UX-et és a 4D blokk-sémát rakjátok rendbe, saját jegyzetelés, MI és natív app nélkül.
A keresést osszátok meg egy kliensoldali motívumindex (Pagefind) és egy gyors, csak olvasható SQLite FTS5 mikroszolgáltatás között.
Kerüljétek a túlzsúfolt kezdőnézetet és a rossz helyre tett fizetőfalat: az alap bibliai és szótári réteg maradjon ingyenes, a fizetős szint pedig a mély tudományos szintézist adja.

## 3. Grok 4.7 (xAI)

A javaslat egy kis csapatra és nagyrészt statikus, tudományos korpuszra szól. Ahol nincs friss, ellenőrizhető mérésem, azt kiírom.

## 1. Trendek (2024–2026)

**Mobil a napi olvasásban, asztali a mély munkában.** YouVersion, Dwell, Olive Tree felől a mindennapi olvasás döntően mobil. Logos, Accordance, STEPBible felől a komoly szótanulmány és több ablak továbbra is laptop/tablet. *Általános tapasztalat*, nem friss saját mérés. Magyar lelkész–hallgató közönségnél mindkettő kell; a lexikoncikk asztalon születik, a versmobilról nyílik.

**Offline elvárt, nem extra.** Bibliaappokban a letölthető fordítás régóta alap (YouVersion, Olive Tree, Logos). Templom, utazás, gyenge net. *Ismert termékgyakorlat.* A teljes korpusz első indításkor való letöltése viszont ritkán jó: a szelektív csomag (könyv, motívum, kedvencek) a használható minta. *Általános tapasztalat.*

**Sebesség: az első másodperc dönt.** 1–3 s első megnyitás tudásoldalon már lassúnak érződik, különösen mobilon. Az ismételt látogatásnak azonnalinak kell lennie. *Általános tapasztalat.* Friss, termékspecifikus benchmarkot nem ismerek; számot nem adok.

**Fokozatos elmélyülés.** A sikeres tanulmányozó felületek (Blue Letter Bible, STEPBible, BibleProject) először olvasható szöveget adnak, a Strong-szám, szótár és háttér kérésre jön. A kutatói sűrűség alapnézetben taszít. *Ismert termékgyakorlat / általános tapasztalat.*

**Interlineáris és Strong-keresés** a haladó és kutató közönség fő oka a váltásra. A kezdő olvasónak másodlagos. *Általános tapasztalat.*

**Keresés** kötelező: magyar szó, hivatkozás (Jn 1,1), Strong-szám, motívumcím. A „nem találom” gyorsabban elűz, mint a hiányzó közösségi funkció. *Általános tapasztalat.*

**Kiemelés és jegyzet, eszközök között.** YouVersion és Logos ezt teszi szokássá. Lexikonnál elég a saját jegyzet a vershez/cikkhez és a mentett hely; a közös annotációs hálózat nem kell az elején. *Általános tapasztalat.*

**Hang** erős a lelki olvasóappokban (Dwell, YouVersion audio). Egy motívumlexikonban másodlagos: felolvasás később, nem architektúra-alap. *Általános tapasztalat.*

**MI (2024–2026):** a nagy appok beépítik az „kérdezz a szakaszról” funkciót. A teológus közönség a hivatkozás nélküli választ gyanúsnak tartja. Hasznos később, szűken: csak a saját lapokból, forrásmutatással, kikapcsolhatóan. *Általános tapasztalat*; pontos adoptációs arányt nem ismerek, nem találok ki.

**Közösség:** olvasóterv és versmegosztás működik lelki appban. Tudományos lexikonban a kommentfolyam ritkán a megtartás motorja, moderálási teher viszont van. *Általános tapasztalat.*

**Előfizetés:** a freemium elfogadott, ha a Szentírás szövege és az alap navigáció ingyenes, a mély szótár, offline csomag, jegyzetszinkron, kutatói nézet fizetős. A közkincsű Károli-szöveg fal mögé tétele rosszul szokott fogadtatni. *Általános tapasztalat*, nem jogi vélemény.

## 2. Javasolt architektúra

**Statikus mag + vékony API.** A lapok tartalma nem felhasználónként változik. A meglévő Python-generátor készítsen előre fejezet-, szó- és motívumlapot (HTML vagy JSON-blokk). A saját webszerveres sablon és az élő SQLite-lekérdezés maradjon a kivétel, ne az alapút. Így a 1–3 s-os hideg indulás és a lassú lekérdezések nagy része kiesik, üzemeltetés pedig egy statikus tárhely + CDN szintjén marad. SPA-t ne tegyetek elsődleges olvasóvá: nehezebb első betöltés, gyengébb megoszthatóság, több klienshiba.

**Négy dimenzió: ne rendereljétek ki mindet.** Nézet × nyelv × mélység × jogosultság szorzata robban. A blokk-jegyzék legyen adat: minden blokkon `id`, `view`, `lang`, `minDepth`, `entitlement`. Az olvasó egy mélység- és nyelvváltóval szűr. Az ingyenes/előfizetés határát a szerver (vagy a generátor) döntse el: a kutatói blokk ne csak CSS-sel legyen rejtve. Az előnézet (cím, első bekezdés, „ez előfizetéses”) igen; a teljes szótári apparátus nem.

**Keresés:** buildkor készülő index (pl. Pagefind-szerű statikus index, vagy egyetlen SQLite FTS egy pici API-n). Kell: magyar, hivatkozás, Strong, motívumcím. Ne üzemeltessetek külön keresőfürtöt.

**Offline:** PWA, de szűken. Service worker: app-héj + utoljára olvasott fejezetek. Külön, explicit „letöltöm János evangéliumát / ezt a motívumot”. Első látogatáskor ne a teljes korpusz.

**Jogosultság és fizetés:** egy claim (ingyenes / előfizető), ellenőrizve a mély blokk és az offline-csomag kiszolgálásakor. Magyar fizetés (SimplePay/Barion) vagy Stripe; a számlázást ne a olvasóklíensbe építsétek. Webhook → jogosultság-tábla. Natív bolt csak akkor, ha lesz natív app — most nincs.

**Kétnyelvűség:** a blokkmodellben `lang` az első naptól legyen, akkor is, ha az angol tartalom késik. A felületi i18n külön a tartalomfordítástól. Az angol UI-t üres angol cikkekkel ne élesítsétek.

**Jegyzet:** kis API, felhasználónként, vers/cikk azonosítóra. Ez az egyetlen biztosan dinamikus olvasói adat az elején. MI és közösség nem része a magnak.

## 3. Prioritás

**Első három lépés**

1. **Statikus olvasóút:** fejezet, szó-lap, motívumcikk előre generálva; cél az azonnali újra megnyitás és a lassú SQL kivezetése az olvasásból. Mérjétek a valós első és ismételt betöltést, ne becsüljetek.
2. **Egy olvasói nézet, három mélység:** alap a vers; koppintásra szókártya; kutatói blokk (BDB/Thayer, LXX, hatástörténet) külön, jogosultsággal. A négy dimenzió többi kombinációja várjon.
3. **Gyors keresés + PWA-héj:** Strong, hivatkozás, magyar szó, motívum. Offline csak a héj és a szándékosan letöltött egység.

**Most ne**

- Natív iOS/Android, külön SPA-átírás, keresőfürt.
- Közösségi feed, olvasóterv-hálózat, hangoskönyv.
- MI válasz a saját lapok idézése nélkül.
- Minden nézet×nyelv×mélység×jog kombináció előregenerálása.
- A Károli-szöveg vagy a fejezetnavigáció fizetőfala.
- Angol nyelv élesítése lefordítatlan cikkekkel.

## 4. Kockázatok

- **Túlzsúfolt kutatói alapnézet:** a lelkész és a kezdő olvasó elmegy, a kutató sem keres jobban.
- **Lassú első oldal** mobilhálón: a tudományos igény nem menti.
- **Fizetőfal rossz helyen:** vers közepén, közkincsű szövegen, vagy úgy, hogy a gomb nem mondja meg, mit kap a felhasználó. Elfogadottabb a mély szótár, a szinkron és a nagy offline csomag.
- **Csendes offline-hiba:** „elmentettem” állapot, ami net nélkül üres.
- **MI, ami lexikoncikknek látszik,** hivatkozás nélkül: a célközönségnél bizalomvesztés.
- **Két nyelv felemásan:** magyar cikk, angol UI, vagy fordítva.

## Összefoglaló

A közönség mobilról olvas, asztalról mélyül, és az offline-t valamint a másodperc alatti újra nyitást alapnak veszi. A négy dimenziót adatszűrésként kell megoldani, nem négyszeresen legenerált lapokként. Statikus generálás, egy mélységkapcsoló, gyors Strong- és hivatkozáskeresés, szűk PWA — ez fér a csapathoz. A Szentírás és a navigáció maradjon ingyenes; a kutatói mélység és a szinkron lehet fizetős. MI, közösség és natív app most csak késleltetné a használható olvasót.
