# KU14.1 — átadó (G4, 2026-12-22; a 300 ezres kontextusküszöbnél, a lépés végén)

**Állapot.** A KU14.1 PR-ja a #1384 (`[ELLENŐRZŐ]` cím), ág `claude/f241-ku14-1-workflow-jovahagyas`, a main e9ba16ac-re (a #1383, KU12.8 után) rebase-elve. A független kör (Opus, egy kör, D46 4.) lement: ELTÉRÉS: 6 tétel, mind javítva (kivonat: side-session-notes/local_047eee65…/KU14_1_ellenor.md). A merge az ütemező-kapitányé, zöld CI után.

**Az első Workflow-s task (a KI22.3, a szerkesztő taskonkénti jóváhagyásával; mért próba nincs: a szerkesztő, 2026-12-22: „nincs mért próba.”) gazdájának tudnia kell:**
- A hook (`eszkozok/workflow_jovahagyas_or.py`) a jóváhagyást az **`origin/main`** `adat/terv_taskok.tsv`-jéből olvassa: a KI22.3 `vegrehajtas` sorának jóváhagyott alakja (`workflow… „<a szerkesztő mondata>” (dátum)`) előbb doku-PR-ral beolvad, csak utána indulhat a Workflow.
- Indítás: `Workflow({scriptPath: <a repó abszolút útja>/eszkozok/workflow/task_szetosztas.js, args: {...}})`; másolat, inline szkript, mentett név nem megy át.
- `args`: `szal`, `task`, `mod` (a sorbelivel azonos), `korlat` {lepes, alagens, perc, keret} (legfeljebb a sorbeli), `brief` (a `terv_futtat.py brief <szál> <task> --json` kimenete), `reszek` [{id, feladat, irhato, modell?}] (átfedő írás nélkül; olvasó módban üres `irhato`), `mappa` (abszolút, a scratchpad, a side-session-notes vagy a rendszer ideiglenes mappája alatt, `/`-re végződik), `alap` (git-alap), opcionálisan `szamlalo`.
- A `perc` a gazdáé: háttér-időzítő, lejártakor `TaskStop`. Utána mérés: `python eszkozok/keret_meres.py --taskok --ki naplok/KU14_meres/task_kontextus.tsv` (a `--ki` nélkül a KU12 mérési naplót írná felül, az E45T alapját).

**Nyitott, nem a KU14.1-é:** a `tartalom` sorrendőrző szabálya (a kiadási kapitány taskja).
