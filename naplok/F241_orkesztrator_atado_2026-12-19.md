# F241 — orkesztrátori átadó, 2026-12-19 (pillanatfelvétel, kb. 15:40 CET)

*A szerkesztő kérésére készült („Készíts átadót az orkesztrátori sessionről a projekt koordinációs szabályai szerint.”, majd: „Inditsd el az új integrátort, te pedig csatlakozz le.”, 2026-12-19). Pillanatkép: ami azóta változott, azt az élő állapot (`git`, `gh`, `list_sessions`) dönti el. A tartós szálállapot és a döntések: `naplok/F241_IRANYITAS.md`, D37 (ezen az ágon). Az előd: `claude-opus-5-5`, session `local_338c998e-8993-4c1f-8ce2-4c289a600601` („Orkesztrátor”, 2026-12-15-től).*

## 0. Mért állapot (2026-12-19 kb. 15:30)

| mit | érték | honnan |
|---|---|---|
| `origin/main` | `2ce83781c` (#1277, 2026-12-15 08:38) — **azóta semmi nem olvadt be** | `git log origin/main -1` |
| fő munkafa | `C:\Users\bases\Desktop\Bible-Study`, `main` `2ce83781c`; 345 `git status --porcelain` sor: 2 módosított generált fájl (`naplok/ALLITAS_HAMART-001.md`, `…ISTENTISZT-001.md`, a Codex állítás-előmérése frissítette), a többi követetlen `naplok/KULSO_*` és `.agent-teams/`, `pardes.db.bak-20261213`, `sablonok/KULSO_FELADAT_SABLON.md` | `git status --porcelain \| wc -l` |
| nyitott PR-ok | 10. F241: **#1278** (a 2026-12-15-i orkesztrátori PR a D36-tal, MERGEABLE, CI zöld/SKIPPED), **#1269** és **#1267** (piszkozat, CONFLICTING); a többi régi, nem F241 | `gh pr list --state open` |
| gép sora | üres; a saját munkakönyvtárnak nincs jegye | `python eszkozok/gepsor.py allapot`, `leszed --szaraz` |
| worktree | 57 | `git worktree list \| wc -l` |
| heti keret | 0% (nullázódott 2026-12-19 15:00; következő: 12-26) | `get_usage` |

## 1. Cél és engedélyezett munka

- **Cél:** a Biblialex motívumlexikon. Most elsődleges a lapgenerátor befejezése; a mérce a hat küszöbös lap (`adat/lap_kuszob.tsv`) látható hibamentessége, a kiadás az összevont C5 után (`IRANY.md`, `F241_IRANYITAS.md` D20, D32, D35).
- **Engedélyezve és fut:** a külső modellek ellenőrzött eredményeinek **bevitele** (a szerkesztő, 2026-12-19: „Igen, indítsd”). Négy gazda dolgozik (2. pont).
- **Nem indult, a szerkesztő szavára vár:** a kiadási út (D35 reset utáni kör): friss lapok a HAMART-001-re és az ISTENTISZT-001-re, kettős átolvasás (Opus + Codex), #1267 és #1269 befejezése, ANTROP-001 nulláról, K57, C5, kiadás. Az előd javasolta a párhuzamos indítását („a bevitellel párhuzamosan a kritikus út is”), a szerkesztő még nem válaszolt.
- **Nem engedélyezett:** az olvasó-szerver fejlesztése (`IRANY.md`: az ANTROP-001 próbalapig szünetel).

## 2. Futó munkaszálak (2026-12-19 15:27-kor mind `working`)

| gazda | session | ág / worktree | modell | feladat |
|---|---|---|---|---|
| Bevitel-doku | `local_341ac49a-38ee-42ab-868e-0ac059a6f261` | `claude/f241-kulso-doku-4ba54e`, `D:\Claude\Bible-Study\f241-kulso-doku-4ba54e` | Sonnet 5.5 (a következő körétől; a szerkesztő: „Igen, állítsd át a doku- és adat-gazdát Sonnetre”) | dokumentum-PR: a kérdésfájlok és a várt kimenetek; a 229 köztes fájl kiköltöztetése (`D:\Claude\kulso_mentes_2026-12-19\naplok_koztes\`); a SECE-fájlok átnevezése (`KULSO_DEEPSEEK_SECE_*` → `KULSO_CODEX_SECE_elso_kez_*`); a 13 konzisztencia-javítás; `.gitignore`: `.agent-teams/`; a döntések `dontesek/uj/`-ba |
| Bevitel-Károli | `local_7d9f3c35-df52-4e5c-a3c4-0b6b581e0622` | `claude/f241-karoli-bevitel-000e74` | Opus 5.5 | 3 PR sorban: Károli-patch (`naplok/KULSO_CODEX_karoli_bevitel_2026-12-18.diff`; 3 008 → 1 004, `meres.py` 84/113); K54-számlálójavítás (a mentésből); héber szórend (DeepSeek C1/lánc + 2 kézi javítósor) |
| Bevitel-adat | `local_6214ee81-804a-4000-95e5-1feb3e8dc88a` | `claude/f241-sece-bdb-adat-79c35c` | Sonnet 5.5 (a következő körétől) | SECE: 35 + 15 kétkezes javítás, a G2928 = לָאַט, homonim H2416C; utána a BDB 466 kétkezes igehely-javítás |
| Bevitel-kapuk | `local_ea40bc59-4bc8-4cc0-9bf6-6d530976fba2` | `claude/f241-kapuk-bevitel-435019` | Opus 5.5 | két kapu (bemenet-teljesség, üres szakasz), figyelmeztető módban, a 6 kivétellel; utána a kapu-gyorsítás **valódi falidő-méréssel** |

**⚠ Hibás visszaküldési cím:** a négy gazda briefje a jelentést és a kérdéseket a `local_c7de0c84-76bd-4fb5-b89f-647610f37bc9` címre kéri, ez az előd **indítójáé**. Az előd saját azonosítója `local_338c998e-…`. Az utód **első teendője**, hogy mind a négynek üzen: a jelentés és a kérdés mostantól az utód saját azonosítójára megy.

**Merge-szabály:** egyik gazda sem merge-el; a merge az integrátoré (DT1127: CI zöld, a független ellenőr eltérés nélkül zárt, kiadott lapot nem érint). A közös táblákat (`adat/hibaokok.tsv`, `adat/javitosor_ok.tsv`) író ágak sorban olvadnak be (rebase merge előtt). A Károli-gazda 1. és 2. PR-ja ugyanazt a `folt_szamlalo.py`-t érinti: szigorúan sorban.

## 3. Döntések és nyitott kérdések

**Meghozva** (a szerkesztő, 2026-12-19, kérdésre adott válasz; részletek: `F241_IRANYITAS.md` D37):
- ALVIL-001 lánca: „D: Zsolt 6–141”;
- SECE G2928: „לָאַט”;
- K54 Károli-számláló: „Javítás PR-ban”;
- kivétellista: „Elfogadom”.

**Nyitott, a szerkesztőé:**
1. **A kiadási út indítása** (1. pont). A javaslat: a bevitellel párhuzamosan, mert más fájlokat ír. A lapgen-futások osztoznak a gépen.
2. **A K54 bukó módra váltása**, a bevitelek után, újraméréssel.
3. **A héber szórend H1980/17-e** (kézi döntés; a Károli-gazda hozza).
4. **Az ALVIL-001 lánca utáni teendők:** a láncmegnevezés a kritériumba, a visszhang-kinyerés újra a 15 versre (DeepSeek vagy Codex; a kiírás mintája: `naplok/KULSO_DEEPSEEK_ALVIL_visszhang_kerdes_2026-12-16.md`).
5. **A 106 új biztos BDB-jelölt második keze** (Anthropic API, a `naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_kerdes_2026-12-16.md` mintájára; költségbecslés előtte).
6. **A #1278** (az előző átadó és a D36) beolvasztása. A D37 ezen az ágon ugyanoda kerül, ezért merge-ütközés várható: kézzel feloldandó, a D36 elé. <!-- atado-tortenet -->

**Akadály, hiány:**
- **A Codex javítási dossziéja** (`naplok/KULSO_CODEX_allitas_dosszie_kerdes_2026-12-18.md`) **nem készült el.** A HAMART-001 és az ISTENTISZT-001 prózájának javításához kell; újra kiadandó Codexnek (`gpt-6.1-sol`).
- **A héber szórend kérdésfájlja eltűnt** a `naplok/` alól (`KULSO_DEEPSEEK_heber_sorrend_kerdes_2026-12-16.md`). A doku-gazda helyreállítja: a szövegét az orkesztrátortól kéri. **Az előd elmegy, ezért ezt az utód nem tudja kiadni:** a doku-gazda „elveszett, a kimenetek alapján rekonstruált” jelöléssel írja meg az összesítő és a kimenetek alapján.

## 4. Kipróbált, de elvetett: újrapróbálás kockázat

- **Fizetős API-futás modellre bízott költségkorláttal:** egy Opus-ügynök a 383 KB-os állításfájlon 13 tételre kb. 9 USD-t fogyasztott (a szerkesztő: „kár volt ezt elpocsékolni, te is jelezhetted volna”). Helyette: előtte becslés ×1,7, tételenként egy kóddal előkészített kérés, kemény korlát a Console-on (`sablonok/KULSO_FELADAT_SABLON.md` 10. pont).
- **Astra a Codexben:** nem fér az 5 órás keretbe. Fő menet `gpt-6.1-sol` (a luna lassú), második kéz `gpt-5.6-luna`.
- **DeepSeek magyar szövegítéletre:** a vak próbán és a harmadik ítéleten elnéző volt, a valódi hibák mellett elsiklott.
- **„Másik modell” megnevezés nélkül:** a Codex ilyenkor astrát választ; a modellt mindig névvel kell megadni.
- **Külső modell repón kívüli munkára „csak kérve”:** mégis a fő munkafába és a `naplok/` alá írt (köztes fájlok, eltűnt kérdésfájl). Bevitel előtt mindig `git status` a fő munkafán, és ellenőrzés.
- **DeepSeek csapatmód a gráf záró feladata nélkül:** a kimenet nem készült el. A sablon 11. pontja szerint az utolsó feladat a kimenetek megírása. A csapatmód hatékonysága nincs mérve.

## 5. Az utód első lépései

1. **Modell-ellenőrzés:** a kért modell `claude-opus-5-5`, effort high. Eltérésnél megállsz (`CLAUDE.md`).
2. **Élő állapot:** `git fetch origin`; `git log origin/main -3`; `gh pr list --state open`; `list_sessions` (`linked: true`: az előd indított, így a négy gazda a családodban van); `get_usage`.
3. **A gazdák címe:** az előd az utód indítása után a négy gazdának megüzente, hogy a jelentés és a kérdés az utód azonosítójára megy. Ellenőrizd (`list_events` vagy egy rövid üzenet), hogy megkapták-e.
4. **PR-onként:** CI-állapot, a független ellenőr jelentése; ha minden zöld, merge a sorrendben: doku → Károli 1 → adat 1 → kapuk 1 → Károli 2 → adat 2 → kapuk 2 → Károli 3. A közös táblák miatt mindegyik előtt rebase. A merge után `python eszkozok/merge_kesz.py` (alágensben, DT1071).
5. **A #1278 és ez az átadó-PR:** merge (dokumentum), az ütközést a D36/D37 sorrendjével oldva.
6. **A szerkesztőnek:** a kiadási út indításának kérdése (3. pont, 1.), egy mondatban.

## 6. Munkamód (önálló összefoglaló)

- A szerkesztőt tegezzük, magyarul minden. Előbb válaszolj; munkát csak a szerkesztő szavára kezdesz. Push csak saját `claude/…` ágra; merge csak a szerkesztő vagy az integrátor.
- Commit UTF-8 fájlból (`git -c i18n.commitEncoding=UTF-8 commit -F`). Héber, görög vagy magyar szöveget tartalmazó kód fájlból fut, nem inline. Egyszerre egy lapgen-futás a gép során.
- **Külső modell:** a `sablonok/KULSO_FELADAT_SABLON.md` szerint. Lépésenként alcím, megállási feltétel, a meglévő szkriptek átadása, modell névvel, „Csak ezt a feladatfájlt hajtsd végre”, fizetős futás előtt becslés. A kimenet adat, nem döntés: bevitel csak független ellenőrzés után.
- A Bash-kapu a „codex” szót tartalmazó parancsot tiltja; Codex-nevű fájlt Write/Edit eszközzel vagy szkriptből kezelj.

## 7. A K56-mérés

Az utód a betájolás végén jelenti: az első érdemi lépésig elhasznált kontextus-token, a SendMessage-kérdések száma az elődhöz vagy az integrátorhoz, és az átadóból hiányzó, utólag pótolt tények (`F241-K56`).
