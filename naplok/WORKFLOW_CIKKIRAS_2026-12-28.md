# Egy cikk útja magyarul és angolul: workflow-jegyzet (2026-12-28)

*Állapot: a jóváhagyott terv (`naplok/TERV_CIKKIRAS_EGYSEGES_2026-12-28.md`) egyoldalas kivonata. Nem szabályhely: a szabály a `MUNKAMENET.md` C) szakaszában áll, és csak a terv lépései (V1, V2, M1) után változik. Addig a mai menet érvényes.*

*Tervező: claude-fable-5-2. Így értettem a mondatodat („Kell egy workflow jegyzet”): egy oldal arról, milyen sorrendben megy végig egy cikk, ki dolgozik rajta, és hol ülsz le te.*

## 1. A cikk útja magyarul
| # | Lépés | Ki végzi | Mi jön ki belőle |
|---|---|---|---|
| 1 | Tanulmány, a motívum felismerése | kutató | kulcsszavak, jelöltek |
| 2 | **1. ülés: határ** | **te**, a kutató javaslatával | új azonosító vagy új előfordulás; a jelöltek minősítése |
| 3 | A gyűjtés lezárása: teljes keresés, fordítás-háló (Károli; új cikknél a KJV is), közös besoroló | gép, végrehajtó | minden találat elszámolva |
| 4 | Igeszakasz-blokkok, bizonyítéklap | író, gép | támasz az érveléshez, ítélet nélkül |
| 5 | Érvnapló | író (Opus) | a vitás pontok és a döntéseik egy helyen |
| 6 | Bírálat | bíráló (Sonnet), friss kontextusban | leletek súly szerint |
| 7 | Szűk lista, csak új cikknél | gép, majd az állítás-ellenőr | ítélet a lapra kerülő, géppel nem mért adatmondatokra |
| 8 | Vitalap | író, integrátor | minden leletre írói szándék; a sorok sávja: gép, integrátor vagy te |
| 9 | Határ-ellenőr | Sonnet, friss kontextusban | kérdések a motívum határáról |
| 10 | **2. ülés: döntési lap a próza előtt** | **te** | válasz a rád tartozó sorokra; a többi lelet összesítve |
| 11 | A hatástörténet adata | modell és egy másik kéz | ellenőrzött sorok a próza elé |
| 12 | Próza | író (Opus), egy kézből, egy menetben | a cikk kézi szövege |
| 13 | Ellenőrzés a próza után: gépi rész, állítás-ellenőr, lektor, olvasói átolvasás, gépi kapuk a lapon | gép és friss kontextusú ellenőrök | leletlista, a hamis állítás javítva |
| 14 | **3. ülés: végső nézés** | **te** | jóváhagyás, egy javítókör, a kiadás szava |
| 15 | Kiadás | végrehajtó | a kiadás sora, a lap újragenerálva |

## 2. Ugyanaz a cikk angolul
A magyar javítókör után indul, amikor a magyar szöveg már nem változik. A határ, az adat és az érvelés döntései közösek; újra nem nyílnak.

| # | Lépés | Ki végzi | Mi jön ki belőle |
|---|---|---|---|
| E1 | A cikk KJV-rétege: a láncversek KJV-szava, KJV-háló, besorolás | gép, író | a fordítás megfelelői és a kizárt helyek angolul; az új jelölt a határ-ülésre megy |
| E2 | Döntésváz | gép, integrátor | a cikk kötelező döntései nyelvfüggetlen listán |
| E3 | Angol adatmezők | angol író | oldaltáblák a sor kulcsával; a magyar táblák nem változnak |
| E4 | Angol próza | angol író (Opus), egy kézből, az adatból és a vázból | a cikk angol szövege; idézet csak a KJV szó szerinti szövege |
| E5 | Ellenőrzés: gépi rész, állítás-ellenőr a KJV szövegével, vázegyezés, angol lektor | gép és friss kontextusú ellenőrök | hamis állítás 0, vázellentmondás 0 |
| E6 | Angol lap, friss olvasó a kész lapon | generátor, olvasó | kapuzöld angol lap; a magyar lap bájtra változatlan |
| E7 | **A te ülésed** | **te** | a csak angolul álló állítások magyar kivonattal, egy mintaoldal; a közzététel szava |

## 3. Mit látsz a három ülésen
- **Határ:** a motívum azonosítója, a negatív kritérium, a jelöltek. Ez ma is így van.
- **Döntési lap:** a határ kérdései, a vitalap rád tartozó sorai (a cikk iránya egy vitás pontban; az író és a vitató feloldatlan vitája), a hiányzó bemenetek kivételei és a költséget kérő lépések. Soronként olvasói mondat és ajánlás; válaszolhatsz egyben is. A többi leletet összesítve látod.
- **Végső nézés:** a próza, a nyitva maradt döntések, és a kiadás szava. Egy átnézés, egy javítókör.

## 4. Ami nem változik
- A hat küszöbös cikk a megkezdett útján megy tovább (D72); a régi kutatói döntések és a határ nem nyílnak újra (D73).
- A vitató szerepei maradnak: bíráló, állítás-ellenőr, határ-ellenőr, lektor. Új vitató nem készül.
- A prózát egy kéz írja, nyelvenként; a lapot a generátor adja, kézzel nem szerkeszthető.

## 5. Mikor lép életbe
```
kiadás előtt:   csak a tervdokumentum
kiadás után:    a vitalap a három kiegészítéssel → szűk lista → a három ülés a szabályhelyen
első éles használat: az ANTROP-001 és a TEREMT-001 döntési lapja
angol:          felmérés → alaptáblák és kapuk → a generátor nyelvi kapcsolója → az angol próbacikk
```
A lépések, a függések és a becslések: a terv 5. pontja és a `naplok/TERV_CIKKIRAS_EGYSEGES_taskok.tsv`.
