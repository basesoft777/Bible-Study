# F241 KI23.7 — átadó a beíró gazdának (2026-12-23)
A beírás a KI23.5 után jön, külön commitban előbb az átváltás, utána a jelek. A listák a KI23.9 mai állapotán készültek: a beolvadt állapoton mindet újra kell futtatni.

## 1. Átváltás
1. `python naplok/BEOLVASZTAS/bdb_jel/atvaltas.py --masolat <üres mappa a repón kívül>` (kb. 13 perc, 2–3 GB). Csak „MÉRCE: teljesül” és „próbasértés: mind rendben” után van írás.
2. Eltérő sorszám: az `atvaltas_tabla.tsv` git-diffje mutatja, melyik sor jött vagy esett ki.
3. Írás: `git apply naplok/BEOLVASZTAS/bdb_jel/folt/atvaltas.patch`, majd `python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts <nap>`. A folt a SEMA 2.29-et is bővíti (`atkulcsolt_verstabla`, `azonos_verstabla`).
4. A tábla fejlécének kód-hash-e változik; a `teszt_bdb_vers_jelentes` `REGI_OSZLOPOK_SHA256` értéke is.
5. A `mero.patch` nélkül a `minta.py --szamozas` hamis nullát ad.
6. Teljes fán futtatandó: `teszt_kartya`, `teszt_szotari_gerinc`, `teszt_bdb_vers_jelentes`, `teszt_forditas_kapuk`. A közös felismerőt használja az `ellenoriz.py` 43. szabálya is.

## 2. Jelek
1. `python jelek.py`, utána `python belso_fejek.py` és `python kivetelek.py` (percek, írás nélkül).
2. A `jel_valtozasok.tsv` nem kész csere-TSV: a beolvasztó `ok`, `tanuk`, `indok`, `proveniencia` oszlopa hiányzik; előbb a jelentés 4. kapitányi kérdése dőljön el. A `kulcs`, `elofordulas`, `regi`, `uj`, `cella_hash` a beolvasztó alakja; több csere egy cellában egyszerre adandó be.
3. Az elavuló hash-ek a `cella_hash` oszlopban állnak; a magyar tábla a `forditasok.tsv`-ből generálódik újra (`hu_illeszt.py`).
4. „Futó BDB-javítás 0” ezzel még nem teljesül: a nyitott csoportokhoz a futó szabályok maradnak.

## 3. Vak ítéletek
`vak/`: feladat, kulcs és ítélet tartalmi azonosítóval. `python vak_minta.py ertekel` név szerint kiírja, ami már nem illik. A `python vak_minta.py` új mintát húz és felülírja a kulcsot: csak új olvasóval futtasd.

## 4. Takarítandó
`D:/Claude/Bible-Study/_proba-ki23-7` és `_proba-ki23-7-e2e`: a két próbamásolat, eldobható.
