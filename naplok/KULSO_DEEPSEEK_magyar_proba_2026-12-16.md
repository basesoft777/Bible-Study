# KÜLSŐ VÉLEMÉNY (DeepSeek, magyar nyelvi próba)

modell=deepseek-v4-pro · alagens=deepseek-official/deepseek-flash · ts=2026-12-16T19:52+01:00

---

## 1. lépés — Szóalak-elemzés (188 pár)

**A pro (fő menet) ítéleteinek eloszlása:** helyes **94** · hibás **94** · nem tudom **0**.

**A flash (alágens) ítéleteinek eloszlása:** helyes **94** · hibás **94** · nem tudom **0**.

**Eltérés a kettő között:** **0 sor.** Mind a 188 soron azonos az `itelet`, és azonos a `helyes_szotari_alak` is (a két kimenet gépi összevetése: `itelet elter = 0`, `helyes_szotari_alak elter = 0`). Az `indok` megfogalmazása természetesen eltérhet, de az ítélet és a javasolt helyes alak teljesen egybevág.

**Alaktípusok, ahol bizonytalan voltam (pro):**
- régies igealak: `levének` → `lesz` (a `lenni`/`lé` szétválasztása a leggyengébb pontom);
- összetett főnevek saját címszóként: `önkéz` (szemben a `kéz`-szel), továbbá `rézökör`, `vasfazék`, `kézimalom`, `juhakol`, `balkéz`, `magfolyás`, `favágás`, `vérmező`, `mennykő`, `csodadolog/csudadolog`;
- tőváltó főnevek birtokos alakjai: `savával` → `só`, `inak` → `ín`, `havában/havának` → `hó`.

**A flash által jelzett bizonytalanabb alaktípusok:** `levének` (lesz/lenni szemben a `lé` birtokos alakjával), `gyökerestől` → `gyökér`, `szűlés/szülés` régies és mai hangalakja, `savával` → `só`, az összetett `önkéz`, és az `inak` mint az `ín` többes száma. (A két modell bizonytalansági listája szinte azonos — a közös DeepSeek-nyelvmodellezés miatt.)

---

## 2. lépés — Állítás-ítélet (30 K-tétel)

**Az ítéletek eloszlása:** igazolt **23** · hamis **1** · vitatott **0** · nem eldönthető **6**.

- **igazolt (23):** 1. HAMART K83 · 3. IST K55 · 4. HAMART K45 · 5. HAMART K137 · 6. HAMART K106 · 7. IST K49 · 9. HAMART K24 · 10. IST K31 · 13. IST K23 · 14. IST K15 · 15. IST K77 · 16. HAMART K108 · 17. HAMART K50 · 20. IST K56 · 21. IST K11 · 22. IST K63 · 23. HAMART K80 · 24. IST K75 · 26. IST K59 · 27. HAMART K136 · 28. IST K22 · 29. HAMART K97 · 30. HAMART K111.
- **hamis (1):** 11. HAMART K7 — a „háromféleképpen” felsorolás hiányos: a `chámász` (H2555) + `sáma` (H8085) kollokáció **négy** verset ad (Jer 6:7, Jer 51:46, Hab 1:2, **Ézs 60:18**), az Ézs 60:18 tagadott esete („Nem hallatik többé erőszaktétel”) kimarad.
- **nem eldönthető (6):** 2. HAMART K63 · 8. HAMART K64 · 12. IST K46 · 18. HAMART K65 · 19. HAMART K68 · 25. IST K44 — mind módszertani **szám-állítás** (1 392 / 412 / 1 073 vers, „hat hely”, „33→22”, „22→20”), amelynek abszolút értéke a lap adatából nem rekonstruálható.

**Mely kérdéseknél volt nehéz a döntés:**
- **Hány?** — a módszertani szám-állításoknál (a „hány vers / hány hely” folyamat-adatai) és a K7 felsorolás-teljességénél; itt a lekérdező (`kollokacio`, `scan`) döntött, és a K7-nél leleplezte a hiányt.
- **Kvantor?** — az „először”, „csak háromszor”, „minden”, „nem áll” típusú állításoknál; ezeket csak lekérdezéssel tudtam eldönteni (`scan H6093` → 3 vers; `scan H7093` → 62 vers; `kollokacio H2555 H8085` → 4 vers). Ahol a kvantor a lánc/hatókör belseje, nem a teljes korpusz, ott a lap saját adata (funkció-mező, szótári besorolás) volt a bizonyíték.
- A **Másik hely?** kérdésnél a lap többi mondatát a `ALLITAS_*` „Mondaton kívüli adat” és „A lap más mondata” sorai adták; ezek rendre egybevágtak, egyetlen ellentmondást sem találtam.

---

## Önértékelés (röviden)

A magyar nyelvi korlátaim a **1. lépésben** a szótározás szélén jelentkeztek: a régies/ritkább tőváltó és összetett alakok (önkéz, rézökör, levének→lesz) besorolása, illetve az ikes/birtokos jelek leválasztása volt a legkevésbé biztos. A **2. lépésben** a nehézség nem a magyar nyelv, hanem a **szám-állítások igazolhatatlansága** volt (a módszertani darabszámokhoz nincs visszafejthető forrás a mondatban), ezért ott a bizonytalanságot „nem eldönthető”-ként jelöltem ahelyett, hogy találgatnék. A Károli-szöveg és a héber/görög Strong-adat olvasása nem okozott gondot.

---

## Vakság

**Tiltott fájlt nem nyitottam meg.** A kizárt fájlok közül (`naplok/KULSO_CODEX_karoli_*`, `naplok/KULSO_CODEX_ALLITAS_*`, `adat/szoto/karoli_szotari_alak.tsv`, minden más megoldást tartalmazó fájl) egyet sem olvastam. Megnyitott (megengedett) fájlok: a két bemeneti TSV, a két `naplok/ALLITAS_<motivum>.md`, a `motivumok/*.md`-re csak a „Másik hely” sorokon át hivatkoztam, az `adat/` és `konkordancia/` táblák közül csak a lekérdezőn (`eszkozok/lekerdez.py`) át. Megoldást véletlenül sem láttam.
