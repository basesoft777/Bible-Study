# Kérdés külső tanácsadóknak: hogyan gyorsítsuk a lapgenerátor hibajavítását? (2026-12-07)

Válaszolj magyarul, legfeljebb kb. 700 szóban. Konkrét, a mi helyzetünkre szabott javaslatokat kérünk, nem általános tanácsot.

## A rendszer

- Bibliai motívumlexikon. A lexikonlapokat (Markdown, oldalanként 1300–3200 sor) egy Python-generátor (`lapgen`, kb. 100 modul, rétegek: bemenet → számítás → megjelenítés) állítja elő adattáblákból (TSV) és egy mondatsablon-táblából (kb. 300+ sablonsor, kitöltendő mezőkkel; egy-, több- és nullaelemes változatokkal).
- A lapok egy része kézzel írt próza (forrásfájlokban), ez külön útvonalon javul, a generátort nem érinti.
- Három próbalap (TEREMT-001, HAMART-001, ISTENTISZT-001) a mérce: minden látható hiba javuljon rajtuk a kiadás előtt.

## A mérés

- Kiinduló felmérés (gépi kapuk + olvasói átolvasás): 309 hibás hely 134 hibafajtában; ebből súlyos (S1: hamis állítás, két szakasz ellentmond, rossz mérceszó) 86 hely 48 fajtában; enyhébb (S2–S4: névelő, egyeztetés, belső kód, Strong-szám a szó helyén, rossz oszlopnév a magyarázatban stb.) 223 hely 86 fajtában.
- Eddig a súlyosból 46 hely tűnt el három javítókörben, kb. 11,2 munkaóra alatt (munkaóra = a modell-session aktív ideje). Ütem: kb. 2,3 hibafajta / munkaóra; a 2. kör 2,2 óra lett a becsült 3,8–4,8 helyett.
- A súlyos maradék: kb. 13 generátoros hely, 23 kézi prózai, 4 adathiba.
- Az enyhébb hibák felmérése (ma): 214 élő hely, 82 fajta. A 62 nem prózai fajta 24 gyökérokra vezethető vissza (11 okcsoport 49 fajtával és 75 hellyel + 12 egyedi + 1 adat). Legnagyobb csoportok: szám-egyeztetés (12 fajta: hiányzó egy-/nullaelemes sablonváltozat), a magyarázó mondat más oszlop-/táblanevet mond, mint a lap (9 fajta, 17 hely), névelő (7 fajta: a sablonmotor névelő-módosítója nincs használva), kereszthivatkozás „innen” mezője (3 fajta, 12 hely). A prózában 122 enyhe hely 20 fajtában (ebből egy fajta 58 helyen: Strong-szám a fordított szó helyén).
- Becslés a generátoros enyhébb hibákra: fajtánként 21–27 munkaóra; közös ok szerint, táblacsere nélkül 9–12; táblára cserélve (a számokat felmondó mondatok helyett tábla) csak 23 hely tűnne el, 6–10 óra ráfordítással.

## A mai munkamenet

- Egy „tervező gazda” (Opus, a VPS-en, hosszú kontextus) hibafajtánként: okkeresés → terv → kódot egy olcsóbb modell ír (párhuzamosan csoportokban: a 2. körben 45 perc a sorban 142 helyett) → minden javított fajtának saját, a kész lapot néző kapuja lesz → gyors próba (a három lap generálása + kapuk, kb. 2 perc) → jelentés → integrátor nézi a lapon → független ellenőr (friss kontextus, egy kör) → PR.
- Mért fix ráfordítás egy körben (2. kör, 2,2 óra): kb. 1,0 óra olvasás, okkeresés, gyors próbák, jelentés, kérdés; kb. 1,2 óra kód és kapuk.
- Kapuk a merge előtt: a lapgen-tesztsor (501 teszt, kb. 18 perc); a teljes push előtti kapu a VPS-en kb. 60 perc; CI kb. 4 perc; visszaesés-kapu (a régi kapuk egyike sem nőhet).
- Új mondat vagy átírt mondat: a szerkesztő ma döntötte el, hogy kód előtt mintaként jóváhagyásra megy (a 3. körben 2,3 órából a nagyobb rész egy utólag visszavont mondatra és kapura ment).
- Egyszerre legfeljebb két munkaszál; egy gépen egyszerre egy lapgen-futás (3–4 GB).

## A kérdés

1. Mi a három leghatékonyabb lépés, amellyel a hátralévő javítás (kb. 13 súlyos generátoros hely, majd a 62 fajtás / 24 gyökérokú enyhébb kör) munkaórában a legtöbbet rövidül? Mindegyikhez: becsült megtakarítás, ár, kockázat (különösen a visszaesés kockázata).
2. A mai menet mely lépései többletmunka, amely a visszaesés elleni védelem elvesztése nélkül elhagyható vagy összevonható (pl. a 60 perces teljes kapu, a 18 perces tesztsor, a hibafajtánkénti új kapu, a jelentés, a független ellenőr)?
3. Van-e a sablon-alapú szöveggenerálásnak bevett technikája, amely ezeket a hibaosztályokat (egyeztetés, névelő, szám–mondat összhang, belső kód kiszivárgása, rossz hivatkozott pontszám) egyszerre, szerkezetileg zárja ki, ahelyett hogy fajtánként javítanánk? Ha igen, mennyi lenne bevezetni egy kb. 300 sablonsoros rendszerbe?
