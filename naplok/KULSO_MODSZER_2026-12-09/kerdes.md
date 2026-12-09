Te egy tapasztalt szoftverprojekt-vezető és folyamattervező vagy, aki AI-kódoló ügynökökkel dolgozó csapatokat vezetett. Független, őszinte szakvéleményt kérünk, magyarul, legfeljebb kb. 1 500 szóban. A mellékletekre hivatkozz (fájl és szakasz), és jelöld, mi tény a mellékletből ([T]) és mi a következtetésed ([K]). Ne udvariaskodj.

## A helyzet

- Magyar nyelvű bibliai motívumlexikon. Egy emberi szerkesztő dönt, minden munkát AI-kódoló sessionök végeznek: az integrátor koordinál és a szerkesztő felhatalmazásával dönt; a generátor „gazdája” (egy session-vonal, kb. 300 ezer tokennél átadóval cserél) javítja a lapgenerátort egy VPS-en.
- A lapgenerátor adatból és kézi prózából állít elő lexikonlapokat. Három próbalap (TEREMT-001, HAMART-001, ISTENTISZT-001) a mérce. A generátor 2026-11-23 óta átállás alatt van; a lapok még nem kiadhatók.
- A javítás módszere (2026-12-05 óta, a szerkesztő döntése, három külső modell véleménye után): forrásnyom minden kiírt mondathoz → mondatfajta-leltár → egy friss olvasó egyszer végigolvassa a három lapot és súlyosság szerint sorolja a hibákat (ez az alapmérés: egy olvasói helylista) → javítás hibafajtánként, drága modell tervez és ellenőriz, olcsó modell ír kódot → záró lapolvasás és mérés.
- Most az „enyhe kör” fut (F280): a mintaív 38 tétele (61 sablonsor), a szerkesztő 2026-12-08-án egyben jóváhagyta a mondatokat. A javítási sorrend 8 lépés (0–7) + adatlépések; minden lépés külön ág és PR, a saját gépi kapujával; PR-onként egyszer a teljes kapu (VPS, kb. 50 perc), független ellenőr (friss kontextusú modell) a diffen, utána merge. A becslés az egész enyhe körre 6–8 munkaóra volt.
- Nincs benne az enyhe körben: a próza 122 enyhe helye, a számokat felmondó mondatok táblára cserélése, a zajos kapuk szűkítése.

## Mért tények

- Az enyhe kör 2026-12-08 10:11-kor indult. Kész: a 0. lépés (main CI zöldítése) és az 1. lépés (G1+G9, 11 tétel, PR #1123, 2026-12-09 07:44); a jelentés szerint eddig kb. 4,2 munkaóra. A 2. lépés (G2, 7 tétel) most fut a teljes kapun; a független ellenőr 5 eltérést talált, egy javítókör kellett.
- A gyors próba (egy gépi hibafajta-detektor 31 fajtával a három lapon, minden találat egy előfordulás) a G1+G9 után: TEREMT 31 → 28, HAMART 103 → 102, ISTENTISZT 40 → 33. Ezt mérceként jelentették a szerkesztőnek. Utólagos bontás szerint ez csak őrnek készült: a 174 találatból kb. 59 egy prózahiba-fajta (HAMART, Strong-szám a prózában), kb. 90 két zajos detektor (ismétlés, számállítás; a friss olvasó szerint szinte mind hamis riasztás), kb. 22 a kör célja (számegyeztetés, névelő). Az enyhe kör végén ez a szám a terv szerint kb. 25 / 98 / 29 lenne.
- A kör valódi mércéje (a brief szerint): a felmérés 62 nem prózai hibafajtájából a javított okcsoportok fajtái nem állnak a lapon (az olvasói helylistán mérve), és a sablon-osztálykapu ismert-listája csak fogy. Ezt számmal senki nem jelentette lépésenként. Az ismert-lista a G1+G9 után nettó 146 → 146 (15 elavult sor ki, 15 új jóváhagyott be), a G2 után 141.
- Lépésenként a körítés: ág, mintamondat-jóváhagyás, kód, célzott tesztek, gyors próba (kb. 12 perc), teljes kapu (kb. 50 perc), független ellenőr, javítókör, PR, CI, merge (alügynökön).
- Közben a gazda az ANTROP-001 próbalap bemenetét is javította (egy névtábla-hiány nyolc egymás utáni futásban jött elő, mert a generátor az első hiányzó sornál megáll).

## A szerkesztő mondata (2026-12-09)

„túl keveset javult”; „tarthatatlan hogy órákig tartó folyamatok során csak néhány hiba tűnik el, valahol rossz a módszer”.

## Az integrátor javaslata (bírálatra)

1. Új mérce: minden PR első sora a lapon látható hibahelyek számát adja, amely eltűnt (az olvasói helylistából), lapra bontva; a gyors próba csak őr marad.
2. A két zajos detektor szűkítése, hogy az őr száma valódi hibát jelentsen (kb. 1 session-óra, becslés).
3. A hátralévő 3–7. lépés egy körben: egy ág, okcsoportonként egy commit, a végén egyszer teljes kapu és egyszer független ellenőr (öt helyett).
4. A próza 122 helye és a HAMART prózahibái külön kérdés, utána.

## Kérdések

1. Hol rossz a módszer? Rangsorold az okokat a tények alapján: mérce, lépésméret és körítés, a javítás tárgya (sablon vs. próza vs. adat), szerepek és átadások, vagy más.
2. A négy javaslat: mindegyikre igen / nem / módosítva, egy-két mondat indokkal.
3. Mit tennél másként, hogy a szerkesztő óránként sok, a lapon látható hiba eltűnését lássa? Csak olyan mechanizmust javasolj, amely nem egy session jóindulatán múlik (gépi kapu, egyetlen kanonikus szám), és mondd meg, mit hagynál el a mostani rendből.
4. Legfeljebb 5 lépés, sorrendben, mindegyik ára session-órában, és a várható eredmény számmal (hány látható hibahely tűnik el a három lapon).

Az első sor egy mondatos ajánlás.
