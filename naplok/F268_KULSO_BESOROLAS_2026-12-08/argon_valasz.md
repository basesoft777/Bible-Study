<!-- proveniencia: scope=a 134 kártya olvasói-út besorolása, vak | forras=OpenRouter google/gemini-4-argon (kért: google/gemini-4-argon), provider=Google | költség=0.185784 USD | tokenek=8406+7608 | ts=2026-12-08T16-52-50 -->
### 1. A besorolás elvei (összefoglaló a TSV-hez)
A 134 kártya tételes értékelése a válasz végén lévő TSV-ben található. A döntések fő szempontjai:
- **Lexikon-szakaszok (`lex.*`):** A DT1074 szabály szerint a motívumcikk megjelenítése nem része az olvasónak. Csak a rövid kivonat (`lex.kivonat`) kell a 4.2-es kérdéshez az olvasó R2 rétegén; minden más szakasz az `L` réteg (külső lexikonlap) belső része, így az olvasóban „nem”.
- **Munkatáblák (`t.*`):** A minőségminták, javítási naplók és Sefaria-azonosítók belső munkaadatok („nem”). Kivételt képeznek azok a táblák (`t.bdb_karoli`, `t.strong_parok`, `t.frazis_pozicio` stb.), amelyek közvetlen adatforrásként szolgálnak egy-egy explicit olvasói kérdéshez (pl. 2.10, 5.6) vagy a felület működéséhez („igen, háttéradatként”).
- **Nyelvi és tartalmi szűrés:** A DT991 alapján a klasszikus angol szótárak (BDB, Thayer, LSJ, SDBH/SDGNT) „angol eredeti” jelöléssel maradnak („igen”), de a redundáns angol segédszótárak (Mounce, STEPBible, SECE, UBS, TW) kiszűrve („nem”), mivel van teljes magyar BDB, Thayer és 100%-os magyar Strong-glossza. A patrisztikai, rabbinikus, targumi és középkori apparátusra nincs olvasói út definiálva („nem”).

### 2. Hiányzó utak és olvasói kérdések (amire nincs kártya)
1. **1.2 és 5.1 (Navigáció és igehely-ugrás):** Nincs dedikált kártya a könyv/fejezet-választóhoz, a lapozáshoz és az igehely-ugró mezőhöz az `A0` rétegen.
2. **1.3 (Fejezetkalauz – DT1090):** Nincs olyan kártya a listában, amely egy fejezet tartalmi összefoglalóját vagy szerkezeti vázlatát adná.
3. **1.4 (Régies szó jelentése mai nyelven):** A `biblia.modern` csak a helyesírást modernizálja; nincs kifejezetten a Károli archaizmusait mai magyar szóval magyarázó szótárkártya.
4. **1.7 (Pontos idézés):** Hiányzik az idézetmásoló / hivatkozás-generáló funkciókártya.
5. **2.15 (Teljes konkordancia-nézet):** Nincs olyan kártya, amely az ÓSZ és ÚSZ összes előfordulását egymás alatt, a Károli-párral és az LXX-szel együtt listázná az `R3` rétegen (a `szo.usz` csak ÚSZ, a `vers.lxx_par` csak 26 szóra statisztika).
6. **2.16 (Hamis párhuzamok):** Nincs kártya, amely megmutatná, hogy az adott magyar Károli-szó mögött milyen *más* héber/görög szavak állnak még a Bibliában (a `szo.karoli_alakok` az irányt fordítva, az eredeti szótól a magyar felé mutatja).
7. **5.5 (Motívumkereső):** Nincs `kereses.motivum` kártya a keresőlapon (`K`), amellyel kulcsszóra vagy témára lehetne motívumot keresni.
8. **6.1–6.3 (Offline és mobil működés):** Ezek technikai és reszponzív keretfeltételek, amelyekhez nem tartozik (és nem is feltétlenül kell) külön tartalomkártya, de a kártyalistában nincs lefedve.

### 3. A 10 kártya, amitől a felület a leggazdagabb lenne
1. **`szo.bdb_apparatus`** — Magyar nyelven egyedülálló módon adja a teljes tudományos héber szótárt, ráadásul kontextusfüggően (az adott versre érvényes jelentéspontot kiemelve).
2. **`szo.magyar_gorog`** — A teljes Thayer-szótár magyarul, a versben érvényes jelentéspont kiemelésével pótolhatatlan újszövetségi egzegézis-eszköz.
3. **`vers.jelentespont`** — Az olvasó szótárazás nélkül, azonnal a vers szövegkörnyezetében látja a szavak ott érvényes, pontosított jelentését.
4. **`szo.ebben`** — Egyetlen koppintásra (`R1`) összeköti a Károli-szót az eredeti alakkal és a rövid jelentéssel, ez a szótanulmányozás alapja.
5. **`szo.karoli_alakok`** (és `@g`) — Megmutatja a Károli-fordítás konzisztenciáját vagy szórását, ami a magyar bibliaolvasónak máshol nem elérhető konkordanciális tudás.
6. **`vers.valtozat`** — Tisztázza a Textus Receptus (Károli alapja) és a modern kritikai szöveg (NA28) eltéréseit, megelőzve a félreértéseket a szavankénti elemzésnél.
7. **`vers.morf_hu`** (és `vers.gorog_morf`) — A puszta morfológiai kódok helyett magyarul feloldott igealakokat ad, így nyelvtani előképzettség nélkül is érthető a szöveg.
8. **`szo.lxx_bridge`** (és `szo.heber_hatter`) — Áthidalja az Ó- és Újszövetség nyelvi világát a Septuaginta-megfelelők bemutatásával.
9. **`vers.nyelvtani`** — Tehermentesíti a szótári nézetet azáltal, hogy a viszonyszavakat (névelő, kötőszó, tárgyjelölő) funkciójuk szerint magyarázza a versben.
10. **`vers.kh`** — A Károli saját, történetileg hitelesített kereszthivatkozás-rendszerét adja vissza közvetlenül a szöveg mellett.

```tsv
kartya	kell	utak	indok
biblia.kjv	kérdéses	1.9	A fejezetszintű KJV szövegváltozat hasznos a 1.9-hez, de a vers.kjv kártya a szó-párosítással pontosabban válaszol rá.
biblia.lxx	kérdéses	3.5;3.8	Egész részen (3.8) hasznos lehet a Septuaginta szövegoszlopa, de a 3.5-öt a vers.lxx_csempe és vers.macula_gorog már lefedi.
biblia.modern	igen	1.1;1.4	A Károli-szöveg olvasását (1.1) és a régies írásmód megértését (1.4) közvetlenül segítő szövegváltozat.
biblia.tagnt	kérdéses	3.1;3.8	A görög ÚSZ fejezetszintű nézete a 3.8-hoz kapcsolódhat, de a vers-szintű kártyák (vers.par, vers.eredeti) lefedik a 3.1-et.
biblia.tahot	kérdéses	3.1;3.8	A héber ÓSZ fejezetszintű nézete a 3.8-hoz kapcsolódhat, de a vers.heber_csempe lefedi a 3.1-et.
kereses.frazis	igen	5.2	Közvetlenül válaszol a magyar kifejezésre történő keresés kérdésére a keresőlapon.
kereses.heber	igen	5.4	Közvetlenül biztosítja a héber szóra/kifejezésre való keresést a Károli-megfelelőkkel.
kereses.strong	igen	5.3;5.4	Alapvető keresőfunkció eredeti szóra (Strong-szám alapján) és annak Károli-fordításaira.
kereses.szo	igen	5.2;5.3	Magyar szóra (ragozott alakokra is) keres, ami a 5.2 és 5.3 kérdések alapja.
lex.1	nem		A motívum-lexikonlap belső szakasza; a DT1074 szerint a motívumcikk megjelenítése nem része az olvasónak.
lex.10	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.11	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.12	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.1_1	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.1_2	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.1_3	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.1_4	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.1_5	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.2	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.2_1	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.3	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.4	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.4_1	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.4_10	nem		A lexikonlap belső alszakasza; az olvasóban a szo.kiejtes kártya látja el ezt a funkciót.
lex.4_11	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.4_12	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.4_13	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.4_14	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.4_2	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.4_3	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.4_4	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.4_5	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.4_6	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.4_7	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.4_8	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.4_9	nem		A motívum-lexikonlap belső alszakasza; nem része az olvasónak (DT1074).
lex.5	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.6	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.6_minosites	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.7	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.7_alatamasztas	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.8	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.9	nem		A motívum-lexikonlap belső szakasza; nem része az olvasónak (DT1074).
lex.egyszeru_kolofon	nem		A lexikonlap készítési adata; nem része a bibliaolvasó felületnek.
lex.jelmagyarazat	nem		A lexikonlap saját jelmagyarázata; nem az olvasó része.
lex.kivonat	igen	4.2;4.5	Pontosan megválaszolja a 4.2 kérdést (mi ez a motívum röviden), és átvezethet a teljes lexikonlapra (4.5).
lex.kolofon	nem		A lexikonlap kolofonja; nem része az olvasónak (DT1074).
lex.miert_fontos	kérdéses	4.2	A lexikonlap része (DT1074 szerint nem olvasó-elem), de a motívum rövid bemutatásánál (4.2) hasznos kiegészítő lehet.
lex.tartalom	nem		A lexikonlap belső tartalomjegyzéke; nem része az olvasónak (DT1074).
szo.bdb_angol	igen	2.11	A DT991 szerint a BDB angol eredetiben megmarad a szó-lapon (R3) a 2.11 kérdés megválaszolására.
szo.bdb_apparatus	igen	2.9	★ Magyarul csak itt elérhető teljes BDB-szócikk a versben érvényes jelentéspont kiemelésével.
szo.ebben	igen	2.1;2.2;2.5;6.2	Alapkártya az R1 rétegen: azonnal megadja az eredeti szót, az adott versbeli alakot, a Károli-párt és a glosszát.
szo.elofordulas	igen	2.7	Megválaszolja, hányszor és hány könyvben fordul elő a héber szó.
szo.elofordulas@g	igen	2.7	Megválaszolja, hányszor és hány könyvben fordul elő a görög szó.
szo.heber_hatter	igen	2.8	Közvetlenül válaszol a görög szó héber (Septuaginta) hátterére vonatkozó kérdésre.
szo.karoli_alakok	igen	2.6	★ Megmutatja, milyen magyar szavakkal és milyen gyakran fordítja a Károli az adott héber szót.
szo.karoli_alakok@g	igen	2.6	★ Megmutatja, milyen magyar szavakkal és milyen pontosan fordítja a Károli az adott görög szót.
szo.kiejtes	igen	2.4;6.2	Közvetlenül válaszol a szó magyaros kiejtésére vonatkozó kérdésre.
szo.lsj	igen	2.11;2.13	A DT991 szerint „angol eredeti” jelöléssel megmarad, és egyedül ez válaszol a Biblián kívüli klasszikus görög jelentésre (2.13).
szo.lxx_bridge	igen	2.8	Közvetlenül megadja a héber szó görög megfelelőit a Septuagintában.
szo.magyar_gorog	igen	2.9	★ A teljes Thayer-szócikk magyarul, a versben érvényes pont kiemelésével; egyedülálló tartalom a 2.9-re.
szo.mcged	nem		Angol rövid szótár (Mounce), amelyet kivált a 100%-ban magyar Strong-glossza (szo.szotar@g) és a magyar Thayer.
szo.nyelvtani	igen	2.5;3.4	Háttér- és szűrőfunkcióként kell, hogy a nyelvtani viszonyszavakat elkülönítse a lexikális szavaktól a szó-panelen.
szo.oshl	nem		Technikai azonosító (TWOT/BDB kód), önmagában nem válaszol olvasói kérdésre.
szo.oshl_csalad	igen	2.12	★ Magyar glosszával mutatja be a héber szó gyökcsaládját és rokon szavait.
szo.rokon_nyelvek	igen	2.14	Közvetlenül válaszol az arab, szír és etióp rokon szavakra vonatkozó kérdésre a BDB alapján.
szo.sdbh	igen	2.12	A DT991 szerint a szemantikai domén (SDBH) megmarad a szó-lapon, és a 2.12 (jelentésmező) kérdésre válaszol.
szo.sdgnt	igen	2.12	Az újszövetségi szemantikai domén (SDGNT) a 2.12 (jelentésmező) kérdésre válaszol a szó-lapon.
szo.sece_g	nem		A Strong rövid angol szócikke felesleges, mivel a szo.szotar@g már 100%-ban magyarul adja ugyanezt.
szo.sece_h	nem		A Strong rövid angol szócikke felesleges, mivel a szo.szotar magyarul adja ugyanezt.
szo.szotar	igen	2.1;2.3;6.2	Alapvető héber Strong-szótári alak és magyar glossza az R1 rétegen (offline is).
szo.szotar@g	igen	2.1;2.3;6.2	100%-ban magyar görög Strong-szótári glossza az R1 rétegen (offline is).
szo.tbesg	nem		STEPBible angol rövid görög szótár; kiváltja a magyar Strong-glossza és a magyar Thayer.
szo.tbesh	nem		STEPBible angol héber szótár; kiváltja a magyar Strong-glossza és a magyar BDB.
szo.thayer	igen	2.11	A DT991 szerint a Thayer angol eredetiben megmarad a szó-lapon a 2.11 kérdéshez.
szo.tw_g	nem		Angol nyelvű fordítói segédlet (translationWords), nincs a DT991-ben felsorolt megtartandó angol szótárak között.
szo.tw_h	nem		Angol nyelvű fordítói segédlet (translationWords), nem szerepel a DT991-ben és magyar szótárak kiváltják.
szo.ubs_dbh	nem		Angol UBS héber szótár; nincs a DT991-ben, és a magyar BDB + SDBH lefedi a funkcióját.
szo.ubs_dntg	nem		Angol UBS görög szótár; nincs a DT991-ben, és a magyar Thayer + SDGNT lefedi a funkcióját.
szo.usz	igen	2.7;2.15	Az ÚSZ-előfordulásokat listázza versekkel, ami a 2.7-re (és részben a 2.15-re) válaszol.
szoveg.karoli	igen	1.1;6.1;6.3	Maga az alapnézet (A0) Károli-szövege, amely nélkül nincs olvasófelület.
szoveg.par	igen	2.1;3.2	Alapvető interakciós blokk: a Károli-szó és az eredeti szó párosítása, amely koppintásra megnyitja az R1 réteget.
t.bdb_aranyminta	nem		Belső minőségbiztosítási munkaadat, az olvasónak nincs rá szüksége.
t.bdb_forras_javitas	nem		Belső szerkesztői javítási napló, munkaadat.
t.bdb_igehely_javitas	nem		Belső adatbázis-javítási tábla, munkaadat.
t.bdb_jp_sefaria	nem		Technikai hivatkozás-azonosító (Sefaria), munkaadat.
t.bdb_karoli	igen	2.10	Háttéradatként kell: pontosan a 2.10-es kérdéshez (hol idézi a szótár a szót, és mi áll ott a Károliban) szolgáltat adatot.
t.frazis_pozicio	igen	3.2;5.2	Háttéradatként kell a több szóból álló kifejezések és szó-párok pontos felületi kiemeléséhez.
t.igehely_tartomany	igen	1.5;1.8;5.1	Háttéradatként kell az igehely-tartományok gépi feloldásához a kereszthivatkozásoknál és a keresőben.
t.jeloltek	nem		Belső szerkesztői döntésnapló a kizárt helyekről, munkaadat.
t.karoli_strong_kivonat	nem		Mintakivonat (munkaadat), nem teljes olvasói tartalom.
t.karoli_variancia	kérdéses	2.6	Ha beépül a szo.karoli_alakok mögé a könyvenkénti szórást mutatni, akkor jó háttéradat, önállóan munkaadat.
t.kiejtes_heber_kivetelek	igen	2.4	Háttéradatként kell a szo.kiejtes és vers.eredeti kártyák pontos működéséhez.
t.lexikon_hivatkozasok	nem		A lexikonlap belső szótári hivatkozásai; a lexikonlap nem része az olvasónak (DT1074).
t.motivum_kapcsolatok	kérdéses	4.3	A 4.3-as kérdés igehely-kapcsolatokat kér (vers.kapcsolat), a motívumközi kapcsolatok inkább a lexikonlapra (L) tartoznak.
t.strong_parok	igen	5.6	Háttéradatként kell: közvetlenül a 5.6-os kérdést (melyik versben áll együtt két eredeti szó) szolgálja ki.
t.tematikus_sajat_szo	nem		Be nem kötött belső munkatábla, nincs hozzá világos olvasói kérdés.
t.thayer_aranyminta	nem		Belső minőségbiztosítási minta a Thayer-fordításhoz, munkaadat.
t.visszhang_megfelelok	nem		Ókori fordítások (Targum, Pesitta, Vulgata) kulcsszavai; nincs rá olvasói út a hat út között.
t.visszhang_tanuk	nem		Ókori értelmezők adatai; a recepciótörténetnek nincs olvasói útja a tervben.
vers.atyak	nem		Egyházatyák magyarázatai; egyik olvasói út sem kérdez rá a patrisztikai recepcióra.
vers.bsb	nem		A BSB angol fordításra nincs kérdés (a 1.9 kifejezetten a King James-fordítást kéri, amit a vers.kjv ad).
vers.eredeti	igen	2.1;2.3;2.4;3.1;3.8	Vers-szinten (R2) adja az eredeti szót, kiejtést és rövid jelentést; a 3. út alapja.
vers.glossa	nem		Középkori Glossa Ordinaria jegyzet; nincs rá olvasói út vagy kérdés.
vers.gorog_morf	igen	2.5;3.4;3.8	★ Magyarul feloldva adja a görög szó igealakját és szófaját, ami elengedhetetlen a 2.5 és 3.4 kérdésekhez.
vers.heber_csempe	igen	3.1;3.8	A héber szöveget adja szavanként, átírással a vers-szintű tanulmányozáshoz (R2).
vers.jelentespont	igen	2.2;3.3;3.8	★ A 3. út egyik fő kapcsolója: megadja a szó adott versben érvényes jelentését a forrás jelölésével.
vers.kapcsolat	igen	4.3	Közvetlenül válaszol a 4.3 kérdésre (mely más helyek tartoznak ugyanehhez a motívumhoz).
vers.karoli	igen	1.1;3.2;3.8	A Károli-vers szövege a vers-nézetben (R2) és a találati listákban.
vers.kh	igen	1.5	★ A Károli saját, ellenőrzött kereszthivatkozásai; közvetlenül válaszol az 1.5 kérdésre.
vers.kjv	igen	1.9	Pontosan válaszol az 1.9 kérdésre: KJV szöveg szavanként, Strong-számokkal az eredetihez kötve.
vers.lxx_csempe	igen	3.5;3.8	A Septuaginta görög szövegét adja a vershez a 3.5-ös (LXX) kapcsoló részeként.
vers.lxx_dontes	igen	3.5	★ Magyarul magyarázza meg, hogyan és miért úgy fordította a Septuaginta a kulcsszót; pont a 3.5-re felel.
vers.lxx_par	nem		Csak 26 héber szóra korlátozódó statisztika; túl töredékes az általános olvasói utakhoz, inkább lexikon-adat.
vers.lxx_szavak	igen	3.5;3.8	A Septuaginta szavait adja elemzéssel a 3.5-ös kérdés elmélyítéséhez.
vers.lxx_tobblet	igen	3.5;3.7	Közvetlenül válaszol a Septuaginta többleteire és számozási eltéréseire (3.5, 3.7).
vers.lxx_versszam	igen	3.7	Megadja a vers helyét/számát a Septuagintában (3.7).
vers.macula_gorog	igen	3.5;3.8	A héber szóhoz illeszti a görög (LXX) megfelelőt; az LXX-kapcsoló (3.5) kulcseleme.
vers.macula_morf	nem		Nyers morfológiai kód; kiváltja a magyarul feloldott vers.morf_hu kártya.
vers.morf_hu	igen	2.5;3.4;3.8	★ A héber igealak magyarul feloldva; közvetlenül válaszol a 2.5 és 3.4 kérdésekre.
vers.motivum	igen	4.1;4.5	Megmutatja, tartozik-e a vers egy motívumhoz (4.1), és innen lehet továbblépni a lexikonlapra (4.5).
vers.nave	nem		99,5%-ban angol nyelvű témagyűjtemény, nem felel meg a „magyarul ad választ” mércének, és nincs a DT991 kivételei között.
vers.nyelvtani	igen	3.4;3.8	★ Pontosan a 3.4 kérdés második felére válaszol (mit tesz itt a névelő, kötőszó, tárgyjelölő).
vers.par	igen	3.1;3.2;3.8	A 3. út „Károli-pár” kapcsolójának (3.2) alapja: a Károli-szó mellett mutatja az eredeti szót és Strong-számát.
vers.rabbinikus	nem		Rabbinikus szöveghelyek (Talmud, Midrás); nincs rá olvasói út vagy kérdés.
vers.tanulmany	igen	4.4;4.5	Közvetlenül válaszol a 4.4 kérdésre (van-e tanulmány erről a versről), és átvezet az L rétegre (4.5).
vers.targum	nem		Arám targum-fordítások; egyik olvasói út sem kérdez rá.
vers.tipnr	igen	1.6	A vers tulajdonneveit (személyek, helyek) azonosítja, közvetlenül válaszolva az 1.6 kérdésre.
vers.tsk	igen	1.8	A hagyományos külső kereszthivatkozás-gyűjteményt (TSK) adja az 1.8 kérdéshez.
vers.ubs	nem		Az angol UBS-szótár jelentése; nem magyar, és kiváltja a magyarított vers.jelentespont kártya.
vers.valtozat	igen	3.6	★ Pontosan válaszol a 3.6 kérdésre: megmutatja a Károli (TR) és a modern kritikai szöveg (NA28) eltéréseit.
vers.verslancok	nem		Egyházatyai versláncok; nincs rá olvasói kérdés (hacsak nem tekintjük az 1.8 részének, de az a hagyományos TSK-ra utal).
vers.versszamozas	igen	3.7	Közvetlenül válaszol a 3.7 kérdésre (eltérő versszámozás a héber MT és az angol KJV között).
vers.vulgata	nem		Latin Vulgata szöveg; egyik olvasói út sem kérdez rá a latin fordításra.
```
