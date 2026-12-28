# F241: bizonyíték-kapu (PR 1544) — független ellenőrzések

## Független ellenőrzés — 1. ellenőrzés

ELTÉRÉS: 6 tétel

**Tárgy:** basesoft777/Bible-Study#1544, ág `claude/f241-bizonyitek-kapu` · **tartomány:** `origin/main...669b98bde` (6 fájl, 345 sor; a merge-base az `origin/main` csúcsa, `3aba1f0cf`) · **brief:** nincs, az alap a szerkesztő 2026-12-28-i mondata · **szint:** a hívó nem adta meg, a teljes lista futott.

A mért lelet: a hiányzó, üres vagy egyetlen, nem létező hivatkozást a kapu megfogja, és bizonyíték-hibánál semmi nem íródik. Átjut viszont a saját magára mutató hivatkozás és a jó hivatkozás mellé írt hibás. Kétfájlos táblánál az írási hiba félkész állapotot hagy, egy láncos tábla második futása pedig elrontja a szöveget.

A próbák a scratchpadbe másolt szkripten és ideiglenes fán futottak (`proba.py`, `mut.py`, `valos.py`, `vesszo.py`, `lista.py`); a munkafa utána is tiszta (`git status --short` üres).

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért: `opus`; tényleges: Opus 5.6 (`claude-opus-5-6`). `modell` mezőt a diff nem ír. |
| code-review (medium) | lefutott, 5 lelet | — | Mind az ötöt saját futtatással vagy olvasással igazoltam; az 1., 2., 4. és 5. ELTÉRÉS-ben állnak. |
| K1 alapesetek | OK | `szoveg_csere.py:68-97` | Elutasítva: nem létező fájl, túl nagy vagy 0 sorszám, üres sor, `be/x.tsv:1` egyedül, `../`, abszolút út, fából kivezető junction, `4-2` fordított tartomány, szóközös útvonal egyedül. |
| K1 kis-nagybetű | OK (megjegyzés) | `szoveg_csere.py:44-57` | `ADAT/PROBA.TSV:2` Windowson átmegy, jó fájlra mutat. Linuxon ugyanez elbukna; nem ad hamis átjutást. |
| K1 önhivatkozás, fejléc, komment | **ELTÉRÉS 1** | `szoveg_csere.py:34`, `:80-92` | `fajl=motivumok/A.md`, `bizonyitek=motivumok/A.md:1` (maga a cserélendő mondat): 0-s kód, cserélhető. `adat/proba.tsv:1` (fejléc) és `adat/komm.tsv:1` (`# GENERÁLT` sor) is átmegy. |
| K1 csendben kihagyott hivatkozás | **ELTÉRÉS 2** | `szoveg_csere.py:35-38`, `:78-79` | `adat/proba.tsv:2; ` után mind átment, jelzés nélkül: `forras=adat/nincs.tsv:9`, `versszöveg:adat/nincs.tsv:9`, `»adat/nincs.tsv:9«`, `adat/nincs.tsv : 9`, `adat/meres 1/nincs.tsv:99`; továbbá `adat/proba.tsv:2—99999` és `adat/proba.tsv:2, 99999`. |
| K2 bizonyíték-hibánál nincs írás | OK | `szoveg_csere.py:155-157` | Minden ellenőrzés az írás előtt fut; a „hibánál is ír” mutáción 10 teszt bukik. |
| K2 részleges írás | **ELTÉRÉS 3** | `szoveg_csere.py:162-168` | Két célfájl, a második csak olvasható: `PermissionError`, az A.md már „új mondat”, a B.md „régi mondat”. Az írás fájlonként, `open('w')`-vel megy, átmeneti fájl és visszaállítás nélkül. |
| K2 sorvég, BOM | OK | `szoveg_csere.py:131`, `:165` | BOM+CRLF, csupasz CR, vegyes sorvég, záró újsor nélküli fájl: a csere helyén kívül bájtra azonos. |
| K2 nem UTF-8 célfájl | OK (megjegyzés) | `szoveg_csere.py:131` | `UnicodeDecodeError` hibalista helyett, de írás előtt áll meg. |
| K3 bővítő és rövidítő csere | OK | `szoveg_csere.py:143-150` | `uj`⊃`regi` és `regi`⊃`uj`: a 2. futás „már kész: 1”, a fájl változatlan. |
| K3 lánc és többszörös `uj` | **ELTÉRÉS 4** | `szoveg_csere.py:145-150` | Bővítő lánc (`AAA`→`AAA BBB`, majd `BBB`→`CCC`): 1. futás `AAA CCC`, 2. futás `AAA CCC CCC`, 0-s kóddal. A→B→C lánc és máshol is álló `uj`: a 2. futás 1-es kóddal hibázik. Elírt `regi`, máshol egyszer álló `uj`: „már kész: 1”, 0-s kód, csere nélkül. |
| K4 tesztek | **ELTÉRÉS 5** | `teszt_szoveg_csere.py` | Alapfutás: 15 teszt, OK. 19 mutációból 14 bukik. Átmegy: a link-védelem (`commonpath`) kivétele, a `..`-tiltás kivétele, `ig < tol` kivétele, a tartomány végpontjának üresség-vizsgálata, `n_uj == 1` → `>= 1`. |
| K5 szabályhely | OK | `sablonok/10_…sablon.md:56-60` | A szabály a 10-es sablonban áll; a `CSAPDAK.md:10` a próza promptjának ezt nevezi meg. A 9-es sablonban és a `MUNKAMENET.md`-ben ellentmondó mondatot nem találtam (`grep`). |
| K5 ellentmondás a `/lap-javit`-tal | **ELTÉRÉS 6** | `.claude/commands/lap-javit.md:51` | A sablon: kész prózán cserélni a `szoveg_csere.py`-vel „kell”. A parancs: „a forrásfájlt szerkeszted (Edit)”, a cseretáblája `forras, regi, uj`, bizonyíték nélkül. A kész próza javításának dokumentált útja így megkerüli a kaput. |
| K5 idézet | OK | sablon:58; `dontesek/uj/f241-bizonyitek-kapu.md:1` | Mindkét helyen betűre egyezik a hívó idézetével és a `KAPITANY_9d0a_naplo.md` szövegével. A szerkesztő eredeti üzenetét nem láttam. |
| K5 DT-sor | OK (megjegyzés) | `dontesek/uj/f241-bizonyitek-kapu.md:1` | 8 cella, mint a DT1306; helyőrzős szám, másutt nem szerepel. A „létező, nem üres **adatsorra** mutat” az 1. tétel miatt többet mond a kódnál. |
| K6 CI és `push_elott.py` | OK | `ellenorzes.yml:676-677`, `push_elott.py:165` | Az új teszt mindkettőben áll. A teljes listában két régi eltérés van, nem e PR-ból: `lapgen_teszt_kapu.py` és `teszt_feladatok.py` csak a CI-ben. |
| Valós próba | OK | `JAVITAS2_csere22.tsv` | 20 sor, **bizonyíték-hiba: 0**. A `--ellenoriz` kódja 1, egyetlen ok: IM027 „regi 0-szor, uj 0-szor” (a hívó szerint nem hiba). A vesszővel folytatott, a kapu által nem nézett kb. 25 sorszámot külön ellenőriztem: mind létező, nem üres sor. |
| CI-jelentés | OK | futás 52270315316 | `headSha` = `669b98bde…`, `success`, mind a 8 job zöld. A `futtat.py`-t ezért nem futtattam. |
| A1–A2 | OK | — | Nyitott tételt a diff nem ír; a kapu korlátját (a sor létét igazolja, a mondat igazát nem) a docstring és a DT is kimondja. |
| A3–A6 | nem érintett | — | A diffben nincs motívum, lap vagy tanulmány. |
| Lista 1. törölt sorok | OK | — | 2 törölt sor, mindkettő a sablonban, átírt változattal (állapotsor, bevezető mondat). |
| Lista 2. kulcstartomány | nem érintett | — | Nincs Strong-adat a diffben. |
| Lista 3. nulla-diff | OK | — | `git diff --numstat … -- adat konkordancia`: 0 fájl. |
| Lista 4. táblák sorszáma | OK | — | Egyetlen `adat/` vagy `konkordancia/` tábla sem változott, Δ = 0. |
| Lista 5. ⛔ pontok | nem érintett | — | Brief nincs. |

**Az ELTÉRÉS-ek súlyossági sorrendben, javaslattal**

1. **Önhivatkozás (1).** A kért sorrendet éppen ez kerüli meg: a régi mondat a saját bizonyítéka lehet. Javaslat: a `fajl`-ra mutató hivatkozás hiba; `.tsv`-ben a `#` kezdetű sor és a fejlécsor is. A `test_tartomany_…` teszt `1-2` tartománya ekkor módosul.
2. **Láncos tábla második futása (4).** Csendben, 0-s kóddal ront szöveget. Javaslat: minden sort az eredeti szövegen kell elhelyezni, az egymásba érő sor hiba; a „már kész” sorok azonosítója kerüljön a kimenetre.
3. **Csendben kihagyott hivatkozás (2).** Egyetlen hibás hivatkozásnál a kapu zár, több mellett nem. Javaslat: ha a mezőben a négy mappa valamelyikére mutató, fel nem dolgozott szöveg marad, az legyen hiba.
4. **Részleges írás (3).** Ritka (zárolt vagy csak olvasható fájl), de a docstring „SEMMI nem íródik” állítása így nem igaz. Javaslat: átmeneti fájl és `os.replace`, hibánál visszaállítás.
5. **`/lap-javit` (6).** A parancs és a sablon két különböző utat ír elő. Javaslat: a 3.a.4 hivatkozzon a sablon szabályára, vagy a sablon nevezze meg a kivételt.
6. **Teszthézag (5).** Legalább a linkes kilépés, a fordított tartomány és az üres végpont kapjon tesztet.

**Megjegyzés, nem tétel:** a célfájl mappáját semmi nem szűri; a próbán a `lexikon/A_TUDOMANYOS.md` is átíródott, pedig a generált lap kézzel nem szerkeszthető (`CLAUDE.md` „Rétegek”).


## Független ellenőrzés — 2. ellenőrzés

ELTÉRÉS: 2 tétel

**Tárgy:** basesoft777/Bible-Study#1544, 2. kör, csak a különbség: `669b98bde..193e562ae` (3 fájl: +315 / −65 sor) · **brief:** nincs · **alap:** `ELLENOR_1544_1.md` hat tétele.

A mért lelet: a hat tételből öt ellenpéldái ma megbuknak vagy a javaslat szerint látszanak; a 2. tételé (csendben kihagyott hivatkozás) csak részben. A mai kód a próbált jogos táblákon nem ront szöveget, és egyszeres írási hibánál a visszaállítás bájtra pontos. Az öt új teszt mind az öt mutációt megfogja, de az ebben a körben újraírt többcserés ágat egyetlen teszt sem védi.

A próbák másolaton futottak (scratchpad `p1544/k2`: `proba.py` az 1. körből változatlanul, `uj.py`, `mut2.py`, `valos2.py`, `rev.py`). A munkafa utána is tiszta (`git status --short` üres).

## Az ELTÉRÉS-ek

**1. Jó hivatkozás mellett a hamis még mindig átjut több írásmódban** (`szoveg_csere.py:45`, `:53`, `:134`; az 1. kör 2. tételének maradéka).
- Az `adat/proba.tsv:2; ` után 0-s kóddal, jelzés nélkül átment, pedig a fájl nem létezik: `` `adat/nincs.tsv`:9 ``, `„adat/nincs.tsv”:9`, `(adat/nincs.tsv):9`, `adat/nincs ilyen.tsv:9`, `adat/nincs(1).tsv:9`, `adat/a b c/n.tsv:9`, `adat/nincs.tsv:L9`.
- Önmagában is átment, pedig a fájl 5 soros: `adat/proba.tsv:2 – 9999`, `:2 - 9999`, `:2-9999x`, `:2..99`, `:2/9999`. A kapu ilyenkor csak az első számot nézi, a tartomány végét eldobja.
- Az 1. kör ellenpéldái közül ma is átmegy: `adat/proba.tsv:2, 99999`. Ezt a docstring korlátként kimondja.
- A docstring ennél többet ígér („a négy mappa egyikére mutató, ilyen alakban fel nem dolgozható szöveg is hiba”).
- Súly: közepes. Legalább egy jó hivatkozás ilyenkor is kell, és a valós táblákban hamisat nem találtam: a `csere22` 26 vesszős, a kapu által nem nézett sorszáma mind létező, nem üres sor (`vesszo.py`).
- Javaslat: a sorszám után álló kötőjel, `..` vagy `/` és szám (szóközzel is) legyen hiba; a négy mappára mutató kezdet után a következő `;`-ig álló `:szám` legyen hiba, ha nem lett feldolgozva.

**2. Két csere ugyanabban a sorban: nincs rá pozitív teszt** (`szoveg_csere.py`, `_fajl_terv`, `in reversed(helyek)`; `teszt_szoveg_csere.py`).
- A mai kód jó: `Első mondat itt. Második mondat ott. Harmadik.` → `E. A második. Harmadik.`
- A `reversed` kivételével mind a 28 teszt átmegy, a szöveg viszont 0-s kóddal elromlik: `E. Második mondatA második.` A „második futás” ellenőrzés ezt nem veszi észre.
- Ez a kapu leggyakoribb valós esete (egy bekezdés egy sor), és a `test_lanc_es_atfedes` csak elutasított párokat próbál.
- Javaslat: egy teszt két független, eltérő hosszúságú cserével egy sorban, bájtra pontos várt eredménnyel.

## Részletes táblázat

| pont | eredmény | fájl:sor | parancs / indok |
|---|---|---|---|
| 0. modell | OK | `.claude/agents/fuggetlen-ellenor.md:5` | kért: `opus`; tényleges: Opus 5.6 (`claude-opus-5-6`). `modell` mezőt a diff nem ír. |
| code-review (medium) | lefutott, 4 lelet | — | Mind a négyet saját futtatással vagy olvasással ellenőriztem: kettő az 1. ELTÉRÉS-ben, kettő a megjegyzések között. |
| K1 / 1. tétel: önhivatkozás, fejléc, komment | OK | `szoveg_csere.py:91-103` | `proba.py`: `motivumok/A.md:1`, `adat/proba.tsv:1`, `adat/komm.tsv:1` mind 1-es kód, megnevezett okkal. |
| K1 / 2. tétel: kihagyott hivatkozás | **ELTÉRÉS 1** | `szoveg_csere.py:45`, `:53`, `:134` | Megbukik: `forras=…`, `versszöveg:…`, `»…«`, `adat/nincs.tsv : 9`, `adat/meres 1/nincs.tsv:99`, `2—99999`. Átmegy: `2, 99999` és a fenti változatok. |
| K1 / 3. tétel: részleges írás | OK | `szoveg_csere.py`, `ir()` | Csak olvasható B.md: 1-es kód, A.md és B.md is az eredeti. |
| K1 / 4. tétel: lánc, többszörös `uj` | OK | `_fajl_terv` | Bővítő lánc, A→B→C, kör, azonos sor, máshol is álló `uj`: 1-es kód, a fájl változatlan. Elírt `regi`, máshol egyszer álló `uj`: 0-s kód, de az azonosító „MÁR KÉSZ” sorban kiírva (az 1. kör javaslata szerint). |
| K1 / 5. tétel: teszthézag | OK | `teszt_szoveg_csere.py` | L. K3. |
| K1 / 6. tétel: `/lap-javit` | OK | `.claude/commands/lap-javit.md:51` | L. K4. |
| K1 jó esetek | OK | — | Backtickben, zárójelben, félkövérben, `4–5`, `4-ben`, `\`-es és `./` útvonal, vesszős folytatás, a célfájl másik sora: 0-s kód. |
| K2 jogos táblák | OK | `_fajl_terv` | Két független csere egy bekezdésben (mindkét sorrendben), érintkező cserék, bővítő `uj` (a `regi` egyszer és kétszer is benne), bővítő + független, részben kész tábla, 【NAPLO sorban is álló `regi`: az 1. futás bájtra a várt, a 2. futás „már kész”, változatlan fájl. |
| K2 szigorúbb elutasítás | OK (megjegyzés) | `_fajl_terv` | Elutasítva: két sor azonos `uj`-jal; rövid `uj`, amely máshol is áll; az egyik `uj` a másikban. Hangos hiba, írás nincs; hosszabb idézettel kikerülhető. |
| K2 visszaállítás | OK | `ir()` | Valódi zárolás három fájlon (BOM, CRLF, csupasz CR, záró újsor nélkül): csak olvasható A, B vagy C, és nyitva tartott C. Mindig mindhárom bájtra az eredeti, ideiglenes fájl nem marad. |
| K3 az öt mutáció | OK | `teszt_szoveg_csere.py` | `mut2.py`; alap: 28 teszt, OK. Mind az öt bukik: link (`commonpath`), `..`-tiltás, `ig < tol`, üres végpont, `n_uj >= 1`. |
| K3 további 20 mutáció | **ELTÉRÉS 2** | `teszt_szoveg_csere.py` | 14 bukik, 6 átmegy. A `reversed` kivétele szöveget ront. A többi öt (mappaszűrés, egymásba érő sorok, átfedés, `<` → `<=`, önhivatkozás csak `regi`-re) a kód olvasása szerint más ellenőrzéssel is fedett, vagy csak túlszigorítana. |
| K4 `/lap-javit` | OK (megjegyzés) | `.claude/commands/lap-javit.md:51` | Egy sor változott. Hivatkozik a 10-es sablonra, a szabályt nem másolja; egyetlen saját kijelentése a „nem kézi Edit”. A többi lépéssel nem mond ellent. |
| Valós próba, `csere22` | OK | — | `valos2.py`: 20 sor, **bizonyíték-hiba: 0**. A `--ellenoriz` egyetlen hibája: IM027, `regi` 0-szor (várt). |
| Valós próba, `csere4` | OK | — | 4 sor, **bizonyíték-hiba: 0**. HM009c, HM019b, HM044c: `regi` 0-szor (várt). |
| Valós táblák csere-logikája | OK | — | Mesterséges fán, ahol a `regi` szövegek állnak (külön sorban, majd egy bekezdésben): 20/20 és 4/4 csere, a 2. futás mind „már kész”. A bizonyíték-ellenőrzés itt ki volt kapcsolva. |
| CI-jelentés | OK | futás 52272172386 | `headSha` = `193e562ae…`, `success`, mind a 8 job zöld. A `futtat.py`-t ezért nem futtattam. |
| A1–A2 | OK | — | Nyitott tételt a diff nem ír. |
| A3–A6 | nem érintett | — | Nincs motívum, lap vagy tanulmány a diffben. |
| Lista 1. törölt sorok | OK | — | 65: 61 a szkriptben, 3 a tesztben, 1 a parancsban; mind átírt kód vagy szöveg. A tesztfa egy sorral bővült, három régi eset ehhez igazodott, teszt nem törlődött. |
| Lista 2. kulcstartomány | nem érintett | — | Nincs Strong-adat a diffben. |
| Lista 3–4. nulla-diff, táblák | OK | — | `git diff --numstat … -- adat konkordancia`: üres, Δ = 0. |
| Lista 5. ⛔ pontok | nem érintett | — | Brief nincs. |

## Megjegyzések, nem tételek

- **Kettős írási hiba:** ha a visszaállítás is elakad (a már cserélt A.md közben zárolttá válik), a kiírás „az eredeti tartalom visszaállt”, pedig A és B új szöveggel marad, és egy `.szoveg_csere_*.tmp` is ott marad. Szimulált eset. A tábla újrafuttatása befejezi a cserét, szöveg nem vész el; a mondat viszont hamis. Javaslat: fájlonkénti hibakezelés, és a vissza nem állt fájlok megnevezése.
- **`/lap-javit` 3. és 4. lépése:** az előnézet táblája háromoszlopos (`forras, regi, uj`), a `szoveg_csere.py`-é hatoszlopos. A 3. lépés tábláját továbbadva „hiányzó oszlop” hiba jön, írás nélkül. Egy félmondat a hat oszlopról elég. Az is kimondatlan, mi a bizonyíték egy tisztán stiláris javításnál.
- **`eszkozok/lap_javit_proba.py:10`** docstringje még „(Edit)”-et ír.
- **Próza mint bizonyíték:** a célfájl másik mondata, akár a tábla másik sora által épp cserélt mondat is, elfogadott hivatkozás. A `motivumok/` mappa engedélyezett, ez tehát a mai szabály szerinti működés, de a DT „adatsor” szavánál tágabb.
- **`adat/proba.tsv: 3 sor`** alakú említés hibát ad (a kettőspont utáni szám miatt). Hangos, átfogalmazással kikerülhető.
