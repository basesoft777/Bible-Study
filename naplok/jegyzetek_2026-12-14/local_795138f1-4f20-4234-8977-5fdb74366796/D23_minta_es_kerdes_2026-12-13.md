# D23-kör — D7-minták és adatkérdések az integrátornak (generátor-gazda, 2026-12-13)

Ág: `claude/f241-d23-generator`. Kész (kód, mérve egy-egy lapon): SZAKASZLISTA-HIANY (ISTENTISZT 18 → 0), HELYSZAM (a) fej-esetszám (HAMART 296 → 290), K55 („A szótár a Gal 3:13-14 tartomány 14. versét nem idézi.”, HAMART 1060, 1085; TEREMT 670 várhatóan ugyanígy).

## A) D7-minták (új lapmondat; kód csak jóváhagyás után)

**M1 — HELYSZAM, hely és vers két alapja (HAMART 1371, 1887).** Ma a 4.6 „Az אֲדָמָה (adámá) a motívum 17 ószövetségi versében áll”, az Áttekintés-tábla „Helyek a motívumban: 15” (a 4:10-11 és a Sof 1:2-3 egy-egy hely, két vers). Javaslat: ha a helyek és a versek száma eltér, a 4.6 mondat mindkettőt mondja:
> Az אֲדָמָה (adámá) a motívum 15 helyén, 17 ószövetségi versében áll; …
(Ha egyezik, a mai mondat marad.) A számláló a K55 szerint helyet számol (a tartomány verse nem külön hely), így a 1371 ezzel lezárul.

**M2 — HELYSZAM, 48 vs. 49 (HAMART 2193).** Ma: „A motívum 48 igehelyén a Károli 22 különböző magyar szót használ”; a lap többi helyén 49 hely. A 48 azoknak a helyeknek a száma, ahol a motívum szavának van Károli-megfelelője. Javaslat (csak eltérésnél):
> A motívum 49 helye közül 48 helyen áll a motívum szavának Károli-megfelelője; ezeken a Károli 22 különböző magyar szót használ (szócsaládonként).

**M3 — LAPON-BELUL, „magyarul is követhetők” vs. „nem a magyar fordítás alapján kereshető” (HAMART 2193/2226, ISTENTISZT 1035/1050).** A 4.10 a motívum helyein mér, a 4.11 a teljes Károliban. Javaslat a 4.10 következtetés-tagmondatára:
> … ezért ezek a szavak a motívum helyein magyarul is követhetők; a teljes Károliban a magyar szóra keresés más helyeket is hoz (l. a rejtett és a hamis párhuzamot).

**M4 — LAPON-BELUL, „Hamis párhuzam nincs” + „a találat 63%-a nem a motívumhoz tartozik” (ISTENTISZT 1050).** Javaslat:
> **Hamis párhuzam** nincs: a kulcsszavak mögött az eredetiben mindenütt a motívum szava áll.
(és a következő mondat változatlan). Feltétel: a 63% idegen találatban a szó áll, csak nem a motívum értelmében — ezt kód előtt mérem; ha nem így van, a mondatot nem írom át, hanem jelzem.

**M5 — UNIVERZALIS, az Ókori fordítások bevezetője (HAMART 3018/3022/3024/3028/3030).** Ma: „A vizsgált versek az 1Móz 3–9 szakasz azon versei, amelyekben a kulcsszó a héber szövegben áll”, a lista viszont csak a motívum helyeit adja. Javaslat:
> A vizsgált versek a motívum helyei az 1Móz 3–9 szakaszban, amelyekben a kulcsszó a héber szövegben áll; a szó többi genezisi előfordulása (a kizárt helyek) nem szerepel.

## B) Adatkérdések (nem írom át válasz nélkül)

**K1 — FUNKCIO-BEZART-MELYSEG (TEREMT; `adat/elofordulasok.tsv` funkció).** Luk 8:31, Jel 9:11, 11:7, 17:8 címkéje „bezárt mélység”, a kivonat szerint nem bezárásról szól. Mire írjam át a címkét? Javaslat: „a mélység mint a gonosz erők lakóhelye” (a négy hely közös vonása); a Jel 9:1-2, 20:1, 20:3 marad „bezárt mélység”.

**K2 — UNIVERZALIS adat (HAMART 297; funkció 1Móz 3:14).** „minden későbbi tagja erre a szóra épül” → javaslat: „a lánc későbbi tagjainak egy része erre a szóra épül” (a lap hat hordozó szót nevez).

**K3 — KATEGORIA (HAMART 680, 692, 695, 806).** A kategóriacímke az `adat/elutasitasi_okok.tsv` mintáiból jön: a „^összesítő sor” fogó sor adja a „más szó áll a versben, nem a motívum lexémája” címkét, miközben a רַע, אָלָה, אָבַל a 4. szakasz szerint a motívum szava, a Mt 7:16-ban a szópár áll. Javaslat: új mintasor a meglévő címkével („a szó áll, de általános használatban, a lánc nélkül (összesítő sor)”), a `de a lánc egyik szava sem` és a `nem utal vissza a láncra` mintára. Új lapmondat nincs, csak a címke-hozzárendelés változik.

**K4 — HAMART 408 (`elofordulasok.tsv` kapcsolódás, 1Móz 6:17).** A szöveg „a megromlott föld elvesztését” mondja, a vers tárgya „minden test”. Javaslat: „a megromlott minden test (ember és állat) elpusztítását”. Ez adat, okhoz kötve (LAPON-BELUL kézi lista).

**K5 — VERSSZAM (HAMART 1441, BDB H0423 „24:11 +”, helyesen 24:41).** Technikai forrásjavítás; a BDB-forrásjavító táblán át viszem, okhoz kötve, hacsak nem mondod másképp.

Jelzés (nem az enyém): HAMART 486 (próza, a próza gazdájáé), TEREMT 896 (befagyasztott TEREMT-001, a szerkesztőé).

## Kiegészítés (09:30)

**M6 — UNIVERZALIS, 4.7 zárómondat (ISTENTISZT 898).** Ma: „A többi szónál a szótár nem ad ilyen kapcsolatot.” A generátor a motívum görög szavaihoz mér (ISTENTISZT: csak G1941); a שֵׁם szótári görög megfelelője, az ὄνομα nem motívumszó, a mondat mégis tagadja a kapcsolatot. Javaslat (`s4.p7.zaro.tobbi`):
> A többi szó szótári görög megfelelője nem tartozik a motívum újszövetségi szavai közé.
