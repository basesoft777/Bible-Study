# F75 — zárójelentés (TANULMANY_JAVITAS)

**Mért lelet:** 34 októberi lelet — 30 javítva, 4 a szerkesztő döntésével meghagyva, 0 nyitva; a közben talált 106 további hibából 101 javítva, 5 indokkal elszámolva.

*Írta: a tanulmány-szál 4. kapitánya (`claude-opus-5-6`), 2026-12-23. Terv: `naplok/F75_TERV_2026-12-23.md`; rend: `naplok/F75_IRANYITAS.md`. Mérés: a #1502 utáni main, `aaef0ad18`.*

## Az audit októberben és ma

| Szabály | 2026-10-07 | 2026-12-23 |
|---|---|---|
| E8, versformátum | 32 | 0 |
| E13, kiejtés a héber vagy görög szó mellett | 206 | 151 |
| E12, naplójellegű szöveg a naplóblokkon kívül | 195 | 187 |
| E20, E9, E2, E15 | 0 | 0 |

Proveniencia: `naplok/TANULMANY_AUDIT.md` és `naplok/TANULMANY_AUDIT_2026-12-23.md`, mindkettő 23 tanulmányon. Az E13 és az E12 maradéka régi, nem érintett sor: a javítás a megérintett sorokra szólt (E13), az E12 figyelmeztetés.

## Mi készült

- **Mind a 23 régi tanulmány** javítva: 16 tartalmi menet (TM1–TM4), hét tanulmány csak törléssel (TM5), a zárómenet (TM6) mind a 23-on. PR-ok: #1473–#1477, #1479, #1483–#1492, #1496, #1497, #1502.
- **A 34 lelet elszámolása:** `naplok/TANULMANY_JAVITAS_elszamolas.tsv`. A benne álló sorszámok a zárómenet előtti állapotra szólnak (`20f6a6b1b`); a zárómenet után 52 idézett szövegrészt gép vetett össze a mai szöveggel, 48 szó szerint egyezik, a maradék 4 csak az idézés alakjában tér el (kézzel megnézve).
- **A zárómenet:** a 106 soros lista (`naplok/TANULMANY_JAVITAS_TM6_lista.tsv`) 18 sora már javítva volt, 83 most javult, 2 a szerkesztő döntésével maradt, 1 elvetve, 1 javaslat, 1 a tervtábla (ezzel a PR-ral kész). Elszámolás: `naplok/TANULMANY_JAVITAS_TM6.md`.
- **A szerkesztő döntései** (2026-12-23): az öt vitás értelmezés (DT1239–DT1243); az „Alkalmazás és tanítványság” és a nevesített tanítók kivétele; képviselő csak szövegmagyarázó, tudós, rabbinikus vagy egyházatyai hang (DT1244).
- **Független ellenőr** minden menetre: `naplok/ELLENOR_F75_*.md`, 22 jelentés.

## Zárás

- Megdőlt érv, változott motívumhatár: 0.
- **Marad, indokkal:** `genezis/1Moz_7v1-24_bovitett.md`, „Whitcomb & Morris”: a régi tudós-hivatkozást a menet nem ellenőrizte újra (`naplok/F75_IRANYITAS.md`, 5. pont).
- **Nyitott tételként megy tovább** (`nyitott/uj/f75-tz1.md`): a három tematikus tanulmány Alkalmazás része, a `tanito-kereso` ügynök, két elavult útvonal lapbemeneti fájlban.
- **A TV1 lépés a 205-ös szálra került** (DT-F75zd); a #205 nyitva marad, a kiadás után folytatódik.
- **Nem ennek a feladatnak a tárgya, de itt kerül a repóba:** `naplok/ELLENOR_N181_N183.md`, a #1499 független ellenőrének jelentése. A három eltérése a #1499-ben javult; a jelentésben csak a helyőrző cserélődött a kiosztott számra (N324).
