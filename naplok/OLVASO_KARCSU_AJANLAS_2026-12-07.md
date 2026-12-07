# A karcsú olvasó: ajánlás árral és haszonnal (2026-12-07)

**Lelet:** a 72–129 session-órás olvasó-becslésből kb. 25–50 óra a bevételhez és az offline-hoz az első kiadásban nem kell. A karcsú olvasó két szakaszban **47–79 session-óra**: (1) ingyenes alap olvasó új navigációval és offline Károlival 29–49 óra, (2) szakasz-nézet és előfizetés 18–30 óra. A kötet (PDF) után a legolcsóbb bevétel nem az olvasóból jön, hanem a további kötetekből (könyvenként kb. 1 session-óra + kb. 2 óra mintaolvasás a szerkesztőtől; `naplok/BDB_KIADVANY_ALLAPOT.md` 6.).

**A szerkesztő kérése szó szerint** (2026-12-07, a 72–129 órás becslésre): „gondoljuk az az olvasó újrairását is, ha ez ilyen sok idő”.

*Az integrátor (local_52ae495f, `claude-opus-5-5`, kért: Opus high) ajánlása. Proveniencia: a 21–34 órás kiszolgálás + offline tétel `naplok/OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md` 4. (×1,7); a csomagméretek `naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md` D1, D2; a mai olvasó moduljai és sorszámai: `eszkozok/olvaso_szerver/` (`wc -l`, a docstringek), ts=2026-12-07. A 72–129 órás bontás az előd integrátor (local_cbb18497) 2026-12-07-i válaszából; minden más óraszám becslés (`manual`). Kódot, adatot, döntéssort nem írtam; munka nem indul: az olvasó az `IRANY.md` szerint az ANTROP-001 próbalapig szünetel.*

## 1. A karcsú olvasó: mi kell a bevételhez és az offline-hoz

A sorrend a DT972-é (generátor → alap olvasó a Károlival → szakasz-nézet → fizetős réteg); a négy laptervi szabály a DT1007-é.

**1. szakasz: ingyenes alap olvasó, offline-nal**

| tétel | session-óra | a 72–129-es bontásban |
|---|---|---|
| Az olvasóterv: a 4. lépés döntése (#1056) + mockup két nézetre: fejezet a navigációval telefonon, szakasz-nézet | 3–5 | 8–15 (a 9 lépés mind) |
| A bibliai navigáció és a fejezetnézet újraírva, a mai lapgyáron (`oldalak.py`); közben a DT1007 1–3. szabálya: sütifüggetlen lap, a fejezetlap nem ágyaz be szóadatot és BDB-számlálót, a szó- és verspanel a kliensben nyílik | 8–14 | 10–20 |
| Blokk-jegyzék két mezővel: `jog` (ingyenes / előfizetői) és `offline` (be / csak online), a mai blokk-regiszter (`blokkok.py`) és hozzáférési konfig (`konfig/hozzaferes.toml`) bővítéseként | 3–5 | 15–25 (a négy dimenzió rácsa) |
| Kiszolgálás: a VPS hideg olvasásának mérése (2–3 óra), utána nginx-gyorsítótár a kiadás-kulccsal | 5–9 | a 21–34 része |
| Offline (a) és (b), ingyenes: service worker, a Károli + Strong-párosítás + alapszótár csomag (kb. 6,3 MB); első lépésként az iOS-főképernyős próba a 7 napos törlési szabályra | 10–16 | a 21–34 része |
| **együtt** | **29–49** | |

**2. szakasz: előfizetés (az első olvasói bevétel)**

| tétel | session-óra | a 72–129-es bontásban |
|---|---|---|
| Szakasz-nézet (a kirakat, DT971) a kötet verssorrendes generátorának kimenetéből | 4–8 | 8–15 |
| Fizetős réteg: Stripe Checkout (Managed Payments), Clerk-belépés, jogosultság-tábla csak eseményből (D10), 30 napos offline jegy (D3), az előfizetői offline csomag (c, kb. 25 MB) | 14–22 | 10–20 + az offline (c) része |
| **együtt** | **18–30** | |

**Összesen 47–79 session-óra** a 72–129 helyett. Pénz: fejlesztési költség 0 USD; üzemben a Stripe Managed Payments +3,5%-a, a Clerk az ingyenes csomagban (DT978, DT979).

## 2. Mi marad el vagy megy későbbre

| elhagyott vagy halasztott | miért nem kell az első kiadásba | megtakarítás (óra) |
|---|---|---|
| Az olvasóterv 5–9. lépése teljes körben (útpróba mind a hat útra, teljes jegyzék, külön építési sorrend) | csak a két új nézet tervét kell lezárni; a 3–5. út (vers szavanként, motívum, keresés) a mai lapokon marad, átírás nélkül | 5–10 |
| A blokk-jegyzék rácsa: mélység (3 fokozat) × nyelv (HU/EN) | a bevételhez a jogosultság és az offline-jelző elég; az angol olvasó már most is külön, későbbi terv | 12–20 |
| A navigáción kívüli lapok újraírása (szó-lap, keresőlap, tanulmánylap) | működnek; csak a DT1007-sértő részük javul (paraméteres cím, süti) | 2–6 |
| A szókártya offline adatként, kliensoldali megjelenítővel (+8–14 óra, a tanácsadó 12-01-i javaslata) | az előrenderelt töredék egy renderelővel elég; csak ha a próba szerint a letöltés sok | – (eddig sem volt benne) |
| Saját app, UniqueBible-modul, két fordítás egymás mellett, nyelvtani szűrés, olvasási terv | már eddig is későbbre téve (DT1007 és a felület-döntések) | – |

## 3. Mi menthető meg a mai olvasóból

Menthető (`eszkozok/olvaso_szerver/`, 2026-12-07): a Flasktól független lapgyár (`oldalak.py`, 707 sor); minden SQL egy helyen, paraméterezve (`lekerdezesek.py`, 1 406 sor); a blokk-regiszter, amely a licenc- és forrássort maga generálja (`blokkok.py`, 2 923 sor); a hozzáférési szintek, ahol az ismeretlen blokk a legmagasabb szintre esik (`hozzaferes.py`), ez a fizetős blokk biztonsági alapja; a négyágú keresés (`kereses.py`, többek közt Strong-számra és magyar szóra); a lap-gyorsítótár; a statikus export váza (`export.py`); a VPS-telepítés (gunicorn, nginx), az arculat és a betűkészletek.

Nem menthető: a navigáció (a szerkesztő, 2026-11-30: „a biblia navigációt teljes mértékben újra kell irni”); a paraméteres `?szo=` címek és a `Vary: Cookie` (DT1007); a fejezetlap „BDB magyarul: N/M” számlálója (DT1007 2. szabály).

## 4. A kötet után: szakasz-nézet vagy offline csomag?

**Ajánlás:** a kötet után előbb további kötetek (könyvenként kb. 1 session-óra); az olvasóban előbb az ingyenes offline (1. szakasz), a szakasz-nézet a 2. szakaszban, az előfizetéssel együtt.

Indok:
1. Pénzt a kötet és az előfizetés hoz; a szakasz-nézet és az ingyenes offline önmagában nem. A fizetett offline a kötettel már megvan: a PDF a telefonon net nélkül olvasható.
2. Az offline a szerkesztő elsőbbsége (2026-11-30: „Ez a legfontosabb.”), és a legnagyobb ismeretlen is: ha az iOS-próba megbukik, app-héj kell (34–68 óra, `OLVASO_STATIKUS_UJRAVIZSGALAT` 3.). Ezt kell elsőnek tudni.
3. A szakasz-nézet a kötet generátorára ül: a kötet után 4–8 óra, előtte 8–15.
4. A DT1007 szabályai (sütifüggetlen lap, nincs beágyazás) az offline-hoz kellenek először; a szakasz-nézet már ezekre épül.

## 5. A végső állapot többletköltsége

*A szerkesztő kérdése szó szerint (2026-12-07): „de mi lesz a többletköltsége a végső állapotra hozásnak?”*

**Korlát (a szerkesztő kérdésére, 2026-12-07: „abból indul ki amit az olvasóterv 2 -ben össze sem raktunk?”):** igen. A 72–129 órás bontás és ez a tábla felülről becsült tételekből áll, nem az olvasóterv 2. lépésének kártyáiból (#1056: a hat út 47 kérdése, 66 szükséges kártya, köztük 23 ★). A terv szerkezete el is tér tőle: a nyelv nem dimenzió (az angol olvasó külön, későbbi terv), a mélység kártyánkénti jellemző, a valódi munka a 66 kártya a hat rétegen. A „blokk-jegyzék rácsa” tétel ezért valószínűleg túlbecsült, a kártyánkénti munka pedig nincs megszámolva. Alulról számolt becslés: kártyánként ma kész / bekötendő / új, a tervezőtábla `mai_hely` mezőjéből.

**Alulról számolt becslés (F268, 5. lépés, 2026-12-07; részletesen: `naplok/F268_ALULROL_SZAMOLAS_2026-12-07.md`):** a 66 „kell” kártyából 53 ma kész és megjelenik, 12 bekötendő (az adat megvan), 1 új. A kártyaszintű munka 48,5 session-óra (×1,7; 1. szakasz 26,4, 2. szakasz 22,1), 11 kártya a mai lapon marad (0 óra, később 6,4). A nem-kártya tételeket változatlanul hagyva **a karcsú olvasó alulról 94–126 session-óra** (1. szakasz 54–74, 2. szakasz 40–52) a fenti 47–79 helyett; ha a kész blokkok általános megjelenítővel jönnek, 87–119. A lenti tábla felülről számolt sorai ezt nem tartalmazzák. (scope=a 66 kártya | forras=`naplok/f268_mockup/alulrol_szamolas.py`, a tervezőtábla `mai_hely` mezője, a friss `pardes.db` táblalistája; a kártyánkénti óra manual | ts=2026-12-07)

A végső állapot itt a 72–129 órás bontás teljes köre. Ami azon kívül esik (app, angol olvasó, két fordítás egymás mellett, nyelvtani szűrés, szókártya offline adatként), az eddig sem volt benne, és most sem.

| tétel | karcsúban | később, a végső állapothoz |
|---|---|---|
| Olvasóterv (8–15) | 3–5 | 5–10 |
| Blokk-jegyzék rácsa (15–25) | 3–5 | 12–20 |
| Navigáció és a többi lap (10–20) | 8–14 | 2–6 |
| Kiszolgálás és offline (21–34) | kb. 19–29 (az előfizetői csomaggal) | 2–5 |
| Szakasz-nézet (8–15) | 4–8 (a kötet generátorára ül) | – |
| Fizetős réteg (10–20) | kb. 10–18 | – |
| **Átdolgozás a két menet miatt** (a jegyzék sémája, az offline csomag formátuma és a telepített kliensek átállása, a kapuk újrafuttatása, újra-betájolás) | – | **6–12** |
| **Együtt** | **47–79** | **27–53** |

**Végösszeg: 74–132 session-óra a közvetlen út 72–129-e helyett: a többlet kb. 2–3 óra.** A tényleges ráfizetés az átdolgozás 6–12 órája; ezt nagyrészt kiegyenlíti, hogy a szakasz-nézet a kötet generátorán 4–7 órával olcsóbb. A többi nem többlet, csak később fizetendő, és ami nem kell (pl. a mélységrács, ha az olvasók nem használják), az el is maradhat. Pénzben (USD) nincs különbség.

**Csökkentés kb. 1 órával most:** a jegyzék sémájába már a karcsú változatban bekerül a `melyseg` és a `nyelv` oszlop (egy értékkel, felület nélkül), és az offline manifest sémaverziót visz. Így a későbbi bővítés adatmunka, nem átalakítás, és az átdolgozás 6–12 óráról kb. 3–6 órára csökken.

## 6. Kockázat és amit nem mértem

- Minden óraszám becslés (`manual`), a ×1,7 benne. A legnagyobb feltevés, hogy a mai lapgyár bírja a DT1007 szabályait; ha nem, a navigációs tétel +10–15 óra. Ezt a navigáció első napja megmutatja; a becslés másfélszeresénél az integrátor megáll (`MUNKAMENET.md` „Az integrátor munkarendje” 2.).
- A három külső tanácsadó (körönként kb. 0,5–1 USD) most nem kell: a kérdés a hatókör, nem a becslés pontossága; a VPS-mérés és az iOS-próba az első 5–10 órában kalibrál.
- A szakasz-nézet ára a kötet generátorán múlik; ha a kötet nem indul, 8–15 óra.
