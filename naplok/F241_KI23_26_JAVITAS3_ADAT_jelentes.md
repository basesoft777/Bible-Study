# F241-KI23.26 — „JAVÍTÁS 3”, az adat-javítások (DT-F241dnm A)

**Hibajavítás (ok):** 2; folt (kézi sor/kivétel): 8

**Mért lelet:** a két lap olvasásán talált hibákból 27 kizárt vers a HAMART-001-ben és 21 az ISTENTISZT-001-ben más okkal állt a döntésnaplóban, mint amit a héber szöveg mutat; a végösszeg (1886, 582) és a motívumhelyek listája nem változott, döntés nélküli vers 0.

- A kézi sorok: `megrontotta`, `megrontottad` (`eszkozok/szoto/hibrid.py`, KAROLI-SZOTARI-ALAK) és a SECE hat görög eleme (`adat/sece_javitas.tsv`, SECE-GOROG-ELEM-TANU-NELKUL, rögzített lista: 6 → 0).
- A csoportok versszáma a `jeloltek.tsv` új sorai szerint: HAMART-001 általános használat 575 → 564, szótár 38 → 33, más szó áll 362 → 345, tematikus szó 612 → 623, szövetséges nép 5 → 16, szócsalád 8 → 12, tövis 11 → 18, föld gyásza bűn nélkül 2 → 3, másik motívum 11 → 10. ISTENTISZT-001 elnevezés 128 → 114, külön szerkezet 19 → 15, passzív 36 → 53, nem az Úr neve 27 → 28.
- **A generátor-ágra vár:** `teszt_dontes.py` várt értékei: a csoport-okok száma 5 → 8, a gyász-lista (Jer 14:2, Jóel 1:10) a Jer 4:28-cal bővül; `teszt_sece_javitas.py`: a javítótábla már nem üres, és az üres javított alak megengedett.
- **Nem futott:** a lapgen-tesztsor (2,5 GB fölött kér memóriát) és lapgenerálás. `ellenoriz.py`: SÉRTÉS 0; E51: 0 HIBA.
- Szöveg és szkript: claude-opus-5-6.

*Proveniencia: scope=HAMART-001, ISTENTISZT-001 kizárt sorai | forras=adat/jeloltek.tsv, adat/elutasitasi_okok.tsv, konkordancia/TAHOT_kivonat.tsv, konkordancia/Karoli_1908.tsv | ts=2026-12-28*
