# F241r — jelentés (218c: a jelölés-port, DT1028)

**Mért lelet:** a 3 kész lapon (HAMART-001, ISTENTISZT-001, TEREMT-001; TUDOMANYOS és KIZÁRÁSOK, 6 fájl, 6 859 sor) az ág feje (`f07209c8` munkafája, a main `10be6f05` behúzva) a main-hez képest **3 sort** változtat, mind szándékolt: a (4) javítás két olvasói bekezdése az 5. szakaszban (HAMART-001 „… nem állapítja meg. és 1 verset … nem párosít..”, ISTENTISZT-001 „… nincs görög megfelelője..”) és a TEREMT-001 9. szakaszának Hippolütosz-sora (`*Capita contra Gaium (Apologia)**` → `*Capita contra Gaium (Apologia)*`, DT-F241rd); a többi 6 856 sor bájtra azonos (a `ts=b:` bemenet-lenyomatot leszámítva). A lapgen-tesztsor a gazda 20 kapufutásában (`54b2c701`): nincs új bukás. Az `adat/jeloltek.tsv` 599 elutasított vagy nyitott jelöltsorából az új besorolón előtte 38, utána **18** bukik: a TEREMT-002 16 proveniencia nélküli `scan H8414` sora és a KIRALY-001 két `nevesített tanító` sora (DT-F241rc), mind ismert eltérés (51. szabály: JELENTÉS (18)).

*Ág: `claude/218c-f241r-jeloles-port` · döntések: `dontesek/uj/218c-f241r-jeloles-port.md` (DT-F241ra, DT-F241rb, DT-F241rc, DT-F241rd) · átadók: `naplok/218C_F241R_ATADO_2026-12-03.md` (gazda 16 → 17), `naplok/218C_F241R_ATADO_GAZDA18_2026-12-03.md` (17 → 18), `naplok/218C_F241R_ATADO_GAZDA19_2026-12-03.md` (18 → 19), `naplok/218C_F241R_ATADO_GAZDA20_2026-12-03.md` (19 → 20), `naplok/218C_F241R_ATADO_GAZDA21_2026-12-04.md` (20 → 21) · az integrátor döntésfájlja: VPS `~/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md` („DT1028”, „gazda 17 záró, gazda 18”, „gazda 18 záró, gazda 19” és pontosítása, „a nevesített tanító ki”, „gazda 20 záró, gazda 21; az 1. ellenőrzés besorolása”). Gazdák: 17–21 (`claude-opus-5-5`, kért: Opus, high; mind egyezett).*

## A kör (DT1028)

A szerkesztő döntése („igen igy, de szerintem ez a vps-en”, DT1028): csak a **generátor-oldali** bemenet-hiányok pótlódnak; a parkoló motívumok régi adata nem javul. Mérce: a 3 kész lap bájtra változatlan, a lapgen-tesztsorban nincs új bukás.

| commit | pont | tartalom |
|---|---|---|
| `3707f948` | (1) | `bemenet/vizsgalt._jeloles`: a régi `szerep_kizart.jeloles_oka` hiányzó ágai (motívumközi, Seol-ablak, visszakeresés, nevesített tanító — ezt a `10a17da1` kivette, DT-F241rc —, BDB, study/döntési fájl, rokon ±n, `jelolt.py <szakasz>`, általános `scope=`) és a `scan …; TSK …` aleset; a régi besoroló is megkapta a `jelolt.py` ágat (az integrátor döntése). |
| `f77e73f7` | (4) | `ellenoriz.py` 51. szabály: az új besoroló minden vizsgált jelöltsoron, a régivel egyezően. |
| `c803317c` | (2) | A B03 `referencia:`, `idézet:`, `formula:` hordozó-előtagja beolvasható (`ertekek.HordozoFajta`). |
| `5758367b` | (3B) | A kibontott, horgonnyal illesztett szótári szakasz jelölés nélkül áll (mint az összecsukott ágon). |
| `1e03e0c1` | (3A) | Az LXX-összevetés görög szó nélkül is lefut (`Osszevetes.nincs_gorog`, `s5.hid.nincs_gorog`). |
| `69d7eed8` | mondatok | 37 sablonsor és bekötésük: 31 jóváhagyott (DT-F241ra, a szerkesztő: „mehetnek”; köztük a `k3.miert.tanito`, amelyet a DT-F241rc visszavont) és 6 technikai (`dontes` = `-`: 5 `s5.hid.nincs_gorog.*`, `k3.miert.rokon.csoport`). |
| `01e684ef` | — | A brief határán túl javítva: a `teszt_szerep_kizart` 2 hibája (az F194.1 mintaszótár-szövege). |
| `c7f6f568` | — | A lapgen-tesztsor 5 új (az ágé) bukásának javítása: festék (a hordozó célja külön mezőnév), GK-08a, rétegrend. |
| `156d59ea` | (1)–(3) javítás | DT-F241rb: a jóváhagyottból jött három hiba javított mondata (lent). |
| `b7e8fd87` | (4) javítás | Az `s5.hid.tobbi` hibája (lent). |

## A gazda 19 javításai (a döntésfájl „gazda 18 záró, gazda 19”)

*scope=F241r gazda 19 | forras=`~/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md` (md5 f0559d5e…; a brief c4f02248…-ot írt: a különbség a „Pontosítás a (4)-hez” bekezdés, a (4)-et feltétel nélkülivé teszi) | ts=2026-12-03*

1. **`k3.miert.visszakereses`:** „Gépi visszakeresés: {korpuszok|; }” (a jóváhagyott „Gépi visszakeresés a {korpuszok} szövegében” a korpusz névelős olvasói nevével „a a STEPBible héber szövege (TAHOT) szövegében” lett volna). Most: „Gépi visszakeresés: a STEPBible héber szövege (TAHOT)” (`teszt_kizart.RegiAgak`).
2. **`e2.ubs.hivatkozas` / `.idezet` / `.formula`:** „Nem alkalmazható: hivatkozás-kapcsolat.” (idézet-, formula- ugyanígy); a `md/elofordulas._ubs` a kapcsolatfajta kulcsával kéri, a tematikusé változatlan. A MENNY-001 három sora a bemenettől a cella szövegéig (`teszt_dontesi_ut.HordozoMondatok.test_az_ubs_cella_a_kapcsolatfajtaval`).
3. **`s9.usz.bevezeto.szo_nelkul`** (új kulcs): „A motívum újszövetségi helyein a hozzá tartozó görög szavak állnak; a {helyek|, } helyeken a kapcsolat a motívum jellegzetes szava nélküli, ezek nélkül.” + a `.tematikus` többi része betűre (`teszt_s9_hatastortenet.Szamok.test_a_bevezeto_a_szo_nelkuli_kapcsolatfajta_szerint`).
   A sablonsorok `dontes` mezője: „szerkesztői döntés (az integrátor, 2026-12-03; DT1028, F241r: a jóváhagyottból jött hiba, a szerkesztő felhatalmazásával)”; a döntéssor: DT-F241rb.
4. **`s5.hid.tobbi`** (HAMART-001): az új generátor kimenetében a függőben / számozás miatt nem párosított / mínusz vers mondata listába fűződött. Most önálló mondatok, az `s5.hid` szóközzel fűzi; az `s5.hid.tobbi` sor törölve (nincs hívója). Teszt: `teszt_lxx.HidTobbi`.
   - **Régi mondat:** „13 vers görög megfelelőjét ez a szócikk nem állapítja meg. és 1 verset a versszámozás eltérése miatt ez a szócikk nem párosít..”
   - **Új mondat:** „13 vers görög megfelelőjét ez a szócikk nem állapítja meg. 1 verset a versszámozás eltérése miatt ez a szócikk nem párosít.”
   - **Elfogadási sor (a hash-mérce eltérése; döntés: az integrátoré, „gazda 18 záró, gazda 19” (4) és pontosítása, jogalap: „a jóváhagyottból jött hiba : te hagyod jóvá!”):** a 3 kész lap új generátoros kimenete a main (`7ad62db9`) és az ág (`b7e8fd87`) között pontosan 2 sorban tér el, mindkettő ez a javítás:
     - HAMART-001, 5. szakasz: régi „… 13 vers görög megfelelőjét ez a szócikk nem állapítja meg. és 1 verset a versszámozás eltérése miatt ez a szócikk nem párosít.. Ez a kapcsolat erős.” → új „… 13 vers görög megfelelőjét ez a szócikk nem állapítja meg. 1 verset a versszámozás eltérése miatt ez a szócikk nem párosít. Ez a kapcsolat erős.”
     - ISTENTISZT-001, 5. szakasz (a gazda 18 nem látta, ugyanaz a hiba): régi „… 2 versben ugyanannak a szócsaládnak egy másik tagját. 1 versben a szónak nincs görög megfelelője.. Ez a kapcsolat erős.” → új „… 1 versben a szónak nincs görög megfelelője. Ez a kapcsolat erős.”
     - TEREMT-001: változatlan. A repó `lexikon/` lapjai a régi generátoréi, ezeket a javítás nem érinti.

## Technikai döntések (DT920)

**Gazda 17:**
- A (2) pont szövege csak a `referencia:` előtagot nevezi meg; az `idézet:` és a `formula:` ugyanaz az ág a MENNY-001 másik két során, és a régi teszt is együtt kezelte a hármat, ezért mindhárom bekerült (az integrátor elfogadta, „gazda 17 záró, gazda 18”).

**Gazda 18:**
1. Az `s5.hid.nincs_gorog` részei (`{tobbi}`) a régi `olvasoi_kovetkeztetes.lxx` görög szó nélküli ágából betűre jöttek (`eredet=olvasoi_kovetkeztetes.lxx`, SEMA 2.67); az „egyiket sem adja vissza” ma halott ág (a 0 versű motívum az 5. szakasz előtt megáll), a régi lánc hűségéért maradt.
2. A 4.6 rövid és szavankénti mondata görög szó nélkül nem áll meg: az `s4.p6.rovid.ures` és az `s4.p6.szo.nincs_par` szövege görög szó nélkül is igaz; a görög 4.6 nyelvrész szó nélkül nem készül.
3. Listás paraméter elválasztóval: a jóváhagyott `{szavak}` → `{szavak|, }`, `{korpuszok}` → `{korpuszok|; }` (a sablonnyelv listához elválasztót kér).
4. A rokon-mondat két szócsoportot nevez meg; kettőnél több csoportnál `MondatHiany`. A csoport tagjai `/`-rel (a régi `jeloles_oka` tagolása), a szavak a `k3.szo` alakjában.
5. Kézi érték (a tanító neve, a hordozó célja) `proza()`-val, nem `idezet()`-tel. (A tanító neve a DT-F241rc-vel kikerült.)
6. A festék-bukás javítása: a hordozó célja külön mezőnév (`b.kezi('B03', 'hordozo_cel', …)`), mert a festék egy mezőt csak egy kategóriában enged; a `KAPCSOLAT_KULCS` és a `KAPCSOLAT_SAJAT_KULCS` az `ertekek.py`-ban (a megjelenítő onnan olvas, rétegrend).

**Gazda 19:**
1. **A 9. szakasz bevezetőjének választása:** a `.szo_nelkul` akkor áll, ha a szó nélküli újszövetségi helyek közt nem tematikus kapcsolat is van; ekkor a `{helyek}` mind a szó nélküli hely (a tematikus is, a sorok rendjében), mert a mondat („a motívum jellegzetes szava nélküli”) mindegyikre igaz. Csak tematikus hellyel a `.tematikus` marad, így a 3 kész lap nem változik. A szópáros bevezető a szó nélküli hely bármely fajtájánál `KapuHiba` (eddig csak a tematikusnál).
2. **A `bemenet/elofordulas.mondattal_e` törölve:** a két hívója (UBS-cella, 9. szakasz) mondatot kapott, a függvény árva lett.
3. **Az `s5.hid.tobbi` sor törölve** a sablontáblából: nincs hívója, és a hibás fűzést hordozta.

## (5) TEREMT-002: 16 `scan H8414` sor proveniencia nélkül — leírás

*scope=`naplok/F241r_meres_besorolo.py <gyökér>` (gazda 17) | forras=`adat/jeloltek.tsv` | ts=2026-12-03*

- **A 16 sor** (fájlsor 281–298): 13 `scan H8414` és 3 `scan H8414; TSK … (Votes=n)`; egyikben sincs `| scope=` proveniencia.
- **A régi besoroló** korpusz nélkül írta: „gépi Strong-keresés: H8414[, TSK-ajánlással]”. **Az új** az aleset pótlása után mind a 16-on: „a szókeresés korpusza nem állapítható meg” (BemenetHiba).
- **Két olvasat:** adat (régi, proveniencia nélküli sor; a CLAUDE.md 1. szabálya szerint `manual` vagy a lekérdezés sora kellene) vagy generátor (a korpusz a Strong előtagjából kikövetkeztethető lenne, de ez találgatás, GK-06).
- **Az integrátor döntése** („gazda 17 záró, gazda 18”): **adat, nem generátor.** Ismert eltérésként marad az 51. szabály listáján (`BESOROLAS_ISMERT_ELTERES`: JELENTÉS; ha egy elem már nem bukik: SÉRTÉS). Ok: a DT1028 szerint a parkolók régi adata nem javul, a generátor nem találgathat.

## A szerkesztőre vagy az integrátorra várt kérdések állapota

A gazda 18 „A szerkesztőre vár” listájának mind a négy pontja eldőlt (az integrátor, „gazda 18 záró, gazda 19”), és a gazda 19 végrehajtotta (fent, 1–4.). Az 1. független ellenőrzés tartalmi tételei is eldőltek (2.: DT-F241rd, a szerkesztő; 5.: marad, az integrátor; lent, „Javítókör 1”). Nyitott tartalmi kérdés nincs.

## Mérce

*scope=a 3 kész lap, `general.py --cel lexikon2 --id <ID> --kimenet <repón kívül>`, a main `7ad62db9` és az ág `b7e8fd87` munkafája, `~/py311` | forras=`diff`, a `ts=b:[0-9a-f]+` jelölő kiszűrve | ts=2026-12-03*

| lap | sor | eltérő sor | ok |
|---|---|---|---|
| HAMART-001 TUDOMANYOS | 3115 | 1 (mindkét oldalon) | (4), fent |
| HAMART-001 KIZÁRÁSOK | 431 | 0 | — |
| ISTENTISZT-001 TUDOMANYOS | 1595 | 1 | (4), fent |
| ISTENTISZT-001 KIZÁRÁSOK | 307 | 0 | — |
| TEREMT-001 TUDOMANYOS | 1325 | 0 | — |
| TEREMT-001 KIZÁRÁSOK | 86 | 0 | — |

A `ts=b:<12 jegy>` jelölő (lapnként 15–18) a blokk bemeneteinek tartalom-lenyomata; eltér, mert a `adat/lapgen_sablonok.tsv` és a `dontesek/uj/` változott. Az olvasási naplóban a B66 (sablontábla) és a B51 (`DONTESEK.md`, `dontesek/uj/218c-f241r-jeloles-port.md`) hash-e tér el; a `DONTESEK.md` eltérése a main újabb állapotáé (az ág a `6ae28816`-ot húzta be).

- **Lapgen-tesztsor** (gépsor, `--kizarolagos`, `b7e8fd87`): 529 teszt, 23 perc 43 mp; 1 hiba, 5 bukás, 5 kihagyva. A 6 mind az ismert lista: `teszt_szotari_nave.ALapon.test_gk21_a_nave_blokk_nem_ures`, `teszt_dontes.Megjelenites.test_a_melleklet_szerkezete`, `teszt_kapcsolatok.Megjelenites.test_a_kovetkeztetes_agai`, `.test_ures_ag_sablonjai`, `teszt_regresszio.Szamlalok.test_mindket_lapon_egyeznek`, `teszt_resek.Szakirodalom.test_a_vitatott_pont_bekezdese_utan`. Előtte a `teszt_festek.Mintalapok` a gépsorban (`c7f6f568`): 3/3 zöld.
- **Hash-őr** (`hash_or_kapu.py --valtozott-lista`, munka mód): 192 sor egyezik, 19 eltér (FIGYELMEZTETÉS). A main-en (`7ad62db9`) ugyanez a 19 eltér: az ág új eltérést nem hoz. Köztük a **B19 `adat/bdb_vers_jelentes.tsv`**: a main-en is eltér, a F0.81 (`5a3a5d1d`, 2026-12-01) óta; az ág nem írja, nem az ág dolga. A B66 (`adat/lapgen_sablonok.tsv`) a main-en is eltér.
- **`push_elott.py`** (venv, `PARDES_DB=/home/biblialex/pardes/pardes.db`): `b7e8fd87`-on, alap `6ae28816`: 40+ lépés RENDBEN; 2 HIBA, mindkettő javítandó, nem a generátoré: (a) E16 — a PR az `ellenoriz.py`-t érinti, a cím `[ELLENŐRZŐ]` előtagot kér (a PR címe ezzel nyílik); a vele járó `test_szabalyok.E16EsemenyTest.test_push_ures_cimmel_nem_piros` bukás a PR-cím nélküli helyi futásé, a PR-cím után ellenőrizendő; (b) E37 — a `adat/SEMA.md` 3.11 kapulistájából hiányzott az 51. szabály: `szabalyok.py --kapulista --ir`, javítva (a gazda 19 utolsó commitja). Figyelem: az ág 9 committal le van maradva a main-től (a main behúzása a gazda 20-é). A futás teljes vége a gazda 20 újrafutásáé.
- **`push_elott.py` (gazda 20; venv, `PARDES_DB=/home/biblialex/pardes/pardes.db`, gépsor, timeout nélkül):** teljes futás `54b2c701`-en, alap `7ad62db9` (a main behúzva, `bb29086c`): 40 lépés RENDBEN, köztük az F251 lapgen-tesztsor (1459 mp, „nincs új bukás”); 3 HIBA, mind az ág új kódjáé, javítva `2651175f`-ben: E32 (helyőrző string-literálban), K2 (UTF-8 wrapper a `teszt_szoveg.py`-ban), és az E16 a PR-cím nélküli helyi futásé (a leválasztott fej a PR-t nem látja). Utána részleges futás `--pr-cim "[ELLENŐRZŐ] …"`-mal: az E16, a K2 és a `test_szabalyok` RENDBEN; az F244 a mentett ellenőri jelentés egy sorát írta volna át (fent, megjegyzés), ez gépi kihagyás-jelöléssel rendezve. A 3 kész lap a gazda 20 két kódváltozása után: a Hippolütosz-javítás pontosan 1 sort változtat (TEREMT-001 TUDOMANYOS 1111. sor: `(Apologia)**` → `(Apologia)\**`), a másik 5 fájl bájtra azonos; a tanító kivétele a 3 lapot nem érinti (0 tanítói sor).
- **Mérés a HEAD-re (gazda 21, az 1. ellenőrzés 1. tétele):** `general.py --cel lexikon2 --id <ID> --kimenet <scratchpad>`, `~/py311`, a main `10be6f05` és az ág `f07209c8` munkafája (benne a javítókör `0b05084a`–`1d439585` commitjai), a `ts=b:[0-9a-f]+` jelölő kiszűrve, mind a hat futás 0-val lépett ki. Eltérő sor: HAMART-001 TUDOMANYOS 1 (2223. sor), ISTENTISZT-001 TUDOMANYOS 1 (1071. sor), TEREMT-001 TUDOMANYOS 1 (1111. sor), a három KIZÁRÁSOK 0. Az első kettő a (4) javítás (fent, elfogadási sor), a harmadik a DT-F241rd (lent, „Javítókör 1”). A gazda 20 `(Apologia)\**` alakja a HEAD-en már nem áll: a `mu` csillag nélküli, így az író védése nem lép működésbe.
- **Sablonsorok** (`adat/lapgen_sablonok.tsv`, `git diff origin/main...HEAD`): +41 −1 = +40. A +41: 30 „mehetnek” (DT-F241ra: 12 a javaslatlistából, 18 a tematikus pár mintájára), 5 DT-F241rb, 6 technikai (`dontes` = `-`: 5 `s5.hid.nincs_gorog.*`, `k3.miert.rokon.csoport`). A −1: `s5.hid.tobbi`. A `k3.miert.tanito` az ágon belül jött és ment (DT-F241rc), a diffben nem látszik.

## Code-review

*scope=`/code-review high 1010` (a PR diffje, `gh pr diff 1010`, fej `bb29086c`), gazda 20 | forras=4 szög (soronkénti, törölt viselkedés, hívók, CLAUDE.md), ellenőrzés nélküli dedup | ts=2026-12-04*

Öt lelet, mind `nit`; négy javítva (`54b2c701`), egy elvetve.

| # | hely | lelet | sorsa |
|---|---|---|---|
| 1 | `megjelenites/md/iro.py` | Az idézet `*` jele előtti `\` HTML-környezetben (attribútum: `title="… {glossza}"`, `<details>`-blokk) betű szerint látszana. | Javítva: a védés soronként fut; CommonMark 6. típusú HTML-blokk sorban és tagen belül a csillag változatlan (nyers HTML-karakterkód az olvasói kapu `NYERS_KOD_RX` miatt nem lehet). Teszt: `teszt_szoveg`. |
| 2 | `ellenoriz.py` 51. szabály | A JELENTÉS minden ismert eltérést „DT1028 (5), az integrátor döntéséig” címkével írt ki, a KIRALY-001 tanítói sorait is. | Javítva: az ok kulcsonként (`BESOROLAS_ELTERES_OKA`); a komment az integrátor döntését mondja. |
| 3 | `ertekek.py` | Elavult komment: „jóváhagyott sablonmondatuk még nincs”. | Javítva. |
| 4 | `bemenet/vizsgalt.py` ↔ `md/kizart.py` | A bemenet ≥ 2 rokon-szócsoportot engedett, a mondat pontosan kettőt nevez meg. | Javítva: a bemenet pontosan kettőt enged (B04-hiba), a megjelenítő védőfeltétele marad (a `teszt_kizart` rögzíti); új próbasor: három szócsoport. |
| 5 | `bemenet/vizsgalt.py` | A `'TSK' in fo` túl tág. | Elvetve: a `teszt_kizart.test_hibas_alakok_bemenethiba` szándékosan rögzíti, hogy a `; TSK …` alak nélküli TSK-említés megálljon (GK-06: a lap nem találgat). |

A javítás után a push előtti kapu két hibát talált az új kódban, mindkettő javítva (`2651175f`): E32 (helyőrző a string-literálban) és K2 (UTF-8 wrapper a `teszt_szoveg.py`-ban).

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 6 tétel

**Brief:** nincs külön brieffájl; a kör a DT1028 (`DONTESEK.md`) és a `dontesek/uj/218c-f241r-jeloles-port.md` (DT-F241ra/rb/rc), forrásuk az integrátor döntésfájlja (`/home/biblialex/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md`, elolvastam). **Tartomány:** `origin/main...HEAD`, alap `7ad62db9`, fej `54b2c701`. **Szint:** `teljes` (`python eszkozok/feladatok.py szint 241` → `SZINT #241 teljes 2 kör`).

Módszer: `grep` eszközöm nincs, ezért a teljes fájlban keresést `git diff <üres fa> HEAD -- <fájl> | grep …` alakban futtattam (üres fa: `4b825dc6…`). Lapot nem generáltam, a lapgen-tesztsort, a `futtat.py`-t és a `teszt_futtat.py`-t nem futtattam (a hívó tiltása, foglalt gépsor).

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Tényleges: Fable 5.2 (`claude-fable-5-2`); kért: `model: fable`. Egyezik. |
| 0. `modell` mezők | NEM ELLENŐRIZHETŐ | — | A diff adattáblába nem ír `modell` mezőt. A 20 nem-merge commit trailere egységesen „Claude Opus 5.5" (`git log --format='%(trailers…)'`), az átadók `claude-opus-5-5`-öt írnak. A végző session tényleges modelljét nem tudom igazolni. |
| DT1028 (1) besoroló, régi sorrend | OK | `eszkozok/lapgen/bemenet/vizsgalt.py:139-230`, `eszkozok/szerep_kizart.py:211-283` | Ágról ágra összeolvastam: a sorrend azonos, a tanítói ág nélkül (DT-F241rc). `teszt_kizart.py RegiAgak`: 5 teszt OK. |
| DT1028 (1) `jelolt.py` ág a régi besorolóban | OK | `eszkozok/szerep_kizart.py:278` | A döntésfájl 84. sora engedi. `adat/jeloltek.tsv`-ben 0 `jelolt.py` sor (`grep -c 'jelolt\.py'` → 0), így a régi generátor lapjai nem változnak. |
| DT1028 (2) `HordozoFajta` | OK | `eszkozok/lapgen/bemenet/elofordulas.py:129-152`, `ertekek.py:216` | Az `adat/elofordulasok.tsv` szó nélküli hordozói: MENNY-001 Júd 1:6 `referencia:`, Júd 1:14-15 `idézet:`, 2Pét 2:4-5 `formula:`, a többi `tematikus:`. `teszt_dontesi_ut.py HordozoMondatok Bemenetek.test_a_hordozo_elotagjai`: 4 teszt OK. |
| DT1028 (3A) `nincs_gorog` | NEM ELLENŐRIZHETŐ (valós adaton) | `eszkozok/lapgen/szamitas/lxx.py:292-318`, `megjelenites/md/lxx.py:55-64` | A részek a régi `olvasoi_kovetkeztetes.lxx` szövegei betűre, a régi `egyeb` = függőben + számozás (`lexikon_general.py` hívója) egyezik. `teszt_lxx.py -k NincsGorog -k HidTobbi`: 5 teszt OK, de mind kézzel épített számlálón fut. Görög szó nélküli valós motívumon az `osszevetes()` végigfutását egy teszt sem méri. |
| DT1028 (3A) egység | ELTÉRÉS (alacsony, ma 0 érintett sor) | `adat/lapgen_sablonok.tsv` `s5.hid.nincs_gorog*`, `szamitas/lxx.py:300` | A számláló versenként számol, a mondat „{n} ószövetségi helyéből … {n} helyen"-t ír; az új lánc többi mondata „vers". Többverses ószövetségi sornál a szám nem a helyek száma lenne. TEREMT-002, HODIT-001, MENNY-001 ószövetségi sorai közt ma nincs tartomány. |
| DT1028 (3B) horgonnyal illesztett szakasz | OK | `eszkozok/lapgen/bemenet/kartya_lap.py:444-446`, `eszkozok/lexikon_general.py:7967-7971` | A régi lánc a jelölést tényleg törölte (`UJ_OLVASOI_MUNKASZO`, F212 M9). `teszt_kartya.py HorgonnyalIllesztett`: 1 teszt OK. |
| DT1028 (4) 51. szabály | OK | `eszkozok/ellenoriz.py:2811-2877` | `teszt_ellenoriz_vedokorlat.py Szabaly51 -v`: 5/5 OK. A `test_a_repon` nem-SÉRTÉS-éből következik, hogy pontosan a 18 ismert sor bukik, a többi 581 sor csoportja egyezik. A szabály csak a forráscsoportot veti össze, a szöveget nem. |
| DT1028 (5) TEREMT-002 16 sor | OK | `adat/jeloltek.tsv:281-298` | Saját szűrés: 13 `scan H8414` és 3 `scan H8414; TSK …`, egyikben sincs `scope=`. A 16 igehely egyezik a `BESOROLAS_ISMERT_ELTERES` listával. |
| „599 sor, előtte 38 bukik" | OK | `adat/jeloltek.tsv` | `cut -f4,10 \| sort \| uniq -c`: 582 elutasítva + 17 nyitva = 599. A 38 a forrásmintákból kijön: 16 + 6 rokon + 3 Seol + 3 visszakeresés + 2 tanító + 6 BDB + 1 study + 1 döntési fájl. |
| DT-F241ra sablonsorok | OK | `adat/lapgen_sablonok.tsv`, `naplok/218C_F241R_ATADO_GAZDA18_2026-12-03.md:56-71` | A HEAD-en 30 „mehetnek" sor, betűre a javaslatlista szerint (a listás paraméter elválasztója technikai). A döntésfájl 93. sora igazolja a „mehetnek"-et. |
| DT-F241rb | OK | `adat/lapgen_sablonok.tsv` (`k3.miert.visszakereses`, `e2.ubs.*` ×3, `s9.usz.bevezeto.szo_nelkul`) | 5 sor, szövegük egyezik a döntésfájl 100. sorával. |
| DT-F241rc tanító ki | OK | `eszkozok/lapgen/`, `eszkozok/ellenoriz.py:2822` | `grep -E 'TANITO\|k3\.miert\.tanito'` a `eszkozok/lapgen`-en és a sablontáblán: 0 kódtalálat, csak a `teszt_kizart` hibás-alak próbasora. A KIRALY-001 két sora (1Móz 14:22, 14:23) `scope=manual`, ezért az új besoroló megáll rajtuk. A döntésfájl 107-108. sora egyezik. |
| `s5.hid.tobbi` javítás | OK (kód); NEM ELLENŐRIZHETŐ (lap) | `megjelenites/md/lxx.py:44-47` | A sor törölve, hívója nincs (`grep "s5\.hid\.tobbi'"` → 0). `teszt_lxx.HidTobbi` OK. A két lap tényleges sorát nem generáltam. |
| Hippolütosz: az író védése | OK (működés) | `megjelenites/md/iro.py:131-158,197` | `teszt_szoveg.py ProvenienciaEsIro`: 5 teszt OK. A tartományok folytonosak, szöveg nem vész el. |
| Hippolütosz: „HCF-műcím" | ELTÉRÉS (A1) | `f38b1261` üzenete, `iro.py:132-133`, `teszt_szoveg.py` docstring; `adat/visszhang_tanuk.tsv:19` | A sor `forras` mezője `chain_lineage`, nem `hcf`. A `konkordancia/Tanu_atyak_mu.tsv` 29 csillagos címe mind Origen of Alexandria; `grep -i -c 'contra gaium'` → 0, `grep -c 'Apologia'` → 0. A „forrás alakja" állítás erre a címre a repóból nem igazolható. |
| Hippolütosz: a csillag látható marad | ELTÉRÉS (döntést kér) | `iro.py:131`, döntésfájl 104. sor | A kimenet `*Capita contra Gaium (Apologia)\**`: CommonMark szerint dőlt cím, a végén betű szerinti `*`. A tünet („az olvasónak egy `*` látszik") megmarad, csak a dőlt nem törik. A csillag forrásbeli jelentése nincs igazolva. |
| Hippolütosz: kódkörnyezet | ELTÉRÉS (alacsony, rejtett) | `iro.py:125-128` | A `_html_ben` csak a HTML-t zárja ki. A Mermaid-blokk feliratában (`iro.py:74-90`) és backtick-kódban a `\` betű szerint látszana. Mai előfordulást nem találtam (a `visszhang_tanuk.tsv`-ben ez az egy csillagos cím van). |
| A jelentés állításai a HEAD-en | ELTÉRÉS (közepes) | `naplok/F241r_jelentes.md:3,5,13,50,73-82,92` | Részletek a táblázat alatt, 1. tétel. |
| Árva import | ELTÉRÉS (alacsony) | `eszkozok/lapgen/szamitas/dontesi_ut.py:12` | `grep -n 'elofordulas_be'` a fájlban: egyetlen találat, maga az import (a `mondattal_e` törlése után maradt). A generált `TERKEP.md` is hordozza. |
| Tesztek gyengítése | OK | `tesztek/teszt_dontesi_ut.py:251`, `eszkozok/teszt_szerep_kizart.py:85,272` | Egy törölt teszt helyén `test_a_hordozo_elotagjai` áll, az ismeretlen előtag megállása megmarad (szűkített enummal). A `teszt_szerep_kizart` két elvárása a mai adatot követi: `jeloltek.tsv`-ben „nem a JHVH" 0 sor, „nem az Úr neve" 14 sor. A fájl 33 tesztje OK. |
| Brief határa | OK | `git diff --numstat origin/main...HEAD` | 37 fájl; adat csak `adat/lapgen_sablonok.tsv`. `jeloltek.tsv`, `elofordulasok.tsv`, `visszhang_tanuk.tsv`, `lexikon/`, `generalt_proba/`, `CLAUDE.md`, `MUNKAMENET.md`, `IRANY.md` érintetlen. Határon túli a `teszt_szerep_kizart` javítása (`01e684ef`), a döntésfájl 92. sora engedi. |
| Néma hiánykitöltés | OK | `vizsgalt.py:125-136,211,230`, `md/kizart.py:66,88` | Hiányzó ablak, korpusz, szócsoport, ismeretlen fajta vagy jegyzetfajta megállást ad, nem alapértéket. A TEREMT-002 korpuszát a kód nem találgatja a Strong előtagjából. |
| Generált fájl kézzel | NEM ELLENŐRIZHETŐ | `eszkozok/lapgen/TERKEP.md`, `adat/SEMA.md:3271` | A térkép számai a diffel összeférnek (1003 → 1043 kulcs = +41 −1; a csoportonkénti növekmény összege 40). Bájtegyezést a generátorral nem mértem (E46, E37 a CI-é). |
| TSV-írás `csv`-vel | OK | `git diff origin/main...HEAD -- '*.py' \| grep -E 'import csv\|csv\.'` | 0 találat; a `naplok/F241r_meres_besorolo.py` `split('\t')`-vel olvas, nem ír. |
| Helyőrzők (E26) | OK | `dontesek/uj/218c-f241r-jeloles-port.md` | A diff új sorai közt végleges szám csak a DT1028, az a main-en él. Csupasz `DT-F241r` 0 találat. | <!-- szamkiosztas-kihagy -->
| A1 | ELTÉRÉS | — | A „HCF-műcím" tétel, fent. |
| A2 | OK | `naplok/F241r_jelentes.md:69` | A „nyitott tartalmi kérdés nincs" a döntésfájl 100-112. sorával egyezik. `NYITOTT_FELADATOK.md`-t a diff nem érinti. |
| A3 | OK | `adat/lapgen_sablonok.tsv` (`e2.jelentes.*`, `e2.jegyzet.*`, `d14.nev.*`) | A három új kapcsolatfajta mondata kimondja: „a motívum jellegzetes szava nélkül". |
| A4 | OK (nem érintett) | — | A diffben nincs Remez- vagy Sod-szöveg. |
| A5 | OK | `megjelenites/md/kizart.py`, sablontábla | Az új generátor nevesített tanítót nem jelenít meg. A név csak a `teszt_kizart` próbasorában áll, az adatsor szó szerinti másaként. |
| A6 | NEM ELLENŐRIZHETŐ | — | A fejre nincs CI-kimenet. |
| 3. CI a fejre | NEM ELLENŐRIZHETŐ | — | `gh run list --commit 54b2c701…` → `[]`. Az ág utolsó `ellenorzes` futása `bb29086c`-re szól, `conclusion: skipped` (47284229410). |
| Mérce: 3 kész lap, tesztsor | NEM ELLENŐRIZHETŐ | `naplok/F241r_jelentes.md:71-88` | A rögzített mérés `b7e8fd87`-re szól. Azóta négy kódot érintő commit jött (`10a17da1`, `f38b1261`, `bb29086c`, `54b2c701`: 12 fájl, +102/−42); a HEAD-re mérés nincs a repóban. |
| Lista 1: törölt sorok | OK | sablontábla, kód | Sablon: −1 (`s5.hid.tobbi`). Teszt: −1, pótolva. Megállás kivéve 3 helyen: `scan…TSK` „nincs leképezve", a `horgonnyal` `JeloltHiba`, az LXX „nincs görög szava" `BemenetHiba`. A B03 ismeretlen előtag hibája szűkült, nem szűnt meg. |
| Lista 2: lefedettség | OK | `adat/jeloltek.tsv` | 599 vizsgált sor = 581 besorolt + 18 ismert eltérés. Motívumközi, `jelolt.py` és általános `scope=` ágra ma 0 sor jut, ezek csak mesterséges próbasoron mértek. |
| Lista 3: a „nulla-diff" hatóköre | OK, megjegyzéssel | — | A repón kívüli `lexikon2` kimenetre vonatkozik, `b7e8fd87`-en, a `ts=b:` jelölő nélkül. Nem vonatkozik a repó `lexikon/` lapjaira (régi generátor, 0 fájl a diffben), a HEAD-re és a parkoló motívumokra. |
| Lista 4: sorszám-változás | ELTÉRÉS (az 1. tétel része) | `adat/lapgen_sablonok.tsv` | Δ = +40 (+41, −1), minden más `adat/` és `konkordancia/` `.tsv` Δ = 0. Saját bontás: 30 „mehetnek", 5 integrátori (DT-F241rb), 6 `dontes='-'` technikai sor (5 `s5.hid.nincs_gorog.*`, `k3.miert.rokon.csoport`), −1 `s5.hid.tobbi`. A jelentés bontása 37 + 5 − 1 = 41, a `k3.miert.tanito` kivétele nincs benne. A „37 jóváhagyott" 6 nem jóváhagyási sort is számol. |
| Lista 5: ⛔ pontok | OK | — | Parkoló adat nem javult, jóváhagyatlan új mondat nincs, a tanítói ág kint van, merge nem történt. |
| Diéta 3: tesztek | részben | — | Futott, mind OK: `Szabaly51` (5), `RegiAgak` (5), `NincsGorog` + `HidTobbi` (5), `ProvenienciaEsIro` (5), `HorgonnyalIllesztett` (1), `HordozoMondatok` + `test_a_hordozo_elotagjai` (4), `teszt_szerep_kizart` (33). Nem futott: `teszt_futtat.py --diff`, a `teszt_s9_hatastortenet` új tesztje (lapmodellt épít), a teljes lapgen-tesztsor. |

**Az eltérések súlyossági sorrendben**

1. **A `naplok/F241r_jelentes.md` a HEAD-en elavult, több állítása már nem igaz.**
   - 3. sor: „utána 16 bukik, mind a TEREMT-002". A HEAD-en 18 bukik, a KIRALY-001 két sorával.
   - 3. sor és a Mérce táblája: „2 sort változtat", TEREMT-001 „0". Az `f38b1261` saját üzenete szerint a TEREMT-001 TUDOMANYOS 1111. sora is változik.
   - 13. és 50. sor a nevesített tanítót portoltként említi.
   - 5. sor: a döntések közt nincs DT-F241rc, a gazdák közt nincs a 20.
   - 92. sor: a Code-review szakasz helyőrző; a leletek sorsa csak az `54b2c701` üzenetében áll.
   - A mérce `b7e8fd87`-re szól; az „új mérés" nincs a repóban.
   - A sablonsorok bontása 41-et ad a tényleges +40 helyett.
2. **A Hippolütosz-javítás után a csillag az olvasónak továbbra is látszik.** A védés a dőltet menti meg, a cím végén betű szerinti `*` marad. Döntés kell: marad így, vagy a műcím csillaga lekerül (forrásadat vagy megjelenítés).
3. **„HCF-műcím" téves megnevezés** a commitüzenetben, az `iro.py` docstringjében és a tesztben: a sor Chain Lineage-eredetű, a 29 csillagos HCF-cím mind Órigenészé.
4. **Az `_idezet_vedve` nem zárja ki a kódkörnyezetet** (Mermaid-blokk, backtick). Ma nincs érintett sor.
5. **`s5.hid.nincs_gorog`: versszám „hely" megnevezéssel.** Ma nincs érintett sor.
6. **Árva import:** `eszkozok/lapgen/szamitas/dontesi_ut.py:12`.

A HEAD 5 committal le van maradva az `origin/main` (`10be6f05`) mögött; a két oldal közös fájlt nem érint (`comm -12` üres).

*A gazda 20 megjegyzése: a fenti jelentés szó szerint áll; egyetlen gépi jelölés került bele, a „Helyőrzők (E26)” sor végére egy HTML-megjegyzés (`<!-- szamkiosztas-kihagy -->`), mert a helyőrző-átíró (F244) a sor `DT-F241r` idézetét `DT1028`-ra írta volna, és ez hamis mondatot adna. A brieffájl hiányában a körszámláló (`[elteres_kor k/2]`) itt áll: [elteres_kor 0/2], az 1. kör egyeztetésre vár.*

### Javítókör — besorolási javaslat (kör: 1 / 2; `feladatok.py szint 241` → teljes, K = 2; egyeztetésre vár)

| tétel | kategória | indok |
|---|---|---|
| 1. A jelentés elavult a HEAD-en | `mechanikus` | Tényállítások frissítése a HEAD mérése szerint: 18 ismert eltérés (KIRALY-001 is), a 3 lapon 3 szándékolt sor (a Hippolütosz-sorral), a tanító említései, DT-F241rc, gazda 20, a Code-review szakasz, mérés a HEAD-re (main ↔ HEAD, 3 lap), a sablonsorok bontása (+41 −1 = +40; 30 + 5 + 6 technikai; a `k3.miert.tanito` −1 a DT-F241rc-ben). |
| 2. A Hippolütosz-cím csillaga látható marad | `tartalmi` | Mi kerül a lapra: a `mu` „Capita contra Gaium (Apologia)*” záró csillagának jelentését a repó nem rögzíti (Chain Lineage / BiblIndex). Opciók: (a) marad, a forrás alakjában (ma: dőlt cím, utána betű szerinti `*`); (b) adat: a `mu` olvasói alakja csillag nélkül (SEMA 2.57, D44 (2): szerkesztői döntés, a proveniencia a forrás alakjára szól); (c) megjelenítés: a BiblIndex-cím záró csillaga nem jelenik meg. Javaslat: (b), mert a megmagyarázatlan jel az olvasónak hiba. Az író csillag-védése marad, mint általános védelem. |
| 3. „HCF-műcím” téves megnevezés | `mechanikus` | Az `iro.py` docstringje és a `teszt_szoveg` docstringje javul („a Chain Lineage / BiblIndex műcím záró csillaga”); a pusholt `f38b1261` üzenete nem írható át, a helyesbítés a jelentésbe kerül. |
| 4. Kódkörnyezet (Mermaid, backtick) | `mechanikus` | A `_html_ben` mellé a nyitott backtick-kódspan felismerése, tesztje; a Mermaid-feliratba ma csak igehely (`s7.hely`) kerül, ezt egy sor megjegyzés rögzíti az `iro.py`-ban. |
| 5. `s5.hid.nincs_gorog`: versszám „hely” néven | `tartalmi` | A mondat a régi `olvasoi_kovetkeztetes.lxx` szövege betűre, a DT-F241ra jóváhagyta; átírása új jóváhagyás. Ma 0 érintett sor. Javaslat: marad, egy sor feljegyzés a jelentésben (új jóváhagyás akkor, ha egy görög szó nélküli motívumon többverses ószövetségi sor lesz). |
| 6. Árva import (`szamitas/dontesi_ut.py:12`) | `mechanikus` | Az `elofordulas_be` import ki, `lapgen_terkep.py --ir`. |

### Javítókör 1 — végrehajtás (gazda 21)

*scope=F241r javítókör 1, gazda 21 (`claude-opus-5-5`, kért: Opus, high; egyezett) | forras=a besorolás: VPS `~/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md`, „gazda 20 záró, gazda 21; az 1. ellenőrzés besorolása” (md5 68e37ef4…, a 2. tétel döntésével db196ca4…, az integrátor-cserével 48752b62…) | ts=2026-12-04*

| tétel | kategória | commit | mi történt |
|---|---|---|---|
| 1. A jelentés elavult | `mechanikus` | (ez a commit) | Mért lelet, fejléc (DT-F241rc, DT-F241rd, gazda 20–21), a tanító említései, a `69d7eed8` sora, a sablonsor-bontás, mérés a HEAD-re (fent, „Mérce”). A Code-review szakasz a gazda 20-é, kitöltve. |
| 2. A Hippolütosz-cím csillaga | `tartalmi` → **(b)** | `0d7e334d` (DT-F241rd), `1d439585` (adat) | A szerkesztő, 2026-12-04, szó szerint: „Igen, mindkettő”. Az `adat/visszhang_tanuk.tsv` 19. sorának `mu` mezője „Capita contra Gaium (Apologia)”; a `proveniencia` és az `ellenorzes` a forrás alakjára szól (SEMA 2.57). Az író csillag-védése általános védelemként marad. |
| 3. „HCF-műcím” | `mechanikus` | `1ac03418` | Az `iro.py` és a `teszt_szoveg` docstringje: „Chain Lineage / BiblIndex műcím”, „az adatsor alakja”. **Helyesbítés:** a pusholt `f38b1261` üzenetének „HCF-műcím” megnevezése téves; a sor `forras` mezője `chain_lineage`. |
| 4. Kódkörnyezet | `mechanikus` | `fb91fd2e` | `_kodspanban` (CommonMark-kódspan) a `_html_ben` mellett; teszt a `teszt_szoveg.ProvenienciaEsIro`-ban. A Mermaid-feliratba ma csak igehely és sablonnév kerül, ezt a docstring rögzíti. |
| 5. `s5.hid.nincs_gorog` „hely” | `tartalmi` → marad | — | **Feljegyzés:** a mondat versszámot „hely” néven mond; ma 0 érintett sor, a szöveg a DT-F241ra jóváhagyott (régi `olvasoi_kovetkeztetes.lxx`) szövege betűre. Új jóváhagyás akkor kell, ha görög szó nélküli motívumon többverses ószövetségi sor lesz (az integrátor). |
| 6. Árva import | `mechanikus` | `0b05084a` | Az `elofordulas_be` import ki, `lapgen_terkep.py --ir`. |

- **Elfogadási sor (a hash-mérce eltérése; döntés: DT-F241rd, a szerkesztő: „Igen, mindkettő”):** TEREMT-001 TUDOMANYOS 1111. sor (9. szakasz, ókori értelmezők, Jel 20:3): régi „Hippolütosz, `*Capita contra Gaium (Apologia)**` · görög · 3. sz.” → új „Hippolütosz, `*Capita contra Gaium (Apologia)*` · görög · 3. sz.”. A hash-őr B39 (`adat/visszhang_tanuk.tsv`) eltérése ugyanez.
- **Talált hiba, az integrátorra vár:** a `eszkozok/visszhang/tanu_kinyer.py cl` újrafuttatása a sort a Chain Lineage-válasz alakjára írná vissza (`'mu': mu.replace('[BiblIndex] ', '')`, a csillaggal), a DT-F241rd-t némán visszacsinálva. A javítás a kinyerőé (a kör határán túl): javaslat, hogy az olvasói alakot a SPEC adhassa (mint a `tanu_nev`-et), vagy a `cl` álljon meg, ha a meglévő sor `mu`-ja eltér.
- A körszámláló: [elteres_kor 1/2]; a 2. ellenőrzés: TISZTA (lent).

## Független ellenőrzés — 2. ellenőrzés

TISZTA

**Brief:** nincs külön brieffájl; a javítókör alapja a `naplok/F241r_jelentes.md` „Független ellenőrzés — 1. ellenőrzés” szakasza (benne a „Javítókör — besorolási javaslat”), az integrátor döntésfájlja (`/home/biblialex/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md`, 114–118. sor, md5 `48752b62…`, elolvastam) és a `dontesek/uj/218c-f241r-jeloles-port.md` DT-F241rd sora. **Tartomány:** `58294cf2..784868f2`; a kör saját commitjai: `0b05084a`, `1ac03418`, `fb91fd2e`, `0d7e334d`, `1d439585`, `784868f2`. A `f07209c8` merge a main `10be6f05` állapotát húzza be, azt nem vizsgáltam. **Szint:** `teljes` (`python eszkozok/feladatok.py szint 241` → `SZINT #241 teljes 2 kör`).

Módszer: a teljes fájlban keresést `git diff <üres fa> HEAD -- <fájl> | grep …` alakban futtattam (üres fa: `4b825dc6…`). Lapot nem generáltam; a teljes lapgen-tesztsort, a `push_elott.py`-t és a `teszt_futtat.py`-t nem futtattam (a hívó tiltása). A munkafa a futások után tiszta (`git status --short` üres).

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Tényleges: Fable 5.2 (`claude-fable-5-2`); kért: `model: fable`. Egyezik. |
| 0. `modell` mezők | NEM ELLENŐRIZHETŐ | `adat/visszhang_tanuk.tsv:19` | A kör adattáblába nem ír `modell` mezőt (a módosított sor `gepi`, a mezője üres, változatlan). A hat saját commit trailere „Claude Opus 5.5” (`git log --no-merges --format='%h … %(trailers:key=Co-Authored-By…)' 58294cf2..784868f2`), a jelentés 194. sora `claude-opus-5-5`-öt ír. A végző session tényleges modelljét nem tudom igazolni. |
| 1. tétel: a jelentés a HEAD-en (`mechanikus`) | OK | `naplok/F241r_jelentes.md:3,5,13,18,50,69,90,91` | `git diff 58294cf2..784868f2 -- naplok/F241r_jelentes.md`: +25/−6. Az 1. ellenőrzés hét kifogása mind javítva: 18 ismert eltérés a KIRALY-001-gyel, 3 szándékolt sor, a tanító említései, DT-F241rc/rd és gazda 20–21 a fejlécben, Code-review kitöltve, mérés a HEAD-re, sablonbontás. A `784868f2` csak a jelentést írja (`git diff --stat f07209c8..784868f2`: 1 fájl), így az `f07209c8`-ra mért érték a HEAD kódjára és adatára áll. |
| 1. tétel: „18 bukik” | OK | `eszkozok/ellenoriz.py:2825-2830` | `~/py311/bin/python eszkozok/ellenoriz.py` (kilépés 0): „51. … JELENTÉS (18)”, összesítő „RENDBEN: 35, SÉRTÉS: 0, KÉZI: 2, JELENTÉS: 16”. A `BESOROLAS_ISMERT_ELTERES` 16 TEREMT-002 és 2 KIRALY-001 kulcs. Az `adat/jeloltek.tsv` a tartományban nem változik. |
| 1. tétel: sablonsor-bontás | OK | `adat/lapgen_sablonok.tsv` | `git diff --numstat origin/main...HEAD -- adat/lapgen_sablonok.tsv` → `41 1`. A + sorok `dontes` szerint: 12 + 18 „mehetnek”, 5 integrátori (DT-F241rb), 6 `-`; a − sor `s5.hid.tobbi`. A `69d7eed8` +37 sora: 13 + 18 „mehetnek” (benne 1 `k3.miert.tanito`) és 6 `-`, a jelentés 18. sora szerint. |
| 1. tétel: 3 lap, main ↔ HEAD, 3 eltérő sor | NEM ELLENŐRIZHETŐ | `naplok/F241r_jelentes.md:3,90` | Nem mértem (a hívó engedte). Összefér a diffel: a main-en nincs csillag-védés (`**`), a HEAD-en a `mu` csillag nélküli (`*…*`). A 6 859 sor a Mérce-tábla összege. |
| 1. tétel: lapgen-tesztsor a HEAD-en | NEM ELLENŐRIZHETŐ | `naplok/F241r_jelentes.md:3,89` | A „nincs új bukás” az `54b2c701` futása, a jelentés így is nevezi meg. Azóta kód változott (`git diff --stat 54b2c701..58294cf2 -- '*.py'`: `ellenoriz.py`, `teszt_szoveg.py`; a körben `iro.py`, `dontesi_ut.py`, `teszt_szoveg.py`) és egy adatsor. A teljes tesztsor a HEAD-en nincs mérve a repóban. |
| 1. tétel: hash-őr B39 | NEM ELLENŐRIZHETŐ | `naplok/F241r_jelentes.md:205` | A `hash_or_kapu.py` nincs a megengedett parancsaim között. |
| 2. tétel: Hippolütosz-csillag, (b) | OK | `adat/visszhang_tanuk.tsv:19`, `dontesek/uj/218c-f241r-jeloles-port.md:4` | `git diff 58294cf2..784868f2 -- adat/visszhang_tanuk.tsv`: 1 sor, csak a `mu` mező változik (`…(Apologia)*` → `…(Apologia)`). A döntéssor (`0d7e334d`) megelőzi az adatot (`1d439585`). A SEMA 2.57 `mu` sora engedi a szerkesztői döntéssel olvasói alakot. A DT-F241rd szövege egyezik a döntésfájl 118. sorával. |
| 2. tétel: a szerkesztő szava | NEM ELLENŐRIZHETŐ | döntésfájl 118. sor | Az „Igen, mindkettő” a döntésfájlban és a döntéssorban azonosan áll; az eredeti üzenetet nem látom. A (b) és a (c) közti választás a döntésfájl szerint rögzített. |
| 2. tétel: mellékhatás a commitolt lapokon | OK | `lexikon/`, `generalt_proba/`, `nyilt_mag/` | `git diff <üres fa> HEAD -- lexikon generalt_proba nyilt_mag generalt \| grep 'Capita contra Gaium'` → 0 találat. A régi generátor lapjai és a nyílt mag nem hordozzák a sort, kézi lapszerkesztés nincs a diffben. |
| 2. tétel: a kinyerő visszaírná | OK (a jelentés állítása igaz; nyitva, az integrátorra vár) | `eszkozok/visszhang/tanu_kinyer.py` (`cl`, `kulcs`) | A `cl` `'mu': mu.replace('[BiblIndex] ', '')`-t ír, a kulcs (`motivum`, `igehely`, `hagyomany`, `tanu`, `forras`) a `mu`-t nem tartalmazza. Újrafuttatás tehát a meglévő sort írná felül a csillagos alakkal. Gépi kapu nincs rá; `nyitott/uj/` tétel sincs (`git diff --numstat <üres fa> HEAD -- 'nyitott/uj/*'` üres), a tétel csak a jelentés 206. sorában él. |
| 3. tétel: „HCF-műcím” (`mechanikus`) | OK | `eszkozok/lapgen/megjelenites/md/iro.py:142-143`, `tesztek/teszt_szoveg.py:189` | `git diff <üres fa> HEAD -- . ':!naplok' \| grep -c 'HCF-műcím'` → 0. A helyesbítés a jelentés 200. sorában áll; a sor `forras` mezője a diff szerint `chain_lineage`. |
| 4. tétel: kódspan (`mechanikus`) | OK | `iro.py:131-138,154` | A `_KODSPAN_RX` a CommonMark szabályát követi (azonos hosszú backtick-sorozat nyit és zár, páratlan nyitó betű szerinti). `cd eszkozok/lapgen/tesztek && ~/py311/bin/python -m unittest teszt_szoveg` → 20 teszt OK; `teszt_szoveg.ProvenienciaEsIro -v` → 5 OK, benne az új kódspan-eset (egy- és kétbacktickes span, utána újra védett csillag). |
| 4. tétel: Mermaid-megjegyzés | OK | `megjelenites/md/kapcsolatok.py`, `adat/lapgen_sablonok.tsv` `s7.hely` | A két Mermaid-felirat: `ny.s('s7.hely', hely=hely)` (paramétere `hely:igehely`) és `_nev(ny, _TIPUS, el.tipus)`. Idézet nem kerül bele, a docstring állítása áll. |
| 4. tétel: maradék rés | OK, megjegyzéssel | `iro.py:132` | A `\`` (visszaperrel védett backtick) Markdownban nem nyit kódspant, a minta annak venné; ekkor a csillag védetlen marad (a kör előtti viselkedés). Mai előfordulás nincs. |
| 5. tétel: `s5.hid.nincs_gorog` „hely” (marad) | OK | `naplok/F241r_jelentes.md:202` | A feljegyzés a jelentésben áll, a döntésfájl 116. sora szerint. A `git diff --numstat origin/main...HEAD -- adat/lapgen_sablonok.tsv` (`41 1`) bontása szerint a körben sablonsor nem változott. |
| 6. tétel: árva import (`mechanikus`) | OK | `eszkozok/lapgen/szamitas/dontesi_ut.py:12`, `eszkozok/lapgen/TERKEP.md:133` | `git diff <üres fa> HEAD -- …/dontesi_ut.py \| grep elofordulas` → egyetlen találat, a `bemenet.b03_elofordulasok` hívás. `python -m unittest teszt_dontesi_ut.HordozoMondatok` → 3 OK (a modul betölt). A térkép `imp` listájából a `bemenet/elofordulas` kikerült; E46: 0 találat. |
| DT-F241rd (D) | OK | `dontesek/uj/218c-f241r-jeloles-port.md:4` | Helyőrzővel áll, állapota ✅, opciói és forrása megvannak; E26: 0 találat. |
| DT-F241rd: a SEMA szövege | OK, megjegyzéssel | `adat/SEMA.md` 2.57, `mu` sor | A SEMA „olvasói (magyar) alak”-ot mond; az új `mu` latin cím csillag nélkül, nem magyar alak. Az eltérést a sor maga nem jelöli, csak a döntéssor. Az új generátor a `mu`-t forrásszövegként (`b.forrasszoveg('B39', 'mu', …)`) kezeli; ez a magyar címalakú sorokon (pl. Jeromos) a kör előtt is így volt. |
| A1 | OK | `iro.py`, `teszt_szoveg.py`, jelentés 200. sor | Az 1. ellenőrzés A1-eltérése („HCF-műcím”) megszűnt; a jelentés új állításai proveniencia-sorral vagy commit-hivatkozással állnak. |
| A2 | OK, megjegyzéssel | `naplok/F241r_jelentes.md:69,206` | A „nyitott tartalmi kérdés nincs” a döntésfájl 116–118. sorával egyezik. Nyitott technikai tétel egy van: a kinyerő (206. sor). A `NYITOTT_FELADATOK.md`-t a kör saját commitjai nem érintik. |
| A3 | OK (nem érintett) | — | A körben nincs párhuzam-címkézés; a `kapcsolat` mező változatlan. |
| A4 | OK (nem érintett) | — | A diffben nincs Remez- vagy Sod-szöveg. |
| A5 | OK | `adat/visszhang_tanuk.tsv:19` | A sor ókori tanú (Hippolütosz), nem nevesített tanító; a szerző, a kor, az URL és a proveniencia változatlan. |
| A6 | OK | — | A helyi futásban E12–E15: 0 találat. |
| 3. CI a fejre | NEM ELLENŐRIZHETŐ (CI); helyi futás OK | futás 47312359111 | `gh run view 47312359111 --json headSha,conclusion,jobs`: `headSha` = `784868f2…` (egyezik), `conclusion: skipped`, minden job `skipped`. Ezért magam futtattam: `PARDES_E28_CSAK=TEREMT-001 ~/py311/bin/python eszkozok/ellenorzes/futtat.py --valtozott <a kör 7 fájlja> --diff-alap 58294cf2 --diff-fej 784868f2 --esemeny push` → kilépés 0. HIBA nincs; JELENTÉS csak az E25 (2), E27 (45), E34 (13), egyik sem a kör fájljaira. E28: 0 találat, a TEREMT-001-re szűkítve (HAMART-001 kihagyva); E29, E37, E43, E46: 0. Az E16 a `push` esemény miatt nem értelmezett, a PR-címet nem mértem. |
| Lista 1: törölt sorok | OK | `git diff --numstat <c>^ <c>` commitonként | Kód: −1 import, −3 és −2 docstringsor (cserélve), −1 feltételsor (bővítve). Adat: −1 sor (cserélve, `mu`). Térkép: −1 (cserélve). Jelentés: −6 (mind átírt sor). Megállás vagy teszt nem törlődött. |
| Lista 2: lefedettség | OK | `adat/jeloltek.tsv` | Az 51. szabály: 599 vizsgált sor = 581 egyező + 18 ismert eltérés; a 18 kulcs a kódlistával egyezik. |
| Lista 3: a „nulla-diff” hatóköre | OK, megjegyzéssel | `naplok/F241r_jelentes.md:3,90` | A „3 sor, a többi 6 856 bájtra azonos” a repón kívüli `lexikon2` kimenetre szól, a main `10be6f05` és az `f07209c8` munkafája között, a `ts=b:` jelölő nélkül. Nem szól a repó `lexikon/` lapjaira (0 fájl a diffben), a parkoló motívumokra és a lapgen-tesztsorra. |
| Lista 4: sorszám-változás | OK | `git diff --numstat 58294cf2..784868f2 -- 'adat/*.tsv' 'konkordancia/*.tsv'` | A kör saját commitjai: `adat/visszhang_tanuk.tsv` +1/−1, Δ = 0. A main behúzásából: `adat/jegyzet_leltar_kivetelek.tsv` Δ = +3, `adat/szamkiosztas_naplo.tsv` Δ = +2. Minden más tábla Δ = 0; küszöb fölötti nincs. Az ág egésze a main-hez: `lapgen_sablonok.tsv` Δ = +40, bontása a jelentés 91. sorában. |
| Lista 5: ⛔ pontok | OK | döntésfájl 116–118. sor | A 2. tétel a döntés után javult; tételenként külön commit; a `s5.hid.nincs_gorog` szövege változatlan; generált lapot, `CLAUDE.md`-t, `MUNKAMENET.md`-t, `IRANY.md`-t a saját commitok nem érintenek; merge a main-be nem történt. |
| Diéta 3: tesztek | részben | — | Futott, mind OK: `teszt_szoveg` (20), `teszt_szoveg.ProvenienciaEsIro` (5), `teszt_dontesi_ut.HordozoMondatok` (3). Nem futott: `teszt_futtat.py --diff`, a teljes lapgen-tesztsor. |

ELTÉRÉS nincs. A nyitva maradt pontok súlyossági sorrendben:

1. **A lapgen-tesztsor a HEAD-en nincs mérve.** A „nincs új bukás” az `54b2c701` futásáé; azóta az író (`iro.py`), a `dontesi_ut.py` és egy adatsor változott, és a main is bejött. A merge előtti `push_elott.py` futás zárhatja le.
2. **A DT-F241rd-t semmi nem védi a kinyerőtől.** A `tanu_kinyer.py cl` újrafuttatása némán visszaírná a csillagot. A jelentés ezt jelzi és az integrátorra bízza, de `nyitott/uj/` tétel nincs róla.
3. **A CI a fejre `skipped`.** A helyi szabályfutás zöld, de az E28 csak a TEREMT-001-re futott, az E16 pedig nem (PR-cím nélkül).
4. **A 3 lap main ↔ HEAD mérése és a hash-őr B39 sora** a hívó méréseként áll, nem ismételtem meg.

*A gazda 21 megjegyzése a 2. ellenőrzés nyitott pontjaihoz: (1) a lapgen-tesztsor a HEAD-en is lefutott: `push_elott.py` (venv, `PARDES_DB=/home/biblialex/pardes/pardes.db`, `--pr-cim` a PR címével), fej `784868f2`, alap `10be6f05`, 39 változott fájl: 43 lépés RENDBEN, köztük „F251 lapgen-tesztsor: nincs új bukás” (1406 mp), az E1–E39, a hash-őr és a `test_szabalyok` (az E16 a PR-címmel); „0 HIBA: a push mehet.” (2) A kinyerő-kockázat (`tanu_kinyer.py cl`) az integrátorra vár. (3)–(4) a CI zöldje, ill. a fenti mérés.*

## Zárás

*scope=F241r, gazda 17–21 | forras=a fenti szakaszok | ts=2026-12-04*

- **Mi készült (DT1028):** a régi besoroló hiányzó ágai az új `vizsgalt._jeloles`-ben (a nevesített tanító nélkül, DT-F241rc), a `referencia:`/`idézet:`/`formula:` hordozó, a görög szó nélküli LXX-összevetés, a horgonnyal illesztett szakasz, az 51. szabály (új besoroló minden jelöltsoron, a régivel egyezően); 41 új sablonsor (DT-F241ra, DT-F241rb, 6 technikai) és 1 törölt; az `s5.hid` „..” hibája és a Hippolütosz-cím csillaga (DT-F241rd) javítva.
- **Mérés:** a 3 kész lap main ↔ HEAD: 3 szándékolt sor (elfogadási sorokkal), a többi 6 856 bájtra azonos; 51. szabály: 599 jelöltsorból 581 egyezik, 18 ismert eltérés (TEREMT-002 16, KIRALY-001 2).
- **Tesztek, kapuk:** `push_elott.py` a `784868f2`-n 0 HIBA; lapgen-tesztsor: nincs új bukás (6 ismert); `/code-review high`: 5 lelet, 4 javítva, 1 elvetve.
- **Ellenőrzés:** 1.: `ELTÉRÉS: 6 tétel` → javítókör 1 (4 mechanikus, 2 tartalmi: DT-F241rd, ill. marad); 2.: `TISZTA`.
- **Nyitott:** a `tanu_kinyer.py cl` újrafuttatása a csillagot visszaírná (az integrátorra vár); az `s5.hid.nincs_gorog` „hely” szava (új jóváhagyás többverses sornál); a TEREMT-002 16 sora (DT1028: adat, ismert eltérés).
- **PR:** #1010 (`claude/218c-f241r-jeloles-port`); merge a szerkesztő vagy az integrátor dolga, zöld CI után.
