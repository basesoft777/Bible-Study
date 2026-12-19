# Feladat a DeepSeeknek — a push előtti kapu gyorsítása: a célzott futás szivárgásai, gyorsítótár és rövid sáv, előtte–utána méréssel (egymásra épülő csomag; csapatmód), 2026-12-17

**Csak ezt a feladatfájlt hajtsd végre; más kérdésfájlt ne kezdj el.**

*Kiadta: az F241 orkesztrátora, a szerkesztő kérésére („Túl nagyra nőtt a gépsor/gépsor teszt nem kellene ezt felülvizsgálni?”, majd: „ha csak megmérjük mennyivel vagyunk előre? most is megmérted…”, 2026-12-17).* ***Ez nem felmérés, hanem gyorsítás.*** *A mérés megvan, a feladat a javítás és a hatás bizonyítása.*

**A mért kiindulás** (a gép sorának naplója, az elmúlt 30 nap; `python eszkozok/gepsor.py naplo --nap 30`):

| futás | darab | összesen | átlag | várakozás összesen |
| --- | ---: | ---: | ---: | ---: |
| `push_elott.py` teljes kapu | 60 | 1 270 perc | 21,2 perc | 145 perc |
| `push_elott.py --helyi-lapgen` | 5 | 393 perc | 78,6 perc | 15 perc |
| F251 lapgen-tesztsor | 25 | 188 perc | 7,5 perc | 8 perc |
| E2–E39 | 94 | 182 perc | 1,9 perc | 15 perc |
| F217 generált nézetek | 105 | 56 perc | 0,5 perc | **373 perc** |

**A célzott futás logikája már megvan** a `eszkozok/push_elott.py`-ban (1 428 sor):

- `erintett_lepesek`, `gyors_lepesek`, `csak_dokumentum_pr`, `dokumentum_diff`;
- `lapgen_teszt_kell`, `f251_kell`, `lap_erintes`;
- a „zöld jegyzés” gyorsítótár: `zold_utvonal`, `zold_beolvas`, `zold_ment`, `gyors_pont`.

A teljes kapu átlaga mégis 21 perc. **A feladat a szivárgások megkeresése és elzárása, nem új rendszer.**

## Csapat és feladatgráf (`/agent-teams`, kézi jóváhagyással)

**Az előző csapatfutás tanulságai** (`f241-heber-sorrend`, 2026-12-16):

- **Két egymástól független feladat egymás után futott,** mert ugyanaz a tag kapta őket; egy tag egyszerre csak egy feladatot tart. Kb. 8 perc veszett el. **Most minden független ág külön tagot kap.**
- **Minőségi kapu nem volt,** minden feladat sima munka lett. **Most a végén** **`review`** **feladat van,** **`pass`** **ítélettel.**
- **Az ítélő lépést a flash-tag végezte.** A mért magyar próbán a DeepSeek ítéletei elnézőek voltak. **Most a flash csak gyűjt, ítéletet és kódot a pro ad.**
- **Az állapotkönyvtár és az ideiglenes mappák a repó gyökerébe kerültek.** A dokumentáció szerint a `stateDir` „könyvtárnév a munkaterületen belül”, külső abszolút útról nem szól, ezért **a** **`.agent-teams/`** **a repóban marad**. Nem commitolható, a végén a kapitány nem törli, csak archiválja; a `.gitignore`-ba vétele külön kis PR. **Minden más ideiglenes mappa a repón kívül van.**

**Tagok** (4, a `maxMembers` alatt):

| tag | modell | `reasoningEffort` | szerep |
| --- | --- | --- | --- |
| `gyujto` | `deepseek-v4-flash` | `medium` | napló és git-történet kigyűjtése, ítélet nélkül |
| `kivalaszto` | `deepseek-v4-pro` | `high` | a szivárgások okai, a kiválasztás és a gyorsítótár javítása, száraz mérés |
| `sorfejleszto` | `deepseek-v4-pro` | `high` | a rövid sáv a gép sorában (`gepsor.py`); független ág |
| `ellenor` | `deepseek-v4-pro` | `high` | `review` feladat a végén |

**Feladatgráf** (a `kind` ott, ahol strukturált):

| feladat | tag | függés | `kind` | a fenti lépés |
| --- | --- | --- | --- | --- |
| t1 gyűjtés: futásonként a változott fájlok és a lefutott lépések | `gyujto` | — | `work` | 1. első fele |
| t2 rövid sáv a gép sorában, tesztekkel | `sorfejleszto` | — | `implementation` | 2. harmadik pont |
| t3 a szivárgás okai | `kivalaszto` | t1 | `work` | 1. második fele |
| t4 a kiválasztás és a gyorsítótár javítása, tesztekkel | `kivalaszto` | t3 | `implementation` | 2. első két pont |
| t5 száraz mérés a 60 futásra | `gyujto` | t4 | `work` | 3. első fele (gépies újraszámolás) |
| t6 valódi mérés, 3 diff × régi és új, a gép során át | `kivalaszto` | t2, t4 | `verification` | 3. második fele |
| t7 ellenőrzés: biztonság, mérés, tesztek | `ellenor` | t5, t6 | `review` | 4. |

**A strukturált feladatok szerződése** (a `docs/usage.md` szerint kötelező mezők):

- **t2, t4 (`implementation`):**
    - `objective`;
    - `acceptance`: a meglévő tesztek zöldek, és minden új kihagyási, illetve sávszabályhoz van teszt;
    - `inScope`: t2-nél `eszkozok/gepsor.py`, `eszkozok/teszt_gepsor.py`; t4-nél `eszkozok/push_elott.py`, `eszkozok/teszt_push_elott.py`, mindkettő a repón kívüli másolatban;
    - `verify`: a két tesztfájl futtatása.
- **t6 (`verification`):** `objective`, `acceptance` (3 diff × régi és új kód, idővel és a lefutott lépésekkel).
- **t7 (`review`):** `objective`, `acceptance` (a biztonság nem csökkent, a megtakarítás a mérésből jön, a tesztek zöldek). Csak `verdict=pass` zárja. `needs_revision` esetén egy javítókör jön, utána az eredmény marad.

**Eszközkorlát tagonként** (a `toolPolicies` a DSH `cordis.patch.yml`-jében; ha nincs beállítva, a személyleírás szabálya érvényes):

- `gyujto`: `allow: [read, glob, grep, bash]`;
- `ellenor`: `allow: [read, glob, grep, bash]`.

Egyik sem ír. Ez nem valódi sandbox.

**Párhuzamosság:** a t1 és a t2 indulásra fut együtt. A t2 (gép sora) a t3–t4-gyel párhuzamos, végig. A t5 (gyűjtő) és a t6 (kiválasztó) a t4 után szintén párhuzamos. A t6 a gép sorát használja, ezért a teljes kapuk ott **sorban** mennek; ez szándékos (egyszerre egy nehéz futás). A t6 indulását ezért nem siettetjük.

**Két tag nem írhatja ugyanazt a fájlt:** a `sorfejleszto` csak a `gepsor.py`-t és a `teszt_gepsor.py`-t, a `kivalaszto` csak a `push_elott.py`-t és a `teszt_push_elott.py`-t módosítja a másolatban. A két részdiff a végén egy diffbe kerül.

**A tagok személyleírásába** szó szerint kerüljön bele: „A repó követett fájljaihoz nem nyúlsz; a másolatban dolgozol; nem commitolsz, nem pusholsz; csak ezt a feladatfájlt hajtod végre.” A `toolPolicies` nem valódi sandbox, ezért a szabálynak minden tagnál ott kell lennie.

## Meglévő szkriptek

| mi | hol |
| --- | --- |
| a push előtti kapu | `eszkozok/push_elott.py`; tesztjei: `eszkozok/teszt_push_elott.py` |
| a gép sora | `eszkozok/gepsor.py` (`allapot`, `naplo`, `futtat`, `--kizarolagos`, `hatul` mód); tesztjei: `eszkozok/teszt_gepsor.py` |
| a gép sorának naplója | `~/.pardes/gepsor_naplo.tsv` (`belep`, `mod`, `vart_perc`, `futott_perc`, `worktree`, `leiras`) |
| a lapgen-tesztsor kapuja | `eszkozok/lapgen_teszt_kapu.py`, `eszkozok/lapgen_gyors_proba.py` |
| a szabály, mi kötelező push előtt | `MUNKAMENET.md` „Menet-ellenőrzés” (csak az érintett szakaszt olvasd); `CSAPDAK.md` „Két gép” |
| a CI | `.github/workflows/ellenorzes.yml` |

## Munkamód — kötelező

- Magyarul írsz.
- A repóban követett fájlt nem módosítasz. A kód egy repón kívüli másolatban készül, a repóba csak a `naplok/` alatti új fájlok kerülnek.
- Nem commitolsz, nem pusholsz, ágat nem váltasz.
- A kódszabályok:
    - UTF-8 `reconfigure`;
    - TSV `split('\t')`, `csv` modul nélkül;
    - magyar szöveget tartalmazó kód fájlból fut.
- **A biztonság nem csökkenhet.** Egy kapu csak akkor maradhat ki, ha bizonyítható, hogy a diff nem érintheti az eredményét. A kihagyás szabályát teszt védi, és a CI-ben futó kapukat nem gyengíted.
- **Nehéz futás** (teljes kapu, lapgen) csak a gép során át megy (`python eszkozok/gepsor.py futtat …`), egyszerre egy.

## A lépések egymásra épülnek; ha egy lépés bizonytalan, állj meg ott

### 1. Hol szivárog a célzott futás? (`gyujto`, majd `megvalosito`)

A naplóból a 60 teljes kapu futás `worktree` és `leiras` mezője alapján, a git-történetből (az ág vagy a merge-elt PR változott fájljai) **futásonként** gyűjtsd ki:

- melyik fájlok változtak;
- a mai `push_elott.py` célzott logikája szerint (`erintett_lepesek`, `csak_dokumentum_pr`, `lapgen_teszt_kell` stb.) mely lépéseknek **kellett volna** futniuk;
- és mi futott ténylegesen: a `leiras` a teljes kaput mutatja.

Ítélet nélkül, gépiesen. Ahol a változott fájlok már nem kideríthetők (törölt ág), azt jelöld.

Ezután a `megvalosito` sorolja okokba, miért futott teljes kapu, ahol célzott is elég lett volna:

- a hívó kifejezetten teljes kaput kért;
- a `zold` gyorsítótár nem talált (miért);
- egy kiválasztó függvény túl tágan illeszt (melyik minta);
- a teljes kapu kötelező a szabály szerint (melyik);
- egyéb.

**Kimenet:** `naplok/KULSO_DEEPSEEK_kapu_gyorsitas_1_szivargas_2026-12-17.tsv` és az okok összesítése.

**Megállás:** ha a futások több mint felénél a változott fájlok nem deríthetők ki, állj meg, és írd le.

### 2. Javítás a másolatban (`megvalosito`)

Az 1. lépés okai szerint, a legnagyobb megtakarítással kezdve:

- **a kiválasztó szivárgások:** szűkebb, de bizonyítottan teljes illesztés;
- **a** **`zold`** **gyorsítótár:** ha a kulcsa túl érzékeny (például a fej-commitra kötött, holott a bemenet nem változott), tartalomalapú kulcs a ténylegesen olvasott bemenetekre;
- **rövid sáv a gép sorában:** a rövid futások (F217 generált nézetek, E2–E39; a naplóban átlag 2 perc alatt) ne várjanak a hosszú, kizárólagos futások mögött, ha a gép memóriája engedi. A `gepsor.py` meglévő `helyek` és `hatul` logikájára építs, ne írd újra.

Minden változtatáshoz teszt a meglévő tesztfájlokban.

**Megállás:** ha egy meglévő teszt elbukik, vagy egy kihagyási szabályt nem tudsz teszttel bizonyítani, azt a részt hagyd ki, és indokold.

**Kimenet:** `naplok/KULSO_DEEPSEEK_kapu_gyorsitas_2026-12-17.diff`.

### 3. Előtte–utána mérés (`megvalosito`, a gép során át)

**Száraz mérés (olcsó):** a javított kiválasztással számold újra az 1. lépés 60 futására, mely lépések futnának. Ebből és a lépések naplózott idejéből becsüld meg a megtakarított perceket.

**Valódi mérés (kevés futással):** három jellemző diffen, a régi és az új kóddal, a gép során át, egyenként:

1. csak dokumentum (`naplok/` vagy `*.md`);
2. adattábla (`adat/*.tsv` egy sora);
3. `eszkozok/` kód, a lapgenen kívül.

Futásonként: idő, lefutott lépések, eredmény. Ez legfeljebb 6 futás; ha a gép sora foglalt, várj.

### 4. Ellenőrzés (`ellenor`, `review`)

Az ellenőr a diffet és a méréseket nézi:

- a biztonság nem csökkent-e: minden kihagyott lépésre van-e bizonyító teszt;
- a mért megtakarítás a mérésből jön-e;
- a tesztek zöldek-e.

Ítélete `pass` vagy `needs_revision` legalább egy lelettel. Egy javítókör után az eredmény marad, ahogy van.

## Összesítő

`naplok/KULSO_DEEPSEEK_kapu_gyorsitas_2026-12-17.md`:

1. **Fejléc:** `KÜLSŐ VÉLEMÉNY (DeepSeek, programozás, csapat) | modellek=<tagonként tényleges> | commit=<HEAD> | ts=…`
2. **A szivárgások okai** darabszámmal (1. lépés).
3. **A javítások,** és ami kimaradt, indokkal.
4. **A mérés:**
    - **száraz:** a becsült megtakarítás percben a 30 napra;
    - **valódi:** a három diff előtte és utána.
5. **Az ellenőr ítélete.**
6. **A csapatfutás adatai (a csapatmód hatékonyságának méréséhez):** tagonként és feladatonként (t1–t7)
    - a modell;
    - a tényleges futásidő (indulás → `completed`);
    - a tokenhasználat a DSH kijelzője szerint: összes, gyorsítótárból, nem gyorsítótárazott bemenet, kimenet;
    - a költség USD-ben, ha a kijelző mutatja.
7. Külön sorban:
    - **a csapat teljes futásideje** és a **párhuzamosan futott idő** (amikor két tag egyszerre dolgozott);
    - **a várakozás**, amikor egy tag a függőségére várt.
8. A csapatállapot (`team.json`) **nem tárol** tokent és költséget, csak tagonként a modellt és a gondolkodási szintet. A tokenszám a tagok saját subsessionjeinek fordulónkénti kijelzőjéről jön, a feladatok ideje a `team.json` időbélyegeiből. Ahol egy adat nem elérhető, azt írd, ne becsüld.
9. **Ami a szerkesztő döntése:** ha a szabály kötelező teljes kaput ír elő, és ez lassít, a szabály változtatását nem te döntöd el, csak javaslod, számmal.
