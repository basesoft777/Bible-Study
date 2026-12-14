# GK-01 rés felmérése (2026-12-14, gazda: exciting-kirch-78172e)

A felmérés csak olvasott, az Explore alágens Sonnettel futott, a TERKEP alapján.

- **Hol olvassa a lapgen a hibaok-táblát?** Csak a `eszkozok/lapgen/regresszio.py`:
  - `hibaok_tabla()` (350–357): lusta `import folt_kapu`, `folt_kapu.HIBAOKOK`;
  - `hibaok_azonositok()` (359–364);
  - `engedelyek_betolt()` (377, 384);
  - `ujraalapoz.py:120` (proveniencia-sor).

  A teszt: `teszt_regresszio.py:645–661` (`_hibaokok` minirepó).
- **A regresszió útvonalai** konstansok (`ENGEDELY_TSV`, `REFERENCIA_KONYVTAR`), a jegyzéket nem használja. Bemenet-példány nélküli jegyzék-útvonal-lekérdezés nincs (`jegyzek_sor` csak a `Bemenet`-en).
- **A jegyzék kapui:**
  - betöltéskor (`jegyzek.py:138–159`): fejléc, egyedi `id`, `kotelezo`, `allapot`, `irodalom`, B68;
  - `teszt_szerkezet.py`: GK-01 útvonal-literál, GK-01 fájlnyitás, **GK-01 140–157: minden jegyzéksorhoz pontosan egy `b<nn>_…` függvény a `bemenet/` alatt**, GK-12;
  - hash-őr: `hash_or_kapu.py:35`, `adat/lapgen_` előtag.
- **A lapra kerül-e?** Nem. A Kolofon forrástáblája és a licencmérés csak a naplózottan olvasott B-sorokon megy végig. Az egész jegyzéken egyedül a `motivum.py:289–298` (`_jegyzek_utvonalak`) megy végig: ez a kézi rések forrássorában nevezett fájlt képezi le. A hibaokok.tsv-t ma egyetlen rés sem nevezi (grep-pel ellenőrizendő).
- **Új sor:** B83. Javasolt értékek: `kotelezo=igen`, `licenc_kulcs=projekt_adat`, `irodalom=-`, `allapot=aktiv`, `javitas=-`, `frissesseg=-`, `olvasoi_nev_kulcs=-`.
- **Teendő:**
  - egy `b83_hibaok_azonositok(b)` függvény a `bemenet/` alatt; a GK-01 140–157 megköveteli;
  - a regresszió a Bemenet jegyzékéből kapja az útvonalat. Ehhez Bemenet-példány kell, vagy egy könnyű jegyzékolvasó a bemeneti rétegben.
  - A hash-őr-teherre figyelni kell: lehet, hogy `uj_bemenet` sor kell a `naplok/F218_referencia.tsv`-be.
