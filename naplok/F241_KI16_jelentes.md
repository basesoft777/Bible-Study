# F241 KI16 — jelentés (részlet)

## Független ellenőrzés — KI16.5a, 1. ellenőrzés

*Az ellenőr jelentése szó szerint (a kapitány, 2026-12-21); besorolás: mindhárom ELTÉRÉS javítandó, javítva a következő előtti commitban; újraellenőrzés nincs (D46 4.).*

ELTÉRÉS: 3 tétel
Ellenőrzött PR: #1363 (F241-KI16.5a), tartomány 40c71ad28..eb98a4ac5, teljes szint. A modellem claude-opus-5-5. A kért modellt nem láttam, mert a fejléc `model` mezője nem jutott el hozzám.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. kérdés: `--ok` nélkül változatlan-e a kimenet | OK | adat.py:645-653, generator.py:564-570, proza.py:221-224 | `git diff 40c71ad28..eb98a4ac5`: az `--ok` nélküli ág ugyanazokat a sztringeket írja ki, ugyanabban a sorrendben. A szűrés a számlálás után hat: a generator.py a `szamok`-at minden okra kiszámolja, az adat.py a `talalatok`-at szűretlenül. A modulösszeg tehát nem változik. |
| 2. kérdés: dupla számolás | OK | adat.py:283-320, generator.py:179-505, proza.py:145 | `git show eb98a4ac5:… \| grep append((`: a `talalatok` minden találathoz pontosan egy okot rendel, és ez mindig egy betű szerinti `OK_IDK`-elem. Az okonkénti darabszámok ezért hézag és átfedés nélkül adják ki a `len`-t. |
| 2. kérdés: valódi adaton fut-e a 18 / 55 / 2 teszt | NEM ELLENŐRIZHETŐ | teszt_adat.py:327, teszt_generator.py:373, teszt_proza.py:184 | A teszt `skipUnless` feltétellel csak akkor fut, ha a `D:/Claude/scratch-ki14/lap` megvan. Fixtúrás változat nincs. `gh run view 50880933500 --log`: a `ki16_szamlalo` tesztjei csak a változott fájlok listájában szerepelnek, futás nem látszik. A head kódját ág váltása nélkül nem tudtam futtatni. |
| 3. kérdés: ismeretlen ok, kilépés 2 | ELTÉRÉS (kicsi) | adat.py:628-636 | Az adat.py az `--ok`-ot csak az `--epit-l11` korai visszatérése után ellenőrzi, ezért `--epit-l11 --ok XYZ` 0-val lép ki. A generator.py és a proza.py a `parse_args` után azonnal ellenőriz. |
| 3. kérdés: kis- és nagybetű, ékezet | OK | mindhárom modul | Mindhárom modul ugyanazt a pontos, kis- és nagybetűt megkülönböztető `a.ok not in OK_IDK` vizsgálatot végzi, normalizálás nélkül. Minden ok-azonosító ASCII. Megjegyzés: a proza.py záró sora `--ok` nélkül `ÖSSZES`, vele `OSSZES`. |
| proza.py: valódi szűrés | ELTÉRÉS | proza.py:217-223 | `--ok` mellett a ciklus továbbra is minden `OK_IDK`-elemen fut, és az `OSSZES` a szűretlen `len(osszes)`. Ez ma csak azért helyes, mert `OK_IDK = ('PROZA-TENY',)` (proza.py:89). Második ok felvételekor az ok összege helyett a modulösszeget adná. |
| code-review (medium): `--ok` együtt a `--proba-ki15`-tel | ELTÉRÉS | adat.py:655-661, generator.py:578-595, proza.py:232-241 | A skill lelete, a kódot magam is elolvastam és igazoltam. A súgó azt ígéri, hogy „az utolsó kiírt egész az ok összege”, de az `OSSZES` után a próba sorai jönnek: az adat.py-ban a `PROBA\t<n> sor`, a generator.py-ban a `sor_ki14`. A próba nem szűr az okra, és a visszatérési kód is minden okból számolódik. A `hibaokok.tsv` mai parancsait nem érinti, mert ott nincs próba. |
| 4. kérdés: CLAUDE.md-kapuk | OK | adat.py:119-122, generator.py:112-115, proza.py:84-87, tesztek:10-21 | `grep reconfigure\|import csv`: mind a 6 változott fájlban megvan az utf-8 wrapper, és sehol nincs `csv`. |
| CI | OK | (nincs fájlsor) | `gh run list --branch claude/f241-ki16-5a-ok-kapcsolo`: az `ellenorzes`, a `lepes-jelzes` és a `sablon-osztalykapu` futás `headSha` = eb98a4ac5, mindhárom success. |
| A1–A6, adattáblák Δ | nincs tárgy | (nincs fájlsor) | `git diff --stat`: a diff csak 6 `eszkozok/ki16_szamlalo/*.py` fájlt érint, `.tsv`-t és generált fájlt nem. |

Az eltérések súlyossági sorrendben:
1. `--ok` együtt a `--proba-ki15`-tel: a súgó ígérete hamis, és a visszatérési kód sem szűr az okra.
2. proza.py: az `--ok` nem szűr; ma csak azért helyes, mert a modulnak egyetlen oka van.
3. adat.py: `--epit-l11` mellett az ismeretlen `--ok` 0-val lép ki.

A 18 / 55 / 2 egyezés a CI-ben nem bizonyított, mert a tesztek valódi lap hiányában kimaradnak.


## Független ellenőrzés — KI16.5, 1. ellenőrzés

*Az ellenőr (`fuggetlen-ellenor`, Opus 5.5) jelentése szó szerint, a #1360-on (a 7045c975c..c850fcf21 fejen); besorolás: a 4 ELTÉRÉS közül az OSHL-BDB és THAYER-OCR leírás, valamint a proveniencia-fej javítva (a besorolás szövegével); a PROZA-TENY `lanc_pont` a kapitány döntése szerint `generator` marad, a megjegyzés a `leiras` végén; újraellenőrzés nincs (D46 4.).*

ELTÉRÉS: 4 tétel
Brief: naplok/F241_KI16_TERV_2026-12-21.md (KI16.5) · 7cbe99c96..c850fcf21. A fej nem „7bb…”: `git rev-parse HEAD` = c850fcf21. Modell: claude-opus-5-5. A tervben kért ellenőrző Opus, a két egyezik.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| CI | OK | – | `gh run view 50878889122`: headSha c850fcf21, success, mind a 8 job zöld |
| (1) a lista, a tábla és az újraszámolás | OK | adat/lap_hibaszam.tsv, naplok/KI16_meres/lapmeres/7045c97.tsv | `ki16_szamlalo/{generator,adat,proza}.py --elonezet D:/Claude/scratch-ki16/lap`: a 18, 55 és 2 találat (ok, lap) bontásban mind az 56 sorral egyezik (diff üres). A lista (ok, lap) szerint összesítve 75 sor, ez megfelel a tábla nem nulla sorainak. A `sha256sum` mind a négy lapon egyezik a `lap_sha256` oszloppal |
| (2) a KI14-es lap és a ki15-lista | OK | naplok/KI16_meres/ki15_leletek.tsv | A scratch-ki14 lapon a 18/55/2 mind az 56 (ok, lap) sorban azonos (diff üres). A vizsgalista mind a 34 sora (ok, lap, sor) szerint benne van a lapmérés listájában. Megjegyzés: az I26-os sor második sorszáma (1444) nincs a listában, de a mondat egyik lap 1444. sorában sem áll (`grep -c` = 0), tehát a vizsgalista sorszáma hibás, nem a mérőé |
| (3) OSHL-BDB leírás | ELTÉRÉS | adat/hibaokok.tsv:38 | A sor szerint „a BDB nem héber szócikkéből gyököt állít”. A besorolás (naplok/F241_KI15_besorolas_2026-12-21.md:25) mást mond: forrásnév-tévesztés, az OSHL gyökét `Forras.BDB_GYOK` alatt adja ki. A leírás tehát más okot állít |
| (3) THAYER-OCR leírás | ELTÉRÉS | adat/hibaokok.tsv:43 | Az „írásirány-hiba” állításnak nincs forrása: sem a terv 3. pontja, sem a besorolás (:19, „szövegcsere”), sem a vizsgalista nem említi. A „szövegcsere” szót a parancs a hármon `-c` kapcsolóval nézte; mindhárom 0 találatot adott |
| (3) a többi 12 leírás | OK | adat/hibaokok.tsv:35–37, 39–42, 44–48 | Mind a terv, ill. a besorolás (:17–21, :28) szerint. Megjegyzés: a PROZA-TENY (I22) és a THAYER-OCR (H12) leírása hibát állít, holott a mérő saját TSV-je mindkettőt NEM IGAZOLT-nak ítéli (naplok/K54_meres/PROZA-TENY__2026-12-21.tsv, THAYER-OCR__…). A terv mindkettőt felsorolja, ezért nem ELTÉRÉS |
| (3) a hibaokok proveniencia-sora | ELTÉRÉS | adat/hibaokok.tsv:35–48 | A sor szerint a mérés „a main 7cbe99c96 fején” készült. A tábla `fej` mezője és a c850fcf21 üzenete szerint a mért fej a 7045c975c. A K54 TSV-k első sora („main 7cbe99c96”) ugyanígy elavult |
| PROZA-TENY `lanc_pont` | ELTÉRÉS | adat/hibaokok.tsv:48 | Az érték `generator`, a terv 3. pontja szerint a réteg próza. A SEMA 2.88 felsorolt értékei között nincs próza (adat/SEMA.md:3066), ezért ez sémahiány; a szerkesztőnek dönteni kell |
| (4) E51 és E49 | OK | adat/szamlalo_meresek.tsv:35–48 | `szamlalo_pontossag.py --allapot`: 0 HIBA, rc=0 (az új sorokra csak „kis minta” jelzés jön). `folt_kapu.py`: RENDBEN. Ítéletek: az L11-ben 30 VALÓDI és 3 NEM ELDÖNTHETŐ; a PROZA-TENY és a THAYER-OCR soraiban 1 VALÓDI, 1 NEM ELDÖNTHETŐ, 1 MEGTALÁLT, 1 NEM IGAZOLT. Így a pontosság és a teljesség 1.00 a gép szerint helyes |
| (5) E56 | OK | – | `lap_hibaszam.py --kapu --alap origin/main --elonezet-gyoker D:/Claude/scratch-ki16`: „E56: ZÖLD”, rc=0 |
| (6) lapbemenet | OK | – | `git diff --name-only`: a naplókon kívül csak adat/hibaokok.tsv, adat/lap_hibaszam.tsv és adat/szamlalo_meresek.tsv változott. A 7045c975c..HEAD között csak a lap_hibaszam.tsv változott, és a lista fájlja 7cbe99c.tsv-ről 7045c97.tsv-re nevet cserélt |
| VPS-generálás a PR fejéről | NEM ELLENŐRIZHETŐ | – | Csak a sha egyezik; magát a generálást nem futtattam (lapgen tiltva) |
| ⛔ és a G/D pontok | OK | – | Lapgen nem futott, a generátorhoz, az adathoz és a prózához nem nyúlt a PR. Az A3–A6 nem vonatkozik rá: a diffben nincs tartalmi réteg |

Súlyossági sorrend: 1. OSHL-BDB, a leírás más okot állít (:38). 2. A proveniencia rossz fejet nevez meg (:35–48). 3. THAYER-OCR, „írásirány” forrás nélkül (:43). 4. PROZA-TENY `lanc_pont` (:48, sémahiány).

Ismert, nem számoltam bele: a `szamlalo` oszlop helyi útvonalú modulparancs, utolsó kiírt egésze 18/55/2, nem az okonkénti `elotte`. Ezen felül a THAYER-OCR és a régi THAYER-FORRAS-OCR (hibaokok.tsv:4) ugyanaz az ok két sorban; a nevet a terv adta.

## Független ellenőrzés — KI16.4 Codex-javítás, 1. ellenőrzés

A `fuggetlen-ellenor` (Opus) jelentése szó szerint (a #1359 base..head diffjére; az átadóból átvéve): ELTÉRÉS: 7 tétel.

A #1359 CI-je bukik: az E56 F1 „a diff lapbemenetet érint (adat/SEMA.md)”. A 19 lelet közül javítva: 3 (olvashatatlan alapnál nincs teszt), 4, 6, 7, 9, 10, 13–19; csak részben: 2, 5, 11, 12; 8 javítva, de E1-et okoz. Az 1. elfogadott maradék (SEMA 2.105).

- **E1 (súlyos, álpozitív):** `eszkozok/lap_hibaszam.py:108` — a `FAJLNEV_RX` kiterjesztés-feloldása miatt az `adat/SEMA.md`, az `adat/kulso/LICENC.md` és öt `adat/karoli_modern/*_hivasok.jsonl` lapbemenetnek számít (a `lexikon_general.py` megjegyzései említik). Javítás: a név szerinti felismerés csak a lapkód nem-megjegyzés szövegében / csak adat-kiterjesztésekre (`.tsv .txt .json .csv`, a régi lista), vagy a `NEM_LAPBEMENET` bővítése `.md`-vel; teszt a SEMA.md-re.
- **E2 (álnegatív, 5. lelet):** átnevezésnél (`git mv adat/be.tsv adat/regi_be.tsv`) a `git diff --name-only` csak az új utat adja (`lap_hibaszam.py:177,806`) → a régi (törölt) bemenet nem számít. Javítás: `--name-status`/`--no-renames` a diffhez; teszt `git mv`-vel.
- **E3 (regresszió, 2. lelet):** a repóban semmi nem írja a `FEJ` fájlt (a VPS-szkriptnek kell); `:840-844` pontos egyezést kér a tábla fejével (a mérés után egy csak dokumentumot érintő commit után ugyanazok a lapok F2-t adnak, pedig a lapbemenet nem változott); `:225` a BOM-os `FEJ`-et elutasítja. Javítás: a `FEJ` legyen a mért fej *őse vagy egyenlője úgy, hogy közte nincs lapbemenet-változás* (az F1 szabályával), BOM-tűrés (`utf-8-sig`); a SEMA „kizárja” szavát puhítani; a VPS-szkript írja a FEJ-et.
- **E4 (12. lelet):** `:627-628` részszöveg-egyezés („KI-ATLAG nem HAMART-0010” elfogad egy (KI-ATLAG, HAMART-001) kivételt). Javítás: szóhatáros egyezés (`\b`/`(?<![\w-])…(?![\w-])`).
- **E5 (11. lelet):** `:530` az „xx xx xx xx xx xx xx xx” idézet átmegy. Javítás: különböző szavak minimuma / karakterváltozatosság.
- **E6 (kicsi álpozitív):** `:393-395` a `modulok` halmazba minden importált név bekerül (`os`, `json`), emiatt egy nem kapcsolódó törölt `eszkozok/<név>.py` is F1. Javítás: csak a lapgen-lánc modulnevei.
- **E7 (kicsi):** `:752-753,757-758`: hibás alap-tábla / hibás `kesz` esetén a javító PR is ugyanahhoz az alaphoz mérődik; nincs kijárat. Javítás: kijárat (ha az alap hibás, a PR táblája legyen hibátlan: F3 csak az új hibára).

Az ellenőr szerint a `szabalyok.py` változása más kaput nem ront; a push-eseményen az E56 `[]`. Újraellenőrzés nincs (D46 4.): a javítást teszt igazolja; a maradékról a kapitány dönt. Az E1 azonnali, mert emiatt a #1359 és minden későbbi SEMA-módosító PR bukna.

**A javítás (KI16.4, a kapitány besorolása szerint):** E1–E6 javítva, mindegyikre teszt (`OpusKor1`, 99 teszt OK); E7: KU6, kiadás utánra. A `test_f1_mas_kiterjesztesu_adat` `.yaml` helyett `.json`-nal fut (kapitányi döntés: az `adat/` és a `konkordancia/` alatt nincs követett `.yaml`; a mérce `.tsv .txt .json .csv`). Újraellenőrzés nincs (D46 4.).

## Független ellenőrzés — KI16.6, 1. ellenőrzés

*Az ellenőr (`fuggetlen-ellenor`, Opus 5.5) jelentése szó szerint, a #1357-en (e725f3c92..49d4ca579). Besorolás és javítás (a javító utód, claude-opus-5-5): az 1. (E51) javítva: a hét kész ok mérése a mért lapokon (`naplok/K54_meres/<OK>__2026-12-21_ki166.tsv`, az `adat/szamlalo_meresek.tsv` hét sora; `szamlalo_pontossag.py --alap origin/main`: 0 HIBA). A 2. (E46) javítva: `lapgen_terkep.py --ir`. Az 5. javítva: a 624167c.tsv visszaállítva. A 3. (név) és a 4. (Károli-export) tartalmi kérdés, a kapitányhoz ment (2026-12-21). Utána a main beolvasztva (10d70c24f): `futtat.py` (E28 szűkítve) 0 HIBA, E56 ZÖLD. Újraellenőrzés nincs (D46 4.).*

ELTÉRÉS: 5 tétel
F241 KI16.6 (PR #1357), e725f3c92..49d4ca579 · modell: Opus 5.5 (claude-opus-5-5); a 11 commit Co-Authored-By sora is Opus 5.5 · CI: a fejre nincs lefutott `ellenorzes` (a 50891193209 megszakítva, az 50891193238 kihagyva), ezért helyben futtattam: `PARDES_E28_CSAK=NINCS-LAP futtat.py --valtozott <diff> --diff-alap e725f3c92 --diff-fej 49d4ca579 --minta 40` → exit 1. Az E28-at a lapgen-tilalom miatt szűkítettem.

**Eltérések, súlyosság szerint**
1. CI-hiba, E51 (14 HIBA): `adat/szamlalo_meresek.tsv:35–41`.
   - A hét okhoz nincs friss mérés. A futtat.py kimenete: „KI-ATLAG: a mérés 3 találatot ítél, a számláló ma 0” (a többi ok ugyanígy: 1, 6, 1, 2, 1, 4).
   - Ugyanitt: „a mérő TSV (naplok/K54_meres/<OK>__2026-12-21.tsv) nem szerepel a diffben”.
   - Javaslat: újramérés, majd a hét sor és a hét mérő-TSV a PR-ba. A mérési tábla az írható listán van.
2. CI-hiba, E46 (HIBA): `eszkozok/lapgen/TERKEP.md:6` elavult.
   - A térkép 1191 sablonkulcsot és `s9(171)`-et ír, a tábla viszont 1190 sort ad (1185 → 1191 → 1190; `git show <rev>:adat/lapgen_sablonok.tsv | wc`).
   - Ok: a 42a3be9e8 kivette a `s9.lxx.ritka.tocsalad` sort, a térkép ezután nem frissült.
   - Javaslat: `python eszkozok/lapgen_terkep.py --ir`, majd commit.
3. A név a szerkesztőre vár: `dontesek/uj/f241-ki16-6-generator.md:2` (DT1232) „Biblia-Lexikon”-t rögzít.
   - Ez ütközik a DT899 (a) ponttal (`DONTESEK.md:867`). Ott a név „**Biblialex**”, a szerkesztő szó szerint: „biblialex / és nem bibleex”. Az N220 (`NYITOTT_FELADATOK.md:1040`) is nyitva maradt.
   - A DT1232 nem hivatkozik a DT899-re. Az általa idézett szerkesztői mondat („mehet, indítsd a két gazdát”) nem tartalmaz nevet. A „Biblia-Lexikon” csak a kapitány összefoglalójában áll (`naplok/F241_IRANYITAS.md:473`).
   - Javaslat: a szerkesztő mondja ki a nevet szó szerint. A DT1232 ezután rögzítse, hogy a DT899 névrészét váltja, és az N220 frissüljön.
4. A névcsere túlnyúlik a döntésen, a Károli-adatkészletekre is (a code-review lelete, igazolva).
   - A `eszkozok/karoli_strong_export.py:59-60,80-82,409-410` és a `karoli_modern_export.py:57-58` a `NM.LEXIKON_CIM_HU/EN`-t olvassa.
   - A commitolt `nyilt_karoli_modern/CITATION.cff:32` és `data/*.tsv` fejléce még „Logosz” (`git grep -i logosz -- nyilt_karoli_*`).
   - A következő export átnevezi a DOI-val lefoglalt adatkészleteket (24141884, 24141950). A DT1232 csak a lapot és a nyílt magot nevezi meg.
   - Javaslat: döntés a hatókörről, vagy a Károli-csomagok külön állandót kapnak.
5. Alacsony súlyú: a PR a `naplok/KI16_meres/lapmeres/624167c.tsv`-t (a KI16.5 alapmérés találatlistája) átnevezte és felülírta `580e01e.tsv`-re (`git diff -M`: rename, 1+/19−).
   - A `lap_hibaszam.py` ezt nem igényli (csak a `lista_ut(fej)`-et írja, törölni nem töröl).
   - Javaslat: a 624167c.tsv visszaállítása vagy `archivum/`-ba helyezése.

**Ami rendben van**
- **Kapu:** `lap_hibaszam.py --kapu --alap origin/main --elonezet-gyoker D:/Claude/scratch-ki16 --zart <7 ok>` → a hét ok mind a négy lapon KÉSZ, „E56: ZÖLD”. Az `adat/lap_hibaszam.tsv` hét × négy sora 0, fej=580e01eca.
- **Lapdiff** (`git diff --no-index --word-diff` a scratch-ki16-alap165 és a scratch-ki16 között): csak a hét ok mondatai változtak, mellette a ts-hashek.
  - F-TART (H1372, I702, I808) és LXX-TOCSALAD (H3050, H3052): szó szerint a D7 A-változat. A tartományban kötőjel áll, ahogy a DT1231 előírja („a lap kötőjele”). A H3047-es sorban is megjelennek a tagok (ἐπικατάρατος, καταράομαι, κατάρα); ezt a D7 A-változat előre jelezte.
  - KI-ATLAG: 1840/49 → 38, 599/20 → 30, 1740/11 → 158; a TEREMT-lapon (144/43) küszöb alatt nincs mondat. A számlálót a lap 1.3-as „Megvizsgált versek összesen” sora adja.
  - LXX-TOKEN: `lekerdez.py scan H7121 --szakasz "Jóel 2:32"` → 2 előfordulás, a H8034 → 1. Az יִקְרָא a formula tokenje, helyes.
  - EREDET-SZURO: „Thayer szerint: κατά, ἄρα”. OSHL-BDB: „Az OSHL szerint” mind a 11 helyen.
  - Új hamis mondatot nem találtam.
- **hibaokok.tsv:** a hét sor `utana 0`, `kesz`, a proveniencia hozzáfűzve. Apróság: a forrásban `<a fej lapjai>` helyőrző áll az út helyett.
- **Mérő:** az `eszkozok/ki16_szamlalo/` nincs a diffben (`--numstat`), tehát a diff nem írja (E56 F6).
- **Tesztek:**
  - teszt_kartya 70 teszt, 1 bukás: a main-en is ismert `BdbJelekFeloldasa`.
  - teszt_kizart, teszt_lxx, teszt_s9_hatastortenet, teszt_szo_eredet_lap, teszt_kolofon, teszt_f270_d: mind OK.
  - teszt_nyilt_mag 97 teszt, 3 bukás: az ismert BELSO, LYUK és a „lezárt kiadás”, egyik sem a névhez kötött.
  - teszt_karoli_strong_export: 35 OK.
  - A `teszt_futtat.py --diff`-et nem futtattam (az olvasó-szervert a diff nem érinti): ez NEM ELLENŐRIZHETŐ.
- **code-review (medium), további két lelet:**
  - (a) Elvetve: a `kartya.py:869-871` `if tart:` miatt üres tartománylista nem kerülhet be, így a `_tartomany_helyek` ValueError-ja nem következik be.
  - (b) Tudatos döntés: a meghatározás nélküli tartomány-pont SablonHibát ad (`kartya_lap.py:338-339` → `md/kartya.py:_tartomany_pont`), ahogy a DT1231 előírja. Mind a 9 lexikonlap be van fagyasztva (`adat/lap_befagyasztas.tsv`), ezért ma nem áll le tőle generálás; egy későbbi lap újraírásakor viszont megállíthatja a generálást.
- **Táblasorok (Δ):** hibaokok 46→46, lap_hibaszam 56→56, lapgen_sablonok 1185→1190 (+5), olvasoi_nevtabla 337→337. Mind 10 alatt; a konkordancia/ nem változott.
- **A1–A6:** a diffben nincs tanulmány- vagy forrásréteg, az A3–A5 nem alkalmazható. E12–E15: 0 találat. E35: 31 JELENTES; a nyílt magot a main-en az Action generálja, ez várt.

## KI16-K — a foltozás kivédése (kapu-PR, 2026-12-22)

**Hibajavítás (ok):** 0; folt (kézi sor/kivétel): 0

**Mért lelet:** 27 hiba a `--ki18-kapu`-n az új kész-feltétellel (a main-en 13): F1 elavult mérés 1, F4 javítatlan találat 12, F8 szűk hatókörű számláló 14. A 14-ből 6 `lap`, 8 `lista`. A kapitány döntése (2026-12-22): a kapu szigorú marad, a 14 számláló bővítése külön feladat.

modell: claude-opus-5-5 → claude-opus-5-6 menet közben, a szerkesztő alapértelmezés-váltása szerint.

- **Számok az új feltétellel:** a BDB-ZAROJEL `kesz` → `nyitott`, maradék 519; a BDB-KONYVFELOLDAS maradéka 0 → 201 (198 kivételsor). A többi 8 `kesz` ok számlálója újramérve 0, kivétel nélkül.
- **Nem mért:** az 519 és a 200 visszaszámított találat pontossága (E51 `n=0`, ill. `n=1`); a `hibaokok.tsv` KI16-on kívüli okai laponként; hogy a nyers forrást csak az import olvassa-e.
- **Az előd mérésének kiegészítése:** a 20 újranyitott okból mind a 20 az E51-en bukott volna („nyitott ok 0-s számlálóval”); a szűk hatókörű számláló 0-ja ott most jelzés.
- **Tesztbukások oka:** a `ki16_szamlalo/teszt_adat.py` három bukását (köztük a K-INDOK és a CLI-kód) az előd diffje okozta, a visszavont javítótábla-fejléc; a visszavonás óta 31 teszt zöld. A `bdb_jelolt/teszt_bont.py` `test_hivatkozas_kezi` az előd mérése szerint a main-en is bukik (a H7121 sora hiányzik a várt listából); itt nem futott újra.
- **Következmény a taskokra:** a KI16.6, KI16.7 és KI16.8 a mai számlálókkal nem lehet KÉSZ, mert a 14 ok egyikének számlálója sem teljes hatókörű; a kapitány döntése szerint ez így marad (lásd a javítókört).
- **Elutasított út:** a `bdb_forras_kezi.tsv` (új javítóréteg) visszavonva; a `forras_javit.py` és a két generált tábla a main-nel azonos.
- **A #1397 beolvasztása után (f1579c888):** a `--ki18-kapu` ma is 27 (F1 1, F4 12, F8 14); a két kiadandó lap hibaszáma a javított mérővel HAMART-001 35, ISTENTISZT-001 25 (előtte 29 és 23).
- **Újramérés (fej 6867197e7, a #1404 és a #1401 után; VPS gépsor, egy generálás, csak mérésre):** mind az 56 (ok, lap) szám változatlan, az E56 `--kapu` ZÖLD, a `--ki18-kapu` 26 hibával bukik (F1 0, F4 12, F8 14). A négy lap tartalma a bemenet-lenyomatot kivéve azonos az előző mérttel. Ok: a diff a `hibaokok.tsv`-t (B83, lapbemenet) írja, ezért az E56 F1 friss mérést kért. A próbaeszköz lapkapuja 1-es kóddal zárt (HAMART 4, ISTENTISZT 3, TEREMT 2 találat); ugyanennyit adott a main mérését adó 95d1d1685 futása is.

## Független ellenőrzés — KI16-K, 1. ellenőrzés

ELTÉRÉS: 15 tétel

Brief: `KI16K_utod_szukitett_brief.md` (vele a `KI16_folt_kapu_brief.md` 2. kiegészítésének 2. és 4. pontja, valamint a 3. kiegészítés). Tartomány: `34f7f5bc7..698da7eeb`, PR #1378. Szint: teljes.
Modell: claude-opus-5-6 (kért: `opus`, a `.claude/agents/fuggetlen-ellenor.md` 5. sora szerint). A `/code-review medium` lefutott. Csak azt vettem át belőle, amit saját próbával vagy a kód olvasásával igazoltam.

A „próba” ideiglenes git-repó a rendszer temp mappájában, a `teszt_folt_kapu.py`, ill. a `teszt_lap_hibaszam.py` saját vázával. Követett fájl nem változott (`git status --short`: üres).

### Leletek, súlyosság szerint

**Fontos**

1. **A befagyasztás más kódalakkal megkerülhető** — `eszkozok/folt_kapu.py:78`, `:212-219`, `:444-453`.
   - Eset: ezeknél az E49 0 hibát ad.
     - Új szótár: `X_JAVITAS = (('a','b'),)`, `dict(a='b')`, dict-comprehension, `json.loads(…)`.
     - A `forras_javit.py`-ban: `KEZI += […]`, `KEZI.append(…)`, `KEZI = […] + […]`, `KEZI_UJ = ((…),)`.
     - Új tábla: `adat/uj_javitasok.tsv`, `adat/javitasok_bdb.tsv`.
     - Leltározott tábla átnevezése a névmintán kívülre.
   - Bizonyíték: próba. A kontrollesetek (lista-literál, `adat/uj_javitas.tsv`) 1-1 hibát adnak. A SEMA 2.89 a névmintán kívüli nevet és az `update()`-et kimondja, a fenti kódalakokat nem.
   - Javaslat:
     - A névmintás állandó bármely értékkel legyen HIBA, kivéve a szöveg- és számliterált és a kihagyott neveket.
     - A KEZI-neveken az `AugAssign` és az `append`/`extend`/`insert` hívás is legyen HIBA.
     - A regex fogadja a `javitasok` alakot; az `adat/lap_javitasok.tsv` legyen név szerint kizárva.
     - Leltározott tábla eltűnésekor a kapu nézze az átnevezést (`-M`).

2. **Kétszer álló kivételkulccsal a kivétel mégis nulláz** — `eszkozok/folt_kapu.py:228` (`setdefault`: csak az első sor számít), `eszkozok/folt_szamlalo.py:905-911` (minden sort olvas).
   - Eset: a meglévő `BDB-ZAROJEL / H0001 / - / -` sor mellé új sor kerül ugyanazzal a kulccsal, `forras-egyedi` osztállyal és kitöltött `besorolta`-val. Az E49 csak a régi sort látja, a számláló az újat igazoltnak veszi, és kiveszi a fő értékből. Így az 519 soronként 0-ra vihető.
   - Bizonyíték: a „3 kétszer álló kivételkulcs” próba 0 hibát ad, jelentéssor nélkül is; a számláló oldala kódolvasás. A mai táblában nincs ismétlődő kulcs (717 sor).
   - Javaslat: az ismétlődő kulcs legyen HIBA a két kivételtáblában és a `tabla_tartalma`-ban is.

3. **Régi „Hibajavítás (ok)” sor is kielégíti a kaput** — `eszkozok/folt_kapu.py:613-618`.
   - Eset: a függvény a változott jelentés minden szakaszát nézi, nem csak a diffben hozzáadott sort. A `naplok/F241_KI16_jelentes.md` most kap ilyen sort. Egy későbbi PR, amely javítósort hoz, és ebben a fájlban bármit módosít, új jelentéssor nélkül is zöld.
   - Bizonyíték: 1. próba, 0 hiba.
   - Javaslat: csak a `_hozzaadott_sorok` között álló sor számítson.

4. **Az M a kézi sorokat nem méri** — `eszkozok/folt_kapu.py:663`, `BRIEF_SABLON.md:94`.
   - Eset: 30 új, okhoz kötött Thayer-javítósor mellett a „folt: 0” átmegy. A `BRIEF_SABLON.md` szerint M az új vagy módosult kézi sorok **és** kivételsorok száma. A gépi rész csak a kivételt méri; ezt a sablon ki is mondja, de a szabály fele így védtelen.
   - Bizonyíték: 2. próba, 0 hiba.
   - Javaslat: a küszöb `len(valtozott) + kivetel_db` legyen, a tesztek jelentéssorával együtt.

5. **A két SEMA-visszavonás közül az egyik elmaradt** — `adat/SEMA.md:1458`.
   - Eset: a szöveg ma „a 2.107 kézi tábla `KEZI_SZOVEG` soraiból”, a main-en „a `forras_javit.py` `KEZI_SZOVEG` listájából”. Ilyen tábla nincs, a 2.107 ma a `task_kontextus.tsv` naplója.
   - Bizonyíték: `git show 34f7f5bc7:adat/SEMA.md` és a fej 1458. sora összevetve.
   - Javaslat: a sor vissza a main szövegére.

**Közepes**

6. **A KI16.6, a KI16.7 és a KI16.8 a mai számlálókkal nem lehet KÉSZ** — `eszkozok/terv_futtat.py:1456-1480`, `adat/terv_taskok.tsv:8-10`.
   - Eset: a `--zart` lista mind a 14 oka `lap` vagy `lista` hatókörű, ezért az E49 szerint nem lehet `kesz`. Az `ok_itelet` tehát zöld ellenőrzővel is NEM-et ad. A taskok kész-feltétele viszont a két lapon mért 0 vagy a kivétel, és a 3. kiegészítés 6. pontja szerint a lap `nyitott` okkal is kiadható.
   - Bizonyíték: `ok_itelet` a három task listájával: mindháromszor `False`. A `kesz` és a `--pr`/`--merge` ág egyformán hívja, ott nincs eltérés.
   - A kód a brief szövegét követi („a hozzá kötött hibaok állapotát olvassa”), de a következményt a jelentés nem mondja ki.
   - Mellékesen: a kisbetűs számlálónevet (`--ok heber_sorrend_magyar_atrendez`) „nincs sora”-ként kezeli, az idézőjeles listát rosszul bontja. Mai taskot egyik sem érint.
   - Javaslat: a kapitány döntsön. Vagy a 14 számláló bővítése a három task feltétele, vagy a lapszintű task a lapszámot olvassa.

7. **Az igazolt kivétel útja zárva** — `eszkozok/folt_kapu.py:509-511`, `:554-557`.
   - Eset (a): egy szabályos lapkivétel (`db`=1, az ok `elotte`=1) HIBA, mert a lap-kivételtábla saját sora nem számít a kötött sorok közé.
   - Eset (b): a BDB-ZAROJEL egyetlen sora sem sorolható át. Az `elotte` 598, a kötött sor 519 + 6 = 525, mert a generátorban már javított helyek is „máshol álló” hibának számítanak.
   - Bizonyíték: 4. és 5. próba, 1-1 hiba; a 6 kötés az `adat/javitosor_ok.tsv`-ből. A brief betűjét („`elotte` legfeljebb a kötött sorok száma”) a kód teljesíti.
   - Javaslat: a lapkivétel `db`-je számítson bele, és a mérce a mai maradék legyen, ne az `elotte`.

8. **Az F9 néma kivételt is átenged** — `eszkozok/lap_hibaszam.py:911-923`.
   - Eset: két ok kivétele ugyanazt a `jeloles` szöveget adja meg, és mindkettő ugyanazokat az előfordulásokat számolja magának. A `jeloles` lehet maga a hibás szöveg is; a teszt csonkja így működik (`teszt_lap_hibaszam.py`, `kivetel_sor`).
   - Bizonyíték: próba. A PROZA-TENY kivétele `jeloles`=`HIBA KI-ATLAG`-gal, saját jelölés nélkül: 0 bukás, állapot KIVÉTEL.
   - Javaslat: laponként és jelölésenként összegzett darabszám, és a `jeloles` ne egyezhessen a találatlista idézetével.

9. **Git-hiba némán zöld lehet** — `eszkozok/folt_kapu.py:128-132`, `:154`, `:466`, `:568`, `:576`.
   - Eset: ha csak a `git diff` hibázik, az új `*_javitas*` tábla HIBA-ja eltűnik. Ha a `ls-tree` vagy egy tábla `show` lekérése hibázik, az új javítósor HIBA-ja tűnik el.
   - Bizonyíték: 13. és 13b. próba. A kontroll 3 hibájából az érintettek hiányoznak. A feloldhatatlan alap- vagy fej-ref viszont hangosan bukik (13c, 13d).
   - Javaslat: a `diff` és a `ls-tree` hibája legyen kivétel, ill. HIBA. A `show`-nál a „nincs ilyen fájl” váljon el a git-hibától.

10. **Álpozitív: oszlopbővítés és ártatlan állandó** — `eszkozok/folt_kapu.py:182-187`, `:427`, `:80-81`.
    - Eset (a): egy leltározott tábla új oszlopa (pl. `eredet`) minden sort „módosult, ok nélkül” hibává tesz.
    - Eset (b): a `JAVITAS_TIPUSOK = {…}` és a `HEBER_KEZI_ALLAPOT = {…}` „új javítószótár”.
    - Bizonyíték: 10. és 12. próba.
    - **A párhuzamos `claude/f241-bdb-egyreteg` ágat (85f5058c9) ez ma nem állítja meg:** a `fagyasztas_vizsgalat` 0 hibát ad rá, a törölt táblára 0 kötés mutat, az `eredet` nem leltározott táblában áll. Az ágon egy új B78-sor (H8415) okhoz kötetlen; ezt a régi szabály is jelezné.
    - Javaslat: csak a mindkét oldalon meglévő oszlopokat vesse össze (a kivételtábláknál már így van), és bővüljön a kihagyott nevek listája.

**Alacsony**

11. **A `_k(tő, alak)` tövének cseréje láthatatlan** — `eszkozok/folt_kapu.py:293`. A 9. próba (`'mond'` → `'mondik'`) 0 hibát ad. Az `adat/SEMA.md` 2.89 szerint „a kódbeli szótárban az érték változása is módosítás”. Javaslat: a tő kerüljön a tárolt tartalomba.

12. **A SEMA 2.89 önmagának ellentmond** — `adat/SEMA.md:3107` körül. A befagyasztás után is áll: „új tábla a leltárba kerül, ugyanabban a PR-ban”, holott az új tábla HIBA. Javaslat: a zárójeles mondat törlése.

13. **Téves szám a jelentésben** — `naplok/F241_KI16_jelentes.md:137`. „A 20 újranyitott okból 19 az E51-en bukott volna”; a mérés szerint mind a 20. Bizonyíték: `allapot_ellenorzes_reszletes` a hatókörmező elrejtésével 20 „nyitott ok 0-s számlálóval” HIBA, a fejen 20 jelzés. Javaslat: 19 → 20.

14. **A felmérés ellentmond magának** — `naplok/F241_KI16K_felmeres_2026-12-22.md`, 1. és 2. szakasz. Az 1. szakasz a BDB-KONYVFELOLDAS-t `lista` hatókörűnek mondja, és a kód ezt igazolja (`folt_szamlalo.py:250-255`: az F46-napló soraiból indul). A 2. szakasz 24 `KEZI_HIVATKOZAS`-sort részben azért sorol `forras-egyedi`-be, mert ennek a számlálója „teljes”. Az osztályt a beolvasztó szál viszi tovább. Javaslat: a (c) feltétel újraítélése a 24 sorra, vagy megjegyzés.

15. **A brief egyik kérdésére nincs válasz** — `naplok/F241_KI16_jelentes.md`, KI16-K szakasz. A brief kérte kibontani, hogy a `ki16_szamlalo/teszt_adat.py` K-INDOK- és CLI-bukását ez a diff okozza-e. A fejen ma `python -B eszkozok/ki16_szamlalo/teszt_adat.py`: 31 teszt, OK. A jelentés ezt nem írja le, és a `teszt_bont.py` ismert bukását sem említi. Javaslat: egy mondat.

### Pontonként

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `naplok/F241_KI16_jelentes.md:133` | A menet közbeni modellváltást a jelentés kimondja; új `modell` mező nincs a diffben. |
| Visszavonás: `bdb_forras_kezi.tsv`, `forras_javit.py`, `bdb_forras_javitas.tsv`, `bdb_vers_jelentes.tsv` | OK | — | `git diff --stat 34f7f5bc7 698da7eeb -- <4 út>`: üres; `git ls-tree`: a kézi tábla nincs. |
| Visszavonás: SEMA | ELTÉRÉS | `adat/SEMA.md:1458` | 5. lelet |
| `szamlalo_hatokor`, 20 `kesz` → `nyitott` | OK | `adat/hibaokok.tsv` | Saját összevetés: 16 `teljes`, 13 `lap`, 17 `lista`; 20 + a BDB-ZAROJEL újranyitva; 8 `kesz` maradt, mind `teljes`. |
| A módosítás kötése az E49-ben | ELTÉRÉS | `folt_kapu.py:293`, `:427` | 10. és 11. lelet |
| A leltár befagyasztása | ELTÉRÉS | `folt_kapu.py:472` | 1. és 9. lelet |
| 2. kiegészítés 2. pont (kivételtáblák) | ELTÉRÉS | `folt_kapu.py:506` | 2. és 7. lelet; a régi 717 sor jelzés, nem bukás. |
| 2. kiegészítés 4. pont, a jelentés első sora | ELTÉRÉS | `folt_kapu.py:595` | 3. és 4. lelet; a KI18.1 táblánkénti kimutatása a `BRIEF_SABLON.md`-ben áll. |
| 3. kiegészítés: a kivétel nem nulláz | OK | `folt_szamlalo.py:893` | BDB-ZAROJEL: 519, BDB-KONYVFELOLDAS: 201, igazolt kivétel 0 és 0. |
| E56 F5, F8, hibaszám | OK | `lap_hibaszam.py:665-752`, `:1026` | `--ki18-kapu --alap 34f7f5bc7`: 27 bukás (F1 1, F4 12, F8 14); HAMART 29, ISTENTISZT 23 javítatlan, kivétel 0. |
| E56 F9 | ELTÉRÉS | `lap_hibaszam.py:911` | 8. lelet; lap nélkül a `--ki18-kapu` helyesen bukik (kódolvasás és meglévő teszt). |
| E51 új jelzéságazata | OK | `szamlalo_pontossag.py:479` | Csak `lap`/`lista` és 0/0 esetén jelzés; a `teljes` és az üres hatókör HIBA marad. |
| `terv_futtat kesz` | ELTÉRÉS | `terv_futtat.py:1456` | 6. lelet |
| CSAPDAK-mondatok, KU-tétel | OK | `CSAPDAK.md:120-122` | Mind a négy kért mondat áll, a KU-tétel felvéve; a darabszámok (717, 519, 16/13/17, 20) egyeznek a táblákkal. |
| Határeset: `szotari_jel` = `lista` | OK | `adat/hibaokok.tsv` | Hét rögzített szigla; a leírás kimondja, hogy a többi jelet (Dl, Zim, Lzb …) nem méri. A „gyengébb számít” szabály szerint `lista`. |
| Határeset: BDB-MAQQEF-ALEF = `teljes` | OK | `hibaok_szamlalo.py:1177` | Álnegatív-próba a teljes `bdb_szakaszok.tsv`-n, kb. 35 gyakori pontozott előtagszóval (עד, בן, מן, כי, לא, בית …): csak valódi szavak jöttek (pl. הָרִאשֹׁן, לְבָאוֺת), kihagyott hiba nem. A listán kívüli előtagra nem bizonyíték. |
| A1 | OK | — | A nem mért állítások (519 és 200 pontossága) a jelentésben jelölve. |
| A2 | OK | — | A felvett KU-tétel okai a táblában ma is `nyitott` állapotúak. |
| A3–A5 | nem alkalmazható | — | Tanulmány- és motívumréteg nincs a diffben. |
| A6 (E12–E15) | NEM ELLENŐRIZHETŐ | — | A CI-naplóból csak a HIBA-sorokat néztem. |
| CI (51036260151, a fejre szól) | piros | `adat/lap_hibaszam.tsv` | Az `e2_e37` jobban egyetlen HIBA-sor: E56 F1 (ismert). A tesztek, az E1 és a generálás zöld. |

**Kötelező lista**
1. Törölt vagy kiszűrt sor: 0.
2. Kulcstartomány: a kulcsok és a sorrend azonosak a `hibaokok`, a `hibaok_kivetel` és a `szamlalo_meresek` táblában.
3. A „main-nel azonos” állítás a négy visszavont fájlra igaz, a SEMA-ra nem.
4. Sorszám Δ: `hibaokok` 46→46, `hibaok_kivetel` 717→717, `szamlalo_meresek` 46→46, `lap_hibaszam_kivetelek` 0→0; bontási napló nem kell. Változott mezők:
   - `hibaokok`: új `szamlalo_hatokor`, 21 `allapot`, 2 `utana`, 46 bővített `proveniencia`;
   - `szamlalo_meresek`: 2 `meres` és 2 `proveniencia`;
   - `hibaok_kivetel`: két új oszlop, mind `-`, és a fejmegjegyzés.
5. Megállási pont: a `--ki18-kapu` 13-ról 27-re nőtt, ez a megállás feltétele volt. A kapitány döntését a `DT-F241foltkapu` rögzíti; a menetbeli egyeztetést nem láttam.

### Mit nem ellenőriztem
- A két SECE-HOMONIM-számláló és a `ki16_szamlalo` (14 ok) kódját nem olvastam végig; a hatókörüket a tábla indoka és a leírás alapján néztem. A `d23_szamlalok.py`-nál csak a három lapos `LAPOK` állandót igazoltam.
- Az 519 és a 201 találat tartalmi helyességét, valamint a 46 kézi sor besorolását a forrásokban.
- A `teszt_bont.py`-t nem futtattam, és a main-en egyetlen tesztet sem. A main 13 hibáját a fej F1 + F4 számából következtettem.
- Az E49-et a `bdb-egyreteg` és a kapu-PR valódi összeolvasztásán; az ág fejét csak a függvényekkel, külön mértem.
- A CSAPDAK történeti adatait (d59682016, 2026-10-28; a #1355 34 sora; 4396 jelölt).
- Lapot nem generáltam, a lapok tartalmát nem olvastam.

### Javítás — KI16-K, 1. kör (2026-12-22)

- **Javítva (13):** 1. (minden gyűjtemény-érték, a KEZI-listák más bővítése, a `*javitasok*` név és az átnevezés is HIBA), 2., 3., 4. (M a `manual` és a kódbeli sorokat is számolja, a gép írta sort nem), 5., 8., 9. (git-hibánál a kapu bukik), 10., 11., 12., 13., 14. (fenntartás a felmérésben), 15.
- **Részben (1):** 7. (a) javítva: a lapkivétel `db`-je a kötött sorok közé számít. A (b) döntése (a kapitány, 2026-12-22): a szabály marad; a BDB-ZAROJEL `nyitott`, 519 maradékkal, igazolt kivétel nincs. Indok: az `elotte`-mérce a szerkesztő jóváhagyta szöveg, és az ok gyökérjavítása KU-tétel.
- **Döntéssel lezárva, kódváltozás nélkül (1):** 6. (a kapitány, 2026-12-22): a KI16.6, KI16.7 és KI16.8 nem lehet kész, amíg a kötött okok számlálója nem teljes hatókörű. Indok: ez egyezik a szigorú `--ki18-kapu`-val; a függések rendezése az egységes tervé, nem ennek a PR-nak a része.

## KI16.7-M — a számlálórések javítása (mérő-PR)

**Mért lelet (első sor): az álnegatív helyek száma a két kiadandó lapon (HAMART-001, ISTENTISZT-001) a javítás előtt 8, utána 0** (a kibontás 6 helye + HAMART 1567, 1488; mért fej f056c0b09, a kulcslista sha 7946cbacf784; a két lapon a találat 10 → 18). A főágon (HEAD-előnézet, 5592647) a mérő ugyanezeket találatként mutatja, ezért az E56-tábla öt sora nő; az 5 sor 9 helye (+4, +1, +2, +1, +1) korábban álnegatív volt; ebből 8 a két kiadandó lapon áll, és a #1355 javítja, a kilencedik (TEREMT 785, L11) a TEREMT-001 lapon áll, és külön tétel.

- **Mi változott:** `eszkozok/ki16_szamlalo/adat.py`: versszintű TAHOT-ellenőrzés (BDB-VERSHIV, L12), az L11 kulcsa a szószintű `javitva` cserék után épül, a `valodi_sorrend` kizárás tanú-versre kötött, az írásjeles futam `irasjel` osztály. A rögzített listák nem bővültek: az L12-lista 11 → 6 alakra szűkült, a BDB-VERSHIV két mondatából csak az `5Móz 4:28 (+ a cselekedet igéje)` maradt (nincs mellette héber futam; ez eltér a brief „két mondat helyett” szövegétől: versszinten nem ellenőrizhető). Lapbemenetet, `adat/` javítósort és kivételsort nem írtam.
- **Hatókör okonként:** L12-BETUCSERE: `lap` (+ 6 rögzített alak `lista`); BDB-VERSHIV: `lap` (+ 1 kötött mondat); L11-SORREND: `lista` (8349 kulcs) + `lap`. A teljes forráson (`adat/bdb_szakaszok.tsv`) nem futtatható: angol könyvnevű, angol glosszás szövegében nincs a lap „héber futam + hivatkozás” alakja; angol→magyar könyvnév-leképezéssel kísérletezhető, ezt nem próbáltam.
- **A kulcslistát** (`naplok/KI16_meres/adat/l11_sorrend_kulcsok.tsv`) a #1355 beolvadása után (tábla: b8ff7a59c25e) újra kell építeni (`python eszkozok/ki16_szamlalo/adat.py --epit-l11`): ezt a javító utód viszi.
- **E56 F3 mérőváltozásnál (kapitányi döntés, 2026-12-22, az (a) változat):** ha a mérő az alap óta változott (`mero_hash`), a fejet az alap lapjain az új mérővel újramért számhoz mérjük (`--alap-ujramer`; a lapok sha256-ja az alap tábláját kell egyezzen); nincs vagy hibás újramérés: BUKÁS. Mért: alap (régi mérő) → alap (új mérő) = fej mind az 5 soron: L11 HAMART 19→23→23, L11 TEREMT 4→5→5, L12 HAMART 3→5→5, L12 ISTENTISZT 8→9→9, BDB-VERSHIV ISTENTISZT 1→2→2; a lap romlása 0 (`naplok/KI16_meres/lapmeres/alap_1f615d2_8f5703e.tsv`). Tesztek: `teszt_lap_hibaszam.py` 105 OK (6 új: változatlan, változott + sikeres, valódi romlás, nincs újramérés, rossz alaplap, azonos mérő).
- **Tesztek:** `teszt_adat.py` 42 OK; `teszt_generator.py` 53 OK; `teszt_proza.py` 26 OK.
- **A szamlalo-ellenor mérése szó szerint** (Sonnet 5.5, 2026-12-22; `naplok/ki167_mero_ellenor/ki167_mero_meres.tsv`, 31 sor; a 23 sor listája: `talalatok_f056_utana.tsv`): Pontosság a 23 sorra: L11 VALÓDI 17 / ÁLPOZITÍV 0 / NEM ELDÖNTHETŐ 2 (HAMART 1393 Klostermann-, ISTENTISZT 831 „בִשׁ ׳קָרָנו” Duhm-konjektúra); L12 3/0/0; BDB-VERSHIV 1/0/0; mind kis minta (n<10; az L11 n=17), a 100% csak erre a 23 sorra áll. A 9 új sor mind VALÓDI (a leggyengébb: TEREMT 785 „ת ׳מִשְׁפָּטֶיךָ רַבָּה” és 1Móz 7:11). Teljesség (ÁLNEGATÍV mód): 8/8 MEGTALÁLT (L11 4/4, L12 3/3, BDB-VERSHIV 1/1); új álnegatív 0, de a keresés nem volt kimerítő, a 0 nem bizonyított 0. Nem mért kívül eső hely: ISTENTISZT 831 „נִקְרָא שְׁמִיעַל” (szóközvesztés). Szűkítési javaslat: nincs.
- **Opus 4–8. (2026-12-22, a mérő-utód, claude-sonnet-5-6):** (4) 12 `valodi_sorrend` kulcs tanúvers nélkül → 0; (5) héber (MT) versszám a `Karoli_versmegfeleltetes.tsv` `igehely_mt` oszlopán át (a mérő új bemenete); (6) tartomány, verslista, ismeretlen könyv (Sir, Bölcs, 1Makk); (7) qere perpetuum (הִוא), a rögzített alak egyszer számolódik; (8) L11: a futam utáni hivatkozás-lánc minden tagja. Kivétellista nem bővült. Mért: a négy friss lapon (fej 5f20608) a találatlista a javítás előtt és után azonos (64 = 64); a repo kiadott lapjain az `ANTROP-001_TUDOMANYOS.md:745` (Jób 41:13) hamis találat eltűnt.
- **Végső mérés:** alap (83e3c3c, régi mérő → új mérő): L11 33 → 38, L12 11 → 14, BDB-VERSHIV 2 → 3; a fej (5f20608) az új mérővel azonos az alappal, a lap romlása 0. `lap_hibaszam.py --kapu --alap origin/main`: E56 ZÖLD. Tesztek: `teszt_adat.py` 48 OK, `teszt_generator.py` 53 OK, `teszt_proza.py` 26 OK, `teszt_lap_hibaszam.py` 109 OK. **Nincs ebben a PR-ban (Opus 9.):** az `adat/hibaokok.tsv` három sora (33 / 11 / 2 → 38 / 14 / 3) és a hozzá tartozó pontossági mérés (`adat/szamlalo_meresek.tsv:44-46`, az új találatokra): a `hibaokok.tsv` lapbemenet (`lapgen_bemenetek.tsv` B83), a mérővel egy PR-ban az E56 F6 tiltja; követő PR a mérő beolvadása után. A teljes `--futtat` további 12 eltérése más okoké (nem ennek a PR-nak a tárgya).
- **Opus 9. (követő PR, 2026-12-22):** `adat/hibaokok.tsv` 33/11/2 → 38/14/3; az `adat/szamlalo_meresek.tsv` három sora az új `naplok/K54_meres/<OK>__2026-12-22.tsv`-re mutat (pontosság 1,00, teljesség 1,00; a 15 új vagy más idézetű találat ítélete claude-sonnet-5-6: mind VALÓDI). Mellékes lelet, nem javítva: `adat/bdb_forras_javitas.tsv:41742` (`רעה מַעֲשֵׂה`, `valodi_sorrend`) részszó-egyezésen alapul (1Móz 40:17 „פַּרְעֹה מַעֲשֵׂה”).

## Független ellenőr, #1397 (1. kör; a jelentés szó szerint)

ELTÉRÉS: 2 tétel

Brief: F241_GENERATOR_UJ_C_BRIEF.md (tétel: 241 KI16.7-M, PR #1397) · tartomány: `92a7cf039..0a67c8689` · szint: teljes, a diffre szűkítve · kockázat: adat-minta

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0 modell | OK | | Tényleges modell: Sonnet 5.6 (`claude-sonnet-5-6`); `kockázat: adat-minta` mellett a sonnet megengedett (F241 D44). A mérőfájlok és a `szamlalo_meresek.tsv` `claude-sonnet-5-6` neve NEM ELLENŐRIZHETŐ (a mérő session nem látható), a brief fejlécéből másolásra nincs jel. |
| K2 / mérés lefedettsége (L12) | ELTÉRÉS | `naplok/K54_meres/L12-BETUCSERE__2026-12-22.tsv:8` és `:16` (ill. `:26`) | `git show 0a67c8689:<fájl> \| grep -nE 'עְבָאוֺת\|אֲוַמֵּר'`: az `אֲוַמֵּר` találat (ISTENTISZT-001 831) KÉT VALÓDI ítéletet kapott (8. és 16. sor), az `עְבָאוֺת` találatnak (`lapmeres/3fbf419.tsv:53`) NINCS ítéletsora, csak a MEGTALÁLT sor (26.). A 14 VALÓDI sor tehát 13 különböző találatot fed. A `szamlalo_meresek.tsv` „n=14 négy-lapos találatai” és a jelentés „az új találatokon” állítása ennyiben nem áll. A 2026-12-21-i fájlban az `עְבָאוֺת` VALÓDI volt, így a javítás (a duplikátum cseréje) várhatóan nem változtat az 1,00 értéken. A CI ezt nem fogta meg. |
| mérőfájl sorszáma (L11) | ELTÉRÉS (kicsi) | `naplok/K54_meres/L11-SORREND__2026-12-22.tsv` (ANTROP-001 sor) | Az ítéletsor `ANTROP-001 908`, a találatlista (`lapmeres/5f20608.tsv` és `3fbf419.tsv`) `ANTROP-001 907`. A sorszám a 2026-12-21-i fájlból öröklődött, a fejléc viszont az 5f20608 lapjaira hivatkozik. |
| K1 hibaokok 38/14/3 | OK | `adat/hibaokok.tsv:44-46` | `git show …/lapmeres/{3fbf419,5f20608}.tsv \| cut -f3 \| sort \| uniq -c`: L11 38, L12 14, BDB-VERSHIV 3. A `__2026-12-22.tsv` ítéletsorai: L11 38 (35 VALÓDI + 3 NEM ELDÖNTHETŐ), L12 14, BDB 3. `alap_83e3c3c_361da41.tsv`: régi→új 33→38, 11→14, 2→3. |
| K1 más mező | OK | `adat/hibaokok.tsv:44-46` | `diff <(cut -f1-5,7-8)` base/head: csak az `elotte`, az `utana` (33/11/2→38/14/3) és a provenienciához fűzött „KI16.7-M: … ts=2026-12-22” záradék változott. |
| K2 fájl, pontosság, teljesség | OK (a fenti L12-lelet kivételével) | `adat/szamlalo_meresek.tsv:44-46` | A három hivatkozott `__2026-12-22.tsv` a diffben létezik. Pontosság: L11 35/35, L12 14/14, BDB 3/3 = 1,00. Teljesség (MEGTALÁLT, ÁLNEGATÍV nincs): 7/7, 11/11, 2/2 = 1,00. A „15 új vagy más idézetű” szám egyezik (5+8+2). |
| K3 lap_hibaszam, mind az 56 sor | OK | `adat/lap_hibaszam.tsv:3-58` | `diff <(cut -f1-3)` base/head: azonos (ok, lap, szám). Változott a `fej` (56× `3fbf419d96…`), a `lap_sha256` (mind a 4 lap) és a proveniencia `ts` (56× `2026-12-22T16:24:15Z`). |
| K3 egyezés a lapméréssel | OK | `naplok/KI16_meres/lapmeres/3fbf419.tsv` | Teljes összevetés (nem 20 soros minta): a `(ok, lap)` szerinti `uniq -c` minden nem nulla sorral egyezik, a többi 0. `git diff …:5f20608.tsv …:3fbf419.tsv`: csak a fejléc (fej, ts) tér el. |
| K4 VALÓDI-minta (több mint 20) | OK | `naplok/K54_meres/*__2026-12-22.tsv` | `grep -P '^<igehely>\t' konkordancia/TAHOT_kivonat.tsv \| cut -f3`: 1Móz 1:25, 2:7, 16:11; 2Móz 3:15, 20:24, 32:30; 5Móz 4:25, 4:28, 6:5, 8:7; 1Sám 29:7, 30:22; 2Sám 22:50; 1Kir 15:3; Zsolt 27:12, 33:7, 36:7, 118:12; Préd 8:11; Ézs 65:11, 65:15; Jer 3:17, 7:12, 44:3; Hós 10:15; Mal 2:2; 1Móz 32:28-29; 1Móz 40:17. A sorrend, a betűcsere és a versszám-ítéletek egyeznek. |
| K4 táblasor-hivatkozások | OK, megjegyzéssel | `adat/bdb_forras_javitas.tsv` | `sed -n <n>p`: 13267, 20165, 20847, 39754, 40208, 41679, 41742 (`valodi_sorrend`, tanú 1Móz 40:17 „פַּרְעֹה מַעֲשֵׂה”, a lelet igaz), 41746, 41747, 43999, 44011, 44019 a megnevezett futam. Megjegyzés: a 20165 („כמּר”) és a 41746 („מִמְּנֵי”) sorban a forrásalak egy betűben eltér a lap alakjától („כפּר”, „מִפְּנֵי”), az ítélet ezt nem említi; a sorrend-ítéletet nem érinti. |
| G/D (brief) | NEM ELLENŐRIZHETŐ | `F241_GENERATOR_UJ_C_BRIEF.md` | A briefben KI16.7-M, D53/D56 pontot a `Grep` nem talált (a D53 a kontextusküszöbök jelentése); e diffre vonatkozó külön G/D pont nem azonosítható. |
| A1 | OK | `adat/hibaokok.tsv:44-46` | Az új számok mérőfájlra hivatkoznak, proveniencia-záradékkal. A záradék nem ismétli a lekérdező parancsot, az a sor eredeti provenienciájában áll. |
| A2 | OK | `adat/hibaokok.tsv:44-46` | A három ok `nyitott`; a friss lapmérés 38/14/3 találatot ad. |
| A3–A6 | OK (nem érintett) | | A diffben nincs tanulmány, lexikon-próza, Remez/Sod vagy nevesített tanító; E12–E15 tartalmi ítéletet kívánó változás nincs. |
| code-review | nem futott | | Nem kódos diff (csak `.tsv` és `.md`). |
| CI | OK | | `gh run list --commit 0a67c8689…`: `ellenorzes` 51108971411, `lepes-jelzes`, `sablon-osztalykapu` mind success, `headSha` = head. `futtat.py`-t és tesztet nem futtattam (kód nem változott). |
| L1 törölt/kiszűrt sorok | OK | | Nettó törlés 0: hibaokok 3 csere, szamlalo_meresek 3 csere, lap_hibaszam 56 csere; új: 3 mérőfájl (47+27+7 sor), 1 lapmérés (68 sor), 1 jelentéssor. |
| L2 kulcstartomány | OK | `adat/lap_hibaszam.tsv` | 14 ok × 4 lap = 56, hiány nincs. |
| L3 nulla-diff hatóköre | OK | | A hibaszám és a találatlista nem változott (5f20608 → 3fbf419). A négy lap `lap_sha256`-ja viszont változott; a lap tartalmi különbségét nem vizsgáltam (generált kimenet). |
| L4 sorszám-Δ | OK | | `grep -vc '^#'` base→head (fejléccel): hibaokok 47→47, szamlalo_meresek 47→47, lap_hibaszam 57→57; Δ=0, bontási napló nem kell. `konkordancia/` nem változott. |
| L5 ⛔ pontok | OK | | A diff nem érint sablont, fordítást, licencet, lapkiadást; ⛔-köteles lépés nem látszik. |

Súlyosság szerint: (1) L12 mérőfájl: duplikált `אֲוַמֵּר` ítélet, `עְבָאוֺת` ítélet nélkül. (2) L11 mérőfájl ANTROP-001 sorszáma 908, a találatlistában 907.
