# 218c Z12 — mérés a TEREMT-001-en a PR3 után (2026-12-01)

> **Javítva (az integrátor, F241 D53, 2026-12-01):** a Z13 felmérése szerint a minta-alapú „megszűnt” közül 6 tétel átfogalmazva él a lapon (O10, O47, O48, O71, O73, O112). A hibaszám ezért: a 112-ből **legfeljebb 50 megszűnt, legalább 33 maradt, 29 nem mért**. A nyers tábla `modszer` oszlopa jelöli, minta adta az eredményt (`minta`), vagy nem mért (`nem_mert`); a Z13 utáni mérésen kézi lapellenőrzés is jön; a `z13_felmeres` oszlop a 6 átfogalmazott tételt.

*Író: `claude-opus-5-5` (kért: Opus), a 218c generátor-gazda 6. utódja. Proveniencia: `scope=TEREMT-001 lexikon2, a PR3 ága 8edcee1f (main ccb80790 + PR3), kerülő nélkül | forras=KULSO_ATNEZES/meres.py másolata (--alap nélkül, kimenet a scratchpadbe), meres_ellenorzott.tsv (83), TEREMT001_generatorhibak_mechanizmus.tsv (112), 218c_meres_gy1/meres_218c_gy1_tetelenkent.tsv | ts=2026-12-01`.*

**Lelet: a 83 ellenőrzött tételből 56 szűnt meg, 27 maradt meg (az 1. gyökér + D32–D36 utáni mérésen 43/40). A 112-ből további 13 kézi, 15 nem ellenőrzött mintájú, 1 hibás mintájú. Visszatérő tétel nincs.**

- Nyers tábla (112 sor): `naplok/F241_Z12_TEREMT001_nyers.tsv`. Oszlopok: tétel, mechanizmus, generátor-rész, az 1. gyökér utáni lap eredménye (`gy1_uj_lap`, a #899 első mérése), a mostani eredmény és darabszám, rövid leírás. **A hibaszámot az integrátor számolja.**
- Mechanizmusonként (megszűnt / megmaradt / kézi / nem ellenőrzött / hibás minta):
  - M-ADAT-ÁTVITEL 3 / 0 / 1 / 0 / 0
  - M-BELSŐSZÓ 15 / 9 / 4 / 2 / 0
  - M-HOZZÁRENDELÉS 0 / 2 / 0 / 0 / 0
  - M-KÉSZÍTŐI-MONDAT 6 / 1 / 0 / 0 / 0
  - M-KÉTFORRÁS 3 / 3 / 1 / 5 / 1
  - M-NYERS 10 / 1 / 0 / 2 / 0
  - M-RÁRAKÓDÁS 7 / 8 / 4 / 2 / 0
  - M-RÖGZÍTETT-UTALÁS 2 / 2 / 0 / 0 / 0
  - M-SABLON-ILLESZTÉS 10 / 1 / 3 / 4 / 0
- A PR3 négy tétele (O22, O23, O97 — M-ADAT-ÁTVITEL; O106 — M-NYERS) megszűnt.
- Megmaradt (27): O2 O3 O12 O14 O25 O28 O29 O31 O33 O35 O37 O41 O49 O53 O57 O78 O82 O86 O90 O100 O101 O104 O110 O113 O115 O117 O119. Ebből a 2. gyökérbe (Z13: M-RÁRAKÓDÁS + M-KÉTFORRÁS) 11: O12 O25 O28 O31 O41 O49 O53 O57 O100 O104 O115.
- Ismert mérőminta-jelölések (Z4, utána): O90, O119, O101 (d); O35 is a Z4-listán.
- A 0. kapu (visszaesés-kapu kategóriái) ebben a mérésben nem futott.
