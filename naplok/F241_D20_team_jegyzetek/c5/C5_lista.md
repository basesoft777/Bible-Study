# C5 — a team-ág változásai a kiadott lapok glosszáin (régi kód vs. új kód, azonos lapszerkezet)

**Módszer.** Régi kód: `f6731efc3` (a team-munka kiinduló commitja, ideiglenes worktree), új kód: a team-ág feje. Mindkettővel ugyanazt a három lapot generáltam (`lapgen_gyors_proba.py --id TEREMT-001 HAMART-001 ISTENTISZT-001`, gépsoron), így a szerkezet azonos; a „Szótári háttér” szakasz BDB/Thayer-kártyáit vetettem össze fejléc (Strong) szerint, a jelentések rendjét és az összegzést külön. HTML-megjegyzések nélkül, nem nyers sor-diff. A TEREMT-002 a B76-on bukik (ismert), kimarad. *Proveniencia: scope=a három lap TUDOMANYOS.md „Szótári háttér” szakasza | forras=scratchpad lapok_regi/ és lapok_uj/, c5_cmp2.py | ts=2026-12-12.*

## Összesítő

| Lap | kiürül | új | változik |
|---|---|---|---|
| TEREMT-001 | 0 | 0 | 0 |
| HAMART-001 | 0 | 0 | 1 (2 helyen: rend + összegzés) |
| ISTENTISZT-001 | 0 | 0 | 0 |

A glosszák szintjén a team-ág három lapon összesen **1 szakasz** glosszáját változtatja, kiürülés és új glossza nincs.

## Tételes lista

| Lap | Strong | Szakasz | Hely | Régi → új |
|---|---|---|---|---|
| HAMART-001 | H7843 | Hoph'al | rend (a jelentések rendje) | „elrontott, tönkretett, forrásról” → „elrontott, tönkretett” |
| HAMART-001 | H7843 | Hoph'al | összegzés (`<summary>`, 2 hivatkozás) | „Hoph'al — elrontott, tönkretett, forrásról” → „Hoph'al — elrontott, tönkretett” |

Megjegyzés: a K47/276 mérés (`K47_276_meres.md`) 30 érintett sort jósolt HAMART-001-en; ezeknek a három lapon nem látszik nyoma a Szótári háttér glosszáiban (a régi kód kimenete is már a jóváhagyott szakaszglosszákat használja, ahol van). A H7843/11 itt a Hoph'al sor; nem üres lesz, hanem a „forrásról” csonk tűnik el. Ha a kiürülés a lapon máshol várt, külön ellenőrzendő.

## Nem glosszát érintő eltérések ugyanebben a szakaszban (a lista tárgyán kívül)

- G0012 (TEREMT-001) és G5351 (HAMART-001): a „szócikk nyelvi bevezetője” sor szövege változik (Thayer, nem glossza).
- HAMART-001 4.10: az „erőszak” Károli-megfelelők sorában két alak sorrendje cserélődik (erőszakossággal/erőszakosság).
- HAMART-001 4.11: a hamis párhuzam darabszáma 2066 → 2067 (vers-lista is).

## Külön megjegyzés a kiadott lapokról

A TEREMT-001 és az ISTENTISZT-001 KIADOTT lapja szerkezetileg még régebbi (a 4. szakaszban nincs BDB-szakaszlista), ezért a kiadott lappal vetve kiadásnál ott az egész szakasz változik; ez nem a team-ág hatása, hanem a szerkezeté. A fenti lista ezt kiszűri (régi vs. új kód, azonos szerkezet).
