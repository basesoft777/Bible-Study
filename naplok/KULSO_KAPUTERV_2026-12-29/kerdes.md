# Feladat a Codexnek — kaputerv az „Ahol hiányzik vagy gyenge” listára (egymásra épülő csomag), 2026-12-29
*Alap: a szerkesztő, 2026-12-29: „a küldő codex modell tervezze meg, smmit ne változtasson”. A válaszod terv, külső vélemény, nem döntés.*
**Modell:** `gpt-6.1-sol`, `effort=high`. Alágenst ne indíts.

Csak ezt a feladatfájlt hajtsd végre.

## Bemenet — mást nem látsz, a mappán kívülre nem nézhetsz
- Ebben a mappában: `A_okok.md`, `B_kapuk.md`, `C_szamlalok.md`, `D_indoklasok.md`, `E_gorog_alakok.md` (gépi kivonatok a repóból; a számok az eredeti fájl sorszámai).
- Mellettük: `eszkozok/szoveg_csere.py`, mintának arra, hogyan kér egy kapu bizonyítékot (és mit nem igazol: a docstring „KORLÁT” bekezdése).

## Meglévő szkriptek — ezekre építs; egyiket se futtasd
- `eszkozok/folt_kapu.py` — folt-kapu (javítósor csak okhoz kötve) és javítóréteg-kapu (`--javitoreteg`).
- `eszkozok/lap_hibaszam.py` — lapmérő kapu; F8: nem `teljes` hatókörű számláló.
- `eszkozok/ki16_szamlalo/` (`adat.py`, `generator.py`, `proza.py`) — okszámlálók a kész lap szövegén.
- `eszkozok/adatmero/adatmero.py` — közös adatmérő, a számlálószabályokat egy helyről hívja.
- `eszkozok/folt_szamlalo.py` — okszámlálók a teljes adaton (Thayer, SECE stb.).
- `eszkozok/szamlalo_pontossag.py` — a számlálók mért pontossága és teljessége.
- `eszkozok/szoveg_csere.py` — táblavezérelt csere kötelező `útvonal:sorszám` bizonyítékkal.

## Munkamód — kötelező
- Csak olvasol: fájlt nem írsz, nem módosítasz, nem commitolsz. Kód és diff nem kell.
- Mérést ne állíts, amit nem végeztél el; a kivonat számát a kivonatra hivatkozva idézd.
- Tényállítás mellett eredeti `fájl:sor` álljon (a kivonat szerint).
- Ami a kapott anyagból nem dönthető el, írd az „Amit nem tudtam eldönteni” részbe; ne találd ki.
- TSV-t `split('\t')`-vel olvasó, a `csv` modult nem használó megoldást tervezz.

## Kötött határok
- A motívumok határa, a kizárások és a korábbi kutatói döntések nem nyílnak újra (D73, `naplok/F241_IRANYITAS.md:692-699`, a D fájlban).
- Meglévő kapu nem lazulhat.
- Gépi kapu nem állíthatja, hogy egy indoklás igaz; csak azt, hogy van-e ellenőrzési nyoma, vagy hogy gépileg cáfolható.
- Minden a két lap (HAMART-001, ISTENTISZT-001) kiadása UTÁN épülne; a kiadást semmi nem tarthatja vissza.

## Minden lépésben ezt add meg
1. cél · 2. a kapu pontos szabálya · 3. mit fog meg és mit nem · 4. bemenet és tanú · 5. mérce, benne legalább egy ismert hibás és egy ismert jó példa a kivonatból (ha nincs ilyen, mondd ki) · 6. a téves jelzés kezelése · 7. melyik meglévő fájl bővül (új fájl csak indokkal) · 8. ráfordítás: kicsi/közepes/nagy, indokkal · 9. nyitott kérdés a szerkesztőnek.

Példákból írt szabályt mérés nélkül ne adj ki késznek: nevezd meg, mit kell élesítés előtt a teljes adaton lemérni, és mi a ki nem mondott esetek alapértelmezése.

## A lépések egymás után; ha egy pont bizonytalan, mondd ki, ne találd ki

### 1. Kizárási indoklások (D)
412 egyedi tételből 20 volt hibás. Van K-INDOK számláló, de csak rögzített, ismert helyeket néz (A, C).
Kérdés: mit tud gép eldönteni (pl. a megnevezett héber/görög szó vagy Strong-szám áll-e a versben; az idézett Károli-szó szerepel-e) és mit nem; hogyan akadályozza meg egy kapu, hogy új vagy átírt indoklás ellenőrzési nyom nélkül bekerüljön (ujjlenyomat, bizonyíték); mi legyen a csoportos mondatoknál, amikor új vers kerül a csoportba. A már átnézett sorok ne induljanak újra. A D fájl 11 javított indoklása a kivonat szerint még nincs a main-en (PR 1551).

### 2. A 13 nem `teljes` hatókörű számláló (A; B: F8-szabály; C)
Okonként egy táblázatsor: miért szűk ma · általánosítható-e szabállyal a teljes adatra vagy minden generálható lapra · milyen tanúval · várható álpozitív-osztály · vagy miért maradjon név szerinti lista. Csoportosítsd, amit egy közös megoldás lefed. A 13: `lap` hatókörű KI-ATLAG, EREDET-SZURO, F-TART, OSHL-BDB, LXX-TOCSALAD, LXX-TOKEN; `lista` hatókörű NEV-DOMAIN, K-INDOK, THAYER-OCR, L12-BETUCSERE, BDB-VERSHIV, USZ-ONOMA, PROZA-TENY. Ahol a kivonat a számláló kódját nem tartalmazza, jelezd.

### 3. A javítóréteg-kapu (B), az 1–2. lépés elveire építve
Ma csak figyelmeztet: 234 lelet. Ebből 188 elszámolatlan mérésfájl; a többi 46 a javítótáblákról, a megjelenítés közbeni javításról, valamint cikkazonosítós feltételről, megváltozott kivétel-tartalomról, fel nem oldható modulútról és kizárt modul használatáról szól (B kimeneti listája).
Kérdés: mi kell a `bukik` módhoz; lehet-e részenként, lelettípusonként élesíteni úgy, hogy az új lelet már most bukjon, a mai pedig név szerint fogyó listán álljon.

### 4. Hibás görög alakok a Thayerben (E)
A mérés 69018 legalább négybetűs görög szóból 7184 ékezet nélkülit mutat (4802 különböző alak). Ez jelölt, nem hiba. Az ἔθη/ἤθη fajta létező szót cserél létezőre; azt az ékezetszabály nem látja.
Kérdés: olyan számláló, amely tanúval (TAGNT, LXX, LSJ, Macula) dönt, és a jelöltet külön tartja a hibától (és a nem eldönthetőtől).

### 5. Sorrend és összesítő, az 1–4. eredményére építve
Függések; mi mehet párhuzamosan (közös fájlt író munka nem); mi a legkisebb első lépés a legnagyobb haszonnal; mit NEM érdemes megépíteni, és miért.

## Kimenet
A válaszod maga a terv, teljes egészében magyarul, legfeljebb kb. 2500 szó.
- Első sor: `KÜLSŐ VÉLEMÉNY | modell=<tényleges> | ts=…`
- Utána öt mondatos összefoglaló a szerkesztőnek, szakszó nélkül.
- Az 1–5. lépés külön alcímmel.

## Összesítő (a végén)
A szerkesztőnek szóló nyitott kérdések egy listában; „Amit nem tudtam eldönteni”.
