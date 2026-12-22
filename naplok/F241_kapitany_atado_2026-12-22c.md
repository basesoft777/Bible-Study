# F241 — kapitányi átadó (2026-12-22, 15:25)

*Szerep: orkesztrátor, a terv kapitánya (D41); kért modell `claude-opus-5-6`, effort medium (D42). Írta a local_e0ec1327 kapitány, 300 ezer tokennél. Az előd átadója: `naplok/F241_kapitany_atado_2026-12-22b.md`. A döntések: `naplok/F241_IRANYITAS.md` D56.* <!-- atado-tortenet -->

## A lényeg
- **Indítási felhatalmazás** (a szerkesztő, 2026-12-22): „Ha a feltételek készek , induljon a feladat.” Külön sorrend-kérdés nem kell. Kivétel: Workflow taskonként (KI22.3, KI24.1, KU17.1), C5, motívumhatár, új ID, törlés, külső közlés, pénz. A D56 alá beírandó.
- **„szólj, ha elindult az első feladat”** (a szerkesztő, 2026-12-22): az első indításkor jelezni kell.
- **„nincs mért próba.”** (a szerkesztő, 2026-12-22): a KU14.2 kikerült, a KI22.3 rendes Workflow-s feladat, a mérés a zárásához tartozik.

## Az út az első indításig
1. **#1388** (lapmérés a main fején): bent, merge 5d8f8315.
2. **#1386** (KU14.1, az ütemezőé; a #1384 helyett): a #1388 után beolvasztja a maint; a beolvadást ő jelzi.
3. **A 37 tasksor PR-ja:** munkafa `D:\Claude\Bible-Study\f241-egyadat-tasksorok`; a beíró szkript a jegyzetmappában: `local_8bf486e4…/tasksorok_be.py <munkafa>`. A próbán az E45 0 találatot adott. A PR-ba kerül még: a D56 kiegészítése, ez az átadó, és a KU-sorok egyeztetése a KU6 gyűjtőlistájának 43 lezárt tételével.
4. Előfeltétel nélkül indul: KI22.1, KI22.2, KI22.12, KI22.13, KI22.14, KI23.1. A KI22.9 a KU12.7 `kesz` jelölésére vár (az ütemezőé); a KI22.8 a KI16.5-ére.

## Élő szálak
| Szál | Session | Állás |
|---|---|---|
| mérő, `claude/f241-ki16-7-mero` | local_d9f6c774 (a c0e4a7fe utódja) | az Opus-kör 4–8. tétele, main-merge, újramérés, PR; brief: jegyzetmappa, `MERO_utod2_brief.md` |
| KU6-takarítás, `claude/feladat-allapotok` | local_d9cebc30 | teljes kapu a VPS-en (`~/wt-ku6-takaritas`); négy laplelete besorolva: jegyzetmappa, `KU6_laplelet_besorolas.md` |
| kapu, #1378 | local_897d48e6, megállt | a mérőre vár; a teljes kapuja a VPS-re megy |

## Takarítás
- Száraz lista: `D:/Claude/takaritas_2026-12-22_szaraz.md` (21 worktree a D-n, 3 session); a szerkesztő igent mondott (2026-12-22), a végrehajtás listája: `D:/Claude/takaritas_2026-12-22_vegre.md`.
- A C-n 12 GB szabad; az adatbázis régi mentése: `D:/Claude/mentes-adatbazis/`.
