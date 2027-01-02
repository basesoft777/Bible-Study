# `adat/` — séma

**Verzió:** v1 — 2026.09.13
**Forrás:** `ATALAKITASI_TERV.md.md` 1.A pont (tábla-lista), 4.2 (proveniencia), 4.5 (gerinc-elem), 4.6 (gate-mezők), 4.7 (Károli-join)
**Fázis:** F1.2

Ez a réteg a **kanonikus igazságforrás**. A `tematikus_lezart/`, `genezis/`, `motivumlog/`
és `lexikon/` kimenetei ebből generálódnak vagy ehhez igazodnak. Ha egy tény itt és egy
markdown-fájlban ellentmond, **ez a tábla az irányadó**. Az adat egy irányba mozog: l. a 3. szakasz
9. szabályát (DT28).

A kilenc tábla (és a modell-kimenetű `karoli_strong/` táblapár, 2.20, valamint a belőle származtatott `karoli_variancia.tsv`, 2.24) és a hozzájuk tartozó kulcs:

| Fájl | Kulcs | Ki írja |
|---|---|---|
| `motivumok.tsv` | `id` | `betolt.py` / kézzel, validálva |
| `elofordulasok.tsv` | `id` + `igehely` | `betolt.py`, jelöltből előléptetve |
| `kapcsolatok.tsv` | `forras_igehely` + `cel_igehely` + `id` | `betolt.py` / kézzel |
| `jeloltek.tsv` | `id` + `igehely` + `jelolt_tipus` + `cel_id` (a `kapcsolat`-nál `cel_igehely`, a tanulmány-jelöltnél `targy`; 2.4) | `lekerdez.py` írja, ember minősíti |
| `jelentespont_olvasat.tsv` | `strong` + `igehely` | kézzel, `beépítve` `jelentespont` jelöltből előléptetve (2.109) |
| `lexikon_hivatkozasok.tsv` | `strong` + `entry_id` + `jelentes_szam` | `betolt.py` |
| `datasetek.tsv` | `study_tipus` + `dataset` | kézzel (policy-tábla) |
| `grammatikai_strongok.tsv` | `strong` | **generált** — `eszkozok/grammatikai_strongok_general.py` |
| `auditok.tsv` | nincs (l. 2.9) | a `lekerdez.py` proveniencia-sora; `--naplo ID --lepes KÓD` esetén maga a lekérdező fűzi hozzá (l. 2.9) |
| `licencek.tsv` | `dataset` | kézzel (leltár, F24) |
| `dontes_hatas.tsv` | `dontes_forras` + `erintett_fajl` + `tilos_minta` | kézzel (F51, 2.21) |
| `karoli_strong/parok_<könyv>.tsv`, `karoli_strong/szavak_<könyv>.tsv` | `vers` + `hu_sorszam` + `er_sorszam` / `vers` + `oldal` + `sorszam` | **generált** (modell-kimenet, javaslat) — `eszkozok/karoli_strong/egyesit.py` (2.20, F22) |
| `karoli_variancia.tsv` | `tipus` + `konyv` + `kulcs` + `ertek` + `bizonyossag` (+ `id` + `igehely` a `megerosites` sornál) | **generált** — `eszkozok/karoli_ellenorzes.py --variancia` (2.24, F65) |
| `karoli_strong/nem_tr_parositott.tsv` | `vers` + `er_sorszam` | **generált** — `eszkozok/karoli_strong/nem_tr_lista.py` (2.20, F22 D45) |
| `kiadasok.tsv` | `id` + `kiadas` | kézzel / a `/kiadas` 5. lépése (2.46) |
| `lap_atnezesek.tsv` | `id` + `lap_commit` | kézzel, a felhasználó szavával (2.48) |
| `lap_javitasok.tsv` | `id` + `hely` + `datum` | a `/lap-javit` parancs, a jóváhagyó szavával (2.49) |
| `lap_befagyasztas.tsv` | `id` | kézzel, a felhasználó döntésével (2.59) |
| `lap_kuszob.tsv` | `id` | **generált** — `eszkozok/kuszob.py --ir` (2.85, DT1036) |
| `sablon_osztalykapu_ismert.tsv` | `kulcs` + `szabaly` | félgenerált — `eszkozok/sablon_osztalykapu.py --ismert-ir`, az `ok` kézzel (2.86, F275) |
| `lapgen_helyszam.tsv` | `lap` + `forrasosztaly` + `sulyossag` | félgenerált — `eszkozok/lapgen_helyszam.py --ir`, az `ok` kézzel (2.87, F282) |
| `visszaeses_elfogadas.tsv` | `id` + `kategoria` | kézzel, az integrátor vagy a szerkesztő döntésével (2.76) |

---

## 1. Közös típusok

Ezek minden táblára érvényesek. Egy mező típusa a 2. szakaszban erre hivatkozik.

### 1.1 `IGEHELY` — a legfontosabb közös típus

**Kanonikus alak: magyar rövidítés + szóköz + fejezet + kettőspont + vers.**

```
1Móz 3:16      Mt 24:38      Zsolt 110:4      1Krón 4:40
```

Ez **döntés, nem megfigyelés** — a repóban ma két formátum él egymás mellett:

| Alak | Hol | Példa |
|---|---|---|
| **magyar kanonikus** (ez a séma alakja) | `TAHOT_kivonat.tsv`, `TAGNT_kivonat.tsv`, `TSK_kereszthivatkozasok.tsv`, `Karoli_1908.tsv`, `LXX_OS/*.tsv` (`igehely_karoli` oszlop) | `1Móz 1:1` |
| STEPBible-pontozott | `Karoli_kereszthivatkozasok.tsv`, `Karoli_Strong_kivonat.tsv`, `TIPNR_kivonat.tsv` | `Gen.1.1` |

Az `adat/` réteg **kizárólag a magyar kanonikus alakot** használja. Indok: a `lekerdez.py`
öt determinisztikus lépése (gerinc, scan, kollokáció, igealak, LXX-híd) mind olyan
datasetet olvas, amely már ebben az alakban áll, és a tanulmányok szövege is ezt írja.
A másik három dataset felé a `konkordancia/Konyv_normalizalo_tabla.tsv` (66 könyv,
STEPBible-rövidítés ↔ magyar rövidítés ↔ teljes név) oda-vissza konvertál.

*Következmény, amit az F2-nek kezelnie kell:* a `karoli` és a `tsk` parancs bemenete és
kimenete között normalizálási lépés áll. Ez nem opcionális kényelmi funkció — normalizálás
nélkül a `Karoli_kereszthivatkozasok.tsv` és a `TAHOT_kivonat.tsv` **néma nem-találatot** ad
ugyanarra a versre.

**Vers-tartomány** kötőjellel, a második tagon könyvnév nélkül, ha azonos: `1Móz 6:1-8`.
Fejezeten átnyúló tartomány mindkét tagot kiírja: `1Móz 4:25-5:32`.

### 1.2 `STRONG`

`H` vagy `G` + **négy számjegy, balról nullázva**: `H0779`, `H8415`, `G0086`.
A nullázás kötelező — `H779` nem érvényes érték, mert a datasetek rendezése így rendezi.
Több Strong-szám egy cellában: `+` jellel, sorrendben (`G0934+G2406`).
G-kiegészítő kód: `G` + öt számjegy, nem nullával kezdődik (TAGNT, pl. `G20447`).

**A TIPNR betűutótagja (F88, DT111).** A `TIPNR_kivonat.tsv` a Strong-számhoz egyértelműsítő
betűt fűz: a **nagybetű** (`G2424G` Jézus, `G2424H` Barabbás, `H3063G` Júda, `H3063N` Júdea)
személyt/entitást különböztet meg egy lexémán belül, nem jelentésváltozatot; a **kisbetű**
(`H5838z`) ugyanígy utótag. Ez nem SEMA 1.2 alak, a `strong_util.strong_normalizal()` hibaként
elutasítja (alapérték: `utotag='tilt'`). A `pardes.db` TIPNR-betöltője kifejezett szabállyal
(`sqlite_epit.tipnr_strong_szetvalaszt`) levágja: a `tipnr.strong` az **alapszámot** (SEMA 1.2
alak) hordozza, így a `token_strong` kulcsán illeszkedik; az utótag a `tipnr.utotag`
oszlopba kerül (utótag nélküli soron üres); a teljes eredeti érték a `tipnr.strong_nyers`-ben
marad. Amit a levágás után sem lehet normalizálni, a `normalizalas_jelentes`-be kerül.

### 1.3 `DATUM`

`ÉÉÉÉ.HH.NN` (`2026.09.13`). Relatív dátum (*„tegnap", „a múlt héten"*) nem írható be.

### 1.4 `PARDES_SZINT`

Zárt értékkészlet: `Pshat` | `Remez` | `Drash` | `Sod`.
Több szint egy cellában `/` jellel (`Remez/Drash`). Üres, ha a sor nem PaRDeS-besorolt.

### 1.5 `PROVENIENCIA` — a terv 4.2 pontja

A `lekerdez.py` minden futása kiírja a saját provenienciáját, és **az a sor kerül a mezőbe,
szó szerint**, szerkesztés nélkül:

```
scope=OT-full | forras=TAHOT_kivonat.tsv | strong=H6093 | n=3 | ts=2026-09-11T14:22Z
```

Kötelező kulcsok: `scope`, `forras`, `ts`. A `scope` megengedett értékei:
`OT-full` | `NT-full` | `OT+NT-full` | `LXX-39` | `range:<igehely-tartomány>` | `manual`.

**A `manual` érték jelentése:** az állítás nem lekérdezésből származik. Ez nem tiltott, de
**greppelhető**, és a Minőségi kapu értelmezésként, nem ténymegállapításként kezeli.
Üres proveniencia-mező ugyanezt jelenti, csak jelöletlenül — ezért a `manual` a helyes
kitöltés, nem az üresen hagyás.

*Miért ez a terv legfontosabb egyetlen eleme:* két dokumentált incidens ugyanabból a
hibaosztályból származott — egy „🔍 STEPBible-ellenőrizve" sor lekérdezés nélkül, és egy
Gen 1-11-re szűkített scan „teljes"-nek címkézve. Fegyelmi szabály ezt nem oldja meg;
az a mező igen, amelyet nem az ember tölt ki.

### 1.6 `MEGBIZHATOSAG`

Zárt: `magas` | `közepes` | `alacsony`.
*Mért kiindulás (2026.09.13):* a `Karoli_Strong_kivonat.tsv` 227 sorából 222 `magas`, 5 `közepes`.

### 1.7 `AZONOSITAS_MODJA`

Zárt: `tartalom-alapú` | `szó-szintű-gépi` | `szó-szintű-tagged` | `interlineáris-gloss` | `kikövetkeztetett`.

- `tartalom-alapú` — a tanulmány írója a Károli-szöveget olvasva rendelte a szót a Strong-számhoz.
- `szó-szintű-gépi` (DT-M2, F65) — a #22 gépi Károli–Strong párosításából (`adat/karoli_strong/parok_<könyv>.tsv`) megerősített sor. **Csak `magas` bizonyosságú pár igazolhatja**, és csak ha a sor minden Strongja szerepel a `karoli_szo` szavainak gépi párjai között ugyanazon a versen; a sor saját proveniencia-sora az `adat/karoli_variancia.tsv` `megerosites` sorában áll (2.24). A gépi párosítás modell-kimenet: a mód a *azonosítás módját* mondja, nem „ellenőrizve” minősítést.
- `szó-szintű-tagged` — esetleges kiadói, kézzel taggelt Károli-szövegnek fenntartva; ma nincs ilyen forrás.

*Mért kiindulás:* a 2026.09.13-i 227 join-sor mind `tartalom-alapú` volt. A #22 szó-szintű, gépi párosítást ad könyvenként, ezért az a korábbi mondat, hogy a projektnek nincs és nem is lesz szó-szintű Strong-taggelt Károlija, **elavult** (zárt licenc: kiadói tagged szöveg tényleg nincs; gépi párosítás van). Az átállítás szabálya (F65, DT104): csak az `azonositas_modja` vált; a `karoli_szo`, a `megbizhatosag` és a `proveniencia` marad.

---

### 1.8 `IGAZOLAS` — a D25 szerinti szétválasztás

Zárt értékkészlet: `TAHOT-igazolt` | `TAHOT-hatokoron-kivul` | `nincs`.

**Miért külön mező, és nem a provenienciában:** a proveniencia arra válaszol, *honnan
származik az állítás*; az igazolás arra, hogy *megerősítette-e valami*. A kettő
független. Egy retroaktívan betöltött study-sor provenienciája jogosan `manual` (az
állítás a kézzel írt tanulmányból jön), miközben a Strong-hozzárendelését a
TAHOT-visszakeresés tételesen igazolta — ez nem teszi a sort lekérdezés-eredménnyé,
de nem is puszta értelmezés.

Az F3 betöltői ezt eleinte a proveniencia-stringbe írták (`talalat=IGAZOLVA`,
`strong_vart=…`), ami két hibát okozott: nem szabványos kulcsokat vitt egy olyan
mezőbe, amelyet az 1.5 szerint a `lekerdez.py` ír szó szerint, és a 3.3 kényszert
értelmezhetetlenné tette (a sor egyszerre lett volna értelmezés és igazolt tény).
A szétválasztást az `eszkozok/igazolas_migracio.py` végezte el; a `strong_vart`
eldobásra került, mert mind a 138 soron azonos volt a `strong` oszloppal.

**A 3.3 kényszer ettől nem gyengül:** `manual` proveniencia esetén a sor továbbra is
értelmezésként jelölendő a generált kimenetben. Az `igazolas` mező ehhez *hozzátesz*
egy külön állítást, nem vonja vissza.

---

## 2. Táblák

### 2.1 `motivumok.tsv` — motívum-törzstábla

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `id` | `TÉMAKÓD-NNN` | ✔ | A `motivumlog/Motivum_azonosito_sema_javaslat.md` v3 szerint. Témakódok: `TEREMT`, `ALVIL`, `ISTENTISZT`, `HODIT`, `ANTROP`, `MENNY`, `KIRALY`, `HAMART`, `SZOVETS` — **nyitott lista**, új kód felvehető. |
| `cim` | szabad szöveg | ✔ | Teljes név, pl. *Isten képmása (celem/eikón) motívum*. |
| `ui_cimke` | szabad szöveg, ≤ 24 karakter | ✔ | Rövid megjelenítési címke. |
| `tema` | szabad szöveg | | Szisztematikus locus, **opcionális** és **többértékű** (`Antropológia + Krisztológia`). A v3 séma szándékosan választotta el az `id`-tól: 3 motívumnál a dogmatikai besorolás nem egyértelmű vagy nem releváns. |
| `pardes_szint` | `PARDES_SZINT` | | A motívum súlypontja. |
| `statusz` | zárt | ✔ | `feldolgozás alatt` \| `publikálható` \| `véglegesített` — l. 2.1.1. |
| `statusz_verzio` | `v<N>` | ✔ | Pl. `v3`. |
| `statusz_datum` | `DATUM` | ✔ | A státusz felvételének napja. |
| `azonossag_tipusa` | zárt | ✔ | `lexikai` \| `formulaikus` \| `referenciális` \| `fogalmi` \| `strukturális` — a 4.6 gate 1. kérdése. |
| `negativ_kriterium` | szabad szöveg | ✔ | *Mi az a minimális jegy, amely nélkül egy igehely NEM tartozik ide?* A 4.6 gate 2. kérdése. Üresen hagyni nem szabad: **a határt a kizárások rajzolják meg, nem a meghatározás.** |
| `folerendelt_fogalom` | szabad szöveg | ✔ | Az a tágabb kategória, amely felé a motívum hígulni fog (HAMART-001: *a bűn / hamartológia általában*). Minden új sornál egyetlen kérdés: *csak ezen keresztül tartozik ide?* Ha igen, kizárandó. |
| `sablon_verzio` | `v<N>` vagy `v<N> részleges (érintett: …)` | | A megfelelőségi kör eredménye — l. az F5.2 szabályt. Teljes `v<N>` csak akkor írható, ha az ellenőrzés **minden** szakaszra lefutott. |
| `forras_study` | fájlút | | Pl. `tematikus_lezart/Rafaim_tematikus.md`. Több érték `;` jellel. |
| `meghatarozas` | szabad szöveg, 1–2 mondat | | A motívum olvasói meghatározása: mi a motívum, mért állítással; nem a cím, nem az azonosság típusa, és nem a negatív kritérium ismétlése. A lap elején („A motívum.”) és a Kolofon azonosító táblájában („Meghatározás”) áll; üres értéknél a generátor nem ír semmit (a régi lapok nem változnak). Az új szerkezetű lapon kötelező (olvasói kapu MEGHATAROZAS). Lap-javit HAMART-001, a felhasználó: „hiányolom a motívum definíciót”. |

#### 2.1.1 A háromértékű státusz

| Érték | Mit jelent |
|---|---|
| `feldolgozás alatt` | A motívum nyitott; jelöltjei minősítetlenek lehetnek. |
| `publikálható` | A tanulmány megírva és kapuzva, de **új lexikai bizonyíték vagy szerkesztői szándék egyaránt újranyithatja**. |
| `véglegesített` | **Csak új lexikai bizonyíték nyithatja újra, szerkesztői szándék nem.** |

*Miért váltja ez a mai „LEZÁRVA" címkét:* tizenhat motívum van ma így jelölve, közben a
Melkizedek a 08.22-i „lezárás" után 09.08-09-én bővült, a Segítségül hívni kétszer is.
A címke tehát nem jelentett semmit. A hármas skála mellett mérhetővé válik, **hányszor
nyílt újra egy tanulmány** — ami a küszöb-kritérium minőségének mérőszáma.

### 2.2 `elofordulasok.tsv` — a motívum igehelyei

Kulcs: `id` + `igehely`. **Ide csak a `jeloltek.tsv`-ből, `dontes=beépítve` értékkel
előléptetett sor kerülhet** (adatáramlási szabály 2: nincs közvetlen út a keresésből a
study táblázatába).

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `id` | motívum-id | ✔ | Idegen kulcs a `motivumok.tsv`-re. |
| `igehely` | `IGEHELY` | ✔ | |
| `kapcsolodas` | szabad szöveg | ✔ | Mi köti ide ezt a verset. |
| `pardes_szint` | `PARDES_SZINT` | | |
| `funkcio` | szabad szöveg | | A vers szerepe a motívum ívében. A 4.6 gate 3. kérdésének adata: ha egy igehely két motívumhoz tartozik, **a funkciónak különböznie kell**. |
| `gerinc_elem` | szabad szöveg | ✔ | **Melyik gerinc-elemen lóg ez a sor** — Strong-szám, kollokáció-pár vagy LXX-híd megnevezve (`H8415`, `málé+chámász`, `LXX:ᾅδης←H7585`). Ha egy sor nem tudja megnevezni a horgonyát, **a `jeloltek.tsv`-ben marad**. L. 2.2.1. |
| `strong` | `STRONG` | | Üres, ha a sor nem lexikai horgonyon áll (strukturális motívumnál ez normális). |
| `lexikon_szotar` | zárt: a 2.5 `szotar` értékkészlete | | Melyik szótár jelentésére hivatkozik a sor. Kötelező, ha `lexikon_entry_id` ki van töltve. |
| `lexikon_entry_id` | szabad szöveg | | A szócikk azonosítója az adott szótár kulcsa szerint (l. 2.5). |
| `jelentes_szam` | **union** | | L. 2.2.2 — ez a mező a 3.8-as nyitott tétel lezárása. A `lexikon_szotar` + `lexikon_entry_id` + `jelentes_szam` hármas a `lexikon_hivatkozasok.tsv` kulcsára mutat (2.5). |
| `jelentes_en` | szabad szöveg | | A szótári jelentés eredetiben. |
| `jelentes_hu` | szabad szöveg | | Magyar fordítása. |
| `karoli_szo` | szabad szöveg | | A Károli-szóalak ezen a helyen. **Öröklődik a `jeloltek.tsv` azonos kulcsú sorából.** |
| `azonositas_modja` | `AZONOSITAS_MODJA` | | Kötelező, ha `karoli_szo` ki van töltve. |
| `megbizhatosag` | `MEGBIZHATOSAG` | | Kötelező, ha `karoli_szo` ki van töltve. |
| `proveniencia` | `PROVENIENCIA` | ✔ | L. 1.5. |
| `igazolas` | `IGAZOLAS` | ✔ | Megerősítette-e lekérdezés ezt a sort. L. 1.8. |
| `fo_elofordulas` | szabad szöveg — **csoportkulcs, nem igen/nem** | | A naplóban (`PaRDeS_motivumok.md`) megnevezett "fő előfordulás" saját szövege, szó szerint (pl. `2Móz 15:5,8`, `1Móz 6:1-4`). Üres, ha a sor nem tartozik fő előforduláshoz. L. 2.2.3. |
| `felmerult_tanulmany` | szabad szöveg | | A study 1. pontja "PaRDeS-szint, ahol felmerült" oszlopának a szint utáni része, szó szerint. Üres, ha a study táblázata nem tartalmaz ilyen oszlopot, vagy a sor csak a szintet ismétli. |
| `forras_tanulmany` | repó-relatív fájlút | | A tanulmányfájl, amelyben a sor lelete felmerült (pl. `genezis/1Moz_3v7-24_bovitett.md`): a generált visszamutató link forrása (DT66 (a) 5., DT250). Az utolsó oszlop (a DT183 mintájára, #11 S2). Csak létező, repón belüli fájlra mutathat, előtag (`./`) és visszalépés (`..`) nélkül, `/` elválasztóval (CI: E31, HIBA; a fejlécet az `ellenoriz.py` 16. szabálya nézi). Üres érték: nincs rögzített forrástanulmány, **nem negatív lelet**; üres sor nem tölthető ki asszociatív alapon. A `felmerult_tanulmany` szabad szöveg marad, mellette változatlan. |

#### 2.2.1 A `gerinc_elem` mező — miért kötelező

Nem azért, mert enélkül hígulna a motívum, hanem mert **enélkül nem látszik, hogy nem
hígult.** A projekt megfigyelt hibái eddig határproblémák voltak (Rafaim ↔ Nefilim), nem
hígulás — de ez az információ eddig a munkamenet fejében élt, a fájlban csak az eredmény
maradt. A 49 soros HAMART-001 táblából nem állapítható meg, melyik horgonyon lóg a 38.

Ingyen van: a `lekerdez.py` tudja, melyik parancs melyik sort hozta.

*Kalibráció:* az opus-ág 49 sora ~8 gerinc-elemen állt, azaz ~6 sor elemenként. Húsz sor
egyetlen elemre **vizsgálandó — jelzés, nem tiltás.**

#### 2.2.3 A `fo_elofordulas` mező — miért csoportkulcs, nem logikai érték

**Eredeti terv (D10, F4_GENERATOR_BRIEF.md): `igen`/`nem`.** A G0/d kitöltés közben
kiderült, hogy ez elveszít egy tényt: a napló többször **egyetlen "fő
előfordulásként" nevez meg egy verközt vagy verspárt** (pl. `2Móz 15:5,8`,
`1Móz 6:1-4`, `Luk 1:46-47`, `1Kor 2:14-15`), miközben ez a tábla verssoronként
tárol. Egy logikai mező ilyenkor vagy két sorra bontaná a "fő előfordulást"
(a generált szám elszakadna a napló számától), vagy csak az egyik sort jelölné
(a másik verssor indoklás nélkül tűnne el a küszöbszámlálásból).

**A döntés (2026.09.15, chat-menet):** a mező típusa szöveg — a napló saját
megnevezése a csoportról, szó szerint. A ⭐ küszöb-generátor ezután
`COUNT(DISTINCT fo_elofordulas)`-t számol ID-nként, nem sorszámlálást. Egyik
verssor sem vész el, a generált szám egyezik a napló prózájának számával, és a
mező grepelhető vissza a napló szövegére — az összevetés bármikor
megismételhető. Ez a D10 módosítása, nem visszavonása.

*Önellenőrzési szabály a generátornak:* ID-nként a `COUNT(DISTINCT
fo_elofordulas)` egyezzen a napló ⭐-szakaszában kimondott számmal; eltérésnél a
szkript álljon meg (l. a G0/d 2026.09.15-i futásának ALVIL-001-esetét, ahol ez a
szabály egy második, addig dokumentálatlan hibát is felszínre hozott — a
`Lezart_tematikus_tanulmanyok_index.md` #2 sorából hiányzott a Jel 1:18).

#### 2.2.2 A `jelentes_szam` mező — a 3.8-as tétel lezárása

**A mező típusa union: numerikus jelentés-szám VAGY binyan-címke.**

| Alak | Mikor | Példa |
|---|---|---|
| numerikus | a BDB számozott jelentésekre tagolja a szócikket (főnevek, melléknevek túlnyomó része) | `1`, `2`, `3a` |
| binyan-címke | **a BDB az igegyököket binyan szerint tagolja, nem számozott jelentésekkel** | `Nif'ál`, `Pi'él`, `Hif'íl` |
| binyan + igealak | ha a megkülönböztetés igealakon múlik | `Qal pass. ptc.`, `Qal impf.` |
| alternatíva | ha a hely két binyan között eldöntetlen | `Nif'ál / Hif'íl` |
| `teljes` | **a forrásfájl nem bont számozott jelentésekre — a teljes szócikk egy sorban áll** (LEXV2_2_BRIEF.md V2.3, jelenleg: Thayer) | `teljes` |
| `sz<n>` | **a Thayer szócikk n-edik szakasza** (`adat/thayer_szakaszok.tsv` `sorszam`, SEMA 2.34; a #132 szakaszonkénti fordítása) | `sz1`, `sz13` |
| `sz<n>~<m>` | **elavult tagsor**: az azonos útvonalú szakaszok összevonása előtti régi `sz<m>` sor, amelynek szövege az `sz<n>` összefűzött sorában áll; mindig `elavult` (SEMA 2.14, DT718) | `sz5~6` |
| `részlet` | **a szótári szócikk egy kiemelt része** (szócikkfej, etimológia vagy reprezentatív kivonat), amikor a forrás nem jelentés-szám szerint van tagolva, vagy a teljes szócikk terjedelme miatt csak részlet szerepel (ISTENTISZT_2B_ADATOSITAS.md D0) | `részlet` |

**A `teljes` és a `részlet` érték három korlátja — azonos:**
1. Csak olyan szótárnál használható, amelynek forrásfájlja ténylegesen nem bont
   számozott jelentésekre (`teljes`: jelenleg egyedül a `Thayer_teljes.tsv` —
   egy sor = egy teljes szócikk, `Teljes_szocikk` mezővel), illetve amelynek
   idézete a fenti okból csak részlet (`részlet`).
2. Csak a `lexikon_hivatkozasok.tsv`-ben szerepelhet. Az `elofordulasok.tsv`
   `jelentes_szam` mezője **soha** nem mutathat `teljes` vagy `részlet`
   értékre — egy előfordulás mindig egy konkrét jelentésre hivatkozik, nem a
   teljes szócikkre vagy annak részletére.
3. Egy `szotar` + `strong` + `entry_id` hármashoz **legfeljebb egy** `teljes`
   jelentes_szam-ú **és** legfeljebb egy `részlet` jelentes_szam-ú sor
   tartozhat (a kulcs egyébként `szotar`+`strong`+`entry_id`+`jelentes_szam`,
   tehát enélkül a korlát nélkül duplázható lenne).

*A ma használatban lévő teljes értékkészlet* (mért, `tematikus_lezart/` + `genezis/`):
`Qal pass. ptc.` (6), `Pi'él` (2), `Qal impf.` (1), `Nif'ál` (1), `Hif'íl` (1),
`Nif'ál / Hif'íl` (1).

**Az indoklás, amely eddig hiányzott:** a `4_PaRDeS_tematikus_sablon.md` literál példája
(`1`) numerikus értéket sugall, és a nem-numerikus értékek eddig **indoklás nélkül**
álltak a táblázatokban — ez volt az átadási dokumentum 3.8-as kifogása. Az adaptáció
ésszerű, mert a BDB szerkezetét követi; ami hiányzott, az a rögzítése. Ez a szakasz
rögzíti. **A sablonba nem kell külön módszertani jegyzet** — a sablon erre a szakaszra
hivatkozzon.

*Validációs szabály:* ha a `strong` mező igét jelöl (a `Strong_szotar.tsv` szófaj-mezője
`ige`), a numerikus érték **gyanús** — az `ellenoriz.py` jelezze, de ne utasítsa el.

**`tagolatlan` (F148, DT438).** Ha az előfordulás szócikke a BDB-ben nem tagol (a `bdb_szakaszok.tsv`-ben
a Strongnak csak `cim`/`fej` sora van, pl. H0922 *bohu*), a tagolatlan Strong **nem lehet** `lexikon_entry_id`:
összetett soron (H8414+H0922) a tagolt token az entry, a tagolatlan csak szótári példahelyként jelenik meg. Ha a
sor egyetlen Strongja tagolatlan, a mezőben az explicit `tagolatlan` érték áll — **üres soha** (CLAUDE.md 3.
szabály). A gerinc ilyenkor a `fej` szakaszt mutatja. A `teljes`/`részlet` itt továbbra is tilos.

**Kötelező mezők (F148, `ellenoriz.py` 19. szabály).** Gerinces motívum (2.44: nincs `kivetel` sora) minden
előfordulás-során a `karoli_szo`, a `lexikon_szotar`, a `lexikon_entry_id` és a `jelentes_szam` nem üres
(SÉRTÉS); a gerinc 18. szabálya szerint a hármas által kijelölt szakasznak sora van a `szotar_szakasz_cimke.tsv`-
ben (2.40). Kivétellistás motívumon a hiány JELENTÉS (darabszám), amíg a #123 el nem éri.

### 2.3 `kapcsolatok.tsv` — igehely-párok

Kulcs: `forras_igehely` + `cel_igehely` + `id`.

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `forras_igehely` | `IGEHELY` | ✔ | |
| `cel_igehely` | `IGEHELY` | ✔ | |
| `id` | motívum-id | ✔ | |
| `tipus` | zárt | ✔ | `Előkép` \| `Párhuzam` \| `Beteljesedés` \| `Kontraszt` \| `Variáns` — a **KAPCSOLATOK Típus-mező v1**, 2026.09.09-én lezárva. |
| `funkcio` | szabad szöveg | | |
| `bizonyossag` | zárt | ✔ | `magas` \| `közepes` \| `alacsony`. Küszöb alatti sor a `jeloltek.tsv`-ben marad. |
| `pardes_szint` | `PARDES_SZINT` | | |
| `indoklas` | szabad szöveg | | A sor funkció- és bizonyosság-indoklása: a lexikonoldal Alátámasztás-résének soronkénti adata (3.10.7 1., DT84 (8) a). Az utolsó oszlop; a meglévő sorokon üres (#11 S1, DT183). Üres érték: nincs rögzített indoklás, nem negatív lelet. |

> **Ismert névütközés, nem oldódott meg** — a `motivumlog/lexikon_pilot/Motivum_kapcsolatok_PILOT.tsv`
> „Típus" oszlopa egy **másik tengely** (`LEXIKAI`/`NARRATÍV`/`STRUKTURÁLIS`/`TEMATIKUS`),
> mint az itteni `tipus`. A pilot-TSV-ben nincs önálló oszlop a PaRDeS Típus-mezőre.
> A betöltésnél (F3) a két tengelyt szét kell választani; ez a tábla a PaRDeS-tengelyt viszi.

### 2.4 `jeloltek.tsv` — a kereszthivatkozás-napló gépi alakja

Kulcs: `id` + `igehely` + `jelolt_tipus` + `cel_id` (DT277 (i), #127; előtte `id` + `igehely`); a `kapcsolat` jelöltnél `cel_id` helyett `cel_igehely` (F212, C6: egy forrás-helyről több cél), a négy tanulmány-jelöltnél `targy` (DT803: egy versen belül több jelentéspont, vita vagy tanú).
**Ez a tábla a rendszer legfontosabb szerkezeti javítása.**

A tábla négy jelöltfajtát hordoz, és ez az egyetlen kapu mindegyikhez (2. szabály). A `kapcsolat` jelöltet a `jelolt_tipus` sora írja le, a tanulmány-jelöltet a lenti tábla; a két legrégibb:
**előfordulás-jelölt** (`jelolt_tipus=elofordulas`: a motívum lehetséges előfordulása) és
**motívumközi jelölt** (`jelolt_tipus=motivumkozi`: az `id` motívum `igehely`-e és a `cel_id`
motívum `cel_igehely`-e közötti lehetséges kapcsolat; a döntés után a `motivum_kapcsolatok.tsv`
sora lesz belőle, 2.33). **Minden előfordulás-jelöltet olvasó eszköz csak az `elofordulas`
sorokat olvassa** (`general.elofordulas_jeloltek`; DT279 (1): `general.py`,
`lexikon_general.py`, `ellenoriz.py`, `jelolt.py`, `nem_vizsgalt.py`, `betolt.py`,
`karoli_ellenorzes.py`, `ellenorzes/szabalyok.py`, `sqlite_epit.py`) — a motívumközi jelölt
nem kizárt hely, nem a motívum vizsgált verse, és nem igazol előfordulást.

**Tanulmány-jelölt** (DT803, F205 M5): `jelentespont`, `vita`, `visszhang`, `versszam`. Az igeszakasz-tanulmány
igehelyenkénti blokkjából kinyert sor (3.10.5): amit a tanulmány egy versről a motívumcikknek átad. Az `id` a blokk
motívuma. Nem hely-jelölt: nem számít előfordulásnak, kizárt helynek vagy nyitott előfordulás-jelöltnek, és a nyílt
mag táblái nem viszik (`general.TANULMANY_JELOLT_TIPUSOK`).

A pontok `[scope=…]` proveniencia-jele a `dontes_ref`-be kerül (`kepviselo_forras:`, `olvasat_forras:`, `elter_forras:`,
`mondat_forras:`, `versszámozás:`; több jel `; `-vel), az `indoklas` olvasói szöveg marad. Kapu: `ellenoriz.py` 2/b. (kulcs,
`targy` alakja, érvényes igehely, kitöltött `indoklas`, `forras_kereses`, `datum`, üres `cel_*`) és a 29. szabály.

| `jelolt_tipus` | `targy` (kulcs) | `indoklas` | `dontes_ref` | `beépítve` után |
|---|---|---|---|---|
| `jelentespont` | a Strong-szám (`H7043`) | a saját olvasat, eltérésnél az okkal | a szótár pontja, proveniencia-sora, `elter` | a `jelentespont_olvasat.tsv` sora (2.109) |
| `vita` | a vitatott pont rövid címe | a képviselő(k) és a vita egy mondatban | a képviselő proveniencia-sora, ha van (`kepviselo_forras: …`) | a motívumforrás Vitatott pontja; szakirodalmi forrással a 2.58 |
| `visszhang` | `hagyomany:tanu` (`gorog` \| `latin` \| `szir` \| `rabbinikus`) | egy saját szavas mondat | a mű és a forrás | a `visszhang_tanuk.tsv` sora, a 2.57 ellenőrzésével |
| `versszam` | üres | a versbeosztás eltérése | proveniencia-sor; az ÓSZ-ben a megfeleltető tábla értéke | a versszám-adat javítása; az ÓSZ-ben csak a tábla vitatásakor keletkezik |

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `id` | motívum-id | ✔ | |
| `igehely` | `IGEHELY` | ✔ | Motívumközi jelöltnél az `id` motívum oldali igehely. |
| `forras_kereses` | szabad szöveg | ✔ | Melyik lekérdezés hozta elő (`scan H7497`, `TSK 1Móz 6:4`, `Károli-KH`). |
| `dontes` | zárt | ✔ | `beépítve` \| `elutasítva` \| `nyitva`. |
| `indoklas` | szabad szöveg | ✔ | `elutasítva` esetén **kötelezően érdemi**. Egészséges jel, ha sok az *„elutasítva, mert csak a fölérendelt fogalmon keresztül tartozna ide"* tétel. **Olvasói szöveg** (F123.INDOKLAS, 2026-11-04): a döntés tartalmát mondja ki (pl. „a motívumba csak az a hely tartozik, ahol a besém után a JHVH áll”), belső jel nélkül — döntés-azonosító (DT/N/F), fájlnév, `manual`, „gerinc” nem állhat benne (az `olvasoi_kapu.BELSO` mintái; kapu: `ellenoriz.py` 29. szabály, gátló). A ` \| ` utáni rész a korábbi minősítés (`korábban (…): …`); a generátor lábjegyzetbe teszi. |
| `karoli_szo` | szabad szöveg | | L. 2.4.1. |
| `azonositas_modja` | `AZONOSITAS_MODJA` | | |
| `megbizhatosag` | `MEGBIZHATOSAG` | | |
| `datum` | `DATUM` | ✔ | |
| `jelolt_tipus` | zárt | ✔ | `elofordulas` \| `motivumkozi` (DT277) \| `kapcsolat` (F212, C6, N151, DT759: a motívumon belüli igehely-pár jelöltje — az `igehely` a kapcsolat forrása, a `cel_igehely` a célja, a `cel_id` üres; a `beépítve` jelölt a `kapcsolatok.tsv` sora lesz (2.3), és az `ellenoriz.py` 2/b. szabálya szerint a kapcsolat-jelöltes motívum minden kapcsolat-sora mögött beépített kapcsolat-jelölt áll; a mérés bizonyítékai és a kapcsolat típusa a `dontes_ref`-ben; előfordulást nem igazol, a nyílt mag kizárásai nem viszik; az első 103 sor: a HAMART-001, `naplok/F212_kapcsolat_atkoltoztet.py`) \| `jelentespont` \| `vita` \| `visszhang` \| `versszam` (DT803; l. a fenti táblát; a `cel_*` mezők üresek). A #127 előtti 627 sor `elofordulas`. |
| `cel_id` | motívum-id | `motivumkozi`-nál ✔, egyébként üres | A kapcsolat másik motívuma; létező, a sajáttól eltérő ID. A `kapcsolat` jelöltnél üres. |
| `cel_igehely` | `IGEHELY`-lista (`; `-vel elválasztva) | `motivumkozi`-nál és `kapcsolat`-nál ✔, egyébként üres | A másik motívum oldali igehely(ek); nem kulcs (DT279). A `kapcsolat` jelöltnél pontosan egy igehely, a motívum saját helye, és kulcs. |
| `cel_alpont` | szabad szöveg (a célalpont neve) | | DT277 (C): a kapcsolat célja a másik motívum egy ↳ alpontja. Amíg az alpontnak nincs adatbeli azonosítója, a jelölt `nyitva` marad (az `ellenoriz.py` 2/b. szabálya a `beépítve` + `cel_alpont` párt elutasítja), kapcsolat-sor nem keletkezik belőle. Nem kulcs (DT279). |
| `dontes_ref` | szabad szöveg (elemei ` · `-tal elválasztva) | | A döntés gépi nyoma (F123.INDOKLAS, 2026-11-04): a döntés-azonosító(k) (`DT476 K2`, `N59`, `F110`), a hivatkozott fájl(ok) (`naplok/…`, `motivumok.tsv folerendelt_fogalom`), az indoklás proveniencia-sora(i) (`scope=… \| forras=… \| ts=…`), a kinyerés gerinc-eleme (`gerinc: H7121`, DT202 (d)). A nyílt adat kutatója ezen át éri el a döntés forrását (kódkönyv: `DONTESEK.md`, `NYITOTT_FELADATOK.md`); a lapon csak a lábjegyzetben jelenik meg. Üres, ha az indoklás nem hivatkozik semmire. A 2026-11-04-i szétválasztás régi → új alakja soronként: `naplok/INDOKLAS_szetvalasztas.md`. Nem kulcs. |
| `targy` | típusonként zárt alak (l. a tanulmány-jelölt tábláját) | `jelentespont`, `vita`, `visszhang`: ✔; egyébként üres | A tanulmány-jelölt tárgya (DT803, 2027-01-02); a négy tanulmány-típusnál a kulcs része. A tábla utolsó oszlopa; a korábbi 1012 adatsor üres értéket kapott (`naplok/F205_targy_bovit.py`: a régi sor bájtjai és egy tabulátor). Kapu: `ellenoriz.py` 2/b. |

#### 2.4.1 Miért itt van a `karoli_szo`, és nem máshol

**Ma a napló külön megírandó fájl, tehát el lehet felejteni — 2026.09.10-én négy valódi
keresésnél el is felejtődött.** Ugyanaz a kimaradt lépés okozta a négy hiányzó
kereszthivatkozás-naplót **és** azt, hogy a nap négy teljes körű scanje egyetlen új
join-sort sem termelt (a Rafaim H7497 három új igehelye, a Tehóm H8415 három új verse, a
Hádész-scan Hós 13:14-es lelete — egyik sem került be). Egy ok, két nyom.

A Károli-hozzárendelés nem a *szükség*, hanem a **jelöltek tételes minősítése** mentén
keletkezik: aki minden találatot végigvisz, az menet közben a Károli-szöveget is megnézi,
mert a tartalmi ítélethez kell.

Ezért a `karoli_szo` **fizikailag ugyanaz a sor**, mint a minősítés. Nem lehet elfelejteni
azt, ami annak a sornak a mezője, ahol az igehely amúgy is szerepel.

*Megerősítő jel a mérésből:* a naplóval rendelkező tanulmányok sűrűbben járulnak hozzá a
join-táblához (Tehóm 24 sor, Segítségül hívni 8), a napló nélküliek ritkábban (Rafaim 6,
Hádész 4).

### 2.5 `lexikon_hivatkozasok.tsv`

Kulcs: `szotar` + `strong` + `entry_id` + `jelentes_szam`.

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `strong` | `STRONG` | ✔ | |
| `szotar` | zárt | ✔ | `BDB` \| `TBESH` \| `TBESG` \| `Thayer` \| `LSJ` \| `Strong` \| `SDBH` \| `SDGNT` \| `SECE_G` \| `SECE_H` \| `MCGED` |
| `entry_id` | szabad szöveg | ✔ | Szótáranként: BDB, LSJ, SECE → a konkordancia-fájl `Strong_padded` kulcsa; **Thayer** → a `Thayer_teljes.tsv` `Strong_eredeti` mezője (nullázatlan, pl. `G12`, nem `G0012` — LEXV2_2_BRIEF.md V2.3 döntés, eltér a többi szótár konvenciójától); MCGED → a `lexikonok_nyers/MCGED.lexicon` `G####` Strong-kulcsa (a `gkG5####` GK-kulcs nem használható, l. `lexikonok_nyers/README.md`); TBESH/TBESG → a fájl első oszlopa; SDBH/SDGNT → `entry_id` (`MainId`), a `jelentes_szam` pedig a `lexid`. |
| `jelentes_szam` | union (l. 2.2.2) | ✔ | |
| `szoveg_en` | szabad szöveg | ✔ | **Rövid kivonat, nem teljes szócikk** — a forrásfájl sorának szó szerinti részlete; a generált lexikon innen idéz. |
| `forrasfajl` | fájlút | ✔ | Pl. `konkordancia/BDB_teljes_unabridged.tsv`. |

A szótárankénti tényleges licenc a `konkordancia/lexikonok_nyers/README.md`-ben van
rögzítve (Thayer, LSJ, SECE, MCGED); a generált lexikon-oldal minden szótárból idézhet,
a forrás saját licencének jelölésével — az MCGED-nél kötelező szó szerinti
forrásmegjelöléssel (F6 D16).

**A `forditas_hu` oszlop 2026.09.28-tól (SZOTAR S1.1) megszűnt** — a jelentés
magyar fordítása az `adat/forditasok.tsv`-be költözött (l. 2.14), kulcsban
`mezo=forditas_hu`-val azonosítva; a lookupot a `lexikon_general.py`
`forditas_ehhez()` függvénye végzi renderidőben. A fordítás tartalmi
szabálya (rövidítés-feloldás, Károli-rövidítés, változatlan idegen idézet
stb.) változatlanul érvényes, csak a tárolás helye más.

### 2.6 `datasetek.tsv`

Kulcs: `study_tipus` + `dataset`. A terv 4.3 mátrixa, négy study-típusra kifejtve
(`bovitett`, `tematikus`, `melyelemzes`, `lexikon_oldal`), 43 dataset, 136 sor: 31 × 4 + 12 × 1 (a 12 lexikon_oldal-only dataset a táblából olvasandó).

| Mező | Értékkészlet |
|---|---|
| `study_tipus` | `bovitett` \| `tematikus` \| `melyelemzes` \| `lexikon_oldal` |
| `dataset` | a dataset rövid neve (43 érték) |
| `fajl` | a dataset útvonala; glob is lehet (`konkordancia/LXX_OS/*.tsv`), üres, ha `allapot=hianyzik` |
| `kotelezoseg` | `mindig` \| `felteteles` \| `ajanlott` \| `oroklott` |
| `feltetel` | mikor válik kötelezővé a `felteteles` sor; `—`, ha nem feltételes |
| `allapot` | `elerheto` \| `korlatos` \| `hianyzik` \| `generalt_nezet` |
| `megjegyzes` | a datasetre jellemző korlát vagy tudnivaló (study-típustól független) |

**Két `allapot` érték követel figyelmet:**

- `hianyzik` — jelenleg 4 sor viseli: az `openbible_crossrefs` mind a négy study-típusban (jelölt, nem importált, DT33). Az SDBH és az SDGNT volt ilyen; importjuk
  2026.09-ben megtörtént (`konkordancia/SDBH_SDGNT_README.md`). Az érték az értékkészletben
  marad a még nem importált datasetek számára.
- `korlatos` — a `KJV_ASV_Strongs` **csak Genezis, Exodus és Példabeszédek** könyvekre áll
  rendelkezésre. Bármely más könyvre hivatkozó „ellenőrizve" állítás ezen a dataseten hamis.
  A `KJV_Strongs_teljes.tsv` (F19) külön, `importált, javaslat` állapotú dataset, a `KJV_ASV_Strongs` sor `fajl`-mintája nem tartalmazza; az `ASV_Strongs_teljes.tsv` forráshibás és nincs a repóban (DT19, `naplok/ELLENOR_F19.md`).
  **A `KJV_teljes_szoveg.tsv` (F118, #118) a dataset leírása; a DT226 dataset-README szerepét ez a bekezdés tölti be** (a szabály még nincs a main-en, és a brief `ir` listájában nincs README; `naplok/KJV_SZOVEG_meres.md`).
  **A KJV-versek helye a Károli mellett (F118 folytatása, 2026-12-28).** A `konkordancia/KJV_karoli_elhelyezes.tsv` (`konyv`, `kjv_vers`, `karoli_vers`, `karoli_szovegresz`, `megjegyzes`; 37 sor, `manual`) azokat a KJV-verseket helyezi el, amelyeknek a `Karoli_versmegfeleltetes.tsv` nem ad (vagy más tartalmú verset ad) helyet; a zsoltárfelirat (0. vers) a Károli-zsoltár 1. verséhez kerül. Csak a `pardes.db` `kjv` és `szoveg_kjv` tábláját rendezi (`eszkozok/sqlite_epit.py` `_kjv_cel`); a közös versmegfeleltetést nem írja felül, más fogyasztója nincs. A `karoli_szovegresz` a célvers szó szerinti részlete, teszt méri (`teszt_sqlite_epit.py` `KjvElhelyezes`).
  - **Mi ez:** a teljes KJV-szöveg versenként, a Károli melletti párhuzamos megjelenítéshez; `ajanlott`, nem lexikai forrás. Generált (`eszkozok/kjv_szoveg_import.py`, `# GENERÁLT:` fejléc), kézzel nem szerkeszthető. 66 kanonikus könyv, 31 218 sor: 31 102 vers és 116 zsoltárfelirat 0. versként. Állapot: `importált, elfogadva` (felhasználó, 2026-10-18).
  - **Oszlopok:** `Igehely` (STEP-alak, `Gen.1.1`, KJV-számozás, a felirat verse `0`; a magyar alakra a `Konyv_normalizalo_tabla.tsv` konvertál) · `Szöveg` (olvasószöveg: jelölő, lábjegyzet és `¶` nélkül) · `Szöveg_jelolt` (a dőlt betoldás `[…]`, Jézus szavai `‹…›` versenként zárva, a `¶` megmarad) · `Elotte` (a vers előtti `\s1` címsor: a Zsolt 119 22 akrosztichon-fejléce, pl. `א ALEPH.`) · `Utoirat` (a könyv utolsó verse utáni `\s1`: 14 páli utóirat, Róm 16:27 … Zsid 13:25). Az `Elotte`/`Utoirat` olvasószöveg-alakú (DT213).
  - **A két KJV-tábla viszonya:** ugyanabból a forrásból (az eBible-csomag; az F19-generátor az új csomagból bájtra a `KJV_Strongs_teljes.tsv`-t adja, `naplok/KJV_SZOVEG_M0.md`) és ugyanazzal a kulccsal. A `KJV_Strongs_teljes.tsv` szavanként a Strong-címkés szavakat hordozza (licenc: DT124/DT126), ez a tábla versenként a teljes szöveget, Strong-címke nélkül (DT210: `kozkincs`). A `KJV_Strongs_teljes` versei ⊆ e tábla versei; a különbség a 3 címke nélküli vers (Mk 9:43, Lk 6:41, Lk 17:36). Minden Strong-címkés szó megtalálható a `Szöveg`-ben; 76 összetett szó (where+in = wherein) és 8 szótöredék-címke (afrai|…+d) a `naplok/KJV_SZOVEG_szoegyezes_hiany.tsv`-ben.
  - **Különlegesség:** az 1Jn 2:23 forrásbeli „[but]” szögletes zárójele a forrás szerint marad, ezért a `Szöveg_jelolt`-ban egymásba ágyazott: „[[but] … also]” (DT213 (3)). A 66 kanonikus könyvben ez az egyetlen szó szerinti szögletes zárójel.
  - **Nyers forrás (DT212 (d), DT226 (1)):** https://ebible.org/Scriptures/eng-kjv_usfm.zip, sha256 `00532b6db1825cb78fd34de2097fc280ce03ee22ef0bdac5243ef4beaca4d447`, 2 766 294 bájt, a bejegyzések 2026-10-17-esek. A zip nincs a repóban (a Strong-címkeréteget hordozza, DT124/DT126). Elsődleges hely: `C:\Users\bases\Desktop\kjv_munka\kjv.zip`. **Második példány: megadandó** (a felhasználó adja meg; addig üres). Újrafuttatás: `python eszkozok/kjv_szoveg_import.py --munka <mappa>`; a nyersből bájtra a tábla adódik (mérve, `naplok/KJV_SZOVEG_meres.md`). A DT126 döntése után a zip helye újranézendő.
  - **Veszteséges konverzió (DT226 (2)):** a tábla `# veszteség:` fejlécsora darabszámmal: kimarad a Strong-címke (349 308), a lábjegyzet (6 959), a `\p`/`\q1`/`\b` tagolás (4 635 / 2 461 / 209), a könyvfejléc (398 sor), a `\nd` (6 892) és a `\tl` (22) jelölése; a `Szöveg`-ből a `\wj` (2 038), az `\add` (21 510; az utóiratokban 7 jelölése teljesen elvész) és a `¶` (2 970), amelyeket a `Szöveg_jelolt` megőriz. A darabszámok a nyers forrás független számolásával egyeznek (`naplok/KJV_SZOVEG_meres.md`).
  Ugyanígy `korlatos` a `BSB_Strongs` (F16): csak a 95%-os küszöböt elérő 36 ÓSZ-könyv (nincs: 2Sám, Ezsd, Dán), ÚSZ szándékosan nincs (a görög réteg forrása a Macula, #87);
  a Zak 12:1 és a 116 feliratos zsoltár 1. versének érdemi szövege a display-forrásból hiányzik (a text-only megvan);
  az `Igehely` célszámozása az MT (WLC); a 7. oszlop (`Számozás`) versszintű WLC-összevetésből: `mt` (260 243 sor, 20 180 vers: a WLC-vel versszinten egyértelműen megfeleltetett — a WLC azonos számú versének Strong-halmaza > 0,5 átfedéssel az Igehely-versben van, ez szigorúan jobb a WLC- és a BSB-környezet bármely másik versénél, nem hibrid részvers, és a szomszéd vers is illeszkedik; Strong-halmaz-egyezés, nem tartalmi egyezés) / `ellenorizetlen` (17 659 sor, 1 477 vers, 271 fejezet: a WLC-vel egyértelműen nem igazolt — nagy része formulás/ismétlődő, azonos Strong-halmazú szomszéd versek döntetlenje KJV = MT fejezetekben; a többi hibrid részvers, izolált egyezés, vagy üres WLC-halmaz; a Jób 40:1/3/6 is; **nem állítja, hogy a szám hibás**; fejezetenként `naplok/F41_wlc_versszam_ellenorzes.tsv`) / `kjv` (223 sor, 34 vers: a ténylegesen KJV ≠ MT Jób 41, a BSB/KJV-szám marad; paraméter-érzékenység: `naplok/F41_parameter_erzekenyseg.md`); a Zsolt 13 kézi kivétellel importálva (DT-F41a, F71: csak MT 3–6; az MT 1–2 hiányzik). A 6. oszlop (`Angol szó állapota`): `forditva` / `elhagyva` / `ures_jelzo_nelkul`.

*Licenc-következmény, rögzítve a `konkordancia/README.md` licenc-szakaszában és a
`konkordancia/SDBH_SDGNT_README.md`-ben:* a CC BY-SA 4.0
forrásmegjelölést követel, **és a származékos adat is ugyanilyen licenc alá esik** — ez
érinti a lexikon publikálási formáját.

### 2.7 `grammatikai_strongok.tsv` — **generált**

Kulcs: `strong`. Előállítja: `eszkozok/grammatikai_strongok_general.py`.
**Kézzel nem szerkesztendő** — a két tételes lista (`HEBER_KEZI`, `GOROG_KEZI`), a
`TILTOLISTA` és a `HATARESET` a szkript forrásában él, ott módosítandó.

A terv 4.1 pontja szerint a gerinc-metszet e fájl nélkül használhatatlan.

| Mező | Leírás |
|---|---|
| `strong` | `STRONG` (l. 1.2) |
| `rovid_jelentes` | a szó rövid magyar jelentése; héber oldalon a TAHOT-kivonat glossza |
| `kategoria` | `affixum` \| `targyrag` \| `vonatkozo_nevmas` \| `tagadoszo` \| `nevelo` \| `kotoszo` \| `eloljaro` \| `nevmas` \| `partikula` |
| `kizaras_oka` | **miért** nem hordoz motívum-tartalmat ez a Strong-szám |

*Megjegyzés az oszlopnevekről:* a specifikáció ezeket `Strong | rövid jelentés |
kategória | kizárás oka` alakban adta meg; a fájl a többi `adat/` táblával egyező
ASCII snake_case alakot használja, azonos jelentéssel.

#### 2.7.1 A besorolás kritériuma

**Egy Strong-szám akkor grammatikai, ha a szó önmagában nem hordoz tartalmi jegyet —
függetlenül attól, hogy prefixként vagy szabadon áll. A `H9xxx` tartomány kényelmes
kiindulás, de nem definíció.**

Ez a szakasz legfontosabb mondata, és a tábla szerkezete ebből következik, nem fordítva.
A `H9xxx` tartomány **ortográfiai határ, nem szemantikai**: a héberben a névelő, a
kötőszó és a gyakori elöljárók prefixumként tapadnak a szóhoz, ezért kaptak külön
grammatikai kódot — de egy elöljáró nem attól lesz tartalmas, hogy külön szóként írják.

A kritérium **ellenőrizhető**, nem csak kimondott: a `Strong_szotar.tsv` szófaj-mezője
független jelet ad. A kézi listára felvett tíz héber tétel mindegyike `elöljárószó`,
`kötőszó`, `partikula` vagy `névmás`; a szándékosan kihagyottak `főnév`, illetve `ige`.

#### 2.7.2 A tábla három forrása

| Forrás | Sor | Hogyan keletkezik |
|---|---|---|
| **héber gépi alap** — a TAHOT `H9xxx` tartománya | **44** | a szkript automatikusan olvassa ki, provenienciával; kézi karbantartást nem igényel |
| **héber kézi kiegészítés** | **10** | tételes, soronként indokolt |
| **görög tételes lista** | **31** | tételes, soronként indokolt |
| **összesen** | **85** | |

A `H9xxx` tartomány a héber névelőt, kötőszót, a prefixált elöljárókat és a névmási
szuffixumokat fedi le: **44 kód, 169 598 előfordulás** a TAHOT-kivonatban — a kivonat
468 968 sorának 36%-a. Ez a fájl legnagyobb hozadéka, és teljes egészében gépi.

A **tíz kézi héber tétel** azért kell, mert a 2.7.1 kritériuma szerint grammatikai, de
nincs a `H9xxx`-ben:

| Strong | Szó | Kategória | db | Miért |
|---|---|---|---|---|
| `H0853` | אֵת | tárgyrag | 11 050 | nem hordoz jelentést, csak a határozott tárgyat jelöli |
| `H0834` | אֲשֶׁר | vonatkozó névmás | 5 502 | alárendelt tagmondatot vezet be; a tagmondat tartalmáról semmit nem mond |
| `H3808` | לֹא | tagadószó | 5 166 | a tagadás formális jelölője; a tartalmat a tagadott fogalom hordozza |
| `H5921` | עַל | elöljáró | 5 768 | szabadon álló; görög párja a `G1909` (ἐπί) |
| `H0413` | אֶל | elöljáró | 5 515 | szabadon álló; görög párja a `G1519` (εἰς) |
| `H3588` | כִּי | kötőszó | 4 482 | alárendelő; görög párja a `G3754` (ὅτι) |
| `H1931` | הוּא | névmás | 1 876 | személyes/mutató; görög párja a `G0846` (αὐτός) |
| `H5704` | עַד | elöljáró | 1 261 | időbeli/térbeli határ, tartalmi jegy nélkül |
| `H4480` | מִן־ | elöljáró | 1 189 | szabadon álló — l. alább |
| `H2088` | זֶה | névmás | 1 180 | mutató; görög párja a `G3778` (οὗτος) |

**A `H4480` a legárulkodóbb eset, mert önmagában bizonyítja a kritériumot.** Ugyanaz a
héber elöljáró (*min*, „-ból, -től") két Strong-számon ül, aszerint, hogy hogyan írják:

| | Strong | Előfordulás | Hol volt |
|---|---|---|---|
| prefixált (מִ) | `H9006` | **6 383** | a gépi `H9xxx` alapban, kezdettől |
| szabadon álló (מִן־) | `H4480` | **1 189** | sehol, amíg kézzel fel nem vettük |

Azonos szó, azonos jelentés, azonos funkció — a listát pusztán az írásmód vágta ketté.

#### 2.7.3 A görög oldalnak nincs gépi alapja

**A héber `H9xxx`-nek nincs görög megfelelője.** A TAGNT `G9xxx` tartománya
**nem grammatikai**: mindössze hét ritka *lexikai* szó (συναλλάσσω „sürgetni",
ὑπόλειμμα „maradék", ταπεινοφροσύνη, οἰκουργός stb.), egyenként **egy** előfordulással —
kiegészítő Strong-számok olyan szavakhoz, amelyek az eredeti Strong-számozásban nem
szerepelnek.

Ennek oka ugyanaz az ortográfiai tény, amit a 2.7.1 mond ki, csak a másik irányból: a
héberben ezek prefixumok, a görögben **önálló szavak**, tehát rendes Strong-számon ülnek
(`G3588` ὁ, `G2532` καί, `G1722` ἐν). A görög oldal ezért **eleve** az, amivé a héber
oldal a tíz kézi tétellel vált: tételes lista.

31 kód, 65 646 előfordulás a TAGNT-kivonatban: névelő (1), kötőszók (7), elöljárók (12),
névmások (8), tagadószók (3), partikulák (3).

*Egy lemmatizálási sajátosság dokumentálva:* a TAGNT a **többes számú személyes
névmásokat is az egyes számú kód alá** sorolja (`ἡμῶν` a `G3165` alatt, a többes számú
„ti"-alakok a `G4771` alatt), ezért a `G2249` (ἡμεῖς) és a `G5210` (ὑμεῖς) **nem kap
sort** — a kivonatban nulla előfordulásúak.

#### 2.7.4 `TILTOLISTA` — amit soha nem szabad kiszűrni

Hat Strong-szám **gépi tiltás** alatt áll. Ha egy későbbi bővítés — például
gyakoriság-alapú — bármelyiket felvenné, a **szkript hibával leáll**, nem csak
figyelmeztet:

| Strong | Szó | db | Miért nem szűrhető |
|---|---|---|---|
| `H3068` | יהוה | 6 528 | az istennév maga motívum-hordozó |
| `H1961` | הָיָה | 3 562 | „lenni" — **tartalmi ige**; a teremtés-motívumoknál gerinc-elem lehet |
| `H6213` | עָשָׂה | 2 628 | „tenni, csinálni" — tartalmi ige, ugyanazon okból |
| `H0559` | אָמַר | 5 309 | „mondani" — elbeszélői keretszó, **de tartalmi ige**; kizárása leletet törölne |
| `G2316` | θεός | 1 343 | a `H3068`/`H0430` görög párja, ugyanazon okból |
| `G3004` | λέγω | 1 357 | a `H0559` görög párja, ugyanazon okból |

**Miért gépi tiltás, és nem megjegyzés:** e szavak nagy gyakoriságúak — pontosan azok,
amelyeket egy „szűrjük ki a leggyakoribbakat" típusú bővítés **elsőként söpörne be**.
A tiltás azt a hibát zárja ki, amit a szándék nem tud: a szűrő így nem zajt távolítana
el, hanem leletet.

**Határeset, szándékosan nyitva hagyva:** a `H3605` (כֹּל, *kol*, „minden", 5 412
előfordulás) gyakori és kvantor-szerű, **de tartalmi jegyet is hordozhat** — a teljesség,
a kivétel nélküliség motívumszinten releváns lehet. Ezért **sem a táblán, sem a
tiltólistán nincs**: a szkript `HATARESET` szótárában dokumentált, de inaktív. Ha valaha
felvesszük, külön kategóriával és külön indoklással.

#### 2.7.5 Hatókör — ez stopword-lista, nem globális kizárás

**Ez a tábla a `lekerdez.py gerinc` parancs stopword-listája.** Nem jelenti azt, hogy a
felsorolt szavak a projektben bárhol érdektelenek.

Ha egy elöljáró **motívumszinten** számít — mint az עַל־פְּנֵי (*al-pené*, „színe fölött",
1Móz 1:2) szerkezet —, azt a **`kollokacio` parancs** találja meg, amely szópárt keres
egy versen belül, nem a **`gerinc` parancs**, amely szakaszok közös Strong-halmazát
metszi. **A kettő nem ütközik:** más a bemenetük, más a kérdésük.

A megkülönböztetés gyakorlati következménye: ha egy sor egy elöljárós szerkezeten lóg,
a `gerinc_elem` mezőbe a **kollokáció-pár** kerül (`al+pané`), nem a puszta Strong-szám.

#### 2.7.6 Kalibráció a HAMART-001 esetre

A terv 4.1 pontja szerint a HAMART-001 gerinc-metszete 23 közös Strong-számot adott,
amelyből egyetlen tartalmi szó maradt: אֲדָמָה (*adamá*, H0127). A metszetet gépileg
újraszámoltam (1Móz 3 ∩ 4 ∩ 6:1-8 ∩ 6:9-22) — **pontosan 23**, egyezik a tervvel.

A szűrőn átengedve:

| | |
|---|---|
| metszet | **23** |
| kiszűrve — 7 `H9xxx` affixum + `H0853`, `H0834`, `H0413`, `H5921`, `H3588` | **12** |
| **marad — gerinc-jelölt** | **11** (52% zajszűrés) |

**A lényeges eredmény nem a szám, hanem az összetétel: a megmaradó tizenegyből egy sem
funkciószó.** Mind főnév vagy ige — `H0127` *adamá*, `H0430` *Elohim*, `H0559` *amar*,
`H0802` *issá*, `H1121` *bén*, `H1961` *hájá*, `H3205` *jalad*, `H3605` *kol*,
`H3947` *lakach*, `H6213` *aszá*, `H6440` *pané*. A grammatikai osztály ezen a
teszteseten **lezárult**; ami bent maradt, az emberi ítéletet kíván, nem listabővítést.

*A lista fejlődése ugyanezen az eseten:* 23 → 3 (első, keretszavas változat) → 23 → 14
(szűkített, háromtételes kézi lista) → **23 → 11** (a kritérium következetes
alkalmazása). A középső lépés hagyta bent a `H0413`/`H5921`/`H3588` hármast — nem elvi
okból, hanem mert a lista még esetenként épült, nem szabály szerint.

**Ez a fájl elfogadási tesztje; a szkript módosítása után újra kell futtatni.**

### 2.8 `kulcsszavak.tsv` — átmeneti tábla, study→adat átjáró (F8_BRIEF.md G2a)

Kulcs: `tanulmany` + `igehely` + `strong`. **Átmeneti tábla:** a Tanulmány sablon 2.
pontjának kulcsszó-táblázatát viszi géppel olvasható alakba, mielőtt a betöltés
motívum-ID-t rendelne hozzá. Az `id` mező szándékosan **nincs** ezen a táblán — az
csak az A4 lépésben, a `jeloltek.tsv`-ben születik meg (l. 2.4 és `F8_BRIEF.md` §1 L4). A `betolt.py`
(A3 irány, G2a) írja; kézzel nem bővítendő.

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `tanulmany` | fájlút | ✔ | A forrás tanulmány (igeszakasz-tanulmány) útvonala. |
| `igehely` | `IGEHELY` | ✔ | |
| `szo` | szabad szöveg | ✔ | A kulcsszó-táblázat magyar/héber/görög szava, ahogy a study-ban áll. |
| `strong` | `STRONG` | ✔ | |
| `datum` | `DATUM` | ✔ | |

### 2.9 `auditok.tsv` — lekérdezés-napló, motívumszintű dataset-nyom (N12)

Kulcs **nincs** — egy ID-hez több azonos sor is lehet (egy motívumnál a `scan`
parancs több Strong-számra is fut, mindegyik saját sort kap). Ez a tábla adja
a 8. szabály (3.8) nyomát: a 8. szabály **motívumszintű**, nem igehely-szintű
— egy 0 találatos lekérdezés is dataset-lefedettséget bizonyít, de nincs
hozzá `elofordulasok` sor, amelyben a proveniencia elférne.

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `id` | motívum-id | ✔ | Idegen kulcs a `motivumok.tsv`-re. |
| `lepes` | zárt: `A5` \| `B2` \| `B3` \| `B4` \| `adhoc` | ✔ | A `MUNKAMENET.md` lépés-kódja, amely a lekérdezést futtatta; az `adhoc` a kutatási lépésen kívüli lekérdezés (felmérés, pilot; DT-M3). A `B3` a mező-hipotézis támasztó lekérdezése (`lekerdez.py domen`) — maga a hipotézis kézi, sort nem kap (TEREMT002_KUTATAS_BRIEF.md, D2, 2026.09.25). |
| `proveniencia` | `PROVENIENCIA` | ✔ | A `lekerdez.py` utolsó sora **szó szerint**, a `proveniencia: ` előtag nélkül — l. 1.5. |
| `datum` | `DATUM` | ✔ | |

Minden A5/B2/B3/B4-lekérdezés sort kap, **0 találatnál is** — a nyom a
lekérdezéshez tartozik, nem a találathoz. A lefedett dataset a `proveniencia`
`forras` kulcsából **származtatott**: a `+` mentén bontott fájlnevek, a
`datasetek.tsv` `fajl` mezőjének alapnevével pontos egyezéssel (nem
részsztring — l. 3.8 indoklása). A `lexikai-scan` subagent a proveniencia-sort
amúgy is szó szerint adja vissza; a rögzítés a fő szál feladata, nem a
subagenté.

**Önnaplózás (F61, DT102).** A `lekerdez.py --naplo ID --lepes KÓD <alparancs> …`
(a két kapcsoló az alparancs előtt és után is állhat) az alparancs kimenete után
maga hozzáfűzi a sort; a `--lepes` ilyenkor kötelező, zárt értékkészlete
`A5 | B2 | B3 | B4 | adhoc`. A `--naplo` ID három ágon dönt:

| `--naplo` ID | Célfájl |
|---|---|
| létező motívum a `motivumok.tsv`-ben | `adat/auditok.tsv` (ez a tábla) |
| feladatkód (`^F\d+$`) | `naplok/<KÓD>_lekerdezesek.tsv`, azonos oszlopokkal (`id lepes proveniencia datum`) — a motívumszintű 1. és 8. szabály így nem érinti |
| minden más | hiba, `exit 1`, semmi nem íródik |

Csak hozzáfűzés; az azonos (`id` + `lepes` + `proveniencia`) sort nem veszi fel
kétszer; írás előtt az utolsó sor sorvégét és oszlopszámát ellenőrzi; hibás
lekérdezésnél (nincs proveniencia-sor) nem ír. `--naplo` esetén a kiírt
proveniencia-sor végére a `csatorna=cli` kulcs kerül (a futtatás csatornája),
és a naplósor ezt szó szerint tartalmazza; kapcsoló nélkül a kimenet változatlan.
A `csatorna` az `ellenoriz.py` megengedett további proveniencia-kulcsai között van
(`strong`, `n`, `csatorna`). A `# napló: …` állapotsor a stderr-re megy, így a stdout utolsó
sora `--naplo` esetén is a proveniencia-sor. A `naplok/*_lekerdezesek.tsv` formai ellenőrzése külön tétel.

**Commitolási szabály (DT103).** Az `ellenoriz.py` 8. szabálya nem nézi a `lepes` mezőt: egy
motívum-ID első `auditok.tsv`-sora — bármely lépésé, nem csak az `adhoc`-é — SÉRTÉST ad, amíg a
motívum „mindig”-datasetjeinek teljes lefedése nincs meg. Egy motívum auditsorai ezért csak a
teljes lefedés után commitolandók; a motívum lekérdezései nem vándorolnak feladatnaplóba.

### 2.10 `forditas_ubs.tsv` — **megszűnt (SZOTAR S1.1, 2026.09.28)**

Ez a tábla 2026.09.28-tól nem létezik — a tartalma (UBS DNTG/Louw–Nida
jelentések magyar fordítása) az `adat/forditasok.tsv`-be költözött (l.
2.14), `szotar=UBS_DNTG`, `entry_id`=a régi `lexid`, `jelentes_szam`=a régi
`entry_kod`, `mezo`=`definicio_hu` vagy `glosszak_hu`. A lookupot a
`lexikon_general.py` `ubs_jelentes_cella()` végzi a `forditas_ehhez()`
függvényen keresztül. Az alábbi (törölt) séma csak történeti hivatkozásul
marad:

Kulcs (volt): `strong` + `entry_kod`.

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `strong` | `STRONG` | ✔ | |
| `entry_kod` | szabad szöveg | ✔ | Louw–Nida domén.alszám (pl. `33.176`) — ma az `adat/forditasok.tsv` `jelentes_szam` mezője. |
| `lexid` | szabad szöveg | ✔ | A `UBS_DNTG_jelentesek.tsv` `lexid` mezője — ma az `adat/forditasok.tsv` `entry_id` mezője. |
| `definicio_hu` | szabad szöveg | ✔ | A `definicio_rovid` hű magyar fordítása. |
| `glosszak_hu` | szabad szöveg | ✔ | A `glosszak` hű magyar fordítása, pontosvesszővel elválasztva. |
| `megjegyzes` | szabad szöveg | | Csak akkor töltött, ha a forrás UBS-definíció `{N:0..}` lábjegyzet-hivatkozást tartalmaz — ilyenkor `forrásban {N:001} lábjegyzet` (a lábjegyzet szövege nem kerül be a táblába, csak a generált oldal jelöli a hiányt). **Az `adat/forditasok.tsv` is felvette ezt a mezőt (l. 2.14) — a 4 érintett sor (G1311/88.266, G1944/33.475, G5351/88.266, G5590/9.20) jegyzete átkerült** (`NYITOTT_FELADATOK.md` N34, lezárva). |
| `proveniencia` | `PROVENIENCIA` | ✔ | `forras=UBS_DNTG_jelentesek.tsv \| forditas=chat-jovahagyas <dátum>` — ma az `adat/forditasok.tsv` `datum` mezőjeként őrződik meg (a `forditas=chat-jovahagyas ` előtag nélkül). |

Üres UBS-fordítás a generált lexikon-oldalon mindig `fordítás függőben`
jelölést kap, sosem üres cellát.

### 2.11 `lxx_dontesek.tsv` — kutatói LXX-fordítói döntések (LEXV2_2_BRIEF.md V2.2, G5)

Kulcs: `id`. Kézzel bővítendő tábla, csak azokra a versekre, ahol a motívum
saját G-tokenje **nem** fordul elő a `konkordancia/LXX_OS` adott versében
(„eltérő" eset) — a héber→görög megfelelőt ilyenkor gépi tippelés helyett ez
a tábla adja. Automatikus héber→görög tippelés nincs (l. 0. Kiindulás:
`HebrewStrong.xml` 0/8674 szócikke tartalmaz görög Strong-számot).

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `id` | szabad szöveg | ✔ | Sorazonosító (nem motívum-ID). |
| `igehely` | `IGEHELY` | ✔ | Károli-igehely. |
| `lxx_igehely` | szabad szöveg | ✔ | Az `LXX_OS` szerinti igehely (pl. `Genesis 4:26`). |
| `heber_strong` | `STRONG` | ✔ (tematikus sornál üres) | A motívum héber Strong-tokenje, amelyre a döntés vonatkozik (az `elofordulasok.tsv` motívum-sorának `strong` mezője; ha a versben álló szó saját Strong-ja eltér, a `megjegyzes` jelzi). `nincs_heber_kulcsszo`-nál üres, ha az előfordulás-sor tematikus (nincs Strong). |
| `gorog_lemma` | szabad szöveg | `eltero_forditas`-nál ✔, `lxx_minusz`-nál, `nincs_heber_kulcsszo`-nál és `nyitott` sornál üres | A kutatói azonosítású görög megfelelő lemmája (ékezetes szóalak); `lxx_minusz`-nál nincs mit megadni (nincs görög megfelelő). `nyitott` sornál a jelölt csak a `megjegyzes`-ben áll. |
| `gorog_strong` | `STRONG` | | A görög Strong-szám, ha van. |
| `lxx_pozicio` | egész szám | | Az `LXX_OS` adott sorának `pozicio` mezője, ha a szóalak egyértelműen egy adott előfordulásra mutat. |
| `tipus` | zárt | ✔ (`nyitott` sornál üres) | `eltero_forditas` (a LXX más görög szóval fordítja, mint amit a motívum ÚSZ-i G-tokenje várna) \| `lxx_minusz` (a héber tagmondatnak/szónak nincs görög megfelelője a LXX-ben — LXX-minusz) \| `nincs_heber_kulcsszo` (F08: az ige-tartományú előfordulás-sor e versében nem áll a motívum héber kulcsszava, vagy a sor tematikus; LXX-döntés tárgytalan). A generált lexikon-oldal 3. szakasza `lxx_minusz`-nál „nincs megfelelő a görögben (LXX-minusz)" szöveget ír a Görög megfelelő cellába (LEXV2_2_BRIEF.md V2.6a G6). |
| `megjegyzes` | szabad szöveg | | Indoklás/forrás a döntéshez. |
| `bizonyossag` | zárt | | F08 (F08_LXX_DONTESEK_BRIEF.md 3. lépés): `biztos` (két független forrás egyezik: a Macula szó-szintű illesztése és az `LXX_OS` KK-kötésű versében ugyanaz a lemma a héber szó helyén) \| `valoszinu` (egy forrás, ellentmondás nélkül, vagy ellentmondásos források, felhasználói döntéssel feloldva (`feloldas=` kötelező)) \| `nyitott` (nincs forrás, vagy a források ellentmondanak — a munkalap-szóra vonatkozóan is, ha a Macula a verset csak részben illeszti; `tipus` és `gorog_lemma` üres) \| `nem_alkalmazhato` (csak és kizárólag `nincs_heber_kulcsszo` típusnál: a skála nem értelmezhető, mert nincs LXX-megfelelő, amit forrás igazolna). Üres: az F08 előtti kutatói döntés (LD001–LD004), a skála nélkül. |
| `proveniencia` | `PROVENIENCIA` | ✔ | F08: felhasználói döntéssel kitöltött sornál `dontes=<DT-tétel>(<pont>)`; ellentmondásos forrásoknál `feloldas=<DT-tétel>` (l. alább). |

**Ellentmondó források (F08, DT23; az `ellenoriz.py` 10. szabálya):** egy sor
forrásai akkor ellentmondók, ha a `bizonyossag` `valoszinu`, és a
proveniencia `forras=` mezője a két független forrást — `Macula_heber` **és**
`LXX_OS` — egyaránt felsorolja. (Két egyező forrás `biztos` lenne; ha mindkettő
szerepel, de a sor csak `valoszinu`, a források a munkalap-szóra nem egyeztek.)
Ilyen sornál a `feloldas=` mező kötelező, és a `megjegyzes`-nek ki kell mondania
az ellentmondást („ellentmondott”). **Nem ellentmondás**, ha a Macula az adott
szót nem illeszti (’’): ez hiányzó forrás, nem ellenkező állítás — az ilyen sor
`forras=` mezőjében a két független forrás közül csak az `LXX_OS` áll (pl.
LD021, LD048; LD050: `LXX_OS` + `Karoli_versmegfeleltetes`).

Ebben a körben (V2.2) a tábla csak fejlécet tartalmaz — a tartalmi feltöltés
a 2. kör (V2.8, ISTENTISZT-001 LXX-döntések) tárgya.

**F08 (FELADATOK #8):** a 87 függő igehely (`naplok/F17_87_hely.tsv`) 86 sort
kapott (LD005–LD090; a 4Móz 13:34 a HODIT-001 és a MENNY-001 közös sora); a
bemenet `naplok/F08_bemenet.txt`, a szkript `eszkozok/f08/f08_dontesek.py`.
A generátor (`eszkozok/lexikon_general.py`, `lxx_dontesek_index`) csak az üres
vagy `biztos` bizonyosságú, `eltero_forditas`/`lxx_minusz` típusú sorokat
jeleníti meg; a `valoszinu`/`nyitott`/`nem_alkalmazhato` sorok „kutatói
azonosítás függőben” jelöléssel jelennek meg (DT23; a `nincs_heber_kulcsszo`
sorok saját címkéje: N-F08b).
A szűrő a 3. (LXX) blokkon túl a „Rokon szavak” blokkot is érinti
(`rokon_szavak_strongok` a megjelenő sorok `gorog_strong`-jait olvassa).

---

### 2.12 `res_forras.tsv` — rés-forrás megfeleltetés (RENDER_BRIEF.md R1.1)

Kulcs: `id` + `res`. A lexikonoldal (`_TUDOMANYOS.md`) kilenc rése (a `tanitoi` és az `alkalmazas` kivezetés alatt,
DT643, DT756: a motívum sora a motívum teljes folyamatának lapgenerálásával kerül ki; sor nélkül a rés nem renderel;
a HAMART-001 mindkét sora kivezetve)
(`kivonat`, `2b`, `miert_fontos`, `minosites`, `alatamasztas`, `ertelmezes`,
`alkalmazas`, `tanitoi`, `modszertan`) motívumonkénti és résenkénti forrása — a
render-elv szerint a rés törzse nem a lexikonoldalon él, hanem a tanulmányban
(RENDER_BRIEF.md G1).

Az `alkalmazas` és a `tanitoi` rés a DT276 (#127) óta él: a lap „6/b. Alkalmazás
és tanítói egyezés” szakaszában állnak, a 6. Értelmezés után (a szakaszszámozás
nem tolódik). Az `alkalmazas` forrása a motívum kézi forrásának „5. Alkalmazás és
tanítványság” pontja, a `tanitoi` forrása a 7. lépés saját fájljának
(`motivumok/naplok/[ID]_tanitoi_kereses.md`) „Összegzés” szakasza — mindkettő a
meglévő jelölő-mechanizmussal, saját sorral. A még nem migrált motívumoknál
`forras=adat`, rögzített átmeneti mondattal; a jelölőket a #123 ciklusai teszik a
forrásba. A törzscikkben (`_TORZSCIKK.md`) a két rés nem jelenik meg (D34).

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `id` | szabad szöveg | ✔ | Motívum-ID (`motivumok.tsv` kulcsa). |
| `res` | zárt | ✔ | `kivonat` \| `2b` \| `miert_fontos` \| `minosites` \| `alatamasztas` \| `ertelmezes` \| `alkalmazas` \| `tanitoi` \| `modszertan` (az utolsó előtti kettő: DT276). |
| `fejlec` | szabad szöveg | ✔ | A rés fejlécsora a lexikonoldalon, szó szerint (RENDER_BRIEF.md G2/G4 — a `VAZ_SABLON` induló fejléce; a nulla-diff ezt bájtra megőrzi). Szerzőségi jelölés („*(kézi)*”, „*(generált)*”) nélkül (F123.GENKOR, DT603): a szerzőséget a Kolofon mondata adja; a határkeresés a régi, jelölt fejlécet is megtalálja. |
| `forras` | zárt | ✔ | `lap` (a lexikonoldal mai, kézzel írt rése, változatlanul — átmeneti, RENDER_BRIEF.md G12) \| `tanulmany` (a `tanulmany` mezőben megadott fájl `<!-- RÉS-KEZDET: [res] -->…<!-- RÉS-VÉGE: [res] -->` jelölői közötti törzse) \| `adat` (a generátor adatból írja, pl. 0 kapcsolatnál az `alatamasztas`, RENDER_BRIEF.md G16). |
| `tanulmany` | szabad szöveg | `forras=tanulmany`-nál ✔, egyébként üres | A forrásfájl relatív útvonala — a motívum tematikus tanulmánya (`tematikus_lezart/*.md`) vagy — a `minosites` résnél — a kereszthivatkozás-napló (`tematikus_lezart/naplok/*.md`), RENDER_BRIEF.md G14; a migrált motívumnál (#11, D34) a motívum kézi forrása (`motivumok/[ID].md`), a `tanitoi` résnél pedig a 7. lépés saját fájlja (`motivumok/naplok/[ID]_tanitoi_kereses.md`, DT276). `forras=adat`-nál: ha nem üres, a rés törzse maga ez a rögzített mondat (G16); ha üres, a generátor az adattáblából rendereli (F11 R, DT216): `alatamasztas` ← `kapcsolatok.tsv` `indoklas` (2.3), `2b` ← a `lexikon_hivatkozasok.tsv` szerephez nem rendelt sorai a motívum Strong-tokenjeire (2.5; ezeket a szerepmátrix nem rendereli; a `SECE_G`/`SECE_H` az arany lap óta a 2. szakasz 7. szerepében és a „Rokon szavak” táblázatában áll, itt kimarad, ma tehát csak az `MCGED` számít), `minosites` ← `jeloltek.tsv` (a TSK / Károli-KH `forras_kereses`-ű sorok) + a független megerősítés (TSK Votes ≥ 15 / Károli-KH ∩ a motívum előfordulás-igehelyei, 3.10.7 2.). Üres adatnál kimondott hiánymondat — kivéve az opcionális `2b` rést (DT597): ennek adat nélkül se fejléce, se olvasói bevezetője, se törzse, se proveniencia-sora nem kerül a lapra, mert adat nélküli szerkezeti blokk, nem kutatási üres eredmény; ugyanígy, ha a `forras=tanulmany` törzse csak a RENDER G15 helyőrzője („Nincs kiegészítő szótári adat.”). A sor a táblában megmarad: ha egyszer lesz `MCGED`-sor vagy kézi 2/b, a rés magától megjelenik. Az `ellenoriz.py` 31. szabálya a migrált lapon (E28-lista) sértésnek jelzi a lapon álló adat nélküli 2/b-t; a régi sablonú, nem migrált lapon jelentésként, mert azokat a DT507 (a) szerint a #123 migrációjáig nem generáljuk újra. Más rés üres mezővel hiba. Az így generált rés törzse elöl `<!-- GENERÁLT-RÉS: [rés] \| general.py --cel lexikon \| forrás: … -->` jelölőt, a végén proveniencia-sort (`scope=id:[ID] \| forras=… \| ts=…`) kap, a `fejlec` pedig `*(generált)*` végű (a határkeresés a régi `*(kézi)*` alakot tartalékként elfogadja). |

A tábla `forras=lap` sorainál a `tanulmany` mező üres: az 1. menetben a 7
helyőrzős lexikonoldal mind a 49 rése `lap` forrású (RENDER_BRIEF.md G12); a
2. menet végére minden sor `tanulmany`-ra vált (a `lap` érték eltűnik).

---

### 2.13 `szotar_szerepek.tsv` — szótári szerepmátrix (RENDER_BRIEF.md R1.5, G6)

Kulcs: `nyelv` + `sorrend`. 13 szerep × 2 nyelv = 26 sor, statikus tábla (nem
motívumonkénti): melyik szótári forrás felel meg egy adott „kérdéstípusnak"
(pl. „Alapjelentés", „Mélységi szócikk") mindkét nyelven, és a forrás ma
adatosítva van-e a projektben.

*A „Nyelvi háttér” szerep (8. sorrend) forrása DT1040 óta mindkét nyelven a Strong-származtatás; héberül mellé a BDB-etimológia (az OSHL gyökkötése, `bdb_id`), görögül a Thayer (ha ad eredetet) és az LSJ (ha releváns) fejének eredet-zárójele (F263; a lap forrásonként külön sort ad, a hallgatás kimondva; a Thayer/LSJ-zárójel gépi szűrővel).*

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `nyelv` | zárt | ✔ | `gorog` \| `heber`. |
| `sorrend` | egész szám | ✔ | 1–10, 12, 13 és 14, a szerep-lista rögzített sorrendje (azonos mindkét nyelven); a 11-es érték nincs kiosztva. A 12. a „Tematikus index” (Nave, F18, DT29 (j)); a 13. a „Károli-megfelelők (+ SZPA)”, a 14. a „Rejtett / hamis párhuzam” (F78, DT-M4 = DT76 (9); mindkettő nyelvfüggetlen, a 12. mintájára két sor, `javaslat` állapottal, amíg a #22 nem teljes; a 14. a 13.-ból származtatott lekérdezés, a render külön blokkja); az első 10 az eredeti szerepkészlet. |
| `szerep` | szabad szöveg | ✔ | A szerep megnevezése (pl. „Alapjelentés", „LXX-híd"). |
| `forras` | szabad szöveg | ✔ | A szerepet ma (vagy célként) kitöltő forrás megnevezése. |
| `allapot` | zárt | ✔ | `adatosítva` \| `nincs adatosítva` \| `nincs forrás` \| `javaslat` (F05_SZOTAR_BRIEF.md D27, S1.6; `javaslat`: F18.12, DT29) — a RENDER_BRIEF.md G6 záró bekezdése szerint: adatosítva a TBESG, TBESH, Thayer, BDB, UBS DNTG (a meglévő import), SDBH domének, LSJ és az LXX-híd (mindkét irány); a többi (Girdlestone, UBS DBH glossza+referencia, Mounce-kiegészítő önmagában, SECE, BDB-etimológia, kiejtés) a `F05_SZOTAR_BRIEF.md` tárgya. **`nincs forrás`** (D27): a szerepnek az adott nyelven nincs a D17 forrásszabálynak megfelelő forrása — VÉGLEGES állapot, nem pótlandó hiány (szemben a `nincs adatosítva`-val, amely ígéretet sugallna); pl. a görög 3. szerep, ha a Translation Words elutasításra kerül (S0b.2 küszöbe alatt). **`javaslat`** (F18.12): az adat a repóban van, de teljessége/helyessége független igazolással nincs megerősítve (a 12. „Tematikus index” szerep, a Nave-import, l. `naplok/F18_import_naplo.md`; a 13. és 14. szerep, F78 / DT-M4: az adat még nincs meg, a #22 Károli–Strong párosítás nem teljes — a sor a mátrix metaadata, nem adatosítás); a generátorok ezt nem adatosítottnak kezelik (csak az `adatosítva` érték számít adatosítottnak). |

A törzscikk (`_TORZSCIKK.md`) 5. szakaszának szerep-mátrixa ebből a táblából
épül; a lefedettségi mátrix (szavanként) a belső adatmodellből (G5).

### 2.14 `forditasok.tsv` — fordítási gyorsítótár (F05_SZOTAR_BRIEF.md S1, S1.1)

Kulcs: `szotar` + `strong` + `entry_id` + `jelentes_szam` + `mezo`. Minden
magyar szótári fordítás egyetlen helye — a `lexikon_hivatkozasok.tsv`
`forditas_hu` oszlopát (l. 2.5) és a megszűnt `forditas_ubs.tsv`-t (l.
2.10) váltja fel, egységes sémában, amely megegyezik az `eszkozok/fordit.py`
`KIMENET_FEJLEC` kimenet-oszlopaival — a jövőbeli gépi fordítás (FELADATOK
#7) ugyanide ír majd.

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `szotar` | szabad szöveg | ✔ | A 2.5 `szotar` zárt listája (BDB, TBESH, TBESG, Thayer, LSJ, …), **plusz** `UBS_DNTG` a megszűnt `forditas_ubs.tsv` soraihoz, és (F121, DT387) `UBS_DBH`. |
| `strong` | `STRONG` | ✔ | |
| `entry_id` | szabad szöveg | ✔ | `szotar=UBS_DNTG` esetén a `UBS_DNTG_jelentesek.tsv` `lexid` mezője (a régi `forditas_ubs.lexid`); egyébként azonos a 2.5 `entry_id` értelmezésével. |
| `jelentes_szam` | union (l. 2.2.2) | ✔ | `szotar=UBS_DNTG` esetén a Louw–Nida `entry_kod` (pl. `33.176`, a régi `forditas_ubs.entry_kod`); egyébként azonos a 2.5 `jelentes_szam` értelmezésével. **Szakaszonkénti BDB-sor (F128, DT285 (a)):** `sz<sorszam>`, a `adat/bdb_szakaszok.tsv` (2.30) `sorszam`-a (pl. `sz12`); egy szakasz egy sor, a Strong teljes magyar szövege nézet (l. lent). |
| `mezo` | zárt | ✔ | Melyik forrásmezőt fordítja ez a sor: `forditas_hu` (a 2.5 `szoveg_en`-jét), `definicio_hu` vagy `glosszak_hu` (a régi `forditas_ubs.tsv` két oszlopa). |
| `forras_hash` | szabad szöveg | ✔ | A forrásszöveg (az eredeti nyelvű, EN) SHA-1 hexdigestje (`hashlib.sha1(szoveg).hexdigest()`), UTF-8 kódolásból. Eltérés a forrás-hash és az újraszámolt hash között `ellenoriz.py`-sértés (S1.5, 13. szabály). A forrásszöveg a `lexikon_hivatkozasok.tsv` `szoveg_en`-je (UBS-nél a `UBS_DNTG_jelentesek.tsv`; **`szotar=UBS_DBH` esetén** `entry_id` = `lexid`, `jelentes_szam` = `—`, és a `konkordancia/UBS_DBH_jelentesek.tsv` `definicio_rovid` (`mezo=definicio_hu`) vagy `glosszak` (`mezo=glosszak_hu`) oszlopa, strongonként az első sor; a feloldó `eszkozok/glossza_lexikon_forditas.py` `dbh_forras_idx`, ezt importálja az `ellenoriz.py` 13. szabálya); ha ott nincs sor, és a sor `szotar ∈ {Thayer, BDB}`, `jelentes_szam=teljes`, `mezo=forditas_hu`, akkor a `konkordancia/Thayer_teljes.tsv` / `BDB_teljes_unabridged.tsv` `Teljes_szocikk` mezője (kulcs: `strong` → `Strong_padded`, az `entry_id`-nek a `Strong_eredeti`-vel kell egyeznie; F28 DT24 (b)). **Az `sz<n>` sor (F128, DT286 (1)):** a fordítónak átadott szakaszszöveg SHA-1-e: a 2.30 sor `jel` + `szoveg`-e egy szóközzel, a 2.31 `hivatkozas` / `javitva` javításaival, pe/mem csere és határtoken nélkül (`eszkozok/bdb_jelolt/szakasz_bemenet.py`, `szakaszok()[i].hash`). A 674 régi `teljes` BDB-sor a TSV-alapon marad (674/674 egyezik, F128 M0); a két alap a `jelentes_szam`-ból válik el, a TSV-cseréig (DT231 (d), DT269 (1)). |
| `forditas_hu` | szabad szöveg | ✔ | A fordítás szövege — ugyanaz a tartalmi szabály, mint a 2.5-ben leírt `forditas_hu`-nál. |
| `allapot` | zárt | ✔ | `kezi` (a migrált, ember által korábban jóváhagyott sorok; az F28-ban a felhasználó által jóváhagyott Opus-fordítás) \| `opus` (a teljes Thayer-/BDB-szócikk Opus-fordítása, kapukon átment, emberi jóváhagyás nélkül, l. `F28_EMELES_BRIEF.md` E4) \| `sonnet` (a teljes Thayer-/BDB-szócikk Sonnet-fordítása, kapukon átment, emberi jóváhagyás nélkül; F38, DT-F38e; **F121:** az `UBS_DBH` definíció- és `UBS_DNTG` glossza-sorok Sonnet-fordítása, a jóváhagyott v4 terminológiával, kapukon átment, DT234/DT389) \| `pilot` (az `eszkozok/fordit.py` próba-kimenete, l. `F03_FORDITAS_PILOT_BRIEF.md`) \| `elavult` (a `forras_hash` már nem egyezik, `ellenoriz.py` javaslata). **F128 (DT289):** a szakaszonként újrafordított Strong régi `teljes` sora nem törlődik, hanem `elavult` lesz, a `megjegyzes` a felváltást jelöli (`emeles.py szakasz_beir --regi-elavult`); `kezi` régi sor csak `--kezi-felulir`-ral (a H8415-ről a DT290 dönt). |
| `modell` | szabad szöveg | | A fordító LLM modell-azonosítója (pl. `anthropic/claude-haiku-4.5`); üres, ha `allapot=kezi` és nem model-fordítás. Az F28 jóváhagyott (`kezi`) Opus-fordításainál kitöltve marad (`claude-opus-5-5`); az F38 `sonnet` soraiban a Sonnet modell-azonosítója (`claude-sonnet-5-5`). Az `emeles.py rogzit --modell` kötelező (nincs alapérték): a címke a ténylegesen fordító modellt jelöli (F38.265) — a jóváhagyás az állapotot változtatja, a provenienciát nem. Később kiegészített fordításnál a kiegészítő modell a régi után áll: `claude-sonnet-5-5; claude-opus-5-6 (kiegészítés)` (F241-KI23.26). |
| `datum` | `DATUM` | ✔ | A migrált soroknál a forrás utolsó tartalmi módosításának git-dátuma (a `lexikon_hivatkozasok.tsv` soraira) vagy a korábbi `forditas_ubs.proveniencia` jóváhagyási dátuma (az UBS-soroknál); új soroknál a fordítás dátuma. |
| `terminologia_verzio` | szabad szöveg | | A 2.15 `terminologia.tsv` verziója, amellyel a fordítás készült; üres a migrált (a terminológia-tábla előtti) soroknál. |
| `megjegyzes` | szabad szöveg | | A megszűnt `forditas_ubs.tsv` `megjegyzes` oszlopának öröksége — lábjegyzet-hivatkozás vagy a fordítói döntés indoklása. A render nem olvassa (csak emberi/archív jegyzet); üres a legtöbb sornál. |

**Forrásfájlból feloldott sorok (F121, ALVIL-001 menet; DT408).** Ahol nincs `lexikon_hivatkozasok.tsv`-sor, a 13. szabály forrásszövegét a `eszkozok/glossza_lexikon_forditas.py` `tovabbi_forras` feloldója adja a konkordancia-fájlból (az `ellenoriz.py` hívja): `TBESH` / `TBESG` (`entry_id` = Strong, `jelentes_szam` = `teljes`, `mezo` = `forditas_hu`): a `TBESH.txt` / `TBESG.txt` sor 7. és 8. oszlopa (rövid glossza + szócikk) a TBESH-oldal tisztításával (`tbesh_konszolidalt_import.clean`: a HTML-jelölők szóközzé, a szóközök összevonva), egy szóközzel egybefűzve; `tW_szocikkek` (`entry_id` = `tw_id`, `strong` = a cikk `strong` oszlopának első eleme, `jelentes_szam` = `—`): a `tW_szocikkek.tsv` `szoveg`-e; `MCGED` (`entry_id` = `gk_szam`, `jelentes_szam` = `—`, `mezo` = `glosszak_hu`): a `MCGED_teljes.tsv` `glossza`-ja; `LSJ` (`entry_id` = a Strong, `jelentes_szam` = `teljes`): a `LSJ_teljes.tsv` `Teljes_szocikk`-e a `Strong_padded` szerint; `BDB`, `jelentes_szam` = `nyelvi_hatter` (`entry_id` = Strong): a `BDB_etimologia_kezi_hatarok.tsv` `nyelvi_hatter`-e. A `sonnet` állapot ezekre a sorokra is áll; az `allapot` = `kezi` sor a már jóváhagyott `teljes` sor változatlan szakasza (megjegyzés).

**A görög rövid jelentés (F121, DT428).** `szotar = TBESG`, `entry_id` = `strong` = a Strong (`G0071`), `jelentes_szam = rovid`, `mezo = glosszak_hu`: a 7. szerep (SECE) görög szavainak rövid magyar jelentése. Forrása a `TBESG.txt` sor 7. oszlopa (Strongonként az első sor; `forras_hash` = ennek SHA-1-e; feloldó: `glossza_lexikon_forditas.tovabbi_forras`). A generátor (`lexikon_general.rovid_jelentes`) ezt keresi; ahol nincs, az angol glossza + `fordításra vár`. Az `allapot` = `sonnet`. A héber párja az `adat/glosszak_heber_hu.tsv` (2.39).

**A tW-szócikk címe és a szemantikai domén neve (F182, A11, A12).** `szotar = tW_szocikkek`, `strong` = a cikk `strong` oszlopának első eleme, `entry_id` = `tw_id`, `jelentes_szam = cim`, `mezo = glosszak_hu`: a `tW_szocikkek.tsv` `cim` oszlopa (a 3. szerep magyar címe, az azonosító helyett). `szotar = SDBH` / `SDGNT`, `strong` = a szó Strongja, `entry_id` = a `domen_kod`, `jelentes_szam = domen`, `mezo = glosszak_hu`: a `SDBH_domenek.tsv` / `SDGNT_domenek.tsv` `domen` oszlopa (a 4. szerep doménneve). A `forras_hash` a forrásszöveg SHA-1-e; feloldó: `glossza_lexikon_forditas.tovabbi_forras`. A generátor (`lexikon_general.tw_cim_magyar`, `domen_magyar`) az új szerkezetű lapon ezt keresi; ahol nincs, az angol név + `fordításra vár`. Az `allapot` = `sonnet`; az F241.5 (N244) 32 sora (az ISTENTISZT-001 hiányzó tW-címei és doménnevei) `opus`, a végrehajtó session fordítása, a `modell` mezőben a tényleges modellel.

**Szakaszonkénti BDB-sorok (F128; DT181 (b), DT269 (1), DT285–g).** A #38 a 7. adag előtti újrafordító adagtól
(DT289: a 98 N-F107b Strong) szakaszonként fordít: a bemenet a `szakasz_bemenet.py` tokenes szövege (minden szakasz előtt
`⟪<sorszam>⟫`), a prompt `forditas/prompt_v5.md`, a rögzítés `emeles.py szakasz_rogzit` → `szakasz_beir`. Egy Strong nem
`elavult` `sz<n>` sorai együtt a Strong összes szakaszát lefedik (a `szakasz_beir` és a 13. szabály ellenőrzi). **A Strong
magyar szövege nézet:** a közös összefűző (`szakasz_bemenet.strong_magyar` / `strong_magyar_sorok`) a nem `elavult` `sz<n>`
sorokat sorszám szerint, egy szóközzel fűzi össze; ha ilyen nincs, a `teljes` sort adja (a nem `elavult` elsőbbséggel). **A
jóváhagyott sor elsőbbsége (DT290 (3)):** ha a Strongnak nem `elavult`, `kezi` `teljes` sora van (H8415), az az érvényes,
amíg a szakaszsorok nem mind `kezi`-k; a nem `kezi` szakaszsorok mellé `szakasz_beir --kezi-marad` (a régi sor érintetlen), a
jóváhagyott (`--allapot kezi`) szakaszsorokhoz `--regi-elavult --kezi-felulir` (ekkor lesz a régi `elavult`). **Az olvasók
(DT291 (a), F128.10–.14) ezt az összefűzőt használják:** az olvasó szerver `bdb_magyar` / `bdb_magyar_meta`
(`olvaso_szerver/lekerdezesek.py`; a meta a felhasznált sorok modelljei és legkésőbbi dátuma), a `hu_illeszt.py` (2.32), a
`bdb_adatblokk.py --karoli-epit` kész halmaza (`teljes` vagy `sz<n>` sor); a 13. szabály (`ellenoriz.py`, CI E1) az `sz<n>`
sor forrásszövegét a szakasztáblából veszi (a `forras_hash` fenti alapja). A #60 pilot (`olvaso_pilot/adat.py`) nincs
átállítva (csak újragenerálásnál számít; DT291 (a)). A 9 táblán kívüli Strong (H0747, H1753, H3367, H3848, H4123, H4725, H6433, H7560, H8065) és a Thayer a régi
`teljes` úton (prompt v4) fordul (DT288 (2)); a `reszleges` / `sikertelen` / `csonk` illesztésű Strong is szakaszonként.

**Thayer `sz<n>` sorok (F132, F145; DT353).** A Thayer a #132 óta szakaszonként is fordul (`eszkozok/thayer_jelolt/forditas.py`, prompt
`forditas/prompt_v5_1.md`); az `sz<n>` sor `forras_hash`-e a `thayer_bemenet.szakaszok()[i].hash`: a 2.34 sor `jel` + `szoveg`-e egy szóközzel, a 2.38 `javitva`
beszúrásaival (a `beolvasztva` sor szövege már a sorban áll, F241-KI23.4). A 13. szabály (`ellenoriz.py`) a `szotar = Thayer`, `sz<n>` sor forrásszövegét ebből veszi (az `entry_id` a Strong eredeti alakja, `G86`), és a
nem `elavult` `sz<n>` sorok lefedettségét a BDB-vel azonos módon ellenőrzi. A CI **E19** (`szabalyok.py`) a `lexikon_hivatkozasok.tsv` `jelentes_szam = teljes`
sorát fedettnek veszi, ha a Strongnak (szótár + strong + entry_id) a szótár összes szakaszát lefedő, nem `elavult` (`opus` / `sonnet` / `kezi`) `sz<n>` sorai vannak
(a szakaszkészlet a 13. szabályéval azonos forrásból, a 2.30 / 2.34 táblából); részleges lefedettség nem fed.
**A 13. szabály súlyossága (F186, N-F186c, orkesztrátori döntés, 2026-11-10).** SÉRTÉS: a duplikált kulcs, az ismeretlen
`allapot`, a hiányzó forrásszöveg, a nem `elavult` sor eltérő `forras_hash`-e, a fölös (nem létező szakaszra mutató) `sz<n>`
sor, és a fordítatlan szakasz (a Strong nem `elavult` `sz<n>` sorai nem fedik a szakaszait) — kivéve a két JELENTÉS-esetet:
(1) az `elavult` sor eltérő `forras_hash`-e (újrafordításra vár; a jelentés számlálója mutatja, hány); (2) a fordítatlan
**Thayer**-szakasz, ha a Strong egyetlen lexikonlap szólistáján sem szerepel. A lap szólistája: a `lexikon/*_TUDOMANYOS.md`
lapok motívumainak gerincszavai (`lexikon_general.motivum_strong_tokenek`, a motívum `elofordulasok.tsv`-sorainak `strong`-ja)
és peremszavai (`lexikon_general.rokon_szavak_strongok`: a motívum verseinek `lxx_dontesek.tsv` `gorog_strong`-ja, ha van nem
kiegészítő lexikonhivatkozása); a számítás: `ellenoriz.lap_strongok`. Lapon szereplő Strong fordítatlan szakasza SÉRTÉS
marad (a lapot a #7 újrafordítása javítja). A BDB-szakasz lefedése változatlanul SÉRTÉS. Ok: az F186 szakasz-újraszámozása
(`naplok/F186_jelentes.md` 9.2, 9.8).
**Az összevont szakasz régi sorai (F186, DT718, orkesztrátori döntés, 2026-11-10; a DT289 elvének alkalmazása).** Ha a
szakasztáblában szakaszok összevonódnak (2.34: az egymást követő, azonos útvonalú szakaszok), a régi `sz<n>` sorok egy új
kulcsra esnének. A régi sor nem törlődik: a csoport első sora az összefűzött sor (`sz<új>`, a régi fordítások egy szóközzel
fűzve; `elavult`, kivéve, ha a fűzött szöveg hűen fedi az összevont forrásszöveget és ezt a `megjegyzes` kimondja, pl. a G5590
sz5), a többi régi sor **összevonási tagsor**: `jelentes_szam = sz<új>~<régi>` (pl. `sz5~6`: az új sz5-be fűzött régi sz6),
`allapot = elavult`, a mezői különben a régi sor értékei, a `megjegyzes` az összefűzött sorra mutat, az összefűzött sor
`megjegyzes`-e a tagsoraira („tagsor: sz5~6”). Ez a `jelentes_szam` union (2.2.2) egy alakja; a kulcs (szótár + strong +
`entry_id` + `jelentes_szam` + mező) így egyedi marad. A tagsor nem `sz<n>` alakú, ezért a szakasz-fogyasztók (a lefedés, a
Strong magyar szövege, a szólista, az E19) kihagyják. A 13. szabály a forrásszöveg nélküli **`elavult`** tagsort JELENTÉS-nek
veszi (külön számlálóval), a nem `elavult` tagsort SÉRTÉS-nek. Írja: `eszkozok/thayer_jelolt/forditas_atkulcsol.py --osszevonas`
(egyszeri, idempotens, bájtőrző). **Általános mód (F203):** a `bont.py` bármely későbbi szabályváltozása után a
`forditas_atkulcsol.py --regi-rev HEAD [--ir]` fut (a commit előtt, a régi tábla a HEAD-ből): a régi szakaszt a szócikk szövegében
elfoglalt helye szerint a mai szakaszra vetíti (legnagyobb átfedés), azonos hash-nél átkulcsol, különben `elavult`; az egy mai
szakaszra eső több régi sor a fenti összefűzött sor + tagsor alakot kapja, a meglévő tagsor a fősorát követi. A mai táblán
önmagával összevetve a terv üres (`teszt_forditas_atkulcsol.py`, `Mai`). Az átkulcsolt és a változatlan sor `datum`-a és `terminologia_verzio`-ja a fordításé marad;
új dátumot csak a ténylegesen új vagy összefűzött sor kaphat.
A hívás egysége (DT287 (2)): 20 000 karakterig a Strong egészben, fölötte ≤ ~10 000 karakteres szakaszcsoportok
tokenhatáron. A kapuk: a 14. szakasz-kapu (`forditas_kapuk.ellenoriz_szakasz`), a 9. tagolás szakaszonként, a többi a token
nélküli szövegen (`kapuk_futtat_szakaszos`).

**Migráció (S1.1, 51 sor):** 11 sor a `lexikon_hivatkozasok.tsv` akkor
töltött `forditas_hu` celláiból (`mezo=forditas_hu`), 40 sor a megszűnt
`forditas_ubs.tsv`-ből (20×`definicio_hu` + 20×`glosszak_hu`). A megszűnt
`forditas_ubs.tsv` `megjegyzes` oszlopa (4 sor: G1311/88.266, G1944/33.475,
G5351/88.266, G5590/9.20) a `megjegyzes` mezőben őrződik meg, mindkét
származó soron (`definicio_hu` és `glosszak_hu`) — l. `NYITOTT_FELADATOK.md`
N34 (lezárva).

### 2.15 `terminologia.tsv` — fordítási terminológia (F05_SZOTAR_BRIEF.md S2, D26)

Kulcs: `angol` + `verzio`. Kézzel bővítendő tábla: angol szakkifejezések és
rövidítés-feloldások rögzített magyar megfelelője, amelyet az
`eszkozok/fordit.py` (és a jövőbeli élesített gépi fordítás, FELADATOK #7)
a fordítói promptba fűz be, hogy a fordítás konzisztens maradjon szótárak
és futások között.

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `angol` | szabad szöveg | ✔ | Az angol szakkifejezés vagy rövidítés, ahogy a forrásszótárban áll (pl. `cf.`, `spirit`). |
| `magyar` | szabad szöveg | ✔ | A rögzített magyar megfelelő. |
| `megjegyzes` | szabad szöveg | | A feloldás indoklása vagy eredete (pl. melyik próbafuttatásból igazolódott). |
| `verzio` | `v<N>` | ✔ | A terminológia-tábla verziója; a `forditasok.tsv` `terminologia_verzio` mezője erre mutat. |
| `kapu` | `igen` / `nem` | | DT27: ellenőrzi-e a fordítási kapu (`eszkozok/forditas_kapuk.py`, 5. terminológia) a sort. `nem`: a sor a fordítói promptba bekerül, de a kapu nem követeli meg a magyar alakot — azoknál a soroknál, amelyek forrásbeli angol alakja nem egyértelmű kulcs (szórend, minta, többjelentésű szó). Hiányzó vagy üres érték: `igen`. A `forditasok.tsv` 14. szabálya (`ellenoriz.py`, verzió-elmaradás) ettől független. |

A pontos kulcsolásban (l. a v3 bekezdést) csak a `kapu=igen` hosszabb kulcs vonja el
a rövidebb kulcs előfordulásait; a `kapu=nem` hosszabb kulcs (pl. `which see`)
belsejében álló rövidebb előfordulás (`see`) a rövidebb, `kapu=igen` soré marad, így
egy `kapu=nem` sor nem vehet ki a kapu alól ellenőrzött sort (ELLENOR_DT27, F28.46). Az oszlop bevezetése (DT27) nem emelte a `verzio`-t:
a sorok tartalma nem változott, csak az ellenőrzésük módja.

**Induló tartalom (D26):** a `naplok/FORDITAS_P_terminologia.tsv` 13 sora,
változatlanul, `v1` verzióval.

**v3 (F28, DT26):** az emelés jóváhagyott szakkifejezései (alaktan, rövidítés-feloldások,
szerzőnevek, könyvnevek). Ha egy kulcs egy hosszabb kulcs része (`compare` ⊂ `מִן compare`),
a fordítási kapu (`eszkozok/forditas_kapuk.py`) a forrás hosszabb kulcson belüli
előfordulásait a hosszabbik sorhoz rendeli: a kulcs maga a forrásbeli alak, a
megkülönböztetés a kulcsban van, nem a kapu lazításában.

### 2.16 `kiejtes_szabalyok.tsv` — görög átírási szabálytábla (F05_SZOTAR_BRIEF.md S3)

Kulcs: `sorszam`. **Generált célra szolgáló, de kézzel karbantartott** tábla:
az `eszkozok/kiejtes.py` (S1.3) ebből olvassa a görög SBL-stílusú (Unicode
makronos) akadémiai átirat → magyaros kiejtés szekvenciális, literális
(nem regex) cseréinek rendezett listáját. A bemenet a `TAGNT_kivonat.tsv`/
`TBESG.txt` „Kiejtés” oszlopa.

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `sorszam` | egész szám | ✔ | Az alkalmazás sorrendje — **kötelező betartani**, mert egyes szabályok csak egy másik szabály előtt/után helyesek (pl. a `z`→`dz` a `s`→`sz` előtt, az `ou`→`ú` a `u`→`ü` előtt). |
| `minta` | szabad szöveg | ✔ | A cserélendő literális Latin (SBL-átiratos) részstring. |
| `csere` | szabad szöveg | ✔ | A magyaros megfelelő. |
| `megjegyzes` | szabad szöveg | | A szabály indoklása, jellemző görög betű/eset, és — ha van — egy igazoló példa a `naplok/SZOTAR_kiejtes_tesztkeszlet_tiszta.tsv` aranykészletéből. |

**Két eset NEM szerepel a táblában, kódszinten (`eszkozok/kiejtes.py`
`atir()`) van maszkolva, mert egy egyszerű szekvenciális csereként
tévesen viselkedne:** a σσ (dupla szigma) → `ssz` (a magyar geminációs
helyesírás miatt — a `s`→`sz` szabály a maszkolás nélkül a `ssz`-ben
bennmaradó két bare `s`-t újra feldolgozná), és az αυ/ευ diftongusok
`u`-ja (nem álló upsilon, nem válhat `ü`-vé — l. `καύχημα` → `kauchēma`
→ `kaukhéma`, nem `kaükhéma`).

**Állapot (S1.3, validálva):** a 24 sor az `eszkozok/kiejtes.py
--ellenoriz` szerint mind a 26 tesztelhető „arany” görög párt (a 30
egyedi párból 4 kontextus-függő kimaradt) hibátlanul adja vissza —
`naplok/SZOTAR_S1_kiejtes_jelentes.md`. **D32:** az S1.2-es első
változat tévesen `y`-t használt az upsilonra (ellenőrzés nélküli
feltételezésből); a tényleges forrás (`TBESG.txt`/`TAGNT_kivonat.tsv`)
sima `u`-t ad — javítva. A 100%-os egyezés önmagában nem elfogadási
érv — l. a jelentés lefedettségi és kihagyásos (leave-one-out) részét.

### 2.17 `kiejtes_kivetelek.tsv` — kiejtés-kivételek (F05_SZOTAR_BRIEF.md S3, D15)

Kulcs: `nyelv` + `alak`. Kézzel bővítendő/jóváhagyandó tábla, kettős
szereppel: **görögül** felülírja/kiegészíti a `kiejtes_szabalyok.tsv`
szabálytábla-alapú átirat egy-egy ismert, kivételes esetét; **héberül** ez
a jóváhagyott forrás, amely mindig elsőbbséget élvez. A DT430 (2026-10-30) óta jóváhagyott
sor híján a render a pontozott héber szóból gépi magyaros kiejtést ad
(`eszkozok/heber_kiejtes.py`, a DT430 R1–R8 szabályaival), a lapon jelölés nélkül
(DT430 kiegészítés, 2026-10-30); a ragozott alak (teljes szó: előtag + tő + toldalék) mindig a saját gépi
kiejtését kapja. A korábbi szabály (S3: héberül csak ez a tábla, gépi kiejtés nincs) ezzel
megszűnt. A tábla héber sorai lemma-szintűek; a ragozott alakokra vonatkozó lexikai
kivételek (כָּל → kol, חָכְמָה → chochmá, Jeruzsálem → jerúsálajim, tetragramma → Jahve) az
átíró szabályai között vannak.

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `nyelv` | zárt | ✔ | `gorog` \| `heber`. |
| `alak` | szabad szöveg | ✔ | A forrás (SBL-átiratos vagy OSHL-átiratos) lemma vagy szó szerinti alak, amelyre a kivétel vonatkozik. |
| `kiejtes` | szabad szöveg | ✔ | A jóváhagyott magyaros kiejtés. |
| `megjegyzes` | szabad szöveg | | Eredet/indoklás (pl. `KIEJT-migracio`, vagy — héber jelölteknél, S1.7/S2.1 után — az OSHL-jelöltlista hivatkozása és a jóváhagyás dátuma). |

**Induló tartalom (S1.2):** az `eszkozok/torzscikk_general.py` kódbeli
`KIEJT` szótárának 5 sora (3 görög: `epikaleō`, `kaleō`, `boaō`; 2 héber:
`qa.ra`, `shem`) — a kódbeli `KIEJT` tábla ezzel párhuzamosan, változatlanul
megmarad (nulla-diff, D30/D31); a kódbeli tábla kivezetése az S2.1 tétele.
**A 26 héber lemma-kiejtés-jelölt (D28) az S1.7-ben készül, de csak az
ÁLLJ-jóváhagyás után, az S2.1-ben kerül ide.**

### 2.18 `kiejtes_heber_jeloltszabalyok.tsv` és `kiejtes_heber_kivetelek.tsv` — héber kiejtés-jelölt gépezet (F05_SZOTAR_BRIEF.md S1.7, D34–D37)

Két tábla, amelyek EGYÜTT állítják elő a `naplok/SZOTAR_S1_heber_jeloltek.tsv`
JELÖLT-listát (`eszkozok/heber_kiejtes_jeloltek.py`) — egyik sem a végleges,
render által olvasott `kiejtes_kivetelek.tsv` (2.17); abba csak kézi
jóváhagyás után, az S2.1-ben kerülnek be a jóváhagyott jelöltek.

**`kiejtes_heber_jeloltszabalyok.tsv`** — kulcs: `sorszam`. Szekvenciális,
literális (nem regex) csereszabályok az OSHL `atiras` mezőn (SBL Academic
stílus), a görög `kiejtes_szabalyok.tsv` (2.16) mintájára, de külön táblában
(eltérő ábécé, eltérő szabályhalmaz — aleph/ajin elhagyás, š/ṣ/ṭ/ḥ/q/y
átirata, hosszú/redukált magánhangzók).

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `sorszam` | egész szám | ✔ | Az alkalmazás sorrendje — kötelező betartani. |
| `minta` | szabad szöveg | ✔ | A cserélendő literális OSHL-átiratos részstring — sosem üres (ez maga a keresett minta). |
| `csere` | szabad szöveg | | A magyaros megfelelő; üres, ha a `minta` egyszerűen törlődik (l. az aleph/ajin-szabályt). |
| `megjegyzes` | szabad szöveg | | A szabály indoklása, jellemző héber betű, igazoló példa. |

**A begadkefat-spirantizáció (ב/כ/פ → v/ch/f, D34) NEM ebben a táblában
van** — pozíciófüggő (dagesh/szókezdő helyzet), az OSHL `atiras` maga nem
jelöli, ezért a pontozott `oshl_lemma` mezőt elemző `spirantize()` lépés
(`eszkozok/heber_kiejtes_jeloltek.py`) végzi, a szabálytábla ELŐTT.

**`kiejtes_heber_kivetelek.tsv`** — kulcs: `strong`. Kézi felülbírálás,
amit a generátor a szabályfutás UTÁN alkalmaz (pl. H2555 → „hámás”, D36,
a `ḥ→ch` szabály gépies eredménye helyett).

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `strong` | `STRONG` | ✔ | A felülbírált Strong-szám. |
| `ertek` | szabad szöveg | ✔ | A jóváhagyott magyaros kiejtés-jelölt. |
| `indok` | szabad szöveg | ✔ | Miért tér el a szabályszerű eredménytől. |
| `datum` | `DATUM` | ✔ | A döntés dátuma. |

**Ki írja, ki olvassa:** mindkét táblát kézzel bővíti a felhasználó (chat
jóváhagyással); egyedül az `eszkozok/heber_kiejtes_jeloltek.py` olvassa
őket. A render (`lexikon_general.py`/`torzscikk_general.py`) egyiket sem
olvassa — az S1.7 jelölt-lépés, nem az S2 render-lépés tartozéka.

### 2.19 `licencek.tsv` — licenc-leltár (F24, FELADATOK #24, D41)

Adatkészletenként **egy** sor; a licenc **adatkészlet-szinten** él, a sorszintű adat a
dataset-azonosítón át örökli (a sorszintű proveniencia nem változik). Ez a **leltár, nem jogi
vélemény**: kereskedelmi vagy nyilvános kiadás előtt jogásznak kell átnéznie.

**Ez a licenc egyetlen forrása.** Minden generált nézetnek (render, törzscikk, lexikonoldal,
nyilvános kiadás) ebből kell olvasnia; a licenc-besorolás másutt (kódkonstans, README-mondat)
legfeljebb tükör, és ha ellentmond, **ez a tábla az irányadó**. (A `lexikon_general.py` a licenc-állapotot és a rövid címkét innen olvassa; a `LICENC`-konstans és a
`TISZTAZATLAN_SZOTARAK` megszűnt: F42 / DT-F42g, N9 lezárva, l. lent.)

Kulcs: `dataset`. Fejlécsorok `#`-tel; olvasás `split('\t')`.

| Mező | Értékkészlet |
|---|---|
| `dataset` | a `datasetek.tsv` azonosítója, ha van ilyen; egyébként a konkordancia/ tábla- vagy forrásneve (`TBESH`, `LXX_OS`, `UBS_DBH`, `MCGED`, `tW_szocikkek`, ...); a szerepmátrix forrásai közül a nem importáltak is (`Girdlestone`); a projekt saját táblái a `projekt_adat` soron |
| `licenc` | a forrásdokumentum szerinti licenc, nevével és verziójával; `tisztázatlan` vagy a README állítása zárójeles jelöléssel, ha a forrásból nem igazolt |
| `verzio_vagy_commit` | rögzített commit, tag, sha256 vagy letöltési dátum; „commit nincs rögzítve”, ha tényleg nincs |
| `forras_hely` | a licenc pontos helye: a forrás fájlja/sora, vagy a repó README-jének sora, amely a forrás szövegét idézi. `tisztazott` sornál kötelező |
| `kereskedelmi` | `igen` \| `nem` \| `feltetelesen` \| `tisztazatlan` |
| `share_alike` | `igen` \| `nem` \| `tisztazatlan` |
| `kotelezo_megjeloles` | a kötelező forrásmegjelölés **szó szerint**, ha a forrás megad ilyet; egyébként üres |
| `allapot` | `tisztazott` (a licenc a forrás saját dokumentumából, megadott helyen igazolt) \| `kozkincs` (F33 / DT-F33d; feltételei a 2. szabályban) \| `tisztazatlan` |
| `megjegyzes` | tudnivaló; `javaslat:` kezdetű mondat = eltérés vagy javasolt teendő (nem döntés) |
| `cimke` | zárt (F42 / DT-F42g): a generált nézetekben megjelenő rövid licenc-címke; **kötelező minden sorra**. Értékek: `közkincs` \| `CC0 1.0` \| `CC BY 4.0` \| `CC BY-SA 4.0` \| `© Mounce 1993` \| `minden jog fenntartva` \| `tisztázatlan`. Szabály: `allapot=tisztazatlan` sor címkéje `tisztázatlan`; `tisztazott` és `kozkincs` sor címkéje a `licenc` oszlop szerinti rövid név. A `minden jog fenntartva` a projekt saját adatáé és prózáé (F89 / DT131, DT116): a `projekt_adat` soré, valamint azoké a származtatott soroké, amelyeknek a saját része ez (`Karoli_Strong_parok`, `Karoli_Strong_szavak`, `karoli_variancia`, `Karoli_Strong_kivonat`, `LXX_versszintu_parok`, `Karoli_versmegfeleltetes`, `BDB_forditas`); a harmadik fél komponenseire a `licenc` oszlop és a komponens-sorok vonatkoznak. A korábbi `projekt-adat` címke megszűnt. Új típusú licencnél a címke-értékkészlet bővítése SEMA-változtatás. A tábla **utolsó** oszlopa. |

**Két bővítés a briefhez képest.** A `kereskedelmi` és a `share_alike` oszlop a
`tisztazatlan` értéket is felveszi: egy ismeretlen licencű forrásnál sem `igen`, sem `nem`
nem állítható (CLAUDE.md 3. szabály, a hiányt nem töltjük ki). A `feltetelesen` a
licenc-szövegen túli feltételt jelöl (pl. védjegy-szabály, UK Crown-jog).

**Szabályok.**

1. A `share_alike = igen` sorok (CC BY-SA: SDBH, SDGNT, UBS_DBH, UBS_DNTG,
   SDBH_SDGNT_segedtablak, tW_szocikkek, LSJ; hét sor, mind `tisztazott`; az LSJ: Perseus saját nyilatkozata, CC BY-SA 4.0, 2026.10.04) megjegyzése rögzíti: a belőlük
   származó réteg nem zárható el, a kiadásban külön jelölendő. A kereskedelmi használat
   itt `igen` (a CC BY-SA megengedi), de a ShareAlike a származékos munkára is kiterjed.
2. `tisztazott` csak akkor, ha a `forras_hely` a licenc szövegére vagy a forrás saját
   állítását szó szerint idéző repó-fájlra mutat. A szerző forrásoldalából (másodkézből)
   átvett állítás `tisztazatlan`, a README-állítással a `licenc` oszlopban.
   **F33 / DT-F33c pontosítás (felhasználói döntés, 2026.10.02):** a forrásrepó README-je akkor fogadható el,
   ha a JOGTULAJDONOS szó szerinti licencnyilatkozata a saját adatára, és megnevezi vagy egyértelműen
   lefedi az adott fájlt. Harmadik fél licencének továbbadása vagy összefoglalása nem bizonyíték.
   A `tisztazott` sor megjegyzése nem mondhat ellent az állapotnak.
   **`kozkincs` (F33 / DT-F33d, felhasználói döntés, 2026.10.02; ékezet nélkül):** csak akkor, ha (a) a mű kora miatt
   közkincs, (b) a használt digitális kiadás azonosítva van (forrás + commit/URL/sha256), és (c) a kiadásnak nincs saját
   licencigénye, vagy a kiadás készítője maga nyilvánítja közkincsnek (szó szerint idézve a `forras_hely`-ben). Ha (c)
   nem igazolt: `tisztazatlan`. A `kozkincs` sor `kereskedelmi`/`share_alike` értéke a megszokott értékkészletből való
   (a kor miatti közkincs mellett lehet külön feltétel, pl. UK Crown-jog: `feltetelesen`).
   **DT-F33e (felhasználói döntés, 2026.10.04), a (c) szűkítő kivétele:** a **Károli 1908-as szövegére** (`Karoli_1908`,
   `Karoli_KH`) a (c) feltétel nem követelmény: a szöveg a mű kora miatt közkincs, a magyar jogban evidens, kiadói
   nyilatkozat nincs, és nem is kérendő. A kivétel erre a műre szól, más sorra nem általánosítható.
   **DT-F33f (felhasználói döntés, 2026.10.04), második kivétel:** a **TBESH** sorra (a `Meaning` oszlop Online Bible-eredetű
   tartalmát is beleértve) a `tisztazott` állapothoz nem kell a jogtulajdonos (Larry Pierce / Online Bible) saját nyilatkozata:
   a "Please do not redistribute it yourself." és a "Permission should be gained from Online Bible" mondat kérés, nem
   licencfeltétel; a hatályos forrás az upstream README (CC BY 4.0). Más sorra nem általánosítható.
   **DT-F33g (felhasználói döntés, 2026.10.04), harmadik kivétel:** a **BDB** (1906), a **Thayer** (1886, 1889) és a
   **Nave_basokant** (Nave, 1897) sorra a `kozkincs` állapothoz a (c) feltétel nem követelmény: a mű kora miatt közkincs,
   kiadói nyilatkozat nélkül is. A kivétel a művekre szól, a digitális réteg külön feltételeit (formázás, lekaparás)
   nem igazolja; azokat a sorok megjegyzése `javaslat:` jelöléssel tartja nyilván. Más sorra nem általánosítható.
   **DT651 (felhasználói döntés, 2026.11.09: „(a) közkincs”), negyedik kivétel:** a **Karoli_KH_MEK** sorra (a MEK 00161 Károli-kiadása) a `kozkincs` állapothoz a (c) feltétel nem követelmény: a mű kora miatt közkincs, a katalóguscédula „Nem jogvédett”, és közkincs tartalomnál a szerzői jog az irányadó (DT-F176b). `kereskedelmi=igen`; a MEK-oldal copyright-szövegét (saját célú, nem kereskedelmi másolás) a sor `forras_hely` mezője szó szerint idézi, a forrásmegjelölés udvariasságból marad. Más sorra nem általánosítható.
3. A `projekt_adat` sor a repó saját adatáé és prózáé. **F89 / DT131 (felhasználói döntés, 2026.10.13; DT116):** a jogok forrása a jogtulajdonos döntése, a repó gyökerében lévő `LICENSE`-ban rögzítve (ez a sor `forras_hely`-e);
   minden jog fenntartva, `kereskedelmi=igen` (a jogtulajdonos maga használhatja; harmadik félnek a `LICENSE` nem ad jogot), `share_alike=nem`, `allapot=tisztazott`.
   A harmadik fél adatára a `LICENSE` nem terjed ki, az a saját sora szerint érvényes; a CC BY-SA és az MCGED eredetű rész nem kerülhet zárt csomagba. (A DT-F24 halasztása lezárva, a DT112 felülírva.)

**N9 (a licenc-besorolás kettős forrása): lezárva (F42 / DT-F42g, 2026-10-05).** A generátor (`eszkozok/lexikon_general.py`) a licenc-állapotot (`allapot`) és a megjelenő rövid címkét (`cimke`) ebből a táblából olvassa; a kódban nincs licenc-konstans, és nincs alapértelmezett érték.

- A generátor szótár- és adatkulcsai a `dataset` azonosítók (pl. `BDB`, `TBESG`, `Karoli_KH`, `LXX_OS`, `UBS_DNTG`, `projekt_adat`). **Ha egy kulcsnak nincs sora a táblában, vagy a sor `cimke` mezője üres, a generátor hibával áll meg** (`SystemExit`, a kulcs és a fájl megnevezésével).
- Leképezés: `tisztazott` és `kozkincs` állapotú sor: nincs tisztázatlan-jelölés; `tisztazatlan` állapotú sor: van jelölés (a generátor motívumonkénti összegző sora, `tisztázatlan licencű forrás érintett-e`, a `szocikkek` blokk szótárkulcsaira).
- A `cimke` csak a nézetek rövid címkéje; a kötelező forrásmegjelölések szó szerinti szövege a `kotelezo_megjeloles` mezőben áll (a Mounce- és LSJ-megjelölést a generátor ma is saját mondatként írja, az LSJ-mondat licencneve a táblából jön).
- A mai kód és tábla eltérései, amelyek a bevezetéskor megszűntek: az `UBS` kulcs (a táblában `UBS_DBH` és `UBS_DNTG`), a `projekt-adat` / `projekt_adat` névkülönbség, az LSJ címkéje (CC BY-SA 3.0 → 4.0, Perseus nyilatkozata szerint).
- A tábla és a generátor együttes helyességét a `python eszkozok/general.py --cel lexikon_regi --ellenoriz` futása mutatja (hiányzó sor = hiba; a régi generátor, F241.2).

### 2.20 `adat/karoli_strong/parok_<könyv>.tsv` és `szavak_<könyv>.tsv` — Károli–Strong párosítás könyvenként

**Állapot: javaslat (modell-kimenet), nem lekérdezés-eredmény.** Két modell (Sonnet a Code-ban, Gemini az
Actionsben) független párosítása ugyanazzal a prompttal (`f21p/prompt_v3.md`, befagyasztva); az
`eszkozok/karoli_strong/egyesit.py` determinisztikusan (API nélkül) állítja elő. A modell Strong-számot
nem ír: a `strong` a TAHOT-ból jön, a linkelt eredeti szó sorszáma alapján. Mivel nem `lekerdez.py`
eredmény, a két tábla **első sora egy `#`-kezdetű proveniencia-sor** (a `licencek.tsv` mintájára; az olvasók átugorják),
`scope=manual | forras=… | ts=…` alakban (1.5); a `ts` a C futásnapló utolsó időbélyege, tehát a bemenetekből származik, és az
újraépítés bájtra azonos marad. A tábla modell-kimenet, javaslat (CLAUDE.md 1. szabály: a `bizonyossag` nem „ellenőrizve”). A zárt licencű Károli–Strong
forrás adata nem része a tábláknak (l. `eszkozok/karoli_strong/zart_osszevet.py`: csak helyi, összesített
összevetés). Az első hat könyvből két modellel az 1Móz (`parok_1Moz.tsv`, `szavak_1Moz.tsv`), a 2Móz (`parok_2Moz.tsv`, `szavak_2Moz.tsv`; a 2Móz 35:36–36:37 versei a versbeosztás-detektor megfeleltetésével, a `2Móz_javito` javító menetből, l. `naplok/F22_2Moz_jelentes.md` 5.1, 5.5). Az `er` sorok `vers` oszlopa a **Károli-kulcs**: a megfeleltetett eredeti vers tokenjei (pl. a `2Móz 35:36` `er` sorai az F22 idején a TAHOT 36:1 szavai voltak; az F85.6 óta ezek a `TAHOT_kivonat.tsv` `2Móz 35:36` kulcsán állnak); a megfeleltetés nélküli eredeti vers a saját kulcsán, ha az foglalt, `+1000`-es verssorszámú azonosítón szerepel (nem igehely; a jelenlegi 2Móz–4Móz listában ilyen nincs: a 4Móz 30:1 a kézi 1:2 beolvasztásba kerül), `kezi` állapotban. **Az F85.6 (a `TAHOT_kivonat.tsv` versszintű átkulcsolása) és az F85.8 óta** a TAHOT-kulcs maga Károli-kulcs, az `f22/versmegfeleltetes.tsv` ÓSZ-sora és a kézi tábla adatsora kivezetve (az alábbi felsorolás az F22-beli előállítás állapotát írja le; `naplok/F85_jelentes.md`). A megfeleltetés a `f22/versmegfeleltetes.tsv` jóváhagyott könyveire érvényes volt (`tokenek.VERSBEOSZTAS_JOVAHAGYOTT`: 2Móz, 3Móz, 4Móz, 5Móz, Józs, Zsolt, Ézs, Jer, 1Krón, 2Krón, Ezsd, Ez, Péld, Bír, Jób, Eszt, 2Sám, 1Sám, 1Kir, Neh, 2Kir, Dán, Ruth, Jón, Náh, Préd, Abd, Zak, Hós, Mal, Hag, Sof, Hab, Mik, Ámós, Jóel, Én, Sir; a 3Mózesnek, az 5Mózesnek, a Józsuénak, a Zsoltároknak, a Jeremiásnak, az 1Krónikának, a 2Krónikának, az Ezsdrásnak, az Ezékielnek, a Bíráknak, az Eszternek, a 2Sámuelnek, az 1Sámuelnek, az 1Királyoknak, a Nehémiásnak, a 2Királyoknak, a Dánielnek, a Ruthnak, a Jónásnak, a Náhumnak, a Prédikátornak (a Préd 2:26 jóváhagyott beolvasztása az `f22/versosszevonas.tsv`-ben áll), az Abdiásnak, a Zakariásnak, a Hóseásnak (a Hós 1:11 és 11:11 jóváhagyott beolvasztása az `f22/versosszevonas.tsv`-ben áll) és a Mal, Hag, Sof, Hab, Mik, Ámós, Jóel, Én és Sir könyvnek (a felhasználó közvetlen ellenőrzése, 2026.10.11) a listában nincs sora; a 4Mózesnél csak a 30. fejezet sorai; az Ézsaiásnál a detektor 9. és 64. fejezeti hibáját a `f22/versmegfeleltetes_kezi.tsv` kézi megfeleltetése javítja, a Példabeszédeknél ugyanez a 12. fejezet eltolását (Károli 12:n → TAHOT 12:(n+1)), a Jóbnál a 17. és a 37. fejezetét (Károli n → TAHOT n+1) és a 40. fejezetét (Károli 40:n → TAHOT 40:(n+5), #83); a kézi táblát a detektor regenerálása nem írja felül, jóváhagyás: `naplok/F22_versbeosztas_jovahagyas.md`). **Kézi 1:2 beolvasztás** (`f22/versosszevonas.tsv`; az F85.10 óta a beolvasztott vers tokenjei a közös Károli-kulcson állnak, a fájl `er_tol`–`er_ig` oszlopa jelöli a helyüket): a Károli-vers egy szakasza és az eredeti vers tokenjei `kezi` (nincs link, nem `betoldas`); az eredeti vers `er` sorai a Károli-vers saját eredeti szavai után folytatott sorszámmal szerepelnek (4Móz 29:39 hu 25–38, er 31–43 = TAHOT 4Móz 30:1; 2:1 irányban ugyanígy: Ézs 9:20 hu 15–34 = TAHOT Ézs 9:20, Ézs 64:1 hu 12–31 = TAHOT Ézs 64:2, Péld 11:31 hu 15–30 = TAHOT Péld 12:1, Jób 16:22 hu 14–21 = TAHOT Jób 17:1, Jób 36:33 hu 13–21 = TAHOT Jób 37:1). **Csak-Sonnet könyv** (3Móz, 4Móz, 5Móz, Józs, Zsolt, Ézs, Jer, 1Krón, 2Krón, Ezsd, Ez, Péld, Bír, Jób, Eszt, 2Sám, 1Sám, 1Kir, Neh, 2Kir, Dán, Ruth, Jón, Náh, Préd, Abd, Zak, Hós, Mal, Hag, Sof, Hab, Mik, Ámós, Jóel, Én és Sir, `parok_3Moz.tsv`, `szavak_3Moz.tsv`, `parok_4Moz.tsv`, `szavak_4Moz.tsv`, `parok_5Moz.tsv`, `szavak_5Moz.tsv`, `parok_Jozs.tsv`, `szavak_Jozs.tsv`, `parok_Zsolt.tsv`, `szavak_Zsolt.tsv`, `parok_Ezs.tsv`, `szavak_Ezs.tsv`, `parok_Jer.tsv`, `szavak_Jer.tsv`, `parok_1Kron.tsv`, `szavak_1Kron.tsv`, `parok_2Kron.tsv`, `szavak_2Kron.tsv`, `parok_Ezsd.tsv`, `szavak_Ezsd.tsv`, `parok_Ez.tsv`, `szavak_Ez.tsv`, `parok_Peld.tsv`, `szavak_Peld.tsv`, `parok_Bir.tsv`, `szavak_Bir.tsv`, `parok_Job.tsv`, `szavak_Job.tsv`, `parok_Eszt.tsv`, `szavak_Eszt.tsv`, `parok_2Sam.tsv`, `szavak_2Sam.tsv`, `parok_1Sam.tsv`, `szavak_1Sam.tsv`, `parok_1Kir.tsv`, `szavak_1Kir.tsv`, `parok_Neh.tsv`, `szavak_Neh.tsv`, `parok_2Kir.tsv`, `szavak_2Kir.tsv`, `parok_Dan.tsv`, `szavak_Dan.tsv`, `parok_Ruth.tsv`, `szavak_Ruth.tsv`, `parok_Jon.tsv`, `szavak_Jon.tsv`, `parok_Nah.tsv`, `szavak_Nah.tsv`, `parok_Pred.tsv`, `szavak_Pred.tsv`, `parok_Abd.tsv`, `szavak_Abd.tsv`, `parok_Zak.tsv`, `szavak_Zak.tsv`, `parok_Hos.tsv`, `szavak_Hos.tsv`, `parok_Mal.tsv`, `szavak_Mal.tsv`, `parok_Hag.tsv`, `szavak_Hag.tsv`, `parok_Sof.tsv`, `szavak_Sof.tsv`, `parok_Hab.tsv`, `szavak_Hab.tsv`, `parok_Mik.tsv`, `szavak_Mik.tsv`, `parok_Amos.tsv`, `szavak_Amos.tsv`, `parok_Joel.tsv`, `szavak_Joel.tsv`, `parok_En.tsv`, `szavak_En.tsv`, `parok_Sir.tsv`, `szavak_Sir.tsv`, l. `naplok/F22_5Moz_jelentes.md`, `naplok/F22_Jozs_jelentes.md`, `naplok/F22_Zsolt_jelentes.md`, `naplok/F22_Ezs_jelentes.md`, `naplok/F22_Jer_jelentes.md`, `naplok/F22_1Kron_jelentes.md`, `naplok/F22_2Kron_jelentes.md`, `naplok/F22_Ezsd_jelentes.md`, `naplok/F22_Ez_jelentes.md`, `naplok/F22_Peld_jelentes.md`, `naplok/F22_Bir_jelentes.md`, `naplok/F22_Job_jelentes.md`, `naplok/F22_Eszt_jelentes.md`, `naplok/F22_2Sam_jelentes.md`, `naplok/F22_1Sam_jelentes.md`, `naplok/F22_1Kir_jelentes.md`, `naplok/F22_Neh_jelentes.md`, `naplok/F22_2Kir_jelentes.md`, `naplok/F22_Dan_jelentes.md`, `naplok/F22_Ruth_jelentes.md`, `naplok/F22_Jon_jelentes.md`, `naplok/F22_Nah_jelentes.md`, `naplok/F22_Pred_jelentes.md`, `naplok/F22_Abd_jelentes.md`, `naplok/F22_Zak_jelentes.md`, `naplok/F22_Hos_jelentes.md`, `naplok/F22_Mal_jelentes.md`, `naplok/F22_Hag_jelentes.md`, `naplok/F22_Sof_jelentes.md`, `naplok/F22_Hab_jelentes.md`, `naplok/F22_Mik_jelentes.md`, `naplok/F22_Amos_jelentes.md`, `naplok/F22_Joel_jelentes.md`, `naplok/F22_En_jelentes.md`, `naplok/F22_Sir_jelentes.md`, `naplok/F22_Filem_jelentes.md`, `naplok/F22_2Jan_jelentes.md`, `naplok/F22_3Jan_jelentes.md`, `naplok/F22_Jud_jelentes.md`, `naplok/F22_USZ_proba_jelentes.md`, `naplok/F22_Tit_jelentes.md`, `naplok/F22_2Thessz_jelentes.md`, `naplok/F22_2Pet_jelentes.md`, `naplok/F22_2Tim_jelentes.md`, `naplok/F22_1Thessz_jelentes.md`, `naplok/F22_Kol_jelentes.md`, `naplok/F22_Fil_jelentes.md`, `naplok/F22_1Pet_jelentes.md`, `naplok/F22_1Jan_jelentes.md`, `naplok/F22_Jak_jelentes.md`, `naplok/F22_1Tim_jelentes.md`, `naplok/F22_USZ_A_jelentes.md`, `naplok/F22_Gal_jelentes.md`, `naplok/F22_Ef_jelentes.md`, `naplok/F22_Zsid_jelentes.md`, `naplok/F22_USZ_B_jelentes.md`; az Ézs, a Jer, az 1Krón, a 2Krón, az Ezsd, az Ez, a Péld, a Bír, a Jób, az Eszt, a 2Sám, az 1Sám, az 1Kir, a Neh, a 2Kir, a Dán, a Ruth, a Jón, a Náh, a Préd, az Abd, a Zak, a Hós, a Mal, a Hag, a Sof, a Hab, a Mik, az Ámós, a Jóel, az Én és a Sir a Message Batches API-n, DT73 (a); DT-F22c: a C kimarad): nincs C-fájl, ezért minden link és szó `alacsony`, `forras: S` (a végleges kapuhibás és a kézi beolvasztott versek szavai `kezi`, pl. 1Krón 19:2, 2Sám 23:16, Ézs 9:20, 64:1, Péld 11:31, Jób 16:22, 36:33; egy modell, nincs egyezés; a `magas` jelölés nincs), a proveniencia-sor `ts=manual` (nincs C futásnapló), az `f22_elemzes.py` „gyanús fejezetek” sora minden fejezetet jelez (nem eltolódás-jel); a többi könyv ugyanezzel a
sémával, a könyv-paraméter cseréjével. A fájlnév a magyar könyvrövidítés ékezet nélküli alakja.

**ÚSZ-könyvek (F22 22.8, 2026.10.12: Filem, 2Ján, 3Ján, Júd; 22.9 A csomag: Tit, 2Thessz, 2Pét, 2Tim, 1Thessz, Kol, Fil, 1Pét, 1Ján, Jak, 1Tim; 22.9 B csomag: Gal, Ef, Zsid, 2Kor; 22.9 C csomag: Róm, 1Kor, Jel; az evangéliumok és az ApCsel keretéből, DT434/j: Mt, Mk, Luk, Ján, ApCsel; a Ján 1:38–51 és az ApCsel 13:32–33, 24:2–3 tokenszintű vershatár-eltérése miatt `kezi`, N-F22e).** Ugyanez a séma; az `er` oldal forrása a `TAGNT_kivonat.tsv` (a `TAHOT` helyett mindenütt, ahol az alábbi táblázatok a TAHOT-ot nevezik: `er_szo`, `strong`, G-számok), a proveniencia-sor a TAGNT-t nevezi meg. A TR-ben nem szereplő eredeti szó (`Kritikai kiadás` mezőjében nincs `TR`, `TR»N`, `TR«N`) a bemenetben `[nem TR]` jelölést kap, és a `prompt_v3` K szabálya szerint `forditatlan`; ahol azonban a TR más alakot olvas, és annak nincs sora a kivonatban, a modell a `[nem TR]` sorhoz köti a Károli szavát (`parositva`, a `strong` a kritikai szöveg alakjáé; az A csomagban 27/375, l. `naplok/F22_USZ_A_jelentes.md` 4.). Ezeket a tokeneket a link megtartásával (D45, (a) változat) az **adatszintű jelölőtábla** sorolja fel: `adat/karoli_strong/nem_tr_parositott.tsv` (generált, `eszkozok/karoli_strong/nem_tr_lista.py`; oszlopok: `vers`, `er_sorszam`, `er_szo`, `strong`, `kritikai_kiadas` (a TAGNT mezője), `allapot`, `hu_sorszam` (a partnerek, vesszővel), `hu_szo`; kulcs: `vers` + `er_sorszam`). A tábla minden ÚSZ-könyv egyesítése után újraépül (`--ellenoriz`: egyezik-e). Aki a `strong` oszlopot TR-hű adatként használja, ezeket a sorokat kizárja vagy külön kezeli. Eredeti vers nélküli Károli-vers (3Ján 1:15, Fil 1:16, Fil 1:17; N-F22c; a Fil 1:16–17 külön: N-F22d), valamint a `f22/kezi_versek_<könyv>.tsv`-ben felsorolt vers (a nyers TAGNT `[..]`/`{..}` sorai a kivonatból kimaradtak, a görög szöveg részleges lehet; N-F22c): minden Károli-tokenje `fuggoben`, link nélkül, és az átnézési sorba kerül.

Olvasás/írás: `split('	')` / `'	'.join()` (a `csv` modul tilos, l. CLAUDE.md). Az igehely kanonikus magyar alak.

**`parok_<könyv>.tsv`** — linkenként egy sor (a Károli-token és az eredeti token párja):

| Mező | Tartalom |
|---|---|
| `vers` | `IGEHELY` (1.1), pl. `1Móz 1:1` |
| `hu_sorszam`, `hu_szo` | a Károli-token sorszáma (1-től) és szövege (`tokenek.tokenizal`, a `Karoli_1908.tsv` versszövegéből) |
| `er_sorszam`, `er_szo` | az eredeti token sorszáma és ragozott alakja a `TAHOT_kivonat.tsv`-ből (soronkénti sorrend a versen belül) |
| `strong` | a TAHOT `Strong-szám` mezője (pl. `H7225`; `H9001`–`H9049` a TAHOT morféma-kódjai) — a szkript veszi, modell nem írja |
| `bizonyossag` | `magas` (mindkét modell ugyanazt a linket adta) \| `alacsony` (a két modell eltér, vagy csak az egyik ment át a kapun; a Sonnet változata kerül a táblába) \| `kezi` (mindkét modell kapuhibás; ilyen versnek nincs sora ebben a táblában, a vers az átnézési sorba kerül). **Belső szűrő, nem minősítés** (DT858, DT860): a két modell egyezése csak belső szabályként él (pl. a `szó-szintű-gépi` azonosítás csak `magas` párral, 2.2); nyilvános szövegbe (nyílt csomag, kódkönyv, közlemény, olvasó) a neve és a leírása nem kerül, és a nyilvános „bizonyosság” szó csak a mért pontosságot jelenti (a #172 mérése könyvcsoportonként, `f172/meres_eredmeny.tsv`, `f172/reteg_osszevont.tsv`) |
| `forras` | `S+C` (egyezés) \| `S` (csak Sonnet) \| `C` (csak C) |

**`szavak_<könyv>.tsv`** — tokenenként egy sor; minden Károli-token és minden eredeti token **pontosan egyszer**:

| Mező | Tartalom |
|---|---|
| `vers`, `oldal`, `sorszam`, `szo` | az igehely; `hu` (Károli) vagy `er` (eredeti); a token sorszáma és szövege |
| `allapot` | `parositva` \| `betoldas` (Károli-token, amelynek nincs eredeti párja) \| `forditatlan` (eredeti token, amelyet Károli nem fordított) \| `fuggoben` (csak `kezi` versnél) |
| `partner_sorszam` | a párok sorszámai vesszővel (`hu` sorban az eredeti, `er` sorban a Károli sorszámok) |
| `strong` | `er`: a token TAHOT-Strongja; `hu`: a partnerek TAHOT-Strongjai `+`-szal fűzve (üres, ha nincs partner) |
| `bizonyossag`, `forras` | mint a `parok` táblában; token-szinten `magas`, ha a két modell ugyanazt a partnerhalmazt (vagy ugyanazt a betoldás/fordítatlan döntést) adta |

**Kézi javítás (F241-KI23.26).** Egy vers téves vagy hiányzó párja a `f22/valaszok/sonnet/<könyv>_javito.jsonl` javító fájlban javul (a `modell` mezője kimondja, hogy kézi), és az újraépítés veszi át; a kész táblába közvetlenül írni tilos.

**Gépi ellenőrzés** (`egyesit.py --ellenoriz`): minden token pontosan egyszer szerepel a `szavak` táblában; a
`strong` minden értéke a TAHOT-ból levezethető; a `parok` és `szavak` szó-alakjai a forrásból. **Átnézési sor:**
`naplok/F22_<könyv>_atnezes.tsv` (a `kezi` versek, linkek nélkül). A tábla `egyesit.py`-val újraépíthető, a két
modell nyers válaszaiból (`f22/valaszok/sonnet/`, `f22/valaszok/c/`), API-hívás nélkül, bájtra azonosan.

### 2.21 `dontes_hatas.tsv` — döntések átvezetésének nyilvántartása (F51, FELADATOK #51, DT-F51-5)

Egy sor = egy döntés egy érintett fájlban: az a mintapár, amely a fájlban a **döntés előtti** állapotot
jelzi. A tábla a CI E25 szabályának (l. `eszkozok/ellenorzes/szabalyok.py`) egyetlen bemenete; csak azt
fogja meg, amit előre leírtunk. A táblában nem szereplő, fogalmi ellentmondásokat a `/konzisztencia`
ügynök (`.claude/commands/konzisztencia.md`) keresi.

Kulcs: `dontes_forras` + `erintett_fajl` + `tilos_minta`. **A fájl a kulcs része**, mert a D-számok
fájlonként újraindulnak, és ütköznek (pl. D34: `F26_EGYFORRAS_NAPLO_BRIEF.md` kontra
`F05_SZOTAR_BRIEF.md`, l. `naplok/KONZISZTENCIA_naplo.md`). Fejlécsorok `#`-tel; olvasás
`split('\t')`, írás `'\t'.join()` (a `csv` modul tilos, l. CLAUDE.md).

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `dontes_forras` | `fájl#azonosító` | ✔ | a döntést rögzítő repó-relatív fájl és azonosító, pl. `F26_EGYFORRAS_NAPLO_BRIEF.md#D34`. A fájlnak léteznie kell, és az azonosítónak szó szerint (`\bD34\b`) szerepelnie kell benne |
| `datum` | `ÉÉÉÉ-HH-NN` | ✔ | a döntés napja; a 14 napos állás-határ (E25 (b)) ettől számít |
| `erintett_fajl` | repó-relatív út | ✔ | az a fájl, amelynek a döntést tükröznie kell; léteznie kell |
| `tilos_minta` | regex (Python `re`) | ✔ | a döntés előtti állapot; sorokra illesztve (`re.search`), tabot nem tartalmazhat |
| `atmeneti_jeloles` | regex | | ha a fájlban bárhol megvan, a `tilos_minta` találat csak `JELENTES` (jogos átmeneti állapot), nem `FIGYELMEZTETES` |
| `tovabbvivo_feladat` | egész szám | | a `FELADATOK.md` száma, amely a döntést átvezeti; üres, ha nincs. Az állapotát az `F<nn>_*_BRIEF.md` fejlécének `feladat:`/`allapot:` mezője adja |
| `megjegyzes` | szabad szöveg | | indok, a sor származása |

**E25 (CI, `szabalyok.py`):** (a) `tilos_minta` találat az `erintett_fajl`-ban `atmeneti_jeloles` nélkül →
FIGYELMEZTETES (jelöléssel: JELENTES); (b) a `tovabbvivo_feladat` állapota `nem_indult` / `brief_kell`, és a
`datum` óta több mint 14 nap telt el → FIGYELMEZTETES; (c) a `dontes_forras` fájlja vagy azonosítója, az
`erintett_fajl` vagy egy `tilos_minta` / `atmeneti_jeloles` regex hibás vagy nem létezik → **HIBA** (a tábla
nem avulhat el csendben). Csak az (c) HIBA (DT-F51-4).

**Felvételi szabály:** csak olyan döntésre kerül sor, amelynek a régi állapota **regexszel egyértelműen**
felismerhető. Ami nem az, azt az ügynök jelenti (nem a tábla dolga). Egy sor kézzel kerül be, a döntés
rögzítésével egy menetben; a szabály nem javít, nem ír vissza.

---

### 2.22 `morf_kulcs_heber.tsv` és `morf_nyelv_aramai.tsv` — héber morfológiai jelkulcs (F58, FELADATOK #58, DT35)

A `konkordancia/Macula_heber_*.tsv` `morf` oszlopának kódjait (OSHB-kódolás, nyelvjelölő nélkül) oldja fel magyarra.
**Forrás és licenc:** `adat/kulso/oshb_HebrewMorphologyCodes.html` (openscriptures/morphhb@3d15126fb1ef74867fc1434be1942e837932691f,
`parsing/HebrewMorphologyCodes.html`), **CC BY 4.0**; a szó szerinti nyilatkozat és a kötelező megjelölés:
`adat/kulso/morf_kulcs_LICENC.txt` és `adat/licencek.tsv` (`morf_kulcs_heber`, `morf_nyelv_aramai` sor). Az ETCBC `Morphology.lexicon` (CC BY-NC) nem forrás.
Mindkét tábla **generált** (`eszkozok/morf_kulcs_import.py`, `eszkozok/morf_nyelv_kivonat.py`), kézzel nem szerkeszthető. Olvasás `split('\t')`; fejlécsorok `#`-tel.

**`morf_kulcs_heber.tsv`** — kulcs: (`pozicio`, `nyelv`, `kod`).

| Mező | Tartalom |
|---|---|
| `pozicio` | `szofaj` · `szerkezet` (a szófaj pozícióinak sorrendje, a forrás szófaj-táblázatából: `jelentes_forras` = pl. `type > gender > number > state`) · `igetorzs` · `igetipus` · `tipus_A/N/P/R/S/T` (a szófaj típusa) · `szemely` · `nem` · `szam` · `allapot` · `nyelv_jel` (a forrás `H`/`A` jele) · `helykitolto` (az `x`) |
| `nyelv` | `H` (csak héber), `A` (csak arámi), `*` (mindkettő). Csak az `igetorzs` nyelvfüggő: a törzsbetűk jelentése héberben és arámiban más |
| `kod` | a jel (egy karakter; a `szerkezet` sorban a szófaj betűje) |
| `jelentes_forras` | a forrás saját megnevezése, szó szerint (angol) |
| `jelentes_hu` | a `jelentes_forras` fordítása a projekt szóhasználatával; **magyarázat nincs benne** |
| `forras` | a forrás pontos azonosítója (repó@commit, fájl, licenc) |
| `proveniencia` | `scope=… | forras=… | ts=…` (CLAUDE.md 1. szabály) |

Szabályok: (1) a feloldó (`eszkozok/morf_feloldas.py`) kizárólag ebből a táblából dolgozik; (2) a Macula-kód nyelvjelölőt **nem** hordoz, ezért
a szó nyelvét a `morf_nyelv_aramai.tsv` adja; nyelv nélkül az `igetorzs` kétértelmű vagy nyelvfüggő, és a kimenet ezt jelzi; (3) az `allapot` (feloldás eredménye) értékei: `teljes` · `helykitoltovel` · `ketertelmu` (nyelv nélkül több olvasat; a `ketertelmu` jelző mező is megmarad; arámi nyelv-kivonattal hívva egyértelmű, tehát `teljes`) · `reszleges` · `ismeretlen`; sorrend: hiányzó jel → `reszleges`, helykitöltő → `helykitoltovel`, kétértelmű jelző → `ketertelmu`, egyébként `teljes` (DT36); (3b) az `x` a forrás
szerinti helykitöltő („ismeretlen vagy szükségtelen érték”), a feloldás állapota ilyenkor `helykitoltovel`, nem `teljes`; (4) a forrás a nemet
`common (verb)` / `both (noun)` megnevezéssel adja, a magyar oszlop ezt szó szerint tükrözi akkor is, ha a névmásnál zavaró (`Pdxcp`).

**`morf_nyelv_aramai.tsv`** — kulcs: `xml_id` (a Macula-szó azonosítója, `Macula_heber_*.tsv` `xml_id`). Oszlopok: `xml_id`, `ref`, `morf`, `nyelv` (mindig `A`).
Csak az arámi szavak szerepelnek (7 549 morféma, a `w@lang="A"` a Macula lowfat XML-ben); ami nincs a táblában, az a Macula szerint héber (`lang="H"`, 468 362 szó).
Forrás: Macula Hebrew @47db250b, CC BY 4.0 (Biblica, Inc). A `morf` oszlop minden sorban egyezik a `Macula_heber_*.tsv` értékével (0 eltérés).

### 2.23 `bdb_igehely_javitas.tsv` — a BDB-hivatkozások fejezetszám-javítótáblája (F56, FELADATOK #56, DT-F38i (c))

A `konkordancia/BDB_teljes_unabridged.tsv` néhány hivatkozásának fejezetszáma az adott könyvben nem létezik (pl. `Eccl 17:10`, a Prédikátor 12 fejezetes).
A 7 igazolt javítás 2026-12-22 óta (F241-BDB1) az adatban áll (2.30, a TSV és a magyar szöveg); itt csak a 86 `jelolt_marad` sor maradt: jelölt, nem javítás.
**Generált** (`python eszkozok/bdb_adatblokk.py --javitas-epit`), kézzel nem szerkeszthető; olvasás `split('\t')`, fejlécsor előtt `#`-sor. A tábla **javaslat-szintű**
(gépi, a TAHOT/Károli–Strong adatából levezetett), a felhasználó az F56 M3 megállásán a fenti szabályt jóváhagyta.

| Mező | Tartalom |
|---|---|
| `strong` | a BDB-szócikk `Strong_padded` kulcsa (pl. `H7223`, homográfnál `H0090a`) |
| `forras_hivatkozas` | a hivatkozás a forrásban, betűre (a forrás könyvrövidítésével), pl. `Eccl 17:10` |
| `javitott_hivatkozas` | a javított igehely Károli-rövidítéssel (`Préd 7:10`); üres, ha `allapot=jelolt_marad` |
| `allapot` | `javitva` (pontosan egy jelölt, és nincs könyvnév-hiba gyanú) · `jelolt_marad` (nulla vagy több jelölt, vagy könyvnév-hiba gyanú; a forrás alakja marad) |
| `indok` | az algoritmus eredménye szavakkal: a jelölt(ek), illetve hogy nincs jelölt; ha ugyanaz a `fejezet:vers` másik könyvben is tartalmazza a Strong-számot, `FIGYELEM:` megjegyzés (a hiba könyvfeloldási hiba is lehet) |
| `proveniencia` | `scope=… | forras=… | ts=…` (1.5; CLAUDE.md 1. szabály) |

**Algoritmus** (brief M2): minden olyan `Könyv fej:vers` hivatkozásra a szócikkben, amelynek fejezetszáma a könyvben nem létezik (`forditas_kapuk.FEJEZETSZAM`, az ÓSZ-ben a Károli- és az MT-szám nagyobbika),
(1) a szócikk Strong-számának előfordulásai az adott könyvben (`TAHOT_kivonat.tsv` ∪ `adat/karoli_strong/parok_*.tsv`; a TAHOT ismert hiányai miatt mindkettő; a homográf-betű nem számít; az önálló és a nyelvtani előtag-alak egy szónak számít, pl. H4480 `min` = H9006 `mi-`, a pár forrása az `adat/grammatikai_strongok.tsv` `PREFIXÁLT változata (H9xxx` megjegyzése);
(2) jelöltek: a hibás fejezetszámból **egy számjegy elhagyásával, betoldásával vagy cseréjével** előálló, a könyvben létező fejezetszám, amelynek **ugyanazon a versszámú versén** a Strong-szám előfordul;
(3) **pontosan egy jelölt** → `javitva`; nulla vagy több → `jelolt_marad`. Találgatás nincs.
**Könyvnév-hiba gyanú (DT46, felhasználói döntés 2026-10-06):** ha a hibás `fejezet:vers` *más könyvben is létezik, és ott a Strong-szám szerepel*, a sor `jelolt_marad` akkor is, ha egyetlen jelölt van (a hiba könyvfeloldási hiba is lehet; a javítás fordítási szöveget érintene), az `indok` `FIGYELEM:` jelzést kap. Ezért `javitva` sor soha nem FIGYELEM-es. **Nyelvtani és gyakori Strong (DT48):** az egyetlen jelölt sem `javitva`, ha a Strong-szám az `adat/grammatikai_strongok.tsv`-ben szerepel (pl. H4480, H9009; felhasználói döntés 2026-10-06), vagy (a végrehajtó kiegészítése, a felhasználó 2026-10-06-án jóváhagyta, DT48: biztonsági háló, nem kalibrált határ; ha valaha egy sort érint, a sor kézi átnézésre kerül; ma egy sort sem érint) 1000-nél több különböző versben fordul elő (a nyelvtani előtag-párral együtt számolva; a talált egy jelölt ekkor nem bizonyít; a megmaradt `javitva` sorok legnagyobbika 358 vers). Ilyenkor az `indok` ezt nevezi. Állapot: 93 sor, 7 `javitva`, 86 `jelolt_marad` (ebből 61 FIGYELEM-es; a H4480 `1Ki 32:47` sora az előtag-pár révén lett az, mert az 5Móz 32:47 a H9006-tal szerepel). Csak a könyvnévvel jelölt hivatkozások vizsgáltak (a lánc második tagja, `Isa 40:1; 41:2`, könyvnév nélkül nem).
Kulcs: `strong` + `forras_hivatkozas`. Teszteset: `H7223`, `Eccl 17:10` → `Préd 7:10`.
**Átvezetés a fordításba (M5, `eszkozok/bdb_atvezet_m5.py`):** a `javitva` hivatkozás a `forditasok.tsv` BDB-sorainak `forditas_hu` mezőjében `Y [BDB: X]` alakot kap (Y a helyes, X a forrásbeli hivatkozás, Károli-rövidítéssel); más mező nem változik (a `forras_hash` a forrásé, ezért érintetlen). A kapuk ezt kezelik: a 13. (fejezetszám) az `[BDB: …]` tartalmát nem jelzi, a többi a `Y [BDB: X]` → `X` visszaállított szöveget látja (`forditas_kapuk.bdb_jeloles_vissza`). Az 1–5. adag fordításaiban 4 a 7 `javitva` sorból fordul elő (H5002, H5046, H4427, H7223); H0479, H2597 és H5377 a 9–11. adagba esik, ott az adatblokk 6. szakasza viszi át a #38 menetében. A H4480 és a H9009 sora a DT48 miatt `jelolt_marad`, a két fordításmező a `bdb_atvezet_m5.py --visszaallit` móddal `Y [BDB: X]` → `X` alakra állt vissza.

### 2.24 `karoli_variancia.tsv` — Károli-variancia és soronkénti megerősítés (F65, FELADATOK #65, DT-M2, DT104)

**Generált** (`python eszkozok/karoli_ellenorzes.py --variancia adat/karoli_variancia.tsv`), kézzel nem szerkeszthető; olvasás `split('\t')`, a `csv` modul tilos. A fájl első sora `# proveniencia: …` (fájlszintű); a `megerosites` sorok és az aggregátum-sorok saját `proveniencia` oszlopot is hordoznak.

Forrás a `parok_<könyv>.tsv`, tehát **modell-kimenet, javaslat** (a `bizonyossag` nem „ellenőrizve”). Hatókör: azok a könyvek, amelyekben van `magas` pár (ma 1Móz, 2Móz; az `alacsony` pár is szerepel, a `bizonyossag` oszlopban jelölve — a csak-`alacsony` könyvek varianciája ~190 ezer sor lenne, ezért nem kerül be, a `variancia()` függvény `konyvek=` paraméterével előállítható).

| Oszlop | Jelentés |
|---|---|
| `tipus` | `strong_szoalak` (Strong → Károli-szóalakok) \| `szoalak_strong` (szóalak → Strongok) \| `megerosites` (egy régi sor megerősítése) |
| `konyv` | a `parok_<könyv>` könyve (az igehely rövidítése) |
| `kulcs` | az aggregátumnál a Strong (vagy a szóalak); a `megerosites` sornál a régi sor Strongja(i) |
| `ertek` | az aggregátumnál a szóalak (vagy a Strong); a `megerosites` sornál a `karoli_szo` szavaihoz tartozó gépi Strongok |
| `darab` | előfordulások száma (csak aggregátum) |
| `bizonyossag` | `magas` \| `alacsony` (a pár; a `megerosites` sor csak `magas` lehet) |
| `id`, `igehely`, `karoli_szo` | csak `megerosites`: az `elofordulasok.tsv` sor kulcsa és a régi `karoli_szo` |
| `reszleges` | csak `megerosites`: `igen`, ha a `karoli_szo` több szavas és a névelőn (`a`, `az`) és az `és`-en kívül nem minden szava illeszkedett a sor Strongjaihoz (laza illesztés, DT104 (1); a szűrés csak lista-szűrés, az ítéletet nem érinti, DT105 (2)); egyébként `nem` |
| `nincs_gepi_par` | csak `megerosites`: a `karoli_szo` azon szavai, amelyeknek a versben nincs gépi párja (valódi hézag), vesszővel; a névelő (`a`, `az`) és az `és` ki van szűrve |
| `mas_strong` | csak `megerosites`: a `karoli_szo` azon szavai, amelyek a versben más Stronghoz illeszkednek, `szó:Strong` alakban (több Strong `+`-szal), vesszővel; a névelő és az `és` ki van szűrve |
| `proveniencia` | `scope=… \| forras=… \| ts=…` (kötelező, nem üres) |

A `megerosites` sor a `szó-szintű-gépi` állítás (1.7) saját bizonyítéka: megléte a feltétele annak, hogy az `elofordulasok.tsv`/`jeloltek.tsv` sor `azonositas_modja`-ja `szó-szintű-gépi` lehet. A sor akkor is újraáll, ha a mód már átállt (a generálás idempotens).

### 2.25 `bdb_karoli.tsv` — a kész BDB-szócikkek Károli-adata (F80, FELADATOK #80, DT117)

A #38 BDB-fordítása a Károli–Strong párosítás hiányos állapotában készült (a fordítót tápláló adatblokk Károli-szakasza csak az 1–5Móz és a Józs párjaiból élt, a többinél `[NINCS KÁROLI-ALAK]` állt vagy adatblokk még nem volt). A fordítás szövege nem változik (DT56); ez a tábla az **adatot** pótolja: minden kész (`forditasok.tsv`: `szotar=BDB`, `jelentes_szam=teljes`, `mezo=forditas_hu`) szócikkhez a **teljes ÓSZ** párosításból (`adat/karoli_strong/parok_*.tsv`, 2.20) a Károli-szóalakokat előfordulás-számmal és bizonyossággal, valamint példaverseket. A `forditasok.tsv` bájtra változatlan marad (a pótlás külön tábla; a #38 és az `emeles.py` írását nem érinti).

**Generált** (`python eszkozok/bdb_adatblokk.py --karoli-epit [--ts …]`), kézzel nem szerkeszthető; a kész szócikkek halmaza a `forditasok.tsv`-ből, az adat a `parok_*.tsv` és a `TAHOT_kivonat.tsv`-ből jön, ugyanaz a logika, mint az adatblokk 1. és 2. szakaszáé (`karoli_alakok`). A fájl első sora `# GENERÁLT: …` fájlszintű proveniencia (az olvasók átugorják), második a fejléc. Olvasás `split('\t')`, írás `'\t'.join()` (a `csv` modul tilos, CLAUDE.md). Újrafuttatható (a #38 új szócikkeire, a #22-javítások után); azonos `--ts`-sel bájtra azonos. A tábla **javaslat-szintű** (a `parok` modell-kimenet, 2.20; a `bizonyossag` nem „ellenőrizve”).

| Oszlop | Jelentés |
|---|---|
| `strong` | a BDB-szócikk kulcsa, a `forditasok.tsv` `strong` mezőjével azonos alak: `H` + 4 jegyű kitöltött szám (`H0001`, `H2617`); az adatot a szám alapján (`strong_szam`, homográf-betű nélkül) keresi a `parok`/`TAHOT` táblákban. Ma egyik kulcsnak sincs homográf-betűje. |
| `tipus` | `szocikk` (szócikkenként egy sor: összesítés + proveniencia) \| `alak` (Károli-szóalakonként egy sor) |
| `karoli_alak` | `alak` sorban a kisbetűsített Károli-szóalak (`parok.hu_szo`); `szocikk` sorban üres, **vagy** a `[NINCS KÁROLI-ALAK]` jelzés, ha a szócikk Strongjának a `parok`-ban nincs párja (üres forrás: kifejezett jelzés, nem kitöltés; CLAUDE.md 3. szabály; a mostani 674-ből egyiknél sem fordul elő) |
| `magas` | az alak (`szocikk` sorban az összes alak) `magas` bizonyosságú párjainak száma |
| `alacsony` | ugyanez az `alacsony` bizonyosságú pároké (a `parok` `magas` kivételével minden értéke; ma csak `alacsony` van) |
| `pelda_versek` | csak `alak` sor: legfeljebb 3 különböző vers `;`-vel, a `parok` kanonikus könyvsorrendjében (a `konkordancia/Konyv_normalizalo_tabla.tsv` sorrendje: 1Móz … Mal; a `bdb_adatblokk.parok_konyvek()` ebből rendez, és hibával áll meg, ha egy `parok_*.tsv` könyve a táblában nincs; egyetlen alias: a `parok_Sir.tsv` Siralmai a táblában `JSir`), könyvön belül a fájl sorrendjében (`IGEHELY`, 1.1). **Hivatkozás, nem szöveg:** a versszöveg nem másolódik. A példa kulcsa a **vers + a szócikk Strongja + a Károli-alak** (nem fájlbeli sorszám, mert a párosítás még változhat: #22-javítások, N46); a tárolt alak ellenőrző: a hármas a `parok_*.tsv`-ben egy sorra visszakereshető (`bdb_adatblokk.karoli_pelda_forras`), különben a hivatkozás elavult. |
| `tahot_elofordulas` | csak `szocikk` sor: a Strong előfordulásai a `TAHOT_kivonat.tsv`-ben a párosítás kész könyveiben |
| `par_db` | csak `szocikk` sor: a Strong `parok`-sorainak (Károli–Strong linkjeinek) száma az **egész ÓSZ-párosításban**; **link-darab, nem a `tahot_elofordulas` részhalmaza** (egy előfordulásra több link is eshet, és a `tahot_elofordulas` csak a kész könyvek előfordulásait számolja: pl. H3722: 178 pár 102 előfordulásra, H4191: 1087 / 840); a kettő viszonya lefedettség-jelzés (nem néma nem-találat), de nem hányados |
| `proveniencia` | **minden sorban kötelező, nem üres:** `scope=<Strong> \| forras=… \| ts=…` (1.5). Az `alak` sor proveniencia-ja a szócikk `szocikk` sorának proveniencia-jával **szó szerint azonos** (ugyanaz a lekérdezés adta; a sorszintű ismétlés ~+5 MB, elfogadott: így minden sor önállóan szűrhető/idézhető, csoportszintű hivatkozás nélkül) |

Kulcs: `strong` + `tipus` + `karoli_alak` (az `alak` sor egyedi a szócikkön belül). Rendezés: `strong` növekvően; szócikkenként a `szocikk` sor, majd az alakok az előfordulás-szám csökkenő, azonos számnál a kisbetűs szóalak kódpont-sorrendjében (Unicode, nem magyar ábécé: a magyar ékezetes betűk a latin alapbetűk után, az `a`–`z` blokk végén állnak). A szócikk-adat és a `forditasok.tsv` sora a `strong` mezőn kapcsolható (join). Ellenőrzés: `python eszkozok/teszt_bdb_adatblokk.py` (`KaroliTabla`: minden kész szócikk megvan, és minden sorban (`szocikk` és `alak`) nem üres a proveniencia, az `alak` soré a szócikk soréval azonos; a példaversek a `Konyv_normalizalo_tabla.tsv` könyvsorrendjében állnak; ismert Strongokon — H2617, H5785, H8057 — a példák forrássorra visszakereshetők; a `forditasok.tsv` hash-e a tábla-építés előtt és után azonos).

### 2.26 A `pardes.db` olvasói táblái — `token_macula`, `lxx_token`, `lxx_versszam`, `bdb_alias`, `nave_vers` (F92, FELADATOK #92, DT-F92a)

Generált nézet (`eszkozok/sqlite_epit.py`; DT28): az adatbázis nem commitolt, kézzel nem írható. A táblák az olvasói lapok eddig csak TSV-ből előálló blokkjait adják; mindegyik `meta`-sorral (sorszám és hash: `hash:<tábla>`) és táblaszintű licenccel (`tabla_licenc`, DT113) épül. Kulcs, ahol van: a **Károli-igehely**.

| tábla | forrás | licenc-kulcsok | tartalom |
|---|---|---|---|
| `token_macula` | `konkordancia/Macula_heber_*.tsv` | `Macula_heber` | héber token: `xml_id`, `igehely`, `sorszam` (Macula-szósorszám), `kk_mod`, `allapot`, `szo`, `lemma`, `strong` (SEMA 1.2) + `strong_nyers`, `strong_poz`/`strong_n`, `morf`, `szofaj`, `gloss`, `lxx_szo` (a **javított** görög alak, F115), `lxx_strong`, `lxx_szo_forras` (az upstream `greek` változatlanul), `lxx_szo_rahlfs` (minőségjelölés) |
| `lxx_token` | `konkordancia/LXX_OS/*.tsv` (a `szoalak` oszlopos könyvfájlok) | `LXX_OS` | LXX-szó: `lxx_igehely`, `kjv_vers`, `karoli_igehely` (üres: nincs Károli-megfelelő), `karoli_ok`, `pozicio`, `szoalak`, `lemma`, `morf`, `strong` (G + 4 számjegy), `strong_ok`, **`szovegforma`** (a forrásfájl neve: `genesis`, `daniel`, `daniel-theodotion`, …) |
| `lxx_versszam` | `LXX_OS` verskulcsa + `LXX_versificacios_terkep.tsv` (csak a nem kanonikus `terkep_ertek` oszlop; a térkép kulcsa `KJV_igehely`, a builder a KJV-kulcson illeszt, F91/DT143) | `LXX_OS`, `Versifikacios_tablak`, `Karoli_versmegfeleltetes` | minden ÓSZ Károli-versre legalább egy sor: `karoli_igehely`, `lxx_igehely`, `kjv_vers`, `forras` (csak `LXX_OS` / `nincs`), `megjegyzes`, **`szovegforma`** (az `LXX_OS`-sorokon a forrásfájl neve, egyébként üres), **`terkep_ertek`** (nem kanonikus: a `LXX_versificacios_terkep.tsv` értéke, ha a Károli-vers KJV-kulcsára (`LXX_OS` `igehely_kjv` vagy a `Karoli_versmegfeleltetes.tsv` `igehely_kjv`-je) van; Károli-kulcsos marad; **nem forrás**, hiányt nem tölt ki) |
| `bdb_alias` | `konkordancia/BDB_strong_alias.tsv` | `BDB`, `projekt_adat` (a `meta`-ban: `bdb_alias:licenc_osszetevok`) | másodlagos Strong → a BDB-szócikket hordozó Strong, `bdb_id`, `nyelv`, `cimszo`, `szoveg_hasonlosag` |
| `nave_vers` | `konkordancia/Nave_basokant.tsv` + a KJV→Károli megfeleltetés | `Nave_basokant`, `Karoli_versmegfeleltetes`, `LXX_OS` | Nave-téma × Károli-vers: `forras_sor`, `tema_id`, `tema`, `cimke`, `kapcsolat`, `nave_hely` (az eredeti KJV-hivatkozás), `igehely`, `tartomanyos` |

**Szabályok.**
- **`lxx_versszam`:** az egyetlen forrás az `LXX_OS` (`forras=LXX_OS`); ahol a Károli-versre nincs `LXX_OS`-sor, a sor `forras=nincs`, **üres `lxx_igehely`-vel, kitöltés nélkül** (CLAUDE.md 3. szabály). A versifikációs térkép **nem forrás** (DT-F92b: a közös versek 799 / 4906-án eltér az `LXX_OS`-től (F91 után, KJV-kulcson illesztve; előtte 1888 / 4889), más versbeosztásra utal); az értéke legfeljebb a nem kanonikus `terkep_ertek` oszlopban áll. Az eltérés-számok a `meta` `lxx_versszam:*` kulcsaiban és a `normalizalas_jelentes`-ben.
- **Párhuzamos LXX-szövegformák (ellenőri ÚJ-1).** A Dániel, a Bírák és a Józsué két-két LXX-szövegformában áll a `LXX_OS`-ben (`daniel` / `daniel-theodotion`, `judges` / `judges-vaticanus-b`, `joshua` / `joshua-vaticanus-b`; hasonlóan Bel és a Sárkány, Zsuzsanna, Tóbiás), és ugyanarra a Károli-versre esnek. Az `lxx_token` és az `lxx_versszam` ezért `szovegforma` oszlopot hordoz, és soha nem fésüli össze a formákat: egy Károli-versre formánként külön sor áll; az olvasónak formánként csoportosítania kell (`ORDER BY szovegforma, pozicio`), vagy egy formát kell választania. A `lxx_versszam:*` összegző számok sor-, nem vers-alapúak.
- **A térkép `NEM_MEGHATAROZHATO` sorai** (a `LXX_versificacios_terkep.tsv` első oszlopában, a `KJV_igehely`-ben KJV-kulcs helyett ez áll) a térkép nem forrás volta miatt tárgytalanok;  a számuk a `meta` `lxx_versszam:terkep_nem_meghatarozhato_sor` kulcsában és a `normalizalas_jelentes`-ben áll. A többi térkép-kulcs (KJV-kulcs) bontása: `lxx_versszam:terkep_kjv_kulcs` (különböző KJV-kulcs), `terkep_kjv_kulcs_karoli_nelkul` (nem váltható át Károli-versre), `terkep_karoli_kulcs` (a Károli-vers, amelyhez térkép-érték kerül), `terkep_ot_vers`, `terkep_nem_ot_vers`.
- **`nave_vers`:** a bontás szabálya az `eszkozok/nave_bontas.py`-ban él (KJV-szám szerint, a Károli-vers KJV-kulcsa: `LXX_OS` `igehely_kjv` → fejezet-eltolás → `Karoli_versmegfeleltetes` → Károli-szám). **Fejezet-szintű és igehely nélküli sor nem kerül bele** (a fejezet-nézet a `nave_basokant`-ból jön); a kihagyott sorok száma okonként a `meta` `nave_vers:kihagyott:<ok>` kulcsaiban és a `normalizalas_jelentes`-ben. Invariáns: `nave_vers:nave_basokant_sor` = `nave_vers:bontott_forras_sor` + `nave_vers:kihagyott_osszes` (semmi nem tűnik el némán).
- **`token_macula`:** a Macula–TAHOT illesztés vers+Strong alapon történik. Ahol ugyanaz a Strong egy versben többször áll, az illesztés **kétértelmű**; a `strong_n` a vers+Strong előfordulásainak száma, a `strong_poz` a fájlsorrend szerinti pozíció (a feloldás pozíció-sorrend). A kétértelmű csoportok száma: `meta` `token_macula:ketertelmu_vers_strong_csoport`. A „0 eltérés” ilyenkor nem jelent helyes illesztést. **`lxx_szo` / `lxx_szo_forras` / `lxx_szo_rahlfs` (F115, DT203):** a Macula héber `greek` attribútumában a χ és a ξ fel van cserélve (forrásoldali hiba); az import minden χ/ξ-t tartalmazó értékben felcseréli a két betűt (`χ↔ξ`, `Χ↔Ξ`). Az `lxx_szo` a javított alak, az `lxx_szo_forras` az upstream érték változatlanul (minden sorban), az `lxx_szo_rahlfs` üres a χ/ξ-mentes sorban, különben `rahlfs_igazolt` (a javított szó betűre és Strongra megvan a Károli-vers Rahlfs-LXX tokenjei között) vagy `nem_igazolt:<ok>` (`strong_elteres`, `csak_kisbetu`, `csak_ekezet`, `nincs_egyezes`, `nincs_karoli`, `nincs_lxx_vers`). A minőségjelölés **jelölés, nem feltétel**: a javítás minden érintett sorban megtörténik. Darabszámok: `meta` `token_macula:lxx_szo_rahlfs:<érték>`. A forrás: `naplok/MACULA_CHI_XI_felmeres.md`.
- **`szo_kis` / `hu_szo_kis`** (a `token_karoli`-ban, illetve a `token_par`-ban): a magyar szó kisbetűs, nem-betű/szám karakterektől mentes alakja (`sqlite_epit.szo_kis`); a keresés ezen indexel (`token_karoli`: `szo_kis, igehely, oldal, sorszam`). A kereső oldalon ugyanez a normalizálás alkalmazandó.

**A szótári alak táblái (F95, FELADATOK #95, DT141; forrás: `adat/szoto/karoli_szotari_alak.tsv`, SEMA 2.27; licenc: `szoto_tablak`, táblaszintű; az építő `_szotari_alak` metódusa a `token_karoli` után fut, minta módban is a teljes táblákkal):**

- **`szotari_alak`** — a TSV nyolc oszlopa változatlanul (`alak`, `szotari_alak`, `szotari_alak_mai`, `alapige`, `tovabbi_elfogadhato`, `modszer`, `szabaly_forras`, `regies_jegy`), 66 824 sor (a TSV adatsorai, a fejléc és a `#`-sorok nélkül; az első nem-`#` sor a fejléc, ezért a Károli valódi *alak* szava nem vész el). Kulcs: `alak` (`UNIQUE`, kis-/nagybetű-érzékeny), index még a `szotari_alak`-on. `modszer=simplemma` sor nem fordulhat elő. `meta`: `szotari_alak:forras_sor`, `hash:szotari_alak`.
- **`szotari_kereso`** (`keresoalak`, `alak`, `mezok`) — egy sor egy (NFC + kisbetűs `keresoalak`, `alak`) párra, 72 720 sor; `mezok` a találat forrása vesszővel: `szotari`, `mai`, `alapige`, `tovabbi` (a `tovabbi_elfogadhato` `|`-listájának elemei külön sor). Index `(keresoalak, alak)`. A keresett szót ugyanígy (NFC, kisbetű) kell normalizálni; **nem** `szo_kis` (a kötőjelet megtartja).
- **`szotari_token_kotojeles`** (`igehely`, `sorszam`, `alak`, `pontos_talalat`) — a `token_karoli` a kötőjeles alakot szétvágja (*Béth-Semes* → *Béth*, *Semes*); a tábla azokat a `hu` tokeneket köti a kötőjeles `alak`-hoz, amelyek 2–3 szomszédos tokenként, `-`-lel összefűzve egy `szotari_alak.alak`-ot adnak: 4 750 token (a teljes építésben), ebből `pontos_talalat=1` 3 684 (a darab önmagában is létező alak, ezért a pontos kulcs a darab saját szótári alakját adja), `0` 1 066 (a pontos kulcs nem talál, ez köti). **6 token nem oldható fel** (felfüggesztett kötőjel: *mogyoró-*, *fige-*, *faolaj-*, *-nek*, *méreg-*, *jog-*): dokumentált hiány. `meta`: `szotari_token:*`.
- **Kapcsolási kulcs:** `token_karoli.szo` = `szotari_alak.alak`, pontos (a `szo_kis` nem). Index: `token_karoli (szo, igehely, sorszam) WHERE oldal='hu'` (részleges; a lekérdezésnek tartalmaznia kell az `oldal='hu'` feltételt). Az ÚSZ 9 párosítatlan könyvére (Mt, Mk, Luk, Ján, ApCsel, Róm, 1–2Kor, Jel) a szótári alak megvan, token-kapcsolás nincs.
- **(c) keresési mód** (szótári alak VAGY Strong; a mért pontosság erre érvényes, l. 2.27): a lemma tokenjei ∪ azok a `hu` tokenek, amelyek `token_par.strong`-ja a lemma tokenjeinek nem nyelvtani Strong-jai közé tartozik (`grammatikai_strongok` szűrés). Mintalekérdezés és mérés: `eszkozok/olvaso_pilot/db_meres.py --szoto`. A gyakori lemmákon 173–874 ms (tízezres találathalmaz; egy tartalmas lemmán kb. 120 ms): a #76 felületen lapozás/`COUNT` kell; a 100 ms-os küszöb az (a) módra és a kereső táblára érvényes.

### 2.27 `adat/szoto/` — magyar szótövezés: minták, korpusz-lexikon, szabályellenőrzés, szótári alak (F94, FELADATOK #94, DT130)

A Károli szóalakjainak **szótári alakja** (lemma; nem nyelvtani szótő, DT130 (6)). Olvasás `split('\t')`, írás `'\t'.join()` (a `csv` modul tilos). Minden fájl első sora `# proveniencia: …` (vagy generált táblánál `# GENERÁLT: …`), utána további `#`-sorok állhatnak; az első nem-`#` sor a fejléc. A Strong-szám formátuma 1.2; több Strong `+`-szal.

**Minták** — `szoto_minta_1_fejlesztes.tsv` (213 alak, 1Móz 1–25), `szoto_minta_2_fejlesztes.tsv` (180 alak, Zsolt 1–41 + Ézs 40–55; a terv szerinti Gal/Ef/Zsid rész üres), `szoto_minta_3_ellenorzott.tsv` (113 alak, Jer/Jób/Luk/Jak); a negyedik (F94.3) `szoto_minta_4_fuggetlen.tsv` néven. Az 1–3. a repón kívüli előmérés átvétele (`eszkozok/szoto/minta_atvetel.py`, F94.0), a fejlécben a forrásfájl neve + sha256. **Kézi forrás** (a szótári alak modell- vagy felhasználói állítás), a javítás soronként, a `ellenorzes` frissítésével. Kulcs: `alak` (a mintán belül egyedi, kis-/nagybetű-érzékeny).

| Oszlop | Jelentés |
|---|---|
| `alak` | a Károli-szóalak, ahogy a szövegben áll (nagybetűvel is, ha úgy fordul elő) |
| `gyakorisag` | előfordulás a minta hatókörén belül (a proveniencia-sor mondja meg a hatókört); az M1 súlya |
| `kategoria` | réteg: `gyakori` \| `ragos_nevszo` \| `regies_ige` \| `regies_helyesiras` \| `ige_mai_alak` \| `tulajdonnev` (a mintavétel rétege, nem a helyes elemzés: pl. a 3. mintában a *Mutassa* `tulajdonnev` rétegből jött) |
| `szotari_alak` | a szótári alak Károli-helyesírással (DT130 (1)–(9)); névnél a Károli-átírás (5) |
| `szotari_alak_mai` | ugyanez mai helyesírással (*mely* → *amely*, *orca* → *arc*); a kereső mindkettőre talál (DT130 (1)) |
| `alapige` | igénél az igekötő és a képző nélküli ige (DT130 (4), (10)); üres, ha nem ige, vagy azonos a szótári alakkal (mind a négy mintában; az 1. és 2. mintát a DT135 E-7/E-8 erre a konvencióra igazította: a 2. minta igekötős igéi alapigét kaptak, az 1. minta azonos értékű alapigéi kiürültek — `naplok/SZOTOVEZES_meres.md` 5.1). |
| `tovabbi_elfogadhato` | a mérésben szintén helyes további alakok `\|`-vel (kétértelmű alak másik olvasata, DT130 (11); képzett igénél az alapige, (10)); üres, ha nincs |
| `ellenorzes` | **kötelező, nem üres:** `felhasznalo` (a felhasználó a sort ellenőrizte vagy eldöntötte) \| `modell_ellenorizetlen` (a felhasználó „mehet”-tel engedte, a sort nem nézte). **Nem „ellenőrizve”.** A mérés (`meres.py`) a negyedik mintán csak a `felhasznalo` sorokat veszi. Az `ellenorzes` oszlopot a felhasználó tölti, a modell soha (F94.3). |
| `indoklas` | a szótári alak indoklása (modell, manual); a 3. mintában a soronkénti, nem általános felhasználói döntés szó szerint, `[döntés: …]` alakban a végén |
| `pelda_igehely` | egy előfordulás (`IGEHELY`, 1.1) |
| `strong` | a példa-előfordulás Strong-párja(i) a repó Károli–Strong párosításából (`adat/karoli_strong/szavak_<könyv>.tsv`, SEMA 2.20; modell-kimenet, javaslat; `eszkozok/szoto/minta_strong.py`, F94.1b, illetve `minta4_ir.py`); üres, ha a token betoldás, vagy a könyv nincs párosítva (a 3. minta: a forrás nem hordozta; a 4. mintában az Mk, Ján, Róm, Jel) |

**Generált táblák (F94.1–.3; kézzel nem szerkeszthetők, a javítás a kivételtáblában vagy a szabályban történik):**

- `karoli_lexikon.tsv` — a hibrid korpusz-lexikona a `konkordancia/Karoli_1908.tsv`-ből (`eszkozok/szoto/lexikon_epit.py`; nem a `pardes.db`-ből, DT28): `alak`, `kisbetus` (kisbetűs előfordulás), `nagy_belul` (nagybetűs, mondat belsejében), `nagy_kezdo` (nagybetűs, mondatkezdő helyzetben: a vers első szava, vagy `. ! ? :` után).
- `szabaly_ellenorzes.tsv` — a hibrid helyesírási és tőváltó szabályainak Strong-támasza (`eszkozok/szoto/szabaly_ellenorzes.py`, az `adat/karoli_strong/`-ból): `tipus`, `szabaly`, `regi_alak`, `regi_token`, `par`, `par_token`, `tamasz`, `konyv`, `minosites` (`alátámasztva` \| `gyenge` \| `ellentmond` \| `nincs adat`), `pelda`.
- `karoli_szotari_alak.tsv` — a teljes Károli szótárialak-táblája (F94.3; `eszkozok/szoto/szotari_alak_epit.py`; a korpusz-lexikon minden írásmódjára egy sor, 66 824): `alak`, `szotari_alak`, `szotari_alak_mai`, `alapige`, `tovabbi_elfogadhato`, `modszer` (`kivetel` \| `szabaly` \| `lexikon` \| `nev` \| `k_tabla`; a `simplemma` érték a kiadott táblában nem fordulhat elő), `szabaly_forras` (`korpusz_strong`: a szabályellenőrzés alátámasztotta \| `manual`: általános helyesírás-történeti tudás, a *cz → c* \| `modell_ellenorizetlen` \| üres, ha nem szabály adta), `regies_jegy`. **A kiadott hibrid a C+K, simplemma nélkül (DT139)**: az előállító a simplemma importját letiltja. A fejlécben `# GENERÁLT: …` proveniencia-sor (a hibrid v3 sha256-ja, a K tábla és a lexikon hash-e), `# allapot:` sor a keresési mód figyelmeztetésével (a mért pontosság a (c) módra — szótári alak VAGY Strong — érvényes, a tisztán szótári alakos keresés gyengébb) és `# megjegyzes:` sor. Determinisztikus (hash-magtól és Python-verziótól független); kézzel nem szerkeszthető.
- **`regies_jegy` értékkészlete** (a régies alakot írja le, nem a mai megfelelőt): `mult.alanyi.E3` (-a/-e: *monda*), `mult.targyas.E3` (-á/-é: *teremté*), `mult.E1` (-ék nem -ik-es igén: *láték*; magas hangrendű igénél a T/3 tárgyassal azonos alakú, l. napló 16.), `mult.E3` (-ék -ik-es igén: *tartózkodék*, N-F94e), `mult.E2` (-ál/-él: *adál*), `mult.T1` (-ánk/-énk), `mult.T2` (-átok/-étek), `mult.T3` (-ának/-ének: *mondának*), `felszolito.E2` (-jál/-jél, -zzál …: *cselekedjél*), `hatarozoi_igenev` (-ván/-vén: *mondván*); üres: nem igei alak, mai igealak (*éljen*), és a kivételtábla jegy nélküli sora.

- `regies_jegy_minta.tsv` — a `regies_jegy` hibaarányának becslése (F94.7, DT140, N-F94h; `eszkozok/szoto/jegy_minta.py`): a szótárialak-tábla jegyes soraiból 100 elemű, rögzített magú (20261013) egyszerű véletlen minta. Oszlopok: `alak`, `szotari_alak`, `regies_jegy`, `modszer` (a táblából), `pelda_igehely` (az első Károli-vers, amelyben az alak pontosan így áll), `igei`, `jegy_helyes` (`igen` \| `nem` \| `ketes`; kézi besorolás a példavers alapján, modell-állítás), `ellenorzes` (`modell_ellenorizetlen`), `indoklas`. Kézi forrás (a besorolás a `jegy_minta.py` `BESOROLAS` szótárában); a hibaarány és a Wilson-intervallum a naplóban. Azért itt, nem a naplóban: soronkénti, újraellenőrizhető adat, amelyet a modernizálás (DT128) aranymintája bővíthet.

**K tábla** — `gyakori_alakok.tsv` (F94.2, DT137; a C+K mérési változat): a Károli 1908 leggyakoribb 400 alakja (kisbetűs + mondatkezdő előfordulás, kisbetűsítve; a sorhalmazt a `eszkozok/szoto/k_tabla_epit.py` gépileg választja), a szótári alak modell-javaslat a DT130 szerint (nem a simplemma kimenetéből). Oszlopok: `rang`, `alak` (kisbetűs), `gyakorisag`, `szotari_alak`, `szotari_alak_mai`, `alapige`, `tovabbi_elfogadhato` (mint a mintáknál), `ellenorzes` (`modell_ellenorizetlen` \| `felhasznalo`; a felhasználó tölti, a modell soha; az újraépítés megtartja, ha a sor szótári alakja nem változott), `indoklas`. A szótári alak kézi forrása a `k_tabla_epit.py` `JAVASLAT` szótára (javítás ott).

### 2.28 `bdb_aranyminta.tsv` — a BDB-szeletelő aranymintája (F99, FELADATOK #99, M0)

A BDB-szócikkek **várt szerkezete** kézzel, a szeletelő (`eszkozok/olvaso_pilot/bdb_szelet.py`) mérésére: szakaszok (homonima-sor, jelöletlen al- és arámi címszó, fő rész), törzsek, jelentések, alpontok, használati csoportok, a jelentéscím és a csomópont szövegkezdete angolul és (ahol a `forditasok.tsv`-ben van) magyarul. **Kézi forrás**, nem generált: a minta a szócikk szövegének olvasásából készül, a szeletelő kimenete nem forrása (a projekt szabálya: előbb a minta, utána a mérés). Az első két sor `# proveniencia: …` és `# ellenorzes: …`, a harmadik a fejléc. Olvasás `split('\t')`, írás `'\t'.join()`. Az összevetés: `python eszkozok/olvaso_pilot/bdb_szelet_m0.py --arany` (a címekhez a szerver `blokkok` modulja kell, ezért a WSL venv-ben fut; nélküle a címek kimaradnak, és ezt kiírja).

| Oszlop | Jelentés |
|---|---|
| `strong` | a BDB-sor kulcsa (`H` + 4 jegy, mint a `BDB_teljes_unabridged.tsv` `Strong_padded` mezője) |
| `szakasz` | üres: a fő (a Strong-lemmához tartozó) szakasz; római szám (`II`, `III`): a római számmal jelölt homonima; héber szó: a jelöletlen al- vagy arámi címszó (az összevetés a mássalhangzó-vázon illeszt) |
| `resz` | DT174 (felhasználó, 2026-10-15): a szócikk római számos fő tagolása (`I`, `II` … — „I. preposition … II. conjunction”), külön a homonima-számtól; üres, ha nincs (a mai 658 sorban mind üres). Az összevetés kulcsa a `szakasz` és a `resz` együtt |
| `utvonal` | `<törzs>/<jelentés>/<alpont>/+<n>`; a hiányzó szint `-` (`-/1`: törzs nélküli 1. jelentés; `-/a`: jelentés nélküli alpont); a számozatlan, de önálló jelentés `-1`, `-2` (`Hiph'il/-2`, `okkod=szamozatlan_jelentes`); a törzs neve a szeletelő alakjában (`Pi'el`, `Hithpa'el`) |
| `szint` | `szocikk` (szócikkenként egy: a `kezdet_en` a címszó héber alakja, a `jel` a homonima-szám) \| `szakasz` \| `torzs` \| `jelentes` \| `alpont` \| `csoport` (használati csoport: a mondatkezdő bevezető, pl. `absolute`, `followed by`, `with`, vagy a zárójeles harmadik szint `(1)`, `(a)`, `(β)` — mindenhol csoport, az OCR-torzult alak (`-1`, `-2`, `3as`) is jelölő; a bevezető-lista a DT167) \| `utalo` (utaló címszó saját tartalom nélkül, pl. „I. עַלְוָה transposed from עַוְלָה”; nem szakasz, az összevetés nem csomópontként kezeli) \| `kihagy` (az útvonal alatti csomópontokat az összevetés nem nézi: a forrás hiányos, vagy a szint nincs rögzítve; a `megjegyzes` mondja meg, miért) |
| `jel` | a jelölő (`1`, `a`, `Qal`, `II`, a csoport bevezetőjének kulcsa) |
| `okkod` | üres, vagy gépi okkód: `utalo_cimszo` (az `utalo` sor), `szamozatlan_jelentes` (a számozatlan önálló jelentés) |
| `kezdet_en`, `kezdet_hu` | a csomópont saját szövegének eleje (a jelölő után), az összevetés horgonya; üres: nem vizsgált (a magyarnál: nincs fordítás, vagy a horgony nem ellenőrzött) |
| `cim` | a várt jelentéscím (a szócikk saját szavai, a zárójeles részek nélkül, az első igehelyig, pontosvesszőig vagy kettőspontig); üres: nem vizsgált. Az összevetés a héber betűk és az írásjelek nélkül hasonlít |
| `megjegyzes` | miért ez a szerkezet (ál-jelölők, forráshibák, hivatkozásként álló törzsnevek) |
| `ellenorzes` | `modell_ellenorizetlen` (a modell készítette vagy javította, átnézés nélkül) \| `fuggetlen_ellenor` (a független ellenőr átnézte, `naplok/ELLENOR_F99_minta.md`, az eltéréseket a felhasználó eldöntötte) \| `felhasznalo` (a felhasználó ellenőrizte); a modell `felhasznalo`-t soha nem ír |
| `proveniencia` | `manual` (nem lekérdezés; 1.5) |

Kulcs: `strong` + `szakasz` + `resz` + `utvonal` + `szint`. Állapot (F99.6, 2026-10-15, a független ellenőr jelentése és a felhasználó döntései után): 32 szócikk (14 magyar fordítással), 658 sor (184 csoport, 1 utaló); 607 sor `fuggetlen_ellenor`, 51 `modell_ellenorizetlen` (az új vagy javított sorok; a H6440, H7307, H0430 a F99.7-től, a felhasználó elfogadása után, `fuggetlen_ellenor`).


### 2.29 `bdb_vers_jelentes.tsv` — a BDB igehely-hivatkozásai jelentésponthoz kötve (F99, FELADATOK #99, M2)

**Generált** (`python eszkozok/olvaso_szerver/bdb_vers_jelentes.py --ts <nap>`; kézzel nem szerkeszthető; azonos bemenettel és `--ts`-sel
bájtra azonos, a `--ellenoriz` és a `teszt_bdb_vers_jelentes.py` ellenőrzi). Az angol BDB (`konkordancia/BDB_teljes_unabridged.tsv`)
minden szócikkének minden igehely-hivatkozására egy sor, a szócikkön belüli sorrendben. **Lexikai index, nem study-adat:** keresési
találatból nem lehet közvetlenül study-sor (CLAUDE.md 2. szabály); bármely felhasználása a `jeloltek.tsv`-n megy át. A szabályok a DT166
döntése szerint (felhasználó, 2026-10-15). Az első két sor `# GENERÁLT: …` és `# forras: …` (a bemenetek hash-e és a kód hash-e), a harmadik a
fejléc. Olvasás `split('\t')`. A pardes.db-be az `adat/` tábláival együtt kerül (`sqlite_epit.py`, licenc: BDB + Macula_heber + projekt_adat).

| Oszlop | Jelentés |
|---|---|
| `strong` | a BDB-sor kulcsa (`Strong_padded`) |
| `bdb_id` | a Strong OSHL BDB-azonosító(i) (`OSHL_lexikalis_index.tsv`), vesszővel; üres, ha nincs |
| `sorszam` | a hivatkozás sorszáma a szócikkben (1-től) |
| `poz` | a hivatkozás kezdete a szeletelő szövegében (`bdb_szelet.lapit`: sortörés szóközre, „1.a” → „1. a.”), karakterben |
| `nyers` | a hivatkozás a forrásban (`Gen 44:19`, `17:4`, a vers-folytatásnál `, 25`); a `forras_javitas` sorban is a forrás alakja (a javított vers a `mt_vers` / `karoli_vers`) |
| `konyv_feloldas` | `kiirt` (könyvvel) \| `orokolt` (könyv nélküli fejezet:vers, a megelőző könyv a szócikk elejéig visszafelé) \| `folytatas` (vesszős vers-folytatás: „Gen 18:18, 25” → 18:25; DT382 (A), felhasználó, 2026-10-28: a verstartomány után is — „1Kin 18:24-25, 26” → 18:26 —, a tartomány kibontása nélkül: a 18:25 nem sor; a tartomány utáni „, 1 Samuel …” száma könyvnév, nem folytatás; F102 (g): tartomány nélkül is — „2Chr 10:19, 2 Chronicles 10…” → nem 2Krón 10:2) \| `feloldhatatlan` (nincs megelőző könyv, vagy az örökölt könyvben nincs ilyen fejezet: `orokles_hibas`). F102 (b): ha az örökölt könyv egyfejezetes (Abd, Filem, 2Ján, 3Ján, Júd) és a hely nem 1. fejezetű, a közbeékelt egyfejezetes könyv előtti könyv öröklődik (`orokolt`, okkód `orokles_egyfejezetes`; seed-101 M092) — csak ha a TAHOT a versben hordozza a szócikk Strong-számát, különben `orokles_hibas` |
| `mt_vers` | a feloldott MT-vers (Károli-könyvrövidítéssel; a BDB az MT számozását követi); üres a kiszűrt és a könyv nélküli sorban |
| `karoli_vers` | a Károli-vers a `Karoli_1908.tsv` kulcsa szerint (a Siralmak `Sir`); **üres, ha nincs** (kiszűrt sor, nem létező vers, Károli-megfelelő nélkül): kitöltés nélkül |
| `vers_feloldas` | `azonos` \| `atkulcsolt` (a Macula `karoli` oszlopa szerint más Károli-vers) \| `azonos_f85` (az F85-ben elvetett Macula-régió: azonos kulcs) \| `atkulcsolt_f85` (DT173 (b): az F85 esetlistája — `naplok/F85_esetlista.tsv`, WLC (MT) → Károli, J ≥ 0,5 — szerinti Károli-vers) \| `atkulcsolt_karoli_szoveg` (DT179, felhasználó, 2026-10-16: az Ézs 3 — MT 2:22 → K 3:1, MT 3:n → K 3:(n+1) —, forrása a Károli-szöveg (`Karoli_1908.tsv`: a Károli Ézs 3:1 az MT 2:22 szövege) és a TAHOT megerősítése, nem az F85 esetlista) \| `azonos_tahot` (a Károli-megfelelő nélküli sor az azonos számú Károli-versre került, mert a TAHOT ott hordozza a szót; okkód `karoli_tahot`; ugyanígy a `KAROLI_SZAMU_HELY` olyan helye, ahol a Macula más verset ad, H2555) \| `atkulcsolt_bizonytalan` (a Károli-versmegfeleltetés MT-osztályú sora mást mond) \| `atkulcsolt_verstabla`, `azonos_verstabla` (F241-KI23.7, D80: a `Karoli_versmegfeleltetes.tsv` mást mond, mint a Macula `karoli` oszlopa; a tábla számítása áll; név szerinti kivételek: a generátor `KAROLI_SZAMU_HELY` jegyzéke) \| `nem_letezo_vers` (az MT-ben nincs ilyen vers) \| `nincs_karoli` \| `usz` (újszövetségi hely, nem kulcsolva) \| üres (kiszűrt vagy könyv nélküli sor) |
| `szakasz` | a jelentéspont szakasza: a fő címszó **saját római száma** (a forrás „I. יֶ֫תֶר noun …” fejénél `I`; ha nincs, üres), egy további homonima-címszó római száma, a szócikk **római számos fő tagolása** (`I`, `II` … — pl. „I. of man … II. of God …”; igénél a törzsön belüli, a rákövetkező törzs már a fő címszóé), vagy a jelöletlen második címszó `h:<mássalhangzó-váz>`-a. A római szakasz a jelentéspont része (F99 M2, felhasználó, 2026-10-15; az összevetés szabálya: `naplok/BDB_SZELETELO_M0.md` 9.5) |
| `resz` | DT174 (felhasználó, 2026-10-15): a szócikk **római számos fő tagolása** (`I`, `II` …), külön a homonima-számtól: „H5704. ad III. עַד … I. preposition … 3 …” → `szakasz` `III`, `resz` `I`, `utvonal` `-/3`; igénél a tagolás a törzsön belüli, a rákövetkező törzs (Niph`al …) már a címszóé (`resz` üres). Üres, ha a helynek nincs fő része |
| `utvonal` | a jelentéspont: `<törzs>/<jelentés>/<alpont>` (hiányzó szint `-`, mint az aranymintában); `fej` (a csomópontokon kívül: címsor, nyelvi háttér, alaktan); `tagolatlan` (a hivatkozás **szakaszában** nincs törzs, számozott jelentés vagy alpont: a hivatkozás az egész szakaszhoz tartozik; a `fej` és a `tagolatlan` a szakasz szerint dől el). A használati csoport nem része: külön oszlop (`csoport`, F103) |
| `okkod` | vesszővel: `nem_bibliai`, `sigla_tapadt`, `sigla_lista` (a megnevezett kommentár-siglák listája: Schrader COT, Driver, Mésa-felirat, Targum, Fleischer/Delitzsch; DT175) (kiszűrve), `sigla_kozel` (F102 (c), seed-101 M223: nem az, ha a sigla és a hely között záró zárójel áll — „Josh 23:7 (R^D), compare Hosea 2:19”, „(MI^10) Jer 48:1”: a hely bibliai, okkód nélkül), `tobbertelmu`, `ismeretlen_alak`, `nincs_elozmeny`, `orokles_hibas` (az örökölt könyvben nincs ilyen fejezet: a könyv nem öröklődik, könyv és vers nélkül; F99, seed-100 M013) (bizonytalan, a táblában marad), `orokles_nem_bibliai_utan` (F102 (c), ELLENOR_F99 12.: a nem bibliai jelölőről — „2 Macc 14:6 …; so perhaps 116:15”, H2623 — öröklődő könyv helyett a jelölő előtti utolsó bibliai könyv, ha a TAHOT a versben hordozza a Strong-számot; feloldott, nem szűrt; különben `nem_bibliai`, szűrt), `orokles_egyfejezetes` (F102 (b): az öröklés az egyfejezetes könyvet átugorva, a TAHOT igazolásával; feloldott, nem szűrt), `orokles_tahot` (F202.3, C5; N141, N101: a nem létező fejezetre öröklődő hely — különben `orokles_hibas` — az egyfejezetes könyv 1:v versére (a forrás az Abdiás-verset az előző Jeremiás-fejezet számával írja: „Obadiah 6, … 49:18”, H6215), ennek híján a szócikkben korábban kiírt többi könyv c:v versére oldódik, a legutóbbi könyvtől, az elsőre, amelynek versében a TAHOT hordozza a szócikk Strong-számát; feloldott, nem szűrt; `bdb_vers_jelentes.orokles_tahot`), `sigla_igazolt` (DT176: sigla melletti hivatkozás, amelynek versében a TAHOT hordozza a szócikk Strong-számát — bibliai, nem szűrt), `nem_letezo_vers`, `nincs_karoli`, `tobb_karoli_vers` (a Macula több Károli-verset ad; az első áll), `usz`, `karoli_tahot` (DT173 kiegészítés: az azonos számú Károli-vers a TAHOT szerint), `forras_hiba` (a BDB forrásszövegének hibás igehelye, kézi döntéssel azonosítva; a sor a forrást rögzíti, nem szűrt; F99, felhasználó, 2026-10-15), `forras_javitas` (DT381 (a), felhasználó, 2026-10-28: a forrás létező, de hibás versét a `bdb_forras_javitas.tsv` (2.31) `hivatkozas_kezi` sora javítja — a Strong `elofordulas`-adik, `forras_alak` fejezet:versű hivatkozása a `javitott_alak` versére oldódik; a `nyers` a forrás alakja; nem szűrt); üres: feloldott bibliai hivatkozás |
| `szurt` | `1`: álhivatkozás, kiszűrve: `nem_bibliai` (DT166 (1)), és a sigla melletti hivatkozás (`sigla_tapadt`, `sigla_kozel`, `sigla_lista`), ha a TAHOT szerint a vers NEM tartalmazza a szócikk Strong-számát (DT176, felhasználó, 2026-10-15); F102, DT660 (B) (orkesztrátori döntés a felhasználó felhatalmazásával, 2026-11-09): a `sigla_tapadt` és a `sigla_lista` mindig szűrt, a TAHOT-tól függetlenül, a TAHOT-kapu csak a `sigla_kozel`-re vonatkozik; `0`: nem |
| `csoport` | F103 (DT668 (A), orkesztrátori döntés, 2026-11-09): a hivatkozás **használati csoportja** a jelentésponton belül, `+<n>` (a jelentéspont csoportjainak sorszáma 1-től, mint az aranyminta `utvonal`-ának `+n` szegmense: `Pi'el/2` + `+3` = aranyminta `Pi'el/2/+3`); üres, ha a hivatkozás nem csoportban áll (a jelentés vagy alpont feje, `fej`, `tagolatlan`). A csoport a DT167 (1) (a) szerint (`bdb_szelet.csoport_bont`, `csoport_savok`): mondatkezdő (`;` `.` `:` `—` utáni), zárójelen kívüli bevezető (absolute, followed by, with + héber / accusative / suffix / infinitive, Inf. abs. as adverb, in phrase(s), opposed to, especially), vagy a zárójeles harmadik szint `(1)`, `(a)` sorozata (legalább két tag; az OCR-alak `(I)`, `-2` és a görög betű is); a törzs számozott jelentései előtti alaklista nem kap csoportot. Az angol szövegen áll (a magyar bontás a megjelenítés dolga, DT167 (5) (a)). A szülő-csomópontot a szeletelő adja, ezért a szerkezeti hibái öröklődnek (aranyminta: 164 / 184 egyezik, csoportszinten 0 eltérés; `naplok/F103_BDB_TAGOLAS_naplo.md`) |
| `csoport_jel` | a csoport bevezetőjének kulcsa (`absolute`, `followed by`, `with`, `figurative`, `Inf. abs. as adverb`, `in phrase`, `opposed to`, `especially`) vagy a zárójeles jelölő az aranyminta alakjában (`(2)`, `(a)`, `(β)`; az OCR `-2` és `(I)` → `(2)`, `(1)`); üres, ha a `csoport` üres |
| `proveniencia` | **minden sorban:** `scope=<Strong> \| forras=bdb_vers_jelentes.py (fejléc) \| ts=<nap>` (gépi; `manual` nem lehet). A kód-hash (a `bdb_szelet.py`, a `bdb_vers_jelentes.py`, a `bdb_konyv_javit.py` és a `normalizal.py` LF-re normalizált tartalmáé) és minden bemenet hash-e (BDB, Macula_heber_*, Károli-versmegfeleltetés, Karoli_1908, F85_macula_elvetve, F85_esetlista, OSHL-index, Strong_szotar, TAHOT, `bdb_forras_javitas.tsv` (DT381 (a)); ELLENOR_F99 3–4.) **csak a fájl `# forras:` fejlécsorában** áll (DT172, felhasználó, 2026-10-15; eltér a brief soronkénti `bdb_szelet@<commit>` alakjától: így egy szeletelő-javítás nem írja újra az összes sort) |

| `bizonyossag` | F185 (P2): `biztos` \| `ketes:<ok>` — a jelentéspont (`szakasz`, `resz`, `utvonal`) gépi bizonyossága; `ketes`, ha (a) `jp_illesztes`: a hivatkozás nem illeszthető a 2.30 táblaszövegére (a pont az előző illesztett hivatkozásé); (b) `jp_tanu_elter`: a szeletelő (`bdb_szelet`, független tanú) fő mutatója más pontot ad (a két útvonal a szakasszal és a résszel, a nagybetűs és a zárójeles szint nélkül nem azonos, és egyik sem előtagja a másiknak); (c) `jp_hatar`: a hely egy szakasz első 3 karakterén belül vagy egy sorbelső fej előtt 3 karakteren belül áll. A sorrend (a)–(c), az első teljesülő ok áll. A `ketes` sor pontja az olvasóban és a kártyán gyenge jelölést kap (`bdb_vj_szabaly.vj_bizonytalan`) ; F185 (DT732): a forrással igazoltan téves táblapont tételes felülírása a generátor `JELENTESPONT_KEZI` táblájában (kulcs: Strong + `poz`, indok idézettel), okkód `jp_kezi`, bizonyosság `biztos`; F197 (DT776): (d) `jp_tanu_sefaria`: a harmadik tanú (2.29.1) más pontot ad — a `SEFARIA_TANU` kapcsolóval, amely **BEKAPCSOLT** (DT892, 2026-11-17: a felhasználó döntése a DT776 szerinti mintán kívüli szúrópróba után; `naplok/F197_jelentes.md` 7.); bekapcsolva a tanútól eltérő sor `ketes` (ha más ok nem áll előtte); egyezésnél és a nem linkelt versnél a bizonyosság változatlan (az egyezés nem emel: a homonima-hibát a tanú nem látja), a `jp_kezi` sort nem érinti; **N212** (a DT892 mérése, `naplok/F197_jelentes.md` 9.): a pont meghatározásakor (`TablaPont`) a 2.30 táblaszövegének négy ismétlődő szerkezeti hibaosztálya javul, a 2.30 és a vele kulcsolt fordítás-tábla változatlan: (1) a fel nem ismert törzsfej (rövidítés „Hithpa. Perfect”, köztes szó „Haph`el put an end to:”, írásmód „Pô`lel”, vessző „Tiph`el, Perfect”) új törzset nyit; (2) az „=” utáni félkövér törzsnév („kiss = **Qal**: with …”) hivatkozás, nem új törzs; (3) a szócikk fejének számozott összefoglalója („1 brier, bramble. 2 hook, ring; — absolute Hosea 9:6 8t; —”, igehely nélküli glosszák, utána a számozás 1-ről újraindul) a fejhez tartozik, nem a 2. ponthoz; (4) a fej sora az 1. jelentéssel nyit („1. proper name … 2. adjective”), az 1. jelentést a 2.30 nem bontotta ki. A javítások alkalmazásainak száma a teljes 2.30-on a `teszt_bdb_vers_jelentes.py`-ban rögzített (gépi kapu) |
| `szakasz_sorszam` | F241-KI23.9: a 2.30 (`bdb_szakaszok.tsv`) annak a sorának `sorszam`-a, amelyben a hivatkozás áll (stabil szakaszkulcs a `strong`-gal együtt; ebből jön a szócikk is, `bdb_id`). Üres, ha a hivatkozás nem illeszthető a táblaszövegre; ilyenkor a szócikk „nem azonosítható”, a fogyasztó nem találgat, és a nyers TSV-ben nem keres. Az utolsó oszlop |

**A versmegfeleltetés üres `igehely_mt` mezője (F241-KI23.13, KI23.9):** a `konkordancia/Karoli_versmegfeleltetes.tsv` üres `igehely_mt`-je azt jelenti, hogy a héber (MT) versszám **igazoltan azonos** a Károli-számmal (az igazolt versek listája: `naplok/BEOLVASZTAS/versszam/ures_igazolt.tsv`, 20 328 vers); nem hiányzó adat, és nem „nem ellenőrzött”. Egyetlen kivétel a Neh 7:68: ott az üres mező nyitott, azonosságot nem jelent. Az összevont verseknél az azonosság az első MT-versre áll (`osszevont_versek.tsv`, ugyanott).

Kulcs: `strong` + `sorszam`. Az oszlopsorrend a fejléc szerint (a `csoport` és a `csoport_jel` a `szurt` után, F103; a `bizonyossag` a `proveniencia` után, F185; olvasás oszlopnév szerint). **A jelentéspont forrása (F185, DT726 (A), orkesztrátori döntés, 2026-11-10): a szakasztábla (2.30)** — a hivatkozás a Strong táblaszövegében (soronként `jel` + `szoveg`, a sorbelső fejekkel, DT727) a hivatkozások sorrendjében, kurzorral keresve illeszkedik; a `szakasz` a sor `szakasz`-a (a jelöletlen alcímszóé `h:<váz>`), a `resz` a sor `resz`-e, az `utvonal` a pozíción érvényes fej útvonala a 2.29 alakjában (a nagybetűs csoport és a zárójeles szint nélkül, három szint; `cim`/`fej` → `fej`, tagolatlan Strongnál `tagolatlan`). A szeletelő a hivatkozást nyeri ki és oldja fel (könyv, vers), a használati csoportot adja (`csoport`: csak ahol a szeletelő csoport-csomópontja a tábla pontjával egyezik), és tanú a `bizonyossag`-hoz; jelentéspontot nem dönt. A pontosságot a vak minta méri (F185: seed-103): **188 / 200 (94,0%, Wilson 95%: 89,8–96,5%)**; a `biztos` sorokon 180 / 181 (99,4%), a `ketes` sorokon 8 / 19 *(proveniencia: scope=seed-103, valóban vak | forras=naplok/F185_jelentes.md 8., `eszkozok/olvaso_szerver/konfig/bdb_pontossag.toml` | ts=2026-11-10)*. A szám és a bontás csak itt és a módszertani dokumentációban áll; a lexikonlapra és az olvasóba nem kerül (F35, a felhasználó döntése 2026-11-10; DT733): ott a kétes pont gyenge jelölést kap („vonatkozhat”, `bdb_vj_szabaly.BIZONYTALAN_PONT`).


### 2.29.1 `bdb_jp_sefaria.tsv` — harmadik tanú a 2.29 jelentéspontjához: a Sefaria BDB-feldolgozása (F197, 2026-11-11)

**Generált** (`python -I eszkozok/olvaso_szerver/bdb_sefaria_tanu.py tabla --ts <nap>`; kézzel nem szerkeszthető). A Sefaria `/api/words`
„BDB Dictionary” / „BDB Aramaic Dictionary” szócikkeiből (Brown–Driver–Briggs, Oxford 1906; közkincs, DT631) a 2.29 minden nem szűrt, ószövetségi
sorára a Sefaria-jelentésfa (`form` → `num`) azon pontja, ahol a szócikk a verset `data-ref` linkkel idézi. A nyers válaszok a **repón kívül**
állnak (`D:\pardes_tanu\bdb\api`, a `PARDES_SEFARIA_BDB` környezeti változóval áthelyezhető; lekérési napló és licenc-jegyzet ugyanott);
a repóba Sefaria-szöveg nem kerül, csak a normalizált útvonal. A teljes letöltés Strongjainak sorai állnak (8027 Strong; 161 244 sor; a Sefaria-szócikk nélküli Strongokra nincs sor: a hiány nem ítélet). Az első két
sor `# GENERÁLT` / `# forras`, a harmadik a fejléc; olvasás `split('\t')`. Lexikai tanú, nem study-adat. Fogyasztója: a 2.29 generátora,
a `SEFARIA_TANU` kapcsolóval (bekapcsolva); az összevetés szabálya egy helyen: `bdb_sefaria_tanu.osszevet`.

| Oszlop | Jelentés |
|---|---|
| `strong`, `sorszam` | a 2.29 sorának kulcsa |
| `mt_vers` | a 2.29 sorának MT-verse (a generátor csak azonos versnél használja a sort) |
| `sefaria_rid` | a felhasznált Sefaria-bejegyzések azonosítói (`BDB0xxxx`), vesszővel; a `strong_numbers` mező szerint, a fejszóval azonos mássalhangzós címszavúak előnyben |
| `illesztes` | `pontos` (a vers a Sefaria-szócikkben annyiszor áll, ahányszor a 2.29-ben: a k-adik a k-adikhoz), `barmely` (más a darabszám: bármelyik pont elég), `nincs` (a Sefaria a verset nem linkeli: a tanú nem szól); `+hom`: a Strongnak több homonima-bejegyzése van |
| `sefaria_ut` | `<homonima>\|<rész>\|<törzs>/<szám>/<betű>` (a homonima a címszó felső indexe, index nélkül 1; a rész a római `num`; a hiányzó szint `-`); `barmely`-nél `;`-vel több; `nincs`-nél üres |
| `proveniencia` | `scope=<Strong> \| forras=Sefaria /api/words (fejléc) \| ts=<nap>` (a bejegyzés a `sefaria_rid`-ben, a forrás leírása a `# forras` fejlécsorban) |

**Az összevetés (DT776).** Homonima: nem vetjük össze (a Sefaria felső indexe a Sefaria saját sorszáma, nem a BDB római száma). Rész: csak ha mindkettő megadja. Törzs: ha mindkettő megadja, egyik a másik
előtagja („Hiph.” ~ „Hiph'il”, az átírás ékezetei nélkül); a 2.29 kifejezetten törzs nélküli számozott pontja (`-/<n>`) a Sefaria-törzzsel eltérés. Szám: mindkét oldalon azonos, a hiány is (a `fej` ↔ „1.” eltérés). Betű: ha mindkettő megadja, azonos. A
nagybetűs csoport és a zárójeles szint nem számít (a 2.29 `tanu_elter` mintája). A mérés: `naplok/F197_jelentes.md`.

### 2.30 `bdb_szakaszok.tsv` — a BDB saját forrásadata, szakaszonként (F107, FELADATOK #107, DT225, DT227; F241-BDB1)

**Gondozott forrás (F241-BDB1, a szerkesztő, 2026-12-22: „Most javító rétegeket tartunk karban. Ez meg kell szüntetni.”).** A projekt
saját BDB-forrásadata: a javítás **közvetlenül ebben a táblában** történik, commitban, a sor `eredet` mezőjével; javítóréteg nincs, minden
fogyasztó (nézet, fordítás bemenete, lapgen, olvasó, SQLite) ezt a szöveget olvassa, ráillesztés nélkül. A nyers forrást
(`konkordancia/lexikonok_nyers/`) csak az import (`eszkozok/bdb_jelolt/bont.py`) olvassa; új nyers kiadásnál az import háromutas
egyesítéssel viszi rá a változást (alap: az előző import, a sajátunk: ez a tábla), ütközésnél megáll. A 2026-12-22-i egyszeri beolvasztás
(`archivum/bdb_egyreteg/`): a `bdb_forras_javitas.tsv` (2.31) 25 094 `javitva`/`kezi` sora (és 90 alak szerinti kiterjesztés,
a megjelenítés szabálya); a javítások okkal és tanúval a közös naplóban (`naplok/BEOLVASZTAS/bdb_pr/naplo.tsv`; a korábbi import-napló: `naplok/BDB_BEOLVASZTAS_2026-12-22.tsv`), amelyet fogyasztó nem olvas. A 2026-12-23-i szerkesztői döntés szerint az igazolatlan `res_dalet`, B78- és hivatkozáscsere nyers alakon, név szerint nyitva áll (`nyitott_cserek.tsv`, ugyanott); elvetett csere (`elutasitott_cserek.tsv`) nem írható be újra. A „[…]” a digitális forrásból kiesett idegen írású szót jelöli; név szerinti kivételei: `jel_kivetelek.tsv` (`ellenoriz.py` 50. szabály).
Az első két sor `# GONDOZOTT FORRÁS …` és `# import-alap: …` (a nyers fájlok és a kód hash-e az utolsó importkor), a harmadik a fejléc.
Az alábbi leírás a tagolásra (az import szabályaira) a régi alakjában érvényes. Korábban **generált** volt
(`python eszkozok/bdb_jelolt/bont.py --ts <nap>`). A BDB-szócikkek tagolása (cím, fej, jelentéspont,
alpont, alcímszó, `section`/`remarks`) **adatként**, a nyers forrás jelölőiből, nem a sima szövegből visszafejtve. Forrás (DT225 (c),
felhasználó, 2026-10-18): **a szöveg és a bekezdés-tagolás** a `konkordancia/lexikonok_nyers/DictBDB.json`-ból (közkincs, DT225 (i));
**a `bdb_id`, a szócikkhatár és a `section`/`remarks` osztály** a `konkordancia/lexikonok_nyers/BDB.lexicon`-ból, illesztéssel — a lexikon
licence tisztázatlan, ezért **csak azonosítót és szerkezeti metaadatot ad, szöveget nem**. Egy sor = a JSON Strong-elemének egy bekezdése
(`<p>`, `<p style="sub1">`, vagy bekezdésen kívüli szövegdarab), a forrás sorrendjében. Az első két sor `# GENERÁLT: …` és `# forras: …`
(a két nyers fájl és a kód hash-e), a harmadik a fejléc. Olvasás `split('\t')`. **Lexikai forrásréteg, nem study-adat:** keresési
találatból nem lehet közvetlenül study-sor (CLAUDE.md 2. szabály).

| Oszlop | Jelentés |
|---|---|
| `strong` | a JSON-kulcs `H` + 4 jegyre kitöltve (mint a `BDB_teljes_unabridged.tsv` `Strong_padded`-je). A JSON mind a 8 090 Strongja; a TSV 9 JSON-kulcs nélküli sora (F57: H0747, H4123, H4725; F72: H1753, H3367, H3848, H6433, H7560, H8065) **nincs** a táblában (a szövegük a lexikonból jött, amely szöveget nem ad; explicit hiány) |
| `bdb_id` | az illesztett BDB-szócikk (`BDB<n>`, a `BDB.lexicon` kulcsa); **üres**, ha a Strong illesztése `reszleges` / `sikertelen` / `csonk` (DT227 (a): explicit hiány, nem kitöltés) |
| `sorszam` | a bekezdés sorszáma a Strong-elemben (1-től; az 1. a cím) |
| `alszocikk` | a szócikken belüli jelöletlen alcímszó (`<p style="sub1">`, amely nem új BDB-szócikk) sorszáma; `0`: a fő címszó |
| `szakasz` | a homonima-szakasz római száma (`I`, `II` …; aranyminta 2.28 `szakasz`): a szócikk-eleji római fej, és ha a szócikk első római feje előtt nem volt szám-, betű- vagy törzsfej, és héber címszó követi, a további római fejek is (DT229 (a) (2), H6440; F185: a glossza előtti „I.” fő tagolás, `resz`); F185: a félkövér nélküli római szám a héber címszó előtt („I. מֶ֫לֶךְ noun”) is; üres, ha nincs |
| `resz` | a római számos fő tagolás (`I`, `II` …; aranyminta 2.28 `resz`, DT174): a szócikkön belüli római fej, ha nem homonima-szakasz (l. `szakasz`; pl. H3068, H8478) |
| `utvonal` | `<törzs>[.<nagybetű>]/<szám>/<betű>[/<zárójeles>]`, a hiányzó szint `-` (pl. `-/1/-`, `Qal/2/a`, `Hiph'il.A/1/a`); a törzsnév a szeletelő alakjában (`Pi'el`); különleges érték: `cim`, `fej` (a szócikk első bekezdése, és a fej utáni, jelölő nélküli bekezdés). Az alap a 2.28–2.29 formátuma, a #102 két bővítésével (nagybetűs csoport, zárójeles/görög szint). **Nincs kanonikus kulcsként befagyasztva** (DT190 🟡) |
| `jelolo` | `cim` \| `fej` \| `point` (félkövér szerkezeti fejjel nyíló bekezdés) \| `bekezdes` (fej nélküli bekezdés a szócikk belsejében: az útvonal az előzőé) \| `alcimszo` \| `section` / `remarks` (a lexikon osztálya; elsőbbséget kap a `point` előtt, az útvonal és a `jel` ilyenkor is a fejet írja le) |
| `jel` | a bekezdés elején álló félkövér fej a forrás alakjában (`1`, `2. a.`, `Hiph`il A.`, `II.`); üres, ha nincs |
| `gyakorisag` | a bekezdés `<sub>` számai vesszővel, a forrás sorrendjében (a gyakoriságszám; a `_convert_bdb.py` ezt `_N` alakban a szövegbe írta) |
| `szoveg` | a bekezdés sima szövege a `jel` után, a `_convert_bdb.py` tisztításával, egy eltéréssel: a `<sub>` kimarad. **A javított szöveg** (F241-BDB1: a nyers JSON szövege a beolvasztott javításokkal; a javított sor `eredet`-e `javitott:…`) |
| `illesztes` | a Strong illesztési kategóriája (a `bont.py` docstringje): `egyezik` (az első bekezdés szócikk-kezdet, és minden szegmens szólefedése mindkét irányban ≥ 0,90) \| `szocikk_resze` (a JSON-szegmens ≥ 0,90-re a szócikkben, de a szócikk más Strongok részét is hordozza; `bdb_id` kitöltve) \| `reszleges` \| `sikertelen` \| `csonk` (a JSON-elem csak a cím folytatása) |
| `forras` | `DictBDB.json:<JSON-kulcs>#<blokkindex>`; a blokk a bontó blokkja: a bekezdésen belüli (és a bekezdés végi) valódi félkövér fej új blokkot nyit (DT229 (a) (3)), ezért egy JSON-bekezdés több blokk is lehet |
| `forras_hash` | a bekezdés nyers HTML-jének SHA-256-ja, 16 jegy (az elavulás jele) |
| `proveniencia` | `scope=<Strong> \| forras=bdb_jelolt/bont.py (fejléc) \| ts=<nap>`; a bemenetek és a kód hash-e a `# forras:` fejlécsorban (a 2.29 mintája) |
| `belso_fejek` | F185 (DT727 (a), orkesztrátori döntés, 2026-11-10): a bekezdés **közepén** álló, félkövér nélküli fejek (a sort nem vágják; a `sorszam` és a rá kulcsolt fordítások változatlanok): `<eltolás a szoveg-ben>\|<jel>\|<útvonal>`, `;`-vel elválasztva; az útvonal a fej utáni állapot, a következő sorok ebből öröklődnek, a sor `utvonal`-a a sor eleji állapot. Csak a sorrendben várt fej (a következő betű / szám; „1” törzsállapotban, „a” számállapotban), írásjel után, utaló vagy rövidítő szó nélkül; a mid-bekezdés törzsnév mondatvég vagy „—” után, héber alak vagy alaktani szó előtt; a kereszthivatkozással tapadt betűfej („3b, c. c.”); és a 2.31 `jelolo_hianyzik` kézi sorai a horgony-sorban. Üres: nincs ilyen fej |
| `eredet` | F241-BDB1: a sor szövegének eredete: `nyers` (az import szövege, javítás nélkül) \| `javitott:<osztály>[,<osztály>…]` (a sorba beolvasztott javítások osztályai, ábécérendben: `hivatkozas` (F34/F46 hivatkozás-javítás), `hivatkozas_kezi` (kézi vers- és könyvnév-javítás, DT381 (a)), `pe_mem`, `res_dalet`, `betu` (a pe/mem, ill. rés/dálet betűjavítás alak szerint kiterjesztve), `heber_sorrend` (a Biblia által igazolt héber szórend, DT445), `atiras`, `zarojel`, `jelolo_hianyzik` (szerkezeti: a forrásban hiányzó jelölő), `maqqef` (a rafe vagy álef helyén igazolt maqqéf), `rokon_szo` (a kiesett arab, etióp szó)); a javítás oka az import-naplóban és a git-történetben. Új javítás: a `szoveg` szerkesztése és az osztály felvétele ugyanabban a commitban |
| `folytatas` | F241-KI23.21: a hamis szakaszhatár jele: üres (önálló szakasz) \| `zarojel` (a sor az előző szöveg nyitva hagyott zárójelét zárja) \| `utalas` (a sor egy hivatkozás jelével nyit: „see … / 6)”). A jelölt sor az előző sor folytatása: a szöveg, a sorszám és az útvonal cellája változatlan, a fogyasztó az `eszkozok/bdb_folytatas.py` függvényeivel fűzi össze. Mindig az utolsó oszlop. Jelhez szövegbeli bizonyíték és második tanú kell, és egyik felelő tanú sem mondhat ellent (`eszkozok/bdb_jelolt/folytatas_jelolt.py`; az ellentmondó, de olvasva folytatásnak talált sorok: `naplok/F241_KI23_21_JELOLES/olvasott_folytatas.tsv`, ezek a szerkesztő jóváhagyásával jelet kapnak, a lista zárt: darabszám, lenyomat, szöveg-hash); a tanú nélküli, a listán kívüli ellentmondó és a vegyes sor név szerint nyitva áll (`eszkozok/bdb_jelolt/folytatas_lista.tsv`). Az oszlopot a KI23.21 beírása vette fel; hiányzó oszlopnál egy sor sem folytatás |

Kulcs: `strong` + `sorszam` (egyedi; a `strong` + `bdb_id` + `utvonal` a jelöletlen bekezdések miatt nem egyedi — a DT190 kulcsához ez döntendő).
Állapot (F107.29, 2026-10-18): 36 621 sor; illesztés: `egyezik` 7 916, `szocikk_resze` 30, `reszleges` 94, `sikertelen` 15, `csonk` 35 Strong. A fej-felismerés szabályai (DT229 (a)): a fejet közvetlenül „)”, „,”, „;”, „]” követi → hivatkozás, nem fej; a homonima-szakasz (`szakasz`); a bekezdésen belüli fej (előtte „.”, „—”, „:”, „;” vagy „,”, utána nem „)”, „,”, „;”, „.”, „]”, törzsnév után nem szám; a bekezdés végén csak ha a következő blokk fejjel nyit); a szóköz nélküli kombinált fej („1.a.”) két token A negyedik szabály (DT230 (a), F107.29): a JSON blokk eleji feje hivatkozás, ha a `BDB.lexicon` ugyanazon szócikkében ugyanez a fej a szövegen belül, hivatkozó szó után áll; a fejsorbeli törzsnév („verb Pa`el”) a törzsállapot. Mérés (F107.29): aranyminta 411 / 425 (96,7%), a `forras_hiba` nélkül 411 / 416 (98,8%, elfogadva: DT233; a maradék: N-F107c), seed-101 9 / 13 (9 / 10), korpusz 85,4% (`naplok/F107_BDB_JELOLT_SZOVEG_naplo.md` 2.3, 4.5, 4.8).

**Szócikkhatár a zárójel-töredéknél (F202.2; N147, N103):** a rövid (< 4 ujjlenyomat-token) blokk, amely az előző bekezdés nyitva
maradt zárójelét zárja („(compare | Niph`al )”, H3988; „(compare מַלְכוּת | 2, מַמְלָכוּת 3).”, H4467), az előző szócikk része, nem a
következő szócikk-kezdeté (a kettévágott szócikk-kezdet összevonása, DT-F107e (b), korábban a töredéket a következő szócikkhez
vitte). Érintett: 7 Strong (H3952, H3988, H4467, H4468, H5973, H7704, H8018; a H8018 illesztése `reszleges` helyett `egyezik`); teszt:
`teszt_bont.F202Szocikkhatar`.

### 2.31 `bdb_forras_jelolt.tsv` — a BDB-szöveg nem javított, gyanús helyei (F107; F241-BDB1)

**Jelölt, nem javítás.** A `bdb_forras_javitas.tsv` (a 2026-12-22-ig élő javítótábla) megszűnt: a javításai a 2.30 `szoveg`-ében állnak, a
tábla és a készítője archív (`archivum/bdb_egyreteg/`, a teljes régi sémával a `forras_javit.py` docstringjében). Itt csak az maradt, amihez
nincs igazolt javítás. **Megjelenítő és lapgenerátor nem olvassa**; a hibaszámlálók igen. Javítás: a 2.30 `szoveg` szerkesztése, és az itteni sor törlése
ugyanabban a commitban. Oszlopok: `strong`, `sorszam` (a 2.30 kulcsa), `bdb_id`, `hiba` (`heber_sorrend` | `pe_mem` | `res_dalet` | `atiras`), `szo_sorszam`,
`elofordulas` (a nyers szöveg szerint), `forras_alak` (a gondozott szövegben álló alak), `javitott_alak` (üres vagy javaslat), `allapot`
(`jelolt_marad`: nem eldönthető, **nyitott maradék** | `valodi_mem`, `valodi_sorrend`: a forrás alakja helyes), `indok`, `proveniencia`, `tanu`.
Állapot (F241-KI23.9, 2026-12-23): 20 000 `jelolt_marad`, 2402 `valodi_mem`, 82 `valodi_sorrend`. A `valodi_sorrend` csak akkor áll, ha a hivatkozott vers a TAHOT-ban **egész szavakként** igazolja a forrás rendjét (`naplok/BEOLVASZTAS/bdb_pr/valodi_sorrend_proba.tsv`). A `hiba` itt a visszaállított, igazolatlan cserék osztálya is lehet (`hivatkozas`, összetett ok).

### 2.32 `bdb_szakasz_hu.tsv` — a kész magyar BDB-fordítás illesztése a szakaszokhoz (F107, FELADATOK #107, 7. lépés)

**Generált** (`python eszkozok/bdb_jelolt/hu_illeszt.py --ts <nap>`; kézzel nem szerkeszthető; `--ellenoriz`; teszt: `teszt_bont.py`, `teszt_hu_illeszt.py`; **kapu: `ellenoriz.py` 26. szabály**, SÉRTÉS, ha a tábla törzse — a fejléc és a `proveniencia` `ts=` része nélkül — eltér a mai generálástól, vagy BDB-fordítású Strong hiányzik belőle; F123.BDBILL, DT574). A kész
magyar BDB-fordítás (`adat/forditasok.tsv` BDB-sorai Strongonként a közös összefűzőn át, 2.14 — F128 előtt: az utolsó nem üres `forditas_hu`, a mai adaton azonos eredménnyel; **a fájl nem íródik**, az a #38-é)
szakaszhatárai a szakasztábla (2.30) soraihoz illesztve, a #38 szakaszonkénti fordításának (DT181 (b)) előkészítéseként. Soronként a
szakasztábla egy sora (csak a lefordított Strongok). Első két sor `# GENERÁLT` / `# forras` (a bemenetek és a kód hash-e), a harmadik a
fejléc. Olvasás `split('\t')`.

| Oszlop | Jelentés |
|---|---|
| `strong`, `sorszam`, `bdb_id`, `szakasz`, `resz`, `utvonal`, `jel` | a 2.30 sora (kulcs: `strong` + `sorszam`) |
| `kategoria` | `szakasz` (szakaszonként fordított Strong, F123.BDBILL, DT573: a sor magyar szövege a saját `sz<sorszam>` fordítássora, sorszám szerint 1:1-ben; csak ha igazolt — a felhasznált `sz<n>` sorszámok halmaza = a Strong szakaszainak sorszámai, és minden `sz<n>` `forras_hash`-e = a szakasz javított szövegének SHA-1-e, `szakasz_bemenet.szakaszok`; ilyenkor a lenti négy kategória nem fordul elő a Strongnál, és a cím is saját szöveget kap) \| `illeszkedik` (a sor összes fej-jelölője — szám, betű, római, zárójeles, törzsnév — sorrendben megvan a magyarban) \| `horgonnyal` (a jelölő nem illeszkedett, de a sor szövegének első fejezet:verse a magyarban az előző és a következő illesztett szakasz között megvan; a szakasz a sor saját jelölőjének ott álló utolsó előfordulásától, ennek híján a megelőző mondathatártól indul) \| `elakad` (egyik sem: a sor magyar szövege az előző szakaszban van) \| `jelolo_nelkul` (a sornak nincs fej-jelölője: cím, fej, fej nélküli bekezdés, alcímszó — az előző szakaszban halad; a fej a magyar szöveg elejét kapja) |
| `horgony` | `szakasz`: `sz<n>`; `illeszkedik`: a jelölők (pl. `2 a`, `T:Qal`); `horgonnyal`: a fejezet:vers; `jelolo_nelkul` szócikkfejnél (F202.1, N147): a forrás címszó-előtagja (a homonimaszám, a `[`, az első héber szó: `II. רַע`, `[מָּצַץ`), amelynél a fej magyar szövege kezdődik; különben üres |
| `hu_kezdet`, `hu_hossz` | a szakasz kezdete és hossza a `forditas_hu`-ban (karakter; szakaszos Strongnál a közös összefűző szövegében, a `sz<n>` sorok egy szóközzel); üres, ha a sornak nincs saját szakasza |
| `szoveg_hu` | a magyar szakasz (a sor horgonyától a következő horgonyig, a széleken szóköz nélkül); üres, ha nincs saját szakasza |
| `forditas_forras_hash` | a fordítássor `forras_hash`-e (a TSV `Teljes_szocikk` SHA-1-e a fordításkor): az elavulás jele (DT231 (d): addig a változatlan TSV-hez kötött). **Szakaszonként fordított Strongnál** (F128, DT291 (a): a magyar szöveg a közös összefűzőből, 2.14): a token nélküli forrásnézet (`szakasz_bemenet.nezet`, a szakaszok javított szövege egy szóközzel) SHA-1-e |
| `proveniencia` | `scope=<Strong> \| forras=bdb_jelolt/hu_illeszt.py (fejléc) \| ts=<nap>`; `szakasz` sornál `(fejléc; sz<n> 1:1)`; szakaszos, de nem igazolt Strongnál `(fejléc; szakaszos fordítás, 1:1 nem igazolt: <ok>)`; a címszónál kezdődő szócikkfejnél `(fejléc; szócikkfej a címszónál)` |

**Szócikkhatár (F202.1, C1; N147, N100, K56).** A horgonyos illesztésben a jelölő nélküli szócikkfej (a sor `bdb_id`-je más, mint az előző soré) a magyar szövegben a forrás címszó-előtagjánál kezdődik: az előző és a következő illesztett pozíció között keresve (a következő fej csak az előző fej horgonya után), több találatnál az első tagolásjel („. ”, „; ”, „) ”, „— ” …) utáni, különben az utolsó. Ha a forrássor nem héber címszóval nyit, vagy a magyarban nincs meg, a sor szöveg nélkül marad, és az `ellenoriz.py` 27. szabálya jelenti. A tételes `SZOCIKKHATAR_KEZI` (F182, DT761) üres: a három HAMART-tételt az általános szabály bájtra azonosan vágja. Mérés: a szócikkhatáron át elnyelt sor (`hu_illeszt.szocikkhatar_jelentesek`, minden Strongra) 316 / 191 Strong → 13 / 7 (a 2.30 töredék-javítása után 4 / 3, F202.2); felső korlát: `teszt_hu_illeszt.SzocikkhatarValos`.

**A határ két tanúja (F241-KI23.21).** A jelölő-illesztés után a generátor (`hu_illeszt.tanus_hatarok`) a teljes szócikken egymáshoz illeszti az angol és a magyar szöveg igehelyeit (fejezet:vers) és héber szavait. Az a határ, amely a két szomszédos tanú közti részen kívül esik, vagy hiányzik, pedig a sor új szócikket vagy útvonalat nyit, a sor saját jeléhez, ill. a szócikkfej címszavához kerül, ha az ott egyértelmű (a `proveniencia` jelzi: `határ az igehelyek és a héber szavak szerint`); különben a szöveg a helyén marad, név szerint nyitva (`HATAR_KIVETEL`). Kapu: `python eszkozok/bdb_jelolt/hu_illeszt.py --hatar-kapu` (üres cella új szakasznál, másik szakaszba csúszott igehely vagy héber szó); lista írás nélkül: `--hatar-lista UT`. Az azonos szócikk és útvonal alatti üres folytatássor nem hiba: a szövege az előző sorban áll, a fogyasztó a szakaszt összefűzi.

Állapot (F107.38, 2026-10-18; DT232 (d): a magyar jelölő-felismerés bővítése az illesztőben — törzsnév mindkét oldalon a bontó törzslistájából, a forrás alakjában, a magyaros alakokkal és a raggal, kulcs a kanonikus név (`Hithpa'el`, `Pe'al`); betű j-től csak tagolásjel után, a szám utáni „k.” nem; a kérdőjel utáni szám): 674 Strong, 9 664 sor; soronként `illeszkedik` 6 395, `horgonnyal` 202, `elakad` 606, `jelolo_nelkul` 2 461 (F107.34: 6 210 / 271 / 618 / 2 565). Strong-szinten a kapu szigorú illesztőjével (a kapu regexei, mint a kiinduló mérés) változatlanul `illeszkedik` 380, `tagolatlan` 94, `elakad` 200 (kiinduló: 355 / 89 / 230); horgonnyal kiegészítve `illeszkedik` 409, `horgonnyal` 85, `elakad` 98, `tagolatlan` 82 (F107.34: 385 / 105 / 101 / 83). A maradék `elakad` Strongok a #38 következő adagjában szakaszonként újrafordítandók (DT232 (c); lista: N-F107b, `naplok/F107_BDB_JELOLT_SZOVEG_naplo.md` 7.1); kézi illesztés nincs.

Állapot (F123.BDBILL, 2026-11-03; DT573): teljes újragenerálás a szakaszos fordítás után — 8 090 Strong, 36 621 sor (a 8 099 lefordított Strongból 9 nincs a szakasztáblában); soronként `szakasz` 29 311 (7 514 Strong, mind igazolt, nem igazolt 0), `illeszkedik` 5 211, `jelolo_nelkul` 1 988, `horgonnyal` 111, `elakad` 0. A mérés: `naplok/F123_BDBILL_meres.md`.
---

### 2.33 `motivum_kapcsolatok.tsv` — motívum–motívum kapcsolatok (F127, FELADATOK #127, DT277)

Kulcs: `id_a` + `igehely_a` + `id_b` + `igehely_b`, **rendezett párként** (`id_a` < `id_b`
betűrendben). Szimmetrikus: a sor mindkét motívum lapján megjelenik (generált „5/b.
Kapcsolódó motívumok” blokk, DT277 (α)). Más tengely, mint a `kapcsolatok.tsv` (2.3, a
motívumon belüli igehely-párok); a 4. szakasz névütközése ugyanezt mutatja. **Minden sor
mögött `beépítve` motívumközi jelölt áll** a `jeloltek.tsv`-ben (2. szabály; `ellenoriz.py`
2/b.): a `dontes_ref` arra a sorra mutat, és a pár egyik oldala a jelölt `id`/`igehely`-e, a
másik a `cel_id`/`cel_igehely` egyik eleme.

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `id_a` | motívum-id | ✔ | |
| `igehely_a` | `IGEHELY` | ✔ | |
| `alpont_a` | alpont-azonosító | | DT277 (C): csak létező alpont-azonosító (ma egy sincs: az alpont adatosítása a #123 ALVIL-001-ciklusáé vagy külön séma-tételé); üres = a motívum egésze. |
| `id_b` | motívum-id | ✔ | |
| `igehely_b` | `IGEHELY` | ✔ | |
| `alpont_b` | alpont-azonosító | | Mint az `alpont_a`. |
| `tipus` | zárt | ✔ | `szomszédos` (ugyanabban a fejezetben vagy beszédben áll) \| `közös_igehely`. A `tematikus` a DT277 szerint most nem része a készletnek. |
| `funkcio` | szabad szöveg | | |
| `bizonyossag` | zárt | ✔ | `magas` \| `közepes` \| `alacsony`. |
| `pardes_szint` | `PARDES_SZINT` | | |
| `indoklas` | szabad szöveg | | A mért szomszédság; a közös fejezet vagy szókészlet önmagában nem bizonyít szándékos utalást. |
| `dontes_ref` | szöveg | ✔ | `jeloltek.tsv;<id>;<igehely>;motivumkozi;<cel_id>` — a döntést hordozó jelölt-sor kulcsa. |
| `proveniencia` | `PROVENIENCIA` | ✔ | |

### 2.34 `thayer_szakaszok.tsv` — a Thayer jelölt szövegrétege, szakaszonként (F132, FELADATOK #132, DT327–b)

**Generált, majd javítva** (`python eszkozok/thayer_jelolt/bont.py --ts <nap>`; kézzel nem szerkeszthető). F241-KI23.4 óta a
`szoveg` mezőbe a közös beolvasztón jóváhagyott javítások (és a 2.38 beszúrásai) is bekerültek (napló:
`naplok/BEOLVASZTAS/thayer/naplo.tsv`), ezért a tábla nem egyezik a bontó kimenetével: a `--ellenoriz` eltérést jelez, a bontó
beolvasztott táblát nem ír felül; a nyers egyezés próbái (`eszkozok/thayer_jelolt/teszt_bont.py`) a bontó kimenetén mérnek. Forrás (DT327 (b), felhasználó, 2026-10-25):
**a szerkezet** (bekezdéshatár, fej, útvonal) a `konkordancia/lexikonok_nyers/Thayer.lexicon`-ból (`Lexicon(Topic, Definition)`, HTML;
a formázási réteg licence nem tisztázott, ezért innen csak szerkezet és azonosító jön, szöveg nem); **a szöveg** a
`konkordancia/Thayer_teljes.tsv` `Teljes_szocikk`-jéből, illesztéssel (a szakasz szövege a TSV-szöveg szelete). Egy sor = a szócikk egy
**szakasza**: egy bekezdés — a `<p>`, `</p>`, `<div>`, `</div>` jelölők közötti, címkék nélkül nem üres HTML-darab, a forrás sorrendjében (a
forrásban helyenként egymásba ágyazott vagy lezáratlan `<p>` áll, ezért a határ a jelölő) —, vagy (F186 K1) a bekezdésnek egy
bekezdésen belüli fejnél kezdődő része (a szakaszok szövege bekezdésenként összefűzve a bekezdés szövege). **Összevonás (F186,
ELLENOR_F186_2 1–2.; `bont.osszevon`):** az egymást követő, azonos útvonalú szakaszok (a `cim` kivételével) egy szakasszá
vonódnak, ezért **egy sor több bekezdést is átfoghat** (pl. a fej utáni örökölt bekezdés, a hamis bekezdés-eleji fej töredéke);
a nyers HTML-t a `bont.OSSZEVONO` (`\n<p>\n`) köti (a sima szövegben szóköz, a `</ref>` utáni folytatás-lánc nem fut át
rajta), a `jel` az első tagé, a szöveg a tagok szövegének szóközzel fűzött egymásutánja. Az összevonás előtti nézet:
`bont.szerkezet(…, osszevonas=False)`. Az első két sor `# GENERÁLT: …` és `# forras: …` (a két
bemenet és a kód hash-e), a harmadik a fejléc. Olvasás `split('\t')`. **Lexikai forrásréteg, nem study-adat:** keresési találatból nem
lehet közvetlenül study-sor (CLAUDE.md 2. szabály).

| Oszlop | Jelentés |
|---|---|
| `strong` | `Strong_padded` (`G0012`); a lexikon `Topic`-ja (`G12`) az `eszkozok/thayer_jelolt/kulcs.py` `strong_pad` függvényével normalizálva (DT328 (4): egyetlen függvény) |
| `sorszam` | a szakasz sorszáma a szócikkben (1-től; az 1. a cím). Az F186 óta a bekezdésen belüli fej új szakaszt nyit, ezért az érintett szócikkekben a későbbi szakaszok sorszáma eltolódott (a tételes lista: `naplok/F186_jelentes.md` 9.5) |
| `utvonal` | `<felső>/<szám>/<betű>`, a hiányzó szint `-` (pl. `-/1/-`, `II/1/a`, `A.I/2/-`); a felső szint a nagybetűs fej (`A.`, sima szöveg, csak a sorban következő betű) és a római fej (`<span class="lexheading">I.</span>`) ponttal; különleges: `cim` (a `<b>G… — …</b>` címsor; újabb címsor a fejállapotot törli), `fej` (a cím után, az első fej előtti bekezdés). Fej nélküli szakasz az előző útvonalát örökli |
| `jel` | a szakasz elején álló fej a forrás alakjában (`1.`, `a.`, `I.`, `A.`, a bekezdésen belüli fejnél `a:` is); üres, ha nincs. **Bekezdés eleji fej** (`bont.fej_felismer`): a félkövér szám/betű, a római `lexheading`, a sorban következő nagybetű; nem fej a félkövér jelölő, amelyet „)”, „,”, „;”, „]”, kettőzött betű („bb.”) vagy „at the end)”, „above)”, „below)” követ — a forrás kereszthivatkozás közepén tört bekezdést (F186 K2, K2b; G4151 „**b.** bb.;”, G1909 „**c.**)):”, G1519 „**d.** at the end):”). F203 (N126): betűjelölőnél nem fej továbbá, ha (K2c) szám vagy felsorolt utalás („and d.”) követi, vagy az utána álló első 80 nem címke karakterben, a kettőspont előtt, a bekezdésben nem nyitott „)” áll („**d.** Br. an d. Gal., p. 194ff):”, „**b.** (aa.)),”); és (K2d) ha az első fej előtti bekezdés vége felé nyílt kerek zárójel még nyitva van, és a következő három bekezdés egyikében lezárul (zárójeles etimológia, G0536 „(from ἀπάρχομαι: **a.** … **b.** …)”). Számjelölőre a K2c (3) és a K2d nem vonatkozik (`bont.hamis_fej`). **Bekezdésen belüli fej** (F186 K1, `bont.belso_fejek`; az F132 M1 feltevése, hogy ilyen nincs, csak a félkövér fejre igaz): a kisbetű (`a.`, `a:`, `i.:`) vagy a szám (`2.`) a bekezdés belsejében, ha a sorrendben várt következő jelölő (betű: az aktuális utáni — i után k is, a Thayer a „j”-t kihagyja (K1c) — vagy `a`; szám: az aktuális utáni vagy `1`), és nem hivatkozás vagy rövidítés: betűnél utána nem áll szám, egybetűs (kis- vagy nagybetűs) rövidítés („a. d.”, „i. e.”, „d. N. T.”), „below/above/at the end”, „)”, „,”, „;”, és nem a bekezdés vége; előtte nem számjegy, „§”, „(”; az előző szó nem rövidítés vagy utalás („cf.”, „see”, „p.”, „an”, római szám …; a „Rec.” F203 óta nem kizáró, K1d); nem felsorolt utalás („1 a. and c.”); és nincs nyitott zárójelen belül (K1b: a „,” és a „to” előzmény a második kör óta nem kizáró, „applied to a. the O. T. prophets”); számnál előtte mondatzáró írásjel és szóköz, utána szóköz és szó áll, de nem római szám, és a szám előtti szó nem egybetűs rövidítés („c. 1.”, „N. 1.”). Mérés: `naplok/F186_jelentes.md` |
| `szoveg` | a bekezdés szövege a `jel` után, a `Thayer_teljes.tsv` szövegéből (a szóközök összevonva, tab nélkül); `sikertelen` illesztésnél üres (explicit hiány). A 2.38 `beolvasztva` beszúrásai és a KI23.4 javításai benne állnak; a `javitva` beszúrás nézet (`thayer_bemenet.szakaszok`) |
| `illesztes` | a Strong illesztési kategóriája: `egyezik` (a bekezdések szóközök nélküli szövege sorban, hézag és maradék nélkül kiadja a TSV szövegét) \| `javitassal` (így van, de csak a 2.38 `javitva`/`beolvasztva` sorainak beszúrásával: a határok pontosak; DT333 (2)) \| `reszleges` (nem így: a határok a difflib egyező blokkjain át vetülnek a TSV-szövegre; a szöveg közelítő) \| `sikertelen` (a TSV-ben nincs ilyen Strong) |
| `forras` | `Thayer.lexicon:<Topic>#<sorszam>` (a szerkezet helye; a `#` után a szakasz sorszáma) |
| `forras_hash` | a szakasz nyers HTML-jének SHA-256-ja, 16 jegy (az elavulás jele) |
| `proveniencia` | `scope=<Strong> \| forras=thayer_jelolt/bont.py (fejléc) \| ts=<nap>`; a bemenetek és a kód hash-e a `# forras:` fejlécsorban (a 2.29 mintája) |

Kulcs: `strong` + `sorszam`. Állapot (F203, 2026-11-11): 5 426 Strong, **17 220 sor** (a K2c/K2d hamis fejek az előző szakaszba
olvadnak, a K1d belső fejek nyitnak; 64 Strong változott; mérés: `naplok/F203_jelentes.md`). Az F186 utáni állapot (az összevonás után, 2026-11-10): 17 261 sor (17 093 bekezdés + 224 bekezdésen belüli fejnél
nyíló szakasz, 152 Strongban, − 56 összevont szakasz, 44 Strongban); illesztés változatlan. Az F132.11-es állapot (2026-10-25): 5 426 Strong, 17 093 sor; illesztés: `egyezik` 5 411, `javitassal` 15,
`reszleges` 0, `sikertelen` 0; fejes szócikk 1 687. A 15 `javitassal` Strong mindegyikében a `Thayer_teljes.tsv` egy összefüggő
szövegrészt elveszít (összesen 2 715 karakter szóközök nélkül, a G4151-ben 18), jellemzően egy `πρωι` / `νοι` / `Νινευι` alak után (a
TSV-konverzió hibája); a javítótábla nélkül ezek `reszleges`-ek (F132 M1). A kezelés: DT333 (2), 2.38. A `# forras:` fejlécsor a
javítótábla hash-ét is hordozza (a bontó csak a határokhoz olvassa).


### 2.35 `thayer_vers_jelentes.tsv` — a Thayer igehely-hivatkozásai jelentésponthoz kötve (F132, FELADATOK #132, DT328 (2))

**Generált** (`python eszkozok/thayer_jelolt/vers_jelentes.py --ts <nap>`; kézzel nem szerkeszthető; azonos bemenettel és `--ts`-sel
bájtra azonos, a `--ellenoriz` és az `eszkozok/thayer_jelolt/teszt_vers_jelentes.py` ellenőrzi). A `Thayer.lexicon` minden
`<ref onclick="bcv(k,f,v)">` hivatkozására egy sor (**`bcv`-sor**), a szócikkön belüli sorrendben, és minden jelöletlen
folytatásra egy sor (**folytatás-sor**). A két sorfajta eredete különbözik. A `bcv`-sor igehelye a forrás gépi attribútuma, tehát —
a BDB-vel (2.29) szemben — nincs szövegből visszafejtés, öröklött könyv és okkód. A folytatás-sor viszont a BDB-hez hasonlóan
szövegből visszafejtett: a forrásban jelöletlen folytatás („Act 9:14,21; 22:16”: csak a 9:14 `bcv`) a #131 javítóköre óta
(ELLENOR_SZOTARI_GERINC 2., 2026-10-28; DT384, a 2.29 DT382 (A) párja) **sor**, a vers a szövegből jön, a könyv (és `,v`-nél
a fejezet) a lánc előző tagjától öröklött:
a lánc közvetlenül a `</ref>` után indul (`,v` ugyanabban a fejezetben, `; c:v` ugyanabban a könyvben), a verstartomány (`-v`)
nincs kibontva, és a lánc megszakad, ha a szám után kettőspont vagy könyvnév + szám jön („, 34:”, „, 2 Esdr. 10:2”); a nem
`</ref>` után álló számsor („Cyril 7, 1, 35”) nem sor. A folytatás-sort a `proveniencia` forrás-mezője jelöli
(`(fejléc, folytatas)`). **Lexikai index, nem study-adat** (CLAUDE.md 2. szabály). Az első két
sor `# GENERÁLT: …` és `# forras: …`, a harmadik a fejléc. Olvasás `split('\t')`.

| Oszlop | Jelentés |
|---|---|
| `strong` | `Strong_padded` (a `thayer_jelolt/kulcs.py` szerint) |
| `sorszam` | a hivatkozás sorszáma a szócikkben (1-től; a 2.29 `sorszam`-ja) |
| `szakasz` | a hivatkozást tartalmazó szakasz `sorszam`-a a `thayer_szakaszok.tsv`-ben (2.34; a `strong` + `szakasz` oda mutat). Az F186 óta a szakasz a bekezdésen belüli fejnél is kezdődhet, így a hivatkozás a bekezdésen belül nyitó pontra mutat (a `teszt_vers_jelentes.py` `Aranyminta` osztálya ellenőrzi, hogy a `szakasz` útvonala a sor útvonala) |
| `konyv` | `bcv`-sor: a `bcv` könyvszáma (1–66) a `Konyv_normalizalo_tabla.tsv` k-adik adatsorának `Magyar rövidítés`-e (`1Móz`, `Mt`, `JSir`); folytatás-sor: a lánc előző tagjától öröklött könyv |
| `fejezet`, `vers` | `bcv`-sor: a `bcv` fejezet- és versszáma, változatlanul; folytatás-sor: a vers (és `; c:v`-nél a fejezet) a `</ref>` utáni szövegből visszafejtve, `,v`-nél a fejezet öröklött; a sor jelölése a `proveniencia` `folytatas`-a |
| `karoli_vers` | a Károli-vers a `Karoli_1908.tsv` `Igehely` kulcsa szerint (a Siralmak ott `Sir`); **üres, ha nincs ilyen kulcs** (kitöltés és átkulcsolás nélkül), és üres a nem bibliai mű hivatkozásánál (F203, N124: a hivatkozás egy `(cf. Ascensio Isa. …` kezdetű nyitott zárójelben áll, `vers_jelentes.NEM_BIBLIAI_MU`; a sor és a nyers koordináta marad, a `proveniencia` `nem_bibliai`; ma 3 sor, G0027). ÚSZ-helyen a számozás egyezik; az ÓSZ-hivatkozás (LXX-utalás, pl. `Zsolt 103:30`) LXX-számozása csak akkor látszik, ha a vers a Károliban nem létezik — a létező, de eltolt vers nem jelölt |
| `utvonal` | a `szakasz` útvonala (2.34) |
| `proveniencia` | `scope=<Strong> \| forras=thayer_jelolt/vers_jelentes.py (fejléc) \| ts=<nap>`; a jelöletlen folytatás sora: `forras=thayer_jelolt/vers_jelentes.py (fejléc, folytatas)`; a nem bibliai mű hivatkozása: `(fejléc, nem_bibliai)` (F203); a bemenetek és a kód hash-e a `# forras:` fejlécsorban |

Kulcs: `strong` + `sorszam`. Állapot (F132 M2, 2026-10-25): 63 953 sor (ÚSZ 58 266, ÓSZ 5 687); `karoli_vers` üres: ÚSZ 28, ÓSZ 12.
*(F131.8, 2026-10-28: 64 431 sor = 63 953 `bcv` + 478 jelöletlen folytatás, 150 szócikkben; ÚSZ 58 712, ÓSZ 5 719; `karoli_vers`
üres: ÚSZ 29 (+1: G3346 „Heb 7:12; 7:71”, a forrás versszáma), ÓSZ 12; 6 980 régi sor kapott más `sorszam`-ot; mérés:
`naplok/F131_thayer_folytatas_valtozas.py`.)*
*(F0.81 A1, 2026-11-30: 64 679 sor = 63 953 `bcv` + 478 jelöletlen folytatás + 248 jelöletlen szöveges Júdás-hivatkozás. **Filemon:** a forrásmodul a Filemon-hivatkozásokat tévesen Filippi 1:N-ként linkeli (`bcv(50,1,N)`, „Phi 1:20”; `bcv(57,…)` egyszer sincs); a generátor a TAGNT-tal dönt: ha a szócikk Strongja a Filemon N. versében áll és a Filippi 1:N-ben nem, a sor `Filem` (134 sor, `proveniencia`: `filemon_atkulcs`; a Strong vagy a szótő dönt); a Filippi 1:N-ben állónál marad (185), a nem eldönthető (51) marad Filippi, a lánc-tag a fej döntését örökli. **Júdás:** a „Jude 1:N” sima szöveg (242 kezdőhely + lánc = 248 sor, `proveniencia`: `szoveg_hivatkozas`); e sorok a szócikk `bcv`-sorai után kapnak `sorszam`-ot, hogy a meglévő sorok kulcsa (az aranyminta kulcsa) ne tolódjon.)*


### 2.36 `tiltott_fordulatok.tsv` — tiltott magyar fordulatok (F132, DT331; elv: DT241, F121 2a/2)

**Kézi tábla** (kézzel szerkeszthető; új tételt a fordítási javítások hoznak, a felhasználó döntésével). Szótárfüggetlen: a
BDB- és a Thayer-lánc közös kapuja, a `forditas_kapuk.py` **15. kapuja** (`15_tiltott`, gátoló; a `kapuk_futtat` és a
`kapuk_futtat_szakaszos` is futtatja). Olyan magyar szerkezetek, amelyek a fordítás kimenetében hibának számítanak
(tükörfordítás, hamis barát); a tétel **értelemhez kötött minta**, nem puszta szó (DT241: a „melléknév” nyelvtani értelemben
helyes). Találatnál a sor nem rögzül automatikusan, kézi ítéletre áll meg. Az első sor `#` megjegyzés, a második a fejléc.
Olvasás `split('\t')`.

| Oszlop | Jelentés |
|---|---|
| `magyar_alak` | a tiltott fordulat olvasható alakja (`melléknéven nevezni`) |
| `minta` | Python regex, kis/nagybetű-független (`re.IGNORECASE`), a fordítás nyers szövegén; csak az igei / értelemhez kötött szerkezetet fogja |
| `ertelem` | melyik értelemben tiltott (pl. „ige: nevet adni, más néven is nevezni”) |
| `helyette` | a javasolt alak (a terminológiai szójegyzékkel összhangban) |
| `indoklas` | miért hiba |
| `verzio` | a tétel verziója (`v1` …) |
| `proveniencia` | `manual (döntés: …; tétel: …)` — a felvételt elrendelő döntés és forrás |

Kulcs: `magyar_alak` + `verzio`. Állapot (F132, 2026-10-25): 2 tétel (a DT241 / F121 2a/2 első elemei: „melléknéven nevezni”,
„melléknevet adni”); a `forditasok.tsv`-ben a kapu 4 helyen talál, mind a G1941 két sorában (Thayer `teljes`, TBESG `1`; F121 2b/4),
a 98 nyelvtani „melléknév” sor nem találat. A tartalmat a #121 bővíti. *(F131.3.5, DT379: 3 tétel; a „melléknéven nevezni” és a „melléknevet adni” `helyette`-je v2 („elnevezni, nevezni”; „nevet adni”), új tétel: „nevet tenni valakire” — a találat a `forditasok.tsv`-ben csak a G1941 sorain: Thayer `teljes` és `sz3`.)*


### 2.37 `thayer_sigla.tsv` — a Thayer sigla- és rövidítéstáblája (F132, brief 2a/5)

**Félig kézi tábla.** A számoszlopokat és az új jelölt sorokat az `eszkozok/thayer_jelolt/sigla_gyujt.py --ts <nap>` írja a
`thayer_szakaszok.tsv` javított nézetéből (`thayer_bemenet.szakaszok`, a 2.38 beszúrásaival: a fordítónak átadott szöveg); a **besorolás kézi** (`tipus`, `jelentes`, `magyar_alak`,
`allapot`, `besorolas_proveniencia`), és az eszköz ezeket soha nem írja át (írás előtt összeveti, eltérésnél megáll); sort nem töröl (az eltűnt jelölt
`elofordulas = 0`). A `--ellenoriz` bájtra összevet. A besorolt sorokat a `thayer_jelolt/thayer_kapuk.py` **16. kapuja**
(`16_sigla`, gátoló) ellenőrzi a Thayer-fordításon; a besorolatlan sor nem gátol (JELZES). A tábla a #129 (BDB-kiadás)
rövidítésjegyzékének is mintája.

**A 16. kapu szabályai (F145, DT351/c; pontos leírás: `thayer_kapuk.py` docstringje).** A kapu a besorolt sor minden forrásbeli
előfordulására (a forrás-oldali keresés: önálló szó; az egybetűs sigla láncszabálya, F132.20, változatlan) megköveteli a cél-alakot
(`magyar_alak`; `változatlan` esetén a `forrasalak`) a fordításban, három tűréssel. **(a) Változatlan átvétel (egyedi kivétel, DT355 (b)):** nincs általános átvétel-kivétel semmilyen sigla-típusra (`rövidítés`, `antik szerző`, `modern szerző`, …): a fordítatlan `cf. Winers Grammar`, `Xenophon, Cyril 3, 3`, G0282 `by Philo in de temul.` és G4151 `in Philo's use of` SERTES. Az egyetlen kivétel a `thayer_kapuk.py` `ATVETEL_KIVETEL` állandójának soronkénti eleme (Strong, sigla, a változatlanul átvett ablak = a sigla szava + 3 szó): G0012, `Philo`, `Philo's Lehre von der` (J. G. Müller, *Philo's Lehre von der Weltschöpfung*, műcím; a prompt 5. szabálya: a műcím változatlan). Az az előfordulás mentesül, amelynek ablaka szerepel a kivételek között és szó szerint, szóhatáron kezdődően megvan a fordításban; a kapu hívása a Strongot nem adja át, ezért a (sigla, ablak) egyezés azonosít. Ha minden előfordulás mentesül, a sor nem ellenőrzött, és a kapu részletében „N sigla változatlan átvételben, nem ellenőrzött” áll; a többi előfordulás magyar alakját a kapu megköveteli. Új kivétel csak döntéssel vehető fel. **(b) Ragozás-tűrés:** a
legalább 4 betűs, nem `könyvrövidítés` típusú cél-alak szó elején kezdődik, de toldalékot elfogad (`Homérosztól`, `Platónnál`); a rövidebb
cél-alaknál (`Tr`, `WH`) és a `könyvrövidítés`nél a szóvég-határ marad. **(c) Számjegy-előtag:** a `könyvrövidítés` típusú sor cél-alakja számjegy
mögött is találat (`4Makk`, `2Makk`, a 11. kapu `normalizal.APOKRIF_ALIAS` alakja). Az első két sor `#` megjegyzés (a második: a bemenetek és a kód hash-e), a harmadik a fejléc.

| Oszlop | Jelentés |
|---|---|
| `forrasalak` | a sigla / rövidítés a forrás alakjában (`Rec.`, `WH`, `Winers Grammar`, `cf.`, `Macc.`) |
| `gyujtes` | a gépi gyűjtés szabálya: `minta` (a brief 2a/5 és az M0 7. pontjának megnevezett elemei) \| `kiadas_sigla` (az `R G L T Tr WH` sigla, ha legalább kettő sorban áll) \| `rovidites` (ponttal záruló szóalak, ≥ 10 előfordulás, ≥ 90%-ban ponttal) |
| `tipus` | **kézi:** pl. `kiadás-sigla`, `grammatika`, `antik szerző`, `modern szerző`, `rövidítés`, `könyvrövidítés`, `nem sigla`; üres: besorolatlan |
| `jelentes` | **kézi:** mi ez (pl. „Westcott–Hort kiadás”) |
| `magyar_alak` | **kézi:** a magyar kiadás egységes alakja; `változatlan`: a forrásalak marad; `nincs_egyseges`: nincs egységes magyar alak (több szerep, a szövegkörnyezet dönt; a 16. kapu nem ellenőrzi, az adatblokk így jelzi). `javaslat` és `besorolt` sorban **nem üres** (ELLENOR_F132 4. tétel, F132.21; teszt: `teszt_lanc.py` `test_tabla_sema`); `jelolt` sorban üres |
| `elofordulas`, `szocikk` | gépi: előfordulás és érintett szócikk a teljes Thayerben |
| `gerinc_elofordulas` | gépi: előfordulás a motívumok aktuális görög gerincszavaiban (`szolista.gerinc_strongok`) |
| `pelda` | gépi: az első előfordulás `<strong>:<sorszam>` (a 2.34 kulcsa) |
| `allapot` | `jelolt` (gépi, besorolatlan) \| `javaslat` (DT335 (3): modell-javaslat a `tipus`, `jelentes`, `magyar_alak` mezőben, **jóváhagyásra vár**; a kapu és az adatblokk besorolatlannak veszi) \| `besorolt` (kézi, a felhasználó jóváhagyásával; csak ilyen sort ellenőriz a 16. kapu; `nincs_egyseges`: a kapu nem ellenőrzi; üres `magyar_alak`: kitöltetlen besorolás, a kapu JELZES-ként jelenti, nem gátol) |
| `besorolas_proveniencia` | **kézi:** a besorolás (javaslat vagy jóváhagyás) proveniencia-sora; modell-javaslatnál `scope=adat/thayer_sigla.tsv (tipus, jelentes, magyar_alak) \| forras=manual — modell-javaslat (<tényleges modellnév>), nem lekérdezés: … \| ts=<nap>` (CLAUDE.md 1. szabály: nem lekérdezés, tehát `manual`); üres: besorolatlan |
| `proveniencia` | `scope=adat/thayer_szakaszok.tsv \| forras=thayer_jelolt/sigla_gyujt.py (fejléc) \| ts=<nap>`: a gépi oszlopoké (az eszköz minden futáskor írja) |

Kulcs: `forrasalak`. Állapot (F132.11, 2026-10-25; a javított nézeten): 255 jelölt (`minta` 31, `kiadas_sigla` 6, `rovidites` 218),
ebből 91 fordul elő a gerincszavakban; besorolt: 0 (az F132.9-es, nyers szövegen mért állapot: 254 / 90). F132.13 (DT335 (3)):
a 91 gerinc-jelölt mindegyike `javaslat` (`claude-opus-5-5`; magyar alak 22, `változatlan` 62, `nincs_egyseges` 7 — az F132.21 előtt üres —; a
terminológiai kulcsú sorok alakja a szójegyzéké); a jóváhagyás (`besorolt`) a felhasználóé, az M3 előfeltétele. A lista:
`naplok/F132_THAYER_SZAKASZ_naplo.md` F132.13. A terminológiai szójegyzék (2.15) 10 jelöltre már ad magyar alakot (`cf.` → `vö.`, `Sept.` →
`Septuaginta`, `i. e.` → `azaz`, `Plato` → `Platón` …), az elsőbbséget kap (az adatblokk jelzi). F132.19 (DT337 (a), a
KIRALY-001 G0813 → G0540): a gerincszavakban előforduló jelölt 90 (az `educ.` gerinc-előfordulása 0, `javaslat` marad).


### 2.38 `thayer_forras_javitas.tsv` — a `Thayer_teljes.tsv` szövegvesztésének javítótáblája (F132, DT333 (2); a 2.31 mintája)

**Generált** (`python eszkozok/thayer_jelolt/forras_javit.py --ts <nap>`; kézzel nem szerkeszthető; `--ellenoriz`; teszt:
`eszkozok/thayer_jelolt/teszt_bont.py`, `Javitas`). A DT327 (b) szerint a Thayer-szakasz szövege a `Thayer_teljes.tsv`-ből jön; ahol a
TSV a `Thayer.lexicon`-hoz képest egy összefüggő szövegrészt elveszít (a TSV-konverzió hibája), a hiányzó szöveg ebben a táblában áll,
**a nyers fájlok érintése nélkül**. A 15 sor F241-KI23.4 óta `beolvasztva`: a beszúrás a 2.34 `szoveg` mezőjében áll, a
szakasznézet (`thayer_bemenet.szakaszok`) és a lapgen B20 nem szúrja be újra; a teljes (nyers) szócikk nézete
(`olvaso_szerver/lekerdezesek.thayer`) és a bontó határkeresése a `javitva` és a `beolvasztva` sort is használja. A bontó (az
illesztés `javitassal`); a `javitva` sorral javított szöveg **nézet**: `eszkozok/thayer_jelolt/thayer_bemenet.szakaszok` (a fordítás bemenete, a
`forras_hash` alapja, a sigla-gyűjtés szövege). A hiányzó szöveg forrása a lexikon bekezdésének címkék nélküli szövege (`bont.sima`):
sima szöveg, szerkezeti jelölés nélkül. A címkét nem nyitó „<” (`bont.CSUPASZ`) mögötti szöveg is benne áll (F241-KI23.26, DT1340: a
szűrő korábban ezt is eldobta; 12 szakasz 16 helye és a G4404, G4406 címszóneve a 2.34-ben és a fordításban név szerinti engedéllyel pótolva,
napló: `naplok/BEOLVASZTAS/thayer_potlas/naplo.tsv`). A lexikonmodul saját címkéiben álló szöveg (címszónév, évszám, igehely) a többi helyen
ma is hiányzik: külön ok, `THAYER-MODULCIMKE-SZOVEG` (2.88). A név szerint javított TSV-szócikk (`forras_javit.TSV_JAVITVA`: G2671) nem lyuk. Első két sor `# GENERÁLT` / `# forras` (a két bemenet és a kód hash-e), a harmadik a fejléc.
Olvasás `split('\t')`. Egy sor = egy lyuk.

| Oszlop | Jelentés |
|---|---|
| `strong`, `sorszam` | a 2.34 sora (kulcs), amelybe a beszúrás esik; `jelolt_marad` sorban a `sorszam` üres |
| `hiba` | `tsv_szovegvesztes` (az egyetlen osztály) |
| `tsv_poz` | a beszúrás helye a `Thayer_teljes.tsv` `Teljes_szocikk` mezőjében (karakterindex: a lyuk előtti utolsó nem-szóköz karakter után) |
| `sor_poz` | a beszúrás helye a 2.34 sorának `szoveg` mezőjében (karakterindex) — a nézet ezt használja |
| `elotte`, `utana` | a sor `szoveg`-ének legfeljebb 20 karaktere a beszúrás előtt és után (igazolás: a nézet eltérésnél ValueError-ral megáll) |
| `javitott_alak` | a beszúrt szöveg: a lexikonbekezdés sima szövege a lyuk előtti utolsó nem-szóköz karakter utántól a lyuk utolsó karakteréig; `beolvasztva` sorban a 2.34-be írt alak |
| `hossz` | a beszúrt szöveg hossza szóközök nélkül |
| `allapot` | `javitva` (mindhárom gépi feltétel teljesül: a lexikon és a TSV eltérése egyetlen törlés egyetlen bekezdés belsejében; a beszúrással a Strong illesztése `egyezik`; a javított sor szóközök nélkül = a lexikonbekezdés szövege) \| `beolvasztva` (a `javitva` sor, amelynek szövege a 2.34 `szoveg` mezőjébe került; a generátor `BEOLVASZTOTT` kulcsai) \| `jelolt_marad` (nem teljesül: nincs javítás, a bontó `reszleges`-t ír) |
| `indok` | a döntés oka, magyarul |
| `proveniencia` | `scope=<Strong> \| forras=thayer_jelolt/forras_javit.py (fejléc) \| ts=<nap>` |

Kulcs: `strong` + `sorszam`. Állapot (F241-KI23.4): 15 sor, mind `beolvasztva` (F132.11, 2026-10-25: `javitva`) (G0260, G0575, G0846, G1100, G1909, G2675, G3536,
G3563, G4151, G4404, G4405, G4406, G4407, G5132, G5567), 3 084 karakter szóközök nélkül (a DT1340 előtt 2 715); `jelolt_marad` 0. A `Thayer_teljes.tsv`
változatlan.

---

### 2.34 `adat/karoli_modern/` — a modernizált Károli-szövegréteg (F96, FELADATOK #96, DT128, DT305, DT314)

A Károli 1908 modernizált rétege: helyesírás és igealak, a szókincs, a szórend, az írásjel és a betoldás-jelölés változatlan (DT128). **Generált, kézzel nem szerkeszthető**; a javítás a szabályban (`eszkozok/karoli_modern/helyesiras.py`, `igealak.py`, `igeragozas.py`) vagy a kivételtáblában (`KEZI`, `GYANU_KEZI`, `KIVETEL_LEMMA`) történik. Az 1908-as szöveg mellett áll, nem helyette. Olvasás `split('\t')`, írás `'\t'.join()` (a `csv` modul tilos). Az első sor `# GENERÁLT: …` (a bemenetek teljes sha256-ja, a mérés hivatkozása), az első nem-`#` sor a fejléc. A tokenizálás az `eszkozok/karoli_strong/tokenek.py` `tokenizal` függvénye: a `sorszam` ugyanaz, amelyen a #22 párosítás (`adat/karoli_strong/szavak_*.tsv`, 2.20) `sorszam`-a áll. **A réteg Strongot nem tárol és nem ellenőriz** (DT305); a Strong token-kulcson (`igehely` + `sorszam`) illeszthető, és a modernizálástól nem változik (DT314, K3b: a generátor igazolja, hogy a #22 minden Strongos magyar tokenjének kulcsa itt áll, azonos 1908-as alakkal). Mérés: `naplok/KAROLI_MODERN_meres.md` 4. (.1) és 5. (.2).

**Kiadott táblák (F96.3, `eszkozok/karoli_modern/karoli_modern.py`):**

`karoli_modern.tsv` — token-soronként a teljes Károli 1908 (599 367 token). Kulcs: `igehely` + `sorszam`.

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `igehely` | `IGEHELY` | ✔ | a `konkordancia/Karoli_1908.tsv` vers-kulcsa |
| `sorszam` | egész | ✔ | a token sorszáma a versben (`tokenizal`, 1-től); a #22 `sorszam`-a |
| `alak_1908` | szöveg | ✔ | az 1908-as token, ahogy a szövegben áll |
| `alak_modern` | szöveg | | a modern alak; **üres, ha a token kiesik** |
| `kieso` | zárt | | `osszevonva` (a különírt vonatkozó névmás „a”-ja: *a kik → akik*) \| `segedige` (a segédigei *vala*: *lebeg vala → lebegett*) \| üres |
| `kieso_gazda` | egész | | a kieső tokennél a gazdaszó `sorszam`-a (az összevont „a”-é a következő, a segédigei *vala*-é az előző token); a kereső ide köti a kieső token Strongját (DT314, #137) |
| `szabaly` | szöveg | | a cserét adó szabály(ok) `+`-szal (`karakter`, `neki`, `szoto_94`, `rea`, `jok`, `nevmas:…`, `ami:…`, `igealak:<jegy>`, `gyanu_kezi`, `kotohang_mult`, `mult_E1_targyas`, `ok_birtokos`, `kivetel`, `token_kivetel`, `igealak_kezi`, `gyanu_kezi`, `tobbseg:<források>`, `kor3:szabaly+opus`, `kor3:opus` (a 3. kör, DT316), `kor4:szabaly+opus`, `kor4:opus` (a 4. kör, DT317), `kor3:opus_tanusitott`, `kor4:opus_tanusitott`, `tobbseg:opus_tanusitott`, `tobbseg:alanyi_targyas` (a jelölt-kör, DT318), `kor5:token_opus+meglevo` (az 5. kör, DT320), `vala_letige`, `vala_segedige_…` (a `vala_segedige_kor3`, `_kor4` is), `vala_letige_kor4`, `jelen_mult_vala`, `lon`, `vagyon` …); a változatlan tokennél üres vagy a nem cserélő döntés (`mi_birtokos_marad`, `vagyon_fonev_marad`) |
| `bizonytalan` | szöveg | | a heurisztikus döntés jele (`targyas_heur`, `ek_E1_T3`, `mult_korpuszban_nincs`, `nevelo_utan` (a névelő után álló jelölt főnévnek véve, nem cserél: *a* + mássalhangzós, *az* + magánhangzós szó, *egy*; a mássalhangzós szó előtti *az* névmás, ott nincs kizárás; napló 15.2), `vala_segedige`, `kor3_csak_opus`, `kor4_csak_opus` (a szabály-jelölt nélküli, csak az opus döntötte csere, DT316/r), `szabaly_nem_tanusitott` (a korpuszban nem álló szabály-jelölt helyett a tanúsított opus-alak, DT318), `token_opus` (a tokenszintű opus-válasz egy meglévő jelölttel egyezve, DT320), `mi_birtokos_vagy_vonatkozo` …): a csere megtörtént vagy szándékosan elmaradt, de felhasználói ellenőrzés nélküli |

`karoli_modern_versek.tsv` — versenként a modern szöveg (31 158 vers): `igehely`, `szoveg_modern` (a nem kieső tokenek modern alakja az 1908-as írásjel-vázban; a kieső token és az egy szóköze elmarad), `valtozott` (`igen` \| `nem`). A K2: a `szoveg_modern` újratokenizálva pontosan a vers nem kieső `alak_modern`-jeit adja, sorrendben.

**Mérő- és melléktáblák (generált, nem a kiadott réteg):** `fedettseg_alakok.tsv` (F96.0, alakosztályok), `token_minta.tsv` + `token_minta_hivasok.jsonl` (F96.0/3, API-mérés), `helyesiras_alakok.tsv`, `helyesiras_tokenek.tsv`, `helyesiras_hunspell.tsv` (DT301: csak mérce), `helyesiras_ami_proba.tsv`, `helyesiras_ami_ellenorzes.tsv`, `helyesiras_minta.tsv` (.1), `igealak_alakok.tsv`, `igealak_tokenek.tsv`, `igealak_llm.tsv` + `igealak_llm_hivasok.jsonl` (sonnet), `igealak_llm_opus.tsv` + `igealak_llm_opus_hivasok.jsonl` (opus), `igealak_minta.tsv` (.2), `regies_szken.tsv` (`eszkozok/karoli_modern/regies_szken.py`, a 3. ellenőri kör előtti réteg pillanatképe: a modern szövegben változatlanul maradt régies-igealak-jelöltek; `id`, `tipus` = `alak` \| `vala`, `kerdes`, `gyakorisag`, `szabaly_jelolt` — szövegkörnyezetfüggőnél `E1=…\|T3=…` vagy `alanyi=…\|targyas=…` —, `elso_igehely`, `versreszlet`), `igealak_llm_kor3.tsv` + `igealak_llm_kor3_hivasok.jsonl` (opus, DT316: `id`, `tipus`, `kerdes`, `szabaly_jelolt`, `opus_alak`; a *vala*-páron `-` = létige), `regies_szken_kor4.tsv` + `igealak_llm_kor4.tsv` + `igealak_llm_kor4_hivasok.jsonl` (a 4. kör, DT317: mint a 3. köré, `S%04d`; a `tipus` `jelolt` is: a DT311 opus-szavazata), `regies_szken_kor5.tsv` + `igealak_llm_kor5.tsv` + `igealak_llm_kor5_hivasok.jsonl` (az 5. kör, DT320: tokenenként, `T%04d`; `igehely`, `sorszam`, `alak`, `meglevo_jeloltek`, a kérdéstáblában `vers` — a modern vers, a token [zárójelben] —, a választáblában `opus_alak`), `igealak_minta2.tsv` (N-F96g: a lefedettséget is mérő minta, `H%03d`; `ellenorzes` = `jó` \| `hibás` \| `kihagyás`, a `megjegyzes` `csere=<n> hiba=<n> kihagyas=<n>`-nel kezdődik). Az LLM-táblák modell-kimenetek (`modell_ellenorizetlen`); a minták `ellenorzes`/`megjegyzes` oszlopa a felhasználói (vagy a felhasználó által elfogadott modell-) ellenőrzés, újragenerálásnál megmarad. **Proveniencia (napló 15.4):** az `igealak.py` és a `regies_szken.py` minden táblájának `# GENERÁLT:` fejléce `forras=… | scope=… | ts=…` hármast hordoz; a szken-tábla fejléce a saját körét és döntését nevezi meg (3. kör: N-F96d/e, DT316; 4. kör: DT317; 5. kör: DT320). A szken-táblák pillanatképek: az újrageneráláshoz a bemenetet a pillanatkép commitjából kell visszaállítani (3. kör `8b858b3`, 4. kör `9fd137f`, 5. kör `0dda8b3`). A meglévő válaszfájlokból újraírt LLM-tábla fejlécében a `futas_ts` az LLM-futás eredeti ideje, a `ts` az újraírásé.

### 2.39 `glosszak_heber_hu.tsv` — a TBESH-glosszák magyar fordítása (F140, FELADATOK #140, DT-F140a, DT346)

Kulcs: `entry_id`. Minden héber Strong (8 718; a H9015–H9019 előtag-elemek nincsenek benne) minden
TBESH-sora egy sor (11 677 sor, DT346 K1 (B)). A szó-lap kiemelt jelentés-sorának forrása (a
forrás-sorrendet és a megjelenítést a #139 adja). A `forditasok.tsv`-től (2.14) külön tábla, mert azt a
#38 folyamatosan írja. Írja: `eszkozok/glossza_forditas.py` (`--fix`, `--rogzit`); a session fordít
kötegenként (K7 (a)), a szkript nem hív modellt. Ellenőrzi: `glossza_forditas.py --ellenoriz`. A sorok
entry_id szerint rendezve állnak; a szkript írás előtt összeveti a meglévő sorokat (változás esetén megáll).

| Mező | Típus | Kötelező | Leírás |
|---|---|---|---|
| `strong` | `STRONG` | ✔ | A TBESH `eStrong#` oszlopa (az első öt karakter). TBESH-sajátosság: a H7178 alatt áll a `H7156H` entry_id (Kartan). |
| `entry_id` | szabad szöveg | ✔ | A TBESH `dStrong` oszlopának első szava (`H0430G`, `H2763A`); a tábla kulcsa, globálisan egyedi. |
| `kapcsolat` | szabad szöveg | | A TBESH kapcsolata (`a Name of`, `a Meaning of`, `in Aramaic of`, …); üres, ha nincs. |
| `fo` | zárt | | `igen`, ha a sor a Strong kiemelt jelöltje; Strongonként pontosan egy. Szabály (K2): az a sor, amelynek glosszája (a kettőspont előtti rész, kisbetűsítve, `_` helyett szóköz) egyezik a `TAHOT_kivonat.tsv` „Rövid jelentés” oszlopának Strongonkénti többségi értékével; a 11 istenneves Strongnál a K5-lista (`K5_FO`) dönt; ahol a TAHOT nem illeszthető, a 2.2 heurisztika (`fo_heurisztika`). A TAHOT-oszlop csak a kiválasztásban számít, szöveg nem kerül át belőle. |
| `glossza_en` | szabad szöveg | ✔ | A TBESH 7. oszlopa (`Gloss`) szó szerint. |
| `forras_hash` | szabad szöveg | ✔ | A `glossza_en` SHA-1 hexdigestje, UTF-8 kódolásból; eltérés az újraszámolttól sértés (`--ellenoriz`). |
| `glossza_hu` | szabad szöveg | ✔ | A magyar jelentés: legfeljebb 50 karakter és 6 szó; szófaj nélkül; ige főnévi igenévvel (K4), főnév alanyesetben; a „szó: árnyalat” kettőspontja megmarad (K3, kapu); nincs héber/görög betű, idézőjel, kérdőjel és angol szó (forrás-alapú közelítés + kivétel-lista, K9). Istennevek: a K5-lista (`ISTENNEV_FIX`), az „az ÚR” projekt-konvenció, nem Károli-alak. **Kivétel (ELLENOR_F140_4 3. tétel):** ha a TBESH szerint az ige csak melléknévi/igenévi alakban fordul elő (pl. H7465 „összetört, romlott”, Péld 25:19; H7806 „sodrott, sodorva készült”, 2Móz 26:1), vagy a szó Hithpael/Hophal/Pual alakú, a magyar jelentés ezt az alakot követheti, ha a Károli-hely igazolja. |
| `allapot` | zárt | ✔ | `sonnet` (a modell fordította, kapukon átment, emberi jóváhagyás nélkül) \| `kezi` (a sort a naplózott `--javit` mód írta át: a felhasználó átnézési javítása, vagy a felhasználó által jóváhagyott átnéző-javaslat [DT347]; a `modell` mező ilyenkor is a fordítót rögzíti; a szöveg nem mindig változik, l. `?`). |
| `modell` | szabad szöveg | ✔ | A ténylegesen futó modell neve (a session saját környezetéből; briefből másolni tilos). |
| `datum` | `DATUM` | ✔ | A fordítás napja. |
| `megjegyzes` | zárt | | Üres vagy `?`: a fordító (vagy az átnéző) bizonytalan: magyaros átírás (K6), vagy a TBESH-glossza és a definíció eltér (pl. H6808); a `--javit` `=?` értéke a szöveget nem változtatja, a `?`-t beállítja (`kezi`; napló: `? beallitva`, korábbi `?` visszaállításakor `? visszaallitva`). A több értelmet a vessző (szinonimák) vagy a pontosvessző (különböző értelmek) választja el, a két alak együtt él (DT348). Az M2 zárójelentése külön felsorolja. |

**Gyorsítótár (K7):** azonos (`glossza_en`, szófaj) párra egyszer fordul a modell; az eredmény a pár minden sorába kerül. **Elakadók:** a kapun kétszer elbukó sor nem kerül a táblába, hanem a `naplok/GLOSSZA_FORDITAS_elakad.tsv`-be. **Licenc:** a TBESH CC BY 4.0, a fordítás származtatott mű, a `fo` kiválasztása a TAHOT-ot is használja; az `sqlite_epit.py` `ADAT_LICENC`-bejegyzése (`glosszak_heber_hu: ['TBESH', 'TAHOT', 'projekt_adat']`) bekerült (DT346 K8, F140.138), így a tábla a TBESH (CC BY 4.0) forrásjelölésével töltődik a `pardes.db`-be.


### 2.29.2 `bdb_jp_kezi.tsv` — kézzel igazolt jelentéspont (F241-KI23.7)

Kulcs: `strong` + `poz` (a hivatkozás helye a BDB-szócikkben). Mezők: `szakasz`, `resz`, `utvonal` (a jelentéspont), `indok`
(a forrás idézetével), `proveniencia`. A `bdb_vers_jelentes.py` olvassa: a sor `jp_kezi` okkódot kap, a bizonyossága `biztos`.
Ha egy kulcs nem talál sort a táblában, a generátor megáll.

### 2.40 `szotar_szakasz_cimke.tsv` — szótári szakaszcímkék és a kutatói jelentésszám leképezése (F131, FELADATOK #131, DT372–d)

**Kézi** (`manual` proveniencia; író: `naplok/F131_cimke_ir.py`, amely írás előtt összeveti a meglévő sorokat, és
eltérésnél megáll). A motívumlap szótári gerincének (DT272, F131) adatai: (1) a szótári szakasz rövid magyar
**címkéje**, amelyet a lexikonoldal előfordulás-táblájának „Jelentés (a szó)” oszlopa és a gerinc vázlata mutat;
(2) a kutatói `jelentes_szam` (`elofordulasok.tsv`, 2.2) **leképezése** a szótár saját tagolására (DT372 2.: a
leképezés itt áll, a `lexikon_hivatkozasok.tsv` sémája nem változik; ha a DT190 (a) nyer, a sor átvihető oda).
A magyar Thayer-szöveg nem innen jön, hanem a #142 szakaszsoraiból (`forditasok.tsv` `sz<n>`, DT373 1.; az
F131.1-ben itt tartott átmeneti kézi határok az F131.3.6-ban kivezetve). **A tábla saját tagolást nem tart:** minden sor létező szakaszra mutat. A címke a szóról
szól: motívumra, invokációra vagy tagadásra utaló minősítés nem állhat benne (DT272 (d)). Csak a szótári gerinccel
renderelt motívumok (`lexikon_general.gerinc_aktiv`, 2.44) Strongjai: az arany lap (ISTENTISZT-001), és a #123
migrációjában motívumonként bekapcsolt lapok (ALVIL-001: H7585, G0086; író: `naplok/F123_cimke_ir.py`, DT417).
Olvasás `split('\t')`. **Az új szerkezetű lapon (F104, DT690)** a címke a 4.2 BDB-kártyájának olvasói rétegében is áll
(a jelentések rendje, „A motívum helyein”); a kártya kutatói rétegének (szótári apparátus) gépi jelölője a generátor
`lexikon_general.APPARATUS_KEZDET` / `APPARATUS_VEGE` konstansa (ott definiálva; itt csak hivatkozás), az olvasói réteg
kapuja a 3.11 `BDB_OLVASOI`.

| Oszlop | Jelentés |
|---|---|
| `szotar` | `BDB` \| `Thayer` \| `TBESG` |
| `strong` | a Strong-szám a forrástábla alakjában (`H7121`, `G1941`) |
| `bdb_id` | `BDB`: a szakasz szócikke, a `bdb_szakaszok.tsv` (2.30) `bdb_id`-je (`BDB8375`); egy Strongnak több BDB-szócikke lehet (I., II., arámi), és az útvonal csak a szócikken belül egyedi (F123.BDBGER). `Thayer`, `TBESG`: üres |
| `szakasz` | `BDB`: a `bdb_szakaszok.tsv` (2.30) `utvonal`-a (`Qal/2/c`, `-/3/-`); `Thayer`: a `thayer_szakaszok.tsv` (2.34) `utvonal`-a (`cim`, `fej`, `-/5/-`); `TBESG`: a `lexikon_hivatkozasok.tsv` `jelentes_szam`-a (`2`) |
| `lexikon_jelentes_szam` | üres, vagy a kutatói `jelentes_szam` (minősítő nélkül, `2.c`), amely erre a szakaszra képeződik; a `lexikon_hivatkozasok.tsv` (`szotar`, `strong`, `jelentes_szam`) kulcsa. Egy kulcs legfeljebb egy szakaszra |
| `cimke_hu` | üres, vagy a szakasz rövid magyar címkéje (a magyar szakasz vezérszavaiból, a végrehajtó javaslata; jóváhagyás: DT377; a Thayer G1941 1. rész „elnevezni”: DT379) |
| `proveniencia` | `scope=… \| forras=… \| ts=…` |
| `megjegyzes` | szabad szöveg |

Kulcs: `szotar` + `strong` + `bdb_id` + `szakasz` (F123.BDBGER, 2026-11-03; előtte `szotar` + `strong` + `szakasz`, a
régi → új kulcs leképezése: `naplok/F123_BDBGER_cimke_lekepezes.tsv`). **Ellenőrzés** (`ellenoriz.py` 17. szabály,
SÉRTÉS): a kulcs egyedi; minden `BDB`-sor `bdb_id`-je nem üres, és a szakasza ennek a szócikknek a 2.30-beli útvonala (a záró
`/-` levágásával összevetve, mert a 2.29 `-/3`, a 2.30 `-/3/-` alakot ír); nem `BDB`-sorban a `bdb_id` üres; minden `Thayer`-szakasz a 2.34-ben, minden `TBESG`-szakasz a `lexikon_hivatkozasok.tsv`-ben; minden nem üres
`lexikon_jelentes_szam` létező `lexikon_hivatkozasok.tsv`-kulcs, és egy kulcs legfeljebb egy szakaszra mutat; a
`cimke_hu` nem tartalmaz tiltott minősítést (`motívum`, `invokál`, `invokáci`, önálló `nem`) és a
`tiltott_fordulatok.tsv` (2.36) egyetlen mintáját sem. Állapot (F131.3.6, 2026-10-27): 8 sor (BDB 5, TBESG 1,
Thayer 2), mind címkés.

**Gépi levezetés (F148, DT439).** Új sort a `eszkozok/szakasz_cimke_levezet.py ellenoriz --id [ID] --ir` is
írhat, kizárólag jelzés nélküli előfordulás-sorból: a `jelentes_szam` → `szakasz` leképezés a 2.30/2.34 létező
útvonalai közül (BDB: binyan + számozás; ha a számozás több binyan alatt áll, a vers Macula-morfológiája szűkít,
csak egyértelműen), a `cimke_hu` a magyar szakaszszöveg (BDB: `bdb_szakasz_hu.tsv`; Thayer: a #142 `sz<n>` sora)
első glosszája, a 17. szabály tiltó mintáin és a 2.36-on átengedve. A gépi sor proveniencia-alakja:
`scope=<szotar> <strong> <szakasz> | forras=szakasz_cimke_levezet.py (gépi, DT439) | ts=<dátum>`. Meglévő
sor üres `lexikon_jelentes_szam`-ját pótolhatja (a `megjegyzes` mezőbe írt gépi nyommal), meglévő címkét nem ír
felül. Jelzésnél (J1–J8: a szótár példahelye más pontra mutat, két pont, üres mező, nincs útvonal, tagolatlan
szócikk, minősítő, a címke gépileg nem képezhető, eltérés a kézi leképezéstől) nem ír: a kutató dönt.
A kivétel nélküli motívumok köre a 2.44 `SZOTARI_GERINC` kapcsolója (F148: alapból be, a még nem migrált motívum
`kivetel`).


### 2.41 `tematikus_temak.tsv` — a tematikus index (12. szerep) jelöltjeinek döntése, motívumonként (ISTENTISZT-001 arany lap, 2026-10-29)

**Kézi** (`manual` proveniencia; a döntés: DT424). A szótári szerepmátrix 12. szerepének (Tematikus index, Nave) motívumonkénti döntései
— adat, nem kód, hogy a szabály minden motívumra átvihető legyen. A jelöltképzés szabálya (`eszkozok/szerep_nave.py`
`jeloltek()`): legalább 2 motívumvers, a motívumversek aránya a téma összes verséhez legalább 1%, és a téma nem `tiltott`. A
választás (`nave_temak()`): ha a motívumnak van `kivalasztott` sora, a blokkban csak ezek állnak; a `kizart` sor kimarad.
Olvasás `split('\t')`.

| Oszlop | Jelentés |
|---|---|
| `id` | motívum-id (2.1) |
| `forras` | a tematikus index forrása: `Nave` (`konkordancia/Nave_basokant.tsv`) |
| `tema_id` | a téma azonosítója a forrásban (`NAVE-3936`) |
| `tema` | a téma neve a forrásban (az írónak a forrással egyeznie kell) |
| `dontes` | `tiltott` (a motívum `folerendelt_fogalom`-ja felé: a hígulás iránya; a jelöltképzés kizárja) \| `kivalasztott` \| `kizart` (kézi döntéssel kimarad) |
| `indok` | a döntés indoka |
| `proveniencia` | `scope=manual \| forras=… \| ts=…` |

Kulcs: `id` + `forras` + `tema_id`. A `kivalasztott` és a `kizart` sor a mai jelöltek közé tartozik (különben a döntés elavult;
teszt: `eszkozok/teszt_szerep_nave.py`). Állapot (2026-11-04): 71 sor — ISTENTISZT-001 22 (4 tiltott, 8 kivalasztott, 10 kizart); ALVIL-001 37 (3 tiltott, 4 kivalasztott, 30 kizart); ANTROP-001 12 (0 tiltott, 4 kivalasztott, 8 kizart) (DT677).

**Altétel kizárása (F241-KI23.26).** A `tema_id` `NAVE-<szám>|<angol altétel>` alakban egy altétel sorára is szólhat, `kizart` döntéssel: az altétel sora a lapon kimarad, a téma, a versszáma és a többi altétel nem változik. Olvassa: `eszkozok/lapgen/szamitas/szotari_nave.py`.

### 2.42 `nave_tema_hu.tsv` — a Nave-témák és -altételek magyar neve (ISTENTISZT-001 arany lap, 2026-10-29)

**Kézi** (jóváhagyás: DT424; a végrehajtó tervezete a `glossza_lexikon_forditas.py nave` kapuival és mankóival, jóváhagyva). A 12. szerep a
magyar nevet „magyar (*ANGOL*)” alakban mutatja; ha nincs sor, vagy a `forras_hash` nem egyezik az angol szöveg mai
SHA-1-ével, az angol áll „(fordításra vár)” jelöléssel. Olvasás `split('\t')`.

| Oszlop | Jelentés |
|---|---|
| `tema_id` | a Nave-téma azonosítója |
| `cimke_en` | az altétel (`cimke`) angolul; a témanév sorában üres |
| `angol` | a fordított angol szöveg (a témanév vagy az altétel) |
| `magyar` | a magyar név (a nevek Károli-alakban: a rangsor szójegyzék > Károli > BDB > szótár) |
| `forras_hash` | az `angol` SHA-1-e (az elavulás jele) |
| `allapot` | `kezi` (jóváhagyott) \| `elavult` |
| `modell` | a tervezetet író modell (`claude-opus-5-5`) |
| `datum` | `DATUM` (1.3) |
| `proveniencia` | `scope=manual \| forras=… \| ts=…` |

Kulcs: `tema_id` + `cimke_en`. Állapot (2026-11-04): 46 sor — az ISTENTISZT-001 8 kiválasztott témája és altételei (18), az ALVIL-001 és az ANTROP-001 4–4 kiválasztott témája és altételei (28; Sonnet-tervezet, DT677).

### 2.43 `elutasitasi_okok.tsv` — az 1/b. blokk elutasítási okainak mintaszótára (ISTENTISZT-001 arany lap, 2026-10-29)

**Kézi** (`manual` proveniencia; jóváhagyás: DT425). Az 1/b. blokk („Kizárt és vizsgált helyek”) összesítője a `jeloltek.tsv`
elutasított sorainak `indoklas` mezőjét ezekre a mintákra illeszti (kis-nagybetű nélkül, `sorrend` szerint, az első egyező
dönt; `eszkozok/szerep_kizart.py`). „Egyéb” kategória nincs (F123.EGYEB, a felhasználó, 2026-11-04: „ne legyen olyan
indok, hogy egyéb”, „sehol”): a be nem sorolható indoklásnál — és a `jeloles_oka` által be nem sorolható jelölési forrásnál —
a generálás megáll, a kapu az `ellenoriz.py` 28. szabálya; a javítás új minta ebben a táblában. A `jeloltek.tsv` nem
változik. Olvasás `split('\t')`.

| Oszlop | Jelentés |
|---|---|
| `sorrend` | egész; az illesztés sorrendje |
| `id` | `*` (minden motívumra) vagy motívum-id (2.1) |
| `minta` | Python-regex az `indoklas` `\|` előtti részére |
| `cimke` | az elutasítás oka olvasói nyelven (a blokkban ez áll) |
| `megjegyzes` | a minta tartalma röviden |
| `proveniencia` | `scope=manual \| forras=… \| ts=…` |

Kulcs: `sorrend` + `id`. Állapot (2026-10-29): 9 `*` sor; a „jogi fellebbezés” (25) a „passzív szerkezet vagy megnevezés” (30) előtt áll, mert a jogi indoklás a negatív kritérium „passzív/megnevezés jellegű vagy jogi használat” szövegét is idézi (ELLENOR_ISTENTISZT_OLVASOI 1.). Állapot (2026-11-04, F123.EGYEB): 15 `*` sor (91–96: másik motívum tárgya,
csak tematikus párhuzam, más jelentés, a fejezet más témája, a tartomány másik verse, hibás forrásadat); motívumsorok:
ALVIL-001 5, ANTROP-001 5, ISTENTISZT-001 3, TEREMT-002 1, HAMART-001 21 (az új motívumsorok sorrendje 101-től, hogy a
korábbi besorolás ne változzon). Mért lefedés: minden lapos motívum minden elutasított sora besorolva, 0 be nem sorolható
(előtte „egyéb”: ISTENTISZT-001 13, HAMART-001 163, HODIT-001 4, KIRALY-001 13, MENNY-001 1, TEREMT-001 2, TEREMT-002 45).

### 2.44 `funkcio_kapcsolok.tsv` — funkció-kapcsolók a renderhez (ISTENTISZT-001 arany lap, 2026-10-29)

**Kézi** (`manual` proveniencia; jóváhagyás: DT427). Egy funkció a renderben csak `aktiv` állapotban jelenik meg. Két fajta
sor: (1) `id` = `*`: globális kapcsoló — a szünetelő funkció sem hiányként, sem a szerep címében nem jelenik meg (a
`szerep_cim_resz` a szerep nevéből elhagyott rész, pl. „ (+ SZPA)”); visszakapcsoláskor magától visszajön; (2) `id` =
motívum-id: a motívumonként jóváhagyott funkció (a szótári gerinc, a 13–14. szerep) — a kódban nincs motívum-id szerinti
lista (`eszkozok/szerep_karoli.py` `funkcio_kapcsolok`, `kapcsolo_motivumok`). Olvasás `split('\t')`.

| Oszlop | Jelentés |
|---|---|
| `kapcsolo` | `SZPA_JOIN` (a SzPA konkordáns alternatíva, 13. szerep) \| `SZOTARI_GERINC` (DT272) \| `KAROLI_MEGFELELOK` (13–14. szerep) |
| `id` | `*` vagy motívum-id (2.1) |
| `allapot` | `aktiv` \| `felfuggesztve` \| `kivetel` (csak `SZOTARI_GERINC` motívum-sorban, DT437) |
| `szerep_cim_resz` | a szerep nevéből elhagyott rész, amíg nem `aktiv` (csak `*` sorban) |
| `indok` | a döntés indoka (a felhasználó szavaival, ha van) |
| `proveniencia` | `scope=manual \| forras=… \| ts=…` |

Kulcs: `kapcsolo` + `id`. Állapot (2026-11-01): 12 sor — SZPA_JOIN `*` felfüggesztve; SZOTARI_GERINC ISTENTISZT-001,
ALVIL-001 `aktiv`, ANTROP-001, HAMART-001, HODIT-001, KIRALY-001, MENNY-001, TEREMT-001, TEREMT-002 `kivetel`;
KAROLI_MEGFELELOK ISTENTISZT-001, ALVIL-001.

**A szótári gerinc fordított iránya (F148, DT437).** A `SZOTARI_GERINC` alapból be van kapcsolva: sor nélkül a
motívum gerinces (`lexikon_general.gerinc_aktiv`). A még nem migrált motívum sora `kivetel`; a #123 a migrációkor
`aktiv`-ra állítja, a TEREMT-002-ét a #12 adatcommitja. A kivétellistát a generátor és az `ellenoriz.py` 18–21.
szabálya ugyanazzal a függvénnyel olvassa (`szerep_karoli.kapcsolo_kivetelek`). A kivétel nem azonos a
`felfuggesztve`-vel (az szünetelő funkció, nem migrációs állapot). Gerinces motívumon a próbában a H0430 Jób 38:7
BDB-példái több útvonalra mutatnak: kutatói kérdés, `GerincHiba` — a kivétel-sor ezt nem oldja, csak halasztja.

---

### 2.45 `naplok/ELOSZURES_<ID>.tsv` — a jelöltek gépi elő-szűrésének munkalistája (F150, DT432, 2026-11-01)

**Ez nem adattábla, hanem `naplok/` alatti munkalista** (átnézési sorrend): a döntés és az indoklás a `jeloltek.tsv`-ben
marad, a felhasználóé; a munkalistából a `jeloltek.tsv`-be közvetlen út nincs (CLAUDE.md 2. szabály). Generált
(`eszkozok/jelolt_eloszures.py`, GitHub Action: `.github/workflows/jelolt_eloszures.yml`), kézzel szerkeszteni tilos. Motívumonként
egy fájl, minden motívumra, amelynek van `elofordulas` típusú jelöltje (a nyitott jelölt nélkülié csak fejléc). Soronként egy
`dontes=nyitva` előfordulás-jelölt. Olvasás `split('	')`; az első sor `# GENERÁLT: …` (motívum, n, a bemeneti fájlok
HEAD-blobjai, `ts` = a bemenet utolsó commitjának ideje, nem a futásé: a kimenet ugyanarra a bemenetre bájtra azonos).

| Oszlop | Jelentés |
|---|---|
| `igehely` | a jelölt igehelye (`jeloltek.tsv` `igehely`) |
| `javaslat` | `vizsgalando` \| `valoszinu_ki` — rendezés: `vizsgalando` elöl, `valoszinu_ki` a végén, azon belül kanonikus versrend |
| `ok` | pl. „a gerinc-szókapcsolat hiányzik: H0922+H8414; a versben a gerincből: H8414”, „a gerinc-szókapcsolat megvan: …”, „a hordozó nem formulaikus: a gépi szabály nem dönt”, „nincs szövegadat a TAHOT/TAGNT-ban …” |
| `hordozo` | a motívum `azonossag_tipusa` (2.1) |
| `proveniencia` | `scope=… \| forras=… \| motivum=… \| ts=…` |

Szabály: `valoszinu_ki` **csak** `hordozo=formulaikus` sorra adható, és csak akkor, ha a vers (tartománynál mindegyik vers)
Strong-halmazában (TAHOT+TAGNT) a motívum egyetlen gerinc-kombinációja sincs meg teljesen egy versben; minden más hordozón
(lexikai, strukturális, …) és minden szövegadat nélküli sorra `vizsgalando`. A lexikai kiterjesztés: N-F150a. A `--meres` mód
összesítője a stdout-ra megy, a fájlba nem.

---

### 2.46 `kiadasok.tsv` — a lexikonlap kiadásai (N67, N-F125b, DT492, 2026-11-02)

**Kézi** (`manual` proveniencia; jóváhagyás: DT492). Egy sor egy kiadás; a `/kiadas <ID>` 5. lépése új sort ír, kiadott lap javítása után a `/lap-javit <ID>` 5. lépése is (2.49). Ebből generálódik a
`lexikon/[ID]_TUDOMANYOS.md` Kolofonjának „Kiadás”, „Próza modellje” sora és a „Változásjegyzék” táblája
(`eszkozok/lexikon_general.py` `blokk_kolofon`; a kolofont kézzel szerkeszteni tilos). Motívum sora nélkül a kolofon nem ír
kiadás-sort, és a marker-blokk forráslistája változatlan. Olvasás `split('	')`; a `#`-sor megjegyzés.

**Olvasói kapu (DT679).** A kiadott lap — amelynek motívumához itt sor áll — az `eszkozok/olvasoi_kapu.py` mérésén 0 BUKÁS-t ad: az `ellenoriz.py` 32. szabálya ezt gátlóan ellenőrzi (SÉRTÉS, ha a kiadott lapon BUKÁS van, vagy a kiadott motívumnak nincs lapja). A ki nem adott lapok BUKÁS-a csak JELENTÉS; a FIGYELMEZTETÉS nem számít. Teszt: `eszkozok/teszt_ellenoriz_32.py`.

| Oszlop | Jelentés |
|---|---|
| `id` | motívum-id (2.1) |
| `kiadas` | egész, 1-től, folytonos; az 1 a generált első lap. A kolofon kiadásszáma a legnagyobb érték |
| `datum` | `ÉÉÉÉ.HH.NN` |
| `valtozas` | egy mondat: mi változott (a változásjegyzék harmadik oszlopa) |
| `proza_modell` | a lap prózáját író tényleges modellnév a futó környezetből (CLAUDE.md modell-szabálya, DT473), vagy `manual`, ha nem megállapítható (DT443); nem üres |
| `forras` | `scope=manual \| forras=… \| ts=…` |

Kulcs: `id` + `kiadas`. Állapot (2026-11-04): 5 sor — ISTENTISZT-001 1. kiadás (2026.11.04: a 11-02-i első kiadás a 11-04-i lektori javítással véglegesítve, nem külön kiadás; DT678); ALVIL-001 és ANTROP-001 1. és 2. kiadás (a 2.: a Tematikus index (Nave) és az 1/b., 2/b. blokk generált javításai, DT677).

---

### 2.47 A `pardes.db` tanulmány-táblái — `tanulmany`, `tanulmany_tartomany`, `tanulmany_hivatkozas`, `tanulmany_szoveg` (F149, FELADATOK #149, DT512, DT513, DT514)

**Generált kimenet** (nem `adat/*.tsv`; a forrás a tanulmány fájlja, DT28): a `genezis/*_bovitett.md`, `ujszovetseg/*_bovitett.md` és
`melyelemzesek/*_melyelemzes.md` fájlokból az `eszkozok/tanulmany_regiszter.py` állítja elő, a `sqlite_epit.py` építi a `pardes.db`-be
(licenc: `projekt_adat`). A tanulmányba semmi nem íródik vissza. A tematikus tanulmányok (`tematikus_lezart/`) nem tartományosak: a
motívumon át érhetők el, a regiszterben nincsenek.

**Tartomány (DT512 (c)).** A tanulmány tartományát a fájl első címsorából nyeri ki (`# 1Mózes 14:18-20 / Zsoltárok 110:4 / Zsidók 5-7 — …`),
és a fájlnévvel veti össze. Egyezés híján a tanulmány **nem kerül a regiszterbe**: a kimenet megnevezi a fájlt és az okot
(`normalizalas_jelentes`, tabla=`tanulmany`), mert az üres eredmény jobb, mint a hibás horgony. Az egész fejezet alakot (`1Moz_14`, `Zsidók 5-7`)
a Károli verszámából egészíti ki; a könyvnév a `Konyv_normalizalo_tabla.tsv` szerint (normalizálás nélkül néma nem-találat). A bővített
sorozat hézagait és átfedéseit a kinyerő figyelmeztetésként jelenti (nem hiba: a sorozat félbe is maradhat).

| Tábla | Oszlopok | Megjegyzés |
|---|---|---|
| `tanulmany` | `tanulmany_id`, `fajl`, `tipus` (`bovitett` · `melyelemzes`), `cim`, `tartomany` (szöveg), `sorrend` | `tanulmany_id` = a fájlnév a `_bovitett.md` / `_melyelemzes.md` nélkül; a `sorrend` a kezdő vers kánoni helye |
| `tanulmany_tartomany` | `tanulmany_id`, `resz`, `kezdo`, `veg`, `kezdo_sorrend`, `veg_sorrend` | tanulmányonként annyi sor, ahány folytonos tartománya van; az igehely a CLAUDE.md formátumában; a `*_sorrend` a `vers.sorrend` |
| `tanulmany_hivatkozas` | `tanulmany_id`, `szakasz_horgony`, `szakasz_cim`, `igehely`, `fokozat`, `hivatkozas`, `tartomanyban` | vers → tanulmány-szakasz index (lent) |
| `tanulmany_szoveg` | `tanulmany_id`, `szoveg` | a kézi forrás változatlan szövege a `/tanulmany/<id>` oldalnak (a szerver csak a `pardes.db`-t látja); nézet, kézzel nem szerkeszthető |

**Index (`tanulmany_hivatkozas`).** Soronként egy (tanulmány, szakasz, igehely). A szakasz a `##` / `###` címsor; a horgonya a cím ASCII-sített alakja
(ismétlődő címnél `-2`, `-3`), a `/tanulmany/<id>#<horgony>` oldal ugyanezt az azonosítót viseli. **Két fokozat (DT513):** `nev` — a szakasz
egyedi versre hivatkozik (`3:8`, `Zsolt 110:4`, „18. v.”, a táblázat versszám-cellája); `tartomany` — a szakasz tartományt említ („10:1–11:32”, „1–6. v.”).
A `hivatkozas` az eredeti szöveg. `tartomanyban`: 1, ha a vers a tanulmány saját tartományába esik. Nem kerül be: a fejléc-blokk és a „0. Sorozat-kontextus”
szakasz (a sorozat navigációja, nem a vers tárgyalása); a tanulmány saját teljes tartományának megnevezése; a **tartományon kívüli tartomány-említés**
(nem „tárgyalás”). A bekezdésben megnevezett könyv a sor végéig érvényes; a „3. v.” alak és a táblázat első cellája csak egyetlen fejezetet vizsgáló
tanulmányban oldható fel. **Üres eredmény elfogadható** (CLAUDE.md 3. szabály): a tartományba eső, de névvel nem hivatkozott vers sora nem keletkezik;
a vers panelja ezt explicit jelzi.

Proveniencia: scope=genezis/, ujszovetseg/, melyelemzesek/ + konkordancia/Karoli_1908.tsv | forras=`eszkozok/tanulmany_regiszter.py` (gépi kinyerés) | ts=az építés ideje
(`pardes.db` `meta`). Tesztek: `eszkozok/teszt_tanulmany_regiszter.py`, `eszkozok/olvaso_szerver/teszt_tanulmany_oldal.py`. Mért állapot (2026-11-02):
24 tanulmány (23 bővített, 1 mélyelemzés), 26 tartomány-sor, 1 660 hivatkozás-sor (`nev` 962, `tartomany` 698); lásd `naplok/OLVASO_TANULMANY_M0.md`.

---

### 2.48 `lap_atnezesek.tsv` — a lexikonlap vizuális átnézése (olvasói kapu, DT553, DT554, 2026-11-02)

**Kézi** (`manual` proveniencia). Egy sor egy átnézés: a felhasználó a lap egy adott változatát (`lap_commit`) a renderelt nézetben
blokkonként végignézte, és ezt saját szavaival jóváhagyta. A Feed 9. kapuja (`eszkozok/muhely_allapot.py` `kriterium_9`) ebből
olvassa a vizuális feltételt; a gépi feltétel az `eszkozok/olvasoi_kapu.py` 0 BUKÁS-a. Olvasás `split('\t')`; a `#`-sor megjegyzés.

| Oszlop | Jelentés |
|---|---|
| `id` | motívum-id (2.1) |
| `lap_commit` | a `lexikon/[ID]_TUDOMANYOS.md` utolsó változásának commitja (`git log -1 --format=%H -- <lap>`), teljes vagy legalább 7 jegyű előtag |
| `datum` | `ÉÉÉÉ.HH.NN` |
| `ki` | `felhasználó` — más érték nem érvényes |
| `idezet` | a felhasználó jóváhagyó szavai **szó szerint** (chat); nem üres |
| `forras` | `scope=manual \| forras=… \| ts=…` (hol hangzott el) |

**Érvényesség (DT554, DT665).** Az átnézés a lap commitjához kötött: ha a lap azóta változott (újragenerálás, javítás), a sor nem érvényes,
a 9. kapu piros, és új átnézés kell. Kivétel (DT665, a DT569 általánosítása): a **gépi** szótári és Károli-KH
forrásadat-javítás nem érvényteleníti az átnézést, ha (a) a próza, a minősítés és a határ nem változik, (b) a lapdiff
csak a generált szótári/KH blokkokat érinti (gépileg ellenőrizve), és (c) a változást a kolofon vagy a jelentés
felsorolja; minden más lapváltozás érvényteleníti. A (b) gépi ellenőrzése (F203, N-F184a): `eszkozok/lapdiff_blokk.py` a lap
két változatát blokkokra bontja (a generált blokk a jelölője `#<név>`-e, a kívüli szöveg az előző `##` címsor szerint; a jelölősor
`ts=`-e nem számít), és a (b) akkor teljesül, ha csak a `szocikkek`, a `kereszthivatkozasok` és a `kolofon` blokk változott. A 9.
kapu (`muhely_allapot.vizualis_atnezes`) a lap mai commitjáról szóló sor híján a legutóbbi olyan felhasználói sort fogadja el,
amelynek a változatától a mai lapig a (b) teljesül, és az átnézett változat őse a mainak; a részletben a kivételt és a kolofon
változását (a (c) jele) kiírja. A (c) jelentésbeli felsorolását a kapu nem olvassa. Érvénytelen a sor akkor is, ha a `ki` nem `felhasználó`, vagy az `idezet` üres: session vagy modell
nem írhat ide „átnézte” sort a felhasználó idézete nélkül. A régi sorok maradnak (a lap átnézési története).

Kulcs: `id` + `lap_commit`. Állapot (2026-11-04): 8 sor — ALVIL-001 4, ANTROP-001 3, ISTENTISZT-001 1.

---

### 2.49 `lap_javitasok.tsv` — a lexikonlap emberi lektorálásának naplója (F123.LAPJAVIT, DT599, 2026-11-04)

**Kézi** (`manual` proveniencia). Egy sor egy hely, amelyre a felhasználó vagy egy külső lektor a `/lap-javit <ID>` parancsban
(`.claude/commands/lap-javit.md`) rámutatott, és amelynek javítását (vagy külön útra terelését) **ő maga jóváhagyta**. A tábla
az emberi ellenőrzés és lektorálás útjának adata: a kolofon „Emberi lektorálás” sora ebből generálódik
(`eszkozok/lexikon_general.py` `kolofon_lektoralas`). Olvasás `split('\t')`, írás `'\t'.join()`; a `#`-sor megjegyzés. A mezőkben
tab és sortörés nem állhat (többsoros szövegrész egy sorba vonva).

| Oszlop | Jelentés |
|---|---|
| `id` | motívum-id (2.1) |
| `hely` | a javított hely: blokk (pl. `1/a`, `2/b`, `értelmezés`) és, ha van, igehely (`1/a, Zsolt 96:9`); nem üres |
| `tipus` | zárt: `próza` (a kézi forrás, `motivumok/[ID].md`) · `adat` (adatsor, a `jeloltek.tsv`-n át, CLAUDE.md 2. szabály) · `forrás` (BDB/Thayer-konverzió, a meglévő javítótáblán át, pl. `adat/bdb_forras_javitas.tsv`) · `generátor` (minden lapon azonos hiba; nem a chatben javul, hanem `N-F…` tétel lesz belőle) |
| `gond` | zárt: `homályos` · `pontatlan` · `szakszó` · `ellentmond az adatnak`. **„Egyéb” nincs**: ami egyikbe sem illik, az nem lektori javítás, hanem tartalmi döntés (`DONTESEK.md`) |
| `regi` | a hely szövege vagy értéke a javítás előtt, szó szerint; nem üres |
| `uj` | a jóváhagyott új szöveg vagy érték; `generátor`-sornál a nyitott tétel helyőrzője és helye (pl. `N-F123x, nyitott/uj/<ágnév>.md`), `adat`-sornál a jelölt-sor kulcsa és döntése; nem üres |
| `javasolta` | aki a szöveget javasolta: a modell tényleges neve a futó környezetből (CLAUDE.md modell-szabálya), vagy `felhasználó`, vagy a külső lektor neve |
| `jovahagyta` | aki a javítást jóváhagyta: `felhasználó` vagy a külső lektor neve. **Modellnév nem érvényes** (`claude-…`, `opus`, `sonnet`, `haiku`, `fable`): a parancs nem hagyhat jóvá a felhasználó nevében |
| `datum` | `ÉÉÉÉ.HH.NN` |
| `proveniencia` | `scope=manual \| forras=… \| ts=…` (hol hangzott el a jóváhagyás: pl. `forras=chat:/lap-javit HODIT-001`) |

**Kolofon (DT599).** Ha a motívumnak van sora, a Kolofon metaadat-táblájában egy sor áll: „Emberi lektorálás | N hely
(dátumok); lektorálók: …”. Az N a nem `generátor` típusú sorok száma (a lapon ténylegesen javított helyek), a dátumok és a
lektorálók (`jovahagyta`) ugyanezekből a sorokból, ismétlés nélkül, rendezve. Sor nélkül a Kolofon nem ír semmit, és a blokk
forráslistája változatlan. A `generátor`-sor a naplóban marad (a hely emberi észlelése), de a lapon addig nem javult.
Az új szerkezetű lapon (HAMART-001-től, a felhasználó döntése, 2026-11-12) e sor helyett kettő áll, ebben a
sorrendben: elöl „Szerkesztői átnézés és javítás | A teljes lapot a szerkesztő átnézte; a modell-lektor által jelzett
helyek javítását ő hagyta jóvá, módosította vagy vetette el (dátumtartomány)” (a `lap_javitasok.tsv` felhasználó által
jóváhagyott soraiból; a felhasználó: „de ember hagyja jóvá és változtat”), utána „Modell-lektor (<modell>) | N jelzett
hely (dátum)” — a `/kiadas` lektorának kérdéslistájából (`naplok/KIADAS_<ID>_lektor.md`: a „Lektor:” sor `claude-…`
neve, a „Lektor kérdései” szakasz számozott tételei). Az „Emberi lektorálás” sor egy későbbi, nevesített emberi
lektornak marad.

**Kiadott lapnál** a javítás után a `kiadasok.tsv`-be új sor kerül (`kiadas` + 1, 2.46), és a javított lapot a felhasználó újra
átnézi (`lap_atnezesek.tsv`; az érvényesség: 2.48); mindkettő csak a felhasználó ténylegesen elhangzott szavával íródik.

Integritás: az `ellenoriz.py` 30. szabálya (fejléc pontosan a fenti; `tipus` és `gond` a zárt készletből; `id` létező motívum;
`datum` alakja; `jovahagyta` nem üres és nem modellnév; a proveniencia érvényes; minden mező kitöltött). Kulcs: `id` + `hely` +
`datum`. Állapot (2026-11-04): 0 sor.

### 2.50 `nyilt_kodkonyv.tsv` és a `nyilt_mag/` csomag — a nyílt mag kódkönyve és generált exportja (F162, FELADATOK #162, DT610, DT611, 2026-11-04)

A **nyílt mag** (CC BY 4.0) nem a belső táblák másolata, hanem **generált nézet** (`eszkozok/nyilt_mag_export.py` →
`nyilt_mag/`; kimenet-réteg, kézzel szerkeszteni tilos; fejléc: `# GENERÁLT: …`). A belső jelek (`gerinc_elem`,
`scope=… | forras=… | ts=…`, DT/N/F-hivatkozás, `manual`, belső fájlnév) érthető oszlopokra képződnek le, a kutató
a döntést a nyilvános döntésnaplóban, a kódokat a kódkönyvben oldja fel. A kapu: `eszkozok/nyilt_mag_kapu.py`
(BELSO, ANGOL, KODKONYV, LICENC, RETEG, HIBAK, HIVATKOZAS, BAJTAZONOS; a BELSO/ANGOL mintákat az
`olvasoi_kapu.py`-ból veszi át); tesztek: `eszkozok/teszt_nyilt_mag.py`. Az export determinisztikus (rendezett
kimenet, `ELLENORZO_OSSZEG.sha256`); újrafuttatva bájtazonos.

**`adat/nyilt_kodkonyv.tsv`** — **kézi** (`manual` proveniencia). Kulcs: `tabla` + `oszlop` + `ertek`. Olvasás `split('\t')`;
a `#` kezdetű sorok megjegyzés.

| Oszlop | Jelentés |
|---|---|
| `tabla` | a `nyilt_mag/` fájlja (pl. `elofordulasok.tsv`, `cc_by_sa_reteg/szemantikai_domenek.tsv`) |
| `oszlop` | az oszlop neve a fájlban |
| `ertek` | zárt értékkészletű oszlopnál az érték; üres, ha a sor az oszlopot magát írja le |
| `leiras_hu` | a leírás magyarul |
| `leiras_en` | a leírás angolul (nem lehet azonos a magyarral) |
| `cimke_en` | értéksornál az érték **rövid angol címkéje** (szerkesztett szöveg, nem gépi fordítás; lehet azonos a magyarral, pl. `Drash`, `CC BY 4.0`); oszlopsornál üres. Az export ebből tölti a `<oszlop>_en` oszlopot (F170.2, DT626) |
| `proveniencia` | `scope=manual \| forras=… \| ts=…` (a `nyilt_mag/kodkonyv.tsv` nem viszi tovább) |

A kapu méri: minden exportált oszlopnak van `ertek`-nélküli sora, minden zárt oszlop (`ZART` a `nyilt_mag_kapu.py`-ban)
minden értékének van sora, a két nyelv mindenhol kitöltött. Új oszlop vagy érték a kódkönyv sora nélkül nem exportálható
(a kapu BUKÁS). A kódkönyv olvasható változata: `nyilt_mag/KODKONYV.md` (generált).

**A `nyilt_mag/` fájljai és leképezésük.**

| Fájl | Forrástábla | Megjegyzés |
|---|---|---|
| `motivumok.tsv` | `motivumok.tsv` | `ui_cimke` → `rovid_cimke`; elhagyva: `statusz_verzio`, `sablon_verzio`, `forras_study` |
| `elofordulasok.tsv` | `elofordulasok.tsv` | `gerinc_elem` → `horgony_tipus` + `horgony`; `proveniencia` → `lekerdezes_tipusa`, `forras_megnevezes`, `forras_dataset`, `forras_licenc`, `datum`; `lexikon_szotar`/`lexikon_entry_id` → `szotar`/`szotari_szocikk`; elhagyva (termékréteg, DT612): `kapcsolodas` (az 1/a értelmező prózája), a `funkcio` „ — ” utáni magyarázata (a címke, emoji nélkül, bent marad); `jelentes_hu` (fizetős réteg), `fo_elofordulas`, `felmerult_tanulmany`, `forras_tanulmany` (belső fájlút) |
| `kizarasok.tsv` | `jeloltek.tsv` (`dontes=elutasítva`) | az elutasítási ok szövege az `elutasitasi_okok.tsv` mintáiból; ` \| ` utáni rész → `korabbi_minosites`; `dontes_ref` → `dontesek` (NYD-azonosítók) |
| `kizaras_csoportok.tsv` | `jeloltek.tsv` összesítő sorai + a sor `forras_kereses`-e által megnevezett gépi osztályozás (`naplok/F123_teljesseg_<ID>_blokkok.tsv`) | a `kizarasok.tsv` `csoport_versszam` (az „Összesítő sor N versre” szám) és a csoport tagjai; ha a lista darabszáma nem igazolja a számot vagy nincs lista, a tagok nem töltődnek ki (az eltérés az export kimenetén FIGYELEM), a versszám marad |
| `beepitesi_dontesek.tsv` | `jeloltek.tsv` (`dontes=beépítve`) | a beépítés indoklása az előfordulásokhoz kulcsolva |
| `kapcsolatok.tsv`, `motivum_kapcsolatok.tsv` | `kapcsolatok.tsv`, `motivum_kapcsolatok.tsv` | `funkcio` és `indoklas` elhagyva (termékréteg, DT612); az indoklás utáni proveniencia külön oszlopokba; bent: típus, bizonyosság, PaRDeS-szint, igehelyek/motívum-azonosítók. A kapu (TERMEKRETEG) ellenőrzi, hogy a KI-mezők nincsenek a csomagban, és a kódkönyv `(nem exportált mezők)` sorai mezőnként kimondják a réteget és az okot |
| `dontesnaplo.tsv` | `DONTESEK.md` | a hivatkozott döntések `NYD-nnn` azonosítóval (DT-szám szerint rendezve), a kérdés és a döntés egymondatos szövege, belső jelek nélkül |
| `forrasok_es_licencek.tsv` | `licencek.tsv` | minden dataset szerepe (forrás / külön réteg / kizárva + ok) |
| `cc_by_sa_reteg/` | `SDBH_domenek.tsv`, `SDGNT_domenek.tsv` | a csomag Strong-számaira; CC BY-SA 4.0, szó szerinti attribúció |
| `ISMERT_HIBAK.md` | `NYITOTT_FELADATOK.md` (N-F156a), `naplok/KAROLI_KH_EPSEG_jelentes.md` | a mért számok a generált jelentésből, nem kézzel beírva |
| `kodkonyv.tsv`, `KODKONYV.md`, `OLVASSEL.md`, `ELLENORZO_OSSZEG.sha256` | | |

**Licencszűrés** (`licencek.tsv` alapján, `Licenc.allapot`): kizárva a `kereskedelmi ≠ igen`, a GPL-es, a `tisztazatlan`, a
`minden jog fenntartva` (a projekt zárt származtatott rétege) és az olyan CC BY-SA forrás, amelyet a csomag nem használ;
az SDBH/SDGNT külön réteg; a `projekt_adat` a csomag saját adata (DT610). A nem exportált: a `nyitva` jelöltek
(döntetlen), az értelmező próza, a lexikonlapok. A kapu BUKÁS, ha kizárt dataset neve vagy értéke a csomagban marad.

**Az angol réteg (F170, FELADATOK #170).** *OSIS-kulcs (F170.1):* minden igehely-oszlop (`igehely`, `cel_igehely`,
`forras_igehely`, `igehely_a`, `igehely_b`, `csoport_sor_igehely`) után a párja, `<oszlop>_osis` (pl. `1Kgs.13.31`;
tartomány `Gen.4.10-Gen.4.11`; több igehely szóközzel). Lánc: magyar rövidítés → STEPBible-rövidítés
(`konkordancia/Konyv_normalizalo_tabla.tsv`) → OSIS 2.1.1 könyvkód (`nyilt_mag_export.STEP_OSIS`, rögzített 66 sor). A
fejezet- és versszám a **Károli-számozás** (átkulcsolás nélkül). A forrásbeli `Sir` (a TAHOT és a belőle képzett F123
blokk-listák alakja) a csomagban `JSir` (`KONYV_ALIAS`); minden más ismeretlen könyvnévre vagy alakra az export megáll.
A kapu `OSIS` ellenőrzése: pár nélküli igehely-oszlop, hiányzó, szabálytalan, ismeretlen könyvkódú vagy a leképezéssel
nem egyező kulcs — BUKÁS. *Zárt címkék (F170.2, DT626):* a zárt oszlopok listája egy helyen áll
(`nyilt_mag_export.ZART`; a kapu innen veszi), és minden zárt oszlop után az export `<oszlop>_en` oszlopot ad a
kódkönyv `cimke_en` mezőjéből (a `;`-vel összetett érték részenként). Hiányzó címkénél az export megáll. A kapu
`CIMKE` ellenőrzése: zárt oszlop `_en` pár nélkül, címke nélküli zárt érték, a kódkönyvétől eltérő `_en` cella — BUKÁS.
*Szabad szöveg (F170.3–4):* a `nyilt_mag_export.SZABAD` oszlopai (a motívum címe, rövid címkéje, témája, kizáró
jegye és fölérendelt fogalma; a funkció-címke; a kizárás és a beépítés indoklása és korábbi minősítése; a döntésnapló
kérdése és döntése) mellett `<oszlop>_en` párhuzamos mező, a sor végén `forditas_modja` (`gépi fordítás (<modell>)`,
`…; részben hiányzik`, `nincs fordítás`, vagy üres, ha a sorban nincs szabad szöveg). A fordítás **gépi** (Sonnet), a
tára a `adat/nyilt_angol.tsv` (lent); az export csak egyező forrás-hash-sel veszi be. *Szófogódzó:* az
`elofordulasok.tsv` `strong_glossza_en` oszlopa a Strong-szám(ok) STEPBible-glosszája (TBESH/TBESG Gloss oszlopa, CC BY
4.0; a fő bejegyzések, a „Meaning of / Spelling of / Part of” sorok nélkül; több fő bejegyzés ` / `-rel, több
Strong-szám ` + `-szal); a `jelentes_en` ettől külön, a `szotar` szerinti szótári kivonat. A kapu `FORDITAS`
ellenőrzése: pár vagy `forditas_modja` nélküli tábla, jelölés nélküli angol cella, elavult (a magyar forrás változott)
vagy a tárolttól eltérő fordítás — BUKÁS; kimondott hiány — FIGYELMEZTETÉS. A `GLOSSZA`: a `strong_glossza_en` nem az
újraszámolt STEPBible-glossza (pl. KJV-Strong eredetű érték) — BUKÁS.

**`adat/nyilt_angol.tsv`** — a nyílt mag szabad szövegének gépi angol fordítása (forrásréteg; **gépi**, nem kézi). Írja:
`eszkozok/nyilt_mag_angol.py betolt` (a fordítást a Sonnet-subagent végzi a `kigyujt` kötegein). Kulcs: `tabla` +
`oszlop` + `sorkulcs`. Olvasás `split('\t')`, írás `'\t'.join()`; a `#`-sor megjegyzés.

| Oszlop | Jelentés |
|---|---|
| `tabla`, `oszlop` | a `nyilt_mag/` fájlja és szabad szöveges oszlopa |
| `sorkulcs` | a sor természetes kulcsa ` \| `-vel (`nyilt_mag_export.SORKULCS`: motívum; motívum + igehely + horgony; motívum + igehely + cél-motívum + cél-igehely; döntés-azonosító) |
| `forras_hash` | a lefordított magyar cellaszöveg SHA-256-jának első 16 jegye; ha a mai cella hash-e más, a fordítás elavult |
| `forras_hu` | a lefordított magyar szöveg (olvasásra; a hash ebből számolható) |
| `angol` | a gépi fordítás |
| `modell` | a fordító ténylegesen futott modellje (a subagent saját kiírt neve) |
| `datum` | a betöltés dátuma |

### 2.51 `kozel_keleti_hatar.tsv` — az ókori közel-keleti határ érintett motívumai (F168, DT616, 2026-11-04)

**Kézi** (a `kozlemeny/KOZEL_KELETI_HATAR.md` „Leginkább érintett motívumok” listájából; a próza-említés a lapok
`grep`-keresésével igazolva). Egy sor egy motívum, amelynél a nemzetközi szakirodalom az ókori közel-keleti (főként
ugariti) anyag bevonását várja. A lexikonlap Kolofonjának „Hatókör” bekezdése (`eszkozok/lexikon_general.py`
`kolofon_kozlemenyek`) minden lapon kimondja, hogy a lap állításai a bibliai korpuszra vonatkoznak és közel-keleti
összehasonlító réteg nincs; a soron álló motívumnál egy további mondat jelzi a szakirodalmi elvárást, és ha a
`proza_emlites` nem üres, egy harmadik azt, hogy a próza közel-keleti említése értelmezés, nem lekérdezés eredménye.
A mondatok sablonszövegek; kézi próza nem változik. Olvasás `split('\t')`; a `#`-sor megjegyzés.

| Oszlop | Jelentés |
|---|---|
| `id` | motívum-id (2.1) |
| `proza_emlites` | ha a lap értelmező prózája közel-keleti hátteret említ: az említés olvasói megnevezése (a Kolofon mondatába kerül, zárójelben); üres = a próza nem említ ilyet |
| `forras` | `scope=… \| forras=… \| ts=…` |

Kulcs: `id`. Új sor, ha egy motívum prózája közel-keleti hátteret kezd említeni, vagy a közlemény listája bővül.
Állapot (2026-11-04): 3 sor — TEREMT-001 (Tiámat-vita), ALVIL-001 (említés nélkül), HODIT-001 (ugariti *rāpiʾūma*).

---

### 2.52 A visszhang-réteg adatkészletei — `Targum_PD`, `Vulgata_Clementina`, `SBLGNT_apparatus`, `TAGNT_valtozatok`, `BDB_rokon_irasok`, `Glossa_Ordinaria` (F176, FELADATOK #176, 2026-11-08; a Glossa: F183)

Öt `konkordancia/` tábla a lexikonlap „visszhang” rétegéhez (ókori fordítások, az ÚSZ kritikai apparátusa és
szövegváltozat-jelölése, a BDB rokon nyelvi írásai). **Generált nézetek** (`eszkozok/visszhang/*.py`): kézzel nem
szerkeszthetők; a fejlécük `#`-kezdetű sorai a proveniencia (forrás, commit/hash, licenc, `ts=`), olvasásuk
`split('\t')`, a `#` sorok kihagyásával. A leírás, a licenc-igazolás és a tételszámok (gépi olvasású tábla):
`konkordancia/VISSZHANG_README.md`. Licenc-sor mindegyikhez a `licencek.tsv`-ben (2.19), dataset-sor a
`datasetek.tsv`-ben (`lexikon_oldal`, `ajanlott`).

**Közös szabály — a versszámozás a forrásé.** Az `igehely` a magyar könyvrövidítés
(`Konyv_normalizalo_tabla.tsv`) és a **forrás** fejezet:verse; a Károli-átszámozás (MT/Vulgata/NRSV ↔ Károli) nincs
elvégezve (tartalmi döntés, DT630). `forras_vers` / `forras_ref`: a forrás hivatkozása szó szerint.
`forras_kulcs` (`igen` | `nem`): az `igehely`-kulcs (a forrás fejezet:verse) ugyanezzel a számmal **létezik-e** a
`Karoli_1908.tsv`-ben; versegyezést nem állít. Az `igehely` a forrás saját számozása magyar könyvnévvel, **nem
Károli-vers**; a Károli-feloldás nézetoldali, a versmegfeleltetésen át (DT630).

| Tábla | Oszlopok |
|---|---|
| `Targum_PD.tsv` | `igehely`, `forras_vers`, `targum` (`Onkelos` \| `Jonatan`), `forras_mu`, `verzio`, `forras_kulcs`, `szoveg` |
| `Vulgata_Clementina.tsv` | `igehely`, `forras_vers` (USFM-kód + fejezet:vers), `forras_kulcs`, `szoveg` (Glossa-lábjegyzet nélkül) |
| `Glossa_Ordinaria.tsv` (F183) | `igehely`, `forras_vers`, `forras_kulcs`, `sorszam`, `jegyzet` — a Vulgata-csomag Glossa-lábjegyzetei (Migne, 1880, közkincs; `eszkozok/visszhang/glossza_import.py`) |
| `SBLGNT_apparatus.tsv` | `igehely`, `forras_vers`, `sorszam`, `forras_kulcs`, `jegyzet` (szó szerint; az alapszöveg nincs benne) |
| `TAGNT_valtozatok.tsv` | `igehely`, `forras_ref`, `szamozas` (`nrsv` \| `kjv` \| `egyeb` \| `na`), `szo_sorszam`, `tipus`, `strong`, `gorog`, `kiadasok`, `hianyzik_ebbol`, `mozgatas`, `jelentesvaltozat`, `forras_kulcs`; a THGNT (`Tyn`) szövege nincs benne, csak a jelölés |
| `BDB_rokon_irasok.tsv` | `strong`, `sefaria_ref`, `nyelv` (`arab` \| `etióp` \| `szír`), `szoalak`, `kontextus` (≤ 120 karakter; a token körüli szövegrész a BDB-szócikkből, nem a szócikk feje, mert az mutatja a rokon szót: DT634), `proveniencia` (soronként: `scope=… \| forras=… \| ts=…`) |

**A `BDB_rokon_irasok.tsv` gyorsítótár.** A lekérdezés tényét a fejléc `# lekérdezve: <Strong> | próbált_alakok=… |
bdb_szócikk=<n> | rokon_írás_sor=<n> | ts=…` sora rögzíti; a **„nincs rokon írás” nem sor**. `bdb_szócikk=0` azt
jelenti, hogy a Sefaria szóalak-indexe nem adott BDB-szócikket — ez **nem azonos** azzal, hogy a szócikkben nincs
rokon írás (`bdb_szócikk≥1`, `rokon_írás_sor=0`).

**Arány-kapu.** A `nyilt_mag_kapu.py` `ARANY` ellenőrzése: forrásonként `<nyílt mag sorai> / <forrás tételszáma> = <arány>%`
(a nyílt mag `elofordulasok.tsv` sorai, amelyeknek `forras_dataset` vagy `szotar` oszlopa a forrást nevezi; sor, nem
egyedi forrástétel — felső becslés); 1% felett FIGYELMEZTETÉS, 5% felett BUKÁS; a küszöbök óvatos mérnöki értékek,
jogi alapjuk nincs.

### 2.53 `visszhang_megfelelok.tsv` — a visszhang-blokk kinyerő táblája (F178.5, FELADATOK #178, DT639, 2026-11-08)

A lexikonlap visszhang-blokkja (4.11) lánc-szavanként azt mutatja, hogy az ókori fordító ugyanazzal a szóval adja-e
vissza a lánc szavát minden láncversben (`n/N`; a felhasználó: „az azonosság a visszhang, nem az eltérés”). A
fordítások (2.52) és a héber szöveg között szóillesztés nincs, ezért a lánc-szó fordításbeli megfelelőjét ez a tábla
hordozza; a generátor csak ebből renderel, a 2.52 tábláit nem írja át. Író: `eszkozok/visszhang/megfelelo_kinyer.py`
(`beolvas`, `lxx`, `ellenoriz`).

| Oszlop | Tartalom |
|---|---|
| `motivum` | a motívum azonosítója |
| `strong` | a lánc-szó (Strong); a lánc-szót nem ez a tábla jelöli ki, hanem a motívumadat (l. „A lánc honnan jön”); a betoldás-sornál a betoldott szó Strongja |
| `igehely` | a láncvers (Károli-alak); a `bdb` sornál üres |
| `forras` | `targum` \| `vulgata` \| `lxx` \| `bdb` (a BDB rokon nyelvi háttere; a brief három értékét ez az egy bővíti) |
| `alak` | a versben álló szó, szó szerint (két előfordulás ` · `-tal); hiánynál üres, és a `megjegyzes` kimondja |
| `lemma` | a szótári alak; a `bdb` sornál a rokon nyelv neve (asszír, arab, etióp, szír, óarámi, Tell el-Amarna, sabeus …) |
| `kiejtes` | magyaros kiejtés: arámi gépi (`heber_kiejtes.kiejt(aram=True)`), görög gépi (a generátor `gepi_atiras` + `gorog_magyaros`), a rokon nyelvi alaké a kinyerőé |
| `jelentes` | rövid magyar jelentés |
| `betoldas` | `igen` \| `nem`: a fordítás a lánc szavát olyan láncversbe teszi, ahol a héberben nincs (külön sor a lapon) |
| `megjegyzes` | legfeljebb egy mondat; az ellenőr javítása `[ellenőri …]` jelöléssel |
| `kinyeres` | `gepi` \| `modell` \| `kezi` |
| `modell` | a kinyerő tényleges modellneve (CLAUDE.md), `gepi` sornál üres |
| `ellenorzes` | az ellenőrző kéz (tényleges modellnév), dátum és mód; **üres: ellenőrizetlen, a lapon nem renderel** |
| `proveniencia` | `scope=… \| forras=… \| ts=…` |

**Kulcs:** `motivum` + `strong` + `igehely` + `forras` (a `bdb` sornál + `alak` + `lemma` + `jelentes`).

**A lánc honnan jön (DT648, ELLENOR_F178 2.).** A lánc-szavakat és a láncverseket a generátor a motívumadatból
vezeti le (`lexikon_general.lanc_szavak`, `lanc_mag`), nem e tábla soraiból; a szabály egy helyen áll:
`sablonok/6_PaRDeS_lexikon_oldal_sablon.md`, „A 4.11 visszhang-blokk szabályai” 0. pont (a hiánymondatok: 8. pont).
A gerincen kívüli helyek a lánc bibliai visszhangjai (a lap 2. szakaszában), nem láncversek; a kinyerés így kis,
rögzített halmazra kell. E tábla csak a cellákat adja: a láncvers, amelynek nincs sora, a lapon „a megfelelő
kinyerése még nem történt meg”; a tábla lánc-szón kívüli sora (HAMART-001: a kálal, H7043) nem renderel.

**Két kéz.** A Targum és a Vulgata megfelelőjét modell emeli ki (`kinyeres=modell`), egy másik kéz ellenőrzi: a
`beolvas --ellenor <modellnév> --atnezes <átnézés.tsv>` gépileg összeveti a nem üres alakot a forrás versszövegével
(NFD, a mellékjelek kódpont-sorrendben; üres alak nem gépi egyezés), a kézi átnézést pedig nem a kód állítja, hanem
az ellenőr soronkénti ítélete az átnézés-bemenetben (`motivum`, `strong`, `igehely`, `forras`, `alak`, `lemma`,
`jelentes`, `atnezo`, `itelet` = `jo` \| `elvet`, `megjegyzes`; ELLENOR_F178 4.). A kulcs a tábla kulcsa: a `bdb` sornál
a nyelv (`lemma`) és a `jelentes` is, mert egy szócikk több alak nélküli sora csak így különböztethető meg. A
`megjegyzes` az ítélet soronkénti, érdemi indoka (mit vetett össze, mi igaz a sorra); a beolvasó elutasítja a
bemenetet, ha egy sorból hiányzik az ítélet, az átnéző vagy az indok, ha egy kulcs kétszer áll, vagy ha ugyanaz a
megjegyzés a sorok ötödénél (de legalább 3 sornál) többször áll (`megfelelo_kinyer.atnezes_ellenoriz`; ELLENOR_F178_2 2.). Az `ellenorzes` csak akkor nem üres, ha a sor gépileg
egyezik (vagy alak nélküli) **és** az ellenőr jóváhagyta; ha a kinyerő és az ellenőr ugyanaz (`modell` =
`--ellenor`), üres marad. Az ellenőr lemma-javítása (`--lemma-javitas`, `[ellenőri lemma-egységesítés …]`) az ellenőr
saját változtatása, ezért a sor csak egy második kéz (nem az ellenőr; lehet a kinyerő) megerősítésével
(`--lemma-megerosites`) ellenőrzött (ELLENOR_F178 3.). A LXX-oszlop gépi, ahol egyértelmű: a vers görög lemmái közül az, amely a héber szóval a
versszintű párokban (`LXX_versszintu_parok.tsv`) a legerősebben társul (Dice-arány ≥ 0,05, legalább kétszeres
különbséggel a következő, más szócsaládú lemmához); a szócsalád az előtag nélküli tő (φθείρω ~ καταφθείρω). Ahol nem
egyértelmű, a sor alak nélkül, ellenőrizetlenül áll (modell-kinyerésre vár). A hiány nem tölthető ki (CLAUDE.md 3.).

**A `bdb` sorok.** A rokon nyelvi alak a `BDB_teljes_unabridged.tsv` szócikkének etimológiai zárójeléből (latin
betűs átírás is: asszír, óarámi, Tell el-Amarna, sabeus) és a `BDB_rokon_irasok.tsv`-ből (arab, etióp, szír írás).
Ha a szócikkben nincs rokon nyelvi adat: egy sor, üres `alak`-kal, „a BDB-szócikkben nincs rokon nyelvi adat”; ha a
szócikk nem azonosítható: „a BDB-szócikk nem azonosítható” — a kettő nem vonható össze.

### 2.54 A Károli-KH javítása a MEK 00161 kiadással — `Karoli_KH_MEK`, `Karoli_KH_javitott` (F177, FELADATOK #177, 2026-11-09)

Három `konkordancia/` tábla és egy alias-tábla a Károli-margó kereszthivatkozásainak (KH) ellenőrzéséhez. Író:
`eszkozok/karoli_kh_mek.py` (`kivonat`, `osszevet`); a leírás, a SHA-256, a kiadás-azonosítás és a licenc:
`konkordancia/Karoli_KH_MEK_README.md`. Olvasásuk `split('\t')` (a `csv` modul nem használható, CLAUDE.md); a `#` kezdetű
fejsorok kihagyandók. A nyers RTF nem része a repónak.

| Tábla | Oszlopok |
|---|---|
| `Karoli_KH_MEK.tsv` | `igehely` (STEP-alak), `kapcsolodo` (STEP-alak; üres, ha a MEK sora nem értelmezhető), `mek_alak` (szó szerint), `proveniencia` |
| `Karoli_KH_MEK_konyvaliasok.tsv` | `forras` (`mek` \| `karoli_1908`), `rovidites`, `step`, `megjegyzes` |
| `Karoli_KH_MEK_versszerkezet.tsv` | `konyv` (STEP), `fejezet`, `versszam` (a MEK vers-szerkezete) |
| `Karoli_KH_javitott.tsv` | `igehely`, `kapcsolodo` (a HunKar-tábla alakja: a tartomány `A-B`), `szint`, `forras`, `indok`, `proveniencia` |

**A `szint` (három érték, sor-szinten).** `megerositett`: a HunKar-sor és a MEK a versen ugyanazt listázza (a tartomány
mindkét végpontját), és a forrás- és a célvers létezik (a `Karoli_1908.tsv`-ben vagy a MEK vers-szerkezetében);
`kiesik`: a sor csak a HunKar-ban van, és a MEK a versen semmit nem ad (gyanús és nem gyanús vers egyaránt; a sor nem
törlődik); `jelolt`: a versen eltérő a két lista, vagy a hivatkozás csak a MEK-ben szerepel, vagy az egyező sor
hivatkozott verse nem létezik — **döntés nélkül** (CLAUDE.md 2. szabály), az `indok` tartalmazza a versellenőrzést
(`hibas_hivatkozas=<vers>`; `ertelmezhetetlen` a MEK nem értelmezhető sorára) és a TSK-támogatást (`tsk=igen|nem`, a
`karoli_kh_epseg.py` ±3 vers szabálya; a visszautalás a HunKar- és a MEK-listán; a `jelolt` és a `kiesik` soron egyaránt, a `kiesik` indoka `mek_ures_vers;tsk=…`; a jelölés nem változtatja a szintet). A `forras`: `HunKar+MEK` \| `HunKar` \| `MEK`.

**Fogyasztók.** A `karoli_kh_szuro.py` ebből szűr: a `megerositett` szint jut a lapra / a KH-indexbe, a `kiesik` és a
`jelolt` nem (a jelöltlistán marad). A `Karoli_kereszthivatkozasok_gyanus.tsv` archívum (a karantén megszűnt, DT650).

---

### 2.55 A `kapcsolodas` Károli-idézete — a CI E34 szabálya (`eszkozok/ellenorzes/szabalyok.py`) (F166, DT614, 2026-11-04; 2.50-ről átszámozva: F184, N-F166a)

Nem új tábla, hanem az `elofordulasok.tsv` (2.2) `kapcsolodas` mezőjének **tartalmi kötése**. A mező az 1/a-próza szó szerinti szövegének forrása (`eszkozok/lexikon_general.py`, 1/a-blokk), ezért a Károli-idézetet az adatban kell megfogni, nem csak a kész lapon (olvasói kapu, IDEZET).

- **Szabály.** A `kapcsolodas` minden idézőjeles (`„…”` vagy `"…"`), legalább három szavas részlete egyezzen a sor `igehely` mezőjének Károli-szövegével (`konkordancia/Karoli_1908.tsv`; tartomány esetén minden verse egybefűzve), **vagy** a mező tartalmazza a „saját fordítás” jelölést.
- **Normalizálás és egyeztetés** (az olvasói kapuval azonos, `olvasoi_kapu.karoli_egyezik`): kisbetű, ékezet- és írásjel-független; szavanként 0,75-ös hasonlósági tűrés (a Károli régies helyesírása); a `...`, `…` és `[…]` szerint darabolt részletek mindegyike sorrendben követi a vers szavait, a szószámmal arányos kihagyással. Más igealak vagy más szó (kihirdetem ↔ kiáltom) eltérés.
- **Nem versidézet:** a zárójel utáni glossza (`(„…”)`) és a három szónál rövidebb részlet.
- **Jelölés alakja (DT614):** a „saját fordítás” szöveg (kis-nagybetű nélkül; elfogadott még „szó szerint:” és „ford.:”) a `kapcsolodas` mezőben, ugyanabban a mezőben, mint az idézet. Új jelölő nincs; az olvasói kapu ugyanezt ismeri.
- **Szint** (a kód szerint: `e34_karoli_idezet`; DT666). Találatonként dől el: HIBA, ha a sor `id`-je szerepel az `adat/kiadasok.tsv`-ben (2.46: a kiadott motívum); különben FIGYELMEZTETÉS (az alapszint, `SZINT['E34']`; a 3.11 Szint-oszlopa mindkettőt mondja). Fájlszintű szabály, ezért PR-módban a diff nem minősíti le: a kiadott motívum régi sorának találata is HIBA, és a futás bukik. A futtató jelentése a nem HIBA találatot a JELENTES-számba veszi; `--teljes` módban minden találat JELENTES. A ki nem adott lap helyei az új cikk menetének bemenetei, nem teszik pirossá a main-t.
- **Hatókör.** Fájlszintű, adattáblán futó szabály (mint az E31): a `fajlok` paramétertől független. A szabály nem javít; a találat javítása a lap saját menete (nem a `csv` modullal: `split('\t')`).

### 2.56 `thayer_aranyminta.tsv` — a Thayer vers → jelentéspont hozzárendelés vak mérésének aranymintája (F186, FELADATOK #186, 2026-11-10)

**Kézi tábla, nem generált** (a 2.28 BDB-aranyminta párja). Egy sor = a vak mérés egy mintasora: egy ÚSZ-hivatkozás a
`thayer_vers_jelentes.tsv`-ből (2.35; `strong` + `sorszam`). A minta eljárása, a kapu és a mutatók a mérés előtt rögzítve:
`naplok/F186_jelentes.md` 1. (rétegzett véletlen 200 sor, seedenként; két független Opus-kitöltő, A és B, akik a gépi
kimenetet nem látták — a seed-202 és a seed-203 kitöltői viszont a gépi bekezdés-vágást igen, ezért e két
seed vaksága **korlátozott** (ELLENOR_F186 1c; a mérvadó, valóban vak mérés a seed-204, a nyers forrásbekezdéseken); az eltérésekről a végrehajtó ítél a forrásszöveg alapján). Az első két sor `#` megjegyzés, a harmadik a
fejléc. Olvasás `split('\t')`. **Mérési adat, nem study-adat.** A `teszt_vers_jelentes.py` `Aranyminta` osztálya a mai táblát
veti össze vele (hibaosztályonként).

| Oszlop | Jelentés |
|---|---|
| `seed` | a minta seedje (`201`: a javítás előtti mérés; `202`: a T2 utáni független mérés; `203`: a második szabálykör utáni független mérés, a kapu mérése — 194/200; a tesztek mindháromra épülnek) |
| `azon` | a mintasor azonosítója (`T001`–`T200`, `U001`–`U200`, `V001`–`V200`) |
| `reteg` | `gyakori` \| `ritka` (a Strong ÚSZ-hivatkozásszáma szerint; a két réteg a sokaság egy-egy fele, a minta önsúlyozó) |
| `strong`, `sorszam` | a `thayer_vers_jelentes.tsv` kulcsa (a hivatkozás sorszáma a szócikkben; a szakaszok újraszámozása nem érinti) |
| `gep_konyv_vers`, `gep_utvonal` | a gépi kimenet **a mérés pillanatában** (nem a mai tábla) |
| `A_konyv_vers`, `A_jelentespont`, `A_melyebb`; `B_…` | a két vak kitöltő értéke (a `melyebb` a görög betűs vagy mélyebb szint, nem része a fő mutatónak) |
| `arany_konyv_vers`, `arany_utvonal` | az arany érték: A = B egyezése, eltérésnél vagy a gépitől való egybehangzó eltérésnél az ítélet; a `zaro` a tagolás utáni záró rész (szinonima-jegyzet), a táblában ilyen érték nincs |
| `itelet` | `egyezik` \| `hozzarendeles_hiba` \| `kitolto_alak` (a kitöltő alakja tér el, pl. verstartomány; a gépi helyes) \| `kitolto_hiba` \| `forras_hiba` |
| `osztaly` | a hiba osztálya (`K1` bekezdésen belüli fej, `K1b`/`K1c`/`K1d` alesetei; `K2` hamis bekezdés-eleji fej, `K2b`/`K2c`/`K2d` alesetei; `K3` záró szinonima-jegyzet; `K4` forrás-torzulás; `K5` görög α latin „a.”-ként; `naplok/F186_jelentes.md` 3., 5., 9.) |
| `indoklas` | az ítélet forrásidézettel |
| `kitolto_modell` | a két kitöltő tényleges modellje (`A=…; B=…`) |
| `proveniencia` | `scope=seed-<n> vak minta (<azon>) \| forras=Thayer.lexicon + két vak Opus-kitöltő + kézi ítélet (<modell>) \| ts=<nap>`; a seed-202/203 sorain „két korlátozottan vak Opus-kitöltő (… a gépi bekezdés-vágást látták …)” |

### 2.57 `visszhang_tanuk.tsv` — a hatástörténeti szakasz tanúrétege (F183, FELADATOK #183, 2026-11-11)

A lexikonlap „9. Hatástörténet: ókori fordítások és értelmezők” szakaszának „Ókori értelmezők” része ebből a táblából
renderel. Egy sor = egy ókori értelmező (tanú), aki a motívum egy helyét **ugyanazzal a kapcsolattal** olvassa, amelyet a
lap leír. A keresési találat (a tanúindex, `konkordancia/Tanu_*` — 2.52 mellett F191; a Chain Lineage Browser) jelölt,
nem a lap sora: a lapra csak e tábla ellenőrzött sora kerül (CLAUDE.md 2. szabály). Író:
`eszkozok/visszhang/tanu_kinyer.py` (`beolvas`, `cl`, `ellenoriz`); a Chain Lineage-lekérdezés:
`eszkozok/visszhang/chain_lineage.py`.

| Oszlop | Tartalom |
|---|---|
| `motivum` | a motívum azonosítója |
| `igehely` | a motívum helye (Károli-alak, az `elofordulasok.tsv` `igehely`-e); csak Remez- vagy Sod-szintű hely (a generátor a többit nem rendereli) |
| `tanu_hely` | ahol a tanú a kapcsolatot teszi: a tárgyalt vers(ek), Károli-alakban, `; `-vel |
| `hagyomany` | `gorog` \| `latin` \| `szir` \| `rabbinikus`; helyenként hagyományonként legfeljebb egy ellenőrzött sor |
| `tanu` | a szerző (magyar névalak, ahol van) vagy a rabbinikus mű |
| `mu` | a mű címe (a forrás alakjában); szerkesztői döntéssel olvasói (magyar) alakban is állhat (D44 (2), P5), ekkor a `proveniencia` és az `ellenorzes` a forrás alakjára szól. Latin cím, ha Clavis-szám (CPL, CPG) igazolja, a számmal és a forrás-URL-lel a `proveniencia` toldásában; különben a forrás alakja (DT1143, a szerkesztő: „Latin, különben eredeti”). A `tanu_kinyer.py` újrafuttatása a kézzel javított címet a forrás alakjára írná vissza. |
| `kor` | a felhasznált tanúindex évszáma szerinti század (`N. sz.`; a HCF éve zárójelben), így ugyanaz a szerző egy századot kap; hogy az év a szerző életének melyik adata, a repó nem mondja meg (DT1370 #4); ahol a repó évet nem ad, üres, a lapon „nincs adat” — emlékezetből nem tölthető |
| `kapcsolat` | egy mondat, **saját szavakkal, idézet nélkül**: mit lát a tanú; a `gepi` sornál a lánc magversei |
| `forras` | `hcf` (HistoricalChristianFaith metaadat + a helyi szöveg olvasása) \| `sefaria` (Sefaria-szöveg olvasása) \| `glossa` (a Glossa Ordinaria jegyzete, `konkordancia/Glossa_Ordinaria.tsv`) \| `chain_lineage` (tényadat) |
| `forras_url` | a forrás helye (a `chain_lineage` sornál a lekérdezés JSON-végpontja) |
| `lekerdezve` | a lekérdezés napja |
| `biblindex` | `igen`, ha a Chain Lineage-tanú a BiblIndex-láncból jön; különben üres |
| `kinyeres` | `modell` \| `gepi` |
| `modell` | a kinyerő tényleges modellneve; `gepi` sornál üres |
| `ellenorzes` | a második kéz (tényleges modellnév, dátum, a soronkénti indok), a `gepi` sornál a lekérdezés újrafuttatása; **üres: ellenőrizetlen, a lapon nem renderel** |
| `proveniencia` | `scope=… \| forras=… \| ts=…` (a HCF-sornál a `hcf_id` és a nyers adatbázis sha256-ja) |

**Kulcs:** `motivum` + `igehely` + `hagyomany` + `tanu` + `forras`.

**Szöveg nincs a táblában.** A HCF-idézetek egy része jogvédett (2.52 mellett: `konkordancia/Tanu_index_README.md`), a
Chain Lineage Browser licencet nem ad meg (a felhasználó döntése, 2026-11-11: csak tényadat és hivatkozás), a Sefaria-
szövegek licence szövegenként eltér. Ezért a tábla csak tényadatot és egy saját szavas mondatot hordoz; az olvasott
szöveg a kinyerő és az ellenőr munkaanyaga, a repóba nem kerül.

**Két kéz.** A `modell` sor `kapcsolat` mondatát egy másik modell ellenőrzi a forrásszövegen (a mondat hű-e, a tanú
ugyanazt a kapcsolatot látja-e, a szerző, mű és kor egyezik-e, nem szó szerinti idézet-e); az ítélet soronkénti, érdemi
indokkal áll az átnézés-bemenetben (`motivum`, `igehely`, `hagyomany`, `tanu`, `atnezo`, `itelet` = `jo` \| `elvet`,
`megjegyzes`). A `gepi` sor a lekérdezés újrafuttatásával ellenőrzött: a sor csak akkor íródik, ha a megadott szerző és
mű a válaszban a lánccsalád minden magversét idézi.

**Forrásmegjelölés a lapon** (a felhasználó jóváhagyásával, 2026-11-11): a Chain Lineage-tanúnál a böngésző
(Blidstein, Inowlocki, Verheyden; URL, lekérdezési dátum) és a bibliai hivatkozások eredete (BiblIndex, Institut des
Sources Chrétiennes, CNRS – HiSoMA, Lyon); a HCF-tanúnál a HistoricalChristianFaith adatbázis; a rabbinikusnál a Sefaria.

### 2.58 `vitatott_forrasok.tsv` — a vitatott pontok lektorált szakirodalma (F183, K67f, 2026-11-11)

A felhasználó döntése (2026-11-11, „mehet”): a lexikonlap 10. Értelmezés „⚠️ Vitatott pontok” részében minden vitatott
ponthoz legfeljebb egy lektorált forrás (folyóiratcikk vagy tudományos kiadó könyve) OpenAlexből, Crossrefből vagy
DOAB-ból, DOI-val vagy nyílt eléréssel, egymondatos, saját szavas összefoglalóval; a forrás ugyanarról a kérdésről szóljon,
ne csak a témáról. Ha nincs ilyen, a sor ezt mondja ki (hiány-sor). Író: `eszkozok/szakirodalom_kinyer.py` (`beolvas`,
`ellenoriz`); a keresés naplója a motívum jelentésében (HAMART-001: `naplok/F183_akademiai_kereses.md`).

| Oszlop | Tartalom |
|---|---|
| `motivum` | a motívum azonosítója |
| `pont` | a vitatott pont félkövér címe a forrásprózában, a záró pont nélkül (a generátor ezt keresi: `**<pont>.**`) |
| `szerzo`, `cim`, `megjelenes`, `ev` | a bibliográfiai adat az API válaszából; a hiány-sornál üres |
| `doi`, `url` | a forrás-sornál legalább az egyik kötelező |
| `nyilt_eleres` | `igen` \| `nem` (az API szerint) |
| `osszefoglalo` | egy mondat, saját szavakkal, idézet nélkül; csak azt állítja, amit a kinyerő a forrásból (legalább az absztraktból) olvasott; a hiány-sornál a hiány kimondása |
| `lekerdezes` | a lekérdezés URL-je (vagy a napló hivatkozása) |
| `lekerdezve` | a lekérdezés napja |
| `kinyeres`, `modell` | `modell` \| `kezi`; a kinyerő tényleges modellneve |
| `ellenorzes` | a második kéz (tényleges modellnév, dátum, indok); **üres: a lapon nem renderel**; az új vagy változott (`osszefoglalo` vagy `ellenorzes` mezője az `origin/main`-hez képest) nem üres sorban kötelező a `[összefoglaló-lenyomat: <8 hex>]` jelölés (az `osszefoglalo` UTF-8 SHA-256-jának első 8 jegye; `python eszkozok/vitatott_lenyomat.py <motivum> <pont>`; CI E54, D44), a változatlan régi sor mentes |
| `proveniencia` | `scope=… \| forras=… \| ts=…` |

**Kulcs:** `motivum` + `pont`. A lapon: a pont bekezdése után „*Szakirodalom:* …” sor; a forrás-sor teljes hivatkozása a 12.
Irodalom „Szakirodalom (a vitatott pontokhoz)” listájában (`lexikon_general.szakirodalom_beszur`).

### 2.59 `lap_befagyasztas.tsv` — a befagyasztott lexikonlapok (F212, DT816, 2026-11-12)

A felhasználó döntése (2026-11-12, „Igen, így”): a hét régi lap (KIRALY-001, TEREMT-001, ALVIL-001, MENNY-001,
ANTROP-001, HODIT-001, TEREMT-002) befagyasztva várja az újraírást; új cikkként, nulláról készül (F123). A
generátorjavítások után a lapja **nem generálódik újra**; az adata és a forrása a helyén marad, a nyílt magban az
adata benne marad. Egy hely, gépileg olvasható: a jegyzéket csak az `eszkozok/lap_befagyasztas.py`
(`befagyasztott_idk`) olvassa, és ebből kapja a generátor (`lexikon_general.run`: a lapot nem írja), az E28
(`ellenorzes/szabalyok.py`: nem veti össze; a jelentés megnevezi a kihagyott lapot) és az állítás–adat kapu
(`ellenorzes/allitas_adat.py --minden`: nem méri).

| Oszlop | Tartalom |
|---|---|
| `id` | a motívum azonosítója |
| `ok` | miért befagyasztott, és mi következik (pl. „új cikkként, nulláról készül újra (F123), később”) |
| `dontes` | a döntés forrása: a felhasználó szava, dátummal; a döntés azonosítója |
| `datum` | a befagyasztás napja |

**Kulcs:** `id`. A sor törlése (a lap új cikkének elkészültekor) a befagyasztást megszünteti: onnantól a lap
generálódik, és az E28 újra méri.

### 2.60 `heti_terv.tsv` — a heti terv sávonként (F222, FELADATOK #222, 2026-11-15)

A heti beosztás kézi adata: **terv**, nem leltár. Az oldalt az `eszkozok/heti_beosztas.py` generálja; a sorokhoz a
valós állapotot a brief fejlécéből és a PR-ból számolja, és ha van, az felülírja az `allapot_kezi` értékét. Az
orkesztrátor tölti, a felhasználó jóváhagyja (`jovahagyva`). A kimenet nézet: a tervet itt kell szerkeszteni.

| Oszlop | Tartalom |
|---|---|
| `het` | a keret-hét kezdete, `ÉÉÉÉ-HH-NN`: **szombat** (a keret szombaton 14:00 UTC-kor nullázódik); a hét a következő szombat 14:00 UTC-ig tart |
| `sav` | `SYSTEMS` · `CONTENT` · `SERVER` · `USER` · `BUSINESS` · `DESIGN` (a brief `sav` mezőjének értékei) vagy két keretsor: `FELMERES` (a „felmérés” munkatípus saját kerete) · `ORKESZTRACIO` (az orkesztrátor saját kerete; a felhasználó, 2026-11-15) · `TARTALEK` |
| `sorrend` | egész: a sor helye a sávon belül (a hét sorrendje) |
| `tetel` | a tétel: `F<nn>` vagy `#<nn>` (brief száma: ebből jön a valós állapot), `PR#<nn>` (PR; az állapota a PR-ból), `N-…` / szabad szöveg (csak kézi állapot), `-` (nincs konkrét tétel: a sor csak a célt és a keretet viszi) |
| `cel_a_het_vegere` | olvasói nyelven: mi legyen kész a hét végére |
| `modell` | a tervezett modell (és effort, ha eltér); `-`, ha még nincs kijelölve |
| `becsult_keret_szazalek` | egész 0–100: a heti keret hány %-át viszi a sor. Egy hét sorainak összege 100 (a tartalék is sor) |
| `allapot_kezi` | üres, vagy `kesz` · `csuszik` · `blokkolt` · `elhagyva`; az utolsó háromhoz indok kell: `csuszik: <indok>`. A valós állapot (brief, PR) felülírja |
| `jovahagyva` | `igen` (a felhasználó jóváhagyta) · `javaslat` (az orkesztrátor javaslata) |
| `eredeti_keret_szazalek` | üres (= a `becsult_keret_szazalek`), vagy 0–100 közötti egész: a hét elején becsült keret, átcsoportosítás után is megmarad. Az oldal a mért fogyás mellett mutatja: „tervezett X% (eredetileg Z%) → mért Y%”. A 100%-os összeg-szabály a `becsult_keret_szazalek`-ra vonatkozik |
| `session_minta` | üres, vagy `;`-vel elválasztott részszövegek; kis- és nagybetűtől függetlenül illesztődnek a session címére, és az illeszkedő session mért fogyása erre a sorra számít (a hozzárendelés: lent) |
| `megjegyzes` | szabad szöveg; a `Te:` kezdetű megjegyzés a felhasználó teendője, az oldal tetején is megjelenik |

**A mért fogyás soronként** (`--meres`): egy session legfeljebb egy sorhoz számít, ebben a sorrendben: (a) a sor `session_minta` részszövege illeszkedik a session címére; (b) a sor `tetel` mezője brief-szám (`F<nn>` / `#<nn>`), és a címben az `F<nn>` szóhatárral áll (utána betű megengedett: `F218a`); (c) az `ORKESZTRACIO` sor megkapja az orkesztrációba sorolt összes sessiont. Több illeszkedő sor közül a hét sorrendje szerinti első nyer. A sor mért fogyása a hozzá rendelt sessionök egységeinek összege, a sávösszeggel azonos kalibrációs szorzóval %-ra váltva; ami nem rendelhető sorhoz, az csak a sáv összegében látszik. Mérés nélkül az oldal a „X% keret” jelölést mutatja.

**Kulcs:** `het`, `sav`, `sorrend`. **Szabály:** lezárt tétel a mostani hét tervében nem áll: a `lezarva` brief vagy a
`kesz` sor az oldalon csak a „Visszanézés” blokkba kerül (a felhasználó, 2026-11-15: „semmilyen lezárt tétel nem
kell bele”). A sor a táblából nem törlődik: a lezárt hét sorai adják a visszanézést.

### 2.61 `heti_keret.tsv` — az elhasznált heti keret (F222, 2026-11-15)

Kézzel megadott érték, sávonként és hetente egy sor. A gépi mérés (`eszkozok/keret_meres.py`, 2.63–2.65) tölti az oldal
„elhasznált” oszlopát, ha a generátort a `--meres` kapcsolóval futtatják; a kézzel megadott érték erősebb a mértnél.

| Oszlop | Tartalom |
|---|---|
| `het` | mint a 2.60-ban |
| `sav` | mint a 2.60-ban (a keretsorok is), és a mért `ORKESZTRACIO` (a gyökér-orkesztrátor) meg `ISMERETLEN` (nem rendelhető sávhoz) |
| `elhasznalt_szazalek` | egész 0–100: a heti keret hány %-át használta el a sáv |
| `ts` | a mérés ideje, `ÉÉÉÉ-HH-NNTÓÓ:PP` (UTC) |
| `forras` | honnan jött az érték (pl. `get_usage`, `becsles`) |

**Kulcs:** `het`, `sav`. Ha egy hétre nincs sor, az oldal „nincs megadva” jelzést ír, nulla értéket nem talál ki.

### 2.62 `otlettar.tsv` — az ötlettár (F222, 2026-11-15)

A szétszórt felvetések egy helye. **Csak nyilvántart:** a tétel itt nem döntés és nem feladat; a döntés a `DONTESEK.md`-be,
a feladat briefbe kerül, és ide csak a hivatkozás. A „felmérés” munkatípus kimenete döntés vagy brief-javaslat; az
állapot `felmerendo` tételei a heti beosztás „Felmérés / ötlet” sávjában jelennek meg.

| Oszlop | Tartalom |
|---|---|
| `id` | `OT<nnn>`, egyedi, nem változik |
| `sav` | `SYSTEMS` · `CONTENT` · `SERVER` · `USER` · `BUSINESS` · `DESIGN` |
| `cim` | olvasói nyelven: mi a felvetés |
| `forras` | ki, mikor, hol: a felhasználó vagy más, a dátum, és a hely (memóriafájl, jegyzet, brief, DT/N) |
| `allapot` | `otlet` · `felmerendo` · `elvetve: <hivatkozás>` · `briefbe_ment: <hivatkozás>` (az utolsó kettő hivatkozása kötelező: DT, F vagy a felhasználó szava dátummal) |
| `megjegyzes` | szabad szöveg: mi a következő lépés, mi a feltétele |

**Kulcs:** `id`. Az állapot a felhasználó szavából jön: felvetést nem rögzítünk döntésként (a felhasználó, 2026-11-01).

### 2.63 `keret_sulyok.tsv` — a keretfogyás súlytáblája (F222, 2026-11-15)

A `eszkozok/keret_meres.py` ebből súlyozza a session-átiratok üzeneteit: modellenként és tokenfajtánként a nyilvános
listaár. Csak az **arány** számít (az érték „ár-egyenérték”: USD a listaáron); a százalékot a 2.65 kalibrációja adja.
A sort a modellnév **leghosszabb egyező előtagja** választja (`claude-opus-5-5` a `claude-opus-5` előtt). Ismeretlen
modellre a család (opus / sonnet / haiku / fable) első sora szolgál, és a mérés jelzi.

| Oszlop | Tartalom |
|---|---|
| `modell` | a modellnév előtagja, kötőjelekkel (`claude-sonnet-5-5`) |
| `csalad` | `opus` · `sonnet` · `haiku` · `fable` (a Fable a saját keretéből is fogy: külön összegként látszik) |
| `input`, `cache_5m`, `cache_1h`, `cache_olvasas`, `output` | az ár USD / millió tokenre: a bemenet, a gyorsítótár-írás (5 perces, 1 órás), a gyorsítótár-olvasás, a kimenet |
| `forras` | az árlista címe és a lekérés dátuma (kötelező) |

**Kulcs:** `modell`. Az árlista változásakor a sor frissül, a forrásban az új dátummal; a régi mérések újraszámolhatók.

### 2.64 `keret_munkamappa.tsv` — a munkamappa → sáv kézi leképezés (F222, 2026-11-15)

A mérés a session sávját így találja meg: **(1) ez a tábla** → (2) a session címének előtagja (`SYSTEMS · …`,
`CONTENT · …`, `Felmérés: …`) → (3) az ág briefjének `sav` mezője → `ISMERETLEN`. Ide azok a munkamappák kerülnek,
amelyek sávja gépileg nem érhető el (pl. a gyökér-orkesztrátor).

| Oszlop | Tartalom |
|---|---|
| `munkamappa` | a session munkamappájának (cwd) egy jellemző részlete, kis-nagybetűtől függetlenül (pl. `orkesztrator-uj-cikkek`) |
| `sav` | `SYSTEMS` · `CONTENT` · `SERVER` · `USER` · `BUSINESS` · `DESIGN` · `FELMERES` · `ORKESZTRACIO` |
| `megjegyzes` | ki és mikor adta a leképezést |

**Kulcs:** `munkamappa` (az első egyező sor érvényes).

### 2.65 `heti_keret_meres.tsv` — a keret kalibrációs pontjai (F222, 2026-11-15)

A szolgáltató alkalmazásában látott százalék egy időpontban. Az orkesztrátor tölti az alkalmazás adataiból. A mérés ebből
számol szorzót: a súlyozott egység hány százalék (a legkisebb négyzetek módszere az origón át, a hét pontjaiból; külön
szorzó a heti és a Fable keretre). Pont nélkül a mérés csak arányokat ad, százalékot nem.

| Oszlop | Tartalom |
|---|---|
| `ts` | az időpont, `ÉÉÉÉ-HH-NNTÓÓ:PP` (UTC); a keret-hét a szombat 14:00 UTC-től tart |
| `heti_szazalek` | a heti keret (minden modell) elhasznált része, 0–100 |
| `fable_szazalek` | a Fable-keret elhasznált része, 0–100 |
| `forras` | honnan jött a két érték (kötelező) |

**Kulcs:** `ts`. **Pontosság:** az arány megbízható, a százalék becslés (a keretet a szolgáltató nem a listaár szerint számolja;
a pontok kevesek). A Fable szorzója 0%-os pontból nem számolható.

### 2.66 `lapgen_bemenetek.tsv` — az új lapgenerátor bemeneti jegyzéke (F218a, FELADATOK #218, 2026-11-13)

Az új lapgenerátor (`eszkozok/lapgen/`) bemeneti rétege csak azt a fájlt nyitja meg, amelynek sora van ebben a
táblában: az útvonal innen jön, a kódban adat-útvonal nem áll. Egy sor egy bemenet. A `B01`–`B64` azonosító a
generátor-térkép számozása (`naplok/F218_GENERATOR_TERKEP_SPEC_2026-11-13.md` 2. pont), az új bemenet `B65`-től
számozódik. A sor a bemeneti függvényével együtt, szeletenként kerül be: sor függvény nélkül és függvény sor
nélkül hiba (a `lapgen/tesztek` statikus tesztje őrzi).

| Oszlop | Tartalom |
|---|---|
| `id` | a bemenet azonosítója (`B<nn>`); kulcs |
| `utvonal` | repó-relatív útvonal, `/` elválasztóval; több fájl `;`-vel; a `*` glob, az `<ID>` a motívum azonosítója; nem fájl-forrásnál `-` |
| `leiras` | mit ad a bemenet a lapnak |
| `kotelezo` | `igen` / `nem`. Kötelező bemenet hiánya BUKÁS; opcionális hiánya kimondott hiány a lapmodellben, nem üres lista |
| `javitas` | a kötelezően alkalmazott javítótábla B-azonosítója, vagy `-` |
| `frissesseg` | `-`; `hash:<B…>` (pillanatkép: a megnevezett bemenet hash-éhez kötve); `strong_halmaz` (a mai Strong-halmazhoz kötve) |
| `allapot` | `aktiv` / `kivezetve` / `nem_vizsgalt` / `reszleges`: a forrás állapota; a lap forrás-állapotot leíró mondatai ebből és a sablontáblából jönnek |
| `licenc_kulcs` | a `licencek.tsv` kulcsa (`dataset`), vagy `-` |
| `olvasoi_nev_kulcs` | a forrás olvasói neve: az `olvasoi_nevtabla.tsv` `forras` típusú kulcsa, vagy `-` |
| `irodalom` | a 12. szakasz (Irodalom és idézés) és a Kolofon forráslistája (DT901, S8c): `-` a bemenet nem áll a listán (a generátor saját infrastruktúrája: licencleltár, kiejtési szabályok, szabálymodul, a rések forrásjegyzéke és a kézi forrás, döntések, befagyasztás, könyvnév-normalizáló, névtábla, sablontábla, jegyzék), és a fájl nélküli, nem vizsgált forrás (B73; ha fájlja lesz, licenckulccsal és `licenc` értékkel kerül a listára); `licenc` a licencleltár címkéjével áll; a szótárszöveg magyar fordítását hordozó tábla (B14, B15, B18) `forditas`; `nyilt_mag`, `elofordulas`, `forditas`, `doi` a licenc olvasói alakja (a sablontábla `irod.licenc.<érték>` sora) |
| `forras` | `PROVENIENCIA` (1.5): honnan jön a sor |

**Kulcs:** `id`. A táblát kézzel írjuk (`forras=manual`), a szelettel együtt. Pontosan egy sor magára a táblára
mutat (`B68`): a jegyzék olvasása így kerül az olvasási naplóba (naplózás nélküli olvasás nincs); e sor nélkül a
generátor nem indul el.

**A forrás-állapot és az adat (GK-28, S7).** Ahol a lap egy forrás állapotáról mond mondatot, az `allapot` és az adat tényleges állapota együtt dönt, és ellentmondásuk BUKÁS: a `reszleges` forrás (B64, a Targum szövege) nem fedheti az egész Ószövetséget, az `aktiv` igen, és a lap a nem fedett könyv versére „nincs Targum-forrás”-t mond; a `nem_vizsgalt` forrás (B73, a Peshitta; az útvonal glob, ma nincs találata) fájlja nem lehet meg, és ilyenkor áll a „nem vizsgált” mondat. A fájl nélküli forrás (útvonala `-`, licenckulcsa `-`) állapota ugyanígy dönt: a B75 (az ókori közel-keleti összehasonlító réteg) `nem_vizsgalt` állapotában áll a Kolofon hatókör-mondata és a módszertani elvek bekezdése („ilyen réteg a munkában nincs”); más állapotnál a mondat hamis volna, és a generálás megáll (S8d, DT911 4.).

**A Kolofon bemenetei (S8d, DT911).** A B48 a lap kiadásai, a szerző vizuális átnézései és a szerző által jóváhagyott javítások (`kiadasok.tsv`, `lap_atnezesek.tsv`, `lap_javitasok.tsv`; az átnézés `idezet` mezője nem kerül ki), a B49 a modell-lektor kérdéslistája (napló; csak a lektor modellje, a kérdések száma és a dátum jön belőle; adattáblába költözése a 218c-ben), a B50 a közel-keleti határ motívumai. Mindhárom `irodalom` értéke `-`: a lap saját metaadata, a forrástáblán nem áll. A forrástábla a 12. szakasz forrás-halmazát használja (DT901), és a származtatott tábla CC BY-os bemeneteit (a `bdb_vers_jelentes.tsv`, 2.29: MACULA, OSHL, TAHOT) saját soron, saját licencükkel nevezi (F212; `konfig.KOLOFON_SZARMAZTATOTT`).

### 2.67 `lapgen_sablonok.tsv` — a lap gépi mondatai (F218a, DT823, 2026-11-13)

A lap látható szövege csak kézi prózából, strukturált értékű sablonmondatból vagy szó szerinti idézetből jöhet
(DT823; a szabály szövege: `sablonok/6_PaRDeS_lexikon_oldal_sablon.md`). Ez a tábla a sablonmondatok egyetlen
helye: a megjelenítő más forrásból gépi mondatot nem ír.

| Oszlop | Tartalom |
|---|---|
| `kulcs` | a mondat azonosítója; kulcs |
| `mondat` | a mondat helyőrzőkkel: `{nev}`; `{nev\|a}` / `{nev\|A}` határozott névelőt tesz az érték elé (a / az); listánál a `\|` utáni szöveg az elválasztó (`{elemek\|; }`), két elválasztóval az utolsó elem előtti külön adható (`{elemek\|, \| és }`). A mondatban Markdown-jelölés állhat |
| `parameterek` | a helyőrzők kötött típusa, vesszővel elválasztva (`db:szam, hely:igehely`), vagy `-`. Típusok: `szam`, `tizedes(<jegy>)`, `nev(<névtábla-típus>)`, `igehely`, `strong`, `motivum`, `horgony`, `datum` (ÉÉÉÉ-HH-NN; `datum(pont)`: ÉÉÉÉ.HH.NN; `datum(nap)`: a nap két jegyen, a dátumtartomány végéhez), `lathato` (másik látható szöveg: próza, idézet vagy sablonmondat), `lista(<elemtípus>)`. Nyers szöveg paraméter nem lehet |
| `szakasz` | melyik lapszakasz használja |
| `eredet` | a régi generátor szimbóluma, ahonnan a mondat betűre átjött, vagy `uj` (új vagy javított mondat) |
| `dontes` | az `uj` mondat jóváhagyása: a felhasználó szava dátummal, vagy `var` (jóváhagyásra vár) |

**Kulcs:** `kulcs`. Az `eredet=uj` sorokat a felhasználó hagyja jóvá; a betűre átvett mondat nem igényel
jóváhagyást.

### 2.68 `olvasoi_nevtabla.tsv` — a belső kulcsok olvasói neve (F218a, DT823, 2026-11-13)

Minden belső kulcsnak (forrás, mező, állapot, szerep, háló, igazolás, azonosság és a többi zárt értékkészlet)
olvasói neve van ebben a táblában; a lapra a kulcs soha nem kerül, csak a neve. **Ismeretlen kulcs kemény
hiba**: a generátor megáll, nem írja ki a kulcsot.

| Oszlop | Tartalom |
|---|---|
| `tipus` | a kulcs értékkészlete (pl. `forras`, `mezo`, `allapot`, `szerep`, `halo`, `igazolas`, `azonossag`, `pardes_szint`, `megbizhatosag`, `azonositas_modja`, `konyv`) |
| `kulcs` | a belső kulcs, ahogy az adatban vagy a kódban áll |
| `olvasoi_nev` | a név, ahogy a lapon megjelenik |
| `eredet` | a régi generátor szimbóluma, ahonnan a név betűre átjött, vagy `uj` |

**Kulcs:** `tipus` + `kulcs`. Az `eredet=uj` sorokat a felhasználó hagyja jóvá.

**A `cimke_cella` típus (DT869).** A szótári szakaszcímke (`szotar_szakasz_cimke.tsv` `cimke_hu`) cellakezdő
alakja: a `kulcs` a címke kulcsa `szotar|strong|bdb_id|szakasz` alakban, az `olvasoi_nev` a címke úgy, ahogy a
táblacella elején áll (nagy kezdőbetűvel, a kezdő névelővel vagy anélkül). Erre azért van szükség, mert a címke a
lap más helyein mondat közben áll, a generátor pedig szöveget nem ír át: a cella értéke az adatban a végleges alak.
Csak annak a címkének kell sor, amelynek a cellakezdő alakja eltér magától a címkétől. A sor kézi adat (a lapon
prózaként áll, nem sablonszövegként). **Kapu:** a cellakezdő alak a címkétől csak a kezdő névelőben és a
kezdőbetűben térhet el, és a kulcsának létező címkére kell mutatnia; különben a generálás megáll.

**Az `ok_cella` típus (DT869, S5; DT884).** Az elutasítási ok címkéjének (`elutasitasi_okok.tsv` `cimke`)
cellakezdő alakja a Minősítés (és a 3. szakasz) „Indok” cellájában: a `kulcs` maga a címke, az `olvasoi_nev` a
címke úgy, ahogy a cella elején áll. Ugyanaz a szabály és ugyanaz a kapu, mint a `cimke_cella` típusnál: csak a kezdő
névelőben és a kezdőbetűben térhet el; különben a generálás megáll. Sor híján a címke változatlanul áll.

**A kapcsolatok típusai (S6).** A `kapcsolat_tipus` a `kapcsolatok.tsv` (2.3) `tipus` értékének neve a táblacellában
és a gráf élén; a `kapcsolat_tipus_mondat` ugyanez mondat közben (kisbetűvel: „43 párhuzam”, „túlnyomórészt kontraszt
jellegűek”); a `motivumkozi_tipus` a `motivum_kapcsolatok.tsv` (2.33) `tipus` értékének neve. A bizonyosság a
`megbizhatosag`, a PaRDeS-szint a `pardes_szint` típus sorait használja (ugyanaz az értékkészlet). A `funkcio` mező
nem névtábla-elem: kézi próza, a cellakezdő alakja az adatban a végleges alak (DT869).

**A 9. szakasz nevei (S7).** A `lanc_konyv` a lánc magjának könyve (kulcs: a könyv rövidítése, a lánc neve a lapon: „a Genezis láncának”, „Genezis-lánc”); ismeretlen könyv kemény hiba, így más könyvű lánc csak új sorral kap nevet. A `szamszo` a kis számok szóalakja a cellában („két különböző szó”, „négy versben”); sor híján a szám áll. A `tanu_hagyomany` a tanúk táblájának (`visszhang_tanuk.tsv`) `hagyomany` értékének neve, a bevezető felsorolásában is.

**A lap elejének és a Jelmagyarázatnak a nevei (S8a).** Az `azonossag` a `motivumok.tsv` `azonossag_tipusa` értékének olvasói mondata a lap elején („**A motívum.**” bekezdés, a meghatározás után); a `szotari_pont_mondatkozi` a 4. szakasz pontjainak neve mondat közben (kisbetűvel, a mozaikszót és a tulajdonnevet kivéve: „4.6 LXX-híd”, „4.13 Károli-megfelelők”), a Jelmagyarázat pontfelsorolásában; a kulcs a pont sorszáma (1–14), a pont címe a `szotari_pont` típus. A `folerendelt_mondatkezdo` a motívum tágabb körének (`motivumok.tsv` `folerendelt_fogalom`) mondatkezdő alakja a lap elején („**A tágabb kör** (…). <alak>.”); a kulcs a motívum azonosítója. A mező a 4.12 bevezetőjében mondat közben, kisbetűvel áll, ezért a mondatkezdő alak adat (DT869 elve, mint a `cimke_cella`). **Kapu:** az alak a mezőtől csak a kezdőbetűben térhet el; sor híján a mező változatlanul áll.

**A 12. szakasz forrásnevei (S8c, DT901).** A lista a számozott szakaszok olvasásaiból áll, fájlonként (a kulcs a fájl útvonala, ahogy a jegyzék (2.66) `utvonal` mezőjében áll, a globbal és az `<ID>` helyőrzővel együtt). Szótárfájlnál két sor kell: az `irod_szotar` a szótár teljes neve (a sor neve; az azonos nevű fájlok egy sorba vonódnak), az `irod_szotar_forras` a fájl neve névelővel (a sor zárójelében); adatfájlnál egy: az `irod_adat` a listaelem-alak (névelő nélkül, nagy kezdőbetűvel; az azonos nevű fájlok egy sorba vonódnak). Az `irod_kulso` a generátor által nem olvasott, de az adatsorokban megnevezett külső forrás neve (kulcs: a visszhang-tábla vagy a tanútábla `forras` értéke). **Kapu:** a listázandó fájlnak pontosan egy neve legyen (szótárként vagy adatforrásként); híján a generálás megáll. A Kolofon forrástáblájában (S8d) a szótárfájl a `kolofon_szotar` nevét kapja (a fájl neve névelő nélkül, nagy kezdőbetűvel; kulcsa ugyanaz az útvonal), az adatfájl az `irod_adat`, a külső forrás az `irod_kulso` nevét; az azonos nevű fájlok egy sorba vonódnak, a sorok a név szerinti rendben. **Kapu:** a szótárfájlnak `kolofon_szotar` neve is kell legyen.

**A Kolofon nevei (S8d, DT911).** A `kiadasi_adat` a lap idézési adatainak egyetlen helye (T8; DT911 1.): `szerzo`, `lexikon_cim`, `kanonikus_alap` (a webcím alapja: a szócikk állandó címe `<alap>/<ID>`, a kiadásé `<alap>/<ID>/<kiadás>`), `nyilt_mag_doi`, `karoli_strong_doi`; a „Hogyan idézd” bekezdés és a forrássorok DOI-ja innen jön, sablonszövegben nem áll. A névcsere (N220) ezeknek a soroknak a cseréje. Az `azonossag_tipus` a `motivumok.tsv` `azonossag_tipusa` értékének neve a Kolofon táblacellájában (a lap eleji olvasói mondat az `azonossag` típus).

**A `kereses_tematikus` típus (F241-KI23.26).** Azok a keresett szavak, amelyek nem a motívum lánc-szavai, egy mondatrészben, ahogy az 1.1 pont mondatában állnak („három tematikus szóra: …”); a `kulcs` a motívum. Csak annak a motívumnak kell sor, amelynek a szókeresése ilyen szót is nézett (a mérés forrássora a `motivumok/[ID].md`-ben); sor híján az 1.1 mondata változatlan (`d11.targy`, ill. `d11.targy.tematikus`).

**A kézi rések forrásnevei (S8b).** A rés kézi forrássorában („*Proveniencia: … | forras=… | …*”) nevezett adatfájl a jegyzéken (2.66) át a `forras` típus nevét kapja (kulcs: a B-azonosító). A `kezi_forrasfajl` a generátor által nem olvasott, de a szerző lekérdezésében nevezett fájl neve (kulcs: a fájl útvonala, ahogy a forrássorban áll). Sor híján a generálás megáll.

**A 3. szakasz nevei (S9a, F218.12).** `vizsgalt_csoport` (`tsk`, `karoli`, `kereses`, `szerkesztoi`): a vizsgált hely jelölésének forráscsoportja a tábla címében és a jelölés forrása sorban („A szavak keresése”, „Szerkesztői felvetés” — a régi lap cseréi szerint, betűre). `halo_kereses` (`strong`, `karoli`, `szotar`, `szopar`, `lxx_tobblet`, `lxx_hid`): a teljesség-mérés hálójának olvasói neve a „Miért került a vizsgálatba” cellában. `korpusz` (`TAHOT`, `TAGNT`): a keresés szövegkorpusza a jegyzetben. Az `ok_cella` a 3. szakaszban is él (az ok a cella elején; 45 sor). **Az `ok_leiras_cella` típus:** az elutasítási ok megjegyzésének (`elutasitasi_okok.tsv` `megjegyzes`) táblacella eleji alakja a 3. szakasz okainak táblájában, a névelővel kezdődő megjegyzésnél; a kulcs az ok címkéje. Az alak a megjegyzéstől csak a kezdőbetűben térhet el, és a kulcsnak megjegyzéssel bíró okra kell mutatnia (a betöltő kapuja: `bemenet/nyelv.py` `ok_leiras_cellaalakok`; eltérésnél BemenetHiba). A melléklet és a Döntési út a megjegyzést változatlanul közli. **A `kereses_megszoritas` típus (S9c, DT926):** a 3. szakasz szókeresés-jegyzetében a keresés megszorítása (pl. „Hif'íl-alakok”); a kulcs a döntésnapló (`jeloltek.tsv`) `forras_kereses` mezőjének `scan:` része a Strong-számok és a zárójeles átírás nélkül, az olvasói név a jegyzetben álló alak. Ismeretlen megszorításnál a bemeneti réteg BemenetHiba-val megáll (`bemenet/vizsgalt.py`).

### 2.69 `tematikus_sajat_szo.tsv` — a tematikus hely saját szava (F218a, DT837, 2026-11-13)

A lánc szava nélküli tematikus hely (az `elofordulasok.tsv` sorának `gerinc_elem` mezője `tematikus:` kezdetű, a
`strong` mezője üres) a 2. tábla sorában a vers saját, nem lánc-szavát mutatja (DT837: a szó adatból jön, nem
lapra szabott kódból, és a 4. szakaszban nem kap szócikket). A szó itt áll, külön kézi táblában: az
`elofordulasok.tsv` szerkezete nem változik, mert a fejlécét az `ellenoriz.py` 16. szabálya és a `betolt.py`
rögzíti. A táblát csak az új lapgenerátor bemeneti rétege olvassa (`eszkozok/lapgen/bemenet/elofordulas.py`,
B67); a régi generátor kódbeli kivétele (`TEMATIKUS_SAJAT_SZO`) az átállásig érintetlen marad.

| Oszlop | Tartalom |
|---|---|
| `id` | a motívum azonosítója (idegen kulcs a `motivumok.tsv`-re) |
| `igehely` | `IGEHELY`: az `elofordulasok.tsv` azonos motívumú sorának igehelye |
| `strong` | `STRONG`: a vers saját szava, amelyet a 2. tábla sora mutat |
| `forras` | `PROVENIENCIA` (1.5): honnan jön a sor; kézi sornál `manual`, a döntés megnevezésével |

**Kulcs:** `id` + `igehely`. A sor csak létező előfordulás-sorra mutathat; olyan sorra, amelynek van `strong`
értéke, nem (a generátor betöltéskor megáll). Üres tábla és hiányzó sor nem hiba: a tematikus sor ilyenkor a
Károli-szót mutatja, saját szó nélkül.

### 2.70 `generalt_nezetek.tsv` — a generált nézetek jegyzéke (F217, FELADATOK #217, 2026-11-15)

A generált nézeteket (a lexikonlap és melléklete, a napló-, index- és nyitott-blokk, a nyílt mag) az ágak nem
commitolják: a main-re érkező minden push után a `feladatok.yml` e jegyzék szerint generálja újra őket
(`eszkozok/generalt_nezetek.py --ir`), egy gépi commitban; a PR-ban a CI ugyanígy, ideiglenesen generál a munkapéldányán,
és a lemezt olvasó kapuk a friss nézeten futnak. Egy sor egy nézet (G-sor). A bemenetek a lapgenerátor bemeneti jegyzékének
(2.66) B-azonosítói: a B-sorok gazdája az, a jegyzék csak hivatkozik rájuk. A lapgenerátort minden fogyasztó a
`generalt_nezetek.lexikon_general()`-en át hívja, amely a G01-sor `parancs` mezőjét futtatja: a generátor cseréjekor csak
ez a mező változik. A terv és a döntések: `naplok/F217_terv.md` (3. és 5. pont).

| Oszlop | Tartalom |
|---|---|
| `id` | a nézet azonosítója (`G<nn>`); kulcs, nem újrahasznosítható |
| `utvonal` | repó-relatív út; az `<ID>` a motívum azonosítója; marker-blokk: `fájl#blokk`; könyvtár: `/` a végén; több fájl ` ; `-vel |
| `leiras` | milyen nézet, és ha kimarad, miért |
| `parancs` | a teljes parancssor; helyőrzők: `{id}` (a lap motívum-ID-je), `{gyoker}` (a kimeneti gyökér: a main-en ideiglenes könyvtár, utána másolás). `=G<nn>`: a megnevezett sor hívása állítja elő |
| `bemenetek` | B-azonosítók (2.66) és G-azonosítók `;`-vel; `B*` = minden aktív B-sor; `B<nn>..B<nn>` tartomány; `!B<nn>` kizárás; nincs: `-` |
| `utana` | G-azonosítók, amelyek előtte futnak (`;`), vagy `-` |
| `orzes` | `szabad` / `befagyasztas` (a `lap_befagyasztas.tsv` lapja kimarad) / `kiadas` (a kiadott lap tartalma csak új `kiadasok.tsv`- vagy `lap_javitasok.tsv`-sorral, vagy csak DT-szám és döntésdátum változásával módosulhat); több `;`-vel |
| `determinizmus` | `det` / `det:PARDES_DATUM` (a dátum a lap `ts=`-éből; tartalomváltozáskor a HEAD commit dátuma) / `nemdet` |
| `kapuk` | a nézetet olvasó kapuk `;`-vel (`E18`, `E28`, `E29`, `E35`, `E38`, `E39`, `olvasoi_kapu`), vagy `-` |
| `gazda` | `action` (a main-en az Action írja, az ág nem commitolja; a lap a születésekor kivétel) / `ag` (az ág commitolja) |
| `futtato` | `jegyzek` (a `generalt_nezetek.py` futtatja) / `workflow` (a `feladatok.yml` saját lépése) / `kezi` |
| `allapot` | `aktiv` / `kimarad` (az ok a `leiras`-ban) |
| `forras` | `PROVENIENCIA` (1.5): honnan jön a sor |

**Kulcs:** `id`. A fejléc előtt `#` kezdetű megjegyzéssor állhat; üres mező helyett `-`. A G01 ID-halmaza: van
`motivumok/<ID>.md` és commitolt lap, és a lap nincs befagyasztva (az új cikk lapját az ág egyszer, a születésekor
commitolja). Gépi kapu: E42 (3.11); a korábbi E28-lista (`eszkozok/ellenorzes/e28_migralt_nezetek.tsv`) kivezetve, adatsor
nem állhat benne.

### 2.71 `naplok/BIZONYITEK_<ID>.md` — a bizonyítéklap (F224.5, FELADATOK #224, 2026-11-16)

A cikkírás B lépése (`MUNKAMENET.md` C-bl): a motívum kulcsverseinek lánc-szavai, együttállásai és gépi jelöltjei,
gyakorisági (véletlen-) alapvonallal, **ítélet nélkül**. Generált Markdown (`eszkozok/bizonyiteklap.py`, fejléce
`<!-- GENERÁLT: … -->`), kézzel nem szerkesztendő; a bíráló (C-bi) és az író (érvvázlat, érvnapló: C-ev) bemenete.
Nem tábla: a forma szabálya itt áll, mert a fájlt az eszköz és a bíráló is olvassa.

**Szerkezet, sorrendben:**

1. Cím (`# Bizonyítéklap — <ID>`), a GENERÁLT-fejléc, egy dőlt sor a lépés helyéről és arról, hogy a lap ítéletet nem ad,
   és a lap proveniencia-sora (a versek száma, a lánc Strong-számai).
2. Ha a tanulmány adott: egy hivatkozó sor a tanulmányra — a tanulmány adata nem ismétlődik.
3. `## Gyakorisági alapvonal` — tábla, lánc-szavanként egy sor:

| Oszlop | Tartalom |
|---|---|
| `Strong` | a lánc szava (`H`/`G` + négy számjegy) |
| `szótő` | a TAHOT/TAGNT szótöve |
| `versek a korpuszban` | hány versben áll a szó (ÓSZ: `konkordancia/TAHOT_kivonat.tsv`, ÚSZ: `konkordancia/TAGNT_kivonat.tsv`; a kulcs a Károli-vers) |
| `a korpusz versei` | az adott testamentum verseinek száma ugyanazon a táblán |
| `arány` | a kettő hányadosa, négy tizedesre |

4. `## Versek` — kulcsversenként egy `### <vers> · <állapot>` blokk. Az **állapot** a motívum adatából: `eldöntött`
   (`adat/elofordulasok.tsv:<sor>`), `jelölt, döntés: <döntés> (nem vehető át)` (`adat/jeloltek.tsv:<sor>`), `nem áll
   a motívum adatában (nem vehető át)`, vagy motívum nélküli futásnál `motívum nélkül (csak tájékoztatás)`. A blokkban: a
   Károli-szöveg; a lánc szavai a versben sorrendben (`poz.` · `Strong` · `alak` · `szótő` · `glossza`); az
   **együttállás** a vers lánc-szavainak minden párjára (a korpuszban megfigyelt együttes versszám és a véletlen-alapvonal
   szerint várt szám, `n_A · n_B / N`; két testamentum közötti párnál `–`); a **fordított sorrendű ismétlés** (A … B … B …
   A) gépi jelöltje **csak versen belül**, a vers lánc-szavainak összes sorrendje szerinti alapvonallal (kilenc szó
   fölött rögzített magú mintavétellel). A blokk proveniencia-sorral zárul.

**Tiltott mezők és jelöltek:** ítélet-, erősség- vagy „szignifikáns” mező; láncon átívelő „keret”, „khiazmus” jelölt (ez
mindig értelmezés: `.claude/agents/biralo.md`). A cikk és az érvnapló csak `eldöntött` állapotú verset vesz át (CLAUDE.md
2. szabály). Minden adatblokk mellett proveniencia-sor (1.5). Teszt: `eszkozok/teszt_bizonyiteklap.py`.

### 2.72 `naplok/SZIVARGAS_<ID>.tsv` — a mérőtábla: melyik lépés fogta meg a hibát (F224.11, FELADATOK #224, 2026-11-16)

Motívumonként egyetlen mérőtábla (`MUNKAMENET.md` C-sz): a cikkírás új menetének minden pontossági hibája egy sor, azzal,
hogy a menet melyik lépése fogta meg. A cél a szivárgási arány (mennyi jut el a felhasználóig), nem a lektor
darabszáma. Kézi tábla; a sorokat a lépés gazdája írja, amikor a hiba előkerül (a javítókörben is).

| Oszlop | Tartalom |
|---|---|
| `id` | a sor azonosítója a motívumon belül (`S<nnn>`); kulcs, nem újrahasznosítható |
| `hely` | a hiba helye: `<forrás-fájl>:<sor>`, `K<n>` (a kézi lista tétele, a lista dátumával a `forras`-ban), vagy a lap szakasza |
| `allitas` | a hibás állítás rövid idézete (legfeljebb 200 karakter) |
| `mechanizmus` | a `naplok/HIBA_MECHANIZMUSOK.md` kódja (`M-…`); versállítás-hibánál az állítás-ellenőr kérdése: `K-KI`, `K-MIT`, `K-SORREND`, `K-HANY`, `K-KVANTOR`, `K-CSOPORT`, `K-MASIK`; a kinyerés hézaga: `KINYERES`; érvelési hiba (a bíráló kérdései): `ERVELES` |
| `hol` | melyik lépés fogta meg: `F1` / `F2` / `D` / `hatar` / `visszhang` (a visszhang-réteg összevetése a prózával, `MUNKAMENET.md` C-vh; F239 D1) / `F3` / `3b` / `felhasznalo` / `kiadas_utan` |
| `sulyos` | `igen` / `nem` / `jeloletlen` (a megtaláló nem minősítette) |
| `generalt` | `igen` (a hiba generált blokkban áll) / `nem` |
| `meres` | `menet` (a cikkírás rendes menete) / `visszajatszas` (elfogadási próba, a megnevezett futás) |
| `forras` | `PROVENIENCIA` (1.5): honnan jön a sor (a lektori lista tétele, a futás naplója) |

**Kulcs:** `id`. A fejléc előtt `#` kezdetű megjegyzéssor állhat; üres mező helyett `-`. A generált blokk hibája külön
számlálandó (`generalt=igen`).

**Küszöbök** (a felhasználó jóváhagyása, 2026-11-15; a szöveg helye: `MUNKAMENET.md` C-sz): a `hol=felhasznalo` és
`hol=kiadas_utan` sorok legfeljebb az összes 10%-a, közülük `sulyos=igen` 0; az F2 „nem eldönthető” aránya és a vak minta
a futás naplójában (`naplok/ALLITAS_<ID>_itelet.md`), nem ebben a táblában. Visszajátszásnál (`meres=visszajatszas`) a
`hol` azt a lépést nevezi, amely a próbán megfogta; amit a próba nem mért (a 3/b, a lektor), az a próba naplójában
„nem mérve”, és a tételt a lektor fogta meg (`F3`).

### 2.73 `lxx_strong_javitas.tsv` — a Macula LXX-párok hibás görög Strongjának javítótáblája (F240 L1, FELADATOK #240, 2026-11-24)

Kézi tábla (`manual` proveniencia). A `konkordancia/Macula_heber_*.tsv` `gorog_strong` oszlopa (és belőle az `adat/kulso/lxx_bridge.tsv`)
néhány alakon más lemmára mutat (pl. „πρωὶ” → G5459 φωσφόρος a G4404 πρωΐ helyett). A nyers fájlok változatlanok; a javítást
egyetlen segéd alkalmazza (`eszkozok/lxx_strong_javitas.py`), és minden fogyasztó azon át olvas (`sqlite_epit.py`: `token_macula`,
`lxx_bridge`; `bdb_adatblokk.py`). Őre: `ellenoriz.py` 44. szabály.

| Oszlop | Érték |
|---|---|
| `alak_norm` | a görög szóalak ékezet, lehelet és írásjel nélkül, kisbetűvel, végső szigma nélkül (`lxx_strong_javitas.alak_norm`) |
| `hibas_strong` | a Macula címkéje (`G####`) |
| `helyes_strong` | a helyes Strong (`G####`), vagy **üres**: a helyes lemmának nincs Strong-száma, a pár „megfelelő nélkül” (DT957) |
| `ok` | `masik_lemma` · `nincs_strong` |
| `indok` | egy mondat: mi a szó, mit visel, mi a helyes, és mi igazolja (LXX_OS, héber pár) |
| `proveniencia` | `manual \| scope=F240 L1 \| forras=… \| ts=…` |

Kulcs: (`alak_norm`, `hibas_strong`), egyedi. A jelöltek és ítéletük (`konvencio` · `macula_hiba` · `lxx_os_hiba` ·
`illesztesi_zaj` · `nem_eldontheto`): `naplok/LXXBDB_lxx_jeloltek.tsv` (`python eszkozok/lxx_strong_javitas.py --ir`).

### 2.74 `olvasoi_indoklasok.tsv` — a döntésnapló indoklásának olvasói alakja (F241.5b, D15, 2026-11-24)

A döntésnapló (`jeloltek.tsv`, 2.4) `indoklas` mezője döntési nyom: olvasói célból nem íródik át (D13 (b)). Ahol a
lapra kerülő indoklás belső szót hordoz (a szókincs-kapu listája: `eszkozok/lapgen/szokincs.py`), a lap 3. és 6.
szakaszának Indok cellájában ennek a táblának a kézzel írt mondata áll (B76). Kimeneti csere nincs.

| Oszlop | Tartalom |
|---|---|
| `id` | a motívum azonosítója |
| `indoklas_hash` | a lapra kerülő indoklás-szöveg SHA-1-e, 12 kisbetűs hexa jegy (`lapgen.bemenet.olvasoi_indok.indok_hash`): az `indoklas` első ` \| ` előtti része, a 3. szakaszban az összesítő eleje és a szerkesztői záró mondat nélkül, két végén levágva |
| `olvasoi_indoklas` | az olvasói mondat; a döntésnapló szövegétől csak a belső szóban, vagy a `dontes_ref` döntése szerinti szócserében tér el (D50: „hoz” → „ír”) |
| `proveniencia` | `PROVENIENCIA` (1.5) |
| `dontes_ref` | a döntés, amely a mondatot jóváhagyta |

**Kulcs:** `id` + `indoklas_hash`. **Kapuk (betöltéskor, `bemenet/olvasoi_indok.py`):** az olvasói mondat átmegy a
szókincs-kapun; a fölérendelt fogalomra csak a lap fejének neve áll („tágabb kör”, a sablontábla `fej.tagabb`
sora); minden sor hash-e a motívum egy élő döntésnapló-indoklására mutat (árva sor: hiba — az indoklás változott,
az olvasói alak elavult). Ha a lapra kerülő indoklásnak nincs olvasói alakja, és belső szót hordoz, a generálás
megáll. Az olvasói kapu (F283, DT1131) az olvasói mondaton és az olvasói alak nélkül lapra kerülő indokláson
egyaránt fut: nem állhat benne Strong-szám a szó helyén (`[HG]` és 3–4 jegy, betűs változattal; a `/szo/` link nem
számít), és ha a hash minden döntésnapló-sora egyetlen versre szól (nincs „Összesítő sor N versre” előtagja N>1-gyel),
nem állhat benne „ezekben a versekben”, „e versekben”, „bennük”; különben a generálás megáll. Az F283 olvasói
mondatai a Strong-szám helyén a szótári alakot (gépi kiejtéssel és jelentéssel), a versek számát a sor szerint
adják (a minták: `naplok/F283_MINTAIV.md`). A tábla a szerzői jóváhagyás tárgya (`konfig.JOVAHAGYAS_BEMENETEK`); a mondatai az első kiadásuk nézési
csomagjának változáslistájába kerülnek.

### 2.75 `lsj_forras_javitas.tsv` — az LSJ pótszöveg-soraihoz rendelt döntés (F0.43, 2026-11-24)

A `konkordancia/LSJ_teljes.tsv` az Eliran Wong-modulból származik; a mérés (`naplok/LSJ_HIBAOSZTALYOK_2026-11-24.md`) szerint
942 sora a beírás előtt nem LSJ-szöveg volt, hanem a modul készítőjének pótszövege (név-helyőrző, Strong-mondat, nyelvtani
megjegyzés). A 241 KI23.3 beírása óta a nyers tábla cellái részben javítottak: 249 szócikk a Perseus-LSJ szövegét kapta (13 cellában a forrás hibás előtagja, egyben hiányzó szóköze javítva, DT1408;
visszavonható napló: `naplok/BEOLVASZTAS/lsj/`); a többi cella, a helykitöltőké is, a modul szövege. Ez a
tábla Strong-számonként döntést rögzít (a beírt cellák sora is megmarad: a `jelzes` és a döntés innen jön), az `lsj` tábla
építésekor
(`eszkozok/sqlite_epit.py`) alkalmazódik (a `nincs_szocikk` sor üres szöveggel marad az `lsj` táblában: az olvasó így tudja, hogy döntött sor), külön db-tábla nem lesz belőle. A tábla a `eszkozok/lsj_forras_javit.py --keszit`
kimenete, a kézi kizárásokat a szkript `KEZI_KIZART` és `KEZI_ELFOGADOTT` listája rögzíti.

| Oszlop | Tartalom |
|---|---|
| `strong` | `G####` (a nyers tábla `Strong_padded` oszlopa); kulcs |
| `tipus` | `perseus_csere`: a Strong lemmájával azonos kulcsú Perseus-LSJ-szócikk szövege kerül a szócikk helyére; `perseus_szulo`: a szónak (határozó, ragozott vagy összetett alak) nincs önálló szócikke, a szülőszócikk szövege kerül a helyére, a `jelzes` mondattal elöl; `nincs_szocikk`: az olvasó nem mutat szöveget, hanem azt mondja, hogy az LSJ-ben nincs megfelelő szócikk |
| `osztaly` | a #864 mérés osztálya (`naplok/LSJ_HIBAOSZTALYOK_2026-11-24_strongok.tsv`): `A1_…`–`A5_…` (pótszöveg, F0.43), `B1_…`–`B3_…`, `V_vizsgalando` (téves kötés, F0.44) |
| `modul_hash` | a nyers tábla cellájának SHA-256-ából az első 16 jegy (a modul szövege; a KI23.3 által beírt sornál a beírt szöveg, a kiürítettnél az üres szöveg lenyomata): ha a nyers sor megváltozik, az építés megáll |
| `perseus_kulcs`, `perseus_azonosito` | a Perseus-szócikk kulcsa és `fájl#azonosító`-ja (a `perseus_*` sorokban); homográfoknál `;`-vel |
| `modszer` | `gepi_lemma_egyezes` (pontos, ékezettel egyező lemma), `kezi_lemma_valtozat` (kézzel elfogadott írásmód-változat), `gepi_nincs_lemma_egyezes`, `gepi_csonka_szocikk` (a Perseus-forrás csonka), `kezi_kizaras` (a lemma egyezik, de más szó vagy más személy szócikke); a 2. osztály soraiban a szerkesztői döntés (`naplok/LSJ_B_DONTESEK_2026-11-24.tsv`): `dontes_pontos`, `dontes_szulo`, `dontes_nincs` |
| `szoveg` | a Perseus-szöveg (`perseus_csere`, `perseus_szulo`): CC BY-SA 4.0, Perseus Digital Library; módosítás: a jelölés eltávolítása és a szóközök az írásjelek körül |
| `jelzes` | csak `perseus_szulo`: az olvasói mondat, amely a szöveg elé kerül: „Az LSJ-ben önálló szócikke nincs; a(z) ⟨szülőszó⟩ szócikke, amely ezt az alakot tárgyalja.” (szerkesztői döntés, 2026-11-24); a kártya így nem állít másik szó szócikkéről a szóról |
| `indoklas` | a döntés oka egy mondatban |
| `proveniencia` | `PROVENIENCIA` (1.5): `scope=… \| forras=PerseusDL/lexica@1c34cdf… \| ts=` |

**Kulcs:** `strong`. **Kapuk:** a betöltő (`lsj_forras_javit.betolt`) elutasítja az ismeretlen típust és módszert, a kétszer
szereplő Strong-számot, a szöveg nélküli `perseus_*` és a szöveges `nincs_szocikk` sort, a jelzés nélküli `perseus_szulo` és a jelzéses más sort, a proveniencia vagy indoklás
nélküli sort; az építés (`alkalmaz`) megáll, ha a `modul_hash` nem egyezik vagy a Strong-szám nincs a nyers táblában;
`python eszkozok/lsj_forras_javit.py --ellenoriz` és `eszkozok/teszt_lsj_forras_javit.py` ellenőrzi.

**A lapgenerátorban (B77, PR-C, F241 D23):** a 4.8 pont görög része az LSJ-szócikk helyzetét csak ebből a táblából veszi (a modul Strong-mondatából nem következtet): a `perseus_szulo` sor jelzése a lapra kerül, a többi típus nem; a `modul_hash` itt is őr (`lapgen/bemenet/nyelvi_hatter.py`).

### 2.76 `visszaeses_elfogadas.tsv` — a visszaesés-kapu elfogadott növekedései (F0.47, DT952, 2026-11-24)

A visszaesés-kapu (`eszkozok/visszaeses_kapu.py`, a `/kiadas` 5/b. lépése) az új lapot a main-en kiadott lappal veti
össze az olvasói kapuk kategóriái szerint, és BUKÁS-t ad, ha bármely kategóriában több a találat (a figyelmeztetés-
kategóriákban is: a szerkesztő célja bármilyen visszaesés kizárása, „ne legyen visszaesés a régi laphoz képest”). Ez a
tábla az egyetlen kivétel: lapra és kategóriára szóló, indokolt, döntéshez kötött sor, a pontos régi → új darabszámmal
(az F218 okonkénti engedélyének, D19, mintájára). A kapu az egyező növekedést átengedi, és `ELFOGADVA` sorként kiírja:
így a nézési csomagba kerül. **Téves szabálytalálatnál nem elfogadás jár, hanem a szabály javítása** (az integrátor
döntése, 2026-11-24). A tábla üresen indul.

| Oszlop | Tartalom |
|---|---|
| `id` | motívum-azonosító (`HAMART-001`) |
| `kategoria` | a kapu kategóriája szó szerint, ahogy a kimenet írja: `<azonosító> <súlyosság>` (pl. `ANGOL_SOR FIGYELMEZTETÉS`) vagy `FORDITASRA_VAR` |
| `regi`, `uj` | a mért darabszám a régi és az új lapon; `uj > regi`. Más mért szám esetén a sor nem enged át |
| `ok` | miért nem visszaesés ez a növekedés, olvasói mondatban |
| `dontes_ref` | a döntés helye (`DT<n>`, ágon `DT-F<nn>`, vagy a jóváhagyó szava dátummal) |
| `proveniencia` | a mérő futás sora: `scope=visszaeses_kapu <ID> \| forras=<az új lap commitja> \| ts=…`, vagy `manual` (1.5) |

**Kulcs:** `id` + `kategoria`. **Kapuk:** a betöltő (`visszaeses_kapu.elfogadasok`) megáll a rossz fejlécen, a nem egész
vagy nem növekvő darabszámon, az üres `ok` / `dontes_ref` / `proveniencia` mezőn, a nem `scope=`/`manual` provenienciánál
és a kétszer szereplő kulcson; a kapu `ELAVULT ELFOGADÁS`-t ír, ha egy sor a mai mérésre már nem illik. Teszt:
`eszkozok/ellenorzes/tesztek/test_szabalyok.py` `VisszaesesKapuTeszt`.

### 2.77 `szotar_hu_javitas.tsv` — a szótári magyar szöveg javítótáblája (F241, 218c 3. gyökér, 2026-11-30)

Kézi tábla. A 4.2 szótári kártya magyar szövege (és a belőle vett glosszák, a 2.1 tábla Jelentés-cellája is) a BDB
szakaszfordításából (`bdb_szakasz_hu.tsv`, B18) és a Thayer szakaszfordításából (`forditasok.tsv` `sz<n>` sorai, B14)
jön. A Thayer 708 sora F241-KI23.4-ben a forrásszövegbe olvadt (`naplok/BEOLVASZTAS/thayer/naplo.tsv`): a tábla ma csak
BDB-sorokat tart, a gerinc a B78-at csak a BDB-re alkalmazza. A forrás egyes helyein a digitalizálás vagy a fordítás nyers maradéka áll (feloldatlan rövidítés, „[ET]”, „,;”,
betű+szám+görög tapadás, nyitva maradt zárójel, a következő szócikk átcsúszott utalója). A forrástáblák nem íródnak át
(DT28); a javítás ennek a táblának a pontos egyezésű cseréje, amelyet a lapgenerátor a szöveg betöltésekor
kötelezően alkalmaz (`eszkozok/lapgen/bemenet/szotar_javitas.py`, B78; a gerinc `kartya_fa` függvénye), a `Jegyzek.forrasszoveg` határa előtt. A javított szöveg a forrás szövegeként idéződik tovább.

| Oszlop | Tartalom |
|---|---|
| `szotar` | `BDB` · `Thayer` |
| `strong` | `G####` / `H####` |
| `kulcs` | a forrássor kulcsa: a BDB-nél a `bdb_szakasz_hu.tsv` `sorszam`-a, a Thayernél a `forditasok.tsv` `jelentes_szam`-a (`sz<n>`) |
| `hibas_alak` | a forrásszöveg szó szerinti részlete; a sor szövegében pontosan egyszer áll |
| `javitott_alak` | a helyére kerülő szöveg; üres: a részlet törlődik (pl. a következő szócikk átcsúszott utalója) |
| `tetel` | a hibatétel azonosítója (pl. `O63`), vagy a kapu találatának leírása |
| `indok` | egy mondat: mi a hiba, és mi igazolja a javítást (az angol forrás, az LSJ, a BDB rövidítésjegyzéke) |
| `dontes_ref` | a szöveg jóváhagyása (a lapon megjelenő új szöveg: integrátori jóváhagyás, F241 D-szám) |
| `proveniencia` | `PROVENIENCIA` (1.5): `manual` vagy `scope=…` |

**Kulcs:** `szotar` + `strong` + `kulcs` + `hibas_alak`; egy forrássorra több csere is állhat, a tábla rendjében
alkalmazva. **Kapuk (`szotar_javitas.py`):** a betöltő megáll az ismeretlen szótáron, a rossz Strongon vagy kulcson,
az üres hibás alakon, az üres `tetel` / `indok` / `dontes_ref` mezőn, a nem `manual`/`scope=` provenienciánál, a
kétszer álló soron és a nyers jelet hordozó javított alakon; a generálás megáll, ha a hibás alak a forrássorban nem
pontosan egyszer áll (elavult sor). **Nyersjel-kapu:** a javítás utáni szótári szövegben nem állhat „[ET]”, „,;”,
betű+szám+görög tapadás, és a szócikk kész szövegében (a tagolás és a zárójel-javítás után) a zárójeleknek párban kell
állniuk; a találat a hellyel és a javasolt javítósorral kiadási módban BUKÁS, munka módban figyelmeztetés a
kimenetben (D43: a próbalap így mutatja meg, hány javítósor kell). Teszt:
`eszkozok/lapgen/tesztek/teszt_szotar_javitas.py`.

**F0.70 (2026-11-30):** a tábla egy része géppel írt sor (`eszkozok/nyersjel_javit.py`: az „[ET]” és a „,;” szabálya, `tetel` = `F0.70`, `proveniencia` = `manual | scope=F0.70 …`); a mérő: `eszkozok/nyersjel_meres.py`, a regressziós próba: `eszkozok/lapgen/tesztek/teszt_nyersjel_meres.py`. A páratlan zárójel soraihoz a `eszkozok/nyersjel_zarojel.py` készít sort (Batch-válasz horgonya, géppel ellenőrizve).

### 2.78 `kapu_modok.tsv` — a kapuk munka/kiadás módjának központi kapcsolótáblája (F0.76, 2026-11-30)

Kézi tábla. Egy sor egy kapcsoló: egy kapu (ma a `hash_or`, a lapgenerátor mércéjének hash-őre, és a `szamlalo_pontossag`, az E51 kapu, 2.101) módja, a szerkesztő
szavával és a határidővel. A kapu a módját innen olvassa (`eszkozok/lapgen/regresszio.py` `kapu_mod`), nem a kódból; a
hiányzó tábla vagy sor kiadási mód (bukik). Oka: a szerkesztő szava („mérci kikapcsolhatok”, 2026-11-24) hat napig csak
`IRANY.md`-mondat volt, gépi kapcsoló nélkül („kapu kell erre nem átadó jegyzet”, 2026-11-30).

| Oszlop | Tartalom |
|---|---|
| `kapcsolo` | a kapu azonosítója (`hash_or` · `szamlalo_pontossag` · `javitoreteg`: a javítóréteg-kapu, `eszkozok/folt_kapu.py --javitoreteg`, F241-KI26.1: betöltés és megjelenítés között nincs adatjavítás, nincs cikkazonosítós feltétel, a javítótábla üres, nincs elszámolatlan mérés (`eszkozok/elszamolas/`); kivétel csak a `JAVITORETEG_KIVETEL` zárt listán, a tartalom ujjlenyomatával · `kemeny_csere`: az 500 ezres kötelező session-csere hookja, `eszkozok/kemeny_csere_or.py`; itt `bukik` = kényszer, `figyelmeztet` vagy hiányzó sor = nincs kényszer) |
| `mod` | `figyelmeztet` (munka mód: az eltérés FIGYELMEZTETÉS, kilépési kód 0) · `bukik` (kiadási mód: BUKÁS) |
| `meddig` | a feltétel, amikor a sor `bukik`-re vált (szabad szöveg, kötelező) |
| `szerkeszto_szava` | a szerkesztő szava szó szerint, idézőjelben (kötelező) |
| `datum` | a szerkesztő szavának napja (`ÉÉÉÉ-HH-NN`, kötelező) |

**Kulcs:** `kapcsolo`. **Kapu (E44, 3.11):** az `IRANY.md`-ben a kapu módját kimondó mondat `kapcsoló: <név> (<mód>)`
jelölőt kap; a jelölt kapcsolónak a táblában kell állnia ugyanazzal a móddal, és minden táblasornak legyen jelölője;
érvénytelen mód, üres `meddig` / `szerkeszto_szava` / `datum` és kétszer álló kapcsoló HIBA. A nyersjel- és a
motívum-azonosító kapu munka/kiadás módja nem ebből jön (futási paraméter: `general.py --mod`), egyelőre nincs a táblában.

### 2.79 `terv_lepesek.tsv` — a futó szálak terv- és záró-lista-lépései (F247, 2026-12-01)

Kézi tábla. Egy sor egy lépés egy szál tervéből vagy záró listájából (a 218c: az ütemterv 1–5. lépése, a gazda záró
listájának Z1–Z13 tétele). Oka: a 218c ütemterv 2. lépése („2. gyökér — egy mennyiség, egy hely”, 34 tétel) döntés
nélkül kiesett a gazda-átadókból és a záró listából, mert a lépéslista a repón kívüli jegyzetfájlban élt, átadóról
átadóra másolva (a szerkesztő, 2026-12-01: „csináljunk kaput”).

| Oszlop | Tartalom |
|---|---|
| `szal` | a szál briefjének száma (`241` = a 218c; létező `F<szal>_*_BRIEF.md` kell) |
| `lepes` | a lépés azonosítója a szálon belül: `P…`/`Z…` (régi), `KI…` (kiadásig) és `KU…` (kiadás után); a lépésazonosító `[A-Z]{1,3}\d+[a-z]?` alakú (a `eszkozok/feladatok.py` `JAVASLAT_TERVSOR` mintája) |
| `leiras` | olvasói mondat: mi a lépés, mit ad (kötelező) |
| `allapot` | `nyitott` · `kesz` · `elvetve` |
| `hivatkozas` | `kesz`-nél a bizonyíték (PR, commit, napló); `elvetve`-nél a döntés (`DT<n>` / `DT-F<nn>` vagy a szerkesztő idézőjeles mondata); `nyitott`-nál elhagyható |
| `sorrend` | `''` · `utana` (régi: a próbalap (ANTROP-001) után, a szerkesztő, 2026-12-01: „Igen, utána”; a D38 óta üres jelentésű) · `kiadas_utan` (a kiadás utáni lista); a kapu csak az értéket ellenőrzi |
| `fugg` | vesszővel elválasztott lépés-azonosítók ugyanabban a szálban (pl. `KI3,KI7`); üres, ha nincs. PR-szám nem kerül ide, az a `hivatkozas`-ba megy |
| `kesz_merce` | mérhető mondat: szám, zöld kapu, ellenőri RENDBEN vagy a szerkesztő szava; az alaphoz képest új sorban kötelező |
| `szerep` | a `eszkozok/modell_szerepek.json` `szerepek[].kulcsszavak` egyike (pl. `gazda`, `orkesztrátor`) vagy `szerkesztő`; az alaphoz képest új sorban kötelező; az üres szerepű (régi) sor nem része a futtató gráfjának |

**Kulcs:** `(szal, lepes)`. **Kapu (E45, 3.11):** HIBA a hibás fejléc, az érvénytelen `allapot`, a kétszer álló kulcs, az
üres `leiras`, a hivatkozás nélküli `kesz` / `elvetve`, a döntés-hivatkozás nélküli `elvetve`, a briefje nélküli `szal`, a
mainhez képest törölt lépés (a lépés nem törölhető, csak `elvetve`-re állítható) és a lezárt (`allapot: lezarva`) brief
szálának `nyitott` lépése. A `fugg` kapuja (a szerkesztő, 2026-12-19, D40): HIBA a nem létező (`szal`, `lepes`)-re mutató, az önmagára mutató és a körös `fugg` (a kör lépései megnevezve), a `kesz` sor nem `kesz` előfeltétellel, a `nyitott` sor `elvetve` előfeltétellel; HIBA az alaphoz képest új sor üres `kesz_merce` vagy `szerep` mezővel (alap nélkül és push-eseménynél nem fut; a régi sorok mentesülnek), és az érvénytelen `szerep`. Az alap (`base_ref`) régi, 6 oszlopos fejléce is elfogadott. A szál lezárását a repó gépileg a brief `allapot: lezarva` fejlécéből látja (a
`eszkozok/brief_lezaras.py` állítja be); az `IRANY.md`-ben a „Futó szálak” sor próza, azt a kapu nem olvassa.

A szabad lépést és az indító mezőket az `eszkozok/terv_futtat.py` számolja (`.claude/commands/terv-futtat.md`); az élő állapot a PR-ból és az ágból jön, nem kézi mezőből. Forrás: a szerkesztő, 2026-12-19, D40 („Kevesebb improvizáció. hasonló kellene mint a deepseek harness agent teams”), és a „A KI0 a tervtáblát feladatgráfként, futtatóval együtt építse meg?” kérdésre: „Igen, futtatóval”.

### 2.80 `szamkiosztas_naplo.tsv` — a helyőrző → végleges szám párok (F244, 2026-12-01)

Gépi tábla: az `eszkozok/szamkiosztas.py` (a main-en, a `feladatok.yml` Action-ben) minden kiosztott `DT-F…` / `N-F…` / `D-F…` párt ide
is felír, hozzáfűzéssel; minden futásban a git log számkiosztó commitjaiból a még hiányzó **valódi** párokat is pótolja (önjavító: a
visszamenőleges feltöltés és egy ág merge-e között kiosztott pár sem marad ki). A párosítás addig csak a számkiosztó commit üzenetében
élt; innen olvassa az ágon az `eszkozok/helyorzo_atiras.py` (a már kiosztott helyőrzőre mutató hivatkozás átírása) és az E26
(hibaüzenete a végleges számot nevezi meg). A táblát **kézzel nem szerkesztjük**; az újrafeltöltés: `python eszkozok/szamkiosztas.py
--naplo-feltolt`. A tábla a számkiosztás és az E26 kizárt fájlja: sem a csere, sem a hivatkozás-vizsgálat nem látja.

| Oszlop | Tartalom |
|---|---|
| `helyorzo` | a helyőrző (`DT-F<nn>`, `N-F<nn>`, `D-F<nn>` alak) |
| `vegleges` | a kiosztott végleges szám (`DT<n>`, `N<n>`, `D<n>`) |
| `datum` | a kiosztás napja (`ÉÉÉÉ-HH-NN`) |
| `forras` | `git:<sha8>` (visszamenőleges vagy pótolt sor: a számkiosztó commit) · `szamkiosztas.py` (élő kiosztás) |

**Kulcs:** nincs egyedi kulcs: a helyőrző neve **újrahasználódik** (egy név később másik döntést jelölhet), ezért egy helyőrzőhöz több
sor tartozhat; az átíró csak az **egyértelmű** (egy végleges számú) helyőrzőt írja át, a többértelműt jelenti. Az azonos (helyőrző,
végleges) pár egyszer áll. **Fantom-párok kizárva:** a `szamkiosztas-kihagy` jelölésű definíciós sor (`DT-F141a`) sosem kapott
számot, de régi commit-üzenetekben `→ DT…` párként áll; a feltöltő csak olyan párt vesz fel, amelynek végleges száma ma létezik
(`DONTESEK.md` / `FELADATOK.md` tábla-sorai, `NYITOTT_FELADATOK.md` és archívuma).

### 2.81 `ismert_helyi_bukasok.tsv` — az ismert helyi tesztbukások listája (F245, FELADATOK #245, 2026-12-01)

Azok a tesztbukások, amelyek a helyi futásban (`python eszkozok/teszt_futtat.py`, a push előtti kapu is ezt hívja) a `main`-en is
buknak, és nem a diff okozza őket (régi `pardes.db`, WSL-másolat, hiányzó modul). A `teszt_futtat.py` a listán szereplő bukást
`ISMERT HELYI` jelöléssel jelenti, és nem számítja bukásnak (kilépési kód 0); minden más bukás, a vegyes fájl is, változatlanul HIBA.
A lista csak csökkenhet: az `eszkozok/ismert_helyi_kapu.py --kapu` (CI és `push_elott.py`) új sort csak olyan `megmert` commitra enged,
amely az `origin/main` történetében áll. Kézi tábla, nem generált; a kapu hívja a `teszt_ismert_helyi.py`-t.

| Oszlop | Tartalom |
|---|---|
| `tesztfajl` | az olvasó-szerver tesztfájlja (`eszkozok/olvaso_szerver/teszt_*.py`) |
| `teszt` | `Osztály.metódus` (a unittest `FAIL:`/`ERROR:` sor zárójeles azonosítójának utolsó két tagja), vagy `*`: az egész fájl elbukik (pl. importhiba) |
| `minta` | reguláris kifejezés a fájl kimenetére; `*` soron kötelező (legalább 12 karakter, a pontos kivételüzenet), egyébként üres lehet; kitöltve a nevesített soron is érvényesül (a bukás kimenetének illeszkednie kell) |
| `ok` | miért bukik a `main`-en (kötelező) |
| `feltetel` | mikor áll fenn és mikor szűnik meg (kötelező) |
| `megmert` | `ÉÉÉÉ-HH-NN main@<commit>`: a `main` commitja, amelyen a bukást mérték (kötelező) |

**Kulcs:** `tesztfajl` + `teszt`. Törölni szabad (a lista csökken); a kitöltetlen, ismétlődő vagy ismeretlen tesztfájlra mutató sor HIBA.
**Kapu:** minden új vagy módosított sor `megmert` commitja létezik, az `origin/main` története, és azon a tesztfájl és a tesztmetódus már állt. **Mit nem mér:** hogy a listás teszt a diff miatt rosszabbul bukik-e a `main`-nél (ugyanaz a név, más ok; ezt csak a kitöltött `minta` szűkíti); hogy a bukás a `megmert` commiton valóban előállt.

### 2.82 `terv_bemenetek.tsv` — a tervlépések előkészített bemenete (F249, 2026-12-01)

Kézi tábla. Egy sor egy előkészített bemenet egy tervlépéshez (terv, helylista, mérési lista), amelyet a lépés végrehajtója
a repóból olvas, nem az átadóból. Oka: a 218c 2. gyökerére 2026-11-25-én kódszintű terv készült (GPT-6 Sol, 10 hely), de a
fájl a repón kívüli jegyzetmappában állt, és a 11-30 utáni gazda-átadókból kiesett; a Z13 elölről mérte fel ugyanazt
(a szerkesztő, 2026-12-01: „javitsunk ezen”).

| Oszlop | Tartalom |
|---|---|
| `szal` | a szál briefjének száma, mint a `terv_lepesek.tsv`-ben |
| `lepes` | a lépés azonosítója; a `(szal, lepes)` pár a `terv_lepesek.tsv`-ben áll (kötelező) |
| `bemenet` | repón belüli, a gyökértől számított, létező útvonal (`/` szeparátorral); abszolút vagy AppData-útvonal tilos |
| `leiras` | olvasói mondat: mi a bemenet, mikor és mivel készült (kötelező) |

**Kulcs:** nincs egyedi kulcs; egy lépéshez több bemenet is tartozhat. **Kapu (E45, 3.11):** HIBA a hibás fejléc, a
`terv_lepesek.tsv`-ben nem álló `(szal, lepes)`, az üres `leiras`, a nem repón belüli vagy nem létező `bemenet`, és az, ha egy
nem `kesz`/`elvetve` lépés nem üres bemenet-sorainak száma a mainhez képest csökken (törölt sor, üresre váltott `bemenet`; az
útvonal átírása nem csökkenés). **Mit nem mér:** hogy a bemenet tartalma jó vagy teljes, és azt sem, hogy egy lépéshez egyáltalán
felvesznek bemenetet; ez az előkészítést megrendelő integrátor dolga.

### 2.83 `lapgen_ismert_bukasok.tsv` — a lapgen-tesztsor ismert bukásai, a kapu alapvonala (F251, 2026-12-01)

Kézi tábla. A lapgen-tesztsor (`eszkozok/lapgen/tesztek/futtat.py`) azon bukásai, amelyek a `main`-en is buknak (elavult teszt,
a generátor gazdájának nyitott lépése). Oka: 2026-12-01-én háromszor jött öröklött lapgen-tesztbukás, amely a PR-nak tűnt
(a szerkesztő, 2026-12-01: „menjen”; D48 2. kapu: „a lapgen-tesztsorban nem lehet új bukás”). Az `eszkozok/lapgen_teszt_kapu.py
--futtat` (a `push_elott.py` teljes és részleges kapuja, lapot érintő diffnél: a generátor, a tesztjei, az általuk tranzitívan
importált `eszkozok/` modul, a lap bemenete vagy a kapu saját fájljai) a listás és a mintájára illeszkedő bukást ismertnek veszi, minden
más bukás (a listán nem álló, a más okból bukó, az importhiba) HIBA. A listás, de zöld vagy eltűnt teszt csak jelzés: a sor kivehető.

| Oszlop | Tartalom |
|---|---|
| `tesztfajl` | a lapgen tesztfájlja (`teszt_<név>.py`, az `eszkozok/lapgen/tesztek/` alatt) |
| `teszt` | `Osztály.metódus` (a unittest `FAIL:`/`ERROR:` sor zárójeles azonosítójának utolsó két tagja) |
| `minta` | reguláris kifejezés a bukás saját blokkjára (a `Traceback` sortól a következő bukásig; a fejsor tesztneve nem illeszthető), kötelező, legalább 12 karakter: a mért hibaüzenet első számjegye előtti része (ha az 25 karakternél rövidebb, az első 70 karakter), hogy az adatfüggő szám és a halmaz-kiírás változó sorrendje ne tegye a régi bukást újjá. Az általános szöveg (`AssertionError`, `Traceback (most recent call last)`, `False is not true`, kivételnév, a traceback kerete: fájlút, sorszám, tesztnév) nem számít: nélküle is legalább 8 betű vagy számjegy kell; az üzenet nélküli assertnél a traceback forrássora szűkít (pl. `s\.endswith\(…\)[\s\S]*AssertionError: False is not true`) |
| `ok` | miért bukik a `main`-en (kötelező) |
| `feltetel` | mikor szűnik meg (kötelező; pl. a gazda melyik lépése rendezi) |
| `megmert` | `ÉÉÉÉ-HH-NN main@<commit>`: a `main` commitja, amelyen a bukást mérték (kötelező) |

**Kulcs:** `tesztfajl` + `teszt`. Törölni szabad (a lista csökken). **Kapu (`lapgen_teszt_kapu.py --kapu`, CI és `push_elott.py`):**
HIBA a hibás fejléc, az üres vagy rossz alakú mező, az ismétlődő kulcs; új vagy módosított sor `megmert` commitja létezik, az
`origin/main` története, és azon a tesztfájl és a tesztmetódus már állt; a minta az általános szövegen kívül is hordoz sajátos részt.
**Mit nem mér:** hogy a listás teszt a mintán belül rosszabbul bukik-e (ugyanaz az üzenet, más szám); hogy a sajátos rész elég szűk-e;
hogy a listás teszt a `megmert` commiton tényleg bukott-e (a mért kimenet kivonata: `naplok/F251_alapvonal_e0624ed1.md`); a fájlútról
betöltött modult a futtatási feltétel nem látja; a CI-ben a tesztsor nem fut (csak helyben, a `push_elott.py` kapujában).

### 2.84 `jegyzet_leltar_kivetelek.tsv` — a jegyzetmappákban szándékosan kint hagyott fájlok (F251, 2026-12-01)

Kézi tábla. Az `eszkozok/jegyzet_leltar.py` (a session-jegyzetmappák leltára; integrátor- és gazdacserénként fut, MUNKAMENET
„Lépéshatári átadás”) a tartalmi fájlt `kint`-nek jelzi, ha azonos nevű fájl nincs a repó `naplok/` fáján (`eltero`-nek, ha van, de a tartalma más; a sorvég és a döntés-/tételazonosító nem számít); az itt álló
útvonalú fájl `kivetel`.
Oka: a 218c tervei és mérései a repón kívüli jegyzetmappában maradtak, és az átadókból kiestek (IRANY negyedik kivétel).

| Oszlop | Tartalom |
|---|---|
| `fajl` | a jegyzetfájl útvonala a jegyzetgyökérhez képest (`<session-mappa>/…/<név>`; puszta név hiba, hogy egy általános név ne mentsen fel minden későbbi azonos nevű jegyzetet) |
| `ok` | miért marad kint, és hol áll a tartalma a repóban (kötelező) |

**Kulcs:** `fajl`. **Mit nem mér:** a más néven bemásolt fájlt; a táblát a szkript olvassa (a hibás sor 2-es kilépés), CI-kapu nem védi.

### 2.85 `lap_kuszob.tsv` — a lexikonlapos motívumok küszöb-ténye (DT1036, 2026-12-04)

**Generált** tábla (`python eszkozok/kuszob.py --ir`). Egy sor egy lexikonlapos motívum (van `lexikon/<ID>_TUDOMANYOS.md`);
a sor gépi tény arról, hogy a motívum elérte-e a ⭐ 3+ küszöböt. Oka: a szerkesztő 2026-12-04-i, többször kimondott szabálya
(„amely lexikon cikkek nem érték el a határt azokkal nem kell foglalkozni”, DT1036) eddig csak a chatben élt, és
cserénként elveszett; a tábla a szabály gépi alapja: a felmérések és a generátor-oldali pótlások ebből látják, melyik motívumért
nem készül munka. A táblában a „nem” sor motívuma **nem kap munkát**; a lexikonstátuszáról a szerkesztő dönt (DT938), a tábla erről nem dönt.

| Oszlop | Tartalom |
|---|---|
| `id` | a motívum azonosítója |
| `fo_elofordulas` | a fő előfordulás-csoportok száma (`general.fo_elofordulas_csoportok`, 2.2.3) |
| `elerte_kuszobot` | `igen`, ha `fo_elofordulas` ≥ 3; különben `nem`. A `forras_study` nem számít (az a `kuszob.py` `atlepes` mutatója: B1, nem az elérés) |
| `proveniencia` | `scope=… \| forras=eszkozok/kuszob.py \| ts=…` (az `eszkozok/kuszob.py` saját sora) |

**Kulcs:** `id`. **Kapu (E47, 3.11):** HIBA, ha a tábla fejléce eltér, lexikonlapos motívumnak nincs sora, a lap nélküli motívum sora a
táblában marad, kétszer álló `id`, a `fo_elofordulas` vagy az `elerte_kuszobot` eltér a mai adatból számolttól, vagy a proveniencia nem
a fenti alakú; a `ts` nem számít, az `--ir` nem nyúl a fájlhoz, ha az adat nem változott. A kapu üzenete kimondja a szabályt. **Mit nem mér:**
azt, hogy a felmérések tényleg kihagyják-e a „nem” sorokat (ez az olvasó felmérés dolga); a motívum lexikonstátuszát.

### 2.86 `sablon_osztalykapu_ismert.tsv` — a sablontábla-osztálykapu ismert találatai, a kapu alapvonala (F275, 2026-12-07)

**Félgenerált** tábla: a sorokat az `eszkozok/sablon_osztalykapu.py --ismert-ir` írja a mai találatokból, az `ok` mezőt kézzel
töltjük (az első írásnál a találat részlete áll benne). Oka: a D8 gyorsított útja (DT1083; a szerkesztő, 2026-12-07: „a teljes
gyorsitásos verzió kell”) lapgenerálás nélkül fogja meg a sablontábla (`lapgen_sablonok.tsv`, 2.67) osztályhibáit: a kapu minden sort
próbaértékekkel tölt ki a lapgen motorján, és hét szabályt futtat (`SZAM_EGYEZTETES`, `NEVELO_SZAM`, `SZAM_VALTOZAT`, `NEVELO_ROGZITETT`,
`NEVELO_HIANY`, `KOD_NYERS`, `HIVATKOZAS`; a szabályok leírása a szkript docstringjében). A ma bukó sorokat ez a lista tartja
ismertnek, hogy a kapu csak az újat fogja meg.

| Oszlop | Tartalom |
|---|---|
| `kulcs` | a sablonsor kulcsa a `lapgen_sablonok.tsv`-ben |
| `szabaly` | a bukó szabály neve (a fenti hét egyike) |
| `ok` | `valódi (HF<nn>): …`, `látens: …` (a szabály helyes, a mai adat nem hozza elő) vagy `zaj: …` (a próba nem jön létre a lapon); kötelező |

Az első sor `# scope=… | forras=eszkozok/sablon_osztalykapu.py | ts=…` proveniencia-megjegyzés.
**Kulcs:** `kulcs` + `szabaly`. **Csak fogyhat:** az `--ismert-ir` új találatot nem vesz fel (HIBA, és nem ír); a meglévő sor `ok`-ja
marad. **Kapu (`sablon_osztalykapu.py --kapu`, CI: `.github/workflows/sablon_osztalykapu.yml`):** HIBA a hibás fejléc, a mezőszám,
az ismeretlen szabálynév, az üres `ok`, az ismétlődő kulcs; az új (listán nem álló) találat; az elavult sor (a listán áll, de már nem bukik:
töröld). **A kézi bővítés kapuja (`--alap <ref>`, a CI-ben a cél ághoz, ill. a push előtti main-állapothoz mérve):** HIBA az a sor, amely
az alap listáján nem állt, kivéve, ha az `ok` mezője a szerkesztő jóváhagyását viszi: `jóváhagyta: DT<nnnn>` (ágon a helyőrző,
`DT-F<nn>`). Ez a bővítés egyetlen útja (pl. ha a kapu szabálya változik, és új, ítélt sor kell). A `zaj` ítélet alfajtája
`zaj (ágszűrés)`, `zaj (a hibafajta mintája durva)` vagy `zaj (próbakombináció)` lehet. **Mit nem mér:** a lapon ténylegesen megjelenő szöveget (a próbaérték nem a lap adata; a generátor ágai, pl. a „0” vagy
„1” elágazás, a táblán nem látszanak, ezért a `zaj` sor nem bizonyítja, hogy a hiba nem jön létre); a tartalmi hibát (rossz állítás,
nem illő mondat); az adatból jövő kódot (pl. motívum-azonosító a mezőértékben).

### 2.87 `lapgen_helyszam.tsv` — a lapon látható, még élő hibahelyek száma, a kapu alapvonala (F282, 2026-12-09)

**Félgenerált** tábla: a számokat az `eszkozok/lapgen_helyszam.py --ir` írja, az `ok` mezőt kézzel töltjük (csak a jóváhagyás).
Oka: a kör mércéje (DT1123) nem a gyors próba hibafajta-találata, hanem a Z19 friss olvasás helylistájának
(`naplok/F267_olvasoi_talalatok.tsv`) azon helyei, amelyek a mai lapon még látszanak. A szkript a helylista minden sorára (a `kulso`
alapú, nem a lapon látszó helyek kivételével) három lap `TUDOMANYOS` nézetén és `<ID>_nyom.tsv`-jén dönt: `elo` / `javitva` /
`nem_igazolt` (eltűnt, ok nem igazolt). Az `elo` helytávú: egy (lap, kulcs, idézet) csoportból annyi hely él, ahány előfordulása
az idézetnek a mai lapon ugyanannak a kulcsnak a soraiban áll; a szabály és a döntés részletei a szkript docstringjében.

| Oszlop | Tartalom |
|---|---|
| `lap` | `TEREMT-001`, `HAMART-001`, `ISTENTISZT-001`, vagy az `OSSZES` pseudo-lap |
| `forrasosztaly` | `sablon` / `indoklas_mezo` / `proza` / `adat` / `ismeretlen` (a helylista `kulcs`-ából), `kulso` (a nem a lapon látszó helyek külön sora), `osszes` (osztályonkénti összeg) |
| `sulyossag` | `S1`..`S4` vagy `osszes` |
| `elo`, `javitva`, `nem_igazolt` | a helyek száma állapotonként (`kulso` sornál `-`) |
| `kulso` | a `kulso` helyek száma (a többi sornál `-`) |
| `ok` | üres, vagy a jóváhagyás: `jóváhagyta: DT<nnnn> (lap jóváhagyott száma: N)` (ágon a helyőrző `DT-F<nn><betű>`); csak a lap `osszes/osszes` sorában értelmes |

Az első sor `# scope=… | forras=… | ts=…` proveniencia-megjegyzés.
**Kulcs:** `lap` + `forrasosztaly` + `sulyossag`. **Kapu (`lapgen_helyszam.py --kapu`, push_elott.py F282):** laponként az `elo`
(a `osszes/osszes` sor) az alap (a merge-base) táblájához mérve nem nőhet; a növekedés HIBA, kivéve, ha a munkafabeli tábla `ok`
cellája számhoz kötött jóváhagyást visz, és az élő szám nem haladja meg a jóváhagyott `N`-t. Az `--ir` a jóváhagyást törli, ha az új
szám `N` alá esik. A `nem_igazolt` növekedése JELZÉS (nem HIBA). **Mit nem mér:** a lap tartalmi helyességét; a helylista (Z19) nem
tartalmaz új hibát (az új hibát a gyors próba hibafajta-kapui mérik); a sorszám-eltolódás miatti átfedéseket (két találat ugyanazon a soron
egy helynek számít).

### 2.88 `hibaokok.tsv` — a generált és adathibák okai, számlálóval (F294, 2026-12-10)

**Kézi** tábla (a szerkesztő, 2026-12-10: „de én sosem ezt kértem , hanem hogy a generátor javuljon”). Egy sor egy hibaok: az a
pont a láncban (nyers forrás → konverzió → tábla → generátor), ahol a hiba keletkezik, és az a parancs, amely az ok **összes**
előfordulását megszámolja a teljes adaton, ill. minden generált lapon. A javítótáblák sorai ehhez kötődnek (2.89). A lapgen jegyzékében: B83. A szabály egy
helye: `CSAPDAK.md` „Az ok javul, nem a lap”.

| Oszlop | Tartalom |
|---|---|
| `ok_id` | egyedi azonosító (pl. `BDB-KONYVFELOLDAS`) |
| `leiras` | egy mondat: mi a hiba, és hol keletkezik |
| `lanc_pont` | `nyers` · `konverzio` · `tabla` · `generator` |
| `szamlalo` | a futtatható parancs (a repó gyökeréből), amely az ok összes előfordulását számolja; az utolsó kiírt egész szám a mért érték |
| `szamlalo_hatokor` | a számláló hatóköre (KI16-K, 2026-12-22): `teljes` (általános szabály a teljes forráson/adaton: minden sor, ill. minden motívum minden lapja) · `lap` (általános szabály, de csak kijelölt lapokon, előnézeten) · `lista` (az ismert hibás alakok, helyek, mondatok rögzített listája, akár a teljes adaton); vegyes számlálónál a gyengébb |
| `elotte` | a számláló értéke a javítás előtt (nemnegatív egész) |
| `utana` | a számláló értéke a javítás után (nemnegatív egész; a javítósorral javított, de a forrásban álló hibát a számláló a javítás utáni kimeneten méri) |
| `allapot` | `nyitott` (az ok még él, a javítás folyik) · `kesz` (az ok javítva: teljes hatókörű számláló, a javítatlan maradék, `utana`, 0; a kivétel külön szám, 2.93) · `egyedi` (a hiba csak a kötött sorokon áll: `elotte` ≤ a kötött sorok száma); a `kesz` és az `egyedi` csak `teljes` hatókörrel |
| `proveniencia` | `scope=… \| forras=… \| ts=…` vagy `manual` |

Az első sor `#` megjegyzés. **Kulcs:** `ok_id`. **Kapu:** E49 (`eszkozok/folt_kapu.py`; a fej-állapotban a séma és a
`kesz`/`egyedi` ↔ `teljes` hatókör mindig, az új vagy módosult javítósor okának kitöltöttsége a diffre). A számlálót a kapu nem futtatja; a `python eszkozok/folt_kapu.py --futtat [--minden]`
lefuttatja, és az `utana` értékkel veti össze. **Mit nem mér:** hogy a számláló valóban az ok minden előfordulását számolja-e (a
parancs helyessége a beíró felelőssége, a független ellenőr nézi); a régi, a kapu előtti javítósorokat.
A számláló mért pontossága és teljessége külön táblában áll (2.101, E51). A `szamlalo_hatokor` a KI16-K óta áll (a szerkesztő,
2026-12-22: „Védjük ki!”); a meglévő 46 sor értékét a számlálók kódja adja, okonként indokkal a `proveniencia` végén.

### 2.89 `javitosor_ok.tsv` — a javítósor és az oka (F294, 2026-12-10)

**Kézi** kötőtábla: a leltározott javítótábla vagy kódbeli javítószótár egy sora → az oka (2.88). A javítótáblák sémája nem változik.

| Oszlop | Tartalom |
|---|---|
| `tabla` | a javítótábla útvonala (pl. `adat/szotar_hu_javitas.tsv`), vagy a kódbeli szótár `<fájl>:<név>` alakban (pl. `eszkozok/lapgen/bemenet/szotari.py:_SECE_JAVITAS`) |
| `kulcs` | a sor kulcsa: a tábla kulcsoszlopainak értéke `\|`-lel összefűzve, ill. a szótárkulcs (tuple-kulcsnál az elemek `\|`-lel) |
| `ok_id` | a `hibaokok.tsv` egy sora |

**Kulcs:** `tabla` + `kulcs`. **A leltár** (a táblák kulcsoszlopai, a kódbeli szótárak mintája és kizárásai) egy helyen áll: az
`eszkozok/folt_kapu.py` `LELTAR_TABLAK`, `KOD_NEV_RX`, `KOD_HIVASOS`, `KOD_KIZART` (kiírás: `python eszkozok/folt_kapu.py --leltar`).
A mai leltár: a `szotar_hu_javitas` (B78), `thayer_forras_javitas`, `bdb_forras_javitas`, `bdb_igehely_javitas`, `lsj_forras_javitas`,
`lxx_strong_javitas`, `kiejtes_kivetelek`, `kiejtes_heber_kivetelek` és a `konkordancia/Karoli_versmegfeleltetes_javitas.tsv`; az
`eszkozok/lapgen/` modulszintű `*_JAVITAS*`/`*_KIVETEL*` szótárai (a `HASH_OR_KIVETEL` kapu-kivétel, kizárva); a
`karoli_szotari_alak` kivételei (`eszkozok/szoto/hibrid.py` `KIVETEL`, a `_k(…)` hívások alakjai). Nem tartozik ide a prózajavítás
(`lap_javitasok.tsv`, /lap-javit) és a generált `Karoli_KH_javitott.tsv`. **Kapu (E49):** a diff (base..head) új kulcsa a leltárban
csak itt kötve mehet be; a kulcsoszlop módosítása új kulcs. A meglévő sor módosítása is kötésköteles (KI16-K), ha a javítást
hordozó mezője változik; a kísérő mezők (`indok`, `indoklas`, `megjegyzes`, `proveniencia`, `datum`, `tetel`, `dontes_ref`,
`forras`, `tanu`, `modul_hash`, `osztaly`; `folt_kapu.KISERO_OSZLOPOK`) változása nem; a kódbeli szótárban az érték változása
is módosítás.
**A leltár befagyasztva (KI16-K; a szerkesztő, 2026-12-22: „Ez meg kell szüntetni.”).** HIBA az új `*_javitas*` / `*_kezi*`
adatfájl (`adat/`, `konkordancia/`, `eszkozok/`, `f22/`), az új kódbeli javítószótár (`eszkozok/`: `*JAVITAS*`, `*KEZI*`; a lapgenben
`*KIVETEL*` is) és a `forras_javit.py` négy `KEZI` listájának új vagy módosult sora. Egy tábla csak akkor kerülhet le a
`LELTAR_TABLAK`-ról, ha a fájlja is megszűnt (beolvadt a forrásadatba). A leltározott tábla átnevezése és a kétszer álló kulcs is HIBA. A névmintán kívüli nevű javítóréteget a kapu nem látja. **Hatály:** a kapu merge-e utáni új
sorok; a régi sorokat nem kell visszamenőleg bekötni. **Mit nem mér:** a modulszinten kívül (függvényben, `update()`-tel) bővített
szótárt; a leltáron kívüli új javítótáblát.

### 2.90 `kovetelmenyek.tsv` — forrásigénytől a bizonyítékig (F296, 2026-12-10)

**Kézi kötőtábla:** egy feladat egy vagy több eredeti szerkesztői igényét köti a briefben rögzített célhoz, korláthoz,
elfogadási feltételhez és a lezárás bizonyítékához. Az idézet forrása/dátuma a brief `szerkeszto_szava` mezőjében áll;
itt az idézett mondat szövege szerepel, idézőjelek nélkül.

| Oszlop | Tartalom |
|---|---|
| `id` | stabil, egyedi `KOV-…` azonosító |
| `idezet` | az eredeti igény pontos szövege, a brief `szerkeszto_szava` idézetével egyezően |
| `cel` | az igény értelmezett, megfigyelhető eredménye |
| `korlat` | kötelező feltétel vagy kizárás |
| `elfogadas` | a teljesülés elfogadási feltétele |
| `bizonyitek` | konkrét fájl, mérés vagy ellenőrző megállapítás, amely a teljesülést alátámasztja |

**Kulcs:** `id`. A #295 utáni `feladat`, `naplozas` és `felmeres` brief `kovetelmeny` mezője az azonosítókat sorolja;
a brief `Követelmény-nyomvonal` táblázata a többi négy mezőt karakterre egyezően átveszi. A `feladatok.py ellenoriz`
ellenőrzi a tábla sémáját, az egyediséget, az idézet egyezését, a mátrix teljességét, a jelentésben az azonosító jelenlétét,
és az átadó jegyzetben, ha készült. Lezárt feladathoz jelentés kötelező. **Mit nem mér:** hogy az értelmezett cél hű-e az eredeti kéréshez, a bizonyíték elégséges-e,
vagy az eredmény ténylegesen teljesíti-e a célt; ezt az integrátor és a független ellenőr bírálja el.

### 2.91 `koordinacios_menetek.tsv` — átadásos és átadás nélküli menetek mérése (F296, 2026-12-10)

**Kézi mérési napló:** egy sor egy lezárt, a koordinációs pilotba bevont feladatmenet. Az azonos `par_id` két összehasonlítható,
azonos munkafajtájú menetet köt össze: egy átadásosat és egy átadás nélkülit. A feladatokat csak akkor párosítsuk, ha a munka
mérete és tartalma érdemben összevethető, és mindkét út biztonságos; a minőségkapuk nem lazíthatók a mérés kedvéért.

| Oszlop | Tartalom |
|---|---|
| `menet_id` | egyedi mérési azonosító |
| `par_id` | párosítási azonosító; egy teljes párban két sor van |
| `feladat` | a FELADATOK száma |
| `munka` | `adat`, `ertelmezo` vagy `folyamat` |
| `meret_ora` | a brief induláskor rögzített becsült aktív sessionórája; a pár csak akkor érvényes, ha a két becslés aránya legfeljebb 1,5 |
| `atadas` | `igen` vagy `nem`; tényleges sessionváltás történt-e a feladat közben |
| `session_ids` | az érintett session-azonosítók, több esetén `\|` jellel |
| `kezdet` | a session/menet kezdete ISO `ÉÉÉÉ-HH-NN` alakban; az átirat-olvasás alsó határa |
| `munkaido_perc` | a feladat aktív session-munkaideje; forrás és korlát a provenienciában |
| `varakozas_perc` | gépsor-/külső várakozás; ha nem mérhető, üres, nem nulla |
| `elso_hasznos_perc` | feladatindítástól az első ellenőrizhető, feladathoz tartozó változtatásig eltelt perc |
| `elfogadas` | `igen`, `reszben`, `nem` vagy `nyitott` |
| `ellenor_leletek` | független ellenőr leleteinek száma |
| `javitokorok` | tényleges javítókörök száma |
| `kapufutasok` | teljes kapufutások száma |
| `proveniencia` | a tokenforrás, időmérés, PR/átadó/jelentés pontos útvonala és mérési idő |
| `megjegyzes` | eltérő feladatméret, blokkoló kérdés vagy hiányzó adat oka |

**A tokenadatot** a `koordinacios_meres.py` a Claude Code átiratok `usage` mezőiből számolja a felsorolt session ID-kre;
input, gyorsítótár-olvasás/írás és output külön jelenik meg. Az azonos üzenet-azonosítóval többször szereplő rekordot egyszer
számolja. A mező hiánya nem nulla: az eszköz `NINCS_ATIRAT` jelzést ad. Az egy munkameneten belül több feladatot végző session
nem alkalmas erre a mérésre, mert tokenjei nem rendelhetők szét megbízhatóan.

**Kiértékelés:** egy `par_id` csak két sorral, azonos `munka` értékkel és egy-egy `atadas=igen`/`nem` sorral érvényes.
Legalább három teljes pár alatt csak adathiány/korai jelzés jelenik meg; három pár után is leíró összevetés, nem oksági bizonyíték.
Tokent, munkaperceket, várakozást, első hasznos változtatást, elfogadást, leleteket és javítóköröket külön kell közölni;
ár-egyenérték nem helyettesíti a tokendarabszámot. **Mit nem mér:** az összehasonlíthatatlan munkák ellenpéldáját,
a nem naplózott emberi várakozást, illetve azt, hogy az átadó konkrétan mely hibát előzte meg.

### 2.92 `sece_homonim_alsor.tsv` — SECE G–H és B15 alsor-kapcsolatok (F241-D20, 2026-12-11)

Kézi, forrásolt crosswalk (B81). A SECE B28 a két szótár Strong-szintű megfeleltetéseit adja, a B15 pedig egy héber Stronghoz több magyarított alsort rendelhet. Ez a tábla csak azokat a G–H kapcsolatokat rögzíti, amelyeknél a megfelelő B15 alsor forrásból ellenőrizhető; a generátor általános feloldója a görög oldali táblában a héber glosszához ezt az `entry_id`-t használja. Az adatbázis hiánya nem bizonyítja, hogy a default alsor helyes. Az alakindex több Strong-jelöltet adhat; az ellenirányú B28-lista eltérése vagy a `[Arc]` nyelvcímke önmagában nem bizonyítja, hogy a SECE-lexikai kapcsolat hibás, ezért a generátor ezeket automatikusan nem szűri ki. Az arámi/héber jelentéskülönbséget és a nyelvközi megfelelést forrással és a motívum szerepével kell vizsgálni.

| Oszlop | Tartalom |
|---|---|
| `gorog_strong` | görög Strong-kód (`G####`) |
| `heber_strong` | héber Strong-kód (`H####`) |
| `b15_entry_id` | a megjelenítendő héber alsor azonosítója; a `heber_strong` kódjával kezdődik (pl. `H2254B`) |
| `forras` | a forrásfájlok és a hivatkozott sor/igehely, `;`-vel elválasztva |
| `indok` | rövid magyarázat, miért támasztja alá a forrás ezt az alsort |

**Kulcs:** `gorog_strong` + `heber_strong`; ismétlődő pár kapuhiba. A loader kötelezően ellenőrzi a fejlécet, a G/H előtagokat, az alsor-prefixet, a forrás és indok ürességét, valamint a duplikált párt. A hiányzó kapcsolatnál a régi alapértelmezett glosszaút marad, de ez nem tekinthető ellenőrzött diszambiguálásnak. Teszt: `eszkozok/lapgen/tesztek/teszt_szocikkek.py`.

A Macula saját al-azonosítója (pl. `2254a`, `2256b`, `2416d`) más betűrendszer, mint a B15 `entry_id` betűje; a kapcsolat a B15 alsor jelentése szerint áll, nem a Macula-betű szerint. Token-tanú nélküli, csak a SECE-definícióból következtetett sor `indok` mezője ezt kimondja (`Következtetés, token-tanú nélkül: …`).

### 2.93 `hibaok_kivetel.tsv` — a hibaok számlálójának kivételei (F241-D20, 2026-12-12)

**Kézi** tábla (DT1155, DT1156). Azok a számláló-találatok, amelyek **nem javíthatók** (a hiba a nyers forrásban áll, vagy a
javítás helye nem állapítható meg), de nem is álpozitívok: a számláló a fő értékből kiveszi őket, és **külön sorban** kiírja
(`kivétel (adat/hibaok_kivetel.tsv): <n>`; az elavult kivétel, amelyhez nincs találat: `elavult kivétel: <n>`; mindkettő a záró szám
előtt, mert a `folt_kapu.py --futtat` az utolsó egész számot olvassa). **A kivétel nem nulla (KI16-K, 2026-12-22):** csak az
igazolt `forras-egyedi` sor kerül ki a fő értékből; a besorolatlan sor a fő értékben marad (`besorolatlan kivétel … : <n>`), és az
oka nem lehet `kesz`. Kapu: E49; új vagy módosult sor csak `forras-egyedi`, nevezett `besorolta`-val, `teljes` hatókörű okhoz, amelynek
`elotte` értéke legfeljebb a hozzá kötött javító- és kivételsorok száma; a régi 717 besorolatlan sor JELZÉS. A bizonyított álpozitív (a szűkítés) nem ide, hanem a számlálóba kerül.

| Oszlop | Tartalom |
|---|---|
| `ok_id` | a `hibaokok.tsv` egy sora (2.88) |
| `kulcs` | a számláló találat-azonosítója pontosan, ahogy a kiírás adja (pl. `H0734` a `BDB-ZAROJEL`-nél, `H0303 Judges 1:37` a `BDB-KONYVFELOLDAS`-nál: a `strong` és a `forras_alak`) |
| `indok` | mért indok: miért nem javítható (pl. a nyers angol BDB-szakasz is páratlan, a zárójelszámokkal; nincs egyedi javítási cél) |
| `dontes_ref` | a kivételt jóváhagyó döntés (pl. `DT1156 (F241-K43)`) |
| `osztaly` | `forras-egyedi` (a nyers forrás egyedi digitalizálási hibája, független tanúval, és a teljes forrásra futó számláló szerint máshol nincs ilyen) · `rendszer` (feldolgozói vagy többhelyes hiba: nem kivétel, az okán javul) · `-` (a KI16-K előtti, besorolatlan sor) |
| `besorolta` | ki adta az osztályt: a független ellenőr (pl. `fuggetlen-ellenor, 2026-12-22`), nem a javító; `-`, ha besorolatlan |
| `proveniencia` | `scope=… \| forras=… \| ts=…` vagy `manual` |

Az első sor `#` megjegyzés. **Kulcs:** `ok_id` + `kulcs`. A kulcs pontos egyezést jelent; több azonos azonosítójú találat (a
`BDB_KONYVFELOLDAS_csere.tsv` azonos `strong` + `forras_alak` sorai) egy kivételsorral esik ki. **Mit nem mér:** hogy a kivétel indoka
igaz-e (a beíró felelőssége, a független ellenőr nézi); az elavult kivételt a számláló jelzi, de nem törli.

### 2.94 `vers_nyelvtani_lista.tsv` és `vers_szabaly_pont.tsv` — a vers–jelentéspont „csak szabállyal” (F241-K45, DT1157, 2026-12-12)

Két tábla, egy lépés. A szótári idézetből jövő hozzárendelés (`bdb_vers_jelentes.tsv` 2.29, `thayer_vers_jelentes.tsv` 2.35) **változatlan**;
a szabály szerinti réteg külön táblában él, saját bizonyosságfajtával (`bizonyossag=szabaly`), és az olvasó külön felirattal mutatja
(`szk.szabaly_nyelvtani`, `szk.szabaly_pont`). A lapgen nem olvassa (nincs az `lapgen_bemenetek.tsv`-ben); a `grammatikai_strongok.tsv`
(2.7, B69) nem változik.

**`vers_nyelvtani_lista.tsv`** — **kézi** lista: a vers-nézet nyelvtani szavai, amelyek szerepet és rövid glosszát kapnak, nem
jelentéspontot (a plusz-felmérés mérő listája, 16 H + 28 G, a döntés szerint: a *kōl* H3605 benne, a *pānîm* H6440 csak elöljárós
összetételben).

| Oszlop | Tartalom |
|---|---|
| `nyelv` | `H` / `G` |
| `strong` | Strong-szám |
| `valtozat` | üres: feltétel nélküli sor; a H6440-nél az összetétel (`lifne`, `millifne`, `mipne`, `alpne`, `mealpne`), ezek sorait a `vers_szabaly_pont.tsv` jelöli |
| `szerep`, `glossza` | olvasói szöveg (a szófaji szerep és a rövid magyar glossza) |
| `forras` | `grammatikai_strongok.tsv` (onnan átvett szerep és glossza) vagy `kézi (DT1157)` |
| `proveniencia` | `manual` |

**`vers_szabaly_pont.tsv`** — **generált** (`eszkozok/vers_szabaly_pont.py --ts <dátum>`; kapu: `--ellenoriz`, bájtra azonos; mérés:
`--meres`). Egy sor egy héber szóelőfordulás (Macula-token), amelyet egy szabály jelöl:

| Oszlop | Tartalom |
|---|---|
| `nyelv`, `strong`, `karoli_vers`, `token` | a szóelőfordulás (a `token` a Macula `xml_id`-je) |
| `alak` | a szó alakja (Macula) |
| `szabaly` | `nyelvtani_panim` (szerep, nem jelentéspont) / `yhwh_elohim` / `yhwh_ani` / `yhwh_cebaot` / `wayhi` |
| `valtozat` | a pānîm összetétele, ill. a wayhî időhatározójának fajtája (`alpha_beta`, `gamma_zeta`, `eta`, `theta`, `iota`, `kappa`) |
| `szerep`, `glossza` | csak a `nyelvtani_panim` során (a listából) |
| `pont_sorszam`, `szakasz`, `resz`, `utvonal` | a BDB-jelentéspont (`bdb_szakaszok.tsv` sorszáma; az útvonal a 2.29 alakjában) — a nyelvtani sornál üres |
| `bizonyitek` | a fordulat, amelyet a jelentéspont **saját szövege idéz**; a szkript megáll, ha a pont szövegében nincs ott (DT914) |
| `idezett` | `nem` / `biztos` / `ketes`: idézi-e a szótár a verset ennél a Strongnál (2.29); az olvasó a szabálypontot csak `nem`-nél mutatja |
| `egyezik` | idézett versnél: a szabály pontja (a pānîmnál: a szócikk II. része) egyezik-e az idézettel (`igen` / `nem` / `masik`: a vers másik előfordulása) |
| `bizonyossag` | mindig `szabaly` (nem idézet, nem „ellenőrizve”) |
| `proveniencia` | `scope=<szabaly>:<strong> \| forras=eszkozok/vers_szabaly_pont.py (Macula_heber + bdb_szakaszok) \| ts=…` |

A fejléc `#` sorai a bemenetek hash-ét adják. **Kulcs:** `token` + `szabaly`. **Nem jelöl:** a *malʾak YHWH* fordulatot (a BDB a 2. és
a 3. pontban is idézi; mért egyezés az idézett verseken 70,2%), a H3068-at a *YHWH Cebáót*-ban (a H3068 szócikk a צָבָא szócikkre
utal), a görög oldalon pontot. **Mit nem mér:** a csak szabállyal jelölt versek pontosságát (a mérce az idézett versekkel való egyezés).

### 2.95 `sece_javitas.tsv` — a SECE szólistájának forráshibái (F241-D20, 2026-12-12)

**Kézi javítótábla (B82):** a kétnyelvű szótár (SECE, B28) egy szócikkének megfelelő-listájában álló hibás elem → a
javított alak. A görög kötet `Hebrew:`, a héber kötet `Greek:` mezőjére hat, a generátor a lista építésekor cseréli (az
ismétlés-szűrés előtt). Előzménye a `szotari.py` `_SECE_JAVITAS` kódbeli szótára; az 1 sora `manual` proveniencia mellett,
változatlan tartalommal került át.

| Oszlop | Tartalom |
|---|---|
| `strong` | a szócikk Strong-kódja, nullával kitöltve (`G2671`, `H0423`; `^[GH]\d{4}$`), a SECE `Strong_padded` oszlopa szerint |
| `forras_alak` | a megfelelő-lista egy eleme úgy, ahogy a forrásban áll: `,` mentén bontva, a szélső szóköz nélkül, **NFC-normalizálás nélkül** (a generátor nyersen hasonlít; a SECE görög kötetének elemei közt nem NFC alak is van) |
| `javitott_alak` | a lapra kerülő alak; nem azonos a `forras_alak`-kal. **Üres:** kivétel, az elem a listából kimarad (2026-12-28, DT1370 #21); ilyenkor az `indoklas` mondja ki a mért okot |
| `indoklas` | miért hibás a forrás alakja, és mi igazolja a javítást (nem üres) |
| `proveniencia` | `scope=… \| forras=… \| ts=…` vagy `manual` |

Az első sor `#` megjegyzés. **Kulcs:** `strong` + `forras_alak`. **Betöltő:** `eszkozok/lapgen/bemenet/szotari.py`
`sece_javitas_ertelmez(szoveg)` (tiszta függvény; a lapgen a `b82_sece_javitas`-on át, a folt-számláló a tábla saját
olvasásával hívja): hibás fejléc, mezőszám vagy Strong-kód, üres forrásalak, szóközzel szegélyezett vagy változatlan alak, üres
indoklás, hibás proveniencia és ismétlődő kulcs `BemenetHiba`. A folt-kapu leltárában (`eszkozok/folt_kapu.py`
`LELTAR_TABLAK`) áll, ezért minden új sor az `adat/javitosor_ok.tsv`-ben okhoz kötve mehet be (2.89, E49). Teszt:
`eszkozok/lapgen/tesztek/teszt_sece_javitas.py`. **Mit nem mér:** hogy a javított alak helyes-e (az `indoklas` és
a proveniencia a beíró felelőssége).

### 2.96 `sece_betucsere_itelet.tsv` — a SECE betűcsere-gyanúinak ítélete (F241-D20, DT1171, 2026-12-12)

**Kézi ítélettábla, nem javítótábla:** a folt-számláló `SECE-HEBER-BETUCSERE` okának (`eszkozok/folt_szamlalo.py`
`ok_sece_heber_betucsere`) egy találata, vagyis egy SECE-elem, amely egy betűben eltér egy Macula-lemmától, és annak
ítélete. A lapra nem hat, a lapgen nem olvassa; a valódi forráshiba javítása a B82-be (2.95) kerül, nem ide. Fejléccel
indul; a sorokat a forrásvizsgálat írja.

| Oszlop | Tartalom |
|---|---|
| `strong` | a SECE görög szócikkének Strong-kódja, nullával kitöltve (`^G\d{4}$`) |
| `sece_alak` | a szócikk `Hebrew:` listájának eleme, nyersen, NFC nélkül (mint a 2.95 `forras_alak`-ja) |
| `macula_alak` | az a Macula-lemma, amelytől a SECE-elem egy betűben eltér, mássalhangzós alakban (a számláló `massalhangzo()` kimenete) |
| `itelet` | `nem_hiba` (a SECE-alak helyes, a számláló kizárja) · `nem_eldontheto` (nyitott tétel marad) |
| `indoklas` | a forrás (Macula-token, szótár), amely az ítéletet alátámasztja (nem üres) |
| `proveniencia` | `scope=… \| forras=… \| ts=…` vagy `manual` |

Az első sor `#` megjegyzés. **Kulcs:** `strong` + `sece_alak` + `macula_alak` (egy SECE-elem két Macula-lemmához is
illeszkedhet). **Értelmező:** `eszkozok/lapgen/bemenet/szotari.py` `sece_itelet_ertelmez(szoveg)` (tiszta függvény;
hibás fejléc, mezőszám, Strong-kód vagy ítélet, üres vagy szóközzel szegélyezett alak, üres indoklás, hibás
proveniencia és ismétlődő kulcs `BemenetHiba`). A folt-kapu leltárában nem áll (ítélet, nem javítósor). Teszt:
`eszkozok/lapgen/tesztek/teszt_sece_javitas.py`.

### 2.97 `sece_homonim_itelet.tsv` — a SECE homonim-alsor gyanúinak ítélete (F241-D20, DT1176, 2026-12-12)

**Kézi ítélettábla, nem javítótábla:** egy SECE G–H pár és a B15 héber alsor (a homonim-feloldás gyanúja) ítélete. A
javítás (forrásolt alsor-kapcsolat) a B81-be (2.92) kerül, nem ide; a lapgen ezt a táblát nem olvassa. Fejléccel
indul; a sorokat a forrásvizsgálat írja.

| Oszlop | Tartalom |
|---|---|
| `gorog_strong` | görög Strong-kód (`G####`) |
| `heber_strong` | héber Strong-kód (`H####`) |
| `b15_entry_id` | a gyanús, nem fő B15 alsor, amelyre a Macula-tokenek glosszája mutat (a homonim-számláló `mas_alsor` jelöltje): a `heber_strong` kódja, legfeljebb egy betűvel (`H2254B`; a B81 szabálya) |
| `itelet` | `nem_hiba` (a pár és az alsor helyes) · `nem_eldontheto` (nyitott tétel marad) |
| `indoklas` | a forrás (Macula-token, B15-sor, SECE-szócikk), amely az ítéletet alátámasztja (nem üres) |
| `proveniencia` | `scope=… \| forras=… \| ts=…` vagy `manual` |

Az első sor `#` megjegyzés. **Kulcs:** `gorog_strong` + `heber_strong` + `b15_entry_id`. **Értelmező:**
`eszkozok/lapgen/bemenet/szotari.py` `sece_homonim_itelet_ertelmez(szoveg)` (tiszta függvény; hibás fejléc, mezőszám,
Strong-pár, `b15_entry_id`, ítélet, üres indoklás, hibás proveniencia és ismétlődő kulcs `BemenetHiba`). A folt-kapu
leltárában nem áll. Teszt: `eszkozok/lapgen/tesztek/teszt_sece_javitas.py`.

### 2.98 `pontcim_itelet.tsv` — a B17 pontcím-gyanúinak ítélete (F241-D20, DT1176, 2026-12-12)

**Kézi ítélettábla, nem javítótábla:** a `pontcim` ok (`adat/hibaokok.tsv`; B17: jelentés nélküli pontcím a szótári
kártyán) egy gyanús sora, a `bdb_szakasz_hu.tsv` egy sora, és annak ítélete. A lapgen nem olvassa. Fejléccel indul; a
sorokat a pontcím-vizsgálat írja.

| Oszlop | Tartalom |
|---|---|
| `strong` | a `bdb_szakasz_hu.tsv` sorának `strong` mezője (`H####`, betűutótaggal is) |
| `sorszam` | a sor `sorszam` mezője (pozitív egész) |
| `bdb_id` | a sor `bdb_id` mezője, tanúként (üres vagy `BDB<szám>`; a táblában 491 sornál üres) |
| `utvonal` | a sor `utvonal` mezője, tanúként (nem üres) |
| `pontcim_alak` | a vizsgált pontcím szövege bájtra nyersen, NFC nélkül (nem üres) |
| `itelet` | `hiba` · `alak_szerkezeti` (csak szerkezeti jelölő, jelentés nem várható) · `kontextusfuggo` · `nem_eldontheto` |
| `indoklas` | mi igazolja az ítéletet (BDB-forrássor, a kártya környezete; nem üres) |
| `proveniencia` | `scope=… \| forras=… \| ts=…` vagy `manual` |

Az első sor `#` megjegyzés. **Kulcs:** `strong` + `sorszam` (a `bdb_szakasz_hu.tsv`-ben egyedi: 36 621 sor, 0
ismétlés, 2026-12-12 mérve; a számláló is ezzel a párral azonosít); a `bdb_id` és az `utvonal` tanú: a hívó veti össze
a táblával, eltérésnél a sor elavult. **Értelmező:** `eszkozok/lapgen/bemenet/szotari.py`
`pontcim_itelet_ertelmez(szoveg)` (tiszta függvény; hibás fejléc, mezőszám, kulcs, `bdb_id`, `utvonal`, alak, ítélet,
üres indoklás, hibás proveniencia és ismétlődő kulcs `BemenetHiba`). A folt-kapu leltárában nem áll. Teszt:
`eszkozok/lapgen/tesztek/teszt_sece_javitas.py`.

### 2.99 `F218_elteres_engedely.tsv` — a B19 regresszió okhoz kötött engedélytáblája (F241-K57, 2026-12-13)

**Napló, nem adattábla** (`naplok/F218_elteres_engedely.tsv`): a jóváhagyott lap a regresszió (B19, `eszkozok/lapgen/regresszio.py`)
ismert állapota; az engedélytábla csak azt a diff-sort engedi át, amelynek ismert, a `hibaokok.tsv`-ben nyilvántartott oka
van. Az **újraalapozás** (`eszkozok/lapgen/ujraalapoz.py`) a hash-referenciát a jóváhagyott laphoz igazítja, és az engedélyfájlból
csak az új fejlécet hagyja meg (üres tábla). A régi séma (`id fajl szakasz mechanizmus kotes regi uj elvart_db ok`, 156
`sor`-kötésű sor: a soronkénti sha256-kötés minden újragenerálással elavult) az újraalapozásig érvényes; a betöltő és az
E52 kapu a fejlécből ismeri fel.

| Oszlop | Tartalom |
|---|---|
| `id` | az engedély egyedi azonosítója (nem üres, a fájlban egyedi) |
| `fajl` | a nézet: `TUDOMANYOS` vagy `KIZARASOK` |
| `szakasz` | a szakasz címe vagy `*` |
| `ok_id` | **kötelező, FK** az `adat/hibaokok.tsv` `ok_id` oszlopára; ismeretlen ok `MerceHiba` (futáskor) és E52 HIBA (kapu) |
| `kotes` | `minta` (a `regi` reguláris kifejezés, a `uj` a behelyettesítés) · `ok` (a `regi` és az `uj` a sor oldalait írja le, `*` = bármi); a `sor` kötés megszűnt |
| `regi`, `uj` | a kötés szerint értelmezett minta-/oldalmező |
| `elvart_db` | hányszor kell az engedélynek illenie (nemnegatív egész); az eltérés `engedely_hiba` |
| `dontes_ref` | a döntés vagy tétel, amely az engedélyt indokolja (nem üres) |
| `proveniencia` | `scope=… \| forras=… \| ts=…` vagy `manual` |

Az első sor `#` megjegyzés lehet; a fejléc az első nem megjegyzés sor. **Kulcs:** `id`. **Betöltő:** `eszkozok/lapgen/regresszio.py`
`engedelyek_betolt` (két séma; az újban a sor `ok` kulcsa az `ok_id`). **Kapu: E52** (`eszkozok/ellenorzes/szabalyok.py`
`e52_engedely_sema`; a `futtat.py`-on át a `push_elott.py` és a CI is futtatja): a fejléc a régi vagy pontosan az új séma;
az újban a mezőszám, az `id` egyedisége, a `fajl` (`TUDOMANYOS`/`KIZARASOK`), a `kotes` (`minta`/`ok`), az `ok_id` FK, az `elvart_db`
(ASCII számjegyek), a `regi`/`uj` reguláris kifejezés fordíthatósága, a `dontes_ref` és a proveniencia alakja. **Kiadás:** a `/kiadas` és az összevont C5 lépése `python eszkozok/lapgen/regresszio.py --id HAMART-001
--uj <a friss lap könyvtára> --teljes --mod kiadas`; elvárt eredmény: 0 engedély nélküli sor. Teszt: `eszkozok/ellenorzes/tesztek/test_szabalyok.py`
(`E52Teszt`), `eszkozok/lapgen/tesztek/teszt_regresszio.py`.

### 2.100 `thayer_ocr_itelet.tsv` — a THAYER-FORRAS-OCR találatainak ítélete (F241, DT1203, 2026-12-14)

**Kézi ítélettábla, nem javítótábla** (a minta a 2.96): a folt-számláló `THAYER-FORRAS-OCR` okának (`eszkozok/folt_szamlalo.py`
`ok_thayer_forras_ocr`) egy találata és az ítélete. A lapra nem hat, a lapgen nem olvassa; a valódi OCR-hiba javítása a B78-ba
(2.77) kerül, nem ide. A számláló értelmezi (`thayer_ocr_itelet`), a `nem_hiba` találatot kiveszi a hibák közül, a `nem_eldontheto`
találat a `nyitott` sorban áll (nem hiba és nem nulla). Fejléccel indul; az első sor `#` megjegyzés lehet.

| Oszlop | Tartalom |
|---|---|
| `kulcs` | `strong\|sz<n>\|alak`: a találatsor `Gxxxx sz<n>: <típus> <alak>` alakjából a típusszó (`ismeretlen`, `futam`, `fordított`, `maqaf-vég`) nélkül; `alak` mássalhangzós héber (futamnál szóközzel elválasztott) |
| `itelet` | `nem_hiba` (a héber alak szándékos: nem OCR- vagy sorrendhiba) · `nem_eldontheto` (nyitott tétel marad) |
| `osztaly` | `aramai_targumi` (arámi/káldeai/targumi alak) · `rabbinikus` · `binjan_idezo` (idézett héber igetörzsi alak) · `plene_defektiv` (a Macula-alak ו/י-betűs írásváltozata) · `nem_hasznalt_gyok` (gyök vagy etimológiai alap) · `tulajdonnev` (név vagy névmagyarázat) · `macula_lemma_mas_alak` (a Macula ismeri a lemmát, a szakasz annak más szótári alakját, pl. többes számát idézi) · `lxx_igei_megfelelo` (a Septuaginta használt igei megfelelőjeként idézett alak) · `normalizalt_sorrend` (a normalizáló `heber_sorrend` lépése, ill. a B78 utáni sorrend nyelvtanilag szokásos; a Macula fordított párja véletlen egyezés, F241 T5) · `maqaf_kotoalak` (szándékosan idézett kötőalak, amelynek a szó végi maqaf a természetes vége: `לִפְנֵי־`; a `maqaf-vég` találat típushoz) · `nincs` (csak `nem_eldontheto` soré) |
| `indoklas` | a szövegkörnyezet és a Macula-bizonyíték, amely az ítéletet alátámasztja (nem üres) |
| `dontes_ref` | a döntés, amely az ítéletet rögzíti (nem üres) |
| `proveniencia` | `scope=… \| forras=… \| ts=…` vagy `manual` |

**Kulcs:** `kulcs`; az azonos alakú ismétlődő előfordulás (ugyanabban a szakaszban) egy kulccsal ítélt. **Értelmező:**
`eszkozok/folt_szamlalo.py` `thayer_ocr_itelet` (szigorú: hibás fejléc, mezőszám, kulcs, ítélet, osztály, üres indoklás vagy
`dontes_ref`, hibás proveniencia és ismétlődő kulcs `ValueError`). A folt-kapu leltárában nem áll (ítélet, nem javítósor).
Teszt: `eszkozok/teszt_folt_szamlalo.py` (`OcrItteletTeszt`, `FutamTeszt`). **A sorszám merge-kor változhat** (a párhuzamos
ágak is a következő szabad számot kérik).


### 2.101 `szamlalo_meresek.tsv` — az okszámlálók mért pontossága és teljessége (F241-K54, 2026-12-14)

**Kézi** tábla (a gazda tölti; a hányadosokat a `python eszkozok/szamlalo_pontossag.py --meres naplok/<f>.tsv --sor <ok_id>`
írja ki). Egy sor egy `hibaokok.tsv`-beli (2.88) ok egy mérése: az okszámláló találatainak pontossága és az ok ismert helyeinek
teljessége, a `szamlalo-ellenor` agent TSV-je (`naplok/…`) alapján. A `hibaokok.tsv` sémája nem változik. Az első sor `#`
megjegyzés.

| Oszlop | Tartalom |
|---|---|
| `ok_id` | az `adat/hibaokok.tsv` `ok_id`-ja (FK); egy ok legfeljebb egyszer |
| `meres` | `naplok/<fájl>.tsv` vagy `naplok/<fájl>.tsv n=<minta>` (mintavételnél a minta nagysága) |
| `pontossag`, `teljesseg` | két tizedes (`0.93`) vagy `-` (a nevező 0) |
| `nyitott` | a számláló „`<ok> nyitott: n`” sora szerinti, név szerint nyitott darab (nemnegatív egész; `0`, ha a számláló nem ír ilyet): a hiba 0, a maradék név szerint nyitott (D22 szerinti lezárás; az orkesztrátor, 2026-12-14). A találatszám = `utana + nyitott`. `-`: a számláló mért értéke (`utana`) már tartalmazza a név szerint nyitottat (általános eset; ma egyik sorban sem áll); a találatszám ekkor `utana`, a „nyitott ok 0-s számlálóval” szabálynál a `nyitott` 0, a `--futtat` csak az `utana`-t veti össze |
| `elfogadva` | `-` (nincs elfogadás) vagy `elfogadott pontosság <X.XX> (…)` alakú szöveg (a `<X.XX>` két tizedes), amely döntésre hivatkozik (regex `\bDT(?:\d+|-F\d+[a-z]*)\b`: `DT<nnn>` vagy `DT-F<szám><betűk>`), pl. `elfogadott pontosság 0.28 (DT<nnn>: …)`. HIBA, ha a mező üres, nem így kezdődik, nincs benne döntéshivatkozás, vagy a `<X.XX>` nem egyezik a mérésből újraszámolt pontossággal (`formaz`). Ha rendben van, a küszöb alatti pontosság (n ≥ 10) nem HIBA, hanem JELZÉS („elfogadott pontosság <érték> (n=…): <a zárójeles rész, 90 karakterre>”); az elfogadás csak a pontossági küszöbre hat, a nyitott+0, a kész ok ÁLNEGATÍV-ja, az elavult mérés és a teljesség szabályát nem oldja; küszöb feletti pontosságnál FIGYELMEZTETÉS („az elfogadás felesleges”). Lejárat (DT1226): az `elfogadva` is kaphat lejáratot (a két alak fent); ha van és lejárt: HIBA; ha nincs: az állapot-kapu (A) FIGYELMEZTETÉS („az elfogadott pontosság lejárat nélküli; a lejáratot a KU6 listáján kell pótolni”; a régi sorok miatt), a diff-kapu (B) viszont HIBA, ha egy új vagy megváltozott (nem `-`) `elfogadva` nem nevez lejáratot. Diff-kapu: ha egy ok `elfogadva` mezője a base-hez képest megváltozott és nem `-`, az ok hatályos: a mérő TSV-nek a diffben kell lennie (friss mérés), mint az új oknál; a döntéshivatkozás száma nem számít: a DT-szám cseréje (számkiosztás, `DT1215` → `DT<nnn>`) nem változás, csak a szöveg módosulása az |
| `elfogadva_teljesseg` | `-` (nincs elfogadás) vagy `elfogadott teljesség <X.XX> (…)` alakú szöveg (a `<X.XX>` két tizedes), amely döntésre hivatkozik (ugyanaz a regex, mint az `elfogadva`-nál), ÉS `lejárat: …` részt tartalmaz: az elfogadás mindig lejárattal áll (a kapitány, F241 D41, 2026-12-20; DT1226). A lejárat két alakja (mindkét elfogadás-mezőre közös): `lejárat: N<szám>` (lejárt, ha az `N<szám>` tétel nem nyitott) vagy `lejárat: <szál>/<lépés>` (pl. `241/KU6`; lejárt, ha az `adat/terv_lepesek.tsv` (szal, lepes) sorának `allapot`-a `kesz` vagy `elvetve`, vagy a sor nincs). HIBA, ha a mező üres, az alak rossz, nincs döntéshivatkozás, nincs lejárat, a `<X.XX>` nem egyezik a mérésből újraszámolt teljességgel, vagy a lejárat lejárt (a `NYITOTT_FELADATOK.md` „## Lezárva” szakasza előtt nincs nyitott, `~~`-vel vagy „lezárva/lezárt/elvetve” jelöléssel nem lezárt `**N<szám>` listaelem; a hiányzó tétel és a hiányzó fájl is lejárt). Ha rendben van, a küszöb alatti teljesség (k ≥ 10, nem `kesz` ok) nem HIBA, hanem JELZÉS („elfogadott teljesség <érték> (k=…): <a zárójeles rész, 90 karakterre>”); csak a teljességi küszöbre hat, a kész ok ÁLNEGATÍV-ját, a pontosságot, a nyitott+0 és az elavult mérés szabályát nem oldja; küszöb feletti teljességnél (vagy kész oknál) FIGYELMEZTETÉS („az elfogadás felesleges”). Diff-kapu: a megváltozott, nem `-` érték hatályossá teszi az okot (friss mérő TSV kell); a DT-szám cseréje nem változás |
| `proveniencia` | `manual` vagy `scope=… \| forras=… \| ts=…` |

**A két hányados** (a NEM ELDÖNTHETŐ és a NEM IGAZOLT egyikbe sem számít): `pontossag` = VALÓDI / (VALÓDI + ÁLPOZITÍV) a
számláló találatain; `teljesseg` = MEGTALÁLT / (MEGTALÁLT + ÁLNEGATÍV) az ok ismert forráshelyein. `n` = VALÓDI + ÁLPOZITÍV +
NEM ELDÖNTHETŐ; `k` = MEGTALÁLT + ÁLNEGATÍV. Küszöb: 0,8 és n (k) ≥ 10 (a szerkesztő, 2026-12-13: „Igen, mehet így”).

**Kulcs:** `ok_id`. **Kapu (E51, `eszkozok/szamlalo_pontossag.py`).** (A) a fej-állapot minden okára: 1. `utana` egész;
2. nyitott ok nem lehet 0-s számlálóval (a számláló vak, vagy az állapot elavult; K54 kapu-döntés 2), kivéve ha `nyitott` > 0 (JELZÉS: „hiba 0, n név szerint nyitott (következetes, D22)”), vagy ha a `szamlalo_hatokor` `lap` / `lista` (JELZÉS: a szűk számláló 0-ja nem igazol kész állapotot; KI16-K); 3. kész ok nem lehet
`utana` > 0, és `nyitott` > 0-val FIGYELMEZTETÉS („kész ok név szerint nyitott tétellel”); a `nyitott` nemnegatív egész (különben HIBA); 4. az oknak van mérés-sora; 5. a `meres` alakja jó, a mérő TSV létezik és olvasható; 6. az okhoz a saját csoport
sorai számítanak (módonként); 7. a pontossági sorok száma = `n=` (különben `utana + nyitott`), az `n=` nem nagyobb `utana + nyitott`-nál (különben a
mérés elavult); 8. a tárolt hányadosok = az újraszámoltak; 9. a pontosság < 0,8: n ≥ 10 esetén HIBA, kisebb mintán
FIGYELMEZTETÉS, a kis minta egyébként JELZÉS; 10. kész oknál az ÁLNEGATÍV hely HIBA, a 0/0 teljesség JELZÉS (nem értelmezett;
K54 kapu-döntés 1), nem kész oknál a teljesség < 0,8: k ≥ 10 esetén HIBA (rendben álló, lejárattal bíró `elfogadva_teljesseg` esetén JELZÉS; a lejárt vagy hibás elfogadás HIBA), egyébként FIGYELMEZTETÉS; 11. a tábla fejléce, az
`ok_id` egyedisége és létezése (árva mérés nincs), a proveniencia alakja. (B) a diffben (base..head) a hatályos ok (új sor,
változott `szamlalo`, `kesz`-re váltó `allapot`) mérő TSV-je szerepel. **Mód:** a `kapu_modok.tsv` (2.78) `szamlalo_pontossag`
sora; `figyelmeztet` esetén minden HIBA FIGYELMEZTETÉSre fokozódik le (`[figyelmeztető mód: HIBA lenne]` előtaggal), `bukik`
esetén bukik; hiányzó sor: `bukik`. **Mit nem mér:** hogy a mérő TSV ítéletei helyesek-e (a független ellenőr dolga).
**`--futtat [--ok <ok_id>]`** (lassú, okonként perc, ezért nem CI-, nem push_elott-feladat): lefuttatja a `hibaokok.tsv` `szamlalo` parancsát (a repó gyökeréből, `shlex.split`), a mért érték az utolsó önálló egész számot tartalmazó sor (a `folt_kapu.py --futtat` szabálya), a nyitott a `<ok> nyitott: n` sor; okonként a tárolt `utana`/`nyitott` vs. mért, eltérésnél HIBA sor és kilépési kód 1.
Teszt: `eszkozok/teszt_szamlalo_pontossag.py`.

**`[BEFAGYASZTOTT]` előtag (kizárt sor; az orkesztrátor, 2026-12-14).** A mérő TSV-nek az a sora, amelynek `bizonyitek` mezője `[BEFAGYASZTOTT]` előtaggal kezdődik, ítélettől függetlenül egyik hányadosba és a pontossági sorok számába (`n`) sem számít (a `--meres` kiírása: „kizárt (befagyasztott) N”). Ok: a befagyasztott lap (`lap_befagyasztas.tsv`, 2.59) a régi kiadás, nem a mai generátor kimenete, ezért a mai számláló ellen sem ÁLNEGATÍV, sem VALÓDI nem mérhető rajta. A sor `lap` mezőjének első `[A-Z][A-Z0-9]*-\d{3}` azonosítója szerepeljen a `lap_befagyasztas.tsv` `id` oszlopában; ha nincs azonosító vagy nincs a táblában, az állapot-kapu HIBA („a [BEFAGYASZTOTT] jelölt sor lapja (<ID>) nincs a lap_befagyasztas.tsv-ben”).

### 2.102 `bemenet_teljesseg_kivetelek.tsv` — a bemenet-teljesség kapu jóváhagyott kivételei (F241, DT1222, 2026-12-19)

**Kézi** tábla, a szerkesztő döntésével (2026-12-19: „Elfogadom”). A bemenet-teljesség kapu (`eszkozok/bemenet_teljesseg.py`, a
D35 „Hiányzó kapuk (1)”) minden küszöbös motívumra (`lap_kuszob.tsv`, `elerte_kuszobot = igen`) minden kötelező
(`kotelezo = igen`), aktív (`allapot = aktiv`) és motívumonkénti bemenetre (`lapgen_bemenetek.tsv`, 2.66) legalább 1 sort
követel. Motívumonkénti a tábla, ha a fejlécében `motivum…`, `id_a` vagy `id_b` oszlop áll (az adatsor nélküli tábla is), vagy
`id` oszlopa motívumazonosítót hordoz; az adatsor nélküli, csak `id`-oszlopos és a hiányzó fájlú bemenet nem eldönthető, és
HIBA. A `*` érték minden motívumra számít; a sor nem számít, ha `allapot` mezője `felfuggesztve`, `inaktiv`, `kivezetve` vagy
`torolve`. A hiány HIBA, hacsak e táblában nincs rá kivétel. Kiváltó eset: az ANTROP-001 friss lapjának 9. szakasza üres volt, mert a
visszhang-bemenet (B38/B39) hiányzott, és semmi nem jelezte. A kivétel indoka az, hogy a bemenet az adott motívumra
jogosan üres. Az első sor `#` megjegyzés.

| Oszlop | Tartalom |
|---|---|
| `motivum` | a küszöbös motívum azonosítója (pl. `ALVIL-001`) |
| `bemenet` | a `lapgen_bemenetek.tsv` `id`-je (pl. `B40`) |
| `indok` | miért jogos a 0 sor (nem üres) |
| `dontes_ref` | a kivételt jóváhagyó döntés: `DT<n>` vagy ágon `DT-F<n><betűk>` (nem üres) |
| `proveniencia` | `scope=… \| forras=… \| ts=…` vagy `manual` |

**Kulcs:** `motivum` + `bemenet`. A fájl hiánya: nincs kivétel. **Kapu:** a kivétellel eltakart hiány nem HIBA (a kimenet
`kivétel` állapotot ír); HIBA a hibás fejléc, a nem öt kitöltött mezős sor, a döntésre nem mutató `dontes_ref` és a kétszer
álló kulcs, és az ilyen sor (a kétszer álló kulcs mindkét sora) nem takar el hiányt; FIGYELMEZTETÉS az elavult kivétel (a párnak ma van sora, vagy a pár nem
vizsgált). Új kivétel csak döntéssel kerül be; a valódi adathiány nem kivétel, hanem pótlási tétel (a 2026-12-19-i
besorolásban: ALVIL-001 B38, B39; ISTENTISZT-001 B40). A nulláról készülő és a befagyasztott lapok hiánya sem kivétel: azok
az újraíráskor dőlnek el.

**Mód:** a CI-ben **figyelmeztető** (jelentés, nem bukik; a „Bemenet-teljesség és üres szakasz” lépés), mert a befagyasztott
és a nulláról készülő lapok hiányai a mai adaton állnak; a bukó módra (`--kapu`) váltás külön döntés. Teszt:
`eszkozok/teszt_bemenet_teljesseg.py`.

**A társkapu, üres szakasz** (`eszkozok/ures_szakasz.py`, a D35 „Hiányzó kapuk (2)”; nincs saját táblája): a generált lapon
(`generalt_proba/lexikon/`, `lexikon/` `*_TUDOMANYOS.md`) az a szakasz üres (HIBA), amelynek a címsora és a következő azonos
vagy magasabb szintű címsora között csak bevezető (a `lapgen_sablonok.tsv`, 2.67, legalább 20 szó szerinti betűt hordozó
mondata, vagy `<!-- olvasói -->` jelölős mondat), üres sor és tartalom nélküli alszakasz áll (a puszta alcím nem tartalom; az
alszakasz állapota a szülőbe összegződik: tartalmas alszakasz tartalom, kimondott hiányú alszakasz kimondott hiány); a
kimondott hiány (`<!-- ÜRES-BLOKK`/`ÜRES-NYELV`, `*(üres blokk: …)*`, „nincs adat” sablon) `jelzett_hiany`, a bevezető
nélküli, csak címsorból álló szakasz nem hiba. A kimondott hiány nem jelzi, hogy a hiány oka bemenethiány-e: azt a
bemenet-teljesség kapu fogja (a kiváltó esetben a B38/B39). Módja ugyanaz (figyelmeztető).
Teszt: `eszkozok/teszt_ures_szakasz.py`.

### 2.103 `szerep_szerzodesek.tsv` — a session-szerepek elvárt szerződései (F241-KI0, 2026-12-19)

Kézi tábla. Egy sor egy session-szerep elvárt szerződése; a `eszkozok/terv_futtat.py` a `szabad` kimenet promptjába, a Feladat-sor után
`Szerződés (<szerep>):` blokkként írja (`.claude/commands/terv-futtat.md`). Forrás: a szerkesztő, 2026-12-19, a „mik a sessionok elvárt
szerződései?” kérdésre adott táblára: „Igen, a szerepszerződések kerüljenek a futtatóba”. Szabályt nem másol: a `hivatkozas` a szabályhely.
A `szerkesztő` nem session, nincs szerződése.

| Oszlop | Tartalom |
|---|---|
| `szerep` | a szerep neve; a tervtábla `szerep` értékére a `eszkozok/modell_szerepek.json` `kulcsszavak`-ján át képezhető (pl. `független ellenőr` ↔ az `ellenőr` kulcsszó); `*`: a közös sor |
| `modell` | a kért modell családja (az első szó számít); ahol a szerep a `modell_szerepek.json`-ban is áll, csak tükör: a json `ajanlott[0]`-ja az egyetlen hely, az eltérés a futtató figyelmeztetése és a teszt bukása |
| `effort` | a szerződés effortja (az első szó számít; üres: nincs kikötés); a json `effort_min` alsó határ marad, ha a szerződés alacsonyabb, a futtató a magasabbat írja ki és figyelmeztet |
| `bemenet`, `kimenet`, `tilos`, `jelent` | mit kap, mit ad (kész), mit nem tehet, kinek jelent |
| `hivatkozas` | a szabályhely (egy szabály, egy hely: `CSAPDAK.md` „Hol áll egy szabály”) |

**A `*` sor** a minden szerepre közös elvárásokat adja; a sémához illően a `kimenet` oszlopba kerül `közös:` előtaggal (a `tilos` és a
`kimenet` jelentése a szerepsoroknál adott, a közös elvárás egyik sem), a prompt `- Közös:` sora. **Kulcs:** `szerep`. **Betöltő:**
`eszkozok/terv_futtat.py` (`szerzodesek_olvas`); a tábla `split('\t')`-bel olvasandó. **Kapu:** nincs külön E-szabály; a
`eszkozok/teszt_terv_futtat.py` bukik, ha a tervtábla valamely `szerep`-éhez (a `szerkesztő` kivételével) nincs szerződés, vagy a szerződés
modellje eltér a `modell_szerepek.json`-tól.

### 2.104 `terv_taskok.tsv` — a tervlépések task-táblája (F241-KU11, 2026-12-20)

Kézi tábla. Egy sor egy task egy tervlépésen (`terv_lepesek.tsv`, 2.79) belül: a lépésen belül párhuzamosan indítható, saját írható
útvonalú és saját ellenőrző parancsú munkadarab. Forrás: KU11 (`adat/terv_lepesek.tsv`), próbaterv: `naplok/F241_KU11_probaterv_2026-12-20.md`.
A tábla üres, csak fejléccel indul; hogy mely lépések kapnak taskot és mikortól, a szerkesztőé. A tábla hiánya nem hiba (nincs task).

| Oszlop | Tartalom |
|---|---|
| `szal` | mint a `terv_lepesek.tsv`-ben |
| `task` | `<lépés>.<n>` (`^[A-Z]{1,3}\d+[a-z]?\.\d{1,2}$`, pl. `KI10.1`); a `<lépés>` a tervtábla (szal, lepes) sora; külön `lepes` oszlop nincs |
| `leiras`, `termek` | olvasói mondatok, kötelezők: mi a task, és mi létezik, ha kész (a task-szerződés „Termék” sora) |
| `allapot` | `nyitott` / `kesz` / `elvetve`; a jelölést a kapitány írja, a futtató nem |
| `hivatkozas` | a `kesz`-hez a `kesz` parancs KÉSZ sora vagy a PR, az `elvetve`-hez DT-szám vagy idézet |
| `gazda` | a `eszkozok/modell_szerepek.json` egy kulcsszava, vagy `kulso:<név>` (pl. `kulso:minimax`) |
| `modell_effort` | `<modell>/<effort>`: a modell `opus`, `sonnet` vagy `haiku`, az effort `low`, `medium`, `high`, `xhigh` vagy `max` (pl. `sonnet/medium`); `kulso:<név>` gazdánál `-` is állhat; kötelező |
| `indok` | egy olvasói mondat: miért ez a modell és effort; kötelező, nem üres |
| `ellenorzo` | egy `python …` parancs a gyökérből; a 0-s kilépés az átmenés; shell nélkül, `sys.executable`-lel fut |
| `irhato` | vesszős, repón belüli útvonalak; a `/`-re végződő elem mappa; glob nincs |
| `fugg` | vesszős task-azonosítók ugyanabban a szálban; másik lépés taskjára is mutathat |
| `kontextus_becsles` | (KU12.5) a task becsült hozzájárulása a gazda kontextusához, ezer tokenben; `Nk`, `Nk:TASK` vagy `-` (l. lent) |
| `gep_eroforras` | (KU12.5) a task kizárólagos gép-erőforrása: `-`, `vps-lapgen` vagy `c-lemez` (nehéz helyi futás, pl. a teljes `test_szabalyok.py`) |
| `vegrehajtas` | (KU14.1) a végrehajtás módja: `gazda`, a tervező javaslata (`javaslat:workflow…`) vagy a szerkesztő jóváhagyta Workflow (`workflow…` idézettel; l. lent) |
| `tartalom` | (KU14.1, a kiadási kapitány specifikációja) miből vesz a task olyan számot, verset, jelentést vagy ítéletet, amely elavul, ha a forrás később változik: `-` vagy útvonallista (l. lent) |

**`kontextus_becsles` (KU12.5).** Az alap a gazda oldali **növekmény**, nem a csúcs: a mérési napló (2.107) `session` sorának
`csucs − betajolas` értéke ×1,7 (a kapitány technikai döntése, 2026-12-22, DT920: a növekmény az alap, nem a csúcs; ez eltér a
`naplok/F241_KU12_TERV_2026-12-21.md` 4. pontjától). Alakok: `Nk` (pl. `67k`): a gazda becslése mért hivatkozás nélkül, az indoka
a PR-ban; `Nk:TASK` (pl. `201k:KU11`): mért hivatkozás, a `TASK` a mérési napló `azonosito` oszlopának lépés- vagy
task-azonosítója ugyanabban a szálban; `-`: csak `kesz` vagy `elvetett` soron, illetve `kulso:` gazdánál. Az N pozitív egész, a
`k` kötelező, a plafon 300. A mért növekmény: a (`szal`, `azonosito`=TASK, `tipus`=`session`) sorok legnagyobb
`csucs − betajolas` értéke, ezerrel osztva, felfelé kerekítve; az alágens-sor és a `-` betájolású sor nem alap. A hivatkozó N a
mért növekménynél nem lehet kisebb (a ×1,7 ráhagyást a gazda adja, a kapu csak az alsó korlátot nézi).

**`gep_eroforras` (KU12.5).** A futtató párhuzam-halmazába kizárólagos erőforrásból egy task kerül. Nem kerül be az a task,
amelynek erőforrását a szál egy `fut` / `ismeretlen` állapotú taskja (KU12.3 élő állapota), egy másik futó `lapgen: igen` lépés
(`vps-lapgen`), vagy ugyanabban a kimenetben egy már kiadott task tartja: `vár: <task> (erőforrás vps-lapgen (<foglaló>))`. Egy
gazda láncában ugyanaz az erőforrás sorban fut (egy session). Készenlétben a lépés várt függése nem foglaló.

**`vegrehajtas` (KU14.1, D54).** A tervező a terv írásakor taskonként javasolja a végrehajtás módját, a szerkesztő taskonként jóváhagyja vagy elveti (a szerkesztő, 2026-12-22: „Szerintem igy kellene: a worflow már nem fix. A Tervező amikor felépíti a tervet tesz erre javaslatot. És én arra a feldatra jóváhagyom vagy nem.”). Alakok: `gazda` (a gazda maga, háttér-alágensekkel; alapérték); `javaslat:<mód> lepes=N alagens=N perc=N keret=NM` (a tervező javaslata, döntés még nincs; idézet nem áll benne); `<mód> lepes=N alagens=N perc=N keret=NM „<a szerkesztő mondata szó szerint>” (ÉÉÉÉ-HH-NN)` (jóváhagyva; az idézet legalább 8 karakter). A `<mód>` `workflow` (kódoló részek is) vagy `workflow-olvaso` (csak olvasó részek). A korlátok: `lepes` a szkript fázisai, `alagens` az összes alágens-hívás, `perc` a falidő (a gazda háttér-időzítővel állítja le), `keret` a futás előtti tokenforgalom-becslés millióban (cache-olvasással; a futás utáni mérés, `keret_meres.py --taskok --ki naplok/KU14_meres/task_kontextus.tsv`, ehhez mér). Kemény plafon: `lepes` ≤ 4, `alagens` ≤ 10, `perc` ≤ 120, `keret` ≤ 20M. Elvetésnél az érték `gazda`, az elvetés mondata a `hivatkozas`-ba kerül. A Workflow egyetlen szkriptje `eszkozok/workflow/task_szetosztas.js`; a `eszkozok/workflow_jovahagyas_or.py` PreToolUse-hook minden más Workflow-indítást elutasít (a jóváhagyást az `origin/main` táblájából olvassa, a munkafából nem; másolt szkript, inline szkript, mentett név, repón belüli vagy relatív jelentésmappa, `gazda` vagy `javaslat:` sor, nem `nyitott` task, más mód, a sorbelinél nagyobb korlát); kijárat csak a szerkesztő saját kérésére: a `PARDES_WORKFLOW_SZABAD=1` környezeti változó, amelyet csak ő állít. A mező bontója (`vegrehajtas_bont`) a hookban áll, a kapu ugyanazt hívja.

**`tartalom` (KU14.1).** Nem a futáshoz olvasott fájlok teljes listája, csak a tartalmi forrás, amelynek változása a task termékét elavulttá teszi (`naplok/F241_EGYADAT_TERV_2026-12-22.md` 8. pont). `-`: a termék gépi és újrafuttatható, vagy nincs tartalmi forrása. Különben vesszővel, szóköz nélkül elválasztott repón belüli utak az `irhato` szabályai szerint (a `/`-re végződő elem mappa; glob, abszolút út, `\` és `..` nincs). A nem létező út nem hiba (a forrás egy korábbi task terméke lehet), és a saját `irhato`-val való átfedés sem. A sorrendőrző szabály (B `irhato`-ja és A `tartalom`-ja metszi egymást → A csak B után) nem ennek az oszlopnak a kapuja, hanem a kiadási kapitány külön taskja.

**Kulcs:** (`szal`, `task`). **Függésgráf:** a taskok `fugg`-je, és a lépésszint tranzitív öröklése (ha a tervtáblában S-ből a `fugg`-láncon
F elérhető, S minden taskja F minden taskjától függ, task nélküli köztes lépésen át is). **Betöltő:** `eszkozok/terv_futtat.py`: a `szabad` a taskkal bíró szabad lépésnél kiírja a párhuzam-halmazt
(mohón, a tábla sorrendjében, átfedő írható út nélkül) és taskonként a `Task-szerződés (<task>)` blokkot (a `Termék:` után `Modell/effort:` és `Indok:` sorral); a `kesz <szál> <task>` a
merge-base-től számolt diffet az engedett utakhoz (a task és tranzitív előfeltételei `irhato`-ja) méri, lefuttatja az ellenőrzőt, és
egyetlen `KÉSZ`/`NEM` sort ír. **Kapu:** E45 (`e45_taskok`): hibás fejléc, task-alak vagy lépés, kettős kulcs, érvénytelen `allapot`/`gazda`,
üres `leiras`/`termek`, hibás `modell_effort`, üres `indok`, üres vagy nem `python` ellenőrző, hibás írható út, önmagára, nem létezőre mutató vagy körös `fugg`, nem kész
előfeltételű `kesz`, és két `nyitott` task átfedő írható útja függésgráfbeli sorrend nélkül: HIBA. KU12.5: hibás alakú, 300k
fölötti, a mért növekménynél kisebb vagy nem mért alapra hivatkozó (mérési napló vagy `session` sor nélküli) `kontextus_becsles`,
`-` nem kész, nem elvetett, nem `kulso:` soron, és ismeretlen `gep_eroforras`: HIBA; KU14.1: hibás `vegrehajtas` (ismeretlen mód, hiányzó vagy plafon fölötti korlát, `javaslat:` idézettel, jóváhagyott `workflow*` idézet és dátum nélkül), és hibás `tartalom` (üres mező, `-` más elemmel, üres elem, szóköz az elem szélén, glob, abszolút út, `\`, `..`, ismétlődő elem): HIBA; a párhuzam-halmazt a kapu nem nézi.
**Teszt:** `eszkozok/teszt_terv_taskok.py`, a futtatóra `eszkozok/teszt_terv_futtat.py`, a hookra és a szkriptre `eszkozok/teszt_workflow_szetosztas.py`. A tábla `split('\t')`-bel olvasandó.

### 2.105 `lap_hibaszam.tsv` — a KI16 tizennégy okának száma a kész lapon (F241-KI16.4, D53, 2026-12-21)

**Gépi** tábla: csak a `python eszkozok/lap_hibaszam.py --meres --elonezet-gyoker <mappa> [--fej <commit>]` írja, kézzel
szerkeszteni tilos (a kézi szám az E56 F2-je). Egy sor egy (ok, lap) pár: a terv (`naplok/F241_KI16_TERV_2026-12-21.md`)
3. pontjának 14 oka × minden mért lap, mindig teljes téglalap. A lapok köre az `adat/motivumok.tsv` `id` oszlopa (HAMART-001,
ISTENTISZT-001: kiadandó, nem maradhat ki), a nem generálható lapok nélkül: ezeket a gép a
`naplok/KI16_meres/lapmeres/<fej7>_kimaradt.tsv` fájlba írja (első sora `# fej=<40 hex> | <proveniencia>`, fejléce `lap ok`,
üresen is áll; a lapok mappájának `NEM_GENERALHATO.tsv`-jéből). Az alapon mért lap nem tűnhet el (F3). A számot a kész lap szövegén a mérő három modulja adja (`eszkozok/ki16_szamlalo/{generator,adat,proza}.py`,
`talalatok(lap_id, szoveg)`); a lapot a mérés nem generálja (azt a `--generalj --elonezet-gyoker <repón kívüli mappa>`
végzi a HEAD-hez), a mappában kell állnia (`lexikon/<ID>_TUDOMANYOS.md` vagy
`lap/lexikon/…`). A mérés mellé a gép a találatlistát is írja: `naplok/KI16_meres/lapmeres/<fej7>.tsv` (első sora
`# fej=<40 hex> | <proveniencia>`, fejléce `lap sor ok_id idezet`, soronként egy találat). Az alapmérés a KI16.5. Az első
sorok `#` megjegyzések. A tábla üres (csak fejléc) a KI16.5 előtt.

| Oszlop | Tartalom |
|---|---|
| `ok_id` | a 14 ok egyike (`KI-ATLAG`, `EREDET-SZURO`, `F-TART`, `OSHL-BDB`, `LXX-TOCSALAD`, `LXX-TOKEN`, `NEV-DOMAIN`, `K-INDOK`, `THAYER-OCR`, `L11-SORREND`, `L12-BETUCSERE`, `BDB-VERSHIV`, `USZ-ONOMA`, `PROZA-TENY`) |
| `lap` | egy mért lap azonosítója (`adat/motivumok.tsv`) |
| `szam` | a találatok száma a lapon (nemnegatív egész); egyezik a találatlista (ok, lap) sorainak számával |
| `fej` | a commit teljes (40 jegyű) hash-e, amelyből a mért lapok generálódtak; a táblában egy érték |
| `lap_sha256` | a mért lap fájljának SHA-256-ja (64 kis hex); laponként egy érték |
| `proveniencia` | `scope=… \| forras=python eszkozok/lap_hibaszam.py --meres … \| ts=…` (a gépé; `manual` nem állhat) |

**Kulcs:** (`ok_id`, `lap`). **Kapu:** E56 (`eszkozok/ellenorzes/szabalyok.py`, logika: `eszkozok/lap_hibaszam.py`), a CI-ben és a
`push_elott`-ban a `futtat.py` hívja (mint az E49–E55-öt); az alap és a fej a `futtat.py` diffjéé (`--diff-alap`,
`--diff-fej`; ha nem oldható fel: `origin/main` és `HEAD`; a `push_elott` figyelmeztet, ha az `origin/main` nem frissíthető);
push-eseménynél nem mér (a PR-en fut; a main gépi commitja, pl. a számkiosztás `DONTESEK.md`-je, nem mérhető újra). A táblákat a kapu a fej commitjából olvassa. A terv
5. pontjának hét bukási feltétele, mind HIBA:
F1 **elavult a mérés** (a `fej` óta a fejig lapbemenet vagy mérő változott; a `fej` nem oldható fel, vagy nem őse a fejnek;
nincs mérés, pedig lap változhatott, vagy kész KI16-ok áll mérés nélkül); F2 **kézi a szám** (a szám nem a találatlistáé, a
lista hiányzik vagy más fejre szól, a proveniencia nem a gépé, a sorszám 1-nél kisebb; `--elonezet-gyoker`-rel: a lapon
újraszámolt szám vagy a lap sha256-ja eltér, a mérő modulja hiányzik); F3 **nő a szám** (bármely pár száma nagyobb, mint az
alap táblájában; kivétel sem engedi); F4 **kint maradt egy kész ok** (a nulla-mérce két lapjának (2.106)
egyikén a kész ok száma nem 0, és kivétel sem takarja, vagy több, mint a kivétel `db`-je; a 0-s pár kivétele felesleges, az
is F4); F5 **nincs indoka a kivételnek**
(2.106); F6 **egy PR-ban a mérő és a javítás** (a diff mérőt és lapbemenetet is ír); F7 **hibás a séma** (fejléc, mezőszám,
értékkészlet, kettős kulcs, hiányzó pár, több fej vagy laponként több sha; a kivételtábla hiánya is).
**Lapbemenet (tág definíció; a szűkítés KU6-jelölt, a KI16.9-ig nem szűkül):** `eszkozok/lapgen/` (a tesztek és a `.md`
nélkül); a lapkód (`eszkozok/lexikon_general.py`, `nevelo.py`, `nyilt_mag_*.py` a `_kapu` nélkül, `sqlite_epit.py`) és az
általa közvetlenül vagy áttételesen importált `eszkozok/` modulok (az import-gráf lezártja, gépileg; pl. `kiejtes`,
`bdb_tagolas`, `szotari_glossza`); `motivumok/` és `konkordancia/` minden fájlja; az `adat/lapgen_bemenetek.tsv` (2.66)
minden `aktiv` sorának útja (a `;`-vel elválasztott utak külön, a `<ID>` és a `*` mintaként; így az `adat/hibaokok.tsv` (B83), a `naplok/F123_teljesseg_<ID>.tsv` és az
`eszkozok/olvaso_szerver/konfig/bdb_jelek.tsv` is), maga a jegyzék; és az `adat/` alatti (alkönyvtáras is) fájl, amelynek
nevét a lapkód vagy importja említi; a jegyzékből kimarad a lapgen bemenet-hash őrének kivétele
(`eszkozok/lapgen/regresszio.py` `HASH_OR_KIVETEL`, N240, DT920; ma a B51: `DONTESEK.md`, `dontesek/uj/*.md`), a kapu ugyanabból a
konstansból olvassa: a lap a B51-ből csak a hivatkozott döntések dátumát és érvényességét olvassa, ha az változik, a lap
szövege változik, és a mérés elkapja; a többi, a kapu-, mérési és tervtáblák (`NEM_LAPBEMENET`: `lap_hibaszam`,
`lap_hibaszam_kivetelek`, `hibaokok`, `hibaok_kivetel`, `szamlalo_meresek`, `kapu_modok`, `javitosor_ok`, `terv_lepesek`,
`terv_taskok`, `terv_bemenetek`, `auditok`, `szerep_szerzodesek`, `terv_inditas`) nélkül, ha a jegyzék sem sorolja. A bájtkód
(`__pycache__/`, `.pyc`) sosem lapbemenet és sosem mérő. **Mérő:** `eszkozok/ki16_szamlalo/` (a tesztek nélkül) és a
`naplok/KI16_meres/` adatfájljai (pl. `naplok/KI16_meres/adat/l11_sorrend_kulcsok.tsv`; a `lapmeres/` és a vizsgalista,
`ki15_leletek.tsv`, nélkül). **Kész ok:** a `--zart` lista, az `adat/hibaokok.tsv` `kesz` állapotú KI16-okai, a
`--ki18-kapu`-nál mind a 14; a 14 ok sorát a KI16.5 írja be (`nyitott`), onnan a `kesz`-re váltás az F4-et élesíti; a
csak a `hibaokok.tsv`-t érintő PR is indítja a kaput. **Hatály a CI-ben:** a kapu nem mér, ha a diff sem lapbemenetet, sem
mérőt, sem a kapu fájljait (a két tábla, a `hibaokok.tsv`, a `lapmeres/` mappa) nem érinti; az üres táblát csak akkor
fogadja el, ha a diff lapbemenetet nem érint, az alapon sincs mérés, és kész KI16-ok sincs. **Bootstrap-mentesség:** ha a PR alapján
(merge-base) még nincs `eszkozok/lap_hibaszam.py`, vagyis a PR hozza be a kaput, a CI-ben a „nincs
mérés” nem bukik (nincs mihez mérni); amint a kapu a main-en áll, a szabály teljes. A CLI (`--kapu`, `--ki18-kapu`)
az üres táblán mindig bukik. **Kijárat (gépi):** a lapbemenetet vagy mérőt érintő PR akkor zöld, ha a saját fejére
újramérték: `python eszkozok/lap_hibaszam.py --generalj --elonezet-gyoker <mappa>`, majd `--meres --elonezet-gyoker <mappa>
--fej HEAD`, majd a tábla és a `lapmeres/` fájlok commitja (a mérés utáni commit lapbemenetet nem érinthet); a bukási üzenet ezt a parancsot
kiírja. **Következmény, szándékosan:** a KI16.5 alapmérése előtt minden lapbemenetet érintő PR bukik (az üzenet: „a KI16.5
alapmérés hiányzik”); utána minden ilyen PR újramérést kíván (a csak döntést hozó, `DONTESEK.md`-t vagy `dontesek/uj/*.md`-t író PR nem: a B51 nem lapbemenet), a lapgenerálás a VPS gépsorán megy (a CI lapot nem
generál). **Állapot** (a kimenet táblája): `KÉSZ` (0), `KIVÉTEL` (a szám legfeljebb a kivétel `db`-je), `NYITOTT`.
**KI18:** `--ki18-kapu --egyezes <mappa>`: a KI18-ban generált mért lapok sha256-ja a táblabeli; eltérésnél BUKÁS és
megállás. **A Codex-bírálat (#1354) után:** a lap sha256-ja a CRLF -> LF normalizált bájtokra készül (platformfüggetlen);
a Git-utak idézőjel nélkül (`core.quotepath=false`), az idézőjelezett ékezetes út visszafejtve; a TSV-fejléc BOM-ja nem
hiba; a törölt fájl is lapbemenet, ha a lapkód a nevét említi (`adat/`) vagy a modulját importálja (`eszkozok/*.py`); az
import-gráf a repó gyökeréről (`eszkozok.x`) is old; a tesztkizárás csak `.py`-ra áll; a név szerinti felismerés bármely
kiterjesztésre. F3: az alap olvashatatlan, hibás vagy nem teljes táblája BUKÁS (a növekedés nem mérhető). F4: a kész ok
az alap `hibaokok.tsv`-jéből is kész (a kész állapot a kapun át nem vonható vissza). A kapu a `DONTESEK.md` és a
`dontesek/uj/*.md` változásakor is fut (a kivétel döntése utólag nem törölhető csendben). A bootstrap-mentesség csak akkor
él, ha sem a merge-base, sem az `origin/main` nem hordozza a kaput (a régi ősű ág nem kapja meg). A bekötés: ha a
repóban hiányzik az `eszkozok/lap_hibaszam.py`, HIBA; a változáslista nélküli hívásnál a kapu maga számolja a diffet; a `futtat.py` által megadott, de fel nem oldható diff-alap vagy -fej BUKÁS (F3: a növekedés nem mérhető), a régi helyi `origin/main`-re csak a hívó alap nélküli (CLI) használata esik vissza. **A lapok származása:** a lapok mappájában a `FEJ` fájl (a generálás 40 jegyű commitja) kötelező: a `--meres` megáll, ha hiányzik vagy nem a mért fej; az `--elonezet-gyoker` ellenőrzés F2-vel bukik, ha a `FEJ` nem a táblabeli fej, és nem is annak olyan őse, amelytől a mért fejig nincs lapbemenet- vagy mérőváltozás (BOM-tűrő). A `FEJ` nem hamisításbiztos (a CI nem generál lapot; a hamisítás elleni védelem a `kesz` sha256-os újraszámolása a kapitány gépén és a KI18 független újragenerálása), de a régi lap új fejhez rendelését megnehezíti. **Elfogadott maradék:** a tábla és a találatlista együtt, kézzel is módosítható; ezt a CI nem zárja ki, a `kesz` újraszámolása és a KI18 igen (külső bírálat #1354, 1. lelet). **Teszt:** `eszkozok/teszt_lap_hibaszam.py` (T1–T9 és a független ellenőr M1–M9 mutációi). A tábla
`split('\t')`-bel olvasandó.

### 2.106 `lap_hibaszam_kivetelek.tsv` — az E56 kivételei a kiadandó lapon (F241-KI16.4, D53, 2026-12-21)

**Kézi** tábla, csak döntéssel. Egy sor azt mondja ki, hogy a nulla-mérce egyik lapján egy kész ok legfeljebb `db` találata
a kiadásban maradhat. A nulla-mérce két lapja (F241 D112): a két kiadandó lap, HAMART-001 és ISTENTISZT-001; a TEREMT-001 és az
ANTROP-001 mért, de nem mércelap (D113). A kivétel nem nulla: a szám a 2.105-ben változatlanul áll, a pár állapota
`KIVÉTEL`, nem `KÉSZ`; a kész állapot csak kivétel nélkül áll (a 0-s pár kivételsora F4). A többi mért
lapra kivétel nem áll: ott a szám nem nőhet (F3), kivétellel sem. A fájl fejléccel, üresen is áll (a hiánya F7). Az első
sorok `#` megjegyzések.

| Oszlop | Tartalom |
|---|---|
| `ok_id` | a 2.105 14 okának egyike |
| `lap` | a nulla-mérce két lapjának egyike: `HAMART-001` vagy `ISTENTISZT-001` |
| `db` | ennyi találatot takar (pozitív egész); ha a szám nagyobb, F4 |
| `dontes` | a kivételt jóváhagyó döntés: `DT<n>` vagy ágon `DT-F<n><betűk>`; ha nincs, `-` |
| `szerkeszto_idezet` | a szerkesztő szó szerinti mondata „…” idézőjelben; ha nincs, `-`. Gépileg csak az alak ellenőrizhető (a szó szerintiség nem): az idézőjelen belül legalább 15 nem szóköz jel és legalább 3 szó |
| `indok` | miért maradhat a hely a lapon (nem üres) |
| `osztaly` | csak `forras-egyedi` (2.93; különben F5) |
| `besorolta` | az osztályt adó független ellenőr (nem üres, nem `-`; különben F5) |
| `jeloles` | a jelölés szó szerinti szövege a lapon, amelyből az olvasó látja a kivételt; nem lehet maga a talált hibás szöveg; annyiszor áll a lapon, ahány találatot takar, a közös jelölésen a kivételek osztoznak (különben F9) |
| `proveniencia` | `manual` vagy `scope=… \| forras=… \| ts=…` |

**Kulcs:** (`ok_id`, `lap`). **Kapu:** E56, F5 a kivétel, amelynek DT-száma létezik, de a döntés sorában nem áll az
ok és a lap azonosítója (tárgyidegen döntés), vagy amelynek `dontes`-ében olyan DT-szám áll, amely sem a
`DONTESEK.md`, sem a `dontesek/uj/*.md` táblasorának első cellájában nincs (a fej commitjában), vagy amelynek nincs DT-száma,
és a `szerkeszto_idezet`-e sem érvényes; F7 a hibás fejléc, mezőszám, ok, lap, a nem pozitív `db`, az üres `indok`, a hibás
proveniencia, a kétszer álló kulcs, a nem `-` és nem csak DT-számokból álló `dontes` és a nem `-` és nem egyetlen
„…” idézetből álló `szerkeszto_idezet`. Az idézet gépi minimuma: legalább 15 nem szóköz jel és 3 legalább kétbetűs szó.
A hibás sor semmit nem takar.

**A `--ki18-kapu` (KI16-K; a szerkesztő, 2026-12-22: „Igen, add át”)** akkor zöld, ha a nulla-mérce két lapja mért, és a javítatlan
hibaszámuk 0, minden kivétel igazolt és a lapon jelölt (F9; lap nélkül nem igazolható), és mind a 14 ok számlálója `teljes`
hatókörű (F8). Ha az ok a teljes forráson nem 0, de a lapon igen, az ok `nyitott`, a lap ettől kiadható. **Mit nem mér:** a `hibaokok.tsv` többi oka
laponként nem mért, ezért a kapu nem ítél róluk.

### 2.107 `naplok/KU12_meres/task_kontextus.tsv` — a task-szintű mérési napló (F241-KU12.4, 2026-12-22)

**Gépi** napló (nem `adat/` tábla): csak a `python eszkozok/keret_meres.py --taskok` írja, kézzel nem szerkeszthető. Sessionenként
és alágensenként egy sor; az első sor `# GENERÁLT: …` megjegyzés a `het=` (a mért keret-hét kezdete) és `ts=` mezővel, utána a
fejléc. A `kontextus_becsles` (2.104) mért hivatkozásainak alapja.

| Oszlop | Tartalom |
|---|---|
| `szal` | a hozzárendelt szál, vagy `ISMERETLEN` |
| `azonosito` | a hozzárendelt lépés vagy task (pl. `KU11`, `KI16.5`), vagy `ISMERETLEN` |
| `session` | az átirat-azonosító; alágensnél `<session>/agent-<id>` |
| `tipus` | `session` vagy `alagens` |
| `szerep` | sessionnél a címből (pl. `Gazda`, `Mérő`), alágensnél az `agentType`; `-`, ha nincs |
| `modell` | a használt modellek, a hívások száma szerint csökkenően, vesszővel |
| `csucs` | a legnagyobb kontextus egy üzeneten (input + cache-írás + cache-olvasás, token) |
| `betajolas` | a kontextus az első szerkesztő eszközhívást (Edit, Write, MultiEdit, NotebookEdit) kiadó üzeneten; `-`, ha nincs |
| `osszes` | az összes tokenfajta összege |
| `alagens_jelentes` | a gazdába jutó alágens-jelentések tokenje (karakter / 4) |
| `ar_egyenertek` | a listaár-súlyozott érték (USD a listaáron) |
| `kezdet`, `veg` | az egység első és utolsó üzenetének ideje (UTC, `…Z`) |
| `hozzarendeles` | a hozzárendelés forrása: `cim`, `ag`, `prompt`, `orokolt` vagy `ismeretlen` |

**Hozzárendelés** (sorrendben: cím → ág → prompt → örökölt → ismeretlen): session: a cím `SZÁL TASK` mintája, majd az ág neve,
egyébként `ISMERETLEN`; alágens: a saját első promptjában álló létező, pontosabb task (`prompt`), majd a szülőtől örökölt cím
vagy ág (`orokolt`), majd a prompt létező lépése (`prompt`), egyébként `ISMERETLEN`. Csak létező kulcsra mutat
(`terv_taskok.tsv` `szal`+`task`, `terv_lepesek.tsv` `szal`+`lepes`); a hozzá nem rendelhető egység nem vész el. **Kulcs:**
`session`. **Író:** `eszkozok/keret_meres.py`; a `--osszevet <tsv>` a tárolt mérést ugyanazokra a sessionökre újraszámolja, és
eltérésnél listáz, 1-gyel lép ki. **Az alágens saját csúcsa nem becslési alap:** a `kontextus_becsles` csak a `session` sor
növekményéből (`csucs − betajolas`) dolgozik. **Teszt:** `eszkozok/tesztek/test_keret_meres.py`. A fájl `split('\t')`-bel olvasandó.

### 2.108 `terv_inditas.tsv` — a task indítási adatai (F241, 2026-12-25)

Kézi tábla (a szerkesztő, 2026-12-25: „Igen, mindet.”): a hátralévő taskok öt indítási adata. A kész-feltétel nem itt áll, hanem a
2.104 `termek` és `ellenorzo` oszlopában. A tábla hiánya nem hiba; `#` kezdetű sor megjegyzés.

| Oszlop | Tartalom |
|---|---|
| `szal`, `task` | a `terv_taskok.tsv` kulcsa |
| `bemenet` | miből dolgozik, **változattal**: commit-hash (7–40 hex, betű és számjegy is van benne), `fej:<ág>` (az ág neve betűvel vagy számmal kezdődik; az ág induláskori feje, az indító írja ki) vagy PR (`#1234`, nem nullával kezdődő) |
| `lepesek` | `1. … 2. …`: legalább két, 1-től hézag nélkül számozott lépés, lépésenként legalább két, legalább kétbetűs szó; a lépésjel a mező elején vagy `.`, `;`, `!`, `?`, `)` utáni szóköz mögött áll, és utána nem számjeggyel kezdődő szöveg jön; a mondaton belüli sorszám (`a 10. folt`) és a dátum (`2025. 12. 25.`) nem lépésjel |
| `hely_gb` | a task helyigénye GB-ban, nemnegatív egész |
| `keret_szazalek` | a task becsült heti keretigénye, 1–50 egész |
| `megallas` | mikor áll meg és kinek szól; legalább két, legalább kétbetűs szó |

**Kulcs:** (`szal`, `task`). Üres vagy `-` mező nincs; a sor pontosan hétoszlopos. **Kapu:** E45 (`e45_inditas`): hibás fejléc,
kettős vagy a task-táblában nem álló kulcs, eltérő oszlopszám és bármely hibás mező: HIBA; az alaphoz képest eltűnt sor (vagy az
egész tábla), miközben a task a mostani task-táblában `nyitott`: HIBA. **Futtató** (`eszkozok/terv_futtat.py`, ugyanaz a vizsgáló: `e45i_olvas`): ha egy szálnak van
sora, a hibátlan sor nélküli nyitott taskja nem indítható (`nem indítható: <task> (hiányos indítási adat: …)`; a `brief` 1-gyel lép ki),
az indítható task szerződése a `Bemenet:`, `Lépések:`, `Kész:`, `Hely:`, `Keret:`, `Megállás:` sorokat is kiírja; a sor nélküli szál
változatlan. `indulhat <szál> <task> --keret <mai heti %> [--ut] [--szabad-gb]`: a task a task-táblában `nyitott`, szabad hely ≥ `hely_gb` + 4 GB
és keret + `keret_szazalek` ≤ 98; a függéseket nem nézi. `eredmeny <mappa>`: a task termékét méri (`<mappa>/eredmeny.tsv`, fejléc
`tetel`, `allapot`, `ok`, `commit`; `allapot`: `atment` / `alap_bukas` / `bukott`); kilépés 0, ha van adatsor, nincs `bukott`,
minden `alap_bukas` sor `ok`-a nem üres és nem `-`, a `tetel` nem ismétlődik, és minden sor `commit`-ja ugyanaz a 40 hexes, a
repóban létező hash; különben 1, okonként egy sorral. **Teszt:** `eszkozok/teszt_terv_taskok.py`, `eszkozok/teszt_terv_futtat.py`.

### 2.109 `jelentespont_olvasat.tsv` — a saját jelentésolvasat (F205 M5, DT803, 2027-01-02)

Azt mondja meg, hogy egy versben egy szót **mi** melyik jelentésben olvasunk, és ez eltér-e a szótárétól. Kézi tábla;
sora csak `beépítve` döntésű `jelentespont` jelöltből lesz (2.4; 2. szabály). A szótár adatát nem írja felül: a
`bdb_vers_jelentes.tsv` (2.29) és a `thayer_vers_jelentes.tsv` (2.35) a szótár olvasata marad, a `bdb_jp_kezi.tsv`
(2.29.2) csak a szótár félreolvasását javítja. Ma adatsora nincs: az első az első új tanulmány jelöltjéről szóló
döntéssel jön. A lapgenerátor nem olvassa; a motívumcikkben az író mondja ki
(`sablonok/9_PaRDeS_motivum_forras_sablon.md` 4. pont).

| Oszlop | Kötelező | Tartalom |
|---|---|---|
| `strong` | ✔ | a szó Strong-száma (a jelölt `targy` mezője) |
| `igehely` | ✔ | `IGEHELY`, Károli-alak |
| `szotar` | | a szótár, amelyhez az olvasat mér (`BDB`, `Thayer`); üres, ha nincs szótári sor |
| `szotar_pont` | | a szótár jelentéspontja; üres, ha a szótár a versnél pontot nem ad |
| `olvasat` | ✔ | a mi olvasatunk, olvasói mondatban |
| `elter` | ✔ | `igen` \| `nem` \| `nem mérhető` (a szótár a versnél pontot nem ad) |
| `indoklas` | `igen`-nél ✔ | miért tér el |
| `proveniencia` | ✔ | a jelölt `forras_kereses` sora (`scope=manual \| forras=<tanulmány>#<igehely> \| ts=…`) |
| `modell` | ✔ | az olvasatot adó tényleges modell vagy személy |
| `datum` | ✔ | `DATUM` |

**Kulcs:** `strong` + `igehely` (motívumtól független: ha két motívum jelöltje ugyanarról a szóról szól, egy sor áll).
**Kapu:** `ellenoriz.py` 2/b.: a fejléc, a kulcs, a kötelező mezők, és hogy minden sor mögött `beépítve` jelölt áll.

### 2.NN `thayer_versszam_atvaltas.tsv` — a Thayer versszám-átváltásai (241 KI23.4, 2026-12-24)

**Generált** (`python naplok/BEOLVASZTAS/thayer/versszam_tabla.py`, `--ellenoriz`; kézzel nem szerkeszthető). A futásidejű
fogyasztók (a `vers_jelentes.py` és a lapgen) csak ezt a táblát olvassák, a `naplok/` alól semmit. Az első két sor
`# GENERÁLT: …` és `# forras: …`, a harmadik a fejléc. Olvasás `split('\t')`. Licenc: projekt_adat.

| Oszlop | Jelentés |
|---|---|
| `strong`, `sorszam` | a `thayer_vers_jelentes.tsv` kulcsa (2.35) |
| `szakasz` | a hivatkozást tartalmazó szakasz (`thayer_szakaszok.tsv` `sorszam`) |
| `fajta` | `szamozas` (csak a Károli-vers változik), `nincs_link` (a `karoli_vers` üres), `hamis_vers` (igazoltan hamis „:1” versszám), `hamis_filemon` (a Filemon-átkulcsolás téves eredménye); a két utóbbinál a `konyv`, `fejezet`, `vers` is javul |
| `thayer_szam` | a mai `konyv fejezet:vers` a táblában; a `vers_jelentes.py` eltérésnél megáll |
| `thayer_uj` | a javított szám (`hamis_vers`, `hamis_filemon`), különben üres |
| `karoli_vers` | a beírandó Károli-vers; `nincs_link`: üres |
| `cikk_alak` | a cikkben kiírandó alak („Zsolt 34:13 (Septuaginta-számozás: 33:13)”); a `hamis_*` sornál üres |
| `mondatresz_ma`, `mondatresz_uj` | a B minta 25 helye: a cikkben a teljes mondatrész cserélődik; a `mondatresz_ma` a `>` jel törlése előtti alak |
| `proveniencia` | `scope=<Strong>:<sorszám> \| forras=… \| ts=…` |

**Kulcs:** `strong` + `sorszam`. Nincs benne a `nyitott` és a `valtozatlan` sor. **Teszt:**
`eszkozok/thayer_jelolt/teszt_vers_jelentes.py`, `eszkozok/lapgen/tesztek/teszt_thayer_versszam.py`.

## 3. Integritási szabályok

Ezeket az `ellenoriz.py` (F4/commit-hook) kényszeríti ki. Amíg az nem készül el, kézi
ellenőrzés tárgyai.

1. **Hivatkozási épség.** `elofordulasok.id`, `kapcsolatok.id`, `jeloltek.id`, `auditok.id`
   → létező `motivumok.id`.
2. **Nincs közvetlen út.** Minden `elofordulasok` sorhoz tartozik `jeloltek` sor azonos
   kulccsal, `dontes=beépítve` értékkel.
3. **Proveniencia-kényszer.** `elofordulasok.proveniencia` nem lehet üres. Kötelező kulcsai
   `scope`, `forras`, `ts`; a `lekerdez.py` által írt további kulcsok (`strong`, `n`)
   megengedettek; az igazolás-jellegű kulcsok (`talalat`, `strong_vart`, l. 1.8) tiltottak
   (`F8_BRIEF.md` G9). Ha `manual`, a sor értelmezésként jelölendő a generált kimenetben.
   Ugyanez a szabály vonatkozik az `auditok.proveniencia` mezőre (N12).
4. **Horgony-kényszer.** `elofordulasok.gerinc_elem` nem lehet üres.
5. **Károli-triplet.** Ha `karoli_szo` ki van töltve, `azonositas_modja` és
   `megbizhatosag` is kötelező.
6. **Gate-kényszer** (4.6): `azonossag_tipusa`, `negativ_kriterium`, `folerendelt_fogalom`
   egyike sem lehet üres egy `publikálható` vagy `véglegesített` motívumnál.
7. **Ütközés- és részhalmaz-jelentés** (`gate.py`): mely motívumpárok osztoznak igehelyen;
   ha `B` igehely-halmaza ⊆ `A`, akkor **B nem önálló ID, hanem ↳ alpont**.
8. **Dataset-lefedettség** (motívumszintű, N12). Egy motívum nyomai: az `auditok` sorai és
   az `elofordulasok` proveniencia-mezői; a nyomot a `forras` `+` mentén bontott fájlnevei
   adják, pontos egyezéssel. Minden `mindig` datasethez tartozzon nyom. Kivételek, KÉZI
   jelentéssel: (a) a lekérdező nélküli datasetek (`ellenoriz.LEKERDEZO_NELKULI`, ma: BDB);
   (b) a 8 retroaktív, F3/N14-betöltésű motívum hiányzó datasetjei (`ellenoriz.RETROAKTIV_IDK`,
   zárt lista). A `felteteles` datasetek a 8/b alatt KÉZI.
9. **Egyirányúság** (DT28, 2026.10.05). Három réteg, minden fájl pontosan egyben:
   (a) kanonikus adat (`adat/*.tsv`); (b) kézi próza-forrás markerekkel
   (`motivumok/[ID].md`, a tanulmányok), amelyből a generátor kinyer; (c) generált kimenet
   (`lexikon/`), kézzel nem írható. A mozgás csak (b)→(a) kinyerés (a `jeloltek.tsv`-n át,
   `manual` provenienciával, döntéssel: 2. szabály) és (a)→(c) generálás. (a)→(b) visszaírás
   tilos. A régi, adatot prózában hordozó tanulmány migrációja szétválasztás: az adatrész
   (a)-ba, az értelmező rész (b)-be, a maradék (c) vagy archívum. Kézi ellenőrzés tárgya,
   amíg a #37 auditja és a #23 forrássablonja el nem készül.

### 3.10 Szintjelölés és kinyerés a kézi forrásból (#23 M1, D36, DT28)

*F23 M1/2, 2026.10.08. Tervezet: a forrássablonnal (`sablonok/9_PaRDeS_motivum_forras_sablon.md`)
együtt a #12 pilotja véglegesíti. A v0 `javaslat` jelölésű pontjairól a `DONTESEK.md`
DT84 tétele döntött (🟢, felhasználó, 2026-10-12; átvezetve 2026.10.17). A D35 szabálya (generált fájlba kézzel nem írunk) a 3/9-ben áll; ez
az alfejezet nem ismétli, hanem a (b)→(a) kinyeréssel egészíti ki.*

Ez az alfejezet a (b) réteg (`motivumok/[ID].md`) két gépi tulajdonságát írja le: a
**mélységi szintet**, amely szerint a nézetek válogatnak, és a **kinyerést**, amellyel a
forrás jelölőiből adat lesz. A dokumentum szerkezetét nem írja le: az a forrássablon
dolga, és ott is szakaszsorrend és jelölő, nem mezőhatár (F32 KONTEXTUS K1/2).

#### 3.10.1 Három szint

Zárt értékkészlet: `olvasoi` | `apparatus` | `belso` (D36).

| Szint | Mi tartozik ide | Melyik nézet mutatja |
|---|---|---|
| `olvasoi` | az összefüggő érvelés olvasónak szóló része (Kivonat, PaRDeS-rétegek, Alkalmazás) | mind |
| `apparatus` | tudományos apparátus: táblák, szótári háttér, minősítés, alátámasztás, nyitott kérdések | `apparatus` és `belso` mélységű nézet (a motívumcikk és a lexikonoldal ilyen) |
| `belso` | folyamat-nyom: `【NAPLO】`, P1–P7 levezetés, módszertani réteg-tábla, kapu-eredmény, proveniencia-sorok, archív blokk | csak a `belso` (szerkesztői) nézet |

A nézet mélysége kumulatív: az `apparatus` nézet az `olvasoi` blokkokat is mutatja, a
`belso` mindent. Kiadható nézet csak `olvasoi` vagy `apparatus` mélységű lehet; a
motívumcikk és a lexikonoldal **kiadható `apparatus` nézet (a DT-F86a szerint prémium)**,
a `belso` réteg belőlük is kimarad (DT84 (10)). A licenc szerinti szűrés nyitott: a #86
DT-F86c pontja (BY-SA-eredetű blokk zárt rétegben ne álljon) ma *javaslat*, nem döntés;
ez az alfejezet nem épít rá. A közös build-idejű szűrő: N-F23b.

#### 3.10.2 A jelölés blokkszintű, gépileg olvasható

- **Alapszint:** minden szakasz alapszintje a forrássablon 4. pontjának táblázatában áll;
  a forrásban ehhez jelölő nem kell. Ismeretlen (a táblázatban nem szereplő) szakasz
  szintje `belso` (zárt alapérték, l. 3.10.4).
- **Szakasz-felismerés** (DT202 (a), 2026-10-18): a szakasz a `##` címsor, és a címsor
  eleje azonosítja (`Kivonat`, `0.`–`7.`, `Proveniencia-sorok`); a `###` alcím a szakasz
  szintjét örökli, kivéve az 1. szakasz „P1–P7” alcímét (1.P, `belso`); az első `##`
  előtti rész `belso`. A részletes szabály és a P-lépés-figyelmeztetés: forrássablon 4. pont.
- **Eltérés:** jelölőpár, a meglévő `RÉS-KEZDET` / `GENERÁLT-KEZDET` mintájára, saját sorban:

  ```
  <!-- SZINT-KEZDET: belso -->
  …
  <!-- SZINT-VÉGE: belso -->
  ```

  Gépi alak: `^<!-- SZINT-(KEZDET|VÉGE): (olvasoi|apparatus|belso) -->$`.
- **Szabályok:** a pár kezdő és záró értéke azonos; a pár nem nyúlhat át `##` címsoron;
  egymásba ágyazni csak mélyebb szint felé lehet (`olvasoi` szakaszon belül `apparatus`
  vagy `belso`, `apparatus`-on belül `belso`); sekélyebb szintre váltani nem lehet
  (egy `belso` szakaszból nem emelhető ki `olvasoi` blokk). Párosítatlan vagy ellentmondó
  jelölő generátor-hiba, nem csendes kihagyás.
- Az `ADAT-NÉZET` jelölő a saját `SZINT:` mezőjében adja a generált blokk szintjét
  (a #64 mintája, `motivumok/TEREMT-002.md`).

A jelölőpár alakja és a hatókör-szabály eldöntve (DT84 (1)): a hatókör így gépileg
ellenőrizhető. A #64 ideiglenes alakja (`<!-- SZINT: x -->` a következő jelölőig) írás
közben kezelhető volt, de a hatóköre nem volt kimondva
(`naplok/TEREMT002_PROZA_PROBA_meres.md` 3. szakasz, 2. tanulság); nem használható.

#### 3.10.3 A `【NAPLO】` mindig `belso`

A `【NAPLO: …】` blokk szintje mindig `belso`, attól függetlenül, milyen szintű szakaszban
vagy jelölőpárban áll; külön jelölő nem kell hozzá (DT66 (a) 1. kivétel: kézi, de nem az
érvelés része). Kinyerés belőle nincs (az `adat` alternatíva elvetve, DT66 (a) 1.).

Mivel mindig `belso`, a `【NAPLO】` csak folyamat-nyomot hordozhat (dátum, ki/mikor, forrás
elérhetősége). Az állítás megbízhatóságát érintő módszertani figyelmeztetés nem
`【NAPLO】`, hanem apparátus-szöveg (Minősítés, Módszertan vagy Nyitott kérdések). Az
örökölt lapok `【NAPLO】`-jait a #11 szétválasztása egyenként ítéli meg, és az
apparátusba emelt figyelmeztetés a leképezési táblában külön, indokolt sort kap
(DT84 (10) (ii); `naplok/MOTIVUM_FORRAS_pilot_terv.md` 8. szakasz).

#### 3.10.4 Engedélyezőlista és build-kihagyás (D36)

- **Engedélyezőlista:** a kiadható nézet csak azt veszi fel, ami a forrássablon
  szakaszlistáján szerepel, aktív (forrássablon 3. pont), és szintje legfeljebb a nézet
  mélysége. Ami nincs a listán (ismeretlen szakasz, ismeretlen jelölő), az kimarad —
  zárt alapérték, nem nyitott.
- **Build-kihagyás, nem elrejtés:** a `belso` blokk a kiadható nézet felépítésekor **nem
  kerül a kimenetbe**. Nem HTML-megjegyzésbe, nem `<details>` alá, nem CSS-sel rejtve: a
  kiadható fájlban a szövege nem létezik. Ugyanígy kimarad minden csak-forrásbeli jelölő
  (`SZINT-*`, `INAKTÍV`, `JELÖLT`, `ADAT-HIV`, `ADAT-ÉRTÉK`, `FORRÁSRÉTEG`).
- Gépi ellenőrzés: CI E29 (`naplok/MOTIVUM_FORRAS_ci_terv.md`).

#### 3.10.5 Kinyerés jelölőnként — (b) → (a)

A 3/9 egyirányúsági szabályára épül: a kinyerés a forrásból **csak jelölt-sort** ír a
`jeloltek.tsv`-be, `manual` provenienciával; a jelölt-sorról ember dönt (3/2), és **a
generátor a forrásba nem ír**. Más táblába a kinyerés közvetlenül nem ír.

| Jelölő (forrássablon 6. pont) | Tábla | Kulcs | Mit ír | Proveniencia | Ütközés (a kulcs már létezik) |
|---|---|---|---|---|---|
| `<!-- JELÖLT: [igehely] \| gerinc: [gerinc_elem] \| [indoklás] -->` | `jeloltek.tsv` (2.4) | `id` + `igehely` | `dontes=nyitva`, `indoklas` = a jelölő indoklása, `dontes_ref` = `gerinc: [gerinc_elem]` (DT202 (d): a gerinc megmarad az előléptetéshez; F123.INDOKLAS óta a belső nyom mezőjében), `datum` = a kinyerés napja | a `forras_kereses` mezőben: `scope=manual \| forras=motivumok/[ID].md#[szakasz] \| ts=[DATUM]` (1.5); a `[szakasz]` a `##` címsor szövege | nem ír; a kinyerési jelentés jelzi, hogy a jelölt már minősítve van |
| proveniencia-lábjegyzet (bármely `scope`) | — (hivatkozás) | — | semmit: a lábjegyzet a próza állításának forrás-hivatkozása; az audit-sort a 2.9 szerint a lekérdezést futtató fő szál rögzíti, nem a kinyerés | — | — |
| `ADAT-HIV`, `ADAT-ÉRTÉK` | — (ellenőrző) | a jelölőben megadott: `ADAT-HIV` — `mező=érték; …` a tábla teljes kulcsával (a 2. szakasz „Kulcs:” sorai), pontosan egy egyező sor; `ADAT-ÉRTÉK` — zárt készlet: `count([szűrő])`, `count_distinct([mező]; [szűrő])`, a szűrő ugyanilyen `mező=érték; …` alakú, az érték egész szám, karakterre egyezik (DT202 (b), (c); forrássablon 6. pont) | semmit; hiány vagy eltérés a kinyerési jelentésbe, a futás megáll | — | — |
| szerkezeti jelölők (`FORRÁSRÉTEG`, `SZINT-*`, `【NAPLO】`, `INAKTÍV`, `RÉS-*`, `ADAT-NÉZET`) | — | — | semmit | — | — |

**A tanulmány mint forrás** (F205, DT803; `eszkozok/tanulmany_kinyer.py`, a blokk alakja: `sablonok/2_PaRDeS_bovitett_sablon.md`
4/b.). Minden sor `dontes=nyitva`, a `forras_kereses` `scope=manual | forras=[tanulmány]#[igehely] | ts=[DATUM]`; létező
kulcsnál nem ír, a jelentés jelzi. `új` vagy `—` motívumú blokkból és `üres` pontból sor nem lesz.

| A blokk pontja | `jelolt_tipus` | `targy` |
|---|---|---|
| funkció + negatív próba (együtt egy sor) | `elofordulas`; a próba értéke és a gerinc-elem a `dontes_ref`-ben | üres |
| jelentéspont | `jelentespont` | a Strong-szám |
| vita | `vita` | a vita címe |
| visszhang | `visszhang` | `hagyomany:tanu` |
| versszámozás, ÚSZ | `versszam` | üres |
| versszámozás, ÓSZ | sor csak akkor, ha a blokk a `Karoli_versmegfeleltetes.tsv`-től eltér (`versszam`); különben csak összevetés | üres |

- **Előléptetés:** a jelölt-sorból az `elofordulasok.tsv` sora csak döntéssel
  (`dontes=beépítve`) lesz (3/2); a sor `proveniencia` mezője a jelölt `forras_kereses`
  proveniencia-sora (`scope=manual`), az `igazolas` mezője az 1.8 szerint. A `manual`
  sor a generált kimenetben értelmezésként jelölendő (3/3).
- **Audit-út a lábjegyzetből nincs** (DT84 (2)): a `scope≠manual` lábjegyzet csak
  hivatkozás; a lekérdezés nyomát a futtató fő szál már rögzítette (2.9), a lábjegyzet
  ennek másolata, nem új adat. A 3/9 és a 2.9 változatlan.
- **Kinyerési jelentés:** a kinyerés futásának kimenete (generált, (c) réteg): a felvett
  jelölt-sorok, az ütközések, az `ADAT-HIV` hiányai és az `ADAT-ÉRTÉK`
  eltérései. Táblát nem ír felül; eltérésnél a futás megáll (minta:
  `eszkozok/igazolas_migracio.py`, `CLAUDE.md` „TSV-olvasás”).

#### 3.10.6 Ami nincs

- **(a) → (b) út nincs.** A generátor a forrásba nem ír; az adatból semmi nem kerül
  vissza a prózába. Generált jelölő (`GENERÁLT-KEZDET`, `GENERÁLT-VÉGE`, `GENERÁLT:`,
  `ÜRES-BLOKK`, `ÜRES-NYELV`) a forrásban tilos; ha megjelenik, visszaírás-gyanú.
- **Közvetlen út nincs.** Kinyerő jelölő soha nem ír közvetlenül `elofordulasok.tsv`,
  `kapcsolatok.tsv`, `lexikon_hivatkozasok.tsv` vagy `lxx_dontesek.tsv` sort.

#### 3.10.7 Séma-kérdések — eldöntve (DT66 (a) megjegyzése; DT84 (3), (8))

A DT66 (a) a Minősítés, az Alátámasztás és a 7. Módszertan `adat`-besorolását fogadta el,
azzal a megjegyzéssel, hogy új oszlopot kérhet. A DT84 döntése:

1. **Alátámasztás → `kapcsolatok.tsv`, új `indoklas` oszlop** (DT84 (8) a). A mai sémában
   a soronkénti funkció-/bizonyosság-indoklásnak nincs oszlopa (2.3: `funkcio` van,
   indoklás nincs). Az oszlop felvétele (a 2.3 bővítése és a tábla) nem ennek a tervnek
   a része (a #23 adattáblát nem ír); hogy melyik lépés és mikor végzi, arról a
   `DONTESEK.md` DT183 tétele dönt. *Átvezetve (#11 S1, DT183 a):* a 2.3 `indoklas`
   mezője és a tábla fejléce felvéve, a meglévő sorokon üres értékkel.
2. **Minősítés → `jeloltek.tsv`, a „független megerősítés” generált** (DT84 (8) a): az
   „új találat” és a „nem releváns” a `dontes` (`beépítve` / `nyitva` / `elutasítva`) és
   az `indoklas` mezőbe képezhető, a kereszthivatkozás forrás-verse a `forras_kereses`
   mezőbe (`TSK [igehely]`). A már beépített igehelyre szóló megerősítés a
   minősítés-nézetben generálódik (a TSK-találat és a beépített sor metszete);
   séma-bővítés nincs.
3. **Módszertan-tábla és kapu-eredmény → archívum** (DT84 (8) a): a `lepes` értékkészlete
   (`A5` | `B2` | `B3` | `B4`) változatlan; a régi retroaktív rétegtáblák és a Q-kapu
   kézi eredménye a #11-ben archívumba kerül, a nézet a meglévő audit-sorokból
   generálódik. Új `lepes` érték és új tábla nincs.
4. **Nem igehely-kulcsú adat a prózában** (szótári idézet, LXX-megfelelő; DT84 (3) a): a
   `jeloltek.tsv` kulcsa igehely, ezért jelölt-sor nem írható (`naplok/F78_meres.md`
   12. szakasz 2. pont). Az út az `ADAT-HIV` ellenőrző jelölő és a kinyerési jelentés
   (3.10.5); a hiányzó sort döntéssel, `forras=manual` provenienciával a meglévő adatút
   írja. Új jelölt-tábla nincs; a kérdés a #9 adatosítás tapasztalata után nyitható újra.
   *Viszony a 3/9-hez:* ez az út nem kinyerés a 3/9 értelmében, ezért nem kivétel alóla.
   Az `ADAT-HIV` ellenőrző jelölő (3.10.5 táblázat): a generátor belőle semmit nem ír, csak
   a sor hiányát jelenti. A hiányzó sort nem a forrásból kinyert szöveg tölti, hanem a
   meglévő adatút a saját döntésével. A 3/9 „csak a `jeloltek.tsv`-n át” szabálya a
   forrásból kinyert sorra szól; ilyen sor itt nem keletkezik.

### 3.11 Gépi kapuk — szabálylista (F184 D3)

A gépi kapuk (olvasói kapu, `ellenoriz.py`, CI) azonosítói és rövid leírása, a kódból generálva. A szabály szövege a
kanonikus helyén áll (`CLAUDE.md`, „Ezt olvasd”); ez a lista az azonosítót, a súlyosságot és egy rövid leírást ad.

<!-- GENERÁLT-KEZDET: szabalyok.py --kapulista -->
*Generált blokk, kézzel ne szerkeszd: `python eszkozok/ellenorzes/szabalyok.py --kapulista --ir`; őre a CI E37. Forrás: az `eszkozok/olvasoi_kapu.py` `KAPUK` és `VISSZHANG_ALSZABALYOK` táblája, az `eszkozok/ellenoriz.py` szabálycímei, az `eszkozok/ellenorzes/szabalyok.py` `SZINT`, `SZINT_EMELES`, `SZABALY_LEIRAS` és `KULSO_SZABALYOK` táblája. A szabály szövege a kanonikus helyén áll (CLAUDE.md, „Ezt olvasd”); ez a lista az azonosítókat és egy rövid leírást ad.*

**Olvasói kapu** (`eszkozok/olvasoi_kapu.py`; a Feed 9. kapuja)

| Azonosító | Súlyosság | Mit mér |
|---|---|---|
| `BELSO` | BUKÁS | belső jelölés az olvasói szövegben (DT/N/F-tétel, #nnn, P1–P7, ELLENOR_, orkesztrátor, gerinc, .tsv, manual, belső fájl; a csupasz Strong-szám, ahol mellette ott a héber/görög szó és a kiejtése — a jelölt alak (hivatkozás + felső index, DT602) és a táblázat „Strong” oszlopa nem hiba; a „(kézi)” / „(generált)” szerzőségi jelölés a lap bármely látható sorában, a Tartalomjegyzékben is, DT603) |
| `MOTIVUM_ID` | FIGYELMEZTETÉS | más motívum azonosítója link nélkül |
| `ONREF` | FIGYELMEZTETÉS | önreferáló „a lap” fordulat az új szerkezetű lap látható szövegében (a lap az oldal önmagára utalva: helyette a valódi alany, a motívum, a vizsgálat, a keresés vagy a szócikk); kivétel a Kolofon és a más motívum lapjára utaló fordulat (a felhasználó v8-átnézése, 4.) |
| `PONT` | BUKÁS | „N. pont” hivatkozás: nem létező szakaszra vagy rossz névvel BUKÁS, egyébként FIGYELMEZTETÉS |
| `ANGOL` | BUKÁS | angol maradék és munkazsargon a szólistából |
| `ANGOL_SOR` | FIGYELMEZTETÉS | ≥3 angol funkciószó egy sorban (a forrás- és licencblokkon, a Kolofonon és a 12. Irodalom szakaszán kívül: ott a források címe és a licenc előírt szövege eredeti nyelvű, D20 (1)) |
| `IDEZOJEL` | BUKÁS | egyenes " a magyar szövegben |
| `ATIRAS` | BUKÁS | ugyanaz a héber/görög szó két kiejtéssel |
| `ATIRAS_VALT` | FIGYELMEZTETÉS | a lapon álló kiejtés ékezet-eltérő változata dőlt/zárójeles helyen |
| `KONYV` | BUKÁS | könyvrövidítés nem a `Konyv_normalizalo_tabla.tsv` alakjával |
| `BDB_JEL` | BUKÁS | torzult jel a szövegben (^, ®, °, a BDB átírási betűkészletének ¹ µ £ ¥ ‰ ƒ ‡ ¢ jele, rafe, latin betű héber szóhoz tapadva, ,,) |
| `ZAROJEL` | BUKÁS | nyitva maradt zárójel (a 2. Szótári háttérben BUKÁS, máshol FIGYELMEZTETÉS) |
| `FUNKCIO_URES` | BUKÁS | az 1. tábla „Funkció” oszlopában üres cella |
| `IDEZET` | BUKÁS | az 1/a jegyzet idézete nem a fölötte álló Károli-vers szövege, és nincs „saját fordítás” jelölés |
| `KIVONAT_SZAM` | FIGYELMEZTETÉS | a Kivonat hely-darabszáma eltér a tábla összesítőjétől (a versszám nem helyszám: a versre szóló darabszámot a kapu nem veti össze) |
| `KOLOFON` | BUKÁS | hiányzó Kiadás / Változásjegyzék / Próza modellje, üres törzsadat-mező |
| `HIANYJEL` | FIGYELMEZTETÉS | belső hiányjelzés az olvasói cellában („(nincs …)”) |
| `SZINT_ALATT` | FIGYELMEZTETÉS | üres vagy az arany laphoz mérve szint alatti blokk |
| `KH_MASOLT` | FIGYELMEZTETÉS | a Károli-KH lista más vers listájának teljes vagy részleges másolata (`karoli_kh_epseg.py`; javítás: N-F156a); az új szerkezetű lapon BUKÁS (lap-javit HAMART-001, lektor 15.) |
| `LABJEGYZET` | BUKÁS | definíció nélküli lábjegyzet (átvett: `ellenoriz.lap_labjegyzet_hianyok`, ha a main-en van) |
| `PROZA_1A` | BUKÁS | az 1/a igehely alatt nincs kerek próza vagy „Funkció:” sor (átvett: `proza_1a.meres`) |
| `CELLA_ISMETLES` | BUKÁS | egy táblacellában ugyanaz a hivatkozott elem („… [ⓘ](…)”) többször áll (F123.HAMART3) |
| `VISSZHANG` | BUKÁS | a visszhang-blokk szabályai (a 9. Hatástörténet ószövetségi táblája, korábban 4.11; F178.5, DT645, DT646): a `VISSZHANG_ALSZABALYOK` V1–V7 |
| `NAVE_ANGOL` | BUKÁS | a Nave-blokkban angol témanév az olvasói szövegben (nem `title`-ben), vagy bárhol nyers HTML-karakterkód (`&#8221`) (F123.HAMART3 javítókör) |
| `MUNKASZO` | BUKÁS | munkaszó vagy munkajelölő az olvasói szövegben (a `MUNKASZAVAK` lista: „próba”, „javaslat”, „ellenőrzendő”, „függőben”, „nincs bekötve”, „kutatói jelölés”, „azonosításra vár”, „D-minta”, „Q3-fegyelem”, „study”, „audit”, „token”, „↳ Alpont:”, „független keresés”, „mért pontosság”); az új szerkezetű lapon BUKÁS (a /kiadas jelölő-kapuja is), a régin FIGYELMEZTETÉS (F182: F22, H4, F24, F35) |
| `HELYORZO` | BUKÁS | nyers helyőrző a lapon („<KANONIKUS_FORRAS_URL>”, „[HELYŐRZŐ…]”, „<DOI>”, üres „DOI: .”); csak az új szerkezetű lapon (a felhasználó döntései, 2026-11-11: a szerző, a lexikon címe és a kanonikus cím a generátor beállításából, hiányuk olvasói mondattal) |
| `SZAKASZ_HIV` | BUKÁS | a lap „N. szakasz” / „N. (Név)” hivatkozása nem létező szakaszra vagy más nevű szakaszra mutat (a BDB és a szócikk saját szakaszai nem); csak az új szerkezetű lapon (F182: F22 (b)) |
| `NYERS_JEL` | BUKÁS | nyers mezőnév vagy belső jel az olvasói szövegben, a lábjegyzetben is („proveniencia:”, „igazolas:”, `jelentes_szam`, „sorszám N”, „napló: …”, „(4/b. rész)”, `halo=`, `blokk=`, „lanc ±1”, „csalad H…”, „indoklás (nyers)”, „szónézet: /szo/…”, tW-azonosító `kt/…`, `other/…`, `karoli_szo`, a címszó belső számlálója `_226`); csak az új szerkezetű lapon (F182: A08, A11, A17, KH-lábjegyzet) |
| `MI_HANG` | BUKÁS | „mi”-hangú (első személyű többes számú) igealak az olvasói szövegben, a Károli-idézeten és a „…” idézeten kívül („átnéztük”, „vizsgáltunk”, „döntöttünk”); csak az új szerkezetű lapon (F182: A07, B07, K12) |
| `NEVELO` | BUKÁS | „a” névelő magánhangzóval kezdődő szó előtt („a adamá”, „A arar”), az idézeten kívül; csak az új szerkezetű lapon (F182: A06, F4 (c), K48) |
| `MEGHATAROZAS` | BUKÁS | a lap elején „A motívum.” bekezdés üres, a címet ismétli vagy csak az azonosság típusát mondja, vagy a Kolofonban nincs „Meghatározás” sor; csak az új szerkezetű lapon (lap-javit HAMART-001) |
| `LISTA_NEVELO` | BUKÁS | lista- vagy táblaelem kisbetűs „a”/„az” névelővel kezdődik („a BDB-szótár (közkincs)”): a név és a leíró elem névelő nélkül áll, a névelőt csak a folyó szöveg teszi elé; csak az új szerkezetű lapon (lap-javit HAMART-001, orkesztrátori tétel) |
| `KOV_ISM` | BUKÁS | ugyanaz a „Következtetés:” mondat legalább háromszor egy szakaszban (a V6 kiterjesztése minden pontra); csak az új szerkezetű lapon (F182: A14, A16, F12, K10) |
| `INDOKLAS` | BUKÁS | a döntés indoklásában (a „**elutasítva**”, „**beépítve**”, „**nyitva**” cella) héber vagy görög írás zárójeles kiejtés nélkül, más sorra hivatkozás („… sorának folytatása”) vagy munkajavaslat („érdemes lehet külön vizsgálatra”); csak az új szerkezetű lapon (F182 javítókör: A05, A06, B08, K47, K48) |
| `MINTA` | BUKÁS | olvasói minta-ellenőrzés a látható szövegen (az orkesztrátor 2026-11-13-i szkriptje, F194): címke-ismétlés a táblacellában („Címke: Címke …”), a cellát ismétlő jegyzet, forrásnév zárójelben a mondat közepén (a „Forrás:” sor és az Irodalom kivételével), belső név vagy tört írásjel („x_y”, „:,”, „,;”, DT/N/F-tétel; a link célja és a BDB saját „,;” jele nem), szakszó (fölérendelt fogalom, invokáló szerkezet, gerinc, token, kutatói hozzárendelés, Szövegigazolás nélkül, proveniencia, jelölt); csak az új szerkezetű lapon |
| `BDB_OLVASOI` | BUKÁS | a 4.2 BDB- és Thayer-kártyájának olvasói rétegében (a szótári apparátus előtt) feloldatlan rövidítés, belső címke vagy nyers sorszám (a szócikk sorszáma is), a szócikk feje mint jelentéspont, kétszer álló vers a motívum helyei között, a Thayer-kártyán nyers görög alak; csak az új szerkezetű lapon (F104, F187) |

**A VISSZHANG alszabályai** (a szabályok: `sablonok/6_PaRDeS_lexikon_oldal_sablon.md`, „A 4.11 visszhang-blokk szabályai”)

| Azonosító | Mit mér |
|---|---|
| `V1` | angol maradék a blokkban (BDB-fordulat, angol glossza, „fordításra vár”) |
| `V2` | nem rokon nyelvi sor a BDB-háttérben (újhéber, targumi arámi, Sirák) |
| `V3` | „nincs rokon nyelvi adat”, holott a BDB-szócikk nem azonosítható (bdb_szócikk=0): a kettő nem vonható össze |
| `V4` | „ugyanaz a szó”, holott a cellában két lemma áll (helyesen: „ugyanaz a szócsalád”) |
| `V5` | kiemelt (félkövér) következtetés alapvonal nélkül: kiemelt csak a láncon kívüli alapvonallal (a LXX sávja szerint), két héber lánc-szó egyesítése is csak így; a Targumnál és a Vulgatánál nem (DT645, pontosítva) |
| `V6` | ugyanaz a tagmondat (a számok és a fordítók neve nélkül) legalább háromszor a táblán |
| `V7` | az alapvonal-mondat nem a sávja (≥ 80% / 40–80% / < 40%) szerinti, a zárójeles versszám nevezőként áll, vagy a három szám nem egyezik |

**Az `eszkozok/ellenoriz.py` szabályai** (a CI-ben: E1)

| Sorszám | Cím |
|---|---|
| 1 | Hivatkozási épség |
| 2 | Nincs közvetlen út |
| 2/b | Motívumközi jelölt és kapcsolat (DT277) |
| 3 | Proveniencia-kényszer |
| 4 | Horgony-kényszer |
| 5 | Károli-triplet |
| 6 | Gate-kényszer (4.6) |
| 7 | Ütközés-/részhalmaz-jelentés (gate.py) |
| 8 | Dataset-lefedettség (gépi) |
| 8/b | Feltételes datasetek |
| 8/c | Kézi dataset-lefedettség |
| 9 | 'teljes'/'részlet' jelentes_szam korlatok (SEMA 2.2.2) |
| 10 | LEXV2_2 tablak (forditas_ubs -- RETIRED S1.1, lxx_dontesek) |
| 11 | Rés-forrás egyezés (tanulmány/adat ≡ tábla + tanulmány) |
| 12 | `lap` forrású rés-sorok száma |
| 13 | Fordítási gyorsítótár (kulcs egyediség, forras_hash, lefedés; elavult / lapon kívüli: jelentés) |
| 14 | Kiejtés és terminológia (JELENTÉS) |
| 15 | kapcsolatok.tsv fejléc (SEMA 2.3) |
| 16 | elofordulasok.tsv fejléc (SEMA 2.2) |
| 17 | szotar_szakasz_cimke.tsv (SEMA 2.40) |
| 18 | Gerinc-Strong szakaszcímkéje (F148, SEMA 2.40) |
| 19 | Kötelező szótári mezők (F148, SEMA 2.2.2) |
| 20 | `jelentes_hu`: a szóról szól (F148, N62) |
| 21 | Generált lap tisztasága (F148) |
| 22 | Kiejtés nélküli héber/görög szó (F125) |
| 23 | Próza-lefedettség (F125) |
| 24 | Lábjegyzet-definíció a generált lapon |
| 25 | Az 1/a igehelyenkénti prózája (arany lap) |
| 26 | A BDB-szakaszfordítás táblája naprakész (bdb_szakasz_hu.tsv) |
| 27 | A BDB-gerinc szócikkenként (F123.BDBGER) |
| 28 | Nincs „egyéb” az 1/b. blokkban (F123.EGYEB) |
| 29 | A jelölt indoklása belső jel nélkül (F123.INDOKLAS) |
| 30 | lap_javitasok.tsv (SEMA 2.49) |
| 31 | Adat nélküli szerkezeti blokk az olvasói lapon |
| 32 | Olvasói kapu a kiadott lapokon (SEMA 2.46) |
| 33 | Az összesítő jelöltsor versszáma géppel olvasható (F123.TUD1B) |
| 35 | Közlemény-hivatkozások a lapon (F168) |
| 36 | Egy vers nem előfordulás és csoportos kizárás egyszerre (F123.HAMART3) |
| 37 | Beépített sor nem esik a lap saját csoportos kizárási okába (F123.HAMART3) |
| 38 | Strukturális vagy fogalmi motívumnál a beépítés nem „csak e szó miatt” (F123.HAMART3) |
| 39 | Határ-frissesség: a modelles rész a mai beépített sorokon készült (F178.1) |
| 40 | A HAMART-001 regressziós kapui minden lapon (F178.3) |
| 41 | „Felhasználó” / „orkesztrátor” a közleményben (F178.6) |
| 42 | A lapon szereplő Strong érvényes fordítása a lapon is áll (F182, F31) |
| 43 | A szótári szöveg hivatkozása létező Károli-versre mutat (F182, F32) |
| 44 | A Macula LXX-párok görög Strongja: minden eltérés ítélve, a nyers forrás csak a segéden át (F240 L1) |
| 45 | Nyelvtani szó nem LXX-megfelelő: az alakszám a nyelvtani listán (F240 L2) |
| 46 | Az LXX_OS homográf- és tulajdonnév-címkéi a plafon alatt; a Macula kisbetűs szava nem tulajdonnév (F240 L6; az LXX_OS homográf-tétele) |
| 47 | Nincs kettőzött könyvszó a BDB-hivatkozás előtt, angolul és magyarul (F240 L3) |
| 48 | A BDB vers → jelentés táblában nincs beragadt kurzor (F240 L5, a tehóm „örvény · 5” esete) |
| 49 | A BDB-hivatkozás előtt nem áll más könyv szava, angolul és magyarul (F240.L7) |
| 50 | A BDB kiesett rokon nyelvi szavának helye jelölt, árva írásjel nincs, angolul és magyarul (F240.L8) |
| 51 | Az új besoroló minden vizsgált jelöltsoron, a régivel egyezően (DT1028, F241r) |
| 52 | Jelöletlen hamis BDB-szakaszhatár (K1, F241-KI23.21) |
| 53 | Üres magyar BDB-cella csak névvel és okkal (K2, F241-KI23.21) |

**CI-szabályok** (`.github/workflows/ellenorzes.yml`)

| Azonosító | Szint | Mit mér | Forrás |
|---|---|---|---|
| E1 | HIBA | az `eszkozok/ellenoriz.py` futása (a SEMA 3. szakaszának szabályai és a lapkapuk; a CI-ben mindig fut) | `eszkozok/ellenoriz.py` |
| E2 | HIBA | „ellenőrizve” jelölés csak proveniencia-sorral egy szakaszban | `eszkozok/ellenorzes/szabalyok.py` |
| E3 | HIBA | a proveniencia-mező nem üres; lekérdezés nélkül `manual`, nem „ellenőrizve” | `eszkozok/ellenorzes/szabalyok.py` |
| E4 | HIBA | friss teljes keresés (`auditok.tsv`): naplófájl és minden jelölt döntése | `eszkozok/ellenorzes/szabalyok.py` |
| E5 | HIBA | tartalomvesztés-őr (git diff): törölt címsor vagy 30-nál több törölt sor csak `TORLES-SZANDEKOS:` jelöléssel | `eszkozok/ellenorzes/szabalyok.py` |
| E6 | HIBA | tematikus study: „0. Forrás-összegyűjtés” szakasz és az élő sablon oszlopszáma | `eszkozok/ellenorzes/szabalyok.py` |
| E7 | HIBA | a `bekerült` döntés igehelye a study táblázatában áll, nem csak a prózában | `eszkozok/ellenorzes/szabalyok.py` |
| E8 | HIBA | igehely-formátum | `eszkozok/ellenorzes/szabalyok.py` |
| E9 | HIBA | angol „sense” szó a study- és lexikonszövegben | `eszkozok/ellenorzes/szabalyok.py` |
| E10 | HIBA | a „spirit” / „spiritual” tiltott magyarítása (helyesen: szellem, szellemi) | `eszkozok/ellenorzes/szabalyok.py` |
| E11 | HIBA | Cremer/NIDNTTE/NIDOTTE tiltás (TWOT-szám kivétel) | `eszkozok/ellenorzes/szabalyok.py` |
| E12 | FIGYELMEZTETES | proveniencia a prózában | `eszkozok/ellenorzes/szabalyok.py` |
| E13 | FIGYELMEZTETES; HIBA a tanulmányfájlon (`_bovitett.md` / `_tanulmany.md` utótag, a `naplok/`, `sablonok/`, `lexikon/`, `motivumlog/`, `motivumok/`, `tematikus_lezart/`, `melyelemzesek/` alatt nem; `E13_TANULMANY_SZINT`) | héber/görög szó kiejtés nélkül | `eszkozok/ellenorzes/szabalyok.py` |
| E14 | FIGYELMEZTETES | a tematikus sablon 1. pontjának „Jelentés-szöveg” oszlopa angol | `eszkozok/ellenorzes/szabalyok.py` |
| E15 | FIGYELMEZTETES | SzPA-idézet 25 szónál hosszabb | `eszkozok/ellenorzes/szabalyok.py` |
| E16 | HIBA | a PR az ellenőrzést magát módosítja (ellenőrző-önmódosítás) | `eszkozok/ellenorzes/szabalyok.py` |
| E18 | HIBA | a brief-fejlécek érvényessége; a `FELADATOK.md` generált blokkját a PR nem módosítja | `eszkozok/feladatok.py ellenoriz` |
| E19 | HIBA | szótári hivatkozás fordítás nélkül | `eszkozok/ellenorzes/szabalyok.py` |
| E20 | HIBA | tanulmány: minden kötelező szakasz megvan | `eszkozok/ellenorzes/szabalyok.py` |
| E25 | FIGYELMEZTETES; HIBA a hibás `adat/dontes_hatas.tsv`-soron (nem létező `dontes_forras`-fájl vagy -azonosító, `erintett_fajl`, hibás regex vagy dátum: E25 (c)) | döntés átvezetése (`adat/dontes_hatas.tsv`) | `eszkozok/ellenorzes/szabalyok.py` |
| E26 | HIBA | végleges DT/N szám az ágon | `eszkozok/ellenorzes/szabalyok.py` |
| E27 | HIBA | a PR által törölt vagy átnevezett fájl hivatkozásként megmaradt-e | `eszkozok/ellenorzes/szabalyok.py` |
| E28 | HIBA | a generált nézet egyezik az adat- és forrásrétegből újragenerálttal (F217: a PR-ban és a main nem gépi commitjában az eltérés JELENTES, a gépi commit futásában HIBA; a generálás hibája, a helyben-út eltérése és a kiadott lap új kiadás nélküli változása mindig HIBA) | `eszkozok/ellenorzes/szabalyok.py` |
| E29 | HIBA | a kiadható kimenetben nulla `belso` jelölés és nulla `【NAPLO` | `eszkozok/ellenorzes/szabalyok.py` |
| E30 | FIGYELMEZTETES | ékezet nélkül írt magyar szó a PR commit-üzeneteiben | `eszkozok/ellenorzes/szabalyok.py` |
| E31 | HIBA | a `forras_tanulmany` létező, repóbeli fájlra mutat | `eszkozok/ellenorzes/szabalyok.py` |
| E32 | HIBA | kiosztott helyőrző egy kimeneti string-literálban | `eszkozok/ellenorzes/szabalyok.py` |
| E33 | FIGYELMEZTETES | az új vagy módosított tanulmányfájl bekerül a tanulmány-regiszterbe | `eszkozok/ellenorzes/szabalyok.py` |
| E34 | FIGYELMEZTETES; HIBA a kiadott motívumon (az `adat/kiadasok.tsv`-ben sora van) | a `kapcsolodas` idézőjeles részlete a Károli-vers szövege, vagy „saját fordítás” jelölésű | `eszkozok/ellenorzes/szabalyok.py` |
| E35 | HIBA | a commitolt `nyilt_mag/` naprakész (F217: a PR-ban JELENTES, a gépi commit futásában HIBA) | `eszkozok/ellenorzes/szabalyok.py` |
| E36 | HIBA | hivatkozás-kapu: a folyamat-dokumentumok szakasz- és szabályhivatkozása létező célra mutat, a SEMA szakaszszámai egyediek | `eszkozok/ellenorzes/szabalyok.py` |
| E37 | HIBA | az `adat/SEMA.md` 3.11 kapulista-blokkja egyezik a kódból generálttal | `eszkozok/ellenorzes/szabalyok.py` |
| E38 | HIBA | állítás–adat kapu: a lap számai és „nincs” mondatai a saját adatukhoz mérve, minden nem befagyasztott lapon (`--minden --szigoru`) | `eszkozok/ellenorzes/allitas_adat.py` |
| E39 | HIBA | követelménylista-kapu: a kész lap gépi követelményei; a gátló szintű hiány HIBA, a figyelmeztetés jelentés (`--szigoru`, a kapuemelési döntés) | `eszkozok/ellenorzes/kovetelmeny_kapu.py` |
| E40 | HIBA | a nyers `Karoli_kereszthivatkozasok.tsv`-t csak a KH-modulok nyitják meg; minden más fogyasztó a `karoli_kh_szuro` hozzáférési pontját hívja (a Károli-KH döntés) | `eszkozok/ellenorzes/szabalyok.py` |
| E41 | HIBA | próza-állítás kapu: a kézi forrás versre hivatkozó állításainak gépi ítélete (ELTÉR-sor) HIBA az új formájú forrásokon; a régi formájú forrás kimarad, és ezt a kimenet kimondja (`--kapu`) | `eszkozok/proza_allitas.py` |
| E42 | HIBA | a generált nézetek jegyzéke (`adat/generalt_nezetek.tsv`): oszlopok és értékek, a G- és B-hivatkozások épsége, az `utana` körmentessége, futtatható parancs; a kivezetett E28-listában nincs adatsor | `eszkozok/ellenorzes/szabalyok.py` |
| E43 | HIBA | az U3 előfeltétele: a nem kiadott motívum kézi forrásának prózai rését (`RÉS-KEZDET`…`RÉS-VÉGE`) a diff csak akkor érinti, ha a motívumnak mindkét visszhang-táblában van ellenőrzött sora (C-vh; a kiadott motívum kivétel, DT940) | `eszkozok/ellenorzes/szabalyok.py` |
| E44 | HIBA | a kapuk módjának kapcsolótáblája (`adat/kapu_modok.tsv`) és az `IRANY.md` `kapcsoló: <név> (<mód>)` jelölője egyezik: a jelölt kapcsolónak a táblában kell állnia ugyanazzal a móddal, és minden táblasornak legyen jelölője | `eszkozok/ellenorzes/szabalyok.py` |
| E45 | HIBA | a futó szálak terv- és záró-lista-lépései (`adat/terv_lepesek.tsv`) nem tűnhetnek el: a mainhez képest törölt lépés, hivatkozás nélküli `kesz`/`elvetve`, DT-hivatkozás nélküli `elvetve` és lezárt (`allapot: lezarva`) brief szálának `nyitott` lépése HIBA; feladatgráf (D40): a `fugg` nem létező, önmagára mutató vagy körös, `kesz` sor nem `kesz`, `nyitott` sor `elvetve` előfeltétellel; az alaphoz képest új sor üres `kesz_merce`/`szerep` mezővel; érvénytelen `szerep`: HIBA; az `adat/terv_bemenetek.tsv` (F249): a (szal, lepes) nincs a lépés-táblában, a bemenet nem repón belüli létező útvonal, vagy a nem `kesz`/`elvetve` lépés bemenet-sora a mainhez képest eltűnt vagy üres: HIBA; az `adat/terv_taskok.tsv` (KU11): hibás fejléc, task-alak vagy lépés, kettős kulcs, hibás `modell_effort`, üres `indok`, üres vagy nem `python` ellenőrző, hibás alakú, 300k fölötti, a mért növekménynél kisebb vagy nem mért alapra hivatkozó `kontextus_becsles`, `-` nyitott, nem `kulso:` soron, ismeretlen `gep_eroforras`, hibás írható út, önmagára, nem létezőre mutató vagy körös `fugg`, és két `nyitott` task átfedő írható útja függésgráfbeli sorrend nélkül: HIBA; az `adat/terv_inditas.tsv` indítási tábla: hibás fejléc, kettős vagy nem létező (szal, task), üres vagy `-` mező, nem „1. … 2. …” számozású `lepesek`, hibás `hely_gb` vagy `keret_szazalek`, változat nélküli `bemenet`, két szónál rövidebb lépés vagy `megallas`, nem hétoszlopos sor, és az alaphoz képest eltűnt indítási sor `nyitott` task mellett: HIBA | `eszkozok/ellenorzes/szabalyok.py` |
| E46 | HIBA | a lapgenerátor gépi modultérképe (`eszkozok/lapgen/TERKEP.md`, F250) egyezik a `python eszkozok/lapgen_terkep.py` kimenetével: a hiányzó vagy elavult térkép HIBA, az üzenet a javító parancsot adja (`--ir`) | `eszkozok/ellenorzes/szabalyok.py` |
| E47 | HIBA | a küszöb-tábla (`adat/lap_kuszob.tsv`) egyezik az `eszkozok/kuszob.py` mai adatból számolt értékével: minden lexikonlapos motívumnak van sora (fő előfordulás, elérte-e a ⭐ 3+ küszöböt, proveniencia); az eltérés HIBA, az üzenet kimondja: küszöb alatti motívumért nem készül munka | `eszkozok/ellenorzes/szabalyok.py` |
| E48 | HIBA | a diffben érintett átadó (`naplok/*atado*`, kis- és nagybetűvel) nem utalhat korábbi átadóra munkautasításként (másik átadó fájlneve, „a 6. átadó”, „az előző átadó”): az átadó önálló; a jelentésre és a döntésfájlra hivatkozni szabad (F264) | `eszkozok/ellenorzes/szabalyok.py` |
| E49 | HIBA | folt-kapu: a leltározott javítótábla vagy kódbeli javítószótár új sora (új kulcsa) csak okhoz kötve (`adat/javitosor_ok.tsv`) mehet be, az ok (`adat/hibaokok.tsv`) kitöltött számlálóval, `utana` értékkel és provenienciával; `egyedi` oknál a számláló `elotte` értéke legfeljebb a kötött sorok száma. Hatály: a kapu merge-e utáni új sorok; a számlálót csak a `python eszkozok/folt_kapu.py --futtat` futtatja (F294). KI16-K: a `kesz`/`egyedi` ok számlálója `teljes` hatókörű; a meglévő sor javító mezőjének módosítása is kötésköteles; a `kesz` ok maradéka 0; a leltár befagyasztva: új `*_javitas*` / `*_kezi*` tábla, új kódbeli javítószótár és a `forras_javit.py` KEZI-listáinak új sora HIBA; a két kivételtábla új sora csak igazolt `forras-egyedi`, `teljes` hatókörű okhoz (a régi besorolatlan sor JELZÉS); a hibajavító diff jelentésének első sora „Hibajavítás (ok): N; folt (kézi sor/kivétel): M”, a „0 találat” csak `teljes` hatókörrel | `eszkozok/ellenorzes/szabalyok.py` |
| E50 | HIBA | szerkesztői-idézet-őr: a védett szabályfájlokból (`CLAUDE.md`, `IRANY.md`, `MUNKAMENET.md`, `CSAPDAK.md`, `DONTESEK.md`, `naplok/F*_IRANYITAS.md`, a briefek) a szerkesztőhöz kötött „…” idézet nem esik ki és nem változik; csak akkor szabad, ha szó szerint, teljes egészében megmarad másik fájlban, és a régi hely hivatkozik rá (F295) | `eszkozok/ellenorzes/szabalyok.py` |
| E51 | HIBA | számláló-pontossági kapu: a fej-állapot minden okára (`adat/hibaokok.tsv`) van mérés (`adat/szamlalo_meresek.tsv`), a mérés találatszáma és tárolt hányadosai egyeznek, a pontosság és a teljesség a küszöb (0,8, n>=10) alatt HIBA (az `elfogadva` mezőben a mért értékhez kötött, döntésre hivatkozó elfogadott pontosság: JELZÉS; rossz alak, hiányzó DT vagy eltérő érték HIBA, a változott elfogadás friss mérést kíván); a nyitott ok `teljes` hatókörű 0-s számlálóval és 0 név szerint nyitott tétellel (a találatszám utana+nyitott; `lap` / `lista` hatókörnél JELZÉS), a kész ok >0 vagy ismert helyét ma is mutató számlálóval HIBA, a kész ok 0/0 teljessége nem értelmezett (jelzés); a mérő TSV `[BEFAGYASZTOTT]` előtagú sora nem számít (lapjának a `adat/lap_befagyasztas.tsv`-ben kell állnia); a `nyitott` egész vagy `-` (a mért érték már tartalmazza a név szerint nyitottat: találatszám = utana); a diffben a hatályos ok mérő TSV-je friss. Mód: `adat/kapu_modok.tsv` `szamlalo_pontossag` (F241-K54) | `eszkozok/ellenorzes/szabalyok.py` |
| E52 | HIBA | a B19 regresszió engedélytáblája (`naplok/F218_elteres_engedely.tsv`) az újraalapozás után okhoz kötött: a fejléc a régi vagy pontosan az új séma (`id fajl szakasz ok_id kotes regi uj elvart_db dontes_ref proveniencia`); az újban a `kotes` `minta` vagy `ok` (a `sor` megszűnt), az `ok_id` az `adat/hibaokok.tsv`-ben áll, az `elvart_db` nemnegatív egész, a `dontes_ref` nem üres, a proveniencia alakja érvényes (SEMA 2.99; F241-K57) | `eszkozok/ellenorzes/szabalyok.py` |
| E53 | HIBA | szabálymaradék-kapu (D44): az új vagy változott döntésfájl (`dontesek/uj/*.md`) `Régi alak: „…”` sorában bejelentett régi szöveg a PR utáni `CLAUDE.md`, `MUNKAMENET.md`, `IRANY.md`, `.claude/commands/*.md` állapotban sehol nem áll (kivétel csak a „…” idézeten belüli előfordulás: történeti idézet); bejelentés nélkül, de szabályfájlból törölt sorral FIGYELMEZTETÉS | `eszkozok/ellenorzes/szabalyok.py` |
| E54 | HIBA | vitatott-forrás lenyomat-kapu (D44): az `adat/vitatott_forrasok.tsv` az `origin/main`-hez képest új, vagy `osszefoglalo`/`ellenorzes` mezőjében változott sorának, ha az `ellenorzes` nem üres, az `ellenorzes` mezője `[összefoglaló-lenyomat: <8 hex>]` jelölést hordoz, amely az `osszefoglalo` UTF-8 SHA-256-jának első 8 jegye (`eszkozok/vitatott_lenyomat.py`); a változatlan régi sor mentes (SEMA 2.58) | `eszkozok/ellenorzes/szabalyok.py` |
| E55 | HIBA | MiniMax-jelölés kapu (F241-NEGY-KAPU): a MiniMax-feladatnak jelölt PR-ban (`minimax` címke vagy a leírás első sora `MiniMax-feladat`) a kódot (`eszkozok/**/*.py`, tesztfájlokon kívül) vagy adatsort (`adat/**/*.tsv`, `konkordancia/**/*.tsv`) érintő commit üzenete `Co-Authored-By: MiniMax-M4` sort hordoz; a Claude-commit csak a mérce fájljain (tesztek, `naplok/**/*.tsv`) lehet | `eszkozok/ellenorzes/szabalyok.py` |
| E56 | HIBA | lapszintű hibaszám kapu (F241-KI16.4, D53): ha a diff lapbemenetet (tág: `eszkozok/lapgen/`, a lapkód és importjai, `motivumok/`, `konkordancia/`, az `adat/lapgen_bemenetek.tsv` aktív útjai, a lapkód említette `adat/` fájl), mérőt (`eszkozok/ki16_szamlalo/`, `naplok/KI16_meres/` adatfájljai) vagy a kapu fájljait (a két tábla, `adat/hibaokok.tsv`, `lapmeres/`) érinti, HIBA: F1 a mért fej óta lapbemenet vagy mérő változott, vagy nincs mérés, pedig lap változhatott (a KI16.5 előtt: „a KI16.5 alapmérés hiányzik”; kijárat: `--meres` a saját fejre); F2 a szám nem a gép írta találatlistáé; F3 bármely (ok, lap) száma nőtt a `futtat.py` diff-alapjához képest (ha a mérő az alap óta változott, az alap lapjain az új mérővel újramért számhoz: `lapmeres/alap_*.tsv` és gép írta `_lista.tsv`-je, `lap_hibaszam.py --alap-ujramer`; hiányzó vagy hibás újramérés: HIBA); F4 kész ok a nulla-mérce két lapján (HAMART-001, ISTENTISZT-001) találattal, kivétel nélkül; F5 a kivétel DT-száma nincs a döntések közt, vagy sem DT-száma, sem érvényes szerkesztői idézete nincs, vagy nem igazolt `forras-egyedi`; F6 mérő és lapbemenet egy PR-ban; F7 hibás séma (`adat/lap_hibaszam.tsv`, `adat/lap_hibaszam_kivetelek.tsv`, SEMA 2.105–2.106); F9 a kivétel nincs a lapon jelölve; csak a `--ki18-kapu`: F8 nem `teljes` hatókörű a számláló | `eszkozok/ellenorzes/szabalyok.py` |
<!-- GENERÁLT-VÉGE: szabalyok.py --kapulista -->

---

## 4. Amit ez a séma nem old meg

- **A `TAHOT_kivonat.tsv` lefedettsége és kulcsolása — mért állapot (F85, 2026.10.09).**
  A korábban itt és a `NYITOTT_FELADATOK.md`-ben rögzített hiány-tételek (1Móz 32, Zsolt 88/89/140/142, Jóel 3; később a Jób 40:1–5 és a Jób 41)
  **megszűntek / elavultak**: az F2 tételes felmérése (`eszkozok/tahot_lefedettseg_ellenoriz.py`) a hat fejezetet teljesnek találta; a Jób 40:1–5 nem hiányzott
  (TAHOT-kulcsa 39:34–38), a Jób 41-et az F84 (332 sor) pótolta. Az F85.6 óta az `Igehely` kulcs versszinten a **Károli-vers**, amelynek a héber szövegét a sor hordozza
  (337 vers, 6 330 sor átkulcsolva; a fejezethatár- és fejezeten belüli eltolások megszűntek): minden TAHOT-kulcs létező Károli-vers, és minden ÓSZ-Károli-versnek van
  TAHOT-sora (teljes ÓSZ-os versszintű kulcs-összevetés: `naplok/F85_kulcsosszevetes.md`; továbbá `naplok/F85_jelentes.md`, `naplok/F85_igazolas.md`). Fennmarad: ahol a Károli két TAHOT-verset egy versbe vont (9 hely), mindkét vers a közös
  Károli-kulcson áll (a vershatár az `f22/versosszevonas.tsv`-ben), és a fájlsorrend nem Károli-sorrend. **A `scope` proveniencia-értéke ettől függetlenül `TAHOT-teljes` marad,
  nem `OT-full`** — ez a kivonat egészére vonatkozó, nem a kánon teljességét állító címke, és az `eszkozok/lekerdez.py` minden parancsa ezt írja ki;
  az `OT-full` címke kiadása a DT90 döntése (az F85 mérése ezt érdemben eldönthetővé teszi, de nem dönti el).
- **A `kapcsolatok.tipus` és a pilot-TSV „Típus" oszlopának névütközése** (l. 2.3).
- **Az SDBH lefedettsége** (l. 2.6) — kb. 90%; gyakori szavak is hiányoznak (pl. H1961, H5414, H6440), ezért a `domen` üres eredménye nem negatív lelet.
- **A `keretszo` lista teljessége.** 34 tétel, gyakoriság alapján válogatva. Nem állítjuk,
  hogy teljes; bővítése az F3 betöltés tapasztalatai alapján várható.
