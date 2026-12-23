# F241 KI22.18 — 20 soros próba és ár (2026-12-22)

**Lelet:** 631 elutasított sor (ebből 128 összesítő sor, 4135 vers); a 20 soros próbán 16 igaz, 4 hamis, 0 nem eldönthető.
Az ítéletek a sonnet-alágenséi, független (Opus) ellenőrzés még nem volt; nem a `--itelet` mérce alakjában állnak.

- Minta: `random.seed 2218`, 16 egyenkénti + 4 összesítő sor (`csomag.py <mappa>` írja a `minta20.md`-t).
- Hamis: a jeloltek.tsv 853, 918, 666, 805. sora.
- Ár (claude-sonnet-5-6, 16 kérés): 113 486 gyorsítótár-írás, 1 435 041 gyorsítótár-olvasás, 24 979 kimeneti token; aktív idő kb. 3 perc.
- Három összesítő sorban a blokklista több verset ad, mint az indok (60/58, 18/15, 68/67); az oka nincs megnézve.

## Ítéletek

```
sor	hash	igehely	itelet	tanu	megjegyzes
299	7600235bd52b	Zsolt 104:30	igaz	Zsolt 104:30: H7971 תְּשַׁלַּח · H7307 רוּחֲ · H1254 יִבָּרֵאוּן · H2318 תְחַדֵּשׁ · H6440 · H0127; H8414/H0922 nincs. TSK_kereszthivatkozasok: 1Móz 1:2 → Zsolt 104:30 Votes=61	A kereszthivatkozás-célpont állítás is igazolva.
396	b2c9b31995c1	Péld 24:31	igaz	Péld 24:31: H7063 קִמְּשֹׂנִים, H2738 חֲרֻלִּים; LXX_OS Péld 24:31: nincs ἄκανθα/τρίβολος. 1Móz 3:18 LXX ἀκάνθας καὶ τριβόλους; Hós 10:8 LXX ἄκανθαι καὶ τρίβολοι; Zsid 6:8 G0173 ἀκάνθας G5146 τριβόλους; Jób 31:40 H2336 חוֹחַ H0890 בָאְשָׁה	
616	490e5ea113a9	Zsid 11:16	igaz	Zsid 11:16: G1941 ἐπικαλεῖσθαι (Macula_gorog: V-PPN, "to be called"), G2316 θεὸς, G0846 αὐτῶν	Az igealak középső/szenvedő egybeesik (PPN = passzív infinitivus); a נִקְרָא עַל párhuzam értelmezés, ἐπί nincs a versben.
853	df237cbe527e	1Móz 6:5 ↔ 1Móz 6:7	hamis	1Móz 6:5 H0120 הָאָדָם, H3068 יְהוָה; 1Móz 6:7 H0120 הָאָדָם, H3068 יְהוָה; LXX mindkettőben ἄνθρωπος, γῆ	Van szó szerinti visszatérés (הָאָדָם). A sablon mögötti szabály (F182_kapcsolat_dontes.py) a köznapi szavakat kizárja és legalább 2 nem köznapi szót kér; ez az indok szövegéből nem derül ki. Lánc-szó, szópár nincs.
715	82e52720654a	Zsolt 73:25	igaz	Zsolt 73:25: H8064 שָּׁמָיִם · H5973 עִמְּ · H2654 חָפַצְתִּי · H0776 אָרֶץ; H7585 nincs; LXX-ben nincs ᾅδης. BDB H7585 (bdb_vers_jelentes sorszam 85): Psa 73:25	A BDB a "Psa 73:23; Psa 73:25" helyet compare-ként idézi a šəʾōl szócikkben; a „hádész szócikk” (G0086) idézetét nem találtam a vers_jelentes táblákban (az „illetve” miatt nem hiba).
543	2f06bee9d6b2	1Móz 25:22	igaz	1Móz 25:22: H7533, H1875 דְרֹשׁ, H3068; nincs H7121/H8034. 25:25 H7121 יִּקְרְאוּ H8034 שְׁמוֹ H6215; 25:26 H7121 יִּקְרָא H8034 שְׁמוֹ H3290; Károli 25:25: „azért nevezék nevét Ézsaúnak”	
520	cd8e4bb4d4b0	Róm 10:11	igaz	Róm 10:11: G3004 G1124 G3956 G4100 πιστεύων G2617 καταισχυνθήσεται; G1941 és G2564 nincs	
918	9d8cbf958e06	Hós 4:1-3 ↔ Mik 6:12	hamis	Hós 4:1 H3427 יוֹשְׁבֵי (4:3 יוֹשֵׁב); Mik 6:12 H3427 יֹשְׁבֶיהָ; LXX mindkettőben κατοικέω	Van szó szerinti visszatérés (יָשַׁב, „lakói”); a jelöltnapló maga is rögzíti (kozos_tartalmi_strong=H3427). Lánc-szó nincs. „A két versben” valójában 3+1 vers.
447	ee8b30318041	1Sám 14:24	igaz	1Sám 14:24: H0422 יֹּאֶל, H0779 אָרוּר, H5358 נִקַּמְתִּי; H0127 nincs	Eskü-átok a versben. A következmény-terjedés hiánya határítélet, nem vizsgáltam.
819	36a52e044545	Róm 8:22	igaz	Róm 8:22: G4959 συστενάζει G4944 συνωδίνει G2937 κτίσις; Róm 8:21: G5356 φθορᾶς; adat/elofordulasok.tsv: HAMART-001 Róm 8:21	
441	b6fa8e0f499b	Ámós 8:2	igaz	Ámós 8:2: H0935 בָּא H7093 קֵּץ; 1Móz 6:13: H7093 קֵץ … H0935 בָּא; Ámós 8:2-ben lánc-szó nincs; TSK 1Móz 6:13 a jelölt forrása	Kétértelmű: „más kulcsszóval” csak „nem lánc-szóval” értelemben igaz; a קֵץ a 6:13-ban is ott áll.
326	7dfa7875f36f	Jer 9:10	igaz	Jer 9:10: H5775 עוֹף H8064 שָּׁמַיִם H0929 בְּהֵמָה H5074 נָדְדוּ; H8414/H0922 nincs. Jer 4:25: H5775 H8064 H5074 נָדָדוּ; Jer 4:23: H8414 תֹהוּ H0922 בֹהוּ; TSK Jer 4:23→Jer 9:10 Votes=8	Az idézett Károli-mondat a 9:10 szövege (nem a 4:25-é).
573	3c6f39fe0cd5	Róm 2:8	igaz	Róm 2:8: G2052 ἐριθείας … G3709 ὀργὴ G2372 θυμός; G1941 nincs, G3686 nincs. jeloltek.tsv jelolt_forras: TSK/Károli-KH 1Pét 1:17	
666	a59ac1beec4c	Ez 28:17	hamis	Ez 28:17: H7843 שִׁחַתָּ (שָׁחַת) חָכְמָתְךָ; Ez 28:16: H4390 מָלוּ H2555 חָמָס, H7843 nincs	Az „új láncelem nélkül” hamis: a 28:17-ben a lánc romlás-igéje (sáchat, H7843) áll, amely a 28:16-ban nincs. A többi állítás igaz.
539	f12ce0380141	Ézs 58:9	igaz	Ézs 58:9: H7121 תִּקְרָא H3068 יהוָה H6030 יַעֲנֶה; H8034 nincs	A יהוה a קָרָא mellett áll, de a יַעֲנֶה alanyaként; „az Úr neve nem áll mellette” csak a név-formulára értve pontos.
325	d77671fa4553	Jel 20:11	igaz	Jel 20:11: G5343 ἔφυγεν G1093 γῆ G3772 οὐρανός G5117 τόπος; H8414/H0922 nincs. TSK Jer 4:23→Jel 20:11 Votes=12	
756	49b7179aa964	4Móz 33:55	igaz	4Móz 33:55: H7899 שִׂכִּים, H6796 צְנִינִם; Károli „tövisekké a ti oldalaitokban”; lánc-Strong: csak H6440 (מִפְּנֵי), H0127 nincs. F123 blokkok: karoli tövis|H6796 és tövis|H7899	Gépi 1/1. A H6440 a lánc-listán szerepel, de csak a „föld színe” fordulatban (H0127-tel).
937	09cbd4842b2f	2Kor 11:25	igaz	2Kor 11:25: G1037 βυθῷ; G0012 és H8415 nincs; MCGED G1037 „the bottom, lowest part; the deep, sea”; Károli „mélységben”	Gépi 1/1.
805	f2c9bc2c6087	1Krón 2:8	hamis	H7451 mind a 6 versben hiányzik (TAHOT). H7489: 2Móz 21:8 רָעָה, Mik 3:4 הֵרֵעוּ, Ézs 3:12 רָע (BDB „Isa 3:11”). 1Krón 2:8: H0387 אֵיתָן H5838; BDB „Gen 38:7 = 1Chr 2:8” (H7451 רַע a 1Krón 2:3-ban). 2Móz 11:2: H7453 רֵעֵהוּ; BDB „רע עֲצַת Exod 11:2” (a H7451 + H6098 az Ez 11:2-ben). Péld 15:8: H7563 רְשָׁעִים; a H7451 רָעִים a Péld 15:3-ban	Gépi 6/6: a szó nem áll, és a BDB idézi (6/6). Az ok (versszámozás vagy rokon alak) csak 3/6-ra áll (2Móz 21:8, Mik 3:4, Ézs 3:12); 1Krón 2:8, 2Móz 11:2, Péld 15:8 hibás szótári/adatbeli hivatkozásnak látszik.
639	3d526eb0a809	1Kir 2:24	igaz	1Kir 2:24: H2416 חַי; 359/359 versben H2416 (חַי 192, חַיִּים 114, חַיָּה 86 előfordulás), H5315 0, H7307 0, G4151/G5590/G4152/G5591 0; BDB H2416 vers_jelentes 359/359	Gépi 359/359, a blokk-TSV halmaza egyezik. Nem gépi: a motívum-kritérium és a „módszertani naplóban a teljes lista”.
```

## Második próba (2026-12-23, `45c0bb3a7`): MEGÁLLÁS, hibás ítélet van a mintán

**Lelet:** az Opus-ellenőr szerint a 20 sorból 13 helyes, 2 hibás (396, 805), 5 vitatható (853, 918, 715, 441, 539). A teljes olvasás nem indult el.

Ár (13 modellsor, 2 alágens): 108 957 cache-írás, 172 313 cache-olvasás, 7 854 kimeneti token.

### A két hibás ítélet (mindkettő oka a gépi csomagoló vagy a csomag utasítása)
- **396** (`hamis`, helyesen `igaz`): a `csomag.py` `cimke()` az előfordulást csak pontos versre keresi, tartományra nem. A Zsid 6:8 a `HAMART-001 | Zsid 6:7-8` sorban a motívumban van (`adat/elofordulasok.tsv:242`), a csomag mégis „nincs sora”-t írt. Az ellenőr mérése: a 183 ilyen címkéből 120 téves (nem mértem újra).
- **805** (`igaz`, helyesen `hamis`): a modell „a blokkból nem ellenőrizhető” megjegyzéssel is `igaz`-at adott. A szó az 1Krón 2:3-ban áll, nem a 2:8-ban (TAHOT), az ellenőr szerint a 2Móz 11:2 helyett Ez 11:2, a Péld 15:8 helyett 15:3.

### A gépi előszűrő a teljes anyagon (151 sor) nem fűzhető össze (az ellenőr lelete, csak a fenti két pontot ellenőriztem)
- A `_karoli` 55 gépi `igaz` sorából 18-ban a „fordítja” állítás legalább egy versre hamis (a gép csak a szó meglétét nézi): 746, 747, 750, 751, 757, 761, 762, 767, 769, 773, 777, 778, 780, 781, 787, 794, 800, 803.
- A `_karoli` `sajat` ellenőrzése újszövetségi versnél üres (744, 778).
- 690: gépi `igaz`, de a „hívás, kiáltás vagy meghívás” tagmondatot a gép nem nézte.
- `_kapcsolat`: a 14 gépi `hamis` a szó szerinti olvasat; az F182 küszöbe (legalább két nem köznapi szó) szerint mind `igaz` volna. További 12 azonos indokú sor a modellhez megy.

### Javítási javaslatok
1. `cimke()` bontsa ki a tartományokat. 2. `_karoli`: `igaz` csak a `adat/karoli_strong/parok_*.tsv` versenkénti megerősítésével. 3. `sajat` görög megfelelőkkel. 4. Gépi `igaz` csak akkor, ha minden tagmondathoz van vizsgálat. 5. Egy fogalom a „szó szerinti visszatérés”-re (döntés kell). 6. Utasítás: nem igazolt ok-állítás soha nem `igaz`. 7. Szótár-sorokhoz a szó valódi helye a fejezetben. 8. Visszatérésnél két tanú; a gépi hiány-tanú is „horgony” jelölésű.

## Megállás (2026-12-23, kapitány)

A 631 sor olvasói ítélete és az új próba nem indul; új hatókör a szerkesztő döntése után jön. A javító alágens leállítva, a `csomag.py` a `45c0bb3a7` állapotában maradt (a fenti hibákkal; a gépi ítéletei nem használhatók).

- Összesítő sorok eltérése (60/58, 18/15, 68/67): a hiányzó versek a `jeloltek.tsv`-ben külön sorban állnak (Jób 12:10, Jón 4:8: 628–629. sor; a 731. és 732. sor `forras_kereses`-e nevezi meg a sajátjait).
- Glossza-mintából származó indokok: `F123_HAMART2_u1_blokkok.py` (HAMART-001, 735–811 közötti sorok) és `F239_U1_02_osztaly.py` (TEREMT-001, 933–962).
