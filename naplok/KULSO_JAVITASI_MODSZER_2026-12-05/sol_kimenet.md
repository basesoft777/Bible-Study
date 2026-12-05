<!-- proveniencia: scope=a generátor javítási módszere, vak + bírálat | forras=OpenRouter openai/gpt-6-sol (kért: openai/gpt-6-sol), provider=OpenAI / OpenAI | ts=2026-12-05T21-19-06 -->
# 1. Független vélemény (a Fable-javaslat nélkül)

Javaslom, hogy a Z16-ot csak a jelenlegi kapuk és a független ellenőrzés sikeres lefutása után fogadjátok be, majd a mondatonkénti javítás helyett a generált lapok teljes, forráskulcshoz kötött leltárából vezérelt hibafajta-javításra váltsatok.

| Rang | Miért kerül elő újabb hiba? | Minősítés |
|---|---|---|
| 1. | **Nincs teljes, a kész laphoz és a forrás-sablonhoz egyszerre kötött leltár.** A 143 tétel észrevett hibák listája volt, a fajta-térkép pedig nem őrzi meg a sablonkulcsot és a paramétereket. | **Gyökérok** [T: a leltár és a térkép korlátai; K: a gyökérok megjelölése] |
| 2. | A sablonmondatot soronként javítjátok, de a jelentése a lapbeli helyétől és adataitól függ. A 33 új mondatból 12 hibásnak bizonyult a lapon. | [T: eredmény; K: általánosított ok] |
| 3. | A „csak a javítottakat” átolvasás nem méri a teljes lapot: régi hibafajták és a HAMART-001 56 Strong-számos cellája is kívül maradhatnak. | [T: az átolvasás módja és a talált esetek] |
| 4. | A kapuk főként az ismert mintákra és kijelölt laprészekre terjednek ki; nem tudnak minden értelmi ellentmondást felismerni. | [T: a kapuk leírt hatóköre; K: következmény] |

**1. Miért talál minden kör új hibát?** Nem bizonyíték arra, hogy minden javítás új hibát gyárt. A mérés tárgya változik: először az ismert tételek, aztán az új vagy módosított mondatok, végül néhány kész lapbeli előfordulás látszik. [T] A Z15 után 50 tétel még élt, és a Z16 átolvasása a mondatlistán nem látható hibákat talált. [K] Az első helyen ezért a *lefedettség és a visszakövethetőség hiánya* áll; a többi ok ezt erősíti. Az „egy mondat jó” nem ugyanaz az állítás, mint hogy „minden előfordulása jó a három lapon”.

**2. Mi a jobb módszer?** Az előd iránya jó, de az „egyszeri teljes leltár → javítás → egy átolvasás” önmagában túl törékeny. [K] A leltárt a generátor tartós kimenetévé és a kapuk bemenetévé tenném:

1. **Eredetnapló:** minden generált szövegtartományhoz lapazonosító, hely, fajta, sablonkulcs és a releváns paraméterek. A nem megjelenő kulcsokat és a szöveg nélküli tartományokat is külön jelezze. Így egy hiba visszavezethető a közös okára. [K]
2. **Első teljes, helyben végzett átolvasás:** a három lap valamennyi generált mondat-előfordulását nézzétek át, ne csak a 112 ismert tételt vagy a 154 elemű mondatlistát. A repóban vezetett munkalista különítse el a forrásadat-, sablon-, modul- és lapközi kontextushibát; minden tételnél legyen előfordulás, javítási gazda és ellenőrzési mód. [K]
3. **Hibafajtánként javítás és kapu:** egy gazda írja a közös fájlokat; egy hibafajtát több érintett kulcson és lapon ellenőrizzen. A mondatkezdő számot, hibás névelőmintát, Strong-számot a szó neve helyett és az ismétlést közös, **egész lapot** néző ellenőrző keresse, beleértve a ma kihagyott részeket is, ahol a szabály értelmes. A kapu mutasson pontos helyet és eredetkulcsot. [K]
4. **Kontextusfüggő sablonok szűkítése:** ahol ugyanaz a mondat egyik helyen igaz, másutt nem, ott ne általánosabb mondattal próbálkozzatok; legyen feltételes, szűkebb sablon vagy maradjon el az állítás. [K]
5. **Aranyminta és független zárás:** néhány ember által jóváhagyott, pontosan körülhatárolt laprész védje a kívánt megfogalmazást; ne a hibás régi lap legyen az „arany”. Ezután teljes lapolvasás és a jelenlegi, független visszaesés-mérés kell. Egy tesztelt mintalap nem helyettesíti a három lap kiadási minimumát. [K]

Az automatizálás a mechanikus hibák előfordulásait tudja jól felsorolni; a „minden sorára érvényes” típusú hamis állítást továbbra is embernek kell a helyén megítélnie. [K]

**3. Sorrend és ár.** A Z16-ot **nem tartanám vissza pusztán a leltár elkészültéig**, ha a folyamatban lévő javítás tesztje, háromlapos generálása, független ellenőrzése és visszaesés-kapuja sikeres. [K] Sikertelen kapunál álljon meg; a befogadás önmagában nem jelenti, hogy a lapok kiadhatók. A Strong-számos cellák és az egész lapos ellenőrzés ne vesszen el a következő munkalistából.

Becslésem a Z16 lezárásán **felül**: eredetnapló és ellenőrző-alap **4–6 session-óra**; teljes leltár és munkalista **5–8**; hibafajta-javítások és kapuk **6–10**; teljes átolvasás, záró mérés, esetleges korrekció **4–6**. Összesen **19–30 session-óra**, a leírt 1–3 órás gazdacserékkel nagyjából **9–18 session**, és **3–5 tervezett újragenerálási kör**. [K: becslés, nem repó alapján mért vállalás] Egy kör a megadott tesztsorral együtt körülbelül 50 perc gépidő [T], tehát az egyetlen VPS-futóhely önmagában mintegy 2,5–4 óra soros gépidőt jelent. A Z16 hátralévő lezárása ettől külön tétel; annak óraszáma a közölt adatokból nem becsülhető megbízhatóan.

A szerkesztő először a **teljes leltár után** látja, mekkora a kiadást akadályozó feladat; kiadható három lapot csak a hibafajta-javítások utáni teljes olvasás és záró mérés sikerével ígérnék. [K] A fő kockázat a leltár vártnál nagyobb terjedelme és az, hogy az új eredetnapló vagy az általános kapuk kezdetben zajosak; ezért kell az első három lapon kipróbálni őket, nem rögtön általános nyelvi igazságként kezelni.

**4. Miért nem így az elejétől?** [K] A kezdeti munka természetes egysége a látható hibatétel és a sablonsor volt, miközben a generátor nem őrizte meg a kész mondat sablonkulcsát; a gyors javítás így olcsóbbnak látszott a visszakövethetőség kiépítésénél. Az ANTROP-001 előtt tegyétek kötelezővé az eredetnaplót, a teljes mondatfajta-leltárt és az egész lapos kaput: ezek hiányában ne induljon újabb „csak a talált mondatok” javítókör. [K]

**5. Kész eszköz?** A Hunspell magyar szótár és egy magyar támogatású LanguageTool-telepítés segíthet az elírások és egyes nyelvi minták szűrésében; a tényleges lefedettséget és téves riasztásokat a lapokon kell kipróbálni. [K] Claude Code skill vagy alágens hasznos lehet a leltár készítésének és a független átolvasásnak a szervezésére, de önmagában nem nyelvi kapu. A projekt saját, eredetkulcsot is jelentő ellenőrzőjét egyik sem váltja ki, különösen nem a bibliai állítások helyességénél. [K]

# 2. A Fable-javaslat bírálata

**1. Amivel egyetértek.** [T: a megadott adatok szerint] A kész lapon látható mondatból ma nem követhető vissza a sablonkulcs és a paraméter; a Z16-ban pedig a mondatlistán megfelelőnek látszó szövegek a helyükön hibásnak bizonyultak. [K] Ez erős érv amellett, hogy a javítás egysége ne az észrevett hibatétel, hanem a **kulcs × paraméterosztály × lapbeli előfordulás** legyen. Jó a Fable-javaslat kulcsnyoma, a gépi leltár, a hibafajtánkénti kapu és a kész lapon végzett független olvasás. Különösen hasznos kiegészítés a lapgenerálás nélküli határérték-próba *ott, ahol a sablon biztonságosan kirajzolható*.

**2. Ahol téved vagy gyenge.**

- **„Ami egyszer rendben volt, azt többé nem kell olvasni” – ezt elvetném.** [K] Egy közös sablon, paraméterképzés vagy szomszédos bekezdés későbbi változása érvénytelenítheti a korábbi jóváhagyást. A jóváhagyás verzióhoz és környezethez kötött legyen; változás után az érintett előfordulásokat újra kell ellenőrizni. A végén továbbra is szükséges teljes lapolvasás.
- **A határérték-próba ára és hatása túl biztosan szerepel.** [T] A leírás szerint 1060 sablonkulcs van. [K] Nem tudjuk, mindegyik önállóan kirajzolható-e, mely paraméterek érvényesek együtt, vagy a számjegyes kezdet valóban ugyanabban a lapbeli környezetben jelenik-e meg. A „másodpercek” és a felsorolt hibák biztos megelőzése ezért nem igazolt; ez célzott kiegészítő teszt, nem a lapgenerálás helyettesítője.
- **A kapu és a tényállítás közti határ elmosódik.** [K] A „minden” vagy „jelentős rész” feltételesítése jó, ha az állítás teljes jelentése számítható. Nem minden ilyen mondat redukálható egy számláló küszöbére; ahol nem, ott szűkebb megfogalmazás vagy emberi tartalmi döntés kell.
- **A Z16 befogadását túl határozottan mondja ki.** [T] Az idézett zöld tesztek egy korábbi átadó állapotát írják le; a 9. gazda javítása utáni eredmény a válaszból nem ismert. [K] A befogadás feltétele a *végleges commiton* lefutott kapu és független ellenőrzés, nem pusztán az, hogy az ág közös fájlokat foglal.
- **A 15–21 session-óra, 6–7 session és 2–3 naptári nap optimista, nem megalapozott vállalás.** [K] Különösen a teljes háromlapos első olvasás, az eredetnyom helyességének ellenőrzése és az új leletek száma bizonytalan. A saját táblájában egy 3–4 órás lépést egy sessionre tesz, miközben a megadott csereütem jellemzően 1–3 óra. A „33-ból 12 hibás, tehát akár száz fölött” nem megbízható kivetítés: ez nem véletlen minta.

**3. Ami hiányzik.** [K] Az eredetnaplónak nem elég a sablonhívást feljegyeznie: a **végleges kimenetbeli szövegtartományhoz** kell kapcsolódnia, és kezelnie kell az elmaradó, felülírt vagy utólag átalakított szöveget. Különben éppen a keresett kulcs–lap megfeleltetés marad hibás. Kell továbbá szabály az átolvasási státusz érvényességére: mely kód-, adat-, sablon- vagy környezetváltozás nyitja újra az ügyet. A „más motívumokon figyelmeztetés” helyes óvatosság, de nem bizonyítja a három kiadási lap hibamentességét.

Az „arany” mintalap teljes elutasításával sem értek egyet. [T] A közölt válasz szerint már van ISTENTISZT-alapú referencia. [K] A hibás régi lap szövegegyezését valóban nem szabad normává emelni; ettől még néhány **külön jóváhagyott, pontosan körülhatárolt** mintarész hasznos lehet a kívánt kimenet regressziós védelmére.

**4. Melyik javaslat jobb?** [K] A Fable terve technikailag konkrétabb az enyémnél a paraméterosztályok és a gyors előpróbák terén; ezeket átvenném. Az én korábbi javaslatom óvatosabb a munkaárban, és jobb kiadási biztosíték a teljes záró lapolvasás, valamint a jóváhagyott minták megtartása miatt. A legjobb módszer a kettő együtt: tartós, végleges szöveghez kötött eredetnyom; teljes első leltár; célzott gyors próbák és osztálykapuk; változásra érvényét vesztő olvasási jóváhagyás; végül független teljes lapolvasás és visszaesés-mérés. [K] Ezt nem ígérném biztosan 2–3 nap alatt.

**5. Végső ajánlásom:** A Z16-ot csak a végleges állapot sikeres független ellenőrzése után fogadjátok be, majd a generátort visszakövethető előfordulás-leltárból, hibafajta-kapukkal és változás után megismételt, teljes lapos ellenőrzéssel javítsátok.
