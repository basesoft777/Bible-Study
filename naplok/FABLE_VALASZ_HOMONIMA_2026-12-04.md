# Fable-válasz: a homonima-jelzés és a kutatás vezetése

*Modell: Fable 5.2 (`claude-fable-5-2`) · 2026-12-04 · 10 olvasás/lekérdezés (ebből 1 mérőszkript a scratchpadben, a repóba nem írt). Tanácsadói vélemény, nem döntés; a kérdés: `naplok/FABLE_KERDES_HOMONIMA_2026-12-04.md`. A javaslattábla állapotát az integrátor (local_9ec523db) írta be, a szerkesztő döntése után (DT1038, 2026-12-04: „Igen, így”); a Fable szövege változatlan.*

**A legfontosabb javaslat:** az ANTROP-001-hez ne készüljön el a jelzés, mert görög szópáron áll, és a BDB-jelzés a 11 sorából 10-nél üres lenne; a DT914 (2) pedig úgy szűküljön és alakuljon át, hogy a szerző előbb a saját szavával rögzíti, melyik szót érti a motívum, és a jelzés csak ezután, több forrás eltéréseként jelenik meg.

Jelölés: **[I]** igazolt (repóhely), **[K]** következtetés, **[NM]** nem mért.

## 1. Igaz-e az aggodalom?

**Részben igaz.** A veszély nem az automatikus kizárás, hanem az, hogy egyetlen forrás felosztása lesz a döntés indoka, és amit az a forrás nem mond, az csendben kimarad.

Ami az aggodalmat alátámasztja:

- **[I] A BDB felosztása már állt elutasítás egyetlen indokaként.** A KIRALY-001 6 elutasított sorának indoklása: „más BDB-jelentés, lexikai azonosság motívum-azonosság nélkül” (pl. 2Móz 2:16, 2Móz 3:1; `adat/jeloltek.tsv`). A mintaszótár 93. sora ezt olvasói címkévé is teszi: „a szó más jelentésben áll” (`adat/elutasitasi_okok.tsv`). Itt a szótár pontja az indok, nem a motívum negatív kritériuma.
- **[I] A tehóm-eset (a koordinátor kiegészítése) ugyanez a mechanizmus, kihagyás formájában.**
  - A régi lap forrás nélkül állította a „zúgó, hömpölygő hangot idéző gyököt” (`lexikon/TEREMT-001_TUDOMANYOS.md` 492. sor, `archivum/TEREMT-001/Tehom_tematikus.md` 63. sor).
  - A Strong-szótár szerint a H8415 „from H1949” (`konkordancia/Strong_szotar.tsv` 8416. sor).
  - A BDB H8415 fejsorai gyököt nem adnak (`adat/bdb_szakaszok.tsv`, `adat/bdb_szakasz_hu.tsv`).
  - Az új próza a gyököt nem említi (`motivumok/TEREMT-001.md`: 0 találat a gyök, zúg, moraj, H1949 szavakra), és kihagyási döntés nyoma nincs (`naplok/F239*`, `dontesek/`: 0 találat).
- **[K] A tehóm-esetben két dolog válik szét.** A forrás nélküli állítás elhagyása a 3. szabály szerint helyes; a régi mondat ráadásul a תה"ם gyököt nevezi meg, a Strong a הוּם-ot, tehát a Strongot sem követte. A hiba a csend: a BDB hallgatása döntött, szerkesztői döntés nélkül.
- **[NM]** Nem néztem meg, hogy a BDB-nek van-e külön gyök-címszava a szóhoz (a táblánk Strong-kulcsú), és azt sem, hogy a Strong származtatása megbízható-e.
- **[I] A megjelenő „BDB-döntés” részben a mi szeletelőnk hibája lenne.**
  - N142: a seed-103 12 gépi jelentéspont-hibájából 6 a római számot vagy részt érinti (pl. hiányzó vagy fölös homonima-„I”).
  - N166: a homonimaszám nélküli második szócikk nem különül el, a hatás 1 069 sor (H7451 127). Mindkettő: `NYITOTT_FELADATOK.md` 899. és 947. sor.

Ami ellene szól:

- **[I] Van példa arra, hogy a mi határunk vezetett a BDB ellenében.** Az ISTENTISZT-001 forrása szerint a BDB a Baál nevének hívását ugyanabba a jelentésbe sorolja, a motívum mégis a saját jegyével húz határt (`motivumok/ISTENTISZT-001.md` 85. sor). A 103. sorban a BDB egy tanú a görög fordítás és a Targum mellett. Ez az F205 K5-formulájának működő alakja (`F205…BRIEF.md` 71. sor).
- **[K]** A gyakorlat tehát vegyes. Ahol a szerző előbb megfogalmazta a saját jegyét, a BDB tanú maradt; ahol nem, a BDB lett az indok. A sorrend dönt, nem a jelzés léte.

## 2. Mi a valódi kockázat, és mekkora?

**[I] Dokumentált homonim hamis tag: 0, de ez csak mintakeresés.** A `jeloltek.tsv` 631 elutasított sorának indoklásában a „homonim, homográf, más gyök, más lexéma, más sense, más BDB-jelentés, más szó” mintára 17 találat van. Egyik sem homonima:

| Motívum | Találat | Mi valójában |
|---|---|---|
| KIRALY-001 | 6 „más BDB-jelentés” + 3 „más sense” | egy szócikken belüli jelentéskülönbség (a 3 görög) |
| ALVIL-001 | 3 „más szó” | a Károli-szó más héber szót fordít |
| TEREMT-001 | 4 „más szó” | ugyanez |
| HAMART-001 | 1 „más szó” (beépítve) | tematikus, nem lexikai kapcsolat |

**[I] Kitettség: hány motívum Strong-száma érintett.** A `bdb_szakaszok.tsv` 8 090 Strong-kulcsából 1 383-nak van római számos szakasza, 1 581-nek több `bdb_id`-ja. Az `elofordulasok.tsv` `strong` és `gerinc_elem` mezőjéből:

| Motívum | Érintett héber Strong |
|---|---|
| HAMART-001 | H7451 (II, 3 szócikk), H2403, H56, H6975 |
| KIRALY-001 | H3548, H3678, H8004 (II) |
| HODIT-001 | H7496, H7497 |
| ISTENTISZT-001 | H7121, H8034 |
| ALVIL-001 | H7585 (2 szócikk) |
| MENNY-001 | H1121 (2 szócikk) |
| ANTROP-001 | H2416 (I, II; 7 szócikk) |
| TEREMT-001, TEREMT-002 | nincs |

**[NM] A tényleges hamis tagok száma nem mérhető olcsón.** Ehhez előfordulásonként kell tudni, melyik homográf áll a versben. A `TAHOT_kivonat.tsv` ezt a betűt eldobja (`konkordancia/TAHOT_TAGNT_README.md` 48. és 88. sor); visszavétele az N228 (1) javaslata. Amíg ez nincs, a szám nem állítható.

**[I] Az ANTROP-001-nél a kockázat egyetlen vers.**
- A motívum hordozója a görög szópár: 11 előfordulásából 10 görög (G4151, G4152, G5590, G5591), és a jelöltek szópár-keresésből jönnek, nem egy Strong-szám teljes listájából (`adat/jeloltek.tsv` `forras_kereses`; 11 beépítve, 22 elutasítva).
- A negatív kritérium is a két szó megkülönböztető együttállása (`motivumok/ANTROP-001.md` 15. sor).
- Az egyetlen héber sor az 1Móz 2:7 (H5315+H2416). A H5315 egy szócikk, a H2416 hét.
- **[NM]** A görög szavak homonim-helyzetét a Thayer-táblában nem néztem meg.

## 3. Van-e alak, amelyben a mi rendszerünk vezet?

**[K] Van, három elemből, a sorrend a lényeg.**

1. **Előbb a saját meghatározás (B3).** A mező-hipotézisnél a szerző a saját szavával rögzíti, melyik szót vagy szavakat érti a motívum, és melyiket nem, mielőtt bármilyen szótári felosztást lát. A repó elve ugyanez: „előbb a minta, utána a mérés” (`adat/SEMA.md` 1323. sor).
2. **Utána a jelzés mint forráseltérés (B4 kimenete, a B5 elé).** A jelzés tényt közöl több forrásból: a Strong-szám alatt hány BDB-szócikk áll, melyik homográfot jelöli a TAHOT ebben a versben, mit ad a Strong származtatása, mit hoz a görög fordítás. Nem rendez, nem szűr, nem ad alapértelmezett döntést. Ez a DT914 „automatikus kizárás nélkül, a forrás pontos megnevezésével” feltételének szigorítása (`DONTESEK.md` 877. sor).
3. **A döntés indoka a saját kritérium (B5).** Az elutasítás indoklása a motívum negatív kritériumát nevezi meg; a szótár pontja tanúként állhat mellette, egyedüli indokként nem.

A kérdésben felsorolt másik két változatról:

- **Csak utólagos ellenőrzés:** [K] a horgonyhatást megszünteti, de a homonim hamis tagok a prózaírás után derülnek ki, és a próza a legdrágább lépés. A B4–B5 határ jobb hely.
- **Csak negatív kritérium, jelzés nélkül:** [K] nem elég, mert a homonimát a Strong-szám elrejti; a szerző nem tudja, hogy döntenie kellene.

A hét lépésben tehát: a saját meghatározás a 2. lépésnél, a jelzés a 3–6. lépés gépi kimenetén, a döntés a B5-nél (`MUNKAMENET.md` 58–73. sor).

## 4. Elhagyható-e az ANTROP-001-nél?

**[K] Igen, és ez nem kivétel, hanem hatókör.** A BDB-jelzésnek ennél a motívumnál nincs tárgya. Az `IRANY.md` 19. sora ma tiltja az új cikket a jelzés nélkül, ezért a te szavad kell hozzá.

Az elhagyás ára:

- **Egy vers kézi ellenőrzése:** az 1Móz 2:7-nél a szerző megnézi, a H2416 melyik szócikke áll ott, és `manual` provenienciával rögzíti.
- **A szabály kopása:** [K] a TEREMT-001 után ez a második mentesség. Ezért jobb a DT914 (2)-t átírni (az előfeltétel arra a motívumra áll, amelynek hordozója több szócikkes héber Strong-szám), mint újabb névre szóló kivételt adni.
- **A következő motívumnál már számít:** az ALVIL-001 hordozója, a H7585 két szócikk.

## 5. Ár és ami a halasztással drágul

A becslések nem mértek; a ×1,7 szorzó nincs bennük.

- **Drágul:** a homonim-kevert halmazra írt próza, mert azt egy kézben, egészben kell újraolvasni. Ez a héber hordozójú új cikkeknél él, az ANTROP-001-nél nem.
- **Nem drágul érdemben:** a homográf-betű visszavétele a kivonatba. Vers és Strong-szám alapján utólag gépileg pótolható, a 310 beépített jelöltsorra is.
- **Csendben nő:** a „más BDB-jelentés” típusú indoklások száma, amíg nincs szabály arra, hogy az indok a saját kritérium.

<!-- JAVASLAT-MUTATO -->
| # | javaslat | mit szolgál | ár session-órában | állapot |
|---|---|---|---|---|
| 1 | Az ANTROP-001 a jelzés nélkül indul; a DT914 (2) hatóköre: csak több szócikkes héber Strong-hordozójú motívum | a generátor próbája nem vár olyan eszközre, amelynek itt nincs tárgya | 0,2 | elvetve: az előfeltétel egészében megszűnt (DT1038) |
| 2 | Az ANTROP-001 menetében az 1Móz 2:7 H2416-szócikkének kézi rögzítése, `manual` provenienciával | az egyetlen érintett vers nem marad ellenőrizetlen | 0,2 | elvetve: megmérve, egy vers, nincs mit szétválasztani (DT1038) |
| 3 | A jelzés alakja: több forrás eltérése (BDB-szócikkszám, TAHOT-homográf, Strong-származtatás, görög megfelelés), nem a BDB ítélete; rendezés, szűrés, alapértelmezés nélkül | a szótár tanú marad, nem vezető | 3–5 (1–2 session, ellenőrrel) | elvetve: mért haszon nélkül, a kevert homonima 0 (DT1038) |
| 4 | Sorrend: a szerző a B3-nál saját szóval rögzíti, melyik szót érti a motívum, és a jelzést csak utána látja | a horgonyhatás ellen | 0,5 | elvetve: jelzés nélkül nincs mit megelőzni (DT1038) |
| 5 | Az elutasítás indoka a negatív kritérium; „más BDB-jelentés” egyedüli indokként nem áll (a KIRALY-001 6 sora a minta) | a határt a mi kizárásaink rajzolják | 0,5; a 6 sor átírása külön 0,5 | DT1038 (irány elfogadva); a megvalósítás: N272 |
| 6 | A homográf-betű visszavétele a TAHOT-kivonatba (N228 (1)), utána a beépített sorok homonim hamis tagjainak mérése | a 2. kérdés száma ma nem mérhető | 2–3 + 1–1,5 | elvetve: a mai célhoz nem ad (N228, KU6-takarítás, 2026-12-22) |
| 7 | A tehóm gyöke: döntés, hogy a Strong származtatása (H1949) a lapra kerül-e vitatott pontként, vagy indokkal kimarad | a csendes kihagyás helyett rögzített döntés | 0,3 | N272 (rád vár: a tehóm gyöke a lapon) |
| 8 | Előről írt cikknél lista a régi lap át nem vett állításairól, egy-egy sor indokkal (ötlet, nem munka) | a forrásválasztás ne döntsön csendben | 0,5 cikkenként | N272 (ötlet, munka csak a te szavadra) |
<!-- /JAVASLAT-MUTATO -->

## Kiegészítés: a haszon (2026-12-04)

*A szerkesztő visszakérdezése, szó szerint: „menje vissza a fable - a haszna kérdés, mert nem ad semmit amihez ne jutottunk volna el, nem több kapcsolat stb”. Modell: Fable 5.2 (`claude-fable-5-2`) · 1 új lekérdezés (mérőszkript a scratchpadben, a repóba nem írt).*

**Ítélet:** a homonima-bontás haszna a repóból nem mutatható ki; a szerkesztőnek igaza van, a 3. és a 6. javaslatomat visszavonom.

### Mit mértem most

Az első válaszban csak az indoklások szövegét kerestem. Most a beépített sorokat vetettem össze azzal, hogy a BDB melyik homonima-szakasz alatt idézi az adott verset (`adat/elofordulasok.tsv` × `adat/bdb_vers_jelentes.tsv`, Strong és vers szerint).

- **[I] Kevert homonima: 0.** A 9 motívum 29 héber Strong-számánál minden beépített sor, amelyet a BDB idéz, egyetlen szakasz alá esik. Példák: HODIT-001 H7497 23 hivatkozás, mind `II`; H7496 8, mind `I`; ISTENTISZT-001 H7121 és H8034 8–8, mind `I`; HAMART-001 H7451 3, mind a fő szakasz.
- **[I] Az egyetlen megoszlás nem hamis tag.** Az ANTROP-001 1Móz 2:7 versét a BDB a H2416 alatt háromszor idézi (fő szakasz kétszer, `I` egyszer). Ez ugyanaz az egy vers, tehát a motívumon belül nincs mit szétválasztani. A 2. javaslatom kézi ellenőrzése ezzel megvan.
- **[NM] Nem ellenőrizhető 27 sor**, mert a BDB a verset nem idézi: ISTENTISZT-001 9 + 9, HODIT-001 6 + 1, ALVIL-001 1, HAMART-001 1. Ezekről a mérés nem mond semmit.
- **[NM]** Az elutasított 631 jelöltsort így nem mértem, mert a `jeloltek.tsv`-nek nincs Strong-oszlopa.

### Ad-e olyat, amihez a mai menet nem jut el?

- **[K] Új motívumtagot és új kapcsolatot elvileg sem adhat.** A bontás egy Strong-szám találatait osztja kisebb halmazokra, tehát csak szűkíteni tud. Egyetlen lehetséges haszna az elkerült hamis tag.
- **[I] Elkerült hamis tagra nincs eset.** A dokumentált szám 0, a most mért szám is 0.
- **[K] A mai menet ezt magától megfogja.** A homonima más szó más jelentéssel, ezért a B5-nél a versenkénti olvasás és a negatív kritérium könnyebben kiszűri, mint az egy szón belüli jelentéskülönbséget. Az utóbbira van 6 elutasítás (KIRALY-001), az előbbire egy sem.
- **[K] Más határt sem ad.** A határt a kizárások rajzolják, és azokat ma is a saját kritérium adja.

Konkrét esetet, amelyet a bontás megtalált volna és a mi menetünk nem, a repóban nem találtam.

### Mit kockáztat a DT914 (2) elvetése

- **[K] Kicsi, nem mért maradék kockázat:** egy jövőbeli, több szócikkes héber Strong-számra épülő motívum, ahol a találatokat blokkban, „összesítő sorral” döntik el, nem versenként. Ilyen sorok ma is vannak (`adat/elutasitasi_okok.tsv`), de mind elutasítás, tehát hamis tagot nem visznek be.
- **[NM] A lapra írt előfordulásszám:** ha egy lap azt közli, hogy egy szó hányszor áll a Bibliában, és a Strong-szám több szót fed, a szám kevert lehet. Nem néztem meg, van-e ilyen szám a kész lapokon.
- **Az elvetés két helyet érint:** a DT914 (2) saját döntésed, és az `IRANY.md` 19. sora ma tiltja az új cikket a jelzés nélkül. Mindkettő a te szavadra változik.

### A 8 javaslat javasolt új sorsa (a Fable javaslata; az állapot a fenti táblában a szerkesztő döntéséig N272)

| # | javaslat (röviden) | sors | indok |
|---|---|---|---|
| 1 | ANTROP-001 jelzés nélkül, a DT914 (2) szűkítése | elvetendő | ha az előfeltétel egészében megszűnik, a szűkítésnek nincs tárgya |
| 2 | 1Móz 2:7 H2416 kézi rögzítése | elvetendő | most megmértem, egy vers, nincs mit szétválasztani |
| 3 | több forrású eltérés-jelzés | elvetendő | 3–5 session-óra mért haszon nélkül |
| 4 | saját meghatározás a jelzés előtt | elvetendő | jelzés nélkül nincs mit megelőzni; a saját meghatározást a négy kérdés ma is előírja |
| 5 | az elutasítás indoka a saját kritérium, ne „más BDB-jelentés” | marad | ez a te aggodalmad mért alakja (KIRALY-001, 6 sor), a homonimától független |
| 6 | homográf-betű a kivonatba, utána mérés | ötlettár | az N228 (1) már őrzi; a mérés olcsóbb úton megvolt, 0 lelettel |
| 7 | a tehóm gyökének sorsa | marad | az egyetlen eset, ahol a forrásválasztás csendben alakította a lapot |
| 8 | lista a régi lap át nem vett állításairól | ötlettár | egy eset van rá, munka csak a te szavadra |
