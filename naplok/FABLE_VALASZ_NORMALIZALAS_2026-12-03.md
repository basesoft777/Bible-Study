# Fable-válasz: a generátor bemenetének normalizálása

*Fable 5.2 (claude-fable-5-2), alügynökként, 2026-12-03; csak olvasott (12 olvasás/lekérdezés). Tanácsadói vélemény, nem döntés. A kérdés: `naplok/FABLE_KERDES_NORMALIZALAS_2026-12-03.md`. Jelölés: [I] igazolt, [K] következtetés.*

**A legfontosabb javaslat:** a vágás (3 kész, 6 parkolva) jó, de a szerződés értékkészlete a kutatási módszerből és a lekérdező eszköz módjaiból jöjjön, ne a 3 lap 110 alakjából; a hibát a jelölt írásakor kell megfogni, nem generáláskor; a „3 lap, 0 eltérés” csak az átírás ellenőrzése legyen, a minőség mércéje pedig a szerződésből készült mesterséges próbasorok és az előre rögzített besorolási arány.

## 7. (kiemelten) Igaz-e, hogy „így mindig rátanítjuk a generátort a hibára”?

**Igen, a kifogás az értékkészletre igaz; az átírás ellenőrzésére nem.**

- [I] A generátor jelölésolvasója a saját leírása szerint „a lapon előforduló fajtákra” készült (`eszkozok/lapgen/bemenet/vizsgalt.py:114–115`). A `JelolesFajta` tíz értéke: ajánlás, szó, szócsalád, szópár, lánc, teljesség, frázis, audit, tematikus, napló (`eszkozok/lapgen/ertekek.py:225–236`).
- [I] A módszer eszköze, a `lekerdez.py` nyolc módot ismer: `gerinc`, `scan`, `kollokacio`, `igealak`, `lxx-hid`, `tsk`, `karoli`, `domen` (`eszkozok/lekerdez.py:802–832`). Ebből négynek (`gerinc`, `igealak`, `lxx-hid`, `domen`) nincs megfelelője a generátor értékei között. A hét lépésből tehát négy ma nem hozhat olyan jelöltet, amelyet a lap le tud írni.
- [I] Fordítva: öt generátor-értéknek (szócsalád, lánc, frázis, audit, tematikus) nincs `lekerdez.py`-módja; ezek egyszeri betöltő szkriptek és régi tanulmányok alakjai.
- [I] A kanonikus író eszköz, a `jelolt.py` a `jelolt.py <szakasz>` alakot írja a mezőbe (`eszkozok/jelolt.py:156`). Ilyen kezdetű sor a 961-ből egy sincs (saját mérés, előtag szerint), és a generátor olvasójának sincs ilyen ága. A sorokat egyszeri betöltők írták (`f127_…`, `f3_1_…`, `n14_hamart_…`, `t2_1_teremt002_…`).
- [K] Ezért az ellenjavaslat iránya helyes, egy pontosítással: az „író eszközökből” önmagában nem elég, mert az író eszközök maguk is rendezetlenek. A forrás a **módszer** (a hét lépés) és a **lekérdező eszközök módjai** (`lekerdez.py`, `teljesseg_meres.py`), kiegészítve a szerkesztői forrásokkal.

**Az átalakított terv:**

1. **Értékkészlet a módszerből, a lapok megnézése nélkül.** Három csoport: (a) gépi keresés: a `lekerdez.py` nyolc módja és a `teljesseg_meres.py` hálói; (b) ajánlás: TSK, Károli; (c) kézi forrás: tanulmány, napló, audit, döntési fájl, külső forrás. A (c) a `CLAUDE.md` 1. szabályának `manual` esete, egy értékkel és kötelező forráshivatkozással. [K]
2. **Besorolás mind a 9 motívumra, egyszer, előre rögzített mércével.** A 142 alak besorolása csak mérés, nem migráció. Három kimenet: besorolható / a módszer hiánya / adathiba. Az arányt és a küszöböt a besorolás **előtt** írjátok le. [K]
3. **Bővítés csak módszer-indokkal.** Új érték attól lesz, hogy „ez valódi keresésfajta a módszerben”, nem attól, hogy „van ilyen sor”. Példa: a ±1 verses rokon szópár [I: 6 ANTROP-sor, 9 „rokon” kezdetű sor a parkolóknál]. Erről a szerkesztő dönt, mert a lapon új mondat lesz belőle.
4. **Kétrészes elfogadás.** Ahol a módszer szerinti besorolás és a mai olvasó egyezik: bájtazonos lap. Ahol eltér: **eltéréslista** a szerkesztőnek („a szerződés szerint más: N sor”). Ez a lista a talált hiba, nem a migráció hibája. Így a mai lap hibája nem öröklődik csendben. [K]

**A független mérce, amely nem tanítja be a hibát:**

- **Szerződés-próbasorok:** minden értékhez és paraméterhez egy mesterséges jelöltsor, a szerződésből előállítva, nem a lapokról. A generátornak mindegyikre mondatot kell adnia; az elvárt mondatot ember hagyja jóvá (`IRANY.md` „Így dolgozunk”). Ez akkor is mér, ha a 3 lapon az érték nem fordul elő. [K]
- **A besorolási arány** a 9 motívumon, előre rögzített küszöbbel (fent).
- **Az első előről írt motívum**, de más kérdéssel: nem „hibátlan-e a lap”, hanem „volt-e olyan bukás, amely nem íráskor, hanem generáláskor derült ki”. A cél: 0 ilyen. [K]

## 1. Jó-e a vágás?

- **Jó.** [I] A 6 motívum a `adat/lap_befagyasztas.tsv` szerint már „új cikkként, nulláról készül újra” (DT816, 2026-11-12); a parkolás ezt a döntést követi.
- **Amit veszítünk:** a generátor általánosságának mérése a 3 lap kiadása utánra kerül. A 3 lap tehát olyan generátorral jelenik meg, amelyről tudjuk, hogy negyedik motívumon megbukott. Ezt a szerkesztőnek ki kell mondani; az `IRANY.md` 1. pontja ma mást ír („ez dönti el, jó-e a generátor”), a módosítás az ő szava. [I, K]
- **A parkoló motívumok adata a kész lapok bemenete.** [I] Az ISTENTISZT-001 lapján az ALVIL-001 hatszor áll (kapcsolattábla, 1494–1501. sor); a HAMART-001 lapján a TEREMT-002 négyszer (770–771., 2711–2712. sor). A jelöltnaplóban a kész motívumok 3 sora `cel_id=ALVIL-001`; a `motivum_kapcsolatok.tsv` 4 sorából 3 ALVIL-001-es.
- [K] Ezért a kapu hatóköre ne „az `id` a három egyike” legyen, hanem „minden sor, amelyet a három lap generálása elolvas”. Ha az ALVIL előről készül, a kész lapok e sorai elavulhatnak: az új kiadás ára a kész lapokon jelentkezik.
- **A régi lapok sorsa:** a régi generátor archiválása (`IRANY.md` „Utána”) után a 6 lap újragenerálhatatlan, statikus fájl. Ez elfogadható, ha kimondjátok; javítani rajtuk nem lehet. [K]
- **Két lista veszélye:** [I] a `lap_befagyasztas.tsv` 8 sort tart, köztük a TEREMT-001-et és az ISTENTISZT-001-et is. A „parkoló 6” ne új tábla legyen mellette, hanem ennek a rendbetétele vagy egy oszlopa.

## 2. A szerződés hatóköre, a 0. lépés módszere

- **Ne a reguláris kifejezéseket számoljátok.** [I] A 29 bemenet-modulban 191 `raise` és 187 regex-hívás van; ez nem mondja meg, mi kézzel írt szöveg.
- **Mérjétek a fogyasztást.** A `Tabla` oszlopnév szerint adja a mezőt (`bemenet/jegyzek.py:34–41`) [I]. Egy naplózó burok egy futásban (42 mp motívumonként [I]) kiírja a (tábla, oszlop, sor-`id`) hármasokat. Ezt a `SEMA.md` típusával összevetve megvan a „szabad szöveg, amelyet a generátor értelmez” teljes listája, és az is, mely sort nem olvas senki. [K]
- **A ma ismert hármon túl ide tartozik:**
  - [I] a jelöltnapló `indoklas` mezője: beágyazott összesítő versszám és szerkesztői záró mondat (`vizsgalt.py:174–183`); a B56 címke-eltérés valószínűleg innen jön [K];
  - [I] a beépített sorok `forras_kereses`-e a kereszthivatkozás-olvasóban: `Votes=`, „N találat”, TSK-helylista, napló (`bemenet/kereszthiv.py:42–71`);
  - [I] próza a kulcs: a névtábla 49 `ok_cella` sorának kulcsa maga az indoklás címkéje (`bemenet/nyelv.py:18`), a megszorítás neve ugyanígy (`vizsgalt.py:132`);
  - [I] proveniencia-sorok gépi olvasása: a teljesség-mérés `strong=` mezője (B05), a kézi rések forrásfájlja (B47);
  - [I] kézi szövegbe írt `[ID: …]` motívumhivatkozás (`kereszthiv.py:57`);
  - [I] négy motívumonkénti fájl: B05, B06, B47 (`motivumok/<ID>.md`), B49 (lektor-fájl).
- **Külön osztály, amelyet a normalizálás nem érint:** a szótári szöveg alakjai (`kartya.py` 32, `gerinc.py` 15 regex-hívás [I]). Ez Strong-számonként változik, nem motívumíróként. [I] Az F218-jelentés már rögzített ilyet: a G2532 kártyája „nem portolt ágon áll meg” (`naplok/F218_jelentes.md:985`).

## 3. A kódolt mező formája, a migráció igazolása

- **Két új oszlop a `jeloltek.tsv` végén:** `kereses_fajta` (zárt érték) és `kereses_param` (`kulcs=érték`, fajtánként zárt kulcsokkal: `strong`, `korpusz`, `halo`, `n`, `megszoritas`, `szavazat`, `forras_hely`). [K]
- **Külön tábla nem ajánlott:** [I] a jelöltnapló kulcsa négyrészes (`id + igehely + jelolt_tipus + cel_id`); a kulcs megismétlése elcsúszást hoz.
- **A `forras_kereses` marad** emberi leírásnak. [I] 39 `eszkozok/` fájl hivatkozik rá, köztük a nyílt adatmag exportja (`nyilt_mag_export.py:731`); lecserélni drága és külső közlést érint.
- **Két igazság ellen:** az átmenet után a generátorban a `forras_kereses`-t semmi nem bontja; ezt kapu méri (nincs regex és `startswith` ezen a mezőn a `lapgen/` alatt). [K]
- **Az igazolás, ami elég:**
  1. a tábla 1–14. oszlopa bájtra változatlan (a `CLAUDE.md` táblaíró szabálya);
  2. soronkénti objektum-egyenlőség: a régi olvasó eredménye egyenlő az új mező olvasásával, minden elolvasott sorra, lapgenerálás nélkül;
  3. bájtazonos lap ugyanazzal a generátor-commit-párral, sima `diff`-fel.
- **A „0 eltérés” nem a visszaesés-kapu.** [I] A `visszaeses_kapu.py` kategóriánkénti darabszámot mér, „az egyezés nem cél” (a fájl fejléce). A bájtazonosságot külön kell mérni. A hash-őr a tábla változására jelezni fog (`regresszio.py` fejléce) [I]; ez várt.
- A 3. pont önmagában kevés, mert a lap a sorok adatának csak egy részét mutatja; a 2. pont fedi a többit. [K]

## 4. Az egymást takaró hibák

- [I] A `BemenetHiba` ma puszta szöveg (`jegyzek.py:30–31`); a mai felmérő függvényenként egy hibát lát.
- **Soronkénti gyűjtés** azokban az olvasókban, amelyek soronként szabad szöveget bontanak (a 0. lépés listája): a hibás sor megjelölt helyőrzővel megy tovább, a többi sor is lefut. Csak felmérő módban; lap nem íródik. [K]
- **Hámozó hurok** a többire: a hiba gépi sorazonosítót kap (bemenet + kulcs), a felmérő a hibás sort memóriában kihagyja és újrafut, amíg tiszta, felső korláttal. Ez gépesíti azt, amit a leállított próba kézzel csinált (B65, B47, B56). [K]
- **Kötelező záró sor a felmérésben:** „nem mért réteg: megjelenítés, olvasói kapu”. A bemenet 0 hibája nem lap. [I: a próbalap-jelentés „A felmérés határa”]
- **Kontroll:** a gyűjtő felmérés először a 3 kész motívumon fusson; ott 0-t kell adnia, különben a mérő hibás. [K]

## 5. Sorrend és keret

- **A héten (12-05 14:00-ig), lapgenerálás nélkül:**
  1. a két előre jelzett, tétellé nem vált figyelmeztetés tételbe (a korábbi tanács 4. pontja, `F218_jelentes.md` G2) — 0,2 óra;
  2. az értékkészlet-vázlat a módszerből (7/1.) — 1 óra;
  3. a 142 alak besorolása, előre rögzített küszöbbel (7/2.) — 1–1,5 óra;
  4. a fogyasztás-napló (2.) — 1–1,5 óra, a gép sorában (2,8 GB csúcs [I]).
- **12-05 után:** a gyűjtő felmérés (4.), az oszlopok és a migráció, a generátor átállítása, a 3 lap újragenerálása a VPS-en.
- A becslés (3–4 session) a szerződés-próbasorokkal és az eltéréslistával [K] inkább 4–6 session; a szerkesztő jóváhagyási ideje külön.

## 6. Ami előre látható

1. **Az első előről írt motívum új keresésfajtát hoz** (pl. ±1 verses rokon pár, `igealak`, `lxx-hid`, `domen`), és a generátorhoz megint hozzá kell nyúlni. Ez nem hiba, ha a bővítés útja és ára előre ki van mondva (érték + olvasó + mondat + próbasor + jóváhagyás). [I, K]
2. **Új Strong-számok szótárkártyái** nem portolt ágon állnak meg (G2532-példa). Ezt a jelöltnapló normalizálása nem érinti. Olcsón mérhető: a kártyaolvasók futtatása a 9 motívum minden Strong-számán, gyűjtő módban. [I, K]
3. **A felmérés megint alulszámol**, mert a megjelenítés kapui lap nélkül nem futnak. [I]
4. **A „0 eltérés” vitája:** ha egy sor eltér, valaki „elfogadja”. Előre: az átírási eltérés mindig migrációs hiba; a szerződés szerinti eltérés külön, jóváhagyott lista. [K]
5. **A két oszlop elcsúszik a szöveges mezőtől**, ha a generátor közben mindkettőt olvassa. [K]
6. **Az íráskori kapu megakasztja a kutatást:** ismeretlen fajtánál a jelölt nem rögzíthető. Javaslat: az adat fogadja el a `lekepezetlen` értéket, a kapu számolja, és a lap addig nem generálható. A bukás így látható szám, nem meglepetés. [K]
7. **Az `indoklas` mező lesz a következő réteg** (B56), ha a szerződés csak a `forras_kereses`-re szól. [I, K]
8. **A kész lapok hivatkozásai a parkolókra** elavulnak, amikor az ALVIL vagy a TEREMT-002 újraíródik. [I, K]
9. **Második befagyasztási lista** keletkezik a `lap_befagyasztas.tsv` mellett. [I, K]
10. **A nyílt adatmag exportja** a jelöltnapló oszlopait olvassa; új oszlop a kiadott adat sémáját érintheti (külső közlés, szerkesztői kör). [I, K]
11. **Az értékkészlet felduzzad,** ha mégis az alakokból készül: [I] a 3 kész motívumon 27 előtag-osztály áll a generátor mintegy 10 ágával szemben; a többit más olvasó kezeli, vagy senki nem olvassa.
12. **Az `IRANY.md` mércéje szó nélkül cserélődik** (próbalap helyett előről írt motívum). Ez irányváltás, a szerkesztő szava kell. [I]

## Javaslattábla

*Az állapotot az integrátor (local_51c1ab81) írta be 2026-12-03-án, a DT1028 alapján; a Fable szövege változatlan. A döntéssel nem eldöntött sorok: N271, döntésre vár.*

<!-- JAVASLAT-MUTATO -->
| # | javaslat | mit szolgál | ár session-órában | állapot |
|---|---|---|---|---|
| 1 | Az értékkészlet a módszerből és a `lekerdez.py`/`teljesseg_meres.py` módjaiból, három csoportban (gépi, ajánlás, kézi) | nem a 3 laphoz igazítunk | 1 | elvetve: a DT1028 az új mezős normalizálást (B) nem választotta, csak a generátor-oldali hiányokat |
| 2 | A 142 alak besorolása mind a 9 motívumon, előre rögzített küszöbbel, három kimenettel | független lefedettség-mérce | 1–1,5 | elvetve: a mai célhoz nem ad (N271, KU6-takarítás, 2026-12-22) |
| 3 | Bővítés csak módszer-indokkal; a ±1 verses rokon párról szerkesztői döntés | az értékkészlet nem a sorokból nő | 0,3 + a szerkesztő ideje | elvetve: a mai célhoz nem ad (N271, KU6-takarítás, 2026-12-22) |
| 4 | Szerződés-próbasorok: értékenként mesterséges sor, jóváhagyott elvárt mondattal | a hibát nem betanító generátor-teszt | 3–4 | DT1028 (a gazda-kör próbasoros tesztje; új mondat csak szerkesztői jóváhagyással) |
| 5 | Kétrészes elfogadás: bájtazonos, ahol egyezik; jóváhagyott eltéréslista, ahol a szerződés mást mond | a mai lap hibája nem öröklődik | 1 | DT1028 (mérce: a 3 kész lap bájtra változatlan) |
| 6 | Fogyasztás-napló: (tábla, oszlop, sor) egy futásban, a `SEMA.md` típusával összevetve | a szabad szöveges bemenetek teljes listája | 1–1,5 | elvetve: a mai célhoz nem ad (N271, KU6-takarítás, 2026-12-22) |
| 7 | A kapu hatóköre: minden sor, amelyet a 3 lap generálása elolvas | a parkolókra mutató sorok is szerződésben | 0,5 | DT1028 (kapu minden jelöltsorra) |
| 8 | Két új oszlop a `jeloltek.tsv` végén; a `forras_kereses` marad leírásnak | olcsó, a 39 fogyasztót nem töri | 2–3 | elvetve: a DT1028 az új mezős normalizálást (B) nem választotta |
| 9 | Migráció-igazolás: 1–14. oszlop változatlan, soronkénti objektum-egyenlőség, bájtazonos lap | teljes átírás-ellenőrzés | 1,5–2 | elvetve: a DT1028 szerint nincs migráció, a parkolók régi adata nem javul |
| 10 | Kapu: a `lapgen/` alatt semmi nem bontja a `forras_kereses`-t | nincs két igazság | 0,5 | elvetve: a DT1028 az új mezős normalizálást (B) nem választotta, a mező szerkezete nem változik |
| 11 | Gyűjtő felmérés: soronkénti gyűjtés és hámozó hurok, gépi sorazonosítós hibával, „nem mért réteg” záró sorral | a felmérés nem számol alul | 3–4 | elvetve: a mai célhoz nem ad (N271, KU6-takarítás, 2026-12-22) |
| 12 | A gyűjtő felmérés kontrollja a 3 kész motívumon (0 az elvárt) | a mérő hitelessége | 0,3 | elvetve: a mai célhoz nem ad (N271, KU6-takarítás, 2026-12-22) |
| 13 | `lekepezetlen` érték az adatban, számláló kapuval; a lap addig nem generálható | a kutatás nem akad meg, a hiány látszik | 1 | elvetve: a mai célhoz nem ad (N271, KU6-takarítás, 2026-12-22) |
| 14 | Szótárkártya-lefedettség: a kártyaolvasók a 9 motívum minden Strong-számán | az új motívum második előre látható bukása | 1,5–2 | elvetve: a mai célhoz nem ad (N271, KU6-takarítás, 2026-12-22) |
| 15 | A `lap_befagyasztas.tsv` rendbetétele a parkoló lista helyett | egy lista, nem kettő | 0,5 | elvetve: a mai célhoz nem ad (N271, KU6-takarítás, 2026-12-22) |
| 16 | Az `IRANY.md` mércéjének módosítása kimondva (próbalap helyett előről írt motívum; a 3 lap ismerten nem általános generátorral jelenik meg) | a szerkesztő dönt, nem a terv | a szerkesztő szava | DT1028 (az IRANY.md 1. pontja kimondva kiegészítve) |
| 17 | A két tétellé nem vált előrejelzés tételbe | az előre látott hiba ne vesszen el újra | 0,2 | elvetve: a mai célhoz nem ad (N271, KU6-takarítás, 2026-12-22) |
| 18 | Az `indoklas` mező és a próza-kulcsú névtábla-illesztés (`ok_cella`) a szerződés körébe | a következő réteg ne legyen meglepetés | 2–3 | elvetve: a mai célhoz nem ad (N271, KU6-takarítás, 2026-12-22) |
| 19 | A nyílt adatmag exportjának ellenőrzése az új oszlopok előtt | külső séma nem változik észrevétlenül | 0,5 | elvetve: a DT1028 szerint új oszlop nem készül, az export sémája nem változik |
<!-- /JAVASLAT-MUTATO -->
