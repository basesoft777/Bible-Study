# F241r — jelentés (218c: a jelölés-port, DT1028)

**Mért lelet:** a 3 kész lapon (HAMART-001, ISTENTISZT-001, TEREMT-001; TUDOMANYOS és KIZÁRÁSOK, 6 fájl, 6 859 sor) az ág a main-hez képest **2 sort** változtat, mindkettő a szándékolt (4) javítás (az 5. szakasz olvasói bekezdése: HAMART-001 „… nem állapítja meg. és 1 verset … nem párosít..”, ISTENTISZT-001 „… nincs görög megfelelője..”); a többi 6 857 sor bájtra azonos (a `ts=b:` bemenet-lenyomatot leszámítva). A teljes lapgen-tesztsor 529 tesztjéből 6 bukik, mind a 6 ismert (`adat/lapgen_ismert_bukasok.tsv`), új bukás 0. Az `adat/jeloltek.tsv` 599 elutasított vagy nyitott jelöltsorából az új besorolón előtte 38, utána 16 bukik, mind a TEREMT-002 proveniencia nélküli `scan H8414` sora (ismert eltérés, 51. szabály).

*Ág: `claude/218c-f241r-jeloles-port` · döntések: `dontesek/uj/218c-f241r-jeloles-port.md` (DT-F241ra, DT-F241rb) · átadók: `naplok/218C_F241R_ATADO_2026-12-03.md` (gazda 16 → 17), `naplok/218C_F241R_ATADO_GAZDA18_2026-12-03.md` (17 → 18), `naplok/218C_F241R_ATADO_GAZDA19_2026-12-03.md` (18 → 19) · az integrátor döntésfájlja: VPS `~/jegyzetek/218c/INTEGRATOR_DONTESEK_218c.md` („DT-F241r”, „gazda 17 záró, gazda 18”, „gazda 18 záró, gazda 19” és pontosítása). Gazdák: 17, 18, 19 (`claude-opus-5-5`, kért: Opus, high; mindhárom egyezett).*

## A kör (DT1028)

A szerkesztő döntése („igen igy, de szerintem ez a vps-en”, DT1028): csak a **generátor-oldali** bemenet-hiányok pótlódnak; a parkoló motívumok régi adata nem javul. Mérce: a 3 kész lap bájtra változatlan, a lapgen-tesztsorban nincs új bukás.

| commit | pont | tartalom |
|---|---|---|
| `3707f948` | (1) | `bemenet/vizsgalt._jeloles`: a régi `szerep_kizart.jeloles_oka` hiányzó ágai (motívumközi, Seol-ablak, visszakeresés, nevesített tanító, BDB, study/döntési fájl, rokon ±n, `jelolt.py <szakasz>`, általános `scope=`) és a `scan …; TSK …` aleset; a régi besoroló is megkapta a `jelolt.py` ágat (az integrátor döntése). |
| `f77e73f7` | (4) | `ellenoriz.py` 51. szabály: az új besoroló minden vizsgált jelöltsoron, a régivel egyezően. |
| `c803317c` | (2) | A B03 `referencia:`, `idézet:`, `formula:` hordozó-előtagja beolvasható (`ertekek.HordozoFajta`). |
| `5758367b` | (3B) | A kibontott, horgonnyal illesztett szótári szakasz jelölés nélkül áll (mint az összecsukott ágon). |
| `1e03e0c1` | (3A) | Az LXX-összevetés görög szó nélkül is lefut (`Osszevetes.nincs_gorog`, `s5.hid.nincs_gorog`). |
| `69d7eed8` | mondatok | 37 jóváhagyott sablonsor (DT-F241ra, a szerkesztő: „mehetnek”) és bekötésük. |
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
5. Kézi érték (a tanító neve, a hordozó célja) `proza()`-val, nem `idezet()`-tel.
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

A gazda 18 „A szerkesztőre vár” listájának mind a négy pontja eldőlt (az integrátor, „gazda 18 záró, gazda 19”), és a gazda 19 végrehajtotta (fent, 1–4.). Nyitott tartalmi kérdés nincs.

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

## Code-review

CODEREVIEW

## Független ellenőrzés — 1. ellenőrzés

FUGGETLEN

## Zárás

ZARAS
