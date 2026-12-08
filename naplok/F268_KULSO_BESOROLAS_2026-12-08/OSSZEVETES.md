# F268: a kártyák útbesorolása, három külső modell és a mi besorolásunk összevetése

**Lelet:** a 132 eldöntött kártyából mindhárom modell **99** kártyán ért egyet velünk (75.0%); legalább kettő eltér tőlünk **19** kártyán. Modellenként az egyetértés: GPT-6.2 Astra 109/132, GPT-5.3 Codex 107/132, Gemini 4 Argon 117/132. A szerkesztőre váró 2 kártya (`vers.bsb`, `vers.nave`) külön sor, nem számít bele.

Egyetértés = azonos „kell” érték (igen / nem). A modell „kérdéses” értéke és a hiányzó TSV-sor eltérésnek számít. A mi oldalunk: `naplok/F268_OLVASO_TERV.md` 2.8–2.10. A modellek vakon kapták a kérdést (a „Válaszoló kártya”, a „Megjegyzés”, a ★ és az indok nélkül); a szövegük: `<név>_valasz.md`.

## Modellek

| rövid név | proveniencia |
|---|---|
| GPT-6.2 Astra | scope=a 134 kártya olvasói-út besorolása, vak / forras=OpenRouter openai/gpt-6.2-astra (kért: openai/gpt-6.2-astra), provider=OpenAI / költség=0.336204 USD / tokenek=8273+6337 / ts=2026-12-08T16-48-42 |
| GPT-5.3 Codex | scope=a 134 kártya olvasói-út besorolása, vak / forras=OpenRouter openai/gpt-5.3-codex (kért: openai/gpt-5.3-codex), provider=OpenAI / költség=0.13732775 USD / tokenek=8273+8775 / ts=2026-12-08T16-50-44 |
| Gemini 4 Argon | scope=a 134 kártya olvasói-út besorolása, vak / forras=OpenRouter google/gemini-4-argon (kért: google/gemini-4-argon), provider=Google / költség=0.185784 USD / tokenek=8406+7608 / ts=2026-12-08T16-52-50 |

TSV-sorok modellenként: GPT-6.2 Astra 134/134 (hiányzik az eldöntöttek közül: 0), GPT-5.3 Codex 134/134 (hiányzik az eldöntöttek közül: 0), Gemini 4 Argon 134/134 (hiányzik az eldöntöttek közül: 0)

## Kártyák, ahol legalább két modell eltér tőlünk

| kártya | mi | GPT-6.2 Astra | GPT-5.3 Codex | Gemini 4 Argon |
|---|---|---|---|---|
| `biblia.kjv` | igen (1) | igen; 1.9: A folyamatos KJV-szöveg a kérdés első felére válaszol; a szóillesztést a vers.kjv adja. | nem; –: A KJV-szintű kérdést a versszintű `vers.kjv` jobban célozza. | kérdéses; 1.9: A fejezetszintű KJV szövegváltozat hasznos a 1.9-hez, de a vers.kjv kártya a szó-párosítá… |
| `biblia.lxx` | igen (3) | nem; –: A megadott út a görög fordítói megoldást kérdezi; ehhez a vershez illesztett LXX-adat job… | nem; –: A teljes bibliaváltás nem szükséges a definiált utakhoz. | kérdéses; 3.5;3.8: Egész részen (3.8) hasznos lehet a Septuaginta szövegoszlopa, de a 3.5-öt a vers.lxx_csem… |
| `biblia.modern` | igen (1) | nem; –: A modern helyesírás nem oldja fel a régies szó jelentését; az alapszöveget másik kártya a… | kérdéses; –: Hasznos lehet, de nem ad közvetlen választ a megadott kérdésekre. | igen; 1.1;1.4: A Károli-szöveg olvasását (1.1) és a régies írásmód megértését (1.4) közvetlenül segítő s… |
| `biblia.tagnt` | igen (3) | nem; –: A vers görög szórendjét az eredeti szavak versnézetében érdemes megmutatni; külön görög f… | nem; –: A görög NT teljes szövegváltó nem része a kijelölt olvasói kérdéseknek. | kérdéses; 3.1;3.8: A görög ÚSZ fejezetszintű nézete a 3.8-hoz kapcsolódhat, de a vers-szintű kártyák (vers.p… |
| `biblia.tahot` | igen (3) | nem; –: A héber vers szórendjét a vers.heber_csempe átírással együtt adja. | nem; –: A héber OT teljes szövegváltó nem szükséges a kijelölt utakhoz. | kérdéses; 3.1;3.8: A héber ÓSZ fejezetszintű nézete a 3.8-hoz kapcsolódhat, de a vers.heber_csempe lefedi a … |
| `lex.miert_fontos` | nem | nem; –: A lelet részletes értékelése a cikké; a rövid azonosítást a kivonat elvégzi. | kérdéses; 4.2: Tematikus rövid magyarázatra alkalmas lehet, de kötés nem egyértelmű. | kérdéses; 4.2: A lexikonlap része (DT1074 szerint nem olvasó-elem), de a motívum rövid bemutatásánál (4.… |
| `szo.nyelvtani` | nem | igen; 3.4: Elkülönítési adatként kell ahhoz, hogy a nyelvtani szóhoz jelentéspont helyett szerepmagy… | igen; 3.4: A funkciószavak szerepének olvasói megértését támogatja. | igen; 2.5;3.4: Háttér- és szűrőfunkcióként kell, hogy a nyelvtani viszonyszavakat elkülönítse a lexikáli… |
| `szo.tbesg` | igen (2) | nem; –: A rövid görög szótári választ a magyar Strong-glossza adja; más önálló feladat nincs mega… | nem; –: Redundáns rövid görög szótár a meglévő magyar mag mellett. | nem; –: STEPBible angol rövid görög szótár; kiváltja a magyar Strong-glossza és a magyar Thayer. |
| `szo.tbesh` | igen (2) | kérdéses; 2.9;2.11: A bővítés többlete a magyar teljes szócikkhez képest és a helyi jelentésponttal való kapc… | nem; –: Redundáns bővített Strong-cikk, olvasói úthoz nem elsődleges. | nem; –: STEPBible angol héber szótár; kiváltja a magyar Strong-glossza és a magyar BDB. |
| `szo.ubs_dbh` | igen (2) | kérdéses; 2.9;2.11: Ha a helyi UBS-jelentés visszakereshető teljes forrása, lehet önálló szerepe; a kötés és … | kérdéses; 2.9: Teljes szótári mélységhez jó lehet, de duplikáció mértéke bizonytalan. | nem; –: Angol UBS héber szótár; nincs a DT991-ben, és a magyar BDB + SDBH lefedi a funkcióját. |
| `szo.ubs_dntg` | igen (2) | kérdéses; 2.9;2.11: Akkor ad többet a magyar Thayernél, ha a görög előfordulás UBS-értelmezését ellenőrizhető… | kérdéses; 2.9: Teljes szótári mélységhez jó lehet, de duplikáció mértéke bizonytalan. | nem; –: Angol UBS görög szótár; nincs a DT991-ben, és a magyar Thayer + SDGNT lefedi a funkcióját. |
| `t.bdb_igehely_javitas` | nem | kérdéses; 2.10: A pontos idézethelyhez kellhet háttéradatként; nem világos, hogy aktív korrekció vagy elv… | igen; 2.10: A pontos idézethelyekhez háttéradatként szükséges. | nem; –: Belső adatbázis-javítási tábla, munkaadat. |
| `t.karoli_variancia` | nem | igen; 2.6: A könyvenkénti fordítási változatosság hasznos bontás a Károli-alakok mögött, nem külön a… | igen; 2.16: Hamis párhuzam kimutatásához szükséges alapadat. | kérdéses; 2.6: Ha beépül a szo.karoli_alakok mögé a könyvenkénti szórást mutatni, akkor jó háttéradat, ö… |
| `t.motivum_kapcsolatok` | igen (1) | nem; –: Motívumok közti kapcsolatot tárol, a 4.3 viszont ugyanazon motívum igehelyeit kérdezi. | igen; 4.3: Motívumok közti kapcsolatok listázásának adatforrása. | kérdéses; 4.3: A 4.3-as kérdés igehely-kapcsolatokat kér (vers.kapcsolat), a motívumközi kapcsolatok ink… |
| `t.strong_parok` | nem | kérdéses; 5.6: A gyakori együttállás keresési javaslat lehet, de nem derül ki, hogy a kiválasztott pár v… | igen; 5.6: A szóegyüttállás-kereséshez közvetlen szükséges adat. | igen; 5.6: Háttéradatként kell: közvetlenül a 5.6-os kérdést (melyik versben áll együtt két eredeti … |
| `t.tematikus_sajat_szo` | nem | kérdéses; 4.3: A hely saját szava alátámaszthatja a kapcsolatot, de nem derül ki, van-e mellé olvasható … | igen; 4.3: Motívumon belüli kulcsszavas összekötéshez háttéradat. | nem; –: Be nem kötött belső munkatábla, nincs hozzá világos olvasói kérdés. |
| `t.visszhang_megfelelok` | nem | kérdéses; 3.5: Magyar magyarázata hasznos lehet, de nem ismert, ad-e az LXX-döntésen túl e kérdésre vona… | kérdéses; 3.5;4.3: Hasznos lehet visszhang-összevetésre, de útlekötés nem explicit. | nem; –: Ókori fordítások (Targum, Pesitta, Vulgata) kulcsszavai; nincs rá olvasói út a hat út köz… |
| `vers.lxx_par` | nem | kérdéses; 3.5: A 26 szóra korlátozott együttállás statisztikai támpont, de nem bizonyítja a helyi fordít… | kérdéses; 3.5: Statisztikai specialitás, szűkített készletű; olvasói haszon vegyes. | nem; –: Csak 26 héber szóra korlátozódó statisztika; túl töredékes az általános olvasói utakhoz, … |
| `vers.ubs` | igen (3) | kérdéses; 2.2;3.3: Előfordulási jelentést ad, de nyelve és a forrásjelölt magyar jelentésponton túli informá… | kérdéses; 3.3: Előfordulásjelentés hasznos, de a `vers.jelentespont` már erős fedés. | nem; –: Az angol UBS-szótár jelentése; nem magyar, és kiváltja a magyarított vers.jelentespont ká… |

## A szerkesztőre váró kártyák (a modellek ítélete)

- `vers.bsb`: GPT-6.2 Astra: nem; GPT-5.3 Codex: nem; Gemini 4 Argon: nem
- `vers.nave`: GPT-6.2 Astra: nem; GPT-5.3 Codex: nem; Gemini 4 Argon: nem

## Hiányzó út vagy útkérdés, amire a modell szerint nincs kártya (modellenként, a válasz 2. pontja)

### GPT-6.2 Astra

**2. Hiányok — nyolc olvasói kérdés.**

- **1.3:** „Mi történik ebben a fejezetben, és hol kezdődik a következő egység?” — nincs fejezetkalauz.
- **1.4:** „Mit jelent ez a régies magyar szó?” — a helyesírás korszerűsítése nem szómagyarázat.
- **1.7:** „Hogyan másolhatom ki ezt a verset a pontos igehellyel és kiadásjelöléssel?” — a vers szövege önmagában kevés.
- **2.16 / 5.3:** „E magyar szó mögött hol áll ugyanaz az eredeti szó, és hol egy másik?” — van párosítási adat, de nincs leírt, magyar szó felől csoportosító találatnézet.
- **2.15:** „Láthatom együtt egy szó összes helyét a helyi alakkal, Károli-párral és LXX-megfelelővel?” — a részadatokból nem áll össze ilyen leírású kártya.
- **5.5:** „Melyik motívumot találom meg ezzel a keresőszóval?” — a versnél megjelenő motívumjel nem motívumkereső.
- **5.6:** „Mely versekben áll együtt az általam megadott két eredeti szó?” — a gyakori párok statisztikája nem helylista tetszőleges párhoz.
- **6.1 / 6.2:** „Net nélkül a szövegen kívül pontosan mely szóadatokat nyithatom meg?” — ezt letöltési vagy elérhetőségi információ válaszolná meg, nem a szótár tartalomleírása.

### GPT-5.3 Codex

## 2) Hiányzó út/kérdés (max 8)
1. **1.3 fejezetkalauz**: nincs egyértelmű, nevesített kártya rá.  
2. **1.7 pontos idézés**: nincs külön idézés/másolás-formázás kártya.  
3. **5.1 igehely-keresés UI**: adatoldal van (`t.igehely_tartomany`), de olvasói blokk nem látszik.  
4. **6.1 offline elérhetőség státusza**: nincs „mi érhető el offline” jelzőkártya.  
5. **6.3 kis kijelzős olvashatóság**: nincs dedikált, olvasói információkártya.  
6. **3.8 egész részre kiterjesztett nézet**: nincs külön „kibontott rész” aggregátor kártya nevesítve.  
7. **4.5 lexikonlap-átlépés**: L rétegre mutató konkrét „nyitás” kártya nem azonosítható.

### Gemini 4 Argon

### 2. Hiányzó utak és olvasói kérdések (amire nincs kártya)
1. **1.2 és 5.1 (Navigáció és igehely-ugrás):** Nincs dedikált kártya a könyv/fejezet-választóhoz, a lapozáshoz és az igehely-ugró mezőhöz az `A0` rétegen.
2. **1.3 (Fejezetkalauz – DT1090):** Nincs olyan kártya a listában, amely egy fejezet tartalmi összefoglalóját vagy szerkezeti vázlatát adná.
3. **1.4 (Régies szó jelentése mai nyelven):** A `biblia.modern` csak a helyesírást modernizálja; nincs kifejezetten a Károli archaizmusait mai magyar szóval magyarázó szótárkártya.
4. **1.7 (Pontos idézés):** Hiányzik az idézetmásoló / hivatkozás-generáló funkciókártya.
5. **2.15 (Teljes konkordancia-nézet):** Nincs olyan kártya, amely az ÓSZ és ÚSZ összes előfordulását egymás alatt, a Károli-párral és az LXX-szel együtt listázná az `R3` rétegen (a `szo.usz` csak ÚSZ, a `vers.lxx_par` csak 26 szóra statisztika).
6. **2.16 (Hamis párhuzamok):** Nincs kártya, amely megmutatná, hogy az adott magyar Károli-szó mögött milyen *más* héber/görög szavak állnak még a Bibliában (a `szo.karoli_alakok` az irányt fordítva, az eredeti szótól a magyar felé mutatja).
7. **5.5 (Motívumkereső):** Nincs `kereses.motivum` kártya a keresőlapon (`K`), amellyel kulcsszóra vagy témára lehetne motívumot keresni.
8. **6.1–6.3 (Offline és mobil működés):** Ezek technikai és reszponzív keretfeltételek, amelyekhez nem tartozik (és nem is feltétlenül kell) külön tartalomkártya, de a kártyalistában nincs lefedve.

## A modellek 10-10 „leggazdagabb” kártyája (a válasz 3. pontja)

### GPT-6.2 Astra

**3. A tíz legtöbbet hozzáadó kártya**, a Károli-alapszöveget adottnak véve:

1. `vers.jelentespont` — Nemcsak helyi jelentést ad, hanem megkülönbözteti a szótárral igazolt értelmezést a közelítőtől.
2. `vers.par` — Láthatóvá teszi, melyik konkrét magyar szóra vonatkozik az eredeti szó elemzése.
3. `szo.bdb_apparatus` — A rövid héber glosszát ellenőrizhetővé teszi a teljes magyar szócikkben.
4. `szo.magyar_gorog` — A görög szónál ugyanígy megmutatja a helyi értelmezés viszonyát a többi jelentéshez.
5. `szo.karoli_alakok` — Megmutatja, hogy a helyben olvasott fordítás mennyire jellemző más előfordulásokban.
6. `vers.kh` — Megőrzi a Károli saját hivatkozási rétegét a külső gyűjteményektől elkülönítve.
7. `vers.macula_gorog` — A két teljes vers egymás mellé tétele helyett a vizsgált héber szóhoz illeszti a görög megfelelőt.
8. `vers.valtozat` — Segít elválasztani a fordítási különbséget az eltérő görög olvasattól.
9. `vers.nyelvtani` — Ott is értelmes magyarázatot ad, ahol egy szótári jelentés feltüntetése félrevezető lenne.
10. `lex.kivonat` — Az olvasó még a vers mellett eldöntheti, érdemes-e átlépnie a motívumcikkre.

### GPT-5.3 Codex

## 3) A 10 leginkább felületgazdagító kártya
- `szoveg.karoli` — az alap, minden út innen indul.  
- `vers.par` — a Károli–eredeti szókapcsolat a tanulmányozás magja.  
- `vers.jelentespont` — kontextusjelentés, gyors és releváns értelmezés.  
- `szo.szotar@g` — görög Strong magyar glosszával (nagy haszon/gyorsaság).  
- `szo.szotar` — héber oldalon ugyanez.  
- `szo.bdb_apparatus` — teljes, magyar BDB, versbeli pontkiemeléssel.  
- `vers.valtozat` — kritikai szöveg vs. fordítási alap eltérések, valódi mélység.  
- `vers.kh` — saját kereszthivatkozás, közvetlen bibliaolvasói érték.  
- `kereses.szo` — magyar szóalapú keresés ragozott alakokkal, napi használat.  
- `vers.motivum` — tematikus átjáró, ami olvasóból kutatót csinál.

### Gemini 4 Argon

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


## Javaslatok

<!-- JAVASLAT-MUTATO -->
| # | javaslat | állapot |
| --- | --- | --- |
| 1 | a 19 vitatott kártya kipróbálása a kísérleti olvasófelület vitatott csoportjában | #268 |
| 2 | a négy angol szótár (szo.tbesg, szo.tbesh, szo.ubs_dbh, szo.ubs_dntg) és a vers.ubs szükségességének újranézése a kísérleti felületen | #268 |
| 3 | kártya a hamis párhuzam (2.16) és a „két szó egy versben” (5.6) kérdéshez a t.karoli_variancia, ill. a t.strong_parok adatából | #268 |
| 4 | a szo.nyelvtani visszavétele a kell-kártyák közé | elvetve: a vers.nyelvtani helyettesíti (naplok/F268_OLVASO_TERV.md 2.9), a modellek ezt nem látták |
| 5 | a bibliaválasztók (biblia.tahot, biblia.tagnt, biblia.lxx) elhagyása | elvetve: a választó navigáció, nem tartalom; a csempe nem helyettesíti |
<!-- /JAVASLAT-MUTATO -->
