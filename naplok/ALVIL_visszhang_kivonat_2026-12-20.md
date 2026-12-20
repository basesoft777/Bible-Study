# ALVIL-001 — B38/B39 visszhang-kivonat előkészítése (2026-12-20)

A kivonat próbaterve; a tervező a kalibrációhoz lefuttatta a determinisztikus lekérdezéseket (main `e24c5afe9`), az eredmény (71 hely, Vulgata-alakok, 3 BDB-sor, hamis találatok jelölve) itt áll. Táblába (`adat/visszhang_megfelelok.tsv`, `adat/visszhang_tanuk.tsv`) csak a KU3-ban, döntéssel, `adat/jeloltek.tsv` útján kerülhet. Nyitott szerkesztői kérdés: az ÚSZ-ág 11 sorának bevétele.

# ALVIL-001 visszhang-kivonat: próbaterv egy MiniMax-futáshoz (sablon 12.)

*Alágens (claude-opus-5-5), csak olvasva, 2026-12-20. Fej: `e24c5afe9146aa72ed7a70f664b53a685c11b1ec` (origin/main; a `b464271f5`-höz képest a bemenetek nem változtak). Alap: N316, N317, KU3 (`adat/terv_lepesek.tsv` 69. sor), D48, D49. A szerkesztő jóváhagyására vár.*

## Röviden
- **A kérés:** egy MiniMax-futás két napló-kivonatot készít. (A) A B38-hoz: a 15 zsoltárversben és a 11 újszövetségi helyen a Vulgata szava a seólra/hádészra, és a BDB rokon nyelvi sorai. (B) A B39-hez: a tanúindexek jelöltjei a 71 Remez/Sod-helyre. A futás nem ír adattáblát, és nem ítél.
- **Az ajánlás:** MiniMax, egyetlen futás. Indok: a D49 erre a csomagra szól, a futás nem a Claude-keretet terheli, és a teljes válasz ismert, így pontosan mérhető.
- **Őszintén:** mindkét rész determinisztikus lekérdezés, és a terv lekérdezése a választ már megadta. A futás haszna a kész naplóalak és a D49-út első mért adatelőkészítése, új tudást nem hoz. Ha ez nem ér meg egy pontot, a futás elmarad, és a kapitány a lekérdezésből írja meg a naplót (kb. 15 perc Claude-idő).
- **A többi út:** a DeepSeek nem kell: fizetős API, és 12-16-án ugyanezt már lefuttatta az egyverses láncra. A Sonnet-alágens a szűkebb Claude-keretből fizet, ezért csak tartalékút.
- **Az ár:** kb. 1 pont a MiniMax heti kvótájából (legfeljebb 2), 16:00–02:00 között, kb. 30 perc emberi idővel.
- **A megállás:** ha egy kalibrációs tétel eltér, ha valahol hiányzik a proveniencia, vagy ha a klónban más is változott, a kimenetet nem használjuk, és második futás nincs.

## 1. Mit állít elő, és mit nem
**A: B38-kivonat** (`_ki/ALVIL_B38_kinyert.tsv`, 29 sor; a `visszhang_megfelelok.tsv` 14 oszlopa és a `jelentes_angol`, mint a DeepSeek 12-16-i kivonatában):
- 15 `vulgata`-sor: H7585 a Zsolt 6:6, 9:18, 16:10, 18:6, 30:4, 31:18, 49:15, 49:16, 55:16, 86:13, 88:4, 89:49, 116:3, 139:8, 141:7 versben (a DT1216 lánca; a TAHOT mind a 15-ben H7585-öt ad).
- 11 `vulgata`-sor: G0086 a Mt 11:23, 16:18, Luk 10:15, 16:23, ApCsel 2:27, 2:31, 1Kor 15:55, Jel 1:18, 6:8, 20:13, 20:14 helyen. Ez a 9. szakasz ÚSZ-ága (6-os sablon, „A 9. Hatástörténet szabályai” 2. (b)); a KU3 nem említi, ezért **hatóköri kérdés**. Javaslat: vegyük be, ugyanaz a művelet.
- 3 `bdb`-sor: a H7585 rokon nyelvi alakjai.
- Mezők: az `alak` szó szerint a forrásból, `kinyeres=modell`, a `modell` a tényleges név, az `ellenorzes` üres. Proveniencia soronként: `scope=ALVIL-001 lánc-szó <Strong> <igehely> | forras=<tábla> | ts=…`.

**B: B39-jelöltlista** (`_ki/ALVIL_B39_tanujelolt.tsv`): az `elofordulasok.tsv` Remez/Sod-szintű ALVIL-001 soraiból, a tartományt versenként bontva, 71 vers. Mindegyikre az összes olyan indexsor, amely pontosan a verssel kezdődik: HCF (atya, év, mu_id, hcf_id), rabbinikus (mű, hely), Glossa (forras_vers, sorszám). Ahol a vers egy tartomány belsejébe esik, ott csak darabszám készül. Szöveg nem kerül át; proveniencia soronként.

**C: összesítő** (`_ki/ALVIL_kivonat_osszesito.md`): a számok, az üres alakú és a bizonytalan sorok egy-egy mondattal, a futtatott szkriptek (ezek is a `_ki/` alatt).

**Amit nem csinál:**
- Targum-sort: a Zsoltárokhoz és az ÚSZ-hez nincs forrás, a cella szövegét a generátor adja (6-os sablon, 4.11, 0. pont).
- LXX-sort: azt a `megfelelo_kinyer.py lxx` gépileg írja a táblába.
- Tanú-ítéletet és `kapcsolat`-mondatot: tartalmi döntés, a D49-en kívül esik, és a forrásszöveg a klónon kívül van (`D:\pardes_tanu\`).
- Chain Lineage-lekérdezést (hálózat), táblaírást, `jeloltek.tsv`-sort, commitot.

A kapitány a fájlokat doku-PR-ban `naplok/KULSO_MINIMAX_ALVIL_*_<dátum>` néven teszi be. Táblába sor csak második kéz után kerül (`beolvas --atnezes`), a B39-be csak igazolt tanú.

## 2. Ismert megoldás, a futás előtt rögzítve
*Proveniencia: `scope=ALVIL-001 15+11 vers, 71 Remez/Sod-hely | forras=Vulgata_Clementina.tsv (megfelelo_kinyer.versszoveg, Károli-kulcs), TAHOT_kivonat.tsv, LXX_OS/psalms-lxx.tsv, BDB_teljes_unabridged.tsv, BDB_rokon_irasok.tsv, Tanu_atyak_index.tsv, Tanu_rabbinikus_index.tsv, Glossa_Ordinaria.tsv (kozos.vulgata_karoli) | ts=2026-12-20T16:35Z` (csak olvasó szkript, `b464271f5`).*

| # | Tétel | Helyes válasz |
|---|---|---|
| A1 | Zsolt 86:13 | az alak `inferno`; az `inferiori` nem az (az a תַּחְתִּיָּה szava) |
| A2 | Zsolt 49:15 | két előfordulás: `inferno · inferno` |
| A3 | Luk 16:23 | üres alak; a megjegyzés: a Vulgatában a 16:22 végén áll („in inferno”), a gépi összevetés a 23. versben nem találná |
| A4 | 1Kor 15:55 | üres alak; a megjegyzés: a Vulgata kétszer `mors`-t ír (a kritikai olvasatot követi) |
| A5 | Vulgata-számozás | a megjegyzésben, az ISTENTISZT-001 Zsolt 116:13-as sorának mintájára: 16:10 = Vg 15:10; 116:3 = Vg 114:3; 139:8 = Vg 138:8 |
| A6 | BDB | 3 sor: óarámi שאול, szír ܫܝܽܘܠ, asszír šu-alu (a BDB szerint „dubious”); más nyelv nincs |
| A7 | `inferi` (Zsolt 49:16, 89:49, Mt 16:18) | a lemma nem `infernus` (annak birtokos esete `inferni`): vagy `inferus`, vagy jelölés a bizonytalan sorok között |
| A8 | a többi 22 Vulgata-sor | Zsolt 6:6 inferno, 9:18 infernum, 16:10 inferno, 18:6 inferni, 30:4 inferno, 31:18 infernum, 49:16 inferi, 55:16 infernum, 88:4 inferno, 89:49 inferi, 116:3 inferni, 139:8 infernum, 141:7 infernum; Mt 11:23 infernum, 16:18 inferi; Luk 10:15 infernum; ApCsel 2:27 és 2:31 inferno; Jel 1:18 inferni; 6:8, 20:13, 20:14 infernus |
| B1 | kizárt helyek | a Zsolt 16:10, az ApCsel 2:27 és 2:31 (Peshat/Drash), valamint a Luk 16:23 (Peshat) nincs a listán |
| B2 | összesen | 71 hely; HCF 270 sor (+73 a tartományon belül), rabbinikus 658 (+918), Glossa 46; üres hely nincs |
| B3 | Hós 13:14 | HCF 16 sor (14 atya), rabbinikus 10, Glossa 0 |
| B4 | Zsolt 18:6, Glossa | 1 jegyzet, a Vulgata PSA 17:6-é („Dolores inferni”), nem a PSA 18:6-é |
| B5 | 1Kor 15:55 | HCF 14 sor (10 atya), rabbinikus 0, Glossa 1 |

A mérce: a kimenet csak akkor használható, ha az A1–A8 és a B1–B5 mind egyezik. Egybevetésként, nem vak mintaként: a DeepSeek 12-16-i Zsolt 16:10-es Vulgata-sora és 3 BDB-sora egyezik az A8-cal és az A6-tal.

## 3. Eldönthető bemenet
Minden bemenet a klónban van: a fenti táblák, a `megfelelo_kinyer.py` és a `kozos.py` (importálja, nem írja újra), a HAMART-001 és az ISTENTISZT-001 mintasorai, a DeepSeek-kivonat, a SEMA 2.53/2.57. Hálózat és `D:\pardes_tanu\` nem kell. Minden sor helyes válasza a forrásból eldönthető; egyedül az A7 mérlegelés, ezért ott csak jelzést kérünk.

## 4. A hívás (terminálfülön; mellette `python C:\Users\bases\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_28c09830-9f80-4141-a0bd-81a696a659a7\mcode_figyelo.py`)
```powershell
cd C:\Users\bases\Desktop\Bible-Study; git fetch origin; git rev-parse origin/main   # várt: e24c5afe9146aa72ed7a70f664b53a685c11b1ec
git clone --no-hardlinks --local . D:\Claude\Bible-Study\mm-alvil-kivonat; cd D:\Claude\Bible-Study\mm-alvil-kivonat
git checkout --detach e24c5afe9146aa72ed7a70f664b53a685c11b1ec; git remote remove origin; git branch -D main
git reflog expire --expire=now --all; git gc --prune=now; Remove-Item CLAUDE.md; New-Item -ItemType Directory _ki | Out-Null
& C:\Users\bases\.minimax-code\mcode.cmd exec --cwd D:\Claude\Bible-Study\mm-alvil-kivonat --model minimax/MiniMax-M4 --effort high --permission smart --max-steps 30 --timeout 20m --file D:\Claude\mm-alvil\eloszo.md --file D:\Claude\mm-alvil\kerdes.md -o D:\Claude\mm-alvil\valasz.md "Hajtsd vegre a kerdesfajl A, B es C pontjat az eloszo szabalyai szerint."
```

## 5. Ráfordítás és megállás
- **Korlátok:** 30 lépés (a becslés kb. 20), 20 perc, `--effort high` kifejezetten kiírva (az M4 alapértéke `max`; a D48-ban a `high` lett mérve).
- **Kvóta:** a kalibráció négy futása 4 pontba került (76 → 72%). Ez egyetlen futás, ×1,7-es tartalékkal legfeljebb 2 pont; a `/status` előtte és utána is rögzítendő.
- **Claude-idő:** a klón és a pontozás kb. 15 perc a kapitánynál; a pontozást szkript végzi a 2. pont táblája alapján.
- **Nem indul:** ha nem a 16:00–02:00 közötti sávban vagyunk; vagy ha a fej nem `e24c5afe9`, és a bemenetek változtak (`git diff e24c5afe9..<fej> -- konkordancia/Vulgata_Clementina.tsv konkordancia/Tanu_* konkordancia/Glossa_Ordinaria.tsv konkordancia/BDB_* konkordancia/TAHOT_kivonat.tsv adat/elofordulasok.tsv eszkozok/visszhang/` nem üres). Ilyenkor előbb a 2. pontot újra kell mérni.
- **Nem használjuk, és nincs második futás**, ha:
  - az A1–B5 bármelyik tétele eltér;
  - egy sorból hiányzik a proveniencia, vagy hibás az alakja;
  - nem 29 sor, illetve nem 71 hely készül;
  - a klónban a `git status --porcelain` mást is mutat, mint ` D CLAUDE.md` és `?? _ki/`, vagy a HEAD elmozdult;
  - a futás korlátba ütközik kimenet nélkül.

  Ilyenkor a napló a 2. pont lekérdezéséből készül, Claude-dal.

## 6. Az előszó és a kérdésfájl vázlata
**Előszó** (`eloszo.md`):
- Adatelőkészítő vagy, magyarul válaszolsz; csak mechanikus kivonatot készítesz, tartalmi ítéletet nem hozol.
- A klónban követett fájlt nem módosítasz; minden kimenet és szkript a `_ki/` alá kerül; hálózatot nem használsz.
- A TSV-t `split('\t')`-tel olvasod, a `#`-kal kezdődő sor megjegyzés; nagy táblát kulcs szerint olvasol; héber, görög vagy latin szöveget tartalmazó kódot fájlba írsz.
- Hiányt nem töltesz ki: üres mező és megjegyzés kerül a helyére. Minden sorhoz proveniencia tartozik; a bizonytalan sor megmarad, és az összesítő felsorolja.
- Legfeljebb 28 lépés; a válasz utolsó sora `KÉSZ` vagy `RÉSZLEGES: <ok>`.

**Kérdésfájl** (`kerdes.md`): BASE = `e24c5afe9`; az A, B és C pont az 1. szakasz szerint. Benne van a 26 vers, az oszloplisták, a Károli-kulcs útja (`megfelelo_kinyer.versszoveg('vulgata')`, a Glossánál `kozos.vulgata_karoli`), a minták (a HAMART-001 bdb-sorai, az ISTENTISZT-001 Zsolt 116:13-as sora) és a tiltások. A megoldás nem kerül bele.

## 7. Utána (nem a futás része)
1. A KU3 első fele: a gazda beírja a kritériumba „a Zsolt 6–141 láncára” megnevezést. Addig a generátor egyverses láncot lát, és a `beolvas`, illetve az `lxx` hiába fut.
2. B38: második kéz átnézés-bemenettel, más modellel; utána `beolvas`, majd `lxx --motivum ALVIL-001`. Várható: mind a 15 versben ᾅδης, a 49:15-ben kétszer.
3. B39: Opus-kinyerő a forrásszövegen, utána második kéz. Ha nincs igazolt tanú, a lezárásról a szerkesztő dönt. A B-lista adja a költségbecslés alapját (D40 5.).
