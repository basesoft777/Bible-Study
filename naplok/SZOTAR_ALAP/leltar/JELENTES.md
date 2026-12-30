# F241-KU28.1 — BDB elemleltár, 2026-12-30

**Mért lelet:** 73 242 BDB-cellából (36 621 angol, 36 621 magyar) 73 242 áll vissza bájtra 1 361 562 elemből; a 162 054 hivatkozásból az angol oldalon 161 667 köthető cellabeli helyhez (387 nem), a magyaron 161 761 (293 nem).

Proveniencia: `scope=adat/bdb_szakaszok.tsv, bdb_szakasz_hu.tsv, bdb_vers_jelentes.tsv @ d751f8313 (kiadás előtti állapot) | forras=eszkozok/szotar_alap/leltar/leltar.py | ts=2026-12-30`

Modell: Sonnet 5.6. Az eszközt és a mérőt ugyanaz a session írta, ezért ez nem független ellenőrzés.

## Elemszámok a terv 2. pontjához képest

| | terv | mért angol / magyar | magyarázat |
|---|---|---|---|
| héber futam | 160 064 (angol) | 148 719 / 148 707 | a terv száma csak a U+0590–05FF blokkot számolta (ezzel újramérve pontosan 160 064): a kész betűalakok (U+FB1D–FB4F, pl. a sin- és sín-pontos betű) szétvágták a szavakat. Itt ezek a futam részei, a geres (U+05F3) pedig külön jel |
| görög futam | 6476 (angol) | 6476 / 6476 | egyezik |
| geres jel | 16 686 (magyar) | 16 686 / 16 682 | a terv száma az angol oldalé |
| „[…]” jel | 2481 (magyar) | 0 / 2481 | egyezik |
| hivatkozás | 162 054 | 162 054 táblasor; kötött 161 667 / 161 761 | lásd lent |
| hivatkozás elem és jel elem | — | jel: 16 686 / 19 163 | a magyar 19 163 = 16 682 geres + 2481 kiesésjel |
| sima elem | — | 344 393 / 347 514 | |

A terv Thayer-számai (100 870 görög futam, 64 679 hivatkozás) nincsenek mérve: a Thayer ebben a lépésben nem volt feladat.

## A `poz` jelentése

A `bdb_vers_jelentes.tsv` `poz` mezője a `konkordancia/BDB_teljes_unabridged.tsv` **teljes angol szócikkének** (`bdb_szelet.lapit` utáni szövegének) kódpont-indexe, nem cellabeli pozíció. A szócikkszövegben a `nyers` 149 872 sorban pontosan a `poz` helyén áll; a maradék 12 182 sor vers-folytatás, ahol a `nyers` vesszővel kezdődik (`, 33`), a `poz` pedig a számra mutat. A cellák más forrásból és tagolásban állnak: a `poz` helyén cellában 162 054-ből 22 esetben áll véletlenül a `nyers`. A magyar oldalnak saját hivatkozásforrása nincs.

Ezért a cellabeli helyet a `nyers` számrésze és a sorrend adja: szócikkenként a lehető legtöbb hivatkozás kötődik sorrendtartóan (leghosszabb közös részsorozat) a cellák számjelöltjeihez (`fejezet:vers`, vessző utáni versszám, egyfejezetes könyv verse). Az elem csak a számrész; a könyvnév sima szöveg.

**Korlát:** a kötés helyet jelöl ki, nem igazolja a hivatkozást. A könyvnevet a kötés nem nézi. Ahol egy szócikkben ugyanabból a számból több jelölt áll, mint hivatkozás, a hely választott, és lehet téves: ilyen kulcson az angolban 359, a magyarban 502 hivatkozás van (felső korlát a tévesen helyezettekre ebből az okból). A pontosság mintán és tanúkkal mérve: lásd lent.

### Az angol és a magyar cella sorszám szerint nem párosítható

Az alapon 5886 hivatkozás (224 szócikk) a magyar oldalon más sorszámú cellában áll, mint az angolon (a `elem` táblában azonos `hiv_sorszam`, eltérő `sorszam`); a mai fejen (8dcf2c60b) 5319 (207 szócikk). A két nyelv celláit ezért sorszám szerint nem szabad összepárosítani; a közös kapocs a hivatkozás `sorszam`-a (`hiv_sorszam`).

## A kötés pontossága (a független ellenőr mérése)

Nem az eszköz szerzőjének mérése: a független ellenőr (Opus) 2026-12-30-án, az alapon, saját szkriptekkel. Kézi minta 150 sorból (100 angol, 50 magyar):

| mérés | angol | magyar | könyvnév nélküli (a két nyelv együtt, az előzőkben benne) |
|---|---|---|---|
| rossz hely | 0 / 100 | 0 / 50 | 0 / 65 |
| rossz igehely | 1 / 100 | 0 / 50 | 1 / 65 |

Az egy rossz igehely nem a leltár hibája, hanem a `bdb_vers_jelentes.tsv` zárójel utáni könyvöröklése. A minta kicsi (0 / 50 mellett a hibaarány 95%-os felső határa kb. 6%). A teljes állományon az ellenőr 5 angol és 5 magyar hivatkozást talált igazoltan rossz helyen.

### Az igazoltan rossz helyre kötött hivatkozások

Ok mindegyiknél ugyanaz: a szócikkben ugyanaz a szám egy jegyzetben (irodalmi utalásban) is áll, és a kötés azt választja a szövegbeli hivatkozás helyett.

| szócikk / hivatkozás `sorszam` | hivatkozás | a kötés helye (jegyzet) | `szakasz_sorszam` a mai táblában | kötött cella (alap, angol) |
|---|---|---|---|---|
| H5035 / 4 | `1Sam 1:24` | `Baer^1:24` | 5 | 4 |
| H0108 / 2 | `2:6` | `Holz^2:6` | 2 | 2 |
| H1016 / 3 | `15:41` | `COT^15:41` | 2 | 2 |
| H5424 / 2 | `13:30` | `Di^13:30` | 2 | 2 |
| H5664 / 2 | `Daniel 1:7` | `Bev^1:7` | 2 | 2 |

Mind az öt a magyar cellákban is a jegyzetben áll; a korábbi 4 összesítési hiba volt.

A mai fő ág `bdb_vers_jelentes.tsv` táblájának `szakasz_sorszam` mezője (SEMA 2.29) a cellát adja meg, ezért a kötés cellára szűkíthető vele. Ez az ötből csak a H5035 / 4-et oldaná meg (ott a helyes szám másik cellában áll); a másik négynél a jegyzet és a helyes hely ugyanabban a cellában van, ott cellán belüli tanú is kellene. A leltár ezt a mezőt ma nem olvassa.

## Nem köthető hivatkozások

| ok | angol | magyar |
|---|---|---|
| a szócikknek nincs cellája (`nincs_szakasz`) | 284 | 284 |
| ilyen szám egyik cellában sem áll (a megengedett helyen) | 58 | 7 |
| a szám kevesebbszer áll, mint ahány hivatkozás van rá | 44 | 0 |
| sorrendütközés | 1 | 2 |
| **összesen** | **387** | **293** |

Név szerint a leltár `kotetlen` táblájában. Az angol „nincs ilyen szám” egy része a forrás hibás alakja (pl. H0539-ben `Deut 2:8:59`, H2204-ben `1 Samuel 17:122`); tételes átnézés nem volt.

## Elemmé nem lett `fejezet:vers` számok

A cellák `fejezet:vers` alakú számai közül azok, amelyekből nem lett hivatkozás elem, a leltár `kihagyott` táblájában állnak cellával, hellyel és okkal; a szám a `sima` elemben marad.

| ok | angol (alap) | magyar (alap) | angol (fej) | magyar (fej) |
|---|---|---|---|---|
| a szócikk hivatkozásai között nincs ez a szám (`nincs_ilyen_hivatkozas`) | 330 | 234 | 1006 | 1009 |
| többször áll, mint ahány hivatkozás van rá (`tobb_elofordulas`) | 131 | 132 | 585 | 589 |
| maradt kötetlen hivatkozás is ugyanerre a számra (`sorrendutkozes`) | 0 | 1 | 0 | 1 |
| lánc vagy háromnál több jegy (`nem_jelolt_alak`) | 5 | 5 | 5 | 5 |
| **összesen** | **466** | **372** | **1596** | **1604** |

A fenti öt rossz helynél a helyes hely `tobb_elofordulas` okkal áll itt; ez az ok ezért nem jelenti, hogy a szám fölösleges.

Az alapon a `nem_jelolt_alak` nélkül 461 és 367, ez az ellenőr száma. Az öt `nem_jelolt_alak` hibás forrásalak (`1882:173`, `2:8:59`, `132:1132:11`, `1889:25`, `374:00:00`). A többi ok nincs tételesen átnézve; az ellenőr talált köztük szöveghibát is (H0272 `Leviticus 21:46`, H0411 `Deuteronomy 7:72`). A puszta versszámok (`v. 7`) és a tartományok vége nincs ebben a jegyzékben.

## Az adatbázis csak az alapra érvényes

A fenti számok és az adatbázis a d751f8313 (kiadás előtti) táblákra állnak. A mai fejen (8dcf2c60b) újraépítve a kötetlen hivatkozás az angolban 1527, a magyarban 1523 (az alapon 387 és 293). Ok: a cellák szövegét azóta javították (14 739 angol és 13 015 magyar cella szövege más), a hivatkozástábla `nyers` mezője viszont a régi alakot őrzi. Az angol 1243 nem illeszthetőből 1119-nél, a magyar 1239-ből 1116-nál a szám már egyik cellában sem áll; a javított hivatkozás így `sima` szöveg lesz. A fejen való használathoz a kötés szabályát előbb a mai táblákhoz kell igazítani.

## Az elem címe (a Batch-olvasó erre épül)

Cím: `<reteg>/<strong>/<sorszam>/<elemszam>`, pl. `bdb_en/H0001/3/12`.

- `reteg`: a tábla és a mező; a leltár `reteg` táblája adja (`bdb_en` = `bdb_szakaszok.tsv` `szoveg`, `bdb_hu` = `bdb_szakasz_hu.tsv` `szoveg_hu`);
- `strong`, `sorszam`: a cella kulcsa a TSV-ben;
- `elemszam`: a cellán belüli sorszám 1-től.

Az `elem` sor mezői még: `tipus` (`heber`, `gorog`, `hivatkozas`, `jel`, `sima`), `kezdet` (kódpont-index a cellában), `hossz`, `szoveg`, `hiv_sorszam` (hivatkozásnál a hivatkozástábla `sorszam`-a).

A cím változatlan cellaszöveg, hivatkozássorok és bontási szabály mellett azonos. Ha a cella szövege változik, a benne utána következő elemek sorszáma eltolódhat: a tartós jelzéshez a cím mellé az elem szövege, és a cella lenyomata kell (a leltár lenyomatot ma nem tárol).

## Futás

- Parancs: `python eszkozok/szotar_alap/leltar/leltar.py --gyoker <mappa> --kimenet <db>` (a `<mappa>/adat/` tábláiból).
- Építési idő: 15,1 és 19,6 mp (két futás ezen a gépen; korlát 60 mp). Az adatbázis 132 MB, nem kerül a repóba.
- Táblanevek és oszlopok: `konfig.json`. A Thayerhez új réteg kell; a kulcsnak `strong` + `sorszam` alakúnak, a `nyers` mezőnek a BDB-ével azonos alakúnak kell lennie, ez a Thayer táblán nincs ellenőrizve.
- Teszt: `python eszkozok/szotar_alap/leltar/teszt_leltar.py` (9 teszt, zöld). Az ellenőr 16 szándékos hibája közül (8 korábban zöld maradt) a javított teszt mind a 16-ot elbuktatja. Nem vizsgálja: hogy a kötött hely a helyes-e (könyvnév, jegyzet), a valódi `konfig.json`-t, a kiírt számlálósort és a kimeneti fájl cseréjét.
- A CI a tesztet nem futtatja. Ehhez workflow-módosítás kell: hívás a `.github/workflows/ellenorzes.yml` „Szabaly-tesztek” lépésében, és vele együtt sor az `eszkozok/push_elott.py` `STATIKUS_TESZTEK` listájában (a `--ci-egyezes` a kettőt egyezteti, egyedül a listasor bukna). Nem történt meg.
- Mérő: `D:/Claude/Bible-Study/ku28-1-merce/merce.py` (a repón kívül), a d751f8313 tábláinak bájthű másolatán: minden kapu zöld (cím, visszaépítés, elemek cellánként, kötés, kötetlen sorok, két építés azonossága, idő, bemenet változatlan, mesterséges próbaadat).

## Zárás

- Elkészült: `leltar.py`, `konfig.json`, `teszt_leltar.py`, ez a jelentés. Adattábla nem változott.
- A terv elfogadási feltételéből nem teljesül: a héber futam és a geres száma a fenti okkal eltér a terv táblájától; a Thayer nincs benne.
- Nyitva: a teszt nincs a CI-ben; a fenti rossz helyek nincsenek javítva; a terv 2. pontjának héber száma (160 064) javítandó 148 719-re a terv gazdájánál.
