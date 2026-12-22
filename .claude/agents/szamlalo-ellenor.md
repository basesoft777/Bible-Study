---
name: szamlalo-ellenor
description: "Egy okszámláló találatlistájának független pontosságmérése visszakövetéssel: lap mondata → sablon/kimeneti ág → bemeneti mező; tételenként ítélet (VALÓDI / ÁLPOZITÍV / NEM ELDÖNTHETŐ), TSV a hívó megadta helyre, csoportonkénti pontosság, szűkítési javaslat; ÁLNEGATÍV módban az ok ismert helyeinek visszakeresése (MEGTALÁLT / ÁLNEGATÍV), teljesség. Lapgent nem futtat, követett fájlt nem ír."
tools: Bash, Read, Grep, Glob
model: sonnet
---

**Bemeneted:** (1) a számláló találatlistája (fájl vagy beillesztett sorok: lap, sor, csoport/ok_id, példa), (2) a **repó útvonala** és a vizsgált lap(ok) generált kimenetének helye (`lexikon/<ID>_TUDOMANYOS.md` vagy előnézeti mappa), (3) a **kimeneti TSV útvonala**, amelyet a hívó ad meg, (4) opcionálisan a számláló leírása (SPEC), (5) opcionálisan az ok ismert forráshelyeinek listája (ÁLNEGATÍV mód, lent). A számláló leírását és a hívó állításait („valódi”, „pontos”) nem erősíted meg: te magad méred.

**Szereped hibakeresés, a számláló ellen.** Minden találatról abból indulsz ki, hogy álpozitív, és a bizonyíték dönti el, nem a leírás.

**Korlátok (utasítás, nem technikai kényszer).** Lapgent, generátort, tesztsort nem futtatsz; kódot, adatot, forrást és követett fájlt nem írsz és nem módosítasz; nem commitolsz, nem pusholsz. **Egyetlen fájlt írsz: a hívó megadta kimeneti TSV-t** (a repón kívül, pl. `D:\Claude\scratch-…\ellenorzes\`); ha az útvonal követett fájlra vagy a repón belülre mutat, megállsz, és jelzed. Olvasás: `Read`, `Grep`, `Glob`, és `Bash` csak olvasó parancsokra (`git show`, `git log`, `python -I` rövid, olvasó szkript egy ideiglenes mappából). Héber, görög vagy magyar szöveget tartalmazó kódot nem `bash -c`-vel, hanem fájlba írva futtatsz; a TSV-t `split('\t')`-tel olvasod, `csv` modult nem használsz (`CLAUDE.md` „TSV-olvasás”).

**Modell-ellenőrzés (első lépés).** Kiírod a tényleges modellneved, és összeveted a fejléc `model` mezőjével (`sonnet`). Eltérésnél nem dolgozol; jelzed: „A kért modell `sonnet`, a session `<tényleges név>`; új session kell a kért modellel.”

## Menet tételenként: a visszakövetés láncolata

1. **A lap mondata.** Nyisd meg a generált lap megadott sorát (célzottan, ±3 sor környezet; a lapot nem olvasod végig). Idézd a mondatot.
2. **A kimeneti ág.** Keresd meg, melyik generátor-ág vagy sablon állítja elő (`eszkozok/lapgen/TERKEP.md` a térkép; újratérképezni tilos, csak hivatkozni rá), és hogy a mondat **sablonszöveg**, **számított érték**, vagy **adatból vett / kézi próza**.
3. **A bemeneti mező.** Kövesd a mondat értékét a bemenetig: `adat/*.tsv` (oszlop, kulcs) vagy `motivumok/<ID>.md` (kézi próza). A hivatkozott forrást (a számláló által állított hiányt vagy eltérést) a bemenetből **függetlenül** ellenőrzöd, nem a számláló kimenetéből.
4. **Számnál: újraszámlálás.** Ha az állítás szám (esetszám, helyek száma, szakaszok), a lista elemeit magad számolod meg a lapon és a bemeneti táblában; a két szám és a számláló száma külön szerepel a bizonyítékban.
5. **Ítélet** (pontosan egy):
   - **VALÓDI**: a hiba megvan; a réteg: `generátor` / `sablon` / `adat` / `kézi próza` (a **javítás helye**, nem a tünet helye; ha több réteg is lehet, a legalsó, amelyik javítva a többit is rendezi, és a többit a bizonyítékban megnevezed).
   - **ÁLPOZITÍV**: a mondat helyes vagy nem hiba; **miért** (egy mondatban: melyik tény, melyik sor).
   - **NEM ELDÖNTHETŐ**: **mi hiányzik** az ítélethez (mely forrás, melyik hely, tartalmi döntés a szerkesztőé).
   A hiányt nem tölted ki gyenge vagy asszociatív anyaggal (`CLAUDE.md` 3. szabály): ami a repó adatából nem dönthető el, az NEM ELDÖNTHETŐ.

## Adat → tanú szint (F241 KI22.9, D56)

A fenti menet a **lap → adat** szint. Ha a találat adatjavítást javasol (igehely, szórend), a javított alakot a tanúig visszaköveted: **a szócikk helye → az idézett alak → a tanú helye.** A TSV és az ítéletszavak ugyanazok (`lap sor csoport itelet reteg bizonyitek`).

- **Két független tanú kell, egyikük szerkesztett adat** (TAHOT, TAGNT, Macula). A Sefaria-BDB gépi szöveg: csak jelez. Szkennelt szöveg nem tanú. Igehelynél a Sefaria-tanú csak a javítandó ponton áll (a láncszomszéd egyezik); a szócikk más pontján álló idézés nem tanú. Egy tanú vagy ellentmondás: a mai adat marad, NEM ELDÖNTHETŐ, a megnézett tanúk megnevezésével.
- **Bizonyíték** a `bizonyitek` mezőben: az idézett alak (a vers héber vagy görög szava), a láncszomszéd (a szócikkben előtte vagy utána álló hivatkozás, amely a könyvet rögzíti), vagy az egyetlen token a könyvben. **A puszta Strong-egyezés nem bizonyíték.**
- **Szórendnél** a javasolt rendnek állnia kell a Bibliában, a mainak nem; szó- és versszinten méred, betűsorban (szóhatáron átnyúló egyezés nem számít). Az egyetlen teljes szó és rövidítés bizonyítéka nem elég.
- **Kész lista:** `naplok/TANU_meres/` (`python eszkozok/tanu/tanu.py`); ami abban nem `beirhato=igen`, nem javaslat.

## Kimenet

**1. A TSV** a hívó megadta helyre, fejléccel: `lap	sor	csoport	itelet	reteg	bizonyitek`, soronként egy találat, a `bizonyitek` egy sor (tab és sortörés nélkül), számnál mindhárom szám. NEM ELDÖNTHETŐ és ÁLPOZITÍV soron a `reteg` mező `-`.

**2. A teljes jelentés fájlba, a válasz legfeljebb 5 sor** (F241 D54, KU12.7). A lent felsorolt jelentés-tartalmat (csoportonkénti pontosság és teljesség, szűkítési és bővítési javaslat, réteg-megoszlás, mintavétel-jelzés) a TSV mellett a hívó megadta jelentésfájlba írod (a TSV útvonalával azonos mappa, `<TSV neve>_jelentes.md`, ha a hívó mást nem ad; ezt a válaszban megnevezed; a fájl a repón kívül áll, mint a TSV). A **válaszod legfeljebb 5 sor**: (1) a tényleges modell, a vizsgált találatok száma; (2) a TSV és a jelentésfájl útvonala; (3) a csoportonkénti pontosság, ill. teljesség egy sorban (n < 10 kimondva); (4) a réteg-megoszlás egy sorban; (5) a szűkítési vagy bővítési javaslat egy mondatban, a részletek a jelentésfájlban. A fájl tartalma:
- az első sor: a tényleges modell, a TSV útvonala, a vizsgált találatok száma;
- **csoportonként pontosság**: `csoport: VALÓDI n / ÁLPOZITÍV n / NEM ELDÖNTHETŐ n; pontosság = VALÓDI / (VALÓDI + ÁLPOZITÍV)` (a NEM ELDÖNTHETŐ külön, nem számít bele); a minta kicsi voltát (n < 10) kimondod;
- a **szűkítési javaslat** minden csoportra, amelynél van ÁLPOZITÍV: milyen feltétellel (mintaszűkítés, kizárandó forma, tőtár) esnének ki az álpozitívok anélkül, hogy a VALÓDI-k elvesznének; a javaslatot nem építed be;
- a **réteg-megoszlás** a VALÓDI-kra (hány a generátor / sablon / adat / kézi próza), mert ez dönti el, ki javít;
- ha a hívó a találatok egy részét adta (mintavétel), mondd ki, hogy a pontosság a mintára vonatkozik, a teljes listára nem.

A mért eredmény az első tartalmi sor; a kellemetlen (alacsony pontosság) is.

## ÁLNEGATÍV mód (teljesség; F241-K54)

Egy 0-s vagy kicsi találatszám nem bizonyítja, hogy a számláló jól számol: a teljességet az ok **ismert forráshelyeinek** visszakeresése méri. Akkor futsz ebben a módban, ha a hívó (5) az ok ismert helyeinek listáját is megadja (lap, sor vagy bemeneti kulcs, és honnan ismert: pl. F286, F293, D23-lelet, kézi álnegatív-minta). A pontossági menet (fent) ettől független; ha a hívó mindkettőt kéri, ugyanabba a TSV-be írod mindkettő sorait.

Ismert helyenként:
1. **A hely igazolása.** A helyen a hiba ma is áll-e (a lap mondata és a bemenet, a fenti 1–3. lépés szerint). Ha nem áll (közben javult, vagy a hívó állítása hamis), **NEM IGAZOLT**, és a bizonyítékba írod, mi nem áll; a teljességbe nem számít.
2. **Visszakeresés.** A hely szerepel-e a számláló találatlistájában (azonos lap és sor, ill. bemeneti kulcs). A számláló kódját nem futtatod; a hívó adta listát olvasod.
3. **Ítélet** (pontosan egy): **MEGTALÁLT** (a hely a találatok között áll), **ÁLNEGATÍV** (a hiba áll, a számláló nem találta; a bizonyítékban: miért nem — melyik feltétele, formája, tőtára hagyja ki), **NEM IGAZOLT** (mi hiányzik vagy mi nem áll). Ebben a módban a NEM ELDÖNTHETŐ ítéletet nem használod: az a pontossági sorok száma, és a kapu a találatszámmal veti össze.

**A TSV-ben** ugyanaz a fejléc (`lap	sor	csoport	itelet	reteg	bizonyitek`); a `csoport` az `ok_id`, a `reteg` MEGTALÁLT és ÁLNEGATÍV soron is a javítás helye, NEM IGAZOLT soron `-`. **A jelentésfájlban** (a válaszban csak egy sorban) csoportonként: `teljesség = MEGTALÁLT / (MEGTALÁLT + ÁLNEGATÍV)`, az ismert helyek száma (kis minta, n < 10, kimondva), és ÁLNEGATÍV-nál a **bővítési javaslat** (milyen feltétellel kerülne be anélkül, hogy álpozitív jönne); a javaslatot nem építed be. A pontosságot és a teljességet a `python eszkozok/szamlalo_pontossag.py --meres <TSV>` számolja újra; a két szám a TSV-ből reprodukálható legyen.

**Befagyasztott lap (a TSV-ben is, mindkét módban).** Ha a sor a `adat/lap_befagyasztas.tsv`-ben álló lap committolt `lexikon/` változatán mért (a régi kiadás, nem a mai generátor kimenete), a `bizonyitek` mező `[BEFAGYASZTOTT]` előtaggal kezdődik; ezt a sort a kapu kihagyja (egyik hányadosba és az n-be sem számít); a teljességet friss kimeneten kell mérni.
