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

- `scope=ANTROP-001, HAMART-001, ISTENTISZT-001, TEREMT-001 | forras=python eszkozok/lapgen_gyors_proba.py --kimenet ~/.pardes/gyors_proba_helyszam410 (VPS, gépsor, e737b1f39; napló ~/wt-helyszam410-proba.log) + python eszkozok/d23_szamlalok.py --ok HELYSZAM-ESETSZAM-EGYEZES --elonezet ~/.pardes/gyors_proba_helyszam410 --lapok mind --reszlet (napló ~/wt-helyszam410-szamlalo.log) | ts=2026-12-14`: 0. (A próbanapló „HELYSZÁM: T 15, H 25, I 6” sora más számláló, az F282 `lapgen_helyszam` Z19-helylistája, nem ez az ok.)
- A gyors próba BUKÁS-sorai (TEREMT 2, HAMART 4, ISTENTISZT 4; az ANTROP 4 találata JELZÉS) között SZAMKEZDET `d13.bent.miert*`, SZAM_EGYEZTETES `s5.osszesites.*`, `s8.lelet.egy.nyitott`, `s9.usz.bevezeto.tematikus`, `s7.alat.indoklas_nelkul` áll; az ANTROP-on `e2.megb.vegyes` és BDB_PELDA_CIMKE. Egyik sem az `s4.p13` sor (a naplóban `s4.p13` nincs): a main meglévő leletei, más okok.
- Helyi `push_elott.py --gyors`: 0 HIBA; teljes kapu: a VPS-en (`~/wt-helyszam410-kapu.log`), eredménye a PR-ban.

## Független ellenőrzés (Opus): ELTÉRÉS: 3 tétel, mind alacsony

1. **D7-minta változatai** — elvetve: a jóváhagyott szöveg maga mondja ki a „szó vagy szókapcsolat” esetet, így az ISTENTISZT „kárá + sém 16 helyéből” kitöltése a jóváhagyott mondat része; a változatok bemutatása a kérdező (orkesztrátor) köre volt; a KÉSZ-üzenet jelzi.
2. **`.kevesebb` `eredet`** — javítva: `uj` (SEMA 2.67).
3. **A jelentésfájl hiánya** — javítva: ez a fájl.
- Újraellenőrzés (Opus, friss kontextus, e737b1f39..140706320): a 2. és 3. javítás és az 1. elvetése elfogadva (D7: ha csak a kitöltés változik, minta nem kell); a jelentés két pontatlansága (a C5-tétel „a számok nem változnak” mondata a kiadott lapra, a BUKÁS-felsorolás) és a számlálómérés naplójának hiánya javítva ebben a fájlban. További kör nincs (≤2).
- Javaslat (nem ELTÉRÉS, új ötlet egy sorban): a számláló minősített ága olcsón szigorítható (N ≥ 3, k ≤ N, a szavankénti N-ek összege ≤ n).

## C5-listatétel (lapváltozás a kiadott lapon)

- **HAMART-001, 4.10 (a kiadott lapon „4.13”, régi generátorból):** a szavankénti mondatba bekerül a minősítő közbevetés (ez az ág). A kiadott lap és az új generátor között ezen felül, nem ettől az ágtól, a mondat változata és számai is változnak: a kiadott „A motívum 49 igehelyén a Károli 25 különböző magyar szót …; … a שָׁחַת (sáchat) 7 helyéből 2 helyen „elvesztés”” helyett az új lapon „A motívum 49 helye közül 48 helyen áll … ezeken a Károli 22 különböző magyar szót …; … a שָׁחַת (sáchat) 7 helyéből 3 helyen „elveszt”” (a `.kevesebb` változat, F241-D23 M2); a chámász 12/9, adámá 10/10, árar 4/3 nem változik. Az ISTENTISZT-001 4.10-én („kárá + sém 16 helyéből 16”) ugyanez a közbevetés.
