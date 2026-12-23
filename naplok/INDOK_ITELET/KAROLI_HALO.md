# GENERÁLT: naplok/INDOK_ITELET/karoli_halo.py — kézzel nem szerkesztendő
scope=adat/jeloltek.tsv Károli-szó háló összesítő sorai (HAMART-001, TEREMT-001, ALVIL-001) × teljesség-mérés és blokklisták | forras=adat/jeloltek.tsv, adat/elofordulasok.tsv, adat/karoli_strong/parok_*.tsv (modell-kimenet), konkordancia/Karoli_1908.tsv, TAHOT_kivonat.tsv, TAGNT_kivonat.tsv, adat/szoto/karoli_szotari_alak.tsv | ts=2026-12-23T08:45Z

**Mért lelet:** 94 összesítő sor, 646 vers(-előfordulás). (1) a Károli-szó nem igazolható: 1 vers. (2) a motívum saját Strong-száma mégis a versben áll: 12 vers. Lexéma: 26 sor biztos egy lexémával, 3 sor biztos, de több lexémára szétosztandó, 65 sor bizonytalan (legalább egy vers); versszinten 400 biztos, 245 bizonytalan, 1 nem a Károli-szó. 14 sor biztos lexémája tér el a mai mondattól (29 vers); ezek a vers-számok (biztos, bizonytalan, eltérő) a 12 „motívumszó a versben” verset is tartalmazzák, a soronkénti listában ezek külön állnak (nélkülük: 390 biztos, 243 bizonytalan, 27 eltérő). 10 sor ma nem nevez meg lexémát. Versszám-eltérés: 0 sor. Pozitív cél: a három Károli-hálóból 2 beépített hely áll a motívum Strong-száma nélkül (az eredetet l. lent).

Módszer: lexémát csak akkor javaslunk, ha a Károli–Strong pár a szó minden előfordulásához pontosan egy tartalmi szót ad, és (a) ugyanaz a magyar szó (szótári alak) legalább két másik versben is ugyanahhoz a lexémához párosított, vagy (b) a lexéma magyar szótári jelentésében szerepel a szó; minden más „olvasandó” („bizonytalan”). Kötőjeles összetétel és a kézi vitatott lista (Luk 6:25) mindig olvasandó. A vers szavai nem bizonyíték, mert a pár azokból választ.

Korlátok: a „biztos” gépi egyezés, nem kutatói ítélet; az (a) feltétel ugyanannak a modell-párosításnak a következetességét méri, nem független tanú (rendszeres párosítási hibát megerősít); a (b) szótári egyezés szóalak-szintű, rokon értelmű jelentést nem lát. A párosítás bizonyossága többnyire „alacsony”. Az átírás gépi (`kiejtes_szoveg.kiejtes`). A mondatok javaslatok, a szöveget a szerkesztő hagyja jóvá; a `jeloltek.tsv` nem változott. Szétosztásnál a `forras_kereses` versszámát is módosítani kell (ellenoriz.py 33. szabály), a blokkfájlt / blokk-kulcsot is bontani kell (`eszkozok/nyilt_mag_export.py` `csoport_tagjai`: a tagok a blokkból jönnek, a darabszámnak egyeznie kell), és az új soroknak saját igehely kell. TAHOT/TAGNT-ban nincs A/B betűs Strong-cella. Géppel olvasható lista: `besorolas_eltetesek.jsonl` (349 rekord: bizonytalan 243, elter 27, motivumszo_a_versben 12, nem_a_karoli_szo 1, nincs_megnevezve 66).

## Ellentmondó helyek: a javaslat és a sor mai mondata
A Tervező 17 HAMART- és 8 TEREMT-001-helyéről szóló lista a repóban nem található (keresve: `naplok/`, `adat/terv_*`, origin/main és a `claude/` ágak, `git log --all`), ezért nem vetettem össze vele. Az alábbi a generátor saját listája (a „motívumszó a versben” versek nélkül).

**HAMART-001: 14 hely** (8 sorban)
- 746. sor, 1Tim 6:9: a mai mondat G3639, a javaslat G0684
- 750. sor, Ézs 34:13: a mai mondat H2336, a javaslat H5518
- 767. sor, Hós 9:6: a mai mondat H7057, a javaslat H2336
- 767. sor, Ézs 34:13: a mai mondat H7057, a javaslat H5518
- 773. sor, Jer 48:3: a mai mondat H7701, a javaslat H7667
- 773. sor, Ézs 51:19: a mai mondat H7701, a javaslat H7667
- 778. sor, Luk 6:44: a mai mondat G0942, a javaslat G0173
- 780. sor, Ézs 58:12: a mai mondat H2723, a javaslat H6556
- 794. sor, Sir 3:47: a mai mondat H7612, a javaslat H7667
- 800. sor, Ézs 7:24: a mai mondat H7898, a javaslat H8068
- 800. sor, Ézs 7:25: a mai mondat H7898, a javaslat H8068
- 800. sor, Ézs 9:18: a mai mondat H7898, a javaslat H8068
- 800. sor, Ézs 10:17: a mai mondat H7898, a javaslat H8068
- 800. sor, Ézs 27:4: a mai mondat H7898, a javaslat H8068

**TEREMT-001: 7 hely** (2 sorban)
- 944. sor, Ez 26:20: a mai mondat H0953, a javaslat H8482
- 944. sor, Ez 31:14: a mai mondat H0953, a javaslat H8482
- 944. sor, Ez 31:16: a mai mondat H0953, a javaslat H8482
- 944. sor, Ez 32:18: a mai mondat H0953, a javaslat H8482
- 944. sor, Ez 32:24: a mai mondat H0953, a javaslat H8482
- 953. sor, Péld 22:14: a mai mondat H7745, a javaslat H6013
- 953. sor, Péld 23:27: a mai mondat H7745, a javaslat H6013

**ALVIL-001: 6 hely** (3 sorban)
- 730. sor, 2Móz 15:5: a mai mondat G0012+H8415, a javaslat H4688
- 731. sor, Ez 26:20: a mai mondat H0953+H7845, a javaslat H0953+H8482
- 731. sor, Ez 31:14: a mai mondat H0953+H7845, a javaslat H0953+H8482
- 731. sor, Ez 32:23: a mai mondat H0953+H7845, a javaslat H0953+H6900+H6913
- 731. sor, Ez 32:24: a mai mondat H0953+H7845, a javaslat H0953+H6900+H8482
- 732. sor, Ján 11:31: a mai mondat G3418+G3419+G5028+H6900+H6912+H6913, a javaslat G2799+G3419

## Motívumonkénti összesítés

### HAMART-001
- sorok: 62 (742–804); versek: 251; biztos/szétosztandó/bizonytalan sor: 19/2/41
- Strong-halmaz (a `halo=strong` proveniencia): G1311+G1944+G2671+G5351+G5356+H0056+H0127+H0423+H0779+H2403+H2555+H6093+H6975+H7451+H7843
- (1) Károli-szó a versben: mind teljesül
- megjegyzés: a szó a versben áll, de a mai `karoli_szotari_alak.tsv` nem a háló szótári alakjaira vezeti (2): 744. sor 1Kor 15:52 „romolhatatlanságban”; 784. sor Mt 11:12 „erőszakoskodnak”
- (2) a motívum Strong-száma nem áll a versben: nem teljesül 12 (vers, Strong)
  - 742. sor, Ézs 24:4: H0056 (szóalak: megromol, megromol)
  - 747. sor, Jer 42:18: H0423 (szóalak: átok)
  - 747. sor, Jer 44:12: H0423 (szóalak: átokká)
  - 754. sor, 4Móz 5:21: H0423 (szóalak: átoknak, átokká)
  - 754. sor, Dán 9:11: H0423 (szóalak: átok)
  - 754. sor, Jer 29:18: H0423 (szóalak: átokká)
  - 754. sor, Jer 42:18: H0423 (szóalak: átok)
  - 754. sor, Jer 44:12: H0423 (szóalak: átokká)
  - 754. sor, Neh 10:29: H0423 (szóalak: átok)
  - 754. sor, Zak 5:3: H0423 (szóalak: átok)
  - 754. sor, Zsolt 10:7: H0423 (szóalak: átkozódással)
  - 758. sor, 5Móz 29:20: H0423 (szóalak: átok)
- jelzés (nem hiba): szópár-tag / görög átok-, romlás-család a versben, a Strong-listán kívül: 27
  - 743. sor, 1Kor 12:3: G0331
  - 743. sor, 1Kor 16:22: G0331
  - 743. sor, Gal 1:8: G0331
  - 743. sor, Gal 1:9: G0331
  - 743. sor, Róm 9:3: G0331
  - 744. sor, 1Kor 15:52: G0862
  - 744. sor, 1Pét 1:4: G0862
  - 758. sor, ApCsel 23:12: G0332
  - 758. sor, ApCsel 23:14: G0331
  - 758. sor, ApCsel 23:14: G0332
  - 758. sor, ApCsel 23:21: G0332
  - 775. sor, Ján 19:2: G0173
  - 775. sor, Luk 6:44: G0173
  - 775. sor, Luk 8:7: G0173
  - 775. sor, Luk 8:14: G0173
  - 775. sor, Mk 4:7: G0173
  - 775. sor, Mk 4:18: G0173
  - 775. sor, Mt 7:16: G0173
  - 775. sor, Mt 7:16: G5146
  - 775. sor, Mt 13:22: G0173
  - 775. sor, Mt 27:29: G0173
  - 778. sor, Luk 6:44: G0173
  - 782. sor, Mk 14:71: G0332
  - 783. sor, Mt 7:16: G0173
  - 783. sor, Mt 7:16: G5146
  - 785. sor, Mt 26:74: G2653
  - 792. sor, Róm 3:14: G0685
- versszám (blokklista / forras_kereses / indoklás): mind egyezik
- **pozitív cél** (Károli-háló verse, beépítve, a motívum Strong-száma nélkül): 1
  - Jel 22:3: a Károli-hálóból: DT683 (D), „a Jel 22:3 beépítve, tematikus, nem lexikai jelöléssel”. Tanú: jeloltek.tsv 768. sor (forrás: F123 U1 teljesség-mérés, Károli-szó háló, egy vers (átok-csoport); a lista: naplok/F123_teljesseg_HAMART-001_blokkok.tsv (halo=karoli, blokk=átok|G2652), naplok/F123_teljesseg_HAMART-001.md; dontes_ref: DT683) · elofordulasok.tsv (igazolás: TAHOT-hatokoron-kivul; scope=manual | forras=F123 HAMART-001 új cikk, U3 (claude-opus-5-5; a jeloltek.tsv beépített sora, DT683) | ts=2026-11-05)
- az összesítő sorok versei közül beépített: —
- **negatív cél** (melyik lexéma miatt marad kint; biztos versek lexémánként): H7667 a שֶׁ֫בֶר (sever): 15; G0173 az ἄκανθα (akantha): 11; H6895 a קָבַב (kávav): 10; H8068 a שָׁמִיר (sámír): 10; H7045 a קְלָלָה (kelálá): 8; H0919 a בֶּ֫דֶק (bedek): 6; H4288 a מְחִתָּה (mechittá): 6; H2336 a חוֹחַ (chóach): 5; H5518 a סִיר (szír): 5; H6556 a פֶּ֫רֶץ (perec): 4; G0331 az ἀνάθεμα (anathema): 4; H7665 a שָׁבַר (sávar): 3; H2554 a חָמַס (chámasz): 3; G0684 az ἀπώλεια (apóleia): 2; H2040 a הָרַס (hárasz): 2; H2764 a חֵ֫רֶם (chérem): 2; H6530 a פָּרִיץ (páríc): 2; G0862 az ἄφθαρτος (afthartosz): 1; G0971 a βιάζω (biadzó): 1; H6184 az עָרִיץ (áríc): 1; G4647 a σκόλοψ (szkolopsz): 1; H8395 a תְּבוּסָה (tevúszá): 1; G2692 a καταστροφή (katasztrofé): 1; H6796 a צָנִין (cánín): 1; H5544 a סַלּוֹן (szallón): 1; G4938 a σύντριμμα (szüntrimma): 1; H0329 az אָטָד (átád): 1
- bizonytalan (lexéma nélkül): 131 vers

### TEREMT-001
- sorok: 27 (933–959); versek: 104; biztos/szétosztandó/bizonytalan sor: 7/0/20
- Strong-halmaz (a `halo=strong` proveniencia): G0012+H8415
- (1) Károli-szó a versben: mind teljesül
- (2) a motívum Strong-száma nem áll a versben: mind teljesül
- versszám (blokklista / forras_kereses / indoklás): mind egyezik
- **pozitív cél** (Károli-háló verse, beépítve, a motívum Strong-száma nélkül): 0
- az összesítő sorok versei közül beépített: —
- **negatív cél** (melyik lexéma miatt marad kint; biztos versek lexémánként): H6013 az עָמֹק (ámók): 13; H8482 a תַּחְתִּי (tachtí): 8; H0650 az אָפִיק (áfík): 7; H8639 a תַּרְדֵּמָה (tardémá): 6; G0899 a βάθος (bathosz): 5; H6009 az עָמֹק (ámók): 4; H4688 a מְצוֹלָה (mecólá): 4; H4615 a מַעֲמַקִּים (maamakkím): 2; H7290 a רָדַם (rádam): 1; G1037 a βυθός (büthosz): 1; G0901 a βαθύς (bathüsz): 1; H5994 az עֲמִיק (amík): 1; G0900 a βαθύνω (bathünó): 1; H6011 az עֹ֫מֶק (ómek): 1; H6683 a צוּלָה (cúlá): 1
- bizonytalan (lexéma nélkül): 48 vers

### ALVIL-001
- sorok: 5 (730–734); versek: 291; biztos/szétosztandó/bizonytalan sor: 0/1/4
- Strong-halmaz (a `halo=strong` proveniencia): G0086+H7585
- (1) Károli-szó a versben: nem teljesül 1
  - 734. sor, Mk 7:26: síro
- megjegyzés: a szó a versben áll, de a mai `karoli_szotari_alak.tsv` nem a háló szótári alakjaira vezeti (10): 733. sor 1Móz 50:10 „sírással”; 733. sor 2Kir 20:3 „sírással”; 733. sor Bír 21:2 „sírással”; 733. sor Ez 27:31 „sírással”; 733. sor Jóel 2:12 „sírással”; 733. sor Mal 2:13 „sírással”; 733. sor Róm 12:15 „sírókkal”; 733. sor Ézs 15:5 „sírással”; 733. sor Ézs 22:4 „sírással”; 734. sor 2Sám 1:17 „sírással”
- (2) a motívum Strong-száma nem áll a versben: mind teljesül
- versszám (blokklista / forras_kereses / indoklás): mind egyezik
  - 731. sor, külön jelöltsor miatt kivett versek: Jób 33:22, Zsolt 88:5, Ézs 14:19
  - 732. sor, külön jelöltsor miatt kivett versek: Jób 16:22
- **pozitív cél** (Károli-háló verse, beépítve, a motívum Strong-száma nélkül): 1
  - 1Kor 15:55: a háló is eléri, de hogy onnan került be, a sor forrásából nem derül ki. Tanú: jeloltek.tsv 346. sor (forrás: napló: Hadesz_Seol_kereszthivatkozas_naplo.md §Tartalmi minősítés minden jelöltre; dontes_ref: —) · elofordulasok.tsv (igazolás: TAHOT-hatokoron-kivul; scope=manual | forras=F123 ALVIL-001 új cikk (a felhasználó határdöntése, 2026-11-02; jeloltek.tsv beépítve) | ts=2026-11-02)
- az összesítő sorok versei közül beépített: —
- **negatív cél** (melyik lexéma miatt marad kint; biztos versek lexémánként): H1058 a בָּכָה (báchá): 62; G3419 a μνημεῖον (mnémeion): 24; H8415 a תְּהוֹם (tehóm): 23; G2799 a κλαίω (klaió): 23; H6913 a קֶ֫בֶר (kever): 16; G0012 az ἄβυσσος (abüsszosz): 9; G2805 a κλαυθμός (klauthmosz): 7; H0650 az אָפִיק (áfík): 7; H4688 a מְצוֹלָה (mecólá): 6; G5028 a τάφος (tafosz): 6; H5594 a סָפַד (száfad): 6; H7845 a שַׁ֫חַת (sachat): 5; H1065 a בְּכִי (bechí): 5; H0953 a בּוֹר (bór): 4; H6900 a קְבֻרָה (kevurá): 3; G3418 a μνῆμα (mnéma): 3; H8482 a תַּחְתִּי (tachtí): 3; H0953+H8482 a בּוֹר (bór) és a תַּחְתִּי (tachtí): 2; H1058+H1065 a בָּכָה (báchá) és a בְּכִי (bechí): 2; G0899 a βάθος (bathosz): 2; H4615 a מַעֲמַקִּים (maamakkím): 2; H0953+H6900+H6913 a בּוֹר (bór) és a קְבֻרָה (kevurá) és a קֶ֫בֶר (kever): 1; H0953+H6900+H8482 a בּוֹר (bór) és a קְבֻרָה (kevurá) és a תַּחְתִּי (tachtí): 1; G2799+G3419 a κλαίω (klaió) és a μνημεῖον (mnémeion): 1; G1037 a βυθός (büthosz): 1; H6011 az עֹ֫מֶק (ómek): 1; H6683 a צוּלָה (cúlá): 1
- bizonytalan (lexéma nélkül): 64 vers

## Funkción túllépő részek: típusok
- **F** — folyamatállítás: 4 előfordulás
- **M** — meta-megjegyzés (napló, másik csoport): 10 előfordulás
- **O** — ok-, illetve magyarázó állítás: 5 előfordulás
- **R** — mellékmegjegyzés más szóról vagy versről: 7 előfordulás
- **S** — motívumhatár-általánosítás: 27 előfordulás
- **V** — verdikt-/záró tagmondat: 65 előfordulás

A lexéma megnevezése (és a Károli általi fordítása) a funkció része, nem túllépés; a pontosságát a soronkénti lista méri.

## Mondatminta
- biztos, egyversű: `Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt az ἀπώλεια (apóleia) fordítása, nem a motívum szaváé.`
- biztos, többverses: `Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben az ἀπώλεια (apóleia) fordítása, nem a motívum szaváé.`
- bizonytalan, egyversű: `Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romlás” szó áll, de a motívum saját szava a versben nem áll.`
- bizonytalan, többverses: `Összesítő sor 2 versre (az első itt áll): a Károliban a „sír” szó áll, de a motívum saját szava a versekben nem áll.`
- Az előtag soronként a mai marad („(a sor igehelye a blokk egy verse áll)” HAMART/TEREMT, „(az első itt áll)” ALVIL): a `lexikon_general.py` mindkét alakot olvassa, a 33. szabály az „Összesítő sor N versre” kezdetet.
- Két változat a záró tagmondatra: **A (javasolt)**: elhagyva (a fenti alakok). **B**: megtartva: „…, ezért a vers nem tartozik a motívumhoz.” / „…, ezért egyik sem tartozik a motívumhoz.”

## Soronkénti lista

### 730. sor — ALVIL-001, 1Móz 1:2, `tehom` — 33 vers — biztos, szétosztandó
- Károli-szó: mélység
- Mai mondat: Összesítő sor 33 versre (az első itt áll): a Károli-szó ezekben a versekben a kozmikus mélység, a תְּהוֹם (tehóm) és az ἄβυσσος (abüsszosz), amelyet a Károli mélységnek fordít. A versekben a seól, illetve a hádész szava nem áll, ezért egyik sem tartozik a motívumhoz; a teljes lista a lap készítőinek módszertani naplójában.
- Túllépő rész: [O] „a kozmikus mélység”; [V] „ezért egyik sem tartozik a motívumhoz”; [M] „a teljes lista a lap készítőinek módszertani naplójában”
- Mai lexéma-állítás: G0012, H8415
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H8415 (23 vers), H4688 (1 vers), G0012 (9 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H8415`, 23 vers: 1Móz 1:2, 1Móz 7:11, 1Móz 8:2, 1Móz 49:25, 2Móz 15:8, 5Móz 33:13, Ez 26:19, Ez 31:4, Jób 28:14, Jób 38:16, Péld 3:20, Péld 8:24, Péld 8:27, Péld 8:28, Zsolt 36:7, Zsolt 71:20, Zsolt 77:17, Zsolt 78:15, Zsolt 106:9, Zsolt 135:6, Ámós 7:4, Ézs 51:10, Ézs 63:13
  - javaslat: Összesítő sor 23 versre (az első itt áll): a Károli „mélység” szava ezekben a versekben a תְּהוֹם (tehóm) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 23 előfordulás; pl. 1Móz 1:2: „mélység” → H8415 még 20 versben (1Móz 49:25, 1Móz 7:11, 1Móz 8:2)
- biztos `H4688`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): 2Móz 15:5
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „mélység” szava itt a מְצוֹלָה (mecólá) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 1 előfordulás; pl. 2Móz 15:5: „mélység” → H4688 még 5 versben (Jón 2:4, Mik 7:19, Neh 9:11)
- biztos `G0012`, 9 vers: Jel 9:1, Jel 9:2, Jel 9:11, Jel 11:7, Jel 17:8, Jel 20:1, Jel 20:3, Luk 8:31, Róm 10:7
  - javaslat: Összesítő sor 9 versre (az első itt áll): a Károli „mélység” szava ezekben a versekben az ἄβυσσος (abüsszosz) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 9 előfordulás; pl. Jel 9:1: „mélység” → G0012 még 8 versben (Jel 11:7, Jel 17:8, Jel 20:1)

### 731. sor — ALVIL-001, Ez 26:20, `verem` — 15 vers — bizonytalan
- Károli-szó: sír, mélység, koporsó
- Mai mondat: Összesítő sor 15 versre (az első itt áll): a Károli-szó ezekben a versekben a verem, a בּוֹר (bór) és a שַׁחַת (sahat), amelyet a Károli sírnak, sírgödörnek vagy mélységnek fordít. A versekben a seól, illetve a hádész szava nem áll, ezért egyik sem tartozik a motívumhoz; a teljes lista a lap készítőinek módszertani naplójában.
- Túllépő rész: [V] „ezért egyik sem tartozik a motívumhoz”; [M] „a teljes lista a lap készítőinek módszertani naplójában”
- Mai lexéma-állítás: H0953, H7845
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H0953+H8482 (2 vers), H0953+H6900+H6913 (1 vers), H0953+H6900+H8482 (1 vers), H7845 (5 vers), H0953 (4 vers); bizonytalan 2 vers; motívumszó a versben 0 vers
- biztos `H0953+H8482`, 2 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ez 26:20, Ez 31:14
  - javaslat: Összesítő sor 2 versre (az első itt áll): a Károli „sír”, illetve „mélység” szava ezekben a versekben a בּוֹר (bór) és a תַּחְתִּי (tachtí) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 5 előfordulás; pl. Ez 26:20: „sírgödör” → H0953 még 9 versben (Ez 31:14, Ez 31:16, Ez 32:18)
- biztos `H0953+H6900+H6913`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ez 32:23
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a בּוֹר (bór) és a קְבֻרָה (kevurá) és a קֶ֫בֶר (kever) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 3 előfordulás; pl. Ez 32:23: „sírja” → H6913 még 4 versben (Ez 32:22, Ez 32:25, Ez 32:26)
- biztos `H0953+H6900+H8482`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ez 32:24
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír”, illetve „mélység” szava itt a בּוֹר (bór) és a קְבֻרָה (kevurá) és a תַּחְתִּי (tachtí) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 3 előfordulás; pl. Ez 32:24: „sír” → H6900 még 4 versben (1Móz 35:20, 1Sám 10:2, Ez 32:23)
- biztos `H7845`, 5 vers: Jób 17:13, Jób 33:24, Jób 33:28, Jób 33:30, Zsolt 30:10
  - javaslat: Összesítő sor 5 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a שַׁ֫חַת (sachat) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 5 előfordulás; pl. Jób 17:13: „sír” → H7845 még 5 versben (Jób 33:22, Jób 33:24, Jób 33:28)
- biztos `H0953`, 4 vers: Péld 28:17, Zsolt 28:1, Zsolt 88:7, Zsolt 143:7
  - javaslat: Összesítő sor 4 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a בּוֹר (bór) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 4 előfordulás; pl. Péld 28:17: „sír” → H0953 még 4 versben (Zsolt 143:7, Zsolt 28:1, Zsolt 88:5)
- bizonytalan, 2 vers: Ez 32:18 (H5091: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zsolt 103:4 (H7845: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 2 versre (az első itt áll): a Károliban a „sír”, illetve „mélység”, illetve „koporsó” szó áll, de a motívum saját szava a versekben nem áll.

### 732. sor — ALVIL-001, 1Kir 13:31, `temetkezes` — 67 vers — bizonytalan
- Károli-szó: sír, koporsó
- Mai mondat: Összesítő sor 67 versre (az első itt áll): a Károli-szó ezekben a versekben a temetkezési sír, a קֶבֶר (kever) és a μνημεῖον (mnémeion), amelyet a Károli sírnak vagy koporsónak fordít. A versekben a seól, illetve a hádész szava nem áll, ezért egyik sem tartozik a motívumhoz; a teljes lista a lap készítőinek módszertani naplójában.
- Túllépő rész: [V] „ezért egyik sem tartozik a motívumhoz”; [M] „a teljes lista a lap készítőinek módszertani naplójában”
- Mai lexéma-állítás: G3418, G3419, G5028, H6900, H6912, H6913
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6913 (16 vers), H6900 (3 vers), G3418 (3 vers), G3419 (24 vers), G2799+G3419 (1 vers), G5028 (6 vers); bizonytalan 14 vers; motívumszó a versben 0 vers
- biztos `H6913`, 16 vers: 1Kir 13:31, 1Kir 14:13, 1Móz 50:5, 2Kir 22:20, 2Kir 23:16, 2Krón 34:28, 2Móz 14:11, 4Móz 19:16, Jer 5:16, Jób 5:26, Jób 10:19, Náh 1:14, Zsolt 5:10, Ézs 22:16, Ézs 53:9, Ézs 65:4
  - javaslat: Összesítő sor 16 versre (az első itt áll): a Károli „sír”, illetve „koporsó” szava ezekben a versekben a קֶ֫בֶר (kever) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 18 előfordulás; pl. 1Kir 13:31: „sír” → H6913 még 17 versben (1Kir 14:13, 1Móz 50:5, 2Kir 22:20)
- biztos `H6900`, 3 vers: 1Móz 35:20, 1Sám 10:2, Ézs 14:20
  - javaslat: Összesítő sor 3 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a קְבֻרָה (kevurá) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 4 előfordulás; pl. 1Móz 35:20: „sír” → H6900 még 4 versben (1Sám 10:2, Ez 32:23, Ez 32:24)
- biztos `G3418`, 3 vers: ApCsel 2:29, ApCsel 7:16, Luk 24:1
  - javaslat: Összesítő sor 3 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a μνῆμα (mnéma) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 3 előfordulás; pl. ApCsel 2:29: „sír” → G3418 még 2 versben (ApCsel 7:16, Luk 24:1)
- biztos `G3419`, 24 vers: ApCsel 13:29, Ján 11:17, Ján 11:38, Ján 19:41, Ján 19:42, Ján 20:1, Ján 20:2, Ján 20:3, Ján 20:4, Ján 20:6, Ján 20:8, Luk 11:44, Luk 23:55, Luk 24:2, Luk 24:9, Luk 24:12, Luk 24:22, Luk 24:24, Mk 6:29, Mk 15:46, Mk 16:3, Mt 27:52, Mt 27:53, Mt 28:8
  - javaslat: Összesítő sor 24 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a μνημεῖον (mnémeion) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 26 előfordulás; pl. ApCsel 13:29: „sír” → G3419 még 24 versben (Ján 11:17, Ján 11:31, Ján 11:38)
- biztos `G2799+G3419`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ján 11:31
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a κλαίω (klaió) és a μνημεῖον (mnémeion) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 2 előfordulás; pl. Ján 11:31: „sír” → G3419 még 24 versben (ApCsel 13:29, Ján 11:17, Ján 11:38)
- biztos `G5028`, 6 vers: Mt 23:27, Mt 27:61, Mt 27:64, Mt 27:66, Mt 28:1, Róm 3:13
  - javaslat: Összesítő sor 6 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a τάφος (tafosz) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 6 előfordulás; pl. Mt 23:27: „sír” → G5028 még 5 versben (Mt 27:61, Mt 27:64, Mt 27:66)
- bizonytalan, 14 vers: 2Kir 23:17 (H6725: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 2Sám 3:32 (H6913: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 4Móz 19:18 (H6913: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jel 11:9 (a pár nem pontosan egy tartalmi szót ad (csak grammatikai szó)); Jer 8:1 (H6913: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jer 20:17 (H6913: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ján 5:28 (G3419: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ján 12:17 (G3419: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ján 20:11 (a pár nem pontosan egy tartalmi szót ad (csak grammatikai szó)); Jób 3:22 (H6913: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 21:32 (H1430: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Luk 11:48 (G3419: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mt 23:29 (G5028: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mt 27:60 (G3419: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 14 versre (az első itt áll): a Károliban a „sír”, illetve „koporsó” szó áll, de a motívum saját szava a versekben nem áll.

### 733. sor — ALVIL-001, 1Kor 7:30, `siras` — 130 vers — bizonytalan
- Károli-szó: sír, koporsó
- Mai mondat: Összesítő sor 130 versre (az első itt áll): a Károli-szó ezekben a versekben a sírás, a בָּכָה (bákhá) és a κλαίω (klaió) igéje, amelyet a Károli sír igével fordít. A versekben a seól, illetve a hádész szava nem áll, ezért egyik sem tartozik a motívumhoz; a teljes lista a lap készítőinek módszertani naplójában.
- Túllépő rész: [V] „ezért egyik sem tartozik a motívumhoz”; [M] „a teljes lista a lap készítőinek módszertani naplójában”
- Mai lexéma-állítás: G2799, G2805, G3996, H0056, H1058, H1065, H1832, H3213, H4553, H5594
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G2799 (23 vers), H1058 (62 vers), H1058+H1065 (2 vers), H5594 (6 vers), H1065 (5 vers), G2805 (7 vers); bizonytalan 25 vers; motívumszó a versben 0 vers
- biztos `G2799`, 23 vers: 1Kor 7:30, ApCsel 9:39, ApCsel 21:13, Fil 3:18, Jak 4:9, Jak 5:1, Jel 5:4, Jel 18:15, Jel 18:19, Ján 11:33, Ján 16:20, Ján 20:13, Ján 20:15, Luk 6:21, Luk 7:38, Luk 8:52, Luk 19:41, Luk 22:62, Luk 23:28, Mk 5:39, Mk 14:72, Mk 16:10, Mt 26:75
  - javaslat: Összesítő sor 23 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a κλαίω (klaió) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 27 előfordulás; pl. 1Kor 7:30: „sír” → G2799 még 25 versben (ApCsel 21:13, ApCsel 9:39, Fil 3:18)
- biztos `H1058`, 62 vers: 1Móz 21:16, 1Móz 27:38, 1Móz 29:11, 1Móz 33:4, 1Móz 42:24, 1Móz 43:30, 1Móz 45:14, 1Móz 45:15, 1Móz 46:29, 1Móz 50:17, 1Sám 1:7, 1Sám 1:8, 1Sám 1:10, 1Sám 11:4, 1Sám 11:5, 1Sám 20:41, 1Sám 24:17, 1Sám 30:4, 2Kir 8:11, 2Kir 8:12, 2Kir 13:14, 2Kir 22:19, 2Krón 34:27, 2Sám 1:12, 2Sám 3:16, 2Sám 12:21, 2Sám 12:22, 2Sám 15:23, 2Sám 15:30, 2Sám 18:33, 4Móz 11:10, 4Móz 11:13, 4Móz 14:1, 4Móz 25:6, 5Móz 1:45, Bír 2:4, Bír 11:37, Bír 14:16, Bír 20:23, Bír 20:26, Eszt 8:3, Ezsd 3:12, Ezsd 10:1, Hós 12:4, Jer 13:17, Jer 41:6, Jer 50:4, Jóel 1:5, Jóel 2:17, Mik 1:10, Neh 1:4, Neh 8:9, Ruth 1:9, Ruth 1:14, Sir 1:2, Sir 1:16, Zsolt 69:11, Zsolt 126:6, Zsolt 137:1, Ézs 30:19, Ézs 33:7, Ézs 38:3
  - javaslat: Összesítő sor 62 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a בָּכָה (báchá) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 70 előfordulás; pl. 1Móz 21:16: „sír” → H1058 még 68 versben (1Móz 27:38, 1Móz 29:11, 1Móz 33:4)
- biztos `H1058+H1065`, 2 vers: 2Kir 20:3, Bír 21:2
  - javaslat: Összesítő sor 2 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a בָּכָה (báchá) és a בְּכִי (bechí) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 4 előfordulás; pl. 2Kir 20:3: „sír” → H1058 még 68 versben (1Móz 21:16, 1Móz 27:38, 1Móz 29:11)
- biztos `H5594`, 6 vers: Ez 24:23, Jer 4:8, Jer 16:5, Jer 49:3, Jóel 1:13, Zak 12:12
  - javaslat: Összesítő sor 6 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a סָפַד (száfad) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 6 előfordulás; pl. Ez 24:23: „sír” → H5594 még 7 versben (1Móz 50:10, 2Sám 3:31, Jer 16:5)
- biztos `H1065`, 5 vers: Jer 31:15, Jóel 2:12, Mal 2:13, Ézs 15:5, Ézs 22:4
  - javaslat: Összesítő sor 5 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a בְּכִי (bechí) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 5 előfordulás; pl. Jer 31:15: „sírás” → H1065 még 12 versben (1Móz 45:2, 2Kir 20:3, Bír 21:2)
- biztos `G2805`, 7 vers: Luk 13:28, Mt 8:12, Mt 13:42, Mt 13:50, Mt 22:13, Mt 24:51, Mt 25:30
  - javaslat: Összesítő sor 7 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a κλαυθμός (klauthmosz) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 7 előfordulás; pl. Luk 13:28: „sírás” → G2805 még 7 versben (ApCsel 20:37, Mt 13:42, Mt 13:50)
- bizonytalan, 25 vers: 1Móz 50:10 (a pár nem pontosan egy tartalmi szót ad (H3966+H4553)); 2Móz 2:6 (H1058: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 2Sám 3:31 (H4296: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 2Sám 13:36 (a pár nem pontosan egy tartalmi szót ad (H1058+H1065)); 4Móz 11:4 (H1058: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Bír 14:17 (H1058: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ez 24:16 (H5594: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ez 27:31 (H4553: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jel 5:5 (G2799: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jer 6:26 (H6213: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jer 12:11 (H0056: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 30:25 (összetett (kötőjeles) Károli-szó: egy szó párja nem fedi az összetételt); Luk 6:25 (G3996: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Luk 7:13 (G2799: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mk 5:38 (G2799: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mt 2:18 (G2355: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mt 5:4 (G3996: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Préd 12:7 (H5594: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Róm 12:15 (G2799: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Sir 2:18 (H1323: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zak 7:3 (összetett (kötőjeles) Károli-szó: egy szó párja nem fedi az összetételt); Ámós 5:16 (H5092: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 3:27 (H0578: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 15:2 (H1065: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 33:9 (H0056: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 25 versre (az első itt áll): a Károliban a „sír”, illetve „koporsó” szó áll, de a motívum saját szava a versekben nem áll.

### 734. sor — ALVIL-001, 1Kor 2:10, `egyeb` — 46 vers — bizonytalan
- Károli-szó: mélység, koporsó, sír
- Mai mondat: Összesítő sor 46 versre (az első itt áll): a Károli-szó ezekben a versekben más szavak fordítása: a tenger, a völgy és Isten gondolatainak mélysége, a siratás és a siratóének, valamint a sír és a koporsó szó egyéb előfordulásai. A versekben a seól, illetve a hádész szava nem áll, ezért egyik sem tartozik a motívumhoz; a teljes lista a lap készítőinek módszertani naplójában.
- Túllépő rész: [V] „ezért egyik sem tartozik a motívumhoz”; [M] „a teljes lista a lap készítőinek módszertani naplójában”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0899 (2 vers), G1037 (1 vers), H0650 (7 vers), H4615 (2 vers), H8482 (3 vers), H4688 (5 vers), H6011 (1 vers), H6683 (1 vers); bizonytalan 23 vers; motívumszó a versben 0 vers; nem a Károli-szó: Mk 7:26
- **figyelem:** Mk 7:26: a Károliban itt nem a csoport szava áll (az (1) ellenőrzés nem teljesül); az alábbi mondatminták erre a versre nem állnak, a javaslatok versszáma nem számolja, a sor mai versszáma (46) viszont igen.
- biztos `G0899`, 2 vers: 1Kor 2:10, Róm 11:33
  - javaslat: Összesítő sor 2 versre (az első itt áll): a Károli „mélység” szava ezekben a versekben a βάθος (bathosz) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 2 előfordulás; pl. 1Kor 2:10: G0899 glosszája „mélység” (forditasok.tsv TBESG glosszak_hu)
- biztos `G1037`, 1 vers: 2Kor 11:25
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „mélység” szava itt a βυθός (büthosz) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. 2Kor 11:25: G1037 glosszája „mélység” (forditasok.tsv TBESG glosszak_hu)
- biztos `H0650`, 7 vers: Ez 6:3, Ez 31:12, Ez 32:6, Ez 34:13, Ez 35:8, Ez 36:4, Ez 36:6
  - javaslat: Összesítő sor 7 versre (az első itt áll): a Károli „mélység” szava ezekben a versekben az אָפִיק (áfík) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 7 előfordulás; pl. Ez 6:3: „mélység” → H0650 még 6 versben (Ez 31:12, Ez 32:6, Ez 34:13)
- biztos `H4615`, 2 vers: Ez 27:34, Zsolt 130:1
  - javaslat: Összesítő sor 2 versre (az első itt áll): a Károli „mélység” szava ezekben a versekben a מַעֲמַקִּים (maamakkím) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 2 előfordulás; pl. Ez 27:34: H4615 glosszája „mélységek” (glosszak_heber_hu.tsv)
- biztos `H8482`, 3 vers: Ez 31:18, Zsolt 63:10, Ézs 44:23
  - javaslat: Összesítő sor 3 versre (az első itt áll): a Károli „mélység” szava ezekben a versekben a תַּחְתִּי (tachtí) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 3 előfordulás; pl. Ez 31:18: „mélység” → H8482 még 7 versben (Ez 26:20, Ez 31:14, Ez 31:16)
- biztos `H4688`, 5 vers: Jón 2:4, Mik 7:19, Neh 9:11, Zsolt 68:23, Zsolt 107:24
  - javaslat: Összesítő sor 5 versre (az első itt áll): a Károli „mélység” szava ezekben a versekben a מְצוֹלָה (mecólá) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 5 előfordulás; pl. Jón 2:4: „mélység” → H4688 még 5 versben (2Móz 15:5, Mik 7:19, Neh 9:11)
- biztos `H6011`, 1 vers: Péld 25:3
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „mélység” szava itt az עֹ֫מֶק (ómek) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. Péld 25:3: H6011 glosszája „mélység” (glosszak_heber_hu.tsv)
- biztos `H6683`, 1 vers: Ézs 44:27
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „mélység” szava itt a צוּלָה (cúlá) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. Ézs 44:27: H6683 glosszája „mélység” (glosszak_heber_hu.tsv)
- bizonytalan, 23 vers: 1Móz 50:26 (H0727: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 2Sám 1:17 (H6969: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 2Sám 22:17 (H7227: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ef 3:18 (G5311: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ez 32:16 (H6969: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jel 2:24 (a szónak nem minden előfordulásához van Károli–Strong párosítás); Jób 6:27 (H3739: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 11:7 (H2714: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 12:22 (H6013: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 16:20 (H1811: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 21:33 (H5158: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 40:8 (H2934: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Luk 7:14 (G4673: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mik 2:4 (H5091: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mt 18:6 (G3989: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mt 24:30 (G2875: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mt 28:2 (a szónak nem minden előfordulásához van Károli–Strong párosítás); Préd 7:24 (H6013: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Róm 8:38 (a szónak nem minden előfordulásához van Károli–Strong párosítás); Zsolt 95:4 (H4278: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zsolt 119:28 (H1811: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ámós 5:1 (H7015: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 16:11 (H1993: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 23 versre (az első itt áll): a Károliban a „koporsó”, illetve „sír”, illetve „mélység” szó áll, de a motívum saját szava a versekben nem áll. (figyelem: Mk 7:26 nem tartozik ebbe: ott nem a Károli-szó áll)

### 742. sor — HAMART-001, 1Kir 11:27, `romlás|osztálytalan` — 86 vers — bizonytalan
- Károli-szó: romlás, elront, megront, romol, megromol
- Mai mondat: Összesítő sor 86 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava áll bennük, de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót. A versekben a kritérium egyik szava sem áll, ezért nem tartoznak a motívumba.
- Túllépő rész: [F] „de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót”; [V] „ezért nem tartoznak a motívumba”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6556 (3 vers), H0919 (6 vers), G0684 (1 vers), H7665 (3 vers), H7667 (10 vers), H2040 (2 vers), H4288 (2 vers); bizonytalan 58 vers; motívumszó a versben 1 vers
- **a motívum Strong-száma áll a versben, ezért itt nincs mondatjavaslat** (a „nem a motívum szaváé” / „saját szava nem áll” fordulat nem igaz volna; olvasandó): Ézs 24:4 (H0056)
- biztos `H6556`, 3 vers: 1Kir 11:27, 2Sám 6:8, Neh 6:1
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a פֶּ֫רֶץ (perec) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 3 előfordulás; pl. 1Kir 11:27: „romlás” → H6556 még 3 versben (2Sám 6:8, Neh 6:1, Ézs 58:12)
- biztos `H0919`, 6 vers: 2Kir 12:5, 2Kir 12:6, 2Kir 12:7, 2Kir 12:8, 2Kir 12:12, 2Kir 22:5
  - javaslat: Összesítő sor 6 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a בֶּ֫דֶק (bedek) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 8 előfordulás; pl. 2Kir 12:5: „romlás” → H0919 még 5 versben (2Kir 12:12, 2Kir 12:6, 2Kir 12:7)
- biztos `G0684`, 1 vers: 2Pét 2:3
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt az ἀπώλεια (apóleia) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 1 előfordulás; pl. 2Pét 2:3: „romlás” → G0684 még 2 versben (1Tim 6:9, 2Pét 3:7)
- biztos `H7665`, 3 vers: Dán 11:4, Dán 11:20, Péld 6:15
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „megront” szava ezekben a versekben a שָׁבַר (sávar) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 3 előfordulás; pl. Dán 11:4: „megrontatik” → H7665 még 2 versben (Dán 11:20, Péld 6:15)
- biztos `H7667`, 10 vers: Ez 32:9, Jer 10:19, Jer 50:22, Jer 51:54, Sir 2:11, Sir 2:13, Sir 3:48, Zsolt 60:4, Ézs 30:13, Ézs 30:26
  - javaslat: Összesítő sor 10 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a שֶׁ֫בֶר (sever) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 10 előfordulás; pl. Ez 32:9: „romlás” → H7667 még 22 versben (Jer 10:19, Jer 48:3, Jer 4:6)
- biztos `H2040`, 2 vers: Jer 45:4, Péld 29:4
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „elront” szava ezekben a versekben a הָרַס (hárasz) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 2 előfordulás; pl. Jer 45:4: „elront” → H2040 még 3 versben (1Krón 20:1, Mal 1:4, Péld 29:4)
- biztos `H4288`, 2 vers: Péld 10:14, Péld 10:29
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a מְחִתָּה (mechittá) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 2 előfordulás; pl. Péld 10:14: „romlás” → H4288 még 5 versben (Péld 10:15, Péld 10:29, Péld 13:3)
- bizonytalan, 58 vers: 1Kir 15:13 (H3772: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 1Krón 2:7 (H5916: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 1Sám 2:4 (H2844: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 1Sám 2:10 (H5181: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 2Krón 14:3 (H5493: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 2Krón 15:16 (H3772: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 2Krón 23:17 (H5422: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 2Krón 28:23 (H3782: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 2Krón 30:14 (H5493: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 2Krón 33:3 (H5422: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 2Móz 31:14 (H2490: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 3Móz 22:9 (H2490: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Dán 7:25 (H1080: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Dán 11:26 (H7665: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ez 26:15 (H4658: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ezsd 9:14 (H6565: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Hós 13:14 (H6987: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jak 2:9 (G3848: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jer 8:21 (H7665: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jer 31:32 (H6565: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jer 46:21 (H0343: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jer 49:21 (H5307: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ján 7:23 (G3089: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 19:10 (H5422: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 30:13 (H5420: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 31:3 (a szónak nem minden előfordulásához van Károli–Strong párosítás); Jób 33:18 (H7845: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 34:24 (H7489: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mal 2:3 (H1605: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mal 2:10 (H2490: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mik 5:6 (H7462: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mt 5:19 (G3089: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Mt 7:27 (G4431: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Préd 12:8 (H7533: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Péld 4:16 (H3782: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Péld 11:11 (H2040: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Péld 13:20 (H7489: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Péld 19:13 (H1942: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Róm 2:27 (G3848: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Róm 16:20 (G4937: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Sir 4:10 (H7667: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zak 9:4 (H5221: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zak 11:6 (H3807: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zsolt 59:11 (a pár nem pontosan egy tartalmi szót ad (csak grammatikai szó)); Zsolt 74:21 (H1790: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zsolt 110:5 (H4272: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zsolt 119:126 (H6565: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ámós 4:1 (H7533: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 5:5 (H6555: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 7:8 (H2865: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 8:9 (H2865: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 14:25 (H7665: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 24:19 (H7489: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 30:14 (H7665: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 44:25 (H6565: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 51:6 (H2865: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 53:10 (H1792: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 57:15 (a pár nem pontosan egy tartalmi szót ad (H0854+H1793))
  - javaslat: Összesítő sor 58 versre (a sor igehelye a blokk egy verse áll): a Károliban az „elront”, illetve „megront”, illetve „romlás”, illetve „romol”, illetve „megromol” szó áll, de a motívum saját szava a versekben nem áll.

### 743. sor — HAMART-001, 1Kor 12:3, `átok|G0331` — 5 vers — bizonytalan
- Károli-szó: átkozott, átkoz, átok
- Mai mondat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a G0331 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G0331
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0331 (3 vers); bizonytalan 2 vers; motívumszó a versben 0 vers
- biztos `G0331`, 3 vers: Gal 1:8, Gal 1:9, Róm 9:3
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „átok” szava ezekben a versekben az ἀνάθεμα (anathema) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 3 előfordulás; pl. Gal 1:8: „átok” → G0331 még 3 versben (ApCsel 23:14, Gal 1:9, Róm 9:3)
  - figyelem: G0331 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.
- bizonytalan, 2 vers: 1Kor 12:3 (G0331: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 1Kor 16:22 (G0331: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban az „átkozott”, illetve „átkoz” szó áll, de a motívum saját szava a versekben nem áll.

### 744. sor — HAMART-001, 1Kor 15:52, `romlás|G0862` — 2 vers — bizonytalan
- Károli-szó: romol
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a G0862 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G0862
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0862 (1 vers); bizonytalan 1 vers; motívumszó a versben 0 vers
- biztos `G0862`, 1 vers: 1Pét 1:4
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romol” szava itt az ἄφθαρτος (afthartosz) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. 1Pét 1:4: G0862 glosszája „romolhatatlan” (forditasok.tsv TBESG glosszak_hu)
  - figyelem: G0862 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.
- bizonytalan, 1 vers: 1Kor 15:52 (G0862: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romol” szó áll, de a motívum saját szava a versben nem áll.

### 745. sor — HAMART-001, 1Móz 34:2, `erőszak|osztálytalan` — 11 vers — bizonytalan
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 11 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava áll bennük, de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót. A versekben a kritérium egyik szava sem áll, ezért nem tartoznak a motívumba.
- Túllépő rész: [F] „de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót”; [V] „ezért nem tartoznak a motívumba”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0971 (1 vers), H6184 (1 vers); bizonytalan 9 vers; motívumszó a versben 0 vers
- biztos `G0971`, 1 vers: Luk 16:16
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava itt a βιάζω (biadzó) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. Luk 16:16: G0971 glosszája „erőszakot alkalmazni” (forditasok.tsv TBESG glosszak_hu)
- biztos `H6184`, 1 vers: Ézs 25:3
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava itt az עָרִיץ (áríc) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 1 előfordulás; pl. Ézs 25:3: „erőszakos” → H6184 még 2 versben (Ézs 25:4, Ézs 29:5)
- bizonytalan, 9 vers: 1Móz 34:2 (H6031: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 1Tim 1:13 (G5197: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 5Móz 22:25 (H2388: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); ApCsel 5:26 (G0970: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Eszt 7:8 (H3533: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ez 22:10 (H6031: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ez 22:11 (H6031: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 15:20 (H6184: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Péld 19:26 (H7703: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 9 versre (a sor igehelye a blokk egy verse áll): a Károliban az „erőszak” szó áll, de a motívum saját szava a versekben nem áll.

### 746. sor — HAMART-001, 1Tim 6:9, `romlás|G3639` — 1 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a G3639 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G3639
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0684 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0684`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): 1Tim 6:9
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt az ἀπώλεια (apóleia) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 1 előfordulás; pl. 1Tim 6:9: „romlás” → G0684 még 2 versben (2Pét 2:3, 2Pét 3:7)

### 747. sor — HAMART-001, 2Kir 22:19, `átok|H7045` — 13 vers — bizonytalan
- Károli-szó: átok, átkoz
- Mai mondat: Összesítő sor 13 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a H7045 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7045
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H7045 (8 vers); bizonytalan 3 vers; motívumszó a versben 2 vers
- **a motívum Strong-száma áll a versben, ezért itt nincs mondatjavaslat** (a „nem a motívum szaváé” / „saját szava nem áll” fordulat nem igaz volna; olvasandó): Jer 42:18 (H0423; a Károli-szó a párosítás szerint: H0423); Jer 44:12 (H0423; a Károli-szó a párosítás szerint: H0423)
- biztos `H7045`, 8 vers: 2Kir 22:19, 5Móz 30:1, Jer 25:18, Jer 44:8, Jer 44:22, Jer 49:13, Péld 26:2, Zak 8:13
  - javaslat: Összesítő sor 8 versre (a sor igehelye a blokk egy verse áll): a Károli „átok” szava ezekben a versekben a קְלָלָה (kelálá) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 8 előfordulás; pl. 2Kir 22:19: „átok” → H7045 még 7 versben (5Móz 30:1, Jer 25:18, Jer 44:22)
- bizonytalan, 3 vers: 5Móz 27:13 (H7045: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jer 29:22 (H7045: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Péld 27:14 (H7045: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károliban az „átkoz”, illetve „átok” szó áll, de a motívum saját szava a versekben nem áll.

### 748. sor — HAMART-001, 2Kor 12:7, `tövis|G4647` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a G4647 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G4647
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G4647 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G4647`, 1 vers: 2Kor 12:7
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a σκόλοψ (szkolopsz) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. 2Kor 12:7: G4647 glosszája „tövis” (forditasok.tsv TBESG glosszak_hu)

### 749. sor — HAMART-001, 2Krón 22:7, `romlás|H8395` — 1 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H8395 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H8395
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H8395 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H8395`, 1 vers: 2Krón 22:7
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a תְּבוּסָה (tevúszá) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. 2Krón 22:7: H8395 glosszája „romlás” (glosszak_heber_hu.tsv)

### 750. sor — HAMART-001, 2Krón 25:18, `tövis|H2336` — 5 vers — biztos, szétosztandó
- Károli-szó: tövis
- Mai mondat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H2336 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H2336
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2336 (4 vers), H5518 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H2336`, 4 vers: 2Krón 25:18, Hós 9:6, Péld 26:9, Én 2:2
  - javaslat: Összesítő sor 4 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava ezekben a versekben a חוֹחַ (chóach) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 5 előfordulás; pl. 2Krón 25:18: „tövis” → H2336 még 4 versben (Hós 9:6, Jób 31:40, Péld 26:9)
- biztos `H5518`, 1 vers — ELTÉR a mai mondattól; a 766. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ézs 34:13
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a סִיר (szír) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 1 előfordulás; pl. Ézs 34:13: „tövis” → H5518 még 2 versben (Hós 2:5, Préd 7:6)

### 751. sor — HAMART-001, 2Móz 10:7, `romlás|H0006` — 5 vers — bizonytalan
- Károli-szó: romlás, megront, elront
- Mai mondat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H0006 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H0006
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 5 vers; motívumszó a versben 0 vers
- bizonytalan, 5 vers: 2Móz 10:7 (H4170: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Eszt 9:24 (H2000: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ez 7:26 (H1943: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jer 18:7 (H5422: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jer 31:28 (H5422: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romlás”, illetve „megront”, illetve „elront” szó áll, de a motívum saját szava a versekben nem áll.

### 752. sor — HAMART-001, 2Tim 2:14, `romlás|G2692` — 1 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a G2692 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G2692
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G2692 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G2692`, 1 vers: 2Tim 2:14
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a καταστροφή (katasztrofé) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. 2Tim 2:14: G2692 glosszája „romlás” (forditasok.tsv TBESG glosszak_hu)

### 753. sor — HAMART-001, 3Móz 22:25, `romlás|H4893` — 1 vers — bizonytalan
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H4893 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H4893
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: 3Móz 22:25 (H4893: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romlás” szó áll, de a motívum saját szava a versben nem áll.

### 754. sor — HAMART-001, 4Móz 5:21, `átok|H0423` — 8 vers — bizonytalan
- Károli-szó: átok, átkoz
- Mai mondat: Összesítő sor 8 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a H0423 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H0423
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 0 vers; motívumszó a versben 8 vers
- **a motívum Strong-száma áll a versben, ezért itt nincs mondatjavaslat** (a „nem a motívum szaváé” / „saját szava nem áll” fordulat nem igaz volna; olvasandó): 4Móz 5:21 (H0423; a Károli-szó a párosítás szerint: H0423); Dán 9:11 (H0423; a Károli-szó a párosítás szerint: H0423); Jer 29:18 (H0423; a Károli-szó a párosítás szerint: H0423); Jer 42:18 (H0423; a Károli-szó a párosítás szerint: H0423); Jer 44:12 (H0423; a Károli-szó a párosítás szerint: H0423); Neh 10:29 (H0423; a Károli-szó a párosítás szerint: H0423); Zak 5:3 (H0423; a Károli-szó a párosítás szerint: H0423); Zsolt 10:7 (H0423)

### 755. sor — HAMART-001, 4Móz 22:11, `átok|H6895` — 11 vers — bizonytalan
- Károli-szó: átkoz, megátkoz
- Mai mondat: Összesítő sor 11 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a H6895 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H6895
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6895 (10 vers); bizonytalan 1 vers; motívumszó a versben 0 vers
- biztos `H6895`, 10 vers: 4Móz 22:11, 4Móz 22:17, 4Móz 23:11, 4Móz 23:13, 4Móz 23:25, 4Móz 23:27, 4Móz 24:10, Jób 5:3, Péld 11:26, Péld 24:24
  - javaslat: Összesítő sor 10 versre (a sor igehelye a blokk egy verse áll): a Károli „átkoz”, illetve „megátkoz” szava ezekben a versekben a קָבַב (kávav) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 10 előfordulás; pl. 4Móz 22:11: „átkozd” → H6895 még 3 versben (4Móz 22:17, 4Móz 23:13, 4Móz 24:10)
- bizonytalan, 1 vers: 4Móz 23:8 (H6895: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „átkoz” szó áll, de a motívum saját szava a versben nem áll.

### 756. sor — HAMART-001, 4Móz 33:55, `tövis|H6796` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H6796 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba. Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”; [M] „Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel”
- Mai lexéma-állítás: H6796
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6796 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6796`, 1 vers: 4Móz 33:55
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a צָנִין (cánín) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. 4Móz 33:55: H6796 glosszája „tövis” (glosszak_heber_hu.tsv)

### 757. sor — HAMART-001, 5Móz 7:23, `romlás|H8045` — 1 vers — bizonytalan
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H8045 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H8045
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: 5Móz 7:23 (H4103: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romlás” szó áll, de a motívum saját szava a versben nem áll.

### 758. sor — HAMART-001, 5Móz 7:26, `átok|osztálytalan` — 15 vers — bizonytalan
- Károli-szó: átok, átkoz, átkozott, megátkoz
- Mai mondat: Összesítő sor 15 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava áll bennük, de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót. A versekben a kritérium egyik szava sem áll, ezért nem tartoznak a motívumba.
- Túllépő rész: [F] „de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót”; [V] „ezért nem tartoznak a motívumba”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2764 (2 vers), G0331 (1 vers); bizonytalan 11 vers; motívumszó a versben 1 vers
- **a motívum Strong-száma áll a versben, ezért itt nincs mondatjavaslat** (a „nem a motívum szaváé” / „saját szava nem áll” fordulat nem igaz volna; olvasandó): 5Móz 29:20 (H0423; a Károli-szó a párosítás szerint: H0423)
- biztos `H2764`, 2 vers: 5Móz 13:17, Mal 4:6
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „átok” szava ezekben a versekben a חֵ֫רֶם (chérem) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 2 előfordulás; pl. 5Móz 13:17: „átok” → H2764 még 2 versben (5Móz 7:26, Mal 4:6)
- biztos `G0331`, 1 vers: ApCsel 23:14
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átok” szava itt az ἀνάθεμα (anathema) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 1 előfordulás; pl. ApCsel 23:14: „átok” → G0331 még 3 versben (Gal 1:8, Gal 1:9, Róm 9:3)
  - figyelem: G0331 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.
- bizonytalan, 11 vers: 5Móz 7:26 (H2764: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); ApCsel 23:5 (a pár nem pontosan egy tartalmi szót ad (G2560+G4483)); ApCsel 23:12 (G0332: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); ApCsel 23:21 (G0332: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 1:11 (H1288: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 2:5 (H1288: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 2:9 (H1288: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Józs 6:18 (H2764: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Józs 7:12 (H2764: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 11:15 (H2763: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 34:2 (H2763: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 11 versre (a sor igehelye a blokk egy verse áll): a Károliban az „átok”, illetve „átkoz”, illetve „átkozott”, illetve „megátkoz” szó áll, de a motívum saját szava a versekben nem áll.

### 759. sor — HAMART-001, ApCsel 6:14, `romlás|G2647` — 2 vers — bizonytalan
- Károli-szó: elront
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a G2647 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G2647
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 2 vers; motívumszó a versben 0 vers
- bizonytalan, 2 vers: ApCsel 6:14 (G2647: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Gal 2:18 (G2647: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban az „elront” szó áll, de a motívum saját szava a versekben nem áll.

### 760. sor — HAMART-001, Bír 2:3, `tövis|osztálytalan` — 1 vers — bizonytalan
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava áll bennük, de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót. A versekben a kritérium egyik szava sem áll, ezért nem tartoznak a motívumba.
- Túllépő rész: [F] „de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót”; [V] „ezért nem tartoznak a motívumba”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Bír 2:3 (a szónak nem minden előfordulásához van Károli–Strong párosítás)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „tövis” szó áll, de a motívum saját szava a versben nem áll.

### 761. sor — HAMART-001, Bír 4:3, `erőszak|H3905` — 1 vers — bizonytalan
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H3905 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H3905
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Bír 4:3 (H2394: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „erőszak” szó áll, de a motívum saját szava a versben nem áll.

### 762. sor — HAMART-001, Dán 2:44, `romlás|H2255` — 3 vers — bizonytalan
- Károli-szó: romol, elront, megront
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H2255 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H2255
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 3 vers; motívumszó a versben 0 vers
- bizonytalan, 3 vers: Dán 2:44 (H2255: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Dán 6:26 (H2255: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ezsd 6:12 (H4049: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romol”, illetve „elront”, illetve „megront” szó áll, de a motívum saját szava a versekben nem áll.

### 763. sor — HAMART-001, Dán 11:14, `erőszak|H6530` — 2 vers — biztos
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H6530 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H6530
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6530 (2 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6530`, 2 vers: Dán 11:14, Ez 18:10
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava ezekben a versekben a פָּרִיץ (páríc) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 2 előfordulás; pl. Dán 11:14: „erőszakos” → H6530 még 2 versben (Ez 18:10, Zsolt 17:4)

### 764. sor — HAMART-001, Ez 2:6, `tövis|H5544` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H5544 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba. Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”; [M] „Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel”
- Mai lexéma-állítás: H5544
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H5544 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H5544`, 1 vers: Ez 2:6
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a סַלּוֹן (szallón) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. Ez 2:6: H5544 glosszája „tövis” (glosszak_heber_hu.tsv)

### 765. sor — HAMART-001, Ez 22:26, `erőszak|H2554` — 3 vers — biztos
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H2554 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H2554
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2554 (3 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H2554`, 3 vers: Ez 22:26, Péld 8:36, Sof 3:4
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava ezekben a versekben a חָמַס (chámasz) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 3 előfordulás; pl. Ez 22:26: „erőszak” → H2554 még 2 versben (Péld 8:36, Sof 3:4)

### 766. sor — HAMART-001, Hós 2:5, `tövis|H5518` — 3 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H5518 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H5518
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H5518 (3 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H5518`, 3 vers: Hós 2:5, Préd 7:6, Ézs 34:13
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava ezekben a versekben a סִיר (szír) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 3 előfordulás; pl. Hós 2:5: „tövis” → H5518 még 2 versben (Préd 7:6, Ézs 34:13)

### 767. sor — HAMART-001, Hós 9:6, `tövis|H7057` — 2 vers — biztos, szétosztandó
- Károli-szó: tövis
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H7057 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7057
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2336 (1 vers), H5518 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H2336`, 1 vers — ELTÉR a mai mondattól; a 750. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Hós 9:6
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a חוֹחַ (chóach) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 1 előfordulás; pl. Hós 9:6: „tövis” → H2336 még 4 versben (2Krón 25:18, Jób 31:40, Péld 26:9)
- biztos `H5518`, 1 vers — ELTÉR a mai mondattól; a 766. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ézs 34:13
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a סִיר (szír) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 1 előfordulás; pl. Ézs 34:13: „tövis” → H5518 még 2 versben (Hós 2:5, Préd 7:6)

### 769. sor — HAMART-001, Jer 19:8, `romlás|H8047` — 1 vers — bizonytalan
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H8047 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H8047
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Jer 19:8 (H4347: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romlás” szó áll, de a motívum saját szava a versben nem áll.

### 770. sor — HAMART-001, Jer 22:17, `erőszak|H4835` — 1 vers — bizonytalan
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H4835 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba. Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”; [M] „Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel”
- Mai lexéma-állítás: H4835
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Jer 22:17 (H4835: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „erőszak” szó áll, de a motívum saját szava a versben nem áll.

### 771. sor — HAMART-001, Jer 46:16, `erőszak|H3238` — 2 vers — bizonytalan
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H3238 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H3238
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 2 vers; motívumszó a versben 0 vers
- bizonytalan, 2 vers: Jer 46:16 (H3238: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Sof 3:1 (H3238: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban az „erőszak” szó áll, de a motívum saját szava a versekben nem áll.

### 772. sor — HAMART-001, Jer 47:4, `romlás|H7703` — 1 vers — bizonytalan
- Károli-szó: elront
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H7703 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7703
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Jer 47:4 (H7703: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „elront” szó áll, de a motívum saját szava a versben nem áll.

### 773. sor — HAMART-001, Jer 48:3, `romlás|H7701` — 3 vers — bizonytalan
- Károli-szó: romlás
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H7701 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7701
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H7667 (2 vers); bizonytalan 1 vers; motívumszó a versben 0 vers
- biztos `H7667`, 2 vers — ELTÉR a mai mondattól; a 790. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Jer 48:3, Ézs 51:19
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a שֶׁ֫בֶר (sever) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 2 előfordulás; pl. Jer 48:3: „romlás” → H7667 még 22 versben (Ez 32:9, Jer 10:19, Jer 4:6)
- bizonytalan, 1 vers: Ézs 22:4 (H7701: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romlás” szó áll, de a motívum saját szava a versben nem áll.

### 774. sor — HAMART-001, Ján 7:49, `átok|G6035` — 1 vers — bizonytalan
- Károli-szó: átkoz
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a farizeusok mondják a sokaságról, hogy „átkozott”. A Textus Receptusban itt az átkozott szava (ἐπικατάρατος, epikataratosz) áll, a kritikai kiadásban rokon alak (ἐπάρατος, eparatosz); ez emberi átkozódás, a genezisi láncra való visszautalás nélkül, ezért a vers nem tartozik a motívumba.
- Túllépő rész: [O] „a farizeusok mondják a sokaságról, hogy „átkozott””; [O] „ez emberi átkozódás, a genezisi láncra való visszautalás nélkül”
- Mai lexéma-állítás: G6035
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Ján 7:49 (G1510: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „átkoz” szó áll, de a motívum saját szava a versben nem áll.

### 775. sor — HAMART-001, Ján 19:2, `tövis|G0173` — 9 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 9 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben az ἄκανθα (akantha, „tövis”) fordítása, a bogáncs szava nélkül; egymagában a tövis szava nem a motívum szava. A Mt 7:16-ban a bogáncs szava is áll, de a vers nem utal vissza a láncra (l. a következő sort).
- Túllépő rész: [O] „egymagában a tövis szava nem a motívum szava”; [R] „A Mt 7:16-ban a bogáncs szava is áll, de a vers nem utal vissza a láncra (l. a következő sort)”
- Mai lexéma-állítás: G0173
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0173 (9 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0173`, 9 vers: Ján 19:2, Luk 6:44, Luk 8:7, Luk 8:14, Mk 4:7, Mk 4:18, Mt 7:16, Mt 13:22, Mt 27:29
  - javaslat: Összesítő sor 9 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava ezekben a versekben az ἄκανθα (akantha) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 11 előfordulás; pl. Ján 19:2: „tövis” → G0173 még 10 versben (Luk 6:44, Luk 8:14, Luk 8:7)
  - figyelem: G0173 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.

### 776. sor — HAMART-001, Ján 19:5, `tövis|G0174` — 2 vers — bizonytalan
- Károli-szó: tövis
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a G0174 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G0174
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 2 vers; motívumszó a versben 0 vers
- bizonytalan, 2 vers: Ján 19:5 (a pár nem pontosan egy tartalmi szót ad (G0174+G4735)); Mk 15:17 (G0174: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban a „tövis” szó áll, de a motívum saját szava a versekben nem áll.

### 777. sor — HAMART-001, Jób 35:9, `erőszak|H6217` — 2 vers — bizonytalan
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H6217 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H6217
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 2 vers; motívumszó a versben 0 vers
- bizonytalan, 2 vers: Jób 35:9 (H6217: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Préd 4:1 (H3581: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban az „erőszak” szó áll, de a motívum saját szava a versekben nem áll.

### 778. sor — HAMART-001, Luk 6:44, `tövis|G0942` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a G0942 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G0942
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0173 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0173`, 1 vers — ELTÉR a mai mondattól; a 775. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Luk 6:44
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt az ἄκανθα (akantha) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 1 előfordulás; pl. Luk 6:44: „tövis” → G0173 még 10 versben (Ján 19:2, Luk 8:14, Luk 8:7)
  - figyelem: G0173 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.

### 779. sor — HAMART-001, Luk 6:49, `romlás|G4485` — 1 vers — bizonytalan
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a G4485 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G4485
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Luk 6:49 (G4485: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romlás” szó áll, de a motívum saját szava a versben nem áll.

### 780. sor — HAMART-001, Mal 1:4, `romlás|H2723` — 2 vers — bizonytalan
- Károli-szó: elront, romlás
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H2723 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H2723
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6556 (1 vers); bizonytalan 1 vers; motívumszó a versben 0 vers
- biztos `H6556`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ézs 58:12
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a פֶּ֫רֶץ (perec) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 1 előfordulás; pl. Ézs 58:12: „romlás” → H6556 még 3 versben (1Kir 11:27, 2Sám 6:8, Neh 6:1)
- bizonytalan, 1 vers: Mal 1:4 (H2723: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „elront” szó áll, de a motívum saját szava a versben nem áll.

### 781. sor — HAMART-001, Mik 7:4, `tövis|H2312` — 2 vers — bizonytalan
- Károli-szó: tövis
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H2312 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba. Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”; [M] „Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel”
- Mai lexéma-állítás: H2312
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 2 vers; motívumszó a versben 0 vers
- bizonytalan, 2 vers: Mik 7:4 (H4534: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Péld 15:19 (H2312: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban a „tövis” szó áll, de a motívum saját szava a versekben nem áll.

### 782. sor — HAMART-001, Mk 14:71, `átok|G0332` — 1 vers — bizonytalan
- Károli-szó: átkoz
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a G0332 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G0332
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Mk 14:71 (G0332: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „átkoz” szó áll, de a motívum saját szava a versben nem áll.

### 783. sor — HAMART-001, Mt 7:16, `tövis|G5146` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a versben a tövis és a bogáncs görög szava együtt áll (ἄκανθα, akantha; τρίβολος, tribolosz), de a vers nem utal vissza a láncra: a tárgya a fa felismerése a gyümölcséről, nem a föld átka. A láncra való visszautalás nélkül a vers nem tartozik a motívumba.
- Túllépő rész: [O] „de a vers nem utal vissza a láncra: a tárgya a fa felismerése a gyümölcséről, nem a föld átka”; [V] „A láncra való visszautalás nélkül a vers nem tartozik a motívumba”
- Mai lexéma-állítás: G0173, G5146
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0173 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0173`, 1 vers: Mt 7:16
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt az ἄκανθα (akantha) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 1 előfordulás; pl. Mt 7:16: „tövis” → G0173 még 10 versben (Ján 19:2, Luk 6:44, Luk 8:14)
  - figyelem: G0173 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.

### 784. sor — HAMART-001, Mt 11:12, `erőszak|G0971` — 1 vers — bizonytalan
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a G0971 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba. Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”; [M] „Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel”
- Mai lexéma-állítás: G0971
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Mt 11:12 (G0971: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „erőszak” szó áll, de a motívum saját szava a versben nem áll.

### 785. sor — HAMART-001, Mt 26:74, `átok|G2653` — 1 vers — bizonytalan
- Károli-szó: átkoz
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a G2653 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G2653
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Mt 26:74 (G2653: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „átkoz” szó áll, de a motívum saját szava a versben nem áll.

### 786. sor — HAMART-001, Náh 3:1, `erőszak|H6563` — 1 vers — bizonytalan
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H6563 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H6563
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Náh 3:1 (H6563: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „erőszak” szó áll, de a motívum saját szava a versben nem áll.

### 787. sor — HAMART-001, Préd 4:1, `erőszak|H6231` — 1 vers — bizonytalan
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H6231 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H6231
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Préd 4:1 (H3581: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „erőszak” szó áll, de a motívum saját szava a versben nem áll.

### 788. sor — HAMART-001, Péld 10:15, `romlás|H4288` — 4 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 4 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H4288 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H4288
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H4288 (4 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H4288`, 4 vers: Péld 10:15, Péld 13:3, Péld 14:28, Péld 18:7
  - javaslat: Összesítő sor 4 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a מְחִתָּה (mechittá) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 4 előfordulás; pl. Péld 10:15: „romlás” → H4288 még 5 versben (Péld 10:14, Péld 10:29, Péld 13:3)

### 789. sor — HAMART-001, Péld 13:13, `romlás|H2254` — 2 vers — bizonytalan
- Károli-szó: megront, megromol
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H2254 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H2254
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 2 vers; motívumszó a versben 0 vers
- bizonytalan, 2 vers: Péld 13:13 (H2254: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 10:27 (H2254: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban a „megront”, illetve „megromol” szó áll, de a motívum saját szava a versekben nem áll.

### 790. sor — HAMART-001, Péld 17:19, `romlás|H7667` — 2 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H7667 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7667
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H7667 (2 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H7667`, 2 vers: Péld 17:19, Ámós 6:6
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a שֶׁ֫בֶר (sever) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 2 előfordulás; pl. Péld 17:19: „romlás” → H7667 még 22 versben (Ez 32:9, Jer 10:19, Jer 48:3)

### 791. sor — HAMART-001, Péld 26:28, `romlás|H4072` — 1 vers — bizonytalan
- Károli-szó: megront, romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H4072 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H4072
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Péld 26:28 (H1790: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „megront”, illetve „romlás” szó áll, de a motívum saját szava a versben nem áll.

### 792. sor — HAMART-001, Róm 3:14, `átok|G0685` — 1 vers — bizonytalan
- Károli-szó: átkoz
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a G0685 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G0685
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Róm 3:14 (G0685: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „átkoz” szó áll, de a motívum saját szava a versben nem áll.

### 793. sor — HAMART-001, Róm 3:16, `romlás|G4938` — 1 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a G4938 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G4938
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G4938 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G4938`, 1 vers: Róm 3:16
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a σύντριμμα (szüntrimma) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. Róm 3:16: G4938 glosszája „romlás” (forditasok.tsv TBESG glosszak_hu)

### 794. sor — HAMART-001, Sir 3:47, `romlás|H7612` — 1 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H7612 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7612
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H7667 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H7667`, 1 vers — ELTÉR a mai mondattól; a 790. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Sir 3:47
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a שֶׁ֫בֶר (sever) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 1 előfordulás; pl. Sir 3:47: „romlás” → H7667 még 22 versben (Ez 32:9, Jer 10:19, Jer 48:3)

### 795. sor — HAMART-001, Sof 2:9, `tövis|H2738` — 1 vers — bizonytalan
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H2738 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H2738
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Sof 2:9 (H2738: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „tövis” szó áll, de a motívum saját szava a versben nem áll.

### 796. sor — HAMART-001, Zsolt 35:8, `romlás|H7722` — 1 vers — bizonytalan
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H7722 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7722
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Zsolt 35:8 (H7722: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romlás” szó áll, de a motívum saját szava a versben nem áll.

### 797. sor — HAMART-001, Zsolt 58:10, `tövis|H0329` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H0329 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H0329
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H0329 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H0329`, 1 vers: Zsolt 58:10
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt az אָטָד (átád) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. Zsolt 58:10: H0329 glosszája „tövis” (glosszak_heber_hu.tsv)

### 798. sor — HAMART-001, Ézs 3:7, `romlás|H4384` — 1 vers — bizonytalan
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H4384 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H4384
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Ézs 3:7 (H4384: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romlás” szó áll, de a motívum saját szava a versben nem áll.

### 799. sor — HAMART-001, Ézs 7:19, `tövis|H5285` — 2 vers — bizonytalan
- Károli-szó: tövis
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H5285 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H5285
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 2 vers; motívumszó a versben 0 vers
- bizonytalan, 2 vers: Ézs 7:19 (H5285: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 55:13 (H5285: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban a „tövis” szó áll, de a motívum saját szava a versekben nem áll.

### 800. sor — HAMART-001, Ézs 7:24, `tövis|H7898` — 5 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H7898 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7898
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H8068 (5 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H8068`, 5 vers — ELTÉR a mai mondattól; a 801. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ézs 7:24, Ézs 7:25, Ézs 9:18, Ézs 10:17, Ézs 27:4
  - javaslat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava ezekben a versekben a שָׁמִיר (sámír) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 5 előfordulás; pl. Ézs 7:24: „tövis” → H8068 még 7 versben (Ézs 10:17, Ézs 27:4, Ézs 32:13)

### 801. sor — HAMART-001, Ézs 7:25, `tövis|H8068` — 5 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H8068 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H8068
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H8068 (5 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H8068`, 5 vers: Ézs 7:24, Ézs 7:25, Ézs 9:18, Ézs 10:17, Ézs 27:4
  - javaslat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava ezekben a versekben a שָׁמִיר (sámír) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 5 előfordulás; pl. Ézs 7:24: „tövis” → H8068 még 7 versben (Ézs 10:17, Ézs 27:4, Ézs 32:13)

### 802. sor — HAMART-001, Ézs 38:14, `erőszak|H6234` — 1 vers — bizonytalan
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H6234 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H6234
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Ézs 38:14 (H6234: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „erőszak” szó áll, de a motívum saját szava a versben nem áll.

### 803. sor — HAMART-001, Ézs 55:13, `tövis|H5636` — 1 vers — bizonytalan
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H5636 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H5636
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Ézs 55:13 (H5285: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „tövis” szó áll, de a motívum saját szava a versben nem áll.

### 804. sor — HAMART-001, Ézs 65:15, `átok|H7621` — 1 vers — bizonytalan
- Károli-szó: átok
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a H7621 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7621
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Ézs 65:15 (H7621: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „átok” szó áll, de a motívum saját szava a versben nem áll.

### 933. sor — TEREMT-001, 1Kir 4:29, `osztálytalan:mély` — 8 vers — bizonytalan
- Károli-szó: mély
- Mai mondat: Összesítő sor 8 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” csoportjának szava itt nem a tehómot fordítja, hanem más szót vagy körülírást; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H7290 (1 vers); bizonytalan 7 vers; motívumszó a versben 0 vers
- biztos `H7290`, 1 vers: Bír 4:21
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt a רָדַם (rádam) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. Bír 4:21: H7290 glosszája „mélyen aludni; elájulni” (glosszak_heber_hu.tsv)
- bizonytalan, 7 vers: 1Kir 4:29 (H7341: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); 3Móz 10:4 (a szónak nem minden előfordulásához van Károli–Strong párosítás); Jób 4:16 (H1827: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 13:5 (H2790: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Péld 30:19 (H3820: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zsolt 139:15 (H8482: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 42:17 (H1322: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 7 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély” szó áll, de a motívum saját szava a versekben nem áll.

### 934. sor — TEREMT-001, 1Kor 2:10, `G0899` — 6 vers — bizonytalan
- Károli-szó: mélység, mély
- Mai mondat: Összesítő sor 6 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” csoportjának szava ezekben a versekben főként a(z) βάθος (bathosz, „mélység”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: G0899
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0899 (5 vers); bizonytalan 1 vers; motívumszó a versben 0 vers
- biztos `G0899`, 5 vers: 1Kor 2:10, Luk 5:4, Mk 4:5, Mt 13:5, Róm 11:33
  - javaslat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység”, illetve „mély” szava ezekben a versekben a βάθος (bathosz) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 3 előfordulás; pl. Luk 5:4: „mély” → G0899 még 2 versben (Mk 4:5, Mt 13:5); (b) 2 előfordulás; pl. 1Kor 2:10: G0899 glosszája „mélység” (forditasok.tsv TBESG glosszak_hu)
- bizonytalan, 1 vers: Ef 3:18 (G5311: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mélység”, illetve „mély” szó áll, de a motívum saját szava a versben nem áll.

### 935. sor — TEREMT-001, 1Móz 2:21, `H8639` — 6 vers — biztos
- Károli-szó: mély
- Mai mondat: Összesítő sor 6 versre (a sor igehelye a blokk egy verse áll): a Károli „mély (álom)” szava ezekben a versekben főként a(z) תַּרְדֵּמָה (tardémá, „mély álom”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H8639
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H8639 (6 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H8639`, 6 vers: 1Móz 2:21, 1Móz 15:12, 1Sám 26:12, Jób 4:13, Jób 33:15, Ézs 29:10
  - javaslat: Összesítő sor 6 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava ezekben a versekben a תַּרְדֵּמָה (tardémá) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 6 előfordulás; pl. 1Móz 2:21: „mély” → H8639 még 5 versben (1Móz 15:12, 1Sám 26:12, Jób 33:15)

### 936. sor — TEREMT-001, 1Sám 17:49, `H2883` — 2 vers — bizonytalan
- Károli-szó: mély, örvény
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): az 1Sám 17:49-ben a Károli „mélyede” szava a טָבַע (tába, „belesüllyed”) fordítása; a Zsolt 69:3 „mély” szava a מְצוֹלָה (mecólá, „mélység”), „örvény” szava a מַעֲמַקִּים (maamakkím, „mélységek”) fordítása; az „áradat” a שִׁבֹּלֶת (sibbólet) megfelelője. A tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [R] „az „áradat” a שִׁבֹּלֶת (sibbólet) megfelelője”; [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H2883, H4615, H4688
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 2 vers; motívumszó a versben 0 vers
- bizonytalan, 2 vers: 1Sám 17:49 (H2883: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zsolt 69:3 (H4688: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély”, illetve „örvény” szó áll, de a motívum saját szava a versekben nem áll.

### 937. sor — TEREMT-001, 2Kor 11:25, `G1037` — 1 vers — biztos
- Károli-szó: mélység
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt a(z) βυθός (büthosz, „a nyílt tenger mélye”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: G1037
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G1037 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G1037`, 1 vers: 2Kor 11:25
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt a βυθός (büthosz) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. 2Kor 11:25: G1037 glosszája „mélység” (forditasok.tsv TBESG glosszak_hu)

### 938. sor — TEREMT-001, 2Sám 22:16, `osztálytalan:örvény` — 2 vers — bizonytalan
- Károli-szó: örvény
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „örvény” szava itt nem a tehómot fordítja, hanem más szót vagy körülírást; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 2 vers; motívumszó a versben 0 vers
- bizonytalan, 2 vers: 2Sám 22:16 (H0650: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zsolt 140:11 (H4113: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban az „örvény” szó áll, de a motívum saját szava a versekben nem áll.

### 939. sor — TEREMT-001, 2Sám 22:17, `osztálytalan:mélység` — 15 vers — bizonytalan
- Károli-szó: mélységes, mélység
- Mai mondat: Összesítő sor 15 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” csoportjának szava itt nem a tehómot fordítja, hanem más szót vagy körülírást; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H0650 (7 vers), H8482 (3 vers); bizonytalan 5 vers; motívumszó a versben 0 vers
- biztos `H0650`, 7 vers: Ez 6:3, Ez 31:12, Ez 32:6, Ez 34:13, Ez 35:8, Ez 36:4, Ez 36:6
  - javaslat: Összesítő sor 7 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava ezekben a versekben az אָפִיק (áfík) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 7 előfordulás; pl. Ez 6:3: „mélység” → H0650 még 6 versben (Ez 31:12, Ez 32:6, Ez 34:13)
- biztos `H8482`, 3 vers: Ez 31:18, Zsolt 63:10, Ézs 44:23
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava ezekben a versekben a תַּחְתִּי (tachtí) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 3 előfordulás; pl. Ez 31:18: „mélység” → H8482 még 7 versben (Ez 26:20, Ez 31:14, Ez 31:16)
- bizonytalan, 5 vers: 2Sám 22:17 (H7227: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 11:7 (H2714: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 40:8 (H2934: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Róm 8:38 (a szónak nem minden előfordulásához van Károli–Strong párosítás); Zsolt 86:13 (H8482: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mélységes”, illetve „mélység” szó áll, de a motívum saját szava a versekben nem áll.

### 940. sor — TEREMT-001, 3Móz 13:3, `H6013` — 15 vers — bizonytalan
- Károli-szó: mély, mélységes
- Mai mondat: Összesítő sor 15 versre (a sor igehelye a blokk egy verse áll): a Károli „mély/mélyebb” csoportjának szava ezekben a versekben főként a(z) עָמֹק (ámók, „mély”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H6013
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6013 (11 vers); bizonytalan 4 vers; motívumszó a versben 0 vers
- biztos `H6013`, 11 vers: 3Móz 13:3, 3Móz 13:4, 3Móz 13:25, 3Móz 13:30, 3Móz 13:31, 3Móz 13:34, Ez 23:32, Péld 18:4, Péld 20:5, Péld 22:14, Péld 23:27
  - javaslat: Összesítő sor 11 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava ezekben a versekben az עָמֹק (ámók) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 11 előfordulás; pl. 3Móz 13:3: „mélyebben” → H6013 még 5 versben (3Móz 13:25, 3Móz 13:30, 3Móz 13:31)
- bizonytalan, 4 vers: 3Móz 13:32 (H6013: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 11:8 (H6013: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 12:22 (H6013: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Préd 7:24 (H6013: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 4 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély”, illetve „mélységes” szó áll, de a motívum saját szava a versekben nem áll.

### 941. sor — TEREMT-001, ApCsel 20:9, `G0901` — 3 vers — bizonytalan
- Károli-szó: mély, mélység
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” csoportjának szava ezekben a versekben főként a(z) βαθύς (bathüsz, „mély”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: G0901
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0901 (1 vers); bizonytalan 2 vers; motívumszó a versben 0 vers
- biztos `G0901`, 1 vers: ApCsel 20:9
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt a βαθύς (bathüsz) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. ApCsel 20:9: G0901 glosszája „mély” (forditasok.tsv TBESG glosszak_hu)
- bizonytalan, 2 vers: Jel 2:24 (a szónak nem minden előfordulásához van Károli–Strong párosítás); Ján 4:11 (a pár nem pontosan egy tartalmi szót ad (G0901+G1510))
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély”, illetve „mélység” szó áll, de a motívum saját szava a versekben nem áll.

### 942. sor — TEREMT-001, Dán 2:22, `H5994` — 1 vers — biztos
- Károli-szó: mély
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt a(z) עֲמִיק (ámík, arámi, „mély dolog”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H5994
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H5994 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H5994`, 1 vers: Dán 2:22
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt az עֲמִיק (amík) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. Dán 2:22: H5994 glosszája „mély” (glosszak_heber_hu.tsv)

### 943. sor — TEREMT-001, Ez 23:34, `osztálytalan:fenékig` — 3 vers — bizonytalan
- Károli-szó: fenékig
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „fenékig” szava itt nem a tehómot fordítja, hanem más szót vagy körülírást; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 3 vers; motívumszó a versben 0 vers
- bizonytalan, 3 vers: Ez 23:34 (H4680: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jób 6:17 (H4725: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zsolt 137:7 (H3247: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károliban a „fenékig” szó áll, de a motívum saját szava a versekben nem áll.

### 944. sor — TEREMT-001, Ez 26:20, `H0953` — 9 vers — bizonytalan
- Károli-szó: mélység, mély, örvény
- Mai mondat: Összesítő sor 9 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” csoportjának szava ezekben a versekben főként a(z) בּוֹר (bór, „verem, gödör”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H0953
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H8482 (5 vers); bizonytalan 4 vers; motívumszó a versben 0 vers
- biztos `H8482`, 5 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ez 26:20, Ez 31:14, Ez 31:16, Ez 32:18, Ez 32:24
  - javaslat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység”, illetve „mély” szava ezekben a versekben a תַּחְתִּי (tachtí) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 5 előfordulás; pl. Ez 26:20: „mélység” → H8482 még 7 versben (Ez 31:14, Ez 31:16, Ez 31:18)
- bizonytalan, 4 vers: Péld 1:12 (H0953: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zsolt 7:16 (a szónak nem minden előfordulásához van Károli–Strong párosítás); Zsolt 88:7 (H8482: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 14:15 (H3411: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 4 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mélység”, illetve „mély”, illetve „örvény” szó áll, de a motívum saját szava a versekben nem áll.

### 945. sor — TEREMT-001, Ez 27:34, `H4615` — 3 vers — bizonytalan
- Károli-szó: mélység, mély, örvény
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” csoportjának szava ezekben a versekben főként a(z) מַעֲמַקִּים (maamakkím, „mélységek”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H4615
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H4615 (2 vers); bizonytalan 1 vers; motívumszó a versben 0 vers
- biztos `H4615`, 2 vers: Ez 27:34, Zsolt 130:1
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység”, illetve „mély” szava ezekben a versekben a מַעֲמַקִּים (maamakkím) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 2 előfordulás; pl. Ez 27:34: H4615 glosszája „mélységek” (glosszak_heber_hu.tsv)
- bizonytalan, 1 vers: Zsolt 69:3 (H4688: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély”, illetve „örvény” szó áll, de a motívum saját szava a versben nem áll.

### 946. sor — TEREMT-001, Hós 9:9, `H6009` — 7 vers — bizonytalan
- Károli-szó: mély, mélységes, mélység
- Mai mondat: Összesítő sor 7 versre (a sor igehelye a blokk egy verse áll): a Károli „mélyen” csoportjának szava ezekben a versekben főként a(z) עָמַק (ámak, „mélyre ás, mélyen tesz”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H6009
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6009 (4 vers); bizonytalan 3 vers; motívumszó a versben 0 vers
- biztos `H6009`, 4 vers: Hós 9:9, Jer 49:8, Jer 49:30, Ézs 30:33
  - javaslat: Összesítő sor 4 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava ezekben a versekben az עָמֹק (ámók) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 4 előfordulás; pl. Hós 9:9: „mély” → H6009 még 3 versben (Jer 49:30, Jer 49:8, Ézs 30:33)
- bizonytalan, 3 vers: Zsolt 92:6 (H6009: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 7:11 (H7585: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Ézs 29:15 (H6009: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély”, illetve „mélységes”, illetve „mélység” szó áll, de a motívum saját szava a versekben nem áll.

### 947. sor — TEREMT-001, Ján 4:11, `G5421` — 1 vers — bizonytalan
- Károli-szó: mély
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt a(z) βαθύς (bathüsz, „mély”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A „kút” a φρέαρ (phrear). A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [R] „A „kút” a φρέαρ (phrear)”; [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: G0901
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Ján 4:11 (a pár nem pontosan egy tartalmi szót ad (G0901+G1510))
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély” szó áll, de a motívum saját szava a versben nem áll.

### 948. sor — TEREMT-001, Jób 12:22, `H6757` — 1 vers — bizonytalan
- Károli-szó: mélységes
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélységes (titkok)” szava itt a(z) עָמֹק (ámók, „mély dolog”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H6013
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Jób 12:22 (H6013: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mélységes” szó áll, de a motívum saját szava a versben nem áll.

### 949. sor — TEREMT-001, Jób 41:31, `H4688` — 10 vers — bizonytalan
- Károli-szó: mély, mélység, örvény
- Mai mondat: Összesítő sor 10 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység/örvény” csoportjának szava ezekben a versekben főként a(z) מְצוֹלָה (mecólá, „a tenger mélye”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A Jób 41:31-ben a görög fordítás erre a szóra ἄβυσσος-t hoz, de a héberben nem a tehóm áll; a többi kilenc versben (például a Jón 2:4, a Mik 7:19 és a Neh 9:11) a görög fordítás sem ἄβυσσος-t hoz. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [R] „A Jób 41:31-ben a görög fordítás erre a szóra ἄβυσσος-t hoz, de a héberben nem a tehóm áll; a többi kilenc versben (például a Jón 2:4, a Mik 7:19 és a Neh 9:11) a görög fordítás sem ἄβυσσος-t hoz”; [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H4688
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H4688 (4 vers); bizonytalan 6 vers; motívumszó a versben 0 vers
- biztos `H4688`, 4 vers: Mik 7:19, Neh 9:11, Zsolt 68:23, Zsolt 107:24
  - javaslat: Összesítő sor 4 versre (a sor igehelye a blokk egy verse áll): a Károli „mély”, illetve „mélység” szava ezekben a versekben a מְצוֹלָה (mecólá) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 4 előfordulás; pl. Mik 7:19: „mélység” → H4688 még 5 versben (2Móz 15:5, Jón 2:4, Neh 9:11)
- bizonytalan, 6 vers: Jób 41:31 (H4688: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Jón 2:4 (H4867: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zak 10:11 (a pár nem pontosan egy tartalmi szót ad (H3605+H4688)); Zsolt 69:3 (H4688: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zsolt 69:16 (H4688: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá); Zsolt 88:7 (H8482: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 6 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély”, illetve „mélység”, illetve „örvény” szó áll, de a motívum saját szava a versekben nem áll.

### 950. sor — TEREMT-001, Luk 6:48, `G0900` — 1 vers — biztos
- Károli-szó: mély
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélyre” szava itt a(z) βαθύνω (bathünó, „mélyre ás”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: G0900
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0900 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0900`, 1 vers: Luk 6:48
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt a βαθύνω (bathünó) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. Luk 6:48: G0900 glosszája „mélyre ásni” (forditasok.tsv TBESG glosszak_hu)

### 951. sor — TEREMT-001, Mt 18:6, `G2670` — 1 vers — bizonytalan
- Károli-szó: mélység
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „(a tenger) mélysége” szava itt a(z) πέλαγος (pelagosz, „nyílt tenger”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: G3989
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Mt 18:6 (G3989: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mélység” szó áll, de a motívum saját szava a versben nem áll.

### 952. sor — TEREMT-001, Péld 9:18, `H6012` — 1 vers — bizonytalan
- Károli-szó: mély
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „(a pokol) mélye” szava itt a(z) עָמֵק (ámék, „mély”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H6012
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Péld 9:18 (H6012: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély” szó áll, de a motívum saját szava a versben nem áll.

### 953. sor — TEREMT-001, Péld 22:14, `H7745` — 2 vers — biztos
- Károli-szó: mély
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava ezekben a versekben főként a(z) שׁוּחָה (súhá, „verem”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H7745
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6013 (2 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6013`, 2 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Péld 22:14, Péld 23:27
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava ezekben a versekben az עָמֹק (ámók) fordítása, nem a motívum szaváé.
  - bizonyíték: (a) 2 előfordulás; pl. Péld 22:14: „mély” → H6013 még 4 versben (Ez 23:32, Péld 18:4, Péld 20:5)

### 954. sor — TEREMT-001, Péld 25:3, `H6011` — 1 vers — biztos
- Károli-szó: mélység
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt a(z) עֹמֶק (ómek, „mélység”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H6011
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6011 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6011`, 1 vers: Péld 25:3
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt az עֹ֫מֶק (ómek) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. Péld 25:3: H6011 glosszája „mélység” (glosszak_heber_hu.tsv)

### 955. sor — TEREMT-001, Zsolt 7:16, `H7845` — 1 vers — bizonytalan
- Károli-szó: mély
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélyre (vájja)” szava itt a(z) חָפַר (háfar, „ás”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A „verem” a שַׁחַת (sahat). A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [R] „A „verem” a שַׁחַת (sahat)”; [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H2658
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Zsolt 7:16 (a szónak nem minden előfordulásához van Károli–Strong párosítás)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély” szó áll, de a motívum saját szava a versben nem áll.

### 956. sor — TEREMT-001, Zsolt 69:16, `H0875` — 1 vers — bizonytalan
- Károli-szó: örvény
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „örvény” szava itt a(z) מְצוֹלָה (mecólá, „a tenger mélye”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A „verem” a בְּאֵר (beér). A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [R] „A „verem” a בְּאֵר (beér)”; [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H4688
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Zsolt 69:16 (H4688: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „örvény” szó áll, de a motívum saját szava a versben nem áll.

### 957. sor — TEREMT-001, Zsolt 95:4, `H4278` — 1 vers — bizonytalan
- Károli-szó: mélység
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt a(z) מֶחְקָר (mehkár, „kikutatott mély hely”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H4278
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Zsolt 95:4 (H4278: sem (a) két másik vers, sem (b) magyar szótári jelentés nem támasztja alá)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mélység” szó áll, de a motívum saját szava a versben nem áll.

### 958. sor — TEREMT-001, Zsolt 106:43, `H4355` — 1 vers — bizonytalan
- Károli-szó: mély
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélyebben” szava itt a(z) מָכַךְ (mákak, „lesüllyed”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H4355
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Zsolt 106:43 (a szónak nem minden előfordulásához van Károli–Strong párosítás)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély” szó áll, de a motívum saját szava a versben nem áll.

### 959. sor — TEREMT-001, Ézs 44:27, `H6683` — 1 vers — biztos
- Károli-szó: mélység
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Septuaginta többlete: a görög fordítás itt ἄβυσσος-t hoz, a héber szövegben viszont nem a tehóm áll, hanem a צוּלָה (cúlá, „a tenger mélye”); a Károli „mélység” szava ezt fordítja. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [R] „a Septuaginta többlete: a görög fordítás itt ἄβυσσος-t hoz”; [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6683 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6683`, 1 vers: Ézs 44:27
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt a צוּלָה (cúlá) fordítása, nem a motívum szaváé.
  - bizonyíték: (b) 1 előfordulás; pl. Ézs 44:27: H6683 glosszája „mélység” (glosszak_heber_hu.tsv)

## Nem tartozik ide
- **ANTROP-001: 11 sor** (631, 632, 633, 634, 635, 636, 637, 638, 639, 640, 641): vegyes háló (strong/szótár/LXX is). Blokkonként a CSAK Károli-hálóból jött versek (a blokklista `halok` oszlopa):
  - 631. sor, `heber_par`: 60 vers, ebből csak Károli-háló: 0
  - 632. sor, `ruah_nefes`: 5 vers, ebből csak Károli-háló: 1
  - 633. sor, `csak_pneuma`: 335 vers, ebből csak Károli-háló: 5
  - 634. sor, `csak_pszukhe`: 81 vers, ebből csak Károli-háló: 3
  - 635. sor, `csak_pneumatikosz`: 16 vers, ebből csak Károli-háló: 2
  - 636. sor, `csak_pszukhikosz`: 1 vers, ebből csak Károli-háló: 0
  - 637. sor, `nefes`: 551 vers, ebből csak Károli-háló: 151
  - 638. sor, `ruah`: 200 vers, ebből csak Károli-háló: 170
  - 639. sor, `chajja`: 359 vers, ebből csak Károli-háló: 0
  - 640. sor, `mas_heber`: 66 vers, ebből csak Károli-háló: 27
  - 641. sor, `mas_gorog`: 41 vers, ebből csak Károli-háló: 21
- **ISTENTISZT-001: 6 sor** (690, 691, 692, 693, 694, 695): vegyes háló. Blokkonként (a blokklista `halo` oszlopa):
  - 690. sor, `qara_nev_nelkul`: 246 vers, ebből csak Károli-háló: 6
  - 691. sor, `elnevezes_nev`: 126 vers, ebből csak Károli-háló: 0
  - 692. sor, `mas_lexema`: 51 vers, ebből csak Károli-háló: 27
  - 693. sor, `kulon_kontextus`: 21 vers, ebből csak Károli-háló: 0
  - 694. sor, `besem_JHVH_nelkul`: 12 vers, ebből csak Károli-háló: 0
  - 695. sor, `lxx_szenvedo_hely`: 14 vers, ebből csak Károli-háló: 0
- **TEREMT-001: 3 sor**, nem Károli-háló (szótár-háló; 961–962 Septuaginta-többlet, egyversű, nem „Összesítő” kezdetű): 960, 961, 962.
- **HAMART-001: 16 egyéb összesítő sor** (f212 2, nf63e 3, strong 4, szotar 7): 735, 736, 737, 738, 739, 740, 741, 805, 806, 807, 808, 809, 810, 811, 923, 924.
- **ALVIL-001: 3 egyenkénti (nem összesítő) Károli-hálós sor**: 720, 721, 722.

## Ellenőrzés

Opus-ellenőr köre (az ellenőr adata, nem a generátor mérése): 30 verses vak minta, a „biztos” javaslatok közül 24/25 helyes; 4 eltérést talált, mind javítva a generátorban (tesztekkel): (1) a Károli-szó minden előfordulása számít (Mt 23:29, Jer 8:21, Ez 32:23); (2) Mt 2:18 bizonytalan; (3) Mk 7:26 „síro-fenicziai” nem a „sír” szó; (4) Luk 6:25 bizonytalan. **A vak minta a régi szabállyal készült** (angol glossza-szűrővel, a javítások előtti változaton); a mostani (a)/(b) szabályon nem ismételték, a 24/25 erre nem vonatkozik.

## Besorolási módszer cikkenként

Leírás a repó fájljai alapján; semmit nem javít. „Nem állapítható meg”: a repóban nem találtam tanút.

### ALVIL-001
- Károli-háló blokkok: **szkript, Strong-halmazos elsőbbség** (nem glossza, nem párosítás): a vers az első olyan blokkba kerül (tehóm → verem → temetkezés → sírás → egyéb), amelynek valamelyik Strongja a versben áll, függetlenül attól, hogy a Károli-szó azt fordítja-e: `naplok/F123_ALVIL2_u2b.py` 38. sor (`BLOKK`) és 73. sor. Döntés: DT564 (`naplok/F123_ALVIL2_naplo.md` 28. sor körül: „a besorolás a vers Strongjai szerint, gépi”).
- Volt egy külön glossza-mintás osztályozás is (`naplok/F123_ALVIL2_karoli_osztaly.py`, kimenet `..._karoli_osztaly.tsv`), a 20 osztálytalan vers „kézzel olvasva” (`naplok/F123_teljesseg_ALVIL-001.md` 39. sor). A jelöltsorok blokkjai nem ebből, hanem az `u2b` szkriptből vannak.
- A blokkverseket ember vagy modell versenként átolvasta-e: nem állapítható meg.

### ANTROP-001
- **Szkript, a versben álló Strongok szerinti elsőbbségi osztály** (nem glossza, nem párosítás): `naplok/F123_ANTROP2_osztaly.py` 30. sor (`OSZTALYOK`), 45. sor (`osztaly`). A blokklista `halok` oszlopa mutatja a hálót; a Károli-háló versei a héber/görög Strong szerint kerülnek osztályba (ha egyik sem áll: `mas_heber`/`mas_gorog`).
- Kézi/modell versenkénti olvasás: a `naplok/F123_ANTROP2_naplo.md` csak a 12 egyenkénti jelölt elbírálását és a 11 blokk-sort rögzíti; a blokkversek átolvasására tanú nincs → nem állapítható meg.

### HAMART-001
- Károli-háló blokkok: **szkript, angol glossza-minta**: a Károli-szóalak a `reszlet` elejéről kap osztályt (átok / romlás / erőszak / tövis), majd a vers MINDEN olyan Strongja blokkot kap, amelynek glosszája az osztály mintájára illik (egy vers több blokkban is lehet; a szó és a Strong közti kapcsolatot nem vizsgálja): `naplok/F123_HAMART2_u1_blokkok.py` 30. sor (`KAROLI_OSZTALY`), 89–108. sor. Karoli–Strong párosítást nem használ.
- A „a … szót fordítja” mondat ugyanebből a szkript-sablonból ered; a záró mondatot a `naplok/F123_HAMART3_u2_adat.py` 126. és 182. sora cserélte. Döntés: DT683 (D), a Károli- és szótár-blokkok együtt elutasítva (`naplok/F123_HAMART3_naplo.md` 24. sor).
- Kézi olvasás: a `F123_HAMART3_naplo.md` 15. sora a **Strong**-blokkok gépi mintájának 42 versére mondja; a Károli-blokkok verseinek átolvasására nincs tanú → nem állapítható meg.

### ISTENTISZT-001 (külön)
- Osztályozás: **szkript, tokensorrendi Strong-minta** (`naplok/F123_ISTTELJ_meres.py` 42. sor `kifejezes`, 57. sor `osztaly`), elsőbbségi sorrend: H7121 után 8 tokenen belül H8034 → `besem_JHVH_nelkul` (ha H9003 előzi meg) vagy `elnevezes_nev`; G1941 → `epikaleo_onoma_nelkul`; H7121 + H8034 → `kulon_kontextus`; H7121 → `qara_nev_nelkul`; egyik sem → `mas_lexema`. **Nem glossza-minta, nem párosítás.**
- A Károli-háló: `segítségül`; `hív` ∧ `név`; `kiált` ∧ `név` (29–30. sor, 94–97. sor). A `mas_lexema` mondata („a Károli hív, kiált vagy segítségül szava … más héber vagy görög szót fordít”) annyiból következik a szkriptből, hogy a versben nincs H7121 és G1941; azt, hogy a Károli-szó melyik szót fordítja, a szkript nem vizsgálta, és lexémát nem nevez meg.
- A jelöltsorok szövege: `naplok/F123_TUD1B_isttelj_sorok.py` (`OSZTALY` tábla, DT681), osztályonként egy sablonmondat.
- A 2. kiadásnál újramérés szigorúbb ÚSZ-feltétellel (`naplok/F194_teljesseg_meres.py` 30. sor), de az összesítő sorok továbbra is az F123-as blokkfájlra hivatkoznak (uo. 7–8. és 11–14. sor).
- `lxx_szenvedo_hely` (14 vers): **kézzel megadott verslista**, „értelmező ítélet” (`naplok/F194_lxx_jeloltek.py` 7. és 36. sor), a LXX-híd scan verseiből; a végző modell ebben a fájlban nincs megnevezve.
- Az öt gépi osztály verseit ember vagy modell versenként átolvasta-e: nem állapítható meg.

### TEREMT-001
- **Szkript, angol glossza-minta** (mint a HAMART): `naplok/F239_U1_02_osztaly.py` 14–15. sor (`GLOSSZA`, `CSOPORT`), 41. sor; glossza-találat nélkül `osztálytalan:<csoport>`. Párosítást nem használ.
- Utána **modell-átnézés**: „A gépi lexéma-hozzárendelést versenként átnéztem; öt egyverses blokknál a ténylegesen fordított szó áll az indoklásban” (`naplok/F239_naplo.md` 8. sor; U2, `claude-opus-5-5`, uo. 5. sor). Végrehajtó: `naplok/F239_U2_jelolt_dontes.py`.

### TEREMT-002
- Károli-szó háló, teljesség-mérés, blokk- vagy összesítő sor **nincs** (nincs `teljesseg_TEREMT-002` fájl, a `jeloltek.tsv`-ben nincs „Összesítő” kezdetű TEREMT-002-sor).
- A jelöltek forrása H8414-scan, TSK, Károli-kereszthivatkozás (`jeloltek.tsv` `forras_kereses`); soronkénti minősítés a `naplok/T2_TEREMT002_minosites.tsv` (1. sor: „T2.1 minősítés, a 2026.09.25-i döntés szerint”; brief: `TEREMT002_KUTATAS_BRIEF.md` 111. sor: jelöltenkénti javaslat, döntésre). A minősítést végző modell soronként: nem állapítható meg (a brief a fő szálra Opust ír elő, 18. sor).
