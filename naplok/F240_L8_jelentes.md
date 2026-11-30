# F240.L8 — a BDB-ből kiesett rokon nyelvi szavak — jelentés

**Mért lelet:** a `DictBDB.json`-ban 0 arab, szír és etióp írásjegy van; a BDB-szöveg 3 631 helyen (2 183 szócikk) őrzi a nyelvnevet a szó nélkül — előtte 3 631 jelöletlen hely és 918 árva írásjeles magyar sor (888 Strong), utána 0 / 0 (`ellenoriz.py` 50; a felmérés becslése 79 sor / 72 Strong volt).

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 11 tétel

**Tárgy:** F240.L8 (brief-fájl nincs megadva; a mérce az integrátor L8-D1/L8-D2 döntése, `naplok/F240_dontesek.md`), `bf193740..96e967f6`, szint: `teljes`.

Módszer: a szerepem csak olvasó parancsokat enged, ezért saját szkriptet nem írtam és nem futtattam. A mintákat `git diff | grep` csővel és Grep-pel vettem a nyers JSON-ból, a TSV-ből és a fordítási táblából. Az `ellenoriz.py`-t és az `--ellenoriz` hívásokat nem futtattam; a kapuk eredménye a head-re lefutott CI-ből való.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `fable`; tényleges: Fable 5.2 (`claude-fable-5-2`). A `forditasok.tsv` `modell` mezője a változott sorokon `sonnet` maradt (a fordítóé, a diff nem írta át). |
| 3. CI a head-re | ELTÉRÉS (BLOKKOLÓ) | `lexikon/HAMART-001_TUDOMANYOS.md:1409`, `adat/SEMA.md:2981`, `eszkozok/ellenoriz.py` | `gh run view 46404078356 --json headSha,conclusion,jobs`: a `headSha` egyezik, `ellenorzes` = failure. Három HIBA: (a) a kiadott HAMART-001 lap tartalma változna új kiadás nélkül (`/kiadas` vagy `/lap-javit` kell, ez a szerkesztő döntése); (b) a SEMA 3.11 kapulista-blokk elavult (`szabalyok.py --kapulista --ir`); (c) a PR érinti az `ellenoriz.py`-t, a cím nem `[ELLENŐRZŐ]` előtagú. Ezen felül bukik a `test_push_ures_cimmel_nem_piros`; hogy ez a három HIBA következménye-e, nem derítettem ki. |
| 4. állítás: az 50. szabály 0/0 | OK (a kapu saját mércéjén) | `eszkozok/ellenoriz.py:2795` | A CI HIBA-sorai között 50-es sértés nincs. A korábbi 3 627 / 918 értéket nem mértem újra. |
| 1. állítás: a nyers forrásban 0 írásjegy | OK | `konkordancia/lexikonok_nyers/DictBDB.json` | Grep az arab, szír és etióp Unicode-blokkokra: 0 találat; `\uXXXX` szökött alakban is 0. Kontroll: héber blokk 8 055 sor. A hiány a forrásé. |
| 2. állítás: hamis angol jelölő | ELTÉRÉS (KÖZEPES) | `konkordancia/BDB_teljes_unabridged.tsv:328, 4808, 5415, 5901, 6096, 6763, 6907, 6991, 7152, 7292, 7342, 7482, 7506, 7760, 8098` | Legalább 15 jelölő áll irodalmi címben vagy jelzős szerkezetben, ahol szó nem esett ki: „DHM^Epigr.Denkm.Arabic […] 232”, „Jacob^Arabic […] Dichter”, „Nö^Zur Gram. d. Class. Arabic […] 15”, „Sprenger^Alte Geogr. Arabic […] 54”, „We^Reste Arabic […] Heid.”, „[Arabic […] Versions]”, „according to Arabic […] Lexicons”. A nyers JSON igazolja: `DHM&lt;sup&gt;Epigr.Denkm.Arabic 232&lt;/sup&gt;` (27052. sor), a nyelvnév a `&lt;sup&gt;` sziglumon belül áll. Az `EN_NEV` a `^` és a `.` utáni „Arabic”-ot is nyelvnévnek veszi. |
| 2. állítás: kimaradt angol jelölés | ELTÉRÉS (KÖZEPES) | `eszkozok/bdb_rokon_kieses.py:79-81`; TSV `2837, 3482, 3608, 4490, 6458, 6880, 7808, 1718, 5979` | A `NEM_SZO` kivételek valódi kiesést is elnyelnek. A `have` 8 találatából 7 glossza („Arabic have pain, suffer”, „Ethiopic have dropsy”); csak a 1815. sor („Ethiopic have distinct forms”) valódi kivétel. Az „Arabic as loan-word” 9 helyen áll („hence Arabic as loan-word Frä”), a környezet alapján valószínű kiesés. További példák: „Syriac according to;”, „the Arabic literally a prayer”, „vulgar Arabic stone basin”. Árva írásjel is marad, amit a kapu nem lát, mert nem közvetlenül a nyelvnév után áll: „Arabic &amp; ;” (1718), „steel in Arabic is , but” (5979), „the Arabic idiom , literally”, „Aramaic סָאתָא סְאָה,, , ,” (5080). Durva mintával (`' [,;] , '`, `'= ,'`, `'&amp; ;'`, `'is ,'`) 98 TSV-sor érintett; ez felső becslés, nem pontos szám. |
| 2. állítás: 30-as véletlen minta | NEM ELLENŐRIZHETŐ (részben) | `naplok/LXXBDB_rokon_kieses_csere.tsv` | Véletlen mintát szkript nélkül nem tudtam venni. Helyette 40 gyanús szókezdetű glossza-helyet (minden negyediket) néztem meg: ezek túlnyomó része valódi kiesés. A fenti két sor célzott keresés eredménye. |
| 3. állítás: hamis magyar jelölő | ELTÉRÉS (KÖZEPES) | `adat/forditasok.tsv:2052, 8295, 14437, 15281, 29257, 29752` | 6 sorban a jelölő irodalmi sziglumba került: „Doughty^Arab […]. Des.” (H4686 sz6, H2061 sz2, H2922 sz2), „Spiro^Arab […].-Eng. Vocab.”, „Goldziher^Arab […]. Philol.”, „Bibl. Geogr. Arab […].”. Az angol párban ott nincs jelölő („Doughty^Arab. Des.”). A H2061-ben és a H2922-ben az angol jelölő („Arabic […] (jackal”) magyar párja („arab (sakál”) közben jelöletlen maradt, tehát a jelölő elcsúszott: a `HU_NEV` a `^Arab`-ot is nyelvnévnek veszi. |
| 3. állítás: magyar árva írásjel 0 | ELTÉRÉS (KÖZEPES) | `adat/forditasok.tsv:696, 711, 738, 741, 750, 764, 15071 … 17874` | 19 BDB-sorban maradt árva írásjel, mert a fordító más alakot használt, mint amit a szabály ismer: „szíriai ;” (6 sor) és „arám ,” / „arám )” (13 sor). Ugyanezen mintára az `elavult` szűrő 0 sort ad, tehát mind megjelenő sor. A `szíriai` a `NEM_HU_TOLDALEK` miatt esik ki, az `arám` nem illik az `arámi` mintára. Az angol párban ezeken a helyeken van jelölő (pl. H6566, H1730). |
| 3. állítás: 2 483 jelölt sor | ELTÉRÉS (APRÓ) | `adat/forditasok.tsv` | `git diff -U0 … \| grep '^+BDB' \| grep -c '\[…\]'` = 2 375, nem 2 483. Összesen 2 456 sor változott: 2 122 `sz&lt;n&gt;`, 332 `teljes`, 1 `nyelvi_hatter`, 1 `részlet`. A 14 soros rendszeres mintában (minden 170. jelölt sor) a jelölő a megfelelő nyelvnév után áll. |
| 3. állítás: `forras_hash` | ELTÉRÉS (APRÓ) | `eszkozok/bdb_rokon_kieses.py:26, 424-435` | 81 sorban csak a hash változott. Ebből 65 `elavult`, holott a docstring szerint az elavult sorok nem változnak (a hash-ciklus nem szűr állapotra). A másik 16 nem elavult sor: az angol jelölőt kapott, a magyar nem, a hash mégis frissült, így az eltérés a hash-ellenőrzés elől rejtve marad. Ezek közül kerül ki a fenti „arám ,” és „szíriai ;” sorok egy része. |
| 4. állítás: lánc, javítótábla | ELTÉRÉS (KÖZEPES) | `adat/bdb_forras_javitas.tsv:12923, 14487, 38081`; `eszkozok/bdb_jelolt/heber_sorrend.py:286-300` | Regresszió: három `heber_sorrend` sor `javitva`-ból `jelolt_marad` lett (H0660 „לְשׁוֺן א׳”, H1079 „שָׂם ב׳”, H6490 „מִּקּוּדֵי י׳”). Ezeket az F105 a hivatkozott verssel igazolta; a héber szórend javítása így kiesik a nézetből. Valószínű ok (nem futtattam): a `HivatkozottVers.vers` a JSON-szakasz ±30 karakteres környezetét keresi a TSV-szövegben, és a beszúrt `[…]` ezt megtöri. A 3 626 új `hivatkozas` sor mind `javitva`. |
| 4. állítás: vers → jelentés tábla | OK | `adat/bdb_vers_jelentes.tsv` | A 77 396 változott sor a `poz` és a proveniencia oszlop nélkül rendezve azonos (`diff` üres); az okkód-megoszlás előtte és utána egyezik. A kézi kulcsok az új pozíción ugyanarra a sorra esnek: H1802/519 „2:6”, H3051/2298 „, 6”, H7804/535 „3:13”, H7585/2805 „Psa 16:10”. A `general()` új megállása hiányzó kulcsnál jó irányú védelem. |
| 4. állítás: `--ellenoriz` egyezés | NEM ELLENŐRIZHETŐ | `adat/bdb_szakasz_hu.tsv` | A `bdb_szakasz_hu.tsv` (15 004 sor) és a `bdb_vers_jelentes.tsv` újragenerálási egyezését nem futtattam. A CI erre külön HIBA-sort nem adott. |
| 5. állítás: kapu és teszt | ELTÉRÉS (APRÓ) | `eszkozok/teszt_gyokerok_kapuk.py:466` | `python eszkozok/teszt_gyokerok_kapuk.py BdbRokonKiesesKapu`: 2 teszt, OK. A teszt csak az `en_jelol` / `hu_jelol` függvényt próbálja; a `maradek()` és a `szabaly50…` bukását fixture nem igazolja. Kódolvasás szerint az angol oldal bukna új jelöletlen helyre. A magyar oldal csak árva írásjelet néz, és csak az ismert névalakok után; a hiányzó magyar glossza-jelölőt semmi nem kapuzza. |
| 6. állítás: licenc-commit | ELTÉRÉS (APRÓ) | `adat/licencek.tsv:7`; `konkordancia/BDB_aram_potlas_README.md:8`; `konkordancia/BDB_teljes_unabridged_README.md:14, 169` | A BDB-sor előtte és utána 10 mező, `allapot=kozkincs`; külön commitokban áll (120a2c9f, 6dcc8e38). Maradék: a `BDB_aram_potlas_README.md` 8. és a fő README 169. sora ma is „tisztázatlan” státuszt állít. A 14. sor „Ugyanez áll a BDB.lexicon-ra” mondata az új szöveg után kétértelmű. A `megjegyzes` mező végén megmaradt az „addig tisztazatlan” (történetinek jelölve). A hivatkozott DT-F0a a `DONTESEK.md`-ben nincs (Grep: 0), és a diff nem hoz `dontesek/uj/` fájlt. |
| 7. állítás: `forras_javit.py` beszúrás-kezelés | OK | `eszkozok/bdb_jelolt/forras_javit.py:615` | Az új ág csak akkor él, ha a beszúrt tokenek mindegyike tartalmazza a `[…]`-t. A base TSV-ben ilyen token nem volt (a törölt sorokban 0), más diffet nem érint. A `szakasz_bemenet.py` a cseréket az eredeti pozíciókon, hátulról alkalmazza, így az azonos tokenű sorok nem csúsznak egymásra. |
| 7. állítás: `teszt_angol_javitott` 269 → 271 | NEM ELLENŐRIZHETŐ | `eszkozok/olvaso_szerver/teszt_angol_javitott.py:110-111` | `python eszkozok/teszt_futtat.py --fajl teszt_angol_javitott`: 1 bukás, `25 not less than or equal to 2`. A `len(jav) == 271` és a `len(l8) &gt; 2000` állítás átment. A helyi adatbázis 2026-11-22-i, az L7 és az L8 előtti, ezért a bukás nem ítélhető meg; friss adatbázist nem építhettem. A `teszt_szintek.py`-t (a diff érinti, a CI nem futtatja) a foglalt gép miatt nem indítottam el. |
| proveniencia | ELTÉRÉS (APRÓ) | `adat/bdb_forras_javitas.tsv` (3 626 új sor) | Az új F240.L8 sorok proveniencia-sora `ts=2026-10-18`, holott 2026-11-30-án keletkeztek (a `KK.FJ_ARGS` rögzített ts-e). |
| A1 | OK | `naplok/F240_dontesek.md`, `nyitott/uj/f240-l8-0f1c4d.md` | Az új nyitott tétel `manual` provenienciát visel; a README állítása a nyers forrásról lekérdezéssel igazolt (l. 1. állítás). |
| A2 | OK | `nyitott/uj/f240-l8-0f1c4d.md:1` | Az N-F240c valóban nyitott; a hivatkozott `BDB_rokon_irasok` licencsor létezik (`adat/licencek.tsv:67`). |
| A3–A6 | OK (nem érintett) | – | A diff motívumot, Remez/Sod réteget, nevesített tanítót nem hoz; E12–E15 figyelmeztetést a CI nem jelzett. |
| D: L8-D1 | ELTÉRÉS (a fenti sorok összege, nem külön tétel) | – | A jelölő és a kapu elkészült, de az „árva írásjel ne maradhasson” cél nem teljesül: 19 magyar sor, és az angolban a nem közvetlenül a nyelvnév után álló esetek. |
| D: L8-D2, Sefaria külön | OK | `nyitott/uj/f240-l8-0f1c4d.md` | A visszaállítás N-F240c tétel, „a BDB-kiadvány előtt” megjelöléssel; a diffben nincs Sefaria-adat. |
| lista 1: törölt sorok | OK | `adat/bdb_forras_javitas.tsv` | `git diff --numstat`: −4 sor = 1 fejlécsor + 3 `heber_sorrend` sor (cserélve, l. fent). Más táblából sor nem tűnt el. |
| lista 2: kulcslefedettség | OK | `naplok/LXXBDB_rokon_kieses_csere.tsv` | Napló: 3 627 adatsor; a TSV-ben 3 627 jelölő 2 180 szócikkben; javítótábla: 3 626 `hivatkozas` sor (egy sor két helyet fed). |
| lista 3: nulla-diff hatóköre | OK | `adat/bdb_vers_jelentes.tsv` | A nulla-diff csak erre a táblára áll, a `poz` és a proveniencia oszlop nélkül. Nem vonatkozik a `bdb_szakasz_hu.tsv`-re és a lapokra (a HAMART-001 változna). |
| lista 4: sorszám-Δ | OK | `adat/`, `konkordancia/` | `bdb_forras_javitas.tsv` +3 626 (bontás: a csere-napló soronként `nyelv` és `mod` oszloppal; alak szerint: „Arabic → Arabic […]” 1 421, „, → […],” 596, „Ethiopic” 462, „Syriac” 368 stb.). `forditasok.tsv` 0, `bdb_szakasz_hu.tsv` 0, `bdb_vers_jelentes.tsv` 0, `licencek.tsv` 0, `BDB_teljes_unabridged.tsv` 0. Összesítő (kategória × darab) napló nincs, csak a soronkénti. |
| lista 5: ⛔ pontok | OK | – | A licenc külön commitban áll; lapgen-futás nyoma a diffben nincs; fizetős újrafordítás nincs (a `modell` és a `datum` változatlan). |

**Az ELTÉRÉS-ek súlyossági sorrendben**

1. **BLOKKOLÓ: a CI piros a head-en.** A három HIBA közül a HAMART-001 a súlyos: a kiadott lap tartalma megváltozna, ehhez kiadás vagy lap-javítás kell, és ez a szerkesztő döntése. A SEMA-kapulista és a PR-cím gépiesen javítható.
2. **KÖZEPES: három igazolt héber szórend-javítás visszaesett** `jelolt_marad`-ra (H0660, H1079, H6490), a jelölő mellékhatásaként.
3. **KÖZEPES: 19 megjelenő magyar sorban maradt árva írásjel** („arám ,”, „szíriai ;”), és a kapu ezt nem látja.
4. **KÖZEPES: hamis jelölők irodalmi címekben**: legalább 15 az angolban, 6 a magyarban; a magyarban a jelölő közben a valódi helyről hiányzik.
5. **KÖZEPES: kimaradt angol jelölések** a `NEM_SZO` kivételek miatt (`have` 7, `as loan-word` 9, továbbiak), és a nem közvetlenül a nyelvnév után maradt árva írásjelek.
6. **APRÓ:** az elavult sorok hash-e változott, és 16 sor hash-e magyar jelölő nélkül frissült; a jelölt sorok száma 2 375, nem 2 483; a licencszöveg maradékai és a rögzítetlen DT-F0a; a kapu-teszt nem próbálja a `maradek()`-ot; a proveniencia `ts` régi dátumot visel.

Nem ellenőrizhető maradt: a `teszt_angol_javitott` (elavult helyi adatbázis), a `teszt_szintek.py`, a két `--ellenoriz` egyezés, és a valódi véletlen minta.

## A menet

*proveniencia: scope=DictBDB.json, BDB_teljes_unabridged.tsv, forditasok.tsv (szotar=BDB) | forras=eszkozok/bdb_rokon_kieses.py (mérés: argumentum nélkül; javítás: --ir) | ts=2026-11-30*

**Modell:** claude-opus-5-5 (kért: Opus). **Döntések:** `naplok/F240_dontesek.md` L8-D1–L8-D4; licenc: DT-F0a (a `dontesek/uj/bdb-kiadvany-dontesek.md`-ben, PR #898).

1. **Mit tudtunk:** a D14 (2026-11-24) nevezte meg a hibaosztályt; mérés a repóban nem volt; a felmérés (#895) becslése 79 sor / 72 Strong (a látható árva írásjel).
2. **A hiba helye a láncban:** a nyers forrásban (`DictBDB.json`) az arab (U+0600–06FF stb.), a szír (U+0700–074F) és az etióp (U+1200–139F) blokk egyetlen karaktere sincs; a nyelvnév és a mögötte álló írásjel vagy glossza megvan. A `_convert_bdb.py` csak a HTML-címkéket bontja, nem ejt ki semmit: a hiány a digitalizálásé (Tim Morton / Eliran Wong), onnan öröklődik a TSV-be, a fordításba és a lapra. A nyers forrásból tehát nem állítható vissza (L8-D1: jelölés most, visszaállítás a Sefariából külön, N-F240c).
3. **Mérés (előtte):** a forrásban a nyelvnév után nem héber szó 3 742 helyen (arab 2 284, etióp 611, szír 847), 2 277 szócikkben; ebből a szabály szerint kiesés 3 631 hely (2 183 szócikk), nem kiesés 281 (nyelvfelsorolás 178, jelzői/hivatkozó szerkezet 93, héber betűs szó 10). A szír írású arámi, a szamaritánus, a mandeus, az újszír és a perzsa szó is kiesett; ezeknél csak az árva írásjel biztos jel: 163 hely. Magyar: 918 nem elavult sorban (888 Strong) árva írásjel a nyelvnév után.
4. **Javítás:** `[…]` jelölő a kiesett szó helyén.
   - Angol forrás: 3 631 hely, 2 183 szócikk. Napló: `naplok/LXXBDB_rokon_kieses_csere.tsv`; arab 2 191, etióp 587, szír 690, arámi 142, szamaritánus 12, perzsa 7, mandeus 1, újszír 1; árva típusú 1 113, glossza előtti 2 518.
   - Javítótábla: 3 626 `hivatkozas` sor, `F240.L8` forrással; a szakasz-nézetben 3 630 jelölő (a H6433-nak nincs szakasz-táblája).
   - Magyar fordítás: 2 389 nem elavult sor szövege változott (2 179 Strong), 3 616 új jelölővel; 5 sorban csak a `forras_hash`. Fizetős újrafordítás nincs, a `modell` és a `datum` változatlan.
   - Újragenerálva: `bdb_szakasz_hu.tsv` és `bdb_vers_jelentes.tsv`. Ez utóbbi `poz`-a a jelölő miatt csúszik; a négy kézi kulcs az új pozíción áll, és a generátor megáll, ha kézi kulcs sort nem talál.
5. **Kapu:** `ellenoriz.py` 50. szabály, a teljes táblán. Az angol szöveg jelölése fixpont: jelöletlen kiesés, árva írásjel, hamis vagy sziglumba tapadt jelölő nem maradhat. A magyarban árva írásjel nem lehet a nyelvnév (arab, etióp, szír, arám/arámi, szíriai, szamaritánus, mandeus, újszír, perzsa) után. A javítás előtti adaton angolul 3 631, magyarul 918 sor sértés, utána 0 / 0. Teszt: `teszt_gyokerok_kapuk.py BdbRokonKiesesKapu` (3 teszt, a `maradek()` fixture-rel).
6. **Lap (L8-D3):** a kiadott HAMART-001 lapon három sor változik, lapjavításként (`adat/lap_javitasok.tsv`, 3 sor), új kiadás nélkül, a szerkesztő végső átnézésére:

   | hely | régi | új |
   |---|---|---|
   | 4.2, H0127 (adámá) feje | „vö. arab, bőr, mint ami simán befed …; √ דם vö. arab bekenni” | „vö. arab […], bőr, mint ami simán befed …; √ דם vö. arab […] bekenni” |
   | 4.2, H7843 (sáchat) feje | „romlottan cselekedni; arab kiirtani; etióp megsérteni, megszegni” | „romlottan cselekedni; arab […] kiirtani; etióp […] megsérteni, megszegni” |
   | 4.8, אֲדָמָה (adámá) | „gyök (√): דם vö. arab bekenni” | „gyök (√): דם vö. arab […] bekenni” |

   Az ISTENTISZT-001 és a TEREMT-001 lap nem változik (repón kívüli próbagenerálás, 2026-11-30); a többi kiadott lapot a CI méri.
7. **Licenc (DT-F0a, külön commitok):** az `adat/licencek.tsv` BDB-sorából kikerült a „— tisztázatlan (…)” rész, a megjegyzés a döntést idézi. Az `allapot` (`kozkincs`) és a `cimke` (`közkincs`) eddig is így állt, ezért a generált nézet nem változik. A `BDB_teljes_unabridged_README.md` és a `BDB_aram_potlas_README.md` licencmondata ugyanígy javult.

## A javítókör (az 1. ellenőrzés tételei)

| # | Súly | Eltérés | Kimenet |
|---|---|---|---|
| 1 | BLOKKOLÓ | CI piros: HAMART-001, SEMA 3.11, `[ELLENŐRZŐ]` cím | **javítva:** L8-D3 lapjavítás (3 sor); `szabalyok.py --kapulista --ir`; a PR címe `[ELLENŐRZŐ] …` |
| 2 | KÖZEPES | három héber szórend-javítás visszaesett (H0660, H1079, H6490) | **javítva:** a hivatkozott-vers-próba (`heber_sorrend.py`) a jelölő nélküli szövegen keres, és a különálló vessző opcionális; a nem-L8 javítótábla-sorok az alappal soronként azonosak (16 827 / 19 271 / 222) |
| 3 | KÖZEPES | 19 magyar árva írásjel („arám”, „szíriai”) | **javítva:** a két alak a szabályban; 0 sor |
| 4 | KÖZEPES | hamis jelölő irodalmi címben (angol ≥ 15, magyar 6) | **javítva:** a sziglumba tapadt név, valamint a szám, a „Versions/Lexicons/Dichter/Heid” és a „Class./Geogr./Reste” utáni név nem nyelvnév; a korábbi hamis jelölőt a szabály leveszi (angol 12 + tapadt, magyar 6); a H2061 és a H2922 magyar jelölője a valódi helyre került |
| 5 | KÖZEPES | kimaradt jelölés (`have`, `as loan-word`, `according`) | **javítva:** a kivétel csak „have distinct”; 19 új hely. **Marad (N-F240c):** a nem közvetlenül a nyelvnév után álló árva írásjel („Arabic & ;”, „in Arabic is , but”, „Aramaic סְאָה,, , ,”); az ellenőr felső becslése 98 TSV-sor, gépi jelölése a szó nélkül nem biztos |
| 6 | APRÓ | elavult sorok hash-e; 16 sor hash-e magyar jelölő nélkül | **javítva:** a 65 elavult sor visszaállt, a hash-ciklus kihagyja őket. **Marad, jelölve:** 25 sorban kevesebb a magyar jelölő, mint az angol (ebből 5-ben nincs egy sem; a fordító ott elhagyta vagy összevonta a nyelvnevet, pl. H4116, H6327, H8040 sz3). Gépi találgatással nem jelöltem; a Sefaria-kör (N-F240c) ezeket a szó beírásával rendezi. |
| 6 | APRÓ | a jelölt sorok száma 2 483 helyett | **javítva a számban:** 2 389 nem elavult sor szövege változott (fent) |
| 6 | APRÓ | licenc-maradékok, DT-F0a | **javítva:** a két README; a DT-F0a a PR #898 döntésfájljában áll (a `szamkiosztas` ott ad számot) |
| 6 | APRÓ | a kapu-teszt nem próbálja a `maradek()`-ot | **javítva:** fixture-teszt |
| 6 | APRÓ | a proveniencia `ts=2026-10-18` az új javítótábla-sorokon | **elvetve:** a `forras_javit.py` rögzített `--ts`-e a tábla minden `hivatkozas` során ugyanaz (az L3 és az L7 sorai is ezt viselik); a sor forrását az `indok` mező nevezi meg (`F240.L8`) |
| 7 | — | `teszt_angol_javitott` | **nem ellenőrizhető helyben:** a teszt a régi `pardes.db`-ből olvas (a D18 szerint olvasó-építés nem indul); a `len(jav) == 271` és a `len(l8) > 2000` átmegy, a 25-ös eltérés a régi adatbázisé |

Saját lelet a javítókörben: a sziglumszűrő első változata az „NSyriac”-ot is tapadtnak vette, és leszedte a jelölőjét (H2263); a szűrő kisbetűre szűkült, a hely újra jelölt.

## Zárás

- **Kész:** a kiesett rokon nyelvi szavak helye jelölt az angol forrásban (3 631) és a magyarban (2 389 sor), árva írásjel 0, kapu (50) és teszt; a HAMART-001 lapjavítása (3 sor); a licencsor (DT-F0a).
- **Ellenőrzés:** `ellenoriz.py` 0 SÉRTÉS (RENDBEN 35, JELENTÉS 15, KÉZI 2); `hu_illeszt.py --ellenoriz` és `bdb_vers_jelentes.py --ellenoriz` bájtra azonos; a nem elavult BDB-sorok `forras_hash`-e mind friss (29 896); `teszt_gyokerok_kapuk.py` OK.
- **Nyitott:** N-F240c (Sefaria-visszaállítás, pilot 20 szócikken, L8-D2); a #904 után az L8-D4 (a `bdb_szakaszok.tsv` 283 hibás angol könyvneve); a 25 hiányos magyar sor és a nem közvetlen árva írásjelek (N-F240c).
- **PR:** #904.
