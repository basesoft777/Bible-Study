# K54 — két számláló javítása és újramérése, 2026-12-18

> **A gazda megjegyzése a bevitelkor (2026-12-19).** Ebből a munkából csak a héber rész került a repóba: `eszkozok/bdb_rovidites.py`, `eszkozok/hibaok_szamlalo.py` és `eszkozok/teszt_heber_sorrend_lefedes.py`, bájtra a lent közölt hash-ekkel. A Károli-rész (`folt_szamlalo.py`, `teszt_folt_szamlalo.py`) kimaradt: a #1280 `tovalto_par`-ja lefedi, és a mai táblán a többlete 0. Az itt közölt mérések a régi, 2ce83781 állapotú táblán készültek. A bevitt kód újramérése: `naplok/K54_meres/HEBER-SORREND-MAGYAR-ATRENDEZ__2026-12-19.tsv` és `naplok/F241_K54_szamlalojavitas_jelentes.md`. A hivatkozott `_sorok` TSV a repón kívül van (`D:\Claude\kulso_mentes_2026-12-19\naplok_koztes\`).

Főmenetek: gpt-6.1-sol, forrásuk a szülő explicit model=gpt-6.1-sol spawnparamétere és a folytatási feladatok. Vak második vélemény: gpt-5.6-luna, a root `spawn_agent(task_name="blind_counter_fixes", model="gpt-5.6-luna", fork_turns="none")` hívása; a Károli-ötös után külön, ítélet nélküli héber-ötös folytatás. Astra nem szerepelt. A korábbi mérési fájlok és összesítő változatlan referencia; ez új mérés.

| Ok | Találat előtte→utána | n; VALÓDI/ÁLPOZITÍV/NE | Pontosság | k; MEGTALÁLT/ÁLNEGATÍV | Teljesség |
|---|---|---|---|---|---|
| HEBER-SORREND-MAGYAR-ATRENDEZ | 49→8 | 8; 6/0/2 | 1.00 (6/6) | 6; 6/0 | 1.00 |
| KAROLI-SZOTARI-ALAK | 18→133 | 20; 20/0/0 | 1.00 | 24; 24/0 | 1.00 |

A héber teljes nyolcas populációt mértem: a két NE a pontossági nevezőbe nem számít. n=8 és k=6 kis minta, a 0.80-as küszöb nem alkalmazható; az 1.00 nem általános pontossági vagy teljességi garancia. A Károli 20-as véletlen pontossági mintájára és a 24 név szerint ismert, ma élő helyére a küszöb alkalmazható és teljesül; ez nem a teljes korpusz összes hibájának feltárása. A három korábban javított Károli-hely NEM IGAZOLT.

## Változás és bizonyíték

A héber számláló a rövid javítópárt csak akkor tekinti már lefedettnek, ha minden konkrét bemeneti előfordulását hosszabb, ténylegesen alkalmazott pár fedte le. A közös `_sorrend_csere` opcionális helyi nyoma az eredeti és a végső kimeneti tartományt rögzíti. A teljes héber tokeneket egyedileg követjük, a célban a rövid pár által előírt sorrendjüknek összefüggően teljesülnie kell. Másutt álló célalak, puszta szóhalmaz vagy átfedéssel kihagyott pár nem elég. A zárójel, geres és U+05C4/U+05C5 kritikai pont annotációként kezelhető; a nyelvtani pontozás megmarad. Ismételt, kétértelmű tokennél nincs felmentés.

A régi 49 jelöltből 41, tényleges hosszabb pár által már rendezett sor kiesett. Új jelölt nincs; a 15 szándékos beágyazott változatlan. H5769/14 lánchibája és a négy C1-es jelölt megmaradt. A megjelenítő kimenetét nem javítottuk: a HEAD-ből AST-vel betöltött régi csere és az új függvény 8090 teljes Strong-HU-szövegen bájtra azonos; 16876 nyom input- és végsőkimeneti tartománya külön ellenőrzött.

A Károli számláló a teljes szótárialak-tábla eredeti alakjain a vétek/vétk-, titok/titk-, barom/barm- családok teljes névszói toldaléksorát is ellenőrzi, lexikonban attesztált lemmával. A képzett alakok, a titkon határozószó, a helyes lemmák és a védett k_tabla/nev/kivetel módszerek kizártak. A régi 18 találat megmaradt; a hat korábban ismert álnegatív ma megtalált. Nem módosult a hibrid tövező vagy a szótárialak-tábla: a javítás új hibákat észlel, nem tünteti el őket.

## Módszer, vak bírálat és felülvizsgálat

TSV: split('\t'), csv nélkül; minden Python-futás -B. Héber reprodukció: r=random.Random(20261218); precision=r.sample(új_teljes_lista,8); vak=r.sample(precision,5). A teljes régi 49 ismert helyet is visszaellenőriztem. Károli: ugyanilyen seedből 20 véletlen elem a 133-as teljes halmazból, továbbá a korábban név szerint ismert 24 élő és három javított hely. A találatokat nem címkéztük utólag korábbi ismert helynek.

Károli vak ötös: Fejedelmeik, vétkeitekben, vétkeinkért, vétket, Vétkemet. Luna mind az ötöt VALÓDI-nak ítélte a Károli-vers alapján, fejedelem/vétek lemmával, generátor/hibrid javítási réteggel. Egyezés 5/5.

| Héber vak elem | Luna | Végső főítélet | Adat/vers alapú felülvizsgálat |
|---|---|---|---|
| H1984/24 | ÁLPOZITÍV | VALÓDI | A HU „קדשו בשם követi )” fordított sorrendben marad. TAHOT Zsolt 105:3 és 1Krón 16:10: H8034 (שם), majd H6944 (קדש), sorok 298508–298509 és 231787–231788. A magyar szó miatti mintahiány nem bizonyít helyes olvasói sorrendet. |
| H9000/5 | VALÓDI/adat | VALÓDI/generátor | A javítópár U+0099-et tartalmaz, a HU-futam nem; a fordított sorrend megmarad. |
| H0637/8 | VALÓDI/adat | VALÓDI/generátor | A javítópár U+0099-et vár, a HU-ban szóköz áll; a fordított sorrend megmarad. |
| H4828/2 | ÁLPOZITÍV | NEM ELDÖNTHETŐ | A bdb_szakaszok.tsv 19951. sora Toy conjectures possibly מֵרָעָה (יָסֻר) emendációját írja Péld 12:26-hoz. A HU מֵרָעָה-t (יָסֻר) alakja és a javítótábla 1Móz 41:42-re hivatkozó indoka nem igazolja a kívánt emendációs sorrendet. A helyes sorrend független tanúja hiányzik. |
| H1980/17, 17925. pár | ÁLPOZITÍV | NEM ELDÖNTHETŐ | A HU „az י י׳אֲרוֺן ׳ ládájáról) 1Sám 6:8” glosszával tagolt töredéke és a Józs 4:5-re hivatkozó javítópár nem igazolja a geresek/töredékek helyes kapcsolatát. |

A három álpozitív indokában Luna a pontos forrásminta hiányára hivatkozott. Ez önmagában nem érvényes álpozitív-bizonyíték; ugyanaz a feltétel éppen a számláló által keresett elmaradt csere oka lehet. Nem cél a vak véleményt egyezésre vinni; a fennmaradó eltérések nyíltan szerepelnek. H4828 első főítélete VALÓDI volt, de a vak eltérés utáni forrásellenőrzés ezt NE-re módosította. Így az előzetes 7 VALÓDI/1 NE, k=7 helyett a végső mérés 6 VALÓDI/2 NE, k=6. A teljes korábbi 49 helyből 43 NEM IGAZOLT; a két bizonytalan jelölt nem nevezhető bizonyított hibának és nem növeli a teljességi nevezőt.

A C1-es esetekben Luna az adat Unicode-javítását nevezte javítási rétegnek. A főmenet a mindkét nyelvre alkalmazott generikus csere karaktereltérés-tűrését tekinti generátor-rétegnek; a tényleges hibában egyezés van, a javítási hely megválasztásában eltérés. Ebben a körben sem a javítótáblát, sem a megjelenítő viselkedését nem javítjuk, csak a számlálót és a mellékhatás nélküli nyomot.

H4828 pontos forráskulcsai: `adat/bdb_szakaszok.tsv:19951`, strong=H4828, sorszam=2, utvonal=fej, forras=DictBDB.json:H4828#1; `adat/bdb_szakasz_hu.tsv:19951`, strong=H4828, sorszam=2; `adat/bdb_forras_javitas.tsv:30586`, strong=H4828, sorszam=2, hiba=heber_sorrend, forras_alak=מֵרָעָה (יָסֻר). Az utóbbi indoka 1Móz 41:42, az előbbi próza Péld 12:26 emendációja: e tanúk összekapcsolása nem bizonyított, ezért a helyet NE/NI ítélettel zártam, nem igazolt hibaként.

## Ellenőrzés és proveniencia

HEAD: 2ce83781cb75d87420e1b38ba2afd8fa15aa4765, dirty számlálójavítás. Az adat/konkordancia/motívum fájlok és a hibrid változatlanok. Root audit: 64/64 célzott teszt PASS (48 folt, 15 új héber, 1 meglévő héber), scoped git diff --check PASS; nyolc védett fájl SHA256-a és a HEAD változatlan. Teljes lapgen vagy tesztsor nem futott ebben a javítási körben. SECE-függvények AST szerint változatlanok; adatot nem írtunk, nincs commit/push.

Dirty forrás SHA256:

- hibaok_szamlalo.py: 48271ee4b85cf7b9625794ad1bca9ce792e8f17ad6a237598844528414704770
- bdb_rovidites.py: 6bdda373c899d832288a4c1198f3330700dc39051edcb5d4aa74311a87291508
- folt_szamlalo.py: 2bfbb5b2bfe75cfa1e9df102933f82482d2bd7923faccd8468acde5d83a999c3
- teszt_heber_sorrend_lefedes.py: 54672765a80c868d5037d21797012e0ba732d0496af6e4524a2b9693efd343b8
- teszt_folt_szamlalo.py: be6e75c963aa5814afb0cb4f660c7b71328f9e88bf0c23c2c3a40ca3c6ecfa8b

A négy követett kód/tesztfájl git diff --binary patchének SHA256-a: 9ecb1561f66e0258c8f1601a9a0bc1bf72c05cbadb446339e187981ef70c1617. Az új héber tesztfájlt a külön fenti hash azonosítja.

Változatlan bemenetek: bdb_forras_javitas.tsv d0dbf931f36eb7eadfdb7fa16b82246254fd4df3d47affd0393f7d6d8d209a38; bdb_szakasz_hu.tsv 5c1905f80937ab5f21a2b3af265b83740f56b9812d4f6885f15172e917d5b5da; karoli_szotari_alak.tsv a8e52149728d28f667c5c0d0ba606d2986bddd153d39af96c699f2176433bfc9; hibrid.py 5cac2727ceaec189e947eeac1111013c647447604eb2c0b63bffece23d502169.

## Javasolt sorok és a kapu korlátja

A külön _sorok TSV pontosan a két javított ok új méréssorát tartalmazza; elfogadva=-, szerkesztői elfogadást nem találunk ki. **Ezek csak a kapcsolódó darabszám-frissítéssel együtt vihetők be:** a hibaokok.tsv utana mezője az adatírás tilalma miatt ma is 49/18; később 8/133-ra kell frissíteni, a szamlalo_meresek.tsv-ben pedig az új mérésfájlokra kell hivatkozni. A héber teljes populáció nyolc, a Károli n=20-as mintája 133-ból való.

Nem állítjuk, hogy a tényleges kapu most átmegy: a táblák még a régi állapotot tartalmazzák, a SECE külön, körön kívüli ügy, és más korábbi hiányzó mérések beírása sem e kör része. A bizonyított eredmény a két módosított számláló viselkedése és a fenti minták újramért hányadosa.
