# Feladat a DeepSeek Prónak — a két kapu folytatása: B48-gyanú, bizonyíték a hiányokhoz, az üres szakasz kapu felismerési aránya (egymásra épülő csomag; új session), 2026-12-16

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („Irdd meg.”, 2026-12-16).*

*Előzmény (új sessionben vagy, ezt olvasd el először):*
- *a feladat: `naplok/KULSO_DEEPSEEK_ket_kapu_kerdes_2026-12-16.md`;*
- *az eredmény: `naplok/KULSO_DEEPSEEK_ket_kapu_eredmeny_2026-12-16.md`;*
- *a kód: `naplok/KULSO_DEEPSEEK_ket_kapu_2026-12-16.diff`.*

*Az első kapu 30 hiányzó (motívum × bemenet) párt talált. A második kapu a szabály szűkítése után 17 lapon 0 üres szakaszt.*

*A kimeneted **kódjavítás diffként, bizonyíték-tábla és mérés. A kivételekről nem döntesz**: az az orkesztrátoré és a szerkesztőé.*

**Modell:**
- fő menet: `deepseek-v4-pro`;
- a tömeges lépésekhez (2. és 3.) alágens: `deepseek-v4-flash`.

## Meglévő szkriptek és adatok

| mi | hol |
|---|---|
| az előző kör kódja | `naplok/KULSO_DEEPSEEK_ket_kapu_2026-12-16.diff`: **a repón kívüli másolatban erre építs** (`git apply`, a mai HEAD-re) |
| a bemeneti jegyzék | `adat/lapgen_bemenetek.tsv` (SEMA 2.66): melyik bemenet melyik fájl(ok) |
| a bemenet → szakasz kapcsolat | `eszkozok/lapgen/TERKEP.md` (generált modultérkép): melyik bemeneti függvény melyik szakaszt táplálja. **Újratérképezni tilos**: ebből olvasd ki, ne a kódot járd be. |
| a sablonmondatok | `adat/lapgen_sablonok.tsv` |
| a generált lapok | `generalt_proba/lexikon/*_TUDOMANYOS.md`, `lexikon/*_TUDOMANYOS.md` |
| a kiadások | `adat/kiadasok.tsv`, `adat/lap_atnezesek.tsv`, `adat/lap_javitasok.tsv` (a B48 három fájlja) |

## Munkamód — kötelező (mint az előző körben)

- Magyarul írsz.
- A repóban egyetlen követett fájlt sem módosítasz, és a `naplok/`-on kívül új fájlt sem hozol létre. Az ideiglenes mappáid **a repón kívül** legyenek: az előző körben a repó gyökerében maradt nyolc üres mappa.
- Nem commitolsz, nem pusholsz, ágat nem váltasz.
- A kódszabályok:
  - UTF-8 `reconfigure`;
  - TSV `split('\t')`, `csv` modul nélkül;
  - beégetett adat-útvonal nélkül;
  - magyar szöveget tartalmazó kód fájlból fut.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. A TEREMT-001 B48-sora

Az első kapu szerint a TEREMT-001-nek a B48-ban (kiadások, átnézések, lapjavítások) **0 sora** van, pedig a TEREMT-001 kiadott lap. Derítsd ki, melyik igaz:
- **(a) a kapu hibázik:** például a három fájlos bemenetet nem kezeli, vagy rossz oszlopot néz;
- **(b) az adat hiányos.**

- **Ha (a):** javítsd a másolatban, írj rá tesztet, és futtasd újra az első kaput.
- **Ha (b):** csak írd le, mely sorok hiányoznak és honnan. Adatot nem írsz.

**Megállás:** ha egyik sem dönthető el, itt állj meg.

### 2. Bizonyíték-tábla a hiányokhoz (alágens: `deepseek-v4-flash`)

Az első kapu minden hiányzó párjára (az 1. lépés utáni állapotban) gépiesen gyűjtsd ki:
- melyik lapszakaszt táplálja a bemenet (a `TERKEP.md` szerint);
- mit mutat ma ott a motívum lapja:
  - `ures`: üres szakasz;
  - `nincs_adat_mondat`: kimondott hiány;
  - `szakasz_nincs`: a szakasz a lapon nem jelenik meg;
  - `van_tartalom`: valami mégis ott áll, más bemenetből;
  - `lap_nincs`: a motívumnak nincs generált lapja;
- a bemenet tábláiban hány sora van **más** motívumoknak, vagyis a tábla általában használt-e.

**Ítéletet nem mondasz** (sem „jogos”, sem „hiba”); csak a tényeket.

**Kimenet:** `naplok/KULSO_DEEPSEEK_ket_kapu_2_bizonyitek_2026-12-16.tsv`, oszlopai:

```
motivum	bemenet	fajl	szakasz	lap	lapon_most	mas_motivumok_sora	megjegyzes
```

### 3. Az üres szakasz kapu felismerési aránya (mutációs mérés)

Friss generálás nélkül mérd meg, mit fog meg a szűkített szabály:
- A 17 lapból a repón kívül készíts **kiürített változatokat**: lapról lapra, szakaszonként egyet-egyet. A szakasz tartalmát töröld, csak a címet és a bevezető sablonmondatot hagyd meg; alszakasznál ugyanígy.
- Futtasd a második kaput minden változaton: hány kiürített szakaszt jelez HIBA-nak (felismerés), és az eredeti lapokon továbbra is 0-t jelez-e (álriasztás).
- Bontsd szakasztípus szerint, mert a lap típusai különböznek.

**Megállás:** ha a felismerés 90% alatt van, javítsd a szabályt a másolatban úgy, hogy az eredeti lapokon az álriasztás 0 maradjon. A javításhoz tesztet írsz. Ha a kettő nem érhető el egyszerre, állj meg, és írd le, melyik szakasztípus a nehéz.

## Kimenet

- `naplok/KULSO_DEEPSEEK_ket_kapu_2_2026-12-16.diff`: **az előző diff utáni** különbség, csak az új rész (az 1. és a 3. lépés javításai a tesztekkel).
- `naplok/KULSO_DEEPSEEK_ket_kapu_2_bizonyitek_2026-12-16.tsv` (2. lépés).
- `naplok/KULSO_DEEPSEEK_ket_kapu_2_eredmeny_2026-12-16.md`, az összesítő:
  1. **Fejléc:** `KÜLSŐ VÉLEMÉNY (DeepSeek, programozás) | modell=<tényleges> | alagens=<tényleges vagy nincs> | commit=<HEAD> | ts=…`
  2. **A B48:** (a) vagy (b), bizonyítékkal; ha javítottál, az első kapu új táblája.
  3. **A bizonyíték-tábla összesítése:** `lapon_most` szerint darabszám, motívumonként.
  4. **A mutációs mérés:** kiürített szakaszok száma, felismerés %, álriasztás az eredeti lapokon, szakasztípusonként; ha javítottál, előtte és utána.
  5. **A tesztek:** hány, mind zöld-e.
  6. **Ami nem ment.**
