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
