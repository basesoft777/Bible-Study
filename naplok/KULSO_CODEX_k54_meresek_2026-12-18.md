# K54 számláló-pontossági mérés — 2026-12-18

1. lépés — modell: **gpt-6.1-sol**; forrás: a főmenetet indító explicit `spawn_agent(model="gpt-6.1-sol")` hívás.
2. lépés — modell: **gpt-6.1-sol**; ugyanaz a futás.
3. lépés — modell: **gpt-5.6-luna**; forrás: `spawn_agent(task_name="blind_luna", model="gpt-5.6-luna", fork_turns="none")`, azonosító: `/root/k54_main/blind_luna`; a D23-folytatásban külön `spawn_agent(task_name="blind_d23_luna", model="gpt-5.6-luna", fork_turns="none")`, azonosító: `/root/k54_main/blind_d23_luna`.
4. lépés és összesítés — modell: **gpt-6.1-sol**; a főmenet folytatása. Astra nem szerepelt.

## Eredmény és korlátok

**A héber számláló mintabeli pontossága 2/19 = 0,11; a Károli-számláló pontossága 18/18 = 1,00, teljessége a korábban név szerint ismert, ma élő 24 helyen 18/24 = 0,75.** A személyjel-számláló valódi találathalmaza üres, mind a 21 régi hibát javították; sem pontosság, sem teljesség nem értelmezett. A két D23-számláló első futása hiányzó előnézeten elakadt; a felhasználó későbbi explicit engedélye után friss VPS-előnézet készült, a végső eredmények már az alábbi táblában szerepelnek.

A legalább 10-es cél nem teljesült mind az öt okra: a két D23-ok teljes pontossági halmaza egy-egy elem, az élő ismert helyek száma kettő, illetve egy. Nem növeltem mesterségesen a mintát. A későbbi VPS-generálást a felhasználó kifejezetten engedélyezte; befagyasztott kiadást továbbra sem mértem friss kimenetként.

**A lentebbi eredeti 1–4. lépés leírása az első fázist őrzi.** A „blokkolt”, „nincs bevihető D23-sor” és „fejlécfájl” ott az első fázis történeti állapota. A későbbi befejezést a végén külön folytatás rögzíti; a fő eredménytábla és a külön javaslatsor-TSV már mind az öt ok végső adatait tartalmazza.

| Ok | Mai találathalmaz / pontossági n | VALÓDI / ÁLPOZITÍV / NEM ELDÖNTHETŐ | k; MEGTALÁLT / ÁLNEGATÍV | Pontosság | Teljesség | 0,80-as küszöb |
|---|---:|---|---|---:|---:|---|
| HU-ILLESZT-SZEMELYJEL | 0 / 0 | 0 / 0 / 0 | 0; 0 / 0 | – | – | Nem értelmezett, nincs ma élő igazolt régi hely |
| HEBER-SORREND-MAGYAR-ATRENDEZ | 49 / 20 | 2 / 17 / 1 | 7; 7 / 0 | 0,11 | 1,00 | Pontosság HIBA; teljesség kis minta, k=7 |
| KAROLI-SZOTARI-ALAK | 18 / 18 | 18 / 0 / 0 | 24; 18 / 6 | 1,00 | 0,75 | Teljesség HIBA |
| VERSSZAM-ELIRAS-IDEZET | 1 / 1 | 1 / 0 / 0 | 2; 1 / 1 | 1,00 | 0,50 | Kis minta, küszöb nem alkalmazható |
| LAPON-BELUL-ELLENTMOND | 1 / 1 | 0 / 1 / 0 | 1; 0 / 1 | 0,00 | 0,00 | Kis minta, küszöb nem alkalmazható |

A héber pontosság nevezője 19: az egy NEM ELDÖNTHETŐ beleszámít n=20-ba, a hányadosba nem. A héber teljesség 49 korábban ismert jelölt visszaellenőrzéséből származik: 41 helyen a hosszabb javítópár már helyesen rendezi a szöveget, további 1 tartalmilag nem igazolható; ezek NEM IGAZOLT sorok, k-ba nem kerülnek. A 49 nem 49 függetlenül bizonyított hiba volt.

## Alapállapot, olvasási korlátok

Ág: main; HEAD: `2ce83781cb75d87420e1b38ba2afd8fa15aa4765`. Az adat- és kódfájlok a mai main változatai. A munkafán előzetesen módosított két követett napló (`naplok/ALLITAS_HAMART-001.md`, `naplok/ALLITAS_ISTENTISZT-001.md`) nem része a mérésnek, érintetlen maradt. A Károli négy előkészített Codex-diffjét nem alkalmaztam: **ezek beemelése után újra kell mérni**.

Az ősök/gyökér és az érintett alkönyvtárak AGENTS.md-keresése nem adott további utasítást. A feladat szerinti öt új ítélet-TSV, egy új javaslatsor-TSV és ez az új összesítő készült; adattáblát, kódot, meglévő naplót nem írtam. Az első fázisban nem futott generátor; a külön engedélyezett D23-folytatásban négylapos VPS-generálás történt. Tesztsor nem futott; nincs commit/push. TSV-olvasás: `split('\t')`, csv modul nélkül. Minden Python-futás `python -B` kapcsolóval történt.

A módszer a `.claude/agents/szamlalo-ellenor.md` visszakövetési és ítéletszabálya; a konkrét feladat modell- és repón belüli új napló-kimeneti utasítása felülírja annak általános sonnet/repón-kívüli-egyetlen-fájl előírását. A `TERKEP.md` alapján a BDB-lánc a `lapgen/bemenet/kartya.py` és a közös `bdb_rovidites._sorrend_csere`; a Károli-lánc `szoto/hibrid.py` → `szotari_alak_epit.py` → `adat/szoto/karoli_szotari_alak.tsv`. Táblamondatokat mértem, nem a befagyasztott kiadás régi mondatait; ezért a mérési sorok nem kapnak [BEFAGYASZTOTT] jelölést.

## 1. Futtatás, populáció, reprodukció

A `hibaokok.tsv` szamlalo oszlopa szerint:

- `python -B eszkozok/hibaok_szamlalo.py --ok hu_illeszt_szemelyjel`: sikeres, 0.
- `python -B eszkozok/hibaok_szamlalo.py --ok heber_sorrend_magyar_atrendez`: sikeres, 49; külön 15 beágyazott, szándékosan kihagyott, nem hibaszám.
- `python -B eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK`: sikeres, 18; kivétel 0.
- `python -B eszkozok/d23_szamlalok.py --ok VERSSZAM-ELIRAS-IDEZET`: sikertelen, az előnézet hiányzik.
- `python -B eszkozok/d23_szamlalok.py --ok LAPON-BELUL-ELLENTMOND`: ugyanez.

A D23 hibaüzenet: `HIBA: az elonezet-konyvtar hianyzik: C:\Users\bases\.pardes\gyors_proba (generald: python eszkozok/lapgen_gyors_proba.py)`. A zárójeles generálási javaslatot nem hajtottam végre. Az 1. lépés kifejezett szabálya alapján e két okot blokkoltként jelöltem, és a többi okon tovább dolgoztam. A két TSV csak metaadat-kommentet és fejlécet tartalmaz: nem használható 0 találatos mérésként, és nincs hozzá javasolt bevihető kapcsolótáblasor.

A két számláló CLI-je csak legfeljebb három példát, illetve darabszámot ad. A teljes héber `atrendezett` listát a változatlan számlálófüggvény visszatérési pillanatában olvasó `sys.settrace`-szel vettem ki a lokális változóból; az eredmény 49, és a CLI száma 49. A Károli-függvény visszatérési listája teljes 18; a CLI száma 18. A héber lista minden elemét a pontos (Strong,sorszam,forras_alak) javítótáblakulcsra kötöttem, nem csupán Strong+sorszamra: ugyanazon soron több javítópár is állhat.

A mintasorrend reprodukciója a repó gyökeréből, írás nélkül:

```python
import sys, random
sys.path.insert(0, "eszkozok")
import hibaok_szamlalo as hs
import folt_szamlalo as fs
cap = {}
def trace(frame, event, arg):
    if event == "return" and frame.f_code.co_name == "szamol_heber_sorrend_magyar_atrendez":
        cap.update(frame.f_locals)
    return trace
sys.settrace(trace)
hs.szamol_heber_sorrend_magyar_atrendez()
sys.settrace(None)
rng = random.Random(20261218)
heber = rng.sample(cap["atrendezett"], 20)
karoli = rng.sample(fs.ok_karoli_szotari_alak("."), 18)
vak_heber = rng.sample(heber, 5)
vak_karoli = rng.sample(karoli, 5)
print(heber, karoli, vak_heber, vak_karoli, sep="\n")
```

A HU pontossági populáció üres. Károlinál mind a 18 elem szerepel; a véletlen művelet a sorrendet keveri. A teljességi tanúk teljes, előzetes listáját ellenőriztem, nem mintával szaporítottam a k nevezőt.

## 2. Ítélet és ismert helyek

**HU-ILLESZT-SZEMELYJEL.** A 2026-12-14-i megállapítás szerinti 21 régi kulcsot az `e1f675d48^` verzió `bdb_szakasz_hu.tsv` táblájából rekonstruáltam. A személyjel-minta előtt csak a héber prezentációs alakokat bontottam; a magyar ékezeteket megtartottam. Minden kulcson külön összevetettem a mai magyar kezdetet az azonos `bdb_szakaszok.tsv` EN `szoveg` mezőjével. A 21 régi nyelvtani kezdés helyén ma a saját jelentéssor áll; pl. H1869/4 „1 tapos, menetel” = „tread, march”, H4191/4 „1 meghalni” = „die”, H5927/50 saját „33. hímnemű egyes szám bemutattatni” = „3masculine singular be offered”, nem a megelőző jelentés héber igéje. Mind 21 NEM IGAZOLT, k=0. Ez a javítás helyes fennmaradását igazolja az ismert helyeken; nem bizonyít általános 1,00 teljességet vagy 1,00 pontosságot.

**HEBER-SORREND-MAGYAR-ATRENDEZ.** Minden mintán és ismert helyen a teljes Strong magyar szövegére alkalmaztam a mai közös cserefüggvényt. A hosszabb pár forrásalakjának tényleges jelenlétét a bemenetben és célalakjának tényleges jelenlétét a kimenetben külön igazoltam. A 20 mintán 17 ilyen sor van; a teljes korábbi 49-es listán 41. Példa: H0784/4 rövid párjának célalakja „עַמּוּד אֵשׁ”, de a valós magyar „(הָ)אֵשׁ עַמּוּד” futamot a 13292. javítósor már „עַמּוּד (הָ)אֵשׁ”-ra alakítja. A rövid pontos részkarakterlánc hiánya itt helyes annotált kimenet, nem elmaradt javítás.

A teljes korábbi helylista `naplok/KULSO_DEEPSEEK_heber_sorrend_1_alap_2026-12-16.tsv` hiba csoportja: 49 kulcs és pontos forrásfutam; halmaza a mai teljes listával azonos. Kizárólag helylistaként használtam; a 41-es álpozitív állítást a mai adatokon újramértem. A teljességi módban 7 élő hiba igazolt, mindet találja a számláló: H0637/8, H1980/17 (C1-es pár), H1984/24, H4828/2, H5769/14, H8034/5, H9000/5. Javítási rétegük 5 generátor és 2 adat. A 41 már rendezett és a H1980/17 másik, töredékes párja NEM IGAZOLT. A rendelkezésre álló hitelesített élő lista 7, ezért k-t nem lehet 10-re emelni új, független helyek nélkül.

**H1980/17 tartalmi bizonytalansága.** A 17925. javítósor `י י׳אֲרוֺן ׳)` → `אֲרוֺן י׳) י׳` alakokat ad, indokában Józs 4:5-tel. A magyar mondat „az י י׳אֲרוֺן ׳ ládájáról) 1Sám 6:8”, és a csere valóban elmarad. A közbeírt magyar szó miatt a pontos minta nem áll, de a töredékek és a geresek helyes BDB-beli kapcsolata ebből a két, eltérő kontextusú tanúból nem igazolható. Megtartottam a NEM ELDÖNTHETŐ pontossági ítéletet; teljességben NEM IGAZOLT. A hiány: a BDB e szövegrészének és darabhatárainak hiteles tartalmi összevetése. Nem nyilvánítottam önmagában a mechanikus találathiányt hibaigazolásnak.

**KAROLI-SZOTARI-ALAK.** Mind a 18 találat mai táblabeli értékét és a CK `hibrid.to` értékét külön leolvastam; ezek megegyeznek. A Károli-versszöveget is ellenőriztem: pl. Ézs 1:23 „Fejedelmid megátalkodottak” főnév, ezért a „fejedelmi” melléknév rossz lexéma; Én 7:12 „az én szerelmimet” birtokos+tárgyragos alak, nem lemma; 2Krón 30:6 „a fejedelmekével” kimenete „fejedelmek”, amely még többes szám. Minden tétel generátor-rétegű valódi hiba.

A korábbi `KAROLI-SZOTARI-ALAK__2026-12-14.tsv` már név szerint rögzített 18 pozitív és 6 kihagyott helyet. Ezt a teljes 24-es, előzetesen ismert listát használtam teljességre, és mindegyiket a mai táblából és a Károli-versből újraigazoltam. A 6 továbbra is kihagyott: vétkei→vétke, vétkét→vétke, vétkek→vétkek, vétkeket→vétkeket, titkát→titka, barmok→barmok. Nem a mostani véletlen mintát neveztem utólag korábbi ismert helynek. A korábbi fájl e 24 sorának mai újraigazolása alapján 18 MEGTALÁLT és 6 ÁLNEGATÍV, k=24. A hibaok leírásában külön megnevezett fájdalmait, ragadománynyal és elveszessek ma jó szótári alakot kapnak, ezért további 3 NEM IGAZOLT sor.

**Bizonytalansági szabály.** A két futáshiánynál az 1. lépés explicit továbblépési szabályát alkalmaztam; ezeknél a 2–4. lépés nem teljesült. A H1980 tételnél a módszerben engedélyezett NEM ELDÖNTHETŐ/NEM IGAZOLT ítéletet használtam. A mintavétel, visszakövetés és a bizonytalan sor nélküli nevező számszakilag eldönthető maradt; ezért a másik három ok feldolgozását folytattam, végső teljesítési állítást a két blokkolt okra nem tettem.

## 3. Vak második vélemény és felülvizsgálat

Luna külön, `fork_turns="none"` futásban kapott öt-öt véletlen mintát. Nem kapott főítéletet vagy korábbi ítéletet; kifejezetten tiltva volt számára a korábbi K54-TSV-k és a DeepSeek-jelentés olvasása. A HU 0 találatából és a két blokkolt D23-futásból nem lehet öt vak elemet kiadni; nincs helyettesítő minta.

A vak héber öt: H1980/17 (17925), H3627/6 (25438), H5909/2 (35427), H0637/8 (12856), H9000/5 (47057). A vak Károli öt: szerelmimet, Fejedelmid, fejedelmekével, fejedelmeik, fejedelmid.

| Héber elem | Első vak Luna | Pontosított végső Luna | Végső főítélet | Felülvizsgálat |
|---|---|---|---|---|
| H1980/17, 17925 | ÁLPOZITÍV | VALÓDI | NEM ELDÖNTHETŐ | A teljes magyar inputon nincs csere, de a kívánt töredékkapcsolat tartalmi tanúja továbbra sem elég |
| H3627/6 | ÁLPOZITÍV | ÁLPOZITÍV | ÁLPOZITÍV | Hosszabb (הַ)-annotált pár ténylegesen cserél |
| H5909/2 | ÁLPOZITÍV | ÁLPOZITÍV | ÁLPOZITÍV | Hosszabb (ה)-annotált pár ténylegesen cserél |
| H0637/8 | ÁLPOZITÍV | VALÓDI | VALÓDI | HU-ban szóköz, párban U+0099; a teljes magyar kimenetben fordított futam marad |
| H9000/5 | ÁLPOZITÍV | VALÓDI | VALÓDI | HU-ban nincs U+0099, a párban van; a teljes magyar kimenetben fordított futam marad |

Az első vak vélemény a javítótábla pontos forrásalakjának cserélhetőségére támaszkodott, ami nem bizonyítja a tényleges magyar szöveg cseréjét. Ítéletfelfedés nélkül kértem a teljes mai magyar mezőkből összeállított input és a tényleges kimenet ellenőrzését. Luna második válaszában a szöveges megállapítások és a címkék ellentmondtak: a három változatlan hibás futamot a záró mondat már valódi hiánynak nevezte, a felsorolás címkéi még álpozitívak voltak. Harmadik, továbbra is vak pontosításban normalizálta a címkéket a fenti végső ítéletekre. A főmenet minden eltérést újra a mai táblán és kimeneten vizsgált felül; a saját bizonytalan ítéletét megtartotta.

Károli: az első és végső vak vélemény mind az ötön VALÓDI; mind az ötben egyetértés. Hébernél kezdeti egyezés 2/5, pontosítás után 4/5; összesen kezdetben 7/10, végül 9/10. Ez ellenőrző minta, nem új pontossági vagy teljességi nevező. Luna rétegcímkéit (pl. „generátor/adat”, „megjelenítő”) nem másoltam a sémába: a főmenet az engedett egységes javítási rétegekkel dolgozott.

## 4. Szűkítési és bővítési javaslat; kapu

**Héber szűkítés.** A rövid célalak szó szerinti hiányát ne tekintse hibának, ha ugyanazon Strong ugyanazon bemeneti futamát egy hosszabb, valóban alkalmazott javítópár már lefedi, és annak helyes annotált célalakja a megjelenítésben áll. A forrás és cél konkrét előfordulási tartományát együtt kell követni; puszta szóhalmaz vagy bárhol másutt álló célalak nem elég. A forrásként változatlanul megmaradó rövid futamot továbbra is ellenőrizni kell, hogy a H5769-lánchiba ne vesszen el.

A mai 49 jelöltből 41-nél külön igazoltam ezt a lefedést; ilyen szűkítés várható jelöltszáma 49→8 (7 igazolt és 1 nyitott), a 20-as mintában 20→3 (2 igazolt és 1 nyitott). Ez a felülvizsgált adatokon számolt várható hatás, nem beépített kód vagy újramért módosított számláló. Az így maradó 3-as minta nem alkalmas a ≥10-es pontossági küszöb igazolására. A C1-es és a láncolási megjelenítési hibák javítása külön ügy; ezeket nem tünteti el a számláló szűkítése. A bizonytalan H1980-t külön forrásdöntésre kell tartani.

**Károli bővítés.** Pontossági szűkítés nem kell (18/18). A 0,75 teljesség miatt bővíteni szükséges a teljes szótárialak-tábla ellenőrzését a név szerint igazolt magánhangzó-kiejtő tőváltókra, legalább vétk-↔vétek, titk-↔titok, barm-↔barom, forráskorpusszal és szófaji kontextussal. A mostani hat ismert álnegatív visszanyerése e rögzített ismert listán 18/24→24/24 volna; a teljes korpuszra várható új álpozitívok számát ez a mérés nem állapítja meg. E bővítést és a tövezőjavítást nem építettem be. A négy Codex-diff után új futás és új vak ellenőrzés szükséges.

**Javasolt sorok.** A külön `KULSO_CODEX_k54_meresek_sorok_2026-12-18.tsv` pontosan a 7 oszlopos sémát használja, és csak a három sikeresen futott okhoz tartalmaz bevihető méréssort. A két D23-ok blokkolása kommentben áll. Az `elfogadva` minden sorban `-`: sem elfogadást, sem DT-döntést nem találok ki. Az n a séma szerint a meres mező opcionális `n=` tagjában, a k a hivatkozott ítélettábla MEGTALÁLT+ÁLNEGATÍV soraiból reprodukálható. A teljesség hiányát elfogadott pontosság nem oldaná fel. A döntés és a táblába vitel az orkesztrátoré.

**Bukó mód ma, SECE nélkül.** A változatlan `--allapot` olvasó futása szerint a hiányzó HU- és héber méréssor miatt két okon lenne HIBA; a három kis mintás okon figyelmeztetés van. A valódi mód továbbra is figyelmeztető, az adattáblát nem módosítottam. A három javasolt sor gondolati/memóriabeli beillesztésével a HU hiányzó mérés hibája megszűnne (0/0 teljesség jelzés), a héber 0,11 pontosság és a Károli 0,75 teljesség miatt továbbra is két okon lenne HIBA; a két D23 régi kis mintás kapcsolótáblasora megmaradna, de a mai élő futásuk továbbra is blokkolt. Ezt nem állítom a két D23-számláló mai helyességének igazolásaként.

## Ellenőrzés

Az öt ítélet-TSV fejléce és soronkénti 6 mezője, a javaslatsor-TSV pontos 7 mezője, az engedett ítéletek és rétegek, a pontossági/teljességi sorok egyedisége módonként ellenőrizve. A hivatalos `szamlalo_pontossag.py --meres` újraszámolása és a javasolt mezők egyeztetése az elkészült fájlokon lefutott; az eredményeket a fenti táblázat rögzíti. A két blokkolt fejlécfájlt nem számoltam érvényes mai 0/0 mérésként.


## Későbbi folytatás — a két D23-mérés befejezése ugyanazon a napon

**Felhatalmazás:** a felhasználó: „Mehet: készítsd el a friss D23-előnézetet a VPS-en, és fejezd be a két blokkolt mérést a korábbi szabályok szerint. Adattáblát ne módosíts, ne commitolj és ne pusholj.”

A folytatás 1., 2. és 4. lépésének tényleges modellje **gpt-6.1-sol**, az eredeti explicit spawnból folytatott főmenet. A 3. lépés modellje **gpt-5.6-luna**, forrás: új `spawn_agent(task_name="blind_d23_luna", model="gpt-5.6-luna", fork_turns="none")`; azonosító `/root/k54_main/blind_d23_luna`. Astra továbbra sem szerepelt. A korábbi három ok metrikáját és ítéletfájlját nem változtattam.

### Friss VPS-előnézet és proveniencia

A közös VPS-munkafa `/home/biblialex/Bible-Study` követett állapota tiszta volt, HEAD-je `89364374163f9b78fb917d349dee9caf8f7c9ff2`; a helyi `2ce83781...` objektum ott nem létezett. A releváns adat/kód/motívum-könyvtárakban 245 eltérés volt, ezért ebből a régi munkafából nem mértem mai eredményt. Nem futott rajta reset, checkout, pull, commit vagy push.

Repón kívüli egyedi pillanatkép készült:

- gyökér: `/home/biblialex/.pardes/codex_k54_20261218_main_2ce83781_v1`;
- forrás: `source/`, a helyi main pontos követett tartalmával;
- friss kimenet: `preview/lexikon/`;
- futási napló: `generalas.log`;
- alapmanifeszt: `baseline_manifest.json`;
- kimeneti és olvasásinapló-audit: `audit_report.json`.

A távoli Git-archívumot csak a helyi HEAD eltérő, követett fájljainak archívumával egészítettem ki (697 fájl, 140 892 657 bájt fájltartalom). Helyi untracked naplót nem vittem át. A másik verzióban létező három törölt fájl eltávolítása kizárólag a frissen létrehozott snapshot feloldott gyökere alatt történt. Az archívum sorvégi konverzióját csak akkor normalizáltam, ha a kapott fájl pontosan a main Git-blob hashével egyezett.

Az ellenőrzés sorrendje: **7585 main Git-blob eltérés nélkül**, utána **öt igazolt helyi CRLF-projekció** (`DONTESEK.md`, a négy motívum kézi forrása), végül **144 tényleges kötelező input nyers SHA256-ja bájtra egyezik a helyivel**. Az öt vetítésnél LF-normalizálás után a Git-blob azonossága külön igazolt; tartalmi eltérés nincs. A forrásváltozatlanságot generálás után is ellenőriztem, eltérés 0. A root független auditja szintén PASS: Git-manifeszt digeszt `7ba1845114e3576425f9adcdfb18d6508526951fd707037db0bd173f2e2640ef`; input-manifeszt digeszt `e14551253dd6b01d7a8eef3265ff283395321425ec76ed7f5cda1f4370231340`.

Futtatókörnyezet: `/home/biblialex/py311/bin/python`, **Python 3.11.18**. A gépsor induláskor üres volt. A generálás parancsa a snapshot gyökeréből:

```text
PYTHONDONTWRITEBYTECODE=1 /home/biblialex/py311/bin/python -B eszkozok/gepsor.py futtat --hatul --kizarolagos --fej-kotes-nelkul --leiras codex_k54_20261218_friss_D23 -- /home/biblialex/py311/bin/python -B eszkozok/lapgen_gyors_proba.py --kimenet /home/biblialex/.pardes/codex_k54_20261218_main_2ce83781_v1/preview --id HAMART-001 ISTENTISZT-001 TEREMT-001 ANTROP-001
```

A `--fej-kotes-nelkul` oka az ellenőrzött, különálló forráspillanatkép, amelyben nincs `.git`; a mérés a rögzített main-manifesztet használja, a közös munkafát nem. A más sessionök folyamatait nem módosítottam.

Mind a négy lap mindkét nézete, nyomfájlja és olvasási naplója elkészült: **16 fájl**, **143,6 másodperc**. A gyorspróba 1-es visszatérése a meglévő hibafajta-detektorok jelzéseiből adódott (HAMART 4, ISTENTISZT 3, TEREMT 2; ANTROP 4 jelzés); nem lapgenerálási kivétel vagy hiányzó kimenet volt. A külön történeti HELYSZÁM diagnosztika a snapshotban hiányzó Git-történet miatt nem mérhető; ezt a napló kimondja. Ez nem a D23-számláló és nem az itt mért n/k.

Az olvasási naplók rendre ANTROP 205, HAMART 210, ISTENTISZT 210, TEREMT 208 sort tartalmaznak. A generátor `bemenet/jegyzek.py::_fajl` szabálya szerint CRLF→LF-normalizált hashüket a helyi tényleges bemenetekből újraszámolva **0 eltérés**. A négy B13/`-` sor virtuális kiejtési modulbemenet, nem hiányzó fájl. A kezdeti nyers-hash diagnosztikát és a végső helyes, normalizált összevetést az auditjelentés külön mezőkben őrzi.

### 1. Futtatás és teljes kis minták

A két mai D23-parancs `--elonezet <fenti preview> --lapok mind --reszlet` paraméterezéssel sikeresen lefutott:

| Ok | Adat-találat | Lap-találat | Összesen |
|---|---:|---:|---:|
| VERSSZAM-ELIRAS-IDEZET | 1 | 0 | 1 |
| LAPON-BELUL-ELLENTMOND | – | 1 | 1 |

A találatok: `H7121 Hós 4:4`, illetve `TEREMT:896`. Okonként a teljes egy elem szerepel; `random.Random(20261218).sample(teljes_lista, 1)` ezt az egy elemet adja. Az egyetlen elem a vak minta is. A húsz elemű pontossági és öt elemű vak minta itt nem érhető el. Nem vontam be más ok találatait és nem duplikáltam elemet. A tíz elemű élő teljességi nevező sem állítható elő a rendelkezésre álló ismert helyekből.

### 2. Főítélet és teljesség

**VERSSZAM-ELIRAS-IDEZET: VALÓDI/adat.** Új, helyben már létező elsődleges tanú a `konkordancia/lexikonok_nyers/DictBDB.json` H7121 elemének nyers HTML-je: `<a href='bible://Hos.4.4'>4:4</a>`. A digitális bemenet tehát kifejezetten Hóseást linkel; a könyvfeloldás nem puszta regex-öröklési sejtés. A TAHOT Hós 4:4 teljes 14 tokenje között H7121 nincs; a Károli-vers perlésről és feddőzésről szól. A `bdb_vers_jelentes.tsv:132919` ugyanezt a Hós 4:4-et tárolja. A `bdb_jp_sefaria.tsv:132300` `nincs+hom` értéke kiegészítő eltéréstanú; önmagában nem szolgáltat helyes célverset.

A korábbi NEM ELDÖNTHETŐ könyvfeloldási bizonytalanságot ez a nyers digitális link a **mai digitális hivatkozás hibásságának** szintjén feloldja. **A helyes célvers és a nyomtatott BDB-példány eredeti állapota továbbra sincs külön igazolva.** Nem állítottam nyomtatott sajtóhiba eredetet.

A teljességi lista hét előzetesen ismert helyének újraellenőrzése: H7121 ma MEGTALÁLT; H0423 `bdb_vers_jelentes.tsv:7114` továbbra ÁLNEGATÍV. Utóbbiban az örökölt 1Móz 24:11 maradt, bár a TAHOT-ban H0423 ott 0, a 24:41-ben 2. A B78-javítás a friss HAMART 1442. sorában már helyesen 24:41-et ad, ezért a csak fejet mérő számláló ezt az elavult adat-táblasort nem látja. A másik öt ismert lapi hiba a friss kimeneten nem áll: NEM IGAZOLT. Ebből **n=1, pontosság=1/1=1,00; k=2, teljesség=1/2=0,50**, kis minta. A régi befagyasztott kiadás sorát nem emeltem be újra élő hibaként.

**LAPON-BELUL-ELLENTMOND: ÁLPOZITÍV.** A friss TEREMT 896. mondata „a szótár két jelentést különít el”; nem azt mondja, hogy két számozott pontja van. A friss nyom `h1691/proza:miert_fontos`, hívó `szamitas/resek:_elemek`; a bemenet `motivumok/TEREMT-001.md:55`. A teljes `thayer_szakaszok.tsv:35` G0012/2 feje számozatlan, de szövege ténylegesen két használatot nevez: „both as the common receptacle of the dead … and especially as the abode of demons”. A számozatlanság és a tartalmi megkülönböztetés együtt igaz lehet; a számláló a formai számozatlanságot tartalmi ellentmondásnak veszi.

A hat előzetesen ismert helyből egy ma is élő, a számláló által kihagyott ellentmondás: HAMART 23/Ézs 24:5–6. A friss 7. sor kizárja a szövetség megszegéséért kimondott átkot, kivéve az árar+adámá együttállást; a friss 23. sor mégis felveszi Ézs 24:5–6-ot, amely a 485. sorban „megtörték az örök szövetséget”, a 486.-ban „Ezért átok emészti meg a földet”. TAHOT: Ézs 24:5–6-ban H0779/H0127 0, 24:6-ban az átok H0423; az új kivétel nem alkalmazható. A kézi tematikus próza és a kritérium viszonyát a számláló nem olvassa. Javítási réteg kézi próza/kivétel tisztázása, nem végrehajtott szerkesztői döntés.

A régi 5Móz 28:18-ellentmondás már nem áll: a mai kritérium kifejezett kivétele érvényes, a versben H0779 és H0127 egyaránt 1. A többi négy ismert jelölt (TEREMT 896, HAMART minden test, két ISTENTISZT-sablonhely) szintén NEM IGAZOLT. Ebből **n=1, pontosság=0/1=0,00; k=1, teljesség=0/1=0,00**, kis minta.

A NEM IGAZOLT javult helyek és a valódi ÁLNEGATÍV külön sorokban állnak. Nincs bizonytalansággal kitöltött vagy mesterségesen növelt nevező; a teljesség a név szerint ismert helyekre vonatkozik.

### 3. Vak második vélemény és eltérések

Luna az új `fork_turns="none"` futásban a teljes egy-egy mintát, a pontos friss TEREMT-mondatot és az ellenőrizhető helyi forrásokat kapta, főítéletek és korábbi K54-ítéletek nélkül.

| Elem | Első vak vélemény | Végleges, pontosított vak vélemény | Végső főítélet |
|---|---|---|---|
| H7121 Hós 4:4 | VALÓDI/adat; a nyomtatott eredetet is állította | VALÓDI/adat; eredet csak a digitális HTML-bemenetre korlátozva | VALÓDI/adat |
| TEREMT 896 | VALÓDI/kézi próza; a két jelentést számozott szótári szerkezetként értelmezte | ÁLPOZITÍV; a folyó szöveg is különít el két használatot | ÁLPOZITÍV |

Az első eltérő TEREMT-véleményt a főmenet a szó szerinti mondattal és a teljes Thayer-fejjel vizsgálta felül: a mondat nem tartalmaz „számozott” állítást. Főítélet felfedése nélkül kértem Lunától a formális számozás állításának konkrét bizonyítékát, továbbá a digitális és nyomtatott BDB-eredet elkülönítését. A pontosítás után ő is ezt a megkülönböztetést alkalmazta. A cél a bizonyíték tisztázása volt, nem az egyezés kikényszerítése. A kezdeti ítéletek és bizonyítéki túlállítások ezért itt megmaradnak, nem csak a végső 2/2 egyezés látható. A két ellenőrző minta nem növeli a mérés n vagy k értékét.

### 4. Szűkítési/bővítési javaslat és végső kapukép

**LAPON szűkítés:** a `nincs számozott jelentése` + `két jelentést különít el` mintapár önmagában ne legyen logikai ellentmondás. A számozatlan forrás tartalmát is meg kell vizsgálni; a G0012 „both … and especially …” esetében a mintapár kizárandó, vagy legfeljebb kézi ellenőrzést kérő jelölt. A teljes mai egyetlen találat várhatóan kiesne (1→0), ebben a mérésben valódi pozitív nem veszne el. Ezt nem építettem be. A ma is fennálló HAMART-ellentmondást ettől még nem találná meg: ahhoz a kritérium és a tematikus helyek név szerinti összevetése vagy kézi lista kell. A kis minta nem bizonyít általános nulla pontosságot az összes lehetséges új lapon.

**VERSSZAM bővítés:** a javított szócikkfej mellett a `bdb_vers_jelentes.tsv` örökölt hivatkozásainak frissességét is ellenőrizze, a B78-javítás és a TAHOT lexémahelye alapján. Ezzel az itt ismert H0423-álnegatív visszanyerhető: a rögzített két élő tanún 1/2→2/2 lenne a teljesség. Ez nem a teljes korpuszra bizonyított hatás, és a helyes H7121-célverset a mérés nem állapítja meg.

Mindkét ok 0,80 alatti teljessége, valamint a LAPON 0,00 pontossága **kis mintás**: n/k<10, a küszöb nem alkalmazható. „Elfogadott pontosság” sort nem javaslok és DT-döntést nem találok ki; a sorfájlban `elfogadva=-`.

A végső javaslatsor-fájl már **öt** 7-oszlopos méréssort tartalmaz, a két D23-ítéletfájl pedig teljes mérés. Az eredeti blokkolás története a kommentekben és ebben a jelentésben maradt. Adattáblába továbbra sem történt beírás.

**Végső bukó módú gondolati/memóriabeli kapu, SECE nélkül:** a héber 0,11 pontosság és a Károli 0,75 teljesség miatt továbbra két okon lenne HIBA. HU 0/0 teljesség jelzés. VERSSZAM n=1/k=2 és LAPON n=1/k=1 kis mintás jelzés/figyelmeztetés, nem új HIBA. A változatlan tényleges adattáblán a két eredeti hiányzó méréssor továbbra sincs beírva; a táblába vitel az orkesztrátor feladata.

A végső TSV-ket és mind az öt javasolt sort a hivatalos számláló-pontossági függvényekkel/CLI-vel újraszámoltam; a mezőszám, ítéletek, módonkénti egyediség és hányadosegyezés ellenőrzése megtörtént. A root független záró auditja PASS: az öt javasolt sor és a két D23 hivatalos CLI-újraszámolása egyezik; a hat védett helyi fájl SHA256-a és a HEAD változatlan, a követett diff továbbra is csak a két előzetes ALLITAS-napló.
