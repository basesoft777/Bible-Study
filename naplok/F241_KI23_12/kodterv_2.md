# KI23.12 kódterv, 2. PR: D62 (mért tanú, héber családszabály, két alaki szabály)

Alap: az 1. PR ága (`claude/f241-ki23-12-visszavonas`), új ág: `claude/f241-ki23-12-d62`. Írható: csak `eszkozok/beolvaszto/`. A döntés szövege: `naplok/F241_IRANYITAS.md` D62.

## 1. Mért tanú (D62 1–4.)
- Új jegyzék: `eszkozok/beolvaszto/mert_tanuk.tsv`, egyelőre csak fejléccel: `nev, csalad, ut, kulcs_oszlop, idezet_oszlopok, tabla, mezo, szkript, meres_naplo, helyes, osszes, vak_helyes, vak_osszes, magaban_eleg, megjegyzes`. A `nev` nem ütközhet a `tanuk.tsv` neveivel. `ut`: a módszer soronkénti eredménytáblája, ebben keresi a kapu az idézetet, ugyanazzal a kóddal, mint a `tsv` tanúnál.
- Tanútétel: `NEV@98.7::hely::igazol::idezet`. Az arány a jegyzékből számolt, egy tizedesre LEFELÉ kerekített százalék; ha a sorban más áll vagy hiányzik: `mert_arany`.
- A kapu elutasít (`mert_nincs_meres`), ha a mérési napló vagy a szkript nem létezik, a mérési napló nem tartalmazza a `helyes/osszes` számpárt, vagy valamelyik szám üres. `mert_arany_alacsony`: `helyes*100 < 98*osszes`, egész számokkal, kerekítés nélkül. `mert_vak`: `vak_osszes < 50` vagy a vak arány 98% alatt. `mert_hatokor`: a sor táblája vagy mezője nem a jegyzéksoré.
- Számítás: a mért tanú egy család; két mért módszer akkor két család, ha a jegyzékben más a `csalad`. A „legalább két család, köztük szerkesztett” feltétel marad. Kivétel: `magaban_eleg` = egy döntés hivatkozása (`D62: …`); ekkor egyetlen mért tanú is elég, de az `indok`-ban szerepelnie kell a `kikovetkeztetett` jelnek (különben `mert_jel`). Üres `magaban_eleg`: nincs kivétel. Bármely `cafol` továbbra is kizár.
- (A kapitány válasza ezt módosíthatja; a gazda szól.)

## 2. Héber alapszöveg: egy család (D62 6.)
A TAHOT és a MACULA_HEBER ugyanazt a héber szöveget tagolja. Ha a számító tétel idézete a héber SZÖVEG oszlopában áll meg (TAHOT: `Ragozott alak`, `Szótő`; MACULA_HEBER: `szo`, `lemma`), a családja `heber_szoveg`; ha csak más oszlopban (Strong, glossza, görög megfelelő), marad a jegyzékbeli család. Új oszlop a `tanuk.tsv`-ben: `kozos_csalad`, alakja `heber_szoveg:Ragozott alak,Szótő`, üres = `-`. Ha az idézet mindkét fajta oszlopban megvan, a közös család számít (hibára zár). Teszt: TAHOT + Macula ugyanarra a héber szóra: `egytanus`; TAHOT héber szó + Macula `gorog_strong`: két család; TAHOT + KAROLI változatlan.

## 3. Alaki szabályok (D62 7.)
A `hatokorben` szabályonkénti hatókör legyen (tábla, mező, `szotar`); a három meglévő szabály hatóköre és viselkedése bájtra változatlan.
- `et_torles`: `forditasok.tsv`, Thayer, `forditas_hu`. Az `[ET]` jel és az előtte álló egy szóköz törlődik. Nem lép, ha a törlés két betűt tapasztana össze.
- `geres_hely`: `adat/bdb_szakaszok.tsv`, `szoveg`. A szó ELÉ került ׳ (U+05F3) a szó végére kerül, de **csak a héber futam első szaván**. A futam belsejében tilos: a „ד ׳בנה” sorban a jel a ד rövidítéséé, a „ד בנה׳” hamis volna. A mért, kész szabály: `naplok/F241_KI23_12/geres_meres.py` `szab` függvénye; feltételei: a szó előtt az utolsó héber betűig vagy jelig visszamenve áll legalább egy latin betű vagy számjegy (vagy nincs előtte héber); közvetlenül előtte nincs felső indexes sziglum (ᵐ5, ᵑ0); utána nem áll közvetlenül `(`, `[`, aposztróf vagy újabb héber jel. Vedd át olvasható, dokumentált alakban, és egy szkriptes összevetéssel igazold, hogy a teljes táblán ugyanazt a 9251 helyet adja (5675 szakasz).
- A regressziós teszt a valódi adaton: az `adat/bdb_forras_javitas.tsv` `heber_sorrend` / `jelolt_marad` soraiban a szabály kimenetének minden átírt szava a javaslatban is ugyanígy áll, a két H4984 sor (kihagyásjel-szóköz) kivételével.
- **Tartalmi eltérés alaki úton nem mehet be, bukó tesztek:** szórendcsere a jelhelyezéssel együtt; mássalhangzó változása; futam belseji jel („ד ׳בנה” → „ד בנה׳”); `[ET]` mellett más törlés; `geres_hely` a fordítástáblán; `et_torles` a BDB-n. Mind `alaki_nem_szabaly` vagy `alaki_hatokor`.
- A `bdb_szakaszok.szoveg` szakaszmező: a `forras_hash` követése és a visszavonás alaki sorral is teszt.

## 4. Tesztek, README, jelentés
Minden új okkód egy-egy bukó és egy zöld esettel; mutasd meg, hogy az új tesztek a régi kódon buknak. README: Tanúk, Alaki osztály, Okkódok. A modul fejléce is (a döntés szava és dátuma). Jelentés: `KI23.12_jelentes_2.md` ebbe a mappába.

## 5. A kapitány döntése (2026-12-22, local_80cb1342) — az 1. pontot ez pontosítja
A mért tanú saját család, alapból a két tanú egyike. Magában csak ott elég, ahol a jegyzéksor ezt táblára, hibafajtára és szerkesztői döntésre hivatkozva kimondja.
- A `mert_tanuk.tsv` további oszlopai: `hibafajta` (a csere `ok` mezőjének megengedett értékei, vesszővel; eltérésnél `mert_hatokor`), `kuszob` (`98`, vagy `-`, ha a döntés nem kér küszöböt; `-` csak nem üres `magaban_eleg` mellett). A mért számpár `-` küszöbnél is kötelező.
- `magaban_eleg` tartalma: `<döntés> | <dátum> | „<a szerkesztő szava>”`. Magában elégnek jelölt sor szabályos hivatkozás nélkül: Hiba a jegyzék betöltésekor (bukó teszt). A jegyzék `magaban` oszlopa `igen`/`nem`, így a hiányzó hivatkozás felismerhető.
- Vak minta mindhárom sornál kötelező (legalább 50, legalább 98%), más tanú `cafol` ítélete mindig kizár: bukó teszt mindkettőre, magában elég sornál is.
- Három sor kerül be, a mérési mezők (`helyes`, `osszes`, `vak_helyes`, `vak_osszes`, `szkript`, `meres_naplo`, `ut`) `-` értékkel, ahol a mérés nincs a repóban. Ilyen sor `mert_nincs_meres`-sel elutasít, amíg a lánc a mérést be nem írja: kitalált vagy a jegyzetmappából átvett szám nem kerül a jegyzékbe.
  1. `BDB_VERS`: BDB, eldöntetlen helyek, közvetett (verses) tanú; a szerkesztő: „elég”, 2026-12-22; `kuszob` = `-`.
  2. `THAYER_VISSZAKOVETES`: a 151 kiesett igehely; a szerkesztő: „elég”, 2026-12-22 (a kérdés: „A 98%-ot elérő módszer egyedül is elég ennél a két csoportnál?”); `kuszob` = 98; a `kikovetkeztetett` jel az `indok`-ban kötelező.
  3. `SEFARIA_BDB_MERT`: a Sefaria BDB-szövege (2592 + 20 sor); ugyanaz a szó és kérdés; `kuszob` = 98. A `SEFARIA_BDB` (`gepi`) tanúval egy család, a kettő nem számít kettőnek.

## 6. A kapitány módosító döntése (2026-12-22, local_80cb1342) — az 5. pontot felülírja
- A `THAYER_VISSZAKOVETES` sor NEM kerül be a jegyzékbe (a szerkesztő a 15 pótolható helyről: „Maradjon nyitva”; a mért arány ezen a hiányfajtán 13/15). Csak két sor marad: `BDB_VERS` és `SEFARIA_BDB_MERT`. A `kikovetkeztetett` jel ellenőrzése ezért jegyzékoszlop (`jel`, üres vagy a kötelező szó), nem beégetett szabály.
- **Fajtánkénti mérés:** a 98%-ot az írandó sorok fajtáján is teljesíteni kell, nem csak a teljes anyagon. Új oszlopok: `fajta_helyes`, `fajta_osszes`: a `hibafajta` értékein mért számpár. Ezért egy jegyzéksor pontosan EGY hibafajtára szól; több fajtához több sor kell, azonos `csalad`-dal, külön `nev`-vel. A kapu mindkét arányt nézi; ha a fajtán mért szám hiányzik: `mert_nincs_meres`; ha a fajtán 98% alatti, hiába jó a teljes: `mert_arany_alacsony`. A tanútételben álló arány a fajtán mért arány.
- Bukó teszt: teljes anyagon 99%, a fajtán 13/15: elutasítva. Hiányzó fajta-mérés: elutasítva.
- A `SEFARIA_BDB_MERT` két fajtára szól (szórend, betűcsere), ezért két sor: `SEFARIA_BDB_SZOREND`, `SEFARIA_BDB_BETU`.

## 0. ELSŐ LÉPÉS: az 1. PR utolsó újraellenőrzésének 3 maradéka (`ellenor_3.md`, e mappában)
1. KÖZEPES, a mainen korábban is meglévő: egy fájl, amely előbb átcímkéz egy kulcsoszlopot, majd a fájl előtti kulccsal cserél, más sorba ír, érvényes hash és zöld `--terv` mellett. Javítás: ha a fájl egyik sora olyan oszlopot ír, amely ugyanazon tábla egy másik sorának kulcsában szerepel, és a két sor táblasora a fájl előtti vagy utáni állapotban érintkezik, Hiba: külön fájlban adandó be. Ugyanez a `--terv` módban, a teljes mappára.
   A régi, átcímkézés előtt készült lista: a `cella_hash` a sort nem azonosítja, csak a cella szövegét. Megfontolandó: a hash mellé a sor azonosságának hash-e (`sor_hash`, a teljes sor), elhagyható oszlopként; ha nem készül el, README-korlát.
2. ALACSONY: átcímkézés után a másik sor jogos cseréje hamisan „már be van írva” (`mar_beirt` kulcsszöveget hasonlít, nem sorindexet; a `_sorindexek` felhasználható).
3. ALACSONY: a README 98. sora a régi kulcsfeloldást írja le.
Mindhez bukó teszt; a 2. PR független köre ezeket is nézi.
4. **D62 2. pont, eddig kimaradt:** két 98% alatti módszer egyezése csak akkor tanú, ha az egyező helyeken EGYÜTT mért arány eléri a 98%-ot. A jegyzékben ez külön `nev` („együttes” sor) saját mért számpárral; két alacsony sor magától nem adódik össze. Bukó teszt kell rá.
