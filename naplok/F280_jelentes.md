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

`scope=friss klón: eaa80efe + az F280.12 és az F280.15 (a03a0e4a, 57a45d16) cherry-pickje, Python 3.11, lexikon/HAMART-001 | forras=generalt_nezetek.lap_ujragen a szamkiosztas.py --ir előtt és után; cmp | ts=2026-12-08`

## Az ok és a javítás helye (az integrátor (iii) feltétele)

- **A régi generátor** (a kiadott HAMART-lapé): a jegyzet a `tablajegyzet.olvasoi_jegyzet`-ben ` · ` mentén szegmensekre bomlik, és a döntésnyom (`döntés: DT683 · DT1113`) második eleme külön szegmensként a látható jegyzetbe került (a nyomkövetés szerint ezen a ponton „döntés: `DT683 · DT1113`” alakban, backtickes blokkban). Helyőrzős állapotban a `nyom_lapra` a helyőrzőt kihagyja, ezért ez a szegmens hiányzott: a lap a döntés számozásától függött. Ugyanez a függés a sor-összevonásban is megvolt (`szerep_kizart.osszevon`: a kulcs a nyomot tartalmazó lábjegyzet; két szomszédos vers helyőrzős nyommal egy sorba vonódott, feloldva kettőbe — a független ellenőr mérése). **Itt javul (F280.12, F280.15):** a döntésnyom-blokk (címke és backtickes blokk) a szegmentálás előtt egészében kiesik a látható jegyzetből (`_DONTES_BLOKK_RX`), bármilyen elemekből áll; az összevonás kulcsa a nyers `dontes_ref` (`lj_kulcs`), a lapra kerülő rejtett jegyzet változatlan. A 6. szakasz útján (`lexikon_general`) összevonás nincs. Az F280.5 (DT1107) levágása védőhálóként marad.
- **Az új generátor** (`lapgen/bemenet/vizsgalt.py`): a döntésnyom ott csak belső jegyzetbe megy (`b.belso`), a látható szövegbe nem; a számozásfüggés a sor-összevonás kulcsában volt (`osszevonas_kulcs` a helyőrző nélküli nyomból). **Itt is javul:** a kulcs a nyers `dontes_ref`-ből képződik (a helyőrző és a végleges szám egy-egyértelmű, így az összevonás mindkét állapotban azonos). A mai main-en az `adat/jeloltek.tsv` 5 sorának `dontes_ref`-je tartalmaz helyőrzőt (`N-F63a`, `DT-F123d (#123)`, `N-F63e`); a kulcs értéke ezeken más, a csoportosítás azonos (a független ellenőr mérése: 704 csoport előtte és utána).
- **Melyik a helyes viselkedés:** a döntésnyom belső adat (a jelölt-naplóé), az olvasónak új adatot nem ad; mindkét generátorban az a helyes, hogy a látható szöveg és a tagolás ne függjön tőle. Az új generátor ezt a szövegben már tudta, a régi nem; a javítás a régit igazítja az újhoz, és az újban a kulcsot teszi állapotfüggetlenné.

## Kapu

`eszkozok/teszt_f280_gyoker.py` (F280.12, F280.15, a `vegrehajto-sonnet`), 11 eset: a látható jegyzet a független ellenőr hat nyomalakján (köztük nem azonosító elemekkel: fájlnév, `#123`, `N-F63a`) mindkét állapotban azonos, és nyomtöredék nem marad benne; a régi generátor valódi `blokk_torzs`/`osszevon` útja két szomszédos versen mindkét állapotban azonos összevonást ad; az új generátor hívási helye (AST): a `vizsgalt.py` a nyers `dontes_ref`-et adja át. A javítás nélkül 4 teszt bukik, vele 11/11 OK. Mellette: `teszt_f280_ismetlo` 7, `teszt_f212_cs3` 24, `teszt_f194_szopar` 19, `teszt_szerep_kizart` 33, `lapgen/tesztek/teszt_kizart.py` 22: mind OK. A lap bájt-összevetése (fent) kézi mérés, nem kapu: a lap szintjén a kapu a main `feladatok-frissites` futása (E39/őrzött lap). **Bekötés:** a teszt a `push_elott.py` listájába és a CI-workflow-ba az integrátortól (a VPS tokenje workflow-fájlt nem pusholhat).

## Függvényszintű hatás a többi motívumra (mérve, lapgen nélkül)

`scope=adat/jeloltek.tsv 961 sora, a valódi lj-építéssel, a régi és az új olvasoi_jegyzet | forras=a vegrehajto-sonnet mérése (F280.15) | ts=2026-12-08`: a jegyzet olvasói alakja 231 sorban változik (HAMART-001 128, ISTENTISZT-001 56, TEREMT-001 34, ANTROP-001 8, ALVIL-001 3, KIRALY-001 2); mindenütt a döntésnyom töredékei esnek ki (`scope=manual; forras=…; ts=`, fájlnév). A kiadott HAMART-lapra ebből semmi nem jut (bájtra azonos, fent): a lapra a jegyzet a további szűrés után kerül, a mai lapon egyik jegyzetben sincs ilyen töredék. A sor-összevonás a 961 soron motívumonként azonos. A nem kiadott lapok (a main-en a G01 generálja őket) a következő main-futáson változhatnak; az ISTENTISZT-001 befagyasztott.

## A független ellenőrzés (DT919; claude-fable-5-2): `ELTÉRÉS: 5 tétel`

| # | lelet | besorolás |
|---|---|---|
| 1 | a régi generátor sor-összevonása a számozástól függ (`szerep_kizart.osszevon`) | javítva (F280.15), teszttel |
| 2 | nem azonosító elemű nyomnál a feloldott szám a látható jegyzetbe kerül | javítva (F280.15): a nyomblokk egészében kiesik |
| 3 | a jelentés „a mai main-en helyőrző nincs” állítása hamis (5 sor) | javítva (fent, a mérés számaival) |
| 4 | a kapu-teszt nem a valódi láncot és nem a hívási helyet méri | javítva (F280.15): valódi `blokk_torzs`/`osszevon` út, AST a hívási helyre; a lap bájt-összevetése kézi mérés marad (fent) |
| 5 | a brief `ag`/`alap` mezője elavult | javítva |

## Munkaidő (D4)

2026-12-08 kb. 11:15–12:45 (kb. 1,0 munkaóra, a gépsor várakozásaival).

# 3. rész: G1 + G9 (a mintaív 1.1–1.10 és 7.1; DT1120)

**Mért lelet:** a gyors próba hibafajta-találatai a jóváhagyott mondatokkal TEREMT 31 → 28, HAMART 103 → 102, ISTENTISZT 40 → 33 (a main 13ab10b5 alapvonalához; `~/.pardes/f280/alap` és `~/.pardes/f280/uj`); a KIZARASOK nézet mindhárom lapon változatlan; a visszaesés-kapu új romlást nem jelez (a HAMART VISSZHANG 0 → 1 az F241-K11 elfogadott sora); az osztálykapu `ismert: 146, új: 0, elavult: 0` (15 elavult sor törölve, 15 új `jóváhagyta: DT1120` okkal, mérve az `origin/main` és a `bf874349` ismert-listája közt: 4 NEVELO_HIANY-zaj a „görög rész 4.1–4.7. pontjában” alaknál, 8 zaj a lapon elő nem forduló 0-ás próbáknál, 3 látens szélső eset: `s4.p14.modszer.mind`, `s4.p6.tars.mind`, `s4.p6.tars.ures.mind`; a F280.19 üzenete 16/16-ot ír, a mért szám 15/15). A `adat/lapgen_sablonok.tsv` +12 kulcsa: 14 új kulcs (`s4.nyelv.gorog.egy`, `s4.nyelv.heber.egy`, `s4.p13.tobbi.egy`, `s4.p14.modszer.mind`, `s4.p6.tars.mind`, `s4.p6.tars.ures.mind`, `s5.hid.par.egy`, `s8.kov`, `s8.lelet.egy`, `s8.lelet.egy.nyitott`, négy `s9.usz.bevezeto.*.nulla`) és 2 törölt (`s8.kov.szomszedos`, `s8.kov.tartalmi`). `scope=adat/lapgen_sablonok.tsv kulcsoszlopa, origin/main (1120 sor) és HEAD (1132 sor) | forras=git show + comm | ts=2026-12-08`

- **A kód** (`vegrehajto-sonnet`, F280.19): a sablonsorok a mintaív szerint betűre; a kiválasztás a megjelenítőkben (`md/kapcsolatok.py`, `szocikkek.py`, `lxx.py`, `kereszthiv.py`, `hatastortenet.py`, `szotari_karoli.py`), a számítás nem változott; a `hibafajta.py` az „E szó”/„E szavak” alakot is ismeri. Új teszt: `eszkozok/lapgen/tesztek/teszt_f280_g1.py` (29); a várt érték négy tesztben az új mondatra (DT1120): `teszt_f278_a`, `teszt_f278_d`, `teszt_s9_hatastortenet`, `teszt_szotari_karoli`.
- **Az állítás-ellenőr** (`eszkozok/ellenorzes/allitas_adat.py`, F280.21): a K13 és a K14 mintája az új mondatra; e nélkül a két állítás-ellenőrzés a lapon néma maradt volna. Ezért a PR `[ELLENŐRZŐ]` előtagú (E16).
- **Nyitott (a szerkesztőre, az integrátoron át):** a `s4.p14.modszer.mind` („mindegyik szavának”) egy szavú motívumnál és a `s4.p6.tars.mind` („mindegyikben”) egy versben szereplő szónál: a mintaív erre nem ad változatot, az osztálykapu látensként tartja (a három lapon nem jelenik meg); egy mondat kell rá.
- **Megjegyzés:** a `s9.usz.bevezeto.szo_nelkul` mondata a mintaív „ugyanígy” utasítása szerint „…kivéve, ahol a kapcsolat a motívum jellegzetes szava nélküli, e szavak nélkül: {helyek}.” — a három lapon nem jelenik meg; ha az „e szavak nélkül” felesleges, egy szó törlése.
- **Talált, a körön kívüli:** az `eszkozok/teszt_szotari_gerinc.py` a main-en is 13 hibával és 1 kivétellel bukik (a régi generátort méri); nem ebben a körben.

### A független ellenőrzés eltérései (F280.25–F280.28)

- **F280.25 (K13/K14):** a K13_KEVES és a K14_KULCS mintája a régi és az új mondatot is fogadja; új `K13_KEVES_EGY` elem („A maradék egy szó…”, az „egy” 1-nek olvasva, ugyanarra a `k13_keves` kulcsra); a HAMART-001 mérése 142 → 145 állítás, mind egyezik (2212. sor: 11; 2246. sor: 15 és 2); teszt: `teszt_gyokerok_kapuk.py` `test_k13_k14_regi_es_uj_mondat`.
- **F280.26 (N286):** az ismert-lista három „.mind” sorának ok-ja kimondja, hogy az egyelemű eset mondata nincs eldöntve (`nyitott/uj/f280-g1-g9.md`, N286); a többi érintett sor ok-ja a mai okot mondja (a hívó kód ága szerint zaj vagy valódi).
- **F280.27 (tesztek):** új teszt a `s9.usz.bevezeto.szopar.nulla` ágra (ISTENTISZT-001); az egy kapcsolatos tesztek a motívumnevet és a kapcsolat típusát is rögzítik.
- **6. jelzés:** az ISTENTISZT 4.14 `.mind` mondata utáni „ezeknél a szavaknál **is**” mondatkérdés; az integrátorhoz ment, nem e kör sora.

## Munkaidő (D4)

2026-12-08 kb. 13:00–14:30 (kb. 1,5 munkaóra, a kódíró alágens futásával). Az eltérések javítóköre (a tervező gazda 4, F280.25–F280.28): 2026-12-08 kb. 19:45–20:40 (kb. 0,9 munkaóra, a gyors próbával és a kódíró alágenssel); a teljes kapu ezen felül.

# 4. rész: G3 (A) + G2 (a mintaív 2.1–2.7; DT1120) és a D12

**Mért lelet:**
- A három lap látható változása a mintaív 2.1–2.7. tétele, más nincs. Az összevetés a G2 fejének és a main a8428cd0-nak gyors próbája között ment (`~/.pardes/f280/g2` és `~/.pardes/f280/g2_alap`); a GENERÁLT-fejlécek hash-ét nem számolom.
  - TEREMT: 20 sor változott, HAMART: 34, ISTENTISZT: 28.
  - A KIZARASOK nézet mindhárom lapon változatlan.
- A hibafajta-kapuk találata változatlan (TEREMT 28, HAMART 102, ISTENTISZT 33). A G2 hibái (HF92, HF93, HF96, HF97, HF102, HF103, HF107) az osztálykapun mérhetők.
- Az osztálykapu ismert-listája 146 → 141 sor: 7 sor törölve, 2 új zaj-sor.
- A nyelvrész-mérés szerint a TEREMT-002 görög nyelvrésze üres, pedig a szavainak görög iránya az adatban megvan (F241-K26, lent).

- **A D12 (F280.32, a tervező):** az ismert-lista hat ok-mezőjéből kikerült a „jóváhagyta” szó ott, ahol a mintaív a mondatot nem hagyta jóvá. A `.mind` egyelemű esete N286. A `.nulla` bevezetőknél csak a záró mondat a mintaívé. A `.ures.mind` EGYEZT: „analógia”.
- **A D12 ellenőrzése:** a mintaív I:1421-es példája (`.nulla`, egy szócsalád) a lapon a `s9.usz.bevezeto.szopar.nulla` soron át jelenik meg. A szópáros ág ugyanis megelőzi az n = 1 ágat (`hatastortenet.py` 269–282). A sima `s9.usz.bevezeto.nulla` csak n ≥ 2-re fut, így a mintaív n = 1-es példája ezen a soron nem jelenhet meg.
- **A kód** (`vegrehajto-sonnet`, F280.33–F280.34):
  - 2.1 `k3.miert.teljesseg`: csak sablonszöveg.
  - 2.2 `s4.bevezeto`: új `_bevezeto` függvény. A hivatkozás nyelvi részenként a saját horgonyával áll; új sorok: `.hiv.heber`, `.hiv.gorog`, `.fo.egy.heber`.
  - 2.3 `s4.att.bevezeto`: a pontszámok kiestek; új sorok: `s4.att.resz.mind`, `.heber`.
  - 2.4 `s4.att.labjegyzet`, `.hiany`: a `{resz}` mezővel, `_hiv_nyelv`.
  - 2.5 `s9.osz.rokon`: horgonnyal.
  - 2.6 `d13.melleklet.mind`: az `n` paraméter kiesett.
  - 2.7 `s4.p8.rokon.to_szerint`: a nagybetűs névelőt a meglévő `_szo_nagy_nevelovel` adja. A pont nem a sablonban áll, mert az `elo` mondatai pontra végződnek; a „.;” hiba megszűnt.
- **Tesztek:**
  - Új: `eszkozok/lapgen/tesztek/teszt_f280_g2.py`, 10 eset.
  - A régi tesztek közül csak a `teszt_kizart.py` 337. sorának várt értéke változott (2.1).
- **Az egynyelvű ág.** A szerkesztő 2026-12-09-én, az integrátoron át: „nincs egynyelvű motivum”, és „ez nem tudom honnan ered, minden szónak , mintdkét nyelvi irányból van kapcsolata.”
  - A független ellenőr közepes tétele elvetve, egy sor indokkal: nincs egynyelvű motívum (a szerkesztő, 2026-12-09). Az egynyelvű ágra nem kerül javítás: az F280.35 visszavonva (F280.37).
  - A három „szimmetrikus”, csak görög mondatváltozat nem került a PR-ba (F280.38).
  - A DT1120-ban jóváhagyott héber egynyelvű sorok (`s4.bevezeto.fo.egy.heber`, `s4.att.resz.heber`) maradnak. Ma nem érhetők el, mert a modell mindig mindkét nyelvrészt hordozza (`szamitas/szocikkek.py` 571).

**A független ellenőr eltérései** (`ELTÉRÉS: 5 tétel`, F280.35–F280.38):

| tétel | súly | ítélet |
|---|---|---|
| (1) az egynyelvű ág halott | közepes | elvetve: nincs egynyelvű motívum (a szerkesztő, 2026-12-09); a javítás visszavonva |
| (2) elavult kódsorszámok az ismert-listán | enyhe | javítva (F280.36) |
| (3) a szimmetrikus sorok jelölése | jelzés | tárgytalan: a sorok kikerültek (F280.38) |
| (4) `to_szerint` szótári alak nélkül | jelzés | mérve: ma egy motívumon sem fordul elő (csak a HAMART-001-en fut, ott mindkét `to`-nak van szótári alakja); a G4 (KOD_NYERS) sorában |
| (5) a `.hiany` ok-ja | jelzés | javítva: az ok a jóváhagyott alapmondatot nevezi meg, „jóváhagyta” nélkül (F280.36) |

**A nyelvrész-mérés:** a 4. szakasz modellje motívumonként, a gép sorában (`naplok/F280_G2_nyelvresz_meres.py`, kimenet: `naplok/F280_G2_nyelvresz_meres.tsv`).

`scope=adat/elofordulasok.tsv minden motívuma | forras=lapgen.szamitas.szocikkek.szamit, lapgen.bemenet.szotari.b36_lxx_parok | ts=2026-12-09`

| motívum | héber szó | görög szó |
|---|---|---|
| ISTENTISZT-001 | 2 | 1 |
| TEREMT-001 | 1 | 1 |
| ALVIL-001 | 1 | 1 |
| ANTROP-001 | 2 | 4 |
| HAMART-001 | 10 | 5 |
| TEREMT-002 | 2 | **0** |
| KIRALY-001, MENNY-001, HODIT-001 | küszöb alatt (DT1036); a MENNY és a HODIT modellje GerincHiba B18-on áll (H5303) | |

### Kérdés az integrátornak (F241-K26, `var`)

**F241-K26 (2026-12-09, a tervező gazda 4):** A TEREMT-002 görög nyelvrésze üres, pedig a szavainak görög iránya az adatban megvan. A javítás és a fagyasztott adat a te döntésed (a szerkesztőé az adatnál); én nem javítottam.

- **Honnan jön a nyelvrész szólistája:** kizárólag az `adat/elofordulasok.tsv` `strong` mezőjéből. A kódút: `szamitas/szocikkek.py` 201–202 (`b03_elofordulasok`) → 310–312 (`motivum_szavai`) → 571 (`szamit`) → 488 (`_nyelvresz`, a szavak nyelv szerint).
- **Miért üres:** a TEREMT-002 mindhárom sorában a `strong` mező `H8414+H0922`, G-szám nincs benne.
- **Ami az adatban megvan:**
  - A forrás (`motivumok/TEREMT-002.md` 89–90) Septuaginta-részt tárgyal: ἀόρατος (G0517), a Jer 4:23-nál οὐθέν (G3762).
  - A B36 (`b36_lxx_parok`, `bemenet/szotari.py` 212) a H8414 19 versében társítja a G3762-t (7 vers) és a G0517-et (1), a H0922-nél a G0517-et (1).
  - A modell ezt csak a 4.5/4.6 LXX-hídhoz és az áttekintő tábla társ-oszlopához használja (`szocikkek.py` 322–370), a nyelvrész szólistájához nem.
- **A kérdés:** a görög irány a nyelvrész szavai közé tartozzon-e? Két út van:
  - (a) adat: az `adat/elofordulasok.tsv` TEREMT-002 sorai kapják meg a görög Strong-számot. Ez fagyasztott motívum, a szerkesztőé.
  - (b) generátor: a nyelvrész a B36-ból vagy a forrás Septuaginta-részéből is vegyen szavakat. Ez szabály a szó határáról (melyik görög szó a motívumé), tehát szintén a szerkesztőé.
- **A három próbalapot nem érinti:** mindegyiknek van görög szava a `strong` mezőben.

## Munkaidő (D4, a 4. rész)

2026-12-09 kb. 07:00–09:30 (kb. 2,0 munkaóra a gépsor- és alágens-várakozásokkal; benne az ANTROP-tételek is, #1127).
