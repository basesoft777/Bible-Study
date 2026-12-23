RENDBEN

*Kivágás a közös ellenőri jelentésből (2026-12-23, 1. ellenőrzés); a közös pontok és a tanulmány blokkja szó szerint. Az ellenőr: `fuggetlen-ellenor`, `claude-opus-5-6`.*

## Közös rész

- **Brief és mérce:** `naplok/F75_MENET_BRIEF.md` (A és B), `naplok/F75_IRANYITAS.md`, `naplok/F75_INDITAS_HULLAM2.md`, `naplok/TANULMANY_JAVITAS_T0.md` (2. eset; 3. eset utolsó része; 4. eset), `F75_TANULMANY_JAVITAS_BRIEF.md` 2. szakasz, `naplok/TANULMANY_AUDIT_ugynok.md`, `naplok/F75_TERV_2026-12-23.md` 9.2. Mind `git show origin/main:<fájl>`-lal olvasva.
- **Tartomány:** A: `f24cdf84a..762ec8d75`; B: `483df8e01..235a664da`. Mindkét alap a merge-base az `origin/main`-nel (`git merge-base`). Szint: teljes.
- **Modell:** a kért `opus`, a tényleges `claude-opus-5-6`; egyezik. A két menetnapló is `claude-opus-5-6`-ot ír, a commitok `Co-Authored-By` sora Opus 5.6. Hogy a gazdák tényleg ezen futottak-e, a diffből NEM ELLENŐRIZHETŐ.
- **CI:** mindkét fejre zöld, bukott job nincs. #1496: futás 51403424399, `headSha` = `762ec8d75…`, success. #1497: futás 51402397804, `headSha` = `235a664da…`, success (`gh run view <id> --json headSha,conclusion`). Az `allo-draft` mindkettőnél kihagyva. Ezért a `futtat.py`-t nem futtattam újra.
- **code-review:** nem futott, a diff csak `.md` fájlokat érint.
- **Adattáblák:** egyik diff sem érint `.tsv` fájlt (`git diff --numstat <tartomány> -- '*.tsv'`: 0 sor), ezért minden tábla Δ-ja 0, bontási napló nem kell. A „nulla-diff” csak a táblákra áll, a tanulmányokra nem.

### A saját lekérdezések (`python eszkozok/lekerdez.py …`)

| Parancs | Eredmény |
|---|---|
| `scan H1254` | 47 igehely, 55 szó (`n=47`, `ts=2026-12-23T18:13Z`) |
| `scan H6754` | 15 igehely, 17 szó (`n=15`, `ts=2026-12-23T18:14Z`) |
| `scan G1504` | 20 igehely, 23 szó; Kol 1:15, Kol 3:10, 2Kor 3:18 és 1Kor 11:7 köztük van, az Ef 4:24 nincs (`n=20`, `ts=2026-12-23T18:14Z`) |
| `scan H7307` | 348 igehely, 378 szó (`n=348`, `ts=2026-12-23T18:13Z`) |
| `scan H1823 --szakasz "1Móz 1"` | 1 igehely: **csak 1Móz 1:26** (`ts=2026-12-23T18:14Z`) |
| `kollokacio H8414 H0922` | 3 vers: 1Móz 1:2, Jer 4:23, Ézs 34:11 |
| `kollokacio H2803 H6666` | 2 vers: 1Móz 15:6, Zsolt 106:31 (`ts=2026-12-23T18:14Z`) |
| `scan H2825 --szakasz "1Móz 15"` | 1 igehely: 15:12 |
| `lxx-hid "1Móz 1:26"`, `"1Móz 1:27"`, `"1Móz 5:3"` | mindháromban G1504 (εἰκόνα) |
| `karoli "Mt 27:45"`, `"1Móz 15:12"`, `"1Móz 1:26"`, `"1Móz 1:27"`, `"Zsolt 106:31"` | mind létezik, a tanulmányok állításával egyezik |
| a `Macula_heber_*.tsv` H1254-sorai, igetörzsenként megszámolva | Qal 38, Nifal 10, Piél 5, Hifil 1, összesen 54; az 1Móz 1:27 három alakja Qal |
| 2Sám 12:17 | a TAHOT-ban H1254 („he ate”), a Maculában H1262: a kivétel igaz |

## B. TM3.2, 6. menet, `genezis/1Moz_15_bovitett.md` — PR #1497

**Ítélet: RENDBEN**

Eltérést nem találtam.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. Leletek és párjaik | OK | tanulmány 44, 78, 91, 99, 104, 110, 176 | Mind a négy lelet elszámolva. A 15:6-olvasat párja a 4. szakasz alcímében és a motívumjegyzetben, a sötétség-lelet párja az 1/b. szakaszban (44) is javult. |
| 2. A DT1240 (A) szövege | OK | 78, 91, 104 | A T0 „Mindenképp” és A) szövege teljesen átkerült; a „helyettesítő igazság” és az „idegen igazság” kikerült. |
| 2. Projekt-olvasat jelölése | OK | 91, 104, 110, 176 | Jelölve. A Róm 4:3-idézet (112–115) és az Összegzés „hit-igazság tanítás” íve (124) jelöletlen: a T0 szerint az idézés tény, nem a vita tárgya; a napló indokolja. |
| 3. Kivétel | OK | 5–6, 9 | A tanítói lista neveire, az „Alkalmazás”-ra és a „nem azonosítva”-ra a verziósorokon kívül 0 találat. |
| 3. Üres „lásd …” | OK | 78, 91, 99, 110, 146, 176 | Minden utalás élő helyre mutat. |
| 4. Kálvin, Wright | OK | 104 | Mindkét állítás és hivatkozás a T0 képviselő-táblájával egyezik, ott elsődleges forrásként. A két weblapot nem nyitottam meg. |
| 5. Számok | OK | 104 | H2803+H6666: 2 vers, egyezik; más új szám nincs. |
| 6. Sod | OK | 99 | A Peshat második jelenete (80: Isten egyedül vonul át, sötétedés után), a Remez első pontja (85: az ember passzív, mély álom) és a Drash második bekezdése (93: egyoldalúság) tényleg ezt mondja. A Mt 27:45 párhuzama „Ha …” alakú. Új Sod-tartalom nincs; az utolsó tagmondat szűkíti az állítást. |
| 6. Peshat és 4. szakasz | OK | 78, 110 | A Peshat a betudás tényét mondja, a módját a vitatott pontra hagyja; az alcím jelölt. |
| 7. Hatókör, törölt sorok | OK | – | 13 új, 27 törölt sor a tanulmányban: az Alkalmazás-rész és a tanítói szakasz, valamint 7 átírt sor. |
| 7. Verziósorok | OK | 3–10 | A v2 változatlan; a v3 megnevezi a leleteket és a kivételt. |
| 7. Commit, írási jog | OK | – | A `TÖRLÉS-SZÁNDÉKOS` sor a `235a664da` commitban áll; három fájl változott, mind írható. |
| 8. Magyar szöveg | OK | 44, 78, 91, 99, 104, 110, 176 | A változott mondatok értelmesek. A "New Perspective on Paul" irányzatnév, idézőjelben, örökölt. |
| A1 | OK | 104 | A lekérdezett állítás mellett ott a proveniencia-sor; a Sod levezetését a napló `manual`-nak jelöli. |
| A2 | OK | – | A diffben nincs nyitott tétel. |
| A3–A5 | OK | 85–87, 120 | A tematikus párhuzamok jelölése változatlan; új tanító nincs. |
| A6 | OK | – | A CI E2–E37 jobja zöld. |
| ⛔ pontok, döntési pont | OK | – | Merge, `adat/` írása, végleges döntésszám nincs; a helyőrző `DT-F75l`. |

**Látott, a hatókörön kívüli (tájékoztatás):**
- `:29`: két angol szó a magyar szövegben („later Jer 34:18-19”, „still a pátriárka-korban”); a gazda is naplózta.
- `:78`: a „chásav le-cedaká” alak *le-* elöljárója az 1Móz 15:6-ban nincs, a Zsolt 106:31-ben van (TAHOT: H9005 a H6666 előtt csak ott); a gazda is naplózta.
- `:67`: a „számította-őt” ragja a TAHOT szerint nőnemű („azt”); a gazda is naplózta.
- `:54`: nullázatlan Strong-szám (H539), nem érintett sor.
