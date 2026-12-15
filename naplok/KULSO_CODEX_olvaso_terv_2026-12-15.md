KÜLSŐ VÉLEMÉNY (Codex, csak olvasó) | modell=gpt-6.3-astra | effort=high | fajlok=naplok/OLVASO_KARCSU_AJANLAS_2026-12-07.md, naplok/F268_ALULROL_SZAMOLAS_2026-12-07.md, naplok/FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md, naplok/OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md, naplok/OLVASO_STATIKUS_GENERATOR_FELMERES_2_2026-11-30.md, naplok/OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md, naplok/OLVASO_LASSUSAG_MERES_2026-11-30.md, naplok/OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md | ts=2026-12-15T17:28:10+01:00

# Biblialex – az olvasó-szerver implementációs terve
**2026. december 15.**

## 1. Cél és hatókör

Az első kiadás célja egy magyar, telefonon is kényelmesen használható bibliaolvasó, amelyben a Károli-szöveg, az új bibliai navigáció, a Strong-párosítás, az alapszótár és az alapkeresés ingyenesen, internet nélkül is használható. Erre épül a versnézet és a kibontott rész, majd az előfizetéssel vagy külön megvásárolt modulokkal elérhető mélyebb tartalom. A meglévő lapgyár és adatbázisréteg megmarad. Az első kiadásból kimarad a saját alkalmazás, az angol olvasó, a párhuzamos fordításnézet, a nyelvtani szűrés, az olvasási terv és az eszközök közötti szinkron. A megvalósítás két önállóan lezárható szakaszban **94–126 session-óra**, ebből az ingyenes, offline használható olvasó **54–74 session-óra**. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:11–42,46–48,66` · `F268_ALULROL_SZAMOLAS_2026-12-07.md:44–54` · `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:37–45,108–120,132–134`

## 2. Fázisok

### A becslés alapja

Az alulról számolt becslést követem. A 66 szükséges kártyából 53 már megjelenik, 12 adatát még be kell kötni, egyhez új magyar kódkulcs szükséges. A meglévő kártyák áthelyezése és jogosultsági besorolása is munka. Az óraszámok már tartalmazzák az 1,7-es szorzót. `F268_ALULROL_SZAMOLAS_2026-12-07.md:3–12`

| Fázis | Session-óra | Forrás |
|---|---:|---|
| 0. Generátor lezárása | Nincs külön becslés | `OLVASO_KARCSU_AJANLAS_2026-12-07.md:7–11` |
| 1. Offline próba és ingyenes offline megvalósítás | 10–16 | `OLVASO_KARCSU_AJANLAS_2026-12-07.md:21` |
| 2. Olvasóterv és két mintanézet | 3–5 | `F268_ALULROL_SZAMOLAS_2026-12-07.md:44` |
| 3. Navigáció és fejezetnézet | 8–14 | `F268_ALULROL_SZAMOLAS_2026-12-07.md:44` |
| 4. Blokk-jegyzék sémája | 1,7–3,4 | `F268_ALULROL_SZAMOLAS_2026-12-07.md:45` |
| 4. Az első 26 kártya | 26,4 | `F268_ALULROL_SZAMOLAS_2026-12-07.md:46` |
| 5. Kiszolgálás és gyorsítótárazás | 5–9 | `F268_ALULROL_SZAMOLAS_2026-12-07.md:44` |
| **Ingyenes alapolvasó összesen** | **54–74** | `F268_ALULROL_SZAMOLAS_2026-12-07.md:47` |
| 6. Szakasznézet kerete | 4–8 | `F268_ALULROL_SZAMOLAS_2026-12-07.md:49` |
| 6–7. További 29 kártya | 22,1 | `F268_ALULROL_SZAMOLAS_2026-12-07.md:50` |
| 7. Fizetős réteg és offline jogosultság | 14–22 | `F268_ALULROL_SZAMOLAS_2026-12-07.md:48` |
| **Második szakasz összesen** | **40–52** | `F268_ALULROL_SZAMOLAS_2026-12-07.md:51` |
| **Teljes karcsú olvasó** | **94–126** | `F268_ALULROL_SZAMOLAS_2026-12-07.md:52` |

A fázisszámozás és az alábbi elfogadási próbák részletes megfogalmazása **feltevés**, az idézett felmérésekből összeállított végrehajtási javaslat. Az óraszámokat változtatás nélkül veszem át.

### 0. fázis – A generátor lezárása

**Cél.** Az olvasó ugyanabból a kiadott tartalomból dolgozzon, amelyből a kötet és később a szakasznézet készül. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:11,28,57`

**Tennivalók.**

- A generátor verssorrendes kimenetének biztosítása a szakasznézet számára. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:28`
- A generátor kiadásazonosítójának és a determinisztikus csomagépítésnek az előkészítése. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:138–141`
- Az olvasó újraépítésének indítása csak a generátor lezárása és a korábban előírt ANTROP-001 próbalap után. A mellékletek ezek teljesülését nem igazolják. `OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md:39` · `OLVASO_KARCSU_AJANLAS_2026-12-07.md:7`

**Függés:** az olvasófejlesztés előfeltétele.

**Becslés:** a generátor lezárására a megadott olvasóbecslés nem közöl óraszámot. `F268_ALULROL_SZAMOLAS_2026-12-07.md:40–52`

**Kész-kritérium – feltevés.** Egy mintafejezet verssorrendes kimenete rendelkezésre áll, azonos bemenetből ismételten azonos tartalomhash készül, és a kiadás egyértelműen azonosítható. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:140–141`

### 1. fázis – Az offline működés bizonyítása

**Cél.** A legnagyobb bizonytalanság eldöntése a jelentős fejlesztési ráfordítás előtt. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:52–58`

**Első lépés:** minimális service worker egy fejezettel és egy szókártyával, iOS főképernyős webalkalmazásban és Android Chrome-ban. Élő próba a hét napos tárolási szabályra. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:159–161`

**További tennivalók a próba sikere után.**

- Automatikusan megmarad a keret, a megnyitott szókártya, verspanel, cikk és a javaslat szerint az utolsó 50 fejezet. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:41–43`
- Választható letöltésként elkészül a teljes vagy könyvenkénti Károli 1908, a Strong-párosítás, az alapszótár, a szó- és Strong-keresőindex. Az adatként mért tömörített méret 6,32 MB. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:44,196`
- A meglévő lapgyárból blokkonkénti HTML-töredékek készülnek. A nagy verspaneltáblák egyelőre online maradnak. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:55–59`
- A csomagjegyzék kiadásazonosítót, sémaverziót és darabonkénti SHA-256 értéket kap. Frissítéskor csak a megváltozott darabok töltődnek le. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:138–141` · `OLVASO_KARCSU_AJANLAS_2026-12-07.md:83`

**Függés:** a próba az engedélyezett olvasómunka első lépése. A teljes csomag a 3–4. fázis eredményeire épül. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:18–21,58`

**Becslés:** 10–16 session-óra a teljes ingyenes offline munkára. Az első próba önálló óraszáma nincs megadva. A hét nap naptári átfutás. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:21` · `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:181`

**Kész-kritérium – feltevés.**

- A próba végén mindkét készüléken, hálózat nélkül megnyílik a mentett fejezet és szókártya.
- A teljes csomagból korábban meg nem nyitott fejezet is olvasható, a szó- és Strong-keresés működik.
- A törölt csomagot a kliens felismeri és újraletöltést ajánl.
- Egyetlen könyv javításakor a változatlan könyvek újraletöltése nulla.

`OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:39–45,140–141,160–161`

**Megállás:** sikertelen iOS-próba esetén a teljes offline fejlesztés folytatásáról a szerkesztő dönt. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:56`

### 2. fázis – Olvasói utak és két mintanézet

**Cél.** A saját adatok hasznossága alapján eldönteni, mit lát az olvasó, mielőtt elkészül az új felület. `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:15–24`

**Tennivalók.**

1. A hat út 47 olvasói kérdésének és 66 szükséges kártyájának áttekintése. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:64`
2. Kérdésenként rögzíteni a választ adó kártyát, a megnyitás mélységét, a magyar tartalom meglétét és a szükséges koppintások számát. Az indokolatlan elemek külön elhagyási listára kerülnek. `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:17–24`
3. Szerkesztői jóváhagyás után két mintanézet készül: telefonos fejezetnézet navigációval, valamint Jónás 1 egyetlen verssel és teljesen kibontott résszel. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:17` · `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:46–53`

**Függés:** a generátor mintakimenete és az olvasói utak jóváhagyása. `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:19–20,49`

**Becslés:** 3–5 session-óra. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:17`

**Kész-kritérium – feltevés.** Mindkét mintanézet jóváhagyott. Jónás 1 mindkét állapotáról rendelkezésre áll a közelítő jelentések aránya, a mobilos görgetési hossz és a letöltendő rész mérete. `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:53`

A teljes hatutas felület-újratervezés elmarad, a szavankénti versvizsgálat, a motívum és a keresés meglévő lapjai megmaradnak. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:38–40`

### 3. fázis – Új bibliai navigáció és fejezetnézet

**Cél.** Egyszerű, stabilan hivatkozható Károli-olvasó létrehozása, amely alkalmas gyorsítótárazásra és offline csomagolásra. `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:175–186`

| Modul | Tennivaló | Forrás |
|---|---|---|
| `oldalak.py` | A lapgyár megtartása, a navigáció és fejezetnézet újraírása, a BDB-számláló eltávolítása | `OLVASO_KARCSU_AJANLAS_2026-12-07.md:18,46–48` |
| `lekerdezesek.py` | A központosított, paraméterezett SQL-réteg megtartása | `OLVASO_KARCSU_AJANLAS_2026-12-07.md:46` |
| `alkalmazas.py` | A sütifüggő nyilvános lapok és a paraméteres lapváltozatok megszüntetése | `OLVASO_STATIKUS_GENERATOR_FELMERES_2_2026-11-30.md:12` |
| Fejezetsablon és kliensoldali felület | A szó- és verspanel kliensoldali megnyitása, a szócikk adatának külön töredékben tartása | `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:45–47,186` |
| `kereses.py` | A működő négyágú keresés megtartása | `OLVASO_KARCSU_AJANLAS_2026-12-07.md:40,46` |

**Függés:** jóváhagyott telefonos fejezetnézet. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:17–18`

**Becslés:** 8–14 session-óra. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:18`

**Kész-kritérium – feltevés.** A nyilvános lapok ellenőrzése során:

- azonos cím és kiadás mellett különböző sütikkel azonos HTML készül;
- nincs `Vary: Cookie` és `?szo=` alapú lapváltozat;
- a fejezetben nincs beágyazott szócikk vagy BDB-számláló;
- egy BDB-szócikk javítása nulla fejezetlap tartalmát változtatja meg.

`OLVASO_KARCSU_AJANLAS_2026-12-07.md:48` · `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:47,53,186`

### 4. fázis – Blokk-jegyzék és az ingyenes kártyák

**Cél.** A már elkészült adatblokkok felhasználása egységes jogosultsági és offline szabályokkal. `F268_ALULROL_SZAMOLAS_2026-12-07.md:9–12,44–47`

**Tennivalók.**

- A `blokkok.py`, a `hozzaferes.py` és a `konfig/hozzaferes.toml` bővítése. A működő mezők a `jog` és az `offline`, a későbbi bővítéshez a `melyseg` és a `nyelv` egyelőre egyetlen értékkel szerepel. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:19,46,83` · `F268_ALULROL_SZAMOLAS_2026-12-07.md:45`
- A csomaghoz tartozás és a blokk licence közötti megfelelés ellenőrzése. Az ismeretlen blokk továbbra is a legmagasabb hozzáférési szintre kerül. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:124–127` · `OLVASO_KARCSU_AJANLAS_2026-12-07.md:46`
- A 26 első szakaszbeli kártya feldolgozása, köztük a versre érvényes jelentés, kiejtés, rövid BDB/Thayer, görög alaktan, saját és külső kereszthivatkozások. `F268_ALULROL_SZAMOLAS_2026-12-07.md:18–26,73–91`

**Függés:** az olvasói döntések és az új fejezetnézet. `F268_ALULROL_SZAMOLAS_2026-12-07.md:9–12`

**Becslés:** a séma 1,7–3,4, a kártyamunka 26,4 session-óra. `F268_ALULROL_SZAMOLAS_2026-12-07.md:45–46`

**Kész-kritérium – feltevés.** Mind a 26 kártyának ellenőrzött helye, jogosultsága és offline besorolása van. A 19 meglévő, 6 bekötendő és 1 új kártya mindegyikének állapota igazolható. A tisztázatlan licencű KJV Strong-réteg nyilvánosan sehol sem jelenik meg. `F268_ALULROL_SZAMOLAS_2026-12-07.md:26,67–75`

### 5. fázis – Kiszolgálás, gyorsítótár és az ingyenes kiadás

**Cél.** A VPS-en mért teljesítmény alapján kiválasztani a legolcsóbb megfelelő kiszolgálást. `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:182–186`

**Tennivalók.**

- A meglévő gunicorn–nginx telepítés és lapgyorsítótár megtartása, a hideg olvasás mérése a tényleges VPS-en. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:20,46` · `OLVASO_LASSUSAG_MERES_2026-11-30.md:26–27`
- Az `export.py` felhasználásával 5000 lapos próbaépítés, az idő és a memóriaigény mérése. `OLVASO_STATIKUS_GENERATOR_FELMERES_2_2026-11-30.md:5–9` · `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:183,193`
- Kiadásazonosítós nginx-gyorsítótár, tömörítés, tartalomhash-es statikus erőforrások. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:20` · `OLVASO_LASSUSAG_MERES_2026-11-30.md:152–153`
- A teljes nyilvános címlista bejárása kiadás előtt. A lap, a válaszfejléc, a csomagjegyzék és a service worker tárneve ugyanazt az építéskulcsot használja. `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:178,186`

**A kiszolgálás döntési szabálya:**

| VPS-en mért hideg p95 | Követendő megoldás |
|---|---|
| 0,5 másodperc alatt | Első kérésre előállított lap, lemezes gyorsítótár |
| 0,5–2 másodperc | A gyakran olvasott lapok előregenerálása |
| 2 másodperc felett | Teljes statikus előgenerálás |

Forrás: `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:182`

**Függés:** a mérés már az első offline próba időszakában elindítható (**feltevés**). A végleges kiszolgálás a 3–4. fázisban elkészült lapokra épül. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:87–88` · `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:186`

**Becslés:** 5–9 session-óra, ezen belül a VPS-mérés 2–3 óra. Az újravizsgálat az 5000 lapos próbára külön 1 órát közöl. Ennek beépítése az 5–9 órás keretbe nincs egyértelműen dokumentálva, ezért nem számolom hozzá ismét. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:20` · `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:182–186`

**Kész-kritérium – feltevés.** Rendelkezésre áll a VPS-mérési eredmény és a próbaépítés jegyzőkönyve. A teljes címlista ellenőrzése nulla hiányzó lapot, nulla kevert kiadást és nulla nyilvánosan hozzáférhető fizetős blokkot talál. Az offline és online mintakártyák tartalma egyezik. `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:147–155,178,186`

**Első önálló megállási pont: 54–74 session-óra.** Ekkor az ingyenes, offline Károli-olvasó már használható. `F268_ALULROL_SZAMOLAS_2026-12-07.md:44–47`

### 6. fázis – Versnézet és kibontott rész

**Cél.** Megmutatni a Biblialex saját hozzáadott értékét közvetlenül az olvasott bibliai szövegben. `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:44–53`

**Tennivalók.**

- A kötet verssorrendes generátorának felhasználása.
- A versnézet és az egész rész kibontása ugyanazon megjelenítési réteg két állapotaként.
- Három kapcsoló a jelentésponthoz, a Károli-párhoz és az LXX-hez.
- A verscsempék, nyelvtani blokkok, LXX-kapcsolatok, szövegváltozatok és eltérő versszámozás bekötése.

`OLVASO_KARCSU_AJANLAS_2026-12-07.md:28,57` · `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:46–53` · `F268_ALULROL_SZAMOLAS_2026-12-07.md:27–30,92–108`

**Függés:** az ingyenes alapolvasó, a kötet generátora és a jóváhagyott Jónás 1 mintanézet. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:52–58`

**Becslés:** a keret 4–8 session-óra. A kapcsolódó versnézeti és előfizetői kártyák közös kerete 22,1 session-óra, amely a 6–7. fázis között oszlik meg. `F268_ALULROL_SZAMOLAS_2026-12-07.md:27–33,49–50`

**Kész-kritérium – feltevés.** Jónás 1 ingyenes mintarészén telefonon és asztali gépen is működik az egyverses és a kibontott nézet, mindhárom kapcsolóval. A pontos és közelítő jelentések megkülönböztethetők, az eltérő versszámozás csak tényleges eltérésnél látható. `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:46–53` · `F268_ALULROL_SZAMOLAS_2026-12-07.md:74,107`

### 7. fázis – Fizetős réteg és offline jogosultság

**Cél.** Előfizetés és külön megvett tartalom kezelése az ingyenes olvasó zavartalan működése mellett. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:5–7,102–104`

**Tennivalók.**

- Clerk-belépés és Stripe Checkout Managed Payments bekötése. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:29`
- A `hozzaferes.py` bővítése szerveroldali jogosultság-ellenőrzéssel. A fizetős blokk kizárólag az API-ból érkezik, a válasza `private, no-store`. `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:78,186`
- Aláírás-ellenőrzött fizetési események, egyedi eseményazonosító, kizárólag eseményből változó jogosultságtábla. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:144–156`
- Aláírt offline jogosultságjegy, 30 napos automatikusan megújuló előfizetés, hét nap türelmi idő. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:61–71`
- Legfeljebb három egyidejű offline fizetős eszköz, vízjelezett csomag, lejáratkor zárolás, további 30 nap után törlés. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:83–86,92–94,100–104`
- A külön megvásárolt BDB, Thayer és motívumcikkek önálló jogának kezelése. A kutatói apparátus előfizetéses marad. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:108–122`

**Függés:** működő versnézet, ellenőrzött blokk-jegyzék és offline csomagkezelés. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:11,24–30`

**Becslés:** 14–22 session-óra, továbbá a 6. fázissal közös 22,1 órás kártyamunka ide tartozó része. A külön modulértékesítés önálló implementációs óraszáma nincs elkülönítve. `F268_ALULROL_SZAMOLAS_2026-12-07.md:31–33,48–51`

**Kész-kritérium – feltevés.**

| Próba | Elvárt eredmény |
|---|---|
| Ugyanaz a fizetési esemény kétszer érkezik | Egyetlen jogosultságváltozás |
| Előfizetés megújul | Az első online induláskor frissített jegy |
| Lejár a türelmi idő | Az előfizetéses tartalom zárolódik |
| A zárolástól 30 nap eltelik | A lejárt előfizetői csomag törlődik |
| Az olvasó korábban külön megvett egy modult | A modul az előfizetés lejárása után is megnyílik |
| Negyedik offline eszköz jelentkezik | Egy korábbi eszköz leválasztása szükséges |
| Jogosulatlan olvasó kér fizetős blokkot | Nulla fizetős tartalom a válaszban és a nyilvános gyorsítótárban |

Forrás: `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:67–71,84–86,94,104,156` · `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:151,186`

## 3. Kockázatok és nyitott kérdések

| Kockázat | Mi ismert? | Eldöntő lépés |
|---|---|---|
| **iOS offline törlés** | A hét napos szabály mai érvényessége bizonytalan. A főképernyős webalkalmazás saját napszámlálót kap, a tartós tárhely sem garantált. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:160–161,222–228` | Egy fejezet és egy kártya élő próbája hét napnyi Safari-használat után, közben az olvasó megnyitása nélkül, végül hálózat nélkül. |
| **KJV Strong-réteg licence** | A folyó KJV-szöveg és a Strong-réteg jogállása eltér. A Strong-réteg nyilvános megjelenése jelenleg tiltott. `F268_ALULROL_SZAMOLAS_2026-12-07.md:67–70` | **Feltevés:** dokumentált licencellenőrzés a pontosan felhasznált adatforrásra. Tisztázásig kizárás a webes és offline kiadásból. |
| **Hideg VPS-olvasás** | WSL-ben a hideg első kérés 0,7–14 s, futó folyamatban új fejezet 1,2–2,8 s, új szólap 9–10 s. A tényleges VPS-en nincs mérés. `OLVASO_LASSUSAG_MERES_2026-11-30.md:15–18,26–28` · `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:75` | A tényleges VPS-en végzett 2–3 órás mérés, majd az 5. fázis p95-küszöbeinek alkalmazása. `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:182` |
| **A lapgyár átalakíthatósága** | Ha a mai lapgyár nem felel meg az új laptervnek, a navigáció további 10–15 órát igényelhet. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:87` | A navigáció első napján egy sütifüggetlen, számlálómentes fejezet elkészítése és ellenőrzése. |
| **Offline csomagméret** | A teljes tartalom adatként kb. 25 MB, előrenderelt kártyákkal és fejezetekkel kb. 95 MB. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:196,202–209` | Valós telefonos letöltési és frissítési próba. Ha túl nagy, a kliensoldali szókártya-megjelenítő külön becslése 8–14 óra. `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:180` |
| **Görög magyar tartalom hiánya** | A görög magyar glossza lefedettsége a későbbi leltár szerint 4,9%. A teljes görög alaktani magyar kódkulcs hiányzik. `F268_ALULROL_SZAMOLAS_2026-12-07.md:11,75,81` | A szerkesztő jóváhagyja a hiányjelölést és az első kiadásban elfogadható görög kártyát. |
| **Licenckeveredés** | Az offline terv a BY-SA blokkokhoz külön, nyílt kezelést ír elő, jogi megerősítést is jelez. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:87,120–127` | A teljes blokk-jegyzék licenc- és csomagellenőrzése a fizetős kiadás előtt. |

A hideg olvasás kérdését az SQL-indexek önmagukban nem döntik el. A felmérés szerint az indexek a meleg lapelőállítást javítanák, a hideg lemezolvasást nem szüntetnék meg. `OLVASO_LASSUSAG_MERES_2026-11-30.md:18`

## 4. Megállási pontok

Az alábbi kérdések a szerkesztő számára megfogalmazott döntési javaslatok. A kérdések szövege **feltevés**, a döntések tárgya a hivatkozott felmérésekből származik.

| Mikor állunk meg? | Mit kell eldönteni? |
|---|---|
| **Az olvasómunka megkezdése előtt** | „Elkészült már az a kiadvány és próbalap, amely után érdemes az olvasóra időt fordítanunk?” `OLVASO_KARCSU_AJANLAS_2026-12-07.md:7,52–55` |
| **Az első iOS-próba után** | „Ha egy hétig nem nyitom meg az olvasót, utána a vonaton internet nélkül is megmarad a letöltött Bibliám?” Sikertelenség esetén új hatóköri döntés szükséges. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:160–161` |
| **A mintanézetek elkészítése előtt** | „Amikor megnyitom a Bibliát, mely kérdéseimre kapjak választ egy-két koppintással, és mi maradhat ki?” `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:17–24` |
| **A telefonos mintanézetnél** | „Csak a Károli-szöveget szeretném látni, vagy legyen a fejezet elején rövid eligazítás is?” A fejezetkalauz többlete 3,4–5,1 óra. `F268_ALULROL_SZAMOLAS_2026-12-07.md:59` |
| **A szókártyák véglegesítésekor** | „Ha egy görög szóhoz még nincs magyar magyarázat, lássam az angol eredetit megjelölve, vagy csak a hiány jelzését?” `OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md:34–35` · `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:25–27` |
| **Az ingyenes olvasó elkészültekor** | „Ha már ingyen, internet nélkül olvashatom a Károlit és megnyithatom a szókártyákat, most érdemes továbbépíteni a fizetős olvasót, vagy inkább további köteteket adjunk ki?” `OLVASO_KARCSU_AJANLAS_2026-12-07.md:52–57` · `F268_ALULROL_SZAMOLAS_2026-12-07.md:47–51` |
| **Jónás 1 bemutatásakor** | „Egyetlen vers kibontásakor vagy az egész rész áttekintésekor látom jobban, mit ad a Biblialex egy ingyenes szótárhoz képest?” `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:44–53` |
| **A fizetés bekötése előtt** | „Pontosan mit kapok ingyen, miért érdemes előfizetnem, és mennyiért vehetem meg külön azt, amit tartósan szeretnék megtartani?” `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:110–122` |

**Általános költségkorlát:** ha egy fejlesztési tétel eléri a saját becslésének másfélszeresét, megállás és újraértékelés következik. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:87`

A 30 napos előfizetést, a hét nap türelmi időt, a három offline eszközt és a külön megvett tartalom tartós jogosultságát már meghozott döntésként kezelem. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:7,63,71,92–104`

## 5. Ellentmondások a felmérések között

### 5.1. A teljes fejlesztés 47–79 vagy 94–126 óra?

- A karcsú ajánlás első összesítése 47–79 órát mond. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:3,15–32`
- Az alulról számolt felmérés 94–126 órát állapít meg, amelyet a karcsú ajánlás későbbi kiegészítése is átvesz. `F268_ALULROL_SZAMOLAS_2026-12-07.md:44–54` · `OLVASO_KARCSU_AJANLAS_2026-12-07.md:64–66`

**A 94–126 órát követem.** A korábbi becslésből kimaradt a 48,5 órás kártyamunka. A 87–119 órás kedvezőbb változat csak akkor indokolt, ha az általános panelmegjelenítő valóban kiváltja az egyedi kártyamunka egy részét. `F268_ALULROL_SZAMOLAS_2026-12-07.md:54–58`

A 74–132 órás végállapot-becslést és a hozzá tartozó 2–3 órás többletet sem tekintem érvényes alulról számolt végösszegnek, mert a dokumentum szerint ez a táblázat még nem tartalmazza a kártyamunkát. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:66,70–81`

### 5.2. Teljes olvasóterv vagy két mintanézet?

- A Fable-válasz az utak, a kínálat és a forma összerendelését, majd teljes útpróbát és jegyzéket javasol. `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:15–24`
- A karcsú ajánlás a két új nézetre szűkíti a tervezést, a többi működő lapot megtartja. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:17,38–40`

**A Fable döntési sorrendjét és a karcsú ajánlás hatókörét követem.** Előbb az olvasói kérdéseket kell jóváhagyni, utána a két mintanézetet elkészíteni. A működő lapok teljes áttervezését elhalasztom. `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:64–69` · `F268_ALULROL_SZAMOLAS_2026-12-07.md:34–36,54`

### 5.3. Statikus vagy szerveroldali kiszolgálás?

- Az architektúra-vélemény statikus magot és vékony API-t ajánl. `OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md:9–17`
- A statikus generátor felmérése saját exportálót javasol 2,5–4 órás munkával. `OLVASO_STATIKUS_GENERATOR_FELMERES_2_2026-11-30.md:49–50`
- Az újravizsgálat első álláspontja élő webet és igény szerinti gyorsítótárat ajánl, végleges álláspontja viszont méréshez köti az előállítás módját. `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:159–167,175–186`

**Az újravizsgálat végleges ajánlását követem.** Egyetlen lapgyár, közös építéskulcs, kiadás előtti teljes bejárás és a VPS-mérés alapján kiválasztott előállítási mód. A korábbi 2,5–4 óra az exportáló szűkebb munkájára vonatkozik. `OLVASO_STATIKUS_GENERATOR_FELMERES_2_2026-11-30.md:20` · `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:175–186`

### 5.4. Szűk offline működés vagy teljes ingyenes Károli?

- Az architektúra-vélemény a keretet és az utoljára olvasott fejezeteket tartalmazó szűk offline változatot javasolja. `OLVASO_ARCHITEKTURA_VELEMENY_2026-11-30.md:15,43–47`
- Az offline terv már elfogadott döntésként tartalmazza a teljes ingyenes Károli letöltését. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:35–49`
- A karcsú ajánlás ezt az első szakaszba helyezi. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:21,52–56`

**A teljes ingyenes letöltést követem**, az iOS-próba sikerétől függően. Ez felel meg a dokumentált szerkesztői elsőbbségnek. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:3,37–44`

### 5.5. A teljes offline csomag 25 vagy 95 MB?

- A karcsú ajánlás az előfizetői csomagnál körülbelül 25 MB-ot említ, és előrenderelt töredékeket javasol. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:29,41`
- Az offline terv szerint a 25 MB az adatként átadott teljes tartalomra vonatkozik. Az előrenderelt változat becsült mérete 95 MB. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:45,55–59,196`

**Elsőként az egyetlen renderelőt használó megoldást követem**, de a 25 MB-ot nem vállalom letöltési méretként. A tényleges töredékcsomag méretét és letöltési idejét meg kell mérni. `OLVASO_STATIKUS_UJRAVIZSGALAT_2026-12-01.md:180`

### 5.6. Mely blokkok kerülhetnek fizetőfal mögé?

- Az alulról számolt kártyalista többek között az LSJ, SDBH, SDGNT és UBS blokkokat is az előfizetői kapu mögé sorolja. `F268_ALULROL_SZAMOLAS_2026-12-07.md:109–118`
- Az offline terv ezeket BY-SA licencű nyílt kiegészítőként kezeli, és tiltja a zárt modulcsomagba sorolásukat. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:87,120–127`

**A licencre vonatkozó korlátozást követem.** A jogi tisztázásig ezek nyílt kiegészítőként vagy kihagyva szerepeljenek. A kártyaleltár jogosultsági besorolását ennek megfelelően felül kell vizsgálni. `OLVASO_OFFLINE_JOGOSULTSAG_TERV_2026-11-30.md:87,127`

### 5.7. Előbb szakasznézet vagy offline olvasó?

- A szakasznézet a saját hozzáadott érték bemutatásának kiemelt eszköze. `FABLE_VALASZ_OLVASOTERV_SORREND_2026-12-06.md:46–53`
- A karcsú ajánlás az ingyenes offline alapolvasót helyezi előre, a szakasznézetet a következő szakaszba. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:50–58`

**Az offline alapolvasó készül el előbb.** A szakasznézet mintája már a tervezéskor elkészülhet, a teljes megvalósítása azonban csak az alapolvasó lezárása után következik. A kötet generátorának használatával a keret becslése 8–15 óráról 4–8 órára csökken. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:11,17,57`

---

**Összegző ajánlás:** elsőként az iOS-próbát és a VPS-mérést érdemes engedélyezni, a generátorra vonatkozó előfeltételek teljesülése után. Az első fejlesztési cél az **54–74 session-órás, önállóan használható ingyenes offline olvasó**. A további **40–52 session-óráról** a működő alapolvasó és a valós adatokkal bemutatott Jónás 1 alapján érdemes dönteni. A kétlépcsős megvalósítás legfontosabb gazdasági előnye a megszakíthatóság. `OLVASO_KARCSU_AJANLAS_2026-12-07.md:7,52–58,88` · `F268_ALULROL_SZAMOLAS_2026-12-07.md:47–54`