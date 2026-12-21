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
