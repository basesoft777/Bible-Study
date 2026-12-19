# Feladat a Codexnek — az F241 irányító dokumentumai és az adat ellentmondásai (egymásra épülő csomag), 2026-12-18

**Csak ezt a feladatfájlt hajtsd végre; más kérdésfájlt ne kezdj el.**

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („még adjunk 3 feladatot a codexnek”, 2026-12-18).*

*A kiváltó eset: a `naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md` és a `naplok/F241_IRANYITAS.md` „Nyitott kérdések” K50 sora „három kiadott lapot” említ, köztük a **TEREMT-001**-et. Az `adat/kiadasok.tsv` szerint azonban a TEREMT-001-nek nincs kiadása. Az `adat/lap_befagyasztas.tsv` szerint befagyasztott, és nulláról készül (DT816). A kiadott lapok az adat szerint: HAMART-001, ISTENTISZT-001, ALVIL-001, ANTROP-001. Az ilyen ellentmondás azért veszélyes, mert a C5-lista és a kiadási kör a dokumentumra épül.*

*A te dolgod: **megtalálni a hasonló ellentmondásokat**, javaslattal. Javítani nem javítasz, az orkesztrátor teszi meg egy dokumentum-PR-ban.*

**Modell:**
- fő menet: **`gpt-6.1-sol`**;
- a 3. lépés alágense: **`gpt-5.6-luna`**.

Astrát ne használj. A fejlécbe lépésenként a tényleges modell kerül, a forrással.

## Hatókör

**A dokumentumok** (csak ezek):
- `IRANY.md`;
- `naplok/F241_IRANYITAS.md`: a D30-tól a végéig, és a „Nyitott kérdések” tábla;
- `naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md`;
- `naplok/F241_C5_LISTA_2026-12-14.md`;
- `naplok/F241_orkesztrator_atado_2026-12-15.md` (ha a `main`-en nincs, a `claude/f241-orkesztrator-atado-1215` ágon: `git show`).

**A mérce, az adat:**
- `adat/kiadasok.tsv`, `adat/lap_befagyasztas.tsv`, `adat/lap_kuszob.tsv`, `adat/motivumok.tsv`;
- `adat/hibaokok.tsv` (az okok állapota és számai), `adat/szamlalo_meresek.tsv`;
- a PR-ok állapota `gh pr view <szám> --json state,mergedAt`.

**A tényállítások típusai, amelyeket nézel:**
- melyik lap kiadott, befagyasztott, küszöbös;
- egy ok állapota (`kesz` / `nyitott`) és számai;
- egy PR állapota (nyitott, beolvadt, lezárt);
- egy tétel állapota a „Nyitott kérdések” táblában (`var` / `valaszolt`), ha a D-szakaszok már választ rögzítenek.

Értelmezést, ütemezést, döntést **nem** vitatsz: azok a szerkesztő szavai.

## Munkamód — kötelező

- Magyarul írsz. Csak olvasol. A `gh` csak olvasó hívással. Csak az alább felsorolt új fájlokat írod a `naplok/` alá. Nem commitolsz, nem pusholsz.
- Az ellentmondás csak **élő lekérdezéssel** igazolható: az adat sora vagy a `gh` kimenete. Emlékezetből nincs ítélet.
- Ami a dokumentum keltekor igaz volt, és azóta változott (például egy PR azóta beolvadt), az **nem hiba**, hanem „elavult”. A kettőt külön jelöld.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Tényállítások kigyűjtése

A hatókör dokumentumaiból gyűjtsd ki a fenti típusú tényállításokat, a fájl:sor helyükkel, szó szerint (legfeljebb 25 szó). Ítélet még nélkül.

**Kimenet:** `naplok/KULSO_CODEX_konzisztencia_1_allitasok_2026-12-18.tsv`.

### 2. Összevetés az adattal (fő menet)

Állításonként:
- `egyezik`;
- `ellentmond`: az adat most mást mond, és a dokumentum keltekor sem volt igaz;
- `elavult`: a keltekor igaz volt, azóta változott;
- `nem_eldontheto`.

Mindegyikhez a bizonyíték: `fájl:sor` vagy a `gh` kimenete.

**Kimenet:** `naplok/KULSO_CODEX_konzisztencia_2_itelet_2026-12-18.tsv`.

### 3. Vak második vélemény az `ellentmond` sorokon (alágens: `gpt-5.6-luna`)

Az alágens az állítást és az adat sorát kapja, a te ítéleted nélkül. Az eltéréseket vizsgáld felül.

### 4. Javítási javaslat

Az `ellentmond` és az `elavult` sorokra: a javasolt új szöveg vagy a táblában az új állapot. Csak a tényrész változik, a szerkesztő idézett szavai nem.

**Kimenet:** `naplok/KULSO_CODEX_konzisztencia_4_javaslat_2026-12-18.tsv` (`fajl`, `sor`, `regi`, `uj`, `indok`, `bizonyitek`).

## Összesítő

`naplok/KULSO_CODEX_konzisztencia_2026-12-18.md`:
1. **Fejléc** lépésenként a modellel.
2. **Számok:** egyezik / ellentmond / elavult / nem eldönthető, dokumentumonként.
3. **Az ellentmondások,** súly szerint. Elöl azok, amelyekre a kiadás vagy a C5 épül.
4. **Az alágenssel való eltérések.**
