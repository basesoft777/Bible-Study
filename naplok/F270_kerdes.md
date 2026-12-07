# F270 — kérdések az integrátornak (241 Z20, 2. kör, 1. szakasz: részmérés-pont)

*A tervező gazda (claude-opus-5-5), ág: `claude/f270-hibafajta2`. Út: `naplok/F241_IRANYITAS.md` „Kérdés a gazdától”; a választ a „Nyitott kérdések” táblában várom, a main-en. A gazda a szerkesztő döntése szerint (2026-12-06, „Igen, ott cserélj”) itt átad: `naplok/F270_atado.md`; a választ az új gazda hajtja végre. A lapok: a gyors próba kimenete a VPS-en (`~/.pardes/f270/alap` = a main b5253133, `~/.pardes/f270/uj` = az ág c55db64b), proveniencia: `scope=TEREMT-001,HAMART-001,ISTENTISZT-001 | forras=lapgen_gyors_proba.py --osszevet | ts=2026-12-06`. A mérés: `naplok/F270_jelentes.md`.*

## F241-K7 — a Z21-mérés: hogyan folytatódjon a 2. kör? · `valaszolt`

**Kérdés:** a 2. szakasz (a maradék S1-fajták) mondatfajtánként fusson, egy körben (ajánlás: kb. 3–4 munkaóra), vagy a 4. szakasz menjen táblára cserélésre (Z22, kb. 6–10 munkaóra, és a tartalmi hibák kb. fele utána is javítandó)?

1. **Az 1. szakasz:** a 7 fajta 13 S1-helyéből 13 eltűnt; mellékesen a HF34 és a HF27 is. Ár: kb. 1,7 munkaóra (becslés: kb. 3), 3 generálás. A D4 szerint eddig kb. 6,7 munkaóra a 20-ból.
2. **Közös gyökér:** a 7 fajtából 5 két számítási okra ment vissza (tartomány-vers; az LXX-összevetés helyettesített tokenje). A maradék 12 fajta kb. 9 gyökér; a HF29 és a HF38 ugyanezekre megy vissza, a HF35–HF37 egy közös gyökér (tulajdonnévi homográf a társlistán).
3. **Miért nem a tábla:** a maradék 12-ből csak egy-kettő számot felmondó mondat; a többi tartalmi állítás (rossz szó, hamis „mögött” szó, ellentmondó gyök-adat, sajtóhibás hely jelölése). A tábla ezeket más alakban mutatná, nem javítaná.
4. **A szakaszba javasolt mellék-tételek** (ha a K7 válasza a mondatfajtánkénti út):
   - a K4 (HF-K4: a BDB-glossza első tagmondata példaleírás, 2 hely, a közös `eszkozok/szotari_glossza.py`-ban, mert az olvasó szókártyája is ugyanazt mutatja);
   - a HF-F270b (a tagolatlan Thayer-szócikk 2. táblás „—”-ja, 7 hely, TEREMT);
   - a HAMART-001 visszaesés-kapujának VISSZHANG BUKÁS (0 → 1) sora: a main lapján is áll, a K5 törlése nem okozta; új elfogadási sor vagy javítás kell (a szerkesztőé, ha elfogadás).

## F241-K8 — a javított lapszöveg jóváhagyása (a brief ⛔ 8. pontja) · `valaszolt`

**Kérdés:** jóváhagyod-e az alábbi új lapszöveget? Új sablonmondat nincs; a jóváhagyott mondatok szövege változatlan, csak az értékeik és a hely változnak. A 4. pont egy nullaelemes mondatra kér döntést.

1. **HF13, HF14, HF33 (+ HF34, adámá), 4.5 LXX-híd, HAMART:** a szó versszáma a szó saját versei (az áttekintő táblával és a 4.8-cal egyezik).
   - régi: `Az אָבַל (ával) a motívum 4 ószövetségi versében áll; … A görög fordításban 4 vers görög megfelelője nincs megállapítva.`
   - új: `Az אָבַל (ával) a motívum 2 ószövetségi versében áll; … A görög fordításban 2 vers görög megfelelője nincs megállapítva.`
   - továbbá: álá 3 → 2, árar 7 → 4 („3 versben ugyanaz a görög szó …; 1 versben ugyanannak a szócsaládnak egy másik tagja”), chámász 11 → 12, sáchat 8 → 7, iccávón 1 → 2, adámá 10 → 11.
2. **HF32, ISTENTISZT 4.5:**
   - régi: `A שֵׁם (sém) a motívum 16 ószövetségi versében áll; a görög fordításban 13 versben ugyanaz a görög szó áll, mint az Újszövetségben; 2 versben ugyanannak a szócsaládnak egy másik tagja áll; 1 versben a szónak nincs görög megfelelője.`
   - új: `A שֵׁם (sém) a motívum 16 ószövetségi versében áll; a görög fordításban 16 vers görög megfelelője nincs megállapítva.`
   - A sém LXX-megfelelője (ὄνομα) nem a motívum szava, és a társítási adat nem nevezi meg; az új mondat ezt mondja, hamis egyezést nem.
3. **HF07, 4.2 kártya, HAMART:** a „nem idézi” lista csak olyan verset sorol, amelyben a szó áll.
   - régi: `**A motívum helyein:** Jer 12:4, Hós 4:3 → Qal — gyászol, búsul. A szótár ezt a helyet nem idézi: Hós 4:1, 4:2.`
   - új: `**A motívum helyein:** Jer 12:4, Hós 4:3 → Qal — gyászol, búsul.`
   - ugyanígy: álá (az Ézs 24:5 kimarad), árar („nem idézi: 5Móz 28:18”, az 1Móz 4:10 kimarad).
4. **HF11, 4.11 Rejtett / hamis párhuzam:** a kulcsszó csak a saját szövetségében mér; a zárójel a motívum bármely más szavát megnevezi.
   - HAMART: `**Hamis párhuzam:** 2066 olyan Károli-vers …` (régi: 2310), 23 sorban zárójellel, pl. `2Móz … 8:24 (a versben: שָׁחַת (sáchat))`, `4Móz … 13:20 (a versben: רַע (ra))`.
   - ISTENTISZT: a 17 ószövetségi vers (a görög ἐπικαλέω „hív”-ja) kiesik; a lapon: `**Hamis párhuzam** nincs. Aki a Károliban a „hív” vagy … szóra keres, a 18 találat 0%-a nem a motívumhoz tartozik, és a motívum 2 helyét nem találja meg; …`
   - **Döntés kell:** a „18 találat 0%-a nem a motívumhoz tartozik” igaz, de esetlen nullaelemes alak (DT1064 (3)). Javaslat új sablonsorra (`s4.p14.kov.rejtettel.nulla`): „Aki a Károliban {kulcsszavak| vagy } szóra keres, a {talalat} találat mind a motívumhoz tartozik, de a motívum {rejtett} helyét nem találja meg; …” (a mondat folytatása változatlan). Jóváhagyod ezt, vagy más szöveget kérsz?
5. **HF12, 4.2 kártya:** a kétszer álló szó verse a 2. táblával egyezően pont nélkül.
   - TEREMT, régi: `… · 5Móz 8:7, Zsolt 42:8, Ez 31:4, 31:15 → 4. mély, mélység, folyóról …`; új: `… · 5Móz 8:7, Ez 31:4, 31:15 → 4. … A szótár idézi, de a jelentéspont nem azonosítható: Zsolt 42:8.`
   - ISTENTISZT, új: `**A motívum helyein:** 1Móz 12:8, 13:4, 21:33, 26:25 → első szócikk, 3. név: Isten megjelölése · 1Kir 18:26 → első szócikk, 4. név: hamis istenekről. … A szótár idézi, de a jelentéspont nem azonosítható: 1Móz 4:26, 1Kir 18:24.`
   - **Mellékhatás, HAMART H7843 (שָׁחַת):** `1Móz 6:12, Zsolt 14:1, 53:2 → Hiph'il 2 — erkölcsileg megront, romlottan cselekszik` (régi: az 1Móz 6:12 a Niph'al alatt is); az apparátusban a „Pi'el 2” és a „Hiph'il 1” egy futamban: `Pi'el 2 – Hiph'il 1 (3 szakasz): elferdíteni, megrontani, a bölcsesség tárgyesetével · elront, tönkretesz (termést, földet)`.
6. **K6, HAMART 3. Kizárt, 1.3 és 4.11:** `| JSir 3:47 |`, `| JSir 2:8 |` a Jeremiás után (régi: `Sir`, a Jelenések után); a 4.11 listájában `- JSir 2:1, 2:2, …`.

## A K7 és a K8 válasza (az integrátor üzenete az új gazdának, 2026-12-06; a benne álló válaszok döntések)

- **F241-K7:** mondatfajtánként. A szerkesztő: „Igen, így” (a kérdés: „A maradék 12 hibafajta is mondatfajtánként menjen, mint az eddigi 7?”). A táblára cserélés (Z22) nem indul. A 2. szakasz: a 12 maradék S1-fajta, a K4 (HF-K4, a közös `eszkozok/szotari_glossza.py`-ban, az olvasó szókártyáján is mérve), a HF-F270b (7 hely) és a K8 alábbi tétele. A HAMART-001 VISSZHANG BUKÁS (0 → 1): az okát keresni kell; ha javítás helyett elfogadási sor kell, az kérdésként jön.
- **F241-K8:** az 1–3., 5. és 6. pont jóváhagyva a kérdésfájl alakjában; a 4. pontból a HAMART zárójeles „másik szó”-ja és a hamis lista szövetségi szűrése is. A 4.14 következtető mondata (`s4.p14.kov`, `s4.p14.kov.rejtettel`) **nem jóváhagyott**, és a javasolt nullaelemes sablonsor (`s4.p14.kov.rejtettel.nulla`) nem készül. A szerkesztő a javasolt változatra: „ez nem értelmes mondat”. Az integrátor mérése: a `konkordancia/Karoli_1908.tsv`-ben a „hív” 366 versben áll, a „segítségül hív” 30-ban, a lap 18 találatot mond; a `{talalat}` (a kulcsszavas motívumsorok − rejtett + hamis) nem az, amit a Károliban kereső olvasó kap: hamis olvasói állítás. Tétel a 2. szakaszban: a kulcsszavas keresés mérése a teljes Károli-szövegen (kulcsszavak és kombinációk szerint), és a mondat azt mondja, amit mért, egy-, több- és nullaelemes változatban; ugyanez a HAMART „2079 találat, 99%” mondatára. Az új mondat a lapon látott alakban kérdésként jön jóváhagyásra.

---

# A 2. szakasz kérdései (az új tervező gazda, claude-opus-5-5, 2026-12-06)

*Ág: `claude/f270-hibafajta2`. A lapok a VPS-en: `~/.pardes/f270/alap` = a main b5253133, `~/.pardes/f270/uj4` = az ág d89dac2e; proveniencia: `scope=TEREMT-001,HAMART-001,ISTENTISZT-001 | forras=lapgen_gyors_proba.py --osszevet | ts=2026-12-06`. A mérés: `naplok/F270_jelentes.md` „2. szakasz”. A választ a main-en, a `naplok/F241_IRANYITAS.md` „Nyitott kérdések” táblájában várom; addig nem zárok (brief 10.) és nem nyitok PR-t.*

## F241-K9 — a 2. szakasz lapszövegének jóváhagyása (a brief ⛔ 8. pontja) · `var`

**Kérdés:** jóváhagyod-e az alábbi új lapszöveget? Két új mondatfajta van (1. és 2. pont, új sablonsor); a többi pontban a meglévő, jóváhagyott sablonok értéke vagy ága változik.

1. **Új mondat — K8, 4.14 következtető mondat** (a régi `s4.p14.kov` és `s4.p14.kov.rejtettel` helyett). A szám az olvasó szótári alakos keresésének szabálya a teljes Károli-szövegen (kulcsszavanként a versek; „együtt keresve”: a versek, amelyekben a kombináció minden kulcsszava áll; a „motívum helye” a motívum B03-soraiból). A számok egyeznek az olvasó-szerver keresésével (hív 257, név 879, segítségül 67, föld 2474, átkoz 79). Az integrátor 366-os „hív”-ja és 30-as „segítségül hív”-ja más keresési szabály (részsztring, ill. szomszédos szópár); a lap a szótári alakos szabályt mondja ki.
   - ISTENTISZT (több kulcsszó, hiánnyal): `Aki a Károliban a kulcsszavakra keres (szótári alak szerint), ezt kapja: a „hív” 257 verset ad, ebből 14 a motívum helye, a motívum 6 helyét viszont nem találja meg; a „segítségül” 67 verset ad, ebből 18 a motívum helye, a motívum 2 helyét viszont nem találja meg; a „név” 879 verset ad, ebből 20 a motívum helye; a „hív” és a „segítségül” együtt keresve 40 verset ad, ebből 14 a motívum helye; a „név”, a „hív” és a „segítségül” együtt keresve 24 verset ad, ebből 14 a motívum helye. A motívum ezért ezeknél a szavaknál is az eredeti szavak alapján kereshető, nem a magyar fordítás alapján.`
   - HAMART: `Aki a Károliban a kulcsszavakra keres (szótári alak szerint), ezt kapja: a „föld” 2474 verset ad, ebből 37 a motívum helye; az „átkoz” 79 verset ad, ebből 9 a motívum helye, a motívum 1 helyét viszont nem találja meg. A motívum ezért …` (a régi „2079 találat, 99%” helyett).
   - Egy kulcsszónál (a három lapon nincs ilyen; sablon): `Aki a Károliban a „mélység” szóra keres (szótári alak szerint), 68 verset kap; ebből 31 a motívum helye, a motívum 13 helyét viszont nem találja meg.` (hiány nélkül: `…; ebből N a motívum helye.`). Ha egyik kulcsszónál sincs hiány, és mindegyik találatainak legalább fele a motívumé, a záró mondat helyett a meglévő `s4.p14.kov.megbizhato` áll. Kulcsszó nélkül változatlan (`s4.p14.nincs_kulcsszo`).
   - **Miért nem „N versben áll”:** a „hív” a 4.13 szerint a motívum 18 helyén áll („hívá”, „híván” …), a szótári alakos keresés ebből 14-et talál (a régies alakok egy részét a B55 nem köti a „hív”-hoz). A mondat ezért a keresés eredményét mondja, nem a szó előfordulását.
   - **Választás:** ha az ISTENTISZT mondata túl hosszú, az „együtt keresve” elemek elhagyhatók (a mérés megmarad, a lap csak a kulcsszavankénti számot mondja).
2. **Új mondat — HF39, HAMART 4.6 görög rész** (`s4.p7.csalad.gorog`): `Az ἐπικατάρατος (epikataratosz) és a κατάρα (katara) a καταράομαι (kataraomai) szócsaládjából való; a kétnyelvű szótár szerint e szónak héberül az אָרַר (árar) felel meg, és a motívum ószövetségi helyein ez a szó áll (1Móz 3:14, 1Móz 4:10-11, 1Móz 12:3, 5Móz 28:18). A többi szónál a szótár nem ad ilyen kapcsolatot.` (régi: a zárómondat a családmondat nélkül, hamisan).
3. **HF35–HF37, 4.5 társlista:** a tulajdonnévi homográf lemmával és kiejtéssel, Strong és szólap nélkül (mint az 5. szakaszban): TEREMT `πόντος (pontosz): 1 vers` (régi: `Πόντος ([Pontosz](/szo/G4195)…)`), HAMART `καρπός (karposz): 9 vers`, `στάχυς (sztakhüsz): 1 vers`.
4. **HF38 és a testvérhelye, ISTENTISZT 4.5–4.6 és 5.:** a sém családmondata elmarad; a 4.6: `… kapcsolata egy szónál (a קָרָא (kárá)) erős` (régi: „két szónál (a kárá és a sém)”); a sém mondata: `A שֵׁם (sém) a motívum 16 ószövetségi versében áll; a szónak a motívumban nincs újszövetségi párja, ezért egyezés nem várható. A görög fordításban 16 vers görög megfelelője nincs megállapítva.`; az 5. szakasz bevezetője: `… két szón keresztül …` → `… egy szón keresztül …: a קָרָא (kárá).` Az 5. szakasz táblája nem változik.
5. **HF30, ISTENTISZT H8034 kártya:** a látható „26:35” marad, a jelölés címe „a motívum helye: 1Móz 26:25”.
6. **HF31, ISTENTISZT G1941 kártya:** `- 2\. valakinek a neve kimondatik valaki fölött, azaz az ő nevén hívják…` és `- 3\. valamit bűnül vagy szemrehányásul valakinek a terhére róni` (régi: „— a szótár csak alakot közöl”, „— a szótár csak párhuzamot közöl”); az összefoglaló sor ugyanígy.
7. **HF-K4, 4.2 kártya és az olvasó szókártyája:** TEREMT H8415 `- 2\. (mély) tenger` (régi: „…, amely elborítja Tírust”); ISTENTISZT H8034 `- 1\. *(külön meghatározás nélkül)*` (régi: „folyóé”), az összefoglaló sorból a „folyóé” elmarad.
8. **HF-F270b, TEREMT 2. tábla:** a G0012 nyolc sorában `(a)` a „—” helyett, a tábla alatt: `(a) Szócikk egésze — mélység: a tenger mélye és az alvilág, a halottak és a démonok lakóhelye.`; a forrástáblában a Thayer-forrásjavítások a 2. szakasznál is állnak.
9. **HF26, 4.13:** ISTENTISZT `A motívum 20 igehelyén a Károli 4 különböző magyar szót használ` (régi: 13; az „úr, isten, ott, baál, előtt, ti, ábrám, örökkévaló, ő” kiesik), a „név” sora 16 helyre (az ApCsel 2:21 és a Róm 10:13 „név”-je a G3686-é); HAMART `48 igehelyén … 23` (a „színe” és az „elátkoz” kiesik).
10. **HF28, 4.11 rejtett párhuzam:** `- 2Móz 33:19 — „kiáltom előtted az Úr nevét” (az eredeti szó: קָרָא (kárá); a jellemző magyar megfelelő: „hív”, „segítségül”)` (régi: „קָרָא (kárá) + שֵׁם (sém)”); a 2Móz 34:5 ugyanígy.
11. **HF40, ISTENTISZT 4.8:** `**שֵׁם (sém)** · eredete: Strong szerint: שׂוּם · A BDB szerint a gyöke: ismeretlen` (régi: „A BDB-ben nincs adat a gyökéről.”).
12. **HF41, 4.8 rokon nyelvi tábla:** a „A BDB az alakot írás nélkül adja” megjegyzés elmarad, ahol a BDB rokon nyelvi írásai (B24) írott alakot adnak: ISTENTISZT H7121 arab `| … | arab | hangosan olvas, recitál (a Korán); a Korán | — |`; HAMART H6087 etióp `—`, H6087 arab `BDB szerint bizonytalan vagy ritka`, H2554 arab `—`. Az alak a cellába nem kerül be (az adat a K12 kérdése).

## F241-K10 — HF29: a kártya „A motívum helyein” listája a sorok vagy a héber szöveg szerint? · `valaszolt`

**Kérdés:** a 4.2-es kártya (és vele a 4.6, a 4.9 és az áttekintő tábla szavankénti száma) a motívumsor `strong` mezője szerint számolja-e a szó helyeit (ma), vagy a TAHOT szerint (a szó áll-e a motívum versében)?

- **A hely:** HAMART, az אָרַר (árar) kártyája: `**A motívum helyein:** 1Móz 3:14, 4:11, 12:3 → Qal — átkoz, átkozott. A szótár ezt a helyet nem idézi: 5Móz 28:18.` Hiányzik az 1Móz 3:17 és az 5:29: a TAHOT szerint mindkettőben áll a H0779, a BDB idézi őket (Qal, ill. Pi'el), a kártya apparátusa „a motívum helye” jelöléssel ki is emeli őket, az 5. szakasz és a „Miért fontos” próza is az árar-hoz sorolja. Az adatsorok viszont az 1Móz 3:17-et a H0127 (adámá), az 5:29-et a H6093 (iccávón) sorában tartják (soronként egy kulcsszó).
- **Mérés** (a három lapon): 17 (szó, vers) pár, ahol a szó a TAHOT szerint a motívum versében áll, de a sorában nem; mind a HAMART-on (H0127 6, H7451 4, H0779 2, H6093, H2403, H7843, H2555, H0056 1–1); ebből 14-et a BDB is idéz. A TEREMT-en és az ISTENTISZT-en 0.
- **Ajánlás:** a TAHOT szerint, egy szabállyal a kártyára, a 4.6-ra, a 4.9-re és az áttekintő táblára (különben a kártya 6 helyet mond, a 4.6 és a 4.9 4-et). Ez a HAMART szavankénti számait több helyen megváltoztatja (az F270.3 `szo_versei` szabálya bővül); a javítás és a mérés ebben a körben, a válasz után, kb. 0,5 munkaóra. A másik út: a kártya marad a sorok szerint, és az 5. szakasz igazodik hozzá.

## F241-K11 — HAMART-001 visszaesés-kapu: VISSZHANG BUKÁS (0 → 1) · `var`

**Kérdés:** elfogadási sor, vagy javítás?

- **Az ok** (mérve): a V6 szabály (sablonmondat-ismétlés legalább 3 sorban) a 9. szakasz LXX-oszlopában a „Septuaginta: a vizsgált verseken kívüli # versből # versben (#%) is ez a szó áll” tagmondatra jelez (az adámá, a chattát és a chámász sorában). A main lapján is áll; a régi lap sávonként más szórendet írt, ezért ott nem volt hármas egyezés. A K5-ben törölt elfogadás (0 → 2) két találatra szólt; az egyiket az F241.Z16 a tábla alá vitte, ez maradt.
- **Ajánlás:** elfogadási sor 0 → 1, a Z13-döntés indokával („az ismétlés a táblában rejlik”). A javítás (a keret az oszlopfejbe, a cellában csak „188/197 (95%)”) új lapszöveg és táblaterv, a kiadás előtti tervezés része. Az elfogadási sort te vagy a szerkesztő írod; ha rám bízod, a kör zárásában írom.
- **Mellékes lelet a kapun:** a V7 (a sáv- és számellenőrzés) csak a „láncon kívül” szövegre fut, az új lap „vizsgált verseken kívüli” alakjára nem, így az új generátor lapjain néma. Ma mindhárom HAMART-sor sávja helyes (visszaesést nem rejt). Javítás: a V7 mintája kiegészül (`eszkozok/olvasoi_kapu.py`, a brief határán túl): ebbe a körbe vegyem-e?

## F241-K12 — a B38 négy elavult sora (HF41 adatoldala) · `valaszolt`

**Kérdés:** frissüljön-e a B38 (`adat/visszhang_megfelelok.tsv`) négy sora a B24 / BDB-szöveg írott alakjával (ISTENTISZT H7121 arab قَرَأَ; HAMART H2554 arab حَمِسَ, H6087 etióp ዐጸበ, H6087 arab غَضِبَ), új ellenőrzés- és provenienciamezővel? A sorok a 2026-12-01-i Sefaria-frissítés előtt készültek; a H2554 és a H6087 írása már akkor is a BDB-szövegben volt. Ez adatjavítás, nem e kör generátor-munkája; a generátor addig nem állít hamisat (K9 12.). Ajánlás: külön, kis adatlépés (adat + független ellenőr egyszer, DT919).

## Talált hibák, sorolva (a `CLAUDE.md` munkamód 5. pontja szerint)

| hely | lelet | állapot |
|---|---|---|
| a teljes BDB, a három lapon kívül | HF40 maradéka: 71 szónál a B18-fej gyökkivonata rossz kivágás („-ből származtatja”, „path”), 23-nál héber szó + magyar farok; ezeknél a lapon továbbra is „A BDB-ben nincs adat a gyökéről.” állna; a `s4.p8.heber.gyok` sor már ma kiírja a rossz kivonatot („gyök (√): -ből származtatja”) | az integrátorra vár: javaslat a következő hibafajta-körre (`bemenet/gerinc.fej_alap_gyok`) |
| ISTENTISZT 4.8, H8034 | a Strong-mező „a primitive word [perhaps rather from H7760 …]”, a lapon fenntartás nélkül „Strong szerint: שׂוּם” | az integrátorra vár: félrevezető olvasói tartalom, nem vethető el; a következő körbe |
| ISTENTISZT 4.8, H7121 arámi | a „romlott” jelzés a mai B18-ra igaz („קְלרא”), a B24 Sefaria-kontextusa már a helyes „קְרָא , ܩܪܳܐ” alakot mutatja (a BDB-szöveg részleges cseréjének maradéka) | az integrátorra vár (adat, a K12-vel egy lépésben) |
| 4.11, `egyezik()` | a „megátkozom” nem egyezik az „átkoz”-zal (az igekötőt a szabály nem kezeli); a hamis és a rejtett lista szabálya | az integrátorra vár: a három lapon a hatása nem mért |
| a teljes BDB, 7 pont | a HF-K4 szabálya után „-ról/-ről” végű többszavas maradék („az emberről”, „a fazekasról”) | elvetve: hatókör-címke, nem példaleírás (az F269 esési szabálya csak a puszta „-ról/-ről” maradékra szól) |
| HAMART 4.6, `ISMETLES` 23 → 24 | két szó pár nélküli mondata ugyanazzal a zárómondattal végződik („A görög fordításban 2 vers görög megfelelője nincs megállapítva.”) | elvetve: a zajos kapu (D3 4., F241-K1), a mondat szavanként igaz |

## A K9–K12 válasza (az integrátor, local_9a4457ef, 2026-12-07; a benne álló válaszok döntések)

- **F241-K9:** a 2–12. pont jóváhagyva a kérdésfájl alakjában (a szerkesztő, 2026-11-30: „a jóváhagyottból jött hiba : te hagyod jóvá!”). Az 1. pont (a 4.14 új mondata) a szerkesztő elé megy; a válaszáig a kör nem zárul. Az integrátor újramérése: „hív” 256 (a gazdáé 257, kötőjeles alak), a többi szám egyezik. · `reszben valaszolt`
- **F241-K10:** a TAHOT szerint, a gazda ajánlásával, egy szabállyal (kártya, 4.6, 4.9, áttekintő tábla), ebben a körben. A motívumsorok nem változnak; az új elvárt értékek mérésből, a 17 pár listája a jelentésbe.
- **F241-K11:** az elfogadási sor a szerkesztőé, addig a gazda nem írja. A V7 kiterjesztése most, külön commitban, a visszaesés-kapuval előtte és utána. · `reszben valaszolt`
- **F241-K12:** igen, de külön kis adatlépés az F270 PR-ja után (a H7121 arámi „romlott” jelzéssel együtt), független ellenőrrel.
- **Talált hibák:** a HF40 maradéka és a H8034 Strong-fenntartás a következő generátoros kör bemenete; az `egyezik()` igekötő-hatását az a kör méri; a két elvetés rendben.
