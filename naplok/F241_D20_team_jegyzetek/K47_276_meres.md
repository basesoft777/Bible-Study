# K47 / DT-F241tmh: az `alak_utani_glossza` hívása a jelentések rendjében (`kartya_lap.py` 276. sor), mérés javítás nélkül

**Lelet:** a hívás a teljes BDB-adaton (36 621 szakaszsor) **1 289 sor** jelentésrendi glosszáját adja, mind olyan, amelyet a P3 a summaryban már kivett (régi nem üres → új üres: 1 289/1 289). A kiadott négy lapon **71 sor** érintett (TEREMT-001: 0, TEREMT-002: 4, HAMART-001: 30, ISTENTISZT-001: 37). A mintán látható értékek többsége nem jelentés („consecutivummal”, „helyett”, „csak”, „suffixummal”). *Proveniencia: scope=adat/bdb_szakasz_hu.tsv (B78 cseréivel, `folt_szamlalo.bdb_hu`), cimke='' közelítéssel (a jóváhagyott szakaszcímkét nem töltöttem be; ahol van, a `bdb_olvasoi_glossza` ad értéket, és a hívás nem fut); a lapok H-Strongjai a `lexikon/<ID>_TUDOMANYOS.md` H-számai | forras=scratchpad k276_meres.py (kimenet: k276_kimenet.txt), a `kartya_lap._olvasoi` 262–282. sorának ágát tükrözi | ts=2026-12-12.*

## Összefüggés-eltérés (a javítás nélküli, egyszerű törlés után)

Az `_olvasoi` a szakasz glosszáját `glossza_fn` → `alak_utani_glossza` → `_bdb_morfo_glossza` rendben számolja, a summary (`_szakasz_glossza`) `bdb_olvasoi_glossza` → `gondolatjel_utani_glossza` → `_bdb_morfo_glossza` rendben. A két út nem azonos függvény, ezért a puszta törlés után is **316 sorban** a jelentések rendje üres, a summary pedig glosszát ad (pl. HAMART-001 H1238/6 „kiürül”, H2554/3 „erőszakosan bánik, igazságtalanságot tesz”); ez a HAMART-001 H7843-típusú eltérés fordítottja. Gyökérjavítás: a rend is ugyanazt a `_szakasz_glossza`-t hívja (B változat).

## B változat (a rend az `_szakasz_glossza`-t használja): a régi jelentésrendhez képest

1 138 sor változik: 1 024 nem üres → üres, 63 érték → más érték, 51 üres → van (köztük gondolatjel-ágon vett értékek: HAMART-001 H2256/7 „fájdalom, szülési fájdalom”; ISTENTISZT-001 H4672/25 „a Qal szenvedő alakja, megtalálják”; ISTENTISZT-001 H9003/15 „en honnête homme]” — ez utóbbi a summaryban már ma is áll: nem jelentés, a gondolatjeles ág tartalékából). Lapok: TEREMT-002 3, HAMART-001 21, ISTENTISZT-001 36.

A P3-nál több helyes glossza **nem** vész el: a B a puszta törlésnél kevesebbet veszít (a summaryban meglévő glosszák megmaradnak a rendben is).

## A puszta törlés (A) soronként: lap, Strong, szakasz, jel, régi → új, (új summary)

```
TEREMT-002	H1238	6	Niph`al	kiürül	(ures)	osszegzes(uj _szakasz_glossza): kiürül
TEREMT-002	H7665	3	Qal	tör, szó szerint, tárgya agyagedény	(ures)	osszegzes(uj _szakasz_glossza): (ures)
TEREMT-002	H7665	5	Niph`al	eltörik, a nyakról	(ures)	osszegzes(uj _szakasz_glossza): (ures)
TEREMT-002	H7665	6	Pi`el	összetör, széttör, táblák	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H0056	3	Qal	gyászolni, siratni	(ures)	osszegzes(uj _szakasz_glossza): gyászolni, siratni
HAMART-001	H0056	4	Hithpa`el	gyászolni	(ures)	osszegzes(uj _szakasz_glossza): gyászolni
HAMART-001	H0056	5	Hiph`il	gyászoltatni	(ures)	osszegzes(uj _szakasz_glossza): gyászoltatni
HAMART-001	H0329	5	-	azaz hasbeszélők vagy varázsigék suttogói	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H0779	3	Qal	a nap átkozói	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H1238	6	Niph`al	kiürül	(ures)	osszegzes(uj _szakasz_glossza): kiürül
HAMART-001	H1818	10	f.	a bőség kifejezésére	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H2254	7	Pi`el	vergődik, csavarodik, innen vajúdik	(ures)	osszegzes(uj _szakasz_glossza): vergődik, csavarodik, innen vajúdik
HAMART-001	H2254	9	Qal	romlottan cselekszik ellen	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H2254	12	Pu`al	consecutivummal	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H2554	3	Qal	erőszakosan bánik, igazságtalanságot tesz	(ures)	osszegzes(uj _szakasz_glossza): erőszakosan bánik, igazságtalanságot tesz
HAMART-001	H2717	3	Qal	száraznak, kiszáradtnak lenni	(ures)	osszegzes(uj _szakasz_glossza): száraznak, kiszáradtnak lenni
HAMART-001	H2717	7	Hiph`il	kiszárító működéséről a folyókat	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H2717	9	Qal	pusztának, kietlennek lenni	(ures)	osszegzes(uj _szakasz_glossza): pusztának, kietlennek lenni
HAMART-001	H2717	11	Hiph`il	elpusztítani, kietlenné tenni, emberi alany	(ures)	osszegzes(uj _szakasz_glossza): elpusztítani, kietlenné tenni, emberi alany
HAMART-001	H3238	3	Qal	elnyom	(ures)	osszegzes(uj _szakasz_glossza): elnyom
HAMART-001	H3238	4	Hiph`il	elnyom, bántalmaz, tárgyesettel, különösen a szegények és gyengék rossz bánásmódjáról, kiváltképp a	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H3905	6	Niph`al	követ	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H4384	5	2	és megbotránkoztatom a gonoszokat	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H4390	22	Hithpe`el	lent	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H5034	4	Pi`el	tekint vagy kezel, azaz gyalázattal, tárgyesettel	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H5034	6	Qal	önálló	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H5127	8	Po`lel	lehelete ráhajt, hajtja őt	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H5927	30	Hiph`il	consecutivummal	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H7703	3	Qal	tárgyeset a filiszteusok	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H7703	4	Niph`al	teljesen tönkrementünk	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H7703	6	Pu`al	elpusztíttatni, városról	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H7843	11	Hoph`al	elrontott, tönkretett, forrásról	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H8045	5	Hiph`il	mint	(ures)	osszegzes(uj _szakasz_glossza): (ures)
HAMART-001	H8074	3	Qal	a legtöbben ide helyezik	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H0369	8	2	igen gyakran tagadó partikulaként	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H0430	16	b.	személyekkel	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H0559	7	Niph`al	alakot a	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H0559	9	Hithpa`el	kevélyen viselkedni, dicsekedni	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H0935	3	Qal	consecutivummal	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H0935	22	Hiph`il	suffixummal	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H1696	5	Niph`al	valaki ellen	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H1696	6	Pi`el	beszélni	(ures)	osszegzes(uj _szakasz_glossza): beszélni
ISTENTISZT-001	H1696	26	Pu`al	azon a napon, amikor megkérik	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H1696	27	Hithpa`el	tárgyesettel	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H1696	28	Hiph`il	áll a ritka	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H1961	3	Qal	consecutivummal	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H1961	35	Niph`al	consecutivummal	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H2142	3	Qal	consecutivummal	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H2199	3	Qal	consecutivummal	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H2199	11	Niph`al	követ	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H3947	3	Qal	helyett	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H3947	39	Hithpa`el	szó szerint magát megragadó tűz, a villámról	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H4672	23	Niph`al	consecutivummal	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H4672	24	2	csak	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H5344	7	Niph`al	kifejezésben, akiket név szerint kijelöltek, megneveztek	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H5375	3	Pe`al	személy	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H5954	3	Pe`al	személlyel	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H6030	3	Qal	és mások	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H6030	20	Hiph`il	az örömmel stb	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H6030	22	Qal	consecutivummal	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H6030	25	Pe`al	a személyre rendszerint a	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H6213	3	Qal	consecutivummal	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H6213	31	Niph`al	alárendelt	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H6213	34	b.	ezért	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H7311	3	Qal	suffixummal	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H7311	21	Po`lal	nevéről	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H7311	34	Hoph`al	leemeltetni valamiről	(ures)	osszegzes(uj _szakasz_glossza): leemeltetni valamiről
ISTENTISZT-001	H7760	6	1. a.	tenni, állítani	(ures)	osszegzes(uj _szakasz_glossza): tenni, állítani
ISTENTISZT-001	H7760	30	Hiph`il	jellé teszem őt	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H7760	32	Hoph`al	olvasnak	(ures)	osszegzes(uj _szakasz_glossza): (ures)
ISTENTISZT-001	H7931	16	1	helyett, vö	(ures)	osszegzes(uj _szakasz_glossza): (ures)
```

Oszlopok: lap, Strong, szakasz, jel, régi rendbeli glossza, új, a summary mai értéke.

## A javítás (B változat) és a kiadott lapok tényleges változása (C5)

**Javítás:** `eszkozok/lapgen/bemenet/kartya_lap.py`, `_olvasoi`: a szakasz glosszáját a `_szakasz_glossza(jel, cimke, hu, thayer)` adja (ugyanaz a függvény, mint az összegzésben); az `alak_utani_glossza`- és a külön morfo-hívás kikerült az ágból, a `glossza_fn` változó megszűnt. A „csak_alak” / „kulon” tartalom-jelölés változatlan, de már csak akkor lép életbe, ha a közös glossza üres. Teszt: `eszkozok/lapgen/tesztek/teszt_kartya_k47.py` `RendEsOsszegzesEgyezik` (a javítás nélküli kóddal 3 bukás, a javítással zöld).

**Lapgen-futás (gépsoron át, `general.py --cel lexikon2`, kimenet: scratchpad `k276_ki/`):** TEREMT-001, HAMART-001, ISTENTISZT-001 lefutott. A TEREMT-002 megállt egy tőlem független kapun: `B76: TEREMT-002 1Sám 12:21: a lapra kerülő indoklásnak nincs olvasói alakja (Strong-szám a szó helyén: H8414; H0922)`; erről a lapról ezért futtatott összevetés nincs, csak a szakaszszintű (adat) számítás.

**Az összevetés módja.** A teljes kiadott lap (`lexikon/<ID>_TUDOMANYOS.md`) és a mai munkafa kimenete szerkezetileg is nagyon eltér (a kiadott TEREMT-001 és ISTENTISZT-001 4. szakasza nem is tartalmaz BDB-szakaszlistát: 118 → 283, ill. 203 → 593 sor; HAMART-001 sor szerint összevethető). Ezért a glosszák változását ott mérem, ahol a változás keletkezik: minden érintett BDB-szakaszra a régi (a P3 előtti `kartya.py`, a HEAD-beli `szotari_glossza.py`, a régi `_olvasoi`-ág) és az új (munkafa: P3, szófaj-fej, a 276-os javítás) glosszát, külön a jelentések rendjében és az összegzésben. A HAMART-001 valódi, generált lapján ellenőriztem: H7843/11 „Hoph'al — elrontott, tönkretett, forrásról” → „Hoph'al — a szótár csak alakot közöl” (rend), az összegzés „Hoph'al (2 hivatkozás)” (glossza nélkül); a rend és az összegzés ugyanazt mutatja. *Proveniencia: scope=adat/bdb_szakasz_hu.tsv (B78 cseréivel), a négy lap H-Strongjai a `lexikon/<ID>_TUDOMANYOS.md`-ből, cimke='' közelítéssel | forras=scratchpad k276_c5.py (kimenet: k276_c5.txt), k276_ki/ (a valódi lapgen-kimenet) | ts=2026-12-12.*

**Lelet (C5):** 250 (szakasz × hely) sor változik a négy lapon: TEREMT-001 1, TEREMT-002 10 (nincs generált lapja), HAMART-001 117 (rend 53, összegzés 64), ISTENTISZT-001 122 (rend 47, összegzés 75). A teljes táblázat a `k276_c5.txt` (lap, Strong, szakasz, jel, tér, régi, új):

```
lap	Strong	szakasz	jel	tér	régi	új
TEREMT-001	H8415	6	-	összegzés	határozatlanul	(üres)
TEREMT-002	H1238	2	-	jelentések rendje	(üres)	dús, buja
TEREMT-002	H1238	2	-	összegzés	ige dús, buja	dús, buja
TEREMT-002	H7665	3	Qal	jelentések rendje	tör, szó szerint, tárgya agyagedény	(üres)
TEREMT-002	H7665	3	Qal	összegzés	tör, szó szerint, tárgya agyagedény	(üres)
TEREMT-002	H7665	5	Niph`al	jelentések rendje	eltörik, a nyakról	(üres)
TEREMT-002	H7665	5	Niph`al	összegzés	eltörik, a nyakról	(üres)
TEREMT-002	H7665	6	Pi`el	jelentések rendje	összetör, széttör, táblák	(üres)
TEREMT-002	H7665	6	Pi`el	összegzés	összetör, széttör, táblák	(üres)
TEREMT-002	H7665	10	-	jelentések rendje	(üres)	tör
TEREMT-002	H7665	10	-	összegzés	ige	tör
HAMART-001	H0006	15	-	jelentések rendje	(üres)	elveszni
HAMART-001	H0006	15	-	összegzés	ige	elveszni
HAMART-001	H0056	2	-	jelentések rendje	(üres)	gyászolni
HAMART-001	H0056	2	-	összegzés	ige gyászolni	gyászolni
HAMART-001	H0329	2	-	jelentések rendje	(üres)	tüske, rekettye
HAMART-001	H0329	2	-	összegzés	asszír e	tüske, rekettye
HAMART-001	H0329	5	-	jelentések rendje	azaz hasbeszélők vagy varázsigék suttogói	(üres)
HAMART-001	H0329	5	-	összegzés	azaz hasbeszélők vagy varázsigék suttogói	(üres)
HAMART-001	H0779	3	Qal	jelentések rendje	a nap átkozói	(üres)
HAMART-001	H0779	3	Qal	összegzés	a nap átkozói	(üres)
HAMART-001	H1238	2	-	jelentések rendje	(üres)	dús, buja
HAMART-001	H1238	2	-	összegzés	ige dús, buja	dús, buja
HAMART-001	H1288	2	-	jelentések rendje	(üres)	letérdel, áld
HAMART-001	H1288	2	-	összegzés	ige letérdel, áld	letérdel, áld
HAMART-001	H1288	35	Hithpa`el	összegzés	megáldja magát, gratulál magának	(üres)
HAMART-001	H1288	36	-	jelentések rendje	(üres)	letérdel, áld
HAMART-001	H1288	36	-	összegzés	ige letérdel, áld	letérdel, áld
HAMART-001	H1818	10	f.	jelentések rendje	a bőség kifejezésére	(üres)
HAMART-001	H1818	10	f.	összegzés	a bőség kifejezésére	(üres)
HAMART-001	H2254	2	-	jelentések rendje	(üres)	köt, elzálogosít
HAMART-001	H2254	2	-	összegzés	ige köt, elzálogosít	köt, elzálogosít
HAMART-001	H2254	9	Qal	jelentések rendje	romlottan cselekszik ellen	(üres)
HAMART-001	H2254	9	Qal	összegzés	romlottan cselekszik ellen	(üres)
HAMART-001	H2254	12	Pu`al	jelentések rendje	consecutivummal	(üres)
HAMART-001	H2254	12	Pu`al	összegzés	consecutivummal	(üres)
HAMART-001	H2255	2	-	jelentések rendje	(üres)	elpusztít, megsért
HAMART-001	H2255	2	-	összegzés	(üres)	elpusztít, megsért
HAMART-001	H2256	7	-	jelentések rendje	(üres)	fájdalom, szülési fájdalom
HAMART-001	H2403	18	-	jelentések rendje	(üres)	bűnért való áldozat
HAMART-001	H2403	18	-	összegzés	(üres)	bűnért való áldozat
HAMART-001	H2554	2	-	jelentések rendje	(üres)	erőszakosan bánik, igazságtalanságot tesz
HAMART-001	H2554	2	-	összegzés	ige erőszakosan bánik, igazságtalanságot tesz	erőszakosan bánik, igazságtalanságot tesz
HAMART-001	H2717	2	-	jelentések rendje	(üres)	száraznak, kiszáradtnak lenni
HAMART-001	H2717	2	-	összegzés	ige száraznak, kiszáradtnak lenni	száraznak, kiszáradtnak lenni
HAMART-001	H2717	7	Hiph`il	jelentések rendje	kiszárító működéséről a folyókat	(üres)
HAMART-001	H2717	7	Hiph`il	összegzés	kiszárító működéséről a folyókat	(üres)
HAMART-001	H2717	19	-	jelentések rendje	(üres)	pusztának lenni
HAMART-001	H2717	19	-	összegzés	ige pusztának lenni	pusztának lenni
HAMART-001	H3238	2	-	jelentések rendje	(üres)	elnyom
HAMART-001	H3238	2	-	összegzés	ige elnyom	elnyom
HAMART-001	H3238	4	Hiph`il	jelentések rendje	elnyom, bántalmaz, tárgyesettel, különösen a szegények és gyengék rossz bánásmódjáról, kiváltképp a	(üres)
HAMART-001	H3905	6	Niph`al	jelentések rendje	követ	(üres)
HAMART-001	H3905	6	Niph`al	összegzés	követ	(üres)
HAMART-001	H4072	2	-	jelentések rendje	(üres)	a botlás eszköze vagy alkalma
HAMART-001	H4072	2	-	összegzés	(üres)	a botlás eszköze vagy alkalma
HAMART-001	H4288	2	-	jelentések rendje	(üres)	rettegés, pusztulás, rom, költészetben
HAMART-001	H4288	2	-	összegzés	(üres)	rettegés, pusztulás, rom, költészetben
HAMART-001	H4384	5	2	jelentések rendje	és megbotránkoztatom a gonoszokat	(üres)
HAMART-001	H4384	5	2	összegzés	és megbotránkoztatom a gonoszokat	(üres)
HAMART-001	H4384	6	-	összegzés	imádkozni	(üres)
HAMART-001	H4390	20	-	jelentések rendje	(üres)	megtölteni
HAMART-001	H4390	20	-	összegzés	ige	megtölteni
HAMART-001	H4390	22	Hithpe`el	jelentések rendje	lent	(üres)
HAMART-001	H4390	22	Hithpe`el	összegzés	lent	(üres)
HAMART-001	H5034	4	Pi`el	jelentések rendje	tekint vagy kezel, azaz gyalázattal, tárgyesettel	(üres)
HAMART-001	H5034	4	Pi`el	összegzés	tekint vagy kezel, azaz gyalázattal, tárgyesettel	(üres)
HAMART-001	H5034	6	Qal	jelentések rendje	önálló	(üres)
HAMART-001	H5034	6	Qal	összegzés	önálló	(üres)
HAMART-001	H5127	8	Po`lel	jelentések rendje	lehelete ráhajt, hajtja őt	(üres)
HAMART-001	H5127	8	Po`lel	összegzés	lehelete ráhajt, hajtja őt	(üres)
HAMART-001	H5496	2	-	jelentések rendje	(üres)	ösztönöz, csábít, felbujt
HAMART-001	H5496	2	-	összegzés	(üres)	ösztönöz, csábít, felbujt
HAMART-001	H5497	2	-	jelentések rendje	(üres)	ruházat
HAMART-001	H5497	2	-	összegzés	(üres)	ruházat
HAMART-001	H5518	2	-	jelentések rendje	(üres)	fazék
HAMART-001	H5636	2	-	jelentések rendje	(üres)	sivatagi növény, szembeállítva ezzel
HAMART-001	H5636	2	-	összegzés	mirtusz	sivatagi növény, szembeállítva ezzel
HAMART-001	H5927	27	c.	összegzés	a hajlékról	(üres)
HAMART-001	H5927	30	Hiph`il	jelentések rendje	consecutivummal	(üres)
HAMART-001	H5927	30	Hiph`il	összegzés	consecutivummal	(üres)
HAMART-001	H5927	33	b.	összegzés	vonzattal	(üres)
HAMART-001	H5927	44	6	összegzés	kényszermunkát kiróni	(üres)
HAMART-001	H6089	2	-	jelentések rendje	(üres)	fájdalom, sérelem, fáradság
HAMART-001	H6089	2	-	összegzés	(üres)	fájdalom, sérelem, fáradság
HAMART-001	H6234	2	-	jelentések rendje	(üres)	elnyomás, nyomorúság
HAMART-001	H6234	2	-	összegzés	(üres)	elnyomás, nyomorúság
HAMART-001	H6440	8	d.	összegzés	való viszonyról	(üres)
HAMART-001	H6440	36	II.	összegzés	elöljárószókkal	(üres)
HAMART-001	H6440	57	5	összegzés	valami elől	(üres)
HAMART-001	H6440	61	b.	összegzés	gyengült erejével, olyan esetekben, ahol a korábbi nyelv a	(üres)
HAMART-001	H6440	64	a.	összegzés	továbbá kiűzést, pusztítást stb	(üres)
HAMART-001	H6440	70	7	összegzés	a főnév és az elöljárószó különböző jelentései szerint különböző jelentésű	(üres)
HAMART-001	H6530	2	-	jelentések rendje	(üres)	erőszakos
HAMART-001	H6530	2	-	összegzés	(üres)	erőszakos
HAMART-001	H6796	2	-	jelentések rendje	(üres)	tüske, szúrás
HAMART-001	H6796	2	-	összegzés	(üres)	tüske, szúrás
HAMART-001	H7324	2	-	jelentések rendje	(üres)	kiüríttet, kiürít
HAMART-001	H7324	2	-	összegzés	kiönt, kifelé, tárgyatlan	kiüríttet, kiürít
HAMART-001	H7612	2	-	összegzés	mindkét jelentés megfelel a	(üres)
HAMART-001	H7621	6	2	összegzés	esküje, ígéretben	(üres)
HAMART-001	H7667	2	-	jelentések rendje	(üres)	törés, repedés, összezúzás, rés, összeomlás
HAMART-001	H7667	2	-	összegzés	(üres)	törés, repedés, összezúzás, rés, összeomlás
HAMART-001	H7701	2	-	összegzés	főnév hímnemű erőszak, pusztítás, felforgatás, romlás	(üres)
HAMART-001	H7703	2	-	jelentések rendje	(üres)	erőszakosan bánni valakivel, kifosztani, elpusztítani, tönkretenni
HAMART-001	H7703	2	-	összegzés	ige	erőszakosan bánni valakivel, kifosztani, elpusztítani, tönkretenni
HAMART-001	H7703	3	Qal	jelentések rendje	tárgyeset a filiszteusok	(üres)
HAMART-001	H7703	3	Qal	összegzés	tárgyeset a filiszteusok	(üres)
HAMART-001	H7703	4	Niph`al	jelentések rendje	teljesen tönkrementünk	(üres)
HAMART-001	H7703	4	Niph`al	összegzés	teljesen tönkrementünk	(üres)
HAMART-001	H7703	6	Pu`al	jelentések rendje	elpusztíttatni, városról	(üres)
HAMART-001	H7703	6	Pu`al	összegzés	elpusztíttatni, városról	(üres)
HAMART-001	H7722	2	-	jelentések rendje	(üres)	pusztítás
HAMART-001	H7722	2	-	összegzés	üvöltésük, vö	pusztítás
HAMART-001	H7722	3	-	jelentések rendje	(üres)	pusztulás, rom, pusztaság
HAMART-001	H7722	3	-	összegzés	(üres)	pusztulás, rom, pusztaság
HAMART-001	H7843	11	Hoph`al	jelentések rendje	elrontott, tönkretett, forrásról	(üres)
HAMART-001	H7843	11	Hoph`al	összegzés	elrontott, tönkretett, forrásról	(üres)
HAMART-001	H8045	5	Hiph`il	jelentések rendje	mint	(üres)
HAMART-001	H8045	5	Hiph`il	összegzés	mint	(üres)
HAMART-001	H8047	2	-	jelentések rendje	(üres)	pusztaság, elborzadás
HAMART-001	H8047	2	-	összegzés	főnév nőnemű pusztaság, elborzadás	pusztaság, elborzadás
HAMART-001	H8074	2	-	jelentések rendje	(üres)	elpusztul, megdöbben
HAMART-001	H8074	2	-	összegzés	ige elpusztul, megdöbben	elpusztul, megdöbben
HAMART-001	H8074	3	Qal	jelentések rendje	a legtöbben ide helyezik	(üres)
HAMART-001	H8074	3	Qal	összegzés	a legtöbben ide helyezik	(üres)
HAMART-001	H8395	2	-	jelentések rendje	(üres)	letiprás
HAMART-001	H8395	2	-	összegzés	(üres)	letiprás
ISTENTISZT-001	H0369	7	1	összegzés	aki a fejedelmeket semmivé teszi	(üres)
ISTENTISZT-001	H0369	8	2	jelentések rendje	igen gyakran tagadó partikulaként	(üres)
ISTENTISZT-001	H0369	8	2	összegzés	igen gyakran tagadó partikulaként	(üres)
ISTENTISZT-001	H0369	20	b.	összegzés	a költészetben	(üres)
ISTENTISZT-001	H0369	21	c.	összegzés	helyett	(üres)
ISTENTISZT-001	H0430	15	a.	összegzés	kifejezés	(üres)
ISTENTISZT-001	H0430	16	b.	jelentések rendje	személyekkel	(üres)
ISTENTISZT-001	H0430	16	b.	összegzés	személyekkel	(üres)
ISTENTISZT-001	H0559	7	Niph`al	jelentések rendje	alakot a	(üres)
ISTENTISZT-001	H0559	7	Niph`al	összegzés	alakot a	(üres)
ISTENTISZT-001	H0559	9	Hithpa`el	jelentések rendje	kevélyen viselkedni, dicsekedni	(üres)
ISTENTISZT-001	H0559	9	Hithpa`el	összegzés	kevélyen viselkedni, dicsekedni	(üres)
ISTENTISZT-001	H0935	3	Qal	jelentések rendje	consecutivummal	(üres)
ISTENTISZT-001	H0935	3	Qal	összegzés	consecutivummal	(üres)
ISTENTISZT-001	H0935	5	a.	összegzés	ellentéteként	(üres)
ISTENTISZT-001	H0935	16	d.	összegzés	talán	(üres)
ISTENTISZT-001	H0935	17	e.	összegzés	fordulatban	(üres)
ISTENTISZT-001	H0935	22	Hiph`il	jelentések rendje	suffixummal	(üres)
ISTENTISZT-001	H0935	22	Hiph`il	összegzés	suffixummal	(üres)
ISTENTISZT-001	H0935	24	a.	összegzés	ellentéteként	(üres)
ISTENTISZT-001	H1696	5	Niph`al	jelentések rendje	valaki ellen	(üres)
ISTENTISZT-001	H1696	5	Niph`al	összegzés	valaki ellen	(üres)
ISTENTISZT-001	H1696	26	Pu`al	jelentések rendje	azon a napon, amikor megkérik	(üres)
ISTENTISZT-001	H1696	26	Pu`al	összegzés	azon a napon, amikor megkérik	(üres)
ISTENTISZT-001	H1696	27	Hithpa`el	jelentések rendje	tárgyesettel	(üres)
ISTENTISZT-001	H1696	27	Hithpa`el	összegzés	tárgyesettel	(üres)
ISTENTISZT-001	H1696	28	Hiph`il	jelentések rendje	áll a ritka	(üres)
ISTENTISZT-001	H1696	28	Hiph`il	összegzés	áll a ritka	(üres)
ISTENTISZT-001	H1961	3	Qal	jelentések rendje	consecutivummal	(üres)
ISTENTISZT-001	H1961	3	Qal	összegzés	consecutivummal	(üres)
ISTENTISZT-001	H1961	7	a.	összegzés	és lőn, hogy, leggyakrabban	(üres)
ISTENTISZT-001	H1961	35	Niph`al	jelentések rendje	consecutivummal	(üres)
ISTENTISZT-001	H1961	35	Niph`al	összegzés	consecutivummal	(üres)
ISTENTISZT-001	H2142	3	Qal	jelentések rendje	consecutivummal	(üres)
ISTENTISZT-001	H2142	3	Qal	összegzés	consecutivummal	(üres)
ISTENTISZT-001	H2142	56	-	jelentések rendje	(üres)	íródeák
ISTENTISZT-001	H2142	56	-	összegzés	(üres)	íródeák
ISTENTISZT-001	H2199	3	Qal	jelentések rendje	consecutivummal	(üres)
ISTENTISZT-001	H2199	3	Qal	összegzés	consecutivummal	(üres)
ISTENTISZT-001	H2199	11	Niph`al	jelentések rendje	követ	(üres)
ISTENTISZT-001	H2199	11	Niph`al	összegzés	követ	(üres)
ISTENTISZT-001	H3068	4	1	összegzés	kapcsolatokban	(üres)
ISTENTISZT-001	H3068	6	I.	összegzés	veled leszek	(üres)
ISTENTISZT-001	H3068	16	2	összegzés	kifejezés figyelemre méltó	(üres)
ISTENTISZT-001	H3563	2	-	jelentések rendje	(üres)	pohár
ISTENTISZT-001	H3563	2	-	összegzés	ismeretlen	pohár
ISTENTISZT-001	H3563	4	-	összegzés	talán kerek lenni vagy kerekké tenni, innen kemence, fazék, medence, az alakról	(üres)
ISTENTISZT-001	H3605	4	a.	összegzés	egész seregük	(üres)
ISTENTISZT-001	H3605	9	-	összegzés	emphaticus	(üres)
ISTENTISZT-001	H3605	15	-	összegzés	főnév hímnemű az egész, mind	(üres)
ISTENTISZT-001	H3947	3	Qal	jelentések rendje	helyett	(üres)
ISTENTISZT-001	H3947	3	Qal	összegzés	helyett	(üres)
ISTENTISZT-001	H3947	39	Hithpa`el	jelentések rendje	szó szerint magát megragadó tűz, a villámról	(üres)
ISTENTISZT-001	H3947	39	Hithpa`el	összegzés	szó szerint magát megragadó tűz, a villámról	(üres)
ISTENTISZT-001	H4196	3	1	összegzés	helyett, mivel a	(üres)
ISTENTISZT-001	H4196	24	13	összegzés	is szerepel a vétekáldozatok rituáléjában a	(üres)
ISTENTISZT-001	H4672	22	-	összegzés	más magyarázataira l	(üres)
ISTENTISZT-001	H4672	23	Niph`al	jelentések rendje	consecutivummal	(üres)
ISTENTISZT-001	H4672	23	Niph`al	összegzés	consecutivummal	(üres)
ISTENTISZT-001	H4672	24	2	jelentések rendje	csak	(üres)
ISTENTISZT-001	H4672	24	2	összegzés	csak	(üres)
ISTENTISZT-001	H4672	25	2	jelentések rendje	(üres)	a Qal szenvedő alakja, megtalálják
ISTENTISZT-001	H4672	48	-	összegzés	alább	(üres)
ISTENTISZT-001	H5344	2	-	jelentések rendje	(üres)	átszúr
ISTENTISZT-001	H5344	2	-	összegzés	ige átszúr	átszúr
ISTENTISZT-001	H5344	7	Niph`al	jelentések rendje	kifejezésben, akiket név szerint kijelöltek, megneveztek	(üres)
ISTENTISZT-001	H5344	7	Niph`al	összegzés	kifejezésben, akiket név szerint kijelöltek, megneveztek	(üres)
ISTENTISZT-001	H5344	10	-	összegzés	késői héber	(üres)
ISTENTISZT-001	H5375	3	Pe`al	jelentések rendje	személy	(üres)
ISTENTISZT-001	H5375	3	Pe`al	összegzés	személy	(üres)
ISTENTISZT-001	H5954	2	-	jelentések rendje	(üres)	bemegy vagy bejön
ISTENTISZT-001	H5954	2	-	összegzés	ige bemegy vagy bejön	bemegy vagy bejön
ISTENTISZT-001	H5954	3	Pe`al	jelentések rendje	személlyel	(üres)
ISTENTISZT-001	H5954	3	Pe`al	összegzés	személlyel	(üres)
ISTENTISZT-001	H5954	5	Hoph`al	összegzés	személy	(üres)
ISTENTISZT-001	H6030	3	Qal	jelentések rendje	és mások	(üres)
ISTENTISZT-001	H6030	3	Qal	összegzés	és mások	(üres)
ISTENTISZT-001	H6030	4	-	jelentések rendje	(üres)	felelni, válaszolni
ISTENTISZT-001	H6030	4	-	összegzés	ige	felelni, válaszolni
ISTENTISZT-001	H6030	20	Hiph`il	jelentések rendje	az örömmel stb	(üres)
ISTENTISZT-001	H6030	20	Hiph`il	összegzés	az örömmel stb	(üres)
ISTENTISZT-001	H6030	22	Qal	jelentések rendje	consecutivummal	(üres)
ISTENTISZT-001	H6030	22	Qal	összegzés	consecutivummal	(üres)
ISTENTISZT-001	H6030	24	-	jelentések rendje	(üres)	felelni
ISTENTISZT-001	H6030	24	-	összegzés	ige	felelni
ISTENTISZT-001	H6030	25	Pe`al	jelentések rendje	a személyre rendszerint a	(üres)
ISTENTISZT-001	H6030	25	Pe`al	összegzés	a személyre rendszerint a	(üres)
ISTENTISZT-001	H6213	2	-	jelentések rendje	(üres)	tesz, csinál
ISTENTISZT-001	H6213	2	-	összegzés	ige tesz, csinál	tesz, csinál
ISTENTISZT-001	H6213	3	Qal	jelentések rendje	consecutivummal	(üres)
ISTENTISZT-001	H6213	3	Qal	összegzés	consecutivummal	(üres)
ISTENTISZT-001	H6213	5	a.	összegzés	szemében	(üres)
ISTENTISZT-001	H6213	6	-	összegzés	partikulával	(üres)
ISTENTISZT-001	H6213	19	f.	összegzés	csapást hozott valakire	(üres)
ISTENTISZT-001	H6213	31	Niph`al	jelentések rendje	alárendelt	(üres)
ISTENTISZT-001	H6213	31	Niph`al	összegzés	alárendelt	(üres)
ISTENTISZT-001	H6213	34	b.	jelentések rendje	ezért	(üres)
ISTENTISZT-001	H6213	34	b.	összegzés	ezért	(üres)
ISTENTISZT-001	H7121	27	a.	összegzés	így és így nevezni, két tárgyesettel	(üres)
ISTENTISZT-001	H7121	32	f.	összegzés	szerkezettel	(üres)
ISTENTISZT-001	H7121	43	Pu`al	összegzés	hívatni, alanya megnev	(üres)
ISTENTISZT-001	H7122	8	-	összegzés	találkozni, l	(üres)
ISTENTISZT-001	H7311	3	Qal	jelentések rendje	suffixummal	(üres)
ISTENTISZT-001	H7311	3	Qal	összegzés	suffixummal	(üres)
ISTENTISZT-001	H7311	21	Po`lal	jelentések rendje	nevéről	(üres)
ISTENTISZT-001	H7311	21	Po`lal	összegzés	nevéről	(üres)
ISTENTISZT-001	H7311	38	-	jelentések rendje	(üres)	felemelkedni
ISTENTISZT-001	H7311	38	-	összegzés	ige	felemelkedni
ISTENTISZT-001	H7314	2	-	jelentések rendje	(üres)	magasság
ISTENTISZT-001	H7314	2	-	összegzés	suffixummal	magasság
ISTENTISZT-001	H7760	30	Hiph`il	jelentések rendje	jellé teszem őt	(üres)
ISTENTISZT-001	H7760	30	Hiph`il	összegzés	jellé teszem őt	(üres)
ISTENTISZT-001	H7760	32	Hoph`al	jelentések rendje	olvasnak	(üres)
ISTENTISZT-001	H7760	32	Hoph`al	összegzés	olvasnak	(üres)
ISTENTISZT-001	H7760	34	-	jelentések rendje	(üres)	tenni, csinálni
ISTENTISZT-001	H7760	34	-	összegzés	ige	tenni, csinálni
ISTENTISZT-001	H7931	16	1	jelentések rendje	helyett, vö	(üres)
ISTENTISZT-001	H7931	16	1	összegzés	helyett, vö	(üres)
ISTENTISZT-001	H8034	12	-	jelentések rendje	(üres)	név
ISTENTISZT-001	H8034	12	-	összegzés	név, istenségé	név
ISTENTISZT-001	H9003	5	I.	összegzés	elöljárószó	(üres)
ISTENTISZT-001	H9003	15	7	jelentések rendje	(üres)	en honnête homme]
sorok 250
```
