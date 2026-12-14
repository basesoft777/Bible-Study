# F241 — HELYSZAM-ESETSZAM-EGYEZES: a 4.10 szavankénti mondatának minősítése (jelentés, 2026-12-14)

**Mért lelet:** 4 → 0 — a HELYSZAM számláló a négy próbalapon (ANTROP, HAMART, ISTENTISZT, TEREMT) 0; a HAMART 4.10 számai változatlanok (chámász 12/9, adámá 10/10, sáchat 7/3, árar 4/3), a mondat most kimondja, hogy ezek a csak e szóval/szókapcsolattal hordozott helyek.

- **Alap:** a szerkesztő, 2026-12-14, a „Jóváhagyod a HAMART 4.10 új mondatát a javasolt alakban?” kérdésre: „Igen, mehet” (DT-F241hsz, `dontesek/uj/f241-helyszam-410.md`).
- **Gazda:** `claude-opus-5-5` (kért: Opus 5.5); kódolás: Sonnet-alágens (`kodolo-sonnet`); független ellenőr: Opus (`fuggetlen-ellenor`).
- **Ág:** `claude/f241-helyszam-410`.

## Mi változott

1. `adat/lapgen_sablonok.tsv` `s4.p13.lelet`, `s4.p13.lelet.kevesebb`: a jóváhagyott közbevetés („— azokon a helyeken, ahol a motívumot csak ez a szó vagy szókapcsolat hordozza —”) a „legalább {minimum} helyen álló szavaknál” után; `eredet` = `uj`, a `dontes` mezőben a szerkesztő szava és a DT-F241hsz. A D7-nek gépi kapuja nincs (`naplok/F241_IRANYITAS.md` D7 „Gépi kapu: még nincs”), ezért a hivatkozás a `dontes` mezőben és a döntésfájlban áll.
2. A `.nincs` és `.nincs.kevesebb` sor változatlan: nincs bennük szavankénti szám, a minősítés tárgytalan (nem kellett KÉRDÉS).
3. A generátor számítása változatlan (`eszkozok/lapgen/` diffje üres). A `szamitas/szotari_karoli.py` `_megfelelok` pontos Strong-kombinációnként csoportosít, tehát a szám azt méri, amit a közbevetés mond.
4. `eszkozok/d23_szamlalok.py` (e) ág: a minősített mondatnál a részhalmaz-feltétel (N > Áttekintés → hiba), a minősítetlennél a régi egyezés; két új teszt (`eszkozok/teszt_d23_szamlalok.py`, 11/11 OK).
5. `adat/sablon_osztalykapu_ismert.tsv`: az osztálykapu „azokon” SZAM_VALTOZAT-jelzése (egy elemre is többes) álpozitív, mert az „azokon a helyeken” a szó helyeire utal, és a mért szó legalább 3 helyen áll; új sor `jóváhagyta: DT-F241hsz`-szel, a `.kevesebb` meglévő sorának oka kiegészítve (technikai döntés, DT920).
6. `adat/hibaokok.tsv` HELYSZAM sora: `utana` 0, `allapot` `kesz`, proveniencia-sor.

## Mérés

- `scope=ANTROP-001, HAMART-001, ISTENTISZT-001, TEREMT-001 | forras=python eszkozok/lapgen_gyors_proba.py --kimenet ~/.pardes/gyors_proba_helyszam410 (VPS, gépsor, e737b1f39) + python eszkozok/d23_szamlalok.py --ok HELYSZAM-ESETSZAM-EGYEZES --lapok mind | ts=2026-12-14`: 0.
- A gyors próba BUKÁS-sorai (TEREMT 2, HAMART 4, ISTENTISZT 4: SZAMKEZDET `d13.bent.miert*`, SZAM_EGYEZTETES `s5`, `s8`, `s9`, `e2`, BDB_PELDA_CIMKE) egyike sem az `s4.p13` sor: a main meglévő leletei, más okok.
- Helyi `push_elott.py --gyors`: 0 HIBA; teljes kapu: a VPS-en (`~/wt-helyszam410-kapu.log`), eredménye a PR-ban.

## Független ellenőrzés (Opus): ELTÉRÉS: 3 tétel, mind alacsony

1. **D7-minta változatai** — elvetve: a jóváhagyott szöveg maga mondja ki a „szó vagy szókapcsolat” esetet, így az ISTENTISZT „kárá + sém 16 helyéből” kitöltése a jóváhagyott mondat része; a változatok bemutatása a kérdező (orkesztrátor) köre volt; a KÉSZ-üzenet jelzi.
2. **`.kevesebb` `eredet`** — javítva: `uj` (SEMA 2.67).
3. **A jelentésfájl hiánya** — javítva: ez a fájl.
- Javaslat (nem ELTÉRÉS, új ötlet egy sorban): a számláló minősített ága olcsón szigorítható (N ≥ 3, k ≤ N, a szavankénti N-ek összege ≤ n).

## C5-listatétel (lapváltozás a kiadott lapon)

- **HAMART-001, 4.10 (a kiadott lapon „4.13”, régi generátorból):** a szavankénti mondatba bekerül a minősítő közbevetés; a számok nem változnak. A kiadott `lexikon/HAMART-001_TUDOMANYOS.md` a régi generátorból jön, ezért a változás csak az új kiadással (C5) jelenik meg. Ugyanez az ISTENTISZT-001 4.10-én („kárá + sém”).
