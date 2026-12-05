<!-- proveniencia: scope=a generátor javítása, a kóddal | forras=OpenRouter openai/gpt-6.2-astra (kért: openai/gpt-6.2-astra), provider=OpenAI | ts=2026-12-05T22-07-59 -->
# Kérdés a kódolásra szánt csúcsmodellnek: a generátor javítása, a kóddal

[K] Tartsátok meg az adatból generált lapot, a visszatérően hibás számmondatokat váltsátok ki rövid adatközléssel, és a 20. session-óránál két lap kész szövegén mérve döntsetek a folytatásról.

### 1. Miért nehéz javítani?

[T] A sablonhívás nem azonos azzal a mondattal, amelyet az olvasó lát. Az `adat/lapgen_sablonok.tsv`-ben az `e2.osszegzo` egész mondatok listáját fűzi össze; az `e2.jegyzet.mondatok` pontot tesz az elemek közé és a végükre; az `e2.jm.nem_azonosithato` már önmagában ponttal zárul. A `szoveg.py::_skalar_szegmensek` mind töredéket, mind teljes mondatot elfogad `lathato` paraméterként. A `sablon()` ellenőrzi a típust, de nem azt, hogy ki felel a záró írásjelért. A Z15 „Új lelet”, 6. pont tényleges dupla pontot rögzít; a konkrét hívási láncot nem azonosítja.

[K] **A rendszer azt tudja, mit szabad kiírni, de nem tudja, hogy az ott igaz és olvasható-e.** Három külön javítási hely van: a megfogalmazás a TSV-ben, az eset kiválasztása a Python-kódban, az állítás értelmét meghatározó adatok pedig a táblában vagy akár egy másik szakaszban. [T] A Z16 B/#57-ben négy jó töredékből, helyes számokkal, körkörös mondat készül. A Z16 §2/#75 szövege TEREMT-en elfogadható, HAMART-on viszont olyan sorok fölé is kerül, ahol a szó **megvan**, csak más a kizárási ok. A #113-nál a hiba részben ágkiválasztás: a kétoszlopos #114 nem jelent meg. [K] Az utóbbi két esetet nem oldja meg egy gördülékenyebb magyar mondat.

[T] A `TERKEP.md` fordított mutatója szerint az `e2.jegyzet` családot az `md/elofordulas` és az `md/kizart` is használja; a `k3.miert` család a 3. és 6. szakaszt is érinti. Közben a `szoveg.py::sablon` eredményében `_osszevon()` egyesíti a szomszédos azonos fajtájú darabokat; a `Kiirt` tartományaiban csak a fajta marad, nem a kulcs. [K] Egy közös darab javítása tehát másik táblát is megváltoztathat, de a kész sorból éppen a javításhoz szükséges információ veszett el. Ez nagyobb gond, mint a modulok száma.

[T] A Z15 „Módszer és korlátok”, 4–5. pont szerint a mintával eltűntnek látszó 63 tételből 15 még élt; nem történt minden helyre kiterjedő olvasás. Az 50 élő tétel a korábbi 112 újramérése, nem a lap teljes hibaszáma. A Z16 §1-ben a három lapra vizsgált 33 új sorból 18 rendben volt, 12 problémás, 3 nem jelent meg. [K] Ez két külön mérés, nem hibaarány-idősor. Azt viszont mindkettő igazolja, hogy sem a mintatalálat eltűnése, sem a sablonsor átnézése nem elég lezárási bizonyíték.

### 2. Mi volt rossz technológiai választás?

- **[K] Az adat és a nézet szétválasztása helyes.** A hivatkozás egyszer legyen kanonikus adat; a kézi értelmezésnek legyen saját forrása. Egy hibás mondat kedvéért sem a kész lapot kell szerkeszteni.
- **[K] A típusos sablontábla jó szókészlet és jó kiírási határ, de rossz hely egy általános prózaépítő rendszer számára.** [T] A `szoveg.py` elkülöníti a `Kezi`, `Forrasszoveg` és `Belso` értékeket, a `festek` feladata a szivárgás kimutatása. Ugyanakkor már az `e2.jegyzet.*_sajat` TSV-sorokban szorzódnak a kapcsolatfajta × nyelv × van/nincs kiejtés változatok. [K] A címeket, címkéket, stabil mondatokat megtartanám. A táblázatot másodszor elbeszélő prózát nem bővíteném újabb ágakkal.
- **[K] A betűhűség jó átállási próba, rossz végleges minőségi mérce.** Bizonyítja, hogy az átírás nem változtatott észrevétlenül a kimeneten; nem bizonyítja, hogy a referencia jó volt vagy más motívumra is illik. A referenciaeltérést továbbra is vizsgálnám, de szerkesztőileg indokolt javításnál nem követelném a régi alakot.
- **[K] A bemenet–számítás–megjelenítés rétegzést megtartanám** (`TERKEP.md`, „Lapszakaszok”). Nem újabb modulbontás kell, hanem egyértelmű felelős minden állításhoz: mely adatból, milyen feltétellel igaz, és hol jelenik meg. A három lap előtt nem indítanék teljes újraírást.

### 3. A mai módszer: igen, két kiegészítéssel

[K] **Ne a meghívott sablonokat, hanem a ténylegesen kiírt példányokat leltározzátok; a kötelező, de hiányzó példányt külön ellenőrizzétek.** A konkrét megvalósításom:

1. **Forrásnyom.** A `bemenet/nyelv.py::Sablonok.__call__` ponton ismert a kulcs és minden paraméter; a `szoveg.py::sablon` képzésekor a `Lathato` mellé külön, változtathatatlan nyomot vinnék: kulcs, sablonverzió, típusos paraméterértékek, beágyazott elemek gyereknyomai és helyi tartományai. A `proza()` kézi mezőre, az `idezet()` forrásra és helyre mutasson. A `mondatkezdo()` vigye tovább a nyomot a módosított határokkal. A nyom ne változtassa meg az egyenlőséget, a fajtatérképet vagy a látható Markdown-t; belső diagnosztikai fájl legyen, ne HTML-komment.
2. **Végső hely.** A `kiiras()` helyi tartományait az `md/iro` írójában, a végleges sorok összeállításakor tolnám a tényleges pozícióra (`TERKEP.md`: `Lapiro`, `KeszSor`, `lap_szoveg`). Számítson a cellahatár, beszúrt jelölés, sortörés és minden karakterátalakítás. Fájlonként: Markdown-hash, szakasz, sor/cella, fél-nyílt Unicode-karaktertartomány és a kivágat lenyomata. Ne utólagos szövegkeresés legyen: két azonos jegyzet két külön hely. Kapu ellenőrizze a kivágatokat, a generált szöveg lefedettségét és azt, hogy nyomkövetéssel is betűre ugyanaz a lap készül.
3. **Leltár és jóváhagyás.** A friss olvasó a keretmondatot a táblájával, fejlécével és jegyzetével együtt kapja, ne 1060 izolált sort. Legyen külön: megjelent változat, jogosan nem alkalmazható eset, várt, de hiányzó változat. [T] A Z16 §3-ban #55-re nincs aktuális példa, #60 szövegét felülírták, #114 viszont hiányzik, pedig szükséges lenne. [K] Egyikre sem jár automatikus pipa. A jóváhagyást a szöveg, a szerep, a releváns környezet **és az állítást igazoló adatok** lenyomatához kötném, nem sorszámhoz. Egy távoli kolofonváltozás is érvénytelenítheti a #68-at.
4. **Gyors és teljes kapu.** A mentett `.md` + nyom + adatösszesítő legyen önálló ellenőrzőprogram bemenete. Külön vizsgálat kell az írásjel-kettőzésre, tiltott belső szóra, hibás hivatkozásra és az adatellentmondásra. Például #75-nél az egyetemes állítást minden érintett sor kizárási okával ellenőrizném, nem a tiltott mondat szövegét keresném. Minden automatizálható hibafajtához legyen ismerten rossz **és** helyes példa. A nem gépesíthető olvashatósági ítélet maradjon olvasói döntés. Sablon- vagy ágváltáskor mentett kis szakaszmodellen fusson a valódi megjelenítő 0/1/több, vegyes okú és kétoszlopos esetekkel. A mentett lap tesztje a **kaput**, az újrarenderelt szakasz a **javítást** igazolja. [T] Z15-ben maga az egyetlen lapgenerálás 41 másodperc volt („Módszer”, 1. pont); [K] ezt használnám köztes integrációra, az 50 perces teljes kört kötegelt javítás és kiadás előtt futtatnám.

### 4. A két nyitott döntés

**[K] (a) Igen, szelektíven.** A #57 helyett elég „Vizsgálatba kerülés oka | Esetek száma”. A Z16 C szerint 22 TSK-jegyzetből 11 csak forráshelyet és szavazatszámot közöl: ezeknek a sorban van a helyük, nem ötven sorral lejjebb. A táblásítás akkor siker, ha az olvasó helyben megkapja az adatot, nem akkor, ha kevesebb a szó. A kizárás valódi indokát és az értelmezést nem rövidíteném puszta kóddá.

**[K] (b) Igen, előre rögzített mércével.** Mindkét lapon azonos olvasási körben mérném a nyitott téves állításokat, a visszatért hibafajtákat és a javításra fordított órákat. A több feltárt hiba önmagában nem kudarc, ha közben nőtt a lefedettség. A 20. óránál csak akkor folytatnám a mondatos javítást, ha az azonos körben csökkent a súlyos hibák száma, és a második lapon nem tér vissza lezártnak mondott súlyos hibafajta. Máskülönben a problémás szakaszokat táblás, kevés mondatos nézetre állítanám át, a meglévő adatmodellekből. A 40–100 óra becslés, nem vállalás.

### 5. A következő 30 session-óra

| Óra | [K] Munka és átadható eredmény |
|---|---|
| 0–3 | Rögzített kód-, adat- és lapverzió; TEREMT és HAMART azonos alapmérése. A szerkesztővel elkülöníteni a kiadást gátló téves állítást, a forrásadat-kérdést és a stílushibát. |
| 3–9 | Forrásnyom az íróig; ismétlődő cellás, beágyazott és jegyzetes próba; változatlan Markdown és ellenőrzött pozíciók. |
| 9–14 | Háromlapos leltár, friss olvasóval súlyossági sorrend. A szerkesztő itt lássa az első konkrét döntési mintát: ugyanaz a szakasz mondatos és táblás alakban. |
| 14–20 | Először a hamis általánosítások és rossz ágak (#75, #113/114), utána az ismétlődő számmondatok. Gyors regressziós próbák, kétlapos újramérés, folytatás vagy váltás. |
| 20–26 | Folytatás esetén TEREMT kiadásjelölt: generátorjavítások mellett külön gazdához a kézi és forráshibák. Váltás esetén ugyanebből az időből egy teljes táblás mintaszakasz két lapon; nem újabb kiadási ígéret. |
| 26–30 | Tiszta generálás, teljes tesztsor, független teljes lap- és mellékletolvasás, a végső lenyomat szerkesztői jóváhagyása. Az átadó jegyzetben verzió, nyitott tételek és megismételhető mérés legyen. |

[K] **TEREMT-et optimista esetben a 26–30. órában látja kiadhatóként a szerkesztő**: csak ha nincs nyitott kiadást gátló tartalmi kérdés, minden megváltozott környezetet újraolvastak, és a teljes kapu zöld. Különben kiadásjelöltet lát, tételes akadálylistával. Három kiadható lapra a mellékletek alapján nincs védhető 30 órás ígéret.
