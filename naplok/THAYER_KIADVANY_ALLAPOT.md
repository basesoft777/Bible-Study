# A Thayer-kiadvány — állás, a szerkesztő szavai, nyitott döntések

*Élő állapotfájl; gazdája az integrátor (bármelyik). Indult 2026-11-30, az integrátor (local_ce865397) megbízásából. Testvérfájl: `naplok/BDB_KIADVANY_ALLAPOT.md` (a BDB-terv, amelyet ez a fájl a Thayerre adaptál). Frissítés: minden új szerkesztői szó és döntés ugyanabban a menetben ide kerül.*

*Proveniencia (a mérések): scope=Thayer-kiadvány felmérés | forras=`adat/forditasok.tsv` (szotar=Thayer), `adat/thayer_szakaszok.tsv`, `adat/thayer_vers_jelentes.tsv`, `adat/thayer_aranyminta.tsv` (`naplok/ELLENOR_F186.md`), `konkordancia/Thayer_teljes.tsv`, `konkordancia/lexikonok_nyers/Thayer.lexicon`, `konkordancia/TAGNT_kivonat.tsv`, `konkordancia/Macula_gorog.tsv`, `konkordancia/Macula_heber_*.tsv`, `adat/karoli_strong/parok_*.tsv`, `adat/licencek.tsv`, `konkordancia/lexikonok_nyers/README.md` 8–26., `naplok/kutatas_2026-10-27/` | ts=2026-11-30 | modell=claude-opus-5-5. A számok szkripttel számoltak (`split('\t')`), a nyers tábla a kontextusba nem került. A webes rész: két keresés, 2026-11-30 (6. pont). Felmérés: kód és adat nem változott, külső félnek nem írtam.*

## 1. A cél

A szerkesztő (2026-11-30): „akkor a thayer állapotfájlba is irjuk be -az is kiadásra szánt , adaptáljuk erre is a bdb tervét - vizsgáld meg kell e valamit másképpen csinálni”. A cél ugyanaz, mint a BDB-nél (bevétel, `IRANY.md` „Bevétel”): a Thayer görög–angol újszövetségi szótár magyar fordításából eladható kiadvány.

## 2. A felmérések és a kész munka (a repóban)

| Fájl / PR | Mit mond |
|---|---|
| #909, #917 (F07, `naplok/THAYER_ELES_naplo.md`, `THAYER_ELES_dontesek.md`) | A fordítás kész: **5 426 Strong, mind lefordítva** (üres sor 0). Batch API, mért kumulatív 112,59 USD az A10 után; a lemondott duplikált adaggal a becslés kb. 121–123 USD (a szerkesztő 120 USD-s keretét valószínűleg meghaladja; a plafon-döntés a szerkesztőé). |
| `adat/forditasok.tsv` (mérés, ez a fájl) | 17 282 Thayer-sor, ebből 17 224 élő (58 `elavult`); `sz<N>` szakaszsor 17 219, `teljes` 5. 4 578 281 karakter, 708 128 szó, ebből 547 478 görög betű/jel. Állapot: `sonnet` 17 218, `kezi` 6; modell: claude-sonnet-5-5 17 267, claude-opus-5-5 14, **üres 1**. A `megjegyzes`-ben „bizonytalan” 251, `manual` 239 élő sor (a D2 kézi pótlása). |
| `adat/thayer_vers_jelentes.tsv` | 64 431 vers→szakasz sor, 5 357 Strong; ebből a szócikk fejében 17 852, jelentéspontos 46 579. Vak aranymintán (seed-203) **194/200**, Wilson 93,6–98,6% (`naplok/ELLENOR_F186.md` 17. sor) — a BDB 94,0%-ával egy szinten. |
| `naplok/F07_A10_KAPUJAVITAS_jelentes.md` | A kapuk a 17 219 Thayer-szakaszon RENDBEN→SÉRTÉS 0. |
| `naplok/kutatas_2026-10-27/jelentesek/Magyar_bibliaprogramok_funkciolefedettsege.md` | A magyar görög szótári piac (6. pont). |

A BDB-kiadvány közös felmérései (#895, #900, #902, #905, #908) a Thayerre is érvényesek, ahol a 4. pont nem mond mást.

## 3. Eldöntve

A BDB-döntések közül, ami a Thayerre **változatlanul átvehető** (a szerkesztő szava a BDB-állapotfájl 3. pontjában, szó szerint):

| Döntés | Szám | Állás a Thayernél |
|---|---|---|
| A gépi fordítást a kiadványon nem jelöljük | DT967 | a BDB-döntés szerint (DT967) |
| Mellékállású egyéni vállalkozás, saját könyveléssel | DT968 | a BDB-döntés szerint (DT968); ugyanaz a vállalkozás adja el |
| Angol kiadvány is, olvasóbarát szeleteléssel | — (irány) | a BDB-irány szerint; az angol Thayer-szöveg közkincs, a bibliaszöveg az angolban BSB (CC0) |
| A rangsor két tengelye; előny a meglévő munkára épülőnek | — (irány) | a BDB-irány szerint |
| Külön digitális termék és az olvasó kiegészíti egymást; a kirakat a szakasz-nézet, nem a szó-lap | DT971 | a BDB-döntés szerint (DT971); az ÚSZ-ben a minta pl. Jakab 1 vagy Márk 1 (5. pont, 2.) |
| A tanulmányozó az olvasó; sorrend: generátor → alap olvasó (Károli-szöveggel) → szakasz-nézet → fizetős réteg | DT972 | a BDB-döntés szerint (DT972); a generátor és a szedés közös a BDB-vel |
| A VPS marad, elé Cloudflare | DT974 | a BDB-döntés szerint (DT974) |
| A teljes verssorrendes kötet a termék, köztes ismétléssel, egy változat | DT976 | **elvben a BDB-döntés szerint (DT976)**, de a méret miatt egy kérdés nyitott (5. pont, 1.) |
| Fizetés (F1–F5) és angol/amerikai eladás (K1–K6) | DT978, DT979 | a BDB-döntés szerint (DT978, DT979); egy fiók, egy számlázó, egy MoR mindkét kiadványra |

**Nem vehető át változatlanul:** a DT966 (licenc) — a Thayer digitális rétegének más a jogi helyzete (4. pont, a); a DT969 (arab/etióp szavak) a Thayerre nem vonatkozik (a görög forrásban ilyen kiesés nincs mérve).

## 4. Miben kell a Thayernél másképp csinálni — pontonként, a repó adatával

### (a) Licenc: a formázási réteg „engedéllyel” — nem azonos a BDB-helyzettel

- **Mit mond a repó:** `adat/licencek.tsv` `Thayer` sora: a mű (1886, 1889) közkincs (DT-F33g), de „a formázási réteg (Tim Morton / Bible Analyzer, "used with permission") feltételei nem ismertek, és a digitális kiadás commitja nincs rögzítve; a kivétel ezt a formázási réteget nem igazolja”. A marvel.bible licenc-oldala (2026-10-02, a sor szó szerinti idézete): „material for this module was previously formatted by Tim Morton, the developer of Bible Analyzer ; used with permission”. A `lexikonok_nyers/README.md` 8–26. sora: a fájlok maguk licenc-jelzést nem tartalmaznak, a besorolás másodkézből való.
- **A különbség a BDB-hez képest:** a BDB-forrás (`DictBDB.json`) README-je maga mondja: „Public domain document”, a DT966 erre épült („a wong teljesebb de az sem plusz betoldás”). A Thayer-modulnál a forrás egy **harmadik fél engedélyére** hivatkozik — ez az engedély Wongnak szólt a marvel.bible-modulhoz; **hogy eladásra kiterjed-e, a repó adatából nem dönthető el**, és az „engedély” szó azt jelzi, hogy Morton a formázást a sajátjának tekinti. Továbbá: a felsőbb forrás verziója nincs rögzítve (Google Drive fájl, `README.md` 3. sor); a repóban a fájl hash-e megvan (`Thayer.lexicon@b184561ea399`, a `thayer_szakaszok.tsv` fejléce).
- **Mit használunk a formázási rétegből:** a magyar szöveg a Thayer szövegének fordítása (`Thayer_teljes.tsv`, a modulból); a vers→jelentéspont tábla viszont a modul **`bcv` hivatkozás-linkjeire** épül (`thayer_vers_jelentes.tsv` fejléce, DT384) — vagyis a kötet „pontos” bejegyzései a formázási réteg linkelési munkáján állnak. A BDB-nél ugyanez volt a helyzet (a `DictBDB.json` hivatkozásai), ott a DT966 lezárta.
- **Javaslat:** (1) szerkesztői döntés a DT966 mintájára, kimondva, hogy a formázás (jelölés és hivatkozás-linkek) új védett anyagot nem hoz; **előtte** (2) egy 0 USD-s ellenőrzés: 20 véletlen szócikk szövegének összevetése a Thayer 1889-es nyomtatott kiadásának nyilvános szkenjével (pl. archive.org), külső megkeresés nélkül — ha a szöveg betűhű, a kiadvány a közkincs mű szövegét adja, nem a formázást. A Morton- vagy Wong-megkeresés külső közlés: csak a szerkesztő szavára, és csak ha a 2. lépés eltérést mutat. **A „Fut” sor szerint ez az első kötet előtti akadály.**
- **Talált hiba (mellékes, a szerkesztőre/integrátorra vár):** a `licencek.tsv` `BDB` sora a „digitális réteg nem szerkesztett anyag” döntést **DT978**-nak írja; a `DONTESEK.md` szerint ez a **DT966** (a DT978 a fizetés). Adatjavítás, ebben a felmérésben nem változtattam.

### (b) A verssorrendes kötet az ÚSZ-re: görög szöveg, szó–Strong illesztés, Károli-pár

| Elem | Forrás a repóban | Licenc (`licencek.tsv`) | Megjegyzés |
|---|---|---|---|
| Szó–Strong a versek sorrendjében | `TAGNT_kivonat.tsv`: 142 096 token, 5 420 Strong | CC BY 4.0, `tisztazott`; kérés: „Please do not redistribute it yourself” (DT-F33a: kérés, nem feltétel) | a TAGNT **amalgám** szöveg (NA27/NA28/Tyn/SBL/WH/TR/Byz jelöléssel); a token-alakot nem nyomtatnám bibliaszövegként: az NA28 szövege védett |
| Nyomtatható görög szöveg | `Macula_gorog.tsv`: **N1904** (Nestle 1904, közkincs) 137 779 és **SBLGNT** 137 741 token, Strong-illesztés 275 516/275 520 | CC BY 4.0 (Biblica, a címkézés); az N1904 szövege közkincs; az SBLGNT CC BY 4.0 (megjelölés kötelező) | **javaslat: a kötet görög szövege N1904** (Macula), vagy SBLGNT megjelöléssel; a BDB-nél a héber szöveg (WLC/TAHOT) kérdése ilyen formában nem állt |
| Károli-pár | `adat/karoli_strong/parok_*.tsv`, ÚSZ: 131 930 pár, mind `alacsony` / `S` (egy modell) | CC BY 4.0 (DT623) | a BDB-kötet ÓSZ-párjai ugyanígy `alacsony`/`S` (Jónás+Zsolt 33 241 sor) — nincs különbség; a párok a TAGNT tokenjeire kulcsolnak, ezért N1904-szövegnél vers+Strong szerinti átkulcsolás kell |
| Az „LXX” oszlop megfelelője | `Macula_heber_*.tsv` `gorog_strong` (megfordítva: mely héber szót fordítja a görög szó az LXX-ben) | CC BY 4.0 | **új, ÚSZ-specifikus többlet: „héber háttér”**; a bejegyzések 75–96%-án van adat (lent) |

**A teljes kötet mérete a #905 szabályával** (bejegyzés a (Strong, jelentéspont) első előfordulásánál; *pontos* = a Thayer által a versre idézett szakasz, *triviális* = legfeljebb egy jelentésszakasz, *közelítő* = az első jelentésszakasz első 300 karaktere; + 72 karakter fejsor, + Károli-pár, + héber háttér; oldal = karakter / 1 800, A5, szedés nélkül, szöveg nélkül) [számítás, a #905 szabályának közelítő átvétele]:

| Könyv | Szó | Bejegyzés (pontos / triviális / közelítő) | Károli-pár a bejegyzések %-án | Héber háttér | **A5 oldal** |
|---|---|---|---|---|---|
| Filemon | 349 | 140 (0 / 46 / 94) | 94,3% | 75,0% | **41** |
| Júdás | 468 | 228 (0 / 82 / 146) | 94,3% | 82,5% | **73** |
| 2János | 249 | 124 (67 / 12 / 45) | 95,2% | 96,0% | **88** |
| Jakab | 1 779 | 717 (396 / 228 / 93) | 97,5% | 84,1% | **387** |
| Galata | 2 270 | 801 (527 / 167 / 107) | 95,9% | 82,0% | **504** |
| Márk | 11 869 | 2 300 (1 348 / 671 / 281) | 93,6% | 82,3% | **1 152** |
| János | 16 076 | 2 038 (1 318 / 445 / 275) | 92,2% | 86,9% | **1 132** |

Összevetés: a BDB-kötet Jónásra 636 szóval 100 A5 (0,16 oldal/szó); Jakab 0,22, Galata 0,22 oldal/szó. **A különbség oka a Thayer néhány óriás szakasza:** a szakaszok mediánja 116 karakter, de a 90. percentilis 669, a legnagyobb 24 473; Jakabban a 10 legnagyobb bejegyzés (G4151 πνεῦμα 12 085 karakter, G4100 8 397, G2980 7 170 …) és az 50 legnagyobb együtt a kötet **35%-a**. Javaslat a 5. pont 1. kérdésében.

### (c) A magyar versenytárs erősebb, mint a héber oldalon

Csak a repó korábbi, nyilvános forrásokból készült felméréséből (`naplok/kutatas_2026-10-27/`, 2026-10-27) és két mai keresésből; külső megkeresés nem volt:

| Versenytárs | Mit ad | Ár, elérés | Forrás |
|---|---|---|---|
| **Biblia-Felfedező: Újszövetségi Ógörög–Magyar Szótár**, 1. és 2. kiadás (a 2.-t Tóth Eszter lektorálta, LXX-szókinccsel bővítette) | Strong-alapú magyar görög szótár; a szerkesztő tapasztalata szerint „egyszerű szótár”; zárt | 5 000 Ft + 2 000 Ft kiegészítő; iOS 6 990 Ft | `jelentesek/Magyar_bibliaprogramok_funkciolefedettsege.md` 16., 44.; `jegyzetek/…/alkalmazasok.md` |
| **szentiras.eu görög ÚSZ** (az ujszov.hu utódja) | szószintű görög→magyar megfelelés, MI-generált görög–magyar szószedet; ingyenes | ingyenes, CC BY-SA, letölthető fájl nincs (API, MCP) | ugyanott 15–16., 50.; `jegyzetek/…/kiegeszites.md` |
| **Bibliatársulat: Balázs, Újszövetségi Szómutató** | görög–magyar szómutató | ingyenes online, zárt | ugyanott 113. |
| Varga Zsigmond: görög–magyar újszövetségi szótár (a repó jegyzete szerint *Újszövetségi görög–magyar szótár*, 1992; egy debreceni emlékkötet lábjegyzete szerint *Görög-magyar szótár az Újszövetség irataihoz*) | nyomtatott, tudományos szótár | online nincs; kiadó és ár nem igazolt | `jegyzetek/…/weboldalak.md` 86.; [derep-okt.drhe.hu](https://derep-okt.drhe.hu/181/2/Orallova%20tettelek_Varga_Zsigmond_Jozsef_436-447-A.pdf) (2026-11-30) |
| Kiss Sándor: *Újszövetségi görög–magyar szómagyarázat* (1990) | nyomtatott | online nincs | `weboldalak.md` 86. |

**Mi a különbség a héber oldalhoz képest:** ott magyar interlineáris és teljes, Strong-alapú héber–magyar szótár nincs (a #900 1.4; a Biblia-Felfedező „Óhéber BDB”-je rövid szótár, igehely-besorolás nélkül); a görög oldalon viszont van **ingyenes szószintű görög→magyar megfelelés** (szentiras.eu) és két nyomtatott tudományos szótár. Ezért az ÚSZ-kötet eladási érve nem a „magyar glossza” (azt a szentiras.eu ingyen adja), hanem az, ami ott nincs: **a Thayer teljes jelentésszakasza a versre** (vak mintán 97% körül pontos), a Károli saját szava a versben, és a héber háttér. Ezt a kirakatnak (DT971) az első sorban kell mutatnia. A Varga-szótár kiadói adatát könyvtári katalógusból (MOKKA/OSZK) érdemes rögzíteni, ha a kötet előszava összevetést mond.

### (d) A nyers jelek: 849 szócikk — a hiba a forrásból jön, javítható jórészt gépi úton

- **A lelet** (a 218c nyersjel-kapu, 2026-11-30, az indító session közlése szerint; proveniencia: manual): Thayer **849 / 5 426** szócikk (páratlan zárójel 566, `[ET]` 239, „,;” 122, tapadás 4).
- **Saját közelítő mérés** (más mintával, ezért a számok kissé eltérnek): a magyar szövegben 791 Strong (zárójel 564, `[ET]` 240, „,;” 39, tapadás 1); **ugyanez az angol forrásban (`Thayer_teljes.tsv`) 783 Strong** (zárójel 556, `[ET]` 240, „,;” 39, tapadás 1). Átfedés: a `[ET]` és a „,;” mind a 279 esetben, a páratlan zárójel **545 / 564** esetben az angol forrásban is ott van; **csak 19 a fordítás hibája** (pl. a 218c-lista E1: G2564 sz7 elhagyott záró zárójele).
- **Ami ebből másképp:** a BDB-nél a hibák egy része a DictBDB kieséseiből jött (L8, Sefaria-visszaállítás); a Thayernél a nyers jel szinte mind **a formázási réteg maradványa** (az `[ET]` a modul belső jele; a „,;” a forrás írásjel-maradéka). A javítás helye ezért a forrás-javítás tábla (`adat/thayer_forras_javitas.tsv`, ma 17 sor) és a magyar szakasz ugyanazon a helyen.
- **Terv:** (1) a `[ET]` (240) és a „,;” gépi szabállyal, 0 USD, forrás- és fordítássor egyszerre, regresszió a 218c-kapuval; (2) a páratlan zárójel (566): eszköz besorolja (a forrásban is páratlan / csak a fordításban), a forrásbeli esetek javítása szakaszonként kézzel vagy kis Batch-körrel, a 19 fordításbeli eset kézzel; (3) a tapadás (4) kézzel. A BDB 888 szócikkje ugyanazzal az eszközzel megy (a BDB-állapotfájl „Fut” pontja).
- **Javítás (F0.70, 2026-11-30; mérés: `eszkozok/nyersjel_meres.py`, proveniencia: `scope=BDB+Thayer | forras=eszkozok/nyersjel_meres.py | ts=2026-11-30`):** hibás szócikk **849 → 15** / 5 426; `[ET]` 239 → **0**, „,;” 122 → **0**, tapadás 4 → **0**; páratlan zárójel 566 → **15** (a forrásban is 14, csak a fordításban 1). A gépi szabályokkal (0 USD) az `[ET]`, a „,;” és a tapadás megy; a páratlan zárójelet Batch-kör javította (a modell csak a beszúrás/törlés helyét mondta, a gép ellenőrizte; nem emberi olvasat). A javítás az `adat/szotar_hu_javitas.tsv`-ben (B78) áll, a forrásszöveg változatlan; a 15 maradék listája: `naplok/F070_nyersjel_maradek.tsv`. Kapu: `eszkozok/lapgen/tesztek/teszt_nyersjel_meres.py`.
- **F0.81 (A4 és C; 2026-12-01; proveniencia: `scope=BDB+Thayer | forras=eszkozok/nyersjel_meres.py | ts=2026-12-01`):** az A4 a hibás szócikket 15 → **6**-ra vitte (9 kézi B78-sor; 6 indokkal nem: G2758, G4551, G1967, G1909, G5456 …). A C-ben az F0.70 zárójelsorainak 1 440 sora visszavonva (a mintaolvasás szerint 35% rossz; DT-F081c), ezért a mai mérés: Thayer **486 / 5 426** hibás szócikk (páratlan zárójel 486: a forrásban is 470, csak a fordításban 16; `[ET]`, „,;”, tapadás 0). A nyersjel-plafon BDB 610 / Thayer 486; N-F081b. A fenti „849 → 15” a visszavonás előtti állapot. Jelentés: `naplok/F0.81_C_jelentes.md`.
- **Munkaigény:** 6. pont.

### (e) Amit a mérés még mutat

1. **Filemon és Júdás: a vers→jelentéspont tábla üres.** A `Thayer.lexicon` `bcv` linkjeiben az 57. (Filemon) és a 65. (Júdás) könyv **egyszer sem** fordul elő (a többi ÚSZ-könyv 94–8 115 linkkel), pedig a szövegben a „Jude 1:” 242-szer áll; ezért a `thayer_vers_jelentes.tsv`-ben Filemonra és Júdásra 0 sor van, és e két kötetben pontos bejegyzés nem lehet (fent: 0 pontos). **Javítva (F0.81 A1, 2026-12-01): Filemon 134, Júdás 248 sor; a nem eldönthető 51: N-F081a.** (Az eredeti leletsor: 0.) Forrás-hiány, nem a mi kódunk hibája; a javítás a szöveges hivatkozás feldolgozása e két könyvre (a DT384 jelöletlen folytatásának mintájára). A kis könyvek „olcsó első kötet” szerepére ez fontos: Filemon és Júdás ma nem jó első kötet; **2János vagy Jakab** igen.
2. **Terminológia-verzió:** a Thayer élő sorai hat változatban (v6 14 505, v5 2 331, v4 333, v3 50, v1 4, üres 1); a BDB-nél lényegében kettő (v3 18 572, v4 11 397; v1 29, üres 2; #895 1. pont). A kötet előtt egységesítés vagy a régi sorok listás átnézése kell.
3. **Két apró adathiány:** 1 sor üres `modell`-lel; 114 TAGNT-Strong (pl. G3165 με, 2 035 token) a Thayerben külön szócikk nélkül áll (a Thayer más címszó alatt tárgyalja) — a kötetben ezek a fő címszóra utalnak; a tokenek 98,0%-a (139 273 / 142 096) közvetlenül lefordított szócikkhez tartozik.
4. **A szakaszolás** egészséges: 17 219 szakaszból 17 045 egyezik a forrással, 174 javítással (`thayer_szakaszok.tsv` `illesztes`).
5. **Az LSJ szerepe:** a Thayer-fordítás láncában LSJ nincs (`eszkozok/thayer_jelolt/` egyetlen fájlja sem hivatkozik rá); a kötetbe az LSJ (CC BY-SA) nem kerülhet zárt rétegbe — a görög lemma a Strong-szótárból jön, mint a BDB-kötetben.
6. **A fordítás minősége:** teljes lektorálás nincs, mint a BDB-nél; a mért pont a vers→szakasz illesztés (97% körül). A DT967 szerint a gépi fordítást nem jelöljük; a szerkesztő mintaolvasása (6. pont) az egyetlen emberi kör.
7. **Ján 1:** a Károli-pár a bejegyzések csak 70,9%-án áll (a könyv egészén 92,2%); nem vizsgáltam, versszámozási eltérés lehet — a kötet generátorának tesztjébe kerüljön.

## 4/A. Fut

- **218c nyersjel-kapu / F0.70:** a Thayer 849 → 15 hibás szócikk, a BDB 888 → 70; a maradék (páratlan zárójel) listája a `naplok/F070_nyersjel_maradek.tsv`-ben (4. (d)).
- **A fordítás költségplafonja** (#917 után): a mért 112,59 USD + a lemondott duplikált adag; a 120 USD-s keret túllépése a szerkesztőé.

## 4/B. A szerkesztő szava a felmérés után (2026-11-30, szó szerint)

- A licencről: „mos mi formázzuk”; pontosítva: „de meg vannak ennek a részletei mint a bdb-nél , azt hogy nem most nem a tervezésre vonatkozott”. Az integrátor értelmezése: a mai láncban a formázás (szakaszolás, fordítás, megjelenítés) már a saját munkánk; a Morton-féle formázás a kiadványba nem kerül.
- Az irányról: „fussunk neki újra. ha jól gondlom ugyanúgy van rá szakaszoló, ugyanúgy könyv szerinti kötetett fel tudunk rá épiteni”; „de online-ra terveztük a bdb -s is”. Az integrátor értelmezése: a Thayer a BDB-terv szerint megy, elsősorban online, az olvasó szakasz-nézetében, teljes szócikkekkel (DT971, DT972, DT976); a kötet mellékág.
- Ebből: az 5. pont 1. kérdése (rövidítés) elvetve, mert ütközik a DT976-tal („a teljes a termék”, „ne legyen két változat”); a 2. (első könyv) online termékben nem kérdés, csak egy esetleges PDF-kötetnél. A 4–7. pont a BDB-terv technikai alapértelmezése. A licenc és az irány döntésként rögzítve (DT981, a szerkesztő 2026-11-30-i kifejezett igenjével: „igen, rögzítsd”); a végleges számot a main-en a számkiosztás adja.

## 5. Nyitott döntések (a szerkesztőé) és javaslat

| # | Kérdés (olvasói mondattal) | Javaslat |
|---|---|---|
| 1 | A teljes görög kötet a Thayer néhány nagyon hosszú szakasza miatt vastagabb, mint a héber (Jakab 387, Márk 1 152 A5 oldal); maradjon minden bejegyzés teljes, vagy a nagyon hosszú szakasz a kötetben rövidítve álljon, utalással a teljesre az olvasóban? (a DT976 alkalmazása) | Felső korlát kb. 1 500 karakter a szakaszra, jelölve „a teljes szakasz az olvasóban”; ez a terjedelmet becslésem szerint a harmadával csökkenti [becslés, nem mérve] |
| 2 | Melyik könyv legyen az első görög kötet? | **Jakab** (387 A5, sok pontos bejegyzés) vagy a kisebb **2János** (88 A5); Filemon és Júdás nem, amíg a hivatkozásaik nincsenek feldolgozva (4. (e) 1.) |
| 3 | A Thayer digitális forrása egy harmadik fél engedélyével formázott anyag; elég-e a BDB-döntés mintájára kimondani, hogy a formázás új védett anyagot nem hoz, egy 20 szócikkes, ingyenes szövegösszevetés után? (licenc, DT966 mintájára) | Igen, az összevetés után; levél a forrás készítőinek csak eltérés esetén, a te szavadra |
| 4 | Melyik görög szöveg álljon a kötetben? | N1904 (közkincs, Macula-címkézéssel); az angol kiadásban ugyanez + BSB |
| 5 | Kerüljön-e a kötetbe a „héber háttér” (melyik héber szót fordítja a görög szó a Septuagintában)? | Igen, a BDB-kötet LXX-oszlopának tükreként, legfeljebb 3 szó, a kapuval |
| 6 | A nyers jelek javítása (a Thayer 849, a BDB 888 szócikke) mehet-e a kötetgenerátor előtt, egy közös eszközzel? | Igen; javarészt gépi, 0 USD |
| 7 | A két kiadvány egy boltban, közös árazással menjen? | Igen: egy fiók, egy számlázó (DT978); az ár az első termékkel (F5) |

## 6. Munkaigény session-időben

*A szerkesztő szabálya szerint session-időben, a becslés ×1,7-tel; az emberi idő külön. A BDB-vel közös munka (generátor, szedés, bolt) egyszer kell.*

| Munka | Session-idő | Emberi idő |
|---|---|---|
| Nyers jelek: eszköz + `[ET]`, „,;” gépi javítás, regresszió (a BDB-vel közösen) | 1 session, kb. 3 óra | – |
| Páratlan zárójel: besorolás és javítás (Thayer 566 + BDB 723) | 1–2 session, kb. 5 óra; ha Batch: kb. 2–5 USD [becslés] | szúrópróba kb. 0,5 óra |
| Licenc-összevetés (20 szócikk a nyomtatott Thayerrel) | < 1 session, kb. 1 óra | a döntés |
| Filemon/Júdás hivatkozás-feldolgozás | < 1 session, kb. 2 óra | – |
| Terminológia-egységesítés (v1–v5 sorok listája, gépi csere, ahol szabály van) | 1 session, kb. 3 óra | – |
| A verssorrendes generátor görög ága (TAGNT/N1904 átkulcsolás, héber háttér, szakasz-korlát) | 1 session, kb. 4 óra (a BDB-generátorra épül) | – |
| Szedés: a BDB-szedésre épül (görög betűkészlet, balról jobbra — egyszerűbb, mint a héber) | < 1 session, kb. 2 óra | – |
| Utána könyvenként | kb. 1 óra | mintaolvasás kb. 2 óra (a szerkesztő) |

Összesen az első görög kötetig, a BDB-vel közös részek nélkül: **kb. 5–7 session, 20–25 óra** [becslés ×1,7]; a szerkesztő ideje: a döntések és kb. 2–3 óra mintaolvasás.
