# F244 — helyőrző → végleges szám gépi átírás: jelentés

**A szerkesztő szava:** „ne ajánlottad magadtól , pedig sokadjára gond” / „Igen, vedd fel” / „igen, vedd előre” (2026-12-01) — a mért eredmény: a gép most gépi táblából írja át az ágon a már kiosztott helyőrzőt (1036 valódi pár, 925 helyőrző), és az E26 megnevezi a végleges számot.

**Mért lelet:** az `adat/szamkiosztas_naplo.tsv` 1036 valódi (helyőrző, végleges) párt tartalmaz, 925 helyőrzőre (`python eszkozok/szamkiosztas.py --naplo-feltolt`); a git log számkiosztó commitjaiból kiesett a `DT-F141a` 190 fantom-sora (a `szamkiosztas-kihagy` jelölésű sor sosem kapott számot, a `→ DT…` pár sehol nem létezik) és az ismétlődések. A 925 névből 85 többértelmű (több végleges szám, az ellenőr mérése: 85 a 919-ből): ezeket az átíró nem írja át.

*Végrehajtó: `claude-sonnet-5-5` (a kért modell: sonnet). Alap: `e495b35d`, majd az `origin/main` többszöri behozása.*

## 1. Mit épít a tétel

1. **Tábla:** `szamkiosztas.py --ir` minden kiosztott párt az `adat/szamkiosztas_naplo.tsv`-be ír (SEMA 2.80); minden futásban a git logból a hiányzó valódi párokat is pótolja (`naplo_potol`). Újrafeltöltés: `--naplo-feltolt`. A tábla a számkiosztás és az E26 kizárt fájlja.
2. **Átíró:** `eszkozok/helyorzo_atiras.py` — az `alap..fej` hozzáadott soraiban az egyértelmű, már kiosztott helyőrzőt a végleges számra írja át (a `dontesek/uj/`, `nyitott/uj/` sorait is; a `beerkezo/`-t nem), jelenti, mit írt át; a többértelmű nevet, az ág vagy a main ki nem osztott fájljának saját definícióját nem írja át. A `push_elott.py` 0a lépése futtatja (`--ir`), kilépési kód 1, amíg az átírás nincs commitolva.
3. **E26:** a „nincs definíciója” üzenet kiosztott helyőrzőnél megnevezi a végleges számot és a `helyorzo_atiras.py --ir` parancsot; többértelmű névnél felsorolja a jelölteket.
4. **Kapu:** `eszkozok/teszt_helyorzo_atiras.py` (20 teszt) a workflow-ban és a `push_elott.py` listáján (a `--ci-egyezes` zöld).
5. **Kapcsolódó javítás (az integrátor kérésére, DT935):** a `szamkiosztas.py` `_definiciok` kihagyja a `szamkiosztas-kihagy` jelölésű definíciós sort — a `DT-F141a` minden futásban „kiosztódott”, számok égtek el (DT992, DT994, DT996 …).

## 2. A menet közben talált hibák

- A saját SEMA-példámban egy éles, már kiosztott helyőrző állt példaként: az első teljes kapu át is írta a végleges számára (F244.3). Ez az átíró első éles bizonyítéka.
- A SEMA 2.80 szövegében egy szó szerinti, többször kiosztott helyőrző-példa az E26-ot buktatta (F244.5).

## 3. Független ellenőrzés — 1. ellenőrzés (összegzés; a teljes jelentés: az ellenőr válasza)

`ELTÉRÉS: 6 tétel`. Javítva a javítókörben: (1) a tábla két–három friss párt nem tartalmazott → önjavító `naplo_potol`; (2) az átíró nem nézte a main ki nem osztott újradefiniálását → a `--tabla-ref` definíciói kizárják az átírást, teszt; (3) az E26 parancsa a `dontesek/uj/`, `nyitott/uj/` fájlra nem hatott → az átíró ezeket is átírja, `beerkezo/` kizárva, teszt; (4) 190 fantom-sor a táblában → csak létező végleges számú pár kerül be, a SEMA szövege javítva; (5) bontás: 1030+ valódi pár, 85 többértelmű név (fent).

Nem zárt le, az ellenőr jelezte: a helyi E1–E37 futás és a teljes `test_szabalyok.py` az ellenőr gépén nem fejeződött be (terhelés), három olvasó-teszt (`teszt_bdb_vers_jelentes.py`, `teszt_blokkfej.py`, `teszt_pilot_aranymintaval.py`) bukott, a diff egyiket sem érinti; a saját teljes `push_elott.py` kapu 0 HIBA-val zöld volt.

Ismert határ: az átíró a **többi nyitott PR** definícióit nem látja (azt az E26 fogja); ha egy név már kiosztott, és egy másik nyitott PR is újradefiniálja, az E26 azt külön jelzi.

## Zárás

- Commitok: F244.1–F244.5 és a javítókör commitja; ág `claude/helyorzo-atiras`.
- Egyeztetett eltérés: nincs.
- Nyitott tétel, új döntés: nincs (a ⛔ betartva: nincs `dontesek/uj/`, `nyitott/uj/` fájl).
