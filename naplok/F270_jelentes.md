# F270 — a hibafajtánkénti javítás második köre, 1. szakasz (241 Z20, 2. kör): jelentés a részmérés-pontig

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
