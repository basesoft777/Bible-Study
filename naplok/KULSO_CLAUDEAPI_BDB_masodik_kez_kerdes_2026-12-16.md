# Feladat a harnessnek (Anthropic API) — második kéz a BDB igehely-javítási jelöltjein (egymásra épülő csomag), 2026-12-16

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („Új feladatott adj ki. Harnessbeen antropic apin keresztül fog menni. Itt még van 10 usd.”, 2026-12-16). Alap: a „két kéz” szabály (`adat/SEMA.md` 2.53, „Két kéz”). A DeepSeek első kézként javaslatot tett a BDB elírt igehelyeire; javítósor csak akkor kerülhet az adatba, ha egy második, független kéz is igazolja. A kimeneted ítélet, nem adat: a táblába az orkesztrátor visz be sort.*

**Modell és keret:**
- 1. lépés: `claude-haiku-5-5`, `effort=low`;
- 2. lépés: `claude-sonnet-5-5`, `effort=medium`;
- 3. lépés: nem hív modellt.

**Keretkorlát:** összesen legfeljebb **9 USD**. A futás a válaszok `usage` mezőiből számolja a költséget, a díjak: Haiku 5.5 0,10 / 0,50 USD, Sonnet 5.5 2 / 10 USD millió bemeneti / kimeneti tokenenként. Ha a futó összeg eléri a 8 USD-t, a futás befejezi a folyamatban lévő tételt, és megáll. Ha a harness tudja, a batch-mód (50% kedvezmény) és a prompt-gyorsítótár használata ajánlott, mert a rendszerprompt minden tételnél azonos.

## Munkamód — kötelező

- Magyarul írsz.
- Csak olvasol, és csak az alább felsorolt új fájlokat írod a `naplok/` alá. Adattáblába nem írsz.
- Nem commitolsz, nem pusholsz, ágat nem váltasz.
- TSV: `split('\t')` / `'\t'.join()`; a `csv` modul alapbeállítással nem használható.
- **Vak ellenőrzés:** a modell tételenként a hivatkozást, a forrás-szövegrészletet és a tanú-adatot kapja. Az első kéz `javaslat` utáni mezőit (`tanu`, `bizonyossag`) **nem** kapja meg, a javasolt verset igen, mert azt kell ítélnie.
- Tanú nélkül nincs „jó” ítélet. Amit csak a modell emlékezete mond, az „nem eldönthető”.

## Meglévő szkriptek — ezeket használd, ne írj újat helyettük

- `eszkozok/olvaso_szerver/bdb_sefaria_tanu.py`: a Sefaria-archívum (`D:\pardes_tanu\bdb\api`) olvasója és a Sefaria-pont normalizálója. A `tabla` alparancs ebből építi az `adat/bdb_jp_sefaria.tsv`-t, az összevetés szabálya az `osszevet` függvény. A Sefaria-válasz kiolvasásához (szócikk, `data-ref`-ek sorrendben) a függvényeit importáld; az archívumot újra letölteni (`letolt`) **tilos**.
- `eszkozok/bdb_adatblokk.py --javitas-epit`: az `adat/bdb_igehely_javitas.tsv` generátora. A javítósor alakját innen látod; **ne futtasd írással**.
- `eszkozok/lekerdez.py`: a TAHOT és a TAGNT kulcs szerinti lekérdezője (Strong → versek, vers → Strong-ok).

Ha egy lépéshez nincs meglévő szkript, a saját segédkódod a repón kívül fut, és az összesítő megnevezi.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Gépi előkészítés és gyors ítélet (Haiku 5.5)

**A tételek:** az alábbi két fájl azon sorai, ahol `bizonyossag = biztos` és `allapot = uj_jelolt`.
- `naplok/KULSO_DEEPSEEK_BDB_versszam_jeloltek_2026-12-15.tsv`: 223 sor, érvénytelen igehely;
- `naplok/KULSO_DEEPSEEK_BDB_rosszhely_jeloltek_2026-12-16.tsv`: 271 sor, létező, de rossz igehely.

Összesen kb. 494 tétel. Ha a szám eltér, a fájl az irányadó; az eltérést írd az összesítőbe.

**Tételenként kód** (nem modell) gyűjti össze a bemenetet:
- a mi forrásunk szövegrészlete a hivatkozás körül (`nyers_reszlet`, illetve `konkordancia/lexikonok_nyers/DictBDB.json`, a `json_sor` sora), az előző és a következő hivatkozással együtt;
- a nyomtatott BDB (Sefaria) részlete ugyanannál a szócikknél a két horgony-hivatkozás között: `D:\pardes_tanu\bdb\api\*.json`, a szó→fájl napló `D:\pardes_tanu\bdb\lekeresek.tsv`. Csak olvasható, közkincs;
- a TAHOT versszövege és Strong-számai a hivatkozott és a javasolt versben: `konkordancia/TAHOT_kivonat.tsv`, magyar könyvnév-alak, pl. `Zsolt 13:3`;
- a KJV↔MT számozási eltérés, ha van: `konkordancia/LXX_versificacios_terkep.tsv`, `konkordancia/Karoli_versmegfeleltetes.tsv`.

**A Haiku tételenként ítél:**
- `jo`: a javasolt vers a helyes, mert a Sefaria ugyanott azt adja, és/vagy a Strong a TAHOT szerint ott áll, a hivatkozottban nem;
- `elvet`: a forrás hivatkozása helyes, vagy a javaslat rossz;
- `nem_eldontheto`.

Minden ítélethez egy mondatnyi tanú tartozik.

**Kimenet:** `naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_1_2026-12-16.tsv`.

**Megállás:** ha a Sefaria-archívum nem olvasható, a futás itt megáll, és ezt jelenti. Sefaria-tanú nélkül a második kéz nem független.

### 2. Újraítélet a nem egyértelmű tételeken (Sonnet 5.5)

**Mely tételek:** amelyeknél
- a Haiku ítélete `elvet` vagy `nem_eldontheto`, vagy
- a Sefaria-horgony és a TAHOT-tanú ellentmond egymásnak (kód állapítja meg).

A Sonnet ugyanazt a bemenetet kapja, a Haiku ítéletét **nem**.

**Kimenet:** `naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_2_2026-12-16.tsv`.

**Megállás:** ha a tételek száma meghaladja a 150-et, a futás előbb a keretet becsüli meg, és ha a becslés a 8 USD-s határon túl vinné, csak az első 150 tételt ítéli meg, a többit jelöli.

### 3. Összevetés és végső lista (kód, modell nélkül)

Tételenként a második kéz végső ítélete: a Sonnet ítélete, ahol volt; különben a Haikué. Összevetés az első kézzel (a DeepSeek javaslatával):
- `egyezik`: mindkét kéz `jo`, ugyanarra a versre → **bevihető**;
- `elter`: más vers, vagy `elvet` → **nyitott marad**;
- `nem_eldontheto` → **nyitott marad**.

## Kimenet

**1–2. lépés**, TSV oszlopai:

```
forras_fajl	strong	json_sor	forras_hivatkozas	javaslat	itelet	tanu	modell	proveniencia
```

A `proveniencia` alakja: `scope=<forrásfájl> biztos uj_jelolt | forras=DictBDB.json; Sefaria-archívum; TAHOT_kivonat.tsv | modell=<tényleges modellazonosító> | ts=<ÉÉÉÉ-HH-NNTÓÓ:PP>`.

**3. lépés:** `naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_vegso_2026-12-16.tsv`, az előző oszlopok plusz `elso_kez_javaslat` és `osszevetes` (`egyezik` / `elter` / `nem_eldontheto`).

## Összesítő

`naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_2026-12-16.md`:
1. **Fejléc:** `KÜLSŐ VÉLEMÉNY (Anthropic API, második kéz) | modellek=<1. lépés>, <2. lépés> | koltseg_usd=<a usage-ből számolt összeg> | ts=…`
2. **Számok:** tétel; Haiku jó / elvet / nem eldönthető; a Sonnethez került; végül egyezik / eltér / nem eldönthető; forrásfájlonként külön.
3. **A Zsolt 13:8 (H5315) tétel sora:** ez a próbaeset. A helyes vers a Zsolt 13:3; ha a futás nem ezt adja, a módszer hibás.
4. **Tíz eltérő tétel mintának:** a mi részletünk, a Sefaria-részlet, a két javaslat.
5. **Költség lépésenként**, és ha a futás a keret miatt megállt, hol.
