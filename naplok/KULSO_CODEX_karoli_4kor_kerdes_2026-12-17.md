# Feladat a Codexnek — a Károli-szótövező 4. köre: -ban/-ben, -val/-vel családok és az álpozitívok kizárása a számlálóból (egymásra épülő csomag), 2026-12-17

**Csak ezt a feladatfájlt hajtsd végre; más kérdésfájlt ne kezdj el.**

*Kiadta: az F241 orkesztrátora, a szerkesztő szavára („mehet”, 2026-12-17). A `KAROLI-SZOTARI-ALAK` hibaok negyedik köre.*

*Előzmények, ebben a sorrendben épülnek egymásra:*
1. *`naplok/KULSO_CODEX_karoli_szotari_alak_2026-12-16.diff` (1. kör);*
2. *`naplok/KULSO_CODEX_karoli_tovalto_2026-12-16.diff` (2. kör);*
3. *`naplok/KULSO_CODEX_karoli_ragos_2026-12-16.diff` (3. kör). Összesítője: `naplok/KULSO_CODEX_karoli_ragos_2026-12-16.md`; a számláló 2 565 → **2 026**, tesztek 43/43 és 47/47, `meres.py` 81/113, vak ellenőrzés 58/60.*

*A `_v1` változatokat ne használd. A kimeneted kódjavaslat diffként és mérés. A repóba az orkesztrátor viszi be, független ellenőrzéssel.*

**Modell:**
- fő menet: **`gpt-6.1-sol`**;
- a 4. lépés alágense, a független második kéz: **`gpt-5.6-luna`**.

**Astrát ne használj.** A fejlécbe a **tényleges** modell kerül, a forrással együtt. Ha menet közben modellt váltanak, írd le, melyik lépés melyikkel futott. Az előző kör fejléce („pontos változat nem volt elérhető”) a proveniencia-sorhoz kevés volt.

## Meglévő szkriptek

| mi | hol | megjegyzés |
|---|---|---|
| a három előző diff | lásd fent | a repón kívüli másolatban, a mai HEAD-re, sorrendben |
| a számláló | `eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK [--teljes]` | |
| a szótövező | `eszkozok/szoto/hibrid.py` (CK) | a repóban nem módosítod |
| a tábla generátora | `eszkozok/szoto/szotari_alak_epit.py` | a repó táblájába nem írsz |
| tesztek | `eszkozok/szoto/teszt_hibrid_szotari_alak.py`, `eszkozok/teszt_folt_szamlalo.py` | |
| pontosságmérés | `eszkozok/szoto/meres.py` | előtte és utána |
| az előző kör családlistája | `naplok/KULSO_CODEX_karoli_ragos_1_csaladok_2026-12-16.tsv` | kiindulás |

## Munkamód — kötelező (változatlan)

- Magyarul írsz.
- A repóban egyetlen követett fájlt sem módosítasz. A `naplok/`-on kívül nem hozol létre fájlt, ideiglenes mappát csak a repón kívül.
- Nem commitolsz, nem pusholsz, ágat nem váltasz.
- A kódszabályok:
  - UTF-8 `reconfigure`;
  - TSV `split('\t')`, `csv` modul nélkül;
  - magyar szöveget tartalmazó kód fájlból fut.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Alapállapot a három diff után

Mérd:
- `--teljes`: várhatóan **2 026**;
- a tesztek: 43/43 és 47/47;
- `meres.py`: 81/113.

**Megállás:** ha bármelyik eltér, állj meg.

### 2. Az álpozitívok kizárása a számlálóból

A 219 álpozitív sor helyes szótári alak (az előző kör vak ellenőrzése 10/10-et igazolt), a számláló mégis jelzi őket. Ilyen a `neveljenek → nevel`, a `Visszahoztad → visszahoz`, az `elnyelék → elnyel`.

- **Szűkítsd a számlálót szabállyal,** ne soronkénti kivétellistával. Például: a szótári alak igető, és az alak ennek ragozott igealakja (felszólító mód, múlt idő, régies elbeszélő múlt -ék/-ák), ezért nem rag maradt a tövön.
- A szűkítés tesztje:
  - a 219-ből legalább 200 kikerül;
  - **a már javított, valódi hibák közül egy sem tűnik el** a számláló látóköréből. Ennek próbája: a három előző kör szándékolt javításaira a szabály a javítás előtti alakon továbbra is jelez.

**Megállás:** ha a szűkítés valódi hibát is elnyel, állj meg, és írd le.

### 3. Javítás: -ban/-ben és -val/-vel

Az előző kör szerint a következő családok:
- köznévi -ban/-ben (216);
- tulajdonnévi -ban/-ben (163);
- köznévi -val/-vel (116; figyelj a hasonulásra: -vel → -nyel, -sel, -tel …).

**Feladat:**
- Javítsd a szótövezőben, családonként legalább 6 teszttel, köztük olyan szavakkal, amelyek **nem** változhatnak: a tőhöz tartozó -ban/-ben végű szavak és a képzett szavak.
- Generáld újra a táblát, és vesd össze soronként az 1. lépés táblájával: változott sorok, szándékolt javítások, lehetséges romlások.
- Mérd újra: `--teljes` (a 2. lépés szűkítésével), motívumszavak, `meres.py`, tesztek.

**Megállás:**
- ha egy teszt elbukik, vagy a `meres.py` romlik, állj meg;
- ha a lehetséges romlás 1% fölött van a változott sorokon belül, állj meg;
- ha egy családnál túl sok a romlás, hagyd ki a családot, és indokold.

**Kimenet:** `naplok/KULSO_CODEX_karoli_4kor_2026-12-17.diff`. Ez **a harmadik diff utáni** különbség: a számláló szűkítése és a szótövező javítása együtt, a tesztekkel.

### 4. Független ellenőrzés (alágens: `gpt-5.6-luna`)

**A minta:**
- 50 szándékolt javítás, a családok arányában;
- az összes lehetséges romlás, legfeljebb 20;
- 10 sor a 2. lépésben kizárt álpozitívokból: ezeknél a régi szótári alak helyes-e.

Az alágens csak az alakpárt kapja. Ítélete: `helyes` / `hibas` / `nem_eldontheto`. A kifogásokat a versszöveggel vizsgáld felül, és dokumentáld, ahogy az előző körben.

**Kimenet:** `naplok/KULSO_CODEX_karoli_4kor_4_ellenorzes_2026-12-17.tsv`.

## Összesítő

`naplok/KULSO_CODEX_karoli_4kor_2026-12-17.md`, az előzők szerkezetében:
1. **Fejléc:** a tényleges modell lépésenként, a forrással.
2. **Az alapállapot.**
3. **A szűkítés:** a szabály; a 219-ből hány került ki; a valódi hibák megmaradtak-e (szám).
4. **A javítás:** a számláló előtte és utána; a változott sorok, szándékolt javítások, lehetséges romlások; tesztek; `meres.py`; a kihagyott családok indokkal.
5. **Az alágens ítélete** csoportonként, és a kifogások felülvizsgálata.
6. **Ami marad,** számmal, és javaslat a következő lépésre.
7. **Elszámolt munkaidő.**
