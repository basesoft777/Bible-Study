# Közös adat-beolvasztó (F241-KI23.1)

Tanúkapus cserék a kanonikus táblákban, csak bővülő naplóval, visszajátszással és visszavonással. Tanú nélküli csere nem kerülhet adatba; a kapu megkerülésére nincs kapcsoló. Egyetlen kivétel a géppel újraszámolt alaki osztály (lent).

## Parancsok

Mindegyik fogadja a `--gyoker` kapcsolót (a repó gyökere). Alapértelmezés a próba: `--ir` nélkül semmi nem íródik.

```
python eszkozok/beolvaszto/beolvaszt.py beolvaszt CSERE.tsv --lanc NEV [--naplo UT] [--alap REF] [--elutasitott UT] [--ir]
python eszkozok/beolvaszto/beolvaszt.py visszavon NAPLO AZON --indok "..." [--ir]
python eszkozok/beolvaszto/beolvaszt.py visszajatszas NAPLO [NAPLO ...]
python eszkozok/beolvaszto/beolvaszt.py utomeres NAPLO [NAPLO ...]   # saját sornaplónál az őrző tesztet követeli (lent)
python eszkozok/beolvaszto/beolvaszt.py hash FAJL.tsv [--ref REF] [--ki UT]
python eszkozok/beolvaszto/beolvaszt.py lenyomat naplok/BEOLVASZTAS/bdb_pr/naplo.tsv   # a jegyzék hat mezője: a napló, a tiltó- és az engedélylista `bajt` és `sha1` értéke
python eszkozok/beolvaszto/teszt_beolvaszto.py [TESZTNEV ...]
python eszkozok/beolvaszto/teszt_beolvaszto.py --terv MAPPA [--gyoker MAPPA]
```

Kilépési kód: 0 rendben; 1 elutasított sor (`--elutasitott` mellett is, a többi sor beíródik) vagy bukott ellenőrzés; 2 szerkezeti hiba (semmi nem íródott).

A tesztfuttató tesztneveket is fogad (ismeretlen név: 2-es kód), így a sor több folyamatban, párhuzamosan futtatható; név nélkül minden teszt fut.

A `hash` a `tabla, kulcs, mezo` oszlopos TSV-hez adja hozzá a `cella_hash` oszlopot (a záró `okkod` elé, különben a végére, a megjegyzéssorokat megtartva) a munkafa vagy a `--ref` cellájából; `--ki` nélkül csak számot ír ki. A `--ki` célja még nem létező fájl: meglévőt (táblát, naplót, a bemenetet) nem ír felül (hiba, semmi nem íródik). Ha a sor provenienciájában `cella_sha1=` áll, azt írja be, nem számol frisset, és ha a cellától eltér, a sort elavultként felsorolja (1-es kód). Meglévő `cella_hash` oszlopot nem ír felül, csak az eltérő sorokat sorolja fel, az üres értékűeket külön, `hiányzó hash` néven (1-es kód).

A hash-t a csere-lista készítésekor kell kitölteni: a parancs a mai cellát bélyegzi a sorra, és azt nem nézi, hogy a `regi` áll-e benne, ezért később egy régi listát is frissnek mutatna.

## Saját sornapló

Ami nem a tanúkapun ment át, hanem saját, visszavonható sornapló, a fejlécében mondja meg: `# BEOLVASZTÁSI NAPLÓ | … | fajta=sajat_sornaplo | orzo=eszkozok/<teszt>.py`. Az `utomeres` ilyenkor nem a tanúkapuval mér: a napló a `beolvaszt.py` `SAJAT_SORNAPLOK` zárt listáján álljon (lánc, tábla, őrző teszt, a napló útja; a napló minden sora a listabeli táblát írja), az őrző teszt létezzen, álljon az `eszkozok/adatvedelem_tesztek.py` `TESZTEK` listájában, és legyen zöld; bármelyik hiánya BUKÁS. Sorai: `versszam` (`konkordancia/Karoli_versmegfeleltetes.tsv`, őr: `eszkozok/teszt_versmegf_javitas.py`), `lsj_uritett` (`konkordancia/LSJ_teljes.tsv`), `karoli_kh` (`konkordancia/Karoli_kereszthivatkozasok.tsv`), `lxx_hid` (`adat/kulso/lxx_bridge.tsv`), az utóbbi három őre `eszkozok/teszt_sornaplok.py`, `sdbh_nev` (`adat/forditasok.tsv`, őr: `eszkozok/teszt_sdbh_nev.py`; zárt: négy SDBH-doménnév öt-öt mezője, rögzített értékkel, más lánc SDBH-kulcsot nem írhat; DT1377); a napló mindegyiknél `naplok/BEOLVASZTAS/<lánc>/naplo.tsv`. A számkiosztás a táblában a helyőrzőt végleges számra írja, a naplót nem: az idegen lánc cellájának mérése és az `sdbh_nev` őrző tesztje ezért az `adat/szamkiosztas_naplo.tsv` szerint feloldott alakot is elfogadja (csak teljes azonosítót és teljes alakú, ellentmondás nélküli párt; DT1426). A saját tanúkapus lánc helyőrzős cellája a számkiosztás után piros marad, ezért adatcellába helyőrző nem írandó. Hogy minden más eltérés bukás, az ép számkiosztási naplónál igaz: a napló és a cella együttes, alakhelyes kézi átírását (pl. nem létező végleges szám) ez a kapu nem fogja meg. Ismert, szigorú irányú korlát: az ellentmondó (újraosztott) helyőrző és a részben feloldott cella helyes adaton is piros lehet. Bővítés (új lánc): új `(lánc, tábla, őrző teszt, a napló útja)` sor a `SAJAT_SORNAPLOK`-ban, saját őrző teszt, amely a láncot és a tábláját méri, és ennek felvétele az `adatvedelem_tesztek.py` `TESZTEK` listájába. Fajta nélküli vagy ismeretlen fajtájú napló a tanúkapus (szigorú) szabállyal mérődik.

## Csere-TSV

Oszlopok: `tabla, kulcs, mezo, elofordulas, regi, uj, ok, tanuk, indok, proveniencia`; a végén elhagyható a `cella_hash` (elavulás-őr, lent) és a figyelmen kívül hagyott `okkod` oszlop, ebben a sorrendben, ezért az `--elutasitott` fájl javítás után közvetlenül beadható (ha a bemenetben volt `cella_hash`, a kimenetben is áll). A sor hash-e a `cella_hash` értéke, ennek híján a `proveniencia` `cella_sha1=<40 hexa>` tagja (a KI23.10 listái így hordozzák); ha a kettő eltér vagy az alak hibás, az hiba, a proveniencia pedig változatlanul megy a naplóba.

- `kulcs`: `oszlop=érték|oszlop=érték`, pontosan egy sorra illik. A `adat/forditasok.tsv` kulcsában kell a `szotar=BDB`, `szotar=Thayer` vagy `szotar=TBESG` (a görög rövid jelentés; a család a STEPBible-é, ezért a TAHOT és a TAGNT nem tanú rá).
- `elofordulas`: `k/n`; a `regi` a cella akkori szövegében pontosan n-szer áll (átfedőn számolva), a k-adik cserélődik.
- Üres `regi`, `regi == uj`, tab és sortörés tilos; üres `uj` (törlés) szabad. A cserék sorban, egymásra épülnek.
- Ami már élő sor bármelyik lánc naplójában (azonos tábla, kulcs, mező, `regi`, `uj`), új beadásban megáll („már be van írva”), írás nélkül (az alaki sor kivétel, lent). Azonos szöveg több előfordulása egy fájlban adható be, később csak hosszabb környezettel. Visszavonás után a csere újra beadható. Az `--elutasitott` fájlból a javítás után csak egyszer kell beadni.
- `indok` kötelező; `proveniencia`: `manual` vagy `scope=…`.

### Elavulás-őr

A hash a cella teljes szövegének SHA-1-e (UTF-8, normalizálás nélkül, 40 kisbetűs hexa; üres érték: nincs hash), és a lánc kiinduló állapotára vonatkozik: érvényes, ha a cella a napló `alap` commitjában, vagy a fájl feldolgozása előtt ilyen volt. A fájlon belüli köztes állapot hash-e nem érvényes, ezért egy cella több egymásra épülő cseréje ugyanazt a kiinduló hash-t viseli.

- Elavult a sor, ha a hash egyikre sem illik, ha a kulcs már egy sorra sem illik, vagy ha a cellát idegen lánc az alap után átírta: `elavult` okkóddal, a tanúkapu előtt, az elutasítottak közé kerül, a többi sor megy tovább. Több sorra illő kulcs és hiányzó oszlop továbbra is hiba.
- Már beírt, élő cserével azonos sor is `elavult`, ha a hash-e nem a mai szövegre szól; a mai szövegre szóló hash-sel és hash nélkül az egész fájl megáll, mint eddig. Ha a szöveg egy másik előfordulásáról van szó, a `regi` és az `uj` hosszabb környezettel adandó meg (ugyanazzal a hash-sel bemegy).
- Az alaki sor ismételhető, ezért régi hash-sel csak akkor `elavult`, ha azonos élő csere van, és a `regi` darabszáma a cellában sem az `elofordulas` n-je; különben bemegy (második, azonos alaki csere).
- Ha a hash-es sor táblasora eltűnt (a kulcs 0 sorra illik), a sor akkor is `elavult`, ha a cseréje már naplóban áll; a több sorra illő kulcs hibája megnevezi a csere-fájlt és a sort.
- Ha a kulcs olyan sorra illik, amelynek kulcsoszlopát idegen lánc az alap után átírta (pl. átcímkézett Strong-szám), az új csere hash-sel és hash nélkül is megáll: ugyanaz a kulcs a két állapotban más sort jelenthet. Új láncnévvel, a mai kulccsal adandó be. Visszavonni és mérni ilyenkor is lehet.
- Ha a hash az idegen lánc utáni mai szövegre szól, a sor nem elavult, de ez a lánc nem írhatja: hiba, új láncnévvel adandó be (nem commitolt idegen láncnál: előbb azt kell commitolni).
- Érvényes hash mellett nem illő `regi` listahiba (hiba). Hash nélküli sor úgy viselkedik, mint eddig; a CLI egy sorban kiírja, hány ilyen jött.
- A `--terv` módban a `cella_hash` elhagyható záró oszlop; ha a fájl bármely sora hordoz hash-t, minden sorban kell (a `nyitott` és `elvetve` sorokban is), a mappa feldolgozása előtti cellához mérve; az elavult ítélet hiba. Hash nélküli fájlra egy figyelmeztető sor jön.

**Kulcsoszlopot átíró csere külön fájlba való.** Ha egy fájl átír egy oszlopot (pl. Strong-szám), és egy sorának kulcsa ezt az oszlopot használja úgy, hogy az átírás előtt vagy után az átírt sorra illik, az egész fájl megáll (hiba, a sorrendtől függetlenül); a `--terv` ugyanezt a teljes mappára nézi. Ez az átíró sor saját kulcsára is áll: az átíró sort olyan oszlopokkal kell megadni, amelyeket a csere nem ír (pl. `Strong-szám` átírásánál `Szótő`), külön fájl itt nem segít. Az átírás után a többi csere a mai kulccsal, külön fájlban adandó be. **Korlát:** az átírás előtt készült, külön beadott régi listát a gép nem ismeri fel, mert a `cella_hash` a cella szövegét igazolja, a sor azonosságát nem. Kulcsoszlopot író lánc után a korábban készült listák kulcsait újra kell készíteni.

Javítható táblák: `adat/bdb_*`, `adat/thayer_*`, `adat/forditasok.tsv`, `adat/kulso/lxx_bridge.tsv`, `konkordancia/{SECE_,LSJ_,Karoli_,TAHOT,TAGNT,LXX_,Macula_,Thayer_}*.tsv`.

## Tanúk

Mező: tételek ` ;; ` jellel, egy tétel `NEV::hely::itelet::idezet`, az ítélet `igazol` / `cafol` / `nem_dont`. A nevek a `tanuk.tsv`-ben. Elfogadás: nincs `cafol`; a számító `igazol` tételek (nem szkennelt, nem a tábla családja, nem maga a javított tábla) legalább két családból jönnek, köztük legalább egy `szerkesztett`; minden számító idézet megtalálható a tanú fájljában a `hely` alatt (NFC, szóközök nélkül, legalább 2 karakter).

Tanúság csak a `tanuk.tsv` `idezet_oszlopok` mezőjében felsorolt oszlop (metaadat nem): `név+` szóoszlop, a hely sorai összefűzve is kereshetők; `=név` csak teljes cellaegyezés (Strong-számok, kereszthivatkozás; az összetett `G2532+G1473` egy tagja is); jelölő nélkül egy cellán belül. Hiányzó megadott oszlop hiba. Az `LXX_PAROK`-nál csak a görög Strong tanúság: a héber Strong és a hely a TAHOT-ból készül. A Macula `karoli` oszlopa `;`-vel tagolt lista, minden tagja hely; a görög Strongja a javítósegéden át olvasódik (`eszkozok/lxx_strong_javitas.py`, F240 L1), ezért az ismert hibás címke nem tanú, és a javított sem (a javítás az LXX_OS-re támaszkodik, az LXX-tanútól nem független). Ha a javítótábla (`adat/lxx_strong_javitas.tsv`) a KI23.3-ban megszűnik, ez az olvasás is kikerül. A mappa típusú tanúnál a `hely` puszta `.json` fájlnév a tanúmappában. Hiányzó fájl vagy mappa: elutasítás.

**Közös héber szöveg (D62 6.).** A TAHOT és a Macula ugyanazt a héber szöveget tagolja, ezért a héber szavakra egy tanú. A `tanuk.tsv` `kozos_csalad` mezője (`heber_szoveg:Ragozott alak,Szótő`, ill. `heber_szoveg:szo,lemma`) mondja meg, mely oszlop a közös szöveg: ha az idézet ott (is) megtalálható, a tétel a közös családé. Két tétel akkor független, ha a jegyzékbeli és a közös családjuk is más. TAHOT héber szó + Macula héber szó: `egytanus`; TAHOT héber szó + Macula `gorog_strong`: kettő; ugyanannak a tanúnak két oszlopa: egy.

Okkódok: `tanu_nelkul`, `egytanus`, `nincs_szerkesztett`, `ellentmondo`, `tanu_ismeretlen`, `idezet_nincs_meg`, `alak_hibas`; az elavulás-őré `elavult`; a mért tanúé lent.

## A régi alak próbája (`regi_proba`)

Új tartalmi cserénél kötelező záró oszlop (a `cella_hash` előtt): megnézte-e valaki, hogy a **régi** alak nem valódi-e. A tanúk csak az új alakot igazolják; a KI23.2-ben ezért 14 cserét vissza kellett vonni. Alakja: `<eredmény>::<hely; hely>::<keresés>`, pl. `hibas::Jób 31:30; Jób 31:28::gepi`; kézi ítéletnél a végén `::kezi: <ki> | <ÉÉÉÉ-HH-NN> | <miért>`.

- Eredmény: `hibas`, `valos_hely` vagy `nem_eldontheto`. Beírni a `hibas` sort lehet, a `nem_eldontheto` sort csak megnevezett kézi ítélettel.
- Helyek: a megnézett bibliai helyek, `;`-vel. Minden olyan hely ide való, ahol a régi alak valódi megfelelő lehet; a csere saját TAHOT- és Macula-tanúhelyét a gép maga hozzáveszi. Ha héber szó változik, minden megadott helynek létező igehelynek kell lennie; más forráshely csak nem héber változásnál állhat itt.
- Keresés: `gepi`, vagy ahol géppel nem kereshető, `nem_keresheto: <miért>`. Ha héber szó változik, a `nem_keresheto` csak érvényes kézi ítélettel fogadható el.
- Kézi ítélet: a név betűt tartalmaz, a dátum valós, 2026-01-01 utáni és nem jövőbeli nap, az indok legalább három különböző szó. A gép az alakot nézi, az ítélet helyességét nem.

A kapu nem a `regi` mező szövegét keresi, hanem a cellából ténylegesen eltűnő héber szavakat: a régi és az új cellát szóhatárig kiterjesztve összeveti, tehát a részszó, a változatlan szomszéd szó és a latin környezet nem számít. Eltűntnek számít az a szó is, amely csak más helyre írva marad meg. Két körben keres (szótő, morféma vagy egész szó, pontozással):

1. Görög szócikknél (a kulcsban `G…`) minden eltűnő szót a görög szó **összes** Macula-párjában, a lista helyeitől függetlenül. A Strong nélküli Macula-sor görög szavát az `LXX_OS` azonosítja. Találat: `regi_alak_valos`, a régi alak valódi megfelelő; kézi ítélettel sem írható át. Ha az LXX_OS a versben a szót Strong-szám nélkül hozza, vagy az alak az LXX_OS-ben sehol nincs meg, a Strong lemmáival közös tövű (rokon) görög alak is pár, de nem biztos (pl. Ruth 1:20 πικράν ~ G4088, Dán 3:28 λατρεύσωσι ~ G2999). Rokon a rövid -ος/-ον lemma ragozott alakja is (λόγῳ ~ λόγος); a többi rövid tőnél (pl. más ragozási osztály, augmentum, tőváltás) a rokonság nem látszik. A rokon pár csak kézi ítéletet kér: magától nem igazol és nem cáfol. Ha a görög alak több Strong-számé lehet vagy csak rokon, a találat csak `regi_proba_nem_eldontheto` (pl. Hós 14:6 κρίνον „liliom”, amely a G2919 alakja is lehetne).
2. A megadott és a saját tanúhelyek teljes versében. Ha a régi alak ott a vers bármely szavában áll: `regi_proba_nem_eldontheto`; beírni `nem_eldontheto` eredménnyel és kézi ítélettel lehet. A több szavas, csupa héber `regi`-t egyben is keresi (mássalhangzóval, sorrendben); puszta átrendezésnél és beszúrásnál csak ez a szósor-keresés fut.

További okkódok: `regi_proba_hianyzik`, `regi_proba_alak`, `regi_proba_nem_hibas`.

- Nem kell az alaki sorhoz (vegyes listában `-`): azt a kapu a cella szövegéből maga számolja újra, a címke nem számít. Nem kell a `regi_listak.tsv`-ben név szerint, hash-sel felsorolt régi listák `csere` soraihoz sem; ez a felsorolás zárt: a három lista neve és hash-e a kódban is áll (`ZART_REGI_LISTAK`), és más sor hiba. A naplót, a visszajátszást és az utómérést a mező nem érinti; az új sor próbája a napló `indok` mezőjének végére kerül.
- **Korlát:** amit a Macula nem párosít, azt a gép csak akkor látja, ha a lista a helyet megadja. A KI23.2 14 visszavont sorából kettőt fog meg magától: sece-00023 (G1588, Jób 37:11) és sece-00026 (G2048, Ez 36:2). A többi tizenkettő géppel nem fogható meg:
  - a régi alak valódi vagy valószínű, de a Macula a héber szót nem párosítja a görög szóval: sece-00022 (G1410, Jer 5:4), sece-00024 (G1658, Jer 29:2), sece-00045 (G4128, Zsolt 10:4), sece-00050 (G4383, Jer 9:25, 25:23, 49:32); a sece-00046-nál (G4133, 5Móz 32:39) párosítja, de más szótővel (עִמָּד);
  - a régi alak hibás, az új nem igazolt: sece-00060 (G0093), sece-00080 (G2309), sece-00091 (G3474);
  - csak az indok volt téves, a csere változatlanul újra bement: sece-00038 (G3310), sece-00066 (G0877), sece-00073 (G1587), sece-00105 (G4745).
- A KI23.2 száz élő sorából az 1. körben egy sem akad fenn. A 2. körben a saját tanúhelyükön (a lista helyeitől függetlenül) öt nem eldönthető, új beadásnál kézi ítélet kell hozzájuk: sece-00008, sece-00009, sece-00043, sece-00064, sece-00082.

## Mért tanú (D62)

A szerkesztő döntése (2026-12-22: „elég”; „ha 98% elér ez "smoke-visszakövetés" szerintem elfogadhatjuk atnúnak”): egy gépi visszakövető módszer tanú, ha a mért találati aránya eléri a sora küszöbét (alapból 98%, l. „Típusonkénti korlát”). A módszerek jegyzéke a `mert_tanuk.tsv`; egy sor egy módszer egy hibafajtára. Tanútétel: `NÉV@98.7::hely::igazol::idézet`, ahol az arány a hibafajtán mért arány, egy tizedesre lefelé kerekítve (`fajta_helyes / fajta_osszes`), az idézet pedig a módszer soronkénti eredménytáblájában (`ut`) áll a `hely` alatt.

A gép soronként ellenőrzi, és az első hibánál elutasít:

| okkód | mikor |
|---|---|
| `mert_hatokor` | a csere táblája, mezője vagy `ok` mezője nem a jegyzéksor `tabla`, `mezo`, `hibafajta` értéke; magában elég tanúnál az is, ha a `hely` nem a javított sor kulcsa |
| `mert_nincs_meres` | hiányzik az eredménytábla, a szkript, a mérési napló vagy bármelyik számpár, a mérési naplóban a számpár nem áll szó szerint (`651/662`, szóköz nélkül), vagy 98 alatti küszöbnél nincs pontosan egy rontássor |
| `mert_vak` | a vak minta 50 helynél kisebb, vagy a sor küszöbe alatti, vagy 98 alatti küszöbnél 1-nél több rontás van benne |
| `mert_arany_alacsony` | a teljes anyagon **vagy** a hibafajtán mért arány a sor küszöbe alatti (`kuszob` = `-` sornál nem vizsgált) |
| `mert_arany` | a tételben álló arány hiányzik vagy eltér |
| `mert_jel` | a jegyzék `jel` szava (pl. `kikovetkeztetett`) hiányzik az `indok`-ból |

A mért tanú gépi, nem szerkesztett, és alapból a két tanú egyike. **Magában csak ott elég**, ahol a jegyzéksor `magaban` mezője `igen`, és a `magaban_eleg` a szerkesztő döntésére hivatkozik (`<döntés> | <dátum> | „<szó szerint>”`; enélkül a jegyzék be sem töltődik); ilyen sor a BDB tábláján lehet, és az LSJ-n (`konkordancia/LSJ_teljes.tsv`, `Teljes_szocikk`) a `PERSEUS_XML` nevű (`perseus` családú), 98%-os küszöbű sor, amely csak az `adat/lsj_forras_javitas.tsv` 292 pótolt (`perseus_csere`, `perseus_szulo`) szócikkén számít, bár a tábla saját családja (a szerkesztő, 2026-12-23; a lista darabszáma és a (`strong`, `tipus`, `modszer`) hármasok lenyomata a kódban kötött; a mérést a KI23.3 írja be). Ha egy módszer (a lista `modszer` oszlopa) minden sorát vak ítélő megítélte (`naplok/BEOLVASZTAS/tobbi/lsj_vak_itelet.tsv`, lenyomata kötött), ott az 50 alatti minta és a 98% alatti arány sem akadály, de csak a „jó” ítéletű sor megy be (G1390, G1650 nem); hiányos ítéletnél a rendes feltételek élnek (a szerkesztő, 2026-12-23: „Igen, elég”). A 292 kulcson a hiányzó ítéletfájl hiba (amíg nincs a fában, ott a `PERSEUS_XML` nem ad ítéletet). A két nem „jó” szócikk (`LSJ_NEM_JO`: G1390, G1650) LSJ-cellája semmilyen úton nem írható: sem mért, sem két másik tanúval, sem alaki szabállyal. A BDB sorai: a BDB idézett verse (`BDB_VERS_*`, a BDB eldöntetlen helyein, küszöb nélkül) és a Sefaria BDB-szövege (`SEFARIA_BDB_*`, 98%). A Thayer kiesett igehelyeire nincs mért tanú: azok nyitva maradnak. Bármely tanú `cafol` ítélete a magában elég sort is kizárja.

**Típusonkénti korlát** (DT1458): a `adat/bdb_szakaszok.tsv` `szoveg` és az azonos mérésű `_HU` pár **új** jegyzéksorának `kuszob` mezője a 98 vagy a hibafajtájához tartozó érték lehet (`beolvaszt.py`, `MERT_FAJTA_KUSZOB`; lazítani csak ott lehet): `rovidites_jel`, `kotojel`, `kodtoredek` 90; `szorend`, `betucsere`, `kieses`, `egyeb` 95; `igehely` 98. A küszöb a teljes anyagra, a hibafajtára és a vak mintára egyaránt áll; a minta legkisebb mérete (`MERT_VAK_MIN`) nem változik. A 98 alatti sor vak mintájában legfeljebb 1 rontás lehet (olyan hely, ahol a csere ma jó szöveget rontana el); a mérési naplóban pontosan egy sor mondja meg, tabbal elválasztva: `rontas:<tab>NÉV<tab><vak_helyes>/<vak_osszes><tab><darab>` (a `_HU` pár az angol sorét használja). A bevezetett sorok, az LSJ sora és az alaki minták 98%-a nem változik.

- Két küszöb alatti módszer nem adódik össze. Az együttes egyezésük külön jegyzéksor, saját névvel és az egyező helyeken együtt mért számpárral.
- A `BDB_VERS_*` a héber szöveg családjába tartozik (a TAHOT-tal és a Maculával együtt egy tanú), a `SEFARIA_BDB_*` a `SEFARIA_BDB`-ével azonosba.
- A szórendnél két külön mérce áll: a 98% a D62-ből való, a vak minta 0 hibája a KI22.14 és a KI23.5 tervsorából (`adat/terv_taskok.tsv`). A gép csak a sor küszöbét nézi (98%-nál a 49/50-et átengedné); a 0 hibát a mérést beíró lánc és az ellenőre igazolja.
- Az öt jegyzéksor mérés nélkül áll (`-`), ezért ma mind `mert_nincs_meres`-sel elutasít. A mérést a módszert használó lánc írja be, a repóban naplózott számokkal.
- Az eredménytáblába csak az a hely kerülhet, amelyre a módszer szól (a `BDB_VERS_*`-nál az eldöntetlen helyek): azt, hogy egy hely eldöntetlen, a gép nem látja.
- Bevezetett sor mérése nem módosítható, mert a rá hivatkozó naplósorok utómérése bukna: új mérés új névvel jön.

**Magyar mért tanú (`NÉV_HU`): csak angol párral** (a gazda, 2026-12-24). Elfogadás feltétele, hogy ugyanennek a láncnak (a futásnak vagy a naplójának) legyen elfogadott, élő angol cseréje a `adat/bdb_szakaszok.tsv`-ben: ugyanaz a Strong, szakasz (`teljes` magyar cellánál a pár szakasza) és hely, ugyanaz a héber szó-, szám- és könyvnév-változás; egy angol sor egy magyar cellában egyszer pár. A magyar sor `indok`-ában: `par=<angol kulcs>#<k/n>#<sha1(regi TAB uj) első 12 jele>`; a kapu a jelet nem hiszi el, a feltételeket maga méri. Az angol sor álljon előbb. Okkód: `mert_par`. Ahol a csere se héber szót, se számot, se könyvnevet nem változtat, a pár csak betűre azonos latin (vagy görög) betűs szócsere lehet (`par_betu`; a szerkesztő, 2026-12-30: „Mehet mindhárom”): a két nyelvben azonos a régi és az új szó, a szó darabszáma (`teljes` cellánál a Strong összes angol szakaszában) és az, hogy hányadik cserélődik. Ha a csere csak írásjelet vagy szóközt érint, ugyanez a mérce a szóköztől szóközig tartó, betűre azonos részre áll (`par_irasjel`; a szerkesztő, 2026-12-30: „igen”); a lefordított szó melletti írásjel és a maqqéf változása nem ilyen. A visszajátszás és az utómérés a végső állapotot méri: visszavont vagy elbukó angol pár a magyar sort is hibának jelzi (előbb a magyart kell visszavonni, vagy az angolt újra beadni). A `BDB_VERS_IGEHELY_HU` ezen felül csak a zárt, egyenként átnézett lista (`egyenkent_atnezett.tsv`, F241-D86, F241-D96) „igazolt” során tanú, a mérésétől függetlenül; okkód: `mert_zart`.

## Alaki osztály: csere tanú nélkül

A szerkesztő döntése (2026-12-22: „mehet igy”): a géppel újraszámolható, tisztán alaki javítás tanú nélkül bemehet; tartalmi cseréhez továbbra is két tanú kell. A `tanuk` mező ilyenkor `ALAKI::<szabály>`, más tétel nem állhat mellette. A szabályok zárt listája az `alaki_szabalyok.py`, szabályonkénti hatókörrel (`HATOKOR`):

- `adat/forditasok.tsv`, `szotar=Thayer`, `forditas_hu`: `nevalak`, `idezojel` (egy csere a teljes külső idézőjelpár), `zarojel_szokoz`, `et_torles` (az `[ET]` jel és az előtte álló egy szóköz törlése; D62 7.). Az `et_torles` cseréjének `regi` mezője pontosan ` [ET]`, az `uj` üres.
- `adat/bdb_szakaszok.tsv`, `szoveg`: `geres_hely` (a héber futam első szava elé került ׳ a szó végére; D62 7.). A futam belsejében tilos: a „ד ׳בנה” sorban a jel a ד rövidítéséé. A csere pontosan egy szó (`׳בנה` → `בנה׳`). Az `adat/bdb_szakaszok.tsv` 9251 helyén, 5675 szakaszában lép; az `adat/bdb_forras_javitas.tsv` `heber_sorrend` / `jelolt_marad` soraiból 8947-ben, és ebből 8945-ben a javaslattal egyezik, a két H4984-sor kihagyásjele tér el (`scope=bdb_szakaszok.szoveg | forras=teszt_beolvaszto.py, a rögzített minta előtti teljes futás | ts=2026-12-22`; a teszt azóta a `teszt_minta_bdb.tsv` rögzített mintáján fut).

- `adat/bdb_szakaszok.tsv` `szoveg` és `adat/forditasok.tsv` `forditas_hu` (`szotar=BDB`), F241-KI23.9: `maqqef_rafe` (a kötőjel helyére került rafe, az F105 `maqqef_javit` szerint) és `seol_atiras` („Sh®°ôl” → angolul „Sheʾôl”, magyarul „Seól”). Ezek cseréje változatlan környezetet is hordozhat, de csak teljes szerkesztést tartalmazhat. A BDB-ág naplójában 1909 angol és 2207 magyar, ill. 34 és 23 cserét adnak ki bájtra (`scope=bdb_pr/naplo.tsv | forras=alaki_szabalyok.szabaly_szerint a cella akkori szövegén | ts=2026-12-23`).

- `adat/forditasok.tsv` `forditas_hu` (`szotar=BDB`), F241-KU28.9: `angol_maradek` (az angolul maradt nyelvtani és szerkesztői szó zárt, helyhez kötött mintatáblából). A 2. adag beírása után 157 hely (`scope=forditasok.tsv, szotar=BDB, minden sorfajta | forras=adat/forditasok.tsv @a3685e0f4 | ts=2026-12-30`). Az újabb ilyen szót a `15_tiltott` kapu fogja meg.
- `adat/bdb_szakaszok.tsv` `szoveg` és `adat/forditasok.tsv` `forditas_hu` (`szotar=BDB`), F241-KU28.9: `zart_hely` (hét név szerint jóváhagyott hely, három torz tört és négy könyvcím-rövidítés; DT-F241dpz). Nem általános szabály: a csere alapja a szerkesztő ítélete, helyenként; új hely csak új döntéssel és új szabálynévvel jöhet.
- `adat/forditasok.tsv` `forditas_hu` (`szotar=BDB`), F241-KU28.9: `zart_hely_hu` (öt név szerint jóváhagyott hely hét cseréje, csak a magyar cellában; DT-F241dqa). Nem általános szabály: a csere alapja a szerkesztő ítélete, helyenként; új hely csak új döntéssel és új szabálynévvel jöhet.

**Rövidítőjel (`rovidites_jel`, F241-KI23.18; a kapitány döntése: KI23_7 4. pont).** Hatóköre a két BDB-nyelvi cella (mint a `maqqef_rafe`). A KI23.7 `jelek.py` szabályának másolata: a szó elején álló ׳ a rövidített szó végére, a G0–G3 csoportban, csak címszó- vagy Jahve-tanúval („י׳”, DT445).

- **Címszó-tanú** csak a Strong-szótár lemmája vagy a szócikk fő címsorának (`utvonal` = fej, `jelolo` = fej) első héber szava; a `bekezdes` és `alcimszo` jelölőjű sor nem tanú.
- **Soha nem megy be:** X1 (a lap és az olvasó ütköző helye), X2 (egyik szabály sem mozdította), X11 (két egymás utáni elcsúszott jel), X13 (a jel a szó belsejébe kerülne), és a betű utáni geres mellé kettőzés; X1, X2, X11, X13 akkor sem, ha a hely csak a lánc előtti (alap-) szövegen esik ide. A `jelek.py` `I1`, `J1`, X-írásjel sorai nem ide tartoznak.
- **G1–G3 és JAHVE** (a Jahve-tanús G1–G3 hely saját csoport): csoportonként és táblánként (angol, magyar) legalább 50 soros, 98%-os vak minta az `alaki_mintak.tsv`-ben; a `meres_naplo` egyik sora pontosan `minta:<tab>rovidites_jel<tab><nyelv><tab><csoport><tab><helyes>/<osszes>` (nyelv: `angol` / `magyar`); más alakú sor nem minta, és a futás megáll. Bármely hibás vagy bukó mintasor az egész futást megállítja.
- **G0** (a Jahve-tanús is): csak a saját soronkénti vak ítélet, `alaki_iteletek.tsv`: pontosan egy egyező sor (`tabla`, `kulcs`, `mezo`, `elofordulas`, `regi`, `uj`) `igazolt` ítélettel, és a `naplo` a `naplok/` alatti, git által követett fájl (kaputábla nem lehet), amely tartalmazza a sort. A csoportminta a G0-hoz nem elég.

Ma mindkét tábla üres, ezért a szabály semmit nem enged be.

**Belső fejek (`belso_fejek`) és visszavonás.** A `szoveg`-írást követő pozíció a cserén kívüli (vagy annak változatlan részén álló) jelnél eltolva; ha a csere a jelet érinti, és a jel többször áll, a kiírás megáll. A visszavonás a csere előtti pozíciót állítja vissza, és a visszaállító sor nélküli naplót az utómérés elutasítja. A visszavonás és a tartalmi csere megáll, és a függő sorokat megnevezi, ha utána bármely lánc élő `rovidites_jel` sorának teljes tanúja (a versengő címszóval együtt) üres lenne.

**Második kör (`rovidites_jel`).** Ha a cella mezőjében másik lánc élő `rovidites_jel` sora áll, új lánc oda nem írhat rövidítőjelet (megállás, a korábbi sor azonosítójával). Ha a lánc egy tartalmi cseréje a mezőben gerest töröl vagy tesz be, a mezőbe a lánc nem ír rövidítőjelet.

A beolvasztó a cella akkori szövegéből maga számolja újra a szabályt, és csak a helyre és bájtra azonos cserét engedi be; a visszajátszás és az utómérés ugyanezt minden alaki naplósoron megismétli. Okkódok: `alaki_ismeretlen`, `alaki_hatokor`, `alaki_nem_szabaly`.

Nem alaki, bár a lapgen egykori normalizálója szabályból végezte, ezért két tanút kér:

- **Sophocles és Homer névalakja, és a „… to <név>”** (53 hely): az adatban a modern E. A. Sophocles és modern műcím is áll így (G4521 sz6, G3756 sz2, G2443 sz10 és sz15; G2316 sz3, G2588 sz6; G2309 sz8, G1967 sz2). A lapgen normalizálója ezeket ókori szerzőre írta át: hiba volt.
- **Héber betűt tartalmazó idézőjelpár** (2 hely, G1007 sz2, G1048 sz2): a `'` az ayin átírásjele.
- **Az árva „>” törlése**: a hiány nyoma lehet. **A héber futam megfordítása**: a szórend tartalmi.

A meglévő szabály nem módosítható, ha már napló hivatkozik rá, mert az utómérése bukna; új viselkedés új szabálynévvel kerül be. Azonos alaki csere később is beadható (a már átírt helyre a szabály nem ad szerkesztést). Tartalmi sor nem vonható vissza, amíg a cellában utána írt alaki sor él.

## Név szerinti engedély: a Thayer kiesett szövege (DT1340)

A név szerinti engedély (`ENGEDELY_LISTAK`; DT1291) egy listája a `nev_engedely/thayer_potlas.tsv`: a szakasztáblából és a fordításából kiesett szöveg pótlása. Az egyetlen tanú a szócikk nyers szövege, `THAYER_LEXIKON::<Strong>::igazol::<idézet>` (`konkordancia/lexikonok_nyers/Thayer.lexicon`, `atemelt_thayer.lexikon_szoveg`); máshol nem számít, és a Thayer-szakaszon (`szoveg`) és a `modell` mezőn más tanú nem áll. A gép soronként méri:

- a csere csak pótol: a `regi` minden jele sorrendben megmarad az `uj`-ban;
- angol sor (`thayer_szakaszok.tsv`): az `uj` betűre a lexikon szövege, szóközök nélkül mérve;
- magyar sor (`forditas_hu`): az `indok` `angol_par=„…”` szövege a mai angol szakaszban pontosan egyszer áll (az angol sor álljon előbb), és a pótolt szám, görög vagy héber szó az idézetben is megvan; a fordítás helyességét a gép nem méri;
- `modell`: csak `; <modell> (kiegészítés)` bővítés.

## Átemelt osztály: a BDB-ág élő javításai (F241-KI23.9)

A szerkesztő döntése (D76, 2026-12-23: „igen”, erre: „a már élő BDB-javítások maradjanak, ha a csoportjuk mintája legalább 98%-ban jó”; módosítja a D79: a „[…]” jelek visszakerülnek, két kivétellel). Az `atemelt.py` engedélyei egyetlen naplóra szólnak: a `bdb_pr` láncéra (`naplok/BEOLVASZTAS/bdb_pr/naplo.tsv`), annak rögzített elejére. A rögzítés az `atemelt_naplok.tsv` `bdb_pr` sora: `bajt` és `sha1` (a `lenyomat` parancs adja, LF sorvéggel). Kitöltetlen vagy eltérő hash-nél minden alábbi engedély elvész, és a sorok buknak. A rögzített rész után a napló bővülhet (visszavonás, két tanús csere), átemelt sorral nem.

**Tanúkapu.** `tanuk` = `ATEMELT::<osztály>`, utána elhagyhatóan ` ;; ` jellel a sor saját tanúi. Az osztálynak az `ok` mezőből kell következnie (több tagnál a legszigorúbb: `atemelt.ok_osztaly`):

| osztály | `ok` tagja | elfogadás |
|---|---|---|
| `szorend`, `kotojel`, `mem_pe`, `atiras`, `egyeb` | `heber_sorrend`, `maqqef`, `pe_mem`, `atiras`, a többi | magában, ha a csere csak megtartott változást hordoz |
| `massalhangzos` | bármelyik | a `SEFARIA_BDB` idézete is kell, az új alakkal mássalhangzósan |
| `kiesesjel` (D79) | `hivatkozas` | magában, ha a csere csak „[…]” jelet ír be: a számok és a szavak sorozata változatlan, és csak a jel melletti szóköz vagy vessző maradhat el; jelet kivevő sor nem ilyen |
| `igehely`, `hivatkozas`, `B78`, `res_dalet` | ugyanaz (`hivatkozas_kezi` is) | csak a sor saját igazolásával |

A gép a csere tartalmát is nézi. **Megtartott változás**, bármelyik megtartott osztály sorában, együtt is: a héber szavak sorrendje, a szóhatár (szóköz, maqqéf, a maqqéf helyére írt álef), a mém helyére írt pé, és a torz átírás a zárt tábla (`ATIRASOK`) szerinti alakkal, a tábla nyelvén. Minden más saját igazolást kér: szám, a számhoz tapadó versrész-betű, két szám közti kötőjel, könyvnév, más nem héber szó, „[…]”, rés–dálet, új vagy eltűnő héber szó (`egyeb` osztálynál is). Az írásjel- és pontozásváltozás nem bukik, de az `utomeres` az ilyen sorokat darabszámmal és név szerint kiírja. Külön hiba (`atemelt_szel`), ha a csere a szélén a szomszéd számmal vagy szóval olvad össze, vagy a szomszéd szám versrész-betűjét, tartomány-kötőjelét változtatja (`5:6-8` ↔ `5:6, 8`): az ilyet a teljes számmal együtt kell írni, saját igazolással.

**Saját igazolás:** számító tanú (nem szkennelt, nem mért, nem a BDB családja), megtalált idézettel, amelyben vagy amelynek igehelyében minden új elem ott áll (a könyvnevek angol, Sefaria- és Károli-alakja egyenértékű); „[…]”-hez az idézetben a kiesett idegen írású szó és a cella egy szava; új elem nélkül a teljes új alak. Ha egy fajtából (szám, versrész, könyvnév, szó, héber szó) több elem tűnik el, mint ahány új, vagy a megmaradók sorrendje változik, a cserét idézet nem igazolja. Okkódok: `atemelt_nincs_rogzitve`, `atemelt_uj_csere`, `atemelt_hatokor`, `atemelt_osztaly`, `atemelt_igazolas`; `cafol` tétel: `ellentmondo`.

**Séma.** A napló fejlécének `uj_oszlop=adat/bdb_szakaszok.tsv:eredet | fejsor=adat/bdb_szakaszok.tsv` kérésére az összevetés kihagyja az `eredet` oszlopot és a tábla eleji `#` sorokat (a számuk nem változhat). Más oszlop vagy tábla kérése hiba; az `utomeres` a kihagyottat kiírja. Az `eredet` ezért nem naplózott, de a beolvasztó írja: minden új csere `ok` osztályait felveszi a szakasz `eredet` mezőjébe (`nyers` → `javitott:<osztály>`); a korábbi hiányt az `eredet NAPLO [--ir]` parancs pótolja. Visszavonáskor az `eredet` nem változik (korlát).

**Naplón kívüli jeloszlop.** A `adat/bdb_szakaszok.tsv` `folytatas` oszlopát (F241-KI23.21) az összevetés engedélykérés nélkül, név szerint hagyja ki (`atemelt.JELOSZLOP`). Csak a tábla utolsó oszlopa lehet, értéke üres, `zarojel` vagy `utalas`; más érték, más hely és minden ismeretlen új oszlop hiba. Cserével nem írható. A jel változását napló nem hordozza; a tartalmát a K1 kapu méri (`eszkozok/bdb_folytatas.py`), amely az `utomeres` kötelező része.

**Pótló sorok** (`fajta` = `szarmaztatott`, `pozicio` = 0, `vonatkozik` üres, `regi` a teljes mai cella, üres is lehet, `indok` kötelező):

- `ok` = `metaadat`: csak a `bdb_szakaszok.tsv` `belso_fejek` (csak a pozíciók változhatnak, és mindegyik a jelére mutasson a javított szövegben) és a `forditasok.tsv` BDB-sorainak `megjegyzes` mezője (csak bővülhet, „<régi>; <új>”).
- A `belso_fejek` pozícióit az `utomeres` a végső szövegen is méri, a lánc minden írt szakaszán, és a kiírás is megáll, ha egy írt szakasz mezője a végső szövegben nem a jelére mutat (F241-KI23.18). A `visszavon` és **bármely** lánc új cseréje a pozíciót maga követi: a kiváltó sor után `ok` = `belso_fejek` származtatott sort ír, amelyet a visszajátszás újraszámol. Ez a javítás egyetlen útja; kézzel írt érték bukik.
- `ok` = `forras_hash_potlas`: a BDB-szakasz fordításának `forras_hash`-e, ha a kiinduló érték nem a szakaszé volt; az `uj` a szakasz akkori SHA-1-e, és a szakaszt a láncnak előtte írnia kellett.

A minőségőr M5 próbája (`eszkozok/minoseg/minoseg.py`) a rögzített napló érvényes átemelt cseréinek helyén álló szópárt a Macula igazolása nélkül is elfogadja, és a számukat kiírja.

### A Thayer-lánc átemelt sorai (F241-KI23.4)

A szerkesztő döntései (2026-12-23) és a mérés: `naplok/BEOLVASZTAS/thayer/JELENTES.md` 6. A `thayer` láncnak saját profilja van (`atemelt.PROFILOK`): napló, tiltólista, írható mezők (`forditasok.tsv` `forditas_hu`, `szotar=Thayer`; `thayer_szakaszok.tsv` `szoveg`) és saját jegyzéksor a `bdb_pr` sora alatt. Engedélylistája (`engedely…` = „-”) és új oszlopa nincs, pótló sora csak a lenti 14 `forras_hash`-hez. Osztályai, a tartalmi szabályok és a zárt listák: `atemelt_thayer.py`; ami a szabályon túl változtat, bukik, saját igazolás sem menti. A sor minden felsorolt tanújának idézete meg kell, hogy legyen (`idezet_nincs_meg`). A cella szövegében is mért szabály: `atemelt_szel`.

- `zarojel`: az `uj` a `regi`-ből pontosan egy helyen, egyetlen zárójel törlésével, beírásával vagy cseréjével áll elő (szóköz nélkül mérve).
- `szorend`, és az `egyeb` héber szórend- és „… szóra” sorai: csak a vak ítélettel elfogadott, nyitottan nem maradt sorok (`VAK_ELFOGADOTT`, a sorhoz kötött lenyomat). Forrása a `naplok/BEOLVASZTAS/thayer/vak/` ítélettáblája, nem a csereterv; a `test_zc11` újraszámolja. Az `egyeb` minden más sora az `EGYEB_ZART` listán áll (a szám melletti szóköz is).
- **Pótló sor** (`ok` = `forras_hash_potlas`): csak az `atemelt_thayer.FORRAS_HASH_POTLAS` zárt listájának 14 fordítása (Strong, szakasz, régi és új hash). A 15 beszúrásból 14 elé szóköz került, a fordítás a szóköz nélküli szövegre készült. Feltétel: az új hash a szakasz mai SHA-1-e; a régi hash géppel előáll a kiinduló szakaszból és a szóköz nélküli beszúrásból; a szakasz magyar szóköz-cseréi (`beszuras_szokoz`, hat szakaszban kilenc) már élnek. **Beadási út:** csere-fájlban nem adható meg, a lánc első felvétele (`lenyomat --csere`, `beolvaszt`) a napló végére maga írja, és a lenyomat rájuk is szól. **Visszavonás:** ha a pótláskor élő bármelyik szakaszcsere visszavonódik, a régi hash áll vissza, vagyis a fordítás elavultnak látszik. Más elavult hash így nem frissíthető.
- `kiesesjel`: a sor tanúja a címszó Thayer-szócikke, vagy olyan vers (`MACULA_GOROG`), amely a cellában áll, vagy tartalmazza a címszó Strong-számát. A szabály a címszót tartalmazó, de a hiány helyéhez nem tartozó verset nem zárja ki. `ures_zarojel` okkal a teljesen üres „()” is „([…])” lehet, de csak a Jóel 2:28–32 hivatkozása után, és csak ha a nyers `Thayer.lexicon` ugyanazon a helyén is üres a zárójel: ezt a kapu a nyers forrásból maga nézi meg (kapitányi döntés, 2026-12-25). A zárójel nem törölhető; más könyv és más lánc nem írhat így.

Az első beírás menete (a lánc naplója előtte nem létezhet):

1. `python eszkozok/beolvaszto/beolvaszt.py lenyomat naplok/BEOLVASZTAS/thayer/naplo.tsv --csere <csereterv> --alap <commit>`: minden kapu lefut, semmi nem íródik; a kimenet a leendő napló lenyomata. A származtatott sorok `ts` mezője az alap commit ideje, nem a futásé, ezért a lenyomat ismételhető.
2. A jegyzékbe egy új sor kerül a négy számmal: `thayer`, a napló útja, `bajt`, `sha1`, a döntés szövege (`atemelt.THAYER_PROFIL.dontes`), a tiltólista útja, `tilto_bajt`, `tilto_sha1`, és három „-”. A `teszt_beolvaszto.py` `test_za1` a valódi jegyzék sorait felsorolja: ugyanabban a commitban bővítendő.
3. `beolvaszt <csereterv> --lanc thayer --alap <ugyanaz a commit> --ir`. Ha a napló egyetlen bájtban eltér a rögzítettől (más sor, sorrend, indok, alap), semmi nem íródik. Utána új átemelt sor egyik láncról sem jöhet (`atemelt_uj_csere`), visszavonás és tanús csere igen.
4. `utomeres naplok/BEOLVASZTAS/thayer/naplo.tsv`.

A tiltólista (`naplok/BEOLVASZTAS/thayer/elutasitott_cserek.tsv`) az első beíráskor is számít, utána minden láncra szól. Amíg a `thayer` napló nincs meg, más láncot még nem állít meg. Az `uj` = „*” sor azt köti ki, hogy a `regi` a helyén, változatlan szélekkel megmarad: betűre azonosan, mindkét oldalon a szomszéd szó (és a köztük levő számok) változatlan, vagy a két szomszéd szó csak egymás közt cserélt helyet; szó híján a szöveg széléig. Bukik az átírás, a régi alak mellé írt új alak (zárójeles átírás is) és a tapadó szám, betű vagy könyvrövidítés; az írásjel, a zárójel, a „[…]” és a cella más helye változhat. **Korlát:** a szomszéd szón túl beírt új alakot a sor nem látja; a szomszédban törölt szó (pl. `[ET]`) bukást ad. A tíz hely mind ilyen, mert a rossz csere más rövidítéssel vagy más szórenddel is rossz. Ha egy ilyen hely később új bizonyítékkal javul, előbb a lista sora és a lenyomata változik.

**Tiltólista-kapu (`bdb_pr`; a szabályai a `thayer` listájára is állnak).** Az elvetett cserék névsora a `naplok/BEOLVASZTAS/bdb_pr/elutasitott_cserek.tsv` (`tabla, kulcs, mezo, regi, uj, ok, forras`). Ha a gyökérben áll `bdb_pr` napló, a lista kötelező: hiányzó, üres vagy a jegyzék `tilto_bajt`, `tilto_sha1` mezőjétől (a teljes fájl, LF sorvéggel) eltérő lista BUKÁS. Ha a lista bármely sora élő (vissza nem vont) csere, az `utomeres` bukik, és a sort név szerint, elöl kiírja; a szakasz- vagy fordítástáblát író új csere be sem írható. Minden láncra szól, osztálytól és tanútól függetlenül.

- Az egyezést a cella nyers (a `bdb_pr` napló alapján álló) és végső szövegének nettó eltérése adja, a nyers szöveg helyein; nem számít az azonosító, a sorok száma és sorrendje, a láncolt csere, az átírt szomszéd, az eltolódás (`A B` → `B C`) és az új alak pontozása.
- Tiltott „[…]” jel a szomszéd szó vagy írásjel másik oldalára téve is bukik.
- A lista sorának `regi` alakja a nyers szövegben keresendő; ha ott nem áll, a sor nem mérhető, és a kapu bukik. Környezet nélkül a sor a cella minden azonos helyére szól. Ha ugyanaz a csere a cella egy másik helyén jogos, a `regi` és az `uj` mezőbe a tiltott hely nyers szomszéd szavai is kellenek.
- Az `utomeres` a mért láncok tábláira szóló listasorokat méri, bármelyik lánc írta a cellát. Vissza nem játszható naplónál a sorok saját tartalma is számít.
- A minőségőr a tiltólistát nem tekinti naplónak: a rajta álló sor nem engedi meg a cella átírását.
- Az `ellentmondas.tsv` nem tiltólista, hanem mérés (a Sefaria a régi alakot írja). A 40 sorából 32 él: ezeknél a vers az új alakot igazolja. 8 a tiltólistán áll, és nem él (`scope=ellentmondas.tsv | forras=nyelv, Strong, regi, uj szerint a naplo.tsv élő cseréivel és az elutasitott_cserek.tsv-vel összevetve, 49b52832d | ts=2026-12-23`). Az `azon` oszlopa korábbi számozású.

**Korlát:** a gép azt, hogy egy megtartott osztályú sor a vak mintában rontottnak bizonyult, vagy hogy a Sefaria ellentmond neki, csak a tiltólistából vagy a sor `cafol` tételéből látja. Hogy az idézet a helyes szócikké-e, azt sem nézi.

**Engedélylista (név szerint engedett törlések).** A `naplok/BEOLVASZTAS/bdb_pr/engedelyezett_torlesek.tsv` sorai (a kapitány döntése, 2026-12-23); általános kivétel nincs. Első sora `# ` fejléc, a második az oszlopnevek, LF sorvég. A lenyomata az `atemelt_naplok.tsv` `engedely_bajt`, `engedely_sha1` mezőjében áll (`engedely`: a lista útja); eltérő vagy kitöltetlen lenyomatnál egy sora sem él, és ha a lista megvan, az `utomeres` bukik. A `lenyomat` parancs hat mezőt ad: `bajt`, `sha1` (napló), `tilto_bajt`, `tilto_sha1`, `engedely_bajt`, `engedely_sha1` (lista nélkül az utolsó kettő „-”).

| oszlop | tartalom |
|---|---|
| `tabla`, `kulcs`, `mezo` | a cella |
| `cella_hash` | a nyers (a napló alapján álló) cella teljes szövegének `beolvaszt.cella_hash` értéke |
| `elofordulas` | a `regi` hányadik előfordulása a nyers cellában (1-től) |
| `regi`, `uj` | a nyers és a végső alak környezettel; az `uj` a `regi`-ből puszta törléssel áll elő (kivéve `konyvcsere`) |
| `fajta` | a lenti öt egyike |
| `bizonyitek` | fajtánként, lent |
| `naplo_azon` | a törlő naplósor, csak tájékoztató |
| `hely_ellenorzes` | kézi ellenőrzés: `jel_folyamatos`, `ket_konyv` és `konyvcsere` sornál „igazolt: <miből látszik>”, a másik kettőnél „-” |

| `fajta` | mit töröl | `bizonyitek` |
|---|---|---|
| `jel_folyamatos` | csak „[…]” jelet és a mellette álló szóközt | `SEFARIA_BDB::<hely>::igazol::<idézet>`: az idézet megtalálható, nincs benne „[…]”, sem nem latin, nem héber írás |
| `jel_hamis` | ugyanaz, csak H2498, H5471, H5953, H7139 cellájában | „D79: ismert hamis jel (dontes_elokeszites.md)” |
| `kettozott_konyv` | a hivatkozás előtt kétszer álló ugyanazon könyv egyikét (Psalm/Psa, Zsoltár/Zsolt is) | „ismétlés” |
| `ket_konyv` | két különböző könyv egyikét; a szám nem változik | `SEFARIA_BDB` vagy `TAHOT` tételek (` ;; `), mind megtalált; a Sefaria-idézetben a megmaradó könyv és szám együtt áll, vagy a `TAHOT` hely maga ez a vers |
| `konyvcsere` (a kapitány döntése, 2026-12-23) | nem törlés: a szám előtti egy vagy két könyvnév, illetve torz szó (`Paslm`, `Songs`, `Chron`, `exceptHos`, `pluralEzra`; a tapadt alak „except”, „plural” szava marad) helyére egyetlen könyvnév; minden más karakter azonos | `SEFARIA_BDB` ÉS `TAHOT` tétel (` ;; `), mind megtalált: a Sefaria-idézetben a beírt könyv és a szám együtt áll; a `TAHOT` hely a célvers (a BDB száma MT-szám: `konkordancia/Karoli_versmegfeleltetes.tsv` `igehely_mt`) |

A `konyvcsere` két szűk bővítése (a kapitány döntése, 2026-12-23):

- **Egytanús helyek**, zárt lista az `atemelt.py` `EGYTANUS` állandójában (tábla, kulcs, `cella_hash`, `regi`, `uj`): H3781 sz2 (angol és magyar), H4709 sz2, H6981 sz3. Itt a `TAHOT` tétel magában elég. Alap: a D62 pótlása (a szerkesztő: „elég”): eldöntetlen BDB-helyen az idézett vers egyedül elég, ha egyetlen alakot igazol, és más tanú nem mond ellent. A kapu a `TAHOT_kivonat` Strong-oszlopából méri, hogy a célversben áll a szócikk Strong-száma, a nyersben álló másik könyv ugyanezen versében pedig nem. Minden más sor két tanút kér.
- **Öröklött könyvnév** a Sefaria-idézetben: a könyv és a szám akkor is „együtt áll”, ha közöttük kizárólag fejezet:vers és puszta versszámok (×n jelöléssel) és elválasztójelek (szóköz, vessző, pontosvessző, kötőjel, „=”) vannak; közbeeső szó, zárójel, héber szó vagy más könyvnév nem lehet. Ekkor a kapu azt is méri, hogy a célversben áll a szócikk Strong-száma. A közvetlenül álló könyv+szám szabálya nem változik.

**Mit mér a kapu.** A listasor akkor tartozik egy naplósorhoz, ha a nyers cella hash-e egyezik, a `regi` a megadott előforduláson érintetlenül áll, a törlés a sor tartományába esik, és a sor más változása az ablakot (a szélét sem) nem érinti. A törlésen túli változást a rendes szabályok mérik. `[BDB: …]` idézeten belülre engedély nem adható. Ismeretlen fajta, hibás alak, duplikált sor: az egész lista HIBA. Az a listasor, amely a rögzített napló egyetlen sorához sem tartozik, HIBA, név szerint.

**Mit nem mér** (ezt a `hely_ellenorzes` hordozza, a kapu csak az alakját nézi): hogy a `jel_folyamatos` idézete a sor szócikkéből és a jel helyéről való; hogy a `ket_konyv` `TAHOT`-idézetének szava a szócikk szava; hogy a Sefaria-idézet ugyanarról a helyről való. A `konyvcsere` sornál azt sem méri, hogy a hivatkozást öröklő további helyek (9:1; 22:11) a beírt könyvre is jók.

## Napló

Alapértelmezett helye: `<gyoker>/naplok/BEOLVASZTAS/<lánc>/naplo.tsv`. Első sora `# BEOLVASZTÁSI NAPLÓ | lanc=… | alap=<teljes commit-SHA> | fogyasztó nem olvassa`, a fejléc:

`azon, lanc, fajta, tabla, kulcs, mezo, pozicio, regi, uj, ok, tanuk, indok, proveniencia, vonatkozik`

`fajta`: `csere` / `visszavonas` / `szarmaztatott`. A napló csak bővül. A `szarmaztatott` sor a `forditasok.tsv` `forras_hash`-ét követi, ha egy szakasz `szoveg` vagy `jel` mezője változik; a motor állítja elő, bemenetként nem adható meg. Cserénél a hash akkor frissül, ha a régi érték a szakasz SHA-1-e volt. Visszavonás után a hash az, ami a lánc kiinduló állapotából csak az élő (vissza nem vont) cseréket sorban alkalmazva állna elő. Egy kivétel (F241-KI23.18): ha a fordítás a visszavonás előtt a szakaszéval egyezett, de a hash-ét a lánc egyetlen sora sem írta (a lánc alapjában már a javított szöveghez kötődött), a `visszavon` a hash-t a visszavont szakaszhoz igazítja, `ok` = `forras_hash_visszavonas` származtatott sorral. A sor csak a géppel számolt lehet; a korábbi visszavonások e sor nélkül is visszajátszhatók.

## Visszavonás

Csak `csere` sor vonható vissza, egyszer. A hely a későbbi naplósorokon át a mai szövegre vetül; ha későbbi élő sor átfedi, a parancs megáll és megnevezi, mit kell előbb visszavonni. Tanú nem kell hozzá.

Visszavonni, hozzáfűzni és mérni akkor is lehet, ha közben más lánc írta ugyanazt a táblát: a munkafa = a napló `alap` commitja + a napló + a többi szabványos helyű napló `alap` utáni sorai. Idegen lánc cellahatása nulla (és nem számít), ha az `alap` utáni cseréi mind vissza vannak vonva és korábbi cserét nem vont vissza (származtatott cellán: a hash visszaállt). Nem nulla hatású cellát ez a lánc nem írhat: megáll, és megnevezi az előbb visszavonandó idegen sorokat; ha az idegen lánc csak korábbi cserét vont vissza, új láncnévvel kell beadni. A fordítássoros szakasz `jel` és `szoveg` mezője a közös `forras_hash` miatt egy egység: ha az idegen lánc a másik mezőt írta, az üzenet azt nevezi meg. Az idegen napló `alap` commitban álló sorainak a mai napló elején változatlanul kell állniuk.

A megállás két esetben mást tanácsol:

- Ha az ütköző idegen sorok a `HEAD`-ben még nem állnak, nincsenek commitolva: előbb commitolni kell őket (új láncnál más nem kell; ha a láncnak már van sora, a commit után a csere új láncnévvel adandó be, visszavonáshoz pedig előbb az idegen sor vonandó vissza).
- Ha a saját lánc egy élő sora ugyanazon a cellán az idegen lánc `alap` commitjának naplójában nincs benne, a két lánc párhuzamosan (külön ágon) írta: egyik sem vonhatja vissza, a javítás új láncnévvel adandó be.

Az idegen napló sorának tábla-sorát mindig az idegen lánc saját visszajátszása adja: a kulcs abban az állapotban érvényes, amelyben a sor íródott. A „már be van írva” ítélet is erre a sorra szól, nem a kulcs szövegére; ha a táblát közben naplón kívül is módosították (pl. sor került bele), a sor helye nem megbízható, ezért ilyenkor a kulcs szövegének egyezése számít.

## Visszajátszás és utómérés

Az összevetett táblák a napló táblái; ha szakasztábla van köztük, a `forditasok.tsv` is, akkor is, ha a napló nem írta. A kimenet felsorolja őket. A napló `alap` commitja a `HEAD` őse kell legyen (beolvasztásnál, hozzáfűzésnél, visszavonásnál, visszajátszásnál és utómérésnél is). Ha minden megadott napló szabványos helyen áll, mindegyik külön mérődik (a többi lánc megadása nélkül is), a sorrend nem számít, a változott cellák száma a naplók celláinak uniója. Ha bármelyik máshol áll, a naplók sorban játszódnak le, és időrendben adandók meg; az első alapjáról indul. Az utómérés a tanúkaput csak az élő cseréken futtatja, a visszavontakat külön számolja.

A figyelembe vett (nem nulla hatású), meg nem adott idegen láncokat a beolvasztás, a visszavonás, a visszajátszás és az utómérés egy `figyelembe vett további láncok: …` sorban felsorolja. Az utómérés ezeket ellenőrzi is: saját visszajátszás az `alap` commitjukról és tanúkapu az élő cseréiken; a hibájuk `idegen lánc:` előtaggal a hibák közé kerül (1-es kód), a számaik nem számítanak a megadott láncokéiba.

## Gyűjtőág: kész-jelölés

A láncok saját ágon dolgoznak, a gyűjtőágba `--no-ff` merge-dzsel mennek. Kész-jelölés: `terv_futtat.py kesz <szál> <task> --merge <a lánc merge-commitja>`; ekkor csak a lánc diffje mérődik. Nyitott (akár draft) gyűjtő-PR-ral (`--pr`) a diff az egész ágé: a többi lánc fájljai „írhatón kívül” esnek, hacsak a task nem függ (`fugg`) azoktól.

## Korlátok

- A kapu azt ellenőrzi, hogy az idézet ott áll a tanúnál, azt nem, hogy a cserét alátámasztja. A tartalmi ítélet a csere-terv készítőjéé és az ellenőré.
- A `SEFARIA_BDB` egy fájlja hat szótár szócikkeit hordozhatja: csak a `BDB Dictionary` és a `BDB Aramaic Dictionary` szócikk `headword` és `definition` mezője tanúság. A `PARDES_TANU_BDB` környezeti változó átirányítja.
- A Sefaria-archívum nincs a repóban, ezért a GitHub futtatóján sincs. Az `adatvedelem_tesztek.py` ott (`GITHUB_ACTIONS=true`) `utomeres … --archivum-nelkul` hívást ad: hiányzó archívumnál az idézet szövegének visszakeresése kimarad, és a futás ezt név szerint, számmal kiírja. Minden más mér: a rögzített napló lenyomata, a visszajátszás, a másik tanú, a sorok osztályfeltételei, és az, hogy a hivatkozott fájl az archívum hash-listáján áll (`naplok/TANU_ARCHIVUM/hash_helyi.tsv`). Meglévő archívumnál a kapcsoló hatástalan; a `beolvaszt` és a `visszavon` nem ismeri. **A zöld CI ezért a Sefaria-idézeteket nem igazolja:** azt a helyi vagy a VPS-en futó utómérés adja.
- A származtatott hash a tábla `(jel, szoveg)` alakjára számol. Ahol a fordítás a javítóréteg szövegére készült (`*_forras_javitas.tsv`; 2026-12-22-én BDB 2309, Thayer 15 szakasz), a javítóréteg sorainak beolvasztása után a hash magától egyezik. A „FIGYELEM” sor azokat számolja, ahol a hash nem a mai szakaszé: vagy elavult a fordítás, vagy a javítóréteg sorai még nem mind olvadtak be.
- Idegen láncként csak a szabványos helyű (`naplok/BEOLVASZTAS/<lánc>/naplo.tsv`) napló látszik. Naplón kívüli táblamódosítás (újragenerálás, kézi sor) után a lánc sora továbbra sem vonható vissza.
- Párhuzamos (külön ágon dolgozó) láncok ne írjanak azonos cellát (a szakasz `jel` és `szoveg` mezőjét is egynek véve): az ilyen cellát egyik lánc sem vonhatja vissza, és azonos vagy eltérő hosszú csere után az utómérés is piros lehet. A gyűjtőágra olvasztás után minden láncra utómérést kell futtatni.
- A `bdb_szakaszok.tsv` és a `thayer_szakaszok.tsv` generált: az újragenerálás a beolvasztott cserét felülírja. `javitassal` Thayer-soron a `sor_poz` előtti módosítás megtöri a javítótábla `elotte` igazolását.

## A BDB-lánc teendői

- A beolvasztott `bdb_forras_javitas.tsv` sor utána hibát ad (`eszkozok/bdb_jelolt/szakasz_bemenet.py:119–122`, „a hivatkozás-javítás nem alkalmazható”), ezért a javítótábla sora ugyanabban a láncban kerül ki.
- A `bdb_szakasz_hu.tsv` újraépítendő (`python eszkozok/bdb_jelolt/hu_illeszt.py --ts <nap>`; `eszkozok/ellenoriz.py` 26. szabály, gátló).

## A Thayer-lánc teendői

Rendezve a Thayer-láncban (F241-KI23.4): a javítások a forrásszövegbe olvadtak, a lapgen normalizálója és a `thayer_proba.py` az `archivum/thayer_normalizalo/` alatt áll.
