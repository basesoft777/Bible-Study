# F266 Z18: a lapgenerátor mondatfajta-leltára

*scope=TEREMT-001,HAMART-001,ISTENTISZT-001@git:564df4fe | forras=~/.pardes/gyors_proba/lexikon/*_nyom.tsv, adat/lapgen_sablonok.tsv | ts=2026-12-06T11:35:10+01:00*

## Összesítés

- mondatfajta (sablonkulcs × értékosztály): **908**; sablonkulcs a lapokon: **800** (a sablontáblában: 1103)
- a lapon álló sablon-előfordulás laponként: TEREMT-001 2504, HAMART-001 8860, ISTENTISZT-001 3345
- (a) egyik lap által sem hívott kulcs: **300**; (b) meghívott, de lapra nem került kulcs: **3**; (c) hiányzó osztályú számos paraméter: **454**; (d) a lapra nem került sablonhívás: **1089** hívás, **63** kulcson (ebből **60** kulcs máshol a lapon áll)
- lefedettség: 523217 látható karakterből 0 (0.00%) esik nyomtartományon kívülre

## Hogyan olvasd

A leltár a lapot nem helyettesíti: a lapot a helyén olvasd, a leltár azt mondja meg, hogy a lap egy-egy mondata melyik sablonból készült, és milyen értékosztállyal (`n=1`: egy; `n=tobb`: több; `0`: nulla; `-`: nincs számos paraméter). Egy sor egy mondatfajta; a `T/H/I` oszlop a három lapon (TEREMT-001, HAMART-001, ISTENTISZT-001) álló előfordulások száma. A `hibák` a `lapgen.hibafajta` kapuinak találatai, amelyek ezen a mondatfajtán állnak (fajta:db); a példa a lapról vett első előfordulás. A hiánylistákat a Z19 olvasója a „mi nem jelenik meg a lapokon” kérdéshez, a Z20 a hiányzó egy-, több- és nullaelemes változatok jelöltjeihez használja.

## Mondatfajták szakaszonként

### szakasz: keret (28 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `cim.szamozott` | sorszam=1 | 14/14/14 | - | 1. Döntési út |
| `cim.szamozott` | sorszam=tobb | 145/141/136 | - | 2. Előfordulások |
| `cim.alpont` | szakasz=1,alpont=1 | 1/1/1 | - | 1.1. A keresés tárgya |
| `cim.alpont` | szakasz=1,alpont=tobb | 4/4/4 | - | 1.2. A keresés forrásai |
| `cim.alpont` | szakasz=tobb,alpont=1 | 3/3/3 | - | 2.1. Az igehelyek szövege |
| `cim.alpont` | szakasz=tobb,alpont=tobb | 13/16/16 | - | 4.2. Részletes szócikk |
| `jel.nincs` | - | 0/36/1 | - | — |
| `ertek.nev` | - | 112/303/129 | ALLITAS_SZAM:3 | A szavak minden előfordulása |
| `lista.vesszo` | elemek=1 | 3/16/2 | - | Jel 9:2 |
| `lista.vesszo` | elemek=tobb | 5/12/7 | - | Luk 8:31, Róm 10:7, Jel 9:1, 9:11, 11:7, 17:8, 20:1, 20:3 |
| `cim.dontesi_ut` | - | 14/14/14 | - | Döntési út |
| `cim.szocikkek` | - | 35/35/35 | - | Szótári háttér |
| `cim.hatastortenet` | - | 2/2/2 | - | Hatástörténet: ókori fordítások és értelmezők |
| `cim.hatastortenet.rovid` | - | 26/27/22 | - | Hatástörténet |
| `cim.lxx` | - | 17/17/17 | - | A Septuaginta görög megfelelői |
| `szamnev.1` | - | 2/0/0 | - | egy |
| `szamnev.2` | - | 0/2/2 | - | két |
| `szam` | n=1 | 1/0/0 | - | 1 |
| `szam` | n=tobb | 3/45/15 | - | 94 |
| `cim.kereszthivatkozasok` | - | 14/15/15 | - | Kereszthivatkozások |
| `cim.kapcsolatok` | - | 9/3/3 | - | Kapcsolatok |
| `cim.kapcsolodo` | - | 5/5/5 | - | Kapcsolódó motívumok |
| `cim.kivonat` | - | 3/3/3 | - | Kivonat |
| `cim.tartalom` | - | 1/1/1 | - | Tartalomjegyzék |
| `cim.jelmagyarazat` | - | 2/2/2 | - | Jelmagyarázat és rövidítések |
| `cim.kizart` | - | 14/14/14 | - | Kizárt és vizsgált helyek |
| `cim.idezes` | - | 2/2/2 | - | Irodalom és idézés |
| `cim.kolofon` | - | 3/4/4 | - | Kolofon |

### szakasz: 2 (70 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `cim.elofordulasok` | - | 19/19/19 | ISMETLES:3 | Előfordulások |
| `e2.osszegzo` | mondatok=tobb | 1/1/1 | - | A motívum 43 igehelyen fordul elő, 14 bibliai könyvben (35 ószövetségi, 8 újszö… |
| `e2.lelet.ket_szovetseg` | n=tobb,konyvek=tobb,osz=tobb,usz=tobb | 1/1/1 | - | A motívum 43 igehelyen fordul elő, 14 bibliai könyvben (35 ószövetségi, 8 újszö… |
| `e2.megb.vegyes` | magas=tobb,tobbi=tobb | 1/1/0 | - | A helyek közül 38 biztosabban, 5 kevésbé biztosan azonosítható. |
| `e2.megb.mind` | magas=tobb | 0/0/1 | - | Mind a 20 hely azonosítása biztos. |
| `e2.kov.sulypont` | db=tobb | 0/1/0 | - | A motívum súlypontja Mózes első könyve (23 hely). |
| `e2.kov.fokent_osz` | - | 1/1/0 | - | A motívum főként ószövetségi. |
| `e2.hatokor` | n=tobb,szakasz=tobb,alpont=1 | 1/1/1 | - | *A táblázat a motívum 43 igehelyét sorolja fel kanonikus sorrendben (forrás: a … |
| `e2.fejlec.igehely` | - | 1/1/1 | - | Igehely |
| `e2.fejlec.kulcsszo` | - | 1/1/1 | - | Kulcsszó |
| `e2.fejlec.jelentes` | - | 1/1/1 | - | Jelentés (a szó) |
| `e2.fejlec.funkcio` | - | 1/1/1 | - | Funkció (a motívumban) |
| `e2.fejlec.pardes` | - | 1/1/1 | - | PaRDeS-szint |
| `e2.fejlec.strong` | - | 1/1/1 | - | Strong-szótári szám |
| `e2.fejlec.ubs` | - | 1/1/1 | - | Az Egyesült Bibliatársaságok szótára szerinti jelentés |
| `e2.fejlec.megbizhatosag` | - | 1/1/1 | - | Az azonosítás bizonyossága és alapja |
| `e2.igehely_link` | - | 59/59/22 | - | [1Móz 1:2](#ige-1móz-1-2) |
| `e2.kulcsszo` | alakok=1 | 43/49/4 | - | mélység — תְה֑וֹם (tehóm) |
| `e2.kulcsszo` | alakok=tobb | 0/0/16 | - | segítségül hívni az Úrnak nevét — לִקְרֹ֖א (likró); בְּשֵׁ֥ם (besém) |
| `e2.alak.kiejtessel` | - | 43/49/36 | - | תְה֑וֹם (tehóm) |
| `e2.jelentes.tematikus` | - | 0/1/0 | - | Tematikus kapcsolat: a motívum jellegzetes szava nélkül. |
| `e2.pardes` | szintek=1 | 37/96/39 | - | Remez |
| `e2.pardes` | szintek=tobb | 7/10/0 | - | Peshat/Remez |
| `e2.strong` | strongok=1 | 43/49/4 | - | H8415 |
| `e2.strong` | strongok=tobb | 0/0/16 | - | H7121+H8034 |
| `e2.megb_cella` | - | 43/49/20 | - | biztos · a szó gépi azonosítása alapján |
| `e2.ubs.glossza` | - | 41/52/38 | - | óceán; nagy mélység [ⓘ](/szo/H8415) |
| `e2.ubs.nem_egyertelmu` | - | 1/4/0 | - | mélység; a gonosz lelkek lakóhelye; igen mély hely [ⓘ](/szo/G0012) *(lehetséges… |
| `e2.ubs.mt` | - | 1/0/3 | - | óceán; nagy mélység [ⓘ](/szo/H8415) *(a héber szöveg versszámozása szerint: Jób… |
| `e2.ubs.lista` | elemek=1 | 41/46/34 | - | óceán; nagy mélység [ⓘ](/szo/H8415) |
| `e2.ubs.lista` | elemek=tobb | 0/3/2 | - | gonoszság (cselekedetek) [ⓘ](/szo/H7451); gonoszság; gonosz terv; helytelenség … |
| `e2.ubs.tokenek` | tokenek=tobb | 0/0/16 | - | H7121: kiáltani [ⓘ](/szo/H7121); nevezni; nevet adni [ⓘ](/szo/H7121) · H8034: n… |
| `e2.ubs.tokenenkent` | - | 0/0/32 | - | H7121: kiáltani [ⓘ](/szo/H7121); nevezni; nevet adni [ⓘ](/szo/H7121) |
| `e2.dbh.egyik_sem` | elemek=1 | 2/0/0 | - | — *(a héber szótár (DBH) hivatkozása itt nem vizsgálható, mert a vers héber szö… |
| `e2.dbh.ok.szamozas_elteres` | - | 2/0/0 | - | a héber szótár (DBH) hivatkozása itt nem vizsgálható, mert a vers héber szöveg … |
| `e2.ubs_magyarazat` | - | 1/1/1 | - | *Az Egyesült Bibliatársaságok szótára szerinti jelentés az Egyesült Bibliatársa… |
| `e2.jel.szotarral` | - | 0/5/4 | - | Thayer 1 |
| `e2.jelentes.cimke` | - | 34/34/25 | - | az ősóceán, mélység a héber kozmogóniában · 3 |
| `e2.jelentes.szocikk_egesze.cella` | - | 0/14/0 | - | Szócikk egésze — fájdalom, fáradság |
| `e2.jelentes.nincs_hozzarendeles` | - | 9/0/11 | - | — |
| `e2.jelentes.tokenek` | tokenek=tobb | 0/0/16 | - | H7121: segítségül hívni · Qal 2.c; H8034: — |
| `e2.jelentes.tokenenkent` | - | 0/4/36 | - | H5496: felbújtani |
| `e2.igazolas.heber` | - | 3/14/13 | - | A szó a STEPBible héber szövegében áll. |
| `e2.igazolas.ujszovetsegi` | - | 1/2/1 | - | Újszövetségi hely: a szó a görög szövegben áll. |
| `e2.jegyzet` | - | 2/16/0 | ISMETLES:3 | A szó a STEPBible héber szövegében áll. A jelentés: a BDB az 1. szakaszban maga… |
| `e2.jegyzet.csak_igazolas` | - | 1/0/0 | - | Újszövetségi hely: a szó a görög szövegben áll. |
| `e2.jegyzet.ures` | - | 0/1/0 | - | Forrás: a motívum adattáblái. |
| `e2.jegyzet.szavankent` | - | 0/0/2 | - | a besém szónál: a BDB maga idézi a helyet |
| `e2.jegyzet.a_jelentes` | - | 0/0/1 | - | A jelentés: szerkesztői hozzárendelés a szótár tagolása szerint; a Thayer a hel… |
| `e2.jegyzet.tematikus_sajat.gorog` | - | 0/1/0 | - | Tematikus kapcsolat: a versben szereplő görög szó, a κατάθεμα (katathema), nem … |
| `e2.jm.bdb_pelda` | - | 1/8/0 | - | a BDB az 1. szakaszban maga idézi a helyet |
| `e2.jm.masutt_is` | - | 0/1/0 | - | a BDB a helyet a 3. szakaszban is idézi |
| `e2.jm.kutatoi` | - | 0/5/0 | - | BDB szótárában Qal jelöli a jelentést |
| `e2.jm.kutatoi.fej` | - | 0/1/0 | - | Thayer szócikkének eleje |
| `e2.jm.tagolatlan` | - | 0/1/0 | - | a szócikk egésze (a szótár nem tagolja számozott jelentésekre) |
| `e2.jm.tobb_token` | - | 1/0/2 | - | a BDB idézi a verset, de a szó kétszer áll benne, ezért nem példahely |
| `e2.jm.tartomanyban` | - | 0/0/1 | - | a BDB a helyet csak az 1Kir 18:24–25 tartományban idézi, ezért nem példahely |
| `e2.jm.tartomany` | veg=tobb | 0/0/1 | - | 1Kir 18:24–25 |
| `e2.jm.sajtohiba` | - | 0/0/1 | - | a BDB maga idézi a helyet; a szótár szövegében sajtóhibával „26:35” áll |
| `e2.jm.maga_idezi` | - | 0/0/6 | - | a BDB maga idézi a helyet |
| `e2.jm.szerkesztoi` | - | 0/0/5 | - | szerkesztői hozzárendelés a szótár tagolása szerint |
| `e2.jm.szerkesztoi.thayer` | n=tobb | 0/0/1 | - | szerkesztői hozzárendelés a szótár tagolása szerint; a Thayer a helyet az 5. je… |
| `e2.jm.ketes.tanu` | - | 1/0/0 | - | *A jelölt sor jelentéspontja bizonytalan: a szótár két független tagolása más p… |
| `e2.jegyzet.ketes` | - | 1/0/0 | - | A szó a STEPBible héber szövegében áll. *A jelölt sor jelentéspontja bizonytala… |
| `e2.ures_jel` | - | 0/0/1 | - | A »—« a „Jelentés (a szó)” oszlopban azt jelzi, hogy a szótár az adott szóhoz e… |
| `e2.ures_jel.oszlop` | - | 1/0/0 | - | A »—« a „Jelentés (a szó)” oszlopban és az Egyesült Bibliatársaságok szótára sz… |
| `e2.jegyzet.mondatok.igazolassal` | mondatok=1 | 0/0/12 | - | A szó a STEPBible héber szövegében áll. Mindkét szónál (likró és besém): a BDB … |
| `e2.jegyzet.mondatok.igazolassal` | mondatok=tobb | 0/0/2 | - | A szó a STEPBible héber szövegében áll. A vajjikrá szónál: szerkesztői hozzáren… |
| `e2.jegyzet.szavankent.elso` | - | 0/0/8 | ISMETLES:2 | A vajjikrá szónál: szerkesztői hozzárendelés a szótár tagolása szerint |
| `e2.jegyzet.mindket_szonal` | szavak=tobb | 0/0/5 | ISMETLES:2 | Mindkét szónál (likró és besém): a BDB idézi a verset, de a szó kétszer áll ben… |

### szakasz: 2.1 (5 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `cim.elofordulasok.szoveg` | - | 1/1/1 | - | Az igehelyek szövege |
| `e21.bevezeto` | - | 1/1/1 | - | A fenti táblázat igehelyeinek teljes szövege a Károli-fordításban, a motívumot … |
| `e21.igehely` | - | 43/49/20 | - | **1Móz 1:2** |
| `e21.vers` | - | 44/56/20 | - | *A föld pedig kietlen és puszta vala, és setétség vala a mélység színén, és az … |
| `e21.funkcio` | - | 43/49/20 | - | Funkció: a motívum első helye: a mélység a teremtés kezdetén, sötétséggel a szí… |

### szakasz: melleklet (14 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `kz.cim` | - | 1/1/1 | - | 📎 TEREMT-001 — Kizárt és vizsgált versek (melléklet) |
| `kz.bevezeto` | bent=tobb,kizart=tobb | 1/1/1 | - | A [TEREMT-001 lap](TEREMT-001_TUDOMANYOS.md#1-döntési-út) Döntési útjának mellé… |
| `kz.osszeadas` | csoport=tobb,egyen=tobb,kizart=tobb | 1/1/1 | - | **Összesen:** 96 közös ok alapján kizárt + 4 egyenként elutasított = 100 vers. |
| `kz.cim.csoport` | - | 1/1/1 | - | Csoportosan kizárt versek, okonként |
| `kz.cim.egyen` | - | 1/1/1 | - | Egyenként elutasított versek, okonként |
| `kz.ok_cim` | n=1 | 2/1/5 | - | a Septuaginta többlete, a héberben nincs tehóm — 1 vers |
| `kz.ok_cim` | n=tobb | 3/29/13 | - | a Károli mélység-szava más szót fordít — 94 vers |
| `kz.lista_cim` | n=tobb | 1/9/9 | NEVELO_SZAM:2 | A 94 vers |
| `kz.konyv_sor` | db=1,versek=1 | 22/77/65 | - | - **Bír** (1): 4:21 |
| `kz.konyv_sor` | db=tobb,versek=tobb | 13/138/86 | - | - **1Móz** (2): 2:21, 15:12 |
| `kz.forrassorok.cim` | - | 1/1/1 | - | A teljesség-mérés forrássorai |
| `kz.forrassorok.bevezeto` | szakasz=1,alpont=tobb | 1/1/1 | NEVELO_SZAM:3 | A 1.2. pontban szereplő versszámok keresésenként: |
| `kz.forrassorok.kereses` | n=tobb | 3/3/3 | - | - **A szavak minden előfordulása** (44 vers) |
| `kz.forras.datum_nelkul` | - | 1/1/1 | - | *Forrás: a vizsgált helyek döntésnaplója és a teljesség-mérés csoportlistája (a… |

### szakasz: 1 (79 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `cim.dontesi_ut.targy` | - | 1/1/1 | - | A keresés tárgya |
| `cim.dontesi_ut.forrasok` | - | 1/1/1 | - | A keresés forrásai |
| `cim.dontesi_ut.kiesett` | - | 1/1/1 | - | Mi esett ki és miért |
| `cim.dontesi_ut.maradt` | - | 1/1/1 | - | Mi maradt és miért |
| `cim.dontesi_ut.hatar` | - | 1/1/1 | - | Határesetek és nyitott kérdések |
| `cim.ertelmezes` | - | 5/5/5 | - | Értelmezés |
| `cim.modszertan` | - | 4/4/4 | - | Módszertan és nyitott kérdések |
| `d1.bevezeto` | osszes=tobb,bent=tobb | 1/1/1 | - | Ez a szakasz azt mutatja meg, hogyan jutott el a vizsgálat az igehelyekig: mit … |
| `d1.szam` | n=tobb | 3/4/4 | - | 44 |
| `d1.szam.kiemelt` | n=tobb | 5/5/5 | - | **144** |
| `d11.targy` | elemek=tobb,szakasz=1,forrasok=tobb,kiesett=tobb,maradt=tobb | 1/1/1 | - | A keresés tárgyát [Mi tartozik ide, és mi nem](#mi-tartozik-ide) határozza meg.… |
| `d11.elem.heber` | n=1 | 1/0/0 | - | 1 héber szóra |
| `d11.elem.heber` | n=tobb | 0/1/1 | - | 8 héber szóra |
| `d11.elem.gorog` | n=1 | 1/0/1 | - | 1 görög szóra |
| `d11.elem.gorog` | n=tobb | 0/1/0 | - | 5 görög szóra |
| `d11.elem.szopar` | n=1 | 0/0/1 | - | 1 szópárra |
| `d11.elem.szopar` | n=tobb | 0/1/0 | - | 3 szópárra |
| `d12.szavak` | szavak=tobb | 1/1/1 | - | **A motívum szavai:** תְּהוֹם (tehóm), mélység; ἄβυσσος (abüsszosz), mélység. |
| `d12.szo` | - | 71/322/108 | ISMETLES:1 | תְּהוֹם (tehóm) |
| `d12.szo.strong` | - | 5/93/61 | - | H4688 |
| `d12.szo.jelentessel` | - | 2/13/3 | - | תְּהוֹם (tehóm), mélység |
| `d12.fejlec.kereses` | - | 1/1/1 | - | Keresés |
| `d12.fejlec.vers` | - | 1/1/1 | - | Vers |
| `d12.fejlec.mit` | - | 1/1/1 | - | Mit nézett |
| `d12.ajanlas.nev` | - | 0/1/1 | - | Kereszthivatkozások |
| `d12.ajanlas.mit` | - | 0/1/1 | - | A Treasury of Scripture Knowledge és a Károli-fordítás kereszthivatkozásai, ame… |
| `d12.osszesen.nev` | - | 1/1/1 | ALLITAS_SZAM:3 | **Összesen, minden vers egyszer számolva** |
| `d12.osszesen.mit` | - | 1/1/1 | ALLITAS_SZAM:3 | Az összes keresés együtt, a motívum helyeivel; a több keresésben is szereplő ve… |
| `d12.forrassorok` | - | 1/1/1 | - | *A versszámok a motívum szavainak teljes bibliai kereséséből ([a mérés forrásso… |
| `d13.fejlec.lepes` | - | 1/1/1 | - | Lépés |
| `d13.fejlec.vers` | - | 1/1/1 | - | Vers |
| `d13.fejlec.miert` | - | 1/1/1 | - | Miért |
| `d13.osszes.nev` | - | 1/1/1 | - | **Megvizsgált versek összesen** |
| `d13.osszes.miert` | szakasz=1,alpont=tobb | 1/1/1 | - | 1.2. pont: valamennyi találat. |
| `d13.csoport.nev` | - | 1/1/1 | - | **Csoportosan kizárva** |
| `d13.csoport.miert` | okok=tobb | 1/1/1 | - | A keresés találatai, amelyek ugyanazon okból nem tartoznak ide (3 ok; lent rész… |
| `d13.egyen.nev` | - | 1/1/1 | - | **Egyenként elbírálva és elutasítva** |
| `d13.egyen.miert` | okok=tobb | 1/1/1 | - | Egyenként megvizsgált versek, külön-külön indokkal (2 ok; lent részletezve). |
| `d13.bent.nev` | - | 1/1/1 | - | **A motívumhoz tartozik** |
| `d13.bent.miert` | helyek=tobb | 1/1/1 | SZAMKEZDET:3 | 43 igehely; egyes hivatkozások több verset fognak át. |
| `d13.ok.blokk` | torzs=1 | 1/25/10 | - | <details><summary><strong>csak tematikus párhuzam, lexikai kapcsolat nélkül</st… |
| `d13.ok.blokk` | torzs=tobb | 3/4/6 | - | <details><summary><strong>a Károli mélység-szava más szót fordít</strong> — 94 … |
| `d13.ok.fej` | n=tobb,cs=1,e=tobb | 1/1/0 | - | 3 vers (ebből csoportosan 1, egyenként 2) |
| `d13.ok.fej` | n=tobb,cs=tobb,e=tobb | 0/0/2 | - | 36 vers (ebből csoportosan 14, egyenként 22) |
| `d13.ok.fej.csoport` | n=1 | 1/0/0 | SZAM_EGYEZTETES:1 | 1 vers, mind csoportosan |
| `d13.ok.fej.csoport` | n=tobb | 1/3/4 | - | 94 vers, mind csoportosan |
| `d13.ok.fej.egyen` | n=1 | 0/0/5 | SZAM_EGYEZTETES:5 | 1 vers, mind egyenként |
| `d13.ok.fej.egyen` | n=tobb | 1/25/5 | - | 2 vers, mind egyenként |
| `d13.peldak` | peldak=1 | 2/1/6 | - | <p>Így olvasható a Károli-fordításban:</p><ul><li>Ézs 44:27: <em>Ki ezt mondja … |
| `d13.peldak` | peldak=tobb | 1/3/0 | - | <p>Így olvasható a Károli-fordításban:</p><ul><li>1Móz 2:21: <em>Bocsáta tehát … |
| `d13.pelda` | - | 7/15/6 | - | <li>1Móz 2:21: <em>Bocsáta tehát az Úr Isten mély álmot az emberre, és ez elalu… |
| `d13.melleklet.mind` | n=tobb | 1/3/6 | NEVELO_SZAM:2 | <p>A csoport mind a 94 verse a <a href="TEREMT-001_KIZARASOK.md#a-károli-mélysé… |
| `d13.melleklet.egy` | - | 2/1/0 | ISMETLES:1 | <p>A csoport egyetlen verse a <a href="TEREMT-001_KIZARASOK.md#a-septuaginta-tö… |
| `d13.egyen.torzs` | versek=1 | 0/0/5 | - | <p>Versek: 2Kor 1:23.</p><p>A versek a <a href="ISTENTISZT-001_KIZARASOK.md#esk… |
| `d13.egyen.torzs` | versek=tobb | 2/26/7 | ISMETLES:3 | <p>Versek: Jób 36:16, Zsolt 71:21.</p><p>A versek a <a href="TEREMT-001_KIZARAS… |
| `d14.blokk` | n=1,helyek=1 | 0/6/0 | - | <details open><summary><strong>חַטָּאת (chattát) — bűn</strong> — 1 hely</summa… |
| `d14.blokk` | n=tobb,helyek=tobb | 2/9/2 | - | <details open><summary><strong>תְּהוֹם (tehóm) — mélység</strong> — 35 hely</su… |
| `d14.nev.szavak` | szavak=1 | 2/24/6 | ISMETLES:1 | תְּהוֹם (tehóm) |
| `d14.nev.szavak` | szavak=tobb | 0/1/6 | - | קוֹץ (kóc) + דַּרְדַּר (dardar) |
| `d14.nev.jelentessel` | - | 2/11/1 | - | תְּהוֹם (tehóm) — mélység |
| `d14.nev.szopar` | reszek=tobb | 0/2/0 | - | szópár: málé + chámász |
| `d14.nev.tematikus` | - | 0/1/0 | - | A motívum jellegzetes szavai nélkül: tematikus kapcsolat. |
| `d14.bontas` | n=tobb,reszek=tobb | 1/6/1 | - | 35 hely: 4 a Genezisben és 31 az Ószövetség többi könyvében |
| `d14.bontas.egy` | n=tobb | 1/3/1 | - | Mind a 8 hely az Újszövetségben |
| `d14.hely.gen` | - | 0/1/0 | - | a Genezisben |
| `d14.hely.osz` | - | 0/2/0 | - | az Ószövetség többi könyvében |
| `d14.hely.usz` | - | 1/0/1 | - | az Újszövetségben |
| `d14.resz.gen` | n=1 | 0/3/0 | - | 1 a Genezisben |
| `d14.resz.gen` | n=tobb | 1/3/1 | - | 4 a Genezisben |
| `d14.resz.osz` | n=1 | 0/4/0 | - | 1 az Ószövetség többi könyvében |
| `d14.resz.osz` | n=tobb | 1/2/1 | - | 31 az Ószövetség többi könyvében |
| `d14.resz.usz` | n=1 | 0/1/0 | - | 1 az Újszövetségben |
| `d14.egy.gen` | - | 0/1/0 | - | Egy hely, a Genezisben |
| `d14.egy.usz` | - | 0/5/0 | - | Egy hely, az Újszövetségben |
| `d14.hely` | - | 43/49/20 | - | <li><a href="#ige-1móz-1-2">1Móz 1:2</a>: kezdet.</li> |
| `d15.hataresetek` | helyek=tobb | 1/1/0 | - | **Határesetek** (a nem biztos azonosítású helyek): [Jób 41:32](#ige-jób-41-32) … |
| `d15.hatareset` | - | 5/7/0 | - | [Jób 41:32](#ige-jób-41-32) (kevésbé biztos) |
| `d15.kerdes` | - | 6/7/4 | - | - [**A tehóm és Tiámat.**](#10-értelmezés) |
| `d15.kifejtes` | e_szam=tobb,m_szam=tobb | 1/1/1 | - | A kérdéseket a 10. szakasz (Értelmezés) és a 11. szakasz (Módszertan és nyitott… |

### szakasz: fej (6 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `fej.hatar.cim` | - | 4/4/4 | - | Mi tartozik ide, és mi nem |
| `fej.cim` | - | 1/1/1 | - | 📖 Tehóm (תְּהוֹם) — Abüsszosz (ἄβυσσος): a mélység motívuma |
| `fej.motivum` | - | 1/1/1 | ALLITAS_SZAM:1 | **A motívum.** A héber Biblia tehóm szava a föld alatti és a tenger mélyén lévő… |
| `fej.hatar` | - | 1/1/1 | - | **Mi tartozik ide, és mi nem.** Az igehelynek a תְּהוֹם (tehóm) gyököt kell tar… |
| `fej.tagabb` | - | 1/1/1 | ALLITAS_SZAM:3 | **A tágabb kör** (ha egy hely csak ezen át tartozna ide, kimarad). Vízi/kozmiku… |
| `fej.kolofon` | - | 1/1/1 | - | *Az azonosító és a kiadási adatok a [Kolofonban](#kolofon) találhatók.* |

### szakasz: 4 (33 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s4.bevezeto` | darabok=tobb,listak=tobb,szakasz=tobb,pont=tobb,foszotarak=tobb | 1/1/1 | - | A motívumot 1 héber szó és 1 görög szó hordozza: héberül: תְּהוֹם (tehóm); görö… |
| `s4.bevezeto.darab.heber` | n=1 | 1/0/0 | - | 1 héber szó |
| `s4.bevezeto.darab.heber` | n=tobb | 0/1/1 | - | 10 héber szó |
| `s4.bevezeto.darab.gorog` | n=1 | 1/0/1 | - | 1 görög szó |
| `s4.bevezeto.darab.gorog` | n=tobb | 0/1/0 | - | 5 görög szó |
| `s4.bevezeto.lista.heber` | szavak=1 | 1/0/0 | - | héberül: תְּהוֹם (tehóm) |
| `s4.bevezeto.lista.heber` | szavak=tobb | 0/1/1 | - | héberül: אָבַל (ával), אֲדָמָה (adámá), אָלָה (álá), אָרַר (árar), חַטָּאת (cha… |
| `s4.bevezeto.lista.gorog` | szavak=1 | 1/0/1 | - | görögül: ἄβυσσος (abüsszosz) |
| `s4.bevezeto.lista.gorog` | szavak=tobb | 0/1/0 | - | görögül: διαφθείρω (diaftheiró), ἐπικατάρατος (epikataratosz), κατάρα (katara),… |
| `s4.bevezeto.fo.heber` | - | 1/1/1 | - | héberül a BDB |
| `s4.bevezeto.fo.gorog` | - | 1/1/1 | - | görögül a Thayer |
| `s4.hatokor` | n=tobb | 1/1/1 | - | *A szakasz a motívum 2 szavát tárgyalja, szavanként a szótári pontok rendjében … |
| `s4.szam` | n=1 | 0/7/0 | - | 1 |
| `s4.szam` | n=tobb | 2/8/3 | - | 35 |
| `cim.szocikkek.nyelv.gorog` | szavak=tobb | 0/1/0 | - | Görög szavak: διαφθείρω (diaftheiró), ἐπικατάρατος (epikataratosz), κατάρα (kat… |
| `cim.szocikkek.nyelv.gorog.egy` | - | 1/0/1 | - | Görög szó: ἄβυσσος (abüsszosz) |
| `cim.szocikkek.nyelv.heber` | szavak=tobb | 0/1/1 | - | Héber szavak: אָבַל (ával), אֲדָמָה (adámá), אָלָה (álá), אָרַר (árar), חַטָּאת… |
| `cim.szocikkek.nyelv.heber.egy` | - | 1/0/0 | - | Héber szó: תְּהוֹם (tehóm) |
| `s4.nyelv.gorog` | szavak=1,szakasz=tobb,elso=1,utolso=tobb | 1/0/1 | ISMETLES:1 | A motívumot hordozó görög szavak: ἄβυσσος (abüsszosz). Szavanként a szótári ada… |
| `s4.nyelv.gorog` | szavak=tobb,szakasz=tobb,elso=1,utolso=tobb | 0/1/0 | - | A motívumot hordozó görög szavak: διαφθείρω (diaftheiró), ἐπικατάρατος (epikata… |
| `s4.nyelv.heber` | szavak=1,szakasz=tobb,elso=1,utolso=tobb | 1/0/0 | - | A motívumot hordozó héber szavak: תְּהוֹם (tehóm). Szavanként a szótári adatok … |
| `s4.nyelv.heber` | szavak=tobb,szakasz=tobb,elso=1,utolso=tobb | 0/1/1 | - | A motívumot hordozó héber szavak: אָבַל (ával), אֲדָמָה (adámá), אָלָה (álá), א… |
| `cim.szocikkek.kozos` | - | 1/1/1 | - | A motívum egészére vonatkozó adatok |
| `s4.kozos.bevezeto` | - | 1/1/1 | - | A motívum egészéhez kapcsolódó témák, a Károli-fordítás magyar szavai, valamint… |
| `s4.szo.nevelovel` | - | 3/20/14 | - | a תְּהוֹם (tehóm) |
| `s4.szo.nevelovel.nagy` | - | 2/13/5 | ISMETLES:2 | Az ἄβυσσος (abüsszosz) |
| `s4.szo.jelentessel` | - | 0/3/2 | - | καταράομαι (kataraomai) ’megátkozni’ |
| `s4.hely` | - | 8/8/12 | - | 1Móz 1:2 |
| `s4.tovabbiak` | - | 1/1/1 | - | … |
| `s4.mondatok` | mondatok=tobb | 2/4/4 | - | Az Újszövetség görög szavai a görög Bibliában héber szavakat fordítanak. Ha a h… |
| `s4.idezett` | - | 0/7/16 | - | „föld” |
| `s4.idezett.nevelovel` | - | 0/2/5 | - | a „föld” |
| `s4.forrassor` | forrasok=tobb | 1/3/3 | - | *(forrás: Nave tárgymutatója (1897); a tematikus index döntései; a Nave-témák m… |

### szakasz: 4 Áttekintés (9 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `cim.szocikkek.attekintes` | - | 1/1/1 | - | Áttekintés: a motívum szavai |
| `s4.att.bevezeto` | n=tobb,szakasz=tobb,elso=1,utolso=tobb | 1/1/1 | - | A motívum 2 szavának kiejtését, alapjelentését és előfordulásainak számát a táb… |
| `s4.att.fejlec.szo` | - | 1/1/1 | - | Szó (kiejtés) |
| `s4.att.fejlec.jelentes` | - | 1/1/1 | - | Alapjelentés |
| `s4.att.fejlec.lxx` | - | 1/1/1 | - | Görög szó a Septuaginta megfelelő verseiben |
| `s4.att.fejlec.helyek` | - | 1/1/1 | - | Helyek a motívumban |
| `s4.att.tars` | n=tobb | 1/8/2 | - | ἄβυσσος (abüsszosz) · 30 vers |
| `s4.att.tars.heberul` | n=tobb | 1/3/1 | - | héber megfelelője: תְּהוֹם (tehóm) · 30 vers |
| `s4.att.labjegyzet` | szakasz=tobb,pont=tobb,hat=tobb | 1/1/1 | - | *A görög szó és a héber szó ugyanazon versekben való előfordulása nem jelenti f… |

### szakasz: 4.1 (3 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s4.p1.bevezeto.heber` | - | 1/1/1 | - | A héber szó rövid alapjelentése a STEPBible héber rövid szótára alapján; a szót… |
| `s4.p1.bevezeto.gorog` | - | 1/1/1 | ISMETLES:3 | A görög szó rövid alapjelentése a STEPBible görög rövid szótára alapján; a szót… |
| `s4.p1.sor` | - | 2/15/3 | - | **ἄβυσσος (abüsszosz)** — mélység · Strong-szótári szám: G0012 · [szó-lap](/szo… |

### szakasz: 4.3 (8 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s4.p3.bevezeto.heber` | - | 1/1/1 | ALLITAS_SZAM:3 | A héber szavakhoz kapcsolódó teológiai szócikkek magyar címei és a Theological … |
| `s4.p3.bevezeto.gorog` | - | 1/1/1 | - | A görög szavakhoz kapcsolódó teológiai szócikkek magyar címei következnek; a te… |
| `s4.p3.sor` | reszek=1 | 1/3/1 | - | **תְּהוֹם (tehóm)** — A szót a Theological Wordbook of the Old Testament tárgya… |
| `s4.p3.sor` | reszek=tobb | 1/12/2 | ISMETLES:2 | **ἄβυσσος (abüsszosz)** — *mélység, feneketlen mélység* · *verem, csapdagödör, … |
| `s4.p3.cim` | - | 2/37/12 | - | *mélység, feneketlen mélység* |
| `s4.p3.twot` | szamok=1 | 0/7/2 | - | A Theological Wordbook of the Old Testament szócikkszáma: 6. |
| `s4.p3.twot` | szamok=tobb | 0/2/0 | - | A Theological Wordbook of the Old Testament szócikkszáma: 638c, 638e. |
| `s4.p3.twot.csak` | szamok=1 | 1/1/0 | - | A szót a Theological Wordbook of the Old Testament tárgyalja, szócikkszáma: 249… |

### szakasz: 4.4 (3 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s4.p4.bevezeto` | - | 2/2/2 | ISMETLES:3 | A szó helye a jelentéstani mezők rendszerében: milyen rokon jelentésű szavakkal… |
| `s4.p4.sor` | domenek=1 | 1/3/0 | - | **ἄβυσσος (abüsszosz)** · **Jelentésköre:** A föld felszíne alatti régiók |
| `s4.p4.sor` | domenek=tobb | 1/12/3 | - | **תְּהוֹם (tehóm)** · **Jelentésköre:** Vizek; A föld alatti régiók |

### szakasz: 4.9 (14 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s4.p9.kov.szinte` | - | 1/1/2 | ALLITAS_SZAM:4, ISMETLES:1 | A szavak jelentése a motívum helyein szinte mindenütt egyértelmű. |
| `s4.p9.kov.tobbseg` | - | 1/0/0 | - | A szavak jelentése a motívum helyeinek többségén egyértelmű. |
| `s4.p9.mutato` | szam=tobb | 2/2/2 | - | A versenkénti jelentést a [2. Előfordulások](#2-előfordulások) táblázatának „UB… |
| `s4.p9.sor.heber` | n=1,reszek=1 | 0/2/0 | - | **חַטָּאת (chattát)** · H2403 · 1 ószövetségi hely: 1 helyen egy jelentés · [sz… |
| `s4.p9.sor.heber` | n=tobb,reszek=1 | 0/7/1 | - | **אָבַל (ával)** · H0056 · 2 ószövetségi hely: 2 helyen egy jelentés · [szó-lap… |
| `s4.p9.sor.heber` | n=tobb,reszek=tobb | 1/1/1 | - | **תְּהוֹם (tehóm)** · H8415 · 35 ószövetségi hely: 33 helyen egy jelentés, 2 he… |
| `s4.p9.sor.gorog` | n=1,reszek=1 | 0/5/0 | - | **διαφθείρω (diaftheiró)** · G1311 · 1 újszövetségi hely: 1 helyen több · [szó-… |
| `s4.p9.sor.gorog` | n=tobb,reszek=1 | 0/0/1 | - | **ἐπικαλέω (epikaleó)** · G1941 · 4 újszövetségi hely: 4 helyen egy jelentés · … |
| `s4.p9.sor.gorog` | n=tobb,reszek=tobb | 1/0/0 | - | **ἄβυσσος (abüsszosz)** · G0012 · 8 újszövetségi hely: 7 helyen egy jelentés, 1… |
| `s4.p9.egy` | n=1 | 0/3/0 | - | 1 helyen egy jelentés |
| `s4.p9.egy` | n=tobb | 2/8/3 | - | 7 helyen egy jelentés |
| `s4.p9.tobb` | n=1 | 1/5/0 | - | 1 helyen több |
| `s4.p9.tobb` | n=tobb | 0/0/1 | - | 2 helyen több |
| `s4.p9.nincs` | n=tobb | 1/0/0 | - | 2 helyhez a szótár nem rendel jelentést |

### szakasz: 4.7 (22 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s4.p7.bevezeto.heber` | - | 1/1/1 | - | A görög Biblia a héber szavakat görög szavakkal adja vissza. Ha ez a görög szó … |
| `s4.p7.bevezeto.gorog` | - | 1/1/1 | - | Az Újszövetség görög szavai a görög Bibliában héber szavakat fordítanak. Ha a h… |
| `s4.p7.csalad` | tagok=1,helyek=tobb | 0/0/1 | - | A שֵׁם (sém) a szótár szerint görögül καλέω (kaleó) ’hívni’; ennek szócsaládjáb… |
| `s4.p7.csalad` | tagok=tobb,helyek=tobb | 0/1/0 | - | Az אָרַר (árar) a szótár szerint görögül καταράομαι (kataraomai) ’megátkozni’; … |
| `s4.p7.pontos.heber` | szavak=1,megfelelok=tobb,helyek=tobb | 0/1/0 | - | A שָׁחַת (sáchat) ilyen: a kétnyelvű szótár szerint görögül διαφθείρω (diafthei… |
| `s4.p7.pontos.heber.egy` | szavak=1,megfelelok=1,helyek=tobb | 1/0/1 | - | A תְּהוֹם (tehóm) ilyen: a kétnyelvű szótár szerint görögül ἄβυσσος (abüsszosz)… |
| `s4.p7.pontos.gorog` | szavak=tobb,megfelelok=1,helyek=tobb | 0/1/0 | - | A διαφθείρω (diaftheiró) és a φθείρω (ftheiró) ilyen: a kétnyelvű szótár szerin… |
| `s4.p7.pontos.gorog.egy` | szavak=1,megfelelok=1,helyek=tobb | 1/0/1 | - | Az ἄβυσσος (abüsszosz) ilyen: a kétnyelvű szótár szerint héberül a תְּהוֹם (teh… |
| `s4.p7.zaro.tobbi` | - | 0/2/0 | ISMETLES:1 | A többi szónál a szótár nem ad ilyen kapcsolatot. |
| `s4.p7.tabla_cim.gorog` | n=tobb | 1/4/1 | - | **G0012 — ἄβυσσος (abüsszosz)** · A Strong-féle bővített szólista héber megfele… |
| `s4.p7.tabla_cim.heber` | n=1 | 1/1/0 | - | **H8415 — תְּהוֹם (tehóm)** · A Strong-féle bővített szólista görög megfelelői … |
| `s4.p7.tabla_cim.heber` | n=tobb | 0/7/2 | - | **H0056 — אָבַל (ával)** · A Strong-féle bővített szólista görög megfelelői (5): |
| `s4.p7.nincs_lista.gorog` | - | 0/1/0 | - | **G1944** · *a forrás nem tárgyalja* *(SECE: nincs héber megfelelő-lista)* |
| `s4.p7.nincs_lista.heber` | - | 0/2/0 | - | **H0423** · *a forrás nem tárgyalja* *(SECE: nincs görög megfelelő-lista)* |
| `s4.p7.fejlec.szo` | - | 2/12/3 | - | Szó |
| `s4.p7.fejlec.kiejtes` | - | 2/12/3 | - | Kiejtés |
| `s4.p7.fejlec.strong` | - | 2/12/3 | - | Strong-szám |
| `s4.p7.fejlec.jelentes` | - | 2/12/3 | - | Rövid jelentés |
| `s4.p7.szo.motivum` | - | 2/4/2 | - | **תְּהוֹם** *(a motívum szava)* |
| `s4.p7.strongok` | strongok=tobb | 0/2/2 | - | H5496 vagy H5497 *(a szólista csak a szóalakot közli)* |
| `s4.p7.jelentesek` | elemek=tobb | 0/2/2 | - | H5496: felbújtani / H5497: ruha |
| `s4.p7.labjegyzet` | - | 1/1/1 | ALLITAS_SZAM:3 | *A szavak és sorrendjük a Strong-féle bővített szólistát követik; a lista nem k… |

### szakasz: 4.13 (12 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s4.p13.lelet` | n=tobb,m=tobb,minimum=tobb,reszek=tobb | 0/1/1 | - | A motívum 49 igehelyén a Károli 25 különböző magyar szót használ (szócsaládonké… |
| `s4.p13.resz` | db=tobb,k=tobb | 0/4/2 | - | a חָמָס (chámász) 12 helyéből 9 helyen „erőszak” |
| `s4.p13.tobbi` | k=tobb,minimum=tobb | 0/1/0 | - | A többi 11 szó 3 helynél kevesebben áll, így ezek magyar megfelelőiről nem rajz… |
| `s4.p13.kov.allando.tobb` | szavak=tobb | 0/1/1 | - | a חָמָס (chámász), az אֲדָמָה (adámá) és az אָרַר (árar) helyein a Károli többn… |
| `s4.p13.kov.valtozo.egy` | szavak=1 | 0/1/0 | - | a שָׁחַת (sáchat) helyein a Károli különböző magyar szavakkal fordít, ezért az … |
| `s4.p13.kovetkeztetes` | reszek=1 | 0/0/1 | - | **Következtetés:** a קָרָא (kárá) + שֵׁם (sém) és az ἐπικαλέω (epikaleó) helyei… |
| `s4.p13.kovetkeztetes` | reszek=tobb | 0/1/0 | - | **Következtetés:** a חָמָס (chámász), az אֲדָמָה (adámá) és az אָרַר (árar) hel… |
| `s4.p13.zaro` | - | 0/1/1 | - | A következő felsorolás a ragozott alakokat és az igehelyeket mutatja. |
| `s4.p13.hatokor` | - | 0/1/1 | - | *A motívum igehelyein előforduló Károli-szavak: a motívum előfordulás-táblája. … |
| `s4.p13.sor` | n=1,szoalakok=1,helyek=1 | 0/16/6 | - | - **búsul** (1) — búsul: Hós 4:1-3 |
| `s4.p13.sor` | n=tobb,szoalakok=1,helyek=tobb | 0/3/1 | - | - **elvesztés** (2) — elvesztésére: 1Móz 9:11, 1Móz 9:15 |
| `s4.p13.sor` | n=tobb,szoalakok=tobb,helyek=tobb | 0/6/6 | ISMETLES:1 | - **föld** (10) — föld, földbe, földet, földnek: 1Móz 3:17, 1Móz 3:19, 1Móz 3:2… |

### szakasz: 4.14 (18 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s4.p14.modszer` | minimum=tobb,osszes=tobb,n=tobb,nevek=tobb,szakasz=tobb,pont=tobb | 0/1/1 | - | A rejtett és a hamis párhuzam a Károli állandó magyar kulcsszavával mérhető: az… |
| `s4.p14.kulcs` | kulcsszavak=1 | 0/2/0 | - | az אֲדָמָה (adámá): „föld” |
| `s4.p14.kulcs` | kulcsszavak=tobb | 0/0/2 | - | az ἐπικαλέω (epikaleó): „hív”, „segítségül” |
| `s4.p14.hamis.lelet` | mogott=tobb | 0/1/1 | - | **Hamis párhuzam** (a magyar kulcsszó áll, de az eredetiben nem a motívum szava… |
| `s4.p14.mogott` | db=1 | 0/0/2 | - | a „hív” mögött leggyakrabban a שָׁוַע (sáva) (1 versben) |
| `s4.p14.mogott` | db=tobb | 0/2/0 | - | a „föld” mögött leggyakrabban az אֶ֫רֶץ (erec) (1951 versben) |
| `s4.p14.kov.rejtettel` | kulcsszavak=tobb,talalat=tobb,szazalek=tobb,rejtett=1 | 0/1/0 | - | Aki a Károliban a „föld” vagy az „átkoz” szóra keres, a 2323 találat 99%-a nem … |
| `s4.p14.kov.rejtettel` | kulcsszavak=tobb,talalat=tobb,szazalek=tobb,rejtett=tobb | 0/0/1 | - | Aki a Károliban a „hív” vagy a „segítségül” vagy a „név” vagy a „hív” vagy a „s… |
| `s4.p14.rejtett.cim` | n=1 | 0/1/0 | - | **Rejtett párhuzam** (a motívum szava áll, de a Károli nem a kulcsszóval fordít… |
| `s4.p14.rejtett.cim` | n=tobb | 0/0/1 | - | **Rejtett párhuzam** (a motívum szava áll, de a Károli nem a kulcsszóval fordít… |
| `s4.p14.rejtett.sor` | kulcsszavak=1 | 0/1/0 | - | - 1Móz 12:3 — „megátkozom” (az eredeti szó: אָרַר (árar); a jellemző magyar meg… |
| `s4.p14.rejtett.sor` | kulcsszavak=tobb | 0/0/2 | - | - 2Móz 33:19 — „kiáltom előtted az Úr nevét” (az eredeti szó: קָרָא (kárá) + שׁ… |
| `s4.p14.hamis.cim` | n=tobb | 0/1/1 | - | **Hamis párhuzam:** 2310 olyan Károli-vers következik könyvenként, amelyben sze… |
| `s4.p14.lista_cim` | n=tobb | 0/1/1 | - | A 2310 vers |
| `s4.p14.konyv_sor` | versek=1,db=1 | 0/6/3 | - | - Én 2:12 — 1 vers |
| `s4.p14.konyv_sor` | versek=tobb,db=tobb | 0/50/4 | - | - 1Móz 1:1, 1:2, 1:10, 1:11, 1:12, 1:15, 1:17, 1:20, 1:22, 1:24, 1:26, 1:28, 1:… |
| `s4.p14.vers` | - | 0/2310/1 | - | 1:1 |
| `s4.p14.vers.szoval` | szavak=1 | 0/0/16 | - | 8:52 (a versben: קָרָא (kárá)) |

### szakasz: 4.12 (7 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s4.p12.bevezeto` | n=tobb | 1/0/0 | - | Egy régi, klasszikus bibliai tárgymutató (Nave, 1897) témái közül azok, amelyek… |
| `s4.p12.bevezeto.tagabb` | n=tobb | 0/1/1 | - | Egy régi, klasszikus bibliai tárgymutató (Nave, 1897) témái közül azok, amelyek… |
| `s4.p12.hatokor` | minimum=tobb,szazalek=1,jelolt=tobb,n=tobb | 1/1/1 | - | *Nave bibliai tárgymutatójából (1897) 4 téma szerepel itt a 14 vizsgált téma kö… |
| `s4.p12.tema` | mv=tobb,tv=tobb,szazalek=tobb,versek=tobb | 4/7/5 | - | - **<span title="angol eredeti: PIT">verem</span>** — a motívum 5 verse a téma … |
| `s4.p12.altetel` | versek=1 | 4/6/1 | - | - <span title="angol eredeti: A merciful providence">az irgalmas gondviselés</s… |
| `s4.p12.altetel` | versek=tobb | 2/9/5 | - | - <span title="angol eredeti: The bottomless pit">a feneketlen mélység</span>: … |
| `s4.p12.nev` | - | 10/22/11 | - | <span title="angol eredeti: PIT">verem</span> |

### szakasz: 4.8 (46 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s4.p8.gorog.bevezeto` | - | 1/1/1 | - | A szó tágabb nyelvi háttere a klasszikus görög nagyszótárban (LSJ). |
| `s4.p8.gorog.nincs` | - | 1/1/0 | ALLITAS_SZAM:2 | *Az LSJ-szótárból itt csak a szó eredete szerepel.* |
| `s4.p8.gorog.rokon` | rokon=1 | 0/0/1 | SZAM_EGYEZTETES:1 | *Ez a szócikk az LSJ-szótár anyagát nem dolgozza fel; a rokon szavak közül ezek… |
| `s4.p8.heber.bevezeto` | - | 0/1/1 | - | A szó eredete és nyelvi háttere. |
| `s4.p8.heber.sor` | reszek=1 | 0/9/1 | ISMETLES:1 | **אָבַל (ával)** · alapjelentés: gyászolni · forrás: a STEPBible rövid szótára |
| `s4.p8.heber.sor` | reszek=tobb | 0/1/1 | - | **אֲדָמָה (adámá)** · alapjelentés: föld, termőföld · gyök (√): דם vö. arab […]… |
| `s4.p8.heber.alap` | - | 0/7/2 | - | alapjelentés: föld, termőföld |
| `s4.p8.heber.alap.rovid` | - | 0/3/0 | - | alapjelentés: gyászolni · forrás: a STEPBible rövid szótára |
| `s4.p8.heber.gyok` | - | 0/1/1 | - | gyök (√): דם vö. arab […] bekenni |
| `s4.p8.heber.teljes_fej` | szakasz=tobb,pont=tobb | 0/1/1 | - | A szavak teljes BDB-szócikkének nyelvi bevezetője, a nyelvtani alakokkal együtt… |
| `cim.s4.p8.rokon` | - | 0/1/1 | - | Háttér: rokon nyelvek a BDB-szótárban |
| `s4.p8.rokon.bevezeto` | - | 0/1/1 | - | A héber szavak rokon nyelvi alakjai a BDB-szótár szerint, kiejtéssel és magyar … |
| `s4.p8.rokon.fejlec.szo` | - | 0/1/1 | - | Szó |
| `s4.p8.rokon.fejlec.nyelv` | - | 0/1/1 | - | Rokon nyelv · szó (kiejtés) |
| `s4.p8.rokon.fejlec.jelentes` | - | 0/1/1 | - | Jelentés |
| `s4.p8.rokon.fejlec.megj` | - | 0/1/1 | - | Megjegyzés |
| `s4.p8.rokon.cim` | - | 1/17/4 | - | תְּהוֹם (tehóm) — mélység |
| `s4.p8.rokon.to.cim` | - | 0/4/0 | - | ↳ szótő: עָצַב (ácav) |
| `s4.p8.rokon.nyelv` | alakok=1 | 0/8/1 | - | asszír arâru (aráru) |
| `s4.p8.rokon.nyelv` | alakok=tobb | 0/1/0 | - | arab أَدَمَة (adama) · دَمَّ (damma) |
| `s4.p8.rokon.alak` | - | 0/9/0 | - | arâru (aráru) |
| `s4.p8.rokon.jelentesek` | jelentesek=1 | 0/11/3 | - | átkozni |
| `s4.p8.rokon.jelentesek` | jelentesek=tobb | 0/1/0 | - | bőr (simán befedő, szorosan simuló); kenni, bekenni (felületen szétteríteni) |
| `s4.p8.rokon.megj.iras` | - | 0/2/1 | - | A BDB az alakot írás nélkül adja |
| `s4.p8.rokon.megj.romlott` | - | 0/0/1 | - | A BDB szövegében az alak romlottan áll |
| `s4.p8.rokon.megj.biz` | - | 0/2/0 | - | BDB szerint bizonytalan vagy ritka |
| `s4.p8.rokon.megj.iras_biz` | - | 0/1/0 | - | A BDB az alakot írás nélkül adja; a BDB szerint bizonytalan vagy ritka |
| `s4.p8.rokon.nincs_sor.to` | - | 0/1/0 | - | A BDB idézett szócikkében nem szerepel rokon nyelvi alak; a חָטָא (chátá) ige s… |
| `s4.p8.rokon.nem_azonositott` | - | 0/1/0 | - | Ez a szócikk nem közöl azonosítható BDB-adatot a szó rokon nyelvi alakjairól. |
| `s4.p8.rokon.fonev_nincs` | - | 0/1/0 | - | A főnév itt idézett szócikkében nem szerepel rokon nyelvi adat. |
| `s4.p8.rokon.to_szerint` | - | 0/2/0 | - | Ez a szócikk nem közöl azonosítható BDB-adatot a szó rokon nyelvi alakjairól.; … |
| `s4.p8.eredet.bevezeto` | - | 1/2/2 | ISMETLES:2 | Honnan ered a szó? Az alábbi szótárak szerint. Ha egy szótár nem szól az eredet… |
| `s4.p8.eredet.sor` | reszek=tobb | 1/15/3 | ISMETLES:5 | **ἄβυσσος (abüsszosz)** · eredete: Strong szerint: α, βυθος · Thayer megjegyzés… |
| `s4.p8.eredet.strong` | - | 1/12/2 | - | Strong szerint: α, βυθος |
| `s4.p8.eredet.strong.nincs` | - | 0/3/0 | - | Strong nem vezeti vissza más szóra. |
| `s4.p8.eredet.bdb_gyok` | - | 0/10/1 | - | A BDB szerint a gyöke: אבל |
| `s4.p8.eredet.bdb_gyok.nincs` | - | 0/0/1 | - | A BDB-ben nincs adat a gyökéről. |
| `s4.p8.eredet.thayer` | - | 0/1/0 | - | Thayer szerint: φθείρω |
| `s4.p8.eredet.thayer.nincs` | - | 0/2/1 | - | Thayer nem ír az eredetéről. |
| `s4.p8.eredet.thayer.szurt` | - | 1/2/0 | - | Thayer megjegyzést fűz hozzá, de abból az eredet nem olvasható ki biztosan. |
| `s4.p8.eredet.lsj` | - | 0/1/0 | - | Az LSJ szerint: φθείρω |
| `s4.p8.eredet.lsj.nincs` | - | 1/3/1 | - | Az LSJ nem ír az eredetéről. |
| `s4.p8.eredet.lsj.szurt` | - | 0/1/0 | - | Az LSJ megjegyzést fűz hozzá, de abból az eredet nem olvasható ki biztosan. |
| `s4.p8.eredet.egyezik` | - | 0/7/0 | - | a szótárak ugyanazt a szót adják meg |
| `s4.p8.eredet.elter` | - | 0/1/0 | - | a szótárak más-más szót adnak meg |
| `s4.p8.eredet.strong.szurt` | - | 0/0/1 | - | Strong megjegyzést fűz hozzá, de abból az eredet nem olvasható ki biztosan. |

### szakasz: 4.2 (78 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s4.p2.bevezeto.heber` | - | 1/1/1 | - | A szó jelentéseinek teljes rendje a fő szótárban (BDB). Kibontva azok a jelenté… |
| `s4.p2.bevezeto.dolt.heber` | - | 1/1/1 | - | *A BDB szerint előbb a jelentések rövid magyar meghatározásai következnek; a mo… |
| `s4.p2.cim.heber` | - | 1/10/2 | - | H8415 — תְּהוֹם (tehóm) · BDB-szótár |
| `s4.p2.rend.heber` | - | 1/10/2 | - | **A jelentések rendje a BDB szerint** |
| `s4.p2.olv.szocikk` | - | 0/5/2 | - | - *első szócikk* |
| `s4.p2.szocikk.arami` | - | 0/1/1 | - | második szócikk (arámi) |
| `s4.p2.olv.tagolatlan.felkover` | - | 1/5/0 | - | - **A szócikk egésze** (nincs számozott jelentése) — mélység: a tenger mélye és… |
| `s4.p2.olv.tagolatlan.sima` | - | 0/1/1 | ISMETLES:1 | - A szócikk egésze (nincs számozott jelentése) — bűnért való áldozat |
| `s4.p2.olv.jel.felkover` | - | 1/16/6 | - | **1.** |
| `s4.p2.olv.jel.szam` | - | 4/29/6 | - | 2\. |
| `s4.p2.olv.sor.gondolatjel` | - | 0/13/32 | - | - **Qal** — gyászol, búsul |
| `s4.p2.olv.sor.szokoz` | - | 5/52/10 | ISMETLES:2 | - **1.** mélység, a föld alatti vizeké |
| `s4.p2.olv.sor.csak_alak` | n=1 | 0/0/1 | - | - Niph'al 1 — a szótár csak alakot közöl (1 hely) |
| `s4.p2.olv.sor.csak_alak` | n=tobb | 0/2/3 | - | - Pi'el — a szótár csak alakot közöl (5 hely) |
| `s4.p2.olv.sor.csak_alak.ures` | - | 0/0/1 | ALLITAS_SZAM:1 | - 2\. — a szótár csak alakot közöl |
| `s4.p2.olv.sor.kulon` | - | 0/0/4 | - | - Qal 3.c *(külön meghatározás nélkül)* |
| `s4.p2.helyein` | csoportok=1 | 1/13/1 | - | **A motívum helyein:** Luk 8:31, Róm 10:7, Jel 9:1, 9:11, 11:7, 17:8, 20:1, 20:… |
| `s4.p2.helyein` | csoportok=tobb | 1/2/2 | - | **A motívum helyein:** 1Móz 1:2, Zsolt 104:6, Péld 8:27 → 3. az ősóceán, mélysé… |
| `s4.p2.helyein.csoport` | nevek=1 | 6/18/5 | - | Luk 8:31, Róm 10:7, Jel 9:1, 9:11, 11:7, 17:8, 20:1, 20:3 → a szócikk egésze — … |
| `s4.p2.helyein.csoport` | nevek=tobb | 1/3/0 | - | Zsolt 135:6 → 1. mélység, a föld alatti vizeké; 2. (mély) tenger, amely elborít… |
| `s4.p2.helyein.nem_idezi` | - | 1/5/2 | - | A szótár ezt a helyet nem idézi: Jel 9:2. |
| `s4.p2.helyein.tartomany` | - | 0/1/2 | ALLITAS_SZAM:3, ISMETLES:1 | Csak egy verstartomány részeként idézi, jelentésponthoz nem köthető: Sof 1:3. |
| `s4.p2.vers` | - | 26/39/20 | - | Luk 8:31 |
| `s4.p2.vers.resz` | - | 18/16/16 | - | 9:11 |
| `s4.p2.pont.gondolatjel` | - | 0/7/2 | - | Qal — gyászol, búsul |
| `s4.p2.pont.szokoz` | - | 7/12/3 | - | 3. az ősóceán, mélység a héber kozmogóniában |
| `s4.p2.pont.szocikkel` | - | 0/2/2 | - | első szócikk, 1.b Isten ellen |
| `s4.p2.pont.tagolatlan` | - | 1/5/0 | - | a szócikk egésze — mélység: a tenger mélye és az alvilág, a halottak és a démon… |
| `s4.p2.pont.bizonytalan` | okok=1 | 5/0/0 | - | 3. az ősóceán, mélység a héber kozmogóniában *(lehetséges jelentés; a hivatkozá… |
| `s4.p2.app.cim` | - | 2/15/3 | - | A teljes szótári szócikk |
| `s4.p2.app.fejcim.eleje` | szam=tobb | 0/2/1 | - | **A BDB-szótár 8033. szócikke · |
| `s4.p2.app.fejcim.vege` | i=1,n=tobb | 0/0/1 | - | ** *(H8034: 1. szócikk a 2 közül)* |
| `s4.p2.app.fejcim.vege` | i=tobb,n=tobb | 0/2/0 | - | ** *(H7451: 2. szócikk a 3 közül)* |
| `s4.p2.app.fejcim.arami.eleje` | szam=tobb | 0/1/1 | - | **A BDB-szótár 9520. szócikke · |
| `s4.p2.app.fejcim.arami.vege` | i=tobb,n=tobb | 0/1/1 | - | · arámi** *(H2403: 2. szócikk a 2 közül)* |
| `s4.p2.app.fejcim.ures` | szam=tobb,i=1,n=tobb | 0/2/0 | - | **A BDB-szótár 2699. szócikke** *(H2403: 1. szócikk a 2 közül)* |
| `s4.p2.app.fej.eleje` | - | 2/18/4 | - | **A szócikk nyelvi bevezetője.** |
| `s4.p2.app.szakasz.cimke` | - | 0/15/6 | - | - **1 — megront, rosszabbá tesz** |
| `s4.p2.app.szakasz` | - | 5/2/0 | - | - **1** |
| `s4.p2.app.idezet.eleje` | - | 5/17/6 | ISMETLES:1 | > |
| `s4.p2.app.hiv` | n=tobb | 0/9/3 | - | 6 hivatkozás |
| `s4.p2.app.summary.egy` | - | 0/8/3 | - | 2. — földdarab, földbirtok (6 hivatkozás) |
| `s4.p2.app.summary.egy.ures` | - | 0/1/0 | - | Pi'el (5 hivatkozás) |
| `s4.p2.app.summary.tobb` | n=tobb,glosszak=tobb | 0/7/3 | - | 2. – 2.a (2 szakasz): elpusztítani, tönkretenni · felemészteni, a testi erőről … |
| `s4.p2.app.summary.tobb.tovabb` | n=tobb,glosszak=tobb | 0/2/1 | - | 1.c – 5. (11 szakasz): az embereknek meg kell térniük a bűnből · Isten bánása a… |
| `s4.p2.app.vazlat.eleje` | - | 0/50/46 | - | - 2 — |
| `s4.p2.app.megjegyzes` | reszek=1 | 0/1/2 | ISMETLES:1 | *ⓘ Megjegyzés: Sof 1:3: a BDB a helyet nem önállóan idézi, hanem a 4. szakaszba… |
| `s4.p2.app.tartomany` | veg=tobb | 0/1/2 | - | Sof 1:3: a BDB a helyet nem önállóan idézi, hanem a 4. szakaszban a Sof 1:2–3 v… |
| `s4.p2.app.teljes.heber` | - | 1/10/2 | ISMETLES:2 | *A teljes szócikk és a szó további előfordulásai: [szó-lap](/szo/H8415) · forrá… |
| `s4.p2.jel.mark` | - | 55/75/24 | - | <mark class="motivumhely" title="a motívum helye: 1Móz 1:2"> |
| `s4.p2.jel.mark.zar` | - | 55/75/24 | - | </mark> |
| `s4.p2.jel.abbr.cimszo` | - | 5/26/15 | - | <abbr class="rovidites" title="a címszó: תְּהוֹם (tehóm)"> |
| `s4.p2.jel.abbr.jahve` | - | 0/1/21 | - | <abbr class="rovidites" title="יְהוָה (Jahve), az Úr"> |
| `s4.p2.jel.abbr.altalanos` | - | 0/4/4 | - | <abbr class="rovidites" title="a BDB rövidítése; a feloldás a szócikk szövegébő… |
| `s4.p2.jel.abbr.zar` | - | 27/79/52 | - | </abbr> |
| `s4.p2.jel.karoli.konyv` | fej=tobb,vers=tobb,efej=tobb,evers=tobb | 1/17/4 | - | Jób 41:32 (héber számozás: 41:24) |
| `s4.p2.jel.karoli.fejezet` | fej=tobb,vers=tobb,efej=tobb,evers=tobb | 0/4/0 | - | 10:37 (héber számozás: 10:38) |
| `s4.p2.jel.nincs_karoli` | - | 0/8/0 | - | *(a Károli-fordításban nincs ilyen vers; a hivatkozás a szótárból származik)* |
| `s4.p2.jel.kiejtes` | - | 0/18/21 | - | (hiteabbél) |
| `s4.p2.jel.csonk` | - | 0/37/30 | - | … |
| `s4.p2.jel.csonk.tapadt` | - | 0/6/9 | - | … |
| `s4.p2.glossza.kihagyas` | - | 0/1/0 | - | gonosz tervet kigondolni |
| `s4.p2.glossza.csonk` | - | 0/0/2 | - | különösen mint ami az embernek egyfajta halál utáni életet ad, főként… |
| `s4.p2.szocikk.1` | - | 0/4/3 | - | első szócikk |
| `s4.p2.szocikk.2` | - | 0/2/1 | - | második szócikk |
| `s4.p2.szocikk.3` | - | 0/1/0 | - | harmadik szócikk |
| `s4.p2.bizonytalan.ketes_pont` | - | 5/0/0 | - | a vershez tartozó szótári jelentés bizonytalan |
| `s4.p2.bevezeto.gorog` | - | 1/1/1 | ISMETLES:3 | A szó jelentéseinek teljes rendje a fő szótárban (Thayer). Kibontva azok a jele… |
| `s4.p2.bevezeto.dolt.gorog` | - | 1/1/1 | ISMETLES:6 | *A Thayer-szótár szerint előbb a jelentések rövid magyar meghatározásai követke… |
| `s4.p2.cim.gorog` | - | 1/5/1 | - | G0012 — ἄβυσσος (abüsszosz) · Thayer-szótár |
| `s4.p2.rend.gorog` | - | 1/5/1 | - | **A jelentések rendje a Thayer szerint** |
| `s4.p2.olv.sor.csak_parhuzam` | - | 0/0/1 | ALLITAS_SZAM:1 | - 3\. — a szótár csak párhuzamot közöl |
| `s4.p2.app.thayer_forras` | - | 1/5/1 | ISMETLES:1 | *A magyar szöveg a Thayer-szótár szakaszonkénti fordításából (a lexikon fordítá… |
| `s4.p2.app.teljes.gorog` | - | 1/5/1 | ISMETLES:1 | *A teljes szócikk és a szó további előfordulásai: [szó-lap](/szo/G0012) · forrá… |
| `s4.p2.ubs` | elemek=1 | 1/0/0 | - | **Jelentéskörök az UBS görög szótára szerint (Louw–Nida):** 1.20 mélység; a gon… |
| `s4.p2.ubs` | elemek=tobb | 0/5/1 | ISMETLES:1 | **Jelentéskörök az UBS görög szótára szerint (Louw–Nida):** 20.40 teljesen elpu… |
| `s4.p2.ubs.elem` | - | 1/14/4 | - | 1.20 mélység; a gonosz lelkek lakóhelye; igen mély hely |
| `s4.p2.jel.abbr.szakszo` | - | 22/48/12 | - | <abbr class="rovidites" title="Zeitschrift für die alttestamentliche Wissenscha… |

### szakasz: 5 (53 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s5.hid` | mondatok=tobb | 1/1/1 | - | A motívum ószövetségi helyei 35 versre terjednek. A görög Ószövetség és az Újsz… |
| `s5.hid.n` | n=tobb | 1/1/1 | - | A motívum ószövetségi helyei 35 versre terjednek. |
| `s5.hid.par` | nevek=1,n=tobb,reszek=tobb | 1/0/0 | - | A görög Ószövetség és az Újszövetség szavai egy szón keresztül kapcsolódnak öss… |
| `s5.hid.par` | nevek=tobb,n=tobb,reszek=tobb | 0/1/1 | - | A görög Ószövetség és az Újszövetség szavai két szón keresztül kapcsolódnak öss… |
| `s5.hid.egyezo` | n=tobb | 1/1/1 | - | 30 versben ugyanazt a szót használja, mint az Újszövetség |
| `s5.hid.szocsalad` | n=tobb | 0/1/1 | - | 6 versben ugyanannak a szócsaládnak egy másik tagját |
| `s5.hid.eltero` | n=1 | 0/1/0 | - | 1 versben mást |
| `s5.hid.eltero` | n=tobb | 1/0/0 | - | 5 versben mást |
| `s5.hid.nincs_par.tobbi` | n=tobb | 0/1/0 | - | A többi szóhoz a motívum újszövetségi helyein nem társul azonos szó (20 vers). |
| `s5.hid.fuggoben` | n=tobb | 0/1/0 | - | Ez a szócikk 13 vers görög megfelelőjét nem állapítja meg. |
| `s5.hid.szamozas` | n=1 | 0/1/0 | - | A versszámozás eltérése miatt 1 verset ez a szócikk nem párosít. |
| `s5.hid.minusz` | n=1 | 0/0/1 | - | A szónak 1 versben nincs görög megfelelője. |
| `s5.hid.kov` | - | 1/1/1 | - | Ez a kapcsolat erős. |
| `s5.jelzo.eros` | - | 2/2/2 | - | erős |
| `s5.bevezeto` | - | 1/1/1 | - | *A motívum ószövetségi helyei mellett versenként a görög fordításuk, a Septuagi… |
| `s5.fejlec.vers` | - | 1/1/1 | - | Igehely (Károli) |
| `s5.fejlec.lxx` | - | 1/1/1 | - | Septuaginta-igehely |
| `s5.fejlec.heber` | - | 1/1/1 | - | Héber kulcsszó |
| `s5.fejlec.gorog` | - | 1/1/1 | - | Görög megfelelő |
| `s5.fejlec.itelet` | - | 1/1/1 | - | Egyezés |
| `s5.lxx` | fej=1,vers=tobb | 1/4/0 | - | 1Móz 1:2 |
| `s5.lxx` | fej=tobb,vers=1 | 0/1/0 | - | Hós 4:1 |
| `s5.lxx` | fej=tobb,vers=tobb | 23/39/12 | - | 1Móz 7:11 |
| `s5.lxx.elter` | fej=tobb,vers=1 | 0/1/0 | - | Zsolt 13:1 |
| `s5.lxx.elter` | fej=tobb,vers=tobb | 11/2/4 | - | Jób 41:24 |
| `s5.strong` | - | 38/67/30 | - | [abüsszosz](/szo/G0012)<sup class="strong" title="G0012 · mélység">G0012</sup> |
| `s5.strong.glossza_nelkul` | - | 5/23/5 | - | [nefosz](/szo/G3509)<sup class="strong" title="G3509">G3509</sup> |
| `s5.gorog.szoveg` | - | 15/0/5 | - | ἀβύσσου, szótári alakja ἄβυσσος ([abüsszosz](/szo/G0012)<sup class="strong" tit… |
| `s5.gorog.szoveg.potlas` | - | 7/4/8 | - | ἀβύσσου (abüsszú), szótári alakja ἄβυσσος ([abüsszosz](/szo/G0012)<sup class="s… |
| `s5.gorog.dontes` | - | 4/22/2 | - | γῆ ([gé](/szo/G1093)<sup class="strong" title="G1093 · föld: bolygó">G1093</sup… |
| `s5.gorog.tarsitas` | - | 1/5/0 | - | κῦμα (küma) *(a versben szereplő görög szó)* |
| `s5.gorog.minusz` | - | 0/0/1 | - | nincs megfelelő szó a görög fordításban |
| `s5.itelet.egyezo` | - | 30/7/13 | - | egyező |
| `s5.itelet.szocsalad` | - | 0/6/2 | - | ugyanaz a szócsalád |
| `s5.itelet.eltero` | - | 5/1/0 | - | eltérő |
| `s5.itelet.nincs_par` | - | 0/20/0 | - | nincs újszövetségi pár |
| `s5.itelet.minusz` | - | 0/0/1 | - | nincs megfelelő szó a görög fordításban |
| `s5.itelet.fuggoben` | - | 0/13/0 | - | A megfelelő nincs megállapítva. |
| `s5.itelet.szamozas` | - | 0/1/0 | - | A versszámozás eltérése miatt nincs párosítva. |
| `s5.magyarazat` | szakasz=tobb | 1/1/1 | - | *A görög szavak a Septuaginta szövegéből származnak. Ha nem a motívum görög sza… |
| `s5.osszesites` | mondatok=1 | 1/0/1 | - | *Összesen: 30 egyező és 5 eltérő eset.* |
| `s5.osszesites` | mondatok=tobb | 0/1/0 | - | *Összesen: 7 egyező, 6 azonos szócsaládba tartozó és 1 eltérő eset, továbbá 20 … |
| `s5.vers` | - | 35/48/16 | - | 1Móz 1:2 |
| `s5.gorog.szoveg.azonos` | - | 8/3/0 | - | ἄβυσσος ([abüsszosz](/szo/G0012)<sup class="strong" title="G0012 · mélység">G00… |
| `s5.osszesites.esetek` | elemek=tobb | 1/0/1 | - | Összesen: 30 egyező és 5 eltérő eset. |
| `s5.osszesites.eset.egyezo` | n=tobb | 1/1/1 | - | 30 egyező |
| `s5.osszesites.eset.szocsalad` | n=tobb | 0/1/1 | - | 6 azonos szócsaládba tartozó |
| `s5.osszesites.eset.eltero` | n=1 | 0/1/0 | SZAM_EGYEZTETES:1 | 1 eltérő |
| `s5.osszesites.eset.eltero` | n=tobb | 1/0/0 | - | 5 eltérő |
| `s5.osszesites.eset.nincs_par` | n=tobb | 0/1/0 | - | 20 eset, ahol a görög szó a motívum újszövetségi helyein nem fordul elő |
| `s5.osszesites.eset.minusz` | n=1 | 0/0/1 | SZAM_EGYEZTETES:1 | 1 görög megfelelő nélküli |
| `s5.osszesites.esetek.tovabba` | elemek=tobb | 0/1/0 | - | Összesen: 7 egyező, 6 azonos szócsaládba tartozó és 1 eltérő eset, továbbá 20 e… |
| `s5.osszesites.fuggoben_szamozas` | f=tobb,s=1 | 0/1/0 | - | A megfelelő 13 esetben nincs megállapítva, 1 esetben pedig a versszámozás eltér… |

### szakasz: 4.6 (20 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s4.p6.rovid` | nevek=1 | 1/0/0 | - | A Septuaginta és az Újszövetség szóhasználatának kapcsolata egy szónál (a תְּהו… |
| `s4.p6.rovid` | nevek=tobb | 0/1/1 | - | A Septuaginta és az Újszövetség szóhasználatának kapcsolata két szónál (az אָרַ… |
| `s4.p6.szo.nincs_par` | n=1,reszek=1 | 0/3/0 | ISMETLES:1 | A חַטָּאת (chattát) a motívum 1 ószövetségi versében áll; a szónak a motívumban… |
| `s4.p6.szo.nincs_par` | n=tobb,reszek=1 | 0/2/0 | - | Az אָבַל (ával) a motívum 4 ószövetségi versében áll; a szónak a motívumban nin… |
| `s4.p6.szo.nincs_par` | n=tobb,reszek=tobb | 0/3/0 | - | Az אֲדָמָה (adámá) a motívum 10 ószövetségi versében áll; a szónak a motívumban… |
| `s4.p6.szo` | n=tobb,reszek=tobb | 0/2/2 | - | Az אָרַר (árar) a motívum 7 ószövetségi versében áll; a görög fordításban 4 ver… |
| `s4.p6.resz.mas` | n=1 | 0/5/0 | - | 1 versben más görög szó áll |
| `s4.p6.resz.mas` | n=tobb | 0/2/0 | - | 8 versben más görög szó áll |
| `s4.p6.resz.egyezo` | n=tobb | 0/2/2 | - | 4 versben ugyanaz a görög szó áll, mint az Újszövetségben |
| `s4.p6.resz.szocsalad` | n=tobb | 0/2/2 | - | 2 versben ugyanannak a szócsaládnak egy másik tagja áll |
| `s4.p6.resz.minusz` | n=1 | 0/0/2 | - | 1 versben a szónak nincs görög megfelelője |
| `s4.p6.resz.fuggoben` | n=1 | 0/2/0 | - | 1 vers görög megfelelője nincs megállapítva |
| `s4.p6.resz.fuggoben` | n=tobb | 0/4/0 | - | 4 vers görög megfelelője nincs megállapítva |
| `s4.p6.resz.szamozas` | n=1 | 0/1/0 | - | 1 vers nincs párosítva a versszámozás eltérése miatt |
| `s4.p6.tars.bevezeto` | - | 1/1/1 | - | *Mely görög szavak szerepelnek leggyakrabban ugyanabban a versben a héber szóva… |
| `s4.p6.tars` | n=tobb,p=tobb,tarsak=tobb | 1/8/2 | - | **תְּהוֹם (tehóm)**<sup class="strong" title="H8415">H8415</sup>: a Septuaginta… |
| `s4.p6.tars.nincs` | - | 0/2/0 | - | **אָבַל (ával)**<sup class="strong" title="H0056">H0056</sup> — *a forrás nem t… |
| `s4.p6.tars.elem` | n=1 | 3/8/0 | - | Πόντος ([Pontosz](/szo/G4195)<sup class="strong" title="G4195 · Pontusz">G4195<… |
| `s4.p6.tars.elem` | n=tobb | 7/53/20 | - | ἄβυσσος ([abüsszosz](/szo/G0012)<sup class="strong" title="G0012 · mélység">G00… |
| `s4.p6.forras` | - | 1/1/1 | - | *Forrás: a Septuaginta szövege; a névelőket, kötőszókat és más nyelvtani szavak… |

### szakasz: 6 (10 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `cim.minosites` | - | 1/2/2 | - | Minősítés |
| `s6.olvasoi` | n=tobb,talalt=tobb,osszes=tobb,szazalek=tobb | 1/1/1 | - | A motívum 43 helye közül 16 helyhez, a helyek 37%-ához kapcsolnak más bibliai h… |
| `s6.hatokor.keret` | mondatok=tobb | 1/1/1 | - | *A motívum 43 helye közül 16 helyhez összesen 36 utalás szerepel a Treasury of … |
| `s6.hatokor` | n=tobb,kuszob=tobb,talalt=tobb,osszes=tobb | 1/1/1 | - | A motívum 43 helye közül 16 helyhez összesen 36 utalás szerepel a Treasury of S… |
| `s6.hatokor.tobb_vers` | n=1,helyek=1 | 1/0/0 | SZAM_EGYEZTETES:1 | A helyek közül 1 több versre terjed (Jel 9:1-2); ezekhez a versenként megadott … |
| `s6.hatokor.tobb_vers` | n=tobb,helyek=tobb | 0/1/0 | - | A helyek közül 6 több versre terjed (1Móz 4:10-11, Ézs 24:5-6, Hós 4:1-3, Sof 1… |
| `s6.hatokor.kihagyott` | n=tobb,db=tobb,helyek=tobb | 1/1/1 | - | A Károli-utalások közül 16 (11 helyhez tartozó) nem szerepel az összevetésben, … |
| `s6.hely` | - | 50/311/119 | - | 1Móz 2:21 |
| `s6.utalas.tsk` | n=tobb | 8/73/9 | - | - Treasury of Scripture Knowledge: Jer 4:23 (84 olvasói szavazat) |
| `s6.utalas.karoli` | - | 28/47/10 | ISMETLES:2 | - Károli-fordítás kereszthivatkozása: 2Móz 14:21-22 |

### szakasz: 6 Minősítés (40 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s6.min.olvasoi` | - | 1/1/1 | - | A 36 utalásból 3 a motívum két saját helyét köti össze; ez a 43 hely közül 6 he… |
| `s6.min.lelet.bol` | osszes=tobb,parok=tobb,erintett=tobb,n=tobb | 1/0/1 | - | A 36 utalásból 3 a motívum két saját helyét köti össze; ez a 43 hely közül 6 he… |
| `s6.min.lelet.bol2` | osszes=tobb,parok=tobb,erintett=tobb,n=tobb | 0/1/0 | - | A 120 utalásból 6 a motívum két saját helyét köti össze; ez a 49 hely közül 8 h… |
| `s6.min.resz` | p=tobb | 1/1/1 | - | a 14%-a |
| `s6.min.fok.kozepes` | - | 0/0/1 | - | közepes |
| `s6.min.fok.gyenge` | - | 1/1/0 | - | gyenge |
| `s6.min.bevezeto` | kuszob=tobb | 1/1/1 | - | *A külső megerősítés azokat az utalásokat sorolja fel, amelyek a motívum két sa… |
| `s6.min.parok` | n=tobb | 1/1/1 | - | **Külső megerősítés** (3 pár): |
| `s6.min.par.tsk` | n=tobb | 0/2/4 | - | - 1Móz 6:5 → 1Móz 8:21 — Treasury of Scripture Knowledge (18 olvasói szavazat) |
| `s6.min.par.karoli` | - | 3/4/5 | - | - 5Móz 33:13 → 1Móz 49:22-26 — Károli-fordítás kereszthivatkozása |
| `s6.min.osszegzes` | n=tobb,dontesek=1 | 1/1/1 | - | Kereszthivatkozások alapján vizsgált helyek (2 hely; elutasítva: 2) |
| `s6.min.osszegzes.elutasitva` | n=tobb | 1/1/1 | - | elutasítva: 2 |
| `s6.min.fejlec.igehely` | - | 3/3/3 | - | Igehely |
| `s6.min.fejlec.miert` | - | 3/3/3 | - | Miért került a vizsgálatba |
| `s6.min.fejlec.indok` | - | 3/3/3 | - | Indok |
| `s6.min.cella` | - | 3/203/34 | - | A Károli mélység-szava más szót fordít: az 1Sám 17:49-ben a Károli „mélyede” sz… |
| `s6.min.forras` | - | 1/1/1 | - | *Forrás: a vizsgált helyek döntésnaplója; a motívum előfordulás-táblája; a Trea… |
| `s6.indok` | darabok=1 | 36/256/76 | STRONG_SZO:60 | A Károli „mély (álom)” szava ezekben a versekben főként a תַּרְדֵּמָה (tardémá,… |
| `s6.indok` | darabok=tobb | 0/19/0 | STRONG_SZO:5 | Az emberi fáradság/hiábavalóság bölcsességirodalmi toposza. (b) |
| `s6.motivum` | - | 0/2/0 | - | TEREMT-002 |
| `s6.miert.tsk` | tobbi=1 | 0/30/3 | - | A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:5, 26 olvasói szavaz… |
| `s6.miert.tsk` | tobbi=tobb | 0/1/0 | - | A Treasury of Scripture Knowledge utalása innen: az 1Móz 6:5, 25 olvasói szavaz… |
| `s6.miert.tsk.cel` | tobbi=0 | 0/0/1 | - | A Treasury of Scripture Knowledge utalása innen: a Zak 13:9, ide: a Róm 10:12. |
| `s6.miert.tsk.cel` | tobbi=1 | 0/0/2 | - | A Treasury of Scripture Knowledge utalása innen: az 1Krón 16:8, ide: a Zsolt 10… |
| `s6.miert.tsk.hely_nelkul` | tobbi=0 | 0/0/1 | - | A Treasury of Scripture Knowledge utalása. |
| `s6.miert.forras` | - | 0/31/6 | - | az 1Móz 6:5 |
| `s6.miert.versresz` | - | 0/2/0 | - | 4:12 |
| `s6.miert.forrasok` | elemek=1 | 0/29/6 | - | az 1Móz 6:5 |
| `s6.miert.forrasok` | elemek=tobb | 0/2/0 | - | az 1Móz 4:11 és 4:12 |
| `s6.miert.szavazat` | ertekek=1 | 0/22/2 | - | , 25 olvasói szavazat |
| `s6.miert.szavazat` | ertekek=tobb | 0/9/1 | - | , 20, 21 olvasói szavazat |
| `s6.miert.tartomany` | tol=1,ig=tobb | 0/3/0 | - | 1–8 |
| `s6.miert.tartomany` | tol=tobb,ig=tobb | 0/5/0 | - | 2–3 |
| `s6.miert.talalat` | n=tobb | 0/0/2 | - | , a forráshelyen 46 TSK-találat |
| `s6.miert.karoli_is` | - | 0/1/0 | - | (a Károli-kereszthivatkozások között is szerepel) |
| `s6.miert.tsk_karoli` | - | 0/0/3 | - | A Treasury of Scripture Knowledge és a Károli-fordítás kereszthivatkozása innen… |
| `s6.miert.tsk_karoli.hely_nelkul` | - | 0/0/1 | - | A Treasury of Scripture Knowledge és a Károli-fordítás kereszthivatkozása. |
| `s6.miert.karoli` | - | 0/0/9 | - | A Károli-fordítás kereszthivatkozása innen: a Zsolt 116:13. |
| `s6.miert.karoli.hely_nelkul` | - | 0/0/6 | - | A Károli-fordítás kereszthivatkozása. |
| `s6.strong` | - | 0/5/0 | - | [עֶצֶב](/szo/H6089)<sup class="strong" title="H6089 · fáradság">H6089</sup> |

### szakasz: 7 Alátámasztás (11 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `cim.alatamasztas` | - | 0/1/1 | - | Alátámasztás |
| `s7.alat.olvasoi` | - | 0/1/1 | - | A kapcsolatok indoklása és bizonyossága. |
| `s7.alat.bevezeto` | - | 0/1/1 | - | A következő indoklások a kapcsolatok jellegét és bizonyosságát magyarázzák. |
| `s7.alat.fejlec.kapcsolat` | - | 0/1/1 | - | Kapcsolat |
| `s7.alat.fejlec.alatamasztas` | - | 0/1/1 | - | Alátámasztás |
| `s7.alat.parok` | parok=1 | 0/34/9 | - | 1Móz 3:14 → 1Móz 4:10-11 |
| `s7.alat.parok` | parok=tobb | 0/10/3 | - | 1Móz 3:16 → 1Móz 3:17; 1Móz 3:16 → 1Móz 5:29 |
| `s7.par` | - | 0/56/16 | - | 1Móz 3:14 → 1Móz 4:10-11 |
| `s7.alat.modszer` | - | 0/1/1 | - | *Az egyezéseket a héber és a görög szöveg, a Septuaginta és a két kereszthivatk… |
| `s7.alat.indoklas_nelkul` | n=1,parok=1 | 0/0/1 | SZAM_EGYEZTETES:1 | *Az itt bemutatott kapcsolatok közül 1 esetében ez a szócikk nem közöl indoklás… |
| `s7.alat.forras` | - | 0/1/1 | - | *Forrás: a kapcsolat-tábla.* |

### szakasz: 7 (17 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s7.olvasoi` | - | 0/1/1 | - | A motívum helyei közötti 56 kapcsolat 42 igehelyet köt össze: 43 párhuzam, 7 ko… |
| `s7.lelet` | n=tobb,cs=tobb,tipusok=tobb,magas=tobb,kozepes=tobb | 0/1/1 | - | A motívum helyei közötti 56 kapcsolat 42 igehelyet köt össze: 43 párhuzam, 7 ko… |
| `s7.tipus_db` | n=1 | 0/0/1 | - | 1 variáns |
| `s7.tipus_db` | n=tobb | 0/3/2 | - | 43 párhuzam |
| `s7.szerk.tulnyomo_parhuzam` | - | 0/1/1 | - | a motívum helyeit túlnyomórészt párhuzam köti össze: a későbbi hely ugyanazt a … |
| `s7.biz.tobbseg` | - | 0/0/1 | - | a kapcsolatok többsége biztos |
| `s7.biz.kozepes_tobbseg` | - | 0/1/0 | - | a kapcsolatok többsége közepes bizonyosságú |
| `s7.hatokor` | n=tobb,cs=tobb,szakasz=tobb | 0/1/1 | - | *A táblázat a motívum 56 kapcsolatát sorolja fel (forrás: a kapcsolat-tábla); a… |
| `s7.fejlec.forras` | - | 0/1/1 | - | Forrás |
| `s7.fejlec.cel` | - | 0/1/1 | - | Kapcsolódó igehely |
| `s7.fejlec.tipus` | - | 0/1/1 | - | Típus |
| `s7.fejlec.funkcio` | - | 0/1/1 | - | Funkció |
| `s7.fejlec.bizonyossag` | - | 0/1/1 | - | Bizonyosság |
| `s7.fejlec.pardes` | - | 0/1/1 | - | Értelmezési szint |
| `s7.hely` | - | 2/156/58 | - | Ez 31:15 |
| `s7.graf.cim` | - | 0/1/1 | - | A kapcsolatok ábrája |
| `s7.olvasoi.ures.kereszthiv` | szakasz=tobb | 1/0/0 | - | A kapcsolattábla ennél a motívumnál nem rögzít értelmezett kapcsolatot; a helye… |

### szakasz: 8 (22 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `s8.olvasoi` | - | 1/1/1 | - | A motívumot 1 kapcsolat köti 1 másik motívumhoz (Hádész/Seol: 1 kapcsolat), min… |
| `s8.lelet.nyitott` | n=1,m=1,motivumok=1,nyitott=1 | 1/1/0 | SZAM_EGYEZTETES:2 | A motívumot 1 kapcsolat köti 1 másik motívumhoz (Hádész/Seol: 1 kapcsolat), min… |
| `s8.lelet.nyitott` | n=tobb,m=tobb,motivumok=tobb,nyitott=tobb | 0/0/1 | - | A motívumot 3 kapcsolat köti 2 másik motívumhoz (Hádész/Seol: 2 kapcsolat, Bűn … |
| `s8.motivum_db` | n=1 | 1/1/1 | - | Hádész/Seol: 1 kapcsolat |
| `s8.motivum_db` | n=tobb | 0/0/1 | - | Hádész/Seol: 2 kapcsolat |
| `s8.tipus.mind` | - | 1/1/1 | - | mind „közös igehely” |
| `s8.kov.szomszedos` | - | 0/1/1 | ALLITAS_SZAM:2 | Ezek a kapcsolatok eddig csak szövegközelségen alapulnak, tartalmi kapcsolat mé… |
| `s8.kov.tartalmi` | - | 1/0/0 | - | A kapcsolatok között tartalmi kapcsolat is van, nem csak szövegközelség |
| `s8.hatokor` | - | 1/1/1 | ALLITAS_SZAM:3 | *A táblázat a motívum más motívumokkal való kapcsolatait adja (forrás: a motívu… |
| `s8.fejlec.motivum` | - | 1/1/1 | - | Kapcsolódó motívum |
| `s8.fejlec.itt` | - | 1/1/1 | - | Az itt tárgyalt motívum igehelye |
| `s8.fejlec.ott` | - | 1/1/1 | - | A másik motívum igehelye |
| `s8.fejlec.tipus` | - | 1/1/1 | - | Típus |
| `s8.fejlec.funkcio` | - | 1/1/1 | - | Funkció |
| `s8.fejlec.bizonyossag` | - | 1/1/1 | - | Bizonyosság |
| `s8.fejlec.pardes` | - | 1/1/1 | - | Értelmezési szint |
| `s8.fejlec.indoklas` | - | 1/1/1 | - | Indoklás |
| `s8.motivum` | - | 1/1/3 | - | Hádész/Seol |
| `s8.nyitott` | n=1,elemek=1 | 1/1/0 | - | *Más motívumokkal való, még eldöntetlen kapcsolatok: 1 (Névbe vetett segítségül… |
| `s8.nyitott` | n=tobb,elemek=tobb | 0/0/1 | - | *Más motívumokkal való, még eldöntetlen kapcsolatok: 3 (Hádész/Seol: 1, Bűn gyű… |
| `s8.nyitott.elem` | n=1 | 1/1/3 | - | Névbe vetett segítségülhívás: 1 |
| `s8.forras` | - | 1/1/1 | - | *Forrás: a motívumközi kapcsolatok táblája; a vizsgált helyek döntésnaplója.* |

### szakasz: 9 (109 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `cim.s9.osz` | - | 1/1/1 | - | Ókori fordítások: Ószövetség |
| `cim.s9.usz` | - | 1/1/1 | - | Ókori fordítások: Újszövetség |
| `cim.s9.tanu` | - | 0/0/1 | - | Ókori értelmezők |
| `s9.bevezeto` | - | 1/1/1 | - | A legkorábbi fordítók és értelmezők szóválasztása az ószövetségi helyeknél a Ta… |
| `s9.szam` | n=tobb | 0/0/1 | - | 8 |
| `s9.szo.nev` | - | 0/1/2 | - | a chattát |
| `s9.versek` | versek=1 | 0/0/17 | - | Zsolt 116:4 |
| `s9.versek` | versek=tobb | 1/2/2 | - | Luk 8:31, Róm 10:7, Jel 9:1, Jel 9:2, Jel 9:11, Jel 11:7, Jel 17:8, Jel 20:1, J… |
| `s9.versek.rovid` | versek=1 | 3/10/0 | - | 1:2 |
| `s9.versek.rovid` | versek=tobb | 1/5/0 | - | 1:2, 7:11, 8:2 |
| `s9.osz.bevezeto.egyverses` | n=tobb,d=1,p=tobb,elso=tobb,utolso=tobb,e=tobb,m=tobb,t=tobb,v=tobb,l=tobb,egyverses=1 | 0/1/0 | - | A táblázat azt mutatja, hogy az ókori fordító a Genezis könyvének vizsgált vers… |
| `s9.osz.bevezeto.szopar` | n=tobb | 0/0/1 | - | A táblázat azt mutatja, hogyan adja vissza az ókori fordító a formulát a motívu… |
| `s9.osz.szopar.kovet.nincs` | - | 0/0/1 | - | Az összevetett fordítások egyike sem adja vissza az igét minden versben ugyanaz… |
| `s9.nev.targum` | - | 0/1/0 | - | a Targum |
| `s9.osz.fejlec.szo` | - | 1/1/1 | - | Héber kulcsszó · versek |
| `s9.osz.fejlec.targum` | - | 1/1/1 | - | Targum |
| `s9.osz.fejlec.vulgata` | - | 1/1/1 | - | Vulgata |
| `s9.osz.fejlec.lxx` | - | 1/1/1 | - | Septuaginta |
| `s9.osz.fejlec.mit` | - | 1/1/1 | - | Mit mutat |
| `s9.szo` | - | 2/18/6 | - | תְּהוֹמָא (tehómá) |
| `s9.szo.latin` | - | 1/12/2 | - | *abyssus* |
| `s9.cella.teljes` | szavak=1,n=1,nn=1 | 0/3/0 | - | חֶטְאָא (chet'á) · 1/1 |
| `s9.cella.teljes` | szavak=1,n=tobb,nn=tobb | 3/8/0 | - | תְּהוֹמָא (tehómá) · 3/3 |
| `s9.cella.teljes` | szavak=tobb,n=tobb,nn=tobb | 0/1/0 | - | ἐπικατάρατος (epikataratosz) · καταράομαι (kataraomai) · 4/4 |
| `s9.cella.resz` | szavak=1,n=tobb,nn=tobb,versek=1 | 0/3/0 | - | *labor* · 2/3; egy versben más szó: 3:16: *ærumna* |
| `s9.cella.resz` | szavak=1,n=tobb,nn=tobb,versek=tobb | 0/1/2 | - | *corrumpo* · 2/6; más szó: 6:13: *disperdo*; 6:17: *interficio*; 9:11: *dissipo… |
| `s9.cella.resz` | szavak=tobb,n=tobb,nn=tobb,versek=1 | 0/1/1 | - | φθείρω (ftheiró) · καταφθείρω (kataftheiró) · 5/6; egy versben más szó: 9:15: ἐ… |
| `s9.cella.kulonbozo` | versek=tobb | 0/1/0 | - | három különböző szó: 3:16: צַעֲרָא (caará); 3:17: עֲמַל (amal); 5:29: לֵאוּתָא … |
| `s9.cella.vers` | - | 0/0/13 | - | 2Móz 33:19: קְרָא (kerá) |
| `s9.cella.vers.rovid` | - | 0/11/0 | - | 3:16: צַעֲרָא (caará) |
| `s9.cimke.egy_mas` | - | 0/4/0 | - | egy versben más szó |
| `s9.cimke.mas` | - | 0/1/0 | - | más szó |
| `s9.cimke.egy` | - | 0/0/1 | - | egy versben |
| `s9.cimke.tobb` | - | 0/0/2 | - | 8 versben |
| `s9.hiany.nincs_szo` | - | 0/0/1 | - | nincs megfelelő szó |
| `s9.hiany.nincs_ellenorzott` | - | 0/0/9 | - | itt nincs ellenőrzött adat |
| `s9.nincs_targum` | - | 0/0/1 | - | nincs Targum-forrás (a szabad Targum-szöveg ezt a könyvet nem tartalmazza) |
| `s9.cella.targum_kivul` | versek=tobb | 0/0/1 | - | צְלָא (celá) · 5/13; 8 versben: 2Móz 33:19: קְרָא (kerá); 2Móz 34:5: קְרָא (ker… |
| `s9.lxx.elteres` | reszek=1 | 0/1/1 | - | Septuaginta: egy versben más szó. |
| `s9.lxx.mas.egy` | - | 0/1/0 | - | egy versben más szó |
| `s9.lxx.nincs_szo.egy` | - | 0/0/1 | - | egy versben nincs megfelelő szó |
| `s9.lxx.nem_merheto` | - | 0/1/0 | - | Septuaginta: a héber szó a vizsgált verseken kívül nem fordul elő, így nem ítél… |
| `s9.lxx.szokasos` | nn=tobb,x=tobb,p=tobb | 1/2/0 | - | Septuaginta: a vizsgált verseken kívüli 32 versből 27 versben (84%) is ez a szó… |
| `s9.lxx.szokasos.szocsalad` | nn=tobb,x=tobb,p=tobb | 0/2/0 | - | Septuaginta: a vizsgált verseken kívüli 48 versből 40 versben (83%) is ez a szó… |
| `s9.lxx.gyakori` | nn=tobb,x=tobb,p=tobb | 0/1/0 | - | Septuaginta: a vizsgált verseken kívüli 56 versből 26 versben (46%) is ez a szó… |
| `s9.mit` | mondatok=1 | 1/7/1 | - | Septuaginta: a vizsgált verseken kívüli 32 versből 27 versben (84%) is ez a szó… |
| `s9.betoldas.cim` | - | 0/1/0 | - | nincs héber szó |
| `s9.betoldas.hely` | - | 0/1/0 | - | 8:21: bűn betoldás |
| `s9.betoldas.cella` | - | 0/1/0 | - | חוֹבֵי (chóvé) — bűnei, vétkei · betoldás |
| `s9.betoldas.nincs` | - | 0/2/0 | - | nincs betoldás |
| `s9.betoldas.mit` | forditasok=1 | 0/1/0 | - | Betoldás: a Targum az összevetett versek közül olyanba teszi a bűn szót, amelyb… |
| `s9.osz.lab` | sz=tobb,r=tobb | 1/1/1 | - | *Egy-egy mezőben a fordítás szava (kiejtéssel), és hogy a vizsgált versek közül… |
| `s9.osz.meres` | - | 1/1/1 | - | Az ókori fordítások szavai összevethetők azokon az igehelyeken, ahol ugyanaz a … |
| `s9.szakasz_link` | sz=tobb | 1/1/1 | - | [5. szakasz](#5-a-septuaginta-görög-megfelelői) |
| `s9.osz.rokon` | sz=tobb,p=tobb | 0/1/1 | - | A héber szavak rokon nyelvi hátteréről a BDB-szótár alapján 4.7 szakaszban olva… |
| `s9.usz.bevezeto.tematikus` | helyek=1,n=tobb,e=1 | 0/1/0 | SZAM_EGYEZTETES:1 | A motívum újszövetségi helyein a hozzá tartozó görög szavak állnak; a Jel 22:3 … |
| `s9.usz.bevezeto.szopar` | n=1,e=0 | 0/0/1 | ALLITAS_SZAM:1, SZAM_EGYEZTETES:1 | A motívum újszövetségi helyein a fordulat görög szavai állnak. A táblázat megmu… |
| `s9.usz.fejlec.szo` | - | 1/1/1 | - | Görög szó · helyek |
| `s9.usz.fejlec.vulgata` | - | 1/1/1 | - | Vulgata |
| `s9.usz.fejlec.valtozat` | - | 1/1/1 | - | Szövegváltozat |
| `s9.usz.fejlec.lxx` | - | 1/1/0 | - | Ugyanez a szó a Genezis könyvének görög fordításában |
| `s9.usz.fejlec.lxx.szopar` | - | 0/0/1 | - | Ugyanez a szó a fordulat ószövetségi verseinek görög fordításában |
| `s9.usz.fejlec.mit` | - | 1/1/1 | - | Mit mutat |
| `s9.usz.szavak` | szavak=1 | 1/0/1 | - | ἄβυσσος (abüsszosz) |
| `s9.usz.szavak` | szavak=tobb | 0/2/0 | - | φθορά (fthora) · διαφθείρω (diaftheiró) · φθείρω (ftheiró) |
| `s9.usz.vulg.vers` | alakok=1 | 9/3/4 | - | Luk 8:31 *abyssum* |
| `s9.usz.vulg.vers` | alakok=tobb | 0/2/0 | - | Jel 11:18 *exterminandi · corruperunt* |
| `s9.usz.vulg` | versek=tobb,n=tobb,nn=tobb | 1/2/1 | - | Luk 8:31 *abyssum*; Róm 10:7 *abyssum*; Jel 9:1 *abyssi*; Jel 9:2 *abyssi*; Jel… |
| `s9.usz.valt.mas` | kiadasok=tobb,hianyzik=1 | 0/1/0 | - | Jel 19:2: ἔφθειρεν (eftheiren) — NA28, NA27, Tyn, SBL, WH, Treg, TR; διέφθειρεν… |
| `s9.usz.valtozatok` | valtozatok=1 | 0/1/0 | - | Jel 19:2: ἔφθειρεν (eftheiren) — NA28, NA27, Tyn, SBL, WH, Treg, TR; διέφθειρεν… |
| `s9.usz.valt.nincs` | - | 1/1/0 | - | nincs az itt vizsgált szót érintő változat |
| `s9.usz.lxx` | versek=tobb,lemmak=1 | 1/0/0 | - | 1:2, 7:11, 8:2 (ἄβυσσος) |
| `s9.usz.lxx` | versek=tobb,lemmak=tobb | 0/2/1 | - | 6:11, 6:12, 6:13, 6:17, 9:11 (φθείρω, καταφθείρω) |
| `s9.usz.csalad` | - | 1/2/1 | - | *abyss-* |
| `s9.usz.mit.egyezo` | db=tobb | 1/1/0 | - | A Vulgata az újszövetségi helyeken és a Genezis könyvének 3 versében ugyanazt a… |
| `s9.usz.mit.reszben` | n=tobb,nn=tobb,db=tobb,on=tobb | 0/1/0 | - | A Vulgata az újszövetségi helyeken 3/3 versben a *corru-* szócsaládot használja… |
| `s9.usz.mit.reszben.szopar` | n=tobb,nn=tobb,db=tobb,on=tobb | 0/0/1 | - | A Vulgata az újszövetségi helyeken 4/4 versben az *invoc-* szócsaládot használj… |
| `s9.usz.mit.belul` | - | 0/1/0 | ALLITAS_SZAM:1 | A Vulgata az újszövetségi helyeken 3/3 versben a *corru-* szócsaládot használja… |
| `s9.usz.lab` | - | 1/1/0 | ALLITAS_SZAM:4 | *A Vulgata oszlopában a versben álló latin szó, és hogy a versek közül hányban … |
| `s9.usz.lab.szopar` | - | 0/0/1 | ALLITAS_SZAM:1 | *A Vulgata latin szavai közül a fő szócsalád előfordulásait az újszövetségi ver… |
| `s9.peshitta.nem_vizsgalt` | - | 1/1/1 | - | A szír fordítás (Peshitta) nem vizsgált: szabad, digitális forrása nem áll rend… |
| `s9.tanu.bevezeto` | hagyomanyok=tobb | 0/0/1 | - | Az ókori értelmezők egyes tanúi megmagyarázzák a motívum egy helyét; más forrás… |
| `s9.tanu.db` | h=tobb,n=tobb | 1/1/1 | - | A motívum 11 helyén 9 értelmező tanú szerepel. |
| `s9.tanu.fejlec.hely` | - | 1/1/1 | - | Hely |
| `s9.tanu.fejlec.tanu` | - | 1/1/1 | - | Tanú · hagyomány · kor |
| `s9.tanu.fejlec.mit` | - | 1/1/1 | - | Mit lát |
| `s9.tanu.fejlec.forras` | - | 1/1/1 | - | Forrás |
| `s9.tanu.helyek` | helyek=1 | 7/10/2 | - | [Jón 2:6](#ige-jón-2-6) |
| `s9.tanu.helyek` | helyek=tobb | 4/0/0 | - | [1Móz 1:2](#ige-1móz-1-2), [Péld 8:24](#ige-péld-8-24) |
| `s9.tanu.ki` | - | 0/1/0 | - | Bereshit Rabba, *Bereshit Rabbah 25.2* · rabbinikus |
| `s9.tanu.ki.kor` | - | 11/9/2 | - | Gabalai Szeverianosz, *In cosmogoniam homilia 1* · görög · 4. sz. |
| `s9.tanu.mu.hely` | fejezet=tobb,resz=tobb | 0/1/0 | - | Bereshit Rabbah 25.2 |
| `s9.tanu.mit.targyalt` | helyek=1 | 0/3/0 | - | Kiemeli, hogy Ádám bűne miatt a föld lett átkozott, Kain viszont maga, mert az … |
| `s9.tanu.mit.targyalt` | helyek=tobb | 4/0/1 | - | Jeromos a Zsolt 77:17 „a mélységek megrendültek” szavához az 1Móz 1:2-t idézi: … |
| `s9.tanu.mit.egyutt` | - | 6/4/0 | - | Egy versláncban idézi a következő helyeket: 1Móz 1:2, Péld 8:24, Jel 8:11. *(a … |
| `s9.tanu.forras.chain_lineage` | - | 1/1/0 | - | Blidstein és munkatársai bibliai versláncokat gyűjtő adatbázisa (Chain Lineage … |
| `s9.tanu.forras.chain_lineage.biblindex` | - | 1/1/0 | - | Blidstein és munkatársai bibliai versláncokat gyűjtő adatbázisa (Chain Lineage … |
| `s9.tanu.forras.hcf` | - | 4/4/2 | - | HistoricalChristianFaith kommentár-adatbázis |
| `s9.tanu.forras.glossa` | - | 1/1/0 | - | Glossa Ordinaria (Migne, 1880) a Vulgata Clementina csomagjában (eBible, közkin… |
| `s9.tanu.forras.sefaria` | - | 0/1/0 | - | Sefaria |
| `s9.tanu.lab` | - | 1/1/1 | - | *A tanúk forrásai: a HistoricalChristianFaith kommentár-adatbázis és a Sefaria … |
| `s9.tanu.glossa` | - | 1/1/0 | - | A Glossa Ordinaria (a Vulgata középkori kommentárja; Migne, 1880, közkincs) a t… |
| `s9.usz.valt.nincs.szopar` | - | 0/0/1 | - | nincs a fordulat szavát érintő változat |
| `cim.s9.tanu.kozepkori` | - | 1/1/0 | - | Ókori és középkori értelmezők |
| `s9.tanu.kor.glossa` | - | 1/1/0 | - | 12. sz. |
| `s9.osz.bevezeto.egy` | d=1,p=tobb,elso=1,utolso=tobb,e=tobb | 1/0/0 | - | A táblázat azt mutatja, hogy az ókori fordító a Genezis könyvének vizsgált vers… |
| `s9.osz.meres.mind` | - | 1/0/0 | - | Mindhárom fordítás minden versben ugyanazzal a szóval vagy szócsaláddal adja vi… |
| `s9.usz.bevezeto.egy` | - | 1/0/0 | - | A motívum újszövetségi helyeinek görög szavait a latin Vulgata fordításával és … |
| `s9.tanu.bevezeto.kozepkori` | hagyomanyok=tobb | 1/1/0 | - | Az ókori és középkori értelmezők egyes tanúi megmagyarázzák a motívum egy helyé… |

### szakasz: Kivonat (1 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `kivonat.olvasoi` | - | 1/1/1 | - | A motívum rövid összefoglalása: miről szól, és hol fordul elő a Bibliában. |

### szakasz: Tartalomjegyzék (3 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `tartalom.olvasoi` | - | 1/1/1 | - | A szócikk szakaszai. Hogy melyik szakaszt ki írta, a Kolofon szerzőségi mondata… |
| `tartalom.hatokor` | n=tobb | 1/1/1 | - | *A szócikk szakaszainak száma: 15.* |
| `tartalom.elem` | - | 15/15/15 | - | - [Kivonat](#kivonat) |

### szakasz: Jelmagyarázat (39 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `jm.olvasoi` | - | 1/1/1 | - | A szócikkben használt rövidítések, jelek és forrásnevek feloldása. Ha a szócikk… |
| `jm.hatokor` | - | 1/1/1 | - | *Az alábbi jelek és rövidítések a szócikk egészében ugyanazt jelentik.* |
| `jm.szotari_pontok` | szavankenti=tobb,kozos=tobb | 1/1/1 | - | **A szótári kérdések** (4. Szótári háttér): nyelvenként és szavanként alapjelen… |
| `jm.t01` | - | 1/1/1 | - | **PaRDeS-szintek:** |
| `jm.t02` | - | 1/1/1 | - | - **Peshat** — a szöveg szerinti, szó szerinti értelem. |
| `jm.t03` | - | 1/1/1 | - | - **Remez** — csak felismerés/azonosítás, következtetés nélkül. |
| `jm.t04` | - | 1/1/1 | - | - **Drash** — normatív, következtető, alkalmazó. |
| `jm.t05` | - | 1/1/1 | - | - **Sod** — fegyelmezett, csak szövegből levezethető, gematria/allegorizálás né… |
| `jm.t06` | - | 1/1/1 | - | A szint olvasási módot jelöl, nem a szöveg jelentését: a zsidó írásmagyarázat n… |
| `jm.t07` | - | 1/1/1 | - | meg, hogyan kapcsolódik a hely a motívumhoz (szó szerint, utalásként, következt… |
| `jm.t08` | - | 1/1/1 | - | kritikai állítás arról, mit szándékolt a bibliai szerző, és nem a szöveg eredet… |
| `jm.t09` | - | 1/1/1 | - | besorolást e munka adja, saját szabályai szerint; nevesített magyarázók olvasat… |
| `jm.t10` | hatas=tobb | 1/1/1 | - | gyűjti; az ókori fordítások és értelmezők olvasatát a 9. szakasz mutatja. Egy h… |
| `jm.t11` | - | 1/1/1 | - | a szint (részletesen: [A PaRDeS-szint mint recepciós címke](../kozlemeny/PARDES… |
| `jm.t12` | - | 1/1/1 | - | **Funkció:** a vers szerepe a motívum ívében — |
| `jm.t13` | - | 1/1/1 | - | szabad megnevezés, nincs előre rögzített listája; az alábbi táblákban a motívum |
| `jm.t14` | - | 1/1/1 | - | szerkesztője által rögzített megnevezés áll. |
| `jm.t15` | szotarak=tobb | 1/1/1 | - | **Rövidítések:** BDB (Brown–Driver–Briggs), TBESH (héber rövid szótár, STEPBibl… |
| `jm.t16` | - | 1/1/1 | - | Thayer (Thayer's Greek Lexicon), |
| `jm.t17` | - | 1/1/1 | - | UBS (UBS Dictionary of New Testament Greek — Louw–Nida szemantikai |
| `jm.t18` | - | 1/1/1 | - | doménekkel), L–N (Louw–Nida doménkód), SDBH/SDGNT (Semantic Dictionary |
| `jm.t19` | - | 1/1/1 | - | of Biblical Hebrew/Greek), OSHL (Open Scriptures Hebrew Lexicon), TWOT |
| `jm.t20` | - | 1/1/1 | - | (Theological Wordbook of the Old Testament — csak számhivatkozás), TSK |
| `jm.t21` | - | 1/1/1 | - | (Treasury of Scripture Knowledge), KH (Károli-kereszthivatkozás), LXX |
| `jm.t22` | - | 1/1/1 | - | (Septuaginta, a héber Biblia ókori görög fordítása), MT (maszoréta szöveg, a hé… |
| `jm.t23` | - | 1/1/1 | - | **Kiejtés:** a héber és a görög szó mellett zárójelben a magyaros kiejtés, mind… |
| `jm.t24` | - | 1/1/1 | - | héber kiejtés a pontozott héber szövegből rögzített szabályokkal készül (pl. „ו… |
| `jm.t25` | - | 1/1/1 | - | jóváhagyott alak, az áll. A ragozott szó mellett a saját kiejtése áll, nem a sz… |
| `jm.t26` | - | 1/1/1 | - | **Olvasói bevezető** — minden blokk elején egy-két mondatos összefoglaló; az al… |
| `jm.t27` | - | 1/1/1 | - | mondat a forrásokat és a mérés módját adja meg; olvasáskor átugorható. |
| `jm.t28` | - | 1/1/1 | - | **Forrásmegjelölés** (dőlt sor vagy a tábla alatti jegyzet, „forrás: …” alakú):… |
| `jm.t29` | - | 1/1/1 | - | származik a fölötte álló adat; a „kézi szerkesztés” azt jelöli, hogy az adatot … |
| `jm.t30` | - | 1/1/1 | - | forrássor a szócikk forrásszövegében áll. Az ellenőrzéshez való, olvasáskor átu… |
| `jm.t31` | - | 1/1/1 | - | **Héber rövidítések a BDB-szövegben** (kiemelve; az egérmutató alatt a feloldás… |
| `jm.t32` | - | 1/1/1 | - | betűvel és a rövidítő jellel (׳, geres) írja. **י׳** = יְהוָה (Jahve), a Károli… |
| `jm.t33` | - | 1/1/1 | - | kezdőbetűje (pl. **ק׳** a קָרָא (kárá) szócikkében, **שׁ׳** a שֵׁם (sém) szócik… |
| `jm.t34` | - | 1/1/1 | - | szócikk szövegéből derül ki. |
| `jm.t35` | - | 1/1/1 | - | A szótári fordításokban a πνεῦμα (pneuma) mindig *szellem*, a ψυχή |
| `jm.t36` | - | 1/1/1 | - | (pszükhé) *lélek*; a Károli-idézetek szövege változatlan (pl. »Lélek«). |

### szakasz: 4 Miért fontos (2 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `cim.miert_fontos` | - | 2/2/2 | - | Miért fontos ez a szótári adat |
| `res.olvasoi.miert_fontos` | - | 1/1/1 | - | Miért jelentős a fenti szótári anyag a motívum szempontjából. |

### szakasz: 10 (3 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `res.olvasoi.ertelmezes` | - | 1/1/1 | - | A motívum értelmezése a PaRDeS négy szintjén: szó szerinti értelem, utalás, tan… |
| `res.szakirodalom` | ev=tobb,szakasz=tobb | 2/1/0 | - | *Szakirodalom:* Tsumura három, 2012 és 2015 között megjelent monográfiát vet ös… |
| `res.szakirodalom.hiany` | - | 2/2/0 | ISMETLES:2 | *Szakirodalom:* A kérdésről (a Jel 20:3 és az 1Móz 8:2 bezárásának kapcsolata) … |

### szakasz: 11 (1 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `res.olvasoi.modszertan` | - | 1/1/1 | - | Hogyan készült a kutatás: a döntések, a korlátok és a nyitva maradt kérdések. |

### szakasz: rések (2 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `res.forras` | nevek=1 | 0/2/3 | - | *Forrás: a STEPBible héber szövege (TAHOT).* |
| `res.forras` | nevek=tobb | 7/4/7 | - | *Forrás: a BDB-szótár teljes szövege; a Thayer-szótár szakaszai; a STEPBible hé… |

### szakasz: 12 (11 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `irod.olvasoi` | - | 1/1/1 | - | Hogyan hivatkozz erre a szócikkre, és mely szótárakból, adatforrásokból készült. |
| `irod.hogyan` | - | 0/1/1 | - | **Hogyan hivatkozz:** az idézési forma a [Kolofon](#kolofon) „Hogyan idézd” bek… |
| `irod.forrasok` | - | 1/1/1 | - | **Felhasznált források:** a szócikk forrásait licencükkel a [Kolofon](#kolofon)… |
| `irod.szakirodalom` | - | 1/1/0 | - | **Szakirodalom (a vitatott pontokhoz):** |
| `irod.szakirodalom.doi` | ev=tobb | 2/1/0 | - | - Per Jarle Bekken, 2007: *The Word is Near You: A Study of Deuteronomy 30:12-1… |
| `irod.licenc.nyilt_mag` | - | 5/5/5 | - | CC BY 4.0, a nyílt adatmagban |
| `irod.licenc.elofordulas` | - | 1/1/1 | - | adatoszlopok: CC BY 4.0, a nyílt adatmagban; igehelyenkénti magyarázat: minden … |
| `irod.licenc.forditas` | - | 4/4/4 | - | magyar fordítás: minden jog fenntartva; (a) |
| `irod.licenc.doi` | - | 1/1/1 | - | CC BY 4.0, https://doi.org/10.5281/zenodo.24141884 |
| `irod.licenc.chain_lineage` | - | 1/1/0 | - | licenc nincs megadva; csak tényadatként, forrásmegjelöléssel használva |
| `irod.hogyan.kiadatlan` | - | 1/0/0 | - | **Hogyan hivatkozz:** a szócikk még nincs kiadva; a kiadás előtti változat idéz… |

### szakasz: Kolofon (60 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `kolofon.olvasoi` | - | 1/1/1 | - | A motívum azonosítója, kiadási állapota és felhasznált forrásai. |
| `kolofon.szerzoseg` | - | 1/1/1 | - | **Szerzőség.** Az értelmező szakaszok (Kivonat, Miért fontos ez a szótári adat,… |
| `kolofon.szerzoseg.kiadatlan` | resek=tobb | 1/0/0 | - | Az értelmező szakaszok (Kivonat, Miért fontos ez a szótári adat, Értelmezés, Mó… |
| `kolofon.szerzoseg.kiadott` | - | 0/1/1 | - | Az értelmező szakaszokat (Kivonat, Miért fontos ez a szótári adat, Értelmezés, … |
| `kolofon.szerzoseg.ai` | resek=tobb | 0/1/1 | - | Az értelmező szakaszokat (Kivonat, Miért fontos ez a szótári adat, Értelmezés, … |
| `kolofon.jovahagyas.korabbi` | - | 0/1/1 | - | a szerző a szócikk korábbi változatát hagyta jóvá (2026.11.12) |
| `kolofon.hogyan` | kiadas=1 | 0/0/1 | - | **Hogyan idézd.** Demeter Tamás: *Logosz-lexikon*, „Segítségül hívni az Úr nevé… |
| `kolofon.hogyan` | kiadas=tobb | 0/1/0 | - | **Hogyan idézd.** Demeter Tamás: *Logosz-lexikon*, „A bűn következményeinek gyű… |
| `kolofon.hogyan.kiadatlan.datum_nelkul` | - | 1/0/0 | - | **Hogyan idézd.** Demeter Tamás: *Logosz-lexikon*, „Tehóm (תְּהוֹם) — Abüsszosz… |
| `kolofon.modszer` | - | 1/1/1 | - | **Módszertani elvek.** A bibliai intertextualitás-kutatás bevett mércéje Richar… |
| `kolofon.hatokor` | mondatok=1 | 0/1/1 | - | **Hatókör.** A lap állításai a bibliai korpuszra (héber Ószövetség, görög Újszö… |
| `kolofon.hatokor` | mondatok=tobb | 1/0/0 | - | **Hatókör.** A lap állításai a bibliai korpuszra (héber Ószövetség, görög Újszö… |
| `kolofon.hatokor.alap` | - | 1/1/1 | - | A lap állításai a bibliai korpuszra (héber Ószövetség, görög Újszövetség, Septu… |
| `kolofon.hatokor.kozel_keleti` | - | 1/0/0 | - | Ennél a motívumnál a nemzetközi szakirodalom a közel-keleti, főként ugariti any… |
| `kolofon.hatokor.emlites` | - | 1/0/0 | - | Ahol az értelmező szöveg közel-keleti hátteret említ (az akkád teremtéseposz (*… |
| `kolofon.tabla.mezo` | - | 1/1/1 | - | Adat |
| `kolofon.tabla.ertek` | - | 1/1/1 | - | Érték |
| `kolofon.mezo.id` | - | 1/1/1 | - | A motívum azonosítója |
| `kolofon.mezo.ui_cimke` | - | 1/1/1 | - | Rövid cím |
| `kolofon.mezo.cim` | - | 1/1/1 | - | Teljes cím |
| `kolofon.mezo.tema` | - | 1/1/1 | - | Téma |
| `kolofon.mezo.pardes_szint` | - | 1/1/1 | - | Olvasási szint a PaRDeS szerint |
| `kolofon.mezo.statusz` | - | 0/1/1 | - | Státusz |
| `kolofon.mezo.meghatarozas` | - | 1/1/1 | - | Meghatározás |
| `kolofon.mezo.azonossag` | - | 1/1/1 | - | A motívum fajtája |
| `kolofon.mezo.kriterium` | - | 1/1/1 | - | Kizárás feltétele |
| `kolofon.mezo.folerendelt` | - | 1/1/1 | - | A tágabb kör |
| `kolofon.mezo.kiadas` | - | 1/1/1 | - | Kiadás |
| `kolofon.mezo.proza_modell` | - | 1/1/1 | - | A szöveg készítéséhez használt modell |
| `kolofon.mezo.szerkesztoi` | - | 0/1/1 | - | Szerkesztői átnézés és javítás |
| `kolofon.mezo.lektor` | - | 0/1/0 | - | Mesterséges intelligenciával végzett ellenőrzés (claude-fable-5-2) |
| `kolofon.ertek.motivum` | - | 1/1/1 | - | TEREMT-001 |
| `kolofon.ertek.kriterium` | - | 1/1/1 | - | A meghatározásnál olvasható: [Mi tartozik ide, és mi nem](#mi-tartozik-ide). |
| `kolofon.ertek.lap_eleje` | - | 2/2/2 | - | A lap elején olvasható: [A motívum](#a-motivum). |
| `kolofon.cim.motivum` | - | 1/1/1 | - | A motívum |
| `kolofon.cim.tagabb` | - | 1/1/1 | - | A tágabb kör |
| `kolofon.ertek.szam` | n=1 | 0/1/2 | - | 1 |
| `kolofon.ertek.szam` | n=tobb | 0/2/0 | - | 2 |
| `kolofon.nincs_kiadva` | - | 1/0/0 | - | nincs kiadva — feldolgozás alatt |
| `kolofon.statusz` | kiadas=1 | 0/0/1 | - | 1. kiadás (2026.11.04) |
| `kolofon.statusz` | kiadas=tobb | 0/1/0 | - | 2. kiadás (2026.11.12) |
| `kolofon.datum` | - | 0/2/2 | - | 2026.11.12 |
| `kolofon.datum.tartomany` | - | 0/1/0 | - | 2026.11.11–30 |
| `kolofon.szerkesztoi` | - | 0/1/1 | - | A teljes szócikket a szerkesztő átnézte, és döntött az ellenőrzés során jelzett… |
| `kolofon.lektor` | db=tobb | 0/1/0 | - | 43 jelzett hely (2026.11.11) |
| `kolofon.valtozas.cim` | - | 1/1/1 | - | **Változásjegyzék** |
| `kolofon.valtozas.kiadas` | - | 0/1/1 | - | Kiadás |
| `kolofon.valtozas.datum` | - | 0/1/1 | - | Dátum |
| `kolofon.valtozas.mi` | - | 0/1/1 | - | Mi változott |
| `kolofon.valtozas.nincs` | - | 1/0/0 | - | Még nincs kiadás, ezért nincs változás sem rögzítve; a jegyzék az első kiadássa… |
| `kolofon.forras.forras` | - | 1/1/1 | - | Forrás |
| `kolofon.forras.licenc` | - | 1/1/1 | - | Licenc |
| `kolofon.forras.szakasz` | - | 1/1/1 | - | Szakasz |
| `kolofon.lista` | elemek=1 | 58/63/58 | - | közkincs |
| `kolofon.lista` | elemek=tobb | 31/28/27 | - | közkincs, magyar fordítás: minden jog fenntartva; (a) |
| `kolofon.megjeloles` | - | 12/13/12 | - | *lxx-morph, © Seth Kushniryk, CC BY 4.0, github.com/OpenScriptorium/lxx-morph.* |
| `kolofon.megjeloles.tw` | - | 1/1/1 | - | *Translation Words (tW), CC BY-SA 4.0 (https://creativecommons.org/licenses/by-… |
| `kolofon.megjeloles.twot` | - | 1/1/1 | - | *TWOT: Theological Wordbook of the Old Testament — csak a szócikk száma áll hiv… |
| `kolofon.megjeloles.lsj` | - | 1/1/1 | ISMETLES:3 | *Az LSJ-szótár (Liddell–Scott–Jones) forrása a Perseus Digital Library átdolgoz… |
| `kolofon.ertek.nev` | - | 44/45/42 | - | szavas motívum |

### szakasz: 3 (47 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `k3.olvasoi` | reszek=tobb | 1/1/1 | - | A vizsgált versek számát és megoszlását [az 1.3. pont](#13-mi-esett-ki-és-miért… |
| `k3.olv.hivatkozas` | szakasz=1,alpont=tobb | 1/1/1 | - | A vizsgált versek számát és megoszlását [az 1.3. pont](#13-mi-esett-ki-és-miért… |
| `k3.kov.atlag` | x=tobb | 0/1/1 | - | A motívum minden helyére átlagosan 36 vizsgált vers jut. |
| `k3.kov.hatar` | - | 1/1/1 | - | A leggyakoribb elutasítási ok: „a Károli mélység-szava más szót fordít”. |
| `k3.forras.elem` | n=tobb | 0/1/2 | - | TSK-kereszthivatkozás: 99 |
| `k3.hatokor.elutasitott` | n=tobb | 1/1/1 | - | *A táblázat 32 elutasított vizsgált esetet tartalmaz (forrás: a vizsgált helyek… |
| `k3.kriterium` | - | 1/1/1 | - | *A kizárás mércéje a meghatározásnál olvasható: [Mi tartozik ide, és mi nem](#m… |
| `k3.okok.cim` | - | 1/1/1 | - | **Az elutasítás okai:** |
| `k3.okok.fejlec.ok` | - | 1/1/1 | - | Ok |
| `k3.okok.fejlec.vers` | - | 1/1/1 | - | Vers |
| `k3.okok.fejlec.leiras` | - | 1/1/1 | - | Mit jelent |
| `k3.okok.fejlec.pelda` | - | 1/1/1 | - | Példa |
| `k3.okok.peldak` | peldak=1 | 1/0/4 | - | Jób 42:8 |
| `k3.okok.peldak` | peldak=tobb | 3/10/6 | - | 1Móz 2:21, 3Móz 13:3 |
| `k3.okok.tobbi` | n=tobb,v=tobb,elemek=tobb | 0/1/1 | - | További 19 ok, összesen 124 vers: emberi átkozódás, nem a genezisi lánc folytat… |
| `k3.okok.tobbi.elem` | n=1 | 0/0/5 | - | eskü vagy tanúhívás (1) |
| `k3.okok.tobbi.elem` | n=tobb | 0/19/1 | - | emberi átkozódás, nem a genezisi lánc folytatása (10) |
| `k3.forras` | elemek=tobb | 1/1/1 | - | A kizárt versek közül a szavak keresése 98 verset és szerkesztői felvetés 2 ver… |
| `k3.kh_masutt` | n=tobb,elemek=1 | 0/1/0 | - | A kereszthivatkozások alapján vizsgált 99 eset (TSK-kereszthivatkozás: 99) a [6… |
| `k3.kh_masutt` | n=tobb,elemek=tobb | 0/0/1 | - | A kereszthivatkozások alapján vizsgált 61 eset (TSK-kereszthivatkozás: 19 és Ká… |
| `k3.csoport.cim` | n=tobb | 1/0/1 | - | **Szerkesztői felvetés** (2) |
| `k3.csoport.cim.vers` | n=tobb,v=tobb | 1/2/1 | - | **A szavak keresése** (30 eset, 98 vers) |
| `k3.hely.tartomany` | veg=tobb | 0/4/2 | - | 4Móz 5:18–19 |
| `k3.szo` | - | 0/79/26 | - | אֲדָמָה (adámá) |
| `k3.miert.szo` | szavak=1 | 0/70/20 | - | Szó keresése: אֲדָמָה (adámá) |
| `k3.miert.szocsalad` | szavak=1 | 0/8/0 | - | Szócsalád keresése: διαφθορά (diafthora) |
| `k3.miert.szopar` | szavak=tobb | 0/0/3 | - | Szópár keresése: קָרָא (kárá) + שֵׁם (sém) |
| `k3.miert.lanc` | - | 0/1/0 | - | Két vizsgált szó egy versben vagy szomszédos versekben |
| `k3.miert.frazis` | - | 0/0/1 | - | Kifejezés keresése a szavak sorrendje alapján, szótári és bibliai összevetéssel |
| `k3.miert.audit` | - | 0/15/0 | - | Motívum korábbi tanulmányának négyforrásos ellenőrzése |
| `k3.miert.tematikus` | - | 0/0/9 | - | Tematikus tanulmány felvetése |
| `k3.miert.naplo` | - | 4/0/0 | - | Korábbi kereszthivatkozás felülvizsgálata |
| `k3.miert.teljesseg` | - | 1/7/0 | - | Motívum szavainak teljes bibliai keresése |
| `k3.miert.teljesseg.halo` | halok=1 | 2/0/0 | - | A motívum szavainak teljes bibliai keresése (a Septuaginta többlete) |
| `k3.miert.teljesseg.csoport` | n=tobb | 0/8/0 | - | A motívum szavainak teljes bibliai keresése; (b) |
| `k3.miert.teljesseg.halo.csoport` | halok=1,n=tobb | 17/41/2 | - | (a) a közös ok alapján kizárt 6 versből itt csak az első szerepel |
| `k3.miert.teljesseg.halo.csoport` | halok=tobb,n=tobb | 0/0/6 | - | A motívum szavainak teljes bibliai keresése (a szótárak idézőhelyei, a Károli m… |
| `k3.jegyzet.szokereses` | szavak=1 | 0/1/0 | - | Forrás: szókeresés: שָׁחַת (sáchat) Hif'íl-alakok. |
| `k3.jegyzet.kereses` | strongok=1,korpuszok=1 | 0/1/1 | - | Forrás: keresés G2704; a STEPBible görög szövege (TAGNT). |
| `k3.jegyzet.lanc` | korpuszok=tobb | 0/1/0 | - | Forrás: két vizsgált szó keresése egy versben vagy a szomszédos versben; a STEP… |
| `k3.jegyzet.teljesseg_egyenkent` | - | 1/1/1 | - | Forrás: a motívum szavainak teljes bibliai keresése, egyenkénti döntés. |
| `k3.jegyzet.naplo` | - | 0/1/0 | - | Forrás: a motívum korábbi kereszthivatkozás-naplója. |
| `k3.indok.szerkesztoi_zaro` | - | 0/4/0 | - | a קוֹץ (kóc, tövis) szava áll bennük, de a negatív kritérium lexémalistáján áll… |
| `k3.forras.honnan.kereses` | n=tobb | 1/1/1 | - | a szavak keresése 98 verset |
| `k3.forras.honnan.szerkesztoi` | n=tobb | 1/1/1 | - | szerkesztői felvetés 2 verset |
| `k3.forras.honnan.tsk` | n=tobb | 0/1/1 | - | a Treasury of Scripture Knowledge kereszthivatkozásai 99 verset |
| `k3.forras.honnan.karoli` | n=tobb | 0/0/1 | - | a Károli-fordítás kereszthivatkozásai 42 verset |

### szakasz: Kolofon, (2 mondatfajta)

| kulcs | osztály | T/H/I | hibák | példa |
|---|---|---|---|---|
| `kolofon.forras.sajat` | n=tobb | 1/1/1 | - | A lexikon további belső munkatáblái (13 tábla, a fenti soroktól külön: a szótár… |
| `kolofon.modell.kiadatlan` | - | 1/0/0 | - | A kiadással együtt kerül ide |

## (a) A sablontábla kulcsai, amelyeket a három lap egyike sem hívott meg

- szakasz keret: `szamnev.3`, `szamnev.4`, `szamnev.5`, `szamnev.6`, `szamnev.7`, `szamnev.8`, `szamnev.9`, `szamnev.10`
- szakasz 2: `e2.lelet.csak_osz`, `e2.lelet.csak_usz`, `e2.kov.fokent_usz`, `e2.kov.csak_osz`, `e2.kov.csak_usz`, `e2.kov.bizonytalan`, `e2.kulcsszo.nincs_alak`, `e2.kulcsszo.csak_alak`, `e2.alak`, `e2.jelentes.hivatkozas`, `e2.jelentes.idezet`, `e2.jelentes.formula`, `e2.strong.nincs_lanc`, `e2.ubs.glossza.var`, `e2.ubs.nincs_g_token`, `e2.ubs.nincs_hozzarendeles`, `e2.ubs.nincs_hozzarendeles.token`, `e2.ubs.tematikus`, `e2.ubs.hivatkozas`, `e2.ubs.idezet`, `e2.ubs.formula`, `e2.dbh.nincs_h_token`, `e2.dbh.nincs_a_tablaban`, `e2.dbh.nincs_hivatkozas`, `e2.dbh.nincs_hivatkozas.okkal`, `e2.dbh.egyik_sem.okkal`, `e2.dbh.egyik_sem.ok_nelkul`, `e2.dbh.ok.nincs_megfeleltetes`, `e2.dbh.ok.nem_egy_vers`, `e2.dbh.ok.nincs_hivatkozas`, `e2.jelentes.szocikk_egesze`, `e2.jelentes.szocikk_egesze.ures`, `e2.jelentes.szocikk_egesze.cella.ures`, `e2.jelentes.nincs_cimke`, `e2.igazolas.gorog`, `e2.igazolas.nincs`, `e2.igazolas.nem_alkalmazhato`, `e2.jegyzet.csak_jelentes`, `e2.jegyzet.mondatok`, `e2.jegyzet.tematikus`, `e2.jegyzet.hivatkozas`, `e2.jegyzet.idezet`, `e2.jegyzet.formula`, `e2.jegyzet.tematikus_sajat.gorog.kiejtes_nelkul`, `e2.jegyzet.tematikus_sajat.heber`, `e2.jegyzet.tematikus_sajat.heber.kiejtes_nelkul`, `e2.jegyzet.hivatkozas_sajat.gorog`, `e2.jegyzet.hivatkozas_sajat.gorog.kiejtes_nelkul`, `e2.jegyzet.hivatkozas_sajat.heber`, `e2.jegyzet.hivatkozas_sajat.heber.kiejtes_nelkul`, `e2.jegyzet.idezet_sajat.gorog`, `e2.jegyzet.idezet_sajat.gorog.kiejtes_nelkul`, `e2.jegyzet.idezet_sajat.heber`, `e2.jegyzet.idezet_sajat.heber.kiejtes_nelkul`, `e2.jegyzet.formula_sajat.gorog`, `e2.jegyzet.formula_sajat.gorog.kiejtes_nelkul`, `e2.jegyzet.formula_sajat.heber`, `e2.jegyzet.formula_sajat.heber.kiejtes_nelkul`, `e2.jm.nincs_lekepezve`, `e2.jm.nem_azonosithato`, `e2.jm.thayer_pelda`, `e2.jm.thayer_nem_idezi`, `e2.jel.szocikkel`, `e2.jel.szocikk_sorszam`, `e2.jm.ketes.illesztes`, `e2.dbh.ok.nincs_hivatkozas.azonos`, `e2.ures_jel.ubs`, `e2.jegyzet.minden_szonal`
- szakasz 2.1: `e21.nincs_vers`
- szakasz melleklet: `kz.forras`
- szakasz 1: `d11.targy.szavak_nelkul`, `d12.szo.kiejtes_nelkul`, `d13.nyitva.nev`, `d14.nev.hivatkozas`, `d14.nev.idezet`, `d14.nev.formula`, `d14.egy.osz`, `d14.hely.magyarazat_nelkul`, `d15.nincs`
- szakasz fej: `fej.motivum.megh`, `fej.motivum.azon`, `fej.motivum.cim`
- szakasz 4: `s4.forditasra_var`, `s4.felulvizsgalat`, `s4.szonezet`, `cim.szocikkek.nyelv.gorog.ures`, `cim.szocikkek.nyelv.heber.ures`, `s4.nyelv.gorog.ures`, `s4.nyelv.heber.ures`, `s4.nyelv.gorog.ures.megjegyzes`, `s4.nyelv.heber.ures.megjegyzes`, `s4.szo.nevelovel.kiejtes_nelkul`, `s4.szo.nevelovel.nagy.kiejtes_nelkul`
- szakasz 4 Áttekintés: `s4.att.labjegyzet.hiany`
- szakasz 4.1: `s4.jelentes.nincs`
- szakasz 4.3: `s4.p3.cim.var`, `s4.p3.cim.felulvizsgalat`, `s4.p3.nincs`, `s4.p3.twot.nincs`
- szakasz 4.4: `s4.p4.sor.nincs`, `s4.p4.elemzetlen`
- szakasz 4.9: `s4.p9.bevezeto.ures`, `s4.p9.kivetel`, `s4.p9.lelet.mind.heber`, `s4.p9.lelet.mind.gorog`, `s4.p9.lelet.vegyes.heber`, `s4.p9.lelet.vegyes.gorog`, `s4.p9.lelet.egyik_sem.heber`, `s4.p9.lelet.egyik_sem.gorog`, `s4.p9.kovetkeztetessel`, `s4.p9.kov.fele`, `s4.p9.kov.keves`, `s4.p9.sor.nincs.heber`, `s4.p9.sor.nincs.gorog`
- szakasz 4.7: `s4.p7.zaro.mind`, `s4.p7.tabla_cim.gorog.csak_strong`, `s4.p7.tabla_cim.heber.csak_strong`
- szakasz 4.13: `s4.p13.lelet.nincs`, `s4.p13.kov.allando.egy`, `s4.p13.kov.valtozo.tobb`
- szakasz 4.14: `s4.p14.nincs_kulcsszo`, `s4.p14.rejtett.nincs`, `s4.p14.hamis.nincs`, `s4.p14.kov.megbizhato`, `s4.p14.kov`
- szakasz 4.8: `s4.p8.gorog.szulo`, `s4.p8.gorog.szulok`, `s4.p8.heber.sor.ures`, `s4.p8.heber.nincs_fej`, `s4.p8.rokon.megj.biz_romlott`, `s4.p8.rokon.megj.iras_romlott`, `s4.p8.rokon.megj.iras_biz_romlott`, `s4.p8.rokon.nincs_sor`, `s4.p8.rokon.nincs_kinyeres`, `s4.p8.rokon.nem_talalhato`, `s4.p8.rokon.nincs_adat`, `s4.p8.eredet.thayer.nincs_szocikk`, `s4.p8.eredet.lsj.nincs_szocikk`
- szakasz 4.2: `s4.p2.szocikk.tovabbi`, `s4.p2.olv.tagolatlan.felkover.ures`, `s4.p2.olv.tagolatlan.sima.ures`, `s4.p2.helyein.ures`, `s4.p2.helyein.pont_nelkul`, `s4.p2.pont.jel`, `s4.p2.pont.tagolatlan.ures`, `s4.p2.pont.csak_alakkent`, `s4.p2.app.fejcim.ures.arami`, `s4.p2.app.hiv.nincs`, `s4.p2.app.summary.tobb.ures`, `s4.p2.jel.abbr.jahve_cimszo`, `s4.p2.jel.karoli.vers`, `s4.p2.jel.felulvizsgalat`, `s4.p2.szocikk.4`, `s4.p2.szocikk.5`, `s4.p2.szocikk.6`, `s4.p2.bizonytalan.sigla_kozel`, `s4.p2.bizonytalan.tobbertelmu`, `s4.p2.bizonytalan.ismeretlen_alak`, `s4.p2.bizonytalan.nincs_elozmeny`, `s4.p2.bizonytalan.orokles_hibas`, `s4.p2.bizonytalan.forras_hiba`, `s4.p2.bizonytalan.atkulcsolt_bizonytalan`, `s4.p2.olv.fej_eleje.felkover`, `s4.p2.olv.fej_eleje.sima`, `s4.p2.olv.sor.forditasra_var`, `s4.p2.pont.fej_eleje`, `s4.p2.ubs.nincs`
- szakasz 5: `s5.hid.par.ures`, `s5.hid.nincs_par.mind`, `s5.hid.nincs_gorog`, `s5.hid.nincs_gorog.tobbi`, `s5.hid.nincs_gorog.sajat`, `s5.hid.nincs_gorog.minusz`, `s5.hid.nincs_gorog.egyeb`, `s5.hid.nincs_gorog.egyik_sem`, `s5.jelzo.reszleges`, `s5.jelzo.gyenge`, `s5.osszesites.fuggoben`, `s5.osszesites.szamozas`, `s5.osszesites.esetek.csak`
- szakasz 4.6: `s4.p6.rovid.ures`, `s4.p6.gorog`, `s4.p6.gorog.egy`, `s4.p6.gorog.csalad_nelkul`, `s4.p6.gorog.egy.csalad_nelkul`, `s4.p6.szo.nincs_par.ures`, `s4.p6.szo.ures`, `s4.p6.tars.ures`
- szakasz 6: `s6.olvasoi.nincs`, `s6.ures`
- szakasz 6 Minősítés: `s6.min.resz.fele`, `s6.min.fok.eros`, `s6.min.olvasoi.nincs`, `s6.min.parok.nincs`, `s6.min.osszegzes.beepitve`, `s6.min.osszegzes.nyitva`, `s6.min.dontes.beepitve`, `s6.min.dontes.nyitva`, `s6.min.jeloltek.nincs`, `s6.miert.tsk.alacsony`, `s6.strong.glossza_nelkul`
- szakasz 7 Alátámasztás: `s7.alat.nincs_indoklas`
- szakasz 7: `s7.olvasoi.ures`, `s7.lelet.alacsony`, `s7.lelet.mind_magas`, `s7.szerk.lanc`, `s7.szerk.tulnyomo`, `s7.szerk.tobbfele`, `s7.biz.szinte_mind`, `s7.biz.fele`, `s7.biz.keves`, `s7.ures`
- szakasz 8: `s8.olvasoi.nincs`, `s8.olvasoi.nincs.nyitott`, `s8.lelet`, `s8.tipus.tobb`, `s8.nincs`
- szakasz 9: `s9.szo.nev.alak`, `s9.szo.nev.strong`, `s9.osz.bevezeto`, `s9.osz.szopar.kovet`, `s9.nev.vulgata`, `s9.nev.lxx`, `s9.nev.septuaginta`, `s9.nev.nagy.targum`, `s9.nev.nagy.vulgata`, `s9.nev.nagy.lxx`, `s9.nev.nagy.tv`, `s9.szo.kiejtes_nelkul`, `s9.hiany.nincs_kinyeres`, `s9.lxx.nincs`, `s9.lxx.mas`, `s9.lxx.nincs_szo`, `s9.lxx.hianyzo.egy`, `s9.lxx.hianyzo`, `s9.lxx.gyakori.szocsalad`, `s9.lxx.ritka`, `s9.utalas`, `s9.egy.szoval`, `s9.egy.szocsaladdal`, `s9.egy.szazalek`, `s9.egy.forras`, `s9.egy.nem_merheto`, `s9.egy.szokasos`, `s9.egy.ritka`, `s9.egy.gyakori`, `s9.betoldas.hely.teljes`, `s9.betoldas.cella.kiejtes_nelkul`, `s9.usz.bevezeto`, `s9.usz.bevezeto.szo_nelkul`, `s9.usz.valt`, `s9.usz.lxx.nincs`, `s9.usz.lxx.nincs.szopar`, `s9.usz.mit.egyezo.szopar`, `s9.usz.mit.csak_usz`, `s9.tanu.nincs`, `s9.osz.bevezeto.egy.egyverses`, `s9.osz.meres.resz`, `s9.osz.meres.sem`, `s9.usz.bevezeto.egy.elter`
- szakasz 12: `irod.szakirodalom.url`
- szakasz Kolofon: `kolofon.szerzoseg.generalt`, `kolofon.szerzoseg.kezi`, `kolofon.jovahagyas.friss`, `kolofon.hogyan.kiadatlan`, `kolofon.mezo.sablon_verzio`, `kolofon.mezo.generalva`, `kolofon.ertek.datum`, `kolofon.ures`, `kolofon.nincs_rogzitve`, `kolofon.datum.tartomany.hosszu`, `kolofon.lektor.datum_nelkul`
- szakasz 3: `k3.olvasoi.ures`, `k3.ures`, `k3.kov.tobb`, `k3.hatokor`, `k3.okok.nincs`, `k3.nyitott`, `k3.szo.kiejtes_nelkul`, `k3.szo.szotar_nelkul`, `k3.miert.szo_tsk`, `k3.miert.motivumkozi`, `k3.miert.kornyezet`, `k3.miert.szotar`, `k3.miert.tanulmany`, `k3.miert.rokon`, `k3.miert.rokon.csoport`, `k3.miert.szakasz`, `k3.miert.gepi`, `k3.miert.visszakereses`, `k3.indok.osszesito`, `k3.kozos_indok`

## (b) Meghívott, de egyik lapra sem került kulcsok

Nem szövegként állnak (horgony vagy proveniencia-célú): nem hiányoznak.

(nincs ilyen kulcs)

Nincs a lapon (valódi hiány):

- `s9.osz.forditas.targum` (szakasz 9) — hívó: megjelenites/md/hatastortenet:_egy_meres.<locals>.<genexpr>; hívás: 1
- `s9.osz.forditas.vulgata` (szakasz 9) — hívó: megjelenites/md/hatastortenet:_egy_meres.<locals>.<genexpr>; hívás: 1
- `s9.osz.forditas.septuaginta` (szakasz 9) — hívó: megjelenites/md/hatastortenet:_egy_meres.<locals>.<genexpr>; hívás: 1

## (c) Szám- vagy listaparaméteres kulcsok, amelyeknek egy osztálya egyik lapon sem fordult elő

Az osztályok: `0`, `1`, `tobb`. Ezek a nulla-, egy- és többelemes változat **jelöltjei** a Z20-hoz; nem mind lehetséges (egy paraméter eleve lehet csak többelemes, vagy a nullaelemes eset a kulcsot nem hívja meg): a lehetőségről a Z20 dönt.

| kulcs | szakasz | paraméter | látott | hiányzó |
|---|---|---|---|---|
| `tartalom.hatokor` | Tartalomjegyzék | n | tobb | 0, 1 |
| `cim.szamozott` | keret | sorszam | 1, tobb | 0 |
| `jm.t10` | Jelmagyarázat | hatas | tobb | 0, 1 |
| `jm.t15` | Jelmagyarázat | szotarak | tobb | 0, 1 |
| `jm.szotari_pontok` | Jelmagyarázat | szavankenti | tobb | 0, 1 |
| `jm.szotari_pontok` | Jelmagyarázat | kozos | tobb | 0, 1 |
| `d1.bevezeto` | 1 | osszes | tobb | 0, 1 |
| `d1.bevezeto` | 1 | bent | tobb | 0, 1 |
| `cim.alpont` | keret | szakasz | 1, tobb | 0 |
| `cim.alpont` | keret | alpont | 1, tobb | 0 |
| `d11.targy` | 1 | elemek | tobb | 0, 1 |
| `d11.targy` | 1 | szakasz | 1 | 0, tobb |
| `d11.targy` | 1 | forrasok | tobb | 0, 1 |
| `d11.targy` | 1 | kiesett | tobb | 0, 1 |
| `d11.targy` | 1 | maradt | tobb | 0, 1 |
| `d11.elem.heber` | 1 | n | 1, tobb | 0 |
| `d11.elem.gorog` | 1 | n | 1, tobb | 0 |
| `d12.szavak` | 1 | szavak | tobb | 0, 1 |
| `d1.szam` | 1 | n | tobb | 0, 1 |
| `d1.szam.kiemelt` | 1 | n | tobb | 0, 1 |
| `d13.osszes.miert` | 1 | szakasz | 1 | 0, tobb |
| `d13.osszes.miert` | 1 | alpont | tobb | 0, 1 |
| `d13.csoport.miert` | 1 | okok | tobb | 0, 1 |
| `d13.egyen.miert` | 1 | okok | tobb | 0, 1 |
| `d13.bent.miert` | 1 | helyek | tobb | 0, 1 |
| `d13.ok.blokk` | 1 | torzs | 1, tobb | 0 |
| `d13.ok.fej.csoport` | 1 | n | 1, tobb | 0 |
| `d13.peldak` | 1 | peldak | 1, tobb | 0 |
| `d13.melleklet.mind` | 1 | n | tobb | 0, 1 |
| `d13.ok.fej` | 1 | n | tobb | 0, 1 |
| `d13.ok.fej` | 1 | cs | 1, tobb | 0 |
| `d13.ok.fej` | 1 | e | tobb | 0, 1 |
| `d13.egyen.torzs` | 1 | versek | 1, tobb | 0 |
| `d13.ok.fej.egyen` | 1 | n | 1, tobb | 0 |
| `d14.blokk` | 1 | n | 1, tobb | 0 |
| `d14.blokk` | 1 | helyek | 1, tobb | 0 |
| `d14.nev.szavak` | 1 | szavak | 1, tobb | 0 |
| `d14.bontas` | 1 | n | tobb | 0, 1 |
| `d14.bontas` | 1 | reszek | tobb | 0, 1 |
| `d14.resz.gen` | 1 | n | 1, tobb | 0 |
| `d14.resz.osz` | 1 | n | 1, tobb | 0 |
| `d14.bontas.egy` | 1 | n | tobb | 0, 1 |
| `d15.hataresetek` | 1 | helyek | tobb | 0, 1 |
| `d15.kifejtes` | 1 | e_szam | tobb | 0, 1 |
| `d15.kifejtes` | 1 | m_szam | tobb | 0, 1 |
| `e2.osszegzo` | 2 | mondatok | tobb | 0, 1 |
| `e2.lelet.ket_szovetseg` | 2 | n | tobb | 0, 1 |
| `e2.lelet.ket_szovetseg` | 2 | konyvek | tobb | 0, 1 |
| `e2.lelet.ket_szovetseg` | 2 | osz | tobb | 0, 1 |
| `e2.lelet.ket_szovetseg` | 2 | usz | tobb | 0, 1 |
| `e2.megb.vegyes` | 2 | magas | tobb | 0, 1 |
| `e2.megb.vegyes` | 2 | tobbi | tobb | 0, 1 |
| `e2.hatokor` | 2 | n | tobb | 0, 1 |
| `e2.hatokor` | 2 | szakasz | tobb | 0, 1 |
| `e2.hatokor` | 2 | alpont | 1 | 0, tobb |
| `e2.kulcsszo` | 2 | alakok | 1, tobb | 0 |
| `e2.pardes` | 2 | szintek | 1, tobb | 0 |
| `e2.strong` | 2 | strongok | 1, tobb | 0 |
| `e2.ubs.lista` | 2 | elemek | 1, tobb | 0 |
| `e2.dbh.egyik_sem` | 2 | elemek | 1 | 0, tobb |
| `k3.olvasoi` | 3 | reszek | tobb | 0, 1 |
| `k3.olv.hivatkozas` | 3 | szakasz | 1 | 0, tobb |
| `k3.olv.hivatkozas` | 3 | alpont | tobb | 0, 1 |
| `k3.hatokor.elutasitott` | 3 | n | tobb | 0, 1 |
| `szam` | keret | n | 1, tobb | 0 |
| `k3.okok.peldak` | 3 | peldak | 1, tobb | 0 |
| `k3.forras` | 3 | elemek | tobb | 0, 1 |
| `k3.forras.honnan.kereses` | 3 | n | tobb | 0, 1 |
| `k3.forras.honnan.szerkesztoi` | 3 | n | tobb | 0, 1 |
| `k3.csoport.cim.vers` | 3 | n | tobb | 0, 1 |
| `k3.csoport.cim.vers` | 3 | v | tobb | 0, 1 |
| `k3.miert.teljesseg.halo.csoport` | 3 | halok | 1, tobb | 0 |
| `k3.miert.teljesseg.halo.csoport` | 3 | n | tobb | 0, 1 |
| `s6.indok` | 6 Minősítés | darabok | 1, tobb | 0 |
| `k3.miert.teljesseg.halo` | 3 | halok | 1 | 0, tobb |
| `k3.csoport.cim` | 3 | n | tobb | 0, 1 |
| `s4.bevezeto` | 4 | darabok | tobb | 0, 1 |
| `s4.bevezeto` | 4 | listak | tobb | 0, 1 |
| `s4.bevezeto` | 4 | szakasz | tobb | 0, 1 |
| `s4.bevezeto` | 4 | pont | tobb | 0, 1 |
| `s4.bevezeto` | 4 | foszotarak | tobb | 0, 1 |
| `s4.bevezeto.darab.heber` | 4 | n | 1, tobb | 0 |
| `s4.bevezeto.darab.gorog` | 4 | n | 1, tobb | 0 |
| `s4.bevezeto.lista.heber` | 4 | szavak | 1, tobb | 0 |
| `s4.bevezeto.lista.gorog` | 4 | szavak | 1, tobb | 0 |
| `s4.hatokor` | 4 | n | tobb | 0, 1 |
| `s4.att.bevezeto` | 4 Áttekintés | n | tobb | 0, 1 |
| `s4.att.bevezeto` | 4 Áttekintés | szakasz | tobb | 0, 1 |
| `s4.att.bevezeto` | 4 Áttekintés | elso | 1 | 0, tobb |
| `s4.att.bevezeto` | 4 Áttekintés | utolso | tobb | 0, 1 |
| `s4.att.tars` | 4 Áttekintés | n | tobb | 0, 1 |
| `s4.szam` | 4 | n | 1, tobb | 0 |
| `s4.att.tars.heberul` | 4 Áttekintés | n | tobb | 0, 1 |
| `s4.att.labjegyzet` | 4 Áttekintés | szakasz | tobb | 0, 1 |
| `s4.att.labjegyzet` | 4 Áttekintés | pont | tobb | 0, 1 |
| `s4.att.labjegyzet` | 4 Áttekintés | hat | tobb | 0, 1 |
| `s4.nyelv.gorog` | 4 | szavak | 1, tobb | 0 |
| `s4.nyelv.gorog` | 4 | szakasz | tobb | 0, 1 |
| `s4.nyelv.gorog` | 4 | elso | 1 | 0, tobb |
| `s4.nyelv.gorog` | 4 | utolso | tobb | 0, 1 |
| `s4.p2.helyein` | 4.2 | csoportok | 1, tobb | 0 |
| `s4.p2.helyein.csoport` | 4.2 | nevek | 1, tobb | 0 |
| `lista.vesszo` | keret | elemek | 1, tobb | 0 |
| `s4.p2.ubs` | 4.2 | elemek | 1, tobb | 0 |
| `s4.p3.sor` | 4.3 | reszek | 1, tobb | 0 |
| `s4.p4.sor` | 4.4 | domenek | 1, tobb | 0 |
| `s4.mondatok` | 4 | mondatok | tobb | 0, 1 |
| `s4.p7.pontos.gorog.egy` | 4.7 | szavak | 1 | 0, tobb |
| `s4.p7.pontos.gorog.egy` | 4.7 | megfelelok | 1 | 0, tobb |
| `s4.p7.pontos.gorog.egy` | 4.7 | helyek | tobb | 0, 1 |
| `s4.p7.tabla_cim.gorog` | 4.7 | n | tobb | 0, 1 |
| `s4.p8.eredet.sor` | 4.8 | reszek | tobb | 0, 1 |
| `s4.p9.mutato` | 4.9 | szam | tobb | 0, 1 |
| `s4.p9.sor.gorog` | 4.9 | n | 1, tobb | 0 |
| `s4.p9.sor.gorog` | 4.9 | reszek | 1, tobb | 0 |
| `s4.p9.egy` | 4.9 | n | 1, tobb | 0 |
| `s4.p9.tobb` | 4.9 | n | 1, tobb | 0 |
| `s4.nyelv.heber` | 4 | szavak | 1, tobb | 0 |
| `s4.nyelv.heber` | 4 | szakasz | tobb | 0, 1 |
| `s4.nyelv.heber` | 4 | elso | 1 | 0, tobb |
| `s4.nyelv.heber` | 4 | utolso | tobb | 0, 1 |
| `s4.p2.pont.bizonytalan` | 4.2 | okok | 1 | 0, tobb |
| `s4.p2.jel.karoli.konyv` | 4.2 | fej | tobb | 0, 1 |
| `s4.p2.jel.karoli.konyv` | 4.2 | vers | tobb | 0, 1 |
| `s4.p2.jel.karoli.konyv` | 4.2 | efej | tobb | 0, 1 |
| `s4.p2.jel.karoli.konyv` | 4.2 | evers | tobb | 0, 1 |
| `s4.p3.twot.csak` | 4.3 | szamok | 1 | 0, tobb |
| `s4.p6.rovid` | 4.6 | nevek | 1, tobb | 0 |
| `s4.p6.tars` | 4.6 | n | tobb | 0, 1 |
| `s4.p6.tars` | 4.6 | p | tobb | 0, 1 |
| `s4.p6.tars` | 4.6 | tarsak | tobb | 0, 1 |
| `s4.p6.tars.elem` | 4.6 | n | 1, tobb | 0 |
| `s4.p7.pontos.heber.egy` | 4.7 | szavak | 1 | 0, tobb |
| `s4.p7.pontos.heber.egy` | 4.7 | megfelelok | 1 | 0, tobb |
| `s4.p7.pontos.heber.egy` | 4.7 | helyek | tobb | 0, 1 |
| `s4.p7.tabla_cim.heber` | 4.7 | n | 1, tobb | 0 |
| `s4.p9.sor.heber` | 4.9 | n | 1, tobb | 0 |
| `s4.p9.sor.heber` | 4.9 | reszek | 1, tobb | 0 |
| `s4.p9.nincs` | 4.9 | n | tobb | 0, 1 |
| `s4.p12.bevezeto` | 4.12 | n | tobb | 0, 1 |
| `s4.p12.hatokor` | 4.12 | minimum | tobb | 0, 1 |
| `s4.p12.hatokor` | 4.12 | szazalek | 1 | 0, tobb |
| `s4.p12.hatokor` | 4.12 | jelolt | tobb | 0, 1 |
| `s4.p12.hatokor` | 4.12 | n | tobb | 0, 1 |
| `s4.p12.tema` | 4.12 | mv | tobb | 0, 1 |
| `s4.p12.tema` | 4.12 | tv | tobb | 0, 1 |
| `s4.p12.tema` | 4.12 | szazalek | tobb | 0, 1 |
| `s4.p12.tema` | 4.12 | versek | tobb | 0, 1 |
| `s4.p12.altetel` | 4.12 | versek | 1, tobb | 0 |
| `s4.forrassor` | 4 | forrasok | tobb | 0, 1 |
| `res.forras` | rések | nevek | 1, tobb | 0 |
| `s5.hid` | 5 | mondatok | tobb | 0, 1 |
| `s5.hid.n` | 5 | n | tobb | 0, 1 |
| `s5.hid.par` | 5 | nevek | 1, tobb | 0 |
| `s5.hid.par` | 5 | n | tobb | 0, 1 |
| `s5.hid.par` | 5 | reszek | tobb | 0, 1 |
| `s5.hid.egyezo` | 5 | n | tobb | 0, 1 |
| `s5.hid.eltero` | 5 | n | 1, tobb | 0 |
| `s5.lxx` | 5 | fej | 1, tobb | 0 |
| `s5.lxx` | 5 | vers | 1, tobb | 0 |
| `s5.lxx.elter` | 5 | fej | tobb | 0, 1 |
| `s5.lxx.elter` | 5 | vers | 1, tobb | 0 |
| `s5.magyarazat` | 5 | szakasz | tobb | 0, 1 |
| `s5.osszesites` | 5 | mondatok | 1, tobb | 0 |
| `s5.osszesites.esetek` | 5 | elemek | tobb | 0, 1 |
| `s5.osszesites.eset.egyezo` | 5 | n | tobb | 0, 1 |
| `s5.osszesites.eset.eltero` | 5 | n | 1, tobb | 0 |
| `s6.olvasoi` | 6 | n | tobb | 0, 1 |
| `s6.olvasoi` | 6 | talalt | tobb | 0, 1 |
| `s6.olvasoi` | 6 | osszes | tobb | 0, 1 |
| `s6.olvasoi` | 6 | szazalek | tobb | 0, 1 |
| `s6.hatokor.keret` | 6 | mondatok | tobb | 0, 1 |
| `s6.hatokor` | 6 | n | tobb | 0, 1 |
| `s6.hatokor` | 6 | kuszob | tobb | 0, 1 |
| `s6.hatokor` | 6 | talalt | tobb | 0, 1 |
| `s6.hatokor` | 6 | osszes | tobb | 0, 1 |
| `s6.hatokor.tobb_vers` | 6 | n | 1, tobb | 0 |
| `s6.hatokor.tobb_vers` | 6 | helyek | 1, tobb | 0 |
| `s6.hatokor.kihagyott` | 6 | n | tobb | 0, 1 |
| `s6.hatokor.kihagyott` | 6 | db | tobb | 0, 1 |
| `s6.hatokor.kihagyott` | 6 | helyek | tobb | 0, 1 |
| `s6.utalas.tsk` | 6 | n | tobb | 0, 1 |
| `s6.min.lelet.bol` | 6 Minősítés | osszes | tobb | 0, 1 |
| `s6.min.lelet.bol` | 6 Minősítés | parok | tobb | 0, 1 |
| `s6.min.lelet.bol` | 6 Minősítés | erintett | tobb | 0, 1 |
| `s6.min.lelet.bol` | 6 Minősítés | n | tobb | 0, 1 |
| `s6.min.resz` | 6 Minősítés | p | tobb | 0, 1 |
| `s6.min.bevezeto` | 6 Minősítés | kuszob | tobb | 0, 1 |
| `s6.min.parok` | 6 Minősítés | n | tobb | 0, 1 |
| `s6.min.osszegzes` | 6 Minősítés | n | tobb | 0, 1 |
| `s6.min.osszegzes` | 6 Minősítés | dontesek | 1 | 0, tobb |
| `s6.min.osszegzes.elutasitva` | 6 Minősítés | n | tobb | 0, 1 |
| `s7.olvasoi.ures.kereszthiv` | 7 | szakasz | tobb | 0, 1 |
| `s8.lelet.nyitott` | 8 | n | 1, tobb | 0 |
| `s8.lelet.nyitott` | 8 | m | 1, tobb | 0 |
| `s8.lelet.nyitott` | 8 | motivumok | 1, tobb | 0 |
| `s8.lelet.nyitott` | 8 | nyitott | 1, tobb | 0 |
| `s8.motivum_db` | 8 | n | 1, tobb | 0 |
| `s8.nyitott` | 8 | n | 1, tobb | 0 |
| `s8.nyitott` | 8 | elemek | 1, tobb | 0 |
| `s8.nyitott.elem` | 8 | n | 1 | 0, tobb |
| `s9.osz.bevezeto.egy` | 9 | d | 1 | 0, tobb |
| `s9.osz.bevezeto.egy` | 9 | p | tobb | 0, 1 |
| `s9.osz.bevezeto.egy` | 9 | elso | 1 | 0, tobb |
| `s9.osz.bevezeto.egy` | 9 | utolso | tobb | 0, 1 |
| `s9.osz.bevezeto.egy` | 9 | e | tobb | 0, 1 |
| `s9.versek.rovid` | 9 | versek | 1, tobb | 0 |
| `s9.cella.teljes` | 9 | szavak | 1, tobb | 0 |
| `s9.cella.teljes` | 9 | n | 1, tobb | 0 |
| `s9.cella.teljes` | 9 | nn | 1, tobb | 0 |
| `s9.mit` | 9 | mondatok | 1 | 0, tobb |
| `s9.lxx.szokasos` | 9 | nn | tobb | 0, 1 |
| `s9.lxx.szokasos` | 9 | x | tobb | 0, 1 |
| `s9.lxx.szokasos` | 9 | p | tobb | 0, 1 |
| `s9.osz.lab` | 9 | sz | tobb | 0, 1 |
| `s9.osz.lab` | 9 | r | tobb | 0, 1 |
| `s9.szakasz_link` | 9 | sz | tobb | 0, 1 |
| `s9.usz.szavak` | 9 | szavak | 1, tobb | 0 |
| `s9.versek` | 9 | versek | 1, tobb | 0 |
| `s9.usz.vulg` | 9 | versek | tobb | 0, 1 |
| `s9.usz.vulg` | 9 | n | tobb | 0, 1 |
| `s9.usz.vulg` | 9 | nn | tobb | 0, 1 |
| `s9.usz.vulg.vers` | 9 | alakok | 1, tobb | 0 |
| `s9.usz.lxx` | 9 | versek | tobb | 0, 1 |
| `s9.usz.lxx` | 9 | lemmak | 1, tobb | 0 |
| `s9.usz.mit.egyezo` | 9 | db | tobb | 0, 1 |
| `s9.tanu.bevezeto.kozepkori` | 9 | hagyomanyok | tobb | 0, 1 |
| `s9.tanu.db` | 9 | h | tobb | 0, 1 |
| `s9.tanu.db` | 9 | n | tobb | 0, 1 |
| `s9.tanu.helyek` | 9 | helyek | 1, tobb | 0 |
| `s9.tanu.mit.targyalt` | 9 | helyek | 1, tobb | 0 |
| `res.szakirodalom` | 10 | ev | tobb | 0, 1 |
| `res.szakirodalom` | 10 | szakasz | tobb | 0, 1 |
| `irod.szakirodalom.doi` | 12 | ev | tobb | 0, 1 |
| `kolofon.szerzoseg.kiadatlan` | Kolofon | resek | tobb | 0, 1 |
| `kolofon.hatokor` | Kolofon | mondatok | 1, tobb | 0 |
| `kolofon.lista` | Kolofon | elemek | 1, tobb | 0 |
| `kolofon.forras.sajat` | Kolofon, | n | tobb | 0, 1 |
| `kz.bevezeto` | melleklet | bent | tobb | 0, 1 |
| `kz.bevezeto` | melleklet | kizart | tobb | 0, 1 |
| `kz.osszeadas` | melleklet | csoport | tobb | 0, 1 |
| `kz.osszeadas` | melleklet | egyen | tobb | 0, 1 |
| `kz.osszeadas` | melleklet | kizart | tobb | 0, 1 |
| `kz.ok_cim` | melleklet | n | 1, tobb | 0 |
| `kz.lista_cim` | melleklet | n | tobb | 0, 1 |
| `kz.konyv_sor` | melleklet | db | 1, tobb | 0 |
| `kz.konyv_sor` | melleklet | versek | 1, tobb | 0 |
| `kz.forrassorok.bevezeto` | melleklet | szakasz | 1 | 0, tobb |
| `kz.forrassorok.bevezeto` | melleklet | alpont | tobb | 0, 1 |
| `kz.forrassorok.kereses` | melleklet | n | tobb | 0, 1 |
| `d11.elem.szopar` | 1 | n | 1, tobb | 0 |
| `d14.resz.usz` | 1 | n | 1 | 0, tobb |
| `d14.nev.szopar` | 1 | reszek | tobb | 0, 1 |
| `e2.kov.sulypont` | 2 | db | tobb | 0, 1 |
| `k3.kov.atlag` | 3 | x | tobb | 0, 1 |
| `k3.okok.tobbi` | 3 | n | tobb | 0, 1 |
| `k3.okok.tobbi` | 3 | v | tobb | 0, 1 |
| `k3.okok.tobbi` | 3 | elemek | tobb | 0, 1 |
| `k3.okok.tobbi.elem` | 3 | n | 1, tobb | 0 |
| `k3.forras.honnan.tsk` | 3 | n | tobb | 0, 1 |
| `k3.kh_masutt` | 3 | n | tobb | 0, 1 |
| `k3.kh_masutt` | 3 | elemek | 1, tobb | 0 |
| `k3.forras.elem` | 3 | n | tobb | 0, 1 |
| `k3.miert.szo` | 3 | szavak | 1 | 0, tobb |
| `k3.miert.teljesseg.csoport` | 3 | n | tobb | 0, 1 |
| `k3.hely.tartomany` | 3 | veg | tobb | 0, 1 |
| `k3.miert.szocsalad` | 3 | szavak | 1 | 0, tobb |
| `k3.jegyzet.szokereses` | 3 | szavak | 1 | 0, tobb |
| `k3.jegyzet.lanc` | 3 | korpuszok | tobb | 0, 1 |
| `k3.jegyzet.kereses` | 3 | strongok | 1 | 0, tobb |
| `k3.jegyzet.kereses` | 3 | korpuszok | 1 | 0, tobb |
| `cim.szocikkek.nyelv.gorog` | 4 | szavak | tobb | 0, 1 |
| `s4.p2.app.summary.tobb` | 4.2 | n | tobb | 0, 1 |
| `s4.p2.app.summary.tobb` | 4.2 | glosszak | tobb | 0, 1 |
| `s4.p7.pontos.gorog` | 4.7 | szavak | tobb | 0, 1 |
| `s4.p7.pontos.gorog` | 4.7 | megfelelok | 1 | 0, tobb |
| `s4.p7.pontos.gorog` | 4.7 | helyek | tobb | 0, 1 |
| `s4.p7.strongok` | 4.7 | strongok | tobb | 0, 1 |
| `s4.p7.jelentesek` | 4.7 | elemek | tobb | 0, 1 |
| `cim.szocikkek.nyelv.heber` | 4 | szavak | tobb | 0, 1 |
| `s4.p2.jel.karoli.fejezet` | 4.2 | fej | tobb | 0, 1 |
| `s4.p2.jel.karoli.fejezet` | 4.2 | vers | tobb | 0, 1 |
| `s4.p2.jel.karoli.fejezet` | 4.2 | efej | tobb | 0, 1 |
| `s4.p2.jel.karoli.fejezet` | 4.2 | evers | tobb | 0, 1 |
| `s4.p2.app.hiv` | 4.2 | n | tobb | 0, 1 |
| `s4.p2.app.megjegyzes` | 4.2 | reszek | 1 | 0, tobb |
| `s4.p2.app.tartomany` | 4.2 | veg | tobb | 0, 1 |
| `s4.p2.app.fejcim.ures` | 4.2 | szam | tobb | 0, 1 |
| `s4.p2.app.fejcim.ures` | 4.2 | i | 1 | 0, tobb |
| `s4.p2.app.fejcim.ures` | 4.2 | n | tobb | 0, 1 |
| `s4.p2.app.summary.tobb.tovabb` | 4.2 | n | tobb | 0, 1 |
| `s4.p2.app.summary.tobb.tovabb` | 4.2 | glosszak | tobb | 0, 1 |
| `s4.p2.app.fejcim.arami.eleje` | 4.2 | szam | tobb | 0, 1 |
| `s4.p2.app.fejcim.arami.vege` | 4.2 | i | tobb | 0, 1 |
| `s4.p2.app.fejcim.arami.vege` | 4.2 | n | tobb | 0, 1 |
| `s4.p2.app.fejcim.eleje` | 4.2 | szam | tobb | 0, 1 |
| `s4.p2.app.fejcim.vege` | 4.2 | i | 1, tobb | 0 |
| `s4.p2.app.fejcim.vege` | 4.2 | n | tobb | 0, 1 |
| `s4.p2.olv.sor.csak_alak` | 4.2 | n | 1, tobb | 0 |
| `s4.p3.twot` | 4.3 | szamok | 1, tobb | 0 |
| `s4.p6.szo.nincs_par` | 4.6 | n | 1, tobb | 0 |
| `s4.p6.szo.nincs_par` | 4.6 | reszek | 1, tobb | 0 |
| `s4.p6.resz.fuggoben` | 4.6 | n | 1, tobb | 0 |
| `s4.p6.resz.mas` | 4.6 | n | 1, tobb | 0 |
| `s4.p6.szo` | 4.6 | n | tobb | 0, 1 |
| `s4.p6.szo` | 4.6 | reszek | tobb | 0, 1 |
| `s4.p6.resz.egyezo` | 4.6 | n | tobb | 0, 1 |
| `s4.p6.resz.szocsalad` | 4.6 | n | tobb | 0, 1 |
| `s4.p6.resz.szamozas` | 4.6 | n | 1 | 0, tobb |
| `s4.p7.csalad` | 4.7 | tagok | 1, tobb | 0 |
| `s4.p7.csalad` | 4.7 | helyek | tobb | 0, 1 |
| `s4.p7.pontos.heber` | 4.7 | szavak | 1 | 0, tobb |
| `s4.p7.pontos.heber` | 4.7 | megfelelok | tobb | 0, 1 |
| `s4.p7.pontos.heber` | 4.7 | helyek | tobb | 0, 1 |
| `s4.p8.heber.sor` | 4.8 | reszek | 1, tobb | 0 |
| `s4.p8.heber.teljes_fej` | 4.8 | szakasz | tobb | 0, 1 |
| `s4.p8.heber.teljes_fej` | 4.8 | pont | tobb | 0, 1 |
| `s4.p8.rokon.nyelv` | 4.8 | alakok | 1, tobb | 0 |
| `s4.p8.rokon.jelentesek` | 4.8 | jelentesek | 1, tobb | 0 |
| `s4.p12.bevezeto.tagabb` | 4.12 | n | tobb | 0, 1 |
| `s4.p13.lelet` | 4.13 | n | tobb | 0, 1 |
| `s4.p13.lelet` | 4.13 | m | tobb | 0, 1 |
| `s4.p13.lelet` | 4.13 | minimum | tobb | 0, 1 |
| `s4.p13.lelet` | 4.13 | reszek | tobb | 0, 1 |
| `s4.p13.resz` | 4.13 | db | tobb | 0, 1 |
| `s4.p13.resz` | 4.13 | k | tobb | 0, 1 |
| `s4.p13.tobbi` | 4.13 | k | tobb | 0, 1 |
| `s4.p13.tobbi` | 4.13 | minimum | tobb | 0, 1 |
| `s4.p13.kovetkeztetes` | 4.13 | reszek | 1, tobb | 0 |
| `s4.p13.kov.allando.tobb` | 4.13 | szavak | tobb | 0, 1 |
| `s4.p13.kov.valtozo.egy` | 4.13 | szavak | 1 | 0, tobb |
| `s4.p13.sor` | 4.13 | n | 1, tobb | 0 |
| `s4.p13.sor` | 4.13 | szoalakok | 1, tobb | 0 |
| `s4.p13.sor` | 4.13 | helyek | 1, tobb | 0 |
| `s4.p14.modszer` | 4.14 | minimum | tobb | 0, 1 |
| `s4.p14.modszer` | 4.14 | osszes | tobb | 0, 1 |
| `s4.p14.modszer` | 4.14 | n | tobb | 0, 1 |
| `s4.p14.modszer` | 4.14 | nevek | tobb | 0, 1 |
| `s4.p14.modszer` | 4.14 | szakasz | tobb | 0, 1 |
| `s4.p14.modszer` | 4.14 | pont | tobb | 0, 1 |
| `s4.p14.kulcs` | 4.14 | kulcsszavak | 1, tobb | 0 |
| `s4.p14.hamis.lelet` | 4.14 | mogott | tobb | 0, 1 |
| `s4.p14.mogott` | 4.14 | db | 1, tobb | 0 |
| `s4.p14.kov.rejtettel` | 4.14 | kulcsszavak | tobb | 0, 1 |
| `s4.p14.kov.rejtettel` | 4.14 | talalat | tobb | 0, 1 |
| `s4.p14.kov.rejtettel` | 4.14 | szazalek | tobb | 0, 1 |
| `s4.p14.kov.rejtettel` | 4.14 | rejtett | 1, tobb | 0 |
| `s4.p14.rejtett.cim` | 4.14 | n | 1, tobb | 0 |
| `s4.p14.rejtett.sor` | 4.14 | kulcsszavak | 1, tobb | 0 |
| `s4.p14.hamis.cim` | 4.14 | n | tobb | 0, 1 |
| `s4.p14.lista_cim` | 4.14 | n | tobb | 0, 1 |
| `s4.p14.konyv_sor` | 4.14 | versek | 1, tobb | 0 |
| `s4.p14.konyv_sor` | 4.14 | db | 1, tobb | 0 |
| `s5.hid.szocsalad` | 5 | n | tobb | 0, 1 |
| `s5.hid.nincs_par.tobbi` | 5 | n | tobb | 0, 1 |
| `s5.hid.fuggoben` | 5 | n | tobb | 0, 1 |
| `s5.hid.szamozas` | 5 | n | 1 | 0, tobb |
| `s5.osszesites.esetek.tovabba` | 5 | elemek | tobb | 0, 1 |
| `s5.osszesites.eset.szocsalad` | 5 | n | tobb | 0, 1 |
| `s5.osszesites.eset.nincs_par` | 5 | n | tobb | 0, 1 |
| `s5.osszesites.fuggoben_szamozas` | 5 | f | tobb | 0, 1 |
| `s5.osszesites.fuggoben_szamozas` | 5 | s | 1 | 0, tobb |
| `s6.min.lelet.bol2` | 6 Minősítés | osszes | tobb | 0, 1 |
| `s6.min.lelet.bol2` | 6 Minősítés | parok | tobb | 0, 1 |
| `s6.min.lelet.bol2` | 6 Minősítés | erintett | tobb | 0, 1 |
| `s6.min.lelet.bol2` | 6 Minősítés | n | tobb | 0, 1 |
| `s6.min.par.tsk` | 6 Minősítés | n | tobb | 0, 1 |
| `s6.miert.tsk` | 6 Minősítés | tobbi | 1, tobb | 0 |
| `s6.miert.forrasok` | 6 Minősítés | elemek | 1, tobb | 0 |
| `s6.miert.szavazat` | 6 Minősítés | ertekek | 1, tobb | 0 |
| `s6.miert.tartomany` | 6 Minősítés | tol | 1, tobb | 0 |
| `s6.miert.tartomany` | 6 Minősítés | ig | tobb | 0, 1 |
| `s7.lelet` | 7 | n | tobb | 0, 1 |
| `s7.lelet` | 7 | cs | tobb | 0, 1 |
| `s7.lelet` | 7 | tipusok | tobb | 0, 1 |
| `s7.lelet` | 7 | magas | tobb | 0, 1 |
| `s7.lelet` | 7 | kozepes | tobb | 0, 1 |
| `s7.tipus_db` | 7 | n | 1, tobb | 0 |
| `s7.hatokor` | 7 | n | tobb | 0, 1 |
| `s7.hatokor` | 7 | cs | tobb | 0, 1 |
| `s7.hatokor` | 7 | szakasz | tobb | 0, 1 |
| `s7.alat.parok` | 7 Alátámasztás | parok | 1, tobb | 0 |
| `s9.osz.bevezeto.egyverses` | 9 | n | tobb | 0, 1 |
| `s9.osz.bevezeto.egyverses` | 9 | d | 1 | 0, tobb |
| `s9.osz.bevezeto.egyverses` | 9 | p | tobb | 0, 1 |
| `s9.osz.bevezeto.egyverses` | 9 | elso | tobb | 0, 1 |
| `s9.osz.bevezeto.egyverses` | 9 | utolso | tobb | 0, 1 |
| `s9.osz.bevezeto.egyverses` | 9 | e | tobb | 0, 1 |
| `s9.osz.bevezeto.egyverses` | 9 | m | tobb | 0, 1 |
| `s9.osz.bevezeto.egyverses` | 9 | t | tobb | 0, 1 |
| `s9.osz.bevezeto.egyverses` | 9 | v | tobb | 0, 1 |
| `s9.osz.bevezeto.egyverses` | 9 | l | tobb | 0, 1 |
| `s9.osz.bevezeto.egyverses` | 9 | egyverses | 1 | 0, tobb |
| `s9.lxx.szokasos.szocsalad` | 9 | nn | tobb | 0, 1 |
| `s9.lxx.szokasos.szocsalad` | 9 | x | tobb | 0, 1 |
| `s9.lxx.szokasos.szocsalad` | 9 | p | tobb | 0, 1 |
| `s9.cella.kulonbozo` | 9 | versek | tobb | 0, 1 |
| `s9.cella.resz` | 9 | szavak | 1, tobb | 0 |
| `s9.cella.resz` | 9 | n | tobb | 0, 1 |
| `s9.cella.resz` | 9 | nn | tobb | 0, 1 |
| `s9.cella.resz` | 9 | versek | 1, tobb | 0 |
| `s9.lxx.elteres` | 9 | reszek | 1 | 0, tobb |
| `s9.lxx.gyakori` | 9 | nn | tobb | 0, 1 |
| `s9.lxx.gyakori` | 9 | x | tobb | 0, 1 |
| `s9.lxx.gyakori` | 9 | p | tobb | 0, 1 |
| `s9.betoldas.mit` | 9 | forditasok | 1 | 0, tobb |
| `s9.osz.rokon` | 9 | sz | tobb | 0, 1 |
| `s9.osz.rokon` | 9 | p | tobb | 0, 1 |
| `s9.usz.bevezeto.tematikus` | 9 | helyek | 1 | 0, tobb |
| `s9.usz.bevezeto.tematikus` | 9 | n | tobb | 0, 1 |
| `s9.usz.bevezeto.tematikus` | 9 | e | 1 | 0, tobb |
| `s9.usz.valtozatok` | 9 | valtozatok | 1 | 0, tobb |
| `s9.usz.valt.mas` | 9 | kiadasok | tobb | 0, 1 |
| `s9.usz.valt.mas` | 9 | hianyzik | 1 | 0, tobb |
| `s9.usz.mit.reszben` | 9 | n | tobb | 0, 1 |
| `s9.usz.mit.reszben` | 9 | nn | tobb | 0, 1 |
| `s9.usz.mit.reszben` | 9 | db | tobb | 0, 1 |
| `s9.usz.mit.reszben` | 9 | on | tobb | 0, 1 |
| `s9.tanu.mu.hely` | 9 | fejezet | tobb | 0, 1 |
| `s9.tanu.mu.hely` | 9 | resz | tobb | 0, 1 |
| `kolofon.szerzoseg.ai` | Kolofon | resek | tobb | 0, 1 |
| `kolofon.hogyan` | Kolofon | kiadas | 1, tobb | 0 |
| `kolofon.statusz` | Kolofon | kiadas | 1, tobb | 0 |
| `kolofon.ertek.szam` | Kolofon | n | 1, tobb | 0 |
| `kolofon.lektor` | Kolofon | db | tobb | 0, 1 |
| `e2.megb.mind` | 2 | magas | tobb | 0, 1 |
| `e2.jelentes.tokenek` | 2 | tokenek | tobb | 0, 1 |
| `e2.ubs.tokenek` | 2 | tokenek | tobb | 0, 1 |
| `e2.jegyzet.mondatok.igazolassal` | 2 | mondatok | 1, tobb | 0 |
| `e2.jegyzet.mindket_szonal` | 2 | szavak | tobb | 0, 1 |
| `e2.jm.tartomany` | 2 | veg | tobb | 0, 1 |
| `e2.jm.szerkesztoi.thayer` | 2 | n | tobb | 0, 1 |
| `k3.forras.honnan.karoli` | 3 | n | tobb | 0, 1 |
| `k3.miert.szopar` | 3 | szavak | tobb | 0, 1 |
| `s4.p8.gorog.rokon` | 4.8 | rokon | 1 | 0, tobb |
| `s4.p6.resz.minusz` | 4.6 | n | 1 | 0, tobb |
| `s4.p14.vers.szoval` | 4.14 | szavak | 1 | 0, tobb |
| `s5.hid.minusz` | 5 | n | 1 | 0, tobb |
| `s5.osszesites.eset.minusz` | 5 | n | 1 | 0, tobb |
| `s6.miert.tsk.cel` | 6 Minősítés | tobbi | 0, 1 | tobb |
| `s6.miert.tsk.hely_nelkul` | 6 Minősítés | tobbi | 0 | 1, tobb |
| `s6.miert.talalat` | 6 Minősítés | n | tobb | 0, 1 |
| `s7.alat.indoklas_nelkul` | 7 Alátámasztás | n | 1 | 0, tobb |
| `s7.alat.indoklas_nelkul` | 7 Alátámasztás | parok | 1 | 0, tobb |
| `s9.osz.bevezeto.szopar` | 9 | n | tobb | 0, 1 |
| `s9.cella.targum_kivul` | 9 | versek | tobb | 0, 1 |
| `s9.szam` | 9 | n | tobb | 0, 1 |
| `s9.usz.bevezeto.szopar` | 9 | n | 1 | 0, tobb |
| `s9.usz.bevezeto.szopar` | 9 | e | 0 | 1, tobb |
| `s9.usz.mit.reszben.szopar` | 9 | n | tobb | 0, 1 |
| `s9.usz.mit.reszben.szopar` | 9 | nn | tobb | 0, 1 |
| `s9.usz.mit.reszben.szopar` | 9 | db | tobb | 0, 1 |
| `s9.usz.mit.reszben.szopar` | 9 | on | tobb | 0, 1 |
| `s9.tanu.bevezeto` | 9 | hagyomanyok | tobb | 0, 1 |

## (d) A lapra nem került sablonhívások kulcsonként (a lapon máshol álló kulcsokra)

A (b) csak a lapon sehol nem álló kulcsot mutatja; ez a lista azokat a kulcsokat, amelyeknek a lapon áll példánya, de egyes hívásaik (a generátor eldobta, felülírta, vagy másik helyre tette) nem kerültek a lapra. A `hívás` a nyomfájl `hivas` sorainak száma, laponként összesítve; a `lapra nem került` az, amelyiknek egyik nézetben sincs `hely` sora.

| kulcs | szakasz | lapra nem került | összes hívás | hívó |
|---|---|---:|---:|---|
| `s6.indok` | 6 Minősítés | 88 | 437 | megjelenites/md/kereszthiv:_indok |
| `s6.miert.forras` | 6 Minősítés | 80 | 117 | megjelenites/md/kereszthiv:miert |
| `s6.miert.forrasok` | 6 Minősítés | 80 | 117 | megjelenites/md/kereszthiv:miert |
| `s6.miert.tsk` | 6 Minősítés | 80 | 114 | megjelenites/md/kereszthiv:miert |
| `s6.miert.szavazat` | 6 Minősítés | 70 | 104 | megjelenites/md/kereszthiv:miert |
| `e2.igazolas.heber` | 2 | 64 | 94 | megjelenites/md/elofordulas:_igazolas |
| `s6.miert.tartomany` | 6 Minősítés | 59 | 67 | megjelenites/md/kereszthiv:_szavazat |
| `kz.ok_cim` | melleklet | 53 | 106 | megjelenites/md/dontesi_ut:_melleklet_horgony |
| `k3.miert.teljesseg.halo` | 3 | 50 | 52 | megjelenites/md/kizart:miert |
| `e2.jegyzet` | 2 | 44 | 62 | megjelenites/md/elofordulas:_jegyzet |
| `cim.szamozott` | keret | 34 | 498 | megjelenites/md/keret:_szamozott_cim |
| `szam` | keret | 33 | 97 | megjelenites/md/kereszthiv:_szavazat |
| `e2.jm.bdb_pelda` | 2 | 26 | 35 | megjelenites/md/elofordulas:_jelentes_mondat |
| `e2.jegyzet.ketes` | 2 | 20 | 21 | megjelenites/md/elofordulas:_jegyzet |
| `e2.jm.ketes.tanu` | 2 | 20 | 21 | megjelenites/md/elofordulas:_ketes_mondat |
| `k3.jegyzet.kereses` | 3 | 19 | 21 | megjelenites/md/kizart:jegyzet |
| `s6.min.cella` | 6 Minősítés | 16 | 234 | megjelenites/md/kereszthiv:indok_cella |
| `k3.jegyzet.naplo` | 3 | 14 | 15 | megjelenites/md/kizart:jegyzet |
| `e2.igazolas.ujszovetsegi` | 2 | 13 | 17 | megjelenites/md/elofordulas:_igazolas |
| `e2.jm.tagolatlan` | 2 | 13 | 14 | megjelenites/md/elofordulas:_jelentes_mondat |
| `k3.jegyzet.lanc` | 3 | 12 | 13 | megjelenites/md/kizart:jegyzet |
| `k3.miert.lanc` | 3 | 12 | 13 | megjelenites/md/kizart:miert |
| `s6.miert.versresz` | 6 Minősítés | 12 | 14 | megjelenites/md/kereszthiv:miert.<locals>.<genexpr> |
| `s6.miert.tsk_karoli` | 6 Minősítés | 11 | 14 | megjelenites/md/kereszthiv:miert |
| `s6.strong` | 6 Minősítés | 11 | 16 | megjelenites/md/kereszthiv:indok_darab |
| `k3.miert.frazis` | 3 | 10 | 11 | megjelenites/md/kizart:miert |
| `s6.miert.talalat` | 6 Minősítés | 10 | 12 | megjelenites/md/kereszthiv:miert |
| `cim.ertelmezes` | 1 | 9 | 24 | megjelenites/md/keret:_szamozott_cim |
| `cim.modszertan` | 1 | 8 | 20 | megjelenites/md/keret:_szamozott_cim |
| `k3.jegyzet.szokereses` | 3 | 8 | 9 | megjelenites/md/kizart:jegyzet |
| `k3.jegyzet.teljesseg_egyenkent` | 3 | 8 | 11 | megjelenites/md/kizart:jegyzet |
| `k3.szo` | 3 | 8 | 113 | megjelenites/md/kizart:_szo |
| `e2.jegyzet.csak_igazolas` | 2 | 7 | 8 | megjelenites/md/elofordulas:_jegyzet |
| `cim.elofordulasok` | 2 | 6 | 63 | megjelenites/md/keret:_szamozott_cim |
| `cim.lxx` | keret | 6 | 57 | megjelenites/md/keret:_szamozott_cim |
| `e2.jegyzet.mondatok.igazolassal` | 2 | 6 | 20 | megjelenites/md/elofordulas:_jegyzet |
| `s6.miert.karoli` | 6 Minősítés | 6 | 15 | megjelenites/md/kereszthiv:miert |
| `s6.miert.tsk_karoli.hely_nelkul` | 6 Minősítés | 6 | 7 | megjelenites/md/kereszthiv:miert |
| `s9.tanu.forras.chain_lineage` | 9 | 6 | 8 | megjelenites/md/hatastortenet:_tanu_forras |
| `cim.alpont` | keret | 3 | 72 | megjelenites/md/kizart:olvasoi |
| `cim.dontesi_ut` | keret | 3 | 45 | megjelenites/md/keret:_szamozott_cim |
| `cim.dontesi_ut.kiesett` | 1 | 3 | 6 | megjelenites/md/kizart:olvasoi |
| `cim.kolofon` | keret | 3 | 12 | megjelenites/md/eleje:megjelenit_fej |
| `e2.jegyzet.a_jelentes` | 2 | 3 | 4 | megjelenites/md/elofordulas:_jegyzet |
| `e2.jegyzet.szavankent.elso` | 2 | 3 | 11 | megjelenites/md/elofordulas:_szavankent |
| `e2.jm.kutatoi` | 2 | 3 | 8 | megjelenites/md/elofordulas:_kutatoi |
| `e2.jm.maga_idezi` | 2 | 3 | 9 | megjelenites/md/elofordulas:_tomor |
| `e2.jm.szerkesztoi` | 2 | 3 | 8 | megjelenites/md/elofordulas:_tomor |
| `e2.jm.szerkesztoi.thayer` | 2 | 3 | 4 | megjelenites/md/elofordulas:_tomor |
| `kz.forrassorok.cim` | melleklet | 3 | 6 | megjelenites/md/dontesi_ut:_forrasok |
| `cim.kereszthivatkozasok` | keret | 2 | 46 | megjelenites/md/keret:_szamozott_cim |
| `d14.resz.osz` | 1 | 2 | 10 | megjelenites/md/dontesi_ut:_bontas |
| `d14.resz.usz` | 1 | 2 | 3 | megjelenites/md/dontesi_ut:_bontas |
| `e2.jm.kutatoi.fej` | 2 | 2 | 3 | megjelenites/md/elofordulas:_kutatoi |
| `e2.jm.tobb_token` | 2 | 2 | 5 | megjelenites/md/elofordulas:_hanyszor |
| `d14.resz.gen` | 1 | 1 | 9 | megjelenites/md/dontesi_ut:_bontas |
| `e2.jegyzet.szavankent` | 2 | 1 | 3 | megjelenites/md/elofordulas:_szavankent |
| `e2.jm.tartomany` | 2 | 1 | 2 | megjelenites/md/elofordulas:_tartomany |
| `e2.jm.tartomanyban` | 2 | 1 | 2 | megjelenites/md/elofordulas:_tartomany |
| `jel.nincs` | keret | 1 | 33 | megjelenites/md/szocikkek:_rokon_tabla |

## Kézi próza és idézet (külön összesítés, a lapon álló előfordulások kulcsonként)

### Kézi próza (`proza:`): 34 kulcs, 1761 előfordulás

| kulcs | TEREMT-001 | HAMART-001 | ISTENTISZT-001 |
|---|---:|---:|---:|
| `proza:cim` | 3 | 3 | 3 |
| `proza:cimke` | 10 | 79 | 41 |
| `proza:cimke_cella` | 0 | 10 | 0 |
| `proza:cimke_hu` | 2 | 77 | 45 |
| `proza:ertelmezes` | 13 | 12 | 9 |
| `proza:folerendelt_fogalom` | 1 | 1 | 1 |
| `proza:folerendelt_mondatkezdo` | 0 | 1 | 1 |
| `proza:funkcio` | 130 | 204 | 79 |
| `proza:gerinc_nev` | 0 | 4 | 0 |
| `proza:indoklas` | 1 | 57 | 16 |
| `proza:indoklas_kh` | 24 | 284 | 59 |
| `proza:kapcsolat` | 11 | 10 | 2 |
| `proza:kapcsolodas` | 43 | 49 | 20 |
| `proza:kivonat` | 5 | 4 | 4 |
| `proza:kor` | 10 | 8 | 2 |
| `proza:lektor` | 0 | 1 | 0 |
| `proza:meghatarozas` | 1 | 1 | 1 |
| `proza:megjegyzes` | 5 | 32 | 18 |
| `proza:miert_fontos` | 8 | 12 | 8 |
| `proza:modszertan` | 6 | 9 | 6 |
| `proza:negativ_kriterium` | 1 | 1 | 1 |
| `proza:nyitott_kerdes` | 6 | 7 | 4 |
| `proza:ok_cella` | 7 | 138 | 29 |
| `proza:ok_leiras_cella` | 4 | 8 | 10 |
| `proza:olvasoi_indoklas` | 12 | 3 | 17 |
| `proza:osszefoglalo` | 4 | 3 | 0 |
| `proza:pardes_szint` | 1 | 1 | 1 |
| `proza:proza_emlites` | 1 | 0 | 0 |
| `proza:proza_modell` | 0 | 2 | 2 |
| `proza:szerzo` | 4 | 2 | 0 |
| `proza:tanu` | 11 | 10 | 2 |
| `proza:tema` | 1 | 1 | 1 |
| `proza:ui_cimke` | 4 | 4 | 9 |
| `proza:valtozas` | 0 | 2 | 1 |

### Idézet (`idezet:`): 30 kulcs, 5580 előfordulás

| kulcs | TEREMT-001 | HAMART-001 | ISTENTISZT-001 |
|---|---:|---:|---:|
| `idezet:B01` | 59 | 61 | 58 |
| `idezet:B03` | 43 | 87 | 50 |
| `idezet:B07` | 51 | 71 | 26 |
| `idezet:B08` | 70 | 87 | 48 |
| `idezet:B09` | 9 | 12 | 5 |
| `idezet:B10` | 52 | 450 | 158 |
| `idezet:B12` | 102 | 508 | 244 |
| `idezet:B13` | 74 | 198 | 97 |
| `idezet:B14` | 113 | 343 | 193 |
| `idezet:B15` | 9 | 85 | 20 |
| `idezet:B16` | 0 | 21 | 17 |
| `idezet:B17` | 52 | 212 | 134 |
| `idezet:B18` | 201 | 597 | 278 |
| `idezet:B19` | 0 | 1 | 3 |
| `idezet:B26` | 0 | 1 | 0 |
| `idezet:B28` | 3 | 91 | 61 |
| `idezet:B30` | 1 | 22 | 3 |
| `idezet:B32` | 1 | 14 | 4 |
| `idezet:B35` | 52 | 11 | 26 |
| `idezet:B37` | 4 | 22 | 2 |
| `idezet:B38` | 17 | 107 | 25 |
| `idezet:B39` | 11 | 10 | 2 |
| `idezet:B40` | 6 | 3 | 0 |
| `idezet:B41` | 0 | 9 | 0 |
| `idezet:B42` | 1 | 12 | 2 |
| `idezet:B55` | 0 | 36 | 31 |
| `idezet:B57` | 10 | 22 | 11 |
| `idezet:B71` | 11 | 23 | 12 |
| `idezet:B74` | 0 | 1 | 0 |
| `idezet:B79` | 0 | 1 | 0 |

## Lefedettség (DT1065: minden kiírt mondatnak van nyoma)

Látható karakter: a fajta-térkép szerint proza, sablon, idézet vagy horgony fajtájú, nem szóköz karakter (mindkét nézetben). „Nyom nélküli”: egyetlen nyomtartomány sem fedi.

| lap | fajta | látható karakter | nyom nélküli | nyom nélküli % |
|---|---|---:|---:|---:|
| TEREMT-001 | proza | 41074 | 0 | 0.00 |
| TEREMT-001 | sablon | 57131 | 0 | 0.00 |
| TEREMT-001 | idezet | 16728 | 0 | 0.00 |
| TEREMT-001 | horgony | 2365 | 0 | 0.00 |
| TEREMT-001 | **összesen** | 117298 | 0 | 0.00 |
| HAMART-001 | proza | 79624 | 0 | 0.00 |
| HAMART-001 | sablon | 140259 | 0 | 0.00 |
| HAMART-001 | idezet | 50404 | 0 | 0.00 |
| HAMART-001 | horgony | 4029 | 0 | 0.00 |
| HAMART-001 | **összesen** | 274316 | 0 | 0.00 |
| ISTENTISZT-001 | proza | 36130 | 0 | 0.00 |
| ISTENTISZT-001 | sablon | 71622 | 0 | 0.00 |
| ISTENTISZT-001 | idezet | 21875 | 0 | 0.00 |
| ISTENTISZT-001 | horgony | 1976 | 0 | 0.00 |
| ISTENTISZT-001 | **összesen** | 131603 | 0 | 0.00 |
