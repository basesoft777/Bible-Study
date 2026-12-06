# F267 — átadó jegyzet (kontextus-csere, 2026-12-06)

*A brief `szerkeszto_szava` mezője szó szerint (DT952):* „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat”

## Hol tart

- Ág: `claude/f267-z19-friss-olvaso` (worktree: `.claude/worktrees/f267-z19-friss-olvaso-0d8130`).
- Commitok: f54ee218 (fejléc: `allapot: fut`), 407ed69e (az olvasói lista lezárva a kapuk előtt), ac55815c (hibafajták, jelentés), 476a96e9 (a main befésülve), f0d55821 (a 21 külső ítélet adat-összevetése).
- **Kész:** a mérés és a jelentés (`naplok/F267_jelentes.md`), `naplok/F267_hibafajtak.tsv`, `naplok/F267_olvasoi_talalatok.tsv`.
  - Mért lelet: 306 hely, 136 fajta; S1 83 hely (48 fajta); a kapu 8/136 fajtát fog; 95/176 kapuzaj; a külső ítéletekből 8/21 maradt.
- **Két integrátori döntés már bent van a jelentésben:**
  - az olvasott lap a mai generátor kimenete (`~/.pardes/f267_gyors/lexikon`), nem a main `lexikon/`-ja;
  - a külső ítéletek adat-összevetése.

## Ami hátravan (a `/kovetkezo` 9–10. lépése)

1. **Teljes push előtti kapu** a fejre: `python eszkozok/push_elott.py --pr-cim "F267: a három próbalap friss átolvasása, hibafajták súlyosság szerint (241 Z19)"`.
   - A korábbi futás a 476a96e9-en indult; az f0d55821 után `--reszleges` elég.
   - Push csak 0 HIBA-val, utána draft PR a main-be.
2. **Szint `teljes`, 2 kör** (`feladatok.py szint 267`):
   - előbb `/code-review high` a PR-on; minden lelet javítva vagy egy sor indokkal elvetve, a jelentésbe „Code-review” szakasz az ellenőri elé;
   - utána a `fuggetlen-ellenor` (bemenet: a brief, `base..head`, a szint, a CI-jelentés a fejre). A válasza változatlanul a jelentésbe kerül, „Független ellenőrzés — 1. ellenőrzés” szakaszként, külön commitban.
3. **Zárás:**
   - a brief fejlécében `allapot: lezarva`, `pr`, `lezarva_osszegzes`;
   - a `kovetkezo` maradjon: „Te: az integrátor a sorolást a lapon szúrópróbával nézi, és ebből ütemezi a Z20 hibafajtáit”;
   - a jelentés „Zárás” szakaszába a PR száma és a CI-állapot (commit sha-val).

## Tudnivaló

- A szkriptek a scratchpadben vannak, nem a repóban:
  - `bont.py`, `egyesit.py`, `osztalyoz.py`, `kulso_itelet.py`, `kapu_join.py`, `hibafajtak.py`, `md_tabla.py`;
  - a kapu-TSV: `kapu.tsv`, `kapu_itelet.tsv`.

  A jelentés 1. szakasza leírja a szabályaikat. Újrafuttatás nem kell.
- A jelentés 1. F szakasza egy talált hibát a szerkesztőre bíz: a repó BDB-adatának könyvfeloldását (H0056 „1 Samuel 3:26”, H7843 „Prov 57:1”, H5771 „16:10”). Ez nem ennek az ágnak a javítása.
- Nincs változás a `lexikon/`, `eszkozok/`, `adat/` alatt.

**Frissítés (2026-12-06, DT1070):** az integrátor döntése szerint a lezárást ez a session viszi végig (teljes kapu, PR, független ellenőrzés, zárás); a `/code-review` elmarad, mert nincs kód a diffben. Az átadó jegyzet csak tartalék.
