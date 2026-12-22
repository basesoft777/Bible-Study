# KI22.11 — elszámolás: ítélet → adat → cikk → olvasó

**Mért lelet:** 34170 ítéletsor 166 táblában — bevitt 15, hiányzó 4914 (nincs bevíve 2073, részben 830, nem mérhető 2011), okkal kimaradt 29241, maradék 0; egyedi (kulcs szerinti) hibahely: 4784, ebből bevitt 14, hiányzó 4770.

`scope=a tablak.tsv minden elszámolt táblája | forras=eszkozok/elszamolas/elszamolas.py (tablak.tsv, profilok.tsv), mérő: eszkozok/azonossag (alap c666ad894, mért: 035ef16e7) | ts=2026-12-22T22:25`

`bevitt` = minden értelmezhető réteg J, az angol nyers adat is. A nyers adattáblát a javítások nem írják át: ami csak javítórétegben (B78, forrásjavítás-tábla, lapgen) van bent, az `részben`, nem `bevitt`.

A mért adat: a `035ef16e7` commit (az ág alapja; a saját ág csak `eszkozok/elszamolas/` és `naplok/ELSZAMOLAS_meres/` fájlokat ad hozzá). Az eszköz adatot nem ír, ítéletet nem bírál felül. A négy réteg a KI22.2 mérőé; a cikk a lapgen függvényeivel, lap nélkül mérve.

## 1. Nem gépi ítéletfájlok (nincs benne a fenti számokban)

Soronkénti ítéletet hordoznak, de nem parszolhatók vagy nincs ítéletoszlopuk. Becsült sorszám: 723.

| fájl | becsült sor | ok |
|---|---|---|
| naplok/BDB_SZAKASZ_HU_JAVITAS_naplo.md | 15 | illesztőhiba-ítélet szabad szövegben (F144, lezárt javítás naplója) |
| naplok/KOZVETETT_TANU_meres/l12_sorok.tsv | 467 | tanúolvasatok ítéletoszlop nélkül; a JELENTES szerinti 38 írható betűcsere soronként nincs megjelölve |
| naplok/KULSO_CLAUDEAPI_allitas_harmadik_2026-12-16.md | 13 | harmadik próza-ítélet (13 lefutott tétel: 6 igazolt, 5 hamis, 2 vitatott), folyó szövegben |
| naplok/KULSO_CODEX_ALLITAS_HAMART-001_elomeres_2026-12-16.md | 139 | állításonkénti próza-ítélet felsorolásban (139 tétel: 9 hamis, 20 vitatott, 8 nem eldönthető); nincs tsv párja |
| naplok/KULSO_CODEX_ALLITAS_ISTENTISZT-001_elomeres_2026-12-16.md | 77 | állításonkénti próza-ítélet felsorolásban (77 tétel: 4 hamis, 4 vitatott, 13 nem eldönthető); nincs tsv párja |
| naplok/VERSMEGF_MT_JAVITAS_naplo.md | 12 | versmegfeleltetés-ítélet szabad szövegben (F146, lezárt javítás naplója) |

## 2. Jegyzék

Jelölt fájl: 706 — elszámolt 166, kizárt 500, összefoglaló (`szulo`) 34, nem gépi 6. Minden jelölt fájl pontosan egy besorolást kap (`eszkozok/elszamolas/tablak.tsv`, okkal).

## 3. Láncok

`scope=az elszámolt táblák láncai | forras=eszkozok/elszamolas/elszamolas.py (tablak.tsv, profilok.tsv), mérő: eszkozok/azonossag (alap c666ad894, mért: 035ef16e7) | ts=2026-12-22T22:25`

| lánc | ítélet | bevitt | hiányzó | ebből nincs bevíve | részben | nem mérhető | kimaradt | maradék |
|---|---|---|---|---|---|---|---|---|
| bdb_igehely | 12664 | 1 | 1110 | 480 | 514 | 116 | 11553 | 0 |
| bdb_szorend | 11945 | 0 | 1529 | 1462 | 30 | 37 | 10416 | 0 |
| pontcim | 1813 | 0 | 289 | 0 | 0 | 289 | 1524 | 0 |
| glossza | 1223 | 0 | 350 | 2 | 0 | 348 | 873 | 0 |
| sece_betu | 1164 | 0 | 106 | 58 | 48 | 0 | 1058 | 0 |
| szamlalo | 762 | 0 | 353 | 0 | 0 | 353 | 409 | 0 |
| glossza_minta | 496 | 0 | 0 | 0 | 0 | 0 | 496 | 0 |
| f34 | 465 | 0 | 159 | 0 | 159 | 0 | 306 | 0 |
| homonim | 371 | 0 | 74 | 8 | 0 | 66 | 297 | 0 |
| karoli_vers | 346 | 0 | 243 | 1 | 0 | 242 | 103 | 0 |
| karoli_lemma | 282 | 0 | 281 | 2 | 0 | 279 | 1 | 0 |
| dok | 282 | 14 | 21 | 10 | 0 | 11 | 247 | 0 |
| thayer_dontes | 241 | 0 | 10 | 0 | 2 | 8 | 231 | 0 |
| karoli_strong | 221 | 0 | 0 | 0 | 0 | 0 | 221 | 0 |
| gloss_k47 | 210 | 0 | 0 | 0 | 0 | 0 | 210 | 0 |
| olvaso_talalat | 207 | 0 | 27 | 0 | 0 | 27 | 180 | 0 |
| atolvasas | 200 | 0 | 0 | 0 | 0 | 0 | 200 | 0 |
| f070_nyers | 148 | 0 | 0 | 0 | 0 | 0 | 148 | 0 |
| karoli_xref | 142 | 0 | 27 | 19 | 0 | 8 | 115 | 0 |
| allitas_teremt | 128 | 0 | 25 | 0 | 0 | 25 | 103 | 0 |
| lxx_strong | 126 | 0 | 23 | 23 | 0 | 0 | 103 | 0 |
| thayer_ocr | 125 | 0 | 0 | 0 | 0 | 0 | 125 | 0 |
| lsj | 82 | 0 | 82 | 4 | 69 | 9 | 0 | 0 |
| f070_minta | 80 | 0 | 28 | 0 | 0 | 28 | 52 | 0 |
| szotari_jel | 80 | 0 | 0 | 0 | 0 | 0 | 80 | 0 |
| lap_lelet | 80 | 0 | 69 | 0 | 0 | 69 | 11 | 0 |
| allitas_antrop | 66 | 0 | 19 | 0 | 0 | 19 | 47 | 0 |
| lxxbdb_konyv | 64 | 0 | 33 | 0 | 0 | 33 | 31 | 0 |
| f293 | 44 | 0 | 37 | 0 | 0 | 37 | 7 | 0 |
| f197 | 40 | 0 | 0 | 0 | 0 | 0 | 40 | 0 |
| kivetel | 36 | 0 | 3 | 0 | 0 | 3 | 33 | 0 |
| probahely | 17 | 0 | 12 | 4 | 8 | 0 | 5 | 0 |
| zsoltar | 15 | 0 | 4 | 0 | 0 | 4 | 11 | 0 |
| glossza_bukott | 5 | 0 | 0 | 0 | 0 | 0 | 5 | 0 |
| **összesen** | 34170 | 15 | 4914 | 2073 | 830 | 2011 | 29241 | 0 |

Egyedi hibahelyek (a bevitt és hiányzó sorok kulcsonként, a legrosszabb osztállyal; ugyanaz a hely több táblában egyszer):

| lánc | egyedi | bevitt | nincs bevíve | részben | nem mérhető |
|---|---|---|---|---|---|
| bdb_szorend | 1515 | 0 | 1451 | 27 | 37 |
| bdb_igehely | 1088 | 1 | 479 | 492 | 116 |
| glossza | 350 | 0 | 2 | 0 | 348 |
| pontcim | 289 | 0 | 0 | 0 | 289 |
| karoli_lemma | 281 | 0 | 2 | 0 | 279 |
| szamlalo | 257 | 0 | 0 | 0 | 257 |
| karoli_vers | 243 | 0 | 1 | 0 | 242 |
| f34 | 159 | 0 | 0 | 159 | 0 |
| sece_betu | 105 | 0 | 58 | 47 | 0 |
| lsj | 82 | 0 | 4 | 69 | 9 |
| homonim | 74 | 0 | 8 | 0 | 66 |
| lap_lelet | 69 | 0 | 0 | 0 | 69 |
| f293 | 37 | 0 | 0 | 0 | 37 |
| lxxbdb_konyv | 32 | 0 | 0 | 0 | 32 |
| dok | 30 | 13 | 8 | 0 | 9 |
| f070_minta | 28 | 0 | 0 | 0 | 28 |
| karoli_xref | 27 | 0 | 19 | 0 | 8 |
| olvaso_talalat | 27 | 0 | 0 | 0 | 27 |
| allitas_teremt | 25 | 0 | 0 | 0 | 25 |
| allitas_antrop | 19 | 0 | 0 | 0 | 19 |
| lxx_strong | 18 | 0 | 18 | 0 | 0 |
| probahely | 12 | 0 | 4 | 8 | 0 |
| thayer_dontes | 10 | 0 | 0 | 2 | 8 |
| zsoltar | 4 | 0 | 0 | 0 | 4 |
| kivetel | 3 | 0 | 0 | 0 | 3 |

## 4. Kimaradt okonként

| okkód | sor |
|---|---|
| nem_hiba | 9446 |
| eldontetlen | 6667 |
| nem_igazolt | 8094 |
| elvetett_javaslat | 17 |
| felulirta | 4341 |
| ellentmondas | 513 |
| befagyasztott | 19 |
| mar_kezelt | 136 |
| nem_adatjavitas | 8 |

## 5. Rétegek (a bevitt és hiányzó sorokon)

| réteg | J | R | H | - (nem jeleníti meg) |
|---|---|---|---|---|
| angol | 8 | 2835 | 694 | 1392 |
| magyar | 282 | 2369 | 1341 | 937 |
| cikk | 744 | 1838 | 2230 | 117 |
| olvaso | 380 | 1756 | 2684 | 109 |

## 6. BDB (a KI23.5 bemenete)

`scope=bdb_igehely és bdb_szorend lánc, hianyzo, fajta=hiba | forras=eszkozok/elszamolas/elszamolas.py (tablak.tsv, profilok.tsv), mérő: eszkozok/azonossag (alap c666ad894, mért: 035ef16e7) | ts=2026-12-22T22:25`

Igazolt, de a négy rétegen nem teljes BDB-sor: 2639; egyedi hely: 2602 (ebből nincs bevíve 1930, részben 519, nem mérhető 153). Az angol nyers réteg szerint a hiányzó sorok közül 2477 R, 7 J, 155 H. A soronkénti lista: `sorok.tsv`, `osztaly=hianyzo` és `tabla` a BDB-láncoké.

Ebből a KI22.9 kéttanús lista (`TANU_meres/`, a D56 szerint beírható sorok) hiányzó sora: 680 (igehely 387, szórend 293; nincs bevíve 286, részben 368, nem mérhető 26). A többi korábbi ítéletekből jön (két kéz, horgony-tanú, közvetett kéttanú); ezek közül a KI23.5 hatóköre a kapitány döntése (9. szakasz).

## 7. Táblánként

Teljes oszlopkészlet (alfajok, okkódok, rétegenkénti J/R/H/-): `osszesito.tsv`.

| tábla | ítélet | bevitt | hiányzó | ebből nincs bevíve | részben | nem mérhető | kimaradt | maradék |
|---|---|---|---|---|---|---|---|---|
| adat/pontcim_itelet.tsv | 883 | 0 | 289 | 0 | 0 | 289 | 594 | 0 |
| adat/sece_betucsere_itelet.tsv | 224 | 0 | 0 | 0 | 0 | 0 | 224 | 0 |
| adat/sece_homonim_itelet.tsv | 63 | 0 | 0 | 0 | 0 | 0 | 63 | 0 |
| adat/thayer_ocr_itelet.tsv | 125 | 0 | 0 | 0 | 0 | 0 | 125 | 0 |
| naplok/ALLITAS_ANTROP-001_itelet.md | 63 | 0 | 17 | 0 | 0 | 17 | 46 | 0 |
| naplok/ALLITAS_ANTROP-001_itelet_javitas.md | 3 | 0 | 2 | 0 | 0 | 2 | 1 | 0 |
| naplok/ALLITAS_TEREMT-001_itelet.md | 128 | 0 | 25 | 0 | 0 | 25 | 103 | 0 |
| naplok/BDB_HEBER_JELOLT_itelet.tsv | 54 | 0 | 1 | 1 | 0 | 0 | 53 | 0 |
| naplok/F070_MINTAOLVASAS_2026-11-30.md | 80 | 0 | 28 | 0 | 0 | 28 | 52 | 0 |
| naplok/F070_nyersjel_maradek.tsv | 148 | 0 | 0 | 0 | 0 | 0 | 148 | 0 |
| naplok/F117_itelet.tsv | 346 | 0 | 243 | 1 | 0 | 242 | 103 | 0 |
| naplok/F121_ALVIL_forditas_bukottak.tsv | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 0 |
| naplok/F121_GLOSSZA_FORDITAS_bukottak.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| naplok/F181_szuroproba.md | 142 | 0 | 27 | 19 | 0 | 8 | 115 | 0 |
| naplok/F197_proba_kulcs.tsv | 40 | 0 | 0 | 0 | 0 | 0 | 40 | 0 |
| naplok/F241_BDB_kihagyott_2026-12-19.tsv | 138 | 0 | 100 | 10 | 62 | 28 | 38 | 0 |
| naplok/F241_D20_sece_homonim_parok_itelet_2026-12-12.tsv | 79 | 0 | 1 | 0 | 0 | 1 | 78 | 0 |
| naplok/F241_D20_team_jegyzetek/K47_elveszo_glosszak.tsv | 30 | 0 | 0 | 0 | 0 | 0 | 30 | 0 |
| naplok/F241_D20_team_jegyzetek/K47_gondolatjel_glossza_minta.tsv | 140 | 0 | 0 | 0 | 0 | 0 | 140 | 0 |
| naplok/F241_D20_team_jegyzetek/b81_fuggetlen_itelet.tsv | 53 | 0 | 30 | 0 | 0 | 30 | 23 | 0 |
| naplok/F241_D20_team_jegyzetek/glosszajavitas/itelet_minta.tsv | 171 | 0 | 0 | 0 | 0 | 0 | 171 | 0 |
| naplok/F241_D20_team_jegyzetek/glosszajavitas/itelet_minta2.tsv | 169 | 0 | 0 | 0 | 0 | 0 | 169 | 0 |
| naplok/F241_D20_team_jegyzetek/glosszajavitas/itelet_minta3.tsv | 156 | 0 | 0 | 0 | 0 | 0 | 156 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/itelet_uj_vegleges.tsv | 364 | 0 | 0 | 0 | 0 | 0 | 364 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/itelet_vegleges.tsv | 478 | 0 | 0 | 0 | 0 | 0 | 478 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/kereszt_001_080.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/kereszt_081_160.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/kereszt_161_240.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/kereszt_241_320.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/kereszt_321_400.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/kereszt_401_478.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/uj_kereszt_001_073.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/uj_kereszt_074_146.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/uj_kereszt_147_219.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/uj_kereszt_220_292.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/F241_D20_team_jegyzetek/pontcim/uj_kereszt_293_364.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/F241_D20_team_jegyzetek/sece_besorolas/dontesek.tsv | 143 | 0 | 0 | 0 | 0 | 0 | 143 | 0 |
| naplok/F241_D20_team_jegyzetek/sece_betucsere/minta.tsv | 60 | 0 | 0 | 0 | 0 | 0 | 60 | 0 |
| naplok/F241_D20_team_jegyzetek/szotari_jel/minta_itelettel.tsv | 80 | 0 | 0 | 0 | 0 | 0 | 80 | 0 |
| naplok/F241_D20_team_jegyzetek/tm7_veletlen_minta.tsv | 40 | 0 | 0 | 0 | 0 | 0 | 40 | 0 |
| naplok/F241_EGYADAT_probahelyek.tsv | 17 | 0 | 12 | 4 | 8 | 0 | 5 | 0 |
| naplok/F241_KI15_besorolas_2026-12-21.md | 67 | 0 | 63 | 0 | 0 | 63 | 4 | 0 |
| naplok/F241_KI15_minimax_osszevetes_2026-12-21.md | 13 | 0 | 6 | 0 | 0 | 6 | 7 | 0 |
| naplok/F241_SZAMLALO_SZUKITES_SECE_171_itelet.tsv | 171 | 0 | 22 | 22 | 0 | 0 | 149 | 0 |
| naplok/F241_sece_homonim_parok_itelet_2026-12-13.tsv | 82 | 0 | 34 | 0 | 0 | 34 | 48 | 0 |
| naplok/F241_sece_homonim_szukites_2026-12-13.tsv | 33 | 0 | 0 | 0 | 0 | 0 | 33 | 0 |
| naplok/F286_olvasoi_talalatok.tsv | 207 | 0 | 27 | 0 | 0 | 27 | 180 | 0 |
| naplok/F293_S1_fuggetlen_itelet_2026-12-12.tsv | 44 | 0 | 37 | 0 | 0 | 37 | 7 | 0 |
| naplok/F34_M2_csere.tsv | 312 | 0 | 159 | 0 | 159 | 0 | 153 | 0 |
| naplok/F34_M2_maradek.tsv | 153 | 0 | 0 | 0 | 0 | 0 | 153 | 0 |
| naplok/GLOSSZA_FORDITAS_ige_kozos_DTF140c.tsv | 846 | 0 | 320 | 2 | 0 | 318 | 526 | 0 |
| naplok/GLOSSZA_FORDITAS_minta2_ige_DTF140c.tsv | 150 | 0 | 7 | 0 | 0 | 7 | 143 | 0 |
| naplok/GLOSSZA_FORDITAS_minta_DTF140c.tsv | 200 | 0 | 11 | 0 | 0 | 11 | 189 | 0 |
| naplok/GLOSSZA_FORDITAS_testver_DTF140d.tsv | 27 | 0 | 12 | 0 | 0 | 12 | 15 | 0 |
| naplok/K54_meres/BDB-GLOSSZA-ELSO-ALANY__2026-12-20.tsv | 31 | 0 | 12 | 0 | 0 | 12 | 19 | 0 |
| naplok/K54_meres/BDB-HIVATKOZAS-STRONG-NINCS__2026-12-20.tsv | 23 | 0 | 6 | 0 | 0 | 6 | 17 | 0 |
| naplok/K54_meres/BDB-KONYVFELOLDAS.tsv | 8 | 0 | 7 | 0 | 0 | 7 | 1 | 0 |
| naplok/K54_meres/BDB-KONYVFELOLDAS__2026-12-14.tsv | 9 | 0 | 2 | 0 | 0 | 2 | 7 | 0 |
| naplok/K54_meres/BDB-MAQQEF-ALEF__2026-12-20.tsv | 20 | 0 | 0 | 0 | 0 | 0 | 20 | 0 |
| naplok/K54_meres/BDB-ROVIDITES-MAGYARAZAT.tsv | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| naplok/K54_meres/BDB-ROVIDITES-NYERS.tsv | 2 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| naplok/K54_meres/BDB-ROVIDITES-NYERS__friss.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| naplok/K54_meres/BDB-VERSHIV__2026-12-21.tsv | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 0 |
| naplok/K54_meres/BDB-VERSHIV__2026-12-22.tsv | 5 | 0 | 5 | 0 | 0 | 5 | 0 | 0 |
| naplok/K54_meres/BDB-ZAROJEL.tsv | 24 | 0 | 24 | 0 | 0 | 24 | 0 | 0 |
| naplok/K54_meres/BDB-ZAROJEL__2026-12-14.tsv | 24 | 0 | 0 | 0 | 0 | 0 | 24 | 0 |
| naplok/K54_meres/EREDET-SZURO__2026-12-21.tsv | 2 | 0 | 2 | 0 | 0 | 2 | 0 | 0 |
| naplok/K54_meres/EREDET-SZURO__2026-12-21_ki166.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| naplok/K54_meres/F-TART__2026-12-21.tsv | 9 | 0 | 9 | 0 | 0 | 9 | 0 | 0 |
| naplok/K54_meres/F-TART__2026-12-21_ki166.tsv | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 0 |
| naplok/K54_meres/FUNKCIO-BEZART-MELYSEG.tsv | 5 | 0 | 0 | 0 | 0 | 0 | 5 | 0 |
| naplok/K54_meres/GK27-HIANY-ELFEDES__2026-12-14.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| naplok/K54_meres/HEBER-SORREND-MAGYAR-ATRENDEZ__2026-12-19.tsv | 28 | 0 | 16 | 0 | 0 | 16 | 12 | 0 |
| naplok/K54_meres/HEBER-SORREND-MAGYAR-ATRENDEZ__2026-12-20.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/K54_meres/HELYSZAM-ESETSZAM-EGYEZES.tsv | 12 | 0 | 1 | 0 | 0 | 1 | 11 | 0 |
| naplok/K54_meres/HELYSZAM-ESETSZAM-EGYEZES__2026-12-14.tsv | 16 | 0 | 0 | 0 | 0 | 0 | 16 | 0 |
| naplok/K54_meres/HU-ILLESZT-SZEMELYJEL__2026-12-18.tsv | 21 | 0 | 0 | 0 | 0 | 0 | 21 | 0 |
| naplok/K54_meres/K-INDOK__2026-12-21.tsv | 8 | 0 | 8 | 0 | 0 | 8 | 0 | 0 |
| naplok/K54_meres/KAROLI-SZOTARI-ALAK.tsv | 5 | 0 | 1 | 0 | 0 | 1 | 4 | 0 |
| naplok/K54_meres/KAROLI-SZOTARI-ALAK__2026-12-14.tsv | 29 | 0 | 24 | 0 | 0 | 24 | 5 | 0 |
| naplok/K54_meres/KATEGORIA-NEM-LEXEMA-ELLENTMOND.tsv | 5 | 0 | 0 | 0 | 0 | 0 | 5 | 0 |
| naplok/K54_meres/KI-ATLAG__2026-12-21.tsv | 6 | 0 | 6 | 0 | 0 | 6 | 0 | 0 |
| naplok/K54_meres/KI-ATLAG__2026-12-21_ki166.tsv | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| naplok/K54_meres/L11-SORREND__2026-12-21.tsv | 40 | 0 | 1 | 0 | 0 | 1 | 39 | 0 |
| naplok/K54_meres/L11-SORREND__2026-12-22.tsv | 45 | 0 | 42 | 0 | 0 | 42 | 3 | 0 |
| naplok/K54_meres/L12-BETUCSERE__2026-12-21.tsv | 22 | 0 | 0 | 0 | 0 | 0 | 22 | 0 |
| naplok/K54_meres/L12-BETUCSERE__2026-12-22.tsv | 25 | 0 | 25 | 0 | 0 | 25 | 0 | 0 |
| naplok/K54_meres/LAPON-BELUL-ELLENTMOND.tsv | 6 | 0 | 2 | 0 | 0 | 2 | 4 | 0 |
| naplok/K54_meres/LXX-TOCSALAD__2026-12-21.tsv | 4 | 0 | 4 | 0 | 0 | 4 | 0 | 0 |
| naplok/K54_meres/LXX-TOCSALAD__2026-12-21_ki166.tsv | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| naplok/K54_meres/LXX-TOKEN__2026-12-21.tsv | 2 | 0 | 2 | 0 | 0 | 2 | 0 | 0 |
| naplok/K54_meres/LXX-TOKEN__2026-12-21_ki166.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| naplok/K54_meres/MOTIVUM-HIV-AZONOSITO__2026-12-14.tsv | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 0 |
| naplok/K54_meres/NEV-DOMAIN__2026-12-21.tsv | 8 | 0 | 8 | 0 | 0 | 8 | 0 | 0 |
| naplok/K54_meres/NEV-DOMAIN__2026-12-21_ki166.tsv | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 0 |
| naplok/K54_meres/OSHL-BDB__2026-12-21.tsv | 2 | 0 | 2 | 0 | 0 | 2 | 0 | 0 |
| naplok/K54_meres/OSHL-BDB__2026-12-21_ki166.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| naplok/K54_meres/PROZA-TENY__2026-12-21.tsv | 4 | 0 | 2 | 0 | 0 | 2 | 2 | 0 |
| naplok/K54_meres/S9-USZ-EGYELEMU__2026-12-14.tsv | 7 | 0 | 0 | 0 | 0 | 0 | 7 | 0 |
| naplok/K54_meres/SECE-HEBER-BETUCSERE.tsv | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 0 |
| naplok/K54_meres/SECE-HEBER-BETUCSERE__2026-12-14.tsv | 22 | 0 | 0 | 0 | 0 | 0 | 22 | 0 |
| naplok/K54_meres/SECE-HEBER-BETUCSERE__2026-12-20.tsv | 23 | 0 | 0 | 0 | 0 | 0 | 23 | 0 |
| naplok/K54_meres/SECE-HEBER-BETUCSERE__javitokor_2026-12-21.tsv | 39 | 0 | 34 | 34 | 0 | 0 | 5 | 0 |
| naplok/K54_meres/SECE-HEBER-BETUCSERE__szukites_2026-12-20.tsv | 38 | 0 | 0 | 0 | 0 | 0 | 38 | 0 |
| naplok/K54_meres/SECE-HOMONIM-ALSOR.tsv | 5 | 0 | 4 | 4 | 0 | 0 | 1 | 0 |
| naplok/K54_meres/SECE-HOMONIM-ALSOR__friss.tsv | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 0 |
| naplok/K54_meres/SECE-HOMONIM-G1311-H2254.tsv | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| naplok/K54_meres/SECE-HOMONIM-G1311-H2254__friss.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| naplok/K54_meres/SZAKASZLISTA-HIANY.tsv | 11 | 0 | 0 | 0 | 0 | 0 | 11 | 0 |
| naplok/K54_meres/THAYER-FORRAS-OCR.tsv | 20 | 0 | 1 | 0 | 0 | 1 | 19 | 0 |
| naplok/K54_meres/THAYER-FORRAS-OCR__2026-12-14.tsv | 11 | 0 | 0 | 0 | 0 | 0 | 11 | 0 |
| naplok/K54_meres/THAYER-IDEZOJEL-ANGOL.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| naplok/K54_meres/THAYER-NEVALAK-ANGOL.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| naplok/K54_meres/THAYER-OCR__2026-12-21.tsv | 4 | 0 | 2 | 0 | 0 | 2 | 2 | 0 |
| naplok/K54_meres/THAYER-SZORA.tsv | 4 | 0 | 2 | 0 | 0 | 2 | 2 | 0 |
| naplok/K54_meres/THAYER-SZORA__friss.tsv | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| naplok/K54_meres/THAYER-ZAROJEL-SZETES.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| naplok/K54_meres/UNIVERZALIS-ALLITAS-SABLON.tsv | 8 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| naplok/K54_meres/USZ-ONOMA__2026-12-21.tsv | 6 | 0 | 6 | 0 | 0 | 6 | 0 | 0 |
| naplok/K54_meres/VERSSZAM-ELIRAS-IDEZET.tsv | 7 | 0 | 1 | 0 | 0 | 1 | 6 | 0 |
| naplok/K54_meres/VERSSZAM-ELIRAS-IDEZET__2026-12-14.tsv | 9 | 0 | 1 | 0 | 0 | 1 | 8 | 0 |
| naplok/K54_meres/gondolatjel_nem_jelentes.tsv | 5 | 0 | 4 | 0 | 0 | 4 | 1 | 0 |
| naplok/K54_meres/gondolatjel_nem_jelentes__2026-12-14.tsv | 5 | 0 | 0 | 0 | 0 | 0 | 5 | 0 |
| naplok/K54_meres/pontcim.tsv | 20 | 0 | 10 | 0 | 0 | 10 | 10 | 0 |
| naplok/K54_meres/pontcim__2026-12-14.tsv | 20 | 0 | 5 | 0 | 0 | 5 | 15 | 0 |
| naplok/K54_meres/sece_homonim.tsv | 20 | 0 | 0 | 0 | 0 | 0 | 20 | 0 |
| naplok/K54_meres/sece_homonim__2026-12-14.tsv | 10 | 0 | 4 | 3 | 0 | 1 | 6 | 0 |
| naplok/K54_meres/szotari_jel.tsv | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| naplok/KAROLI_ELLENORZES_elteresek.tsv | 221 | 0 | 0 | 0 | 0 | 0 | 221 | 0 |
| naplok/KOZVETETT_TANU_meres/hiv_sorok.tsv | 7183 | 0 | 407 | 400 | 6 | 1 | 6776 | 0 |
| naplok/KOZVETETT_TANU_meres/l11_dontes.tsv | 8798 | 0 | 1230 | 1199 | 24 | 7 | 7568 | 0 |
| naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_1_2026-12-16.tsv | 519 | 0 | 4 | 3 | 0 | 1 | 515 | 0 |
| naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_2_2026-12-16.tsv | 91 | 0 | 1 | 1 | 0 | 0 | 90 | 0 |
| naplok/KULSO_CLAUDEAPI_BDB_masodik_kez_vegso_2026-12-16.tsv | 519 | 0 | 105 | 6 | 24 | 75 | 414 | 0 |
| naplok/KULSO_CODEX_ANTROP-001_atolvasas_2026-12-14.md | 200 | 0 | 0 | 0 | 0 | 0 | 200 | 0 |
| naplok/KULSO_CODEX_SECE_elso_kez_betucsere_itelet_2026-12-15.tsv | 226 | 0 | 0 | 0 | 0 | 0 | 226 | 0 |
| naplok/KULSO_CODEX_SECE_elso_kez_homonim_itelet_2026-12-16.tsv | 18 | 0 | 0 | 0 | 0 | 0 | 18 | 0 |
| naplok/KULSO_CODEX_SECE_itelet_2026-12-16.tsv | 176 | 0 | 48 | 2 | 46 | 0 | 128 | 0 |
| naplok/KULSO_CODEX_karoli_4_ellenorzes_2026-12-16.tsv | 41 | 0 | 41 | 0 | 0 | 41 | 0 | 0 |
| naplok/KULSO_CODEX_karoli_4kor_4_ellenorzes_2026-12-17.tsv | 60 | 0 | 60 | 0 | 0 | 60 | 0 | 0 |
| naplok/KULSO_CODEX_karoli_5kor_4_ellenorzes_2026-12-17.tsv | 68 | 0 | 68 | 0 | 0 | 68 | 0 | 0 |
| naplok/KULSO_CODEX_karoli_bevitel_2026-12-18_E51_meres.tsv | 100 | 0 | 80 | 0 | 0 | 80 | 20 | 0 |
| naplok/KULSO_CODEX_karoli_ragos_4_ellenorzes_2026-12-16.tsv | 60 | 0 | 59 | 2 | 0 | 57 | 1 | 0 |
| naplok/KULSO_CODEX_karoli_tovalto_4_ellenorzes_2026-12-16.tsv | 53 | 0 | 53 | 0 | 0 | 53 | 0 | 0 |
| naplok/KULSO_CODEX_kivetel_2_besorolas_2026-12-17.tsv | 30 | 0 | 3 | 0 | 0 | 3 | 27 | 0 |
| naplok/KULSO_CODEX_kivetel_3_masodik_2026-12-17.tsv | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 0 |
| naplok/KULSO_CODEX_konzisztencia_2_itelet_2026-12-18.tsv | 247 | 0 | 0 | 0 | 0 | 0 | 247 | 0 |
| naplok/KULSO_CODEX_konzisztencia_4_javaslat_2026-12-18.tsv | 35 | 14 | 21 | 10 | 0 | 11 | 0 | 0 |
| naplok/KULSO_DEEPSEEK_BDB_maradek_1_kalibracio_2026-12-16.tsv | 60 | 0 | 0 | 0 | 0 | 0 | 60 | 0 |
| naplok/KULSO_DEEPSEEK_BDB_maradek_2_itelet_2026-12-16.tsv | 719 | 1 | 0 | 0 | 0 | 0 | 718 | 0 |
| naplok/KULSO_DEEPSEEK_BDB_maradek_3_javitosor_jeloltek_2026-12-16.tsv | 106 | 0 | 106 | 36 | 59 | 11 | 0 | 0 |
| naplok/KULSO_DEEPSEEK_BDB_rosszhely_jeloltek_2026-12-16.tsv | 356 | 0 | 0 | 0 | 0 | 0 | 356 | 0 |
| naplok/KULSO_DEEPSEEK_BDB_versszam_jeloltek_2026-12-15.tsv | 2318 | 0 | 0 | 0 | 0 | 0 | 2318 | 0 |
| naplok/KULSO_DEEPSEEK_heber_sorrend_2_osztaly_2026-12-16.tsv | 49 | 0 | 5 | 0 | 1 | 4 | 44 | 0 |
| naplok/KULSO_SECE_betucsere_masodik_kez_2026-12-16.tsv | 38 | 0 | 2 | 0 | 2 | 0 | 36 | 0 |
| naplok/LSJ_B_DONTESEK_2026-11-24.tsv | 82 | 0 | 82 | 4 | 69 | 9 | 0 | 0 |
| naplok/LXXBDB_konyvketto_csere.tsv | 64 | 0 | 33 | 0 | 0 | 33 | 31 | 0 |
| naplok/LXXBDB_lxx_jeloltek.tsv | 126 | 0 | 23 | 23 | 0 | 0 | 103 | 0 |
| naplok/TANU_meres/igehely.tsv | 655 | 0 | 387 | 24 | 363 | 0 | 268 | 0 |
| naplok/TANU_meres/szorend.tsv | 2591 | 0 | 293 | 262 | 5 | 26 | 2298 | 0 |
| naplok/TANU_meres/szorend_202.tsv | 453 | 0 | 0 | 0 | 0 | 0 | 453 | 0 |
| naplok/THAYER_DONTESEK/elveszett_elem.tsv | 151 | 0 | 0 | 0 | 0 | 0 | 151 | 0 |
| naplok/THAYER_DONTESEK/glossza.tsv | 24 | 0 | 9 | 0 | 2 | 7 | 15 | 0 |
| naplok/THAYER_DONTESEK/kotott_sorrend.tsv | 66 | 0 | 1 | 0 | 0 | 1 | 65 | 0 |
| naplok/ZSOLTAR_UJRAELLENORZES_helyek.tsv | 15 | 0 | 4 | 0 | 0 | 4 | 11 | 0 |
| naplok/ki167_mero_ellenor/ki167_mero_meres.tsv | 31 | 0 | 29 | 0 | 0 | 29 | 2 | 0 |

## 8. Korlátok

- „nem mérhető” jelentése: vagy a tábla nem ad (strong, ma, helyes) hármast (lap/sor szintű számláló-, próza-, pontcím-ítélet), vagy a rétegre nincs mérő (Károli-lemma, glossza-fordítás, B81-alsor, LXX-címke, kereszthivatkozás: az adat ellenőrzött, a megjelenítés nem). Nem számít jónak.
- A számláló-ítéletek (K54) egymást követő mérések; a (csoport, lap, sor) kulcs a lap sorszámának változásakor nem párosít, ezért ugyanaz a hiba több sorban is szerepelhet. Az egyedi összesítés ennyiben felülbecsül.
- A mérő a darabszámot a szócikkben nézi, nem az idézet helyét (KI22.2 korlát). Ha a `ma` az alapállapot (c666ad894) nyers rétegében sem állt, minden réteg H.
- A kiadott lapot, a vers-nézetet és a keresést a mérő nem méri.
- Az ítéletérték-megfeleltetés a `profilok.tsv`-ben áll; a `valószínű` és az egy kézzel látott tétel (`nem_igazolt`) mért, és csak akkor `bevitt`, ha minden réteg J.

## 9. Kérdések a kapitánynak

1. **Hatókör — új motívumadat átnézése** (F178/F194/F239_U1b, 13 tábla, 237 sor) és **motívum-jelöltdöntés** (12 tábla, 1434 sor) kizárva: nem hibajavítás-ítélet. Kell-e ezekre is „ítélet → adat” elszámolás?
2. **F172 illesztés-minta** (12 tábla, 6833 sor, a `helyes=N` sorok valódi illesztési hibák lehetnek) kizárva, mintamérésként. Javítandó-e, vagy marad mérés?
3. **`valószínű` BDB-sorok** (maradek_2: 487 sor a mérés szerint nincs teljesen bent) `nem_igazolt`, mert a D56 kéttanús szabálya; a terv KU17.1-re sorolja. Jó ez így?
4. **Kéttanús ellentmondás**: 81 korábban jóváhagyottnak (`hiba`) vett BDB-sor a későbbi kéttanús mérés szerint ellentmondásos (kimaradt: `ellentmondas`); köztük a 46 `gyanus_magyar` (a terv szerint „vissza” kell állítani). Ezek a KI23.5 hatókörében vannak-e?
5. **Nincs mérő**: pontcím (289 sor) és a számláló-ítéletek (353 sor) elszámolatlan „nem mérhető”. Kell-e pontcím-mérő a KI22.2-be, vagy a KI26.1 kapu kivételt kap a lap/sor-szintű ítéletekre? A kapu különben ezeken bukik.
6. **A kihagyott BDB-sorok** (`nem_all_a_magyarban` stb.) hibának számítanak (az alkalmazás akadálya nem cáfolja a javaslatot); a „régi vers MT-ben helyes” és társai `nem_hiba`. Helyes-e ez az olvasat?
7. **Jelöletlen névcsere**: a két helyi `KULSO_DEEPSEEK_SECE_*_itelet` tsv tartalma azonos a mainen álló `KULSO_CODEX_SECE_elso_kez_*_itelet` fájlokkal; a mainen lévő md-fejléc szerint a fájlokat 2026-12-19-én nevezték át, mert a Codex írta őket. Törölhetők-e a helyi régi nevűek?
8. **`l12_sorok.tsv`** ítéletoszlop nélkül: a JELENTES 38 írható betűcseréjét valakinek soronként meg kell jelölnie, mielőtt elszámolható.

## 10. Helyi, követetlen fájlok (`--helyi`; a tartalmuk nincs a repóban)

Nincsenek benne a fenti számokban; a teszt és a CI nem függ tőlük.

| fájl | ítéletsor | fajta | azonos tartalmú a mainen |
|---|---|---|---|
| HEBER-SORREND-MAGYAR-ATRENDEZ__2026-12-18.tsv | 69 | ítélettábla |  |
| HEBER-SORREND-MAGYAR-ATRENDEZ__szamlalojavitas_2026-12-18.tsv | 57 | ítélettábla |  |
| KAROLI-SZOTARI-ALAK__2026-12-18.tsv | 45 | ítélettábla |  |
| KAROLI-SZOTARI-ALAK__szamlalojavitas_2026-12-18.tsv | 47 | ítélettábla |  |
| KULSO_DEEPSEEK_SECE_betucsere_2026-12-15.md | 0 | összefoglaló vagy kérdés |  |
| KULSO_DEEPSEEK_SECE_betucsere_itelet_2026-12-15.tsv | 226 | ítélettábla | naplok/KULSO_CODEX_SECE_elso_kez_betucsere_itelet_2026-12-15.tsv |
| KULSO_DEEPSEEK_SECE_betucsere_kerdes_2026-12-15.md | 0 | összefoglaló vagy kérdés |  |
| KULSO_DEEPSEEK_SECE_homonim_2026-12-16.md | 0 | összefoglaló vagy kérdés |  |
| KULSO_DEEPSEEK_SECE_homonim_itelet_2026-12-16.tsv | 18 | ítélettábla | naplok/KULSO_CODEX_SECE_elso_kez_homonim_itelet_2026-12-16.tsv |
| LAPON-BELUL-ELLENTMOND__2026-12-18.tsv | 7 | ítélettábla |  |
| VERSSZAM-ELIRAS-IDEZET__2026-12-18.tsv | 8 | ítélettábla |  |
