A tényleges modell: claude-sonnet-5-6 (Sonnet 5.6). A pontossági sorok a jelentés végén. Vizsgált: 6 találat, 6 ismert hely, 4 további listaelem.

## Pontosság
SECE-GOROG-ELEM-TANU-NELKUL: VALÓDI 6 / ÁLPOZITÍV 0 / NEM ELDÖNTHETŐ 0; pontosság = 1,00 (kis minta, n = 6 < 10).

## Teljesség
MEGTALÁLT 6 / ÁLNEGATÍV 2 / NEM IGAZOLT 2; teljesség = 6/8 = 0,75 (kis minta, k = 8 < 10). Az olvasói listára (az eredmeny.tsv 22. sora) mérve 6/6: az olvasó nem hozott hetedik elemet. A két ÁLNEGATÍV a saját mérésemből való (mindhárom szócikk teljes `Greek:` listája):
- H7451 ἐχθρός (lap 2030. sor): 17 együttállás, mind a 17-ben más héber ellenségszó fordítása. Szilárd.
- H7451 πονηρότερος (lap 2035. sor): 0/621 vers. A középfok külön szó volta szerkesztői kérdés; ennek elvetésével a teljesség 6/7 = 0,86.

## Bővítési javaslat (nem építettem be)
A két elemet az ELEMEK listába (ἐχθρός megengedett együttállás: 17; πονηρότερος: 0) és a javítótáblába. A rögzített lista helyett a számláló a három szócikk minden `Greek:` elemét mérhetné (0 együttállás = találat); a „hozza, de nem a szó fordításaként” esetet ez nem fogja meg, ahhoz Macula-szóigazítás kell (0 igazított token = jelölt, kézi ítéletre; ma ilyen: ἰδού, κακῶς, ἀδίκως, ἐχθρός, ebből κακῶς helyes: 2Móz 22:28 κακῶς ἐρεῖς = תָאֹר). Önmagában a Macula-0 nem ítélet.

A többi elem: ἁμαρτωλός-nak van tanúja (Péld 12:13, Macula; az LXX_OS ezt a verset nem kulcsolja), a többi 9 együttállásban más szót ad; λοιμός: 1Sám 30:22 Macula-tanú. Marad.

## Szűkítési javaslat
Nincs: nincs ÁLPOZITÍV.

## Réteg
VALÓDI 6: mind adat (a SECE forráshibája, javítás: adat/sece_javitas.tsv). Generátor, sablon, kézi próza: 0.

## Kapu-megjegyzés
A hibaokok.tsv sorában utana = 0, a számláló nem ír „nyitott:” sort; a szamlalo_pontossag.py állapot-kapuja szerint a pontossági sorok száma = utana + nyitott = 0 (n= sem lehet nagyobb). A 6 pontossági sor ezért a szamlalo_meresek.tsv-be kötve HIBÁT adna; a kötött mérőfájlba csak a teljességi sorok valók (mint a KERESZTHIV-ELVETETT-UTALAS mintában), a pontosság `-`. Kész ok-állapotnál az ÁLNEGATÍV sor HIBA.

## Korlátok
Tanúk: LXX_OS (minden fájl, a variánsok is) és Macula héber `gorog_lxx` szóigazítás, TAHOT. Az LXX_versszintu_parok az LXX_OS-ből származik, nem független. Más Septuaginta-kiadás vagy apparátus nincs a repóban. A SECE-javítótábla indoklását és a számlálót nem használtam bizonyítékként; a számlálót nem futtattam. A VPS-fába nem írtam. A mérés adat-szintű, ezért [BEFAGYASZTOTT] előtag nincs; a lapsorok a fe6822890 fa committolt HAMART-001 lapjára vonatkoznak.

## A teljes, eredeti mérés sorai (a kötött mérőfájlban csak a teljességi sorok állnak, DT-F241dnn 3.)
```
lap	sor	csoport	itelet	reteg	bizonyitek
HAMART-001	H0056 ἰδού	SECE-GOROG-ELEM-TANU-NELKUL	VALÓDI	adat	konkordancia/SECE_H_teljes.tsv:57 `Greek:` listájában áll; lap: lexikon/HAMART-001_TUDOMANYOS.md:1961 (fe6822890). TAHOT 38 vers × LXX_OS: 2 együttállás (2Sám 19:1, Ez 7:12). 2Sám 19:1: ἰδού = הִנֵּה, az igét (יִּתְאַבֵּל) a πενθεῖ adja. Ez 7:12: az igét (יִתְאַבָּל) a θρηνείτω adja; Macula az ἰδού-t a הִגִּיעַ-hoz köti. Egyik sem az ige fordítása.
HAMART-001	H0056 πλήν	SECE-GOROG-ELEM-TANU-NELKUL	VALÓDI	adat	konkordancia/SECE_H_teljes.tsv:57 listájában áll; lap :1963. TAHOT 38 vers × LXX_OS (239 πλήν-előfordulás, variánsfájlokkal, kulcs nélküliekkel): 0 együttállás; Macula szóigazítás a H0056-versekben: 0. 2Krón 33:17 πλήν = אֲבָל (H0061).
HAMART-001	H0779 γυμνός	SECE-GOROG-ELEM-TANU-NELKUL	VALÓDI	adat	konkordancia/SECE_H_teljes.tsv:780 listájában áll; lap :1979. TAHOT 52 vers (63 token, betűs alak nincs) × LXX_OS (35 előfordulás): 0 együttállás, ±2 versen belül sincs; kulcs nélkül 4, mind héber kánonon kívüli; Macula: 0.
HAMART-001	H0779 πτωχός	SECE-GOROG-ELEM-TANU-NELKUL	VALÓDI	adat	konkordancia/SECE_H_teljes.tsv:780 listájában áll; lap :1982. TAHOT 52 vers × LXX_OS (124 előfordulás): 0 együttállás, ±2 versen belül sincs; kulcs nélkül 32, mind kánonon kívüli/óda; Macula: 0.
HAMART-001	H0779 ταπεινός	SECE-GOROG-ELEM-TANU-NELKUL	VALÓDI	adat	konkordancia/SECE_H_teljes.tsv:780 listájában áll; lap :1983. TAHOT 52 vers × LXX_OS (69 előfordulás): 0 együttállás, ±2 versen belül sincs; kulcs nélkül 22, mind kánonon kívüli/óda; Macula: 0.
HAMART-001	H7451 ἀρκέω	SECE-GOROG-ELEM-TANU-NELKUL	VALÓDI	adat	konkordancia/SECE_H_teljes.tsv:7452 listájában áll; lap :2028. TAHOT 621 vers (662 token) × LXX_OS (12 ἀρκέω-előfordulás, mind átnézve): 0 együttállás; 12 H7451-vers nincs kulcsolva az LXX_OS-ben, de kulcs nélküli kanonikus ἀρκέω nincs; Macula: 0.
HAMART-001	H0056 ἰδού	SECE-GOROG-ELEM-TANU-NELKUL	MEGTALÁLT	adat	Ismert hely: olvasas/eredmeny.tsv 22. sor (külső KH6). A hiba a SECE forráslistában ma is áll (l. az azonos kulcsú pontossági sort); a számláló hatos listáján szerepel.
HAMART-001	H0056 πλήν	SECE-GOROG-ELEM-TANU-NELKUL	MEGTALÁLT	adat	Ismert hely: olvasas/eredmeny.tsv 22. sor (külső KH6). A hiba a SECE forráslistában ma is áll (l. az azonos kulcsú pontossági sort); a számláló hatos listáján szerepel.
HAMART-001	H0779 γυμνός	SECE-GOROG-ELEM-TANU-NELKUL	MEGTALÁLT	adat	Ismert hely: olvasas/eredmeny.tsv 22. sor (külső KH6). A hiba a SECE forráslistában ma is áll (l. az azonos kulcsú pontossági sort); a számláló hatos listáján szerepel.
HAMART-001	H0779 πτωχός	SECE-GOROG-ELEM-TANU-NELKUL	MEGTALÁLT	adat	Ismert hely: olvasas/eredmeny.tsv 22. sor (külső KH6). A hiba a SECE forráslistában ma is áll (l. az azonos kulcsú pontossági sort); a számláló hatos listáján szerepel.
HAMART-001	H0779 ταπεινός	SECE-GOROG-ELEM-TANU-NELKUL	MEGTALÁLT	adat	Ismert hely: olvasas/eredmeny.tsv 22. sor (külső KH6). A hiba a SECE forráslistában ma is áll (l. az azonos kulcsú pontossági sort); a számláló hatos listáján szerepel.
HAMART-001	H7451 ἀρκέω	SECE-GOROG-ELEM-TANU-NELKUL	MEGTALÁLT	adat	Ismert hely: olvasas/eredmeny.tsv 22. sor (külső KH6). A hiba a SECE forráslistában ma is áll (l. az azonos kulcsú pontossági sort); a számláló hatos listáján szerepel.
HAMART-001	H7451 ἐχθρός	SECE-GOROG-ELEM-TANU-NELKUL	ÁLNEGATÍV	adat	Ellenőri saját mérés (az olvasói listán nem áll). konkordancia/SECE_H_teljes.tsv:7452 listájában és a lapon (:2030) ott áll; TAHOT × LXX_OS: 17 együttállás, mind a 17-ben a héber versben más ellenségszó áll (13× H0341, 2× H8130, 1× H8324, 1× H6887), az ἐχθρός annak fordítása; Macula: a H7451 egyetlen tokenje sincs ἐχθρός-hoz kötve. Ugyanaz a „hozza, de nem a szó fordításaként” eset, mint az ἰδού. A számláló rögzített ELEMEK listája nem tartalmazza.
HAMART-001	H7451 πονηρότερος	SECE-GOROG-ELEM-TANU-NELKUL	ÁLNEGATÍV	adat	Ellenőri saját mérés (az olvasói listán nem áll). konkordancia/SECE_H_teljes.tsv:7452 listájában és a lapon (:2035) ott áll; a πονηρότερ- szóalak az LXX_OS-ben 3× áll, mind Sir (nincs héber H7451), a Macula héber Bibliájában 0×: 0/621 vers. Fenntartás: az LXX_OS a fokozott alakot πονηρός lemmára veszi, ezért hogy a középfok külön „szó”-e, szerkesztői kérdés. A számláló rögzített listája nem tartalmazza.
HAMART-001	H7451 εὐαρεστέω	SECE-GOROG-ELEM-TANU-NELKUL	NEM IGAZOLT	-	Az olvasó cáfolta (2Móz 21:8 μὴ εὐαρεστήσῃ). TAHOT szerint ott H7489 áll (H7451-gyel 0/621 együttállás), a Macula szerint a רָעָה H7451 melléknév (lemma רעע): a két tanú eltér, görög szóigazítás nincs; hibának nem igazolt, a mai adat marad.
HAMART-001	H7451 ἀδίκως	SECE-GOROG-ELEM-TANU-NELKUL	NEM IGAZOLT	-	2 együttállás: Ez 13:22-ben ἀδίκως = שֶׁקֶר (a רָע-t πονηρᾶς adja); Péld 11:21-ben az ἀδίκως a רָע-mondat megfelelőjében áll, Macula-igazítás nincs; hogy ott a רָע fordítása-e, a repó adata nem dönti el.
```
