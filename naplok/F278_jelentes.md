# F278 — a generátoros S1-maradék hibafajtánként (241 Z20, 3. kör): jelentés

**A szerkesztő szava:** „Igen, így” — a mért eredmény: a Z19 tíz, a befogadáskor még álló generátoros S1-helyéből (HF15, HF16, HF19, HF42–HF48) tíz eltűnt a három lapról, mindegyik a kész lapot néző saját kapujával (10 új fajta, a javított lapon mind 0, a main lapján a Z19 helyein bukik); hat fajta új vagy átfogalmazott mondata a D7 szerint kód előtt jóváhagyott (F241-K17/K19; a szerkesztő: „Igen, mindet”); a visszaesés-kapu mindhárom lapon RENDBEN; a régi kapuk közül a TEREMT két zajos kapuja nőtt eggyel (lent). A kör ára kb. 3,3 munkaóra (19:00–22:20, egybefüggő; a becslés 2–2,5 + egy D7-kör), ebből kb. 1,2 óra a gép sorára várás; a Z17-től számolt összeg (D4) az integrátor számolása (az F274 munkaideje a commit-időbélyegekből: 12:10–16:45, a K13/K14 várakozásaival).

*FELADATOK #278 · brief: `F278_S1MARADEK_BRIEF.md` · ág: `claude/f278-s1-maradek` · gép: VPS · modell: a gazda claude-opus-5-5 (a brief `modell: opus`: egyezik); az okkeresők claude-opus-5-5; a kódot claude-sonnet-5-5 (`vegrehajto-sonnet`) írta · a kérdések: `naplok/F278_kerdes.md` (F241-K17–K20) · proveniencia: `scope=TEREMT-001,HAMART-001,ISTENTISZT-001 | forras=lapgen_gyors_proba.py --osszevet (main: ~/.pardes/f278/alap, ed9230cd; javított: ~/.pardes/f278/uj, 1ca89b6c) | ts=2026-12-07`*

## Mérce

| fajta | hely | ok | javítás (commit) | kapu | main | javított |
|---|---|---|---|---|---|---|
| HF15 `d13.bent.miert` | I:139 | feltétel nélküli „több verset fognak át” | `Vizsgalat.tobbverses`; 0 / 1 / n változat (C1) | BENT_TOBBVERSES | I:139 | 0 |
| HF16 `e2.ubs.*` | H:260 | (a) a B14 G2671-fordítása a G1944 melléknevéé; (b) minden tartomány-sor „nem egyértelmű” | (a) a G2671 33.474 fordítása a B14-ben (K18 (1)) + a B14 hash-csoport kapuja (B-1, B-2); (b) `_ubs_dntg` (A-3) | UBS_EGYERTELMU | H:259, 260; T:214 | 0 |
| HF19 1.2 `halo` | I:124 | az együttes keresés „minden előfordulás” címkével | `b05_teljesseg` → `strong_egyutt`, két névtáblasor (C1) | HALO_MIN | I:124 | 0 |
| HF42 `s5.hid.par` | I:1107 | a görögből hiányzó vers kimaradt az összegből | `Osszevetes.par_minusz` (A-1) | HID_OSSZEG | I:1083 | 0 |
| HF43 `s6.min.parok` | H:2568 | utalást számolt, „pár”-nak mondta | `Minosites.helyparok`, „n utalás, p helypár” (C2) | MIN_PAROK | H:2557, I:1165 | 0 |
| HF44/45 `s9.tanu.bevezeto*` | I:1455, T:1114 | a konfig teljes listája | a táblában szereplő hagyományok, „és”, `.egy` (C3) | TANU_HAGYOMANY | I:1431, T:1116 | 0 |
| HF46 `s9.tanu.db` | H:3048 | tanúnevet számolt, a tábla sort mutat | `s9.tanu.db.ismetlodo` (C3) | TANU_DB | H:3037, T:1116 | 0 |
| HF47 `s9.usz.lxx` | I:1449 | csak az első LXX-lemma töve | az összes lemma töve (A-2) | USZ_LXX | I:1425 | 0 |
| HF48 `s9.usz.mit.reszben.szopar` | I:1449 | a latinul ellenőrzött versek számát mondta a görög szócsaládéként | `gorog_db`, `hianyzo_latin`, ragos szám (C3, D-1) | USZ_DB | I:1425 | 0 |
| K19 `s9.cella.resz` | I:1411 | a nevező az ellenőrizetlen verseket is számolta | ellenőrzött nevező, „… vershez itt nincs ellenőrzött adat: …” (C3, D-1) | CELLA_ELLENORZOTT | I:1411 | 0 |

**A lapon** (ISTENTISZT, a jóváhagyott alakban, betűre mérve a `teszt_f278_*`-ban):
- 1.3: `20 igehely, mindegyik egyetlen vers.` (TEREMT: `43 igehely; közülük egy több verset fog át.`; HAMART: `49 igehely; közülük 6 több verset fog át.`)
- 1.2: `| A szavak együttes előfordulása | 204 | A teljes Ó- és Újszövetség versei, amelyekben a motívum héber, ill. görög szavai együtt állnak |`
- 5.: `… Ezek 16 ószövetségi versében a görög fordítás 13 versben …`
- 6.: `**Külső megerősítés** (9 utalás, 5 helypár):` (HAMART 6/4, TEREMT 3/3)
- 9.: `Az itt szereplő hagyományok: görög és latin.` (TEREMT: görög, latin és rabbinikus; HAMART: görög, latin, szír és rabbinikus); HAMART `A táblázat a motívum 6 helyéhez 10 tanút sorol fel, 9 értelmezőtől.`; a Targum-cella `צְלָא (celá) · 5/7; két versben más szó: …; hat vershez itt nincs ellenőrzött adat: 1Kir 18:24, …`; a Vulgata-cella `*invoco* · 12/13; egy versben más szó: 2Móz 33:19: *voco*; három vershez itt nincs ellenőrzött adat: Zsolt 116:4, Zsolt 116:13, Zsolt 116:17`; a Vulgata-mondat `… a formula azon 15 ószövetségi versében, … a 13 ellenőrzött latin versből 12-ben (2 vershez itt nincs ellenőrzött latin adat): …`
- 2. tábla: a Zsid 6:7-8, a Gal 3:13-14 és a Jel 9:1-2 UBS-cellájából elmarad a „(lehetséges, nem egyértelmű)”; a Szótári háttér versenkénti sorai: G1944 és G2671 „1 helyen egy jelentés”, G0012 „8 helyen egy jelentés”.

**A régi kapuk** (javított − main, TUDOMANYOS): ISTENTISZT `ALLITAS_SZAM` 14 → 13; TEREMT `ALLITAS_SZAM` 12 → 13 és `ISMETLES` 12 → 13. A TEREMT két növekedése egy mondat: a G0012 mind a 8 helye egyértelmű lett, a 4.7 következtetése a meglévő `s4.p9.kov.szinte` („A szavak jelentése a motívum helyein szinte mindenütt egyértelmű.”), amely a héber részen is áll (ISMETLES), és a „mindenütt” szám nélkül (ALLITAS_SZAM). A két kapu zajos (D3 4.); a mondat 8/8-ra pontatlan („szinte”), „mindenütt” változat nincs a táblában — új mondat volna: az enyhe kör bemenete (lent).

**Visszaesés-kapu** (`visszaeses_kapu.py`, a javított lapon): `RENDBEN	TEREMT-001` · `RENDBEN	HAMART-001 … (az elfogadott növekedésen túl: 1)` · `RENDBEN	ISTENTISZT-001`.

## A menet

1. **Befogadás** (19:00, F278; a feladat ágán, külön befogadási PR nélkül, D9). Alapvonal: gyors próba (127 mp).
2. **Okkeresés** (19:01–19:08): három párhuzamos olvasó alágens (opus); a HF17 már eltűnt (F270 HF-F270b), a tíz hely áll.
3. **Kérdések:** K17 mintaív (hat fajta), K18 (HF16 (a) adat; két fajta nélküli S1-mérés), K19 (a cella új alakja), K17 6. pontjának pontosítása (a HF47 után mért számokkal). Válaszok: K18 az integrátortól, K17/K19 a szerkesztőtől („Igen, mindet”).
4. **Kód** (`vegrehajto-sonnet`, külön munkapéldányokban, párhuzamosan, ahol a fájlok diszjunktak): A (HF42, HF47, HF16 (b)) és B (HF16 (a), B14-kapu) a jóváhagyás előtt; C1 (HF15, HF19), C2 (HF43), C3 (9. szakasz) a jóváhagyás után; D (a bekötés vége, a tíz kapu, a célzott tesztek) sorban. A gép sora a C1/C3 tesztjeit kb. 1,2 órán át tartotta egy másik session kizárólagos futása mögött.
5. **A gazda táblasorai:** F278.4 (a jóváhagyott sablonsorok), F278.5 (a jóváhagyott alakhoz hiányzó kiegészítők: névtábla számszó 6–10, `szamrag`, `s9.cimke.mas.tobb`; új mondat nincs).
6. **Tesztek:** a D célzott listája 400 teszt, 399 zöld; az egy bukás (GK-08a: sablonkulcs-összefűzés a tanúbevezetőben, a C3-ból) javítva (D-3), utána `szerkezet f278_c3 s9_hatastortenet` 60/60; `teszt_f278_b` 5/5; `elojavit` 0 jelzés.

## Technikai döntések (DT920)

- A HF42 az A változattal (szöveg nélkül); a HF46 B, a HF43 a hosszabb változat (a jóváhagyás szerint).
- A HF48 a K17 6. pontjának **pontosított** alakjában (a K18 (2) szabálya: a nevező az ellenőrzött versek száma; az eredeti minta „azon 15 … 12 versben” ezzel nem egyezett). A `reszben` (nem szópáros) és az `egyezo` kulcs k ≥ 1 esete nem kapott mintát: ott a mai viselkedés maradt (a három lapon nem fordul elő).
- A „12-ben” ragos szám: a motor nem fűz szöveget, ezért `{on}{rag}` + a névtábla `szamrag` sora; a ragot a hangrend szerinti kódsegéd választja (0–1000-ig tesztelve).
- A K19 számos „más szó” címkéje csak az ellenőrizetlen verset is tartalmazó cellában lép be; a hiány nélküli cellák változatlanok (a HAMART „más szó: …” cellája).
- A névtábla számszó 6–10 más 9. szakaszbeli cellákban is számról szóra válthatja a kitöltést (a három lapon a gyors próbán nem jelzett más változást).

## Talált hibák (CLAUDE.md munkamód 5.)

| hely | lelet | állapot |
|---|---|---|
| TEREMT 4.7 (G0012, 8/8) | „szinte mindenütt egyértelmű” a teljes egyértelműségre; „mindenütt” változat nincs | az enyhe kör bemenete (új mondat, D7) |
| ANTROP-001 B05 | a `b05_teljesseg` a forrássorra (`strong=` hiányzik) már a változtatás előtt `BemenetHiba`-t dob | az integrátorra vár (a három lapon kívül) |
| `lexikon_general.py` 7371 (régi generátor) | még „A szavak minden előfordulása” címke az együttes keresésre | az integrátorra vár (a régi generátor; a kiadott ISTENTISZT-lap befagyasztott) |
| ISTENTISZT 4.x próza | a rejtett proveniencia-megjegyzés „egyező 12, szócsalád 3”, a tábla 13 + 2 | a próza gazdájára vár (F273) |
| a tanútábla „kor” oszlopa (H:3056/3061) | adat (B39), két forrás keveredik | K18 (3): külön adatlépés az F278 után |

## Könnyített zárás (DT1064 (1))

- Független ellenőr egyszer (lent); a teljes `push_elott.py` PR-onként egyszer, a végső fejen; a visszaesés-kapu; az integrátor lapnézése a PR-on.
- Ellenőrzés nélkül marad a javított lap friss szemmel való teljes olvasása (Z23).

## A független ellenőrzés (DT919; claude-fable-5-2): `ELTÉRÉS: 8 tétel`

| # | eltérés | besorolás | állapot |
|---|---|---|---|
| 1 | E28: a kiadott HAMART-lap a B14-javítás miatt változna lapjavítás-sor nélkül; az ág kérdése „F241-K20” számon állt, a main-en a K20 az F273-é | kérdés az integrátornak, új számon | F241-K21 (1): lapjavítás (a szerkesztő: „Igen, mindkettő”), F278.12–13 |
| 2 | a HF48 pontosított mondata nem igazolt jóváhagyás (a pontosítás a jóváhagyáskor nem volt az originen) | kérdés | F241-K21 (2): jóváhagyva (az integrátor) |
| 3 | E46: a `TERKEP.md` elavult | javítva | F278.E-1 (42b42662) |
| 4 | a HF48 `reszben`/`egyezo` k ≥ 1 változata hiányzik; a latin hiány negatív lehet | a hiány nem lehet negatív (az `osz_db` versenként): javítva; a két hiányzó változat új mondat (D7): vakfolt, az enyhe kör bemenete (a három lapon nem fordul elő) | F278.E-1 |
| 5 | a helypár-kapu felső korlátja tartomány-célnál hamis | javítva (`helyparok ≥ 1`); a `hibafajta.MIN_PAROK` a kiírt szövegpárból számol: tartomány-célnál vakfolt | F278.E-1 |
| 6 | a régi kapuk találata +1 (TEREMT ISMETLES, ALLITAS_SZAM; a 4.7 „szinte mindenütt”) | az ok fent („A régi kapuk”); az integrátor elfogadása a PR-on | vár (a PR-on) |
| 7 | a névtábla `szamszo 6–10` sorainak `eredet` mezője (`SZAMSZO_VH`) nem hivatkozik jóváhagyásra; mellékhatás: az `s9.cimke.tobb` és az `s9.cella.kulonbozo` más motívumon 6–10 között betűvel ír | a sorok a jóváhagyott alak („hat vershez”) előállításához kellettek (F278.5); az `eredet` a meglévő sorok kategóriája, nem döntésmező; a mellékhatás vakfolt | a jelentés rögzíti |
| 8 | a brief fejléce és a kérdésfájl állapotjelei elavultak | javítva (`kovetkezo`, `ir`; a K17–K19 `valaszolt`) | F278.7 |

Az ellenőr további megjegyzései: a PR címe „[ELLENŐRZŐ]” előtaggal (E16); az új kapuk bukását a teljes main lapon a gazda mérje (a D végrehajtó mérte: a „Mérce” tábla „main” oszlopa); a main F275-kapuja az új sablonsorokon a main összefésülése után fut; a HAMART és a TEREMT tanútábláján „Gabalai Szeveriánosz” / „Szeverianosz” (adat, a kör hatókörén kívül).

## A K21 válasza és a zárás (2026-12-08)

- **A main befésülése** (F278.8, F278.10: az F275 kapuja, a #1086). **A main F275-ös sablon-osztálykapuja** az új sorokon: a HF48 sorának rögzített névelője „a {ell}” → `{ell|a}` (F278.9; a lapon „a 13” nem változik); a négy `d13.bent.miert*`-találat az ismert-listára (F278.11, DT-F278a): három zaj (helyek = 0/1, a generátor nem hívja), egy látens. Utána: `ismert: 146, új: 0`, jóváhagyás nélküli új sor 0.
- **A kiadott HAMART-lap** (F278.12–13): két `lap_javitasok.tsv`-sor; `python3.11 eszkozok/generalt_nezetek.py --ir --id HAMART-001`: a 2. tábla Zsid 6:7-8 sorának és a 4.2 UBS-domén sorának új fordítása, a Kolofon két dátuma (2026-12-08), a KIZARASOK dátuma, hash-sorok; más látható sor nem változott. A `nyilt_mag/` újragenerált fájljait nem commitoltam (a main-en az Action generálja).

## Az enyhe kör (D8) bemenete ebből a körből

| hely | lelet |
|---|---|
| TEREMT 4.7 (G0012, 8/8 egyértelmű) | a lap „szinte mindenütt egyértelmű”-t ír; „mindenütt” változat nincs (új mondat, D7) |
| `d13.bent.miert.egyverses` | egyhelyes motívumnál „1 igehely, mindegyik egyetlen vers.” — a három lapon nem jelenik meg (az ismert-listán „enyhe kör bemenete”) |
| HF48 `reszben` / `egyezo`, k ≥ 1 | nincs jóváhagyott mondat; a három lapon nem fordul elő |
| `hibafajta.MIN_PAROK` | tartomány-célú utalásnál a kiírt szövegpárból számol (vakfolt) |
| a névtábla `szamszo 6–10` | más 9. szakaszbeli cellák kitöltése számról szóra válthat (más motívumon nem mért) |
