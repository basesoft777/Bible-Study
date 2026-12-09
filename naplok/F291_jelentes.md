# F291 — a C csomag jelentése (⛔ F241-K36: három adatjavítás a kiadott HAMART-lap miatt visszatartva)

**A szerkesztő szava:** „vezényeld le este az generátor javitást” / „Igen, ma este” / „Latin, különben eredeti” / „Igen, javítsuk” — a mért eredmény: helyszám T/H/I 16/45/12 → 15/44/10 (73 → 69); a C.0 küszöbe 4 „eltűnik” hely, eltűnt 4 (3 igazoltan, az I:922 „ok nem igazolt” besorolással, mert az F267-sorának nincs kulcsa); javítókör: 1. A 12 helyből 6 javult (a 4 eltűnt hely, plusz a T:853 és a mondat körül az I:555 kiejtése), 6 ⛔ (F241-K36): 3 adatjavítás a kiadott HAMART-lapot is változtatná, 2 új mondatot kér, 1 a generátor nagyobb változását.

`scope=TEREMT-001, HAMART-001, ISTENTISZT-001 (TUDOMANYOS), az F282 helylistája (294 hely) | forras=eszkozok/lapgen_helyszam.py --hely-tsv a két gyors próbán: alap ~/.pardes/f291/alap (c4fdaf44, a #1161 merge-e, külön munkafa), vége ~/.pardes/f291/vege (677957ac, külön munkafa) | ts=2026-12-09`

*A 241-es tervező gazda 7 (claude-opus-5-5, VPS; local_b334e914) írta, a kódot is (a brief 5. pontja). Falióra: 22:44 → 00:30.*

## 1. C.0 — okmérés a kód előtt, és a vége

A küszöb a C.0-ban „eltűnik” jelű helyek száma (D17): **4** (I:555, I:922, T:1124, H:3052). A helyszám a kiemelt idézet szó szerinti jelenlétén dönt (F241-K32); a H:1788 idézete („Hiph'il 1 — elront…”) a jelentések rendjében a javítás után is a lapon maradna, ezért „mondat körül javul”.

| hely | fajta | ok (mérve) | javítási pont | C.0 várható | vége |
|---|---|---|---|---|---|
| H:1788 | HF76 | nem a `bdb_szakaszok.tsv` hibája (ott a H7843 8–9. sora helyes), hanem a magyar illesztésé: a `hu_illeszt.magyar_jelolok` a ragozási sor „1. egyes szám וְהִשְׁ…”, „2. hímnemű többes szám תַּשְׁ…” személyjelét a Hiph'il 1/2 pontjelének vette (`adat/bdb_szakasz_hu.tsv` H7843 8–9.) | `eszkozok/bdb_jelolt/hu_illeszt.py` (6) szűrő + a tábla részleges újragenerálása | mondat körül | **visszavéve** (a kiadott HAMART-lapot is változtatja; `claude/f291-hf76-tartalek`), ⛔ K36 |
| H:2190, H:2199 | HF95 | `karoli_szotari_alak.tsv`: „elveszessek” → önmaga (`lexikon`), „ragadománynyal” → „ragadománnyal” (`szabaly`, a -nyal rag nem vált le) | `eszkozok/szoto/hibrid.py` `KIVETEL` + újragenerálás | eltűnik | **nem írva**: a kiadott HAMART-lap 4.10-ében ugyanez áll (2227., 2236. sor), ⛔ K36 |
| H:1147 | HF56 | G5356: a `Thayer.lexicon` bekezdése az 1. és a 2. pontot egyben adja (`thayer_szakaszok.tsv` G5356 3. sor), a 2. pont az 1. szakaszba olvad | `adat/thayer_forras_javitas.tsv` határsor + újragenerálás + a `forditasok.tsv` sz3 kettévágása | mondat körül | **nem írva**: a kiadott HAMART-lap G5356 apparátusa is változna, ⛔ K36 |
| I:555 | HF56 | nem a Thayer tagolása: a görög kártya kiejtés-pótlása (`szocikkek` → `kiejtes_menet`) a héber szóra is a görög kiejtőt hívta, amely a héber betűket változatlanul adta vissza („(פ על פ)”, „(שם נקרא)”); a „פ” maga a Thayer helyőrzője | `bemenet/szavak.Kiejtes.szoveg_kartya_kiejtes_gorog` | eltűnik | **eltűnt** („… שֵׁם נִקְרָא (sém nikrá)…”) |
| I:922 | HF116 | generátor: a 4.6 megfelelő-táblájában a motívum saját szavának írásképe a motívumé (F241.Z16, O74), a kiejtése viszont a szólista alakjáé („ἐπικαλέομαι” → „epikaleomai”) | `szamitas/szotari_sece._Szamolo.tabla` | eltűnik | **eltűnt** („epikaleó”; a helyszám „ok nem igazolt”: a F267-sor kulcsa „-”) |
| H:263 | HF63 | a jelentés-token a `sor.strongok`-ra épül, a saját szó ebben nincs; görög saját szónál kutatói entry nélkül a token szótára üres (`szotari_gerinc.token_jelentes`), „—” lenne | a Thayer-ág a kutatói entry nélküli görög tokenre | nem javítható e körben | ⛔ K36 (nagyobb generátorváltozás) |
| T:1124 | HF132 | a tanútábla `mu` oszlopa vegyes nyelvű | `adat/visszhang_tanuk.tsv` `mu`, Clavis-számmal (3.) | eltűnik | **eltűnt** („Homiliae in Genesim 1.1”) |
| H:3052 | HF133 | „(2nd éd.)” a tanútábla HAMART-sorában | `/lap-javit` út: tábla + `adat/lap_javitasok.tsv` | eltűnik | **eltűnt** |
| T:853 (F286 S1) | — | `szocikkek._versenkenti`: a fok a hozzárendelt helyekhez mér (33/33 = 1,0 → `MIND`), a 2 nem rendelt hely nem számított | a `MIND` csak, ha minden hely egy jelentésű; különben a régi fok-sor felső foka (`SZINTE`) | mondat körül (nincs a mérce listáján) | **javítva**: „…helyein szinte mindenütt egyértelmű.” A T:738 (G0012, 8/8) és az I:626 `MIND` marad (nincs nem rendelt helyük) |
| I:808 (F286 S1) | — | a H8034 az 1Móz 4:26-ban és az 1Kir 18:24-ben kétszer áll, kutatói jelentésszám nincs (2. tábla „H8034: —”), az F270 HF12 pont nélkül hagyja; a BDB a két verset egy-egy pontban idézi (3., ill. 4.; `bdb_vers_jelentes.tsv` 116., 208.), az 1Kir 18:24 4. pontja a másik előfordulásé | új sorváltozat vagy kutatói adat | nem javítható e körben | ⛔ K36 (új mondat) |
| I:1423 (F286 S1) | — | a szópáros bevezető a teljes egyezést (`EGYEZO`) számolja; az *invoc-* ÚSZ 4/4, ÓSZ 12/13 (`RESZBEN`); a szópáros ágnak nincs „nem mindenütt” változata | új sorváltozat | nem javítható e körben | ⛔ K36 (új mondat) |

A H:2042 (HF82) nem a csomagé (N252).

### 1.1 Helyszám laponként (élő, a D13 szabályaival)

| lap | alap | vége | eltűnt |
|---|---|---|---|
| TEREMT-001 | 16 | 15 | T:1124 |
| HAMART-001 | 45 | 44 | H:3052 |
| ISTENTISZT-001 | 12 | 10 | I:555; I:922 (ok nem igazolt) |
| összesen | 73 | 69 | 4 (a küszöb 4) |

A gyors próba detektor-bukásai (TEREMT 3, HAMART 6, ISTENTISZT 7) az alapon és a végén azonosak.

## 2. Újragenerált és kézzel javított táblák (C.1–C.3)

| tábla | változás | a három lapon | a három lapon kívül | fogyasztók |
|---|---|---|---|---|
| `adat/bdb_szakasz_hu.tsv` | 0 (a HF76 visszavéve; a mért hatás, ha bemenne: 87 Strong, 249 sor tartalma, mind `illeszkedik` marad, a fejsorok 5-nél a ragozási sor a fejhez kerül; 14 véletlen mintából 13 helyes, 1 (H5337 7) a „+ 1. egyes szám” miatt még rossz volt, a „+” felvételével javult) | — | — | a lapgen, a régi generátor (kiadott HAMART), az olvasó-szerver (`blokkok.py`, `lekerdezesek.py`) |
| `adat/visszhang_tanuk.tsv` | 7 sor `mu` + `proveniencia` (6 latin cím, 1 HF133) | 7 | 0 | a lapgen, a régi generátor (kiadott HAMART: csak a HF133-sor), a nyílt mag exportja (`nyilt_mag/visszhang_tanuk.tsv`, a main Actionje generálja); az olvasó-szerver nem olvassa |
| `adat/lap_javitasok.tsv` | 1 új sor (HF133) | HAMART | — | a kolofon („Szerkesztői átnézés és javítás” dátumtartománya 2026.12.08 → 12.09) |

A latin címek forrása soronként (a `proveniencia` toldása): CPL 589 (Jeromos, *Commentarii in prophetas minores*; fourthcentury.com) a Jóel-, Habakuk-, Jónás-kommentárnál; CPL 592 (*Tractatus in psalmos*; psalmbibliography) a zsoltár-homíliánál; CPG 1411 (Órigenész, *Homiliae in Genesim*; Bodleian, medieval.bodleian.ox.ac.uk work_3392). **Lelet:** az Órigenész Róm-kommentár (ISTENTISZT, Róm 10:13) CPG-száma nem igazolható, a forrás nyelvén maradt; a HAMART négy angol címe (Efrém, Ambrus, Jeromos Gal, Aranyszájú) a kiadott lap miatt marad; a TEREMT két „[Sefaria] Mekhilta DeRabbi Yishmael” sorának „[Sefaria]” előtagja nem nyelvi kérdés, nem nyúltam hozzá.

## 3. A kiadott lap őre

`generalt_nezetek.py --ir` eldobható munkafában (`~/.pardes/f291/or_munkafa`): a HF76-tal kilépés 2 („őrzött lap változna új kiadás nélkül”: a H7843 Hiph'il és Hiph'il 2 idézete), ezért visszavéve; a fejen (677957ac) kilépés 0, a kiadott HAMART-lapon a ts-sorokon kívül csak a „(2nd éd.)” sor és a kolofon dátumtartománya változik. A lapot nem commitoltam: a merge után a main Actionje generálja (`/lap-javit` 5.1, F217); kiadásszám nem nőtt (a szerkesztő a `/lap-javit` útját hagyta jóvá, nem új kiadást; technikai döntés, DT920).

## 4. Kapuk

- célzott tesztek: `futtat.py f291 f285 szocikkek kartya szotari_karoli elofordulas`: 130 teszt, OK (438 mp, a gépsorban)
- független ellenőrzés (csak az adatdiffre és a kiadott lap őrére): `fuggetlen-ellenor`, ELTÉRÉS: 2 tétel → egy javítókör (F291.5): (1) a brief 4. lépésének „kiadásszáma” nincs: a `/lap-javit` útja kiadási sort csak kifejezett kiadás-kérésre ír, a szerkesztő ezt az utat hagyta jóvá → kérdésként a K36-ba; (2) a SEMA 2.57 `mu` meghatározása nem ismerte a latin címet → kiegészítve, DT-F291a. Megjegyzése (javítás nélkül, lelet): a `tanu_kinyer.py` újrafuttatása a kézzel javított `mu`-t a forrás alakjára írná vissza (a SEMA 2.57 kimondja). A kiadott lap őre és az adatdiff hatóköre: rendben. `/code-review high` nem futott (a D17 egy ellenőrzésre szűkítette a menetet).
- teljes kapu (`push_elott.py --teljes`, egyszer, a PR előtt): `push_elott.py --teljes --alap c4fdaf44`: 53 lépésből 50 RENDBEN, 3 HIBA (E46 elavult `TERKEP.md`, és vele a `test_szabalyok.py` két tesztje; E18: a jelentés első sora nem idézte mind a négy szerkesztői mondatot, és az `olvas` mezőből hiányzott a kötelező `tematikus_lezart/HAMART-001*` minta) → javítva (F291.6–7), a három lépés újrafuttatva (`--lepes`): E2-E39 RENDBEN, `test_szabalyok.py` RENDBEN, E18 RENDBEN (az első újrafutás függési kört jelzett: a `motivumok/HAMART-001.md` és az `archivum/HAMART-001/` az `olvas` mezőben #291 ↔ más feladatok kört rajzolt, ezért a valódi forrásfájlok a brief 5. szakaszába kerültek, az `olvas` a kapu kérte mintákat hordozza); az F251 lapgen-tesztsor (2209 mp) és az F282 helyszám-kapu RENDBEN

## 5. A menet és a technikai döntések (DT920)

- **HF76 a szűrő hatóköre:** a magyar oldali személyjel-szűrő szűkebb a forrásoldalinál, mert a valódi jelölő is kezdődhet számmal és nyelvtani szóval (H0113 „2 többes szám: urak”, H2706 „7 többes szám חֻקִּים”); csak az 1–3. személy, ragozási sorban, utána közvetlenül héber alak; és csak ha a Strong illesztése tőle nem romlik (H1869: a fordítás a „3” jelölőt nem írja ki, a szűrő a mohó illesztést elcsúsztatná). Az első, tágabb változat 34 sort `elakad`-ba vitt, ezért szűkítettem.
- **Kiadott lapot érintő javítás:** a brief 3. pontja szerint az ág visszaveszi, a hely lelet; a kész HF76-javítás a `claude/f291-hf76-tartalek` ágon megmarad, a K36 válaszára visszahozható (`git revert b8fcca96`).
- **HF133 útja:** `/lap-javit` adat-útja (3.b), `lap_javitas_naplo.py`-vel fűzve; nem új kiadás.
- **I:922 a helyszámban „ok nem igazolt”:** az F267-sor kulcsa „-” (a hely nincs a nyomban kulcsolva); az eltűnés a lapon ellenőrizve (4.6, „epikaleó”).

## 6. ⛔ Kérdés: F241-K36 (`var`), `naplok/F291_kerdes.md`

## 7. Munkaidő (D4)

| nap | idő | tartalom |
|---|---|---|
| 2026-12-09 | 22:44–23:00 | indulás, olvasás, alap, HF76 mérés és javítás |
| 2026-12-09 | 23:00–00:30 | a kiadott lap őre, C.0, generátoros javítások, C.2–C.3, vége-próba, ellenőrzés, kapu, PR |
