*Állapot: a szerkesztő jóváhagyta (2026-12-28, a tervnézet jóváhagyásával; szó szerinti mondat nem hangzott el). Semmi nem indul belőle a külön szaváig, pénzt nem költ. 2027-01-02-án a szerkesztő szavára elindult a magyar menet lezárása („inditsd egy új gazdát az új cikkirás folyamatának lezáró lépéseira”); az 5. pont lépései a tervtáblában: V1 = KU10.1 része, V2 = KU30.1, M1 = KU31.1, A0–A6 és az első angol cikk = KU32.1–KU32.9. A cikkírási folyamat az ANTROP-001-en készül el és megy végig, egy vonalon (a szerkesztő, 2027-01-02: „vagy jobb lenne ha az új cikkirás folyamata már ezen menne végig?”, a sorrendre: „Igen, így menjen”).*

# Egységes cikkírási terv: a próza előtti megállás, a vitató három javítása és az angol cikk KJV-réteggel

*Tervező: claude-fable-5-2 (2026-12-28; 2. változat, a szerkesztő két ellenvetése és hat válasza után).*
*proveniencia: scope=main `d751f8313`; `MUNKAMENET.md` C), `naplok/F241_IRANYITAS.md` (D35, D47, D72–D77, D102), `DONTESEK.md` (DT899, DT938, DT940, DT942, DT1213, DT1263), `adat/terv_lepesek.tsv`, `adat/terv_taskok.tsv`, a négy szerepfájl, a 18 nyitott PR fájllistája, `naplok/KJV_STRONG_LICENC_FELMERES_2026-12-07.md`, `naplok/KJV_STRONG_EREDET_KUTATAS_2026-12-26.md`, a 2026-12-23-i kapitány-beszélgetés | forras=négy csak olvasó alágens (a licenc-visszakeresés Sonneten) és saját olvasás; az alágensek számait nem mértem újra | ts=2026-12-28*

## Context
- **A feladat** (a szerkesztő, 2026-12-28, szó szerint): „Te vagy az új cikk írási folyamat Tervezője. Olvasd el a jelenlegi tervet. Vizsgáld meg a megállási pont szükségességét, módját. A vitató alágens működését. A lexikon cikkeket angolul is el kell készíteni. Ahol a Károli réteg helyett KJV réteg lenne. Ezzel készíts egy egységes tervet.” Menet közben: „Vizsgál meg azt is, hogy a terv végrehajtási ütközik e a küszöbös lapok kiadásával”.
- **Mi a „jelenlegi terv”:** nincs egy fájlban. A cikk útja a `MUNKAMENET.md` C) szakasza (F224-menet), mellette a vitalap (D47, KU10: nyitott), a közös adatkapu (KU21), a Károli-háló besorolója (KU23) és a két önálló cikkterv (239 TEREMT-001, 297 ANTROP-001). A menet teljes áttervezését (KU22) 12-23-án elvetetted (D72), tervfájl nem készült belőle.
- **Ez a terv nem a KU22 újranyitása.** A hat küszöbös cikknél a D72 érvényes marad; a vitalap, amelyre a 239 és a 297 terve már épít, kap három kiegészítést.
- **A válaszaid és ellenvetéseid (2026-12-28):**
  1. megállás: „Szűk döntési lap”;
  2. hatókör: „ANTROP-001-től”;
  3. angol próza: „Szerintem jobb minőség az adatból angolol megirni, mint egy forditás”;
  4. KJV-szavak: „Ugyanúgy kellene készülnie mint mos a Károliból , de az angolban a KJV-ből”;
  5. a vitatóról: „eddig azt tudtam működött csak az nekem nem jelent meg”; a magyarázat után: „Kötelező futás, szűk lista”;
  6. a saját KJV–Strong rétegről: „pont a napokban rögzitettük hogy ez nem kell. volt egy infó ami ezt tisztáza”; a két szótári pont helyéről: „Mindenhol, forrással”.

## Röviden
1. **A próza előtti megállás kell, de szűken.** Ma 8 szétszórt megállási pont és 3 további indítás vár rád; ebből három ülés lesz. A vizsgált megállás a második: egy döntési lap, csak a te hatáskörödbe eső sorokkal.
2. **A vitató működik, új vitató nem kell.** A TEREMT-001-en két bírálat 26 és 21 leletet adott, az író 23 válaszból 22-ben elfogadta. Három javítás kell: a lelet megjelenjen előtted, bírálat nélkül ne indulhasson próza, és új cikknél a gép listázza a lapra kerülő, géppel nem ellenőrzött adatmondatokat.
3. **Angolul egy kutatás, két próza.** A határ, az adat és az érvelés döntései közösek. Az angol prózát egy kéz írja angolul az adatból. A Károli öt szerepét a KJV veszi át.
4. **Saját KJV–Strong réteg nem épül.** A két szótári pont a meglévő táblából készül, a forrás megjelölésével, minden angol cikkben.
5. **A kiadással nem ütközik**, ha a kiadásig csak ez a tervdokumentum megy be, az új szabályok a már sorban álló taskok után jönnek, és az angol csak új fájlokba ír.

## 1. A megállási pont
| Megfigyelés | Szám, forrás |
|---|---|
| Kötelező megállás egy cikk útján | 8: A4, B5, C0, C-x, C-h, C-l, C-v, C5 (`MUNKAMENET.md:42, 73, 91–92, 102–106`) |
| További indítás, amely rád vár | 3: a határ-ellenőr minden futása, a lektor indítása, a változáslista (`:102, :107, :119`) |
| Mennyit vártunk rád | nincs mérve (`naplok/JAVITASI_FOLYAMAT_GYOKEROK_2026-12-09.md:89`); a TEREMT-001-en a commit-idők szerint 6 és 11 perc (alágens számítása) |
| A te szavad | „Szerintem kell bele egy megállási pont. Ahol még egyszer rá tudok nézni. […] a vitató megállapitásait én sehol nem látom” (D47, 12-20); „a próza minőségét tudom megítélni, mást nem nagyon” (11-23) |
| Mi történt megállás nélkül | a TEREMT-001-en határdöntés került be, majd ki a próza előtt (DT940); az ANTROP-001 irányáról a kész próza után kellett döntened (DT1213); a nem létező Zsolt 13:8 a lapra jutott (D47) |

**Szükséges-e:** igen, egy megállás a próza előtt. A határ, a negatív kritérium és az új ID a tiéd (DT938), a próza egy kézből, egy menetben készül, ezért a próza előtt a legolcsóbb irányt váltani. Nem a megállások száma a gond, hanem az, hogy nem azt mutatják, amiről döntened kell.

**Módja: három ülés cikkenként.**
1. **Határ** (a mai A4 és B5, új motívumnál): változatlan. Az angol KJV-háló új jelöltjei is ide kerülnek, így a két nyelvre egy döntés születik.
2. **Döntési lap a próza előtt** (ez a vizsgált megállás; a D47 „határ-látogatása” bővítve). Egy lapon áll:
   - a határ kérdései (a mai C-h);
   - a vitalap rád tartozó sorai;
   - a hiányzó bemenetek kivételei és a költséget kérő lépések.
   Soronként: olvasói mondat, mit mond a vitató, mit szándékozik az író, ajánlás, és mi változik a cikkben. Válaszolhatsz soronként vagy egyben („mind a javaslat szerint”). Cél: legfeljebb 12 sor; a tényleges sorszámot és a várakozási időt a lap rögzíti.
3. **Végső nézés** (a mai C-l, C-v és C5 egy ülésben): a próza, a nyitva maradt döntések, és a kiadás szava. Egy átnézés, egy javítókör, ahogy ma (DT566).

**Mi tartozik rád a döntési lapon (S sáv):** a határ, a negatív kritérium, az új ID; a cikk iránya egy vitás pontban (a DT1213 mintájára); és az a lelet, amelyet a vitató elvet vagy súlyosnak ítél, az író mégis fenntart. Minden más leletet összesítve látsz (hány lelet, súly szerint), de azokat a gépi bizonyíték (G sáv) vagy az integrátor (I sáv) zárja le.

**Mi kerül le rólad:** a C0 szúrópróbája és a C-x eltérése az integrátorhoz megy, hacsak a határt nem érinti; a lektor a menet része lesz, nem külön indítás.

**A határ-ellenőr indítása:** a határ-ellenőr a lezárás előtt második véleményt ad a motívum határáról, és kérdéseket hoz eléd. Ma minden futását előre engedélyezned kell, mert a szabály születésekor (DT546, 11-02) Fable-kreditből futott. 11-15 óta Sonneten, az előfizetésből fut. A javaslat csak az „elindíthatom?” kérdést venné le rólad; a kérdései ugyanúgy hozzád jönnek. **Ehhez a külön szavad kell.**

**Amíg a lap nálad van,** a próza nem indul, de a tőle független munka megy (szótári fordítások, a KJV-réteg előkészítése).

## 2. A vitató működése
**Amit a felmérés talált** (a számok egy alágens olvasatai, független ellenőrzés nélkül):

| Lelet | Forrás |
|---|---|
| A vitató vitat, amikor fut: a próbán 5/6 és 5/5; élesben két bírálat 26 és 21 lelettel, 23 válaszból 22 elfogadás. Olyan futás nem volt, ahol semmit nem talált. | `naplok/F224_proba.md:20–21`; `naplok/ERVNAPLO_TEREMT-001.md:76–98` |
| A lelet nem jut el hozzád: a nézési csomagod és a kérdéslistád nem említi a bírálót, pedig a szabály előírja. | `MUNKAMENET.md:89` |
| Nem mindig fut: érvnapló és bírálat a hat küszöbös cikkből csak a TEREMT-001-en van; vitalap egy sincs. | a `naplok/` fájllistája |
| Az első TEREMT-bírálat hiányos bemenetet kapott (igeszakasz-blokk és lapmondat nélkül), ezért egy kérdését el kellett halasztania. | `naplok/BIRALAT_TEREMT-001.md:7` |
| Az adatmondatok igazságát senki nem kérdezi: a bíráló az író kijelölte pontokat, az állítás-ellenőr a prózát kapja. Az 55 Károli-mondatot a határ-ellenőr olvasta, egyet idézett is, de nem ez volt a kérdése. | `biralo.md:8–14`, `allitas-ellenor.md:8`; `naplok/HATAR_HAMART-001.md:57, 77` |

**Három javítás, új vitató nélkül:**
1. **A lelet megjelenik előtted.** A vitalap (`naplok/VITALAP_<ID>.tsv`, KU10.1) három új oszlopot kap: sáv (G, I, S), elküldve, megválaszolva. Az S sorok a döntési lapra kerülnek, a többi összesítve látszik.
2. **Kötelező futás.** A vitalap kapuja csak akkor enged prózát, ha a motívumnak van érvnaplója és bírálata, minden nem igazolt sornak van írói szándéka, és minden S sornak megvan a szó szerinti válaszod. A hívó a szerepfájl mind a négy bemenetét átadja. (A D47 ezt a kaput E55-nek nevezte; az E55 azóta más kapu, a szám a megvalósításkor dől el.)
3. **Szűk lista új cikknél.** A gép a próza előtt kilistázza a lapra kerülő adatmondatokat abból a fajtából, amelyre nincs gépi ellenőrzés, és ezek a meglévő állítás-ellenőr elé kerülnek, a meglévő hét kérdéssel.
   - Géppel már mért fajta, ide nem kerül: a fordítás-háló mondatai (közös besoroló, KU23), a nem létező versre mutató szótári hivatkozás (KU10.2), a darabszámok (olvasói kapu).
   - Várhatóan ide kerül: az egyenként elutasított jelölt indoklása, az olvasói indoklás, a funkció-mondat, a visszhang-megjegyzés. A lépés első dolga ezt a felosztást kimutatni; a fenti az én olvasatom.
   - A régi cikkek döntései nem nyílnak újra (D73). Az ANTROP-001-nél a gyűjtés és a 33 jelölt döntése marad (D75), ott a lista csak az újonnan írt adatmondatokra szól.

**Ami kimarad a korábbi javaslatomból:** a vizsga ismert hibákkal és az ellenérv-kör. Olyan hiba ellen biztosítottak volna, amelyet nem láttunk: a vitató mért gyengesége a túl sok riasztás (45–50%, `naplok/F224_proba.md:173`), nem a hallgatás.

A próza utáni lépések (gépi rész, állítás-ellenőr, lektor, olvasói átolvasás) maradnak. A lektor modellje marad Opus, ahogy 12-14-én kérted; a `MUNKAMENET.md:116` elavult mondata („eltérő modellel”) javul.

**Első éles használat:** az ANTROP-001 vitalapja (AN2, AS2). A TEREMT-001 vitalapja (TS1) ugyanazt a lapalakot kapja, mert ugyanaz a tábla; többletmunka nincs vele.

## 3. Az angol cikk: egy kutatás, két próza
**Ami már el van döntve:** az angol változat a `biblialex.org/en` alatt áll, azonos címszerkezettel (DT899); a neve „Bible Lexicon” (DT1232); a fő szöveg a KJV, „a mostani magyar móddal” (DT1263). A DT899 „cikkenként fordítva” fordulatát a mai válaszod váltja: az angol próza az adatból, angolul készül.

**Közös a két nyelvben:** a motívum, a határ, az előfordulások, a jelölt-döntések, a kapcsolatok, a visszhang-adat, a bizonyítéklap, az érvnapló és a vitalap döntései.

**A Károli öt szerepe és a KJV megfelelője:**

| A Károli szerepe | Ma | Angolul | Megvan-e |
|---|---|---|---|
| idézett versszöveg | `konkordancia/Karoli_1908.tsv` | `konkordancia/KJV_teljes_szoveg.tsv` (31 218 sor) | igen, közkincs |
| versszámozás | az adat kulcsa Károli-számozású | megjelenítéskor KJV-szám a `Karoli_versmegfeleltetes.tsv`-ből | az Ószövetségre igen; az Újszövetség hiányzik (N-F114a) |
| keresőháló | `eszkozok/teljesseg_meres.py` 2. hálója és a közös besoroló | ugyanez nyelvi kapcsolóval, KJV-szavakkal | az eszköz megvan; angol szóalak-tábla nincs |
| a lap két szótári pontja (a fordítás megfelelői; rejtett és hamis párhuzam) | Károli–Strong párosítás (598 715 pár) és a szótári alakok | **ugyanígy, a meglévő KJV–Strong táblából** (`konkordancia/KJV_Strongs_teljes.tsv`, 349 308 sor, 31 099 címkés vers), a forrás megjelölésével | igen; csak a címkézett szavak, morfológia nélkül |
| a próza idézet-mércéje | kapuk a Károli szövegéhez (IDEZET, E34, E41) | ugyanezek a KJV szövegéhez | nyelvi kapcsoló kell |

**További nyelvfüggő rétegek:**
- **Szótárak:** a BDB és a Thayer angol eredetije szakaszonként megvan (36 621 és 17 220 sor), az angol lap fordítás nélkül idézi; a bennük álló igehelyek számozását KJV-re kell váltani.
- **Generátor:** 1 190 sablonmondat és 337 névtábla-sor, mind magyar; nyelvi kapcsoló nincs; a kódban kb. 1 770 sorban áll magyar szöveg (felső becslés).
- **Adatmezők:** magyar olvasói szöveg áll a jelöltek indoklásában (961 sor), az előfordulások funkciójában (251), az olvasói indoklásokban (99), a visszhang és a kapcsolatok megjegyzéseiben.
- **Próza:** a hat forrás együtt 25 642 szó.

**Három tervezési szabály:**
1. **A meglévő táblák sémája nem változik.** Minden angol szöveg oldaltáblába kerül (`adat/en/`), a sor kulcsával és a forrás lenyomatával, az `eszkozok/nyilt_mag_angol.py` és az `adat/nyilt_angol.tsv` bevált módján (elavulás-kapuval). Így a magyar lapok bájtra változatlanok maradnak.
2. **Bibliai idézetet soha nem fordítunk.** Az angol próza és a lap csak a KJV szó szerinti szövegét idézi, kapu méri.
3. **A két prózát a döntésváz tartja egyben.** A váz a cikk kötelező döntéseinek nyelvfüggetlen listája (határ, irány, funkció; igehellyel és Strong-számmal). Új cikknél az érvnaplóból és a vitalapból áll elő; a két kiadott cikknél, ahol érvnapló nincs, a jóváhagyott magyar próza állításlistájából (a döntések, nem a mondatok). Azért nincs: az érvnaplót 11-16-án vezettük be (F224, #749), az ISTENTISZT-001 1. kiadása 11-04-i, a HAMART-001 prózája 11-05-i, és azóta egyik sem íródott újra, csak javult. Mindkét prózának ki kell mondania a határ és az irány sorait, és egyik sem mondhat ellent a váznak.

**Egy angol cikk útja:**

| Lépés | Mit csinál | Kész, ha |
|---|---|---|
| E1 | a cikk KJV-rétege: a láncversek KJV-szava a táblából, az író megerősítésével (DT1263: a projekt jelöli ki); KJV-háló és besorolás | minden találat pontosan egy csoportban; az új jelölt a határ-ülésre megy, kiadott cikknél a következő kiadás bemenete |
| E2 | döntésváz | minden határ- és irány-sor forrással áll |
| E3 | angol adatmezők az oldaltáblákban | hiányzó vagy elavult sor 0 |
| E4 | angol próza egy kézből, egy menetben, az adatból és a vázból; a magyar prózát az író nem kapja meg | minden rés megírva; idézet csak KJV |
| E5 | ellenőrzés: gépi rész, állítás-ellenőr a KJV szövegével, vázegyezés, angol lektor, olvasói kapu | hamis állítás 0; vázellentmondás 0; magyar maradvány 0 |
| E6 | angol lap a generátorból, friss olvasó a kész lapon | kapuzöld; a magyar lap bájtra változatlan |
| E7 | a te ülésed: a csak angolul álló állítások magyar kivonattal, a mért számok, egy mintaoldal; a közzététel szava | a szó szerinti jóváhagyásod rögzítve |

**Az első kétnyelvű cikk az ANTROP-001** (DT-F241cif; a szerkesztő, 2027-01-02: „Azzal, hogy az ANTROP újrairás már angolul is elkészülne”, „Igen, rögzítsd”). Ezen próbáljuk ki az angol utat, és mérjük meg az árát; az angol próza itt sem fordítás. Ez csak a sorrendben első: a többi lexikoncikk is kap angol változatot, az ISTENTISZT-001 is („de majd ennek is lesz angol verziója”), időpont nélkül. A két kiadott cikknél (HAMART-001, ISTENTISZT-001) a döntésváz a 3. szabály szerint, a jóváhagyott magyar próza állításlistájából készül. A tervező korábbi ajánlása (ISTENTISZT-001 mint próbacikk) ezzel elavult.

## 4. Ütközik-e a küszöbös lapok kiadásával
**A kiadás útja ma:** KI23 → KI24 → KI16.6–KI16.9, KI25 → KI26 → KI18 → KI19 → KI20 (a te nézésed) → KI21 (a HAMART-001 3. és az ISTENTISZT-001 2. kiadása). Utána indul a 239 (TEREMT-001), a 297 (ANTROP-001) és a KU20 (ALVIL-001, TEREMT-002).

| Közös pont | Ki írja a kiadás oldalán | Az én lépésem | Feloldás |
|---|---|---|---|
| `eszkozok/lapgen/`, `adat/lapgen_sablonok.tsv` | KI16.6, KI16.7, KI23.3, KI23.4, KI23.21; később KU18.1, KU10.2, KU6.1, KU27.1 | a generátor nyelvi kapcsolója (A5) | a generátor gazdájának sorában, a KU27.1 után; az angol sablon új fájl |
| `eszkozok/proza_allitas.py` | KI16.8; később KU10.1 | szűk lista (V2), angol mód (A6) | a KU10.1 után, sorban |
| `MUNKAMENET.md`, `adat/SEMA.md`, `eszkozok/ellenorzes/szabalyok.py` | KU21.1, KU10.1, KU23.2, KU27.2 | a vitalap kiegészítése és a három ülés szabályhelye | a sor végén, egy író egyszerre |
| `motivumok/HAMART-001.md`, `ISTENTISZT-001.md`, `adat/jeloltek.tsv`, `adat/elofordulasok.tsv` | KI16.7, KI16.8; később KU18.2 | az angol cikk | nem írja őket, csak olvassa; az angol az `adat/en/` alá kerül |
| az állítás-ellenőr szerepfájlja | a kiadás saját ellenőrzései ezzel futnak | egy bemeneti sor (V2) | csak a KI21 után változik |
| `adat/terv_*.tsv` | a kapitány | a javasolt tasksorok | külön javaslatfájlban, a kapitány veszi fel |
| a lapgen gépsora | egyszerre egy lapgen-futás | az angol lap generálása | a VPS sorában, a kiadás után |
| heti keret | 56% elhasználva, 5 nap a nullázásig (mérve 2026-12-28) | minden lépés | a kiadásé az elsőbbség |

**Ítélet: nem ütközik, három feltétellel.**
1. A kiadásig csak ez a tervdokumentum megy be. A szavad 12-20-ról: „Most ez kiadás előtt ismét viszi a keretet. És soha nem lesz kész a generátor”.
2. Az új szabályokat nem párhuzamos író viszi, hanem a már sorban álló taskok után jönnek: KU21.1 → KU10.1 → KU23.2 → az új lépések.
3. Az angol a kiadásig és utána is csak új fájlba ír; a generátor nyelvi kapcsolója a KU27.1 után jön, és a magyar lapok bájtazonossága a kapuja.

**A négy hátralévő küszöbös cikk útja nem lassul.** Az ANTROP-001 és a TEREMT-001 ma is a vitalapra (KU10.1) vár; a kiegészítés ugyanabban a lépésben készül el.

## 5. A lépések (javaslat; a végleges számot a kapitány és a `/befogad` adja)
Becslés nyers session-órában, mérés nélkül; tervezéshez ×1,7.

| Lépés | Mit csinál | Modell/effort | Függ | Kész, ha | Becslés |
|---|---|---|---|---|---|
| V1 | a vitalap kiegészítése a KU10.1-ben: sáv és idő oszlopok, a „bírálat megvan” feltétel, a döntési lap nézete (`eszkozok/lektor_felulet/epit.py`) | opus/high | a KU10.1 része | három próbasértés bukik: hiányzó bírálat, válasz nélküli S sor, próza nyitott S sorral | 2–3 |
| V2 | szűk lista az új cikk adatmondatairól; egy bemeneti sor az állítás-ellenőr szerepfájljában | opus/high | KU10.1, KU23.2, KI21 | kimutatás: mely mondatfajtát méri gép; a lista minden sora ítéletet kap; régi cikk döntését nem érinti | 2–4 |
| M1 | a három ülés a szabályhelyen; a `MUNKAMENET.md` C) nem hosszabbodik (DT944/DT952); a 116. sor javítása | sonnet/high | V1, V2 | a C) szakasz megállásai három ülésre mutatnak; a hivatkozás-ellenőrzés zöld | 1–2 |
| P1 | első éles használat: az ANTROP-001 (AN2, AS2) és a TEREMT-001 (TS1) döntési lapja | a 297 és a 239 terve szerint | V1 | a lap sorszáma, a várakozás és a leletek sávonként mérve | a két terv része |
| A0 | angol felmérés, csak olvas: mely magyar szöveg jut a lapra a kódból, hány sablon kér angol nyelvtant, az újszövetségi versszám-eltérések | sonnet/high | KI21 | számok proveniencia-sorral; ebből pontosul az A5 becslése | 2–3 |
| A1 | a meglévő KJV–Strong tábla bekötése: lefedettség, versszám-átváltás, a forrásmegjelölés szövege, a `licencek.tsv` megjegyzése a 12-26-i idézetekkel; az ellentmondó licencszövegek javítása az N330 tétele marad, mert a `konkordancia/` más nyitott task írható útja | sonnet/high | A0 | a próbacikk láncverseinek KJV-szava a táblából kiolvasható vagy név szerint nyitott | 1–2 |
| A2 | angol szóalak-tábla, újszövetségi versmegfeleltetés, angol könyvnév-forma | sonnet/high | A0 | a KJV minden szóalakja szótári alakot kap vagy név szerint nyitott | 3–4 |
| A3 | a háló és a besoroló nyelvi kapcsolója | opus/high | KU23.2, A1, A2 | a magyar kimenet bájtra változatlan; az angol téves megnevezése legfeljebb 2% | 3–5 |
| A4 | angol oldaltáblák, angol terminológia, elavulás-kapu | sonnet/high | A0 | hiányzó sor a próbacikken 0 | 4–6 |
| A5 | a generátor nyelvi kapcsolója, angol sablon- és névtábla, a két szótári pont KJV-bemenete | opus/high | KU27.1, A1–A4 | a magyar lapok bájtra változatlanok; az angol próbalap generálható | 12–20, az A0 pontosítja |
| A6 | angol kapuk és szerepek: idézetmérce, olvasói kapu, vázegyezés, angol prózaprompt | opus/high | A3, V2 | a próbasértések buknak | 4–6 |
| E1–E7 | az első angol cikk: ANTROP-001 | a lépések szerint | A1–A6 | a 3. pont táblája szerint | 6–10 |

**Sorrend:**
```
kiadás előtt:         csak a tervdokumentum
kiadás után, író sor: KU21.1 → KU10.1 (benne V1) → KU23.2 → V2 → M1
mellette:             A0 → A1, A2, A4   (csak új fájl és a licenctábla megjegyzése)
az író sor után:      A3 → A6
a KU27.1 után:        A5 → az angol próbalap (E6)
cikkek:               ANTROP-001 és TEREMT-001 a vitalappal, ahogy a tervük mondja;
                      az ANTROP-001 angolul is: az E1–E5 lépés a magyar próza után, az A5 előtt is elkészül;
                      a magyar lap nem vár az angol generátorra
```
A te időd: a döntési lap ülése cikkenként kb. 10–20 perc (becslés a TEREMT-001 6 és 11 percéből).

## 6. A fő fájlok
- **Módosul:** `eszkozok/proza_allitas.py` (szűk lista, angol mód); `eszkozok/teljesseg_meres.py`, `eszkozok/karoli_halo/besorolo.py` (nyelvi kapcsoló); `eszkozok/ellenorzes/szabalyok.py` (a vitalap kapuja, angol kapuk); `.claude/agents/allitas-ellenor.md`; `MUNKAMENET.md` C); `adat/SEMA.md`; `.claude/commands/kiadas.md`; `adat/licencek.tsv` (megjegyzés); `eszkozok/lapgen/` (A5).
- **Új:** `adat/en/` (angol szóalak-tábla, oldaltáblák, angol sablon- és névtábla, döntésváz), `lexikon_en/` (az angol lapok), az angol prózaprompt. Az angol fájlok azért kerülnek külön könyvtárba, mert az `adat/szoto/` és a `lexikon/` más nyitott task írható útja; a végleges helyet a megvalósító lépés rögzíti a sémában.
- **Változatlanul felhasznált:** `.claude/agents/biralo.md`, `hatar-ellenor.md`, `lektor.md`; `eszkozok/bizonyiteklap.py`; `eszkozok/nyilt_mag_angol.py` és az `adat/nyilt_angol.tsv` módszere; `eszkozok/lektor_felulet/epit.py`; `konkordancia/KJV_teljes_szoveg.tsv`, `KJV_Strongs_teljes.tsv`, `Karoli_versmegfeleltetes.tsv`; `adat/bdb_szakaszok.tsv`, `adat/thayer_szakaszok.tsv`.

## 7. A KJV Strong-címkéi
- **A szöveg** közkincs (DT210, 10-18); az Egyesült Királyságban a nyomtatás és az import koronaengedélyhez kötött.
- **A címkékről a 12-26-i kutatás tisztázta az eredetet:** a „GPL” jelölés egy 2023-as mezőcsere, nem az eredeti engedély; a megengedő olvasat az erősebb (közkincs-ígéret, 2005-ös igen, 2008-as megerősítés). Az újszövetségi címkék a CrossWire saját, közkincsnek hirdetett munkája; az ószövetségiek a Bible Foundationtől jönnek, eredetileg az Online Bible számára készültek, ott maradt kockázat.
- **Előzmény:** a táblasor 10-01-től „tisztázott”, 10-02-től „közkincs” volt (DT-F33d), 10-05-től `tisztazatlan` (DT-F42d), 10-12-én a DT124 GPL-nek mondta. A `licencek.tsv` állapota a kutatás saját javaslatára ma is `tisztazatlan`.
- **A döntéseid:** 12-26-án a három lehetőség közül azt választottad, amelyikben nincs saját párosítás (DT1263). Ma: a két szótári pont minden angol cikkben áll, a forrás megjelölésével („Mindenhol, forrással”). Ez a DT1263 ingyenes olvasóra szóló szövegét a cikkekre is kiterjeszti; a döntéssor ezt a mondatodat rögzíti.
- **Fizetős kiadás előtt** a kutatás írásos megerősítést javasol a CrossWire-től. Ez külső közlés, a te lépésed.

## 8. Ellenőrzés
- **A terv táblája:** a tasksorok függésében nincs kör, és két egyszerre futtatható lépés nem ír közös fájlt (szkripttel mérve; az eredmény a tasksorok fájljának fejlécében áll).
- **Vitalap:** a három próbasértés (V1); a szűk lista kimutatása és a régi cikkek érintetlensége (V2). Parancsok: `python eszkozok/teszt_proza_allitas.py`, `python eszkozok/proza_allitas.py --kapu`.
- **Megállás:** az ANTROP-001 és a TEREMT-001 döntési lapjának sorszáma és várakozási ideje mérve; késői döntés miatt újraírt próza 0.
- **Angol:** a magyar lapok bájtazonossága az A3 és az A5 után (`adat/lap_hibaszam.tsv` lenyomatai); a próbalapon magyar maradvány 0, nem szó szerinti KJV-idézet 0, vázellentmondás 0. Parancs: `python eszkozok/karoli_halo/teszt_karoli_halo.py`.
- **Minden PR:** `python eszkozok/push_elott.py`, `python eszkozok/feladatok.py ellenoriz`, a lapgent érintőnél a VPS gépsora.

## 9. Ami még a te szavad
1. A határ-ellenőr indítás előtti engedélyezésének megszüntetése (1. pont).
2. *(Eldőlt, 2027-01-02, DT-F241cif: az első kétnyelvű cikk az ANTROP-001; a többi cikk is kap angol változatot.)*
3. *(Eldőlt, 2027-01-02: az A0 nem új mérés, hanem összevetés a kész felmérésekből; a szerkesztő: „a kjv leyert szerintem felmértük - ebből irtuk meg a tervet”.)*
4. A CrossWire-levél a fizetős kiadás előtt (a te lépésed, nem sürgős).
5. Kapjon-e a két kiadott cikk (HAMART-001, ISTENTISZT-001) utólag érvnaplót és egy bírálatot a vitás pontjaira. Élő bírálat egyiken sem futott, csak a 11-15-i próba visszajátszása (ISTENTISZT 5/6, HAMART 1Móz 8:21 5/5). Ajánlás: igen, a két cikk saját angol változatának E2 lépésében (időpont nincs), az ISTENTISZT-001-gyel kezdve; a határ és a régi döntések nem nyílnak újra. Becslés: cikkenként 2–3 session-óra.

## 10. A jóváhagyás után
1. A terv ezzel a dokumentum-PR-ral kerül a repóba. Mellette áll a tasksorok (`naplok/TERV_CIKKIRAS_EGYSEGES_taskok.tsv`) és az indítási sorok (`naplok/TERV_CIKKIRAS_EGYSEGES_inditas.tsv`) javaslatfájlja; a döntések a `dontesek/uj/f241-cikkiras-egyseges-terv.md`, a nyitott tételek a `nyitott/uj/f241-cikkiras-egyseges-terv.md` fájlban, helyőrzővel.
2. Más nem indul: a lépéseket a kapitány veszi fel a tervtáblába, a te szavadra.
