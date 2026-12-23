# F205 — jelentés (IGESZAKASZ_ELOKESZITES)

*Végrehajtó: claude-opus-5-5 · ág: `claude/f205-igeszakasz-elokeszites` · 2026-11-12*

## 1. Felmérés (M0): a hat pont meglévő célhelye

Mérés: `origin/main` @ `d30c7787`, a táblák adatsorai a fejléc és a `#`-sorok nélkül
(`split('\t')`). A számok a mai állapotot írják le, nem becslések.

| Pont | Meglévő célhely az adatrétegben | Kulcs | Mai állapot | Mi hiányzik a tanulmány felől |
|---|---|---|---|---|
| 1. funkció | `elofordulasok.tsv` `funkcio` (SEMA 2.2) | `id` + `igehely` | 250 sorból 166-ban kitöltött | A tanulmány felől nincs út. A sor csak a `jeloltek.tsv` `elofordulas` jelöltjéből, döntéssel jön létre (3/2). |
| 2. negatív próba | `jeloltek.tsv` `indoklas` (SEMA 2.4: „csak a fölérendelt fogalmon keresztül tartozna ide”); a fölérendelt fogalom: `motivumok.tsv` | `id` + `igehely` + `jelolt_tipus` + `cel_id` | 812 jelölt-sor: 805 `elofordulas`, 7 `motivumkozi` | Nincs külön mező: a próba az `indoklas` prózájában áll. Ez elég, ha a blokk a próbát olvasói mondatban adja. |
| 3. jelentéspont | `bdb_vers_jelentes.tsv` (2.29, 162 053 sor), `thayer_vers_jelentes.tsv` (2.35, 64 431 sor), `bdb_jp_sefaria.tsv` (2.29.1), `JELENTESPONT_KEZI` | `strong` + vers | a szótár olvasata, gépi | **A mi olvasatunknak nincs helye.** A `JELENTESPONT_KEZI` csak a BDB félreolvasását javítja (brief K5). |
| 4. vita | `vitatott_forrasok.tsv` (2.58) + a motívumforrás „Vitatott pontok” prózája | `motivum` + `pont` | 3 sor | Motívumhoz és ponthoz kötött, nem igehelyhez. Versre vonatkozó vita-jelöltnek nincs helye. |
| 5. visszhang | `visszhang_tanuk.tsv` (2.57) és `visszhang_megfelelok.tsv` (2.53) | tanú: `motivum` + `igehely` + `hagyomany` + `tanu` + `forras`; megfelelő: `motivum` + `strong` + `igehely` + `forras` | 10 tanú-sor, 133 megfelelő-sor | Motívumhoz kötött. A tanulmányban talált tanúnak nincs jelölt-alakja; ma a kinyerő (`tanu_kinyer.py`) keresésből ír. |
| 6. versszámozás | `konkordancia/Karoli_versmegfeleltetes.tsv` (+ `_javitas`), a `pardes.db` `lxx_versszam` táblája (2.26), `f22/versosszevonas.tsv`, a TAHOT Károli-kulcsa | Károli-igehely | l. lent | Gépi. Kézi rögzítés csak az ÚSZ-ben kell. |

### 1.1 Versszámozás: mennyi derül ki gépileg

- **Károli ↔ KJV ↔ MT:** a `Karoli_versmegfeleltetes.tsv` 23 195 sora az ÓSZ-t és a Sirákot fedi.
  - 1 420 sorban a KJV-vers eltér a Károli-verstől.
  - 200 sorban az MT-vers ki van töltve, és eltér a Károli-verstől.
  - Osztályonként: `KJV` 21 005, `MT` 1 707, `KEZI` 483.
  - A javítótábla 373 sora felülírja a fő tábla sorait (F117).
- **Károli ↔ LXX:** a `pardes.db` `lxx_versszam` táblájában minden ÓSZ Károli-versnek van sora. Ahol nincs `LXX_OS`-sor, ott `forras=nincs` áll, kitöltés nélkül (2.26). A térkép nem forrás (DT-F92b).
- **Összevont versek:** az `f22/versosszevonas.tsv` 12 sora; a TAHOT mindkét versét a közös Károli-kulcson tartja (F85).
- **ÚSZ:** a Károli ↔ NA/TAGNT versbeosztásnak **nincs megfeleltető táblája**. Ott a blokk pontja kézi (`scope=manual`), vagy `üres`.

**Következmény:** az ÓSZ-ben a 6. pont gépileg kiolvasható, ezért a kinyerő az `ADAT-HIV` mintájára csak ellenőrzi (SEMA 3.10.7 4.). A tanulmányíró a blokkba a lekérdezés proveniencia-sorát másolja. Ha a blokk állítása eltér a lekérdezéstől, az a jelentésben ELTÉR-sor, nem jelölt. Jelölt-sor csak ott keletkezik, ahol a gép nem tud (ÚSZ), vagy ahol a tanulmány a táblát vitatja.

### 1.2 Amit a séma-javaslat nem kerülhet meg

1. **A `jeloltek.tsv` `id` mezője kötelező motívum-ID.** A jelentéspont, a vita és a versszámozás motívumtól független (K2), és a blokk fejlécében `motivum: új` is állhat. Az ilyen sorhoz nincs ID.
2. **A kulcs nem bírja a többszörös pontot.** A mai kulcs `id` + `igehely` + `jelolt_tipus` + `cel_id`.
   - Egy versben több Strong-nak lehet jelentéspontja.
   - Egy versnek több visszhang-tanúja lehet.
   - Egy versre több vita vonatkozhat.

   Ezeket a mai kulcs nem különbözteti meg. Tárgymező kell, vagy más kulcs.
3. **A `jeloltek.tsv`-t 70 eszköz olvassa** (`grep -l jeloltek.tsv eszkozok/**/*.py`). A beolvasás szótár-alapú (`sor.get(...)`), de az új oszlop hatását eszközönként meg kell nézni. A meglévő 812 sor bájtra változatlansága (brief M5) csak úgy tartható, ha a régi sorok a záró üres mezőt sem kapják meg.

### 1.3 Indítás és ütközések

- A felhasználó 2026-11-12-én előrehozta az indítást. A HAMART-001 kiadása (PR #696) ekkor még nyitott.
- A brief v2-je a #702-vel került a main-re. A #706 lezárta az F200 és az F206 fejlécét, és ideiglenesen kivette a `proza_allitas.py`-t az F205 `ir`-jéből.
- Az M0 1. lépése (az `ir` visszabővítése az öt fájllal és a két `proza_allitas` fájllal) a `feladatok.py ellenoriz`-ben függési kört ad: #74 ↔ #121 ↔ #123 ↔ #125 ↔ #156 ↔ #157 ↔ #178 ↔ #179 ↔ #190 ↔ #193 ↔ #205. A kört a #205 élei zárják:
  - #125 ↔ #205 a 2. sablonon (kétirányú, a mag);
  - #205 → #178 a 9. sablonon;
  - #156 → #205 az `ellenoriz.py`-n.

  Jelezve az orkesztrátornak (⛔).
- A #699 az `adat/SEMA.md`-t, az `eszkozok/ellenoriz.py`-t és az `adat/jeloltek.tsv`-t írja. Az orkesztrátor döntése: az M3–M5 a #699 merge-e után, behozott main-nel készül.

## 2. M1–M2 (2026-11-12)

- **M1** (F205.1): a `sablonok/2_PaRDeS_bovitett_sablon.md` 4/b. pontja (v23). A blokk-alak: `<!-- IGEHELY-BLOKK: [igehely] | motivum: [ID | új | —] | gerinc: [gerinc_elem | —] -->` … `<!-- IGEHELY-BLOKK-VÉGE -->`; a hat pont `- **[pont]:**` sorokban, mezőelválasztó ` · `, proveniencia szögletes zárójelben; `üres — [ok]`. A minta a HAMART-001 1Móz 8:21-es sorából, a repó adatával: `bdb_vers_jelentes.tsv` (H7043, `s.br.aa`, pont nélkül), `visszhang_tanuk.tsv` (Szent Ambrus), `Karoli_versmegfeleltetes.tsv` + `LXX_OS/genesis.tsv` (8:21 mindhárom számozásban). A vita pontja `üres`, mert a HAMART-001 „Az 1Móz 8:21 hatóköre” pontjának nincs nevesített képviselője (a `vitatott_forrasok.tsv` hiány-sora) — a minta így az `üres` szabályt is mutatja.
- **M2** (F205.2): a `MUNKAMENET.md` A-szakasza: A2b, A2c, A4b, A4c, A4d. A még nem létező eszköz `F8 — nincs eszköz` (a fájl szabálya); az A2c az M4-gyel létező parancsot kapott.

## 3. M4 — szakasz-fordítás (2026-11-12)

`eszkozok/szakasz_forditas.py` (+ `teszt_szakasz_forditas.py`, 15 teszt). Új fordítómotor nincs, a meglévő állapot-szabályokat importálja:
- BDB: `bdb_jelolt/szakasz_bemenet` (szakaszok, `strong_magyar_sorok`) és a `thayer_jelolt/szolista.allapot` lefedés-szabálya; a nem `elavult` `teljes` sor érvényes (a 13. szabály a lefedést csak a szakaszsorral bíró Strongon méri); a másodlagos Strong a `BDB_strong_alias.tsv` szerinti szócikk-Strongon.
- Thayer: `thayer_jelolt/szolista.allapot` (az M3 szólistájáé).
- TBESG rövid glossza: `glossza_lexikon_forditas.tovabbi_forras` (a 13. szabályé), `forras_hash`-összevetéssel.

**Ellenőrzés a mért alapvonalon.** Az F182.17 szerint a HAMART-001 Strongjai mind érvényes fordítással állnak. Az eszköz ugyanezt adja: az 1Móz 8:20-22 szakaszon 0 fordítandó (37 BDB-Strong kész, 1 a BDB-n kívül: H5668; 13 nyelvtani kihagyva); a G1944, G2671, G5356 a Thayer- és a TBESG-láncban kész.

**Próba egy meglévő szakaszon (G6): Gal 3:10-14** (5 vers, 49 Strong, 15 nyelvtani kihagyva). Fordítandó: Thayer 18 Strong (8 `hianyos`, 10 `hianyzik`; 111 hiányzó szakasz, 51 141 forráskarakter), TBESG 28 rövid glossza (225 karakter), BDB 0. A láncok saját száraz futása a kiadott bemeneten, repón kívüli munkamappával, hálózat nélkül:
- `thayer_api_koteg.py szaraz --adag 9205 --strongok …`: 18 Strong, 25 kérés, forrás 140 546 karakter (a lánc a Strong **összes** szakaszát küldi, nem csak a hiányzókat), becslés 3,77 USD Batch-áron (első kör 2,28 + javító kör 1,48; `manual`);
- `glossza_api_koteg.py szaraz --lista …`: 28 egység, 2 kérés, 0,056 USD (`manual`, mérés nélkül).

Fordítás és API-hívás nem futott; a repóban fájl nem keletkezett (teszt: `test_repo_erintetlen`).

**Rés, nyitott tétel:** a `bdb_api_koteg.py`-nak nincs Strong-listás bemenete (az adagot a sorrend-fájl adja), ezért a BDB-listát kézzel kell az adagba venni. A TBESH héber glossza (`glosszak_heber_hu.tsv`) nem része a három láncnak, és a brief sem kérte.

## 4. M6 — mérési alapvonal: a cikkek soronkénti késői leletei (TK1.1, 2026-12-23)

**Mért lelet: a hat lektorált cikk 200 mai igehely-sorára a naplók 307 lelet–sor párt adnak (1,5 soronként); a 157 lektori tételből 65 egyetlen mai sort sem nevez meg. Három cikknél (HODIT-001, KIRALY-001, MENNY-001) egyetlen ponton sincs mérés.**

*Végrehajtó: felhős mérő-session, a modell a commit `Co-Authored-By` sorában · ág: `claude/youthful-meitner-8cb96x` · mérés: `naplok/F205_meres/alapvonal.py` (scope=9 cikk | forras=a `leletek.tsv` `forras` oszlopa | ts=2026-12-23) · alap: `origin/main` @ `ad08275`.*

### 4.1 Mit számol

- **Egység:** az igehely-sor, a mai `adat/elofordulasok.tsv` szerint. A lelet arra a sorra esik, amelynek versét a szövege megnevezi. Az összehasonlításul hozott hely is számít, ezért a szám a „sorra eső” leletek **felső korlátja**. Egy lelet több sorra is eshet.
- **Pontok:** a brief M6 hat pontja. A határ kétfelé válik: kérdés (a határ-ellenőr K-tételei) és változás (ki- vagy bekerült sor).
- **Források:** a lektori listák, a `HATAR_*` naplók, valamint a menetnaplók és a `DONTESEK.md` kézzel kiolvasott tételei (`kezi_tetelek.tsv`; a szkript ellenőrzi, hogy az idézett részlet a forrásban áll). A sorszámozott tételek száma minden naplónál egyezik a napló saját összesítésével.
- **Próba:** 22 véletlen tétel (mag: 205) hozzárendelését kézzel összevetettem a szöveggel: 22 helyes.

### 4.2 Alapvonal pontonként

A cella: leletek száma / lelet–sor párok / érintett mai sorok. A „—” jelentése: **nincs mérés** (a megnevezett naplókban nincs ilyen számolható tétel); ez nem nulla.

| Cikk (mai sorok) | Határkérdés | Határváltozás (sor) | Jelentéspont | Pótolt fordítás | Vita, visszhang | Versszámozás | Lektori tétel |
|---|---|---|---|---|---|---|---|
| HAMART-001 (49) | 6 / 22 / 20 | 3 / 2 / 2 | 1 / 1 / 1 | 3 / 0 / 0 | — | 29 / 0 / 0 | 46 / 70 / 35 |
| ISTENTISZT-001 (20) | 8 / 15 / 9 | 13 / 0 / 0 | — | — | 2 / 2 / 2 | 3 / 3 / 3 | 37 / 34 / 16 |
| TEREMT-001 (43) | 5 / 13 / 10 | 1 / 2 / 2 | — | — | 20 / 0 / 0 | 1 / 1 / 1 | 23 / 85 / 35 |
| ALVIL-001 (74) | 3 / 8 / 6 | 2 / 2 / 2 | — | 1 / 0 / 0 | — | — | 28 / 24 / 15 |
| ANTROP-001 (11) | 2 / 4 / 4 | 0 / 0 / 0 | — | 11 / 0 / 0 | — | — | 10 / 9 / 6 |
| TEREMT-002 (3) | 2 / 6 / 3 | — | — | — | — | — | 13 / 4 / 3 |
| HODIT-001 (33), KIRALY-001 (9), MENNY-001 (9) | — | — | — | — | — | — | — |

A 0 pár a pótolt fordításnál és a HAMART-001 versszámozásánál azt jelenti, hogy a napló Strong-számra vagy szótári hivatkozásra ad számot, sorra nem. A TEREMT-001 vita- és tanúsorainak a napló csak az összegét adja. Az ISTENTISZT-001 13 kikerült sora ma már nem sor.

### 4.3 Alapvonal soronként

| Cikk | Lelet–sor pár | Soronként átlag | Érintett sor | A legtöbb leletű sor |
|---|---|---|---|---|
| HAMART-001 | 95 | 1,94 | 46 / 49 | 1Móz 6:13 (7) |
| ISTENTISZT-001 | 54 | 2,70 | 16 / 20 | 2Móz 34:5, Róm 10:13 (6) |
| TEREMT-001 | 101 | 2,35 | 35 / 43 | Jel 20:3 (9) |
| ALVIL-001 | 34 | 0,46 | 17 / 74 | 1Kor 15:55 (7) |
| ANTROP-001 | 13 | 1,18 | 8 / 11 | Zsid 4:12 (4) |
| TEREMT-002 | 10 | 3,33 | 3 / 3 | Jer 4:23 (4) |

A teljes soronkénti tábla: `naplok/F205_meres/sorok.tsv`; tételenként, fájl:sor hivatkozással: `leletek.tsv`; pontonként: `osszesito.tsv`.

### 4.4 Amit a szám nem mond meg

1. **A cikkek egymással nem vethetők össze.** A lektor hatóköre eltért: a HAMART-001-nél a teljes értelmező próza és a jelölt helyek, a TEREMT-001-nél egy 44 tételes lista (23 kérdés), az ANTROP-001-nél 18 tétel (10 kérdés). Az ISTENTISZT-001 két lektori kört kapott (15 + 22), a többi egyet.
2. **Az ALVIL-001 28 lektori tétele a régi prózára szól**, amelyet utóbb újraírtak (`naplok/LEKTOR_ALVIL-001.tsv`). Az új prózáról nincs lektori mérés a feldolgozott naplókban.
3. **A HAMART-001 „46 lektori tételéből” 43 a lektoré**, a 44–46. az orkesztrátoré (a napló így jelöli). A brief 46-tal számol, a tábla is.
4. **A HAMART-001 alapvonala az F182-vel kezdődik**, ahogy a brief megadja. A korábbi határkör (DT685: 60 → 49 sor) nincs benne.
5. **Nem számolt napló:** az állítás-ellenőr ítéletei, az olvasói átolvasás (a TEREMT-001-nél 119 tétel) és a független ellenőr jelentései; ezek nem az M6 pontjai. Az `adat/lap_javitasok.tsv` (HAMART-001: 115 javított hely, ebből 23 nevez meg mai sort; ISTENTISZT-001: 29, ebből 5) külön áll, mert a lektori tételek javítását is tartalmazza, és kétszer számolna.

### 4.5 A blokkos és a blokk nélküli sorok összevetése

Ma egyetlen tanulmányban sincs kitöltött blokk, ezért a lefedettség minden cikknél 0%, és a fenti szám teljes egészében a blokk nélküli csoporté. Minden új vagy újraírt cikk lezárásakor:

1. **Csoport.** Blokkos az a sor, amelynek bármely versére bármely tanulmány `IGEHELY-BLOKK`-ot adott a cikk első teljes prózája **előtt**; a később írt blokk nem előzhetett meg leletet. A többi sor blokk nélküli.
2. **Lefedettség.** Blokkos sorok / összes sor. Ez áll elöl, hogy a kis minta ne tűnjön hatástalanságnak.
3. **Számolás.** A 4.1 szabálya, csoportonként: pár / sor, és pontonként ugyanez.
4. **Pontok párja.** Funkció és negatív próba ↔ határkérdés, határváltozás; jelentéspont ↔ jelentéspont-javítás; vita és visszhang ↔ pótolt vita, visszhang; versszámozás ↔ versszámozási javítás. A pótolt fordítás a szakasz-fordítás (M4) mércéje, nem blokkponté. A lektori tétel minden ponttal összevethető, ha a lektor a pontot megnevezi.
5. **Viszonyítás.** Elsősorban ugyanazon cikk két csoportja, mert ott a lektor hatóköre azonos. A 4.3 táblája csak háttér.
6. **Szűkítés.** Az M6 szerint: az a blokkpont, amely több cikk után sem előz meg leletet, kikerül.

### 4.6 Melyik eszköz számol

**Folyamatosan számoló eszköz ma nincs.** Az `alapvonal.py` a felsorolt, lezárt naplókra készült, rögzített sorhatárokkal; új cikk naplóját nem olvassa. A `lektor_kerdesek.py` kérdéssort ír, sorra nem bont; a `lap_hibaszam.py` laponként számol. Az új eszköz külön feladat (N-F205c). Ahhoz, hogy a mai „nincs mérés” helyek kitöltődjenek, a cikk menetének a jelentéspont-, fordítás-, vita-, visszhang- és versszám-pótlásnál az érintett igehelyet is naplóznia kell.
