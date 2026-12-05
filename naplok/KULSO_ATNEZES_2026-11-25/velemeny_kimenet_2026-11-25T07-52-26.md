<!-- proveniencia: scope=velemeny | forras=OpenRouter openai/gpt-6-sol (kért: openai/gpt-6-sol), provider=Azure, kód: origin/main@8ac27ef9 | ts=2026-11-25T07-52-26 -->
tetel_azonosito	mechanizmus	bizonyossag(biztos/valoszinu)	indok(1 mondat)
O1	M-BELSŐSZÓ	biztos	A belső azonosító olvasónak szánt főcímként jelenik meg.
O3	EGYÉB: központozási hiba	biztos	A hiba a mondatkezdő nagybetű és a mondatzáró írásjel hiánya, nem azonosítható a felsorolt adatbeemelési mechanizmusokkal.
O6	EGYÉB: helyi szóismétlés	biztos	Az „azonosító” ugyanazon szerkezetben ismétlődik, nem külön blokkok rakódnak egymásra.
O11	M-BELSŐSZÓ	valoszinu	Az „adatséma” belső adatkezelési szóhasználatnak tűnik az olvasói szövegben.
O12	EGYÉB: következetlen rövidítésfeloldás	biztos	Ugyanazok a rövidítések eltérő feloldást kapnak, ami nem sorolható be a megadott mechanizmusokba.
O13	EGYÉB: hiányos rövidítésjegyzék	biztos	A feloldásból használt rövidítések hiányoznak, illetve feloldásuk nincs magyarítva.
O17	M-KÉSZÍTŐI-MONDAT	biztos	A látható szöveg a lap összeállításának belső munkafolyamatát írja le.
O20	M-RÁRAKÓDÁS	biztos	A táblázat számai alatta, majd egy későbbi szakaszban ismét megjelennek.
O21	M-SABLON-ILLESZTÉS	biztos	A görög szó magyar ragot kap nyelvi igazítás nélkül.
O22	NEM_ELDÖNTHETŐ	valoszinu	Az érthetetlen mondatból nem állapítható meg, hogy hibás sablonillesztés, nyers adat vagy más szöveghiba hozta-e létre.
O25	M-RÁRAKÓDÁS	biztos	Ugyanaz az ok csoportos és egyenkénti megjelenítéssel is felkerül a lapra.
O26	EGYÉB: tautologikus megfogalmazás	biztos	A mondat ugyanazt a mennyiséget ismétli meg érdemi új állítás nélkül.
O28	EGYÉB: következetlen sorrendezés	biztos	Ugyanazon helyek három felsorolásban eltérő sorrendben állnak.
O29	EGYÉB: magyarázat nélküli skálaérték	valoszinu	A „közepes” érték értelmezéséhez hiányzik a megbízhatósági skála magyarázata.
O30	EGYÉB: csonkolt szakasz	biztos	A nyitómondatok kivágása miatt a kérdésként bevezetett rész kérdés nélkül marad.
O33	EGYÉB: számozási ütközés	biztos	A „2.1” egyszerre szolgál alcím és lábjegyzet jelölésére.
O35	M-HOZZÁRENDELÉS	biztos	A táblázat a helyeket tévesen ugyanahhoz a szótári jelentéshez köti.
O37	M-BELSŐSZÓ	valoszinu	A táblázat olvasói megnevezések helyett belsőnek látszó kódértékeket mutat.
O39	M-BELSŐSZÓ	valoszinu	A hozzárendelés belső állapotjelzése kerül a látható szövegbe.
O40	M-NYERS	valoszinu	A görög alakokkal együtt a forrásszöveg írásjelei is átkerülhettek.
O43	M-SABLON-ILLESZTÉS	valoszinu	A forrásnév zárójeles beillesztése megismétli a mondat egy részét és megbontja a szerkezetét.
O50	M-SABLON-ILLESZTÉS	valoszinu	Az „1 vers közül az első” fordulat arra utal, hogy az egyelemű esetet a sablon nem kezeli megfelelően.
O51	M-SABLON-ILLESZTÉS	biztos	A bent maradt „a(z)” és a széteső birtokos szerkezet igazítatlan sablonra utal.
O52	EGYÉB: hibás listaösszeállítás	biztos	A sorrendezés és a sor többi versének eltűnése a felsorolás összeállításának hibája.
O53	EGYÉB: ellentmondó cellatartalom	biztos	Az egyik cellában ismétlődő ok mellett egy másik oszlop eltérő okot közöl.
O55	NEM_ELDÖNTHETŐ	valoszinu	A kereszthivatkozásból vizsgált helyekről nem derül ki, hogy „minősített jelöltek” lettek-e, ezért az ellentmondás sem biztos.
O56	M-ADAT-ÁTVITEL	valoszinu	A kutatói használatra írt, önmagában nem érthető indoklás belső megjegyzésként kerülhetett ki.
O57	M-RÁRAKÓDÁS	valoszinu	A címke és az indoklás egymásra kerülése ugyanazt az állítást háromszor jeleníti meg.
O60	M-KÉSZÍTŐI-MONDAT	biztos	A mondat a megfeleltetés módszerét magyarázza az olvasói szövegben.
O61	M-RÁRAKÓDÁS	valoszinu	A két egymást követő bevezető lényegében ugyanazt a tartalmat közli.
O62	M-NYERS	valoszinu	A jelentés helyére tisztítatlan szótári, nyelvtani megjegyzés kerülhetett.
O64	EGYÉB: hibás rövidítésfeloldás	biztos	A „Sept.” téves feloldása egy mű címét másik forrássá alakítja.
O66	EGYÉB: hiányos hivatkozásjelölés	biztos	Egyes motívumhelyek kiemelése és az eltérő zsoltárszámozás jelölése elmarad.
O67	M-RÖGZÍTETT-UTALÁS	valoszinu	A mondat rögzített pontszámra utal, amely nem a megjelölt tartalom helye, bár a 4.4 pont létezése nem derül ki.
O69	EGYÉB: tartalmi ellentmondás	biztos	A két állítás ellentéteset mond arról, közli-e a lap a szócikkek szövegét.
O70	EGYÉB: tartalom nélküli pont	biztos	Az érintett pontok saját tartalom helyett címszóismétlést vagy továbbirányítást adnak.
O74	EGYÉB: következetlen névalak	biztos	Ugyanazon szavak kiejtése, jelentése vagy írásképe eltér a lap különböző helyein.
O76	EGYÉB: fogalmi összemosás	biztos	A bizonytalan értelmezést és a hiányzó hozzárendelést a szöveg nem különíti el.
O77	M-NYERS	biztos	A leírás szerint a BDB nyers tagolása miatt a jelentés meghatározottsága ellentmondásossá válik.
O79	EGYÉB: hibásan címkézett és csonka idézet	biztos	A „hivatkozás nélkül” címke alatt vers szerepel, az idézett szöveg pedig megszakad.
O82	M-HOZZÁRENDELÉS	biztos	A „tenger” jelentésű görög szót tévesen Pontusz tartomány nevéhez rendeli a táblázat.
O84	EGYÉB: hiányzó táblázattartalom	biztos	A bevezető és a belső utalás rokon nyelvi adatot ígér, de a táblázat üres.
O88	M-SABLON-ILLESZTÉS	valoszinu	A címszó olyan zárójeles mintába kerül, amely a görög alakot ismét beilleszti.
O91	EGYÉB: hiányos utalásszámlálás	valoszinu	Az egyetlen utalásról szóló állítás nem fedi a leírt további utalásokat.
O94	EGYÉB: ellentmondó kapcsolati állapot	biztos	A „még nincs ilyen” állapotjelzés ellentmond a lap más részén megjelenő kapcsolatnak.
O95	M-BELSŐSZÓ	biztos	A látható mondatban motívumnév helyett belső azonosító áll.
O97	EGYÉB: értelmezhetetlen táblázatfelirat	biztos	Az oszlop- és cellafeliratokból nem állapítható meg világosan, mit mutat a táblázat.
O99	EGYÉB: hibás tartalmi utalás	valoszinu	Az 1.2-es szakaszra utalás nem támasztja alá a szópárokról szóló mondatot.
O102	M-SABLON-ILLESZTÉS	valoszinu	Az egyelemű adatot a sablon többes lehetőségekre szabott, nehézkes szerkezetbe illeszti.
O104	M-RÁRAKÓDÁS	biztos	Ugyanaz a tanúsor több helynél szó szerint megismétlődik.
O105	M-NYERS	valoszinu	Az angol műcímek, forrásjelek és árva jelölések tisztítatlan tanúadatok átvitelére utalnak.
O106	EGYÉB: jelöletlen versszámozás	valoszinu	A másik versszámozás magyarázat nélkül jelenik meg, és a felsorolás szerepe sem világos.
O108	EGYÉB: téves korszakbesorolás	biztos	A kor nélkül közölt középkori glossza az „Ókori értelmezők” közé kerül.
O111	EGYÉB: hibás forrásbesorolás	biztos	A „szótárak” közé nem szótári források kerülnek, miközben egy szótár kimarad.
O115	M-RÁRAKÓDÁS	biztos	A meghatározás és a tágabb kör szó szerint megismétli a lap elejének tartalmát.
O117	M-BELSŐSZÓ	valoszinu	A hiba biztosan azonosítható része a „lexica” repóhoz hasonló belső megnevezések olvasói szövegbe kerülése, nem önmagában az angol licencszöveg.
O118	M-RÁRAKÓDÁS	biztos	A szakasz két egymás utáni bevezetője ugyanazt a tartalmat ismétli.