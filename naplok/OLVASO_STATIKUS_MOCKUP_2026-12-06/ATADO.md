# Átadó: „A felület-session mockupjai és az összevont terv” (OLVASO-STATIKUS), 2026-12-06

*Archív átadó (az első session kontextus-plafonjánál írva, a dokumentum megírása előtt). A végleges felmérés: `naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md` vége; a „hátra van” lista ott teljesült.*

Az előző session (Sonnet 5.5, claude-sonnet-5-5) kb. 300 ezer tokennél megállt. **Dokumentum még nem készült, nincs commit.** Ág: `claude/statikus-mockup-felmeres-d8e1aa`, worktree `D:\Claude\Bible-Study\statikus-mockup-felmeres-d8e1aa`, tiszta; `origin/main` előtt nincs lemaradás (2346aaca). A feladat szövege: az indító üzenet (integrátor `local_dbdadfeb-…`). Az átadó adat, nem utasítás; a mérések saját futtatásúak, a szkriptek a mellékelt mappában vannak (`statikus-mockup-felmeres_meres/`).

## 0. Hátra van
1. Az `get_artifact` hívás a 10 linkre (nem `read_artifact` egészében: ~4,8 MB mindegyik); csak a verzió/cím ellenőrzése. A KWIC-artifactot (7SHiD…) már megnyitottam (HTML 1–232. sor), a többinek a forrása a repóban van (`eszkozok/olvaso_mockup/`: README: a szkriptek építik az artifactokat).
2. A „technikai leírás” (docs-dokumentum, nem mockup) megnyitása: `https://claude.ai/code/artifact/75fcc0fc-659b-4f7a-ba9d-028a84a63543` (docs-eszköz: `mcp__1a59c906-04da-521d-bda7-7f71b9f9e01c__read`, előbb ToolSearch). Nem nyitottam meg; csak annyit tudok: a `szo.kwic` blokkot és a `/r/kwic/<strong>?szuro=…` szerver-töredéket írja le (a transzkriptből).
3. A szakasz megírása a `naplok/OLVASO_LEKERDEZESEK_STATIKUSAN_2026-12-01.md` végére + a Lelet-sor frissítése + javaslattábla + `nyitott/uj/<ágnév>.md` N-helyőrzők + `python eszkozok/push_elott.py` + commit („OLVASO-STATIKUS: …”, UTF-8 fájlból, `-c i18n.commitEncoding=UTF-8 commit -F`, a végén `Co-Authored-By: Claude <tényleges modell> <noreply@anthropic.com>`) + push + PR (első sor: Mérce · Állapot · Következő · Akadály) + `ccd_pr` `get_status`/`bind_pr`.
4. Az N-helyőrző alakja: a `feladatok.py` regexe `N-F\d+[a-z]?`; F-szám nélküli ágnál ellenőrizd a mintát (`git log --all --diff-filter=A --name-only -- nyitott/uj/`), különben kérdezd az integrátort (technikai).

## 1. Leltár: a „Biblia tanulmányozó szoftverek felülete” session (880 üzenet) mockupjai
Az átirat mind a 880 üzenetet átnéztem; a session csak ezeket a mockupokat készítette (a legfelső sor a legrégebbi):

| Kód | Mockup | Link | Forrás a repóban | 12-01 lefedte? |
|---|---|---|---|---|
| MOT | Motívumlap-mockup (ISTENTISZT-001: eloszlás, ívdiagram, elemző panel, kizárt jelöltek) | volt: `claude.ai/artifact/Vn2DRnCugmwL1B7n28KwYq`, **felülírta a KONK ugyanazon a linken** → ma nem érhető el | `eszkozok/olvaso_mockup/sablon.html` (343 sor; :112–139 szakaszok, :220, :247–248, :278–335 kezelők) | nem |
| KONK | Olvasói konkordancia-mockup (H7121; 681 vers) | `…/Vn2DRnCugmwL1B7n28KwYq` | `konk_sablon.html` | igen (M37–M41 + panelek) |
| ALAP | Olvasófelület-mockup (Ez 37, teljes szerver-tartalommal) | `…/Scybm5aoGkc7N4Q3EYgm3r` | `nav2_sablon.html` (:136–526), `valtozat_epit.py` | részben (M1–M30 DS-ből; a mockup saját elemeinek egy része hiányzik, l. FM-sorok) |
| V1 | Előfordulás-kiemelő | `…/TvgKVcfaDVsANmzQ2o4uXH` | `valt/v1.js` | M31 (a 12-01 nem olvasta végig) |
| V2 | Hivatkozás-előnézetes | `…/VViZjCBg5czGpDf1jsAdkA` | `valt/v2.js` | M32 (nem olvasta végig) |
| V3 | Interlineáris | `…/XmqWavfxpmEaQkquWi2Eno` | `valt/v3.js` | M14 |
| V4 | Állítható szövegű (Aa; azóta az alap része) | `…/9VJANDYrky97L4RWjQphTo` | `valt/v4.js` | M10 |
| V5 | Fejezet-kalauzos | `…/YTTW5QzYje2V4DtTPWYvEr` | `valt/v5.js` | M28–M29 |
| V6 | Vers-elemző (Elemzés fül) | `…/F1UfXxm4FFeq4S8RWhfMof` | `valt/v6.js` | M33 |
| V7 | Névkártyás (TIPNR) | `…/J2d1LtNmoBD5FYaH7Pz3uT` | `valt/v7.js` | M34 |
| V8 | Párhuzamos (Károli/héber/LXX/BSB/KJV) | `…/KhMThfriz8Zf398JYBSizH` | `valt/v8.js` | M35 (nem olvasta végig) |
| KWIC | Önálló KWIC-konkordancia (H7121) | `https://claude.ai/artifact/7SHiDZX8fRV54vWd3EyN47` (slug 341eb978-f392-4173-b23a-637e5c6966f8, verzió 1792406770-bfa6) | **nincs a repóban** (a session scratchpadjében készült) | **nem** (a 12-01 csak a KONK-ot nézte) |
| (TECH) | „PaRDeS olvasó – mockupok technikai leírása” (docs, nem mockup) | `https://claude.ai/code/artifact/75fcc0fc-659b-4f7a-ba9d-028a84a63543` | nincs | nem |

Mockup-szám: 12 (MOT, KONK, ALAP, V1–V8, KWIC) + 1 leírás. A 9 ALAP+V-lap egy építőből készül (`valtozat_epit.py`), ugyanaz a kód, változatonként +1 kiegészítés.

## 2. Elemek (az én besorolásom; a szakaszban „FM” sorok; a 12-01 `M#`-eire hivatkozz, ne másold)
Kategóriák: S, K, A, U, N (a 12-01 szerint). Sor-hivatkozások: `nav2_sablon.html` = `n2:`, `valt/vN.js` = `vN:`, KONK = `konk_sablon.html`, MOT = `sablon.html`.

| FM | Elem | Mockup-hely | Kat. | Megoldás | 12-01 |
|---|---|---|---|---|---|
| 1 | Morzsa + könyv-/fejezetválasztó | n2:139, 407–428 | S | statikus könyvlista | M2 |
| 2 | Kánon-sáv (66 gomb) | n2:258–263 | S | építéskor | M8 |
| 3 | Gyorsugró: igehely | n2:436–440 | K | könyvlista kliensben | M4 |
| 4 | Gyorsugró: Strong-szám → szó | n2:441–443 | S | URL a számból | M5 |
| 5 | Gyorsugró: szó (jelentés) | n2:444–446 | A | online végpont; offline FTS | M6 |
| 6 | Gyorsugró: motívum-javaslat | n2:447–448 | K | kis címjegyzék (`adat/motivumok.tsv` 10 sor) | új (ARCH:14 említi) |
| 7 | Gyorsugró: „ebben a fejezetben” | n2:449–450 | S | kliens-JS a betöltött fejezeten | új |
| 8 | Gyorsugró: teljes Károli-szöveg („a szerveren még nincs”) | n2:451 | K | **mért** index (l. 3. P1) | F10 (A) |
| 9 | ‹ › fejezetlépés, `[` `]` | n2:146, 490, 499 | S | link a szomszéd statikus fejezetre | M3 |
| 10a | Nézet: Interlineáris | n2:152, 482 | S | V3 rétege | M14 |
| 10b | Nézet: **Munkaasztal** | n2:152, 482 (csak jelzés) | N | nincs specifikáció | új |
| 11 | Téma | n2:154, 481 | U | `localStorage` | M13 |
| 12 | Hozzáférési szint-váltó | n2:156, 483 | A | szerver adja a jegyet | M15 |
| 14 | Forrás/számlálók/útmutató doboz | n2:166, 486 | S | | új |
| 15 | Jelölő-chipek ×4 (kapcsolt szavak, kereszthiv., motívum, témák) | n2:169–174, 487 | S | CSS-osztály (+U a mentésre) | M11 (részben) |
| 16 | Vers-margójelek `↗n #n Mn` | n2:280–286 | S | a **generátor** írja a számot a fejezetfájlba; a mockup a 28 vers-töredék (15 MB nyers, 3,6 MB gz, a session mérése) elemzéséből számolja → nem skálázódik | új |
| 17 | Vers-műveletek: Részletek / Kereszthiv. (n) / Témák (n) | n2:306–312 | S | | M18–M19 |
| 18 | Másolás forrással | n2:314–318 | S | `clipboard` | M30 |
| 19 | Szóra kattintás → lebegő szókártya | n2:321–340 | S | szó-töredék | M21 |
| 20 | Panel-fülek Vers/Szó/Kereszthiv./Témák/Motívum | n2:354–357 | S | | M20 |
| 21 | Blokk-ugró, „mind össze/szét”, blokkcímre csukás | n2:374–381 | S | | új |
| 22 | Panelbeli hivatkozások (szó, vers; a többi: „szerveren működik”) | n2:382–393 | S | statikus URL | új |
| 23 | Legutóbb (előzmények) | n2:402–404 | U | | M9 |
| 24 | Billentyűk `j k [ ] / g` | n2:492–500 | S | | új |
| 25 | Aa (betű, sorköz, család, sorszélesség, versszám, tördelés) | v4 | U | `localStorage` | M10 |
| 26 | Előfordulás-kiemelés (+ előző/következő/törlés) | v1:5–25 | S | `data-strong` | M31 |
| 27 | Jobb szélső előfordulás-sáv | v1:26–35 | S | | M31 |
| 28 | Kereszthivatkozás-hover/kattintás előnézet | v2:5–28 | K | **mért** (P4) | M32 |
| 29 | „Szövegek megjelenítése a hivatkozások alatt” | v2:30–38 | K | ugyanaz | új |
| 30 | Interlineáris sor + kapcsoló | v3 | S | a generátor írja a héber szót + glosszát a szóra | M14 |
| 31 | Fejezet-kalauz (5 kártya, kattintható sávok) | v5 | S | generátor számolja (a mockup a böngészőben a 28 töredékből) | M28–29 |
| 32 | Elemzés fül (szavankénti táblázat) | v6 | S | a vers-töredék `vers.par/eredeti/morf_hu` blokkjai | M33 |
| 33 | ◆ nevek + névkártya | v7 | S | **mért** (P5) | M34 |
| 34 | „nevek” chip | v7 | S | | új |
| 35 | Párhuzamos nézet: kapcsoló, 5 oszlop-chip, jobb panel kapcsoló, sor→vers | v8 | S (12-01: K) | **mért** (P6) | M35 |
| 36–42 | KWIC (KWIC-artifact és KONK): 8 szűrő-tengely fazettás számmal (36); aktív címkék ×, „Minden szűrő törlése” (37); 6 rendezés (38); kontextus 4/7/12 (39); oszlop-kapcsolók + pár nélküli versek (40); sor lenyitása (41); „Továbbiak” 60-asával (42) | KWIC HTML `#tengelyek #o-rend #o-ctx #o-heb #o-mor #o-lxx #o-par #aktiv #tobb`; konk:240–258, 440–442, 481, 494–497 | K ×7 | **mért** szólaponkénti fájl (P3) | M38–M40 |
| 43 | MOT: eloszlás könyvenként + könyvszűrés | sablon:112, 220 | S | a lexikonlap beágyazott előfordulás-listája | M37/M43 |
| 44 | MOT: ívdiagram hover/kattintás | sablon:119, 247–248 | S | SVG + `data-` | új |
| 45 | MOT: előfordulás-lista + elemző panel | sablon:127, 278–335 | S | a lap része | új |
| 46 | MOT: kizárt jelöltek csoportosítva | sablon:133 | S | | új (M43 „kizárt helyek melléklete”) |
| 47 | MOT: példagombok, igehely-chipek | sablon:300, 316, 335 | S | | új |

(A 13. „A mockup magyarázó számai” kapcsoló mockup-segéd, nem számít.) Tervezett összeg: **47 elem = 29 S, 12 K, 2 A, 3 U, 1 N**; ebből **18 új** a 12-01-hez képest (6, 7, 8, 10b, 14, 16, 21, 22, 24, 29, 34, 44, 45, 46, 47 + 3 részben); számold újra a végső táblából.

## 3. Mérések (saját; `pardes.db` építése 2026-11-22T17:57:40Z, csak olvasás; a mockupok 2026-10-14-i db-ből készültek)
- **P3 KWIC, szólaponként** (sor = igehely, héber alak, morf, LXX szó/Strong, Károli-pár pozíciók, vers szövege; JSON): 8 194 héber Strong, 265 237 (Strong, vers) pár. H7121: 682 sor, 209 627 B nyers, 56 780 B gzip (szöveg nélkül 97 320 / 12 455). H3068: 5 481 sor, 1 607 373 / 357 091 B gz (szöveg nélkül 729 799 / 49 561). Legnagyobb: H0853 437 995 B gz. Medián 504 B gz, p90 3 882, p99 41 841; 26 szó > 100 KB gz; egy sem > 1 MB. Összes: 79,4 MB nyers / 22,9 MB gz (szólaponként tömörítve), szöveg nélkül 35,6 MB / 5,3 MB gz. **Nem mért:** BDB-jelentés és vonzat mező (a `bdb_jelentes_igehely`/`vonzat_token` nincs a db-ben, a mockup-szkriptek számolták: `bdb_kinyer.py`, `vonzat.py`); görög (ÚSZ) szavak. Ajánlás: online szöveggel; offline csomag szöveg nélkül + a Károli-csomag (5,3 + 1,5 MB gz).
- **P1/P2 keresés**: Károli szóalak-index: 62 109 szó, 511 134 posting (delta), 2 638 254 B nyers / 1 008 708 B gz; Károli vers-csomag: 31 158 vers, 4 636 978 / 1 497 016 B gz → együtt ~2,5 MB gz; frázis = szavak metszete + részlánc-ellenőrzés a vers szövegén; előtag a rendezett szólistán. Héber mássalhangzós-alak index: 18 372 alak, 350 548 posting, 1 263 936 / 454 895 B gz; héber vers-csomag: 23 031 vers, 5 794 338 / 1 435 768 B gz → ~1,9 MB gz. Stemming nincs; a mai `kereses.py` előtag-toleranciájával való egyezést nem mértem.
- **P4 kereszthivatkozás-előnézet**: fejezetbe ágyazva csak `kh`: 1 176 fejezet, 45 099 célvers, 3 080 577 B gz összesen (medián 2 049, p90 5 322, max 20 815 = Neh 9); `kh`+`tsk`: 25 128 667 B gz összesen (medián 19 282, max 90 476 = Zsolt 119; Ez 37: 382 célvers, 24 230 B gz). Ajánlás: a megosztott Károli vers-csomag (1,50 MB gz), első rámutatáskor; fejezetbe ágyazni nem. A mockupban 1/273 célvers hiányzott (Hós 2:23; versszámozás, N-F79b: `kh` cél-oldalon 41 érték nem létező versre mutat).
- **P5 névkártya**: 3 460 név (TIPNR Strong szerint), 231 138 B nyers / 41 426 B gz egy fájlban (db, első említés, 6 leggyakoribb könyv); „ebben a fejezetben” kliens.
- **P6 párhuzamos rétegek** (egész Biblia, vers → szöveg): Károli 1,50 MB gz; héber 23 031 vers 5,79 MB nyers / 1,44 MB gz; LXX (Károli-kulcsú) 22 822 vers 7,60 / 1,69; BSB 21 424 vers (nem teljes, oka nem vizsgált) 2,94 / 0,89; KJV (`szoveg_kjv`, **teljes szöveg**, 31 078 vers) 4,59 / 1,33; együtt ≈ 6,85 MB gz. Ez 37 öt oszlop, 28 vers: 29 225 B nyers. A mockup KJV-oszlopa csak a Strong-címkés szavakat fűzte (a session maga jelezte hibának); a teljes KJV-szöveg ma megvan a db-ben, de licenc/nyilvános kiadás: szerkesztő (TT globális kérdés 4; `kjv` tábla GPL-címkék kimaradnak).
- Egyéb darabszámok: `token_par` 598 715 sor, `bdb_vers_jelentes` 162 053 sor (az OFF:179 szerinti 0,91 MB gz-t nem mértem újra), `kh` 23 979, `tsk` 432 442.

## 4. Terv-javaslatok (egy ajánlás pontonként; állapotot ne dönts, helyőrzőt írj)
- P1 magyar frázis/szó: statikus Károli-index + vers-csomag (K, ~2,5 MB gz mért); a mai végpont a vékony API-ban tartalék. **N259 (1) ezt kibővíti** („offline FTS5, héber csak online” helyett K mindkettőre) → új N-helyőrző (technikai).
- P2 héber frázis: K ~1,9 MB gz, letölthető kutatói csomag, nem alap (nem fizető/fizető: szerkesztő) → N-helyőrző.
- P3 KWIC: szólaponkénti `kwic/<strong>.json` (K); a technikai leírás szerver-töredéke (`/r/kwic/…`) helyett → N-helyőrző.
- P4 hivatkozás-előnézet: megosztott Károli-csomag (K) → N-helyőrző (a 12-01 M32 két útjából az egyik).
- P5 névkártya: `nevek.json` 41 KB gz (S/K).
- P6 párhuzamos: fejezetenkénti előre gyártott töredék (S), rétegenkénti csomagok offline; KJV-szöveg licenc: szerkesztő. DT999 („Igen, később”, költségbecslés előtte): ez a költségbecslés.
- P7 szókártya vers-kontextus (M22, D3) + BDB vers-jelölés (M23): a vers-töredék szavankénti sorai megvannak (V6 bizonyítja: `vers.par`, `vers.eredeti`, `vers.morf_hu`); az „Ebben a versben” a szólap + a betöltött vers kliens-összeillesztése (`?ig=`); BDB: a vers-töredékbe (Strong → jelentés-sorszám) lista, a szólap kiemel. **A D3 és M22/M23 megoldottnak nyilvánítható, ha a szerkesztő elfogadja** (technikai).
- P8 fejezet-kalauz, margójelek, interlineáris réteg: a generátor számolja fejezetenként (a mockup a böngészőben számol, nem skálázódik); méret nem mért (becslés: kalauz ~3 KB nyers/fejezet).
- P9 szabadszavas tanulmány-keresés (D2): a 12-01 javaslata marad (építési idejű index, ~0,37 MB), a nem fizető hatóköre a szerkesztőé (N259 (2)); nem mértem újra.
- P10 Munkaasztal: nincs specifikáció → N-helyőrző „kell-e és mi”; statikus út létezik (panelek S, elrendezés U).
- P11 D4 AI/jelentés-alapú keresés: kizárva (ARCH:16) → „elvetve: …”; **nincs statikus út**.
- Régi döntések, amelyekre a táblában hivatkozz: F12/F13 → DT1000 („Később, fizetősen”, szerveres, nincs statikus út); F24 → DT1001; hang/kvíz → DT1001 (nem); M35/F2 → DT999; a négy pontosító szabály → DT1007; keret → DT990.
- „Nincs statikus út” (tervezett szám): 3 (D4 AI-keresés; F12 szabad morfológiai szűrés; F13 szerkezeti keresés), + a Munkaasztal specifikáció nélkül, + hang/kvíz elvetve.

## 5. Fájlok
- Mérőszkriptek (futtatva, kimenetük a fenti számok): `statikus-mockup-felmeres_meres/` ebben a mappában (`kwic_meres.py`, `kh_meres.py`, `tipnr_meres.py`, `index_meres.py`).
- A záró üzenet első sora a mért szám: „12 mockup, 47 elem: S/K/A/U/N = 29/12/2/3/1, … pontra nincs statikus út”.
