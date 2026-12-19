# Feladat a DeepSeek Prónak — két hiányzó kapu: bemenet-teljesség és üres szakasz (programozás, látható eredménnyel; egymásra épülő csomag), 2026-12-16

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („Vegyünk elő egy programozási feladatot a deeseeknek, amiben látjuk az eredményt is.”, 2026-12-16). Alap: `naplok/F241_IRANYITAS.md` D35, „Hiányzó kapuk (reset után): (1) bemenet-teljesség … (2) üres szakasz — címsor + bevezető tartalom nélkül = HIBA”. A kiváltó eset: az ANTROP-001 friss lapjának 9. szakasza (Hatástörténet) üres volt, mert a `adat/visszhang_megfelelok.tsv` (B38) és a `adat/visszhang_tanuk.tsv` (B39) egyetlen ANTROP-001 sort sem tartalmazott, és ezt semmi nem jelezte. A kimeneted **kódjavaslat diff-fájlban, és a futás eredménye a mai adaton**. A repóba az orkesztrátor viszi be, független ellenőrzéssel.*

**Modell:**
- fő menet: `deepseek-v4-pro`;
- ha alágenst futtatsz (például a lapok átnézésére a 2. lépésben): `deepseek-v4-flash`.

**Keret:** a DeepSeek API-keretből.

## Meglévő szkriptek és adatok — ezekre építs, ne írj újat helyettük

| mi | hol | mire |
|---|---|---|
| a generátor bemeneti jegyzéke | `adat/lapgen_bemenetek.tsv` (séma: `adat/SEMA.md` 2.66) | `id` (B01…), `utvonal`, `kotelezo` (`igen`/`nem`), `allapot`. **Ebből jön, mi kötelező.** |
| a küszöbös lapok | `adat/lap_kuszob.tsv` | `elerte_kuszobot = igen`: ALVIL-001, ANTROP-001, HAMART-001, ISTENTISZT-001, TEREMT-001, TEREMT-002 |
| a szakaszok sablonmondatai | `adat/lapgen_sablonok.tsv` | a bevezetők szövege; az üres 9. szakasz sablonja a `s9.bevezeto` (`:769`), kiírója `eszkozok/lapgen/megjelenites/md/hatastortenet.py:441-449` |
| minta egy meglévő kapura | `eszkozok/folt_kapu.py` + `eszkozok/teszt_folt_kapu.py` | a kapu felépítése, a `--kapu` mód, a tesztek formája; a CI-ben: `.github/workflows/ellenorzes.yml:603` |
| generált lapok a próbához | `generalt_proba/lexikon/*_TUDOMANYOS.md` (8 lap), `lexikon/*_TUDOMANYOS.md` | csak olvasásra |

## Munkamód — kötelező

- Magyarul írsz: a kód megjegyzései, a docstring, a kimenet és a napló is.
- **A repóban egyetlen követett fájlt sem módosítasz, és új fájlt sem hozol létre a `naplok/`-on kívül.** A kódot egy repón kívüli másolatban írod és futtatod (a szükséges `eszkozok/`, `adat/`, `generalt_proba/`, `lexikon/` részekkel), vagy a szkript a repót csak olvassa.
- Nem commitolsz, nem pusholsz, ágat nem váltasz.
- **A projekt kódszabályai** (a CI ellenőrzi őket):
  - minden új `eszkozok/*.py` a docstring és az importblokk után: `sys.stdout.reconfigure(encoding='utf-8')` és `sys.stderr.reconfigure(encoding='utf-8')`;
  - TSV olvasása `split('\t')`, írása `'\t'.join()`; a `csv` modul nem használható;
  - adat-útvonal a kódban nem áll beégetve, ha a `lapgen_bemenetek.tsv` megadja;
  - héber, görög vagy magyar szöveget tartalmazó kód fájlból fut, nem inline.
- Új adattábla (például a kivétellista) csak javaslatként, és a sémáját az `adat/SEMA.md` stílusában a diffbe írod.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Bemenet-teljességi kapu: `eszkozok/bemenet_teljesseg.py`

**Szabály:** minden küszöbös motívumra (`lap_kuszob.tsv`, `elerte_kuszobot = igen`), minden `kotelezo = igen` és `allapot = aktiv` bemenetre, **amely motívumonkénti** (a táblában van motívumazonosító oszlop: `motivum`, `id` vagy hasonló, és értéke a motívumazonosító), meg kell lennie legalább 1 sornak az adott motívumhoz. Különben HIBA, hacsak nincs jóváhagyott kivétel.

- **A motívumonkéntiség felismerése:** a bemeneti fájl fejléce alapján. Ha egy tábla nem dönthető el (nincs egyértelmű motívum-oszlop), azt ne találgasd. Tedd egy `nem_motivumonkenti` vagy `nem_eldontheto` listára, a kimenet mutassa meg, és a döntés az orkesztrátoré.
- **Kivétel:** javasolj egy kivétellistát (`adat/bemenet_teljesseg_kivetelek.tsv`: `motivum`, `bemenet`, `indok`, `dontes_ref`, `proveniencia`), és a sémáját.
- **Kimenet a futáskor:** egy táblázat motívum × kötelező motívumonkénti bemenet, sorszámmal; a hiányok külön listában.
- **Mód:** `--kapu` (kilépési kód 1, ha HIBA van) és alapmód (csak jelentés).
- **Tesztek:** `eszkozok/teszt_bemenet_teljesseg.py`, a `teszt_folt_kapu.py` mintájára. Legalább:
  - hiányzó sor → HIBA;
  - kivétellel → nincs HIBA;
  - nem motívumonkénti tábla → nem számít;
  - nem küszöbös motívum → nem számít.

**Elvárt eredmény a mai adaton:** a B38/B39-en legalább az ANTROP-001 HIBA. Az ALVIL-001-nek azóta lehet kinyert sora a naplóban, de a táblában nincs. Ha a futás **nem** jelzi az ANTROP-001 B38/B39-hiányát, a kapu hibás: **itt állj meg**, és írd le, miért.

### 2. Üres szakasz kapu: `eszkozok/ures_szakasz.py`

**Szabály:** egy generált lapon az a szakasz üres, amelynek a címsora és a következő azonos vagy magasabb szintű címsora között **csak sablonmondat** (bevezető, a `lapgen_sablonok.tsv`-ből) és üres sor áll: táblázat, lista vagy más tartalom nincs. Ez HIBA.

- **A sablonmondat felismerése:** a `lapgen_sablonok.tsv` szövegeiből, a változók (`{…}`) helyén bármilyen szöveggel. Ezt a mintaillesztést tesztelni kell.
- **Az a szakasz nem üres, amelynek a sablona kifejezetten „nincs adat” mondatot mond ki** (például „a megfelelő kinyerése még nem történt meg”). Ezeket külön `jelzett_hiany` osztályba sorold. Egy ilyen mondat nem üresség, hanem kimondott hiány.
- **Mód és tesztek:** mint az 1. lépésben (`eszkozok/teszt_ures_szakasz.py`). Legalább:
  - üres szakasz → HIBA;
  - tartalommal → nem HIBA;
  - csak „nincs adat” mondattal → `jelzett_hiany`;
  - alszakaszok helyes kezelése.

**Futtasd** a `generalt_proba/lexikon/*.md` és a `lexikon/*.md` lapokon. Ha a kiírt HIBA-k több mint fele kézi ránézésre nem üresség (álpozitív), állj meg, szűkítsd a szabályt, és írd le.

### 3. Diff és napló

- **A diff:** `naplok/KULSO_DEEPSEEK_ket_kapu_2026-12-16.diff`, egységes diff a repó mai állapotához képest. Tartalma: a két szkript, a két teszt, a kivétellista sémajavaslata (az `adat/SEMA.md`-hez); a CI-sor javaslata (`.github/workflows/ellenorzes.yml`) a két teszt futtatására.
- **A futás eredménye:** `naplok/KULSO_DEEPSEEK_ket_kapu_eredmeny_2026-12-16.md`.

## Összesítő (az eredményfájl)

1. **Fejléc:** `KÜLSŐ VÉLEMÉNY (DeepSeek, programozás) | modell=<tényleges> | alagens=<tényleges vagy nincs> | commit=<a repó HEAD-je> | ts=…`
2. **Az 1. kapu táblázata a mai adaton:** a hat küszöbös motívum × a kötelező motívumonkénti bemenetek, sorszámmal; a HIBA-k; a `nem_motivumonkenti` és `nem_eldontheto` táblák listája.
3. **A 2. kapu eredménye laponként:** üres szakaszok (HIBA) és `jelzett_hiany` szakaszok, címmel és sorszámmal; álpozitív-becslés.
4. **A tesztek eredménye:** hány teszt, mind zöld-e.
5. **Ami nem ment, vagy döntést kér:** például melyik bemenet motívumonkéntisége nem dönthető el, vagy hol ütközik a szabály egy jóváhagyott sablonnal.
