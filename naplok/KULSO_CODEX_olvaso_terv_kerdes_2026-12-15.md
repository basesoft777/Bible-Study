# Kérdés: implementációs terv az olvasó-szerverre (2026-12-15)

Feladat: a mellékelt felmérésekből készíts **implementációs tervet** a Biblialex olvasó-szerverére (magyar nyelven, csak olvasva; kódot nem írsz).

A mellékelt fájlok (mind a repó `naplok/` mappájából), fontossági sorrendben:
1. `OLVASO_KARCSU_AJANLAS_2026-12-07.md`: a karcsú olvasó ajánlása, szakaszokra és óraszámokra bontva.
2. `F268_ALULROL_SZAMOLAS_2026-12-07.md`: alulról (66 kártya) számolt becslés.
3. `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md`: az útvonalak sorrendje.
4. `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md`, `OLVASO_STATIKUS_GENERATOR_FELMERES_2_2026-11-30.md`: statikus vagy szerveres kiszolgálás.
5. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md`: offline csomagok és jogosultság.
6. `OLVASO_LASSUSAG_MERES_2026-11-30.md`: a lassúság mérései.
7. `OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md`: architektúra-vélemény.

Háttér (nem fájl): a mai olvasó a `eszkozok/olvaso_szerver/` alatt él. Menthető részei: `oldalak.py` (lapgyár, Flasktól független), `lekerdezesek.py` (minden SQL), `blokkok.py` (blokk-regiszter), `hozzaferes.py` (hozzáférési szintek), `kereses.py`, `gyorsitotar.py`, `export.py` (statikus export váza), `gunicorn_conf.py` (VPS). Nem menthető: a bibliai navigáció, a paraméteres `?szo=` címek és a `Vary: Cookie`, a fejezetlap BDB-számlálója (DT1007).

Kötött keretek:
- A sorrend: generátor → alap olvasó a Károlival → szakasz-nézet → fizetős réteg (DT972).
- A szerkesztő elsőbbsége az offline (2026-11-30: „Ez a legfontosabb.”). Az iOS-főképernyős próba a 7 napos törlési szabályra az első lépés.
- A szerkesztő az olvasó-szerverre csak nagyon indokolt esetben költ (2026-11-24). A terv ezért legyen takarékos, és jelölje a megállási pontokat.
- Nincs saját app, nincs angol olvasó, nincs két fordítás egymás mellett az első kiadásban.

A terv tartalma (ebben a sorrendben):
1. **Cél és hatókör**: egy bekezdés, mi kerül az első kiadásba, mi nem.
2. **Fázisok**: mindegyikhez cél, tennivalók (modul szintjén), függés, becsült session-óra a felmérésekből, **kész-kritérium mérhetően**.
3. **Kockázatok és nyitott kérdések**: elsősorban az iOS-offline-próba, a licenc (KJV Strong-réteg), a hideg olvasás sebessége. Mindegyikhez egy lépés, amely eldönti.
4. **Megállási pontok**: hol kell a szerkesztő döntése, és mi a kérdés (olvasói mondattal, nem azonosítóval).
5. **Ellentmondások a felmérések között**: ha két felmérés eltér (óraszám, sorrend, statikus vagy szerveres), nevezd meg mindkét helyet `fájl:sor` formában, és mondd meg, melyiket követed és miért.

Szabályok: minden állítás mellé `fájl:sor`; ami nem a fájlokból következik, azt jelöld „feltevés”-nek; hiányt ne tölts ki. Az óraszámot a felmérésből idézd, ne találj ki újat.
