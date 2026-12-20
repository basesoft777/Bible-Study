# Feladat a Codexnek — a HAMART-001 és az ISTENTISZT-001 hibás állításainak javítási dossziéja a prózagazdának (egymásra épülő csomag), 2026-12-18

**Csak ezt a feladatfájlt hajtsd végre; más kérdésfájlt ne kezdj el.**

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („még 2 codex feladatot”, 2026-12-18).*

*Előzmény: a Codex állítás-előmérése a két lap prózáján (`naplok/KULSO_CODEX_ALLITAS_HAMART-001_elomeres_2026-12-16.md`, `…_ISTENTISZT-001_…`, összesítő: `…_elomeres_osszesito_2026-12-16.md`) hamis és vitatott állításokat talált. Egy független Opus-ítélet 18 tételen (`naplok/KULSO_CLAUDEAPI_allitas_harmadik_2026-12-16.md`; 13 kész, 5 függőben) a Codex hét hamisából ötöt megerősített. A vitatottak felét igazoltnak látta.*

*A próza **egy kézben, egy modellel** készül (`CLAUDE.md`, „Rétegek”: K1). Ezért **új szöveget nem írsz.** A dossziéd azt mondja meg a prózagazdának, **hol, mi és miért** hibás, és mi a helyes tény, bizonyítékkal. A mondat átírása az ő dolga.*

**Modell:**
- fő menet: **`gpt-6.1-sol`**;
- a 3. lépés alágense: **`gpt-5.6-luna`**.

Astrát ne használj. A fejlécbe lépésenként a tényleges modell kerül, a forrással.

## Bemenet

| mi | hol |
|---|---|
| az előmérés ítéletei | a fenti három Codex-fájl (a K-tételek ítéletével, a hét kérdéssel, bizonyítékkal) |
| a harmadik ítélet | `naplok/KULSO_CLAUDEAPI_allitas_harmadik_2026-12-16.md` |
| a K-tételek és a mondatok helye | `naplok/ALLITAS_HAMART-001.md`, `naplok/ALLITAS_ISTENTISZT-001.md` |
| a próza forrása | `motivumok/HAMART-001.md`, `motivumok/ISTENTISZT-001.md` (a `RÉS` jelölt helyek) és az `adat/elofordulasok.tsv` `kapcsolodas` mezője |
| a szabályok | `.claude/agents/allitas-ellenor.md` (hét kérdés, „Ami nem hiba”) |
| a lekérdező | `python eszkozok/lekerdez.py`, `konkordancia/` |

## Munkamód — kötelező

- Magyarul írsz. Csak olvasol, és csak az alább felsorolt új fájlokat írod a `naplok/` alá. **Prózát, forrást, adatot nem módosítasz, és javított mondatot nem fogalmazol.** Nem commitolsz, nem pusholsz.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. A javítandó tételek listája

Vedd az előmérés minden `hamis` és `vitatott` tételét. Ahol a harmadik ítélet is van, jelöld:
- megerősítette;
- eltért;
- függőben.

**Ahol a harmadik ítélet igazoltnak látta, a tétel nem kerül a dossziéba;** külön listán jelöld „harmadik ítélet szerint rendben” megjegyzéssel.

### 2. A dosszié (fő menet)

Tételenként:
- **hol:** a forrásfájl és a sor (`motivumok/<ID>.md:<sor>` vagy `adat/elofordulasok.tsv:<sor>` a `kapcsolodas` mezőben), és a `RÉS` neve;
- **a mondat** szó szerint;
- **mi hibás:** a hét kérdés közül melyik bukott, egy-két mondatban;
- **a helyes tény:** amit a mondatnak tényként tartalmaznia kell, például „négy vers, nem három: a felsorolásból hiányzik az Ézs 60:18”, a bizonyítékkal (vers, lekérdezés és eredménye, adatsor). **Mondatjavaslat nincs.**
- **ha a hiba az adatban van, nem a prózában:** jelöld `adathiba`, a tábla és a sor megnevezésével. Ilyenkor nem a próza javul, hanem az adat (`CLAUDE.md`: egyirányúság).
- **súly:** az olvasó hamis tényt tanul (`teves`) / félreérti (`zavaro`) / pontatlanság (`kisebb`).

**Kimenet:** `naplok/KULSO_CODEX_allitas_dosszie_HAMART-001_2026-12-18.md` és `…_ISTENTISZT-001_…md`.

### 3. Vak második vélemény a `teves` tételeken (alágens: `gpt-5.6-luna`)

Az alágens a mondatot, a verset és az adatot kapja, a te dossziéd nélkül. Kérdés: hibás-e a mondat, és ha igen, mi a helyes tény. Az eltérő tételeket vizsgáld felül.

## Összesítő

`naplok/KULSO_CODEX_allitas_dosszie_2026-12-18.md`:
1. **Fejléc** lépésenként a modellel.
2. **Motívumonként:** a dossziéba került tételek száma súly szerint; ebből hány adathiba; hány esett ki a harmadik ítélet miatt.
3. **A teves tételek listája,** a hely és egy sor megnevezésével, a sürgősség sorrendjében.
4. **Mekkora munka** a prózagazdának: a tételek száma, és hogy összefüggő bekezdést vagy elszórt mondatokat érint-e.
5. **Az alágenssel való eltérések.**
