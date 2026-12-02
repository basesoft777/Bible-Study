# Statikus olvasó (DT990) és ADATVAGYON_TERV: ütköznek-e a lekérdezések? (2026-12-01)

*A szerkesztő kérdése: „vizsgáld meg hogy a statikus lap meg és az adatvagyon terv lekérdezései nem ütköznek e egymással?” Sonnet-alügynök, csak olvasott; az integrátor a DT129/DT990 sorát maga ellenőrizte (DONTESEK.md:213, :927).*

**Lelet:** 3 ütközés (2 közepes, 1 dokumentum-elavulás) és 5 kockázat; egyik sem teszi összeférhetetlenné a két tervet.

## Ütközések
1. **Lapelőállítás és vers-lap.** DT129 (2): „szerveroldali, kérésre, a `pardes.db`-ből” (a statikus HTML elvetve) ↔ DT990: „statikus mag + vékony API”. A DT129 nincs formálisan felülírva. Az ADATVAGYON (333. sor) minden versre önálló előrenderelt lapot vár; a Fable-vélemény (FABLE_VALASZ_STATIKUS_OLVASO:26) fejezetfájl + horgony + `/r/vers/…` töredéket. Feloldás: a DT129 (2) felülírásának rögzítése (DT990); a vers-lap alakja technikai (5000 lapos próbaépítés).
2. **Elavult infrastruktúra az ADATVAGYON-ban:** Netlify/cPanel, ~50 MB-os function, `api/kereses.php`, 50–150 MB DB-becslés (166, 415–417, 461–462, 867. sor) ↔ VPS, 1,18 GB `pardes.db`, élő végpontok `/kereses`, `/szo/…`, `/r/…` (DT127, DT974). Feloldás: terv-szinkron jelzés a 3., 7., 8. szakaszhoz és a 867. sorhoz; technikai.
3. **Offline vs. online keresés:** online alap a `szoto` mód (szótövezés, DT129 (5)); az offline index FTS5 `unicode61` szótövezés nélkül (OFFLINE_TERV:187–189) → ugyanarra a szóra más találat. Feloldás technikai: az offline index hordozza a szótári alakot, vagy a felület jelzi a szűkebb módot (mérés kell).

## Kockázatok
4. Adatállapot: a statikus csomag építési kulcsa a DB-kulcsot is hordozza (különben elavult lap a friss DB mellett). Technikai.
5. Kiadási szint: az ADATVAGYON szerint az első kiadás nem kereskedelmi; az előfizetés kereskedelmi → négy forrás kiesik (ETCBC-modulok, MCGED, SECE_G LN/GK, LXX.lexicon `tisztazatlan`); a mérések `kereskedelmi`, az `export.py` alapja `belso`. A határ a szerkesztőé.
6. Mélység és jogosultság: csak blokkhatáron működik; a tervezőtábla üres → a szerkesztő elrendezésére vár (IRANY „Utána”).
7. Az offline-tervből kimaradt: interlineáris kapcsoló, rétegsüti, `?szo=`/`?ful=`/`?vers=`. Technikai.
8. Lapszám-eltérés: 13 525 vs. 14 347 szó-lap. Technikai, az URL-lista kapuja előtt.

Nem ellenőrzött: a tervezőtábla tartalma; az `export.py` kimenete, töredékméret, építési idő (nem futott semmi); a Károli-csomag könyvkulcsa; a DT-F33j állapota.
