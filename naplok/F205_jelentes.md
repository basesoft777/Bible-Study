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

**Folyamatosan számoló eszköz ma nincs.** Az `alapvonal.py` a felsorolt, lezárt naplókra készült, rögzített sorhatárokkal; új cikk naplóját nem olvassa. A `lektor_kerdesek.py` kérdéssort ír, sorra nem bont; a `lap_hibaszam.py` laponként számol. Az új eszköz külön feladat (N323). Ahhoz, hogy a mai „nincs mérés” helyek kitöltődjenek, a cikk menetének a jelentéspont-, fordítás-, vita-, visszhang- és versszám-pótlásnál az érintett igehelyet is naplóznia kell.

## 5. M5 és M7 — a négy új jelölt-fajta (TV1.1, 2027-01-02)

**Mért lelet:** 0 várakozó sor a próbatanulmányon; a régi táblával ugyanez a próba 2 sort várakoztatott.

**Mit tud mostantól egy új igeszakasz-tanulmány.** Amit egy versről a szó jelentéséről, egy vitáról, egy ókori értelmezőről vagy a versszámozásról leír, az döntésre váró jelöltként bekerül a motívum anyagába; eddig csak a vers szerepe és határpróbája jutott át, a többi a tanulmányban maradt. Példa a 2. sablon mintájából (1Móz 8:21, HAMART-001): átkerül, hogy a versben nem az átok igéje (árar), hanem a qalal áll, ezért a mondat egy újabb ítéletet zár ki, nem a 3:17 átkát vonja vissza; és átkerül Szent Ambrus értelmezése, aki a föld megkímélését Isten irgalmának látja. A cikk írója mindkettőt készen kapja, és csak dönt róluk.

*Modell: gazda claude-opus-5-6; kód: Claude Sonnet 5.6 alágens · ág: `claude/f205-tv1-blokkfajtak` · alap: `origin/main` @ `fba875282`.*

### 5.1 Mi készült

- **Tábla:** a `jeloltek.tsv` `targy` oszlopa. Mind az 1012 régi adatsor a régi bájtjai és egy tabulátor; a fejléc és az 1. megjegyzéssor bővült (`naplok/F205_targy_bovit.py`).
- **Új tábla:** `adat/jelentespont_olvasat.tsv`, két sorral (megjegyzés és fejléc), adatsor nélkül. A DT803 írja elő; sora csak beépített jelentéspont-jelöltből lehet.
- **Kapu:** az `ellenoriz.py` 1. és 2/b. szabálya ismeri a négy fajtát.
- **Olvasók:** hat eszköz szűrője bővült, hogy a négy fajta ne számítson helynek (`nyilt_mag_export`, `muhely_allapot`, `proza_lefedettseg`, `szerep_karoli`, `proza_allitas`, `szamok`); a teljes besorolás: `naplok/F205_jeloltek_olvasok.tsv`.
- **Leírás:** SEMA 2.4, 2.109, 3.10.5; a 9. sablon 4. pontjában a szótártól eltérő olvasat szabálya (K5), a 10.-ben hivatkozás.

### 5.2 Lapmérés

Mérce (DT-F205b): bájtra azonos a bemeneti hash-bélyeg (`ts=b:<12 hexa jegy>`) nélkül. A bélyeg a bemeneti fájlok hash-e, a tábla új oszlopától mindenképp változik; rejtett megjegyzésben áll, a látható szöveg azonos.

| Lap | Nyersen eltérő sor | Bélyeg nélkül |
|---|---|---|
| ANTROP-001 | 15 | azonos |
| HAMART-001 | 18 | azonos |
| ISTENTISZT-001 | 18 | azonos |
| TEREMT-001 | 15 | azonos |

A négy kizárás-melléklet ugyanígy azonos. A lapszintű hibaszám egyetlen párnál sem változott. Alap `fba875282`, fej `e671c26d7`, VPS, Python 3.11. A kiadott lapok (`lexikon/`) nincsenek a diffben. Öt motívum lapját a generátor az alapon sem állítja elő.
`scope=ANTROP-001, HAMART-001, ISTENTISZT-001, TEREMT-001 | forras=eszkozok/lap_hibaszam.py --generalj, --meres | ts=2027-01-02`

### 5.3 Eltérés a tervtől

- A terv hét lépése nem számolt a próza-frissesség kapujával (E41): az új oszlop 67 hash-t avulttá tett. Az alap táblájával mind a 67 friss volt, ezért az eszközzel újraszámolva.
- A „próbatanulmány” a 2. sablon mintája és egy négytípusos teszt-tanulmány, mert ma egyetlen tanulmányban sincs kitöltött blokk.
- Az olvasat-tábla kulcsa `strong` + `igehely`, motívum nélkül: a DT803 mezői közt nincs motívum-azonosító.
- Az alapon is bukó tesztek, változatlanul: `teszt_nyilt_mag` 3, `teszt_general_ellenorzo` 1, `teszt_nem_vizsgalt` `teszt_lelet`.
- Az `adat/terv_lepesek.tsv`-ben a 241 KI21 sora „nyitott”, holott a kiadás megtörtént (#1554); nem javítva, jelentve.

## 6. Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 6 tétel

Brief: `F205_IGESZAKASZ_ELOKESZITES_BRIEF.md` (M5; 205 TV1), a feladat briefje: `gazda_igeszakasz/BRIEF.md`. Tartomány: `fba875282..a4714bb56`. Szint: a bemenet nem adta meg, a teljes listát futtattam. Besorolás: 3 hiba, 3 kisebb, 4 megjegyzés.

A próbák memóriában futottak (`python -B -`, a munkafa moduljait importálva); a munkafában semmi nem íródott (`git status --short` a végén üres). Lapgen és teljes kapu nem futott. A fejre nincs PR és nincs CI-futás (`gh run list --commit a4714bb56…`, `gh pr list --head …`: üres), ezért CI-eredményre nem támaszkodom.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `opus`; tényleges: Claude Opus 5.6 (`claude-opus-5-6`). A diff `modell` mezőt nem tölt ki (a `jelentespont_olvasat.tsv` üres). A commitok `Co-Authored-By` sora (Opus 5.6, Sonnet 5.6) nem ellenőrizhető. |
| **1. HIBA: az 1. szabály minden új típusú sorra SÉRTÉS** | ELTÉRÉS | `eszkozok/ellenoriz.py:155-157` | `szabaly1_hivatkozasi_epseg` csak az `elofordulas` és a `kapcsolat` sort menti fel a `cel_id` alól. A 2/b. a négy új típusnál éppen üres `cel_id`-t követel, tehát a két szabály együtt nem teljesíthető. Mérés: a valódi tábla + a `NegyTipus` próba 6 sora: 1. szabály `SÉRTÉS`, 5 sor (`jeloltek (cel_id): HAMART-001 / Róm 3:23 -> `); a 2. sablon 4/b. mintája: `SÉRTÉS`, 2 sor; a táblán ma (új sor nélkül): `RENDBEN`. Következmény: az első valódi `--ir` után az `ellenoriz.py` piros, és a `sqlite_epit.py:302` ugyanezt a függvényt hívja, sértésnél pedig „az építés nem ír fájlt” (1860–1864. sor). A tesztek csak a 2/b.-t hívják, ezért zöldek. |
| **2. HIBA: a kinyerő olyan sort ír, amelyet a 29. szabály elbuktat** | ELTÉRÉS | `eszkozok/tanulmany_kinyer.py` (`olvasoi_szovegek`; a `vita` és a `versszámozás` ága a `kinyer`-ben) | A 2. sablon 4/b. minden képviselő mellé forrást vagy proveniencia-sort kér; a kinyerő a teljes képviselő-mezőt az `indoklas`-ba fűzi, a `dontes_ref` üres, és a mező nem megy át a szövegkapukon. Mérés: `Augustinus [scope=manual \| forras=visszhang_tanuk.tsv \| ts=…]` → a kinyerő 0 hibával írhatónak adja, a 2/b. `RENDBEN`, a 29. szabály mintái (`olvasoi_kapu.BELSO`) viszont két jelet találnak: `.tsv`, `manual`. Ugyanez a versszámozás szövegénél (`… TAGNT_kivonat.tsv szerint is 3:23`: `.tsv`). Ezek a sorok eddig várakoztak, a séma miatt most íródnak. |
| **3. HIBA: az E41 (próza-frissesség) 67 hibát ad** | ELTÉRÉS | `adat/jeloltek.tsv:2`, `adat/proza_forras.tsv` | A hash a fejlécet és a talált sorokat is fedi, ezért az új oszlop minden `jeloltek.tsv`-re mutató hash-t elavulttá tett. `proza_allitas.frissesseg(tabla_ut=adat/proza_forras.tsv)`: a fejen 67 hiba / 861 mért sor, mind a 67 `jeloltek.tsv`-s; ugyanez a bázis `jeloltek.tsv`-jével: 0 hiba. A CI-ben a `proza_allitas.py --kapu` lépés ezen bukik (`.github/workflows/ellenorzes.yml:174-185`). A terv hét lépése ezt nem említi, és a hívó „nem a te dolgod” listáján sem szerepel. Javítás: a 67 sor újraszámolása `--frissesseg-ir`-rel; a tartalom igazoltan nem változott (l. a táblabővítés sorát). |
| **4. KISEBB: a 2/b. új ága kötelező mezőket nem néz** | ELTÉRÉS | `eszkozok/ellenoriz.py` (2/b., a tanulmány-jelölt ága) | Próbasorral `RENDBEN`: üres `indoklas`, üres `forras_kereses`, üres `datum`, rossz igehely (`Gen.1.1`). A SEMA 2.4 a `datum`-ot kötelezőnek mondja. A `targy` szóközei sem számítanak: ` C ` és `latin: Ambrus` is átmegy, így ugyanaz a tárgy két kulcson állhat. A kinyerő maga ilyet nem ír (`strip`), a kézzel írt sor viszont átcsúszik. |
| **5. KISEBB: az olvasólista egy állítása téves, és hiányos** | ELTÉRÉS | `naplok/F205_jeloltek_olvasok.tsv` (`ellenoriz.py` sora) | „a tobbi szabaly elofordulasra szur vagy tartalomra erzeketlen”: az 1. és a 29. szabályra nem igaz (1. és 2. tétel). Kimaradt a `kozlemeny/data_paper/szamok.py:259-260`, amely `P7.nyitva_minden_tipus` néven minden nyitott sort számol, tehát az új típusokat is; a neve ezt kimondja, a kéziratban szereplő szám azonban ettől nőni fog. Kimaradt a `t1_teremt002_munkalap.py:324` is (egyszeri, szűretlen). |
| **6. KISEBB: az új olvasó-szűrőket teszt nem védi** | ELTÉRÉS | `nyilt_mag_export.py`, `muhely_allapot.py`, `proza_lefedettseg.py`, `szerep_karoli.py`, `proza_allitas.py` | `git grep` a tesztfájlokban: a négy új típust csak a `teszt_ellenoriz_33.py` és a `teszt_tanulmany_kinyer.py` nézi (a harmadik találat, a `test_tanulmany.py`, nem a diff része). Ha az öt szűrő egyikét valaki kiveszi, a megnevezett tesztek közül egy sem bukik. |
| (1) Táblabővítés bájtra | OK | `adat/jeloltek.tsv` | `git show` a két végponton: 1014 sor → 1014 sor, 1012 adatsor; minden adatsor = régi bájtok + egy tabulátor (0 eltérés); minden sor 15 mezős; CR nincs; megjegyzéssor csak az első; a fejléc végén `targy`. |
| (2) Jó sort elutasít-e a 2/b. | OK | `eszkozok/ellenoriz.py` | `RENDBEN`: vesszőt, kettőspontot, pontosvesszőt és `\|` jelet tartalmazó vitacím; több tanú egy `targy`-ban; ugyanaz a vers két motívumban; a sablonminta. Várakozó sor mindegyiknél 0. Ugyanaz a tanú két művel: a kinyerő hibával megáll (a DT803 kulcsából következik, nem néma). |
| (3) Beszivárgás: lapgen | OK | `lapgen/bemenet/dontes.py:98`, `kereszthiv.py:519`, `vizsgalt.py:278`, `kapcsolat.py:156`, `lapgen/regresszio.py:663, 698` | Kódolvasás: mind `elofordulas`-ra, ill. `motivumkozi`-ra szűr. |
| (3) Beszivárgás: olvasó-szerver, adatbázis | OK | `eszkozok/sqlite_epit.py:562, 1405` | A származtatott lekérdezések szűrnek. Az olvasó-szerverben a `jeloltek` táblát olvasó SQL-t nem találtam (`git grep` `from/join jeloltek`). Az építés maga az 1. tétel miatt áll meg. |
| (3) Beszivárgás: a többi élő olvasó | OK | `general.py`, `nyilt_mag_export.py:1589`, `muhely_allapot.py:315`, `jelolt_eloszures.py:193`, `karoli_ellenorzes.py:77`, `teljesseg_meres.py:98`, `nem_vizsgalt.py:161`, `bizonyiteklap.py:181`, `lektor_kerdesek.py:322`, `lexikon_general.py:1101`, `ellenorzes/szabalyok.py:191` | Kódolvasás; a négy típusra futtatva: `jelolt_elofordulas_e` hamis, `nem_hely_jelolt_e` igaz, `blokkolo_jelolt` hamis, `elofordulas_jeloltek` üres. |
| (4) SEMA 2.4 és a kód | OK | `adat/SEMA.md:335-378` | Kulcs, `targy`-alakok, `dontes_ref`-tartalom, üres `cel_*`: egyezik a kinyerővel és a 2/b.-vel (kivétel: a 4. tétel). |
| (4) SEMA 2.109 és a kód | OK | `adat/SEMA.md:3735-3758` | Tíz oszlop, sorrend, kulcs, `elter` három értéke, `igen`-nél indoklás, `scope=manual`, mögötte beépített jelölt: egyezik. A `datum` alakját és a `szotar`/`szotar_pont` együttállását a kapu nem nézi, és a SEMA sem állítja, hogy nézi. |
| (4) SEMA 3.10.5 és a kód | OK | `adat/SEMA.md` 3.10.5 | A hat pont leképezése egyezik a `kinyer` ágaival; a `JELÖLT`-sor javított leírása (`dontes_ref` = `gerinc: …`) egyezik a teszttel igazolt kimenettel. |
| (5) 9. sablon 5. pont, 10. sablon | OK | `sablonok/9_…md:190`, `sablonok/10_…md:36` | A K5 három eleme megvan (külön olvasat, a mondat alakja, érdemi eltérésnél Vitatott pont). Az érvnapló közbeiktatása a 9. sablon meglévő szabályát követi („Az érvnapló” 3.). A 10. sablonban csak hivatkozás áll. |
| (6) Bukni tudnak-e a tesztek | OK | `teszt_ellenoriz_33.py`, `teszt_tanulmany_kinyer.py`, `teszt_nem_vizsgalt.py` | Nyolc elrontás memóriában (`targy_hiba`, olvasat-ellenőrzés, Strong-minta, `elter`, `dontes`, `tanulmany_jelolt_e`, `JELOLT_TIPUSOK`, kézi fejléc): mindegyiknél bukik legalább egy teszt. Az 1., a 2. és a 6. tételt nem fedik. |
| Tesztfutás | OK | – | `python -B -m unittest teszt_ellenoriz_33.Szabaly2bTanulmany …JeloltIrok15 …Szabaly33 teszt_tanulmany_kinyer`: 46 teszt, OK. A `teszt_nem_vizsgalt.py` bukik, l. a megjegyzéseket. |
| code-review (medium) | OK (lefutott) | – | Négy lelet. Hármat saját méréssel igazoltam (1., 2., 3. tétel). A negyedik (E56, `lap_hibaszam.tsv` újramérése) a gazda külön tétele, itt nem számít eltérésnek. |
| M5 „0 várakozó sor” | OK | – | A sablonminta és a négytípusos próba: 0 hiba, 0 várakozó. |
| G1 | OK | – | `git diff --stat`: a `lexikon/`, a `motivumok/`, a tanulmánymappák, a `konkordancia/` és a `nyilt_mag/` változatlan. Az `ir`-en kívüli fájlok a TV1.1 szerződéséből, ill. az olvasók szűréséből jönnek. |
| G5 | OK | – | A `bdb_vers_jelentes.tsv`, a `thayer_vers_jelentes.tsv` és a `bdb_jp_kezi.tsv` nincs a diffben. |
| G7 | NEM ELLENŐRIZHETŐ (részben) | `adat/SEMA.md:3980` | A szabály egy helyen áll, a 10. sablon hivatkozik. A 3.11 frissességét (E37) nem futtattam; a 2/b. címe nem változott. |
| K1, K3, K4, K6 | OK | – | A kinyerő csak a `jeloltek.tsv`-be ír, `nyitva` és `scope=manual` értékkel; az üres pontból nem lesz sor. |
| K2 | OK | – | A 2. sablon és a `MUNKAMENET.md` nem változott. |
| A1–A6 | OK / nem érintett | – | Új tartalmi állítás, motívumhatár, tanulmány nincs a diffben. A2: az M5 zárása a gazdáé. |
| Lista 1. Kiszűrt vagy törölt sor | OK | – | 0 törölt, 0 új adatsor. |
| Lista 2. Kulcstartomány | OK | – | Mind az 1012 régi sor megvan, azonos sorrendben. |
| Lista 3. A „nulla-diff” hatóköre | – | – | A régi adatsorok tartalmára vonatkozik; a sorok bájtjaira és a fejlécre nem, ezért törik az E41 (3. tétel). |
| Lista 4. Táblák sorszáma | OK | – | `jeloltek.tsv` Δ 0; `jelentespont_olvasat.tsv` új, 0 adatsor; más `adat/` vagy `konkordancia/` tábla nem változott. Bontási napló nem kell. |
| Lista 5. ⛔ pontok | OK / NEM ELLENŐRIZHETŐ | – | A tábla csak az oszloppal bővült; új tartalmi szabály és motívumhatár nincs; új tanulmány és régi tanulmányba írt blokk nincs. A négy lap bájtazonosságát a gazda méri. |

Az eltérések súly szerint: 1. tétel (az új séma első használata pirosra viszi a kaput, és megállítja az adatbázis építését), 3. (a PR CI-je így bukik), 2., majd 4., 5., 6.

Megjegyzések (nem eltérés):
- A `teszt_nem_vizsgalt.py` `teszt_lelet` esete bukik (110. sor, `Fil 1:27`), de a bázis kódjával is ugyanúgy bukik, tehát nem ez a változás okozza. A CI ezt a fájlt nem futtatja, így az új `teszt_fejlec` sem fut a CI-ben.
- A SEMA 2.4 bevezetője még „két jelöltfajtát” mond, holott már hét típus van.
- A vita címe kis- és nagybetűre érzékeny kulcs: `Cím` és `cím` két külön sor lesz.
- A 2/b. docstringjének 4. pontja a kulcsot még a régi alakban írja; az új kulcs csak a 6. pontban áll.
