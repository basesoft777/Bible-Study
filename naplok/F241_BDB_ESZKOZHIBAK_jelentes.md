# F241 BDB-eszközhibák

**5 hibából 5 javítva és igazolva: 29 + 8 + 4 + 19 teszt és két szkriptteszt zöld, az éles BDB-táblák SHA-256 értéke változatlan.**

Modell: Claude Sonnet 5.6 (`claude-sonnet-5-6`). Ág: `claude/f241-bdb-eszkozhibak`, alap `34b9323f2`, munkafa `D:/Claude/Bible-Study/f241-bdb-eszkozhibak`.

## Reprodukció

A reprodukciót a koordinátor futtatta a szerkesztő neki adott engedélyével (az alügynökét az automatikus mód kétszer letiltotta). A koordinátor közlése szerint az éles táblák SHA-256-a változatlan.

| hiba | eredmény |
|---|---|
| 1 | öt teszt bukik: `teszt_alias` (H0007), `teszt_aramai_nem_kerul_aliasba` (H0399), `teszt_f57g_…` és `teszt_szoveg_az_elejen_szabaly` (H3606), `teszt_tabla_potolt_sorok` (8090 + 3) |
| 2 | igazolva: H0747 8092→8098, H4123 8093→8099, H4725 8094→8100, a sorhalmaz azonos |
| 3 | igazolva: „a nem-F72 alias-sorok nem azonosak az origin/main tartalmával” |
| 4 | igazolva: `teszt_bdb_aram_potlas.py` 67. sor |
| 5 | igazolva a `tsk`-ra (`Xyz 3:3`, `Gen.1.1`: n=0, kód 0); a `gerinc` és a `scan --szakasz` ágát a kódból állapítottam meg (nincs könyv-ellenőrzés a `parse_range` után, a szűrés ismeretlen könyvre üres halmazt ad) |

## Javítások

1. `teszt_bdb_strong_potlas.py`: az `--m2` tesztek csak ideiglenes másolaton futnak, az éles tábla SHA-256-át összevetik. Új várt értékek, forrás: a mai adat és a `konkordancia/BDB_teljes_unabridged_README.md` „Arámi beemelés (F72)” szakasza (N51):
   - `teszt_alias`: a saját 296 sor a régi feltételekkel; a 164 F72-sor külön (arámi, küszöb 0,8).
   - `teszt_aramai_nem_kerul_aliasba`: H0399 → H0398 F72-sor (BDB9297), a saját sorok között nincs.
   - `teszt_szoveg_az_elejen_szabaly`, `teszt_f57g_latin_szoveg_heber_szorend`: H3606 → H3605 F72-sor, a saját sorok között nincs, az elvetett sora változatlan.
   - `teszt_tabla_potolt_sorok`: 8090 + 3 + 6 = 8099, a végén H1753, H3367, H3848, H6433, H7560, H8065.
   - Új teszt: a hiányzó pótolt sor a tábla végére kerül.
2. `bdb_strong_potlas.py` `m2()`: a meglévő sor a helyén marad, csak a hiányzó kerül a végére; a docstring igazítva.
3. `bdb_aram_beemeles.py` `m2()`: a saját sorok nélküli tábla mindkét oldalon (helyi és `origin/main`); az alias-ellenőrzés a fő tábla írása elé került, így megálláskor semmi nem íródik. Próbasértés és jó eset: `teszt_bdb_aram_beemeles.py` `teszt_m2_masolaton`.
4. `teszt_bdb_aram_potlas.py`: a BDB9285 pontosan a H2298 → H0259 alias-sorban áll, az elvetett és a pótlás-táblában nem.
5. `lekerdez.py`: új `konyv_ellenorzes` a parancssori rétegben (`tsk`, `gerinc`, `scan`): ismeretlen könyv vagy nem elemezhető igehely hiba, proveniencia-sor és naplóbejegyzés nélkül. Új teszt: `teszt_lekerdez_konyv.py`.

Hívók: a `parse_igehely` / `parse_range` / `scope_*` függvények nem változtak, az importáló eszközöket a javítás nem érinti; a `nem_vizsgalt.py` a `cmd_scan` függvényt `szakasz=None` értékkel hívja; az `f110_lekerdez_bemenet.py` `--szakasz` nélkül futtat. Az `adat/auditok.tsv`, `elofordulasok.tsv`, `jeloltek.tsv` rögzített `scope=range:` könyvei a normalizáló táblában vannak (vagy `Sir`).

## Ellenőrzés

- `python -m py_compile` a 7 érintett fájlra: rendben.
- `teszt_lekerdez_konyv` 4, `teszt_lekerdez_sir` 19, `teszt_lekerdez_naplo` 8, `teszt_szo_eredet` 20, `teszt_strong_util` 24: OK.
- `eszkozok/ellenoriz.py`: RENDBEN 35, SÉRTÉS 0.
- `git diff --stat 34b9323f2 -- konkordancia adat`: üres.
- Nem futott: a BDB-tesztek.

## Futtatandó (egymástól független; munkakönyvtár a munkafa)

Előtte és utána: `sha256sum konkordancia/BDB_teljes_unabridged.tsv konkordancia/BDB_strong_alias.tsv konkordancia/BDB_strong_alias_elvetett.tsv`

- A (1. és 2. hiba; `--m2` csak ideiglenes másolaton): `python eszkozok/teszt_bdb_strong_potlas.py`
- B (4. hiba; csak olvas): `python eszkozok/teszt_bdb_aram_potlas.py`
- C (3. hiba; `--m2` csak ideiglenes másolaton, `git show origin/main`): `python eszkozok/teszt_bdb_aram_beemeles.py`
- D (visszaesés-ellenőrzés az alias-megtartásra): `python eszkozok/teszt_bdb_strong_alias.py`

Az `--m2` közvetlen parancssori hívása az éles táblát írná, ne fusson.

## Nyitott

- A BDB-tesztek eredménye; zöld után commit tételenként.

## Záró futtatás (2026-12-24, a kapitány)

A BDB-teszteket a szerkesztő neki adott közvetlen engedélyével („Igen, engedélyezem.”) a kapitány futtatta, a kód átnézése után: `teszt_bdb_strong_potlas.py` 29, `teszt_bdb_strong_alias.py` 8, `teszt_lekerdez_konyv.py` 4, `teszt_lekerdez_sir.py` 19 zöld; `teszt_bdb_aram_potlas.py` és `teszt_bdb_aram_beemeles.py` rendben. A fenti, futtatás előtti „nem futott” megjegyzéseket ez váltja. Lapgen-teszt és teljes kapu nem futott.

## Gyűjtőág-előkészítés (2026-12-24)

Az ágon áll a `claude/beautiful-sagan-uz1xr6` (`34b9323f2`; N-F72a, N-F142a) és a gyűjtőág. Az N328 két útvonala (ISTENTISZT-001 és TEREMT-002 tanítói keresés) átírva, a tétel lezárva. A `teszt_bdb_strong_potlas.py` az `--m2`-t csak ideiglenes másolaton futtatja (a kódból ellenőrizve).

## Ellenőri eltérés javítása (#1518, 2026-12-24)

A `tsk` a hibás alakú igehelyre (`1Móz 3,16`, `1Móz 3`, `1Móz 3:16-18`, `Sir 2,8`) hibát ad, proveniencia-sor nélkül; teszt: `teszt_lekerdez_konyv.py` `test_tsk_hibas_alak` (a javítás előtti kódon 4 bukás). Modell: Claude Sonnet 5.6. Feljegyzés (visszamenőleg nem javítva): a `3cac6316a` és a `b98a22f51` commit trailere Opus 5.6, miközben a jelentés fejléce Sonnet 5.6-ot ír.
