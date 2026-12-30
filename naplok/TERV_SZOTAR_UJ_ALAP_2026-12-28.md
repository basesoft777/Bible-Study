# A szótárjavítás új alapja: terv (2026-12-28)

*Állapot: a szerkesztő elfogadta (2026-12-28: „A tervet elfogadtam.”); a próba indulásáról 2026-12-30-án döntött: előbb a BDB, legfeljebb 15 USD Batch-kerettel (DT-F241dpk). A kiadás 2026-12-29-én megtörtént.*

*Tervező: claude-fable-5-2. Csak olvasó mérésekre épül; a terv megírásáig a repóban semmi nem változott.*
*proveniencia: scope=main `d751f8313` (kiadás előtti állapot); `naplok/F241_IRANYITAS.md`, `DONTESEK.md` DT1266–DT1306, `NYITOTT_FELADATOK.md` N331–N359, `naplok/ELSZAMOLAS_meres/JELENTES.md`, `adat/szamlalo_meresek.tsv`, `naplok/SQL_SZOTARKEZELES_TERV_2026-12-24.md`, `naplok/KOZVETETT_TANU_meres/JELENTES.md`, a szótári táblák; a Batch API és a felhő hivatalos dokumentációja | forras=négy olvasó Sonnet-alágens és saját olvasás | ts=2026-12-28*

## Context
- **Feladat** (a szerkesztő, 2026-12-28, szó szerint): „a mostani kiadás ágon már nem javítunk szótárt, csak a lapon látszók javulnak. Igy teszünk minden küszöb fölötti lapnál. […] A probléma: túlságosan nagy az időigény és a token költség. A mostani módszer nem hatékony, egy későbbi kör mindig előás valamit. Szerintem új alapokra kell helyezni, ennek vagy a Tervezője.”
- **Az ellenvetésekre** (SQL magában keveset gyorsít; a Supabase nem a lassú részre válaszol; a mag nem vihető a felhőbe): „Elfogadom az ellenvetéseket. Hozd elém a tervet , konkrétan mérésekre és adatokra alapozva.”
- **Cél:** olyan alap, amelyben a szótár hibáit egyszer, teljes körben találjuk meg, a „kész” mérhető, és a munka túlnyomó része szkript és Batch, nem ügynök-session.

## Két kérdésedre
- **„ez valamiféle index?”** Igen. A szótár szövege ott marad, ahol ma (TSV a gitben). Mellé gépi tárgymutató épül, amelyben minden héber és görög szó, igehely és jel saját címet és állapotot kap. Bármikor újraépíthető, nem új adatpéldány. Tartósan csak a leletnapló és a döntések tárolódnak.
- **„ezzel hibátlan adatokra is költünk?”** Igen, de keveset, és csak egyszer. A gépi összevetés tokent nem fogyaszt. A teljes olvasást a legolcsóbb modell végzi (becslés: 0,75–1,3 USD mindkét szótárra); drágább modell és session csak a megjelölt szakaszt látja. Változatlan szakaszt nem olvasunk újra. Cserébe a hibátlannak látszó részről mért számunk lesz (szökési arány); ma azért talál minden kör újat, mert csak ott néztünk, ahol egy mérő jelzett.

## 1. Mit mutatnak a mérések a mai módszerről
| Megfigyelés | Szám | Forrás |
|---|---|---|
| A később talált szótári tételek eredete (76 tétel, N331–N359) | 28 régi, a javítástól független hiba (ebből 17-et ítélő vagy olvasó mellékesen talált); 12 a javítás saját hibája; 17 mérő-, teszt- vagy eszközhiba; 19 egyéb | `NYITOTT_FELADATOK.md` 185–213; a besorolás egy alágens olvasata, független ellenőrzés nélkül |
| Az ellenőri körök nem zárnak | 33 jelentésből 32 eltéréssel zárt; 14 újraellenőrzésből 0 tiszta | `F241_IRANYITAS.md` 967 (repón kívüli felmérésből átvett) |
| A vak minta hibája teljes listaátnézést szül | 729-ből 1 → 2085 csere átnézése; 171-ből 2 → 4190 sor; 691-ből 17, majd 130-ból 12 → a lánc kimaradt (641 szó); 150-ből 17 | DT1285, DT1295, DT1282, DT1292, DT1304 |
| A mérők pontossága többnyire nem mért | 26 szótári okból 9-nél van szám; a legrosszabb 0,16 és 0,39 | `adat/szamlalo_meresek.tsv` |
| Lánconként saját eszközpark | 33–45 szkript és folt láncanként, ebből 9–18 folt | `claude/f241-foproba-elokeszites`, `naplok/BEOLVASZTAS/` (fájlszám) |
| Az ítélet nem jut el az adatig | 8962 bevitelre való ítéletsorból 935 bevitt (2026-12-23) | `naplok/ELSZAMOLAS_meres/JELENTES.md` 3 |
| A token a sessionökben megy el | a fő sessionök 78% (413,6 M, ebből 406 M gyorsítótár-olvasás), a független ellenőr 12% (61,4 M); egy ítélő 227–304 ezer token | `F241_IRANYITAS.md` 422; N351 |

**Következtetés:** a visszatérő leletek harmada régi hiba, amelyet soha senki nem keresett teljes körben; ötöde a mérők és eszközök hibája. A drága rész a sessionökben végzett keresés és ellenőrzés.

## 2. A leltár (kiadás előtti állapot; a kiadás után újramérendő)
| | BDB | Thayer |
|---|---|---|
| szócikk / szakasz | 8099 / 36 621 | 5426 / 17 220 |
| karakter, angol / magyar | 6,24 M / 6,49 M | 4,41 M / 4,58 M |
| héber futam / görög futam (angol oldal) | 160 064 / 6476 | 3467 / 100 870 |
| igehely-hivatkozás | 162 054 | 64 679 |
| ׳ jel / „[…]” jel a magyarban | 16 686 / 2481 | 0 / 0 |
| páratlan zárójelű cella, angol / magyar | 2035 / 1621 | 659 / 666 |

- Együtt 53 841 szakasz, 21,7 millió karakter két nyelven, kb. 515 ezer külön címezhető elem. Az LSJ 5522 szócikk, 6,29 M karakter, magyarul 2 sor.
- **A lapokon ennek töredéke látszik:** a hat küszöbös lap szócikk-kártyáin 17 BDB- és 11 Thayer-szócikk áll (kártyacímek, alsó becslés). A lap forrásnyomát az `eszkozok/lapgen/nyom.py` írná, de nyomfájl nincs a repóban.
- **Tanúk:** a bibliai szövegtanúk a repóban vannak (TAHOT, TAGNT, Macula, LXX-párok, Károli); a Sefaria-BDB a repón kívül (VPS-archívum: sefaria 696,7 MB, bdb 186,3 MB). A Thayerhez kézzel átnézett, teljes, szabad forrást a független keresés sem talált; két gépi felismerésű teljes szöveg és egy részleges, kézzel javított átirat van (13. pont).

## 3. Az új alap hat eleme
1. **Elemleltár.** A cellák szövegét egy felbontó elemekre szedi (héber és görög futam, hivatkozás, jel, sima szöveg). A hivatkozásokat a meglévő `*_vers_jelentes` táblák `poz` és `nyers` mezője adja. A leltár a git TSV-iből minden futáskor újraépül SQLite-ban (a Python része; a tíz szótári tábla betöltése mérve 1,5 mp). Az elsődleges adat a gitben marad.
2. **Gépi tanú-összevetés minden elemre, token nélkül.** Minden hivatkozás és héber alak állapotot kap: egyezik, eltér, tanú nélkül. Ez a mai 26 külön mérő helyére lép, SQL-lekérdezésként, mért pontossággal.
3. **Batch-olvasó minden szakaszra egyszer, lépcsőben.** Elsőként a legolcsóbb modell olvas mindent; drágább modell csak azt a szakaszt kapja, amelyet az olcsó modell vagy a gépi összevetés megjelölt. Rögzített szempontlistával, szerkezetes kimenettel jelöl, nem javít. Azt keresi, amit a tanú nem lát: fordítási eltérés, kiesett szó, rossz helyre került jel, kódtöredék. Az olvasottság a szakasz szövegének lenyomatához kötött: változatlan szakaszt nem olvasunk újra. Hogy az olcsó modell szűrőnek elég-e, azt a próba méri.
4. **Egy leletnapló.** Minden jelzés elemhez kötött sor, futásonként külön, csak hozzáfűzött fájlban a gitben (így két session nem ír közös fájlt). A döntés hibaosztályra szól, nem sorra. Az „elbírálatlan” egy lekérdezés: jelzés döntés nélkül.
5. **Mérce.** Egy szótár kész, ha az elbírálatlan elem 0, és a szökési arány a küszöb alatt van: friss, más modellű olvasó 500 véletlen szakaszon ennyi új valódi hibát talál. Így a „későbbi kör előás valamit” mért szám lesz.
6. **Lapláthatóság lekérdezésből.** A generátor nyomfájlja összekapcsolva a leletnaplóval megadja, mi látszik egy lapon; a lapkiadás kapuja ebből számol.

**A javítás beírása** az első szakaszban a meglévő, kétszer ellenőrzött beolvasztóval megy, kéttanús kapuval és minőségőrrel; a listát egy közös szkript állítja elő a leletnaplóból, a lánconkénti szkriptek helyett. A beírás SQL-re váltása (a december 24-i terv L3 lépése) nyitva marad, a próba mért adataival dönthető el.

**Nem kerül bele:** hosztolt adatbázis. Supabase ingyenesen 500 MB, egy hét tétlenség után szünetel, ágat nem ad; a Pro 25 USD/hó. Újra csak akkor nézzük, ha a futásonkénti naplófájl mért ütközést okoz.

## 4. Előbb bizonyíték: visszamenőleges próba
A kiadás előtti állapot erre alkalmas, mert ismerjük a megoldást: a főpróba ellenőrzött javítólistái (BDB 9694 sor, Thayer 3341 sor, a jellista kb. 17 400 sora) és a 76 később talált tétel megmondja, mit kellett volna megtalálni. A próba csak olvas, szótárt nem ír.

| Mérünk | Siker, ha |
|---|---|
| a felbontó visszaépítése | a cellák 100%-a bájtra visszaáll; az elemszámok egyeznek a 2. pont számaival |
| a 28 régi, később talált hiba | a gépi összevetés és a Batch-olvasó együtt legalább 70%-át jelzi első körben |
| a főpróba javításai osztályonként | az ismert hibák legalább 90%-át jelzi valamelyik |
| a jelzések pontossága | osztályonként 200 vakon megítélt jelzésből legalább 80% valódi |
| ár | mért USD és token 1000 szakaszra; a session-óra a becslés 1,7-szeresén belül |

**Megállás:** ha a 28 régi hibából 50%-nál kevesebbet jelez, az új alap nem oldja meg a bajt; marad a december 26-i terv, javítva. 50 és 70% között te döntesz. A küszöbök választások, nem mérések.

## 5. Hol fut, miből megy
| Munka | Hely | Keret |
|---|---|---|
| felbontó, leltár, lekérdezések, tesztek; összevetés a bibliai szövegtanúkkal | felhő (minden bemenet a repóban) | heti keret |
| összevetés a Sefaria-BDB-vel | VPS (a tanúszöveg a repón kívül áll) | szkript, token nélkül |
| Batch beküldése és begyűjtése | VPS, szkript; session nem ül rajta | API-kredit |
| osztálydöntések, vak ítélet | session, kis adagokban | heti keret |

- A felhős session ugyanazt a heti keretet fogyasztja, mint a helyi; a megtakarítást a szkript és a Batch hozza.
- Felhős sessionből a saját API-kulcsos hívás 2026-12-14 óta 403-at kaphat, ezért a beküldő a VPS-en fut.
- A dokumentáció szerint a Max csomaghoz havi 100 USD API-kredit jár, igényelni kell, nem görgethető. Nálad nem ellenőriztem.
- Felhős korlát: parancsonként legfeljebb 10 perc, 16 GB memória. Az egyszerre futó sessionök számát a dokumentáció nem mondja meg.

## 6. Költség (becslés; a beküldés előtt az ingyenes token-számláló pontos számot ad)
Feltevés: 2,5 karakter egy token, a kimenet a bemenet tizede, kb. 1100 kérés. Egy teljes, kétnyelvű olvasás mindkét szótáron kb. 10 M bemeneti és 1 M kimeneti token.

| Modell (Batch-ár, be / ki, USD / 1 M token) | Egy teljes olvasás | ×1,7 |
|---|---|---|
| Haiku 5.5 (0,05 / 0,25) | 0,75 USD | 1,3 USD |
| Sonnet 5.6 (1 / 5) | 15 USD | 26 USD |
| Opus 5.6 (2 / 10) | 30 USD | 51 USD |

- **Lépcsős olvasásnál** a Sonnet- és az Opus-sor felső határ: ezek a modellek csak a megjelölt szakaszokat kapják. A megjelölt szakaszok arányát a próba méri; ma nem ismert.
- **A próba Batch-kerete: legfeljebb 15 USD** (teljes Haiku-olvasás, tizedrészen Sonnet és Opus, vizsga az ismert hibákon).
- **A próba munkaideje: 14,5–24,5 session-óra** (becslés, mérés nélkül).
- **A teljes program Batch-plafonja: 100 USD**, csak a próba mért árával kérem.
- Összevetésül: a független ellenőrök eddig 61,4 M tokent használtak; ez kb. hat teljes Batch-olvasás tokenje.

## 7. Feladatsorok (javaslat; a számot a kapitány osztja ki)
| Task | Mit csinál | Hely | Modell/effort | Függ | Kész, ha |
|---|---|---|---|---|---|
| P1 | felbontó, SQLite-leltár, visszaépítési kapu | felhő | sonnet/medium | – | 4. pont 1. sora |
| P2 | az ismert hibák készlete a főpróba listáiból és az N331–N359 név szerinti helyeiből | felhő | sonnet/medium | P1 | minden sor elemhez kötve; a nem köthetők száma kiírva |
| P3 | gépi tanú-összevetés minden elemre | felhő; a Sefaria-rész VPS | opus/medium | P1 | minden hivatkozás és héber alak állapotot kap; találati arány és pontosság mérve |
| P4 | Batch-olvasó: eszköz, token-számlálás, vizsga, egy teljes Haiku-olvasás | eszköz: felhő; futás: VPS | sonnet/medium | P1, P2 | modellenként és osztályonként találati arány, téves jelzés, mért ár |
| P5 | értékelés a 4. pont táblája szerint, és a második szakasz terve | Tervező | fable | P3, P4 | a jelentés első sora a mért szám |
| P6 | a Thayer két felhasználható forrásjelöltjének bekötése jelzőként, és a gépi felismerés összevetése a szkennelt oldallal 100 helyen (13. pont) | helyi gép (a letöltött anyag ott áll) | sonnet/medium | P1 | jelzéstábla minden Thayer-szakaszra; a 100 helyből hány egyezik a nyomtatott alakkal |

A beilleszthető sorokban a P1–P6 javasolt száma KU28.1–KU28.6. A KU28.3 a találati arány mérése miatt a KU28.2-re is vár. A tábla kapuja a `fable` értéket nem ismeri, ezért a KU28.5 sora az élő táblában `opus/high`; a tervező modell a Fable (D117).

**Második szakasz, csak sikeres próba és a kiadás után** (a részletek a próba számaiból): teljes leltár és olvasás a kiadás utáni mainen; osztályok elbírálása; osztályonkénti beírás a beolvasztóval, egy író sorban; szökési arány és zárás; a nyomfájl bekötése a lapkiadás kapujába.

- Minden task új mappába ír (`eszkozok/szotar_alap/`, `naplok/SZOTAR_ALAP/<task>/`); közös szótártáblát a próba nem ír.
- Újrahasznosítandó: `eszkozok/sqlite_epit.py` (betöltő, licenctábla), `eszkozok/thayer_api_koteg.py` (költségplafon), `eszkozok/beolvaszto/` (kapu, `tanuk.tsv`), a `naplok/KOZVETETT_TANU_meres/` szabályai, a két kész előkészítő ág (`claude/f241-ku17-2-elokeszites`, `claude/f241-ku17-3-elokeszites`; mindkettő csak helyi ág, felhős futás előtt pusholni kell).

## 8. Mi lesz a december 26-i tervvel
Érvényben marad, indulás nélkül (D117). Sikeres próba után a KU26 és a KU17 sorai osztályalapú sorokra cserélődnek; a KU26.3 (kötegolvasó) és a KU26.5 (modulkeret) tartalma megmarad. Bukott próba után az a terv megy, a mai állapothoz igazítva.

## 9. A te döntéseid
1. **Indulhat-e a próba (P1–P5) már a kiadás előtt?** Csak olvas és új fájlt ír; a heti keretből vesz el a kiadás mellől. Javaslat: a P1 és a P2 most, a P3 és a P4 akkor, amikor a kiadás gazdái nem versenyeznek a keretért. **Tárgytalan:** a kiadás 2026-12-29-én megtörtént; a próbáról a DT-F241dpk dönt (előbb a BDB).
2. **Jóváhagyod-e a próba 15 USD-s Batch-keretét**, beküldés előtti token-számlálással és kemény plafonnal? **Eldöntve** (a szerkesztő, 2026-12-30, szó szerint: „Legyen 15 USD”; DT-F241dpk).
3. **Az API-kredit igénylése** (fiókművelet, a te lépésed), ha még nincs meg.
4. **A küszöbök** (70%, 90%, 80%, 50%): elfogadod, vagy más számot adsz.
5. **Letölthető-e próbára a Thayer három forrásjelöltje** (13. pont)? Az egyiknek nincs megadott licence; a szöveg a repón kívül maradna, a repóba csak kulcs és ítélet kerülne. **Eldöntve** (a szerkesztő, 2026-12-28, szó szerint: „Letölthető próbára a Thayer három forrásjelöltje”), és a próba a szavadra le is futott (13. pont).

## 10. Hol a leggyengébb ez a terv
- Az ismert hibák készlete csak a már megtalált hibákat tartalmazza; az ismeretlen fajtákra a találati arány nem mérhető. Ezt a szökési arány és a két különböző modell enyhíti.
- A Sefaria ugyanannak a műnek a szövege: a mű saját tévedését nem fogja meg.
- A Thayerhez nincs teljes, kézzel ellenőrzött független tanú. A mért próba szerint egy gépi felismerésű teljes szöveg és a Wikisource részleges átirata jelzőnek felhasználható (13. pont), de tanúnak a mai szabály szerint egyik sem számít (D56); a javítás bizonyítéka ott a bibliai szöveg és az olvasó marad.
- A tokenbecslés feltevés; a héber és a görög szöveg több tokent kérhet.
- A felbontó a zajos cellákon elbukhat; ami nem bontható, sima szövegként marad, és a száma kiíródik.
- A beírás ára (beolvasztó, kapuk, CI) nem csökken ebben a szakaszban.
- **Nem ellenőriztem:** a VPS állapotát, a főpróba ágának eszközeit, a `nyom.py` működését, a `hibaokok.tsv` illesztését, és hogy a főpróba listái mind a GitHubon vannak-e.

**Állapot (a szerkesztő, 2026-12-28, szó szerint):** „A tervet elfogadtam. Már most lehet TEAMS tervtáblába rakni?” A terv elfogadva; a tábla-felvétel semmit nem indít. Az 1–3. döntés (indulás a kiadás előtt, a 15 USD, az API-kredit) külön szavadra vár. Azóta (2026-12-30): az 1. tárgytalan, a 2. eldöntve (DT-F241dpk), a 3. nyitott.

## 11. A jóváhagyás után (ennyit írok a repóba, munkát nem indítok)
- **A tervtáblába most felvehető.** A sorokat a tervtábla mezőivel, beilleszthető alakban készítem el. Az élő táblát (`adat/terv_taskok.tsv`, `adat/terv_inditas.tsv`, `adat/terv_lepesek.tsv`) a kapitány írja, mert közös fájl, és a futó kiadási ágak is írják; ő vezeti át a sorokat, a tábla kapuja (E45) ellenőrzi.
- **Új lépés kell hozzá:** a meglévő kiadás utáni lépések mind a kiadásra várnak, és ez a taskjaikra öröklődik. Ezért a próba saját lépésben áll, amely nem vár a kiadásra (szám: KU28, „A szótárjavítás új alapja: próba”); a második szakasz külön lépés, a kiadás utánra (KU29).
- **A Thayer-forráskeresés eredménye** a 13. pontban áll, a próbája külön tasksor (KU28.6).
- Ág: `claude/f241-szotar-uj-alap-terv`, csak dokumentum, PR-rel.
- `naplok/TERV_SZOTAR_UJ_ALAP_2026-12-28.md`: ez a terv; mellé `naplok/TERV_SZOTAR_UJ_ALAP_taskok.tsv`, `naplok/TERV_SZOTAR_UJ_ALAP_inditas.tsv` és `naplok/TERV_SZOTAR_UJ_ALAP_lepesek.tsv`, a tervtábla mezőivel. A sorokat szkript ellenőrizte: nincs kör a függésben, a párhuzamosan futtatható taskok nem írnak közös helyre, nincs üres ellenőrző.
- Három döntés (2026-12-28) és egy nyitott tétel helyőrzővel, a PR saját fájljaiban: a lapon látszó hibák szabálya, a terv elfogadása és a jelöltek letöltési engedélye, a mondataiddal szó szerint.
- Az élő tervtáblát és az `IRANY.md`-t a kapitány írja.

## 12. Ellenőrzés
- A három TSV-n a tervtábla kapuja (E45) eldobható másolaton: nincs kör, nincs átfedő írás, nincs üres ellenőrző.
- Gyors kapu és zöld CI a dokumentum-PR-on.
- A próba végén a 4. pont táblája soronként mért számmal, proveniencia-sorral.

## 13. A Thayer forrásai (független keresés, 2026-12-28)
*A szerkesztő kérésére („független alágens keressen új forrást”) friss kontextusú Sonnet-alágens kereste; semmit nem töltött le.*
*proveniencia: scope=a repó Thayer-naplói és nyilvános weboldalak | forras=alágens-jelentés | ts=2026-12-28*

- **A mi szövegünk** Eliran Wong `biblematedata` gyűjteményének Thayer-fájlja, Tim Morton formázásával (`adat/licencek.tsv`, `konkordancia/lexikonok_nyers/README.md`).
- **Lelet:** kézzel átnézett, teljes, szabadon használható Thayert a keresés nem talált. Egy új jelölt került elő: gépi felismerésű teljes szöveg, amely a megnézett szócikkben (G0129) mindhárom hiányhelyünket kitölti.

| Jelölt | Mi ez | A miénkhez képest | Korlát |
|---|---|---|---|
| github.com/jyves23-code/sources-lexique-grec-nt (új) | gépi felismerésű teljes szöveg, 4,5 M karakter | független: a nyomtatott mű hivatkozásalakját hordozza, a hiányhelyeket kitölti | a Thayerre nincs megadott licenc; OCR-zaj; a héber rossz; a készítés módja ismeretlen |
| github.com/nigelmsipa/thayers-greek-lexicon-dataset (ismert) | gépi felismerés, 6134 sor | független | ékezethibák; ma csak jelző, TAGNT-igazolással (D65) |
| Wikisource, az 1889-es kiadás (ismert) | részben kézzel javított átirat | független | kb. a G0900-as szócikkig tart |
| archive.org szkenek | OCR-szöveg | független | a görög gyenge |
| Abbott-Smith (TEI), Grimm latin Clavisa, Cremer | más mű, illetve a forrásmű | közvetett tanú | a hivatkozásokra használható, a szövegre nem |

- **Ugyanaz a vonal, mint a miénk** (a korábbi, 2026-12-22-i keresés szerint): BibleHub, Every-Promise. A Blue Letter Bible kitölti a hiányokat, de a gépi lekérést tiltja.
- **A próba lefutott** a szerkesztő szavára („egy alágens most nézze meg a falhasználhatóságát”); a teljes jelentés: `naplok/THAYER_FORRAS_PROBA_2026-12-28.md`. Mérő: claude-sonnet-5-6 alágens; független ellenőrzés nem volt. A letöltött anyag a repón kívül áll.

| Mérés | A: jyves23-code | B: nigelmsipa | C: Wikisource (kb. G0900-ig) |
|---|---|---|---|
| címszó megvan a teljes állományból | 4528 / 5426 | 5358 / 5426 | 885 / 5426 |
| 30 hiányhelyünkből a jelöltben ép | 17 | 29 | 29 |
| 50 ép hivatkozásból megvan | 38 | 50 | 47 |
| 50 görög alakból megvan, ékezet nélkül | 35 | 44 | 46 |
| licenc | a Thayer-fájlra nincs megadva | CC0 a README szerint | a mérő nem kérte le |

- **A B és a C felhasználható jelzőnek** kiesett tartalomra és hivatkozásra: a B a teljes tartományban, a C kb. a G0900-ig, ott görög, héber és szír alakra is. **Az A csak korlátozottan:** 898 címszó nem található benne, és a görög sokszor latin betűkre esett szét.
- **Az A és a B nem ugyanabból a felismerésből való:** az A 3719 eltéréséből a B 43 helyen (1,2%) hibás ugyanúgy.
- **A mi ismert hibáinkat egyik jelölt sem hordozza:** a hamis „:1” és „:2” versszámok helyén (105 gyanús hely, 10-es minta) az ellenőrizhető helyeken a „2 Macc.” áll (A 9/9, B 10/10, C 1/1).
- **A 29 épnek talált hiányhelyből kb. 23-ban valódi kiesett tartalom áll;** kb. 6-ban a nyomtatott alakban sincs mit pótolni (kézi ítélet, `manual`).
- **Korlátok:** a B ellenőrizetlen gépi felismerés, mind a 6134 rekordja átnézésre váróként van jelölve, és a Strong-azonosítói csak 3456 címszónál egyeznek; javításra és önálló bírónak nem való. A B és a C szövege nagyon hasonló, ezért a kettő egyezése nem számít két független szavazatnak. A számok a mi szövegünkhöz mérnek, nem nyomtatott példányhoz; görög alakra a 98%-os küszöb így nem volt elérhető.
- **A KU28.6 új tartalma:** a B és a C bekötése jelzőként a gépi összevetésbe, és a B összevetése a szkennelt oldallal 100 helyen. Előfeltétel a Wikisource-átirat licencének igazolása; a KU28.6 a BDB után jön (DT-F241dpk).
- **Amit ez adhat:** két, egymástól független gépi felismerés egyezése erős jelző. Tanúnak a mai szabály szerint egyik sem számít, mert szkennelt szöveg (D56); ehhez szabálydöntés kellene, a próba számai után.
- **Nem igazolt:** az új jelölt forrása, teljessége és licence; a megnézett három helyet az alágens összefoglaló eszközön át olvasta, beírás előtt újraolvasandó. A StudyLight és a CCEL nem volt elérhető; a HathiTrust és a Google Books nem lett megnézve. A 2026-12-22-i keresés jegyzete a repón kívül áll.
