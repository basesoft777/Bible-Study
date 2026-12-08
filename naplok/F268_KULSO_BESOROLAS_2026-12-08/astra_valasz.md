<!-- proveniencia: scope=a 134 kártya olvasói-út besorolása, vak | forras=OpenRouter openai/gpt-6.2-astra (kért: openai/gpt-6.2-astra), provider=OpenAI | költség=0.336204 USD | tokenek=8273+6337 | ts=2026-12-08T16-48-42 -->
**1. Besorolás.** A tételes ítélet a TSV-ben van. A kártya helyét és az adatának hasznát külön kezeltem: a lexikoncikk nem része az olvasónak, de a kivonata válasz a vers mellett is. Fordítva: attól, hogy egy szöveg a bibliaválasztóban elérhető, még nem válaszol a szavankénti megfelelés kérdésére. Az „igen” nem jelent alapértelmezett megjelenítést. A görög Strong-glosszát teljes egészében magyarnak vettem; külső összehasonlítás nélkül egyik kártyánál sem állítok piaci kizárólagosságot.

**2. Hiányok — nyolc olvasói kérdés.**

- **1.3:** „Mi történik ebben a fejezetben, és hol kezdődik a következő egység?” — nincs fejezetkalauz.
- **1.4:** „Mit jelent ez a régies magyar szó?” — a helyesírás korszerűsítése nem szómagyarázat.
- **1.7:** „Hogyan másolhatom ki ezt a verset a pontos igehellyel és kiadásjelöléssel?” — a vers szövege önmagában kevés.
- **2.16 / 5.3:** „E magyar szó mögött hol áll ugyanaz az eredeti szó, és hol egy másik?” — van párosítási adat, de nincs leírt, magyar szó felől csoportosító találatnézet.
- **2.15:** „Láthatom együtt egy szó összes helyét a helyi alakkal, Károli-párral és LXX-megfelelővel?” — a részadatokból nem áll össze ilyen leírású kártya.
- **5.5:** „Melyik motívumot találom meg ezzel a keresőszóval?” — a versnél megjelenő motívumjel nem motívumkereső.
- **5.6:** „Mely versekben áll együtt az általam megadott két eredeti szó?” — a gyakori párok statisztikája nem helylista tetszőleges párhoz.
- **6.1 / 6.2:** „Net nélkül a szövegen kívül pontosan mely szóadatokat nyithatom meg?” — ezt letöltési vagy elérhetőségi információ válaszolná meg, nem a szótár tartalomleírása.

**3. A tíz legtöbbet hozzáadó kártya**, a Károli-alapszöveget adottnak véve:

1. `vers.jelentespont` — Nemcsak helyi jelentést ad, hanem megkülönbözteti a szótárral igazolt értelmezést a közelítőtől.
2. `vers.par` — Láthatóvá teszi, melyik konkrét magyar szóra vonatkozik az eredeti szó elemzése.
3. `szo.bdb_apparatus` — A rövid héber glosszát ellenőrizhetővé teszi a teljes magyar szócikkben.
4. `szo.magyar_gorog` — A görög szónál ugyanígy megmutatja a helyi értelmezés viszonyát a többi jelentéshez.
5. `szo.karoli_alakok` — Megmutatja, hogy a helyben olvasott fordítás mennyire jellemző más előfordulásokban.
6. `vers.kh` — Megőrzi a Károli saját hivatkozási rétegét a külső gyűjteményektől elkülönítve.
7. `vers.macula_gorog` — A két teljes vers egymás mellé tétele helyett a vizsgált héber szóhoz illeszti a görög megfelelőt.
8. `vers.valtozat` — Segít elválasztani a fordítási különbséget az eltérő görög olvasattól.
9. `vers.nyelvtani` — Ott is értelmes magyarázatot ad, ahol egy szótári jelentés feltüntetése félrevezető lenne.
10. `lex.kivonat` — Az olvasó még a vers mellett eldöntheti, érdemes-e átlépnie a motívumcikkre.

```tsv
kartya	kell	utak	indok
biblia.kjv	igen	1.9	A folyamatos KJV-szöveg a kérdés első felére válaszol; a szóillesztést a vers.kjv adja.
biblia.lxx	nem		A megadott út a görög fordítói megoldást kérdezi; ehhez a vershez illesztett LXX-adat jobb a külön szövegoszlopnál.
biblia.modern	nem		A modern helyesírás nem oldja fel a régies szó jelentését; az alapszöveget másik kártya adja.
biblia.tagnt	nem		A vers görög szórendjét az eredeti szavak versnézetében érdemes megmutatni; külön görög fejezetolvasási kérdés nincs.
biblia.tahot	nem		A héber vers szórendjét a vers.heber_csempe átírással együtt adja.
kereses.frazis	igen	5.2	A több szóból álló magyar kifejezésre keresés nem azonos az egyes szavak találatainak felsorolásával.
kereses.heber	igen	5.4	Héber kifejezésből indul, és a találatot a Károli szavával együtt mutatja.
kereses.strong	igen	5.4;2.7	Az eredeti szó azonosítójából helylistát ad, így kiegészíti a puszta gyakoriságot.
kereses.szo	igen	5.2	A magyar szó ragozott alakjait együtt keresi, amit a kifejezéskeresés nem helyettesít.
lex.1	nem		A cikk szakasza a céloldalon marad; a 4.5-höz átjáró kell, nem a szakasz másolata.
lex.10	nem		Lexikonoldali szakasz; külön olvasói funkció nincs megadva.
lex.11	nem		Lexikonoldali szakasz; külön olvasói funkció nincs megadva.
lex.12	nem		Lexikonoldali szakasz; külön olvasói funkció nincs megadva.
lex.1_1	nem		A számozás nem indokolja a lexikon-alszakasz átemelését az olvasóba.
lex.1_2	nem		A számozás nem indokolja a lexikon-alszakasz átemelését az olvasóba.
lex.1_3	nem		A számozás nem indokolja a lexikon-alszakasz átemelését az olvasóba.
lex.1_4	nem		A számozás nem indokolja a lexikon-alszakasz átemelését az olvasóba.
lex.1_5	nem		A számozás nem indokolja a lexikon-alszakasz átemelését az olvasóba.
lex.2	nem		Lexikonoldali szakasz; külön olvasói funkció nincs megadva.
lex.2_1	nem		Lexikonoldali alszakasz; külön olvasói funkció nincs megadva.
lex.3	nem		Lexikonoldali szakasz; külön olvasói funkció nincs megadva.
lex.4	nem		A teljes szakasz átemelésére nincs kérdés; az azonosított kiejtésadat külön tétel.
lex.4_1	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.4_10	igen	2.4	A magyaros kiejtés adataként kell a kiejtéskártya mögé, nem második látható panelként.
lex.4_11	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.4_12	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.4_13	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.4_14	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.4_2	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.4_3	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.4_4	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.4_5	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.4_6	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.4_7	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.4_8	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.4_9	nem		Az alszakaszhoz nincs megadva olvasóban felhasználandó adat.
lex.5	nem		Lexikonoldali szakasz; külön olvasói funkció nincs megadva.
lex.6	nem		Lexikonoldali szakasz; külön olvasói funkció nincs megadva.
lex.6_minosites	nem		A lexikonbeli minősítéshez nincs megadva külön versnézeti feladat.
lex.7	nem		Lexikonoldali szakasz; külön olvasói funkció nincs megadva.
lex.7_alatamasztas	nem		A cikk alátámasztása a lexikonlapé; nincs leírva belőle átemelendő verskapcsolati indok.
lex.8	nem		Lexikonoldali szakasz; külön olvasói funkció nincs megadva.
lex.9	nem		Lexikonoldali szakasz; külön olvasói funkció nincs megadva.
lex.egyszeru_kolofon	nem		A lexikonlap készítésének adata nem a bibliai idézet kiadásjelölése.
lex.jelmagyarazat	nem		A céloldal jelöléseit a céloldalon kell feloldani.
lex.kivonat	igen	4.2	A név és a nyitómondat a vers mellett is elférő válasz arra, mi a motívum.
lex.kolofon	nem		A lexikonlap kiadási adata a lexikonlaphoz tartozik.
lex.miert_fontos	nem		A lelet részletes értékelése a cikké; a rövid azonosítást a kivonat elvégzi.
lex.tartalom	nem		A cikken belüli navigációra csak a lexikonba való átlépés után van szükség.
szo.bdb_angol	igen	2.11	A magyar BDB-fordítás az eredeti szövegen ellenőrizhető; R3-ban „angol eredeti” jelöléssel kell.
szo.bdb_apparatus	igen	2.9;2.2	A teljes magyar héber szócikkben kiemeli a helyben érvényes pontot; a rövid panel mögötti forrásként is hasznos.
szo.ebben	igen	2.1;2.2;2.5	A helyi alakot és glosszát a tényleges Károli-szóhoz köti; a glosszát nem szabad igazolt jelentéspontként feltüntetni.
szo.elofordulas	igen	2.7	A héber szó gyakoriságát és könyvek szerinti kiterjedését egy számösszegzésben adja.
szo.elofordulas@g	igen	2.7	A görög szó gyakoriságát és könyvek szerinti kiterjedését összegzi.
szo.heber_hatter	igen	2.8	A görög szó felől mutatja a héber hátteret, amihez a fordított irányú lista nem elég.
szo.karoli_alakok	igen	2.6	A héber szó különféle Károli-fordításait gyakorisággal együtt mutatja.
szo.karoli_alakok@g	igen	2.6	A görög szó magyar fordítási változatait és a megfeleltetés pontosságát mutatja.
szo.kiejtes	igen	2.4	A magyar olvasónak közvetlenül használható kiejtést ad, nem csupán eredeti írásképet.
szo.lsj	igen	2.13;2.11	A Biblián kívüli görög szóhasználathoz más korpuszt nyit meg; „angol eredeti” jelölést igényel.
szo.lxx_bridge	igen	2.8	A héber szóból induló olvasó itt látja a Septuaginta görög megfelelőit.
szo.magyar_gorog	igen	2.9;2.2	A teljes magyar Thayer-cikkben megjelöli a versre alkalmazott pontot, amelyre a rövid panel visszautalhat.
szo.mcged	nem		A rövid jelentéshez van magyar Strong-glossza; külön Mounce-összevetést nem kér egyik út sem.
szo.nyelvtani	igen	3.4	Elkülönítési adatként kell ahhoz, hogy a nyelvtani szóhoz jelentéspont helyett szerepmagyarázat társulhasson.
szo.oshl	nem		A puszta TWOT- és BDB-azonosító nem válasz; nélkülözhetetlen kapcsolókulcs-szerepe nincs megadva.
szo.oshl_csalad	igen	2.12	Magyar glosszával nevezi meg a gyökrokonokat; a gyökrokonság nem feltétlenül jelentésrokonság.
szo.rokon_nyelvek	igen	2.14	A keresett sémi nyelvi párhuzamokat közvetlenül a héber szóhoz rendeli.
szo.sdbh	igen	2.12;2.11	A héber jelentésmezőt azonosítja; az eredeti angol tartalmat annak kell jelölni.
szo.sdgnt	igen	2.12	A görög szó jelentésmezőjét adja, amit az egyszerű magyar glossza nem pótol.
szo.sece_g	kérdéses	2.11	A görög Strong-glossza teljesen magyar; az angol rövid cikknek akkor van külön helye, ha annak ellenőrizhető eredetije.
szo.sece_h	kérdéses	2.11	Az angol Strong-cikk forrásellenőrzést szolgálhat; rövid jelentésként a magyar kártya jobb.
szo.szotar	igen	2.1;2.3	A héber szótári szót magyar alapjelentéssel azonosítja, helyi értelmezés állítása nélkül.
szo.szotar@g	igen	2.1;2.3	A görög szótári szóhoz teljes körűen magyar Strong-glossza tartozik.
szo.tbesg	nem		A rövid görög szótári választ a magyar Strong-glossza adja; más önálló feladat nincs megadva.
szo.tbesh	kérdéses	2.9;2.11	A bővítés többlete a magyar teljes szócikkhez képest és a helyi jelentésponttal való kapcsolata nem ismert.
szo.thayer	igen	2.11	A magyar Thayer-cikkhez az eredeti angol ellenőrző szöveget adja, ennek megfelelő jelöléssel.
szo.tw_g	nem		Angol fordítói fogalomsegédlet, nem a görög szó helyi jelentésének vagy szótári pontjának magyar magyarázata.
szo.tw_h	nem		Angol fordítói fogalomsegédlet, nem a héber szó helyi jelentésének vagy szótári pontjának magyar magyarázata.
szo.ubs_dbh	kérdéses	2.9;2.11	Ha a helyi UBS-jelentés visszakereshető teljes forrása, lehet önálló szerepe; a kötés és a nyelv nincs megadva.
szo.ubs_dntg	kérdéses	2.9;2.11	Akkor ad többet a magyar Thayernél, ha a görög előfordulás UBS-értelmezését ellenőrizhetővé teszi.
szo.usz	igen	2.7	Az újszövetségi előfordulásokat versszövegükkel együtt lehet áttekinteni, nem csak megszámolni.
szoveg.karoli	igen	1.1	A folyamatos fejezetolvasás alapja; az offline hozzáférés ebből még nem következik.
szoveg.par	igen	2.1	A konkrét magyar szóból egy koppintással a hozzá tartozó szópanelbe vezető adatkapcsolat.
t.bdb_aranyminta	nem		Fordítási minőségellenőrzéshez kell, nem egy adott szó olvasói értelmezéséhez.
t.bdb_forras_javitas	kérdéses	2.9	Ha megjelenítéskor alkalmazott javítóadat, kell a BDB mögé; ha a javítás már beépült, csak munkatábla.
t.bdb_igehely_javitas	kérdéses	2.10	A pontos idézethelyhez kellhet háttéradatként; nem világos, hogy aktív korrekció vagy elvégzett javítások jegyzéke.
t.bdb_jp_sefaria	kérdéses	2.10	Csak akkor kell háttérkulcsként, ha ezen múlik az idézett hely feloldása; önmagában nem Károli-megfelelő.
t.bdb_karoli	igen	2.10	A BDB idézett alakját a tényleges Károli-szóhoz kapcsoló adat a szótári idézet megjelenítéséhez kell.
t.frazis_pozicio	igen	3.2	A kiemelés mögötti szóhelyadat teszi láthatóvá, pontosan mely szavak alkotják a párt.
t.igehely_tartomany	igen	5.1	Az igehelykereső háttéradata a tartományként megadott hivatkozások feloldásához.
t.jeloltek	nem		A vizsgálat és kizárás döntésnaplója szerkesztői adat, nem a megállapított kapcsolatok olvasói indoka.
t.karoli_strong_kivonat	nem		A mintakivonat nem teljes párosítási forrás; a tényleges olvasói párt másik kártya adja.
t.karoli_variancia	igen	2.6	A könyvenkénti fordítási változatosság hasznos bontás a Károli-alakok mögött, nem külön alapnézeti blokk.
t.kiejtes_heber_kivetelek	igen	2.4	A szabályostól eltérő héber kiejtésekhez szükséges háttéradat.
t.lexikon_hivatkozasok	nem		A motívumcikk szótári hivatkozásai nem azonosak a szótár által idézett bibliai helyekkel.
t.motivum_kapcsolatok	nem		Motívumok közti kapcsolatot tárol, a 4.3 viszont ugyanazon motívum igehelyeit kérdezi.
t.strong_parok	kérdéses	5.6	A gyakori együttállás keresési javaslat lehet, de nem derül ki, hogy a kiválasztott pár versei is feloldhatók-e belőle.
t.tematikus_sajat_szo	kérdéses	4.3	A hely saját szava alátámaszthatja a kapcsolatot, de nem derül ki, van-e mellé olvasható indok.
t.thayer_aranyminta	nem		A fordítás minőségmintája ellenőrzési eszköz, nem előforduláshoz rendelt szómagyarázat.
t.visszhang_megfelelok	kérdéses	3.5	Magyar magyarázata hasznos lehet, de nem ismert, ad-e az LXX-döntésen túl e kérdésre vonatkozó adatot.
t.visszhang_tanuk	nem		Az ókori recepció külön kérdés volna; a megadott utak nem kérdezik, ki értelmezte a verset.
vers.atyak	nem		A patrisztikus recepció bibliográfiája nem azonos a motívumlexikon vershez kapcsolt tanulmányaival.
vers.bsb	nem		Az angol megfeleltetést kérő út kifejezetten KJV-t kér, nem egy másik angol fordítást.
vers.eredeti	igen	3.1;2.1	Az eredeti szavak versnézeti azonosítását kiejtéssel és rövid jelentéssel támogatja.
vers.glossa	nem		A középkori kommentárhoz nincs recepciótörténeti útkérdés.
vers.gorog_morf	igen	2.5;3.4	A görög szó helyi szófaját és igealakját magyarul, nem kódként közli.
vers.heber_csempe	igen	3.1	A héber verset szavakra bontva, átírással lehet követni az eredeti sorrendben.
vers.jelentespont	igen	2.2;3.3	A helyi jelentés mellett azt is jelzi, hogy idézett, egyértelmű vagy csak közelítő megfeleltetésről van szó.
vers.kapcsolat	igen	4.3	A motívumon belüli többi helyet megadja; a kapcsolatonkénti miért a leírásból nem igazolható.
vers.karoli	kérdéses	1.1;3.2	A kiemelt vers R2-beli tájékozódási pont lehet, de külön kártyaként fölösleges, ha a fejezetszöveg ott látható marad.
vers.kh	igen	1.5	A Károli saját, ellenőrzött kereszthivatkozásait elkülöníti az utólagos gyűjteményektől.
vers.kjv	igen	1.9	A KJV angol szavait Strong-azonosítóhoz kapcsolja; ezt a sima KJV-oszlop nem adja.
vers.lxx_csempe	igen	3.5	A teljes görög vers a szóillesztések olvasási környezete, különösen ott, ahol nincs egy-egy megfelelés.
vers.lxx_dontes	igen	3.5	A görög megfelelő megnevezésén túl elmagyarázza a fordítói döntés jelentőségét.
vers.lxx_par	kérdéses	3.5	A 26 szóra korlátozott együttállás statisztikai támpont, de nem bizonyítja a helyi fordítási párt.
vers.lxx_szavak	igen	3.5	Az elemzett görög szóalakokkal ellenőrizhető, hogyan fogalmaz a fordítás az adott helyen.
vers.lxx_tobblet	igen	3.5;3.7	A görög többletet megkülönbözteti a puszta számozási eltéréstől.
vers.lxx_versszam	igen	3.7	A görög hivatkozási helyet adja meg az MT- és KJV-számozás mellett.
vers.macula_gorog	igen	2.8;3.5	Versbeli héber szóhoz illeszti a görög megfelelőt, nem csak az általánosan lehetséges fordításokat sorolja.
vers.macula_morf	igen	2.5;3.4	A héber szófaj és alakkód háttéradatként kell; a kód helyett a magyar feloldás legyen látható.
vers.morf_hu	igen	2.5;3.4	A héber igealak magyar feloldása közvetlenül olvashatóvá teszi a morfológiai elemzést.
vers.motivum	igen	4.1;4.5	A vershez tartozó motívumot azonosítja; ez a megfelelő átjáró a cikkre, nem maga a cikk.
vers.nave	nem		A jórészt angol tárgyszavak nem a saját motívumokat azonosítják, és nem hagyományos vershivatkozások.
vers.nyelvtani	igen	3.4	A funkciószó versbeli szerepét magyarázza, amire a szófaj vagy egy szótári glossza nem elég.
vers.par	igen	2.1;3.2	A magyar szót a konkrét eredeti szóval és annak azonosítójával együtt mutatja.
vers.rabbinikus	nem		A rabbinikus recepció forráshelyei nem bibliai kereszthivatkozások, és nincs hozzájuk külön útkérdés.
vers.tanulmany	igen	4.4;4.5	Megnevezi a vershez tartozó lexikontanulmányt; az olvasóban az odavezető hivatkozásnak van helye.
vers.targum	nem		Az arám fordítás önálló összehasonlítási kérdés lenne, a megadott fordítói út az LXX-re irányul.
vers.tipnr	igen	1.6	A tulajdonnevek azonosításához kell; életrajzi vagy földrajzi magyarázat meglétét a névlista nem igazolja.
vers.tsk	igen	1.8	A külső kereszthivatkozás-gyűjteményt képviseli, a Károli saját utalásaitól elkülönítve.
vers.ubs	kérdéses	2.2;3.3	Előfordulási jelentést ad, de nyelve és a forrásjelölt magyar jelentésponton túli információja nem ismert.
vers.valtozat	igen	3.6	A Károli mögötti olvasat és az NA28 közti jelenléti vagy hiánykülönbséget közvetlenül jelzi.
vers.verslancok	nem		Az egyházi szerző közös idézete nem kiadói kereszthivatkozás és nem saját motívumkapcsolat.
vers.versszamozas	igen	3.7	A héber és angol versszámot megadja; a görög számozást külön LXX-adat egészíti ki.
vers.vulgata	nem		A latin fordítás összevetésére nincs útkérdés, a KJV- és LXX-kérdést nem válaszolja meg.
```
