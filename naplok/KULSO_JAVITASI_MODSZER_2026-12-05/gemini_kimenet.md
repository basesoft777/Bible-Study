<!-- proveniencia: scope=a generátor javítási módszere, vak + bírálat | forras=OpenRouter google/gemini-4-hydrogen (kért: google/gemini-4-hydrogen), provider=Google / Google | ts=2026-12-05T21-19-48 -->
# 1. Független vélemény (a Fable-javaslat nélkül)

Zárjátok le a Z16-ot a 9. gazda jelenlegi javításával, majd mondatonkénti foltozás helyett vezessetek be sablonkulcs-naplózást, az egész lapra kiterjedő gyors nyelvi lint-kaput, és egyszeri teljes mondatfajta-leltárra épülő hibaosztály-javítást.

| Rang | Módszer | Ár (session-óra) | Újragenerálási kör | Értékelés (előny / kockázat) |
|---|---|---|---|---|
| **1. (Ajánlott)** | **Kulcs-naplózás + gyors egészlapos nyelvi lint + teljes leltár alapú hibaosztály-javítás** | **12–19 óra** (7–11 session, Z16 után) | **3–5 kör** | Megszünteti a vak javítást és az 50 perces várakozást a nyelvi hibáknál; kockázat: kezdeti fejlesztési és tesztfrissítési igény. |
| **2.** | **Az előd javaslata** (kézi teljes leltár → munkalista → hibafajtánkénti szál → 1 átolvasás) | **16–24 óra** (9–14 session) | **5–7 kör** | Jó irány a reaktív foltozás helyett, de kulcs-visszafejtés és gyors lokális lint nélkül továbbra is drágák a körök. |
| **3.** | **Z16 folytatása a (2) csomaggal** teljes leltár nélkül | **6–10 óra** (rövid távon) | **2–4 kör** (+ később újabbak) | Gyorsan bevisz 3 ismert javítást, de az át nem nézett mondatfajták miatt garantált az újabb kör. |
| **4.** | **Jelenlegi lépésenkénti, mondatlista-alapú javítás** | **30+ óra** (nem konvergál) | **10+ kör** | Csak az észrevett hibákat követi; minden átolvasás új hibát termel (ld. Z16 6 köre után még 50 élő tétel). |

*Jelölés:* **[Tény]** = a megadott adatokból igazolt; **[Következtetés]** = független szakmai következtetés.

### 1. Miért talál minden kör új hibát? (Rangsorolt okok)
1. **Gyökérok – A forráskód és a kimenet szétválása („vak javítás”):** **[Tény]** A `s(kulcs, **paraméterek)` hívásból születő mondatok fajta-térképe nem tárolja a sablonkulcsot és a paramétereket; a javító nem látja a mérőmintát és nem méri saját munkáját. **[Következtetés]** A kész lap hibás mondatáról nem fejthető vissza egyértelműen a forrássablon, míg a sablontábla sorain (kontextus nélkül) láthatatlanok a környezeti hibák (pl. ellentmondás másik bekezdéssel, vagy a 33 új sablonból 12 elbukása). Így minden kör részben vakon módosít, és csak az 50 perces futás után derül ki a hiba.
2. **Reaktív merítés teljes mondatfajta-leltár helyett:** **[Tény]** A 143 tételes lista csak az *észrevett* hibákat fogta, nem az 1060 kulcs minden aktiválódó mondatfajtáját; a HAMART-001-en 56 Strong-számos cella rejtve maradt. **[Következtetés]** Teljes leltár hiányában minden újabb átolvasás új, addig nem vizsgált sablonterületeket tár fel.
3. **Hiányos lefedettségű kapuk és a „csak-javítottak” olvasása:** **[Tény]** Az olvasói kapu kihagyja a Tartalomjegyzéket, a Jelmagyarázatot és a Kolofont; a visszaesés-kapu csak kategóriadarabszámot néz; takarékosságból csak a javított mondatokat olvasták át. **[Következtetés]** A kapukon kívüli részek és a sablonok közti mellékhatások szűretlenül maradnak, így visszatérő hibák csúsznak át (mondatkezdő számjegy harmadszor, „száma A 2”).
4. **Helyfüggő mondatok túlterhelt sablonokban:** **[Tény]** A generátorhibák 30%-a közös hely hiánya, 21 esetben ráterhelődés történt. **[Következtetés]** Egy általános sablon egy helyen igaz („minden sorára érvényes”), másik környezetben hamis (589 versnél).
5. **Gyakori gazdaváltás és soros futás:** **[Tény]** A Z16-on 9 gazda és 8 átadó dolgozott, egyszerre egy 50 perces VPS-futás mehet. **[Következtetés]** A kontextusvesztés és a lassú visszacsatolás növeli a mellékhatások esélyét.

### 2. Mi a

# 2. A Fable-javaslat bírálata

*Jelölés: **[Tény]** = az eredeti kérdésből vagy a Fable-válaszból átvett adat (utóbbi a másik modell repóolvasásából, általam közvetlenül nem ellenőrzötten); **[Következtetés]** = saját szakmai következtetés.*

### 1. Mivel értek egyet?
- **A gyökérok pontos diagnózisa:** **[Tény]** A javítás egysége a sablonsor, a hibaé a `kulcs × paraméter × megjelenési hely`, miközben a `fajta-térkép` nem tárolja a kulcsot (`szoveg.py:585`). **[Következtetés]** Teljesen egyetértek azzal, hogy ez a javító–olvasó szétválás a fő ok, és a munkát `kulcs × paraméterosztály` szintre kell emelni.
- **A Z16 azonnali lezárása:** **[Tény]** A nyitott ág foglalja a közös fájlokat, a 9. gazda javítása utáni zöld futásnál zárható. **[Következtetés]** Helyes, hogy menjen be, de ne nevezzük kiadhatónak, és a (2) csomag már a leltárral induljon.
- **Osztálykapuk és szakasz-vakfoltok:** **[Tény]** Az `olvasoi_kapu.py` jelenleg kihagyja a Tartalomjegyzéket, a Jelmagyarázatot és a Kolofont, holott 4 mai hiba is oda esett. **[Következtetés]** Helyes a nyelvi hibaosztályok közös, kész lapot néző kapuba vitele, és meggyőző az érvelése az új „arany” mintalap elvetése mellett is.
- **Kész eszközök és `IRANY.md`:** **[Következtetés]** Reális a `hunspell_meres.py` korlátainak és a `lektor` alágens átszervezésének megítélése, valamint értékes, hogy az `IRANY.md` adminisztratív akadályaira (mondatforrás-jelölés, kapu-szünet) külön felhívja a figyelmet.

### 2. Hol téved vagy hol gyenge?
- **Alulbecsült session-ár a D lépésben:** **[Tény]** Fable maga becsüli úgy (1. kockázat), hogy a teljes leltár 100 fölötti új hibát hozhat, emellett ott az 56 Strong-számos cella és a (2) csomag; minderre és a C lépésre összesen 3–4 sessiont (8–11 órát) szán, miközben a Z16-on 154 mondat 9 gazdát és 8 átadót emésztett fel a 300 ezres tokenkorlát miatt. **[Következtetés]** A D lépés 2 sessionös kerete irreálisan szűk; a táblázat alján felbukkanó, meg nem indokolt „×1,7-es szabály” (25–35 óra) jelzi, hogy a modell maga is bizonytalan a becslésében.
- **Felesleges kör az A és B lépés között:** **[Tény]** Az A lépésben a kulcs-nyom csak mellékfájlba ír, a kimenetet nem változtatja, mégis külön 1–1 újragenerálási kört (50 perc gépidőt) számol az A-ra és a B-re. **[Következtetés]** Ha a B lépés kapuit már a meglévő (vagy az A végén generált) kimeneten tesztelik, legalább egy 50 perces futás megspórolható.
- **A `határérték-próba` és az `s()` feltételezése:** **[Tény]** Fable elismeri, hogy nem ellenőrizte a kódban, elég-e az `s(kulcs, **p)` belépési ponton naplózni. **[Következtetés]** Ha van közvetlen vagy megkerülő szövegösszefűzés, a nyom lyukas marad. Emellett a szintetikus határérték-próba (`n=0`, `n=1`) hamis riasztást adhat olyan kulcsoknál, amelyek a valós adatban sosem kapnak ilyen értéket, a helyfüggő ellentmondásokat (#75) pedig egyáltalán nem látja.
- **Az olvasói kapu kizárásának feloldása:** **[Tény]** Fable feltárja, hogy három szakasz kiesik az `olvasoi_kapu.py`-ból, de a B lépésben a „meglévő fajta-térképen” futó osztálykapunál nem rögzíti egyértelműen, hogy ezek kizárását előbb fel kell oldani.

### 3. Mi hiányzik belőle?
- **Gyors helyi lint-hurok az 50 perces VPS-kör előtt:** **[Tény]** Egy teljes újragenerálás ~50 perc (25 perc teszt + 25 perc generálás). **[Következtetés]** Hiányzik annak leírása, hogy az új osztálykapuk a már legenerált lapokon vagy csak a generált szövegen (az 584-es tesztsor lefuttatása nélkül) másodpercek alatt visszamérhetők legyenek, mielőtt a gazda elindítja az 50 perces gépidőt.
- **A túlterhelt sablonok szétbontási szabálya:** **[Tény]** A generátorhibák 30%-a közös hely hiányából, 21 tétel ráterhelődésből ered. **[Következtetés]** Az 5. pont („minden/csak” számított feltétele) csak a kvantoros állításokat kezeli; hiányzik az a tervezési szabály, hogy mikor kell egy helyfüggő sablonkulcsot két külön kulcsra bontani ahelyett, hogy újabb feltételt zsúfolnánk bele.
- **Súlyossági szűrő a C lépés végére:** **[Következtetés]** Ha a leltár tényleg 100+ hibát talál, hiányzik a kiadási minimumhoz igazított priorizálási szabály (mi blokkolja a 3 lap kiadását, mi halasztható az ANTROP-001 utánra).

### 4. Melyik javaslat a jobb és miért?
**[Következtetés]** Technikai architektúrájában **a Fable 5.2 javaslata a jobb és érettebb**, mert közvetlen repóolvasásból három konkrét, nagy erejű eszközt hozott be, amelyek az én tervemből hiányoztak: a generálás nélküli szintetikus `határérték-próbát`, az `átolvasott-táblát` (amely az ANTROP-001-nél is kapuval védi a visszacsúszást), valamint az `IRANY.md` és a `lektor` alágens pontos beillesztését. Ugyanakkor az én javaslatom **operatív ütemezésben reálisabb**: Fable 6–7 sessionös terve alulbecsüli a D lépés javítási és token-költségét, és nem választja le a gyors helyi lint-ellenőrzést az 50 perces VPS-körről. A kettő ötvözése adja a legjobb utat.

### 5. Végső ajánlás
Zárjátok le a Z16-ot a 9. gazda javításával, majd vezessétek be Fable kulcs-nyom + `átolvasott-tábla` + szintetikus határérték-próba rendszerét úgy, hogy az osztálykapukat a három kihagyott szakaszra is kiterjesztve, az 50 perces VPS-kör előtt helyi gyors-lintként futtatjátok, és a kötegelt javításra reálisabb, 8–11 sessionös kerettel terveztek.
