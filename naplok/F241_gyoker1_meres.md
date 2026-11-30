# F241.5b — a 218c 1. gyökér mérése a TEREMT-001-en (D28, D30)

*Készítette: `claude-opus-5-5` (kért: Opus), 2026-11-30. Proveniencia: `scope=TEREMT-001 lexikon2 mérőépítés (main fa8fb23c + #899 a7764f61 + #820 ce14e1ef, három jelölt helyi kerülővel) | forras=KULSO_ATNEZES/meres.py másolata (--alap nélkül), sablon_dontes_v2.tsv, TEREMT001_generatorhibak_mechanizmus.tsv | ts=2026-11-30`.*

**Lelet: a 83 ellenőrzött tételből a #899-cel 25 szűnt meg és 58 maradt meg; a #899 nélküli kontrollon 2 szűnt meg (az alaplapon 1). Az 1. gyökér 45 mérhető tételéből 15 szűnt meg és 30 maradt meg. A 30 okai: (a) 7 · (b) 20 · (c) 0 · (d) 2 · (e) 1.**

## A mérés
- Az alaplap (D27): `F239_U5_elonezet/lexikon/TEREMT-001_TUDOMANYOS.md`. Rajta `--alap` nélkül: 82 megmaradt, 1 megszűnt (O15, a mintája az alapon is [1, 0]).
- A mérőépítés (D28) helyben készült, és nincs commitolva. Három jelölt kerülővel fut: B46 (a DT-F239a-mondat kivéve az Ez 31:15 indoklásából), B19 (H8415, Zsolt 135:6: a BDB-példa nem kerül a tokenre) és a `kizart.py` arány-ága (helyőrző sablonsor). A B46 és a B19 a #820 tétele.
- Kontroll: ugyanez #899 nélkül (main + #820 + a három kerülő). Eredménye 81 megmaradt, 2 megszűnt (O79, O15). A #899 hatása 23 tétel; nincs olyan tétel, amely a kontrollon megszűnt, a #899-cel pedig visszatért.
- Gyökerenkénti bontás (az integrátor újraszámolása, D30): 1. gyökér 15 megszűnt / 30 maradt; 2. gyökér 8 / 13; 3. gyökér 1 / 15.

## (c) rendszerszintű ellenőrzés
A v2 312 `elfogadva` sora mind egyezik a táblával. Kivétel a két D26-sor (`s4.p8.gorog.nincs`, `.rokon`) és a két megszűnt `csonk*` sor. Az átírt sorok régi szövegéből (legalább 20 karakteres statikus darab) a lapon 6 darab látszik, de mind más, át nem írt forrásból jön: a névtábla `irod_adat` neve („LXX-fordítói döntések táblája”), a `vizsgalt_csoport` neve, valamint az `s9.lxx.szokasos` és a `k3.*` közös szövegrésze. **Beépítési hiba nincs.**

## A 30 megmaradt 1. gyökeres tétel
Ok: (a) a szöveg nem a sablontáblában van · (b) a v2 „marad”/„elvetve” döntéssel hagyta · (c) beépítési hiba · (d) a mérőminta hibás vagy túl tág · (e) más gyökér. A sorszám az `adat/lapgen_sablonok.tsv`, ill. az `adat/olvasoi_nevtabla.tsv` sora ezen az ágon.

| tétel | ok | hol | indok |
|---|---|---|---|
| O1 | b | `fej.cim` (sablon 823; v2: marad) | a főcím sablonja „📖 {motivum} — {cim}”, az azonosítót a sablon teszi a címbe |
| O2 | a | névtábla 94 (`azonossag` lexikai → „Szavas motívum: …”) + névtábla 209 (`azonossag_tipus` lexikai → „lexikai”, a Kolofonban) | ugyanarra a fogalomra két név: az egyik a névtábla mondata, a másik a nyers kódérték |
| O3 | e | `adat/motivumok.tsv` 5 (TEREMT-001 `kriterium` mező), `megjelenites/md/eleje.py:89` | a kisbetűs, pont nélküli mondat az adatmező szövege; nyers bemenet (3. gyökér) |
| O9 | b | `jm.t01` (sablon 840; v2: elvetve, a PaRDeS-meghatározások a szerkesztőéi) | a „PaRDeS-gyorsreferencia” belső dokumentumra utal |
| O11 | b | `jm.t12` (sablon 851; v2: elvetve) | „az adatséma szerint” |
| O14 | a | névtábla 37 (`szotari_pont` 2 „Mélységi szócikk”), 100 (mondatközi alak) | a pont neve a névtáblában áll |
| O16 | b | `jm.t27` (sablon 866; v2: elvetve) | „a szócikk készítőinek szól” |
| O17 | b | `jm.t28` (sablon 867; v2: elvetve) | belső munkafolyamat leírása |
| O26 | b | `d14.bontas` (sablon 185; v2: marad) | egyetlen részből álló bontásnál a mondat önmagát mondja; az egyrészes esetre nincs sablonsor |
| O29 | a | névtábla 15 (`megbizhatosag` közepes → „közepes”), a cellát az `e2.megb_cella` rakja össze (`megjelenites/md/elofordulas.py:207`); `d15.hataresetek` (194) és `s6.min.fok.kozepes` (586) v2: marad | a kódérték olvasói neve azonos a kulccsal (D12: identitás-sor) |
| O33 | a | `megjelenites/md/iro.py:52` (a lábjegyzetjel „{szakasz}.{sorszám}”) | a jegyzetszámozás kódból jön, és egybeesik az alpont számával |
| O37 | a | névtábla 14–18 (`megbizhatosag`, `azonositas_modja` identitás-sorai) + `elofordulas.py:207` | „magas · szó-szintű-gépi”: kódérték olvasói név nélkül |
| O39 | b | `e2.jm.nincs_lekepezve` (sablon 103; v2: elvetve, „a szerkesztői jelölés kiesett”) | belső állapotjelzés a lábjegyzetben |
| O58 | b | `cim.szocikkek.nyelv.gorog` (224; v2: „elfogadva”, de a szöveg változatlan), `s4.p6.gorog` (549; v2: marad) | Strong-szám a címben; „szavai ((…))” kettős zárójel egyetlen szóra |
| O59 | b | `s4.att.tars.heberul` (221; v2: marad) | a görög szó sorában a „Görög szó a Septuaginta …” oszlopban „héberül: …” áll; az `s4.att.bevezeto` része megszűnt |
| O85 | b | `kolofon.hatokor.alap` (914; v2: elvetve, „hivatkozás célja megváltozott”) | „nem negatív lelet”; a két cím-találat megszűnt |
| O86 | a | névtábla 56 (`forras` B70 „a tematikus index döntései”) | a belső tábla neve a névtáblából; a „(0 tiltott téma)” megszűnt |
| O90 | d | `adat/licencek.tsv` 68 (Karoli_KH_MEK, `kotelezo_megjeloles`) a Kolofon forráslistájában | az eredeti hiba (az `s6.hatokor` magyarázatlan „MEK 00161”-e és „15 olvasói szavazat”-a) megszűnt; a maradék találat a Kolofon kötelező forrásmegjelölése, ahol a MEK teljes neve áll |
| O95 | b | `s8.motivum` (683; v2: marad) „{motivum}” mint link-felirat, `megjelenites/md/kapcsolatok.py:172` | a 8. szakasz táblájában a motívum neve helyett az azonosító |
| O96 | b | `s8.hatokor` (674; v2: elvetve, „forrásmegjelölés kiesett; a szerkesztői jelölés kiesett”) | „beépített motívumközi döntés” |
| O99 | b | `s9.osz.bevezeto` (698; v2: elvetve, „paraméter sérült”) | szétesett mondat a lánc kulcsszaváról |
| O101 | b | `s9.osz.lab` (764), `s9.usz.lab` (794) (v2: elvetve, „paraméter sérült”) | „(n/N)”, „40% alatt …” |
| O103 | b | `s9.tanu.forras.*` (809–813; v2: elvetve, „a forrás saját neve és licence”) | „lekérdezve: {datum}” a tanú-cellában |
| O108 | b | `s9.tanu.glossa` (815; v2: elvetve, „kiesett a licenc”) + a Glossa sora a tanútáblában (kód) | „ugyanezt a kapcsolatot” |
| O109 | b | `res.szakirodalom.hiany` (882; v2: elvetve, „a keresés forrása kiesett”) | keresési napló a Szakirodalom helyén |
| O110 | b | `irod.hogyan` (885; v2: marad), `kolofon.hogyan.kiadatlan` (910; v2: elvetve, F0.49) | a „még nem idézhető” döntött szöveg (F0.49) |
| O113 | a | névtábla 180 (`irod_adat` adat/funkcio_kapcsolok.tsv „Funkciókapcsolók táblája”) | belső munkatábla neve forrásként; a „(közkincs) (közkincs)” megszűnt |
| O116 | b | `kolofon.modszer` (912; v2: elvetve, „jóváhagyott módszertani állítás”) | „hangerő”, „keltezési réteg” magyarázat nélkül |
| O117 | b | `kolofon.megjeloles.lsj` (961), `.tw` (959) (v2: elvetve, „licencmegjelölés: jogi szöveg”; a tw a szerkesztő kivétele; az LSJ-mondat a D21–D22 döntése) | „`lexica` repó”, „lexikonoldal” |
| O119 | d | `d12.forrassorok` (158), `d13.melleklet.*`, `kapcsolatok.py:172` | a minta csak a link célját (`…_KIZARASOK.md`, `…_TUDOMANYOS.md`) találja el, a látható szövegben nincs fájlnév; hogy a cél működik-e az olvasóban, az az olvasó dolga |

**Összesítés:**
- (a) 7: O2 O14 O29 O33 O37 O86 O113. Ötöt a névtábla hoz, ebből három az identitás-sor (olvasói név = kulcs); kettőt a kód.
- (b) 20: O1 O9 O11 O16 O17 O26 O39 O58 O59 O85 O95 O96 O99 O101 O103 O108 O109 O110 O116 O117. Ebből 15 „elvetve” (az O110-nél a két sor egyike „marad”). Az elvetés oka: a javasolt átírás paramétert, forrásmegjelölést, licencet vagy jóváhagyott szöveget sértett. További 5 „marad”, vagy változatlan szöveggel „elfogadva”: O1 O26 O58 O59 O95.
- (c) 0.
- (d) 2: O90 O119.
- (e) 1: O3.

**(d) jelölés:** az O90 és az O119 a mérőmintában túl tág. A minták a `KULSO_ATNEZES`-ben vannak, a repón kívül, ezért itt csak jelöljük őket; a mintát az integrátor javítja. A két tétel hibája valójában megszűnt (O90), ill. a látható szövegben nincs jelen (O119).

## (b) javaslatlista a szerkesztőnek (régi szöveg / javasolt új)
*A jóváhagyás előtt egyetlen sor sem változik. A javaslat az elvetés indokát megtartja: a paraméterek, a forrásmegjelölés, a licenc és a szerkesztői jelölés marad.*

| tétel | kulcs | régi | javasolt új | megjegyzés |
|---|---|---|---|---|
| O1 | `fej.cim` | 📖 {motivum} — {cim} | 📖 {cim} | az azonosító a Kolofonban marad |
| O9 | `jm.t01` | **PaRDeS-szintek** (a PaRDeS-gyorsreferencia): | **PaRDeS-szintek:** | a négy meghatározás (a szerkesztőé) változatlan |
| O11 | `jm.t12` | **Funkció:** a vers szerepe a motívum ívében — az adatséma szerint | **Funkció:** a vers szerepe a motívum ívében — | a folytatás (jm.t13, „szabad szöveg (nincs zárt értékkészlet) …”) is átírandó: „szabad megnevezés, nincs előre rögzített listája; az alábbi táblákban a motívum szerkesztője által rögzített megnevezés áll.” |
| O16 | `jm.t27` | mondat a szócikk készítőinek szól. | mondat a forrásokat és a mérés módját adja meg; olvasáskor átugorható. | a jm.t26 („az alatta álló dőlt, technikai”) marad |
| O17 | `jm.t28` | **Forrásmegjelölés** (…): melyik adattáblából vagy lekérdezésből és mikor | **Forrásmegjelölés** (dőlt sor vagy a tábla alatti jegyzet, „forrás: …” alakú): honnan és mikor | a „kézi szerkesztés” mondata marad; a folytatásból „rejtett megjegyzésként” → „a szócikk forrásszövegében” |
| O26 | `d14.bontas` + új `d14.bontas.egy` | {n} hely: {reszek} | (új sor, egy résznél) „mind a {n} hely {resz}” → „mind a 8 hely az Újszövetségben” | kódváltozás: a `_hely_bontas` egyrészes ága |
| O39 | `e2.jm.nincs_lekepezve` | a szerkesztői jelentésszám nincs leképezve a szótár tagolására | a szerkesztő által rögzített jelentés a szótár szakaszai közül egyikkel sem azonosítható | a „szerkesztő” jelölése megmarad |
| O58 | `cim.szocikkek.nyelv.gorog` / `.heber` | Görög szavak: {strongok} | (egy szónál) Görög szó: {szo} · (több szónál) Görög szavak: {szavak} — a szó alakja kiejtéssel, a Strong-szám a táblában marad | kódváltozás: a paraméter `lathato` lesz |
| O58 | `s4.p6.gorog`, `.csalad_nelkul` | A motívum görög szavai ({szavak}) az ószövetségi … | A motívum görög szavai — {szavak} — az ószövetségi …; egy szónál új sor: „A motívum görög szava, {szo}, az ószövetségi …” | a kettős zárójel megszűnik |
| O59 | `s4.att.tars.heberul` | héberül: {szo} · {n} vers | héber megfelelője: {szo} · {n} vers | vagy az oszlopfej általánosítása: „Megfelelő a másik nyelven (közös versek)” |
| O85 | `kolofon.hatokor.alap` | … az a módszer határa, nem negatív lelet ([…](…)). | … az a módszer határa, nem azt jelenti, hogy ilyen párhuzam nincs ([…](…)). | a hivatkozás célja változatlan |
| O95 | `s8.motivum` | {motivum} | {nev} (a motívum olvasói neve a `motivumok.tsv` `ui_cimke` mezőjéből, pl. „Hádész/Seol”) | kódváltozás; a link célja marad |
| O96 | `s8.hatokor` | … (forrás: a motívumközi kapcsolatok táblája) (minden sor mögött beépített motívumközi döntés áll, szerkesztői döntés, {datum}); … | … (forrás: a motívumközi kapcsolatok táblája; minden sort a szerkesztő hagyott jóvá, {datum}); … | a forrás és a szerkesztői jelölés marad |
| O99 | `s9.osz.bevezeto`, `.egyverses` | A lánc {n} kulcsszava a motívum helyeit összekötő egyes héber szavak, soronként egy ({d}.{p} teljes szólistája …) | A táblázat a lánc {n} kulcsszavát sorolja fel, soronként egyet: ezek a héber szavak kötik össze a motívum helyeit ({d}.{p} teljes szólistája …) | minden paraméter marad |
| O101 | `s9.osz.lab` | … (n/N) … {r}% alatt a láncban választott szó (félkövér) … | … (például 3/3: a lánc mindhárom versében) … {r}%-nál ritkábban: a fordító a láncban külön választotta a szót (félkövér) … | a licencek és a forrásmegjelölés változatlanok; az `s9.usz.lab` „(n/N)”-je ugyanígy |
| O103 | `s9.tanu.forras.*` | Chain Lineage Browser (Blidstein és mtsai), lekérdezve: {datum} | Chain Lineage Browser (Blidstein és mtsai), {datum} | a forrásnév és a licenc marad; csak a „lekérdezve:” szó megy el |
| O108 | `s9.tanu.glossa` | … ahol jegyzete ugyanezt a kapcsolatot mondja ki. | … ahol jegyzete a vers és a motívum kapcsolatát ugyanúgy mondja ki, mint a táblázat sora. | a licenc (közkincs) marad; a Glossa sorában a kor-oszlop üres (kód és adat: a kor forrásból kerül be, emlékezetből nem) |
| O109 | `res.szakirodalom.hiany` | *Szakirodalom:* {osszefoglalo} (Keresve: OpenAlex, Crossref, {datum}.) | *Szakirodalom:* {osszefoglalo} *(A keresés az OpenAlex és a Crossref adatbázisában történt, {datum}.)* | a keresés forrása marad |
| O110 | `irod.hogyan`, `kolofon.hogyan.kiadatlan` | — | javaslat nélkül: a „még nem idézhető” az F0.49 döntése; kérdés a szerkesztőhöz, hogy az `irod.hogyan` maradjon-e kiadatlan lapon | döntött szöveg |
| O116 | `kolofon.modszer` | … a hangerőt (a közös szavak és szópárok) … keltezési réteg nincs. | … a „hangerőt” (mennyire hallható a visszhang: a közös szavak és szópárok) … mert az ókori közel-keleti összehasonlító anyag és a szövegek keltezése nincs a munkában. | jóváhagyott módszertani állítás, ezért csak a két kifejezés magyarázata kerül bele |
| O117 | `kolofon.megjeloles.lsj`, `.tw` | — | javaslat nélkül: jogi licencszöveg (D21–D22, a tw a szerkesztő kivétele) | a mérőminta e két sorra a (d) felé hajlik; a szerkesztő dönt |

## A 0. kapu (kiegészítő mérés; mindhárom lapon ugyanazzal a kapukóddal)
Alaplap 5 BUKÁS / 21 FIGY · kontroll 6 / 25 · #899-cel 6 / 21 (az 5d9573d2 KOLOFON-javítás után; előtte 7 BUKÁS). A régi laphoz képest a LISTA_NEVELO 1-ről 3-ra nő („az ősóceán, …” az 1. tábla Jelentés-cellájában); ez a kontrollon is így van, tehát nem a #899 okozza. A #899-cel új: ATIRAS_VALT 1 FIGY („abüsszón” / „abüsszon”).

## Javaslat: a `kizart.py` arány-ága (generátorhiány; a szöveget a szerkesztő hagyja jóvá)
Ha a vizsgált/hely arány kerekítve legfeljebb 10, a generátor ValueError-ral megáll; a régi TEREMT-001 lapon itt nincs arány-mondat. (A) `k3.kov.szorzo`: „{szorzo} vers került vizsgálat alá, mint ahány hely a motívumhoz tartozik ({v}, illetve {n})”, a szorzó fokozatonként saját sorral (a régi `_szorzo`). (B) 10-szeres arány alatt nincs arány-mondat.

## A D32–D36 utáni mérés (2026-11-30, ugyanazzal a mérőépítéssel: #899 70676f48 + #820 + a B46/B19 kerülő; a `kizart.py` kerülője megszűnt, a D32 (B) a kódban)
**Lelet: a 83 ellenőrzött tételből 43 szűnt meg és 40 maradt meg (előtte 25/58). Visszatérő tétel nincs. Az 1. gyökér 30 maradékából 13 maradt meg: (a) 7 · (d) 3 · elvetve 2 · (e) 1.**
- Megszűnt a jóváhagyott 18-ból 17: O1 O9 O11 O16 O17 O26 O39 O58 O59 O85 O95 O96 O99 O103 O108 O109 O116. A 30-on kívül is megszűnt egy: O10.
- Megmaradt: (a) O2 O14 O29 O33 O37 O86 O113 · (d) O90 O119 és **O101**: a minta „40% alatt” része a D35-ben jóváhagyott szövegben szándékosan áll, az „(n/N)” része megszűnt · elvetve (D34) O110 O117 · (e) O3.
- 0. kapu (mindegyik lapon a mai ágbeli kapukóddal): alaplap 7 BUKÁS / 11 FIGY · kontroll 8/11 · 1. gyökér 8/7 · D34 után 8/7. A régi laphoz képest egyetlen nőtt kategória a LISTA_NEVELO (1 → 3); ez a kontrollon is így van, a besorolását az integrátor végzi. A D34 egyik kategóriát sem növelte. A főcím változása (O1) miatt a MOTIVUM_ID 2 → 3 lett volna (a „Hogyan idézd” saját azonosítója); a kapu ezért a saját azonosítót a GENERÁLT-fejlécből is olvassa (c29a52cc).
