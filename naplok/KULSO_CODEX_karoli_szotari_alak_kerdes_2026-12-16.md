# Feladat a Codexnek — a Károli-szótövező hibás szótári alakjai: mérés, javítás, ellenőrzés (programozás, egymásra épülő csomag), 2026-12-16

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („adjuk egy feladatot a codexnek is, modelljavaslattal”, 2026-12-16). Alap: a nyitott `KAROLI-SZOTARI-ALAK` hibaok (`adat/hibaokok.tsv`). A szótövező a ragozott Károli-alakot nem a szótári alakra viszi: a tő ragot visel („ragadománynyal”), vagy a tőváltó -alom/-elem névszó ragos alakja marad szótári alaknak („fájdalmait” → „fájdalma”, helyesen „fájdalom”). A számláló a motívumszavakon 247 → 18; a teljes Károli-lexikonon a mérce 2 847 (a szerkesztő, 2026-12-13: „Igen, a teljes lexikon”; DT1170, N302). Ez a K54 pontossági kapun bukó módban ma HIBA lenne. A kimeneted **kódjavaslat diffként és mérés**; a repóba az orkesztrátor viszi be, független ellenőrzéssel.*

**Modell:**
- fő menet: `gpt-6.3-astra`, `effort=high`;
- a 4. lépés alágense: **`gpt-6-luna`**.

## Meglévő szkriptek — ezekre építs, ne írj újat helyettük

| szkript | mire | mit tilos |
|---|---|---|
| `python eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK` | a számláló, a motívumszavakon; a szabály: `ok_karoli_szotari_alak` | — |
| `eszkozok/szoto/hibrid.py` | a szótövező (C+K változat, DT-F94e) | a repóban nem módosítod |
| `eszkozok/szoto/szotari_alak_epit.py` | az `adat/szoto/karoli_szotari_alak.tsv` (66 824 alak) generátora | a repó táblájába nem írsz |
| `python eszkozok/szoto/teszt_hibrid_szotari_alak.py` | a szótövező tesztjei | — |
| `python eszkozok/teszt_folt_szamlalo.py` | a számláló tesztjei | — |
| `eszkozok/szoto/meres.py`, `meres_m2.py` | a szótövező pontosságmérése (az M2-minta) | — |

A tábla fejléce rögzíti a mért pontosságot és a keresési módot; olvasd el, mielőtt mérsz.

## Munkamód — kötelező

- Magyarul írsz: a megjegyzés, a docstring, a napló is.
- **A repóban egyetlen követett fájlt sem módosítasz.** A kódot és a táblát egy **repón kívüli másolatban** módosítod és generálod újra. A repóba csak az alább felsorolt új fájlok kerülnek, a `naplok/` alá.
- Nem commitolsz, nem pusholsz, ágat nem váltasz.
- A kódszabályok (a CI ellenőrzi őket):
  - minden `eszkozok/*.py` megtartja a `sys.stdout`/`sys.stderr.reconfigure(encoding='utf-8')` sort;
  - TSV: `split('\t')` / `'\t'.join()`, `csv` modul nélkül;
  - magyar szöveget tartalmazó kód fájlból fut, nem inline.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Kiinduló mérés, és a számláló kiterjesztése a teljes lexikonra

- Futtasd a számlálót a repón (csak olvas): várhatóan **18**.
- A teljes lexikonra ma **nincs megismételhető számláló**, csak egy egyszeri mérés (`naplok/F241_D20_team_jegyzetek/forras_jelentes.md`, 2 847). A másolatban adj a számlálóhoz egy kapcsolót (például `--teljes`), amely ugyanezt a szabályt a teljes `karoli_szotari_alak.tsv`-re futtatja. Mérd le az alapértéket.
- **Megállás:** ha a teljes lexikonon az eredmény több mint 10%-kal eltér a 2 847-től, itt állj meg, és írd le, miért. Lehet, hogy a szabály vagy a tábla azóta változott.

**Kimenet:** `naplok/KULSO_CODEX_karoli_1_alap_2026-12-16.tsv`: a teljes lexikon jelöltjei (`alak`, `szotari_alak`, `helyes_jelolt`, `minta`).

### 2. Osztályozás

A jelölteket sorold mintákba:
- `ragos_to`: a tő ragot visel;
- `alom_elem`: tőváltó -alom/-elem birtokos vagy ragos alakja;
- `mas_tovalto`: a többi tőváltó minta (vétek, barom, titok …; N315);
- `ragtalan_igeto`: hibás, de ragtalan igető;
- `alpozitiv`: a szótári alak helyes, a számláló téved;
- `egyeb`.

Mintánként a darabszám és 3 példa. Ha az `alpozitiv` aránya egy 50 elemű véletlen mintán 20% fölött van, előbb a számlálót szűkítsd (a 3. lépés előtt), és ezt külön jelöld.

### 3. Javítás a szótövezőben (a másolatban)

- A két legnagyobb mintára (várhatóan `alom_elem` és `ragos_to`) javítsd a `hibrid.py`-t.
- Új teszteket írj a `teszt_hibrid_szotari_alak.py`-ba, mintánként legalább 5 esetet, köztük azokat a képzett szavakat, amelyek **nem** változhatnak (hatalmas, irgalmaz, szerelmes, alkalmas, fejedelmi).
- A másolatban generáld újra a táblát a `szotari_alak_epit.py`-vel.
- Mérd újra: a számláló a motívumszavakon és a teljes lexikonon.

A hatás méréséhez a régi és az új tábla soronkénti összevetése kell:
- hány sor változott;
- ebből hányat javított a szándék szerint;
- **hány olyan sor változott, amely előtte nem volt jelölt** (lehetséges romlás).

**Megállás:** ha bármelyik meglévő teszt elbukik, vagy a lehetséges romlás több mint 1% a változott sorokon belül, ne keress kerülőutat: állj meg, és írd le.

**Kimenet:** `naplok/KULSO_CODEX_karoli_szotari_alak_2026-12-16.diff`: a kód, a tesztek és a számláló kapcsolója. A generált táblát **nem** teszed a diffbe, azt a bevitelkor a generátor állítja elő.

### 4. Független ellenőrzés (alágens: `gpt-6-luna`)

Egy alágensben, `gpt-6-luna`-val, egy **60 elemű véletlen mintát** ítéltess meg a változott sorokból: 40 szándékolt javítás és 20 a lehetséges romlások közül (ha kevesebb van, mind). Az alágens soronként a Károli-alakot és az új szótári alakot kapja, a régit és az indokot nem.
- Ítélet: `helyes` / `hibas` / `nem_eldontheto`, egymondatos indokkal.
- Az eredményt te veted össze a szándékkal.

**Kimenet:** `naplok/KULSO_CODEX_karoli_4_ellenorzes_2026-12-16.tsv`.

## Összesítő

`naplok/KULSO_CODEX_karoli_szotari_alak_2026-12-16.md`:
1. **Fejléc:** `KÜLSŐ VÉLEMÉNY (Codex, programozás) | modell=<tényleges> | effort=<szint> | alagens=<tényleges> | commit=<a repó HEAD-je> | ts=…`
2. **Kiinduló értékek:** motívumszavak 18? teljes lexikon 2 847?; ha eltér, miért.
3. **Osztályonként a darabszám** és 3–3 példa.
4. **A javítás hatása:**
   - a számláló előtte és utána, mindkét hatókörön;
   - változott sor, szándékolt javítás, lehetséges romlás;
   - a tesztek.
5. **Az alágens ítélete:**
   - helyes / hibás / nem eldönthető, külön a szándékoltakon és a lehetséges romlásokon;
   - a hibások listája.
6. **Ami marad,** és javaslat a következő mintára (`mas_tovalto`, `ragtalan_igeto`).
