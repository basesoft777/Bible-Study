# Fable-válasz: a szó eredete a scanben vagy a lapon (2026-12-04)

*Modell: Fable 5.2 (`claude-fable-5-2`) · 2026-12-04 · 13 olvasás/lekérdezés (ebből 2 mérőfutás a scratchpadben, a repóba nem írtam). A kért szerep modellje egyezik a sessionével. Tanácsadói vélemény, nem döntés; a kérdés: `naplok/FABLE_KERDES_NYELVI_HATTER_2026-12-04.md`. Alügynök-token: 119 704. Az 50%-os Fable-plafon fölött futott, a szerkesztő kivételével („most”). Mentette: az integrátor (local_84458fe9), szó szerint.*

**A legfontosabb javaslat:** a szó eredete egyetlen közös lekérdezés legyen, amelyet a scan a kutatónak, a generátor a lapnak mutat, a forrásokat egymás mellett, összevonás nélkül; a gyökcsalád előfordulásai soha ne jöjjenek maguktól jelöltként, mert a mérés szerint a szerkesztő aggodalma igaz.

Jelölés: **[I]** igazolt (repóhely vagy saját mérés), **[K]** következtetés, **[NM]** nem mért.

*A mérés provenienciája: scope=`konkordancia/OSHL_lexikalis_index.tsv` × `konkordancia/Strong_szotar.tsv` × `konkordancia/TAHOT_kivonat.tsv` × `konkordancia/TAGNT_kivonat.tsv` × `adat/elofordulasok.tsv` × `adat/jeloltek.tsv` | forras=`gyokcsalad_teher.py` (repón kívül, az integrátor scratchpadjében) | ts=2026-12-04. A teher egyedi versben értendő; az OSHL-család egyszintű (a szó közvetlen gyökének Strong-számos tagjai).*

## 1. Hol a helye a szó eredetének?

**Mindkét helyen, de egyetlen számítással, és egyik sem a gazdája.**

- **[K] A szó eredete a szó tulajdonsága, nem a motívumé.** Determinisztikus kiolvasás a `konkordancia/` tábláiból, nem kutatási lelet és nem döntés. Ezért nem kell a `jeloltek.tsv`-n átmennie, és nem kell motívumonként `adat/`-táblába másolni.
- **[K] Az egyirányúságot (DT28) nem sérti, ha a generátor a `konkordancia/`-ból olvas és megjelenít.** Ma is így olvassa az LSJ-t és a szótári hivatkozástáblát [I] (`eszkozok/lapgen/bemenet/nyelvi_hatter.py` fejléce). A DT28-at az sértené, ha a generátor választana a források közül, vagy ha a próza olyat állítana a gyökről, ami a kiolvasásban nincs.
- **[K] A DT1030 a döntő érv a scan mellett.** Ha a gyök csak a generátorban él, a kutató a kész lapon látja először, a próza után. A tehóm-eset ezt mutatja: a próza írója azért nem látta a Strong-származtatást, mert a szerepmátrix a nyelvi háttérhez egy forrást adott [I] (`adat/szotar_szerepek.tsv`: héber „BDB etimológia”, görög „LSJ, ha releváns”).
- **[I] Ma már van egy megvalósítás, és kettő készülne mellé.** Az olvasó szókártyája saját SQL-lel számolja a gyökcsaládot (`eszkozok/olvaso_szerver/lekerdezesek.py` 902. sor). Ha a scan és a generátor külön-külön megírja, három helyen áll ugyanaz a szabály.
- **[K] A javasolt szereposztás:**
  - közös kiolvasó (egy függvény, egy normalizáló szabály);
  - a scan mellett a kutatónak szól, saját proveniencia-sorral, amely az `adat/auditok.tsv`-be megy, ahogy a B4 minden futásáé [I] (`MUNKAMENET.md` B4 sor);
  - a generátor ugyanezt jeleníti meg a lapon, számítás és választás nélkül.
- **[K] Az integrátor középútjából egy elemet nem javaslok:** „ez adatba megy, onnan a lapra”. A motívumonkénti másolat a `konkordancia/` tartalmát kettőzné, és elavul, ha a normalizáló szabály vagy az OSHL-import változik. Adatba csak a döntés kerüljön: a felvett rokon szó jelöltsorai és a vitatott eredet (a tehóm mintája, DT-F241v).

## 2. „Túl sok jelölt”: igaz-e?

**Igen, mért számmal.** A gyökcsalád versei egy tipikus szónál többszörösen meghaladják azt, amit a jelöltnapló motívumonként ma hordoz.

**[I] A három kért szó:**

| Szó | Saját vers | OSHL-család (tag / új vers) | Strong-lánc család (tag / új vers) |
|---|---|---|---|
| H2416 חַי | 449 | 6 / +254 (ebből H2421 חָיָה 257 verse) | 24 / +358 |
| H5315 נֶפֶשׁ | 683 | 2 / +3 | 3 / +6 |
| H8415 תְּהוֹם | 35 | 1 / +0 | 14 / +145 (pl. H1995 הָמוֹן 78, H1993 הָמָה 32) |

- **[I] A két forrás más családot ad.** A tehómnál az OSHL szerint nincs Strong-számos rokon, a Strong-lánc szerint a saját versszám négyszerese jönne. Ha a család jelöltet hozna, a forrásválasztás döntené el, mit lát a kutató.
- **[I] A Strong-lánc családja zajos, és a számom felső korlát.** A H2416-nál a 24 tag közt tulajdonnevek állnak (H2340 hivviták, H2332 Éva, H3171 Jehiél). A szkriptem a lánc követésekor a „compare H…” utalást is származtatásnak vette, ezért a +358 és a +145 túlbecslés. A „from” és a „compare” szétválasztása a végrehajtó normalizáló szabályába tartozik.
- **[NM]** Nem néztem meg, hogy az integrátor „2 300 egyezik / 364 eltér” mérése (`naplok/GYOKKOTES_AR_MERES_2026-12-04.md`) kezelte-e a „compare” utalást.

**[I] Motívumonként (a beépített sorok héber Strong-számai, OSHL-család):**

| Motívum | Jelöltsor ma | Héber Strong | Saját vers (teljes scan) | Család új versei |
|---|---|---|---|---|
| KIRALY-001 | 23 | 4 | 874 | +2 073 |
| HAMART-001 | 448 | 10 | 1 367 | +853 |
| MENNY-001 | 12 | 3 | 5 628 | +567 |
| ANTROP-001 | 33 | 2 | 1 071 | +232 |
| ALVIL-001 | 110 | 1 | 64 | +166 |
| HODIT-001 | 51 | 3 | 34 | +50 |
| ISTENTISZT-001 | 142 | 2 | 1 262 | +19 |
| TEREMT-002 | 66 | 2 | 19 | +1 |
| TEREMT-001 | 76 | 1 | 35 | +0 |

- **[I] Általában:** a többtagú családú, a szövegben előforduló 4 518 héber szónál a család új verseinek mediánja 28, a felső negyed 115 fölött, a felső tized 352 fölött van. A teljes `jeloltek.tsv` ma 960 sor.
- **[K] Az 1,65 tagos átlag ezért félrevezető teherbecslés.** A tagszám kicsi, de a rokon gyakran sűrű ige vagy alapfőnév, így a versszám nagy.
- **[K] Elvi ok is van:** a rokon szó másik szó. A gyökrokonság nem a motívum azonosságának hordozója, hanem éppen az a fölérendelt csatorna, amely felé a motívum hígulna (`CLAUDE.md` négy kérdése).
- **[NM]** Nem néztem meg, mely tagok adják az ALVIL-001 és a KIRALY-001 többletét, és azt sem, hány családvers élne túl egy B5-minősítést. Ehhez versenkénti olvasás kellene, és a döntéshez nem szükséges.

## 3. A középút: jó-e, van-e jobb?

**Jó, négy módosítással.** Jobb alakot nem találtam; a két szélső változat rosszabb.

- **Csak a generátorban (a DT-F241w mai alakja):** [K] a lapot javítja, a kutatást nem; a próza írója továbbra sem látja a gyököt írás előtt.
- **Automatikus jelölt szűrővel:** [K] a 2. pont mérése kizárja, és a szűrő csendes forrásválasztás lenne.

A négy módosítás:

1. **Közös kiolvasó, nem adattábla** (az 1. pont szerint).
2. **A blokk forrásonként külön sort ad, ítélet nélkül.**
   - Soronként egy forrás: Strong-származtatás (egy lépés), BDB-gyökfejléc (az OSHL `etym_cel`/`gyok` mezőjéből), görögül Thayer-fej és LSJ.
   - A családtagok forrásonként, versszámmal, versek nélkül; a tulajdonnév megjelölve, nem kiszűrve.
   - A hallgatás kiírva, az olvasó mai szövegével: „Nincs OSHL-gyökcsalád … Nem negatív lelet” [I] (`eszkozok/olvaso_szerver/blokkok.py` 2248. sor).
   - Rangsor és alapértelmezett forrás nincs.
3. **„Közös gyök”, nem „egyezik”.** A H5315-nél a gyök közös, de az irány fordított (Strong: a főnév az igéből; BDB: az ige a főnévből képzett), és ezt az OSHL nem jelöli [I] (`naplok/BDB_GYOKFEJLEC_ELLENORZES_2026-12-04.md`). Az „egyezik” címke ezt elfedné.
4. **A rokon szó útja a meglévő B3, új mechanizmus nélkül.** A kutató a blokkból felvehet egy családtagot mező-szónak, a naplóba írva, hogy a gyökcsaládból jött; onnan a rendes scan és a B5 viszi tovább. A „jelölt csak kérésre” így nulla új kódot kíván.

Két további megjegyzés:

- **[K] A sorrend magától jó.** A scan a 3. lépés, a mező-hipotézis a 2.; a kutató előbb a saját mezőjét rögzíti, a gyököt utána látja. Ez az előző Fable-válasz elfogadott iránya (DT-F241u, 5. javaslat). A lapon a gyök eredetként álljon, ne jelentésmagyarázatként.
- **[I] Külön alparancs legyen, ne a `scan` kimenetének bővítése.** A `scan`-re három másik szkript hivatkozik (`eszkozok/f110_lekerdez_bemenet.py`, `f92_db_igazolas.py`, `nem_vizsgalt.py`). **[NM]** Nem néztem meg, értelmezik-e a kimenet alakját; ez a végrehajtó technikai kérdése.

## 4. A görög oldal

**Ugyanaz az alak működik, de a családot másképp kell építeni.**

- **[I] A görög Strong-tábla az összetett szavaknál nem ad Strong-számot.** Példa: G1606 ἐκπνέω „εκ, πνεω (nem önálló Strong-számos szócikk)”, ugyanígy G2315 θεόπνευστος, G0404 ἀναψύχω (`konkordancia/Strong_szotar.tsv`). Strong-szám szerint követve ezek kiesnek a családból.
- **[I] A szám szerinti görög család ezért alsó korlát:**

| Szó | Saját vers | Szám szerinti család (tag / új vers) |
|---|---|---|
| G4151 πνεῦμα | 351 | 5 / +28 (G4152 πνευματικός 21) |
| G5590 ψυχή | 96 | 5 / +12 (G5591 ψυχικός 5, G5592 ψῦχος 3, G5593 ψυχρός 3) |

- **[K] A görög családot lemma szerint kell kötni** (ékezet nélkül normalizálva), nem Strong-szám szerint. **[NM]** Nem mértem, hány sor áll ebben a lemmás alakban, és mennyire egyértelmű a lemma-egyezés.
- **[K] A görögben a család közelebb áll a motívumhoz.** Az ANTROP-001 két szava (G4152, G5591) éppen a két főnév képzett rokona [I] (az előző Fable-válasz szerint a motívum szavai: G4151, G4152, G5590, G5591). A ψῦχος és a ψυχρός („hideg”) viszont azt mutatja, hogy a rokonság itt sem jelentés.
- **[I] Görögül nincs OSHL-megfelelő**, ezért a család egyforrású (a Strong-tábláé); a blokk ezt mondja ki. Az eredet sorai: Strong (5 629 sorból 4 268 ad származtatást), Thayer-fej zárójele, LSJ; az LSJ hallgatása jelölve (a ψυχή-nél nem ad eredetet, `naplok/NYELVI_HATTER_ANTROP_HATAS_2026-12-04.md`).
- **[NM]** A Thayer-fej zárójelének gépi kinyerhetőségét nem mértem.

## 5. Ár és ami a halasztással drágul

A becslések nem mértek; a ×1,7 szorzó nincs bennük.

- **Közös kiolvasó és alparancs, héber** (Strong egy lépés, OSHL-gyök és -család, normalizálás, „from”/„compare” szétválasztás, proveniencia, teszt): 1,5–2 session-óra.
- **Görög kiegészítés** (lemma szerinti család, Thayer-fej): 1–1,5 session-óra.
- **A generátor PR** ezután megjelenítés és kapu: [K] kb. 1,5–2 session-óra a mért 2,5–3,5 helyett, mert a normalizálás és a görög kinyerés átkerül a közös kiolvasóba. Az összeg így 4–5,5; a többlet 1,5–2 a csak-generátoros úthoz képest.
- **[K] Párhuzamosítható.** A kiolvasó az `eszkozok/lekerdez.py` mellé kerül, a `lapgen/` fájljait nem írja, ezért nem kell a #1010-re várnia. A generátor PR vár (`naplok/GYOKKOTES_AR_MERES_2026-12-04.md` 3. pont), és a két szál felső korlátja él.

**Mi drágul a halasztással:**

- **[K] Az ANTROP-001 prózája.** Ha előbb íródik meg, és a gyöksorok utána kerülnek a lapra, a próza és a lap nyelvi háttere eltérhet; a javítás egy kézben, az egész prózát újraolvasva megy (0,5–1 session-óra).
- **[K] Ez olcsón megelőzhető az eszköz nélkül.** Az ANTROP-001 négy szavának eredete és családja ebben a válaszban és az integrátor két mérésében megvan; a szerző a próza előtt ezt kapja kézbe (0,2 session-óra). Az eszköz tehát nem előfeltétele az ANTROP-001-nek.
- **[K] Valóban drágul:** minden további, héber hordozójú cikk, amely a blokk nélkül készül. A soron következő ALVIL-001 hordozójánál (H7585) az OSHL-család 4 tag és +166 vers.
- **[K] Nem drágul:** a görög lemma szerinti család; utólag gépileg pótolható.

<!-- JAVASLAT-MUTATO -->
| # | javaslat | mit szolgál | ár session-órában | állapot |
|---|---|---|---|---|
| 1 | A szó eredete egy közös kiolvasó: a scan mellett külön alparancs a kutatónak, a generátor ugyanezt jeleníti meg; motívumonkénti adattábla-másolat nincs | a gyök a próza előtt látszik, és a szabály egy helyen áll (ma az olvasóé a harmadik megvalósítás) | 1,5–2 (héber) | most, az ANTROP-001 előtt, két gépen (DT-F241za) |
| 2 | A gyökcsalád előfordulásai soha nem jönnek maguktól jelöltként; a blokk a tagokat csak versszámmal sorolja | a jelöltnapló nem árad el (medián +28, felső tized +352 vers szavanként; KIRALY-001: +2 073 a 23 jelöltsor mellé) | 0 (az 1. része) | elvetve: a kutatási módszer és a motívum határa nem változik (DT-F241z) |
| 3 | A rokon szó útja a meglévő mező-hipotézis: a kutató naplózva felveszi, onnan rendes scan és minősítés | „jelölt csak kérésre”, új mechanizmus nélkül | 0,2 (egy mondat a menetleírásba) | elvetve: a kutatási módszer és a motívum határa nem változik (DT-F241z) |
| 4 | A blokk forrásonként külön sort ad, rangsor nélkül; a hallgatás kiírva; a címke „közös gyök”, nem „egyezik” | egyik szótár sem vezeti a kutatást; a H5315 fordított iránya nem tűnik el | 0 (az 1. része) | most, az ANTROP-001 előtt, két gépen (DT-F241za) |
| 5 | A normalizáló szabály válassza szét a Strong „from” és „compare” utalását; a lánc a blokkban egy lépés | a Strong-család ne hozzon tulajdonneveket és távoli szavakat (H2416: 24 tag) | 0,3 (az 1. része lehet) | most, az ANTROP-001 előtt, két gépen (DT-F241za) |
| 6 | Görög: ugyanaz az alak, a család lemma szerint kötve, egyforrásúként jelölve; Thayer-fej és LSJ külön sorban | az összetett szavak (ἐκπνέω, θεόπνευστος) ne essenek ki | 1–1,5 | most, az ANTROP-001 előtt, két gépen (DT-F241za) |
| 7 | A generátor PR (DT-F241w) a közös kiolvasóra épüljön, a #1010 után | a lap és a kutató ugyanazt látja | 1,5–2 (a mért 2,5–3,5 helyett) | most, az ANTROP-001 előtt, két gépen (DT-F241za) |
| 8 | Az ANTROP-001 szerzője a próza előtt megkapja a négy szó eredetét és családját a meglévő mérésekből | az előről írt próza nem tér el a lap nyelvi hátterétől; az eszközre nem kell várni | 0,2 | lezárva: a három mérés a 241 P6 bemenete, adat/terv_bemenetek.tsv (DT-F241za) |
| 9 | Ellenőrzés: az integrátor „2 300 egyezik / 364 eltér” mérése kezelte-e a „compare” utalást | a lapra kerülő „eltér” jelölés alapja | 0,3 | lezárva: kezelve, munka nélkül (lent, az állapot-megjegyzésben) |
<!-- /JAVASLAT-MUTATO -->

*Állapot-megjegyzés (az integrátor, 2026-12-04): a 9. javaslat kezelve, munka nélkül: az integrátor mérése (`oshl_gyok.py`) a láncot csak a „from H…” mintán követte (`re.search(r'from (H\d+)', …)`), a „compare H…” utalást nem vette származtatásnak; a „2 300 egyezik / 364 eltér” erre nem érzékeny. Az 1–8. javaslat a szerkesztő döntésére vár.*

*Kiegészítés a 3. javaslathoz (az integrátor, a szerkesztő „igen”-jére, 2026-12-04: a kiegészítés a 3. javaslattal együtt kerüljön elé): a B3-napló indoklása megnevezi, melyik negatív kritériumot hordozza a gyökcsaládból felvett szó; a csak gyökre hivatkozó felvételre gépi jelzés jön (kb. +0,3 session-óra, becslés). Állapot: a 3. javaslattal együtt rád vár.*

*Állapot (az integrátor, 2026-12-04, DT-F241z): a 2. és a 3. javaslat elvetve — a szerkesztő: „csak erről döntöttünk , a motívum határa a kutatási módszer nem változik”; az 1., 4–8. javaslat (a szótári háttér) a szerkesztő döntésére vár; a 9. kezelve (fent).*
