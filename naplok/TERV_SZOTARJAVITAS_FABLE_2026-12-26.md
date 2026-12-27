*Állapot: javaslat, a szerkesztő még nem hagyta jóvá.*

# A szótárak javítása a két cikk kiadása után: tasktáblás terv felhővel és Batch-kerettel

*Tervező: claude-fable-5-2 (2026-12-26). Semmi nem indul belőle, pénzt nem költ. A hibafajták mérési táblája az első változatban maradt (`TERV_SZOTARJAVITAS_KIADAS_UTAN_2026-12-26.md` 1.). A tasksorok: `TERV_SZOTARJAVITAS_FABLE_taskok.tsv` és `TERV_SZOTARJAVITAS_FABLE_inditas.tsv`, ugyanebben a mappában.*

*Így értettem a mondatodat („Agents Teams be tervezze, a sajátba”): a terv a saját rendszerünkre készül, vagyis a tasktáblába illeszthető sorokra, gazda-sessionökkel, alágensekkel és kapitánnyal, nem a Claude Code Agent Teams funkciójára (a döntésnapló D54 pontja szerint).*

## Röviden
1. **A jó hír elöl:** a két legnagyobb „hibalista” nagyobb része nem hiba. A gyanús igehelyek kb. kétharmada jó, a szórend-jelzések közel fele csak egy jel helye. Ezt előbb a mérők javítása tünteti el, javítás nélkül.
2. **Most megtervezhető** az eszközök és a sorrend; a **pontos listák** a teljes főpróba utáni mérésből jönnek. Öt előkészítő feladat a felhőben már a kiadás előtt futhat, mert csak új fájlt ír.
3. **A közös szótártáblákba egyszerre egy feladat ír**, sorban; mellette a másik szótár előkészítése és a kisebb munkák párhuzamosan mennek.
4. **A Batch minden megváltozott helyet elolvas**, nem csak mintát; előtte vizsgázik ismert hibákon. Az elfogadásról továbbra is a független 150 helyes minta dönt.
5. **Pénz:** elsőre 15 USD-t kérek (vizsga és első adag); az egész becslésem 25–54 USD, tartalékkal legfeljebb 100 USD.
6. **Három döntés kell most** (lent, 9. pont): a terv, a kiadás előtti felhős indulás, az első keret.

## 1. Mi tervezhető most, és mi csak a főpróba után
| Most, a mai adatból | Csak a teljes főpróba után (a KU26.6 mérése adja) |
|---|---|
| a tasksorok, a sorrend, az írható fájlok felosztása | a hibafajták tényleges darabszáma a beírt listák után |
| a mérők, a kötegolvasó, a vizsgakészlet, a modulkeret megírása | az adagok határa és száma (adagterv) |
| az elfogadási és a leállási szabály | adagonként a Batch szárazbecslése, ebből a teljes keret |
| az első Batch-keret (vizsga, első adag) | a görög–angol szótár adagjai (a szűkített mérő maradéka) |

A mai számok a beírás **előtti** állapotra szólnak (10 057 csere még nincs éles táblában; ATADO 2026-12-26, „Futó munka”), ezért darabszámot a tasksorok nem rögzítenek, csak mércét.

## 2. A menetek
Hely: **F** felhő · **V** VPS · **H** helyi. A felhős hely a tábláknak nem mezője (7. pont), az indítási sor első lépése mondja ki. A teljes mezőkészlet a két TSV-ben áll.

| Task | Mit csinál | Hely | Modell/effort | Függ | Kész, ha |
|---|---|---|---|---|---|
| KU26.1 | BDB-mérők: szórend szétválasztása, igehely-mérő szűkítése, a hamisan bukó magyar zárókapu | F | opus/high | – | 100 jelzésből ≥ 90 valódi; ismert hibák ≥ 95%-a megvan; álbukás 0 |
| KU26.2 | Thayer-mérők szűkítése | F | sonnet/high | – | 100 jelzésből ≥ 90 valódi; igazolt hiba nem esik ki |
| KU26.3 | kötegolvasó eszköz és az adag kapuja (API-hívás nélkül) | F | sonnet/high | – | teszt: plafon fölött megtagad, hiányzó válasz hiba |
| KU26.4 | vizsgakészlet a saját ellenőrzött javításainkból | F | sonnet/high | – | fajtánként 100 hibás és 100 jó hely, forrással |
| KU26.5 | modulkeret: verzió, változásjegyzék, nyitott lista | F | sonnet/high | – | két felépítés bájtra azonos |
| KU26.6 | kiinduló mérés a főpróba fején, tanú-összevetés, adagterv, szárazbecslés | V | opus/high | 26.1, 26.2 | kiinduló tábla proveniencia-sorral, adagterv |
| KU26.7 | az olvasó vizsgája a Batch API-n, három modellel | V | sonnet/medium | 26.3, 26.4 | megfogott hiba ≥ 95/100, téves jelzés ≤ 10/100; mért ár |
| KU16.1 | Károli-szótövező, elsőként a „-nak/-nek” szabály | F | sonnet/high | kiadás | 1004 → 0 vagy név szerint nyitott |
| KU17.1 | a mérők bekötése, kiinduló szám a mainen, adagnapló | V | sonnet/high | 26.6 | a szám egyezik az újramért értékkel |
| KU17.2 | **első éles adag:** betűcsere és versszám | V | sonnet/high | 17.1, 26.7 | teljes adagnapló-sor (4. pont) |
| KU25.1 | hamis szakaszhatárok összevonása | V | opus/high | 17.2 | összevonva vagy név szerint nyitott; kulcs ép |
| KU17.3 | BDB igehely | V | opus/high | 25.1 | a fajta rendezetlen helye 0 |
| KU17.4 | BDB szórend, legfeljebb 2000 helyes szeletek | V | opus/high | 17.3 | mint fent; a két nyelv szórendje azonos |
| KU17.5 | BDB zárójel, kiesett szó, jelek | V | opus/high | 17.4 | mint fent; ami a tanúban is páratlan, jelölve |
| KU17.6 | Thayer előkészítés, közös táblát nem ír | V | opus/high | 17.1, 26.7 | lezárt listák, próbabeírás 0 elutasítással |
| KU17.7 | Thayer beírás | V | sonnet/high | 17.6, 17.5 | a szótár rendezetlen helye 0 |
| KU17.8 | BDB zárás: 200 szakasz vak olvasása, verzió | V | opus/high | 17.5, 26.5 | ≤ 4 hibás a 200-ból; elavult magyar szakasz 0 |
| KU17.9 | Thayer zárás | V | opus/high | 17.7, 17.8, 26.5 | mint fent; a „[…]” helyek száma kiírva |
| KU19.1 | LSJ teljes csere, LXX-megfelelők, rövid jelentések | V | sonnet/high | 17.7 | láncanként számláló és elszámolt maradék |

- **Bemenet:** a KU26.1–KU26.5 a mai mainből dolgozik; a KU26.6 a `claude/f241-foproba` fejéből, a főpróba ötödik lépése után; a KU17-sor a kiadás utáni mainből és a KU26.6 adagtervéből.
- **Kimenet és írt fájlok:** minden előkészítő task saját mappába ír (`eszkozok/szotarjavitas/<név>/`, `naplok/SZOTARJAVITAS/<név>/`); a közös táblákat csak a KU17.1–KU17.5, a KU25.1, a KU17.7 és a KU19.1 írja, egymás után.
- **Mérő és javító külön kézben** (D53): a számlálót a KU26.1, KU26.2 és KU17.1 írja, a javító adagok nem nyúlnak hozzá.
- **Ellenőrizve géppel:** a 19 task függésében nincs kör; az 56 párhuzamosan futtatható pár egyike sem ír közös fájlt (`scope=a két TSV sorai | forras=scratchpad/taskok_gen.py | ts=2026-12-26`).

## 3. Mi megy párhuzamosan
```
kiadás előtt (ha engeded):  KU26.1 | KU26.2 | KU26.3 | KU26.4 | KU26.5   (felhő, egyszerre legfeljebb 4)
főpróba után:               KU26.6 (VPS)  és  KU26.7 (VPS, Batch)
kiadás után, író sor:       KU17.1 → KU17.2 → KU25.1 → KU17.3 → KU17.4 → KU17.5 → KU17.7 → KU19.1
mellette, nem ír közöset:   KU16.1 (felhő) | KU17.6 (Thayer előkészítés) | KU17.8, KU17.9 (zárás)
```
- A felhős négyes korlát a korábbi, jóváhagyott tanulmányterv határa (`naplok/F75_TERV_2026-12-23.md` 4.4); hivatalos felső szám nincs.
- A BDB-adagok egymás között nem párhuzamosíthatók: mindegyik listája az előző beírt állapotából készül.
- Ha a BDB-sor megáll, a Thayer beírása is vár. Ilyenkor a kapitány a KU17.7 függését előbbre hozhatja, mert a listái addigra készen állnak.

## 4. A Batch szerepe és a minőségi próbája
1. **Szűrő, nem bíró.** A kötegolvasó az adag **minden megváltozott helyét** elolvassa (előtte, utána, a bibliai vers, a magyar és az angol szakasz). Amit rossznak jelöl, kikerül az adagból, és név szerint a jelöltlistára megy; beírni nem ír, javítani nem javít.
2. **Az elfogadás a mintáé** (az elv, amelyet elfogadtál): 150 véletlen hely a megmaradtakból, vakon, független Opus-olvasóval a sessionben. 0 rossz: bemegy. 1 rossz: még 90 hely, mind jó kell legyen. 2 rossz: az adag visszamegy, a szabály egyszer javítható; második bukásnál a fajta név szerint nyitott.
3. **A minta az olvasót is méri:** ha a minta olyan rossz helyet talál, amelyet a Batch átengedett, az az olvasó mért tévesztése, és az adagnaplóba kerül.
4. **Vizsga az első éles használat előtt (KU26.7):** fajtánként 100 ismert hibás és 100 ismert jó hely, három modellel. Megfelel, aki legalább 95 hibásat megfog és legfeljebb 10 jót jelöl tévesen. A legolcsóbb megfelelt modell olvas. A 95/100 kb. 89%-os alsó határt jelent 95%-os biztonsággal (számítás, nem mérés).
5. **Ha egyik modell sem felel meg:** a Batch kimarad, a terv a mintával megy tovább. A Batch tehát nincs a kritikus úton.
6. **Hol fut:** a kérésfájl tanúszöveget is tartalmazhat, ezért a VPS-en, a repón kívül készül, és onnan megy be, egyetlen összeadódó plafonnal. A felhő csak az eszközt írja, kulcsot nem kap.
7. **Amire nem használjuk:** önálló javításra (a zárójeleknél a minta 35%-a rossz lett, 1440 sort vissza kellett vonni; `BDB_KIADVANY_ALLAPOT.md` 4.), és a nehéz maradék eldöntésére. Újrafordításra csak bizonyított szövegkiesésnél.

## 5. Költség
Batch-ár 1 millió tokenre, be / ki: Haiku 5.5 0,05 / 0,25 · Sonnet 5.6 1 / 5 · Opus 5.6 2 / 10 USD (a megadott árlista, 2026-12-26).

| Tétel | Mennyiség és forrása | Becslés | ×1,7 |
|---|---|---|---|
| Vizsga, három modell | 700 hely (600 és a zárójelminta) | 5 USD | 9 USD |
| Kötegolvasás, minden megváltozott hely | kb. 12 300 hely (lent) | Haiku 1,5 · Sonnet 30 · Opus 60 USD | 3 · 51 · 102 USD |
| Záró vak olvasás, Opus | 2 × 200 szakasz | 8 USD | 14 USD |
| Újrafordítás, csak szövegkiesésnél | ismeretlen; plafon | legfeljebb 10 USD | 10 USD |
| **Összesen** | | **25 USD (Haiku) – 54 USD (Sonnet)** | **36 – 84 USD** |

- **Mért:** a Thayer teljes fordítása 112,59 USD (`naplok/THAYER_ELES_naplo.md`, A10, futó összköltség); a becslője az első kört 17–27%-kal alulbecsülte (ugyanott, A5–A8). Az újrafordítás egységára ebből kb. 24 USD 1 millió magyar karakterre (112,59 / 4,62 millió; akkori modell és ár).
- **Feltevés, nem mérés:** helyenként 1200 bemeneti és 250 kimeneti token; szakaszonként 3000 és 1500. A 12 300 hely összege: betű és versszám 1502, szakaszhatár 705, igehely 452, tanúval írható szórend 4048, írásjeles szórend 932, zárójel 370, kiesett szó 1270 (az első változat táblájának forrásai), és a Thayerre **feltett** 3000. A jelhely 8491 sora alaki szabály, azt csak a minta olvassa.
- **Plafon:** elsőre 15 USD (vizsga és az első adag, tartalékkal). A teljes keretre 100 USD-t javaslok, de csak a KU26.6 szárazbecslése után kérem. Minden beküldés előtt szárazbecslés; a plafonnál az eszköz megtagadja a beküldést.
- **Heti keret (becslés, mérés nélkül):** az öt előkészítő felhős task együtt kb. 12%, a teljes sor kb. 53%, több hétre elosztva. A felhős session a közös heti keretet fogyasztja.

## 6. Elfogadás, haladás, leállás
**Egy adag bemegy, ha** az adagnapló sora teljes: a beíró elutasítása 0; a fajta számlálója csökkent; más szótári számláló nem nőtt; a minta megfelelt; az olvasó jelölte helyek kivéve; a költség a plafon alatt; zöld CI. Az adag kapuja ezt géppel ellenőrzi.

**Haladás:** hetente egy szám szótáranként, a rendezetlen helyek száma (ismert hiba vagy el nem bírált jelzés), a KU17.1 kiinduló értékéhez mérve.

**Megállunk, és fél oldal megy hozzád, ha bármelyik igaz:**
1. két egymást követő adag mintája bukik;
2. az olvasó egy adag helyeinek több mint 15%-át jelöli (a szabály vagy az olvasó hibás; 30 jelölt hely ellenőrzése dönti el);
3. két hét alatt a rendezetlen helyek száma nem csökken a kiinduló érték legalább tizedével;
4. egy adag három napnál tovább nem kerül a mainre;
5. egy fajta helyeinek több mint negyede név szerint nyitva maradna;
6. soronként egy szótárban 300-nál több helyet kellene nézni;
7. a mért Batch-költség egy tételnél a szárazbecslés kétszerese.

A 2., 3., 5. és 6. határ választás, nem mérés; az első három adag után igazítandó. Időt nem ígérek: az első mért adag (KU17.2) után lesz miből számolni.

## 7. A tervtábla változásai
| Sor | Mivé válik |
|---|---|
| KU26 (új lépés) | az előkészítés hét taskja. Indok az új számra: a meglévő KU-lépések mind a kiadásra várnak, és a lépésszintű függés minden taskjukra öröklődik; külön lépés nélkül az előkészítés nem indulhatna a kiadás előtt. Ha ezt nem engeded, a lépés függése a kiadás. |
| KU17.1–KU17.3 | átírva: bekötés, első adag, igehely; a régi tartalmuk (jelöltek, zárójel, kiesés) a KU17.3–KU17.7 között oszlik el. A KU17.1 Workflow-javaslata kiesik, a tömeges olvasást a Batch adja. |
| KU17.4–KU17.9 | új taskok a meglévő lépésben |
| KU25 → KU25.1 | a lépés első taskja, a BDB-sorba kötve |
| KU16.1 | marad; a függése a kiadás, nem a versszámozás; a közös hibatáblát nem írja |
| KU19.1 | marad, a sor végére kerül (KU17.7 után) |
| KU2 | elvetendő: a 106 jelöltet a KI23.5 fedi (a tábla saját megjegyzése); a lezárás a te szavad |
| KU15.1 | marad, de a szótári sor után (függés: KU19.1), mert ugyanazokat a táblákat írja |
| KU18.1, KU3.1 | a KU18.1 függése KU17.3 helyett KU17.9; a KU3.1 ne várjon a szótárra |
| KU1, KU6, KU8–KU10, KU18.2, KU20–KU24 | változatlan |

Lépésszinten kell hozzá: KU17 függése KU19 helyett a kiadás; KU19 és KU16 függése a kiadás; KU15 függése kiegészül a KU19-cel. Ezeket a kapitány vezeti át, a tábla kapuja (E45) ellenőrzi.

**Hiány a sémában, nem találtam ki rá értéket:** a végrehajtás helyére (felhő) nincs mező; a `gep_eroforras` csak kizárólagos gépet ismer (`vps-lapgen`, `c-lemez`), a `vegrehajtas` csak `gazda` vagy Workflow. A felhős taskok ezért `-` és `gazda` értékkel állnak, a hely az indítási lépésben. A Batch-olvasó modelljének sincs mezője: a KU26.7 eredménytáblája rögzíti.

## 8. Miben tértem el az Opus-változattól, és miért
- **Tasksorok a saját táblánkba**, nem szabad szövegű szálak: ezt kérted, és így a függést és az írásütközést gép ellenőrzi.
- **A Batch mindent olvas, a minta független:** az Opus-változatban a Batch a 150 helyes mintát olvasta, vagyis az elfogadás egyetlen modellen múlt. Itt a minta Opus-olvasóé, a Batch pedig a 2000 helyes adagban maradó hibák számát csökkenti, kb. ugyanannyi pénzért.
- **Nagyobb vizsga, modellválasztás méréssel:** 20 + 20 hely helyett fajtánként 100 + 100, és a Haiku is vizsgázik, mert a kimeneti ára a Sonnet huszada.
- **A kérésfájl nem a felhőben készül:** tanúszöveget tartalmazhat, az pedig a nyilvános repón át nem juthat a felhőbe.
- **Külön mérő-taskok és kiinduló mérés** a főpróba fején (D53), a javítótól elválasztva.
- **Kimaradt a nehéz maradék modelles csoportosítása:** nem bizonyíték, és a 300 soros leállási határ amúgy is korlátozza a kézi munkát.

## 9. A te döntéseid
**Most kell:**
1. **Elfogadod-e a tervet, és a kapitány beírhatja-e a tasksorokat a táblába?**
2. **Indulhat-e az öt előkészítő felhős feladat már a kiadás előtt?** Csak új fájlt írnak, a kiadásig nem olvadnak be, a kiadás lépéseihez nem nyúlnak; becsült heti keretük 12%. Javaslat: igen, egyszerre legfeljebb négy. A sessionöket te nyitod meg a kész indítószöveggel, mert a felhős modellt innen nem tudjuk beállítani.
3. **Jóváhagyod-e az első 15 USD-s Batch-keretet** a vizsgára és az első adagra, beküldés előtti szárazbecsléssel?

**Később, a jelzett task előtt:**
4. a teljes Batch-keret (javaslat: legfeljebb 100 USD), a KU26.6 szárazbecslésével;
5. maradhat-e a két kiadott cikk változatlan a következő kiadásáig, miközben alatta a szótár javul (a KU17.2 beolvadása előtt);
6. átvehetők-e tömegesen a héber szavak, az igehelyek és a jelek a másik digitális kiadásból (a KU17.4 írásjeles sorai és a KU17.5 előtt; a mai szabály csak rövid bizonyító idézetet enged);
7. lekérhető-e a hiányzó 1948 héber szó, és letölthető-e próbára a szabad görög átirat (a KU17.5, ill. a KU17.6 előtt);
8. a záró határ (200 szakaszból legfeljebb 4 hibás) és az eladás előtti jogi átnézés.

## 10. Hol a leggyengébb ez a terv
- **A vizsga könnyebb, mint az éles munka.** A vizsgahibák olyanok, amelyeket már megtaláltunk; a nehéz maradékra a 95% nem vihető át. Ezért marad az elfogadás a mintánál.
- **A tanú nem független a mű saját hibájára** (`KOZVETETT_TANU_meres/JELENTES.md` 2.): a másik digitális kiadás ugyanannak a könyvnek a szövege. Az olvasó is csak a bibliai verset és a két nyelv egyezését látja.
- **Minden darabszám a beírás előtti.** A becslések a KU26.6-ig feltevések; a Thayer 3000 helye puszta feltevés.
- **A soros írás törékeny:** egy elakadt BDB-adag mindent megállít mögötte.
- **A kapuk:** a pontossági és a lapmérő kapu minden adatváltozás után elavultat jelezhet (E51, E56). Ha a KU17.2 ezt nem oldja meg, a kis adagok a CI-n állnak.
- **Nem igazolt:** hány felhős session futhat egyszerre; belefér-e a Károli-ragvizsgálat a felhő tízperces parancskorlátjába; teljes-e a VPS tanúarchívuma; van-e a VPS-en használható API-kulcs; a heti keret és a helyigény becslései.
- **A kiadás előtti előkészítés kockázata:** a PR-ok a kiadásig nyitva állnak, utána a mainhez kell igazítani őket.
- **A Thayer sorsa nyitott:** teljes, jó forrás nincs; sok „[…]” jel maradhat, és ez az eladhatóságot érinti.
- **Az ellenérv az egészre:** a soronkénti két bizonyíték valódi hibákat fogott meg. A minta 2% alatti hibát ígér, ami egy 2000 helyes szeletben akár 40 rossz hely; a teljes kötegolvasás ezt csökkenti, de nem mérhető előre, mennyivel.
