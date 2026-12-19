# Feladat a Codexnek — az ALVIL-001 egyverses lánca: döntés-előkészítés a láncmegnevezéshez (egymásra épülő csomag), 2026-12-18

**Csak ezt a feladatfájlt hajtsd végre; más kérdésfájlt ne kezdj el.**

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („még adjunk 3 feladatot a codexnek”, 2026-12-18).*

*Előzmény: a DeepSeek levezette az ALVIL-001 (Seól, alvilág) láncát a generátor szabálya szerint (`naplok/KULSO_DEEPSEEK_ALVIL_visszhang_2026-12-16.md`, `…_lanc_…tsv`). Az eredmény: **egyetlen lánc-szó (H7585), egyetlen láncvers (Zsolt 16:10).** A kritérium nem nevez meg láncot, ezért a `lanc_mag` 2. ága dönt: a Pesat-szintű sorok fejezet-tartománya az első Pesat-sor könyvében.*

*A 6-os sablon 0. pontja szerint (DT946) az egyverses vagy üres lánc csak a szerkesztő szavával maradhat. Ha nem marad, a szerkesztő **láncmegnevezést** ad a kritériumba („az X N–M láncára”). Ez a feladat ehhez a döntéshez készít elő **lehetőségeket számokkal**. A döntés, és vele a motívum határa, a szerkesztőé: te nem döntesz, és a kritériumot nem írod át.*

**Modell:**
- fő menet: **`gpt-6.1-sol`**;
- a 3. lépés alágense: **`gpt-5.6-luna`**.

Astrát ne használj. A fejlécbe lépésenként a tényleges modell kerül, a forrással.

## Bemenet

| mi | hol |
|---|---|
| a szabály | `sablonok/6_PaRDeS_lexikon_oldal_sablon.md`, „A 4.11 visszhang-blokk szabályai”: a 0. pont és a hiánymondatok, csak ezt a szakaszt olvasd; `adat/SEMA.md` 2.53, „A lánc honnan jön” |
| a levezetés kódja | `eszkozok/lapgen/szamitas/nyelvi_hatter.py` `_lanc_szavak`, `eszkozok/lapgen/bemenet/motivum.py` `lanc_mag`; csak olvasásra |
| az ALVIL-001 adatai | `adat/elofordulasok.tsv` (74 sor: `pardes_szint`, `gerinc_elem`, `strong`), `adat/motivumok.tsv` (a kritérium), `motivumok/ALVIL-001.md` |
| a héber szöveg és a Károli | `konkordancia/TAHOT_kivonat.tsv`, `konkordancia/Karoli_1908.tsv`; `python eszkozok/lekerdez.py` |
| minta: más motívumok láncmegnevezése | a HAMART-001, ISTENTISZT-001, TEREMT-001 kritériuma a `adat/motivumok.tsv`-ben (van-e bennük „láncára” szerkezet, és milyen) |

## Munkamód — kötelező

- Magyarul írsz. Csak olvasol, és csak az alább felsorolt új fájlokat írod a `naplok/` alá. Nem commitolsz, nem pusholsz.
- Adatot, kritériumot, motívumforrást nem módosítasz. A határ nem a te döntésed.
- TSV: `split('\t')`, a `csv` modul nélkül.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. A levezetés ellenőrzése

Vezesd le újra a láncot a kódból és az adatból, a DeepSeek eredményének megnézése nélkül. Egyezik-e: H7585, Zsolt 16:10? Ha nem, állj meg, és írd le az eltérést.

### 2. Lehetőségek (fő menet)

Készíts **2–4 láncmegnevezési lehetőséget**. Mindegyiknél:
- a megnevezés pontos szövege, a meglévő motívumok mintájára;
- a láncversek listája és száma: a motívum saját versei a tartományban, ahol a H7585 a héber szövegben áll;
- mit nyer vele a lap: a 4.11 visszhang-blokk sorainak száma, és a Targum/Vulgata/LXX-cellák becsült száma;
- **a kockázat:** kiesik-e fontos hely, és belekerül-e olyan, amely a motívum negatív kritériuma szerint nem tartozik ide.

Az egyik lehetőség mindig az, hogy **„az egyverses lánc marad”**: mi szól mellette, és mit mutat így a lap.

**Kimenet:** `naplok/KULSO_CODEX_alvil_lanc_2_lehetosegek_2026-12-18.md`.

### 3. Vak második vélemény (alágens: `gpt-5.6-luna`)

Az alágens a lehetőségeket a te ajánlásod nélkül kapja, a motívum meghatározásával és negatív kritériumával. Kérdés: melyik illik leginkább a motívum azonosságához, és miért. Írd le, egyezik-e veled.

## Összesítő

`naplok/KULSO_CODEX_alvil_lanc_2026-12-18.md`:
1. **Fejléc** lépésenként a modellel.
2. **Az 1. lépés eredménye.**
3. **A lehetőségek táblázatban:** megnevezés, láncversek száma, a visszhang-blokk sorai, kockázat.
4. **A javaslatod és az alágensé,** egy-egy mondat indokkal.
5. **A szerkesztőnek szóló kérdés,** egyetlen olvasói mondattal, a lehetőségek felsorolásával.
