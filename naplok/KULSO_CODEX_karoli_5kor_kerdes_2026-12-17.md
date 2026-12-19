# Feladat a Codexnek — a Károli-szótövező 5. köre: a -nak/-nek maradék okai, majd a -tól/-től, -hoz/-hez/-höz, -ról/-ről családok (egymásra épülő csomag), 2026-12-17

**Csak ezt a feladatfájlt hajtsd végre; más kérdésfájlt ne kezdj el.**

*Kiadta: az F241 orkesztrátora, a szerkesztő szavára („folytassuk”, 2026-12-17). A `KAROLI-SZOTARI-ALAK` hibaok ötödik köre. Új sessionben indulsz.*

*Előzmények, ebben a sorrendben épülnek egymásra:*
1. *`naplok/KULSO_CODEX_karoli_szotari_alak_2026-12-16.diff`;*
2. *`naplok/KULSO_CODEX_karoli_tovalto_2026-12-16.diff`;*
3. *`naplok/KULSO_CODEX_karoli_ragos_2026-12-16.diff`;*
4. *`naplok/KULSO_CODEX_karoli_4kor_2026-12-17.diff`. Összesítője: `naplok/KULSO_CODEX_karoli_4kor_2026-12-17.md`; a számláló 2 026 → **1 381**, tesztek 76/76 és 53/53, `meres.py` **82/113**.*

*A `_v1`, `_v2` változatokat ne használd. A maradék soronként: `naplok/KULSO_CODEX_karoli_4kor_maradek_2026-12-17.tsv` (`alak`, `csalad`, `talalat`).*

**Modell:**
- fő menet: **`gpt-6.1-sol`**;
- a 4. lépés alágense: **`gpt-5.6-luna`**.

Astrát ne használj. A fejlécbe lépésenként a tényleges modell kerül, a forrással, ahogy a 4. körben.

## Meglévő szkriptek

| mi | hol |
|---|---|
| a négy előző diff | lásd fent: a repón kívüli másolatban, a mai HEAD-re, sorrendben |
| a számláló | `eszkozok/folt_szamlalo.py --ok KAROLI-SZOTARI-ALAK [--teljes]` |
| a szótövező | `eszkozok/szoto/hibrid.py` (CK); a repóban nem módosítod |
| a tábla generátora | `eszkozok/szoto/szotari_alak_epit.py`; a repó táblájába nem írsz |
| tesztek | `eszkozok/szoto/teszt_hibrid_szotari_alak.py`, `eszkozok/teszt_folt_szamlalo.py` |
| pontosságmérés | `eszkozok/szoto/meres.py` |

## Munkamód — kötelező

- Magyarul írsz. A repóban követett fájlt nem módosítasz. A `naplok/`-on kívül nem hozol létre fájlt, ideiglenes mappát csak a repón kívül. Nem commitolsz, nem pusholsz.
- A kódszabályok:
  - UTF-8 `reconfigure`;
  - TSV `split('\t')`, `csv` modul nélkül;
  - magyar szöveget tartalmazó kód fájlból fut.
- **A tőigazolás:** az önálló lexikonalak, **vagy** legalább két másik ragozott alak a korpuszban (a 4. kör szabálya). Ami így sem igazolható, változatlan marad, és a „Nem igazolható tövek” listára kerül.
- **Megállás csak valódi visszaesésnél** (a 4. kör szabálya):
  - egy korábban zöld teszt elbukik;
  - a `meres.py` romlik;
  - vagy a lehetséges romlás 1% fölött van a változott sorokon belül.

  Ha egy új teszt elbukik, megnézed, a javítás hibás-e vagy az elvárás. Igazolhatatlan tőnél dokumentálod, és mész tovább.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Alapállapot a négy diff után

Mérd:
- `--teljes`: várhatóan **1 381**;
- a tesztek: 76/76 és 53/53;
- `meres.py`: 82/113.

**Megállás:** eltérésnél állj meg.

### 2. Miért maradt meg 460 igei és 177 köznévi -nak/-nek?

A 3. kör ezt a két családot javította, mégis ezek a legnagyobbak. Egy 60 elemű mintán (`random.Random(20261217)`, 40 igei és 20 köznévi) derítsd ki az okokat, és sorold őket:
- másik igeragozási típus (ikes ige, -ik nélküli forma, felszólító vagy feltételes mód, régies alakok);
- a tő nem igazolható;
- a számláló téved (álpozitív, például a -nak/-nek a tő része, vagy a szótári alak eleve helyes);
- `egyeb`.

Okonként: darabszám a mintán, és egy becslés a teljes családra.

**Kimenet:** `naplok/KULSO_CODEX_karoli_5kor_2_okok_2026-12-17.tsv`.

### 3. Javítás: a -nak/-nek maradék okai, majd az új esetragok

Sorrendben:
1. **A 2. lépés két legnagyobb javítható oka** a -nak/-nek családokban. Ha az ok a számláló tévedése, a számlálót szűkítsd szabállyal, és ellenőrizd, hogy valódi hiba nem tűnik el.
2. **-tól/-től:** tulajdonnév 90, köznév 71.
3. **-hoz/-hez/-höz:** köznév 84, tulajdonnév 17; figyelj a háromalakú illeszkedésre.
4. **-ról/-ről:** köznév 55.

Minden részhez legalább 6 teszt, köztük olyan szavak, amelyek **nem** változhatnak (a tőhöz tartozó végződés, képzett szó). Generáld újra a táblát, és vesd össze soronként az 1. lépés táblájával. Ha egy rész túl sok romlást hoz, hagyd ki és indokold; a többi mehet.

**Kimenet:** `naplok/KULSO_CODEX_karoli_5kor_2026-12-17.diff`. Ez **a negyedik diff utáni** különbség, csak az új rész.

### 4. Független ellenőrzés (alágens: `gpt-5.6-luna`)

**A minta:**
- 60 szándékolt javítás, a részek arányában;
- az összes lehetséges romlás, legfeljebb 20;
- 10 sor a 3. lépésben a számlálóból kizárt álpozitívokból (ha volt ilyen).

Csak az alakpár megy át. A kifogásokat a versszöveggel vizsgáld felül.

**Kimenet:** `naplok/KULSO_CODEX_karoli_5kor_4_ellenorzes_2026-12-17.tsv`.

## Összesítő

`naplok/KULSO_CODEX_karoli_5kor_2026-12-17.md`, a 4. kör szerkezetében:
1. **Fejléc**, lépésenként a modellel és a forrással.
2. **Az alapállapot.**
3. **A 2. lépés okai** a -nak/-nek maradékra, becsléssel.
4. **A javítás részenként:** a számláló előtte és utána; változott sorok, szándékolt javítások, lehetséges romlások; tesztek; `meres.py`; a kihagyott részek.
5. **Az alágens ítélete** és a kifogások felülvizsgálata.
6. **„Nem igazolható tövek”.**
7. **A maradék** soronként (`…_5kor_maradek_…tsv`) és családonként.
8. **Javaslat:** megéri-e egy 6. kör, a maradék szerkezete alapján.
9. **Elszámolt munkaidő.**
