# Feladat a DeepSeek Prónak — a BDB-kártyák fordított héber szópárjai: javítás-előkészítés (egymásra épülő csomag), 2026-12-16

*Helyreállítva: az előd orkesztrátor (`local_338c998e`), 2026-12-19, a kiadott szöveg szerint. A fájl a `naplok/` alól eltűnt; ez az eredeti 2026-12-16-i kiírás szövege, az orkesztrátor saját beszélgetéséből visszaállítva.*

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („Jöjjön egy következő feladat, ha több lépcsős az egészet add ki. Deepseek előkészités és api keretből”, 2026-12-16). Alap: `naplok/F241_KIADAS_UTANI_TETELEK_2026-12-14.md` a) pont, `HEBER-SORREND-MAGYAR-ATRENDEZ`. A kimeneted **javaslat** (kódjavaslat diff-fájlban, soronkénti döntési javaslat); a repóba az orkesztrátor viszi be, ellenőrzés után.*

**Modell:** fő menet `deepseek-v4-pro`; ha a kliensed alágenst futtat, a tömeges sorolvasáshoz (2. lépés) `deepseek-v4-flash`. **Keret:** a DeepSeek API-keretből.

## A probléma

A BDB héber szövegrészleteinek egy részében a forrás fordított szórendben adja a héber szavakat; ezt egy javítótábla rögzíti (`heber_sorrend` sorok, 16 829 db), és a megjelenítés cserél: a `_sorrend_csere` függvény a magyar szövegben megkeresi a forrásbeli futamot, és a helyes sorrendűre cseréli. **64 sornál a csere nem talál**, ezért az olvasó a magyar kártyán fordított héber szópárt lát. Ebből 15 szándékos kihagyás (beágyazott futam), **49 a hiba**: 4 sor C1-vezérlő karakter miatt (H0637/8, H1980/17, H8034/5, H9000/5), 1 lánc (H5769/14: két egymásba érő pár, `ע עד` → `עד ע` és `ע ׳חק` → `חק ע׳`), és kb. 44 sor, ahol a magyar fordítás átrendezte vagy szétírta a futamot.

## Meglévő szkriptek — ezeket használd, ne írj újat helyettük

| szkript | mire való | mit tilos |
|---|---|---|
| `python eszkozok/hibaok_szamlalo.py --ok heber_sorrend_magyar_atrendez` | a számláló: a 49 hiba és a 15 beágyazott külön sora. **Ez a mérce: 49 → 0.** A függvény: `szamol_heber_sorrend_magyar_atrendez` (`eszkozok/hibaok_szamlalo.py:916`) | — |
| `eszkozok/bdb_rovidites.py` | a csere: `_sorrend_csere` (`:326`), hívója `:322` | a repóban nem módosítod |
| `python eszkozok/teszt_bdb_rovidites.py` | a csere tesztjei | — |
| `python eszkozok/teszt_hibaok_szamlalo.py` | a számláló tesztjei | — |

A korábbi felmérés: `naplok/F241_D20_HEBER_SORREND_magyar_felmeres_2026-12-14.md` és `naplok/F241_D20_HU_ILLESZT_SZEMELYJEL_megallapitas_2026-12-14.md`; ezekből indulj, ne mérd újra, amit már leírtak.

## Munkamód — kötelező

- Magyarul írsz.
- **A repóban egyetlen követett fájlt sem módosítasz.** A kódot egy **repón kívüli másolatban** módosítod és futtatod (másold a teljes `eszkozok/`-t és a számlálóhoz szükséges `adat/` és `konkordancia/` fájlokat egy ideiglenes mappába, vagy állítsd a szkriptek bemenetét a repóra csak olvasásra). A repóba csak az alább felsorolt új fájlok kerülnek a `naplok/` alá.
- Nem commitolsz, nem pusholsz, ágat nem váltasz.
- TSV: `split('\t')` / `'\t'.join()`; a `csv` modul alapbeállítással nem használható. Héber szöveget tartalmazó kódot fájlból futtatsz, nem inline.
- Minden `eszkozok/*.py`-ba írt változtatás megtartja a fájl elején a `sys.stdout`/`sys.stderr.reconfigure(encoding='utf-8')` sort.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Kiinduló mérés
Futtasd a számlálót a repón (csak olvas), és mentsd a 49 hibát és a 15 beágyazottat soronként: Strong, javítósor, a forrásbeli futam, a javított futam, a magyar szövegrészlet a futam körül.
**Kimenet:** `naplok/KULSO_DEEPSEEK_heber_sorrend_1_alap_2026-12-16.tsv`. **Megállás:** ha a szám nem 49 (illetve 15), itt állj meg, és írd le az eltérést.

### 2. Osztályozás soronként
Minden hibás sorra: `C1` (vezérlő karakter a futamban) · `lanc` (egymásba érő párok) · `atrendezve` (a magyar mondat a héber szavakat más sorrendben vagy közbeszúrt szóval idézi; a javított sorrend itt is helyreállítható) · `szetirva` (a futam két külön helyre került; nincs mit egyben cserélni) · `mas` (rövid leírással). Az `atrendezve` és a `szetirva` sorokhoz javaslat: `atrendezve`-nél a magyar szövegben ténylegesen álló futam és a helyes sorrendű megfelelője; `szetirva`-nál `nem_csere` és egy mondat indok.
**Kimenet:** `naplok/KULSO_DEEPSEEK_heber_sorrend_2_osztaly_2026-12-16.tsv`, oszlopai: `strong`, `javitosor`, `osztaly`, `forras_futam`, `javitott_futam`, `hu_futam`, `hu_javaslat`, `indok`.

### 3. Kódjavaslat a C1 és a lánc esetére
A repón kívüli másolatban módosítsd a `_sorrend_csere`-t: (a) **C1**: a csere a futam keresésekor hagyja figyelmen kívül a C1-vezérlő karaktereket (U+0080–U+009F), a kimenetből ne tűnjön el semmi más; (b) **lánc**: az egymásba érő párokat egyszerre cserélje, ne egymás után (az egymás utáni csere a második pár keresését elrontja). Írj a két esetre egy-egy új tesztet a `teszt_bdb_rovidites.py` mintájára. A másolatban futtasd a teljes `teszt_bdb_rovidites.py`-t és a számlálót.
**Kimenet:** `naplok/KULSO_DEEPSEEK_heber_sorrend_3_kod_2026-12-16.diff` (egységes diff a repó mai állapotához képest: `git diff --no-index` vagy `diff -u`; a kód és a tesztek), és a számláló új eredménye az összesítőbe. **Megállás:** ha a változtatás után bármelyik meglévő teszt elbukik, vagy a számláló más okon (nem C1, nem lánc) **több** hibát mutat, mint előtte, ne keress kerülőutat: állj meg, és írd le.

### 4. Az `atrendezve` sorok javítási útja (javaslat, nem végrehajtás)
Döntsd el és indokold, melyik a jobb a 2. lépés `atrendezve` soraira: (a) a csere tanulja meg a magyar szöveg futamát is (második keresési alak), vagy (b) a sorok kapjanak egy kézi javítósort, amely a magyar szöveg futamát rögzíti. A javítótábla alakja (DT445: a tábla a forrás alakját rögzíti, a megjelenítés cserél) az `adat/SEMA.md` megfelelő szakaszában áll. A döntés az orkesztrátoré; te a javaslatot és a várható hibaszámot adod.

## Összesítő

`naplok/KULSO_DEEPSEEK_heber_sorrend_2026-12-16.md`:
1. fejléc: `KÜLSŐ VÉLEMÉNY (DeepSeek, javítás-előkészítés) | modell=<tényleges> | alagens=<tényleges vagy nincs> | commit=<a repó HEAD-je> | ts=…`;
2. az 1. lépés száma (és ha eltért, miért);
3. osztályonként a darabszám (C1 / lánc / átrendezve / szétírva / más);
4. a 3. lépés eredménye: a számláló előtte és utána, a tesztek, a diff mérete;
5. a 4. lépés javaslata indokkal, és a várható végállapot (hány hiba marad, melyik);
6. „Amit nem tudtam eldönteni”.
