# Feladat a Codexnek — a bemenet-teljességi kapu hiányainak besorolása: kivétel, valódi hiány vagy döntést kér (egymásra épülő csomag), 2026-12-17

**Csak ezt a feladatfájlt hajtsd végre; más kérdésfájlt ne kezdj el.**

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („újabb feladat codexnek”, 2026-12-17).*

*Előzmény: a DeepSeek megírta a bemenet-teljességi kaput. Az a hat küszöbös motívumon 30 hiányzó (motívum × kötelező bemenet) párt talált. A DeepSeek ebből 24-et „jogos ürességnek” vélt, de **ítéletet nem hozhatott**. Egy második körben gépies bizonyíték-táblát készített: melyik lapszakaszt táplálja a bemenet, és mi áll ma a lapon.*

*A te dolgod a **besorolási javaslat** indokkal, a motívumok határához és tartalmához mérve. **A döntés a szerkesztőé**, a kimeneted javaslat, adatba nem kerül.*

**Modell:**
- fő menet: **`gpt-6.1-sol`**;
- a 3. lépés alágense, a vak második vélemény: **`gpt-5.6-luna`**.

Astrát ne használj. A fejlécbe lépésenként a tényleges modell kerül, a forrással.

## Bemenet és meglévő anyag

| mi | hol |
|---|---|
| a bizonyíték-tábla (52 sor) | `naplok/KULSO_DEEPSEEK_ket_kapu_2_bizonyitek_2026-12-16.tsv`: `motivum`, `bemenet`, `fajl`, `szakasz`, `lap`, `lapon_most` (`van_tartalom` / `nincs_adat_mondat` / `szakasz_nincs` / `ures` / `lap_nincs`), `mas_motivumok_sora`, `megjegyzes` |
| a kapu eredménye | `naplok/KULSO_DEEPSEEK_ket_kapu_eredmeny_2026-12-16.md`, `naplok/KULSO_DEEPSEEK_ket_kapu_2_eredmeny_2026-12-16.md` |
| a kivétellista javasolt sémája | a `naplok/KULSO_DEEPSEEK_ket_kapu_2026-12-16.diff`-ben (`adat/bemenet_teljesseg_kivetelek.tsv`, `adat/SEMA.md` 2.102 javaslat) |
| a bemenetek leírása | `adat/lapgen_bemenetek.tsv` (`leiras` oszlop); `adat/SEMA.md` az érintett táblákra (csak a megfelelő szakaszt olvasd) |
| a motívumok | `adat/motivumok.tsv`, `motivumok/<ID>.md` (meghatározás, negatív kritérium, fölérendelt fogalom); `adat/lap_kuszob.tsv`; `adat/lap_befagyasztas.tsv`; `adat/kiadasok.tsv` |
| a bemenet → szakasz kapcsolat | `eszkozok/lapgen/TERKEP.md` (generált); **újratérképezni tilos** |

**Ami már ismert, és nem a te döntésed:**
- az **ANTROP-001** nulláról készül újra (D35);
- a **TEREMT-001** befagyasztott, új cikként nulláról jön, és nincs kiadva (`adat/lap_befagyasztas.tsv`, DT816);
- a **TEREMT-002** befagyasztott (K53).

Ezeknél a hiányt ne sorold kivételnek csak azért, mert a lap régi. Jelöld: `nullarol_keszul` vagy `befagyasztott`. A kérdés ott az, hogy **az újraíráskor kell-e majd** a bemenet.

## Munkamód — kötelező

- Magyarul írsz. Csak olvasol, és csak az alább felsorolt új fájlokat írod a `naplok/` alá. Adattáblába nem írsz. Nem commitolsz, nem pusholsz.
- TSV: `split('\t')`, a `csv` modul nélkül.
- **Határ- és tartalmi kérdésben nem döntesz** (a motívum határa, a negatív kritérium, új ID: a szerkesztőé). Ha egy besorolás ezen múlik, akkor `donteskero`, a kérdéssel.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. A bemenetek jelentése

A tábla minden különböző bemenetére (B38, B39, B40, B45, B46, B48, B50, B67, B70, B76 …) egy-két mondatban:
- mi ez a bemenet;
- melyik lapszakaszt táplálja;
- **milyen motívumnak kell** (minden motívumnak, csak tematikusnak, csak kiadottnak, csak közel-keleti párhuzammal bírónak …).

Ezt a `lapgen_bemenetek.tsv` leírásából, a SEMA-ból és a `TERKEP.md`-ből vezesd le, ne találgasd.

**Kimenet:** `naplok/KULSO_CODEX_kivetel_1_bemenetek_2026-12-17.tsv` (`bemenet`, `fajl`, `szakasz`, `kinek_kell`, `forras`).

### 2. Besorolás soronként (fő menet)

Minden hiányzó párra az alábbiak egyike:
- **`kivetel`:** a motívumnak ez a bemenet nem kell. Indok: a bemenet a fenti „kinek kell” szerint nem rá szól. Például B67/B70 csak tematikus motívumnak kell, és ez a motívum nem tematikus.
- **`valodi_hiany`:** kellene, és hiányzik. Add meg, mi pótolná: melyik folyamat vagy szkript állítja elő, és nagyságrendileg mennyi munka. Ha látható, a lapon mi változna.
- **`nullarol_keszul`** / **`befagyasztott`:** a fentiek szerint; és hogy az újraíráskor kell-e.
- **`donteskero`:** a motívum határán vagy tartalmi kérdésen múlik. Írd meg a kérdést olvasói mondattal.

A `lapon_most` mezőt használd: ha `van_tartalom`, a szakaszt más bemenet táplálja, és a hiány nem látszik. Ez nem jelenti, hogy kivétel, csak azt, hogy nem sürgős.

**Kimenet:** `naplok/KULSO_CODEX_kivetel_2_besorolas_2026-12-17.tsv`:

```
motivum	bemenet	javaslat	indok	potlas	lapon_most	surgos	kerdes
```

- `surgos`: `igen`, ha a hiány a mai lapon látszik (`ures` vagy `nincs_adat_mondat` egy kiadott lapon); különben `nem`.

### 3. Vak második vélemény a `kivetel` sorokon (alágens: `gpt-5.6-luna`)

A `kivetel` javaslatú sorokat add át az alágensnek. Csak a motívum, a bemenet és az 1. lépés bemenetleírása megy át, a te indokod nem. Kérdés: kell-e ennek a motívumnak ez a bemenet: `nem_kell` / `kell` / `nem_eldontheto`.

Ahol eltér tőled, a sor `donteskero` lesz, mindkét indokkal.

**Kimenet:** `naplok/KULSO_CODEX_kivetel_3_masodik_2026-12-17.tsv`.

### 4. A kivétellista-tervezet

A `kivetel` sorokból, ahol a két vélemény egyezett, a javasolt séma szerinti sorok. Egy külön fájlba kerülnek, nem az `adat/` alá. A `dontes_ref` mezőben helyőrző: `DT-F<nn>`.

**Kimenet:** `naplok/KULSO_CODEX_kivetel_4_tervezet_2026-12-17.tsv`.

## Összesítő

`naplok/KULSO_CODEX_kivetel_2026-12-17.md`:
1. **Fejléc:** a tényleges modellek lépésenként, a forrással.
2. **Motívumonként egy táblázat:** bemenet → javaslat, egy sor indokkal.
3. **Számok:** kivétel / valódi hiány / nulláról készül / befagyasztott / döntést kér; ebből hány sürgős.
4. **A valódi hiányok pótlási listája,** a munka nagyságrendjével, sürgősség szerint.
5. **A szerkesztőnek szóló kérdések,** olvasói mondattal, legfeljebb 5, a legfontosabb elöl.
6. **Az alágenssel való eltérések.**
