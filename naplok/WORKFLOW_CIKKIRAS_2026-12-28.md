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
| 13 | Ellenőrzés a próza után és a lektor: hét lépés, kibontva az 1/a. pontban | gép és friss kontextusú ellenőrök | leletlista a végső nézéshez; a hamis állítás javítva |
| 14 | **3. ülés: végső nézés** | **te** | jóváhagyás, egy javítókör, a kiadás szava |
| 15 | Kiadás | végrehajtó | a kiadás sora, a lap újragenerálva |

## 1/a. A 13. sor kibontva: a próza utáni ellenőrzés és a lektor
A sorrend a mai menet szerint áll (`MUNKAMENET.md` C), „A cikkírás menete” és „A lezárás menete motívumonként”; `.claude/commands/kiadas.md`). A lektor a `/kiadas` parancsban él, de a cikk útjának része: az 1. kiadás előtt fut, és csak listát ad.

| # | Lépés | Ki végzi | Mi jön ki belőle |
|---|---|---|---|
| 13.1 | A próza versre hivatkozó állításainak gépi összevetése a vers szövegével és az adattal | gép; az eltérést az író javítja a forrásban | eltérés 0 |
| 13.2 | Állítás-ellenőr: a próza kézi listájának minden tétele, állításonként | állítás-ellenőr (Opus), friss kontextusban | ítélet: igazolt, hamis, vitatott, nem eldönthető; a hamis az íróhoz megy |
| 13.3 | A lap újragenerálása, gépi kapuk és olvasói kapu | gép | 0 bukás; bukásnál vissza az íróhoz |
| 13.4 | Próza-lefedettség és egyenetlenség (`/kiadas` 1–2. lépés): mit nem nevez meg a próza az adatból, és melyik blokk túl rövid vagy kilóg | gép | a lektor jelölt helyei |
| 13.5 | Lektor a jelölt helyeken (`/kiadas` 3. lépés) | lektor (Opus), friss kontextusban | kérdéslista; nem javít, nem ír át |
| 13.6 | Olvasói átolvasás a kész lapon, a generált blokkokkal együtt (`/kiadas` 3/b. lépés); 1. kiadásnál a teljes lap, később a változott blokkok | minta-kapu és friss kontextusú olvasó | leletlista; hozzád csak a tartalmi döntést kérő tétel megy |
| 13.7 | A kérdések a Kiadó felületére kerülnek | gép | motívumonként egy tábla (`naplok/LEKTOR_<ID>.tsv`); ezt látod a végső nézésen |

- **A lektor bemenete** (a 11-15-i menet, F224 szerint): a jelölt helyek; az állítás-ellenőr „vitatott” és „nem eldönthető” tételei; a bíráló elutasított tételei; vak minta az állítás-ellenőr igazolt tételeiből (10%, legalább 5 tétel). A lektor nem tudja, melyik tétel melyik halmazból jön.
- **A lektor kérdései:** ellentmond-e a mondat az adatnak; érthető-e; áll-e benne belső szakszó; van-e alátámasztatlan állítás; az érvnapló szerint íródott-e a próza. A szabályhely a szerepfájl (`.claude/agents/lektor.md`).
- **Ha a vak mintában hiba van,** a lektor azon a lapon az állítás-ellenőr teljes igazolt halmazát megkapja.
- **A végső nézés után** (14. sor): egy közös javítókör a prózát író sessionben, ugyanazzal a kézzel (`/kiadas` 4. lépés); a gépi kapuk újra zöldek; a változáslistát nézed, nem az egész lapot újra; a kiadás sora a te szavadra készül (`/kiadas` 5. lépés). Ami a javítókörben nem oldódik meg, a következő kiadás bemenete.
- **Amit a terv ezen változtat:** a lektort nem neked kell külön indítanod, a menet része; a listája a harmadik ülésen jön eléd. A lépések, a bemenet és a kérdések nem változnak.
- **Angolul** ugyanez a rend áll az E5 lépésben, a KJV szövegével és angol lektorral.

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
első éles használat: az ANTROP-001, magyarul és angolul (DT-F241cif); utána a TEREMT-001
                később a többi cikk is kap angol változatot
angol:          felmérés → alaptáblák és kapuk → a generátor nyelvi kapcsolója → az első angol cikk (ANTROP-001)
```
A lépések, a függések és a becslések: a terv 5. pontja és a `naplok/TERV_CIKKIRAS_EGYSEGES_taskok.tsv`.
