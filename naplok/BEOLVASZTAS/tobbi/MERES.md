# KI23.3 száraz próba — mérés (2026-12-23)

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
