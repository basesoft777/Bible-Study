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

## Független ellenőrzés — KI16.7, 1. ellenőrzés (Opus-kör és Sonnet-minta)

*Az ellenőr (`fuggetlen-ellenor`, Opus 5.5) és a D44 Sonnet-mintája szó szerint, a #1355-ön (6050369ec..98c375527). A besorolás a kapitány döntéseivel (2026-12-22):*
- *Technikai leletek, javítva (ea47bd523): az E5 (az ÚSZ 1041 újraítélve, a kivételsor provenienciája), az E6 (SEMA 11 → 13), az E7 (a pontozás-lazítás szűkítése) és a Sonnet 1. leletének sorszámhibája.*
- *Az E1 (az olvasó javítási sorrendje): külön OLVASO-GYORS PR, a KI16.8 után.*
- *Az E2, E3, E4 és a Sonnet 1–3. lelete (a lapon látható hibák): a szerkesztő, 2026-12-22, szó szerint: „igen, előbb a számlálók rését javítsa”. Az álnegatív-kibontás 6 helyet talált, mind számlálórés, új ok nincs (`szamlalo-ellenor`). A rés javítása külön mérő-PR, a #1355 előtt. A kézi sorok besorolásáról a tervező eljárása dönt (TARTÁS: új kézi sor és kivételsor addig nincs).*
- *A Sonnet 4. lelete (`jeloltek.tsv:693`, a motívumhatár mondata): a D7-minta a szerkesztő előtt (DT938).*
- *Újraellenőrzés nincs (D46 4.).*

**Az Opus-kör:**

ELTÉRÉS: 7 tétel
F241 KI16.7 (PR #1355), `6050369ec..98c375527`. Szint: teljes (`feladatok.py szint 241` → `SZINT #241 teljes 2 kör`). Modell: claude-opus-5-5. A fejléc `model` mezőjét nem látom, ezért az egyezés NEM ELLENŐRIZHETŐ. Fájlt csak a scratchpadba írtam (diffek, tesztkimenet), a repóba nem.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| CI | NEM ELLENŐRIZHETŐ → helyben futtattam | – | `gh run view 51009794158`: a headSha egyezik, de az `ellenorzes` futás `skipped` (a PR nem draft). Helyben: `futtat.py --valtozott <29 fájl> --diff-alap 6050369ec --diff-fej 98c375527`, az E28-at a 4 lapra szűkítve (`PARDES_E28_CSAK`). HIBA 0, az E28, E29, E49 és E56 0 találat; csak JELENTES/FIGYELMEZTETÉS (E25, E27, E30, E34, E35 nyílt mag, E36, E51). |
| E56 | OK | adat/lap_hibaszam.tsv | `lap_hibaszam.py --kapu --alap origin/main --elonezet-gyoker …f056c0b0 --zart <6 ok>` → `E56: ZÖLD`. A négy lap sha256-ja egyezik a táblával. A hat ok a HAMART és az ISTENTISZT lapon 0, kivéve L11 HAMART 7 / ISTENTISZT 2 és ÚSZ ISTENTISZT 1, ezek KIVÉTEL. TEREMT L11 4→4, ANTROP 1→1, egyik sem nőtt. |
| E56 F6 | OK | eszkozok/ki16_szamlalo/ | `git diff --stat` erre a mappára: üres, a diff nem írja a mérőt. |
| D7-minták | OK | lapdiff (ki16-6 → ki16-7) | `git diff --no-index --word-diff`. ÚSZ 1.1 B, 1.2 A és 1.3 B, K-INDOK H5, H6 B (2+3 vers) és I6 A szó szerint a minta szövegével. TEREMT és ANTROP: csak ts-sorok. |
| TAHOT-minta (13 hely) | OK | TAHOT_kivonat.tsv | Read: :170316, :170993–4, :420053–5, :324906, :340475, :185912–6, :367681–2, :422659, :100865, :437417, :42720–4, :301306–9 – egyeznek. `scan H7843 5Móz 4:28` n=0, 4:25 n=1; `scan H8034 1Móz 32:9` n=0, 32:28 n=1; `scan H6440 1Kir 14:15` n=0, 2Kir 17:23 n=1; `karoli 2Kir 17:23` igazolja „az ő földéből”. |
| DT-ksa…ksi, kivételsorok | OK (2 megjegyzéssel, l. 5.) | dontesek/uj/f241-ki16-7-adat.md; lap_hibaszam_kivetelek.tsv:3–5 | A kulcspárok és darabszámok egyeznek a lapméréssel. A `bdb_forras_javitas.tsv` diffje: 19 `heber_sorrend` jelolt_marad→javitva, +13 `betucsere_kezi`, +2 `hivatkozas_kezi`. |
| Táblák Δ | OK | adat/*.tsv | `--numstat`: bdb_forras_javitas +15, javitosor_ok +19, szotar_hu_javitas +4, lap_hibaszam_kivetelek +3, elutasitasi_okok/nyilt_kodkonyv/olvasoi_nevtabla +1, a többi 0. A +15 és a +19 bontása a javitosor_ok-ban (Thayer 2, BDB-HIV 4, L12 13). |
| Tesztek | OK | – | teszt_bont 80 OK; teszt_szotari_gerinc 106 OK; teszt_f280_g1 39 OK; teszt_kartya 1 FAIL (BdbJelekFeloldasa, a jelzett ismert hiba); teszt_nyilt_mag 4 FAIL (lezart_kiadas, nincs_lyuk, 0_bukas, nincs_feloldatlan_dt) – megfelel a jelzett 3+1-nek, a main-en nem futtattam. `teszt_futtat.py --diff 6050369ec`: rc=0, a teszt_szintek is ZÖLD, 3 ISMERT HELYI. |
| code-review | 1 lelet, igazolva | l. 1. | `/code-review medium 1355`. |
| A1–A6 | OK | – | A kézi sorok proveniencia-sora `manual`, a TAHOT fájl:sor az indokban (A1). Az A3–A6 tárgyában tanulmány és Remez/Sod nincs a diffben. |

ELTÉRÉS-ek, súlyosság szerint:
1. **Az olvasóban a javított szórend nem jelenik meg.** Hely: `eszkozok/olvaso_szerver/blokkok.py:1020-1022`. A `_rovidites` előbb a `betu_javit`-ot futtatja, utána a `heber_sorrend_javit`-ot. A `_sorrend_csere` pontos egyezést keres (`bdb_rovidites.py:361-365`), és a betűjavítás után a forrásfutam már nincs meg. Ezért az új `betucsere_kezi` tokenek és a res_dalet kioltják az új kézi sorrend-sorokat: H0127 sz5/6, H7451 sz5/14/26, H8034 sz8/9. A lap helyes, mert a `heber_sorrend_javit` a sorrendet cseréli előbb. A SEMA 2.31 viszont azt mondja, hogy a sor az olvasóban is érvényes. Kódolvasással igazoltam, a szervert nem futtattam. Javaslat: a `_rovidites`-ben a `_sorrend_csere` fusson a `betu_javit` előtt, ahogy a `blokkok.py:1001` és a `kartya.py:445` csinálja.
2. **Ismert hamis versszám marad az ISTENTISZT-001 lapon.** A lapon: „vö. 65:11 (שֵׁם אַחֵר)”. `scan H7121 --szakasz "Ézs 65:11"` n=0, 65:15 n=1; a forrás `BDB_teljes_unabridged.tsv:6660` „compare 65:11”. A végrehajtó ezt csak egy indokba írta be (`forras_javit.py` KEZI_JELOLT H7121 sz32): nincs javítva, nincs kivétel, nem ment tovább senkihez. Javaslat: KEZI_HIVATKOZAS-sor 65:11→65:15 (a H27 mintájára), vagy a szerkesztő elé.
3. **A javított futamokban betű- és szóhiba maradt, és a TAHOT-tanú ellentmond nekik.**
   - H6975 sz3: a lapon „בְּאֵשׁ קוֺצִים Zsolt 118:12”, a TAHOT `:301307` szerint כְּ (H9004).
   - H8034 sz8: a lapon „…אַזְכִּיר מאת־שְׁמִי שָׁם 2Móz 20:24”. A TAHOT `:42720–42724` szerint אֶת áll, és שָׁם nincs a versben; a שָׁם-ot csak a `BDB.lexicon:1630` hordozza.
   Javaslat: ב→כ `betucsere_kezi`-sor a ksc mércéjével; a 20:24-es futam név szerint a KU6-ba.
4. **A HAMART-001 lapon két sorrendhiba a számlálón kívül marad.** Ezek a PR előtt is így voltak, és a lapra kerülnek.
   - `bdb_forras_javitas.tsv:41748` (H7451 sz26 „רָעָה מִמְּנֵי”, jelolt_marad; a pe_mem javítása miatt a számláló nem látja). A lapon „רָעָה מִפְּנֵי Jer 7:12”, a TAHOT `:350706–8` szerint מִ פְּנֵי רָעַת.
   - `:41744` („רעה מַעֲשֵׂה”, téves valodi_sorrend). A lapon „Préd 8:11”, a TAHOT `:319066–8` szerint מַעֲשֵׂה הָרָעָה.
   Javaslat: a Jer 7:12 kapjon kézi sort a ksa mércéjével; a számláló lefedettségi rése menjen a KU6-ba.
5. **Az ÚSZ-ONOMA E51-sora elavult ítéletre épül.** Hely: `naplok/K54_meres/USZ-ONOMA__2026-12-22_ki167.tsv:4`. Az 1041-es sorra az alap „VALÓDI” ítéletét viszi át („változatlanul áll”), pedig fölötte az 1.2 A szerint megváltozott a hatókörmondat, és szerinte a „név (16)” már nem hamis. Ebből jön a `szamlalo_meresek.tsv` 1.00-s pontossága. A kivételsor (`lap_hibaszam_kivetelek.tsv:5`) proveniencia-sora az L11 kivételfájljára mutat, és a szerkesztő sablonokra mondott idézetét használja; a kivétel döntését viszont a kapitány hozta (DT-F241ksg). Javaslat: az 1041-es helyet újra kell ítélni, a proveniencia-sort javítani.
6. **A SEMA darabszáma elavult.** `adat/SEMA.md:1458` szerint „11 sor (… H7121 2, H8034 4)”, a táblában 13 van (Grep: `\tbetucsere_kezi\t` → 13; H7121 3, H8034 5). Javaslat: átírni 13-ra.
7. **A tesztlazítás többet enged át, mint a H22.** `teszt_bont.py:301-306`: a lazítás minden `manual` heber_sorrend-sorra vonatkozik, a régi KEZI_HEBER_SORREND-sorokra is. A kihagyott U+0591–U+05C7 tartomány a maqqéfet (U+05BE) és a sín/sín pontot (U+05C1/2) is magában foglalja; ugyanez áll a `forras_javit.py:89-92` `csak_pontozas`-ára. Javaslat: a lazítás csak a (H7451, 14) sorra szóljon, vagy a 05BE, 05C1 és 05C2 maradjon ki a kihagyott tartományból.

Mellékes: a PR-leírás elavult. Még „11 sor”-t és nyitott H22/831-kérdést ír, ezeket a DT-ksf, ksh és ksi már lezárta.

**A Sonnet-minta (D44):**

MINTA: 61 sor, 4 hibás vagy kétes (teljes ellenőrzés a kért körökben, ezért a Random(167) mintavétel nem kellett; repóba nem írtam, a `git status` tiszta)

1. `adat/bdb_forras_javitas.tsv:20849` (H2555 Zsolt 27:12) HIBÁS az indok két sorszáma: `עדי :291636` valójában :291638 (:291636 = בִ), `יפח :291640` valójában :291641 (:291640 = וִ). A szórend jó.
   Ugyanitt a javított alakban betűhiba marad: וִיפֵהַ, a TAHOT :291641 szerint יפֵחַ (ה/ח).
2. `adat/bdb_forras_javitas.tsv:39756` (H6975 Zsolt 118:12) KÉTES: a szórend jó, de בְּאֵשׁ marad, pedig a TAHOT :301307–301308 כְּ + אֵשׁ (ב/כ). A lapon a hibás alak látszik.
3. `adat/bdb_forras_javitas.tsv:44001` (H8034 2Móz 20:24) KÉTES: a lapon „מאת־שְׁמִי … שָׁם” lesz, a TAHOT :42723–42724 אֶת שְׁמִי (fölös מ), és שָׁם nincs a versben. Az indok ezt csak a BDB.lexiconra alapozza.
   Az 1–3. betűhibái a BDB.lexiconban is így állnak (forráshibák, nem a PR hozta be őket).
4. `adat/jeloltek.tsv:693` (ISTENTISZT-001, 1Móz 41:52) HIBÁS általánosítás: az új indok szerint a motívumhoz az tartozik, ahol „a קָרָא után” áll a בְּשֵׁם és יְהוָה. A felvett Zsolt 116:4, 13, 17-ben a בְּשֵׁם a קָרָא ELŐTT áll, a felvett 1Kir 18:25–26-ban pedig nincs יְהוָה (`adat/elofordulasok.tsv` × TAHOT). A 41:52 kizárása és a 21 vers száma helyes.

Helyes:
- `betucsere_kezi`: 13/13. A forrásalak áll a `bdb_szakaszok.tsv` megfelelő (strong, sorszam) sorában, a javított alak egyezik a megadott TAHOT-sorral, és a megjelenítési láncban (`heber_sorrend_javit` + `betu_javit`) érvényesül. A 47269-nél versbeli tanú nincs, ezt az indok ki is mondja.
- Kézi `heber_sorrend`: 19 sorból 16 rendben (szórend, forrásalak, alkalmazás); a másik három az 1–3. tétel.
- BDB-VERSHIV: 2/2 `hivatkozas_kezi` és 2/2 `szotar_hu_javitas`. H7843 áll az 5Móz 4:25-ben, a 4:28-ban nem. H8034 áll a Károli 32:28-ban (= MT 32:29), a Károli 32:8-ban (= MT 32:9) nem. A `bdb_vers_jelentes` átkulcsolása egyezik.
- K-INDOK: `jeloltek.tsv:660–661` egyezik a Károlival és a TAHOT-tal. `elutasitasi_okok.tsv` 3/3 rendben; a „lánc szava nem áll” állítás a Jer 12:11, 14:2, Ámós 1:2 és Hós 10:5 versben igaz.
- `javitosor_ok.tsv`: 19/19. Az új javítósorok (15 + 4) mind kötve vannak; `folt_kapu.ellenoriz(6050369ec, 98c375527)` = `[]` (E49 tiszta).

Megjegyzés, nem számoltam hibának:
- `bdb_forras_javitas.tsv:40210`: a BDB „65:11” hivatkozása javítatlan marad; az indok maga mondja, hogy a kifejezés a 65:15-ben áll.
- A Hós 10:5 „a föld gyásza …” címkét kap, holott a saját indoka szerint „nem a föld gyászol” (a régi címkénél is így volt).
- Nem ellenőriztem a két THAYER-OCR sort (nem volt a kért körökben).
