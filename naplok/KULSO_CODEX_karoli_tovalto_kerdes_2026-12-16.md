# Feladat a Codexnek — a Károli-szótövező: a maradék tőváltók (vétek, barom, titok …), a számláló kiterjesztése és független ellenőrzés (folytatás; egymásra épülő csomag), 2026-12-16

*Kiadta: az F241 orkesztrátora, a szerkesztő szavára (a Codex javaslatát továbbítva: „Folytasd a maradék tőváltókkal (vétek, barom, titok), ugyanebben a munkamódban, a számláló kiterjesztésével és független ellenőrzéssel.”, 2026-12-16).*

*Előzmény:*
- *a feladat: `naplok/KULSO_CODEX_karoli_szotari_alak_kerdes_2026-12-16.md`;*
- *az eredmény: `naplok/KULSO_CODEX_karoli_szotari_alak_2026-12-16.md`. A `--teljes` mérésen 2 851 → 2 606. A `mas_tovalto` 68 jelöltjéből 27 javult, **41 maradt**. A luna-alágens a 41 vizsgált soron 0 hibát talált. Tesztek: 19/19 és 46/46;*
- *a diff: `naplok/KULSO_CODEX_karoli_szotari_alak_2026-12-16.diff`.*

*A kimeneted kódjavaslat diffként és mérés. A repóba az orkesztrátor viszi be, független ellenőrzéssel.*

**Modell:**
- fő menet: **`gpt-6-luna`**, `effort=high` (astra nem: a szerkesztő, 2026-12-16: „Soha nem fér bele az 5 órás keretbe.”);
- a 4. lépés alágense, a független második kéz: **`gpt-5.6-luna`**.

A fejlécbe a **tényleges, pontos** modellazonosító kerül. Az előző fejlécben „GPT-6 (Codex, pontos változat nem látható)” állt, és ez a proveniencia-sorba nem elég. Ha a kliens nem mutatja meg, írd azt, amit a `config.toml` vagy a futtatás paramétere megad, és jelöld, honnan vetted.

## Meglévő szkriptek és az előző kör

| mi | hol | megjegyzés |
|---|---|---|
| az előző kör kódja | `naplok/KULSO_CODEX_karoli_szotari_alak_2026-12-16.diff` | **a repón kívüli másolatban erre építs** (`git apply`), a mai HEAD-re |
| a számláló | `eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK [--teljes]` | a `--teljes` az előző kör kapcsolója |
| a szótövező | `eszkozok/szoto/hibrid.py` (CK) | a repóban nem módosítod |
| a tábla generátora | `eszkozok/szoto/szotari_alak_epit.py` | a repó táblájába nem írsz |
| tesztek | `eszkozok/szoto/teszt_hibrid_szotari_alak.py`, `eszkozok/teszt_folt_szamlalo.py` | |
| pontosságmérés | `eszkozok/szoto/meres.py` (a 4. független minta) | előtte és utána is fusson |
| az előző osztályozás | `naplok/KULSO_CODEX_karoli_1_alap_2026-12-16.tsv` | a `mas_tovalto` sorai innen |

## Munkamód — kötelező (változatlan)

- Magyarul írsz.
- A repóban egyetlen követett fájlt sem módosítasz. A repóba csak az alább felsorolt új fájlok kerülnek, a `naplok/` alá.
- Nem commitolsz, nem pusholsz, ágat nem váltasz.
- A kódszabályok:
  - UTF-8 `reconfigure`;
  - TSV `split('\t')`, `csv` modul nélkül;
  - magyar szöveget tartalmazó kód fájlból fut.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Alapállapot az előző diff után

A másolatban alkalmazd az előző diffet, és mérd:
- `--teljes`: várhatóan **2 606**;
- a tesztek;
- a `meres.py`: 81/113.

**Megállás:** ha bármelyik eltér, állj meg.

### 2. A tőváltó-családok felmérése és a számláló kiterjesztése

- A 41 megmaradt `mas_tovalto` jelöltet sorold tőváltó-családokba: `vétek`, `barom`, `titok`, `féreg`, `marok`, `bokor`, `torok` …, és amit még találsz. Ide tartozik a hangkiesés (bokor → bokrot), a hangzóhosszúság-váltás és az egyéb tőváltás.
- **A számláló ma csak az -alom/-elem családot keresi célzottan** (N315). A másolatban terjeszd ki a célzott keresést a megtalált családokra, **attesztált párral**: ugyanúgy, mint az -alom/-elem-nél, a szótári alak a Károli-lexikonban vagy a hibrid `TOVALTO` alakjai között álljon. Így a számláló a 41-en túli, eddig nem látott eseteket is megtalálja.
- Mérd újra: hány új jelölt jön elő a kiterjesztéssel. Ellenőrizd egy 30 elemű mintán, hogy valódiak-e.

**Megállás:** ha a kiterjesztés új jelöltjeinek több mint 20%-a álpozitív, szűkíts, mielőtt továbblépsz.

**Kimenet:** `naplok/KULSO_CODEX_karoli_tovalto_1_csaladok_2026-12-16.tsv` (`alak`, `szotari_alak`, `helyes_jelolt`, `csalad`, `forras`, ahol `forras`: `elozo_41` vagy `kiterjesztes`).

### 3. Javítás a szótövezőben

- A családokra a `hibrid.py`-ben. A tesztekbe családonként legalább 3 eset kerül, és azok a szavak is, amelyek **nem** változhatnak (például a tőváltás nélküli homonimák).
- Generáld újra a táblát, és vesd össze soronként az **1. lépés** táblájával: hány sor változott, ebből hány szándékolt javítás, és **hány lehetséges romlás** (előtte nem volt jelölt).
- Mérd újra: `--teljes`, motívumszavak, `meres.py`, tesztek.

**Megállás:** ha egy teszt elbukik, a `meres.py` romlik, vagy a lehetséges romlás 1% fölött van a változott sorokon belül, állj meg.

**Kimenet:** `naplok/KULSO_CODEX_karoli_tovalto_2026-12-16.diff`. Ez **az előző diff utáni** különbség, vagyis csak az új rész, hogy a két kör külön ellenőrizhető legyen.

### 4. Független ellenőrzés (alágens: `gpt-5.6-luna`)

Mint az előző körben:
- **a minta:** 40 szándékolt javítás és az összes lehetséges romlás (legfeljebb 20), az alakpárokkal, a régi alak és az indok nélkül;
- **az ítélet:** `helyes` / `hibas` / `nem_eldontheto`;
- **újdonság:** a mintába kerüljön 10 sor a 2. lépés kiterjesztésével talált, eddig nem látott jelöltek közül is.

**Kimenet:** `naplok/KULSO_CODEX_karoli_tovalto_4_ellenorzes_2026-12-16.tsv`.

## Összesítő

`naplok/KULSO_CODEX_karoli_tovalto_2026-12-16.md`, az előző összesítő szerkezetében:
1. **Fejléc**, pontos modellnévvel.
2. **Az alapállapot.**
3. **A családok:** darabszám és példák; a kiterjesztés új jelöltjei és az álpozitív-arány.
4. **A javítás hatása:** a számláló előtte és utána, a változott sorok, a lehetséges romlások, a tesztek, a `meres.py`.
5. **Az alágens ítélete** csoportonként.
6. **Ami marad:** `ragtalan_igeto` (9), `egyeb` (11), és a nagy `ragos_to` maradék (2 326). A következő lépésre javaslat, számmal.
