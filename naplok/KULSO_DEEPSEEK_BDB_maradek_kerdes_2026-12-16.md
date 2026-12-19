# Feladat a DeepSeek Prónak — a BDB igehely-jelöltek maradéka: Sefaria-horgony a nem biztos tételekre (egymásra épülő csomag; új session), 2026-12-16

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („adjunk még feladatot a deepseeknek”, 2026-12-16).*

*Előzmény (új sessionben vagy, ezt olvasd el először):*
- *az első kéz, a DeepSeek: `naplok/KULSO_DEEPSEEK_BDB_versszam_2026-12-15.md` (nem létező igehelyek) és `naplok/KULSO_DEEPSEEK_BDB_rosszhely_2026-12-16.md` (létező, de rossz vers);*
- *a második kéz, az Anthropic API (Haiku 5.5 és Sonnet 5.5), csak a „biztos” tételeken: `naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_2026-12-16.md`, végső lista: `naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_vegso_2026-12-16.tsv`. Eredmény: **466 egyezik** (195 + 271), **46 eltér**, 7 nem eldönthető.*

*Ez a feladat a **nem biztos** maradékot dolgozza fel ugyanazzal a tanúval, amely a biztosakat eldöntötte: a nyomtatott BDB (Sefaria) horgonyaival. A kimeneted jelöltlista bizonyossággal, nem adat; adattáblába nem írsz.*

**Modell:**
- fő menet: `deepseek-v4-pro`;
- a tömeges tételenkénti kiolvasáshoz alágens: `deepseek-v4-flash`.

## Meglévő szkriptek és adatok — ezeket használd, ne írj újat helyettük

| mi | hol | megjegyzés |
|---|---|---|
| a Sefaria-archívum olvasója | `eszkozok/olvaso_szerver/bdb_sefaria_tanu.py` | a válaszok kiolvasásához a függvényeit importáld; az `osszevet` a szabály. **A `letolt` alparancs tilos**, az archívumot nem töltöd újra. |
| a Sefaria-archívum | `D:\pardes_tanu\bdb\api\*.json`, a napló: `D:\pardes_tanu\bdb\lekeresek.tsv` | csak olvasásra, közkincs (`LICENC.txt`) |
| a Sefaria-illesztés táblája | `adat/bdb_jp_sefaria.tsv` | `illesztes`: `pontos` / `nincs` / … |
| a TAHOT és a TAGNT lekérdezése | `eszkozok/lekerdez.py` | Strong → versek |
| a KJV↔MT számozás | `konkordancia/LXX_versificacios_terkep.tsv`, `konkordancia/Karoli_versmegfeleltetes.tsv` | |
| a javítósor alakja | `eszkozok/bdb_adatblokk.py --javitas-epit` → `adat/bdb_igehely_javitas.tsv` | csak olvasásra, **írással ne futtasd** |

**A horgony-szabály** (a második kéz is ezt használta): a hibás hivatkozás előtti és utáni **érvényes** hivatkozást megkeresed a Sefaria-szócikkben. Ha a kettő között pontosan egy `data-ref` áll, az a tanú. A `sorszam` nem pozíció, mert a két forrás sorrendje eltérhet.

## Munkamód — kötelező

- Magyarul írsz.
- Csak olvasol. A `naplok/`-on kívül nem hozol létre fájlt, ideiglenes mappát csak a repón kívül.
- Nem commitolsz, nem pusholsz, ágat nem váltasz.
- TSV: `split('\t')` / `'\t'.join()`; a `csv` modul alapbeállítással nem használható.
- **Vak kalibráció:** a kalibrációs tételeknél az első és a második kéz ítéletét, tanúját és javaslatát nem nézed meg, csak a végén vetsz össze.
- Tanú nélkül nincs „biztos”. Az emlékezet nem tanú.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Kalibráció

A második kéz végső listájának `egyezik` soraiból (466) vegyél **60 véletlen** tételt (`random.Random(20261216)`). Ítéld meg őket a horgony-szabállyal vakon, a forrásrészletből és a Sefaria-archívumból: helyes vers, bizonyosság.

**Megállás:** ha a 60-ból kevesebb mint 57 egyezik a két kéz közös javaslatával, a módszered eltér. Állj meg, és írd le, miben.

**Kimenet:** `naplok/KULSO_DEEPSEEK_BDB_maradek_1_kalibracio_2026-12-16.tsv`.

### 2. A maradék feldolgozása (alágens: `deepseek-v4-flash`)

**A tételek:**
- **(A)** a versszám-fájl `allapot = uj_jelolt` sorai, ahol `bizonyossag` = `valószínű` vagy `nem eldönthető`;
- **(B)** a rosszhely-fájl `allapot = uj_jelolt` és `bizonyossag = valószínű` sorai;
- **(C)** a második kéz végső listájának `elter` (46) és `nem_eldontheto` (7) sorai.

A darabszámokat a fájlból vedd, és írd az összesítőbe.

**Tételenként:**
- Sefaria-horgony a `bdb_sefaria_tanu.py`-vel;
- TAHOT-tanú: a Strong áll-e a javasolt versben, és a hivatkozottban nem;
- KJV↔MT: a hely csak számozási eltérés-e.

**Ítélet** (az eredeti javaslattól függetlenül):
- `biztos`: a horgony közt pontosan egy hivatkozás áll, és a TAHOT ott a Strongot igazolja;
- `valoszinu`: csak az egyik tanú áll, vagy egyoldalú a horgony;
- `szamozasi_elteres`: nem hiba;
- `nem_eldontheto`.

**Kimenet:** `naplok/KULSO_DEEPSEEK_BDB_maradek_2_itelet_2026-12-16.tsv`, oszlopai:

```
csoport	forras_fajl	strong	json_sor	forras_hivatkozas	eredeti_javaslat	uj_javaslat	horgony_tanu	tahot_tanu	itelet	valtozott	proveniencia
```

- `csoport`: `A` · `B` · `C`;
- `valtozott`: `igen`, ha az új javaslat más, mint az eredeti.

### 3. Összesítés és javítósor-előkészítés

- A **`biztos`** tételekből a `bdb_adatblokk.py` javítótáblájának alakjában (oszlopok, `allapot`, `indok`) **jelöltsorokat** készítesz egy külön fájlba. Ezek nem kerülnek a táblába, csak a bevitelt készítik elő. Az `indok` mezőbe a horgony-tanú kerül.
- A (C) csoportnál, ahol a két korábbi kéz eltért, külön jelöld, melyikkel egyezik az új ítélet.

**Kimenet:** `naplok/KULSO_DEEPSEEK_BDB_maradek_3_javitosor_jeloltek_2026-12-16.tsv`.

## Összesítő

`naplok/KULSO_DEEPSEEK_BDB_maradek_2026-12-16.md`:
1. **Fejléc:** `KÜLSŐ VÉLEMÉNY (DeepSeek, jelöltfeldolgozás) | modell=<tényleges> | alagens=<tényleges> | commit=<HEAD> | ts=…`
2. **A kalibráció:** hány egyezett a 60-ból, és az eltérések.
3. **Csoportonként** (A, B, C): tételszám → biztos / valószínű / számozási eltérés / nem eldönthető; hány javaslat változott.
4. **A (C) csoport:** az új ítélet az első vagy a második kézzel egyezik-e, darabszámmal.
5. **A javítósor-jelöltek száma**, és 10 minta a forrásrészlettel és a Sefaria-részlettel.
6. **Amit nem tudtam eldönteni:** mintázatként.
