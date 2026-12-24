# F75: a második hullám 13 menetének indító szövege

*Kelt: 2026-12-23. Írta: a tanulmány-szál 2. kapitánya (`claude-opus-5-6`). Alap: a szerkesztő, 2026-12-23: „Igen, indítsd mindet”; „Mehet” (a kérdés: mind a 13 egyszerre). Az indítás azért nem történt meg, mert az app a másik sessionből indított kapitánynak Remote Control alatt nem enged sessiont nyitni. A szerkesztő maga nyitotta sessionje indíthat.*

## A hívás mezői

- `title`: `Gazda (75 <task>, <hely>) · indult ÉÉÉÉ-HH-NN ÓÓ:PP`, legfeljebb 60 karakter; `model`: `claude-opus-5-6`; `context`: `fresh`; `initiation`: `user_asked`.
- Felhő: `target: "cloud"`. Helyi: `use_worktree: false`, `effort: high`; ha az app nem alkalmazza, `set_session_effort`.
- A `prompt` legfeljebb 1500 karakter; az `alap:`, a `Függés:` és a `Menet:` sor kötelező (`eszkozok/inditas_fugges_or.py`).

## A `prompt` váza (tanulmánymenet)

```
alap: a szerkesztő, 2026-12-23: „Igen, indítsd mindet”; „Mehet”
Szerep: gazda, kért modell Opus 5.6 — első lépés a CLAUDE.md modell-ellenőrzése; más modellnél megállsz.
75 <sor> — Függés: main-en kell: <előfeltétel> kész; lapot generál: nem; ütközik: nem.
Feladat: <task>, a <n>. menet: `<tanulmány>` javítása. Brief: `naplok/F75_MENET_BRIEF.md` (A és B); a task sora: `naplok/F75_TERV_2026-12-23.md` 9.2; kötelező és felülíró: `naplok/F75_IRANYITAS.md`. <kiegészítés>
Döntésbetű: <betű> (foglaltnál a kétszerezett betű).
Menet: a prózát te írod, egy kézben; ellenőrt nem indítasz, az ellenőrzési rend a tervé (`naplok/F75_TERV_2026-12-23.md` 5.; F241 D46 4.). Merge nem a tiéd.
Kész: minden lelet elszámolva a menetnaplóban, `futtat.py` 0 HIBA, teljes kapu zöld, PR nyitva, záró üzenet legfeljebb 8 sorban.
Megállás, kérdéssel a záró üzenetben: hatókörbővítés, tartalmi döntés, vagy ha a kihagyás egy érvet vagy Sod-állítást megdönt.
```

A helyi menet promptjába még: `Munkafa: git worktree add -b claude/<ág> "D:\Claude\Bible-Study\<ág>" origin/main; a fő munkafában nem szerkesztesz.`, `Címzett: az indító kapitány-session`, és „teljes kapu egyszer, a VPS gépsorában `--hatul`”.

## A `background` szövege

A 23 régi tanulmány javítása fut a szerkesztő terve szerint; tanulmányonként egy session, ág és PR; közös írott fájl nincs. Az első hullám ellenőri leletei, ezeket a teljes fájlban előre nézd meg: a kivett rész után üresre vagy rossz helyre mutató „lásd …”; feltételes vagy projekt-olvasat párja jelzés nélkül a Peshatban vagy a 4. szakasz kereszthivatkozásának jelölésében; igehely- és szó-előfordulás összekeverése (a `lekerdez.py` `n` mezője igehely). A kapitány a záró üzenetedet olvassa.

## A menetek

| Task | Gép | Sor, előfeltétel | Menet | Fájl | Betű | Kiegészítés |
|---|---|---|---|---|---|---|
| TM1.3 | felhő | TM1, TL1 | 16. | `genezis/1Moz_6v1-8_bovitett.md` | F75 v | a H7307 377-es száma helyett a mai lekérdezés értéke, proveniencia-sorral |
| TM2.1 | felhő | TM2, TG1 | 3. | `genezis/1Moz_4v1-24_bovitett.md` | F75 i | az irányítófájl TM2.1 sora |
| TM2.2 | felhő | TM2, TG1 | 8. | `genezis/1Moz_10v1-11v32_bovitett.md` | F75 n | az irányítófájl TM2.2 sora |
| TM2.3 | felhő | TM2, TG1 | 9. | `genezis/1Moz_13v1-18_bovitett.md` | F75 o | az irányítófájl TM2.3 sora |
| TM2.4 | felhő | TM2, TG1 | 15. | `genezis/1Moz_4v25-5v32_bovitett.md` | F75 u | az irányítófájl TM2.4 sora |
| TM2.5 | felhő | TM2, TG1 | 10. | `genezis/1Moz_16_bovitett.md` | F75 p | az öt nullázatlan Strong-szám is |
| TM2.6 | felhő | TM2, TG1 | 11. | `genezis/1Moz_2v4-7_bovitett.md` | F75 q | – |
| TM2.7 | felhő | TM2, TG1 | 12. | `genezis/1Moz_2v8-25_bovitett.md` | F75 r | – |
| TM5.1 | felhő | TM5, TG1 | – | a három fájl az irányítófájl TM5.1 sorában | F75 za | csak törlés, egy PR; új mondatnál megállás |
| TM5.2 | felhő | TM5, TG1 | – | a négy fájl az irányítófájl TM5.2 sorában | F75 zb | csak törlés, egy PR; új mondatnál megállás |
| TG2.1 | felhő | TG2, TL1 | – | a sablonok; írható út: a terv 9.2 TG2.1 sora | F74 d | `F74_TANULMANY_JAVITAS_GEPI_BRIEF.md` 2. rész és az irányítófájl TG2.1 bekezdése; a 2. sablon számozott címsorai és jelei nem sérülhetnek, mert az E20 onnan olvassa a kötelező szakaszokat |
| TM3.2 | helyi | TM3, TG1 és TS1 | 6. | `genezis/1Moz_15_bovitett.md` | F75 l | T0 2. eset, „Mindenképp” és A |
| TM3.3 | helyi | TM3, TG1 és TS1 | 7. | `genezis/1Moz_1v2-2v3_bovitett.md` | F75 m | T0 4. eset, „Mindenképp” és A, és a 3. eset három *bará*-mondata; a *bará* számai a kész `genezis/1Moz_1v1_bovitett.md`-vel egyeznek (47 igehely, 55 szó, a 2Sám 12:17 kivétele), a T0 „n=55” sora pontatlan |
