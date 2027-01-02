ELTÉRÉS: 3 tétel

Tárgy: F241-KI23.9, három kapu. Briefet nem kaptam, a pontok a hívó hat kérdése. Tartomány: `140f5d1f2..f2fa032c4` (4 commit, 9 fájl), PR #1480 (draft, a gyűjtőágra). Szint: nem volt megadva, `teljes`-ként kezelve. Modell: claude-opus-5-6 (kért: opus).

„Egyesített fa”: `git merge-tree --write-tree f2fa032c4 a609a7fa1`, ütközés nélkül (fa: `fd18730df`), saját leválasztott worktree-ben. A worktree eltávolítva, az író munkafája érintetlen.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért `opus`, tényleges claude-opus-5-6; a diff `modell` mezőt nem ír |
| 1a. hash-őr: más hiányzó tábla | OK | `eszkozok/lapgen/regresszio.py` `megszunt_utod` | saját próba hamis repón: `B78 adat/mas.tsv`, `B19 thayer_forras_javitas` hiánya munka és kiadási módban is HIBA |
| 1b. hash-őr: az utód fájlja hiányzik | OK | ua. | munka módban is HIBA (`B17 adat/bdb_szakaszok.tsv (hiányzik)`): az utód saját referencia-sora fogja meg |
| 1c. hash-őr: az utód ÜRES | **ELTÉRÉS 1** | ua. | 0 bájtos és csak fejléces utódnál a munka mód átmegy. Az egyesített fán, kiürített `adat/bdb_szakaszok.tsv`-vel a `hash_or_kapu.py` záró sora `RENDBEN … 172 sor egyezik, 39 eltér`, azonos az ép fáéval; a tábla figyelmeztető sora is ugyanaz. Kiadási mód: HIBA |
| 1d. folt-kapu: más hiányzó tábla | OK | `eszkozok/folt_kapu.py` `fagyasztas_vizsgalat` | a Thayer-tábla törlése HIBA („nem ismert megszűnés”); a régi kódon ugyanez `[]` volt |
| 1e. folt-kapu: az utód hiányzik vagy üres | **ELTÉRÉS 2** | `eszkozok/folt_kapu.py` `MEGSZUNT_TABLAK`, `hianyzo_tablak` | a kivétel az utódot nem nézi, az csak kiírt szöveg. Próba: a B17 tábla + `bdb_szakaszok.tsv` + `bdb_szakasz_hu.tsv` törölve: `[]`; mindkét utód 0 bájtos: `[]` |
| 2. csendes nulla | ELTÉRÉS (az 1. és 2. tétel) | – | a tábla hiánya maga nem néma: a hash-őr figyelmeztet, a `--leltar` „megszűnt, beolvadt” sort ír. Néma marad az utód kiürülése. |
| 3. kiadási mód | OK | `regresszio.py` `hash_or_reszletes` | egyesített fán `hash_or_kapu.py --mod kiadas`: rc=1, az első tétel a B17 „a referencia-sor törlendő”. A „kiadás is engedi” mutánson a teszt bukik |
| 4a. az index az építőével azonos | OK | `eszkozok/sqlite_epit.py:173`, `pardes_sema.sql:257` | a valódi építőúton (`_adat_tablak`) mind a mai, mind az `a609a7fa1` fejlécével: `CREATE INDEX "ix_bdb_szakaszok_0" ON "bdb_szakaszok" (strong)`, azonos a tárolttal |
| 4b. más ág és a `db_friss_or` | **ELTÉRÉS 3** | `eszkozok/olvaso_szerver/teszt_tervor.py:232`, `eszkozok/db_friss_or.py` | `db_friss_or.ellenoriz` két szimulált DB-n: új ág + régi DB rc=1 (hiány), régi ág + új DB rc=1 (többlet); az azonos párok rc=0. A helyi `pardes.db`-n rc=1, egyetlen eltéréssel (`ix_bdb_szakaszok_0`). Közös DB mellett tehát vagy ez az ág, vagy minden régi sémájú ág megáll a `push_elott` elején. Az író jelezte, de megoldás nincs a diffben |
| 5. elvárt szöveg, mérőszám, küszöb | OK, egy megnevezett változással | `teszt_tervor.py:85` | `git diff --numstat`: `adat/`, `konkordancia/`, `naplok/` 0 sor, az `F218_referencia.tsv` változatlan. Egy rögzített szám változott: `ELFOGADOTT_DB` 23 → 22 (szigorítás, a kivétel törlésével). Bővült a `teszt_szerkezet.py` `UTVONAL_KIVETEL` listája 3 útvonallal (lazítás, csak a `regresszio.py`-ra) |
| 6a. tesztek a javítás nélkül: folt-kapu | OK | `eszkozok/teszt_folt_kapu.py` | régi forrás + új teszt: 58-ból 2 FAIL, 1 ERROR. Új forrással 58 OK |
| 6b. tesztek a javítás nélkül: tervor | OK | `teszt_tervor.py` | régi forrás + séma: 2 FAIL (`SCAN bdb_szakaszok`). Újjal 8 OK, 1 kihagyva |
| 6c. tesztek a javítás nélkül: hash-őr | OK | `teszt_regresszio.py` | a régi forráson csak `AttributeError` (hiányzó `JEGYZEK_TSV`), ez nem viselkedési bukás. Ezért öt mutáns: üres kivétel, utódsor-, jegyzék-tiltás- és jegyzék-utód-feltétel nélkül, kiadásban is engedve: mind az öt bukik |
| 6d. `teszt_szerkezet` | OK | `teszt_szerkezet.py:32` | a régi teszt az új forrással bukik (GK-01), az újjal zöld |
| tesztrés | az 1. és 2. tétel része | – | üres utódra egyik kapunak sincs tesztje; hiányzó utódra a folt-kapunak nincs |
| a három bukás az egyesített fán | OK | – | hash-őr munka módban rc szerint RENDBEN; `teszt_tervor` 8 OK; a folt-kapu a megszűnt táblára nem jelez. Marad 2 folt-kapu HIBA (`szotar_hu_javitas.tsv:714`, H8415, és a jelentéssor), ahogy az író írta; a KI23.9-é |
| code-review (`medium 1480`) | OK | – | üres leletlista; a fenti eltéréseket nem ő találta |
| CI a head-re | NEM ELLENŐRIZHETŐ | – | `gh run list`: az `ellenorzes` futás (51383508570) `skipped`; csak a `sablon-osztalykapu` és a `lepes-jelzes` futott, zölden |
| E1–E37, köztük E28 és E56 | NEM ELLENŐRIZHETŐ | – | a `futtat.py`-t nem futtattam: az E28 lapot generál, ez a gépen tiltott. Az író szerint az E56 F1 piros; a `naplok/F241_EGYADAT_TERV_2026-12-22.md:620` ezt láncanként várja |
| A1–A6 | nem érintett | – | a diffben nincs tartalmi réteg |
| ellenőrzőlista 1., 2., 4. | OK | – | törölt adatsor 0; kulcstartomány nem változott; táblánkénti Δ = 0 |
| ellenőrzőlista 3. (nulla-diff hatóköre) | OK | – | az `adat/`, `konkordancia/`, `naplok/` fájljaira áll; az adatbázis sémájára nem (új index) |
| ellenőrzőlista 5. (⛔) | NEM ELLENŐRIZHETŐ | – | briefet nem kaptam |

## Az eltérések, súlyossági sorrendben

1. **Üres utód átmegy a hash-őrön (munka mód).** A hiányzó B17 tábla eddig HIBA volt. Most a hiány elfogadott akkor is, ha az utód 0 bájtos, és a kimenet az ép állapotétól nem különbözik. Lehetséges javítás: a `megszunt_utod` csak nem üres (a fejlécen túl adatsort tartalmazó) utódot fogadjon el, teszttel.
2. **A folt-kapu nem nézi az utódokat.** Hiányzó utódra a hash-őr még bukik, üresre munka módban egyik sem. Lehetséges javítás: a `MEGSZUNT_TABLAK` értéke útvonallista legyen, és a kapu kérje a meglétüket és a nem üres voltukat.
3. **A közös adatbázis egyszerre csak az egyik sémát szolgálja ki.** Az újraépítés időpontja és a többi nyitott ág teendője döntést kér. Nem kódhiba, de a merge következménye.

## Jelzés, nem eltérés (a diffen kívül vagy régi)

- A KI23.9 a `bdb_szakaszok` táblához `eredet` oszlopot ad (`a609a7fa1`), a tárolt séma ott sem tartalmazza. Az összefésülés után épített DB-n a `db_friss_or` a táblára is „eltérés”-t adna. Az új index-teszt ezt nem látja, mert csak az indexet veti össze.
- Leltározott tábla kiürítését (a fájl megmarad, 0 bájt) a folt-kapu diffvizsgálata nem jelzi (Thayer- és B17-próba: `[]`). A régi kódban sincs erre ág; a `test_valodi_leltar_kulcsoszlopai` viszont a valódi fán megköveteli a sorokat.
- A B17 tábla törlése és tartalmában átírt, más nevű fájl hozzáadása átmegy (`[]`), mert a git nem látja átnevezésnek.
- `eszkozok/elszamolas/elszamolas.py:164`: a hiányzó fájl üres lista, ezért a B17 megszűnése után ott csendes nulla lesz. Az író jelezte, kódolvasással igaz.

## Mit futtattam, mit nem

Lapgenerálás és lapgen-tesztsor nem futott. A lapgen tesztjeiből három megnevezett, könnyű eset futott (két `test_hash_or_*` és a `test_gk01_adat_utvonal_csak_a_jegyzekbol`). Az író többi tesztszámát (`teszt_regresszio` 34, `teszt_szerkezet` 14, `teszt_sqlite_epit`, olvasó-tesztek) nem ellenőriztem. A próbaszkriptek: `C:/Users/bases/AppData/Local/Temp/claude/s/796864410399/scratchpad/` (`proba_hash.py`, `proba_folt.py`, `proba_db.py`, `futt.py`); ott maradtak.

## Javítás (a kódoló, claude-opus-5-6, 2026-12-23)

- **1. eltérés:** `eszkozok/lapgen/regresszio.py` `megszunt_utod`: utód csak létező, a fejlécen túl adatsort is tartalmazó fájl; különben a megszűnt bemenet munka és kiadási módban is HIBA. Teszt: `test_hash_or_ures_utod_hiba`.
- **2. eltérés:** `eszkozok/folt_kapu.py` `MEGSZUNT_TABLAK` útvonallista, `hianyzo_utodok`: minden utódnak állnia kell, adatsorral; különben HIBA, az utód nevével, a `--leltar` módban is. Tesztek: `test_ismert_megszunes_hianyzo_vagy_ures_utodja_bukik`, `test_korabban_megszunt_tabla_utodja_kesobb_sem_urulhet_ki`, `test_valodi_leltar_kulcsoszlopai` (bővítve).
