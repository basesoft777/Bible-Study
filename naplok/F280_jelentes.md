# F280 — az enyhe kör, 1. rész: a mintaív és a main CI zöldítése: jelentés

**A szerkesztő szava:** „a teljes gyorsitásos verzió kell” / „folytassuk a generátort” — a mért eredmény: a kör mintaíve kód előtt elkészült (39 tétel, 38 jóváhagyandó mondat, F241-K23 (1), a szerkesztőre vár, sablonsor még nem készült); a main `feladatok-frissites` bukásának oka igazolva, és a javítás után a kiadott HAMART-001 lap a számkiosztás előtt és után is bájtra azonos a commitolttal (TUDOMANYOS és KIZARASOK, 2 × 2 összevetés, 0 eltérés; a javítás előtt a feloldott állapotban 8 táblasor kapott jegyzetjelet és 6 új jegyzet jelent meg).

*FELADATOK #280 · brief: `F280_ENYHE_KOR_BRIEF.md` · ág: `claude/f280-enyhe-kor` · gép: VPS · modell: a gazda claude-opus-5-5 (a brief `modell: opus`: egyezik); a kódot claude-sonnet-5-5 (`vegrehajto-sonnet`) írta · a kérdések: `naplok/F280_kerdes.md` (F241-K23) · proveniencia: `scope=friss klón (2f0dca03, ill. 4b22093b), Python 3.11, lexikon/HAMART-001 | forras=generalt_nezetek.lap_ujragen a szamkiosztas.py --ir előtt és után, azonos dátummal; cmp | ts=2026-12-08`*

## Mérce

| mérés | a javítás előtt (2f0dca03) | a javítás után (4b22093b) |
|---|---|---|
| a számkiosztás előtti lap = commitolt (TUD, KIZ) | azonos, azonos | azonos, azonos |
| a számkiosztás utáni lap = commitolt (TUD) | eltér: 6 sor jegyzetjelet kap (3. szakasz: Jób 16:18, Jób 31:38, Ján 19:2, Mt 7:16, 1Krón 7:22, 1Kir 8:31; 6. szakasz: Jób 16:18, 31:38), 6 új jegyzetsor, a 3. szakasz jegyzeteinek átszámozása; az `orzes_sertes` nem írja ki a lapot | **azonos** |
| a számkiosztás utáni lap = commitolt (KIZ) | azonos (a dátumszabályon kívül) | azonos |
| `orzes_sertes` a feloldott állapotra | „a különbség nem csak DT-szám” | `None` (nincs sértés) |

## A menet

1. A mintaív (`naplok/F280_MINTAIV.md`) az F278 ágának gyors próbájából (`~/.pardes/f278/uj`) és a forrásnyomból; okcsoportonként, a G3 döntésével és a javítási sorrenddel.
2. A CI-lánc igazolása friss klónon (a gazda scratchpadje: `ci_repro.py`, `lj_proba.py`): a `szerep_kizart.nyom_lapra` a helyőrzőt kihagyja, ezért helyőrzős állapotban a hat sor jegyzete csak a cellát ismétli, és a `tablajegyzet.ismetlo_jegyzet` (F212 I4) elhagyja; feloldott állapotban a „; szerkesztői döntés” végződés miatt megjelenik.
3. A kérdés (F241-K22 → K23, a K22 az elődé); a (2) válasza: az (a) út (DT1107, az integrátor, local_9045ea14, technikai).
4. A javítás (F280.5, `vegrehajto-sonnet`): az `ismetlo_jegyzet` a minták előtt levágja a „; szerkesztői döntés” (dátumos) végződést; a teszt (`eszkozok/teszt_f280_ismetlo.py`, 7 eset: a hat sor mindkét alakban, a dátumos alak, négy negatív eset, és a `tabla_ala` szintjén a két állapot kimenetének egyezése), bekötés nélkül (F280.6 visszavonva, F280.10–11): a VPS tokenje workflow-fájlt nem pusholhat (`workflow` scope nélkül a push elutasítva), a `push_elott.py` listája pedig csak a workflow-val együtt bővülhet (CI-egyezés kapu); a teszt kézzel fut (7/7 OK), a bekötés (a lista egy sora és a workflow egy lépése, az F279 mintájára) az integrátoré.
5. A bájtra összevetés a javított fejen (fent).

## Technikai döntések (DT920)

- A javítás hatóköre a három ismétlő jegyzetminta (TSK-ajánlás, szókeresés, csoportos kizárás); a más jegyzetek számozásfüggése vakfolt (a független ellenőr 1. tétele).
- A teszt a `tabla_ala` szintjén méri a két állapotot, nem a teljes hívási láncon (`szerep_kizart` → `lexikon_general`); a teljes láncot a bájtra összevetés méri (lapgen-osztályú futás, a gép sorában, nem tesztsor).
- A mintaív a main + F278 állapotú lapokból készült (az F278 ágának gyors próbája), nem a main 41ca0d45 saját futásából; a kettő az F278 merge-e után ugyanaz a kód.

## Talált hibák (CLAUDE.md munkamód 5.)

| hely | lelet | sors |
|---|---|---|
| TEREMT 8. szakasz, `s8.kov.tartalmi` | „A kapcsolatok között tartalmi kapcsolat is van, nem csak szövegközelség.” hamis (a típus csak szomszédos vagy közös igehely, SEMA 2.33) | a mintaív 1.3-a, a szerkesztő elé (K23 (1)) |
| `s4.p14.modszer` „{n}-nak” | az „1-nak”, „5-nak” rossz rag; a három lapon ma nem jelenik meg | a mintaív 1.9-e |
| a KONTEXTUS-KAPU hook | a tervező gazdánál 300/400 ezernél cserét kér, a D5 szerint cserehatár nincs | az integrátornak jelezve (a `PARDES_CSERE_KUSZOB` beállítása) |

## A független ellenőrzés (DT919; claude-fable-5-2): `ELTÉRÉS: 5 tétel`

| # | lelet | besorolás |
|---|---|---|
| 1 | a javítás tüneti: a számozásfüggés gyökere (a `dontes_ref` ` · ` elválasztója egyben az `olvasoi_jegyzet` szegmenshatára, így a feloldott második elem csupasz „szerkesztői döntés” szegmensként marad) megmarad; nem ismétlő jegyzetű sor többelemű, helyőrzős nyommal a main futását újra megbuktathatja; a mai adaton nincs ilyen (mérve: a lapok azonosak) | **az integrátor döntése** (local_9045ea14, 2026-12-08, technikai, DT920; F241-K23 kiegészítés): ez a PR a tüneti javítással megy; a gyökérjavítás az enyhe kör első tétele, külön PR-ban, kapuval (nem ismétlő jegyzetű, több elemű, helyőrzős döntésnyomú sor a két állapotban), lapváltozásnál megállás (C5); addig vakfolt. Mérve: a mai adaton a két állapot lapja bájtra azonos (fent), tehát a tünetet a javítás mellett előhozó sor ma nincs |
| 2 | a mintaív számai nem reprodukálhatók (38, 45, 9) | javítva: 39 számozott tétel, 38 jóváhagyandó mondat, 16 új sor, 5 számsemleges tétel (felsorolva); a 1.2 fejéből a változatlan `s8.tipus.mind` kikerült |
| 3 | a brief `kovetkezo` és `ir` mezője elavult | javítva |
| 4 | a mintaív 6.1 sorszáma (H:2584) | javítva: H:2573–2574 |
| 5 | a jelentés két pontatlansága („6 sorral”, „két negatív eset”) | javítva: 8 táblasor jegyzetjele, 6 új jegyzet; négy negatív eset |

Mellette: a munkafában a `nyilt_mag/` generált fájljai módosultak (a kapuk futása írta), visszaállítva, nem commitolva (a main-en az Action generálja); a F280.6 (a teszt bekötése, két sor) a gazda kezéből (opus), nem a `vegrehajto-sonnet`-ből.

## Munkaidő (D4)

2026-12-08 kb. 10:00–10:45 (kb. 0,75 munkaóra, a kérdés és a gépsor várakozásaival).

# 2. rész: a gyökérjavítás (az enyhe kör első tétele; F241-K23 kiegészítés)

**Mért lelet:** a kiadott HAMART-001 lap (TUDOMANYOS és KIZARASOK) a gyökérjavítással a számkiosztás előtti állapotban (#1112 merge, eaa80efe, helyőrzőkkel) és a számkiosztás után is bájtra azonos a commitolttal: 4 összevetés, 0 eltérés; a lap a mai dátummal sem változik (`lap_ujragen`: `valtozott: False` mindkét állapotban). A kiadott lap tehát nem változik, C5 nem kell.

`scope=friss klón: eaa80efe + az F280.12 (a03a0e4a) cherry-pickje, Python 3.11, lexikon/HAMART-001 | forras=generalt_nezetek.lap_ujragen a szamkiosztas.py --ir előtt és után; cmp | ts=2026-12-08`

## Az ok és a javítás helye (az integrátor (iii) feltétele)

- **A régi generátor** (a kiadott HAMART-lapé): a jegyzet a `tablajegyzet.olvasoi_jegyzet`-ben ` · ` mentén szegmensekre bomlik, és a döntésnyom (`döntés: DT683 · DT1113`) második eleme külön szegmensként a látható jegyzetbe került (a nyomkövetés szerint ezen a ponton „DT1113`” alakban, a „szerkesztői döntés” csere később jön). Helyőrzős állapotban a `nyom_lapra` a helyőrzőt kihagyja, ezért ez a szegmens hiányzott: a lap a döntés számozásától függött. **Itt javul:** a „döntés:” szegmenst követő, csak döntés-azonosítót hordozó szegmensek is kiesnek (`_DONTES_AZON_RX`); a nem a döntésnyomhoz tartozó „szerkesztői döntés K12” forrásszegmens marad. Az F280.5 (DT1107) levágása védőhálóként marad.
- **Az új generátor** (`lapgen/bemenet/vizsgalt.py`): a döntésnyom ott csak belső jegyzetbe megy (`b.belso`), a látható szövegbe nem; a számozásfüggés a sor-összevonás kulcsában volt (`osszevonas_kulcs` a helyőrző nélküli nyomból). **Itt is javul:** a kulcs a nyers `dontes_ref`-ből képződik (a helyőrző és a végleges szám egy-egyértelmű, így az összevonás mindkét állapotban azonos). A mai main-en helyőrző nincs, a kulcs ott változatlan.
- **Melyik a helyes viselkedés:** a döntésnyom belső adat (a jelölt-naplóé), az olvasónak új adatot nem ad; mindkét generátorban az a helyes, hogy a látható szöveg és a tagolás ne függjön tőle. Az új generátor ezt a szövegben már tudta, a régi nem; a javítás a régit igazítja az újhoz, és az újban a kulcsot teszi állapotfüggetlenné.

## Kapu

`eszkozok/teszt_f280_gyoker.py` (F280.12, a `vegrehajto-sonnet`): (a) nem ismétlő jegyzetű, több elemű, helyőrzős döntésnyomú sor a valódi láncon át (lj → `jelolt_labjegyzet_olvasoi` → `tablajegyzet`), helyőrzős és három feloldott alakkal, a látható szöveg és a `tabla_ala` kimenete egyezik; (b) ugyanez az ismétlő mintán; (c) negatív: a döntésnyomhoz nem tartozó „szerkesztői döntés” forrásszegmens marad; (d) a `vizsgalt.osszevonas_kulcs` mindkét állapotban ugyanazt a csoportosítást adja. A javítás nélkül 5-ből 3 hiba és 1 kivétel, vele 5/5 OK. Mellette: `teszt_f280_ismetlo` 7, `teszt_f212_cs3` 24, `teszt_f194_szopar` 19, `lapgen/tesztek/teszt_kizart.py` 22: mind OK. **Bekötés:** a teszt a `push_elott.py` listájába és a CI-workflow-ba az integrátortól (a VPS tokenje workflow-fájlt nem pusholhat).

## Munkaidő (D4)

2026-12-08 kb. 11:15–11:45 (kb. 0,5 munkaóra).
