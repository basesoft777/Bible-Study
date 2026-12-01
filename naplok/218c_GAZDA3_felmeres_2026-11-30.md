# 218c generátor-gazda (3. utód) — felmérés, 2026-11-30

*Író: `claude-opus-5-5`, session local_6c1ed2f6 (worktree `practical-greider-a2c6e9`, ág `claude/218c-lista-nevelo`, alap origin/main 0a7440f8). Mérőlap: az előd `teremt2` lapja (`C:\Users\bases\AppData\Local\Temp\claude\07259993e15cb6a3\52ff6a9e-48ac-4f0c-80ba-bb4c4b7b039d\scratchpad\teremt2\lexikon\TEREMT-001_TUDOMANYOS.md`).*

## 1. LISTA_NEVELO 1 → 3 (döntésre vár, az integrátornál)
- Régi lap 1 találata: Kolofon „a lap elején áll (…)” — az új lapon megszűnt.
- Új lap 3 találata: 2.1 tábla, Jelentés-cella, 1Móz 1:2 / Zsolt 104:6 / Péld 8:27: „az ősóceán, mélység a héber kozmogóniában · 3”.
- Forrás: `adat/bdb_szakasz_hu.tsv:35471` (H8415, 3. szakasz) → `szotari_glossza.olvasoi_glossza` → `bemenet/gerinc.py:szakasz_glossza` (B18 forrásszöveg) → `szotari_gerinc.py` GLOSSZA, IDÉZET-fajta. A D16 (c) szerint mentes; a `visszaeses_kapu.py` fajta-térkép nélkül méri.
- A régi lap itt „örvény · 5”-öt írt: téves (a BDB 3. pontja név szerint 1Móz 1:2, Péld 8:27, Zsolt 104:6).
- Hatókör: 20 962 BDB-glosszából 839 kezdődik „a/az”-zal (szkript: `…\9869c5b650e7ad99\…\scratchpad\nevelo_glossza.py`).
- Javaslat: (A) elfogadási sor; (B) a kapu D16 (c)-vel; (C) cellakezdő alak névelő nélkül.

## 2. A 3. gyökér maradéka a mért lapon (15 megmaradt; O79 megszűnt; O56 kézi; O77, O105 nincs ellenőrzött minta)
| csoport | tételek | hol | forrás |
|---|---|---|---|
| teljes szótári szöveg nyersen | O62 O63 O64 O65 (Thayer G0012), O78 O80 O81 (BDB H8415) | 4.2 szótári kártya | a magyar fordítás (`forditasok.tsv`, B17/B20) |
| angol cím „magyar fordítása itt még nem szerepel” | O68 | 4.3, 4.4 | translationWords / UBS |
| adatmező belső szövege | O22, O23 (elutasítási ok, Jób 42:8 indoklás), O97 (jelölt „Mért: …”) | 3., 8. szakasz | `elutasitasi_okok.tsv`, kizárási adat, `jeloltek.tsv` |
| görög tokenalak írásjellel | O40 („ἄβυσσον;”, „ἀβύσσου·”) | 2.1 tábla | TAGNT-alak |
| tanú-műcím angolul | O106 („Homily 10, on Psalm 76”) | Ókori értelmezők | visszhang-tanúk |
| hozzárendelés | O35 („örvény · 5”, Zsolt 71:20), O82 (πόντος → Pontosz, N-F240a) | 2.1, 5. | BDB-hozzárendelés, LXX |
