ELTÉRÉS: 1 tétel

Brief: `F74_TANULMANY_JAVITAS_GEPI_BRIEF.md` (TG1.1), terv: `naplok/F75_TERV_2026-12-23.md` · PR #1471 · tartomány: `eeb100e84bd3566abc346b44f46010a7f44670a5..58906147873ffa0626bcc752d8865b50dea9ef2f` · szint: teljes · 1. ellenőrzés · 2026-12-23

A rövidítés: B = `eeb100e84` (a fő munkafa HEAD-je), H = `589061478` (a `f75-tg1-1` munkafa HEAD-je).

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. Modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | Kért: `opus`; tényleges: `claude-opus-5-6`. A naplóban gazda `claude-opus-5-6`, szkriptíró `claude-sonnet-5-6`; ezzel egyezik az `f60a7b51e` két `Co-Authored-By` sora. Adattábla `modell` mezője nem változott. |
| 1. kérdés: csak versalak, névelő/toldalék, kiejtés változott | OK | 13 fájl, 32 sor | `git diff -U0 --word-diff=plain B H`, mind a 32 sor elolvasva: 40 versalak, 1 backtick (300. sor), 2 névelő („a” → „az”, `1Moz_3v7-24:298`), 3 kiejtés. Toldalék nem változott. Más eltérés nincs. |
| 2. kérdés: ugyanaz a könyv, fejezet, vers | OK | a csere-tábla 44 sora | A tábla minden `regi`/`uj` párja soronként átnézve: könyv, fejezet, vers mindenhol azonos. Számozás nem keveredett: a TAHOT kulcsa ezeken a helyeken azonos a tanulmányéval (`lekerdez.py scan`, l. az 5. kérdésnél). |
| 2. kérdés: „1Mózes”/„Gen.” mindenhol 1Móz | OK az E8 hatókörében | l. jobbra | `grep -noE '1 ?Mózes [0-9]…\|Gen [0-9]+:[0-9]+'` a 23 tanulmányon. Az E8 két mintáján kívül más régi alak maradt, érintetlen sorokon: „1Mózes N” vers nélkül 5 helyen (`1Moz_13v1-18:164`, `:210`, `1Moz_14:1`, `1Moz_15:194`, `1Moz_2v8-25:247`); „Gen N:N” szóközzel 12 helyen (`1Moz_1v1` 7, `1Moz_3v7-24:259` 2, `1Moz_10v1-11v32:145`, `1Moz_6v1-8:195`, `1Moz_9v18-29:183` 1-1). A brief 2. (1.) pontja ezeket nem kéri; tájékoztatás. |
| 3. kérdés: a csere-tábla és a diff egyezése | OK | `naplok/TANULMANY_JAVITAS_GEPI_csere.tsv` | Saját számítás a PR szkriptje nélkül (`git show B:` és `H:` tartalma + a tábla sorai): 44 sor (40 `proza`, 1 `kulcs`, 3 `kiejtes`), 13 fájl, 32 sor. Mind a 13 fájlban a táblás sorok halmaza = az eltérő sorok halmaza, és a táblából újraépített szöveg = H. Táblán kívüli csere 0, meg nem történt sor 0. |
| 4. kérdés: a 3 kiejtés | OK | `1Moz_2v8-25:103`, `1Moz_3v7-24:10` | Szótábla: `1Moz_2v8-25:99` צֵלָע = *cela*, `:100` אִשָּׁה = *issá*; `1Moz_3v7-24:51` עֵרֻמִּם = erumím. Mindhárom a jó szó mellett áll. |
| 5. kérdés: regiszter 1660 → 1663 | OK (a tény igaz) | `genezis/1Moz_3v7-24_bovitett.md:295-296` | A két végpont `tanulmany_regiszter.kinyer()` kimenete összevetve: 1660 → 1663; (tanulmány, szakasz, igehely) szerint elveszett 0, új 3: 1Móz 3:1, 3:10, 3:11, mind a v.7-es megjegyzés szakaszában. Teljes sorral azonos 1658; a másik kettő (1Móz 2:25, 3:7) csak a hivatkozás szövegében tér el. Tanulmányok (24), tartományok (26), figyelmeztetések, kihagyottak: azonos. |
| 5. kérdés: a 3 új hivatkozás tartalma | OK | uo. | `python eszkozok/lekerdez.py scan H5903 --szakasz "1Móz 2:25-3:11"` → 1Móz 3:7, 3:10, 3:11 (`scope=range:1Móz 2:25-3:11 \| forras=TAHOT_kivonat.tsv \| strong=H5903 \| n=3 \| ts=2026-12-23T13:28Z`); `scan H6175` → 1Móz 3:1 (n=1, ua.); `scan H6174` → 1Móz 2:25 (n=1, ua.). A mondatok állítása mindhárom versre igaz. |
| Terv 9.2 „a regiszter kimenete azonos” | nem teljesül, ismert eltérés | – | A fenti 3 új és 2 átírt sor miatt. Veszteség nincs. Az elfogadás a kapitányé; a tételszámba a kérés szerint nem számít. |
| 6. kérdés: `Gen.3.7` táblakulcs | OK | `genezis/1Moz_3v7-24_bovitett.md:300` | `konkordancia/Karoli_Strong_kivonat.tsv:48-51` első oszlopa `Gen.3.7`. A mondat ezt a táblát nevezi meg. A 292. sor `proza` besorolása is helyes: a `TAHOT_kivonat.tsv` kulcsa `1Móz 3:7` (1361. sor). |
| 7. kérdés: E8 = 0 a 23 tanulmányon | OK | – | `szabalyok.e8_igehely_format` a két végponton: 32 → 0. Az E12 195 → 195, az E13 206 → 204; az E13 a 32 érintett soron 2 → 0. |
| 7. kérdés: a régi verziósorok változatlanok | **ELTÉRÉS** (alacsony) | `genezis/1Moz_3v7-24_bovitett.md:10` | A 23 tanulmány verziósorai a két végponton összevetve: egy megváltozott. A „v2 — 2026.08.24” sorban `Gen.2.25` → `1Móz 2:25`, és bekerült az (*erumím*). A tartalma nem változott, és a terv 2. pontjának 2. lelete meg a tábla is megnevezi ezt a sort: az E8 = 0 enélkül nem érhető el. A két mérce tehát ezen a soron ütközik. |
| 7. kérdés: shell- és TSV-szabály | OK | `eszkozok/f74_e8_csere.py:22-34, 60-75` | UTF-8 wrapper az importok után; olvasás `split('\t')`, `csv` modul nincs; TSV-t nem ír. Írás előtt a teljes munkafát összeveti, eltérésnél megáll. `--ellenoriz --alap eeb100e84`: táblán kívül 0, E8 0, kilépés 0. |
| Brief 2. (1.), 3/3. pont | OK | csere-tábla | Címsorok, rövidített folytatás (295. sor), `kulcs`/`proza` besorolás a brief szerint. |
| Döntés helye | OK | `dontesek/uj/f75-tg1-1.md` | Helyőrző: DT-F74c (a terv „a” betűje helyett, az E26 miatt; a napló megindokolja). Az `f60a7b51e` commit üzenete még DT-F74a-t ír. |
| Napló: „Rontási próba … 1-es kilépés” | NEM ELLENŐRIZHETŐ | `naplok/TANULMANY_JAVITAS_GEPI_naplo.md` | Fájlmódosítás kellene hozzá; a kód olvasata szerint `most != vart` esetén 1 a kilépés. |
| A1 | OK | napló | A számok saját méréssel egyeznek. |
| A2 | OK | napló „Észrevett, nem javított” | Mindkét hely valóban nyitott: `1Moz_3v7-24:290` *arummim*, `1Moz_2v8-25:232` *céla*. |
| A3–A5 | OK | – | A diff párhuzamot, Remezt, Sodot, tanítót nem érint tartalmilag. |
| A6 | OK | – | Az E12–E13 találatai régiek, számuk nem nőtt. |
| Tanulmány-ellenőrzés 1–6. | nem futott | – | A diff csak alaki; a tartalmi ellenőrzés a 16 menet (#75) dolga. A 7. pont: kihagyva: #22. |
| code-review (medium) | OK | – | `code-review medium 1471`: 0 lelet. |
| CI | OK | – | `gh run view 51342633726`: `headSha` = H, `success`; `gh pr checks 1471`: minden kötelező ellenőrzés zöld, az `allo-draft` kimaradt. Helyi `futtat.py --valtozott … --diff-alap B --diff-fej H`: kilépés 0. |
| Tesztek | OK (CI) | – | `tesztek_1`, `tesztek_2` zöld. Az új szkriptnek nincs saját tesztfájlja; a brief nem kéri. |
| Lista 1: törölt/kiszűrt sorok | OK | – | 0 törölt sor a tanulmányokban (32 sor cserélve). |
| Lista 2: kulcstartomány | OK | – | 32 E8-soron 41 hely, mind a táblában. |
| Lista 3: nulla-diff hatóköre | – | – | A 13 tanulmány táblán kívüli soraira áll. Nem áll a regiszterre és a 10. sori verziósorra. |
| Lista 4: táblák Δ | OK | – | `git diff --stat B H -- adat konkordancia`: üres, minden tábla Δ = 0. |
| Lista 5: ⛔ pontok | OK | – | Kétes besorolást nem találtam; a 3 kiejtés a saját szótáblában áll, így ⛔ nem kellett. |

ELTÉRÉS: egy régi verziósor alakilag megváltozott (`1Moz_3v7-24:10`); javítást nem kíván, ha a kapitány a terv szerinti E8/E13-cserét itt elfogadja.

Megjegyzés, nem tétel: az `eszkozok/olvaso_szerver/manifest_pardes_db.tsv:70` és a `teszt_adat/pardes_meretek.tsv:89` `tanulmany_hivatkozas` sora 1660. Ez a `pardes.db` pillanatképe, amely az adatbázis újraépítésekor frissül (`naplok/F0.81_jelentes.md:15`), nem ennek a PR-nak a hibája.

Eljárás: a kért újraszámoláshoz a szerep parancslistáján túl csak olvasó `python -c`, `grep`, `sed`, `git show` és `gh pr view/checks` is futott; a repóban semmi nem íródott, a `/tmp`-ben néhány átmeneti kimenetfájl maradt.
