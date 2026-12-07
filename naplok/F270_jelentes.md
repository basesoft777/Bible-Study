# F270 — a hibafajtánkénti javítás második köre (241 Z20, 2. kör): jelentés — 1. szakasz a részmérés-pontig, 2. szakasz a K9–K12 kérdésig

**A szerkesztő szava:** „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” / „Mehet a Z20 a gazdának”; a 2. szakaszra: „Igen, így” (F241-K7), „nem az ismeri a kódot és tervez - nem kell cserehatár”, „igen, írd meg neki” — a mért eredmény (2. szakasz): a 12 maradék S1-fajta 12 helyéből 11 eltűnt a három lapról (a HF29 döntésre vár: F241-K10); mellettük a K4 2 helye, a HF-F270b 8 táblasora és a 4.14 két hamis keresési mondata (K8) javult, ez utóbbi új, jóváhagyásra váró mondattal (F241-K9). Mindegyik javított fajtának van kész lapot néző kapuja vagy (HF26, HF28, HF31) generátortesztje; a hét új kapu a main lapján a Z19 helyein bukik, a javított lapon 0. A régi kapuk egyike sem nőtt; a visszaesés-kapu TEREMT és ISTENTISZT RENDBEN, HAMART a már ismert VISSZHANG 0 → 1 (F241-K11). A 2. szakasz ára kb. 2,2 munkaóra (20:55–23:05, egybefüggő; a becslés 3–4 + 0,8), 3 gyors-próba-generálás; a kódírás négy párhuzamos csoportban 45 perc (egymás után kb. 142 perc lett volna). A D4 szerint eddig kb. 6,7 + 2,2 = 8,9 munkaóra a 20-ból.

**A szerkesztő szava:** „a generátor javitási módszere kell” / „Igen, így” / „a generátornál nem, tudom elfogadni hogy ilyen hosszú a folyamat” / „Mehet a Z20 a gazdának” — a mért eredmény: az 1. szakasz 7 hibafajtájának 13 S1-helyéből 13 eltűnt a három lapról. Tízet (HF07 3, HF12 2, HF13 2, HF14 2, HF33 1) a kész lapot néző saját kapu méri 0-ra; a HF11 2 és a HF32 1 helyét a lapon, szöveg szerint ellenőriztem, ezeknél a kapu vakfoltos (lent). Mellékesen eltűnt a HF34 és a HF27 (2. szakaszbeli S1) is. A K6 után az `IGEHELY_KONYV` a HAMART-001-en 3 → 0. A régi kapuk közül egy nőtt: az `ISMETLES` a HAMART-on 23 → 24 (zajos kapu, D3 4.). Az új `PONT_HOZZARENDELES` kapu 7 új, rokon helyet talál (TEREMT, G0012; a Z19 nem jelölte). Az 1. szakasz ára kb. 1,7 munkaóra (18:31–20:15, egybefüggő; a becslés kb. 3), 3 gyors-próba-generálás (alapvonal, javított, javított újra a gazda két javítása után) és egy csak-kapu futás a main lapján.

*FELADATOK #270 · a #241 Z20 lépése, 2. kör, 1. szakasz (`naplok/F241_IRANYITAS.md` D3 2.) · alap: DT1053, DT1063, DT1064, DT1065, a D4 (`naplok/F241_IRANYITAS.md`) · brief: `F270_HIBAFAJTA2_BRIEF.md` · ág: `claude/f270-hibafajta2` · gép: VPS · modell: a terv, az ellenőrzés és két javítás claude-opus-5-5 (a gazda), a kód claude-sonnet-5-5 (`vegrehajto-sonnet`) · a kérdés: `naplok/F270_kerdes.md` (F241-K7, F241-K8) · az átadó: `naplok/F270_atado.md`*

## Mérce

A kapuszámok sorrendje TEREMT / HAMART / ISTENTISZT, TUDOMANYOS nézet. Proveniencia: `scope=TEREMT-001,HAMART-001,ISTENTISZT-001 | forras=lapgen_gyors_proba.py (main: a b5253133 alapvonal lapja, az új kapukkal --csak-kapu; javított: a c55db64b generálása, --osszevet) | ts=2026-12-06`. A lapok a VPS-en: `~/.pardes/f270/alap` (main), `~/.pardes/f270/uj` (javított).

| hibafajta | hely (Z19) | ok (gyökér) | javítás | kapu | kapu a main lapján | kapu a javított lapon |
|---|---|---|---|---|---|---|
| HF07 `s4.p2.helyein.nem_idezi` | 3 (H:1323, 1416, 1459) | **A** tartomány-vers: a több verses motívumsor (Hós 4:1-3, Ézs 24:5-6, 1Móz 4:10-11) minden verse a kártya versei közé kerül, akkor is, ha a szó abban nem áll | `szocikkek._Forrasok.szo_versei`: több verses sornál csak a szó TAHOT szerinti versei (adathiánynál a sor minden verse) | `NEM_ALLO_SZO` | 0 / 4 / 0 | 0 / 0 / 0 |
| HF13 `s4.p6.szo` | 2 (H:1873, 1885) | **A** + **B** helyettesített token: az LXX-összevetés a pár nélküli sorszót a versben álló pár-szóra cseréli (`_kulcsszo_tokenek`), és ez a 4.6 szavankénti számlálóját is elviszi (1Móz 6:13 a חָמָס helyett a שָׁחַת-hoz, 1Móz 3:17 és 5:29 az אָרַר-hoz) | `lxx._szavankent`: a 4.6 számlálója szavanként, a szó saját verseiből, helyettesítés nélkül (`vers_itelet(sajat=True)`); az 5. szakasz táblája bájtra változatlan | `SZO_VERSSZAM` | 0 / 7 / 0 | 0 / 0 / 0 |
| HF14 `s4.p6.szo.nincs_par` | 2 (H:1867, 1871) | **A** | ugyanaz | `SZO_VERSSZAM` | (a fenti 7-ben) | 0 |
| HF33 `s4.p6.szo.nincs_par` | 1 (H:1877) | **B** | ugyanaz | `SZO_VERSSZAM` | (a fenti 7-ben) | 0 |
| HF32 `s4.p6.szo` | 1 (I:880) | **B** szópárnál: a vers ítélete mindkét szónak jóváíródott; és a sém SECE-megfelelője a καλέω, amelynek szócsaládja az ἐπικαλέω | a szó saját ítélete; a csak szócsaládon át illeszkedő görög szó nem a szóé, ha a vers másik sorszavának közvetlen megfelelője | **nincs** (vakfolt, lent) | — | a lapon: „A שֵׁם (sém) … 16 ószövetségi versében áll; a görög fordításban 16 vers görög megfelelője nincs megállapítva.” |
| HF11 `s4.p14.hamis.cim` | 2 (H:2217, I:1062) | **C** a „másik szó” csak a kulcsszavas kombinációk szavai közül jöhetett; és a kombináció kulcsszava a másik szövetség versein is mért (a héber szó „föld”-je az Újszövetségben, a görög ἐπικαλέω „hív”-ja az Ószövetségben) | `szotari_karoli.hamis`: saját szövetség; a „másik szó” a motívum minden szava, a kiváltó kombináció tagjai nélkül | `HAMIS_MASIK` | 0 / 88 / 0 | 0 / 0 / 0 |
| HF12 `s4.p2.helyein.csoport` | 2 (T:768, I:804) | **D** a 2. tábla a kétszer álló szónál „—”-t ad (`TOBB_TOKEN`), a 4.2-es kártya ugyanazt a verset jelentésponthoz rendelte | `kartya.bdb_pontok(kut_versek=…)`: ugyanaz a szabály; a vers „A szótár idézi, de a jelentéspont nem azonosítható” alá kerül | `PONT_HOZZARENDELES` | 8 / 0 / 2 | 7 / 0 / 0 |
| K6 (HF130) `s6.hely`, `d13`, 4.14 | 3 (HAMART) | a Károli-adat a Siralmakat „Sir” alakban adja | `Konyvek.lap_igehely`/`adat_kod` a `konkordancia/Karoli_KH_MEK_konyvaliasok.tsv` (B80) `karoli_1908 Sir Lam` során át, a lap határán; a Károli-olvasó a „JSir” kódra is ad szöveget | `IGEHELY_KONYV` | 0 / 3 / 0 | 0 / 0 / 0 |

- A `PONT_HOZZARENDELES` 7 találata a javított TEREMT-en nem a HF12 esete: a G0012 (ἄβυσσος) Thayer-szócikke tagolatlan, a kártya „a szócikk egésze” pontot ad, a 2. tábla újszövetségi sorai „—”-t (a HAMART H2555 sorában ugyanez „Szócikk egésze — …”). Új, rokon hibafajta, sorolva lent (HF-F270b).
- A HF11 ISTENTISZT-helye (I:1062) a kapun kívül esik: a kapu a 4.14 kulcsszavas szavainak tagjait nem kéri a zárójelbe (a kiváltó kombinációt a lap nem mondja meg). A lapon: a 17 vers a szövetség-szűrés után kiesett (mind ószövetségi vers volt a görög ἐπικαλέω kulcsszavára), a lista „**Hamis párhuzam** nincs.”
- A HF32-nek nincs kész-lap kapuja: a 4.6 mondat a görög szót nem nevezi meg, az 5. szakasz versenként egy héber szót mutat; a lapon nincs, amihez mérni lehetne. Helyette generátorszintű teszt (`teszt_f270` B: a sém egyezése 0, a kárá-é 13, az árar-é 3).

**A régi kapuk** (javított − main): egyetlen változás az `ISMETLES` HAMART 23 → 24: a 4.6-ban két szó (ával, álá) mondata ugyanazzal a zárómondattal végződik („A görög fordításban 2 vers görög megfelelője nincs megállapítva.”). Ez a zajos kapu (D3 4.), tartalmi hiba nem.

**Visszaesés-kapu** (`visszaeses_kapu.py <ID> --uj <lap>`, régi: `origin/main`): a K5 előtt és után l. lent; a javított lapon a zárásnál fut (brief 10.).

## A menet

1. **Modell-ellenőrzés.** A session claude-opus-5-5, a brief `modell: opus`: egyezik. Az alágens claude-sonnet-5-5 (kért: `sonnet`), saját ellenőrzéssel.
2. **Alapvonal** (18:31–18:34): gyors próba a main b5253133-n a gép sorában (106,9 mp); kapuk 29 / 112 / 43.
3. **K5** (F270.2, c4d86b13): a 4 sor törlése. A visszaesés-kapu kimenete:
   - előtte: `ELAVULT ELFOGADÁS	TEREMT-001	ANGOL_SOR FIGYELMEZTETÉS (1 → 2)	…` · `RENDBEN	TEREMT-001	egyik kategóriában sincs több találat, mint a régi lapon`; `ELAVULT ELFOGADÁS	HAMART-001	ANGOL_SOR FIGYELMEZTETÉS (2 → 3)` és `… VISSZHANG BUKÁS (0 → 2)` · `BUKÁS	HAMART-001	visszaesés a régi laphoz képest 1 kategóriában: VISSZHANG BUKÁS (0 → 1)`; `ELAVULT ELFOGADÁS	ISTENTISZT-001	ANGOL_SOR FIGYELMEZTETÉS (1 → 3)` · `RENDBEN	ISTENTISZT-001	…`.
   - utána: `RENDBEN	TEREMT-001	egyik kategóriában sincs több találat, mint a régi lapon` · `BUKÁS	HAMART-001	visszaesés a régi laphoz képest 1 kategóriában: VISSZHANG BUKÁS (0 → 1)` · `RENDBEN	ISTENTISZT-001	egyik kategóriában sincs több találat, mint a régi lapon`.
   - A HAMART VISSZHANG 0 → 1 a törlés előtt is BUKÁS volt (az elfogadás 0 → 2-re szólt, a mért 0 → 1): a main lapján álló, a törléstől független eltérés. Új elfogadási sort nem írtam; a szerkesztőre vár (K7 4. pont).
4. **K4 mérés** (lent, „Hibafajta-sorok”): 2 hely a három lap 4.2-es kártyáján, és ugyanaz a hiba az olvasó szókártyáján (közös `eszkozok/szotari_glossza.olvasoi_glossza`). Ezért ebben a körben nincs javítás; javaslat a következőre.
5. **Okkeresés és terv** (a gazda, 18:34–18:50): a modultérkép és a nyom alapján, diagnosztikai szkriptekkel a valódi bemeneten. Két közös gyökér öt fajtára (A: HF07, HF13, HF14; B: HF13, HF32, HF33), külön gyökér a HF11-re (C), a HF12-re (D) és a K6-ra. A terv kódszintű (A–F pont) a végrehajtónak.
6. **Kód** (`vegrehajto-sonnet`, 18:50–19:41): F270.3–F270.10. Az alágens öt bukást talált a teljes lapgen-tesztsorban (723 teszt), és kijavította (GK-01, GK-07: a B80; GK-08a; egy elavult szópár-teszt; a HAMART hamis-szám 2310 → 2066).
7. **A gazda ellenőrzése és két javítás** (19:57–20:05):
   - az F270.3 commit üzenete tévesen az F269.1-é volt (a tartalma a terv A pontja): átírva, még push előtt;
   - `lxx.vers_itelet`: a régi kód a `sajat` nevet a társítás-lemmák halmazára írta felül, így a `sajat or …` feltétel az 5. szakasz ágán is szűrhetett volna: átnevezve (F270.11);
   - HF32: a terv „SECE-megfelelő vagy szócsaládja” mércéje a sémnek is egyezést adott (a καλέω-család miatt); a szigorú „csak közvetlen” mérce viszont az árar 3 valódi egyezését vette el. A végleges szabály: a csak szócsaládon át illeszkedő szó nem a szóé, ha a vers másik sorszavának közvetlen megfelelője (F270.11).
8. **Gyors próba a javított lapon** a gép sorában (114,9 mp), és csak-kapu a main lapján az új kapukkal. A soronkénti lapösszevetés a main lapjához (a megjegyzések nélkül): a TEREMT-en csak a 768. sor (HF12) változik a fejléc- és forrássorokon (B80) túl; a HAMART-on és az ISTENTISZT-en a fenti mondatok, a 3. Kizárt két „JSir” sora (kánoni helyen), a 4.14 hamis listája és az alábbi mellékhatás.
9. **Tesztek:** `teszt_f270` 43/43, `lxx` 19/19; az alágens célzott sora (216) zöld; `push_elott --gyors` 0 hiba (az alágens futtatta, a F270.10 után). A teljes lapgen-tesztsor a zárásnál fut (brief 10.).

## Mellékhatások a lapon (a K8-ban jóváhagyásra)

- **HAMART, H7843 (שָׁחַת) kártya:** a HF12-szabály miatt az 1Móz 6:12 (a szó kétszer áll, a kutatói kulcs Hiph'il 2) már nem kapja a Niph'al pontot: „1Móz 6:12, Zsolt 14:1, 53:2 → Hiph'il 2”. Ez most egyezik a 2. táblával. Az apparátusban a Hiph'il törzs már nem hordozó szakasz, így a „Pi'el 2” és a „Hiph'il 1” egy futamba kerül („Pi'el 2 – Hiph'il 1 (3 szakasz): …”).
- **ISTENTISZT 4.14:** a hamis lista üres; a következtető mondat nullaelemes alakban jön: „a 18 találat 0%-a nem a motívumhoz tartozik, és a motívum 2 helyét nem találja meg”. A „0%-a nem” forma igaz, de esetlen; a mondat nullaelemes változata nincs a sablontáblában (DT1064 (3)). A K8-ban javaslattal.
- **HAMART 4.14:** 2310 → 2066 vers (az újszövetségi „föld” és „átkoz” versek kiesnek), 23 sorban zárójeles „másik szó”; a „Aki a Károliban …” mondat 2079 találatot és 99%-ot mond.
- **4.6, mellékesen javítva:** HF34 (iccávón 1 → 2) és az adámá száma (10 → 11; a kapu a main lapján ezt is jelzi).

## Hibafajta-sorok (a `naplok/F267_hibafajtak.tsv` mintájára)

| id | súly | fajta | forráskulcs | hely | ok | javítás | megjegyzés |
|---|---|---|---|---|---|---|---|
| HF-K4 (F241-K4) | S1 | a BDB-glossza első tagmondata példaleírás | `s4.p2.olv.sor.*` (4.2 kártya, olvasói réteg) | 2: I (H8034 1. „folyóé”), T (H8415 2. „(mély) tenger, amely elborítja Tírust”) | `eszkozok/szotari_glossza.olvasoi_glossza` az első tagmondatot veszi; a H8034 1. pontja birtokos példalista („folyóé, állatoké, városé”), a H8415 2. pontja a HF01 mellékmondata (az F269 az `e2` útján javította, a kártyán nem) | következő kör: a közös `szotari_glossza`-ban, mert az olvasó szókártyája (`olvaso_szerver/blokkok.py` 1890. sor) ugyanazt hívja | a K4-mérés száma: 2 hely a három lapon; a szókártyát érinti |
| HF-F270b | S2 | a tagolatlan Thayer-szócikk versei a 2. táblában „—”, a kártyán „a szócikk egésze” | `e2.jelentes.nincs_hozzarendeles` / `s4.p2.helyein.csoport` | 7: T (G0012: Luk 8:31, Róm 10:7, Jel 9:11, 11:7, 17:8, 20:1, 20:3) | a 2. tábla a tagolatlan Thayer-szócikkre nem ad címkét (a héber tagolatlannál „Szócikk egésze — …”-t) | következő kör (a 2. tábla oldalán) | a `PONT_HOZZARENDELES` kapu méri |
| HF-F270c | S3 | nullaelemes következtető mondat („0%-a nem”) | `s4.p14.kov.rejtettel` | 1: I:1055 | a HF11 javítása után üres hamis lista | K8 | DT1064 (3) |

## Technikai döntések (DT920)

- A K6 nem a normalizáló táblán, hanem a meglévő `konkordancia/Karoli_KH_MEK_konyvaliasok.tsv` `karoli_1908 Sir Lam` során át fordít. A normalizáló tábla bármely bővítése más fogyasztót érintene (a `thayer_api_koteg.py` a „Forrás-alakok”-kal a Thayer angol szövegében keres, ahol a „Sir.” Sirák; a `teszt_normalizal.py` rögzíti az oszlopfejlécet). Az integrátor elfogadta (2026-12-06, local_f2ada1df: „Az eltérésed elfogadva”).
- **A brief határán túl javítva:** `adat/lapgen_bemenetek.tsv` új B80 sora (egysoros, gépies jegyzékbejegyzés; F270.5). A licenckulcs `projekt_adat` (a leképezés a projekt saját táblája; a `Karoli_KH_MEK` kulcs MEK-forrásmegjelölést vonna a lapra).
- A fordítás a lap határán történik (`s6.hely`, a `d13` verslista, a 4.14 hamis lista), a belső kulcsok (Károli, TAHOT, LXX) adat-alakban maradnak: így egyetlen Károli-kulcsos olvasó sem keres „JSir”-t. A Károli-olvasó a „JSir” kódot is feloldja (`Karoli._kod`): a TEREMT-002 `JSir 2:8` adatsora így nem marad némán szöveg nélkül. A Sir 2:8 és a Sir 3:47 Károli-szövegét a lap egyik nézete sem írja ki (a main lapja sem): a mérce a Károli-olvasón teljesül (`JSir 3:47` és `Sir 3:47` ugyanazt a szöveget adja).
- A GK-04 (`lxx.egyezes_kapu`) és a 4.6 szavankénti kapuja átírva: a szó mondatának száma a szó saját versszáma, és legfeljebb az 5. szakasz összesítése; a szavankénti versek az 5. szakasz versei közt vannak, és az 5. szakasz minden héber szavas verse legalább egy szó versei közt van. A régi összeg-/szópár-szabály az új számlálóval nem tartható.
- A HF12-szabály a 2. tábla `TOBB_TOKEN` szabályát tükrözi; a több verses 2. táblasort a kapu nem méri (nem tudni, melyik versre szól a „—”).
- A `TERKEP.md` generált (E46): a `lapgen_terkep.py --ir` írta újra.

## A brief 10. lépéséhez (részleges kapu)

Ebben a szakaszban `push_elott.py --reszleges` nem futott; a köztes pushok előtt a `--gyors` (0 hiba). A csak dokumentumot érintő commit (jelentés, kérdésfájl, átadó, brief-fejléc) után teljes kapu nem fut. Az 1. körben a `naplok/F<nn>_jelentes.md` és a brief fejléce volt az ismeretlen útvonal, amely teljes kaput indított; ezt a zárásnál mérni kell, nem kivárni.

## Z21-mérés (részmérés-pont)

A brief 7. lépése szerint, a K7 kérdés bemenete.

**Fajtánkénti ár.** A szakasz munkaideje kb. 1,7 óra (18:31–20:15; a commit-időbélyegek szerint szünet nem volt), 3 generálás és egy csak-kapu futás. A kód egy alágens-futás volt mind a 7 fajtára (51 perc), így a fajtánkénti ár becsült megoszlás, nem mérés:

| egység | fajták | gazda (ok, terv, ellenőrzés) | kód (alágens) | generálás |
|---|---|---|---|---|
| A + B közös gyökér | HF07, HF13, HF14, HF32, HF33 (+ HF34) | kb. 25 perc (a HF32 két javítással) | kb. 20 perc | közös |
| C | HF11 (+ HF27) | kb. 8 perc | kb. 8 perc | közös |
| D | HF12 | kb. 8 perc | kb. 8 perc | közös |
| K6 | HF130 | kb. 10 perc | kb. 10 perc | közös |
| K4, K5 | — | kb. 15 perc | — | — |
| közös rész | alapvonal, kapuk, gyors próbák, jelentés | kb. 30 perc | (a kapuk a fenti időkben) | 3 + 1 |

**Közös gyökér.** A 7 fajtából 5 két közös számítási okra megy vissza (A: tartomány-vers; B: helyettesített token), és ugyanez a javítás vitte el a HF34-et. A B gyökér a 2. szakaszban is él: a HF29 (a kártyáról hiányzó 1Móz 3:17 és 5:29) az 5. szakasz helyettesítéséből jön, a HF38 (sém → καλέω) a HF32 SECE-okából.

**Visszatérő hibafajta.** A HF01 mintája (a BDB-példa leírása mint jelentés) visszatért a 4.2-es kártyán (K4, HF-K4): az F269 javítása az `e2` útján készült, a kártya ugyanazt a glosszát más úton kapja. A HF12 rokona (HF-F270b) a Thayer-oldalon jelent meg.

**Becslés a maradék 14 fajtára.** Ebből kettő mellékesen eltűnt (HF34, HF27), marad 12 (HF26, HF28–HF31, HF35–HF41).
- *Mondatfajtánként:* a 12 fajta kb. 9 gyökérre megy vissza (HF35–HF37 egy: a tulajdonnévi homográf a társlistán; HF38 a HF32 SECE-gyökere; HF29 a B gyökér 5. szakaszbeli fele; a többi egyedi). Ezen a körön mérve (7 fajta, 5 gyökér, kb. 1,7 óra, ebből kb. 0,5 közös rész) kb. 0,25 óra gyökerenként, egyedi gyökérnél inkább 0,3–0,4: **kb. 3–4 munkaóra**, 2–3 generálással, egy körben. Ehhez jön a K4 (a közös `szotari_glossza`, kb. 0,5 óra) és a HF-F270b (kb. 0,3 óra).
- *Táblára cserélve (Z22):* a 12 maradék fajtából csak egy-kettő számot felmondó mondat; a többi tartalmi állítás (rossz szó a társlistán, hamis „mögött” szó, gyök-ellentmondás, sajtóhibás hely jelölése). Ezeket a táblára cserélés nem javítja, csak más alakban mutatja ugyanazt az adatot. A cseréhez a 4. szakasz érintett pontjainak új sablon- és táblaterve, jóváhagyás és generátor-átírás kell: **kb. 6–10 munkaóra**, és a tartalmi hibák kb. fele utána is javítandó.
- **Ajánlás:** a 2. szakasz mondatfajtánként, egy körben. A D4 szerint eddig kb. 5,0 + 1,7 = 6,7 munkaóra telt el a 20-ból.


---

## 2. szakasz (a K7/K8 válasza után; az új tervező gazda, claude-opus-5-5)

*Alap: a szerkesztő döntése, 2026-12-06 („Igen, ott cserélj”; „Igen, így”, F241-K7), az integrátor üzenete az új gazdának (a K7/K8 válasza), és két további integrátori döntés: nincs cserehatár (a szerkesztő: „nem az ismeri a kódot és tervez - nem kell cserehatár”; „1 m a kontextus”), és a független fájlokat érintő javítások párhuzamosan íródnak (a szerkesztő: „igen, írd meg neki”). Modell: a gazda claude-opus-5-5 (a brief `modell: opus`: egyezik); az okkereső alágensek claude-opus-5-5, a végrehajtók claude-sonnet-5-5 (`vegrehajto-sonnet`). Kontextus: a tömörítés ki van kapcsolva; tömörítés és figyelmeztetés nem volt.*

### Mérce

Proveniencia: `scope=TEREMT-001,HAMART-001,ISTENTISZT-001 | forras=lapgen_gyors_proba.py --osszevet (main: b5253133 lapja; javított: d89dac2e, ~/.pardes/f270/uj4) és --csak-kapu a main lapján (E-1) | ts=2026-12-06`.

| fajta | hely (Z19) | ok | javítás (commit) | kapu | main | javított |
|---|---|---|---|---|---|---|
| HF35–HF37 `s4.p6.tars.elem` | T:827, H:1891, H:1903 | a B36 Strong-száma az LXX_OS homográf-hibáját hordozza (N249); a társlistán a homográf-őr nem futott | közös `lxx.lemma_tulajdonnevi`/`tars_szo`, az 5. szakasz és a társlista is ezt hívja (A-1) | HOMOGRAF_SZOLAP | 1 / 2 / 0 | 0 |
| HF38 `s4.p7.csalad` | I:894 | a HF32 SECE-gyökere: a sém első családi megfelelője a καλέω, ennek családjából az ἐπικαλέω a kárá közvetlen megfelelője | `szotari_sece._Szamolo.csaladi_megfelelok`: egy szabály a 4.6 versítéletére, a párra (`_van_par`) és a 4.7 családmondatára (A-2, A-4) | CSALAD_PONTOS | 0 / 0 / 1 | 0 |
| HF39 `s4.p7.zaro.tobbi` | H:1193 | a családi ág csak héberül futott; a görög „többi” mondat nem látta a héber rész családját | a görög rész a héber rész családjait használja; új mondat `s4.p7.csalad.gorog` (A-3) | ZARO_CSALAD | 0 / 1 / 0 | 0 |
| HF30 `s4.p2.jel.mark` | I:827 | a `forras_javitas` ág a forrás sajtóhibás alakját tette a címbe | a cím a Károli-vers (B-1) | MARK_MOTIVUMVERS | 0 / 0 / 1 | 0 |
| HF31 `s4.p2.olv.sor.csak_alak.ures` | I:535 | a görög kifejezéssel nyíló Thayer-szakasznál a glossza üres maradt | `szotari_glossza.thayer_glossza` tartaléka: az első magyar „…” idézet (B-2; a teljes Thayeren 39 szakasz) | — (generátorteszt) | | |
| HF-K4 (F241-K4) | T:763, I:794 | a kártya nem kapta meg az F269 `e2`-javítását | közös `szotari_glossza.bdb_olvasoi_glossza` (kártya, 2. tábla, olvasó szókártyája; B-3; a teljes BDB-n 38 rövidülés, 11 None) | BDB_PELDA_CIMKE kiterjesztve | 1 / 0 / 0 | 0 |
| HF-F270b | T: G0012 8 sor | a tagolatlan ág csak héber szóra futott | `Gerinc.thayer_tagolatlan`, a 2. tábla és a kártya közös segédje (B-4) | PONT_HOZZARENDELES | 8 / 0 / 2 (1. szakasz után 7 / 0 / 0) | 0 |
| HF26 `s4.p13.lelet` | I:1031 | a szólista a B03 `karoli_szo` kivágásának minden szava | `_Szamolo.motivum_szavai`: a B54 a motívumsor Strong-számához köti (C-1); ISTENTISZT 13 → 4, HAMART 25 → 23, TEREMT 17 → 10 | — (generátorteszt) | | |
| HF28 `s4.p14.rejtett.sor` | I:1059 | az „eredeti szó” a teljes kombináció volt, nem a hiányzó kulcsszó tagja | `kulcsszavak_tagokkal` (C-2) | — (generátorteszt; a lap nem mondja meg, melyik kulcsszó melyik szóé) | | |
| K8 `s4.p14.kov*` | I:1055, H:2204 | a `{talalat}` = kulcsszavas sorok − rejtett + hamis, nem az olvasó találata | `bemenet/karoli_kereso.py` (az olvasó szótári alakos keresése a teljes Károlin), `_Szamolo.kereses`, új mondatok (C-3, F270.18, F270.20) | KAROLI_KERESES | — (a régi mondaton nem mér) | 0 |
| HF40 `s4.p8.eredet.bdb_gyok.nincs` | I:987 | a „nincs adat” ág csak az OSHL-t nézte, a B18-fejet nem | `szo_eredet._fej_gyok`: egyetlen héber szó vagy „ismeretlen”/„kétséges” (D-1, F270.16) | EREDET_GYOK | 0 / 0 / 1 | 0 |
| HF41 `s4.p8.rokon.megj.iras` | I:979 | a B38 négy sora a BDB-szöveg Sefaria-frissítése előtt készült | az „írás nélkül” megjegyzés csak, ha a B24-ben sincs írott alak (D-2); az adat a K12 kérdése | IRAS_NELKUL | 0 / 3 / 1 | 0 |
| HF29 `s4.p2.helyein` | H:1459 | az adatsor soronként egy kulcsszót tart; a TAHOT szerint a szó a versben áll | **döntésre vár** (F241-K10) | — | | |

**A régi kapuk** (javított − az 1. szakasz lapja, TUDOMANYOS): `PONT_HOZZARENDELES` TEREMT 7 → 0, `ALLITAS_SZAM` ISTENTISZT 16 → 14; más változás nincs. Közben egy téves jelzés: a `SZAM_EGYEZTETES` HAMART 3 → 4 a K8 hiány-ágának „1 további helyét” fordulatára (a „további” a kapu mennyiségjelzője); a kaput nem lazítottam, a még jóváhagyásra váró mondatból a „további” elmaradt (F270.20), utána 3.

**Visszaesés-kapu** (`visszaeses_kapu.py <ID> --uj ~/.pardes/f270/uj4/…`, régi: `origin/main`): `RENDBEN	TEREMT-001	egyik kategóriában sincs több találat, mint a régi lapon` · `BUKÁS	HAMART-001	visszaesés a régi laphoz képest 1 kategóriában: VISSZHANG BUKÁS (0 → 1)` · `RENDBEN	ISTENTISZT-001	egyik kategóriában sincs több találat, mint a régi lapon`. A HAMART-bukás oka mérve (F241-K11).

### A menet

1. **Indulás** (20:55): modell-ellenőrzés, a `PARDES_CSERE_KUSZOB` 330000 és az `autoCompactEnabled: false` ellenőrizve; utána az integrátor döntése: nincs csere. A K7/K8 válasza a kérdésfájlba (F270.14).
2. **Okkeresés** (20:58–21:09): négy párhuzamos okkereső alágens (opus), fájlt nem írtak, a lapgent nem futtatták; diagnosztikai szkriptek a valódi bemeneten. A gazda a jelentéseikből tervezett.
3. **Sablonsorok** (21:10, F270.15): a HF39 és a K8 új sorai a közös táblába, a csoportok indulása előtt, hogy egyik csoport se nyúljon hozzá.
4. **Kód, párhuzamosan** (21:12–21:57): négy `vegrehajto-sonnet` csoport, mindegyik saját munkapéldányban (worktree), a közös fej 4856c720:
   - A (görög rész: `lxx.py`, `md/lxx.py`, `szotari_sece.py`, `md/szocikkek.py`): HF35–HF39, `_van_par` — 21:12–21:46;
   - B (kártya, glossza: `kartya.py`, `kartya_lap.py`, `gerinc.py`, `szotari_gerinc.py`, `szotari_glossza.py`, `olvaso_szerver/blokkok.py`): HF30, HF31, HF-K4, HF-F270b — 21:12–21:55;
   - C (Károli: `szotari_karoli.py`, `md/szotari_karoli.py`, új `bemenet/karoli_kereso.py`): HF26, HF28, K8 — 21:12–21:57;
   - D (szóeredet: `bemenet/szo_eredet.py`, `bemenet/nyelvi_hatter.py`, `szamitas/nyelvi_hatter.py`): HF40, HF41 — 21:12–21:32.
   A négy csoport fájlhalmaza (a tesztfájlokat és a sablontáblát is beleértve) diszjunkt volt; az összefésülés cherry-pickkel, ütközés nélkül. **Nyereség:** a kódírás 45 perc a sorban futó kb. 142 perc (20 + 34 + 43 + 45) helyett, kb. 97 perc. Az 1. szakasz egyetlen alágense 51 percet írt 7 fajtára; most 45 perc alatt 11 fajta, a K4, a HF-F270b és a K8 készült el.
5. **Átvétel és a gazda ellenőrzése** (21:32–22:08): minden alágens-commit `git show --stat`-tal; három gazdajavítás:
   - HF40 (F270.16): a D-1 a héber betűvel kezdődő, de magyar farokkal folytatódó fej-kivonatot is állításnak vette („A BDB szerint a gyöke: משׁה szóból származtatja …” lett volna más lapokon); a szabály csak egyetlen héber szóra;
   - K8 (F270.18): a gyors próba lapján „a „hív” 257 versben áll … a motívum 6 olyan helyén nem áll” — hamis, mert a „hív” a motívum 18 helyén áll, csak a szótári alakos keresés a régies alakok egy részét nem találja; a mondat most a keresés eredményét mondja („257 verset ad”);
   - `teszt_szocikkek` (F270.17): a HF39 szándékolt hatása a várt értékben.
6. **Kapuk** (22:08–22:41, E-1, egy `vegrehajto-sonnet` a munkakönyvtárban, sorban): hét új fajta (HOMOGRAF_SZOLAP, CSALAD_PONTOS, ZARO_CSALAD, MARK_MOTIVUMVERS, EREDET_GYOK, IRAS_NELKUL, KAROLI_KERESES) és a BDB_PELDA_CIMKE kiterjesztése a kártyára; bekötve a gyors próbába (a hívó adja az adatot: homográf-halmaz, motívumversek, B24, Károli-számláló, szó → Strong); `teszt_f270_e` 30/30; a `TERKEP.md` a generátorával. F270.19: a két fajtaszám-teszt 22-re.
7. **Gyors próbák** a gép sorában: b209d87b (133 mp), 164dc898 (122 mp), d89dac2e (122 mp).
8. **Tesztek:** `f270_a` 22, `f270_b` 17, `f270_c` 19, `f270_d` 11, `f270_e` 30, `f270` 43, `hibafajta`, `szocikkek`, `kartya` 35 — mind zöld a végső fejen (a célzott futások összesen 130 + 53 + 35 + 19). Egy korábbi `teszt_kartya`-futás 5 hibája (21:55, a C átvétele előtt) a mai fejen nem ismétlődik (35/35). A `teszt_tetelmerce` G0264-bukását, amelyet a B csoport jelzett, nem tudtam reprodukálni (a régi és a mai fejen is 60 teszt, ebből 52 kihagyva, mert szerver kell). `push_elott.py --gyors`: 0 hiba (E-1 után).

### Technikai döntések (DT920)

- **A K8 mérési szabálya** az olvasó-szerver alapértelmezett, szótári alakos keresése (`kereses.szo_kereses`, `mod='szoto'`), a teljes Károli-szövegen, szövetségi szűrés nélkül; a számok egyeznek az olvasóéval. A lap a keresés eredményét mondja, nem a szó előfordulását.
- **A C csoport új bemeneti modulja** (`bemenet/karoli_kereso.py`, a brief határán túl): a `teszt_szerkezet` GK-02 és GK-08a kapuja a keresőindex építését a számítási rétegben nem engedi. Elfogadva.
- **A HF41** a generátorban csak a hamis megjegyzést szünteti meg; az írott alakot nem tölti ki a B24-ből (a B38 ellenőrzött adat; K12).
- **A HF26 `hely_szam`-ja** a legalább egy megmaradt szót tartalmazó sorokat számolja (HAMART 49 → 48).
- **A HF-K4 szabálya** szűkebb, mint az F269-é: csak igehely-vágásnál, legalább 3 szavas mellékmondatnál, előremutató névmás nélkül vág (különben a „mihelyt, amikor” is elesne); a kapu ettől független, a javított lapon 0.
- **A `_van_par` bekötése** (A-4) külön commitban, előtte–utána mérve: az 5. szakasz sorai, számlálója és foka a három lapon azonos, csak az ISTENTISZT 4.6/5. bevezetője mond egy szót a kettő helyett.
- **A K8 hiány-ága** („nem találja meg”) a `SZAM_EGYEZTETES` kapu téves jelzése miatt nem a kapuval, hanem a mondattal igazodott (F270.20).

### Vakfolt és nem mért

- A HF26, HF28, HF31 kész-lap kapu nélkül, generátorteszttel; a CSALAD_PONTOS és a ZARO_CSALAD a görög `s4.p7.csalad.gorog` mondatra nem mér; az IRAS_NELKUL a B38 „I. szócikk” szűkítését nem látja.
- A HF40 és a HF-K4 a teljes BDB-n más lapokon is változtat (84, ill. 49 pont); ezt csak bemeneti szinten mértem, más motívum lapján nem.
- A lapgen-tesztsor (teljes), a teljes `push_elott` és a független ellenőrzés a zárásnál (brief 10.) jön, a K9–K12 válasza után.

### A 2. szakasz munkaideje (D4)

20:55–23:05, kb. 2,2 munkaóra, szünet nélkül (a commit-időbélyegek és a gyors próbák naplója szerint). Benne a fix rész (olvasás, okkeresés, gyors próbák, jelentés, kérdés) kb. 1,0, a kód és a kapuk kb. 1,2 óra. A Z17-től eddig kb. 8,9 munkaóra.

---

## 3. kör: a K9–K12 válasza után (2026-12-07; a tervező gazda, claude-opus-5-5)

*Alap: az integrátor válaszai (local_9a4457ef, 2026-12-07; `naplok/F270_kerdes.md` „A K9–K12 válasza”), és a szerkesztő szavai: „teljesen jó volt eddig a károli rész nem tudom mi az a zavar” / „ha csak a számok voltak rosszuk javitsuk, de szerintem a megfogalmazás jó volt” (K9 1.), „Igen, elfogadjuk” (K11). Munkaidő: 07:22–09:40, kb. 2,3 munkaóra (szünet nélkül). A Z17-től eddig kb. 8,9 + 2,3 = 11,2 munkaóra a 20-ból.*

**Mért lelet:** a HF29 is eltűnt (az árar kártyáján az 1Móz 3:17 és az 5:29; a 17 pár a kártyára és a 4.6-ra került); a 4.14 következtető mondata a main megfogalmazásával, de az együtt kereső olvasó valódi találatával áll (ISTENTISZT 35 → 49, HAMART 2323 → 2543); a V7 az új lap alakján is mér; a K11 elfogadási sora bent. A javított lapon (`~/.pardes/f270/uj5`, 98f8234f; a kapuk bbcd4d60-n) a visszaesés-kapu mindhárom lapon RENDBEN, a régi kapuk egyike sem nőtt, a 2. szakasz kapui 0-t adnak.

### K9 1. — a 4.14 Károli-része (F270.25–F270.30)

- **Visszavonva** (F270.25): a K8 mért keresési mondata és sablonsorai (C-3, F270.18, F270.20), a `KAROLI_KERESES` kapu. A HF26, a HF28 és a K8 többi jóváhagyott pontja marad.
- **A számok** (F270.28, a H végrehajtó; F270.27 és F270.30 a B55): a `s4.p14.kov` / `s4.p14.kov.rejtettel` szövege a main-é; a `{talalat}` a kulcsszavas kombinációk uniója, ahol egy kombináció versei azok a Károli-versek, amelyekben minden kulcsszava áll (szótári alak szerint, a teljes Károlin, a `bemenet/karoli_kereso.py` indexéből); a `{szazalek}` ebből a nem motívumversek aránya; a `{rejtett}` a kulcsszavas sorok azon versei, amelyeket a keresés nem talál. A kulcsszó-lista ismétlés nélkül (HF125).
- **A B55 „hív”-alakjai** a forrásban (`eszkozok/szoto/hibrid.py`, kivételtábla), a B55 a generátorával újraépítve: hívni, hívák, hívám, híván (F270.27; 7 sor változott, a három igekötős alakkal: Behíván, egybehívák, összehívák — mind helyesebb), majd hívj, hívnám, hívlak (F270.30; 5 sor). A „hívás” főnév, nem a „hív”: ezért 49 az integrátor 50-ével szemben (Bír 15:19).
- **A lapon** (régi = a main lapja, ~/.pardes/f270/alap → új = uj5):

| motívum | régi | új |
|---|---|---|
| ISTENTISZT | `Aki a Károliban a „hív” vagy a „segítségül” vagy a „név” vagy a „hív” vagy a „segítségül” szóra keres, a 35 találat 49%-a nem a motívumhoz tartozik, és a motívum 2 helyét nem találja meg; …` | `Aki a Károliban a „hív” vagy a „segítségül” vagy a „név” szóra keres, a 49 találat 63%-a nem a motívumhoz tartozik, és a motívum 2 helyét nem találja meg; …` |
| HAMART | `Aki a Károliban a „föld” vagy az „átkoz” szóra keres, a 2323 találat 99%-a nem a motívumhoz tartozik, és a motívum 1 helyét nem találja meg; …` | `Aki a Károliban a „föld” vagy az „átkoz” szóra keres, a 2543 találat 98%-a nem a motívumhoz tartozik; …` |
| TEREMT | a lapon nincs Károli-pont (B53) | a `_Szamolo` szerint 68 találat, 54%, 13 rejtett (régi: 76, 58%, 11) — nem jelenik meg |

- **A nem-motívum versek bontása** (`scope=ISTENTISZT-001,HAMART-001 | forras=szamitas/szotari_karoli egyutt_talalat + B54 párok (a gazda szkriptje) | ts=2026-12-07`):
  - ISTENTISZT: 49 találat, 18 motívumvers, 31 nem; ebből 13-ban a kombináció eredeti szavai is állnak (1Krón 16:8, Zsolt 79:6, 99:6, 105:1, Ézs 64:6, Jer 10:25, JSir 3:55, Zak 13:9, ApCsel 9:14, 9:21, Róm 10:12, 10:14, 2Tim 2:22), 18-ban nem; a hamis listán 0 (a lista ezen a lapon a saját definíciója szerint üres).
  - HAMART: 2543 találat, 40 motívumvers, 2503 nem (98%); ebből 214-ben az eredeti szó is áll, 2289-ben nem; a 2066-os hamis listán ebből 2040.
  - A HAMART rejtett-listája 1 helyet sorol (1Móz 12:3, a `karoli_szo` szerint), a mondat nem: a vers „a ki téged átkoz” szava miatt a keresés megtalálja. A két szám más mennyiség, a lista a saját definíciójával maradt (az integrátor).
- **A kapuk utána:** `SZAM_EGYEZTETES` HAMART 3 (a main lapján is 3; a K8 „további” jelzése a mondattal együtt eltűnt); visszaesés-kapu: TEREMT RENDBEN, HAMART RENDBEN (az elfogadott növekedésen túl: 1), ISTENTISZT RENDBEN.

### K10 — HF29: a szó helyei a TAHOT szerint (F270.F-1, F-2, F270.32)

- **A szabály** (`szamitas/szocikkek._Forrasok.szo_versei`, egy hely): a szó versei = a motívum azon (ószövetségi) versei, amelyekben a szó a TAHOT szerint áll, és a mai szabály versei; görög szónál a mai szabály (a `token_szam` TAGNT-tokent nem ad). A motívumsorok nem változtak.
- **A 17 pár** (mind HAMART; a BDB idézi: 14): H0056 Jer 23:10 · H0127 1Móz 4:10, 4:11, 5:29, 12:3, 5Móz 28:18, Ez 12:19 (nem idézi) · H0779 1Móz 3:17, 5:29 · H2403 Hós 10:8 · H2555 1Móz 6:11 · H6093 1Móz 3:17 · H7451 1Móz 8:21, Jer 6:7 (nem idézi), 12:4, 23:10 · H7843 1Móz 6:13 (nem idézi).
- **Az új értékek** (mérve, előtte → utána; a kártya és a 4.6 egyezik): H0127 11 → 17, H7451 1 → 5, H0779 4 → 6, H0056, H2403, H2555, H6093, H7843 +1; a TEREMT, az ISTENTISZT és minden görög szó változatlan. Az árar kártyája (uj5): `**A motívum helyein:** 1Móz 3:14, 3:17, 4:11, 12:3 → Qal — átkoz, átkozott · 1Móz 5:29 → Pi'el — átkozni, átok alá vetni. A szótár ezt a helyet nem idézi: 5Móz 28:18.` (régi: `1Móz 3:14, 4:11, 12:3 → Qal — átkoz, átkozott. A szótár ezt a helyet nem idézi: 5Móz 28:18.`). Az 5. szakasz táblája bájtra azonos.
- **Technikai döntés (DT920): a 4.9 és az áttekintő tábla „hely”-e sor marad.** Ezek a motívum helyeit számolják (egy sor = egy hely, a helyenkénti szerepszöveggel, pl. „első kimondás”), nem a verseket; a K10 szerint a motívumsorok nem változnak, és a plusz versekhez nincs 2. táblás cella. A két egység más: a kártya és a 4.6 „N versében áll”, a 4.9 és az áttekintő „N hely”; mindkettő igaz. Ha az integrátor a 4.9-et és az áttekintőt is versre kéri, az külön döntés (az áttekintő egysoros, a 4.9 nem köthető verses alapra).
- **A kapu** (F270.32): a `SZO_VERSSZAM` elvárt száma a TAHOT-szabály szerint (a szó 2. táblás versei és a motívum minden ószövetségi verse, amelyben a szó áll); a javított lapon 0, a main lapján 8.

### K11 — VISSZHANG

- **A V7 kiterjesztése** (F270.24, külön commit): a V7 az új lap „a vizsgált verseken kívüli N versből x versben (y%)” alakján is méri a sávot (a sávmondat a cellában vagy a jegyzetjel mögött a tábla alatt) és a számok egyezését; a V5 kiemelt-mintája az új alapvonalat elfogadja. Visszaesés-kapu a javított lapon előtte és utána azonos (TEREMT RENDBEN · HAMART BUKÁS VISSZHANG 0 → 1 · ISTENTISZT RENDBEN); szándékosan elrontott HAMART-lapon 0 → 3. `teszt_visszhang_kapu` 24/24.
- **Az elfogadási sor** (F270.29): HAMART-001 VISSZHANG BUKÁS 0 → 1, a szerkesztő: „Igen, elfogadjuk”.

### Halasztott tételek (nem esnek ki)

| tétel | mi | hol |
|---|---|---|
| K11 javítása | a 9. szakasz „Mit mutat” oszlopának ismétlődő Septuaginta-kerete az oszlopfejbe, a cellában csak „188/197 (95%)” | a kiadás előtti táblaterv (a szerkesztő, 2026-12-07: „Igen, elfogadjuk”) |
| K12 | a B38 négy sorának adatfrissítése (alak, kiejtés) és a H7121 arámi „romlott” jelzés | külön kis adatlépés az F270 PR-ja után, független ellenőrrel |
| HF40 maradéka, H8034 Strong-fenntartás, az `egyezik()` igekötő-hatása | l. a kérdésfájl „Talált hibák” táblája | a következő generátoros kör bemenete (az integrátor) |
| a 4.9 és az áttekintő tábla egysége | ha versre kell (fent, K10) | az integrátor döntése, ha kéri |

### A gazda hibája ebben a körben

A cf1c6557 a push előtti kapu (`push_elott.py --gyors`) HIBA-ja ellenére került az originre: a push-parancsot a kapu kimenetének ellenőrzése nélkül fűztem a futás után. A hiba a `TERKEP.md` elavulása volt (E46, az F270.32 új segédje után); a bbcd4d60 javítja, utána a `--gyors` 0 HIBA, és csak ezután ment újra push.

### Párhuzamosítás ebben a körben

A K10 (F, saját munkapéldányban, 07:23–07:52) párhuzamosan ment a gazda V7-javításával és a G/H lépéssel (a fő könyvtárban, 07:34–07:57); a fájlhalmazok diszjunktak voltak, az átvétel cherry-pickkel, ütközés nélkül.

### Könnyített zárás (DT1064 (1); brief 10.)

- **Független ellenőr nem fut:** a lapok nem kiadhatók.
- **Ellenőrzés nélkül marad:** a kód független átnézése és a javított lap friss szemmel való olvasása.
- **Helyette mér:** a gazda soronkénti diff- és lapösszevetése a main lapjához (a gyors próba `--osszevet`-je, a fenti régi → új sorok), a kész lapot néző kapuk (a 2. szakasz hét új fajtája és a régiek; a javított lapon a célzott kapuk 0), a visszaesés-kapu (mindhárom lap RENDBEN), a teljes `push_elott.py` a lapgen-tesztsorral (lent), és az integrátor lapnézése a PR-on (a 4.14 új száma mindhárom lapon). A záró teljes lapolvasás a Z23-ban jön, külön sessionnel.

### A teljes `push_elott.py` (08:48–09:52, bbcd4d60)

- **F251 lapgen-tesztsor:** `RENDBEN … nincs új bukás (lapgen_teszt_kapu.py --futtat) [2092 mp]`.
- **HIBA, mind régi, a main fején is (mérve az `origin/main` 0c7cd0bb külön munkapéldányában, ugyanazzal az adatbázissal):**
  - `teszt_tetelmerce` t22 (G0264, „Magyar fordítás nincs · az angol eredeti áll” helyett „Lefordítva · gépi fordítás”): az `origin/main`-en is FAIL;
  - `teszt_sebesseg` (Zsolt 119: 371–394 ms > 300 ms; H7451: 364 ms > 250 ms): az `origin/main`-en is FAIL (372 / 364 ms), géphez kötött (load ≈ 1,1);
  - `bekotesi_leltar --osszevet`: „nincs pardes.db” (környezet); a `PARDES_DB=/home/biblialex/pardes/pardes.db` megadásával az ágon `0 HIBA: ami az alapon látszott, az az ágon is látszik.`
- A négy ismert helyi bukás (`teszt_angol_javitott`, `teszt_bdb_vers_jelentes`, `teszt_blokkfej`, `teszt_olvaso_javitocsomag`) a listán áll. A t22 és a sebesség nincs az `adat/ismert_helyi_bukasok.tsv`-ben; felvételük nem e kör döntése (az integrátoré).
