Modell: `claude-opus-5-6` (gazda, felhő; a kért modell Opus 5.6, egyezik)

# F75 TM2.4, 15. menet: `genezis/1Moz_4v25-5v32_bovitett.md` — menetnapló (2026-12-23)

*Ág: `claude/f75-tm2-4`. Brief: `naplok/F75_MENET_BRIEF.md`; terv: `naplok/F75_TERV_2026-12-23.md` 9.2; felülíró: `naplok/F75_IRANYITAS.md`. A tanulmánynak nincs kereszthivatkozás-naplója a `genezis/naplok/` alatt.*

## A leletek

| # | Lelet | Forrás | Állapot |
|---|---|---|---|
| 1 | 3. szakasz, „Énokh 365 éves életkora és a napév”: „néhány értelmező”, név nélkül | audit, 5. pont (RÉSZBEN) | javítva: Gill, a *Cambridge Bible* és VanderKam, forrással |
| 2 | ugyanott: a „főként népszerű, nem akadémiai irodalomban” megszorítás nem áll meg | irányítás, TM2.4 sora; forráslap 6a | javítva: kikerült |
| 3 | ugyanott: Westermann és Hamilton elutasítása nem igazolt | irányítás, TM2.4 sora; forráslap 6b | javítva: az elutasító oldal kikerült |
| 4 | „Formai önellenőrzés”: a képviselők sora Westermannt a 3. lelet alapján sorolja fel | saját keresés a teljes fájlban | javítva: Westermann törölve; Gill és VanderKam bekerült |
| 5 | 6. szakasz: az „Alkalmazás és tanítványság” rész, benne a nevesített tanítók | irányítás, 1–2. pont | javítva: az egész rész törölve |

**Mérleg: 5 lelet, 5 javítva, 0 meghagyva.** Döntés: DT-F75u (`dontesek/uj/f75-tm2-4.md`).

## Mi változott, és miért

- **1–3. Énokh 365 éve.** A nevek és az állítások a `naplok/TANULMANY_JAVITAS_FORRASLAP.md` 6a pontjából valók (`scope=1Moz 5:23 | forras=intertextual.bible, biblehub 5-23, OpenAlex es Crossref kereses | ts=2026-12-23`); a forrásoldalakat ez a menet nem nyitotta meg újra. VanderKamot a szöveg másodlagos forrásból idézettként nevezi meg.
- **Az elutasító oldal.** Két webes keresés (2026-12-23) sem Westermann, sem Hamilton álláspontját nem adta meg a 365-ről, más elutasító magyarázót sem; ezért az oldal az irányítás szerint kimaradt.
- **Nem dől meg semmi.** A napév-pontra a tanulmány más helye nem épül: a 365 az 1/b táblában puszta életkor, a Sod az „Istennel járt” kivételre támaszkodik.
- „A szöveg a számot nem magyarázza” és „a tanulmány a számra nem épít következtetést”: `manual`.

## Törölt helyek (irányítás, 6. pont)

- 6. szakasz, „Alkalmazás és tanítványság”: a három számozott válasz.
- 6. szakasz, „Nevesített tanító szemszöge”: a két Derek Prince-bekezdés (1Móz 5:24; 5:29) a forrássoraikkal, és a „Forráskritikai megjegyzés a kutatás korlátairól” (Kenneth Hagin, Charles Capps, Smith Wigglesworth).
- 3. szakasz: a „főként népszerű …” megszorítás és a Westermann–Hamilton-mondat.

## Észrevett, nem javított

- A záró jegyzet motívumlistája: „a *laqach* (967 előfordulás)”; a mai szám 966 szó, 909 igehely. A javítókör besorolása ezt a helyet nem nevezi meg, ezért maradt; a PR kommentje jelzi.
- 2. szakasz: az 5:3 tükörfordítása után álló „fordítva …, mint 1:26-ban” és a 6. szakasz „fordított sorrendben” kitétele helyes; a *celem*+*demut* pár két verse is áll. `scope=TAHOT-teljes+TAGNT-teljes | forras=TAGNT_kivonat.tsv+TAHOT_kivonat.tsv | strong=H6754+H1823 | n=2 | ts=2026-12-23T17:09Z`
- 3. szakasz, Metusélah: Henry Morris a *The Genesis Record* szerzőjeként megnevezett magyarázó; hogy hivatkozható hang-e a DT1244 (3) szerint, nem auditlelet.

## Javítókör (a 3. kapitány besorolása a #1490 kommentjében, 2026-12-23)

| # | Tétel | Állapot |
|---|---|---|
| 1 | „meghala”: tízszer helyett nyolcszor | javítva a Peshatban, a Remezben és a Sodban; a Peshat kimondja, hogy Énokhnál és Nóénál hiányzik |
| 2 | elavult számok | javítva: *laqach* 966 (4. és 7. szakasz), *hithalek* 1549 (7. szakasz) |
| 3 | angol „state-of-being” (5. szakasz) | javítva: „állapotszerű” |
| 4 | a döntésfájl hiányzó „érintett fájlok” oszlopa | pótolva |

Lekérdezések:

- `scope=range:1Móz 5 | forras=TAHOT_kivonat.tsv | strong=H4191 | n=8 | ts=2026-12-23T17:33Z` (5:5, 8, 11, 14, 17, 20, 27, 31)
- `scope=range:1Móz 9:29 | forras=TAHOT_kivonat.tsv | strong=H4191 | n=1 | ts=2026-12-23T17:33Z` (Nóé halála)
- `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H3947 | n=909 | ts=2026-12-23T17:33Z` (966 szó-előfordulás)
- `scope=TAHOT-teljes | forras=TAHOT_kivonat.tsv | strong=H1980 | n=1349 | ts=2026-12-23T17:33Z` (1549 szó-előfordulás)
- Az 1–4. tétel megfogalmazása: `manual`.
