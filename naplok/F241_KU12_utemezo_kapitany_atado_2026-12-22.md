# Az ütemező-kapitány átadója (F241 KU12–KU14, 2026-12-22)

Írta az ütemező-kapitány (local_047eee65, claude-opus-5-5, medium), a 300 ezres kontextusküszöb után, a csomag lezárásakor. Terv: `naplok/F241_KU12_TERV_2026-12-21.md`; döntések: `naplok/F241_IRANYITAS.md` D54; zárójelentés: `naplok/F241_KU12_jelentes.md`; a G3 átadója: `naplok/f241_ku12_g3_atado_2026-12-22.md`; a KU14.1-é: `naplok/KU14_meres/KU14_1_atado.md`. <!-- atado-tortenet -->

## Állapot
- A KU12 (KU12.1–KU12.8) és a KU14 (KU14.1) kész, a tervtáblában és a task-táblában `kesz`. A KU14.2 nem került a táblába (a szerkesztő: „nincs mért próba.”).
- Gazdák: G1 (KU12.1–12.3), G2 (KU12.4, 12.7, 12.5), G3 (KU12.6, B-kör, KU12.8, az `alap:`/modell-javítás), G4 (KU14.1). Mind lezárta a körét.

## Ami a táblában nem áll
- **Az első Workflow-s feladat a KI22.3** (a kiadási kapitány egységes tervéből). A `vegrehajtas` mezője `javaslat:workflow-olvaso …` alakban érkezik; a szerkesztő taskonkénti jóváhagyását az kéri, aki a sort a táblába viszi, és a jóváhagyott alak (`workflow-olvaso … „<a szerkesztő mondata>” (dátum)`) előbb doku-PR-ral a main-re kerül, mert a hook az `origin/main` táblából olvas.
- **Élőben ki nem próbált:** az agent_type-kapu (a `fuggetlen-ellenor` írásjoga), a készenléti utód jelzése a `szabad --taskok --keszenlet` kimenetében, és maga a Workflow-szkript (`eszkozok/workflow/task_szetosztas.js`).
- **Ismert korlát:** a `keret_meres.py --osszevet` futó sessionök sorain szükségképp eltér.
