# KI23.3 száraz próba — mérés (2026-12-23)

**A mai számok (2026-12-25, harmadik kör):** LSJ-csere 252, kiürítés 646, névvel nyitott 114; az alábbi 255, 652 és 80 + 24 korábbi állapot. Részletek: `A_SZAL_JAVITAS.md`, első szakasz.

`proveniencia: scope=a négy javítóréteg a mai fán (bf3ead404) | forras=naplok/BEOLVASZTAS/tobbi/szaraz_proba.py | ts=2026-12-23`

Parancs: `python naplok/BEOLVASZTAS/tobbi/szaraz_proba.py mind --perseus <mappa>`; a teljes körű `--ellenoriz`
mind a 14 listán 0 eltérést adott. Adat nem változott, a beolvasztó csak `--ir` nélkül futott.

**Eltérés a várttól:** az LXX `nincs_strong` token **22**, nem 23. A többi várt szám kijött (292 / 1024, 35 → 234, 436 / 0, 23 979).

## 1. LSJ

- Perseus: 27/27 XML, SHA-256 egyezik; 111 895 `main` szócikk.
- Tábla 1024 = 268 `perseus_csere` + 24 `perseus_szulo` + 732 `nincs_szocikk`. Csere-lista 292; homográf: 285 sor egy, 7 sor két szócikk.
- Reprodukálás (`J.keszit`): szöveg bájtra **292/292**, döntés **1024/1024**, eltérő cella 0.
- Régi alak próbája: **208 `hibas`** (a cella egésze modul-sablon: 172 Strong-mondat, 27 név-helyőrző, 9 „no Definition found”),
  **84 nyitott** `nem_eldontheto`: 6 A5 (a sablon mellett LSJ-szöveg), 50 B, 28 V.
- Beolvasztó próbamódban: 292 elutasítva, `tanu_ismeretlen=292` (`PERSEUS_XML`); `elavult` és szerkezeti hiba nincs. A régi alak
  kapuja külön hívva: 208 átmegy, 84 `regi_proba_nem_hibas`.
- `nincs_szocikk`: 732 sor `nyitott` (a törlésre nincs döntés).

### A Perseus mint tanú az ép anyagon

Ép sor 4498; a pontos kulcs talál 4398 (+1 csonka), csak laza kulcs talál 69, nincs találat 30. Az ítélet szabálya a szkript
docstringjében. „ugyanaz” = teljes + csonkolt modul + hosszabb modul; a többlet-homográf egyikbe sem számít.

| küszöb | teljes | ugyanaz | csonkolt | hosszabb | többlet-homográf | más szócikk | kétes |
|---|---|---|---|---|---|---|---|
| 0,90 | 4189/4398 (95,2%) | 4322/4398 (98,3%) | 38 | 95 | 43 | 19 | 14 |
| 0,95 | 4124/4398 (93,8%) | 4312/4398 (98,0%) | 54 | 134 | 43 | 19 | 24 |
| 0,99 | 3904/4398 (88,8%) | 4262/4398 (96,9%) | 63 | 295 | 40 | 19 | 77 |

A hibás és kétes sorok név szerint: `lsj_meres.tsv` (`itelet_*` = `mas_szocikk`, `ketes`, `tobblet_homograf`). Az ép anyagban
8 sor maga is Strong-mondat (nincs a javítótáblában, a nevezőben benne van: G0848, G1894, G2112, G2509, G3378, G4971, G5023,
G5530; 4 teljes, 1 más szócikk, 1 kétes/csonkolt, 2 találat nélkül).

### Az írandó sorok fajtáin (teljes / ugyanaz, küszöb 0,90 · 0,95 · 0,99)

| fajta | írandó | nevező | teljes | ugyanaz |
|---|---|---|---|---|
| `gepi_lemma_egyezes` | 181 | 4398 | 4189 · 4124 · 3904 | 4322 · 4312 · 4262 |
| `kezi_lemma_valtozat` (laza kulcs, kézi jóváhagyás nélkül) | 33 | 69 | 61 · 59 · 53 | 68 · 67 · 67 |
| `dontes_pontos` | 54 | — | nem mérhető | nem mérhető |
| `dontes_szulo` | 24 | — | nem mérhető | nem mérhető |
| ige | 156 | 1662 | 1603 · 1585 · 1506 | 1646 · 1643 · 1630 |
| főnév | 58 | 1723 | 1652 · 1620 · 1521 | 1697 · 1690 · 1666 |
| melléknév | 40 | 678 | 650 · 638 · 604 | 668 · 668 · 656 |
| határozó | 22 | 113 | 100 · 100 · 96 | 109 · 109 · 108 |
| tulajdonnév | 10 | 61 | 60 · 59 · 59 | 60 · 60 · 60 |
| egyéb | 6 | 161 | 124 · 122 · 118 | 142 · 142 · 142 |

`dontes_*`: kézi döntés, gépi megfelelője nincs. Az 54 `dontes_pontos` sorból 36-nál a gépi módszer ugyanazt a szócikk-halmazt adná.

### Ellentmondó tanú (a 292 sor, pontos kulcs)

| forrás | egyezik | eltér | nincs adat |
|---|---|---|---|
| Strong_szotar | 219 | 73 | 0 |
| TBESG | 220 | 72 | 0 |
| Macula_gorog | 165 | 124 | 3 |

Legalább egy forrással eltér: 136 Strong. Név szerint: `lsj_ellentmondas.tsv` (269 sor, `laza_egyezes` oszloppal).

## 2. LXX

35 szabály, **234 token**, az `xml_id` az összes Maculában egyedi.

| állapot | token |
|---|---|
| `irhato` (két család, a régi alak nem áll elő) | **20** (mind πρωι G5459 → G4404) |
| `egytanus` | 103 |
| `tanu_nelkul` | 50 |
| `nem_eldontheto` (a régi Strong ugyanazon az alakon máshol előáll) | 39 |
| `nincs_strong` (üres `uj`) | 22 (21 `hibas`, 1 `nem_eldontheto` próbával) |
| `valos_hely` | 0 |

- Tanúcsalád a 212 Strongos tokenen: `lxx+stepbible` 20, csak `stepbible` 70, csak `lxx` 41, egy sem 81. Más tanút nem kerestem.
- **Az `lxx` tanú korlátja:** az `LXX_versszintu_parok.tsv` az `LXX_OS`-ből generált (`eszkozok/lxx_versszintu_import.py:66`), a
  javítótábla is az `LXX_OS`-re támaszkodik; a tábla csak 26 héber Strong sorait tartja, és a 61 egyezésből **egy sem a token héber
  Strongjához** tartozik (versszintű együttállás). A 20 `irhato` sor második tanúja ez.
- Beolvasztó próbamódban: a 20 sor 20/20 átmegy (kód 0). Mind a 234: 20 átmegy, 214 elutasítva (`egytanus` 111, `tanu_nelkul` 103).
- **Híd:** nyers 3301 → javított 3298 sor; módosul 13, új 7, eltűnik 10. A beolvasztó a **17** új/eltűnő sort nem tudja (csak cellát
  cserél). A különbség mind a 234 javítással számolt; a darabszámra nincs tanúalak.
- **Fogyasztók a segéd nélkül** (`lxx_fogyasztok.tsv`): `eszkozok/f08/f08_bemenet.py:40,65`, `eszkozok/macula_chi_xi_felmeres.py:181,218`,
  `eszkozok/lxx_bridge_egyezes.py:22` (híd), `eszkozok/olvaso_pilot/felmeres.py:527` (híd), `naplok/plusz_felmeres_2026-12-06/plusz_meres.py:149`.
- **Károli–Strong:** `Karoli_Strong_*`: nem (a `karoli_strong/`, `karoli_modern/`, `f3_4_*`, `merge_karoli_szofaj.py` 76 fájljából 0
  nevezi meg a Maculát). F08: igen (`f08_bemenet.py:65`, naplót ír). fj2: a TSV-t nem olvassa (a forrás-XML-t, `fj2/macula.py:148`).
- A `Macula_heber_*` generált (`eszkozok/f17/macula_futtat.py`): újrafuttatása a beírt cserét felülírná.

## 3. Versmegfeleltetés

- 436 javítósor: **`azonos` 436**, `naplo_irta` 0, `elter` 0. A napló 925 verse és a javítótábla diszjunkt.
- Üres javítótáblával: `naplo_or(javitas={})` **átmegy** (925); a `javit()` adatsorai bájtra azonosak, egy `#` jegyzetsor eltűnik.
- **De ekkor a 436 sort a napló-őr nem védi:** próba a tábla másolatán (1Kir 22:43 sora törölve): a mai javítótáblával `HalmazOrHiba`,
  üres javítótáblával átmegy. A KK4-láncot (`naplok/KAROLI_KK4_tabla_veglegesit.py:67–70`) nem futtattam.
- Rendezendő helyek (`versmegf_helyek.tsv`, 59 sor, 16 fájl), a főbbek: `eszkozok/versmegf_javitas.py:120` (`betolt`), `:174`
  (`naplo_or`), `:195` és `:241` (`javit`); KK4 `:67–70`; `teszt_versmegf_javitas.py:176–178` (436-ot vár), `:334–343`;
  `folt_kapu.py:110`; `tanulmany_kinyer.py:74, 302–308` (szintén olvassa a javítótáblát); `adat/SEMA.md:3094`.
  A `konkordancia/README.md:78` ma is 372 sort mond.

## 4. Károli-kereszthivatkozás

- A mai fogyasztói halmaz (`egyedi` + `elfogad`): **23 979**.
- Ha a 32 407 soros HunKar-tábla volna a megerősített adat: marad 21 327; kiesik 11 080 (`kiesik` 11 034, `jelolt` 42,
  kettőzött 4); bejön (`MEK`) 2 652. A `Karoli_KH_javitott.tsv` 35 200 soros.
- Tanúk a 23 979 soron: HunKar+MEK (két tanú) **21 315**; csak MEK **2 652**; csak HunKar **12**.
- A bejövő MEK-sorok közül 530-nak a könyvneve (13 könyv) eltér a tábla alakjától (`Mt`/`Mát`, `ApCsel`/`Csel`, `Ézs`/`Ésa`).
- A beolvasztó sort nem szúr be és nem töröl: ez a változás cellacserével nem írható le.

## 5. Az LSJ vak mintája és a régi alak próbája (a gazda, 2026-12-23)

`proveniencia: scope=274 tétel, 548 ítélet (mag 2303) | forras=lsj_vak_minta.py; három független Opus-ítélő (claude-opus-5-6), kötegenként egy, manual | ts=2026-12-23`

Az ítélő csak a szót és két kivonatot (szócikkenként 420 karakter) látott, eredet nélkül. Tételesen: `lsj_vak_itelet.tsv`.

| módszer | írandó | mintában | az új jó | a D62 feltételei |
|---|---|---|---|---|
| `gepi_lemma_egyezes` | 181 | 60 | 60/60 | teljesülnek |
| `kezi_lemma_valtozat` | 33 | 33 (mind) | 33/33 | a minta 50 alatti, mert több sor nincs |
| `dontes_pontos` | 54 | 54 (mind) | 52/54 (96,3%) | 98% alatt; a két hibás: G1390, G1650 (idegen homográf is benne van) |
| `dontes_szulo` | 24 | 24 (mind) | 24/24 (22 alapszó, 2 saját szócikk: G0211, G2436) | a minta 50 alatti; gépi arány nem mérhető |

- **Csali:** 92-ből 92-t „más szó”-nak ítéltek.
- **Teljes ép anyag:** gépi egyezés 0,95-ön 4312/4398 (98,0%), 0,99-en 4262/4398 (96,9%). A 86 eltérő sort a vak ítélő nézte: 38-ban a Perseus jó, 48-ban
  nem; így 4350/4398 (98,9%). A 4312 egyező sort ember vagy modell nem nézte, ott két külön kulcsolás egyezése a bizonyíték.
- **A hiba oka a többes szócikk:** ahol a kulcs egyetlen szócikket ad, 4271/4274 (99,9%) a jó; szófajonként legalább 99,8%. A több szócikkes
  124 sorból 45 hibás. A 181 gépi írandó sor mind egy szócikkes; két szócikkes 7 sor van, mind `dontes_pontos`.
- **G0211, G2436:** a jelzés szerint nincs önálló szócikkük, a vak ítélő szerint a szöveg a saját szócikkük; a jelzés ellenőrizendő.
  **Ellenőrizve (2026-12-24, ELLENOR_A 10.):** a cella saját szövege és a TBESG egyezik a jelzéssel. G0211 = ἀλάβαστρον (TBESG: „colloq. and κοινή for ἀλάβαστος”; a szócikkben „neut. ἀλάβαστρον”); G2436 = ἵλεως (TBESG: „Att. for ἵλαος”; a szócikkben „Att. and later ἵλεως”). Az alapszó szócikke tárgyalja az alakot; a két sor marad. `scope=konkordancia/TBESG.txt 310. és 2593. sor, lsj_csere_irhato.tsv G0211 és G2436 | forras=manual | ts=2026-12-24`

**A régi alak (84 nem sablonos cella; `lsj_regi_alak.tsv`):** 51 hibás (más szó vagy idegen szócikk), 11 kevert (a jó szöveg mellett idegen szócikk vagy Strong-mondat),
**13 azonos az új szöveggel**, 4 kérdéses (G2102, G3305, G3555, G4556), 5 nem volt a mintában (A5: G0858, G1174, G2655, G3660, G4517). *Helyesbítés: az első mérés
19 azonosat írt; G2016, G2865, G3122, G3491, G3778, G4245 a teljes szövegük szerint kevert.*

**Ellentmondó lemma-tanú, 13 sor, kézi ítéletig nyitott** (a Macula vagy a Strong-szótár más szót vagy más tövet ad; a szétválasztás a gazdáé, manual): G0471, G0925, G1452,
G2082, G2277, G3391, G4275, G4668, G2046, G2442, G4483, G4833, G5315. Ahol csak az igenem, a nyelvtani nem vagy az írásmód tér el (πορεύω / πορεύομαι, πανδοκεύς /
πανδοχεύς), ott ugyanaz a szó áll: nem ellentmondás.

**Az 1024 sor állapota (`lsj_zaras.tsv`), a szerkesztő két döntése után (2026-12-23: „Igen, elég”; „Igen, törölhető”):**

| állapot | sor |
|---|---|
| `irhato` (`lsj_csere_irhato.tsv`) | 255: 168 gépi, 32 `kezi`, 37 `dontes_pontos`, 18 `dontes_szulo` |
| `nem_hiba` | 13 (közte 4 szülőszócikk: G0089, G0149, G0209, G3644; a jelzésmondatuk nem kerül az adatba) |
| `uritheto` (`lsj_potszoveg_csere.tsv`) | 652 |
| `nyitott` a 292-ből | 24: 13 ellentmondó lemma, 5 A5, 4 kérdéses régi alak, G1390, G1650 |
| `nyitott` a 732-ből | 80: 72 A5, 2 B1, 2 V, és 4 a 656-ból |

A 656 régi szövegéből 4 nem puszta helykitöltő: G4555 (jelentés: „sardine”), G0095, G0147, G0274 („see …” utaló, kettőnél határozói alakkal).

## 6. LXX: mit változtatna az LXX_OS mint tanú

`proveniencia: scope=234 token, azonos Károli-vers és azonos alak | forras=lxx_os_tanu.py | ts=2026-12-23`

- Az `LXX_OS` nincs a tanújegyzékben. Ha volna: a πρωι 90 tokenjéből 89-nek volna két családja (LXX_OS + TAGNT) a mai 20 helyett.
- 83 sor így is egytanús: μόσχους 42 és az ἄγω 40 alakja az Újszövetségben nem fordul elő, egy πρωι az LXX_OS-ben nincs meg. Az ἀγόμεναι (1) tanú nélkül marad.
- 39 sor kézi ítéletet kér: a régi Strong ugyanazon az ékezet nélküli alakon máshol valódi, de más szó (Βόες = Boáz, Mt 1:5; Φόρου, ApCsel 28:15;
  ζητήσεις főnév, 1Tim 6:4; ἀνοίξει, Ef 6:19; Ἀπολλύων, Jel 9:11).
- 22 token helyes szavának nincs Strong-száma: ott az új cella üres volna.

**Vak minta (`lxx_vak_itelet.tsv`):** az 50 írható tokenből 50-nél az új szó jó, a régi hibás; a közéjük kevert 30 más tokenből 30-nál is. Az utóbbiak így is egytanúsak vagy
kézi ítéletre várnak, nyitva maradnak. Beadandó: `lxx_csere_irhato.tsv`, 89 sor; az LXX_OS tanúsora (család: `lxx`) még nincs a `tanuk.tsv`-ben.

## 7. Külön kóddal ellenőrizve

A KH számai (23 979; 21 327 / 11 080 / 2652), a versmegfeleltetés 436/436 egyezése, és az `lsj_csere.tsv` (292) és az `lxx_csere.tsv` (234) minden
kulcsa, régi értéke és hash-e a mai táblákkal: eltérés 0. A független Opus-kör a beírási PR-é, még nem futott.

## 8. Száraz futás a #1450 kapujával (2026-12-23)

`proveniencia: scope=lsj_csere_irhato.tsv (255) és mind a 292 sor | forras=beolvaszt.py, a #1450 feje (82cb975c0) és ez az ág egyesítve, külön munkafában, --ir nélkül | ts=2026-12-23`

- **A 255 soros lista: 255 átmegy, 0 elutasítva.** Tanú: `PERSEUS_XML@99.9::Strong_padded=G…`, eredménytábla: `lsj_perseus_eredmeny.tsv`, jegyzéksor: `mert_tanuk_sor.tsv` (D71), a futáskor a
  `eszkozok/beolvaszto/mert_tanuk.tsv` végén. **A jegyzékbe csak a #1450 beolvasztása után írható:** nélküle a mai beolvasztó be sem töltődik.
- **A kapu maga 290-et engedne át** (109 vakon megítélt + 181 gépi; elutasítja: G1390, G1650). A 35 sor különbsége név szerint, a kapu ezeket nem látja:

| ok | sor | Strong |
|---|---|---|
| a régi szöveg azonos az újjal (`nem_hiba`) | 13 | G0089, G0149, G0209, G0633, G0894, G0976, G1166, G2792, G2910, G3134, G3396, G3644, G4418 |
| ellentmondó lemma-tanú, gépi sor | 8 | G0471, G0925, G1452, G2082, G2277, G3391, G4275, G4668 |
| ellentmondó lemma-tanú, vakon jó | 5 | G2046, G2442, G4483, G4833, G5315 |
| a régi alak hibája nem igazolt | 4 | G2102, G3305, G3555, G4556 |
| A5: a régi cella kevert, vak ítélet nincs | 5 | G0858, G1174, G2655, G3660, G4517 |

A 109-ből így 87, a 181-ből 168 marad: 255.

**A #1450 tesztje a gyűjtőág adatán, az új sorral: 80-ból 3 bukik.**
- `test_y4_valodi_mert_jegyzek`: a „magában elég” tanút ma csak a BDB-n engedi meg; a PERSEUS_XML sorhoz bővíteni kell.
- `test_q1_regi_proba`, `test_q2_regi_lista_valtozatlan`: nem ettől a sortól bukik. A teszt az élő SECE-cella régi szövegét várja, azt a gyűjtőágon már javították. Mindkettő ezen
  az ágon, a #1450 és az új sor nélkül is ugyanígy bukik.
