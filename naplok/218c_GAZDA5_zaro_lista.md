# 218c generátor-gazda 5 — a záró lista (élő jegyzet)

*Író: `claude-opus-5-5`, a 218c generátor-gazda 5. utódja (session local_b079e0e6…). Indult: 2026-12-01.*

**Sorrend (D52; integrátori döntés, local_7929dfd6, 2026-12-01, a szerkesztő „Igen, utána” szava alapján):**
#820 → PR3 → Z12 → Z13 → Z2, Z8 (+ Z9, ha a rövid mérés generátorlogikát mutat) → **ANTROP-001 próbalap** → a „utána” tételek.
A szerkesztő mai szava a menetről: „Igen álljon le, de a felméréseket látni akarom” — a próbalapig csak a generátor fut, a gép sorában elsőbbséggel.

| # | tétel | honnan | próbalaphoz | indok | állapot |
|---|---|---|---|---|---|
| Z12 | mérés a TEREMT-001-en mechanizmusonként a PR3 után: a 112 tételből mennyi maradt; nyers tábla az integrátornak (a hibaszámot ő számolja) | integrátor, local_7929dfd6, 2026-12-01 | **előtte** | az integrátor sorrendje | nyitott |
| Z13 | 2. gyökér, egy PR: egy mennyiség, egy hely (M-RÁRAKÓDÁS 21 + M-KÉTFORRÁS 13 = 34 tétel; `UTEMTERV_generator_gyokerjavitas_2026-11-28.md` 3. pont); az 1. gyökér mérésén 8 megszűnt, 13 maradt, 13 nem mérhető (`naplok/F241_gyoker1_meres.md` 11. sor; D30) | integrátor, local_7929dfd6, 2026-12-01 | **előtte** | az integrátor sorrendje | nyitott |
| Z2 | HAMART-001 (MINTA 0→1, MI_HANG 0→2) és ISTENTISZT-001 (ANGOL_SOR 1→2) regressziója, tételenként mérve; generátorhiba a generátorban javul | D44 | **előtte** | generátorhiba az ANTROP-001-en is megjelenne | nyitott |
| Z8 | `MASUTT_IS` (`eszkozok/lapgen/szamitas/szotari_gerinc.py`): „a BDB a helyet az 1. is idézi” — a „szakaszban” hiányzik | a #820 B19-mérése | **előtte** | generátormondat, minden lapon, ahol a BDB több pontban idéz | nyitott |
| Z9 | O82: a TEREMT-001 lapján a πόντος hamis „Pontosz” feloldása (az 1. gyökér mérésén „megmaradt”) | integrátor, local_535ed8af, 2026-12-01 (a BDB–Thayer vonal B-listájáról) | **előtte, ha generátorlogika**; különben utána | rövid méréssel dől el; az eredmény egy sorban az integrátornak | nyitott |
| Z1 | HAMART-001 „(TEREMT-002)” B76 olvasói alak (a szöveg jóváhagyásra az integrátorhoz) | D44 | utána | egy másik lap adatsora | nyitott |
| Z3 | a visszaesés-kapu fajta-térképe (B), ha visszatér | D44 | utána | kapu, nem laptartalom | nyitott |
| Z4 | mérőminták: O35, O90, O119, O101 | D44 | utána | a mérőt érinti, a lapot nem | nyitott |
| Z5 | elavult lapgen-tesztek (hn16 stb., ~29) | D44 | utána | teszt, nem laptartalom | nyitott |
| Z6 | a szünettábla (B14, B16, B66, B68) | D44 | utána | a hash-őr bemenete | nyitott |
| Z7 | teljes kapu | D44 | utána | minden PR előtt úgyis fut; a záró futás a végén | nyitott |
| Z10 | D48: 1. visszaesés-kapu push előtt, 2. lapgen-tesztsor (nincs új bukás), 3. ismeretlen kódérték = BUKÁS, 5. sablonkulcsra hivatkozó kapuk — kis PR-ok | D48 (ütemezését a D52 felülírja) | utána | kapu, nem laptartalom | nyitott |
| Z11 | D51 feltétele: ha a #243 a `sablonok/KESZ_LAP_KOVETELMENY.md`-t a TEREMT-001 kiadása előtt átírja, a kiadás előtt újragenerálás | D51 | utána | a TEREMT-001 kiadására vonatkozik | nyitott |

Utána: az ANTROP-001 próbalap, javítás nélkül, munka módban (D40, D44).
