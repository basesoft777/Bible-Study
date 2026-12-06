<!-- proveniencia: scope=a generátor javítása, a kóddal | forras=OpenRouter google/gemini-4-argon (kért: google/gemini-4-argon), provider=Google | ts=2026-12-05T22-10-02 -->
# Kérdés a kódolásra szánt csúcsmodellnek: a generátor javítása, a kóddal

**Ajánlás: Vezessétek be a ma eldöntött forrásnyom-módszert kiegészítve egy gyorsteszt-hevederrel, cseréljétek táblára a számfelmondó sablonmondatokat (a), és húzzátok meg a 20 órás megállási vonalat (b), mert a magyar mondatokat mikrosablonokból összerakó motor szerkezetileg fenntarthatatlan.**

---

### 1. Miért ilyen nehéz javítani ezt a generátort? (Szerkezeti okok)

A rendszer egyszerre szenved túltervezett típusbiztonságtól és alultervezett nyelvészeti modelltől [K]. A hibák nem véletlenszerűek, hanem a kód szerkezetéből fakadnak:

1. **Rekombinációs vakság (`Lathato` típus és `_osszevon`):** A `lapgen/szoveg.py` (318–326. sor) `_osszevon()` függvénye a sablonhívások során az azonos fajtájú (`Fajta.SABLON`) szegmenseket egyszerű string-konkatenációval (`ki[-1][1] + szoveg`) összeolvasztja [T]. Amikor egy sablon paraméterként egy másik `Lathato` sabloneredményt kap (pl. `adat/lapgen_sablonok.tsv`, 5. sor: `e2.osszegzo` `{mondatok| }`, vagy 76. sor: `e2.jegyzet` `{igazolas} A jelentés: {jelentes}.`) [T], a belső sablon elveszíti a határát és az identitását [K]. A külső sablon nem tudja, hogy a kapott `Lathato` ponttal végződik-e, nagybetűvel kezdődik-e, vagy teljes mondat-e. Emiatt keletkeznek a Z15-ben mért `M-RÁRAKÓDÁS` (21 db) és `M-SABLON-ILLESZTÉS` (18 db) hibák, mint a Z15 „Új lelet” 6. pontjában a `..)` dupla pont és a pontosvessző utáni nagybetű [T, K].
2. **Nyelvtani logika szétkenve a sablonmotorban, az adatban és a kódban:** A magyar nyelv ragozó és kontextusfüggő; a `szoveg.py` mégis naiv karakteralapú szabályokkal próbál nyelvtant csinálni [K].
   * **Névelőzés:** A `szoveg.py` (186–200. sor) `_nevelo()` függvénye csak az első karaktert vagy számjegyet nézi [T]. Nem látja a rövidítések feloldását vagy a sablonon belüli fix szöveget: így születik a Z16 B/29-30 hibája („a 1Móz 3–9” az „az 1Móz” helyett, mert a sablonba fixen írták az „a”-t `{mag|a}` helyett) és a Z16 2/98 hibája („a Mózes könyveiben”) [T, K].
   * **Mondatkezdés és cellaalakok:** A nagybetűsítés egyszerre van jelen imperatív kódként (`szoveg.py`, 297. sor: `mondatkezdo()`) és deklaratív adatszabályként (`bemenet/nyelv.py`, 89–144. sor: `cimke_cellaalakok`, `ok_cellaalakok`, `ok_leiras_cellaalakok`, amelyek `BemenetHiba`-t dobnak, ha a `B65` tábla nem pontosan a kis/nagybetűben és a névelőben tér el a `B56`-tól) [T]. Ez extrém törékeny: egyetlen szótári címke módosítása több TSV-tábla szinkronizálását igényli [K].
   * **Számok és többes szám:** A sablonmotor (`szoveg.py`, 237–266. sor) nem ismeri a numerikus egyeztetést és a mondatkezdő számok betűvel írásának szabályát [T]. Emiatt a megjelenítő rétegnek (`md/*`) kellene minden $n=1$ és $n>1$ esetre külön sablonkulcsot választania. Ahol ezt elfelejtik, ott születik a Z16 B/29-30 („A több versben álló 1 kulcsszóból…”) és a Z16 2/92 („13 esetben…” mondatkezdő számjeggyel) [T, K].
3. **Szemantikai vakfolt (`M-KÉTFORRÁS`):** Egy-egy lapszakasz szövegét több modul állítja elő (a `TERKEP.md` „Fordított mutató: lapszakasz → modulok” szerint pl. a 2. szakaszba 5 modul ír: `md/elofordulas`, `md/hatastortenet`, `md/kapcsolatok`, `md/kizart`, `md/szocikkek`) [T]. A sablonok csak a lokális paramétereiket látják, a lap vagy a szomszédos tábla globális igazságát nem [K]. Ezért állítja a Z16 2/75-ben a sablon, hogy „Ez az alábbi táblák minden sorára érvényes”, miközben a HAMART táblájában 589 sorra nem érvényes, vagy a Z16 2/68-ban, hogy a hivatkozás „a kiadással kerül a Kolofonba”, miközben már ott van [T].
4. **Kontextusrobbanás az AI-sessionöknek:** Egy mondat javításához az AI-nak egyszerre kell látnia az `adat/lapgen_sablonok.tsv`-t, a `szamitas/<modul>.py` adatmodelljét, az `md/<modul>.py` kulcsválasztó elágazásait (a `TERKEP.md` szerint 31 kulcscsaládot előtaggal, változóból raknak össze!) és a `bemenet/nyelv.py` szabályait [T, K]. A 300k tokenes session-határ és az 50 perces tesztkör miatt az AI-k vakon, lokális foltokkal javítanak, ami új regressziókat szül (Z16: 33 új mondatból 12 hibás) [T, K].

---

### 2. Technológiai választás: Elv vs. Megvalósítás

* **Az elv (kanonikus TSV-adat + kézi értelmező próza $\rightarrow$ generált, kézzel nem szerkeszthető Markdown-lap):** **Kiváló [K].** Garantálja az adatok és a hivatkozások konzisztenciáját, és szétválasztja a filológiai adatot a megjelenítéstől.
* **A megvalósítás:** **Súlyosan elhibázott irány [K].**
  * **Betű szerinti visszaadás mint első cél:** Ez a projekt eredendő bűne [K]. A régi, 10 153 soros generátor esetleges megfogalmazásait, sőt hibáit (lásd `adat/lapgen_sablonok.tsv`, 53–55. sor: „a jóváhagyottból jött hiba”) [T] bebetonoztátok 1 060 sablonkulcsba [T, K].
  * **Számokból összerakott prózai mondatok + sablontábla:** A `szoveg.py` típusrendszere (`Kezi`, `Forrasszoveg`, `Belso`, `Kulcs`, `festek.py`) kiválóan megoldotta az adat-szivárgás elleni védelmet [T, K]: a Z15-ben az `M-ADAT-ÁTVITEL` 4/4-e megszűnt, és a Z16-ban sem szivárgott belső kulcs a módosított sorokba [T]. Viszont a `SablonSor` egy *buta string-interpolátor*, amit *természetes nyelvű szöveggenerátorrá* (NLG) próbáltatok kinevezni [K]. A `lapgen_sablonok.tsv` 82–103. sorai (`e2.jegyzet.<kapcsolat>_sajat.<nyelv>.<kiejtes>`) [T] tankönyvi példái a kombinatorikus robbanásnak: minden dimenzió szorzódik.
  * **Modulszerkezet:** A `bemenet` $\rightarrow$ `szamitas` $\rightarrow$ `megjelenites/md` hármas rétegződés (`TERKEP.md`) [T] architekturálisan tiszta, de a 91 modul ~1 300 soros kimenethez (12 szakaszhoz) feleslegesen apróra van szabdalva, a kulcsok szakaszok közötti szóródása (`TERKEP.md` fordított mutatói) pedig rontja a lokalitást [K].

---

### 3. A ma eldöntött módszer értékelése és konkrét megvalósítása

A módszer **jó és szükséges**, mert a vak sablonszerkesztés helyett a *ténylegesen előálló felszíni szöveget* (a kontextusával együtt) teszi a vizsgálat tárgyává [K].

#### Konkrét megvalósítás ebben a kódban:
1. **Hol legyen a forrásnyom?** Ne csak az `md/iro.py`-ban, mert az `_osszevon()` (`szoveg.py`, 318. sor) addigra eltünteti a beágyazott sablonok határait [T, K]!
   * A `szoveg.py`-ban a `Lathato.__slots__`-t (`_szegmensek`) egészítsétek ki egy `_nyom` tuple-lel!
   * A `sablon(sor, **parameterek)` függvényben (`szoveg.py`, 250. sor) [T], amikor a `Lathato` létrejön, rögzítsétek a `SablonNyom(kulcs=sor.kulcs, ertekek={k: repr_ertek(v)...}, gyerek_nyomok=...)` struktúrát, és a szegmensekben a `Fajta.SABLON` mellé tegyétek be a `sor.kulcs`-ot is (vagy ne vonjátok össze az eltérő kulcsú szegmenseket az `_osszevon`-ban, csak a `kiiras()`-ban) [K].
2. **Hogyan kötöd a végső szöveghez?**
   * A `kiiras(lathato)` (`szoveg.py`, 334. sor) [T] már most is `Kiirt(szoveg, tartomanyok)`-at ad vissza karakter-offsetekkel (`(hol, hol + len(szoveg), fajta)`) [T].
   * Az `md/iro.py` `Lapiro` osztálya (amely a `KeszSor`-okat és a `lap_szoveg()`-et kezeli, lásd `TERKEP.md`) [T] a végső Markdown összeállításakor pontosan tudja az aktuális sorszámot és a `lapszakasz` azonosítóját (`md/keret.py`: `szakasz_cim`) [T].
   * Itt írjatok ki egy `<MOTIVUM>_nyom.tsv` mellékfájlt: `sor_szam | karakter_mettől_meddig | szakasz | fokulcs | beagyazott_kulcsok | param_ertekek_json | szoveg_hash | kornyezet_hash (előző/következő sor hash-e)` [K].
3. **Gyors próba az 50 perces kör helyett (KRITIKUS!):**
   * A Z15 napló (`Módszer és korlátok 1.`) bizonyítja, hogy maga a lapgenerálás a VPS-en **csak 41 másodperc** [T]! Az 50 percet a 36 tesztmodul (különösen a `teszt_festek`, `teszt_regresszio`, mutációs próbák) viszi el [T, K].
   * Készítsetek egy `eszkozok/gyors_nyom.py` szkriptet, amely **egy folyamatban (in-memory)** egyszer betölti a nagy bemeneti szótártáblákat (`b08_tahot`, `b09_tagnt`, `b22_bdb_teljes`, lásd `teszt_kozos_gyorsitotar` mintája a `TERKEP.md`-ben) [T], majd egymás után legenerálja a 3 lapot (TEREMT, HAMART, ISTENTISZT) a `/tmp`-be a nyomfájllal együtt, és *csak* a kész szövegre néző gyors kapukat futtatja le [K]. Ennek a futásideje a 3 lapra együtt **~90 másodperc** lesz [K].
4. **Milyen gépi kapuk kellenek a kész lapra (generálás nélkül is futtathatóan)?**
   A meglévő `alakosztaly`, `ismetles`, `nevelo`, `szerkezet`, `szokincs`, `motivum_id` (`TERKEP.md`) [T] mellé egy új `mondat_kapu.py` kell, amely a tisztított Markdownon és a `_nyom.tsv`-n ellenőrzi a Z15/Z16 visszatérő hibáit [K]:
   * **Írásjel-ütközés:** `..`, `.)` (ha nem rövidítés), `; [A-ZÁÉÍÓÖŐÚÜŰ]`, dupla szóköz (`Z15 Új lelet 6.`) [T].
   * **Mondatkezdő számjegy:** `^\s*(?:[-*]\s+|\[\d+\]\s+|\([a-z]+\)\s+)?\d+\s+[a-záéíóöőúüű]` (`Z16 2/92, 93, B/26`) [T].
   * **Számokkal és rövidítésekkel való névelő-ütközés:** `\ba\s+(?:1(?:\d{3})?\b|5\d*\b|1Móz|5Móz|[AÁEÉIÍOÓÖŐUÚÜŰaáeéiíoóöőuúüű])` (`Z16 B/29-30`) [T].
   * **Egyes számú sablonhiba:** `\b1\s+[^\s.]+\s+közül\s+1\b` vagy `több versben álló 1\b` (`Z16 B/29-30, 39`) [T].
   * **Jegyzet-túlburjánzás kapu:** Ha egy táblában a `(aa)` jegyzetjel megjelenik (>26 jegyzet), vagy egy cellában két külön zárójeles betűjel áll egymás mellett (`\([a-z]+\)\s+\([a-z]+\)`), vagy két jegyzet szövege azonos (`Z16 C rész`) [T], a kapu bukjon el!

#### Mi hiányzik a ma eldöntött módszerből?
1. **A 3 lap együttes leltára:** A Z16 bizonyítja, hogy egy sablon (pl. `#75`, `#113`) lehet hibátlan a TEREMT-en, miközben hamis állítást tesz a HAMART-on vagy az ISTENTISZT-en [T]. A mondatfajta-leltárt **mindhárom lap egyesített nyomából** kell felépíteni, különben a javítások pingpongozni fognak a lapok között [K].
2. **A `MondatHiany` és a halott kulcsok szűrése:** A Z16 3. pontja szerint 3 új mondat (`#55, #60, #114`) meg sem jelent a lapokon, miközben a `#114`-nek a TEREMT-en meg kellett volna jelennie [T]. A leltárnak ki kell listáznia azokat az új/módosított kulcsokat is, amelyek *nullaszor* sültek el a 3 lapon (vagyis a `szamitas/` vagy `md/` elágazása hibás) [K].
3. **A lábléc-jegyzetek szerkezeti problémája (`Z16 C rész`):** Ezt sablon-szövegjavítással nem lehet megoldani; itt a táblageneráló logikához (`md/kizart.py`, `md/kereszthiv.py`) kell hozzányúlni [T, K].

---

### 4. Válasz a két nyitott javaslatra

* **(a) Az ismétlődően hibás, csak számokat felmondó mondatfajta táblára vagy rövid ténycímkére cserélése:** **HATÁROZOTT IGEN [K].**
  * *Miért:* A Z15-ben az `M-KÉSZÍTŐI-MONDAT` (7-ből 4 még él) és az `M-SABLON-ILLESZTÉS` (18-ból 10 él) [T], valamint a Z16-ban a `#26, #29/30, #39, #57, #90, #92, #93` hibák [T] mind abból fakadnak, hogy a kód adatbázis-aggregációkat próbál folyó prózába önteni. Amikor $n=0$ vagy $n=1$, a magyar mondat szétesik [K]. Egy `Összesítés: 182 eset (1 654 vers) · Szavak keresése: 98 · Szerkesztői felvetés: 2` alakú ténycímke-sor vagy mini-tábla sosem kezdődik hibás számjeggyel, nincs benne névelőhiba, nem állít olyat, hogy „A vizsgált 1 görög szócsalád közül 1 esetében”, és az olvasónak is 3-szor gyorsabban áttekinthető [K].
* **(b) Megállási pont (20 session-óránál vagy a 2. lapnál mérés $\rightarrow$ irányváltás táblás, kevés mondatos generátorra):** **IGEN, DE MÓDOSÍTOTT VÉGREHAJTÁSSAL [K].**
  * *Miért:* A 20 órás stop-loss kötelező, mert a jelenlegi rendszerben a hibajavítások ~36%-os hibaaránnyal (Z16: 12/33) [T] termelik újra a munkát [K].
  * *A módosítás:* Ha a 20. óránál megbukik a mérés, **ne építsetek harmadik generátort nulláról 40–100 óráért [K]!** A `bemenet/` (28 modul), a `szamitas/` (21 modul) és a `szoveg.py` típus- és festékvédelme (`TERKEP.md`) [T] már kész van és működik. A „táblás, kevés mondatos generátor” a jelenlegi `megjelenites/md/` réteg (18 modul) [T] leegyszerűsítését jelenti: a folyószöveges sablonhívások (`olvasoi()`, `_bevezeto()`, `_osszegzo()`) kikötését és táblafejléccé/címkévé alakítását helyben, ~15–20 session-óra alatt [K].

---

### 5. Mit csinálnék a következő 30 session-órában? (Ütemterv)

1. **1–4. óra — Gyorsítóheveder és Forrásnyom (`szoveg.py`, `md/iro.py`):**
   * Megírom az in-memory 3-lapos gyorstesztet (<2 perc futásidő a `/tmp`-be, a lassú CI-tesztek megkerülésével a munkaközi iterációkban) [K].
   * Bekötöm a sablonkulcs- és paraméternyomot a `Lathato`-ba és a `Lapiro`-ba; legenerálom a három lap egyesített mondatleltárát (`_nyom.tsv`) [K].
2. **5–8. óra — Radikális metszés (Javaslat 'a' + Z16 C rész táblajavítás):**
   * Mielőtt egyetlen mondatot is „szépítenénk”, a Z16-ban lebukott számfelmondó sablonokat (`d12.*`, `d13.*`, `s5.hid.*`, `s6.min.*`, `s9.osz.*` összegző mondatai) [T] lecserélem rövid, számszerű ténycímkékre [K].
   * Az `md/kizart.py` és `md/kereszthiv.py` tábláiban (`Z16 C rész`) [T] megszüntetem a rövid adatcellák (pl. „A TSK utalása innen…”, „Szó keresése: …”) lábjegyzetbe emelését: ezek maradjanak a cellában, lábjegyzetbe csak a 80 karakternél hosszabb, valódi szöveges indoklások kerüljenek, deduplikálva [K].
3. **9–12. óra — Gépi kapuk (`mondat_kapu.py`) és a teljes leltár egyszeri emberi/AI átolvasása:**
   * Megírom a kész Markdownon futó reguláris és nyom-alapú kapukat (írásjel-torlódás, mondatkezdő szám, névelő, $n=1$ többes szám, halott sablonkulcsok) [K].
   * Egyetlen dedikált olvasó session végigmegy a 3 lap egyesített mondatleltárán, és súlyosság szerint besorolja az összes maradék hibát [K].
4. **13–20. óra — Kötegelt javítás hibafajtánként + **MEGÁLLÁSI MÉRÉS (20. óra)**:**
   * Hibafajtánként (1. `M-KÉTFORRÁS` / hamis állítások és el nem sülő kulcsok mint a `#114`; 2. `M-RÁRAKÓDÁS` / írásjelek; 3. névelők és szórend; 4. `M-BELSŐSZÓ` / Strong-számok feloldása szóalakkal a jegyzetekben, lásd `Z16 2/116`) [T] javítjuk a sablonokat és az `md/` elágazásokat, minden lépésben a 90 másodperces kapuval ellenőrizve [K].
   * **20. óra: Stop-loss mérés.** Ha a 3 lapon a nyitott generátorhibák száma <10, folytatjuk. Ha >10 vagy új hibák termelődtek, a 21–28. órában az összes maradék prózai összekötő blokkot (`olvasoi_bekezdes`) [T] táblafejlécre cseréljük az `md/*` modulokban [K].
5. **21–28. óra — Maradék egyedi esetek, kézi próza javítása és teljes CI:**
   * A kézi forráshibák (pl. `Z15 Új lelet 5.`: Róm 10:7 „Az tény”, `Z15 Új lelet 3.`: Jel 8:11 vs 9:11) [T] javítása, a teljes 50 perces tesztsor (`regresszio.py` mérce frissítésével) lefuttatása [T, K].
6. **29–30. óra — Végső, tiszta lapolvasás és kiadási jóváhagyás (`bemenet/jovahagyas.py`):**
   * **Mikor lát a szerkesztő kiadható lapot?** A **20. session-óra végén** látja az első, szerkezetileg megtisztított, kiadásra alkalmas TEREMT-001 és HAMART-001 lapot, a **30. session-óra végén** pedig mindhárom (TEREMT-001, HAMART-001, ISTENTISZT-001) végleges, gépi kapukkal lezárt, kiadható lexikonlapot [K].
