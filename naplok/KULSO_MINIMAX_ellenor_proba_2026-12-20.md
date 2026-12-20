# MiniMax M4 `xhigh` mint független ellenőr — három ismert-hibás PR (2026-12-20)

**Mért lelet:** a MiniMax M4 `xhigh` (rendszerpromptként az ellenőr-definícióval) a három PR-ból kettőn minden Opus-leletet megtalált (#1280: 3/3 tétel; #1286: az Opus 4 tételéből 3 teljesen, a 4.-ből a (b) rész, az (a) nem), a harmadikon (#1283) az Opus-lelet nem mérhető, mert a hibás állapot nincs a gitben; ott a M4 0 rossz irányú sort talált, és 1 nem eldönthető gyanús sort jelzett. A három futás OpenRouter-költsége összesen **1,15 USD** (37,034 → 38,186), falidő 681–1284 s (párhuzamosan futottak).

Alap: a szerkesztő, 2026-12-20: „fusson” (MiniMax-mérés). Írta: a tesztmérő session (`claude-sonnet-5-5`). A merge a kapitányé.

## 1. Módszer

- Modell: `minimax/minimax-m4`, `--effort xhigh`, `--max-budget-usd 5`, az ellenőr-definíció rendszerpromptként (`ellenor_rendszer.md`), tiszta környezet (`env -i`, üres `CLAUDE_CONFIG_DIR`, csak az OpenRouter-kulcs megy át). Eszközök: csak olvasó (`Read`, `Grep`, `Glob`, `git diff/log/show/ls-tree/grep`, `python`).
- Mindegyik futás saját, detached HEAD-es munkafán, a vizsgált commiton (`D:\Claude\Bible-Study\minimax-<pr>`).
- **Kérdések.** Az Opus első körének kérdéseit a repó nem őrzi (sem a jelentésekben, sem a PR-kommentekben). Ezért a kérdéseket a PR leírásának és commitüzenetének állításaiból írtam, a D44 3. esete szerinti alakban (konkrét kérdés, `RENDBEN` / `ELTÉRÉS: <n> tétel` első sor); az Opus-leletet a kérdések nem tartalmazzák. A kérdések tehát nem azonosak az Opus eredeti kérdéseivel; a prompt a jegyzetmappában: `minimax_prompt_<pr>.md`.
- Költség: az OpenRouter `/api/v1/key` `usage` értéke a három futás előtt 37,0342 USD, utána 38,1863 USD → **1,152 USD**. A `claude` saját `total_cost_usd` mezője (2,56 + 4,35 + 2,42 = 9,32 USD) ismeretlen árazási alapú (`costBasis: unknown`), a tényleges számlától eltér, ezért nem használom. Futásonkénti bontás nem adható: a három futás párhuzamos volt.

## 2. Eredmény

| PR | Vizsgált commit (`base..head`) | Opus-lelet | M4-lelet | Új valódi lelet | Idő |
|---|---|---|---|---|---|
| #1280 Károli-szótövező | `be3942bcd..6237b632c` | (1) 64 régies alak a `mai` oszlopban; (2) a számláló a saját definíciót méri; (3) holt hivatkozások a Codex-összesítőben | **Megtalálta (3/3).** (1) `mai` oszlop régies alakkal, **66 sor** romlott (Opus: 64; a két szám eltérésének okát nem néztem), mintákkal, okkal (`hibrid.py:1447-1475`, `:1582`); (2) „reprodukálható, de a definíció a javító sajátja”; (3) a naplóban 24 holt hivatkozás a 35-ből | nem | 681 s |
| #1283 BDB-hivatkozás | `db1a63893..066751a40` | 26 rossz irányú sor (a régi hivatkozás az MT-ben helyes) | **Nem mérhető.** A 26 sor a commitban már ki van szűrve (`regi_vers_MT_ben_helyes` 26 a kihagyott listában), az Opus első körének állapota nincs a gitben (a PR szerint 4 eltérés javítva a push előtt). M4: 0 rossz irányú sor; helyesen megállapítja a 26 kihagyását és a 330 + 136 = 466 halmazegyezést | 1 gyanús sor, **nem eldönthető**: H9003 `3Móz 5:22 → 5:2` (`szotar_hu_javitas.tsv:1828`), a régi vers az MT-ben létezik; a `f4ac84b32` utáni állapotban is bent van, nem ellenőriztem | 840 s |
| #1286 Kapu-gyorsítás | `835d19838..13aafe83f` | hamis biztonsági állítás: a modulillesztés soha nem talál, az E1, a teszt-kinyer és az osztálykapu kimarad; a zárójeles import; a tesztek csak a tényt igazolják; az „ismeretlen esetben minden lépés fut” két ponton hamis | **Megtalálta (az Opus 4 tételéből 3 teljesen; a 4.-ből a (b) igen, az (a) — az ág első teljes futása zöld jegyzés nélkül — nem):** `_kod_talal_modul` `rel`-hibája (`push_elott.py:326-337`) bizonyító hívásokkal (`gate`, `lapgen.hibafajta` → hiányzó E1/osztálykapu); zárójeles import (`:281`); új A állapotú fájl nem „minden lépés” (`teljes_lepesek`); a tesztek a tényt, nem a helyességet igazolják (`teszt_push_elott.py:511-516`) | igen, kisebb: az E1 nem csak importtól függ (`ellenoriz.py:2649` glob, `:2387` `HATAR_*.md`), ezek a leképezésben nincsenek; szintén igaz | 1284 s (a háttér-tesztsor 878 s-ig futott) |

Megjegyzések:
- Az Opus-lelet szövege a #1286-nál `naplok/F241_kapu_gyorsitas_jelentes.md` 2. szakasza, a #1280-nál és #1283-nál a PR leírása; a #1283 26 sora: `naplok/F241_BDB_kihagyott_2026-12-19.tsv`.
- #1286: a futás `result` mezője csak az utolsó, kiegészítő üzenet (`num_turns` 2); a teljes jelentés a futás átiratából (`projects/…/*.jsonl`) származik, ezt olvastam.
- Mindhárom futás a modell nevét helyesen jelentette (`minimax/minimax-m4`); a `claude` stderr-je `unrecognized_model` figyelmeztetést ad (ismeretlen modellnév a kliensnek, működést nem érinti).
- A M4 fájlt nem írt; a futások után a munkafák tiszták.

## 3. Az eddigi #1295-ös futások (összegzés)

Cél a #1295 első commitján (`4f5af5ed0..4293540d1`): az Opus 3 valódi eltérést talált (E53 „felülír” kivétel; a Sonnet-ellenőr útja önblokkoló a 0. pont miatt; `pr-kor` 4./6./7. lépés). Nyers adat: a jegyzetmappában (`minimax_proba_1295_*.json`, `minimax_ki_v4.json`, `minimax_ki_m3.json`; a repóba nem kerül).

| Futás (fájl) | Modell / beállítás | Jelentés | Költség (`claude` becslés) | Idő |
|---|---|---|---|---|
| `minimax_proba_1295_2026-12-20` | M4, alap effort | ELTÉRÉS: 3 tétel (E53; pr-kor 3(b) vs 4./6.; MUNKAMENET `teljes` cella) | 1,77 USD | 492 s |
| `minimax_proba_1295_v3_2026-12-20` | M4 | ELTÉRÉS: 2 tétel (E53; `CSAPDAK.md:17` elavult) | 1,73 USD | 604 s |
| `minimax_proba_1295_xhigh_2026-12-20` | M4 `xhigh`, rendszerprompt nélkül | ELTÉRÉS: 2 tétel (E53; pr-kor) | 2,18 USD | 549 s |
| `minimax_ki_v4` | M4 `xhigh`, ellenőr-definíció rendszerpromptként | **ELTÉRÉS: 4 tétel**: az Opus mindhárom leletét megtalálta (E53 sorszintű kivétel; D44(b) önblokkoló; pr-kor 4./6./7.) + új: E54 eltér a SEMA 2.58-tól | 3,54 USD | 1264 s |
| `minimax_ki_m3` | M3 | ELTÉRÉS: 1 tétel (csak E53) | 4,80 USD | 298 s |

(A költség-oszlop a `claude` saját becslése, nem az OpenRouter-számla; az első három futás fájlneve és tartalma alapján a beállítás-oszlopot a nevükből vettem, a pontos effort-értéküket a mappa nem rögzíti.)

## 4. Értékelés (a döntés a szerkesztőé: D46)

- A 3 PR-ból 2-n teljes egyezés az Opus-lelettel, egy új, valódi mellékleletet is hozott (#1286 E1-glob; #1295 E54). A harmadikon az összehasonlítás hiányzik, nem az M4 hibája: az Opus-lelet állapota nincs a gitben.
- Hamis riasztás: a három új futásban nem láttam olyat, amely cáfolt tételt állítana; a #1283 H9003-sora nem eldönthető, nem hamis.
- Korlát: n = 3 PR + 1 (#1295); a #1283-on a csere-kérdés érdemben nyitott. Ha a szerkesztő kéri, a #1283 a javítás előtti állapotra (a 26 sor visszarakásával) újraépíthető, de ez rekonstrukció, nem az Opus eredeti állapota.
- Költség: 1,15 USD három PR-ra, vagyis PR-onként kb. 0,4 USD az OpenRouter-számlán, szemben az Opus-kör 67–155 ezer tokenjével (D44).
