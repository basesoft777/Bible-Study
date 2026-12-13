Mérce: a kiadási módú generálás BUKÁS-a okonként · Állapot: mérve, csoportosítás szakaszonként; okonkénti terv részleges (keretkorlát) · Következő: az orkesztrátor dönt a GK-27-ről és a javítókörről · Akadály: a GK-27 átnézés-sor (szerkesztői nézés)

# F241 — a kiadási mód felmérése (2026-12-13)

**Mért lelet: kiadási módban 3/3 lap BUKIK, de nem a „2 + 101” miatt: az első BUKÁS mindhárom lapon a Kolofon GK-27 (szerzői átnézés-sor hiánya, ill. az ISTENTISZT-en változás a jóváhagyás óta). Mögötte 2 motívumazonosító-találat (HAMART-001) buktatna; az ismétlés 23 + 101 + 29 = 153 találata kiadási módban sem BUKÁS, csak figyelmeztetés.**

Proveniencia: scope=TEREMT-001, HAMART-001, ISTENTISZT-001, `fo.lap_keszit` munka és kiadás módban | forras=VPS, eldobható munkafa `/home/biblialex/wt-kiadas-felmeres` a main `c5c4090e8` fején, gépsoron át (`--kizarolagos`, 4184 mp várakozás a K37 kapu mögött), commit nélkül; szkript: a jegyzetmappa `kiadas_meres.py` | ts=2026-12-13T22:13 (VPS-idő). Nyers eredmény (JSON, minden találat helyekkel): a csoport jegyzetmappájában, `F241_kiadasi_mod_meres_2026-12-13.json`.

## 1. A kiadási mód tényleges BUKÁS-ai (sorrendben, ahogy a kód dobja)

| # | Ok | Kapu / kód | Érintett | BUKÁS? |
|---|---|---|---|---|
| A | Nincs érvényes szerzői átnézés-sor, amelynek `lap_commit`-ja őse a mai változatnak | Kolofon, kiadás mód, GK-27 (`szamitas/kolofon.py`, `jovahagyas_be.frissesseg`; `adat/lap_atnezesek.tsv`, SEMA 2.48) | TEREMT-001, HAMART-001 | igen, első |
| A′ | A jóváhagyott változat (ee33a8608b71) óta a kézi próza vagy a motívum adata változott: új nézés kell (DT933 (1)) | ugyanaz | ISTENTISZT-001 | igen, első |
| B | Más motívum azonosítója az olvasói neve helyett: `TEREMT-002`, sor 2692–2693, „6. Kereszthivatkozások” | `fo.motivum_id_dontes` (`motivum_id.talalatok`) | HAMART-001, 2 hely | igen (az A után) |
| — | Nyersjel a szótári szövegben | `fo.nyersjel_dontes` (D43) | 0 | — |

**Helyesbítés a K57 száraz futás jegyzetéhez:** a „101 ismétlődő szósor” a kódban (`fo.py` 54., 166–167. sor; `ismetles.ismetlesek`) mindkét módban csak figyelmeztetés, a kiadást nem állítja meg. A K57 a GK-27-et nem láthatta, mert munka módban futott.

## 2. Az ismétlés-figyelmeztetések (nem buktatnak) szakaszonként

| Szakasz | TEREMT | HAMART | ISTENTISZT |
|---|---|---|---|
| 3. Kizárt és vizsgált helyek (a kizárás-indoklás sablonmondatai: „a versben nem a motívum…”, „más szó áll a versben…”, „…nem a motívum lexémája”) | 3 (+2 közös a 6.-kal) | 63 | 7 (+1) |
| 4. Szótári háttér | 4 | 12 | 7 |
| 6. Kereszthivatkozások (pl. „a Treasury of Scripture Knowledge …”) | 2 | 12 | 1 |
| Kolofon (licencmondatok, „CC BY 4.0 …”) | 12 | 9 | 10 |
| 2. Előfordulások | 1 | 4 | 1 |
| 10. Értelmezés / 7. Kapcsolatok | 2 / 0 | 0 / 1 | 0 |
| **Összesen** | **23** | **101** | **29** |

## 3. Okonkénti terv (előzetes; a becslés session-órában, ×1,7-tel)

| Ok | Javítási szint | Számláló | Becslés | Szerkesztői döntés? |
|---|---|---|---|---|
| A/A′ GK-27 átnézés-sor | nem kód: a C5 szerkesztői nézése után az `adat/lap_atnezesek.tsv` új sora (lapnként); kódjavítás nem kell | meglévő: a kiadási módú generálás maga (`--mod kiadas`) | ~0,3 (a sorok), a nézés a szerkesztőé | **igen** — a C5 (lapkiadás) része; amíg nincs, kiadás nincs |
| B TEREMT-002 nyers azonosító (HAMART 6. szakasz) | generátor: a kereszthivatkozás-ág a B02 `ui_cimke`-t írja az azonosító helyett (ha a TEREMT-002-nek nincs olvasói neve: tábla, B02) | meglévő: `motivum_id.talalatok` / olvasói kapu `MOTIVUM_ID`; új `hibaokok.tsv`-sor kell | ~1,0 | nem, ha a név a B02-ben megvan; ha nincs, új olvasói név → igen |
| C ismétlés, kizárás-sablon (HAMART 63) | generátor: a 3. szakasz azonos indoklás-sablonját csoportosan, egyszer kiírni (a `munkaszo.tabla_jegyzetek` mintájára) | meglévő: `ismetles.ismetlesek` darabszáma; ok-sor kell | ~2,5 | igen: új lapmondat (D7: mintaként a szerkesztő elé) |
| D ismétlés, Kolofon licencmondatok (31) | generátor vagy `ISMETLES` kivétel a licenc-megjelölésre | ugyanaz | ~1,0 | nem (technikai), ha csak kivétel |
| E ismétlés, Szótári háttér + Kereszthivatk. (38) | vizsgálandó: forrásszöveg-ismétlés (BDB/Thayer, TSK) — nem okonként szétválogatva | ugyanaz | ~1,5 a szétválogatással | nyitott |

**Nem vizsgálva (keretkorlát):** az ismétlés-találatok okonkénti szétválogatása az E-csoportban; az, hogy a futó gazdakörök (pontcím `claude/f241-pontcim`, SECE-homonim `claude/f241-sece-homonim`, D23-okok `claude/f241-d23-okok-beemeles`, K37 `claude/f241-k37-hamart-5moz2818`; egyik sincs bent a main-en) megszüntetik-e valamelyiket. A K37 (az 5Móz 28:18 kizárása) a HAMART 3. szakaszának egy sorát érinti, a C-csoport számát legfeljebb eggyel módosíthatja; a többi kör a szótári glosszákat érinti, a B-t és az A-t nem.
