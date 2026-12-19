# Feladat a Codexnek — a Károli-szótövező: a ragos tő maradéka (kb. 2 300 jelölt), családonként, mérve és ellenőrizve (egymásra épülő csomag), 2026-12-16

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („adjunk új feladatot a codexnek”, 2026-12-16). A `KAROLI-SZOTARI-ALAK` hibaok harmadik köre.*

*Előzmények:*
- *1. kör (-alom/-elem, -ás/-és, -ság/-ség ragos tövek): `naplok/KULSO_CODEX_karoli_szotari_alak_2026-12-16.md` és `.diff`;*
- *2. kör (55 tőváltócsalád, kiterjesztett számláló): `naplok/KULSO_CODEX_karoli_tovalto_2026-12-16.md` és `.diff`. Eredmény: a bővített számláló 2 973 → 2 565, 3 lehetséges romlás (0,73%), vak ellenőrzés 53/53, tesztek 25/25 és 47/47.*

*A maradék zöme a `ragos_to` osztály: a szótári alakon rag maradt (utazásban, szakgatásnak …). A kimeneted kódjavaslat diffként és mérés. A repóba az orkesztrátor viszi be, független ellenőrzéssel.*

**Modell:**
- fő menet: **`gpt-6-luna`**;
- a 4. lépés alágense, a független második kéz: **`gpt-5.6-luna`**.

**Astrát ne használj** (a szerkesztő: „Soha nem fér bele az 5 órás keretbe.”). A fejlécbe a tényleges modell kerül, a forrás megjelölésével.

## Meglévő szkriptek és az előző körök

| mi | hol | megjegyzés |
|---|---|---|
| az előző két kör kódja | `naplok/KULSO_CODEX_karoli_szotari_alak_2026-12-16.diff`, majd `naplok/KULSO_CODEX_karoli_tovalto_2026-12-16.diff` | **a repón kívüli másolatban ebben a sorrendben alkalmazd** a mai HEAD-re; a `_v1` változatokat ne |
| a számláló | `eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK [--teljes]` | |
| a szótövező | `eszkozok/szoto/hibrid.py` (CK) | a repóban nem módosítod |
| a tábla generátora | `eszkozok/szoto/szotari_alak_epit.py` | a repó táblájába nem írsz |
| tesztek | `eszkozok/szoto/teszt_hibrid_szotari_alak.py`, `eszkozok/teszt_folt_szamlalo.py` | |
| pontosságmérés | `eszkozok/szoto/meres.py` | előtte és utána |
| az első kör osztályozása | `naplok/KULSO_CODEX_karoli_1_alap_2026-12-16.tsv` | a `ragos_to` és az `alpozitiv` sorok kiindulásnak |

## Munkamód — kötelező (változatlan)

- Magyarul írsz.
- A repóban egyetlen követett fájlt sem módosítasz. A repóba csak az alább felsorolt új fájlok kerülnek, a `naplok/` alá. Ideiglenes mappa csak a repón kívül.
- Nem commitolsz, nem pusholsz, ágat nem váltasz.
- A kódszabályok:
  - UTF-8 `reconfigure`;
  - TSV `split('\t')`, `csv` modul nélkül;
  - magyar szöveget tartalmazó kód fájlból fut.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Alapállapot a két diff után

Mérd:
- `--teljes`: várhatóan **2 565**;
- a tesztek: 25/25 és 47/47;
- `meres.py`: 81/113.

**Megállás:** ha bármelyik eltér, állj meg.

### 2. A ragos-tő maradék családokba sorolása

A mai jelölteket a **tő típusa és a rag** szerint sorold családokba. Például:
- hosszú magánhangzó rövidülése (kéz–kezet, víz–vizet);
- v-tövek (ló–lovat, tő–tövet);
- hangkivető tövek, ha az előző kör nem fedte le;
- képzett főnevek és melléknevek (-ság/-ség és -ás/-és kivételével, azok kész);
- tulajdonnevek;
- régies esetragok (-nál/-nél, -ért, -vé/-vá stb.);
- **és az álpozitívok** (a szótári alak helyes, a számláló téved).

Családonként: a darabszám és 3 példa. Egy 50 elemű véletlen mintán mérd az álpozitív-arányt (`random.Random(20261216)`).

**Megállás:** ha az álpozitív-arány 20% fölött van, **előbb a számlálót szűkítsd** (attesztált párral, mint az előző körben), és csak utána javíts.

**Kimenet:** `naplok/KULSO_CODEX_karoli_ragos_1_csaladok_2026-12-16.tsv` (`alak`, `szotari_alak`, `helyes_jelolt`, `csalad`, `minta`).

### 3. Javítás a legnagyobb családokra

- A szótövezőben javítsd a **három legnagyobb** valódi családot.
- Családonként legalább 5 teszt, köztük azok a szavak is, amelyek **nem** változhatnak.
- Generáld újra a táblát, és vesd össze soronként az 1. lépés táblájával: változott sorok, szándékolt javítások, lehetséges romlások.
- Mérd újra: `--teljes`, motívumszavak, `meres.py`, tesztek.

**Megállás:**
- ha egy teszt elbukik, vagy a `meres.py` romlik, állj meg;
- ha a lehetséges romlás a változott sorokon belül 1% fölött van, állj meg;
- ha egy család javítása túl sok romlást hoz, azt a családot **hagyd ki**, és indokold. A többi mehet.

**Kimenet:** `naplok/KULSO_CODEX_karoli_ragos_2026-12-16.diff`. Ez **a második diff utáni** különbség, csak az új rész.

### 4. Független ellenőrzés (alágens: `gpt-5.6-luna`)

**A minta:**
- 50 szándékolt javítás, a családok arányában;
- az összes lehetséges romlás, legfeljebb 20;
- 10 sor a 2. lépésben álpozitívnak sorolt jelöltekből, hogy valóban helyes-e a régi alak.

Az alágens csak az alakpárt kapja, a régi alakot és az indokot nem. Ítélete: `helyes` / `hibas` / `nem_eldontheto`.

**Kimenet:** `naplok/KULSO_CODEX_karoli_ragos_4_ellenorzes_2026-12-16.tsv`.

## Összesítő

`naplok/KULSO_CODEX_karoli_ragos_2026-12-16.md`, az előző összesítők szerkezetében:
1. **Fejléc** a tényleges modellel és forrással.
2. **Az alapállapot.**
3. **A családok:** darabszám és példák; az álpozitív-arány, és ha szűkítettél, a számláló előtte és utána.
4. **A javítás hatása:** a számláló előtte és utána, mindkét hatókörön; változott sorok, szándékolt javítások, lehetséges romlások; tesztek; `meres.py`; a kihagyott családok indokkal.
5. **Az alágens ítélete** csoportonként.
6. **Ami marad,** számmal, és javaslat a következő körre: a kisebb családok, a 9 ragtalan igető és a 11 egyéb.
