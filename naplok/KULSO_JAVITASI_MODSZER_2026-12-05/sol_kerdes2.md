<!-- proveniencia: scope=miért bonyolult, rossz technológia-e a generátor | forras=OpenRouter openai/gpt-6-sol (kért: openai/gpt-6-sol), provider=OpenAI | ts=2026-12-05T21-27-05 -->
# Kérdés: miért ilyen bonyolult, és rossz választás volt-e a generátor

Az adatból generált lexikonlap jó döntés volt, de a sok számból összerakott prózamondat és a régi lap betű szerinti visszaadása mint elsődleges cél rossz megvalósítási döntésnek bizonyult.

**1. Miért nehéz javítani?**  
**Tény:** A lap adatot, kézzel írt értelmezést és sok generált összekötő mondatot egyesít. Az új rendszer 127 modulból és egy 1060 soros sablontáblából áll. A próbán 112 generátorhibát azonosítottatok; javítás után 50 maradt. A 33 új sablonmondatból 12 csak a kész lapon, szövegkörnyezetben bizonyult hibásnak.

**Következtetés:** A nehézség egy része elkerülhetetlen: a kereszthivatkozásoknak pontosnak kell lenniük, a magyar mondatnak pedig a szám, a kivétel és a környező bekezdés mellett is helyesnek kell maradnia. De a költség jelentős része választás következménye. A rendszer nemcsak adatot rendez, hanem nagy mennyiségű természetes nyelvet is szerkeszt; ehhez a sablonlista önmagában nem megfelelő ellenőrzési felület. A kilenc egymást váltó session tovább növeli a visszaesések esélyét. A 127 modul önmagában nem bizonyít rossz architektúrát; az a baj, hogy a javítás hatását eddig nem lehetett megbízhatóan végigkövetni a forrástól a lapon olvasható mondatig.

**2. Mi lett volna jobb?**  
**Következtetés:** Az alapelvet tartsátok meg: a kanonikus hivatkozás és számszerű tény adat, a kiadott lap ezekből épül, a generált fájlt senki nem szerkeszti kézzel. Ez védi legjobban a későbbi sok motívum következetességét.

Viszont a gép kevesebb prózát írjon. A számokat, kivételeket és besorolásokat lehetőleg táblák, címkék és rövid, szigorúan körülhatárolt tényállítások közöljék. Ahol valóban összekötő vagy értelmező próza kell, azt az adatból ellenőrzött tények alapján ember és AI írja a kézi forrásba, szerkesztői jóváhagyással. Az AI ne legyen a számszerű állítások önálló forrása.

A régi jóváhagyott lap betű szerinti reprodukálása **hasznos regressziós próba**, de rossz elsődleges tervezési cél: megőrizheti a régi megfogalmazások kényszereit akkor is, amikor más motívumhoz más mondat kell. Egy másik sablonmotor önmagában nem oldaná meg ezt; a gond a generált mondatok mennyisége és ellenőrzési módja, nem elsősorban a sablonszintaxis.

**3. Most váltani vagy javítani?**  
**Tény:** A most elfogadott, mondatfajtánkénti javítás becslése 15–30 session-óra. A lap újragenerálása tesztekkel körülbelül 50 perc gépidő.

**Következtetés:** Most **nem váltanék teljes generátort**. Előbb végigvinném a mai tervet: minden kiadott mondathoz forrás- és mondatfajta-azonosító, teljes leltár, helyén történő egyszeri átolvasás, majd a megtalált hibafajtákra automatikus kapu. A három kiadásra szánt lapot egyaránt ellenőrizni kell; az egyetlen régi lap betű szerinti egyezése nem elégséges elfogadási feltétel.

Ezzel párhuzamosan **kis irányváltást** tennék: az ismétlődően hibás, pusztán számokat felmondó mondatfajtákat táblára vagy rövid ténycímkére cserélném. Ez nem generátorcserét, hanem a generátor feladatának szűkítését jelenti.

A váltás munkájára az adatokból nem adható hiteles pontos becslés. Tervezési nagyságrendként a három lap prózájának átrendezése és ellenőrzése **20–50 session-óra**, a generált mondatrendszer szélesebb kiváltása és regressziós próbái **40–100+ session-óra** lehetnek; ezeket nem szabad kész tényként kezelni. Akkor vállalnám ezt a költséget, ha a mostani kör után is ugyanazok a mondatfajták hibásodnak meg, vagy a következő motívumokhoz ismét sok egyedi sablon kell. Akkor már nem javítási elmaradásról, hanem a választott szövegelőállítási módszer korlátjáról beszélünk.
