# GENERÁLT: naplok/INDOK_ITELET/karoli_halo.py — kézzel nem szerkesztendő
scope=adat/jeloltek.tsv Károli-szó háló összesítő sorai (HAMART-001, TEREMT-001, ALVIL-001) × teljesség-mérés és blokklisták | forras=adat/jeloltek.tsv, adat/elofordulasok.tsv, adat/karoli_strong/parok_*.tsv (modell-kimenet), konkordancia/Karoli_1908.tsv, TAHOT_kivonat.tsv, TAGNT_kivonat.tsv, adat/szoto/karoli_szotari_alak.tsv | ts=2026-12-23T08:39Z

**Mért lelet:** 94 összesítő sor, 646 vers(-előfordulás). (1) a Károli-szó nem igazolható: 1 vers. (2) a motívum saját Strong-száma mégis a versben áll: 12 vers. Lexéma: 59 sor biztos egy lexémával, 7 sor biztos, de több lexémára szétosztandó, 28 sor bizonytalan (legalább egy vers); versszinten 516 biztos, 129 bizonytalan, 1 nem a Károli-szó. 22 sor biztos lexémája tér el a mai mondattól (38 vers); ezek a vers-számok (biztos, bizonytalan, eltérő) a 12 „motívumszó a versben” verset is tartalmazzák, a soronkénti listában ezek külön állnak (nélkülük: 505 biztos, 128 bizonytalan, 36 eltérő). 10 sor ma nem nevez meg lexémát. Versszám-eltérés: 0 sor. Pozitív cél: a három Károli-hálóból 2 beépített hely áll a motívum Strong-száma nélkül (az eredetet l. lent).

Korlátok: a „biztos” gépi egyezés (modell-párosítás + angol glossza), nem kutatói ítélet; a párosítás bizonyossága többnyire „alacsony”. Az átírás gépi (`kiejtes_szoveg.kiejtes`). A mondatok javaslatok, a szöveget a szerkesztő hagyja jóvá; a `jeloltek.tsv` nem változott. Szétosztásnál a `forras_kereses` versszámát is módosítani kell (ellenoriz.py 33. szabály), a blokkfájlt / blokk-kulcsot is bontani kell (`eszkozok/nyilt_mag_export.py` `csoport_tagjai`: a tagok a blokkból jönnek, a darabszámnak egyeznie kell), és az új soroknak saját igehely kell. TAHOT/TAGNT-ban nincs A/B betűs Strong-cella. Géppel olvasható lista: `besorolas_eltetesek.jsonl` (270 rekord: bizonytalan 128, elter 36, motivumszo_a_versben 12, nem_a_karoli_szo 1, nincs_megnevezve 93).

## Motívumonkénti összesítés

### HAMART-001
- sorok: 62 (742–804); versek: 251; biztos/szétosztandó/bizonytalan sor: 45/6/11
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
- **negatív cél** (melyik lexéma miatt marad kint; biztos versek lexémánként): H7667 a שֶׁ֫בֶר (sever): 16; H7045 a קְלָלָה (kelálá): 11; H6895 a קָבַב (kávav): 11; G0173 az ἄκανθα (akantha): 11; H8068 a שָׁמִיר (sámír): 10; H0919 a בֶּ֫דֶק (bedek): 6; H4288 a מְחִתָּה (mechittá): 6; G0331 az ἀνάθεμα (anathema): 6; H7665 a שָׁבַר (sávar): 5; H2336 a חוֹחַ (chóach): 5; H5518 a סִיר (szír): 5; H6556 a פֶּ֫רֶץ (perec): 4; H6565 a פָּרַר (párar): 4; H2040 a הָרַס (hárasz): 3; H7489 a רָעַע (ráa): 3; G0332 az ἀναθεματίζω (anathematidzó): 3; H2554 a חָמַס (chámasz): 3; H5285 a נַעֲצוּץ (naacúc): 3; G0684 az ἀπώλεια (apóleia): 2; H7665+H7667 a שָׁבַר (sávar) és a שֶׁ֫בֶר (sever): 2; H7533 a רָצַץ (rácac): 2; H2865 a חָתַת (chátat): 2; G0862 az ἄφθαρτος (afthartosz): 2; G2647 a καταλύω (katalüó): 2; H6530 a פָּרִיץ (páríc): 2; H3238 a יָנָה (jáná): 2; G0174 az ἀκάνθινος (akanthinosz): 2; H2254 a חָבַל (chával): 2; H2844 a חַת (chat): 1; H5181 a נָחֵת (náchét): 1; H3782 a כָּשַׁל (kásal): 1; H6987 a קֹטֶב (kótev): 1; H1942+H5420 a הַוָּה (havvá) és a נָתַס (nátasz): 1; G3089 a λύω (lüó): 1; H1942 a הַוָּה (havvá): 1; G4937 a συντρίβω (szüntribó): 1; H3807 a כָּתַת (kátat): 1; H1790 a דַּךְ (dach): 1; H4272 a מָחַץ (máchac): 1; H6555 a פָּרַץ (párac): 1; H1792 a דָּכָא (dáchá): 1; G0970 a βία (bia): 1; G0971 a βιάζω (biadzó): 1; G4647 a σκόλοψ (szkolopsz): 1; H8395 a תְּבוּסָה (tevúszá): 1; G2692 a καταστροφή (katasztrofé): 1; H4893 a מָשְׁחָת (máschát): 1; H6796 a צָנִין (cánín): 1; H2394 a חׇזְקָה (chozká): 1; H2255 a חֲבַל (chaval): 1; H4049 a מְגַר (megar): 1; H5544 a סַלּוֹן (szallón): 1; H4835 a מְרוּצָה (merúcá): 1; H7703 a שָׁדַד (sádad): 1; H7701 a שֹׁד (sód): 1; H6217 az עָשׁוּקִים (ásúkím): 1; G4485 a ῥῆγμα (rhégma): 1; H2040+H2723 a הָרַס (hárasz) és a חׇרְבָּה (chorbá): 1; H4534 a מְסוּכָה (meszúchá): 1; H2312 a חֵ֫דֶק (chédek): 1; G0971+G0973 a βιάζω (biadzó) és a βιαστής (biasztész): 1; G2653 a καταναθεματίζω (katanathematidzó): 1; H6563 a פֶּ֫רֶק (perek): 1; H1790+H4072 a דַּךְ (dach) és a מִדְחֶה (midche): 1; G0685 az ἀρά (ara): 1; G4938 a σύντριμμα (szüntrimma): 1; H2738 a חָרוּל (chárúl): 1; H7722 a שׁוֹאָה (sóá): 1; H0329 az אָטָד (átád): 1; H4384 a מַכְשֵׁלָה (machsélá): 1; H6234 az עׇשְׁקָה (oská): 1; H7621 a שְׁבוּעָה (sevúá): 1
- bizonytalan (lexéma nélkül): 60 vers

### TEREMT-001
- sorok: 27 (933–959); versek: 104; biztos/szétosztandó/bizonytalan sor: 14/0/13
- Strong-halmaz (a `halo=strong` proveniencia): G0012+H8415
- (1) Károli-szó a versben: mind teljesül
- (2) a motívum Strong-száma nem áll a versben: mind teljesül
- versszám (blokklista / forras_kereses / indoklás): mind egyezik
- **pozitív cél** (Károli-háló verse, beépítve, a motívum Strong-száma nélkül): 0
- az összesítő sorok versei közül beépített: —
- **negatív cél** (melyik lexéma miatt marad kint; biztos versek lexémánként): H6013 az עָמֹק (ámók): 18; H8482 a תַּחְתִּי (tachtí): 10; H4688 a מְצוֹלָה (mecólá): 8; H8639 a תַּרְדֵּמָה (tardémá): 6; H6009 az עָמֹק (ámók): 6; G0899 a βάθος (bathosz): 5; G0901 a βαθύς (bathüsz): 3; H4688+H8482 a מְצוֹלָה (mecólá) és a תַּחְתִּי (tachtí): 2; H4615 a מַעֲמַקִּים (maamakkím): 2; H2883 a טָבַע (táva): 1; G1037 a βυθός (büthosz): 1; H2714 a חֵ֫קֶר (chéker): 1; H5994 az עֲמִיק (amík): 1; H0953 a בּוֹר (bór): 1; G0900 a βαθύνω (bathünó): 1; G3989 a πέλαγος (pelagosz): 1; H6012 az עָמֵק (ámék): 1; H6011 az עֹ֫מֶק (ómek): 1; H4278 a מֶחְקָר (mechkár): 1; H6683 a צוּלָה (cúlá): 1
- bizonytalan (lexéma nélkül): 33 vers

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
- **negatív cél** (melyik lexéma miatt marad kint; biztos versek lexémánként): H1058 a בָּכָה (báchá): 67; G3419 a μνημεῖον (mnémeion): 28; G2799 a κλαίω (klaió): 27; H8415 a תְּהוֹם (tehóm): 23; H6913 a קֶ֫בֶר (kever): 20; G0012 az ἄβυσσος (abüsszosz): 9; H5594 a סָפַד (száfad): 8; G2805 a κλαυθμός (klauthmosz): 7; H4688 a מְצוֹלָה (mecólá): 6; H7845 a שַׁ֫חַת (sachat): 6; G5028 a τάφος (tafosz): 6; H1065 a בְּכִי (bechí): 6; H0953 a בּוֹר (bór): 4; H6900 a קְבֻרָה (kevurá): 3; G3418 a μνῆμα (mnéma): 3; H1058+H1065 a בָּכָה (báchá) és a בְּכִי (bechí): 2; H0056 az אָבַל (ával): 2; G0899 a βάθος (bathosz): 2; H4615 a מַעֲמַקִּים (maamakkím): 2; H6013 az עָמֹק (ámók): 2; H1811 a דָּלַף (dálaf): 2; H0953+H6900+H6913 a בּוֹר (bór) és a קְבֻרָה (kevurá) és a קֶ֫בֶר (kever): 1; H6725+H6913 a צִיּוּן (cijjún) és a קֶ֫בֶר (kever): 1; H1430+H6913 a גָּדִישׁ (gádís) és a קֶ֫בֶר (kever): 1; G3419+G5028 a μνημεῖον (mnémeion) és a τάφος (tafosz): 1; H4553+H5594 a מִסְפֵּד (miszpéd) és a סָפַד (száfad): 1; H1058+H4553 a בָּכָה (báchá) és a מִסְפֵּד (miszpéd): 1; G3996 a πενθέω (pentheó): 1; H5092 a נְהִי (nehí): 1; H0578 az אָנָה (áná): 1; H0727 az אֲרוֹן (arón): 1; G1037 a βυθός (büthosz): 1; H6969+H7015 a קִינֵן (kínén) és a קִינָה (kíná): 1; G4673 a σορός (szorosz): 1; H5091 a נָהָה (náhá): 1; G3989 a πέλαγος (pelagosz): 1; G2875 a κόπτω (koptó): 1; H6011 az עֹ֫מֶק (ómek): 1; H4278 a מֶחְקָר (mechkár): 1; H7015 a קִינָה (kíná): 1; H6683 a צוּלָה (cúlá): 1
- bizonytalan (lexéma nélkül): 35 vers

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
- biztos `H4688`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): 2Móz 15:5
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „mélység” szava itt a מְצוֹלָה (mecólá) fordítása, nem a motívum szaváé.
- biztos `G0012`, 9 vers: Jel 9:1, Jel 9:2, Jel 9:11, Jel 11:7, Jel 17:8, Jel 20:1, Jel 20:3, Luk 8:31, Róm 10:7
  - javaslat: Összesítő sor 9 versre (az első itt áll): a Károli „mélység” szava ezekben a versekben az ἄβυσσος (abüsszosz) fordítása, nem a motívum szaváé.

### 731. sor — ALVIL-001, Ez 26:20, `verem` — 15 vers — bizonytalan
- Károli-szó: sír, mélység, koporsó
- Mai mondat: Összesítő sor 15 versre (az első itt áll): a Károli-szó ezekben a versekben a verem, a בּוֹר (bór) és a שַׁחַת (sahat), amelyet a Károli sírnak, sírgödörnek vagy mélységnek fordít. A versekben a seól, illetve a hádész szava nem áll, ezért egyik sem tartozik a motívumhoz; a teljes lista a lap készítőinek módszertani naplójában.
- Túllépő rész: [V] „ezért egyik sem tartozik a motívumhoz”; [M] „a teljes lista a lap készítőinek módszertani naplójában”
- Mai lexéma-állítás: H0953, H7845
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H0953+H6900+H6913 (1 vers), H7845 (6 vers), H0953 (4 vers); bizonytalan 4 vers; motívumszó a versben 0 vers
- biztos `H0953+H6900+H6913`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ez 32:23
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a בּוֹר (bór) és a קְבֻרָה (kevurá) és a קֶ֫בֶר (kever) fordítása, nem a motívum szaváé.
- biztos `H7845`, 6 vers: Jób 17:13, Jób 33:24, Jób 33:28, Jób 33:30, Zsolt 30:10, Zsolt 103:4
  - javaslat: Összesítő sor 6 versre (az első itt áll): a Károli „sír”, illetve „koporsó” szava ezekben a versekben a שַׁ֫חַת (sachat) fordítása, nem a motívum szaváé.
- biztos `H0953`, 4 vers: Péld 28:17, Zsolt 28:1, Zsolt 88:7, Zsolt 143:7
  - javaslat: Összesítő sor 4 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a בּוֹר (bór) fordítása, nem a motívum szaváé.
- bizonytalan, 4 vers: Ez 26:20 (a párosítás H8482 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 31:14 (a párosítás H8482 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 32:18 (a párosítás H5091 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 32:24 (a párosítás H8482 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 4 versre (az első itt áll): a Károliban a „sír”, illetve „mélység” szó áll, de a motívum saját szava a versekben nem áll.

### 732. sor — ALVIL-001, 1Kir 13:31, `temetkezes` — 67 vers — bizonytalan
- Károli-szó: sír, koporsó
- Mai mondat: Összesítő sor 67 versre (az első itt áll): a Károli-szó ezekben a versekben a temetkezési sír, a קֶבֶר (kever) és a μνημεῖον (mnémeion), amelyet a Károli sírnak vagy koporsónak fordít. A versekben a seól, illetve a hádész szava nem áll, ezért egyik sem tartozik a motívumhoz; a teljes lista a lap készítőinek módszertani naplójában.
- Túllépő rész: [V] „ezért egyik sem tartozik a motívumhoz”; [M] „a teljes lista a lap készítőinek módszertani naplójában”
- Mai lexéma-állítás: G3418, G3419, G5028, H6900, H6912, H6913
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6913 (20 vers), H6900 (3 vers), H6725+H6913 (1 vers), G3418 (3 vers), G3419 (28 vers), H1430+H6913 (1 vers), G5028 (6 vers), G3419+G5028 (1 vers); bizonytalan 4 vers; motívumszó a versben 0 vers
- biztos `H6913`, 20 vers: 1Kir 13:31, 1Kir 14:13, 1Móz 50:5, 2Kir 22:20, 2Kir 23:16, 2Krón 34:28, 2Móz 14:11, 4Móz 19:16, 4Móz 19:18, Jer 5:16, Jer 8:1, Jer 20:17, Jób 3:22, Jób 5:26, Jób 10:19, Náh 1:14, Zsolt 5:10, Ézs 22:16, Ézs 53:9, Ézs 65:4
  - javaslat: Összesítő sor 20 versre (az első itt áll): a Károli „sír”, illetve „koporsó” szava ezekben a versekben a קֶ֫בֶר (kever) fordítása, nem a motívum szaváé.
- biztos `H6900`, 3 vers: 1Móz 35:20, 1Sám 10:2, Ézs 14:20
  - javaslat: Összesítő sor 3 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a קְבֻרָה (kevurá) fordítása, nem a motívum szaváé.
- biztos `H6725+H6913`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): 2Kir 23:17
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a צִיּוּן (cijjún) és a קֶ֫בֶר (kever) fordítása, nem a motívum szaváé.
- biztos `G3418`, 3 vers: ApCsel 2:29, ApCsel 7:16, Luk 24:1
  - javaslat: Összesítő sor 3 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a μνῆμα (mnéma) fordítása, nem a motívum szaváé.
- biztos `G3419`, 28 vers: ApCsel 13:29, Ján 5:28, Ján 11:17, Ján 11:38, Ján 12:17, Ján 19:41, Ján 19:42, Ján 20:1, Ján 20:2, Ján 20:3, Ján 20:4, Ján 20:6, Ján 20:8, Luk 11:44, Luk 11:48, Luk 23:55, Luk 24:2, Luk 24:9, Luk 24:12, Luk 24:22, Luk 24:24, Mk 6:29, Mk 15:46, Mk 16:3, Mt 27:52, Mt 27:53, Mt 27:60, Mt 28:8
  - javaslat: Összesítő sor 28 versre (az első itt áll): a Károli „sír”, illetve „koporsó” szava ezekben a versekben a μνημεῖον (mnémeion) fordítása, nem a motívum szaváé.
- biztos `H1430+H6913`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Jób 21:32
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a גָּדִישׁ (gádís) és a קֶ֫בֶר (kever) fordítása, nem a motívum szaváé.
- biztos `G5028`, 6 vers: Mt 23:27, Mt 27:61, Mt 27:64, Mt 27:66, Mt 28:1, Róm 3:13
  - javaslat: Összesítő sor 6 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a τάφος (tafosz) fordítása, nem a motívum szaváé.
- biztos `G3419+G5028`, 1 vers: Mt 23:29
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a μνημεῖον (mnémeion) és a τάφος (tafosz) fordítása, nem a motívum szaváé.
- bizonytalan, 4 vers: 2Sám 3:32 (a párosítás H1058 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jel 11:9 (a párosítás G1519 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ján 11:31 (a párosítás G2799 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ján 20:11 (a párosítás G4314 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 4 versre (az első itt áll): a Károliban a „sír”, illetve „koporsó” szó áll, de a motívum saját szava a versekben nem áll.

### 733. sor — ALVIL-001, 1Kor 7:30, `siras` — 130 vers — bizonytalan
- Károli-szó: sír, koporsó
- Mai mondat: Összesítő sor 130 versre (az első itt áll): a Károli-szó ezekben a versekben a sírás, a בָּכָה (bákhá) és a κλαίω (klaió) igéje, amelyet a Károli sír igével fordít. A versekben a seól, illetve a hádész szava nem áll, ezért egyik sem tartozik a motívumhoz; a teljes lista a lap készítőinek módszertani naplójában.
- Túllépő rész: [V] „ezért egyik sem tartozik a motívumhoz”; [M] „a teljes lista a lap készítőinek módszertani naplójában”
- Mai lexéma-állítás: G2799, G2805, G3996, H0056, H1058, H1065, H1832, H3213, H4553, H5594
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G2799 (27 vers), H1058 (67 vers), H4553+H5594 (1 vers), H1058+H1065 (2 vers), H5594 (8 vers), H1058+H4553 (1 vers), H0056 (2 vers), H1065 (6 vers), G2805 (7 vers), G3996 (1 vers), H5092 (1 vers), H0578 (1 vers); bizonytalan 6 vers; motívumszó a versben 0 vers
- biztos `G2799`, 27 vers: 1Kor 7:30, ApCsel 9:39, ApCsel 21:13, Fil 3:18, Jak 4:9, Jak 5:1, Jel 5:4, Jel 5:5, Jel 18:15, Jel 18:19, Ján 11:33, Ján 16:20, Ján 20:13, Ján 20:15, Luk 6:21, Luk 7:13, Luk 7:38, Luk 8:52, Luk 19:41, Luk 22:62, Luk 23:28, Mk 5:38, Mk 5:39, Mk 14:72, Mk 16:10, Mt 26:75, Róm 12:15
  - javaslat: Összesítő sor 27 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a κλαίω (klaió) fordítása, nem a motívum szaváé.
- biztos `H1058`, 67 vers: 1Móz 21:16, 1Móz 27:38, 1Móz 29:11, 1Móz 33:4, 1Móz 42:24, 1Móz 43:30, 1Móz 45:14, 1Móz 45:15, 1Móz 46:29, 1Móz 50:17, 1Sám 1:7, 1Sám 1:8, 1Sám 1:10, 1Sám 11:4, 1Sám 11:5, 1Sám 20:41, 1Sám 24:17, 1Sám 30:4, 2Kir 8:11, 2Kir 8:12, 2Kir 13:14, 2Kir 22:19, 2Krón 34:27, 2Móz 2:6, 2Sám 1:12, 2Sám 3:16, 2Sám 12:21, 2Sám 12:22, 2Sám 15:23, 2Sám 15:30, 2Sám 18:33, 4Móz 11:4, 4Móz 11:10, 4Móz 11:13, 4Móz 14:1, 4Móz 25:6, 5Móz 1:45, Bír 2:4, Bír 11:37, Bír 14:16, Bír 14:17, Bír 20:23, Bír 20:26, Eszt 8:3, Ezsd 3:12, Ezsd 10:1, Hós 12:4, Jer 13:17, Jer 41:6, Jer 50:4, Jób 30:25, Jóel 1:5, Jóel 2:17, Mik 1:10, Neh 1:4, Neh 8:9, Ruth 1:9, Ruth 1:14, Sir 1:2, Sir 1:16, Zak 7:3, Zsolt 69:11, Zsolt 126:6, Zsolt 137:1, Ézs 30:19, Ézs 33:7, Ézs 38:3
  - javaslat: Összesítő sor 67 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a בָּכָה (báchá) fordítása, nem a motívum szaváé.
- biztos `H4553+H5594`, 1 vers: 1Móz 50:10
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a מִסְפֵּד (miszpéd) és a סָפַד (száfad) fordítása, nem a motívum szaváé.
- biztos `H1058+H1065`, 2 vers: 2Kir 20:3, Bír 21:2
  - javaslat: Összesítő sor 2 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a בָּכָה (báchá) és a בְּכִי (bechí) fordítása, nem a motívum szaváé.
- biztos `H5594`, 8 vers: Ez 24:16, Ez 24:23, Jer 4:8, Jer 16:5, Jer 49:3, Jóel 1:13, Préd 12:7, Zak 12:12
  - javaslat: Összesítő sor 8 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a סָפַד (száfad) fordítása, nem a motívum szaváé.
- biztos `H1058+H4553`, 1 vers: Ez 27:31
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a בָּכָה (báchá) és a מִסְפֵּד (miszpéd) fordítása, nem a motívum szaváé.
- biztos `H0056`, 2 vers: Jer 12:11, Ézs 33:9
  - javaslat: Összesítő sor 2 versre (az első itt áll): a Károli „sír” szava ezekben a versekben az אָבַל (ával) fordítása, nem a motívum szaváé.
- biztos `H1065`, 6 vers: Jer 31:15, Jóel 2:12, Mal 2:13, Ézs 15:2, Ézs 15:5, Ézs 22:4
  - javaslat: Összesítő sor 6 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a בְּכִי (bechí) fordítása, nem a motívum szaváé.
- biztos `G2805`, 7 vers: Luk 13:28, Mt 8:12, Mt 13:42, Mt 13:50, Mt 22:13, Mt 24:51, Mt 25:30
  - javaslat: Összesítő sor 7 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a κλαυθμός (klauthmosz) fordítása, nem a motívum szaváé.
- biztos `G3996`, 1 vers: Mt 5:4
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a πενθέω (pentheó) fordítása, nem a motívum szaváé.
- biztos `H5092`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ámós 5:16
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a נְהִי (nehí) fordítása, nem a motívum szaváé.
- biztos `H0578`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ézs 3:27
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt az אָנָה (áná) fordítása, nem a motívum szaváé.
- bizonytalan, 6 vers: 2Sám 3:31 (a párosítás H4296 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 2Sám 13:36 (több egyező szó: H1058+H1065); Jer 6:26 (a párosítás H6213 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Luk 6:25 (vitatható: „sírni és jajgatni” — πενθήσετε καὶ κλαύσετε, a „sírni” szóhoz rendelt görög szó nem dönthető el (Opus-ellenőr)); Mt 2:18 (összetett (kötőjeles) Károli-szó, a versben több szóba jöhető eredeti szó áll); Sir 2:18 (a párosítás H1323 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 6 versre (az első itt áll): a Károliban a „sír”, illetve „koporsó” szó áll, de a motívum saját szava a versekben nem áll.

### 734. sor — ALVIL-001, 1Kor 2:10, `egyeb` — 46 vers — bizonytalan
- Károli-szó: mélység, koporsó, sír
- Mai mondat: Összesítő sor 46 versre (az első itt áll): a Károli-szó ezekben a versekben más szavak fordítása: a tenger, a völgy és Isten gondolatainak mélysége, a siratás és a siratóének, valamint a sír és a koporsó szó egyéb előfordulásai. A versekben a seól, illetve a hádész szava nem áll, ezért egyik sem tartozik a motívumhoz; a teljes lista a lap készítőinek módszertani naplójában.
- Túllépő rész: [V] „ezért egyik sem tartozik a motívumhoz”; [M] „a teljes lista a lap készítőinek módszertani naplójában”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0899 (2 vers), H0727 (1 vers), G1037 (1 vers), H6969+H7015 (1 vers), H4615 (2 vers), H6013 (2 vers), H1811 (2 vers), H4688 (5 vers), G4673 (1 vers), H5091 (1 vers), G3989 (1 vers), G2875 (1 vers), H6011 (1 vers), H4278 (1 vers), H7015 (1 vers), H6683 (1 vers); bizonytalan 21 vers; motívumszó a versben 0 vers; nem a Károli-szó: Mk 7:26
- **figyelem:** Mk 7:26: a Károliban itt nem a csoport szava áll (az (1) ellenőrzés nem teljesül); az alábbi mondatminták erre a versre nem állnak, a javaslatok versszáma nem számolja, a sor mai versszáma (46) viszont igen.
- biztos `G0899`, 2 vers: 1Kor 2:10, Róm 11:33
  - javaslat: Összesítő sor 2 versre (az első itt áll): a Károli „mélység” szava ezekben a versekben a βάθος (bathosz) fordítása, nem a motívum szaváé.
- biztos `H0727`, 1 vers: 1Móz 50:26
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „koporsó” szava itt az אֲרוֹן (arón) fordítása, nem a motívum szaváé.
- biztos `G1037`, 1 vers: 2Kor 11:25
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „mélység” szava itt a βυθός (büthosz) fordítása, nem a motívum szaváé.
- biztos `H6969+H7015`, 1 vers: 2Sám 1:17
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a קִינֵן (kínén) és a קִינָה (kíná) fordítása, nem a motívum szaváé.
- biztos `H4615`, 2 vers: Ez 27:34, Zsolt 130:1
  - javaslat: Összesítő sor 2 versre (az első itt áll): a Károli „mélység” szava ezekben a versekben a מַעֲמַקִּים (maamakkím) fordítása, nem a motívum szaváé.
- biztos `H6013`, 2 vers: Jób 12:22, Préd 7:24
  - javaslat: Összesítő sor 2 versre (az első itt áll): a Károli „mélység” szava ezekben a versekben az עָמֹק (ámók) fordítása, nem a motívum szaváé.
- biztos `H1811`, 2 vers: Jób 16:20, Zsolt 119:28
  - javaslat: Összesítő sor 2 versre (az első itt áll): a Károli „sír” szava ezekben a versekben a דָּלַף (dálaf) fordítása, nem a motívum szaváé.
- biztos `H4688`, 5 vers: Jón 2:4, Mik 7:19, Neh 9:11, Zsolt 68:23, Zsolt 107:24
  - javaslat: Összesítő sor 5 versre (az első itt áll): a Károli „mélység” szava ezekben a versekben a מְצוֹלָה (mecólá) fordítása, nem a motívum szaváé.
- biztos `G4673`, 1 vers: Luk 7:14
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „koporsó” szava itt a σορός (szorosz) fordítása, nem a motívum szaváé.
- biztos `H5091`, 1 vers: Mik 2:4
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a נָהָה (náhá) fordítása, nem a motívum szaváé.
- biztos `G3989`, 1 vers: Mt 18:6
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „mélység” szava itt a πέλαγος (pelagosz) fordítása, nem a motívum szaváé.
- biztos `G2875`, 1 vers: Mt 24:30
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a κόπτω (koptó) fordítása, nem a motívum szaváé.
- biztos `H6011`, 1 vers: Péld 25:3
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „mélység” szava itt az עֹ֫מֶק (ómek) fordítása, nem a motívum szaváé.
- biztos `H4278`, 1 vers: Zsolt 95:4
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „mélység” szava itt a מֶחְקָר (mechkár) fordítása, nem a motívum szaváé.
- biztos `H7015`, 1 vers: Ámós 5:1
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „sír” szava itt a קִינָה (kíná) fordítása, nem a motívum szaváé.
- biztos `H6683`, 1 vers: Ézs 44:27
  - javaslat: Összesítő sor 1 versre (az első itt áll): a Károli „mélység” szava itt a צוּלָה (cúlá) fordítása, nem a motívum szaváé.
- bizonytalan, 21 vers: 2Sám 22:17 (a párosítás H7227 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ef 3:18 (a párosítás G5311 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 6:3 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 31:12 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 31:18 (a párosítás H8482 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 32:6 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 32:16 (a párosítás H6969 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 34:13 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 35:8 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 36:4 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 36:6 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jel 2:24 (nincs Károli–Strong párosítás a szóalakra); Jób 6:27 (a párosítás H3739 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 11:7 (a párosítás H2714 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 21:33 (a párosítás H5158 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 40:8 (a párosítás H2934 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Mt 28:2 (nincs Károli–Strong párosítás a szóalakra); Róm 8:38 (nincs Károli–Strong párosítás a szóalakra); Zsolt 63:10 (a párosítás H8482 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ézs 16:11 (a párosítás H1993 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ézs 44:23 (a párosítás H8482 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 21 versre (az első itt áll): a Károliban a „mélység”, illetve „sír” szó áll, de a motívum saját szava a versekben nem áll. (figyelem: Mk 7:26 nem tartozik ebbe: ott nem a Károli-szó áll)

### 742. sor — HAMART-001, 1Kir 11:27, `romlás|osztálytalan` — 86 vers — bizonytalan
- Károli-szó: romlás, elront, megront, romol, megromol
- Mai mondat: Összesítő sor 86 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava áll bennük, de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót. A versekben a kritérium egyik szava sem áll, ezért nem tartoznak a motívumba.
- Túllépő rész: [F] „de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót”; [V] „ezért nem tartoznak a motívumba”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6556 (3 vers), H2844 (1 vers), H5181 (1 vers), H0919 (6 vers), H3782 (1 vers), G0684 (1 vers), H7665 (5 vers), H7667 (11 vers), H6565 (4 vers), H6987 (1 vers), H7665+H7667 (2 vers), H2040 (3 vers), H1942+H5420 (1 vers), H7489 (3 vers), G3089 (1 vers), H7533 (2 vers), H4288 (2 vers), H1942 (1 vers), G4937 (1 vers), H3807 (1 vers), H1790 (1 vers), H4272 (1 vers), H6555 (1 vers), H2865 (2 vers), H1792 (1 vers); bizonytalan 28 vers; motívumszó a versben 1 vers
- **a motívum Strong-száma áll a versben, ezért itt nincs mondatjavaslat** (a „nem a motívum szaváé” / „saját szava nem áll” fordulat nem igaz volna; olvasandó): Ézs 24:4 (H0056)
- biztos `H6556`, 3 vers: 1Kir 11:27, 2Sám 6:8, Neh 6:1
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a פֶּ֫רֶץ (perec) fordítása, nem a motívum szaváé.
- biztos `H2844`, 1 vers: 1Sám 2:4
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „megront” szava itt a חַת (chat) fordítása, nem a motívum szaváé.
- biztos `H5181`, 1 vers: 1Sám 2:10
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „megront” szava itt a נָחֵת (náchét) fordítása, nem a motívum szaváé.
- biztos `H0919`, 6 vers: 2Kir 12:5, 2Kir 12:6, 2Kir 12:7, 2Kir 12:8, 2Kir 12:12, 2Kir 22:5
  - javaslat: Összesítő sor 6 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a בֶּ֫דֶק (bedek) fordítása, nem a motívum szaváé.
- biztos `H3782`, 1 vers: 2Krón 28:23
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a כָּשַׁל (kásal) fordítása, nem a motívum szaváé.
- biztos `G0684`, 1 vers: 2Pét 2:3
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt az ἀπώλεια (apóleia) fordítása, nem a motívum szaváé.
- biztos `H7665`, 5 vers: Dán 11:4, Dán 11:20, Dán 11:26, Péld 6:15, Ézs 14:25
  - javaslat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „megront” szava ezekben a versekben a שָׁבַר (sávar) fordítása, nem a motívum szaváé.
- biztos `H7667`, 11 vers: Ez 32:9, Jer 10:19, Jer 50:22, Jer 51:54, Sir 2:11, Sir 2:13, Sir 3:48, Sir 4:10, Zsolt 60:4, Ézs 30:13, Ézs 30:26
  - javaslat: Összesítő sor 11 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a שֶׁ֫בֶר (sever) fordítása, nem a motívum szaváé.
- biztos `H6565`, 4 vers: Ezsd 9:14, Jer 31:32, Zsolt 119:126, Ézs 44:25
  - javaslat: Összesítő sor 4 versre (a sor igehelye a blokk egy verse áll): a Károli „megront” szava ezekben a versekben a פָּרַר (párar) fordítása, nem a motívum szaváé.
- biztos `H6987`, 1 vers: Hós 13:14
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a קֹטֶב (kótev) fordítása, nem a motívum szaváé.
- biztos `H7665+H7667`, 2 vers: Jer 8:21, Ézs 30:14
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a שָׁבַר (sávar) és a שֶׁ֫בֶר (sever) fordítása, nem a motívum szaváé.
- biztos `H2040`, 3 vers: Jer 45:4, Péld 11:11, Péld 29:4
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „elront”, illetve „megromol” szava ezekben a versekben a הָרַס (hárasz) fordítása, nem a motívum szaváé.
- biztos `H1942+H5420`, 1 vers: Jób 30:13
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „elront”, illetve „romlás” szava itt a הַוָּה (havvá) és a נָתַס (nátasz) fordítása, nem a motívum szaváé.
- biztos `H7489`, 3 vers: Jób 34:24, Péld 13:20, Ézs 24:19
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „megront”, illetve „megromol”, illetve „romlás” szava ezekben a versekben a רָעַע (ráa) fordítása, nem a motívum szaváé.
- biztos `G3089`, 1 vers: Mt 5:19
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „megront” szava itt a λύω (lüó) fordítása, nem a motívum szaváé.
- biztos `H7533`, 2 vers: Préd 12:8, Ámós 4:1
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „megromol”, illetve „megront” szava ezekben a versekben a רָצַץ (rácac) fordítása, nem a motívum szaváé.
- biztos `H4288`, 2 vers: Péld 10:14, Péld 10:29
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a מְחִתָּה (mechittá) fordítása, nem a motívum szaváé.
- biztos `H1942`, 1 vers: Péld 19:13
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a הַוָּה (havvá) fordítása, nem a motívum szaváé.
- biztos `G4937`, 1 vers: Róm 16:20
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „megront” szava itt a συντρίβω (szüntribó) fordítása, nem a motívum szaváé.
- biztos `H3807`, 1 vers: Zak 11:6
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „megront” szava itt a כָּתַת (kátat) fordítása, nem a motívum szaváé.
- biztos `H1790`, 1 vers: Zsolt 74:21
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „megront” szava itt a דַּךְ (dach) fordítása, nem a motívum szaváé.
- biztos `H4272`, 1 vers: Zsolt 110:5
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „megront” szava itt a מָחַץ (máchac) fordítása, nem a motívum szaváé.
- biztos `H6555`, 1 vers: Ézs 5:5
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „elront” szava itt a פָּרַץ (párac) fordítása, nem a motívum szaváé.
- biztos `H2865`, 2 vers: Ézs 7:8, Ézs 8:9
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „megromol”, illetve „romol”, illetve „megront” szava ezekben a versekben a חָתַת (chátat) fordítása, nem a motívum szaváé.
- biztos `H1792`, 1 vers: Ézs 53:10
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „megront” szava itt a דָּכָא (dáchá) fordítása, nem a motívum szaváé.
- bizonytalan, 28 vers: 1Kir 15:13 (a párosítás H3772 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 1Krón 2:7 (a párosítás H5916 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 2Krón 14:3 (a párosítás H5493 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 2Krón 15:16 (a párosítás H3772 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 2Krón 23:17 (a párosítás H5422 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 2Krón 30:14 (a párosítás H5493 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 2Krón 33:3 (a párosítás H5422 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 2Móz 31:14 (a párosítás H2490 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 3Móz 22:9 (a párosítás H2490 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Dán 7:25 (a párosítás H1080 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 26:15 (a párosítás H4658 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jak 2:9 (a párosítás G3848 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jer 46:21 (a párosítás H0343 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jer 49:21 (a párosítás H5307 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ján 7:23 (a párosítás G3089 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 19:10 (a párosítás H5422 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 31:3 (nincs Károli–Strong párosítás a szóalakra); Jób 33:18 (a párosítás H7845 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Mal 2:3 (a párosítás H1605 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Mal 2:10 (a párosítás H2490 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Mik 5:6 (a párosítás H7462 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Mt 7:27 (a párosítás G4431 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Péld 4:16 (a párosítás H3782 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Róm 2:27 (a párosítás G3848 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Zak 9:4 (a párosítás H5221 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Zsolt 59:11 (a párosítás H9003 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ézs 51:6 (a párosítás H2865 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ézs 57:15 (a párosítás H0854+H1793 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 28 versre (a sor igehelye a blokk egy verse áll): a Károliban az „elront”, illetve „megront”, illetve „romlás”, illetve „romol” szó áll, de a motívum saját szava a versekben nem áll.

### 743. sor — HAMART-001, 1Kor 12:3, `átok|G0331` — 5 vers — biztos
- Károli-szó: átkozott, átkoz, átok
- Mai mondat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a G0331 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G0331
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0331 (5 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0331`, 5 vers: 1Kor 12:3, 1Kor 16:22, Gal 1:8, Gal 1:9, Róm 9:3
  - javaslat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „átkozott”, illetve „átkoz”, illetve „átok” szava ezekben a versekben az ἀνάθεμα (anathema) fordítása, nem a motívum szaváé.
  - figyelem: G0331 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.

### 744. sor — HAMART-001, 1Kor 15:52, `romlás|G0862` — 2 vers — biztos
- Károli-szó: romol
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a G0862 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G0862
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0862 (2 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0862`, 2 vers: 1Kor 15:52, 1Pét 1:4
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romol” szava ezekben a versekben az ἄφθαρτος (afthartosz) fordítása, nem a motívum szaváé.
  - figyelem: G0862 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.

### 745. sor — HAMART-001, 1Móz 34:2, `erőszak|osztálytalan` — 11 vers — bizonytalan
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 11 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava áll bennük, de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót. A versekben a kritérium egyik szava sem áll, ezért nem tartoznak a motívumba.
- Túllépő rész: [F] „de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót”; [V] „ezért nem tartoznak a motívumba”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0970 (1 vers), G0971 (1 vers); bizonytalan 9 vers; motívumszó a versben 0 vers
- biztos `G0970`, 1 vers: ApCsel 5:26
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava itt a βία (bia) fordítása, nem a motívum szaváé.
- biztos `G0971`, 1 vers: Luk 16:16
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava itt a βιάζω (biadzó) fordítása, nem a motívum szaváé.
- bizonytalan, 9 vers: 1Móz 34:2 (a párosítás H6031 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 1Tim 1:13 (a párosítás G5197 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 5Móz 22:25 (a párosítás H2388 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Eszt 7:8 (a párosítás H3533 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 22:10 (a párosítás H6031 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 22:11 (a párosítás H6031 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 15:20 (a párosítás H6184 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Péld 19:26 (a párosítás H7703 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ézs 25:3 (a párosítás H6184 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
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

### 747. sor — HAMART-001, 2Kir 22:19, `átok|H7045` — 13 vers — biztos, szétosztandó
- Károli-szó: átok, átkoz
- Mai mondat: Összesítő sor 13 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a H7045 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7045
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H7045 (11 vers); bizonytalan 0 vers; motívumszó a versben 2 vers
- **a motívum Strong-száma áll a versben, ezért itt nincs mondatjavaslat** (a „nem a motívum szaváé” / „saját szava nem áll” fordulat nem igaz volna; olvasandó): Jer 42:18 (H0423; a Károli-szó a párosítás szerint: H0423); Jer 44:12 (H0423; a Károli-szó a párosítás szerint: H0423)
- biztos `H7045`, 11 vers: 2Kir 22:19, 5Móz 27:13, 5Móz 30:1, Jer 25:18, Jer 29:22, Jer 44:8, Jer 44:22, Jer 49:13, Péld 26:2, Péld 27:14, Zak 8:13
  - javaslat: Összesítő sor 11 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”, illetve „átkoz” szava ezekben a versekben a קְלָלָה (kelálá) fordítása, nem a motívum szaváé.

### 748. sor — HAMART-001, 2Kor 12:7, `tövis|G4647` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a G4647 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G4647
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G4647 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G4647`, 1 vers: 2Kor 12:7
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a σκόλοψ (szkolopsz) fordítása, nem a motívum szaváé.

### 749. sor — HAMART-001, 2Krón 22:7, `romlás|H8395` — 1 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H8395 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H8395
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H8395 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H8395`, 1 vers: 2Krón 22:7
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a תְּבוּסָה (tevúszá) fordítása, nem a motívum szaváé.

### 750. sor — HAMART-001, 2Krón 25:18, `tövis|H2336` — 5 vers — biztos, szétosztandó
- Károli-szó: tövis
- Mai mondat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H2336 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H2336
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2336 (4 vers), H5518 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H2336`, 4 vers: 2Krón 25:18, Hós 9:6, Péld 26:9, Én 2:2
  - javaslat: Összesítő sor 4 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava ezekben a versekben a חוֹחַ (chóach) fordítása, nem a motívum szaváé.
- biztos `H5518`, 1 vers — ELTÉR a mai mondattól; a 766. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ézs 34:13
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a סִיר (szír) fordítása, nem a motívum szaváé.

### 751. sor — HAMART-001, 2Móz 10:7, `romlás|H0006` — 5 vers — bizonytalan
- Károli-szó: romlás, megront, elront
- Mai mondat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H0006 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H0006
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 5 vers; motívumszó a versben 0 vers
- bizonytalan, 5 vers: 2Móz 10:7 (a párosítás H4170 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Eszt 9:24 (a párosítás H2000 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 7:26 (a párosítás H1943 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jer 18:7 (a párosítás H5422 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jer 31:28 (a párosítás H5422 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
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

### 753. sor — HAMART-001, 3Móz 22:25, `romlás|H4893` — 1 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H4893 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H4893
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H4893 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H4893`, 1 vers: 3Móz 22:25
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a מָשְׁחָת (máschát) fordítása, nem a motívum szaváé.

### 754. sor — HAMART-001, 4Móz 5:21, `átok|H0423` — 8 vers — biztos
- Károli-szó: átok, átkoz
- Mai mondat: Összesítő sor 8 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a H0423 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H0423
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 0 vers; motívumszó a versben 8 vers
- **a motívum Strong-száma áll a versben, ezért itt nincs mondatjavaslat** (a „nem a motívum szaváé” / „saját szava nem áll” fordulat nem igaz volna; olvasandó): 4Móz 5:21 (H0423; a Károli-szó a párosítás szerint: H0423); Dán 9:11 (H0423; a Károli-szó a párosítás szerint: H0423); Jer 29:18 (H0423; a Károli-szó a párosítás szerint: H0423); Jer 42:18 (H0423; a Károli-szó a párosítás szerint: H0423); Jer 44:12 (H0423; a Károli-szó a párosítás szerint: H0423); Neh 10:29 (H0423; a Károli-szó a párosítás szerint: H0423); Zak 5:3 (H0423; a Károli-szó a párosítás szerint: H0423); Zsolt 10:7 (H0423; a Károli-szó a párosítás szerint: H0423)

### 755. sor — HAMART-001, 4Móz 22:11, `átok|H6895` — 11 vers — biztos
- Károli-szó: átkoz, megátkoz
- Mai mondat: Összesítő sor 11 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a H6895 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H6895
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6895 (11 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6895`, 11 vers: 4Móz 22:11, 4Móz 22:17, 4Móz 23:8, 4Móz 23:11, 4Móz 23:13, 4Móz 23:25, 4Móz 23:27, 4Móz 24:10, Jób 5:3, Péld 11:26, Péld 24:24
  - javaslat: Összesítő sor 11 versre (a sor igehelye a blokk egy verse áll): a Károli „átkoz”, illetve „megátkoz” szava ezekben a versekben a קָבַב (kávav) fordítása, nem a motívum szaváé.

### 756. sor — HAMART-001, 4Móz 33:55, `tövis|H6796` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H6796 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba. Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”; [M] „Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel”
- Mai lexéma-állítás: H6796
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6796 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6796`, 1 vers: 4Móz 33:55
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a צָנִין (cánín) fordítása, nem a motívum szaváé.

### 757. sor — HAMART-001, 5Móz 7:23, `romlás|H8045` — 1 vers — bizonytalan
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H8045 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H8045
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: 5Móz 7:23 (a párosítás H4103 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romlás” szó áll, de a motívum saját szava a versben nem áll.

### 758. sor — HAMART-001, 5Móz 7:26, `átok|osztálytalan` — 15 vers — bizonytalan
- Károli-szó: átok, átkoz, átkozott, megátkoz
- Mai mondat: Összesítő sor 15 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava áll bennük, de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót. A versekben a kritérium egyik szava sem áll, ezért nem tartoznak a motívumba.
- Túllépő rész: [F] „de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót”; [V] „ezért nem tartoznak a motívumba”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0332 (2 vers), G0331 (1 vers); bizonytalan 11 vers; motívumszó a versben 1 vers
- **a motívum Strong-száma áll a versben, ezért itt nincs mondatjavaslat** (a „nem a motívum szaváé” / „saját szava nem áll” fordulat nem igaz volna; olvasandó): 5Móz 29:20 (H0423; a Károli-szó a párosítás szerint: H0423)
- biztos `G0332`, 2 vers: ApCsel 23:12, ApCsel 23:21
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „átok” szava ezekben a versekben az ἀναθεματίζω (anathematidzó) fordítása, nem a motívum szaváé.
  - figyelem: G0332 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.
- biztos `G0331`, 1 vers: ApCsel 23:14
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átok” szava itt az ἀνάθεμα (anathema) fordítása, nem a motívum szaváé.
  - figyelem: G0331 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.
- bizonytalan, 11 vers: 5Móz 7:26 (a párosítás H2764 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 5Móz 13:17 (a párosítás H2764 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); ApCsel 23:5 (a párosítás G2560+G4483 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 1:11 (a párosítás H1288 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 2:5 (a párosítás H1288 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 2:9 (a párosítás H1288 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Józs 6:18 (a párosítás H2764 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Józs 7:12 (a párosítás H2764 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Mal 4:6 (a párosítás H2764 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ézs 11:15 (a párosítás H2763 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ézs 34:2 (a párosítás H2763 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 11 versre (a sor igehelye a blokk egy verse áll): a Károliban az „átok”, illetve „átkoz”, illetve „átkozott”, illetve „megátkoz” szó áll, de a motívum saját szava a versekben nem áll.

### 759. sor — HAMART-001, ApCsel 6:14, `romlás|G2647` — 2 vers — biztos
- Károli-szó: elront
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a G2647 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G2647
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G2647 (2 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G2647`, 2 vers: ApCsel 6:14, Gal 2:18
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „elront” szava ezekben a versekben a καταλύω (katalüó) fordítása, nem a motívum szaváé.

### 760. sor — HAMART-001, Bír 2:3, `tövis|osztálytalan` — 1 vers — bizonytalan
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava áll bennük, de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót. A versekben a kritérium egyik szava sem áll, ezért nem tartoznak a motívumba.
- Túllépő rész: [F] „de a gépi glossza-illesztés nem talált a Károli-szó jelentéskörébe eső héber/görög szót”; [V] „ezért nem tartoznak a motívumba”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Bír 2:3 (nincs Károli–Strong párosítás a szóalakra)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „tövis” szó áll, de a motívum saját szava a versben nem áll.

### 761. sor — HAMART-001, Bír 4:3, `erőszak|H3905` — 1 vers — biztos
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H3905 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H3905
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2394 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H2394`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Bír 4:3
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava itt a חׇזְקָה (chozká) fordítása, nem a motívum szaváé.

### 762. sor — HAMART-001, Dán 2:44, `romlás|H2255` — 3 vers — bizonytalan
- Károli-szó: romol, elront, megront
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H2255 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H2255
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2255 (1 vers), H4049 (1 vers); bizonytalan 1 vers; motívumszó a versben 0 vers
- biztos `H2255`, 1 vers: Dán 6:26
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romol” szava itt a חֲבַל (chaval) fordítása, nem a motívum szaváé.
- biztos `H4049`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ezsd 6:12
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „megront” szava itt a מְגַר (megar) fordítása, nem a motívum szaváé.
- bizonytalan, 1 vers: Dán 2:44 (a párosítás H5487 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romol”, illetve „elront” szó áll, de a motívum saját szava a versben nem áll.

### 763. sor — HAMART-001, Dán 11:14, `erőszak|H6530` — 2 vers — biztos
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H6530 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H6530
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6530 (2 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6530`, 2 vers: Dán 11:14, Ez 18:10
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava ezekben a versekben a פָּרִיץ (páríc) fordítása, nem a motívum szaváé.

### 764. sor — HAMART-001, Ez 2:6, `tövis|H5544` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H5544 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba. Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”; [M] „Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel”
- Mai lexéma-állítás: H5544
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H5544 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H5544`, 1 vers: Ez 2:6
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a סַלּוֹן (szallón) fordítása, nem a motívum szaváé.

### 765. sor — HAMART-001, Ez 22:26, `erőszak|H2554` — 3 vers — biztos
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H2554 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H2554
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2554 (3 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H2554`, 3 vers: Ez 22:26, Péld 8:36, Sof 3:4
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava ezekben a versekben a חָמַס (chámasz) fordítása, nem a motívum szaváé.

### 766. sor — HAMART-001, Hós 2:5, `tövis|H5518` — 3 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H5518 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H5518
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H5518 (3 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H5518`, 3 vers: Hós 2:5, Préd 7:6, Ézs 34:13
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava ezekben a versekben a סִיר (szír) fordítása, nem a motívum szaváé.

### 767. sor — HAMART-001, Hós 9:6, `tövis|H7057` — 2 vers — biztos, szétosztandó
- Károli-szó: tövis
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H7057 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7057
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2336 (1 vers), H5518 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H2336`, 1 vers — ELTÉR a mai mondattól; a 750. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Hós 9:6
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a חוֹחַ (chóach) fordítása, nem a motívum szaváé.
- biztos `H5518`, 1 vers — ELTÉR a mai mondattól; a 766. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ézs 34:13
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a סִיר (szír) fordítása, nem a motívum szaváé.

### 769. sor — HAMART-001, Jer 19:8, `romlás|H8047` — 1 vers — bizonytalan
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H8047 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H8047
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Jer 19:8 (a párosítás H4347 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „romlás” szó áll, de a motívum saját szava a versben nem áll.

### 770. sor — HAMART-001, Jer 22:17, `erőszak|H4835` — 1 vers — biztos
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H4835 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba. Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”; [M] „Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel”
- Mai lexéma-állítás: H4835
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H4835 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H4835`, 1 vers: Jer 22:17
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava itt a מְרוּצָה (merúcá) fordítása, nem a motívum szaváé.

### 771. sor — HAMART-001, Jer 46:16, `erőszak|H3238` — 2 vers — biztos
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H3238 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H3238
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H3238 (2 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H3238`, 2 vers: Jer 46:16, Sof 3:1
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava ezekben a versekben a יָנָה (jáná) fordítása, nem a motívum szaváé.

### 772. sor — HAMART-001, Jer 47:4, `romlás|H7703` — 1 vers — biztos
- Károli-szó: elront
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H7703 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7703
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H7703 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H7703`, 1 vers: Jer 47:4
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „elront” szava itt a שָׁדַד (sádad) fordítása, nem a motívum szaváé.

### 773. sor — HAMART-001, Jer 48:3, `romlás|H7701` — 3 vers — biztos, szétosztandó
- Károli-szó: romlás
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H7701 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7701
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H7667 (2 vers), H7701 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H7667`, 2 vers — ELTÉR a mai mondattól; a 790. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Jer 48:3, Ézs 51:19
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a שֶׁ֫בֶר (sever) fordítása, nem a motívum szaváé.
- biztos `H7701`, 1 vers: Ézs 22:4
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a שֹׁד (sód) fordítása, nem a motívum szaváé.

### 774. sor — HAMART-001, Ján 7:49, `átok|G6035` — 1 vers — bizonytalan
- Károli-szó: átkoz
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a farizeusok mondják a sokaságról, hogy „átkozott”. A Textus Receptusban itt az átkozott szava (ἐπικατάρατος, epikataratosz) áll, a kritikai kiadásban rokon alak (ἐπάρατος, eparatosz); ez emberi átkozódás, a genezisi láncra való visszautalás nélkül, ezért a vers nem tartozik a motívumba.
- Túllépő rész: [O] „a farizeusok mondják a sokaságról, hogy „átkozott””; [O] „ez emberi átkozódás, a genezisi láncra való visszautalás nélkül”
- Mai lexéma-állítás: G6035
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Ján 7:49 (a párosítás G1510 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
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
  - figyelem: G0173 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.

### 776. sor — HAMART-001, Ján 19:5, `tövis|G0174` — 2 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a G0174 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G0174
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0174 (2 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0174`, 2 vers: Ján 19:5, Mk 15:17
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava ezekben a versekben az ἀκάνθινος (akanthinosz) fordítása, nem a motívum szaváé.

### 777. sor — HAMART-001, Jób 35:9, `erőszak|H6217` — 2 vers — bizonytalan
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H6217 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H6217
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6217 (1 vers); bizonytalan 1 vers; motívumszó a versben 0 vers
- biztos `H6217`, 1 vers: Jób 35:9
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava itt az עָשׁוּקִים (ásúkím) fordítása, nem a motívum szaváé.
- bizonytalan, 1 vers: Préd 4:1 (a párosítás H3581 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban az „erőszak” szó áll, de a motívum saját szava a versben nem áll.

### 778. sor — HAMART-001, Luk 6:44, `tövis|G0942` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a G0942 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G0942
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0173 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0173`, 1 vers — ELTÉR a mai mondattól; a 775. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Luk 6:44
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt az ἄκανθα (akantha) fordítása, nem a motívum szaváé.
  - figyelem: G0173 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.

### 779. sor — HAMART-001, Luk 6:49, `romlás|G4485` — 1 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a G4485 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G4485
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G4485 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G4485`, 1 vers: Luk 6:49
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a ῥῆγμα (rhégma) fordítása, nem a motívum szaváé.

### 780. sor — HAMART-001, Mal 1:4, `romlás|H2723` — 2 vers — biztos, szétosztandó
- Károli-szó: elront, romlás
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H2723 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H2723
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2040+H2723 (1 vers), H6556 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H2040+H2723`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Mal 1:4
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „elront” szava itt a הָרַס (hárasz) és a חׇרְבָּה (chorbá) fordítása, nem a motívum szaváé.
- biztos `H6556`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ézs 58:12
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a פֶּ֫רֶץ (perec) fordítása, nem a motívum szaváé.

### 781. sor — HAMART-001, Mik 7:4, `tövis|H2312` — 2 vers — biztos, szétosztandó
- Károli-szó: tövis
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H2312 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba. Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”; [M] „Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel”
- Mai lexéma-állítás: H2312
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H4534 (1 vers), H2312 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H4534`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Mik 7:4
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a מְסוּכָה (meszúchá) fordítása, nem a motívum szaváé.
- biztos `H2312`, 1 vers: Péld 15:19
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a חֵ֫דֶק (chédek) fordítása, nem a motívum szaváé.

### 782. sor — HAMART-001, Mk 14:71, `átok|G0332` — 1 vers — biztos
- Károli-szó: átkoz
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a G0332 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G0332
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0332 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0332`, 1 vers: Mk 14:71
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átkoz” szava itt az ἀναθεματίζω (anathematidzó) fordítása, nem a motívum szaváé.
  - figyelem: G0332 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.

### 783. sor — HAMART-001, Mt 7:16, `tövis|G5146` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a versben a tövis és a bogáncs görög szava együtt áll (ἄκανθα, akantha; τρίβολος, tribolosz), de a vers nem utal vissza a láncra: a tárgya a fa felismerése a gyümölcséről, nem a föld átka. A láncra való visszautalás nélkül a vers nem tartozik a motívumba.
- Túllépő rész: [O] „de a vers nem utal vissza a láncra: a tárgya a fa felismerése a gyümölcséről, nem a föld átka”; [V] „A láncra való visszautalás nélkül a vers nem tartozik a motívumba”
- Mai lexéma-állítás: G0173, G5146
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0173 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0173`, 1 vers: Mt 7:16
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt az ἄκανθα (akantha) fordítása, nem a motívum szaváé.
  - figyelem: G0173 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.

### 784. sor — HAMART-001, Mt 11:12, `erőszak|G0971` — 1 vers — biztos
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a G0971 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba. Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”; [M] „Ugyanez a vers a teljes keresés egy másik csoportjában is szerepel”
- Mai lexéma-állítás: G0971
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0971+G0973 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0971+G0973`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Mt 11:12
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava itt a βιάζω (biadzó) és a βιαστής (biasztész) fordítása, nem a motívum szaváé.

### 785. sor — HAMART-001, Mt 26:74, `átok|G2653` — 1 vers — biztos
- Károli-szó: átkoz
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a G2653 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G2653
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G2653 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G2653`, 1 vers: Mt 26:74
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átkoz” szava itt a καταναθεματίζω (katanathematidzó) fordítása, nem a motívum szaváé.
  - figyelem: G2653 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.

### 786. sor — HAMART-001, Náh 3:1, `erőszak|H6563` — 1 vers — biztos
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H6563 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H6563
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6563 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6563`, 1 vers: Náh 3:1
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava itt a פֶּ֫רֶק (perek) fordítása, nem a motívum szaváé.

### 787. sor — HAMART-001, Préd 4:1, `erőszak|H6231` — 1 vers — bizonytalan
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H6231 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H6231
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Préd 4:1 (a párosítás H3581 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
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

### 789. sor — HAMART-001, Péld 13:13, `romlás|H2254` — 2 vers — biztos
- Károli-szó: megront, megromol
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H2254 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H2254
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2254 (2 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H2254`, 2 vers: Péld 13:13, Ézs 10:27
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „megront”, illetve „megromol” szava ezekben a versekben a חָבַל (chával) fordítása, nem a motívum szaváé.

### 790. sor — HAMART-001, Péld 17:19, `romlás|H7667` — 2 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H7667 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7667
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H7667 (2 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H7667`, 2 vers: Péld 17:19, Ámós 6:6
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava ezekben a versekben a שֶׁ֫בֶר (sever) fordítása, nem a motívum szaváé.

### 791. sor — HAMART-001, Péld 26:28, `romlás|H4072` — 1 vers — biztos
- Károli-szó: megront, romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H4072 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H4072
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H1790+H4072 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H1790+H4072`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Péld 26:28
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „megront”, illetve „romlás” szava itt a דַּךְ (dach) és a מִדְחֶה (midche) fordítása, nem a motívum szaváé.

### 792. sor — HAMART-001, Róm 3:14, `átok|G0685` — 1 vers — biztos
- Károli-szó: átkoz
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a G0685 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G0685
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0685 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0685`, 1 vers: Róm 3:14
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átkoz” szava itt az ἀρά (ara) fordítása, nem a motívum szaváé.
  - figyelem: G0685 szópár-tag, illetve görög átok-/romlás-család, nincs a Strong-listában; a „nem a motívum szaváé” fordulat itt a szerkesztő döntése.

### 793. sor — HAMART-001, Róm 3:16, `romlás|G4938` — 1 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a G4938 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: G4938
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G4938 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G4938`, 1 vers: Róm 3:16
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a σύντριμμα (szüntrimma) fordítása, nem a motívum szaváé.

### 794. sor — HAMART-001, Sir 3:47, `romlás|H7612` — 1 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H7612 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7612
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H7667 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H7667`, 1 vers — ELTÉR a mai mondattól; a 790. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Sir 3:47
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a שֶׁ֫בֶר (sever) fordítása, nem a motívum szaváé.

### 795. sor — HAMART-001, Sof 2:9, `tövis|H2738` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H2738 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H2738
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2738 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H2738`, 1 vers: Sof 2:9
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a חָרוּל (chárúl) fordítása, nem a motívum szaváé.

### 796. sor — HAMART-001, Zsolt 35:8, `romlás|H7722` — 1 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H7722 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7722
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H7722 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H7722`, 1 vers: Zsolt 35:8
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a שׁוֹאָה (sóá) fordítása, nem a motívum szaváé.

### 797. sor — HAMART-001, Zsolt 58:10, `tövis|H0329` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H0329 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H0329
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H0329 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H0329`, 1 vers: Zsolt 58:10
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt az אָטָד (átád) fordítása, nem a motívum szaváé.

### 798. sor — HAMART-001, Ézs 3:7, `romlás|H4384` — 1 vers — biztos
- Károli-szó: romlás
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás”-csoport szava (romlás) ezekben a versekben a H4384 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H4384
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H4384 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H4384`, 1 vers: Ézs 3:7
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „romlás” szava itt a מַכְשֵׁלָה (machsélá) fordítása, nem a motívum szaváé.

### 799. sor — HAMART-001, Ézs 7:19, `tövis|H5285` — 2 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H5285 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H5285
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H5285 (2 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H5285`, 2 vers: Ézs 7:19, Ézs 55:13
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava ezekben a versekben a נַעֲצוּץ (naacúc) fordítása, nem a motívum szaváé.

### 800. sor — HAMART-001, Ézs 7:24, `tövis|H7898` — 5 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H7898 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7898
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H8068 (5 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H8068`, 5 vers — ELTÉR a mai mondattól; a 801. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ézs 7:24, Ézs 7:25, Ézs 9:18, Ézs 10:17, Ézs 27:4
  - javaslat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava ezekben a versekben a שָׁמִיר (sámír) fordítása, nem a motívum szaváé.

### 801. sor — HAMART-001, Ézs 7:25, `tövis|H8068` — 5 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H8068 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H8068
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H8068 (5 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H8068`, 5 vers: Ézs 7:24, Ézs 7:25, Ézs 9:18, Ézs 10:17, Ézs 27:4
  - javaslat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava ezekben a versekben a שָׁמִיר (sámír) fordítása, nem a motívum szaváé.

### 802. sor — HAMART-001, Ézs 38:14, `erőszak|H6234` — 1 vers — biztos
- Károli-szó: erőszak
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak”-csoport szava (erőszak) ezekben a versekben a H6234 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H6234
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6234 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6234`, 1 vers: Ézs 38:14
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „erőszak” szava itt az עׇשְׁקָה (oská) fordítása, nem a motívum szaváé.

### 803. sor — HAMART-001, Ézs 55:13, `tövis|H5636` — 1 vers — biztos
- Károli-szó: tövis
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis”-csoport szava (tövis) ezekben a versekben a H5636 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H5636
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H5285 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H5285`, 1 vers — ELTÉR a mai mondattól; a 799. sorba kerülne (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ézs 55:13
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „tövis” szava itt a נַעֲצוּץ (naacúc) fordítása, nem a motívum szaváé.

### 804. sor — HAMART-001, Ézs 65:15, `átok|H7621` — 1 vers — biztos
- Károli-szó: átok
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átok”-csoport szava (átok) ezekben a versekben a H7621 szót fordítja; a motívum saját szava a versekben nem áll. A kritérium szava nélkül a versek nem tartoznak a motívumba.
- Túllépő rész: [V] „A kritérium szava nélkül a versek nem tartoznak a motívumba”
- Mai lexéma-állítás: H7621
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H7621 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H7621`, 1 vers: Ézs 65:15
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „átok” szava itt a שְׁבוּעָה (sevúá) fordítása, nem a motívum szaváé.

### 933. sor — TEREMT-001, 1Kir 4:29, `osztálytalan:mély` — 8 vers — bizonytalan
- Károli-szó: mély
- Mai mondat: Összesítő sor 8 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” csoportjának szava itt nem a tehómot fordítja, hanem más szót vagy körülírást; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H8482 (1 vers); bizonytalan 7 vers; motívumszó a versben 0 vers
- biztos `H8482`, 1 vers: Zsolt 139:15
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt a תַּחְתִּי (tachtí) fordítása, nem a motívum szaváé.
- bizonytalan, 7 vers: 1Kir 4:29 (a párosítás H7341 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); 3Móz 10:4 (nincs Károli–Strong párosítás a szóalakra); Bír 4:21 (a párosítás H7290 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 4:16 (a párosítás H1827 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 13:5 (a párosítás H2790 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Péld 30:19 (a párosítás H3820 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ézs 42:17 (a párosítás H1322 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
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
- bizonytalan, 1 vers: Ef 3:18 (a párosítás G5311 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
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

### 936. sor — TEREMT-001, 1Sám 17:49, `H2883` — 2 vers — bizonytalan
- Károli-szó: mély, örvény
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): az 1Sám 17:49-ben a Károli „mélyede” szava a טָבַע (tába, „belesüllyed”) fordítása; a Zsolt 69:3 „mély” szava a מְצוֹלָה (mecólá, „mélység”), „örvény” szava a מַעֲמַקִּים (maamakkím, „mélységek”) fordítása; az „áradat” a שִׁבֹּלֶת (sibbólet) megfelelője. A tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [R] „az „áradat” a שִׁבֹּלֶת (sibbólet) megfelelője”; [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H2883, H4615, H4688
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H2883 (1 vers); bizonytalan 1 vers; motívumszó a versben 0 vers
- biztos `H2883`, 1 vers: 1Sám 17:49
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt a טָבַע (táva) fordítása, nem a motívum szaváé.
- bizonytalan, 1 vers: Zsolt 69:3 (a párosítás H4325 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély”, illetve „örvény” szó áll, de a motívum saját szava a versben nem áll.

### 937. sor — TEREMT-001, 2Kor 11:25, `G1037` — 1 vers — biztos
- Károli-szó: mélység
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt a(z) βυθός (büthosz, „a nyílt tenger mélye”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: G1037
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G1037 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G1037`, 1 vers: 2Kor 11:25
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt a βυθός (büthosz) fordítása, nem a motívum szaváé.

### 938. sor — TEREMT-001, 2Sám 22:16, `osztálytalan:örvény` — 2 vers — bizonytalan
- Károli-szó: örvény
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „örvény” szava itt nem a tehómot fordítja, hanem más szót vagy körülírást; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 2 vers; motívumszó a versben 0 vers
- bizonytalan, 2 vers: 2Sám 22:16 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Zsolt 140:11 (a párosítás H4113 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban az „örvény” szó áll, de a motívum saját szava a versekben nem áll.

### 939. sor — TEREMT-001, 2Sám 22:17, `osztálytalan:mélység` — 15 vers — bizonytalan
- Károli-szó: mélységes, mélység
- Mai mondat: Összesítő sor 15 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” csoportjának szava itt nem a tehómot fordítja, hanem más szót vagy körülírást; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H8482 (4 vers), H2714 (1 vers); bizonytalan 10 vers; motívumszó a versben 0 vers
- biztos `H8482`, 4 vers: Ez 31:18, Zsolt 63:10, Zsolt 86:13, Ézs 44:23
  - javaslat: Összesítő sor 4 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység”, illetve „mélységes” szava ezekben a versekben a תַּחְתִּי (tachtí) fordítása, nem a motívum szaváé.
- biztos `H2714`, 1 vers: Jób 11:7
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt a חֵ֫קֶר (chéker) fordítása, nem a motívum szaváé.
- bizonytalan, 10 vers: 2Sám 22:17 (a párosítás H7227 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 6:3 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 31:12 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 32:6 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 34:13 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 35:8 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 36:4 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Ez 36:6 (a párosítás H0650 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 40:8 (a párosítás H2934 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Róm 8:38 (nincs Károli–Strong párosítás a szóalakra)
  - javaslat: Összesítő sor 10 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mélységes”, illetve „mélység” szó áll, de a motívum saját szava a versekben nem áll.

### 940. sor — TEREMT-001, 3Móz 13:3, `H6013` — 15 vers — biztos
- Károli-szó: mély, mélységes
- Mai mondat: Összesítő sor 15 versre (a sor igehelye a blokk egy verse áll): a Károli „mély/mélyebb” csoportjának szava ezekben a versekben főként a(z) עָמֹק (ámók, „mély”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H6013
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6013 (15 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6013`, 15 vers: 3Móz 13:3, 3Móz 13:4, 3Móz 13:25, 3Móz 13:30, 3Móz 13:31, 3Móz 13:32, 3Móz 13:34, Ez 23:32, Jób 11:8, Jób 12:22, Préd 7:24, Péld 18:4, Péld 20:5, Péld 22:14, Péld 23:27
  - javaslat: Összesítő sor 15 versre (a sor igehelye a blokk egy verse áll): a Károli „mély”, illetve „mélységes” szava ezekben a versekben az עָמֹק (ámók) fordítása, nem a motívum szaváé.

### 941. sor — TEREMT-001, ApCsel 20:9, `G0901` — 3 vers — bizonytalan
- Károli-szó: mély, mélység
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” csoportjának szava ezekben a versekben főként a(z) βαθύς (bathüsz, „mély”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: G0901
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0901 (2 vers); bizonytalan 1 vers; motívumszó a versben 0 vers
- biztos `G0901`, 2 vers: ApCsel 20:9, Ján 4:11
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava ezekben a versekben a βαθύς (bathüsz) fordítása, nem a motívum szaváé.
- bizonytalan, 1 vers: Jel 2:24 (nincs Károli–Strong párosítás a szóalakra)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély”, illetve „mélység” szó áll, de a motívum saját szava a versben nem áll.

### 942. sor — TEREMT-001, Dán 2:22, `H5994` — 1 vers — biztos
- Károli-szó: mély
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt a(z) עֲמִיק (ámík, arámi, „mély dolog”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H5994
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H5994 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H5994`, 1 vers: Dán 2:22
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt az עֲמִיק (amík) fordítása, nem a motívum szaváé.

### 943. sor — TEREMT-001, Ez 23:34, `osztálytalan:fenékig` — 3 vers — bizonytalan
- Károli-szó: fenékig
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „fenékig” szava itt nem a tehómot fordítja, hanem más szót vagy körülírást; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: nincs
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 3 vers; motívumszó a versben 0 vers
- bizonytalan, 3 vers: Ez 23:34 (a párosítás H4680 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Jób 6:17 (a párosítás H4725 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Zsolt 137:7 (a párosítás H3247 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károliban a „fenékig” szó áll, de a motívum saját szava a versekben nem áll.

### 944. sor — TEREMT-001, Ez 26:20, `H0953` — 9 vers — bizonytalan
- Károli-szó: mélység, mély, örvény
- Mai mondat: Összesítő sor 9 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” csoportjának szava ezekben a versekben főként a(z) בּוֹר (bór, „verem, gödör”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H0953
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H8482 (5 vers), H0953 (1 vers), H4688+H8482 (1 vers); bizonytalan 2 vers; motívumszó a versben 0 vers
- biztos `H8482`, 5 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Ez 26:20, Ez 31:14, Ez 31:16, Ez 32:18, Ez 32:24
  - javaslat: Összesítő sor 5 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység”, illetve „mély” szava ezekben a versekben a תַּחְתִּי (tachtí) fordítása, nem a motívum szaváé.
- biztos `H0953`, 1 vers: Péld 1:12
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység”, illetve „mély” szava itt a בּוֹר (bór) fordítása, nem a motívum szaváé.
- biztos `H4688+H8482`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Zsolt 88:7
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély”, illetve „örvény” szava itt a מְצוֹלָה (mecólá) és a תַּחְתִּי (tachtí) fordítása, nem a motívum szaváé.
- bizonytalan, 2 vers: Zsolt 7:16 (nincs Károli–Strong párosítás a szóalakra); Ézs 14:15 (a párosítás H3411 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély”, illetve „mélység” szó áll, de a motívum saját szava a versekben nem áll.

### 945. sor — TEREMT-001, Ez 27:34, `H4615` — 3 vers — bizonytalan
- Károli-szó: mélység, mély, örvény
- Mai mondat: Összesítő sor 3 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” csoportjának szava ezekben a versekben főként a(z) מַעֲמַקִּים (maamakkím, „mélységek”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H4615
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H4615 (2 vers); bizonytalan 1 vers; motívumszó a versben 0 vers
- biztos `H4615`, 2 vers: Ez 27:34, Zsolt 130:1
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység”, illetve „mély” szava ezekben a versekben a מַעֲמַקִּים (maamakkím) fordítása, nem a motívum szaváé.
- bizonytalan, 1 vers: Zsolt 69:3 (a párosítás H4325 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély”, illetve „örvény” szó áll, de a motívum saját szava a versben nem áll.

### 946. sor — TEREMT-001, Hós 9:9, `H6009` — 7 vers — bizonytalan
- Károli-szó: mély, mélységes, mélység
- Mai mondat: Összesítő sor 7 versre (a sor igehelye a blokk egy verse áll): a Károli „mélyen” csoportjának szava ezekben a versekben főként a(z) עָמַק (ámak, „mélyre ás, mélyen tesz”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H6009
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6009 (6 vers); bizonytalan 1 vers; motívumszó a versben 0 vers
- biztos `H6009`, 6 vers: Hós 9:9, Jer 49:8, Jer 49:30, Zsolt 92:6, Ézs 29:15, Ézs 30:33
  - javaslat: Összesítő sor 6 versre (a sor igehelye a blokk egy verse áll): a Károli „mély”, illetve „mélységes”, illetve „mélység” szava ezekben a versekben az עָמֹק (ámók) fordítása, nem a motívum szaváé.
- bizonytalan, 1 vers: Ézs 7:11 (a párosítás H7585 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély”, illetve „mélység” szó áll, de a motívum saját szava a versben nem áll.

### 947. sor — TEREMT-001, Ján 4:11, `G5421` — 1 vers — biztos
- Károli-szó: mély
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt a(z) βαθύς (bathüsz, „mély”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A „kút” a φρέαρ (phrear). A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [R] „A „kút” a φρέαρ (phrear)”; [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: G0901
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0901 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0901`, 1 vers: Ján 4:11
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt a βαθύς (bathüsz) fordítása, nem a motívum szaváé.

### 948. sor — TEREMT-001, Jób 12:22, `H6757` — 1 vers — biztos
- Károli-szó: mélységes
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélységes (titkok)” szava itt a(z) עָמֹק (ámók, „mély dolog”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H6013
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6013 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6013`, 1 vers: Jób 12:22
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélységes” szava itt az עָמֹק (ámók) fordítása, nem a motívum szaváé.

### 949. sor — TEREMT-001, Jób 41:31, `H4688` — 10 vers — bizonytalan
- Károli-szó: mély, mélység, örvény
- Mai mondat: Összesítő sor 10 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység/örvény” csoportjának szava ezekben a versekben főként a(z) מְצוֹלָה (mecólá, „a tenger mélye”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A Jób 41:31-ben a görög fordítás erre a szóra ἄβυσσος-t hoz, de a héberben nem a tehóm áll; a többi kilenc versben (például a Jón 2:4, a Mik 7:19 és a Neh 9:11) a görög fordítás sem ἄβυσσος-t hoz. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [R] „A Jób 41:31-ben a görög fordítás erre a szóra ἄβυσσος-t hoz, de a héberben nem a tehóm áll; a többi kilenc versben (például a Jón 2:4, a Mik 7:19 és a Neh 9:11) a görög fordítás sem ἄβυσσος-t hoz”; [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H4688
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H4688 (7 vers), H4688+H8482 (1 vers); bizonytalan 2 vers; motívumszó a versben 0 vers
- biztos `H4688`, 7 vers: Jób 41:31, Mik 7:19, Neh 9:11, Zak 10:11, Zsolt 68:23, Zsolt 69:16, Zsolt 107:24
  - javaslat: Összesítő sor 7 versre (a sor igehelye a blokk egy verse áll): a Károli „mély”, illetve „mélység”, illetve „örvény” szava ezekben a versekben a מְצוֹלָה (mecólá) fordítása, nem a motívum szaváé.
- biztos `H4688+H8482`, 1 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Zsolt 88:7
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély”, illetve „örvény” szava itt a מְצוֹלָה (mecólá) és a תַּחְתִּי (tachtí) fordítása, nem a motívum szaváé.
- bizonytalan, 2 vers: Jón 2:4 (a párosítás H4867 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben); Zsolt 69:3 (a párosítás H4325 szót ad, amelynek glosszája nem egyezik vagy nem áll a versben)
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély”, illetve „mélység”, illetve „örvény” szó áll, de a motívum saját szava a versekben nem áll.

### 950. sor — TEREMT-001, Luk 6:48, `G0900` — 1 vers — biztos
- Károli-szó: mély
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélyre” szava itt a(z) βαθύνω (bathünó, „mélyre ás”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: G0900
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G0900 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G0900`, 1 vers: Luk 6:48
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt a βαθύνω (bathünó) fordítása, nem a motívum szaváé.

### 951. sor — TEREMT-001, Mt 18:6, `G2670` — 1 vers — biztos
- Károli-szó: mélység
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „(a tenger) mélysége” szava itt a(z) πέλαγος (pelagosz, „nyílt tenger”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: G3989
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad G3989 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `G3989`, 1 vers: Mt 18:6
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt a πέλαγος (pelagosz) fordítása, nem a motívum szaváé.

### 952. sor — TEREMT-001, Péld 9:18, `H6012` — 1 vers — biztos
- Károli-szó: mély
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „(a pokol) mélye” szava itt a(z) עָמֵק (ámék, „mély”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H6012
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6012 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6012`, 1 vers: Péld 9:18
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava itt az עָמֵק (ámék) fordítása, nem a motívum szaváé.

### 953. sor — TEREMT-001, Péld 22:14, `H7745` — 2 vers — biztos
- Károli-szó: mély
- Mai mondat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava ezekben a versekben főként a(z) שׁוּחָה (súhá, „verem”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H7745
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6013 (2 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6013`, 2 vers — ELTÉR a mai mondattól; külön lexéma-sor kellene (a blokkfájlt / blokk-kulcsot is bontani kell, az új sornak saját igehely kell): Péld 22:14, Péld 23:27
  - javaslat: Összesítő sor 2 versre (a sor igehelye a blokk egy verse áll): a Károli „mély” szava ezekben a versekben az עָמֹק (ámók) fordítása, nem a motívum szaváé.

### 954. sor — TEREMT-001, Péld 25:3, `H6011` — 1 vers — biztos
- Károli-szó: mélység
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt a(z) עֹמֶק (ómek, „mélység”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H6011
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H6011 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H6011`, 1 vers: Péld 25:3
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt az עֹ֫מֶק (ómek) fordítása, nem a motívum szaváé.

### 955. sor — TEREMT-001, Zsolt 7:16, `H7845` — 1 vers — bizonytalan
- Károli-szó: mély
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélyre (vájja)” szava itt a(z) חָפַר (háfar, „ás”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A „verem” a שַׁחַת (sahat). A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [R] „A „verem” a שַׁחַת (sahat)”; [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H2658
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Zsolt 7:16 (nincs Károli–Strong párosítás a szóalakra)
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károliban a „mély” szó áll, de a motívum saját szava a versben nem áll.

### 956. sor — TEREMT-001, Zsolt 69:16, `H0875` — 1 vers — biztos
- Károli-szó: örvény
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „örvény” szava itt a(z) מְצוֹלָה (mecólá, „a tenger mélye”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A „verem” a בְּאֵר (beér). A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [R] „A „verem” a בְּאֵר (beér)”; [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H4688
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H4688 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H4688`, 1 vers: Zsolt 69:16
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „örvény” szava itt a מְצוֹלָה (mecólá) fordítása, nem a motívum szaváé.

### 957. sor — TEREMT-001, Zsolt 95:4, `H4278` — 1 vers — biztos
- Károli-szó: mélység
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt a(z) מֶחְקָר (mehkár, „kikutatott mély hely”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H4278
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad H4278 (1 vers); bizonytalan 0 vers; motívumszó a versben 0 vers
- biztos `H4278`, 1 vers: Zsolt 95:4
  - javaslat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélység” szava itt a מֶחְקָר (mechkár) fordítása, nem a motívum szaváé.

### 958. sor — TEREMT-001, Zsolt 106:43, `H4355` — 1 vers — bizonytalan
- Károli-szó: mély
- Mai mondat: Összesítő sor 1 versre (a sor igehelye a blokk egy verse áll): a Károli „mélyebben” szava itt a(z) מָכַךְ (mákak, „lesüllyed”) fordítása, nem a tehómé; a tehóm és az ἄβυσσος a versekben nem áll. A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll.
- Túllépő rész: [S] „A motívumba csak az a hely tartozik, ahol a héber szövegben a tehóm, az Újszövetségben az ἄβυσσος áll”
- Mai lexéma-állítás: H4355
- Pozitív: a blokk verseiből beépítve: —
- Negatív: kint marad biztos lexéma nélkül; bizonytalan 1 vers; motívumszó a versben 0 vers
- bizonytalan, 1 vers: Zsolt 106:43 (nincs Károli–Strong párosítás a szóalakra)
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

Opus-ellenőr köre (az ellenőr adata, nem a generátor mérése): 30 verses vak minta, a „biztos” javaslatok közül 24/25 helyes; 4 eltérést talált, mind javítva a generátorban (tesztekkel): (1) a Károli-szó minden előfordulása számít (Mt 23:29, Jer 8:21, Ez 32:23); (2) Mt 2:18 bizonytalan; (3) Mk 7:26 „síro-fenicziai” nem a „sír” szó; (4) Luk 6:25 bizonytalan. A minta a javítás előtti változaton készült; a javított változaton nem ismételték.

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
