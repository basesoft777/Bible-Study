# B19 regressziós mérce — kérdés külső bírálónak (2026-12-13)

*Önálló leírás egy külső modellnek (pl. Codex). Csak véleményt kérünk, kódot nem.*

## Háttér

A Biblialex bibliai motívumlexikon lapjait generátor állítja elő adattáblákból (`adat/*.tsv`) és kézi forrásprózából (`motivumok/<ID>.md`); a kiadott lapok: `lexikon/<ID>_TUDOMANYOS.md`. A generátor: `eszkozok/lapgen/` (térkép: `eszkozok/lapgen/TERKEP.md`).

A **B19** lapszintű regressziós mérce (`eszkozok/lapgen/regresszio.py`; referencia: `naplok/F218_referencia.tsv`; engedélytábla: `naplok/F218_elteres_engedely.tsv`; hash-őr: `eszkozok/lapgen/hash_or_kapu.py`) egy rögzített referencialaphoz (HAMART-001) méri a generátor kimenetét; minden eltérésnek engedélysorral kell bírnia. Eredetileg a régi és az új generátor egyezését mérte (F218, 2026-11-13).

**Mai állapot:** a mérce az F239.47 (`ee0f2f011`) óta szétcsúszott: 1 485 engedély nélküli diff-sor, 104 eltérő engedély-darabszám. A 157 engedélysorból 156 soronkénti hash-kötésű, ezért minden átfogalmazás új engedélyt kér; a diff-kapu 2026-11-24 óta csak figyelmeztet, a CI-ban nincs bekötve. Közben a generátoron sok jóváhagyott javítás ment át, és független olvasás 37 igazolt lap-hibát talált — ezeket nem a B19 fogta meg.

A helyességet külön mérjük: okonkénti gépi számlálók (`adat/hibaokok.tsv`, egy ok kész, ha 0, vagy maradéka név szerint nyitott), független olvasás, és lapkiadás előtt (C5) a kiadott laphoz mért, commitonkénti szerkesztői összevetés (csak a három kiadott lapon).

A szerkesztő kifogása a „jóváhagyott lap = új referencia” ellen: „akkor megint esetleges hibákhoz mérjük a lapot”.

## Két változat

**A) Teljes (8–12 session-óra):** (a) a referencia az utolsó C5-jóváhagyott lap, „ismert állapot” néven, ismert hibái a hibaok-táblában; (b) okhoz kötött, szakaszonkénti engedély darabszámmal, sor-hash csak kivétel; (c) gépi újraalapozás minden C5-nél; jelentés: változatlan / okhoz kötött / váratlan, csak a váratlan bukás. Előtte a mai 1 485 diff-sor egyszeri okokra bontása (várhatóan 15–30 ok).

**B) Szűkített (2–3 session-óra):** most a B19 név szerint felfüggesztett tétel; a következő C5-nél gépi újraalapozás üres engedélytáblával; az okhoz kötött engedély-forma csak az első valódi eltérésnél készül. Lemondunk az 1 485 sor okokra bontásáról (a C5-összevetés és a független olvasás fedi).

## Kérdések

1. Melyiket választanád, és miért? Mi a B) valódi kockázata (pl. szándékolatlan változás a nem kiadott lapokon, amelyeket a C5 nem néz)?
2. Van-e jobb vagy olcsóbb köztes megoldás?
3. Egy mondatos végső ajánlás.
