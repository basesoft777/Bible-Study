KÜLSŐ VÉLEMÉNY (Codex, csak olvasó) | modell=gpt-6.1-sol | effort=high | fajlok=naplok/KULSO_KAPUTERV_2026-12-29/A_okok.md, naplok/KULSO_KAPUTERV_2026-12-29/B_kapuk.md, naplok/KULSO_KAPUTERV_2026-12-29/C_szamlalok.md, naplok/KULSO_KAPUTERV_2026-12-29/D_indoklasok.md, naplok/KULSO_KAPUTERV_2026-12-29/E_gorog_alakok.md, eszkozok/szoveg_csere.py | ts=2026-12-29T10:55:17+01:00

KÜLSŐ VÉLEMÉNY | modell=GPT-6 (pontos futtatási alváltozat nem hozzáférhető) | ts=2026-12-29T09:51:44Z

Először az új vagy átírt indoklásokhoz kérnék visszakereshető ellenőrzést, mert a jelenlegi kereső ismert vers–mondat párokat figyel (`eszkozok/ki16_szamlalo/adat.py:218–222`). A már átnézett, változatlan tételeket megtartanám, a kutatói döntéseket pedig nem nyitnám újra (`naplok/F241_IRANYITAS.md:693–698`). A számlálók bővítésénél külön mutatnám a megtalált hibát és azt, amiről nincs elég adat (`eszkozok/szamlalo_pontossag.py:6–15`). A javítóréteg új leleteit megállítanám, a meglévőket név szerint, fogyó jegyzékben kezelném; ehhez a jelenlegi közös kapcsoló bővítése szükséges (`eszkozok/folt_kapu.py:1427–1441`). A két lap kiadása utánra javasolt munkában a görög alakok vizsgálatát külön ágon készíteném elő, mert az ékezet nélküli alak önmagában még nem hiba (`E_gorog_alakok.md:330`).

A következők **javaslatok, nem kész szabályok vagy szerkesztői döntések**. A rövid kivonatnevek a munkamappa `naplok/KULSO_KAPUTERV_2026-12-29/` almappájában lévő fájlokat jelentik; ahol van eredeti sorszám, azt használom.

## 1. Kizárási indoklások: ellenőrzési nyom a változáshoz

**1. Cél.** Az ellenőrzött mondat későbbi változása legyen észrevehető. A kivonat 412 egyedi tétel átnézéséről és 20 hibáról számol be; ez átvett eredmény, nem saját mérés (`D_indoklasok.md:60–70`).

**2. Pontos szabály.** Új elutasított előfordulás-jelölt, megváltozott indoklás vagy új csoporttagság csak hozzá illő ellenőrzési rekorddal kerülhessen be. A rekord tartalmazza:

- a jelölt séma szerinti kulcsát;
- a teljes indoklás, az alkalmazott csoportmagyarázat és a felhasznált tanúszöveg ujjlenyomatát;
- az ellenőrzőt, az eredményt, a módszer változatát és az ellenőrizhető `útvonal:sorszám` bizonyítékot.

A kulcsot a meglévő séma alapján kell képezni, a kapcsolati jelöltek eltérő célmezőjét figyelembe véve (`adat/SEMA.md:336–347`). Hiányzó, ismétlődő vagy elavult rekord: **nyomhiány miatti bukás**, nem „hamis indoklás”.

Csoporthoz adott új vers csak saját ellenőrzéssel örökölhesse a mondatot. Változatlan csoporttagokat ne olvassanak újra; megváltozott közös állításnál viszont az érintett tagok korábbi bizonyítása elavuljon. A csoportmondatot ne követelje meg minden zárójeles példa egyenként: a kivonat szerint ez nem hibafeltétel (`D_indoklasok.md:65`).

**3–4. Határ, bemenet és tanú.** Strukturált állításként gépileg vizsgálható a meghatározott versben, meghatározott forrásváltozatban megnevezett Strong-szám, lemma vagy pontos Károli-idézet jelenléte. A lemmát ne puszta betűazonosság helyettesítse; hiányos versmegfeleltetés vagy hiányzó tanú eredménye „nem eldönthető”. Szereplő, jelentés, mondattani kapcsolat és motívumhatár nem igazolható egyszerű szóelőfordulással; a D73 határa maradjon érvényben (`naplok/F241_IRANYITAS.md:694–697`).

A szabad mondatból automatikusan kikövetkeztetett állítás csak jelölt legyen. A bizonyítékellenőrző átveheti a csereeszköz útvonal-, sorszám- és önhivatkozás-védelmét, de ettől a mondat nem lesz igaz (`eszkozok/szoveg_csere.py:16–30`).

**5. Mérce.** Ismert hibás: az 1Kir 14:15–16-ra átmásolt „föld színéről”; ismert jó: ugyanez az 1Kir 13:34-nél (`eszkozok/ki16_szamlalo/adat.py:13–24`). Élesítés előtt a teljes jelölttáblán mérendő a nyomlefedés, a kulcsütközés, az elavult tanúk száma, valamint állításfajtánként a téves cáfolat és az elmulasztott cáfolat. A ki nem mondott eset alapértelmezése: **nyom szükséges, tartalmi ítélet nincs**.

**6. Téves jelzés.** Forrás- vagy versszámozási eltérést ne kivételes „igaz” pecsét oldjon fel: javított megfeleltetés vagy dokumentált emberi ellenőrzés kelljen. A változatlan, korábban ellenőrzött rekord maradjon használható.

**7–9. Fájl, ráfordítás, kérdés.** Az `adatmero.py` kapjon tartalmi részellenőrzést, a `folt_kapu.py` változáskaput; a séma az `adat/SEMA.md`-ben bővüljön. Új, javasolt `adat/indoklas_ellenorzes.tsv` indokolt: az ellenőrzési adatok nem tehetők az olvasói indoklásba, ahol fájlnév és belső jel tiltott (`adat/SEMA.md:355`). **Közepes**: a nyomkapu egyszerűbb, a tanúillesztés összetettebb. **K1:** mely teljes ellenőrzési jegyzékből vehető át a már elvégzett munka? A PR 1551 tizenegy új mondatát csak tényleges beolvadásuk és hozzájuk kötött bizonyíték alapján szabad alapállapotnak tekinteni (`D_indoklasok.md:15–27`).

## 2. A tizenhárom szűk számláló

**1–2. Cél és közös szabály.** Két közös fejlesztés indokolt: minden generálható lap hiánytalan bejárása, illetve a forrásállítás és tanú összekapcsolása. A teljes lapjegyzék, bemenet-, mérőkód- és kimenetazonosító legyen a mérés része; kimaradt vagy nem értelmezhető lap nem nulla. A `teljes` átminősítéshez általános szabály kell minden érintett adaton/lapon; a teljes adaton keresett alaklista továbbra is `lista` (`adat/SEMA.md:3081–3092`). F8 változatlan marad (`eszkozok/lap_hibaszam.py:1139–1142`).

**3–5. Okonkénti terv.** A „jó” oszlop ellenpéldát jelent, nem saját új ítéletet.

| Ok | Miért szűk; javasolt bővítés, tanú | Várható téves jelzés; hibás/jó mércepár |
|---|---|---|
| KI-ATLAG | Kijelölt lapok; minden lapon a saját összesítőből újraszámolható. | Hiányzó nevező külön ellenőrizhetetlenség. Hibás 36, jó 38 ugyanarra a HAMART-adatra (`eszkozok/ki16_szamlalo/generator.py:14–24`). |
| EREDET-SZURO | Lapfüggő szólista-összevetés; minden lap azonos Thayer–Strong szerkezetére kiterjeszthető. | Magyarázó zárójel szólistának nézése. Hibás κατά–ἄρα elhallgatása; jó ellenpélda a nem szólistaszerű zárójel (`eszkozok/ki16_szamlalo/generator.py:26–39`). |
| F-TART | Lapon belüli ellentmondás; minden kártyán a verset és megnevezett szakaszt kell összekötni. | Másik vers megjegyzésének hozzárendelése. Hibás a cáfolt sablonmondat; jó a megjegyzés önmagában (`eszkozok/ki16_szamlalo/generator.py:41–53`). |
| OSHL-BDB | Kijelölt lapok gyökállításai; minden lapon forrásazonosságot is ellenőriznék. | Azonos gyök nem bizonyít azonos forrást. Hibás דם/אדם ütközés; jó az „ismeretlen” egyezés (`eszkozok/ki16_szamlalo/generator.py:55–63`). |
| LXX-TOCSALAD | Lapbeli számos cáfolat; minden lapra vihető, teljesebb tanú a lemma szerinti vershalmaz. | Szócsalád és lemma összekeverése. Hibás M>X; jó γῆ:188≤200. M≤X önmagában nem igazol (`eszkozok/ki16_szamlalo/generator.py:65–75`). |
| LXX-TOKEN | Lapszövegből becsült gyök; inkább versbeli tokenazonosító és formulaillesztés kell minden laphoz. | Lehántás utáni véletlen egyezés. Hibás Jóel 2:32 utolsó tokenje; jó ellenpélda a más gyökű szó (`eszkozok/ki16_szamlalo/generator.py:77–96`). |
| NEV-DOMAIN | A nyilvántartás listának mondja; a dokumentált új szabály már általánosabb, ezt kell minden lapon felmérni. | Fájlnév vagy idézett cím domainként olvasása. Régi név hibás; „logosz” önmagában jó (`adat/hibaokok.tsv:43`; `eszkozok/ki16_szamlalo/generator.py:98–105`). |
| K-INDOK | Rögzített vers–mondat párok; az 1. lépés nyomkapuja általánosítható, az indoklások igazságvizsgálata nem. | Jó mondat másik versnél tévesen hibás. Hibás 1Kir 14:15–16; jó 1Kir 13:34 (`eszkozok/ki16_szamlalo/adat.py:13–27`). |
| THAYER-OCR | Ismert idézetek; a név szerinti lista maradjon, új jelöltek külön tanúvizsgálattal. | Értelmes, de bizonytalan fordítás hibának minősítése. H11 igazolt hibás; H12 eldöntetlen, jó példa nincs megadva (`eszkozok/ki16_szamlalo/adat.py:30–38`). |
| L12-BETUCSERE | A mai adatmérő zárt alaklistát használ; vershez kötött futamok általánosíthatók, tanú nélkül lista marad. | Valódi gyök, arámi vagy késői alak. Hibás példák mellett H0374 אושׁ ismert álpozitív; ismert kimaradás Zsolt 118:12 (`adat/hibaokok.tsv:47`; `eszkozok/ki16_szamlalo/adat.py:70–85`). |
| BDB-VERSHIV | Mai szám ismert alakok alsó korlátja; feloldott vershivatkozás és idézett futam alapján bővíthető. | Versszámozási eltérés, más szóra vonatkozó hivatkozás. Hibás Deut 4:28; jó ellenpélda Gen 32:8/9 más összefüggésben (`adat/hibaokok.tsv:48`; `eszkozok/ki16_szamlalo/adat.py:94–106`). |
| USZ-ONOMA | Kijelölt lapok és mondatok; már van adatból felismert formulaminta, de a többségi küszöb csak gyanújel. | Valóban hiányzó ÚSZ-pár hibának minősítése. Hibás ISTENTISZT-mondatok; jó ellenpélda nem formula-motívum vagy ÚSZ-helyet tartalmazó sor (`eszkozok/ki16_szamlalo/adat.py:108–126`). |
| PROZA-TENY | Rögzített mondatok; általános igazságvizsgáló helyett nyilvántartott adatállítások és az 1. lépés elve kell. | Más összefüggésben helyes szám megfogása. Hibás 573/71, jó 571/71; TAHOT-ból újraszámolás nem helyettesíti a kijelölt mércét (`eszkozok/ki16_szamlalo/proza.py:18–39`, `:59–69`). |

**6. Téves jelzés és élesítés.** Okonként teljesadat-futtatás, tanúhiány-leltár, rétegzett kézi ellenőrzés, ismert hibákon teljességmérés kell. A meglévő pontossági kapu küszöbei és elfogadási szabályai maradjanak; az eldöntetlenek számát külön is mutatni kell (`eszkozok/szamlalo_pontossag.py:6–49`). Nem értelmezett szerkezet: külön nyitott tétel, nem csendes siker.

**7–9. Fájl, ráfordítás, kérdés.** A lapszabályok a meglévő `ki16_szamlalo/generator.py` és `adat.py`, a forrásellenőrzések az `adatmero.py`, a méréslefedés a `lap_hibaszam.py` bővítései legyenek. A próza ismert mintái maradjanak a `proza.py`-ban (`eszkozok/ki16_szamlalo/proza.py:13–16`). **Nagy** összmunka, de a lapbejárás **közepes**, közösen hasznosítható rész. **K2:** mi legyen a minden generálható lapot meghatározó kötelező jegyzék és a generálhatatlanság elfogadott oka?

## 3. Javítóréteg: új lelet bukik, régi tartozás fogy

**1. Cél.** A kivonat 234 figyelmeztetést közöl, ebből 188 elszámolatlan mérés; a további leletek között feloldatlan modulút és megváltozott kivételhasználat is van (`B_kapuk.md:78–125`).

**2. Pontos szabály.** Először gépileg strukturált lelettípusok kellenek; ne az üzenetszöveg alapján történjen besorolás. Az átmeneti tartozás kulcsa legyen: típus, fájl, érintett név/adatkulcs, releváns tartalom ujjlenyomata, indok, felelős, lejárat. Új kulcs, új érintett hívás/cikk vagy megváltozott tartalom bukjon; változatlan régi lelet látható tartozás maradjon. Egy összevont híváslelet új eleme se bújhasson a régi név alá.

Lelettípusonként lehet élesíteni, de a globális `bukik` módot részkapcsoló ne enyhíthesse. A közös kapcsoló és kiírás jelenleg nem ad ilyen részletes vezérlést (`eszkozok/folt_kapu.py:1427–1441`). A tartozáslista ne váljon a jogos kivételek listájává: annak tartalomhoz kötött ellenőrzése külön maradjon (`eszkozok/folt_kapu.py:884–889`).

**3–4. Határ, bemenet és tanú.** A T/O/C/J/E leletek, a megjelenítési függőségi kör, a táblák és az elszámolási jegyzék adják a bemenetet (`eszkozok/folt_kapu.py:30–44`). A 188 fájlt ne automatikusan sorolják „rendben”-nek: fájlonként besorolás és ellenőrzési nyom kelljen. Feloldatlan vagy elemezhetetlen út eredménye maradjon ellenőrizhetetlen (`eszkozok/folt_kapu.py:1333–1335`, `:1383–1385`).

Táblabeolvasztás előtt és után teljes adattartalom- és kapcsolódó számláló-összevetés kell; a tábla kiürítése önmagában nem bizonyít sikeres beolvasztást. Ez illeszkedik a meglévő, forrásadatba javítást követelő szabályhoz (`eszkozok/folt_kapu.py:20–25`).

**5–6. Mérce és téves jelzés.** Ismert lelet: a `bdb_jp_kezi.tsv` egy sora és megjelenítési olvasója (`B_kapuk.md:119`). Jó osztálypélda: a prózajavítási napló indokolt, ujjlenyomatos kivétele; teljes mai zöld futás nincs bemutatva (`eszkozok/folt_kapu.py:892–896`). Élesítés előtt minden lelettípusra mérendő a besorolhatóság, az összevonással elrejtett új elemek és a téves jelzések száma. Új, ismeretlen típus alapértelmezése bukás. Téves jelzést pontos szabályjavítás vagy szűk, indokolt kivétel rendezzen; puszta hash-frissítés ne.

**7–9. Fájl, ráfordítás, kérdés.** `folt_kapu.py`, `kapu_modok.tsv`, az összhangot tartó `IRANY.md` és az elszámolási jegyzék bővülne (`adat/SEMA.md:2864–2866`). Új tartozástábla indokolt, mert átmeneti adósságot tárol, eltérően a jogos kivételektől. **Közepes** a kapubővítés, **nagy** a tartozások felszámolása. **K3:** milyen lejárattal és felelőssel fogadható el a kezdeti, később már csak törléssel fogyó jegyzék?

## 4. Görög alakok: jelöltből csak tanúval legyen hiba

**1–2. Cél és szabály.** A kivonat 69018 legalább négybetűs görög szóból 7184 ékezet nélkülit, 4802 különböző alakot közöl; ez jelöltszám (`E_gorog_alakok.md:329–330`). Négy külön állapotot javaslok: vizsgálatlan jelölt, igazolt hiba, igazolt nem hiba, nem eldönthető. Hiányzó ítélet ne jelentsen automatikusan hibát; a meglévő OCR-ág ilyen alapértelmezését az új görög ágra nem szabad átvenni (`eszkozok/folt_szamlalo.py:428–446`).

**3–4. Határ, bemenet és tanú.** Az összes Thayer-szakasz görög tokenje kapjon forráshelyet, környezetet és ujjlenyomatot. NFC-egységesítés után az ékezet nélküli keresőkulcs csak jelöltkeresésre szolgáljon. TAGNT, változatai, LXX, LSJ és Macula tanúihoz pontos forráshely és szöveg kell; eltérő versszámozás külön megfeleltetéssel kezelendő (`E_gorog_alakok.md:332–341`).

Pontos idézetkörnyezetben az eltérés gépileg kimutatható, de forrásváltozat vagy tudatos idézetválasztás eldöntetlen maradhat. Ragozott rokon alak csak alaktani kapcsolatot támogasson, ne igazolja automatikusan a javítandó alak teljes írásképét: a közölt tanúk között több ilyen eltérés van (`E_gorog_alakok.md:6–11`). A tanúforrások darabszáma önmagában ne számítson független bizonyításnak.

**5–6. Mérce és téves jelzés.** Hibás/javított pár: G5351 sz2 ἔθη→ἤθη, valamint ἐφθειρα→ἔφθειρα; ezek közölt javítások, nem saját ítéletek (`E_gorog_alakok.md:5–6`). Az előbbi miatt a létező szavak idézetkörnyezetét is vizsgálni kell. Élesítés előtt teljesadat-lefedés, pontos és rokonalakos tanúk külön pontossága, tulajdonnevek, töredékek, végződések és ékezetes szócserék elmulasztása mérendő (`E_gorog_alakok.md:330–331`). Nem támogatott eset: eldöntetlen, automatikus csere nélkül. A téves jelzést környezethez kötött ítélet rendezze; ugyanaz az alak más szakaszban ne örökölje vakon.

**7–9. Fájl, ráfordítás, kérdés.** A `folt_szamlalo.py` és `adatmero.py` bővüljön; a meglévő ítélettábla szigorú mezőellenőrzése legyen minta (`eszkozok/folt_szamlalo.py:351–378`). Új görög ítélettábla indokolt az eltérő állapotok miatt. **Nagy**, főleg a tanúillesztésért. **K4:** milyen tanú- és emberi ellenőrzés legyen elegendő a „hiba” állapothoz?

## 5. Sorrend és összesítés

**1–4. Cél, szabály, határ, tanú.** Mindent a két lap kiadása utánra ütemeznék. Első csomag az 1. lépés változásnyoma; második a teljes lapjegyzékes mérés; harmadik a javítóréteg új leleteinek megállítása, majd típusonkénti felszámolás. A görög jelöltkeresés ezalatt külön előkészíthető, de közös `adatmero.py` vagy `folt_szamlalo.py` módosítást sorosan kell integrálni. A függés alapja a meglévő különbség: a javítósor-kapu kötést ellenőriz, a mérési kapu a számláló minőségét (`eszkozok/folt_kapu.py:9–28`; `eszkozok/szamlalo_pontossag.py:20–31`).

**5–6. Mérce és hibakezelés.** Csomag csak teljes bemenetjegyzékkel, ismert hibás/jó párral és külön kimutatott eldöntetlenekkel lépjen tovább. Kezdő mércepár az 1Kir 14:15–16 és 1Kir 13:34; kész, teljes rendszerre jó példa nincs a kivonatban (`eszkozok/ki16_szamlalo/adat.py:13–24`). Sikertelen mérésnél az adott új rész maradjon nyitott; meglévő kapu ne lazuljon.

**7–9. Fájl, ráfordítás, kérdés.** A legkisebb, várhatóan legtöbbet védő első lépés az indoklás-változások nyomkapuja: nem igényel általános nyelvi igazságvizsgálót. **Közepes** első csomag; a teljes program **nagy**. Nem építenék általános prózaigazság-kaput, ékezethiányból automatikus javítót vagy bizonyíték nélküli `teljes` átminősítést (`eszkozok/szoveg_csere.py:29–30`; `E_gorog_alakok.md:330`; `adat/SEMA.md:3082–3092`). Minden új TSV-olvasás `rstrip('\r\n').split('\t')` alapú legyen, mezőszám- és kulcsellenőrzéssel, `csv` nélkül (`eszkozok/szoveg_csere.py:189–204`). **K5:** elfogadható-e ez a kiadás utáni csomagsorrend?

### A szerkesztő nyitott kérdései

- **K1:** hol a korábbi teljes ellenőrzési jegyzék?
- **K2:** mely jegyzék határozza meg a kötelezően generálandó lapokat?
- **K3:** kik és milyen lejárattal viszik a régi javítóréteg-tartozásokat?
- **K4:** milyen bizonyítás kell a görög jelölt hibává minősítéséhez?
- **K5:** elfogadható-e a javasolt kiadás utáni sorrend?

### Amit nem tudtam eldönteni

- A 412 tétel teljes ítéletlistája és a húsz hiba teljes felosztása nincs közölve; a tizenegy PR-javításból nem rekonstruálható (`D_indoklasok.md:15–27`, `:60–70`).
- A mai `adatmero.py` megvalósítása nincs a kódkivonatban; a C korlátozott KI16-részleteket közöl, ezért a mai átkötéseket az A nyilvántartási állításaiként kezeltem (`C_szamlalok.md:4`; `adat/hibaokok.tsv:44–50`).
- Az L12 aktuális futtathatóságát és értékét nem lehet igazolni: a kivonat megszűnt javítótábla olvasását és újraméretlen 16-ot jelez (`adat/hibaokok.tsv:47`).
- A görög tanúk teljes sémája, változatkezelése és függetlensége nincs bemutatva; ezek nélkül automatikus döntési arány nem ígérhető (`E_gorog_alakok.md:332–341`).
- A „már átnézett” nem azonos a „hibátlan” állapottal: az ellenőrzött hibás és eldöntetlen tételeket is meg kell őrizni saját eredményükkel (`D_indoklasok.md:64–70`).