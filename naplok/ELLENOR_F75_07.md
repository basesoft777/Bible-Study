ELTÉRÉS: 2 tétel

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

## A. TM3.3, 7. menet, `genezis/1Moz_1v2-2v3_bovitett.md` — PR #1496

**Ítélet: ELTÉRÉS: 2 tétel**

1. **A Peshat új mondata az 1:27-nek tulajdonítja a *demút* szót, amely csak az 1:26-ban áll.**
   - Hely: `genezis/1Moz_1v2-2v3_bovitett.md:203`.
   - Idézet: „az 1:26 "alkossunk" (*aszá*) igéje után az 1:27 háromszor is a "teremtés" (*bará*) igéjével írja le, Isten *képére* (*celem*) és *hasonlatosságára* (*demút*), férfiként és nőként egyaránt”.
   - Bizonyíték: `scan H1823 --szakasz "1Móz 1"` → egyedül 1Móz 1:26; a Károli 1:27-ben sincs „hasonlatosság”; a tanulmány saját táblája (131. sor) is az 1:26-hoz rendeli. A régi mondatban az alany „a szöveg” volt (1:26-27), ezért ott ez igaz volt; a csúszást az átírás hozta be.
   - Javaslat: „Az ember teremtése (1:26-27) kiemelt helyet kap: a szöveg az 1:26-ban az "alkossunk" (*aszá*), az 1:27-ben háromszor is a "teremteni" (*bará*) igét használja; az ember Isten *képére* (*celem*) és *hasonlatosságára* (*demút*, 1:26) lesz, férfiként és nőként egyaránt, uralom-megbízással (1:28).”
2. **Névelőhiba a módosított mondatban.**
   - Hely: `genezis/1Moz_1v2-2v3_bovitett.md:296`.
   - Idézet: „rokon a itt bemutatott "Isten képmása" motívummal”.
   - Bizonyíték: a hiba örökölt (az alapban is áll), de a menet ezt a mondatot átírta (`ANTROP-003`), így a 8. kérdés körébe esik.
   - Javaslat: „rokon az itt bemutatott”.

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 1. Leletek és párjaik | OK | tanulmány 132, 137, 161, 203, 216, 234, 276, 294, 319, 321, 336, 346 | Mind a négy lelet elszámolva. A *celem*-érv párja a Drashban, a 4. pont összegzésében, a 6. és a 7. pontban is javult; a *tohú vavohú* jegyzet párja a 346. sorban is. |
| 2. A DT1242 (A) szövege | OK | 137, 216, 234, 319, 321 | A T0 „Mindenképp” és A) szövege átkerült; az eltérések (a másodlagos forrás megnevezése, jelölések) a naplóban állnak. |
| 2. Projekt-olvasat jelölése | OK | 216, 234, 294, 321 | Minden hely jelölt, ahol a tanulmány az uralom-olvasatot állítja. A Peshat (203) és a 4. szakasz Zsolt 8-bejegyzése (246–250) csak az uralom-megbízás tényét mondja, a képmással nem azonosítja. |
| 2. A három *bará*-mondat (DT1241) | OK | 132, 161, 319 | A T0 szövegével egyezik; a 161. sor lekérdezés-sort kapott. |
| 3. Kivétel | OK | 7, 39 | A tanítói lista neveire, az „Alkalmazás”-ra és a „nem azonosítva”-ra a verziósorokon kívül 0 találat. |
| 3. Üres „lásd …” | OK | 216, 234, 294, 321, 323, 336 | Minden utalás élő helyre mutat; az üres „6. pont” utalás kikerült. |
| 4. Nevek, művek | OK | 234 | Middleton állítása és a recenzió adata a T0 képviselő-táblájával egyezik, másodlagosként jelölve. A recenziót nem nyitottam meg. |
| 5. *bará* | OK | 161 | 47 igehely, 55 szó, a 2Sám 12:17 kivétele: egyezik a main `genezis/1Moz_1v1_bovitett.md:73` számaival. |
| 5. *celem* 17/10/6 | OK | 137, 234 | A BDB H6754 1. jelentésének helyei: 1Sám 6:5 (kétszer), 6:11, Ámós 5:26, 2Kir 11:18, 2Krón 23:17, Ez 7:20, 16:17, 4Móz 33:52, Ez 23:14 = 10, ebből 6 bálvány. A 2. jelentés 5 szó, a 3. jelentés 2: összesen 17. |
| 5. *eikón*, Ef 4:24 | OK | 292, 336 | 20 igehely, 23 szó. Az Ef 4:24 csak a v4 (történet) és a v7 verziósorban áll, lexikai egyezésként sehol; a TAGNT versében nincs G1504. |
| 5. *ruach* | OK | 334, 342 | 348 igehely, 378 szó. |
| 5. TEREMT-002, ANTROP-003 | OK | 276, 296, 346 | `adat/motivumok.tsv`: TEREMT-002 „feldolgozás alatt”; `motivumlog/PaRDeS_motivumok.md:40, 195, 298`: mindkettő szerepel. |
| 6. Sod | OK | 238 | A Sod változatlan, a hetedik napról szól; új Sod-tartalom nincs. |
| 7. Hatókör, törölt sorok | OK | – | 26 új, 60 törölt sor a tanulmányban. A törlések fő része az Alkalmazás-rész és a tanítói szakasz; a többi törölt sor a leletek és párjaik régi szövege. Az 5:3 és 9:6 BDB-besorolása és az `ANTROP-003` a naplóban indokolt. |
| 7. Verziósorok | OK | 3–39 | A v2–v6 változatlan. A v7 a fő változásokat megnevezi; az 5:3 és 9:6 besorolása, valamint az `ANTROP-003` csak a naplóban áll. |
| 7. Commit, írási jog | OK | – | A `TÖRLÉS-SZÁNDÉKOS` sor az `5101c9ba3` commitban áll. Három fájl változott, mind írható; az Ef 4:24 és a H7307 javítását a kapitány engedélyezte. |
| 8. Magyar szöveg | ELTÉRÉS | 203, 296 | Az 1. és a 2. tétel. |
| A1 | OK | 137, 161, 234, 276 | A `manual` rész (csoportosítás, cselekvő) jelölve. |
| A2 | OK | 276, 346 | Az elavult „hátralévő” jegyzetek a mai állapotot mondják. |
| A3–A5 | OK | 234 | Új tematikus párhuzam és új tanító nincs; a Remez változatlan. |
| A6 | OK | – | A CI E2–E37 jobja zöld; a megérintett sorokon tartalmi gondot az 1–2. tételen kívül nem láttam. |
| ⛔ pontok, döntési pont | OK | – | Merge, `adat/` írása, végleges döntésszám nincs; a helyőrző `DT-F75m`. |

**Látott, a hatókörön kívüli (tájékoztatás):**
- Az Ef 4:24 mint *eikón*-hely a menetnapló szerint a kereszthivatkozás-naplóban és a motívumnaplóban is áll; a gazda a TZ1 listájára adta.
- `:147–148`: „study/napló” angol szó a *celem* 3. jelentésének bekezdésében, nem érintett mondatban.
- A v7 verziósor *rúach* alakot ír, a tanulmány máshol *ruach*-ot.
